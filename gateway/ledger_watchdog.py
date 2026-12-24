#!/usr/bin/env python3
r"""Strata token-ledger watchdog - keep the 8080 ledger proxy alive across sessions.

This is a standalone resident loop (stdlib only). On Windows it is started at
logon by the Startup-folder VBS; on Linux/macOS use systemd / launchd with the
same command. It is deliberately NOT tied to any WorkBuddy conversation: once
launched it keeps running until logoff/shutdown, so ending a chat session can
never take the team's accounting endpoint down with it.

Since 2026-11-09 the process it guards also serves the hardware monitor (all
GPUs, RAM, disks, NICs) on the same 8080 origin, so one port probe keeps both
accounting and the web monitor alive. The old 8089 collector is gone.

PORTABILITY: there are NO hard-coded drive letters, user names, Python versions
or absolute project paths in this file. Everything resolves from __file__,
os.path.expanduser("~"), sys.executable, or an explicit override
(STRATA_COLLECTOR_PATH / config.json "collector_script"). Windows use of
creation flags is guarded by os.name. Runs unchanged on Windows / Linux / macOS.

Hardening 2026-11-09 (two mandatory fixes after the 13:42 outage):
  1. The probe interval is no longer a hard-coded 30 s. It is read from
     config.json EVERY cycle (watchdog_interval_s / watchdog_relaunch_cooldown_s,
     both default 5 s), so tuning the value never requires a restart.
     A closed loopback port answers with RST immediately, so PROBE_TIMEOUT_S
     is 0.5 s rather than 2 s (which only added 2 s to every recovery).
  2. A wake flag (relaunch-now.flag next to config.json) interrupts the wait
     immediately, so switch_proxy.py can ask for an instant relaunch after
     stopping the old 8080 instead of waiting up to a full probe cycle.
     --lock-wait allows a zero-gap handoff: a replacement watchdog can start
     while the old one still holds the marker, and take over the moment it exits.

THE WATCHDOG NEVER RESTARTS A HEALTHY 8080. It only ever starts a proxy when the
port is closed, and every proxy it starts is its OWN CHILD. That is the whole
point of `switch_proxy.py`: a proxy launched directly from a chat session dies
with that session, one launched by this watchdog does not.

Every cycle it probes 127.0.0.1:8080 with a raw TCP connect (socket.connect_ex),
so the machine's HTTP_PROXY environment variable cannot fake a 502. If the port
is closed it relaunches collector_proxy.py detached (DETACHED_PROCESS |
CREATE_NEW_PROCESS_GROUP on Windows) with stdout/stderr appended to the watchdog
log. collector_proxy.py's own 127.0.0.1:43177 single-instance lock makes
duplicate launches harmless; a relaunch cooldown additionally keeps the log
from being spammed. Any exception in a cycle is logged and the loop continues.

This watchdog itself holds 127.0.0.1:43176 as its own single-instance lock:
both the Startup-folder VBS and start-strata.bat may try to launch it, and a
second copy must leave quietly instead of running a duplicate probe loop.

ENGINE GUARD (rev17, 2026-11-22): the watchdog can also guard the backend the
proxy talks to (Strata or Basalt), so ONE startup-folder entry brings up the
whole chain: watchdog -> ledger proxy + engine. Controlled by config.json keys
(read fresh every cycle, like the interval — no restart needed to change them):
  "engine_backend": "basalt"   # "strata" | "basalt" (labelled in the log)
  "engine_launch": {"cmd": [...], "cwd": "..."}   # argv list; cwd optional,
                               # supports @here/@pkg/~ expansion
  "engine_grace_s": 120        # quiet window after an engine launch, but ONLY
                               # while OUR OWN child is still loading (the
                               # child_alive branch carries the slow-load
                               # case). Child dead + port closed = external
                               # kill: grace does not apply, the relaunch
                               # follows the cooldown instead.
  "guard_engine": false        # THE switch: set false = planned downtime, the
                               # watchdog never (re)launches the engine AND the
                               # type-level LLM-first gate is waived for
                               # comfyui-family services (no waiting for an
                               # engine that is intentionally off).
  # Every guard_services entry (and every watchlist item the doors hand over)
  # takes "enabled": true|false (default true). false = switch-off: never
  # launched, never held; flip back to true whenever you want it guarded again
  # (hot-read every cycle, no restart). (User ruling 2026-11-24: simple
  # per-item switches, no time-window machinery.)
The engine probe is the TCP port parsed from config.json "upstream" (same
raw-socket probe as 8080). Same rules as the proxy: a healthy port is never
touched, every engine it starts is its own detached child, duplicate launches
are bounded by the cooldown (the grace window only quiets cycles while our
launched child is still loading; a dead child falls straight through to the
cooldown judgement), and failures never take the proxy loop down.

  python ledger_watchdog.py       # use a console interpreter, not pythonw.exe

Selftest / temporary-port overrides (never used in production):
  --config PATH  --port N  --lock-port N  --log PATH  --launch-cmd "..."  --cycles N
"""
import argparse
import ctypes
import json
import os
import shlex
import socket
import subprocess
import sys
import time
import traceback
from datetime import datetime

# ---- Resolve everything from this file; no absolute paths baked in ----------
HERE = os.path.dirname(os.path.abspath(__file__))          # gateway/
PKG_ROOT = os.path.dirname(HERE)                            # 包根＝config/logs/flag 锚
sys.path.insert(0, HERE)              # find paths.py (同目录 gateway/; paths.py lives in this dir)
CONFIG_PATH = os.path.join(PKG_ROOT, "config.json")
LOG_DIR = os.path.join(PKG_ROOT, "logs")           # rev17h: every log file lives under logs/
LOG_PATH = os.path.join(LOG_DIR, "ledger-watchdog.log")
_CRASH_LOG_PATH = os.path.join(os.path.dirname(LOG_PATH), "watchdog-crash.log")
os.makedirs(LOG_DIR, exist_ok=True)
CHILD_LOG_NAME = "collector-proxy.log"   # the proxy's own console output
ENGINE_LOG_NAME = "engine-child.log"     # the guarded engine's own console output
WAKE_FLAG_NAME = "relaunch-now.flag"

LEDGER_HOST = "127.0.0.1"
LEDGER_PORT = 8080
WATCHDOG_LOCK_PORT = 43176       # our own single-instance lock (8080 proxy owns 43177)
DEFAULT_INTERVAL_S = 5.0
DEFAULT_COOLDOWN_S = 5.0
MIN_S = 1.0
MAX_S = 300.0
PROBE_TIMEOUT_S = 0.5            # loopback only: a closed port answers with RST at once
WAKE_POLL_S = 0.25               # how often the interruptible wait checks the flag

# Windows process-creation flags; on non-Windows platforms they stay 0.
_DETACHED_PROCESS = 0x00000008
_CREATE_NEW_PROCESS_GROUP = 0x00000200
_CREATE_NO_WINDOW = 0x08000000   # hidden console: std handles stay valid
# 2026-12-06 console-title ruling: relaunches use CREATE_NEW_CONSOLE instead
# of DETACHED_PROCESS. Under DETACHED the bat's `title` command runs on a
# console-less cmd and is a no-op; the console only materializes later for the
# service binary and shows its raw command line as window title (unidentifiable
# windows). CREATE_NEW_CONSOLE gives the cmd its own console BEFORE the bat
# runs, so the per-service `title` line applies and children inherit it.
# stdout/stderr are still redirected to guard-*.log - the window is a titled
# identity card, not the log surface.
_CREATE_NEW_CONSOLE = 0x00000010


def _child_env():
    """spawn 子进程环境＝现 env 浅拷贝＋PYTHONIOENCODING=utf-8 缺省注入。

    2026-12-15 GBK 崩溃链根治腿（本仓载体＝非引擎仓文件）：看护拉起的
    ComfyUI bat 自带 chcp 936，Python 在 gbk 码页下 print 非 GBK 字符
    （如 U+2139 'ℹ'）即 UnicodeEncodeError 秒退（c1101/c2001/c3001-console.log
    各 45-48 枚实锤·首崩 12-01 后＝TTS-Audio-Suite 12-01 15:01 装树 import 期）。
    注入走 spawn env＝不落引擎仓任何文件；只 setdefault＝调用侧/系统显式值
    优先（可覆回）；不注入 PYTHONUTF8＝只改 stdio 码页不动文件系统编码面。
    面值必须 utf-8（不是 gbk:replace）＝自纠 2026-12-15：ComfyUI/app/logger.py
    LogInterceptor 用 io.TextIOWrapper(buffer, encoding=stream.encoding) 重建流，
    不传 errors → PYTHONIOENCODING 的 errors=replace 被丢掉，gbk 仍 strict 崩；
    utf-8 全字符可编码，不依赖 errors 面。副作用＝console.log 里非 ASCII 落
    UTF-8 字节（chcp 936 窗口 type 显示中文会乱，日志用 UTF-8 读正常）。
    永不 raise（浅拷贝失败＝None＝Popen 现势默认 env）。
    """
    try:
        env = os.environ.copy()
        env.setdefault("PYTHONIOENCODING", "utf-8")
        return env
    except Exception:
        return None


# True while the last console write was an inplace (no-newline) heartbeat
# rewrite: the next normal line must first terminate that row with "\n".
# log() is only ever called from the main loop thread (and one-shot helpers
# it calls), so this flag needs no lock.
_INPLACE_ACTIVE = False


def log(msg, path=None, console=True, inplace=False):
    """Append a timestamped line to stdout and the watchdog log (best effort).

    console=False writes only to the log file (no stdout).
    inplace=True (heartbeat only) rewrites the CURRENT console row in
    place: "\\r" + line + erase-to-EOL (ANSI ESC[K, supported by Windows
    Terminal and cmd), no newline -- the next heartbeat re-writes the same
    row. The file leg is unchanged either way (append line + "\\n").
    A normal line written while an inplace row is open first emits "\\n"
    to close it, then prints its own newline-terminated row and clears
    the flag, so the next heartbeat starts on the following row.
    """
    global _INPLACE_ACTIVE
    line = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    if console:
        if inplace:
            sys.stdout.write("\r" + line + "\x1b[K")
            sys.stdout.flush()
            _INPLACE_ACTIVE = True
        else:
            if _INPLACE_ACTIVE:
                sys.stdout.write("\n")
                _INPLACE_ACTIVE = False
            print(line, flush=True)
    try:
        with open(path or LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def resolve_collector(config_path):
    """Locate collector_proxy.py without assuming a drive letter or user name.

    Order: explicit env override -> config.json key -> collector_proxy.py
    NEXT TO THIS FILE. No drive letters, user names, or WorkBuddy install
    assumed: this kit is self-contained and runs on Windows, Linux and macOS.
    """
    from paths import expand_path
    config_dir = os.path.dirname(os.path.abspath(os.path.expanduser(config_path)))
    override = os.environ.get("STRATA_COLLECTOR_PATH")
    if override:
        return expand_path(override, config_dir)
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
        p = cfg.get("collector_script")
        if p:
            return expand_path(p, config_dir)
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return os.path.join(HERE, "collector_proxy.py")


_CFG_WARN_HOLDER = {}
CFG_WARN_EVERY_S = 300.0


def _cfg_fallback_notice(label, raw, lo, hi, fallback):
    """Named attribution when a config value silently falls back (arm 2).

    label=None keeps a call silent (legacy shape); every read_* call site in
    this file passes the key name. Both harm arms (non-numeric AND
    out-of-range) report through this single funnel: label + raw value +
    [lo,hi] range + the fallback actually used must all be in the line.
    Rate limit: config is hot-read every cycle, so the same (label, raw)
    combination re-logs at most once per CFG_WARN_EVERY_S; a changed
    combination logs immediately. First occurrence always logs regardless of
    clock origin (time.monotonic() is NOT small at process start on Windows,
    see the last_engine_launch note in main()).
    """
    if label is None:
        return
    slot = "log_" + "%s=%r" % (label, raw)
    now = time.monotonic()
    last = _CFG_WARN_HOLDER.get(slot)
    if last is not None and now - last < CFG_WARN_EVERY_S:
        return
    _CFG_WARN_HOLDER[slot] = now
    tail = ("using fallback %g" % fallback) if fallback is not None \
        else "using default chain"
    log("config out of range: %s=%r outside [%g,%g]; %s"
        % (label, raw, lo, hi, tail))


def _bounded(value, fallback, label=None):
    try:
        v = float(value)
    except (TypeError, ValueError):
        _cfg_fallback_notice(label, value, MIN_S, MAX_S, fallback)
        return fallback
    if not MIN_S <= v <= MAX_S:
        _cfg_fallback_notice(label, value, MIN_S, MAX_S, fallback)
        return fallback
    return v


def read_settings(config_path):
    """Read the interval/cooldown fresh every cycle so edits take effect live."""
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
        interval = _bounded(cfg.get("watchdog_interval_s", DEFAULT_INTERVAL_S),
                            DEFAULT_INTERVAL_S, "watchdog_interval_s")
        cooldown = _bounded(cfg.get("watchdog_relaunch_cooldown_s", DEFAULT_COOLDOWN_S),
                            DEFAULT_COOLDOWN_S, "watchdog_relaunch_cooldown_s")
        return interval, cooldown
    except (OSError, ValueError, TypeError, AttributeError):
        return DEFAULT_INTERVAL_S, DEFAULT_COOLDOWN_S


# ---- mem-pressure patrol leg (TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1) ----
# Port-alive-but-RAM-exhausted fallback: a guarded comfyui host that keeps its
# port open while system available memory sits under the safety pad must be
# ALARMED (and, for free/restart tiers, POSTed a system-level /free), never
# restarted — the watchdog cannot see in-flight work (SEG_JOBS lives in the
# gateway process), so the restart tier caps at an escalated alarm. The pad
# itself comes ONLY from gateway_safety_lines.yaml (single source of truth):
# no threshold value ever appears in this file. Everything here is fail-open:
# a blind probe or an unreadable pad disables the leg silently (one throttled
# line), never mistakes a healthy host for a sick one.
MEM_PRESSURE_MIN_SAMPLE_S = 5.0   # probe-storm floor (engineering option)
MEM_PRESSURE_DEFAULT_N = 3.0      # consecutive over-threshold samples
MEM_PRESSURE_DEFAULT_RECHECK_S = 60.0
MEM_PRESSURE_ACTIONS = ("alarm", "free", "restart")


def read_mem_pressure_settings(config_path):
    """Mem-pressure patrol config, hot-read like the interval (fail-open).

    Returns (enabled, sample_s, consecutive_n, recheck_s). enabled defaults
    False (出厂零行为变化); sample_s floors at 5 s and defaults to the
    watchdog interval so the leg samples on the same cadence by default.
    consecutive_n / recheck_s are engineering options (ticket §②-2.1, not
    rulings). No memory threshold ever enters this face — the pad is read
    from the safety-lines yaml only.
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return False, DEFAULT_INTERVAL_S, MEM_PRESSURE_DEFAULT_N, \
            MEM_PRESSURE_DEFAULT_RECHECK_S
    interval = _bounded(cfg.get("watchdog_interval_s", DEFAULT_INTERVAL_S),
                        DEFAULT_INTERVAL_S, "watchdog_interval_s")
    sample = _bounded_range(
        cfg.get("watchdog_mem_pressure_sample_s", interval), interval,
        MEM_PRESSURE_MIN_SAMPLE_S, MAX_S, "watchdog_mem_pressure_sample_s")
    n = _bounded_range(
        cfg.get("watchdog_mem_pressure_consecutive_n", MEM_PRESSURE_DEFAULT_N),
        MEM_PRESSURE_DEFAULT_N, 1.0, MAX_S,
        "watchdog_mem_pressure_consecutive_n")
    recheck = _bounded_range(
        cfg.get("watchdog_mem_pressure_recheck_s", MEM_PRESSURE_DEFAULT_RECHECK_S),
        MEM_PRESSURE_DEFAULT_RECHECK_S, 1.0, MAX_S,
        "watchdog_mem_pressure_recheck_s")
    return (cfg.get("watchdog_mem_pressure_enabled") is True, sample, n,
            recheck)


# ---- consecutive-relaunch failure alarm leg (TK-OPS-SAFELOAD-20261220-1 腿二) ----
# 病灶（裁面-SAFELOAD-立项 §一锚二）＝guard_cycle 无连败计数＝「重拉十几次
# 全秒死」（12-20＝BOM 栈＋^C 残迹案型：CreateProcess 成功但子进程秒死）与
# 「偶发一败」在日志面上不可分辨＝无人知。本腿＝per-service 连败计数：每次
# 「端口下＋冷却过＋发起重拉」计一；任一拍端口见上（顶枝 continue 路）清零；
# 达阈值 N＝出具名 `GUARD ALARM: <name>:<port> relaunch failed <n>
# consecutive` 一行（升级复报沿 _due 节流先例＝GUARD_ALARM_LOG_EVERY_S 档）。
# 只在败路落码＝健康路日志面零新行（反向不落码沿 LLMCOCAP 先例）。
# 新 config 键 watchdog_fail_alarm_n＝阈值参数非特性开关＝有界热读缺省 5＝
# 沿 watchdog_*_s 热读族制（_bounded 单漏斗＝坏值/越界具名归因回缺省）。
# cocap 顺延路（card_exclusion_block blocked -> continue）在计数之前＝顺延
# 不计败＝节律顺延语义零变（拒绝重拉不是失败重拉）。
DEFAULT_FAIL_ALARM_N = 5.0
GUARD_ALARM_LOG_EVERY_S = 120.0   # _due 节流先例档（CARD_HOLD_LOG_EVERY_S 同档）


def read_fail_alarm_n(config_path):
    """config.json "watchdog_fail_alarm_n" — bounded, hot-read, default 5."""
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
        return _bounded(cfg.get("watchdog_fail_alarm_n", DEFAULT_FAIL_ALARM_N),
                        DEFAULT_FAIL_ALARM_N, "watchdog_fail_alarm_n")
    except (OSError, ValueError, TypeError, AttributeError):
        return DEFAULT_FAIL_ALARM_N


ENGINE_DEFAULT_PORT = 8787
DEFAULT_ENGINE_GRACE_S = 120.0


def read_engine_settings(config_path):
    """Engine-guard config, read fresh every cycle (hot like the interval).

    Returns (guard, backend, cmd, cwd, grace_s, engine_port). guard=False unless
    config.json says "guard_engine": true — the pre-rev17 default path never
    touches any of this. cmd must be a non-empty list of strings or the guard
    silently stays off for this cycle (a broken key must never stop the proxy
    loop). cwd supports @here/@pkg/~. engine_port comes from the "upstream"
    URL — same trailing-port parse as listen (http://host:port/... forms).
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return False, "", None, "", DEFAULT_ENGINE_GRACE_S, ENGINE_DEFAULT_PORT
    if not isinstance(cfg, dict) or cfg.get("guard_engine") is not True:
        return False, "", None, "", DEFAULT_ENGINE_GRACE_S, ENGINE_DEFAULT_PORT

    backend = str(cfg.get("engine_backend") or "").strip().lower()
    launch = cfg.get("engine_launch")
    cmd = None
    cwd = ""
    if isinstance(launch, dict):
        raw_cmd = launch.get("cmd")
        if (isinstance(raw_cmd, list) and raw_cmd
                and all(isinstance(t, str) and t.strip() for t in raw_cmd)):
            cmd = list(raw_cmd)
        raw_cwd = launch.get("cwd")
        if isinstance(raw_cwd, str) and raw_cwd.strip():
            try:
                from paths import expand_path
                cwd = expand_path(raw_cwd, os.path.dirname(os.path.abspath(config_path)))
            except Exception:
                cwd = ""
    grace = _bounded(cfg.get("engine_grace_s", DEFAULT_ENGINE_GRACE_S),
                     DEFAULT_ENGINE_GRACE_S, "engine_grace_s")
    engine_port = ENGINE_DEFAULT_PORT
    upstream = str(cfg.get("upstream") or "")
    if ":" in upstream:
        tail = upstream.rpartition(":")[2]
        tail = tail.split("/", 1)[0]
        try:
            engine_port = int(tail)
        except (ValueError, TypeError, AttributeError):
            pass
    return (bool(cmd)), backend, cmd, cwd, grace, engine_port


# ---- guard_services (rev17c, 2026-11-22): list-driven guards. One entry per
# guarded service; every relaunch goes through that service's OWN launch
# script (the human entry point), never through an inline command the watchdog
# invents itself. config.json:
#   "guard_services": [
#     {"name": "comfyui-full",
#      "port": 20003,
#      "launch": {"cmd": [<shell>, <flag>, "<abs path to its .bat>"],
#                 "cwd": "<its dir>"},
#      "grace_s": 300,          # DECLARED ONLY: parsed+range-checked here, the
#                               # svc guard_cycle never consumes it (double-launch
#                               # protection = child_alive + cooldown). Kept for
#                               # watchlist payload compatibility; a real svc-side
#                               # quiet window, if ever needed, goes in its own ticket.
#      "cooldown_s": 10,        # optional; defaults to global cooldown
#      "wait_for": 8787,        # optional port that must be up BEFORE the
#                               # FIRST launch (boot RAM race: never load two
#                               # big models at once)
#      "stabilize_s": 60,       # extra settle time after wait_for came up
#      "wait_timeout_s": 600}   # give up waiting after this long, launch anyway
#   ]
# Entries are parsed fresh every cycle (hot-editable config). A broken entry
# is skipped; a broken list never disturbs the proxy or engine guards. Probes
# use the same raw TCP connect as 8080, so HTTP_PROXY cannot fake a verdict.

DEFAULT_SVC_GRACE_S = 120.0
DEFAULT_SVC_STABILIZE_S = 0.0
DEFAULT_SVC_WAIT_TIMEOUT_S = 600.0
MIN_SVC_S = 0.0
MAX_SVC_S = 3600.0


def _bounded_range(value, fallback, lo, hi, label=None):
    try:
        v = float(value)
    except (TypeError, ValueError):
        _cfg_fallback_notice(label, value, lo, hi, fallback)
        return fallback
    if not lo <= v <= hi:
        _cfg_fallback_notice(label, value, lo, hi, fallback)
        return fallback
    return v


def _validate_guard_item(item, config_dir):
    """Validate ONE guard entry (from config.json or a fetched watchlist).
    Missing/broken pieces drop the single entry, never raise."""
    if not isinstance(item, dict):
        return None
    name = str(item.get("name") or "").strip()
    port = item.get("port")
    launch = item.get("launch")
    if not name or not isinstance(port, int) or not 1 <= port <= 65535:
        return None
    argv = None
    run_cwd = ""
    if isinstance(launch, dict):
        raw_argv = launch.get("cmd")
        if (isinstance(raw_argv, list) and raw_argv
                and all(isinstance(t, str) and t.strip() for t in raw_argv)):
            argv = list(raw_argv)
        raw_run = launch.get("cwd")
        if isinstance(raw_run, str) and raw_run.strip():
            try:
                from paths import expand_path
                run_cwd = expand_path(raw_run, config_dir)
            except Exception:
                run_cwd = ""
    if not argv:
        return None
    cooldown = item.get("cooldown_s")
    wait_for = item.get("wait_for")
    return {
        "name": name,
        "port": port,
        "cmd": argv,
        "cwd": run_cwd,
        "grace_s": _bounded_range(item.get("grace_s", DEFAULT_SVC_GRACE_S),
                                  DEFAULT_SVC_GRACE_S, 1.0, MAX_SVC_S,
                                  "guard_services[%s].grace_s" % name),
        "cooldown_s": (_bounded_range(cooldown, None, 1.0, MAX_SVC_S,
                                      "guard_services[%s].cooldown_s" % name)
                       if cooldown is not None else None),
        "wait_for": (wait_for if isinstance(wait_for, int)
                     and 1 <= wait_for <= 65535 else None),
        "stabilize_s": _bounded_range(
            item.get("stabilize_s", DEFAULT_SVC_STABILIZE_S),
            DEFAULT_SVC_STABILIZE_S, MIN_SVC_S, MAX_SVC_S,
            "guard_services[%s].stabilize_s" % name),
        "wait_timeout_s": _bounded_range(
            item.get("wait_timeout_s", DEFAULT_SVC_WAIT_TIMEOUT_S),
            DEFAULT_SVC_WAIT_TIMEOUT_S, 1.0, MAX_SVC_S,
            "guard_services[%s].wait_timeout_s" % name),
        "dep_timeout_action": (item.get("dep_timeout_action")
                               if item.get("dep_timeout_action")
                               in ("hold", "launch") else "hold"),
        "family": (str(item.get("family"))
                   if isinstance(item.get("family"), str) else None),
        "watch_url": (item.get("watch_url")
                      if isinstance(item.get("watch_url"), str) else None),
        # per-item switch, 0/1 or false/true (user ruling 2026-11-24):
        # off = planned downtime, the watchdog leaves it alone; default ON.
        "enabled": item.get("enabled", 1) not in (0, False, "0", "false", "off"),
        # unified labels (user ruling 2026-11-24): the SAME vocabulary NAS and
        # terminals see. "use" = role: llm family -> agent|writer; comfyui
        # family -> video|image|audio. "model" = the concrete model the backend
        # actually loads/builds. The watchdog never interprets them; it echoes
        # them in logs so every view (console, log, roster line) is consistent.
        "use": (str(item.get("use")) if isinstance(item.get("use"), str)
                else None),
        # "role" = what THIS instance is (user ruling 2026-11-24): main /
        # standby / facade / dit / te-vae-aux ... The nature lives in fields,
        # never parsed out of the entry name; consumers (NAS, gateways) read
        # use/role/model directly. Watchdog only echoes them.
        "role": (str(item.get("role")) if isinstance(item.get("role"), str)
                 else None),
        "model": (str(item.get("model"))
                  if isinstance(item.get("model"), str) else None),
        # windowless (user ruling 2026-12-15): entry-level switch, 0/1 style
        # same as "enabled". ON = headless service: DETACHED_PROCESS, no
        # console window, std goes to guard-<name>.log. For services whose
        # "port" is a facade/virtual-port shape (no bat, no titled console
        # needed). OFF (default) = CREATE_NEW_CONSOLE titled window, the
        # bat-launched engine shape (2026-12-06 console-title ruling kept).
        "windowless": item.get("windowless", 0) not in (0, False, "0", "false", "off"),
        # mem-pressure patrol (TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1):
        # appended face — a broken value only drops the mem leg, never the
        # entry itself. mem_pressure_enabled None = inherit the top-level
        # switch; any other value = entry-level override. mem_pressure_action
        # parses alarm/free/restart, default alarm; the "restart" value is
        # accepted here but the execution leg caps it at an alarm (in-flight
        # judgement unavailable, ticket §〇).
        "mem_pressure_enabled": (
            None if item.get("mem_pressure_enabled") is None
            else item.get("mem_pressure_enabled") not in
            (0, False, "0", "false", "off")),
        "mem_pressure_action": (
            item.get("mem_pressure_action")
            if item.get("mem_pressure_action") in MEM_PRESSURE_ACTIONS
            else "alarm"),
    }


def read_guard_services(config_path):
    """Parse config.json "guard_services" into validated entries.

    User ruling 2026-11-23 (OPS-1123-HOSTSUP rev2): who to guard is handed
    to the watchdog by the gateways themselves. A door entry may carry
    "watch_url" (loopback http) -- the gateway behind that door publishes
    its family members as self-contained launch-script entries via
    GET /watchlist. "family" names the backend TYPE (e.g. "comfyui"); the
    type-level safe-boot gate (LLM family first, ComfyUI family after) is
    the ONLY sequencing the watchdog holds for guarded services. Entries
    are parsed fresh every cycle; a broken entry is skipped.
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return []
    if not isinstance(cfg, dict):
        return []
    raw = cfg.get("guard_services")
    if not isinstance(raw, list):
        return []
    config_dir = os.path.dirname(os.path.abspath(config_path))
    out = []
    for item in raw:
        ent = _validate_guard_item(item, config_dir)
        if ent:
            out.append(ent)
    return out


# ---- two-level guard consumption leg (TK-UNIGW-MMDINT-20261214-1 S-6;
# user rulings DEC-HOST-2026-12-14-GUARDDECL + MMDINT-ADJ 裁三) ----
# Plugin-declared guard entries (config.json "backend_plugins[*].guard_entries"
# = contract backend-plugin/v1 interface 3b) join the SAME roster as the
# top-level "guard_services" face. Two-level contract:
#   * engine mode (top-level single-port entries, e.g. the LLM backends):
#     parsed by read_guard_services exactly as before - this leg never
#     touches, re-sorts or re-validates them (零触);
#   * plugin mode (a bundled group of ports): the plugin owns the order of
#     its own members. The declaration order IS the pin: each group is
#     appended verbatim, in declaration order, with no sort anywhere here.
# Ordering BETWEEN plugin-level entries stays with the gateway (top-level
# roster order); ordering INSIDE a plugin group stays with the plugin.
# Virtual admin-port identity (business_gate side of a declaration) is NEVER
# a guard target: this leg reads only guard_entries[].port, never the gate
# keys, so a virtual identity can never be probed or launched as if it were
# a real service port (裁三 white paper: the virtual port has no real
# listener). Zero port literals in this leg - it reads keys, not ports.
# Collision law (零双守, first-come): the roster is built first-come-first-
# served. A declared entry whose name OR port already sits in the roster -
# a hand-filled top-level entry during the GUARDDECL transition window, or
# an earlier declaration - is DECLINED, never double-guarded (shape family =
# plugin_registry.load_declarations "later duplicate dropped" precedent).
# Once the hand-filled copies leave the top-level face (host window), the
# declared entries take over in their declaration order.
# The watch_url HTTP hand-off is dropped for declared entries: per GUARDDECL
# the merged roster IS the family list; the old cross-process watchlist
# endpoint is a detour for own plugins and this leg never depends on it.
# Declaration SHAPE stays owned by plugin_registry (kernel loader leg);
# this consumption leg only reads the key and hands every element to
# _validate_guard_item (guard-side deep gate) - two layers, no crossover.

def read_declared_guard_groups(config_path):
    """Read config.json "backend_plugins[*].guard_entries" (declaration face).

    Returns one (plugin_id, [validated entries]) group per declaration that
    carries guard_entries, groups and entries verbatim in declaration order.
    A declaration without a guard_entries list (engine-mode style) adds no
    group. Any read/JSON failure returns [] - the top-level roster is never
    disturbed, and nothing here ever raises.
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return []
    if not isinstance(cfg, dict):
        return []
    plugins = cfg.get("backend_plugins")
    if not isinstance(plugins, list):
        return []
    config_dir = os.path.dirname(os.path.abspath(config_path))
    groups = []
    for decl in plugins:
        if not isinstance(decl, dict):
            continue
        entries = decl.get("guard_entries")
        if not isinstance(entries, list) or not entries:
            continue
        owner = str(decl.get("plugin_id") or "?")
        validated = []
        for item in entries:
            ent = _validate_guard_item(item, config_dir)
            if ent:
                ent["watch_url"] = None   # HTTP hand-off bypassed (GUARDDECL)
                validated.append(ent)
        if validated:
            groups.append((owner, validated))
    return groups


def merge_declared_guard_entries(services, config_path):
    """Append plugin-declared entries after the top-level roster (S-6).

    Returns (merged, declined). merged = the top-level list verbatim, then
    each declaration group verbatim in declaration order (顺序钉＝零重排).
    declined = [(owner, name, port, reason)] for entries refused by the
    first-come collision law (reason "name" or "port" = already guarded).
    """
    merged = list(services)
    taken_names = {s["name"] for s in merged}
    taken_ports = {s["port"] for s in merged}
    declined = []
    for owner, entries in read_declared_guard_groups(config_path):
        for ent in entries:
            if ent["name"] in taken_names:
                declined.append((owner, ent["name"], ent["port"], "name"))
                continue
            if ent["port"] in taken_ports:
                declined.append((owner, ent["name"], ent["port"], "port"))
                continue
            taken_names.add(ent["name"])
            taken_ports.add(ent["port"])
            merged.append(ent)
    return merged, declined


def read_guard_roster(config_path):
    """Whole two-level roster: top-level face + declared groups (S-6).

    Byte-identical to read_guard_services whenever no declaration carries
    guard_entries (现势对等＝guard_entries 缺位臂). Never raises.
    """
    merged, _ = merge_declared_guard_entries(
        read_guard_services(config_path), config_path)
    return merged


WATCHLIST_REFRESH_S = 60.0
_last_watchlist_err = [0.0]


def fetch_watchlist(url, config_dir, log_fn):
    """GET a gateway's watchlist; loopback only, proxy bypassed.

    Instance-level ordering in the response is ADVISORY and stripped here
    (wait_for forced off): scripts are self-contained and hold their own
    single-instance gate, so relaunch order among family members does not
    matter. The family/type gate is applied by the caller from config.
    Returns validated entries, or None on any failure (list unchanged).
    """
    from urllib.request import build_opener, ProxyHandler
    from urllib.parse import urlparse
    u = urlparse(url)
    if u.scheme != "http" or u.hostname not in ("127.0.0.1", "localhost"):
        return None
    opener = build_opener(ProxyHandler({}))
    try:
        with opener.open(url, timeout=3.0) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
    except Exception as exc:
        now = time.monotonic()
        if now - _last_watchlist_err[0] >= 120:
            log_fn("watchlist fetch failed (%s): %s" % (url, exc))
            _last_watchlist_err[0] = now
        return None
    if not isinstance(data, dict) or not isinstance(data.get("services"),
                                                    list):
        return None
    out = []
    for item in data["services"]:
        ent = _validate_guard_item(item, config_dir)
        if ent:
            ent["wait_for"] = None
            out.append(ent)
    return out


def read_proxy_launch(config_path):
    """Optional config key "proxy_launch": relaunch the 8080 proxy through a
    script (start-proxy.bat) instead of calling collector_proxy.py directly,
    so the watchdog and a human use the exact same entry point.
    {"cmd": [...], "cwd": "..."}; absent/broken -> None -> classic direct
    launch (byte-identical pre-rev17c default).
    """
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError, TypeError, AttributeError):
        return None
    launch = cfg.get("proxy_launch") if isinstance(cfg, dict) else None
    if isinstance(launch, dict):
        raw_argv = launch.get("cmd")
        if (isinstance(raw_argv, list) and raw_argv
                and all(isinstance(t, str) and t.strip() for t in raw_argv)):
            run_cwd = ""
            raw_run = launch.get("cwd")
            if isinstance(raw_run, str) and raw_run.strip():
                try:
                    from paths import expand_path
                    run_cwd = expand_path(
                        raw_run, os.path.dirname(os.path.abspath(config_path)))
                except Exception:
                    run_cwd = ""
            return {"cmd": list(raw_argv), "cwd": run_cwd}
    return None

def launch_guarded(svc, log_fn):
    """Start one guarded service through its OWN launch script, detached.

    Same discipline as the proxy/engine guards: it is our child, nothing here
    can block the loop. Two surface shapes (per-entry "windowless" switch):
    windowed (default) = CREATE_NEW_CONSOLE titled window IS the log surface
    (2026-12-06 ruling, kept verbatim); windowless = headless service,
    DETACHED_PROCESS + std appended to logs/guard-<name>.log — the shape for
    facade/virtual-port legs that have no bat and no titled console to show.
    """
    popen_kwargs = {
        "cwd": svc["cwd"] or HERE,
        "stdin": subprocess.DEVNULL,
        "close_fds": True,
    }
    logf = None   # W-1＝显式初始化（原＝windowed 臂不绑 logf＝收尾靠 NameError
                  # 兜底＝异常当控制流＝改判空＝语义零变＝窗臂恒 None 不关）
    if svc.get("windowless"):
        logf = open(os.path.join(LOG_DIR, "guard-%s.log" % svc["name"]),
                    "a", encoding="utf-8", errors="replace")
        popen_kwargs["stdout"] = logf
        popen_kwargs["stderr"] = subprocess.STDOUT
        if os.name == "nt":
            # CREATE_NO_WINDOW (hidden console) NOT DETACHED_PROCESS:
            # verified 2026-12-15 — under DETACHED the cmd.exe chain's
            # grandchild python loses the inherited std handles, so the
            # facade's prints vanish (guard log 0 bytes while the port
            # answers). NO_WINDOW keeps inheritance AND shows no window.
            popen_kwargs["creationflags"] = (_CREATE_NO_WINDOW
                                             | _CREATE_NEW_PROCESS_GROUP)
        else:
            popen_kwargs["start_new_session"] = True
    elif os.name == "nt":
        # CREATE_NEW_CONSOLE + redirected std handles makes cmd.exe die with
        # "命令语法不正确" (verified 2026-12-06): the window IS the log
        # surface now, so std goes to the new console, not to guard-*.log.
        popen_kwargs["creationflags"] = (_CREATE_NEW_CONSOLE
                                         | _CREATE_NEW_PROCESS_GROUP)
    else:
        popen_kwargs["start_new_session"] = True
        popen_kwargs["stdout"] = subprocess.DEVNULL
        popen_kwargs["stderr"] = subprocess.STDOUT
    popen_kwargs["env"] = _child_env()   # GBK 崩溃链根治腿＝见 _child_env 注
    proc = subprocess.Popen(svc["cmd"], **popen_kwargs)
    try:
        if logf is not None:
            logf.close()   # parent must not leak the handle it handed to the child
    except Exception:
        pass
    log_fn("guard[%s] relaunch issued: pid=%d svc=%r"
           % (svc["name"], proc.pid, svc["cmd"]))
    return proc

def child_alive(proc):
    """True while a process WE launched is still running.

    A slow loader (6-slot engine, ComfyUI cold start) keeps its port closed
    for minutes; launching it again because the grace expired is what used
    to put two model copies in RAM at once.
    """
    try:
        return proc is not None and proc.poll() is None
    except Exception:
        return False


def _due(holder, key, now, every):
    slot = "log_" + key
    if now - holder.get(slot, 0.0) >= every:
        holder[slot] = now
        return True
    return False


# ---- mem-pressure probes (TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1 §②-1) ----
# All three are pure reads: zero side effects, zero prints. Attribution lines
# land at the patrol call site, never here. The watchdog is a standalone
# process that imports no plugin module, so the safety pad is read with a
# narrow text parse of the single yaml (no yaml dependency, no other section
# touched) — the same fail-open direction as the rest of this file.
_PAD_CACHE = {"key": None, "guard": None, "value": None}


def _safety_lines_path():
    """GATEWAY_SAFETY_LINES env first, then the two candidate homes.

    The ticket's default (gateway/gateway_safety_lines.yaml) does not exist
    on disk; the live manifest sits under gateway/plugins/comfy_split/ —
    read the env value verbatim, then fall back to both homes in order.
    """
    env_path = os.environ.get("GATEWAY_SAFETY_LINES")
    if env_path:
        return env_path
    for cand in (os.path.join(HERE, "gateway_safety_lines.yaml"),
                 os.path.join(HERE, "plugins", "comfy_split",
                              "gateway_safety_lines.yaml")):
        if os.path.isfile(cand):
            return cand
    return os.path.join(HERE, "gateway_safety_lines.yaml")


def safety_pad_gb():
    """Safety pad in GiB from gateway_safety_lines.yaml's ram_floor.safe_mb.

    Narrow parse only: the `value:` integer line inside the `safe_mb:` block
    inside the `ram_floor:` section. Missing file/section/key, non-integer or
    non-positive value -> None (caller disables the leg; never a guessed pad).
    Result is cached under an (mtime_ns, size) guard like safety_lines.py.
    """
    path = _safety_lines_path()
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except OSError:
        return None
    if (_PAD_CACHE["key"] == path and _PAD_CACHE["guard"] == guard
            and _PAD_CACHE["value"] is not None):
        return _PAD_CACHE["value"]
    in_ram_floor = in_safe_mb = False
    value = None
    try:
        with open(path, encoding="utf-8") as f:
            for raw in f:
                line = raw.rstrip()
                stripped = line.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                indent = len(line) - len(line.lstrip(" "))
                if indent == 0 and ":" in stripped:
                    # trailing comment allowed (ram_floor: # ...)
                    in_ram_floor = stripped.split(":", 1)[0].strip() == "ram_floor"
                    in_safe_mb = False
                    continue
                if indent == 2 and ":" in stripped:
                    in_safe_mb = in_ram_floor and \
                        stripped.split(":", 1)[0].strip() == "safe_mb"
                    continue
                if indent == 4 and in_ram_floor and in_safe_mb \
                        and stripped.startswith("value:"):
                    token = stripped.split(":", 1)[1].strip().strip('"').strip("'")
                    try:
                        value = int(token)
                    except ValueError:
                        value = None
                    break
    except OSError:
        return None
    if value is None or value <= 0:
        return None
    pad = value / 1024.0   # MiB -> GiB, §15.0 ledger caliber (same as yaml)
    _PAD_CACHE.update({"key": path, "guard": guard, "value": pad})
    return pad


def system_avail_gb():
    """System available physical memory in GiB (GlobalMemoryStatusEx)."""
    try:
        class _MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_uint32),
                        ("dwMemoryLoad", ctypes.c_uint32),
                        ("ullTotalPhys", ctypes.c_uint64),
                        ("ullAvailPhys", ctypes.c_uint64),
                        ("ullTotalPageFile", ctypes.c_uint64),
                        ("ullAvailPageFile", ctypes.c_uint64),
                        ("ullTotalVirtual", ctypes.c_uint64),
                        ("ullAvailVirtual", ctypes.c_uint64),
                        ("ullAvailExtendedVirtual", ctypes.c_uint64)]
        x = _MEMORYSTATUSEX()
        x.dwLength = ctypes.sizeof(_MEMORYSTATUSEX)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(x)):
            return None
        return x.ullAvailPhys / 2**30
    except Exception:
        return None


def proc_working_set_gb(pid):
    """Working Set of one pid in GiB (K32 GetProcessMemoryInfo)."""
    try:
        if not isinstance(pid, int) or pid <= 0:
            return None
        PROCESS_QUERY_INFORMATION, PROCESS_VM_READ = 0x0400, 0x0010
        kernel32 = ctypes.windll.kernel32

        class _PMC(ctypes.Structure):
            _fields_ = [("cb", ctypes.c_uint32),
                        ("PageFaultCount", ctypes.c_uint32),
                        ("PeakWorkingSetSize", ctypes.c_size_t),
                        ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t),
                        ("PeakPagefileUsage", ctypes.c_size_t)]

        pmc = _PMC()
        pmc.cb = ctypes.sizeof(_PMC)
        handle = kernel32.OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ,
                                      False, pid)
        if not handle:
            return None
        try:
            if not kernel32.K32GetProcessMemoryInfo(handle, ctypes.byref(pmc),
                                                    pmc.cb):
                return None
            return pmc.WorkingSetSize / 2**30
        finally:
            kernel32.CloseHandle(handle)
    except Exception:
        return None


# ---- LLM x D-segment host same-card exclusion (TK-FEAT-LLMCOCAP-20261219-1) ----
# User L2 ruling DEC-HOST-2026-12-19-SAMEGATE-ADJ: LLM instances and DiT /
# main-generation (D-segment) hosts must NEVER co-reside on one GPU =
# placement/relaunch-level exclusion, NOT the take-work deferral layer
# (samecard_gate in comfy_gateway is a separate gate with a separate ledger -
# 两闸分账互不替). This leg sits ONLY in this watchdog's relaunch leg:
# disposal = refuse the relaunch + one named attribution line. Disposal三禁
# white paper = never move cards, never widen alerts (zero new alert
# channel, zero monitor face), never kill whoever already sits on the card
# (residents untouched = residual exposure registered at ticket level).
# T/VAE hosts sharing a card with LLM = NOT banned (Pro5000 status quo:
# basalt + 2001-T + 3001-V stay as-is); T x V same card not banned; D x T x V
# same host (surge C) not banned. The reverse leg (probing before an LLM
# entry launches) is mechanically undecidable from this repo's data face
# (guard entries carry no gpu_uuid key, profile.json lists comfy hosts only,
# start-basalt.bat pins no device) = LLM-side placement discipline,
# 登记级 = deliberately NOT coded here (rev-2 pins the skip at the
# instrumentation line: family "llm" never consults card_exclusion_block).
# Failure semantics = fail-open (裁定四): a broken probe/profile must never
# take a guarded service's survivability away - no evidence, no conviction;
# "resident found -> must refuse" is the separate, independently closed arm.
# Zero new disk state: profile read = mtime-guarded cache (gate precedent
# shape), verdict = per-cycle use-and-discard, attribution = the EXISTING
# watchdog log via log_fn (禁第二本账, QA-GA-1).
LLM_PROCESS_FAMILIES = ("basalt", "llama", "strata")  # basename prefix match
NVIDIASMI_QUERY_TIMEOUT_S = 5.0
CARD_HOLD_LOG_EVERY_S = 120.0   # dep/alive/tgt throttle precedent tier

_SPLIT_PROFILE_CACHE = {"key": None, "mtime": None, "map": {}}
_SPLIT_PROFILE_WARNED = set()


def split_profile_face(config_path=None):
    """port -> (services, gpu_uuid) join table over the split-leg profile.

    Reads data/comfy-split-leg/gateway_profile.json sitting next to
    config.json (same repo-root-relative resolution shape as paths.py use:
    production config lives at the project root, selftests point --config at
    a temp dir and get a temp profile face = fixture shape). hosts+layouts
    expansion follows gateway/plugins/comfy_split/profile.py layout()
    semantics (layout string items reference the hosts table by name, dict
    items override/add a new host) but is re-implemented here: this file
    never imports gateway modules (watchdog 零 gateway import 律 = contract
    selftest T4 AST pin). Only reads keys, never interprets role.
    mtime-guarded cache: profile unchanged = zero re-read, zero re-parse.
    Missing file / broken JSON = empty table (fail-open input) + ONE
    attribution line into the existing watchdog log per failure spell.
    """
    cfg = config_path or CONFIG_PATH
    prof_path = os.path.join(os.path.dirname(os.path.abspath(cfg)),
                             "data", "comfy-split-leg",
                             "gateway_profile.json")
    if _SPLIT_PROFILE_CACHE["key"] == prof_path:
        try:
            mtime = os.path.getmtime(prof_path)
        except OSError:
            mtime = None
        if mtime is not None and mtime == _SPLIT_PROFILE_CACHE["mtime"]:
            return _SPLIT_PROFILE_CACHE["map"]
    try:
        with open(prof_path, encoding="utf-8") as f:
            prof = json.load(f)

        def _row(h):
            if not isinstance(h, dict):
                return None
            port = h.get("port")
            if not isinstance(port, int) or not 1 <= port <= 65535:
                tail = str(h.get("url") or "").rpartition(":")[2]
                tail = tail.split("/", 1)[0]
                try:
                    port = int(tail)
                except (TypeError, ValueError):
                    return None
            services = h.get("services")
            gpu_uuid = h.get("gpu_uuid")
            if not isinstance(services, list) or not isinstance(gpu_uuid, str):
                return None
            return port, (services, gpu_uuid)

        join = {}
        by_name = {}
        for h in (prof.get("hosts") or []):
            row = _row(h)
            if row:
                join[row[0]] = row[1]
                if isinstance(h.get("name"), str):
                    by_name[h["name"]] = h
        for items in (prof.get("layouts") or {}).values():
            if not isinstance(items, list):
                continue
            for item in items:
                host = by_name[item] if isinstance(item, str) else item
                row = _row(host)
                if row:
                    join[row[0]] = row[1]
    except Exception:
        # profile face unreadable: never cache a failure state (the file may
        # reappear), attribute once per failure spell through log().
        _SPLIT_PROFILE_CACHE["key"] = None
        _SPLIT_PROFILE_CACHE["mtime"] = None
        _SPLIT_PROFILE_CACHE["map"] = {}
        if prof_path not in _SPLIT_PROFILE_WARNED:
            _SPLIT_PROFILE_WARNED.add(prof_path)
            log("split profile unreadable: %s - card exclusion join table "
                "empty (fail-open)" % prof_path)
        return {}
    try:
        mtime = os.path.getmtime(prof_path)
    except OSError:
        mtime = None
    _SPLIT_PROFILE_CACHE["key"] = prof_path
    _SPLIT_PROFILE_CACHE["mtime"] = mtime
    _SPLIT_PROFILE_CACHE["map"] = join
    _SPLIT_PROFILE_WARNED.discard(prof_path)
    return join


def llm_resident_on(gpu_uuid, log_fn):
    """Three-state probe: is an LLM-family process resident on gpu_uuid NOW?

    One-shot read-only `nvidia-smi --query-compute-apps` (the ONLY
    nvidia-smi subcommand in this file: zero write flags, zero kill) taken
    at most once per relaunch-block cycle of a D-segment host - steady
    state = zero probes = 现算可负担白纸. process_name basename
    prefix-matched against LLM_PROCESS_FAMILIES x gpu_uuid literal
    equality. Three states: (process_name, pid) = resident (truthy);
    False = clean answer, no LLM on that card; None = probe itself failed
    (missing nvidia-smi / timeout / unparseable output) = fail-open input
    in card_exclusion_block, NEVER folded into "absent". log_fn is kept
    for probe-attribution symmetry; the throttled attribution lines go
    through card_exclusion_block (single _due-gated funnel), so this leg
    stays silent and a broken nvidia-smi cannot spam the log at cycle rate.
    """
    try:
        probe = subprocess.run(
            ["nvidia-smi",
             "--query-compute-apps=pid,process_name,gpu_uuid",
             "--format=csv"],
            capture_output=True, text=True,
            timeout=NVIDIASMI_QUERY_TIMEOUT_S)
        if probe.returncode != 0:
            return None
        lines = [l for l in (probe.stdout or "").strip().splitlines()
                 if l.strip()]
        if not lines:
            return None
        head = lines[0].lower()
        if ("pid" not in head or "process_name" not in head
                or "gpu_uuid" not in head):
            return None
        want = (gpu_uuid or "").strip()
        for line in lines[1:]:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) < 3:
                continue
            pid, name, uuid = parts[0], parts[1], parts[2]
            if uuid != want:
                continue
            base = name.replace("\\", "/").rsplit("/", 1)[-1].lower()
            if any(base.startswith(fam)
                   for fam in LLM_PROCESS_FAMILIES):
                try:
                    pid_out = int(pid)
                except (TypeError, ValueError):
                    pid_out = pid
                return (base, pid_out)
        return False
    except Exception:
        return None


def card_exclusion_block(svc, profile_map, log_fn, st, now=None):
    """Pre-launch judgement for ONE guarded entry -> (blocked, why).

    Only entries whose port joins a profile host carrying the D segment
    ("D" in services; surge ["D","T","V"] counts = 含 D 即判, 段位真源 =
    profile services, never the config/declaration role echo face) consult
    the probe. T/V-only hosts and join misses return (False, None) with
    ZERO probe calls = 禁面边界直证. Join miss additionally logs one
    throttled skip line (fail-open + observable; 新宿主安置纪律 = 入档案即
    入闸). Probe None = fail-open with one throttled named line. When
    blocked the caller `continue`s BEFORE touching last_launch/gens: the
    hold consumes neither cooldown nor generation = 节律顺延, the next
    guard cycle (watchdog_interval_s) retries naturally, no new cadence.
    """
    if now is None:
        now = time.monotonic()
    port = svc["port"]
    host = (profile_map or {}).get(port)
    if host is None:
        if _due(st, "cocap_nojoin", now, CARD_HOLD_LOG_EVERY_S):
            log_fn("guard[%s]: no profile host for port %d (card exclusion "
                   "skipped)" % (svc["name"], port))
        return False, None
    seg_services, gpu_uuid = host
    if "D" not in seg_services:
        return False, None
    try:
        resident = llm_resident_on(gpu_uuid, log_fn)
    except Exception:
        resident = None   # belt-and-braces fail-open: the probe leg itself
                          # must never be able to take the launch leg down
    if resident is None:
        if _due(st, "cocap_probe", now, CARD_HOLD_LOG_EVERY_S):
            log_fn("guard[%s]: card exclusion probe unavailable (fail-open)"
                   % svc["name"])
        return False, None
    if not resident:
        return False, None
    proc_name, pid = resident
    if _due(st, "cocap", now, CARD_HOLD_LOG_EVERY_S):
        log_fn("guard[%s]: card exclusion hold: LLM resident on %s "
               "(%s@pid=%s) - relaunch deferred"
               % (svc["name"], gpu_uuid, proc_name, pid))
    return True, ("LLM resident on %s (%s@pid=%s)"
                  % (gpu_uuid, proc_name, pid))


# ---- mem-pressure patrol leg (TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1) ----
# Runs ONLY on the port-UP path for family "comfyui": a live port says nothing
# about memory. State per service lives in the existing `states` dict
# (mem_* keys, _due precedent): consecutive over-threshold streak, stage
# 0/1/2 (alarm issued / /free broadcast, recheck pending), last sample and
# action stamps. No new disk state, no cooldown/gens consumption, no
# SAFELOAD fail counting — the port-DOWN relaunch leg is untouched.
# Zero process actions by design: the only actuator is the HTTP /free POST
# (system-level fallback, ticket §〇). The "restart" tier caps at an
# escalated alarm — in-flight work is invisible to this process.
MEM_PRESSURE_LOG_EVERY_S = GUARD_ALARM_LOG_EVERY_S


def _mem_ws(st):
    """Working Set GiB of the child WE launched, when one is on record.

    st["proc"] is only set for our own children; externally launched hosts
    have no pid here (and port->pid lookup is banned), so WS stays absent
    and only the system-available criterion drives the leg.
    """
    proc = st.get("proc")
    pid = getattr(proc, "pid", None) if proc is not None else None
    return proc_working_set_gb(pid) if pid else None


def _mem_reset(st):
    st["mem_streak"] = 0
    st["mem_stage"] = 0
    st["mem_action_at"] = None
    st["mem_probe_logged"] = False
    st["mem_guard_logged"] = False
    st["mem_esc_logged"] = False


def mem_pressure_probe(svc, st, log_fn, now, settings):
    """One sample + stage judgement for one port-UP comfyui entry.

    settings = (enabled, sample_s, consecutive_n, recheck_s) from
    read_mem_pressure_settings. Reads through the module-level probe
    functions so selftests can monkeypatch them. Never raises: any
    unexpected error is swallowed so the port guard loop keeps running.
    """
    try:
        enabled, sample_s, need_n, recheck_s = settings
        if not enabled or svc.get("family") != "comfyui":
            return
        if svc.get("mem_pressure_enabled") is False:
            return
        last = st.get("mem_last_sample")
        if last is not None and now - last < sample_s:
            return
        st["mem_last_sample"] = now
        pad = safety_pad_gb()
        if pad is None:
            if _due(st, "memguard", now, MEM_PRESSURE_LOG_EVERY_S) \
                    or st.get("mem_guard_logged") is not True:
                st["mem_guard_logged"] = True
                log_fn("GUARD MEM-PRESSURE: %s:%d safety pad unreadable "
                       "(safety lines yaml) - mem patrol disabled (fail-open)"
                       % (svc["name"], svc["port"]))
            return
        avail = system_avail_gb()
        if avail is None:
            if _due(st, "memprobe", now, MEM_PRESSURE_LOG_EVERY_S) \
                    or st.get("mem_probe_logged") is not True:
                st["mem_probe_logged"] = True
                log_fn("GUARD MEM-PRESSURE: %s:%d probe blind (avail read "
                       "failed) - no action (fail-open)"
                       % (svc["name"], svc["port"]))
            return
        if avail >= pad:
            _mem_reset(st)
            return
        # over threshold from here
        st["mem_streak"] = st.get("mem_streak", 0) + 1
        action = svc.get("mem_pressure_action", "alarm")
        stage = st.get("mem_stage", 0)
        if stage == 2:
            # recheck window after a /free broadcast
            last_action = st.get("mem_action_at")
            if last_action is None or now - last_action < recheck_s:
                return
            # recheck still over threshold: escalate once, cap at alarm.
            # The streak must be full again so one post-recheck sample
            # alone cannot re-escalate; afterwards stay escalated until
            # memory recovers.
            if st["mem_streak"] >= need_n:
                if _due(st, "memesc", now, MEM_PRESSURE_LOG_EVERY_S) \
                        or st.get("mem_esc_logged") is not True:
                    st["mem_esc_logged"] = True
                    log_fn("GUARD MEM-PRESSURE ESCALATED: %s:%d avail=%.2fGB "
                           "pad=%.2fGB (free broadcast issued, still over "
                           "threshold)"
                           % (svc["name"], svc["port"], avail, pad))
                st["mem_stage"] = 3
            return
        if stage == 3:
            return   # already escalated; wait for recovery
        if st["mem_streak"] < need_n:
            return
        # full streak: first-level alarm (first occurrence always logs;
        # repeats stay _due-throttled)
        if _due(st, "memalarm", now, MEM_PRESSURE_LOG_EVERY_S) \
                or stage == 0:
            ws = _mem_ws(st)
            log_fn("GUARD MEM-PRESSURE: %s:%d avail=%.2fGB pad=%.2fGB "
                   "ws=%s" % (svc["name"], svc["port"], avail, pad,
                              "%.2fGB" % ws if ws is not None else "-"))
        if action == "alarm":
            st["mem_stage"] = 1
            return
        # free / restart tiers: one system-level /free broadcast, then
        # the recheck stage. "restart" deliberately has no execution leg
        # beyond this — it caps at the escalated alarm above.
        mem_pressure_action(svc, st, log_fn, now)
        st["mem_stage"] = 2
        st["mem_action_at"] = now
    except Exception:
        pass   # fail-open: the probe leg never takes the port guard down


def mem_pressure_action(svc, st, log_fn, now):
    """Broadcast one system-level /free to the host (POST /free).

    Payload mirrors the gateway's own _free shape. Exceptions are swallowed
    with a throttled attribution line; this function never touches any
    process (no launch, no kill) — the restart tier shares this body only.
    """
    try:
        from urllib.request import build_opener, ProxyHandler, Request
        opener = build_opener(ProxyHandler({}))
        req = Request(
            "http://127.0.0.1:%d/free" % svc["port"],
            data=json.dumps({"unload_models": True,
                             "free_memory": True}).encode("utf-8"),
            method="POST")
        opener.open(req, timeout=3.0)
    except Exception as exc:
        if _due(st, "memfree", now, MEM_PRESSURE_LOG_EVERY_S):
            log_fn("GUARD MEM-PRESSURE: %s:%d /free broadcast failed: %s: %s"
                   % (svc["name"], svc["port"], type(exc).__name__, exc))


def guard_cycle(services, states, log_fn, cooldown, now, gens=None,
                fail_n=DEFAULT_FAIL_ALARM_N,
                mem_settings=(False, DEFAULT_INTERVAL_S,
                              MEM_PRESSURE_DEFAULT_N,
                              MEM_PRESSURE_DEFAULT_RECHECK_S)):
    """One probe/relaunch pass over all guard_services entries.

    rev17f rules:
      * a child we launched that is still ALIVE but has not opened its port
        yet is never launched twice (the port opens when loading finishes);
      * the RAM steady-state gate is keyed on DEPENDENCY GENERATION, not on
        "first launch". Whenever the watchdog relaunches a dependency (the
        engine on 8787, the proxy on 8080, or another guarded service), that
        port's generation moves forward. A service whose synced generation is
        behind must wait for the dependency to come up AND stay stable for
        stabilize_s before it starts - so "both backends died and were
        restarted together" still gets the ordered, non-competing start and
        ComfyUI only comes up after the LLM backend has reached steady state;
      * a dependency that never comes up HOLDS by default
        (dep_timeout_action=launch opts back into launching anyway).

    SAFELOAD-1 腿二 (TK-OPS-SAFELOAD-20261220-1): `fail_n` = consecutive
    relaunch failures that raise one named GUARD ALARM line per service.
    Every "port down + cooldown passed + relaunch issued" counts one; any
    cycle where the port is UP clears the streak; the escalation repeat is
    _due-throttled (GUARD_ALARM_LOG_EVERY_S). Healthy paths stay silent
    (反向不落码, LLMCOCAP precedent). The card-exclusion hold path sits
    BEFORE the counter = a deferred relaunch is not a failed relaunch.
    """
    if gens is None:
        gens = {}
    for svc in services:
        if not svc.get("enabled", True):
            continue   # switched off in the list: planned downtime, hands off
        st = states.setdefault(svc["name"], {"last_launch": None,
                                             "dep_met_at": None,
                                             "waiting_since": None,
                                             "gen_pending": None,
                                             "synced_gen": None,
                                             "proc": None,
                                             "fails": 0})
        if port_is_up(LEDGER_HOST, svc["port"]):
            st["proc"] = None
            st["fails"] = 0      # 端口见上＝连败清零（SAFELOAD 腿二）
            mem_pressure_probe(svc, st, log_fn, now, mem_settings)
            continue
        cd = svc["cooldown_s"] if svc["cooldown_s"] is not None else cooldown
        # ---- dependency-generation gate: RAM race guard ----
        dep_port = svc["wait_for"]
        if dep_port:
            dep_gen = gens.get(dep_port, 0)
            if st["synced_gen"] != dep_gen:
                if dep_gen == 0 and port_is_up(LEDGER_HOST, dep_port):
                    # New watchdog shift, dependency already running: it was
                    # never relaunched THIS shift (gen 0), so the boot ordering
                    # was satisfied by whoever booted it. A fresh shift must
                    # NOT owe a retroactive stabilize window (user ruling
                    # 2026-11-24: LLM backend never restarted, no stabilize
                    # debt). Backdate dep_met_at so the stabilize check below
                    # is already satisfied and we fall straight through to
                    # launch (first patch reset fields but fell into the
                    # dep_met_at branch and still owed the window).
                    st["synced_gen"] = dep_gen
                    st["gen_pending"] = None
                    st["dep_met_at"] = now - svc["stabilize_s"]
                    st["waiting_since"] = None
                elif st["gen_pending"] != dep_gen:
                    st["gen_pending"] = dep_gen
                    st["dep_met_at"] = None
                    st["waiting_since"] = now
                if st["dep_met_at"] is None:
                    if port_is_up(LEDGER_HOST, dep_port):
                        st["dep_met_at"] = now
                        log_fn("guard[%s]: dep %d up (gen %d); stabilize "
                               "%.0fs before launch"
                               % (svc["name"], dep_port, dep_gen,
                                  svc["stabilize_s"]))
                        continue
                    if now - st["waiting_since"] >= svc["wait_timeout_s"]:
                        if svc.get("dep_timeout_action") == "launch":
                            if _due(st, "dep", now, 120):
                                log_fn("guard[%s]: dep %d still down after "
                                       "%.0fs - launching anyway "
                                       "(dep_timeout_action=launch)"
                                       % (svc["name"], dep_port,
                                          svc["wait_timeout_s"]))
                        else:
                            if _due(st, "dep", now, 120):
                                log_fn("guard[%s]: dep %d still down after "
                                       "%.0fs - holding (dependency first, "
                                       "RAM race guard); set "
                                       "dep_timeout_action=launch to override"
                                       % (svc["name"], dep_port,
                                          svc["wait_timeout_s"]))
                            continue
                    else:
                        continue
                elif now - st["dep_met_at"] < svc["stabilize_s"]:
                    continue
                else:
                    st["synced_gen"] = dep_gen
        # ---- never double-launch a child that is still loading ----
        if child_alive(st.get("proc")):
            if _due(st, "alive", now, 60):
                log_fn("guard[%s]: port %d still closed but our child pid=%d "
                       "is alive (loading); skip relaunch"
                       % (svc["name"], svc["port"], st["proc"].pid))
            continue
        # ---- launch target must exist on disk (2026-12-05): while a package
        #      directory is being renamed/deployed the path is simply absent.
        #      That is a MISSING TARGET, not a crash: CreateProcess used to
        #      raise NotADirectoryError (WinError 267) and print a traceback
        #      every cycle. Now we say it once per 5 min and re-check later.
        tgt = svc.get("cwd") or ""
        if tgt and not os.path.isdir(tgt):
            if _due(st, "tgt", now, 300):
                log_fn("guard[%s]: launch target missing: %s "
                       "(not relaunching until it appears)"
                       % (svc["name"], tgt))
            continue
        if st["last_launch"] is None or now - st["last_launch"] >= cd:
            # ---- LLM x D-segment same-card exclusion (TK-FEAT-LLMCOCAP-20261219-1,
            #      user L2 ruling DEC-HOST-2026-12-19-SAMEGATE-ADJ): pre-beat of
            #      the cooldown-passed block, BEFORE the GUARD DOWN line. rev-2
            #      pin: family "llm" entries skip the judgement AT THIS LINE
            #      (反向不落码 = zero card_exclusion_block calls, zero new lines
            #      on the LLM relaunch path). blocked = continue: st["last_launch"]
            #      stays put and gens untouched = the hold consumes neither the
            #      cooldown nor a generation = 节律顺延, the next guard cycle
            #      retries naturally (no new cadence). ----
            if svc.get("family") != "llm":
                _cocap_blocked, _cocap_why = card_exclusion_block(
                    svc, split_profile_face(), log_fn, st, now)
                if _cocap_blocked:
                    continue
            log_fn("GUARD DOWN: %s:%d (%s) refused connection -> relaunch "
                   "via its launch script"
                   % (LEDGER_HOST, svc["port"], svc["name"]))
            try:
                st["proc"] = launch_guarded(svc, log_fn)
            except Exception as exc:
                st["proc"] = None
                log_fn("guard[%s]: relaunch failed: %s: %s"
                       % (svc["name"], type(exc).__name__, exc))
            st["last_launch"] = now
            gens[svc["port"]] = gens.get(svc["port"], 0) + 1
            # ---- consecutive-failure alarm (SAFELOAD-1 腿二) ----
            # 发起重拉即计一（CreateProcess 层败与「拉得起但秒死」同计＝两者
            # 在下一拍都落成端口恒下＝本计数正是让两种形态可分辨的那条线）。
            # 达阈值出具名升级行＝_due 节流复报（同档 120s＝CARD_HOLD 先例）。
            st["fails"] = st.get("fails", 0) + 1
            if fail_n and st["fails"] >= fail_n \
                    and _due(st, "alarm", now, GUARD_ALARM_LOG_EVERY_S):
                log_fn("GUARD ALARM: %s:%d relaunch failed %d consecutive"
                       % (svc["name"], svc["port"], st["fails"]))
        else:
            log_fn("GUARD DOWN: %s:%d (%s) still down; relaunch in cooldown, "
                   "skip" % (LEDGER_HOST, svc["port"], svc["name"]))


def port_is_up(host, port, timeout=PROBE_TIMEOUT_S):
    """Return True when a raw TCP connect to host:port succeeds.

    Uses socket.connect_ex instead of urllib so HTTP_PROXY / a broken proxy
    cannot make a healthy local port look down (or vice versa).
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        return sock.connect_ex((host, port)) == 0
    except OSError:
        return False
    finally:
        try:
            sock.close()
        except OSError:
            pass


def wait_cycle(seconds, flag_path, state, log_fn):
    """Sleep `seconds`, but wake immediately if the relaunch flag is touched."""
    deadline = time.monotonic() + seconds
    while True:
        remain = deadline - time.monotonic()
        if remain <= 0:
            return False
        try:
            mtime = os.path.getmtime(flag_path)
            if mtime != state[0]:
                state[0] = mtime
                log_fn("wake flag touched -> probing now")
                return True
        except OSError:
            pass
        time.sleep(min(WAKE_POLL_S, remain))


def split_cmd(text):
    """Split a command line without eating backslashes in Windows paths.

    shlex.split(posix=True) treats a backslash as an escape and corrupts
    Windows paths that contain them; on Windows use posix=False and strip
    the retained quotes.
    """
    toks = shlex.split(text, posix=(os.name != "nt"))
    out = []
    for tok in toks:
        if len(tok) >= 2 and tok[0] == tok[-1] and tok[0] in ('"', "'"):
            tok = tok[1:-1]
        out.append(tok)
    return out


def launch_ledger(args, log_fn):
    """Start collector_proxy.py detached from this process and from any console.

    Production never passes --launch-cmd; the selftest uses it to point at a
    fake service on a temporary port. sys.executable is the interpreter running
    this watchdog, which is correct on every OS and survives Python upgrades.
    """
    via_script = None
    if args.launch_cmd:
        cmd = split_cmd(args.launch_cmd)
    else:
        via_script = read_proxy_launch(args.config)
        cmd = (via_script["cmd"] if via_script
               else [sys.executable, resolve_collector(args.config),
                     "--config", args.config])
    log_path = args.log or LOG_PATH
    # The child's console output gets its own file. Sharing the watchdog log
    # meant every client that aborted mid-request made socketserver dump a
    # traceback into it, burying the probe/relaunch lines an operator reads
    # first. Destination: <log dir>/collector-proxy.log.
    child_log = os.path.join(os.path.dirname(log_path) or ".", CHILD_LOG_NAME)
    logf = open(child_log, "a", encoding="utf-8")
    # Windows: CREATE_NEW_CONSOLE (no redirected handles - cmd dies with
    # "命令语法不正确" when a new console is combined with redirected std
    # handles, verified 2026-12-06). The titled console window is the log
    # surface for the service. On POSIX, start a NEW SESSION so the child
    # leaves our process group; std stays on the child log file there.
    # The parameter is POSIX-only, so it is never passed on Windows.
    popen_kwargs = {
        # via_script["cwd"] or HERE (same shape as launch_guarded): hardcoding
        # HERE resolved a relative bat in the proxy_launch key against gateway/
        # -> cmd rc=1 -> relaunch death loop.
        "cwd": (via_script["cwd"] if via_script else HERE) or HERE,
        "stdin": subprocess.DEVNULL,
        "close_fds": True,
    }
    if os.name == "nt":
        popen_kwargs["creationflags"] = _CREATE_NEW_CONSOLE | _CREATE_NEW_PROCESS_GROUP
    else:
        popen_kwargs["start_new_session"] = True
        popen_kwargs["stdout"] = logf
        popen_kwargs["stderr"] = subprocess.STDOUT
    popen_kwargs["env"] = _child_env()   # GBK 崩溃链根治腿＝见 _child_env 注
    proc = subprocess.Popen(cmd, **popen_kwargs)
    logf.close()   # POSIX: the child kept its own handle; the parent must not leak one
    log_fn(f"relaunch issued: pid={proc.pid} cmd={cmd!r}")
    return proc


def launch_engine(cwd, cmd, log_fn):
    """Start the engine (Strata/Basalt) detached, same discipline as the proxy.

    Every engine this watchdog starts is its own child; the port probe decides
    whether it is needed. No creation-flag code runs on non-Windows platforms.
    Console output goes to its own file (same separation discipline as
    collector-proxy.log: engine tracebacks must never bury the watchdog log).
    """
    log_path = LOG_PATH
    engine_log = os.path.join(os.path.dirname(log_path) or ".", ENGINE_LOG_NAME)
    logf = open(engine_log, "a", encoding="utf-8")
    popen_kwargs = {
        "cwd": cwd or HERE,
        "stdin": subprocess.DEVNULL,
        "close_fds": True,
    }
    if os.name == "nt":
        popen_kwargs["creationflags"] = _CREATE_NEW_CONSOLE | _CREATE_NEW_PROCESS_GROUP
    else:
        popen_kwargs["start_new_session"] = True
        popen_kwargs["stdout"] = logf
        popen_kwargs["stderr"] = subprocess.STDOUT
    popen_kwargs["env"] = _child_env()   # GBK 崩溃链根治腿＝见 _child_env 注
    proc = subprocess.Popen(cmd, **popen_kwargs)
    logf.close()   # POSIX only handle; on Windows std went to the new console
    log_fn(f"engine relaunch issued: pid={proc.pid} cmd={cmd!r}")
    return proc


def parse_args():
    ap = argparse.ArgumentParser(
        description="Token ledger watchdog (Strata/Basalt backends; team port follows config.json listen)")
    ap.add_argument("--config", default=CONFIG_PATH)
    ap.add_argument("--port", type=int, default=None,
                    help="override the team port; default follows config.json listen")
    ap.add_argument("--lock-port", type=int, default=None,
                    help="override the single-instance marker; default = watchdog_lock_port")
    ap.add_argument("--log", default=None)
    ap.add_argument("--lock-wait", type=float, default=0.0,
                    help="seconds to wait for the single-instance marker to free "
                         "up (zero-gap handoff between two watchdogs)")
    ap.add_argument("--launch-cmd", default=None,
                    help="selftest only: override the command used to relaunch")
    ap.add_argument("--cycles", type=int, default=0, help="0 = run forever")
    return ap.parse_args()


def apply_type_gate(services):
    """Roster mode (user ruling 2026-11-24): ONE config lists every candidate
    instance — LLM backends AND ComfyUI instances — each with an 0/1 `enabled`
    switch. Sequencing is type-level only:

      * family "llm": a backend the comfyui family must wait for;
      * family "comfyui": holds until the FIRST ENABLED llm entry is up and
        steady (60s); members within a family carry no order at all.

    No enabled llm entry = planned LLM downtime (e.g. night window frees the
    GPU for a DiT instance): the gate is waived — comfyui entries must not
    hold for an LLM nobody is bringing up. Entries are the single source of
    truth; gateways keep their old /watchlist endpoint but the watchdog no
    longer needs it (its role degrades to probe + forward for the NAS side).
    Mutates and returns `services`.
    """
    llm_ports = [s["port"] for s in services
                 if s.get("family") == "llm" and s.get("enabled", True)]
    gate = llm_ports[0] if llm_ports else None
    for svc in services:
        if svc.get("family") != "comfyui":
            continue
        if gate is not None and svc["port"] != gate:
            svc["wait_for"] = gate
            if svc["stabilize_s"] < 60.0:
                svc["stabilize_s"] = 60.0
        else:
            # planned LLM downtime (or self-reference): never hold
            svc["wait_for"] = None
    return services


def _install_crash_forensics(log_fn):
    """Never die silently: uncaught exceptions and fatal signals go to the
    watchdog log BEFORE the process exits (silent deaths 2026-11-23/24 were
    undiagnosable — log simply stopped mid-sentence with no traceback)."""
    import faulthandler, sys, threading, traceback
    def _hook(exc_type, exc, tb):
        try:
            log_fn("FATAL uncaught: " + "".join(
                traceback.format_exception(exc_type, exc, tb)).replace(
                    "\n", " | ").strip())
        except Exception:
            pass
        sys.__excepthook__(exc_type, exc, tb)
    sys.excepthook = _hook
    def _thread_hook(args):
        _hook(args.exc_type, args.exc_value, args.exc_traceback)
    if hasattr(threading, "excepthook"):
        threading.excepthook = _thread_hook
    try:
        fh = open(_CRASH_LOG_PATH, "a", encoding="utf-8")
        faulthandler.enable(file=fh)          # segfault / access violation
        faulthandler.register(signal.SIGTERM, file=fh, all_threads=True)
    except Exception:
        pass


def main():
    args = parse_args()
    args.config = os.path.abspath(os.path.expanduser(args.config))
    # Follow config.json `listen` / `watchdog_lock_port` by default, so changing
    # the team port in one place keeps the watchdog probing the right socket.
    # An explicit --port / --lock-port (used by the selftests) always wins.
    # Resolve BEFORE any log line or port_is_up() reads args.port.
    from paths import ports_from_config
    cfg_port, cfg_lock = ports_from_config(args.config, LEDGER_PORT, WATCHDOG_LOCK_PORT)
    if args.port is None:
        args.port = cfg_port
    if args.lock_port is None:
        args.lock_port = cfg_lock
    log_path = args.log or LOG_PATH
    log_fn = lambda m, **kw: log(m, log_path, **kw)
    flag_path = os.path.join(os.path.dirname(args.config), WAKE_FLAG_NAME)

    # Keep `lock` alive for the whole resident loop. Only one copy may probe.
    # With --lock-wait > 0 a replacement can wait for the current owner to exit
    # and take over without ever leaving 8080 unguarded.
    deadline = time.monotonic() + max(0.0, args.lock_wait)
    lock = None
    while True:
        candidate = socket.socket()
        try:
            candidate.bind((LEDGER_HOST, args.lock_port))
            lock = candidate
            break
        except OSError:
            candidate.close()
            if time.monotonic() >= deadline:
                log_fn(f"duplicate launch rejected (lock {args.lock_port} busy): "
                       f"another watchdog already runs, nothing to do pid={os.getpid()}")
                return 0
            time.sleep(0.25)

    interval, cooldown = read_settings(args.config)
    guard0, backend0, _, _, grace0, eport0 = read_engine_settings(args.config)
    log_fn(f"watchdog started; pid={os.getpid()}; probe={LEDGER_HOST}:{args.port}; "
           f"interval={interval:g}s (live from config); cooldown={cooldown:g}s; "
           f"python={sys.executable}; lock={args.lock_port}; wake={flag_path}")
    if guard0:
        log_fn(f"engine guard ON: backend={backend0 or 'unlabelled'} "
               f"probe={LEDGER_HOST}:{eport0} (from upstream); grace={grace0:g}s")
        # TK-UNIGW-WDGRACE-1 arm 1.5: the cycle loop bypasses this legacy block
        # whenever the guard_services roster already carries the engine port
        # (:1105-era line). The startup banner must say that up front, otherwise
        # "engine guard ON grace=Ns" misleads ops about who actually guards it.
        if eport0 in {x["port"] for x in read_guard_services(args.config)}:
            log_fn(f"engine guard: legacy engine block bypassed by guard_services "
                   f"roster on port {eport0}")
    else:
        log_fn("engine guard off (guard_engine not true in config)")
    services0 = read_guard_roster(args.config)
    states = {}
    watch_cache = {}
    config_dir = os.path.dirname(args.config)
    last_guard_names = None
    last_declined = None
    if services0:
        log_fn("guard_services: " + ", ".join(
            "%s:%d[%s%s%s]" % (s["name"], s["port"], s.get("use") or "-",
                              "/" + s["role"] if s.get("role") else "",
                              "/" + s["model"] if s.get("model") else "")
            for s in services0))
        if read_proxy_launch(args.config):
            log_fn("proxy relaunch route: via its launch script (proxy_launch)")
    os.makedirs(os.path.dirname(args.config), exist_ok=True)

    flag_state = [None]
    try:
        flag_state[0] = os.path.getmtime(flag_path)
    except OSError:
        flag_state[0] = 0.0
    last_launch = 0.0
    last_settings = (interval, cooldown)
    _install_crash_forensics(log_fn)
    # 0.0 = first heartbeat fires on the first loop pass (user ruling
    # 2026-12-23: heartbeat prints immediately at startup, then the same
    # console line updates in place every 600s). Unlike the grace init
    # below, this is deliberate: monotonic() on Windows does not start at
    # zero, so 0.0 here can only mean "never beaten yet" -> immediate first
    # beat, after which last_beat is refreshed to a real monotonic reading.
    last_beat = 0.0
    # None = never launched by this process: the first probe of each boot must
    # check immediately. time.monotonic() is NOT zero at process start on
    # Windows (fast-boot QPC offsets of hundreds of seconds were observed
    # 2026-11-22), so a 0.0 init silently inherits a fake grace window and
    # can suppress the engine relaunch for up to `grace` seconds after boot.
    last_engine_launch = None
    last_engine_proc = None
    engine_alive_log = {}
    last_engine_settings = None
    # port -> how many times the watchdog relaunched whatever
    # serves it. Guarded services must be re-synced after a bump.
    port_gens = {}
    cycle = 0
    while True:
        # Heartbeat: first beat immediately at startup, then one line every
        # 10 min while healthy (console line updates in place; file gets a
        # fresh line each beat). A log gap then localizes the death time of
        # silent watchdog deaths (2026-11-23/24).
        if time.monotonic() - last_beat >= 600:
            last_beat = time.monotonic()
            log_fn("heartbeat ok: probe %d up, guards=%d, cycle=%d"
                   % (args.port, len(states),
                      cycle), inplace=True)
        interval, cooldown = read_settings(args.config)
        if (interval, cooldown) != last_settings:
            log_fn(f"settings reloaded: interval={interval:g}s cooldown={cooldown:g}s")
            last_settings = (interval, cooldown)
        try:
            if port_is_up(LEDGER_HOST, args.port):
                # Healthy: stay silent, otherwise the log fills up every 5 s.
                pass
            else:
                now = time.monotonic()
                if now - last_launch >= cooldown:
                    log_fn(f"DOWN: {LEDGER_HOST}:{args.port} refused connection -> relaunch ledger")
                    launch_ledger(args, log_fn)
                    last_launch = now
                    port_gens[args.port] = port_gens.get(args.port, 0) + 1
                else:
                    log_fn(f"DOWN: {LEDGER_HOST}:{args.port} still down; relaunch in cooldown, skip")
        except Exception:
            log_fn(f"watchdog loop ERROR: {traceback.format_exc()}")
        # ---- engine guard (rev17d; default off = nothing below ever runs) ----
        try:
            guard, backend, ecmd, ecwd, grace, eport = read_engine_settings(args.config)
            # roster mode (2026-11-24): when guard_services already carries an
            # entry for the engine port, the engine is guarded as a normal
            # roster item — skip the legacy engine block so nothing ever
            # double-launches it.
            if guard and ecmd and eport in {x["port"] for x in read_guard_services(args.config)}:
                guard = False
            if guard and ecmd:
                if (guard, backend, eport) != last_engine_settings:
                    log_fn(f"engine guard settings: backend={backend or 'unlabelled'} "
                           f"probe={LEDGER_HOST}:{eport}")
                    last_engine_settings = (guard, backend, eport)
                if not port_is_up(LEDGER_HOST, eport):
                    now = time.monotonic()
                    if child_alive(last_engine_proc):
                        if _due(engine_alive_log, "engine", now, 60):
                            log_fn(f"engine down ({backend or '?'}:{eport}) but our "
                                   f"child pid={last_engine_proc.pid} is alive and "
                                   f"still loading; skip relaunch")
                    else:
                        # TK-UNIGW-WDGRACE-1 arm 1 (000-repo 1b2036b shape): this
                        # else-arm is only ever reachable with the port DOWN and no
                        # child of ours alive = an external kill. A launch grace
                        # window has no legal use there: the slow-load protection
                        # is carried entirely by the child_alive branch above. So
                        # inside the grace window we name the skip of grace and
                        # fall straight through to the cooldown judgement below
                        # (relaunch delay bound: cooldown + cycle interval).
                        if last_engine_launch is not None and now - last_engine_launch < grace:
                            left = grace - (now - last_engine_launch)
                            log_fn(f"engine down ({backend or '?'}:{eport}) child dead: "
                                   f"grace not applicable, {left:g}s of launch grace skipped")
                        if last_engine_launch is None or now - last_engine_launch >= cooldown:
                            log_fn(f"ENGINE DOWN: {LEDGER_HOST}:{eport} refused connection "
                                   f"-> relaunch ({backend or 'unlabelled'})")
                            last_engine_proc = launch_engine(ecwd, ecmd, log_fn)
                            last_engine_launch = now
                            port_gens[eport] = port_gens.get(eport, 0) + 1
                        else:
                            log_fn(f"ENGINE DOWN: {LEDGER_HOST}:{eport} still down; "
                                   f"relaunch in cooldown, skip")
        except Exception:
            log_fn(f"engine guard ERROR: {traceback.format_exc()}")
        # ---- guard_services (rev17c): every entry probed and relaunched
        # through its OWN launch script; config read fresh every cycle.
        # S-6 two-level roster: the top-level face stays first-come; plugin
        # declarations (backend_plugins[*].guard_entries) are merged behind
        # it in declaration order (order pin = no resort), and entries that
        # collide by name or port with an already-guarded entry are declined
        # (零双守 first-come, GUARDDECL transition window). ----
        try:
            services, declined = merge_declared_guard_entries(
                read_guard_services(args.config), args.config)
            if declined != last_declined:
                for owner, name, port, why in declined:
                    log_fn("guard-decl: %s (%s) declined: %s %s:%d already "
                           "guarded (first-come, zero double-guard)"
                           % (name, owner, why, LEDGER_HOST, port))
                last_declined = declined
            # ---- watchlist hand-off (OPS-1123-HOSTSUP rev2): doors that
            # publish watch_url hand the watchdog THEIR family list.
            noww = time.monotonic()
            extra = []
            for door in services:
                url = door.get("watch_url")
                if not url or door.get("enabled", True) is False:
                    continue   # door switched off: its family list is off too
                cache = watch_cache.setdefault(door["name"],
                                               {"t": 0.0, "list": None})
                if port_is_up(LEDGER_HOST, door["port"]) and (
                        noww - cache["t"] >= WATCHLIST_REFRESH_S
                        or cache["list"] is None):
                    got = fetch_watchlist(url, config_dir, log_fn)
                    if got is not None:
                        cache["t"] = noww
                        cache["list"] = got
                if cache["list"]:
                    for e in cache["list"]:
                        e = dict(e)
                        # NOTE: _validate_guard_item always materialises the
                        # "family" key (None when absent), so setdefault never
                        # fires — comfy-A/B slipped the type-level LLM-first
                        # gate on boot 2026-11-24 01:25:48 and launched while
                        # 8787 was still down. Backfill on falsy, not on
                        # missing key.
                        if not e.get("family"):
                            e["family"] = door.get("family")
                        extra.append(e)
            services = services + extra
            # ---- type-level safe boot (roster mode, user ruling 2026-11-24):
            # the ONLY sequencing the watchdog holds. A "comfyui"-family
            # entry starts only after an ENABLED "llm"-family roster entry is
            # up and steady. No enabled LLM entry = planned LLM downtime
            # (night DiT swap): the gate is waived entirely.
            apply_type_gate(services)
            names = [(s["name"], s["port"]) for s in services]
            if names != last_guard_names:
                if last_guard_names is not None:
                    log_fn("guard_services reloaded: " + ", ".join(
                        "%s:%d[%s%s]" % (n, p, e.get("use") or "-",
                                         "/" + e["role"] if e.get("role") else "")
                        for (n, p), e in zip(names, services)))
                last_guard_names = names
            if services:
                guard_cycle(services, states, log_fn, cooldown,
                            time.monotonic(), port_gens,
                            read_fail_alarm_n(args.config),
                            read_mem_pressure_settings(args.config))
        except Exception:
            log_fn(f"guard_services ERROR: {traceback.format_exc()}")
        cycle += 1
        if args.cycles and cycle >= args.cycles:
            log_fn(f"selftest: {cycle} cycles done, exiting")
            return 0
        wait_cycle(interval, flag_path, flag_state, log_fn)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
r"""Regression selftest for ledger_watchdog.py (temporary ports only).

Never touches production 8080 / 43176 / 43177. Spins up a fake listener on a
free loopback port, points the watchdog at it via --launch-cmd, and checks the
two 2026-11-09 hardening features: live interval reload and instant wake flag.

Run:  python usage/selftest_watchdog.py
"""
import ast
import hashlib
import importlib.util
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import types
from datetime import datetime
import time

# Resolve from this file: works unchanged on Windows / Linux / macOS.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> project root
WD_SCRIPT = os.path.join(ROOT, "gateway", "ledger_watchdog.py")
PORT = 19080
EPORT = 19090
LOCK = 43976
KILL_SIG = getattr(signal, "SIGKILL", 9)
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-52s %s" % ("PASS" if ok else "FAIL", name, detail))


def port_up(port, timeout=0.3):
    s = socket.socket()
    s.settimeout(timeout)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    except OSError:
        return False
    finally:
        try:
            s.close()
        except OSError:
            pass


FAKE_SERVICE = r'''
import os, socket, sys, time
port = int(sys.argv[1]); pidfile = sys.argv[2]
with open(pidfile, "a", encoding="utf-8") as f:
    f.write(str(os.getpid()) + "\n")
s = socket.socket()
s.bind(("127.0.0.1", port))
s.listen(8)
while True:
    time.sleep(1)
'''

# TK-UNIGW-WDGRACE-1 arm 4 case B: a slow loader. Our child stays ALIVE while
# the port stays closed for 8s (model-loading shape): the child_alive branch
# must skip every relaunch inside that window.
FAKE_SLOW_SERVICE = r'''
import os, socket, sys, time
port = int(sys.argv[1]); pidfile = sys.argv[2]
with open(pidfile, "a", encoding="utf-8") as f:
    f.write(str(os.getpid()) + "\n")
time.sleep(8)
s = socket.socket()
s.bind(("127.0.0.1", port))
s.listen(8)
while True:
    time.sleep(1)
'''


def main():
    tmp = tempfile.mkdtemp(prefix="wd-selftest-")
    cfg = os.path.join(tmp, "config.json")
    fake = os.path.join(tmp, "fake_service.py")
    pidfile = os.path.join(tmp, "fake.pid")
    wdlog = os.path.join(tmp, "watchdog.log")
    flag = os.path.join(tmp, "relaunch-now.flag")
    with open(fake, "w", encoding="utf-8") as f:
        f.write(FAKE_SERVICE)

    def write_cfg(**kw):
        with open(cfg, "w", encoding="utf-8") as f:
            json.dump(kw, f)

    def wdlog_text():
        try:
            with open(wdlog, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return ""

    def fake_pids():
        try:
            with open(pidfile, encoding="utf-8") as f:
                return [int(x) for x in f.read().split()]
        except (OSError, ValueError):
            return []

    spec = importlib.util.spec_from_file_location("wd", WD_SCRIPT)
    wd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wd)
    # TK-UNIGW-WDGRACE-1 arm 2 pin: the labelled read_* legs call the
    # module-level log(); the unit leg must never append to the production
    # watchdog log -> point LOG_PATH into this throwaway dir first.
    unitlog = os.path.join(tmp, "unit-leg.log")
    wd.LOG_PATH = unitlog

    print("=== unit checks ===")
    write_cfg()
    rec("default interval/cooldown = 5/5", wd.read_settings(cfg) == (5.0, 5.0),
        str(wd.read_settings(cfg)))
    write_cfg(watchdog_interval_s=2, watchdog_relaunch_cooldown_s=1)
    rec("config values are read live", wd.read_settings(cfg) == (2.0, 1.0),
        str(wd.read_settings(cfg)))
    write_cfg(watchdog_interval_s=0, watchdog_relaunch_cooldown_s=99999)
    rec("out-of-range values fall back", wd.read_settings(cfg) == (5.0, 5.0),
        str(wd.read_settings(cfg)))
    with open(cfg, "w", encoding="utf-8") as f:
        f.write("{ broken json")
    rec("broken config does not crash", wd.read_settings(cfg) == (5.0, 5.0))
    rec("port_is_up on a closed port is False", wd.port_is_up("127.0.0.1", PORT) is False)

    print("=== bounded-value attribution checks (TK-UNIGW-WDGRACE-1 arm 2) ===")
    # Fresh section baseline: truncate the redirected unit log and clear the
    # rate-limit holder, so every count below only sees this section's lines.
    with open(unitlog, "w", encoding="utf-8"):
        pass
    wd._CFG_WARN_HOLDER.clear()

    def unitlog_text():
        try:
            with open(unitlog, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return ""

    def out_of_range_lines():
        return [l for l in unitlog_text().splitlines()
                if "config out of range" in l]

    # engine_grace_s=301 sits one step past MAX_S: must fall back to 120 AND
    # name the key + raw value + range (label/面值/值域三要素).
    wd._CFG_WARN_HOLDER.clear()
    write_cfg(guard_engine=True, engine_grace_s=301)
    g, _, _, _, grace_val, _ = wd.read_engine_settings(cfg)
    rec("grace 301 -> fallback 120 (semantics unchanged)",
        grace_val == 120.0, str(grace_val))
    lines = out_of_range_lines()
    rec("out-of-range arm logs label+raw+range+fallback",
        len(lines) == 1 and "engine_grace_s=301" in lines[0]
        and "outside [1,300]" in lines[0] and "using fallback 120" in lines[0],
        lines[0] if lines else "no line")
    # rate limit: same (label, raw) combination in a later cycle -> one line only
    wd.read_engine_settings(cfg)
    wd.read_engine_settings(cfg)
    rec("same (label,raw) capped at one line per window",
        len(out_of_range_lines()) == 1, "lines=%d" % len(out_of_range_lines()))
    # changed combination logs again immediately
    write_cfg(guard_engine=True, engine_grace_s="not-a-number")
    wd.read_engine_settings(cfg)
    lines = out_of_range_lines()
    rec("non-numeric arm logs too (new combo not suppressed)",
        len(lines) == 2 and "engine_grace_s='not-a-number'" in lines[1],
        lines[1] if len(lines) > 1 else "no new line")
    # in-range value: negative control, zero new lines
    n_before = len(out_of_range_lines())
    write_cfg(guard_engine=True, engine_grace_s=300)
    _, _, _, _, grace_val, _ = wd.read_engine_settings(cfg)
    rec("boundary 300 stays legal, zero new warnings",
        grace_val == 300.0 and len(out_of_range_lines()) == n_before,
        str(grace_val))
    # svc cooldown_s out of range -> fallback None -> default chain attribution
    wd._CFG_WARN_HOLDER.clear()
    write_cfg(guard_services=[{
        "name": "arm2-svc", "port": 19199,
        "launch": {"cmd": [sys.executable, fake, "19199", os.path.join(tmp, "arm2.pid")]},
        "cooldown_s": 99999}])
    entries = wd.read_guard_services(cfg)
    rec("svc cooldown 99999 -> None + default-chain line visible",
        entries and entries[0]["cooldown_s"] is None
        and any("guard_services[arm2-svc].cooldown_s=99999" in l
                and "using default chain" in l for l in out_of_range_lines()),
        str(entries[0]) if entries else "entry dropped")
    write_cfg()   # reset: this section's fixture config must not leak onward

    print("=== roster type-gate checks (2026-11-24 ruling) ===")
    def _ent(name, port, family, enabled=1):
        return {"name": name, "port": port, "family": family,
                "enabled": enabled, "wait_for": None, "stabilize_s": 0.0}
    svc = [_ent("basalt", 8787, "llm"), _ent("comfy-A", 20003, "comfyui")]
    wd.apply_type_gate(svc)
    rec("enabled llm gates comfyui",
        svc[1]["wait_for"] == 8787 and svc[1]["stabilize_s"] >= 60.0,
        str(svc[1]))
    svc = [_ent("basalt", 8787, "llm", enabled=0),
           _ent("comfy-A", 20003, "comfyui")]
    wd.apply_type_gate(svc)
    rec("llm switched 0 -> gate waived for comfyui",
        svc[1]["wait_for"] is None, str(svc[1]))
    svc = [_ent("comfy-A", 20003, "comfyui"), _ent("comfy-B", 20004, "comfyui")]
    wd.apply_type_gate(svc)
    rec("no llm entry at all -> both waived, no order among members",
        svc[0]["wait_for"] is None and svc[1]["wait_for"] is None)
    svc = [_ent("dit", 20005, "comfyui")]
    wd.apply_type_gate(svc)
    rec("comfyui entry never waits for another comfyui entry",
        svc[0]["wait_for"] is None)

    print("=== two-level guard consumption leg (S-6/G6, MMDINT-20261214-1) ===")
    # Contract: DEC-HOST-2026-12-14-GUARDDECL + MMDINT-ADJ 裁三 (票 §①′).
    # Top-level guard_services = engine mode (unchanged face); plugin
    # declarations backend_plugins[*].guard_entries = plugin mode, merged
    # BEHIND the top-level roster in declaration order (order pin = zero
    # resort inside a plugin group); first-come collision law = a declared
    # entry colliding by name or port with an already-guarded entry is
    # declined (zero double-guard, GUARDDECL transition window).
    def _g(name, port, extra=None):
        e = {"name": name, "port": port,
             "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
             "family": "comfyui", "enabled": 1}
        if extra:
            e.update(extra)
        return e

    def _decl(pid, entries, gate=None):
        d = {"plugin_id": pid, "guard_entries": entries}
        if gate:
            d["business_gate"] = gate
        return d

    GATE8188 = {"route_prefixes": ["/history"], "method_scope": "x",
                "gate_target": "http://127.0.0.1:8188",
                "gate_serve": "http://127.0.0.1:8189"}

    # --- 申报顺序钉直证: within one plugin group and across groups the
    #     merged order is verbatim declaration order (no sort anywhere). ---
    write_cfg(guard_services=[],
              backend_plugins=[_decl("p-alpha",
                                     [_g("comfy-V6", 3001), _g("comfy-A", 1101),
                                      _g("comfy-B", 2001)]),
                               _decl("p-beta", [_g("comfy-Z", 4101)])])
    merged, declined = wd.merge_declared_guard_entries([], cfg)
    rec("declaration order is the pin: group kept verbatim (V6,A,B)",
        [e["name"] for e in merged] == ["comfy-V6", "comfy-A", "comfy-B",
                                        "comfy-Z"] and declined == [],
        str([(e["name"], e["port"]) for e in merged]))
    rec("group between-order = plugin declaration order (alpha then beta)",
        [e["port"] for e in merged[:3]] == [3001, 1101, 2001]
        and merged[3]["port"] == 4101)

    # --- 引擎模式条目零触直证: top-level entries pass through untouched
    #     (same objects order/values), declared groups land strictly behind. ---
    write_cfg(guard_services=[{"name": "llm-basalt", "port": 18787,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "llm", "enabled": 1},
                              {"name": "llm-strata", "port": 18788,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "llm", "enabled": 0}],
              backend_plugins=[_decl("p-alpha", [_g("comfy-A", 11101)])])
    top0 = wd.read_guard_services(cfg)
    merged, declined = wd.merge_declared_guard_entries(top0, cfg)
    rec("engine-mode entries byte-zero-touch (same order/values, no rewrite)",
        [(e["name"], e["port"], e["enabled"]) for e in merged[:2]]
        == [("llm-basalt", 18787, True), ("llm-strata", 18788, False)]
        and merged[2]["name"] == "comfy-A",
        str([(e["name"], e["port"]) for e in merged]))

    # --- guard_entries 缺位＝现势对等格: no declaration carries
    #     guard_entries -> roster == read_guard_services byte-identical. ---
    write_cfg(guard_services=[{"name": "llm-basalt", "port": 18787,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "llm", "enabled": 1}],
              backend_plugins=[{"plugin_id": "no-guard-face",
                                "business_gate": {"route_prefixes": ["/x"]}}])
    rec("no guard_entries -> roster identical to top-level face (现势对等)",
        wd.read_guard_roster(cfg) == wd.read_guard_services(cfg),
        str([e["name"] for e in wd.read_guard_roster(cfg)]))
    write_cfg(guard_services=[{"name": "llm-basalt", "port": 18787,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "llm", "enabled": 1}])
    rec("no backend_plugins key at all -> identical (缺位对等)",
        wd.read_guard_roster(cfg) == wd.read_guard_services(cfg))

    # --- 撞名处置白纸（先到先得＝顶层手填在岗窗口拒并入＝零双守）:
    #     same name AND same port collisions both declined, first-come keeps
    #     the earlier roster entry; after the hand-filled copy leaves the
    #     top-level face the declared entry takes over (对拍→删手填 order). ---
    write_cfg(guard_services=[{"name": "comfy-A", "port": 11101,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "comfyui", "enabled": 1}],
              backend_plugins=[_decl("p-alpha",
                                     [_g("comfy-A", 11101), _g("comfy-N", 11101)])])
    merged, declined = wd.merge_declared_guard_entries(
        wd.read_guard_services(cfg), cfg)
    rec("collision law (first-come): same-name declared entry declined",
        len(merged) == 1 and merged[0]["name"] == "comfy-A"
        and ("p-alpha", "comfy-A", 11101, "name") in declined,
        str(declined))
    rec("collision law: same-port different-name declined too (零双守)",
        ("p-alpha", "comfy-N", 11101, "port") in declined
        and len(merged) == 1, str(declined))
    write_cfg(guard_services=[],
              backend_plugins=[_decl("p-alpha", [_g("comfy-A", 11101)])])
    merged, declined = wd.merge_declared_guard_entries([], cfg)
    rec("after hand-filled face removed, declared entry takes over",
        len(merged) == 1 and merged[0]["name"] == "comfy-A" and not declined)

    # --- 8188 虚拟口禁探活直证: business_gate carries gate_target 8188 +
    #     gate_serve 8189, but the consumption leg reads ONLY
    #     guard_entries[].port - the roster never gains an entry on either
    #     gate port (virtual identity = bookkeeping, no probe/launch). ---
    write_cfg(guard_services=[],
              backend_plugins=[_decl("comfy-split-facade",
                                     [_g("comfy-A", 12101)], gate=GATE8188)])
    merged, declined = wd.merge_declared_guard_entries([], cfg)
    rec("gate_target/gate_serve ports never enter the guard roster (禁探活)",
        [e["port"] for e in merged] == [12101]
        and 8188 not in [e["port"] for e in merged]
        and 8189 not in [e["port"] for e in merged])
    src = open(WD_SCRIPT, encoding="utf-8").read()
    rec("code-face pin: no 8188/8189 port literal in watchdog",
        "8188" not in src and "8189" not in src)
    rec("code-face pin: consumption leg never reads gate keys",
        "gate_target" not in src and "gate_serve" not in src)

    # --- declared watch_url stripped (GUARDDECL: HTTP hand-off detour dead
    #     for own plugins; roster entry must not carry a hand-off URL). ---
    write_cfg(guard_services=[],
              backend_plugins=[_decl("p-alpha",
                                     [_g("comfy-A", 13101,
                                         {"watch_url": "http://127.0.0.1:13101"})])])
    merged, _ = wd.merge_declared_guard_entries([], cfg)
    rec("declared entry watch_url neutralised (申报组进册零 HTTP 交棒)",
        len(merged) == 1 and merged[0]["watch_url"] is None)

    # --- broken element: deep-gate drop per element (_validate_guard_item),
    #     never the whole group, never raises (两层各持不互侵). ---
    write_cfg(guard_services=[],
              backend_plugins=[_decl("p-alpha",
                                     [{"name": "bad-no-launch", "port": 14101},
                                      _g("comfy-OK", 14102)])])
    merged, _ = wd.merge_declared_guard_entries([], cfg)
    rec("bad declared element dropped alone, group survives (深度闸)",
        [e["name"] for e in merged] == ["comfy-OK"])
    write_cfg(guard_services=[], backend_plugins="not-a-list")
    rec("backend_plugins broken shape -> [] , roster undisturbed, no raise",
        wd.read_declared_guard_groups(cfg) == [])
    write_cfg(guard_services=[{"name": "llm-basalt", "port": 18787,
                               "launch": {"cmd": [sys.executable, "-c", "pass"],
                                          "cwd": tmp},
                               "family": "llm", "enabled": 1}],
              backend_plugins="not-a-list")
    rec("broken declarations never disturb top-level roster (现势不破)",
        [e["name"] for e in wd.read_guard_roster(cfg)] == ["llm-basalt"])


    print("=== engine guard unit checks (rev17) ===")
    write_cfg()
    g = wd.read_engine_settings(cfg)
    rec("engine guard default off", g[0] is False and g[2] is None, str(g[:3]))
    write_cfg(guard_engine=True)
    g = wd.read_engine_settings(cfg)
    rec("guard on without cmd stays off", g[0] is False, str(g[:3]))
    write_cfg(guard_engine=True, engine_backend="Basalt",
              upstream="http://127.0.0.1:19099/",
              engine_launch={"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
              engine_grace_s=7)
    g = wd.read_engine_settings(cfg)
    rec("guard parses backend/port/cwd/grace",
        g[0] is True and g[1] == "basalt" and g[3] == os.path.normpath(tmp)
        and g[4] == 7.0 and g[5] == 19099, str(g[1:]))
    write_cfg(guard_engine=True, upstream="http://host:7000/v1",
              engine_launch={"cmd": ["x"]})
    g = wd.read_engine_settings(cfg)
    rec("upstream trailing port parse with path", g[5] == 7000, str(g[5]))
    write_cfg(guard_engine=True, upstream="http://[::1]:8787",
              engine_launch={"cmd": ["x"]})
    g = wd.read_engine_settings(cfg)
    rec("upstream IPv6 bracket port parse", g[5] == 8787, str(g[5]))
    write_cfg(guard_engine=True, engine_launch={"cmd": ["ok", 123]})
    g = wd.read_engine_settings(cfg)
    rec("non-string cmd token -> guard stays off", g[0] is False, str(g[:3]))
    write_cfg(guard_engine=True, engine_launch={"cmd": []})
    g = wd.read_engine_settings(cfg)
    rec("empty cmd -> guard stays off", g[0] is False, str(g[:3]))
    with open(cfg, "w", encoding="utf-8") as f:
        f.write("{ broken json")
    g = wd.read_engine_settings(cfg)
    rec("broken config -> engine guard off, no crash", g[0] is False)

    logs = []
    state = [0.0]
    t0 = time.monotonic()
    woken = wd.wait_cycle(1.2, os.path.join(tmp, "absent.flag"), state, logs.append)
    rec("wait_cycle without flag sleeps full cycle", not woken and time.monotonic() - t0 >= 1.1,
        "%.2fs" % (time.monotonic() - t0))
    with open(flag, "w", encoding="utf-8") as f:
        f.write("wake")
    time.sleep(0.05)
    state = [0.0]
    t0 = time.monotonic()
    woken = wd.wait_cycle(3.0, flag, state, logs.append)
    rec("wake flag interrupts wait immediately", woken and time.monotonic() - t0 < 0.6,
        "%.2fs" % (time.monotonic() - t0))

    print("=== integration (temporary port %d, lock %d) ===" % (PORT, LOCK))
    write_cfg(watchdog_interval_s=2, watchdog_relaunch_cooldown_s=1)
    launch_cmd = '"%s" "%s" %d "%s"' % (sys.executable, fake, PORT, pidfile)
    wd_cmd = [sys.executable, WD_SCRIPT, "--config", cfg, "--port", str(PORT),
              "--lock-port", str(LOCK), "--log", wdlog, "--launch-cmd", launch_cmd]
    # Live/integration section: cleanup must run on every exit path.
    proc = None
    epidfile = None
    _pending_exc = None
    try:
        proc = subprocess.Popen(wd_cmd, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, close_fds=True)
        rec("watchdog process started", proc.poll() is None, "pid=%d" % proc.pid)

        ok = False
        for _ in range(40):
            if port_up(PORT):
                ok = True
                break
            time.sleep(0.2)
        rec("down port detected -> fake service relaunched", ok,
            "log=%s" % wdlog_text().strip().splitlines()[-1:] if wdlog_text() else "no log")
        rec("startup log shows live 2s interval", "interval=2s (live from config)" in wdlog_text())
        rec("relaunched pid is the fake service", bool(fake_pids()) and
            ("relaunch issued: pid=%d" % fake_pids()[-1]) in wdlog_text(),
            "fake pid=%s" % (fake_pids()[-1:] or "none"))

        # live reload: change the interval while the watchdog is running
        time.sleep(0.3)
        write_cfg(watchdog_interval_s=3, watchdog_relaunch_cooldown_s=1)
        reloaded = False
        for _ in range(20):
            if "settings reloaded: interval=3s" in wdlog_text():
                reloaded = True
                break
            time.sleep(0.3)
        rec("interval change takes effect without restart", reloaded)

        # duplicate watchdog must not run a second probe loop
        dup = subprocess.run(wd_cmd, capture_output=True, text=True, timeout=10)
        rec("second watchdog leaves quietly", "another watchdog already runs" in
            (dup.stdout + wdlog_text()), "rc=%d" % dup.returncode)

        # instant relaunch: kill fake, touch flag, expect a fast recovery
        time.sleep(1.2)                          # let the cooldown expire
        before = len(fake_pids())
        for pid in set(fake_pids()):
            try:
                os.kill(pid, KILL_SIG)
            except OSError:
                pass
        down = False
        for _ in range(20):
            if not port_up(PORT):
                down = True
                break
            time.sleep(0.1)
        rec("fake service stopped", down)
        with open(flag, "a", encoding="utf-8") as f:
            f.write("wake again\n")
        os.utime(flag, None)
        t0 = time.monotonic()
        back = False
        for _ in range(20):
            if port_up(PORT):
                back = True
                break
            time.sleep(0.1)
        rec("wake flag triggers fast relaunch", back and time.monotonic() - t0 < 1.5,
            "%.2fs" % (time.monotonic() - t0))
        rec("a new fake pid was issued", len(fake_pids()) > before,
            "%d -> %d" % (before, len(fake_pids())))

        print("=== engine guard integration (rev17, temporary port %d) ===" % EPORT)
        rec("startup log states guard was off by default",
            "engine guard off (guard_engine not true in config)" in wdlog_text())
        fake2 = os.path.join(tmp, "fake_engine.py")
        with open(fake2, "w", encoding="utf-8") as f:
            f.write(FAKE_SERVICE)
        epidfile = os.path.join(tmp, "engine.pid")
        # hot-enable: the RUNNING watchdog must pick this up next cycle, no restart
        # (grace widened 3->8 for the arm-4 A/B reshape: case A needs the kill and
        # the next probe (~interval=2s away) to stay inside the grace window.)
        write_cfg(watchdog_interval_s=2, watchdog_relaunch_cooldown_s=1,
                  guard_engine=True, engine_backend="basalt",
                  upstream="http://127.0.0.1:%d/" % EPORT,
                  engine_launch={"cmd": [sys.executable, fake2, str(EPORT), epidfile],
                                 "cwd": tmp},
                  engine_grace_s=8)
        guarded = False
        for _ in range(30):
            if "engine guard settings: backend=basalt" in wdlog_text():
                guarded = True
                break
            time.sleep(0.2)
        rec("guard hot-enabled from config without restart", guarded)
        ok = False
        for _ in range(40):
            if port_up(EPORT):
                ok = True
                break
            time.sleep(0.2)
        rec("down engine port -> fake engine launched", ok)
        rec("engine launch logged", "engine relaunch issued" in wdlog_text())

        # TK-UNIGW-WDGRACE-1 arm 4: A/B reshape. The previous pair here
        # ("engine relaunch suppressed inside grace" / "after grace a single
        # relaunch follows") pinned the arm-1 defect as expected behaviour and is
        # retired with the fix. Case A = external kill (child dead) inside the
        # grace window: grace NOT applicable -> named line + relaunch follows
        # within cooldown+interval (params 1s+2s; 3.5s budget = that bound + slack).
        def engine_pids():
            try:
                with open(epidfile, encoding="utf-8") as f:
                    return [int(x) for x in f.read().split()]
            except OSError:
                return []

        for pid in set(engine_pids()):
            try:
                os.kill(pid, KILL_SIG)
            except OSError:
                pass
        pids_pre_A = set(engine_pids())
        n0 = wdlog_text().count("engine relaunch issued")
        seen_A = False
        t0 = time.monotonic()
        while time.monotonic() - t0 < 5.0:
            txt = wdlog_text()
            if ("grace not applicable" in txt
                    and txt.count("engine relaunch issued") >= n0 + 1):
                seen_A = True
                break
            time.sleep(0.2)
        rec("case A: dead child inside grace -> grace skipped, relaunch follows",
            seen_A,
            "+%d relaunch(es) in %.2fs" % (
                wdlog_text().count("engine relaunch issued") - n0,
                time.monotonic() - t0))
        up_A = False
        for _ in range(20):
            if port_up(EPORT):
                up_A = True
                break
            time.sleep(0.2)
        rec("case A relaunched engine opened the port again", up_A)

        # Case B: slow loader (OUR child alive, port still closed) must never be
        # relaunched again during the load window (child_alive protection intact).
        # Fresh probe port EPORT2 so the slow child never races with case A's
        # engine: write the new config first (a cycle in the write->kill gap then
        # only hits the child_alive skip, never a relaunch), record the count,
        # then kill the live engine. Wait for case A's relaunch to register its
        # pid first (Windows interpreter startup can lag the "relaunch issued"
        # log line by up to ~1s; killing blind would miss it and case B would
        # ride on a still-alive fast child instead of the slow loader).
        EPORT2 = EPORT + 1
        fake3 = os.path.join(tmp, "fake_engine_slow.py")
        with open(fake3, "w", encoding="utf-8") as f:
            f.write(FAKE_SLOW_SERVICE)
        write_cfg(watchdog_interval_s=2, watchdog_relaunch_cooldown_s=1,
                  guard_engine=True, engine_backend="basalt",
                  upstream="http://127.0.0.1:%d/" % EPORT2,
                  engine_launch={"cmd": [sys.executable, fake3, str(EPORT2), epidfile],
                                 "cwd": tmp},
                  engine_grace_s=8)
        deadline = time.monotonic() + 4.0
        while time.monotonic() < deadline and not (set(engine_pids()) - pids_pre_A):
            time.sleep(0.2)
        n1 = wdlog_text().count("engine relaunch issued")
        for pid in set(engine_pids()):
            try:
                os.kill(pid, KILL_SIG)
            except OSError:
                pass
        launched = False
        for _ in range(25):
            if wdlog_text().count("engine relaunch issued") >= n1 + 1:
                launched = True
                break
            time.sleep(0.2)
        opened = False
        for _ in range(60):
            if port_up(EPORT2):
                opened = True
                break
            time.sleep(0.3)
        n2 = wdlog_text().count("engine relaunch issued")
        rec("case B: slow load keeps relaunch suppressed (child_alive leg)",
            launched and opened and n2 == n1 + 1
            and "still loading; skip relaunch" in wdlog_text(),
            "+%d relaunch(es) during the 8s load window" % (n2 - n1))
        rec("ledger fake survived the whole engine-guard test", port_up(PORT))

        print("=== proxy_launch route checks (OPS-1212-CONTITLE) ===")
        # V-2 fallback-safety lock: absent/broken proxy_launch key must keep the
        # direct launch route byte-identical (cmd list + popen cwd = HERE).
        # V-3 real-machine lock (nt only): the watchdog relaunches the ledger
        # through a RELATIVE-path .bat (production shape) with cwd from the key.
        class _Args:
            config = None
            launch_cmd = None
            log = None

        class _FakeProc:
            pid = 0

        def cap_launch(cfg_path):
            captured = []
            real_sub = wd.subprocess

            class _Shim:
                DEVNULL = real_sub.DEVNULL
                STDOUT = real_sub.STDOUT
                Popen = staticmethod(lambda cmd, **kw: (
                    captured.append((list(cmd), dict(kw))) or _FakeProc()))
            wd.subprocess = _Shim
            a = _Args()
            a.config = cfg_path
            a.log = wdlog
            try:
                wd.launch_ledger(a, lambda m: None)
            finally:
                wd.subprocess = real_sub
            return captured[0]

        def direct_cmd_eq(cmd, kw):
            return (cmd[0] == sys.executable
                    and os.path.normpath(cmd[1]) == os.path.normpath(
                        os.path.join(wd.HERE, "collector_proxy.py"))
                    and cmd[2:] == ["--config", cfg]
                    and kw.get("cwd") == wd.HERE
                    and kw.get("stdin") is not None
                    and kw.get("close_fds") is True)

        write_cfg()                                   # no proxy_launch key at all
        c, k = cap_launch(cfg)
        rec("no key -> direct cmd/cwd identical to pre-rev17c", direct_cmd_eq(c, k),
            repr(c[:2]))
        write_cfg(proxy_launch="not-a-dict")
        rec("proxy_launch non-dict -> read_proxy_launch None",
            wd.read_proxy_launch(cfg) is None)
        write_cfg(proxy_launch={"cmd": "not-a-list"})
        rec("proxy_launch cmd non-list -> None", wd.read_proxy_launch(cfg) is None)
        write_cfg(proxy_launch={"cmd": []})
        rec("proxy_launch empty cmd -> None", wd.read_proxy_launch(cfg) is None)
        write_cfg(proxy_launch={"cmd": ["cmd.exe", "/c", "  "]})
        rec("proxy_launch blank token -> None", wd.read_proxy_launch(cfg) is None)
        c, k = cap_launch(cfg)
        rec("broken key -> launch_ledger falls back to direct route",
            direct_cmd_eq(c, k), repr(c[:2]))

        print("=== proxy_launch real-bat integration (OPS-1212-CONTITLE, nt) ===")
        if os.name != "nt":
            print("   SKIP: bat-route real launch is a Windows-only shape")
        else:
            BPORT, BLOG = 19120, 43980
            bat_dir = os.path.join(ROOT, ".scratch", "OPS-1212-CONTITLE", "selftest")
            shutil.rmtree(bat_dir, ignore_errors=True)
            os.makedirs(bat_dir)
            blistener = os.path.join(bat_dir, "fake_listener.py")
            bpid = os.path.join(bat_dir, "fake.pid")
            btitle = os.path.join(bat_dir, "title.txt")
            bwdlog = os.path.join(bat_dir, "wd.log")
            bcfg = os.path.join(bat_dir, "config.json")
            title_txt = "[19120] OPS-1212 bat repro (\u5173\u6389=\u505c\u670d\u52a1)"
            listener_src = (
                "import ctypes, os, socket, sys, time\n"
                "port = int(sys.argv[1]); pidfile = sys.argv[2]; titlefile = sys.argv[3]\n"
                "with open(pidfile, 'a', encoding='utf-8') as f:\n"
                "    f.write(str(os.getpid()) + chr(10))\n"
                "try:\n"
                "    buf = ctypes.create_unicode_buffer(512)\n"
                "    ctypes.windll.kernel32.GetConsoleTitleW(buf, 512)\n"
                "    with open(titlefile, 'w', encoding='utf-8') as f:\n"
                "        f.write(buf.value)\n"
                "except Exception:\n"
                "    pass\n"
                "s = socket.socket()\n"
                "s.bind(('127.0.0.1', port))\n"
                "s.listen(8)\n"
                "while True:\n"
                "    time.sleep(1)\n")
            with open(blistener, "w", encoding="utf-8") as f:
                f.write(listener_src)
            # bat body: GBK + CRLF, spec-format title line (production shape).
            # cmd references the bat by a RELATIVE path: it only pops if
            # launch_ledger consumes via_script["cwd"] (the OPS-1212 fix).
            bat_lines = ["@echo off", "chcp 936 >nul",
                         "title " + title_txt,
                         '"%s" "%s" %d "%s" "%s"' % (
                             sys.executable, blistener, BPORT, bpid, btitle)]
            with open(os.path.join(bat_dir, "rel-start.bat"), "wb") as f:
                f.write("\r\n".join(bat_lines).encode("gbk"))
            with open(bcfg, "w", encoding="utf-8") as f:
                json.dump({"listen": "127.0.0.1:%d" % BPORT,
                           "watchdog_lock_port": BLOG,
                           "watchdog_interval_s": 2,
                           "watchdog_relaunch_cooldown_s": 1,
                           "proxy_launch": {"cmd": ["cmd.exe", "/c", "rel-start.bat"],
                                            "cwd": bat_dir}}, f)
            bwd = subprocess.Popen([sys.executable, WD_SCRIPT, "--config", bcfg,
                                    "--port", str(BPORT), "--lock-port", str(BLOG),
                                    "--log", bwdlog, "--cycles", "2"],
                                   stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL, close_fds=True)
            ok = False
            for _ in range(50):
                if port_up(BPORT):
                    ok = True
                    break
                time.sleep(0.2)
            rec("watchdog real-launched ledger via relative bat (port up)", ok)
            got_title = ""
            for _ in range(10):
                try:
                    with open(btitle, encoding="utf-8") as f:
                        got_title = f.read()
                    break
                except OSError:
                    time.sleep(0.2)
            rec("console title verbatim = spec format", got_title == title_txt,
                repr(got_title))
            try:
                bwd.wait(timeout=10)
            except Exception:
                bwd.kill()
            bwdlog_txt = ""
            try:
                with open(bwdlog, encoding="utf-8") as f:
                    bwdlog_txt = f.read()
            except OSError:
                pass
            rec("bat-route relaunch logged with launch-script route",
                "relaunch issued: pid=" in bwdlog_txt)
            try:
                with open(bpid, encoding="utf-8") as f:
                    for pid in set(int(x) for x in f.read().split()):
                        try:
                            os.kill(pid, KILL_SIG)
                        except OSError:
                            pass
            except OSError:
                pass
            time.sleep(0.2)
            shutil.rmtree(bat_dir, ignore_errors=True)   # scratch fixture self-clean

        print("=== proxy_launch empty-cwd direct proof (DEF-QA-20261211-CWDEMPTY) ===")
        # read_proxy_launch returns {"cmd": [...], "cwd": ""} for a valid dict whose
        # cwd key is missing or empty (:432-441). launch_ledger must still hand
        # Popen cwd=HERE - the `or` semantics of DF-20261211-CONTITLE S-1, same
        # shape as launch_guarded (:451) and launch_engine (:726). The pre-fix
        # ternary passed "" straight to Popen -> WinError 123 on Windows.
        write_cfg(proxy_launch={"cmd": ["cmd.exe", "/c", "abs-path-start.bat"]})
        c, k = cap_launch(cfg)
        rec("valid dict missing cwd -> popen cwd kw = HERE",
            k.get("cwd") == wd.HERE, repr(k.get("cwd")))
        write_cfg(proxy_launch={"cmd": ["cmd.exe", "/c", "abs-path-start.bat"],
                                "cwd": ""})
        c, k = cap_launch(cfg)
        rec("valid dict cwd=\"\" -> popen cwd kw = HERE",
            k.get("cwd") == wd.HERE, repr(k.get("cwd")))

        print("=== proxy_launch abs-bat no-cwd-key real launch (DEF-QA-20261211-CWDEMPTY, nt) ===")
        if os.name != "nt":
            print("   SKIP: Popen(cwd=\"\") -> WinError 123 is the Windows-only failure arm")
        else:
            CPORT, CLOCKS = 19122, 43982
            cdir = os.path.join(ROOT, ".scratch", "DEF-QA-CWDEMPTY", "selftest")
            shutil.rmtree(cdir, ignore_errors=True)
            os.makedirs(cdir)
            clistener = os.path.join(cdir, "fake_listener.py")
            cpid = os.path.join(cdir, "fake.pid")
            cwdlog = os.path.join(cdir, "wd.log")
            ccfg = os.path.join(cdir, "config.json")
            with open(clistener, "w", encoding="utf-8") as f:
                f.write(FAKE_SERVICE)
            # QA ticket E-arm shape: valid dict + ABSOLUTE bat path + NO cwd key.
            # Pre-OPS-1212 (3f67ee1) this shape launched fine (cwd=HERE); the
            # ternary at :698 regressed it to WinError 123. Post-fix `or HERE`
            # must make the same shape work again - real watchdog --cycles run.
            bat_path = os.path.join(cdir, "rel-start.bat")
            with open(bat_path, "wb") as f:
                f.write("\r\n".join(["@echo off",
                                     '"%s" "%s" %d "%s"' % (
                                         sys.executable, clistener, CPORT, cpid),
                                     ]).encode("gbk"))
            with open(ccfg, "w", encoding="utf-8") as f:
                json.dump({"listen": "127.0.0.1:%d" % CPORT,
                           "watchdog_lock_port": CLOCKS,
                           "watchdog_interval_s": 2,
                           "watchdog_relaunch_cooldown_s": 1,
                           "proxy_launch": {"cmd": ["cmd.exe", "/c", bat_path]}}, f)
            cwd_ = subprocess.Popen([sys.executable, WD_SCRIPT, "--config", ccfg,
                                     "--port", str(CPORT), "--lock-port", str(CLOCKS),
                                     "--log", cwdlog, "--cycles", "2"],
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, close_fds=True)
            ok = False
            for _ in range(50):
                if port_up(CPORT):
                    ok = True
                    break
                time.sleep(0.2)
            rec("abs-bat no-cwd-key -> watchdog real launch port up (E-arm)", ok)
            try:
                cwd_.wait(timeout=10)
            except Exception:
                cwd_.kill()
            try:
                with open(cpid, encoding="utf-8") as f:
                    for pid in set(int(x) for x in f.read().split()):
                        try:
                            os.kill(pid, KILL_SIG)
                        except OSError:
                            pass
            except OSError:
                pass
            time.sleep(0.3)
            rec("E-arm throwaway port/lock free after cleanup",
                not port_up(CPORT) and not port_up(CLOCKS))
            shutil.rmtree(cdir, ignore_errors=True)   # scratch fixture self-clean

        print("=== card exclusion F-series (TK-FEAT-LLMCOCAP-20261219-1) ===")
        # LLM x D-segment host same-card exclusion (user L2 ruling
        # DEC-HOST-2026-12-19-SAMEGATE-ADJ). All cells in-process: guard_cycle is
        # driven directly with fixture entries; launch_guarded and (where pinned)
        # llm_resident_on are stubs. Fixture ports stay in the 19xxx throwaway
        # family; fixture GPU uuids are literals GPU-FAKE-* (zero production
        # uuid/port literals on the fixture face). Zero kills, zero real launches.
        COCAP_FEATURES = ("LLM_PROCESS_FAMILIES", "split_profile_face",
                          "llm_resident_on", "card_exclusion_block")
        cocap_ready = all(hasattr(wd, n) for n in COCAP_FEATURES)

        # fresh attribution-log face for this section (禁第二本账: lines land in
        # the existing watchdog-log shape = wd.LOG_PATH, here a fixture file)
        cocaplog = os.path.join(tmp, "cocap-unit-leg.log")
        wd.LOG_PATH = cocaplog

        def cocap_lines(needle):
            try:
                with open(cocaplog, encoding="utf-8") as f:
                    return [l for l in f.read().splitlines() if needle in l]
            except OSError:
                return []

        # fake profile face: tmp/gateway_profile.json sitting next to
        # tmp/config.json (paths-shape resolution under the patched
        # CONFIG_PATH; TK-STRUCT-DATA-DISSOLVE-20261230-1: the profile lands
        # directly beside config.json, no data/ level). hosts + layouts
        # expansion: string items reference the hosts table, dict items
        # override/add (surge C shape).
        prof_path = os.path.join(tmp, "gateway_profile.json")
        wd_cfg_path_orig = wd.CONFIG_PATH
        wd.CONFIG_PATH = cfg   # split_profile_face() default anchor -> tmp face
        DUUID = "GPU-FAKE-D-CARD-0000"
        TVUUID = "GPU-FAKE-TV-CARD-1111"
        CUUID = "GPU-FAKE-C-CARD-2222"

        def write_prof(payload):
            with open(prof_path, "w", encoding="utf-8") as f:
                if isinstance(payload, str):
                    f.write(payload)
                else:
                    json.dump(payload, f)

        PROF_OK = {
            "hosts": [
                {"name": "FA", "url": "http://127.0.0.1:19283", "services": ["D"],
                 "gpu_uuid": DUUID},
                {"name": "FB", "url": "http://127.0.0.1:19284", "services": ["T"],
                 "gpu_uuid": TVUUID},
                {"name": "FV6", "url": "http://127.0.0.1:19285", "services": ["V"],
                 "gpu_uuid": TVUUID},
            ],
            "layouts": {
                "day": ["FA", "FB"],
                "surge": ["FA", "FB", "FV6",
                          {"name": "FC", "url": "http://127.0.0.1:19286",
                           "services": ["D", "T", "V"], "gpu_uuid": CUUID}],
            },
        }

        def cocap_ent(name, port, family):
            e = wd._validate_guard_item(
                {"name": name, "port": port,
                 "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
                 "family": family, "enabled": 1}, tmp)
            assert e, name
            return e

        def cocap_stub_launch(calls):
            def _stub(svc, log_fn):
                calls.append(svc["name"])
                log_fn("guard[%s] relaunch issued: pid=%d svc=%r"
                       % (svc["name"], 0, svc["cmd"]))
                return None
            return _stub

        if not cocap_ready:
            for nm in ("F-1a D-host down + LLM resident -> zero launch",
                       "F-1a hold line literal: gpu_uuid + proc@pid",
                       "F-1a blocked: last_launch/gens untouched",
                       "F-1b D-host down + LLM absent -> relaunch unchanged",
                       "F-1c T/V host -> zero probe calls + relaunch",
                       "F-1d llm entry -> zero card_exclusion_block calls",
                       "F-2 join miss -> skipped line + relaunch",
                       "F-2 profile missing -> empty table + one line",
                       "F-2 profile broken JSON -> empty table + one line",
                       "F-2 surge dict row judged D host (含 D 即判)",
                       "F-2 surge host D-member -> exclusion active",
                       "F-2 mtime unchanged -> cached table (no re-parse)",
                       "F-2 mtime touched -> re-parsed (FA now T-only)",
                       "F-2 real-body fail-open: raise arm",
                       "F-2 real-body fail-open: timeout arm",
                       "F-2 real-body fail-open: badout arm",
                       "C-1 real body: family basename + uuid match -> truthy",
                       "C-1 real body: non-family name on card -> False",
                       "C-1 real body: family name on other card -> False",
                       "C-1 probe argv read-only (no nvidia-smi write flags)",
                       "F-4 sustained hold 240s -> <=3 lines (120s throttle)",
                       "F-4 LLM leaves -> next cycle relaunches (no cooldown)",
                       "F-4 attribution lines only on existing log face",
                       "F-3 named arm body hashes == ANCHOR (16 pins)",
                       "F-3 non-trigger log sequence + launch cmd identical"):
                rec(nm, False, "feature absent (prior-red expected)")
            print("   card exclusion legs absent in watchdog -> all F cells red")
        else:
            # ---- F-1 判定腿四臂 ------------------------------------------------
            real_launch = wd.launch_guarded
            real_resident = wd.llm_resident_on
            real_block = wd.card_exclusion_block
            write_prof(PROF_OK)
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})
            wd._SPLIT_PROFILE_WARNED.clear()

            # arm 1: D host down + LLM resident = zero launch + one named line
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            wd.llm_resident_on = lambda u, f: ("basalt-vision.exe", 48596)
            st1, gens1, logs1 = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-d1", 19283, "comfyui")],
                           st1, logs1.append, 5.0, 1000.0, gens1)
            hold = [l for l in logs1 if "card exclusion hold" in l]
            rec("F-1a D-host down + LLM resident -> zero launch",
                calls == [] and len(hold) == 1, str(calls))
            rec("F-1a hold line literal: gpu_uuid + proc@pid",
                len(hold) == 1
                and "guard[cocap-d1]: card exclusion hold: LLM resident on %s "
                    "(basalt-vision.exe@pid=48596) - relaunch deferred" % DUUID
                in hold[0], hold[0] if hold else "no line")
            rec("F-1a blocked: last_launch/gens untouched",
                st1["cocap-d1"]["last_launch"] is None and gens1 == {},
                "last_launch=%r gens=%r" % (st1["cocap-d1"]["last_launch"], gens1))

            # arm 2: D host down + LLM absent = relaunch, byte-identical sequence
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            wd.llm_resident_on = lambda u, f: False
            st2, gens2, logs2 = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-d2", 19283, "comfyui")],
                           st2, logs2.append, 5.0, 1000.0, gens2)
            pre_seq = [
                "GUARD DOWN: 127.0.0.1:19283 (cocap-d2) refused connection "
                "-> relaunch via its launch script",
                "guard[cocap-d2] relaunch issued: pid=0 svc=%r"
                % [sys.executable, "-c", "pass"],
            ]
            rec("F-1b D-host down + LLM absent -> relaunch unchanged",
                calls == ["cocap-d2"] and logs2 == pre_seq
                and not any("card exclusion" in l for l in logs2), str(logs2[:1]))

            # arm 3: T/V host down, ANY LLM reading -> ZERO probe calls
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            probe_calls = []
            wd.llm_resident_on = lambda u, f: (probe_calls.append(u)
                                               or ("basalt.exe", 1))
            st3, gens3, logs3 = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-tv", 19284, "comfyui")],
                           st3, logs3.append, 5.0, 1000.0, gens3)
            rec("F-1c T/V host -> zero probe calls + relaunch",
                probe_calls == [] and calls == ["cocap-tv"]
                and not any("card exclusion" in l for l in logs3),
                "probe_calls=%d" % len(probe_calls))

            # arm 4: llm-family entry -> card_exclusion_block NEVER called
            # (rev-2 pin: skip at the guard_cycle instrumentation LINE itself)
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            block_calls = []
            wd.card_exclusion_block = lambda *a, **k: (
                block_calls.append(a[0]["name"]) or (False, None))
            st4, gens4, logs4 = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-llm", 19287, "llm")],
                           st4, logs4.append, 5.0, 1000.0, gens4)
            rec("F-1d llm entry -> zero card_exclusion_block calls",
                block_calls == [] and calls == ["cocap-llm"]
                and not any("card exclusion" in l or "no profile host" in l
                            for l in logs4),
                "block_calls=%d logs=%r" % (len(block_calls), logs4[:1]))
            wd.card_exclusion_block = real_block

            # ---- F-2 join 与失败臂 ------------------------------------------------
            # join miss: unknown port -> one throttled skipped line + relaunch
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            probe_calls = []
            wd.llm_resident_on = lambda u, f: (probe_calls.append(u) or False)
            stm, gensm, logsm = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-nj", 19288, "comfyui")],
                           stm, logsm.append, 5.0, 1000.0, gensm)
            wd.guard_cycle([cocap_ent("cocap-nj", 19288, "comfyui")],
                           stm, logsm.append, 5.0, 1005.0, gensm)
            nj = [l for l in logsm if "no profile host for port 19288" in l]
            rec("F-2 join miss -> skipped line + relaunch",
                len(nj) == 1 and calls == ["cocap-nj", "cocap-nj"]
                and nj[0].endswith("(card exclusion skipped)")
                and probe_calls == [], "lines=%d" % len(nj))

            # profile missing / broken JSON -> empty table + print-once
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})
            wd._SPLIT_PROFILE_WARNED.clear()
            os.remove(prof_path)
            got = [wd.split_profile_face() for _ in range(3)]
            rec("F-2 profile missing -> empty table + one line",
                all(g == {} for g in got)
                and len(cocap_lines("split profile unreadable")) == 1,
                "n=%d" % len(cocap_lines("split profile unreadable")))
            write_prof("{ broken json")
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})
            wd._SPLIT_PROFILE_WARNED.clear()
            got = [wd.split_profile_face() for _ in range(3)]
            rec("F-2 profile broken JSON -> empty table + one line",
                all(g == {} for g in got)
                and len(cocap_lines("split profile unreadable")) == 2)
            write_prof(PROF_OK)
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})
            join = wd.split_profile_face()
            rec("F-2 surge dict row judged D host (含 D 即判)",
                sorted(join) == [19283, 19284, 19285, 19286]
                and join[19286][0] == ["D", "T", "V"]
                and join[19283] == (["D"], DUUID)
                and join[19284] == (["T"], TVUUID), str(sorted(join)))
            calls = []
            wd.launch_guarded = cocap_stub_launch(calls)
            wd.llm_resident_on = lambda u, f: ("strata.exe", 2)
            sts, genss, logss = {}, {}, []
            wd.guard_cycle([cocap_ent("cocap-c", 19286, "comfyui")],
                           sts, logss.append, 5.0, 1000.0, genss)
            rec("F-2 surge host D-member -> exclusion active",
                calls == [] and any("card exclusion hold" in l for l in logss))

            # mtime guard: unchanged mtime -> cached (no re-parse); touched -> re-parse
            FIXED_TS = 1700000000.0
            write_prof(PROF_OK)
            os.utime(prof_path, (FIXED_TS, FIXED_TS))
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})
            j1 = wd.split_profile_face()
            PROF2 = json.loads(json.dumps(PROF_OK))
            PROF2["hosts"][0]["services"] = ["T"]     # FA moves off the D segment
            write_prof(PROF2)
            os.utime(prof_path, (FIXED_TS, FIXED_TS))  # keep mtime = unchanged
            j2 = wd.split_profile_face()
            rec("F-2 mtime unchanged -> cached table (no re-parse)",
                j2 is j1 and j2[19283][0] == ["D"], str(j2.get(19283)))
            os.utime(prof_path, (FIXED_TS + 10, FIXED_TS + 10))
            j3 = wd.split_profile_face()
            rec("F-2 mtime touched -> re-parsed (FA now T-only)",
                j3 is not j1 and j3[19283][0] == ["T"], str(j3.get(19283)))
            write_prof(PROF_OK)
            wd._SPLIT_PROFILE_CACHE.update({"key": None, "mtime": None, "map": {}})

            # real-body fail-open arms: the REAL llm_resident_on under a
            # subprocess.run shim (raise / timeout / bad output) -> (False, None)
            # + named fail-open line + relaunch proceeds.
            real_sub = wd.subprocess
            for tag, beh in (
                    ("raise", RuntimeError("nvidia-smi not found")),
                    ("timeout", real_sub.TimeoutExpired(["nvidia-smi"], 5.0)),
                    ("badout", types.SimpleNamespace(returncode=0,
                                                     stdout="total garbage",
                                                     stderr=""))):
                wd.llm_resident_on = real_resident

                def _beh_run(cmd, kw, beh=beh):
                    if isinstance(beh, BaseException):
                        raise beh
                    return beh

                wd.subprocess = types.SimpleNamespace(
                    run=lambda cmd, **kw: _beh_run(cmd, kw),
                    Popen=real_sub.Popen, DEVNULL=real_sub.DEVNULL,
                    STDOUT=real_sub.STDOUT,
                    TimeoutExpired=real_sub.TimeoutExpired)
                calls = []
                wd.launch_guarded = cocap_stub_launch(calls)
                stf, gensf, logsf = {}, {}, []
                wd.guard_cycle([cocap_ent("cocap-fo", 19283, "comfyui")],
                               stf, logsf.append, 5.0, 1000.0, gensf)
                rec("F-2 real-body fail-open: %s arm" % tag,
                    calls == ["cocap-fo"]
                    and any("card exclusion probe unavailable (fail-open)" in l
                            for l in logsf),
                    "calls=%s" % calls)
            wd.subprocess = real_sub

            # ---- C-1 (QA 充分性签条件): llm_resident_on 真身三态格 --------------
            # The REAL llm_resident_on body against a stubbed subprocess.run
            # (桩 CSV 三态): ① family basename + uuid literal match -> truthy
            # tuple; ② non-family process ON the queried card -> False;
            # ③ family processes present but on OTHER cards, queried card has
            # only foreign rows -> False. Zero real nvidia-smi calls.
            CSV3 = ("pid, process_name, gpu_uuid\n"
                    "11111, C:\\Work\\LLM\\Basalt\\basalt.exe, %s\n"
                    "22222, C:\\Work\\ComfyUI\\python.exe, %s\n"
                    "33333, llama-server.exe, %s\n" % (CUUID, DUUID, CUUID))
            argv_seen = []

            def _csv_run(cmd, **kw):
                argv_seen.append(list(cmd))
                return types.SimpleNamespace(returncode=0, stdout=CSV3,
                                             stderr="")

            wd.subprocess = types.SimpleNamespace(
                run=_csv_run, Popen=real_sub.Popen, DEVNULL=real_sub.DEVNULL,
                STDOUT=real_sub.STDOUT, TimeoutExpired=real_sub.TimeoutExpired)
            wd.llm_resident_on = real_resident
            r_true = wd.llm_resident_on(CUUID, lambda m: None)
            r_false1 = wd.llm_resident_on(DUUID, lambda m: None)
            r_false2 = wd.llm_resident_on(TVUUID, lambda m: None)
            rec("C-1 real body: family basename + uuid match -> truthy",
                bool(r_true) and isinstance(r_true, tuple)
                and r_true[0] == "basalt.exe" and r_true[1] == 11111,
                repr(r_true))
            rec("C-1 real body: non-family name on card -> False",
                r_false1 is False, repr(r_false1))
            rec("C-1 real body: family name on other card -> False",
                r_false2 is False, repr(r_false2))
            rec("C-1 probe argv read-only (no nvidia-smi write flags)",
                argv_seen
                and all(a[0] == "nvidia-smi"
                        and a[1] == "--query-compute-apps=pid,process_name,gpu_uuid"
                        and a[2] == "--format=csv" for a in argv_seen),
                repr(argv_seen[0] if argv_seen else None))
            wd.subprocess = real_sub

            # ---- F-4 现成账一行制 + 节律顺延 ------------------------------------
            names_before = sorted(os.listdir(tmp))
            wd.launch_guarded = cocap_stub_launch([])
            wd.llm_resident_on = lambda u, f: ("basalt.exe", 5)
            stc, gensc = {}, {}
            entry = cocap_ent("cocap-th", 19283, "comfyui")
            logs_th = []
            for k in range(25):               # 240s of sustained presence
                wd.guard_cycle([entry], stc, logs_th.append, 5.0,
                               1000.0 + 10 * k, gensc)
            holds = [l for l in logs_th if "card exclusion hold" in l]
            rec("F-4 sustained hold 240s -> <=3 lines (120s throttle)",
                1 <= len(holds) <= 3 and len(gensc) == 0,
                "holds=%d gens=%r" % (len(holds), gensc))
            wd.llm_resident_on = lambda u, f: False
            wd.guard_cycle([cocap_ent("cocap-th", 19283, "comfyui")],
                           stc, logs_th.append, 5.0, 1245.0, gensc)
            rec("F-4 LLM leaves -> next cycle relaunches (no cooldown)",
                any("relaunch issued" in l for l in logs_th)
                and gensc == {19283: 1}
                and stc["cocap-th"]["last_launch"] == 1245.0,
                "last_launch=%r gens=%r" % (stc["cocap-th"]["last_launch"], gensc))
            rec("F-4 attribution lines only on existing log face",
                sorted(os.listdir(tmp)) == names_before,
                "new entries: %s" % sorted(set(os.listdir(tmp))
                                           - set(names_before)))
            wd.launch_guarded = real_launch
            wd.llm_resident_on = real_resident

            # ---- F-3 named-arm hash pin + non-trigger sequence pin -------------
            # 【随修注 TK-OPS-SAFELOAD-20261220-1 腿二＝main 唯一改动＝guard_cycle
            # 调用位补 fail_n 实参（read_fail_alarm_n 热读）＝连败告警腿接线＝
            # 本票合法改码＝载荷后现值现算滚正＝ba73f27a→bb6fb719＝其余 15 枚臂
            # 零触＝guard_cycle 本体改动不在本钉名册（其败路新行＝GUARD ALARM
            # 具名升级行＝健康路/非触发路逐字节零变由下方 non-trigger 格直证）】
            # 【随修注 TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1＝main 两行
            # 合法改码＝log_fn lambda 透传 **kw（console 参转发）＋心跳调用一处
            # console=False（心跳控制台静音、文件心跳保留）＝载荷后现值现算滚正
            # ＝bb6fb719→7725b098＝其余 15 枚臂零触】
            # 【返工注 TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1（用户口径改
            # ＝单行滚动非静音）＝main 一行合法改码＝心跳调用 console=False→
            # inplace=True（\r 原地重写、事件行前导换行收束＝log() 侧形制）
            # ＝载荷后现值现算滚正＝7725b098→25f9a7cc＝其余 15 枚臂零触】
            # 【首跳注 TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1（用户口径
            # ＝启动即打首跳、同行更新 cycle）＝last_beat 初始化 time.monotonic()
            # →0.0（首轮即触发、随后刷新为真实读数、600s 节律不变）＝载荷后现值
            # 现算滚正＝25f9a7cc→b7d2f8c4＝其余 15 枚臂零触】
            # 【滚正注 TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1＝仓根收敛票2「收 logs/
            # 入 .work/logs」＝main 唯一改动＝gateway/ledger_watchdog.py:698 docstring
            # 路径字面 logs/ → .work/logs/（guard-<name>.log 所在目录；该 docstring
            # 系 launch_guarded body[0] 故本钉随动）＝载荷后现值现算滚正＝
            # 9c0f5c23→b1876c74＝其余 15 枚臂零触＝tests/ 其余文件与断言零改】
            # 【随修注 TK-MAINT-WATCHDOG-RELAUNCH-BACKOFF-20270102-1＝main 唯一改动
            # ＝guard_cycle 调用位补 backoff_max 实参（read_backoff_max_s 热读）＝
            # 退避上限接线＝本票合法改码＝载荷后现值现算滚正＝b7d2f8c4→89cb30c2
            # ＝其余 15 枚臂零触（guard_cycle/backoff_delay 不在本钉名册）】
            ANCHOR_ARM_HASH = {
                "launch_guarded": "b1876c74", "launch_ledger": "d1b4f0d7",
                "launch_engine": "87a2648b", "child_alive": "2ef131c6",
                "_due": "9f90cb7c", "port_is_up": "0b7adcbf",
                "wait_cycle": "e9b0667f", "split_cmd": "067c8eb1",
                "_validate_guard_item": "a6de72aa",
                "read_guard_services": "262244d0",
                "read_declared_guard_groups": "6fce37e2",
                "merge_declared_guard_entries": "f1727799",
                "read_guard_roster": "be301d7d",
                "apply_type_gate": "1076d940",
                "_install_crash_forensics": "a999e470", "main": "89cb30c2",
            }
            _src = open(WD_SCRIPT, encoding="utf-8").read()
            _tree = ast.parse(_src)
            _got = {}
            for _n in _tree.body:
                if isinstance(_n, ast.FunctionDef) and _n.name in ANCHOR_ARM_HASH:
                    _got[_n.name] = hashlib.sha256("\n".join(
                        ast.get_source_segment(_src, _s)
                        for _s in _n.body).encode("utf-8")).hexdigest()[:8]
            drift = {k: (ANCHOR_ARM_HASH[k], _got.get(k))
                     for k in ANCHOR_ARM_HASH if ANCHOR_ARM_HASH[k] != _got.get(k)}
            rec("F-3 named arm body hashes == ANCHOR (16 pins)",
                len(_got) == 16 and not drift, "drift=%s" % drift)
            # non-trigger arms: sequence + launch-cmd byte-identical to the
            # pre-change baseline (logseq_probe_pre.py face: exactly the two
            # legacy lines, single launch, cmd verbatim)
            seq_ok = True
            detail = []
            for nm, port, fam in (("cocap-pd", 19283, "comfyui"),
                                  ("cocap-pt", 19284, "comfyui"),
                                  ("cocap-pl", 19287, "llm")):
                wd.llm_resident_on = lambda u, f: False
                captured = []

                def _cap(svc, log_fn):
                    captured.append(list(svc["cmd"]))
                    log_fn("guard[%s] relaunch issued: pid=%d svc=%r"
                           % (svc["name"], 0, svc["cmd"]))
                    return None
                wd.launch_guarded = _cap
                lgs = []
                wd.guard_cycle([cocap_ent(nm, port, fam)], {}, lgs.append,
                               5.0, 1000.0, {})
                want = ["GUARD DOWN: 127.0.0.1:%d (%s) refused connection "
                        "-> relaunch via its launch script" % (port, nm),
                        "guard[%s] relaunch issued: pid=0 svc=%r"
                        % (nm, [sys.executable, "-c", "pass"])]
                if lgs != want or captured != [[sys.executable, "-c", "pass"]]:
                    seq_ok = False
                    detail.append(nm)
            wd.launch_guarded = real_launch
            wd.llm_resident_on = real_resident
            rec("F-3 non-trigger log sequence + launch cmd identical",
                seq_ok, "mismatch=%s" % detail)

            wd.CONFIG_PATH = wd_cfg_path_orig

        # =================================================================
        # B-series: relaunch backoff (TK-MAINT-WATCHDOG-RELAUNCH-BACKOFF-20270102-1
        # §八.1 格 1-7; 格 8 = this whole suite + heartbeat + safeload, run
        # externally). In-process: guard_cycle driven with injected `now`,
        # launch_guarded stubbed, ports in the 19xxx throwaway family (never
        # listened on unless a cell binds a listener to prove port-up clear).
        # family "llm" skips the card-exclusion leg so the cooldown point is
        # isolated. Zero real launches, zero production ports.
        # =================================================================
        print("=== relaunch backoff B-series (TK-MAINT-WATCHDOG-RELAUNCH-BACKOFF-20270102-1) ===")
        _real_launch_b = wd.launch_guarded

        def _bo_ent(name, port, **extra):
            item = {"name": name, "port": port,
                    "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
                    "family": "llm", "enabled": 1}
            item.update(extra)
            e = wd._validate_guard_item(item, tmp)
            assert e, name
            return e

        def _bo_stub(calls, proc=None):
            def _s(svc, log_fn):
                calls.append(svc["name"])
                return proc
            return _s

        def _bo_drive(ent, st, gens, logs, now, cap, cd=5.0, fail_n=5.0):
            before = len([l for l in logs if "GUARD DOWN" in l
                          and "-> relaunch" in l])
            wd.guard_cycle([ent], st, logs.append, cd, now, gens, fail_n, cap)
            after = len([l for l in logs if "GUARD DOWN" in l
                         and "-> relaunch" in l])
            return after > before

        # ---- 格 1 档位爬升: 6 launches, intervals 30 -> 60 -> 120 -> cap -> cap
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-climb", 19401)
        _seq = [(1000.0, True), (1029.0, False), (1030.0, True),
                (1089.0, False), (1090.0, True), (1209.0, False),
                (1210.0, True), (1509.0, False), (1510.0, True),
                (1809.0, False), (1810.0, True)]
        _ok = all(_bo_drive(_ent, _st, _gens, _logs, n, 300.0) == want
                  for n, want in _seq)
        rec("B-1 tier climb: 6 launches, intervals 30->60->120->cap->cap",
            _ok and len(_calls) == 6 and _st["bo-climb"]["fails"] == 6
            and _st["bo-climb"]["last_launch"] == 1810.0,
            "calls=%d fails=%r last=%r" % (len(_calls),
                                           _st["bo-climb"].get("fails"),
                                           _st["bo-climb"].get("last_launch")))

        # ---- 格 2 首次零加码: fails=0 interval == cd; cap=None degrades to cd
        rec("B-2 first-attempt zero markup (pure): delay(0,cd)=cd, cap=None->cd",
            wd.backoff_delay(0, 5.0, 300.0) == 5.0
            and wd.backoff_delay(1, 5.0, None) == 5.0
            and wd.backoff_delay(3, 7.0, None) == 7.0)
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-first", 19402)
        _first = _bo_drive(_ent, _st, _gens, _logs, 1000.0, 300.0)
        _st["bo-first"]["fails"] = 0   # 清零后重拉口径: fails=0 仍按 cd 5s
        _ok = _first and not _bo_drive(_ent, _st, _gens, _logs, 1004.0, 300.0) \
            and _bo_drive(_ent, _st, _gens, _logs, 1005.0, 300.0)
        rec("B-2 fails=0 relaunch interval == cd (guard_cycle, cap=300)",
            _ok and len(_calls) == 2 and _st["bo-first"]["last_launch"] == 1005.0,
            "calls=%d last=%r" % (len(_calls), _st["bo-first"].get("last_launch")))

        # ---- 格 3 清零: port-up one cycle clears; next relaunch back to cd
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-clear", 19403)
        _bo_drive(_ent, _st, _gens, _logs, 1000.0, 300.0)
        _bo_drive(_ent, _st, _gens, _logs, 1030.0, 300.0)   # fails=2
        _lis = socket.socket()
        _lis.bind(("127.0.0.1", 19403))
        _lis.listen(4)
        _bo_drive(_ent, _st, _gens, _logs, 1040.0, 300.0)
        _cleared = _st["bo-clear"]["fails"] == 0 and len(_calls) == 2
        _lis.close()
        time.sleep(0.2)
        _ok = _bo_drive(_ent, _st, _gens, _logs, 1044.0, 300.0)  # 14s: cd, not 60
        rec("B-3 port-up clears fails; next relaunch back to cd",
            _cleared and _ok and _st["bo-clear"]["fails"] == 1
            and _st["bo-clear"]["last_launch"] == 1044.0,
            "cleared=%r calls=%d fails=%r" % (_cleared, len(_calls),
                                              _st["bo-clear"].get("fails")))

        # ---- 格 4 地板优先: cd=45 beats the 30 tier (max semantics)
        rec("B-4 floor priority (pure): delay(1,45,300)=45",
            wd.backoff_delay(1, 45.0, 300.0) == 45.0)
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-floor", 19404, cooldown_s=45)
        _ok = _bo_drive(_ent, _st, _gens, _logs, 1000.0, 300.0) \
            and not _bo_drive(_ent, _st, _gens, _logs, 1044.0, 300.0) \
            and _bo_drive(_ent, _st, _gens, _logs, 1045.0, 300.0)
        rec("B-4 cd=45: fails=1 waits 45s, not shortened by 30 tier",
            _ok and len(_calls) == 2 and _st["bo-floor"]["last_launch"] == 1045.0,
            "calls=%d last=%r" % (len(_calls), _st["bo-floor"].get("last_launch")))

        # ---- 格 5 上限封顶 + cap=1 等价关闭
        rec("B-5 cap ceiling (pure): fails>=4 -> cap, cap=1 -> cd floor",
            wd.backoff_delay(4, 5.0, 300.0) == 300.0
            and wd.backoff_delay(9, 5.0, 300.0) == 300.0
            and wd.backoff_delay(1, 5.0, 1.0) == 5.0
            and wd.backoff_delay(3, 5.0, 1.0) == 5.0)
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-cap120", 19405)
        _ok = all(_bo_drive(_ent, _st, _gens, _logs, n, 120.0) == want for n, want
                  in [(1000.0, True), (1030.0, True), (1090.0, True),
                      (1210.0, True), (1329.0, False), (1330.0, True)])
        rec("B-5 cap=120: fails>=4 waits cap (no growth past tier table)",
            _ok and len(_calls) == 5 and _st["bo-cap120"]["last_launch"] == 1330.0,
            "calls=%d last=%r" % (len(_calls),
                                  _st["bo-cap120"].get("last_launch")))
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-cap1", 19406)
        _ok = _bo_drive(_ent, _st, _gens, _logs, 1000.0, 1.0) \
            and not _bo_drive(_ent, _st, _gens, _logs, 1004.0, 1.0) \
            and _bo_drive(_ent, _st, _gens, _logs, 1005.0, 1.0)
        rec("B-5 cap=1: full streak degrades to cd (backoff off equivalent)",
            _ok and len(_calls) == 2, "calls=%d" % len(_calls))

        # ---- 格 6 不误伤: child_alive + dependency gate consume no streak
        class _AliveProc:
            pid = 424242

            def poll(self):
                return None
        _calls = []
        wd.launch_guarded = _bo_stub(_calls, proc=_AliveProc())
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-alive", 19407)
        _bo_drive(_ent, _st, _gens, _logs, 1000.0, 300.0)
        _bo_drive(_ent, _st, _gens, _logs, 5000.0, 300.0)   # far past any wait
        rec("B-6 child_alive hit: no relaunch, fails/last_launch untouched",
            len(_calls) == 1 and _st["bo-alive"]["fails"] == 1
            and _st["bo-alive"]["last_launch"] == 1000.0,
            "calls=%d fails=%r" % (len(_calls), _st["bo-alive"].get("fails")))
        _calls = []
        wd.launch_guarded = _bo_stub(_calls)
        _st, _gens, _logs = {}, {}, []
        _ent = _bo_ent("bo-dep", 19408, wait_for=19450)
        _bo_drive(_ent, _st, _gens, _logs, 1000.0, 300.0)
        _bo_drive(_ent, _st, _gens, _logs, 1010.0, 300.0)
        rec("B-6 dependency-gate wait: no launch, fails stays 0",
            _calls == [] and _st["bo-dep"]["fails"] == 0
            and _st["bo-dep"]["last_launch"] is None,
            "calls=%r fails=%r" % (_calls, _st["bo-dep"].get("fails")))

        # ---- 格 7 配置读取: missing -> 300; valid -> value; bad -> named + 300
        _bo_cfg_n = [0]

        def _bo_cfg(payload):
            _bo_cfg_n[0] += 1
            p = os.path.join(tmp, "bo-cfg-%d.json" % _bo_cfg_n[0])
            with open(p, "w", encoding="utf-8") as f:
                json.dump(payload, f)
            return p
        _missing = wd.read_backoff_max_s(_bo_cfg({}))
        _valid = wd.read_backoff_max_s(_bo_cfg({"watchdog_backoff_max_s": 60}))
        _oor = wd.read_backoff_max_s(_bo_cfg({"watchdog_backoff_max_s": 999}))
        _bad = wd.read_backoff_max_s(_bo_cfg({"watchdog_backoff_max_s": "bogus-xyz"}))
        _nofile = wd.read_backoff_max_s(os.path.join(tmp, "no-such-bo-cfg.json"))
        try:
            with open(wd.LOG_PATH, encoding="utf-8") as f:
                _named = "config out of range: watchdog_backoff_max_s" in f.read()
        except OSError:
            _named = False
        rec("B-7 read_backoff_max_s: missing->300, 60->60, bad/oor->300+named",
            _missing == 300.0 and _valid == 60.0 and _oor == 300.0
            and _bad == 300.0 and _nofile == 300.0 and _named,
            "missing=%r valid=%r oor=%r bad=%r nofile=%r named=%r"
            % (_missing, _valid, _oor, _bad, _nofile, _named))
        wd.launch_guarded = _real_launch_b

        print("--- watchdog log (for attribution) ---")
        for line in wdlog_text().strip().splitlines():
            print("   ", line)
        print("--- end log ---")
    except BaseException as _exc:
        # Capture (not swallow): cleanup runs in finally, RESULT prints,
        # then the original exception is re-raised below.
        _pending_exc = _exc
    finally:
        print("=== cleanup ===")
        if proc is not None:
            try:
                proc.kill()
            except OSError:
                pass
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                try:
                    proc.kill()
                except OSError:
                    pass
                try:
                    proc.wait(timeout=5)
                except Exception:
                    pass
            except OSError:
                pass
        for pid in set(fake_pids()):
            try:
                os.kill(pid, KILL_SIG)
            except OSError:
                pass
        if epidfile:
            try:
                with open(epidfile, encoding="utf-8") as f:
                    for pid in set(int(x) for x in f.read().split()):
                        try:
                            os.kill(pid, KILL_SIG)
                        except OSError:
                            pass
            except OSError:
                pass
        time.sleep(0.2)
        shutil.rmtree(tmp, ignore_errors=True)

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    if _pending_exc is not None:
        raise _pending_exc
    return 0


if __name__ == "__main__":
    sys.exit(main())

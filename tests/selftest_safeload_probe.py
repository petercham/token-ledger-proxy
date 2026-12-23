#!/usr/bin/env python3
r"""TK-OPS-SAFELOAD-20261220-1 新钉册（G-SL 系）：三查脚本腿＋重拉连败告警腿.

判据真源＝票面 §F＋裁面-SAFELOAD-立项-20261220 §五：
  G-SL1 三臂夹具三态（全过／锁口空＝看护没跑／心跳断代）各具名判行＋退出码
      闭集（0/2）直证；
  G-SL2 试演臂＝touch relaunch-now.flag→尾读窗内 wake 行回读在位（活体＝只读
      touch 之后新落字节）；看护死夹具＝无行＝臂红；
  G-SL3 告警腿＝连败达 N 出具名 GUARD ALARM 恰一行（节流窗内不复报）＋
      端口见上清零＋清零后重新连败行面 n 重数＋先验红形制（G4PRIORRED 先例）
      ＝旧码该格红（无告警腿＝read_fail_alarm_n／fail_n 参缺位）；
  G-SL4 反向不落码＝健康路日志面零新增（LLMCOCAP 先例同款＝只在败路落码）＋
      watchdog_fail_alarm_n 有界读法臂（缺位/坏值/越界回缺省 5＝沿
      watchdog_*_s 族制＝归因行经 _cfg_fallback_notice 单漏斗）；
  G-SL5 邻册回归＝selftest_watchdog 全绿＋p5gate 邻册零伤
      （llmcocap 系＝F 系住在 selftest_watchdog 册内＝随该册同跑）。

形制＝沿 selftest_watchdog 先例：临时端口族 193xx/4399x＝零生产端口
（8080/43176/43177 零触）；夹具 config/log/flag 居系统 temp＝零仓内落盘；
三查探针以子进程跑（脚本腿＝CLI 面真身）；告警腿 in-process（importlib 载
wd＋launch_guarded 桩＝零真拉零真 nvidia-smi）。告警夹具条目 family="llm"＝
沿 LLMCOCAP rev-2 钉＝card_exclusion_block 零调用＝日志面零 join-miss
噪声＝GUARD ALARM 计数面纯净。旧码兼容＝alarm_ready 假时所有 guard_cycle
调用退回旧六参形制（先验红＝登记红＝不炸册）。

先验红在册＝施工前跑本册：G-SL1/2（探针文件缺位＝6 格红）＋G-SL3（5 格红）
＋G-SL4 读键臂（5 格红）应红＝16 红；G-SL4 健康路格＋G-SL5 邻册两格＝旧码
已绿＝基线直证＝3 绿。

Run:  python tests/selftest_safeload_probe.py
"""
import importlib.util
import inspect
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> 仓根
WD_SCRIPT = os.path.join(ROOT, "gateway", "ledger_watchdog.py")
PROBE_SCRIPT = os.path.join(ROOT, "gateway", "safeload_probe.py")

# 临时端口族（沿 selftest_watchdog 190xx/439xx 先例＝本册另段 193xx/4399x）
PROBE_PORT = 19331        # fixture watchdog 探活口（永不真服务＝--launch-cmd 桩）
FIX_LOCK = 43990          # fixture watchdog 单实例锁口（生产 43176 零触）
ALARM_PORT = 19341        # G-SL3 连败夹具口（保持关闭＝败路夹具）
HEALTH_PORT = 19345       # G-SL4 健康路夹具口（自听＝端口见上路）

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-58s %s" % ("PASS" if ok else "FAIL", name, detail))


def main():
    tmp = tempfile.mkdtemp(prefix="safeload-selftest-")
    cfg = os.path.join(tmp, "config.json")
    wdlog = os.path.join(tmp, "watchdog.log")
    unitlog = os.path.join(tmp, "unit-leg.log")

    def write_cfg(**kw):
        with open(cfg, "w", encoding="utf-8") as f:
            json.dump(kw, f)

    def wdlog_text():
        try:
            with open(wdlog, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return ""

    def seed_heartbeat(age_s):
        ts = datetime.now() - timedelta(seconds=age_s)
        with open(wdlog, "a", encoding="utf-8") as f:
            f.write("[%s] heartbeat ok: probe %d up, guards=0, cycle=0\n"
                    % (ts.strftime("%Y-%m-%d %H:%M:%S"), PROBE_PORT))

    def fixture_cfg():
        write_cfg(listen="127.0.0.1:%d" % PROBE_PORT,
                  watchdog_lock_port=FIX_LOCK,
                  watchdog_interval_s=2, watchdog_relaunch_cooldown_s=1)

    def launch_fixture_wd():
        # --launch-cmd 桩＝重拉腿只跑 `python -c pass`＝零真 collector 零残留
        return subprocess.Popen(
            [sys.executable, WD_SCRIPT, "--config", cfg,
             "--port", str(PROBE_PORT), "--lock-port", str(FIX_LOCK),
             "--log", wdlog,
             "--launch-cmd", "%s -c pass" % sys.executable],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            close_fds=True)

    def wait_wd_ready(proc):
        t0 = time.monotonic()
        while time.monotonic() - t0 < 8.0:
            if "watchdog started" in wdlog_text():
                return True
            if proc.poll() is not None:
                return False
            time.sleep(0.1)
        return False

    def run_probe(wake_timeout_s):
        return subprocess.run(
            [sys.executable, PROBE_SCRIPT, "--config", cfg, "--log", wdlog,
             "--wake-timeout-s", str(wake_timeout_s)],
            capture_output=True, text=True, encoding="utf-8", timeout=60)

    spec = importlib.util.spec_from_file_location("wd", WD_SCRIPT)
    wd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wd)
    wd.LOG_PATH = unitlog   # 单元臂零落生产日志（沿 selftest_watchdog 先例）

    # =================================================================
    # G-SL1 / G-SL2 三臂三态夹具（探针子进程＝CLI 面真身；每态重置日志面）
    # =================================================================
    print("=== G-SL1/G-SL2 probe arm fixtures (three states) ===")
    probe_present = os.path.isfile(PROBE_SCRIPT)
    if not probe_present:
        for nm in ("G-SL1 all-pass state: rc=0 + three named PASS lines",
                   "G-SL2 wake arm PASS: touch flag -> wake line in post-touch bytes",
                   "G-SL1 lock-free state: rc=2 + lock arm FAIL named",
                   "G-SL2 wake arm dead-guard state: FAIL named (no wake line)",
                   "G-SL1 stale-heartbeat state: rc=2 + heartbeat arm FAIL named",
                   "G-SL1 exit code closure: rc in {0,2} across three states"):
            rec(nm, False, "probe script absent (prior-red expected)")
    else:
        rc_states = []

        # ---- state A 全过＝看护在岗（锁口占用直证）＋新鲜心跳＋活体 wake ----
        with open(wdlog, "w", encoding="utf-8"):
            pass
        fixture_cfg()
        seed_heartbeat(120)              # 新鲜心跳（阈 1200s 内）
        wda = launch_fixture_wd()
        ready_a = wait_wd_ready(wda)
        if ready_a:
            r = run_probe(5.0)
            rc_states.append(r.returncode)
            out = r.stdout or ""
            rec("G-SL1 all-pass state: rc=0 + three named PASS lines",
                r.returncode == 0
                and "lock arm PASS: lock port %d busy" % FIX_LOCK in out
                and "heartbeat arm PASS:" in out
                and "wake arm PASS:" in out,
                "rc=%s" % r.returncode)
            rec("G-SL2 wake arm PASS: touch flag -> wake line in post-touch bytes",
                "wake arm PASS:" in out
                and "wake flag touched -> probing now" in wdlog_text(),
                "guard loop live readback")
        else:
            rec("G-SL1 all-pass state: rc=0 + three named PASS lines",
                False, "fixture watchdog not ready")
            rec("G-SL2 wake arm PASS: touch flag -> wake line in post-touch bytes",
                False, "fixture watchdog not ready")
        try:
            wda.kill()
        except OSError:
            pass
        time.sleep(0.5)                  # 锁口释放（state B 前提＝锁面真空闲）

        # ---- state B 锁口空＝看护没跑（lock＋wake 双臂红＝唯一归因＝看护死）----
        with open(wdlog, "w", encoding="utf-8"):
            pass
        fixture_cfg()
        seed_heartbeat(60)               # 心跳新鲜＝红不落 heartbeat 臂
        r = run_probe(1.0)
        rc_states.append(r.returncode)
        out = r.stdout or ""
        rec("G-SL1 lock-free state: rc=2 + lock arm FAIL named",
            r.returncode == 2
            and "lock arm FAIL: lock port %d free" % FIX_LOCK in out
            and "heartbeat arm PASS:" in out,
            "rc=%d" % r.returncode)
        rec("G-SL2 wake arm dead-guard state: FAIL named (no wake line)",
            "wake arm FAIL:" in out,
            (out.strip().splitlines() or ["no out"])[-1])

        # ---- state C 心跳断代（7000s >> 1200s 阈＝2×600s 节律对齐面值）----
        # 首跳改动（2026-12-23：启动即打首跳）后，预置陈旧行会被首跳盖过，
        # 且 arm_heartbeat 取尾窗内时间戳最大者（非最后一条），追加无效。
        # 故改为：启动 fixture 看门狗、等首跳落盘后，把日志中首跳行的
        # 时间戳回拨 7000s（活体进程 600s 内不再写心跳，探针 5s 窗内稳定）。
        # 锁臂/wake 臂仍由活体满足，三臂语义与旧夹具一致。
        with open(wdlog, "w", encoding="utf-8"):
            pass
        fixture_cfg()
        wdc = launch_fixture_wd()
        ready_c = wait_wd_ready(wdc)
        if ready_c:
            _t0 = time.monotonic()
            while time.monotonic() - _t0 < 8.0 and "heartbeat ok" not in wdlog_text():
                time.sleep(0.1)
            _txt = wdlog_text()
            if "heartbeat ok" in _txt:
                import re as _re
                _stale_ts = (datetime.now()
                             - timedelta(seconds=7000)).strftime(
                                 "%Y-%m-%d %H:%M:%S")
                _txt = _re.sub(r"\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\] "
                               r"(heartbeat ok[^\n]*)",
                               lambda m: "[%s] %s" % (_stale_ts, m.group(1)),
                               _txt)
                with open(wdlog, "w", encoding="utf-8") as _f:
                    _f.write(_txt)
            ready_c = "heartbeat ok" in wdlog_text()
            r = run_probe(5.0)
            rc_states.append(r.returncode)
            out = r.stdout or ""
            rec("G-SL1 stale-heartbeat state: rc=2 + heartbeat arm FAIL named",
                r.returncode == 2
                and "heartbeat arm FAIL:" in out
                and "lock arm PASS: lock port %d busy" % FIX_LOCK in out
                and "wake arm PASS:" in out,
                "rc=%s" % r.returncode)
            try:
                wdc.kill()
            except OSError:
                pass
            time.sleep(0.3)
        else:
            rec("G-SL1 stale-heartbeat state: rc=2 + heartbeat arm FAIL named",
                False, "fixture watchdog not ready")
        rec("G-SL1 exit code closure: rc in {0,2} across three states",
            len(rc_states) == 3 and all(rc in (0, 2) for rc in rc_states),
            str(rc_states))

    # =================================================================
    # G-SL3 连败告警腿（in-process guard_cycle＋launch 桩＝零真拉）
    # =================================================================
    print("=== G-SL3 consecutive-relaunch failure alarm leg ===")
    alarm_ready = (hasattr(wd, "read_fail_alarm_n")
                   and hasattr(wd, "GUARD_ALARM_LOG_EVERY_S")
                   and "fail_n" in inspect.signature(wd.guard_cycle).parameters)
    if not alarm_ready:
        for nm in ("G-SL3 streak reaches N -> exactly one named GUARD ALARM line",
                   "G-SL3 alarm line literal: GUARD ALARM: sl-alarm:19341 relaunch failed 3 consecutive",
                   "G-SL3 throttle window: 4th/5th attempt no re-report",
                   "G-SL3 port-up clears streak (fails == 0)",
                   "G-SL3 cleared streak re-arms: next alarm text n=3 (not 6+)"):
            rec(nm, False, "alarm leg absent (prior-red expected)")
    else:
        real_launch = wd.launch_guarded
        wd.launch_guarded = lambda svc, log_fn: None   # 桩＝零真拉（秒死夹具）

        def _alarm_ent():
            e = wd._validate_guard_item(
                {"name": "sl-alarm", "port": ALARM_PORT,
                 "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
                 "family": "llm", "enabled": 1}, tmp)
            assert e
            return e

        st, gens, logs = {}, {}, []
        alarms = lambda: [l for l in logs if "GUARD ALARM" in l]

        # 连败推进：端口恒下＋冷却已过＝每拍发起重拉计一（夹具 N=3）
        for now in (1000.0, 1010.0, 1020.0):
            wd.guard_cycle([_alarm_ent()], st, logs.append, 5.0, now, gens, 3.0)
        rec("G-SL3 streak reaches N -> exactly one named GUARD ALARM line",
            len(alarms()) == 1 and st["sl-alarm"]["fails"] == 3,
            "alarms=%d fails=%r" % (len(alarms()), st["sl-alarm"].get("fails")))
        rec("G-SL3 alarm line literal: GUARD ALARM: sl-alarm:19341 relaunch failed 3 consecutive",
            len(alarms()) == 1
            and "GUARD ALARM: sl-alarm:19341 relaunch failed 3 consecutive"
                in alarms()[0],
            alarms()[0] if alarms() else "no line")

        # 节流窗（GUARD_ALARM_LOG_EVERY_S）内不复报＝第 4、5 次发起静默计账
        wd.guard_cycle([_alarm_ent()], st, logs.append, 5.0, 1030.0, gens, 3.0)
        wd.guard_cycle([_alarm_ent()], st, logs.append, 5.0, 1040.0, gens, 3.0)
        rec("G-SL3 throttle window: 4th/5th attempt no re-report",
            len(alarms()) == 1 and st["sl-alarm"]["fails"] == 5,
            "fails=%d alarms=%d" % (st["sl-alarm"]["fails"], len(alarms())))

        # 端口见上清零（夹具口自听＝清零；行面不新增）
        listener = socket.socket()
        listener.bind(("127.0.0.1", ALARM_PORT))
        listener.listen(4)
        wd.guard_cycle([_alarm_ent()], st, logs.append, 5.0, 1050.0, gens, 3.0)
        rec("G-SL3 port-up clears streak (fails == 0)",
            st["sl-alarm"]["fails"] == 0 and len(alarms()) == 1,
            "fails=%r" % st["sl-alarm"]["fails"])
        listener.close()
        time.sleep(0.2)

        # 清零后重新连败＝恰三枚再报＝行面 n 从 3 重数（非 6/7/8＝清零直证）
        # 时基 1180-1020>=120s＝复报槽（_due alarm 槽）自然重武装
        for now in (1160.0, 1170.0, 1180.0):
            wd.guard_cycle([_alarm_ent()], st, logs.append, 5.0, now, gens, 3.0)
        rec("G-SL3 cleared streak re-arms: next alarm text n=3 (not 6+)",
            len(alarms()) == 2
            and all("relaunch failed 3 consecutive" in l for l in alarms()),
            str([l.split("] ", 1)[-1] for l in alarms()]))
        wd.launch_guarded = real_launch

    # =================================================================
    # G-SL4 反向不落码（健康路零新行）＋ watchdog_fail_alarm_n 有界读法臂
    # =================================================================
    print("=== G-SL4 healthy-path zero-line + bounded config key arms ===")
    # 健康路＝端口见上＝guard_cycle 顶枝 continue＝日志面零新增＝告警腿落地后
    # 健康路零新行直证（反向不落码沿 LLMCOCAP 先例口径＝只在败路落码）。
    # 旧码兼容＝alarm_ready 假＝退回旧六参调用＝本格旧码绿＝基线直证。
    hl = socket.socket()
    hl.bind(("127.0.0.1", HEALTH_PORT))
    hl.listen(4)
    h_ent = wd._validate_guard_item(
        {"name": "sl-healthy", "port": HEALTH_PORT,
         "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
         "family": "llm", "enabled": 1}, tmp)
    hlogs, hst = [], {}
    for now in (1000.0, 1010.0, 1020.0):
        if alarm_ready:
            wd.guard_cycle([h_ent], hst, hlogs.append, 5.0, now, {}, 5.0)
        else:
            wd.guard_cycle([h_ent], hst, hlogs.append, 5.0, now, {})
    rec("G-SL4 healthy path: guard_cycle zero new log lines",
        hlogs == [] and hst["sl-healthy"].get("fails", 0) == 0,
        "lines=%d" % len(hlogs))
    hl.close()
    time.sleep(0.2)

    if not hasattr(wd, "read_fail_alarm_n"):
        for nm in ("G-SL4 key absent -> default 5",
                   "G-SL4 valid value 7 read as-is",
                   "G-SL4 non-numeric falls back to 5 + named attribution",
                   "G-SL4 out-of-range falls back to 5 + named attribution",
                   "G-SL4 broken config -> 5 no crash"):
            rec(nm, False, "read_fail_alarm_n absent (prior-red expected)")
    else:
        write_cfg()
        v = wd.read_fail_alarm_n(cfg)
        rec("G-SL4 key absent -> default 5", v == 5.0, str(v))
        write_cfg(watchdog_fail_alarm_n=7)
        v = wd.read_fail_alarm_n(cfg)
        rec("G-SL4 valid value 7 read as-is", v == 7.0, str(v))

        def reset_unitlog():
            wd._CFG_WARN_HOLDER.clear()
            with open(unitlog, "w", encoding="utf-8"):
                pass

        def oor_lines():
            try:
                with open(unitlog, encoding="utf-8") as f:
                    return [l for l in f.read().splitlines()
                            if "config out of range" in l]
            except OSError:
                return []

        reset_unitlog()
        write_cfg(watchdog_fail_alarm_n="not-a-number")
        v = wd.read_fail_alarm_n(cfg)
        lines = oor_lines()
        rec("G-SL4 non-numeric falls back to 5 + named attribution",
            v == 5.0 and len(lines) == 1
            and "watchdog_fail_alarm_n='not-a-number'" in lines[0]
            and "using fallback 5" in lines[0],
            lines[0] if lines else "no line")
        reset_unitlog()
        write_cfg(watchdog_fail_alarm_n=99999)
        v = wd.read_fail_alarm_n(cfg)
        lines = oor_lines()
        rec("G-SL4 out-of-range falls back to 5 + named attribution",
            v == 5.0 and len(lines) == 1
            and "watchdog_fail_alarm_n=99999" in lines[0]
            and "outside [1,300]" in lines[0],
            lines[0] if lines else "no line")
        with open(cfg, "w", encoding="utf-8") as f:
            f.write("{ broken json")
        v = wd.read_fail_alarm_n(cfg)
        rec("G-SL4 broken config -> 5 no crash", v == 5.0, str(v))
        write_cfg()

    # =================================================================
    # G-SL5 邻册回归（子进程真跑＝exit 0 即绿；llmcocap F 系住在 watchdog 册内）
    # =================================================================
    print("=== G-SL5 neighbor books regression ===")
    for script in ("selftest_watchdog.py", "selftest_p5gate_samecard.py"):
        path = os.path.join(ROOT, "tests", script)
        if not os.path.isfile(path):
            rec("G-SL5 neighbor %s green" % script, False, "book absent")
            continue
        try:
            r = subprocess.run([sys.executable, path], cwd=ROOT,
                               capture_output=True, text=True,
                               encoding="utf-8", timeout=900)
            tail = (r.stdout or "").strip().splitlines()
            rec("G-SL5 neighbor %s green" % script, r.returncode == 0,
                tail[-1] if tail else "rc=%d" % r.returncode)
        except subprocess.TimeoutExpired:
            rec("G-SL5 neighbor %s green" % script, False, "timeout 900s")

    shutil.rmtree(tmp, ignore_errors=True)
    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

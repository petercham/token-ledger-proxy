#!/usr/bin/env python3
r"""Mem-pressure patrol leg selftest (TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1).

In-process, temp ports only: never touches production 8080 / 43176 / 43177,
never launches anything, never POSTs to a real host (urllib is stubbed at the
module boundary). Probes are monkeypatched with injected reading sequences,
the safety pad is parsed from the real gateway_safety_lines.yaml (env
redirected into temp fixtures for the negative arms).

  1  switch-off identity: guard_cycle port-UP path emits zero new lines
  2  counting: 1 over-threshold sample = no action; N consecutive = exactly
     one first-level alarm; a normal sample mid-streak resets the count
  3  avail=None blind sample: zero action, at most one throttled line / 120s
  4  safety_pad_gb narrow parse: real yaml -> 2048 MiB; missing / non-integer
     / non-positive -> None; pad None disables the leg
  5  graded sequence: alarm tier = zero HTTP; free tier = alarm -> /free POST
     (URL + payload equal) -> recheck recovers = stage clears; recheck still
     over = escalated line only, zero process actions; restart tier behaves
     identically to free (cap at alarm)
  6  _validate_guard_item: defaults / illegal fall back, entry survives,
     entry-level override, 3001 default action alarm
  7  read_mem_pressure_settings hot-read: defaults, floor 5s, bad values

Run:  python tests/selftest_watchdog_mem_pressure.py
"""
import ast
import importlib.util
import json
import os
import socket
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WD_SCRIPT = os.path.join(ROOT, "gateway", "ledger_watchdog.py")
REAL_YAML = os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                         "gateway_safety_lines.yaml")
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-62s %s" % ("PASS" if ok else "FAIL", name, detail))


def load_watchdog():
    spec = importlib.util.spec_from_file_location("wd_mem", WD_SCRIPT)
    wd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wd)
    return wd


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def main():
    wd = load_watchdog()
    tmp = tempfile.mkdtemp(prefix="wd-memp-")
    cfg = os.path.join(tmp, "config.json")
    wd.LOG_PATH = os.path.join(tmp, "unit.log")

    def write_cfg(**kw):
        with open(cfg, "w", encoding="utf-8") as f:
            json.dump(kw, f)

    def ent(name, port, family="comfyui", **kw):
        item = {"name": name, "port": port,
                "launch": {"cmd": [sys.executable, "-c", "pass"], "cwd": tmp},
                "family": family}
        item.update(kw)
        e = wd._validate_guard_item(item, tmp)
        assert e, name
        return e

    def set_probe(wd, seq):
        """seq: list of avail readings (None allowed); last repeats.

        Saves the real probes on first call so section 4 can re-arm the
        genuine safety_pad_gb (sections 1-3 replace it with a stub)."""
        if not hasattr(wd, "_real_safety_pad_gb"):
            wd._real_safety_pad_gb = wd.safety_pad_gb
            wd._real_system_avail_gb = wd.system_avail_gb
        it = iter(seq)
        last = [seq[-1]]

        def _avail():
            try:
                last[0] = next(it)
            except StopIteration:
                pass
            return last[0]
        wd.system_avail_gb = _avail
        wd.safety_pad_gb = lambda: 2.0   # injected pad, GiB (test value)
        wd.proc_working_set_gb = lambda pid: None

    def cycle(svc, st, logs, now, settings=(True, 5.0, 3.0, 60.0)):
        wd.port_is_up = lambda h, p, timeout=wd.PROBE_TIMEOUT_S: True
        wd.guard_cycle([svc], st, logs.append, 5.0, now, {}, 5.0, settings)

    print("=== 1 switch-off identity ===")
    svc = ent("mp-off", free_port())
    set_probe(wd, [0.5])   # deeply over threshold, but switch off
    st, logs = {}, []
    cycle(svc, st, logs, 100.0, settings=(False, 5.0, 3.0, 60.0))
    rec("1 off: zero new lines on port-UP path", logs == [], repr(logs))
    rec("1 off: no mem state materialised",
        "mem_streak" not in st.get("mp-off", {}), repr(st))
    # family gate: llm never patrolled even when switched on
    st, logs = {}, []
    cycle(ent("mp-llm", free_port(), family="llm"), st, logs, 100.0)
    rec("1 llm family: zero lines, zero mem state",
        logs == [] and "mem_streak" not in st.get("mp-llm", {}), repr(logs))
    # entry-level override off
    st, logs = {}, []
    cycle(ent("mp-ent-off", free_port(), mem_pressure_enabled=0), st, logs,
          100.0)
    rec("1 entry mem_pressure_enabled=0 overrides top-level on",
        logs == [], repr(logs))

    print("=== 2 counting / jitter reset ===")
    svc = ent("mp-count", free_port())
    set_probe(wd, [1.0, 1.0, 3.0, 1.0, 1.0, 1.0])
    st, logs = {}, []
    for i, t in enumerate((100.0, 106.0, 112.0, 118.0, 124.0, 130.0)):
        cycle(svc, st, logs, t)
        if i == 1:
            rec("2 two over-threshold samples: zero action",
                logs == [], repr(logs))
    alarms = [l for l in logs if "GUARD MEM-PRESSURE:" in l]
    rec("2 N consecutive after jitter reset: exactly one alarm",
        len(alarms) == 1 and st["mp-count"]["mem_streak"] == 3,
        "alarms=%r streak=%r" % (alarms, st["mp-count"].get("mem_streak")))
    rec("2 alarm line carries avail/pad/ws face",
        bool(alarms) and "avail=1.00GB" in alarms[0]
        and "pad=2.00GB" in alarms[0] and "ws=-" in alarms[0],
        alarms[0] if alarms else "none")

    print("=== 3 avail=None fail-open ===")
    svc = ent("mp-blind", free_port())
    set_probe(wd, [None, None, None, None])
    st, logs = {}, []
    for t in (100.0, 106.0, 112.0, 118.0):
        cycle(svc, st, logs, t)
    rec("3 blind samples: zero action, one throttled line",
        len(logs) == 1 and "probe blind" in logs[0]
        and st["mp-blind"].get("mem_streak", 0) == 0,
        repr(logs))

    print("=== 4 safety_pad_gb narrow parse ===")
    saved_env = os.environ.get("GATEWAY_SAFETY_LINES")
    saved_cache = dict(wd._PAD_CACHE)
    def _reset_pad_cache():
        wd._PAD_CACHE.clear()
        wd._PAD_CACHE.update({"key": None, "guard": None, "value": None})

    # sections 1-3 replaced the module probes with stubs; restore the real
    # ones before exercising the genuine narrow parse
    wd.safety_pad_gb = wd._real_safety_pad_gb
    wd.system_avail_gb = wd._real_system_avail_gb
    try:
        os.environ.pop("GATEWAY_SAFETY_LINES", None)
        _reset_pad_cache()
        pad = wd.safety_pad_gb()
        rec("4 real yaml parses to 2048 MiB (2.0 GiB)", pad == 2.0, repr(pad))
        # cache guard: second call same value
        rec("4 mtime-guarded cache returns same value",
            wd.safety_pad_gb() == 2.0)

        os.environ["GATEWAY_SAFETY_LINES"] = os.path.join(tmp, "absent.yaml")
        _reset_pad_cache()
        got = wd.safety_pad_gb()
        rec("4 missing file -> None", got is None,
            "got=%r env=%r path=%r cache=%r" % (got, os.environ.get("GATEWAY_SAFETY_LINES"),
                                                wd._safety_lines_path(), wd._PAD_CACHE))
        bad = os.path.join(tmp, "bad.yaml")
        with open(bad, "w", encoding="utf-8") as f:
            f.write("ram_floor:\n  safe_mb:\n    value: not-a-number\n")
        os.environ["GATEWAY_SAFETY_LINES"] = bad
        _reset_pad_cache()
        rec("4 non-integer value -> None", wd.safety_pad_gb() is None)
        neg = os.path.join(tmp, "neg.yaml")
        with open(neg, "w", encoding="utf-8") as f:
            f.write("ram_floor:\n  safe_mb:\n    value: 0\n")
        os.environ["GATEWAY_SAFETY_LINES"] = neg
        _reset_pad_cache()
        rec("4 non-positive value -> None", wd.safety_pad_gb() is None)
        # pad None disables the leg: over-threshold avail never alarms
        os.environ["GATEWAY_SAFETY_LINES"] = os.path.join(tmp, "absent.yaml")
        _reset_pad_cache()
        wd.system_avail_gb = lambda: 0.5
        wd.proc_working_set_gb = lambda pid: None
        svc = ent("mp-nopad", free_port())
        st, logs = {}, []
        for t in (1000.0, 1006.0, 1012.0):
            wd.guard_cycle([svc], st, logs.append, 5.0, t, {}, 5.0,
                           (True, 5.0, 3.0, 60.0))
        rec("4 pad None: leg disabled, one throttled attribution line",
            len(logs) == 1 and "safety pad unreadable" in logs[0]
            and not any("avail=" in l for l in logs), repr(logs))
    finally:
        if saved_env is None:
            os.environ.pop("GATEWAY_SAFETY_LINES", None)
        else:
            os.environ["GATEWAY_SAFETY_LINES"] = saved_env
        wd._PAD_CACHE.clear()
        wd._PAD_CACHE.update(saved_cache)

    print("=== 5 graded sequence ===")
    # urllib stub at the mem_pressure_action boundary
    import urllib.request as _urllib
    real_opener = _urllib.build_opener
    posts = []

    class _FakeResp:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    class _FakeOpener:
        def open(self, req, timeout=None):
            posts.append((req.full_url,
                          json.loads(req.data.decode("utf-8")),
                          req.get_method()))
            return _FakeResp()

    def _fake_build_opener(*a, **k):
        return _FakeOpener()

    _urllib.build_opener = _fake_build_opener
    try:
        # alarm tier: alarm only, zero HTTP
        svc = ent("mp-alarm", free_port(), mem_pressure_action="alarm")
        set_probe(wd, [1.0, 1.0, 1.0, 1.0])
        st, logs = {}, []
        for t in (100.0, 106.0, 112.0, 118.0):
            cycle(svc, st, logs, t)
        rec("5 alarm tier: one alarm, zero /free POSTs",
            len([l for l in logs if "GUARD MEM-PRESSURE:" in l]) == 1
            and posts == [], "posts=%r" % posts)
        rec("5 alarm tier: stage 1 (capped)",
            st["mp-alarm"].get("mem_stage") == 1)

        # free tier: alarm -> POST -> recheck recovers -> stage clears
        port = free_port()
        svc = ent("mp-free", port, mem_pressure_action="free")
        set_probe(wd, [1.0, 1.0, 1.0, 3.0])   # 3 over, then recovery
        st, logs = {}, []
        for t in (100.0, 106.0, 112.0, 118.0):
            cycle(svc, st, logs, t)
        rec("5 free tier: /free POST URL + payload equal",
            posts == [("http://127.0.0.1:%d/free" % port,
                       {"unload_models": True, "free_memory": True}, "POST")],
            "posts=%r" % posts)
        rec("5 free tier: recheck recovered -> stage clears",
            st["mp-free"].get("mem_stage") == 0
            and st["mp-free"].get("mem_streak") == 0,
            repr({k: v for k, v in st["mp-free"].items() if k.startswith("mem_")}))

        # free tier, recheck still over: escalated line only, zero process
        # actions (launch_guarded / taskkill never consulted)
        posts.clear()
        real_launch = wd.launch_guarded
        launch_calls = []
        wd.launch_guarded = lambda s, f: launch_calls.append(s["name"])
        svc = ent("mp-esc", free_port(), mem_pressure_action="free")
        set_probe(wd, [1.0] * 6)
        st, logs = {}, []
        for t in (100.0, 106.0, 112.0, 118.0, 124.0, 200.0):
            cycle(svc, st, logs, t)
        wd.launch_guarded = real_launch
        esc = [l for l in logs if "ESCALATED" in l]
        rec("5 free recheck over: exactly one escalated line",
            len(esc) == 1 and "free broadcast issued" in esc[0], repr(logs))
        rec("5 free recheck over: one /free POST, zero launch calls",
            len(posts) == 1 and launch_calls == [],
            "posts=%d launch=%r" % (len(posts), launch_calls))
        rec("5 free recheck over: stage 3 (escalated cap)",
            st["mp-esc"].get("mem_stage") == 3)

        # restart tier == free tier behaviour (cap at alarm)
        posts.clear()
        svc = ent("mp-restart", free_port(), mem_pressure_action="restart")
        set_probe(wd, [1.0] * 6)
        st, logs = {}, []
        for t in (100.0, 106.0, 112.0, 118.0, 124.0, 200.0):
            cycle(svc, st, logs, t)
        rec("5 restart tier == free tier: one POST + escalated, no restart",
            len(posts) == 1 and len([l for l in logs if "ESCALATED" in l]) == 1
            and st["mp-restart"].get("mem_stage") == 3, "posts=%r" % posts)

        # /free POST exception swallowed, stage still advances
        def _boom(*a, **k):
            raise OSError("refused")
        _urllib.build_opener = _boom
        svc = ent("mp-err", free_port(), mem_pressure_action="free")
        set_probe(wd, [1.0, 1.0, 1.0])
        st, logs = {}, []
        for t in (1000.0, 1006.0, 1012.0):
            cycle(svc, st, logs, t)
        rec("5 /free exception swallowed + attribution, stage 2",
            any("/free broadcast failed" in l for l in logs)
            and st["mp-err"].get("mem_stage") == 2, repr(logs))
    finally:
        _urllib.build_opener = real_opener

    print("=== 6 _validate_guard_item mem fields ===")
    e = ent("mp-def", free_port())
    rec("6 defaults: enabled None (inherit), action alarm",
        e["mem_pressure_enabled"] is None
        and e["mem_pressure_action"] == "alarm", repr(e))
    e = ent("mp-bad", free_port(), mem_pressure_action="nuke",
            mem_pressure_enabled="junk")
    rec("6 illegal action falls back to alarm, entry survives",
        e["mem_pressure_action"] == "alarm" and e["name"] == "mp-bad")
    e = ent("mp-3001", 3001, mem_pressure_action=None)
    rec("6 3001 default action alarm",
        e["mem_pressure_action"] == "alarm")
    e = ent("mp-ovr", free_port(), mem_pressure_action="free",
            mem_pressure_enabled=1)
    rec("6 entry-level override parsed",
        e["mem_pressure_action"] == "free" and e["mem_pressure_enabled"] is True)

    print("=== 7 read_mem_pressure_settings ===")
    write_cfg()
    rec("7 missing keys: off, interval sample, n=3, recheck=60",
        wd.read_mem_pressure_settings(cfg) == (False, 5.0, 3.0, 60.0),
        repr(wd.read_mem_pressure_settings(cfg)))
    write_cfg(watchdog_mem_pressure_enabled=True,
              watchdog_mem_pressure_sample_s=2,
              watchdog_mem_pressure_consecutive_n=2,
              watchdog_mem_pressure_recheck_s=30)
    rec("7 enabled + sample floor 5s + n/recheck read live",
        wd.read_mem_pressure_settings(cfg) == (True, 5.0, 2.0, 30.0),
        repr(wd.read_mem_pressure_settings(cfg)))
    with open(cfg, "w", encoding="utf-8") as f:
        f.write("{ broken")
    rec("7 broken config: fail-open defaults",
        wd.read_mem_pressure_settings(cfg) == (False, 5.0, 3.0, 60.0))

    print("=== static pins ===")
    src = open(WD_SCRIPT, encoding="utf-8").read()
    rec("S no pad literal 2048/2.0 in watchdog code",
        "2048" not in src and "2.0" not in src)
    tree = ast.parse(src)
    fn_src = {n.name: ast.get_source_segment(src, n)
              for n in tree.body if isinstance(n, ast.FunctionDef)}
    rec("S mem_pressure_action has no process actuator",
        "Popen" not in fn_src["mem_pressure_action"]
        and "launch_guarded" not in fn_src["mem_pressure_action"]
        and "taskkill" not in fn_src["mem_pressure_action"].lower()
        and "/free" in fn_src["mem_pressure_action"])
    rec("S mem_pressure_probe has no process actuator",
        "Popen" not in fn_src["mem_pressure_probe"]
        and "launch_guarded" not in fn_src["mem_pressure_probe"])
    rec("S probes are stdlib-only (no psutil/yaml import)",
        "psutil" not in src and "import yaml" not in src)

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

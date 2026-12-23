#!/usr/bin/env python3
r"""Heartbeat single-row console selftest for ledger_watchdog.py
(TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1, rework).

Pins:
  HB-1 inplace=True heartbeat: file gets the line; stdout has \r prefix,
      NO newline (byte-level), erase-to-EOL present.
  HB-2 two consecutive heartbeats: stdout is exactly two \r rewrites, no \n.
  HB-3 event-then-heartbeat: a normal line after an inplace heartbeat gets
      a leading \n (closing the inplace row) and its own row; a following
      heartbeat rewrites on the NEXT row, not over the event row.
  HB-4 event row terminates inplace row exactly once (flag cleared): a
      second normal line emits no extra leading \n.
  HB-5 default log(): file and stdout both receive, stdout contains \n.
  HB-6 console=False kept: file only, stdout silent, flag untouched.
  HB-7 source pin: the heartbeat call passes inplace=True, and
      inplace=True) occurs exactly once in the module.
  HB-8 first-beat pin: last_beat initialises to 0.0 (immediate first
      heartbeat at startup, then 600s cadence) -- never monotonic().

Form: importlib load of gateway/ledger_watchdog.py, explicit path= temp file
for every log() call (module LOG_PATH global never touched, real logs/ never
written), stdout captured via contextlib.redirect_stdout. wd._INPLACE_ACTIVE
is module state -- reset before each case. No watchdog main loop started.

Run:  python tests/selftest_watchdog_heartbeat.py
"""
import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> project root
WD_SCRIPT = os.path.join(ROOT, "gateway", "ledger_watchdog.py")

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-62s %s" % ("PASS" if ok else "FAIL", name, detail))


def main():
    tmp = tempfile.mkdtemp(prefix="wd-heartbeat-selftest-")
    probe_log = os.path.join(tmp, "heartbeat.log")

    spec = importlib.util.spec_from_file_location("wd", WD_SCRIPT)
    wd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wd)

    def read_file():
        try:
            with open(probe_log, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return ""

    def reset():
        with open(probe_log, "w", encoding="utf-8"):
            pass
        wd._INPLACE_ACTIVE = False

    def capture(fn):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            fn()
        return buf.getvalue()

    HB = "heartbeat ok: probe 8080 up, guards=0, cycle=1"

    # ---- HB-1: inplace heartbeat: file yes, stdout \r + no \n ----
    reset()
    out = capture(lambda: wd.log(HB, probe_log, inplace=True))
    rec("HB-1 inplace: file receives heartbeat line",
        HB in read_file(), "file=%r" % read_file().strip())
    rec("HB-1 inplace: stdout \\r prefix, no newline, erase-to-EOL",
        out.startswith("\r") and "\n" not in out and "\x1b[K" in out,
        "stdout=%r" % out)

    # ---- HB-2: two heartbeats -> exactly two \r segments, no \n ----
    reset()
    def two_beats():
        wd.log(HB, probe_log, inplace=True)
        wd.log(HB, probe_log, inplace=True)
    out = capture(two_beats)
    rec("HB-2 two heartbeats: exactly two \\r rewrites, no newline",
        out.count("\r") == 2 and "\n" not in out,
        "stdout=%r" % out)
    rec("HB-2 two heartbeats: file gets both lines",
        read_file().count(HB) == 2, "count=%d" % read_file().count(HB))

    # ---- HB-3: heartbeat, event, heartbeat -> event on own row ----
    reset()
    def beat_event_beat():
        wd.log(HB, probe_log, inplace=True)
        wd.log("DOWN: 127.0.0.1:8080 refused connection", probe_log)
        wd.log(HB, probe_log, inplace=True)
    out = capture(beat_event_beat)
    rec("HB-3 event after heartbeat: leading \\n closes inplace row",
        "\n[2026" in out and out.count("\r") == 2
        and "DOWN: 127.0.0.1:8080 refused connection" in out,
        "stdout=%r" % out)
    # \n total = 1 closing (leading) + 1 event-row trailing; the second
    # heartbeat is a fresh \r rewrite on the row below the event row.
    rec("HB-3 heartbeat resumes on next row after event",
        out.endswith("\x1b[K") and out.count("\n") == 2
        and out.count("\n[2026") == 1,
        "stdout=%r" % out)

    # ---- HB-4: flag cleared after event: second normal line, no extra \n ----
    reset()
    def beat_two_events():
        wd.log(HB, probe_log, inplace=True)
        wd.log("event one", probe_log)
        wd.log("event two", probe_log)
    out = capture(beat_two_events)
    # Exactly one closing "\n" right after the inplace row (ESC[K\n[);
    # the second event is a plain print with no extra leading newline.
    rec("HB-4 two events after heartbeat: exactly one closing newline",
        out.count("\x1b[K\n") == 1 and out.count("\n") == 3
        and out.count("\r") == 1,
        "stdout=%r" % out)

    # ---- HB-5: default log() regression: dual write with newline ----
    reset()
    out = capture(lambda: wd.log("DOWN: 127.0.0.1:8080 refused connection",
                                 probe_log))
    rec("HB-5 default: file and stdout both receive, stdout has newline",
        "DOWN: 127.0.0.1:8080 refused connection" in read_file()
        and "DOWN: 127.0.0.1:8080 refused connection" in out
        and out.endswith("\n"),
        "file=%r stdout=%r" % (read_file().strip(), out))

    # ---- HB-6: console=False kept: file only, stdout silent, flag untouched ----
    reset()
    wd._INPLACE_ACTIVE = True          # pre-open inplace row: must stay open
    out = capture(lambda: wd.log("silent line", probe_log, console=False))
    rec("HB-6 console=False: file only, stdout silent, flag untouched",
        "silent line" in read_file() and out == ""
        and wd._INPLACE_ACTIVE is True,
        "stdout=%r flag=%r" % (out, wd._INPLACE_ACTIVE))

    # ---- HB-7: source pin ----
    with open(WD_SCRIPT, encoding="utf-8") as f:
        src = f.read()
    idx = src.find('log_fn("heartbeat ok')
    window = src[idx:idx + 200] if idx >= 0 else ""
    rec("HB-7 heartbeat call passes inplace=True",
        "inplace=True" in window,
        "window=%r" % window.replace("\n", " "))
    rec("HB-7 inplace=True call-site occurs exactly once",
        src.count("inplace=True)") == 1,
        "count=%d" % src.count("inplace=True)"))

    # ---- HB-8: first beat at startup: last_beat initialises to 0.0 ----
    # (init exactly once, and the post-beat refresh to a real monotonic
    # reading exactly once -- the refresh is what restores 600s cadence)
    rec("HB-8 last_beat initialises to 0.0, refreshed once per beat",
        src.count("last_beat = 0.0") == 1
        and src.count("last_beat = time.monotonic()") == 1,
        "init=%d refresh=%d" % (src.count("last_beat = 0.0"),
                                src.count("last_beat = time.monotonic()")))

    shutil.rmtree(tmp, ignore_errors=True)
    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

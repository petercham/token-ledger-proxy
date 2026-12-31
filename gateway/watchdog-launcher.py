"""Token Ledger master console entry (rev17c).

ONE watchdog covers everything: the 8080 proxy, the 8787 engine (legacy keys)
and every entry in config.json "guard_services". On the ComfyUI side the ONLY
config entry is the split-gateway facade door (8188). WHO to guard is handed
to the watchdog by the gateway itself: the door carries watch_url and the
gateway publishes its family as self-contained launch-script entries via
GET /watchlist (ticket TK-F-20261123-2). The watchdog probes and relaunches
from that list; instance order inside the list is advisory and stripped.
The only sequencing the watchdog holds is type-level safe boot: LLM family
first, ComfyUI family after (user rulings 2026-11-23, OPS-1123-HOSTSUP rev2).

Window behavior (2026-12-15 dedupe): exactly ONE watchdog console. If the
watchdog is already running (lock 43176 busy), a duplicate launch prints a
short note and exits (the bat does not pause on rc 0), so no extra windows
ever pile up.
"""
import os
import socket
import sys
import time

# ROOT 从本文件位置派生（2026-12-06 包迁移 Projects 时修正）：
# 不再硬编码绝对路径，任何克隆位置（本机/Linux/新机器）都成立。
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
WD = os.path.join(ROOT, "gateway", "ledger_watchdog.py")
LOG = os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")
LOCK = 43176


def lock_busy(port):
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", port))
        return False
    except OSError:
        return True
    finally:
        s.close()


def already_running():
    """DEDUPE (2026-12-15, user called out stacked watchdog windows).

    43176 already allowed only ONE watchdog BODY, but every extra launch
    while it was held opened another titled window (tail mode), and on owner
    death they all raced to adopt -> window pile-up with identical titles.
    A duplicate launch now prints a short note and exits 0; the bat pauses
    only on non-zero rc, so the duplicate window closes itself and exactly
    one watchdog console remains.
    """
    print("=== watchdog already running (lock %d busy) ===" % LOCK, flush=True)
    print("=== this duplicate window closes itself; the resident one keeps "
          "guarding ===", flush=True)
    time.sleep(3)


if __name__ == "__main__":
    if not lock_busy(LOCK):
        print("starting single list-driven watchdog "
              "(proxy 8080 + engine 8787 + guard_services)", flush=True)
        os.chdir(ROOT)
        os.execv(PY, [PY, WD])
    else:
        already_running()
        sys.exit(0)
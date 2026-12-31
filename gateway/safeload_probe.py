#!/usr/bin/env python3
r"""装载窗安全前置三查探针（TK-OPS-SAFELOAD-20261220-1 腿一）.

事故锚＝MANIFEST 2.78 装载注记（12-20 装载窗自杀未遂＝带病看护体上杀门面＝
12 分钟断码窗＝用户手动重启看门狗救活）。「开工前置三查」现为纯手工纪律、
零脚本腿（裁面-SAFELOAD-立项 §一锚一）＝本件＝其脚本腿：三臂各出具名判行＋
总退出码闭集（0＝三查全过／2＝任一不满足具名归因）。

三臂（裁面 §二 SAFELOAD-1 形制）：
  ① 锁口 bind 测试＝bind watchdog_lock_port 占用直证＝watchdog 锁口占用直证
     （沿 watchdog-launcher.py lock_busy 同形制＝bind 成功＝锁口空闲＝看护
     没跑；OSError＝占用＝看护体在岗）；
  ② 心跳尾读＝.work/logs/ledger-watchdog.log 尾窗内 `heartbeat ok` 行在场＋年龄阈
     与看护环心跳节律 600s 对齐（面值 HEARTBEAT_RHYTHM_S×2＝新鲜心跳＝看护
     体活着；断代＝活着与否不可证＝FAIL 具名年龄）；
  ③ 重拉链试演＝touch relaunch-now.flag→尾读窗内 `"wake flag touched ->
     probing now"` 回读在场＝看护环活体直证（门面在岗态零扰动＝看护环本来
     就周期探活，touch 只是提前一拍；只读 touch 之后新落日志字节＝零历史
     行误读＝活体直证）。

纪律面（裁面 §七如实登记）＝三查落地＝程序性前置（主理开工窗程序确认消费
脚本读数），非机械硬闸＝无任何机制强制「未跑脚本禁换码」。

零耦合零消费者＝探针只读面＋一枚 touch；不 import ledger_watchdog（看护
零 gateway import 律的反向姊妹＝探针面自持 stdlib＝config 键值自读＝沿
env_probe.py 同族落位先例＝运维面零路由）。锁形制沿 watchdog-launcher.py
lock_busy 同形制复刻（三行 bind 语义＝不复写＝形制对齐注释指认）。

Usage（生产缺省＝全部从仓根 config.json / .work/logs 派生）：
  python gateway/safeload_probe.py
Overrides（测试夹具面＝零生产端口/路径）：
  --config PATH --log PATH --wake-timeout-s S
"""
import argparse
import json
import os
import re
import socket
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))        # gateway/
PKG_ROOT = os.path.dirname(HERE)                          # 仓根＝config / .work/logs 两锚
CONFIG_PATH = os.path.join(PKG_ROOT, "config.json")
LOG_PATH = os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")
WAKE_FLAG_NAME = "relaunch-now.flag"

# 与 ledger_watchdog.py 面值对齐（三处单源指认注释＝改一边须同步改另一边＝
# 零 import＝运维面自持；对齐律由 tests/selftest_safeload_probe.py 夹具钉）
DEFAULT_LOCK_PORT = 43176          # watchdog WATCHDOG_LOCK_PORT 缺省
HEARTBEAT_RHYTHM_S = 600.0         # watchdog 心跳节律（10 min）
HEARTBEAT_MAX_AGE_S = 2 * HEARTBEAT_RHYTHM_S   # 年龄阈＝两拍容差（面值对齐）
TAIL_BYTES = 64 * 1024             # 尾读窗＝心跳一行几百字节＝64KB 富余

# 看护环日志行首时间戳（watchdog log() 形制＝"[YYYY-MM-DD HH:MM:SS] msg"）
TS_RE = re.compile(r"^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] ")
HEARTBEAT_NEEDLE = "heartbeat ok"
WAKE_NEEDLE = "wake flag touched -> probing now"


def lock_busy(port):
    """锁口占用判＝watchdog-launcher.py lock_busy 同形制（bind 试占即放）."""
    s = socket.socket()
    try:
        s.bind(("127.0.0.1", port))
        return False
    except OSError:
        return True
    finally:
        s.close()


def read_lock_port(config_path):
    """config.json watchdog_lock_port（缺位/坏值回缺省 43176＝不猜不 raise）."""
    try:
        with open(config_path, encoding="utf-8") as f:
            cfg = json.load(f)
        raw = cfg.get("watchdog_lock_port")
        if raw not in (None, ""):
            return int(raw)
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return DEFAULT_LOCK_PORT


def tail_text(log_path, max_bytes=TAIL_BYTES):
    """日志尾部 max_bytes 解码文本（文件缺位/读败＝""＝在场性判定自会红）."""
    try:
        with open(log_path, "rb") as f:
            try:
                f.seek(0, os.SEEK_END)
                size = f.tell()
                f.seek(max(0, size - max_bytes))
            except OSError:
                f.seek(0)
            return f.read().decode("utf-8", "replace")
    except OSError:
        return ""


def parse_line_ts(line):
    m = TS_RE.match(line)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def arm_lock(port):
    """① 锁口 bind 测试臂＝占用＝看护体在岗 PASS；空闲＝看护没跑 FAIL."""
    if lock_busy(port):
        return True, "lock arm PASS: lock port %d busy (watchdog resident)" % port
    return False, ("lock arm FAIL: lock port %d free (no watchdog running "
                   "- relaunch it before the load window)" % port)


def arm_heartbeat(log_path, max_age_s=HEARTBEAT_MAX_AGE_S):
    """② 心跳尾读臂＝尾窗 heartbeat ok 在场＋年龄阈（600s 节律×2 对齐面值）."""
    newest = None
    for line in tail_text(log_path).splitlines():
        if HEARTBEAT_NEEDLE in line:
            ts = parse_line_ts(line)
            if ts is not None and (newest is None or ts > newest):
                newest = ts
    if newest is None:
        return False, ("heartbeat arm FAIL: no '%s' line in log tail of %s"
                       % (HEARTBEAT_NEEDLE, log_path))
    age = (datetime.now() - newest).total_seconds()
    if age <= max_age_s:
        return True, ("heartbeat arm PASS: last 'heartbeat ok' age %.0fs "
                      "(<= %.0fs threshold, 600s rhythm)" % (age, max_age_s))
    return False, ("heartbeat arm FAIL: last 'heartbeat ok' age %.0fs exceeds "
                   "%.0fs threshold (watchdog silent since %s)"
                   % (age, max_age_s, newest.strftime("%Y-%m-%d %H:%M:%S")))


def arm_wake(log_path, flag_path, wake_timeout_s):
    """③ 重拉链试演臂＝touch flag→只读 touch 后新落字节等 wake 行＝活体直证.

    门面在岗态零扰动＝看护环本就按 watchdog_interval_s 周期探活；touch 只是
    把下一拍提前（wait_cycle 对 flag mtime 变化的既有语义）。offset 锚定＝
    touch 前记日志大小，回读窗内只读 offset 之后的新字节＝历史 wake 行永不
    误读＝「看护环活着」的当拍直证，不是一周前的旧行。
    """
    try:
        offset = os.path.getsize(log_path)
    except OSError:
        offset = 0
    try:
        with open(flag_path, "a", encoding="utf-8"):
            pass
        os.utime(flag_path, None)
    except OSError as exc:
        return False, ("wake arm FAIL: cannot touch %s (%s: %s)"
                       % (flag_path, type(exc).__name__, exc))
    deadline = time.monotonic() + max(0.0, wake_timeout_s)
    while True:
        try:
            with open(log_path, "rb") as f:
                f.seek(offset)
                new_tail = f.read().decode("utf-8", "replace")
        except OSError:
            new_tail = ""
        if WAKE_NEEDLE in new_tail:
            return True, ("wake arm PASS: guard loop answered the wake flag "
                          "within %.1fs (ring alive)" % wake_timeout_s)
        if time.monotonic() >= deadline:
            break
        time.sleep(0.25)
    return False, ("wake arm FAIL: no '%s' line within %.1fs after touching "
                   "%s (guard loop not reacting - relaunch chain unproven)"
                   % (WAKE_NEEDLE, wake_timeout_s, flag_path))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Safeload pre-flight probe (three arms, exit 0 all-pass / "
                    "2 any-fail with named attribution)")
    ap.add_argument("--config", default=CONFIG_PATH)
    ap.add_argument("--log", default=LOG_PATH)
    ap.add_argument("--wake-timeout-s", type=float, default=15.0,
                    help="how long arm 3 waits for the wake line after "
                         "touching relaunch-now.flag")
    args = ap.parse_args(argv)

    config_path = os.path.abspath(os.path.expanduser(args.config))
    log_path = os.path.abspath(os.path.expanduser(args.log))
    flag_path = os.path.join(os.path.dirname(config_path), WAKE_FLAG_NAME)
    lock_port = read_lock_port(config_path)

    results = [arm_lock(lock_port),
               arm_heartbeat(log_path),
               arm_wake(log_path, flag_path, args.wake_timeout_s)]
    for _ok, line in results:
        print(line, flush=True)
    all_ok = all(ok for ok, _ in results)
    print("safeload probe: %s" % ("ALL PASS (rc=0)" if all_ok
                                  else "FAIL (rc=2)"), flush=True)
    return 0 if all_ok else 2


if __name__ == "__main__":
    sys.exit(main())

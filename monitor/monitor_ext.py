#!/usr/bin/env python3
r"""token-ledger · built-in hardware sampler + fully self-owned monitor page.

Runs inside the ledger proxy (one process, one port), so the ledger and the
monitor are ONE thing:

  * RAM / swap / per-physical-disk I/O / per-network-adapter rates (psutil)
  * EVERY GPU in the box, including TCC compute cards that Windows Task
    Manager cannot see (nvidia-smi --query-gpu, one row per GPU)
  * routes /monitor, /monitor.js, /ext.json, /ext.js, /health are answered
    here on the SAME origin as the console

2026-11-16 refactor (this revision): the monitor no longer injects anything
into Strata's official web page. The old `attach()` / `pages()` / `Watcher`
mechanism is deleted outright -- this kit never writes to any page it does not
own. The page is now our own: `/monitor` serves monitor.html, which loads
/monitor.js, which reads /ext.json. No official DOM, sprite, or CSS required.

Why: on the production box a GPU waveform was drawn on the wrong card. The old
page keyed its history by the nvidia-smi `index` while labelling cards by card
name, and that index order drifts on this machine (a scheduled task
disables/re-enables one card at boot; a past incident mapped gpu:0 to the wrong
card and the reported decode rate dropped 210 -> 13.7 tok/s). Slot numbers are
NOT a valid identity on this box. Identity is the GPU UUID / card name. The new
page binds cards and waveform history by UUID; `index` is display-only.

Design rule (unchanged): nothing here may break accounting. Every background
thread wraps its work in try/except, and the HTTP handler only ever reads a
cached snapshot.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import threading
import time
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
MB = 2.0 ** 20

try:
    import psutil
except Exception:                       # a runtime without psutil still answers
    psutil = None

# ---- TK-UNIGW-ENVFACT-20261213-1 S-5（终裁乙＝DEC-HOST-20261213-KERNEL4-ADJ
# ENVFACT①）＝E1-E4 读数原语腿抽入内核 gateway/env_probe.py（单一实现零重复
# ＝零漂移源），本件改 import＝行为字节对等闸＝tests/selftest_monitor.py 不回归。
# gateway/ 与 monitor/ 同级＝standalone 装载（selftest spec_from_file_location）
# 也自持路径，沿 collector_proxy sys.path 注入成例。
_GATEWAY_DIR = HERE.parent / "gateway"
if str(_GATEWAY_DIR) not in sys.path:
    sys.path.insert(0, str(_GATEWAY_DIR))
import env_probe as _env_probe          # noqa: E402

# adapters that are not a physical link
NET_SKIP = ("loopback", "vethernet", "hyper-v", "virtual", "vmware", "virtualbox", "bluetooth",
            "tap-", "tun", "wsl", "npcap", "teredo", "isatap")

# One nvidia-smi call returns every card; TCC cards answer NVML normally even
# though Windows performance counters (Task Manager) cannot see them.
#
# 18 fields, in this order. `uuid` is the STABLE identity of a card; `index`
# is a slot number that can drift and must never be used as a key.
# The last four fields are the PER-CARD PCIe link (current vs max gen/width),
# shown as NEUTRAL information only (user rule, 2026-11-16 rev4): x8 is the
# normal steady state on this platform (7950X gives each card 8 lanes) and
# idle cards downclock to Gen1 on purpose — never raise alarms on these.
# Driver-verified on 621.24: all four query names answer normally (rc=0).
GPU_QUERY = (
    "index,name,driver_model.current,memory.total,memory.used,"
    "utilization.gpu,temperature.gpu,power.draw,power.limit,clocks.sm,"
    "uuid,utilization.memory,utilization.encoder,utilization.decoder,"
    "pcie.link.gen.current,pcie.link.width.current,"
    "pcie.link.gen.max,pcie.link.width.max"
)
GPU_FIELDS = 18
# S-5（ENVFACT 乙枝）＝查询字段序列↔出参键名族两参交给内核 read_gpus 解析腿；
# 本键名族＝观察面历史行形状（含展示字段族）＝JSON 行序与键名逐字节现势真源。
GPU_KEYS = (
    "index", "name", "mode", "mem_total_mib", "mem_used_mib",
    "util", "temp", "power", "power_limit", "sm_clock",
    "uuid", "mem_util", "enc_util", "dec_util",
    "pcie_gen", "pcie_width", "pcie_gen_max", "pcie_width_max",
)
# 观察面历史行形状（/ext.json 行内键序＝搬家前后 JSON 逐字节对等真源）＝
# 旧 parse_gpu_csv 字面量行序原样保留。
GPU_ROW_ORDER = (
    "uuid", "index", "name", "mode", "mem_total_mib", "mem_used_mib",
    "util", "temp", "power", "power_limit", "sm_clock",
    "mem_util", "enc_util", "dec_util",
    "pcie_gen", "pcie_width", "pcie_gen_max", "pcie_width_max",
)
GPU_INTERVAL = 2.0                     # nvidia-smi costs ~150 ms; 2 s is plenty
# INTK-0079：GPU util/PCIe rx 历史下沉后端环形缓冲——每个 GPU 拍 append 一次
# （节拍=GPU_INTERVAL，2 s×180=6 min 窗），跨页面共享、标签页隐藏不断档、
# 读数不重复入缓冲（根修 R-a 时间轴不同族 / R-b 双推失真 / R-c 隐藏断档）。
GPU_HIST_LEN = 180

# ---- gate observation channel (rev10): the proxy pushes snapshots, the
# sampler merges them into /ext.json. No push ever = the "gate" field is
# simply absent (existing frontends and selftests tolerate that). ----
_GATE_LOCK = threading.Lock()
_GATE_STATE = None


def push_gate(state: dict):
    try:
        with _GATE_LOCK:
            global _GATE_STATE
            _GATE_STATE = dict(state)
            _GATE_STATE["_at"] = time.time()
    except Exception:
        pass                           # observation must never break accounting


def get_gate():
    with _GATE_LOCK:
        return _GATE_STATE


# ---- plugin_sections (TK-UNIGW-OBS-20261213-1 S-2): the kernel observability
# container assembles declared plugin sections (read-only observation face,
# zero ledger read-out = cut-seam pin). Missing module / any failure -> the
# key stays [] (existing frontends and selftests tolerate that). Same
# fail-soft discipline as push_gate above: observation never breaks anything.
try:
    import observability_container as _obs_container
except Exception:
    _obs_container = None


class PdhClock:
    r"""Task-Manager-equivalent real-time CPU clock (2026-11-17, user rule).

    Task Manager "Speed" = \Processor Information(_Total)\% Processor
    Performance (PDH rate counter) x base clock (Win32_Processor.MaxClockSpeed).
    The registry ~MHz is NOT it -- on Win11 it sits frozen at the base clock
    (observed: 4500 constant while Task Manager shows 5.0+ GHz).

    Stdlib only: pdh.dll via ctypes. Any failure -> sample() returns None and
    the frontend simply omits the figure. Counter deltas are per collect call,
    so one collect per sampler tick (1 s) matches Task Manager's own window.
    """

    PDH_FMT_DOUBLE = 0x00000200

    def __init__(self):
        import ctypes
        from ctypes import wintypes
        self._ctypes = ctypes
        self._pdh = ctypes.WinDLL("pdh.dll")
        base = 0
        try:  # WMI MaxClockSpeed, the same source Task Manager multiplies with
            r = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-CimInstance Win32_Processor).MaxClockSpeed"],
                capture_output=True, timeout=15, creationflags=0x08000000)
            base = int(float(r.stdout.decode(errors="replace").strip()))
        except Exception:
            base = 0
        if not base:
            try:
                import winreg
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                    r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
                    base = int(winreg.QueryValueEx(k, "~MHz")[0])
            except OSError:
                base = 0
        if base <= 0:
            raise RuntimeError("no base clock")
        self._base_mhz = base

        class _Value(ctypes.Structure):
            _fields_ = [("dwStatus", ctypes.c_uint32),
                        ("_pad", ctypes.c_uint32),
                        ("value", ctypes.c_double)]

        self._Value = _Value
        self._query = ctypes.c_void_p()
        self._counter = ctypes.c_void_p()
        rc = self._pdh.PdhOpenQueryW(None, 0, ctypes.byref(self._query))
        if rc:
            raise RuntimeError(f"PdhOpenQueryW rc={rc:#x}")
        # English counter path: locale-proof on zh-CN Windows
        rc = self._pdh.PdhAddEnglishCounterW(
            self._query, r"\Processor Information(_Total)\% Processor Performance",
            0, ctypes.byref(self._counter))
        if rc:
            raise RuntimeError(f"PdhAddEnglishCounterW rc={rc:#x}")
        self._pdh.PdhCollectQueryData(self._query)   # prime the rate window

    def sample(self):
        ctypes = self._ctypes
        if self._pdh.PdhCollectQueryData(self._query):
            return None
        v = self._Value()
        rc = self._pdh.PdhGetFormattedCounterValue(
            self._counter, self.PDH_FMT_DOUBLE, None, ctypes.byref(v))
        if rc or v.dwStatus:
            return None                            # busy / no data yet
        return self._base_mhz * v.value / 100.0


# ---- S-5（ENVFACT 乙枝·E4 腿搬家登记）＝cpu_name 实现腿已抽入内核
# gateway/env_probe.py::read_cpu_name（形制律随行：Windows registry
# ProcessorNameString／Linux "/proc/cpuinfo"、空白折叠 name = " ".join(name.split())、
# 截断 return name[:64]、任何失败空串不猜名）。本名保留＝Sampler 与观察面调用点
# 零改名（import 同名转发＝单一实现零重复）；仓根 tests/selftest_monitor.py 的
# 源码字节锁锚面随注记在场＝测试侧零改（跨发布判据真源域＝本票写集外）。
cpu_name = _env_probe.read_cpu_name


def net_kind(name: str):
    low = name.lower()
    if any(s in low for s in ("wi-fi", "wifi", "wlan", "wireless", "无线")):
        return "wifi"
    if any(s in low for s in ("ethernet", "以太网", "本地连接", "lan")):
        return "wired"
    return None


# ---- S-5（ENVFACT 乙枝·E2/E3 腿搬家登记）＝GPU CSV 解析腿、dmon tx/rx 解析腿、
# GPU 一次性读数腿与盘清单读数腿的实现已抽入内核 gateway/env_probe.py（单一
# 实现零重复＝零漂移源）。uuid 身份律白纸随行（内核 parse_gpu_csv：uuid＝调用方
# 必须使用的键；index＝仅展示＝跨启动/重枚举会漂）。下面同名转发＝Sampler 与
# 观察面调用点零改名；(GPU_QUERY, GPU_KEYS, GPU_ROW_ORDER) 三参交接＝观察面历史
# 行形状（/ext.json 行内键序与键名）逐字节现势＝JSON 对等闸真源。
def parse_gpu_csv(text: str) -> list:
    """nvidia-smi CSV -> one dict per GPU（内核 env_probe.parse_gpu_csv 转发）."""
    return _env_probe.parse_gpu_csv(text, GPU_QUERY, GPU_KEYS, GPU_ROW_ORDER)


def gpu_sample() -> list:
    """All physical GPUs, one dict each. Never raises: a missing driver just yields []."""
    return _env_probe.read_gpus(GPU_QUERY, GPU_KEYS, GPU_ROW_ORDER)


# Per-card PCIe throughput (rxpci/txpci MB/s). The 621.24 driver has NO
# `pcie.throughput.tx/rx` query field (rc=2, "not a valid field to query"),
# so we read the same counters via `nvidia-smi dmon -s t`. -c 2 keeps the
# LAST line, which is measured over a full 1 s window (the first line is
# an instant/short-window sample). ~1.4 s wall, runs on the GPU tick inside
# the sampler thread — the proxy and /ext.json serving are never blocked.
# Rows are keyed by enumeration index; we pair them with uuids INSIDE THE
# SAME tick (gpu_sample and dmon enumerate in the same natural order), so
# the cross-time uuid identity contract is untouched.
parse_dmon_txrx = _env_probe.parse_dmon_txrx      # 内核转发（观察面锁面同名保留）


def gpu_txrx_sample() -> dict:
    """{gpu_index: (rx_mb_s, tx_mb_s)} via dmon; {} on any failure (e.g. no
    dmon support on this platform/driver — the page then says 不支持)."""
    return _env_probe.read_dmon_txrx()


# ---- S-5（ENVFACT 乙枝·E1/E3 腿搬家登记）＝RAM 一次性读数与物理盘清单读数
# （bus/media/model/size/drives 一次映射＋MEDIA_BY_CODE 快慢介质分类）实现已入
# 内核 env_probe.read_ram／read_disks（失败＝None／空集不猜不填默认）。同名转发
# ＝调用点零改名；read_ram 多出 available 一枚＝档案可用量册所需＝out["ram"] 行
# 形状仍按 {"used","total"} 逐字节现势构造。
read_ram = _env_probe.read_ram
disk_inventory = _env_probe.read_disks


class Sampler(threading.Thread):
    """Samples once a second in the background; /ext.json only reads the last result."""

    def __init__(self) -> None:
        super().__init__(daemon=True, name="monitor-ext-sampler")
        self.lock = threading.Lock()
        self.data = {"ok": False, "ts": 0, "error": "still starting", "gpus": []}
        self._prev_net = {}
        self._prev_disk = None
        self._prev_disks = {}
        self._prev_at = None
        self._gpus = []
        self._gpu_at = 0.0
        self._txrx = {}
        # INTK-0079：按 uuid 的 GPU 利用率／PCIe rx 环形缓冲（限长 GPU_HIST_LEN，
        # 只在 GPU 拍 append＝节拍与读数同族）；键口径与前端 uid 一致
        # （uuid，缺 uuid 退 name，绝不用会漂的 index）。
        self._gpu_hist = {}
        self._pcie_hist = {}
        self._inv, self._letter_map = [], {}
        self._clock = None                        # PdhClock instance, False = unusable
        self._cpu_name = None                     # static CPU model, read once

    def snapshot(self) -> dict:
        with self.lock:
            return dict(self.data)

    def run(self) -> None:
        # slow one-off inventory lives here, not at import time, so the ledger
        # proxy can start listening immediately
        try:
            self._inv, self._letter_map = disk_inventory()
        except Exception:
            pass
        while True:
            try:
                self._sample()
            except Exception as exc:
                with self.lock:
                    self.data = {"ok": False, "ts": time.time(), "error": repr(exc),
                                 "gpus": self._gpus}
            time.sleep(1.0)

    def _sample(self) -> None:
        now = time.time()
        out = {"ok": psutil is not None, "ts": now}
        if psutil is None:
            out["error"] = "psutil is missing from this Python"
        else:
            ram = read_ram()
            if ram is not None:
                out["ram"] = {"used": ram["used"], "total": ram["total"]}
            try:
                sw = psutil.swap_memory()
                out["swap"] = {"used": sw.used, "total": sw.total}
            except (OSError, RuntimeError):
                out["swap"] = {"used": 0, "total": 0}

            # CPU real-time clock, Task-Manager-equivalent (user rule 2026-11-17):
            # on Windows 11 the registry ~MHz value is stuck at the BASE clock
            # (4500 on this box, boost not reflected) -- Task Manager's "Speed"
            # does NOT read it. It multiplies the PDH counter
            # \Processor Information(_Total)\% Processor Performance by the base
            # clock. We read the same counter through PDH via ctypes (stdlib
            # only) once per tick. Any failure -> field missing, frontend omits.
            if os.name == "nt":
                if self._clock is None:
                    try:
                        self._clock = PdhClock()
                    except Exception:
                        self._clock = False
                if self._clock:
                    mhz = self._clock.sample()
                    if mhz:
                        out["cpu_mhz"] = mhz

            # Static CPU model for the card title (both platforms; "" -> omitted)
            if self._cpu_name is None:
                self._cpu_name = cpu_name()
            if self._cpu_name:
                out["cpu_name"] = self._cpu_name

            dt = (now - self._prev_at) if self._prev_at and now > self._prev_at else 0.0
            try:
                disk = psutil.disk_io_counters()
                per_disk = psutil.disk_io_counters(perdisk=True)
            except (OSError, RuntimeError):
                disk, per_disk = None, {}
            if disk is not None:
                if self._prev_disk is not None and dt > 0:
                    out["disk"] = {
                        "read_mb": max(0.0, (disk.read_bytes - self._prev_disk.read_bytes) / dt / MB),
                        "write_mb": max(0.0, (disk.write_bytes - self._prev_disk.write_bytes) / dt / MB),
                    }
                self._prev_disk = disk
            if per_disk:
                by_number, prev_disks = {}, {}
                for key, c in per_disk.items():
                    m = re.match(r"(?i)physicaldrive(\d+)$", key)
                    if m is None:
                        continue
                    number = int(m.group(1))
                    prev = self._prev_disks.get(key)
                    prev_disks[key] = c
                    if prev is None or dt <= 0:
                        continue
                    acc = by_number.setdefault(number, [0.0, 0.0])
                    acc[0] += max(0.0, (c.read_bytes - prev.read_bytes) / dt / MB)
                    acc[1] += max(0.0, (c.write_bytes - prev.write_bytes) / dt / MB)
                self._prev_disks = prev_disks
                inv = {d["number"]: d for d in self._inv}
                for d in self._inv:
                    by_number.setdefault(d["number"], [0.0, 0.0])
                out["disks"] = [
                    {"number": n, "read_mb": r, "write_mb": w,
                     "model": inv.get(n, {}).get("model", ""),
                     "bus": inv.get(n, {}).get("label", f"Disk {n}"),
                     "size": inv.get(n, {}).get("size", 0),
                     "drives": inv.get(n, {}).get("drives", "")}
                    for n, (r, w) in sorted(by_number.items())
                ]
            self._prev_at = now

            try:
                counters = psutil.net_io_counters(pernic=True)
                stats = psutil.net_if_stats()
            except (OSError, RuntimeError):
                counters, stats = {}, {}
            current, rows = {}, []
            for name, c in counters.items():
                if "*" in name or any(s in name.lower() for s in NET_SKIP):
                    continue
                kind = net_kind(name)
                if kind is None:
                    continue
                st = stats.get(name)
                connected = bool(st.isup) if st is not None else True
                current[name] = (now, c.bytes_recv, c.bytes_sent)
                row = {"name": name, "kind": kind, "connected": connected,
                       "down_mb": None, "up_mb": None}
                prev = self._prev_net.get(name)
                if connected and prev is not None and now > prev[0]:
                    span = now - prev[0]
                    row["down_mb"] = max(0.0, (c.bytes_recv - prev[1]) / span / MB)
                    row["up_mb"] = max(0.0, (c.bytes_sent - prev[2]) / span / MB)
                rows.append(row)
            self._prev_net = current
            rows.sort(key=lambda a: (not a["connected"], -((a["down_mb"] or 0) + (a["up_mb"] or 0))))
            out["net"] = rows[:4]

        if now - self._gpu_at >= GPU_INTERVAL:
            self._gpus = gpu_sample()
            # same-tick pairing: dmon rows are keyed by enumeration index,
            # identical natural order to gpu_sample() within one tick.
            try:
                txrx = gpu_txrx_sample()
            except Exception:
                txrx = {}
            self._txrx = txrx
            for g in self._gpus:
                pair = txrx.get(g["index"])
                g["pcie_rx_mb"] = pair[0] if pair else None
                g["pcie_tx_mb"] = pair[1] if pair else None
            out["pcie_txrx_supported"] = bool(txrx)
            # INTK-0079：GPU 拍唯一 append 点——每读数一次入缓冲（缺采补 0 平线），
            # 键＝uuid（缺退 name:，与前端 uid 同口径）；消失卡的历史随拍清退。
            seen_uids = set()
            for g in self._gpus:
                uid = g.get("uuid") or "name:" + (g.get("name") or "gpu%s" % g.get("index"))
                seen_uids.add(uid)
                for buf, key in ((self._gpu_hist, "util"), (self._pcie_hist, "pcie_rx_mb")):
                    dq = buf.get(uid)
                    if dq is None:
                        dq = buf[uid] = deque(maxlen=GPU_HIST_LEN)
                    v = g.get(key)
                    dq.append(0 if v is None else v)
            for uid in list(self._gpu_hist):
                if uid not in seen_uids:
                    del self._gpu_hist[uid]
            for uid in list(self._pcie_hist):
                if uid not in seen_uids:
                    del self._pcie_hist[uid]
            self._gpu_at = now
        else:
            # between GPU ticks keep the last throughput pair visible
            for g in self._gpus:
                g.setdefault("pcie_rx_mb", None)
                g.setdefault("pcie_tx_mb", None)
            if "pcie_txrx_supported" not in out:
                out["pcie_txrx_supported"] = bool(getattr(self, "_txrx", None))
        # OPS-1206-MONFE S-6（P-8）：发布时逐行拷贝——后拍 setdefault 只写私有
        # _gpus，绝不回写已发布对象（兑现「handler 只读缓存快照」设计声明）。
        out["gpus"] = [dict(g) for g in self._gpus]
        out["gpu_query_fields"] = GPU_FIELDS
        # INTK-0079：三新键发布（逐行拷贝纪律同款＝deque 每次快照新 list，
        # 绝不外泄可变缓冲本体）；gpu_hist_step＝相邻样本秒距（浮点）＝GPU_INTERVAL。
        out["gpu_hist"] = {uid: list(dq) for uid, dq in self._gpu_hist.items()}
        out["pcie_hist"] = {uid: list(dq) for uid, dq in self._pcie_hist.items()}
        out["gpu_hist_step"] = GPU_INTERVAL
        # gate 段（rev10）：proxy 侧 push 过且仍新鲜（30s 内）才出；否则字段整体缺席
        # TK-MON-PLUGCARD-20261222-1＝白名单扩一枚 port 键（B8/B10 只读增键＝
        # 向后兼容超集）：port＝引擎在岗口（config-declared 推导值＝rev17l
        # config-declared 律）＝对表身份读数非连接入口（沿 TK-OPS-GWENGP
        # 语义三分纪律）；push 侧缺位/坏形＝键不携带＝`if k in g` 跳过律现成
        # ＝零新增分支＝老消费方零破坏（B10 直证）。
        g = get_gate()
        if g is not None and now - g.get("_at", 0) <= 30:
            out["gate"] = {k: g[k] for k in ("inflight", "queued", "limit",
                                             "waited_total", "beat_total",
                                             "port") if k in g}
            out["gate_at"] = g.get("_at")   # OPS-1206-MONFE S-3：顶层可选键＝推送时刻
            # TK-MON-PLUGCARD-20261222-1 开放项②裁后补记（主理人 L2 裁 2026-12-22）
            # ＝顶层 inflight＝gate.inflight 同源出包键（PLUGCARD 票面 §2.1 主数值位
            # 顶层直读前提）：增键超集＝零契约键零渲染腿改动＝既有 /ext.json 消费方
            # 零破坏（增键不删键）；值源与 gate 段同源同腿＝push 新鲜腿 30s 内才出
            # ＝gate 缺席则顶层 inflight 同缺＝与主数值位 en-dash 缺位律自洽
            # （缺位不猜律沿册）。
            if "inflight" in g:
                out["inflight"] = g["inflight"]
        # TK-UNIGW-OBS-20261213-1 S-2：/ext.json 挂 plugin_sections（内核观察
        # 容器 assemble_sections 输出＝插件申报段只读观测面；申报缺省/任何失败
        # ＝[]＝现势对等零可见变化；容器模块本身缺位＝整键缺席＝逐字节现势）。
        # 装配在采样拍内完成＝handler 读快照面零新工作量；整腿 try/except
        # fail-soft＝push_gate 同制（observation must never break）。
        if _obs_container is not None:
            try:
                out["plugin_sections"] = _obs_container.assemble_sections()
            except Exception:
                out["plugin_sections"] = []
        with self.lock:
            self.data = out


SAMPLER = Sampler()


def start(cfg: dict):
    """Boot the sampler thread. Any failure here must NOT stop the ledger proxy.

    Since 2026-11-16 there is no page watcher: this kit owns its own /monitor
    page and never writes to a page it does not own. `web_root` in the config is
    therefore inert for the monitor (it stays accepted so old configs keep
    loading without errors).
    """
    try:
        SAMPLER.start()
        return SAMPLER
    except Exception:
        return None


def _read_asset(name: str, ctype: str):
    """Serve one file this package owns; a missing file answers empty, never raises."""
    try:
        return (HERE / name).read_bytes(), ctype
    except OSError:
        return b"", ctype


def answer(path: str):
    """Return (body, content-type) for our own routes, or None to fall through.

    NOTE: "/" must NOT be claimed here — on the console port it belongs to the
    engine upstream. Our page lives at "/monitor".
    """
    if path == "/ext.json":
        return json.dumps(SAMPLER.snapshot()).encode("utf-8"), "application/json; charset=utf-8"
    if path == "/monitor":
        return _read_asset("monitor.html", "text/html; charset=utf-8")
    if path == "/monitor.js":
        return _read_asset("monitor.js", "text/javascript; charset=utf-8")
    if path == "/monitor.css":
        return _read_asset("monitor.css", "text/css; charset=utf-8")
    if path == "/monitor-sprite.svg":
        return _read_asset("monitor-sprite.svg", "image/svg+xml")
    if path == "/ext.js":
        # Retired integration shim, kept only so an official page that still
        # carries the old <script src="/ext.js"> line keeps working until that
        # line is removed. New deployments should open /monitor instead.
        return _read_asset("ext.js", "text/javascript; charset=utf-8")
    if path == "/health":
        return b'{"ok":true}', "application/json; charset=utf-8"
    return None

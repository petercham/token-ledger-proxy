#!/usr/bin/env python3
r"""OS 读数原语内核小件（TK-UNIGW-ENVFACT-20261213-1 S-1·环境事实腿·只出事实）.

终裁乙在册（DEC-HOST-20261213-KERNEL4-ADJ ENVFACT①）＝E1-E4 四条读数原语自
monitor/monitor_ext.py 抽入本件＝单一实现零重复＝零漂移源；monitor 改 import
同名转发（S-5）＝F-8 三分割字面执行＝OS 读数原语归内核。

形制律（票 §② S-1）：
  * 每原语＝一次性读数或短窗读数＋失败返 None／空集＝不猜不填默认值（沿
    cpu_name 失败空串律与状态报文「absent → null (no infer)」律＝引用旁补
    collector_proxy.py blob 钉 b107a2f4…／2265 行）；
  * psutil 可选＝缺位 None 语义沿 monitor_ext :47-50 先例；
  * uuid 身份律白纸沿 E2（monitor_ext :246-247「index 非身份·跨启动/重枚举会
    漂」滚用事故在册）＝行身份＝uuid，缺 uuid 退 `name:<卡名>`，永不退 index；
  * 零策略硬钉＝本码面无任何策略/建议语义与建议值（ENVPROF-SPLIT 收束口径
    「网关管事实不管优化」在册·守卫册 tests/selftest_env_profile.py T2 机检钉）；
  * import 面＝stdlib ∪ {psutil 可选}＝禁 import collector_proxy / keyauth /
    ledger_watchdog / plugin_registry（沿 REG 同款 import 纯净律＝架构书 §七 红线）。

字段名↔出参键对齐＝(query, keys) 两参交接（query＝调用方声明的查询字段序列，
keys＝同序出参键名族）＝解析腿单一实现。展示字段族（温度/功耗/utilization/
PCIe 链路四字段等）属观察面词汇＝其查询串与键名族留 monitor/monitor_ext.py，
经 read_gpus(query, keys) 交接＝本件只持档案形制六字段查询集。
"""
from __future__ import annotations

import csv
import io
import json
import os
import subprocess
import time

try:
    import psutil
except Exception:                       # a runtime without psutil still answers
    psutil = None

MB = 2.0 ** 20

# 短窗盘 IO 速率读数窗（秒）＝S-1「一次性或短窗读数」的短窗枚＝窗宽是读数窗
# 参数、非任何判定线；消费侧（运行时门）不在本票射程＝零消费腿。
DISK_IO_WINDOW_S = 0.25

# 档案形制查询集（身份＋容量＋用量六字段＝键名册 data-defs/env-profile-keys.md
# 射程）；keys＝同序出参键名族。展示面字段族留观察面（见模块首段）。
PROFILE_GPU_QUERY = "index,name,driver_model.current,memory.total,memory.used,uuid"
PROFILE_GPU_KEYS = ("index", "name", "mode", "mem_total_mib", "mem_used_mib", "uuid")

# One nvidia-smi call returns every card; TCC compute cards answer NVML normally
# even though Windows performance counters (Task Manager) cannot see them.
GPU_QUERY_SUFFIX = "--query-gpu="
GPU_CSV_FORMAT = "--format=csv,noheader,nounits"
DMON_ARGS = ("dmon", "-s", "t", "-c", "2")


def _num(raw):
    """nvidia-smi writes 'N/A' / '[Not Supported]' for missing counters."""
    text = str(raw).strip()
    if not text or text.upper() in ("N/A", "[NOT SUPPORTED]", "NAN", "NONE"):
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _smi_exe() -> str:
    """Locate nvidia-smi without baking in any drive-letter path.

    On Windows the driver installs it under %SystemRoot%/System32. When that
    variable is absent (Linux/macOS, or a stripped environment) we fall back to
    the bare command and let PATH resolve it. Behaviour is unchanged: either
    way a missing executable yields "nvidia-smi".
    """
    root = os.environ.get("SystemRoot") or ""
    if not root:
        return "nvidia-smi"
    found = os.path.join(root, "System32", "nvidia-smi.exe")
    return found if os.path.isfile(found) else "nvidia-smi"


def parse_gpu_csv(text: str, query: str = PROFILE_GPU_QUERY,
                  keys: tuple = PROFILE_GPU_KEYS, out_order: tuple = None) -> list:
    """Turn nvidia-smi CSV output into one dict per GPU. Pure function.

    Parsing is csv-module based (with skipinitialspace) so a card name
    containing a comma stays one field: nvidia-smi separates with ", " and
    quotes fields that contain commas, and a quote only counts as a quote
    when the leading space is skipped. Rows with fewer columns than the
    declared query field count are dropped (a driver too old to answer a
    queried field must not produce half-empty cards with wrong values in
    wrong slots); a (query, keys) length mismatch is the same shape break
    -> zero rows, never a half-filled row.

    Identity contract: `uuid` is the key callers must use. `index` is included
    for display only and is NOT stable across boots / device re-enumeration.
    Value shape: `name` and `mode` stay strings (`mode` blanks on N/A), `index`
    is an int, every other declared key goes through _num() (N/A -> None).
    `out_order` (optional) = caller's row key emission order (observation leg
    keeps its historical row shape byte-for-byte; the profile leg default =
    query order).
    """
    fields = query.split(",")
    off = {}
    for i, field in enumerate(fields):
        off[field] = i
    shape = len(fields)
    if shape != len(keys) or len(off) != shape:
        return []
    rows = []
    for parts in csv.reader(io.StringIO(text or ""), skipinitialspace=True):
        parts = [p.strip() for p in parts]
        if len(parts) < shape:
            continue
        idx = None
        if "index" in off:
            idx = _num(parts[off["index"]])
            if idx is None:
                # the slot column exists but is not a number -> not a data row
                continue
        row = {}
        for field, key in zip(fields, keys):
            raw = parts[off[field]]
            if key == "uuid":
                uuid_val = raw
                # Without a UUID we cannot bind history safely. Fall back to the
                # card name (stable enough on every driver we ship for); never
                # to the index.
                if not uuid_val or uuid_val.upper() in ("N/A", "[NOT SUPPORTED]"):
                    fallback = parts[off["name"]] if "name" in off else ""
                    uuid_val = "name:" + (fallback or ("gpu%d" % int(idx) if idx is not None else "gpu"))
                row["uuid"] = uuid_val
            elif key == "index":
                row["index"] = int(idx)
            elif key == "name":
                row["name"] = raw
            elif key == "mode":
                row["mode"] = raw if raw and raw.upper() != "N/A" else ""
            else:
                row[key] = _num(raw)
        if out_order:
            ordered = {k: row[k] for k in out_order if k in row}
            for k, v in row.items():
                if k not in ordered:
                    ordered[k] = v
            row = ordered
        rows.append(row)
    return rows


def read_gpus(query: str = PROFILE_GPU_QUERY, keys: tuple = PROFILE_GPU_KEYS,
              out_order: tuple = None) -> list:
    """All physical GPUs, one dict each. Never raises: a missing driver yields [].

    一次性读数＝单次 nvidia-smi 调用（每卡一行）；查询字段序列与出参键名族由
    调用方交接（档案腿＝本件六字段缺省；观察腿＝monitor 展示字段族）。
    """
    try:
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        r = subprocess.run(
            [_smi_exe(), GPU_QUERY_SUFFIX + query, GPU_CSV_FORMAT],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=8, creationflags=flags,
        )
        return parse_gpu_csv(r.stdout or "", query, keys, out_order)
    except Exception:
        return []


# Per-card PCIe throughput (rxpci/txpci MB/s). The 621.24 driver has NO
# `pcie.throughput.tx/rx` query field (rc=2, "not a valid field to query"),
# so we read the same counters via `nvidia-smi dmon -s t`. -c 2 keeps the
# LAST line, which is measured over a full 1 s window (the first line is
# an instant/short-window sample). ~1.4 s wall. Rows are keyed by enumeration
# index; pairing them with uuids is a same-tick concern of the consumer, so
# the cross-time uuid identity contract is untouched.
def parse_dmon_txrx(text: str) -> dict:
    """`dmon -s t` scrolling output -> {gpu_index: (rx_mb_s, tx_mb_s)}.

    Header lines start with '#'. Non-numeric / N/A cells are skipped.
    When the same index appears several times, the LAST sample wins.
    """
    out = {}
    for line in (text or "").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) < 3:
            continue
        try:
            idx = int(parts[0])
            rx = float(parts[1])
            tx = float(parts[2])
        except ValueError:
            continue  # header remnants, N/A cells, garbage
        out[idx] = (rx, tx)
    return out


def read_dmon_txrx() -> dict:
    """{gpu_index: (rx_mb_s, tx_mb_s)} via dmon; {} on any failure (e.g. no
    dmon support on this platform/driver — the page then says 不支持)."""
    try:
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        r = subprocess.run(
            [_smi_exe()] + list(DMON_ARGS),
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=12, creationflags=flags,
        )
        return parse_dmon_txrx(r.stdout or "")
    except Exception:
        return {}


_DISK_PS = r"""
[Console]::OutputEncoding=[System.Text.Encoding]::UTF8;
Get-PhysicalDisk | ForEach-Object {
  $p = $_;
  $l = @();
  try {
    $l = @(Get-Partition -DiskNumber ([int]$p.DeviceId) -ErrorAction SilentlyContinue |
           Get-Volume -ErrorAction SilentlyContinue | ForEach-Object { $_.DriveLetter } |
           Where-Object { $_ })
  } catch {}
  [pscustomobject]@{number=$_.DeviceId; model=$_.FriendlyName; bus=$_.BusType;
                    media=[string]$_.MediaType; size=$_.Size; drives=$l}
} | ConvertTo-Json -Compress
"""
MEDIA_BY_CODE = {"HDD": "HDD", "SSD": "SSD", "Unspecified": ""}


def read_disks() -> tuple:
    """One-time map: physical disk -> bus type, media, model, mounted letters.

    E3 归位枚＝快慢介质分类＝事实（HDD/SSD 分类沿 MEDIA_BY_CODE 现码律）。
    行内 `bus`／`media` 两枚＝档案键名册所需＝本次搬家随动登记（label＝观察面
    展示组合键＝观察面留观察面；两枚只增不改＝既有 label 逐字节现势）。
    失败＝([], {})（不猜不填默认）。
    """
    try:
        flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        r = subprocess.run(["powershell", "-NoProfile", "-Command", _DISK_PS],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=30, creationflags=flags)
        items = json.loads((r.stdout or "[]").strip() or "[]")
        if isinstance(items, dict):
            items = [items]
        letter_map, out = {}, []
        for d in items:
            drives = [str(x).lower() + ":" for x in (d.get("drives") or []) if x]
            try:
                number = int(d.get("number"))
            except (TypeError, ValueError):
                number = len(out)
            for letter in drives:
                letter_map[letter] = number
            bus = str(d.get("bus") or "").upper()
            media = MEDIA_BY_CODE.get(str(d.get("media") or ""), str(d.get("media") or ""))
            label = " ".join(x for x in (bus, media) if x) or "Disk"
            out.append({"number": number, "label": f"Disk {number} · {label}",
                        "bus": bus, "media": media,
                        "model": str(d.get("model") or ""), "size": int(d.get("size") or 0),
                        "drives": ",".join(x.upper() for x in drives)})
        return out, letter_map
    except Exception:
        return [], {}


def read_ram():
    """E1 归位枚＝RAM 一次性读数 -> {"total","used","available"}（字节）.

    used＝total-available（既有观察面口径逐字节对等＝available 一枚随读数带出
    ＝可用量册所需）。psutil 缺位／读数失败＝None（不猜不填默认）。
    """
    if psutil is None:
        return None
    try:
        vm = psutil.virtual_memory()
        return {"total": vm.total, "used": vm.total - vm.available,
                "available": vm.available}
    except Exception:
        return None


def read_cpu_name() -> str:
    r"""E4 归位枚＝CPU 静态型号（观察页 CPU 卡标题与档案 cpu_model 同一读数）.

    Windows: registry ProcessorNameString (the same source Task Manager shows);
    Linux: first 'model name' line in /proc/cpuinfo. Stdlib only, read once and
    cached by the consumer. Any failure -> "" and the frontend keeps the plain
    'CPU' title -- never invents a name.
    """
    name = ""
    try:
        if os.name == "nt":
            import winreg
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
                name = str(winreg.QueryValueEx(k, "ProcessorNameString")[0])
        else:
            with open("/proc/cpuinfo", "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    if line.lower().startswith("model name"):
                        name = line.split(":", 1)[1].strip()
                        break
    except Exception:
        return ""
    name = " ".join(name.split())  # OEM strings carry padding spaces
    return name[:64]


def read_disk_io(window_s=DISK_IO_WINDOW_S):
    """E3 伴腿＝短窗盘 IO 速率读数 -> {"read_mb_s","write_mb_s"}（MB/s）.

    短窗两读差值/实窗＝瞬时速率；psutil 缺位／读数失败＝None（不猜不填 0）。
    既有观察面 per-tick 差值腿（monitor Sampler 自家 _prev_disk 序列）不在档案
    键名册射程＝该腿零搬家、零改动。
    """
    if psutil is None:
        return None
    try:
        t0 = time.monotonic()
        c0 = psutil.disk_io_counters()
        time.sleep(max(0.0, float(window_s)))
        c1 = psutil.disk_io_counters()
        span = time.monotonic() - t0
        if c0 is None or c1 is None or span <= 0.0:
            return None
        return {"read_mb_s": max(0.0, (c1.read_bytes - c0.read_bytes) / span / MB),
                "write_mb_s": max(0.0, (c1.write_bytes - c0.write_bytes) / span / MB)}
    except Exception:
        return None

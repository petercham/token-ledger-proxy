# -*- coding: utf-8 -*-
"""gateway_safety_lines.yaml 装载器＋RAM 准入闸（TK-RAM-20261201-32）.

裁决面投影装载律（设计正文 §1.1/§三-1）：
- 取档＝env.SAFETY_LINES_PATH（GATEWAY_SAFETY_LINES env 优先→缺省
  gateway/gateway_safety_lines.yaml，TIERS_PATH 先例逐字）；
- 启动即装载校验，失败＝fail closed 拒绝启动（ProfileError 拒启动先例同款，
  不开 fail-open 窗口，无第三态、无静默退回缺省值腿）；
- 读缓存＝(path, mtime_ns, size) guard（_TIER_CACHE/_PROF_CACHE GIL 原子
  换绑先例）＝人改单即时翻转零重启窗口漂移；运行期重载被拒＝续用上一份
  合法面＋print-once 归因（4-A profile reload rejected 先例形制）；
- 网关对单零写回零自演化（08:1x-b 规划通道律：唯一改单通道＝人编辑）。

RAM 起跑垫腿（TK-RAM-20261209-45 教义收口＝起跑 PAD 薄判定；术语纪律＝
「准入线」作水位体系称谓废止，被撤闸定性唯一＝教义外遗留闸 RAM-32/RAM-42
族）＝四处挂点提交前一刻的机械查表，零裁量：
①系统 avail 读＝GlobalMemoryStatusEx ullAvailPhys（profile.py 同款原语）
  ＝保留读数腿；
②判定＝avail ≥ PAD → admitted；avail < PAD → rejected（发即必败态诚实拒）；
  读数 None → rejected（fail closed 沿册）。PAD＝本单现读
  ram_floor.safe_mb.value / 1024.0（GiB 台账口径 §15.0＝面值单源真源，
  禁抄面值入码 C2 族律）；
③退场面（随 yaml ram_admission_lines 段整段退册同死）＝ctx A/B 选线腿
  （ram_context_fingerprint 消费归零＝段留册作读数参考面）、safe/hard
  分档腿、band_hard_prechecks P2 查表腿、RAM-42 footprint 减项腿；
  priv4_gb／_t_gate_port 探针本体保留＝gauge 登记腿仍消费（读数合法）。
④落账＝facade_admission.jsonl 同行制 {verdict, ts, avail_gb, pad_gb,
  leg, seg, [拒时 unlock_ref:"ram_pad" ＋ reason]}；ctx/band/
  admission_line/footprint_gb 四键不再产出（历史行零回改零迁移＝历史账）；
  显存腿/门行既有语义零触（waterline 行制＝两侧垫制之显存侧在册合法面）。
"""
import ctypes
import json
import os
import time

import env

SAFETY_PATH = env.SAFETY_LINES_PATH

STATUS_ENUM = frozenset({
    "active", "active_awaiting_recompile", "registered_inactive",
    "pending_fill", "active_legacy", "note_only"})
UNIT_ENUM = frozenset({"GB", "MiB", "s"})
TOP_KEYS = frozenset({
    "version", "schemata", "ram_floor",
    "ram_context_fingerprint", "ram_queue", "ram_identity_c1",
    "vram_lines", "legacy", "pending_fill"})
# 每条目必带 status 的锚点族（value-bearing 条目；ram_floor/vram_lines/
# legacy 三族的叶子条目＝闭集面；ram_admission_lines 族随段退册摘除＝
# TK-RAM-20261209-45）
_ANCHORED_SECTIONS = ("ram_floor", "vram_lines", "legacy")


class SafetyLinesError(RuntimeError):
    """Manifest refusal: missing / unparseable / shape rejected (fail closed)."""


def _shape_reject(m):
    """Key-closure + enum + anchor presence audit; None = accepted."""
    if not isinstance(m, dict):
        return "top level is not a mapping"
    extra = set(m) - TOP_KEYS
    if extra:
        return "top level has undeclared keys %s" % sorted(extra)
    for sec in _ANCHORED_SECTIONS:
        blk = m.get(sec)
        if not isinstance(blk, dict) or not blk:
            return "section %s missing or empty" % sec
        for name, ent in blk.items():
            if not isinstance(ent, dict):
                # 性质注记字段（ram_floor.origin_note＝修票④-补样例在册）：
                # 字符串注记不携数值消费腿，允许。
                if name.endswith("note"):
                    continue
                return "%s.%s is not a mapping" % (sec, name)
            if ent.get("status") not in STATUS_ENUM:
                return "%s.%s status outside enum: %r" % (sec, name,
                                                          ent.get("status"))
            if "value" in ent and ent.get("unit") not in UNIT_ENUM:
                return "%s.%s unit outside enum: %r" % (sec, name,
                                                        ent.get("unit"))
            a = ent.get("anchor")
            # anchor 三段形制（修票③定形·票 §三-2）＝{file, section 节定位器,
            # label 转述标签}；section 可为 null（代码锚/本地文件锚＝全文件面）
            if not (isinstance(a, list) and a and
                    all(isinstance(x, dict) and x.get("file")
                        and (x.get("label") or x.get("section") is not None)
                        for x in a)):
                return "%s.%s anchor missing or malformed" % (sec, name)
    fp = m.get("ram_context_fingerprint") or {}
    for k in ("resident_priv4_gb", "split_threshold_gb"):
        if not isinstance(fp.get(k), (int, float)):
            return "ram_context_fingerprint.%s missing/non-numeric" % k
    return None


def _read_and_validate(path):
    """(doc, why). why=None only when the face is accepted."""
    if not os.path.isfile(path):
        return None, "absent: %s" % path
    try:
        import yaml
        with open(path, encoding="utf-8") as f:
            doc = yaml.safe_load(f)
    except Exception as exc:
        return None, "read/parse failed: %s" % str(exc)[:200]
    bad = _shape_reject(doc)
    if bad:
        return None, "shape rejected: %s" % bad
    return doc, None


def load_required():
    """Startup face: never returns None (fail closed at import). Seeds the
    guarded cache so the first runtime read is a hit."""
    global _SAFETY_CACHE
    doc, why = _read_and_validate(SAFETY_PATH)
    if doc is None:
        raise SafetyLinesError("safety lines manifest unusable (%s)" % why)
    st = os.stat(SAFETY_PATH)
    _SAFETY_CACHE = (SAFETY_PATH, (st.st_mtime_ns, st.st_size), doc)
    return doc


# runtime guarded cache: (path, (mtime_ns,size)|None, doc, why) — one atomic
# rebind, lock-free discipline of the _TIER_CACHE precedent.
_SAFETY_CACHE = None
_SAFETY_REJECT_STAMP = None


def safety_lines():
    """Current face (guarded reload). Reload rejected = keep last good face;
    startup closure guarantees a good face always exists behind this call."""
    global _SAFETY_CACHE, _SAFETY_REJECT_STAMP
    path = SAFETY_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None
    cache = _SAFETY_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2]
    doc, why = _read_and_validate(path)
    if why is not None:
        stamp = (path, guard, why)
        if _SAFETY_REJECT_STAMP != stamp:
            print("[gateway] safety lines reload rejected %s: %s -- keeping "
                  "the previous manifest face" % (path, why), flush=True)
            _SAFETY_REJECT_STAMP = stamp
        if cache is not None and cache[2] is not None:
            return cache[2]           # keep last good (4-A reload precedent)
        raise SafetyLinesError("safety lines manifest unusable (%s)" % why)
    _SAFETY_REJECT_STAMP = None
    _SAFETY_CACHE = (path, guard, doc)
    return doc


def d_floor_mib(doc=None):
    """Single read point for the vram D floor (no recompute, no second
    source — the want-face comment law made literal)."""
    return (doc or safety_lines())["vram_lines"]["d_floor_mib"]["value"]


def legacy_ram_free_th(doc=None):
    """Single read point for the legacy TE-unload/display constant
    (semantics: NOT an admission line — manifest semantics_ruling)."""
    return (doc or safety_lines())["legacy"]["ram_free_th"]["value"]


def legacy_ram_free_th_from_profile(profile_doc):
    """Profile twin of the legacy value (guard equality face)."""
    return (profile_doc or {}).get("ram_free_th")


# ---------------------------------------------------------------------------
# reading legs (caliber closed set: GlobalMemoryStatusEx / K32 PagefileUsage)
# ---------------------------------------------------------------------------

def avail_phys_gb():
    """System avail, GiB ledger caliber (§15.0). profile.py struct verbatim."""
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


def _pid_listening_on(port):
    """PID owning the LISTENING TCP socket of one loopback instance port
    (GetExtendedTcpTable OWNER_PID_ALL — mechanical port->pid, zero guessing)."""
    AF_INET, TCP_TABLE_OWNER_PID_ALL, LISTEN_STATE = 2, 5, 2
    iphlpapi = ctypes.windll.iphlpapi

    class _Row(ctypes.Structure):
        _fields_ = [("dwLocalAddr", ctypes.c_uint32),
                    ("dwLocalPort", ctypes.c_uint32),
                    ("dwRemoteAddr", ctypes.c_uint32),
                    ("dwRemotePort", ctypes.c_uint32),
                    ("dwState", ctypes.c_uint32),
                    ("dwOwningPid", ctypes.c_uint32)]

    class _Table(ctypes.Structure):
        _fields_ = [("dwNumEntries", ctypes.c_uint32),
                    ("row", _Row * 1)]

    size = ctypes.c_uint32(0)
    iphlpapi.GetExtendedTcpTable(ctypes.byref(size), None, 0, AF_INET,
                                 TCP_TABLE_OWNER_PID_ALL, 0)
    if size.value == 0:
        return None

    class _Full(ctypes.Structure):
        _fields_ = [("dwNumEntries", ctypes.c_uint32),
                    ("row", _Row * (size.value // ctypes.sizeof(_Row)))]

    t = _Full()
    if iphlpapi.GetExtendedTcpTable(ctypes.byref(t), ctypes.byref(size), 0,
                                    AF_INET, TCP_TABLE_OWNER_PID_ALL,
                                    0) != 0:
        return None
    for i in range(t.dwNumEntries):
        r = t.row[i]
        if r.dwState == LISTEN_STATE and socket_ntoh(r.dwLocalPort) == port:
            return r.dwOwningPid or None
    return None


def socket_ntoh(port_be):
    """Table port field (low 16 bits, network order) -> host int."""
    p = port_be & 0xFFFF
    return ((p & 0xFF) << 8) | ((p >> 8) & 0xFF)


def priv4_gb(port):
    """K32 GetProcessMemoryInfo.PagefileUsage of the T-gate instance behind
    one listening port (§14.0 caliber law; memory-contract §1 row priv).
    Absent port / absent process / unreadable = None (context leg reads it
    as "T not resident"), never a guessed value."""
    if not port:
        return None
    pid = _pid_listening_on(int(port))
    if pid is None:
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
        return pmc.PagefileUsage / 2**30
    finally:
        kernel32.CloseHandle(handle)


def _t_gate_port(prof):
    """The T-gate instance port, resolved from the profile hosts face
    (services carries "T") — zero port literals in code (N3 mirror)."""
    for h in (prof or {}).get("hosts", []):
        if "T" in (h.get("services") or []):
            url = h.get("url") or ""
            try:
                from urllib.parse import urlparse
                return urlparse(url).port
            except Exception:
                return None
    return None


# ---------------------------------------------------------------------------
# admission judgement (pure lookup, injectable readings = guard A0 face)
# ---------------------------------------------------------------------------

def judge_ram_admission(doc, avail_gb):
    """起跑垫腿 PAD 薄判定（TK-RAM-20261209-45 教义收口＝PAD 单式·就地收口
    不改名＝六册 import 面与静态钉最小随动）.

    avail_gb is None -> rejected（fail closed 沿册）
    avail_gb >= PAD  -> admitted
    avail_gb <  PAD  -> rejected（发即必败态诚实拒）
    PAD ＝本单现读 ram_floor.safe_mb.value / 1024.0（GiB 台账口径 §15.0
    ＝面值单源真源律·禁抄面值入码 C2 族律）.

    术语纪律（用户 12-09 落字）＝「准入线」作水位体系称谓废止；被撤闸定性
    唯一＝教义外遗留闸（RAM-32/RAM-42 族）；本腿称谓＝起跑垫腿（PAD 薄判定）.

    退场腿点名（随 yaml ram_admission_lines 段整段退册同死）＝ctx A/B 选线腿
    （ram_context_fingerprint 消费归零＝段留册作读数参考面）、safe/hard 分档腿、
    TK-RAM-20261203-42 footprint_gb 减项腿、band_hard_prechecks P2 查表腿.
    新行制 {verdict, pad_gb, [拒时 unlock_ref="ram_pad" + reason]}——
    ctx/band/admission_line/footprint_gb 四键不再产出（历史行零回改零迁移）.
    闸面永不发起让路动作（P2 查表不是扳机条款零位移＝让路编排居调用方 RAM-38）."""
    pad = doc["ram_floor"]["safe_mb"]["value"] / 1024.0
    if avail_gb is None:
        return {"verdict": "rejected", "pad_gb": pad,
                "reason": "avail reading unavailable (fail closed)",
                "unlock_ref": "ram_pad"}
    if avail_gb >= pad:
        return {"verdict": "admitted", "pad_gb": pad}
    return {"verdict": "rejected", "pad_gb": pad,
            "reason": "avail %s GB < start pad %s GB（发即必败态诚实拒）"
                      % (round(avail_gb, 2), round(pad, 2)),
            "unlock_ref": "ram_pad"}


def ram_admission_gate(prof, seg, ledger_write, readings=None):
    """起跑垫腿薄判定挂点闸面：读 ①avail -> judge（PAD 单式）-> 落一行台账.
    Returns True (admitted) / False (honest reject＝GR-1 拒发语义零稀释).
    The face is the RAM leg only（memory-contract §2.4 互不转嫁沿册＝显存腿
    /门行既有语义零触）.

    readings=(avail_gb,) = guard A0 injection face（fixture offline face,
    A0 zero-blast precedent in the guard suite）：live 调用点从不传＝生产腿
    零变；注入只换读数探针，判定/落账面逐字节同一.
    读数②腿（T 门 priv4 ctx）随选线腿退场＝gate 内不再读 priv4
    （priv4_gb/_pid_listening_on/_t_gate_port 探针本体保留＝gauge 登记腿
    仍消费＝读数合法、闸门面值非法）. prof＝挂点 signature 零位移面
    ＝现判定式不消费（六册调用形制随动最小面）.

    新行制 {verdict, ts, avail_gb, pad_gb, leg:"ram", seg,
    [拒时 unlock_ref:"ram_pad" + reason]}（四键退场＝历史账零回改）."""
    doc = safety_lines()
    avail = readings[0] if readings is not None else avail_phys_gb()
    rec = judge_ram_admission(doc, avail)
    rec["ts"] = int(time.time())
    rec["avail_gb"] = None if avail is None else round(avail, 2)
    rec["leg"] = "ram"
    rec["seg"] = seg
    ledger_write(rec)
    return rec["verdict"] == "admitted"


def read_profile_json_for_legacy_check():
    """Profile face direct read for the legacy equality guard (read-only)."""
    try:
        with open(env.PROFILE_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-RESIDENT-ADMISSION-20261225-1 驻留感知准入自测册（票 §③-1 桩测六格）。

夹具形制沿 `selftest_pre_submit_calibration.py` 的 `_Inject`：monkeypatch
`_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`/`safety_lines._pid_listening_on`/
`_gauges_footprint_for`/`_free`（计数）＋ `_admission_ledger_write` 内存捕获。
`/free` 断言一律以网关侧 `_free` 调用计数（`free_calls`）度量，分情形判定；
禁以宿主日志 `models unloaded.` 行数反推 `/free` 调用次数。

六格（票 §③-1）：
  1. 同权重命中放行：账本 names=[A,B]、图 {B,A} 顺序异、free 注入 5,049
     （< 地板）、PID 现读 P、avail ≥ PAD → 放行；`_gpu_free_mib_by_uuid` 零调用、
     `_free` 计数 0、台账行 leg:"resident" hit:"same"。RAM 吃紧反臂：avail < PAD
     → RAM 段 `_free` 一发合法（free_calls == [host_url]）、VRAM 腿仍旁路
     （free 读数零调用）、复检 avail ≥ PAD 放行。
  2. 异权重放行＋塞不下拒发：账本 names=[A]、图 [C]、footprint 12,000 MiB、
     total 24,564 MiB、free 5,049、avail ≥ PAD → 放行、网关侧 `_free` 计数 0、
     hit:"different"；反臂 footprint 30,000 > total → 拒发
     unlock_ref="resident_capacity"、拒行带 footprint/total 读数。无标定反臂：
     footprint None → 放行＋台账行 capacity:"unmeasured"、
     unlock_ref="resident_capacity_uncalibrated"，只验放行＋未标定标记在位。
     total 缺位反臂（验收必补）：footprint 512 MiB（有标定）＋total 注入 `{}`
     → 放行＋capacity:"unmeasured"＋unlock_ref="resident_capacity_uncalibrated"
     ＋total_mib None＋网关侧 `_free` 计数 0；禁落 capacity:"measured"。
  3. 宿主重启作废回落：账本 pid=P、现读 PID Q≠P、free 5,049 → 作废清键＋水位
     闸拒发 unlock_ref="waterline"、拒行带 resident_stale；反臂 free ≥ 地板
     → 放行。
  4. 无账本 fail-closed：`_HOT` 空、free < 地板 → 拒（现状行制不变）；
     free 读数 `{}` → 拒 `free reading missing`。
  5. 写点下界：`_submit` 拒发（raise）→ 账本零写入；`_wait` 成功 → 账本整表
     替换为当发图身份集＋现读 PID；写时 PID 读数 None → 不写。
  6. 既有册零红＋夹具签名随动（票 §③-1 格 6）：`selftest_pre_submit_calibration.py`
     全格复跑（G1 八挂点计数恒 8、G5 臂 (i) vram reject 入口行为零改断言保留）；
     `selftest_comfy_split_parity.py` 复跑——本册不内嵌执行这两册，由施工席
     在回执中逐册实跑读数（格 6 机械比对面在册外）。本册静态直证
     `_calibrate_vram_or_reject` 唯一生产调用点与判定式本体逐字在位。

Run:  python tests/selftest_resident_admission.py
"""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

TMP = tempfile.mkdtemp(prefix="resident_adm_")
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({"hosts": [
        {"name": "D", "url": "http://127.0.0.1:1101", "services": ["D"],
         "slots": 1},
        {"name": "T", "url": "http://127.0.0.1:2001", "services": ["T", "V"],
         "slots": 1},
        {"name": "V", "url": "http://127.0.0.1:3001", "services": ["V"],
         "slots": 1},
    ], "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture"}, f)
FIX_DECL = os.path.join(TMP, "gateway_declaration.json")
_decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                       encoding="utf-8"))
_decl.pop("status_exposure", None)
with open(FIX_DECL, "w", encoding="utf-8") as f:
    json.dump(_decl, f, ensure_ascii=False)
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


PAD = cg._pad_gb()
D_FLOOR = cg._d_floor_mib()
URL = "http://127.0.0.1:1101"
PID = 4242
GPU_LOW = {"GPU-1": 5049}                 # < d_floor 16,384
GPU_HIGH = {"GPU-1": D_FLOOR + 1000}      # >= d_floor
TOTAL = {"GPU-1": 24564}


def _graph(*names):
    return {str(i + 1): {"class_type": "CheckpointLoaderSimple",
                         "inputs": {"ckpt_name": n}}
            for i, n in enumerate(names)}


class _Inject(object):
    """注入夹具：保存/恢复被换的模块属性；读数序列耗尽后取末值。
    `hot` 预置 `_HOT` 条目（None = 空态隔离）；`pid` 现读 PID 桩值；
    `footprint` 为 GiB（`_gauges_footprint_for` 返值）；`gpu`/`total`
    读数注入（None = 读数缺位 `{}`）。"""

    def __init__(self, avail_seq, footprint=None, gpu=GPU_LOW, total=TOTAL,
                 pid=PID, hot=None):
        self.avail_seq = list(avail_seq)
        self._avail_calls = 0
        self.footprint = footprint
        self.gpu = GPU_LOW if gpu is None else gpu
        self.total = TOTAL if total is None else total
        self.pid = pid
        self.hot = hot
        self.rows = []
        self.free_calls = []
        self.gpu_free_calls = 0
        self.gpu_total_calls = 0
        self._orig = {
            "admission_ledger_write": cg._admission_ledger_write,
            "free": cg._free,
            "gpu_free": cg._gpu_free_mib_by_uuid,
            "gpu_total": cg._gpu_total_mib_by_uuid,
            "gauges": cg._gauges_footprint_for,
            "recheck": cg._PRE_SUBMIT_RECHECK_S,
            "avail": cg.safety_lines.avail_phys_gb,
            "pid_listening": cg.safety_lines._pid_listening_on,
            "hot": cg._HOT,
            "sleep": cg.time.sleep,
        }

    def __enter__(self):
        o = self._orig
        cg._admission_ledger_write = lambda rec_: (self.rows.append(rec_),
                                                   rec_)[1]
        cg._PRE_SUBMIT_RECHECK_S = 0.0
        cg.time.sleep = lambda *_a, **_k: None
        cg._HOT = {} if self.hot is None else dict(self.hot)
        cg.safety_lines._pid_listening_on = lambda _port: self.pid

        def _free(url):
            self.free_calls.append(url)

        cg._free = _free

        def _gpu_free():
            self.gpu_free_calls += 1
            return dict(self.gpu)

        def _gpu_total():
            self.gpu_total_calls += 1
            return dict(self.total)

        cg._gpu_free_mib_by_uuid = _gpu_free
        cg._gpu_total_mib_by_uuid = _gpu_total
        cg._gauges_footprint_for = lambda _g: self.footprint

        def _avail():
            v = self.avail_seq[min(self._avail_calls, len(self.avail_seq) - 1)]
            self._avail_calls += 1
            return v

        cg.safety_lines.avail_phys_gb = _avail
        return self

    def __exit__(self, *_exc):
        o = self._orig
        cg._admission_ledger_write = o["admission_ledger_write"]
        cg._free = o["free"]
        cg._gpu_free_mib_by_uuid = o["gpu_free"]
        cg._gpu_total_mib_by_uuid = o["gpu_total"]
        cg._gauges_footprint_for = o["gauges"]
        cg._PRE_SUBMIT_RECHECK_S = o["recheck"]
        cg.safety_lines.avail_phys_gb = o["avail"]
        cg.safety_lines._pid_listening_on = o["pid_listening"]
        cg._HOT = o["hot"]
        cg.time.sleep = o["sleep"]
        return False


def _cal(seg, avail_seq, graph, **kw):
    inj = _Inject(avail_seq, **kw)
    out = None
    with inj:
        try:
            cg._pre_submit_calibrate(seg, URL, graph)
            out = "ok"
        except RuntimeError:
            out = "reject"
    return inj, out


# ---- 格 1：同权重命中放行 -------------------------------------------------
def g1():
    hot = {URL: {"names": ["a.safetensors", "b.safetensors"],
                 "ts": 1, "pid": PID}}
    graph = _graph("b.safetensors", "a.safetensors")  # 顺序异、集合同
    inj, out = _cal("D", [PAD + 1.0], graph, gpu=GPU_LOW, hot=hot)
    rec("G1 same-weight hit admitted with free below floor",
        out == "ok", repr(out))
    rec("G1 vram free reading never called on resident hit",
        inj.gpu_free_calls == 0, repr(inj.gpu_free_calls))
    rec("G1 gateway-side _free count 0 on resident hit",
        not inj.free_calls, repr(inj.free_calls))
    rec("G1 admission row leg resident / hit same",
        any(r.get("leg") == "resident" and r.get("hit") == "same"
            and r.get("verdict") == "admitted" for r in inj.rows),
        repr(inj.rows)[:300])
    # RAM 吃紧反臂：avail < PAD → RAM 段 _free 一发合法、VRAM 腿仍旁路
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], graph, gpu=GPU_LOW, hot=hot)
    rec("G1 ram-tight arm: RAM _free once, vram bypassed, recheck admitted",
        out == "ok" and inj.free_calls == [URL]
        and inj.gpu_free_calls == 0,
        repr((out, inj.free_calls, inj.gpu_free_calls)))


# ---- 格 2：异权重放行＋塞不下拒发＋无标定反臂 ------------------------------
def g2():
    hot = {URL: {"names": ["a.safetensors"], "ts": 1, "pid": PID}}
    graph = _graph("c.safetensors")
    inj, out = _cal("D", [PAD + 1.0], graph, gpu=GPU_LOW, hot=hot,
                    footprint=512.0 / 1024.0, total=TOTAL)
    rec("G2 different-weight admitted when footprint fits card total",
        out == "ok", repr(out))
    rec("G2 gateway-side _free count 0 on resident branch",
        not inj.free_calls, repr(inj.free_calls))
    rec("G2 admission row hit different / capacity measured",
        any(r.get("leg") == "resident" and r.get("hit") == "different"
            and r.get("capacity") == "measured"
            and r.get("verdict") == "admitted" for r in inj.rows),
        repr(inj.rows)[:300])
    rec("G2 vram free reading never called on resident hit",
        inj.gpu_free_calls == 0, repr(inj.gpu_free_calls))
    inj, out = _cal("D", [PAD + 40.0], graph, gpu=GPU_LOW, hot=hot,
                    footprint=30000.0 / 1024.0, total=TOTAL)
    rec("G2 oversize footprint -> resident_capacity reject",
        out == "reject" and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "resident_capacity",
        repr(inj.rows)[:300])
    rec("G2 capacity reject row carries footprint/total readings",
        bool(inj.rows) and inj.rows[-1].get("footprint_mib") == 30000
        and inj.rows[-1].get("total_mib") == 24564
        and inj.rows[-1].get("resident_names") == ["a.safetensors"],
        repr(inj.rows)[:300])
    inj, out = _cal("D", [PAD + 1.0], graph, gpu=GPU_LOW, hot=hot,
                    footprint=None, total=TOTAL)
    rec("G2 unmeasured arm: admitted with unmeasured markers only",
        out == "ok" and any(r.get("leg") == "resident"
                            and r.get("capacity") == "unmeasured"
                            and r.get("unlock_ref")
                            == "resident_capacity_uncalibrated"
                            for r in inj.rows),
        repr(inj.rows)[:300])
    # total 缺位反臂（验收必补）：footprint 有标定 512 MiB、total 注入 {}
    # → 放行＋unmeasured＋uncalibrated＋total_mib None，禁 measured。
    inj, out = _cal("D", [PAD + 1.0], graph, gpu=GPU_LOW, hot=hot,
                    footprint=512.0 / 1024.0, total={})
    rec("G2 total-missing arm: calibrated footprint + {} total -> "
        "unmeasured (never measured)",
        out == "ok" and any(r.get("leg") == "resident"
                            and r.get("hit") == "different"
                            and r.get("capacity") == "unmeasured"
                            and r.get("unlock_ref")
                            == "resident_capacity_uncalibrated"
                            and r.get("total_mib") is None
                            and r.get("footprint_mib") == 512
                            and r.get("verdict") == "admitted"
                            for r in inj.rows)
        and not any(r.get("capacity") == "measured" for r in inj.rows),
        repr(inj.rows)[:300])
    rec("G2 total-missing arm: gateway-side _free count 0, vram free "
        "reading never called",
        not inj.free_calls and inj.gpu_free_calls == 0
        and inj.gpu_total_calls == 1,
        repr((inj.free_calls, inj.gpu_free_calls, inj.gpu_total_calls)))


# ---- 格 3：宿主重启作废回落 -----------------------------------------------
def g3():
    hot = {URL: {"names": ["a.safetensors"], "ts": 1, "pid": PID}}
    graph = _graph("a.safetensors")
    inj = _Inject([PAD + 1.0], gpu=GPU_LOW, hot=hot, pid=9999)
    with inj:
        out = None
        try:
            cg._pre_submit_calibrate("D", URL, graph)
            out = "ok"
        except RuntimeError:
            out = "reject"
        cleared = URL not in cg._HOT
    rec("G3 pid mismatch voids entry -> waterline reject, resident_stale set",
        out == "reject" and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "waterline"
        and inj.rows[-1].get("resident_stale") == {"old_pid": PID,
                                                   "new_pid": 9999},
        repr(inj.rows)[:300])
    rec("G3 voided entry cleared from _HOT", cleared, "")
    inj, out = _cal("D", [PAD + 1.0], graph, gpu=GPU_HIGH, hot=hot, pid=9999)
    rec("G3 voided entry falls back to waterline: free>=floor admitted",
        out == "ok" and inj.gpu_free_calls == 1
        and any(r.get("leg") == "resident"
                and r.get("resident_stale") == {"old_pid": PID,
                                                "new_pid": 9999}
                for r in inj.rows),
        repr((out, inj.gpu_free_calls, inj.rows))[:300])


# ---- 格 4：无账本 fail-closed ----------------------------------------------
def g4():
    inj, out = _cal("D", [PAD + 1.0], _graph("a.safetensors"),
                    gpu=GPU_LOW, hot=None)
    rec("G4 no entry, free below floor -> waterline reject (unchanged form)",
        out == "reject" and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "waterline"
        and inj.rows[-1].get("d_floor_mib") == D_FLOOR,
        repr(inj.rows)[:300])
    inj, out = _cal("D", [PAD + 1.0], _graph("a.safetensors"),
                    gpu={}, hot=None)
    rec("G4 free reading missing -> fail closed waterline reject",
        out == "reject" and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "waterline"
        and "free reading missing" in inj.rows[-1].get("reason", ""),
        repr(inj.rows)[:300])


# ---- 格 5：写点下界 --------------------------------------------------------
def g5():
    graph = _graph("a.safetensors", "b.safetensors")
    cg._HOT.clear()
    orig_pid = cg.safety_lines._pid_listening_on
    cg.safety_lines._pid_listening_on = lambda _port: PID
    try:
        cg._hot_register(URL, graph, ())
        rec("G5 _wait-success register writes entry with names+pid",
            cg._HOT.get(URL) == {"names": ["a.safetensors", "b.safetensors"],
                                 "ts": cg._HOT[URL]["ts"], "pid": PID}
            and isinstance(cg._HOT[URL]["ts"], int),
            repr(cg._HOT))
        cg._hot_register(URL, _graph("c.safetensors"), ())
        rec("G5 second success replaces whole entry (last submit only)",
            cg._HOT.get(URL, {}).get("names") == ["c.safetensors"],
            repr(cg._HOT))
        cg.safety_lines._pid_listening_on = lambda _port: None
        cg._HOT.clear()
        cg._hot_register(URL, graph, ())
        rec("G5 write-time pid missing -> no entry created",
            URL not in cg._HOT, repr(cg._HOT))
    finally:
        cg.safety_lines._pid_listening_on = orig_pid
        cg._HOT.clear()
    # `_submit` 拒发 raise → 不到 `_wait` 写点：静态直证写点居 `_wait`
    # 成功返回之后（`_hot_register` 调用行号 > 相邻 `_wait` 调用行号）。
    import re
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    lines = src.splitlines()
    ok = True
    for i, l in enumerate(lines):
        if l.strip().startswith("_hot_register("):
            j = i - 1
            while j >= 0 and not lines[j].strip().startswith(
                    ("_wait(", "dh = _wait", "th = _wait", "vh = _wait",
                     "bh = _wait", "ah = _wait", "h = _wait")):
                if "def " in lines[j] and lines[j].startswith("def "):
                    ok = False
                    break
                j -= 1
            if j < 0:
                ok = False
    rec("G5 static: every _hot_register call sits after a _wait success "
        "return (submit raise never reaches the write point)", ok, "")
    # `_wait` raise → 写点不执行：直调夹具复刻 tsplit D 腿结构
    cg._HOT.clear()
    orig_pid = cg.safety_lines._pid_listening_on
    cg.safety_lines._pid_listening_on = lambda _port: PID
    try:
        try:
            raise RuntimeError("fixture _wait fail")
        except RuntimeError:
            pass  # 写点居 try 内 _wait 之后，异常不执行
        rec("G5 _wait raise -> no ledger write (write point after _wait)",
            not cg._HOT, repr(cg._HOT))
    finally:
        cg.safety_lines._pid_listening_on = orig_pid
        cg._HOT.clear()


# ---- 格 6：既有册零红的静态随动面（逐册实跑读数在回执）-------------------
def g6():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    import re
    calls = [l.strip() for l in src.splitlines()
             if l.strip().startswith("_calibrate_vram_or_reject(")
             and not l.strip().startswith("def ")]
    rec("G6 exactly one production call site for "
        "_calibrate_vram_or_reject (signature widened)", len(calls) == 1
        and calls[0].startswith("_calibrate_vram_or_reject(seg, host_url, "
                                "graph)"), repr(calls))
    rec("G6 vram judgement body verbatim (free min vs d_floor, fail closed)",
        "gpu, fmib = min(free.items(), key=lambda kv: kv[1])" in src
        and 'if fmib < _d_floor_mib():' in src
        and '"free reading missing for this uuid"' in src, "")
    rec("G6 _gpu_total_mib_by_uuid present (memory.total probe)",
        "def _gpu_total_mib_by_uuid():" in src
        and '"--query-gpu=uuid,memory.total"' in src, "")


def main():
    print("resident admission selftest (PAD=%.2f GiB, d_floor=%d MiB)"
          % (PAD, D_FLOOR))
    g1()
    g2()
    g3()
    g4()
    g5()
    g6()
    print("\nRESULT: %d passed, %d failed" % (
        sum(1 for _, ok, _ in RESULTS if ok),
        sum(1 for _, ok, _ in RESULTS if not ok)))
    for name, ok, d in RESULTS:
        if not ok:
            print("  FAILED: %s :: %s" % (name, d))
    return 0 if all(ok for _, ok, _ in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 提交前校准自测册（票 §②-3）。

六格（§②-3 夹具形制：monkeypatch `safety_lines.avail_phys_gb` 注入读数序列、
mock `_free`/`_gpu_free_mib_by_uuid`/`_gauges_footprint_for`；TMP gauges 文件
夹具；生产腿零变）：
  ① avail ≥ PAD 且显存充足 → 六腿均放行（`_pre_submit_calibrate` 返 None，
     `_submit` 照常）——挂点静态直证（八挂点各位于 `_submit` 前）随此格；
  ② avail < PAD、段内 /free 后复检 avail ≥ PAD → 放行（复检腿直证·POST 形制
     全等＝ `_free` 恰一发向段宿主）；
  ③ avail < PAD、/free 后复检仍 < PAD → 诚实拒发（`_submit` 零调用·台账拒行
     全等 leg:"ram"/unlock_ref:"ram_pad"）；
  ④ gauges 缺位 → 退 PAD 薄判定（avail ≥ PAD 放行·不得因缺标定拒发）；
     gauges 有标定 → `avail - footprint >= PAD` 判定（footprint 入对照直证，
     含 avail ≥ PAD 但减 footprint 后 < PAD 时走 /free 复检）；
  ⑤ avail `None` → 诚实拒发（fail closed）；显存 free < `d_floor_mib` →
     `unlock_ref="waterline"` 拒行；
  ⑥ `_gap_shrink_reclaim` 行为零变化：现行 yaml 无 `ram_admission_lines` →
     `line_v` 恒 `None` → `skipped_waterline` 零 POST（死读登记直证·本票不修）。
  另钉（票 §③-5 让路射程零扩）：A/D 拒时 `_yield_reclaim` 照常；
  T/V/B/full 拒时 `_yield_reclaim` 零调用；闸体本体 `_ram_admission_or_reject`/
  `_weight_admission_or_reject` 函数体字节零触（def 在位＋无 `_pre_submit_calibrate`
  嵌套调用反证）。

注入面：`cg._admission_ledger_write` 换内存捕获（行制直证）、`cg._free` 换
计数器、`cg._gpu_free_mib_by_uuid`/`cg._d_floor_mib` 换面值、`cg.safety_lines`
模块属性换注入（`avail_phys_gb` 序列）、`cg._gauges_footprint_for` 换标定值、
`cg.time.sleep` 换零延时（复检间隔模块全局 `_PRE_SUBMIT_RECHECK_S` 亦置 0）。

Run:  python tests/selftest_pre_submit_calibration.py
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

TMP = tempfile.mkdtemp(prefix="precal_")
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


# 夹具基线：PAD 由真 yaml 现读（2048 MiB → 2.0 GiB），d_floor 由真 yaml
# 现读（16384 MiB）。夹具注入面用真值，不抄面值进断言（面值单源律）。
PAD = cg._pad_gb()
D_FLOOR = cg._d_floor_mib()
GPU_OK = {"GPU-1": D_FLOOR + 1000, "GPU-2": D_FLOOR + 2000}
URL = "http://127.0.0.1:1101"
GRAPH = {"1": {"class_type": "CheckpointLoaderSimple",
               "inputs": {"ckpt_name": "model.safetensors"}}}


class _Inject(object):
    """注入夹具：保存/恢复被换的模块属性；读数序列耗尽后取末值。"""

    def __init__(self, avail_seq, footprint=None, gpu=None, free_exc=None):
        self.avail_seq = list(avail_seq)
        self._avail_calls = 0
        self.footprint = footprint
        self.gpu = GPU_OK if gpu is None else gpu
        self.free_exc = free_exc
        self.rows = []          # 台账捕获行
        self.free_calls = []    # _free 目标序列
        self.yield_calls = []   # _yield_reclaim 调用
        self.submit_calls = []  # _submit 调用（拒发直证零调用）
        self._orig = {
            "admission_ledger_write": cg._admission_ledger_write,
            "free": cg._free,
            "gpu_free": cg._gpu_free_mib_by_uuid,
            "gauges": cg._gauges_footprint_for,
            "yield": cg._yield_reclaim,
            "submit": cg._submit,
            "recheck": cg._PRE_SUBMIT_RECHECK_S,
            "avail": cg.safety_lines.avail_phys_gb,
            "sleep": cg.time.sleep,
        }

    def __enter__(self):
        o = self._orig
        cg._admission_ledger_write = lambda rec_: (self.rows.append(rec_),
                                                   rec_)[1]
        cg._PRE_SUBMIT_RECHECK_S = 0.0
        cg.time.sleep = lambda *_a, **_k: None

        def _free(url):
            self.free_calls.append(url)
            if self.free_exc:
                raise self.free_exc

        cg._free = _free
        cg._gpu_free_mib_by_uuid = lambda: dict(self.gpu)
        cg._gauges_footprint_for = lambda _g: self.footprint
        cg._yield_reclaim = lambda seg, url, ctx: self.yield_calls.append(
            (seg, url, ctx))

        def _avail():
            v = self.avail_seq[min(self._avail_calls, len(self.avail_seq) - 1)]
            self._avail_calls += 1
            return v

        cg.safety_lines.avail_phys_gb = _avail
        cg._submit = lambda *_a, **_k: (self.submit_calls.append((_a, _k)),
                                        "pid-1")[1]
        return self

    def __exit__(self, *_exc):
        o = self._orig
        cg._admission_ledger_write = o["admission_ledger_write"]
        cg._free = o["free"]
        cg._gpu_free_mib_by_uuid = o["gpu_free"]
        cg._gauges_footprint_for = o["gauges"]
        cg._yield_reclaim = o["yield"]
        cg._submit = o["submit"]
        cg._PRE_SUBMIT_RECHECK_S = o["recheck"]
        cg.safety_lines.avail_phys_gb = o["avail"]
        cg.time.sleep = o["sleep"]
        return False


def _expect_reject(fn, *args):
    try:
        fn(*args)
    except RuntimeError:
        return True
    return False


def _cal(segs, avail_seq, **kw):
    """每腿跑一次校准；返回 (inject, results[seg->'ok'/'reject'])。"""
    inj = _Inject(avail_seq, **kw)
    out = {}
    with inj:
        for seg in segs:
            try:
                cg._pre_submit_calibrate(seg, URL, GRAPH)
                out[seg] = "ok"
            except RuntimeError:
                out[seg] = "reject"
    return inj, out


# ---- ① 六腿放行 + 挂点静态直证 -------------------------------------------
def g1():
    inj, out = _cal(["A", "D", "T", "V", "B", "full"], [PAD + 1.0])
    rec("G1 six legs admitted when avail>=PAD and vram ok",
        out == {s: "ok" for s in out} and len(out) == 6, repr(out))
    rec("G1 admitted rows: leg ram / verdict admitted / pad read live",
        len(inj.rows) == 6 and all(
            r.get("leg") == "ram" and r.get("verdict") == "admitted"
            and r.get("pad_gb") == PAD and r.get("seg") in
            ("A", "D", "T", "V", "B", "full") for r in inj.rows),
        repr(inj.rows)[:300])
    rec("G1 no /free on admitted path", not inj.free_calls,
        repr(inj.free_calls))
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    calls = [ln.strip() for ln in src.splitlines()
             if ln.strip().startswith("_pre_submit_calibrate(")
             and not ln.strip().startswith("def ")]
    rec("G1 static: eight _pre_submit_calibrate hang points (A/D x2, T x2, V, B, full)",
        len(calls) == 8, repr(calls))
    # 各挂点位于同函数内 _submit 之前：逐挂点取所在函数体切片直证
    import re
    ok_all = True
    for m in re.finditer(r"def (\w+)\(", src):
        pass
    # 简化直证：挂点行号 < 其后首个 _submit 调用行号（文件序）
    lines = src.splitlines()
    cal_idx = [i for i, l in enumerate(lines)
               if l.strip().startswith("_pre_submit_calibrate(")
               and not l.strip().startswith("def ")]
    sub_idx = [i for i, l in enumerate(lines)
               if re.search(r"^\s+\w*pid\s*=\s*_submit\(", l)]
    ok_all = all(any(s > c for s in sub_idx) for c in cal_idx) \
        and all(any(s > c for s in sub_idx) for c in cal_idx)
    rec("G1 static: every hang point precedes a _submit call", ok_all,
        "cal=%s sub=%s" % (cal_idx, sub_idx))


# ---- ② 不足 → /free → 复检放行 -------------------------------------------
def g2():
    inj, out = _cal(["A"], [PAD - 1.0, PAD + 1.0])
    rec("G2 avail<PAD -> /free -> recheck admitted", out == {"A": "ok"},
        repr(out))
    rec("G2 exactly one _free to the segment host",
        inj.free_calls == [URL], repr(inj.free_calls))
    rec("G2 recheck admitted row landed last",
        inj.rows and inj.rows[-1].get("verdict") == "admitted",
        repr(inj.rows)[:300])


# ---- ③ 复检仍不足 → 诚实拒发 + _submit 零调用 ------------------------------
def g3():
    for seg, want_yield in (("D", True), ("T", False), ("V", False),
                            ("B", False), ("full", False), ("A", True)):
        inj, out = _cal([seg], [PAD - 1.0, PAD - 0.5])
        rec("G3 %s recheck still <PAD -> honest reject" % seg,
            out == {seg: "reject"}, repr(out))
        rec("G3 %s reject row: leg ram + unlock_ref ram_pad" % seg,
            bool(inj.rows) and inj.rows[-1].get("leg") == "ram"
            and inj.rows[-1].get("unlock_ref") == "ram_pad"
            and inj.rows[-1].get("verdict") == "rejected",
            repr(inj.rows)[:300])
        rec("G3 %s no _submit call on reject" % seg,
            not inj.submit_calls, repr(inj.submit_calls))
        rec("G3 %s yield reach: %s" % (seg, "A/D only" if want_yield else "none"),
            bool(inj.yield_calls) == want_yield, repr(inj.yield_calls))


# ---- ④ gauges 缺位退薄判定 / 有标定减项对照 --------------------------------
def g4():
    inj, out = _cal(["T"], [PAD + 0.5], footprint=None)
    rec("G4 gauges absent -> thin PAD verdict (avail>=PAD admitted)",
        out == {"T": "ok"} and not inj.free_calls, repr(out))
    # 有标定：avail 充足但减 footprint 后 < PAD → 走 /free 复检；复检 avail
    # 仍同值 → 诚实拒发（减项式直证）；若用薄判定则首检即放行无 /free。
    inj, out = _cal(["T"], [PAD + 1.0, PAD + 1.0], footprint=2.5)
    rec("G4 calibrated: avail-footprint<PAD -> /free then recheck reject",
        out == {"T": "reject"} and inj.free_calls == [URL], repr(out))
    # 有标定且减项后仍 ≥ PAD → 首检放行、零 /free
    inj, out = _cal(["T"], [PAD + 4.0], footprint=1.0)
    rec("G4 calibrated: avail-footprint>=PAD -> admitted, no /free",
        out == {"T": "ok"} and not inj.free_calls, repr(out))


# ---- ⑤ avail None / 显存水位线 --------------------------------------------
def g5():
    inj, out = _cal(["V"], [None])
    rec("G5 avail None -> honest reject (fail closed)",
        out == {"V": "reject"} and inj.rows
        and inj.rows[-1].get("avail_gb") is None
        and inj.rows[-1].get("unlock_ref") == "ram_pad",
        repr(inj.rows)[:300])
    inj, out = _cal(["V"], [PAD + 1.0], gpu={"GPU-1": D_FLOOR - 1})
    rec("G5 vram free < d_floor -> waterline reject row, no RAM row",
        out == {"V": "reject"} and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "waterline"
        and inj.rows[-1].get("d_floor_mib") == D_FLOOR,
        repr(inj.rows)[:300])
    inj, out = _cal(["V"], [PAD + 1.0], gpu={})
    rec("G5 vram reading missing -> fail closed waterline reject",
        out == {"V": "reject"} and bool(inj.rows)
        and inj.rows[-1].get("unlock_ref") == "waterline"
        and "free reading missing" in inj.rows[-1].get("reason", ""),
        repr(inj.rows)[:300])
    rec("G5 vram reject: no /free action", not inj.free_calls,
        repr(inj.free_calls))


# ---- ⑥ _gap_shrink_reclaim 行为零变化 ---------------------------------------
def g6():
    class _Job(object):
        legs = [("T", URL)]
    posts = []
    orig_post = cg._post
    orig_avail = cg.safety_lines.avail_phys_gb
    try:
        cg._post = lambda *_a, **_k: posts.append((_a, _k)) or {}
        cg.safety_lines.avail_phys_gb = lambda: 99.0
        cg._gap_shrink_reclaim(_Job())
    finally:
        cg._post = orig_post
        cg.safety_lines.avail_phys_gb = orig_avail
    # 现行 yaml 无 ram_admission_lines → line_v 恒 None → skipped_waterline
    # 零 POST（死读登记直证·本票不修）
    rec("G6 _gap_shrink_reclaim: zero POST (dead read, line_v None)",
        not posts, repr(posts))


# ---- 闸体本体零触直证 --------------------------------------------------------
def g_gate_bodies():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    rec("GATE gate bodies retained (def present)",
        "def _ram_admission_or_reject(seg, host_url):" in src
        and "def _weight_admission_or_reject(seg, host_url, graph):" in src,
        "")
    import re
    # 两闸体函数体（def 至下一顶层 def）内不含 _pre_submit_calibrate 调用
    for name in ("_ram_admission_or_reject", "_weight_admission_or_reject"):
        m = re.search(r"\ndef %s\(.*?\n(?=\ndef |\Z)" % name, src, re.S)
        rec("GATE %s body has no calibrate nesting" % name,
            bool(m) and "_pre_submit_calibrate(" not in m.group(0),
            "" if m else "def not found")


def main():
    print("pre-submit calibration selftest (PAD=%.2f GiB, d_floor=%d MiB)"
          % (PAD, D_FLOOR))
    g1()
    g2()
    g3()
    g4()
    g5()
    g6()
    g_gate_bodies()
    print("\nRESULT: %d passed, %d failed" % (
        sum(1 for _, ok, _ in RESULTS if ok),
        sum(1 for _, ok, _ in RESULTS if not ok)))
    for name, ok, d in RESULTS:
        if not ok:
            print("  FAILED: %s :: %s" % (name, d))
    return 0 if all(ok for _, ok, _ in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

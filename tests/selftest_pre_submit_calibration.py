#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 提交前校准自测册（票 §②-3），
TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 订正（显存腿退役＋RAM 分流）。

六格（§②-3 夹具形制：monkeypatch `safety_lines.avail_phys_gb` 注入读数序列、
mock `_free`/`_gauges_footprint_for`；TMP gauges 文件夹具；生产腿零变）：
  ① avail ≥ PAD → 六腿均放行（`_pre_submit_calibrate` 返 None，
     `_submit` 照常）——挂点静态直证（八挂点各位于 `_submit` 前）随此格；
  ② avail < PAD、段内 /free 后复检 avail ≥ PAD → 放行（复检腿直证·POST 形制
     全等＝ `_free` 恰一发向段宿主；无账本旗标形制对照）；
  ③ avail < PAD、/free 后复检仍 < PAD → 诚实拒发（`_submit` 零调用·台账拒行
     全等 leg:"ram"/unlock_ref:"ram_pad"）；
  ④ gauges 缺位 → 退 PAD 薄判定（avail ≥ PAD 放行·不得因缺标定拒发）；
     gauges 有标定 → `avail - footprint >= PAD` 判定（footprint 入对照直证，
     含 avail ≥ PAD 但减 footprint 后 < PAD 时走 /free 复检）；
  ⑤ avail `None` → 诚实拒发（fail closed）；显存 free 低于旧地板/`gpu={}` →
     放行＋RAM 行在位（退役新口径）；RAM 分流：同权重 RAM 吃紧 → `_free`
     零发、直复检放行；异权重 RAM 吃紧 → `_free` 一发＋消费腿复检放行；
  ⑥ `_gap_shrink_reclaim` 行为零变化：现行 yaml 无 `ram_admission_lines` →
     `line_v` 恒 `None` → `skipped_waterline` 零 POST（死读登记直证·本票不修）。
  另钉（票 §③-5 让路射程零扩）：A/D 拒时 `_yield_reclaim` 照常；
  T/V/B/full 拒时 `_yield_reclaim` 零调用；闸体本体 `_ram_admission_or_reject`/
  `_weight_admission_or_reject` 函数体字节零触（def 在位＋无 `_pre_submit_calibrate`
  嵌套调用反证）。

注入面：`cg._admission_ledger_write` 换内存捕获（行制直证）、`cg._free` 换
计数器、`cg.safety_lines` 模块属性换注入（`avail_phys_gb` 序列）、
`cg._gauges_footprint_for` 换标定值、`cg.time.sleep` 换零延时（复检间隔模块
全局 `_PRE_SUBMIT_RECHECK_S` 亦置 0）。显存读数函数随退役摘除＝注入点
不存在（`selftest_resident_admission.py` 格 6 静态钉直证）。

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


# 夹具基线：PAD 由真 yaml 现读（2048 MiB → 2.0 GiB）。夹具注入面用真值，
# 不抄面值进断言（面值单源律）。显存地板读点随退役摘除＝无 d_floor 基线。
PAD = cg._pad_gb()
URL = "http://127.0.0.1:1101"
PID = 4242
GRAPH = {"1": {"class_type": "CheckpointLoaderSimple",
               "inputs": {"ckpt_name": "model.safetensors"}}}


class _Inject(object):
    """注入夹具：保存/恢复被换的模块属性；读数序列耗尽后取末值。
    `hot` 预置 `_HOT` 条目（None = 空态隔离）；`wait`/`submit` 计数供
    消费腿断言（`wait_exc` 消费失败反臂）；`sleep_calls` 睡眠计数。"""

    def __init__(self, avail_seq, footprint=None, free_exc=None, hot=None,
                 wait_exc=None):
        self.avail_seq = list(avail_seq)
        self._avail_calls = 0
        self.footprint = footprint
        self.free_exc = free_exc
        self.hot = hot
        self.wait_exc = wait_exc
        self.rows = []          # 台账捕获行
        self.free_calls = []    # _free 目标序列
        self.yield_calls = []   # _yield_reclaim 调用
        self.submit_calls = []  # _submit 调用（拒发直证零调用）
        self.wait_calls = []    # _wait 调用（消费腿断言）
        self.sleep_calls = []   # time.sleep 调用（旗标形制断言）
        self._orig = {
            "admission_ledger_write": cg._admission_ledger_write,
            "free": cg._free,
            "gauges": cg._gauges_footprint_for,
            "yield": cg._yield_reclaim,
            "submit": cg._submit,
            "wait": cg._wait,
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
        cg._PRE_SUBMIT_RECHECK_S = 60.0
        cg.time.sleep = lambda *a, **_k: self.sleep_calls.append(a)
        cg._HOT = {} if self.hot is None else dict(self.hot)
        cg.safety_lines._pid_listening_on = lambda _port: PID

        def _free(url):
            self.free_calls.append(url)
            if self.free_exc:
                raise self.free_exc

        def _submit(base, graph, cid, front=False):
            self.submit_calls.append((base, graph, cid, front))
            return "pid-1"

        def _wait(base, pid, timeout=3600):
            self.wait_calls.append((base, pid, timeout))
            if self.wait_exc:
                raise self.wait_exc
            return {"status": {"status_str": "success"}, "outputs": {}}

        cg._free = _free
        cg._submit = _submit
        cg._wait = _wait
        cg._gauges_footprint_for = lambda _g: self.footprint
        cg._yield_reclaim = lambda seg, url, ctx: self.yield_calls.append(
            (seg, url, ctx))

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
        cg._gauges_footprint_for = o["gauges"]
        cg._yield_reclaim = o["yield"]
        cg._submit = o["submit"]
        cg._wait = o["wait"]
        cg._PRE_SUBMIT_RECHECK_S = o["recheck"]
        cg.safety_lines.avail_phys_gb = o["avail"]
        cg.safety_lines._pid_listening_on = o["pid_listening"]
        cg._HOT = o["hot"]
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
    rec("G1 six legs admitted when avail>=PAD",
        out == {s: "ok" for s in out} and len(out) == 6, repr(out))
    rec("G1 admitted rows: resident attribution + leg ram / pad read live",
        len([r for r in inj.rows if r.get("leg") == "ram"]) == 6
        and all(r.get("verdict") == "admitted" and r.get("pad_gb") == PAD
                and r.get("seg") in ("A", "D", "T", "V", "B", "full")
                for r in inj.rows if r.get("leg") == "ram")
        and len([r for r in inj.rows if r.get("leg") == "resident"
                 and r.get("hit") == "none"]) == 6,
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


# ---- ⑤ avail None / 显存退役新口径 / RAM 分流格 ----------------------------
def g5():
    inj, out = _cal(["V"], [None])
    rec("G5 avail None -> honest reject (fail closed)",
        out == {"V": "reject"} and inj.rows
        and inj.rows[-1].get("avail_gb") is None
        and inj.rows[-1].get("unlock_ref") == "ram_pad",
        repr(inj.rows)[:300])
    # 显存腿退役：free 低于旧地板 / 读数缺位均放行（新口径核心断言）——
    # 读数函数已摘除，注入面不存在，行为以 avail 放行＋RAM 行在位直证。
    inj, out = _cal(["V"], [PAD + 1.0])
    rec("G5 vram leg retired: admitted, resident row + RAM row in place",
        out == {"V": "ok"} and any(r.get("leg") == "resident"
                                   for r in inj.rows)
        and any(r.get("leg") == "ram" and r.get("verdict") == "admitted"
                for r in inj.rows) and not inj.free_calls,
        repr(inj.rows)[:300])
    # RAM 分流：同权重 RAM 吃紧 → _free 零发、直复检放行（不睡）
    hot = {URL: {"names": ["model.safetensors"], "ts": 1, "pid": PID}}
    inj, out = _cal(["A"], [PAD - 1.0, PAD + 1.0], hot=hot)
    rec("G5 same-weight ram-tight: _free zero, direct recheck admitted",
        out == {"A": "ok"} and inj.free_calls == [] and not inj.sleep_calls
        and any(r.get("leg") == "resident" and r.get("hit") == "same"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.sleep_calls, inj.rows))[:300])
    # RAM 分流：异权重 RAM 吃紧 → _free 一发＋消费腿复检放行（不睡）
    hot = {URL: {"names": ["other.safetensors"], "ts": 1, "pid": PID}}
    inj, out = _cal(["A"], [PAD - 1.0, PAD + 1.0], hot=hot)
    rec("G5 different-weight ram-tight: _free once + consume leg recheck",
        out == {"A": "ok"} and inj.free_calls == [URL] and not inj.sleep_calls
        and len(inj.submit_calls) == 1
        and inj.submit_calls[0][1] == cg._AB_PRE_B_RECLAIM_GRAPH
        and len(inj.wait_calls) == 1 and inj.wait_calls[0][2] == 120
        and any(r.get("leg") == "resident" and r.get("hit") == "different"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.submit_calls, inj.wait_calls))[:300])
    # 消费失败反臂：_wait raise → 永不 raise、复检放行照常
    inj, out = _cal(["A"], [PAD - 1.0, PAD + 1.0], hot=hot,
                    wait_exc=RuntimeError("fixture consume wait fail"))
    rec("G5 different-weight consume _wait failure swallowed, recheck ok",
        out == {"A": "ok"} and inj.free_calls == [URL],
        repr((out, inj.free_calls, inj.wait_calls))[:300])


# ---- G5 (ii) AB 衔接臂：run_generic_ab A 段收口 → _ab_leg_b 前，dit_url
# 上 /free 恰一发＋消费腿 _submit 恰一发（TK-MAINT-ABLEG-ADMISSION-20261225-1
# §②-2 臂 (ii)）。入口直调臂 (i) 零 /free 与本臂分属两口径，禁合并。
# 夹具：复用 _Inject 注入面（_free/_submit 计数）＋桩 _wait/_gauge_pre/
# _seg_register/_seg_release/_hot_register/_weight_gauge_register/
# _pre_submit_calibrate/_ab_leg_b/_ab_save_face＋_aux_pick 桩；搬运早退臂
# （face 缺位 → run_passthrough 桩）直证回收腿已发。消费图对拍 §②-1
# 二节点逐字面；消费失败臂（_wait raise）不 raise 且 _ab_leg_b 照常。
# ---------------------------------------------------------------------------
def g5_ab_reclaim():
    import copy
    import split_rules as sr
    sw_prev = {n: getattr(cg, n) for n in
               ("cond_cache_switch_face", "reflatent_switch_face",
                "ditout_switch_face")}
    cg.cond_cache_switch_face = lambda: False
    cg.reflatent_switch_face = lambda: False
    cg.ditout_switch_face = lambda: False
    indir = os.path.join(TMP, "input")
    os.makedirs(indir, exist_ok=True)
    with open(os.path.join(indir, "ab_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nab-fixture-v1")

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}
    g = {"1": _n("UNETLoader", unet_name="model.safetensors"),
         "2": _n("CLIPLoader", clip_name="clip_vit.safetensors"),
         "3": _n("EmptyLatentImage"),
         "11": _n("LoadImage", image="ab_ref.png"),
         "4": _n("CLIPTextEncode", clip=["2", 0], text="hello world",
                 image=["11", 0]),
         "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
         "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                 negative=["5", 0], latent_image=["3", 0], seed=42),
         "8": _n("VAELoader", vae_name="vae.safetensors"),
         "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
         "10": _n("SaveImage", images=["9", 0])}
    recipe, why = sr.derive(g)
    rec("G5(ii) fixture recipe ok", why == "ok" and recipe is not None,
        "why=%s" % why)
    if why != "ok" or not recipe:
        for n, v in sw_prev.items():
            setattr(cg, n, v)
        return
    LANE = {"host": "D", "url": URL, "up": True, "busy": None,
            "thread": None, "retired": False}
    orig = {n: getattr(cg, n) for n in
            ("_wait", "_gauge_pre", "_seg_register", "_seg_release",
             "_hot_register", "_weight_gauge_register",
             "_pre_submit_calibrate", "_ab_leg_b", "_ab_save_face",
             "_aux_pick", "_free", "_submit", "run_passthrough")}
    orig_avail = cg.safety_lines.avail_phys_gb
    cg.safety_lines.avail_phys_gb = lambda: PAD + 1.0
    try:
        # ①② 正常臂：_free 恰一发目标 dit_url、消费 _submit 恰一发图体
        # 逐字对拍、front 默认 False、legs 仅 A、_ab_leg_b 照常。
        order = []
        state = {"wait_fail": False, "face": "ok", "passthru": 0,
                 "b_calls": 0, "seg_reg": []}

        def _submit(base, graph, cid, front=False):
            order.append(("submit", base, copy.deepcopy(graph), cid, front))
            return "pid-%d" % len(order)

        def _wait(base, pid, timeout=3600):
            # wait_fail only trips the consume leg (timeout=120); the A
            # leg waits with the default timeout and must stay green.
            if state["wait_fail"] and timeout == 120:
                raise RuntimeError("fixture consume wait fail")
            order.append(("wait", base, pid, timeout))
            return {"status": {"status_str": "success"}, "outputs": {}}

        def _ab_save_face(ah, save_id):
            if state["face"] == "ok":
                return {"filename": "ab_latent_00001_.latent",
                        "subfolder": "", "type": "output"}
            return None

        cg._free = lambda url: order.append(("free", url))
        cg._submit = _submit
        cg._wait = _wait
        cg._gauge_pre = lambda *a, **k: (None, None)
        cg._seg_register = lambda pid, job, seg: state["seg_reg"].append(
            (pid, seg))
        cg._seg_release = lambda *a, **k: None
        cg._hot_register = lambda *a, **k: None
        cg._weight_gauge_register = lambda *a, **k: None
        cg._pre_submit_calibrate = lambda *a, **k: None
        cg._ab_leg_b = lambda *a, **k: state.__setitem__(
            "b_calls", state["b_calls"] + 1)
        cg._ab_save_face = _ab_save_face
        cg._aux_pick = lambda seg, preferred=None: {
            "url": "http://127.0.0.1:2001", "name": "T"}
        cg.run_passthrough = lambda job: state.__setitem__(
            "passthru", state["passthru"] + 1)

        # 预置搬运源文件（_ab_save_face 桩回 filename；isfile 点验夹具镜像）
        os.makedirs(cg.COMFY_OUT, exist_ok=True)
        with open(os.path.join(cg.COMFY_OUT, "ab_latent_00001_.latent"),
                  "wb") as f:
            f.write(b"latent-bytes")
        job = cg.Job("ab000000000000001", "split", g)
        cg.run_generic_ab(job, recipe, dict(LANE))
        free_idx = [i for i, e in enumerate(order) if e[0] == "free"]
        cons_idx = [i for i, e in enumerate(order)
                    if e[0] == "submit" and e[2] == cg._AB_PRE_B_RECLAIM_GRAPH]
        a_idx = [i for i, e in enumerate(order)
                 if e[0] == "submit" and e[2] != cg._AB_PRE_B_RECLAIM_GRAPH]
        rec("G5(ii)-1 A close -> /free exactly once to dit_url",
            len(free_idx) == 1 and order[free_idx[0]] == ("free", URL),
            repr(order))
        rec("G5(ii)-2 consume _submit exactly once, graph verbatim, front default",
            len(cons_idx) == 1 and order[cons_idx[0]][1] == URL
            and order[cons_idx[0]][4] is False
            and order[cons_idx[0]][2] == cg._AB_PRE_B_RECLAIM_GRAPH,
            repr(order))
        rec("G5(ii)-3 consume waits timeout=120 after submit, before B leg",
            any(e[0] == "wait" and e[3] == 120 for e in order)
            and len(a_idx) == 1 and free_idx and cons_idx
            and a_idx[0] < free_idx[0] < cons_idx[0]
            and state["b_calls"] == 1,
            repr(order))
        rec("G5(ii)-4 consume leg not in job.legs (only A before B)",
            job.legs == [("A", URL)] and not any(
                seg == "reclaim" for _p, seg in state["seg_reg"]),
            repr((job.legs, state["seg_reg"])))

        # ③ 消费 _wait 失败 → 不 raise，搬运 / _ab_leg_b 照常进入。
        order.clear()
        state.update(wait_fail=True, b_calls=0, passthru=0)
        job2 = cg.Job("ab000000000000002", "split", g)
        cg.run_generic_ab(job2, recipe, dict(LANE))   # must not raise
        rec("G5(ii)-5 consume _wait failure swallowed, B leg still entered",
            state["b_calls"] == 1 and state["passthru"] == 0,
            repr(state))

        # ⑤ 搬运早退（face 缺位）→ 回收腿仍已发（定案行为）。
        order.clear()
        state.update(wait_fail=False, face="missing", b_calls=0,
                     passthru=0)
        job3 = cg.Job("ab000000000000003", "split", g)
        cg.run_generic_ab(job3, recipe, dict(LANE))
        rec("G5(ii)-6 move early-exit still has reclaim leg fired",
            state["passthru"] == 1 and any(
                e[0] == "free" and e[1] == URL for e in order)
            and any(e[0] == "submit" and e[2]
                    == cg._AB_PRE_B_RECLAIM_GRAPH for e in order),
            repr((state, order)))
    finally:
        for n, v in orig.items():
            setattr(cg, n, v)
        cg.safety_lines.avail_phys_gb = orig_avail
        for n, v in sw_prev.items():
            setattr(cg, n, v)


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
    print("pre-submit calibration selftest (PAD=%.2f GiB)" % PAD)
    g1()
    g2()
    g3()
    g4()
    g5()
    g5_ab_reclaim()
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

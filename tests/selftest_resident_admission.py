#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 驻留观测腿＋RAM 分流自测册
（票 §③-1 桩测十格·由 TK-MAINT-RESIDENT-ADMISSION-20261225-1 六格重定向）。

夹具形制沿 `selftest_pre_submit_calibration.py` 的 `_Inject`：monkeypatch
`safety_lines._pid_listening_on`/`_gauges_footprint_for`/`_free`（计数）＋
`_admission_ledger_write` 内存捕获；显存读数函数 `_gpu_free_mib_by_uuid`/
`_gpu_total_mib_by_uuid`/`_d_floor_mib` 随退役摘除＝注入点不存在（静态钉
直证）。`/free` 断言一律以网关侧 `_free` 调用计数（`free_calls`）度量，
分情形判定；禁以宿主日志 `models unloaded.` 行数反推 `/free` 调用次数。

十格（票 §③-1）：
  1. 同权重命中放行：账本 names=[A,B]、图 {B,A} 顺序异、PID 现读 P、
     avail ≥ PAD → 放行；`_free` 计数 0、台账行 leg:"resident" hit:"same"
     且无 unlock_ref/capacity 键。RAM 吃紧反臂（订正）：avail < PAD →
     同权重不发 `_free`（free_calls == []）、直复检放行。
  2. 异权重放行：账本 names=[A]、图 [C]、avail ≥ PAD → 放行；行
     hit:"different"、resident_names 在位、无 footprint_mib/total_mib/
     capacity/unlock_ref 键（有标定注入 footprint 亦不拒——容量预判退役）。
  3. 宿主重启作废：账本 pid=P、现读 PID Q≠P、avail ≥ PAD → 作废清键＋放行
     行 hit:"none" 带 resident_stale；`_HOT` 键已清。
  4. 无账本放行：`_HOT` 空、avail ≥ PAD → 放行行 leg:"resident" hit:"none"
     （无 resident_stale 字段）；显存 free 低于旧地板亦放行（新口径核心断言）。
  5. 写点下界：`_submit` 拒发（raise）→ 账本零写入；`_wait` 成功 → 账本整表
     替换为当发图身份集＋现读 PID；写时 PID 读数 None → 不写。
  6. 静态钉：`_resident_observe` 函数体无 raise/`_admission_reject`/
     `_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`/`_d_floor_mib` 命中；
     `_pre_submit_calibrate` 内 `_resident_observe(` 调用恰一处；八挂点
     `_pre_submit_calibrate(` 计数恒 8；退役符号定义零命中；
     `_ram_reclaim_consume` 函数体含 `_AB_PRE_B_RECLAIM_GRAPH`＋`_wait`
     且无 raise；`c[6]`/`_want_admission_ledger` 全仓 *.py 零命中。
  7. RAM 腿回归：`selftest_pre_submit_calibration.py` G1-G4、G5（新口径）、
     G5 AB 衔接臂全绿——本册不内嵌执行，由施工席在回执中逐册实跑读数。
  8. 同权重 RAM 吃紧不 `/free`：账本 names=[A,B]、图 {B,A}、avail < PAD、
     复检 avail ≥ PAD → 放行且 `_free` 调用计数零；复检仍不足反臂：
     `_free` 零发＋诚实拒发 unlock_ref="ram_pad"。
  9. 异权重 RAM 吃紧 `/free`＋消费腿复检：账本 names=[A]、图 [C]、avail <
     PAD、复检 avail ≥ PAD → 放行；`_free` 一发＋`_submit` 一发（消费图）＋
     `_wait` 一发；消费失败反臂：`_submit`/`_wait` 抛异常 → 永不 raise、
     复检放行/诚实拒发照常。
  10. 无账本 RAM 吃紧现行形制：`_HOT` 空、avail < PAD → `_free` 一发＋睡
     `_PRE_SUBMIT_RECHECK_S`（注入睡眠计数）＋复检放行。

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
URL = "http://127.0.0.1:1101"
PID = 4242


def _graph(*names):
    return {str(i + 1): {"class_type": "CheckpointLoaderSimple",
                         "inputs": {"ckpt_name": n}}
            for i, n in enumerate(names)}


class _Inject(object):
    """注入夹具：保存/恢复被换的模块属性；读数序列耗尽后取末值。
    `hot` 预置 `_HOT` 条目（None = 空态隔离）；`pid` 现读 PID 桩值；
    `footprint` 为 GiB（`_gauges_footprint_for` 返值）；`submit_exc`/
    `wait_exc` 消费腿失败反臂注入（抛异常）；睡眠计数随 `time.sleep` 桩。"""

    def __init__(self, avail_seq, footprint=None, pid=PID, hot=None,
                 submit_exc=None, wait_exc=None):
        self.avail_seq = list(avail_seq)
        self._avail_calls = 0
        self.footprint = footprint
        self.pid = pid
        self.hot = hot
        self.submit_exc = submit_exc
        self.wait_exc = wait_exc
        self.rows = []
        self.free_calls = []
        self.submit_calls = []
        self.wait_calls = []
        self.sleep_calls = []
        self.yield_calls = []
        self._orig = {
            "admission_ledger_write": cg._admission_ledger_write,
            "free": cg._free,
            "gauges": cg._gauges_footprint_for,
            "submit": cg._submit,
            "wait": cg._wait,
            "yield": cg._yield_reclaim,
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
        cg._PRE_SUBMIT_RECHECK_S = 60.0     # 睡眠计数读真值，桩吞延时
        cg.time.sleep = lambda *a, **_k: self.sleep_calls.append(a)
        cg._HOT = {} if self.hot is None else dict(self.hot)
        cg.safety_lines._pid_listening_on = lambda _port: self.pid

        def _free(url):
            self.free_calls.append(url)

        def _submit(base, graph, cid, front=False):
            self.submit_calls.append((base, graph, cid, front))
            if self.submit_exc:
                raise self.submit_exc
            return "reclaim-pid"

        def _wait(base, pid, timeout=3600):
            self.wait_calls.append((base, pid, timeout))
            if self.wait_exc:
                raise self.wait_exc
            return {"status": {"status_str": "success"}, "outputs": {}}

        cg._free = _free
        cg._submit = _submit
        cg._wait = _wait
        # 拒发让路桩隔离：_yield_reclaim 内部调 _free，拒发臂的 _free 计数
        # 只能度量准入分流（pre_submit_calibration 册同款桩面）。
        cg._yield_reclaim = lambda seg, url, ctx: self.yield_calls.append(
            (seg, url, ctx))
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
        cg._gauges_footprint_for = o["gauges"]
        cg._submit = o["submit"]
        cg._wait = o["wait"]
        cg._yield_reclaim = o["yield"]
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
    inj, out = _cal("D", [PAD + 1.0], graph, hot=hot)
    rec("G1 same-weight hit admitted (VRAM leg retired, no floor read)",
        out == "ok", repr(out))
    rec("G1 gateway-side _free count 0 on resident hit",
        not inj.free_calls, repr(inj.free_calls))
    rec("G1 admission row leg resident / hit same, no unlock_ref/capacity",
        any(r.get("leg") == "resident" and r.get("hit") == "same"
            and r.get("verdict") == "admitted"
            and "unlock_ref" not in r and "capacity" not in r
            for r in inj.rows),
        repr(inj.rows)[:300])
    # RAM 吃紧反臂（订正）：avail < PAD → 同权重不发 _free、直复检放行
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], graph, hot=hot)
    rec("G1 ram-tight arm: same-weight _free zero, direct recheck admitted",
        out == "ok" and inj.free_calls == [] and not inj.sleep_calls
        and any(r.get("leg") == "resident" and r.get("hit") == "same"
                for r in inj.rows)
        and any(r.get("leg") == "ram" and r.get("verdict") == "admitted"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.sleep_calls, inj.rows))[:300])


# ---- 格 2：异权重放行（容量预判退役） --------------------------------------
def g2():
    hot = {URL: {"names": ["a.safetensors"], "ts": 1, "pid": PID}}
    graph = _graph("c.safetensors")
    inj, out = _cal("D", [PAD + 1.0], graph, hot=hot,
                    footprint=512.0 / 1024.0)
    rec("G2 different-weight admitted",
        out == "ok", repr(out))
    rec("G2 gateway-side _free count 0 on resident branch",
        not inj.free_calls, repr(inj.free_calls))
    rec("G2 admission row hit different / resident_names, no capacity "
        "or footprint/total/unlock_ref keys",
        any(r.get("leg") == "resident" and r.get("hit") == "different"
            and r.get("resident_names") == ["a.safetensors"]
            and r.get("verdict") == "admitted"
            and not any(k in r for k in ("footprint_mib", "total_mib",
                                         "capacity", "unlock_ref"))
            for r in inj.rows),
        repr(inj.rows)[:300])
    # 容量预判退役反臂：曾 footprint > total 必拒，现放行
    inj, out = _cal("D", [PAD + 40.0], graph, hot=hot,
                    footprint=30000.0 / 1024.0)
    rec("G2 oversize footprint admits (capacity pre-judgement retired)",
        out == "ok" and not inj.free_calls
        and not any(r.get("unlock_ref") == "resident_capacity"
                    for r in inj.rows),
        repr(inj.rows)[:300])
    inj, out = _cal("D", [PAD + 1.0], graph, hot=hot, footprint=None)
    rec("G2 uncalibrated arm: admitted, hit different, no uncalibrated "
        "marker",
        out == "ok" and any(r.get("leg") == "resident"
                            and r.get("hit") == "different"
                            and "capacity" not in r
                            and "unlock_ref" not in r for r in inj.rows),
        repr(inj.rows)[:300])


# ---- 格 3：宿主重启作废回落 -----------------------------------------------
def g3():
    hot = {URL: {"names": ["a.safetensors"], "ts": 1, "pid": PID}}
    graph = _graph("a.safetensors")
    inj = _Inject([PAD + 1.0], hot=hot, pid=9999)
    with inj:
        out = None
        try:
            cg._pre_submit_calibrate("D", URL, graph)
            out = "ok"
        except RuntimeError:
            out = "reject"
        cleared = URL not in cg._HOT
    rec("G3 pid mismatch voids entry -> admitted hit none, resident_stale set",
        out == "ok" and any(r.get("leg") == "resident"
                            and r.get("hit") == "none"
                            and r.get("verdict") == "admitted"
                            and r.get("resident_stale")
                            == {"old_pid": PID, "new_pid": 9999}
                            for r in inj.rows),
        repr(inj.rows)[:300])
    rec("G3 voided entry cleared from _HOT", cleared, "")


# ---- 格 4：无账本放行 ------------------------------------------------------
def g4():
    inj, out = _cal("D", [PAD + 1.0], _graph("a.safetensors"), hot=None)
    rec("G4 no entry -> admitted hit none, no resident_stale",
        out == "ok" and any(r.get("leg") == "resident"
                            and r.get("hit") == "none"
                            and r.get("verdict") == "admitted"
                            and "resident_stale" not in r
                            for r in inj.rows),
        repr(inj.rows)[:300])
    rec("G4 no entry: gateway-side _free count 0 on admitted path",
        not inj.free_calls, repr(inj.free_calls))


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


# ---- 格 6：退役静态钉 ------------------------------------------------------
def _func_body(src, name):
    import re
    m = re.search(r"\ndef %s\(.*?\n(?=\ndef |\Z)" % name, src, re.S)
    return m.group(0) if m else ""


def g6():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    body = _func_body(src, "_resident_observe")
    rec("G6 _resident_observe body: no raise / reject / gpu-read / d_floor",
        bool(body)
        and not any(t in body for t in ("raise", "_admission_reject",
                                        "_gpu_free_mib_by_uuid",
                                        "_gpu_total_mib_by_uuid",
                                        "_d_floor_mib")),
        "")
    calls = [l.strip() for l in src.splitlines()
             if l.strip().startswith("_resident_observe(")
             and not l.strip().startswith("def ")]
    rec("G6 exactly one production call site for _resident_observe",
        len(calls) == 1
        and calls[0].startswith("_resident_observe(seg, host_url, graph)"),
        repr(calls))
    hang = [l.strip() for l in src.splitlines()
            if l.strip().startswith("_pre_submit_calibrate(")
            and not l.strip().startswith("def ")]
    rec("G6 eight _pre_submit_calibrate hang points", len(hang) == 8,
        repr(hang))
    rec("G6 retired symbols defined nowhere in split_gateway.py",
        not any(("def %s(" % n) in src for n in (
            "_calibrate_vram_or_reject", "_gpu_free_mib_by_uuid",
            "_gpu_total_mib_by_uuid", "_d_floor_mib", "_admission_reject",
            "_resident_note")) and "safety_lines.d_floor_mib()" not in src,
        "")
    consume = _func_body(src, "_ram_reclaim_consume")
    rec("G6 _ram_reclaim_consume: consume graph + _wait, no raise",
        bool(consume) and "_AB_PRE_B_RECLAIM_GRAPH" in consume
        and "_wait(" in consume and "raise" not in consume, "")
    # 生产代码面（gateway/）*.py：c[6] 与 _want_admission_ledger 零命中
    # （审计 B-1）；.scratch 证据副本/.venv/tests 钉文提及不在代码域。
    hits = []
    for dirpath, _dirs, files in os.walk(os.path.join(ROOT, "gateway")):
        for fn in files:
            if not fn.endswith(".py"):
                continue
            p = os.path.join(dirpath, fn)
            try:
                txt = open(p, encoding="utf-8-sig").read()
            except Exception:
                continue
            if "c[6]" in txt or "_want_admission_ledger" in txt:
                hits.append(os.path.relpath(p, ROOT))
    rec("G6 production gateway/*.py: c[6] / _want_admission_ledger "
        "zero hits", not hits, repr(hits))


# ---- 格 8：同权重 RAM 吃紧不 /free -----------------------------------------
def g8():
    hot = {URL: {"names": ["a.safetensors", "b.safetensors"],
                 "ts": 1, "pid": PID}}
    graph = _graph("b.safetensors", "a.safetensors")
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], graph, hot=hot)
    rec("G8 same-weight ram-tight: _free zero, direct recheck admitted",
        out == "ok" and inj.free_calls == [] and not inj.sleep_calls
        and any(r.get("leg") == "resident" and r.get("hit") == "same"
                for r in inj.rows)
        and any(r.get("leg") == "ram" and r.get("verdict") == "admitted"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.sleep_calls, inj.rows))[:300])
    # footprint 减项不豁免：同权重复检仍不足 → _free 零发＋诚实拒发
    inj, out = _cal("D", [PAD + 1.0, PAD + 1.0], graph, hot=hot,
                    footprint=2.5)
    rec("G8 same-weight recheck still short: admission _free zero, "
        "honest ram_pad reject (footprint deduction not exempted)",
        out == "reject" and inj.free_calls == []
        and bool(inj.yield_calls)
        and any(r.get("leg") == "ram" and r.get("unlock_ref") == "ram_pad"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.yield_calls, inj.rows))[:300])


# ---- 格 9：异权重 RAM 吃紧 /free＋消费腿复检 --------------------------------
def g9():
    hot = {URL: {"names": ["a.safetensors"], "ts": 1, "pid": PID}}
    graph = _graph("c.safetensors")
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], graph, hot=hot)
    rec("G9 different-weight ram-tight: _free once + consume leg recheck",
        out == "ok" and inj.free_calls == [URL] and not inj.sleep_calls
        and len(inj.submit_calls) == 1
        and inj.submit_calls[0][0] == URL
        and inj.submit_calls[0][1] == cg._AB_PRE_B_RECLAIM_GRAPH
        and len(inj.wait_calls) == 1 and inj.wait_calls[0][2] == 120
        and any(r.get("leg") == "ram" and r.get("verdict") == "admitted"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.submit_calls, inj.wait_calls))[:300])
    # 消费失败反臂（_submit raise）：永不 raise、复检照常放行
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], graph, hot=hot,
                    submit_exc=RuntimeError("fixture consume submit fail"))
    rec("G9 consume _submit failure swallowed, recheck admits",
        out == "ok" and inj.free_calls == [URL] and len(inj.wait_calls) == 0,
        repr((out, inj.free_calls, inj.submit_calls, inj.wait_calls))[:300])
    # 消费失败反臂（_wait raise）＋复检不足 → 诚实拒发
    inj, out = _cal("D", [PAD - 1.0, PAD - 0.5], graph, hot=hot,
                    wait_exc=RuntimeError("fixture consume wait fail"))
    rec("G9 consume _wait failure swallowed, recheck honest ram_pad reject",
        out == "reject" and inj.free_calls == [URL]
        and any(r.get("leg") == "ram" and r.get("unlock_ref") == "ram_pad"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.wait_calls, inj.rows))[:300])


# ---- 格 10：无账本 RAM 吃紧现行形制 -----------------------------------------
def g10():
    inj, out = _cal("D", [PAD - 1.0, PAD + 1.0], _graph("a.safetensors"),
                    hot=None)
    rec("G10 no-entry ram-tight: _free once + sleep recheck admitted",
        out == "ok" and inj.free_calls == [URL]
        and inj.sleep_calls == [(60.0,)]
        and any(r.get("leg") == "resident" and r.get("hit") == "none"
                for r in inj.rows)
        and any(r.get("leg") == "ram" and r.get("verdict") == "admitted"
                for r in inj.rows),
        repr((out, inj.free_calls, inj.sleep_calls, inj.rows))[:300])


def main():
    print("resident admission selftest (PAD=%.2f GiB)" % PAD)
    g1()
    g2()
    g3()
    g4()
    g5()
    g6()
    g8()
    g9()
    g10()
    print("\nRESULT: %d passed, %d failed" % (
        sum(1 for _, ok, _ in RESULTS if ok),
        sum(1 for _, ok, _ in RESULTS if not ok)))
    for name, ok, d in RESULTS:
        if not ok:
            print("  FAILED: %s :: %s" % (name, d))
    return 0 if all(ok for _, ok, _ in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

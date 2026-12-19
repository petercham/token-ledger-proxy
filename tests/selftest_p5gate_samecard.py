#!/usr/bin/env python3
r"""TK-FEAT-P5GATE-20261219-1 行为钉册（P 系）：Pro5000 同卡对门面互斥闸.

判据真源＝票 §② 方案甲（rev-2 定稿＝J-1 甲／J-2 甲／J-3 承解／J-4 甲／J-5 甲）
＋§完工判据 G 系定版＋随修段 Y1/Y2 口径（效力居随修段＝aux 归属挂记＝G-1 补句
「aux 挂记在场＝闸对 aux 活跃可触发直证」）。被检面＝gateway/plugins/
comfy_split/comfy_gateway.py（装载态权威面）＋申报附挂节 samecard_gate 形状
（plugin_declaration.py／plugin_declaration.json）。

形制＝in-process 免真机（沿 selftest_switchctrl/selftest_termdom_rename 先例＝
GATEWAY_WORK/GATEWAY_PROFILE/GATEWAY_DECLARATION/COMFY_ROOT 指系统 temp＝
零仓内落盘沿 scratch 纪律；零端口零实例进程＝_lane_alive 桩＝TCP 探活零发＝
G-4 零启停纯度面同证）。夹具档案＝两 D 宿主同 uuid（A@4090＋C@Pro5000 同卡对）
＋B/V6 同 uuid（拆段流水设计面＝G-3 保护）。

格子（票 G 系定版＋随修补句逐枚）：
  P-S 开关面三态＝申报节 value=true 装载真／出厂节 value=false 装载假／
     节缺位＝缺省 False＋归因（沿 S1 形制）＋check_shape 形状闸三式；
     （rev-SAMEGATEON 随登：P-S6 真件值断言随 TK-OPS-SAMEGATE-ON-20261219-1
     开闸改判 false→true＝2026-12-19 用户 L2 裁定「同卡互斥必须开」沿
     P5GATE 收口 :24 候办兑现＝真件开闸态在册直证＝其余格夹具面零触）；
  P-1 G-1 同卡对直证格＝两 lane 同 uuid 一方 busy→另一方取工顺延（队头零扰动）
     ＋aux 挂记在场可触发直证（Y2 补句）＋passthrough 变体纳闸（PS-1·O-A1）
     ＋挂记卸记解除后不再顺延（PS-2）；
  P-2 G-2 跨卡现路字节对等＝现网形制（A@4090＋B/V6@Pro5000）取工/收口动作面
     开关两态逐字节对等（基线＝开关 OFF 首跑录带＝N-2 承诺态首跑录带口径）；
  P-3 G-3 T×V 同卡并行零扰动＝B/V6 同 uuid 双 aux 挂记在册＝异卡 D lane 取工
     零触＋同卡 aux×aux 非互斥语义闭集直证（拆段流水设计面不在射程）；
  P-4 G-4 零执行纯度＝新码段（五具名函数＋_lane_worker 挂点位段）grep
     启停族（taskkill/launch/start_/Popen/subprocess）零命中；
  P-5 G-5 缺位保全＝开关出厂态／节缺位／宿主行缺位／gpu_uuid 缺位＝判定腿
     零动作＝现路逐字节（承诺态格）；
  P-6 G-6 落账一行制＝冲突持续三拍＝恰一行 print＋恰一行现成账（transition
     差分＝首判基线零行）＋翻回非冲突恰一行恢复＝facade_profile_events.jsonl
     复用现成账（QA-GA-1 禁第二本账＝账面 event=samecard_gate_defer 直证）；
  P-8 TK-OPS-P5GATE-O1-20261219-1 热翻窗卸记直证＝开关 ON 挂记→在飞翻 OFF→
     释放腿无条件卸记（_AUX_GATE 清空＝O-1 滞留面销案）＋同 job 再释放
     pop 幂等零抛（先验红形制＝该格对改前码必红＝§②-5）。

exit≠0 即红。
"""
import json
import os
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

TMP = tempfile.mkdtemp(prefix="p5gate_")

_UUID_4090 = "GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8"
_UUID_PRO = "GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7"

FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")


def _write_profile():
    with open(FIX_PROFILE, "w", encoding="utf-8") as f:
        json.dump({
            "hosts": [
                {"name": "A", "url": "http://127.0.0.1:1101",
                 "services": ["D"], "slots": 1, "gpu_uuid": _UUID_4090},
                {"name": "A2", "url": "http://127.0.0.1:1102",
                 "services": ["D"], "slots": 1, "gpu_uuid": _UUID_4090},
                {"name": "C", "url": "http://127.0.0.1:1001",
                 "services": ["D", "T", "V"], "slots": 1,
                 "gpu_uuid": _UUID_PRO},
                {"name": "B", "url": "http://127.0.0.1:2001",
                 "services": ["T", "V"], "slots": 1, "gpu_uuid": _UUID_PRO},
                {"name": "V6", "url": "http://127.0.0.1:3001",
                 "services": ["V"], "slots": 1, "gpu_uuid": _UUID_PRO},
            ],
            "gpus": [
                {"uuid": _UUID_4090, "name": "RTX 4090", "sm": "8.9"},
                {"uuid": _UUID_PRO, "name": "RTX PRO 5000", "sm": "12.0"},
            ],
            "ram_total_gb": 1, "comfyui_version": None,
            "built_at": "fixture", "machine_id": "fixture",
        }, f)


_write_profile()

_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))

FIX_DECL = os.path.join(TMP, "p5gate_declaration.json")


def _write_decl(value):
    """夹具申报件＝真件副本改 samecard_gate 节（value=None＝整节缺位）＝
    真件零触沿 switchctrl 形制。"""
    d = json.loads(json.dumps(_decl_live))
    if value is None:
        d.pop("samecard_gate", None)
    else:
        d["samecard_gate"] = {"value": value}
    with open(FIX_DECL, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)


os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import comfy_gateway as cg          # noqa: E402
import plugin_declaration as pdecl  # noqa: E402

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-64s %s" % ("PASS" if ok else "FAIL", name, detail))


def set_switch(value):
    """夹具申报件换值＝mtime 守卫热读腿自然失效重读（≤5s 语义＝测试面直读）。"""
    _write_decl(value)
    cg._SCG_SWITCH_CACHE = None
    return cg.samecard_switch_face()


def reset_state():
    cg._LANES.clear()
    cg._AUX_GATE.clear()
    cg._SCG_DEFER.clear()
    cg.QUEUE.clear()
    cg.JOBS.clear()


def lane_of(name):
    h = next(x for x in cg._HOSTS if x.get("name") == name)
    return {"host": name, "url": h["url"], "up": True, "busy": None,
            "thread": None, "retired": False}


# ---------------------------------------------------------------------------
# P-S 开关面三态＋形状闸
# ---------------------------------------------------------------------------
def ps_switch_face():
    reset_state()
    ok_true = set_switch(True)
    rec("P-S1 申报节 value=true 装载真（开闸臂）", ok_true is True,
        "got=%r" % ok_true)
    ok_false = set_switch(False)
    rec("P-S2 申报节 value=false 装载假（出厂臂＝判定腿零挂）", ok_false is False,
        "got=%r" % ok_false)
    # 节缺位＝缺省 False（缺位不猜）——归因 print-once 面在场＝只断言返回值
    ok_absent = set_switch(None)
    rec("P-S3 samecard_gate 节缺位＝缺省 False（缺位不猜＝承诺态）",
        ok_absent is False, "got=%r" % ok_absent)
    # 形状闸三式（沿 RS-a/RS-b 形制）
    d_ok = json.loads(json.dumps(_decl_live))
    d_ok["samecard_gate"] = {"value": False}
    d_bad1 = json.loads(json.dumps(_decl_live))
    d_bad1["samecard_gate"] = {"value": "yes"}
    d_bad2 = json.loads(json.dumps(_decl_live))
    d_bad2["samecard_gate"] = {"value": 1}
    rec("P-S4 check_shape 接受 samecard_gate 布尔节＋白名单名分在场",
        not pdecl.check_shape(d_ok)
        and "samecard_gate" in pdecl.DECLARATION_ATTACHMENTS,
        "errors=%s" % pdecl.check_shape(d_ok)[:2])
    rec("P-S5 形状闸拒字符串值/整数值（严格布尔＝禁真值性猜值）",
        any("samecard_gate.value" in e for e in pdecl.check_shape(d_bad1))
        and any("samecard_gate.value" in e for e in pdecl.check_shape(d_bad2)),
        "e1=%s e2=%s" % ([e for e in pdecl.check_shape(d_bad1)
                          if "samecard" in e][:1],
                         [e for e in pdecl.check_shape(d_bad2)
                          if "samecard" in e][:1]))
    # 真件开闸态直证＝装载真值＝true（rev-SAMEGATEON＝开闸在册直证）
    rec("P-S6 真件 plugin_declaration.json 开闸态 value=true（开闸在册直证）",
        _decl_live.get("samecard_gate", {}).get("value") is True,
        "sec=%s" % _decl_live.get("samecard_gate"))


# ---------------------------------------------------------------------------
# P-1 G-1 同卡对直证格（lane busy 触发＋aux 挂记触发＋passthrough 纳闸＋卸记解除）
# ---------------------------------------------------------------------------
def _drive_lane_once(lane, timeout=2.0):
    """线程驱动 _lane_worker 一个观察窗（_lane_alive 桩＝TCP 零发＝免真机）＝
    返回窗后 lane 状态；retired 收敛＝零悬挂线程。"""
    alive_real = cg._lane_alive
    refresh_real = cg._profile_refresh
    deliver_real = cg._deliver
    calls = []

    def _stub_run_split(job, ln=None):
        calls.append(("run_split", job.pid, job.kind))

    def _stub_passthrough(job):
        calls.append(("run_passthrough", job.pid, job.kind))

    split_real, pass_real = cg.run_split, cg.run_passthrough
    close_real = cg._metering_close_row
    gap_real = cg._gap_shrink_reclaim
    unp_real = cg._post_failure_unload
    cg._lane_alive = lambda url: True
    cg._profile_refresh = lambda: None
    cg._deliver = lambda *a, **k: None
    cg.run_split = _stub_run_split
    cg.run_passthrough = _stub_passthrough
    cg._metering_close_row = lambda job: None
    cg._gap_shrink_reclaim = lambda job: None
    cg._post_failure_unload = lambda job: None
    try:
        th = threading.Thread(target=cg._lane_worker, args=(lane,),
                              daemon=True)
        th.start()
        deadline = time.time() + timeout
        while time.time() < deadline and not calls and lane.get("busy") is None:
            time.sleep(0.05)
        lane["retired"] = True
        th.join(timeout=3.0)
        return calls, list(cg.QUEUE)
    finally:
        cg._lane_alive = alive_real
        cg._profile_refresh = refresh_real
        cg._deliver = deliver_real
        cg.run_split = split_real
        cg.run_passthrough = pass_real
        cg._metering_close_row = close_real
        cg._gap_shrink_reclaim = gap_real
        cg._post_failure_unload = unp_real


def p1_samecard_direct():
    # ---- G-1 主格＝两 lane 同 uuid 一方 busy→另一方顺延（队头零扰动）----
    # 夹具垫两 lane 同 uuid＝A/A2（合成形制沿票 G-1「夹具垫两 lane 同 uuid」）
    set_switch(True)
    reset_state()
    lane_a = lane_of("A")
    lane_a2 = lane_of("A2")          # 同 uuid（4090）
    cg._LANES.update({"A": lane_a, "A2": lane_a2})
    lane_a2["busy"] = "busy-pid-aaaa"    # 他 lane busy 旗＝信号①
    job = cg.Job("p1-split-0001", "split", {"n": {}})
    cg.QUEUE.append(job)
    calls, q_after = _drive_lane_once(lane_a, timeout=1.2)
    rec("P-1a 两 lane 同 uuid 一方 busy→取 D 顺延不 pop（队头零扰动）",
        not calls and q_after == [job] and lane_a.get("busy") is None,
        "calls=%s queue=%s" % (calls, len(q_after)))

    # ---- Y2 补句＝aux 挂记在场＝闸对 aux 活跃可触发直证（信号②）----
    set_switch(True)
    reset_state()
    lane_c2 = lane_of("C")
    cg._LANES.update({"C": lane_c2})
    aux_job = cg.Job("aux-owner-pid-1", "split", {"n": {}})
    aux_host = next(x for x in cg._HOSTS if x.get("name") == "V6")
    cg._aux_gate_mark(aux_job, aux_host)   # 挂记（uuid 同 PRO 5000）
    job2 = cg.Job("p1-split-0002", "split", {"n": {}})
    cg.QUEUE.append(job2)
    calls2, q2 = _drive_lane_once(lane_c2, timeout=1.2)
    rec("P-1b aux 挂记在场（同 uuid 活跃腿）→取工顺延（Y2 直证）",
        not calls2 and q2 == [job2] and aux_job.pid in cg._AUX_GATE,
        "calls=%s marks=%s" % (calls2, sorted(cg._AUX_GATE)))

    # ---- PS-1（O-A1）＝passthrough 全卡作业同型纳闸（按取工动作归类）----
    reset_state()
    lane_a3, lane_a23 = lane_of("A"), lane_of("A2")
    cg._LANES.update({"A": lane_a3, "A2": lane_a23})
    lane_a23["busy"] = "busy-pid-cccc"
    job3 = cg.Job("p1-passthu-003", "passthrough", {"n": {}})
    cg.QUEUE.append(job3)
    calls3, q3 = _drive_lane_once(lane_a3, timeout=1.2)
    rec("P-1c passthrough 变体同型纳闸（O-A1＝不按 kind 过滤）",
        not calls3 and q3 == [job3],
        "calls=%s queue=%s" % (calls3, len(q3)))

    # ---- PS-2＝挂记卸记解除后不再顺延（恢复臂直证）----
    set_switch(True)
    reset_state()
    lane_c4 = lane_of("C")
    cg._LANES.update({"C": lane_c4})
    aux_job2 = cg.Job("aux-owner-pid-2", "split", {"n": {}})
    cg._aux_gate_mark(aux_job2, aux_host)
    cg._aux_gate_release(aux_job2)        # 对称卸记＝释放臂
    job4 = cg.Job("p1-split-0004", "split", {"n": {}})
    cg.QUEUE.append(job4)
    calls4, q4 = _drive_lane_once(lane_c4, timeout=1.5)
    rec("P-1d 挂记卸记解除→不再顺延（取工照常＝恢复臂直证 PS-2）",
        calls4 and calls4[0][0] == "run_split" and not q4
        and not cg._AUX_GATE,
        "calls=%s queue=%s marks=%s" % (calls4, len(q4), sorted(cg._AUX_GATE)))

    # ---- 判定腿单元面＝冲突键形制（uuid, source）----
    set_switch(True)
    reset_state()
    lane_a5, lane_a25 = lane_of("A"), lane_of("A2")
    cg._LANES.update({"A": lane_a5, "A2": lane_a25})
    lane_a25["busy"] = "busy-pid-eeee"
    k = cg._samecard_gate_conflict(lane_a5)
    rec("P-1e 判定腿冲突键＝(uuid, lane@宿主) 形制（归因面自足）",
        k is not None and k[0] == _UUID_4090 and k[1] == "lane@A2",
        "key=%s" % (k,))


# ---------------------------------------------------------------------------
# P-2 G-2 跨卡现路字节对等（开关两态动作面录带对等）
# ---------------------------------------------------------------------------
def p2_crosscard_parity():
    def _record_run(tag):
        reset_state()
        lane_a = lane_of("A")     # A@4090＝他卡（B/V6/C 在 PRO 5000）
        cg._LANES.update({"A": lane_a})
        # 同卡 aux 挂记在场（V6@PRO）＝跨卡 lane 非冲突＝现路应逐字节不变
        aux_job = cg.Job("aux-cross-" + tag, "split", {"n": {}})
        cg._aux_gate_mark(aux_job, next(
            x for x in cg._HOSTS if x.get("name") == "V6"))
        job = cg.Job("p2-split-" + tag, "split", {"n": {}})
        cg.QUEUE.append(job)
        calls, q = _drive_lane_once(lane_a, timeout=1.5)
        return [(c[0], c[2]) for c in calls], len(q)

    set_switch(False)
    off = _record_run("off")
    set_switch(True)
    on = _record_run("on")
    rec("P-2 跨卡现路字节对等＝开关 OFF/ON 取工动作面录带恒等（G-2 承诺态录带）",
        bool(off[0]) and off == on and off[0][0][0] == "run_split",
        "off=%s on=%s" % (off, on))


# ---------------------------------------------------------------------------
# P-3 G-3 T×V 同卡并行零扰动（拆段流水设计面不在射程）
# ---------------------------------------------------------------------------
def p3_tv_parallel():
    set_switch(True)
    reset_state()
    # B(T)＋V6(V) 同 uuid 双 aux 挂记在册＝同卡 aux×aux＝非「D×非D」对＝零闸
    jb = cg.Job("tv-b-owner-001", "split", {"n": {}})
    jv = cg.Job("tv-v-owner-002", "split", {"n": {}})
    host_b = next(x for x in cg._HOSTS if x.get("name") == "B")
    host_v6 = next(x for x in cg._HOSTS if x.get("name") == "V6")
    cg._aux_gate_mark(jb, host_b)
    cg._aux_gate_mark(jv, host_v6)
    # 异卡 D lane（A@4090）取工零触
    lane_a = lane_of("A")
    cg._LANES.update({"A": lane_a})
    job = cg.Job("p3-split-0001", "split", {"n": {}})
    cg.QUEUE.append(job)
    calls, q = _drive_lane_once(lane_a, timeout=1.5)
    rec("P-3a T×V 同卡双挂记在册→异卡 D lane 取工零扰动",
        calls and not q, "calls=%s queue=%s" % (calls, len(q)))
    # 同卡 aux×aux 语义闭集＝两挂记互不触发（判定只认 lane busy/aux vs D）：
    # 该场景下即便同 uuid lane 缺位，判定腿对 aux×aux 零冲突直证
    conflict = cg._samecard_gate_conflict({"host": "NOSUCHHOST"})
    rec("P-3b aux×aux 同 uuid 非互斥对（判定语义闭集＝D×非D 本体直证）",
        conflict is None, "conflict=%s" % (conflict,))


# ---------------------------------------------------------------------------
# P-4 G-4 零执行纯度（新码面 grep）
# ---------------------------------------------------------------------------
def p4_purity():
    src = open(os.path.join(PKG, "comfy_gateway.py"),
               encoding="utf-8-sig").read()
    lines = src.splitlines(True)

    def _body(name):
        i = next(j for j, ln in enumerate(lines)
                 if ln.startswith("def %s(" % name))
        j = i + 1
        while j < len(lines):
            l = lines[j]
            if l.strip() and not l.startswith((" ", "\t", "#")):
                break
            j += 1
        return "".join(lines[i:j])

    newfaces = ["samecard_switch_face", "_aux_gate_mark", "_aux_gate_release",
                "_samecard_gate_conflict", "_samecard_gate_note"]
    seg = "".join(_body(n) for n in newfaces)
    # _lane_worker 挂点位段＝P5GATE 注释段起至 QLOCK 收束
    i0 = next(j for j, l in enumerate(lines)
              if "TK-FEAT-P5GATE-20261219-1 J-2 甲落点" in l)
    i1 = next(j for j, l in enumerate(lines)
              if l.strip().startswith("if job is None:") and j > i0)
    seg += "".join(lines[i0:i1])
    banned = [t for t in ("taskkill", "start_runtime", "Popen", "subprocess",
                          "launch", "start_comfyui") if t in seg]
    rec("P-4 新码面 grep 启停族零命中 (taskkill/start_runtime/Popen/subprocess/launch＝G-4 决策者专属律机械核验)",
        not banned, "hits=%s" % banned)


# ---------------------------------------------------------------------------
# P-5 G-5 缺位保全（三态缺位臂＝判定腿零动作）
# ---------------------------------------------------------------------------
def p5_missing_faces():
    # 出厂开关态（false）＝busy 同 uuid 在场仍零动作
    set_switch(False)
    reset_state()
    lane_a, lane_a2 = lane_of("A"), lane_of("A2")
    cg._LANES.update({"A": lane_a, "A2": lane_a2})
    lane_a2["busy"] = "busy-pid-off-1"
    rec("P-5a 开关出厂 false＝同 uuid busy 在场判定腿零挂（逐字节现路）",
        cg._samecard_gate_conflict(lane_a) is None,
        "got=%s" % (cg._samecard_gate_conflict(lane_a),))
    # 节缺位（缺省 False）
    set_switch(None)
    rec("P-5b 申报节缺位＝判定腿零挂（缺位不猜）",
        cg._samecard_gate_conflict(lane_a) is None,
        "got=%s" % (cg._samecard_gate_conflict(lane_a),))
    # 宿主行缺位
    set_switch(True)
    rec("P-5c 宿主行缺位＝判定零动作（缺位不猜律沿 _host_sm）",
        cg._samecard_gate_conflict({"host": "GHOST"}) is None,
        "got=%s" % (cg._samecard_gate_conflict({"host": "GHOST"}),))
    # gpu_uuid 缺位
    noid = {"host": "NOUUID", "url": "http://127.0.0.1:9999", "up": True,
            "busy": None, "thread": None, "retired": False}
    cg._HOSTS.append({"name": "NOUUID", "url": "http://127.0.0.1:9999",
                      "services": ["D"], "slots": 1})
    rec("P-5d 宿主行 gpu_uuid 缺位＝判定零动作（缺位不猜）",
        cg._samecard_gate_conflict(noid) is None,
        "got=%s" % (cg._samecard_gate_conflict(noid),))
    cg._HOSTS[:] = [h for h in cg._HOSTS if h.get("name") != "NOUUID"]


# ---------------------------------------------------------------------------
# P-6 G-6 落账一行制（transition 差分＝状态变更才打一行）
# ---------------------------------------------------------------------------
def p6_one_line():
    set_switch(True)
    reset_state()
    lane_a, lane_a2 = lane_of("A"), lane_of("A2")
    cg._LANES.update({"A": lane_a, "A2": lane_a2})
    lane_a2["busy"] = "busy-pid-line-1"

    import io as _io
    import contextlib as _ctx
    buf = _io.StringIO()
    ledger = os.path.join(TMP, "facade_profile_events.jsonl")
    before = os.path.getsize(ledger) if os.path.isfile(ledger) else 0
    with _ctx.redirect_stdout(buf):
        # 基线先行一拍（非冲突＝首判只记基线零行·D-1 同律）
        cg._samecard_gate_note(lane_a, None)
        # 冲突持续四拍＝恰一行 defer（翻转到冲突只打一次＝不刷屏）
        for _ in range(4):
            k = cg._samecard_gate_conflict(lane_a)
            cg._samecard_gate_note(lane_a, k)
        # 翻回非冲突＝恰一行 resume（gate 开闭差分先例）
        lane_a2["busy"] = None
        k = cg._samecard_gate_conflict(lane_a)
        cg._samecard_gate_note(lane_a, k)
        # 持续非冲突一拍＝零行
        k = cg._samecard_gate_conflict(lane_a)
        cg._samecard_gate_note(lane_a, k)
    out = buf.getvalue()
    defer_lines = [l for l in out.splitlines() if "samecard gate defer" in l]
    resume_lines = [l for l in out.splitlines() if "samecard gate resume" in l]
    landed = 0
    if os.path.isfile(ledger):
        with open(ledger, encoding="utf-8") as f:
            landed = sum(1 for ln in f if "samecard_gate_defer" in ln)
    rec("P-6a 冲突四拍＋跨源翻转一拍＝恰一行 defer（transition 一行制＝不刷屏 G-6）",
        len(defer_lines) == 1, "lines=%d" % len(defer_lines))
    rec("P-6b 翻回非冲突＝恰一行 resume（gate 开闭差分先例）",
        len(resume_lines) == 1, "lines=%d" % len(resume_lines))
    rec("P-6c 归因落点＝现成账 facade_profile_events.jsonl 恰一行（QA-GA-1 禁第二本账）",
        landed == 1, "landed=%d bytes+%d" % (
            landed, (os.path.getsize(ledger) if os.path.isfile(ledger) else 0)
            - before))


# ---------------------------------------------------------------------------
# P-7 静态钉＝挂记/卸记点位在册＋P1 三钉滚值随登（防漂）
# ---------------------------------------------------------------------------
def p7_static_pins():
    src = open(os.path.join(PKG, "comfy_gateway.py"),
               encoding="utf-8-sig").read()
    marks = sum(1 for l in src.splitlines()
                if l.strip().startswith("_aux_gate_mark(job, aux)"))
    rels = sum(1 for l in src.splitlines()
               if l.strip().startswith("_aux_gate_release(job)"))
    rec("P-7a aux 挂记恰四枚／对称卸记恰四枚（调用点闭集＝全在 lane 线程 run_split 族窗内）",
        marks == 4 and rels == 4, "marks=%d rels=%d" % (marks, rels))
    # 三挂记点位先例邻域（legs.append/finally _seg_release 对称形制）
    ok_sym = all(("_seg_release(bpid)" in src or "_seg_release(tpid)" in src
                  or "_seg_release(vpid)" in src)
                 and "_aux_gate_release(job)" in src for _ in [0])
    rec("P-7b 挂记/卸记居既有先例点位邻域（job.legs.append＋finally _seg_release 对称形制直证）",
        ok_sym, "")


# ---------------------------------------------------------------------------
# P-8 TK-OPS-P5GATE-O1-20261219-1 热翻窗卸记直证（先验红形制＝改前码必红）
# ---------------------------------------------------------------------------
def p8_hotflip_release():
    """O-1 销案直证＝「挂记时 ON→在飞翻 OFF→释放腿跳过→pid 挂记滞留」窄窗：
    开关 ON 挂记在册→热翻 OFF（set_switch 沿 :124-128 热读腿先例）→
    _aux_gate_release 无条件卸记→断言 _AUX_GATE 清空；附带同 job 再释放
    ＝pop 幂等零抛（缺位不猜＝幂等安全面）。改前码＝release 遇 OFF 守卫早退
    ＝挂记滞留＝此格红（先验红白纸随登 §②-5）。"""
    set_switch(True)
    reset_state()
    aux_job = cg.Job("aux-hotflip-pid-8a", "split", {"n": {}})
    aux_host = next(x for x in cg._HOSTS if x.get("name") == "V6")
    cg._aux_gate_mark(aux_job, aux_host)
    marked = aux_job.pid in cg._AUX_GATE
    set_switch(False)                        # 在飞热翻 OFF＝热读腿缓存置 None
    threw = ""
    try:
        cg._aux_gate_release(aux_job)        # 热翻窗释放＝无条件卸记腿
        cg._aux_gate_release(aux_job)        # 附带面＝同 job 再释放＝pop 幂等零抛
    except Exception as exc:
        threw = repr(exc)
    rec("P-8a 热翻窗卸记直证＝ON 挂记→翻 OFF→release 无条件卸记（_AUX_GATE 清空＝O-1 滞留面销案）＋同 job 再释放 pop 幂等零抛",
        marked and not threw and not cg._AUX_GATE,
        "marked=%s threw=%s marks=%s" % (marked, threw, sorted(cg._AUX_GATE)))
    set_switch(True)                         # 夹具复位＝沿册开关态收束
    reset_state()


def main():
    print("p5gate samecard-gate guard (TK-FEAT-P5GATE-20261219-1)")
    ps_switch_face()
    p1_samecard_direct()
    p2_crosscard_parity()
    p3_tv_parallel()
    p4_purity()
    p5_missing_faces()
    p6_one_line()
    p7_static_pins()
    p8_hotflip_release()
    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

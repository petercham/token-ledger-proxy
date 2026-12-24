#!/usr/bin/env python3
r"""TK-OPS-WSEQUIV-20261220-1 随码钉册：WS 透传等价律（投影面整机退场·
桥退化为「SEG_JOBS 查键→抑制闭集→prompt_id 单键换值→定向转发」转发器）.

判据真源＝票 §二 载荷五段＋§三 §F 测项（W-1..W-7 照
ADR-WSEQUIV-WS透传等价律裁定-20261220 §三-2 形制）。律源面值＝作者裁
2026-12-20 18:46：「上游消费分段插件的 WS 和消费不分段工作流投 ComfyUI
直接得到的 WS 有任何一点儿交互消息上的不同，就是不合格」＝J-18 甲投影面
（带投影/单调钳制/node 键剥离/超白名单丢弃/合成 progress）白纸退场。

形制＝进程内 import 直调 `_bridge_event`＋`_send_ws` 收桩＝零端口零实例
（沿 selftest_viewstat_passthru/selftest_extenum_passthru 夹具先例＝
GATEWAY_WORK/GATEWAY_PROFILE/GATEWAY_DECLARATION/COMFY_ROOT 指本票
.scratch 夹具面）；_lane_worker 活体驱动臂沿 selftest_taskerr 臂A 形制；
收桩腿在常驻 event loop 内跑（ensure_future 真码路＝转发帧必经真实
`_conn_targets(job)` 定向面）。

格子：
  W-1 帧型全集回放＝合成原生流（status/execution_start/executing(node)/
      executing(null)/progress×2/executed/execution_cached/
      execution_interrupted/execution_success/execution_error＋未知新
      帧型）喂 SEG_JOBS 在册段 pid→上游收包＝图事件面逐帧除 prompt_id
      单键外逐字节恒等＋未知帧型在场（默认前转臂直证）＋抑制集五枚
      {status, execution_start, execution_success, executing(node=null),
      段级 execution_error} 零命中；TASKERR 臂B 幸存直证＝execution_error
      顺带入败因册行在册（先入册后抑制＝臂形制零改）。
  W-2 progress 直透零钳＝回退序列 5/10→3/10→8/10 全通过＋node/value/
      max 逐字恒等＋`{"max": 1}` 合成形零出现（钳制/合成退场）。
  W-3 自然键路由＝SEG_JOBS 不在册 pid 帧零前转（任务路由＝职责本体）。
  W-4 passthrough 补登记直证＝run_passthrough（_submit/_wait 桩）→
      full 腿在册（(job, "full")）→在飞原生帧前转在场＋收口后对称释放
      ＋except 臂释放；job.outputs 整包腿零回归。
  W-5 合成 error 形制＝_lane_worker 活体 except 收口→帧键面恰
      {prompt_id, exception_message, exception_type}＋具名面值
      gateway_lane_execution_error 命中＋宿主内部键（node_id/node_type/
      exception_stack_trace/audit_type）零在场；start/success 合成两腿
      形制零改（D2 timestamp 键律沿册）。
  W-6 定向语义回归＝_conn_targets 三臂（clientId 对齐定向／缺位连接
      全广播回落／他 job 定向隔离）现形制在场。
  W-7 文本级机判（沿 extenum F2 同族）＝gateway/** 生产码面恰零命中＝
      `_job_bands` 名／`seg_bands`／`progress_last`／`"max": 1` 合成
      progress 字面；桥节区段零 `"weight"` 带计算残迹；邻面不误伤＝
      H3_SAVE_VIDEO_NODE 具名键仍在场。

先验红口径＝开工轮对未施工码（blob 397151ef）直跑本册，红读数全册入
.scratch/TK-OPS-WSEQUIV-20261220-1/prior-red-run.txt＝设计内先验红族＝
图事件面帧被丢弃（W-1 序列/在场格）＋回退钳制丢弃（W-2）＋passthrough
桥面失明（W-4a/b）＋error 键缺位（W-5）＋投影面字面在场（W-7 文本族）；
W-3/W-6/臂B 入册腿/两窗恒绿格＝既有净面直证＝如实登记非翻案对象。

exit≠0 即红。
"""
import asyncio
import json
import os
import shutil
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

# 夹具工作面＝本票 .scratch（scratch 纪律＝临时工作物只落仓根
# .scratch/<票号>/；沿 taskerr 夹具形制＝申报附挂节 samecard_gate false
# ＝lane 驱动面判定腿零挂＝纯净）
SCRATCH = os.path.join(ROOT, ".scratch", "TK-OPS-WSEQUIV-20261220-1", "guard")
shutil.rmtree(SCRATCH, ignore_errors=True)
WORK = os.path.join(SCRATCH, "work")
os.makedirs(WORK, exist_ok=True)

_UUID_A = "GPU-wsequiv-fixture-a"
_UUID_B = "GPU-wsequiv-fixture-b"
FIX_PROFILE = os.path.join(SCRATCH, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as _f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101",
             "services": ["D"], "slots": 1, "gpu_uuid": _UUID_A},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1, "gpu_uuid": _UUID_B},
        ],
        "gpus": [
            {"uuid": _UUID_A, "name": "fixture-A", "sm": "8.9"},
            {"uuid": _UUID_B, "name": "fixture-B", "sm": "12.0"},
        ],
        "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "wsequiv-guard-box",
    }, _f)

_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live["samecard_gate"] = {"value": False}
FIX_DECL = os.path.join(SCRATCH, "wsequiv_declaration.json")
with open(FIX_DECL, "w", encoding="utf-8") as _f:
    json.dump(_decl_live, _f, ensure_ascii=False)

os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = WORK
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_ROOT"] = SCRATCH

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

RESULTS = []

SRC = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8-sig").read()

# 常驻环＝_bridge_event 的 ensure_future 真码路落点（零端口＝收桩面）
LOOP = asyncio.new_event_loop()

A_URL = "http://127.0.0.1:1101"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _js(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


def _remap(frame, gw_pid):
    """期望帧＝原生帧 prompt_id 单键换值（其余键面值逐字节不变）。"""
    d = dict(frame["data"])
    d["prompt_id"] = gw_pid
    e = dict(frame)
    e["data"] = d
    return e


# ---------------------------------------------------------------------------
# 桥面收桩夹具＝loop 内直调 _bridge_event（_send_ws 收桩＝唯一前转面观测点；
# 定向面 _conn_targets 走真码路＝收 conns 随体登记）
# ---------------------------------------------------------------------------
def bridge_feed(frames, name="A", url=A_URL):
    sent = []

    async def cap(evt, conns):
        sent.append((evt, list(conns)))

    prev = cg._send_ws

    async def run():
        cg._send_ws = cap
        try:
            for f in frames:
                cg._bridge_event(f, name, url)
            await asyncio.sleep(0.05)
        finally:
            cg._send_ws = prev

    LOOP.run_until_complete(run())
    return [e for e, _c in sent]


# ---------------------------------------------------------------------------
# W-1 帧型全集回放＋抑制闭集＋未知帧型在场＋臂B 幸存
# ---------------------------------------------------------------------------
W1_FRAMES = [
    {"type": "status",
     "data": {"status": "ok", "exec_info": {"queue_remaining": 2}}},
    # 抑制闭集直证探针＝携在册 pid 的 status 帧（原生 status 无 pid＝注册
    # 过滤门即拦；此枚＝抑制闭集分支自身在场直证＝桥面对 status 族零前转）
    {"type": "status",
     "data": {"prompt_id": "w1-seg-pid-0001", "status": "ok"}},
    {"type": "execution_start",
     "data": {"prompt_id": "w1-seg-pid-0001", "timestamp": 1766000001}},
    {"type": "executing",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": "7",
              "display_node": "7"}},
    {"type": "executing",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": None}},
    {"type": "progress",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": "7", "value": 3,
              "max": 10}},
    {"type": "progress",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": "7", "value": 7,
              "max": 10}},
    {"type": "executed",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": "92",
              "display_node": "92",
              "output": {"images": [{"filename": "w1.png",
                                     "subfolder": "", "type": "output"}]}}},
    {"type": "execution_cached",
     "data": {"prompt_id": "w1-seg-pid-0001", "nodes": ["1", "2"]}},
    {"type": "execution_interrupted",
     "data": {"prompt_id": "w1-seg-pid-0001", "node": "7",
              "node_type": "KSampler"}},
    {"type": "execution_success",
     "data": {"prompt_id": "w1-seg-pid-0001"}},
    {"type": "execution_error",
     "data": {"prompt_id": "w1-seg-pid-0001", "node_id": 7,
              "node_type": "KSampler",
              "exception_message": "w1 seg host failure",
              "exception_type": "ExecutionError",
              "traceback": ["<block line>"], "current_inputs": {},
              "current_outputs": []}},
    {"type": "executor_became_idle",
     "data": {"prompt_id": "w1-seg-pid-0001", "future_field": "x"}},
]
# 期望前转＝图事件面六枚＋未知一枚（抑制集五枚＝status×2／execution_start／
# execution_success／executing(node=null)／段级 execution_error 零命中）
W1_FORWARD_IDX = [3, 5, 6, 7, 8, 9, 12]


def w1_full_frame_replay():
    job = cg.Job("w1-upt-pid-0001", "split", {})
    seg_pid = "w1-seg-pid-0001"
    cg.SEG_JOBS[seg_pid] = (job, "D")
    try:
        got = bridge_feed(W1_FRAMES)
    finally:
        cg.SEG_JOBS.pop(seg_pid, None)
    expect = [_remap(W1_FRAMES[i], job.pid) for i in W1_FORWARD_IDX]
    ok_seq = len(got) == len(expect) and all(
        _js(g) == _js(e) for g, e in zip(got, expect))
    rec("W-1a 帧型全集回放＝图事件面逐帧除 prompt_id 单键外逐字节恒等 (先验红①·现码非 progress 帧全丢)",
        ok_seq, "got=%d %s" % (len(got),
                               [_js(g)[:90] for g in got][:4]))
    rec("W-1b 未知新帧型默认前转在场（未来兼容臂）",
        any(g.get("type") == "executor_became_idle" for g in got)
        and all(g.get("data", {}).get("future_field") == "x"
                for g in got
                if g.get("type") == "executor_became_idle"),
        "types=%s" % [g.get("type") for g in got])
    sup = ("status", "execution_start", "execution_success")
    hit_sup = [g.get("type") for g in got if g.get("type") in sup]
    hit_null = [g for g in got
                if g.get("type") == "executing"
                and (g.get("data") or {}).get("node") is None]
    hit_err = [g for g in got if g.get("type") == "execution_error"]
    rec("W-1c 抑制闭集五枚零命中 {status/execution_start/execution_success/executing(node=null)/段级 execution_error}（先验红②·现码 execution_error 抑制＝两窗绿＝抑制面沿册非翻案对象）",
        not hit_sup and not hit_null and not hit_err,
        "sup=%s null=%s err=%d" % (hit_sup, bool(hit_null), len(hit_err)))
    # TASKERR 臂B 幸存直证＝桥面喂段级 error 帧→败因册入行（先入册后抑制）
    day = time.strftime("%Y-%m-%d")
    path = os.path.join(WORK, "task-errors-%s.jsonl" % day)
    rows = []
    if os.path.isfile(path):
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("prompt_id") == job.pid:
                rows.append(r)
    ok_b = (rows and all(r.get("arm") == "execution_error" for r in rows)
            and any(r.get("leg") == ["D", 1101] for r in rows)
            and "w1 seg host failure"
            in "".join(r.get("error_head", "") for r in rows))
    rec("W-1d TASKERR 臂B 幸存＝段级 error 帧先入败因册（arm/leg=[D,1101]/文案入行＝臂形制零改）",
        bool(ok_b), "rows=%d" % len(rows))


# ---------------------------------------------------------------------------
# W-2 progress 直透零钳
# ---------------------------------------------------------------------------
def w2_progress_zero_clamp():
    job = cg.Job("w2-upt-pid-0001", "split", {})
    seg_pid = "w2-seg-pid-0001"
    cg.SEG_JOBS[seg_pid] = (job, "D")
    frames = [{"type": "progress",
               "data": {"prompt_id": seg_pid, "node": "7", "value": v,
                        "max": m}}
              for (v, m) in ((5, 10), (3, 10), (8, 10))]
    try:
        got = bridge_feed(frames)
    finally:
        cg.SEG_JOBS.pop(seg_pid, None)
    expect = [_remap(f, job.pid) for f in frames]
    ok_all = len(got) == 3 and all(
        _js(g) == _js(e) for g, e in zip(got, expect))
    rec("W-2a 回退序列 5/10→3/10→8/10 全通过（单调钳制退场＝先验红③·现码回退帧丢弃）",
        ok_all, "got=%d %s" % (len(got), [_js(g)[:80] for g in got][:3]))
    node_ok = all(g["data"].get("node") == "7"
                  and g["data"].get("value") == e["data"]["value"]
                  and g["data"].get("max") == e["data"]["max"]
                  for g, e in zip(got, expect)) if len(got) == 3 else False
    rec("W-2b node/value/max 逐字恒等（node 键剥离退场＝先验红④）",
        node_ok, "got=%s" % [_js(g)[:80] for g in got][:3])
    # 合成形制指纹＝网关造帧 max 恒 1（旧形 {"value": g, "max": 1}）；
    # 本夹具原生 max 全 10＝任何 max==1 收包＝合成形回面＝红
    synth = [g for g in got if g["data"].get("max") == 1]
    rec("W-2c {\"max\": 1} 合成形零出现（合成 progress 退场＝先验红⑤）",
        not synth and bool(got), "synth=%d got=%d" % (len(synth), len(got)))


# ---------------------------------------------------------------------------
# W-3 自然键路由＝不在册 pid 零前转
# ---------------------------------------------------------------------------
def w3_unregistered_zero_forward():
    frames = [{"type": "progress",
               "data": {"prompt_id": "w3-ghost-pid-9", "node": "7",
                        "value": 1, "max": 3}},
              {"type": "executing",
               "data": {"prompt_id": "w3-ghost-pid-9", "node": "7"}},
              {"type": "executor_became_idle",
               "data": {"prompt_id": "w3-ghost-pid-9"}}]
    got = bridge_feed(frames)
    rec("W-3 SEG_JOBS 不在册 pid 帧零前转（任务路由＝职责本体＝非泄漏）",
        not got, "got=%s" % [_js(g)[:60] for g in got])


# ---------------------------------------------------------------------------
# W-4 passthrough 补登记直证（full 腿在册→在飞帧前转→对称释放）
# ---------------------------------------------------------------------------
def w4_passthrough_full_leg():
    seen = {}
    job = cg.Job("w4-up-job-pid-0001", "passthrough",
                 {"1": {"class_type": "X", "inputs": {}}})

    def _submit(base, graph, cid, front=False):
        return "w4-host-fpid-0001"

    def _wait_ok(base, pid, timeout=3600):
        seen["reg"] = cg.SEG_JOBS.get(pid)
        seen["legs"] = list(job.legs)
        cg._bridge_event({"type": "progress",
                          "data": {"prompt_id": pid, "node": "9",
                                   "value": 2, "max": 4}}, "A", A_URL)
        cg._bridge_event({"type": "executing",
                          "data": {"prompt_id": pid, "node": "9"}},
                         "A", A_URL)
        return {"prompt_id": pid, "status": {"status_str": "success"},
                "outputs": {"92": {"videos": [{"filename": "w4.mp4",
                                               "subfolder": "",
                                               "type": "output"}]}}}

    prev = {n: getattr(cg, n) for n in ("_submit", "_wait", "_gauge_pre",
                                        "_weight_gauge_register")}
    prev_sw = cg._send_ws
    sent = []

    async def cap(evt, conns):
        sent.append(evt)

    async def run_ok():
        cg._submit, cg._wait = _submit, _wait_ok
        cg._gauge_pre = lambda *a, **k: None
        cg._weight_gauge_register = lambda *a, **k: None
        try:
            cg.run_passthrough(job)
        finally:
            for n, v in prev.items():
                setattr(cg, n, v)
        await asyncio.sleep(0.05)

    try:
        cg._send_ws = cap
        LOOP.run_until_complete(run_ok())
    finally:
        for n, v in prev.items():
            setattr(cg, n, v)
        cg._send_ws = prev_sw

    face = {"92": {"videos": [{"filename": "w4.mp4", "subfolder": "",
                               "type": "output"}]}}
    rec("W-4a run_passthrough 执行中 SEG_JOBS full 腿在册＝(job, \"full\") (先验红⑥·现制零登记＝passthrough 桥面失明)",
        seen.get("reg") is not None and seen["reg"][0] is job
        and seen["reg"][1] == "full",
        "reg=%s" % str(None if seen.get("reg") is None
                       else (seen["reg"][0].pid, seen["reg"][1])))
    expect = [_remap({"type": "progress",
                      "data": {"prompt_id": "w4-host-fpid-0001",
                               "node": "9", "value": 2, "max": 4}}, job.pid),
              _remap({"type": "executing",
                      "data": {"prompt_id": "w4-host-fpid-0001",
                               "node": "9"}}, job.pid)]
    ok_fwd = len(sent) == 2 and all(
        _js(g) == _js(e) for g, e in zip(sent, expect))
    rec("W-4b full 腿在册期在飞原生帧前转在场（pid 重映射逐字节恒等＝先验红⑦）",
        ok_fwd, "got=%d %s" % (len(sent), [_js(g)[:80] for g in sent]))
    rec("W-4c 收口后对称释放（SEG_JOBS full 腿出册干净）",
        cg.SEG_JOBS.get("w4-host-fpid-0001") is None
        and seen.get("legs") == [("full", A_URL)]
        and _js(job.outputs) == _js(face),
        "reg_after=%s legs=%s outputs=%s"
        % (cg.SEG_JOBS.get("w4-host-fpid-0001"), seen.get("legs"),
           _js(job.outputs)[:80]))

    # except 对称臂＝_wait 抛错后仍释放
    def _wait_boom(base, pid, timeout=3600):
        raise RuntimeError("w4 wait window blew up")

    job2 = cg.Job("w4-up-job-pid-0002", "passthrough",
                  {"1": {"class_type": "X", "inputs": {}}})
    prev2 = {n: getattr(cg, n) for n in ("_submit", "_wait", "_gauge_pre",
                                         "_weight_gauge_register")}
    try:
        cg._submit = lambda *a, **k: "w4-host-fpid-0002"
        cg._wait = _wait_boom
        cg._gauge_pre = lambda *a, **k: None
        cg._weight_gauge_register = lambda *a, **k: None
        raised = None
        try:
            cg.run_passthrough(job2)
        except RuntimeError as exc:
            raised = exc
    finally:
        for n, v in prev2.items():
            setattr(cg, n, v)
    rec("W-4d except 臂对称释放＝_wait 抛错后 full 腿仍出册（finally 臂）＋错上抛收口语义零扰动",
        raised is not None
        and cg.SEG_JOBS.get("w4-host-fpid-0002") is None,
        "raised=%r reg_after=%s" % (raised is not None,
                                    cg.SEG_JOBS.get("w4-host-fpid-0002")))


# ---------------------------------------------------------------------------
# W-5 合成 error 形制（_lane_worker 活体 except 收口臂＝沿 taskerr 臂A 形制）
# ---------------------------------------------------------------------------
def lane_of(name):
    h = next(x for x in cg._HOSTS if x.get("name") == name)
    return {"host": name, "url": h["url"], "up": True, "busy": None,
            "thread": None, "retired": False}


def drive_lane(pid, exc, legs=None, timeout=3.0):
    job = cg.Job(pid, "split", {"n": {}})
    if legs:
        job.legs = list(legs)
    delivered = []

    def _boom(j, ln=None):
        raise exc

    saves = {}
    stubs = {"_lane_alive": lambda url: True,
             "_profile_refresh": lambda: None,
             "_deliver": lambda evt, j: delivered.append(evt),
             "run_split": _boom,
             "run_passthrough": _boom,
             "_gap_shrink_reclaim": lambda j: None,
             "_post_failure_unload": lambda j: None}
    for k, v in stubs.items():
        saves[k] = getattr(cg, k)
        setattr(cg, k, v)
    try:
        with cg.QLOCK:
            cg.QUEUE.append(job)
        lane = lane_of("A")
        th = threading.Thread(target=cg._lane_worker, args=(lane,),
                              daemon=True)
        th.start()
        deadline = time.time() + timeout
        while time.time() < deadline and job.state not in ("done", "error"):
            time.sleep(0.05)
        lane["retired"] = True
        th.join(timeout=3.0)
    finally:
        for k, v in saves.items():
            setattr(cg, k, v)
    return job, delivered


def w5_synthesized_error_face():
    job, delivered = drive_lane(
        "w5-lane-err-pid-1",
        RuntimeError("w5 lane execution window blew up"),
        legs=[("D", A_URL)])
    err = next((d for d in delivered
                if d.get("type") == "execution_error"), None)
    start = next((d for d in delivered
                  if d.get("type") == "execution_start"), None)
    data = (err or {}).get("data") or {}
    rec("W-5a 合成 error 帧键面恰 {prompt_id, exception_message, exception_type} (先验红⑧·现码缺 exception_type)",
        err is not None and set(data) == {"prompt_id", "exception_message",
                                          "exception_type"},
        "keys=%s" % sorted(data.keys()))
    rec("W-5b exception_type 具名面值命中 gateway_lane_execution_error",
        data.get("exception_type") == "gateway_lane_execution_error",
        "got=%r" % data.get("exception_type"))
    banned = [k for k in ("node_id", "node_type", "exception_stack_trace",
                          "audit_type", "traceback") if k in data]
    rec("W-5c 宿主内部键零在场（缺位恰是「无宿主节点败」事实面＝缺位不猜）",
        err is not None and not banned, "hits=%s" % banned)
    rec("W-5d 合成 start/success 两腿零改＝start 键面 {prompt_id, timestamp}（D2 timestamp 键律沿册）",
        start is not None and set(start.get("data") or {}) == {
            "prompt_id", "timestamp"}
        and start["data"].get("prompt_id") == job.pid,
        "start=%s" % _js(start)[:100] if start else "start=<absent>")
    rec("W-5e exception_message＝job.error 收口面值 verbatim（败因文案零改写）",
        "w5 lane execution window blew up" in data.get("exception_message", ""),
        "msg=%r" % data.get("exception_message", "")[:80])


# ---------------------------------------------------------------------------
# W-6 定向语义三臂在场（_conn_targets 现形制直调＝零触本体）
# ---------------------------------------------------------------------------
def w6_conn_targets_three_arms():
    ws_t, ws_b, ws_o = object(), object(), object()
    prev = dict(cg.WS_CLIENTS)
    try:
        cg.WS_CLIENTS.clear()
        cg.WS_CLIENTS.update({ws_t: "cid-alpha", ws_b: None,
                              ws_o: "cid-zulu"})
        job = cg.Job("w6-pid-0001", "split", {}, client_id="cid-alpha")
        out = cg._conn_targets(job)
        ok_a = ws_t in out and ws_b in out and ws_o not in out
        rec("W-6a clientId 对齐定向＋缺位连接全广播回落（两具名锚沿册）",
            ok_a, "out=%s" % [id(w) for w in out])
        job_none = cg.Job("w6-pid-0002", "split", {})
        out2 = cg._conn_targets(job_none)
        ok_b = ws_t in out2 and ws_b in out2 and ws_o in out2
        rec("W-6b 任务缺 client_id＝全连接回落在场（现制保全）",
            ok_b, "out=%d" % len(out2))
        job_other = cg.Job("w6-pid-0003", "split", {},
                           client_id="cid-zulu")
        out3 = cg._conn_targets(job_other)
        ok_c = ws_o in out3 and ws_t not in out3
        rec("W-6c 他 job 定向隔离（他 client 连接不入本 job 定向集）",
            ok_c, "out=%s" % [id(w) for w in out3])
    finally:
        cg.WS_CLIENTS.clear()
        cg.WS_CLIENTS.update(prev)


# ---------------------------------------------------------------------------
# W-7 文本级机判（投影族字面退场＋邻面不误伤）
# ---------------------------------------------------------------------------
def w7_exit_text_literals():
    texts = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT,
                                                              "gateway")):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        for fn in filenames:
            if fn.endswith(".py"):
                p = os.path.join(dirpath, fn)
                texts.append((p, open(p, encoding="utf-8-sig").read()))
    hits = {}
    for tok in ("_job_bands", "seg_bands", "progress_last", '"max": 1'):
        hits[tok] = [os.path.relpath(p, ROOT) for p, t in texts
                     if tok in t]
    for tok in ("_job_bands", "seg_bands", "progress_last", '"max": 1'):
        rec("W-7 %s 字面生产码面（gateway/**）恰零命中（先验红⑨·投影/钳制/合成族在场）" % tok,
            not hits[tok], "hits=%s" % hits[tok][:3])
    i0 = SRC.index("# F1-D per-host WS bridge")
    i1 = SRC.index("async def h_prompt(", i0)
    seg = SRC[i0:i1]
    residue = [t for t in ('"weight"', "wT", "bands") if t in seg]
    rec("W-7-e 桥节区段零带计算残迹（\"weight\"/wT/bands 族退场＝k_table 权重带发明值不再入 WS 路）",
        not residue, "hits=%s" % residue)
    rec("W-7-f 邻面不误伤＝H3_SAVE_VIDEO_NODE 具名构造锚键仍在场（EXTENUM 邻面零触）",
        'H3_SAVE_VIDEO_NODE = "92"' in SRC, "")


def main():
    print("wsequiv passthru guard (TK-OPS-WSEQUIV-20261220-1 W-1..W-7, "
          "py=%s)" % sys.version.split()[0])
    w1_full_frame_replay()
    w2_progress_zero_clamp()
    w3_unregistered_zero_forward()
    w4_passthrough_full_leg()
    w5_synthesized_error_face()
    w6_conn_targets_three_arms()
    w7_exit_text_literals()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    if fails:
        for name, _, _ in fails:
            print("  FAILED: %s" % name)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

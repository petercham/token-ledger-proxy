#!/usr/bin/env python3
r"""TK-DEF-PREVIEW-20261221-1 随码钉册：WS 桥订阅腿二进制 preview 帧
同腿执行窗相关透传（TEXT/BINARY 双分支＋连接级局部窗变量 cur_pid＋字节
发面孪生 _send_ws_bytes＝旧 `!= TEXT → continue` 丢弃臂整机退场不留双形）.

判据真源＝票 §② 载荷⑦（G-P1..G-P4＝补订阅腿二进制盲区＝wsequiv W 族
喂帧面跳过 msg.type 面＝26/0 与 preview 残面不矛盾＝本册＝必判格）。律源
＝作者裁 2026-12-20 18:46 等价律（「上游消费分段插件的 WS 和消费不分段
工作流投 ComfyUI 直接得到的 WS 有任何一点儿交互消息上的不同，就是不合
格」）＋G5-TWOSAMPLE 逐行对拍账（直投 14 枚 opcode 2 vs 分段 0 枚）。

格子：
  G-P1 窗相关透传机判＝进程内 `_bridge_conn` 夹具（`app["sess"].ws_connect`
      桩喂合成消息序列：execution_start(在册段 pid)→executing(node)→
      BINARY×3→progress→executing(node=null)→BINARY×2）＝收桩捕获＝窗内
      BINARY 逐枚逐字节恒等前转＋窗外（收哨后）两枚零前转＋定向面＝
      `_conn_targets(job)` 对位（先验红①·现码丢弃臂＝窗内 BINARY 零到达）；
  G-P2 不在册零前转三臂＝a) 窗已置位后 SEG_JOBS 出册（job 收口对称释放
      竞态镜像＝同连接中途出册再喂 BINARY）→查键失败零前转；b) 开跑前
      BINARY（cur_pid 未置位）零前转；c) execution_start 不在册 pid＝窗
      不置位→BINARY 零前转（如实登记＝对未施工码亦绿＝非先验红族＝防回归
      格）；
  G-P3 丢弃臂退场文本级机判（沿 extenum F2/wsequiv W-7/BRIDGECID G-B2 同族）
      ＝`_bridge_conn` 函数体恰零命中 `!= aiohttp.WSMsgType.TEXT` 字面
      ＋`WSMsgType.BINARY` 分支在场恰一处（先验红②·现码丢弃臂在场）；
  G-P4 零触恒等＝`_bridge_event`/`_send_ws`/`_conn_targets`/`_deliver`/
      `h_ws`/`_door_ws_bridge` 整函数 sha256＝开工轮现算自钉（诚实申报沿
      O-4 句式＝零触面未动恒绿＝非先验红族）＝起点码面 blob a0869f73 现面。

先验红口径＝开工轮对未施工码（comfy_gateway blob a0869f73）直跑本册＝红
读数入 .collab/evidence/PREVIEW-prior-red-20261221.txt（本票租约不含
.scratch 径＝先验红读数改落 evidence 具名文件＝主理派发令在册）＝设计内
先验红族＝G-P1（现码 :4322 `!= TEXT → continue` 单命中＝窗内 BINARY 零
到达）＋G-P3（丢弃臂字面在场＝BINARY 分支缺位）；G-P1b/G-P2/G-P4 恒绿＝
如实登记非翻案对象。

形制＝in-process 免真机免网络（沿 selftest_bridgecid_gateface 先例＝
GATEWAY_WORK/GATEWAY_PROFILE/GATEWAY_DECLARATION/COMFY_ROOT 全指系统 temp）；
订阅臂＝假 sess 喂合成 aiohttp.WSMessage 序列（callable 项＝帧序中途状态
变更＝收口竞态镜像）；前转面＝_send_ws_bytes/_send_ws 收桩（BINARY 前转
await 直连真码路＝同连接帧序构造性有序；JSON 前转 ensure_future 真码路
＝查键与定向 _conn_targets 走真码）。

exit≠0 即红。
"""
import asyncio
import hashlib
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

TMP = tempfile.mkdtemp(prefix="preview_bridge_")
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as _f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "preview-guard-box",
    }, _f)

os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["GATEWAY_DECLARATION"] = os.path.join(PKG,
                                                 "plugin_declaration.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import aiohttp  # noqa: E402  （网关同解释器依赖＝3.8.5 在册）
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

RESULTS = []
SRC = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8-sig").read()

DIT_URL = "http://127.0.0.1:1101"
LOOP = asyncio.new_event_loop()


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name
          + ("" if ok else "  :: " + detail))


def _src_body(name):
    import ast
    tree = ast.parse(SRC)
    for n in tree.body:
        if (isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                and n.name == name):
            return ast.get_source_segment(SRC, n)
    return None


# G-P4 开工轮现算自钉（起点码面 blob a0869f73 现面＝诚实申报沿 O-4 句式
# ＝零触面哈希恒等反验＝防后续票漂＝两窗恒绿＝非先验红族）
ZERO_TOUCH_PINS = {
    "_bridge_event":
        "20669d9d3e3eeff8856ca95c7b980c817de44052a51bdb36473a529fc79f60ef",
    "_send_ws":
        "29eaa120fbfcbb70df39006ca6ebb8e3d03e461c3481ba901a9d74c785b80334",
    "_conn_targets":
        "ec8a1df587e1406d6a17f8fb3093b4b766c07925fcd4f32e5b79fd3ab82d5912",
    "_deliver":
        "7a5614c52c38fedf93a3559e5c180583273c03553a0daf887297b78410b87846",
    "h_ws":
        "4e595dcbc7e3876dea61744afee75dee23894d4c3bbe1954ede6458764084256",
    "_door_ws_bridge":
        "990867f6318f0cb92a494d32c59c90bcb745c9355264966d2acf729a95041966",
}


# ---------------------------------------------------------------------------
# 订阅腿夹具＝假 sess 喂合成 aiohttp.WSMessage 序列（帧序＝宿主同连接有序
# 语义镜像；callable 项＝帧序中途状态变更）；前转面＝_send_ws_bytes/
# _send_ws 收桩（未施工码 _send_ws_bytes 缺位＝getattr 兜底 None＝先验红
# 跑不炸＝finally 具名回滚不留桩面）
# ---------------------------------------------------------------------------
def _T(obj):
    return aiohttp.WSMessage(aiohttp.WSMsgType.TEXT, json.dumps(obj), None)


def _B(payload):
    return aiohttp.WSMessage(aiohttp.WSMsgType.BINARY, payload, None)


def bridge_run(msgs, name="A", url=DIT_URL):
    sent_bytes = []
    sent_events = []

    class _FakeUpstream:
        def __aiter__(self):
            async def gen():
                for m in msgs:
                    if callable(m):
                        m()
                        continue
                    yield m
            return gen()

        async def __aenter__(self):
            return self

        async def __aexit__(self, *a):
            return False

    class _FakeConnCtx:
        async def __aenter__(self):
            return _FakeUpstream()

        async def __aexit__(self, *a):
            return False

    class _FakeSess:
        def ws_connect(self, url, **kw):
            return _FakeConnCtx()

    async def capb(payload, conns):
        sent_bytes.append((payload, list(conns)))

    async def cape(evt, conns):
        sent_events.append(evt)

    prev_b = getattr(cg, "_send_ws_bytes", None)
    prev_e = cg._send_ws

    async def run():
        cg._send_ws_bytes = capb
        cg._send_ws = cape
        try:
            await cg._bridge_conn({"sess": _FakeSess()}, name, url)
            await asyncio.sleep(0.05)   # ensure_future 真码路落账窗
        finally:
            if prev_b is None:
                try:
                    del cg._send_ws_bytes
                except AttributeError:
                    pass
            else:
                cg._send_ws_bytes = prev_b
            cg._send_ws = prev_e

    LOOP.run_until_complete(run())
    return sent_bytes, sent_events


# 具名 JPEG 形制字节（SOI/EOI 头尾＝现网 preview 帧族面值形制镜像＝逐枚互异
# ＝逐字节恒等判可钉＝零封装零转码＝任何改写＝红）
PREV1 = b"\xff\xd8\xff\xe0gp1-preview-bytes-0001\x00\xff\xd9"
PREV2 = b"\xff\xd8\xff\xe0gp1-preview-bytes-0002\x00\xff\xd9"
PREV3 = b"\xff\xd8\xff\xe0gp1-preview-bytes-0003\x00\xff\xd9"
POST1 = b"\xff\xd8\xff\xe0gp1-afterfence-0004\x00\xff\xd9"
POST2 = b"\xff\xd8\xff\xe0gp1-afterfence-0005\x00\xff\xd9"


# ---------------------------------------------------------------------------
# G-P1 窗相关透传机判（先验红①）
# ---------------------------------------------------------------------------
def gp1_windowed_binary_passthru():
    job = cg.Job("gp1-upt-pid-0001", "split", {}, client_id="cid-gp1")
    seg_pid = "gp1-seg-pid-0001"
    cg.SEG_JOBS[seg_pid] = (job, "D")
    ws_align, ws_fall, ws_other = object(), object(), object()
    prev_ws = dict(cg.WS_CLIENTS)
    try:
        cg.WS_CLIENTS.clear()
        cg.WS_CLIENTS.update({ws_fall: None, ws_align: "cid-gp1",
                              ws_other: "cid-zulu"})
        msgs = [
            _T({"type": "execution_start",
                "data": {"prompt_id": seg_pid, "timestamp": 1766000001}}),
            _T({"type": "executing",
                "data": {"prompt_id": seg_pid, "node": "10119",
                         "display_node": "10119"}}),
            _B(PREV1), _B(PREV2), _B(PREV3),
            _T({"type": "progress",
                "data": {"prompt_id": seg_pid, "node": "10119",
                         "value": 5, "max": 10}}),
            _T({"type": "executing",
                "data": {"prompt_id": seg_pid, "node": None}}),
            _B(POST1), _B(POST2),
        ]
        got_bytes, _ev = bridge_run(msgs)
        want = cg._conn_targets(job)     # 定向面真码路对位（fresh 现算）
        ok_win = (len(got_bytes) == 3
                  and all(g[0] == e for g, e in
                          zip(got_bytes, (PREV1, PREV2, PREV3)))
                  and all(g[1] == want for g in got_bytes))
        rec("G-P1a 执行窗内 BINARY×3 逐枚逐字节 verbatim 前转（零封装零转码＝恒等变换）（先验红①·现码丢弃臂＝窗内零到达）",
            ok_win, "got=%d payload_ok=%s conns_ok=%s"
            % (len(got_bytes),
               [g[0] == e for g, e in zip(got_bytes,
                                          (PREV1, PREV2, PREV3))],
               [g[1] == want for g in got_bytes]))
        out_band = [g[0] for g in got_bytes if g[0] in (POST1, POST2)]
        rec("G-P1b 收哨后窗间带 BINARY×2 零前转（保守侧＝宁缺勿串播＝登记级臂）",
            not out_band, "out=%d" % len(out_band))
        ok_dir = bool(got_bytes) and all(
            sorted(id(w) for w in g[1]) == sorted(id(w) for w in want)
            for g in got_bytes)
        rec("G-P1c 定向面＝_conn_targets(job) 对位（clientId 定向＋缺位回落臂同臂承接＝零分叉＝他 client 连接不入）",
            ok_dir and ws_other not in want and len(want) == 2,
            "want=%d got0=%s" % (len(want),
                                 [id(w) for w in got_bytes[0][1]]
                                 if got_bytes else []))
    finally:
        cg.SEG_JOBS.pop(seg_pid, None)
        cg.WS_CLIENTS.clear()
        cg.WS_CLIENTS.update(prev_ws)


# ---------------------------------------------------------------------------
# G-P2 不在册零前转三臂（非先验红族＝防回归格＝开工窗如实登记恒绿）
# ---------------------------------------------------------------------------
def gp2_unregistered_zero_forward():
    # 臂a＝窗已置位后 job 收口对称释放＝同连接中途 SEG_JOBS 出册→后续
    # BINARY 查键失败＝零前转（收口竞态镜像）
    job = cg.Job("gp2a-upt-pid-0001", "split", {})
    seg_pid = "gp2a-seg-pid-0001"
    cg.SEG_JOBS[seg_pid] = (job, "D")

    def _release_midconn():
        cg.SEG_JOBS.pop(seg_pid, None)

    try:
        got_a, _ = bridge_run([
            _T({"type": "execution_start",
                "data": {"prompt_id": seg_pid, "timestamp": 1766000001}}),
            _release_midconn,
            _B(POST1), _B(POST2),
        ])
    finally:
        cg.SEG_JOBS.pop(seg_pid, None)
    rec("G-P2a 置位后 SEG_JOBS 同连接中途出册＝BINARY 查键失败零前转（收口对称释放竞态镜像）（非先验红族）",
        not got_a, "got=%d" % len(got_a))

    # 臂b＝开跑前 BINARY（cur_pid 未置位＝连接起点窗未开）
    got_b, _ = bridge_run([_B(POST1), _B(POST2)])
    rec("G-P2b 开跑前 BINARY（窗未置位）零前转（非先验红族）",
        not got_b, "got=%d" % len(got_b))

    # 臂c＝execution_start 不在册 pid＝窗不置位（置位面查键＝与路由门同键）
    msgs_c = [
        _T({"type": "execution_start",
            "data": {"prompt_id": "gp2c-ghost-pid-9",
                     "timestamp": 1766000001}}),
        _B(POST1),
    ]
    got_c, _ = bridge_run(msgs_c)
    rec("G-P2c execution_start 不在册 pid＝窗不置位→BINARY 零前转（置位查键与路由门同键）（非先验红族）",
        not got_c, "got=%d" % len(got_c))


# ---------------------------------------------------------------------------
# G-P3 丢弃臂退场文本级机判（先验红②）
# ---------------------------------------------------------------------------
def gp3_exit_text_literals():
    body = _src_body("_bridge_conn")
    if body is None:
        rec("G-P3 _bridge_conn 函数体在场", False, "function absent")
        return
    old_hits = body.count("!= aiohttp.WSMsgType.TEXT")
    rec("G-P3a _bridge_conn 函数体恰零命中 \"!= aiohttp.WSMsgType.TEXT\" 丢弃臂字面（整机退场不留双形不留开关＝先验红②）",
        old_hits == 0, "hits=%d" % old_hits)
    bin_hits = body.count("WSMsgType.BINARY")
    rec("G-P3b _bridge_conn 函数体 WSMsgType.BINARY 分支在场恰一处（门桥 _door_ws_bridge 双分支先例同族补齐＝不留双臂）（先验红②）",
        bin_hits == 1, "hits=%d" % bin_hits)


# ---------------------------------------------------------------------------
# G-P4 零触恒等（开工轮现算自钉＝两窗恒绿＝非先验红族）
# ---------------------------------------------------------------------------
def gp4_zero_touch():
    bad = []
    for name, want in sorted(ZERO_TOUCH_PINS.items()):
        body = _src_body(name)
        got = (hashlib.sha256(body.encode("utf-8")).hexdigest()
               if body is not None else None)
        if got != want:
            bad.append("%s got=%s" % (name, (got or "absent")[:12]))
    rec("G-P4 零触恒等 x%d (_bridge_event/_send_ws/_conn_targets/_deliver/h_ws/_door_ws_bridge 整函数哈希＝开工轮现算自钉沿 O-4 诚实申报)"
        % len(ZERO_TOUCH_PINS), not bad, "bad=%s" % (bad or "-"))


def main():
    print("preview bridge guard (TK-DEF-PREVIEW-20261221-1 G-P1..P4, "
          "py=%s)" % sys.version.split()[0])
    gp1_windowed_binary_passthru()
    gp2_unregistered_zero_forward()
    gp3_exit_text_literals()
    gp4_zero_touch()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    if fails:
        for name, _, _ in fails:
            print("  FAILED: %s" % name)
    shutil.rmtree(TMP, ignore_errors=True)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

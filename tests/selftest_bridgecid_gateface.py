#!/usr/bin/env python3
r"""TK-DEF-BRIDGECID-20261220-1 随码钉册：WS 桥订阅 cid 与段提交 cid 同值
构造性（每宿主唯一桥会话＝提交与订阅双端同一具名函数单源共读）.

判据真源＝票 §② 载荷⑨（G-B1..G-B4 格＝补「订阅腿 cid 匹配」盲区＝wsequiv
W 族喂帧面跳过的正是本面＝26/0 与现网 G5 C6/C7 红不矛盾的盲区腿）。律源＝
作者裁 2026-12-20 18:46 WS 透传等价律＋G5REC A/B 单变量直证（宿主只向提交
client_id 同值连接发执行帧＝桥订阅名册与段提交名册不相交＝桥面对段执行帧
天然失明＝本缺陷本体）。

格子：
  G-B1 同值律机判＝八处提交点（_ab_leg_b B／ab A／tsplit T,D／h3 T,D,V／
      passthrough full）`_submit` cid 实参捕获（桩）× 对应宿主 `_bridge_conn`
      订阅 clientId 捕获（aiohttp sess 桩）＝逐宿主逐点恒等＋＝`_bridge_cid`
      输出（先验红①·现码两族名册构造性永不同值）；
  G-B2 旧形制退场文本级机判（沿 extenum F2/wsequiv W-7 同族）＝gateway/**
      生产码面 `"facade-" +` 拼接字面族恰零命中（先验红②·现码八处拼接在场）
      ＋`"facade-bridge-"` 命名空间具名定义恰一处；
  G-B3 名缺位具名拒＝宿主名＋`_URLS` 反查 url→name 双缺位＝提交具名
      RuntimeError（缺位不猜＝禁猜 cid）；反查兜底臂单源在场（名缺位＝url→
      name 反查命中＝提交照常）（非先验红族＝开工轮如实登记函数缺位读数）；
  G-B4 零触恒等＝`_bridge_event`/`_conn_targets`/`_deliver`/`h_ws` 整函数
      哈希＝开工轮现算自钉（诚实申报沿 O-4 句式＝两窗恒绿＝非先验红族）。

先验红口径＝开工轮对未施工码（comfy_gateway blob 09da4409）直跑本册＝红读数
全册入 .scratch/TK-DEF-BRIDGECID-20261220-1/＝设计内先验红族＝G-B1 两族名册
不同值＋G-B2 拼接字面八枚在场；G-B3/G-B4＝非先验红族（G-B3 开工窗＝函数
缺位具名读数；G-B4 开工窗＝零触面未动恒绿）。

形制＝in-process 免真机免网络（沿 selftest_extenum_passthru/_h3_stubs 先例＝
GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 全指系统 temp＝零仓内落盘＝夹具档案
两枚具名宿主 D/T＝_URLS 反查面有面可对）；段构/准入/计量腿＝具名恒等桩；
订阅臂＝假 sess 捕获 ws_connect params 后抛＝桥连接静默吸收腿沿 M-2 现制。

exit≠0 即红。
"""
import asyncio
import hashlib
import json
import os
import re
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

TMP = tempfile.mkdtemp(prefix="bridgecid_gateface_")
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as _f:
    json.dump({
        "hosts": [
            {"name": "D", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1},
            {"name": "T", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "bridgecid-guard-box",
    }, _f)

os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["GATEWAY_DECLARATION"] = os.path.join(PKG,
                                                 "plugin_declaration.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

cg._profile_refresh()       # 夹具档案装载＝_URLS 反查面有面可对（D/T 两行）
                            # （沿真装载腿＝零 monkeypatch＝形状被拒＝本册红）

RESULTS = []
SRC = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8-sig").read()

AUX_URL = "http://127.0.0.1:2001"
DIT_URL = "http://127.0.0.1:1101"
LANE = {"host": "D", "url": DIT_URL, "up": True, "busy": None,
        "thread": None, "retired": False}

LOOP = asyncio.new_event_loop()


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name
          + ("" if ok else "  :: " + detail))


# G-B4 开工轮现算自钉（comfy_gateway blob 09da4409 现面＝诚实申报沿 O-4
# 句式＝零触面哈希恒等反验＝防后续票漂）
ZERO_TOUCH_PINS = {
    "_bridge_event":
        "20669d9d3e3eeff8856ca95c7b980c817de44052a51bdb36473a529fc79f60ef",
    "_conn_targets":
        "ec8a1df587e1406d6a17f8fb3093b4b766c07925fcd4f32e5b79fd3ab82d5912",
    "_deliver":
        "7a5614c52c38fedf93a3559e5c180583273c03553a0daf887297b78410b87846",
    "h_ws":
        "4e595dcbc7e3876dea61744afee75dee23894d4c3bbe1954ede6458764084256",
}


def _src_body(name):
    import ast
    tree = ast.parse(SRC)
    for n in tree.body:
        if (isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                and n.name == name):
            return ast.get_source_segment(SRC, n)
    return None


# ---------------------------------------------------------------------------
# 提交面具名桩族（沿 extenum _h3_stubs／termdom _rl_install_stubs 形制＝
# 零真机读数依赖＝cid/base/front 三元组全捕获＝唯一提交观测面）
# ---------------------------------------------------------------------------
def _install_stubs(captured):
    prev = {}
    # TK-MAINT-ABLEG-ADMISSION-20261225-1: _pre_submit_calibrate reads
    # real nvidia-smi free memory; fixture stays host-independent via a
    # silent-admit stub (assertion surface is cid capture, not admission).
    # _free/_submit/_wait stubs already cover the new AB pre-B reclaim
    # leg: its consume _submit lands in `captured` between the A and B
    # submits (G-B1 arm 1 asserts the A->consume->B order explicitly).
    names = ("_aux_pick", "_submit", "_wait", "_free",
             "_pre_submit_calibrate",
             "_weight_admission_or_reject", "_ram_admission_or_reject",
             "_weight_gauge_register", "_gauge_pre", "_seg_register",
             "_seg_release", "_aux_gate_mark", "_aux_gate_release",
             "_hot_register", "build_t", "build_dv", "build_b",
             "resolve_split_anchors", "resolve_cut_sampler",
             "vae_backfill_closure", "_t_member_ids")
    for name in names:
        prev[name] = getattr(cg, name)

    def _aux_pick(seg, preferred=None):
        return {"url": AUX_URL, "name": "T", "services": ["T", "V"]}

    graphs = {}

    def _submit(base, graph, cid, front=False):
        captured.append((base, cid, front))
        pid = "fake-pid-%d" % len(captured)
        graphs[pid] = graph
        # T 段桩＝按图内 SaveConditioning filename_prefix 面值写推定名落盘件
        # （沿原生落盘律＝夹具镜像＝termdom _cc_install_stubs 形制）
        for node in graph.values():
            if (node.get("class_type") or "") == "SaveConditioning":
                pfx = node["inputs"]["filename_prefix"]
                dst = os.path.join(cg.COMFY_OUT, "conditioning",
                                   os.path.basename(pfx)
                                   + "_00001_.safetensors")
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "wb") as f:
                    f.write(b"cond-bytes-" + pfx.encode())
        return pid

    def _wait(base, pid, timeout=3600):
        graph = graphs.get(pid) or {}
        face = {}
        if base == DIT_URL:
            # A/D 腿＝save 桥节点具名回面（FileLocator 形制＝_ab_save_face
            # save_id 直读对位＝夹具镜像＝按类找具名 id＝零猜 save_id）＝
            # 落盘件同拍写入（搬运腿 isfile 点验夹具镜像）
            for nid, node in graph.items():
                if (node.get("class_type") or "") in ("SaveLatent",
                                                      "SaveImage"):
                    face[nid] = {"images": [{
                        "filename": "bc_latent_00001_.latent",
                        "subfolder": "", "type": "output"}]}
                    os.makedirs(cg.COMFY_OUT, exist_ok=True)
                    with open(os.path.join(cg.COMFY_OUT,
                                           "bc_latent_00001_.latent"),
                              "wb") as f:
                        f.write(b"latent-bytes")
        if base == AUX_URL:
            # V 腿 92 面具名回面（H3_SAVE_VIDEO_NODE 构造锚点＝EXTENUM 对
            # 位）；ab/tsplit B 腿同回＝outputs 整包随 ab_entry 自然在场＝
            # 该路零断言＝无害镜像
            face = {"92": {"videos": [{"filename": "bc_out.mp4",
                                       "subfolder": "", "type": "output"}]}}
        return {"prompt_id": pid, "status": {"status_str": "success"},
                "outputs": face}

    def _noop(*a, **k):
        return None

    def _ident(g, *a, **k):
        import copy
        return copy.deepcopy(g)

    cg._aux_pick, cg._submit, cg._wait = _aux_pick, _submit, _wait
    cg._free = _noop
    cg._pre_submit_calibrate = _noop
    for name in ("_weight_admission_or_reject", "_ram_admission_or_reject",
                 "_weight_gauge_register", "_gauge_pre", "_seg_register",
                 "_seg_release", "_aux_gate_mark", "_aux_gate_release",
                 "_hot_register"):
        setattr(cg, name, _noop)
    cg.build_t = cg.build_dv = cg.build_b = _ident
    cg.resolve_split_anchors = lambda g: {"producer": "1"}
    cg.resolve_cut_sampler = lambda g: "7"
    cg.vae_backfill_closure = lambda g, ids: set()
    cg._t_member_ids = lambda g, p: set()
    return prev


def _restore(prev):
    for name, v in prev.items():
        setattr(cg, name, v)


def _bc(name):
    bc = getattr(cg, "_bridge_cid", None)
    if bc is None:
        return None
    return bc(name)


# ---------------------------------------------------------------------------
# G-B1 同值律机判＝八提交点捕获×逐宿主 _bridge_cid 恒等＋订阅腿捕获
# ---------------------------------------------------------------------------
def gb1_submit_subscribe_identity():
    bc_missing = getattr(cg, "_bridge_cid", None) is None
    if bc_missing:
        rec("G-B1 同值律（开工窗＝_bridge_cid 缺位具名读数＝先验红①）",
            False, "_bridge_cid absent on pre-blade face 09da4409")
        return

    # 开关三载体单点回切＝夹具走字节级现路（缓存分叉全旁路＝提交面纯净）
    sw_prev = {n: getattr(cg, n) for n in
               ("cond_cache_switch_face", "reflatent_switch_face",
                "ditout_switch_face")}
    cg.cond_cache_switch_face = lambda: False
    cg.reflatent_switch_face = lambda: False
    cg.ditout_switch_face = lambda: False

    indir = os.path.join(TMP, "input")
    os.makedirs(indir, exist_ok=True)
    with open(os.path.join(indir, "bc_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nbc-fixture-v1")

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}
    g = {"1": _n("UNETLoader", unet_name="model.safetensors"),
         "2": _n("CLIPLoader", clip_name="clip_vit.safetensors"),
         "3": _n("EmptyLatentImage"),
         "11": _n("LoadImage", image="bc_ref.png"),
         "4": _n("CLIPTextEncode", clip=["2", 0], text="hello world",
                 image=["11", 0]),
         "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
         "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                 negative=["5", 0], latent_image=["3", 0], seed=42),
         "8": _n("VAELoader", vae_name="vae.safetensors"),
         "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
         "10": _n("SaveImage", images=["9", 0])}
    import split_rules as sr
    recipe, why = sr.derive(g)
    ok_recipe = why == "ok" and recipe is not None
    rec("G-B1-0 夹具配方在位（derive ok＝ab/tsplit 两路共图）", ok_recipe,
        "why=%s" % why)

    rows = []
    try:
        # ---- 提交臂①＝run_generic_ab（D 腿宿主 D＋T 腿宿主 T）----
        cap = []
        prev = _install_stubs(cap)
        try:
            job = cg.Job("bc000000000000ab1", "split", g)
            cg.run_generic_ab(job, recipe, dict(LANE))
        finally:
            _restore(prev)
        # TK-MAINT-ABLEG-ADMISSION-20261225-1: AB pre-B reclaim inserts
        # one consume _submit between A and B -> cap order A -> consume
        # -> B (len 3), consume cid = _submit_cid(host) on dit_url and
        # front default False (same face as A leg).
        rec("G-B1-arm1 AB cap order A->consume->B (len 3, consume front default, dit_url target)",
            len(cap) == 3 and cap[0][0] == DIT_URL and cap[1][0] == DIT_URL
            and cap[1][2] is False and cap[2][0] == AUX_URL
            and cap[1][1] == cap[0][1],
            "cap=%s" % cap)
        rows += [("ab-D", cap[0][1], "D"), ("ab-reclaim", cap[1][1], "D"),
                 ("ab-T", cap[2][1], "T")] \
            if len(cap) == 3 else [("ab", None, None)]

        # ---- 提交臂②＝run_generic_tsplit（T 腿宿主 T＋D 腿宿主 D）----
        cap = []
        prev = _install_stubs(cap)
        try:
            job = cg.Job("bc000000000000ts1", "split", g)
            cg.run_generic_tsplit(job, recipe, dict(LANE))
        finally:
            _restore(prev)
        tsubs = [c for c in cap if c[2] is False and c[0] == AUX_URL]
        dsubs = [c for c in cap if c[0] == DIT_URL]
        bsubs = [c for c in cap if c[2] is True]
        rows += ([("tsplit-T", tsubs[0][1], "T"),
                  ("tsplit-D", dsubs[0][1], "D")]
                 if tsubs and dsubs else [("tsplit", None, None)])
        rows += [("tsplit-B", bsubs[0][1], "T")] if bsubs else []

        # ---- 提交臂③＝_run_h3_three_leg（T/D/V＝T/D/T·cond 推定名夹具预置）----
        cap = []
        prev = _install_stubs(cap)
        try:
            pid = "bc000000000000h301"
            d = os.path.join(cg.COMFY_OUT, "conditioning")
            os.makedirs(d, exist_ok=True)
            os.makedirs(cg.EMBEDS, exist_ok=True)
            with open(os.path.join(d, "facade_" + pid[:12]
                                   + "_00001_.safetensors"), "wb") as f:
                f.write(b"cond-fixture")
            job = cg.Job(pid, "split", g)
            cg._run_h3_three_leg(job, dict(LANE))
        finally:
            _restore(prev)
        h3 = [c for c in cap if c[0] in (AUX_URL, DIT_URL)]
        rows += ([("h3-T", h3[0][1], "T"), ("h3-D", h3[1][1], "D"),
                  ("h3-V", h3[2][1], "T")]
                 if len(h3) == 3 else [("h3", None, None)])

        # ---- 提交臂④＝run_passthrough（full 腿宿主 D＝D_URL 对位名）----
        cap = []
        prev = _install_stubs(cap)
        try:
            job = cg.Job("bc000000000000pt1", "passthrough",
                         {"1": {"class_type": "X", "inputs": {}}})
            cg.run_passthrough(job)
        finally:
            _restore(prev)
        rows += [("full", cap[0][1], "D")] if cap else [("full", None, None)]
    finally:
        for n, v in sw_prev.items():
            setattr(cg, n, v)

    ok_all = True
    detail = []
    for site, cid, host in rows:
        want = _bc(host) if host else None
        hit = cid is not None and want is not None and cid == want
        if not hit:
            ok_all = False
        detail.append("%s=%s want=%s" % (site, cid, want))
    rec("G-B1a 八提交点 cid 实参＝提交目标宿主 _bridge_cid(host) 逐点恒等（先验红①·现码 facade-<tag>-<lane> 族）",
        ok_all and len(rows) >= 8, "rows=%s" % detail)

    # ---- 订阅臂＝_bridge_conn 捕获 ws_connect clientId（假 sess＝捕获后抛＝
    # 静默吸收腿沿 M-2 现制＝零真端口）----
    seen = {}

    class _FakeUpstream:
        def __aiter__(self):
            return _empty_iter()

        async def __aenter__(self):
            return self

        async def __aexit__(self, *a):
            return False

    async def _empty_iter():
        if False:
            yield None

    class _FakeConnCtx:
        def __init__(self, url, **kw):
            seen["url"] = url
            seen["params"] = kw.get("params")

        async def __aenter__(self):
            return _FakeUpstream()

        async def __aexit__(self, *a):
            return False

    class _FakeSess:
        def ws_connect(self, url, **kw):
            return _FakeConnCtx(url, **kw)

    for host_name, host_url in (("D", DIT_URL), ("T", AUX_URL)):
        seen.clear()
        LOOP.run_until_complete(cg._bridge_conn({"sess": _FakeSess()},
                                                host_name, host_url))
        rec("G-B1b 订阅腿 clientId＝_bridge_cid(%s)（与提交同函数单源＝逐宿主恒等）" % host_name,
            seen.get("params", {}).get("clientId") == _bc(host_name),
            "got=%r url=%s" % (seen.get("params", {}).get("clientId"),
                               seen.get("url")))


# ---------------------------------------------------------------------------
# G-B2 旧形制退场文本级机判（先验红②）
# ---------------------------------------------------------------------------
def gb2_exit_text_literals():
    texts = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT,
                                                              "gateway")):
        dirnames[:] = [d for d in dirnames if d != "__pycache__"]
        for fn in filenames:
            if fn.endswith(".py"):
                p = os.path.join(dirpath, fn)
                texts.append((os.path.relpath(p, ROOT),
                              open(p, encoding="utf-8-sig").read()))
    hits = []
    for rel, t in texts:
        if re.search(r'"facade-"\s*\+', t):
            hits.append(rel)
    rec("G-B2a gateway/** 生产码面 \"facade-\" + 拼接字面族恰零命中（旧段 cid 形制整机退场不留双形＝先验红②）",
        not hits, "hits=%s" % hits[:4])
    ns = SRC.count('_BRIDGE_SUB_NS = "facade-bridge-"')
    quoted = sum(t.count('"facade-bridge-"') for _r, t in texts)
    rec("G-B2b facade-bridge- 命名空间具名定义恰一处（_BRIDGE_SUB_NS 面值零改＝引号字面全仓恰一枚）",
        ns == 1 and quoted == 1, "defn=%d quoted=%d" % (ns, quoted))


# ---------------------------------------------------------------------------
# G-B3 名缺位具名拒（缺位不猜＝禁猜 cid）＋反查兜底臂
# ---------------------------------------------------------------------------
def gb3_unresolved_named_reject():
    sc = getattr(cg, "_submit_cid", None)
    if sc is None:
        rec("G-B3 名缺位具名拒（开工窗＝_submit_cid 缺位具名读数＝非先验红族＝如实登记）",
            False, "_submit_cid absent on pre-blade face 09da4409")
        return
    try:
        sc(None, "http://10.255.255.1:1")
        ok_raise = False
        msg = "<no raise>"
    except RuntimeError as exc:
        ok_raise = True
        msg = str(exc)
    rec("G-B3a 宿主名＋_URLS 反查双缺位＝提交具名 RuntimeError（缺位不猜）",
        ok_raise and "10.255.255.1" in msg, "msg=%r" % msg[:120])
    rec("G-B3b _URLS 反查兜底臂＝名缺位 url→name 命中＝cid＝_bridge_cid(反查名)",
        sc(None, AUX_URL) == _bc("T"), "got=%r want=%r"
        % (sc(None, AUX_URL), _bc("T")))
    rec("G-B3c 名在场＝url 不可反查仍按名构造（名取值优先＝零猜 url）",
        sc("Z", "http://10.255.255.2:2") == _bc("Z"),
        "got=%r" % sc("Z", "http://10.255.255.2:2"))

    # 活体臂＝lane 无 host＋url 不在 _URLS＝提交前具名拒＝_submit 零捕获
    cap = []
    prev = _install_stubs(cap)
    sw_prev = cg.ditout_switch_face
    rl_prev = cg.reflatent_switch_face
    cg.ditout_switch_face = lambda: False
    cg.reflatent_switch_face = lambda: False
    try:
        def _n(ct, **ins):
            return {"class_type": ct, "inputs": ins}
        g = {"1": _n("UNETLoader", unet_name="model.safetensors"),
             "3": _n("EmptyLatentImage"),
             "7": _n("KSampler", model=["1", 0], latent_image=["3", 0],
                     seed=42, steps=20),
             "8": _n("VAELoader", vae_name="vae.safetensors"),
             "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
             "10": _n("SaveImage", images=["9", 0])}
        import split_rules as sr
        recipe, why = sr.derive(g)
        raised = None
        if recipe is not None:
            try:
                job = cg.Job("bc0000000000dead", "split", g)
                cg.run_generic_ab(job, recipe,
                                  {"url": "http://10.255.255.3:1",
                                   "up": True})
            except RuntimeError as exc:
                raised = exc
        rec("G-B3d 活体臂＝lane 无名＋url 不在册＝A 腿提交前具名拒＝_submit 零捕获（禁猜 cid＝宿主身份未定即不发）",
            why == "ok" and raised is not None and not cap,
            "why=%s raised=%r caps=%d" % (why, raised is not None, len(cap)))
    finally:
        cg.ditout_switch_face = sw_prev
        cg.reflatent_switch_face = rl_prev
        _restore(prev)


# ---------------------------------------------------------------------------
# G-B4 零触恒等（开工轮现算自钉＝两窗恒绿＝非先验红族）
# ---------------------------------------------------------------------------
def gb4_zero_touch():
    bad = []
    for name, want in sorted(ZERO_TOUCH_PINS.items()):
        body = _src_body(name)
        got = (hashlib.sha256(body.encode("utf-8")).hexdigest()
               if body is not None else None)
        if got != want:
            bad.append("%s got=%s" % (name, (got or "absent")[:12]))
    rec("G-B4 零触恒等 x%d (_bridge_event/_conn_targets/_deliver/h_ws 整函数哈希＝开工轮现算自钉沿 O-4 诚实申报)"
        % len(ZERO_TOUCH_PINS), not bad, "bad=%s" % (bad or "-"))


def main():
    print("bridgecid gateface guard (TK-DEF-BRIDGECID-20261220-1 G-B1..B4, "
          "py=%s)" % sys.version.split()[0])
    gb1_submit_subscribe_identity()
    gb2_exit_text_literals()
    gb3_unresolved_named_reject()
    gb4_zero_touch()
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

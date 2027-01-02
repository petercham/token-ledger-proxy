#!/usr/bin/env python3
r"""TK-UNIGW-TERMDOM-20261215-1 刀一行为钉册拆分件（routing 册）：路由闭包＋门腿＋epoch 面。

来源＝tests/selftest_termdom_rename.py 按域拆分（STRUCT-GOV-BATCH1-20270102
事项一）；收纳格：t0_router_closure（T-0 路由册静态闭集）、t1_t5_runtime_face
（T-1~T-5 更名路/别名对等/补键/控制面退场/auth 零扰动）、t6_door_leg_strip
（T-6 门辨腿剥前缀臂）、t7_epoch_face（T-7 epoch 面值）＋helper _error_of。
判据、rec 格名与断言值逐字不变；前导 :97-147 完整誊录（FIX_PROFILE/FIX_DECL
env 在 import split_gateway 前全局生效，禁按直接引用裁剪）。
形制＝in-process 免真机；解释器口径＝基座 anaconda；exit≠0 即红。
"""
import ast
import hashlib
import io
import json
import os
import sys
import threading
import time
import contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="termdom_rename_")

# 夹具档案＝三枚带 watch 段宿主（_managed_hosts 三行面）＝GATEWAY_PROFILE 指此
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1, "watch": {"script": "start_comfyui.bat",
                                   "cwd": "C://fixture"}},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1,
             "watch": {"script": "start_comfyui_tv.bat", "cwd": "C://fixture"}},
            {"name": "V6", "url": "http://127.0.0.1:3001",
             "services": ["V"], "slots": 1,
             "watch": {"script": "start_comfyui_vae.bat", "cwd": "C://fixture"}},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture",
    }, f)

# rev-EXPWLIST-20261216-1 夹具隔离钉＝缺省态申报夹具＝真件副本去 status_exposure
# 附挂节（运行申报件已按 A 申领挂白名单＝活体在岗态；本册 T3d/T3g 缺省态钉
# 判定面对象＝「申报缺位/无附挂节」态＝夹具自造指 GATEWAY_DECLARATION＝
# 随 cg import 前设值＝装载器单源读 env）。外露臂钉另自造 decl_exp（下臂）。
FIX_DECL = os.path.join(TMP, "gateway_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live.pop("status_exposure", None)
with open(FIX_DECL, "w", encoding="utf-8") as f:
    json.dump(_decl_live, f, ensure_ascii=False)
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 parity/consume_legs 口径）
import split_gateway as cg  # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))

# T-0 路由册静态闭集＝真 app 装配面枚举（env 闸两态）
RENAMED_11 = {"/comfy/prompt", "/comfy/history", "/comfy/history/{pid}",
              "/comfy/queue", "/comfy/view", "/comfy/object_info",
              "/comfy/system_stats", "/comfy/free", "/comfy/interrupt",
              "/comfy/ws", "/comfy/ports"}
TRANSITION_LEG = {"/facade/status"}
# rev-TERMDOM 刀二（TK-UNIGW-TERMDOM-20261215-1 顺位二）＝遮位/对内死注册
# 七枚清算退场（票 §裁定五⑤白纸＝逐枚现读消费面证零后退场＝内核先答
# 遮位＝插件臂永轮不到＝消费面零＝退场零波及钉沿 G-2 判词 628725ea）
CUT2_EXIT = {"/facade_status", "/gateway/status", "/v1/ports", "/health",
             "/watchlist", "/v1/capabilities", "/capabilities"}
CONTROL_EXIT = {"/facade/report", "/facade/stop", "/facade/switch"}
STATUS_FACE = {"/comfy/status"}
# rev-UPLOADROUTE（TK-UNIGW-UPLOADR-20261216-1）＝POST /comfy/upload/image
# 补注册一枚（遗漏补腿＝消费链刚需腿·A 段宿主同源）；裸 /upload/image 维持
# 不注册＝命名空间纪律（default-deny 不放宽）。
UPLOAD_LEG = {"/comfy/upload/image"}
# rev-SWITCHCTRL 随滚（TK-UNIGW-SWITCHCTRL-20261217-1＝控制面两枚补册＝
# POST /comfy/admin/split-switch 写面＋GET /comfy/admin 管控页＝均落 /comfy
# 门前缀零扩＝路由册 14→16 枚（开工窗现读在册＝票面「13→14」系起笔时点差＝
# 主理裁 HU-SWITCHCTRL-1＝按现读数随滚如实登记））
ADMIN_FACES = {"/comfy/admin/split-switch", "/comfy/admin"}
# rev-REGCONSUME 随滚（TK-UNIGW-REGCONSUME-20261217-1 刀一＝POST /comfy/generate
# 语义提交渲染路补册＝路由册 16→17 枚（开工窗现读在册＝票面「14→15」系起笔
# 时点差＝沿 HU-SWITCHCTRL-1 现读数随滚如实登记口径）＝落 /comfy 门前缀零扩）
GENERATE_LEG = {"/comfy/generate"}
# rev-REGISTRY-SYNC 随滚（TK-FEAT-REGISTRY-SYNC-20261225-1＝POST
# /comfy/admin/registry-sync 注册表同步受理面补册＝路由册 17→18 枚（开工窗
# 现读在册＝票面「在册枚数 +1」相对式成立·面值差注记沿 REGCONSUME 先例））
REGISTRY_SYNC_LEG = {"/comfy/admin/registry-sync"}
# rev-REGISTRY-HASH-CONTENT-SYNC 随滚（TK-FEAT-REGISTRY-HASH-CONTENT-
# SYNC-20261229-1＝GET /comfy/admin/registry-status hash 状态查询＋POST
# /comfy/admin/registry-content-sync 全局统一内容落位另立两枚＝路由册
# 18→20 枚（紧邻 registry-sync 同域·/comfy 门前缀零扩））
REGISTRY_HASH_CONTENT_SYNC_LEG = {"/comfy/admin/registry-status",
                                  "/comfy/admin/registry-content-sync"}
# rev-COMFY-V1-FORWARD 随滚（TK-FEAT-COMFY-V1-FORWARD-20270101-1＝
# /comfy/v1/* 能力面转发腿 4 枚逐枚注册＝路由册 20→24 枚（紧邻 admin
# 家族同域·/comfy 门前缀零扩·禁通配·DELETE 取消腿不含＝内核无
# do_DELETE·h_v1_forward 通用转发至 D_URL））
V1_FORWARD_LEG = {"/comfy/v1/audio/music", "/comfy/v1/audio/tasks/{id}",
                  "/comfy/v1/models", "/comfy/v1/models/{model_id}"}




def _error_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None




def t0_router_closure():
    prev = os.environ.pop("GATEWAY_METER_EXIT", None)
    try:
        app_off = cg._build_app()
        paths_off = {(r.path if hasattr(r, "path") else r.resource.canonical)
                     for r in app_off.router.routes()}
        os.environ["GATEWAY_METER_EXIT"] = "1"
        app_on = cg._build_app()
        paths_on = {(r.path if hasattr(r, "path") else r.resource.canonical)
                    for r in app_on.router.routes()}
    finally:
        os.environ.pop("GATEWAY_METER_EXIT", None)
        if prev is not None:
            os.environ["GATEWAY_METER_EXIT"] = prev
    expect_off = (RENAMED_11 | TRANSITION_LEG | STATUS_FACE | UPLOAD_LEG
                  | ADMIN_FACES | GENERATE_LEG | REGISTRY_SYNC_LEG
                  | REGISTRY_HASH_CONTENT_SYNC_LEG | V1_FORWARD_LEG)
    rec("T0a route closure env-off == renamed11 + alias + status + upload + admin2 + generate + registry-sync + hash-content-sync2 + v1-forward4 (24)",
        paths_off == expect_off,
        "missing=%s extra=%s" % (sorted(expect_off - paths_off) or "-",
                                 sorted(paths_off - expect_off) or "-"))
    rec("T0b control face exited (report/stop/switch zero-registered)",
        not (paths_off & CONTROL_EXIT), "hits=%s" % sorted(paths_off & CONTROL_EXIT))
    rec("T0c /facade/metering retired (face rolled to /comfy/metering)",
        "/facade/metering" not in paths_on, "")
    rec("T0d metering env-gate registered behind GATEWAY_METER_EXIT at /comfy/metering",
        paths_on - paths_off == {"/comfy/metering"},
        "delta=%s" % sorted(paths_on - paths_off))
    rec("T0e cut-2 masked dead registrations exited (7 face zero-registered)",
        not (paths_off & CUT2_EXIT), "hits=%s" % sorted(paths_off & CUT2_EXIT))
    # rev-UPLOADROUTE＝method×path 注册存在性钉＝路由册缺位补腿在册直证＋
    # 命名空间纪律钉（裸 /upload/image 零注册＝default-deny 不放宽沿票白纸）
    method_paths = {(r.method, r.path if hasattr(r, "path")
                     else r.resource.canonical)
                    for r in app_off.router.routes()}
    rec("T0f upload leg registered POST /comfy/upload/image + bare /upload/image zero-registered",
        ("POST", "/comfy/upload/image") in method_paths
        and not any(p == "/upload/image" for _m, p in method_paths),
        "post_face=%s" % sorted(p for _m, p in method_paths
                                if _m == "POST"))
    # rev-COMFY-V1-FORWARD＝method×path 逐方法钉（设计 §六.1 A-1b）：
    # 四组在位钉（逐枚注册禁通配）＋反向钉：DELETE 取消腿零注册
    # （内核无 do_DELETE）＋裸 /v1/... 零注册（命名空间纪律＝
    # _build_app 只挂 /comfy 前缀面）。
    rec("T0g v1-forward method x path pins (4 registered)",
        ("POST", "/comfy/v1/audio/music") in method_paths
        and ("GET", "/comfy/v1/audio/tasks/{id}") in method_paths
        and ("GET", "/comfy/v1/models") in method_paths
        and ("GET", "/comfy/v1/models/{model_id}") in method_paths,
        "v1_faces=%s" % sorted(p for _m, p in method_paths
                               if p.startswith("/comfy/v1/")))
    rec("T0g DELETE cancel leg zero-registered (no do_DELETE)",
        ("DELETE", "/comfy/v1/audio/tasks/{id}") not in method_paths
        and not any(m == "DELETE" for m, _p in method_paths),
        "delete_faces=%s" % sorted(p for m, p in method_paths
                                   if m == "DELETE"))
    rec("T0g bare /v1/* zero-registered (namespace discipline)",
        not any(p.startswith("/v1/") for _m, p in method_paths),
        "bare_v1=%s" % sorted(p for _m, p in method_paths
                              if p.startswith("/v1/")))




def t1_t5_runtime_face():
    key_raw = "termdom-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "gateway_keys.json"), "w", encoding="utf-8") as f:  # rev-TERMDOM 刀二＝台账族更名（keys_path 单点滚新名）
        json.dump({fp: "termdom-fixture"}, f)

    handle = cg.start_runtime(cfg={})
    try:
        def call(method, path, headers=None, body=b""):
            return cg.handle_request({
                "method": method, "path": path,
                "headers": headers if headers is not None
                else {"x-api-key": key_raw},
                "body": body})

        r1 = call("GET", "/comfy/queue")
        try:
            j1 = json.loads(r1["body"].decode())
        except Exception:
            j1 = {}
        rec("T1a GET /comfy/queue -> 200 task-ledger keys",
            r1.get("kind") == "fixed" and r1.get("status") == 200
            and set(j1.keys()) == {"queue_running", "queue_pending"},
            "status=%s keys=%s" % (r1.get("status"), sorted(j1.keys())))

        r2 = call("GET", "/comfy/ports")
        j2 = _error_of(r2) or {}
        body2 = (r2.get("body") or b"")
        rec("T1b GET /comfy/ports -> 200 dit_ports/routable shape",
            r2.get("status") == 200 and b"dit_ports" in body2
            and b"routable" in body2, "status=%s" % r2.get("status"))

        ra = call("GET", "/facade/status")
        rc = call("GET", "/comfy/status")
        ja, jc = {}, {}
        try:
            ja = json.loads((ra.get("body") or b"").decode())
            jc = json.loads((rc.get("body") or b"").decode())
        except Exception:
            pass
        rec("T2a alias leg answers 200 (/facade/status) + successor 200 (/comfy/status)",
            ra.get("status") == 200 and rc.get("status") == 200,
            "old=%s new=%s" % (ra.get("status"), rc.get("status")))
        rec("T2b transition window payload identity",
            bool(jc) and ja == jc,
            "delta=old%s|new%s" % (sorted(ja.keys()), sorted(jc.keys())))

        # rev-EXPVIZ-20261216-2 刀一随裁换钉（ADR-EXPVIZ-vport暴露面裁定
        # 20261216 §四）＝T3 族旧钉（三 vports 恒列＋逐 vport 三键）随裁
        # 退场不留双形＝换钉成 segments[] 角色聚合行制断言＋缺省态零身份
        # 外露机判臂（§4.4 文本级零出现）。先验红在册＝G4PRIORRED 先例形制
        # （换钉先改验红随码转绿）。
        segs = jc.get("segments") or []
        by_role = {s.get("role"): s for s in segs}
        rec("T3a segments rows = declared segment face D/T/V (角色聚合行制)",
            len(segs) == 3 and sorted(by_role) == ["D", "T", "V"],
            "rows=%s" % [s.get("role") for s in segs])
        rec("T3b per-segment key shapes (instances/instances_up/in_flight int + all_open bool)",
            all(isinstance(by_role.get(r, {}).get("instances"), int)
                and isinstance(by_role.get(r, {}).get("instances_up"), int)
                and isinstance(by_role.get(r, {}).get("in_flight"), int)
                and isinstance(by_role.get(r, {}).get("all_open"), bool)
                for r in ("D", "T", "V")),
            "rows=%s" % segs)
        rec("T3c A-side Q1 machine-answer: role==D instances sum == 1 (fixture D)",
            sum(s.get("instances", 0) for s in segs
                if s.get("role") == "D") == 1,
            "rows=%s" % segs)
        rec("T3d 双形不留: top-level in_flight map 退场 + 缺省态 ports 整键不出现",
            "in_flight" not in jc and "ports" not in jc,
            "payload_keys=%s" % sorted(jc.keys()))
        rec("T3e empty window -> per-segment in_flight all 0 (逐段在岗恒等)",
            len(segs) == 3 and all(s.get("in_flight") == 0 for s in segs),
            "in_flight=%s" % [s.get("in_flight") for s in segs])
        rec("T3f queued 缺位如实沿册 (no third state, no invented feed)",
            "queued" not in jc and not any(
                "queued" in s for s in segs),
            "payload_keys=%s" % sorted(jc.keys()))
        bodyc = rc.get("body") or b""
        # rev-MON-PLUGCARD-PORTWORD 随修（TK-MON-PLUGCARD-PORTWORD-20261223-1
        # ＝用户裁 2026-12-23「MMD 后端的 port 显实例端口」＝/comfy/status
        # 出包腿增 port_display 顶层键＝三受管实例端口面值 "1101/2001/3001"
        # 随包直出＝本钉「回包文本级零 vport 身份」判据面对象换代：受管实例
        # 端口自本票起＝申报外露面值（port_display 键＝合法外露位）＝零身份
        # 语义收窄为「申报外露键之外零 vport 字面＋零宿主 url 身份」
        # ＝127.0.0.1/http 字面仍全零命中＝合法改码非弱化＝随修口径同上）。
        # rev-SYMCARDS 再随修（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-4＝
        # 出包腿增逐对象三端口键 dit_port/te_port/vae_port＝同族申报外露
        # 面值＝外露键摘除集随滚四枚；端口面值断言随键面值对表）。
        # 键摘除按面值构造（json.dumps＝ASCII 转义零风险）；面值不合对表
        # ＝不摘除＝原字面照查＝红面如实。
        _expose_pins = {"port_display": "1101/2001/3001",
                        "dit_port": "1101", "te_port": "2001",
                        "vae_port": "3001"}
        _expose_ok = all(jc.get(k) == v for k, v in _expose_pins.items())
        _body_wo_pd = bodyc
        for _k, _v in _expose_pins.items():
            if isinstance(jc.get(_k), str):
                _body_wo_pd = _body_wo_pd.replace(
                    json.dumps(_k).encode()
                    + b": " + json.dumps(jc[_k]).encode(), b"")
        rec("T3g 缺省态回包文本级零 vport 身份 (四申报外露键之外 1101/2001/3001 zero)",
            b"127.0.0.1" not in bodyc and b"http" not in bodyc
            and _expose_ok
            and b"2001" not in _body_wo_pd and b"3001" not in _body_wo_pd
            and b"1101" not in _body_wo_pd,
            "body=%r" % bodyc[:240])

        # rev-EXPVIZ-20261216-2 刀一·申报外露臂钉（ADR-EXPVIZ §四.3/§四.5）＝
        # 样例夹具自造（tests/ 面不落申报本体＝腿仓零触）：真件副本＋
        # status_exposure.expose＝["comfy-A","comfy-nope"]（一枚命中一枚降格）
        # → ports[] 恰含白名单命中行（name/vport/role/open/upstream_up/in_flight
        # 六键＝role 沿夹具申报面值随 TK-UNIGW-EXPWLIST-20261216-1 滚钉）＋降格
        # name 零行＋segments 随臂照在＋装载器降格归因在场。
        decl_real = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                                   encoding="utf-8"))
        decl_exp = json.loads(json.dumps(decl_real))
        decl_exp["status_exposure"] = {"expose": ["comfy-A", "comfy-nope"]}
        fix_decl = os.path.join(TMP, "decl_expose.json")
        with open(fix_decl, "w", encoding="utf-8") as f:
            json.dump(decl_exp, f, ensure_ascii=False)
        import plugin_declaration as pdecl
        _pd_path_prev = pdecl.DECLARATION_PATH
        try:
            rec("T3h validator shape gate accepts status_exposure attachment",
                not pdecl.check_shape(decl_exp),
                "errors=%s" % pdecl.check_shape(decl_exp)[:2])
            rec("T3i exposure face 降格臂＝未命中 name 归因不整拒（fail-open 族）",
                any("comfy-nope" in d for d in pdecl.check_exposure_face(decl_exp))
                and not any("comfy-A" in d
                            for d in pdecl.check_exposure_face(decl_exp)),
                "drifts=%s" % pdecl.check_exposure_face(decl_exp)[:2])
            pdecl.DECLARATION_PATH = fix_decl
            cg._declaration_refresh()
            re_ = call("GET", "/comfy/status")
            je = json.loads((re_.get("body") or b"").decode())
            prows = je.get("ports") or []
            # rev-EXPWIDE 随修（TK-OPS-EXPWIDE-20261220-1 §F-2/F-3）＝行键六键
            # 恰集滚七键恰集（加 engine 后端家族键＝对表身份非连接入口）＋engine
            # 值＝同 name 命中申报 guard_entries[].model 直读断言＝夹具 expose
            # ["comfy-A","comfy-nope"] 形制零动（降格臂语义零动）＝先验红在册
            # ＝开工轮以本断言形制对未施工码跑红（六键读数＝ports=[{name,vport,
            # role,open,upstream_up,in_flight}]）随码转绿
            # rev-GWFACADE 随修（TK-UNIGW-GWFACADE-20261220-1 口径二 §十-3″＝
            # 外露臂行挂 gpu＝宿主在跑＝gpu 随宿主自报在场＝本夹具不打桩＝
            # 七键恰集滚两态免疫（＝gpu 缺位合法／在场即三键形制由 GW4 具名
            # 钉＋T3l _gpu_ok_ 面查＝本格只守恰七键±gpu）＝夹具自造 expose
            # 零触沿 §十-4′＝先验红在册＝开工轮对本断言对未施工码＝无 gpu
            # 面＝恒绿＝红随真宿主装载窗入回执口径）
            rec("T3j expose arm: ports[] 恰含白名单命中行（comfy-A 行＋七键含 role/engine＋engine 对表＋gpu 两态）",
                re_.get("status") == 200 and len(prows) == 1
                and prows[0].get("name") == "comfy-A"
                and prows[0].get("vport") == 1101
                and set(prows[0]) in (
                    {"name", "vport", "role", "engine", "open",
                     "upstream_up", "in_flight"},
                    {"name", "vport", "role", "engine", "open",
                     "upstream_up", "in_flight", "gpu"})
                and prows[0].get("role") == next(
                    (g.get("role") for g in decl_exp.get("guard_entries", [])
                     if isinstance(g, dict)
                     and g.get("name") == prows[0].get("name")), None)
                and prows[0].get("engine") == next(
                    (g.get("model") for g in decl_exp.get("guard_entries", [])
                     if isinstance(g, dict)
                     and g.get("name") == prows[0].get("name")), None),
                "ports=%s" % prows)
            rec("T3k expose arm keeps segments face + 降格 name 零行",
                len(je.get("segments") or []) == 3
                and "comfy-nope" not in (re_.get("body") or b"").decode(),
                "keys=%s" % sorted(je.keys()))
            # rev-EXPWIDE 新增（§F-1/F-2）＝真件装载臂＝真申报面原样指
            # pdecl.DECLARATION_PATH。rev-GWFACADE 随滚（口径一 expose 收敛
            # ["comfy-A"]＝真件装载钉滚单行＝GW1 验收格＝恰一行＋七键基础闭集
            # ＋gpu 对象两态合法＝宿主在跑＝三键形状查／宿主不在＝键缺位＝
            # fail-soft 缺位不猜沿制＝夹具对宿主死活免疫）；
            # finally 沿 _pd_path_prev 先例恢复现场（下方复位缺省态零动）
            _pd_path_real = pdecl.DECLARATION_PATH
            try:
                pdecl.DECLARATION_PATH = os.path.join(
                    PKG, "plugin_declaration.json")
                cg._declaration_refresh()
                rr_ = call("GET", "/comfy/status")
                jr_ = json.loads((rr_.get("body") or b"").decode())
                pr_ = jr_.get("ports") or []
                _gmap = {g.get("name"): g for g in decl_real.get(
                    "guard_entries", []) if isinstance(g, dict)}
                _base7 = {"name", "vport", "role", "engine",
                          "open", "upstream_up", "in_flight"}

                def _gpu_ok_(r_):
                    g_ = r_.get("gpu")
                    if g_ is None:
                        return True                     # 宿主不在＝键缺位合法
                    if not isinstance(g_, dict):
                        return False
                    if set(g_) - {"name", "vram_total_gb", "vram_free_gb"}:
                        return False
                    if not isinstance(g_.get("name"), str) or not g_["name"]:
                        return False
                    vt = g_.get("vram_total_gb")
                    if not (isinstance(vt, (int, float))
                            and not isinstance(vt, bool)):
                        return False
                    vf = g_.get("vram_free_gb")
                    return vf is None or (isinstance(vf, (int, float))
                                          and not isinstance(vf, bool))
                rec("T3l 真件装载 expose 收敛单枚＋ports[] 恰一行七键(+gpu 两态)＋engine 对表 (§F-1/F-2/F-3·GW1)",
                    rr_.get("status") == 200
                    and [r_.get("name") for r_ in pr_] == ["comfy-A"]
                    and all(set(r_) - _base7 in (set(), {"gpu"})
                            for r_ in pr_)
                    and all(_gpu_ok_(r_) for r_ in pr_)
                    and all(r_.get("engine")
                            == (_gmap.get(r_.get("name")) or {}).get("model")
                            for r_ in pr_),
                    "ports=%s" % pr_)
            finally:
                pdecl.DECLARATION_PATH = _pd_path_real
            # rev-GWFACADE 新增（TK-UNIGW-GWFACADE-20261220-1 §F-GW4）＝
            # ComfyUI D 行 gpu 钉＝per-host /system_stats 打桩三键出值／
            # 宿主超时 gpu 缺位行照出／TTL 窗内二次问讯零重探（打桩计数）＝
            # 打桩面＝cg._get 模块级名引用 patch（_sysstat_gpu_snapshot 调用
            # 点＝沿 GS-4/CONDCACHE patch 先例）＝零真宿主零端口监听＝夹具
            # devices[] 自造＝码面零端口字面不破。
            _get_prev = cg._get
            _fx_ss = {"devices": [
                {"name": "cuda:0 FX 4090 : cudaMallocAsync", "type": "cuda",
                 "index": 0, "vram_total": 24 * 2 ** 30,
                 "vram_free": int(21.5 * 2 ** 30),
                 "torch_vram_total": 24 * 2 ** 30,
                 "torch_vram_free": int(21.5 * 2 ** 30)}]}
            try:
                _calls = []

                def _get_stub(url, path, timeout=None):
                    _calls.append((url, path))
                    return _fx_ss

                cg._get = _get_stub
                cg._sysstat_gpu_cache = None
                _gface1 = cg._sysstat_gpu_snapshot(
                    ["http://127.0.0.1:1101"])
                _gface2 = cg._sysstat_gpu_snapshot(
                    ["http://127.0.0.1:1101"])
                rec("GW4b: TTL 窗内二次问讯零重探（打桩计数恰一枚＝逐宿主窗复用含缺位态）",
                    len(_calls) == 1
                    and _gface1 == _gface2
                    and _gface1["http://127.0.0.1:1101"] == {
                        "name": "cuda:0 FX 4090 : cudaMallocAsync",
                        "vram_total_gb": 24.0, "vram_free_gb": 21.5},
                    "calls=%s face=%s" % (_calls, _gface1))
                # GW4a＝真件装载态外露臂行挂 gpu 三键（打桩出值原样对表）
                cg._sysstat_gpu_cache = None
                ra_ = call("GET", "/comfy/status")
                ja_ = json.loads((ra_.get("body") or b"").decode())
                pa_ = {r_.get("name"): r_ for r_ in (ja_.get("ports") or [])}
                rec("GW4a: 外露 D 行挂 gpu 三键＝devices[0] 自报 name 原样＋vram_total/free round(/2**30,1)（§9.3 消歧公式）",
                    ra_.get("status") == 200
                    and pa_.get("comfy-A", {}).get("gpu") == {
                        "name": "cuda:0 FX 4090 : cudaMallocAsync",
                        "vram_total_gb": 24.0, "vram_free_gb": 21.5},
                    "ports=%s" % ja_.get("ports"))
                # GW4c＝宿主超时臂＝_get 抛＝该行 gpu 缺位行照出零扰动
                def _get_boom(url, path, timeout=None):
                    raise OSError("fixture host timeout")

                cg._get = _get_boom
                cg._sysstat_gpu_cache = None
                rb_ = call("GET", "/comfy/status")
                jb_ = json.loads((rb_.get("body") or b"").decode())
                pb_ = {r_.get("name"): r_ for r_ in (jb_.get("ports") or [])}
                rec("GW4c: 宿主超时＝该行 gpu 键缺位行照出（缺位不猜＝fail-soft 零扰动）",
                    rb_.get("status") == 200 and "comfy-A" in pb_
                    and "gpu" not in pb_["comfy-A"]
                    and pb_["comfy-A"].get("vport") == 1101,
                    "ports=%s" % jb_.get("ports"))
            finally:
                cg._get = _get_prev
                cg._sysstat_gpu_cache = None
            # rev-EXPWIDE 新增（§F-3 后半）＝engine 缺位夹具＝comfy-A 条目 model
            # 置 None（形状律允许＝「应缺位 None 或非空字符串」沿册）＝该行 engine
            # 键缺位＝缺位不猜沿制＝其余六键照在零扰动
            decl_nm = json.loads(json.dumps(decl_real))
            for _g in decl_nm.get("guard_entries", []):
                if isinstance(_g, dict) and _g.get("name") == "comfy-A":
                    _g["model"] = None
            fix_nm = os.path.join(TMP, "decl_nomodel.json")
            with open(fix_nm, "w", encoding="utf-8") as f:
                json.dump(decl_nm, f, ensure_ascii=False)
            _pd_path_nm = pdecl.DECLARATION_PATH
            try:
                pdecl.DECLARATION_PATH = fix_nm
                cg._declaration_refresh()
                rn_ = call("GET", "/comfy/status")
                jn_ = json.loads((rn_.get("body") or b"").decode())
                pn_ = {r_.get("name"): r_ for r_ in (jn_.get("ports") or [])}
                # rev-GWFACADE 随修＝engine 缺位臂六键恰集滚两态（gpu 随宿主
                # 自报在位态合法＝与 engine 缺位臂正交＝两态免疫沿 T3j 同注）
                rec("T3m engine 缺位夹具＝model None 行 engine 键缺位（缺位不猜）其余六键照在 (§F-3·gpu 两态)",
                    rn_.get("status") == 200 and "comfy-A" in pn_
                    and "engine" not in pn_["comfy-A"]
                    and set(pn_["comfy-A"]) in (
                        {"name", "vport", "role", "open", "upstream_up",
                         "in_flight"},
                        {"name", "vport", "role", "open", "upstream_up",
                         "in_flight", "gpu"})
                    # rev-GWFACADE 随修（口径一 expose 收敛 ["comfy-A"]＝本
                    # 夹具基于真件副本＝comfy-B 随真件换值退名单外＝其对照臂
                    # （EXPWIDE 三枚全列时代的 engine 对表腿）所钉对象面退场
                    # ＝滚为「降格 name 零行」直证＝合法随滚非弱化＝engine
                    # 对表语义由 T3l 真件装载臂（comfy-A 行 engine==model
                    # 直读）承载零失）
                    and "comfy-B" not in pn_,
                    "ports=%s" % jn_.get("ports"))
            finally:
                pdecl.DECLARATION_PATH = _pd_path_nm
        finally:
            pdecl.DECLARATION_PATH = _pd_path_prev
            cg._declaration_refresh()   # 复位缺省态（后续格对默认申报面判定）

        for label, (m, p) in (("stop", ("POST", "/comfy/stop")),
                              ("switch", ("POST", "/comfy/switch")),
                              ("report", ("GET", "/comfy/report")),
                              ("old-stop", ("POST", "/facade/stop"))):
            r4 = call(m, p, body=b"{}" if m == "POST" else b"")
            e4 = _error_of(r4) or {}
            rec("T4 control face %s -> 404 named route_not_registered" % label,
                r4.get("kind") == "fixed" and r4.get("status") == 404
                and (e4.get("error") or {}).get("code") == "route_not_registered"
                and (e4.get("error") or {}).get("type") == "route_error",
                "status=%s body=%r" % (r4.get("status"),
                                       (r4.get("body") or b"")[:160]))

        # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1 滚新）＝插件闸退役后进程内
        # 零闸语义：无 key GET /comfy/status 直通 handler（在册面 200 具名
        # 出包）＝零 401＝鉴权归内核闸统一承载。
        r5 = call("GET", "/comfy/status", headers={})
        rec("T5 no-key direct-through after plugin key-gate retirement (rev-KEYGATE): "
            "renamed face 200 named payload, zero 401",
            r5.get("status") == 200
            and r5.get("status") != 401
            and b"route_not_registered" not in (r5.get("body") or b""),
            "status=%s" % r5.get("status"))

        # rev-UPLOADROUTE T10 族（TK-UNIGW-UPLOADR-20261216-1）＝上传腿三钉：
        # (a) 网关层不可解析面两式（空体无 CT／json CT）→ 400 具名
        #     missing_multipart_body（shape_error 族沿现码三面＝不猜上游错误形制）；
        # (b) 上游 stub 透传恒等钉＝in-process ThreadingHTTPServer ephemeral 口
        #     （meter_exit/gate_registry/llm_probe 先例形制）收 multipart 回
        #     {"name":"foo.png",…} → 门面回同体＋200＋stub 侧 path/字节/CT(boundary)
        #     恒等直证＝原样字节透传零改写；A_URL 临时对表＝夹具面非断言面
        #     （值流转＝码面零端口字面律不破）；活体全链（真图→name 回填
        #     /comfy/prompt）归主理验收窗（票 §要件二）。
        multipart_ct = "multipart/form-data; boundary=termdomup1234"
        part = (b"--termdomup1234\r\n"
                b'Content-Disposition: form-data; name="image"; '
                b'filename="foo.png"\r\n'
                b"Content-Type: image/png\r\n\r\n"
                + b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
                + b"\r\n--termdomup1234--\r\n")
        stub_seen = {}

        class _UpStub(BaseHTTPRequestHandler):
            def do_POST(self):
                n = int(self.headers.get("Content-Length") or 0)
                stub_seen["path"] = self.path
                stub_seen["ctype"] = self.headers.get("Content-Type")
                stub_seen["body"] = self.rfile.read(n)
                out = json.dumps({"name": "foo.png", "subfolder": "",
                                  "type": "input"}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(out)))
                self.end_headers()
                self.wfile.write(out)

            def log_message(self, *a):
                pass

        upstub = ThreadingHTTPServer(("127.0.0.1", 0), _UpStub)
        threading.Thread(target=upstub.serve_forever, daemon=True).start()
        stub_url = "http://127.0.0.1:%d" % upstub.server_address[1]
        _a_prev = cg.D_URL            # D_URL 临时对表＝夹具面非断言面
        try:
            cg.D_URL = stub_url
            for tag, hdrs, body_u in (
                    ("no-ctype-empty", {"x-api-key": key_raw}, b""),
                    ("json-ctype", {"x-api-key": key_raw,
                                    "Content-Type": "application/json"},
                     b"{}")):
                ru = call("POST", "/comfy/upload/image",
                          headers=hdrs, body=body_u)
                eu = _error_of(ru) or {}
                rec("T10a upload %s face -> 400 named missing_multipart_body" % tag,
                    ru.get("kind") == "fixed" and ru.get("status") == 400
                    and (eu.get("error") or {}).get("code") == "missing_multipart_body"
                    and (eu.get("error") or {}).get("type") == "shape_error",
                    "status=%s body=%r" % (ru.get("status"),
                                           (ru.get("body") or b"")[:160]))
            rb = call("POST", "/comfy/upload/image",
                      headers={"x-api-key": key_raw,
                               "Content-Type": multipart_ct},
                      body=part)
            try:
                decoded_b = json.loads((rb.get("body") or b"").decode())
            except Exception:
                decoded_b = None
            rec("T10b upload passthrough: 200 + stub body verbatim + stub saw path/bytes/CT identity",
                rb.get("kind") == "fixed" and rb.get("status") == 200
                and decoded_b == {"name": "foo.png", "subfolder": "",
                                  "type": "input"}
                and stub_seen.get("path") == "/upload/image"
                and stub_seen.get("body") == part
                and stub_seen.get("ctype") == multipart_ct,
                "status=%s seen=%r body=%r" % (
                    rb.get("status"),
                    {k: (v[:80] if isinstance(v, bytes) else v)
                     for k, v in stub_seen.items()},
                    (rb.get("body") or b"")[:160]))
        finally:
            cg.D_URL = _a_prev
            upstub.shutdown()
            upstub.server_close()

        # rev-TERMDOM 刀二 T-9c＝遮位/对内死注册清算 runtime 直证＝插件自面
        # 七枚旧遮位路 → 404 具名 route_not_registered（注册层 default-deny＝
        # LEGFAC 兜底臂分形制在岗＝现网内核先答零波及归 G-2 内核对拍臂）
        for mp in sorted(CUT2_EXIT):
            r9 = call("GET", mp)
            e9 = _error_of(r9) or {}
            rec("T9c masked dead face %s -> 404 named route_not_registered" % mp,
                r9.get("kind") == "fixed" and r9.get("status") == 404
                and (e9.get("error") or {}).get("code") == "route_not_registered",
                "status=%s body=%r" % (r9.get("status"),
                                       (r9.get("body") or b"")[:120]))
    finally:
        cg.stop_runtime(handle)




def t6_door_leg_strip():
    s = cg._strip_alias_prefix
    rec("T6a strip face (/comfy/queue->/queue, /comfy/status->/status, /comfy->/)",
        s("/comfy/queue") == "/queue" and s("/comfy/status") == "/status"
        and s("/comfy") == "/", "got=%s" % [s("/comfy/queue"), s("/comfy")])
    rec("T6b bare/wrong-prefix paths stay as-is (现腿裸路径客户端对等)",
        s("/queue") == "/queue" and s("/comfyx/queue") == "/comfyx/queue", "")
    rec("T6c _door_path_hit hits via stripped face (native + history subpath)",
        cg._door_path_hit(s("/comfy/queue"))
        and cg._door_path_hit(s("/comfy/history/abc123"))
        and not cg._door_path_hit(s("/comfy/status")), "")

    src = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8-sig").read()
    i0 = src.index("async def door_routing_middleware(")
    body = src[i0:i0 + 1400]
    rec("T6d middleware single-point strip once (门辨腿必改臂静态钉)",
        "_door_path_face(request)" in body and "_strip_alias_prefix" not in body,
        "middleware body must delegate strip once via _door_path_face")
    rec("T6e door forward carries stripped path_qs",
        "return await _door_forward(request, up, path_qs)" in body, "")




def t7_epoch_face():
    # 内核面＝子进程隔离（内核 keyauth 与插件自持 keyauth 同名两副本＝
    # 同进程 sys.modules 必撞名＝两谱系各自独立跑＝沿双谱系分跑口径）
    code = (
        "import sys, time, json, os\n"
        "sys.path.insert(0, os.path.join(%r, 'gateway'))\n"
        "from types import SimpleNamespace\n"
        "import collector_proxy as cp\n"
        "h = SimpleNamespace(cfg={'listen': '127.0.0.1:18181'},\n"
        "    cfg_path=os.path.join(%r, 'no_cfg.json'), gate=None)\n"
        "p = cp._gateway_status_payload(h)\n"
        "ga = p.get('generated_at')\n"
        "print(json.dumps({'ga': ga, 'now': int(time.time()),\n"
        "  'isint': isinstance(ga, int) and not isinstance(ga, bool),\n"
        "  'window': abs(ga - time.time()) < 120}))\n"
        % (ROOT, TMP))
    import subprocess
    r = subprocess.run([sys.executable, "-B", "-c", code],
                       capture_output=True, text=True, timeout=60)
    try:
        got = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        got = {}
    rec("T7a kernel /gateway/status generated_at = int epoch (裁定四落形)",
        got.get("isint") and got.get("window"),
        "rc=%s out=%r err=%r" % (r.returncode, r.stdout[-160:], r.stderr[-160:]))
    src = open(os.path.join(ROOT, "gateway", "collector_proxy.py"),
               encoding="utf-8-sig").read()
    rec("T7b payload leg rolled to int(time.time()) face",
        '"generated_at": int(time.time())' in src, "")
    # rev-TERMDOM 刀二随修钉：刀一此钉所钉对象面（插件 unified-status/native
    # diagnostics 两 generated_at int 面）随裁定五⑤遮位/对内死注册清算退场
    # （消费面零＝内核先答遮位直证 QA 判词 628725ea G-2）＝int 先例面入史面
    # append-only 不回改＝随修为面退场钉：插件现面零 generated_at 字面
    # ＝对外面值 epoch 钉唯一落 kernel T7a（插件面零 regenerated_at 零回潮）
    rec("T7c plugin generated_at faces retired in blade-2 (zero on plugin current face)",
        '"generated_at"' not in open(
            os.path.join(PKG, "split_gateway.py"),
            encoding="utf-8-sig").read(), "")


def main():
    print("routing guard (split of termdom rename guard TK-UNIGW-TERMDOM-20261215-1 blade-1, py=%s)" % sys.version.split()[0])
    t0_router_closure()
    t1_t5_runtime_face()
    t6_door_leg_strip()
    t7_epoch_face()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

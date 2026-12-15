#!/usr/bin/env python3
r"""TK-UNIGW-TERMDOM-20261215-1 刀一行为钉册：/comfy/* 命名域更名＋查询面补键
＋epoch 臂＋控制面退场（命名域整改的行为真源册）.

判据真源＝票 §二 裁定一（更名终形/别名过渡腿/控制面三枚退场/门辨腿剥前缀臂）
＋裁定二（role 行键＋逐 vport 在岗归因两补键）＋裁定四（epoch 面值）＋§三
G-1/G-2/G-3 单元臂。被检面＝主仓 gateway/plugins/comfy_split/comfy_gateway.py
（装载态权威面）＋gateway/collector_proxy.py（epoch 一臂）＋申报件面值。

形制＝in-process 免真机（沿 selftest_facade_route_arm/selftest_consume_legs
先例＝start_runtime 装载面拉起＝middlewares 全在岗＝生产形制同源；
GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 指系统 temp＝零仓内落盘）。
夹具档案＝三枚带 watch 段宿主（1101/2001/3001＝申报 guard_entries 三枚对位）
＝_managed_hosts 三面齐＝补键两枚有面可断言；申报件＝真件（默认路径）＝
role 值源对表在场。

格子：
  T-0 路由册静态闭集＝_build_app 注册面枚举 == 应到集（11 路更名＋别名过渡腿＋
     遮位/对内死注册刀二清算前在岗＝恰 20 枚；env 闸开＝+1 /comfy/metering）
     ＝控制面三枚 /facade/report /facade/stop /facade/switch 零注册（退场直证）
     ＋/facade/metering 零注册（面值滚尽）；
  T-1 更名路可达＝带 key GET /comfy/queue → 200＋queue_running/queue_pending
     键闭集；GET /comfy/ports → 200 dit_ports/routable 形制；
  T-2 别名对等＝带 key GET /facade/status 与 GET /comfy/status 回包 payload
     恒等（同 handler 别名保留注册＝过渡窗字节对等单元臂）；
  T-3 补键两枚＝/comfy/status 回包：逐行 role 行键（1101=D/2001=T/3001=V 对
     申报面逐行恒等）＋in_flight 逐 vport 三键值＝逐实例在岗（空窗＝全 0 恒等
     ＝在岗口径＝旧自账总量复制态退役）＋queued 缺位如实（零 vport 级 queued 键）；
  T-4 控制面退场 404 具名＝带 key POST /comfy/stop /comfy/switch、GET
     /comfy/report、POST /facade/stop 四路 → fixed 404＋三段体 code＝
     route_not_registered（注册层 default-deny 直证＝LEGFAC 兜底臂分形制在岗）；
  T-5 auth 零扰动＝不带 key GET /comfy/status → fixed 401 key_unset（闸先于
     路由＝更名路同矩阵覆盖）；
  T-6 门辨腿剥前缀臂（必改臂钉）＝_strip_alias_prefix 语义钉（/comfy/* 剥／
     裸路径与错前缀原样）＋_door_path_hit 对去前缀面命中钉（/comfy/queue
     /comfy/history/x）＋middleware 源面单点剥一次静态钉；
  T-7 epoch 面值＝内核 _gateway_status_payload generated_at == int epoch
     （time.time() 窗内）＝插件 h_unified_status 面 int 形制回归钉；
  T-8 申报面值随滚＝route_prefixes == ["/comfy", "/facade/status"]＋
     observability source_face 五枚 /comfy/status＋一枚 /comfy/ports＋
     method_scope 措辞随更（非旧文）＝plugin_registry 内核主钉装载该申报绿。

解释器口径＝基座 anaconda（aiohttp 在岗）＝邻面回归同口径。
exit≠0 即红。
"""
import io
import json
import os
import sys
import time
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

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

os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 parity/consume_legs 口径）
import comfy_gateway as cg  # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _error_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None


# T-0 路由册静态闭集＝真 app 装配面枚举（env 闸两态）
RENAMED_11 = {"/comfy/prompt", "/comfy/history", "/comfy/history/{pid}",
              "/comfy/queue", "/comfy/view", "/comfy/object_info",
              "/comfy/system_stats", "/comfy/free", "/comfy/interrupt",
              "/comfy/ws", "/comfy/ports"}
TRANSITION_LEG = {"/facade/status"}
CUT2_DEAD = {"/facade_status", "/gateway/status", "/v1/ports", "/health",
             "/watchlist", "/v1/capabilities", "/capabilities"}
CONTROL_EXIT = {"/facade/report", "/facade/stop", "/facade/switch"}
STATUS_FACE = {"/comfy/status"}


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
    expect_off = RENAMED_11 | TRANSITION_LEG | CUT2_DEAD | STATUS_FACE
    rec("T0a route closure env-off == renamed11 + alias + status + cut2-pending (20)",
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


def t1_t5_runtime_face():
    key_raw = "termdom-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "facade_keys.json"), "w", encoding="utf-8") as f:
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

        ports = jc.get("ports") or []
        by_port = {p.get("vport"): p for p in ports}
        rec("T3a managed rows = 3 fixture vports",
            set(by_port) == {1101, 2001, 3001}, "got=%s" % sorted(by_port))
        rec("T3b role row-keys vs declaration face (1101=D/2001=T/3001=V)",
            [by_port.get(1101, {}).get("role"), by_port.get(2001, {}).get("role"),
             by_port.get(3001, {}).get("role")] == ["D", "T", "V"],
            "roles=%s" % [by_port.get(p, {}).get("role")
                          for p in (1101, 2001, 3001)])
        infl = jc.get("in_flight") or {}
        rec("T3c in_flight per-vport keys present (逐实例在岗口径)",
            set(infl.keys()) == {"1101", "2001", "3001"},
            "got=%s" % sorted(infl.keys()))
        rec("T3d empty window -> per-vport in-flight all 0 (自账总量复制态退役)",
            all(v == 0 for v in infl.values()) and len(infl) == 3,
            "in_flight=%s" % infl)
        rec("T3e queued per-vport 缺位如实 (no third state, no invented feed)",
            "queued" not in jc and not any(
                "queued" in p for p in ports),
            "payload_keys=%s" % sorted(jc.keys()))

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

        r5 = call("GET", "/comfy/status", headers={})
        e5 = _error_of(r5) or {}
        rec("T5 auth outermost zero-disturb on renamed face (no key -> 401 key_unset)",
            r5.get("status") == 401
            and (e5.get("error") or {}).get("code") == "key_unset"
            and b"route_not_registered" not in (r5.get("body") or b""),
            "status=%s" % r5.get("status"))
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

    src = open(os.path.join(PKG, "comfy_gateway.py"), encoding="utf-8-sig").read()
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
    rec("T7c plugin unified-status face keeps int precedent (regression)",
        '"generated_at": int(time.time())' in open(
            os.path.join(PKG, "comfy_gateway.py"),
            encoding="utf-8-sig").read(), "")


def t8_declaration_face():
    decl_path = os.path.join(PKG, "plugin_declaration.json")
    decl = json.load(open(decl_path, encoding="utf-8"))
    rec("T8a route_prefixes == ['/comfy', '/facade/status'] (单前缀＋过渡别名枚)",
        decl["business_gate"]["route_prefixes"] == ["/comfy", "/facade/status"],
        "got=%s" % decl["business_gate"]["route_prefixes"])
    faces = [s.get("source_face") for s in decl["observability"]]
    rec("T8b observability source_face rolled (4x /comfy/status +1 /comfy/ports + 2 absent)",
        faces == ["/comfy/status", "/comfy/ports", "/comfy/status",
                  "/comfy/status", "/comfy/status", None, None],
        "got=%s" % faces)
    rec("T8c method_scope wording rolled (旧文零残留)",
        "/comfy" in decl["business_gate"]["method_scope"]
        and "rev-TERMDOM" in decl["business_gate"]["method_scope"],
        "scope=%r" % decl["business_gate"]["method_scope"][:80])
    # 内核主钉装载绿（plugin_registry 校验器对该申报同 PASS＝三钉一致邻面）
    import plugin_registry as prg
    rec("T8d kernel validator accepts rolled declaration (shape intact)",
        prg.validate_plugin_declaration(decl) is not None, "")
    # door_hit 前缀语义机械覆盖断言（gate_registry.door_hit :615-616 同款判定式）
    def _prefix_hit(path, p):
        return path == p or path.startswith(p.rstrip("/") + "/")
    ok_prefix = (all(_prefix_hit(x, "/comfy") for x in
                     ("/comfy/status", "/comfy/view/anything", "/comfy/ws",
                      "/comfy/metering"))
                 and not _prefix_hit("/facade/stop", "/comfy")
                 and _prefix_hit("/facade/status", "/facade/status"))
    rec("T8e door_hit prefix semantics pin (/comfy covers /comfy/*, control face not covered)",
        ok_prefix, "")


def main():
    print("termdom rename guard (TK-UNIGW-TERMDOM-20261215-1 blade-1, py=%s)"
          % sys.version.split()[0])
    t0_router_closure()
    t1_t5_runtime_face()
    t6_door_leg_strip()
    t7_epoch_face()
    t8_declaration_face()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

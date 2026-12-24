#!/usr/bin/env python3
r"""TK-UNIGW-LEGFAC-20261215-1 行为钉册：门面 runtime 兜底臂分形制（R-2）.

判据真源＝票 §二 裁定二＋§三 G-3（新行为钉＝/view/<pid>→404 具名＋HTTPException
分臂单元钉＋502 臂回归邻面）。被检面＝gateway/plugins/comfy_split/
split_gateway.py 的 handle_request 异常面（主仓副本＝装载态权威面）。

形制＝in-process 免真机（沿 selftest_consume_legs/selftest_llm_probe 先例＝
start_runtime 装载面拉起＝runner.setup 后 middlewares 在岗＝生产形制同源＋
GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 全指系统 temp＝零仓内落盘沿 P3/SCRATCH
纪律）。key 册＝temp work 面 fixture（rev-KEYGATE 后插件侧零闸＝夹具 key 册
写面保留无害＝带 key/不带 key 两臂都在册＝无 key 臂语义随闸退役滚新）。

格子：
  F-0 静态臂形制钉＝handle_request 源面 `except web.HTTPException` 在
     `except Exception` 之前＋502 臂三段体具名面值（runtime_handler_failed）
     字面在场＝分形制非替换；
  F-1 route-miss→404 具名＝带 key GET /view/<pid>（非在册路径形制）→
     kind fixed＋status 404＋error 三段体 code=route_not_registered＋
     message/type 面值对钉＋响应体零 "runtime_handler_failed" 字样；
  F-2 真异常→502 具名（502 臂零退让回归）＝mock _runtime_fixed_async 抛
     RuntimeError（非 HTTPException）→仍 kind fixed＋status 502＋
     code=runtime_handler_failed＋永不 raise；
  F-3 405 族→405 具名＝带 key POST /history（在册径错 method）→fixed 405＋
     code=http_error_405（闭集第二值＝exc.status 透传归因）；
  F-4 auth 零扰动 rev-KEYGATE 滚新＝不带 key GET /view/<pid> → 插件闸退役
     零闸语义＝路由面兜底臂照旧 route-miss 404 具名（零 401＝鉴权归内核闸）；
  F-5 print 行两臂同规格＝F-1 窗 stdout 含具名 route error 行＋F-2 窗
     stdout 含具名 runtime handler failed 行（控制台可见面＝WINCONSOLE
     停写现状下本册进程内直证）。

解释器口径＝基座 anaconda（aiohttp 3.8.5）＋GPY（aiohttp 3.13.3＝门面 L2
服务腿谱系）双跑＝两谱系 route-miss 本征返回 HTTPNotFound 同语义（开票轮
现跑直证在册）。

exit≠0 即红。
"""
import io
import json
import os
import sys
import threading
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

# Bash sessions carry HTTP_PROXY（假 502 应答面）＝生产进程无＝本跑同样剥除
# （selftest_proxy/consume_legs harness 先例）。
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="legfac_route_arm_")
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = os.path.join(TMP, "no_such_profile.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸＝fallback shape 回落面在岗）

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _error_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None


def f0_static_arm_shape():
    src = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8-sig").read()
    i0 = src.index("def handle_request(")
    i1 = src.index("def main(", i0)
    body = src[i0:i1]
    he = body.find("except web.HTTPException as")
    ex = body.find("except Exception as exc:")
    rec("F0 HTTPException arm precedes Exception arm",
        0 <= he < ex, "he=%s ex=%s" % (he, ex))
    rec("F0 502 arm named body literal intact (runtime_handler_failed)",
        '"code": "runtime_handler_failed"' in body, "")
    rec("F0 404 closed-set code literals present",
        "route_not_registered" in body and "http_error_" in body, "")


def f1_f3_f4_runtime_face():
    """start_runtime 生产装载面＝F-1 route-miss／F-3 405 族／F-4 auth 零扰动."""
    key_raw = "legfac-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    # rev-TERMDOM 刀二＝key 台账族更名随修（keys_path() 单点滚 gateway_keys.json
    # ＝fixture 落点名同滚＝TK-UNIGW-TERMDOM-20261215-1 顺位二＝沿 F3 夹具随修口径）
    with open(os.path.join(TMP, "gateway_keys.json"), "w", encoding="utf-8") as f:
        json.dump({fp: "legfac-fixture"}, f)

    handle = cg.start_runtime(cfg={})
    try:
        buf1 = io.StringIO()
        with contextlib.redirect_stdout(buf1):
            r1 = cg.handle_request({
                "method": "GET",
                "path": "/view/cec5798ee1564c489a7db59f285d9df8",
                "headers": {"x-api-key": key_raw},
                "body": b""})
        rec("F1 route-miss fixed kind+404",
            r1.get("kind") == "fixed" and r1.get("status") == 404,
            "resp=%r" % {k: r1.get(k) for k in ("kind", "status")})
        e1 = _error_of(r1)
        rec("F1 404 three-part named body (route_not_registered)",
            e1 is not None
            and e1["error"]["code"] == "route_not_registered"
            and e1["error"]["message"] == "route not registered"
            and e1["error"]["type"] == "route_error",
            "body=%r" % (r1.get("body") or b"")[:200])
        rec("F1 zero runtime_handler_failed字样 in 404 face",
            b"runtime_handler_failed" not in (r1.get("body") or b""), "")
        rec("F5a route arm print line named (same spec as 502 arm)",
            # rev-TERMDOM 刀二随修钉＝print 前缀族清算 [facade]→[gateway]
            # （TK-UNIGW-TERMDOM-20261215-1 顺位二载荷＝本票合法改码面值滚
            # ＝钉值随滚新前缀＝沿 F3 夹具随修口径）
            "[gateway] runtime route error" in buf1.getvalue()
            and "route_not_registered" in buf1.getvalue(),
            "stdout=%r" % buf1.getvalue()[:200])
        # 归因规范（docs/observability-attribution.md §2，2026-12-23）＝归因行
        # 必带统一来源序：method+path+ip（内核透传 client_ip；夹具直调
        # handle_request 无内核透传＝ip=- 缺位律）+ key 指纹（永不落明文）
        _fp = cg._keyauth.fp_of(key_raw)
        rec("F5c attribution norm: route line carries source (method+path+ip+fp)",
            ("source=GET /view/cec5798ee1564c489a7db59f285d9df8 ip=-"
             " fp=%s" % _fp) in buf1.getvalue(),
            "stdout=%r" % buf1.getvalue()[:300])
        # 内核透传面：req 带 client_ip 时 source 带真实 ip（与账本行 ip 同口径）
        buf_ip = io.StringIO()
        with contextlib.redirect_stdout(buf_ip):
            cg.handle_request({
                "method": "GET",
                "path": "/view/cec5798ee1564c489a7db59f285d9df8",
                "headers": {"x-api-key": key_raw},
                "body": b"", "client_ip": "192.168.31.230"})
        rec("F5c attribution norm: client_ip passthrough lands in source ip=",
            "source=GET /view/cec5798ee1564c489a7db59f285d9df8 "
            "ip=192.168.31.230 fp=%s" % _fp in buf_ip.getvalue(),
            "stdout=%r" % buf_ip.getvalue()[:300])
        rec("F5c attribution norm: raw key never lands on the print line",
            key_raw not in buf1.getvalue(), "stdout=%r" % buf1.getvalue()[:200])

        # rev-TERMDOM 随修（TK-UNIGW-TERMDOM-20261215-1 刀一）＝405 族夹具径
        # 随命名域滚：旧裸径 /history 已退注册（＝route-miss 404 现值如实），
        # 405 判定面取更名后在册径 /comfy/history（GET 在册＝POST 错 method
        # ＝405 臂语义腿本体零改＝http_error_<status> 闭集第二值钉保持）
        r4 = cg.handle_request({
            "method": "POST", "path": "/comfy/history",
            "headers": {"x-api-key": key_raw}, "body": b"{}"})
        rec("F3 405-family HTTPException -> 405 named (http_error_405)",
            r4.get("kind") == "fixed" and r4.get("status") == 405
            and (_error_of(r4) or {}).get("error", {}).get("code")
            == "http_error_405",
            "status=%s body=%r" % (r4.get("status"),
                                   (r4.get("body") or b"")[:200]))

        # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1 滚新）＝插件闸退役后进程内
        # 零闸语义：无 key GET /view/<pid> 不再 401＝路由面兜底臂照旧（/view
        # 裸径非在册注册面＝route-miss 404 具名）＝零 401＝鉴权归内核闸。
        buf5 = io.StringIO()
        with contextlib.redirect_stdout(buf5):
            r5 = cg.handle_request({
                "method": "GET", "path": "/view/cec5798ee1564c489a7db59f285d9df8",
                "headers": {}, "body": b""})
        e5 = _error_of(r5)
        rec("F4 no-key direct-through after plugin key-gate retirement (rev-KEYGATE): "
            "route-miss 404 named, zero 401",
            r5.get("kind") == "fixed" and r5.get("status") == 404
            and (e5 or {}).get("error", {}).get("code") == "route_not_registered"
            and r5.get("status") != 401,
            "status=%s body=%r" % (r5.get("status"),
                                   (r5.get("body") or b"")[:200]))
        rec("F4 404 face zero runtime_handler_failed code",
            b"runtime_handler_failed" not in (r5.get("body") or b""), "")
        # 归因规范节流律：F1 已打过同键（tag+msg+source 除 fp/xff 外同面，
        # F4 无 key 故 source 异键——不判节流；改判 F1 窗内恰一行）
        rec("F5c throttle: F1 window prints the route line exactly once",
            buf1.getvalue().count("[gateway] runtime route error") == 1,
            "count=%d stdout=%r" % (
                buf1.getvalue().count("[gateway] runtime route error"),
                buf1.getvalue()[:200]))
    finally:
        cg.stop_runtime(handle)


def f2_502_arm_regression():
    """真异常（非 HTTPException）→502 具名零退让＝mock _runtime_fixed_async."""
    import asyncio

    loop = asyncio.new_event_loop()

    def _boot():
        asyncio.set_event_loop(loop)
        loop.run_forever()

    th = threading.Thread(target=_boot, name="fixture-loop", daemon=True)
    th.start()

    orig = cg._runtime_fixed_async

    async def _boom(req):
        raise RuntimeError("fixture-boom-non-httpexception")

    cg._runtime_fixed_async = _boom
    cg.LOOP = loop
    try:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r2 = cg.handle_request({
                "method": "GET", "path": "/history",
                "headers": {"x-api-key": "whatever"}, "body": b""})
        e2 = _error_of(r2)
        rec("F2 non-HTTPException -> 502 named (arm zero-retreat)",
            r2.get("kind") == "fixed" and r2.get("status") == 502
            and e2 is not None
            and e2["error"]["code"] == "runtime_handler_failed"
            and e2["error"]["type"] == "runtime_error",
            "status=%s body=%r" % (r2.get("status"),
                                   (r2.get("body") or b"")[:200]))
        rec("F5b 502 arm print line kept (named print-on-call)",
            # rev-TERMDOM 刀二随修钉＝print 前缀族清算 [facade]→[gateway]
            # （同上随修口径＝钉值随滚新前缀）
            "[gateway] runtime handler failed: RuntimeError"
            in buf.getvalue(), "stdout=%r" % buf.getvalue()[:200])
    finally:
        cg._runtime_fixed_async = orig
        loop.call_soon_threadsafe(loop.stop)
        th.join(timeout=10)
        loop.close()


def main():
    print("facade route-arm guard (TK-UNIGW-LEGFAC-20261215-1, "
          "aiohttp=%s py=%s)" % (_aiohttp_version(), sys.version.split()[0]))
    f0_static_arm_shape()
    f1_f3_f4_runtime_face()
    f2_502_arm_regression()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


def _aiohttp_version():
    import aiohttp
    return aiohttp.__version__


if __name__ == "__main__":
    sys.exit(main())

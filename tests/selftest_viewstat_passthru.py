#!/usr/bin/env python3
r"""TK-OPS-VIEWSTAT-20261220-1 先验红随码钉册：h_view 上游 status verbatim 透传.

判据真源＝票 §三 F-1（夹具级三态＝假上游 200+body／404+0B／403+富体 →
门面逐态 status 恒等直证）＋§二 载荷射程闭集（status 一枚；content_type
回退腿零动＝如实保留注记；其余腿零动）。

被检面＝gateway/plugins/comfy_split/split_gateway.py `h_view` 响应构造。
先验红口径＝开工轮对未施工码直跑＝V-1b（404+0B）／V-1c（403+富体）两格
必红（现码 `web.Response(body=...)` 未带 status＝上游缺席出门面成
200+空体＝缺席伪装成功＝A 侧采回腿误判源）；V-1a（200 格）与 V-2/V-3
（content_type 回退腿／body verbatim 腿）两窗恒绿＝载荷只补 status 一枚、
既有腿零改的净面直证。

形制＝in-process 免真机免网络（沿 selftest_facade_route_arm/selftest_llm_probe
先例＝GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 全指系统 temp＝零仓内落盘沿
P3/SCRATCH 纪律）＝h_view 直调＋`request.app["sess"]` 具名假上游桩（三态
逐一换桩）。上游基址夹具值＝零端口字面（沿 F-4 码面纪律＝夹具面同样不带
端口数字）。

格子：
  V-1a 200+body → 门面 status 恒等 200＋body 逐字节恒等；
  V-1b 404+0B → 门面 status 恒等 404（先验红格①＝未施工码现值 200）；
  V-1c 403+富体 → 门面 status 恒等 403（先验红格②）＋富体逐字节恒等；
  V-2 content_type 回退腿零动＝上游 content_type 空串 → 门面 "image/png"
     （回退面值沿现码＝如实保留）；上游带 ct → verbatim；
  V-3 query 串直转腿零动＝假上游收址恒等 T_URL+/view?<原 query_string>；
  V-4 邻面零触＝h_upload 既有 status=r.status 对照先例源面在场＋
     /comfy/view 路由注册面值零动。

exit≠0 即红。
"""
import asyncio
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

# Bash sessions carry HTTP_PROXY（假应答面）＝生产进程无＝本跑同样剥除
# （selftest_proxy/facade_route_arm harness 先例）。
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="viewstat_passthru_")
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = os.path.join(TMP, "no_such_profile.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

RESULTS = []

# 夹具上游基址＝零端口字面（F-4 码面纪律同面对夹具面）
FIXTURE_UPSTREAM = "http://fixture-view-upstream"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


class _FakeResp:
    """假上游 /view 应答＝status/body/content_type 三面可置."""

    def __init__(self, status, body, ct):
        self.status = status
        self._body = body
        self.content_type = ct

    async def read(self):
        return self._body


class _FakeGetCtx:
    def __init__(self, resp):
        self._resp = resp

    async def __aenter__(self):
        return self._resp

    async def __aexit__(self, *exc):
        return False


class _FakeSess:
    def __init__(self, resp):
        self._resp = resp
        self.urls = []

    def get(self, url):
        self.urls.append(url)
        return _FakeGetCtx(self._resp)


class _FakeReq:
    def __init__(self, sess, query_string):
        self.app = {"sess": sess}
        self.query_string = query_string


def _call_view(status, body, ct, query="filename=absent.png&type=output"):
    sess = _FakeSess(_FakeResp(status, body, ct))
    req = _FakeReq(sess, query)
    resp = asyncio.get_event_loop_policy().new_event_loop().run_until_complete(
        cg.h_view(req))
    return resp, sess


def v1_three_state_status_identity():
    """F-1 夹具级三态＝门面 status 恒等直证（V-1b/V-1c 先验红格）."""
    orig_b = cg.T_URL
    cg.T_URL = FIXTURE_UPSTREAM
    try:
        # V-1a 200+body
        r, _ = _call_view(200, b"\x89PNG-fixture-bytes", "image/png")
        rec("V1a upstream 200+body -> facade status 200",
            r.status == 200, "got=%s" % r.status)
        rec("V1a body verbatim (200 格)",
            r.body == b"\x89PNG-fixture-bytes", "body=%r" % (r.body or b"")[:64])

        # V-1b 404+0B＝先验红格①（未施工码现值 200+空体＝缺席伪装成功）
        r, _ = _call_view(404, b"", "")
        rec("V1b upstream 404+0B -> facade status 404 (prior-red #1)",
            r.status == 404, "got=%s body=%r" % (r.status, (r.body or b"")[:64]))

        # V-1c 403+富体＝先验红格②（富体面＝status 丢失同型伪装）
        rich = json.dumps({"error": "fixture-forbidden"}).encode("utf-8")
        r, _ = _call_view(403, rich, "application/json")
        rec("V1c upstream 403+rich-body -> facade status 403 (prior-red #2)",
            r.status == 403, "got=%s" % r.status)
        rec("V1c rich body verbatim (403 格)",
            r.body == rich, "body=%r" % (r.body or b"")[:64])
    finally:
        cg.T_URL = orig_b


def v2_content_type_legs_zero_touch():
    """F-2 content_type 腿零动＝回退面值沿现码＋带 ct verbatim."""
    orig_b = cg.T_URL
    cg.T_URL = FIXTURE_UPSTREAM
    try:
        r, _ = _call_view(200, b"x", "")
        rec("V2a upstream empty content_type -> fallback image/png (现码沿册)",
            r.content_type == "image/png", "got=%r" % r.content_type)
        r, _ = _call_view(200, b"x", "image/jpeg")
        rec("V2b upstream content_type verbatim",
            r.content_type == "image/jpeg", "got=%r" % r.content_type)
    finally:
        cg.T_URL = orig_b


def v3_query_passthru_zero_touch():
    """F-3 query 串直转腿零动＝收址恒等."""
    orig_b = cg.T_URL
    cg.T_URL = FIXTURE_UPSTREAM
    try:
        q = "filename=abc%20one.png&type=output&subfolder=s"
        r, sess = _call_view(200, b"ok", "image/png", query=q)
        rec("V3 query_string verbatim -> upstream /view?<q>",
            sess.urls == [FIXTURE_UPSTREAM + "/view?" + q],
            "urls=%r" % sess.urls)
    finally:
        cg.T_URL = orig_b


def v4_neighbor_zero_touch():
    """F-3 邻面＝h_upload 对照先例源面在场＋/comfy/view 路由册面值零动."""
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    i0 = src.index("async def h_upload(")
    body = src[i0:src.index("async def h_object_info(", i0)]
    rec("V4a h_upload 对照先例 status=r.status 在场（邻面零触）",
        "status=r.status" in body, "h_upload body=%r" % body[:120])
    rec("V4b /comfy/view 路由注册面值零动",
        '"/view"' in src or "/comfy/view" in src, "")
    i1 = src.index("async def h_view(")
    view_body = src[i1:src.index("async def h_upload(", i1)]
    rec("V4c h_view 函数体射程＝仅响应构造差异（body/content_type 两腿在场）",
        "body=body" in view_body and "content_type=r.content_type" in view_body,
        "view_body=%r" % view_body[:200])


def main():
    print("viewstat passthru guard (TK-OPS-VIEWSTAT-20261220-1, py=%s)"
          % sys.version.split()[0])
    v1_three_state_status_identity()
    v2_content_type_legs_zero_touch()
    v3_query_passthru_zero_touch()
    v4_neighbor_zero_touch()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

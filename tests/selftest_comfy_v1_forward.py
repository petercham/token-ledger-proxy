#!/usr/bin/env python3
r"""TK-FEAT-COMFY-V1-FORWARD-20270101-1 施工票验收 A-3 自测册：
8080 /comfy/v1/* 能力面转发腿 h_v1_forward 行为钉（FakeUpstream 夹具，
不起真进程、不起真上游）。

判据真源＝设计件 .collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md
§六.1 A-3：路径剥前缀（{id} 参数原样）、body 零改写（[Verse]/[Chorus]
lyrics 逐字到达上游）、头只收 Content-Type（Authorization/x-api-key
不转发）、status 透传（200/404/500 原样）+ 上游不可达 502 具名
upstream_unreachable 三段体、query 原样。

形制＝in-process 免真机免网络（沿 selftest_viewstat_passthru 先例：
h_v1_forward 直调 + request.app["sess"] 假上游桩，记录收到的
method/url/data/headers 以断言转发面；D_URL 临时对表夹具基址、
跑后复原）。上游基址夹具值零端口字面。

格子：
  F-1 路径剥前缀：POST /comfy/v1/audio/music → 上游 /v1/audio/music；
      GET /comfy/v1/audio/tasks/{id} 参数原样；GET /comfy/v1/models
      与 /comfy/v1/models/{model_id} 同律。
  F-2 body 零改写：含 [Verse]/[Chorus] 的 lyrics 提交体逐字节到达
      FakeUpstream（data 恒等）。
  F-3 头白名单：上游只收到 Content-Type；Authorization / x-api-key
      均不转发。
  F-4 status 透传：上游 200/404/500 原样回传 + body verbatim；
      content_type verbatim。
  F-5 上游不可达：FakeUpstream 抛连接异常 → 502 三段体
      code=upstream_unreachable / type=upstream_error。
  F-6 query 原样：/comfy/v1/models?x=1 → 上游带 ?x=1；GET 无 body
      时 data=None（can_read_body=False）。

exit≠0 即红。
"""
import asyncio
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="comfy_v1_forward_")
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = os.path.join(TMP, "no_such_profile.json")
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, PKG)
import split_gateway as cg  # noqa: E402  （import-safe＝main() 有闸）

RESULTS = []

# 夹具上游基址＝零端口字面（码面禁硬编码端口字面纪律同面对夹具面）
FIXTURE_UPSTREAM = "http://fixture-v1-forward-upstream"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


class _FakeResp:
    """假上游应答＝status/body/content_type 三面可置."""

    def __init__(self, status, body, ct):
        self.status = status
        self._body = body
        self.content_type = ct

    async def read(self):
        return self._body


class _FakeReqCtx:
    def __init__(self, resp):
        self._resp = resp

    async def __aenter__(self):
        return self._resp

    async def __aexit__(self, *exc):
        return False


class _FakeSess:
    """假上游会话：request() 记录全部转发面参数并回置备应答；
    raise_on_request=True 时抛连接异常模拟上游不可达."""

    def __init__(self, resp=None, raise_on_request=False):
        self._resp = resp
        self.raise_on_request = raise_on_request
        self.calls = []

    def request(self, method, url, data=None, headers=None,
                allow_redirects=True):
        self.calls.append({
            "method": method, "url": url, "data": data,
            "headers": dict(headers or {}),
            "allow_redirects": allow_redirects,
        })
        if self.raise_on_request:
            raise ConnectionError("fixture upstream unreachable")
        return _FakeReqCtx(self._resp)


class _FakeReq:
    def __init__(self, sess, method, path, query_string="", headers=None,
                 body=None):
        self.app = {"sess": sess}
        self.method = method
        self.path = path
        self.query_string = query_string
        self.headers = headers or {}
        self._body = body
        self.can_read_body = body is not None

    async def read(self):
        return self._body


def _call(sess, method, path, query_string="", headers=None, body=None):
    req = _FakeReq(sess, method, path, query_string, headers, body)
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(cg.h_v1_forward(req))
    finally:
        loop.close()


def _with_fixture_upstream(fn):
    orig = cg.D_URL
    cg.D_URL = FIXTURE_UPSTREAM
    try:
        fn()
    finally:
        cg.D_URL = orig


def f1_path_strip_prefix():
    """路径剥 /comfy 前缀一次，{id}/{model_id} 参数原样."""
    def _body():
        cases = [
            ("POST", "/comfy/v1/audio/music", "/v1/audio/music"),
            ("GET", "/comfy/v1/audio/tasks/task-abc-123",
             "/v1/audio/tasks/task-abc-123"),
            ("GET", "/comfy/v1/models", "/v1/models"),
            ("GET", "/comfy/v1/models/yue2-cover", "/v1/models/yue2-cover"),
        ]
        for method, path, want in cases:
            sess = _FakeSess(_FakeResp(200, b"{}", "application/json"))
            _call(sess, method, path,
                  body=b"{}" if method == "POST" else None)
            got = sess.calls[0] if sess.calls else {}
            rec("F1 %s %s -> upstream %s" % (method, path, want),
                got.get("method") == method
                and got.get("url") == FIXTURE_UPSTREAM + want,
                "call=%r" % (got,))
    _with_fixture_upstream(_body)


def f2_body_zero_rewrite():
    """body 零改写：含 [Verse]/[Chorus] 的 lyrics 逐字节到达上游."""
    def _body():
        payload = json.dumps({
            "model": "yue2-cover",
            "lyrics": "[Verse]\nfirst line\n[Chorus]\nsecond line",
            "background": "pending",
            "seed": 42,
        }).encode("utf-8")
        sess = _FakeSess(_FakeResp(200, b'{"id":"t1","status":"pending"}',
                                   "application/json"))
        _call(sess, "POST", "/comfy/v1/audio/music",
              headers={"Content-Type": "application/json"}, body=payload)
        got = sess.calls[0] if sess.calls else {}
        rec("F2 body verbatim (lyrics [Verse]/[Chorus] byte-identical)",
            got.get("data") == payload, "data=%r" % (got.get("data"),)[:200])
    _with_fixture_upstream(_body)


def f3_header_whitelist():
    """头只转发 Content-Type；Authorization / x-api-key 不转发."""
    def _body():
        sess = _FakeSess(_FakeResp(200, b"{}", "application/json"))
        _call(sess, "POST", "/comfy/v1/audio/music",
              headers={
                  "Content-Type": "application/json",
                  "Authorization": "Bearer fixture-secret",
                  "x-api-key": "fixture-key",
                  "X-Custom-Header": "nope",
              }, body=b"{}")
        hdrs = sess.calls[0]["headers"] if sess.calls else {}
        rec("F3 only Content-Type forwarded",
            hdrs == {"Content-Type": "application/json"},
            "headers=%r" % (hdrs,))
    _with_fixture_upstream(_body)


def f4_status_passthru():
    """status/body/content_type verbatim：200/404/500 原样回传."""
    def _body():
        for status, body in [
                (200, b'{"id":"t1","status":"pending"}'),
                (404, b'{"error":{"code":"task_not_found"}}'),
                (500, b'{"error":"fixture boom"}')]:
            sess = _FakeSess(_FakeResp(status, body, "application/json"))
            r = _call(sess, "GET", "/comfy/v1/audio/tasks/t1")
            rec("F4 upstream %d -> facade status %d + body verbatim"
                % (status, status),
                r.status == status and r.body == body
                and r.content_type == "application/json",
                "status=%s body=%r ct=%r" % (r.status, r.body, r.content_type))
    _with_fixture_upstream(_body)


def f5_upstream_unreachable():
    """上游不可达 → 502 具名 upstream_unreachable 三段体."""
    def _body():
        sess = _FakeSess(raise_on_request=True)
        r = _call(sess, "POST", "/comfy/v1/audio/music",
                  headers={"Content-Type": "application/json"}, body=b"{}")
        try:
            payload = json.loads(r.body.decode())
            err = payload.get("error", {})
        except Exception:
            err = {}
        rec("F5 upstream unreachable -> 502 upstream_unreachable 3-segment",
            r.status == 502 and err.get("code") == "upstream_unreachable"
            and err.get("type") == "upstream_error"
            and bool(err.get("message")),
            "status=%s body=%r" % (r.status, r.body))
    _with_fixture_upstream(_body)


def f6_query_passthru():
    """query 原样拼接；GET 无 body 时 data=None."""
    def _body():
        sess = _FakeSess(_FakeResp(200, b'{"data":[]}', "application/json"))
        _call(sess, "GET", "/comfy/v1/models", query_string="x=1&y=2")
        got = sess.calls[0] if sess.calls else {}
        rec("F6 query verbatim -> upstream /v1/models?x=1&y=2",
            got.get("url") == FIXTURE_UPSTREAM + "/v1/models?x=1&y=2",
            "url=%r" % (got.get("url"),))
        rec("F6 GET without body -> data=None",
            got.get("data") is None, "data=%r" % (got.get("data"),))
    _with_fixture_upstream(_body)


def main():
    print("comfy v1 forward guard (TK-FEAT-COMFY-V1-FORWARD-20270101-1, "
          "py=%s)" % sys.version.split()[0])
    f1_path_strip_prefix()
    f2_body_zero_rewrite()
    f3_header_whitelist()
    f4_status_passthru()
    f5_upstream_unreachable()
    f6_query_passthru()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

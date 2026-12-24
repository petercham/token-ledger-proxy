#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-HFREE-VURL-20261224-1 h_free / h_interrupt 补 V_URL 自测册（票 §②-3）。

四格（mock `_post` 记录 `(base, path, payload)` 调用序列·调用 handler 后断言）：
  ① `h_free` 调用集 `== {D_URL, T_URL, V_URL}`（顺序 D→T→V 末尾追加），
     path 恒 `/free`，payload 透传请求体；
  ② `h_interrupt` 调用集 `== {D_URL, T_URL, V_URL}`，path 恒 `/interrupt`，
     无 body 时 payload 为 `{}`，有 body 时透传请求体；
  ③ 任一 base 的 `_post` 抛异常时其余两腿照发、响应仍 `{}`（异常隔离直证）；
  ④ `h_free` 的 `_HOT` 清理腿仍执行（改前语义恒等直证）。
另钉：
  · 静态直证：源文两处 `for base in` 循环元组均含 V_URL 且顺序恒
    `(D_URL, T_URL, V_URL)`；`_free` 本体 `_post` 调用形制恒等（票 §③-1）。
  · flag-consume 证据面契约（票 §③-3 防假绿核心·本册只钉「判据形制」）：
    宿主 `/free` 仅置旗标、须空 prompt 消费后 `N models unloaded.`（N>0）
    或 WS 回落 ≥1GB 才算释放证据；「POST 返回 200 / 请求发出」不构成证据。
    本册断言判据函数 `flag_consumed_evidence` 对仅-200 样本判红、对
    N>0 卸载行 / WS 回落样本判绿——防假绿判据本身可机械复跑；真机取证
    （发 /free → 空 prompt → 3001 console / WS 读数）落 `.scratch/` 件、
    施工席无现网权不执行，如实申报（见回流件）。

注入面：沿 `selftest_pre_submit_calibration.py` 先例——TMP 夹具 profile
（D/T/V 三宿主 1101/2001/3001）+ 声明件裁剪，`sys.path` 载
`gateway/plugins/comfy_split/split_gateway.py`；`cg._post` 换内存记录器、
`cg.web.json_response` 换假响应捕获（避免 aiohttp 依赖）、`cg._HOT` 换
哨兵 dict；`request` 为内存假对象（json / can_read_body / app 不触）。
夹具零起真实 HTTP、零触真实宿主。

Run:  python tests/selftest_hfree_vurl.py
"""
import asyncio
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

TMP = tempfile.mkdtemp(prefix="hfree_vurl_")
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
    print(("PASS  " if ok else "FAIL  ") + name
          + ("" if ok else "  :: " + detail))


# ---- 假 request / 假 web.json_response -----------------------------------
class _FakeReq(object):
    def __init__(self, body=None, can_read=True):
        self._body = body
        self.can_read_body = can_read

    async def json(self):
        return self._body


class _FakeResp(object):
    def __init__(self, data):
        self.data = data


# ---- 注入夹具：换 _post / web.json_response / _HOT -----------------------
class _Inject(object):
    def __init__(self, fail_bases=()):
        self.calls = []          # (base, path, payload) 调用序列
        self.responses = []      # json_response 捕获
        self.fail_bases = set(fail_bases)
        self._orig = {
            "post": cg._post,
            "json_response": cg.web.json_response,
            "hot": cg._HOT,
        }

    def __enter__(self):
        def _fake_post(base, path, payload, timeout=60):
            self.calls.append((base, path, payload))
            if base in self.fail_bases:
                raise RuntimeError("fixture: host down @%s" % base)
            return {}

        def _fake_json_response(data, **_kw):
            self.responses.append(data)
            return _FakeResp(data)

        cg._post = _fake_post
        cg.web.json_response = _fake_json_response
        cg._HOT = {"sentinel": object()}
        self._hot_sentinel = cg._HOT
        return self

    def __exit__(self, *_exc):
        cg._post = self._orig["post"]
        cg.web.json_response = self._orig["json_response"]
        cg._HOT = self._orig["hot"]
        return False


# ---- ① h_free 覆盖 D/T/V -------------------------------------------------
def g1():
    body = {"unload_models": True, "free_memory": True}
    with _Inject() as inj:
        asyncio.run(cg.h_free(_FakeReq(body=body)))
    rec("G1 h_free calls D/T/V in order, path /free, payload passthrough",
        [c[0] for c in inj.calls] == [cg.D_URL, cg.T_URL, cg.V_URL]
        and all(c[1] == "/free" for c in inj.calls)
        and all(c[2] == body for c in inj.calls),
        repr(inj.calls))
    rec("G1 h_free response is {}", inj.responses == [{}],
        repr(inj.responses))


# ---- ② h_interrupt 覆盖 D/T/V --------------------------------------------
def g2():
    with _Inject() as inj:
        asyncio.run(cg.h_interrupt(_FakeReq(can_read=False)))
    rec("G2 h_interrupt no-body: D/T/V order, path /interrupt, payload {}",
        [c[0] for c in inj.calls] == [cg.D_URL, cg.T_URL, cg.V_URL]
        and all(c[1] == "/interrupt" for c in inj.calls)
        and all(c[2] == {} for c in inj.calls),
        repr(inj.calls))
    rec("G2 h_interrupt response is {}", inj.responses == [{}],
        repr(inj.responses))
    body = {"extra": "x"}
    with _Inject() as inj:
        asyncio.run(cg.h_interrupt(_FakeReq(body=body)))
    rec("G2 h_interrupt with-body: payload passthrough",
        all(c[2] == body for c in inj.calls) and len(inj.calls) == 3,
        repr(inj.calls))


# ---- ③ 异常隔离 -----------------------------------------------------------
def g3():
    with _Inject(fail_bases=(cg.T_URL,)) as inj:
        asyncio.run(cg.h_free(_FakeReq(body={"unload_models": True})))
    rec("G3 h_free: T leg raising does not block D/V, response still {}",
        [c[0] for c in inj.calls] == [cg.D_URL, cg.T_URL, cg.V_URL]
        and inj.responses == [{}],
        repr((inj.calls, inj.responses)))
    with _Inject(fail_bases=(cg.V_URL,)) as inj:
        asyncio.run(cg.h_interrupt(_FakeReq(can_read=False)))
    rec("G3 h_interrupt: V leg down still fires D/T, response still {}",
        [c[0] for c in inj.calls] == [cg.D_URL, cg.T_URL, cg.V_URL]
        and inj.responses == [{}],
        repr((inj.calls, inj.responses)))


# ---- ④ _HOT 清理腿 --------------------------------------------------------
def g4():
    with _Inject() as inj:
        asyncio.run(cg.h_free(_FakeReq(body={})))
    rec("G4 h_free _HOT cleanup leg still clears sentinel",
        len(inj._hot_sentinel) == 0, repr(inj._hot_sentinel))


# ---- 静态直证：循环元组含 V_URL + _free 本体恒等 -------------------------
def g_static():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    lines = src.splitlines()
    loops = [ln.strip() for ln in lines
             if ln.strip() == "for base in (D_URL, T_URL, V_URL):"]
    rec("STATIC two broadcast loops carry (D_URL, T_URL, V_URL)",
        len(loops) == 2, "count=%d" % len(loops))
    rec("STATIC no legacy (D_URL, T_URL) broadcast loop remains",
        not any(ln.strip() == "for base in (D_URL, T_URL):" for ln in lines),
        "legacy loop present")
    # _free 本体选段（def _free( 起至首个顶格非空行止）字节恒等钉
    i = next(j for j, ln in enumerate(lines) if ln.startswith("def _free("))
    j = i + 1
    while j < len(lines):
        l = lines[j]
        if l.strip() and not l.startswith((" ", "\t", "#")):
            break
        j += 1
    seg = "\n".join(lines[i:j]).rstrip()
    rec("STATIC _free body byte-identical (single _post /free, swallow)",
        seg == 'def _free(base):\n'
               '    try:\n'
               '        _post(base, "/free", {"unload_models": True, '
               '"free_memory": True})\n'
               '    except Exception:\n'
               '        pass',
        repr(seg))


# ---- flag-consume 证据面契约（票 §③-3 防假绿核心·判据形制钉）-------------
def flag_consumed_evidence(post_status=None, console_lines=(),
                           ws_before_gb=None, ws_after_gb=None,
                           empty_prompt_submitted=False):
    """票 §③-3 通过线三选一证据面判据。

    宿主 `/free` 仅置旗标（server.py:1294-1313），消费点在 prompt 执行完
    之后（main.py:435-447）。故仅 `post_status==200` 判红；须
    `empty_prompt_submitted` 且任一：
      (a) console 有 `N models unloaded.` 且 N>0；
      (b) WS 回落 ≥ 1.0 GB；
      (c) 显式 `unloaded_face=True`（/object_info 等价读面·本判据不接）。
    判据形制纯函数＝防假绿判据本身机械复跑；真机取证落 `.scratch/`。
    """
    if not empty_prompt_submitted:
        return False
    for ln in console_lines:
        if "models unloaded." in ln:
            head = ln.split("models unloaded.")[0].strip()
            try:
                if int(head) > 0:
                    return True
            except ValueError:
                pass
    if (ws_before_gb is not None and ws_after_gb is not None
            and ws_before_gb - ws_after_gb >= 1.0):
        return True
    return False


def g_flag():
    rec("FLAG post 200 alone is RED (no empty-prompt consumption)",
        flag_consumed_evidence(post_status=200) is False, "")
    rec("FLAG post 200 + empty prompt, 0 models unloaded is RED",
        flag_consumed_evidence(post_status=200,
                               console_lines=["0 models unloaded."],
                               empty_prompt_submitted=True) is False, "")
    rec("FLAG post 200 + empty prompt + N>0 models unloaded is GREEN",
        flag_consumed_evidence(post_status=200,
                               console_lines=["3 models unloaded."],
                               empty_prompt_submitted=True) is True, "")
    rec("FLAG post 200 + empty prompt + WS drop >=1GB is GREEN",
        flag_consumed_evidence(post_status=200, ws_before_gb=5.2,
                               ws_after_gb=4.1,
                               empty_prompt_submitted=True) is True, "")
    rec("FLAG WS drop <1GB is RED",
        flag_consumed_evidence(post_status=200, ws_before_gb=5.2,
                               ws_after_gb=4.3,
                               empty_prompt_submitted=True) is False, "")


def main():
    rec("FIXTURE D/T/V urls are 1101/2001/3001",
        (cg.D_URL, cg.T_URL, cg.V_URL) == ("http://127.0.0.1:1101",
                                           "http://127.0.0.1:2001",
                                           "http://127.0.0.1:3001"),
        repr((cg.D_URL, cg.T_URL, cg.V_URL)))
    g1()
    g2()
    g3()
    g4()
    g_static()
    g_flag()
    print("\nRESULT: %d passed, %d failed" % (
        sum(1 for _, ok, _ in RESULTS if ok),
        sum(1 for _, ok, _ in RESULTS if not ok)))
    for name, ok, d in RESULTS:
        if not ok:
            print("  FAILED: %s :: %s" % (name, d))
    return 0 if all(ok for _, ok, _ in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

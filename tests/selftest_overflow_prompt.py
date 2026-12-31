#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231 自测册：非 200 超窗 400 行真实输入量记账.

判据真源＝本票施工要求：新增纯函数 `_overflow_prompt_tokens(data)`，从上游
错误体原文（JSON `error.message`）复用既有 `_FIT_RE` / `_ROOM_RE` 单定义
锚点解析被拒输入的真实 prompt token 数；命中返回 `group(1)` 的 `int`，
任何非 JSON / 缺字段 / 锚点未命中返回 `None`。纯函数零 IO，不改
`_capture_upstream_error` / `_overflow_plan` / absorb/synth 逻辑。

格子：
  ① `_ROOM_RE` 句（账本实证行 08:11:25 seq 1114158 原文形制）-> 489630
     （bytes 与 str 输入两形）；
  ② `_FIT_RE` 句 -> 其 group(1)（489694）；
  ③ 非 JSON 字节 -> None；
  ④ 缺 `error` 键 -> None；
  ⑤ 无关错误文案 -> None；
  ⑥ `None` 输入 -> None；
  ⑦ 静态守卫：`_ROOM_RE` / `_FIT_RE` 各恰定义 1 次（红线钉），
     `_overflow_prompt_tokens` 恰定义 1 次。

exit≠0 即红。

Run:  python tests/selftest_overflow_prompt.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))

import collector_proxy as cp            # noqa: E402  (import-safe: main() guarded)

PROXY_FILE = os.path.join(ROOT, "gateway", "collector_proxy.py")

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name
          + ("" if ok else "  :: " + detail))


def _body(message):
    return json.dumps({"error": {"message": message}}).encode("utf-8")


def main():
    # ① _ROOM_RE 句 -> 489630（bytes 与 str 双形）
    room_msg = ("request exceeds the context window: prompt (489630 tokens) "
                "leaves no room to answer in the context (262144); "
                "requests are never truncated.")
    rec("ROOM bytes -> 489630",
        cp._overflow_prompt_tokens(_body(room_msg)) == 489630,
        repr(cp._overflow_prompt_tokens(_body(room_msg))))
    rec("ROOM str -> 489630",
        cp._overflow_prompt_tokens(_body(room_msg).decode("utf-8")) == 489630,
        repr(cp._overflow_prompt_tokens(_body(room_msg).decode("utf-8"))))

    # ② _FIT_RE 句 -> group(1)
    fit_msg = ("request exceeds the context window: prompt (489694 tokens) "
               "+ max tokens (4096) exceeds the context (262144); "
               "requests are never truncated. Send a smaller max_tokens "
               "(at most 1500 here)")
    rec("FIT -> group(1) 489694",
        cp._overflow_prompt_tokens(_body(fit_msg)) == 489694,
        repr(cp._overflow_prompt_tokens(_body(fit_msg))))

    # ③ 非 JSON 字节 -> None
    rec("non-JSON bytes -> None",
        cp._overflow_prompt_tokens(b"<html>400 Bad Request</html>") is None, "")

    # ④ 缺 error 键 -> None
    rec("missing error key -> None",
        cp._overflow_prompt_tokens(json.dumps({"message": "boom"}).encode())
        is None, "")

    # ⑤ 无关错误文案 -> None
    rec("unrelated error text -> None",
        cp._overflow_prompt_tokens(
            _body("model 'x' is not available on this endpoint")) is None, "")

    # ⑥ None 输入 -> None
    rec("None input -> None",
        cp._overflow_prompt_tokens(None) is None, "")

    # ⑦ 静态守卫：锚点单定义钉 + 新函数单定义钉
    src = open(PROXY_FILE, encoding="utf-8-sig").read()
    rec("STATIC _ROOM_RE defined exactly once",
        src.count("_ROOM_RE = re.compile(") == 1,
        "count=%d" % src.count("_ROOM_RE = re.compile("))
    rec("STATIC _FIT_RE defined exactly once",
        src.count("_FIT_RE = re.compile(") == 1,
        "count=%d" % src.count("_FIT_RE = re.compile("))
    rec("STATIC _overflow_prompt_tokens defined exactly once",
        src.count("def _overflow_prompt_tokens(") == 1,
        "count=%d" % src.count("def _overflow_prompt_tokens("))

    print("\nRESULT: %d passed, %d failed" % (
        sum(1 for _, ok, _ in RESULTS if ok),
        sum(1 for _, ok, _ in RESULTS if not ok)))
    for name, ok, d in RESULTS:
        if not ok:
            print("  FAILED: %s :: %s" % (name, d))
    return 0 if all(ok for _, ok, _ in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

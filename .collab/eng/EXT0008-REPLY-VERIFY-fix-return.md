# EXT0008-REPLY-VERIFY 订正回执（QA 必补 1-3）

- 订正席：ext0008-reply-verify（工程席）
- 被订正件：`.collab/eng/EXT0008-REPLY-VERIFY-20270101.md`（只改此一文件，未改夹取模型判定与两处订正方向）
- 依据：QA 复核件 `.collab/audits/EXT0008-REPLY-VERIFY-20270101-QA.md`（有条件通过）必补 1-3；全部依据现读。
- 订正日期：2027-01-01

## 必补 1：§二下放链行号归属

- 改前原文：

  > 下放链：`serve/config.py` 解析 `engine` 段 `fit-max-tokens` / `answer-room`（`:154-160`）→ `server.py:507` …

- 改后原文：

  > 下放链（两键分开解析）：`answer-room` 走 `serve/config.py:154-160` 专用分支（`auto` 或整数，经 `answer_room()` 归一后出 `--answer-room`）；`fit-max-tokens` 走通用开关分支 `:174-177`（`act.nargs == 0` 时按布尔出 `--flag` / `--no-flag`）。两键再经 `server.py:507` …

- 现读依据：`runtime/basalt-v0.12.0-windows-x64/serve/config.py:154-160` 仅 `if name == "answer-room"` 专用分支；`:174-177` 为 `if act.nargs == 0:  # a switch` 通用开关分支（布尔校验后出 `[flag]` 或 `[f"--no-{name}"]`），`fit-max-tokens` 无专用分支、经此解析。

## 必补 2：§三 grep 范围措辞

- 改前原文：

  > 全仓 grep：`C:/Work/LLM/Basalt`（含 `launch/`、`runtime/basalt-v0.12.0-windows-x64/serve/`）与 `C:/Work/Projects/token-ledger-proxy`（`config/`、`gateway/`、`plugins/`）**0 命中**。

- 改后原文：

  > 检索范围与结果（现读）：Basalt 侧 `launch/`（含两份 0.12.0 launch json）与 `runtime/basalt-v0.12.0-windows-x64/serve/` **0 命中**；代理仓侧 `gateway/`、`plugins/`、根 `config.json`、`config.json.example`、`config-examples/` **0 命中**（代理仓根无 `config/` 目录，实际配置载体为根 `config.json` 等）。

- 现读依据：`ls C:/Work/Projects/token-ledger-proxy/config` → `No such file or directory`；仓根实际布局含 `config.json`、`config.json.example`、`config-examples/`、`gateway/`、`plugins/`；对上述五处 `grep -rn maxOutputTokens` 均无输出（零命中）；Basalt 两处亦零命中。零命中结论不变，仅范围措辞订正。

## 必补 3：§四总括句与建议口径逐路径限定 0/−1

- 改前原文（§四总括句）：

  > …；请求 0/−1/缺省即取余量。

- 改后原文（§四总括句）：

  > …。取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 在 `api/responses.py:620-622` 已被拒，仅缺省（None）取余量。

- 改前原文（§四建议口径）：

  > …；请求 0/−1/缺省取余量。条目声明值 …

- 改后原文（§四建议口径）：

  > …。取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 被 `api/responses.py:620-622` 拒绝，仅缺省（None）取余量。条目声明值 …

- 现读依据：`serve/api/responses.py:620-622`：`n = req.get("max_output_tokens")`；`if n is not None and (isinstance(n, bool) or not isinstance(n, int) or n < 1): raise ResponsesError(...)`——0/−1 均触发拒绝，仅 `None`（缺省）放行后由 `handler_chat.py:272` 的 `or 0` 取余量；`handler_body.py:106-119` 的 `_checked_max_tokens`（chat/anthropic/raw 路径）docstring「None/0/-1 = rest of context」。

## 自证

- 仅修改 `.collab/eng/EXT0008-REPLY-VERIFY-20270101.md`（4 处 Edit）与新增本回执；夹取模型判定与订正一/订正二方向未动；未 git 操作。

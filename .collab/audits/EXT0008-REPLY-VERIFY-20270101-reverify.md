# EXT0008-REPLY-VERIFY-20270101 订正复验（QA）

- 复验席：ext0008-reply-verify-reverify（质量席，只读复验，未改被审件、未发请求、未 git 操作）
- 被审件：`.collab/eng/EXT0008-REPLY-VERIFY-20270101.md`（订正后现读全文 53 行）
- 订正回执：`.collab/eng/EXT0008-REPLY-VERIFY-fix-return.md`
- 首轮 QA：`.collab/audits/EXT0008-REPLY-VERIFY-20270101-QA.md`（有条件通过，必补 1-3）
- 核实对象：Basalt 源码 `C:/Work/LLM/Basalt`（现役 `runtime/basalt-v0.12.0-windows-x64`）；代理仓 `C:/Work/Projects/token-ledger-proxy`
- 复验日期：2027-01-01
- 方法：全部锚点现读，不信任回执转述；grep 零命中现跑；行号以现读为准。

## 总判定：**PASS（可入仓）**

三项必补逐项 PASS；订正未改动夹取模型判定与两处订正方向。无必补项。

## 一、三项必补逐项复验

### 必补 1：§二下放链行号归属 — PASS

订正后核实件 §二（line 35）现读：

> 下放链（两键分开解析）：`answer-room` 走 `serve/config.py:154-160` 专用分支（`auto` 或整数，经 `answer_room()` 归一后出 `--answer-room`）；`fit-max-tokens` 走通用开关分支 `:174-177`（`act.nargs == 0` 时按布尔出 `--flag` / `--no-flag`）。

现读源码锚点（`runtime/basalt-v0.12.0-windows-x64/serve/config.py`）：
- `:154-160`：`if name == "answer-room":` 专用分支，`return [flag, str(answer_room(str(value)))]`，与订正后记载一致。
- `:174-177`：`if act.nargs == 0:  # a switch`，`:175-176` 布尔校验，`:177` `return [flag] if value else ([f"--no-{name}"] if isinstance(act, argparse.BooleanOptionalAction) else [])`，与订正后记载一致。首轮 QA 记 `:175-178`（条件行起算偏移一），订正后 `:174-177` 以现读为准，正确。

与回执必补 1 记载（改后原文、现读依据）一致；全文再无把两键同归 `:154-160` 的表述。

### 必补 2：§三 grep 范围措辞 — PASS

订正后核实件 §三（line 39）现读：Basalt 侧 `launch/`（含两份 0.12.0 launch json）与 `runtime/basalt-v0.12.0-windows-x64/serve/` **0 命中**；代理仓侧 `gateway/`、`plugins/`、根 `config.json`、`config.json.example`、`config-examples/` **0 命中**，并注明「代理仓根无 `config/` 目录，实际配置载体为根 `config.json` 等」。全文 `config/` 仅此一处否定性表述，不再作为检索范围。

现读抽查（grep `maxOutputTokens`，count 模式）：
- `C:/Work/LLM/Basalt/launch`：No matches found
- `C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/serve`：No matches found
- `C:/Work/Projects/token-ledger-proxy/gateway`：No matches found
- `C:/Work/Projects/token-ledger-proxy/plugins`：No matches found
- `C:/Work/Projects/token-ledger-proxy/config-examples`：No matches found
- `C:/Work/Projects/token-ledger-proxy/config.json`：No matches found
- `C:/Work/Projects/token-ledger-proxy/config.json.example`：No matches found

实地目录核查：`ls config` → `No such file or directory`；`config-examples/`、`gateway/`、`plugins/`、`config.json`、`config.json.example` 均在位。与回执必补 2 记载一致，零命中结论成立。

### 必补 3：§四总括句与建议口径逐路径限定 — PASS

订正后核实件 §四总括句（line 47）现读：

> …取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 在 `api/responses.py:620-622` 已被拒，仅缺省（None）取余量。

建议口径（line 53）现读：

> …取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 被 `api/responses.py:620-622` 拒绝，仅缺省（None）取余量。…

全文 `0/−1` 出现处均为路径限定或代码摘录（§一 #2 `# 0/-1: the rest of the context`、§一 #3 docstring 摘录），§四两处口径已逐路径限定，无未限定表述残留。

现读源码锚点（`serve/api/responses.py:620-622`）：
- `:620` `n = req.get("max_output_tokens")`；`:621` `if n is not None and (isinstance(n, bool) or not isinstance(n, int) or n < 1):`；`:622` `raise ResponsesError("max_output_tokens must be a positive whole number", "max_output_tokens")`。0/−1 均触发拒绝，仅 `None`（缺省）放行。与订正后口径一致。

## 二、未动判定核对

- 夹取模型判定未改：§二（line 33）仍为「有效 cap = `min(请求值, ctx − 8 − prompt)`」，§四判定仍为「夹取模型成立（主干）」，与首轮 QA §12 复核一致。
- 订正一方向未改：§四（line 48）仍为 responses 路径不经 `_checked_max_tokens`、由 `api/responses.py:620-622` 独立校验（正整数 ≥1）。
- 订正二方向未改：§四（line 49）仍为 `output cap N (answer-room auto)` 是 `answer_budget` 对已结算 cap 的回显，不是夹取动作日志；夹取动作日志为 `prompt.py:35-37` 的 `max_tokens {asked} shortened to {cap}`。

## 三、观察项（不构成必补）

- §二 line 33 括注「（请求为 None/0/−1 时直接取余量 room）」描述的是 `_fit` 代码分支语义（`max_new <= 0` → `max_new = room`），非路径级口径；responses 路径 0/−1 在进入 `_fit` 前已被 `api/responses.py:620-622` 拒绝，§四已逐路径限定，不构成失实。建议后续若再修订可在此处加「（_fit 层语义）」一语以免歧读，不阻断入仓。

## 四、结论

**PASS，可入仓。** 三项必补全部闭合，现读锚点与订正后核实件、回执记载一致；夹取模型判定与两处订正方向未动。

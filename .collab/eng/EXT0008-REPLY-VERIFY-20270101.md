# EXT-2027-01-01-0008 §2 夹取模型核实件

- 核实席：ext0008-reply-verify（工程席，只读核实，未改任何现有文件、未发请求、未 git 操作）
- 核实对象：Basalt 源码 `C:/Work/LLM/Basalt`（现役版本 `runtime/basalt-v0.12.0-windows-x64`，由 `start-basalt.bat:28-29` 指向；另对 v0.10.0、v0.7.3 同锚点复核）
- 对方来源标注：000 侧 2027-01-01 02:16 回函（用户 10:25 转贴，摘要版）§2；本机锚点全部现读。
- 核实日期：2027-01-01

## 一、逐锚点核对表

| # | 000 侧所称 | 本机现读（文件:行号 + 代码原文摘录） | 核对结论 |
|---|---|---|---|
| 1 | responses 路径读 `req.get("max_output_tokens") or 0`（`handler_chat.py:272`） | `runtime/basalt-v0.12.0-windows-x64/serve/handler_chat.py:272`：`ids, thinking, max_new = self.svc.prepare(messages, prompt_tools, kw, req.get("max_output_tokens") or 0, force=force, …)` | **一致**（行号精确）。v0.10.0、v0.7.3 同行号同式。 |
| 2 | chat 路径读 `max_completion_tokens` / `max_tokens`（`handler_chat.py:50`） | `handler_chat.py:50`：`max_new = _checked_max_tokens(req, "max_completion_tokens", "max_tokens")   # 0/-1: the rest of the context`；随后 `:62` 以该 `max_new` 调 `self.svc.prepare(...)` | **一致**（行号精确）。Anthropic 路径 `:289` 亦走 `_checked_max_tokens(req, "max_tokens")`。 |
| 3 | 二者均经 `_checked_max_tokens` 校验（`handler_body.py:106`：整数、≥−1，0/−1 = 剩余上下文） | `handler_body.py:106-119`：`def _checked_max_tokens(req, *keys)`：docstring「int, not bool; None/0/-1 = rest of context」；`:113-116` 非 int（或 bool）或 `v < -1` 抛 `ValueError`；`:117-118` 取首个非零值。**但 responses 路径不经此函数**：`:272` 直接读原始值，校验在 `serve/api/responses.py:620-622`：`n = req.get("max_output_tokens")`；`if n is not None and (isinstance(n, bool) or not isinstance(n, int) or n < 1): raise ResponsesError("max_output_tokens must be a positive whole number", …)` | **部分一致**。校验函数本体与规则属实（chat/anthropic/raw 路径）；「二者均经」不成立——responses 用独立校验且更严（只许 ≥1 正整数，0/−1 不合法，缺省走 `or 0` → 余量）。 |
| 4 | 引擎随后以 answer-room 夹取：`service_think.py:96` 起 `ids.n + CTX_SLACK + max_new > ctx` 时抛 overflow；`_settle_text_cap` 在余量不足时把 `max_new` 降到实际 room | `service_think.py:88` 定义 `_settle_text_cap`；`:96-97`：`if not ids.clip and ctx > 0 and ids.n + CTX_SLACK + max_new > ctx: raise overflow_error(ids.n, max_new, ctx)`；`:98-100` 引擎回传 cap 小于本轮 cap 时 `max_new = min(max_new, n_pass0 + ids.max_new)`；`:106-110` `ids.clip` 时 `room = ctx_now - CTX_SLACK - ids.n`，`room >= 1` 则 `max_new = min(max_new, n_pass0 + room)`。调用点 `service.py:358-359`（首 token 前、PromptText 结算时）。`CTX_SLACK = 8`（`prompt.py:14`，注释：engine rejects prompt + max_new + 8 > context） | **成立，但需补一层**：主夹取在 `prepare` 链的 `_fit`（见 §二），`_settle_text_cap` 是首 token 前的二次结算（引擎回传 cap / clip 分支）。「余量不足即降到 room」仅在 `ids.max_new < cap` 或 `ids.clip` 分支成立，非 clip 且超窗时抛 overflow（`fit_max_tokens` 开启时 `ids.clip` 为真，见 `handler_raw.py:203` / `service_prompt.py:325` 的 `clip=unset or self.fit_max_tokens`）。 |
| 5 | 日志环中常规请求的 `output cap 16384 (answer-room auto)` 即此夹取结果 | 该行打印点在 `service_core.py:539`（`answer_budget`）：`print(f"[server] thinking budget {room} tokens, output cap {max_new} (answer-room {self.answer_room})")`——仅当 thinking 预算由 `max_new` 减答复预留派生（`:538` `budget is None or budget > room`）时打印，`max_new` 为已结算 cap。`answer_reserve`（`:498-506`）auto 规则：cap < 32 不拆；否则预留 `min(max(512, cap//4), cap//2)`。**本机日志实测**：`C:/Work/LLM/Basalt/logs/run_prod.log` 命中 `output cap` 共 146 次，`output cap 16384` **0 次**，`shortened to`（`prompt.py:35-37` 的夹取日志）**0 次**；其余日志文件（`logs/*.log`、`basalt.log`、`_launch_out.txt`）`output cap` 命中 0（`logs/sd1-mock-0100.log` 1 次）。样本原文：`[server] thinking budget 6000 tokens, output cap 8000 (answer-room auto)`；`[server] thinking budget 24576 tokens, output cap 32768 (answer-room auto)` | **部分成立**。该行确为已结算 `max_new` 的回显，但打印点是 answer_budget（thinking 预算派生），不是夹取动作本身；且该回显无法区分「请求值恰为 16384 且在余量内」与「被夹到 16384」。本机日志无 `16384` 样本，无法在本机日志层面佐证 000 侧所称的常规请求行；`run_prod.log` 为 11-22 旧日志，现行 `basalt.log`（12-31 18:03）无此行。 |

## 二、主夹取链（000 侧未单列、本机补核）

`prepare`（`service_prompt.py:290`）→ `:353 return self._fit(ids, kwargs, max_new, force=force)` → `_fit`（`:446-466`）：

```python
room = ctx - CTX_SLACK - len(ids)
if max_new is None or max_new <= 0 or (self.fit_max_tokens and room < 1):
    if room < 1: raise room_error(len(ids), ctx)
    max_new = room
elif max_new > room:
    if not self.fit_max_tokens: raise overflow_error(len(ids), max_new, ctx)
    log_shortening(max_new, room, len(ids), ctx)
    max_new = max(1, room)          # fit_max_tokens: shorten rather than 400
```

即：**有效 cap = min(请求值, ctx − 8 − prompt)**（请求为 None/0/−1 时直接取余量 room）；`fit_max_tokens` 关闭时超窗即 400（`overflow_error`，`prompt.py:46-54`）。现行 launch 配置 `launch/glimmer-1.5-30b-0.12.0.json` 与 `glimmer-1.5-30b-stq-0.12.0.json` 的 `engine.fit-max-tokens: true`，故本机现行装载走夹取而非 400。

下放链（两键分开解析）：`answer-room` 走 `serve/config.py:154-160` 专用分支（`auto` 或整数，经 `answer_room()` 归一后出 `--answer-room`）；`fit-max-tokens` 走通用开关分支 `:174-177`（`act.nargs == 0` 时按布尔出 `--flag` / `--no-flag`）。两键再经 `server.py:507` `fit_max_tokens=a.fit_max_tokens`、`:517` `svc.answer_room = a.answer_room` 下放 → `service_core.py:327` / `:396`（`answer_room` 默认 `"auto"`）。`config.py` 无 `maxOutputTokens` 字段。

## 三、条目声明值 `maxOutputTokens` 的实际作用

- 检索范围与结果（现读）：Basalt 侧 `launch/`（含两份 0.12.0 launch json）与 `runtime/basalt-v0.12.0-windows-x64/serve/` **0 命中**；代理仓侧 `gateway/`、`plugins/`、根 `config.json`、`config.json.example`、`config-examples/` **0 命中**（代理仓根无 `config/` 目录，实际配置载体为根 `config.json` 等）。`maxOutputTokens` 只出现在本机 `.collab/` 审计/调查件中，指向 WorkBuddy 客户端 `models.json` 模型条目（如 `002本机模型`：maxInputTokens=262144、maxOutputTokens=16384、maxAllowedSize=229376）。
- Basalt 的 launch 配置只有 `max-context`、`fit-max-tokens`、`answer-room` 等引擎/服务级参数；请求处理链（handler → `_checked_max_tokens` / responses 校验 → `prepare._fit` → `_settle_text_cap`）**不读取任何条目声明值**。
- 结论：`maxOutputTokens` 不进入请求处理链；它至多在客户端侧决定请求体中 `max_tokens` / `max_output_tokens` 的默认值，之后完全按请求值走上述夹取。条目声明值对 gen 的支配力止于「客户端填了什么」，不构成引擎侧上限。

## 四、判定与口径修正建议

**判定：夹取模型成立（主干），两处表述需订正。**

- 成立：gen 的有效上限不是「客户端请求值」单一支配，而是 `min(请求值, 上下文余量 ctx − CTX_SLACK(8) − prompt)`；`fit_max_tokens` 开启时超窗被夹到余量（`_fit`，并由 `_settle_text_cap` 二次结算），关闭时超窗抛 400。取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 在 `api/responses.py:620-622` 已被拒，仅缺省（None）取余量。
- 订正一：responses 路径不经 `_checked_max_tokens`，由 `api/responses.py:620-622` 独立校验（正整数 ≥1），不能并入「二者均经」。
- 订正二：`output cap N (answer-room auto)` 是 `answer_budget` 对已结算 cap 的回显，不是夹取动作日志；夹取动作日志是 `max_tokens {asked} shortened to {cap}`（`prompt.py:35-37`）。answer-room 只在 thinking 与答复之间拆分 cap（预留 `min(max(512, cap//4), cap//2)`），不改变 cap 总量。

**口径修正建议**（替代 v3 §4 第 4 项与调查件的「gen 受客户端请求 max_tokens 支配、条目声明值仅作参照」）：

> gen 的有效上限 = `min(请求值, ctx − 8 − prompt)`：请求值取自请求体 `max_tokens`/`max_completion_tokens`（chat）或 `max_output_tokens`（responses）；`fit-max-tokens` 开启时超窗自动夹到余量（`_fit` + `_settle_text_cap` 二次结算），关闭时超窗 400。取余量语义逐路径限定：chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 被 `api/responses.py:620-622` 拒绝，仅缺省（None）取余量。条目声明值 `maxOutputTokens` 仅为客户端模型条目字段，不进入 Basalt 请求处理链，至多影响客户端发出的请求值；answer-room 只拆 thinking/答复预算，不改 cap 总量。

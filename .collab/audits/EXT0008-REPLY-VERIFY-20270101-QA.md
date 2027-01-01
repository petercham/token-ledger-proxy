# EXT0008-REPLY-VERIFY-20270101 独立复核（QA）

- 复核席：ext0008-reply-verify-qa（质量席，只读复核，未改被审件、未发请求、未 git 操作）
- 被审件：`.collab/eng/EXT0008-REPLY-VERIFY-20270101.md`（8,890 字节，2027-01-01 10:27 落盘）
- 复核对象：Basalt 源码 `C:/Work/LLM/Basalt`（现役 `runtime/basalt-v0.12.0-windows-x64`；另对 v0.10.0、v0.7.3 对拍）
- 复核日期：2027-01-01
- 方法：全部锚点现读（行号 ±3 内可接受，语义必须对），不采信被审件转述；日志计数以 `grep -c` 现跑；`maxOutputTokens` 以现读 launch/config/models.json 与 grep 零命中判定。

## 总判定：**有条件通过**

夹取模型主干与两处口径订正方向均与现读证据一致；§1 五锚点、§2 主夹取链、CTX_SLACK、日志计数、maxOutputTokens 结论全部成立。3 处小瑕疵（行号范围归属、responses 的 0/−1 限定、grep 范围措辞）列必补，补完即可入仓，不影响判定结论。

## 一、逐项复核

### 1. handler_chat.py:272（responses 读 max_output_tokens）— PASS

现读三版本同行号同式：
- v0.12.0/v0.10.0/v0.7.3 `serve/handler_chat.py:272`：`ids, thinking, max_new = self.svc.prepare(messages, prompt_tools, kw, req.get("max_output_tokens") or 0, force=force, …)`。与被审件 §1 #1 摘录一致。

### 2. handler_chat.py:50（chat 读 max_completion_tokens/max_tokens）— PASS

- `handler_chat.py:50`：`max_new = _checked_max_tokens(req, "max_completion_tokens", "max_tokens")   # 0/-1: the rest of the context`；`:62` 以该 `max_new` 调 `self.svc.prepare(...)`。Anthropic 路径 `:289`：`max_new = _checked_max_tokens(req, "max_tokens")`。三版本同行号。被审件 §1 #2 一致。

### 3. handler_body.py:106（_checked_max_tokens 校验规则）— PASS

- `handler_body.py:106-119`：docstring「int, not bool; None/0/-1 = rest of context」；`:113-116` 非 int（或 bool）或 `v < -1` 抛 `ValueError`；`:117-118` 取首个非零值。三版本同行号。被审件 §1 #3 对函数本体与规则的描述属实。

### 4. responses 路径不经 _checked_max_tokens，独立校验 — PASS（订正一成立）

- `serve/api/responses.py:620-622`：`n = req.get("max_output_tokens")`；`if n is not None and (isinstance(n, bool) or not isinstance(n, int) or n < 1): raise ResponsesError("max_output_tokens must be a positive whole number", …)`。只许 ≥1 正整数，0/−1 不合法；缺省（None）放行后由 `handler_chat.py:272` 的 `or 0` → 余量。v0.10.0/v0.7.3 同为 :622 报错行。被审件「二者均经」不成立、订正一方向正确。

### 5. service_think.py:96 附近 overflow 判定式与 _settle_text_cap — PASS

- `service_think.py:88` 定义 `def _settle_text_cap(...)`；`:96-97`：`if not ids.clip and ctx > 0 and ids.n + CTX_SLACK + max_new > ctx: raise overflow_error(ids.n, max_new, ctx)`；`:98-100` 引擎回传 cap 小于本轮 cap 时 `max_new = min(max_new, n_pass0 + ids.max_new)`；`:106-110` `ids.clip` 时 `room = ctx_now - CTX_SLACK - ids.n`，`room >= 1` 则 `max_new = min(max_new, n_pass0 + room)`。调用点 `service.py:358-359`（`pt_settled` 首 token 前结算）。被审件 §1 #4 摘录与「二次结算」定性一致；「余量不足即降到 room」仅 clip / 引擎回传 cap 分支成立、非 clip 超窗抛 overflow 的限定属实。clip 来源 `handler_raw.py:203`、`service_prompt.py:325`（`clip=unset or self.fit_max_tokens`）现读吻合。

### 6. CTX_SLACK = 8 锚点 — PASS

- `serve/prompt.py:14`：`CTX_SLACK = 8               # the engine rejects prompt + max_new + 8 > context`。v0.10.0/v0.7.3 同行号同值。

### 7. service_prompt.py:446-466 _fit 主夹取 — PASS

- `service_prompt.py:446` `def _fit(...)`；`:456` `room = ctx - CTX_SLACK - len(ids)`；`:457-459` `max_new is None or max_new <= 0 or (self.fit_max_tokens and room < 1)` 时 room<1 抛 `room_error`、否则 `max_new = room`；`:460-465` `max_new > room` 时 fit 关闭抛 `overflow_error`、开启 `log_shortening(...)` 后 `max_new = max(1, room)`。`prepare`（`:290`）→ `:353 return self._fit(...)`。v0.10.0/v0.7.3 _fit 同行号同式。被审件 §二代码块与「有效 cap = min(请求值, ctx − 8 − prompt)、fit 开启夹余量 / 关闭 400」一致。

### 8. service_core.py:539 answer_budget 回显 — PASS（订正二成立）

- `service_core.py:538-539`：`if budget is None or budget > room:` → `print(f"[server] thinking budget {room} tokens, output cap {max_new} (answer-room {self.answer_room})", flush=True)`。`answer_reserve`（`:498-506`）：auto 时 `max_new < 32`（`ANSWER_ROOM_MIN_CAP = 32`，`:34`）不拆，否则预留 `min(max(512, max_new // 4), max_new // 2)`（`ANSWER_RESERVE_MIN = 512`，`:35`）。该行是已结算 cap 的回显、非夹取动作；夹取日志为 `prompt.py:35-37` `log_shortening` 的 `max_tokens {asked} shortened to {cap}`。被审件 §1 #5、§四订正二一致。

### 9. 下放链（config → server → service_core）— PASS（附小瑕疵，见必补 1）

- `server.py:507` `fit_max_tokens=a.fit_max_tokens`、`:517` `svc.answer_room = a.answer_room`；`service_core.py:327` `self.fit_max_tokens`、`:396` `self.answer_room: str | int = "auto"`。现读吻合。
- `config.py` 的 `answer-room` 专用分支在 `:154-160`；`fit-max-tokens` 走通用开关分支 `:175-178`（`act.nargs == 0` 时按布尔出 `--flag` / `--no-flag`）。被审件 §二把两键都归到 `:154-160`，范围归属不准（语义「均经 option_words 解析」无误）。

### 10. 本机日志计数 — PASS（范围已注明）

检索范围：`C:/Work/LLM/Basalt/logs/run_prod.log`（81,411 字节，11-22）、`logs/*.log` 全部、`C:/Work/LLM/Basalt/basalt.log`（842 字节，12-31 18:03）、`_launch_out.txt`（0 字节）。

- `logs/run_prod.log`：`output cap` 命中 **146** 次；`output cap 16384` **0** 次；`shortened to` **0** 次。样本现读：`[server] thinking budget 6000 tokens, output cap 8000 (answer-room auto)`、`… 24576 tokens, output cap 32768 …`（:245 起）。被审件 §1 #5 计数与样本一致。
- 其余 `logs/*.log`：`output cap` 仅 `logs/sd1-mock-0100.log:5` 1 次（`output cap 32514`）；根 `basalt.log`、`_launch_out.txt` 均为 0 次。被审件「现行 basalt.log 无此行」属实。
- 观察（非被审件失实）：全域 `shortened to` 实际有 1 次——`logs/sd1-mock-0100.log:4`：`[server] max_tokens 40000 shortened to 32514: the prompt (246 tokens) leaves that much of the context (32768)`。被审件的 `shortened to` 0 次只写在 run_prod.log 语境下，表述未越界；但该正样本是夹取动作的直接证据，建议补记（见观察项）。

### 11. maxOutputTokens 不进入 Basalt 链 — PASS

- `launch/glimmer-1.5-30b-0.12.0.json` 全文现读：`models[0]` 仅 `max-context: 262144` 等，`engine` 段仅 `vram-reserve-mib`/`ram-reserve-mib`/`fit-max-tokens: true`；`glimmer-1.5-30b-stq-0.12.0.json:17` 同为 `fit-max-tokens: true`。`serve/config.py` 无 `maxOutputTokens` 字段（grep 0 命中）。
- grep 零命中（现读）：`launch/` + `runtime/basalt-v0.12.0-windows-x64/serve/` 0 命中；代理侧 `gateway/`、`plugins/` 0 命中，根 `config.json` / `config.json.example` 0 命中。被审件「只出现在 .collab/ 审计/调查件中」属实（现读命中文件均为 `.collab/` 下件）。
- 本机 `C:/Users/AI-Space002/.workbuddy/models.json`：条目 `002本机模型`（`:34`）`maxInputTokens: 262144`、`maxOutputTokens: 16384`、`maxAllowedSize: 229376`，确为客户端条目字段。被审件 §三结论成立。
- 小瑕疵：被审件 §三 grep 范围写 `config/`，代理仓根无此目录（现行布局为根 `config.json` + `config-examples/`）；零命中结论经 gateway/plugins/config.json 复核仍成立，但范围措辞应订正（见必补 2）。

### 12. 夹取模型判定与口径修正建议 — PASS（附必补 3）

- 主干判定（`min(请求值, ctx − 8 − prompt)`、fit 开启夹余量 / 关闭 400、_fit 主夹取 + _settle_text_cap 二次结算、answer-room 只拆 thinking/答复不改 cap 总量）与 §1-§2 全部现读证据一致。
- 订正一、订正二方向正确（见 §4、§8）。
- 小瑕疵：§四总括句与 §四建议口径均写「请求 0/−1/缺省取余量」，未限定路径——responses 路径 0/−1 在 `api/responses.py:620-622` 已被拒（仅缺省取余量），0/−1 取余量只适用于 chat/anthropic（及 raw）路径。建议口径是拟替代 v3 §4 第 4 项的正式表述，应同步限定（见必补 3）。

### 13. 来源标注与 fit 状态 — PASS

- 被审件头注已标明「000 侧 2027-01-01 02:16 回函（摘要版）」与「本机锚点全部现读」，未把 000 侧未核实说法写成本机事实；全文无包哈希类断言。
- fit 状态：`start-basalt.bat:32` 默认 `--config launch\glimmer-1.5-30b-stq-0.12.0.json`，两份 0.12.0 launch 的 `engine.fit-max-tokens` 均为 true，「现行装载走夹取而非 400」成立。观察：被审件 §二并列两份 launch，未点明默认装载的是 stq 版（结论不受影响）。

## 二、必补项（3 处小订正，不改判定）

1. **§二下放链行号归属**：`serve/config.py:154-160` 只覆盖 `answer-room` 专用分支；`fit-max-tokens` 经通用开关分支 `:175-178` 解析。应改为「answer-room 见 `:154-160`，fit-max-tokens 见通用开关分支 `:175-178`」。
2. **§三 grep 范围措辞**：代理仓根无 `config/` 目录；应改为实际范围（`gateway/`、`plugins/`、根 `config.json`/`config.json.example`）或补 `config-examples/` 检索。零命中结论本身经复核成立。
3. **§四总括句与建议口径的 0/−1 限定**：补限定——「chat/anthropic 路径请求 0/−1/缺省取余量；responses 路径 0/−1 在 `api/responses.py:620-622` 被拒，仅缺省（None）取余量」。建议口径（拟替代 v3 §4 第 4 项）须同步修改。

## 三、观察项（不构成必补）

- O-1：全域日志有 1 次 `shortened to` 正样本（`logs/sd1-mock-0100.log:4`，40000 → 32514），可作为夹取动作直接证据补记于 §1 #5。
- O-2：§二「现行 launch 配置」并列两份，未点明 `start-basalt.bat:32` 默认装载 stq 版。
- O-3：§三「launch 配置只有 … answer-room 等」——两份 0.12.0 launch 均未设 `answer-room`（取默认 `auto`，`service_core.py:396`）；「等」字兜底未失实，建议措辞改为「未设 answer-room，取默认 auto」。

## 四、结论

**有条件通过**：补完必补 1-3 后可入仓。夹取模型判定与两处口径订正与现读证据一致；被审件无把 000 侧未核实说法写成本机事实之处，fit 状态标注齐全。

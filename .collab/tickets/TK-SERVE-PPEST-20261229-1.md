# 施工票 TK-SERVE-PPEST-20261229-1：Basalt serve 超窗拒绝路径上报口径纠正（pp 真实计数 + est 打标 + 上限差值，P1）

- 票号：TK-SERVE-PPEST-20261229-1（**修订 1**，2026-12-29）——闭合 QA 审计件 `QA审计-TK-SERVE-PPEST-20261229-1-20261229` 的必补 B1-B4 ＋ 观察项 O-1..O-14；**设计决策位①-⑤ 一字未改**（QA 明判"无一条要改设计"），修订逐条落位见文末《修订记录（修订 1）》
- 日期：2026-12-29
- 席位：架构席起草（设计决策位①-⑤由本票裁定；施工席另派）
- 性质：缺陷修复（用户 2026-12-29 裁定：超窗拒绝时同一秒两个数，**修上报口径 P1，可本地改**：`context_no_room` 拒绝路径的 `pp` 改成真实 token 数，或明确打 `est` 标，并带上限差值；**判定逻辑不动**）
- 证据基线（**分两带，勿混读**）：
  - **引擎带**：`C:/Work/Projects/basalt-fork`，分支 `upgrade/v0.10.0`，`HEAD = a22ab8d04c51b1a57f366bfb6d63fc7ed9e10a70`。本票所有 `serve/**` 行号为该基线现读（38 枚逐条命中，0 失准）。运行目录 `runtime/basalt-v0.10.0-windows-x64/serve` 是指向该 fork `serve/` 的符号链接，故"运行目录行号"＝"fork 行号"（已核）。用户原引 0.7.2 行号（`prompt.py:53-56`、`handler_chat.py:123,256`）已漂移，不引用。
  - **网关带**：`C:/Work/Projects/token-ledger-proxy`，`HEAD = 9f56299`（`gateway/collector_proxy.py` 3694 行 / `tests/selftest_proxy.py` 4354 行）。前版票内网关行号是照 `9958094` 现读的；`9f56299`（TK-RESP-LEDGER）在其上方插行，把网关 8 枚前移（`_CTX_SLACK`/`_ROOM_RE`/`_FIT_RE`… +37；synth 腿 +56）、夹具 2 枚 +43（`150→193` / `155→198`）、指标 1 枚改指 → 本修订**已逐枚更新为 `9f56299` 现读**，订正表见文末《修订记录：B2》。
  - **行号失效时的定位法（三条 grep，任一行号漂移即以它为准）**：
    `grep -n "^_CTX_SLACK\|^_ROOM_RE\|^_FIT_RE\|^def _overflow_plan\|^def _anthropic_overflow\|^def _capture_upstream_error\|plan = _overflow_plan\|_absorb = bool" gateway/collector_proxy.py`；
    `grep -n "^FIT_SENTENCE\|^ROOM_SENTENCE\|^PATCH_SENTENCE" tests/selftest_proxy.py`；
    `grep -n "basalt_prompt_tokens_total\|basalt_prefix_cache_query_tokens_total" serve/prometheus.py`。
- 现读反面对照：`runtime/basalt-v0.10.0-windows-x64/serve.bak-20261221-official/`（官方 0.10.0 快照）与 fork 现役 `serve/` 逐字比对：`prompt.py`、`service_finish.py` **完全相同**；`service_core.py` **只差一处**（`:314` `fit_max_tokens: bool = False` → `True`，fork 的"默认贴合剩余空间"改动）。`done_line`/`prompt_tokens_seen` 区零差异。

---

## 一、背景

### 1.1 现象（用户原文，两例同型）

```
s1 done pp=184732/0c tg=0 end=error
error: engine reported … prompt (295914 tokens) leaves no room to answer in the context (262144); requests are never truncated
```
同型第二处（00:20:31）：`pp=242215/0c` / `prompt (394244 tokens)`，context 同 262144。

`184732 × 4 = 738,928` 是渲染后 prompt 的**字符数**——`pp` 走的是 `字符÷4` 的显示估算；括号里的 295914 是引擎**真实 tokenize 计数**。真值 295914 > 262144，引擎拒绝是正确行为；缺陷在**同一请求、同一对象上已知真值却打估算**。

### 1.2 现读锚点（引擎带 `HEAD a22ab8d04` ／ 网关与指标带 `HEAD 9f56299`，表内已逐行标注）

| 面 | 锚点（文件:行） |
|---|---|
| 估算式 | `serve/prompt.py:83-86` `PromptText.__len__` → `return max(1, len(self.text) // 4)   # not yet counted: a display estimate` |
| 真值落点 | `serve/prompt.py:73-81` `ids()`（`self.n = len(ids)`）；`:125-131` `set_counted`；`explain()` 的 `:156/159/162` 三处 `self.n = f[...]` |
| 拒绝构造函数 | `serve/prompt.py:37-40` `room_error(n, ctx)`；`:43-51` `overflow_error`；`:12` `CTX_SLACK = 8` |
| **拒绝发生点（本案）** | `serve/prompt.py:133-144` `settle(n, max_new, ctx)`：`:136` `room = ctx - CTX_SLACK - n`；`:137-139` `if self.clip and room < 1: raise room_error(n, ctx)` |
| 调用 settle 的地方 | `serve/engine/process_batch.py:34`（引擎已给出 n 之后）；`serve/prompt.py:149` `resolve` |
| 引擎先计数后 settle | `serve/engine/process_batch.py:30` `handle, n = self._hold_prompt(ids, embeddings)`；`serve/engine/process_slots.py:277-314`（`PROMPT <bytes>` → `T <tokens> <max_new>`；ERR → `:308-310` `request_err(err, ids.explain(err))`） |
| 何时进 batch 路 | `serve/engine/process_solo.py:52-55`（`getattr(self,"batch",0)` 时转 `generate_batched`）；`serve/engine/process.py:412` `self.batch = slots`；运行配置 `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json` `max-running: 8`、`max-context: 262144`、`port: 8787` |
| 为什么 clip 为真 | `serve/service_prompt.py:263` `PromptText(..., clip=unset or self.fit_max_tokens, ...)`；fork `serve/service_core.py:314` `fit_max_tokens: bool = True` |
| 同一实例 | `serve/service.py:197` `prompt, thought = ids, 0`（首轮 `prompt is ids`） |
| 拒绝被印成"engine reported" | `serve/service.py:421-426`（`except ValueError` → `finish="error"` → `:425` `print(f"[server] error: engine reported {e}")`）；`serve/service_raw.py:178` 同形 |
| done 行数值来源 | `serve/service_finish.py:101` `seen = prompt_tokens_seen(len(ids), last)`；`serve/service.py:577-585` finally → `_settle_request`；`serve/service_raw.py:229` 同一 sink |
| pp 格式串 | `serve/service_core.py:132` `pp = f"pp={prompt_total}/{t.get('cache_n') or 0}c"`；`:143` `groups = [pp, tg]`；`:146` `end=…` |
| `prompt_tokens_seen` | `serve/service_core.py:74-79`（`prompt_read` 仅在 `finish == "cancel"` 时用） |
| 控制台着色 | `serve/util/console.py:35` `_KEY = (?<!\S)[a-zA-Z][\w-]*=`；`:38` `_DONE`；`:153-167` done 行分派 |
| HTTP 报文出口 | `serve/handler.py:834-838`（`/v1/messages` 走 `anthropic_text()`，其余 `str(e)`）；`serve/handler_chat.py:310` |
| **网关正则依赖**（基线 `9f56299`） | `gateway/collector_proxy.py:2194` `_ROOM_RE = ^request exceeds the context window: prompt \((\d+) tokens\) leaves no room to answer in the context \((\d+)\);`；`:2195` `_FIT_RE`；`:2198-2229` `_overflow_plan`（锚不中 → `:2229` `return None`）；`:2232-2237` `_anthropic_overflow(n,c,m,orig)`（`"; %s"` 拼接在 `:2237`）；`:3227-3241` synth 合成腿（`plan = _overflow_plan(...)` 在 `:3227`）；`:2193` `_CTX_SLACK = 8`；`:2949` `_absorb = bool(cfg.get("absorb_engine_contract"))`（**现 `config.json` 无该键 → 假 → synth/absorb 腿当前不执行**） |
| 网关 parity 夹具（基线 `9f56299`） | `tests/selftest_proxy.py:193-195` `ROOM_SENTENCE` ＝与 `prompt.py:38-40` **一字不差**；`:198` `PATCH_SENTENCE`；`:187` `FIT_SENTENCE` |
| 上游台账捕获（基线 `9f56299`） | `gateway/collector_proxy.py:2349` `_capture_upstream_error`（只留 `error` 子键截断报文；`:2277-2286` `_upstream_error_config`；`config.json:14-15` `upstream_error_capture: true` / `max_bytes: 512`） |
| 总量指标（真值改真的落点） | `serve/prometheus.py:284-290`：`basalt_prompt_tokens_total` 在 `:287`、`basalt_prefix_cache_query_tokens_total` 在 `:290`（同吃 `prompt_tok`）；`basalt_prompt_seconds_total` 在 `:320`（`prompt_ms` 支，本票零变） |

### 1.3 根因（逐行，判决性）

1. `service_prompt.py:263` 造 `PromptText`（`clip=True`）；`service.py:197` 同一实例赋给 `prompt` 送进 `generate`；`process_solo.py:52-55` 因 `batch>0` 转 `generate_batched`。
2. `process_batch.py:30` 把整段文本 `PROMPT` 发给引擎，引擎回 `T 295914 <max_new>` → **n=295914 已在手**。
3. `process_batch.py:34` `ids.settle(295914, max_new, 262144)` → `prompt.py:136` `room = 262144-8-295914 < 1` → `:139` `raise room_error(295914, 262144)`。**报文里的 295914 是真值**。
4. 但 `self.n` 此刻仍是 `None`：`settle` 只在**成功**路径的 `:143` `set_counted(n, …)` 才写 `self.n`；抛出前没有写。
5. `service.py:422` `finish="error"` → `:425` 打 `error: engine reported …`（这句措辞是统一 `except ValueError` 的前缀，**不表示它来自引擎 ERR 行**——本案是 Python 侧 `room_error` 的文本）。
6. `service.py:577-585` finally → `service_finish.py:101` `seen = prompt_tokens_seen(len(ids), last)`：本案无 DONE 行（`last={}`），`prompt_read` 缺位 → 取 `len(ids)` → `prompt.py:83-86` 因 `n is None` 走 `max(1, len(text)//4)` = **184732**。
7. `service_finish.py:146-147` `done_line(...)` → `pp=184732/0c`、`end=error`。

**反证（为什么不是引擎 ERR 路径）**：若拒绝由引擎 `ERR context_no_room …` 回来，`process_solo.py:169-172` / `process_slots.py:308-310` 会先调 `ids.explain(err)`，而 `prompt.py:158-160` 对 `context_no_room` **会 `self.n = f["prompt"]`**，之后 `len(ids)` 即真值 → 不会出现"一行真一行估"。**只有 `settle()` 抛出的那一支**在拿到真值后没把它留在对象上。同一对象、两条路、一种设 n 一种不设 —— 这就是本缺陷的全部。

### 1.4 既有约束（不可回归，硬）

1. **判定逻辑零变**：`room < 1` 判据、`CTX_SLACK=8`、`_fit`（`service_prompt.py:332-352`）、`_settle_text_cap`（`service_think.py:67-90`）、`settle` 的 clip 分支与 `min(max_new, room)` 全不动。
2. **400 与报文零变**：`room_error`/`overflow_error`/`kv_room_error` 的字面**逐字节保持**，HTTP 状态 400 与 `error.type`/`error.code`/`error.param` 零变。
3. **网关正则契约零破**：`_ROOM_RE`（`collector_proxy.py:2194`，基线 `9f56299`）`^` 锚定且把 `context \((\d+)\);` 钉在同一句里；`tests/selftest_proxy.py:193` `ROOM_SENTENCE` 是跨仓 parity 夹具。
4. **成功路径日志零变**：既有 `done_line` 调用方（默认参数）输出逐字节不变（`tests/test_live_usage.py:70-89`、`tests/test_console_paint.py:106-127` 予以钉死）。
5. 仓外代码域纪律：引擎代码在 `C:/Work/Projects/basalt-fork`（另一 git 仓），本票不触 token-ledger-proxy 任何可执行文件。

---

## 二、目标与设计决策位

**目标**：超窗拒绝那一秒的两行**同源同值**——`done` 行的 `pp` 打引擎真实计数（不再打 `字符÷4` 估算），并在该行补 `ctx=` 与 `room=`（上限差值）；凡确实没有引擎计数的场合，`pp` 明确带 `est` 标记。判定逻辑、400 状态码、HTTP 报文串、网关正则契约全部零变。

### 决策位 ①：真实计数从哪拿 —— **`settle()` 入参 `n`，入口即记 `self.n = n`**

**裁定**：`serve/prompt.py:133` `settle()` 内、`room = ctx - CTX_SLACK - n` **之前**加一行 `self.n = n`（无论后面是否拒绝都记）；`room < 1` 分支抛前再记 `self.no_room_ctx = ctx`。`explain()` 的 `context_no_room` 支同样补 `self.no_room_ctx = f["context"]`（`:159` 之后）。

**"throw 点 `len(ids)` 可得吗"的正面回答**：**不可得**——`__len__`（`:83-86`）在 `n is None` 时走估算支，这正是缺陷；throw 点**可得**的是 `settle` 的形参 `n`（引擎 `T` 行给的计数）。所以修法不是"让 `len()` 变准"，而是"**把已在手的 `n` 先写到对象上**"，`len()` 随后自然准（`:84-85` 的 `if self.n is not None` 支）。

理由：
- **零成本**：`n` 已经是形参，是引擎 `T` 行给的真值（`process_batch.py:30` `_hold_prompt` 返回）。不需要再 tokenize、不需要跨对象传递。
- **与既有姿态一致**：`explain()` 在 ERR 路径今天就会 `self.n = f["prompt"]`（`prompt.py:156/159/162`）——本改只是让 `settle` 那一支做同一件事（§1.3 反证）。语义上 `n` 的文档义就是"引擎的计数"（`:68` 注释），成功与否不改变它是不是引擎的数。
- **备选甲（在 `run()` 或 `engine` 层捕获异常后再回填）**：多点回填，且 `_finish_request` 只能看到异常是否已冒到它手上——不在同一调用栈，需额外通道。否。
- **备选乙（抛异常后调 `ids.ids()` 兜底真值）**：对 295k token 的 739 KB 文本做一次**完整 Python tokenize**（毫秒级到秒级，且与引擎分词器/plain/cuts 口径可能分歧），只为打一行日志；而且与引擎的 295914 可能不等——正是本报要消除的"两个数"。否。
- **备选丙（无条件先 tokenize 再判）**：把权威计数从引擎搬到 Python，等于废掉 `PromptText` 的存在理由（"the engine tokenizes it (GENT) instead of the server"，`prompt.py:1-6`）。否。

### 决策位 ②：打标形态 —— **`est` 贴数字后缀；拒绝行在 `pp` 之后补 `ctx=` 与 `room=`**

**裁定（三形，逐字节钉死）**：

| 情形 | done 行形制（示例） | 触发 |
|---|---|---|
| 有引擎计数（含拒绝） | `[server] s1 done  pp=295914/0c  tg=0  end=error` | `n is not None` |
| 无引擎计数（真估算） | `[server] s1 done  pp=184732est/0c  tg=0  end=error` | 见下判据 |
| 拒绝且有真值 | `[server] s1 done  pp=295914/0c  ctx=262144  room=-33778  tg=0  end=error` | `no_room_ctx` 在场 |

- 标记词取 `est`，**贴数值后缀**（`pp=<数>est/<cache>c`），不取前缀式 `pp=est:295914`：粗正则 `pp=(\d+)` 在前缀式下**静默失配**（拿不到数），后缀式仍取到估数且明显带非数字尾巴（`est` 紧邻数字，读与 grep 都一眼可见）。不取 `pp_est=1` 另立一组：同一事实两处表示，把"这个数是估的"与数本身拆开，读者要拼。
- `est` 判据（与 `prompt_tokens_seen` 的取值分支持平，勿自行简化）：
  `est = (not tokens_known(ids)) and not (last.get("prompt_read") is not None and last.get("finish") == "cancel")`
  —— `tokens_known` 在 `prompt.py:167-169`（`ids` 为 id 列表时恒真，不标）；取消但已读到 `prompt_read` 时 `prompt_tokens_seen`(:74-79) 给的是真读入数，不标。
- `room` 是非空负值：`room = ctx - CTX_SLACK - ids.n`（本案 `262144-8-295914 = -33778`）。`ctx=` 一并打出来，让 `ctx - 8 - pp = room` 在现场可验，不必回翻启动横幅（`server.py:777` 的 `ctx=` 只在加载行出现）。两者**只在拒绝时出现**：`no_room_ctx` 只在 `settle`/`explain` 的 `context_no_room` 支设置，其时 `n` 必有值，故 `room` 永不是估算值。
- 位置：紧跟 `pp` 之后、`tg` 之前（`groups = [pp] + ([ctx]) + ([room]) + [tg, …]`），与它解释的那个数相邻；成功请求不插任何组，行形不变。
- 兼容面（已核，四条）：
  1. **仓内零日志解析方**：token-ledger-proxy 全仓（除 `.venv` / `.scratch`）按词界 `\bpp=(\d|est|prompt)` 收窄后只命中本票与 `.collab/outbox/PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v1.md` 引文（其余 200+ 条是 `app=` 类子串噪声）；basalt-fork 内 `pp=` 产出点两处：`service_core.py:132`（**done 行，本票所改**）与 `service_prompt.py:434`（`read` 进度行，`pp={done}` 另形，不涉本票）。
  2. **控制台着色零改**：`util/console.py:35` `_KEY` 只认 `key=` 形，`_DONE`（`:38`）只锚 `s<n> (done)` 与两空格尾串 → `184732est/0c` 作为值原样显示，`ctx=`/`room=` 自动按既有 key 着色（与 `tg=`/`ttft=` 同权）。
  3. **web 面零改**：`serve/web/*.js` 读 history 字段（`prompt_tokens` 等），不解析 done 行文本（grep `pp=` 零命中）。
  4. **既有测试零翻格**：新参数 keyword-only 带默认值，`tests/test_live_usage.py:70-89`、`tests/test_console_paint.py:106-127` 的逐字节断言原样 PASS。

### 决策位 ③：报文格式串 —— **改即破网关锚（`_overflow_plan` 退化为 fail-open 直通）；判：零改**

**结论（必读，先核后写）**：`room_error()`/`overflow_error()`/`kv_room_error()` 的 HTTP 报文文本 **一字不改**，上限差值只落在**日志行**（决策位② 的 `ctx=/room=`）。

依据（现读 `gateway/collector_proxy.py`）：
- `_ROOM_RE`（`:2194`）是 `^` 锚定**前缀**正则，且把 `context \((\d+)\);` 写死在匹配段内。任何在 `;` 之前插字符的写法（`prompt (295914 tokens, est)`、`context (262144, over by 33770)`、`(262144) over by 33770;`）都会让 `match` 失败 → `_overflow_plan`（`:2198`）走到 `:2229 return None`（A-2 fail-open）→ anthropic 面的 `_anthropic_overflow` 合成文案（`:2232-2237`，调用点 `:3227-3241`）与其上的 `absorb_synth_message` 问讯钩子、以及 `_FIT_RE` 的 fit 重放腿**静默退化为原样透传**。这就是"改报文必须核"的答案：**会破**，所以不改。
  - **限定（O-3，现读）**：`config.json` 现**无** `absorb_engine_contract` 键（`grep -c` = 0）→ `:2949 _absorb = bool(cfg.get(...))` 为假 → 上述 synth/absorb 腿**当前不执行**。所以"改即破"的**现行**后果为零，代价是**启用该键时的行为**＋**现在就在跑的跨仓夹具**（下条）。裁定（零改）不受影响：不赌一个"现在是关着"的开关。
- 第二条独立约束（**现行有效**，不依赖开关）：`tests/selftest_proxy.py:193-195` 的 `ROOM_SENTENCE` 与 `prompt.py:38-40` 一字不差，是跨仓 parity 夹具；报文一动，网关那份夹具立刻成"假真源"（测试仍绿却不再代表引擎），比破正则更隐蔽。
- 第三条：本条报文已被上游台账留痕（`_capture_upstream_error`，`:2349`；12-22 起 69 条 `upstream_error` 同句式，见 outbox 报告 §现象-5——此条计数由 outbox 报告转引，本席未逐条数账），改字会让历史报表与现役不可比。
- 差值也**不必**进报文：报文已自带上限与实测两个数（`(295914 tokens)` / `(262144)`），客户端自行相减；新增客户端可见字段＝改对外契约，无诉求支撑。
- **若用户日后仍要在报文带差值**（本票不做，列另票）：唯一安全插入点是 `requests are never truncated` **之后**（`_ROOM_RE` 只锚到 `;`，`match` 是前缀命中，尾部追加不受影响；`_FIT_RE` 亦无 `$` 锚）；须同时在 token-ledger-proxy 补 `_ROOM_RE` 钉测试并同步 `selftest_proxy.py:193` 的 `ROOM_SENTENCE`。不推荐：`_anthropic_overflow` 把整串 `orig` 拼进 anthropic 文案（`:2237` `"; %s"`），尾部追加会污染 anthropic 报文读感。

### 决策位 ④：落盘、备份、回滚、重启择时

**裁定**：
- **落点＝`C:/Work/Projects/basalt-fork`（git 仓）**，不是 `C:/Work/LLM/Basalt`。运行目录 `runtime/basalt-v0.10.0-windows-x64/serve` 是指向 `basalt-fork/serve` 的**符号链接**（`ls -la` 现读已核）→ 改文件即改运行态代码，**无拷贝步骤**，下次重启即生效。
- **备份不可用 `serve.bak-20261221-official` 做回滚源**：那是官方 0.10.0 快照，缺 fork 的 `fit_max_tokens=False→True` 改动（`service_core.py:314`，fork 提交 `69c11a5b4`/`a22ab8d04` 一带）——拿它覆盖会把 fork 的默认行为一起回退（`settle` 的 clip 分支届时不再走，连本票修的这条路径都变了）。该目录**只作 diff 参照**。
- **回滚＝git**：`git -C C:/Work/Projects/basalt-fork checkout -- serve/prompt.py serve/service_core.py serve/service_finish.py serve/tests/…`（或 `git revert <commit>`）＋重启 8787。落到 `.scratch/TK-SERVE-PPEST-20261229-1/before/` 留改动前 `sha256sum` 与 `git diff` 供事后比对。
- **提交**：由主理人裁定；**禁止 `git add -A`、禁 `git push`、禁建分支**（O-9 并入）。basalt-fork 现脏 **26 条**＝` M ops/bench_slots.py` ＋ 23 条 `?? ops/*` ＋ `?? .workbuddy/` ＋ `?? handoff/`（`serve/` 子树 **0 条**，本票基线干净，A7/A8 可判）；token-ledger-proxy 现脏 **256 条**（7 ` M` ＋ 249 `??`，含他席 `.collab/**` 产出与本票这份未跟踪件）→ 只 stage 本票文件、脏件零触；绝对计数会随他席在册产出漂移，故**避让判据以 A8 的"开工/完工快照前后 diff 为空"为准**，不以这两个数为准。
- **重启 8787＝部署动作，不在本票**：与"访问日志钩子激活"同窗，由用户择时。重启前不得再改 `serve/` 下同名文件（避免半写文件被加载）。重启本身重载 ~30B 权重，属分钟级停机＋KV/专家缓存清零，须在窗内预留。
- 进程纪律：施工期**禁杀/重启在岗 8787**（本票只改盘上文件、跑临时端口或纯单元测试）。

### 决策位 ⑤：判定逻辑与 400 状态码零变（负向硬门）

**裁定（一律零改，逐条可 grep）**：`prompt.py:12` `CTX_SLACK = 8`；`prompt.py:136-142` 的 `room` 算式、`room < 1` 判据、`min(max_new, room)`、`overflow_error` 分支；`prompt.py:37-51` 三个报文构造函数的字面；`service_prompt.py:332-352` `_fit`；`service_think.py:67-90` `_settle_text_cap`；`engine/process_batch.py:311-319`（slot 级二次判 `size()/slot_ctx`，其 `size()` 已是真值 `n + len(extra)`，`n` 来自 `_hold_prompt`）；`handler.py:834-838` 与 `handler_chat.py:310` 的 400 出口（状态码、`type`、`code`、`param` 全不变）。

唯一"行为面"侧移（须在回流件如实登记）：被拒请求的 `prompt` 计数从估算变真值，进入 `service_finish.py:104-106` 的 `account.totals["prompt"]`、`history["prompt_tokens"]`（`:129`）、以及 `serve/prometheus.py:284-290` 两枚计数（`basalt_prompt_tokens_total` :287、`basalt_prefix_cache_query_tokens_total` :290）（真值 295914 而非 184732）——**与"引擎回 ERR 的拒绝"路径今日行为一致**（`explain` 早就把真值记进 `self.n`）。这是纠正，不是新口径（见 §五 R2）。

---

## 三、范围边界

### 3.1 写域（租约）

- **允许写**（全部在 `C:/Work/Projects/basalt-fork`）：
  `serve/prompt.py`、`serve/service_core.py`、`serve/service_finish.py`、`serve/tests/test_live_usage.py`、`serve/tests/test_context_overflow.py`（新断言）；临时物 `.scratch/TK-SERVE-PPEST-20261229-1/**`（落在本项目仓根，不落 basalt-fork）。
- **禁止写**：`serve/engine/**`、`serve/service_prompt.py`、`serve/service_think.py`、`serve/handler*.py`、`serve/util/**`、`serve/web/**`、`serve/prometheus.py`、`ops/**`（既有脏件）、`runtime/basalt-v0.10.0-windows-x64/serve.bak-20261221-official/**`、`C:/Work/LLM/Basalt/**`、`C:/Work/Projects/token-ledger-proxy/**`（含 `gateway/`、`tests/`、`docs/`、`.collab/` 他席子域；本票自身这一件除外）、git 写操作（commit / 建分支 / **push** 均由主理人裁）。

### 3.2 精确改动清单

| # | 位置（现读行号） | 改法 |
|---|---|---|
| M1 | `serve/prompt.py:67-71` `__init__` | `self.n: int \| None = None` 之后加 `self.no_room_ctx: int \| None = None  # the context of a context_no_room refusal (the log's room figure)` |
| M2 | `serve/prompt.py:133-139` `settle` | `room = ctx - CTX_SLACK - n` **之前**插 `self.n = n   # the engine's count: kept even when the cap below is refused`；`raise room_error(n, ctx)` 之前插 `self.no_room_ctx = ctx`；`settle` docstring 补一句（"keeps the count on the object even when it refuses"） |
| M3 | `serve/prompt.py:158-160` `explain` | `self.n = f["prompt"]` 与 `return` 之间插 `self.no_room_ctx = f["context"]`（`context_overflow` 支 `:155-157` **不动**） |
| M4 | `serve/service_core.py:125-153` `done_line` | 签名尾加 keyword-only：`, *, est: bool = False, ctx: int \| None = None, room: int \| None = None`；`:132` 改 `pp = f"pp={prompt_total}{'est' if est else ''}/{t.get('cache_n') or 0}c"`；`:143` 改 `groups = [pp] + ([f"ctx={ctx}"] if ctx is not None else []) + ([f"room={room}"] if room is not None else []) + [tg]`（**两处同形 `is not None`**，勿写 `if ctx`——O-6：`ctx` 为 0 时会丢组，虽实态恒 >0）；docstring 补 `est`/`ctx`/`room` 各一句 |
| M5 | `serve/service_finish.py:101` 区 + `:146-147` | 顶部导入加 `CTX_SLACK, tokens_known`（自 `serve.prompt`）；`seen = …` 之后加：<br>`est = not tokens_known(ids) and not (last.get("prompt_read") is not None and last.get("finish") == "cancel")`<br>`_nr = getattr(ids, "no_room_ctx", None)`<br>`ctx = room = None`<br>`if _nr is not None and getattr(ids, "n", None) is not None: ctx, room = _nr, _nr - CTX_SLACK - ids.n`<br>`:146` 调用加 `est=est, ctx=ctx, room=room` |
| M6 | `serve/prompt.py:1-6` 模块 docstring；`service_core.py` `done_line` 注释 | 注明 `n` 在拒绝路径也保留；done 行新组只在拒绝/无计数时出现。**硬约束（B3）**：新增文字**不得出现** `request exceeds the context window` / `leaves no room` / `never truncated` 任一（含部分串），否则 A5 的 grep 判据自冲误红——改述为"the refusal wording"等即可 |
| M7 | `serve/tests/test_live_usage.py`、`serve/tests/test_context_overflow.py` | 见 §四 A1-A3 的断言臂 |

**显式禁改（负向清单，逐条可 grep）**：
- `prompt.py:38-40 / 45-51 / 56` 三个报文串字面（`git diff -U0 serve/prompt.py` 中这三句不得出现）；
- `prompt.py:12` `CTX_SLACK`；`prompt.py:136` 的 `room = ctx - CTX_SLACK - n` 算式；`prompt.py:137-142` 的分支条件；
- `service_core.py:146` `groups.append("end=" + …)` 的位置与字面；`:153` 的前缀 `[server] {slot_tag} done  `；
- `service.py:425` / `service_raw.py:178` 的 `error: engine reported {e}` 措辞（见 §五 R1）；
- `engine/process_batch.py:319` `raise room_error(size(), slot_ctx)`（已是真值，且不属文本路）；
- `collector_proxy.py:2194-2195` 两个正则（**本票不得改网关**；基线 `9f56299`）。

---

## 四、验收（机械判据）

> **分档声明（O-14）**：**A6 为重启窗挂账项，不阻断本票施工完成判定**——施工席按 A1-A5、A7、A8 收口并在回流件写"A6 待重启后补测"即完成；**禁**为凑 A6 去动宿主/重启 8787（重启＝部署动作，归主理人择时，见位④）。

- **A1 单元 · 拒绝后对象有真值**：`PromptText(tok, "x"*N, clip=True).settle(295914, 262144, 262144)` 抛 `ContextOverflow`；`str(e) == "request exceeds the context window: prompt (295914 tokens) leaves no room to answer in the context (262144); requests are never truncated"`（**逐字节**）；且 `p.n == 295914`、`len(p) == 295914`、`p.no_room_ctx == 262144`。（**纯静态单测**：`tok` 用现有 `ByteTokenizer`，`settle` 不真 tokenize，构造 295914 个字符零成本。）
- **A2 单元 · 拒绝行形制**：以 A1 的 prompt 起 `Service` 夹具（仿 `serve/tests/test_context_overflow.py:22-28` 的 MockEngine 写法），`contextlib.redirect_stdout` 捕 stdout，调 `_finish_request(st, path, ids=p, n=0, finish="error", cancel=<未置位的 threading.Event>, last={}, before=<engine.last>, reused0=None, prompt_ms0=None, arrived=<float>)`（**6 个必填关键字写全**：`st`/`path`/`before`/`reused0`/`prompt_ms0`/`arrived`；`admitted`/`kv_refused` 有默认可不传），得 `[server] s1 done  pp=295914/0c  ctx=262144  room=-33778  tg=0  end=error`（slot 号随测试夹具；`room = 262144-8-295914`）。
- **A3 单元 · est 形制与零回归**：`done_line(0, 184732, 0, "error", False, None, None, 0.0, est=True)` == `[server] s1 done  pp=184732est/0c  tg=0  end=error`；**不传** `est/ctx/room` 时，`tests/test_live_usage.py:70-89` 与 `tests/test_console_paint.py:106-127` 的既有逐字节断言全部原样 PASS（另 `tests/test_done_line_tallies.py` 5 处、`tests/test_parallel_slots.py:686` 亦零障——`done_line` 全仓 4 组调用点全为位置参，追加 keyword-only 不破）。
- **A4 全量测试（B1 订正）**：`cd C:/Work/Projects/basalt-fork && .venv-test/Scripts/python.exe -m pytest -q`（`pytest.ini` 已含 `serve/tests`）全绿。**注意**：`C:/Work/Projects/basalt-fork/.venv` **不存在**（`ls -d` 现读），现成解释器只有 `.venv-test/Scripts/python.exe`（Python 3.13.14 ＋ pytest 9.2.0）；`docs/building.md:123` 的 `.venv/bin/python` 是上游仓口径、在本 fork 不适用。等价写法：**任一能 `import serve` 且装了 pytest 的解释器**。改动**前**先跑一遍，把基线落盘到 `.scratch/TK-SERVE-PPEST-20261229-1/before/pytest-baseline.txt`（`.gitignore:19` 已忽略 `.scratch/`，不污 A8），前后 PASS 数差记入回流件。
- **A5 报文 parity（跨仓契约未破，B3 钉版）**：
  1. **主判据（diff 面，钉死为命令）**：`git -C C:/Work/Projects/basalt-fork diff -U0 serve/prompt.py | grep -E '^[+-][^+-]' | grep -cE 'request exceeds the context window|leaves no room|never truncated'` 读数 **== 0**（说明：只数真增删行，M6 新增的注释也不得含这三串——M6 硬约束见 §3.2；`grep -c` 无匹配时返回 0，须用 `|| true` 或 `wc -l` 承接，别让管道退出码误判）。
  2. **等价硬钉（hash 面，比 grep 更严）**：改动前后各取两枚哈希并等值——
     `sed -n '12p' serve/prompt.py | sha256sum`（`CTX_SLACK = 8`）与 `sed -n '37,56p' serve/prompt.py | sha256sum`（三报文构造全段：`room_error` 37-40、`overflow_error` 43-51、`kv_room_error` 54-56）。
  3. **夹具定位（基线 `9f56299`）**：`tests/selftest_proxy.py:193` 的 `ROOM_SENTENCE` **无需修改**（跨仓契约未破）。**旁证走 grep 支、不去跑网关测试册（O-13）**：`grep -c "leaves no room to answer in the context" serve/prompt.py tests/selftest_proxy.py` 与 `cmp` 两边字面即可；跑 `tests/selftest_proxy.py` 属跨仓执行且会在 proxy 仓产未忽略的 `.pytest_cache`（`.gitignore` 只含 `__pycache__`）→ 若确要跑，须 `python -B -m pytest -p no:cacheprovider` 并在回流件写明产物为零。
- **A6 实测（重启 8787 后，用户择时窗内；挂账项，见上方分档声明）**：发一次真超窗请求（prompt > 262136 tokens，拒绝发生在 `settle` 支：**首轮、`extra` 为空**，不耗 GPU）。判据：同秒两行 —— `error: engine reported … prompt (N tokens) leaves no room to answer in the context (262144); …` 与 `s1 done  pp=N/0c  ctx=262144  room=<−(N−262136)>  tg=0  end=error`；**两处 N 必须相等**（本案记录口径：`N=295914 → room=-33778`；`N=394244 → room=-132108`）；HTTP 400、`error.message` 与改前同字节。**若实测两处 N 仍不等 → 判不通过回炉**（说明还有第三条路径把估算带进 done 行，本票假设被推翻）。
  - **射程限定（O-4）**：本判据只在 `settle` 支成立。`engine/process_batch.py:319` 的 slot 级二次判是**另一面**：那里报文数 `size()=n+len(extra)`、done 行 `pp=n`，**多轮续写 `extra` 非空时两者本就可以不等**（见 §五 R4）——不是本票缺陷，也不进本判据。
- **A7 静态钉**：`git -C basalt-fork diff --stat` 只含 `serve/prompt.py`、`serve/service_core.py`、`serve/service_finish.py`、`serve/tests/test_live_usage.py`、`serve/tests/test_context_overflow.py`；`grep -n "engine reported" serve/service.py serve/service_raw.py` 命中数与改前相等。
- **A8 写域复核（B4 钉版：现脏工作区下可判定）**：
  1. **快照法（主判据）**：开工前、完工后各取一次**全量**快照 → `.scratch/TK-SERVE-PPEST-20261229-1/before/status-before.txt` 与 `.scratch/TK-SERVE-PPEST-20261229-1/after/status-after.txt`：`git -C C:/Work/Projects/basalt-fork status --porcelain` 与 `git -C C:/Work/Projects/token-ledger-proxy status --porcelain` 两份全文。判据＝**前后 diff 为空**（`diff before/status-before.txt after/status-after.txt` 无输出）。`.scratch/**` 已入 `.gitignore:19`（实测第 19-21 行为 `.scratch/` / `*.bak-*` / `.workbuddy/`），故本票的临时物不进 porcelain、不扰快照。
  2. **fork 侧**：`git -C basalt-fork status --porcelain serve/` 只列被改的 5 个文件；**既有脏件 26 条零触**（基线清单见下）。
  3. **proxy 侧**：现脏 256 条（7 ` M` ＋ 249 `??`）是**既有基线、非本票致因**。本票在该仓只允许动两处：这一件票文件（它是 249 条 `??` 之一，未跟踪件的**内容**改动不进 porcelain，该行恒为 `?? .collab/tickets/TK-SERVE-PPEST-20261229-1.md`）＋ `.scratch/` 临时物（已忽略）→ 快照前后 diff 必须为空，其余 255 条一字不动。
  - **fork 脏件基线清单（26 条，2026-12-29 现读，避让用）**：` M ops/bench_slots.py`；`?? ops/` 23 项 = `BENCH-UNIFICATION-PLAN.md`、`basalt_load.py`、`comfy_mem_watch.py`、`contend.csv`、`contend_watch.py`、`expert_coverage.py`、`expert_coverage_probe.py`、`prefill_probe.py`、`ref2v_cache/`、`ref2v_cache3/`、`ref2v_graphs.json`、`ref2v_graphs3.json`、`ref2v_graphs9.json`、`ref2v_mem.csv`、`ref2v_mem_3stage.csv`、`ref2v_result/`、`ref2v_run.py`、`ref2v_run3.py`、`ref2v_run9.py`、`ref2v_split.py`、`ref2v_split3.py`、`ref2v_split9.py`、`test_cond_nested.py`；`?? .workbuddy/`；`?? handoff/`。`serve/` 子树 **0 条**（A7/A8 基线可判）。
  - **proxy 侧**：以计数记（256 条＝7 M＋249 ??；具体名单随他席在册产出漂移，故**只作计数对拍、不列名单**，判据回到第 1 条快照 diff）。
  - 禁 `git add -A`、**禁 `git push`、禁建分支**（位④）。

---

## 五、残差与另票（不算本票缺陷，须在回流件原样登记）

- **R1** `error: engine reported {e}` 的前缀对"服务端 `settle` 拒绝"是**误导**（本案 295914 那条就是 Python 侧 `room_error` 的文本，不是引擎 ERR 行）。本票**不改**：日志词汇是外部可见面，改词无诉求支撑，且 outbox 报告已按此措辞向平台举证。如要改，另票，并同步 `.collab/outbox/PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v1.md` 的引文口径。
- **R2** 被拒请求的 prompt 计数进 `account.totals["prompt"]`（`service_finish.py:104-106`）、`history["prompt_tokens"]`（`:129`）与 `serve/prometheus.py:284-290` 两枚计数（`basalt_prompt_tokens_total` **:287**、`basalt_prefix_cache_query_tokens_total` **:290**，同吃 `prompt_tok`），本票后为**真值**（原为估算），且 `prompt_ms` 仍为 0/`None`（拒绝无 DONE 行 → `timings=None`）——把 `prompt` 与 `prompt_ms` 相除看吞吐的读法会被抬高的分母摊薄。"拒绝的请求是否该计入 prompt 总量"是既有口径问题（ERR 路径今日已计入），另票。
- **R3** 文本路径**不存在**用估算拒人的分支：`_prepare_text`（`service_prompt.py:248-267`）不做 `room` 预判，`_fit`（`:332-352`）只走 id 列表（`len(ids)` 即真实长度）。已核，无需动。
- **R4** `serve/engine/process_batch.py:311-319` 的 slot 级二次判 `room = slot_ctx - size() - SLOT_MARGIN`：`size()`（`:78-79`）= `n + len(extra)` 为真值，且 `:34` 的 `settle` 成功时已 `set_counted` 写入 `self.n` → done 行**不回落估算**。但**该支报文数 `size()` 与 done 行 `pp=n` 可不等**（多轮续写 `extra` 非空时）——这是**另一个两面不一致**，不是本票现象、本票不动（A6 判据已按 O-4 限定射程）；如要治，另票。
- **R5** 上游 0.10.1 若动 `prompt.py`，本票改动会冲突：落盘时把补丁与 `sha256sum` 记入 `.scratch/TK-SERVE-PPEST-20261229-1/`，升级时按此回放。
- **R6（O-1，登记不改）** `est` 会改**所有"引擎未计数即终止"的既有失败行**的文本：`EngineDied`、`ensure_loaded` 抛错、队列取消、计数前 `disconnect` 等 `n is None` 的 `end=error/cancel/disconnect` 行，从 `pp=<估>/0c` 变成 `pp=<估>est/0c`。这是决策位② 裁定的必然结果（凡无引擎计数即打标），属**对外可见日志面变化**，回流件须原样带出、并同步 outbox/运维口径；**不改**（改回"只在带 room 时打 est"会丢掉"这数是估的"标记，不取）。
- **R7（O-7 ＋ O-10，边角登记）** ①`errors.py:12-25` `split_err` 在引擎 ERR 字段非整数时退化为"无字段"，`explain()` 便不写 `self.n` → 该支 done 行会打 `est`（现引擎三码字段恒为整数，不可达；见 `tests/test_context_overflow.py:86` 同形）。②`prompt_tokens_seen` 的 `min(len(ids), reused+read)` 支在"文本 prompt 且 `n` 未设"时不可达（PT/PROMPT 计数早于读取），M5 的 `est` 判据因此无缺口；若日后有新引擎能"读前取消且给出 `prompt_read`"，须回看该判据。
- **R8（O-8，登记不改）** `_start_request` 与排队期的 `st["prompt_tokens"]=len(ids)`（`service_finish.py:18`、`service.py:154/187-189`）在 `settle` **之前**求值 → 拒绝请求在排队/读入瞬间的状态快照仍显示估算；瞬时值、请求一结束即被丢弃/覆盖，**不落盘、不进 history**。无需动。
- **R9（未复核项如实登记）** outbox 报告"12-22 起 69 条 `upstream_error` 同句式"由 outbox 转引，本席与 QA 均未逐条数账（存留台账侧）；不影响任一裁定。

---

## 六、施工序（建议，不强制）

1. **开工快照**（A8-1）：两仓 `git status --porcelain` 全文 → `.scratch/TK-SERVE-PPEST-20261229-1/before/status-before.txt`（fork 与 proxy 各一份）；三文件 `sha256sum` ＋ `git diff` 同目录。
2. **全量测试留基线**（A4／B1）：`cd C:/Work/Projects/basalt-fork && .venv-test/Scripts/python.exe -m pytest -q`，输出落 `.scratch/TK-SERVE-PPEST-20261229-1/before/pytest-baseline.txt`（记 PASS 数）。
3. M1→M5 最小改 → M6 注释（**三串禁入**，B3）→ M7 测试。
4. 逐条跑 A1-A5、A7；取改动后两枚 hash（A5-2）与完工快照 `after/status-after.txt`（A8-1）；写回流件（含：改动前后 PASS 数、diff 摘要、R1-R9 原样登记、A6 待重启后补测的挂账）。
5. 提交与重启 8787 由主理人裁（**禁 `git push`、禁建分支**）；A6 在重启窗内由主理人/QA 执行并回填本票。

---

## 修订记录（修订 1，2026-12-29）

依据：`.collab/audits/QA审计-TK-SERVE-PPEST-20261229-1-20261229.md`（判词「带条件通过（可施工，须先闭合 4 项必补）」，并明判**设计裁定本身无异议**）。本修订**只改票面可执行性与判据自洽，设计决策位①-⑤ 一字未动**。

### 必补 1→4 落位表

| 号 | 改在哪节哪几行（修订后行号） | 改了什么 |
|---|---|---|
| **B1** | §四 A4 条（L182）＋ §六 step 2（L218） | 命令由 `.venv/bin/python -m pytest -q` 改为 `.venv-test/Scripts/python.exe -m pytest -q`，并注「`.venv` 不存在（`ls -d` 现读）；现成解释器只有 `.venv-test/Scripts/python.exe`（3.13.14＋pytest 9.2.0）；`docs/building.md:123` 的 `.venv/bin/python` 是上游口径、本 fork 不适用；等价＝任一能 import serve 且装 pytest 的解释器」；基线 PASS 数落点钉死为 `.scratch/TK-SERVE-PPEST-20261229-1/before/pytest-baseline.txt`（`.gitignore:19` 已忽略） |
| **B2** | 票头「证据基线」两条带（L7-L13）＋ §1.2 表四行（L49-L52）＋ §1.4-3（L70）＋ 决策位③（L115 起，`:2194` 在 L120、限定在 L121、夹具在 L122、尾段 `:2237` 在 L125）＋ §3.2 禁改（L171）＋ A5-3（L187）＋ §五 R2（L204） | 网关 8 枚 ＋ 夹具 2 枚 ＋ 指标 1 枚逐枚更新为 `9f56299` 现读：`_CTX_SLACK` 2193、`_ROOM_RE` 2194、`_FIT_RE` 2195、`_overflow_plan` 2198-2229（`return None` 2229）、`_anthropic_overflow` 2232-2237（`"; %s"` 2237）、synth 腿 3227-3241、`_capture_upstream_error` 2349（`_upstream_error_config` 2277-2286）、`_absorb` 2949；夹具 `ROOM_SENTENCE` 193-195、`PATCH_SENTENCE` 198（＋补 `FIT_SENTENCE` 187）；指标改 `prometheus.py:284-290`（`basalt_prompt_tokens_total` **287**、`basalt_prefix_cache_query_tokens_total` **290**；票原引的 321 实为 `basalt_prompt_seconds_total` 的续行，现改记 `:320`）。**两条都做了**：既逐枚改号，又在票头加"网关带 `9f56299` / 引擎带 `a22ab8d04`"分带声明 ＋ 三条定位 grep ＋ 订正原因（前版照 `9958094` 现读、被 `9f56299` 插行前移 +37～+56、夹具 +43） |
| **B3** | §3.2 M6 行（L162）＋ §四 A5 条（L183-L187） | ① M6 增硬约束「新增文字不得出现 `request exceeds the context window` / `leaves no room` / `never truncated` 任一（含部分串）」；② A5 主判据钉成命令：`git -C … diff -U0 serve/prompt.py \| grep -E '^[+-][^+-]' \| grep -cE '…'` **== 0**（附"无匹配时 `grep -c` 返回 0、注意管道退出码"提示）；③ 追加等价硬钉（hash 面）：`sed -n '12p'` 与 `sed -n '37,56p' serve/prompt.py \| sha256sum` **前后等值**（写明行段依据：:12 `CTX_SLACK`；:37-40 `room_error`、:43-51 `overflow_error`、:54-56 `kv_room_error`） |
| **B4** | §四 A8 条（L191-L197）＋ 决策位④ 提交条（L133）＋ §3.1 禁止写（L151） | ① A8 由"proxy 仓 git status 零变更"改为**快照法**：开工/完工各取两仓 `git status --porcelain` 全量 → `before/status-before.txt` / `after/status-after.txt`，判据＝前后 `diff` 为空（`.scratch/**` 已 `.gitignore:19` 忽略，不扰快照）；② 钉出 fork 脏件**26 条实读清单**（含补列的 `?? .workbuddy/`、`?? handoff/`，`serve/` 子树 0 条）；proxy 侧现脏 **256 条**（7 M＋249 ??）只作计数对拍、不列名单（计数随他席在册产出漂移）；③ 补写**禁 `git push`、禁建分支**（位④ L133、§3.1 L151、A8 L197 三处，O-9 并入） |

### 观察项 O-1..O-14 收/不收

| 项 | 处理 | 落点 |
|---|---|---|
| O-1 | **收** | §五 新增 **R6**：`est` 会改所有 `n is None` 终止行（EngineDied／ensure_loaded 抛错／队列取消／计数前 disconnect），登记不改、回流件原样带出 |
| O-2 | 收（随 B2） | 仅行号订正，`_overflow_plan` docstring 与 `ROOM_SENTENCE` 字面不动 |
| O-3 | **收** | 决策位③ 首条加「限定（O-3，现读）」：`config.json` 无 `absorb_engine_contract` 键 → `:2949 _absorb` 假 → synth/absorb 腿**当前不执行**；「改即破」的现行后果为零，破的是启用时行为＋现在就跑的跨仓夹具 |
| O-4 | **收** | A6 加「射程限定」；§五 R4 补"`size()=n+len(extra)` 与 `pp=n` 可不等＝另一面、本票不动" |
| O-5 | **收** | §四 A3 注列全 `done_line` 4 组调用点（`service_finish.py:146`、`test_live_usage` 8 处、`test_console_paint:114`、`test_done_line_tallies` 5 处、`test_parallel_slots:686`），并写明"均位置参 → keyword-only 零破" |
| O-6 | **收** | M4 两处同形 `is not None`（`ctx is not None`）；A2 写全 6 个必填关键字并给夹具写法（仿 `test_context_overflow.py:22-28` ＋ `redirect_stdout`） |
| O-7 | **收** | §五 新增 **R7①**（`split_err` 字段非整数 → 不写 `self.n` → 打 `est`；现不可达，登记备查） |
| O-8 | **收** | §五 新增 **R8**（`_start_request`/排队期 `st["prompt_tokens"]=len(ids)` 在 settle 前求值，瞬时值不落盘，登记不改） |
| O-9 | **收** | 并入 B4：位④ ＋ §3.1 ＋ A8 三处写"禁 `git push`、禁建分支" |
| O-10 | **收** | §五 **R7②**（`min()` 支在本文本路不可达 → `est` 判据无缺口；日后新引擎须回看） |
| O-11 | 收（随 B2） | `"; %s"` 拼接改指 `:2237` |
| O-12 | **收** | B4 的 26 条清单补齐 `?? .workbuddy/`、`?? handoff/` |
| O-13 | **收** | A5-3 改「旁证走 grep 支、不跑网关测试册」；若确要跑须 `python -B -m pytest -p no:cacheprovider`（避免 proxy 仓产未忽略的 `.pytest_cache`） |
| O-14 | **收** | §四 首行加「分档声明」引块：**A6 为重启窗挂账项，不阻断施工完成判定**，禁为凑 A6 去动宿主 |

**不收项**：无（14 条全收：11 条改票面、3 条仅行号随 B2 订正）。

### 附带订正（非必补，读码自查所得）

- 决策位② 兼容面第 1 条原写"basalt-fork 内 `pp=` 只由 `service_core.py:132` 产生"→ 改记**两处产出点**（done 行 `service_core.py:132` 与本票不涉的 `service_prompt.py:434` `read` 进度行，另形），并补"按词界 `\bpp=(\d|est|prompt)` 收窄后只命中本票与 outbox 引文"的复核口径（与审计 §五 一致）。
- §五 新增 **R9** 把 outbox 转引的"69 条 `upstream_error`"如实登记为未复核项（审计 §六 同记）。

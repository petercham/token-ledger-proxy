# 错误体对照调查：同一客户端对 000 本机后端能压缩续跑、对本机 002:8080（`002终端`）却 400 打断的机制核查

- 调查席：errbody-compare-eng（工程师席，只读调查，第二轮）
- 日期：2027-01-01
- 性质：只读。**未修改任何现有文件**（含全部账本、配置、Basalt 运行时文件）；本件 `.collab/eng/ERRBODY-COMPARE-20270101.md` 为唯一新建文件。未重启/杀进程、未发请求、未回显任何凭据值。
- 源码基线：Basalt `C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/serve/`（在岗版本 0.12.0，launch `glimmer-1.5-30b-0.12.0.json`）；本仓反代 `gateway/collector_proxy.py`；账本 `.work/ledger/*-2027-01-01.jsonl`。
- 承接：上一轮 `.collab/eng/DIFF-0008-SWITCH-20270101.md`（本机窗口构成与「完全相同」冲突）与 `.collab/architect/PTL-SUMMARY-AGENT-20270101.md`（本机 PTL 链机制），本件只补「两条协议路径的 400 错误体差异 + 反代透传 + 客户端触发条件证实程度」，不重述窗口计数。

## 0. 结论先行

1. **两条路径的 400 错误体确实不同（已坐实，源码级）**：`/v1/responses` 超窗回 `{"error": {"message", "type": "invalid_request_error", "param": "input", "code": "context_length_exceeded"}}`；`/v1/chat/completions` 超窗只回 `{"error": {"type": "invalid_request_error", "message": <原句>}}`——**无 `param` 键、无 `code` 键**（不是 `code: null`，是键缺位）。差异只在超窗（`ContextOverflow`）这一类 400；`BadBody` 等其他 400 两路径同为两字段（见 §1.3）。
2. **反代对 400 错误体原样透传（已坐实，源码级）**：`collector_proxy.py` 主路 HTTPError 分支以 `self._send_fixed(e.code, e.headers, data)` 回样，`data` 为上游字节原值；唯一的改写腿是 `/v1/messages` 的 absorb 文案合成（不触 chat/responses），absorb fit 重放与 alias400 兜底重试只换请求体不改错误体。现行 `config.json`：`absorb_engine_contract` 缺位（=关）、`alias400_retry=true`、`upstream_error_capture=true`（512 字节截断）。L386 行无 `fit`/`model_retry`/`synth` 键，说明两腿均未对本单触发。
3. **L386 的路径字段：账本行本身不记请求路径**（`route` 键仅 `kind == "responses"` 的行才落，chat 行构造时不落，`collector_proxy.py:3081-3082`）；但路径可由三重证据定谳为 `/v1/chat/completions`：① gate-events 同秒准入行 `route=/v1/chat/completions, stream=true, fp=31acd3ee`（seq=129103）；② L386 的 `upstream_error` 只有 `type`+`message` 两键——若经 responses 路径，捕获腿 `_capture_upstream_error` 会保留 `error` 子对象全键（含 `param`/`code`），不会只剩两键；③ L386 行无 `route` 键本身即 chat/messages 形（responses 行恒带）。
4. **「客户端必须看到 `code=context_length_exceeded` 才触发应急压缩」——本机材料不证实，且有反向倾向证据**：PTL 调查件 §A 冻结为 7 链（WS-old 5 + WS 1 + MAIN 1，PTL 调查时点快照）；截至 2027-01-01 03:14 现读，运行时 `[PTL] Detected` 行已增至 11 行（WS 6 + WS-old 5，MAIN 无直接 Detected 行），计数随运行时增长、非稳定事实，下文链数一律按冻结快照或现读时点表述。已观测 PTL 链出自本机 WorkBuddy 会话，其 `models.json` 唯一本机条目 url 为 `http://127.0.0.1:8080/v1/chat/completions`（chat 路径、无 code）；`[PTL] Detected input-length error` 行引用的判别内容是上游 `message` 文本（room/overflow 句式），非 `code`。但本机日志行不带 route 字段、未与账本行逐一对号，客户端判定代码不在本机磁盘上，故「以 message 文本/400 状态判别」仍属强倾向推断而非单行级定谳（见 §3）。
5. **最可能假说（排序第 1）：000 侧转投后先收到带 code 的 400、再由 PTL 应急压缩换小历史重发**——但它依赖两个未证前提：(i) 000 侧 `000本机模型` 走 `/v1/responses` 透传（本机无该条目定义）；(ii) 客户端 PTL 判别确以 `code` 为必要条件。本地证据强度：机制链（400 后压缩）强、协议差异强、触发判别口径弱。排序与证据强度见 §4。

## 1. Basalt 两条路径的 400 错误体（逐字段对照）

### 1.1 超窗 400 的共同源头

`serve/prompt.py` 的 `settle()`（:144-153）是两路径共同的超窗判定：`room = ctx - CTX_SLACK(8) - n`；`clip`（fit-max-tokens 开或 max_new 未设）且 `room < 1` → 抛 `room_error(n, ctx)`；否则 `max_new > room` → 抛 `overflow_error(n, max_new, ctx)`。两者均为 `ContextOverflow(ValueError)` 子类，`str(e)` 即账本 L386/L43 所见的 `request exceeds the context window: prompt (N tokens) leaves no room …` / `prompt (N tokens) + max tokens (M) exceeds …` 句式。**分叉不在判定，在渲染**：

### 1.2 逐字段对照表（超窗 400，HTTP 400）

| 字段 | `/v1/responses` | `/v1/chat/completions` | 依据 |
|---|---|---|---|
| 触发代码点 | `handler_chat.py:277`（`_responses_prepare` 的 `svc.prepare` 捕获 ValueError → `ResponsesError(str(e), "input", "context_length_exceeded" if "context" in str(e) else None)`）；另有 `handler_chat.py:138`（primed 阶段）与 `:149`（非流式 collect 阶段）同形捕获 | `handler_chat.py:62` `svc.prepare` 抛 ValueError **不捕获**，冒泡到 `handler.py:867-873` 的通用 `except ValueError` | 现读源码 |
| HTTP 状态 | 400（`ResponsesError` 默认 `status=400`） | 400 | `serve/api/responses.py:51`；`handler.py:873` |
| `error.message` | 上游原句（`str(e)`） | 上游原句（`str(e)`） | 两路径同源 |
| `error.type` | `"invalid_request_error"`（`ResponsesError` 默认 `kind`） | `"invalid_request_error"` | `responses.py:51`；`handler.py:873` |
| `error.param` | `"input"`（恒） | **键缺位** | `handler_chat.py:277` 等三处传 `"input"`；`handler.py:873` 构造体只有 type/message |
| `error.code` | `"context_length_exceeded"`，**条件**：仅当 `str(e)` 含子串 `"context"` 时；否则 `None`（键在、值为 null） | **键缺位** | `handler_chat.py:277` 的条件表达式；`handler.py:873` 无此键 |
| `code` 实际取值（超窗两句式） | 恒为 `"context_length_exceeded"`：room_error / overflow_error 文案均含 `"context"` 子串（`prompt.py:40-49`） | 无 | 文案含 `"context"` 逐字核对 |
| 顶层形状 | `{"error": {...}}` 四字段 | `{"error": {...}}` 两字段 | `responses.py:59-60` `error_body()`；`handler.py:873` |

要点：

- **chat 路径不是「code 置空」，是「键根本不存在」**。任何按 `error.code == "context_length_exceeded"` 判别的客户端代码，在 chat 路径上读到的是 `undefined`/`None`（缺键），在 responses 路径上读到的是字符串或 `null`。`serve/api/responses.py:48-56` 的 `ResponsesError.body()` 经 `error_body()` 恒序列化四字段（`param`/`code` 键恒在，值可为 `None`）。
- **responses 的 `code` 判别是字符串包含启发式**（`"context" in str(e)`），不是类型判别：`_responses_prepare` 捕获的是全部 `ValueError`（含「image without vision」类），只要文案含 `"context"` 就标 `context_length_exceeded`。超窗两句式天然命中，故本案 responses 超窗恒带 code——但「code 存在」与「超窗」在该路径上是启发式绑定，不是严格等价。
- 流式 chat 路径：超窗在 `primed`（`handler_chat.py:71`）阶段即抛（生成器首拉），在 SSE 头发出前冒泡到同一 `handler.py:873`，故流式/非流式 chat 的超窗错误体一致（L386 的 gate-events 行 `stream=true` 亦属此形）。

### 1.3 非超窗 400 的对照（边界澄清）

| 类别 | `/v1/responses` | `/v1/chat/completions` |
|---|---|---|
| `BadBody`（请求体不可解析等） | `handler.py:863-864`：`responses_error_body(str(e))` → 四字段，`param=None`、`code=None` | `handler.py:866`：`{"error": {"type": "invalid_request_error", "message": str(e)}}` 两字段 |
| `EngineError` | `handler.py:858`：`responses_error_body(..., "server_error", code="server_error")`，HTTP 500 | `handler.py:860`：`{"error": {"type": "server_error", "message": ...}}`，HTTP 500 |
| 404 未知 URL | — | `handler.py:852-853`：`{"error": {"type": "invalid_request_error", "param": None, "code": "unknown_url", "message": ...}}`（chat 家族 404 恰带 code，与超窗 chat 400 的无 code 形成反差） |

即：**「chat 无 code」是超窗 400（`except ValueError` 兜底）专属**；`handler.py:866/873` 两处泛化兜底确实只回 `{"type", "message"}`，与任务背景线索一致。反之 responses 路径除 `ResponsesError` 自带四字段外，通用 `except ValueError`（`handler.py:868-869`）也走 `responses_error_body(str(e))`（`param=None`、`code=None`）——responses 只有经 `handler_chat.py` 三处显式捕获的超窗才带 `code=context_length_exceeded`。

## 2. 本仓反代 `collector_proxy`：透传结论

### 2.1 透传主路

- 主路分发：`do_POST` 定义于 `collector_proxy.py:2927`，分发在 `:2965-2981`（三路径不在分流集合内者走 `_pass_post`，三路径并入同一主路 gate + 单账本行），`kind` 仅用于取用量解析与账本 `route` 落键（见 §2.3），**不分叉错误体回样**。
- 上游 HTTPError 回样：`except urlerr.HTTPError` 外层分支（`:3244-3295`）取 `data`（首发字节复用/重试终局取 `first_body` 首发字节，见 `:3252-3260`；否则 `e.read()`），经 `:3295` 的 `self._send_fixed(e.code, e.headers, data)` 回样；`_send_fixed`（`:2744`）以原状态码、原头（`_clean_headers` 清洗后）与原 `data` 字节发送。**错误体字节原样透传**（仅头清洗，不动 body）。
- 非 HTTPError 的上游非 200 直接读路径：`:3191` `data = resp.read()` 后 `:3193` `self._send_fixed(resp.status, resp.headers, data)` 回样；`:3228-3243` 仅为非 200 的账本记账/报文捕获段，不回样。

### 2.2 全部改写/重放腿（逐一排除对本单的适用）

| 腿 | 位置 | 改什么 | 是否触 chat/responses 的 400 错误体 |
|---|---|---|---|
| absorb fit 重放 | `:3116-3127` | 命中 `_FIT_RE` 且 `room >= 1` 且请求体有 int max 字段且现值 > room 时，改写请求体 max 字段后单发重放；账本落 `fit` 键（`:3127`） | **不改错误体**；room_error（`_ROOM_RE`）只产生 `("synth", ...)` 计划，不重放。且现行 `absorb_engine_contract` 缺位 = 关（`bool(cfg.get(...))`），本单未进此腿 |
| absorb synth 文案合成 | `:3265-3281` | 仅 `kind == "anthropic"`（`/v1/messages`）：改 `obj["error"]["message"]` 为 Anthropic 两句式，账本落 `synth=true`（`:3281`） | 不触 chat/responses |
| alias400 入口改写 | `:3002-3008`（判定与改写）＋ `:3031-3032`（单次编码） | 仅 `kind == "openai"`：改写请求体 `model` 为 canonical（账本落 `model_alias`） | 不改错误体 |
| alias400 兜底重试 | `:3128-3168` | 仅 `kind == "openai"`、fit 未命中时至多重试 1 次；双 400 时**回样取首发 `first_body` 字节**（外层 `:3252-3260`），捕获取终局字节 | 回样字节仍为上游原值（首发），不改写 |
| `_pass_post` 死腿 | `:2839-2926`（函数全段；内含 `/v1/responses` fit 重放分支 `:2872-2915`） | `/v1/responses` 的 fit 重放分支（已注释为死腿：do_POST 已将 responses 并入主路） | 现行不可达 |

结论：**本机 8080 对 chat/responses 的 400 错误体不做任何归一化或注水**——客户端收到的就是 Basalt `handler.py` / `handler_chat.py` 的原始字节。`_capture_upstream_error`（`:2383-2400`）只读截断（`upstream_error_max_bytes=512`）后保留 `error` 子对象入账本，不回写客户端。

### 2.3 账本路径字段

- `rec` 构造（`:3078-3082`）：`if kind == "responses": rec["route"] = path`（`:3081-3082`）——**仅 responses 行落 `route`**；chat/messages 行不落任何路径键。`method` 键亦仅 401 reject 行（`:2952-2954`）与网关 GET 行（`:2531`）带。
- 因此账本内 chat 与 responses 的可区分面只有：`route` 键有无 + `upstream_error` 内键集（responses 超窗恒含 `param`/`code`，chat 超窗恒不含）。L386 无 `route` 键 + `upstream_error` 仅 `type`/`message` → 与 chat 形完全吻合；gate-events 准入行另有 `route=/v1/chat/completions` 独立坐实。

## 3. L386 路径字段结论（复核）

L386 原行（`.work/ledger/requests-2027-01-01.jsonl` 第 386 行，现读）：

```json
{"ts": "2027-01-01 00:08:18", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (268247 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "prompt": 268247, "gen_ms": 94, "new_prompt": 268247, "cached": 0, "gen": 0, "seq": 1157897}
```

- **账本行无 `route`/`method`/`path` 字段**（上一轮 DIFF §1.1 已记，本件复读确认）。按 §2.3 构造规则，缺 `route` 本身即非 responses 行。
- **路径定谳 = `/v1/chat/completions`**：gate-events 同秒行 `{"event": "admitted", "ts": "2027-01-01 00:08:18", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 129103}`（三元组与 L386 逐字一致）；且 `upstream_error` 两键形与 chat 兜底体字节对等（§1.2）。
- 行内无 `fit`/`model_retry`/`synth` 键，与 §2.2 的腿适用性一致（absorb 关、room_error 不重放）。
- 账本里区分两条协议的唯一稳定判据：**`route` 键有无**（responses 恒有、chat 恒无）。凡需按协议分流统计的分析，须以此键而非 `upstream_error` 键集（后者受 512 字节截断与捕获开关影响）。

## 4. 客户端 PTL 触发条件：已证实 / 未证实

### 4.1 已证实（本机日志 + 源码）

- **PTL 应急压缩的触发链形制**（PTL 调查件 §A 冻结快照，7 链：WS-old 5 + WS 1 + MAIN 1；截至 2027-01-01 03:14 现读运行时 Detected 行 11 行（WS 6 + WS-old 5），新增行形制与冻结链一致，但计数随运行时增长、非稳定事实）：引擎回 400 后客户端日志出现 `[PTL] Detected input-length error … <上游 message 原句>` → `ptlRetryCount=0/3` → `Phase A begin: compactAndSummarize(force=true)` → `[Compact] … tokenCount=X/262144 (Y%, threshold=90.0%), force=true, compactType=emergency-auto, trigger=ptl` → 摘要 Agent（`cli` auto → `hy4.1-flash`）→ `Summary Agent succeeded: N estimated tokens` → `Compression complete` → 续派。发前自检门槛 90% 因客户端自数与引擎真值差约 3.5 倍永不触发（PTL 调查件与任务背景一致，本件未重查客户端自数代码——客户端源码不在本机磁盘）。
- **`[PTL] Detected` 行引用的是 `message` 文本**：截至 2027-01-01 03:14 现读的 11 行运行时 Detected 行原文均为 `prompt (N tokens) + max tokens (M) exceeds …` 或 `prompt (N tokens) leaves no room …` 句式，即上游 `error.message` 的逐字回显；Detected 运行时行内未见任何 `code` / `param` 的引用（限定为 Detected 运行时行；日志中 `context_length_exceeded` 等命中另为调查期工具回显/讨论笔记，非运行时行）。
- **本机已观测 PTL 链的客户端走 chat 路径**（强倾向）：冻结快照 7 链（现读 11 行 Detected）出自本机 WorkBuddy 会话（`C:\Users\AI-Space002\.workbuddy\logs\2026-12-31\`，会话 `0015d6d4-…`），本机 `models.json` 唯一本机条目 `002本机模型` 的 url 为 `http://127.0.0.1:8080/v1/chat/completions`；经本机 8080 的 chat 400 错误体无 `code`（§1.2）。即：**本机已观测到的 PTL 触发，发生在「无 code 的 chat 400」之后**。此为对「必须看到 code 才触发」假说的反向倾向证据。

### 4.2 未证实 / 缺什么

- **客户端判定代码不在本机**：WorkBuddy 5.14.2 客户端二进制/源码不在本机磁盘（本机只有日志与 models.json）。日志行不带请求 `route` 字段、未与账本行逐一对号（PTL 调查件 §B 只做了窗口级核查），故「冻结快照 7 链（现读 11 行 Detected）的每一条都对应 chat 路径 400」未达单行级定谳——是「本机条目唯一为 chat + Detected 引 message 文本」的双重倾向，而非逐单对号。
- **「必须看到 `code=context_length_exceeded` 才触发应急压缩」——无任何本机材料证实**。本机全部材料（日志、源码、既有调查件）对触发判别口径的证据只有 message 文本回显；既有证据件 `.collab/evidence/gateway-absorb-contract-patches-20261208.md:37` 曾把「OpenAI 路径 `error.code == "context_length_exceeded"`」列为 0.7.1 测试钉死面，但 OPS-1208-GWABSORB 票 §②-0-7 已裁定该钉落点为 responses 分支专属、chat 溢出体今天无 code（真机＋源码双路证伪），故该条不可作 chat 触发判别的依据。
- **000 侧材料全缺**：000 客户端日志、000 侧 `models.json` 中 `000本机模型` 的 url（是否 `/v1/responses`）、00:08:42–00:08:43 的 PTL 链原文均不在本机（上一轮 DIFF §3 订正口径：原始材料面 `docs/`、`gateway/`、`tests/`、`.work/ledger/` 与本机 `models.json` 0 命中，`.collab/` 内仅为本案文书自述/转述引用；`C:\Users\AI-Space002\.workbuddy\logs\2027-01-01\` 仅含 `sdk/` 子目录，无工作区日志）。000 客户端在另一台机器，本机磁盘上不存在其日志——确认无误。

## 5. 假说排序

| 排序 | 假说 | 本地证据 | 证据强度 | 需 000 料定谳的具体字段 |
|---|---|---|---|---|
| **1** | (b) 000 侧转投 `000本机模型` 走 `/v1/responses` 透传，先收到带 `code=context_length_exceeded` 的 400，客户端 PTL 判别命中 → 应急压缩换小历史重发（99,233 是压缩后计数），故「同一任务」成功而 002 侧 chat 400 无 code 未触发 | 协议差异已坐实（§1）；400 后压缩链机制已坐实（§4.1）；L386 路径 chat 已坐实（§3） | 中：机制两端强，中间环节「客户端以 code 判别」**无直接证据且有反向倾向**（§4.1 本机冻结快照 7 链（现读 11 行 Detected）在无 code 的 chat 400 后触发） | 000 侧 `models.json` 中 `000本机模型` 的 `url`（`/v1/responses` 与否）；00:08:18–00:08:43 客户端日志 PTL 链原文（`[PTL] Detected` 行、压缩前后 tokenCount、`Summary Agent succeeded` 估算数）；00:08:43 请求的端点与回执 |
| **2** | (a) chat 路径错误体缺 `code` → 客户端不识别 PTL → 不压缩 → 打断；000 侧成功因其后端错误体带 code | 同上协议差异；但与 §4.1 反向倾向直接冲突：本机客户端在 chat 400（无 code）后多次触发 PTL（冻结快照 7 链；现读 11 行 Detected） | 弱-中：若成立须解释本机已观测链为何触发；除非 000 侧客户端版本/判别路径与本机 5.14.2 不同 | 同第 1 项 + 000 侧客户端版本（与本机 5.14.2 是否同版）；客户端 PTL 判别代码或日志中 code 判别痕迹 |
| **3** | (c) 压缩由用户手动触发或其他非错误驱动路径（用户在 000 侧手动压缩/新开会话后发小历史），与 400 错误体无关 | 无正向证据；用户 02:59 澄清称「改选后顺利压缩上下文并完成任务」，未述手动压缩 | 弱：不能排除，但无任何日志支持 | 000 侧 00:08:18–00:08:43 客户端日志（手动压缩/新会话标记、compactType/trigger 字段——手动形应为非 `emergency-auto`/`trigger=ptl`） |
| **4** | (d) 其他：000 侧 `000本机模型` 实际走云端或其他后端（非本机 Basalt），其 400/压缩行为与本机引擎无关；或 00:08:42–00:08:43 数值取自摘要腿而非主模型腿（上一轮 DIFF 排序第 2 的子情形） | PTL 摘要恒解析 `hy4.1-flash`（云端默认标记）已坐实（PTL §A）；`000本机模型` 定义来源未知 | 中-弱：摘要腿归属倾向有机制支持，端点归属无证据 | 000 侧 `models.json` 全文（`000本机模型` url 与 max*）；00:08:43 调用的 `AgentManager.getModel` 解析行与实际端点 |

排序说明：第 1 与第 2 的区分只在「000 侧是否先收到过一次带 code 的 400」——若 000 侧日志无 00:08:18 前后的任何 400/PTL 链而直接出现压缩后小历史，第 1 降级、第 3/4 上升。**无论排序如何，「客户端以 code 判别」这一关键点本机无法定谳**；本机证据反而倾向判别基于 `message` 文本或 400 状态。若 000 侧日志证实判别基于 message 文本，则两路径差异与本案无关，机制须回到上一轮 DIFF 排序第 1（400 后压缩，与协议无关）——届时「为何 002 侧 11 分钟无跟进」的问题另有答案空间（如远程客户端等待输入/版本差异，PTL 调查件 §未决）。

## 6. 本机可修面初判（未实施，需架构席设计）

- **可修面存在**：把 `/v1/chat/completions` 的超窗 400 补上 `param`/`code`（即在 `handler.py:873` 的 `except ValueError` 分支按 `ContextOverflow` 类型或 `"context" in str(e)` 启发式补四字段体），可使 chat 路径错误体与 responses 对齐，消除「同一客户端两条路径判别不一致」的结构性风险。
- **影响面初判**：① 该面在 Basalt 上游仓（`C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/`），非本仓代码；本仓 `collector_proxy` 对 chat 400 纯透传（§2.1），改 Basalt 后本仓零改动即可生效。② 既有硬裁定 `DEC-HOST-20261208-NAS-CONTRACT-FROZEN`（2026-12-08）曾冻结「网关侧给 chat 注入 code」的指示（OPS-1208-GWABSORB 票 §H-2）——**网关侧注入已撤回**，但 Basalt 引擎侧自带 code 属另一射程（引擎原生形态），是否与 NAS 契约冲突须架构席重新裁量（NAS 消费方是否按 chat 错误体键集断言）。③ 反代 `tests/selftest_proxy.py:203` 已有 responses 四字段夹具；chat 侧若改需新增对等断言。④ 若客户端判别实为 message 文本（§4.1 倾向），补 code 对本案无疗效——修复价值取决于 §4.2 未决项，**不应在本案证据未定谳前施工**。
- **标注：仅初判，未实施；需架构席设计（射程、NAS 契约复核、客户端判别口径索取）后再开票。**

## 7. 边界

- 本件只回答「两条路径错误体差异、反代透传、L386 路径、PTL 触发条件证实程度、假说排序」，**不判定 000 侧转投是否成功**（本机无记录）。
- 「客户端必须看到 code 才触发应急压缩」本件结论为：**本机材料不证实，且有反向倾向证据**；定谳需 000 侧客户端日志（§5 第 1/2 项索取字段）。
- 写入面自证：仅新建本件；未触及仓内任何既有文件、账本、配置、Basalt 运行时文件。

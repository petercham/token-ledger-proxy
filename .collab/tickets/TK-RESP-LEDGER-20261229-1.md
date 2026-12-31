# 施工票 TK-RESP-LEDGER-20261229-1：/v1/responses 纳入网关台账与排队闸（PassThrough 漏账缺陷修复，P1）

- 票号：TK-RESP-LEDGER-20261229-1
- 日期：2026-12-29
- 席位：架构席起草（设计决策位①-⑤按本票裁定；施工席另派）
- 性质：缺陷修复（用户 2026-12-29 裁定：「responses 协议走 http://127.0.0.1:8080/v1 + openai-responses，这条主路从未入账」＝明确网关缺陷 P1）
- 证据基线：`git HEAD = 9958094`；本票行号均为 2026-12-29 现读 `gateway/collector_proxy.py`（3638 行）读数；引擎真源 `C:/Work/LLM/Basalt/runtime/basalt-v0.10.0-windows-x64/serve/api/responses.py`（现役 v0.10.0，非 .bak）。

## 一、背景

网关 8080 只把 `/v1/chat/completions`（kind=openai）与 `/v1/messages`（kind=anthropic）纳入「闸 + 台账」主路；`/v1/responses` 在 `do_POST` :2881 分流处落入 `_pass_post`（:2768 注释「non-chat endpoints … relay, no ledger row」；:2897 唯一调用点），**不记台账、不经 max_inflight 排队闸、不做 upstream_error 捕获**。若客户端走 Responses 协议（`base_url=http://127.0.0.1:8080/v1`，OpenAI Responses 客户端），该主路用量完全不入账、并发不受闸约束——属净漏账，非功能增强。

### 1.1 现读锚点（2026-12-29，`git HEAD 9958094`）

| 面 | 锚点 |
|---|---|
| 鉴权顶闸（覆盖全 POST，先于分流） | :2860-2880（`_AUTH_ALLOW` / `_auth_ok`，401 落 `rejects-<day>.jsonl` 带 `route`） |
| 路由分流三元组 | :2881 `if path not in ("/v1/chat/completions", "/v1/messages"):` → :2888 `_gate_query(path)`（门无命中=None）→ :2897 `return self._pass_post(body)` |
| kind 决策 | :2898 `kind = "anthropic" if path.startswith("/v1/messages") else "openai"` |
| 入口别名改写门 | :2918 `if kind == "openai" and _retry_config(cfg):`（`_rewrite_predicates` 内另有 `path != "/v1/chat/completions"` 双保险） |
| 上游 key 兜底头 | :2927-2935（`auth` 优先；`elif key and kind == "openai"` Bearer；`elif key and kind == "anthropic"` x-api-key） |
| stream_options 补键（改请求体） | :2940 `if cfg.get("force_include_usage") and kind == "openai" and req_obj.get("stream") is True:` — **唯一改 openai 请求体的常态腿**（config 现值 `force_include_usage: true`） |
| 排队闸 | :2951 `_gate_params(self.cfg_path)`；:2988 `self.gate.acquire(...)`（:2965-2990 心跳 `_gate_beat` / `_gate_event` 写 `gate_events`）；:3212-3213 `finally: self.gate.release()` |
| 台账行构造 | :2994-2996 `rec = {ts, src:"proxy", model, key, fp, ip}`（`fwd` 追加 :2997-2999）；:3004-3005 `model_alias` |
| 400 预读条件 | :3013 `if ((_absorb or (kind == "openai" and _retry_config(cfg))) and first.code == 400 …)` |
| usage 读法 | :3118 `usage_from_sse(parse_body, kind)`；:3124 `usage_from_anthropic(obj) if kind == "anthropic" else usage_from_openai(obj)`；纯函数 :2093 `usage_from_openai` / :2100 `usage_from_anthropic` / :2106 `usage_from_sse` |
| anthropic 400 synthesis | :3169 `if (_absorb and e.code == 400 and kind == "anthropic" …)` |
| 行收口 | :3202 `gen_ms`；:3204 `queue_wait_ms`；:3205 `new_prompt = prompt - cached`；:3206-3207 `decode_tok_s`；:3208 `CANON_INT` 补零；:3210 `self.recorder.write(rec)`（Recorder.write 自动补 `seq`） |
| `_pass_post` 现状 | :2768 起；:2788-2792 注「still no ledger row … known boundary ②」；:2793-2836 absorb 门下的 responses fit 单发重放（挂 `absorb_engine_contract`，config **无该键**=默认 false→整腿不工作） |
| 版本号 | :292 `GATEWAY_VERSION = "rev17z"` |
| 上游（Basalt v0.10.0）Responses 形状 | 非流式 = `collect()` 取最后一个 `response` 对象（顶层 `usage`）；流式 = `event: <type>\ndata: {json}`，`usage` 在 `response.completed` / `response.incomplete` 事件的 `response.usage`（`response.created` 期 `usage: null`）；字段 `input_tokens` / `input_tokens_details.cached_tokens` / `output_tokens` / `output_tokens_details.reasoning_tokens` / `total_tokens`；`model` 在 `response.model`（非流式顶层 `model`）；流内失败两形 = `event: response.failed`（`response.status="failed"`，HTTP 200 已发出）与 `event: error`＋data `{"type":"error","code","message"}`（`serve/handler.py:319` / `:346` `_stream_error`，同为 HTTP 200 已发出）；错误体 = `{"error":{"message","type","param","code"}}` |
| 汇总面 | `reporting/daily_report.py:141` `req = [r for r in rows if not r.get("kind")]`；`reporting/html_report.py:60` 同判据；`monitor/monitor.js:1115` 台账视图按 `r.route` 在场渲染标签（缺位不渲染）；`/ledger-recent`（:1676）只按 `auth_reject` 过滤 |
| 门注册表现值 | `config.json:130-133` 与 `gateway/plugins/comfy_split/plugin_declaration.json:7` 的 `route_prefixes` = `{"/comfy", "/facade/status"}` — 无任何前缀覆盖 `/v1/responses` |

### 1.2 既有约束（不可回归，硬）

1. responses 的 code/param 错误 shape 属 **C 侧硬裁定 frozen**（`error` 四键闭集 `{message,type,param,code}`，historical C2 硬门）——网关对 responses 响应/错误 **纯字节透传**，不做任何 shape 改写。
2. `_pump` 只攒私有副本、不动转发字节（RELAY CONTRACT §1/§3/§4）。
3. `absorb_engine_contract` 缺省 false 必须零行为变化（A-5）。
4. chat/messages 行 schema 与值零变（含禁给既有行新增键）。
5. 队列闸唯一实现（单 `Gate` 实例 + 单点 `release`），禁为 responses 复制第二套闸。

## 二、目标与设计决策位

**目标**：`/v1/responses` 一经 8080 进入，与 chat/messages 同级——进 max_inflight 排队闸、落一行用量台账（usage 读自引擎响应的 `usage`）、非 200 落 `error`（+既有 `upstream_error` 截断报文）、流内失败事件（`response.failed` / `event: error`）可判、闸事件入 `gate_events`；**响应字节与请求字节维持零改写**。

### 决策位 ①：入账代码点 = 并入 chat 主路（不选 `_pass_post` 增行）

**裁定**：`:2881` 分流元组扩一枚 → `/v1/responses` 走主路；`_pass_post` 零新增行。

理由（对照备选）：
- 备选甲（`_pass_post` 内自写 ledger 行）：`_pass_post` 在排队闸**之外**（闸在 :2951-2990，主路独有）——要「过闸」就得把 `Gate` 获取/心跳/`gate_events`/`finally release` 整段复制进 `_pass_post`＝**第二套闸实现**，违「单点归账律」（:2416 `_gate_account` 注「禁两腿各写」同族先例）与 §1.2-5；不复制则只是「仅记账不过闸」，不满足用户裁定（入账**并过闸**）。
- 备选乙（主路合并，本裁）：闸、rec 构造、`gen_ms`/`new_prompt`/`decode_tok_s`/`CANON_INT`/`seq`、`upstream_error` 捕获、`body_truncated` 全为单点复用，本票只需加 3 个**守卫性小改**（kind 三值 + Bearer 兜底 + usage 读法）＋1 个 `route` 键，diff 面最小、可机械核验。

选它的代价与闭合：主路内有 3 处 `kind == "openai"` 门原本为 chat 专属——kind 取新值 `"responses"` 后**它们自动不命中**（:2918 别名改写门、:2940 stream_options 补键入、:3013 400 预读/重试门），这正是「请求字节零变」的构造性保证：不新增守卫条件，而是**不扩展**这些门。**施工禁把这三处 `kind == "openai"` 放宽到 responses**（静态钉 §四-T9）。

### 决策位 ②：usage 读法 = 新增纯函数 `usage_from_responses(obj)`，只读私有副本

**裁定**（映射钉死，与 chat 规范键同名）：

| 行键 | responses 源 |
|---|---|
| `prompt` | `usage.input_tokens` |
| `cached` | `usage.input_tokens_details.cached_tokens`（缺位→0） |
| `gen` | `usage.output_tokens` |
| `model`（覆盖 `rec["model"]`） | `hold.get("model")`（统一容器：非流式=顶层 obj 的 `model`；流式=`obj["response"]` 的 `model`） |

- 取值容器两形合一（**含 `model`，闭合审计 O-8**）：非流式 = 顶层 response 对象（`usage` 与 `model` 都在 obj 顶层）；流式事件 = `obj["response"]` 承载 response 对象（`usage` 在 `response.usage`，`model` 在 `response.model`）。统一规则（逐字形制，施工照写）：`resp = obj.get("response") if isinstance(obj.get("response"), dict) else {}`；`hold = obj if isinstance(obj.get("usage"), dict) else resp`；`u = hold.get("usage") or {}`；`model = hold.get("model") if isinstance(hold.get("model"), str) else ""`。`response.created/in_progress` 期 `usage` 为 `null` → `u = {}` 记 0；`usage_from_sse` 既有「任一事件非零值胜出」合并律原样适用 → `response.completed` 的 usage 自然覆盖先前 null/0；`if got.get("model"): rec["model"] = got["model"]`（:3137-3138 既有）照用。
- `usage_from_sse(body, kind)` 的 kind 分派由二分改三分（:2124 区）：`anthropic` / `responses` / 其余 openai；**签名不变**。
- 非流式 JSON 分支 :3124 改三分支调用同一纯函数。
- 流内失败判据（**含引擎 `event: error`，闭合审计 O-2**）：`t = obj.get("type")`；`usage_from_responses` 返回 `"failed"` 三态——`"response.failed"`（`t == "response.failed"`）／`"upstream_stream_error"`（`t == "error"`，引擎 `serve/handler.py:319` 对 `/v1/responses` 的流内错误事件 `{"type":"error","code","message"}`）／`""`（其余）。`usage_from_sse` 合并一行 `if got.get("failed"): out["failed"] = got["failed"]`；主路在 `rec["error"]` 未设时落 `rec["error"] = got["failed"]`（HTTP 200 已发出的中途失败，否则会以「成功且 0 tokens」入账）。`response.incomplete`（finish=length）**不是错误**，照常计 usage、不落 error。
- 字节纪律：流式私有副本由主路 `_pump(resp, True)` 既取（:3094 / :3098 / :3103 三处已 `True`），非流式 `data = resp.read()` 既有；**禁止**在 `_pass_post` 里为记账改成 `keep_body=True`（本票后该分支对 responses 不可达，保持不动）。超 32 MiB 私副本截断 → 沿既有 `body_truncated` 语义（tokens 记 0）。
- **不新增** `reasoning_tokens` 行键（`output_tokens` 已含引擎口径；加键改 schema，另票）。

### 决策位 ③：闸 = 复用主路 max_inflight 排队闸（单一 Gate），不新开配额/计费面

**裁定**：进 :2951-2990 同一 `Gate`（`max_inflight` 现值 8）：`queue_wait_ms` 入行、`gate_events` 行 `route="/v1/responses"`、流式（请求体 `stream: true`）心跳 `: ping` 注释帧与既有 chat 流式同形（SSE 注释行客户端按规范忽略）、`:3212-3213` 单点 release 零动。
- **不**新开配额/限速/计费；仓内无计费腿（`/ledger-metering` 是原样只读回放，新行自然进 `requests` 流）。`kind:"gate"` 门行（`_gate_account`）与 responses **无关**：分流元组扩枚后 responses 不再问 `_gate_query`（现无门前缀覆盖 `/v1/responses`，§1.1 已核；施工不得新增 `/v1` 前缀门——越面另票）。
- 已接受的副作用（在册，不另议）：responses 流式在排队期会收到 `: ping` 心跳帧；`gate_events` 会多出 responses 行（与其 chat 行同 schema，含 `model`/`key`/`fp`/`limit`/`stream`）。

### 决策位 ④：错误改写 = 维持 frozen（零 shape 改写），只落账

**裁定**：
- 非 200：字节原样回样（`_send_fixed(e.code, e.headers, data)` 或 `resp.status != 200` 主路既有分支）；落 `rec["error"] = <status>`；`upstream_error_capture`（config 现值 true）照既有 `_capture_upstream_error(data, limit)` 捕获——顶层 dict 只留 `error` 子键（responses 四键 `{message,type,param,code}` 全留），**只进台账，不入回样**。
- `_anthropic_overflow` synthesis 仅 `kind == "anthropic"`（:3169），responses 不触 → 零合成、零注入 `code/param`。
- `absorb_engine_contract` 缺省（config 无键 = false）：responses 无 fit 重放、无预读（:3013 门不命）→ 与今日逐字节一致（除新落 1 行）。若该旗标将来开 true，responses 的 fit 单发重放**由主路承担**（`_overflow_plan` + `_fit_rewrite` :2212 已备 `responses: max_output_tokens`），行为与 `_pass_post` 旧腿同构且多落 `rec["fit"]` 与台账行；`_pass_post` 旧 responses 分支自此**不可达**（死腿）——本票保留该块代码零改、仅加注释标注不可达，删除另票。

### 决策位 ⑤：新行字段与汇总口径（日报 / HTML / monitor 均无 route 过滤 → 入账即计）

**裁定**：
- `route` 键：**仅 responses 行**加 `rec["route"] = path`（`self.path.split("?",1)[0]`，不含 query；值域 = path 原值，与 `_gate_account` 门行、401 拒行同词汇）。chat/messages 行**零新键**（`:2994` rec 构造后条件加键，close 闭包 `if kind == "responses":`）。
- `src` 仍 `"proxy"`（`daily_report.py` 的 `srcs` 抬头与「代理往返」解码速度标签口径不动）。
- **不加** `kind` 键（`kind` 是 gate/event 判别键；有它就被 `daily_report.py:141` / `html_report.py:60` 划进 events 面**不计用量**）。⇒ 无 `kind` + 有 `prompt/cached/gen/gen_ms/new_prompt` ⇒ 日报/HTML 的请求数、生成 tokens、prompt/复用、解码速度、models 表、keys 表**全部自动计入**，不会「入账后仍全空」（已核：两处汇总代码对 `route` 零过滤、对未知键零排斥）。monitor 台账视图 :1115 遇 `r.route` 渲染标签（`/v1/responses` → 显示 `responses`），聊天行照旧留空。
- 未落 `usage`（400/5xx/流内 failed）的行：`CANON_INT` 补零，`prompt=cached=gen=new_prompt=0`，`error` 在场 → 日报「失败」计数自然含它们。
- 日报若需按协议单列一栏 = 报表面变更，**不在本票写域**（另票）。

## 三、范围边界（租约声明 · 精确改动清单 · 回归边界）

### 3.1 写域（租约）

- 允许写：`gateway/collector_proxy.py`；`tests/selftest_proxy.py`（新验收臂 + §3.4 必随修断言）。
- `tests/selftest_qryledger.py` **不在写域**（该册既有 3 枚漂移红见 §3.4-5，T8 口径已随之收窄，另票处理）。
- **禁止写**：`reporting/*`、`monitor/*`、`gateway/keyauth.py`、`gateway/gate_registry.py`、`gateway/plugins/**`、`docs/`、`.archive/`、`audits/`、`config.json` / `config.json.example`（**本票零新增配置键**；`absorb_engine_contract`、`force_include_usage`、`alias400_retry`、`upstream_error_capture` 一律不触）、引擎面（`C:/Work/LLM/Basalt/**`）、git 写操作（提交由主理人裁）。
- 进程纪律：只用 selftest harness 的临时端口（`UP_PORT 18787` / `PX_PORT 18080`）与临时 ledger 目录；**禁杀/重启在岗 8080 与 8787**；部署重启不在本票。

### 3.2 精确改动清单（`gateway/collector_proxy.py`，全部 insert-only/最小改）

| # | 位置（现读行号） | 改法 |
|---|---|---|
| M1 | :2881 | `if path not in ("/v1/chat/completions", "/v1/messages", "/v1/responses"):`（元组扩一枚） |
| M2 | :2898 | kind 三值化：`kind = "anthropic" if path.startswith("/v1/messages") else ("responses" if path == "/v1/responses" else "openai")`；闭集 `{"openai","anthropic","responses"}` |
| M3 | :2931 | `elif key and kind == "openai":` → `elif key and kind in ("openai", "responses"):`（`upstream_key_env` 兜底头与 chat 对等；客户端自带 Authorization 仍优先，:2927-2929 不动） |
| M4 | :2104 后（纯函数区，紧邻 `usage_from_anthropic`）+ :2124 区（`usage_from_sse` 分派）+ :3124 | 新增 `usage_from_responses(obj)`（§二-② 取值规则：`hold`/`u`/`model`/`failed` 三态；纯函数、零 IO、非 dict 安全）；`usage_from_sse` 内 `anthropic/else` 改三分支 + 合并一行 `if got.get("failed"): out["failed"] = got["failed"]`；:3124 改三分支（`anthropic` / `responses` / 其余 openai） |
| M5 | :2994 `rec = {…}` 之后 | `if kind == "responses": rec["route"] = path`（**仅** responses 行加键） |
| M6 | :3108 `if resp.status == 200:` 分支内、got 已备齐之后 / :3131 `for k in ("prompt","cached","gen"):` **之前** | 插入一行：`if kind == "responses" and got.get("failed") and not rec.get("error"): rec["error"] = got["failed"]`（值域 `"response.failed"` / `"upstream_stream_error"`，见 §二-②） |
| M7 | :292 | `GATEWAY_VERSION` `rev17z` → `rev18a`（功能面变更自报律；随修钉见 §3.4-2） |
| M8 | :2-8 模块 docstring；:2768 首行注释；:2788-2792 "known boundary ②" 注；:2897 上下一行 | 注释随修（**受 §3.4-1 白纸约束**：禁写版本号字面）：docstring 端点枚举补 `/v1/responses`（+usage 读法一句）；`_pass_post` 首行与 absorb 分支注改「自 TK-RESP-LEDGER 起 `/v1/responses` 由 :2881 分流进主路，本分支不可达（死腿保留零改，删除另票）」；分流点加一行归因注释。**不加/不删任何可执行行** |

**显式禁改（负向清单，逐条可 grep）**：
- :2918 `kind == "openai" and _retry_config(cfg)`（入口改写门）——**严禁**扩为 `in ("openai","responses")`。
- :2940 `force_include_usage and kind == "openai"`（stream_options 补键）——**严禁**扩到 responses（那会改 responses 请求体，破 frozen 与零字节变）。
- :3013 / :3043 / :3047 `kind == "openai"`（400 预读与重试判定门）——不动；`_retry_predicates` / `_rewrite_predicates` 的 `path == "/v1/chat/completions"` 谓词不动。
- :2793-2836 `_pass_post` 的 responses fit 分支代码体——零改（仅注释 M8）。
- :2951-2990 闸段、:3169 anthropic synthesis、:2407 `_forward_headers`、:2416 `_gate_account`、:1676 `_ledger_page`、`_pump` / `_start_chunked` / `_send_fixed`——零改。

### 3.3 回归边界（逐条零变 + 断言面）

| 编号 | 边界 | 判据 |
|---|---|---|
| R1 | **responses 请求字节零变**（默认配置） | 上游 `SEEN` 收到的 body 与客户端发出 body **逐字节相等**（含流式 `"stream": true` 请求——无 `stream_options` 注入、无 model 改写、无 max 改写、无重排）；`?case=echo` 或 SEEN 比对 |
| R2 | **responses 响应字节/节奏零变** | 客户端收到的 status/headers/body 与上游逐字节相等；SSE chunk 帧逐块转发（沿用既有 SSE 节奏判据）；私有副本只进内存 |
| R3 | **chat / messages 行零变** | 既有行键集与值不变（`route` 只出现在 responses 行）；既有两路全部 selftest 臂 PASS |
| R4 | **absorb 缺省零变** | `absorb_engine_contract` 缺省/缺位：chat/messages/responses 400 全部原样回样（`patchchat`/`patchmsg`/`patchresp` 断言原样）；responses fit 不重放（上游命中 1 次） |
| R5 | **401 拒行零变** | 无 key 的 `/v1/responses` 仍 401 字节等值，`rejects-<day>.jsonl` 一行 `route="/v1/responses"`（现势） |
| R6 | **其余 `_pass_post` 端点零变** | `/unload`、`/v1/images` 等仍无台账行、无闸（R2 同源） |
| R7 | **闸零变** | chat/messages 排队语义、`gate_events` 行、`queue_wait_ms` 语义不变；responses 只是多一个入口进同一队列 |
| R8 | **门分流面零变** | responses 不再问 `_gate_query`；门前缀集仍 `{"/comfy","/facade/status"}`（静态断言） |

### 3.4 既有测试断言必须随修（否则误判回归；施工逐条照改）

1. **版本针四枚（闭合审计 B1）** — M7（`rev17z`→`rev18a`）后 `tests/selftest_proxy.py` 有**四处**版本针必红，逐枚改法钉死：
   - ① `:2135` `"rev17n": _psrc.count('GATEWAY_VERSION = "rev17')` → 改 `_psrc.count('GATEWAY_VERSION = "rev18')`（键名沿用，针义＝「恰一处 GATEWAY_VERSION 赋值」）；同字典 `"rev17m": _psrc.count("rev17m")` 断 0 **保留不动**。
   - ② `:2698` `"revfam": _asrc.count('GATEWAY_VERSION = "rev17')` → 改 `'GATEWAY_VERSION = "rev18'`；`:2699` `"rev17p": _asrc.count('GATEWAY_VERSION = "rev17p"')` 断 0 保留。
   - ③ `:3244` `"rev17z": _asrc.count('"rev17z"')` 与 `:3255` 断言 `_kneed["rev17y"] == 0 and _kneed["rev17z"] == 1` → 字典增 `"rev18a": _asrc.count('"rev18a"')`，断言改 `_kneed["rev17y"] == 0 and _kneed["rev17z"] == 0 and _kneed["rev18a"] == 1`（M7 后 `"rev17z"` 带引号计数为 0 即正确值）。
   - ④ `:3806-3807` `_vneed = {"rev17y":…, "rev17z":…, "fam": _wsrc.count('GATEWAY_VERSION = "rev17')}` 与 `:3809` 断言 → 改 `_vneed = {"rev17y": _wsrc.count('"rev17y"'), "rev17z": _wsrc.count('"rev17z"'), "rev18a": _wsrc.count('"rev18a"'), "fam": _wsrc.count('GATEWAY_VERSION = "rev18')}` ＋ 断言 `_vneed["rev17y"] == 0 and _vneed["rev17z"] == 0 and _vneed["rev18a"] == 1 and _vneed["fam"] == 1`。
   - **白纸约束（M8 注释红线；`_asrc`/`_wsrc`/`_psrc` 直读 `gateway/collector_proxy.py` 源文本）**：新增/改写的任何注释与文案**禁出现** `rev17m` 字面（既存针断 0）；**禁出现带双引号的** `"rev17y"` / `"rev17z"` / `"rev18a"`（三者带引号计数须分别 0 / 0 / 1，唯一带引号 `"rev18a"` 是 :292 赋值行本体）；禁出现 `GATEWAY_VERSION = "rev17` 字面。裸字（不带引号）不计数，但施工以「新注释不写版本号」为最省事写法。
2. **INTK-0080 C 段 `rows_before` 快照竞态（闭合审计 B2）** — 现文 `:2241-2253` 把 `rows_before = len(ledger(tmp))` 紧跟在 `respnative` 读毕之后取，而 `ledger(tmp)` 默认 `min_rows=0` 立即返回（`:495-509` 自认「客户端可先收完响应数毫秒后 handler 才写完行」）；本票后 `respnative` 400 **也落一行** → 快照可漏计 → 事后计数实得 `rows_before+2`，`+1` 断言间歇翻红。**钉死改法（先排空取快照 ＋ 两发断言 +2；禁留二选一）**：
   - 在 `tests/selftest_proxy.py` 紧邻 `ledger()`（:495-509）之后新增排空助手（逐字形制）：
     ```
     def _settle_ledger(tmp, quiet=0.3, timeout=3.0):
         end = time.monotonic() + timeout
         last, stable = -1, time.monotonic()
         while time.monotonic() < end:
             n = len(ledger(tmp, min_rows=0))
             if n != last:
                 last, stable = n, time.monotonic()
             elif time.monotonic() - stable >= quiet:
                 return n
             time.sleep(0.05)
         return last
     ```
   - C 段重排为固定序：`body_c1`（`chatsynth` 400）→ **`rows_before = _settle_ledger(tmp)`**（把此前已发行排空）→ 发 `respnative`（`body_c2`）→ 发 `respfit200`（`body_c3`）→ `rows = ledger(tmp, min_rows=rows_before + 2)`。
   - 断言式（逐条写死）：`len(rows) == rows_before + 2`；`body_c1 == WRAP400(FIT_SENTENCE)` 且 `b'"code"' not in body_c1 and b'"param"' not in body_c1`（原样）；`body_c2 == RESP400(FIT_SENTENCE)`（原样）；`r.status == 200`（原样）。新增两行按**多重集**断言（**禁按下标 `rows[-1]`/`rows[-2]` 断顺序**——两请求落行线程可交错数毫秒）：`new2 = rows[rows_before:]` 恰 2 行、两行均 `route == "/v1/responses"` 且 `"kind" not in row`；其中恰一行 `error == 400`（`respnative`，且 `prompt == 0 and gen == 0`）、恰一行 `error` 缺位且 `prompt == 321 and gen == 87 and cached == 0 and model == "fake-model"` 且 `row.get("fit") == {"from": OVF_M, "to": OVF_R, "prompt": OVF_N, "context": OVF_C}`（`respfit200`）。
   - 失败文案「still no row … boundary ②」改新口径（如 `responses fit replay lands exactly 1 row + respnative lands 1 row (boundary ② closed)`）。
3. `tests/selftest_proxy.py:2830 / :2845` 注释与文案提及 `_pass_post branch`——可随改（断言本身原样通过）。
4. 其余既有臂（含 `INTK-0081 A`、`absorb` 同族、闸族、`_pass_post` 族）**不得因本票放宽或删除**。
5. **T8 的 `selftest_qryledger.py` 口径收窄（闭合审计 B3；取 (b)，不扩写域）** — 该册 2026-12-29 现跑实测 **12/15 PASS，先验 3 红**（本票之前即红，且该册不在本票写域）：`F-3c`（`do_POST` 段哈希 `27ac8c03` vs ANCHOR `169619b` `2a938178` 漂移；`_gate_account` 同漂但不在名册）、`F-6c`（`plugin_declaration.json` blob：work `13d6202c` vs ANCHOR `d3ef951c`）、`F-6d`（`comfy_split` 目录闭集 vs ANCHOR：缺 `comfy_gateway.py`/`gateway_weights.yaml`，多 `condcache_purge_tool.py`/`media_profile.py`/`mmd_weights.yaml`/`split_gateway.py`）。⇒ T8 对该册判据＝**「除 F-3c / F-6c / F-6d 三枚既有红外零新增红（PASS ≥ 12/15，失败名集 ⊆ {F-3c, F-6c, F-6d}）」**；三枚既有红登记**另票**（候选题：ANCHOR 滚更或三臂退名册，附上列漂移读数；同族登记 `tests/selftest_consume_legs.py` C8 先验漂移——不在 T8 四命令内）。**禁**在本票内改该册或改 ANCHOR。

## 四、验收标准

**命令**（施工/QA 各自跑）：

```
python tests/selftest_proxy.py
python tests/selftest_daily_report.py
python tests/selftest_qryledger.py
python tests/selftest_monitor.py
```

### T1 非流式入账（新 FakeUpstream 臂 `respjson`）
上游 200 body `{"id":"resp_fake","model":"fake-model","output":[],"usage":{"input_tokens":321,"input_tokens_details":{"cached_tokens":100},"output_tokens":87}}`。发 `POST /v1/responses?case=respjson`，body `{"model":"m","input":"hi"}`。断言：状态 200；客户端 body == 上游字节；`ledger(tmp)` 恰 +1 行且 `src=="proxy"`、`route=="/v1/responses"`、`model=="fake-model"`、`key==KEY`、`fp==KEY_FP`、`prompt==321`、`cached==100`、`gen==87`、`new_prompt==221`、`gen_ms` 为 int、`seq` 在场、`error` 缺位、`kind` 缺位；`SEEN` 中该请求 body 与发出 body 逐字节相等；上游命中 1 次。

### T2 流式入账（`respsse`）
上游 SSE：`event: response.created`（`response.usage= null`）→ `response.output_text.delta` ×N → `event: response.completed`（`response.model="fake-model"`、`usage={"input_tokens":321,"input_tokens_details":{"cached_tokens":111},"output_tokens":87}`）。发 `POST /v1/responses?case=respsse` body `{"model":"m","input":"hi","stream":true}`。断言：200；客户端收到的字节流 == 上游全部字节拼接（含 `event:`/`data:`/空行原样）；恰 +1 行：`prompt==321`、`cached==111`、`gen==87`、`model=="fake-model"`、`route=="/v1/responses"`、`gen_ms>0`、`decode_tok_s` 在场、无 `error`；**断言上游收到的请求 body 无 `stream_options` 键**（R1 硬钉）。

### T3 400 透传＋入账（复用 `case=respnative`，absorb 缺省）
断言：状态 400；客户端 body == `RESP400(FIT_SENTENCE)`（frozen 四键，无注入）；恰 +1 行：`error==400`、`route=="/v1/responses"`、`prompt==0`、`gen==0`、无 `fit`/`synth`/`model_retry`；`upstream_error` 在场且为截断报文（顶层仅 `error` 键）；上游命中 1 次。

### T4 流内失败（新臂两枚：`respsse_failed` 与 `respsse_error`）
- **T4a** `respsse_failed`：上游 200 SSE 以 `event: response.failed`（`response.{"error":{...},"status":"failed"}`）收尾、无 usage。断言：客户端 200 且字节原样；恰 +1 行：`error=="response.failed"`、`prompt==gen==0`、`route=="/v1/responses"`。
- **T4b** `respsse_error`（审计 O-2）：上游 200 SSE 以 `event: error`＋`data: {"type":"error","code":"server_error","message":"boom"}` 收尾、无 usage。断言：客户端 200 且字节原样；恰 +1 行：`error=="upstream_stream_error"`、`prompt==gen==0`、`route=="/v1/responses"`。

### T5 过闸（复用 gate stage，`max_inflight=1`；新臂 `resphold` 阻塞 + 返回 responses 形）
占槽 1 个（chat 流式或 responses 阻塞臂）→ 第二个 `/v1/responses` 请求进队：断言 `gate_events` 出现 `route=="/v1/responses"` 的 queued/released 行、`stream` 字段正确、`limit==1`；被阻塞的流式 responses 客户端在等待期收到 `: ping` 心跳帧；释放后请求完成且台账恰 +1 行含 `queue_wait_ms>0`；闸 `inflight` 从未 >1、结束后归零（复用既有 `settle`/`seen_holds` 判据形态）。

### T6 absorb 开关两态（同段重跑）
- 缺省（键缺位）：`patchresp` → 400 字节 == `RESP400(PATCH_SENTENCE)`（既有断言原样 PASS），并在台账 +1 行 `error==400`；`respnative` 不重放。
- `absorb_engine_contract=true`：`respfit200` → 客户端 200；上游命中 2 次（fit 重发）；台账 +1 行 `route=="/v1/responses"`、`prompt==321`、`gen==87`、`model=="fake-model"`、`fit=={"from":OVF_M,"to":OVF_R,"prompt":OVF_N,"context":OVF_C}`、`error` 缺位。

### T7 汇总口径衔接（不许「入账后全空」）
把含 responses 行的 rows（或临时 day 账）喂 `reporting.daily_report.build_report(day, rows, cfg)`：断言「请求数」含 responses 行、「生成 tokens」含 `gen` 值、models 表出现 `fake-model` 计数、keys 表含该 key 计数；`/ledger-recent`（或 `_ledger_page`）返回的 `rows` 含该行且 `route=="/v1/responses"`。
静态/接口：`monitor.js` 无 route 过滤（grep 断言零 `filter(...route...)`）；`daily_report.py` / `html_report.py` 对 `route` 零引用（grep 零命中）。

### T8 零回归
`tests/selftest_proxy.py` 全量 PASS（含 §3.4 随修 1–3；PASS 数增量记入回流件）；`selftest_daily_report.py` 与 `selftest_monitor.py` 全量 PASS；`selftest_qryledger.py` 按 §3.4-5 收窄口径——**除 F-3c / F-6c / F-6d 三枚既有红外零新增红（PASS ≥ 12/15，失败名集 ⊆ {F-3c, F-6c, F-6d}；跑前跑后失败名集须逐字相等，读数入回流件）**；`absorb` 族既有臂与闸族既有臂零翻格。
- 白纸登记（审计 O-3）：502/连接异常路径「恰一行」由构造保证——`self.recorder.write(rec)` 全函数唯一写点（:3210，`try/finally` 内单点），主路异常路径 `except Exception` 落 502 后走同一收口；与 chat/messages 同源，既有聊天异常臂已覆盖该写点，本票不另设臂。

### T9 静态钉
- `grep -n 'kind == "openai"' gateway/collector_proxy.py` 口径（审计 O-6）：**代码门 4 处** `:2918 / :2940 / :3013 / :3043` **未扩**至 responses（注释行 :929 / :2910 / :3043-:3047 不计入判据）；`:2931` 已按 M3 改为 `kind in ("openai", "responses")` 属指定改点、退出现场。
- `grep -c 'GATEWAY_VERSION = "rev18' gateway/collector_proxy.py` == 1；`grep -c 'GATEWAY_VERSION = "rev17' gateway/collector_proxy.py` == 0。
- `grep -n "/v1/responses" gateway/collector_proxy.py` 命中行 ⊆ {M1 / M2 / :2212 `_fit_rewrite` / M4-M6 区 / M8 注释区 / `_pass_post` 旧腿注释}；`_pass_post` 函数体内除注释外无新可执行行（`git diff -U0 gateway/collector_proxy.py` 逐 hunk 复核，:2768-2846 段仅注释行变更）。
- 门前缀集静态：`gate_registry` 在册 `prefixes` 不含 `/v1` 前缀（`/v1/responses` 不被门截走）。

### T10 写域复核
`git status` 仅 `gateway/collector_proxy.py` 与 `tests/selftest_proxy.py` 有改动；`git diff` 无 `reporting/`、`monitor/`、`docs/`、`config*.json`、`gateway/keyauth.py`、`gateway/plugins/**`、`tests/selftest_qryledger.py`。

## 五、备注（施工须知）

- 本票零配置键：修复恒开（缺陷修复不加开关）；`absorb_engine_contract` 仍旧默认 shutoff 语义。
- `_pass_post` 的 responses fit 死腿**不要删**（insert-only 纪律；删它为独立清理票），只加不可达注释。
- 部署不在本票：代码改动须重启网关生效（`main()` 一次性载 config；`GATEWAY_VERSION` 自报随重启可见）；重启/灰度由主理人另裁。
- 已登记边界（审计 O-5）：M3 的 Bearer 兜底头在现行 `config.json` 下**为惰性腿**（无 `upstream_key_env` 键 → `key=""` → 恒假），零行为差异；将来置键时与 Basalt 鉴权面（`handler.py:384` 认 `Bearer`）匹配。
- 已登记边界（审计 O-7）：主路 `is_sse` 判据含 `req_obj.get("stream") is True`（:3087-3089）——若引擎对流式请求反回 JSON，主路按 chunked 重框（:3103 `_pump(resp, True)`），旧 `_pass_post` 则看 content-type 走定长；引擎现役 v0.10.0 尊重 `stream`，实际不触，仅登记。
- 已登记（审计 O-4）：`tests/selftest_consume_legs.py` C8 blob/行数钉先验漂移（非本票致因、不在 T8 四命令清单），随 §3.4-5 的另票一并处理。

## 修订记录

**修订 1（2026-12-29）**：闭合 QA 审计件 `QA审计-TK-RESP-LEDGER-20261229-1-20261229` 必补 B1/B2/B3，并顺手闭合可闭观察项 O-1/O-2/O-3/O-5/O-6/O-7/O-8。五决策位取值、写域范围、M1-M8 主体与 T1-T10 结构**一律不改形**（写域仍只 `gateway/collector_proxy.py` + `tests/selftest_proxy.py`）。

| 必补 | 落位（本票） | 改法摘要 |
|---|---|---|
| B1 版本针漏两枚 | §3.4-1（版本针由 2 枚扩为 **4 枚**：`2135` / `2698` / `3244`+`3255` / `3806-3807`+`3809`）＋白纸约束（新注释禁 `rev17m`、禁带引号 `"rev17y"`/`"rev17z"`/`"rev18a"`、禁 `GATEWAY_VERSION = "rev17`） | 四针逐枚钉死新式；`"rev17z"` 断 0 为 M7 后正确值 |
| B2 C 段快照竞态 | §3.4-2（新增 `_settle_ledger` 排空助手逐字形制 + C 段重排 + 多重集断言 `rows_before+2`，禁下标断顺序） | 取快照前先排空；`respnative` 行与 `respfit200` 行按无序两行断言 |
| B3 `selftest_qryledger` 先验红 | §3.4-5（取 **(b)**：T8 收窄为「除 F-3c/F-6c/F-6d 三枚既有红外零新增红，PASS ≥ 12/15，失败名集前后逐字相等」＋另票登记）；§3.1 明注该册不在写域；T10 禁改清单增列该册 | 实测该册现跑 **12/15 PASS**，先验 3 红（F-3c do_POST 漂移、F-6c 申报件 blob 漂移、F-6d comfy_split 目录闭集漂移；较审计件单列 F-3c 多出两枚，均已入票） |

| 观察项 | 落位 | 改法摘要 |
|---|---|---|
| O-1 行号微偏 | §1.1 表 3 处（`:2793-2836` fit 分支体 / `:2965-2990` 心跳 / `:2994-2996`＋`:3004-3005`）；M6 锚点改「:3131 `for k in (…):` 之前」；负向清单 `:2793-2836` | 仅行号订正，语义不变 |
| O-2 流内 `event: error` | §1.1 上游形状行增列；§二-② 失败判据三态（`"response.failed"` / `"upstream_stream_error"` / `""`）；M4/M6 行同步；T4 拆 a/b 两臂 | 引擎 `handler.py:319` 形制纳入 |
| O-3 502 恰一行 | T8 白纸登记（单写点 :3210 构造性保证，chat 同源臂覆盖） | — |
| O-5 / O-7 / O-4 | §五 备注三条已登记边界 | — |
| O-6 grep 口径 | T9 首条改「代码门 4 处 2918/2940/3013/3043 未扩，注释不计，:2931 为 M3 指定改点」 | — |
| O-8 `model` 取法 | §二-② 映射表 `model` 改 `hold.get("model")`（统一容器） | — |

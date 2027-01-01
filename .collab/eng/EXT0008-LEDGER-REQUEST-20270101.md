# EXT-2027-01-01-0008 向 000 侧索要网关账本行清单

- 落盘席：ext0008-ledger-request-eng（工程师席，只读核实）
- 日期：2027-01-01
- 性质：只读核实 + 新建本清单件。未修改任何既有件（尤其 `.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md` 未动）；未改代码、未发请求、未重启进程。`key` 字段一律只写显示名标签（账本现值即显示名），不抄任何真实凭据值。
- 现读出处约定：下文凡结论均标注现读文件 + 行号 / 锚点；未取得 000 侧材料的一律标「待 000 侧材料」，不以推断充数。

## 目的

向 000 侧索要其本机 token-ledger-proxy 网关账本行，定谳两件事：

1. **10:11:30 转投 000 本机模型那一发（prompt=288,879、400 后客户端启动压缩）的协议路径与错误体结构**——走 `/v1/chat/completions` 还是 `/v1/responses`、400 错误体带不带 `param`/`code`。协议定谳应以 000 侧**网关账本行**为准（网关落盘 `route` / `upstream_error`），客户端日志只用于 PTL 压缩行为，不用于协议定谳。
2. **9,801 差额成因**：本机 L27375（10:10:04，prompt=298,680）与 000 侧 10:11:30（prompt=288,879）之差 = 298,680 − 288,879 = **9,801**。差额成因在取得 000 侧行全文后才能判读（见 §4-①、§5），本机材料无法单独定谳。

背景纠正（用户 2027-01-01 口述，经本机现读佐证其「不在本机账本」部分）：两边 8080 都是 token-ledger-proxy 网关；10:11:30 prompt=288,879 的证据在 000 侧自己的账本，不在本机账本。本机同秒另有一笔成功行（§1.3），与该笔不是同一笔。

---

## 1. 本机对照行（格式模板）

下文四行均为本次现读原文（`key` 现值为显示名「陈翯」），作为向 000 侧索要时「000 侧同类行长什么样」的对照模板。000 侧若同为 token-ledger-proxy 网关，行形制应与本模板同源（同 `collector_proxy.py` 落盘逻辑，见 §2）。

### 1.1 requests L386 — 00:08:18，prompt=268,247，400

出处：`.work/ledger/requests-2027-01-01.jsonl` 第 386 行。

```json
{"ts": "2027-01-01 00:08:18", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (268247 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "prompt": 268247, "gen_ms": 94, "new_prompt": 268247, "cached": 0, "gen": 0, "seq": 1157897}
```

逐字段（实际存在键共 16 个）：

| 字段 | 值 | 备注 |
|---|---|---|
| `ts` | `2027-01-01 00:08:18` | 落盘时刻（秒级，无毫秒） |
| `src` | `proxy` | 恒值 |
| `model` | `muse-glimmer-1.5-30b` | 请求体 model（入口改写后 canonical；原别名见 `model_alias`） |
| `key` | `陈翯` | 显示名标签，非凭据值 |
| `fp` | `31acd3ee` | key 指纹 |
| `ip` | `192.168.31.230` | 客户端 IP |
| `fwd` | `192.168.31.1` | `X-Forwarded-For` 首段（仅头在场时落，`collector_proxy.py:3083-3085`） |
| `model_alias` | `002终端` | 仅入口改写实际发生时落原别名（`collector_proxy.py:3090-3091`） |
| `error` | `400` | 上游 HTTP 状态码 |
| `upstream_error` | `{"error": {"type": "invalid_request_error", "message": "…"}}` | 仅 `error` 一键、其内仅 `type`+`message` 两键；无 `param`、无 `code` |
| `prompt` | `268247` | 400 非 200 路径由错误体原文解析填入（`collector_proxy.py:3233-3235` / `3291-3294`，不受报文捕获开关门控） |
| `gen_ms` | `94` | 请求耗时毫秒 |
| `new_prompt` | `268247` | `prompt − cached`（`collector_proxy.py:3308`） |
| `cached` | `0` | 400 行无用量解析，取 0 |
| `gen` | `0` | 同上 |
| `seq` | `1157897` | requests 账本序号命名空间 |

**缺位键（本行实际没有）**：`route`、`room`、`method`、`fit`、`model_retry`、`synth`、`decode_tok_s`、`engine_tps`、`engine_gen_ms`、`queue_wait_ms`、`body_truncated`。其中 `route`/`room` 缺位是判读要点（§2、§3）。

### 1.2 requests L27375 — 10:10:04，prompt=298,680，400

出处：`.work/ledger/requests-2027-01-01.jsonl` 第 27375 行。

```json
{"ts": "2027-01-01 10:10:04", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (298680 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "prompt": 298680, "gen_ms": 110, "new_prompt": 298680, "cached": 0, "gen": 0, "seq": 1184886}
```

逐字段：键集与 L386 **完全相同**（16 键：`ts, src, model, key, fp, ip, fwd, model_alias, error, upstream_error, prompt, gen_ms, new_prompt, cached, gen, seq`）。差异仅在值：`ts=10:10:04`、`prompt=new_prompt=298680`、`gen_ms=110`、`seq=1184886`；`upstream_error.error.message` 内嵌数字为 298680。`route`/`room`/`method`/`fit`/`model_retry`/`synth` 均缺位，与 L386 同形。

### 1.3 gate-events 同秒准入行（两时刻）

出处：`.work/ledger/gate-events-2027-01-01.jsonl`。

**00:08:18 — L48**（该秒唯一一条准入行，与 L386 三元组 `model`/`key`/`fp` 逐字一致）：

```json
{"event": "admitted", "inflight_at_decision": 0, "ts": "2027-01-01 00:08:18", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 129103}
```

键集（10 个）：`event, inflight_at_decision, ts, route, model, key, fp, limit, stream, seq`。

**10:10:04 — L1470 与 L1471 两条**（同秒同 fp 两条准入行，`route` 皆为 `/v1/chat/completions`，`inflight_at_decision` 分别为 6 与 7，`seq` 分别为 130525 与 130526）：

```json
{"event": "admitted", "inflight_at_decision": 6, "ts": "2027-01-01 10:10:04", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 130525}
{"event": "admitted", "inflight_at_decision": 7, "ts": "2027-01-01 10:10:04", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 130526}
```

绑定说明（现读）：同秒 requests 侧另有成功行 L27381（`ts=10:10:04`，`prompt=66473`，`gen=382`，`seq=1184892`）；gate-events 的 `seq`（130525/130526）与 requests 的 `seq`（1184886/1184892）属不同命名空间，**无法 1:1 绑定** L1470/L1471 各自对应 L27375（400）还是 L27381（成功）。但两条准入行 `route` 均为 `/v1/chat/completions`，故路径定谳不受绑定歧义影响（与 `.collab/eng/ERR101004-INVEST-20270101.md` §3 结论一致）。

### 1.4 本机同秒对照：10:11:30 不是 288,879 那一笔

现读：`.work/ledger/requests-2027-01-01.jsonl` 第 27467 行（本机 10:11:30 的 LLM 请求行）为 `prompt=96404`、`cached=96344`、`gen=180`、`gen_ms=3859`、`model_alias=002终端`、无 `error` 键（成功行）；同秒 gate-events L1488 准入行 `route=/v1/chat/completions`。本机当日账本 `288879` 命中 0。**故 10:11:30 prompt=288,879 的 400 行只可能在 000 侧账本**——索要清单 §4-① 的对象即此。

---

## 2. route 与 upstream_error 落盘条件核实（现行代码）

### 2.1 requests 行 `route` 键

- `gateway/collector_proxy.py:3081-3082`：`if kind == "responses": rec["route"] = path`，注释明文「only responses rows carry `route` (path, no query); chat/messages rows get no new key」。`kind` 分派在 `:2982`：`/v1/messages` 前缀 → `anthropic`；`/v1/responses` → `responses`；其余 → `openai`（即 `/v1/chat/completions`）。
- 故 **requests 行 `route` 在场 ⇔ 该行是 `/v1/responses` 行**（对 LLM 主路行而言）；`route` 缺位只能判为 chat 或 messages 二选一，不能单独区分二者（需靠 `upstream_error` 键集 / gate-events 准入行 `route` 补判）。
- 例外形制：`route` 另见于非 LLM 主路行——网关 GET handler 行（`:2531`，形如 `{"kind": "gate", "route": "/comfy/queue", …}`）与 401 鉴权拒绝行（`:2954`、`:3384`）。索要判读时须先按行形区分：只对 `src=proxy` 且带 `model`/`prompt` 的 LLM 主路行套用上条规则。
- 本机当日复核：requests 全日非 `kind=gate` 行 `route` 命中 **0**（现读统计）；L386/L27375 均无 `route`，与 chat 形吻合。

### 2.2 gate-events 准入行 `route` 键

- `gateway/collector_proxy.py:3057-3070`（`_gate_event`）：准入事件落盘时 `ev["route"] = path`（`:3062`）**无条件**执行——gate-events 准入行恒带请求路径，不分 chat/responses/messages。故 gate-events 同秒准入行是协议路径的**直接证据**，优先于 requests 行的间接推断。
- 准入行键集见 §1.3；`seq` 与 requests 行 `seq` 不同命名空间，不能以 `seq` 1:1 绑定，只能以 `ts`（秒级）+ `model`/`key`/`fp` 三元组 + `stream` 做窗口级对号（同秒多条时存在绑定歧义，见 §1.3 末段）。

### 2.3 `upstream_error` 键结构

- 捕获函数 `gateway/collector_proxy.py:2383-2400`（`_capture_upstream_error`）：前 `limit` 字节截断；解析成功且顶层为 dict 且含 `error` 键时，**只保留 `error` 子键原样**（`:2398-2399` 返回 `{"error": obj["error"]}`）——即 `error` 子对象内键集与上游错误体逐字一致，不做增删；解析失败或顶层非 dict 或无 `error` 键时，落**纯字符串**（截断后原始字节解码，`:2397`/`:2400`）。
- 上限与开关：`_upstream_error_config`（`:2311-2320`）：`upstream_error_capture` 缺位取真；`upstream_error_max_bytes` 缺位 / 非 int / ≤0 收敛为 512。本机现读 `config.json`：`upstream_error_capture=true`、`upstream_error_max_bytes=512`、`alias400_retry=true`、`absorb_engine_contract` 缺位（=关）。
- 落盘条件：非 200 直接读路径 `:3238-3243`（仅 `_cap_on` 为真）；HTTPError 路径 `:3282-3287`（`_cap_on` 且 `_capture_source` 非空）。捕获失败静默不落键（`:3242-3243`、`:3286-3287`）。
- `prompt` 记账腿独立于捕获开关：`_overflow_prompt_tokens`（`:2234-2263`）从错误体 `error.message` 按 `_FIT_RE` / `_ROOM_RE` 锚点解析被拒输入量；非 200 路径 `:3233-3235`、HTTPError 路径 `:3291-3294` 填 `rec["prompt"]`，**不受 `_cap_on` 门控**（注释明文）。锚点未命中 / 非 JSON / 无 `error.message` 时返回 `None`，`prompt` 不落。
- chat 两键 vs responses 四键（出处：`.collab/eng/ERRBODY-COMPARE-20270101.md` §1.2 逐字段对照表、§2.3、§3）：上游 Basalt 超窗 400——`/v1/responses` 回 `{"error": {"message", "type": "invalid_request_error", "param": "input", "code": "context_length_exceeded"}}` 四字段；`/v1/chat/completions` 回 `{"error": {"type": "invalid_request_error", "message": <原句>}}` **两字段**（`param`/`code` 键缺位，非置空）。反代对 400 错误体原样透传（`_send_fixed`，ERRBODY §2.1），捕获腿只截断保留 `error` 子对象。故账本 `upstream_error.error` 键集可反推上游路径：四键（含 `param`/`code`）→ responses 形；两键（仅 `type`+`message`）→ chat 形。
- 本机当日全量复核：requests 当日 `error=400` 行共 14 行，`upstream_error.error` 键集**全部为 `type`+`message` 两键**，零 `param`/`code`，且 14 行 `upstream_error` 全部在场（现读统计）；与 ERRBODY §1.2、`.collab/eng/ERR101004-INVEST-20270101.md` §3 结论一致。

### 2.4 `room` 键

账本不落 `room` 键（L386/L27375 均无；`collector_proxy.py` 全文 `room` 仅见于 `_overflow_plan` / `_fit_rewrite` 内部判定与注释）。`room` 一律按口径 `262144 − 8 − prompt` 派生，不得在索要清单中要求 000 侧提供 `room` 字段（000 侧若同代码亦无此键）。

---

## 3. 判读规则与例外（凭 000 侧账本行定谳协议）

**结论先行：推论成立，但有条件。** 000 侧账本行（requests + gate-events 同秒准入行）足以定谳 10:11:30 的协议路径与错误体结构——前提是按以下规则判读，并处理缺位例外：

| 判读面 | 规则 | 依据 |
|---|---|---|
| gate-events 准入行 `route` | 直接读数：`/v1/chat/completions` → chat；`/v1/responses` → responses；`/v1/messages` → messages。恒带，无条件落盘 | `collector_proxy.py:3062` |
| requests 行 `route` 在场 | 必为 `/v1/responses` 行 | `collector_proxy.py:3081-3082` |
| requests 行 `route` 缺位 | 仅知非 responses（chat 或 messages）；须以 gate-events 准入行 `route` 补判（`upstream_error` 键集仅能排除 responses，不能区分 chat / messages） | `collector_proxy.py:3081-3082` + §2.3 |
| `upstream_error.error` 四键（含 `param`/`code`） | responses 形（超窗句式前提下：`param="input"`、`code="context_length_exceeded"`；非超窗 400 四键亦可能为通用兜底 `param=None`/`code=None`，见补充边界） | ERRBODY §1.2、§1.3 |
| `upstream_error.error` 两键（仅 `type`+`message`） | 非 responses 形（超窗句式下 chat 形；`param`/`code` 键缺位）；chat / messages 二选一仍须 gate-events `route` 补判 | ERRBODY §1.2、§2.3 |
| `upstream_error` 为纯字符串 | 捕获时上游体非 JSON / 无 `error` 键 / 截断后不可解析——**键集判读失效**，不得据此判 chat；改用 gate-events `route` | `collector_proxy.py:2397, 2400` |
| `upstream_error` 缺位 | 捕获开关关 / `_capture_source` 为空 / 捕获异常——**不得据缺位判协议**；改用 gate-events `route`；`prompt` 仍可能在场（独立记账腿） | `collector_proxy.py:3282-3287`、`:3233-3235`、`:3291-3294` |
| `prompt` 在场但 `upstream_error` 缺位 | 提示错误体曾含锚点句式（`_FIT_RE`/`_ROOM_RE`）但报文未捕获；协议仍以 gate-events `route` 为准 | `collector_proxy.py:2234-2263` |
| 同秒多条准入行 | `route` 逐条读数；若同秒多条 `route` 一致则路径定谳不受 1:1 绑定歧义影响（本机 10:10:04 两条皆 chat 即此例）；若同秒 `route` 不一致，须以 requests 行 `route` 在场性 + `upstream_error` 键集三方会判，单条准入行不得单独定谳 | §1.3 现读 + `collector_proxy.py:3062` |

补充边界：

- **截断风险**：`upstream_error_max_bytes` 默认 512；超窗 `message` 本身约 150 字节，四键体整体 < 512，正常不截断；但若 000 侧配置上限更小或错误体更长，截断后 JSON 解析失败会落纯字符串形——判读时须先看 `upstream_error` 的类型（dict / string），再谈键集。
- **非超窗 400 不适用键集判读**：ERRBODY §1.3——responses 路径通用兜底亦可回 `param=None`/`code=None` 的四键体（键在、值 null），chat 的 `BadBody` 等亦为两键。键集判读只对**超窗句式**（`request exceeds the context window: …`）的 400 成立；索要行须同时核 `message` 句式。
- **`model_alias` 判读**：仅入口改写（`kind=="openai"`、alias400_retry 开、canonical 在位且请求体 model 与 canonical 不同）时落（`collector_proxy.py:3002-3008`、`:3090-3091`）；responses 行不落 `model_alias`。故 `model_alias` 在场本身亦是 chat（openai）形旁证，但缺位不能反推（改写未触发时 chat 行亦无此键）。

---

## 4. 索要清单

向 000 侧索要以下材料。文件名为 000 侧网关账本的现行命名（按日期分片）；若 000 侧文件名 / 落盘位置不同，请以实际文件为准并在回执中注明实际路径。**全部索要均为只读摘录**：请勿为索要而重启 / 改配置；摘录时 `key` 只保留显示名标签（若 000 侧账本 `key` 字段为真实凭据值，请脱敏为显示名或指纹 `fp` 后再提供——本机模板中 `key` 现值即显示名）。

### ① 10:11:30 prompt=288,879 行全文 + gate-events 同秒准入行（首要）

- **索要文件**：000 侧 `.work/ledger/requests-2027-01-01.jsonl` 中 `ts=2027-01-01 10:11:30` 且 `prompt=288879` 的行全文；000 侧 `.work/ledger/gate-events-2027-01-01.jsonl` 中 `ts=2027-01-01 10:11:30` 的全部准入行（同秒可能多条，一条不少）。
- **要的字段**：requests 行全部键原样（`ts / src / model / model_alias / key（显示名）/ fp / ip / fwd / error / upstream_error（含其内全部键）/ prompt / gen_ms / new_prompt / cached / gen / seq`，以及任何在场但本机模板没有的键，如 `route / fit / model_retry / synth / queue_wait_ms`）；gate-events 行全部键（`event / inflight_at_decision / ts / route / model / key / fp / limit / stream / seq`）。
- **用途**：定谳 10:11:30 协议路径（gate-events `route` 直接读数 + requests `route` 在场性 + `upstream_error` 键集三方会判，规则见 §3）与错误体结构（`upstream_error.error` 两键还是四键、是否含 `param`/`code`）；并以 `prompt`/`new_prompt`/`cached`/`gen`/`model_alias` 与本机 L27375 逐字段比对，判读 9,801 差额（298,680 − 288,879）落在哪一环（历史快照不同 / 压缩后重发 / 别名改写差异等——成因待 000 侧行全文，见 §5）。
- **收讫判据**：能从摘录中同时读到 requests 行 `prompt=288879` 与 gate-events 同秒 `route`，且 `upstream_error` 类型（dict / string）可辨。

### ② 00:08:42–00:08:43 窗口 000 侧账本行（补「转投 000 本机模型」那一发）

- **索要文件**：000 侧 `.work/ledger/requests-2027-01-01.jsonl` 中 `ts` 在 `2027-01-01 00:08:42` 至 `00:08:43`（含端点）之间的全部 LLM 主路行（带 `model` 的行）；同窗口 gate-events 准入行全部。
- **要的字段**：同 ①（requests 全键 + gate-events 全键）。
- **用途**：补齐「00:08:18 本机 L386（prompt=268,247）400 后，转投 000 本机模型」那一发的 000 侧落盘——核 `model_alias`（是否为 `000本机模型`）、`prompt` 读数、`error` 有无、`upstream_error` 键集与 gate-events `route`，判该发走 chat 还是 responses。
- **本机现状对照**：本机同窗口（00:08:42–00:08:43）requests 侧只有 `kind=gate` 的网关 GET 行（现读 L404 起），无 LLM 主路行；本机 00:08:54 的 `002本机模型` 行（prompt=168,141）是另一笔，不得与 000 侧 00:08:42–43 的发混同。
- **收讫判据**：同窗口 LLM 主路行逐行可辨；若窗口内无 LLM 主路行，请明确回执「窗口内无 LLM 行」并附同窗口 gate-events 行（以便确认是否仅有准入无落盘 / 准入后未上游）。

### ③ 10:10:04 前后 ±10 分钟 000 侧 400 行（交叉比对）

- **索要文件**：000 侧 `.work/ledger/requests-2027-01-01.jsonl` 中 `ts` 在 `2027-01-01 10:00:04` 至 `10:20:04` 且 `error=400` 的全部行全文；必要时附同窗口 `model_alias` 含「000」的成功行（用于确认转投后是否已有成功落盘）。
- **要的字段**：同 ①；特别注意 `error`、`upstream_error`（含键集与 `message` 句式）、`prompt`、`model_alias`、`route`（在场与否）。
- **用途**：交叉比对——核 000 侧在 10:10:04 附近是否也有 400（本机 L27375 prompt=298,680、L27435 prompt=294,404、L27450 prompt=294,775 连续三笔 400 均在本机账本）；若 000 侧同窗口有 400 行，对照其 `upstream_error` 键集与本机两键形是否一致，佐证 / 推翻「两边错误体结构不同」的前提；若 000 侧无 400 行，明确回执（亦为证据）。
- **收讫判据**：窗口内 400 行逐行列出或明确「窗口内无 400 行」。

### ④ 000 侧 `002终端` 条目声明值（参照，非账本）

- **索要对象**：000 侧客户端 `models.json` 中 `002终端` 条目的 `maxInputTokens` / `maxOutputTokens` 现读值（连同条目 `url` 一并提供）。
- **注明**：这是**客户端 models.json 字段**，网关账本不记——账本行中只有实际 `prompt` 读数与上游错误体 `message` 内的上下文上限数字（如 L386 的 `262144`），没有声明值落盘。故 ④ 不是账本索要，仅作参照：用于核「客户端按声明值自检」与「引擎真值 262,144」是否一致，以及 9,801 差额是否与声明上限相关。
- **用途**：参照项，不单独定谳协议；与 ①–③ 账本行交叉使用。
- **收讫判据**：条目 `url` + 两个 `max*` 声明值现读原文；若 000 侧无 `002终端` 条目，明确回执（本机侧 `002终端` 为别名，000 侧未必有同名条目）。

---

## 5. 结论与未核实项

1. **「凭 000 侧账本行即可定谳协议路径与错误体结构」——成立，有条件。** 条件即 §3 判读规则：gate-events 同秒准入行 `route` 为直接证据（`collector_proxy.py:3062` 无条件落盘）；requests 行 `route` 在场 ⇒ responses（`:3081-3082`）；`upstream_error.error` 键集对超窗 400 可反推路径（chat 两键 / responses 四键，ERRBODY §1.2）。例外：`upstream_error` 缺位或为纯字符串时键集判读失效（§3 表），此时协议仍可由 gate-events `route` 定谳，错误体结构则只能标「待 000 侧材料」（须另索客户端日志或上游原文——但协议定谳不受影响）。
2. **9,801 差额成因：待 000 侧材料。** 本机只确立差额算术（298,680 − 288,879 = 9,801）与本机侧读数（L27375 全文 §1.2）；差额落在哪一环（不同历史快照 / 压缩重发后计数 / 别名改写）须待 ① 行全文逐字段比对后判读，本件不预设成因。
3. **10:11:30 协议路径与错误体结构：待 000 侧材料。** 本机同秒行（L27467，prompt=96,404 成功）已排除为该笔（§1.4）；000 侧行未到之前，任何「10:11:30 走 responses / 带 code」的表述均为未核实推断。
4. **00:08:42–00:08:43「转投 000 本机模型」那一发：待 000 侧材料。** 本机同窗口无 LLM 主路行（§4-②）；该发是否走 responses、是否先收到带 `code` 的 400，均未核实。
5. **客户端 PTL 触发判别口径（以 `code` 判别 vs 以 `message` 文本判别）：本机材料不证实，且有反向倾向证据**（出处：`.collab/eng/ERRBODY-COMPARE-20270101.md` §4；本件不重述）。本清单的账本索要可定谳协议与错误体结构，但不直接定谳客户端判别口径——判别口径仍需 000 侧客户端日志（非本清单范围）。

## 6. 写入面自证

仅新建本件 `.collab/eng/EXT0008-LEDGER-REQUEST-20270101.md`；未修改 `.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md` 及任何既有件、账本、配置或代码。现读文件：`.work/ledger/requests-2027-01-01.jsonl`（L386、L27375、L27467、L27381 及当日 400 行全量）、`.work/ledger/gate-events-2027-01-01.jsonl`（L48、L1470、L1471、L1488）、`gateway/collector_proxy.py`（行号见 §2）、`config.json`（捕获开关现读）、`.collab/eng/ERRBODY-COMPARE-20270101.md`（§1.2/§2.3/§3/§4 出处）、`.collab/eng/ERR101004-INVEST-20270101.md`（§3 出处）。

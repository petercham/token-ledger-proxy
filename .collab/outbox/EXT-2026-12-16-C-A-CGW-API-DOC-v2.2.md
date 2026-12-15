# EXT-2026-12-16-C-A-CGW-API-DOC-v2.2 · 致 A 面 · C 服务（8080 网关内核）接口文档 · v2.2（刀二上线后换面修订稿·取代 v2.1）

体例＝对外交接件（沿本仓 outbox EXT 先例·八字段节题按交接件体例省去，自哈希行落尾）。本文＝A 侧对接 C 服务的**唯一现势接口真源**：**本版取代 `EXT-2026-12-15-C-A-CGW-API-DOC-v2.1.md`（v2.1 原件作废标注由主理登记笔承载·本席不回改原件）**；此前各回执（EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1／EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1 等）的口径凡与本文冲突处，以本文为准；增量与勘正集中登记于「变更史勘正」一节。

修订依据＝票 TK-UNIGW-TERMDOM-20261215-1 **刀二已上线**（载荷 commit `fa4b63a`·2026-12-16 00:47:44 合链）＋本团网关滚码换代＝现活体 **8080 pid `42192`**（00:48:24 起·看护 `12752` 在岗·42192 系看护子代父链直证）。本版＝对刀二载荷改变了的**一切身份/台账/回显面值**做现读换面（申报面两键、key 台账更名迁移、遮位七枚退场、print 前缀族、history 提交标签、ledger 具名）；命名域三裁（`/comfy/*`／`/v1/*` LLM 专属／查询面主格 `GET /comfy/status`）＝刀一已落码＝沿 v2.1 在册不换面（本轮复核确认）。

全部面值＝本轮成稿时对**运行中进程**（pid `42192`·8080 现听＝`netstat -ano` 现跑直证·2026-12-16 02:07 窗取证·HTTP 探针 `Date`/盘读 mtime 对齐 2026-12-16 日键）与现码（git HEAD＝`4a9b48f`·刀二载荷 commit `fa4b63a` 系 HEAD 祖先）现读／现网对读截取，零凭记忆、零猜测。取证＝只读探针窗（GET／无害 405-400-404 形制·零写路径零提交作业·转录脱敏在册·落 `.scratch/ARCG-APIDOCv22-1216/`）。**本轮无明文对接凭据**（前稿转交之明文 key 文件已焚），带 key 探针不可行＝凡需带 key 才能现读的对外回包面（插件二层 401 具名 message、405/404 三段体、`/comfy/status`/`/comfy/ports` 全回包、`/ledger-metering` envelope），一律如实登记＝**「带 key 面＝刀二 QA 窗（判词 `fc99815f`）读数沿册＋A 侧持 key 复跑」**，并以现码行号指针补注面值来源，禁造数。样例中的凭据一律以占位符 `<API_KEY>` 表示；样例行内键指纹/键标签按 `<fp8>`／`<label>` 形制脱敏（形制面值真实、值面脱敏）。

## 0. 服务面总览

- 单一对外口＝**`http://<C机>:8080`**（现读 listen＝`0.0.0.0:8080`·`config.json` :6；本机 LAN IPv4 现读＝`192.168.31.148`（WLAN 接口·址候 C 侧知会，非永久承诺））。
- 内核＝`gateway/collector_proxy.py`（LLM 反代＋计量＋两层闸）；Comfy 分段网关插件＝`gateway/plugins/comfy_split/comfy_gateway.py`，以 `gate_kind:"handler"` 进程内形制挂在同一 8080 口（`plugin_declaration.json` business_gate 段＝`config.json` backend_plugins 运行态同值＝三处一体律刀二后保持）。**8188 独立进程已退役**：现网 `netstat` 现跑＝8188 零监听（沿 v2 轮直证·本轮 8080 单听直证）。
- 内核版本面值＝`rev17z`（本轮现跑 `GET /capabilities` 回包 `gateway.version` 直证）；LLM 上游＝`http://127.0.0.1:8787`（basalt·engine 0.7.2）。
- Comfy 上游三实例（进程内插件腿之对端）＝vport **1101（D·comfy-A）／2001（T·comfy-B）／3001（V·comfy-V6）**（`config.json` `guard_entries` 现读 role 对位＋本轮 `netstat` 现跑直证三 vport 各在听＝1101/2001/3001 全 LISTENING·pid `60096`/`53724`/`16488`）。
- **命名域（刀一已落码·D-20261215-ROUTEDOM 三裁·本轮复核确认）**：生成域对外面全部挂 **`/comfy/*`**（本插件别名＝`comfy`＝`{插件别名}/*` 统一入列规范＝门层申报只挂单枚前缀 `/comfy`＋过渡窗内显式补一枚别名旧路〔见 §4.0 一处具名〕）；**`/v1/*`＝LLM 域专属命名空间**＝生成域对 `/v1` 下任何路径零承诺。
- 请求在 8080 上的分流次序（现码 `collector_proxy.py` 现读）：**auth 顶闸（default-deny）→ 门前缀问讯（`_gate_query` :125→`gate_registry.door_hit` :602＝`path == p or path.startswith(p + "/")`）→ 命中＝进程内插件腿 / 未命中＝LLM 面或上游透传**。闸先于路由＝不带 key 的任何路径一律 401，先于 404/405。门辨腿按去前缀裸路径匹配（插件件 `comfy_gateway.py` `_ALIAS_PREFIX` :3825／`_strip_alias_prefix` :3828／`_door_path_face` :3837＝middleware 单点剥一次 `/comfy`＝插件路由册按裸路径注册，如 `/comfy/status` 进门后按 `/status` 命中 handler）。

## 1. 鉴权与闸面

### 1.1 两层闸（串联·两册并种才通）

- **第一层＝内核 key 闸**：`collector_proxy.py` POST 面 :2333／GET 面 :2662。豁免闭集 `_AUTH_ALLOW`（代码钉死 :1182-1184）＝`/capabilities`、`/v1/capabilities`、`/gateway/status`、`/ext.json`、`/monitor` 族、`/monitor.js`、`/monitor.css`、`/monitor-sprite.svg`、`/ext.js`、`/health`——**不含任何生成域路、不含 `/ledger-metering`**。册源＝config `auth_key_files`＝`["data/auth-keys.json"]`（现读）。内核册现读＝六枚 fp8 行＋`_usage` 说明行（本轮盘面直证：六枚 fp8＋`_usage`）。
- **第二层＝插件 key 闸（门闸）**：`comfy_gateway.py` `auth_key_middleware` :2467 起——(method×path) 全矩阵 default-deny、豁免清零；闸先于路由。册＝**`data/comfy-split-leg/gateway_keys.json`**（mtime 守卫热读，补册即恢复；**册名随刀二由旧插件台账迁至新名＝本轮现读在册新名单源**）。旧插件 key 台账已退役在场外＝`archive/config-bak/*.retired-20261216`（QA 窗 sha 对新册恒等直证·见 §6-2）。插件册现读＝三枚 fp8→label 行＋`_usage` 说明行（本轮盘面直证：三枚 fp8＋`_usage`＝含 A 侧联调专用一枚）。
- 两层叠加效果（A 侧实用判读）：不带 key／key 不在内核册 → 内核 401（§1.3 逐字 body）；key 在内核册但不在插件册 → 打生成域路时插件 401（§1.2）。两册都由 C 侧种，A 侧只持值。

### 1.2 取头制式与 fp8 指纹律（两层同制）

- 凭据头＝`x-api-key: <API_KEY>` 或 `Authorization: Bearer <API_KEY>`（`bearer ` 前缀大小写不敏感剥除；`Authorization` 取序先于 `x-api-key`＝内核 `gateway/keyauth.py` 与插件 `plugins/comfy_split/keyauth.py` `key_fp_from_headers` :140 起同款律）。带 key 两制式在 `/comfy/status` 各回 200 等价＝**刀二 QA 窗（判词 `fc99815f`·K-3）读数沿册**（本轮无明文 key 不复打带 key 腿·A 侧持 key 复跑断言）。
- **凭据形制硬注（V-6·沿册）**：生成域路必须喂**裸 key**。用 HTTP Basic 包裹喂门＝fp 落错值 → 插件二层 401 `invalid_key`。**该 401 具名回显 message 面值随刀二换面**（见下 §1.2 末注·现码具名直证；带 key 现网复跑＝QA 窗＋A 侧）。内核一层的 `WWW-Authenticate: Basic` 提示头不构成对生成域路的凭据形制承诺。
- fp8 指纹律＝`sha256(raw 字节) hexdigest[:8]` 小写十六进制（raw＝剥头后键值字节·插件 `keyauth.py` :155 现读）。**raw key 永不落盘**，两册只存 fp8→label 反查行。指纹工具腿＝`python gateway/plugins/comfy_split/comfy_gateway.py --fp <key>`（进程参数面停留，零日志零册写）。
- 插件 401 具名码四值闭集（`_key_denial` :2438·`auth_key_middleware` 内四调用 :2499/:2503/:2507/:2510），三段体形制：

      {"error": {"message": "<具名因由>", "type": "auth_error", "code": "keys_unset|key_unset|invalid_key|key_auth_error"}}

- **具名 message 面值随刀二换面（本轮现码逐字直证·码源 `comfy_gateway.py`）**：`keys_unset`→`"gateway key ledger not available"`（:2499）／`key_unset`→`"no gateway key provided"`（:2503）／`invalid_key`→`"gateway key not registered"`（:2507）／`key_auth_error`→`"gateway key gate error"`（:2510）。四枚前缀族已随刀二由旧身份名统一换为 `"gateway"` 口径（print 前缀族清算同刀·仓内旧前缀 print 零在位＝本轮 grep 直证 0 命中）。**注**：插件二层具名面须带合法内核 key 才能现网触达（否则内核一层 401 先行）＝本轮无明文 key 不可现跑＝面值来源＝现码行号直证＋QA 窗带 key 复跑沿册；A 侧解析以 `code` 四值闭集为准，message 文本不作跨版硬断言。

### 1.3 内核 401 逐字 body（default-deny 顶闸）

不带 key 打任何非豁免路（本轮现网对读 GET `/comfy/status`＝401 直证·本轮另直证 GET `/comfy/ports` `/comfy/history` `/comfy/queue` `/comfy/object_info` `/comfy/system_stats` `/comfy/view` `/comfy/ws` `/comfy/metering` `/comfy/nonexistent-probe` `/history` `/queue` `/ports` `/ws` `/v1/models` `/metrics` `/ledger-metering` `/nonexistent-xyz` ＝全部 401 同体·字节对等 sha 前 8 `8142eac3`），响应体逐字（码源 :1181 `_AUTH_401_BODY`，字节级沿引擎 0.7.1 形制＝NAS 解析器零改动）：

    {"error": {"type": "authentication_error", "message": "missing or wrong API key"}}

响应头恒带 `WWW-Authenticate: Basic realm="gateway"`（本轮现网对读在案·Content-Length 82 直证）。

## 2. LLM 面逐路由

以下全部在 8080 同一口。本节路由名＝面值不变（`/v1/*` LLM 域专属承接＝用户裁定②白纸）；内容样例除注明本轮现跑者外**沿 v2 轮现跑快照**（本轮零 LLM 内容重捕＝取证窗不烧上游；鉴权面/命名域面本轮直证零扰动）。

### 2.1 POST /v1/chat/completions

- 鉴权＝内核 key 闸（非豁免）。
- 请求体＝OpenAI Chat Completions 形制（`model`、`messages`、`max_tokens`、`stream` 等）。并发闸：`max_inflight=6`（现读 config），超并发进网关排队按序等待、不拒绝；排队期流式请求先收 `: keep-alive` 心跳行（v2 轮 stream=true 现跑直证），等满 `gate_wait_s`（600s）照样转发。
- 成功回包（stream=false·v2 轮现跑快照）：

      {"id": "chatcmpl-1662a1c3e2df4f26a1b8fafb", "object": "chat.completion", "created": 1797338970, "model": "qwen3.8-flash-next-iq3_s", "choices": [{"index": 0, "message": {"role": "assistant", "content": null, "reasoning_content": "…"}, "finish_reason": "length"}], "usage": {"prompt_tokens": 54, "completion_tokens": 8, "total_tokens": 62, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 8}}, "timings": {…（截）}}

- 流式＝SSE `data:` 块逐片（`object:"chat.completion.chunk"`）＋排队期 `: keep-alive` 注释行。
- 错误码闭集（本路）＝401（§1.3）；上游引擎错误沿上游回包透传（内核不改字节）。
- 注意：该路不经插件门、不落 `kind:"gate"` 计量行；对话计量行以 `src:"proxy"` 形制落 requests 册（§3）。

### 2.2 POST /v1/messages

- 鉴权同 2.1；Anthropic Messages 形制透传。成功样例（v2 轮现跑快照·截）：

      {"id": "msg_10a8bbd69b70406f9d5fba33", "type": "message", "role": "assistant", "model": "qwen3.8-flash-next-iq3_s", "content": [{"type": "thinking", "thinking": "…", "signature": ""}], "stop_reason": "max_tokens", "usage": {"input_tokens": 54, "output_tokens": 8, "cache_read_input_tokens": 0}, "timings": {…（截）}}

### 2.3 GET /v1/models

- 鉴权＝内核 key 闸。回包＝上游引擎原样（v2 轮现跑快照·截）：

      {"object": "list", "data": [{"id": "qwen3.8-flash-next-iq3_s", "owned_by": "basalt", "status": {"value": "loaded"}, "meta": {"n_ctx": 262144}, "architecture": {"input_modalities": ["text", "image"], "output_modalities": ["text"]} …}], "models": [ …同 data 镜像… ]}

- 本轮现跑无 key＝401 直证（非豁免·§1.3 逐字体）。

### 2.4 GET /health（免 key）

- 在豁免闭集内（`_AUTH_ALLOW` :1184 逐字含 `/health`）。内核本地应答（本轮现跑）：`{"ok":true}`（11 字节·sha 前 8 `4062edaf` 直证）。注意：此为**内核本地心跳面值**，不是引擎健康面值（引擎健康读 §2.7 `/capabilities` 的 `engine_health` 段）。

### 2.5 GET /metrics

- 鉴权＝内核 key 闸（不在豁免集·本轮现跑无 key＝401 直证）。回包＝上游引擎指标 JSON 透传（v2 轮现跑快照首段）：`{"engine": {"model": "qwen3.8-flash-next-iq3_s", "max_context": 262144, "version": "0.7.2", …（截）}}`。

### 2.6 GET /monitor（免 key）· GET /ext.json（免 key）

- `/monitor`＝人用监控页（HTML·本轮现跑 200／7457 字节直证）；`/ext.json`＝其数据接口（免 key·本轮现跑 200／7249 字节直证·首段）：

      {"ok": true, "ts": 1797358075.9178739, "ram": {"used": 44869324800, "total": 67796983808}, "cpu_name": "AMD Ryzen 9 7950X 16-Core Processor", …（截）}

- 机器观测面，A 侧只读可用，非任务契约面。

### 2.7 GET /capabilities · GET /v1/capabilities（免 key·内核 LLM 面自述）

- 两条同处理器（内核 `do_GET` :2580 挂点族），**由内核作答**＝LLM 面能力自述（本轮现跑·gateway 段＋capacity 段直证·两条字节对等 sha 前 8 `a106d386`／各 4243 字节；engine_health/benchmarks 段沿 v2 轮快照）：

      {"ok": true, "object": "gateway.capabilities", "gateway": {"kind": "llm-ledger-proxy", "version": "rev17z", "listen": "0.0.0.0:8080", "upstream": "http://127.0.0.1:8787", "endpoints": {"chat": "/v1/chat/completions", "messages": "/v1/messages", "models": "/v1/models", "health": "/health", "metrics": "/metrics (needs engine key)", "monitor": "/monitor", "ext": "/ext.json", "capabilities": "/v1/capabilities"}}, "capacity": {"admission_gate": {"enabled": true, "max_concurrency": 6}, "concurrency_model": {"kind": "llm_slot_parallelism", "unit": "decode-slots", …（截）…}}, "engine_health": {…（沿 v2 快照）…}, "benchmarks": {…（沿 v2 快照）…}, "server_time": 1797358336}

- **遮位退场白纸（刀二·本轮复核确认）**：`/capabilities`／`/v1/capabilities` 现由**内核 LLM 面唯一作答**（插件进程内曾注册的同名遮位枚已随刀二清算退场＝见 §4.0/§6-3）＝此径不再存在插件答与内核答并存。生成域能力/端口自述认 **`GET /comfy/ports`**（§4.10），实例数＋占用主面＝**`GET /comfy/status`**（§4.9）。

### 2.8 GET /gateway/status（免 key·内核统一状态面）

- 内核本地作答（:2580 挂点族）。本轮现跑全量（采样瞬间 LLM 零在途＝in_flight:0 为活数据面值）：

      {"schema": "unified-status/v0", "machine_id": "AI-Space002", "domain": "llm", "generated_at": 1797358079, "ports": [{"vport": 8080, "engine": "basalt", "gpu_bind": null, "vram_gb": null, "available": 6, "current_tasks": {"in_flight": 0, "queued": 0}, "engine_live": {"capacity": 6, "active": 0, "queued": 0}}]}

- **面值换代白纸（V-4②·刀一裁定四·刀二后唯一落 kernel 直证）**：`generated_at` 现值＝**epoch 秒整数**（码源 :1169-1172 `int(time.time())`），**不再是日历字符串**——A 侧解析器不得再按日历串解析该字段；刀二遮位清算后本 epoch 臂＝全网关唯一 `generated_at` 落点（插件侧先例面随遮位退场·见 §6-3）。
- 注意：`domain:"llm"` 单 port 行＝LLM 域面值；生成域三 vport 活数据在 **`/comfy/status`（§4.9）**，两面不混。

## 3. 计量出口 · GET /ledger-metering

- 鉴权＝内核 key 闸（**不在豁免闭集**·本轮现跑无 key＝401 直证）。
- **开闸态现读＝已开**：`config.json` `meter_exit_enabled = "1"`（本轮现读）；闸＝热读（无需重启），缺省/缺席＝关（关态该路落透传腿＝上游 404，与 401 分立两格·码源 :2690 挂点＋`_meter_exit_settings` :1528 起 fail-closed）。上限键现读＝缺省面值（`meter_exit_max_rows`＝2000／`meter_exit_max_bytes`＝1048576）。
- 参数：`stream` ∈ 闭集 {requests, rejects}（缺省 requests）；`file`＝日键（**面值以回包 envelope 的 `file` 字段为准**；不自行拼历法日键）；`since`＝纯字节偏移游标（缺省 0；非数值/负＝400 `"shape_error: since must be an integer byte offset"`（v2 轮 400 直证）；越界→`reset:true` 从该 stream 最早在册册 0 重放＝fail-safe 永不 4xx（v2 轮直证））。
- 游标语义：`cursor_next`＝最后已消费行之后的字节偏移（截断位即续拉位）；非行首入参自动对齐下一行首；只回完整行（append 中途半行不可见）；本册读空＋`file` 面值前进＝换册观察信号；`rows`＝册内 JSON 对象原样数组（零增/零删/零改名，畸形行跳过）。双封顶首行豁免、触顶 `cursor_next` 截断续拉。
- envelope＝九键闭集 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`。带 key 现跑 envelope 面值沿册（本轮无 key 不复打）；**日键面值本轮盘面现读勘正**（V-4③ 更新）：磁盘现读当日册＝`data/requests-2026-12-16.jsonl`（正常日键面值·刀二滚码当日在册），era 污染册 `requests-2026-12-15.jsonl` 已为历史遗留册（前日面）＝A 侧仍以 envelope 回显 `file` 为消费游标依据，勿按本地历法拼键。
- 行例（本轮盘读真实行·label/fp 脱敏）——LLM 对话行：

      {"ts": "…", "src": "proxy", "model": "qwen3.8-flash-next-iq3_s", "key": "<label>", "fp": "<fp8>", "ip": "127.0.0.1", "prompt": …, "cached": …, "gen": …, "gen_ms": …, "new_prompt": …, "decode_tok_s": …, "seq": …}

- 生成域门命中行以 `kind:"gate"` 判别（本轮盘读真实行·脱敏·`route` 面值＝`/comfy/*`）：

      {"ts": "2026-12-16 00:49:30", "src": "proxy", "method": "GET", "route": "/comfy/status", "fp": "<fp8>", "ip": "127.0.0.1", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 16, "kind": "gate", "seq": 28720}

- **`plugin_id` 面值现读已随刀二滚为 `"comfy-split-gateway"`**（本轮当日册 `data/requests-2026-12-16.jsonl` 现读直证＝滚码后新行 plugin_id 全部新值·一枚旧值为滚码前同册尾巴沿史）；**旧日册史行不回改**（`requests-2026-12-15.jsonl` 现读＝旧 `plugin_id` 面值全量在册＝append-only 史面律）。A 侧按 `kind:"gate"` 判别路族、勿按 `plugin_id` 现值做硬断言跨版承诺；按 `route` 前缀做生成域归因过滤＝按 `/comfy/` 前缀。
- A 只消费不改写：读面只读既有滚动册，无写路径；两流（requests/rejects）各册各锁、永不合并。

## 4. Comfy 分段网关语义（生成域·8080 同口·命名域 `/comfy/*`）

### 4.0 对外可达闭集＝门单前缀 `/comfy`（＋过渡别名一枚）

内核按申报件 `business_gate.route_prefixes` 前缀命中转交插件（`gate_registry.door_hit` :602）。**申报现读＝`["/comfy", "<过渡别名>"]`**（第一枚＝`{插件别名}/*` 统一入列规范单枚前缀；第二枚＝**过渡窗兼容路 `/facade/status`·候退场**＝A 切改后另笔退役刀随退＝本文唯一具名处）。**对外可达闭集＝11 路**：`POST /comfy/prompt`、`GET /comfy/history`、`GET /comfy/history/{pid}`、`GET /comfy/queue`、`GET /comfy/view`、`GET /comfy/object_info`、`GET /comfy/system_stats`、`POST /comfy/free`、`POST /comfy/interrupt`、`GET /comfy/ws`、`GET /comfy/status`、`GET /comfy/ports`（history 双形制）。

**旧裸名十路已退场**（`/prompt` `/history` `/queue` `/view` `/object_info` `/system_stats` `/free` `/interrupt` `/ws` `/ports`）：不再命中门＝落内核透传腿、由 LLM 上游作答 404 `{"error": {"message": "not found"}}`（沿 v2.1 直证·本轮无 key 层先闸 401＝带 key 上游 404 面沿册）。**唯一例外＝过渡别名一枚在岗**（同 handler、回包字节对等＝QA 窗 K-3 字节对等直证）。

**遮位/对内死注册七枚退场（刀二已上线·本轮现码直证）**：插件路由册在册闭集由 **20→13 枚**＝旧遮位七枚（内核先答面 `/gateway/status` `/health` `/capabilities` `/v1/capabilities` 插件腿＋`/v1/ports`＋`/watchlist`＋旧状态裸名路）连同配套死腿 handler 一并清算退场（本轮现读 `_build_app` :4072-4094＝在册只列 13 枚＝11 路＋过渡别名一枚＋计量 env 闸条件枚）。退场语义＝该七枚旧径经 8080 落内核先答（内核在册者）或透传 404（内核不在册者），**插件本体对这些旧径零注册**＝QA 窗 K-2 带 key 现跑直证归谁分辨（`/capabilities`/`/v1/capabilities`/`/health`/`/gateway/status`＝内核 200 零扰动·旧状态裸名死腿/`/watchlist`/`/v1/ports`＝404 内核形制·死腿具名册见票面白纸沿册）；本轮无 key＝内核一层先闸 401（§1.3 直证）。`/v1/ports` 退场＝`/v1/*` LLM 域专属命名空间白纸强化（用户裁定②）。

**控制面三枚退场（刀一·更名即退场不保留）**：`GET /comfy/report`、`POST /comfy/stop`、`POST /comfy/switch` 已从注册册移除＝门前缀内、注册层 default-deny → **404 `route_not_registered` 插件具名**（沿 v2.1 直证·属预期非回归）。两形制分措：**旧径未命中门＝上游透传 404**；**新径在册未注册＝插件兜底臂具名 404**。

A 侧对接**只按 §4.1-§4.12 的 12 路（单前缀 11 路×history 双形制）行事**；插件在册不可达路／遮位退场枚／过渡别名＝对内运维面或过渡窗兼容，不构成对外承诺。

错误臂（LEGFAC 修复在册·commit cca53ce 系现 HEAD 祖先·本轮现码 `_build_app` 兜底臂 :4446-4454 直证）：门前缀内但插件路由册未命中＝**404 具名三段体**；方法不匹配＝405 同族；真运行时异常仍 502 具名。三具体：

    404 → {"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}
    405 → {"error": {"message": "http error 405", "type": "route_error", "code": "http_error_405"}}
    502 → {"error": {"message": "runtime handler failed", "type": "runtime_error", "code": "runtime_handler_failed"}}

本轮现网对读（无 key 层）＝非在册 `/comfy/nonexistent-probe` 落内核一层 401（闸先于路由直证）；带 key 具名 404/405 面＝QA 窗（`fc99815f`·K-2/T9c 七格）读数沿册＋A 侧持 key 复跑。

### 4.1 POST /comfy/prompt（提交）

- 鉴权＝两层闸。请求体＝`{"prompt": <workflow graph dict>, "client_id": "<可选 str>"}`（非字符串 client_id 按缺位处理）。
- 成功回包（v2 轮完整周期直证·形制不变）：

      {"prompt_id": "9085fe2790004f9a8bd9b8db573dc1a6", "node_id": "9085fe2790004f9a8bd9b8db573dc1a6"}

  **prompt_id 由插件自生成（uuid4 hex），两键同值**；后续 /comfy/history、/comfy/ws、/comfy/queue 全以该 pid 为键。
- 无选路面：提交即入整机任务级 FIFO，目的地由车道体系自派（选路概念整体不成立）——A 单点代发零选路参数。
- 错误码：400 具名 shape 族（本轮现码直证·码源 `h_prompt` :2219/:2232-2234）——

      {"error": {"message": "missing prompt graph", "type": "shape_error", "code": "missing_prompt_graph"}}

  另一式 `missing_class_type`＋`nodes` 键沿 v2 轮直证（本轮现码 :2242-2246 在册）；403 权重族具名＝`weights_manifest_missing`／`weights_not_registered`；401 两层闸面（§1）。
- 注意：提交成功即落任务计量提交行（`mmd-comfyui-task-metering/v0` 两阶段行制＝对内观测面）；`kind:"gate"` 门行另落 requests 册（§3·route 面值＝`/comfy/prompt`）。

### 4.2 GET /comfy/history（完成态列表）

- 鉴权＝两层闸。回包＝`{pid: entry}` 字典＝进程内 JOBS 中 state∈{done,error} 者。entry 行制沿 ComfyUI 原生：`prompt`/`outputs`/`status.status_str`（done→"success"、error→"error"）/`status.completed`。

### 4.3 GET /comfy/history/{pid}（单任务取回）

- 鉴权＝两层闸。**回包＝entry 本体，非原生 `{pid: entry}` 包裹层**（单键直接回 `done.get(pid, {})`）。
- **执行窗内返 `{}`（200）**：该面只列 done/error 作业；完成唯一权威源＝state 翻转。**轮询须持续到非空**（或旁证 `/comfy/queue`）。
- 未知 pid／已易失 pid 同样回 `{}`（200）＝与执行窗内读数不可分辨（§7 易失面）。
- entry 样例（**刀二换面后形制·内部提交标签面值现读直证**＝`history_entry` 构造 `comfy_gateway.py` :310＝`[pid, "gateway", graph, {}, ""]`）：

      {"prompt": ["9085fe2790004f9a8bd9b8db573dc1a6", "gateway", {…（graph 回显·节点字典省略）…}, {}, ""], "outputs": {"3": {"audio": [{"filename": "indextts25_00007.flac", "subfolder": "", "type": "output"}]}}, "status": {"status_str": "success", "completed": true}}

- 注：history 回显内部提交标签随刀二滚为 `"gateway"`（v2.1 该位沿册旧标签＝本轮换面·A 侧勿按标签字面值做跨版硬断言·产物取数按 `outputs[*]` 键）。带 key 完整 entry 现跑＝A 侧持 key 复跑。

### 4.4 GET /comfy/queue

- 鉴权＝两层闸。回包＝两键闭集 `{"queue_running": [[pid, graph], …], "queue_pending": [[pid, graph], …]}`（沿 v2.1 空窗直证·本轮无 key 层先闸 401）。

### 4.5 GET /comfy/view（产物读取·query 形制）

- 鉴权＝两层闸。`GET /comfy/view?filename=&subfolder=&type=`＝query 原样透传上游输出腿，回 body 原字节＋content_type。
- 正确姿势＝**两步组合**（ComfyUI 原生标准姿势）：第一步 `GET /comfy/history/<pid>` 读 `outputs[*][*].filename/subfolder/type`；第二步拼 `/comfy/view` query。
- **`/comfy/view/<pid>` 不存在**（插件从未注册该路，ComfyUI 原生亦无）＝现返 404 具名（§4.0 第一式）。
- **不存在文件面值如实白纸**：不存在的 filename → 上游回**空 body**（200／Content-Length: 0／application/octet-stream·沿 v2.1 直证）＝插件不判存在性、原样透传；A 侧应以空 body 为失败信号。产物文件在 C 机 ComfyUI 实例 output 目录跨换代持久（沿 v2.1 字节级恒等直证）。

### 4.6 GET /comfy/object_info

- 鉴权＝两层闸。代理上游 comfy-A（1101）原样回（沿 v2.1 快照＝200／约 3,960,557 字节 ComfyUI 节点库全量）。大体积，A 侧不宜高频。

### 4.7 GET /comfy/system_stats

- 鉴权＝两层闸。代理 comfy-A（1101）原样回（沿 v2.1 快照节选）：

      {"system": {"os": "win32", "comfyui_version": "0.44.2", "required_frontend_version": "1.57.6", …（截）…}, "devices": [ …（沿 v2 轮快照·单卡行）… ]}

  面值＝comfy-A 单实例视角（1101），非三机全景。上游不可达时插件回 502（body＝error 字符串）。

### 4.8 POST /comfy/free · POST /comfy/interrupt

- 鉴权＝两层闸。整机语义＝向 A/B 车道对端 fan-out（单腿失败不炸面）。回包恒 `{}` 200（沿 v2.1 现跑直证＝本轮取证窗零副作用纪律不重打 POST 语义腿）。`/comfy/free`＝整机卸载语义（观察面清空热态记录）；`/comfy/interrupt`＝body 透传上游。

### 4.9 GET /comfy/status（生成域活数据·三 vport·主面·A 侧「主生成段实例数量与占用」正面答案）

- 鉴权＝两层闸（不在内核豁免集·本轮现跑无 key＝401 直证）。主名 **`/comfy/status`**；过渡窗内别名一枚同 handler 并存（回包字节对等＝QA 窗 K-3 直证·§4.0 唯一具名）。**带 key 全回包面值＝刀二 QA 窗（`fc99815f`·K-1/K-3）现读沿册＋A 侧持 key 复跑**；本轮现码构造直证形制（码源 `h_gateway_status` :3993＋`_decl_roles_by_port` :3953＋`_running_jobs_by_port` :3967）：

      {"ports": [{"vport": 1101, "open": true, "upstream_up": true, "role": "D"}, {"vport": 2001, "open": true, "upstream_up": true, "role": "T"}, {"vport": 3001, "open": true, "upstream_up": true, "role": "V"}], "in_flight": {"1101": 0, "2001": 0, "3001": 0}, "role": "local-split", "last_good": "gen-image"}

  （QA 窗 K-1 三 vport role D/T/V＋in_flight 逐 vport 三键全 0 现读直证＝ports 键面 `[in_flight,last_good,ports,role]` 在册；`last_good` 出值与否＝档位表可装载时才出值·缺位不猜。）
- **行键 `role`（票裁定二①·码源 `_decl_roles_by_port` :3953）**＝段别 `D`/`T`/`V`，值源＝申报 `config.json` `guard_entries[].role` 按 port 对表（**本轮现读 1101=D／2001=T／3001=V**·`:200-275` 段直证）。**A 侧主生成段（DiT）实例数口径＝按 `role == "D"` 筛 `ports[]` 行数**（现申报恒等＝1）；勿以总行数当 DiT 实例数。`role` 键形制＝缺源即缺键（不造别名）。顶层 `role`＝插件自报角色（与行键 `role` 两键不同源勿混）。
- **`in_flight`＝逐 vport 在岗归因（案一口径·`_running_jobs_by_port` :3967）**＝键＝vport 字符串、值＝该 vport 中段运行作业数（提交点登记表 `job.legs` 中段归属按端口计数）；旧「自账总量复制填充」形制已随裁退役。
- **`queued` 键缺位白纸**：本面不含 queued 语义＝缺位不猜（排队可观测性另票候裁）。本面每请求现算非缓存复用。**此面即 A 侧「主生成段实例数量与占用」的正面答案**（数量＝role==D 行数、占用＝in_flight["1101"]）。

### 4.10 GET /comfy/ports（插件能力自述·虚拟 8188 身份白纸）

- 鉴权＝两层闸。**带 key 全回包面值＝QA 窗沿册＋A 侧持 key 复跑**；本轮现码构造直证形制（码源 `h_ports` :2726-2750）：

      {"ok": true, "gateway": {"port": 8188, "bind": "127.0.0.1", "submit": "/prompt", "poll": "/history", "events": "/ws", "version": "rev17g"}, "dit_ports": [], "routable": false, "server_time": <epoch int>}

- **白纸（V-2 沿册）**：`dit_ports: []`＋`routable: false`＝整合态行源退化形制（runtime patrol 不随起）＝**A 侧解析器不得据 `dit_ports:[]` 判「无 DiT 实例」**；生成域实例数/占用真值**只认 `GET /comfy/status`（§4.9）**。
- **白纸**：`port:8188`＝插件自报的**虚拟身份面值**（历史独立分段网关遗留自述·码源 `_SERVE_PORT` :242）。现势形态＝插件为内核进程内 handler，**8188 无任何监听套接字**（本轮 netstat 现跑＝8188 零监听直证）。A 侧一律经 8080 打本面各路；该字段只作版本自述语义锚点，不是可连地址。`version:"rev17g"`＝插件自身版本针（码源 :2746），与内核 `rev17z` 两值并存非矛盾。回包内 `submit/poll/events` 三值＝插件内部裸路径面值（进门后的内部名），**对外可达名一律带 `/comfy` 前缀**（§4.0）。
- **`/v1/ports` 已随刀二遮位清算退场**（插件零注册·且 `/v1/*`＝LLM 域专属命名空间＝用户裁定②白纸 V-7）＝生成域能力自述只认 **`/comfy/ports`**。

### 4.11 GET /comfy/ws（事件帧面）

- 鉴权＝两层闸（不带 key 的 upgrade 请求同样 401 先闸·本轮现跑直证）。带 key＋Upgrade 头＝内核完成 RFC6455 握手 101 后裸帧交插件（带 key 101 面沿 v2.1 直证·本轮无 key 层先闸）。
- `GET /comfy/ws?clientId=<str>`。事件族沿 ComfyUI 原生六件套命名律：`execution_start`（带 prompt_id＋timestamp）／`progress`（段带重投影、单调钳位、零节点键）／`execution_success`／`execution_error`（`data.exception_message` 携错因）。连上即收一帧 `status`（码源 `h_ws` :2753-2761·本轮现码直证）：

      {"type": "status", "data": {"status": {"exec_info": {"queue_remaining": <len(QUEUE)>}}}}

- 定向推按任务归属连接闭合＝`/comfy/prompt` 的 `client_id` 与 `/comfy/ws?clientId` 对齐是定向收帧通道；不带亦可（广播面按连接闭合语义）。旧裸名 `/ws` 已退场（沿 v2.1 上游 404 直证）。

### 4.12 生成域错误码闭集汇总（A 侧解析用）

| 状态 | body 形制 | 触发 |
|---|---|---|
| 401 | 内核 §1.3 逐字 或 插件四具名 §1.2（message 前缀族随刀二换 `"gateway"` 口径·code 四值不变） | 任一层闸拒（含 Basic 包裹喂门＝`invalid_key` §1.2） |
| 403 | 权重族具名（`weights_manifest_missing`/`weights_not_registered`） | 提交段权重准入 |
| 400 | shape 族具名（`missing_class_type`＋`nodes`／`missing_prompt_graph`） | 提交段图校验 |
| 404 | `route_not_registered` 三段体（§4.0 第一式） | 门前缀内、插件册未命中（含 `/comfy/view/<pid>`、退场三枚控制面、退场遮位落注册层者） |
| 405 | `http_error_<status>` 三段体 | 插件册内方法不匹配（`GET /comfy/prompt`、`GET /comfy/free` 等） |
| 502 | `runtime_handler_failed` 三段体 | 插件真运行时异常 |
| 上游 404 | `{"error": {"message": "not found"}}` | 门前缀未命中的路落透传腿（旧裸名十路现状即此·非插件答） |

## 5. 容量/能力面（两面分列·不混）

- **LLM 面**＝`GET /capabilities`／`GET /v1/capabilities`（免 key）＝内核 rev17z 全 JSON（§2.7）：`capacity.admission_gate.max_concurrency=6`（本轮现跑直证）、`concurrency_model` 白纸「decode-slots ≠ 独立 worker 实例数，调度方不得按槽数当实例」。`/v1/*` 命名空间＝LLM 域专属（用户裁定②）。
- **生成域面**＝`GET /comfy/status`（带 key）＝三 vport {1101,2001,3001} 开关态＋`role` 段别行键＋各道 `in_flight`（§4.9 样例）＋`GET /comfy/ports` 端点自述闭集 `{submit:"/prompt", poll:"/history", events:"/ws"}`（退化态白纸 V-2 沿册）。
- 两面各自独立作答：`/capabilities` 不含生成域 vport；`/comfy/status` 不含 LLM 槽位。`/gateway/status`（§2.8）＝内核统一状态壳、现值只列 LLM 域 port 行＋epoch 面值（本轮现跑直证）。

## 6. 变更史勘正（v2.1 → v2.2·逐枚面值滚更·append-only）

1. **身份申报面两键面值滚（刀二已上线·commit `fa4b63a`·滚码窗 pid 42192）**：插件门键身份 `plugin_id` 由旧值滚为 **`comfy-split-gateway`**（本轮现读申报 `plugin_declaration.json`＋`config.json` backend_plugins 运行态同值＋当日计量册新行全量直证）；`face_values` 段 kind 键面值滚为 **`comfyui-split`**（该键键名沿册零滚只滚面值＝键名属票面点名册＝本件不重誊·本轮现读申报 :301／内码镜像 :97 直证）。三处一体律（申报件·config 运行态·计量行）保持。
2. **key 台账更名迁移**：插件 key 闸册由旧台账名迁至 **`data/comfy-split-leg/gateway_keys.json`**（本轮现读在册＝新名单源·三枚 fp8→label 行＋`_usage`·`keyauth.keys_path()` 单点滚·:60-64 直证）；旧台账退役入 `archive/config-bak/*.retired-20261216`（QA 窗 sha 对新册恒等直证）。A 侧无感＝两册由 C 侧种·A 只持值。
3. **遮位七枚死注册退场＝插件路由册在册闭集 20→13 枚**：退场面＝内核先答面插件侧死腿（`/gateway/status` `/health` `/capabilities` `/v1/capabilities`）＋`/v1/ports`＋`/watchlist`＋旧状态裸名路，连同配套 handler 一并清算（本轮现读 `_build_app` :4072-4094＋T0a 闭集钉＝在册 13 枚＝改名 11 路＋§4.0 唯一具名过渡别名一枚＋`/comfy/status` 主面一枚（env 闸条件枚另算）。过渡别名腿**保留在岗**（A 切改后另笔退役）。
4. **print 前缀族清算**：四件 print 前缀由旧身份名统一滚为 `[gateway]`（本轮 grep 旧前缀 print 仓内 0 命中直证）。
5. **history 回显内部提交标签滚**：`prompt[1]` 标签面值由旧值滚为 `"gateway"`（本轮现读 `history_entry` :310 直证·§4.3 样例换面）。
6. **ledger 具名滚**：`LEDGER_CONTAINER_AUTHORITY` 由 `…-local-v0` 旧值滚为 **`gateway-local-v0`**（本轮现读 :660 直证·仓内零消费自描述面值）。
7. **插件二层 401 具名 message 前缀族随滚**：四枚 message 前缀统一 `"gateway"` 口径（`_key_denial` :2499/:2503/:2507/:2510 直证·§1.2 末注）；`code` 四值闭集不变。
8. **沿册零迁白纸（刀二只点名 keys 台账族·三账名目不迁）**：三账名目（准入账/档案反查账/任务计量账·文件名旧命名律）＋桥产物名/订阅命名域/在途会话标识＝运行数据面值非内码名＝append-only 史面零迁＋A 侧计量游标跨版连续律保持；旧 `plugin_id` 计量行史值零回改（§3 直证）。
9. 命名域换面（刀一·commit `cff7c69`）／`/comfy/status` 补键两枚／`generated_at` epoch 秒／门辨剥前缀臂／计量 `route` 面值滚＝**刀一已落码＝沿 v2.1 §6-6…§6-10 在册不换面**（本轮复核确认·epoch 臂刀二后唯一落 kernel＝§6-3 强化）。

（v2 及更早轮变更史沿 v2.1/v2 原件在盘可查；本版＝v2.1 全文换面替代。）

## 7. 约束与不做清单（如实白纸）

- **`/comfy/view/<pid>` 一步便利腿＝契约扩项候 A 回话另票沿册**：现势未实现（404 具名即其面值）；两步组合（§4.5）为唯一在册姿势。
- **过渡窗口径**：别名仅过渡兼容一枚＝**限期在岗**＝A 侧确认切改后另笔退场（窗内零断言变化）；旧裸名十路不在窗内（即时退场已成事实面值）。
- **`/v1/*`＝LLM 域专属命名空间**（用户裁定②白纸 V-7）＝生成域对 `/v1` 下任何路径零承诺；未来多插件各占各 `{别名}/*` 前缀，`/comfy` 单枚＝本插件别名。
- **history 跨换代易失**：JOBS＝插件进程内存面、零持久化腿。滚码/重启窗在途任务失明：进程换代后旧 pid 的 `/comfy/history/<pid>` 读回 `{}`（200），`/comfy/queue`/`/comfy/ws` 同样失明。**建议重投口径**：A 侧对「旧 pid 读到空」不判回归，按重提新作业（提交→轮询至非空→两步取产物）复跑全链路；任务↔产物持久登记归 A 侧真源，C 侧只保活期内取数。产物文件本身跨换代持久（§4.5）。
- 滚码窗预告义务沿 outbox 知会笔先例：8080 重启（watchdog relaunch）前后 C 侧随 outbox 知会，址/版本/闸面值异动同此通道。
- **刀二身份/台账/回显面值已换面**：`plugin_id`、`face_values` 段 kind 键、key 台账名、print 前缀、history 标签、ledger 具名、二层 401 message 前缀＝本件全部现读为新值（见 §6）；A 侧勿按旧值做跨版硬断言（append-only 史面律＝旧日册史行不回改）。
- 本文零凭据明文（键值不入件·只指「此前转交之对接凭据」）；样例行 fp8/label 已脱敏；本轮无明文 key＝带 key 面沿册标注如实。
- 不做清单（对 A 面）：无选路参数、无 SSE（生成域无 stream 路）、无持久化 history、无自动发凭据、无跨机产物搬运腿（产物文件在 C 机 ComfyUI 实例 output 目录，经 `/comfy/view` 读字节）。

## 附 · 本轮取证面（供 A 侧复验）

- 现网复验命令族（凭据经此前转交载体自携·值不入件）：

      curl -s -i http://192.168.31.148:8080/v1/models                          # → 401 §1.3 逐字
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/capabilities  # → rev17z 全 JSON（内核 LLM 面·遮位退场后唯一答）
      curl -s -H "x-api-key: <API_KEY>" "http://192.168.31.148:8080/ledger-metering?max_rows=2"
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/status  # → 三 vport＋role＋in_flight（主面）
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/view/anything   # → 404 route_not_registered
      curl -s -i -X POST -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/stop # → 404 route_not_registered（预期·退场枚）
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/history      # → 404 上游形制＝旧裸名已退场

- 代码真源指针（HEAD `4a9b48f`·刀二载荷 `fa4b63a`·行号现算）：内核闸与 401＝`gateway/collector_proxy.py` :1181-1184／:2333／:2662；epoch 臂＝:1169-1172；门问讯＝:125＋`gateway/gate_registry.py` :602；计量读面＝:1515 起＋`_meter_exit_settings` :1528＋挂点 :2690；插件路由册＝`gateway/plugins/comfy_split/comfy_gateway.py` `_build_app` :4072-4094（在册 13 枚）；门辨剥前缀＝:3825/:3828/:3837；插件闸＝`auth_key_middleware` :2467／`_key_denial` :2438（四调用 :2499/:2503/:2507/:2510）／`keyauth.py` `key_fp_from_headers` :140／`keys_path` :60；`/comfy/prompt`＝`h_prompt` :2219（400 臂 :2232-2234）；`history_entry`＝:310；`/comfy/status`＝`h_gateway_status` :3993＋`_decl_roles_by_port` :3953＋`_running_jobs_by_port` :3967；`/comfy/ports`＝`h_ports` :2726；`/comfy/ws`＝`h_ws` :2753；计量腿注册＝`_register_meter_exit_route` :2597（env 闸 `GATEWAY_METER_EXIT`＝本进程未开＝`/comfy/metering` 在册条件枚·与内核 `/ledger-metering` 两条腿分立）。
- C 侧取证转录（脱敏）＝`.scratch/ARCG-APIDOCv22-1216/probe-nokey-transcript.txt`（本轮只读探针窗·GET／401-200 形制·零提交作业零写路径·无明文 key）。

## 投递前对账申明（照席位「投递前对账」条目自跑）

本仓 `find -iname "*claim-register*"` 本轮现跑**零命中**＝本仓无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38 过渡期口径（沿三枚 12-15 件同判在册）。

## 纪律行

- 零凭据明文零凭据值（凭据只以「此前转交之对接凭据」／占位符指称）；
- 内容不猜不扩＝一切面值现读码或现网对读后引用（路径＋行号随值），样例行如实截取标注省略处；沿快照的样例行如实标注取证轮次；带 key 面本轮不可现跑处如实登记沿册＋A 侧复跑；
- 插件在册不可达路／遮位退场枚／退场枚如实白纸、不扩为对外承诺；两值并存处（rev17z/rev17g·虚拟 8188 口/8080 单听）如实并列不裁；
- 刀二面值（plugin_id/face_values 段 kind 键/台账名/print 前缀/history 标签/ledger 具名/二层 401 message）全部现读换面、预改零；旧日册史行不回改如实登记；
- 未解析 A 侧实现；本席零投递动作（投递归主理转递窗）；不 commit／不 push（主理收账）。

（件尾自哈希见下行）
本件自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)＝c9f4f8cf3ace8a08d6d58c3f199ad2a5d772610c156d73149ed23e050994be1a（口径如上·成文落盘后现算回填）

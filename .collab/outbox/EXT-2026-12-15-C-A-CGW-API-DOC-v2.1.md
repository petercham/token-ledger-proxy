# EXT-2026-12-15-C-A-CGW-API-DOC-v2.1 · 致 A 面 · C 服务（8080 网关内核）接口文档 · v2.1（刀一上线后换面修订稿·取代 v2）

体例＝对外交接件（沿本仓 outbox EXT 先例·八字段节题按交接件体例省去，自哈希行落尾）。本文＝A 侧对接 C 服务的**唯一现势接口真源**：**本版取代 `EXT-2026-12-15-C-A-CGW-API-DOC-v2.md`（v2 原件作废标注随落）**；此前两份回执（EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1／EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1）的口径凡与本文冲突处，以本文为准；增量与勘正集中登记于「变更史勘正」一节。

修订依据＝票 TK-UNIGW-TERMDOM-20261215-1 刀一已上线＋本席指令单 R2（`.collab/architect/指令单-APIDOCv2-术语与面值勘正-20261215-R2.md`）第二修次序＝T 表面值全量替换＋V 表现跑重捕；刀二（身份面值 `plugin_id`／`kind`／册名／回显标签）**未上线＝相应面值维持现读如实**（预改即虚）。

全部面值＝本轮成稿时对**运行中进程**（pid `26428`·8080 现听＝`netstat` 现跑直证·2026-12-15 22:28:06 滚码换代后首实例·HTTP Date 头面值 Tue, 15 Dec 2026）与现码（git HEAD＝`d26445d`·刀一载荷 commit `cff7c69`）现读／现网对读截取，零凭记忆、零猜测。取证窗＝本轮七组只读探针（GET／无害 405-400-404 形制·零写路径零提交作业·转录脱敏在册）。样例中的凭据一律以占位符 `<API_KEY>` 表示，指「此前转交之对接凭据」；样例行内的键指纹/键标签按 `<fp8>`／`<label>` 形制脱敏（形制面值真实、值面脱敏）。

## 0. 服务面总览

- 单一对外口＝**`http://<C机>:8080`**（现读 listen＝`0.0.0.0:8080`·`config.json` :6；本机 LAN IPv4 现读＝`192.168.31.148`（WLAN 接口·址候 C 侧知会，非永久承诺））。
- 内核＝`gateway/collector_proxy.py`（LLM 反代＋计量＋两层闸）；Comfy 分段网关插件＝`gateway/plugins/comfy_split/comfy_gateway.py`，以 `gate_kind:"handler"` 进程内形制挂在同一 8080 口（`plugin_declaration.json` business_gate 段＝`config.json` backend_plugins 运行态同值）。**8188 独立进程已退役**：现网 `netstat` 现跑＝8188 零监听（沿 v2 轮直证·本轮 8080 单听直证）。
- 内核版本面值＝`rev17z`（本轮现跑 `GET /capabilities` 回包 `gateway.version` 直证）；LLM 上游＝`http://127.0.0.1:8787`（basalt·engine 0.7.2）。
- Comfy 上游三实例（进程内插件腿之对端）＝vport **1101（D·comfy-A）／2001（T·comfy-B）／3001（V·comfy-V6）**（`config.json` `guard_entries` 现读 role 对位＋`GET /comfy/status` 活数据对齐＝三 vport 全 `open:true / upstream_up:true / role 在位`，本轮现跑直证）。
- **命名域（新白纸·D-20261215-ROUTEDOM 三裁落码）**：生成域对外面全部挂 **`/comfy/*`**（本插件别名＝`comfy`＝`{插件别名}/*` 统一入列规范＝门层申报只挂单枚前缀 `/comfy`＋过渡窗内显式补一枚别名旧路 `/facade/status`）；**`/v1/*`＝LLM 域专属命名空间**＝生成域对 `/v1` 下任何路径零承诺。
- 请求在 8080 上的分流次序（现码 `collector_proxy.py` 现读）：**auth 顶闸（default-deny）→ 门前缀问讯（`_gate_query` :125→`gate_registry.door_hit` :602＝`path == p or path.startswith(p + "/")`）→ 命中＝进程内插件腿 / 未命中＝LLM 面或上游透传**。闸先于路由＝不带 key 的任何路径一律 401，先于 404/405。刀一后**门辨腿按去前缀裸路径匹配**（`_ALIAS_PREFIX` :4407／`_strip_alias_prefix` :4410／`_door_path_face` :4419＝middleware 单点剥一次 `/comfy`＝插件路由册按裸路径注册，如 `/comfy/status` 进门后按 `/status` 命中 handler）。

## 1. 鉴权与闸面

### 1.1 两层闸（串联·两册并种才通）

- **第一层＝内核 key 闸**：`collector_proxy.py` POST 面 :2333／GET 面 :2662。豁免闭集 `_AUTH_ALLOW`（代码钉死 :1182-1184）＝`/capabilities`、`/v1/capabilities`、`/gateway/status`、`/ext.json`、`/monitor` 族、`/health`——**不含任何生成域路、不含 `/ledger-metering`**。册源＝config `auth_key_files`＝`["data/auth-keys.json"]`（现读）。
- **第二层＝插件 key 闸（门闸）**：`comfy_gateway.py` `auth_key_middleware` :2528 起——(method×path) 全矩阵 default-deny、豁免清零；闸先于路由。册＝`data/comfy-split-leg/facade_keys.json`（mtime 守卫热读，补册即恢复；册名随刀二迁移腿更名＝刀前现值如实）。册现读＝三枚 fp8→label 行（其中含 A 侧联调专用一枚）；内核册现读＝六枚 fp8 行＋`_usage` 说明行。
- 两层叠加效果（A 侧实用判读）：不带 key／key 不在内核册 → 内核 401（§1.3 逐字 body）；key 在内核册但不在插件册 → 打生成域路时插件 401（§1.2）。两册都由 C 侧种，A 侧只持值。

### 1.2 取头制式与 fp8 指纹律（两层同制）

- 凭据头＝`x-api-key: <API_KEY>` 或 `Authorization: Bearer <API_KEY>`（`bearer ` 前缀大小写不敏感剥除；`Authorization` 取序先于 `x-api-key`＝内核 `gateway/keyauth.py` 与插件 `plugins/comfy_split/keyauth.py` `key_fp_from_headers` :130 起同款律）。本轮现网对读：两种头制式在 `/comfy/status` 各回 200（303 字节）等价。
- **凭据形制硬注（V-6）**：生成域路必须喂**裸 key**。用 HTTP Basic 包裹喂门＝fp 落错值 → 插件二层 401 `invalid_key`（本轮现跑直证：Basic 喂 `/comfy/status` → `401 {"error": {"message": "facade key not registered", "type": "auth_error", "code": "invalid_key"}}`，换 `x-api-key` 即 200）。内核一层的 `WWW-Authenticate: Basic` 提示头不构成对生成域路的凭据形制承诺。
- fp8 指纹律＝`sha256(raw 字节) hexdigest[:8]` 小写十六进制（raw＝剥头后键值字节）。**raw key 永不落盘**，两册只存 fp8→label 反查行。指纹工具腿＝`python gateway/plugins/comfy_split/comfy_gateway.py --fp <key>`（进程参数面停留，零日志零册写）。
- 插件 401 具名码四值闭集（`_key_denial` :2499）：`keys_unset`／`key_unset`／`invalid_key`／`key_auth_error`，三段体形制：

      {"error": {"message": "<具名因由>", "type": "auth_error", "code": "keys_unset|key_unset|invalid_key|key_auth_error"}}

### 1.3 内核 401 逐字 body（default-deny 顶闸）

不带 key 打任何非豁免路（本轮现网对读 GET `/comfy/status`＝401 直证·沿 v2 轮 POST `/v1/chat/completions`、GET `/history`、GET `/queue`、GET `/v1/models`、GET `/ledger-metering`、GET `/ws`（升级臂同样先闸）＝全部 401），响应体逐字（码源 :1181 `_AUTH_401_BODY`，字节级沿引擎 0.7.1 形制＝NAS 解析器零改动）：

    {"error": {"type": "authentication_error", "message": "missing or wrong API key"}}

响应头恒带 `WWW-Authenticate: Basic realm="gateway"`（本轮现网对读在案）。

## 2. LLM 面逐路由

以下全部在 8080 同一口。本节路由名＝刀一后**面值不变**（`/v1/*` LLM 域专属承接＝用户裁定②白纸）；内容样例除注明本轮现跑者外**沿 v2 轮现跑快照**（本轮零 LLM 内容重捕＝取证窗不烧上游；鉴权面/命名域面本轮直证零扰动）。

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

### 2.4 GET /health（免 key）

- 在豁免闭集内（`_AUTH_ALLOW` :1184 逐字含 `/health`＝与 v2 §1.1 闭集列举自洽·V-3 零勘正）。内核本地应答（本轮现跑）：`{"ok":true}`。注意：此为**内核本地心跳面值**，不是引擎健康面值（引擎健康读 §2.7 `/capabilities` 的 `engine_health` 段）。

### 2.5 GET /metrics

- 鉴权＝内核 key 闸（不在豁免集）。回包＝上游引擎指标 JSON 透传（v2 轮现跑快照首段）：`{"engine": {"model": "qwen3.8-flash-next-iq3_s", "max_context": 262144, "version": "0.7.2", …（截）}}`。

### 2.6 GET /monitor（免 key）· GET /ext.json（免 key）

- `/monitor`＝人用监控页（HTML）；`/ext.json`＝其数据接口（免 key·v2 轮现跑快照节选）：

      {"ok": true, "ts": 1797338666.74, "ram": {"used": 44988309504, "total": 67796983808}, "cpu_name": "AMD Ryzen 9 7950X 16-Core Processor", …（截）}

- 机器观测面，A 侧只读可用，非任务契约面。

### 2.7 GET /capabilities · GET /v1/capabilities（免 key·内核 LLM 面自述）

- 两条同处理器（内核 `do_GET` :2580 挂点），**由内核作答**＝LLM 面能力自述（本轮现跑·gateway 段＋server_time 直证；capacity/engine_health/benchmarks 段沿 v2 轮快照）：

      {"ok": true, "object": "gateway.capabilities", "gateway": {"kind": "llm-ledger-proxy", "version": "rev17z", "listen": "0.0.0.0:8080", "upstream": "http://127.0.0.1:8787", "endpoints": {"chat": "/v1/chat/completions", "messages": "/v1/messages", "models": "/v1/models", "health": "/health", "metrics": "/metrics (needs engine key)", "monitor": "/monitor", "ext": "/ext.json", "capabilities": "/v1/capabilities"}}, "capacity": {…（沿 v2 快照）…}, "engine_health": {…（沿 v2 快照）…}, "server_time": 1797345535}

- 注意：插件进程内也注册有同名路（`/capabilities`／`/v1/capabilities` 遮位枚），但**不在此径对外作答**（§4.0 在册不可达·§6 分列口径）。生成域能力/端口自述认 **`GET /comfy/ports`**（§4.10），实例数＋占用主面＝**`GET /comfy/status`**（§4.9）。

### 2.8 GET /gateway/status（免 key·内核统一状态面）

- 内核本地作答（:2580 挂点族）。本轮现跑全量（采样瞬间 LLM 有一请求在途＝in_flight:1 为活数据面值非异常）：

      {"schema": "unified-status/v0", "machine_id": "AI-Space002", "domain": "llm", "generated_at": 1797345472, "ports": [{"vport": 8080, "engine": "basalt", "gpu_bind": null, "vram_gb": null, "available": 5, "current_tasks": {"in_flight": 1, "queued": 0}, "engine_live": {"capacity": 6, "active": 1, "queued": 0}}]}

- **面值换代白纸（V-4②·票裁定四刀一臂）**：`generated_at` 现值＝**epoch 秒整数**（码源 :1169-1172 `int(time.time())`），**不再是日历字符串**——A 侧解析器不得再按日历串解析该字段；旧形制 `"2026-12-15 20:43:41"` 那类字符串面值＝装载态解释器 stdlib 显示层 era 污染产物（OPS-1216-GWNOISE-1 环境层根因在册另案），既已换 epoch 即免疫。
- 注意：`domain:"llm"` 单 port 行＝LLM 域面值；生成域三 vport 活数据在 **`/comfy/status`（§4.9）**，两面不混。

## 3. 计量出口 · GET /ledger-metering

- 鉴权＝内核 key 闸（**不在豁免闭集**·本轮现跑无 key＝401 直证）。
- **开闸态现读＝已开**：`config.json` `meter_exit_enabled = "1"`（本轮现读 :336）；闸＝热读（无需重启），缺省/缺席＝关（关态该路落透传腿＝上游 404，与 401 分立两格·码源 :2690 挂点＋`_meter_exit_settings` :1528 起 fail-closed）。上限键现读＝缺省面值（`meter_exit_max_rows`＝2000／`meter_exit_max_bytes`＝1048576）。
- 参数：`stream` ∈ 闭集 {requests, rejects}（缺省 requests）；`file`＝日键（**面值以回包 envelope 的 `file` 字段为准**，见下 V-4 注；不自行拼历法日键）；`since`＝纯字节偏移游标（缺省 0；非数值/负＝400 `"shape_error: since must be an integer byte offset"`（v2 轮 400 直证）；越界→`reset:true` 从该 stream 最早在册册 0 重放＝fail-safe 永不 4xx（v2 轮直证））。
- 游标语义：`cursor_next`＝最后已消费行之后的字节偏移（截断位即续拉位）；非行首入参自动对齐下一行首；只回完整行（append 中途半行不可见）；本册读空＋`file` 面值前进＝换册观察信号；`rows`＝册内 JSON 对象原样数组（零增/零删/零改名，畸形行跳过）。双封顶首行豁免、触顶 `cursor_next` 截断续拉。
- envelope＝九键闭集 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`。本轮现跑（requests）：

      {"machine_id": "AI-Space002", "listen_port": 8080, "file": "2026-12-15", "cursor_from": 0, "cursor_next": 389, "reset": false, "head_ts": "2026-11-06 01:59:51", "tail_ts": "2026-11-06 02:11:42", "rows": [ … ]}

- **日键面值白纸（V-4③）**：当日册 `file` 现值＝`"2026-12-15"`（显示层 era 污染面值随入册名·磁盘现读 `data/requests-2026-12-15.jsonl` 在册·前一日为 `requests-2026-12-14.jsonl`）＝**A 侧以 envelope 回显的 `file` 为消费游标依据**，勿按本地历法拼键。
- 行例（本轮现跑真实行·label/fp 脱敏）——LLM 对话行：

      {"ts": "2026-12-15 00:00:01", "src": "proxy", "model": "qwen3.8-flash-next-iq3_s", "key": "<label>", "fp": "<fp8>", "ip": "127.0.0.1", "prompt": 158130, "cached": 156514, "gen": 452, "gen_ms": 4266, "new_prompt": 1616, "decode_tok_s": 106.0, "seq": 3472}

- 生成域门命中行以 `kind:"gate"` 判别（本轮现跑真实行·脱敏·**`route` 面值已随命名域滚为 `/comfy/*`**）：

      {"ts": "2026-12-15 22:38:55", "src": "proxy", "method": "GET", "route": "/comfy/status", "fp": "<fp8>", "ip": "127.0.0.1", "plugin_id": "comfy-split-facade", "gate_kind": "handler", "status": 200, "gen_ms": 16, "kind": "gate", "seq": 28086}

- **`plugin_id` 面值现读仍 `"comfy-split-facade"`**（身份面值随**刀二**滚为 `"comfy-split-gateway"`＝刀二后样例行现跑重捕；**史行不回改**＝A 侧按 `kind:"gate"` 判别路族、勿按 `plugin_id` 现值做硬断言跨版承诺）。A 侧若按 `route` 前缀做生成域归因过滤＝改按 `/comfy/` 前缀。
- A 只消费不改写：读面只读既有滚动册，无写路径；两流（requests/rejects）各册各锁、永不合并。

## 4. Comfy 分段网关语义（生成域·8080 同口·命名域 `/comfy/*`）

### 4.0 对外可达闭集＝门单前缀 `/comfy`（＋过渡别名一枚）

内核按申报件 `business_gate.route_prefixes` 前缀命中转交插件（`gate_registry.door_hit` :602＝`path == p or path.startswith(p + "/")`）。**申报现读＝`["/comfy", "/facade/status"]`**（第一枚＝`{插件别名}/*` 统一入列规范单枚前缀；第二枚＝过渡窗别名旧路＝A 切改后另笔退役刀随退）。**对外可达闭集＝11 路**：`POST /comfy/prompt`、`GET /comfy/history`、`GET /comfy/history/{pid}`、`GET /comfy/queue`、`GET /comfy/view`、`GET /comfy/object_info`、`GET /comfy/system_stats`、`POST /comfy/free`、`POST /comfy/interrupt`、`GET /comfy/ws`、`GET /comfy/status`、`GET /comfy/ports`（history 双形制）——**本轮 11 路逐一路可达直证**（200/405 形制各按其法）。

**旧裸名十路已退场**（`/prompt` `/history` `/queue` `/view` `/object_info` `/system_stats` `/free` `/interrupt` `/ws` `/ports`）：不再命中门＝落内核透传腿、由 LLM 上游作答 404 `{"error": {"message": "not found"}}`（本轮现跑：`GET /history`、`GET /ports`、`GET /ws` 全该形制·Server 头双枚直证＝内核 `BaseHTTP/0.6 Python/3.11.5`＋上游 `BaseHTTP/0.6 Python/3.13.14` 归因上游）。**唯一例外＝`GET /facade/status` 别名在岗**（同 handler、回包字节对等＝本轮直证 Content-Length 均 303·body 逐字同）。

插件路由册（`comfy_gateway.py` `_build_app` :5104-5157）另注册有 `/facade_status`、`/gateway/status`、`/health`、`/watchlist`、`/capabilities`、`/v1/capabilities`、`/v1/ports`、`/facade_status` 等遮位/对内枚，**均不在门前缀内＝经 8080 不可达插件本体**：这些旧径路径落透传腿、由上游作答 404（本轮现跑：`GET /facade_status`、`GET /facade/metering`＝上游 404 形直证）。**控制面三枚退场（更名即退场不保留）**：`GET /comfy/report`、`POST /comfy/stop`、`POST /comfy/switch` 已从注册册移除＝门前缀内、注册层 default-deny → **404 `route_not_registered` 插件具名**（本轮现跑三枚全直证·属预期非回归）。两形制分措：**旧径未命中门＝上游透传 404**；**新径在册未注册＝插件兜底臂具名 404**（LEGFAC cca53ce 系）。

A 侧对接**只按 §4.1-§4.12 的 12 路（单前缀 11 路×history 双形制）行事**；插件在册不可达路／遮位枚＝对内运维面，不构成对外承诺。

错误臂（LEGFAC 修复在册·commit cca53ce 系现 HEAD 祖先）：门前缀内但插件路由册未命中＝**404 具名三段体**；方法不匹配＝405 同族；真运行时异常仍 502 具名。三具体：

    404 → {"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}
    405 → {"error": {"message": "http error 405", "type": "route_error", "code": "http_error_405"}}
    502 → {"error": {"message": "runtime handler failed", "type": "runtime_error", "code": "runtime_handler_failed"}}

本轮现网对读：`GET /comfy/view/anything` →404 逐字第一式；`GET /comfy/prompt`、`GET /comfy/free`、`GET /comfy/interrupt` →405 逐字第二式；`POST /comfy/stop`、`POST /comfy/switch`、`GET /comfy/report` →404 第一式（退场枚）。

### 4.1 POST /comfy/prompt（提交）

- 鉴权＝两层闸。请求体＝`{"prompt": <workflow graph dict>, "client_id": "<可选 str>"}`（非字符串 client_id 按缺位处理）。
- 成功回包（v2 轮完整周期直证·形制不变）：

      {"prompt_id": "9085fe2790004f9a8bd9b8db573dc1a6", "node_id": "9085fe2790004f9a8bd9b8db573dc1a6"}

  **prompt_id 由插件自生成（uuid4 hex），两键同值**；后续 /comfy/history、/comfy/ws、/comfy/queue 全以该 pid 为键。
- 无选路面：提交即入整机任务级 FIFO，目的地由车道体系自派（选路概念整体不成立）——A 单点代发零选路参数。
- 错误码：400 具名 shape 族（本轮现跑一例逐字直证·空体提交）——

      {"error": {"message": "missing prompt graph", "type": "shape_error", "code": "missing_prompt_graph"}}

  另一式 `missing_class_type`＋`nodes` 键沿 v2 轮直证；403 权重族具名＝`weights_manifest_missing`／`weights_not_registered`；401 两层闸面（§1）。
- 注意：提交成功即落任务计量提交行（`mmd-comfyui-task-metering/v0` 两阶段行制＝对内观测面）；`kind:"gate"` 门行另落 requests 册（§3·route 面值＝`/comfy/prompt`）。

### 4.2 GET /comfy/history（完成态列表）

- 鉴权＝两层闸。回包＝`{pid: entry}` 字典＝进程内 JOBS 中 state∈{done,error} 者。entry 行制沿 ComfyUI 原生：`prompt`/`outputs`/`status.status_str`（done→"success"、error→"error"）/`status.completed`。
- 本轮现跑＝滚码换代后空窗 `{}`（200 直证）。

### 4.3 GET /comfy/history/{pid}（单任务取回）

- 鉴权＝两层闸。**回包＝entry 本体，非原生 `{pid: entry}` 包裹层**（单键直接回 `done.get(pid, {})`）。
- **执行窗内返 `{}`（200）**：该面只列 done/error 作业；完成唯一权威源＝state 翻转。**轮询须持续到非空**（或旁证 `/comfy/queue`）。
- 未知 pid／已易失 pid 同样回 `{}`（200）＝与执行窗内读数不可分辨（§7 易失面）。本轮现跑：滚码前旧 pid `cec5798ee1564c489a7db59f285d9df8` → `{}` 200 直证（换代易失面沿册）。
- entry 样例（**v2 轮快照＝滚码前取证·刀二后 `prompt[1]` 标签面值随滚重捕**＝V-5 勿手改）：

      {"prompt": ["9085fe2790004f9a8bd9b8db573dc1a6", "facade", {…（graph 回显·节点字典省略）…}, {}, ""], "outputs": {"3": {"audio": [{"filename": "indextts25_00007.flac", "subfolder": "", "type": "output"}]}}, "status": {"status_str": "success", "completed": true}}

### 4.4 GET /comfy/queue

- 鉴权＝两层闸。回包＝两键闭集 `{"queue_running": [[pid, graph], …], "queue_pending": [[pid, graph], …]}`（本轮现跑空窗＝`{"queue_running": [], "queue_pending": []}` 直证）。

### 4.5 GET /comfy/view（产物读取·query 形制）

- 鉴权＝两层闸。`GET /comfy/view?filename=&subfolder=&type=`＝query 原样透传上游输出腿，回 body 原字节＋content_type。
- 正确姿势＝**两步组合**（ComfyUI 原生标准姿势）：第一步 `GET /comfy/history/<pid>` 读 `outputs[*][*].filename/subfolder/type`；第二步拼 `/comfy/view` query。本轮现跑字节级直证：`GET /comfy/view?filename=indextts25_00007.flac&subfolder=&type=output`→200／115933 字节／`audio/x-flac`／sha256＝`200edc836bf939873fd60106581068057b875f404c8b80b662f358bbd8b2835a`（与 v2 轮／LEGFAC 回执对拍值**跨换代恒等**＝产物文件在 C 机实例 output 目录持久在册）。
- **`/comfy/view/<pid>` 不存在**（插件从未注册该路，ComfyUI 原生亦无）＝现返 404 具名（§4.0 第一式·本轮 `GET /comfy/view/anything` 直证）。
- 不存在文件面值如实白纸：不存在的 filename → 上游回**空 body**（本轮现跑＝200／Content-Length: 0／application/octet-stream 直证）＝插件不判存在性、原样透传；A 侧应以空 body 为失败信号。

### 4.6 GET /comfy/object_info

- 鉴权＝两层闸。代理上游 comfy-A（1101）原样回（本轮现跑＝200／3,960,557 字节 ComfyUI 节点库全量·与 v2 轮字节数恒等）。大体积，A 侧不宜高频。

### 4.7 GET /comfy/system_stats

- 鉴权＝两层闸。代理 comfy-A（1101）原样回（本轮现跑节选）：

      {"system": {"os": "win32", "ram_total": 67796983808, "ram_free": 22045556736, "comfyui_version": "0.44.2", "required_frontend_version": "1.57.6", "comfy_package_versions": [ …（截）… ]}, "devices": [ …（沿 v2 轮快照·4090 单卡行）… ]}

  面值＝comfy-A 单实例视角（1101），非三机全景。上游不可达时插件回 502（body＝error 字符串）。

### 4.8 POST /comfy/free · POST /comfy/interrupt

- 鉴权＝两层闸。整机语义＝向 A/B 车道对端 fan-out（单腿失败不炸面）。回包恒 `{}` 200（沿 v2 轮现跑直证＝本轮取证窗零副作用纪律不重打 POST 语义腿，GET 形制 405 本轮直证）。`/comfy/free`＝整机卸载语义（观察面清空热态记录）；`/comfy/interrupt`＝body 透传上游。

### 4.9 GET /comfy/status（生成域活数据·三 vport·主面）

- 鉴权＝两层闸（不在内核豁免集·本轮现跑无 key＝401 直证）。主名 **`/comfy/status`**；过渡窗内 `GET /facade/status` 别名同 handler 并存（回包字节对等本轮直证）。本轮现跑全量（新面值·含补键）：

      {"ports": [{"vport": 1101, "open": true, "upstream_up": true, "role": "D"}, {"vport": 2001, "open": true, "upstream_up": true, "role": "T"}, {"vport": 3001, "open": true, "upstream_up": true, "role": "V"}], "in_flight": {"1101": 0, "2001": 0, "3001": 0}, "role": "local-split", "last_good": "gen-image"}

- **补键 `role`（行键·票裁定二①·码源 `h_facade_status` :5054＋`_decl_roles_by_port` :5014）**＝段别 `D`/`T`/`V`，值源＝申报 `config.json` `guard_entries[].role` 按 port 对表（现读 1101=D／2001=T／3001=V）。**A 侧主生成段（DiT）实例数口径＝按 `role == "D"` 筛 `ports[]` 行数**（现申报恒等＝1）；勿以总行数当 DiT 实例数。`role` 键形制＝缺源即缺键（不造别名）。顶层 `role`＝插件自报角色（与行键 `role` 两键不同源勿混）。
- **`in_flight`＝逐 vport 在岗归因（案一口径·`_running_jobs_by_port` :5028）**＝键＝vport 字符串、值＝该 vport 中段运行作业数（提交点登记表 `job.legs` 中段归属按端口计数）；旧「自账总量复制填充」形制已随裁退役。
- **`queued` 键缺位白纸**：本面不含 queued 语义＝缺位不猜（排队可观测性另票候裁）。`last_good`＝档位表键直读（表缺席时保持缺席）。本面每请求现算非缓存复用。

### 4.10 GET /comfy/ports（插件能力自述·虚拟 8188 身份白纸）

- 鉴权＝两层闸。本轮现跑全量（面值换挂 `/comfy` 后·回包内容与 v2 一致＋`server_time` epoch）：

      {"ok": true, "gateway": {"port": 8188, "bind": "127.0.0.1", "submit": "/prompt", "poll": "/history", "events": "/ws", "version": "rev17g"}, "dit_ports": [], "routable": false, "server_time": 1797345472}

- **白纸（V-2 沿册）**：`dit_ports: []`＋`routable: false`＝整合态行源退化形制（runtime patrol 不随起）＝**A 侧解析器不得据 `dit_ports:[]` 判「无 DiT 实例」**；生成域实例数/占用真值**只认 `GET /comfy/status`（§4.9）**。
- **白纸**：`port:8188`＝插件自报的**虚拟身份面值**（历史独立分段网关的遗留自述）。现势形态＝插件为内核进程内 handler，**8188 无任何监听套接字**（netstat 零监听沿册）。A 侧一律经 8080 打本面各路；该字段只作版本自述语义锚点，不是可连地址。`version:"rev17g"`＝插件自身版本针，与内核 `rev17z` 两值并存非矛盾。回包内 `submit/poll/events` 三值＝插件内部裸路径面值（进门后的内部名），**对外可达名一律带 `/comfy` 前缀**（§4.0）。
- **`GET /v1/ports` 经 8080 不可达**（不在门前缀·且 `/v1/*`＝LLM 域专属命名空间＝用户裁定②白纸 V-7）＝生成域能力自述只认 **`/comfy/ports`**。

### 4.11 GET /comfy/ws（事件帧面）

- 鉴权＝两层闸（不带 key 的 upgrade 请求同样 401 先闸·本轮现跑直证）。带 key＋Upgrade 头＝内核完成 RFC6455 握手 101 后裸帧交插件（本轮现跑 101＋`Sec-WebSocket-Accept` 计算值对拍＋首帧直证）。
- `GET /comfy/ws?clientId=<str>`。事件族沿 ComfyUI 原生六件套命名律：`execution_start`（带 prompt_id＋timestamp）／`progress`（段带重投影、单调钳位、零节点键）／`execution_success`／`execution_error`（`data.exception_message` 携错因）。连上即收一帧 `status`（本轮现跑首帧）：

      {"type": "status", "data": {"status": {"exec_info": {"queue_remaining": 0}}}}

- 定向推按任务归属连接闭合＝`/comfy/prompt` 的 `client_id` 与 `/comfy/ws?clientId` 对齐是定向收帧通道；不带亦可（广播面按连接闭合语义）。旧裸名 `/ws` 已退场（本轮＝上游 404 直证）。

### 4.12 生成域错误码闭集汇总（A 侧解析用）

| 状态 | body 形制 | 触发 |
|---|---|---|
| 401 | 内核 §1.3 逐字 或 插件四具名 §1.2 | 任一层闸拒（含 Basic 包裹喂门＝`invalid_key` §1.2） |
| 403 | 权重族具名（`weights_manifest_missing`/`weights_not_registered`） | 提交段权重准入 |
| 400 | shape 族具名（`missing_class_type`＋`nodes`／`missing_prompt_graph`） | 提交段图校验 |
| 404 | `route_not_registered` 三段体（§4.0 第一式） | 门前缀内、插件册未命中（含 `/comfy/view/<pid>`、退场三枚控制面） |
| 405 | `http_error_<status>` 三段体 | 插件册内方法不匹配（`GET /comfy/prompt`、`GET /comfy/free` 等） |
| 502 | `runtime_handler_failed` 三段体 | 插件真运行时异常 |
| 上游 404 | `{"error": {"message": "not found"}}` | 门前缀未命中的路落透传腿（旧裸名十路现状即此·非插件答） |

## 5. 容量/能力面（两面分列·不混）

- **LLM 面**＝`GET /capabilities`／`GET /v1/capabilities`（免 key）＝内核 rev17z 全 JSON（§2.7）：`capacity.engine_live.capacity=6`（引擎实报解码槽）、`admission_gate.max_concurrency=6`、`queue.inflight/queued` 实时；`concurrency_model` 白纸「decode-slots ≠ 独立 worker 实例数，调度方不得按槽数当实例」。`/v1/*` 命名空间＝LLM 域专属（用户裁定②）。
- **生成域面**＝`GET /comfy/status`（带 key）＝三 vport {1101,2001,3001} 开关态＋`role` 段别行键＋各道 `in_flight`（§4.9 样例）＋`GET /comfy/ports` 端点自述闭集 `{submit:"/prompt", poll:"/history", events:"/ws"}`（退化态白纸 V-2 沿册）。
- 两面各自独立作答：`/capabilities` 不含生成域 vport；`/comfy/status` 不含 LLM 槽位。`/gateway/status`（§2.8）＝内核统一状态壳、现值只列 LLM 域 port 行＋epoch 面值（本轮换代直证）。

## 6. 变更史勘正（append-only·相对 EXT-2026-12-15-C-A-CGW-API-DOC-v2 的增量＝本版）

6. **命名域换面（刀一已上线·commit `cff7c69`＋config 运行件主理笔 `route_prefixes=["/comfy","/facade/status"]`·2026-12-15 22:28:06 滚码换代）**：生成域 11 路全部改挂 `/comfy/*`（§4.0）；旧裸名十路退场＝上游透传 404（两 404 形制分措）；`/facade/status`＝过渡别名在岗（字节对等直证）＝A 确认切改后另笔退场；控制面三枚 `GET /comfy/report`、`POST /comfy/stop`、`POST /comfy/switch` 退场＝404 具名属预期。
7. **`/comfy/status` 补键两枚**：行键 `role`（D/T/V 对位申报）＋`in_flight` 逐 vport 在岗归因（案一）＝§4.9 样例为换面后新形制全量。`queued` 缺位如实（另票候裁）。
8. **`/gateway/status` `generated_at` 换 epoch 秒**（裁定四·内核 :1169-1172）＝解析器硬勘正 §2.8；计量册行 `ts`/日键仍显示 era 污染字符串面值（V-4 沿册·以 envelope 回显为准）。
9. **门辨腿剥前缀臂**：进门后插件按裸路径匹配（`_strip_alias_prefix` :4410）＝对 A 侧透明（对外一律带前缀打）；裸路径直连（不带 `/comfy`）＝不落门＝上游 404 形制（§4.0 旧裸名列）。
10. 计量 `kind:"gate"` 行 `route` 面值随命名域滚（`/comfy/prompt` 等）＝§3 样例；`plugin_id` 面值未滚（刀二项）。

（1-5 沿 v2 件变更史不重印＝v2 原件在盘可查；本版＝v2 全文换面替代。）

## 7. 约束与不做清单（如实白纸）

- **`/comfy/view/<pid>` 一步便利腿＝契约扩项候 A 回话另票沿册**：本轮及现势均未实现（404 具名即其面值）；两步组合（§4.5）为唯一在册姿势。A 侧如需便利腿＝走 capabilities 路由闭集滚版形制开票，C 侧不擅扩。
- **过渡窗口径**：别名仅 `/facade/status` 一枚＝**限期在岗**＝A 侧确认切改后另笔退场（窗内零断言变化）；旧裸名十路不在窗内（即时退场已成事实面值）。
- **`/v1/*`＝LLM 域专属命名空间**（用户裁定②白纸 V-7）＝生成域对 `/v1` 下任何路径零承诺；未来多插件各占各 `{别名}/*` 前缀，`/comfy` 单枚＝本插件别名。
- **history 跨换代易失**：JOBS＝插件进程内存面、零持久化腿。滚码/重启窗在途任务失明：进程换代后旧 pid 的 `/comfy/history/<pid>` 读回 `{}`（本轮现跑直证＝旧 pid `cec5798ee1564c489a7db59f285d9df8` 现读 `{}` 200），`/comfy/queue`/`/comfy/ws` 同样失明。**建议重投口径**：A 侧对「旧 pid 读到空」不判回归，按重提新作业（提交→轮询至非空→两步取产物）复跑全链路；任务↔产物持久登记归 A 侧真源，C 侧只保活期内取数。产物文件本身跨换代持久（§4.5 字节级恒等直证）。
- 滚码窗预告义务沿 outbox 知会笔先例：8080 重启（watchdog relaunch）前后 C 侧随 outbox 知会，址/版本/闸面值异动同此通道。
- **刀二未上线面值如实**：`plugin_id "comfy-split-facade"`、history entry 提交标签 `"facade"`、册名 `facade_keys.json` 维持现读值（随刀二滚＝届时样例行现跑重捕）；A 侧勿按这些现值做跨版硬断言。
- 本文零凭据明文（键值不入件·只指「此前转交之对接凭据」）；样例行 fp8/label 已脱敏；指纹值仅在册面形制描述中出现。
- 不做清单（对 A 面）：无选路参数、无 SSE（生成域无 stream 路）、无持久化 history、无自动发凭据、无跨机产物搬运腿（产物文件在 C 机 ComfyUI 实例 output 目录，经 `/comfy/view` 读字节）。

## 附 · 本轮取证面（供 A 侧复验）

- 现网复验命令族（凭据经此前转交载体自携·值不入件）：

      curl -s -i http://192.168.31.148:8080/v1/models                          # → 401 §1.3 逐字
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/capabilities  # → rev17z 全 JSON
      curl -s -H "x-api-key: <API_KEY>" "http://192.168.31.148:8080/ledger-metering?max_rows=2"
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/status  # → 三 vport＋role＋in_flight
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/facade/status # → 别名·与上行字节对等
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/view/anything   # → 404 route_not_registered
      curl -s -i -X POST -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/comfy/stop # → 404 route_not_registered（预期）
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/history      # → 404 上游形制＝旧裸名已退场

- 代码真源指针（HEAD `d26445d`·行号现算）：内核闸与 401＝`gateway/collector_proxy.py` :1181-1184／:2333／:2662；epoch 臂＝:1169-1172；门问讯＝:125＋`gateway/gate_registry.py` :602；计量读面＝:1515 起＋`_meter_exit_settings` :1528＋挂点 :2690；插件路由册＝`gateway/plugins/comfy_split/comfy_gateway.py` `_build_app` :5104-5157；门辨剥前缀＝:4407/:4410/:4419；插件闸＝`auth_key_middleware` :2528／`_key_denial` :2499／`keyauth.py` `key_fp_from_headers` :130；`/comfy/prompt`＝`h_prompt` :2276 起；`history_entry`＝:306；`/comfy/status`＝`h_facade_status` :5054＋`_decl_roles_by_port` :5014＋`_running_jobs_by_port` :5028；计量腿注册＝`_register_meter_exit_route` :2658（env 闸 `GATEWAY_METER_EXIT`＝本进程未开＝`/comfy/metering` 现跑 404 具名＝与内核 `/ledger-metering` 两条腿分立）。
- C 侧取证转录（脱敏）＝`.scratch/ARCG-TERMDOM-1215/probe-transcript-r3*.txt`（七组只读探针·本轮零提交作业零写路径）。

## 投递前对账申明（照席位「投递前对账」条目自跑）

本仓 `find -iname "*claim-register*"` 本轮现跑**零命中**＝本仓无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38 过渡期口径（沿三枚 12-15 件同判在册）。

## 纪律行

- 零凭据明文零凭据值（凭据只以「此前转交之对接凭据」／占位符指称）；
- 内容不猜不扩＝一切面值现读码或现网对读后引用（路径＋行号随值），样例行如实截取标注省略处；沿 v2 快照的样例行如实标注取证轮次；
- 插件在册不可达路／遮位枚／退场枚如实白纸、不扩为对外承诺；两值并存处（rev17z/rev17g·plugin_id 未滚/命名域已滚）如实并列不裁；
- 刀二面值（plugin_id/kind/册名/回显标签）维持现读如实、预改零；
- 未解析 A 侧实现；本席零投递动作（投递归主理转递窗）。

（件尾自哈希见下行）
本件自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)＝e81f4f732507a77fd8cf518696d308b0002ed176d2863c429061c6ab03d3a7ec（口径如上·成文落盘后现算回填）

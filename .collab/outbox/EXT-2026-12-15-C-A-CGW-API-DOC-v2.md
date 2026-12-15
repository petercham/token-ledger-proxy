> **【作废标注·2026-12-15 刀一上线换面轮】** 本件作废＝已被 `EXT-2026-12-15-C-A-CGW-API-DOC-v2.1.md` 取代（刀一已上线＝本文 `/facade/status` 系面值失面；本件自哈希随作废自然失效·原件在盘不回改供史查＝沿 T8 史面纪律）。

# EXT-2026-12-15-C-A-CGW-API-DOC-v2 · 致 A 面 · C 服务（8080 网关内核）接口文档 · v2（全新整合稿·取代此前零散口径）

体例＝对外交接件（沿本仓 outbox EXT 先例·八字段节题按交接件体例省去，自哈希行落尾）。本文＝A 侧对接 C 服务的**唯一现势接口真源**：此前两份回执（EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1／EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1）的口径凡与本文冲突处，以本文为准；增量与勘正集中登记于「变更史勘正」一节。

全部面值＝本轮成稿时对运行中进程（pid 30428·2026-12-15 19:34:47 起动）与现码（git HEAD＝6ba7f73）现读／现网对读截取，零凭记忆、零猜测。样例中的凭据一律以占位符 `<API_KEY>` 表示，指「此前转交之对接凭据」；样例行内的键指纹/键标签按 `<fp8>`／`<label>` 形制脱敏（形制面值真实、值面脱敏）。

## 0. 服务面总览

- 单一对外口＝**`http://<C机>:8080`**（现读 listen＝`0.0.0.0:8080`·`config.json` :6；本机 LAN IPv4 现读＝`192.168.31.148`（WLAN 接口·址候 C 侧知会，非永久承诺））。
- 内核＝`gateway/collector_proxy.py`（LLM 反代＋计量＋两层闸）；Comfy 门面＝插件 `gateway/plugins/comfy_split/comfy_gateway.py`，以 `gate_kind:"handler"` 进程内形制挂在同一 8080 口（`plugin_declaration.json` business_gate 段＝`config.json` backend_plugins 运行态同值）。**8188 独立进程已退役**：现网 `netstat` 现跑＝8188 零监听（本轮直证）。
- 内核版本面值＝`rev17z`（现读 `GET /capabilities` 回包 `gateway.version`）；LLM 上游＝`http://127.0.0.1:8787`（basalt·engine 0.7.2）。
- Comfy 上游三实例（进程内门面之对端）＝vport **1101（D·comfy-A）／2001（T·comfy-B）／3001（V·comfy-V6）**（`config.json` guard_entries 现读＋`GET /facade/status` 活数据对齐＝三 vport 全 `open:true / upstream_up:true`）。
- 请求在 8080 上的分流次序（现码 `collector_proxy.py` 现读）：**auth 顶闸（default-deny）→ 门前缀问讯（`_gate_query` :125→`gate_registry.door_hit`）→ 命中＝进程内门面 / 未命中＝LLM 面或上游透传**。闸先于路由＝不带 key 的任何路径一律 401，先于 404/405。

## 1. 鉴权与闸面

### 1.1 两层闸（串联·两册并种才通）

- **第一层＝内核 key 闸**：`collector_proxy.py` POST 面 :2312／GET 面 :2648。豁免闭集 `_AUTH_ALLOW`（代码钉死 :1179-1181）＝`/capabilities`、`/v1/capabilities`、`/gateway/status`、`/ext.json`、`/monitor` 族、`/health`——**不含任何生成域路、不含 `/ledger-metering`**。册源＝config `auth_key_files`＝`["data/auth-keys.json"]`（现读）。
- **第二层＝门面 facade key 闸**：`comfy_gateway.py` `auth_key_middleware` :2527 起——(method×path) 全矩阵 default-deny、豁免清零；闸先于路由。册＝`data/comfy-split-leg/facade_keys.json`（mtime 守卫热读，补册即恢复）。册现读＝三枚 fp8→label 行（其中含 A 侧联调专用一枚）；内核册现读＝六枚 fp8 行＋`_usage` 说明行。
- 两层叠加效果（A 侧实用判读）：不带 key／key 不在内核册 → 内核 401（§1.3 逐字 body）；key 在内核册但不在门面册 → 打生成域路时门面 401（§1.2）。两册都由 C 侧种，A 侧只持值。

### 1.2 取头制式与 fp8 指纹律（两层同制）

- 凭据头＝`x-api-key: <API_KEY>` 或 `Authorization: Bearer <API_KEY>`（`bearer ` 前缀大小写不敏感剥除；`Authorization` 取序先于 `x-api-key`＝内核 `gateway/keyauth.py` :39-50 与插件 `plugins/comfy_split/keyauth.py` `key_fp_from_headers` :130 起同款律）。本轮现网对读：两种头制式在生成域路各回 200，等价。
- fp8 指纹律＝`sha256(raw 字节) hexdigest[:8]` 小写十六进制（raw＝剥头后键值字节）。**raw key 永不落盘**，两册只存 fp8→label 反查行；本轮对转交凭据现算 fp8 与在册行对拍恒等（值不入件）。指纹工具腿＝`python gateway/plugins/comfy_split/comfy_gateway.py --fp <key>`（进程参数面停留，零日志零册写）。
- 门面 401 具名码四值闭集（`_key_denial` :2499）：`keys_unset`／`key_unset`／`invalid_key`／`key_auth_error`，三段体形制：

      {"error": {"message": "<具名因由>", "type": "auth_error", "code": "keys_unset|key_unset|invalid_key|key_auth_error"}}

### 1.3 内核 401 逐字 body（default-deny 顶闸）

不带 key 打任何非豁免路（本轮现网对读 POST `/v1/chat/completions`、GET `/history`、GET `/queue`、GET `/v1/models`、GET `/ledger-metering`、GET `/ws`（升级臂同样先闸）＝全部 401），响应体逐字（码源 :1178 `_AUTH_401_BODY`，字节级沿引擎 0.7.1 形制＝NAS 解析器零改动）：

    {"error": {"type": "authentication_error", "message": "missing or wrong API key"}}

响应头恒带 `WWW-Authenticate: Basic realm="gateway"`（本轮现网对读在案）。

## 2. LLM 面逐路由

以下全部在 8080 同一口。除注明外，样例＝本轮现跑截取（长字段以「…（截）」标注省略处）。

### 2.1 POST /v1/chat/completions

- 鉴权＝内核 key 闸（非豁免）。
- 请求体＝OpenAI Chat Completions 形制（`model`、`messages`、`max_tokens`、`stream` 等）。并发闸：`max_inflight=6`（现读 config），超并发进网关排队按序等待、不拒绝；排队期流式请求先收 `: keep-alive` 心跳行（本轮 stream=true 现跑直证），等满 `gate_wait_s`（600s）照样转发。
- 成功回包（stream=false·本轮现跑）：

      {"id": "chatcmpl-1662a1c3e2df4f26a1b8fafb", "object": "chat.completion", "created": 1797338970, "model": "qwen3.8-flash-next-iq3_s", "choices": [{"index": 0, "message": {"role": "assistant", "content": null, "reasoning_content": "…"}, "finish_reason": "length"}], "usage": {"prompt_tokens": 54, "completion_tokens": 8, "total_tokens": 62, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 8}}, "timings": {…（截）}}

- 流式＝SSE `data:` 块逐片（`object:"chat.completion.chunk"`）＋排队期 `: keep-alive` 注释行。
- 错误码闭集（本路）＝401（§1.3）；上游引擎错误沿上游回包透传（内核不改字节）。
- 注意：该路不经门面、不落 `kind:"gate"` 计量行；对话计量行以 `src:"proxy"` 形制落 requests 册（§4）。

### 2.2 POST /v1/messages

- 鉴权同 2.1；Anthropic Messages 形制透传。成功样例（本轮现跑·截）：

      {"id": "msg_10a8bbd69b70406f9d5fba33", "type": "message", "role": "assistant", "model": "qwen3.8-flash-next-iq3_s", "content": [{"type": "thinking", "thinking": "…", "signature": ""}], "stop_reason": "max_tokens", "usage": {"input_tokens": 54, "output_tokens": 8, "cache_read_input_tokens": 0}, "timings": {…（截）}}

### 2.3 GET /v1/models

- 鉴权＝内核 key 闸。回包＝上游引擎原样（本轮现跑·截）：

      {"object": "list", "data": [{"id": "qwen3.8-flash-next-iq3_s", "owned_by": "basalt", "status": {"value": "loaded"}, "meta": {"n_ctx": 262144}, "architecture": {"input_modalities": ["text", "image"], "output_modalities": ["text"]} …}], "models": [ …同 data 镜像… ]}

### 2.4 GET /health（免 key）

- 在豁免闭集内。内核本地应答（本轮现跑）：`{"ok":true}`。注意：此为**内核本地心跳面值**，不是引擎健康面值（引擎健康读 §2.8 `/capabilities` 的 `engine_health` 段）。

### 2.5 GET /metrics

- 鉴权＝内核 key 闸（不在豁免集）。回包＝上游引擎指标 JSON 透传（本轮现跑首段）：`{"engine": {"model": "qwen3.8-flash-next-iq3_s", "max_context": 262144, "version": "0.7.2", …（截）}}`。

### 2.6 GET /monitor（免 key）· GET /ext.json（免 key）

- `/monitor`＝人用监控页（HTML）；`/ext.json`＝其数据接口（免 key·本轮现跑节选）：

      {"ok": true, "ts": 1797338666.74, "ram": {"used": 44988309504, "total": 67796983808}, "cpu_name": "AMD Ryzen 9 7950X 16-Core Processor", …（截）}

- 机器观测面，A 侧只读可用，非任务契约面。

### 2.7 GET /capabilities · GET /v1/capabilities（免 key·内核 LLM 面自述）

- 两条同处理器（内核 `do_GET` :2580 挂点），**由内核作答**＝LLM 面能力自述（本轮现跑·rev17z 全 JSON 关键段）：

      {"ok": true, "object": "gateway.capabilities", "gateway": {"kind": "llm-ledger-proxy", "version": "rev17z", "listen": "0.0.0.0:8080", "upstream": "http://127.0.0.1:8787", "endpoints": {"chat": "/v1/chat/completions", "messages": "/v1/messages", "models": "/v1/models", "health": "/health", "metrics": "/metrics (needs engine key)", "monitor": "/monitor", "ext": "/ext.json", "capabilities": "/v1/capabilities"}}, "capacity": {"admission_gate": {"enabled": true, "max_concurrency": 6}, "engine_live": {"capacity": 6, "active": 0, "queued": 0}, "concurrency_ceiling": 6, "queue": {"inflight": 0, "queued": 0}, "routable": true, …（截）}, "engine_health": {"status": "ok", "max_context": 262144, "model": "qwen3.8-flash-next-iq3_s", "loaded": true, "service": "basalt", …（截）}, "benchmarks": {…（截）}, "server_time": 1797338621}

- 注意：门面进程内也注册有同名路，但**不在此径对外作答**（§6 分列口径）。生成域能力面读 `/ports`＋`/facade/status`（§5）。

### 2.8 GET /gateway/status（免 key·内核统一状态面）

- 内核本地作答（:2596 挂点）。本轮现跑全量：

      {"schema": "unified-status/v0", "machine_id": "AI-Space002", "domain": "llm", "generated_at": "2026-12-15 20:43:41", "ports": [{"vport": 8080, "engine": "basalt", "gpu_bind": null, "vram_gb": null, "available": 6, "current_tasks": {"in_flight": 0, "queued": 0}, "engine_live": {"capacity": 6, "active": 0, "queued": 0}}]}

- 注意：`domain:"llm"` 单 port 行＝LLM 域面值；生成域三 vport 活数据在 `/facade/status`（§5.12），两面不混。

## 3. 计量出口 · GET /ledger-metering

- 鉴权＝内核 key 闸（**不在豁免闭集**·本轮现跑无 key＝401 直证）。
- **开闸态现读＝已开**：`config.json` `meter_exit_enabled = "1"`（本轮现读）；闸＝热读（无需重启），缺省/缺席＝关（关态该路落透传腿＝上游 404，与 401 分立两格·码源 :2680-2700 挂点＋`_meter_exit_settings` :1525 起 fail-closed）。上限键现读＝缺省面值（`meter_exit_max_rows`＝2000／`meter_exit_max_bytes`＝1048576·:1520-1521）。
- 参数：`stream` ∈ 闭集 {requests, rejects}（缺省 requests）；`file`＝`YYYY-MM-DD` 日键；`since`＝纯字节偏移游标（缺省 0；非数值/负＝400 `"shape_error: since must be an integer byte offset"`（本轮现跑 400 直证）；越界→`reset:true` 从该 stream 最早在册册 0 重放＝fail-safe 永不 4xx（本轮现跑 `since=99999999999` → 200＋`reset:true` 直证））。
- 游标语义：`cursor_next`＝最后已消费行之后的字节偏移（截断位即续拉位）；非行首入参自动对齐下一行首；只回完整行（append 中途半行不可见）；本册读空＋`file` 面值前进＝换册观察信号；`rows`＝册内 JSON 对象原样数组（零增/零删/零改名，畸形行跳过）。双封顶首行豁免、触顶 `cursor_next` 截断续拉。
- envelope＝九键闭集 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`。本轮现跑（requests·缺省 file）：

      {"machine_id": "AI-Space002", "listen_port": 8080, "file": "2026-11-06", "cursor_from": 0, "cursor_next": 389, "reset": false, "head_ts": "2026-11-06 01:59:51", "tail_ts": "2026-11-06 02:11:42", "rows": [ … ]}

- 行例（本轮现跑真实行·label/fp 脱敏）——LLM 对话行：

      {"ts": "2026-12-15 00:00:01", "src": "proxy", "model": "qwen3.8-flash-next-iq3_s", "key": "<label>", "fp": "<fp8>", "ip": "127.0.0.1", "prompt": 158130, "cached": 156514, "gen": 452, "gen_ms": 4266, "new_prompt": 1616, "decode_tok_s": 106.0, "seq": 3472}

- 生成域门命中行以 `kind:"gate"` 判别（本轮现跑真实行·脱敏）：

      {"ts": "2026-12-15 08:34:47", "src": "proxy", "method": "POST", "route": "/prompt", "fp": "<fp8>", "ip": "127.0.0.1", "plugin_id": "comfy-split-facade", "gate_kind": "handler", "status": 200, "gen_ms": 14, "kind": "gate", "seq": 6378}

- A 只消费不改写：读面只读既有滚动册，无写路径；两流（requests/rejects）各册各锁、永不合并。

## 4. Comfy 门面语义（生成域·8080 同口）

### 4.0 对外可达闭集＝门前缀 11 枚（先白纸一条）

内核按申报件 `business_gate.route_prefixes` 前缀命中转交门面（`gate_registry.door_hit` :602＝`path == p or path.startswith(p + "/")`）。**对外可达闭集现读＝11 枚前缀**：`/prompt`、`/history`、`/queue`、`/view`、`/object_info`、`/system_stats`、`/free`、`/interrupt`、`/ws`、`/facade/status`、`/ports`。

门面路由册（`comfy_gateway.py` `_build_app` :5019-5060）另注册有 `/facade_status`、`/facade/report`、`POST /facade/stop`、`POST /facade/switch`、`/watchlist`、`/v1/ports`、`/gateway/status`、`/health`、`/capabilities` 等路，**均不在门前缀内＝经 8080 不可达门面本体**：这些路径落内核透传腿、由 LLM 上游作答 404（本轮现网对读：`GET /facade/stop`、`GET /facade_status`、`GET /facade/report`、`GET /watchlist`、`GET /v1/ports`＝全部 404 `{"error": {"message": "not found"}}`＝上游 basalt 面值·Server 头现读 Python/3.13.14 归因上游，非门面三段体）。A 侧对接**只按 §4.1-§4.12 的 12 路（11 前缀×history 双形制）行事**；门面在册不可达路＝对内运维面，不构成对外承诺。

错误臂（LEGFAC 修复已上线·commit cca53ce 系 HEAD 祖先本轮 `git merge-base` 直证）：门前缀内但门面路由册未命中＝**404 具名三段体**；方法不匹配＝405 同族；真运行时异常仍 502 具名。三具体：

    404 → {"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}
    405 → {"error": {"message": "http error 405", "type": "route_error", "code": "http_error_405"}}
    502 → {"error": {"message": "runtime handler failed", "type": "runtime_error", "code": "runtime_handler_failed"}}

本轮现网对读：`GET /view/cec5798e…（任意 /view/<pid> 形制）`→404 逐字上行第一式；`POST /view`、`GET /prompt`→405 逐字上行第二式。

### 4.1 POST /prompt（提交）

- 鉴权＝两层闸。请求体＝`{"prompt": <workflow graph dict>, "client_id": "<可选 str>"}`（非字符串 client_id 按缺位处理·:2360）。
- 成功回包（本轮现跑完整周期直证）：

      {"prompt_id": "9085fe2790004f9a8bd9b8db573dc1a6", "node_id": "9085fe2790004f9a8bd9b8db573dc1a6"}

  **prompt_id 由门面自生成（uuid4 hex），两键同值**；后续 /history、/ws、/queue 全以该 pid 为键。
- 无选路面：提交即入整机任务级 FIFO，目的地由车道体系自派（选路概念整体不成立）——A 单点代发零选路参数。
- 错误码：400 具名 shape 族（本轮现跑两例逐字）——

      {"error": {"message": "graph node(s) without class_type", "type": "shape_error", "code": "missing_class_type"}, "nodes": ["1"], "prompt_ext": "bed9186d33134d5da43e46836ac7b195"}
      {"error": {"message": "missing prompt graph", "type": "shape_error", "code": "missing_prompt_graph"}}

  403 权重族具名（码源 :596-612）＝`weights_manifest_missing`／`weights_not_registered`；401 两层闸面（§1）。
- 注意：提交成功即落任务计量提交行（`mmd-comfyui-task-metering/v0` 两阶段行制＝对内观测面）；`kind:"gate"` 门行另落 requests 册（§3）。

### 4.2 GET /history（完成态列表）

- 鉴权＝两层闸。回包＝`{pid: entry}` 字典＝进程内 JOBS 中 state∈{done,error} 者（本轮现跑三行作业在册直证）。entry 行制沿 ComfyUI 原生：`prompt`/`outputs`/`status.status_str`（done→"success"、error→"error"）/`status.completed`。

### 4.3 GET /history/{pid}（单任务取回）

- 鉴权＝两层闸。**回包＝entry 本体，非原生 `{pid: entry}` 包裹层**（现码 :2375-2381 单键直接回 `done.get(pid, {})`）。
- **执行窗内返 `{}`（200）**：该面只列 done/error 作业；完成唯一权威源＝state 翻转。**轮询须持续到非空**（或旁证 `/queue`）。本轮现跑完整周期：提交后 2s 轮询首次非空。
- 未知 pid／已易失 pid 同样回 `{}`（200）＝与执行窗内读数不可分辨（§7 易失面）。
- entry 样例（本轮现跑作业收口后截取·graph 省略）：

      {"prompt": ["9085fe2790004f9a8bd9b8db573dc1a6", "facade", {…（graph 回显·节点字典省略）…}, {}, ""], "outputs": {"3": {"audio": [{"filename": "indextts25_00007.flac", "subfolder": "", "type": "output"}]}}, "status": {"status_str": "success", "completed": true}}

### 4.4 GET /queue

- 鉴权＝两层闸。回包＝两键闭集 `{"queue_running": [[pid, graph], …], "queue_pending": [[pid, graph], …]}`（本轮现跑空窗＝`{"queue_running": [], "queue_pending": []}`）。

### 4.5 GET /view（产物读取·query 形制）

- 鉴权＝两层闸。`GET /view?filename=&subfolder=&type=`＝query 原样透传上游输出腿，回 body 原字节＋content_type。
- 正确姿势＝**两步组合**（ComfyUI 原生标准姿势）：第一步 `GET /history/<pid>` 读 `outputs[*][*].filename/subfolder/type`；第二步拼 `/view` query。本轮现跑字节级直证：`GET /view?filename=indextts25_00007.flac&subfolder=&type=output`→200／115933 字节／sha256＝`200edc836bf939873fd60106581068057b875f404c8b80b662f358bbd8b2835a`（与上游直读恒等·沿 LEGFAC 回执对拍值复算同值）。
- **`/view/<pid>` 不存在**（门面从未注册该路，ComfyUI 原生亦无）＝现返 404 具名（§4.0 第一式·本轮现跑直证）。
- 不存在文件面值如实白纸：不存在的 filename → 上游回**空 body**（本轮现跑＝200／Content-Length: 0／application/octet-stream）＝门面不判存在性、原样透传；A 侧应以空 body 为失败信号。

### 4.6 GET /object_info

- 鉴权＝两层闸。代理上游 comfy-A（1101）原样回（本轮现跑＝200／3,960,557 字节 ComfyUI 节点库全量）。大体积，A 侧不宜高频。

### 4.7 GET /system_stats

- 鉴权＝两层闸。代理 comfy-A（1101）原样回（本轮现跑节选）：

      {"system": {"os": "win32", "comfyui_version": "0.44.2", "argv": ["main.py", "--listen", "127.0.0.1", "--port", "1101", …], …}, "devices": [{"name": "cuda:0 NVIDIA GeForce RTX 4090 : cudaMallocAsync", "vram_total": 25756696576, "vram_free": 18796029480, …}]}

  面值＝comfy-A 单实例视角（1101），非三机全景。上游不可达时门面回 502（body＝error 字符串·码源 :2396 起）。

### 4.8 POST /free · POST /interrupt

- 鉴权＝两层闸。整机语义＝向 A/B 车道对端 fan-out（单腿失败不炸面）。回包恒 `{}` 200（本轮现跑直证）。`/free`＝整机卸载语义（观察面清空热态记录）；`/interrupt`＝body 透传上游。

### 4.9 GET /facade/status（生成域活数据·三 vport）

- 鉴权＝两层闸（不在内核豁免集·本轮现跑无 key＝401 直证）。本轮现跑全量：

      {"ports": [{"vport": 1101, "open": true, "upstream_up": true}, {"vport": 2001, "open": true, "upstream_up": true}, {"vport": 3001, "open": true, "upstream_up": true}], "in_flight": {"1101": 0, "2001": 0, "3001": 0}, "role": "local-split", "last_good": "gen-image"}

### 4.10 GET /ports（门面能力自述·虚拟 8188 身份白纸）

- 鉴权＝两层闸。本轮现跑全量：

      {"ok": true, "gateway": {"port": 8188, "bind": "127.0.0.1", "submit": "/prompt", "poll": "/history", "events": "/ws", "version": "rev17g"}, "dit_ports": [], "routable": false, "server_time": 1797338621}

- **白纸**：`port:8188`＝门面自报的**虚拟身份面值**（历史独立分段网关的遗留自述）。现势形态＝门面为内核进程内 handler，**8188 无任何监听套接字**（本轮 netstat 零监听直证）。A 侧一律经 8080 打本面各路；该字段只作门面版本自述的语义锚点，不是可连地址。`version:"rev17g"`＝门面自身版本针，与内核 `rev17z` 两值并存非矛盾。
- `GET /v1/ports` 经 8080 **不可达**（不在门前缀·§4.0 白纸）＝能力自述只认 `/ports`。

### 4.11 GET /ws（事件帧面）

- 鉴权＝两层闸（不带 key 的 upgrade 请求同样 401 先闸·本轮现跑直证）。带 key＋Upgrade 头＝内核完成 RFC6455 握手 101 后裸帧交门面（本轮现跑 101 直证＋首帧直证）。
- `GET /ws?clientId=<str>`。事件族沿 ComfyUI 原生六件套命名律：`execution_start`（带 prompt_id＋timestamp）／`progress`（段带重投影、单调钳位、零节点键）／`execution_success`／`execution_error`（`data.exception_message` 携错因）。连上即收一帧 `status`（本轮现跑首帧）：

      {"type": "status", "data": {"status": {"exec_info": {"queue_remaining": 0}}}}

- 定向推按任务归属连接闭合＝`/prompt` 的 `client_id` 与 `/ws?clientId` 对齐是定向收帧通道；不带亦可（广播面按连接闭合语义）。

### 4.12 生成域错误码闭集汇总（A 侧解析用）

| 状态 | body 形制 | 触发 |
|---|---|---|
| 401 | 内核 §1.3 逐字 或 门面四具名 §1.2 | 任一层闸拒 |
| 403 | 权重族具名（`weights_manifest_missing`/`weights_not_registered`） | 提交段权重准入 |
| 400 | shape 族具名（`missing_class_type`＋`nodes`／`missing_prompt_graph`） | 提交段图校验 |
| 404 | `route_not_registered` 三段体（§4.0） | 门前缀内、门面册未命中（含 `/view/<pid>`） |
| 405 | `http_error_<status>` 三段体 | 门面册内方法不匹配（`GET /prompt`、`POST /view` 等） |
| 502 | `runtime_handler_failed` 三段体 | 门面真运行时异常 |
| 上游 404 | `{"error": {"message": "not found"}}` | 门前缀未命中的路落透传腿（非门面答） |

## 5. 容量/能力面（两面分列·不混）

- **LLM 面**＝`GET /capabilities`／`GET /v1/capabilities`（免 key）＝内核 rev17z 全 JSON（§2.7 样例）：`capacity.engine_live.capacity=6`（引擎实报解码槽）、`admission_gate.max_concurrency=6`、`queue.inflight/queued` 实时；`concurrency_model` 白纸「decode-slots ≠ 独立 worker 实例数，调度方不得按槽数当实例」。
- **生成域面**＝`GET /facade/status`（带 key）＝三 vport {1101,2001,3001} 开关态＋各道 `in_flight`（§4.9 样例）＋`GET /ports` 端点自述闭集 `{submit:"/prompt", poll:"/history", events:"/ws"}`。
- 两面各自独立作答：`/capabilities` 不含生成域 vport；`/facade/status` 不含 LLM 槽位。`/gateway/status`（§2.8）＝内核统一状态壳、现值只列 LLM 域 port 行。

## 6. 变更史勘正（相对 EXT-2026-12-15-C-A-CGW-CONTRACT-REPLY-v1 的增量）

1. **meter_exit 已开闸**：契约回执当时「config 零 `meter_exit_enabled` 键＝门体关」；现读 `config.json`＝`"meter_exit_enabled": "1"`＝**`GET /ledger-metering` 已在岗可拉**（§3 本轮现跑多页直证）。上限键＝缺省面值。
2. **门面 facade_keys 册增量**：契约回执时点在册两枚（A 侧联调-1215＋G4 测试窗）；现读册＝三枚行（新增 Strata腿-1215 一枚＝C 侧内部腿，A 侧无需持有）。册形制不变（fp8→label 反查、热读）。
3. **`/view/<pid>` 404 具名化已上线**：commit `cca53cefb2069b4346ac3a3990350666860fbbea`（2026-12-15 19:26:08 合入·19:34:47 滚码上线·本轮 git 祖先链直证）＝兜底臂分形制：契约外路径 404 具名（不再被 502 吞）；真运行时异常仍 502 `runtime_handler_failed` 零退让。此前 LEGFAC 回执字段七的复跑断言（view 腿期望值 404）沿现有效。
4. **8188 退役形态落文**：契约回执已白纸「零 8188/8189 独立服务口」；本文明确 `/ports` 回包 `port:8188`＝虚拟身份面值（§4.10），A 侧解析器不应据该字段开新连接。
5. 内核版本面值现读＝`rev17z`（`/capabilities` 作答）；本轮取证运行实例起动于 2026-12-15 19:34:47（滚码窗后首实例）。

## 7. 约束与不做清单（如实白纸）

- **`/view/<pid>` 一步便利腿＝契约扩项候 A 回话另票**：本轮及现势均未实现（404 具名即其面值）；两步组合（§4.5）为唯一在册姿势。A 侧如需便利腿＝走 capabilities 路由闭集滚版形制开票，C 侧不擅扩。
- **history 跨换代易失**：JOBS＝门面进程内存面、零持久化腿。滚码/重启窗在途任务失明：进程换代后旧 pid 的 `/history/<pid>` 读回 `{}`（本轮现跑直证＝12-15 早段完成的旧 pid `cec5798ee1564c489a7db59f285d9df8` 现读 `{}` 200），`/queue`/`/ws` 同样失明。**建议重投口径**：A 侧对「旧 pid 读到空」不判回归，按重提新作业（提交→轮询至非空→两步取产物）复跑全链路；任务↔产物持久登记归 A 侧真源，C 侧只保活期内取数。
- 滚码窗预告义务沿 outbox 知会笔先例：8080 重启（watchdog relaunch）前后 C 侧随 outbox 知会，址/版本/闸面值异动同此通道。
- 本文零凭据明文（键值不入件·只指「此前转交之对接凭据」）；样例行 fp8/label 已脱敏；指纹值仅在册面形制描述中出现。
- 不做清单（对 A 面）：无选路参数、无 SSE（生成域无 stream 路）、无持久化 history、无自动发凭据、无跨机产物搬运腿（产物文件在 C 机 ComfyUI 实例 output 目录，经 `/view` 读字节）。

## 附 · 本轮取证面（供 A 侧复验）

- 现网复验命令族（凭据经此前转交载体自携·值不入件）：

      curl -s -i http://192.168.31.148:8080/v1/models                          # → 401 §1.3 逐字
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/capabilities  # → rev17z 全 JSON
      curl -s -H "x-api-key: <API_KEY>" "http://192.168.31.148:8080/ledger-metering?file=2026-12-15&max_rows=2"
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/facade/status  # → 三 vport 活数据
      curl -s -H "x-api-key: <API_KEY>" http://192.168.31.148:8080/view/anything  # → 404 route_not_registered

- 代码真源指针（HEAD 6ba7f73）：内核闸与 401＝`gateway/collector_proxy.py` :1178-1181／:2312／:2648；门问讯＝:125＋`gateway/gate_registry.py` :602；计量读面＝:1512-1690＋挂点 :2687；门面路由册＝`gateway/plugins/comfy_split/comfy_gateway.py` :5019-5060；门面闸＝:2499／:2527；错误臂＝:5403-5432；`/prompt`＝:2276 起；`history_entry`＝:306；门前缀申报＝`plugin_declaration.json` business_gate 段。

## 投递前对账申明（照席位「投递前对账」条目自跑）

本仓 `find -iname "*claim-register*"` 本轮现跑**零命中**＝本仓无 claim 登记表实例件＝本件零引用该表主张＝槽行义务未触发，沿 D-38 过渡期口径（沿两枚 12-15 回执同判在册）。

## 纪律行

- 零凭据明文零凭据值（凭据只以「此前转交之对接凭据」／占位符指称）；
- 内容不猜不扩＝一切面值现读码或现网对读后引用（路径＋行号随值），样例行如实截取标注省略处；
- 门面在册不可达路如实白纸、不扩为对外承诺；两值并存处（rev17z/rev17g）如实并列不裁；
- 未解析 A 侧实现；本席零投递动作（投递归主理转递窗）。

（件尾自哈希见下行）
本件自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)＝b8098e90d68c20202ae5738c38b26a0516412610eb4eaab9e444d683740d4072（口径如上·成文落盘后现算回填）

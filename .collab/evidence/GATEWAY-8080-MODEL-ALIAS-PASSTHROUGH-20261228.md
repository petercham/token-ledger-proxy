# 证据件：网关 8080 对上游 Agent 平台请求「原样透传」模型别名的错误传递机制

- 调查席：alias-passthrough-invest（只读调查席）
- 日期：2026-12-28（取证时点 10:46 左右，data/ 仍在追加；行数/计数为该时点读数）
- 性质：**纯只读**——未改任何文件（除本证据件与回流件）、未杀进程、未重启、未提交、未发任何探针请求。引擎侧只读定位于 `C:\Work\LLM\Basalt\runtime\basalt-v0.10.0-windows-x64\serve\`（在岗 v0.10.0 源码）与 `C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json`（现行启动配置）。
- 呈报口径：日志中只报时间 / label（key 册标签）/ fp（8 位指纹）/ route / model / status / gen_ms；**未回显任何 key 明文**（日志本身亦无明文，键册为指纹册）。

## 结论先行

1. **网关侧零映射、零解析、零校验已定谳**：8080 的全部转发路径对请求体 `model` 字段只做「读一次、原样转发、记账时读一次」；无别名映射表、无归一化、无枚举校验。`config.json` 无任何 model 映射键；`gateway/` 全模块中 `model` 仅出现在记账/响应解析/硬件型号/Comfy 注册别名等与 LLM 转发无关的面。
2. **错误层定谳：8787 引擎（Basalt v0.10.0 serve 层）模型解析/请求校验层**——网关把别名原样上送后，引擎在 ~30–78 ms 内以 HTTP 400 拒回（零 token），网关原样回样并在台账记 `error:400`。同秒、同 fp 的 `muse-glimmer-1.5-30b` 请求正常成功（见 §二），排除服务中断/引擎宕机。
3. **「连续多发」核实成立且更早**：12-22 起至 12-28，`requests-*.jsonl` 中 `error:400` 且 `model` 保留为客户端别名的行累计 34 行（12-22:3、12-23:2、12-24:12、12-25:21、12-26:8、12-27:8、12-28:4；12-25 另有 1 行 URLError 连接超时同为别名行）。今日两条呈报时刻（10:18:11 陈翯 / 10:33:57 机主）均在册，且今日还有 03:23:11、10:40:08 两行同型。
4. **别名来源面**：上游 Agent 平台（WorkBuddy / Agent 直通客户端）请求体 `model` 为自由字符串字段；别名由客户端自定（如 `002终端`、`002本机模型`、`002终端模型`、`临时-Qwen3.8-Flash-Next-ISTA_IQ3_S` 等），网关侧无任何校验点。`keyauth.auth_ok` 只校验 key（指纹/直通册），从不读 body、从不看 model。
5. **影响范围**：仅 LLM 对话面 `/v1/chat/completions`（今日 gate-events 2853 行 100% 该 route）；`/v1/messages`、`/v1/responses`、`/comfy/*`、GET 透传面无 model 解析点（§一）。`error:400` 行 model 保留别名、token 全零，台账统计（token/费用）不受污染；`/ledger-*` 读数不受影响（§三）。
6. **未证项（诚实申报）**：引擎 400 的**确切报文**（`error.message`）未取证——网关台账只记 `error` 码、不落上游错误体（collector_proxy.py:2902-2911、:2931）；引擎日志面（`C:\Users\AI-Space002\.cache\basalt\143dba1b3fc2d866\engine.log`）只读定位未读正文（可能含请求内容，超出本次只读取证面）；400 是引擎「单模型兜底未触发」还是请求体其他字段校验失败，须以引擎错误体或受控复现另票定谳（见 §六）。

---

## 一、转发路径 model 字段处理（逐行锚点）

### 1.1 拓扑前提（config.json，现读）

- `listen = 0.0.0.0:8080`；`upstream = http://127.0.0.1:8787`；`engine_backend = basalt`；`engine_launch` 指向 `C:\Work\LLM\Basalt\start-basalt.bat --no-pause`，默认配置 `launch\glimmer-1.5-30b-0.10.0.json`（单模型：`alias = muse-glimmer-1.5-30b`，`max-running 8`）。
- `absorb_engine_contract` 缺席（缺省关）；`force_include_usage = true`；`max_inflight = 8`；`gate_follow = false`；`out_dir = @here/data`。
- **config 全键无 model 映射键**：`python` 枚举 config.json 全部顶层键（40 键）中 `model` 子串 0 命中；`config.json:54/74/95` 的 `model` 仅在 `guard_services` 展示标签面（`muse-glimmer-1.5-30b` / `Qwen3.8-Flash-Next IQ3_S` / `Spark-H3 DiT…`），`config.json:220/245/270` 为插件申报 `model: "comfyui"`，均非转发映射。`config.json.example` 同理。

### 1.2 顶闸（do_POST :2678-2710）——只读 model 落拒行，不参与转发

- `:2681` `body = self._read_body()` 读入原始字节；`:2689` `_basic_key_view` 只改写鉴权头视图；`:2690` `if path not in _AUTH_ALLOW and not _auth_ok(authv, cfg)` —— 闸判据只有 key。
- `:2692-2698` 仅在 401 分支内 `json.loads(body)` 取 `parsed.get("model", "")`，`:2703-2706` 落 `rejects-<day>.jsonl` 拒行；`:2708-2710` 发 401 后 `return`，不转发。此处读 model **不改 body、不映射**。
- `_AUTH_ALLOW`（:1501-1503）为代码钉死闭集（`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor*`、`/ext.js`、`/health`），与 model 无关。

### 1.3 LLM 对话腿（do_POST :2711-2953）——解析仅为记账，转发字节恒等

- `:2711` 非 `/v1/chat/completions`、`/v1/messages` 的 POST 先走门分流（`:2719-2726` `_gate_query` → `_gate_account`，纯透传形状，见 §1.4）或 `_pass_post`（`:2727`）。
- `:2731-2737` `req_obj = json.loads(body)`（dict 守卫），**只为后续记账/闸事件/唯一两处改写**。
- `:2738-2747` 组装上游请求：`up = cfg["upstream"] + self.path`；`headers = self._forward_headers()`；`Authorization` 原样透传（`:2742-2743`），无客户端 Authorization 时才以 `upstream_key_env` 补 Bearer / `x-api-key`（`:2744-2747`）。**model 字段未被读取、未被改写**。
- 唯一两处 body 改写点（均不触 model）：
  - `:2753-2759` `force_include_usage` 且 `stream is True` 时，仅给 `stream_options.include_usage` 补键后 `json.dumps(req_obj)` 重编码——model 原值保留；
  - `:2833-2844` absorb fit 单发重放：仅改 `max_completion_tokens`/`max_tokens`（`_fit_rewrite` :2135-2159 按 path 选 max 字段），`absorb_engine_contract` 现行缺席（关），且该腿仅在上游 400 且锚命中时触发。
- `:2804` `urlreq.Request(up, data=body, headers=headers, method="POST")` —— 转发的 `body` 为上游原始字节（或上述两处改写后的字节），**model 逐字节原样**。
- `:2805-2807` 台账初值 `rec["model"] = req_obj.get("model", "")`（请求体原值）；`:2789-2790` 闸事件 `ev["model"] = req_obj.get("model", "")` 同源。
- `:2898-2899` 成功响应后 `if got.get("model"): rec["model"] = got["model"]` —— 以**上游响应**的 model 覆盖台账（`usage_from_openai/anthropic` :2025-2035、`usage_from_sse` :2038-2073 从响应体/SSE `data:` 帧取 model）。这是台账唯一的 model 变换点，方向是「响应覆盖请求」，与转发无关。
- `:2901-2903` 非 200 响应 `rec["error"] = resp.status`；`:2902-2911` HTTPError 分支 `rec["error"] = e.code`，错误体原样回样（`:2931` `self._send_fixed(e.code, e.headers, data)`），**不落台账**。即 400 行 model = 请求体原值（无响应 model 可覆盖），与 §二观测一致。

### 1.4 其他转发路径——零 model 触点

| 路径 | 锚点 | model 处理 |
|---|---|---|
| `_pass_post`（非对话 POST：stop/unload/images 等） | `:2598-2612` | `urlreq.Request(upstream+self.path, data=body, headers=_forward_headers())` 原样；注释明载「relay, no ledger row」；`:2623-2666` 仅 `/v1/responses` absorb fit 重放（改 max 字段，不触 model） |
| `_gate_relay`（url 门命中） | `:2306-2348` | method/path+query/body 原样上送、status/body 原样回样（:2307-2311 透传形状声明） |
| `_gate_dispatch`（handler 门命中，含 Comfy 插件） | `:2350-2465` | `req = {method, path, headers, body, client_ip}` 零字节改写交进程内 handler（:2353-2381）；Comfy 插件侧 `model` 为注册名/别名面（`split_gateway.py:863` 请求体闭集 `{"model": 注册名（含 aliases 解析＝原样词汇）}`，`registry_face.py:602-611 alias_index` 原样词汇零翻译）——**这是 Comfy 注册名别名，与 LLM model 别名无关** |
| do_GET 兜底 relay | `:3103-3136` | GET 无请求体，`_forward_headers()` 原样转发；`/v1/models` 等只读面不解析 model |
| do_GET 顶闸 | `:3011-3025` | 401 拒行 `model` 恒 `""`（GET 无 body），只校验 key |

### 1.5 全仓 model 用法 grep 结论

- `gateway/collector_proxy.py` 中 `model` 命中 21 处：除上述记账/响应解析/401 落行外，其余为注释（:1197 容量说明、:1027-1032 引擎读数归一化说明、:1456 rev17l 别名注释）与 `:3019` GET 401 空 model。
- `gateway/` 其余模块：`keyauth.py` 零 model（纯 key 判定）；`gate_registry.py`、`hook_registry.py`、`plugin_bootstrap.py`、`switch_proxy.py` grep `model` **零命中**；`llm_probe.py` 仅 :75 注释（prometheus gauge 按 model_name 打标签）；`ledger_watchdog.py` :459-471 / :1410 只回显 `guard_services` 的展示 `model` 标签（监控页用，不参与转发）；`env_probe.py` / `env_profile.py` 的 model 为磁盘/CPU/GPU 硬件型号；`plugin_registry.py` :34/:207-210 校验插件申报 `engine == guard_entries[i].model`（申报一致性，非请求转发）。
- `gateway/models/` 为 Comfy 权重集中存储目录（checkpoints/clip/diffusion_models/loras/text_encoders/unet/vae），与 LLM model 字段无关。
- 全仓 `alias|映射|normalize|model_map|KNOWN_MODEL` grep：命中均为 Comfy 注册别名、路径归一、`/facade/status` 过渡别名、V1_V1 路径别名等；**无任何 LLM model 别名映射表/归一化函数**。`git grep -l "002终端"`（排除 data/）零命中；别名定义只出现在上游客户端请求体中。

### 1.6 鉴权闸只校验 key、不校验 model

- `gateway/keyauth.py:384-413` `auth_ok_decide(headers, cfg)`：`raw = raw_key(headers)`（:51-62 只取 `Authorization` / `x-api-key`），指纹腿 `sha256(raw)[:8] in key_ring` + 直通腿 `_direct_key_hit`；**函数签名无 body 参数，从不读请求体、不看 model**。`auth_ok`（:371-381）为 fail-closed 包装。
- `collector_proxy.py:99` `_auth_ok = _keyauth.auth_ok` 别名绑定；do_POST/do_GET 两处闸口（:2690、:3012-3015）判据只有 `path not in _AUTH_ALLOW` 与 `_auth_ok`（GET 另有 probe IP 豁免闭集）。**model 校验点全仓缺位**。

---

## 二、日志取证

### 2.1 呈报两时刻（2026-12-28，`data/requests-2026-12-28.jsonl`，只报指纹与统计）

| ts | label | fp | ip / fwd | model（台账终值） | error | prompt / gen | gen_ms | seq |
|---|---|---|---|---|---|---|---|---|
| 2026-12-28 10:18:11 | 陈翯 | 31acd3ee | 192.168.31.230 / 192.168.31.1 | `002终端` | 400 | 0 / 0 | 77 | 881341 |
| 2026-12-28 10:33:57 | 机主 | 514c6a7e | 127.0.0.1 | `002本机模型` | 400 | 0 / 0 | 78 | 882167 |

- 同秒对照：10:18:11 同秒另有一行陈翯 fp 31acd3ee `muse-glimmer-1.5-30b` 成功（prompt 119552、gen 32768、gen_ms 257750）；10:33:57 同秒另有一行机主 fp 514c6a7e `muse-glimmer-1.5-30b` 成功（prompt 45469、gen 28840）。**错误为单条错名请求穿插在正常流量中，非服务中断**。
- `gate-events-2026-12-28.jsonl` 同秒各有两条 `admitted` 行（陈翯 `002终端` seq 95878/95879、机主 `002本机模型` seq 96031/96032）——**网关闸已放行、随后上游拒**，错误发生在网关之后的转发腿。
- ±10 分钟窗口（10:08:00–10:38:59）共 232 行 LLM 请求，model 分布：`002终端` 127（陈翯）+ `002本机模型` 105（机主）；仅 2 行 error（即上述两条），其余 230 行经引擎兜底后以 `muse-glimmer-1.5-30b` 成功落账（见 §三改写机制）。
- 今日另有同型两行：03:23:11 陈翯 fp 31acd3ee `002终端` error 400 gen_ms 77 seq 863693；10:40:08 机主 fp 514c6a7e `002本机模型` error 400 gen_ms 47 seq 882549。今日 `requests` 共 2852 行 LLM（kind 行除外）、error 行仅此 4 行，全部 `error:400`、model 保留请求体别名、token 全零。

### 2.2 「连续多发」统计（`requests-*.jsonl`，error 行；`gate-events-*.jsonl`，请求体 model 分布）

近七日 `error:400` 行（model 为请求体别名原值，token 全零）：

| 日 | 400 行数 | model 分布 | label |
|---|---|---|---|
| 12-22 | 3 | `临时-Qwen3.8-Flash-Next-ISTA_IQ3_S` ×3 | 陈翯 |
| 12-23 | 2 | `临时-Qwen3.8-Flash-Next-ISTA_IQ3_S` ×2 | 陈翯 |
| 12-24 | 12 | `临时-…ISTA_IQ3_S` ×9 + `002终端` ×3 | 陈翯 |
| 12-25 | 21 | `002终端` ×17 + `002本机模型` ×4 | 陈翯 17 / 机主 4（另 1 行 URLError 连接超时，model `002终端`） |
| 12-26 | 8 | `002本机模型` ×8 | 机主 |
| 12-27 | 8 | `002终端` ×6 + `002本机模型` ×2 | 陈翯 6 / 机主 2 |
| 12-28 | 4 | `002终端` ×2 + `002本机模型` ×2 | 陈翯 2 / 机主 2 |
| **合计** | **58** | — | — |

- 12 月全量 `requests` LLM 行 167143，error 行 887（其中 `401` 714 行属 INTK-0001 分流前的历史行，model 为空；`400` 108 行；URLError/ConnectionReset 65 行属引擎连接面，非 model 面）。400 行按 final model：`qwen3.8-flash-next-iq3_s` 109（12-04~12-13 旧引擎档期，引擎为 Strata/Qwen 档）+ `临时-…ISTA_IQ3_S` 23 + `002终端` 29 + `002本机模型` 16 + `basalt` 2 + `x` 5 + 空 0（合计 108，含 12-13 前旧档）。**400 恒与「请求体 model 不是引擎在册名」同现**：成功行 final model 恒被引擎响应改写为在册名（见 §三）。
- `gate-events`（请求体 model 原值）近七日：12-22 至 12-25 的 model 分布含 `002终端`/`002本机模型`/`临时-…`/`qwen3.8-flash-next-iq3_s`/`MuseGlimmer1.5-30B` 等十余种客户端别名；**成功请求同样以别名上送**——12-26 gate-events 9130 行 100% 为别名（`002终端` 6627 + `002本机模型` 2503），当日 requests 成功行 9119 行 final model 100% 为 `muse-glimmer-1.5-30b`（引擎单模型兜底 + 响应改名，见 §五）。即别名本身不必然报错，报错是间歇性的（同别名同日既有成功又有 400），错误率量级：12-26 别名请求 9130 行 → 400 仅 8 行；12-25 别名请求 14256 行 → 400 21 行。**间歇性本身是定谳线索：错误不在别名字符串本身，而在请求体其他面或引擎侧状态**（见 §六未证项）。
- `rejects-2026-12-28.jsonl` 全日仅 6 行（GET `/favicon.ico` 401 ×3、POST `/v1/chat/completions/control` 401 ×2、GET `/v1/models` 401 ×1），均 key 闸拒、model 空；与本次 model 400 无关。`data/` 下无 `task-errors-*.jsonl` 文件（任务明确的四类日志中该类缺席）。

### 2.3 错误码分布

- 今日（12-28）LLM 行 error 码：仅 `400`（4 行），无 404/500。近七日 LLM 行 error 码：`400` 为主（58 行），12-25 另有 1 行 URLError 超时、12-21 曾有 8 行 URLError 10061（引擎未起档期，非 model 面）。`gate-events` 全部 `admitted`（无 queued/rejected 事件类型），即网关队列闸从未拒过 model 相关请求。

---

## 三、台账 model 记录面

- **来源双轨**：①初值 = 请求体 `req_obj.get("model", "")`（:2806）；②成功响应后 = 上游响应 model 覆盖（:2898-2899，`usage_from_*` 从响应体/SSE 帧取）。失败行（HTTPError/非 200）无响应 model 可覆盖，**台账 model = 请求体原值别名**——这正是 400 行 model 保留别名的机制原因。
- **别名原样落台账**：gate-events 与 401 rejects 行的 model 均为请求体原值；requests 成功行被引擎响应改写为 `muse-glimmer-1.5-30b`，故按 final model 统计会掩盖别名流量——须以 gate-events 统计请求体别名面（12-26/27/28 gate 别名行 100%）。
- **`/ledger-*` 读数不受影响**：`/ledger-recent`、`/ledger-rejects`、`/ledger-metering`（:3052-3086）只读 requests/rejects 册行原样回显；400 行 token 全零（prompt/gen/cached 恒 0，`new_prompt` 恒 0），不进入 token 用量统计；`error` 键在行内显式（`error:400`），可按 error 键过滤。今日 4 行 400 与 token 统计零交集。
- **401 rejects 行 model**：POST 面取请求体 model（:2692-2698），GET 面恒 `""`（:3019）——model 字段在拒行面仅作审计归因，不参与判定。

---

## 四、别名来源面与校验点缺位

- **来源**：上游 Agent 平台（WorkBuddy / Agent 直通客户端）请求体 `model` 为自由字符串字段，无枚举、无请求头载体（`_forward_headers` 只透传头，model 只在 body）。别名由客户端自定：12-22~12-28 gate-events 观测到的别名样本包括 `002终端`、`002本机模型`、`002终端模型`、`临时-Qwen3.8-Flash-Next-ISTA_IQ3_S`、`Qwen3.8-Flash-Next-ISTA_IQ3_S`、`qwen3.8-flash-next-iq3_s`、`MuseGlimmer1.5-30B`、`qwen4-35b-a3b` 等，同一 fp 在不同时段用不同别名（如陈翯 12-22 用 `临时-…`、12-24 起用 `002终端`），证明别名是客户端侧可任意定义、可改名的自由字段。
- **网关侧校验点缺位**：全转发链无 model 校验点——顶闸只看 key（§1.6）；对话腿只做两处非 model 改写（§1.3）；`_pass_post`/`_gate_relay`/`_gate_dispatch`/do_GET 兜底均零 model 触点（§1.4）。无映射表、无归一化、无白名单、无「未知 model 拒发」腿。
- **引擎侧是唯一 model 语义点**（见 §五）。

---

## 五、影响范围与根因定谳（哪一层）

### 5.1 引擎侧机制（Basalt v0.10.0 serve，只读定位）

- 现行启动配置 `launch/glimmer-1.5-30b-0.10.0.json` 仅注册**一个**模型：`alias = muse-glimmer-1.5-30b`，模型文件 `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`。
- `serve/router.py:200-202` `multi` = `max(len(services), len(registry.slots)) > 1` —— 单模型配置恒 `multi=False`。
- `serve/handler.py:768-781` POST 处理：`requested = req.get("model")` → `router.service_for(requested)`（`router.py:242-251` 只认 `svc.served_names()` = alias + 模型文件名）；**未命中且 `not router.multi` 且 requested 为非空字符串时，兜底 `self.svc = router.shown()`**（:775-779，注释「One model loaded: the name cannot route anywhere else, so an unknown one is still served by it… The reply names the served model, never the requested one」）；缺失/空白才走 `_unknown_model` 404（`handler_pages.py:138-149`）。
- 兜底命中后，响应 `model` 恒为引擎在册名 `muse-glimmer-1.5-30b`（`handler.py:786` `request_ctx.model = self.svc.model`；`handler_chat.py` 响应构造用 `self.svc.model`）——与 §三观测的台账改写机制闭合。
- 引擎 400 产生点在 `_openai`/`_anthropic` 请求校验面：`handler.py:832-838` `except ValueError` → 400（`handler_chat.py:33-84` 的 `openai_to_messages`/`checked_sampling`/`checked_n`/`_checked_max_tokens` 等校验均 `raise ValueError`，含 `frontend.py:99/131/229` 等）。**model 字段本身在引擎校验面不产生 400**（未知非空 model 走单模型兜底；缺失/空白走 404）。

### 5.2 定谳

- **网关透传层无责**：model 原样转发是设计行为（纯透传 + 记账），无映射、无解析、无校验——与任务呈报一致，已逐行锚定。
- **错误层 = 8787 引擎（Basalt serve）请求校验层**：400 在网关放行后、引擎 ~30–78 ms 内拒回，零 token；网关原样回样。错误码 400（非 404）与引擎源码闭合：未知非空 model 在单模型配置下走兜底不报错，故 400 必然来自请求体其他字段校验（sampling/n/max_tokens/messages 形制等）或引擎侧状态，而非 model 名称本身。**但错误报文未取证**（网关不落上游错误体，见 §六），故「400 具体触发字段」未定谳——本次只定谳到「引擎校验层、非 model 名称匹配层」。
- **上游平台定义层**：别名是客户端自由定义字段，平台本身不校验 model 是否在引擎在册；别名与引擎在册名无关（`002终端` 等无任何映射关系）。平台层不产生错误，但决定了「请求体 model 恒为别名」的流量形态，使引擎兜底成为常态。
- **影响范围**：仅 LLM 对话面 `/v1/chat/completions`（今日 gate-events 100% 该 route；近七日 400 行全部经对话腿）。`/v1/messages`、`/v1/responses`、`/v1/completions` 等引擎路由在网关侧同为透传（`_pass_post`），但本次日志无该面 400 样本（gate-events 仅覆盖对话腿队列闸）；`/comfy/*` 走插件 handler 门，与 LLM model 字段无关，不受影响；GET 透传面无请求体，不受影响。
- **已有修复/挂账**：全仓 `git grep "002终端"`（排除 data/）零命中；`.collab/tickets/` 无 model 别名/透传相关票；git log 别名相关提交均为 Comfy 注册别名/过渡别名面。**无既有修复、无挂账票**。本证据件不给出修复设计（另票）。

---

## 六、未证项

1. **400 的确切上游错误报文**：网关台账只记 `error` 码（:2902-2903），错误体原样回样后不落盘；`data/` 无引擎侧请求日志。须受控复现（以别名 + 固定请求体直投 8787/8080，捕获 400 报文）或引擎侧日志面另票取证。**这是区分「请求体其他字段校验失败」与「引擎状态类 400」的唯一缺口**。
2. **间歇性成因**：同别名同 fp 同日既有成功（经兜底）又有 400（如 12-25 陈翯 `002终端` 9497 行 gate → 17 行 400；12-28 陈翯 `002终端` 1543 行 → 2 行 400），单看 model 无法解释；须结合请求体字段差异（本次未留存请求体）或引擎侧状态。未证。
3. **`/v1/messages`、`/v1/responses` 面**：无 gate-events 覆盖（队列闸只覆盖对话腿），无 400 样本可统计；是否同样间歇 400 未证（代码面同为透传，引擎校验面 `_anthropic` 同构）。
4. **引擎日志正文**：`C:\Users\AI-Space002\.cache\basalt\143dba1b3fc2d866\engine.log` 只读定位到文件，未读正文（可能含请求内容/会话数据，超出本次只读取证边界）；`basalt.log`（159 行）grep `002/400` 无命中。
5. **Strata 旧档期 400**：12-04~12-13 `qwen3.8-flash-next-iq3_s` 400 行属旧引擎档（Strata），本次未定位 Strata 源码，成因未证；与现行 Basalt 档无关。
6. **取证时点**：data/ 仍在追加（12-28 文件在取证时 10:46 仍写入），今日计数为取证时点快照，后续行可能增加。

---

## 附：取证方法与复核入口

- 代码：`gateway/collector_proxy.py`（:1501-1503、:2025-2073、:2093-2159、:2237-2244、:2306-2465、:2598-2677、:2678-2953、:2955-3136）、`gateway/keyauth.py`（:51-62、:371-413）、`gateway/gate_registry.py` / `hook_registry.py` / `plugin_bootstrap.py` / `switch_proxy.py`（grep model 零命中）、`gateway/plugins/comfy_split/split_gateway.py:863`、`registry_face.py:602-611`。
- 引擎：`C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json`、`C:\Work\LLM\Basalt\start-basalt.bat`（默认配置钉死 glimmer）、`runtime/basalt-v0.10.0-windows-x64/serve/handler.py:768-786`、`router.py:200-202`、`router.py:242-257`、`handler_pages.py:138-149`、`handler_chat.py:33-84`、`service_core.py:304-310`、`handler.py:832-838`。
- 日志：`data/requests-2026-12-{21..28}.jsonl`（LLM 行 = 无 `kind` 键）、`data/gate-events-2026-12-{26,27,28}.jsonl`、`data/rejects-2026-12-{26,27,28}.jsonl`；统计口径：`error` 键存在 = 上游/网关错误行；`gate-events.model` = 请求体 model 原值；`requests.model` = 终值（成功行被引擎响应改写）。
- 复核命令（只读）：`python -c` 读 `data/requests-2026-12-28.jsonl` 过滤 `error` 键；`grep -n 'model' gateway/collector_proxy.py`。

# 只读排查：机主 key HTTP 400 来源定谳

MASTERKEY-400-INVEST: 机主 400 存在（当日 2 行、前日 10 行）；400 来源=引擎超窗（非网关本地拒单）；key 特殊性=不成立（鉴权与转发链对各 fp 无分支，机主仅 key_labels 标签）；截图 08:40 两次 400 = 陈翯（31acd3ee）会话 prompt 47.5 万超 262144 上限，非机主行。

- 排查席：架构席（masterkey400-arch），只读：未改任何代码/配置/账本，未重启任何进程，未回显任何明文凭据（全程只用 fp）。
- 排查时刻：2026-12-31 12:44（账本读取时点）；当日账本最后修改 12:44，统计为读取时快照。
- 检索口径：`.work/ledger/requests-2026-12-31.jsonl`（36,801 行）与 `requests-2026-12-30.jsonl`（73,759 行）全量解析；对话行判别＝带 `model_alias` 字段（门面行带 `kind:"gate"` 另计）；`error` 字段为对话行上游状态码。另核 `rejects-2026-12-31.jsonl`（35 行）、`rejects-2026-12-30.jsonl`（190 行）。代码现读：`gateway/collector_proxy.py`（HEAD `9497112`）、`gateway/keyauth.py`、`config.json`。凭据只用 fp；`key_labels` 标签名（机主/陈翯）来自 config 现读，非密钥。

## §一 账本实测

### 1.1 总量与 error 分布

| 日期 | fp | 全部行数 | 其中对话行（带 model_alias） | 无 error 键（成功） | error==400 | 其他 error |
|---|---|---|---|---|---|---|
| 2026-12-31 | 514c6a7e 机主 | 2,313 | 2,313 | 2,311 | **2** | 0 |
| 2026-12-31 | 31acd3ee 陈翯 | 675 | 532 | 519 | **13** | 0（另 143 行为 kind:"gate" 门面行，status 恒 200） |
| 2026-12-30 | 514c6a7e 机主 | 1,772 | 1,769 | 1,762 | **10** | 0（另 3 行无 model_alias，无 error 键） |
| 2026-12-30 | 31acd3ee 陈翯 | 10,898 | 8,405 | 8,384 | **21** | 0（另 2,493 行为 kind:"gate"，status 恒 200） |

- 成功行无 `error` 键（显式 `error:null` 行数为 0，两日全量复核）；带 `error` 键的行 error 取值仅 400（两日合计 46 行，当日 15 + 前日 31），无 401/403/429/5xx 等任何其他错误码；逐行 `upstream_error.message` 全部命中 `request exceeds the context window: prompt (N tokens) leaves no room to answer in the context (262144); requests are never truncated`，**非超窗型 400 为 0 行**。
- 400 之外无任何异常：机主两日成功行 prompt 全部 ≤ 262144（当日最大 242,909；前日最大 258,867），陈翯同理（当日最大 246,519；前日最大 249,035）——成功/失败按 262144 阈值二值干净分界，无“prompt < 上限却 400”行。
- 机主身份面：两日全部对话行 `key` 字段恒为「机主」、`ip` 恒为 127.0.0.1、`model_alias` 恒为「002本机模型」；陈翯 `ip` 恒为 192.168.31.230、`model_alias` 恒为「002终端」。两日机主 400 占比：当日 2/2,313（0.09%）、前日 10/1,769（0.57%）——低频、与陈翯同型同源（见 1.2）。

### 1.2 机主 error==400 逐行明细（全部 12 行）

当日 2 行（2026-12-31，prompt 字段已于 08:38:25 重启后生效的记账修复 `69a7b49` 生效时间之后的一行带真实 prompt，01:09 行在修复前故 prompt 字段为 0、真实量只在 upstream_error 原文）：

| ts | seq | model | model_alias | ip | prompt 字段 | upstream_error 原文 prompt | gen | gen_ms |
|---|---|---|---|---|---|---|---|---|
| 2026-12-31 01:09:17 | 1095584 | muse-glimmer-1.5-30b | 002本机模型 | 127.0.0.1 | 0（修复前） | **386,375** | 0 | 94 |
| 2026-12-31 12:42:21 | 1128595 | muse-glimmer-1.5-30b | 002本机模型 | 127.0.0.1 | 408,752 | **408,752** | 0 | 1,030 |

前日 10 行（2026-12-30，prompt 字段修复前恒 0，真实量取 upstream_error 原文）：

| ts | seq | prompt 字段 | upstream_error 原文 prompt | gen_ms |
|---|---|---|---|---|
| 2026-12-30 06:28:01 | 1036643 | 0 | 401,950 | 77 |
| 2026-12-30 11:29:36 | 1051773 | 0 | 305,479 | 93 |
| 2026-12-30 14:00:31 | 1059346 | 0 | 263,737 | 77 |
| 2026-12-30 18:05:49 | 1072857 | 0 | 310,912 | 77 |
| 2026-12-30 19:32:22 | 1077806 | 0 | 306,240 | 77 |
| 2026-12-30 20:26:30 | 1080672 | 0 | 291,862 | 110 |
| 2026-12-30 20:44:27 | 1081816 | 0 | 270,315 | 77 |
| 2026-12-30 23:09:31 | 1089057 | 0 | 266,037 | 62 |
| 2026-12-30 23:38:09 | 1090685 | 0 | 297,757 | 47 |
| 2026-12-30 23:40:14 | 1090802 | 0 | 449,173 | 93 |

全部 12 行 `upstream_error` 形制一致：`{"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (N tokens) leaves no room to answer in the context (262144); requests are never truncated"}}`，`cached=0`、`gen=0`。当日 12:42:21 行的 prompt 字段（408,752）与原文解析值逐值相等，验证 `69a7b49` 修复生效。**结论：机主 400 存在，且 12/12 与既定超窗定谳同型。**

### 1.3 08:30–08:50 窗口（截图标注「002终端 08:40」）

- **陈翯（31acd3ee）68 行对话**：66 行成功（prompt 44,449–153,979），**恰 2 行 400，与截图「两次」一一对应**：

| ts | seq | prompt | cached | gen | gen_ms | upstream_error 原文 prompt |
|---|---|---|---|---|---|---|
| 2026-12-31 08:40:08 | 1115928 | 475,634 | 0 | 0 | 61 | 475,634 |
| 2026-12-31 08:40:29 | 1115953 | 475,690 | 0 | 0 | 77 | 475,690 |

- **机主（514c6a7e）196 行对话：error==400 为 0 行**，全部成功，prompt 37,867–238,771（全部 < 262,144）。08:40 前后机主最近的成功行：08:40:06 seq 1115933（prompt 73,642）、08:40:07 seq 1115939（prompt 116,071）、08:40:20 seq 1115950（prompt 63,590）——即截图时段机主会话在正常出字。
- 截图上下文「已使用 151.4K/300K」与账本 08:38:18 seq 1115807 的陈翯行 prompt=151,380 逐值吻合（151.4K），坐实截图会话即陈翯 002 终端会话；其后 prompt 仍在增长，08:40:08/08:40:29 两次 400 是同一会话历史累积到 47.5 万后被引擎拒单。

### 1.4 rejects 册（网关本地拒单面）

- 当日 35 行全部 `fp:"none"`、`error:401`（鉴权拒单），两 fp 命中 0 行；机主当日无任何网关本地拒单。
- 前日 190 行中机主 2 行、陈翯 3 行，全部为 13:00–13:04 的 `error:401, auth_reject:true, route:/v1/chat/completions`（与当日 08:40 无关；属当日早些时候短暂鉴权失败，非 400）。
- rejects 册只收网关本地拒单的 401（鉴权）；502（上游不可达/处理器异常）经对话中继路径直接回样、不入 rejects 册。本地 400 仅存在于鉴权后只读账本/计量面（GET `/ledger-recent`、`/ledger-rejects`、`/ledger-metering` 参数校验，见 §2.1 清单），**对话中继路径无本地 400 产点**（代码证据见 §二）。

## §二 网关 vs 引擎来源定谳

### 2.1 对话中继路径无本地 400 产点（本地 400 仅只读面）

现读 `gateway/collector_proxy.py`（HEAD `9497112`）全部 `_send_fixed(...)` 发送点分两类：

对话中继路径（do_POST 主路 / do_GET 透传）：
- 顶闸鉴权失败 → `_send_fixed(401, ..., _AUTH_401_BODY)`（:2957），并落 `rejects-<day>.jsonl`（:2955）；`do_GET` 鉴权失败同为 401（:3387）。
- 门处理器/上游不可达 → 502（:2589/2609/2627/2641/2701/2706）；主路异常兜底 → 502（:3302）。
- 变量 `status` 发出点（:2574/:2581/:2631/:2648/:2857/:2905/:2914/:2917/:3193/:3295/:3482/:3489）均为上游/门 handler 声明状态的透传，非本地自产；别名改写、兜底重试、absorb fit/synth 全部只改 body/文案，不自产状态码。
- **对话中继路径无本地 400 产点**：400 只经引擎 `urlerr.HTTPError` 透传（见 §2.2）。

网关本地 400 产点清单（共 8 处，全部位于鉴权后的只读账本/计量面参数校验，经变量 `status` 由 `_send_fixed(status, ...)` 发出；与对话中继路径无关，不入 requests 账本）：

| 产点函数 | 行号 | 触发条件 | 所属路径 / 发出点 |
|---|---|---|---|
| `_ledger_page`（`/ledger-recent`） | :1705 | `limit` 查询参数非整数 | GET `/ledger-recent`，do_GET `_send_fixed(status, ...)` :3419 |
| `_ledger_page`（`/ledger-recent`） | :1713 | `before` 查询参数非整数字节偏移 | 同上 :3419 |
| `_ledger_rejects_page`（`/ledger-rejects`） | :1849 | `limit` 查询参数非整数 | GET `/ledger-rejects`，do_GET `_send_fixed(status, ...)` :3428 |
| `_ledger_rejects_page`（`/ledger-rejects`） | :1857 | `before` 查询参数非整数字节偏移 | 同上 :3428 |
| `_metering_exit_payload`（`/ledger-metering`） | :1983 | `stream` 非 `requests`/`rejects` | GET `/ledger-metering`，do_GET `_send_fixed(status, ...)` :3449 |
| `_metering_exit_payload`（`/ledger-metering`） | :1991 | `since` 非整数字节偏移 | 同上 :3449 |
| `_metering_exit_payload`（`/ledger-metering`） | :1994 | `since` 为负数 | 同上 :3449 |
| `_metering_exit_payload`（`/ledger-metering`） | :1997 | `file` 非 `YYYY-MM-DD` 日键 | 同上 :3449 |

以上 8 处均为只读查询面畸形参数的本地校验拒单，响应体形制为 `{"ok": False, "error": ...}`；requests 账本 400 行全部带引擎 `upstream_error` 且只由对话中继路径落账，与本清单无关。

### 2.2 引擎 400 的透传与记录链

1. 主路 `urlreq.urlopen(req)` 抛 `urlerr.HTTPError`（引擎非 200）→ 外层 `except urlerr.HTTPError`（:3244）：`rec["error"] = e.code`（:3245），报文字节原样 `_send_fixed(e.code, e.headers, data)` 回样（:3295）；`resp.status != 200` 的直接读路径同理（:3228–3241）。
2. 记账捕获点：`_capture_upstream_error`（:2383）把上游错误体前 `upstream_error_max_bytes`（config 现读 512）字节截断、只保留 `error` 子键写入 `rec["upstream_error"]`（:3285）——账本 400 行的 `upstream_error` 正是引擎原文，非网关合成。
3. `prompt` 字段修复：`_overflow_prompt_tokens`（:2234）从 `_capture_source`（终局错误字节）解析 `prompt (N tokens)` 写入 `rec["prompt"]`（:3292–3294），两条非 200 路径（:3233/:3292）共用；提交 `69a7b49`（2026-12-31 08:37:57，现读 git log）即此腿，08:38:25 重启生效——与账本证据一致（12:42:21 机主行、08:40 两行 prompt 字段与原文逐值相等；修复前行 prompt 字段恒 0）。
4. 唯一“改写引擎 400”的腿是 absorb 合同（`absorb_engine_contract`，config 现读 `null`＝关）：仅改 `error.message` 文案、状态码仍透传引擎值，且账本 `synth` 标记——两日 46 行 400 均无 `synth` 键，确证未走合成。

### 2.3 定谳判据与结论

判据：(a) 账本 400 行必带 `upstream_error` 引擎原文；(b) 对话中继路径无本地 400 产点（本地 400 仅只读账本/计量面参数校验，见 §2.1 清单，与对话路径无关）；(c) rejects 册 401 等本地拒单与 requests 册 400 行分册存放。实测三判据全中。**截图 HTTP 400 = 引擎（上游 8787）返回、网关原样透传与记账，非网关本地拒单。**“唯一保留接入本机网关的会话仍报错”与账本一致：该会话经本机网关转发时 prompt 已超窗；000 老版本网关“不报错”若属实，差异只能在 000 侧做了截断/降 max_tokens 等改写（本仓无 000 版本留档，见 §四），而非本机网关对机主 key 的特殊处理。

## §三 key 差异面

### 3.1 鉴权：fp 集合成员判定，无 key 身份分支

- `gateway/keyauth.py` `auth_ok_decide`（:384–413）：取 raw key → sha256 前 8 位 fp → `fp in key_ring`（`auth_key_files` 指纹册）或 `_direct_key_hit`（`direct_key_files` 明文册逐枚 compare_digest）二选一通过；失败即 401。**无任何 fp/标签条件分支**；`514c6a7e` 与 `31acd3ee` 走同一判定式。
- `key_identity`（:65–108）：fp 计算后，标签优先取 key 册内嵌 label、回落 `cfg.key_labels[fp]`；仅用于账本 `key` 字段与 401 行归因，**不参与放行/转发决策**。`face_of`（:116–139，indirect 判定）只影响 indirect 面标签来源（NASGW），且注释明示“never feeds a gate decision”；机主 ip 为 127.0.0.1、UA 非 NASGateway/，恒 direct 面。
- config 现读：`key_labels = {514c6a7e: 机主, 9eb6250d: 华成炀, 31acd3ee: 陈翯, b21d2552: 张春生}`；`auth_key_files = [".keys/auth-keys.json"]`；`direct_key_files = [".keys/direct-keys.json"]`；`upstream = "http://127.0.0.1:8787"`。未读 `.keys/` 内任何文件（禁回显明文凭据，只用 fp）。

### 3.2 转发/改写：按 path 与请求体形状分流，不按 key/fp

- `collector_proxy.py` do_POST 主路：鉴权顶闸（:2939）之后全部决策键为 `path`/`kind`（/v1/chat/completions、/v1/messages、/v1/responses）与 `req_obj` 形状（`stream`、max 字段在位性），无 `fp`/`key` 读取点。
- 别名改写腿（:3002–3008）：`kind=="openai" and alias400_retry` 且 `_rewrite_predicates`（path、开关、canonical 在位、req_obj.model ≠ canonical）全真时把 `model` 改为引擎 canonical（仅动 model 一键）；触发条件与 key 无关。
- 兜底重试腿（:3128–3168）：`first.code == 400` 且七谓词全真时至多重试 1 次（model 置 canonical）；`_retry_predicates`（:2338）谓词面为 code/path/已发字节/开关/canonical/req_model/retried/fit_hit，无 key 条件。
- `stream_options.include_usage` 补键（:3024–3029）：`force_include_usage and kind=="openai" and stream is True`，与 key 无关。
- `_forward_headers`（:2478–2485）：透传客户端全部头（除 hop-by-hop），含原始 Authorization；不做按 key 的头改写。
- 唯一按 key/fp 做事的面是**记账归因**（`rec["key"]` 标签、`rec["fp"]`、`rec["model_alias"]` 由别名改写腿记录原别名）与 401 rejects 归因——纯观测，不影响请求走向。

### 3.3 结论

**除身份标识（账本标签）外，机主 key 在代码面没有任何特殊分支。** “机主 key 特殊”假设的代码面不成立：机主与陈翯的 400 均为引擎超窗同型（§一），鉴权、改写、重试、头透传对两 fp 逐行等价。用户声称“唯一区别是本机使用机主 key 接入”若与报错相关，相关变量应为**会话历史长度**（prompt 体量）而非 key 本身——截图会话 prompt 47.5 万 vs 界面显示 15.1 万的差额见 §五。

## §四 000 老版本差异面

- 仓内 git 历史（861 提交）与 `.collab/` 全量检索：无任何 000 机器运行的 token-ledger-proxy 版本、提交哈希或差异记录；`legacy/` 仅含 `collector_log.py`/`comfy_watchdog.py`/`scheduler.py` 等旧件，无老版本网关源码。`.collab/` 中含“000”的命中均为 1001 端口、哈希片段等噪声，无 000 部署留档。
- **缺口声明：000 版本源码/哈希未在本面留档，无法逐行比对。** 本席不执行任何比对动作。
- 可行比对手段（不执行，供主理人裁量）：① 在 000 上取其运行进程的 `collector_proxy.py`（或其 git HEAD 哈希）与本仓 HEAD `9497112` 做 diff，重点看三面：(a) 是否有请求体截断/历史压缩腿；(b) `absorb_engine_contract` 是否开启（fit 改写 max_tokens 腿会把超窗 400 改写为可答请求）；(c) 是否注入 `max_tokens`/上下文上限参数；② 对照 000 侧账本（若有）同 fp 会话的 prompt 曲线，确认 000 侧是否真的没收到超窗请求（而非收到但被改写成功）；③ 若 000 无源码留档，以行为差分复核：同一超长会话在两网关各发一次，记录上游错误原文与网关响应，区分“000 截断了”与“000 会话本身没长到超窗”。

## §五 结论与未决项

### 5.1 界面 151.4K vs 引擎 prompt 47.5 万口径差额

实测链（陈翯会话，08:32–08:40）：账本 prompt 单调累积 141,522 → 153,979（08:38:28），随后 08:40:08 引擎报 prompt 475,634。界面“已使用 151.4K/300K（300K 上下文·默认）”与 08:38:18 seq 1115807 的 prompt=151,380 逐值吻合——**界面计数口径 = 客户端自计的对话历史 token**；引擎 prompt = 完整请求体全部输入 token，含：① 系统提示与工具定义（本仓账本首行 prompt 34,206 的 cached 基线即工具/系统固定前缀量级）；② 全部历史消息与工具结果原文（未被客户端计入“上下文用量”口径的部分）；③ 本轮新增输入。界面计数与引擎计数差额构成无法由账本逐项拆分（账本只记引擎侧 prompt/cached/gen 三数），但数量级差额（151K → 475K）由“客户端口径只计对话文本、引擎口径计全请求体”解释，与两日全部 46 行 400 均为 `prompt > 262144` 的超窗原文一致。**实测 prompt 47.5 万 > 262,144 上限，超窗定谳不受“机主”质疑影响。**

### 5.2 结论

1. 机主 400 **存在**：当日 2 行、前日 10 行，全部为引擎超窗同型（prompt 263,737–449,173 均 > 262,144）；当日 08:30–08:50 机主 196 行零 400。
2. 截图两次 400 属**陈翯（31acd3ee）**会话（08:40:08/08:40:29，prompt 475,634/475,690），非机主行；400 来源为引擎、网关透传。
3. **key 特殊性不成立**：鉴权与转发链无按 fp/标签的分支；机主仅为 `key_labels` 标签。
4. 000 老版本差异面**缺口**：本仓无留档，无法比对（手段见 §四）。

### 5.3 未决项

- 000 侧“不报错”的机制未证：需 000 版本源码/哈希或行为差分复核（§四手段），本席未执行。
- 界面 151.4K 与引擎 475K 差额的逐项拆分（系统提示/工具定义/工具结果各占多少）账本无分项字段，需客户端侧数据，不在本仓面内。
- 08:40 两次 400 后该会话是否已由客户端截断/新开会话恢复，账本窗口外未追踪（超出本次排查口径）。

## 附：检索与核查清单（全部现读）

- `.work/ledger/requests-2026-12-31.jsonl`（36,801 行）、`requests-2026-12-30.jsonl`（73,759 行）全量 JSON 解析统计；`rejects-2026-12-31.jsonl`（35 行）、`rejects-2026-12-30.jsonl`（190 行）。
- `gateway/collector_proxy.py`（HEAD 9497112）：全部 `_send_fixed` 发送点分面枚举——对话中继路径 401/502 仅、变量 status 透传点（:2574/:2581/:2631/:2648/:2857/:2905/:2914/:2917/:3193/:3295/:3482/:3489）、只读面本地 400 八处（:1705/:1713、:1849/:1857、:1983/:1991/:1994/:1997，经 :3419/:3428/:3449 发出）；`urlerr.HTTPError` 透传与记账捕获点（:3244–3295）、`_overflow_prompt_tokens`（:2234）、别名改写/兜底重试/补键谓词（:3002–3029、:3128–3168、:2338–2359）。
- `gateway/keyauth.py`：`key_identity`（:65）、`auth_ok_decide`（:384）、`face_of`（:116）、`direct_key_ring`（:310）。
- `config.json` 现读键：`key_labels`、`auth_key_files`、`direct_key_files`、`upstream`、`alias400_retry`、`absorb_engine_contract`、`upstream_error_capture`、`upstream_error_max_bytes`。
- `git log`：HEAD `9497112`；`69a7b49`（2026-12-31 08:37:57，LEDGER-OVERFLOW-PROMPT 修复）现读核对。
- 未触：`.keys/` 内文件内容、任何进程操作、任何写入除本报告外。

## 订正记录（2026-12-31 依 QA 必改 2 条订正）

- 必改 1（漏报本地 400 产点，收窄为对话中继路径）：原 §2.1「网关本地拒单路径：无 400 产点」标题与正文、§1.4「从不产 400」句、§2.3 判据 (b)「网关代码无 400 本地产点」三处过宽表述已收窄为「对话中继路径无本地 400 产点」；§2.1 补本地 400 产点清单（8 处：`_ledger_page` :1705/:1713、`_ledger_rejects_page` :1849/:1857、`_metering_exit_payload` :1983/:1991/:1994/:1997，GET `/ledger-recent`、`/ledger-rejects`、`/ledger-metering` 参数校验，经 `_send_fixed(status, ...)` :3419/:3428/:3449 发出）并说明与对话中继路径无关；附录 `_send_fixed` 枚举条同步补变量 status 透传点与只读面 400 八处。订正后确认：对话中继路径无本地 400 产点；截图 400 = 引擎透传定谳不受影响。QA 结论件：`.collab/audits/QA-INVEST-MASTERKEY-400-20261231.md`。
- 必改 2（error 字段表述不严）：§1.1 表头「error==None（成功）」改为「无 error 键（成功）」，§1.1 注「全账本两日 `error` 取值集合只有 `None` 与 `400`」改为「成功行无 `error` 键（显式 `error:null` 行数为 0，两日全量复核）；带 `error` 键的行 error 取值仅 400」；§1.1 表内前日机主行「error 亦 None」改为「无 error 键」。计数数值不变。订正后复核：两日带 error 键行 46 行、取值仅 400，显式 error:null 行 0。

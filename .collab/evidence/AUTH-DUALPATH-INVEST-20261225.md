# AUTH-DUALPATH 调查：网关鉴权是否只有「指纹查册」一条路

- 调查席：auth-dualpath-invest（只读）
- 日期：2026-12-25
- 工作区：`C:\Work\Projects\token-ledger-proxy`（8080 网关仓）；Basalt 8787 侧跨仓只读 `/c/Work/LLM/Basalt/runtime/basalt-v0.10.0-windows-x64/serve/`
- 方法纪律：全程只读，未改任何文件、未发任何 HTTP 请求、未启停任何进程。明文 key 值零回显；只报指纹（8 位 hex）、计数、键名、行号。册面只用 Python `json` 解析出指纹键集合与 label 计数，未打印值。
- 待复核前案：`.collab/evidence/AUTH-DIRECT-VS-FINGERPRINT-20261224.md`（auth-direct-invest）——本报告独立现读核实，结论大体吻合但有三处订正（见 §3/§4）。

## 结论一句话

**8080 网关只有一条鉴权判定：`sha256(raw)[:8]` 查 `auth_key_files` 指纹册（`gateway/keyauth.py::auth_ok_decide`）；不存在明文全量 key 直通腿。所谓「LLM 能通、MMD 不通」不是两条路，而是同一条指纹闸 + 册面不同步（`cb34e937` 已不在任何在册指纹册中，12-12 换窗记录在册后被后续册重写丢弃）叠加：直通腿在 8080 根本不存在（历史上有全量 `hmac.compare_digest` 比对腿，12-11 KEYSYM ②枝甲一次性切成指纹册并整删该腿，无兼容臂）；LLM 通路之所以「能用」是因为 LLM 客户端最终经 8080 时其 key 指纹在 `data/auth-keys.json` 在册（`514c6a7e`），而 8787 Basalt 引擎侧另有一条独立的全量 `hmac.compare_digest` 单 key 比对腿（`serve/handler.py:380-389`，内存 `shared.api_key`）——该腿只在直连 8787 时触发，经 8080 时被顶闸先行拦截。**

## 1. 入口 × 鉴权判定总表

| 入口 | 端口/路由 | 处理函数 file:line | 实际鉴权判定 |
|---|---|---|---|
| 8080 POST 全矩阵 | `POST *`（除 `_AUTH_ALLOW` 闭集） | `gateway/collector_proxy.py:2678` `do_POST`，顶闸 `:2689-2710` | **指纹查册**：`_basic_key_view`（Basic→x-api-key 视图）→ `_auth_ok` → `keyauth.auth_ok_decide`（`:271-288`）：`sha256(raw.encode(utf-8, surrogateescape))[:8] in key_ring(cfg)`。失败写 `rejects-<day>.jsonl` + 401 `_AUTH_401_BODY`（`collector_proxy.py:1500`）+ `WWW-Authenticate: Basic realm="gateway"` |
| 8080 GET 透传面 | `GET *` 兜底（本地只读面返回前） | `gateway/collector_proxy.py:2955` `do_GET`，顶闸 `:3011-3025` | **指纹查册**（同上 `_auth_ok`）；另有两类免 key 例外：`_AUTH_ALLOW` 闭集（`:1501-1503`：`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor*`、`/ext.js`、`/health`）与 `_PROBE_ALLOW_ROUTES`（`:1517-1518`：`/v1/status`、`/get_model_info`、`/metrics`、`/slots`、`/gateway/status`）**且** `client_ip ∈ probe_allow_ips`（`:1520-1535`，GET-only、fail-closed） |
| 8080 POST `/comfy/*`（MMD） | `POST /comfy/prompt` 等 19 路由 | 同 `do_POST` 顶闸 → `_gate_query`（`:2719`）→ `_gate_account` → handler 门进程内分发 | **与 LLM 完全同一顶闸**（顶闸在路由分流之前，`:2682-2690` 注释明示）。`/comfy/*` 不在 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 内 → 无 key 401。插件侧**零闸**（见下） |
| 8080 GET `/comfy/*`（MMD） | `GET /comfy/status` 等 | 同 `do_GET` 顶闸 → `_gate_query`（`:3092`） | **同上指纹查册**。`/comfy/status` 仅在 `_QRY_ROSTER_PREFIX`/名册（`:2169-2178`）做记账打标，**不**免 key |
| 插件进程内 `comfy_split` | 19 路由（`split_gateway.py:7511-7550`） | `gateway/plugins/comfy_split/split_gateway.py:7491-7493` `web.Application(middlewares=[profile_refresh_middleware, door_routing_middleware])` | **无鉴权**。`auth_key_middleware` 已于 TK-MAINT-KEYGATE-20261222-1（commit `559baaa`）整挂退役（`:5183-5188`、`:7551-7558` 注释在册；`_key_denial`/`_key_reject_row`/`_KEY_ATTR` 仅残壳，零挂点）。插件仅做指纹归因（`keyauth.py:140-155` `key_fp_from_headers`、`:7194-7205`），不拦 |
| 8787 Basalt 引擎 | `GET/POST *`（`serve/handler.py`） | `serve/handler.py:380-389` `_authorized()` | **全量 key 比对**：取 `Authorization: Bearer`（否则 `x-api-key`）→ `key_matches(given, shared.api_key)`（`serve/security.py:48-58`，`hmac.compare_digest` 双编码面）。`shared.api_key` 运行时内存，启动时 `--api-key-file` 读入（`serve/server.py:701-711`）。无 key 配置时 `_authorized` 恒 True（`:381-382`） |
| 插件 → 宿主 1101/2001/3001 | `POST /prompt` 等 | `split_gateway.py:1979-1987` `_post`/`_get` | **无鉴权头**：`Content-Type: application/json` 唯一头，零 Authorization。宿主 ComfyUI 本身无 key 闸（本仓无代码） |
| 8080 → 上游 8787 转发 | chat/透传 | `collector_proxy.py:2738-2747`、`:3106-3112` | 转发客户端原样 `Authorization`（若有）；无头时仅在 `upstream_key_env` 环境变量在岗时补 `Bearer <env>`（config 现行**无** `upstream_key_env` 键 → 该补发腿不触发） |
| 探针读面 | 内核 `_engine_fetch` | `collector_proxy.py:902-939` `_engine_key`/`_engine_fetch` | 消费侧凭证：环境变量 `upstream_key_env` 优先，否则读 `engine_metrics_key_file`（现行 `C:/Work/LLM/Basalt/api-key.txt`，42 B，fp `514c6a7e`）第一行；**只读探针面**，不参与闸判定（`:904-905` 注释） |
| `switch_proxy.py` health 探活 | `GET http://127.0.0.1:<PROXY_PORT>/health` | `gateway/switch_proxy.py:331-335` | 消费侧：`TOKEN_LEDGER_GATEWAY_KEY` 环境变量在岗时加 `Bearer`；无则裸发。`/health ∈ _AUTH_ALLOW` → 免 key，本腿凭证实为冗余 |

**grep 普查补充**：`gateway/**/*.py` 中 `Authorization`/`x-api-key`/`api-key`/`api_key`/`sha256`/`auth_ok`/`fingerprint`/`fp_of`/`key_ring`/`keybook` 命中面全部归入上表或归因腿（`key_identity`/`face_of`/`key_tag` 只做署名，不进闸判定：`keyauth.py:53-96`、`104-127`；`face_of` 注释 `:113-114` 明示「ATTRIBUTION ONLY」）。全仓 `passthrough`/`bypass`/`直通` 鉴权语义命中为零——`split_gateway.py:5186/7555` 的「直通」指插件进程内无 key 直通 handler（闸已收归内核），非鉴权旁路。

## 2. LLM 通路与 MMD 通路逐跳 trace

### 2.1 LLM 通路（WorkBuddy / Agent 客户端 → LLM）

```
Agent 客户端（请求头带完整 key）
  → POST http://<host>:8080/v1/chat/completions  （config.json: listen=0.0.0.0:8080, upstream=http://127.0.0.1:8787）
  → collector_proxy.do_POST (:2678)
      ① _basic_key_view (:1538-1571) —— 仅当 Authorization 是 Basic 时改写为 x-api-key 视图；Bearer/x-api-key 原样
      ② 顶闸 :2690：path ∉ _AUTH_ALLOW 且 not _auth_ok(authv, cfg) → 401
          _auth_ok → keyauth.auth_ok_decide (:271-288)：raw_key 取 Authorization 优先、x-api-key 次之 (:44) → sha256(raw)[:8] ∈ key_ring(cfg)？
          key_ring (:221-255) = auth_key_files 并集热读（mtime 守卫）= 现行唯一 data/auth-keys.json（9 枚指纹）
      ③ 通过后 :2738-2747 转发上游 8787，客户端 Authorization 原样透传
  → Basalt serve/handler._authorized (:380-389)：given 与内存 shared.api_key 全量 compare_digest
      （该腿只在直连 8787 时是第一道闸；经 8080 时顶闸已先行，8787 腿为第二道全量校验）
```

**比对的是指纹，不是全量 key**：8080 闸面是 `fp ∈ ring`；全量比对只存在于 8787 引擎侧。

**全量 key 存在哪里（结构级，不回显值）**：

- 8787 内存 `shared.api_key`，启动来源 `--api-key-file` → `C:/Work/LLM/Basalt/api-key.txt`（42 B，`api_key_from_file` 取首行，`serve/security.py:35-45`）。该文件指纹 `514c6a7e`，**在 `data/auth-keys.json` 在册**（label「机主」）——故同一枚 key 两道闸都过。
- 8080 侧**无任何全量 key 存储**：`auth_key_files` 唯一册为指纹平铺册；`config.json::key_labels` 为 4 枚指纹→label 归因表（`31acd3ee`/`514c6a7e`/`9eb6250d`/`b21d2552`）；`key_snapshot_token`（64 字符）为 NAS 快照拉取的订阅凭证（`_keydist_snapshot_fetch`，非鉴权凭证）。
- `engine_metrics_key_file` 指向的同一 `api-key.txt` 仅供探针读面（§1），非闸源。

**`cb34e937` 在 LLM 通路存储里是否存在？** 不存在（指纹级）：`data/auth-keys.json`（9 枚，grep -c = 0）、`config.json::key_labels`（4 枚）、`data/key-snapshot.json`（仅 `_usage` 载体，0 枚）、`data/comfy-split-leg/gateway_keys.json`（6 枚）四处均查无；8787 的 `api-key.txt` 指纹为 `514c6a7e` ≠ `cb34e937`。历史存续：12-12 换窗记录 `CHANGELOG.md:33` 册为 5 枚含 `cb34e937`（label「待命名-4」）；`archive/config-bak/` 四枚备份（`pre-fp-migration-20261214` 明文 4 枚 fp 集 `9eb6250d/31acd3ee/b21d2552/514c6a7e`；`pre-s2probe-20261215` 指纹 4 枚同集；`pre-stratafp-20261215` 指纹 5 枚 `2818a2b4/31acd3ee/514c6a7e/9eb6250d/b21d2552`）——**`cb34e937` 在所有现存备份中亦已缺席**，即该指纹在 12-12 入册后于后续册重写中被丢弃，无任何备份可还原（与先案「12-12 时在册」一致，但先案未核备份层）。

### 2.2 MMD 通路（Agent → 8080 `/comfy/*`）

```
Agent 客户端（请求头带完整 key，如 Bearer <key>）
  → POST http://<host>:8080/comfy/prompt（或 /comfy/admin/split-switch、/comfy/generate …）
  → collector_proxy.do_POST (:2678) —— 顶闸 :2690 在 _gate_query 分流之前
      ① _basic_key_view（同 LLM 通路）
      ② _auth_ok → auth_ok_decide：sha256(raw)[:8] ∈ key_ring(data/auth-keys.json)？
          —— 明文 key 与指纹 key 走同一判定：raw 先哈希再查集，头形制（Bearer/x-api-key/Basic）只影响取头，不影响判定
      ③ 失败 → 401 `_AUTH_401_BODY`（:1500）+ rejects 拒行（method/route/fp/ip）+ WWW-Authenticate Basic
      ④ 通过 → _gate_query (:2719) 命中 /comfy 门 → _gate_account 进程内分发插件 handler（:2350 _gate_dispatch）
  → split_gateway 插件 handler：零闸，直接执行（middlewares 仅 profile_refresh/door_routing）
  → 插件 _post/_get (:1979-1987) → 宿主 1101/2001/3001：零鉴权头
```

**判定失败返回什么**：401（非 403），body 为 `_AUTH_401_BODY`（`collector_proxy.py:1500`，字节钉死 NAS 契约）；`do_GET` 面同为 401（`:3023-3024`）。**无 `client_ip`/`NASGateway` UA 附加门**：`face_of`（`keyauth.py:104-127`，UA `NASGateway/` ∧ IP ∈ `key_snapshot_source_ips`）只喂 `key_identity` 署名，不进 `_auth_ok`/`auth_ok_decide`（`collector_proxy.py:3151-3153` 注释「auth ring functions AST zero-diff backlock」；`keyauth.py:66-70` 同述）。`client_ip` 仅用于 `probe_allow_ips` GET 免 key 例外与拒行审计。

**确认：明文 key 携带时是否也只做指纹查册？是。** 8080 无任何「头带完整 key 则跳过指纹校验」的分支：`auth_ok_decide` 的唯一判定式为 `fp in ring`（`keyauth.py:287-288`）；`_basic_key_view` 只是取头改写（`:1538-1571` 注释「never a second auth source」）；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 是按路径（+IP）免 key 的闭集，与头携带什么 key 无关。

## 3. 根因定谳

**MMD 接不通 = 「8080 无直通腿」与「指纹册与全量 key 存储不同步」两者叠加，但触发本次故障的直接原因是后者；前者是结构性缺失，决定了「补 key」只能走补指纹册这条路。**

证据链：

1. **无直通腿（结构性）**：`gateway/keyauth.py:271-288` 全函数只有 `fp in ring` 一条判定；`collector_proxy.py:2690`、`3012-3015` 两处顶闸唯一调用 `_auth_ok`；全仓 grep `passthrough|bypass|直通` 在鉴权判定面零命中（§1）。用户口述的「明文直通」在 8080 代码中**不存在**——明文 key 与指纹 key 在 8080 是同一条路的两种头形制，判定都收敛为指纹查集。
2. **册面不同步（本次触发）**：`cb34e937` 现查无于全部在册指纹册（§2.1 指纹级核查，含备份层）；而 8787 侧单 key `514c6a7e` 在册，故用 `514c6a7e` 的 LLM/MMD 均通，用 `cb34e937` 的双双 401——先案实测「split_switch POST 已 200」系用 `514c6a7e`，与本定谳一致。注意：**`cb34e937` 连 LLM 通路（8080 `/v1/*`）也过不去**，不是「LLM 能用、MMD 不通」——若用户此前以该 key 走 LLM 能通，必经直连 8787（绕过 8080 顶闸）或经旧进程内存缓存（12-14 换窗前明文册旧进程掩盖，`DECISIONS.md:638` 同型故障在册）。本席未发请求，无法实测该推论，只报代码层事实。
3. **插件侧不是原因**：`auth_key_middleware` 退役后插件零闸（§1）；先案「插件侧已整挂退役」核实属实。`data/comfy-split-leg/gateway_keys.json`（6 枚）现为无消费者的残册（`collector_proxy.py:1295-1297` 退役标注在册；`plugin_agg_key_file` 指向的 `.agg_key` 文件现行缺席）。
4. **快照册不救**：`data/key-snapshot.json` 现为 `{"_usage": "keys-snapshot-v1:n=0"}`（0 枚），且 `snapshot_labels` 只供 `key_identity` 间接面署名、**不进闸**（`keyauth.py:134-179`）；即便 NASGateway UA ∧ 源 IP 合取成立，`cb34e937` 也不在快照中。

## 4. 历史回归结论

| 时点/提交 | 变化 | 直通全量比对腿去向 |
|---|---|---|
| 12-08 `5fcd3ec`（OPS-1208-GWKEYAUTH P0 + KEYS-AS-DATA） | 册形 `{"keys":[{key,label}]}` 明文结构化；`_auth_ok_decide`（`1cc01e2^:collector_proxy.py:843-856`）= `any(hmac.compare_digest(raw_b, k.encode()) for k in ring["keys"])`——**全量逐枚恒时比对腿在场**，这是唯一「全量 key 比对」形态 | 在场 |
| 12-11 `1cc01e2`（OPS-1211-KEYSYM ②枝甲） | 册形一步切指纹平铺 `{"fp8":"label"}`，`auth_ok_decide` 改 `sha256(raw)[:8] in ring`，`compare_digest` 逐枚比对整删（`keyauth.py:17-18` 注释「恒时逐枚比对退场」）；搬家至 `gateway/keyauth.py` | **被删，无兼容臂**（提交信息明示「book form one-step switch」；`keyauth.py:14-22` 册面零变白纸只保 fp 律/总 catch/fail-closed 三律，不保全量比对） |
| 12-11 `34207c1`（OPS-1211-KEYPULL） | 增 `face_of` indirect/direct 署名分面 + NAS 快照拉取；提交信息钉死「auth ring functions AST zero-diff」——**指纹闸零动** | 不涉 |
| 12-12 换窗（CHANGELOG.md:33，机器面笔不入 git） | 册重写为 5 枚指纹含 `cb34e937`（待命名-4）+ `3cf17374`（算力池探测） | `cb34e937` 入册 |
| 12-14 `DECISIONS.md:638-639` | 旧进程明文册掩盖欠账一重启全拒；备份 `archive/config-bak/auth-keys.json.pre-fp-migration-20261214`（4 枚明文，**不含 `cb34e937`**）后滚为指纹册 4 枚 | `cb34e937` 随本次滚册丢失（备份层亦无） |
| 12-22 `559baaa`（TK-MAINT-KEYGATE-20261222-1） | 插件侧 `auth_key_middleware` 整挂退役 + 聚合腿 `_agg_plugin_ledger`/`_agg_credentials`（裸 key 供件面 `GATEWAY_RAW_KEYS`）整删；`/comfy/*` 鉴权收归内核顶闸（PRD 第 23 条整条改写） | 插件侧第二道全量/指纹闸退役，**非直通腿**；内核顶闸为唯一闸 |

**直通腿是否曾存在？** 8080 层面的「全量 key 比对」曾存在（12-08 至 12-11），但它从未是「双路径」之一：当时也只有单道 `_auth_ok_decide`，只是判定方式为逐枚全量比对，册为明文。12-11 一步切指纹后，任何客户端携带的完整 key 都先哈希再查集——**「带完整 key 直通」从未有独立代码路径**。8787 Basalt 的 `hmac.compare_digest` 单 key 腿（`serve/handler.py:380-389`）是引擎自带鉴权，与 8080 网关无关，始终只认一枚 key。算力池 NAS 侧的「指纹方式」在代码中对应的是 `face_of` indirect 署名面 + 快照拉取（归因），**不是鉴权分流**——NAS 流量过 8080 时同样走同一指纹顶闸（快照只署名不放行）。

**DECISIONS/docs 出处**：`docs/product-requirements.md:24`（指纹归人）、`:34`（key 闸 default-deny 指纹账本）、`:47`（第 23 条 `/comfy/*` 内核 key 闸统一鉴权，rev-TK-MAINT-KEYGATE-20261222-1）；`DECISIONS.md:638-639`（12-14 明文册掩盖欠账与指纹滚册）；`CHANGELOG.md:33`（12-12 五枚入册含 `cb34e937`）。`.collab/decisions/DECISIONS.md` 中「直通」字样未见鉴权语义条目（本席 grep `直通|双路径|算力池` 仅命中算力池探测 key `3cf17374` 与 NAS 转令语境）。

## 5. 若双路径缺失，缺失点精确落点

- **缺失点 1（8080 唯一闸）**：`gateway/collector_proxy.py:2690`（do_POST 顶闸）与 `:3012-3015`（do_GET 顶闸）——两处唯一调用 `_auth_ok`。任何「明文直通」兼容臂都必须在此两处（或其下游 `gateway/keyauth.py:271-288` `auth_ok_decide`）增设判定分支；现有代码无任何头形制/UA/IP 条件分支可复用。
- **缺失点 2（判定函数本体）**：`gateway/keyauth.py:271-288` `auth_ok_decide`——唯一判定式 `fp in ring`（`:287-288`）。若架构席裁定恢复全量比对腿，需在此或 `key_ring`（`:221-255`）增设全量 key 存储与比对面（现行册形只收 8-hex 指纹，`load_keybook` `:186-218` 对非指纹键一律跳过，`:212-214`）。
- **不缺失/无需动**：插件侧（`split_gateway.py:7491-7493` 零闸已收归内核）、8787 引擎侧（`serve/handler.py:380-389` 全量比对在场但只认一枚 key，且经 8080 时被顶闸先行）、`face_of` 署名面（`keyauth.py:104-127` 归因 only，动它不改变放行）。
- **册面动作面（非代码）**：`data/auth-keys.json`（`config.json::auth_key_files` 唯一路径，`key_ring` mtime 热读零重启）——`cb34e937` 写回须为指纹键 + 非空 label（否则 `load_keybook` 跳行，`:215-216`）；`data/key-snapshot.json` 现 0 枚且不进闸，补册无效。

## 自证

- 全程只读：未改任何文件（本证据件为唯一写出，落 `.collab/evidence/`）、未发任何 HTTP 请求（无 curl/无带 key 访问 8080/8787/1101/2001/3001）、未启停进程、未触 `config.json`。所有册面读取均以 Python `json` 解析后只输出指纹键集合、计数与 label；`api-key.txt` 只算 `sha256[:8]` 指纹归因，未输出内容。
- 明文 key 值：本报告零回显（指纹、计数、键名、行号除外）。
- 先案复核：`AUTH-DIRECT-VS-FINGERPRINT-20261224.md` 的「单源 `auth_ok_decide`、无 passthrough 分支、插件闸退役、两处顶闸行号」核实属实；订正三处：(a) 其称 `data/key-snapshot.json` 含 8 枚指纹，现读为 0 枚（`n=0` 载体）；(b) 其称「重跑路径最小动作＝补指纹」虽成立，但未核备份层——`cb34e937` 在全部 `archive/config-bak/` 备份中亦缺席，非「写回即可」需用户提供裸 key 重算指纹；(c) 其未区分 8787 引擎侧独立全量比对腿（`serve/handler.py:380-389`）与 8080 顶闸——LLM「能用」的另一解释是直连 8787 绕过 8080。

## 交付

- 证据件：`C:\Work\Projects\token-ledger-proxy\.collab\evidence\AUTH-DUALPATH-INVEST-20261225.md`（本文件）
- 本席只出事实与根因定谳，不设计修复、不开票、不改码；是否恢复双路径兼容属架构席后续职责。

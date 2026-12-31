# 鉴权定谳：直通 key vs 指纹 key（只读证据报告）

- 调查席：auth-direct-invest（只读调查，零改动、零重启、零进程操作、零提交；本文件为唯一可写产物）
- 仓根：`C:\Work\Projects\token-ledger-proxy`
- 输入事实（主理人给定，不回显明文）：指纹 `cb34e937`；实跑事实＝`POST /comfy/admin/split-switch` 与 `POST /comfy/prompt` 均 401 `missing or wrong API key`；`data/rejects-2026-12-24.jsonl` 有该指纹拒行。
- 检索面：`gateway/**/*.py`（32 件）逐一 grep 鉴权字面（`_auth_ok`/`auth_ok`/`raw_key`/`key_ring`/`401`/`passthrough`/`bypass`/`直通`/`keyless` 等）；`data/auth-keys.json`、`data/comfy-split-leg/gateway_keys.json`、`data/key-snapshot.json`、`config.json` 结构盘点（只报键名/条目数/值形态，**不打印任何值**）；指纹 `cb34e937` 全仓 grep（排除 `.git`，含代码/config/data/`.collab`/`CHANGELOG.md`）。

## §一 结论

1. **「两条路」在代码里不存在。** 全网关只有**一条**鉴权决策链：`gateway/keyauth.py::auth_ok_decide` —— 取 `Authorization`/`x-api-key` 头 → `sha256(raw 字节)[:8]` 算 8 位 hex 指纹 → 查 `auth_key_files` 指纹册并集（`key_ring`）是否在册。无 `passthrough/direct/bypass/直通` 鉴权分支，无全量 key 比对路，无「直通 key」存放面。插件侧 `auth_key_middleware` 已整挂退役（TK-MAINT-KEYGATE-20261222-1），`gateway/plugins/comfy_split/split_gateway.py` 现无任何 key 校验。**指纹册是唯一鉴权真源**（证据见 §二/§三）。
2. **401 代码级原因＝指纹不在册（缺位），不是「直通路不覆盖 /comfy」。** 现读三册均查无 `cb34e937`：`data/auth-keys.json`（9 枚指纹＋`_usage`）、`data/comfy-split-leg/gateway_keys.json`（6 枚＋`_usage`）、`data/key-snapshot.json`（8 枚＋`_usage`）、`config.json::key_labels`（4 枚键）——四处均无此指纹。`do_POST` 顶闸（`collector_proxy.py:2690`）对 `/comfy/*`（不在 `_AUTH_ALLOW` 内）先算指纹再查集，查无即 401。历史册上该指纹曾在册（12-12 换窗记录 `CHANGELOG.md:33`，当时 5 枚含 `cb34e937`），现读已不在——本次 401 与此一致。拒行实证：`data/rejects-2026-12-24.jsonl:55-56` 两行，`POST`、route 分别为 `/comfy/admin/split-switch` 与 `/comfy/prompt`、`fp=cb34e937`、ip `127.0.0.1`、20:51:25。
3. **重跑路径：无可用直通路可走。** 让这枚 key 能过 `/comfy/*` 的最小册面动作＝把指纹 `cb34e937` 写回 `data/auth-keys.json`（即 `config.json::auth_key_files` 唯一在册路径），写**指纹**（非全量 key；册形制不收全量 key——`load_keybook` 只收 8 位小写 hex 键＋非空 label，`gateway/keyauth.py:212-216`），label 取非空值（否则行被跳过）。`key_ring` 按 mtime 热读（`gateway/keyauth.py:236`），**无需重启**。若改走 NAS 指纹路，须同时满足 NASGateway UA ∧ `key_snapshot_source_ips` IP 合取，且快照册本身亦查无该指纹——同等需补册。另注：`/comfy/*` 插件侧已零闸，唯一闸即内核顶闸，补册后直通语义自动成立（无第二闸）。**本报告只给动作面，未做任何写入。**

## §二 鉴权决策点全图

唯一决策链：`collector_proxy.py` 别名绑定 `gateway/keyauth.py` → 两处顶闸调用。`_AUTH_401_BODY`（`collector_proxy.py:1500`）字节常量 `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`，两处 401 均附 `WWW-Authenticate: Basic realm="gateway"`。

| # | 文件:行号 | 决策点 / 符号 | 校验什么 | 覆盖路由 | 失败返回 |
|---|---|---|---|---|---|
| 1 | `gateway/keyauth.py:39-50` | `raw_key(headers)` | 头提取单源：`Authorization` 优先、次 `x-api-key`；剥 `bearer ` 前缀（大小写不敏感） | 全部闸口的输入面 | 无头/空 → `""` → 闸口判拒 |
| 2 | `gateway/keyauth.py:186-218` | `load_keybook(path)` | 册形制校验：顶层 dict；键须 8 位小写 hex 指纹＋值非空 label；`_usage` 载体行跳过；全量 key 形制键自动跳过 | 每个 `auth_key_files` 条目 | 读不进/非 dict → `None`（该册贡献 0）；脏行跳过不抛 |
| 3 | `gateway/keyauth.py:221-255` | `key_ring(cfg)` | 并集 `auth_key_files` 全部指纹册（后册同指纹覆盖）；mtime+size 守卫热读缓存 | 全部闸口的查集真源 | 无可读册 → `None`；册在但无可用指纹 → `{}`；两者皆判拒（fail-closed） |
| 4 | `gateway/keyauth.py:271-288` | `auth_ok_decide(headers, cfg)` | `sha256(raw.encode(utf-8, surrogateescape))[:8]` 与 `key_ring` 查集成员判定 | 全部闸口 | 环空/无 raw/指纹不在集 → `False` |
| 5 | `gateway/keyauth.py:258-268` | `auth_ok(headers, cfg)` | `auth_ok_decide` 的 fail-closed 包装 | 全部闸口 | 任何异常 → `False`（绝不抛到连接层） |
| 6 | `gateway/collector_proxy.py:1538-1571` | `_basic_key_view(headers)` | 仅头重写（非第二鉴权源）：`Authorization: Basic <b64>` 解码取密码字段（空则取用户字段），生成 `x-api-key` 视图喂同一决策链 | POST/GET 顶闸前 | 非可解码 Basic → 原头视图不变 |
| 7 | `gateway/collector_proxy.py:1501-1503` | `_AUTH_ALLOW`（闭集，代码钉死） | 路径豁免清单（**非 key 校验**）：`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor`、`/monitor.js`、`/monitor.css`、`/monitor-sprite.svg`、`/ext.js`、`/health` | POST/GET 顶闸豁免 | 在内 → 不走 `_auth_ok`（含 POST） |
| 8 | `gateway/collector_proxy.py:1517-1535` | `_PROBE_ALLOW_ROUTES` + `_probe_ip_ok(cfg_path, ip)` | GET-only IP 白名单豁免：`/v1/status`、`/get_model_info`、`/metrics`、`/slots`、`/gateway/status` ∧ `config::probe_allow_ips` 精确 IP 匹配（热读，fail-closed） | GET 顶闸豁免（POST 永不豁免） | 不在路由集或 IP 不在表 → 走 `_auth_ok` |
| 9 | `gateway/collector_proxy.py:2689-2710` | `do_POST` 顶闸（`:2690`） | `path not in _AUTH_ALLOW and not _auth_ok(authv, cfg)` → 拒；路由分流（门分发/`_pass_post`/LLM）全部在其后 | **全部 POST**：`/v1/*`、`/comfy/*`（含 `/comfy/prompt`、`/comfy/admin/split-switch`）、`/ledger-*`、任意 POST | 401 `_AUTH_401_BODY`＋`WWW-Authenticate`；写 `rejects-<日>.jsonl` 一行（`auth_reject:true`，含 fp） |
| 10 | `gateway/collector_proxy.py:3011-3025` | `do_GET` 顶闸（`:3012-3015`） | `gpath not in _AUTH_ALLOW and not (probe 路由 ∧ probe IP) and not _auth_ok(authv, cfg)` → 拒 | **全部 GET 透传面**：`/v1/*`、`/comfy/*`（GET）、`/ledger-recent`、`/ledger-rejects`、`/ledger-metering`、`/gateway/status`、上游透传 GET | 401 `_AUTH_401_BODY`＋`WWW-Authenticate`；写拒行 |
| 11 | `gateway/collector_proxy.py:2958-2994` | `do_GET` 本地路由前置返回 | `/capabilities`、`/v1/capabilities` 本地应答、监控页 `_monitor_ext.answer`（`/monitor`、`/ext.json` 等）**在顶闸之前**直接返回（`_AUTH_ALLOW` 双覆盖） | 上述本地路由 | 200 直出（无 key 校验）；其余 GET 落入 #10 |
| 12 | `gateway/collector_proxy.py:53-100` 别名段 | `_raw_key/_key_identity/_key_ring/_auth_ok/_auth_ok_decide` 绑定 | 零改名绑定至 `gateway/keyauth.py`（搬家真源，见 keyauth.py:4-12） | — | — |
| 13 | `gateway/keyauth.py:53-96,104-127,134-179` | `key_identity` / `face_of` / `snapshot_labels` | **归因面，非闸**：标签来源（直面取键环/`key_labels`；间接面 NASGateway/ UA ∧ `key_snapshot_source_ips` IP 合取取快照册，否则 `NASGW`）。`auth_ok`/`key_ring` 不读 `face_of`/快照 | 401 拒行与记账行的标签/指纹填充（`:2691`/`:3016`/`:2287`） | 异常降级 `("none","none")`；间接面永不影响放行/拒绝 |
| 14 | `gateway/plugins/comfy_split/split_gateway.py:4945,4960-4996` | `_keyauth` 导入、`_KEY_ATTR`、`_key_denial`、`_key_reject_row` | **残壳缓拆，零调用**：`auth_key_middleware` 整挂退役（`TK-MAINT-KEYGATE-20261222-1`，`:4991-4996`）；`app` middlewares 现仅 `[profile_refresh_middleware, door_routing_middleware]`（`:7007-7009`）。`_key_denial`/`_key_reject_row`/`_KEY_ATTR` 函数定义在位但 grep 全仓（`gateway/**`）零调用点；`_KEY_ATTR` 消费点（`:868`/`:4690`/`:6920`）只读 `getattr(request, _KEY_ATTR, None)` → 恒 `None`（缺位不猜） | 插件进程内 `handle_request` 全路由（`/comfy/*`） | 无闸：无 key 调用直通 handler 或路由错误（无 401 出口） |
| 15 | `gateway/plugins/comfy_split/keyauth.py:60-175` | `keys_path`/`keys_shape_ok`/`keys_load`/`key_fp_from_headers`/`fp_of` | 插件自持指纹册读写三件套（`.work/gateway_keys.json` 自定位） | **零活消费者**：`split_gateway.py` 仅 `import keyauth as _keyauth`（`:4945`）与 `--fp` 工具腿（`:7472`）；`keys_load`/`keys_path`/`key_fp_from_headers` 在 `gateway/**` 内无调用点 | — |
| 16 | `gateway/plugin_bootstrap.py:162-184` | keyauth 遮蔽白纸 | 仅模块名遮蔽：插件运行时 `import keyauth` 须命中插件自持件；内核侧已绑引用不受影响 | 装载期 | — |
| 17 | `gateway/keys_pull.py:77-251`、`gateway/collector_proxy.py:3157-3240` | 快照拉取腿 | 拉 `key_snapshot_url`（`X-Subscribe-Token`）至 `key_snapshot_file`；落点 ∈ `auth_key_files` 拒读拒拉（负锁）；`key_snapshot_url` 为空整腿停用 | 归因面快照维护（非闸） | 拉取失败退避；遮蔽 → 拒拉一行归因 |
| 18 | `gateway/switch_proxy.py:333-336`、`gateway/plugins/llm_probe.py:95-119`、`gateway/collector_proxy.py:904-906,2740,3108` | 上游/探测供 key 面 | **消费者侧凭据**，非网关鉴权源：`env TOKEN_LEDGER_GATEWAY_KEY`（switch_proxy 自检 `/health`）；`upstream_key_env`（透传给上游时客户端未带头时补 `Authorization`）；`engine_metrics_key_file`（llm_probe 读上游引擎状态端点） | 仅各自主动请求 | 缺位 → 无 key 请求（不影响网关入站闸） |

**全图结论**：`gateway/**/*.py` 中产生 401 的只有 `collector_proxy.py` 两处顶闸（#9/#10），决策单源为 `keyauth.py:271-288`。除此之外：`gate_registry.py` 无任何鉴权（仅门键注册/路由）；`ledger_watchdog.py` 的 `bypass` 字面均为 HTTP 代理旁路/心跳静音，与 key 鉴权无关；`env_profile.py` 的 `fingerprint` 为机器指纹（CPU/RAM/GPU 摘要），与 key 指纹无关。

## §三 册结构盘点（只报形态，值遮蔽）

### 3.1 `data/auth-keys.json`（`config.json::auth_key_files` 唯一条目）
- 顶层 dict，共 10 键：**9 枚 8-hex 指纹键**（值＝非空 label 字符串）＋ 1 枚 `_usage` 载体行（字符串说明）。
- 形态：纯指纹册（`fp8 → label`），无全量 key 键、无 `sk-` 形制键。
- `cb34e937`：**不在册**。

### 3.2 `data/comfy-split-leg/gateway_keys.json`（插件自持册，`plugins/comfy_split/keyauth.py:64` 自定位 `.work/gateway_keys.json` 形制；本仓数据面文件）
- 顶层 dict，共 7 键：**6 枚 8-hex 指纹键**（值＝非空 label 字符串）＋ 1 枚 `_usage` 载体行。
- 形态：纯指纹册，与 `data/auth-keys.json` 同形；现为退役标注面（`collector_proxy.py:1295-1297` 注：插件册退役标注＝数据面登记，删除与否候用户）。
- `cb34e937`：**不在册**。

### 3.3 `config.json` auth/key 相关键（键名＋形态）
| 键 | 形态 |
|---|---|
| `auth_key_files` | list(1)，元素为相对路径字符串（指向 `data/auth-keys.json`） |
| `key_labels` | dict(4)，键为 4 枚 8-hex 指纹（仅归因标签覆盖，非闸） |
| `probe_allow_ips` | list(1)，元素为 IPv4 字符串（`192.168.31.230`） |
| `key_snapshot_url` | 非空字符串（快照端点 URL，46 字符） |
| `key_snapshot_source_ips` | list(1)，元素为 IPv4 字符串（`192.168.31.230`） |
| `key_snapshot_file` | 字符串路径（`data/key-snapshot.json`） |
| `key_snapshot_token` | 64 位 hex 串（订阅 token，归因拉取腿专用） |
| `key_snapshot_pull_interval_s` | 整数 |
| `plugin_agg_key_file` | 字符串路径（`data/comfy-split-leg/.agg_key`）——**该文件现读缺位**（`ls` 报 No such file；其消费者 `_agg_credentials` 已整删，`collector_proxy.py:1289-1297`） |
| `engine_metrics_key_file` | 字符串路径（上游引擎 key 文件，探针消费者） |
| `upstream_key_env` | 字符串（环境变量名，非值） |

### 3.4 其它册面
- `data/key-snapshot.json`：顶层 dict 共 9 键＝**8 枚 8-hex 指纹**（值＝非空 label）＋ `_usage`。`cb34e937`：**不在册**。仅归因标签面，`snapshot_labels` 供 `key_identity` 间接面署名，**不进闸**（`keyauth.py:134-179`）。
- `gateway/keybook_tool.py`：维护工具，裸 key 经 stdin/`env KEYBOOK_RAW_KEY` 收 → `keyauth.fp_of` 单源算指纹入册；`auth` 面写 `auth_key_files[0]`，`agg` 面写 `plugin_agg_key_file`。**工具面，非闸面**。

### 3.5 指纹 `cb34e937` 全仓 grep 命中（排除 `.git`）
命中只报文件:行号（指纹串本身，非明文）：
- `CHANGELOG.md:33` —— 12-12 换窗记录：当时的 `data/auth-keys.json` 5 枚含 `cb34e937`（当时 label 候命名/退役）；**现读册已无此枚**（见 §3.1）。
- `.collab/drafts/INTK-IN-20261211-KEYDIST-SUPPLY.md:28`、`.collab/drafts/OPS-1211-SWITCH-WINDOW-RUNBOOK.md:10,33`、`.collab/tickets/drafts/OPS-1211-KEYPULL.md:125` —— 历史票面/运行册：该指纹曾在册、label None 候命名或退役。
- `.collab/outbox/EXT-20261211-FPGATEREG-RECEIPT.md:11` —— 当时准入环五枚含 `cb34e937`。
- `data/rejects-2026-12-24.jsonl:55-56` —— 本次实跑 401 拒行（`POST /comfy/admin/split-switch`、`/comfy/prompt`，`fp=cb34e937`）。
- 代码/config/data 其它文件：**零命中**。无任何代码或现行册以此指纹为凭据。

## §四 401 归因与未覆盖面

### 4.1 归因（定谳）
链路：`POST /comfy/prompt`（或 `/comfy/admin/split-switch`）→ `do_POST` 顶闸 `:2690` → `_basic_key_view`（无 Basic 时原样）→ `_auth_ok` → `auth_ok_decide`：`sha256(raw)[:8] = cb34e937` → `key_ring`（读 `data/auth-keys.json`，热读 mtime）→ **该指纹不在集** → `False` → 401 `_AUTH_401_BODY` + 拒行。**代码级原因＝指纹缺位**。排除项：
- 不是「直通路不覆盖 /comfy」：无直通路概念存在（§二检索面全仓 grep `passthrough/bypass/直通` 在鉴权面零命中；`passthrough` 仅指 LLM 响应透传、整图提交兜底，与鉴权无关）。
- 不是「插件侧第二闸拦截」：插件 `auth_key_middleware` 已退役，`/comfy/*` 唯一闸即内核顶闸。
- 不是「`/comfy` 在豁免外但应豁免」：`/comfy/*` 不在 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 内，设计即需 key。
- 不是头形制问题：拒行 `fp=cb34e937` 已证明头被正确提取并算出指纹（实跑席只读核对所得）；头形制若错，拒行 fp 会为 `none` 或他值。

### 4.2 未覆盖面 / 未定谳
1. **历史在册原因未定谳**：该指纹何时、由谁从 `data/auth-keys.json` 移除（或换窗重写时漏带），本报告只读 grep 未见删除动作记录——`auth-keys.json` 的 `.bak-*` 两份（12-19、12-20）未在本轮逐值核对（避免不必要地触碰册体；如需定谳须由主理人指定备份册比对口径）。**结论只定「现读不在册」，不定「为何不在册」。**
2. **插件自持册 `data/comfy-split-leg/gateway_keys.json` 是否仍被任何活进程读取**：代码面已证 `gateway/**` 内 `keys_load` 零调用点，但运行态进程（独立启动的 split_gateway main 形制）未做进程级核查（只读约束不允许进程操作）——若有独立插件进程在跑，其闸面行为不在本报告覆盖内。`collector_proxy.py:1295-1297` 已注该册退役标注候用户处置。
3. **快照册 `data/key-snapshot.json` 是否由 NAS 侧定期推送补入**：拉取腿 `key_snapshot_url` 非空（§3.3），但本报告未核拉取日志/时间戳；即使补入快照，也只影响归因标签，**不影响闸**（快照不进 `key_ring`）。
4. **`plugin_agg_key_file` 指向的 `.agg_key` 缺位的影响面**：其消费者已整删，代码面零影响；运行态是否还有外部消费者未查（未见代码引用）。
5. **本轮未做任何请求验证**：按任务约束零带 key 请求；重跑路径（§一.3）以代码现读为据，未实测补册后 200。

## §五 检索面清单（可复核）
- 鉴权字面 grep：`gateway/**`（`_auth_ok|auth_ok|raw_key|key_ring|fingerprint|passthrough|bypass|直通|API key|Authorization|api[_-]?key`）、`auth|401|key`（`split_gateway.py`、`plugin_bootstrap.py`、`gate_registry.py`、`llm_probe.py`）、`auth_key_middleware|def handle_request|_key_denial|keys_load|middlewares`（`split_gateway.py`）。
- 册结构：Python 只读盘点（键名/条目数/值形态分类，不打印值）；`cb34e937` 全仓 grep 排除 `.git`（含 `.collab`/`CHANGELOG.md`/`data`）。
- 拒行核对：`data/rejects-2026-12-24.jsonl` 按 `fp==cb34e937` 过滤，只读 `route/method/key/ip/ts` 字段。

*本报告未修改任何文件、未重启/操作任何进程、未提交、未接收或使用任何 key 明文。*

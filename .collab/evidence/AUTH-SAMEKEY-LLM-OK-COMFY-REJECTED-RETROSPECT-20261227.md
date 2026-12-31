# 复盘：同一把 key，LLM 通、ComfyUI 当时被拒——根因定谳

- 复盘席：auth-samekey-retrospect（只读调查，零改代码、零进程操作、零 HTTP 提交、零重启）
- 日期：2026-12-27
- 工作区：`C:\Work\Projects\token-ledger-proxy`
- 凭据纪律：全程零明文 key 回显/写入；只报指纹（`sha256(raw)[:8]`）、行号、提交 hash、mtime。未读 Basalt 明文 txt，未用 `git credential fill`。

## 首行结论

当时 ComfyUI 被拒的真正原因 = **8080 内核顶闸的指纹腿查 `data/auth-keys.json` 未命中（`collector_proxy.py:2690` do_POST 顶闸 → `keyauth.py:384-413` `auth_ok_decide` 唯一判定 `fp in ring`），且当时不存在第二条直通腿**：直通腿代码 `8c3b90d` 直至 12-25 12:27 才入链、直通册与 `config.json` 挂载直至 12-25 13:06 才启用、8080 旧进程 09:25 启动未装载新代码——12-25 上午的任何提交都不可能走直通腿；现在双腿（指纹腿先、直通腿后，任一命中放行）已闭合：`keyauth.py:407-413` + `config.json:113-115` 挂载 `direct_key_files` + `data/direct-keys.json`（13:06 落盘）+ 8080 于 13:06:45 重启装载，同一把 key 经 LLM 路径（`/v1/*`）与 ComfyUI 路径（`/comfy/*`）走的是**同一道顶闸**，两腿任一命中即放行。

**127.0.0.1 不豁免**：`127.0.0.1` 不是鉴权豁免 IP；`_PROBE_ALLOW_ROUTES`（`collector_proxy.py:1517-1518`）只对 GET 五条只读状态路由且 `client_ip ∈ probe_allow_ips`（现行 `config.json:117-119` 仅 `192.168.31.230`）免 key——`127.0.0.1` 不在该表，`/v1/chat/completions`、`/comfy/*`、`/ledger-*` 全部仍需过顶闸。

**主理人调 LLM 的真实路径 = 经 8080 顶闸转发 8787**：`config.json:6-7` `listen=0.0.0.0:8080`、`upstream=http://127.0.0.1:8787`；`do_POST` 顶闸（`:2690`）在路由分流之前，`_pass_post`（`:2598-2603`）与 chat 腿（`:2738-2747`）均经 `urlopen(upstream + self.path)` 转发，客户端 `Authorization` 原样透传。故主理人 LLM 能通 = 顶闸对该 key 放行（指纹在册），非绕过；8787 引擎侧另有全量 `hmac.compare_digest` 单 key 腿（`AUTH-DUALPATH-INVEST-20261225.md:22`），只在直连 8787 时是第一道闸，经 8080 时顶闸先行。

## 一、时间线：当时直通腿/直通册是否已存在

| 时点 | 事实 | 锚点 |
|---|---|---|
| 12-14 11:35 | DUALPATH-AUTH 裁定落账：两路并存（指纹路径归 NAS / 上游 key 直连路径保留兼容） | `git show ef20b16`（`.collab/decisions/DECISIONS.md` +11 行） |
| 12-22 11:51 | 插件侧 `auth_key_middleware` 整挂退役，`/comfy/*` 鉴权收归内核顶闸 | `git show 559baaa`（`TK-MAINT-KEYGATE-20261222-1`） |
| 12-24 20:51:25 | 实测拒行：指纹 `cb34e937`，`POST /comfy/admin/split-switch` 与 `POST /comfy/prompt` 均 401，ip `127.0.0.1` | `data/rejects-2026-12-24.jsonl:55-56` |
| 12-25 09:25:07 | 8080 旧 PID 59456 启动（早于直通腿入链） | `AUTH-DIRECTLEG-ENABLE-20261225.md:14` |
| 12-25 12:27:12 | 直通腿代码入链（`keyauth` 双路并存） | `git show 8c3b90d`（4 文件，+571 行） |
| 12-25 13:06:34 | `data/direct-keys.json` 落盘（491 B，4 枚 key + `_usage`） | `stat` mtime |
| 12-25 13:06:36 | `config.json` 挂 `direct_key_files`（`:113-115`） | `stat` mtime + `config.json:113-115` |
| 12-25 13:06:45 | 8080 新 PID 43816 重启装载 | `AUTH-DIRECTLEG-ENABLE-20261225.md:46` |

**定谳**：12-25 上午（09:25–12:27）8080 跑的是旧代码：`auth_ok_decide` 只有指纹腿；`data/direct-keys.json` 与 `config.json` 挂载均不存在（`AUTH-DIRECTLEG-ENABLE-20261225.md:12-13` 前置复核 Grep 无 `direct_key_files`、直通册不存在）。上午的 ComfyUI 提交不可能命中直通腿——直通腿当时**既无代码、无册、无挂载、无进程装载**，四缺其四。

## 二、两道闸现状与历史：插件侧第二闸已退役

- 现行 `gateway/plugins/comfy_split/split_gateway.py`：`auth_key_middleware` 函数定义与 middlewares 挂点**零在位**。现读残留仅注释与缓拆残壳：`:5430-5435` rev-KEYGATE 退役登记；`:7654-7661` app 装配处退役登记（“函数定义与 middlewares 挂点零在位”）；`:5354`、`:5381`、`:7154` 均为历史注释引用。`_key_denial`/`_key_reject_row`/`_KEY_ATTR` 仅残壳缓拆登记级，零调用点（`AUTH-DIRECT-VS-FINGERPRINT-20261224.md:33`）。
- `559baaa`（12-22）已退役该闸：提交信息明示“插件侧 `auth_key_middleware` 整挂退役＋聚合腿进程内免 key 直调（`_agg_plugin_ledger`/`_agg_credentials` 退役）”，`/comfy/*` 全矩阵鉴权归内核 key 闸统一承载。
- **结论**：12-25 上午 ComfyUI 提交经 8080 时，**只有一道闸**——内核顶闸（`collector_proxy.py:2690`）。不存在 agg `.agg_key` 形制的第二道独立 key 闸；`plugin_agg_key_file` 指向的 `data/comfy-split-leg/.agg_key` 现行缺位（`AUTH-DIRECT-VS-FINGERPRINT-20261224.md:64`），其消费者已整删。用户“理论上天然已支持”的直觉在**分段本身**成立（插件零闸、宿主 1101/2001/3001 零鉴权头：`AUTH-DUALPATH-INVEST-20261225.md:23`），但**鉴权耦合点在顶闸**——顶闸在路由分流之前统一拦截 LLM 与 ComfyUI 两条腿（`collector_proxy.py:2682-2685` 注释“顶闸 BEFORE any routing split … single gate covers every POST branch”）。

## 三、“当时被拒”是否属实、拒在哪一层

**属实，拒在顶闸指纹腿，未命中。证据分两笔：**

1. **12-24 20:51:25 两行拒行（`cb34e937`）**：`data/rejects-2026-12-24.jsonl:55-56`，`POST /comfy/admin/split-switch` 与 `POST /comfy/prompt`，`fp=cb34e937`、`ip=127.0.0.1`、`error=401`。指纹已正确算出（非 `none`）→ 头提取无误（`AUTH-DIRECT-VS-FINGERPRINT-20261224.md:87`）；四册（`data/auth-keys.json` 9 枚、`data/comfy-split-leg/gateway_keys.json` 6 枚、`data/key-snapshot.json` 8 枚、`config.json::key_labels` 4 枚）均查无该指纹（`AUTH-DIRECT-VS-FINGERPRINT-20261224.md:43-70`）。该指纹 12-12 换窗曾在册（`CHANGELOG.md:33`），12-14 滚册后丢失（`AUTH-DUALPATH-INVEST-20261225.md:95`）。→ **指纹腿未命中**，不是直通路不覆盖（当时无直通路）、不是插件第二闸（已退役）、不是头形制错误（fp 已算出）。
2. **12-25 上午窗口**：`data/rejects-2026-12-25.jsonl` 09:00–12:06 拒行仅：`registry-sync` 探活类（08:37/09:27，fp `none`/`1d0bf146`）、`192.168.31.230` 的 `/v1/models`（fp `b0dd1e95`）与 `/v1/chat/completions/control`（fp `none`）。**无 `/comfy/prompt` 拒行**，`514c6a7e` 在 12-25 全日拒行中计数为 0（grep -c = 0），而 `gate-events-2026-12-25.jsonl` 中 `514c6a7e` 放行（admitted）3808 次。故 12-25 上午以机主 key（`514c6a7e`，指纹册在册）提交 ComfyUI 时顶闸**应当放行**——若当时主理人说“网关拒绝执行 ComfyUI 流程测试”，该笔拒绝的拒行证据**未在 12-25 rejects 册中留存**（未证：当时具体是哪把 key、哪一路由、是否经 8080 还是直连宿主）。

   注：`MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md:5,24` 以指纹 `514c6a7e` 经 8080 `POST /comfy/prompt` 唯一提交获 HTTP 200（12:55:24 前后，prompt_id `376ab25f3b6c46fe9386fabbcda3397c`）——与“514c6a7e 顶闸放行”一致；同件 `:26` 记载网关 history 轮询**未带 key**时 401（`data/rejects-2026-12-25.jsonl:13-20`，`/comfy/history/<id>` fp `none`，12:55:28 起 10 秒一轮），属无头轮询而非带 key 提交被拒。

**三者只能有一**：已证拒绝层级 = **顶闸指纹未命中**（12-24 `cb34e937` 两行）。插件第二闸拒绝：已证不存在（退役）。凭据取用方式错误（误用 `x-api-key` 头等）：已证排除——`raw_key`（`keyauth.py:51-62`）`Authorization` 优先、`x-api-key` 次之，两者均收敛同一指纹判定；12-24 拒行 fp 已算出，头提取正确。**未证项**：12-25 上午“ComfyUI 流程测试被拒”那一笔的当事 key 与路由（见 §六）。

## 四、现在是否已天然兼容（代码级闭环）

现行 `gateway/keyauth.py:384-413` `auth_ok_decide` 双路判定顺序：

1. `raw_key(headers)`（`:51-62`）：`Authorization` 优先（剥 `bearer ` 前缀，大小写不敏感），次 `x-api-key`；无头/空 → `False`。
2. **指纹腿先**（`:407-409`）：`fp = sha256(raw.encode(utf-8, surrogateescape)).hexdigest()[:8]`；`ring and fp in ring` → `True`（`key_ring` 热读 `auth_key_files`，现行 `config.json:110-112` 唯一 `data/auth-keys.json`，9 枚指纹含 `514c6a7e`）。
3. **直通腿后**（`:410-413`）：`_direct_key_hit(raw, cfg)`（`:354-368`）逐枚 `hmac.compare_digest` 全比不短路（OR 累积、零 `return`/`break`），命中 `data/direct-keys.json`（`config.json:113-115` `direct_key_files` 挂载，13:06 落盘，4 枚 key + `_usage`）→ `True`；异常 → 直通腿拒、指纹腿判定保留。
4. 任一命中即放行；两腿皆未命中 → `False` → 顶闸 401。

**闭环论证**：同一把 key（指纹 `514c6a7e`）现同时在两册——指纹册 `data/auth-keys.json` 在册（`:6`）与直通册 `data/direct-keys.json` 在册（fp8 `514c6a7e`，label 机主）；LLM 路径（`POST /v1/chat/completions`）与 ComfyUI 路径（`POST /comfy/*`）共用同一顶闸（`do_POST` `:2690` 在路由分流前，`do_GET` `:3012-3015` 同理），判定函数单源 `auth_ok_decide`。故同一 key 经两路径均过指纹腿（直通腿为冗余第二命中面）。12-25 13:06 启用实测：`/comfy/ports` 带 `Authorization: Bearer <key>` 四枚（`514c6a7e`/`9eb6250d`/`31acd3ee`/`b21d2552`）均 200、无头对照 401（`AUTH-DIRECTLEG-ENABLE-20261225.md:49-58`）。

## 五、127.0.0.1 与 key 校验链路（补查项）

### 5.1 127.0.0.1 是否豁免：否

- `client_ip(handler)`（`collector_proxy.py:304-308`）只取 `handler.client_address[0]` 并归一 `::ffff:` 前缀——**仅作审计/署名/探活白名单输入，不作鉴权豁免**。顶闸两处（`:2690` POST、`:3012-3015` GET）对 `127.0.0.1` 与外网 IP 同等调用 `_auth_ok`。
- `_AUTH_ALLOW`（`:1501-1503`）：代码钉死闭集 8 条——`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor`、`/monitor.js`、`/monitor.css`、`/monitor-sprite.svg`、`/ext.js`、`/health`。**按路径豁免，与来源 IP 无关**；`/v1/chat/completions`、`/comfy/*`、`/ledger-*` 不在内。
- `_PROBE_ALLOW_ROUTES`（`:1517-1518`）：`/v1/status`、`/get_model_info`、`/metrics`、`/slots`、`/gateway/status`——**GET-only 且需 `client_ip ∈ probe_allow_ips`**（`_probe_ip_ok` `:1520-1535`，精确字符串匹配、fail-closed 热读）。现行 `config.json:117-119` `probe_allow_ips` 仅 `["192.168.31.230"]`，**`127.0.0.1` 不在表内**。这是“来源白名单 ∧ 路由闭集”合取，不是“按 IP 全放行”。
- 实证：`data/rejects-2026-12-25.jsonl:13-20` ip `127.0.0.1` 的 `/comfy/history/<id>` 无头请求连发 401；`data/rejects-2026-12-24.jsonl:55-56` ip `127.0.0.1` 的 `cb34e937` 提交 401。**127.0.0.1 请求与 LAN 请求同受顶闸约束**；唯一差别是 `127.0.0.1` 不在 probe 表（若在表内，仍只能免 GET 五条只读状态路由）。

### 5.2 key 如何发来校验（全链路）

1. 客户端把 key 放在请求头：`Authorization: Bearer <key>`（优先）或 `x-api-key: <key>`（次之）或 `Authorization: Basic <b64>`（`_basic_key_view` `:1538+` 改写为 `x-api-key` 视图后喂同一决策链——头重写非第二鉴权源）。
2. `do_POST`/`do_GET` 顶闸 → `_auth_ok(authv, cfg)`（`keyauth.py:371-381` fail-closed 包装：任何异常 → `False`，绝不抛到连接层）→ `auth_ok_decide`（`:384-413`）。
3. 指纹腿：`sha256(raw)[:8]` 查指纹册（O(1) 查集）；未命中 → 直通腿：`_direct_key_hit` 对直通册逐枚恒时 `hmac.compare_digest` 全比（`:354-368`）；任一命中放行。
4. **明文 key 是否落盘/落日志**：不落。401 拒行 `collector_proxy.py:2703-2707` 只记 `tag`（label）、`fp`（8-hex）、`ip`、`route`，stdout 打印仅 `ip/route/fp`；记账行同理只发指纹（`keyauth.py:30` “直通命中仍只发 `sha256(raw)[:8]` 指纹”）。`data/rejects-*.jsonl` 与 `data/gate-events-*.jsonl` 现读字段均为 `fp`/`key`(label) 形制，零明文。明文 key 仅存于 `data/direct-keys.json`（`.gitignore:5` `data/` 命中，不入 git）与请求头内存面。

### 5.3 主理人调 LLM 的真实路径

经 8080 顶闸转发 8787，**无绕过顶闸的直连路径在网关侧**：`do_POST` 顶闸 `:2690` 在 `_gate_query`/`_pass_post`/chat 转发之前；chat 腿 `:2738-2747` 以 `urlopen(upstream + self.path)` 转发，客户端 `Authorization` 原样透传（`upstream_key_env` 未在岗时不补发）；`_pass_post`（`:2598-2603`）同构。截图配置 `http://127.0.0.1:8080/v1/chat/completions` 正落此路径。**若主理人曾直打 8787（绕过 8080），则“LLM 通”与“ComfyUI 被拒”不矛盾**——8787 引擎侧全量比对腿只认一枚内存 key（`AUTH-DUALPATH-INVEST-20261225.md:22`）；但本复盘无证据显示主理人 LLM 调用直打 8787：`gate-events-2026-12-25.jsonl` 中 `514c6a7e` admitted 3808 次（`/v1/chat/completions` 经 8080 准入台账）证明 LLM 流量实际经 8080 顶闸。**结论：主理人 LLM 能通 = 顶闸指纹腿放行，非绕过。**

## 六、未证项清单

1. **12-25 上午“ComfyUI 流程测试被拒”那一笔的当事 key/路由/时刻**：`data/rejects-2026-12-25.jsonl` 上午窗口无 `/comfy/prompt` 拒行、`514c6a7e` 全日零拒行。已证的拒绝笔是 12-24 20:51 `cb34e937`（指纹未命中）。上午若另有拒绝，可能发生在未落 rejects 册的形态（如直连宿主 1101/2001/3001、或 8080 进程外调用）——本复盘零进程零 HTTP 约束下未证，禁止外推。
2. **用户截图中的 key 与 `514c6a7e` 是否同一枚**：用户原话称“完全相同”，本席未读截图 key 明文（凭据纪律），只以“机主 key 指纹 `514c6a7e` 在两册在册”作代码级论证；截图 key 的指纹未在本席面前复核。
3. **12-25 上午 8080 旧进程是否装载了 12-22 `559baaa` 插件闸退役代码**：09:25 启动的 PID 59456 是否晚于 12-22 入链，代码面已证退役在 HEAD；运行态装载时点未核（零进程约束）。不影响定谳：退役前后 `/comfy/*` 均经内核顶闸（退役前插件侧另有闸、退役后仅顶闸——若旧进程未装载退役，则上午还可能存在插件侧第二闸；但 `AUTH-DIRECTLEG-ENABLE-20261225.md:14` 仅记录该进程早于 12:27 直通腿，未记录其装载的 commit。**此项未证**：若上午拒绝笔确有 `/comfy/*` 401 行且 fp 在册，则第二闸嫌疑需复核；现读 rejects 上午无此类行，故不影响“已证拒绝笔 = 顶闸指纹未命中”的定谳）。
4. **`cb34e937` 为何从指纹册消失**：12-12 在册 → 12-14 滚册丢失（`AUTH-DUALPATH-INVEST-20261225.md:95`）；删除动作记录未见（`AUTH-DIRECT-VS-FINGERPRINT-20261224.md:90` 未证）。

## 自证

- 全程只读：未改任何代码/配置/册文件；未发 HTTP 请求；未启停进程；唯一写出本证据件与回流件。
- 册面读取仅输出指纹键集、计数、label、mtime、字节数；未打印任何明文 key 值；未打开 Basalt `api-key.txt`/`team-keys.txt` 明文文件。
- 关键锚点复核：`keyauth.py:51-62`、`354-413`；`collector_proxy.py:304-308`、`1501-1535`、`2598-2603`、`2690-2710`、`2738-2747`、`3012-3025`；`config.json:6-7,110-119`；`data/rejects-2026-12-24.jsonl:55-56`、`data/rejects-2026-12-25.jsonl:1-20`；`git show 8c3b90d/ef20b16/559baaa`；`stat` mtime 12-25 13:06:34/13:06:36。

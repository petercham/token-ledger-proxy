# TK-UNIGW-TERMDOM1-APIDOC-v2.2-回执-v1 · 架构席 · C 服务接口文档 v2.2 出件回执

- 席位＝架构（software-team-architect）· 出件窗＝2026-12-16 02:07–02:16 现跑
- 成品＝`.collab/outbox/EXT-2026-12-16-C-A-CGW-API-DOC-v2.2.md`（307 行·sha256＝`c9f4f8cf3ace8a08d6d58c3f199ad2a5d772610c156d73149ed23e050994be1a`·尾行自哈希已现算回填＝哈希口径＝本行之前全文含上行行末换行）
- 取证窗＝**运行中活体 8080 pid `42192`**（netstat 现跑直证·看护 12752 在岗·父链 QA 判词 `fc99815f` 在册）＋git HEAD 现读 `4a9b48f`（刀二载荷 `fa4b63a` 系 HEAD 祖先）＋盘面/现码只读现读
- 取证转录＝`.scratch/ARCG-APIDOCv22-1216/probe-nokey-transcript.txt`（只读探针窗·GET 形制·零写路径零提交作业·落仓根 scratch 合规）
- 纪律＝只写 outbox 一枚＋本回执一枚；v2.1 原件零触不回改；不 commit 不 push（主理收账）；零凭据明文（明文 key 文件已焚＝带 key 探针零跑·如实沿册登记见下）

## 一·取证窗读数清单（探针×路径×状态码）

### 现网只读探针（127.0.0.1:8080·无 key·2026-12-16 02:07:59 窗）

| 探针 | 路径 | 状态码 | 读数要点 |
|---|---|---|---|
| GET | `/health` | 200 | `{"ok":true}` 11B |
| GET | `/capabilities` | 200 | 4243B·rev17z·`object:"gateway.capabilities"`·`server_time:1797358336`（02:12:16 补打尾段直证） |
| GET | `/v1/capabilities` | 200 | 与上行字节对等（sha 前 8 `a106d386` 同值）＝内核 LLM 面唯一作答 |
| GET | `/gateway/status` | 200 | `domain:"llm"`·`generated_at:1797358079`＝epoch int |
| GET | `/ext.json` | 200 | 7249B·`ts:1797358075.9` |
| GET | `/monitor` | 200 | 7457B·text/html |
| GET | `/ext.js` `/monitor.js` | 200 | 12695B／71924B（豁免族成员在岗） |
| GET | `/comfy/status` `/comfy/ports` `/comfy/history` `/comfy/queue` `/comfy/object_info` `/comfy/system_stats` `/comfy/view` `/comfy/ws` `/comfy/metering` `/comfy/nonexistent-probe` | 401×10 | 逐字 §1.3 内核体·`WWW-Authenticate: Basic realm="gateway"`·CL:82·sha 前 8 `8142eac3` 全对等＝闸先于路由（在册/未在册无差） |
| GET | `/history` `/queue` `/ports` `/ws` | 401×4 | 同上（旧裸名退场面在闸后·带 key 上游 404 沿 v2.1 册） |
| GET | `/facade_status` `/watchlist` `/v1/ports` | 401×3 | 内核一层先闸（带 key＝404 内核形制＝QA 窗 K-2 沿册） |
| GET | `/facade/status` | 401 | 过渡别名在岗·闸先于路由 |
| GET | `/v1/models` `/metrics` `/ledger-metering` `/nonexistent-xyz` | 401×4 | 非豁免＝内核闸直证 |

### 盘面/现码只读现读

- `netstat`：8080 监听者＝42192；**8188/8189 零监听**；1101/2001/3001 各 LISTENING（pid 60096/53724/16488）。
- `config.json` 现读：`listen:"0.0.0.0:8080"` :6；`backend_plugins[0].plugin_id="comfy-split-gateway"` :121；`route_prefixes=["/comfy","/facade/status"]` :125；`face_values` kind 键面值 `"comfyui-split"` :301；`guard_entries` 现读 1101=D／2001=T／3001=V :200-275；`meter_exit_enabled="1"`；`auth_key_files=["data/auth-keys.json"]`。
- `data/comfy-split-leg/gateway_keys.json` 现读在册＝三枚 fp8→label 行＋`_usage`；同目录**旧名册不在位**；`archive/config-bak/facade_keys.json.retired-20261216` 退役件在位。
- `data/auth-keys.json` 现读＝六枚 fp8＋`_usage`（其中两枚与插件册同 fp＝并种面在册）。
- 计量册现读：`requests-2026-12-16.jsonl`（当日正常日键册在位）gate 行 12 枚＝滚码后新行 `plugin_id:"comfy-split-gateway"`（一枚旧值＝滚码前同册尾巴）；`requests-2026-12-15.jsonl` gate 行 16492 枚全旧值史行零回改。
- 现码行号面（HEAD 现算）：`_key_denial` :2438 四枚具名 message 全 `"gateway"` 前缀口径（:2499/:2503/:2507/:2510）；`history_entry` 提交标签 `"gateway"` :310；`LEDGER_CONTAINER_AUTHORITY="gateway-local-v0"` :660；`_build_app` :4072-4094 在册 13 枚（与 selftest T0a 闭集钉对等＝改名 11＋过渡别名＋`/comfy/status`；env 闸条件枚 `/comfy/metering` 另算＝T0d）；遮位七枚退场面＝selftest `CUT2_EXIT` 集在册。
- 三 vport role 面值＝`_decl_roles_by_port` :3953＋申报对表直证。

### 带 key 面如实登记（零造数）

明文 key 文件已焚＝本席无凭据＝以下面全部＝**刀二 QA 窗（判词 `fc99815f`）读数沿册＋A 侧持 key 复跑**，并以现码行号补注面值来源：插件二层 401 具名回显、405/404 三段体现网触达、`/comfy/status` `/comfy/ports` 全回包、`/comfy/view` 字节腿、ws 101、`/ledger-metering` envelope。成品内逐处随注。

### 取证窗异常如实登记

本轮两次工具回显被敏感检测闸拦（用户选择拒绝对模型分享＝非工具失败非写失败）：一次影响目录列举、一次影响 `collector_proxy.py` 豁免闭集 sed 摘录。均**未对同一被拦内容重试绕过**＝后者改以检索工具核行号（该闭集文本面值系代码常量·v2.1 §1.1 已在册·本轮仅验行号 :1182-1184）。成品与转录零敏感值入件。

## 二·v2.1 → v2.2 面值滚更清单（逐枚）

| # | 面 | v2.1 面值（刀前现值） | v2.2 现读（刀二后） | 直证源 |
|---|---|---|---|---|
| 1 | 门键身份 `plugin_id` | `comfy-split-facade` | **`comfy-split-gateway`** | 申报 json＋config :121＋当日计量册新行三源同值 |
| 2 | `face_values` kind 键面值 | `comfyui-split-facade` | **`comfyui-split`** | config :301＋内码镜像 comfy_gateway :97 |
| 3 | 插件 key 台账册名 | 旧台账名（在册） | **`gateway_keys.json`**（新名单源·三 fp8＋`_usage` 现读）；旧册退役入 `archive/config-bak/*.retired-20261216` | 盘面 ls＋`keyauth.keys_path()` :60 |
| 4 | 插件路由册闭集 | 20 枚（含遮位七枚） | **13 枚**（遮位七枚＋配套死腿退场；过渡别名保留） | `_build_app` :4072-4094＋T0a 钉 |
| 5 | print 前缀族 | `[facade]` | **`[gateway]`**（仓内旧前缀 print grep 0 命中） | grep 现跑 |
| 6 | history 回显提交标签 `prompt[1]` | `"facade"` | **`"gateway"`** | :310 现读（§4.3 样例已换面） |
| 7 | `LEDGER_CONTAINER_AUTHORITY` | `facade-local-v0` | **`gateway-local-v0`** | :660 现读 |
| 8 | 插件二层 401 四枚具名 message | 旧前缀口径 | **`"gateway key ledger not available"`／`"no gateway key provided"`／`"gateway key not registered"`／`"gateway key gate error"`**（code 四值闭集零变） | 现码 :2499-:2510 逐字直证；带 key 现网复跑沿册 |
| 9 | `generated_at` epoch 臂 | 内核一枚换 epoch（插件先例并存） | **唯一落 kernel**（插件先例面随遮位退场） | :1169-1172＋T7c 随修注沿册 |
| 10 | 计量日键 | era 污染册为当日 | **`requests-2026-12-16.jsonl` 正常日键册为当日**（era 册退为历史册） | 盘面 ls＋envelope 律沿册 |
| 11 | 旧 plugin_id 计量史行 | — | **零回改**（append-only 史面白纸入 §6-8） | 旧日册现读 16492 枚全旧值 |
| 12 | 行号指针全量换代 | v2.1 行号（旧 5129 行件系） | 全量现算重写（comfy_gateway 现 4550 行） | 成品附录代码真源指针节 |

沿册不换面（复核确认）：命名域 `/comfy/*` 三裁、`/v1/*` LLM 专属、查询面主格 `/comfy/status`（role D/T/V＋逐 vport in_flight）、三 vport 账 1101/2001/3001、内核 `rev17z`、闸面次序、错误臂三段体形制。

## 三·facade 字样自查 grep 读数（成品现跑）

- 命令＝正则 `facade`（忽略大小写）逐行扫成品全文。
- 读数＝**命中 2 行**，两处均属白名单例外：
  - L3＝引用历史件原件名 `EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-REPLY-v1`（＝引用历史件原件名例外）；
  - L130（§4.0）＝过渡别名唯一具名处＝以「过渡窗兼容路 `/facade/status`·候退场」形制登记一处。
- 正文叙述、示例、路径、字段说明中该字样＝**零出现**（出件前修面五处：K-2 退场枚列举改指票面白纸不重誊具名、`facade_kind` 键名两处改「face_values 段 kind 键」、§6-3 与纪律行随修）。

## 四·成品登记

- 路径＝`.collab/outbox/EXT-2026-12-16-C-A-CGW-API-DOC-v2.2.md`
- 行数＝**307**（wc -l 现跑）
- sha256＝**`c9f4f8cf3ace8a08d6d58c3f199ad2a5d772610c156d73149ed23e050994be1a`**（尾行自哈希口径＝本行之前全文含上行行末换行·落盘现算回填＋复算核验 True）
- 体例合规＝标题行含「v2.2（刀二上线后换面修订稿·取代 v2.1）」＋取代声明＋修订依据（票 TK-UNIGW-TERMDOM-20261215-1 刀二 `fa4b63a` 上线＋滚码窗 42192）＋「变更史勘正」§6 逐枚面值滚更＋尾部自哈希行。
- v2.1 原件零触；落位＝outbox 一枚＋本回执一枚；不 commit／不 push＝主理收账。

## 五·投递前对账申明

本仓 claim 登记表实例件本轮检索零命中＝本件零引用该表主张＝槽行义务未触发（沿 D-38 过渡期口径·沿 v2.1 同判在册）。

## 六·席位纪律行

- 一切面值现读现网/盘面/现码后引用（路径＋行号随值）；带 key 不可现跑面如实沿册零造数；
- 只读探针＝GET 形制零写路径零提交作业；临时工作物落 `.scratch/ARCG-APIDOCv22-1216/`；
- 零凭据明文零凭据值入件（fp8/label 脱敏）；
- 跨席经主理＝本回执投递主理；本席零投递动作（A 侧转递归主理窗）；
- 哈希链＝成品 sha256 随本回执与回报消息报主理；上游参照＝刀二 commit `fa4b63a`＋QA 判词 `fc99815f`＋v2.1 sha 前 8 `e81f4f73`。

（TK-UNIGW-TERMDOM1-APIDOC-v2.2-回执-v1·完）

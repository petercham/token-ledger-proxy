# TK-MON-PLUGCARD-20261222-1 — 监控页双插件卡（LLM/MMD）三元组内容施工＋gate 段端口键补落（维护·功能变更票·施工票通道）

## 票头（登记区）

- 票 ID：`TK-MON-PLUGCARD-20261222-1`
- 票名：监控页两枚插件卡内容规格 v2 落地——卡1 `status-llm`（LLM 类后端三元组）＋卡2 `status-mmd`（MMD 后端三元组）＋`/ext.json` gate 段补 `port` 键（只读增键＝向后兼容超集）
- 票型：**维护·功能变更**（施工票通道）——声明面两卡改值/更名＋副行三元组键序钉＋collector_proxy/monitor_ext 侧只读增键；后端响应形制零触
- 档位判定：**微档（闭集 7 文件）**——见档位实裁栏
- ANCHOR＝`383e77b`（〔MON-PLUGSEM〕TK-MON-PLUGSEM-20261222-1 入链笔·当轮现跑 `git rev-parse --short HEAD` 复核在册）
- 起草席位／修票权席位：架构席（plugcard-arch-2·本票唯一在席串行；修票权归架构席）
- 修订记录：**v1**（初稿）
- countersign 呈报值＝现算 sha256(`TK-MON-PLUGCARD-20261222-1`)[:16]＝**待 B2 实例化现算填注**；族体 sha256(`TK-MON-PLUGCARD`)[:16]＝**待 B2 实例化现算填注**（租约段签注唯一生产权＝lease-issuer.py，本席不预填）
- 编号五路自查（当轮现跑）＝tickets/drafts 0／`.collab/` 全族 grep 0／`git grep` 0／`git log --all --grep` 0／states.json 无键＝**全 0＝票号可用**

## 裁定源（权威照录·勿改方向）

1. **用户四裁**（2026-12-22 19:17·L0 已定）：
   - ① MMD 后端选型＝**网关门面 :8080**（非实例级）。
   - ② LLM「当前任务数」口径＝**gate.inflight**（网关闸在途，与最大并发同闸同口径）。
   - ③ MMD「最大并发」口径＝**实例级串行=1 如实标**（禁拿 LLM 闸值 10 充数）。
   - ④ 端口号补法＝**网关免鉴权面补端口键**（LLM 8787 补进免鉴权面；MMD 8080 复用免鉴权键）。
2. **主理人 L2 技术落点自决**（照此开票）：卡1 源面维持 `/ext.json`＋副行键序写死；卡2 源面 `/comfy/status`＋端口 8080 取 `/v1/capabilities` 的 `gateway.listen`；`/ext.json` 内核自有面入插件申报的合法性界定＝票内明写（§2.4）。
3. **规格权威源**＝`.collab/product/2026-12-22-PLUGCARD-内容规格-v2.md`（产品席 v2·整体取代 v1；v1 的 T·V 分工＋value_scope 扩键作废）。用户原话照录＝产品席 v2 §1.1：「我觉得这两张卡应该分别展示 LLM 类后端和 MMD 后端的数据。端口号：当前任务数/最大并发数」。
4. **前票**＝TK-MON-PLUGSEM-20261222-1（回流件 `.collab/returns/engineer/RTN-MON-PLUGSEM-20261222-1.md` 在册）＝value_key/value_unit 双键形制＋禁降级嗅探律＋单点 pluginMainValue 先例＝本票沿册不新立。

---

## ① 目标

打开监控页，运维三秒内能回答「每个后端：端口多少、现在几单在跑、最多能接几单」。
具体＝监控页两枚插件卡按 v2 规格落定内容：

- **卡1 `status-llm`**＝LLM 类后端卡：主数值位＝当前任务数（gate.inflight 口径），副行三元组＝端口 8787／当前任务数／最大并发。
- **卡2 `status-mmd`**＝MMD 后端卡：主数值位＝当前任务数（in_flight_total），副行三元组＝端口 8080／当前任务数／最大并发（实例级串行 1 如实标）。
- **端口键补落**＝`/ext.json` gate 段增 `port` 键（8787，值源＝config upstream 端口段，与 push 同腿携带）＝卡1 副行端口位唯一真源腿；卡2 端口位取 `/v1/capabilities` `gateway.listen` 端口段（免鉴权键现势在场＝零后端改动）。

本票＝**只施工不扩面**：零 comfy_gateway.py 改动、零 value_scope 扩键（已作废）、零新契约键、零新路由。

## ② 规格（逐键面值·施工权威）

### 2.1 卡1＝LLM 类后端卡（声明段改值·section_id 更名）

`config.json` backend_plugins[0].observability 现 `status-unified` 段与 `plugin_declaration.json` observability 节**同拍**改为：

```
卡1 status-llm:  source=内存实时读数  render_hint=fetch-frame
                 source_face=/ext.json  value_key=inflight  value_unit=count
```

- **更名律**＝现 `status-unified` → `status-llm`（域别命名＝v2 §3.1 建议面值；两文件同拍更名，沿 PLUGSEM 双钉先例＝零漂移）。
- **源面＝/ext.json 维持现值**（主理人 L2 落点），value_key 由 `in_flight_total` 改 `inflight`（裁②）。
- **主数值位语义**＝`gate.inflight`＝网关闸内在途对话请求数（免 key 现势键·monitor_ext.py :470-475 gate 段出包腿）。渲染腿 declaredValue 按名直读顶层标量 `inflight`——**取值腿随渲染实现写死为顶层键 `inflight`**（见 §2.3 副行/主值渲染规格·禁降级嗅探律沿 PLUGSEM）。
- **副行三元组（键序写死·专注性钉）**＝依次三行：
  1. `port 8787`（值源＝/ext.json gate.port·§2.4 补键腿；键缺位＝如实标缺禁编造＝B4）
  2. `inflight <n>`（当前任务数·与主数值位同源同值·单源不打架）
  3. `limit 10`（最大并发＝gate.limit 现势面值 10·config max_inflight 同值）
- **禁混入硬件键**＝副行渲染**只**取上述三元组键（port/inflight/limit），**绝不**走「顶层标量前 4 条」通用腿（/ext.json 是混装面＝硬件+gate+plugin_sections，通用腿会混入 ram/gpu 键＝v2 §3.1 形制缺口·本票以「三元组键序写死」闭合＝主理人 L2 落点）。副行三元组渲染只挂 status-llm 段（按段身份分支＝申报驱动非域名硬编码分支的例外面：三元组键序是**声明面词汇**，键面值 port/inflight/limit 取自响应键名＝内核零解释）。

### 2.2 卡2＝MMD 后端卡（声明段改值·端口取 capabilities）

observability 节同拍改为：

```
卡2 status-mmd:  source=内存实时读数  render_hint=fetch-frame
                 source_face=/comfy/status  value_key=in_flight_total  value_unit=count
```

- **更名律**＝现 `status-capability` → `status-mmd`（v2 §3.2 建议面值；与 status-unified 同拍归一：原 status-capability 的 /comfy/ports 面与 status-unified 的 /comfy/status 面合并为单卡 status-mmd＝v2 规格单卡三元组形制；两枚旧段合一枚＝observability 数组由 2 段变 1 段·config 与声明文件同拍）。
- **源面＝/comfy/status**（主数值位）·value_key=`in_flight_total`（现势键·comfy_gateway.py :6421）·value_unit=count。
- **副行三元组（键序写死）**＝依次三行：
  1. `port 8080`（值源腿＝`/v1/capabilities` 免鉴权键 `gateway.listen`＝`0.0.0.0:8080` 取 rpartition(":") 端口段＝8080·collector_proxy.py :1156 listen 键现势在场＝**零后端新增**·裁①门面级）
  2. `in_flight_total <n>`（当前任务数·与主数值位同源）
  3. `max_concurrency 1`（最大并发＝**实例级串行 1 如实标**·裁③·禁拿 LLM 闸值 10 充数）
- **最大并发值形态**＝`1` 为**静态声明如实标**非读数（comfy_gateway.py max_concurrency:1 静态上限·:4917/:4960 注释在册）。呈现律＝副行面值 `max_concurrency 1`＋不谎称为动态读数（判据面见 §3 B3）。值源腿＝声明面值（申报面/渲染侧写死面值 **1**＝申报声明语义如实标·非嗅探：该值**不经**响应键取数，属「静态声明如实标」＝与 B4 端口缺位不猜律不同族＝端口是读数键缺位须如实标缺，并发是申报声明恒为 1）。
- **副行不混通用腿**＝同卡1 纪律：status-mmd 段副行只取三元组三键（port/in_flight_total/max_concurrency 面值），不走顶层前 4 条通用腿（/comfy/status 标量键少而纯，但两卡同渲染规则＝同构纪律 v2 §3.0）。

### 2.3 渲染腿随动（monitor.js）

- **主数值位零动**＝pluginMainValue 声明臂（value_key 按名直读＋value_unit=count 小字「个」）已够用（PLUGSEM 先例）。
- **副行三元组渲染**＝fetch-frame 腿 sub 渲染增「三元组键序臂」：当段携 `sub_row_keys`（或直接按段身份 status-llm/status-mmd 键序表）时，副行按**写死键序**渲染三元组行：
  - status-llm：`port <gate.port>`／`inflight <gate.inflight>`／`limit <gate.limit>`——注：/ext.json 响应里这三键在 `gate` 子对象内，而 declaredValue 现腿只读顶层。**取值形制裁定＝/ext.json 的 gate 段键经渲染腿点路径读**（`gate.port`/`gate.inflight`/`gate.limit` 点路径＝声明面键面值词汇）或**主数值位 value_key 与副行同走 gate 子对象点路径**。施工席二选一定形制并守卫册钉死；**本票面值规格只锁键序与键名面值（port/inflight/limit），路径形制（顶层 vs gate. 点路径）归施工席定但须在回流件申报**。
  - status-mmd：`port <capabilities.listen 端口段>`／`in_flight_total <响应键>`／`max_concurrency 1`——端口位需**跨面取数**（/comfy/status 响应无端口键），形制＝渲染腿对 status-mmd 段副行端口位走 `/v1/capabilities` 旁路 GET（免鉴权·fetch-frame 腿同款同口凭据）取 `gateway.listen` rpartition 端口段；旁路失败＝端口位如实标缺（缺位不猜律沿 B4）。**跨面取数只挂副行端口一位**＝主数值位仍纯 /comfy/status 单面。
- **异常态**（v2 §3.3 沿册）：gate 段缺席（push 超 30s）＝卡1 主数值位 en-dash＋副行 port/limit 位如实标缺；instances_up < instances_total＝副行两数并读见缺口（/comfy/status 标量）；fetch 抛错/非 2xx＝该卡副行一行 `unavailable`（fail-soft 只坏本卡）。

### 2.4 端口键补落形制＋值源链（LLM 8787·主理人现读核定＋本席复核）

**现读复核结论**＝monitor_ext.py :470-475 gate 段出包固定键集＝`("inflight","queued","limit","waited_total","beat_total")` 五键，**确无端口键**；8787 真源＝config.json `upstream`（:7＝`http://127.0.0.1:8787`）端口段；collector_proxy.py :1398 `engine_port` 推导律现成先例（`int(str(cfg.get("upstream","")).rpartition(":")[2])`·ValueError＝键不写入＝缺位如实）。

**定形制（架构席裁定·写死）**＝**gate 段增一枚 `port` 键**（不另立顶层键）：

1. **值源链**＝config.json `upstream` → collector_proxy 侧推导（沿 :1398 engine_port 同款 rpartition 推导律）→ 经 `push_gate` 与 gate 快照**同腿携带**进 `_GATE_STATE` → monitor_ext.py gate 出包白名单扩 `port` 键。
2. **携带腿**＝push 侧（collector_proxy.py `_push_gate` :774-780 / gate.snapshot :764-767 或其调用面）在 push 的 state dict 内增 `port` 键（值源＝load_config 的 upstream 端口段推导；推导失败＝该键不写入＝缺位如实）。**注意＝push 是事件驱动**（:693/:738/:2742/:2893 多点调用），port 键须随每次 push 快照携带＝monitor_ext 侧出包时 port 与 gate 同生同灭（30s 新鲜腿 :472 天然覆盖＝gate 段缺席则 port 同缺＝语义自洽：gate 都不可答端口亦不可答）。
3. **出包腿**＝monitor_ext.py :473-474 白名单元组扩为 `("inflight","queued","limit","waited_total","beat_total","port")`（`if k in g` 缺位跳过律现成＝零新增分支）。
4. **键语义白纸入码注**＝`port`＝引擎在岗口（8787）＝config-declared 推导值（rev17l config-declared 律），对表身份读数非连接入口；A 侧连接目标只有门面 listen 口（沿 TK-OPS-GWENGP :1392-1396 语义三分纪律）。
5. **MMD 8080 零补键**＝/v1/capabilities `gateway.listen` 本就是免鉴权键（:1156 在场·裁④复用免鉴权键）＝卡2 端口位直取该键端口段（§2.3），**零后端改动**。

### 2.5 source_face=/ext.json 契约语义合法性界定（卡1·勿留悬）

- backend-plugin-contract.md :34 source_face 语义＝「门内只读路路径面值」。
- **界定＝/ext.json 是内核自有观察面，插件申报段指它属「内核面入插件申报」＝合法**：契约 K-6 律＝内核零解释只查形状（source_face 只是路径面值字符串，内核不校验其归属）；/ext.json 经同口（8080）可达＝fetch-frame 腿凭监控页现制 apiKey 可取（与 /comfy/* 门内路同一取数腿）；主理人 L2 落点已裁「卡1 源面维持 /ext.json」＝本界定随裁在册，**票内明写合法性，候裁项⑦就此闭合**。
- 申报文件注释（plugin_declaration.py/json 旁注）随落一句「source_face=/ext.json＝内核自有观察面入插件申报（主理人 L2 裁定 2026-12-22·K-6 形状闸合法）」＝白纸留痕。

### 2.6 落点两文件同拍＋双钉先例

- `config.json` backend_plugins[0].observability 与 `gateway/plugins/comfy_split/plugin_declaration.json` observability 节**逐字同拍同值**（沿 PLUGSEM 双钉先例）；`plugin_declaration.py` 形状闸零扩键（value_key/value_unit/source_face 已够用·零新契约键）。
- 内核主钉 `plugin_registry.py` observability 形状闸零动（既有键集闭集够用）。

## ③ 验收标准（三秒可读判据 B1-B7 沿产品席 v2 §6＋端口键现跑判据 B8-B10）

| # | 判据 | 通过态 |
|---|---|---|
| B1 | 卡1 主数值位一眼读出 LLM 当前任务数 | 面值形如 `0 个`（数字＋个），无 GB/s/MB/s 误读（沿 PLUGSEM 直修成果） |
| B2 | 卡2 主数值位一眼读出 MMD 当前任务数 | 同上，`1 个` |
| B3 | 两卡副行同读即得「最大并发」 | LLM 面 `limit 10` 现势可渲；MMD 面 `max_concurrency 1`（实例级串行 1 如实标·裁③）＝**禁**出现拿 LLM 闸值 10 冒充 MMD 最大并发 |
| B4 | 端口位不谎报 | 端口键缺位时副行**不**出现编造端口数字（缺位不猜律）：gate.port 缺位＝卡1 端口位如实标缺；capabilities.listen 旁路失败＝卡2 端口位如实标缺 |
| B5 | 两卡数字与既有卡不矛盾 | 卡1 最大并发与模型状态卡「最大并发 10」同源同值（gate.limit 单源） |
| B6 | 取数失败不拖整页 | 单卡 `unavailable` 一行，其余卡照常 |
| B7 | 与既有卡不重复叙事 | 两卡零 tok/s/零显存/零排队来源区分字样（归模型状态卡与硬件卡）；卡1 副行**零硬件键混入**（ram/gpu 等不出现在 status-llm 副行） |
| B8 | **gate.port 现跑可答** | 网关在岗态 `GET /ext.json` 响应 gate 段含 `port: 8787`（值＝config upstream 端口段推导·int）；upstream 缺位/坏形＝port 键缺位＝卡1 副行端口位标缺＝两态皆诚实 |
| B9 | **卡2 端口位现跑可答** | status-mmd 副行 `port 8080`＝/v1/capabilities gateway.listen 端口段（`0.0.0.0:8080` rpartition 取 8080）；capabilities 不可达＝端口位标缺不谎报 |
| B10 | **端口键向后兼容超集** | 缺位即现势＝老前端/老 selftest 对 gate 段无 port 键零破坏（出包白名单 `if k in g` 跳过律直证）；既有 /ext.json 消费方零迁移成本 |

**三秒可读反例（不通过态）**＝主数值位无单位裸数、卡2 拿 10 冒充最大并发、端口位出现写死编造面值、两卡面值与 /ext.json·/comfy/status 现势响应矛盾、卡1 副行混入硬件键。

**测试连带守卫册（明列须滚·施工席照单滚更）**：

1. `tests/selftest_monitor.py`——副行三元组键序钉（status-llm 副行恰 port/inflight/limit 三行且零硬件键；status-mmd 副行恰 port/in_flight_total/max_concurrency 三行）＋主数值位 count 单位钉沿 PLUGSEM 臂复跑零红。
2. `tests/selftest_plugin_registry.py`——声明键钉：observability 段更名后段数/段键形状闸复跑（status-llm/status-mmd 两段 shape 合法·零野键）；双钉同拍面值一致性钉（config.json 与 plugin_declaration.json observability 逐字相等）。
3. `tests/selftest_proxy.py`（collector_proxy 侧端口键现跑判据册）——gate push 携带 port 键三态：upstream 正常＝port int；upstream 缺位/坏形＝键缺位（F 族沿 TK-OPS-GWENGP F-1 夹具同款三态）；既有 gate 键集恰集断言随修（超集律注随修口径）。
4. 涉面复跑零红清单＝selftest_monitor/selftest_plugin_registry/selftest_proxy/selftest_observability_container/selftest_comfy_split_parity/selftest_termdom_rename（段更名波及面现读定名·恰集断言随修须注随修口径）。

## ④ 边界约束

- **写域（闭集 7 文件·预计）**：
  - `gateway/collector_proxy.py`（gate push 侧 port 键携带·:764-780 族）
  - `monitor/monitor_ext.py`（gate 出包白名单扩 port 键·:473-474）
  - `monitor/monitor.js`（副行三元组键序臂＋status-mmd 端口旁路取数腿）
  - `gateway/plugins/comfy_split/plugin_declaration.json`（observability 两卡声明）
  - `gateway/plugins/comfy_split/plugin_declaration.py`（旁注白纸·**仅注释面**零逻辑改动；若形状闸零触则零改动亦可·施工席现读定）
  - `config.json`（backend_plugins[0].observability 同拍）
  - `tests/**`（上述守卫册滚更·C1 共写纪律）
- **禁动面（硬边界）**：
  - `gateway/plugins/comfy_split/comfy_gateway.py` **后端响应形制零触**——端口键补在 collector_proxy/monitor_ext 侧非插件侧（主理人明令）。
  - 零新契约键＝observability 段键闭集不扩（value_key/value_unit/source_face 够用）。
  - 零新路由零新免鉴权面（/v1/capabilities 与 /ext.json 皆现势面复用）。
  - `gateway/plugin_registry.py` 形状闸零动（键集已够用）。
  - value_scope 扩键**勿再提**（产品席 v2 §4.1 已作废）。
  - 零 commit 零 push（入链候主理人裁·沿 PLUGSEM 先例）。
- **纪律**：临时工作物落 `.scratch/TK-MON-PLUGCARD-20261222-1/`；禁检索自救（交接自足：本票＋产品席 v2 规格件＋本票引用的码面行号＝全上下文）。

## 档位实裁栏（微档判据现裁）

1. 闭集 7 文件（collector_proxy/monitor_ext/monitor.js/双声明文件/config/守卫册族）≤微档上沿；
2. 零状态机面/零簿册面/零路由面；
3. 可逆回退＝撤两卡声明段回 status-capability/status-unified 旧形制＋撤 gate.port 键＝行回旧键集＝消费侧只读零连锁；
4. 入档结论＝**微档**。

## 灰度判据（票内声明·不得现场裁量）

- 端口键补落属**只读增键＝向后兼容超集**（缺位即现势）：gate 段增 port 键走 `if k in g` 跳过律，老消费方零破坏；判据读取面＝B8（port 键在场性）＋B10（超集直证）；
- 两卡更名属声明面改值＝渲染侧声明驱动零代码分支变化（fetch-frame 腿现势形制）；
- 无灰度开关需求（监控页只读展示面·零账本路径零业务路触面）。

## 事实面（起草轮现读·sha256 前16 实算·锚 383e77b）

| 引用锚 | 现读 sha256（前16） | 用途 |
|---|---|---|
| `gateway/collector_proxy.py` | `dbca6fa59b7d81c8` | push_gate :774-780／gate.snapshot :764-767／engine_port 推导律 :1392-1401／listen 键 :1156／_push_gate 调用点 :693/:738/:2742/:2893 |
| `monitor/monitor_ext.py` | `00f85cf0975b9a14` | gate 出包 :470-475（固定五键无端口键·30s 新鲜腿）／answer :516 |
| `monitor/monitor.js` | `cdb4a7adf9505aef` | pluginMainValue :745-760／declaredValue :730-743／fillFrameCard :766-808（副行现腿＝顶层标量前 4 条）／renderPlugins :809 |
| `gateway/plugins/comfy_split/plugin_declaration.json` | `16a08f6c807e38fc` | observability 现势两段（status-capability/status-unified） |
| `gateway/plugins/comfy_split/plugin_declaration.py` | `003331b95507cb9d` | 形状闸段键闭集 :199-203（value_key/value_unit 已扩·零再扩） |
| `config.json` | `2f0c73c72ead5d10` | listen :6／upstream :7／max_inflight :13／observability :133-147 |
| `gateway/plugin_registry.py` | — | observability 形状闸 :153-184（三钉第二钉·零动） |

禁检索自救申报＝本票全部判断挂上表件现读＋主理人派工单原话＋产品席 v2 规格件＋TK-OPS-GWENGP 先例票＋PLUGSEM 回流件，零外部检索；零受控查证工序步启用。

本件零 claim 登记表引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读真源＋先例票在册）。

---

*架构席（plugcard-arch-2）· 2026-12-22 · 开票票 v1·零业务代码零测试零 commit*
# 回流件 · 完成型 —— TK-MON-PLUGSEM-20261222-1 监控页插件卡「语义误读」缺陷直修

- 席位＝工程师席（framacard-eng）；票＝TK-MON-PLUGSEM-20261222-1（主理人 2026-12-22 派工）
- 仓库＝`C:\Work\Projects\token-ledger-proxy`；基线 HEAD＝`559baaa`
- 状态＝**完成**（代码面＋测试面全绿；**零 commit**＝入链候主理人裁）
- 日期＝2026-12-22
- **裁后补记＝见 §八**（主理人三裁：config 同步／契约文档登记 value_unit 词汇／
  commit 暂缓——前二裁已落地闭合，三裁照旧零 commit；随动册复跑全绿）

---

## 一、缺陷复现与根因（现读复核，与派工诊断一致）

### 1.1 用户截图面值复演（修前基线直证）

以 `git show HEAD:monitor/monitor.js`（修前码面）＋后端现势响应形制逐键复刻夹具跑 DOM 桩：

| 卡 | 修前主数值位面值 | 声明的取数面 |
|---|---|---|
| `status-capability` | **`1755777.27 GB/s`** | `/comfy/ports`（`server_time: 1797915929`） |
| `status-unified` | **`3.0 MB/s`** | `/comfy/status`（`instances_total: 3`） |

证据件＝`.scratch/TK-MON-PLUGSEM-20261222-1/proof-before.js`（读数原样）：

```
PROOF {"plug-kvaeab":{"v":"1755777.27<small>GB/s</small>", ...},
       "plug-q081pz":{"v":"3.0<small>MB/s</small>", ...}}
```

与用户截图逐字对号＝派工诊断成立，无二解。

### 1.2 根因（码面定位）

`monitor/monitor.js::fillFrameCard`（修前 :706-755）通用 fetch-frame 腿取值序＝
「响应 JSON 的**首个有限数值标量**→无条件套 `rateParts()`」，而 `rateParts()`
（:58-62）语义＝**MB/s 速率格式化器**（≥1024 转 GB/s）。该腿取数面是混合结构
（布尔／字符串／Unix 秒级时间戳／实例计数），首数值标量恰为时间戳或计数时即被
当速率渲染＝语义误读。元数据腿（`renderPlugins` :788-801）同码同病（两腿语义
同源，修前守卫册以「两处同码」钉住＝判词3 禁分叉）。

**禁动面确认**：`gateway/plugins/comfy_split/comfy_gateway.py` 零触（后端响应
形制不动＝契约零滚版）；`config.json` 零触；现网进程零触。

---

## 二、择定形制与理由

### 2.1 择定＝**甲案（声明驱动）**，并做三处收紧

段（observability 节）增两枚**可选展示元数据键**：

| 键 | 语义 | 形状律 |
|---|---|---|
| `value_key` | 指名主数值位取响应里的哪个键（键名面值＝申报面词汇） | 缺省则不携键、携则非空字符串；**伴随律**＝`source_face` 缺位即孤立承载键＝drop |
| `value_unit` | 指名该值的单位语义 | 缺省则不携键、携则非空字符串 |

`value_unit` 面值词汇（三枚内核词汇＋开集）：

- `rate`＝MB/s 速率（沿用 `rateParts` 千进位，与修前语义同名同值）
- `count`＝计数（小字「个」）
- `none`＝原样数无单位
- 其余面值＝原样透出的单位小字（渲染侧零语义解释＝K-6 镜像律）

### 2.2 三处收紧（相对派工建议基线）

1. **零嗅探、禁降级**：`value_key` 在场时**只**按名直读；值缺位／非有限／结构化
   对象＝主数值位 en-dash，**不**回落去嗅探「首个有限数值标量」。宁缺勿误读＝
   防「声明键写错→悄悄退回旧病」的隐性回归。
2. **布尔例外可渲**：声明键命中布尔标量＝直出真面字面值（`true`/`false`）。
   理由＝布尔无速率量纲，零误读风险；而字符串标量仍**永不**入主数值位（沿
   rev-FRAMENAN 判词1：字符串只入 sub 明细行）。
3. **两腿收敛为单点函数**：修前守卫册以「numPair 取值序行恰两枚」钉住「禁语义
   分叉」；修后收敛为**一处函数** `pluginMainValue()`，两腿各一行调用。判词3 的
   保证形态由「两处同码」升级为「一处函数」（更强）。守卫册随滚为
   `numPair` 序行恰 1 枚＋`pluginMainValue(` 调用点恰 3 枚（def＋两腿）。

### 2.3 为何不选乙案／丙案

- **乙案（量纲嗅探启发式）**：时间戳形态（1e9±）与真实大速率数值在量纲上不可
  区分（`1797915929 MB/s` 与 `1797915929` 秒在数值域上同形）＝启发式必误判，
  且误判方向不可预测＝把一个确定性缺陷换成概率性缺陷。弃。
- **丙案（明细行腿）**：零误读但**丢失主数值位**，卡片退化为无主值的明细列表；
  且对「本来就该显示某个数」的段（如聚合计数）是信息损失。弃。
- 甲案唯一新增面＝申报面两枚可选键，向后兼容超集（零声明＝现势行为逐字节
  不变），且键名与单位面值皆申报面词汇＝内核／前端零域字段名硬编码，
  「声明驱动通用腿」纪律（切缝④前端镜像钉）不破。

### 2.4 现势申报面值（plugin_declaration.json，两节各两键）

| section_id | source_face | value_key | value_unit | 修后主数值位面值 |
|---|---|---|---|---|
| `status-capability` | `/comfy/ports` | `routable` | `none` | `true` |
| `status-unified` | `/comfy/status` | `in_flight_total` | `count` | `1 个`（示例响应在途 1） |

选型理由：`/comfy/ports` 的语义主轴＝「可路由与否」＝布尔直出真面（时间戳与
实例列表仍在 sub 明细行逐行可见，零信息损失）；`/comfy/status` 的语义主轴＝
「当前在途任务数」＝计数单位（`instances_total` 等三枚标量仍在 sub 明细行）。
两枚 `value_key` 皆后端现势在场键（`comfy_gateway.py` h_ports :5014-5026／
h_gateway_status :6360+ 现读对表），零后端改动。

---

## 三、改动清单（10 件，零 commit）

| 件 | 面 | 改动 |
|---|---|---|
| `monitor/monitor.js` | 渲染腿 | `PLUGIN_META` 随滚两枚声明键；新增 `mainValueHtml`／`declaredValue`／`pluginMainValue` 三函数；`fillFrameCard(id, face, sec)` 增段参；两腿主数值位同经 `pluginMainValue` 单点 |
| `gateway/plugins/comfy_split/plugin_declaration.json` | 申报面 | 两节各增 `value_key`／`value_unit` 两枚可选键面值 |
| `gateway/plugins/comfy_split/plugin_declaration.py` | 插件侧形状闸 | 段键闭集扩两枚；缺省则不携键／携则非空字符串；`value_key` 伴随律（无 `source_face`＝孤立承载键） |
| `gateway/plugin_registry.py` | 内核主钉 | 同势形状闸＋伴随律（drop 单条制） |
| `gateway/observability_container.py` | 容器元数据闭集 | `SECTION_META_KEYS` 随滚两枚（与前端 `PLUGIN_META` 同势；容器零解释只透传） |
| `tests/selftest_monitor.py` | 守卫册 | 新增 7g 段（静态钉 1＋行为钉 4×2 臂）；随滚三枚旧钉（PLUGIN_META 锚／FRAMENAN 分叉钉／LEDGERALL·INTK-0008 陈旧面值） |
| `tests/selftest_observability_container.py` | 守卫册 | `KEYISH_ALLOWED` 扩两枚；新增 T1c 两格（元数据随滚＋闭集同势） |
| `tests/selftest_plugin_registry.py` | 守卫册 | 新增 V1-V5 八格（形状正格／四坏形 drop／孤立键／单位独携／内核-插件同势） |
| `tests/selftest_comfy_split_parity.py` | 随修钉 | 两枚 blob 钉载荷后现值现算滚更＋随修注 |
| `tests/selftest_consume_legs.py` | 随修钉 | C8 两枚 blob＋行数钉滚更＋随修注 |

diffstat＝`10 files changed, 451 insertions(+), 47 deletions(-)`。

**未触面（如实登记）**：`config.json`（运行树件·租约零触）——其 `observability`
段现势与申报件同值，但内核装载真源是 `config.json` 的 `backend_plugins` 键；
**本票未改该键**＝修后页面要看到新面值，需主理人裁「运行树 config 同步」一笔
（见 §六 待裁项）。`data-defs/render-hint-components.md` 零触（本次增的是段元数据
键，非组件枚举＝不触该注记名册射程）。

---

## 四、测试读数（全绿，逐册）

解释器＝anaconda python 谱系（`python`＝PATH 首位）；带 aiohttp 依赖的两册另以
`C:/Work/ComfyUI-cu130/python/python.exe` 复跑同读数。

| 册 | 读数 | 备注 |
|---|---|---|
| `selftest_monitor.py` | **100/100 PASS** | 含新增 PLUGSEM G-P1..G-P4 四格全绿 |
| `selftest_observability_container.py` | **28 passed, 0 failed** | 原 25＋新增 T1c 两格＋T2 闭集随滚 |
| `selftest_plugin_registry.py` | **61 passed, 0 failed** | 原 53＋新增 V1-V5 八格 |
| `selftest_comfy_split_parity.py` | **55 passed, 0 failed** | 两枚 blob 钉滚更后全绿 |
| `selftest_consume_legs.py` | **17 checks, 17 green, 0 red** | C8 两钉滚更后全绿 |
| `selftest_gateway_status.py` | **35/35 PASS** | 零改面复核 |
| `selftest_env_profile.py` | **17 passed, 0 failed** | 邻接册零回归 |
| `selftest_registry.py` | **6/6 PASS** | 邻接册零回归 |
| `selftest_watch_guard_contract.py` | **22 passed, 0 failed** | 邻接册零回归 |
| `selftest_registry_consume.py` | **52 passed, 0 failed** | ComfyUI 谱系解释器 |
| `selftest_p5gate_samecard.py` | **25 passed, 0 failed** | ComfyUI 谱系解释器 |

`node --check monitor/monitor.js`＝**过**（零语法错）。

### 4.1 新增判据逐条（rev-PLUGSEM）

| 判据 | 面 | 读数 |
|---|---|---|
| G-P0 `PLUGIN_META` 随滚 `value_key`/`value_unit` | 静态 | PASS（meta=True） |
| G-P1 声明键wins：`routable`→`false`，时间戳不再当 GB/s | 行为 | PASS（`e='false'`） |
| G-P2 `count` 单位：`in_flight_total`→`7 个`（无 MB/s） | 行为 | PASS（`f='7<small>个</small>'`） |
| G-P3 声明键缺位→en-dash，**禁降级嗅探**（`instances_total` 不得漏入主数值位） | 行为 | PASS（`g='–'`） |
| G-P4 零声明＝现势序不变（`42 MB/s` 速率臂） | 行为·兼容 | PASS（`h='42<small>MB/s</small>'`） |
| V1/V2/V3/V4/V5 形状闸八格（含内核-插件同势） | 声明面 | 全 PASS |
| T1c 两格（元数据随滚＋闭集同势） | 容器面 | 全 PASS |

### 4.2 修后逻辑自证（现势响应形制推演）

夹具＝后端现势响应逐键复刻；证据件＝`.scratch/TK-MON-PLUGSEM-20261222-1/proof.js`：

```
PROOF {"plug-kvaeab":{"v":"true","s":"ok true<br>routable true<br>server_time 1797915929"},
       "plug-q081pz":{"v":"1<small>个</small>","s":"instances_total 3<br>instances_up 3<br>in_flight_total 1<br>role local-split"}}
```

逐条对表：

1. `/comfy/ports` → 主数值位 **`true`**（非「GB/s 时间戳」）；`server_time`
   仍在 sub 明细行原样可见＝零信息损失。
2. `/comfy/status` → 主数值位 **`1 个`**（在途计数，非「3.0 MB/s」）；
   `instances_total`/`instances_up`/`role` 仍在 sub 明细行。
3. 两卡 DOM grep `GB/s`／`MB/s` 零命中（插件卡面）。

---

## 五、收口自检表

| # | 判据 | 逐条证据 | 三态 |
|---|---|---|---|
| 1 | `node --check monitor/monitor.js` 过 | 命令 exit 0，零输出 | 绿 |
| 2 | 修前荒谬面值复演对号用户截图 | proof-before.js 读数 `1755777.27 GB/s`／`3.0 MB/s` | 绿 |
| 3 | 修后 `/comfy/ports` 主数值位非 GB/s 时间戳 | proof.js 读数 `true` | 绿 |
| 4 | 修后 `/comfy/status` 主数值位非速率计数 | proof.js 读数 `1 个` | 绿 |
| 5 | 零声明＝现势行为逐字不变（向后兼容） | G-P4 PASS＋FRAMENAN 五格全绿 | 绿 |
| 6 | 两腿零语义分叉（单点函数） | 守卫册钉 `numPair`×1＋`pluginMainValue(`×3 | 绿 |
| 7 | 声明键坏形不静默退回旧病 | G-P3 PASS（en-dash） | 绿 |
| 8 | 声明面两文件同拍（json＋py） | `check_shape` errors＝`[]`；V5 内核-插件同势 PASS | 绿 |
| 9 | 容器元数据闭集与前端 `PLUGIN_META` 同势 | T1c 第二格 PASS | 绿 |
| 10 | 相关 11 册全绿 | §四 表逐册读数 | 绿 |
| 11 | 禁动面零触（comfy_gateway.py／config.json／现网进程） | `git status` 未列该三件；零进程操作 | 绿 |
| 12 | 零 commit 零 push | `git status` 十件皆 ` M` 未 staged；HEAD 仍 `559baaa` | 绿 |
| 13 | 随修钉（blob/行数）载荷后现值现算 | parity 55/55＋consume 17/17 | 绿 |
| 14 | 运行树 `config.json` 的 `observability` 未同步（内核装载真源） | **裁后已闭**＝见 §八 补记（两节四键同拍＋热读直证＋端到端面值的对） | 绿·裁后闭 |

三态计数（裁后定稿）＝**绿 14／黄 0／红 0**。

**未绿项**＝无（原第 14 项经主理人裁「同步」后已落地闭合，证据见 §八）。
**移出项**＝无（本票零移出）。
**如实登记（裁后更新）**＝`docs/backend-plugin-contract.md` 经主理人裁「登」已随本票
一笔落字（§四 增「主数值位声明驱动」节＋形状闸规格表＋`value_unit` 面值闭集＋
§五 版本行随登「rev-PLUGSEM 零版本滚」）；`data-defs/render-hint-components.md`
仍零触（该件射程＝组件枚举名册，本次增的是段元数据键非组件枚举＝不触其射程）。

---

## 六、待主理人裁项（三枚·**已全部落裁，见 §八**）

1. **运行树 `config.json` 同步**：内核装载真源＝`config.json` 的 `backend_plugins`
   键，其 `observability` 段现势无 `value_key`／`value_unit`。不同步＝修后页面
   仍走「首数值标量→套 rateParts」旧序（零声明兼容臂＝刻意保留），故**用户截图
   的两个荒谬面值照旧**——即「代码修好、页面没变」的半程态。
   ⇒ 建议随本票一笔同步两节四键（`config.json` 属租约零触面，本席未动）。
   **【裁＝同步·写域扩 config.json 一处】**
2. **`value_unit` 面值词汇是否入契约文档**：现只落码面与申报件；契约文档
   `docs/backend-plugin-contract.md` 是否随登两枚新键（`docs/` 非本席写域）。
   **【裁＝登·随本票一笔落】**
3. **入链裁定**：本票十件是否入链、以何 commit 名义（本席零 commit）。
   **【裁＝暂缓·候 QA 独立验收通过后再入链，commit 名义主理人定，前缀〔MON-PLUGSEM〕】**

---

## 七、工件索引

| 路径 | 语义 |
|---|---|
| `.scratch/TK-MON-PLUGSEM-20261222-1/proof.js` | 修后逻辑自证夹具（现势响应形制→渲染面值） |
| `.scratch/TK-MON-PLUGSEM-20261222-1/proof-before.js` | 修前基线复演夹具（同形制→荒谬面值） |
| `.scratch/TK-MON-PLUGSEM-20261222-1/before-monitor.js` | HEAD 基线 monitor.js 副本（复演用，非交付件） |
| `.scratch/TK-MON-PLUGSEM-20261222-1/live-sections.json` | 运行树 config 现势装配段导出（裁后自证用） |
| `.scratch/TK-MON-PLUGSEM-20261222-1/proof-live.js` | 裁后端到端夹具（装配段直读自运行树 config＝零手填） |

（临时工作物落位＝所属项目仓根 `.scratch/<票号>/`，沿席位守则 dev-discipline 卷。）

---

## 八、裁后补记（2026-12-22·主理人三裁落地）

主理人裁决三枚已逐条落地，本件 §五／§六 相应行随之更新（上表）。

### 8.1 裁一＝config.json 同步（写域扩 config.json 一处）

`config.json` 的 `backend_plugins[0].observability` 两节各增两枚键，面值与申报件
`plugin_declaration.json` 逐字同拍：

| section_id | 增键 | 面值 |
|---|---|---|
| `status-capability` | `value_key` / `value_unit` | `"routable"` / `"none"` |
| `status-unified` | `value_key` / `value_unit` | `"in_flight_total"` / `"count"` |

**其余 config 键零触**（`config.json` 为 gitignore 运行树件、不入 git＝无 diff 面；
以键集对拍自证：撤四键后与修前形逐字同，顶层 38 键集与历史备份件比对差异全为
本票之前既有的历史滚更键，非本笔所致）。

**自证三拍（重启无关）**：

1. **JSON 合法**＝`json.load` 过，零解析错。
2. **热读腿现读直证**＝内核装载真源链 `plugin_registry.read_plugin_declarations`
   （mtime 守卫）→ `load_declarations` → `observability_container.assemble_sections`
   现跑两拍：第一拍出段两枚键面值 `('status-capability','routable','none')` /
   `('status-unified','in_flight_total','count')`；第二拍与第一拍**恒等**＝mtime
   守卫命中（零读零解析）＝热读在岗直证，**零重启依赖**。
3. **键值对拍申报件**＝`config.obs == decl.obs` 为 `True`（逐字相等）。

**端到端面值的对（裁后终证）**＝以运行树 config 现势装配段**直读**（零手填）喂
渲染腿夹具（`proof-live.js`）＋后端现势响应形制：

```
PROOF {"plug-kvaeab":{"v":"true","s":"ok true<br>routable true<br>server_time 1797915929"},
       "plug-q081pz":{"v":"1<small>个</small>","s":"instances_total 3<br>instances_up 3<br>in_flight_total 1<br>role local-split"}}
```

即：用户截图的「1755777.27 GB/s」→ **`true`**；「3.0 MB/s」→ **`1 个`**。
「代码修好、页面没变」的半程态已闭。

### 8.2 裁二＝契约文档登记 value_unit 词汇

`docs/backend-plugin-contract.md` 两处随本票一笔落字：

- **§一 申报最小集 jsonc**＝observability 段补 `value_key`／`value_unit` 两行注释
  （含伴随律、en-dash 缺位律、禁降级嗅探律）。
- **§四 接口②观察窗插入段**＝增「主数值位声明驱动（rev-PLUGSEM 登记·2026-12-22）」
  节＋形状闸规格表（两键必填性/类型形状/缺省回退/坏形处置四列）＋
  **`value_unit` 面值闭集**＝`rate`（MB/s 速率·沿用 rateParts 千进位）／`count`
  （计数·小字「个」）／`none`（原样数无单位）＋开集其余面值原样透出小字
  ＋布尔例外律＋零嗅探律＋两腿同规则。
- **§五 版本行**＝随登「rev-PLUGSEM（2026-12-22）零版本滚＝两可选键·向后兼容
  超集·v3 维持」。

**契约版本零滚**（v3 维持）：两键皆可选键＋缺位即现势合法＝零滚更义务，沿
rev-OBSFACE `source_face` 同势先例。

### 8.3 裁三＝commit 暂缓

零 commit 零 push 照旧（HEAD 仍 `559baaa`）。候 QA 独立验收通过后由主理人定
commit 名义（前缀〔MON-PLUGSEM〕）。

### 8.4 裁后随动册复跑（全绿）

| 册 | 读数 |
|---|---|
| `selftest_monitor.py` | **100/100 PASS** |
| `selftest_observability_container.py` | **28 passed, 0 failed** |
| `selftest_plugin_registry.py` | **61 passed, 0 failed** |
| `selftest_comfy_split_parity.py` | **55 passed, 0 failed** |
| `selftest_consume_legs.py` | **17 checks, 17 green, 0 red** |
| `selftest_gateway_status.py` | **35/35 PASS** |

（前次 11 册全绿读数中另五册——env_profile 17/0、registry 6/6、
watch_guard_contract 22/0、registry_consume 52/0、p5gate_samecard 25/0——
本次裁后改动只触 config.json（gitignore 运行树件·零测试读该件）与
docs/（零测试读该件）＝该五册无随动面，读数沿前次不变。）

### 8.5 裁后改动统计（累计·仍零 commit）

`git status` tracked 件＝**11 件**（原 10 件＋`docs/backend-plugin-contract.md`）；
`config.json` 为 gitignore 运行树件不入 git 计数。回执件本件＝未跟踪新增件。
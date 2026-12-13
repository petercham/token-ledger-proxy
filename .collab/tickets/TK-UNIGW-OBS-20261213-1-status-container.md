# TK-UNIGW-OBS-20261213-1 开发票（开发·内核票二）：状态观察容器＝插入段装载＋render_hint 内核 UI 组件枚举真源白纸（切缝①④入验收格）

- Status: **正式**（QA 票前复核黄0放行→四候裁主理直裁 DEC-HOST-20261213-KERNEL4-ADJ→黄四枚随修注落票→主理转正 2026-12-13·沿先例）；不落代码＝票面先行。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数：ANCHOR＝`480a131`（起笔当轮现读；施工笔起笔另现读覆写）
- 前置票＝`TK-UNIGW-REG-20261213-1`（申报源＝backend_plugins 键＋load_declarations 有效集＝本票消费对象；REG 未施工前本票可审可转正不可开工）
- 编号自查＝tickets 桶＋tickets/drafts＋ledger＋全 `.collab/` grep "TK-UNIGW-OBS" 当轮现读零命中＝票号可用
- countersign 呈报值＝族体 `sha256("TK-UNIGW-OBS-20261213")[:16]`＝**`edb3ac14ec692f12`**；含顺位后缀现算 `sha256("TK-UNIGW-OBS-20261213-1")[:16]`＝`cbcf42197fef4842`
- 候裁点＝一枚＝**终裁在册**见 §六（裁甲＝开放组件名集落定·主理裁定随黄线放行落笔）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用
- 回执收口并笔＝候裁落定后随回执尾段
- 放行登记落位＝票面尾段 append
- 三问可答字段＝豁免申报一行＝机制本体真源＝契约 §四＋架构书 §六（已裁面），本票＝实装笔
- 三域归属＝仓机制层
- 威胁实例背书＝推演标＋禁入排程重档＝插件申报段若含账本读出口或反向控制字段＝观察面被击穿成记账/控制通道（真源先例＝MONITOR-ZONE 边界①「插入段＝只读观测面不得反向成控制通道」在册白纸＋`push_gate` try/except「observation must never break accounting」:87-95 码面制）；零实发，如实标注
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§六＋§四 切缝四枚；`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§四；DECISIONS `DEC-HOST-20261213-MONITOR-ZONE`／`-FEEDBACK-C2-ACK`（blob `b30284a5…`／388 行）
- 产品符合性确认＝观察页新增插件段数据面（缺省空数组＝现势逐字节对等零可见变化）·申报一行
- 前端三闸输入声明＝monitor 页＝C1 自持面非 A 契约（设计 §二 B6 行钉「监视面＝C1 自持面非 A 契约」在册）；前端改动仅限声明驱动通用渲染腿＝申报一行

## 引用真源（现读坐实·引用不回放）

- 契约书 §四（blob `878c3212…` :65-69）＝内核提供＝采集环＋渲染骨架（unified-status/v0 容器壳）＋系统环境基础读数；插件申报段＝只读观测不得反向成控制通道；envelope 公共键并轨走容器层（Q4 甲）。
- 架构书 §四 切缝四枚（blob `185b1fc3…` :26-28）＝①观察窗不兼收账本读出口④内核容器禁硬编码域字段——**两枚入本票 ③ 验收格**；§六 「观察容器（render_hint 组件枚举真源＋插入段装载）」；§六 未定项登记＝render_hint 枚举＝本票射程。
- 裁决链＝DECISIONS（blob `b30284a5…`）DEC-HOST-20261213-MONITOR-ZONE（:235-241＝观察面归属判据＋边界两钉）＋DEC-HOST-20261213-FEEDBACK-C2-ACK（:288-297＝十径三拆＋钉④「内核容器禁硬编码域字段」＝其钉①逐字原文经 SKELETON-ACK 确认）。
- 现码观察面（当轮现读＝UI 组件枚举真源载体）＝`monitor/monitor.js`（blob `258ff5e1…`／1132 行）——`cardHtml(id, section, …)` :118-142 卡片骨架工厂（`st-card metric-card`＋`data-mx-section`＋`st-metric`＋sparkline svg :135）、节名现制 gpu/disk/net/cpu/fixed（:18 卡片增删纪律注释白纸）、`ensure`/`pruneSection` :196-208（节内增删隔离）、多序列 sparkline :171-178；`monitor/monitor.html`（113 行·blob 回执窗现拉）——壳内 `st-card` 族：`state-card` :37／`ctx-card` :60／`req-card` :80／`cc-card` :97。
- 观察应答面＝`monitor/monitor_ext.py`（blob `e03bf5e84f432473de43efd6c4efb4fc3de404d9`／655 行）——`/ext.json` 快照读制（docstring＝handler 只读缓存快照）、`push_gate`/`get_gate` :87-100（推入式观察通道先例＝插件段可滚用同制）、`answer()` :632。
- 状态报文 A 契约面＝`gateway/collector_proxy.py`（blob `b107a2f4…`／2265 行）`_gateway_status_payload` :653-698（unified-status/v0＝**零触碰硬钉**＝本票容器不落该报文）。
- 前置申报源＝`gateway/plugin_registry.py`（REG 票产物·未落盘＝本票开工前置闸①点名，不消费未落盘件＝开工窗现读在场）。

## 〇、四字段自包含

### ① 目标

一句话终态＝内核观察容器一枚 `gateway/observability_container.py`（render_hint 组件白名单枚举真源＋申报段装配器＝域字段零硬编码）＋`monitor_ext.py` 挂 `/ext.json` 新键 `plugin_sections`（缺省 `[]`＝现势对等）＋`monitor.js` 声明驱动通用渲染腿＋`data-defs/` 组件枚举注记一枚＋`tests/` 守卫一枚——A 契约面 unified-status/v0 零触碰、观察窗零账本读出口、容器零硬编码域字段。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/observability_container.py     ← S-1 新建：观察容器内核件
monitor/monitor_ext.py                 ← S-2 修改：/ext.json 挂 plugin_sections（fail-soft）
monitor/monitor.js                     ← S-3 修改：声明驱动插件段渲染腿（用既有 cardHtml/ensure/pruneSection）
data-defs/render-hint-components.md    ← S-4 新建：组件枚举注记（只指不搬＝真源指 S-1 码面）
tests/selftest_observability_container.py ← S-5 新建：机检守卫册
```

**S-1 观察容器内核件**（纯 stdlib；禁 import `collector_proxy`/`keyauth`/`ledger_watchdog`；消费 REG 产物＝`from plugin_registry import load_declarations` 允许〔同内核族，非插件代码〕）：

1. `COMPONENTS` 枚举真源（码面＝唯一真源，S-4 注记只指不搬）＝**终裁甲在册**（候裁①已裁）：`metric-card`（opts 旗标子集＝`sparkline`/`speed`/`split-value`＝前端工厂既有 opts :118-142 现读取证）＋`multi-sparkline`（:171-178 现制）；壳内 `*-card` 族（state/ctx/req/cc）＝内核自有业务卡**不开放**＝白纸沿票面注明不列值。
2. `assemble_sections(cfg_path)`＝读 REG 有效集 → 汇集各插件 `observability` 段 → 校验：`render_hint ∈ COMPONENTS`（**UI 组件枚举＝内核自身词汇面＝合法闭集形状查；与 K-6「禁查引擎词表」两立不互侵**——引擎/域语义词表零入本件）；`section_id` 跨插件去重（撞名＝后到 drop 一行归因）；段内业务字段透传不解释（容器只持指针与展示元数据＝切缝④）。
3. **切缝①负锁**＝装配器数据源＝申报段内存读数（source＝"内存实时读数"沿契约 §一 注释）；码面零出现账本文件路径/记账读函数引用；`/ledger-metering` 字样零出现（S-5 T4 机检钉）。
4. 段装载 fail-soft＝申报读不到/坏＝空段＋一行归因＝观察缺失不阻塞任何面（last-good 沿 F-4 族）。

**S-2 monitor_ext 挂载**＝`/ext.json` 应答加键 `plugin_sections = assemble_sections(...) 输出`（缺省/坏＝`[]`）；整腿 try/except fail-soft（`push_gate` 同制 :87-95）；其余键零动。

**S-3 monitor.js 渲染腿**＝遍历 `plugin_sections` → `cardHtml(id, "plugin", …)`（新节名 `plugin`＝pruneSection 节隔离天然覆盖）→ 值列按申报段声明字段逐行通用展示（零解析语义）；空数组＝零渲染＝现势逐字节对等；禁在 JS 内写任何域字段名硬编码分支（切缝④前端镜像钉）。

**S-4 注记**＝`data-defs/render-hint-components.md`＝开放组件名册＋「不开放族」白纸＋真源指向 S-1 码面＋变更纪律（组件增删＝本容器码面＋注记＋S-5 守卫三处一体）。

**S-5 守卫**（免真机 in-process·夹具申报喂 REG 装载器）：
- T1 装配正格＝两条申报各一段 → plugin_sections 结构对等输出；
- T2 切缝④容器钉＝ast 扫 `observability_container.py` 字符串常量集 ⊆ 组件枚举＋段元数据键（plugin_id/section_id/render_hint/source/shape_policy_ref）闭集，禁含域业务字段名样例集（`lane`/`token`/`inflight`/`queue`/`graph`/`seed` 等点名）；
- T3 组件枚举漂移钉＝码面 `COMPONENTS` 值集与 `monitor.js` 字面 `data-mx-section`/opts 现读取值对读脚本绿（漂移即红＝S-4 防三源）；
- T4 切缝①钉＝ast 扫容器＋monitor_ext 新增腿：零 `jsonl`/`ledger-metering`/`metering` 引用字样＋零 open(账本路径)；
- T5 空数组对等钉＝无申报时 `answer('/ext.json')` 读数＝改动前读数＋仅 `plugin_sections: []` 一键（夹具对比）；
- T6 撞名去重＋fail-soft＝坏申报＝空段＋归因行，永不 raise。
- 运行读数＝`python tests/selftest_observability_container.py` 退出 0。

**禁动面（零触碰清单）**：`gateway/collector_proxy.py`（A8 状态报文 :653-698 零触碰硬钉）／`gateway/plugin_registry.py`（REG 产物零回改＝消费非改写）／`gateway/keyauth.py`·`ledger_watchdog.py`·`switch_proxy.py`·`paths.py`／`monitor/monitor.html`·`monitor.css`·`ext.js`·`monitor-sprite.svg`／`reporting/**`／`config.json`·`data/**`·`logs/**`／`.collab/designs/**`·`DECISIONS.md`／`docs/**`／A 契约面＝unified-status/v0·/ledger-metering·chat/messages·401 报文零触碰＝回归硬钉（G4）；CHANGELOG/MANIFEST 零触（零行为变＝无 bump 义务，沿版本针逻辑）。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_observability_container.py` 退出 0（T1–T6 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-5 五枚（写集闭集直证）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- gateway/collector_proxy.py docs/ config.json data/` 输出**空**；
- G4 回归沿册：`python tests/selftest_monitor.py`、`tests/selftest_gateway_status.py`、`tests/selftest_meter_exit.py`、`tests/selftest_proxy.py` 各退出 0（A 契约＋观察面不回归）；
- G5 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10**；
- G6 切缝④机检读数＝S-5 T2 输出空违规集（脚本单跑亦可）；
- G7 切缝①机检读数＝S-5 T4 输出空违规集；
- G8 `python -c "import ast;t=ast.parse(open('gateway/collector_proxy.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 对 ANCHOR 恒等（主链零改）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；`plugin_sections` 缺省空＝零可见变化＝零换窗需求；真实插件段上线＝插件侧申报在场后另行观察（无独立灰度窗）。

**证伪条件（票级）**＝G3/G8 非空/非恒等＝越界＝回退修票；G4 任一红＝A 契约或观察面回归＝缺陷票回流；G6/G7 违规集非空＝切缝击穿＝收口门回退。

### ④ 边界约束

- 票间关系＝前置＝REG 票（申报源）；本票容器**不**为账本读出口提供任何腿（F-5 出口腿族归容器 seq 腿后续票）；ENVFACT 后续票的「系统环境基础读数」入壳＝经本容器组件渲染，两票写集零交集。
- 投产换窗权属＝用户口令专属；本票零排换窗（缺省空对等＝无换窗动作）。
- 同源与引用纪律＝组件枚举单真源＝S-1 码面（注记只指不搬）；`render_hint` 语义＝契约 §一 指针制（内核不解释）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-OBS-20261213-1]`＋Refs 三钉；开工前置闸两枚＝①REG 施工完工回执落账且 `gateway/plugin_registry.py` 现读在场②排刀闸主理开工单点名（沿册）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝`gateway/observability_container.py`·`monitor/monitor_ext.py`·`monitor/monitor.js`·`data-defs/render-hint-components.md`·`tests/**`（tests 通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/plugin_registry.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`config.json`·`data/**`·`logs/**`·`monitor/monitor.html`·`monitor/monitor.css`·`monitor/ext.js`·`docs/**`·`CHANGELOG.md`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`edb3ac14ec692f12`（族体）／`cbcf42197fef4842`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/` 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、终裁在册（原候裁一枚·主理已裁·随黄线放行落笔）

1. **render_hint 开放组件名集**＝**终裁＝甲**：开放组件名集＝`{metric-card（opts: sparkline/speed/split-value）, multi-sparkline}`（＝monitor.js 现码面工厂＋opts 取证枚举）；`state-card` 族**不开放**＝白纸沿票面；乙＝扩含 `state-card` 族开放位／丙＝主理另定名＝驳回登记。S-1 码面枚举按甲落值＝现面正文已按甲书写＝零迁移。

**不挂候裁面（点名勿呈）**＝切缝①④（既入册禁重议）／观察在内·只读不控边界（MONITOR-ZONE 已裁）／unified-status/v0 零触碰（A 契约册）／Q4 身份键并轨（归 C2 面刀三）。

**随修注（QA 票前复核黄线随修·append 段·正文不回改·本注为效力载体）**

- 随修注①（原票面 :91 票间关系行）＝「两票写集零交集」改「两票写集**仅条件交集**＝ENVFACT 乙枝 S-5（现乙枝已裁＝该交集转正为**实交集**）＝串行序 OBS 先行不变；撞面登记以 ENVFACT 票 §④ 为准」。正文 :91 不回改。

（票体完）

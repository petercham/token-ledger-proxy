# TK-UNIGW-GUARDPRIO-20261214-1 契约修订＋施工票草稿（架构席）：看护族内显式优先级＝watch-guard 闭集增整数 `priority` 键（小值先起·缺省＝尾部沿现势）·三处一体同笔＋看门狗族内起序消费腿·上层两律（类型级安全启动／世代错峰）凌驾族内序零触

- Status: **正式**（转正笔 2026-12-14·DEC-HOST-20261214-GUARDPRIO-FORMAL 在册·QA 票前复核红0黄2放行＋候裁主理直裁＋随修四注入票＝转正）。
- 票型＝**契约修订＋施工**（写域含 `docs/watch-guard-contract.md`＋`docs/backend-plugin-contract.md` 引用面＋`gateway/` 校验器与看门狗消费段＋`tests/`＋守卫册＝两册三处一体同笔沿 watch-guard/v0 §10 先例）。
- 起草席位＝architect（修票权＝架构）
- 依据＝DECISIONS `.collab/decisions/DECISIONS.md` **DEC-HOST-20261214-GUARDPRIO-DIR**（:505 起·用户裁定 05:56＝同族多实例需要优先级·现裁「同族零序」勘废·载体形制不呈用户＝主理/架构席设计权·缺省枝＝专门字段·索引排序枝驳回预登记）。
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`8093887`（HEAD·工作树干净 `git status --porcelain` 空）。现场码 blob／行数（当轮现钉）：`gateway/ledger_watchdog.py` `d37e1fb2de556969f9e759a343173135d8e52fc9`／**1024**；`gateway/plugin_registry.py` `324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／**212**；`gateway/watchdog-launcher.py` `d78e9de4bc96bcb297be98af69e657bfc7fdf105`；`docs/watch-guard-contract.md` `4f179bc974e7448d377f20f6522adbca4808e7a3`／**85**；`docs/backend-plugin-contract.md` `878c321279ce1d5ce7fb4eba666006accd073c3d`／**88**；`tests/selftest_watch_guard_contract.py` `f92b0ef4f1ce036d379b1512cd5f5750de353eba`／**191**（16 格现势＝GUARD_ITEM_KEYS 16 键闭集钉 :63-68）；`tests/selftest_plugin_registry.py` `814c94a2607cfb5aea325c143fed5d25c8c85aa9`／**243**（24/24）；`tests/selftest_watchdog.py` `1a3f699167dbdb9d87c9ad3733f6c095bb491932`；`config.json.example` `3cf927f24a3aa5e3915d83b9bf99d554ac150308`／**86**（guard_services 三样本全 `enabled: 0`）。
- 编号自查＝tickets 桶＋tickets/drafts＋`.collab/ledger/`＋全 `.collab/` grep "TK-UNIGW-GUARDPRIO"＋`git log --all --grep="TK-UNIGW-GUARDPRIO"` 当轮现读＝**票号体全部零命中**（现读 GUARDPRIO 字样命中仅＝DECISIONS 裁定登记笔 :505/:511 与其 commit message `8093887`＝裁定面非票号面）＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-GUARDPRIO-20261214")[:16]`＝**`000ccf1357b1c098`**；含顺位后缀现算 `sha256("TK-UNIGW-GUARDPRIO-20261214-1")[:16]`＝**`e3451ac9fa0a8203`**
- 候裁点＝三枚（载体形制／契约版本形制／priority 值域与并列处置）＝见 §六 候裁单列·起草席不自拍。
- 止痛归因声明＝不适用（非缺陷票）
- 三问可答字段＝机制本体真源＝DEC-HOST-20261214-GUARDPRIO-DIR 用户裁定（现裁「同族零序」勘废＝watch-guard §7-1 该句为本票唯一被勘废正文）＋§7-1/§7-2 两律保留白纸；三域归属＝仓机制层（看护契约面＋内核消费面）。
- 威胁实例背书＝推演标＋禁入排程重档＝①族内序被做成**第四时序律凌驾类型级闸**＝comfyui 条目凭小 priority 抢在 LLM 闸前起＝显式序与上层闸缠死＝G-T2 上层时序回归格封堵；②索引排序枝的序依赖 JSON 数组在 A→C 转递/装载搬运链漂移＝「禁漂律难成文」＝裁定已预登记驳回＝本票不复活该枝（随册）；③增键在三处一体中断一处＝文档/码面/守卫册脱节＝watch-guard §10 既立缺陷票回流律＋G-T3 三面对读机检封堵。三枚零实发，如实标注推演级。
- 产品闸状态＝判定件指向＝DEC-HOST-20261214-GUARDPRIO-DIR；`docs/watch-guard-contract.md` §2/§7/§10；`docs/backend-plugin-contract.md` §一 guard_entries 段＋§五 三处一体；设计先行件 `.collab/designs/TK-UNIGW-20261213-design.md` §三 看护段（引用不回放）。
- 产品符合性确认＝缺省零填报态＝现行为逐字节零变化（无 priority 键＝排序腿恒等＝起序沿现势）＝零换窗需求申报一行；填报权属用户 config 面＋C2 申报面（另笔交棒）。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- 被修契约＝`docs/watch-guard-contract.md`（blob `4f179bc9…`／85）：§2 条目字段闭集 16 键表（:18-35）＋三条件白纸（:37-41）；**§7 时序律四条**＝①类型级安全启动（:63·句尾「**同族成员之间零序**」＝本票勘废对象·用户裁定 2026-11-24 的上层射程保留、零序子句勘废）②世代错峰 `port_gens`（:64）③child_alive 防重拉（:65）④条目内依赖语义（:66）；§10 变更纪律（:85）＝三处一体真源。
- 联动契约＝`docs/backend-plugin-contract.md`（blob `878c3212…`／88）：§一 guard_entries 段（:34-45）＝「字段闭集＝watch-guard/v0 §2 全 **16 键**引用制照登」（:36-37 列举行）＝增键触本引用面；§五（:74）契约版本＝backend-plugin/v0＋字段增删必经票三处一体沿 watch-guard 先例。
- 校验器码面真源＝`gateway/ledger_watchdog.py`（blob `d37e1fb2…`／1024·当轮现读锚）：`_validate_guard_item` def **:271**（返回 dict 闭集 :300-341＝16 键 materialise·缺省回落律 `_bounded_range` :261-268）；`read_guard_services` :344；`fetch_watchlist` :379（docstring :382-385「Instance-level ordering … ADVISORY and stripped（wait_for forced off）」＋strip 腿 :410）；`guard_cycle` :491（逐条目按 services 列表序迭代＝起序现势＝列表到达序）；`apply_type_gate` :760（「members within a family carry no order at all」:767＝同轮勘废句码面镜像）；主环 merge 腿 `services = services + extra` :997→`apply_type_gate(services)` :1002→`guard_cycle(...)` :1012-1013。
- 注册校验器引用锚＝`gateway/plugin_registry.py`（blob `324e91c5…`／212）：`validate_plugin_declaration` guard_entries 存在级形状段 :107-131＋docstring :71-72 白纸「深度合法性归看护侧 `_validate_guard_item`＝两层各持不互侵」＝可选键增材对该面**预期零改动**（G-T4 自证格）。
- 守卫册真源＝`tests/selftest_watch_guard_contract.py`（blob `f92b0ef4…`／191）：`GUARD_ITEM_KEYS` 16 键闭集钉（:63-68）＝三处一体「键闭集断言随动」落点；T1-T5 现面。
- 上层两律凌驾面（不动白纸）＝`apply_type_gate` 全函数零触＋`guard_cycle` 依赖代际闸（:530-573 `port_gens`/`synced_gen`/stabilize 窗）零触＋§7-2 契约正文零触＝priority 只排「同族条目在同 pass 内的拉起问讯次序」，永不代替代际闸/类型闸。
- 裁定登记笔＝DECISIONS `DEC-HOST-20261214-GUARDPRIO-DIR`（:505-512）＝缺省枝＝专门字段／索引枝驳回预登记＝随册不呈用户／三处一体＋看门狗消费语义＝族内按 priority 序起／跨面交棒另笔。

## 〇、四字段自包含

### ① 目标

一句话终态＝看护条目闭集增**整数 `priority` 键（缺省＝尾部沿现势）**＝看门狗同 pass 内族内起序按 priority 小值先起、缺省组排尾、组内到达序稳定不变；类型级安全启动与世代错峰两律**凌驾族内序零触**；两册（watch-guard＋backend-plugin 引用面）＋校验器码面＋守卫册**同笔三处一体**。缺省不填报＝现行为逐字节零变化。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面·条件枚随 §六 候裁落定启用）：**

```
docs/watch-guard-contract.md            ← S-1 §2 表增 priority 行＋§7-1 零序子句勘废改写＋版本/效力面随 H-2 落裁
docs/backend-plugin-contract.md         ← S-2 §一 引用制照登行 16 键→17 键（增 priority 具名）＋版本面随 H-2
gateway/ledger_watchdog.py              ← S-3 校验器增键 materialise＋族内起序排序腿＋两处 docstring 随动
tests/selftest_watch_guard_contract.py  ← S-4 守卫册：闭集钉 17 键＋T6/T7/T8 新格（见 §③）
gateway/plugin_registry.py              ← S-5 条件枚＝缺省零改动（G-T4 自证）；仅 H-3 采乙/丙枝时启用形状腿随动
config.json.example                     ← S-6 条件枚＝主理落裁样例行教形制与否（沿 O4 全 enabled:0 纪律）
tests/selftest_plugin_registry.py       ← S-7 条件枚＝仅 S-5 在岗时计数随动
```

**S-3 校验器增键（缺省枝＝H-1 甲载体）**：

1. `_validate_guard_item` 返回 dict 增 materialise 键 `priority`：填报＝int（**非 bool**，沿 port 校验 `isinstance(x,int) and not isinstance(x,bool)` 先例）且落在值域（缺省枝＝有界 **1–999**，越界/非整＝回落缺省**不 drop**＝沿 `grace_s` 限界回退律＝与 per-item drop 制相容）；未填报＝缺省哨兵 `None`＝排序腿读为「尾组」。
2. 排序腿（新函数 `order_family_priority(services)`·暂名＝命名归执行席随裁）＝插入位置＝主环 `services = services + extra`（:997）之后、`apply_type_gate(services)`（:1002）之前：稳定排序，键＝`(family 值, priority is None, priority, 到达序)`＝family 分组（None 自成一组）、组内小值先起、缺省组排尾、缺省组内与同值组内均**到达序稳定**（Python `sorted` 稳定性直证）。
3. **watchlist 交棒腿语义白纸**：`fetch_watchlist` 现制「wait_for forced off」（:410＋docstring :382-385）保留零改；`priority` 经 `_validate_guard_item` 在场即随行（交棒条目携键＝族内序照吃；不携＝缺省尾组）＝交棒面零新增剥离。
4. docstring 随动＝`read_guard_services` 段 :350-353（"type-level gate … ONLY sequencing" 句改＝族内序增列、类型级闸仍上层）＋`fetch_watchlist` docstring（ADVISORY 句补 priority 随行白纸）＋`apply_type_gate` docstring :767 枚（"carry no order at all"→按 H-1 落裁改写＝码面镜像同步勘废）。

**S-1/S-2 契约文书面**：

- §2 表增一行＝`priority`｜族内起序（小值先起·缺省＝尾部沿现势到达序）｜缺省 `None`·int·有界随 H-3。
- §7-1 句「同族成员之间零序」**勘废改写**＝「同族成员间按 `priority` 显式序（缺省＝到达序沿现势）；类型级安全启动与世代错峰两律**凌驾族内序**（族内序只排同 pass 拉起问讯次序，不代替代际闸）」＝改写文本以 H-1/H-2 落裁后终稿为准。
- §7-2/§7-3/§7-4 正文零触；§10 变更纪律零触（三处一体律自身不改）。
- backend-plugin §一 引用行照登增 `priority`（17 键）＋K-1② 列举行随动；版本效力面随 H-2。

**禁动面白纸（两律凌驾＝上层时序不动）**＝`apply_type_gate` 函数体零触／`guard_cycle` 全体零触（依赖代际闸/stabilize 窗/child_alive/防重拉节拍）／`port_gens` 语义零触／§7-2 契约正文零触／三条件白纸（可关可拉绝对路径）零触／`enabled` 语义零触。

**S-4 守卫册新增格（免真机 in-process 沿现册形制）**：

- T6 缺省零变化钉＝无 `priority` 键的样本 config 过校验器＋排序腿＝输出条目序与输入到达序**逐位相同**＋除新增 `priority: None` 键外全字段逐字段对等（＝G-T1 载体）。
- T7 族内序＋上层凌驾钉＝夹具多族多优先级（comfyui 组携 priority 1/2＋缺省混排、llm 组缺省）＝排序腿组内小值先起、缺省组排尾、同值稳定；**随后 `apply_type_gate` 照常给 comfyui 条目挂 `wait_for` 闸＋stabilize≥60 不变**＝priority 小值不绕类型闸（＝G-T2 载体）。
- T8 三处一体对读钉＝`GUARD_ITEM_KEYS`（码面闭集）↔ `watch-guard-contract.md` §2 表字段名行（文档面）↔ `backend-plugin-contract.md` §一 引用行键列举 ↔ `config.json.example` 样本键集（若 S-6 在岗）＝四读同一＝任一脱节即红（§10 脱节回流律的机检化）。
- T1 闭集断言随动＝`GUARD_ITEM_KEYS` 16→17（含 `priority`）。

### ③ 验收标准（全机械可判）

- **G-T1 缺省不填＝现行为逐字节零变化守卫格**＝`python tests/selftest_watch_guard_contract.py` 退出 0 且 T6 绿：无 priority 键输入→输出序逐位相同＋除 `priority: None` 外逐字段对等；＋`python tests/selftest_watchdog.py` 挂 **≥47/48 基线不恶化钉**（OPS-1213-WLRETIRE 环境既成红在册沿 LLMPROBE Y2 口径）。
- **G-T2 上层时序回归格（类型级/世代两律凌驾族内序）**＝T7 绿＋`selftest_watch_guard_contract` T3/T4 现格零反转＋`git diff <ANCHOR>..HEAD -- gateway/ledger_watchdog.py` 中 `apply_type_gate`/`guard_cycle` 函数体行段**零命中**（git diff hunk 定位直证）。
- **G-T3 三处一体同笔核验格**＝T8 绿（码面↔两册↔样例四读同一）＋`git diff --name-only <ANCHOR>..HEAD` 必同时含三件：`docs/watch-guard-contract.md`＋`gateway/ledger_watchdog.py`＋`tests/selftest_watch_guard_contract.py`（backend-plugin 引用面随 H-2 落裁必含或必零触＝按裁枝登记）。
- G1 `python tests/selftest_watch_guard_contract.py` 退出 0（16＋新格全绿）。
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ 写集闭集（exact 枚数随 H-1/H-2/H-3 落定）。
- G3 禁动面零触＝`git diff <ANCHOR>..HEAD -- config.json data/ logs/ monitor/ reporting/ gateway/collector_proxy.py gateway/keyauth.py gateway/hook_registry.py gateway/observability_container.py gateway/env_probe.py gateway/env_profile.py gateway/keys_pull.py gateway/switch_proxy.py start*.bat docs/unigw-architecture.md docs/STRUCTURE.md CHANGELOG.md MANIFEST.md` 输出**空**。
- G4 `python tests/selftest_plugin_registry.py` 退出 0（24/24 零回退＝S-5 缺省零改动自证沿册；S-5 在岗则随裁改计数）。
- G5 回归沿册各退出 0（沿 DAYPROC/LLMPROBE 形制）：`selftest_proxy`＋`selftest_bzone_hooks` 7＋`selftest_gateway_status` 18＋`selftest_meter_exit`＋`selftest_monitor`＋`selftest_observability_container`＋`selftest_env_profile`＋`selftest_keys_pull`＋`selftest_seq_leg`＋`selftest_registry`＋`selftest_daily_report`（`selftest_watchdog` 已挂 G-T1 基线钉不重列）。
- G6 仓根受版本文件数恒等＝**11**（本票写集零仓根增长直证·STRUCTURE §四 机检期望沿册）。

**灰度判据（票内声明字段）**＝缺省零填报态＝零行为变化＝零换窗需求；填报窗＝用户 config 面单条目试填（样本全 `enabled: 0` 不出样例生效窗＝C2 三实例实际填报经申报面另笔）＝收口读数＝看护日志起序行与 priority 填报序一致＋类型级闸等待行在场＝两格齐绿收口；任格红＝回退（revert＋重启看护）＋缺陷票回流。

**证伪条件（票级）**＝G-T1 序不等＝缺省行为被改＝即停回退；G-T2 任一红＝上层两律被触＝即停上报（§7 契约不变量硬面）；G-T3 三件不齐＝三处一体脱节＝按 §10 缺陷票回流；G3 非空＝禁动面被触＝即停回退。

### ④ 边界约束

- **本票射程＝C1 仓三处一体＋看门狗消费腿**；**跨面交棒另笔白纸**＝①C2 申报面（`guard_entries` 三实例 A/B/V6 实际填报 priority）＝C2 仓侧另笔（本票契约增键只开放填报权＝C2 现码零改自证沿「注册一条目同等待遇」制）；②A→C 转递链／config 键装载搬运＝JSON 载荷增可选键＝搬运链零语义（索引枝驳回预登记随册＝序不依赖数组位＝本票排序键字段化＝禁漂律成文载体＝priority 字段本身）。
- 契约版本形制（watch-guard/v0→v1／backend-plugin 引用面记法）＝**候裁 H-2 不自拍**＝两册版本面正文随裁落字。
- 上层时序律＝类型级安全启动（用户裁定 2026-11-24 射程保留）＋世代错峰＝凌驾族内序＝白纸不动（禁动面已列 G-T2）；族内序只排同 pass 拉起问讯次序＝永不代替代际闸/类型闸/stabilize 窗。
- `watchdog-launcher.py`／锁律／heartbeat／crash log 面零触；`enabled`·三条件·drop 制语义零改（新增校验腿一律回落不 drop＝与「永不 raise」律相容）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-GUARDPRIO-20261214-1]`＋禁 @＋Refs 三钉（票面路径＋DECISIONS GUARDPRIO-DIR 节＋countersign 族体）；施工笔起笔现读覆写 ANCHOR＋重钉 blob。
- 串行声明＝与 `TK-UNIGW-GATE-20261214-1`（正式·不在飞）写集不交（其写集＝collector_proxy 域）；与 `TK-UNIGW-LLMPROBE-20261214-1`（正式·在飞可能）写集不交（本票零触 plugin_bootstrap/plugins 域）；`gateway/ledger_watchdog.py` 当前无他票在飞写集（排刀现读对钉归执行期）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs（随候裁落定·缺省枝）＝`docs/watch-guard-contract.md`·`docs/backend-plugin-contract.md`·`gateway/ledger_watchdog.py`·`tests/**`·`config.json.example`；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/plugin_registry.py`（S-5 落裁乙/丙才解禁）·`gateway/keyauth.py`·`gateway/hook_registry.py`·`gateway/observability_container.py`·`gateway/env_probe.py`·`gateway/env_profile.py`·`gateway/keys_pull.py`·`gateway/switch_proxy.py`·`config.json`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/unigw-architecture.md`·`docs/STRUCTURE.md`·`CHANGELOG.md`·`MANIFEST.md`·`start*.bat`·`.collab/designs/**`·`.collab/decisions/**`·`.archive/**`；
- countersign 呈报＝`000ccf1357b1c098`（族体）／`e3451ac9fa0a8203`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍·呈拍自检随行）

1. **候裁 H-1＝载体形制**（用户裁定＝不呈用户·主理直裁通道）：
   - 甲＝**专门字段**（裁定缺省枝＝起草按此预占全部规格面）＝`guard_entries` 增整数 `priority`＝小值先起、缺省＝尾部沿现势到达序；
   - 乙＝数组索引排序枝＝**驳回预登记随册**（裁定在册＝序依赖 JSON 数组在 A→C 转递/装载搬运链稳定性＝脆性＋禁漂律难成文）＝本票不复活·列出仅随册；
   - 丙＝主理另定形制。
2. **候裁 H-2＝契约版本形制**（v0→v1 vs v0 内兼容增键＝起草席不自拍）：
   - 甲＝**v1 升版**＝watch-guard/v1＋backend-plugin 引用面记法随动（版本名族 `域/vN` 对称律在册）＝语义＝闭集变更显式化＝代价＝C2/NAS/对位面记法联动检索面加宽；
   - 乙＝**v0 内向后兼容增缺省键**（起草缺省推荐）＝缺省不填＝现行为逐字节零变化＝闭集增键必经票纪律在场（§10 已立）＝版本零动＝代价＝同 v 版内容演化沿 WATCH/REG 既成实践；
   - 丙＝主理另定（含只升 watch-guard 不触 backend-plugin 版本号＝引用行只改键列举不改版本记法）。
3. **候裁 H-3＝priority 值域与并列值处置**：
   - 值域子目：甲＝有界 **1–999**（起草缺省＝沿 `_bounded_range` 限界回退族先例）／乙＝任意 int（无界）／丙＝主理另定界；
   - 并列处置：甲＝**允许并列**（起草缺省）＝并列内到达序稳定＝校验器零负担＝与 per-item drop 制天然相容；乙＝允许并列＋merge 处一行归因提示（同族同值≥2 一行日志＝不 drop 不拒）；丙＝**禁止并列**＝merge 处 roster 级校验拒收＝与「drop 单条永不 raise」制存在张力（后加条目可能致先条目被拒＝风险登记）＝采丙须校验落位与语义随裁补白纸；
   - 非法值处置随册不呈＝非 int/越界＝回落缺省不 drop（沿 grace_s 限界回退律＝起草已预占 G 面）。
- 随拍登记（非独立候裁）＝看护是否属 `GATEWAY_VERSION` 族针面＝看护本体独立进程不入网关版本针＝缺省零填报零可见变化＝缺省不动；若主理判看护日志起序行面需记 rev＝随裁落字。S-3 排序函数命名／S-6 样例行教形制与否＝随裁落字。

**终裁在册（候裁 H-1／H-2／H-3＋随拍登记项·主理已裁·手段级直裁·随 QA 黄线放行落笔·正文不回改·裁定真源＝主理直裁令 2026-12-14）**

- **候裁 H-1 载体形制＝终裁＝甲**＝**专门字段**＝`guard_entries` 增整数 `priority`（小值先起·缺省 `None`＝尾组沿到达序）＝起草预占全部规格面转正即终值（S-3 校验器增键＋排序腿即终形制）。乙＝数组索引排序枝＝**驳回登记·不复活**（裁定预登记在册＝序依赖 JSON 数组在 A→C 转递/装载搬运链漂移＝脆性＋禁漂律难成文）；丙＝**未采登记**。
- **候裁 H-2 契约版本形制＝终裁＝乙**＝**v0 内向后兼容增缺省键**＝watch-guard/v0 版本记法零动＋§7-1 子句修订随票入 v0＝缺省不填零变化＋「字段增删必经票三处一体」纪律已在场（watch-guard §10＋沿 CONTRACT rev-CHECKOUT 先例＝同版内容演化沿 WATCH/REG 既成实践）。甲＝v1 升版＝**驳回登记**（无消费方需要版本针断裂＝现势申报面零填报零迁移＝升版代价 C2/NAS/对位面记法联动检索面加宽无对应收益）；丙＝**未采登记**。
- **候裁 H-3 值域与并列处置＝终裁＝值域甲＋并列甲**：
  - 值域＝**甲 有界 1–999**＝非法值处置随裁成立＝非 int（含 bool）/越界＝回落缺省 `None` **不 drop**（沿 `_bounded_range` 限界回退律 :261-268＋`grace_s` 先例＝与 per-item drop 制「永不 raise」相容）；乙（无界 int）／丙（另定界）＝**未采登记**。
  - 并列＝**甲 允许并列**＝并列组内到达序稳定（`sorted` 稳定性直证）＝校验器零负担；乙（并列＋merge 处一行归因日志）＝**YAGNI 驳回登记**；丙（禁止并列＋roster 级拒收）＝与「drop 单条永不 raise」制存在张力（后加条目可能致先条目被拒）＝**白纸随册不采登记**。
- **随拍登记项随裁成立**＝看护不入 `GATEWAY_VERSION` 族针＝缺省不动成立（看护本体独立进程）；看护日志起序行不记 rev。
- 候裁落定后写集/租约收敛＝**S-5（plugin_registry 形状腿）／S-7（其计数随动）两条件枚不启用**（H-3 甲/甲＝缺省零改动自证格 G-T4/G4 生效＝`plugin_registry.py` 留 deny_globs）；写集终态＝四必枚（两册＋`ledger_watchdog.py`＋守卫册）＋S-6 条件枚（样例行教形制与否归主理随裁落字）；G-T3 backend-plugin 引用面按随修注③改「必含」（乙裁＝引用行 16→17 必触）；§五 path_globs/deny_globs 形制随此收敛不变（S-5 解禁分支作废）。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理转正笔，Status 不动＝本笔不改 Status。）

**随修注（QA 票前复核黄线随修＋观察随带·append 段·正文不回改·本注为效力载体·真源＝`.collab/returns/qa/TK-UNIGW-GUARDPRIO1-prereview-receipt.md`〔判词＝红0黄2绿放行·随修两枚 Y1/Y2·观察五枚 O1-O5·commit 35185d8〕）**

- **随修注①（Y1 行锚勘正两枚）**＝正文 :22/:51 「主环 `services = services + extra`（:997）」行锚勘正＝**`:996`**（:997 现读＝type-level gate 注释行首行·本笔当轮现读对钉）＝插入位语义不变（merge 之后、`apply_type_gate(services)` :1002 之前）；连带正文 :26 引用 DECISIONS 节「DEC-HOST-20261214-GUARDPRIO-DIR（:505-512）」勘正＝该文件现长 :511＝节尾作 **`:511`**。正文不回改，行锚效力面值以本注为准。
- **随修注②（Y2 排序键 None 安全形制·定稿落字·关键）**＝正文 :51 排序键字面 `(family 值, priority is None, priority, 到达序)` 在 family=None 条目上**不成立**（QA 最小现跑直证＝元组比较首差位 `None < str` 抛 `TypeError`；`family` 缺省可为 None＝码面 :321-322＋`config.json.example` 第三样本 `gate-comfy-split` 现读无 family 键）。**定稿形制（本注为序键效力真源）**＝排序腿键＝`(famFirstIdx, priority is None, priority, 到达序号)`＝`famFirstIdx`＝该条目 family 值（`None` 亦作族键参与）在输入列表中的**首现位置序号**＝键全 int＝None 可比较；族分组＝按首现序分组（None 自成一组）、组间＝首现序、组内＝`(priority is None, priority)` 小值先起缺省组排尾、并列与缺省组内到达序稳定。**＋快速路径白纸**＝全列表 priority 值均为 `None` 时排序腿**恒等返回原列表**（一行短路）＝钉死 T6 与 §产品符合性确认「缺省不填＝现行为逐字节零变化」承诺。＝主理示例形制 `(0 if fam is None else 1, fam or "", …)` 的族名字母序参与键**不采**（登记理由＝缺填报态下不同族条目会被字母序重排＝违反零变化承诺＝本定稿系其「等价 None 可比较形制」授权内的自洽落字＝按码面定稿归架构席）。**T6 夹具增格随注白纸**＝夹具须含**缺 family 条目一枚**（现物对位＝`config.json.example` 第三样本形制无 `family` 键）＝钉该面入验收格（G-T1 载体随动）。
- **随修注③（O3 转正必带·G-T3 措辞勘正）**＝G-T3 「backend-plugin 引用面随 H-2 落裁必含或必零触」措辞勘正＝**「必含」**（按 watch-guard §10 照录节反向适用律＝改码不随文即红；H-2 乙已裁＝引用行键列举 16→17 必触＝「必零触」分支实不成立＝作废）。
- **随修注④（O4 转正必带·T8 四读同一性定义白纸）**＝T8「四读同一」须措辞定义＝效力口径＝①文档册（watch-guard §2 表字段名）与引用册（backend-plugin §一 引用行键列举）↔ 码面 `GUARD_ITEM_KEYS` **全名对等**（等集）；②`config.json.example` 样本键集 **⊆ 闭集**（非等集＝现读三样本均缺 `watch_url`/`wait_for`/`stabilize_s`/`wait_timeout_s`/`dep_timeout_action`＝子集判据）；③名形对应一行白纸＝§2 表 `launch.cmd`/`launch.cwd` ↔ 码面键 `cmd`/`cwd`（launch.cmd 名形对应表具名＝施工笔落字）。
- 观察处置登记＝**O1/O2/O5 登记级不随带**（O1 钉上界安全口径可沿；O2 措辞留；O5 排刀现读归执行期＝票面条款已覆盖）。

（终裁＋随修落笔＝架构席起草续接笔·2026-12-14·只改票面零代码；Status 不动＝drafting→正式转正笔归主理。）

**放行登记（主理·2026-12-14 转正笔·DEC-HOST-20261214-GUARDPRIO-FORMAL 在册）**

- 转正＝Status drafting→**正式**（搬桶 tickets/ 随本笔·沿 KERNEL4/HOOKSEQ 先例形制）；写集终态＝四必枚＋S-6 条件枚（S-5/S-7 不启用白纸随裁）。
- 开工前置闸＝无硬前置成立（消费段/两册/守卫册真源全在本面在岗）；开工＝候排刀闸点名＋换码窗（开发调试期主理自主沿册）；与 GATE 票不同文件族可并行排刀资格登记，与 LLMPROBE 同撞 collector_proxy 面与否按票面写域现读判。
- 跨面联动白纸＝C2 三实例申报面填报权开放（填否归 C2 另笔知会）；A/转递链载荷增可选键零语义搬运。

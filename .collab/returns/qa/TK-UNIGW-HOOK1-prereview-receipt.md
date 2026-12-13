# TK-UNIGW-HOOK-20261213-1 票前复核回执（qa·沈得严·审票面不审码）

- 复核对象＝`.collab/tickets/drafts/TK-UNIGW-HOOK-20261213-1-bzone-hooks.md`（117 行·Status=草稿·票面自钉 ANCHOR=`8e51cfc`）
- 本席当轮现场读数＝HEAD `c8f48f5`（＝草稿笔·main＝origin 齐平）；`git status --porcelain`＝四枚未跟踪＋monitor_ext 修改态＝ENVFACT 在飞产物＝只读未动未判违规（任务单白纸）。**复核窗漂移如实登记**：回执落笔当轮 HEAD 已进 `11ee9cb`（ENVFACT 54b70a7 施工笔＋host 记账笔入链）；对本票关键事实零影响＝`gateway/collector_proxy.py` blob 仍 `b107a2f4…`／2265 行恒等直证（ENVFACT 收口笔 G8 同款自证＋本席现读）。
- 纪律＝全程只读＋只写本回执；不改票面/设计/代码/账本；回执笔可 commit 不 push；租约与 seat-permissions 只读现读。
- 状态：**收线**（总判＝**黄＝放行（转正前随修注）＝红零枚·黄一枚 Y1·观察三枚 O1-O3**）

## 一、钉值对账（本席当轮独立现算）

- **blob/行数四枚全中**：`collector_proxy.py` `b107a2f4…`／2265 ✓／`plugin_registry.py` `324e91c5…`／212 ✓／`observability_container.py` `a7a86fda…`／110 ✓／`selftest_proxy.py` `934cd7aa…`／3253 ✓（`git hash-object`＋`wc -l` 现算逐字符吻合）。
- **countersign 两值现算全中**：sha256("TK-UNIGW-HOOK-20261213")[:16]＝`eb2d0c1a310a8fd4` ✓／含顺位后缀＝`8d66ac5518adf45c` ✓（双值自洽照登沿先例）。
- **编号唯一性独立复查**：全 `.collab/` grep "TK-UNIGW-HOOK"＝tickets 桶＋drafts＋ledger 现读＝命中仅本草稿票自身（含文件名）；`git log --all` grep "HOOK"＝仅 c8f48f5 草稿登记笔自身＝票面「全部零命中」陈述口径＝「不占号」成立 ✓。
- **前置票两枚消费对象在场直证**：`plugin_registry.py` 在岗（REG 节点4 收口在册）✓／`observability_container.py` 在岗（收口登记笔 682bbfb 链上在场）✓。
- **ENVFACT 零交集陈述复核**：ENVFACT 票 deny_globs 现读具名含 `gateway/collector_proxy.py` ✓＝本票与其写集零交集属实；其租约 path_globs 含 `monitor/monitor_ext.py`＝与 HOOK 写集仍零交集 ✓。

## 二、四字段自包含＝绿

①目标一句话终态可判（挂点件＋两语义族挂点位＋守卫一枚＝只定义挂点位与 fail-soft 不搬家）✓；②规格＝写集三枚 exact／S-1 四则／S-2 挂点位逐位／S-3 T1-T7＋运行读数 ✓；③验收 G1-G8 全命令＋期望读数 ✓；④边界＝射程／四枚射程外点名／换窗权属／引用纪律／commit 纪律／在飞票关系闭环 ✓。票型九类取一✓；三问可答豁免申报一行✓；三域归属✓；威胁实例背书推演标✓；产品闸判定件三指✓；产品符合性申报一行✓；前端三闸不适用申报✓；候裁单列未自拍✓；claim 零引用如实申报✓。

## 三、引用真源对钉（collector_proxy blob `b107a2f4…` 当轮现读·逐锚）

- **GWABSORB 节**＝:1275-1359 ✓（:1275 注释节起／:1358 `return (new_obj, from_val)`／:1361 `class Handler` 节止）；`_CTX_SLACK` :1287 ✓／`_ROOM_RE` :1288 ✓／`_FIT_RE` :1289 ✓／`_overflow_plan` :1292 ✓／`_anthropic_overflow` :1326 ✓／`_fit_rewrite` :1334 ✓。
- **三调用点**：①:1563（含 :1566 同段 `_fit_rewrite`）✓；②:1733（含 :1735）✓；③:1814（含 :1817）✓＝票面 §② 引 :1563/:1733-1735/:1814-1817 与 §引用真源引 :1555-1566/:1726-1735/:1812-1818 两种区间互洽全中。
- **引擎观察节**＝:313-510 ✓；`_ENGINE_LIVE_TTL_S` :314 ✓／`_engine_live_cache` :315 ✓（无锁重绑注释 :316-318 ✓）／`_engine_key` :341 ✓／`_engine_fetch` :358 ✓／`_pos` :373 ✓／`_live_lineage` :377 ✓／`_live_prom` :409 ✓／`_live_llamacpp` :425 ✓／`_LIVE_PROM_NAMES` :450 ✓／`_engine_live_snapshot` :455 ✓／缓存写 :510 ✓。
- **挂点位语义前提对钉**：TTL 早返实位 :478-479（cache 命中 return），:480 起为 opener 构造注释＋adapters 分派腿＝票面「:480 缓存判定之后、adapters 分派之前」＝该位 T4「命中臂仍写 TTL 缓存（:510）」在挂点之后可达 ✓＝挂点位选择与 T4 断言自洽。
- **usage 节零触碰引用**＝:1224/:1231/:1237 ✓＋调用点 :1778/:1784 ✓；Gate 族 :153-302 ✓（:153 class Gate／:302 `_last_limit`）；`_gateway_status_payload` :653-698 ✓（:698 报文闭括）；`/ledger-metering` :1954 ✓；Recorder :131-150 ✓。
- **selftest_proxy 守卫格**＝INTK-0080 组 :1985-2070 ✓；A-9 互斥注先例＝:2003-2016 注释白纸＋:2012 族针（票面引 :2008-2016 微偏起笔、落点组内）＝见 O1。
- **契约/架构书/设计件**：`backend-plugin-contract.md` blob `878c3212…`／88 行 ✓（§二 :51-55 ✓／§五 :71-77 ✓）；`unigw-architecture.md` blob `185b1fc3…`／48 行 ✓（§六 :36-42 ✓·:41 投产硬门白纸 ✓／§七 :44-48 ✓「内核永不 import 插件代码」:46 ✓）；design blob `64e2068d…`／292 行 ✓（§四 :155-166 ✓·-1 :159 YAGNI 只登记 ✓·-2 :160 可拆探针 ✓·-3 :161 深耦合留内核 ✓·-4 :162「调用点三处可挂单一 hook」✓·总判词 :166 ✓）。

## 四、契约咬合与红线自检＝绿

- 挂点位形制＝内核 import 内核（`hook_registry`）＋插件挂点经对象引用注入＝与架构书 §七「内核永不 import 插件代码／依赖图单向」结构相容＝S-3 T5（ast 扫零插件词表零动态 import）＋T7（词表纯度）两枚机检针在位＝红线有验收格承载 ✓。现码 `collector_proxy.py` grep `importlib|__import__`＝零命中＝T5「字样零出现」判据现势成立 ✓。
- HOOK_IDS 缺省四枚＝B4 三纯函数对位＋B2 探针一枚＝与设计 §四-2/-4 判词逐枚咬合 ✓；乙枝（两枚粗粒度）与 §四-4「单一 hook」字面张力＝票面已具名登记未藏 ✓；B1/B3/业务门/chat 四枚射程外点名勿混入＝与 §四-1/:159、§四-3/:161、契约 §二 口径一致 ✓。
- A 契约四键零触碰验收格在场：G3 diff 空（文档面＋前置票产物）＋G4 INTK-0080 字节对等零反转销账＋G5 回归五册＋零触碰清单（status payload/chat Handler 族/计量出口 :1954/401 族）＝四键各有载体格 ✓。
- 候裁 H-1 单列未自拍＋附段注册载体三选项含「docs/ 扩面归主理定夺」预警＝程序正确 ✓；随拍登记（GATEWAY_VERSION bump）非独立候裁＝形制正确 ✓。

## 五、写集与撞面＝绿

写集三枚 exact（`hook_registry.py` 新建／`collector_proxy.py` 修改／`selftest_bzone_hooks.py` 新建）＝无通配扩面、无磁盘根裸路径、无宿主 Temp、无仓外目录；新件两枚现读不在场（未预建）✓；租约段 seat=engineer＋deny_globs 十三枚与写集交集空；tests 通配沿 METEREXIT/ENVFACT 先例形制（票面 exact 为准）✓。与 SEQLEG 撞面（同文件 collector_proxy）＝**两票面互指白纸串行**（本票 §④「串行开工序沿排刀闸点名不自排」＋SEQLEG §④「码段零重叠：HOOK＝挂点位 insert-only 段／本票＝Recorder 类＋实例化段」互证一致）＝串行关系登记成立，先后归排刀闸 ✓。

## 六、黄随修（放行前带注）＋观察登记

- **〔黄 Y1·G6 恒等值 11→10＝判据面值错＝收口门必假红〕**＝票面 G6「仓根文件数＝**11** 恒等（沿 OBS 先例）」＝本席当轮现跑 `git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l`＝**10**；REG G5／ENVFACT G5／WATCH G5／OBS G5 四枚先例票同判据全部钉 **10**（现读逐枚吻合），OBS 完工链上读数亦 10＝票面「沿 OBS 先例」自述与其所引先例面值互斥。写集三枚零仓根文件＝恒等判据现势基线即 10。机械直证＋数字勘正＝随修注可放行不拆骨架＝沿 METEREXIT 黄Y1／WATCH 黄三枚「登记级碰撞可修」同型先例。**照登不改＝收口 G6 必假红。**
- 〔O1·引用面值精度（登记级·沿 WATCH1 O1 惯例）〕＝①INTK-0080 组面现读「:1985-2070」＝组尾实止 **:2165**（A-2 腿 :2154-2164，:2166 起 INTK-0081）＝票面区间尾切在 A 重放腿中段＝「旗开重放环」引用区间欠覆盖（G4 判据本身＝册级 exit0＋零反转销账＝不受区间引用面值影响＝纯引用精度）；②A-9 互斥注先例引 :2008-2016 实起笔 :2003（GWKEYAUTH attribution 注释头）＝落点组内；③产品闸行「架构书 §六 **刀四条目**」＝架构书 §六 :38-42 无「刀四」标签（其票链列至 seq 腿）＝「刀四＝B 区挂点化（B4/B2）」白纸实位＝**design §六 :207**＝指源应改 design 枚（投产硬门引用 :41 ✓不受影响）。
- 〔O2·G3 枚举完备（防御补齐）〕＝G3 diff 空枚举含 docs/＋config.json＋data/＋monitor/＋reporting/＋plugin_registry＋observability_container＋keyauth＝建议补 `gateway/ledger_watchdog.py`·`CHANGELOG.md`·`MANIFEST.md`（与 §五 deny_globs 具名件对位；写集 exact G2 已兜底＝登记级防御＝沿 SEQLEG G3「防御性登记」同款形制）。
- 〔O3·挂点回读规则宜写死（防丙枝歧义）〕＝S-2 调用点①示例 `plan = _hook_or("absorb_plan", ...) or 内核 _overflow_plan(...)` 的 `or` 回退语义与「缺位＝内核默认」明文有张力：`_overflow_plan` 合法返回域含 `None`（A-2 fail-open＝passthrough）＝甲枝四枚下返回值 falsy 恰等价「缺席/异常」（语义近重合不出事），丙枝主理另定清单返回域不可预设＝建议 S-1 调用纪律补一行白纸「挂点返回值在场（含假值）即终值，仅 `None`＝缺位/异常→内核默认」＝随 H-1 终裁一并落。

## 七、总判

**黄＝放行（转正前随修注）·红零枚·黄一枚（Y1 G6 恒等值 11→10）·观察三枚（O1 引用面值精度三处·O2 G3 防御补齐·O3 挂点回读规则写死）。**

- 四字段自包含、引用真源当轮现读对钉（blob 四枚＋行锚四十余枚逐中、唯 O1 三处精度）、写集 exact 闭集无扩面、红线机检格与 A 契约四键验收格在场、候裁单列未自拍、countersign 双值现算全中、编号唯一性独立复查成立、与 ENVFACT/SEQLEG 撞面登记互洽——判据骨架全部通过。
- Y1＝判据面值数字错（机械直证）＝随修注带过即可，不拆 G1-G8 骨架。
- 本回执＝票前复核判定＝不含改动授权；修票权归架构席。基线登记供施工后对读：G6＝**10**（现跑）／ANCHOR 漂移登记 c8f48f5→11ee9cb（collector_proxy blob `b107a2f4…` 恒等直证）。

（回执完·qa·2026-12-13·全程只读＋只写本回执）

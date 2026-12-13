# TK-UNIGW-SEQLEG-20261213-1 票前复核回执（qa·沈得严·审票面不审码）

- 复核对象＝`.collab/tickets/drafts/TK-UNIGW-SEQLEG-20261213-1-ledger-seq.md`（105 行·Status=草稿·票面自钉 ANCHOR=`8e51cfc`）
- 本席当轮现场读数＝HEAD `c8f48f5`（草稿笔）起复核、落笔窗已进 `11ee9cb`（ENVFACT 54b70a7 入链）＝漂移如实登记；关键事实 `gateway/collector_proxy.py` blob `b107a2f4…`／2265 行两窗恒等直证＝票面全部行锚不因漂移失效。
- 纪律＝全程只读＋只写本回执；不改票面/代码/账本；回执笔可 commit 不 push；seat-permissions 只读现读。
- 状态：**收线**（总判＝**黄＝放行（转正前必带修注）＝红零枚·黄二枚 Y1/Y2·观察四枚 O1-O4**）

## 一、钉值对账（本席当轮独立现算）

- **blob/行数**：`collector_proxy.py` `b107a2f4…`／2265 ✓（`git hash-object`＋`wc -l` 现算吻合）。
- **countersign 两值现算全中**：sha256("TK-UNIGW-SEQLEG-20261213")[:16]＝`7e0eec7d22c12462` ✓／含顺位后缀＝`35c5442df4da8c09` ✓（双值自洽照登）。
- **编号唯一性独立复查**：全 `.collab/` grep "TK-UNIGW-SEQLEG"＝命中仅本稿自身；`git log --all` grep "SEQLEG"＝仅 c8f48f5 草稿登记笔自身＝不占号成立 ✓。
- **版本针互踩陈述复核**：OPS-1213-WLRETIRE 草稿现读＝钉 `rev17v→rev17w` 预占 ✓；现码 :105 `GATEWAY_VERSION = "rev17v"`＋注释 "bump with each functional change" ✓＝S-1 第4条「族针随动不预写死」消解陈述成立、与 GATEWAY_VERSION 现值咬合 ✓。

## 二、四字段自包含＝绿

①目标一句话终态可判（补号腿＋续号腿＋历史行豁免＋fail-open 不破＋出口/状态面零触碰）✓；②写集三枚 exact／S-1 五则（补号规则写死／持久化原子形制 temp＋os.replace／fail-soft 降级链／版本针随动／零触碰清单）／S-2 T1-T7＋运行读数 ✓；③G1-G8 全命令＋期望读数 ✓；④边界＝射程一枚 seq／另两公共键不入／消费腿前置闸不适用直证／票间串行／A 面挂账如实申报／commit 纪律 ✓。票型✓三问豁免✓三域✓威胁背书（K-2 真源先例点名）✓产品闸三指✓产品符合性申报（增性变化＋去重键正交）✓前端不适用✓claim 零引用如实申报✓。

## 三、引用真源对钉（当轮现读·逐锚）

- **Recorder 类 :131-150** ✓（:131 class／:132 `__init__(out_dir, prefix="requests")`／:139-150 write＝锁内日册切换＋append 一行＝唯一实例写出口 ✓；`ts` 缺省腿 :140 ✓；文件名形制 `{prefix}-{day}.jsonl` :148 ✓）；「实例态仅四枚」面值见 O2。
- **三流实例化 :2208/:2212/:2215** ✓（rev12/INTK-0001 注释 :2209-2211/:2213-2214 在册 ✓）。
- **台账行装配尾段**：:1829-1837 CANON_INT setdefault :1836→`self.recorder.write(rec)` :1838 ✓＝行键现面无 seq 直证 ✓。
- **gate-events 撞名事实**：`Gate._seq` :160-161/:205-206 ✓；事件行 :226（queued）/:277（released）带 `"seq"` ✓＝H-3 射程事实成立；**补充事实（票面未列）**：第三事件行 `admitted` :214 **不带 seq**＝见 O3。
- **契约 §三（blob `878c3212…`／88 行 ✓）**：append-only :59 ✓「容器＝内核 Recorder 族（锁＋append＋jsonl＋fail-open）已同源；append-only 不改史」逐字 ✓；seq 两律 :60（①历史行补号或豁免＋缺位不猜沿册②last-seq 持久化＝落位归容器票点名）✓；信封公共键四枚＋F-13 :61 ✓；JQ4 vport 改名另票 :63 ✓；纪律①同名异实禁契约 :11 ✓（H-3 镜像扫描项口径有源）。
- **架构书（blob `185b1fc3…`／48 行 ✓）**：§一 :12 内核五件③（Recorder 族＋信封四键＋seq 两律见契约 §三）逐字 ✓；§六 :39 票链末位「账本容器 seq 腿（last-seq 落位）」✓；:42 未定项登记「seq last-seq 落位」✓＝本票＝未定项裁＋实装载体 咬合；:41 append-only 投产硬门 ✓。
- **DECISIONS 枚**：K-2「采纳＋seq 两律随采（历史行豁免/last-seq 持久化归容器票点名）」内容在两 blob 均在册 :363 ✓；但票钉 `b30284a5…`／388 行＝480a131 时刻面值＝现 HEAD 面已 `bc8d6287…`／404 行＝见 O1。
- **METEREXIT 落定登记⑤**：去重键 (machine_id, stream, file, offset) 现读 :79 ✓；出口透传锁 selftest_meter_exit `set(out)!=set(src)` G2 现读 :257-258 ✓＝行增键随带＝该锁天然不破陈述成立 ✓；`/ledger-metering` 读段 :1039 起 ✓（段尾精度见 O4）。
- **G8 基线**：import 节点现跑＝**20** ✓（与 OBS/ENVFACT 链上「import 节点 20 恒等」读数同面＝恒等判据可判）。

## 四、红线自检＝绿（除 Y1 具名冲突）

- append-only 纪律：历史行不补号＝豁免枝白纸两处（§引用真源末条＋§④）＋S-2 T4 旧册逐字节差分空钉＋G7 ast 扫零 `open("w"/"r+b` 形制＝三载体在场 ✓；豁免枝不开候裁＝已裁律必然推论定性正确 ✓。
- fail-soft/不猜律：降级链「写失败＝内存计数继续＋归因」「读失败＝尾行推导→尾行无 seq 或无册＝从 1＋归因」「恢复读数只作起点不作断言」＝缺位不猜律沿契约 §三①括注 ✓；T5/T6 两枚验收格承载 ✓。
- 内核 import 面：G8 恒等＝零新增 import ✓；零触碰清单（write 语义/行装配/读段 :1039-1210/status payload :653-698/Gate 族 :153-302/鉴权 401/转发/ts :140）与现读实位逐枚吻合 ✓。
- A 契约四键零触碰验收格在场：G3（含 hook_registry 防御性登记＝未转正时 glob 零命中恒真＝形制正确）＋G4＋G5＋§S-1.5 ✓。
- 候裁三枚单列未自拍（H-1 载体甲乙丙含丙预警 config 违 Q5 倾向/H-2 粒度/H-3 撞名）＝程序正确 ✓。

## 五、写集与撞面＝黄（Y1 载体冲突）

写集三枚 exact（collector_proxy.py／selftest_seq_leg.py／CHANGELOG.md）＝无通配扩面、无裸路径、无仓外目录；CHANGELOG.md 在 engineer 席位 write_globs 在册（seat-permissions 现读 ✓）＝租约可签发；S-3「闭集内允许空触」＝裁不 bump 时空触合法 ✓。撞面登记：与 HOOK 同文件必串行白纸＋码段零重叠具名（HOOK＝:1555-1817/:480 挂点位 vs 本票＝:131-150/:2208-2215＝现读互证一致 ✓）；与 ENVFACT deny 含 collector_proxy 现读 ✓；与 WLRETIRE 版本针互踩沿族针随动 ✓。

- **〔黄 Y1·红线六分离锁与补号腿机械互斥＝G2∧G4 不可同时满足＝必带修注转正〕**＝直证＝`tests/selftest_proxy.py` :868 `GEV_SEP_KEYS = ("event","seq","inflight_at_decision","heartbeats","forced")`（rev12 红线六＝闸事件专属键不得入 usage 台账），两处断言 :1598 `led_sep_ok`／:1692 `led_sep2_ok`＝`not any(k in row for row in ledger(tmp) for k in GEV_SEP_KEYS)`（ledger(tmp)＝requests 流 :403-403）。本票补号规则对 **requests 流**行注入 `seq` → 该两枚断言必反 → selftest_proxy 非 exit0 → **G4 红**；若改码绕开（requests 流豁免补号）→ 目标①「台账行补号」落空＝票义击穿；若改守卫册消解 → `tests/selftest_proxy.py` ∉ 写集三枚 → **G2 红**。H-3 甲乙丙三枝**均不消解**本冲突（甲零覆盖只护 gate-events 已带键行；乙改名后 GEV_SEP_KEYS 仍含 `"seq"` 字面；丙豁免 gate-events 与 requests 流无涉）。救济路径在册＝修票面：写集＋`tests/selftest_proxy.py` 条件枚＋分离锁处置条款（＝分离键元组摘除 `"seq"` 或断言改写＝契约 :61 已裁 seq＝信封公共键→分离语义随裁演化属登记级演化）＋G2/G4 枚举随动＋建议新增候裁 H-4 或并 H-3 呈（＝归主理裁面）＝沿 WATCH1 黄Y1「起笔施工必撞机械墙＝登记级碰撞可修」同型先例＝**不拆 G1-G8 骨架＝随修可放行；照登不改＝施工必红**。
- 〔O1·DECISIONS blob 钉过期（精度级）〕＝票钉 `b30284a5…`／388 行＝480a131（CONTRACT-FINAL）时刻面值；现 HEAD 面 `bc8d6287…`／404 行（KERNEL4 两笔后）。所引内容（K-2 随枚增补 :363）两 blob 均在册＝事实不失真＝转正笔勘正钉值随施工窗现读覆写即可。
- 〔O2·Recorder 实例态计数（精度级）〕＝票面「实例态仅 dir/prefix/lock/day/f **四枚**」＝列举五枚属性（dir·prefix·lock·day·f）＝端点事实（无 seq 状态＝契约「现容器无此状态」直证）不受影响＝勘正枚举计数即可。
- 〔O3·gate-events 流内同键两实（随 H-3 甲枝具名登记债补全）〕＝当轮现读：该流三事件形制＝queued :226／released :277 带队列 seq，**admitted :214 不带 seq**＝H-3 甲枝零覆盖规则下 admitted 行将被注入**容器 seq**＝同一 gate-events 流内 `"seq"` 键两实并存（队列序号/容器行序号）＝甲枝「撞名债白纸登记」应连本条一并登记＝该事实同时增强丙枝（整流豁免补号）的对比信息量＝随 H-3 呈裁面补料。
- 〔O4·读段区间尾精度（精度级）〕＝「`/ledger-metering` 读段/envelope 装配 :1039-1210 段零触碰」＝该函数 envelope return 实止 :1221（:1210 为锁起行）＝零触碰射程以函数体为准＝建议 :1039-1221 或具名函数边界。

## 六、总判

**黄＝放行（转正前必带修注）·红零枚·黄二枚（Y1 红线六分离锁互斥＝写集/G2/G4 联动修注·Y2 G6 恒等值 11→10）·观察四枚（O1 DECISIONS 钉过期·O2 实例态计数·O3 admitted 行两实随 H-3 补料·O4 读段尾精度）。**

- **Y2**＝票面 G6「仓根文件数＝**11** 恒等」＝当轮现跑 `git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l`＝**10**；REG/ENVFACT/WATCH/OBS 四枚先例同判据全钉 10＝照登不改＝收口门必假红＝数字勘正（与 HOOK 回执 Y1 同错同源＝两票同一笔起草＝建议一并勘正）。
- 四字段自包含、blob/行锚当轮现读对钉（唯 O1 一枚过期钉）、候裁三枚单列、countersign 双值全中、编号唯一性、串行撞面白纸、append-only/不猜律/零触碰验收格——判据骨架通过。
- Y1＝**必带修注**（非可选）：不带＝施工窗内 G2/G4 必有一红；修注形制见 Y1 救济路径＝修票权归架构席、分离锁演化条款归主理裁。
- 本回执＝票前复核判定＝不含改动授权。基线登记供施工后对读：G6＝**10**／G8＝20（import 节点现跑）／ANCHOR 漂移登记 c8f48f5→11ee9cb（collector_proxy blob `b107a2f4…` 恒等）。

（回执完·qa·2026-12-13·全程只读＋只写本回执）

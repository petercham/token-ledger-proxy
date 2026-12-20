# TK-RULE-ZOMBIECLEAN-20261220-1 旧账僵尸笔清账与对账差归零（流程变更·C1·转正票面 rev-1）

> 转正笔＝架构席直裁转正窗（2026-12-20）：草案原件留位加注见 `.collab/drafts/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup-草案.md`（加注后原件现态 blob `261738641d61128a10bead2e45e3cb891547fc56`）。
> 转正＝滚动两处：候裁段改「已直裁定案」注（锚裁面 blob `01c7ae585e0c202578468b154b51427786147d03` §八 直裁定案段）＋验收按臂拆钉随 J-3④ 定案改钉；正文其余逐字沿草案零回改（append 型转正）。
> 配套裁定件＝`.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md`（本票逐笔处置判据真源，票面引用不重述正文）。
> 建立态（state=1）登记＝候主理排程经 state-transition.py 落笔（本转正窗零走账）。

## 票头（登记区）

- 票 ID：`TK-RULE-ZOMBIECLEAN-20261220-1`
- 票型：流程变更（票型九类之六·规则票族效力＝改判据消费面；全量档＝三面判据＋体例四查全列）
- 起草席位／修票权席位：架构席（software-team-architect）／规则票族→提案席位修
- 开端读数：ANCHOR＝`6b01e6d`（起草窗现读 `git rev-parse --short HEAD` 回执）
- 前置票：无（本票只清存量账，不依赖在飞票；KEYSEED-20261220-1 在飞＝节点4，与本票写面零交集）
- 候裁点：**已直裁定案（裁面 §八 锚 blob `01c7ae585e0c202578468b154b51427786147d03`）**——
  - J-1 定案＝OPS-1215-LEASEFLOW-1 终判 `挂起-收口`（丙问不过＝无独立验收物可复验＝补签即伪造；载荷四目已被后续制度笔承载）＝终态注记「建议在册候主理按面值走挂起迁移」（`--human-direct` 落笔权＝人类直通入口）；
  - J-2 定案＝登记核销（驳回挂待）＝原物在位者归位入桶为第一通道（主理运行期面搬置＋建桶 `.collab/intake/`），归位不能者走核销腿＝intake 配对臂补消费 `correction_registration`（该腿并入 J-3 包腿同案）；
  - J-3 定案＝批准＋载体通道裁定＝`reconcile-daily.py` 现读居 SOP 包插件面（项目仓根无 skills/ 目录）＝本体改判走**专家包维护薄票**（主理装配面落笔，架构/工程席包面零写权＝本票只出需求申报＋形制定稿）＝禁项目侧另立腿（同源判定界分叉）；项目侧先行＝26 枚收口台账行经脚本 append＝在飞分母瘦身即效不候包腿。
- 候处置完成条件：本票产生候处置类登记＝26 枚无票据租约笔＋13 枚 intake 漂移＋4 枚投影漂移逐笔入裁面附表带归位通道与认领方（执行认领＝主理运行期面＋当席补签窗），无另行期限＝以本票节点6 前完成为限；包维护薄票（J-3）＝另票承接，随登＝本票收口候该薄票入场（§五 目3 按臂拆钉）。
- 止痛归因声明：已归因——僵尸笔成因＝states.json 登记制晚于租约台账启用（早期实作票未建立即走完链）＋白纸收口座笔先例（CTKEYS 判例＝签链 REJECT 留痕 state=1 白纸收口）累积成存量噪声；出处＝裁面 §一＋ledger seq=413 呈报行现读。
- 回执收口并笔：不适用（本票非纯执行类＝含机制改判定案三枚＋包腿外溢薄票）。
- 放行登记落位：票面尾段 append（不单落放行登记文件）。
- 三问可答字段（机制类立项必填）：
  - 判据本体＝对账差归零只认两通道（真实归位／具名更正归因经消费面核销），禁第三通道（删行／手改／静默豁免）——定义见裁面 §五；
  - 现患实例＝实发读数钉值成对＝ledger seq=413（hash `523ca6cf4603`，ts 2026-12-20T12:16:15Z）差 18 目现读复算在场（无在册票据 1 目含票ID 26 枚＋投影漂移 4＋intake 配对漂移 13）；
  - 失效发现＝reconcile-daily 日终对账臂在岗＝本票清完后该臂读数 diff=0 即闭合证明，新僵尸笔再积＝同一臂再呈（发现层零新建）。
- 三域归属：仓机制层（.collab 账本消费判据＋sop 脚本消费面改判，不触生产码域）。
- 威胁实例背书：实发实例＝seq=413 十八目差＋十枚僵尸笔即病灶本体（成对读数已钉）；推演风险＝无票据租约笔垫高 lease-issuer 在飞分母＝新票签发误拦归因成本（INFLIGHT 行注释自认「陈旧无收口座笔照列分母」）。
- 产品闸状态：豁免直送依据行＝纯机制账本治理票，零产品面变化（判定件＝裁面 §六两门判定：不触产品设计基线交接门、不触上线放行门＝门间直裁区）。
- 产品符合性确认：无产品面变化·槽不适用（申报行＝本行）。

## 票体四字段（自包含）

### ① 目标

现跑 `reconcile-daily.py` 读数 `diff=0` 且十枚僵尸笔（七枚停节点1＋三枚非标状态注记）全部到达合法终态（完结／挂起-收口／具名更正核销），全程只经脚本迁移与 append-only 登记，零伪造签、零删行、零手改 states.json。

### ② 规格

射程三目（逐目施工规格）：

**载荷①·七枚节点1 僵尸笔合规收口**（票号现读＝states.json 中 state=1 且链面有收口座笔者）：

| # | 票号 | 票型 | 链面实然 | 通道（按裁面 §二判据） |
|---|---|---|---|---|
| 1 | TK-UNIGW-CTKEYS-20261214-1 | 契约整改票 | 转正笔 7ceebee/12d366a＋QA 专件判词未落盘（本席不代拟）＝判词实体居 DECISIONS 誊录面 DEC-PROMO-2026-12-14-CTKEYS :846＝五格判词绿绿黄绿绿附一黄，黄点已由转正笔 12d366a 白纸闭合＝真复验批判「不符待补」经本行勘正后照裁面通道走账 | 真复验补签全链（1→2→3→4→5→6→完结） |
| 2 | OPS-1215-BATPY-1 | 维护 | 重做窗 6cae21f＋QA 重验通过在场 | 微档补签链（--micro＝票型=维护可挂·1/4/6 三签档） |
| 3 | TK-UNIGW-GATEACCT-20261215-1 | 开发票 | 重做窗 cad991b＋有效收口座笔 4ee015e（重做窗版 v2＝9251e38 已被 69fc633 revert＝SEATVOID 失效链白纸沿在册）＋QA 总判绿在场 | 真复验补签全链 |
| 4 | TK-UNIGW-OBSFACE-20261215-1 | 开发票 | 施工 ec775bf＋装配 f110304＋收口登记件在场 | 真复验补签全链 |
| 5 | OPS-1215-LEASEFLOW-1 | 流程变更 | 开票/rev-2 笔在场·无 QA 验收笔 | **J-1 定案＝挂起-收口**（--human-direct 落笔权＝人类直通入口·建议在册候主理走面值） |
| 6 | TK-UNIGW-FRAMENAN-20261215-1 | 缺陷 | 施工 f93eb94＋收口件 3abb0fe＋QA 绿8红0 在场 | 真复验补签全链（缺陷链两迁带 --severity 面字段照登） |
| 7 | TK-UNIGW-SUBLEGSW-20261213-1 | 开发 | 转正笔 2dba2b8＝口令窗未开零租约零刀 | 挂起-收口（--human-direct·未施工禁补签） |

修票随注＝载荷①表 #1（CTKEYS）／#3（GATEACCT）两行「链面实然」勘正＝修票依据＝真复验批判词件 `.collab/audits/真复验批-ZOMBIECLEAN-20261220.md`（2026-12-20，审计席）；修票＝架构席票面修票权（规则票族→提案席位修），其余各行逐字沿转正面零回改（append 型修票）。

补签硬律（逐笔适用）：每一签＝当席对既成事实做真复验后出判词件落 `.collab/audits/` 再经 `state-transition.py` 走账＝「追签」沿 CONDCACHE #118／REFLATENT #131 先例；无任何一签允许无复验直挂＝伪造签＝REJECT＋呈报留痕即正确下场。

**载荷②·租约台账无票据历史笔清账**（现读数＝26 枚非 27，差一枚登记见裁面 §四勘正行）：

1. 只读核先跑：逐枚对读证据面（`.collab/audits/收口登记-*` 命名件＋git 收口笔尾标）＝三分定性＝①实作票真完工未建账（绝大多数：WATCH/REG/OBS/SEQLEG/HOOK/DAYPROC/ENVFACT/GATE/LLMPROBE/MMDINT/CONSUME/OBSFIX/TERMDOM/EXPVIZ-2/-3/LEGFAC/WDGRACE/NEEDLE/GS4NAME/G4PRIORRED 等）②intake 型租约笔（INTK-0082-ENVREDS／INTK-0115）③其余零星（GWABSORB/GWKEYAUTH/METEREXIT-SYM）逐枚具名定性。
2. 台账清理合法形制（裁定＝裁面 §四）：**禁**删 leases.jsonl 行、**禁**手写 cleared 行（该形制＝freeze-unfreeze 核弹语义＝清其后全部＝不适用于选择性清账）、**禁**手写补账。允许形制＝收口两源既有机制：经脚本 append 的 CLOSE_ACTIONS 具名收口台账笔（closeout/closure/收口登记/ticket-close＋ref＝票号）＋既有收口登记命名件，lease-issuer 在飞分母自动剔除。**J-3③ 随注**＝此动作属项目侧先行＝在飞分母瘦身即效（INFLIGHT 实害面先修，不候包腿）。
3. 对账臂消费面改判（本票 C1 本体·**J-3 定案**）：`reconcile-daily.py` 无在册票据臂现状只减 states.json 键集、不吃收口两源＝收口行加了差也不归零——增「收口两源剔除」腿＝判定界对齐 lease-issuer `closed_ticket_ids`（沿 D-65），orphan＝租约票ID − states 键集 − closed 集＝具名剔除非隐藏（剔除读数行照出 `leases_closed_exempt`）。**载体定案＝专家包维护薄票**（本体现读居 SOP 包插件面＝项目侧另立腿＝同源分叉＝禁；架构席出形制定稿＝裁面 §八 J-3② 五则，落笔执行权＝主理装配面）。intake 型两枚租约笔＝改挂 intake 登记面归因，不入票据臂。

**载荷③·投影漂移 4＋intake 配对漂移 13 归位**：

1. 投影漂移四目（EVTCLEAN-1 完结无折叠实据＋三枚非标状态注记 HR-20261217-AUXWIN-ROUTE／TK-FEAT-PROVISION-20261217-1／BREGSYNC-1217）：归位动作＝`correction_registration` 具名更正行经脚本 append（corrects＝漂移条目具名全等串）＝reconcile 既有消费面核销＝只消不造、史实锚存续；三枚非标状态值面**不重锚**（值已居机器消费面之外＝惰性史实注记，裁面 §三裁定）＝以更正行＋裁面作废登记归位；禁手改 states.json 修值（状态变更必经脚本＝该三值本身就是越脚本史笔，本票只归因不覆写）。
2. intake 配对漂移十三目（registration_no_file 型，桶目录 `.collab/intake/` 现缺位）**J-2 定案随动**＝归位主通道＝主理运行期面建桶 `.collab/intake/` 并将原入物件（现读散居 `.collab/ledger/intk-*.md` 七枚＋inbox/returns/drafts 内 INTK 件）按 INTK-<号> 前缀命名归位入桶（归位＝文件搬置＝登记面零回改）；归位不能者（登记行在、原物确缺）走核销腿＝intake 配对臂消费 `correction_registration`（corrects＝配对漂移条目具名全等串＝并入 J-3 包腿同案⑤臂）。
3. 源头阻断观察项（不立刀·登记级）：state-transition 无对 states.json 非标值写入口＝三枚非标值系账本外渠道写入＝U6 面既有 memory-neutralize/intake 哨兵未覆盖此向＝登记待补，不入本票射程。

声明闭集（转正窗唯一可写面）＝`.collab/tickets/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup.md`＋`.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md`（§八 append）＋草案原件尾注「已转正」一行。
禁动面（执行窗沿票）＝`ledger.jsonl`／`leases.jsonl`／`states.json` 任何行删改回写；生产码域（gateway/monitor/reporting/collect_proxy 等）；tests/；config 运行副本；docs/ 三件套；`.archive/`；git 史；**SOP 包面**（包腿改动归专家包维护薄票＝非本票写面）。

前端三闸输入声明＝不适用（非前端类票·申报行）。

### ③ 验收标准（全部机械可判·按臂拆钉随 J-3④ 定案改钉）

- 租约票据臂：项目侧先行完成后 lease-issuer 现跑 stderr `INFLIGHT:` 行分母读数 ＜ 清账前基线（在飞分母瘦身效果读数·即效格）；该臂 diff 目归零＝以包维护薄票入场为条件＝入场后 `python reconcile-daily.py --repo-root .`（SWB_LEDGER_ROOT 缺省）退出 0 且该臂目消失＋读数 JSON `leases_closed_exempt` ≥ 26；
- 投影漂移臂：`"projection_drift": 0`；
- intake 配对臂：归位＋核销腿入场后 `"intake_pairing_drift": 0`（未入场态本臂照呈＝本票不称收口，§五 目3）；
- 终跑闭合格（包腿入场态）：同读数 `"diff": 0`；
- 七枚僵尸票号现读 `python -c "...states.json..."`：CTKEYS／BATPY-1／GATEACCT／OBSFACE／FRAMENAN ∈ {完结}；LEASEFLOW／SUBLEGSW ＝ `挂起-收口`（J-1 定案面值）；
- 三枚非标值票各存在一条「写入」类 `correction_registration` 行，其 `corrects` 与 seq=413 diff_items[1..3] 具名串全等：`grep -c correction_registration .collab/ledger/ledger.jsonl` ≥ 4；
- 租约链完整性：`grep -c '"cleared": true' .collab/ledger/leases.jsonl` ＝ 0（清账未用核弹形制直证）；`leases.jsonl` 行数 ≥ 清账前基线行数（append-only 直证）。

### ④ 边界约束

- 两门判定（呈拍准入两门制）：本票不触产品设计基线交接门、不触上线放行门＝门间直裁区＝主理可排产不需呈拍——判定过程与理由见裁面 §六；若执行窗任何腿扩至生产码／docs 基线＝触门先呈拍再动工（后置票或扩票面）。
- 候裁不留行纪律：J-1/J-2/J-3 已直裁定案（裁面 §八）＝主理执行面按定案面值走，不再呈拍；唯 `--human-direct` 落笔与包面装配落笔两动作属人类／装配面职权＝非候裁＝权限面归属申明。
- 同源纪律：逐笔处置判据真源＝裁面 §二至§五＋§八；本票面只引用不重述；claim 登记表未引用＝投递前对账槽行义务不适用（申报行）。
- 不消费未落盘件：验收格全部对着落盘 ledger/leases/states/git 现读。
- 走账纪律：本票建立 state=1（ticket_type＝流程变更）＝候主理排程经 state-transition.py 落笔；清账执行窗每笔迁移/登记必经脚本、回执落 `.collab/receipts/`、收口登记照 `templates/closeout-template.md`。
- commit 纪律：起草/转正窗零 commit（两件套居 gitignore 域＝`.collab/ledger/` 在册；tickets/architect 桶入链与否沿仓现制，主理冻结面零触）。

## 租约段（转正后经架构签注由 B2 lease-issuer 实例化·起草/转正窗不落笔）

- path_globs：执行窗两型预登记——文书腿＝`.collab/architect/**`＋`.collab/audits/**`＋`.collab/receipts/**`；台账腿＝`.collab/ledger/` 经脚本 append（leases/ledger 行增＝经既有脚本通道非直写，租约面只束登记件）；**SOP 包面零租约**（J-3 定案＝归专家包维护薄票）
- deny_globs：账本三件行删改／生产码域／docs／SOP 包面
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append·待放行笔）

〔转正笔登记＝2026-12-20 架构席直裁转正窗：草案 blob `63eff36cd12d93e4a0359cb78ee7ce3e589d3207` → 转正票面 blob 见回执件；三裁定案锚裁面 blob `01c7ae585e0c202578468b154b51427786147d03` §八；state=1 建立与放行笔候主理排程＝本窗零走账〕
〔待主理排程放行笔〕

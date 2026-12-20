# TK-RULE-ZOMBIECLEAN-20261220-1 旧账僵尸笔清账与对账差归零（流程变更·C1·草案）

> **【已转正·2026-12-20】** 转正票面＝`.collab/tickets/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup.md`（架构席直裁转正窗·三候裁已定案见裁面 §八）；原件留位零回改（append-only 史实锚＝本注记为唯一追加）。

> 状态＝草案（draft）居 drafts/ 区，转正（drafts→tickets 搬桶＋state-transition 建立）归主理排程后执行。
> 本票＝纯文书立项＋机制消费面改判载荷；起草窗零走账零 commit。
> 配套裁定件＝`.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md`（本票逐笔处置判据真源，票面引用不重述正文）。

## 票头（登记区）

- 票 ID：`TK-RULE-ZOMBIECLEAN-20261220-1`
- 票型：流程变更（票型九类之六·规则票族效力＝改判据消费面；全量档＝三面判据＋体例四查全列）
- 起草席位／修票权席位：架构席（software-team-architect）／规则票族→提案席位修
- 开端读数：ANCHOR＝`6b01e6d`（起草窗现读 `git rev-parse --short HEAD` 回执）
- 前置票：无（本票只清存量账，不依赖在飞票；KEYSEED-20261220-1 在飞＝节点4，与本票写面零交集）
- 候裁点（单列·起草席不自拍）：
  - J-1 OPS-1215-LEASEFLOW-1 归向二择一＝真复验补签全链（载荷目今仍现行＝成立）vs 挂起-收口（载荷已被后续制度演化吸收＝不再独立执行）——逐笔判据见裁面 §二·目5；
  - J-2 intake 十三枚登记行无桶文件＝原物可归位者归位无争议；原物确实缺位者（登记行在、桶件从未落过）＝归位不能，处置二择一：立 intake 配对臂具名归因消费腿（新工具腿）vs 维持照呈＋裁面具名归因（接受该臂差≠0 为常态读数）；
  - J-3 reconcile 无在册票据臂补「收口两源剔除」消费腿（与 lease-issuer `closed_ticket_ids` 判定界对齐沿 D-65）＝本票主张通道，是否同时要求补登 26 枚的历史收口台账行（CLOSE_ACTIONS 具名笔经脚本 append）或只依赖既有收口登记命名件＋git 收口笔作证据面——两型效力对等，取态请裁。
- 候处置完成条件：本票产生候处置类登记＝26 枚无票据租约笔＋13 枚 intake 漂移＋4 枚投影漂移逐笔入裁面附表带归位通道与认领方（执行认领＝主理运行期面＋当席补签窗），无另行期限＝以本票节点6 前完成为限。
- 止痛归因声明：已归因——僵尸笔成因＝states.json 登记制晚于租约台账启用（早期实作票未建立即走完链）＋白纸收口座笔先例（CTKEYS 判例＝签链 REJECT 留痕 state=1 白纸收口）累积成存量噪声；出处＝裁面 §一＋ledger seq=413 呈报行现读。
- 回执收口并笔：不适用（本票非纯执行类＝含机制改判候裁三枚）。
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
| 1 | TK-UNIGW-CTKEYS-20261214-1 | 契约整改票 | 转正笔 7ceebee/12d366a＋QA 五格绿底在场 | 真复验补签全链（1→2→3→4→5→6→完结） |
| 2 | OPS-1215-BATPY-1 | 维护 | 重做窗 6cae21f＋QA 重验通过在场 | 微档补签链（--micro＝票型=维护可挂·1/4/6 三签档） |
| 3 | TK-UNIGW-GATEACCT-20261215-1 | 开发票 | 重做窗 cad991b＋收口笔 9251e38＋QA 总判绿在场 | 真复验补签全链 |
| 4 | TK-UNIGW-OBSFACE-20261215-1 | 开发票 | 施工 ec775bf＋装配 f110304＋收口登记件在场 | 真复验补签全链 |
| 5 | OPS-1215-LEASEFLOW-1 | 流程变更 | 开票/rev-2 笔在场·无 QA 验收笔 | 候裁 J-1（补签 vs 挂起-收口） |
| 6 | TK-UNIGW-FRAMENAN-20261215-1 | 缺陷 | 施工 f93eb94＋收口件 3abb0fe＋QA 绿8红0 在场 | 真复验补签全链（缺陷链两迁带 --severity 面字段照登） |
| 7 | TK-UNIGW-SUBLEGSW-20261213-1 | 开发 | 转正笔 2dba2b8＝口令窗未开零租约零刀 | 挂起-收口（--human-direct·未施工禁补签） |

补签硬律（逐笔适用）：每一签＝当席对既成事实做真复验后出判词件落 `.collab/audits/` 再经 `state-transition.py` 走账＝「追签」沿 CONDCACHE #118／REFLATENT #131 先例；无任何一签允许无复验直挂＝伪造签＝REJECT＋呈报留痕即正确下场。

**载荷②·租约台账无票据历史笔清账**（现读数＝26 枚非 27，差一枚登记见裁面 §四勘正行）：

1. 只读核先跑：逐枚对读证据面（`.collab/audits/收口登记-*` 命名件＋git 收口笔尾标）＝三分定性＝①实作票真完工未建账（绝大多数：WATCH/REG/OBS/SEQLEG/HOOK/DAYPROC/ENVFACT/GATE/LLMPROBE/MMDINT/CONSUME/OBSFIX/TERMDOM/EXPVIZ-2/-3/LEGFAC/WDGRACE/NEEDLE/GS4NAME/G4PRIORRED 等）②intake 型租约笔（INTK-0082-ENVREDS／INTK-0115）③其余零星（GWABSORB/GWKEYAUTH/METEREXIT-SYM）逐枚具名定性。
2. 台账清理合法形制（裁定＝裁面 §四）：**禁**删 leases.jsonl 行、**禁**手写 cleared 行（该形制＝freeze-unfreeze 核弹语义＝清其后全部＝不适用于选择性清账）、**禁**手写补账。允许形制＝收口两源既有机制：经脚本 append 的 CLOSE_ACTIONS 具名收口台账笔（closeout/closure/收口登记/ticket-close＋ref＝票号）＋既有收口登记命名件，lease-issuer 在飞分母自动剔除。
3. 对账臂消费面改判（本票 C1 本体·候裁 J-3）：`reconcile-daily.py` 无在册票据臂现状只减 states.json 键集、不吃收口两源＝收口行加了差也不归零——增「收口两源剔除」腿＝判定界对齐 lease-issuer `closed_ticket_ids`（沿 D-65）＝有收口证据票不入 orphan 判定＝具名剔除非隐藏（剔除读数行照出）。intake 型两枚租约笔＝改挂 intake 登记面归因，不入票据臂。

**载荷③·投影漂移 4＋intake 配对漂移 13 归位**：

1. 投影漂移四目（EVTCLEAN-1 完结无折叠实据＋三枚非标状态注记 HR-20261217-AUXWIN-ROUTE／TK-FEAT-PROVISION-20261217-1／BREGSYNC-1217）：归位动作＝`correction_registration` 具名更正行经脚本 append（corrects＝漂移条目具名全等串）＝reconcile 既有消费面核销＝只消不造、史实锚存续；三枚非标状态值面**不重锚**（值已居机器消费面之外＝惰性史实注记，裁面 §三裁定）＝以更正行＋裁面作废登记归位；禁手改 states.json 修值（状态变更必经脚本＝该三值本身就是越脚本史笔，本票只归因不覆写）。
2. intake 配对漂移十三目（registration_no_file 型，桶目录 `.collab/intake/` 现缺位）：归位主通道＝主理运行期面将原入物件按 INTK-<号> 前缀命名归位入桶（现读原件散居 drafts/inbox/ledger/returns 各桶＝归位＝文件搬置＝登记面零回改）；原物缺位者入候裁 J-2。
3. 源头阻断观察项（不立刀·登记级）：state-transition 无对 states.json 非标值写入口＝三枚非标值系账本外渠道写入＝U6 面既有 memory-neutralize/intake 哨兵未覆盖此向＝登记待补，不入本票射程。

声明闭集（起草窗唯一可写面）＝`.collab/drafts/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup-草案.md`＋`.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md` 两枚。
禁动面（执行窗沿票）＝`ledger.jsonl`／`leases.jsonl`／`states.json` 任何行删改回写；生产码域（gateway/monitor/reporting/collect_proxy 等）；tests/；config 运行副本；docs/ 三件套；`.archive/`；git 史。

前端三闸输入声明＝不适用（非前端类票·申报行）。

### ③ 验收标准（全部机械可判）

- `python reconcile-daily.py --repo-root .`（SWB_LEDGER_ROOT 缺省）退出 0 且 stdout JSON `"diff": 0`＝收口终跑；
- 同读数 `"projection_drift": 0`；`"intake_pairing_drift": 0`（候裁 J-2 取态乙时此读可＝13 中不可归位枚数＝票面按取态改钉）；
- 七枚僵尸票号现读 `python -c "...states.json..."`：CTKEYS／BATPY-1／GATEACCT／OBSFACE／LEASEFLOW／FRAMENAN ∈ {完结}（LEASEFLOW 按 J-1 可＝挂起-收口）；SUBLEGSW ＝ `挂起-收口`；
- 三枚非标值票各存在一条「写入」类 `correction_registration` 行，其 `corrects` 与 seq=413 diff_items[1..3] 具名串全等：`grep -c correction_registration .collab/ledger/ledger.jsonl` ≥ 4；
- 租约臂：`grep -c '"cleared": true' .collab/ledger/leases.jsonl` ＝ 0（清账未用核弹形制直证）；`leases.jsonl` 行数 ≥ 清账前基线行数（append-only 直证）；
- lease-issuer 现跑 stderr `INFLIGHT:` 行分母读数 ＜ 清账前基线（在飞分母瘦身效果读数）。

### ④ 边界约束

- 两门判定（呈拍准入两门制）：本票不触产品设计基线交接门、不触上线放行门＝门间直裁区＝主理可排产不需呈拍——判定过程与理由见裁面 §六；若执行窗任何腿扩至生产码／docs 基线＝触门先呈拍再动工（后置票或扩票面）。
- 同源纪律：逐笔处置判据真源＝裁面 §二至§五；本票面只引用不重述；claim 登记表未引用＝投递前对账槽行义务不适用（申报行）。
- 不消费未落盘件：验收格全部对着落盘 ledger/leases/states/git 现读。
- 走账纪律：本票自身转正＝主理排程后走搬桶＋state-transition 建立 state=1（ticket_type＝流程变更）；清账执行窗每笔迁移/登记必经脚本、回执落 `.collab/receipts/`、收口登记照 `templates/closeout-template.md`。
- commit 纪律：起草窗零 commit（本两件套居 gitignore 域与否沿仓现制，主理冻结面零触）。

## 租约段（转正后经架构签注由 B2 lease-issuer 实例化·起草窗不落笔）

- path_globs：执行窗两型预登记——文书腿＝`.collab/architect/**`＋`.collab/audits/**`＋`.collab/receipts/**`；机制腿（J-3 工具腿经工程席）＝`skills/sop/scripts/reconcile-daily.py` 单枚 exact（该面写域归属请主理按 seat-permissions 现读核对后签注）
- deny_globs：账本三件行删改／生产码域／docs
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append·待放行笔）

〔待主理排程放行笔〕

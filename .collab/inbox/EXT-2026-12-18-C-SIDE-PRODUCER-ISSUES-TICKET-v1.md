# EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1 · C 域四案产能问题工单（案零插卷头部＋原三案·外发单 · A→C）

**来源方**：百工软件团队 · A 网关域窗（起草席＝架构席 arch-cside-ticket fresh 单实例·scoped 文书；合稿权与终态投递权归主理人窗）
**时点**：2026-12-18 HKT 起草 ・ 2026-12-19 合稿定本 ・ 截止即日
**关联件链**：A 仓 commit `5758766`（全能力矩阵验收报告，含 §〇.4 誊录节与遗留清单滚正形态）・`d385c41`（红黄档在册实弹复验判定件）・`6197335`（SUBMIT-HANG-COMBO 修后独立复验终判书）・`e7c57c4`／`d658cdc`（成败语义修复批）・`cb43ffe`／`da24cc4`（受理面修法批）・`2ad9d11`（SWAP-A-R17 A 网关 NAS 换轮实录·rev77 生产送件）・`a97c1d9`（INTAKE-MEMO rev-4 段·P1 五格复打终账滚入）・`1de93e1`（红黄档重射批 QA 判定件 v2 `.collab/reports/redyellow-rererefire-verdict-2026-12-18.md`——O-R1 供给侧并发度＝1 时间轴互斥直证与 U-05 三合一终账行真源·案零/案三指针）・`3cdf4ff`（同判定件 v2 §七恢复窗重放终账——F-05 failed 终态直读与十发序贯具名拒总账·案零反证读数与 §四块 A/B 真源）・`d718a75`（CAPACITY-HC 供给侧零容量只读体检实录 `sources/nas-capacity-healthcheck-2026-12-19.md`——三分义判别排除与矛盾形态时间轴・案零升级命题与 §四块 C 真源）；B 仓 `b2f747c`（Utility 除名单原子笔·仅案三背景指针）
**状态**：**正式版 v1.2 ・主理人已放行投递（2026-12-19）** —— 合稿放行令记录＝文末版本账 v1.2 行；投递与回执通道循本头帽收件行
**收件**：C 引擎侧维护窗口（192.168.31.148 域・跨队 EXT 文件通道；往来形制循本通道既有往返对——`EXT-2026-12-12-C2-ENGINE-DEFECT-NOTICE-v1` → REPLY 对、`EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1` → REPLY rev-1..3 → INTAKE-MEMO 往返件之往来纪律：主张必附证据指针／归因不代对方定性／回执要求具名）

---

## 约束行（multi-collab「六道硬约束」指针串・适用申明）

指针真源＝multi-collab SKILL.md「六道硬约束」节。本案适用条款逐字引标题＋申明：

- **第 1 条「生产方不兼判定方」** → 适用申明：本件由 A 侧生产席位（架构席 scoped 文书实例）起草产出；全文四案（含案零）只做我方可见面现象登记、证据指针附注与闭集问句陈述——**定性权、修法方案选择权与排期权全部留白归 C 侧自决，本单据不代 C 侧定性**。凡属节点级归因落在 C 私盲的格，一律按历窗惯例标「不可外断」。

补充纪律随行：**禁检索自救申明**＝本件全部依据取自派工单指定物理件与本仓当窗现读，零外部信息检索。**同席并发守则**＝本窗为 fresh 单实例，未发现第二并发实例。**投递前对账义务申报**＝claim-register 全仓实例本席现查（.collab 全域 grep）＝零登记实例；本文未引用主张登记表内条目，槽行义务无触发对象——如实随行登载此句，非静默跳过。

---

## 〇、投递纪律与射程申明

1. **投递态申明**：本件经主理人合稿令于 2026-12-19 转正为 v1.2 正式投递（转正记录＝文末版本账 v1.2 行）；后续滚动修订只 append 版本账不改写不删前行。
2. **§四回填核销**：§四「重射批增补读数」已按合稿令以恢复窗与体检实录终账数据填载并摘帽（块 A/B/C＋遗留槽登记）；遗留槽位皆为外部依赖事项（供给面复线窗与 C 侧回执面），不构成投递阻塞。
3. **口径申明**：全文称谓沿统一主叙事语言「族{image/video/tts/music}×轴{t2/ref2/edit}＝十二格 ＋ utility×n」（沿全能力矩阵报告 §〇.1 口径）；内部测试代号（F-xx/Gxx/U-xx）仅现于追溯括注与附注位，不作主叙事。本 ticket 案面覆盖仅涉 video/tts/music/utility 四族，image 族无案；§四账面内出现的 t2i/editi 域个别具名拒读数属供给面观察见证，不以案论。
4. **凭据纪律**：全文零 token／key／口令明文；账本行人名与指纹值不在本文展开（只引 file:行 指针可回溯原件）；亦请 C 侧回执同样遵守零明文过线（指纹或脱敏形）。
5. **边界申明**：本票纯文书——零代码改动、零 NAS 触、零 plink、未修改任何既有判定件（既有判定件一律只指不搬不改）；起草过程零 .scratch 工作物产生。

---

## 案零・供给面开着 × 受理面持续闭矛盾形态直证（插卷头部案・现象级・不代定性・问句面经滚正）

> 插卷位申明：本案系主理人令新增之案（真源＝红黄档重射批 QA 判定件 v2 §四 O-R1 独立节·commit `1de93e1`），插于 §〇 与案一之间、标号取「案零」；案一/二/三号序与本册既有节序不动。因其对案一、案二均有解释传导关系，按「供给面事实先于需求面现象」读序前置。本案命题于合稿轮滚正一次：原「并发度＝1 占用饿」半解释经恢复窗反证读数证伪、升级为「矛盾形态」；O-R1 时间轴表照留（事实仍是事实·见文末版本账 v1.2）。

### 现象段

**第一段・首层事实（时间轴互斥・占位窗口径）**：重射批实弹发现一个比音频族 0/8（案一）更上游的签名——video×t2 格受理占位（唯一成功受理者）占用执行位期间，全域六个能力域（t2v/ref2v/t2s/editi/editm/ref2m）互斥挨饿，十三发全数恰 ~20s 窗具名拒、无一例外且无一越过窗口——占位窗口内的时间轴互斥直证成立。时间轴四行（照录·面值不改）：

| 事件 | 时刻（本机钟） | 引用指针 |
|---|---|---|
| video×t2 受理占位（唯一成功者） | **21:32:04**（任务 created_at=1797600724 换算）＋268ms 受理回执 | `.scratch/REDYELLOW-REREFIRE/out_rest_firings.jsonl:2`（R1 行） |
| editi 域首饿（t2s/editi 即时饿死起点） | ≥21:32:24（R2 20006ms 拒完成时刻回推） | 同文件 `out_rest_firings.jsonl:3`（no_capacity 行） |
| t2v/ref2v/editm/music 各域连饿十一发 | 21:33:11–21:36:11（E1→E10 逐发 ~20.0x s） | `.scratch/REDYELLOW-REREFIRE/out_edge_firings.txt:1-10`＋逐发原文 `live_E{1..10}_*.json`（mtime 序列即完成时刻序列） |
| t2s 域复核饿（金丝雀） | 21:36:35–21:36:55 | `.scratch/REDYELLOW-REREFIRE/out_retry_round.txt:1` |

（表为判定件 v2 §四 O-R1 引用指针列逐字誊录；时刻口径＝本机钟随行。）

**限定语随行（QA 原文口径 verbatim 誊录・本单据零增零减）**：「本条为现象级直证而非根因判定——并发度=1 的成因候选（引擎资源面单槽／模型换驻互斥／调度策略）归 C/引擎域判读；本席未开第二族并行发做对照实验（预算约束），若需受控对照请另窗授权。」

**第二段・终态后反证读数（恢复窗终账・commit `3cdf4ff`・原始件本席抽验盘上在场恒等）**：F-05 双路径查询 HTTP 409 携 task 全文逐字 `"status":"failed","progress":0"`——受理成功（13:32:04Z・200@268ms→`t-de9f987f…` queued）后执行达 failed 终态、释放执行位；其后十发序贯批 t2s/t2m/t2i/t2v 四族全数拒（音频六发本机 00:52:05–00:53:56／视频四发 00:54:23–00:55:29・同型 no_capacity@20.0x s・逐发落盘 `.scratch/REDYELLOW-REREFIRE/live_RETRY_F-{11R,12,13,16,17,01,06,07,08,09}.json` 十枚在盘核验），且无一发受理成功形成新占用；逾一小时后现势金丝雀正形一发（17:00:35–17:00:55Z）仍拒 @20.06s（`sources/nas-capacity-healthcheck-2026-12-19.md` S3 节・commit `d718a75`）。

**解释滚正申明（合稿轮・升级命题）**：据上反证读数，「供给侧并发度＝1 占用饿」之半解释**不成立**——F-05 已 failed 且无新占用而拒持续；本案命题由「占用饿」升级为「**矛盾形态直证**：池面开着（单候选 AI-Space002:1101 in_place・in_flight=0/engine_queued=0/serving=1/available=1/gen_queue_depth=0・gate 段 null・候选面配置恰一行 overrides.max_inflight=1 面值随登・A→C 网络腿 TCP REACHABLE ms=1.9・DISCOVERY-HB rows=1 持续在场零判死）× 受理面持续闭（具名拒时窗随 queue_timeout_s=20 热读联动・热更连坐第十三至二十八枚依 QA 终账口径＝判定件 §七判读①）」。**限定语纪律不变**：现象级直证不代定性——成因候选（决策路径消费的容量声明与监控采样面不一致／C facade 内部自 declared 零容量／其余分支）归 C/引擎域判读与我方并行自勘；A 侧观察面全绿这一事实随行登载。

**传导关系申明**：本案对案一（音频族 0/8 快结零产物签名）与案二（arts=[] 采回断点）均有解释传导关系；本轮新增读数——恢复窗序贯批被供给面持续具名拒所阻，案一音频五格与案二 arts 采回面的网关链路复测回执尚未发生，候供给面复线窗（判定件 v2 §二 L39-L40「候供给面复线窗」在册・详见 §四遗留槽登记）；是否构成因果候该批回执一并定谳，本节不预判不代定性。

### 证据指针

| 项 | 指针 |
|---|---|
| O-R1 独立节全文（时间轴表＋判读＋限定语） | `.collab/reports/redyellow-rererefire-verdict-2026-12-18.md` §四 L50-L61 · commit `1de93e1` |
| 原始读数件 | `.scratch/REDYELLOW-REREFIRE/` 下：`out_rest_firings.jsonl:2/:3`・`out_edge_firings.txt:1-10`・`live_E{1..10}_*.json`・`out_retry_round.txt:1`——上列件盘上在场性经本席现窗核验；其 `out_rest_firings.jsonl:25-29` 段为案三证据同盘在账；行级读数照录判定件 v2 表面值 |
| 恢复窗重放终账（F-05 failed 直读＋序贯十发＋判读三条） | `.collab/reports/redyellow-rererefire-verdict-2026-12-18.md` §七 L78-L99 · commit `3cdf4ff`；逐发落盘 `.scratch/REDYELLOW-REREFIRE/live_RETRY_F-{11R,12,13,16,17,01,06,07,08,09}.json`（十枚在盘在场核验・本席抽 F-11R 枚恒等） |
| 只读体检实录（三分义排除／池面活体／网络腿／抛点族判别／现势金丝雀） | `sources/nas-capacity-healthcheck-2026-12-19.md` 核心结论与 S1-S4 节 · commit `d718a75`；工作件 `.scratch/CAPACITY-HC/` 脚本族（在盘核验） |

### 请求 C 侧动作（闭集・现值申报型）

- **Q-1〔并发度现值申报〕**：请申报贵侧供给调度器并发度配置现值（comfy 域执行槽位数面值——单一数值或配置键名即可，无需凭据面）。
- **Q-2〔可否扩容一句回执〕**：执行位可否扩容（多执行槽/多机并行）？一句回执即可（可・预期排期／不可・原因面值）；两答皆构成有效回执，本案随回执滚转而不再持原假设。

**勘查靶增补（源自只读体检席建议・三个内部读数・两支等权呈列不预判哪支为真）**：A 侧体检已将疑点收窄至 C facade 应用层内部（网络腿不可达已排除・拒文出生地收窄见 §四块 C），敬请贵方给三项内部读数：**（a）** facade `/prompt` 入口在途计数现值与结算口径；**（b）** 内层队列窗参数现值——queue_timeout_s 由谁消费（经 A place 链抑为 C facade 内闸？机制归属一句回执即可）；**（c）** 我方历次具名拒时段贵方日志中对应请求的到达/拒绝记录有无（UTC 锚：首轮连饿十一发 2026-12-18 13:33:11–13:36:11Z、恢复窗序贯十发 16:52:05–16:55:29Z、现势金丝雀 17:00:35–17:00:55Z）。两支等权登载：①C facade 内部闸自 declared 零容量；②跨层参数消费分歧（决策路径消费读数与监控采样面分叉）——不预判哪支为真，以贵方所定为准；A 侧观察面全绿事实随行，我方并行自勘不悖。

### 本案回执要求要点

书面对象＝Q-1 现值＋Q-2 一句回执＋勘查靶三项（a）（b）（c）；署名随件（见文末第 2 条）；本案回复次序建议随首批先行（其读数传导影响案一/案二时序定谳）。

---

## 一、案一・音频族真产物达成率零（tts 与 music 双族・历窗测试面八码累计口径）

### 现象段

- 账面事实：音频音乐面（tts×{t2/ref2/edit} ＋ music×{t2/ref2/edit}，覆盖历窗测试面八码 F-10..F-17）累计销案 3/8，余五格维持黄档零产物。总报告原文判词（verbatim）：「**真产物达成率 0/8 ＝对应模型服务承诺面未兑现（零产物不销案·从严判据守死）**」（`.collab/reports/full-capability-matrix-verdict-2026-12-18.md` §三 L124）。
- 我方可见面铁证呈两型（rev68 实弹窗在册读数）：
  - **型A・引擎 error 关账伴快结**：tts×t2 与 tts×edit 两格呈「completed 快簿＋引擎 error files=0」双帧序列——早到 completed 型映射帧（seq=1）＋晚到 failed 幂等帧（seq=3·实测抵达尾环 3/3 音乐格）（`.collab/audits/2026-12-17-QA-FINALGATE-R68-CLOSE.md` L14）。
  - **型B・结算绿而产物绝迹**：music 三格账簿行 outcome=completed 而 arts=[] 且 C 面 history 零踪迹——F-13（music×edit）run_time_s=15.093 结算完成而 new_pids=[] 零踪迹；F-17（music×edit 变调）59.114s；F-16（music×ref2）55.135s 快结族（同上 R68C 判词 §三 L84-L86）。另 P1 复打窗 G16（music×edit・cfire 旁路绕网关排队直取执行位证）HIST_NEW completed=True 十秒即绿（INTAKE-MEMO §五 L50）——completed 态结算与零产物观测值在多路径下并存。

### 我方已排除面清单（今日三层修复直证）

- **受理面**：A 网关 service.submit() 编排段挂死已修——案由一 rev 受理面 conn_check 接线（`cb43ffe`）随 SWAP-A-R17 换轮送生产（rev77-head-f8d2980·实录 `sources/nas-swap-a-r17-record-2026-12-18.md` §三・commit `2ad9d11`·S4 三面全绿直证：healthz 200@1.3ms／短口快拒 ms 级／弃连零 ×N 风暴）；H-1a 三判据 PROBE-GREEN 八连＋SHCR 配套五钉逐枚 PASS（终判书 V-C 节・commit `6197335`）。
- **执行腿与网络**：提交腿握手两态活体直证（空体无 token=401@2ms／带 token 空 prompt=400@2ms）＋同容器对照组 ms 级往返证腿通网络无罪；C 引擎 :8080 ms 级可达（401@9ms/45ms）TCP 黑洞假设排除、校验闸快拒臂健在全堵假设排除（`.collab/reports/redyellow-recheck-verdict-2026-12-18.md` §三 3.1 辅证①② L101）。
- **成败语义**：task_ledger finalize 终态钉单向降级臂施工完毕（负样本四钉先落 `e7c57c4`／薄改主体 `d658cdc`），终判 V-B 坐实——S-1 单帧 error 关账渲染具名失败 reject/409 且该任务零 completed 出参／S-2 双帧晚到 failed 权威为准 N=3 重放恒等／SH-D1..D4 全绿，关联套 submit_proxy 162/162・task_ledger 59/59 rc=0（终判书 V-B/V-D 节）。

注：修后音频五格经网关链路复射属部署窗重射批射程，其读数候回填 §四预留节——本节历史铁证不以候测量替代。

### 证据指针

| 项 | 指针 |
|---|---|
| 主缺陷簇判词与 0/8 原文 | `.collab/reports/full-capability-matrix-verdict-2026-12-18.md` §三 L112-L124（L124 判词条）· commit `5758766` |
| rev68 双帧序列与音乐三格补射读数 | `.collab/audits/2026-12-17-QA-FINALGATE-R68-CLOSE.md` L14／L84-L86／L109（销案率 3/8・承诺面未兑现句） |
| cfire 旁路直证格 | `.collab/inbox/EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1-rev3-INTAKE-MEMO.md` §五 L50 · commit `a97c1d9` |
| 三层修复直证 | commits `cb43ffe`・`e7c57c4`・`d658cdc`・`da24cc4`；终判书 `submit-hang-combo-final-verdict-2026-12-18.md` V-B/V-C（`6197335`）；生产送件 `sources/nas-swap-a-r17-record-2026-12-18.md`（`2ad9d11`） |
| 执行腿/网络排除 | `.collab/reports/redyellow-recheck-verdict-2026-12-18.md` §三 3.1 L101 · commit `d385c41` |

### 请求 C 侧动作（闭集）

- **Q1〔写出路径核对〕**：请对贵侧在册 tts/music 族各模型服务逐一核对本机推理产物的**实际写出路径**——各族推理完成后产物落至哪个目录（或对象存储腿）、是否存在「结算面完成而盘上零写入」分支。
- **Q2〔磁盘配额核对〕**：请核对该些推理所在盘的**配额与满员状态**（写失败致产物消失为常见案型；如顺带见同期其它异常一并注记即可）。只需核对结论，不需要向我方提供日志实体。
- **Q3〔丢在哪一步定性〕**：请以回执给「**产物在哪一步丢的**」定性——三分亦可：未产出／产出但不可见（写至我方不可读盘面）／产出后被移除。若定性落入引擎内部节点级归因，可按贵侧私盲惯例标不可外断，但前两步（有无产出、写到哪去）的排除性结论请给出。

### 本案回执要求要点

书面对象＝上述 Q1-Q3 之结论性答复；逐模型服务的产物落点目录面值（目录名级即可）；署名随件（见文末第 2 条）。

---

## 二、案二・产物采回链末段断点（arts=[]・video×{t2/ref2} 四格 ＋ music×edit 直证位）【预立案・候重射批定谳数据】

### 现象段

- P1 五格复打终账（两轮实弹・恰一发纪律全程未破）受理与执行面俱活直证：video×t2 格历窗前置波 t2v 实跑完成——账本行 ts=2026-12-18 00:13:50 task_type=t2v run_time_s=938.237 queue_wait_s=0.0 完成态在场（`.scratch/P1-REFIRE/R2/forensic_T1.txt` L7-L9）；video×ref2 单参考臂 SUBMIT 200 → run 901.335s terminal（`.scratch/P1-REFIRE/readings_p1refire_r2.json` L25）；fl2va ref2 首帧臂 completed_no_artifact run 905.3s；guide 多参考引导臂 marker pid 命中窗内未到终态候续读；music×edit 格 cfire 旁路 completed=True 十秒即绿（INTAKE-MEMO §五 L44-L50 逐格表）。
- 然五格产物采回链末段全空：arts=[]（readings_p1refire_r2.json L33/L58/L81），含前述 t2v 938.237s 完成态格——「提交受理→引擎执行→产物采回」链末段断。与 12-17 INVEST 件 P5（F-05 遗产·签发 URI 实测 HEAD 403/GET 404 NoSuchKey·`.collab/outbox/EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1.md` L41-L43）同谱系＝产物落点问题。
- **在册纪律必载一条**（总报告 §六遗留清单条 2 增注 verbatim 誊录，L154）：「QA 复验将其中十黄的现势断点改判为『A 受理面挂死』（§〇.4 条3），arts=[] 属旧观察值、**与现势断点的因果次序待修案后重测**。」故本案标注「**预立案・候重射批定谳数据**」：此断点是否受旧挂死污染尚未定谳，不预判不预设结论；终判书在册口径「G06-G16 因果次序重定谳与上游产源采集同批」（`6197335`·生效后账面影响行 L74）。

### 我方已排除面清单

- **12-15 两令射程在册**：唯一 C 网关 8080／分段网关作废口径下，产物落点归属须先定谳再起票——本方迄今守此纪律（不预先认改、不凭空起票），是以本案取预立案形而非修法票。
- **网络层黑洞**：C :8080 ms 级可达直证（与案一同源辅证①，redyellow-recheck §三 3.1 L101）。
- **命名与路由面**：五格全部以 B 注册表册名直提零改名被受理/执行（INTAKE-MEMO rev-4 §5.3 L54 销案判定・R3-③闭账；commit `a97c1d9`）——注册同步面修复生效经实弹复核，非本案疑点。

### 证据指针

| 项 | 指针 |
|---|---|
| 五格逐格终账＋遗留红一条 | `.collab/inbox/EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1-rev3-INTAKE-MEMO.md` §五 L44-L50／L55 · commit `a97c1d9` |
| P1 复打终账表＋双向对账闭环 | `.collab/reports/full-capability-matrix-verdict-2026-12-18.md` §四 L128-L138 · commit `5758766` |
| 因果次序增注原文 | 同上 §六条 2 L154（改判背景另见其 §〇.4 条3 L46）・commit `5758766` |
| wave-1 t2v 完成态原始读数 | `.scratch/P1-REFIRE/R2/forensic_T1.txt` L7-L9（账本行人名与指纹值本文不展开） |
| arts=[] 与 901.335s 原始读数 | `.scratch/P1-REFIRE/readings_p1refire_r2.json` L25・L33・L58・L81 |
| 因果次序重定谳口径 | `.collab/reports/submit-hang-combo-final-verdict-2026-12-18.md` L74 · commit `6197335` |
| F-05 前史（P5 邻案问句先例） | `.collab/outbox/EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1.md` L41-L43 |

### 请求 C 侧动作（闭集）

- **Q1〔产物落点归属表〕**：请给出**每族 output_paths 的实际写盘面归属表**——video×t2 臂／video×ref2 三臂（首帧/单参考/引导）与 ace_step music 族各自：实际写出到哪（本地目录／对象存储腿／无处可写三分择一）、写出时相对结算帧的时序、失败或超时路径下是否撤写或改写。12-17 INVEST 件 P5 段所询「何时写桶、失败是否撤签」之历史问句并入本表一并回执即可。
- **Q2〔无写手认领〕**：如某族历史上即无真实写出实现（「completed 而无人写盘」），请直接认领该族现状面值——该面值回执即为我方归因依据，不作追责用途。
- **预立案申明**：若重射批读数改变因果次序，本案随新读数撤卷或滚正；回执到达前双方均不以任何定性为成立。

### 本案回执要求要点

书面对象＝产物落点归属表（面值级・逐族一行）＋Q2 认领与否；附可复核锚（如一次实调产物字节数级读数，循 rev-3 R3-③ 活体直证形制）；署名随件。

---

## 三、案三・utility 族 seedvr2_video_upscale ops 承载腿未接线处置排期（U-05・候裁留存格・问句依重射批终账行改写）

### 现象段

- 问句演进申明：本案原问「引擎在不在场」（weights/环境缺席假设·yoloe 时代观察值）——红黄档重射批生产探针证伪该问句前提：**现势＝能力声明完备（declared✓）而 ops 承载腿明示未接线**。正形一发 503@2ms 系统原话逐字上浮：「**ops execution arm unwired (route registered; execution-leg disposition pending dedicated ticket)**」（`.scratch/REDYELLOW-REREFIRE/out_rest_firings.jsonl:25-29`・终账块 R4_U05_ops_upscale 段・body 行 29）——即路由已在册而执行腿候专票接线：「能力在册・执行面腿缺」。旧在场性假设降为脚注保留演进痕迹（见本节末），不构成本案任何诉求。
- 三合一事实（判定件 v2 §六行①②③照录・三条直证齐列）：① declared✓——registry 声明面完备（IN・weights 两枚申报・workflow 在册）；② ops 承载腿明示未接线——上引系统原话；③ cfire 旧通道非 QA 席可达半径——casebook 原载体形制（yoloe 时代）今存通道清单零命中。

### 我方已排除面清单

- **A/B 码面与命名面**：B 注册表 entry 双面对验恒等＋容器 resolve [utility] 实测通过（`.collab/reports/redyellow-recheck-verdict-2026-12-18.md` §一 #5 行 L43・commit `d385c41`）；受理链与转发链行为正确性历窗在册——utility 同族 U-01/U-02/U-03 三枚真产物字节级恒等绿在册（全能力矩阵 §一 Utility 表 L91-L93），utility 执行链本身健全成立，断点集中于本条 entry 的 ops 承载腿一环；勿与同族绿格并账（沿 U05 先例件 §三口径）。

### 证据指针（三条照录判定件 v2 §六・本席逐项盘上现读核验恒等）

| # | 事实 | 指针 |
|---|---|---|
| ① | declared✓——registry 声明面完备（IN・weights 两枚申报・workflow 在册） | `.collab/reports/redyellow-recheck-verdict-2026-12-18.md` §一#5 行 L43 · commit `d385c41`；其探针输出 `.scratch/REDYELLOW-RECHECK/out_p1_static.json` p4 段（`p4_u05_face` 键·盘上现读在场） |
| ② | ops 承载腿明示未接线——正形一发 503@2ms 系统原话逐字上浮 | `.scratch/REDYELLOW-REREFIRE/out_rest_firings.jsonl:25-29`（终账块 R4_U05_ops_upscale 段・body 行 29 verbatim） |
| ③ | cfire 旧通道不可达——casebook 原载体形制今存通道清单零命中 | 判定件 v1 §五差异登记行（同上件・commit `d385c41`）＋`.scratch/QA-FINAL-GATE/casebook.md:47`（U-05 行・cfire 通道×yoloe26_basic_api_workflow.json 载体） |
| 问句改写来源 | 「原问『引擎在不在场』→实问改为『ops execution-leg 谁来接线＋排期』」 | `.collab/reports/redyellow-rererefire-verdict-2026-12-18.md` §六 L68-L76 · commit `1de93e1` |

### 请求 C 侧动作（闭集二问・独立可销・沿 U05 权重工单先例形制・问句面依判定件 v2 §六改写口径）

- **Q-1〔接线主体＋排期〕**：ops execution-leg 接线主体是谁（C 侧运维／池主／其他具名一方）？排期何日（日期或窗口面值即可）？落地后回执要素＝一次实调 completed∧输出非空读数（或等价活体直证）。
- **Q-2〔明确否定答复〕**：若答「暂无计划」，请给明确否定答复回执——**否定答复即我方销案依据**：我方将转缩面条目申名流程（该能力自对外承诺清单除名具名声明），验收矩阵循 yoloe 除名先例把本格分母撤出改留档痕行处理，不再持续挂红误导上线判断。

> 脚注（旧问句演进痕迹留存）：「引擎（weights/环境）在不在场」之历史假设源自 yoloe 时代观察值（weights 缺席 auto_download 无外联通道；候裁双口径申明随登 R68C 判词 L101 段；casebook 原载体 yoloe 系条目已经除名单原子笔处置 B 仓 `b2f747c`・本格不随该除名自动销案）。该假设已被上列①②③三直证取代——weights 声明面已完备，所缺者为执行腿接线而非环境资产；此处仅存演进记录，不构成诉求。

### 本案回执要求要点

书面对象＝Q-1 排期面或 Q-2 否定答复二者择一（两者皆给更佳）；署名随件。

---

## 四、重射批增补读数（终账数据已填载）

### 块 A ・十黄两轮重放总账（受理成功面与具名拒台账行）

- **受理成功面孤例**：video×t2 格 REST /v1/videos 正形 200@268ms→`t-de9f987f…` queued(progress=0)——同一路径旧断点 >100s 无响应 vs 今 268ms 具名受理，挂死修复生产面直证成立（`.collab/reports/redyellow-rererefire-verdict-2026-12-18.md` §一 L15 · commit `3cdf4ff`；原始行 `.scratch/REDYELLOW-REREFIRE/out_rest_firings.jsonl:2`）。
- **第一轮具名拒台账行**：容器侧 image×edit 两格 503@20006ms 同款逐字（§一 L16-L17・原始行 out_rest_firings.jsonl:3 段）；边缘侧十发 HTTP 200@~20.0x s body 一律 MCP isError 封装具名拒（§一 L20-L24・逐发原文 `.scratch/REDYELLOW-REREFIRE/live_E{1..10}_*.json`）；utility ops 腿 503@2ms unwired 声明（§一 L18・body out_rest_firings.jsonl:25-29·即案三证据②同源件）。
- **恢复窗序贯具名拒台账行**：音频段六发（F-11R/F-12→t2s 域・F-13/F-16/F-17→t2m 域・F-01→t2i 域・本机 00:52:05–00:53:56）与视频段四发（F-06/F-07/F-08/F-09→t2v 域・本机 00:54:23–00:55:29），全十发同型 no_capacity@20.0x s（判定件 §七 L87-L94 表・逐发落盘 `.scratch/REDYELLOW-REREFIRE/live_RETRY_F-{11R,12,13,16,17,01,06,07,08,09}.json` 十枚在盘核验）。
- **账面口径**：受理层具名拒＝零执行发生，沿 G06 先例不计入格内开火额（§一 L28 重试轮政策申明／L97 判读①「连坐第十三至二十八枚」）——黄档诸格本轮账面维持「腿达通・执行未发生」；案一音频五格与案二 arts 之复测候供给面复线窗，原 P1 波历史读数依旧在册有效。

### 块 B ・F-05 执行失败终态全链（受理→执行→failed）

五段各附指针：

1. **受理**：本机 21:32:04（created_at=1797600724 ≡ 2026-12-18T13:32:04Z 换算）200@268ms→`t-de9f987f…` queued progress=0——判定件 §一 L15／§四 L56・原始行 out_rest_firings.jsonl:2。
2. **执行**：run_time_s=926.344≈13:47:30Z 失败锚——此锚源自体检窗现场传述读数（盘上无实体档案件可附文件指针・按合稿令指定口径如实誊录）；算术自检恒等成立：13:32:04Z＋926.344s＝13:47:30.3Z。
3. **failed 终态**：双路径查询 /v1/videos/{tid} 与 /v1/tasks/{tid} 均 HTTP 409 `task_not_completed` 携 task 全文 `"status":"failed","progress":0"` 逐字——判定件 §七 L83；逐字档 `.scratch/REDYELLOW-REREFIRE/f05_status_readout.txt`（＋f05_dual_probe.py md5 eaf750ce 双侧核等在册）。
4. **失败时刻查询面不可读**：查询体不带 updated_at/error 字段——判定件 §七 L84 三分类判读（已终态分支 failed）。
5. **task_id 不在 A 卷**：`t-de9f987f…` 于 A 数据卷全簿文件（requests/probe-events/*.log/*.txt）grep 零命中——任务账不在 A 卷形制为在册事实（`sources/nas-capacity-healthcheck-2026-12-19.md` S2 窗①・commit `d718a75`）。

随行注记：挂死销案直证不变（受理腿 268ms vs 旧 >100s）；档位定谳候失败归因（C/引擎域）另窗；A 侧日志援材缺口（tail grep 零命中＋place 探针超凭据边界）如实登载于判定件 §七 L85。

### 块 C ・体检三面排除结论与矛盾形态时间轴（UTC 锚照录・commit `d718a75`）

- **三分义判别排除**：物理满载排除——ext.json pool 活体 @17:00:27Z 单候选 AI-Space002:1101 state=in_place・in_flight=0/engine_queued=0/serving=1/available=1/gen_queue_depth=0・gate 段 null・gen_weights 模型地板素材十二余项在场（S3 节）。网络不可达排除——A→192.168.31.148:8080 TCP REACHABLE ms=1.9・对照腿 192.168.31.127:8080 1.7ms（S4 节）。注册表清空排除——DISCOVERY-HB rows=1 持续 unknown_cap=1・四态末次跳变 [12:38:24Z] AI-Space002:1101 恢复观察→在位・其后判死/摘除痕迹零（S2 窗②）。
- **候选面现值一行**（宿主侧只读）：comfy 候选恰一行＝`http://192.168.31.148:8080` label=002-comfy-gw machine_id=AI-Space002 enabled=true overrides.max_inflight=1・queue_timeout_s=20/queue_beat_s=10（S3 节 config 现值段）。
- **拒文出生地收窄**：拒文 'comfy' 字面与 place_api.py:297 抛点族逐字吻合且时窗随 A 热读参数走；包装前缀「B 工具面契约错误」住 A 仓 mcp_face.py:425 透传形制；该拒文字面于 B 仓源码零命中＝非 B 造文；pool_exhausted 异族措辞两日志窗零出现＝强判别位（S1 对照表＋S2 节）。
- **现势金丝雀矛盾直录**：17:00:35–17:00:55Z 正形 generate_speech 一发仍 isError no_capacity@20.06s——拒窗闭着而池面开着，矛盾形态直录（S3 节）。
- **矛盾形态时间轴 UTC 锚汇总**（各条指针分布于上列块 A/C）：13:32:04Z F-05 受理占位 → 13:33:11–13:36:11Z 边缘批连饿十一发 → 13:36:35–13:36:55Z t2s 复核金丝雀 → ≈13:47:30Z F-05 失败锚（块 B・传述口径注随行）→ 16:52:05–16:55:29Z 恢复窗序贯十发全拒 → 17:00:27Z 池面活体全闲 → 17:00:35–17:00:55Z 现势金丝雀仍拒。

### 遗留槽登记（v1.2 后口径）

| 案 | 遗留槽位 | 外部依赖 |
|---|---|---|
| 案一 | 音频五格经网关链路复射之结算面与产物面读数 | 供给面复线窗（判定件 v2 §二 L40「候供给面复线窗」在册） |
| 案二 | 复射 arts 采回面＋G06-G16 因果次序重定谳数据 | 上游产源采集同批与复线窗（终判书在册口径 · `6197335` 影响行） |
| 案三 | ops 承载腿接线回执与排期面 | 本 ticket 案三 Q-1/Q-2 具名回执 |

---

## 五、回执要求（三条・全局）

1. **逐案回应时限**：请收件方对四案（含插卷案零）分别答复可否排期，并给出预计回执到达窗口（可分批回；案零现值申报因传导案一/案二时序定谳建议随首批同回；案二预立案条目宜先行回落点归属表面值再谈时序）。我方按贵方告知之窗口登记入部署日历并安排重射合稿，不单方强加期限。
2. **归因主体署名**：所有回执请署**具名归因主体**（个人或角色名＋时点）——循本通道往来对「回执要求具名」纪律；未署名回执我方将如实登记为来源不明，不作定谳采信。
3. **数据索取接口**：本 ticket 各案 Q 系问句所涉支撑数据，请指定一个可读读取接口或文件通道（如落点归属表面值件／引擎内摘要目录面／权重目录清单对照件任一形制）；传输纪律随行＝凭据零明文过线（token/key/口令一律指纹形或脱敏形，循双方既有凭据纪律先例）。

---

*草拟＝架构席 arch-cside-ticket（fresh 单实例・scoped 文书・C 域三案产能问题工单起草受命）。纯本地草拟：零代码、零 NAS 触、零 plink、未修改任何既有判定件；全部证据指针 file:行／commit hash 可回溯。版本账（append-only）：v1.0（2026-12-18）起草席初案落盘——草稿・候投；§四空节预留；投递放行权在主理人窗。*

*v1.1（2026-12-18）同席续窗增量修订——案零插卷头部（供给侧并发度＝1 现象级直证・限定语 verbatim 誊录 QA 原文口径・对案一/案二传导关系随登）＋案三整节改写（在场性假设→ops 承载腿未接线闭集二问・三直证照录判定件 v2 §六・旧问句降脚注存演进痕迹）＋关联件链行增补 `1de93e1`＋全文案数口径滚正（标题/约束行/回执条一「三案」→含案零四案）。原案一/案二正文一字未动；§四槽位依主理令仍空候合稿回填；头帽状态行保持「草稿・候投」不变。修订恒等自检：`out_rest_firings.jsonl:25-29`／`out_p1_static.json` p4_u05_face 段／`casebook.md:47`／判定件 v2 §四§六全节均本席盘上现读核验；凭据红线 grep 复跑零命中。边界申明与凭据纪律随行 v1.0 不变。*

*v1.2（2026-12-19）同席续窗合稿定本·主理人合稿令受命——案零命题滚正（O-R1 时间轴表照留・第二段终态后反证读数增补〔F-05 failed 终态直读＋序贯十发全拒＋现势金丝雀仍拒〕・升级为「供给面开着×受理面持续闭」矛盾形态直证・限定语纪律不变不代定性）＋勘查靶增补三项（a/b/c・两支等权呈列不预判哪支为真）＋§四以终账数据填载摘帽（块 A 十黄两轮总账／块 B F-05 执行失败全链五段／块 C 体检三面排除与 UTC 锚汇总＋遗留槽登记表）＋头帽状态行转正（正式版 v1.2・主理人已放行投递 2026-12-19）＋时点行/关联件链行（增补 `3cdf4ff`/`d718a75`）/§〇款 1-3 簿记滚正。原案一/案二正文一字未动（diff hunk 核验）；块 B 第 2 段失败锚按传述口径誊录并以算术恒等自检随行（盘上无实体件已如实注记）；凭据红线 grep 复跑零命中；全文状态字样残留自查＝除本版本账历史行外零残留。边界申明与凭据纪律随行 v1.0/v1.1 不变。*
# EXT-2026-12-13-MODULE-MATRIX-v1 — C1 模块×功能划分矩阵（求对齐·主理席 → C2 comfy-split-gateway 会话）

- 出具：C1 token-ledger-proxy 主理席 · 2026-12-13 12:4x
- 性质＝对齐件非放行件：本件不排任何施工刀、不改代码；射程＝两仓「模块怎么划、功能归谁、哪些可复用」的对账基准。

## 字段一 · 编号族

EXT-2026-12-13-MODULE-MATRIX-v1（v1 起 append-only）

## 字段二 · 领办域具名

C2 comfy-split-gateway 会话主理席（对位件＝本侧 DEC-HOST-20261213-UNI-GATEWAY 方向下阶段二先行链；C2 仓对其自身＝当然领办）。

## 字段三 · 效力域声明五行

1. 本席写权域止于本仓（本件落 C1 仓 .collab／outbox／）。
2. 对 C2 仓零写权申明（本件所有 C2 侧读数＝git ls-files／wc 只读现取）。
3. 跨仓投递动作归主理人主根窗（用户转递）。
4. 消费判据归属 C2 侧（其是否逐项回注＝其设计权）。
5. 失效发现面＝随动账（本件 C2 列钉值＝当轮现读，其仓换代即漂＝漂移发现责任在我方随动账）。

## 字段四 · 诉求体闭集

- R-1（动作诉求）＝请 C2 逐项对账本矩阵「C2 载体」列：确认／勘正／补漏（尤其：其仓是否有矩阵未收录的网关功能段、是否有 IP 免 key 对等族），逐项可销账。
- R-2（随动知会）＝C1 侧三区口径＝内核（纯网关职能）／业务插件（LLM 与 ComfyUI 各一）／看护域（独立打包），与本仓设计先行件 TK-UNIGW-20261213 三区地图同族——C2 侧无需动作，供其对表。
- R-3（信息诉求）＝请 C2 给出内核复用序意见：F-2 接收腿／F-3 路径层／F-4 装载纪律／F-5 账本容器四族中其侧认为哪族先合最稳（本侧意见在矩阵复用判定列，不锁死）。

## 字段五 · 钉值取证面（全部当轮现读·blob 四十位＋行数成对）

C1 侧（HEAD a633bdb352b853180c7b97a36e7c5b106a409722）：
- gateway／collector_proxy.py b107a2f4433088e6b1894899dfc02e21a8934767／2265 行
- gateway／keyauth.py 148bc0d364e32de748b620af7fcd40d0afb04aeb／311 行
- gateway／ledger_watchdog.py d37e1fb2de556969f9e759a343173135d8e52fc9／1024 行
- gateway／switch_proxy.py 16834087a35180d492d010e08df00a37018fc242／416 行
- gateway／paths.py b5047fc32957b1adae1dcf7a44b225f45bc8034f／114 行
- gateway／watchdog-launcher.py d78e9de4bc96bcb297be98af69e657bfc7fdf105／76 行
- monitor／monitor_ext.py e03bf5e84f432473de43efd6c4efb4fc3de404d9／655 行
- reporting／daily_report.py 9289064c401a90d7dbf3658e500ce6675f2d2b62／323 行
- reporting／html_report.py 45e4355714dc6faca5fd5de78003486032c9e440／445 行

C2 侧（只读现取 HEAD a84e8321e109f501f1eca8f49f69e3c3caa80290）：
- gateway／comfy_gateway.py 6de2d4d25f01e1074faf321d3bef5f152d2f1a94／4928 行
- gateway／keyauth.py 4d39522632a034904942068779fa8595ebdc30c6／165 行
- gateway／keys_pull.py 5e15e3782ceda27f611854d5e54da0de94913d26／252 行
- gateway／env.py b800a6b8473a5d1ffc03ece6e461288d65ff7824／122 行
- gateway／profile.py ee1cc9e87f0f69ca8b80ef5c1f6aa8502fcad1c9／168 行
- gateway／safety_lines.py b6078682badecf06f503a3393ce82eaaaf84e1f5／369 行
- gateway／split_rules.py 795d8e06fb0b797f16a7c21cc4712f28aab0714a／544 行
- gateway／split_graphs.py 884ff9230d45497764430039f2cc2bcf2724d749／224 行
- gateway／cond_split.py 7ad97257a3484bae9024ac7d7b57855d50735b68／382 行
- gateway／pipe3.py e2d1091b54cee4236f25daf70d361c1bb96a7b4b／259 行
- gateway／pipe3_matrix.py 976fad8f04727e5c578abca76b17b2bd7c2928da／276 行
- gateway／stage_timing.py 82121a0158af494e1a1d1a88b5431851d1393afa／262 行
- gateway／drift_metrics.py 2c5a00fe55a93ccb8afe1f56ae24822422234258／232 行
- gateway／dm_matrix.py ac4c8e753e9f7fe9994dae1c7633118d113fce7d／75 行 · gateway／dm_table.py 9532a1bc0de751fba37c7b1dc00793038b753daf／36 行
- 数据面：gateway_tiers.yaml 9bf1f26d39ad8965e57c84c07c4187d4f55bd1ed／50 行 · gateway_weights.yaml f7f73f8e907f39da0221425879b98b0b196da069／103 行 · gateway_safety_lines.yaml bf8a4b890fb27ef15b25a3a950e875f312cd17d1／187 行

治理面：DECISIONS.md 12b2d008c340433d625e8d4cc4dd559e337a7853／222 行 · 设计先行件 TK-UNIGW-20261213-design.md 31c36f2843d4dee1f3bb98e998ab216a9f8576a4／248 行。

## 字段六 · 依据链

- DEC-HOST-20261213-UNI-GATEWAY（DECISIONS 12b2d008／222 行在册）：⟦逐步把 C1、C2 的 key 鉴权、记账等纯网关职能统一成一套，趋向于合并为一个网关，而看门狗、ComfyUI 分段这些业务能力变成网关插件⟧
- 决策者本轮亲笔（2026-12-13 12:3x，主根窗转述在册）：⟦我觉得你和 C2 先在模块划分上达成一致，可以复用的部分达成高度一致，但是不一定只是 key 模块复用。出具一份你的模块×功能划分矩阵⟧
- 已对称链上事实＝TK-KEYAUTH／TK-KEYSYM／KEYPULL／KEYDIST／AUTHALIGN 五链在册（两侧 keyauth 同源 vendor、五键字段名基准候选、fp 律 sha256 前八位同款、闸先于路由同款）。

## 字段七 · 响应面与时效

- C2 侧销账动作＝对其仓内矩阵 C2 列逐项回注（确认／勘正／补漏＋R-3 复用序意见），落其 outbox 同名对位件经主根窗转递。
- C1 侧销待口径＝成文即销「待发」态；投递归主根窗。
- 时效＝随 C2 下一收口拍／汇链窗；与非功能链（OPS-1213-WLRETIRE 退役刀链）解耦——矩阵对齐不阻塞该链既有挂账（E-①E-②）。

## 字段八 · 状态面

已成文＋登记（本笔 commit）＋呈递主理人（本窗即主理窗，候用户转递）。已闭合候 C2 对账回执回注。

### rev 段（append-only·2026-12-13 13:1x 消费回注）

- C2 回执已收归档＝本仓 .collab/inbox/EXT-REPLY-2026-12-13-MODULE-MATRIX-v1.md（132 行）＝置「已消费」；登记笔＝DEC-HOST-20261213-MATRIX-C2-ACK 入册。
- 本侧接受回执全部勘正/补漏（X5 出口读侧腿补格／X11 载体列归一＋插件运行时 vs harness 分层／X14 补 F-15 多门听受＋状态自描述族／X12 拒行腿攻防点／X8 /watchlist 交棒面在岗限定式改述）＝附录 A 以「附录 A＋回执勘正」合并态作两仓对账基准。
- 本侧对回执两枚分歧的处置＝F-3 缺省基准倾向撤回（改呈「内核定接口＋两侧适配器」枝候裁）；F-8 采三分割倾向（读数原语探针入内核）＝两枚均入阶段二设计先行件联裁射程，禁排刀沿例。
- 复用序 F-2→F-5→F-4→F-3 采纳为排刀讨论基线。
- 双侧账平条件＝回执 X8/X11/X14/X16 各枚随动回注已随本段＋DECISIONS 登记笔完成＝置「已闭合」（矩阵链）；后续实质裁点（F-3 枝／F-8 三分割／先行件七问）归设计链另走。

### rev 段二（append-only·2026-12-13 13:1x 用户口径增补登记）

- 矩阵增补候选族 **F-16 状态观察面（监视器）**＝观察面归属与 F-5/F-13 判据同构：系统环境基础监测（GPU/RAM/盘/网卡读数＋采集环＋渲染骨架＋观测页本体）＝网关内核自有；插件特色监测＝插件申报插入段（ComfyUI＝lane 热态/阶段计时/门表差分；LLM＝引擎槽位/in-flight/拒绝计数）。与 C2 回执 X14 补B（状态自描述/能力宣告面）同族，联裁时并议。
- 边界两钉＝插入段只读观测不成控制通道（依赖图单向红线沿册）；monitor 持 key 沿 OPS-1213 硬门不变。
- 在册依据＝DEC-HOST-20261213-MONITOR-ZONE；候 C2 侧对该增补族对位回注（append 于其回执 rev 段）。

---

## 附录 A · 模块×功能划分矩阵（本件本体）

行＝功能族（F-1…F-14）；列＝两仓现载体／现态判定／统一网关归属建议／复用判定。归属列＝C1 侧意见（候 C2 对账，非裁定）。

### 内核候选区（纯网关职能·趋向单进程共用一套）

| 功能族 | C1 载体 | C2 载体 | 现态判定 | 复用判定（可复用高度一致区） |
|---|---|---|---|---|
| F-1 入口鉴权（key 提取两头两取一／fp 指纹律／fp 册查环／401 具名拒因） | keyauth.py 311 | keyauth.py 165 | **已对称**（同源 vendor·三律 verbatim 随迁） | 已一套·实现合并＝内核第一刀零争议区 |
| F-2 凭据下发接收腿（订阅拉取／快照落地／源合取面） | collector_proxy 内嵌段（keydist 三函数＋五键） | keys_pull.py 252（独立件） | 同功能异形（内嵌 vs 独立小件）；五键＋订阅头字段名已对齐 | 可复用·本侧倾向统一为独立件形态（C2 形制更拆得开）；卡点＝C1 内嵌段搬家＝随阶段二 |
| F-3 可移植路径／环境解析（锚点四制／无盘符硬编码） | paths.py 114（四锚点形制） | env.py 122（环境变量＋profile 两级） | 同功能异形·两制并存已成立 | 可复用·本侧倾向以 C1 四锚点制为基准候选（更通用），C2 env 语义并入其一锚点——候 C2 意见 |
| F-4 配置／台账装载纪律（形状校验／fail-closed／指纹漂移降格／mtime 缓存） | load_config＋各 settings 现读段（缓存先例被 C2 注释点名引用） | profile.py 168＋safety_lines.py 369（fail closed 拒启动＋指纹三层） | 纪律已同源互鉴·强度 C2 更成文 | 可复用＝纪律先统一（fail-closed＋漂移降格为基准候选），装载器件本体后合 |
| F-5 台账容器（锁＋追加 jsonl·两本账隔离·一账一职） | Recorder 类＋用量账＋拒绝账 | admission／profile_events／task_metering 三账（写形制沿本仓先例） | 纪律已同源（其注释直引本仓先例） | 可复用·Recorder 形制＋两本账隔离律入内核 |
| F-7 路由门禁（default-deny·闸先于路由·401 先于 404） | do_GET／do_POST 闸（_AUTH_ALLOW 十枚＋probe 四枚＝OPS-1213-WLRETIRE 在途清零） | method×path 全矩阵 default-deny（已零豁免） | 纪律同款·豁免面 C1 未清（在途） | 可复用·终态两侧＝零 IP 豁免＋零路径豁免（DEC-HOST-20261213-IPWL-RETIRE） |

### 看护域（业务能力·独立打包·网关内核与看护解耦）

| 功能族 | C1 载体 | C2 载体 | 现态判定 | 复用判定 |
|---|---|---|---|---|
| F-8 准入水位闸（RAM _reserve／gate 参数随槽对齐） | Gate 类＋_gate_params＋看护侧 ram-reserve-mib | safety_lines.yaml 187＋safety_lines.py（RAM 准入闸在门面内） | 同功能异形（C1 水位在看守侧·C2 水位在业务进程内） | 部分复用·本侧意见＝闸判定纪律入内核，水位数值源留各插件自持——归 design 先行件 §三 watch-guard 边界联裁 |
| F-9 进程看护（探活重拉／世代错峰／类型级安全启动／单实例锁） | ledger_watchdog 1024＋launcher 76 | 无（经 watch_url／watchlist 交棒面消费——注：该交棒面已不再被消费，在册） | C1 独有·C2 零涉 | 看护打包成独立模块（用户三步口径之二）——C2 侧零改动即可搭统一网关看护 |
| F-10 换码换载闸（重启前置检查） | switch_proxy 416 | 无（其换码窗自有工序） | C1 独有 | 不强制统一·看护域伴生件 |

### 业务插件区（网关职能放行后由各插件自持·互不复用）

| 功能族 | C1 载体 | C2 载体 | 现态判定 | 复用判定 |
|---|---|---|---|---|
| F-11 LLM 业务（协议转发／overflow 改写／引擎花名册／能力宣告） | collector_proxy Handler＋overflow 族＋engine 族＋capabilities | 无 | LLM 插件独有 | 不并入内核·插件接口候选＝「网关鉴权放行后交业务」单向钩（沿其 R2-1 业务与 key 解耦裁定·本侧同裁为则） |
| F-12 ComfyUI 分段业务（整图拆分／三级流水／热态权重／阶段计时／conditioning 过盘） | 无（本侧仅作为被看护条目） | comfy_gateway 4928 主体＋split_rules 544＋split_graphs 224＋cond_split 382＋pipe3 259＋stage_timing 262 | ComfyUI 插件独有 | 不并入内核·整体即「ComfyUI 分段插件」本体候选 |
| F-13 计量语义（LLM token 用量 vs 生成任务当量） | usage 三提取器＋计价表 api-price-table.csv 23 | task_metering 甲乙档（观测面第三账） | 业务域语义不同 | 语义不统一·容器复用（＝F-5）·计价面 C1 独有 |

### 独有保留区（判不统一·只登记）

| 功能族 | C1 载体 | C2 载体 | 复用判定 |
|---|---|---|---|
| F-14 报表／终端监视面／编译面评估件 | monitor_ext 655＋reporting 768＋data-defs | drift_metrics 232＋dm_matrix 75＋dm_table 36（评估面·不在网关运行主链） | 各自独有·不入统一网关射程；monitor 页持 key 改造沿 OPS-1213 硬门在册 |

## 附录 B · 矩阵要点三句（给用户/C2 的速读版）

1. 可复用高度一致区不止 key（F-1 已一套）——接收腿（F-2）、路径层（F-3）、装载纪律（F-4）、账本容器（F-5）、门禁纪律（F-7）五族同样可复用，其中 F-4／F-5／F-7 的「纪律」层其实已经同源互鉴，差的是件本体合并。
2. 看护（F-9）与两条业务插件（F-11／F-12）＝不并入内核的三块，与用户「看门狗、ComfyUI 分段变插件」裁定一一对位；看护打包对 C2 零改动。
3. 计量语义（F-13）刻意不统一：LLM 按 token 计价与 ComfyUI 按任务当量记账是两种业务语义，统一的是账本容器不是记账语义——这是矩阵里唯一「看似该统一而建议不统一」的判点，候 C2 对账时重点攻防处。

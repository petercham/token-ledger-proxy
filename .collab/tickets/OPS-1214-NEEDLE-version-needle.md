# OPS-1214-NEEDLE 维护票（薄票）：版本针滚更 rev17y→rev17z——补 CONSUME 落裁1b 挂账的 bump 欠账（一次带上 CONSUME＋OBSFIX 两载荷）

- Status: **draft**（架构席开票 2026-12-14·候票前复核＋转正·**排刀前置＝OBSFIX 施工笔合链**＝见 ④条一）。
- 票型＝**维护票（薄票·微档）**——落裁挂账义务票＝DECISIONS DEC-HOST-2026-12-14-CONSUME-BUMPADJ 落裁1（采 1b＝CONSUME 零 bump＝bump 改挂另笔薄票 OPS-1214-NEEDLE＝collector_proxy:162 一行 replace＋selftest_proxy 两 rec 随钉＝CONSUME 收口后换码窗前另起租约）＋CONSUME-CLOSED 后继点名行（DECISIONS:660）。
- 起草席位／修票权席位＝architect
- 止痛归因声明＝不适用（非缺陷票·维护挂账兑现）。
- 三问可答字段＝**豁免申报一行**（维护微票豁免通道·仅在场性）＝机制本体真源＝DECISIONS DEC-HOST-2026-12-14-CONSUME-BUMPADJ 落裁1 行＋CONSUME 收口登记备注②（接线腿 DEFAULT_CONFIG_PATH 副作用＝OPS-1214-NEEDLE/换码窗工序注记在册）。
- 三域归属＝运维识别面（/capabilities 自报版本＝非功能面·版本针随册律）。
- 威胁实例背书＝推演面两枚＝①rev17y 针与链上载荷脱节＝换码窗对读无从确认 CONSUME/OBSFIX 载荷在场（版本识别面失真）；②换码窗只开一次承诺落空＝rev17z 一次带两载荷＝若本票先行单独合链＝rev17z 只带 CONSUME＝OBSFIX 再 bump＝两窗＝排程白纸封堵（④条一＋V0）。
- 产品闸状态＝判定件指向＝DECISIONS DEC-HOST-2026-12-14-CONSUME-BUMPADJ 落裁1（bump 义务本体在册＝本票即兑现）。
- 产品符合性确认＝零功能行为变化＝GATEWAY_VERSION 仅 /capabilities 自报字符串滚更（:939 读取腿零触）＋selftest_proxy 两 rec 针值随 bump 滚（断言结构零变）＋CHANGELOG/MANIFEST 登记面。
- 前端三闸输入声明＝不适用（非前端类·申报一行）。
- 编号自查＝tickets／drafts／DECISIONS／MANIFEST 四路现跑 grep NEEDLE＝命中全为 CONSUME-BUMPADJ/CONSUME-CLOSED 沿册点名行（DECISIONS:632/657/660＋收口登记＋CHANGELOG:3/6＋MANIFEST:824＋OBSFIX draft 沿册三处）＝无 OPS-1214-NEEDLE 票面在前＝票号可用。
- 开端读数（起笔当轮现读·覆写 host 11:50 采集值）：ANCHOR（开票轮）＝ab7a9ef（HEAD＝OBSFIX draft 笔后）；**开工 ANCHOR＝开工当轮现读覆写**（白纸＝OBSFIX 施工笔合链后的 HEAD＝V0 前置断言现跑）；靶面四枚＝gateway/collector_proxy.py blob feb2e9c9／**2651 行**／:162 GATEWAY_VERSION = "rev17y" 现读在位（:939 读取腿在场零触）；tests/selftest_proxy.py blob 2db6ee25／**3265 行**／:2673-2674 〔_kneed〕 两针行＋:2684 断言段＋:2664-2672 注释链＝第一 rec（④-8 族）；:3224-3228 〔_vneed〕＋rec 描述行＝第二 rec（③-8 族）；CHANGELOG.md blob 1926fb86／444 行（BOM+CRLF 形制＝③-7 编码守卫在册）；MANIFEST.md blob f6ef16bc／864 行（noBOM+CRLF＝2.56 节顶格在册）。
- countersign 呈报值＝族体 sha256("OPS-1214-NEEDLE")[:16]＝**30c33db8a3d9e468**；含顺位后缀现算 sha256("OPS-1214-NEEDLE-1")[:16]＝**d9e6277ce46b2d72**

## ① 目标

兑现 CONSUME 落裁1b 挂账的版本针 bump 义务＝GATEWAY_VERSION rev17y→rev17z 单行滚更＋selftest_proxy 两 rec 随钉滚更＋CHANGELOG/MANIFEST 登记面；**合链必须晚于 OBSFIX 施工笔**＝rev17z 一次带上 CONSUME＋OBSFIX 两载荷＝换码窗只开一次。

## ② 规格（写集闭集 exact·四枚）

    gateway/collector_proxy.py        ← S-1 :162 一行 replace（值滚 rev17z＋行尾注释随例追加）
    tests/selftest_proxy.py           ← S-2 两 rec 随钉（:2673-2684 族＋:3224-3228 族）
    CHANGELOG.md                      ← S-3 登记条目（BOM+CRLF 形制保持）
    MANIFEST.md                       ← S-4 登记节（noBOM+CRLF 形制保持）

- **S-1**＝:162 一行 replace＝GATEWAY_VERSION = "rev17z"＋行尾注释沿该行现注形制追加一段（TK-UNIGW-CONSUME-20261214-1 族针随册 rev17y->rev17z＝消费腿接线载荷入针＝1b 落裁挂账兑现＝OPS-1214-NEEDLE 另笔）；除该行外全字节零动（单行性＝V4 numstat 1/1 坐实）；:939 读取腿与其余面零触。
- **S-2**（两 rec 随钉＝断言结构零变＝只滚针值＋注释链追加句）：
  1. 第一 rec（④-8 keyauth law-verbatim 族·:2673-2674）：〔_kneed〕 现两针行 "rev17s" 计数期望 0／"rev17y" 计数期望 1 → 滚为 **旧针退场一格**＝"rev17y" 计数期望 **0**＋"rev17z" 计数期望 **1**；:2684 断言段随滚（_kneed["rev17y"] == 0 and _kneed["rev17z"] == 1）；:2664-2672 注释链追加一行（OPS-1214-NEEDLE 版本针薄票＝族针随册 bump rev17y -> rev17z＝同先例白纸＝本 needle 随 bump 再改钉）。
  2. 第二 rec（③-8 keydist 族·:3224-3228）：〔_vneed〕 现 rev17t 期望 0／rev17y 期望 1／fam（GATEWAY_VERSION = "rev17 族计数）期望 1 → 滚为 rev17y 期望 **0**／rev17z 期望 **1**／fam 期望 **1**（族计数形制零变）；rec 描述行沿该 rec 自身「needle follows the bump」先例句式追加随登句（OPS-1214-NEEDLE bump rev17y->rev17z）。
  3. 两 rec 格名与 selftest_proxy 总格数 **94 零变**（本票＝随钉非加格）；③-7／③-7 编码守卫零触＝CHANGELOG BOM+CRLF／MANIFEST noBOM+CRLF 形制由 V1 内含直证。
- **S-3**＝CHANGELOG 顶格新增 OPS-1214-NEEDLE 条目（一行摘要＋载荷对读行＝rev17z＝CONSUME 落裁1b 挂账兑现＋OBSFIX 归因去重两载荷入针＝换码窗工序注记一行＝rev17z 生效＝用户重启 8080 时点＝ops 面白纸非本票施工面）；文件形制 BOM+CRLF 保持（③-7 编码守卫＝V1 内含）。
- **S-4**＝MANIFEST 尾追新节（编号沿 2.56 后续格＝开工当轮现读落号）；文件形制 noBOM+CRLF 保持（沿 host 清算笔 1271e7a 教训＝禁破编码守卫）。
- 票本体 OPS-1214-NEEDLE-version-needle.md 登记面**不计验收 diff**（沿例）。

**禁动面**＝gateway/collector_proxy.py 除 :162 行外全字节（hash 会变＝以 V4 单行性坐实非 blob 恒等）／gateway/gate_registry.py／gateway/plugin_bootstrap.py／gateway/plugin_registry.py／gateway/hook_registry.py／gateway/observability_container.py（OBSFIX 载荷＝开工 ANCHOR 时点已含＝本票 diff 零触）／gateway/keyauth 族／gateway/env 族／gateway/watchdog 族／keys_pull／monitor/**／config.json*／data/**／data-defs/**／docs/**／tests 其余各册／.collab/**（票面枚除外）。

## ③ 验收标准（全机械可判）

- **V0 排程前置断言（开工当轮现跑）**＝git log --oneline ANCHOR^..ANCHOR 段内〔TK-UNIGW-OBSFIX-20261214-1〕施工笔在场＝**不在场＝停手呈报不合链**（排程白纸＝④条一）＋OBSFIX 收口登记或节点4 绿读数在册呈报对拍；
- **V1 主验收臂**＝python tests/selftest_proxy.py exit 0＝**94/94**（新针 rev17z＝两随钉 rec 绿＝旧针退场计数 0 直证）；
- V2 git diff --name-only ANCHOR..HEAD＝恰四枚 ⊆ S-1..S-4（exact；票本体笔另计登记面）；
- V3 git diff --numstat ANCHOR..HEAD -- gateway/collector_proxy.py＝**1 1**（单行性）＋git diff 该件 hunk 只含 GATEWAY_VERSION 一行；
- V4 禁动面 diff 空＝git diff ANCHOR..HEAD -- gateway/gate_registry.py gateway/plugin_bootstrap.py gateway/plugin_registry.py gateway/observability_container.py gateway/keyauth.py monitor/ config.json data/ data-defs/ 输出**空**＋四件 blob 恒等现跑（bdf90652／c6dad5dc／324e91c5／a7a86fda 或其 OBSFIX 施工后新值＝开工 ANCHOR 现钉为准）；
- V5 邻面回归不回退＝selftest_observability_container（OBSFIX 加项后全格）／selftest_consume_legs 8／selftest_gate_registry 8 补跑全绿；
- V6 仓根受版本文件计数恒等＝11（沿 G6 先例钉值）。

**灰度判据（票内声明字段）**＝版本针＝运维识别面零功能变免灰（V1 内含＋V3 单行性直证）；**换码窗工序注记一行**＝rev17z 生效＝用户重启 8080 时点（ops 面白纸非本票施工面）＝届时门转发腿＋消费腿＋OBSFIX 归因去重三载荷同窗对读。
**证伪条件（票级）**＝V0 不满足＝停手呈报不合链；V1 红＝回退修票；V2 越枚或 V3 非 1/1＝越界＝回退；V4 非空＝回退。

## ④ 边界约束

- **条一 排程白纸（硬）**＝本票**合并必须晚于 OBSFIX 施工笔合链**＝rev17z 一次带上 CONSUME＋OBSFIX 两载荷＝换码窗只开一次；若 OBSFIX 未合而本票先行＝**停手呈报**（V0 前置断言机械在场）；
- 版本针＝运维识别面非功能面（落裁1 原文在册）＝本票禁夹带任何功能改动；
- selftest_proxy 两 rec 只随钉＝断言本体结构零变＝禁加格禁删格（94 计数钉）；
- commit subject 前缀 〔OPS-1214-NEEDLE〕＋禁 at＋不 push（主理冻结）＋Refs 三钉（DECISIONS CONSUME-BUMPADJ 落裁1 · CONSUME-CLOSED 后继点名行 · countersign 对钉行）。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs＝gateway/collector_proxy.py·tests/selftest_proxy.py·CHANGELOG.md·MANIFEST.md（exact 四枚）；
- deny_globs＝gateway/gate_registry.py·gateway/plugin_bootstrap.py·gateway/plugin_registry.py·gateway/observability_container.py·gateway/keyauth.py·monitor/**·config.json*·data/**·data-defs/**·docs/**·tests/selftest_observability_container.py·tests 其余各册·.collab/decisions/**；
- countersign 呈报＝30c33db8a3d9e468（族体）／d9e6277ce46b2d72（含后缀照登）；租约候架构签注后实例化（**签注窗口可在 OBSFIX 合链前＝排刀与合链受 V0 约束**）；
- 架构席本票笔写域＝.collab/tickets/drafts/ 票面一枚＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面

**候裁 0 枚**（形制全沿先例：针滚形制＝GATE/DAYPROC/SEQLEG/METEREXIT/KEYPULL 五先例句式；登记面＝CONSUME/GATE S-5 先例；排程＝落裁1 白纸）。

**不挂候裁面（点名勿呈）**＝换码窗时点（ops 面白纸＝用户重启 8080＝非本票施工面）；OBSFIX 载荷本体（归 OBSFIX 票链）；MANIFEST 节号（开工当轮现读落号＝机械）。

（票体完）

## rev-1（append·转正前随修笔·2026-12-14·正文不回改）

- 票前复核判词＝红0黄1绿放行（判词件 .collab/audits/票前复核-OPS-1214-NEEDLE.md 候转正笔带）；候裁 0 枚无需呈拍沿册。
- **Y1 随修＝V0 主判据窗滚更（fail-closed 方向不变＝误停不误放）**＝原判据「git log --oneline ANCHOR^..ANCHOR 段内找施工笔字样」窗过窄＝ANCHOR 恰落收口登记笔时假报警停手（CONSUME 先例直证＝施工笔 b04600a 与收口笔 4b2c1a1 间隔三枚他笔）。滚更主判据＝**宽窗回溯现跑形制**：
      git log --oneline -12 <开工 ANCHOR>
      段内找首尾〔TK-UNIGW-OBSFIX-20261214-1〕施工笔字样＝命中即过＝零命中＝停手呈报不合链
      ＝回溯窗具名 **N=12**（覆盖 OBSFIX 施工→节点4 验收→收口登记全段＋ interleaved 运维/落账笔余量＝CONSUME 间隔三枚型的四倍覆盖）；第二句并列判据（OBSFIX 收口登记命名件在盘对拍）**保留不变**。
- **O1 勘正一行**＝票面 :28 S-1「单行性＝V4 numstat 1/1 坐实」编号误标→**勘正 V3**（V3＝numstat 单行性臂；V4＝禁动面 diff 空臂）。
- **O2 勘正一行**＝票面 :32 S-2.3「③-7／③-7 编码守卫零触」字样重出→**「④-7／③-7」**（selftest_proxy 两编码守卫 rec 实名＝④-7 KEYSYM 族＋③-7 keydist 六面族＝现读 :2687/:3180 段标对钉）。
- **O3 登记一行判定不变**＝编号自查命中面漂移＝OBSFIX-ADJ 入账致 DECISIONS NEEDLE 命中 3→5 行＝全沿册点名行＝零票面在前判定不变＝开工 ANCHOR 覆写条款覆盖。
- **O4 登记归位一行**＝V0 第二句（收口登记命名件在盘对拍）人检面＝开工回执具名读数＋节点4 独立验收复跑消费＝两处在场即闭。
- QA 直证两枚入案＝①闸现跑呈不在场＝排刀前置未满足自洽（OBSFIX 施工笔未合链＝V0 现跑应停手＝闸在岗直证）；②滚更目标与现断言逐位自洽＋全册带引号 rev17y 钉恰两枚（:2674/:3224）＝随钉面闭集恰覆盖零漏钉。

## rev-2（append·节点5 租约签注笔登记·2026-12-14·正文不回改）

- **签注已出＝lease-issuer.py 实例化笔在岗**（架构席 countersign 唯一生产权履行·leases.jsonl 只经该件生产禁手写补录沿册）。
- 租约现势末行读数（.collab/ledger/leases.jsonl 现跑 tail 直证·gitignore 域不入 commit 沿册）：
      ts＝2026-12-14T04:11:21Z／ticket_id＝OPS-1214-NEEDLE／seat_id＝engineer
      path_globs＝["gateway/collector_proxy.py", "tests/**", "CHANGELOG.md", "MANIFEST.md"]
      lease hash＝efb0b4e8285805f94bfd6ae0165e7d73c42433fa8a55d90bd934fd82de64aebd
      countersign＝architect:d9e6277ce46b2d72（§五 呈报含后缀值＝对钉✓）
- **path_globs 实例化形制随修登记（沿 OBSFIX rev-2 同款处置）**＝票面 §五 exact 四枚中 tests/selftest_proxy.py 单枚再触 engineer 写域行拒签（写域子集校验 REJECT exit 2 首跑试针直证＝该面写域行＝tests/** 通配行）＝实例化沿二十一票先例形制 tests/**＝票面 exact 语义由 **V2 验收臂（diff 恰四枚 exact）承束**＝B5 写侧仍逐票校「路径∉当票租约」＝弱化零。
- **交集闸处置登记（本席显式互斥签注＝可审面随笔入账）**＝签发首跑 REJECT＝冲突两目＝tests/** 与在飞 OBSFIX 租约目交集＋seat engineer 同席并存（在飞分母 1 笔＝OBSFIX 未收口）＝经 --allow-overlap 显式互斥签注放行（豁免归签注席＝本席裁量理由＝两票排程互斥白纸在册＝V0 闸束开工必晚于 OBSFIX 施工笔合链＝两施工窗机械不同时开＝租约并存面 harmless）＝overlap_waiver 签注串＋overlap_waiver_detail 冲突对明细（TK-UNIGW-OBSFIX-20261214-1×tests/**＋SEAT 对）已随笔入本账可审。
- **排程注记一行**＝本租约施工窗**开工受票面 V0 闸束**＝OBSFIX 施工笔未合链前不得开工（宽窗回溯 N=12 主判据＋收口登记命名件并列判据＝rev-1 形制）；**签注窗不受此束**（签注≠开工＝本笔合规）。
- deny 面对表一行＝派工「deny 面含 observability_container」要求与 §五 呈报行（:62 已含 gateway/observability_container.py＝开票时即在册）对位吻合＝OBSFIX 载荷互斥白纸在位＝V4 禁动面臂内含＝零补写。
- 签注轮 ANCHOR＝e5d349e（转正笔＝链顶现读）；票面 blob 39675041 对钉✓；施工席＝engineer 新实例（待主理派发）。

# EXT-QUALIFICATION-20261206 · GPUFIT 事件链挂账三条研究定性（专家席 expert-review）

> 定性面＝Q-01／Q-02／Q-03 逐条：现象→机制文件对钉（blob 四十位＋行数＋行号，专家席当轮现读）→归属判定（a WorkBuddy 平台层／b 百工软件团队专家团机制层／c 本项目实践面）→b 项附机制修订建议。队列登记面＝.collab/drafts/EXT-FEEDBACK-QUEUE.md（blob 36c4a1e89023818f7dac970bed42e080af696e09／33 行）。机制文件读源自装配面 `C:\Users\AI-Space002\.workbuddy\plugins\marketplaces\my-experts\plugins\baigong-software-team\`（本仓无副本＝单侧值如实申明）。

## 当轮现跑钉值总表（机制侧）

| 件 | blob（四十位） | 行数 |
|---|---|---|
| skills/sop/references/architecture-v2.9-copy.md | 9a648030d9042cfd04926a666c8c97767b441bbc | 176 |
| skills/software-orchestration/references/judgment-form-spec.md | 45e4ef3dabc296ed86627ac67f088669a944d0e0 | 48 |
| skills/software-orchestration/references/handoff-discipline.md | 447ec5f658870034c07ceb4a74ca67a2365e1773 | 79 |
| skills/software-orchestration/references/standard-sop.md | 83f885ddce36d91e0d9f4107c4753dd641503abb | 130 |
| skills/software-orchestration/references/bugfix-path.md | 75c292fa795064e1cb3498bfeba729f1c548a7ab | 22 |
| skills/sop/scripts/intake-register.py | bbe79a8f161637f20ab6fdbc5fb27a35aecc0897 | 119 |
| agents/software-team-lead.md | d861ac2c27e658eacb4710391745179a5a5b5b10 | 98 |
| agents/software-team-qa.md | 489812e0b18b3c8e4c131412e748abf1f96028ce | 56 |
| config/ticket-authors.json | 5f0bb6c4e508e5e1037f97d507fcd556484873ba | 25 |

## Q-01｜QA 票面验收缺「真机渲染取证」闸

**现象**：OPS-1206-GPUOVERFLOW（blob d49a3ddaf3a6b3d76766197f3e7c6b0631e2aa60／158 行）六节点全签、机械判据全绿后完结，用户真机截图证实溢出未修（根因误判：真根因＝flex min-width:0 压缩右列，非字号）。

**机制对钉（现读）**：
1. 全装配面包（agents／skills／config 全域）字面检索「真机｜截图｜headless｜浏览器｜渲染取证｜实机」＝**命中 0**（当轮现跑 `grep -rniE ... agents skills config | wc -l` → 0）——机制层 QA 判据规范对「视觉／布局／渲染结果」类断言零取证工件条款。
2. QA 独立验收制骨架＝judgment-form-spec（blob 45e4ef3dabc296ed86627ac67f088669a944d0e0／48 行）:16「独立真跑逐判据三态表节」——只要求「真跑」，跑在哪一层（进程内 selftest vs 浏览器渲染面）无条款。
3. 唯一同族先例＝该卷 :44-48「设计验收账节（独立验收制条件增目）」：条件闸＝写集含设计类资产面才触发，触发面闭集＝avatars／sop 判据三枚等五类——不含「票内验收断言含渲染结果」这一触发形制＝结构可参照、射程不覆盖。
4. 票面侧：GPUOVERFLOW 票 :114 ③-9 自标「非机械判据（如实申明·不入机械闸）……人类核验＝发布收口环节」；:138 A-3 自标「该算式＝E-估算级……真机人类核验③-9 兜此估」——票把视觉裁定押在无强制工件的人类核验上，此处置**不违现行机制**（机制本就只要求机械全绿），缺口在机制本体而非票面违纪。

**归属判定**：**主归属＝b（专家团机制层）**。判据＝缺口定位在机制判据规范本体（真跑层面无渲染面条款、条件增目射程不覆盖），非平台运行时行为（a 不适用：本条与席位生命周期／网络闸等无关）、非主理违纪（c 辅：c 面反而率先自救——DIRECTFIX 起真机两视口截图入必交闸）。**证据充分度＝充分**（零命中读数＋两卷行号成对在册）。

**机制修订建议（供领办域拍板）**：judgment-form-spec 独立验收制骨架增设「渲染取证工件节」条件闸——凡被验票 §三 验收断言含视觉／布局／渲染结果类字面（溢出／对齐／落框／换行等触发词闭集），QA 独立验收判词必带浏览器 DOM 几何读数＋截图工件节（缺工件＝该枚判据判红），形制参照设计验收账节条件闸行；「机械锁绿≠验收绿」入 software-team-qa.md 席位纪律行；估算级预算数字不得作数值裁定唯一依据（沿 root-cause-discipline 现势面值必现跑口径延至渲染面）。

## Q-02｜用户审计指出的缺陷被自动升级成票链（无「审计直修」快捷通道成文判据）

**现象**：用户戳破二次回流缺陷（INTK-0075）后，主理按惯例排产品席 PRD→架构席起草，两连戳后才改道工程直修（DEC-HOST-20261206-GPUFIT-DIRECTFIX）。

**机制对钉（现读）**：
1. 轻量通道现状：BugFix 快捷路径已退役——bugfix-path.md（blob 75c292fa795064e1cb3498bfeba729f1c548a7ab／22 行）:5 退役声明＋architecture-v2.9-copy.md（blob 9a648030d9042cfd04926a666c8c97767b441bbc／176 行）:172 §20.1⑦「快速模式/BugFix 两档……→维护票为唯一合法轻量形态」。
2. 维护票仍走链：architecture :147 §17 词条「维护票——节点 1–3 合并为轻签点（产品＋架构合签）、节点 4–6 全保」＋:53 表2-3 维护行＋:55 轻签点表注＝最轻合法形态仍含产品＋架构合签与节点 4-6 全签；ticket-authors.json（blob 5f0bb6c4e508e5e1037f97d507fcd556484873ba／25 行）:12「维护票→架构席修」＝起草修订权也在架构席。
3. intake 路由现状：software-team-lead.md（blob d861ac2c27e658eacb4710391745179a5a5b5b10／98 行）:56-64 六类×五通道对偶映射表——「不建票」终态仅「询问」一类（:62）；审查审计类缺省通道＝施工票（缺陷票）／C1（:61）＝仍入票链。intake-register.py（blob bbe79a8f161637f20ab6fdbc5fb27a35aecc0897／119 行）:23 六类誊录闭集无「审计缺陷直修」型。
4. 机制内「直修」词义现状：handoff-discipline.md（blob 447ec5f658870034c07ceb4a74ca67a2365e1773／79 行）:69-73「执行层核出的数据一致性／口径对位／引用错标类错误（施工票直修）」「执行层错误直修不候拍」——该「直修」＝候裁回流豁免（票内处置口径），**不豁免票与签字链本体**＝机制有直修概念但无「审计直修＝记账＋席位直修＋取证验收、不出票」档位。
5. 本面实证：ledger（blob d39b653a797bbb95dc5a44ce8963581db9fc42b9／75 行）seq 75＝INTK-0075 誊录类＝产品需求（→缺省通道产品票）；改道后直修链＝commit 302cfdfa6d6e6a06dacaf477be76ed6ee1cc0427（面单四枚：monitor.css／tests/selftest_monitor.py／CHANGELOG.md／MANIFEST.md）＋取证 commit 9e49c09ae84c6b6600c7c516c184d3d59beb02eb＋工作记录 .collab/drafts/GPUFIT-DIRECTFIX-RECORD-20261206.md（blob 4633703d15ae15f99bbd3d4642ca842587fcc465／161 行）:117 ③-9 真机两视口判据——直修＋取证验收形制已在实战走通一次（margin 恒 4px 四卡全绿，.collab/evidence/20261206-gpufit-fixed-geometry.json）。

**归属判定**：**主归属＝b（专家团机制层）**。判据＝机制现行轻量下限＝维护票仍含合签＋全签链，「任何工作项＝票＋签字链」为机制默认，无审计直修成文档（对钉 1-4 齐）；c 辅归属存在但轻：主理初排产品 PRD→架构链比机制允许的维护票下限还重，属实践面可再轻，惟机制确无判据拦住「用户戳破缺陷→PRD 链」这一路径。**证据充分度＝充分**。

**机制修订建议**：lead 卡 intake 路由表增设「审计直修双轨」档——成文判据＝（用户或 QA 审计指出的缺陷）∧（真根因已由取证钉死或零设计裁定面）∧（零契约变更）⇒ 记账 intake＋对应席位直修＋取证验收（真机／运行时工件必交），不出票不走签字链；票链仅保留给需设计裁定／跨面协调／契约变更的工作；誊录闭集同步补「用户戳破缺陷＝审查审计类（非产品需求类）」分流判据（消 Q-03 副归属灰区）。与已投递 EXT-2026-12-06-TCB微档减签链-v1（.collab/drafts/EXT-TICKET-20261206-TCB-MICRO-LANE.md，blob 1eb5e0beaa7a011abc1a535d037d134436f6f242／89 行）同族，领办域可并案。

## Q-03｜主理未正确区分「架构层问题 vs 施工层问题」（层位误判）

**现象**：真根因已由主理真机取证钉死（flex min-width:0，无设计裁定面）的纯施工层缺陷，初排「产品席 PRD→架构席起草」。

**机制对钉（现读）**：
1. lead 卡 :56-64 路由表已给审查审计类「施工票（缺陷票）」落点（见 Q-02 对钉 3）——若 INTK-0075 按「审查审计」类誊录，缺省即缺陷票，不经产品票＋架构 PRD；实登类＝产品需求（ledger seq 75）＝六类誊录无「用户戳破缺陷」归类判据＝机制灰区（副）。
2. architecture :61 呈拍准入条款「技术论证可分胜负者归原席论证直裁，不得立为候裁或呈拍」＋lead 卡 :90 纪律行「技术判断类、无锚候裁点一律退回原席」——机制精神支持用户裁定方向，但该条款辖候裁／呈拍面，不辖「派席排产时是否需要架构席」＝无成文分层判据（副）。
3. standard-sop.md（blob 83f885ddce36d91e0d9f4107c4753dd641503abb／130 行）:78-88 分档与审法口径＝票内容量分档（微档／标准档／全量档），非席位层位判据；architecture :147 维护票词条与表2-3 维护行亦未含「无设计裁定面＝架构席零参与」判据。
4. 反证（机制可达的更轻路径本面已在先例用过）：GPUOVERFLOW 票 :150「产品闸状态＝缺陷修复类输入，产品闸不适用……沿 GPUDEDUP 缺陷维护票先例不开产品规格件」——同族缺陷上一票已不开产品件，本链却回到 PRD→架构＝主理未按先例从轻＝实践面纪律波动。

**归属判定**：**主归属＝c（本项目实践面／主理排产纪律）**。判据＝机制已有可达的轻落点（审查审计→缺陷票路由 :61＋「归原席直裁」精神 :61＋本面先例），主理未用＝c 成立；机制副敞口＝六类誊录分流判据缺失与「架构席必要性」成文判据缺席（b 辅），该副敞口修复面已并入 Q-02 修订建议（誊录分流判据），不单列工单。**证据充分度＝充分**（路由表原文＋ledger 类值＋先例行号三面成对）。

**处置**：本条主归属 c＝不进工单，按队列纪律移入攒批面（登记面写权归主理，本席仅在此登记处置结论供主理移笔）。本面自救口径已在册：DEC-HOST-20261206-GPUFIT-DIRECTFIX（.collab/decisions/DECISIONS.md，blob 4bc323dd25cc3cd249dc9f1e09ec724e887adc29／8 行）:5「用户审计/戳破的缺陷＝记账＋直修双轨，不自动升级成票链」。

## 汇总（逐条一行）

- Q-01＝**b 主**（机制 QA 判据规范零渲染取证条款：全包零命中＋两卷行号成对）；c 辅（本面自救已先行）。
- Q-02＝**b 主**（BugFix 档退役后最轻仍＝维护票全签链：五面对钉无审计直修档）；c 辅轻（初排比机制下限还重）。
- Q-03＝**c 主**（机制已有轻落点与先例，主理未用）；b 辅（誊录分流判据缺失，修复并入 Q-02）。
- 三条均**不涉 (a) WorkBuddy 平台层**：本链未出现席位生命周期、团队名册、网络权限闸等平台运行时行为缺陷（现读事件链无此类工件）。

—— expert-review · 2026-12-06 · 机制钉值＝当轮现跑 git hash-object／wc -l · 开端 HEAD 11c90eb

---

# qa-2 席追加段（本席续写 · 补 Q-04 定性＋前三节钉值复核 · 续写路由本身入复盘＝见 RETRO-20261206-GPUFIT.md 件头）

> 路由申明：本面「复盘/定性」无 SOP 条款在册——qa-2 当轮再跑五席 agents／*.md grep「复盘｜retro」＝0 命中；前段 expert-review 通用席产出（上 69 行·未提交态＝git status 现读 ??）保留不删＝不断链；本段由 QA 席执笔＝现有席位中最贴近「审计结论」既有职权的通道，校验归用户人类闸。

## 复核读数（qa-2 当轮现跑 git hash-object／wc -l·与前三节钉值总表逐枚对拍）

机制侧九枚全部一致零漂移：architecture-v2.9-copy.md 9a648030d9042cfd04926a666c8c97767b441bbc／176 行；judgment-form-spec.md 45e4ef3dabc296ed86627ac67f088669a944d0e0／48 行；handoff-discipline.md 447ec5f658870034c07ceb4a74ca67a2365e1773／79 行；standard-sop.md 83f885ddce36d91e0d9f4107c4753dd641503abb／130 行；bugfix-path.md 75c292fa795064e1cb3498bfeba729f1c548a7ab／22 行；intake-register.py bbe79a8f161637f20ab6fdbc5fb27a35aecc0897／119 行；software-team-lead.md d861ac2c27e658eacb4710391745179a5a5b5b10／98 行；software-team-qa.md 489812e0b18b3c8e4c131412e748abf1f96028ce／56 行；config／ticket-authors.json 5f0bb6c4e508e5e1037f97d507fcd556484873ba／25 行。本面关键件同步对拍：GPUOVERFLOW 票 d49a3ddaf3a6b3d76766197f3e7c6b0631e2aa60／158 行（其 :114 ③-9「非机械判据（如实申明·不入机械闸）」与 :138 A-3「E-估算级」两处现读行号在位）；ledger d39b653a797bbb95dc5a44ce8963581db9fc42b9／75 行（seq 75 誊录类＝产品需求现读）；DECISIONS.md 4bc323dd25cc3cd249dc9f1e09ec724e887adc29／8 行（:5 审计直修双轨现读）＝前三节引文零漂移，采信。

## Q-04｜「复盘」无 SOP 条款：无执笔席位、无校验

**现象**：用户要求「对整个开发过程的过程件全面整理归纳」时，主理将 expert-review 起为 general-purpose 通用席＝无任何席位规范承载，用户强制中断（队列 Q-04 段现读）；该错误路由的唯一盘上产物＝本文件前 69 行（未提交态）。

**机制对钉（qa-2 当轮现读）**：
1. 五席 agents／*.md grep「复盘｜retro」＝**0 命中**（本席再跑读数＝0）；机制包 agents／skills／config 全包 18 命中逐条验均为别义（standard-sop.md:80 旧文档名引用；dev-discipline.md:34 sources／闭集归档禁令；workbuddy-runtime.md:231 外部来源引用；ticket-template.md:125 红旗族复盘报告引用；judgment-form-spec.md:3 同；check-pointer-closure.py:60／check-staged-declaration.py:14 扫描面定义；deep-research 两处＝证据类别词；其余七处＝external-advisor-collab 卷）——**无「复盘由谁执笔、经谁校验」的过程条款**。
2. 新增对钉＝机制已有复盘产出的**消费面**而无生产面：external-advisor-collab references／20-rounds.md（blob bdaabb528966b3fbb12ee0480d7e344b23b2e92f／75 行）:7 ⟦议题唯一来源＝验证中实际发现的问题（凭复盘出处）⟧＋30-discipline.md（blob 34e7e8faebbce95da9cf7c03222542d389753ef9／61 行）:49-50 同款＝「复盘问题清单」已是议题包边界输入锚，而复盘本体的执笔席位／形制／落位／校验零条款＝消费面先行、生产面真空＝机制本体缺陷实锤（非仅「缺席」，是「用了产出没定产地」）。
3. 过程件归档法在册而生产法缺席：architecture-v2.9-copy.md（9a648030d9042cfd04926a666c8c97767b441bbc／176 行）:147 词条串含「过程件」「治理面纯度款（P-Ⅲ）」＝过程记录唯一合法居所＝账本＋.collab／治理域——复盘属过程件有归档条款、无产生条款。

**归属判定**：**主归属＝b（专家团机制层）**。判据＝机制消费复盘输出（对钉 2）却不定义产生面，本次错误路由（通用席）即该真空的直接产物；**c 辅**＝无机制可依时主理自起通用席＝实践面即兴处置，与 Q-03 同族，修复面并入 Q-02 誊录分流建议不单列。**证据不足处如实登记**：「用户强制中断」过程本身无本仓独立盘上工件，凭队列 Q-04 段主理现跑 grep 取证文字入册＝机制真空面证据充分，中断过程面证据＝登记文字级。

**机制修订建议（供领办域拍板）**：standard-sop／software-orchestration 技法域增设「复盘工序条款」——①触发闭集（用户指令要求 ∨ 事件链挂账计数达阈 ∨ P0／P1 回流收口后）；②执笔席位具名＝QA 席（最贴近审计结论职权）或主理人程序，二选一写死；③校验＝决策者人类闸（归表2-3 签字矩阵）；④产出形制＝时间线＋分层归位＋逐条证据锚，叙事克制设行数界；⑤落位＝.collab／治理域（P-Ⅲ 沿册）；⑥与 external-advisor-collab 议题来源条款互指＝复盘产出即可被议题包边界直接消费。

## 汇总（qa-2 补行·与前三条汇总行并列）

- Q-04＝**b 主**（复盘消费面在册·生产面零条款：agents 0 命中＋advisor-collab 议题来源条款＋P-Ⅲ 只辖归档）；c 辅（通用席即兴）。
- 前三条结论维持（复核零漂移）；其「三条均不涉 (a)」限 Q-01..Q-03 条目成立；事件链内**另含**平台层现象＝宿主网络权限闸阻断席位 ③-9 自证取证（return 件 :11／:80 拒绝原文在盘＝a 类工件）＋席位并发工作物互扰（return :74 六枚探针＋PORTPREFLIGHT 验收件抢端口照登）；「席位生命周期／重启丢名册」＝本仓无盘上工件＝**证据不足**，凭主理消息面登记——分层覆盖见 RETRO-20261206-GPUFIT.md 二层节。
- 工单面处置结论：Q-01／Q-02／Q-04＝入 .collab／drafts／EXT-TICKET-20261206-AUDIT-DIRECTFIX.md（R-1／R-2／R-3 并单）；Q-03＝主归属 c 不入工单、按队列纪律移攒批面（队列写权归主理，本席只在此登记处置结论供主理移笔）。

—— qa-2 · 2026-12-06 · 追加段钉值＝当轮现跑 · 开端 HEAD 11c90eb · 队列现工作副本 blob 87bd7f21aa818baf3f5c78904bef85571f1f7484／39 行

## qa-2 追加段补记（19:4x·二次活证并入 Q-01·前段 Q-01 本体不回改＝append-only）

- Q-01 二次活证入册：GPUFIT 直修机械面全绿＋两视口几何读数（margin 恒 4px·fixed-geometry 7b2969be…47 行）闭合后，用户人类目检仍戳破两枚版式语义缺陷（右列字号 22px≠左列 30.8px 档＝GPUOVERFLOW A-3 估算级钳制遗留；「显存」冗余标签＝GPUSPLIT 照搬速度卡骨架），已按审计直修轨派工程师席处理＝队列现工作副本 blob 7b8066efcd5e7fe693a85aa5ab2c9323e71cf44a／41 行 :19 在册。
- Q-01 归属强化＝仍 b 主且缺口加深一层：首轮活证证明「机械锁缺渲染取证工件」；二次活证证明**即便补上几何读数锁，版式语义类断言（字号档位跨列一致／冗余占位）仍出机械锁射程，而承接它的人类核验环节本身无成文物件形制**（无样张标准、无截图对比工件、核验结果不物件不留账）＝机制缺口＝机械臂与人类臂双缺工件化，单补机械臂不够。
- 对应工单修订＝EXT-TICKET-20261206-AUDIT-DIRECTFIX.md rev-1 追加段（R-1 扩两臂＝渲染取证工件节＋人类核验工件形制），正文不回改。
- 队列随登：Q-05（「结构相似」被实现扩大解释）已由主理直登攒批面＝判归 c 本项目面，不入工单＝本席复核该判定成立（判据＝派工边界条款缺失属排产实践面，非机制档位缺陷）；队列两态成对＝87bd7f21…／39 行 ‖ 7b8066ef…／41 行。

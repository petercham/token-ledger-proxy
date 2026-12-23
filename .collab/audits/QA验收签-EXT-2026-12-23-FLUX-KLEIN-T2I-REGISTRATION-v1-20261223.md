# QA验收签 · EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1（2026-12-23）

审票席＝QA（ext-ticket-qa）·只读审票，未改工单正文、未投递、未 commit。审件＝.collab／decisions／EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md（86 行，git status 现取为未跟踪 ??）。规范真源＝skills／sop／references／external-ticket-spec.md；机检闸＝skills／sop／scripts／check-ext-ticket.py；人话体例＝software-orchestration／references／dev-discipline.md §十四目 3。

## 闸复跑读数（独立复跑，非抄主理人口述）

命令（缩进段）：
python /c/Users/AI-Space002/.workbuddy/plugins/marketplaces/my-experts/plugins/baigong-software-experts/skills/sop/scripts/check-ext-ticket.py --root /c/Work/Projects/token-ledger-proxy --target .collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md

原样输出：
.collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md:1: BLOCK EXT-A1 八字段节题计数非恰 8（实 0 枚）
.collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md:9: BLOCK EXT-B1 钉值未成对（四十位同行无行数）
.collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md:33: BLOCK EXT-B1 钉值未成对（四十位同行无行数）
.collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md:78: BLOCK EXT-B1 钉值未成对（四十位同行无行数）
check-ext-ticket: BLOCK 4／WATCH 0 exit 1

读数与主理人预告一致（BLOCK 4，EXT-A1 实 0、EXT-B1 第 9／33／78 行）。闸判臂根因已核（check-ext-ticket.py 行 30）：节题锚正则要求行首「字段一：」至「字段八：」形制；工单现用「## 一、编号族」至「## 八、状态面闭集与回流挂钩」叙述节题，语义八字段齐备但机检计数 0。EXT-B1 判臂（行 114-121）：四十位所在行须同行含行数界。

## 六审项逐项判词

1. 机检闸复跑：BLOCK（exit 1，BLOCK 4／WATCH 0，见上）。与主理人口述逐条吻合，独立确认。
2. 八字段实占：WATCH（内容面 PASS，节题形制 BLOCK）。逐字段内容在场且非空：字段一 行 3-5、字段二 行 7-11、字段三 行 13-19（效力域五行齐备：行一 行 15、行二 行 16、行三 行 17、行四 行 18、行五 行 19）、字段四 行 21-29、字段五 行 31-48、字段六 行 50-70、字段七 行 72-78、字段八 行 80-86。唯节题未用「字段X：」锚形制，机检实占计数 0，故审项 2 不得判 PASS，须随 EXT-A1 修复后复跑转绿。
3. 钉值成对讲法：PASS（抽查 2 处对拍无误）。只读现取：
   - RoundAbout 仓 models.yaml：git ls-files -s 现取 tracked blob 0037ed6d6e1fd3d635e93d6983362b447f5077d4（工单行 38 同值）／wc -l 796 行（同值）；git hash-object 现取工作树现势 d23b05379b6a35ebaeea308c759a80835760c34d（工单行 38 同值）。pipeline.py tracked blob 02488ba9676166d8151a876c14d1e0e833d7b754（工单行 36 同值）。
   - 本仓 gateway／plugins／comfy_split／comfy_gateway.py：git ls-files -s 现取 tracked blob 59c61fedc980fdfc6561fa279e89ebf9d5a6dfed（工单行 45 同值）／wc -l 7240 行（同值）。
   - 字段五／六 blob 四十位＋行数成对讲法总体达标（行 36-48、52-68）；两仓成对（tracked blob vs 工作树现势）讲法在行 38、45-48 等处在册。WATCH 两处：行 44「本仓 HEAD＝27f24a1」为七位短式且未与其四十位全式成对（规范 §二 字段五短式仅在成对处可用）；行 9／33／78 HEAD 四十位未以 commit＋面单成对（见 BLOCK B2-B4）。
4. 人话合法性：PASS（rev-2 三补目成立）。自包含闭合：字段四 R-1／R-2 的销账要求（无 references 段、bindings 完整、零参考加载节点、派生基线、parity 检查）＋字段七销账动作与响应面全部收录正文，接件方不打开附件即可处置；乙面事实（行 29 的 403 拒放、手工切图代价）与甲面诉求（行 11、25、27）分层并呈，乙面明示不要求领办域改 C 侧面；正题未被背景淹没（依据链居字段六，未倒置诉求）。人话：T2I 首次出现即展开「纯文生图（T2I）」（行 25），references／bindings 均有行内释义，未见未解释黑话。
5. 诉求体闭集四型：PASS。行 23 标型「动作诉求」且与规范 §二 字段四闭集同名；R-1／R-2 逐项编号、逐项可独立销账（行 5 并单口径＋行 25／27 分述）；字段七响应面写明领办域内销账动作（行 74），时效为具名窗口「下一收口拍／汇链窗」（行 78），无「尽快」类不可判值（行 78 的「尽快」字面仅出现在「不用」否定语境，属元表述，记 WATCH 建议删字面以免误扫）。
6. 状态面：PASS。行 86 状态行只置「已登记（2026-12-23 成文＋登记＋呈递主理人）」；行 82 明示本席禁回注「已投递／已消费」，未越权。

## BLOCK 清单（每条给修复指向：改哪行、改成什么形制）

- B1（EXT-A1，行 3、7、13、21、31、50、72、80）：八节节题改用机检锚形制「## 字段一：编号族」「## 字段二：领办域具名」「## 字段三：效力域声明五行」「## 字段四：诉求体」「## 字段五：钉值取证面」「## 字段六：依据链」「## 字段七：响应面与时效」「## 字段八：状态面闭集与回流挂钩」（行首可带 ##，锚正则兼容；正文不动）。改毕复跑闸，节题计数须恰 8。
- B2（EXT-B1，行 9）：HEAD 四十位 291af8bfb3a9fbc904512d7c13117f0ac33e3e05 同行补成对面单：追加「（HEAD 面单＝RoundAbout 仓当轮收口形态，行数锚＝gateway／pipeline.py 1315 行）」或以四十位＋面单（日期＋收口形态）成对并带同行行数界，满足字段五 commit＋面单成对且过闸同行行数判臂。
- B3（EXT-B1，行 33）：同 B2 法处理「B 侧 HEAD＝291af8bfb3a9fbc904512d7c13117f0ac33e3e05」——同行补面单具名＋行数界（如 pipeline.py 1315 行锚）。
- B4（EXT-B1，行 78）：同 B2 法处理参照 HEAD 四十位——同行补面单具名＋行数界；并建议删去「不用『尽快』类」中「尽快」字面，改「无固定日期承诺，不用不可判时效值」。

WATCH（非 BLOCK，整改时顺手）：行 44 七位短式 HEAD 27f24a1 补四十位全式成对或删短式；字段五行 33「短式八位仅在与其四十位全式成对出现处使用」声明与行 44 现状自洽性一并核。

## 总判

整改后复审（不可投递）。语义面八字段内容、效力域五行、诉求闭集、状态面、人话自包含均达标；形制面 BLOCK 4（EXT-A1 节题形制 1 枚＋EXT-B1 HEAD 钉值未成对 3 枚）未清，闸 exit 1。起草侧按 B1-B4 修复后由 QA 复跑闸 exit 0 再签；修复只动节题行与三行 HEAD 同行补面单，禁止回改正文论断。

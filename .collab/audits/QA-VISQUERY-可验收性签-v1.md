# QA 可验收性签 · 节点1 · TK-DEF-VISQUERY-20261219-1（查询面终态可见性缺口缺陷票·rev-2 修票面·三签合一窗之一）· 2026-12-19

- 票 ID＝`TK-DEF-VISQUERY-20261219-1`｜票型＝缺陷（可见性面修复票·单刀）｜节点＝节点1「QA可验收性签」｜签种＝三签合一窗之一（节点2/3 两枚预签＝另两文件）｜日期＝2026-12-19｜席位＝QA 白纸实例（qa-visquery-signs·本窗单实例·未见同席第二并发实例）
- 形制先例＝`.collab/audits/QA-DITOUT-可验收性签-20261219.md`（自哈希现算 `ee38585b…`）／质量属性审计签＝`7b7804af…`／充分性签＝`8c28935b…`（本窗现算＝三签沿其形制，按主理题面文件名落 `-v1`）
- 本窗重点（题面点名）＝**rev-2 对票前复核两枚黄牌的消解复核**：修票①裁 b 案（读侧纯函数 `_named_close_stub`＝`_lane_worker` 不入写域＝整函数钉保住）＋修票②裁 c 案（闭集降两枚＋legs 单字段派生律＋两裁互锁八枚 append/八处 `_wait` 现读直证）＝消解核实＋G-V1~V8 逐格可机械判定性落签
- 引用件 sha256 指针（本窗现算）：
  - 票面件（rev-2 现盘）＝`d67aa5a836d8da37…`（＝指派面值 `d67aa5a8` 恒等✓＝rev-2 修票笔已入链）
  - 票前复核判词（`.collab/audits/QA-PRETICKET-TK-DEF-VISQUERY-20261219.md`）＝`1e2cbbc758b296f3…`（＝登记面值恒等✓＝可放行绿5黄1红0观察5＝链笔 `f73e85a` 在岗）
  - 缺陷画像真源（勘查取证件）＝`c9d75f9f…` 复算恒等✓（票面 §缺陷画像真源钉值咬合）
  - 对外契约件 API-DOC v5＝在册钉自哈希 `69ec54714a…` 按书内自哈希约定（sha256(自哈希行之前全文)＝书尾 line548 白纸口径）**复算恒等✓**；§2.3 line147-148「未知 pid／已易失 pid 同样返回 `{}` 与执行窗内读数不可分辨」白纸现读在场✓
  - 判词读数件（`.scratch/QA-VISQUERY-PREV/visquery-prev-replay.json`）在册键组现读在场（`function_body_sha256_8_ANCHOR_bafd29a`／`crosscheck_pins`／`blob_pins`／`draft_selfhash8_rev1`／`apidoc_v5_selfhash_no_selfline8`）＝本窗哈希对拍引用之
- 开窗锚＝HEAD `9eb0263`（rev-2 修票笔入链笔）·ANCHOR＝`bafd29a`（票面值咬合）·链＝`8dcef0b`（开票 `2864bed8`）→`f68c73c`（转正 `bd4096d9`）→`f73e85a`（判词 `1e2cbbc7`）→`9eb0263`（rev-2 `d67aa5a8`）
- `git diff --name-only bafd29a..HEAD` 现算＝**恰两枚治理件**（票 draft＋票前复核判词）＝代码/测试四件 ANCHOR..HEAD **零漂**直证
- 四件 blob ANCHOR/HEAD 双跑现算＝`adf1c61f8c132da0…`（comfy_gateway）／`cc5d7fd4cadefadc…`（selftest_termdom_rename）／`329704046144e765…`（selftest_comfy_split_parity）／`6a297574747fe874…`（split_rules＝G-V7 禁动钉）＝与票面 §② 现钉逐枚恒等✓
- 租约在场＝`.collab/ledger/leases.jsonl`（盘上未跟踪面）现读 grep VISQUERY＝**末行一枚在岗**（ts `2026-12-18T22:54:09Z`＝rev-2 入链笔 `9eb0263`（06:53:37+0800）之后一分钟内瞬时＝租约实例化随修票笔落账·hash `6b25e6da`·countersign `architect:d67aa5a8`＝**会签指 rev-2 现面**✓（＝票面 rev-2 修票核注「path_globs/deny_globs 文件面零变＝本段对等不变维持原样候签注」由该 countersign 兑现＝租约签注已在岗）＝票前复核窗「零命中＝未实例化」状态已迁移＝三签在已实例化租约面上出＝沿册正常对位；`tests/**` 单 glob 收两测试件＋`.scratch` glob 不在实例段＝与 DITOUT/REFLATENT 先例实例形制同款＝沿判词 O-3 句式观察沿册不碍判）
- 工作树如实呈＝`git status --short` 现跑＝tracked 零脏、未跟踪 `nul` 一枚＝判词 O-5 原样仍在＝归主理处置沿册
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全仓无该表装载实例＝Glob `claim-register*.md` 现跑零命中复算）＝投递前对账槽行义务不适用＝如实申报沿前票句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT＋票头行在册）
- 签的性质与读数来源＝票前复核判词（`1e2cbbc7`）在册＝本签引用其八册基线读数不重跑全量（引用不改写律）；本窗义务＝①锚定面零漂现算（上行已跑）②**rev-2 两枚黄牌消解独立复核**（见「黄牌消解复核节」）③G-V1~V8 逐格可机械判定性落签

## 黄牌消解复核节（题面点名·本窗独立现读·不转抄修票笔自述）

**修票①消解核实（裁 b 案）＝无新互斥残留✓**：
- G-V4 钉面闭集现读＝三载体九腿族＋`_run_h3_three_leg`/`_ab_bridge_paths`＋`_submit`/`_wait`/`_metering_close_row`/`_metering_submit_row`/`_lane_worker` 函数体哈希恒等＋**新增 `_named_close_stub` 新钉一枚（ANCHOR 不存在＝施工轮现算自钉沿 O-4）**；
- §②-1 缺省写面现读＝`h_history`／`Job.history_entry()` 或等价 stub 组装／**新增具名纯函数 `_named_close_stub(job)`（读侧）**＝与 G-V4 钉面**交集＝∅**（`history_entry` 不在 G-V4 点名钉列＝写面对象与钉面对象逐枚无重合＝判词缺陷①的「按规格施工后该钉必红」互斥面随挂点移出写域彻底消解＝且 `_lane_worker` 由原「收口与计量挂点零改」升格**整函数恒等钉**＝较原白纸更严）；
- `_named_close_stub` 全文件 grep＝**0 命中**（comfy_gateway.py 现盘）＝「ANCHOR 处不存在」新钉申报成立✓；
- `_lane_worker` 函数体哈希本窗现算（termdom `_body` 两形制双跑）＝**`19ffb017`**＝与 rev-2 票面备用钉、判词备用钉、判词读数件三值**四路跨窗恒等**✓（＝本体钉现势在岗＝施工后该枚须维持此值＝G-V4 直证基线闭合）。

**修票②消解核实（裁 c 案）＝派生律机械落点在场✓**：
- 闭集两枚现读＝`submit_rejected`/`execution_error`（`wait_timeout` 面值作废注记在岗）；派生律＝legs 空⇔`submit_rejected`／非空⇔`execution_error`＝只读 `job.legs` 一字段＝禁读异常文本律零触✓；
- **派生律安全前提独立现读直证（本窗义务＝独立抽验其中两枚 append 锚＝实全量八枚 grep＋两枚全文点读）**：八枚 `job.legs.append`（:1768/:1990/:3133/:3256/:3347/:3423/:3454/:3487）与八处 `_wait(`（:1771/:1993/:3136/:3259/:3350/:3426/:3457/:3488）grep 行号枚举**逐枚全部命中且逐对 append 先于 wait**；全文点读两枚＝full 路 `:3486 _submit→:3487 append→:3488 _wait` 逐字在场＋B 路 `:1767→:1768→:1771` 在场＝**任何 `_wait` 臂败者 legs 必非空**＝派生律在现码下无误判载体＝修票①②两裁互锁成立（臂名纯读侧派生＝except 分支零触＝b 案落得干净）✓；
- 白纸可引面在场＝`Job.legs` 行制注释 :306-312「提交拒/闸拒＝提交前败＝天然不入册（legs 空＝回收零动作）」＋`_post_failure_unload` 挂点注释「legs 空＝提交前败＝零动作」现读逐字✓；`_aux_pick` 无宿主臂（def :1658＋raise :1672-1675）现读在场＝修票②注记②的 :1673 锚吻合✓；
- 语义域三则注记现读在岗（非逐腿归因／legs 空族含提交前任务级 raise 不假称可分／三组实证无一属 `_wait` 超时臂合并零损失）＝V-c 格滚 `execution_error` 同型＝「两枚面值×三格夹具」＝G-V1 格数不变✓。

## 判据清单（G-V1~G-V8 逐格判「可验收/不可验收」）

| 格 | 判 | 依据（本窗现算＋判词引用对位） |
|---|---|---|
| **G-V1 败臂具名终态行格（主判点）** | **可验收** | 落裁后形制＝`h_history` 腿具名 stub 点名在场＋`h_queue`/`h_gateway_status` 既有形制零变直证；夹具＝V-a/V-b/V-c 三格进程内造 Job（`state=error`/`error`/`legs` 三字段夹具可构＝`class Job:` :278＋`JOBS = {}` :326 现读在场）；臂名值域随 rev-2 滚两枚＝V-a 点 `submit_rejected`、V-b/V-c 点 `execution_error` 同型＝字面值点名断言可判；exit 0 判据＋格数不变✓ |
| **G-V2 未知 id 可分辨格** | **可验收** | V-d＝未知 id 读数 ≠ 执行窗内读数逐字段可辨＝两读数进程内可达（`h_history` :4105-4111 现读＝`done.get(pid,{})` 现形制在场＝改造后两臂各一点名）；甲案具名空态键在位一版＝HTTP 200 零变＝断言无悬空面值；甲案子形制两式均可判＝判词 O-3 沿册（歧义经主理呈一笔即可＝不碍判） |
| **G-V3 零 GPU 零活体格** | **可验收** | grep 判据预跑现册＝termdom 册 `urllib`/`OPENER`/`aiohttp.ClientSession` 调用形 **0 命中**（本窗现跑）；进程内调查询面先例在册＝判词格2 现读（`start_runtime`/`handle_request`＋T1a 键闭集钉先例）；本窗实跑两册（termdom 198/0＋parity 55/0）全程零端口零实例零 GPU＝夹具先例实体在场✓ |
| **G-V4 禁动哈希恒等格** | **可验收** | 钉族完备性＝见质量属性审计签（同一现算）；本窗按 termdom `_body` 形制现算七枚＝`_lane_worker 19ffb017`／`_submit 1745c147`／`_wait 73707024`／`_metering_close_row b840c89b`／`_metering_submit_row 4144bf13`／`_ab_bridge_paths 1099936c`／`_run_h3_three_leg ab56ef68`＝**7/7 与在册面值（rev-2 票面＋判词读数件）恒等**；`_named_close_stub` 新钉＝ANCHOR 现算不存在（grep 0）→施工轮现算自钉＝形制定形无歧义；写面↔钉面交集∅（黄牌消解节）＝施工不撞必红格✓ |
| **G-V5 在册三组实证账簿面重放格** | **可验收** | 三锚本窗现读在场：metering 册 :78368-69（tts `24c60a56…` error@2.0s legs[[full,1101]]）／:78370-71（ace_step `8314fd89…` error@6.7s legs[[T,2001]]）／:80410-11（minimax_h3 `cc543a35…` error@0.3s legs[]）逐字段与票面吻合✓（册 96761 行在场）；Job 夹具按 legs 直构＝派生律两枚各落点可点名；读数件落 `.scratch/TK-DEF-VISQUERY-20261219-1/`＝落位在册 |
| **G-V6 零触碰与随滚格** | **可验收** | 基线本窗现跑复算：四件 blob 现值＝票面钉值恒等（ANCHOR..HEAD 零漂）；`git diff bafd29a..HEAD` ⊆ 写域现算＝恰两枚治理件；点名 selftest 族基线引用判词八册全绿读数＋本窗抽跑两册（termdom 198/0＋parity 55/0＝与判词八册现跑值吻合＝解释器口径 anaconda3 基座沿 termdom 册头）；「本票笔在场」判据＝施工后 blob≠`adf1c61f…`＝可判；P0 计数 16 不变＝parity 在册格可判 |
| **G-V7 超集律与零身份外露格** | **可验收** | V-e 既有键零变＝entry 三键（`history_entry` :314-323 现读＝prompt/outputs/status）＋`h_queue` 两键（:4118-4119 现读）＋`h_gateway_status` 既有键＝逐字段 diff 可判；V-f 新字段 grep url/端口字面零命中＝文本腿可判；`split_rules.py` blob 钉 `6a297574…` 本窗恒等✓ |
| **G-V8 话术红线格** | **可验收** | 三禁词 grep 本窗预跑票面＝仅 G-V8 判据定义行自引（禁宣语境）＝0 正面命中✓；口径行四处（三问③/§①-5/J-2 风险行/§④红线行）判词格5 在册沿认；链上工件面 grep＝验收窗复跑可判 |

## 渲染结果类对象核查（席律「机械锁绿≠验收绿」）

本票验收面对象＝查询面出包 JSON 读数（进程内夹具直调）／函数体哈希／blob／grep 文本腿／metering 账簿重放＝**零渲染结果类对象**（无出片／无监视页渲染面＝`/monitor` fetch-frame 通用标量腿渲得出性＝票面前端三闸声明行已白纸「加键＝具名标量字段渲得出＝不另开 G-V8b」随 J-1 乙案落定沿认）＝无需渲染取证工件节＝判据面闭合＝签沿机械格成立。

## 注记（均不改判、不阻签）

1. **`_metering_close_row` 形制敏感微差（沿 O-4 已宣）**＝termdom `_body` 两形制对读该枚异值（含随行顶层注释形制＝`b840c89b`／截注释形制＝`657c8538`）＝判词读数件在册值＝`b840c89b`＝本窗双跑两值如实登；处置＝开工轮 tests 册以**登记入册的单形制为钉值真源**＝「先落者为准后滚者为准」沿册（主理回执口径已宣 O-4＝本注记只指不搬）；
2. **修票②语义边界微边（见质量属性审计签观察 VA-2 同笔）**＝派生律机械输出恒确定＝验收格（夹具直构 Job）不受损＝G-V1/V-c 判定不变；
3. **租约实例段 `.scratch` glob 缺位**＝先例实例形制同款（DITOUT O-3／REFLATENT b31131a4 形制沿册）＝开工轮若 write-guard 拒 `.scratch` 读数件落位＝经主理补登＝不碍判。

## 结论行

**可验收性签＝通过（无条件签·附注记三枚不阻）**＝§③ G-V1~V8 八格逐格判「可机械判定」；rev-2 两枚黄牌消解独立复核成立＝修票①写面↔G-V4 钉面交集∅＋`_lane_worker 19ffb017` 四路跨窗恒等＋`_named_close_stub` ABSENT 直证；修票②派生律安全前提本窗独立现读直证＝八枚 append 全先于 wait（grep 全量＋两枚全文点读）＝无新互斥残留＝判词格2 之黄态随 rev-2 落字收敛为绿态载体；哈希七枚现算 7/7 恒等＋四件 blob 零漂＋G-V3/G-V6 载体在场可跑；三裁＋两修裁落字后验收格无悬空面值（G 编号不重排）。

（QA 可验收性签 · TK-DEF-VISQUERY-20261219-1 节点1 · 完）

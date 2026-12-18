# QA 前置三签（追签）· TK-DEF-CONDENSEG-20261218-1（cond 外拆桥不可存盘 conditioning 形态适用性判定）· 2026-12-18

- 席位＝QA 新鲜实例（qa-condseg-sign）——本席＝节点1~3 三枚白纸签**追签窗**：票前复核件＝qa-prereview 窗产出（另一实例）＝本席不自评复核件本体；节点4 独立验收件＝qa-condseg-n4 窗产出（另一实例）＝本席不重复节点4 验收、只补节点1~3 三签；同席多实例＝本窗单实例（发现本席被开第二并发实例即停手上报·本窗未见）
- 红线遵守＝只写本件一枚；代码域／票面／租约账本／`docs/`／`.archive/`／RoundAbout 真源零写触；不 commit 不 push（随主理收口笔入链·沿主理指令）；全部离线证据＝文件＋代码现读＋离线册复跑＋盘面只读现算＝零 GPU 零活体零 key
- 开窗锚＝HEAD `c032236`（节点4 验收件落链笔＝当 HEAD·现跑 `git log --oneline -1`）·工作树 tracked 零脏（`git status --porcelain` 现跑＝仅未跟踪 `gateway/plugins/.work/` 一枚＝与节点4 验收件 O-2 观察登记同笔＝早于本窗＝本席零触如实呈）
- 起票链现读＝票面态 released（放行登记主理笔 2026-12-18 在册含 S-1/S-2/S-3 钉值）；`.collab/ledger/leases.jsonl` 现读 :61 笔＝CONDENSEG engineer 臂三目（split_rules.py／tests/**／returns-engineer）hash `8ddc9c0551f5cb05…` 在位＝与票头「租约 hash `8ddc9c05…`」吻合；ANCHOR＝`903b5d3`（搬桶放行笔）·施工笔＝`533151a`（ANCHOR..HEAD 链上唯一码面笔）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋在场探针/读数件只读复算＋离线册现跑读数＋判词/锚件哈希对表）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME/CONDENSEG 回执先例句式）

## 〇、现读真值与基线咬合（三签公共证据面·本席现读实算）

### 真源件哈希（sha256 前16）

- 票面件＝`3bb129ac5ce91cda`（与节点4 验收件现值恒等＝放行登记后票面零再漂自证）
- 票前复核件＝`78fff4711d8e5804`（qa-prereview 窗产出＝本席只引用其判定与 S-1/S-2/S-3 须补项、不自评其本体）
- 施工回执件＝`d5fd5cf81e005017`（与节点4 验收件现值恒等）
- 节点4 验收件＝`4e46b83aaf415bba`
- 门面 28 枚快照 `.scratch/BREGSYNC-1217/facade-history-probe.json`＝`e3083a2095e795c2`（与节点4 现值恒等·28 条目现算）
- 起草轮基线 `.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-baseline.json`＝`5384090d2994c2a2`（28 行现算·`cond_now=True` 恰 7 枚·`flip_to_none=True` 恰两枚＝sig `a04f072f6f3585d3`／`eb9af02421d3d180`＝票面 G-C2 钉值逐字吻合）
- 两席读数件在场＝qa-condseg-n4 `.scratch/QA-CONDSEG-N4/gc2-replay-out.json` `62ab50a59079ad63`／`gc3-recipe-recompute-out.json` `350d509029dafa88`；工程侧 `.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-after-fix.json`＋`gc3-recipe-selfheal-out.json` 在场
- 码面＝开工基线 `git show 903b5d3:…split_rules.py` blob `762e5fb6…`＝票 §②-1 现钉恒等；载荷后现值 `git rev-parse HEAD:…split_rules.py`＝`7adcb7c98affdc6f…`＝与 parity P1 滚后新钉逐字恒等＝钉码咬合三方（票面旧钉→开工基线→滚后新钉）
- `comfy_gateway.py` blob（HEAD）＝`e33b9e07a536eee5…`＝REFWIRE 收口在册值＝本票零触直证（票 §状态机注「若见漂移＝非本票笔」＝无漂移）

---

## 签一 · 节点1「QA可验收性签」＝**通过**（票 §③ G-C1~G-C5 五格全部机械可判可复跑·本窗逐格挂命令＋期望读数现跑对表）

| 格 | 判 | 命令＋期望读数＋本窗现跑依据 |
|---|---|---|
| G-C1 判定函数夹具格 | **可判** | 命令＝`python tests/selftest_termdom_rename.py`；期望＝exit 0＋T12a-e 新臂全绿＋T11 逐名绿；现跑＝**73 passed, 0 failed（exit 0）**＝T11a／T11b／T11b2／T11b3／T11c／T11d／T11e／T11f 八枚逐名 PASS（放行笔 S-3 逐名口径＝「七枚」计数面值已随放行钉死为八名）＋T12 六 rec 逐名 PASS（T12a×2 式／T12b／T12c／T12d／T12e）＝格名在 stdout 逐名可点名＝全机械 |
| G-C2 28 枚快照离线重放格 | **可判** | 命令＝只读重放脚本（derive/cond_split_info 纯函数面·零调 store/lookup）；期望＝28 枚 cond 7→5＝**恰两枚翻 None（sig 钉值 `a04f072f6f3585d3`／`eb9af02421d3d180`）**＋其余 26 枚前后逐字节一致；本窗对表＝起草轮基线件现算＝28 行／cond_now 恰 7／flip 恰两枚钉值逐字吻合＝预言面可复算；读数件两枚在场（qa 窗＋工程窗各一＝两型载体独立）＝可判 |
| G-C3 缓存配方自愈格（离线复算·零写盘） | **可判** | 命令＝对配方盘 `data/comfy-split-leg/split_recipes/*.json` 只读复算（`cond_stale(原图,旧配方)`＋derive 对比）；期望＝现盘枚数开工窗现算（S-2 口径）＝本窗现数 **24 枚**（起草轮 23→现盘 24 吻合＝新笔 `a666ab717e5fac55` 在场）＋两脏 sig stale True→derive cond None＋五 clean 点名钉（`6a8442fecee7e778`／`a000e196c34973b0`／`066758caf10b02d1`／`2d6173012748b362`／`b59ff6693f1b058c`＝H3 族点名）stale False 且 cond 面逐字节不变；本窗对表＝七枚点名 sig 文件全部在盘＋`cond` 键在场现算＝载体全在场＝读数布尔＋逐字节比对＝可判 |
| G-C4 零触碰与随滚格 | **可判** | 命令＝`git rev-parse HEAD:gateway/plugins/comfy_split/comfy_gateway.py`（期望恒等）→现跑＝`e33b9e07…` ✓；`git diff --name-only 903b5d3..533151a`（施工区间）→恰 4 文件（split_rules／termdom／parity／回执）⊆ 租约三目 ✓（HEAD 现势区间另含节点4 验收件一枚＝c032236 QA 窗笔非施工笔＝如实分区间登记）；parity 整册现跑＝**55 passed 0 failed（exit 0）**＝P0 目录闭集恰 16 枚计数不变＋P1 `split_rules.py` 钉 `7adcb7c9…` 现算咬合；点名 selftest 族不新增红＝节点4 窗七册全绿在册（proxy 94/94·registry_consume 46/0·consume_legs 17/17·switchctrl 23/0·termdom 73/0·parity 55/0·watch_guard 22/0）＝全可机检 |
| G-C5 两腿路可表达引用格 | **可判·红线相容** | 引用不重采＝验收面白纸零 GPU 零活体；锚件现读＝`.scratch/h1101-probe.json`（sha `04d20361d321debd…`）内 `4e46f340`／`1ef335d6` 两枚锚在场现算命中＝「引用可达性」可判＝与红线（零 key 零活体）相容＝票面白纸「不重采」在册；若主理另开活体窗＝另行登记不入本票必判格（票面边界清晰） |

**渲染结果类对象核查（席律「机械锁绿≠验收绿」）**：本票验收面对象＝纯函数读数／stale 布尔／文本哈希／blob 恒等／盘面行数＝零渲染结果类对象（G-C5 白纸不重采活体出片）＝无需渲染取证工件节＝判据面闭合＝签可沿机械格成立。

**注记两枚（形制/口径提示·均不改判、不阻签）**：
① **G-C3 枚数面值随观测漂**＝票面「23 枚」系起草轮读数＝放行笔 S-2 已钉「开工窗现算」＝本窗现数 24 枚对位吻合＝验收话术应取现算值（沿 qa-prereview 登记差③处置＝已闭）；
② **G-C4 diff 区间口径**＝施工区间核对应以 `903b5d3..533151a` 为准（恰四文件），HEAD 现势区间（`903b5d3..c032236`）含节点4 验收件＝QA 窗笔＝非施工写面＝两区间登记防混读。

## 签二 · 节点2「QA质量属性审计签」＝**通过**（码面质量形制·现读 533151a diff 三面全绿）

**a) 唯一码面 split_rules.py＝三处 hunk 形制＝绿**
- `git diff 903b5d3..533151a -- …/split_rules.py` hunk 计数现跑＝**恰 3 处**＝①两常量册插入（`UNSAVABLE_OPTION_PRODUCERS` 一枚目＝ACE1.5／`COND_WASH_BARRIER_CLASSES` frozenset 一枚目＝ConditioningZeroOut）②新具名纯函数 `cond_unsavable_options` 插入＋`cond_split_info` docstring 第四族说明③`cond_split_info` 判据段第四族调用（`if cond_unsavable_options(g, refs): return None`＝refs/closure 成形后、return 前＝票裁定一规格钉判定序吻合＝三族先判逐字零扰动）；
- 函数规格对位现读＝扫描面「ref 源自身＋沿入边上溯（每 ref 独立 stack/seen）」✓；widget 三态＝连线（list）→命中／面值真值→命中／缺位→按上游默认真值位命中（nodes_ace default=True＝只紧不松）✓；widget False→不命中（拆能力零损失）✓；屏障截断 `continue` ✓；表外 unknown＝推定干净（白名单保守面）✓——与票 §裁定一规格白纸逐支吻合＝零语义漂移；
- **六函数本体零改面**＝AST 在场核验现跑＝`apply_cond_t`／`apply_cond_d`／`cond_replayable`／`cond_stale`／`derive`／`resolve_recipe` 六枚各恰 1 定义在场＋三处 hunk 均不落其函数体（hunk 位＝常量区/新函数区/cond_split_info）＝本体零改面直证（AST sha 新旧六枚恒等对拍已在节点4 验收件独立成笔＝`a854dcd3`／`e0254293`／`3aa60d2d`／`12b56133`／`4484bf43`／`3b5f1bd1`＝本席引用不重跑不互欠）；
- `RECIPE_VERSION` 零滚＝新旧面现读均 `= 2`（:45 两侧对读恒等）＝缓存自愈＝derive 腿与对拍腿同一函数同一语义（裁定一理由链兑现于码面）。

**b) tests 只增不减＝绿**
- termdom 册＝`git diff 903b5d3..533151a -- tests/selftest_termdom_rename.py` 减行数现跑＝**0**＝纯增 98 行＝T12 系六 rec（T12a 两式循环×2＋T12b／T12c／T12d／T12e）＝rec 行计数前/后＝55→60（＋5 行形制＝T12a 循环两式同行生成）＝T11 六段既有臂零回改钉（逐名八枚绿见签一）；
- **parity P1 随修口径滚更＝合法改码非弱化**＝diff 现读＝唯一值变更行＝`split_rules.py` 钉 `762e5fb6…→7adcb7c9…`＋册头随登注释＋rev-CONDENSEG 注释块＝钉新值与 HEAD blob 现算逐字恒等＝载荷钉校验强度不变（换码不降钉）＝P0 恰 16 枚不变（现跑 PASS＝零新文件）＝沿 HU 裁甲随修口径先例＝合法；
- 册头随登一行＝票 §②-3 白纸兑现（diff 面在场）。

**c) 夹具零仓内落盘＝绿**
- G-C2/G-C3 读数件落位现读＝工程侧 `.scratch/TK-DEF-CONDENSEG-20261218-1/`（baseline＋after-fix＋gc3 自愈读数）＋QA 窗 `.scratch/QA-CONDSEG-N4/`（脚本＋两读数件＋旧码面直提件）＝全部居 `.scratch/`＝配方盘 `data/**` 零手工触（节点4 窗 mtime＋git status 双自证在册＝本席引用）＝回执落 `.collab/returns/engineer/`＝票 §② 四件面闭合。

**d) 载荷载体形制注记（不改判）**＝`533151a` commit 正文首尾各多一枚 `@`（here-string 残留）＝节点4 验收件第七节已登记候主理裁＝属 commit 载体形制非码面质量面＝本席引用不重判＝如实登记防两账分裂。

## 签三 · 节点3「QA充分性签」＝**通过放行**（G-C 格覆盖缺陷判据面闭环＝不缺项）

- **缺陷判据面五型全覆盖 T12＝闭环成立**：缺陷 §复核注 N-4 在册脏/干净两型＋票裁定一三态——①脏 widget **True** 式（T12a widget-True）②脏 widget **缺位**式（T12a widget-absent＝按默认真值位只紧不松）③**False 干净**型（T12b＝拆能力零损失）④**ZeroOut 洗涤屏障**型（T12c＝ref 源与脏 producer 间屏障＝cond 面在位）⑤**unknown 保守**型（T12d＝白名单推定干净自钉＝§④ 残留风险面有钉格自证＝有意选择非疏漏）＋**stale 对拍防抖动**钉（T12e＝脏旧配方 stale True 自愈／clean fresh stale False 防永久抖动）＝六 rec 对五型＋防抖钉全落＝本窗现跑逐枚 PASS＝验收面无缺口；
- **H3 路零回归点名＝闭环**：放行笔 S-3 逐名清单钉（T11a／T11b／T11b2／T11b3／T11c／T11d／T11e／T11f 八 rec 名）＝本窗现跑八枚逐名 PASS 在场＝「T11a-f 七枚」计数歧义已被放行笔拆名消解（qa-prereview 登记差④→S-3 已闭）；G-C3 H3 族在册拆法点名钉 `b59ff6693f1b058c`（字符串节点 ID 面）＝载体在盘＋stale False＋cond 面逐字节不变＝H3 判定零扰动双载体在册；
- **两腿可表达引用格在册**＝G-C5 不重采形制＋1101 锚两枚在场现算命中＝「落两腿现状腿＝可出」直引成立＝活体格按票白纸不入必判格＝边界自洽；
- **修复口径对 L0 裁零漂移沿册**＝修复语义＝cond 面不落→两腿现状路（TE 随主生成段）＝用户 L0 裁字面「不可拆的就不拆，跟着主生成段即可」承接沿 `apply_cond_t` 既有 None 语义＝零新语义面（qa-prereview 戊-1 已核验＝本席引用不重开）；收口话术纪律沿票 §④＝禁写「ACE 三段已通」＝只承诺脏格直落两腿；
- **放行结论**：节点1~3 三签全绿＝票级放行链（票前复核 qa-prereview 判可放行＋放行登记主理笔 S-1/S-2/S-3 钉值＋租约 `8ddc9c05…` 三目＋节点4 独立验收五格全通过）实体齐备互咬＝本追签补齐节点1~3 白纸签面＝链闭。

## 条件与注记汇总（不阻三签）

1. 签一注记①②（枚数现算口径／diff 分区间口径）＝话术取现算值防混读；
2. 签二 d（commit 正文 `@` 残留）＝处置归主理裁沿节点4 登记＝两账同笔防重复计；
3. 未跟踪 `gateway/plugins/.work/`＝节点4 O-2 既有观察＝本席零触如实呈候归置。

## 席位申报与哈希链

- 写域＝`.collab/audits/`（本件一枚）；代码域／票面／租约账本／`docs/`／配方盘／RoundAbout 真源零触；不 commit 不 push；
- 判词效力＝节点1~3 前置三签（追签性质）＝票级放行链补全输入；节点4 验收结论归 qa-condseg-n4 窗（另一实例）、节点5/6 签字集归后续独立窗签字席＝本席不自写自判（未触碰施工码＝blob/AST 恒等链自证）；
- 本窗复跑读数＝termdom **73/0 exit 0**·parity **55/0 exit 0**·P0 恰 16·`comfy_gateway` blob `e33b9e07…` 恒等·diff 施工区间恰四文件⊆租约三目·split_rules hunk 恰三处·六函数 AST 在场各 1·RECIPE_VERSION 两侧 =2 恒等·基线复算 28 行/cond 7/flip 恰两枚钉值吻合·配方盘现数 24/七枚点名 sig 在盘 cond 键在场·1101 锚两枚命中；
- 三枚签状态＝可验收性签 **通过**（五格全机械可判可复跑）／质量属性审计签 **通过**（码面三 hunk＋tests 只增不减＋P1 合法滚更＋夹具 .scratch 落位）／充分性签 **通过放行**（五型＋防抖钉全落 T12·S-3 八枚逐名零回归·两腿引用格在册＝零缺口）；
- claim 投递前对账义务＝本件零引用 claim 登记表实例件＝槽行义务不适用＝如实申报沿前票同判在册。

（QA 前置三签·追签 · TK-DEF-CONDENSEG-20261218-1 · 完）

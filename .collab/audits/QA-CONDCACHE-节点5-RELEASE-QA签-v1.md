# QA 节点5 release-qa 签 · TK-FEAT-CONDCACHE-20261218-1 · 2026-12-18

- 席位＝QA 新鲜实例（qa-concache-n56）·节点5 签字集两枚之一（本件＝release-qa 签；集成验收结论签另件＝`.collab/audits/QA-CONDCACHE-节点5-集成验收结论-v1.md`；节点6 full-rollout 单签＝`.collab/audits/QA-CONDCACHE-节点6-FULLROLLOUT-v1.md`＝三枚同窗串行单实例）——节点4 判词（qa-concache-n4b·`e7b970e`）不在本窗自评面＝本席只出节点5/6 席位签＝不自写自判边界沿册；本席非本票施工者白纸
- 开窗锚＝HEAD `e7b970e`（〔CONDCACHE-节点4判词〕笔·ahead 0）·`git status --porcelain` 现跑＝tracked 零脏（仅 `?? gateway/plugins/.work/`＝节点4 O-3 族在册残痕·本窗零触）·被验发布实体＝载荷笔 `f912c12`（commit 时间现读＝2026-12-18 17:18:14 +0800）＋随滚笔 `3b07b79`（17:20:17·AC-1 规格件勘正）
- 红线遵守＝零 GPU 零活体零 key 零重启；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；真表/RoundAbout 真源零触；配方缓存盘/缓存根零触；git 零写操作（只读 rev-parse/status/log/diff/hash-object/show）；本三签件记账归主理收口笔统一入链（沿 REFWIRE/CONDENSEG 先例＝本窗指令面同例）
- claim 登记表引用申报（「引用继承」签载体形制沿先例＝各签件头行申报非独立文件）＝本票零新引用 claim 登记表实例件＝本签件全部主张挂仓内现码现读＋本席现跑读数＋账本只读现读＝投递前对账槽行义务不适用＝缺位如实登记沿节点4 判词同判在册（REFWIRE/REGCONSUME/CONDENSEG 先例句式）
- 白纸申明＝本票票型＝功能（states.json `ticket_type:"功能"`）＝**零定级格**＝ledger seq 187 `grade_confirm:null`＝D-20261218-GRADING（缺陷定级归审计席例）不适用本票＝本签不入任何定级裁面
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5·守卫册可直跑＝与节点4 窗 cu130 3.13.11 系两独立解释器＝跨窗读数恒等反成双窗互证＝读数全部本席现跑现算＝不复用任何回执读数）

---

## 签面 · release-qa 签 ＝ **已签（对现码态发布放行）**

**签字声明：CONDCACHE-20261218-1（跨会话输入 hash 缓存命中机制·载体一）发布态抽核通过——发布实体（载荷笔 `f912c12` 代码面）自载荷至现窗零代码语义漂移（载荷后两笔＝节点4 判词笔＋AC-1 随滚笔＝全部落文书/规格内容面·代码/测试/配置面零笔），三关键码三方恒等（split_rules `fb2a150d…`／comfy_gateway `d4536c4d…`＝blob 载荷=HEAD=工作树；规格件文件体 `76efb63b…`＝HEAD=工作树=内容稿现读逐字节恒等）＋parity P1 四钉同值咬合＋守卫两册（termdom/parity）载荷后文件体零改直证，票 §③ G-K1~G-K10 全绿终态确认（节点4 判词在册＋本窗守卫册现跑增量见签二），票面哈希链恒等在场。**（形制沿 CONDENSEG/REFWIRE 节点5 先例＝发布态抽核口径。）

### 取证一 · 判词后至今代码面滚动清单现算（git 现读·本席实算）

1. `git log --oneline f912c12..HEAD` ＝ **恰 2 笔**逐笔列名：`3b07b79`（〔CONDCACHE-AC1随滚〕＝内容稿 §5.1 安全垫口径勘正＝AC-1 销账随滚）／`e7b970e`（〔CONDCACHE-节点4判词〕＝QA 节点4 判词笔）＝**全部随滚/判词类文书笔**；
2. `git diff --name-only f912c12..HEAD` ＝ 恰 3 枚＝`.collab/architect/cond-cache-kernel-spec-内容稿-v1.md`＋`.collab/audits/QA-NODE4-TK-FEAT-CONDCACHE.md`＋`data-defs/cond-cache-kernel-spec.md`（随滚笔勘正枚＝节点4 §〇 已核授权面内＝`git diff --stat` 现算＝该枚 **1 insertion(+), 1 deletion(-)**＝一句改其余零动＝规格内容面非代码语义笔＝如实登记）＝代码/测试/配置/数据面零含；
3. `git diff --stat f912c12..HEAD -- gateway tests monitor reporting config.json bootstrap.py` ＝ **空输出**＝载荷后代码面零笔直证；`git status --porcelain` tracked 零脏＝发布实体无未入账漂移；
4. **三关键码三方恒等**（`git rev-parse <rev>:<path>`＋`git hash-object` 工作树现算）：
   - `split_rules.py`＝载荷(`f912c12`)＝HEAD＝工作树＝`fb2a150df84cd2b2b9e4ff000e4510df20a3fee6`＝**三方恒等**＋parity P1 钉现值现读（`selftest_comfy_split_parity.py` :90＝`fb2a150d…`）＝**钉码咬合**（与回执滚值对 `7adcb7c9→fb2a150d`、节点4 链值逐字恒等✓）；文件体 sha256 现读 `8e9eb50998f7a5a3…`；
   - `comfy_gateway.py`＝三方恒等 `d4536c4dcfe6b006cd2c2943c3e503373420ebba`＝parity 钉（:244）同值咬合（滚值对 `e33b9e07→d4536c4d` 恒等✓）；文件体 sha256 现读 `5b991895b2805993…`；
   - `data-defs/cond-cache-kernel-spec.md`＝blob `3ffc3dfa…`（载荷笔＝内容稿 1ef69299 体照录态）→`19bc5a5a…`（3b07b79 随滚后＝HEAD＝工作树）＝**AC-1 勘正链演出直证**；文件体 sha256 三方现读（HEAD/工作树/内容稿）＝`76efb63bd2114c5e…2265cbd` **恒等**＝票面 AC-1 现值＝与内容稿现读逐字节恒等（回执 §四「1ef69299…45a7d」＝勘正前链值＝随滚律兑现＝如实注）；
5. **守卫册恒等**＝tests 两册（termdom/parity）不在 `f912c12..HEAD` diff 面＝载荷后守卫册文件体零改直证＋P1 四钉现读各挂现值（:90 `fb2a150d…`／:244 `d4536c4d…`／:129 `23a97c6a…`／:160 `0d2000b7…`）＝与回执 blob 滚值四对逐字恒等✓。

### 取证二 · 票 §③ 验收格全绿终态确认（引用节点4 件面值＋本窗现跑增量）

G-K1~G-K10 十格＝节点4 判词件（`.collab/audits/QA-NODE4-TK-FEAT-CONDCACHE.md`·sha256=`6041d1d29bdf3bc1839e7b8cdf53a8b134f80f769685720ec3712f55bd0408ff` 本窗现读）逐格「绿」＋总判「节点4 独立验收＝通过」＝本窗不重复全复跑（独立复跑面见签二集成件＝七册恒等再证）；本窗现跑增量＝七守卫册点名 **proxy 94/94（首跑一枚 gate 计时波动红→复跑三场全绿＝如实登记见签二）／registry_consume 46/0／consume_legs 17/17／switchctrl 23/0／termdom 109/0（含 t16 静态格＝G-K6 三枚函数体锚哈希对拍随册绿）／parity 55/0（P0 闭集 stage=4 恰 16 枚缺0多0）／watch_guard 22/0（各 exit 0）**＝守卫面无衰变；P1 四钉＝三方恒等（取证一.4/一.5＝钉码咬合再证）。

### 取证三 · 票面与状态面现读

- 票面 `.collab/tickets/TK-FEAT-CONDCACHE-20261218-1-cond-bridge-content-fingerprint-cache.md` 现值 sha256＝`7344373202d82189b939e13b087a3645bb6e0e3afd1b5cc21b1ed2a1f6ff5b04`＝与产品节点5 签在册引用值 `73443732…` **恒等✓**＝票面 rev-2 收讫后零改再证；
- 状态面只读现读：`states.json` 本票条目 `{"state": 5, "ticket_type": "功能"}`；`ledger.jsonl` 现读＝本票链 seq **183**（ticket_established·state 1）→**184/185/186**（1→2/2→3/3→4·signoff·签集六枚）→**187**（`4→5`·kind=signoff·signs=[工程师交付签, QA审计签]·return_type=完成·grade_confirm **null**·actor=state-transition.py·hash `8d7f2b94…`）＝**`4→5` 迁移笔已在册**；`5→6`/`6→完结` 尚未在册＝如实登记＝归主理收口笔 `state-transition.py` 走账（沿先例形制＝非签面障碍）；功能票零定级格白纸（grade_confirm null＝不适用＝见头行白纸申明）；
- 回执件现读＝`.collab/returns/engineer/2026-12-18-CONDCACHE-载体一完工回执.md` sha256 `7b5c995fcfd41b51…` 在档＋其中 blob 滚值四对/读数件清单与本窗现读逐项吻合；
- 租约面只读现读：leases.jsonl 三笔在位＝architect 臂 `85e2debb…`＋engineer 臂 `776e48b5…`＋engineer declaration 扩目笔 `52fcc2f8…`（沿节点4 链值恒等）；
- 输入链核＝①节点4 判词总判「通过」＋②签集六枚（架构三＋QA 三＋产品二＝ledger 184/185/186 三迁 signs 全列）＋③产品节点5 签（`73443732…` 票面引用值恒等＝四目核销形制在册）＝节点1-4 签集齐＋`4→5` 机械在册。

### 签面附带注记（不构成签面条件·如实登记）

- **换码窗＝未换码**：现网 8188 门面 netstat 现读**无 LISTENING**（现读时点 18:0x）＝新码未入场任何在岗门面进程＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程＝上线臂归换码窗（四段部署流程独立票闸＝票 §④ 白纸在册）＝见签三判据①；
- 节点4 观察项四枚（O-1 docstring 出口②微差／O-2 upload 键形制假阴＝降级安全现路零扰动／O-3 缓存根空目录／O-4 gk10 口径注记）＝判词在册候主理裁＝不入本签裁面零复判；
- 载荷笔 `f912c12` 正文形制正常（无 CONDENSEG 先例之 `@` 残留案型）＝知悉零评。

### 窗内滚动补注（append·落件时点现算·非改写取证节）

- 本窗落件期间产品节点5 签笔 `8cf3ee3`（〔CONDCACHE节点5产品签〕无条件签·四目核销）入链＝HEAD 滚至 `8cf3ee3`＝滚动清单增量现算＝`git log --oneline e7b970e..HEAD`＝**恰 1 笔**＝该文书笔；`git diff --name-only e7b970e..HEAD`＝恰 1 枚＝`.collab/product/2026-12-18-CONDCACHE-节点5-产品签-v1.md`＝零代码/测试/配置面含；
- 关键码三方恒等对**新 HEAD 重算仍恒等**＝`split_rules.py fb2a150df84cd2b2…`／`comfy_gateway.py d4536c4dcfe6b006…`（`git rev-parse HEAD:…` 现读＝与取证一逐字不变）＝取证一～三结论零动摇＝载荷后代码面零笔直证对现 HEAD 成立；
- 输入链③产品节点5 签经此笔**入链实体化**（其引用票面值 `73443732…` 与本窗现读恒等）＝签集面更自足＝如实追加登记。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件＋签二集成件＋签三 full-rollout 件＝三枚）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源/真表/配方缓存盘/缓存根零触；`.scratch/` 零新建零写入（守卫册＝现跑只读零落盘新增）；git 零写操作（记账归主理沿指令面）；不 commit 不 push；
- 同席多并发＝本窗 CONDCACHE 节点5/6 签字集单实例（qa-concache-n4b 节点4 窗已闭不重叠＝qa-concache-sign 三签窗已闭不重叠）；本席不复判节点4 判词本体＝不自写自判沿册。

哈希链：
- 票面件 `7344373202d82189b939e13b087a3645bb6e0e3afd1b5cc21b1ed2a1f6ff5b04`（＝产品节点5 签引用值恒等✓）
- 节点4 判词件现值 `6041d1d29bdf3bc1839e7b8cdf53a8b134f80f769685720ec3712f55bd0408ff`
- 回执件现值 `7b5c995fcfd41b510ae5874fd88b248e0831158afd7b224ed87b3d9640a6c5e2`
- 规格件现值 `76efb63bd2114c5e8ffa52cb67d7f6065201a10f6fcf530e57c5b54652265cbd`（＝内容稿现读恒等✓＝AC-1 勘正后票面现值✓）
- 被验码 blob＝`split_rules.py fb2a150df84cd2b2…`（三方恒等＝P1 钉咬合）／`comfy_gateway.py d4536c4dcfe6b006…`（三方恒等＝P1 钉咬合）／规格件 blob `3ffc3dfa→19bc5a5a`（随滚链）；文件体 sha256＝`8e9eb509…`／`5b991895…`
- P1 四钉现读＝`fb2a150d…`／`d4536c4d…`／`23a97c6a…`（py）／`0d2000b7…`（json LF 态·raw f95f721d 双态注沿回执）＝与回执滚值对恒等✓
- 现场锚＝开窗 HEAD `e7b970e`＋工作树 tracked 零脏＋states.json state 5（功能）＋ledger seq 187 尾位（`4→5`·grade_confirm null）＋租约三笔 `85e2debb…`/`776e48b5…`/`52fcc2f8…`＋8188 无 LISTENING（18:0x 现读＝未换码直证）

（QA 节点5 release-qa 签 · TK-FEAT-CONDCACHE · 完）

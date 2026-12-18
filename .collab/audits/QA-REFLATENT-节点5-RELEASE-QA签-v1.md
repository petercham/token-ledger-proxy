# QA 节点5 release-qa 签 · TK-FEAT-REFLATENT-20261218-1 · 2026-12-18

- 席位＝QA 新鲜实例（qa-reflatent-n56）·节点5 签字集两枚之一（本件＝release-qa 签；集成验收结论签另件＝`.collab/audits/QA-REFLATENT-节点5-集成验收结论-v1.md`；节点6 full-rollout 单签＝`.collab/audits/QA-REFLATENT-节点6-FULLROLLOUT-v1.md`＝三枚同窗串行单实例）——节点4 判词（qa-reflatent-n4·`b0fa68a`）不在本窗自评面＝本席只出节点5/6 席位签＝不自写自判边界沿册；本席非本票施工者白纸
- 开窗锚＝HEAD `b0fa68a`（〔REFLATENT-节点4判词〕笔·ahead 0）·`git status --porcelain` 现跑＝tracked 零脏（仅 `?? gateway/plugins/.work/`＝在册残痕·本窗零触沿历票口径）·被验发布实体＝载荷笔 `1447a7d`（〔REFLATENT〕载体二完工·commit 时间现读＝2026-12-18 19:40:51 +0800·锚 `fdde8de` 架构三签追签笔 18:48:42 在岗）
- 红线遵守＝零 GPU 零活体零 key 零重启零 HTTP 发；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；真表/RoundAbout 真源零触；缓存根（`data/comfy-split-leg/cache/reflatent_cache`）/配方缓存盘零触（只读哈希零写入）；git 零写操作（只读 rev-parse/status/log/diff/hash-object/grep）；本三签件记账归主理收口笔统一入链（沿 REFWIRE/CONDENSEG/CONDCACHE 先例＝本窗指令面同例）
- claim 登记表引用申报（「引用继承」签载体形制沿先例＝各签件头行申报非独立文件）＝本票零新引用 claim 登记表实例件（票面 :32 白纸「本票零引用该表」＝投递前对账槽行义务不适用）＝缺位如实登记于本签件头行＝沿节点4 判词同判在册（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE 先例句式）
- 白纸申明＝本票票型＝功能（states.json `ticket_type:"功能"` 现读）＝**零定级格**＝ledger seq 194 `grade_confirm:null`＝D-20261218-GRADING（缺陷定级归审计席例）不适用本票＝本签不入任何定级裁面
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5·PIL 9.4.0＋aiohttp 3.8.5 现读＝与节点4 窗 cu130 3.13.11 系两独立解释器＝跨窗读数恒等反成双窗互证＝读数全部本席现跑现算＝不复用任何回执读数）

---

## 签面 · release-qa 签 ＝ **已签（对现码态发布放行）**

**签字声明：REFLATENT-20261218-1（跨会话输入 hash 缓存命中机制·载体二 reflatent_cache＝参考素材输入面 VAE-encode latent 跨请求保温）发布态抽核通过——发布实体（载荷笔 `1447a7d` 代码面）自载荷至现窗零代码语义漂移（载荷后全部笔＝节点4 判词笔＋产品节点5 签笔＝全部落文书面·代码/测试/配置面零笔直证），四关键码三方恒等（split_rules `ca941e8b…`／comfy_gateway `f7b03ea4…`／plugin_declaration.py `34716728…`／plugin_declaration.json `b720d86c…`＝载荷(`1447a7d`)=HEAD=工作树＝blob 三方恒等＋parity P1 四钉同值咬合）＋守卫两册（termdom/parity）载荷后文件体零改直证，票 §③ G-L1~G-L9 九格＋RG-1 全绿终态确认（节点4 判词在册＋本窗守卫册现跑增量见签二），票面哈希链在场。**（形制沿 CONDCACHE/CONDENSEG/REFWIRE 节点5 先例＝发布态抽核口径。）

### 取证一 · 判词后至今代码面滚动清单现算（git 现读·本席实算）

1. `git log --oneline 1447a7d..HEAD` ＝ 开窗时点**恰 1 笔**＝`b0fa68a`（〔REFLATENT-节点4判词〕＝QA 节点4 判词笔 20:08:18）＝判词类文书笔；落件窗内滚至 `bc7d670`（见窗内滚动补注）＝**全部为判词/产品签类文书笔**；
2. `git diff --name-only 1447a7d..HEAD` 开窗时点＝恰 1 枚＝`.collab/audits/QA-NODE4-TK-FEAT-REFLATENT.md`＝判词件＝零代码/测试/配置/数据面含；
3. `git diff --stat 1447a7d..HEAD -- gateway tests monitor reporting config.json bootstrap.py MANIFEST.md` ＝ **空输出**＝载荷后代码面零笔直证；`git status --porcelain` tracked 零脏＝发布实体无未入账漂移；
4. **四关键码三方恒等**（`git rev-parse <rev>:<path>`＋`git hash-object` 工作树现算·本席实算）：
   - `split_rules.py`＝载荷(`1447a7d`)＝HEAD＝工作树＝`ca941e8b5441a955f300b435252a7361de9dd2a9`＝**三方恒等**＋parity P1 钉现值现读（`selftest_comfy_split_parity.py` :106＝`ca941e8b…`）＝**钉码咬合**（与回执 blob 滚值对 `fb2a150d→ca941e8b`、节点4 判词 §〇 链值逐字恒等✓）；
   - `comfy_gateway.py`＝三方恒等 `f7b03ea47b5da700001a9e4195ae784e6ea03938`＝P1 钉（:289）同值咬合（滚值对 `d4536c4d→f7b03ea4` 恒等✓）；
   - `plugin_declaration.py`＝三方恒等 `3471672840464927340bac37581f063f113fdd2f`＝P1 钉（:152）同值咬合（滚值对 `23a97c6a→34716728` 恒等✓）；
   - `plugin_declaration.json`＝三方恒等 `b720d86c76dccf0e979ff505b31974699c99c60d`＝P1 钉（:189）同值咬合（滚值对 `0d2000b7→b720d86c` 恒等✓）＋`git ls-files --eol`＝`i/lf w/crlf`＝LF 态·raw CRLF 双态并收沿 parity 先例吻合（节点4 §〇 同判）；
5. **守卫册恒等**＝tests 两册（termdom/parity）不在 `1447a7d..HEAD` diff 面＝载荷后守卫册文件体零改直证＋P1 四钉现读各挂现值（:106/:289/:152/:189）＝与回执 blob 滚值四对逐字恒等✓；P0 闭集＝parity 册头现读「stage=4 of 4, pinned set=16」＋P0 格现跑「missing=- extra=-」＝计数 16 不变零新文件；
6. **申报面出厂面值入链现读**＝`plugin_declaration.json` :121-126＝`"reflatent_cache": {"value": false}`＋`"reflatent_cache_cap": {"value": 0}`＝出厂缺省态直证（灰度判据面见签三判据②）。

### 取证二 · 票 §③ 验收格全绿终态确认（引用节点4 件面值＋本窗现跑增量）

G-L1~G-L9 九格＋RG-1＝节点4 判词件（`.collab/audits/QA-NODE4-TK-FEAT-REFLATENT.md`·sha256 现读 `ae6c57f0a5896c10da145490be011ce9c999ff26019d427494e89c86a2467ac9` 本窗现读＝与载荷笔 commit message「判词ae6c57f0」引用值**恒等✓**）逐格「绿」＋总判「节点4 独立验收＝通过」＋缺陷开出 0＝本窗不重复全复跑（独立复跑面见签二集成件＝七册恒等再证）；本窗现跑增量＝七守卫册点名 **proxy 94/94／registry_consume 46/0／consume_legs 17/17／switchctrl 23/0／watch_guard 22/0（各 exit 0＝anaconda 单解释器现跑）＋termdom 146/0＋parity 55/0（两解释器恒等＝详见签二）**＝守卫面无衰变；P1 四钉＝三方恒等（取证一.4＝钉码咬合再证）。

### 取证三 · 票面与状态面现读

- 票面 `.collab/tickets/drafts/TK-FEAT-REFLATENT-20261218-1-ref-latent-cache.md` 现值 sha256＝`2eaf3c5af82329a095fae7b3ff2b321e97fea222ae0f2b799df51dd2157677f2`（本窗现读＝本三签件链值起点＝票面排裁段 append 后零改直证＝本窗只读零触）；
- 内核规格件现值＝`data-defs/cond-cache-kernel-spec.md` sha256 现读 `76efb63bd2114c5e8ffa52cb67d7f6065201a10f6fcf530e57c5b54652265cbd`＝与节点4 §〇／母票链值 `76efb63b…` **恒等**＝本票禁动面白纸在岗零触✓；
- 状态面只读现读：`states.json` 本票条目 `{"state": 5, "ticket_type": "功能"}`；`ledger.jsonl` 现读＝本票链 seq **190**（ticket_established·state 1·功能）→**191/192/193**（1→2/2→3/3→4·kind=signoff·签集六枚全列）→**194**（`4→5`·kind=signoff·signs=[工程师交付签, QA审计签]·return_type=完成·grade_confirm **null**·actor=state-transition.py·hash `bc140f24…`）＝**`4→5` 迁移笔已在册**；`5→6`/`6→完结` 尚未在册＝如实登记＝归主理收口笔 `state-transition.py` 走账（沿先例形制＝非签面障碍）；功能票零定级格白纸（grade_confirm null＝不适用＝见头行白纸申明）；
- 回执件现读＝`.collab/returns/engineer/2026-12-18-REFLATENT-载体二完工回执.md` sha256 `bdd2beb85a45526eb7d1e9a5113b680b58b4e368ce1b68634ca4702e05d9be28` 在档＋其中 blob 滚值四对/读数件清单与本窗现读逐项吻合；
- 租约面只读现读：leases.jsonl engineer 臂 `b31131a4a9d94b9f…` 在位（path_globs 六件＋returns＝节点4 §〇 链值恒等）＋overlap_waiver（CONDENSEG/CONDCACHE 已完结豁免注沿册）；
- 输入链核＝①节点4 判词总判「通过」（`ae6c57f0…` 恒等）＋②签集六枚（架构三＋QA 三＋产品二＝ledger 191/192/193 三迁 signs 全列）＋③产品节点5 签（`bc7d670` 窗内入链＝四目核销形制在册＝见窗内滚动补注）＋④`4→5` 机械在册（seq 194）＝节点1-4 签集齐。

### 签面附带注记（不构成签面条件·如实登记）

- **换码窗＝未换码**：现网 8188 门面 netstat 现读**无 LISTENING**（现读时点 20:2x）＝新码未入场任何在岗门面进程＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程＝上线臂归换码窗（四段部署流程独立票闸＝票 §④ :119 白纸在册）＝见签三判据①；
- 节点4 观察项四枚（O-1 gk10 读数口径沿母票 O-4／O-2 模块级空缓存根目录沿载体一 O-3／O-3 `_wait` 失败路 9011 推定名清理沿现路同型／O-4 cap=0 sweep 全清面沿载体一形制）＝判词在册候主理裁＝不入本签裁面零复判；
- 载荷笔 `1447a7d` 正文形制正常（无 `@` 残留案型）＝知悉零评；夹具读数件 `.scratch/TK-FEAT-REFLATENT-20261218-1/` 随回执 gitignored 在册＝本窗只读取证见签二。

### 窗内滚动补注（append·落件时点现算·非改写取证节）

- 本窗落件期间产品节点5 签笔 `bc7d670`（〔REFLATENT节点5产品签〕无条件签·四目核销·20:16:16）入链＝HEAD 滚至 `bc7d670`＝滚动清单增量现算＝`git log --oneline b0fa68a..HEAD`＝**恰 1 笔**＝该文书笔；`git diff --name-only b0fa68a..HEAD`＝恰 1 枚＝`.collab/product/2026-12-18-REFLATENT-节点5-产品签-v1.md`＝零代码/测试/配置面含；
- 四关键码三方恒等对**新 HEAD 重算仍恒等**＝`split_rules.py ca941e8b…`／`comfy_gateway.py f7b03ea4…`／`plugin_declaration.py 34716728…`／`plugin_declaration.json b720d86c…`（`git rev-parse HEAD:…` 现读＝与取证一逐字不变）＝取证一～三结论零动摇＝载荷后代码面零笔直证对现 HEAD 成立；
- 输入链③产品节点5 签经此笔**入链实体化**（其引用票面值与本窗现读恒等）＝签集面更自足＝如实追加登记。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件＋签二集成件＋签三 full-rollout 件＝三枚）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源/真表/配方缓存盘/缓存根/申报面零触；`.scratch/` 仅现跑守卫册 log 两枚随跑落位（`qa_n56_termdom_anaconda.log`／`qa_n56_parity_anaconda.log`＋cu130 两枚＝守卫册现跑留痕＝租约 path_globs 域内沿节点4 先例）；git 零写操作（记账归主理沿指令面）；不 commit 不 push；
- 同席多并发＝本窗 REFLATENT 节点5/6 签字集单实例（qa-reflatent-n4 节点4 窗已闭不重叠＝qa-reflatent-prev／qa-reflatent-sign 各窗已闭不重叠）；本席不复判节点4 判词本体＝不自写自判沿册。

哈希链：
- 票面件 `2eaf3c5af82329a095fae7b3ff2b321e97fea222ae0f2b799df51dd2157677f2`（本窗现读起点值）
- 节点4 判词件现值 `ae6c57f0a5896c10da145490be011ce9c999ff26019d427494e89c86a2467ac9`（＝载荷笔 message 引用值恒等✓）
- 回执件现值 `bdd2beb85a45526eb7d1e9a5113b680b58b4e368ce1b68634ca4702e05d9be28`
- 内核规格件现值 `76efb63bd2114c5e8ffa52cb67d7f6065201a10f6fcf530e57c5b54652265cbd`（＝母票链值恒等＝禁动面零触✓）
- 被验码 blob＝`split_rules.py ca941e8b5441a955…`／`comfy_gateway.py f7b03ea47b5da700…`／`plugin_declaration.py 3471672840464927…`／`plugin_declaration.json b720d86c76dccf0e…`（三方恒等＝P1 四钉咬合＝json i/lf w/crlf 双态注沿册）
- P1 四钉现读＝:106 `ca941e8b…`／:289 `f7b03ea4…`／:152 `34716728…`／:189 `b720d86c…`＝与回执滚值对恒等✓
- 现场锚＝开窗 HEAD `b0fa68a`（落件时 `bc7d670`）＋工作树 tracked 零脏＋states.json state 5（功能）＋ledger seq 194 尾位（`4→5`·grade_confirm null·hash `bc140f24…`）＋租约 engineer 臂 `b31131a4…`＋8188 无 LISTENING（20:2x 现读＝未换码直证）＋载荷笔 `1447a7d` 19:40:51＋判词笔 `b0fa68a` 20:08:18＋产品节点5 签笔 `bc7d670` 20:16:16

（QA 节点5 release-qa 签 · TK-FEAT-REFLATENT · 完）

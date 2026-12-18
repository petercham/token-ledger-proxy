# QA 节点5 签字集两枚 · TK-FEAT-DITOUT-20261219-1（release-qa签 ＋ 集成验收结论）· 2026-12-19

- 席位＝QA 新鲜实例（qa-ditout-n56）·节点5 签字集单实例——按表2-3 节点5 签字集出两枚白纸签合一窗（形制沿 REGCONSUME 任务#115 先例＝`.collab/audits/QA-NODE5-SIGNS-REGCONSUME-20261217.md` 两枚合一窗案型；REFWIRE/CONDCACHE/CONDENSEG/REFLATENT 各票两枚分件案型同效＝本票按指令面单件两签）——节点4 判词（qa-ditout-n4·`b3a984da`）不在本窗自评面＝本席只出节点5 席位签＝不自写自判边界沿册；本席非本票施工者白纸
- 开窗锚＝HEAD `428bca3`（〔DITOUT节点4验收〕判词笔）·`git status --porcelain` 现跑＝tracked 零脏（仅 `?? nul`＝节点4 观察 O-4 在册杂物·本窗零触）·被验发布实体＝载荷笔 `74d17f1`（开工锚 `32665b8`＝QA 三签笔在岗）·落件窗内滚至 `bf78da6`（〔DITOUT节点5产品签〕`b58feabe` 入册笔＝文书面·见窗内滚动补注）
- 红线遵守＝**零 GPU 零活体零 key 零重启零 HTTP 发**（本票现网生效臂归换码窗＝四段部署流程独立票闸沿册＝票 §④ 白纸）；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；真表/RoundAbout 真源/配方缓存盘 `split_recipes/**`/三载体缓存根零触（只读盘面哈希零写入）；git 零写操作（只读 log/diff/rev-parse/status/hash-object/ls-tree/ls-files/grep）；**零 commit 零 push**＝本两签件记账归主理收口笔统一入链（沿 REFWIRE/CONDCACHE/REFLATENT 先例＝本窗指令面同例）
- claim 登记表引用申报（「引用继承」签载体形制沿先例＝各签件头行申报非独立文件）＝本票零新引用 claim 登记表实例件（票面白纸＝本票零引用该表＝投递前对账槽行义务不适用）＝缺位如实登记于本签件头行＝沿节点4 判词同判在册
- 白纸申明＝本票票型＝功能（states.json `ticket_type:"功能"` 现读）＝**零定级格**＝ledger seq 219 `grade_confirm:null`＝缺陷定级归审计席例不适用本票＝本签不入任何定级裁面
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5）主跑＋`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11）双跑＝七册两解释器读数恒等＝读数全部本席现跑现算＝不复用任何回执读数
- 行尾制式如实注＝指令面「CRLF 沿 audits 面现制」与本席 audits 面现测冲突（本窗实测 REFWIRE/REFLATENT/CONDCACHE/CACHEON/DITOUT 节点4 各签件均＝CRLF 0 枚·纯 LF＝仓内现制）＝本件从仓内现制 LF 落件＝如实登记不造第二制式

---

## 签一 · release-qa签 ＝ **已签（对现码态发布放行）**

**签字声明：DITOUT-20261219-1（载体三 ditout_cache＝D→V 桥面扣押 D 段产出跨请求保温）发布态抽核通过——发布实体（载荷笔 `74d17f1` 代码面）自载荷至现窗零代码语义漂移（载荷后全部笔＝节点4 判词笔＋产品节点5 签笔＝全部落 `.collab/` 文书面·代码/测试/配置/数据面零笔直证），四关键码三方恒等（split_rules `6a297574…`／comfy_gateway `adf1c61f…`／plugin_declaration.py `686cfd18…`／plugin_declaration.json `98a243f6…`＝载荷(`74d17f1`)=HEAD=工作树＋parity P1 四钉同值咬合），票 §③ G-D1~G-D9 十二格全绿终态确认（节点4 判词在册＋本窗七守卫册现跑增量见签二），票面/判词/回执哈希链恒等在场。**（发布态抽核口径沿 REGCONSUME/REFWIRE/REFLATENT 节点5 先例。）

### 取证一 · 判词后至今代码面滚动清单现算（git 现读·本席实算）

1. `git log --oneline 74d17f1..HEAD` 开窗时点＝**恰 1 笔**＝`428bca3`（节点4 判词笔）；落件窗滚至 `bf78da6`＝增量恰 1 笔＝产品节点5 签笔＝**载荷后全部为判词/签类文书笔**；
2. `git diff --name-only 74d17f1..HEAD`＝恰 2 枚＝`.collab/audits/QA-NODE4-TK-FEAT-DITOUT.md`＋`.collab/product/2026-12-19-DITOUT-节点5产品签-v1.md`＝零代码/测试/配置/数据面含；
3. `git diff --stat 74d17f1..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py MANIFEST.md`＝**空输出**＝载荷后代码面零笔直证；`git status --porcelain` tracked 零脏＝发布实体无未入账漂移；
4. **四关键码三方恒等**（`git rev-parse <rev>:<path>`＋`git hash-object` 工作树现算·本席实算·居 `gateway/plugins/comfy_split/`）：
   - `split_rules.py`＝载荷＝HEAD＝工作树＝`6a297574747fe874b9dd64e0a075d6b27cd87608` ✓（与指令面/载荷笔自宣滚值对 `ca941e8b→6a297574` 恒等）；
   - `comfy_gateway.py`＝三方恒等 `adf1c61f8c132da0453176fbd81047208d182c3e` ✓（`f7b03ea4→adf1c61f`）；
   - `plugin_declaration.py`＝三方恒等 `686cfd18f55fadf0a015552c73d2036ae9acac9c` ✓（`34716728→686cfd18`）；
   - `plugin_declaration.json`＝三方恒等 `98a243f6f05deb01c56513a810272bad34060ccb` ✓（`8f2a7347→98a243f6`）＋`git ls-files --eol`＝json `i/lf w/crlf`／py `i/lf w/lf`＝LF 入库态沿 parity 先例（载荷笔自宣「LF 态」吻合）；
5. **P1 四钉咬合**＝parity 册内钉现读 :121/:336/:174/:221 四枚值＝HEAD blob 现算 4/4 恒等＋parity 整册现跑「PASS P1 blob pin comfy_gateway.py adf1c61f」逐枚绿行在册；P0 闭集＝册头现跑「stage=4 of 4, pinned set=16」＋「missing=- extra=-」＝恰 16 枚零新文件；
6. **出厂申报面三方恒等入链现读**＝链上 blob `98a243f6` 现读 :127-132 `"ditout_cache": {"value": false}`＋`"ditout_cache_cap": {"value": 0}`＝工作树同值＝**本票不开闸出厂直证**（开闸另笔＝CACHEON 先例沿册）；
7. **push 冻结面如实登记**＝开窗时点 `git rev-list --count origin/main..HEAD`＝**1**（`428bca3` 判词笔）·落件窗＝2（＋`bf78da6` 产品签笔）·`git merge-base --is-ancestor 74d17f1 origin/main`＝**YES**（`origin/main`＝`74d17f1`＝**载荷笔已 push 冻结在岗**✓）＝未推面＝载荷后文书笔＝push 归主理在册（沿 REFLATENT「push 冻结沿主理在册」同判＝非签面障碍）。

### 取证二 · 票 §③ 验收格全绿终态确认（引用节点4 件面值＋本窗现跑增量）

G-D1~G-D9＋跨票共存＋七守卫册＋登记项核＝十二格全绿＝节点4 判词件（`.collab/audits/QA-NODE4-TK-FEAT-DITOUT.md`·sha256 现读 `b3a984dac3ce7144a0b0a60dc60d9f13d245fc9ecffb5b08a954818f98429e13`＝与判词笔 `428bca3` message 自宣「判词b3a984da」**前缀恒等✓**）逐格「绿」＋总判「通过」＋缺陷红0黄0＝本窗不重复全复跑（独立复跑面见签二集成件＝七册恒等再证）；本窗现跑增量＝七守卫册两解释器 **198/0·55/0·23/0·94/94·46/0·17/17·22/0 各 exit 0**（详见签二取证二）＝守卫面无衰变；P1 四钉＝三方恒等再证（取证一.5）。

### 取证三 · 票面与状态面现读

- 票面 `.collab/tickets/drafts/TK-FEAT-DITOUT-20261219-1-ditout-draft.md` 现值 sha256＝`116ab3381cdb64ff7c0b981f8fd3a7a6f110d8beadc080ee0c05967e4b81c44a`＝与票头 P1 随修面值/租约 countersign `architect:116ab338` **恒等✓**＝票面自排裁后零改直证＝本窗只读零触；
- 内核规格件现值＝`data-defs/cond-cache-kernel-spec.md` sha256 `76efb63bd2114c5e8ffa52cb67d7f6065201a10f6fcf530e57c5b54652265cbd`＝与母票链值 `76efb63b…` **恒等**＝本票禁动面白纸在岗零触✓；
- 状态面只读现读：`states.json` 本票条目 `{"state": 5, "ticket_type": "功能"}`；`ledger.jsonl` 本票链＝seq **215/216/217**（1→2/2→3/3→4·kind=signoff·签集六枚全列）→**218**（`audit_transition_rejected`·`4→5` 首呈被脚本拒＝「签字集合缺席：['QA审计签']」＝**状态变更必经脚本机械闸活体直证**＝节点4 判词未入账时点呈报被拒如实在册）→**219**（`4→5`·kind=signoff·signs=[工程师交付签, QA审计签]·return_type=完成·grade_confirm **null**·actor=state-transition.py）＝**`4→5` 迁移笔已在册**；`5→6`/`6→完结` 尚未在册＝如实登记＝归主理收口笔走账（沿先例形制＝非签面障碍）；功能票零定级格白纸；
- 回执件现读＝`.collab/returns/engineer/2026-12-19-DITOUT-载体三完工回执.md` sha256 `ffc0a6b65a46752e0902e1b56908d85e04b21fac1fb0c8fb3d60c6c5a99f8fd0` 在档；其 blob 滚值四对与本窗现读逐项吻合；
- 租约面只读现读：leases.jsonl engineer 臂 `f00060e3d1f896f4…` 在位（六 glob 写域＝四码＋tests/**＋returns/engineer＝节点4 §〇 链值恒等）；
- 输入链核＝①节点4 判词总判「通过」（`b3a984da` 恒等）＋②签集六枚（产品二＋架构三＋QA 三＝ledger 215/216/217 三迁 signs 全列）＋③产品节点5 签（`bf78da6` 窗内入链·`b58feabe` 恒等＝见窗内滚动补注）＋④`4→5` 机械在册（seq 219）＝节点1-4 签集齐＋节点5 时序前提成立。

### 签面附带注记（不构成签面条件·如实登记）

- **换码窗＝未换码**：现网 8188 门面 netstat 现读**无 LISTENING**（本窗现读）＝新码未入场任何在岗门面进程＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程＝上线臂归换码窗（四段部署流程独立票闸＝票 §④ 白纸）＝见签二观察节；
- 载荷笔 `74d17f1` 正文形制正常（无 `@` 残留案型）＝知悉零评；夹具读数件 `.scratch/` 随回执 gitignored 在册（`.gitignore:13` 实测命中）；
- 开闸（`ditout_cache.value→true`）＝另笔人工动作（CACHEON 先例 OPS 薄票）不入本票＝本签零开闸裁面。

### 窗内滚动补注（append·落件时点现算·非改写取证节）

- 本窗落件期间产品节点5 签笔 `bf78da6`（〔DITOUT节点5产品签〕`b58feabe` 入册·无条件签·2026-12-19）入链＝HEAD 滚至 `bf78da6`＝增量现算＝`git log --oneline 428bca3..HEAD` 恰 1 笔＝该文书笔·`git diff --name-only 428bca3..HEAD` 恰 1 枚＝`.collab/product/…节点5产品签-v1.md`＝零代码/测试/配置面含；
- 四关键码三方恒等对**新 HEAD 重算仍恒等**（取证一.4 值逐字不变）＝取证一～三结论零动摇；
- 产品节点5 签件 sha256 现读 `b58feabe1cb64efdce7efb8dadecf9700bbccd2c596eaef4c03a1876e46e1078`＝与其入册笔 message 自宣值 **恒等✓**＝其中点名「O-1 parity 册头 :333 文案级＝随收口滚正」与本席签二观察归置同判＝签集面更自足＝如实追加登记。

---

## 签二 · 集成验收结论 ＝ **通过（集成面判定成立·离线判据面口径）**

**结论声明：跨会话输入 hash 缓存命中机制载体三（split_rules `ditout_fingerprint` 指纹腿＋comfy_gateway 九腿代码分立实例＋`run_generic_ab`/`run_generic_tsplit` 两两分叉＋declaration `ditout_cache`/`ditout_cache_cap` 两枚附挂＋termdom/parity 随滚）并入网关现势整体——与三载体既有臂（CONDCACHE/REFLATENT/CACHEON 开闸收口态 `ca941e8b…`/`f7b03ea4…`/`34716728…`/`8f2a7347…`＝载荷父笔对拍恒等＝链内含）、REFWIRE/CONDENSEG 判定面（`7adcb7c9…`/`e33b9e07…`/`af8931ba…` 祖先链沿母票在册零触再证）**共存零互斥**：七守卫册两解释器独立复跑全绿与节点4 值逐册恒等＋三载体缓存根/锁/前缀/索引四面互零碰＋仓内 cache 面 git 零含（ditout 不落仓＝出厂关闸自证）＋**票面范围 vs 实际交付零偏差**（av 面不触/seed 全链/开闸另笔三要点对位绿）——集成面判定成立。**（离线判据面口径＝本票现网生效臂归换码窗＝差异如实注见观察节。）**

### 结论行 · 票面范围 vs 实际交付（范围零偏差三要点逐点对位）

1. **av 面不触**✓＝命中面闭集 `bridge == "img"` 代码现读双落点（comfy_gateway :1864 ab 路／:3205 tsplit 路）＝generic 链 av 桥六枚居候裁 J-2 甲案域外＝`_run_h3_three_leg` 禁动白纸（哈希钉 `ab56ef68`）与 `CACHE_CLASSES` av 家族行零触＝G-D6 40 枚恒等内含（节点4 判词在册）＝本窗现读闸面字面在场；
2. **seed 全链**✓＝票 §①-2 用户裁「key＝全输入链含 seed」实装对位：V 族逐键 `sort_keys` 全量入行（seed 天然在内）＋termdom 现跑点名行「D-b seed one-value change -> fp changes」「D-f widget-only diff (seed): structure_signature identical while ditout fp differs」「GD-b third pass seed changed: A/D 提交复现」三枚绿＝seed-in-key 闭合＝§2.4「剔 seed 语义拒绝」不触犯＝**剔 seed 永不做白纸零旁路**（产品范围签同判在册）；
3. **开闸另笔**✓＝出厂 `false`/`0` 三方恒等（签一取证一.6）＋ledger 零开闸笔＋CACHEON 收口态（载体一/二 value true 在岗＝`8f2a7347` 父笔链值在册）与载体三出厂 false 并存＝本票≠开闸票（产品节点5 签同判）＝开闸须另笔 OPS 薄票。

**范围结论一行＝票面交付范围（D→V img 桥两路 ditout 保温＋九腿＋两附挂＋tests 随滚·出厂关闸）与实际交付（载荷笔四码＋两册随滚）零偏差＝无超发无欠发；观察四枚归置见观察节＝不构成范围偏差。**

### 取证一 · 跨票载荷共存（同文件多载荷链内含·本席现算）

- 四枚被验码三方恒等（＝签一取证一同值再证）；`74d17f1^` 四枚＝`ca941e8b5441a955…`／`f7b03ea47b5da700…`／`3471672840464927…`／`8f2a7347bafe0340…`＝**CACHEON 开闸收口值逐字恒等**＝三载体共存起点零互碰（与节点4 §〇 链值恒等）；
- `registry_face.py` 及 REFWIRE/CONDENSEG 判定面沿祖先链在册（母票链值 `af8931ba…`/`7adcb7c9…`/`e33b9e07…`）＝G-D6 40 枚函数体哈希恒等点名内含（节点4 独立重算在册＝禁动白纸 `1099936c`/`ab56ef68`＋两载体全腿＋配方面零改）＝本窗不重采引用沿册；
- 写域互斥核对＝本票写域（四码＋tests/**＋returns）与历票写域交集＝同文件多载荷＝串行闸演出直证（leases.jsonl DITOUT 臂 `f00060e3` 恰一枚在位·历票臂各立）。

### 取证二 · 三载体缓存根互零碰＋仓内 cache 根盘面（本席现读）

- **代码面三族各立**＝根定义 :2144 `cache/reflatent_cache`／:2456 `cache/ditout_cache`／:2759 `cache/cond_cache` 三join各立；三锁 :2147 `_REFLATENT_LOCK`／:2459 `_DITOUT_LOCK`／:2762 `_CONDCACHE_LOCK` 各立零共锁；三前缀 :2153 `facade_lfp_`／:2465 `facade_dfp_`／:2768 `facade_cfp_` 各立；九腿名互斥零同名（节点4 现算在册）；
- **盘面三根互零碰**＝`data/comfy-split-leg/cache/` 现读三目录：`cond_cache/`＝3 项（`facade_cfp_6b56880f…` 两枚＋index.json＝载体一开闸后正常流量）／`reflatent_cache/`＝**空**／`ditout_cache/`＝**空**（零文件·`index.json` 不存在＝出厂零流量直证）；三根交叉前缀零命中＋全盘 `find -name "facade_dfp_*"`＝**空**＝ditout 保温件零落任何根＝缓存根互零碰盘面直证（O-3 空根目录沿两载体已登记口径）；
- **仓内 cache 根 git 面**＝`git ls-files data/`＝**0 枚**（`.gitignore:5 data/` 实测命中）＝cache 面全部运行时不落仓＝**仓内 git 可见 cache 根＝零含**（盘面 cond 一枚有流量＋reflatent/ditout 两空根）＝ditout 不落仓＝出厂关闸自证成立；三根名与锁名互零碰如上。

### 取证三 · 七守卫册独立复跑（本席现跑·仓根·anaconda 主跑＋cu130 双跑恒等）

```
selftest_termdom_rename        RESULT: 198 passed, 0 failed    ✓×2（exit 0＝基线 148 零回改＋50 新格；载体三 48 枚点名臂绿行在册＝「G-D 载体三命名点名臂 48 named present + zero red」；D-b/D-f/GD-b seed 三枚绿行现读）
selftest_comfy_split_parity    RESULT: 55 passed, 0 failed     ✓×2（exit 0＝P0 closed-set stage=4 恰 16 枚 missing=- extra=-＝P1 四钉逐枚 PASS 现读）
selftest_switchctrl            RESULT: 23 passed, 0 failed     ✓×2（exit 0）
selftest_proxy                 94/94 PASS                      ✓×2（exit 0＝心跳时序敏感格两解释器零红在场）
selftest_registry_consume      RESULT: 46 passed, 0 failed     ✓×2（exit 0）
selftest_consume_legs          17 checks, 17 green, 0 red      ✓×2（exit 0）
selftest_watch_guard_contract  RESULT: 22 passed, 0 failed     ✓×2（exit 0）
```

＝与节点4 判词在册七值（198/0·55/0·23/0·94/94·46/0·17/17·22/0）**逐册恒等**＝守卫面无衰变＝载荷笔 `74d17f1` 后（其后至 HEAD 仅判词/产品签文书笔）集成守卫面全绿＝跨解释器恒等两向对值；现跑 log 留痕＝`.scratch/QA-DITOUT-N56/ana_*.log`＋`cu130_*.log` 十四枚（gitignored·随回执面口径）。

### 取证四 · 输入链与引用件（哈希恒等·引用不重采）

- 节点4 判词件 `b3a984da…`（恒等✓）／票前复核件 `cf01232e1e3c5f02…`／QA 三签件之充分性签现读 `8c28935b23bef1ca…`＝与 QA 三签笔 `32665b8` message 自宣「充分性8c28935b」**恒等✓**＝引用链非口头；
- 28 枚独立重放三场读数件（节点4 `.scratch/QA-DITOUT-N4/`）归因桶 ab_img 12／tsplit_img 5／generic_av 6／passthrough 5／h3 0＝与票前基线逐桶恒等＝节点4 独立重放在册＝本窗引用不重采＝集成面 img 桥 17 枚命中面维度照登不预判收益（票面白纸沿册）。

### 集成面判定 · 观察沿册（不构成集成障碍·如实登记·归置四枚）

1. **O-1（parity 册头 :333 注释行残留过渡值 `0097bc82`）＝文案级＝归收口滚正登记**：本窗现读 parity 册 :333 注释行「tsplit 哈希滚值登记＝795897de→0097bc820cef 随注」＝`0097bc82` 系作废过渡值（现值＝`a300e05f`＝termdom 册内现值两解释器绿）＝居注释行非判据面（P1 钉本体＝blob 值正确）＝**登记为收口义务：随收口笔滚成「795897de→a300e05f」现值口径**（产品节点5 签同点名＝主理收口窗核对目）；不判红；
2. **O-2（fp None 计数系 COMFY_ROOT 解析环境差）**＝沿节点4 口径不复判＝防后续引用者把「7/17」当码面恒值；收益面待真实运行期素材在位兑现（票面白纸）；
3. **O-3（模块级空缓存根目录）**＝`ditout_cache/` 空根盘面现读在岗＝沿载体一 O-3／载体二 O-2 已登记口径不构成违例；
4. **O-4（工作树杂物 `nul` 一枚）**＝`?? nul` 本窗现读仍在＝零入链非本票写面＝**清洁窗候办**（本席不擅删·归主理清洁窗处置）；
5. 未换码＝集成结论覆盖面如实界定：现网 8188 门面 netstat 现读**无 LISTENING**（ComfyUI 实例 1101/3001 LISTENING 与本票零活体面无关）＝本集成结论＝**冻结码面（工作树=HEAD）离线集成面判定**；现网生效终证（开关缺省态现行为字节不变＋开启后命中路 D 段零提交活体直证）归换码窗＝票 §④ 四段部署流程独立票闸白纸＝本席不越闸不重采；开关缺省 false＝即便换码入场当日现行为亦字节级不变（G-D4 字节恒等臂＋GD-c0/c1/c2 绿在册）＝「换码≠开闸」两态分明；
6. `states.json` 本票 `state:5`＋ledger seq 219（`4→5`·grade_confirm null）已在册＝`5→6`/`6→完结` 归主理收口笔走账＝本席零触账本。

### 机械绿不凑签（席位纪律白纸）

本签输入面＝七守卫册两解释器独立复跑＋四关键码三方恒等＋链内含 blob 对拍（CACHEON 收口值四枚恒等）＋三载体根盘面互零碰直证＋出厂面值三方恒等＋引用链哈希自证；被验面对象含渲染结果类零涉及（本票验收格全离线夹具面＝活体臂归换码窗白纸）＝无需渲染取证工件节＝如实登记；**本签不以机械绿凑现网生效结论**＝现网生效面显式列为未证（归换码窗）＝不以七册全绿外推。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件一枚＝节点5 两枚签合一窗）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源/真表/配方缓存盘/三载体缓存根/申报面零触（只读哈希零写入）；`.scratch/QA-DITOUT-N56/` 仅现跑守卫册 log 十四枚随跑落位（gitignored 实测命中＝租约 returns 口径沿节点4 先例）；git 零写操作；**不 commit 不 push**；
- 同席多并发＝本窗 DITOUT 节点5 签字集单实例（qa-ditout-pre／qa-ditout-n4 各窗已闭不重叠）；本席不复判节点4 判词本体＝不自写自判沿册；
- 节点6 full-rollout 单签＝**未出**＝须等主理 5→6 走账后续单（形制沿 `.collab/audits/QA-CACHEON-节点6-FULLROLLOUT-v1.md` 先例＝另笔 `.collab/audits/QA-DITOUT-节点6-FULLROLLOUT-v1.md`）。

哈希链：
- 票面件 `116ab3381cdb64ff7c0b981f8fd3a7a6f110d8beadc080ee0c05967e4b81c44a`（＝租约 countersign/票头 P1 面值恒等✓）
- 节点4 判词件现值 `b3a984dac3ce7144a0b0a60dc60d9f13d245fc9ecffb5b08a954818f98429e13`（＝判词笔 message 自宣值恒等✓）
- 回执件现值 `ffc0a6b65a46752e0902e1b56908d85e04b21fac1fb0c8fb3d60c6c5a99f8fd0`
- 产品节点5 签件现值 `b58feabe1cb64efdce7efb8dadecf9700bbccd2c596eaef4c03a1876e46e1078`（＝入册笔 `bf78da6` 自宣值恒等✓）
- 票前复核件 `cf01232e1e3c5f02212fd80f38a8662f8411f1068093d8ba0b497a238b1af900`＋充分性签 `8c28935b23bef1cad7237a2c5e0012f776688e96b4fae0e6ef32059b24d931f7`（＝`32665b8` 自宣值恒等✓）
- 内核规格件现值 `76efb63bd2114c5e8ffa52cb67d7f6065201a10f6fcf530e57c5b54652265cbd`（＝母票链值恒等＝禁动面零触✓）
- 被验码 blob＝四枚三方恒等（`split_rules 6a297574…`／`comfy_gateway adf1c61f…`／`plugin_declaration.py 686cfd18…`／`plugin_declaration.json 98a243f6…`）＋P1 四钉咬合；链内含锚＝`74d17f1^` 四枚＝`ca941e8b…`/`f7b03ea4…`/`34716728…`/`8f2a7347…`（＝CACHEON 收口值恒等）
- 租约只读＝engineer 臂 `f00060e3d1f896f4…` 在位
- 现场锚＝开窗 HEAD `428bca3`（落件时 `bf78da6`）＋工作树 tracked 零脏（`?? nul` O-4 在册）＋`origin/main`＝`74d17f1`（载荷已推✓·文书笔 ahead 未推＝push 归主理）＋states.json state 5（功能）＋ledger seq 218 rejected 笔＋seq 219 `4→5` 在册＋8188 无 LISTENING（现读）＋三根盘面（cond 3 项/reflatent 空/ditout 空）

（QA 节点5 签字集两枚 · TK-FEAT-DITOUT-20261219-1 · 完·qa-ditout-n56·2026-12-19）

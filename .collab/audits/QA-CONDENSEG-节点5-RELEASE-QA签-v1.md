# QA 节点5 release-qa 签 · TK-DEF-CONDENSEG-20261218-1 · 2026-12-18

- 席位＝QA 新鲜实例（qa-condseg-n56）·节点5 签字集两枚之一（本件＝release-qa 签；集成验收结论签另件＝`.collab/audits/QA-CONDENSEG-节点5-集成验收结论-v1.md`；节点6 full-rollout 单签＝`.collab/audits/QA-CONDENSEG-节点6-FULLROLLOUT-v1.md`＝三枚同窗串行单实例）——节点4 判词（qa-condseg-n4·`c032236`）不在本窗自评面＝本席只出节点5/6 席位签＝不自写自判边界沿册
- 开窗锚＝HEAD `2c4ce5c`（〔CONDENSEG产品两签〕笔）·`git status --porcelain` 现跑＝tracked 零脏（仅 `?? gateway/plugins/.work/`＝节点4 判词 O-2 已登记之非本票残痕·本窗零触）·被验发布实体＝载荷笔 `533151a`（commit 时间现读＝2026-12-18 12:38:16 +0800）
- 红线遵守＝零 GPU 零活体零 key 零重启；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；真表/RoundAbout 真源零触；git 零写操作（只读 rev-parse/status/log/diff/hash-object）；本三签件记账归主理收口笔统一入链（沿 REFWIRE/REGCONSUME 先例＝本窗指令面同例）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋本席现跑读数＋账本只读现读）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5·aiohttp 3.8.5 在场可直跑守卫册＝与节点4 窗 cu130 3.13.11 系两独立解释器＝跨窗读数恒等反成双窗互证＝读数全部本席现跑现算＝不复用任何回执读数）

---

## 签面 · release-qa 签 ＝ **已签（对现码态发布放行）**

**签字声明：CONDENSEG-20261218-1 发布态抽核通过——发布实体（载荷笔 `533151a` 代码面）自载荷至现窗零漂移（载荷后十笔全落 `.collab/` 文书面·代码面零笔），三关键码 blob 三方恒等（payload=HEAD=工作树）＋parity 钉码咬合，票 §③ 验收格 G-C1~G-C5 全绿终态确认（节点4 判词在册＋本窗守卫册现跑增量），票面哈希链恒等在场。**（形制沿 REFWIRE 节点5 先例＝`.collab/audits/QA-REFWIRE-节点5-RELEASE-QA签-v1.md` 发布态抽核口径。）

### 取证一 · 零代码差分（git 现读·本席实算）

1. `git log --oneline 533151a..HEAD` ＝ **恰 10 笔**逐笔列名：`c032236`（节点4 判词笔）／`3567d96`（节点1-3 追签六枚）／`2030626`（产品交付签）／`826e468`＋`3d914bd`＋`feb6f03`（呈拍简报/卡链）／`e7ddcd2`＋`c98a579`（定级双复核判词）／`75153ca`（D-20261218-GRADING 用户裁定誊录）／`2c4ce5c`（产品两签）＝**全部追签/裁决/账本面文书笔**；
2. `git diff --name-only 533151a..HEAD` ＝ **恰 13 枚全部落 `.collab/`**（architect 席位签／audits 四枚／product 三枚／commitments 两枚／DECISIONS／inbox／node4 判词／drafts/SENTCHECK 另案维护薄票 draft＝治理面另案笔知悉列名·与本票零关）＝代码/测试/配置/数据面零含；
3. `git diff --stat 533151a..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py` ＝ **空输出**＋`git log --name-only 533151a..HEAD --` 同路径集＝**空**＝载荷后代码面零笔直证；
4. **三关键码 blob 三方恒等**（`git rev-parse <rev>:<path>` ＋ `git hash-object` 工作树现算）：
   - `split_rules.py`＝payload(`533151a`) `7adcb7c98affdc6f…` ＝ HEAD `7adcb7c98affdc6f…` ＝ 工作树 `7adcb7c98affdc6f…` ＝ **三方恒等**＋parity P1 钉现值现读（`selftest_comfy_split_parity.py` :75＝`7adcb7c98affdc6f4942b2f2677b5f94db710a0d`）＝**钉码咬合**（与节点4 链值、开工轮滚更面值逐字恒等✓）；
   - `comfy_gateway.py`＝三方恒等 `e33b9e07a536eee5…`＝REFWIRE 收口在册值＝本票零触直证（parity :203 同值钉在岗）；
   - `registry_face.py`＝三方恒等 `af8931ba2fcf4384…`＝REFWIRE 收口在册值＝零触（parity :215 同值钉在岗）；
5. 工作树 tracked 零脏＝无未入账代码改动＝发布实体无漂移直证（push 冻结沿主理在册）。

### 取证二 · 票 §③ 验收格全绿终态确认（引用节点4 件面值＋本窗现跑增量）

G-C1~G-C5 五格＝节点4 判词件（`.collab/audits/QA-NODE4-TK-DEF-CONDENSEG.md`·sha256=`4e46b83aaf415bba9b92170b1e8757b5bba9c58b6a29e680b70d0e9aff6e63f6` 本窗现读）逐格判定「通过」＋总判「可进节点5」＝本窗不重复全复跑（独立复跑面见签二集成件＝七册恒等再证）；本窗现跑增量＝守卫三册点名 **termdom 73 passed 0 failed／parity 55 passed 0 failed／consume_legs 17 checks 17 green 0 red（各 exit 0）**＋另四册（见签二）＝守卫面无衰变；P1 `split_rules` 钉＝HEAD blob 恒等（取证一.4＝钉码三方咬合再证）。

### 取证三 · 票面与状态面现读

- 票面 `.collab/tickets/TK-DEF-CONDENSEG-20261218-1-condseg-bridge-exemption.md` 现值 sha256＝`3bb129ac5ce91cda8433544403065f385fd8871840d782dba959d37df22f385d`＝与节点4 链值 `3bb129ac…` **恒等✓**＝票面自放行登记 append 后零改再证；
- 状态面只读现读：`states.json` 本票条目 `{"state": 5, "ticket_type": "缺陷"}`；`ledger.jsonl` 现读尾位＝seq **180**（`4→5`·kind=signoff·signs=[工程师交付签, QA审计签]·grade_confirm **P1**·severity_confirmed **true**·actor=state-transition.py·hash `5a3b2adf…`）＝**`4→5` 迁移笔已在册**（＝与 REFWIRE 窗差异如实注：该窗时 `4→5` 尚未在册归收口补账，本票已由脚本先行走账＝P1 生效面值＝D-20261218-GRADING 用户裁定在册＝定级归审计席＝本签不入定级裁面）；`5→6`/`6→完结` 迁移尚未在册＝如实登记＝归主理收口笔 `state-transition.py` 走账（沿先例形制＝非签面障碍）；
- 租约面只读现读：leases.jsonl engineer 臂 `8ddc9c05…` 三目在位（沿节点4 链值恒等）；
- 输入链五件现读闭合＝①节点4 判词总判「可进节点5」（`4e46b83a…`）＋②追签六枚 `3567d96`（架构三签 `af3085ec…`＋QA 三签 `203b49bf…` 链值恒等）＋③产品交付签 `8721e609…`＋④产品节点5 签 `bacff4e5…`＋范围签 `5a98e48b…`（`2c4ce5c`＝四目核销全达成无条件签）＋⑤定级 P1 生效链（双复核判词 `1c3c285b…`／`b67f8614…` 现读恒等＋`75153ca` 裁定誊录＋seq 180 机械在册）。

### 签面附带注记（不构成签面条件·如实登记）

- **换码窗＝未换码**：现网网关进程 pid 39540 现读 StartTime 2026-12-18 **12:02:30**（＝REFWIRE 换码笔在岗）早于本票载荷笔 `533151a` commit 时间 **12:38:16**＝CONDENSEG 码面**未入场现网进程**＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程＝上线臂归换码窗（四段部署流程独立票闸＝票 §④ 白纸在册＝上线闸归主理另窗）＝沿 REFWIRE 先例差异如实注（REFWIRE 窗含换码后活体终证＝本窗活体臂归换码窗登记不重采＝签二/签三同注）；
- 载荷笔形制缺陷一枚（commit 正文首尾 `@` 残留）＝节点4 判词 §七已登记＝候主理裁＝不入本签裁面；
- `feb6f03` 内 SENTCHECK 维护薄票 draft＝另案治理笔＝知悉列名零评。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件＋签二集成件＋签三 full-rollout 件＝三枚）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源/真表零触；`.scratch/` 未新建工作物（守卫册＝现跑只读零落盘新增＝用后无残留）；git 零写操作（记账归主理沿指令面）；不 commit 不 push；
- 同席多并发＝本窗 CONDENSEG 节点5/6 签字集单实例（qa-condseg-n4 节点4 窗已闭不重叠＝qa-condseg-grade/grade2 定级窗已闭不重叠）；本席不复判节点4 判词本体＝不自写自判沿册。

哈希链：
- 票面件 `3bb129ac5ce91cda8433544403065f385fd8871840d782dba959d37df22f385d`（＝节点4 链值恒等✓）
- 节点4 判词件现值 `4e46b83aaf415bba9b92170b1e8757b5bba9c58b6a29e680b70d0e9aff6e63f6`
- 回执件 `d5fd5cf81e0050178aff396f46e2a8872d5ceecff03f6a6b11e85c0eddf543a9`（＝节点4 链值恒等✓）
- QA 前置三签件 `203b49bfd8c7a6d43576fa1ef053f8bee71ecfeb59ce8093b7bc3d1242260479`（＝追签链值恒等✓）
- 定级双复核判词＝`1c3c285b6d43588f6ffc8634e9a36fc1b451ab54927293544ed20c3b1eaec2cc`／`b67f86146d16889f82efdf2690d5d3193737ad22cbd0856b1ca2e18fd75350d8`（＝呈拍卡/简报链值恒等✓）
- 产品交付签 `8721e609c8de19fee299edb62df7499941a13692910a1c0063c34b99c815d69b`／产品节点5 签 `bacff4e5dde31509befed9d5b217412949e5c2698873efad39bc3996438e25c7`／产品范围签 `5a98e48bd5239cf61820ab969fe2778e667ce4ffd1b598aa3b91a0723b53951d`（后两枚＝`2c4ce5c` 笔自宣值恒等✓）
- 被验码 blob＝`split_rules.py 7adcb7c98affdc6f…`（三方恒等＝P1 钉咬合）／`comfy_gateway.py e33b9e07a536eee5…`／`registry_face.py af8931ba2fcf4384…`（后两枚＝REFWIRE 在册值恒等＝零触）；文件体 sha256＝`6bef3bdc…`／`d7688824…`／`b253bfa0…`（＝节点4 链值恒等✓）
- 现场锚＝开窗 HEAD `2c4ce5c`＋工作树 tracked 零脏＋states.json state 5＋ledger seq 180 尾位（`4→5`·P1·severity_confirmed true）＋租约笔 `8ddc9c05…`＋pid 39540（12:02:30＝早于载荷 12:38:16＝未换码直证）

（QA 节点5 release-qa 签 · TK-DEF-CONDENSEG · 完）

# QA 节点5 release-qa 签 · TK-DEFECT-REFWIRE-20261217-1 · 2026-12-18

- 席位＝QA 新鲜实例（qa-refwire-n56）·节点5 签字集两枚之一（本件＝release-qa 签；集成验收结论签另件＝`.collab/audits/QA-REFWIRE-节点5-集成验收结论-v1.md`）——节点4 判词（qa-refwire-n4）不在本窗自评面＝本席只出节点5 席位签＝不自写自判边界沿册
- 开窗锚＝HEAD `52c32db`（〔REFWIRE补宣⑤落位〕笔）·`git status --porcelain` 现跑＝tracked 零脏（仅 `?? gateway/plugins/.work/`＝节点4 窗已登记之非本票残痕·零触）
- 红线遵守＝活体面仅零 GPU 触点（status 只读＋qwen 403 受理前拒＝见签二件）；账本（states.json/leases.jsonl/ledger.jsonl）零触零手改；票面零触；RoundAbout 真源只读；git 零写操作（只读 rev-parse/status/log/diff/rev-parse tree）；本三签件记账归主理收口笔统一入链（沿本窗指令面＝qa5/qa6 窗同例）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋本席现跑读数＋账本只读现读）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（本席自跑不采信任何回执读数）

---

## 签面 · release-qa 签 ＝ **已签（对现码态发布放行）**

**签字声明：release-qa 签＝REFWIRE-20261217-1 发布态抽核通过——发布实体（载荷笔 `69ddbda` 代码面）自载荷至现窗零漂移，票 §③ 验收格 G-W1~W6 全绿终态确认（G-W6 以补宣⑤落位新 sha 现算亲验终闭），票面/勘正件哈希链恒等在场。**（形制沿 REGCONSUME 节点5 先例＝`.collab/audits/QA-NODE5-SIGNS-REGCONSUME-20261217.md` 发布态抽核口径。）

### 取证一 · 零代码差分（git 现读·本席实算）

1. `git diff --name-only 69ddbda..HEAD` ＝ **恰 2 枚全部落 `.collab/`**（`architect/registry-consume-对表读数-20261217.md`＝补宣⑤落位笔 `52c32db`＋`audits/QA-NODE4-TK-DEFECT-REFWIRE.md`＝节点4 判词笔 `f9909ae`）＝代码/测试/配置/数据面零含；
2. `git diff --stat 69ddbda..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py` ＝ **空输出**；
3. 关键码 blob 对读（`git rev-parse <rev>:<path>` 现算）：`registry_face.py`＝`af8931ba…`／`comfy_gateway.py`＝`e33b9e07…`＝**payload(`69ddbda`)=HEAD(`52c32db`) 两方恒等**＋工作树 tracked 零脏＝三方咬合＝与节点4 判词件链值（§〇「载荷后现值」）逐枚恒等✓；
4. 工作树零脏＝无未入账代码改动＝发布实体无漂移直证（push 冻结沿主理在册）。

### 取证二 · 票 §③ 验收格全绿终态确认（引用节点4 件面值＋本窗亲验增量）

G-W1~W5 五格＝节点4 判词件（`.collab/audits/QA-NODE4-TK-DEFECT-REFWIRE.md`·sha256=`ed4d44c95c4632d2…` 本窗现读）逐格判定「通过」＝本窗不重复全复跑（独立复跑面见签二集成件＝六册恒等再证）；G-W6＝本窗**亲验终闭**（见取证三）。节点4 件现读值≠其 commit 笔内自值＝该件自 `f9909ae` 后未再改＝现读即登记面值（如实登记：节点4 件内未自钉本件 sha＝无可对旧值＝非漂）。

### 取证三 · 对表读数件新 sha 现算亲验＝补宣⑤落位亲证（必补项①销账直证）

- `.collab/architect/registry-consume-对表读数-20261217.md` 本席 `sha256` 现算＝**`f8080eeb917985cbbddea06874eae930eb7139ddd4957992312e75cdca948caf`**＝与 `52c32db` 提交笔自宣滚更面值 `38ee6b02→f8080eeb9179` **前缀恒等✓**＝节点4 链值旧值 `38ee6b025119dc79…`（勘正落位前）对位成立＝该件恰一次滚更（落位笔）非多轮漂改；
- **机械誊写核验（G-W6 哈希对对象）**＝本席现读对票面附录「勘正预拟文」段与该件 §四「补宣⑤滚更」引用块逐字对等（行级规范化尾空白后）：两块 sha256 均＝`275d49573b558011fb4aa074b33c17b0c98958e333f6b380971d7bc9cd0a25c1`＝**VERBATIM_MATCH＝True**（7 行对 7 行）＝票尾预拟文哈希对等白纸兑现；
- 三面值现读行（该件落笔注记）对码复核一枚：`registry_face.py` `_FIELD_TYPES` 现码含 `"references": dict` 第十一字段（现读 :74 在位✓）＝与勘正文「第十一入闸字段」面值一致；
- **G-W6 终闭＝节点4 总判必补项①销账直证成立**（落位笔 `52c32db` 在 HEAD 链上）。

### 取证四 · 票面与状态面现读

- 票面 `.collab/tickets/TK-DEFECT-REFWIRE-20261217-1-reference-wiring.md` 现值 sha256＝`eba44229bfb65663d1ebebbe9680727ec87ec24a3427974266c4bc503f501e5c`＝与节点4 判词链值**恒等✓**＝票面自放行笔后零改再证；
- 状态面只读现读：`states.json` 本票条目 `{"state": 4, "ticket_type": "缺陷"}`；`ledger.jsonl` 现读＝迁移笔至 seq 139（`3→4`·grade_confirm P2·severity_confirmed true）＋主理两条 lead_action（`164`/`165`＝节点4 绿落册＋观察量化采信）在位；**`4→5` 迁移笔尚未在册＝如实登记**＝本签时序前提系主理指令面派签（节点4 绿＝主理验收面已落 ledger）＝`4→5`/`5→6` 迁移登记归主理收口笔 `state-transition.py` 走账＝非签面障碍、构成收口笔应补账项（沿 REGCONSUME seq 133/134 先例形制）；
- 输入链三件现读闭合＝节点4 判词总判「可进节点5」＋必补项①销账（取证三）＋换码窗活体两枚证实（节点4 §四＋本席签二复跑）。

### 签面附带注记（不构成签面条件·如实登记）

- 缺陷账 DEF-LIVE-2 落账笔归主理收口登记（票头自宣沿册＝承载形制沿 DEF-LIVE-1 先例＝收口登记件内案型节）；
- stdout 无重定向观测缺口＝沿在册观察（票边界④白纸另案零触）；
- 定级 P2＝终裁已落（D-20261217-RATIFY ①用户追认＋ledger seq 139 `severity_confirmed: true` 机械在册）＝不入本签裁面。

## 席位申报与哈希链（本席现读实算 sha256）

- 写域＝`.collab/audits/`（本件＋签二集成件＝节点5 两件）；代码域/`docs/`/账本/票面/prd-design drafts/RoundAbout 真源零触；`.scratch/` 未新建工作物（夹具＝纯只读命令＋内存直调零落盘＝用后无残留）；git 零写操作（记账归主理沿指令面）；
- 同席多并发＝本窗 REFWIRE 节点5/6 签字集单实例（qa-refwire-n4 节点4 窗已闭不重叠）；本席不复判节点4 判词本体＝不自写自判沿册。

哈希链：
- 票面件 `eba44229bfb65663d1ebebbe9680727ec87ec24a3427974266c4bc503f501e5c`（＝节点4 链值恒等✓）
- 节点4 判词件现值 `ed4d44c95c4632d2a8e3c2aa8c28e34ad0de8f36b71b74accd9eeb20ef0a7671`（现读＝件内无自钉旧值可对＝如实登记）
- 对表读数件新现值 `f8080eeb917985cbbddea06874eae930eb7139ddd4957992312e75cdca948caf`（＝落位笔自宣值恒等✓；旧值 `38ee6b025119dc79…`＝节点4 链值＝恰一次滚更）
- 勘正文对等块 `275d49573b558011fb4aa074b33c17b0c98958e333f6b380971d7bc9cd0a25c1`（票面附录＝勘正件 §四 双端恒等＝VERBATIM_MATCH）
- 回执件 `79a033984eaee5cbc9a0371be2fda2f37734fa00dc24638bdcb3efff3eda7b75`（＝节点4 链值恒等✓）
- 前置三签件 `3e8bd1e30bbdfa27d937009cb0dd0246c01df7ac12165bd8132482ff7c9906df`（＝节点4 链值恒等✓）
- 被验码 blob＝`registry_face.py af8931ba…`／`comfy_gateway.py e33b9e07…`（payload=HEAD 恒等＋工作树零脏＝节点4 链值恒等✓＝零漂移再证）
- 现场锚＝开窗 HEAD `52c32db`＋工作树 tracked 零脏＋states.json state 4＋ledger seq 139（`3→4`·P2 确认笔）＋seq 164/165 lead 笔在位

（QA 节点5 release-qa 签 · TK-DEFECT-REFWIRE · 完）

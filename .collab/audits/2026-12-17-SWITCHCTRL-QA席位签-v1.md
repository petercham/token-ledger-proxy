# QA 席位签认件 v1 · TK-UNIGW-SWITCHCTRL-20261217-1（控制面基建）

- 席位＝QA（沈得严）·日期＝2026-12-17·本件居 `.collab/audits/`（本席写域）
- 被签票＝`TK-UNIGW-SWITCHCTRL-20261217-1`（released·节点4 独立验收总判通过＝`QA-NODE4-TK-UNIGW-SWITCHCTRL.md` 含追加判定段 DEF-LIVE-1＝设计内登记级·主理活体窗入界族 A/B 双向判别补采证成）
- 签认缘起＝票链推进状态机需补节点 1-3 的 QA 侧三签（本票节点 4 已先行独立验收＝见下追签声明）。
- 窄签认单＝只签三枚席位签，不重验代码；全部判据挂票面现读＋本席位既有判词件（节点4 窗＋追加窗）＋主理活体窗件。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读锚，沿节点4 判词同判在册）。

## 追签声明（白纸·如实注明）

**本三枚签为验收后追签**——节点 4 独立验收（总判通过）及其后 DEF-LIVE-1 追加定性、主理活体窗补采均已在册之后，本席于节点 1/2/3 迁移位补登 QA 侧签字＝**非时序原生签**（签时点晚于被签节点的历史发生点）；签字效力＝本席现读票面与既有验收证据后对三节点判据的追认，不冒充节点当期在场读数。迁移登记本身必经主理 B2 `state-transition.py` 走账——本席不碰 states.json、不手改账本。

## 三枚签（白纸·逐枚一句判据）

### 一、QA可验收性签（节点 1 离开·1→2）＝已签

票③验收节 AC-7~14 每枚均挂「命令＋期望读数」可机械判读——selftest 退出读数（`selftest_switchctrl.py` 全绿＋`selftest_termdom_rename.py` 路由册钉随滚）、具名 grep 命中计数、审计尾行 `json` 解析四键、`git diff` 空输出、401 报文逐字节对等——形制全部可机判无主观格，活体锚（AC-7/9/10 生产面臂＋闸三真机）归属边界（候主理换码窗）票面已白纸声明不混入可判面＝可验收性成立。

### 二、QA质量属性审计签（节点 2 离开）＝已签

本席节点4 判词件 C 段代码纯度审计（`git show --stat` 恰八枚落租约五目＋amend 两目零越界、deny 面 `git diff 2b463d8..HEAD` 空输出、parity 三钉 `git rev-parse` 现算逐枚恒等、夹具零仓内落盘 find 复验、h_prompt 既有语义 classify 假路逐字移入 else 零字节语义动）＋D 段 QA 自有黑盒探针 P1~P8（无 key 401 逐字节恒等、错体扩充七式 400 具名、审计四键 key_fp-only 零明文、写面/手改同源恒等两臂、页骨架零残占位、`.sw.tmp` 零残留）＝覆盖本票质量形制（写域闭集·闸单源·审计隐私·fail-open 先例沿册·热读守卫）无缺项。

### 三、QA充分性签（节点 3 离开）＝已签

守卫册与 AC 对应性充分——`selftest_switchctrl.py` 23 钉逐枚有 AC 落点（S1 缺省/归因臂、S2a/S2b/S2e→AC-10＋AC-14 附挂节形状闸、S3a/c/e/f→AC-11/AC-12、S4→AC-7、S5→AC-9、S6a/S6b→AC-13 行为面、坏 JSON last-good 不误翻）＋随滚两册（termdom 路由册 14→16 相对式＋parity P1 三钉滚更）覆盖随滚面＋邻面六册回归只增不减（51/0·16/16·67/0·92/92·26/26·53/53 复跑对拍恒等）＝AC-7~14 覆盖零缺口；DEF-1（AC-13 字面 grep 臂）经追加窗定性＝票面措辞缺陷（命中笔系 ANCHOR 前既有 prose 注释·修字面即触票自设禁动面两白纸自斥），其验收本体行为命题已由 S6a/S6b 零调用位＋`git diff monitor/` 零差分＋admin.js 唯一 fetch 钉死写面三读数支撑为真＝措辞面归开票侧勘正，不削弱守卫册对 AC 命题面的充分性。

## 三签效力边界（白纸）

- 本三签＝QA 侧节点签字输入件；判词归签字席、收口（登记＋DECISIONS＋MANIFEST＋APIDOC 随滚＋DEF-1/AC-7 措辞勘正落笔）归主理/架构/产品笔，本席不代改票面；
- DEF-LIVE-1＝设计内登记级（追加判定段定性①两析取·E1~E5 证据链在册）不构成三签回撤输入；OBS-1（写面整档重排×parity P1 钉）OPS 薄票裁定沿册、OBS-2/OBS-3 登记级沿册，均不改变充分性结论；
- 同席多并发＝节点4 窗与追加窗均为已完成历史窗，本窗为签认单实例；票体四字段与既有判词件零回改。

## 席位申报与哈希链

- 本席写域＝`.collab/audits/`（本件）＋commit 记账；代码域/`docs/`/账本/`prd/design drafts` 零触；commit 自决记账前缀＝〔QA-席位签-SWITCHCTRL〕；push 不做（沿主理冻结）。
- 现读输入面 sha256（本席实算）：
  - 票面 `.collab/tickets/TK-UNIGW-SWITCHCTRL-20261217-1-control-plane-infra.md` ＝ `a1923d03dcc5feab5b9dad340efded4cfc82392295151df79dd4908ae3aab2f1`（＝节点4 判词现读复算恒等✓）
  - 判词 `.collab/audits/QA-NODE4-TK-UNIGW-SWITCHCTRL.md`（含追加判定段）＝ `a714717f5d1c0bca13f7868ec4d8f5d9c0e8964c010a8878069b9458bd8ee54c`
  - 主理活体窗 `.collab/audits/主理验收窗-SWITCHCTRL活体-20261217.md`（含补窗段·现值）＝ `e72896a808ed36f866ee0df7a9066a0ad5e2eb901ada3d1962ab837693492ac5`（追加窗当时读值 `098c897b…` 系补窗段入场前哈希＝append 后滚更＝正常）
- 现场锚＝HEAD＝`25769e7`（〔产品签认-SWITCHCTRL〕笔·工作树 tracked 零脏于本票面）；载荷笔 `2ab608e`／回执笔 `759cfd9`／ANCHOR 前笔 `2b463d8` 沿判词件在册。
- 本签认件＝落盘后由 commit 笔承载（账本增量登记面·全量对账真相源＝git 提交链）。

（QA 席位签认件 v1·完）

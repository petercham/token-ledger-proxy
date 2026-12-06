# QA-CLOSE-20261206-GPUSPLIT-RELEASE · OPS-1206-GPUSPLIT 收口闸 QA 席四件（节点5 发布态）

- 日期：2026-12-06 · 席位：QA（收口闸·简短登记件）· 载体：租约段＋B5
- 对象：票 `OPS-1206-GPUSPLIT` 迁节点5（发布态）· 施工 commit `6c04404`＋`03201db`
- 判据实体＝验收件 `QA-ACCEPT-20261206-GPUSPLIT.md`（sha256 `e00703ab60c32f4d1e6f7566966a543121a080c588ebd95d580410eb816a33ac`），引用不复跑。

## 一、release-qa签

现读：`git status -sb`＝`## main...origin/main`（无 ahead）；HEAD＝origin/main＝`18c548f`（本地即远程）；`git merge-base --is-ancestor` 对 `6c04404` 与 `03201db` 双双为真＝两笔施工 commit 均在远程链内；`git diff 03201db HEAD -- monitor/ gateway/ tests/ CHANGELOG.md MANIFEST.md | wc -l`＝**0**＝冻结后远程新增笔零代码面漂移；`git log -1 -- monitor/monitor.js tests/selftest_monitor.py`＝`6c04404`、`git log -1 -- CHANGELOG.md MANIFEST.md`＝`03201db`＝四面发布实体即施工笔零漂移。

**签字声明：release-qa签：OPS-1206-GPUSPLIT 发布态抽核通过**——push 冻结现读确认，发布实体无漂移。

## 二、集成验收结论

引用验收实体 §一（e00703ab…）：本席亲跑五套＋watchdog 旁证全绿——selftest_monitor **72/72**、proxy **46/46**、gateway_status **18/18**、registry **6/6**、daily_report **15/15**、watchdog **35 passed, 0 failed**，退出码均 0，与回流申报逐项对账一致；各套独立进程同 ANCHOR 同被测链跑，③-5 禁动面（gateway/monitor_ext.py/css/ext.js/html）diff=0 承载契约面零触碰，tests 面 0 deletions＝既有断言互扰零面——五套＋旁证套间无相互破坏。

**签字声明：集成验收结论：OPS-1206-GPUSPLIT 五套＋旁证套间无相互破坏，集成面通过**。

## 三、引用继承

链上逐件 sha256sum 现读：票 `104dd17bc53409b4950c4ec859ead3801f04f79dc51d956bf4cbd646ed922bab`（＝票面/回流/验收登记值）← 回流 `6cbdd99f145949976ef654a42cd94bcc0bf40f5847be0be2a02c6eb51f371e07`（＝验收实体哈希链段引用值）← 验收 `e00703ab60c32f4d1e6f7566966a543121a080c588ebd95d580410eb816a33ac`（＝收口指令引用值）＝三段链完整 ✓。票 :8 两枚引用可解引用：输入件 `.scratch/intake-20261206-gpuemph.txt` 现读 sha256＝`3ae1275ad4d477f388e21b6f71fa46c7aac57245c5f2d4c3905b599b117c8678`＝票面登记值 ✓；规格件 `.collab/drafts/PRD-20261206-GPU-CARD-LAYOUT.md` 现读 sha256＝`b9b1874ec019da286c695ebd988da43f0e9170a27bf175f14166789ab7cde271`、14,312 字节＝票面登记值（哈希＋字节数双对）✓。

**签字声明：引用继承确认：OPS-1206-GPUSPLIT 哈希链（票 104dd17b… ← 回流 6cbdd99f… ← 验收 e00703ab…）三段完整，票内 INTK-0045 输入件与产品规格件引用均可解引用，通过**。

## 四、full-rollout（QA按声明判据单签）

租约段灰度判据三面读数在册（验收实体 §一/§三）：① `python tests/selftest_monitor.py` 72/72 PASS 退出码 0（≥68/68 ✓）；② ③-4 四套回归全绿退出码均 0；③ ③-5 禁动面 diff=0——测试环境判据、不依赖换脑与在岗服务，判据满足。

**签字声明：full-rollout（QA按声明判据单签）：OPS-1206-GPUSPLIT 按票内声明判据单签通过**。

## 哈希链

- 票 `104dd17bc53409b4950c4ec859ead3801f04f79dc51d956bf4cbd646ed922bab`
- ← 回流 `6cbdd99f145949976ef654a42cd94bcc0bf40f5847be0be2a02c6eb51f371e07`
- ← 验收 `e00703ab60c32f4d1e6f7566966a543121a080c588ebd95d580410eb816a33ac`
- ← 本件 sha256：见落盘实算（随投递消息报值）

—— QA 席 · 收口闸四件 · 2026-12-06 · 零写入纪律：本席本轮仅新落本件（`.collab/audits/` 写域内追加），代码域/票面/回流面零触碰，全程 git 只读＋哈希现读。

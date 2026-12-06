# QA-CLOSE-20261206-GPUOVERFLOW-RELEASE · OPS-1206-GPUOVERFLOW 收口闸 QA 席四件（节点5 发布态）

- 日期：2026-12-06 · 席位：QA（收口闸·简短登记件）· 载体：租约段＋B5
- 对象：票 `OPS-1206-GPUOVERFLOW` 迁节点5（发布态）· 施工 commit `0e1b9fd`＋`6f35c2c`
- 判据实体＝验收件 `QA-ACCEPT-20261206-GPUOVERFLOW.md`（sha256 `eea9e828c262545480339edfc4b4c0971de5d3e4ae5799531fc4fff6558027c2`），引用不复跑。

## 一、release-qa签

现读：`git status -sb`＝`## main...origin/main`（无 ahead）；HEAD＝origin/main＝`1164d8f`（本地即远程）；`git merge-base --is-ancestor` 对 `0e1b9fd` 与 `6f35c2c` 双双为真＝两笔施工 commit 均在远程链内；`git diff 6f35c2c HEAD -- monitor/ gateway/ tests/ CHANGELOG.md MANIFEST.md | wc -l`＝**0**＝冻结后远程零代码面漂移；四面 `git log -1` 各指回 0e1b9fd／6f35c2c（monitor.js 仍＝6c04404＝GPUSPLIT 旧笔＝js 未被本票触碰的发布面辅证）＝发布实体即施工笔零漂移。

**签字声明：release-qa签：OPS-1206-GPUOVERFLOW 发布态抽核通过**——push 冻结现读确认，发布实体无漂移。

## 二、集成验收结论

引用验收实体 §一/§四（eea9e828…）：本席亲跑五套全绿——selftest_monitor **73/73**、proxy **46/46**（首轮红经现场取证归因＝selftest 残留孤儿进程劫持测试端口 18080/18787，清理两枚自测残留后两轮复绿；环境态非代码态，与架构席 3/3 红同根因对账一致）、gateway_status **18/18**、registry **6/6**、daily_report **15/15**，退出码均 0；各套独立进程同 ANCHOR 同被测链跑；③-2 js 整件 diff=0＋③-6 邻面 diff=0 双机检承载 GPUSPLIT 全锁面与契约面零触碰——五套套间无相互破坏，集成面成立。

**签字声明：集成验收结论：OPS-1206-GPUOVERFLOW 五套套间无相互破坏，集成面通过**（环境竞态一枚已归因闭结＋健康账素材入观察）。

## 三、引用继承

链上逐件 sha256sum 现读：票 `f50471df33894cf1954f3d9a7a5592b21ee2ba79addcc0101554db4e5d1e805e`（＝票面/回流/验收登记值）← 回流 `ac34fac0293ddc2faaa6f5118858d2168a6f90703ae02f34d0dd91566ecc1702`（＝验收实体哈希链段引用值）← 验收 `eea9e828c262545480339edfc4b4c0971de5d3e4ae5799531fc4fff6558027c2`（＝收口指令引用值）＝三段链完整 ✓。票 :8 引用可解引用：输入件 `.scratch/intake-20261206-gpuoverflow.txt` 现读 sha256＝`9169e1d1474d5a2043afdc34fc4e38a16c382b29bae84c41b38d4391e4a647e4`＝票面登记值 ✓。

**签字声明：引用继承确认：OPS-1206-GPUOVERFLOW 哈希链（票 f50471df… ← 回流 ac34fac0… ← 验收 eea9e828…）三段完整，票内 INTK-0057 输入件引用可解引用，通过**。

## 四、full-rollout（QA按声明判据单签）

租约段灰度判据四面读数在册（验收实体 §一/§二）：① `python tests/selftest_monitor.py` 73/73 PASS 退出码 0（≥73/73 ✓）；② ③-5 四套回归全绿退出码均 0（proxy 经孤儿清理归因后 46/46 两轮复现）；③ ③-2 js diff＝0；④ ③-6 后端/真源/退役面 diff＝0——测试环境判据、不依赖换脑与在岗服务，判据满足。

**签字声明：full-rollout（QA按声明判据单签）：OPS-1206-GPUOVERFLOW 按票内声明判据单签通过**。

## 哈希链

- 票 `f50471df33894cf1954f3d9a7a5592b21ee2ba79addcc0101554db4e5d1e805e`
- ← 回流 `ac34fac0293ddc2faaa6f5118858d2168a6f90703ae02f34d0dd91566ecc1702`
- ← 验收 `eea9e828c262545480339edfc4b4c0971de5d3e4ae5799531fc4fff6558027c2`
- ← 本件 sha256：见落盘实算（随投递消息报值）

—— QA 席 · 收口闸四件 · 2026-12-06 · 零写入纪律：本席本轮仅新落本件（`.collab/audits/` 写域内追加），其余零触碰，全程 git 只读＋哈希现读。

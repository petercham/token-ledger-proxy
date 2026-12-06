# QA-CLOSE-20261206-PORTPREFLIGHT-RELEASE · OPS-1206-PORTPREFLIGHT 收口闸 QA 席四件（节点5 发布态）

- 日期：2026-12-06 · 席位：QA（收口闸·简短登记件）· 载体：租约段＋B5
- 对象：票 `OPS-1206-PORTPREFLIGHT` 迁节点5（发布态）· 施工 commit `b481f2f`（tests＋登记单笔）
- 判据实体＝验收件 `QA-ACCEPT-20261206-PORTPREFLIGHT.md`（sha256 `12b497ad8a71367958441531517a45fd372e180482557b2858e3c7a2077f47e8`），引用不复跑。

## 一、release-qa签

现读：`git status -sb`＝`## main...origin/main`（无 ahead）；HEAD＝origin/main＝`0699d7c`（本地即远程）；`git merge-base --is-ancestor b481f2f origin/main`＝真＝施工 commit 在远程链内；`git diff --name-only b481f2f HEAD -- tests/ gateway/ monitor/ CHANGELOG.md MANIFEST.md`＝**空**＝冻结后远程零代码面漂移；`git log -1 -- tests/selftest_proxy.py`＝`b481f2f`＝发布实体即施工笔零漂移。

**签字声明：release-qa签：OPS-1206-PORTPREFLIGHT 发布态抽核通过**——push 冻结现读确认，发布实体无漂移。

## 二、集成验收结论

引用验收实体 §一/§二/§三（12b497ad…）：本席亲跑主套 **47/47**＋四回归全绿（73/73、18/18、6/6、15/15，退出码均 0），③-5 假占用拦截独立复跑两面成立（0.53s/0.87s 快耗界＋标记＋释放转真＋续跑 0），③-9 跑毕端口 LISTENING=0 两次亲读；五套同 ANCHOR 同被测链独立进程跑，③-2 邻面 diff=0 承载网关/前端/其余四套零触碰——套间无相互破坏。活证与观察沿实体在册：本席中断轮孤儿→新闸门起测即拦＝机制正向活证；跨席位并发抢端口窗口一次照登（预检只保起测瞬间＝票面已登记敞口，串行闸纪律执行面，入健康账非红项）。

**签字声明：集成验收结论：OPS-1206-PORTPREFLIGHT 五套套间无相互破坏，集成面通过**（并发窗口观察项如实随签入健康账）。

## 三、引用继承

链上逐件 sha256sum 现读：票 `51b15b49de4a82349a6ac137b1c48eb35bdb9cc196ed79f63e2aa34288231594`（＝票面/回流/验收登记值）← 回流 `3be6d6fecda31018785fce884680891fd260a6e43a3ec0913c24aa2bad5eb602`（＝验收实体哈希链段引用值）← 验收 `12b497ad8a71367958441531517a45fd372e180482557b2858e3c7a2077f47e8`（＝收口指令引用值）＝三段链完整 ✓。票 :8 引用可解引用：输入件 `.scratch/intake-20261206-selftest-port.txt` 现读 sha256＝`1c8cf76fbc5943f93ddd67727e7cf1e0719ac2198818dfdb95512960a423c3db`＝票面登记值 ✓；票 :9 缺陷现场实体引证＝QA-ACCEPT-20261206-GPUOVERFLOW.md（blob `b46f7738…`／63 行——本席可验收签轮 git hash-object 现读对上）✓。

**签字声明：引用继承确认：OPS-1206-PORTPREFLIGHT 哈希链（票 51b15b49… ← 回流 3be6d6fe… ← 验收 12b497ad…）三段完整，票内 INTK-0065 输入件与 QA 取证实体引证均可解引用，通过**。

## 四、full-rollout（QA按声明判据单签）

租约段灰度判据四面读数在册（验收实体 §一/§二）：① `python tests/selftest_proxy.py` 47/47 PASS 退出码 0（≥47/47＋两枚新名 PASS 在场 ✓）；② ③-5 独立拦截复跑成立（本席第二席跑法 A/B 双面）；③ ③-2 邻面 diff＝0；④ ③-9 端口零残留（LISTENING=0 两次亲读）——测试环境判据、不依赖在岗服务，判据满足。

**签字声明：full-rollout（QA按声明判据单签）：OPS-1206-PORTPREFLIGHT 按票内声明判据单签通过**。

## 哈希链

- 票 `51b15b49de4a82349a6ac137b1c48eb35bdb9cc196ed79f63e2aa34288231594`
- ← 回流 `3be6d6fecda31018785fce884680891fd260a6e43a3ec0913c24aa2bad5eb602`
- ← 验收 `12b497ad8a71367958441531517a45fd372e180482557b2858e3c7a2077f47e8`
- ← 本件 sha256：见落盘实算（随投递消息报值）

—— QA 席 · 收口闸四件 · 2026-12-06 · 零写入纪律：本席本轮仅新落本件（`.collab/audits/` 写域内追加），其余零触碰，全程 git 只读＋哈希现读。

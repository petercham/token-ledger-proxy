# QA 节点4 独立验收判词 · OPS-1214-NEEDLE（版本针滚更 rev17y→rev17z·维护薄票）

- 验收席＝QA 分票席位（沈得严·qa-needle-accept 新实例）·全臂当轮现跑禁抄回执
- 施工笔＝`7929ea3`（唯一施工笔·parent `5cce918`）；判词窗链顶现读＝`784997a`（OBSFIX 收口笔 `4482297` 之后另有 VRAMDOM draft 笔＝登记面零代码触＝不影响本判）
- 票面真源＝`.collab/tickets/OPS-1214-NEEDLE-version-needle.md` blob `5e4da3e4f45b015e569654be2a0c1a94cb2f71b1` 现跑对钉成立（含 rev-1 宽窗随修／rev-2 租约段）
- 租约对钉＝leases.jsonl 现跑 tail 末行直证：ts 2026-12-14T04:11:21Z·ticket_id OPS-1214-NEEDLE·seat engineer·path_globs ["gateway/collector_proxy.py","tests/**","CHANGELOG.md","MANIFEST.md"]·hash `efb0b4e8285805f9…`·countersign architect:d9e6277ce46b2d72
- countersign 独立复算＝sha256("OPS-1214-NEEDLE")[:16]＝`30c33db8a3d9e468`／含后缀 "…-1"＝`d9e6277ce46b2d72`＝两值同码现跑✓
- 施工回执件＝`.collab/returns/engineer/OPS-1214-NEEDLE-施工回执-v1.md`（判词窗已随主理 OBSFIX 收口笔 `4482297` 入链·只读消费·本件读数为真源）
- 纪律自报＝本席全程只读（零改码零 add 零 commit 零 push）；只读夹具＝`/tmp/obsfix_needle_*.log` 四份运行日志（非仓内·不产 scratch）；现网 8080（pid 42748）零触。

## 总结论

**红 0 · 黄 1 · 备注 5 · 放行（收口门绿）**

- 绿计数＝12（V-1…V-12）
- 黄计数＝1（Y1）
- 备注计数＝5（N1…N5）

## 验收臂逐枚读数（全当轮现跑·禁抄回执）

- **V-1 主臂两环境**＝repo 树现跑 `python tests/selftest_proxy.py`（3.13.14）＝**94/94 PASS exit 0**；`.venv/Scripts/python.exe`（3.11.5）＝**94/94 PASS exit 0**；判词窗后 HEAD 面（含 OBSFIX 收口登记面）补跑＝**94/94 exit 0**（登记面零触码面直证：`7929ea3..HEAD` 代码域 diff 行数＝0）。首跑一枚 port-preflight 环境红归因＝18080 TimeWait 残窗（pid 19484 已散·Get-NetTCPConnection 现读 15 枚 TimeWait 零 LISTEN）＝等窗复跑即绿＝环境残窗非码缺陷（CONSUME/OBSFIX 同款先例在册）。
- **V-2 新针断言直证复跑**＝③-8 keydist rec 两环境读数现读＝`counts={'rev17y': 0, 'rev17z': 1, 'fam': 1}`✓；④-8 keyauth law-verbatim rec 读数＝`rev17y': 0 / rev17z': 1`✓；④-7 KEYSYM 编码守卫＋③-7 六面编码守卫两 rec 两环境 PASS（per-file 六枚 True 直读）＝旧针退场计数 0 直证＋两编码守卫复绿。
- **V-3 面单 exact**＝`git show --name-only 7929ea3`＝恰五枚＝CHANGELOG.md／MANIFEST.md／gateway/collector_proxy.py／tests/selftest_proxy.py（四枚 exact⊆票 §②写集）＋tests/selftest_consume_legs.py（随修枚具名·落裁 b 授权在册＝DECISIONS CONSUME-BUMPADJ 节 :629 在场）＝票本体笔零（票面 blob 恒等 `5e4da3e4`＝施工席票面零笔直证）。
- **V-4 V3 单行性**＝`git diff --numstat 8c88699..7929ea3 -- gateway/collector_proxy.py`＝**1 1**✓；`git diff -U0` hunk 恰一取一舍＝只含 GATEWAY_VERSION 一行✓；:162 现读＝`GATEWAY_VERSION = "rev17z"`＋行尾注释沿 GATE 先例句式追加 CONSUME 语义段✓；:939 读取腿现锚在场（`"version": GATEWAY_VERSION,`）＝diff 零触✓。
- **V-5 V4 禁动面**＝受限 diff `8c88699..7929ea3`（gate_registry／plugin_bootstrap／plugin_registry／observability_container／keyauth／monitor／config.json／data／data-defs／docs）＝**0 行**✓；blob 恒等现跑＝`bdf90652`／`c6dad5dc`／`324e91c5`／observability **`a7a335ac`/129 行**（OBSFIX 载荷后现钉＝开工 ANCHOR 现值为准沿派工白纸）／keyauth `148bc0d3` 两侧恒等✓。
- **V-6 V5 邻面三册两环境**＝selftest_observability_container **22/22**×两环境（去重后新基线）＋selftest_gate_registry **8/8**×两环境＋selftest_consume_legs **8/8**×两环境＝全 exit 0✓。
- **V-7 C8 随修钉对拍**＝consume_legs :75 现读＝proxy 钉 `86995707d0f4f3e8ba499ad7ab11ae4073043116`/2651＝与完工笔后现跑现算值（`git ls-tree 7929ea3`＝86995707／`git show | wc -l`＝2651）**恒等对钉✓**；随修语义注一行具名在场（:74 注释＝S-1 换码后现跑现算＝零回改承诺对象＝DEC-HOST 落裁 b 授权）✓；其余四枚钉（gate bdf90652／reg 324e91c5／hook d66a46bd／obs a7a335ac-129）原位零触✓；行数 2651 不变✓。
- **V-8 V6 仓根受版本文件计数恒等**＝ANCHOR `8c88699` 现跑＝**12**（只数文件）＝完工笔面现跑＝**12**＝恒等成立✓（票面钉 11 历史面差照登见 N1）。
- **V-9 V0 排程闸复盘**＝主判据宽窗回溯现跑 `git log --oneline -12 8c88699`＝OBSFIX 字样命中 6 行＝首尾含〔TK-UNIGW-OBSFIX-20261214-1〕施工笔 `8c88699` 自身＝**命中即过**✓（rev-1 N=12 形制）；第二句并列判据＝开工时点（12:37-12:40）`.collab/audits/` 仅票前复核命名件在场、收口登记命名件 `收口登记-TK-UNIGW-OBSFIX-20261214-1.md` 落盘于 12:53（判词窗现跑 stat 直证）＝开工当刻未落＝回执照登现值＋派工白纸「主判据命中即过」＝合规✓；**O4 人检面两处＝回执具名读数（§一.2）＋本件复跑消费＝两处在场即闭**✓；排程实质＝rev17z 一次带两载荷对读成立（`8c88699`/`684e99a` 两枚 OBSFIX 载荷笔均为 `7929ea3` 祖先＝merge-base 现跑✓）。
- **V-10 违纪笔复核**＝reflog 现跑链＝f587f28（首笔·单枚）→ fba9efa（`commit (amend)`＝违纪枚）→ `reset: moving to 5cce918` → 7929ea3（重做枚）＝违纪路径与自报吻合✓；**离链无孤儿**＝f587f28／fba9efa 不居任何 ref 可达（`git branch -a --contains` 空＋`git log --all` 零命中现跑）＝链上 NEEDLE 施工枚恰一枚 `7929ea3`（`5cce918..7929ea3` 现跑）✓；**「原笔未 push 零外泄」直证**＝`git merge-base --is-ancestor fba9efa origin/main` 现跑＝非祖先（违纪枚仅 dangling 居本地 reflog＝不入 origin 链）✓；`7929ea3` 全消息 at-sign 计数＝**0**／反引号＝**0**✓；subject 前缀〔OPS-1214-NEEDLE〕✓；Refs 三钉照登（CONSUME-BUMPADJ 落裁1／CONSUME-CLOSED 后继点名行／countersign 族体＋含后缀）✓；重做枚纪律面＝五枚一次 add 一次 commit 形制成立（单 commit 恰五枚）✓（措辞面差异见 N3）。
- **V-11 登记面编码现跑**＝CHANGELOG.md 工作树面＝BOM=True·CRLF 449·loneLF **0**（HEAD 面 449 行＝444+5 行数对拍✓）；MANIFEST.md＝BOM=False·CRLF 878·loneLF 0（完工笔面 871 行＝864+7✓）＝④-7/③-7 守卫内含互证✓。
- **V-12 回执对拍＋S-2 结构面对等**＝回执自报 V0-V6 读数与本席真源读数逐枚同值（94/94×两环境·五枚·1/1·禁动面空＋blob·邻面三册·12=12）；`git show 7929ea3 -- tests/selftest_proxy.py` 现读＝两 rec 只滚针值＋断言两枚随滚＋注释链追加一行＋描述行随登句＝**断言本体结构零变**（随钉非加格）＝94 格 tally 恒等直证✓；selftest_proxy 行数 3265→3266（净 +1＝注释链追加行）合理✓。

## 黄（需处置·不阻断收口）

- **Y1 consume_legs 随修注行引入 CRLF 混线（形制漂移·本票引入）**＝`tests/selftest_consume_legs.py` 原面（ANCHOR `64eed8e`）＝noBOM＋**纯 LF**（CRLF 计数 0 现跑）；完工面＝:74 随修语义注行行尾变 `\r\n`（first CRLF 定位现跑＝line 74）＝489 行中 1 枚 CRLF＝纯 LF 文件内混入单枚 CRLF 行。该册不居 ③-7/④-7 编码守卫六枚钉面＝两环境 8/8 绿不受影响＝零功能影响；但属本票随修笔新引入的形制污染（形制沿六面文件同一纪律口径）。处置建议＝收口笔或后续微笔单行滚回 LF（一行 replace＝不构成加笔面扩枚）＝登记级不判红（票面未钉该册编码判据＝写集内形制缺陷走黄登记）。

## 备注（入案不阻断）

- **N1 V6 钉值口径差照登**＝票面 :47 钉 11＝开票轮历史面值；现跑 ANCHOR＝完工＝**12 恒等成立**（V-8）；MANIFEST 2.57 节题字面「仓根受版本文件 11 恒等」与现跑 12 不符＝登记面措辞漂移一行入案（恒等判定对象＝两现跑值互等＝判定不触；节题数字建议收口笔顺手对齐照登现值）。
- **N2 开工 ANCHOR 值漂移**＝回执 §自报开工 ANCHOR＝`8c88699`（开工当轮现读）；首笔 f587f28 实际 parent＝`5cce918`（reflog HEAD@{5} 直证＝主理落账笔 12:37:34 在席间落链）＝V2 面单恰五枚需以 `5cce918..7929ea3` 起算才净（以 8c88699 起算混入三枚他笔）＝回执 §三 V2「ANCHOR..完工笔＝恰五枚」实际消费的是单枚口径（`git show` 面单）＝无实害＝登记级：开工 ANCHOR 覆写条款在岗但回执未随登漂移一行。
- **N3 违纪笔措辞与树面差**＝回执/消息自报「reset-soft **同内容**重做为唯一笔」＝现跑核 `git diff fba9efa 7929ea3`＝重做枚较违纪枚**多含三枚**（CHANGELOG／MANIFEST／consume_legs＝违纪枚仅两枚＝重做枚补齐五枚一次落链）＝链面比原枚更合规＝违纪枚从未在链未入 origin（离链直证 V-10）＝「同内容」措辞不精确如实入案＝处置实质（沿 CONSUME 先例＝reset-soft 重做＋不静默登记）合规＝登记级。另注：违纪枚 fba9efa 消息含「零 amend」自相矛盾字样＝重做枚消息已改为如实登记＝不入现势链。
- **N4 换码窗工序归 ops**＝rev17z 现网对读（/capabilities 自报＋三载荷同窗）归用户重启 8080 时点＝票面白纸＋派工文书令＝登记级不判红；判词窗现网 8080（pid 42748）在场运行＝仍为 rev17y 现势＝本席零触；重启后对读＝ops 工序另笔承接。
- **N5 读数注**＝两环境日志 `grep -c '^PASS'`＝95 行 vs 册 tally「94/94」＝差一行＝preflight 子进程臂（fake occupant 子自测）PASS 行混入行计数＝册内 rec 计数以官方 tally 94 为准（与票面 94 格钉一致）＝读数口径注记非缺陷。

## 纪律面直证

- 本席只读＝`git status` 判词前后面差分仅本判词件（untracked）＝零改码零 add 零 commit；不 push（origin 现势含施工笔系主理 OBSFIX 收口轮后 host 行为＝非施工席违纪面＝入案与否不触本判）。
- claim 登记表零引用＝本判词工件不引用 claim-register 内主张＝投递前对账槽行不适用＝如实申报（沿票面 §五行同款口径）。

## 移交项（登记·非判据）

- Y1 单行滚回 LF→主理收口笔顺手处置（一行 replace）。
- N1 MANIFEST 节题「11」措辞→收口笔对齐现值或照登。
- N4 换码窗三载荷对读→ops 工序（用户重启窗）。

（判词完·落盘不 commit·候主理收口笔带链）

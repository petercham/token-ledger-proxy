# QA 票前复核判词回执 · OPS-1214-NEEDLE（版本针滚更 rev17y→rev17z·维护票·薄票·draft）

- 复核席＝QA 分票席位（沈得严）·当轮现读（HEAD＝`36049a8`·开票轮 ANCHOR 票面值＝`ab7a9ef` 现读对位成立·draft 笔＝`e1569e6`）
- 复核对象＝`.collab/tickets/drafts/OPS-1214-NEEDLE-version-needle.md`（73 行·blob `1526d630365fafe7a54d01734a50f3b7f05c4b1b` 现跑对钉成立）
- 背景账对照＝DECISIONS `DEC-HOST-2026-12-14-CONSUME-BUMPADJ` 落裁1（:632 现读命中「采 1b＝本票零 bump」）＋CONSUME-CLOSED 后继点名行（:660）＋OBSFIX-ADJ 排程注记行（:668/:670 现读＝「OBSFIX 先合链＝NEEDLE V0 闸封堵次序」白纸在册）
- 链序现读＝OBSFIX 票已转正（41e0999 搬桶＋36049a8 随登补笔）但 **OBSFIX 施工笔未在场**（见 G-5）＝NEEDLE 排刀前置未满足＝与票面 ④条一自洽。
- 纪律自报＝全程只读＋只读现跑（临时日志落系统 /tmp 不落仓根）；唯一落盘物＝本件（不 commit·随回执入仓由转正笔带＝沿先例）；不 push。

## 总结论

**红 0 · 黄 1 · 绿放行（随修注一枚落字后可转正）**＋观察 4 枚（不阻断）。

- 黄计数＝1（Y1）
- 绿计数＝15（G-1…G-15）
- 观察计数＝4（O1…O4）

## 黄（随修注可放行）

- **Y1 V0 排程前置断言字面窗过窄（单 commit 段）**＝票面 :41 V0 字面＝「git log --oneline **ANCHOR^..ANCHOR** 段内〔TK-UNIGW-OBSFIX-20261214-1〕施工笔在场」——`ANCHOR^..ANCHOR` 字面窗＝**恰 ANCHOR 一枚 commit**。预期合法链序＝OBSFIX 施工笔→（转正随登/收口登记等笔）→NEEDLE 开工 ANCHOR；若 ANCHOR 落在收口登记笔面（沿 CONSUME 先例＝收口笔 4b2c1a1 与其施工笔 b04600a 间隔三笔），单 commit 窗内只有收口笔 subject＝施工笔字样不在窗内＝**字面现跑会假报警停手**。方向＝fail-closed（误停不误放＝不破排程白纸），且 V0 第二句「OBSFIX 收口登记或节点4 绿读数在册呈报对拍」可兜底＝不构成红。随修注：V0 主判据改 `git log --oneline --grep "TK-UNIGW-OBSFIX-20261214-1" ANCHOR~8..ANCHOR` 类宽窗（或 ANCHOR 前 N 枚内 subject 检索〔…〕施工笔字样＝N 开工现读自裁具名），第二句收口登记对拍为并列判据。
  - 本席现跑直证闸真封得住（禁纸面闸兑现）：当轮全链 `git log --grep` 检索＝**〔TK-UNIGW-OBSFIX-20261214-1〕施工笔 0 枚在场**（命中面仅开票笔 ab7a9ef／rev-1 随修笔 1749805／转正两笔＝零施工笔）＝若 NEEDLE 此刻开工，V0 无论字面窗或宽窗均呈不在场＝停手呈报＝闸有效封堵直证。

## 绿（逐枚·当轮现读／现跑对钉）

- **G-1 体例三枚**＝票面 at-sign 现跑 **0**；反引号现跑 **0**；命令缩进段现跑 **4 行**＝:23-26 写集闭集 exact 四枚枚举块（行数＝写枚数对位＝沿先例形制）。
- **G-2 七节骨架在场**＝抬头字段块（Status/票型/止痛归因不适用申报/三问豁免申报一行/三域归属/威胁实例背书两枚推演/产品闸/产品符合性/前端三闸申报/编号自查/开端读数/countersign）＋①目标②规格③验收④边界＋五租约countersign＋六候裁面（候裁 0 枚＋不挂候裁点名）＝节面齐全；灰度判据票内声明＋换码窗工序注记一行＋证伪条件四枚在位。
- **G-3 现钉四枚逐枚复算全中**＝`collector_proxy.py` `feb2e9c9`/2651 ✓；`tests/selftest_proxy.py` `2db6ee25`/3265 ✓；`CHANGELOG.md` `1926fb86`/444 ✓；`MANIFEST.md` `f6ef16bc`/864 ✓（四枚 blob 哈希＋行数逐枚现跑同值）。
- **G-4 版本针赋值行与读取腿现读**＝:162 `GATEWAY_VERSION = "rev17y"` 现读在位（行尾注释含 GATE 先例句式＝S-1 追加形制相容）；:939 区读取腿 `"version": GATEWAY_VERSION`（/capabilities 面）现读在场＝票面「读取腿零触」白纸对象属实。
- **G-5 V0 断言在场性＋机械可判性现跑**＝闸在册（③V0＋④条一＋③证伪条件首句三处一致）；可机械判＝git log subject 检索字样；当轮现跑＝OBSFIX 施工笔不在场＝**应呈停手＝闸真封得住**（详见 Y1＝唯一缺口＝窗宽措辞）。
- **G-6 两 rec 锚位现读全中**＝第一 rec：注释链 :2664-2672 ✓／两针行 :2673-2674（`"rev17s": _asrc.count('"rev17s"')`／`"rev17y": _asrc.count('"rev17y"')`）✓／断言段 :2684（`and _kneed["rev17s"] == 0 and _kneed["rev17y"] == 1`）✓；第二 rec：:3224-3225（`_vneed = {"rev17t": …, "rev17y": …, "fam": _wsrc.count('GATEWAY_VERSION = "rev17')}`）✓／rec 描述行 :3226＋断言行 :3227（`rev17t==0 and rev17y==1 and fam==1`）✓；`_asrc`/`_wsrc` 均＝`PROXY_SCRIPT`＝collector_proxy 源现读确认（:2180/:3181）＝两 rec 所数皆靶面本体＝滚更对象对位。
- **G-7 滚更目标自洽（带引号 needle 计数语义）**＝现码 needle 计数皆**带双引号字面**（`"rev17y"`）＝S-1 行尾注释追加「rev17y->rev17z」字样无引号不入计数＝滚更后 `_asrc.count('"rev17y"')`→0 ✓／`count('"rev17z"')`→1 ✓／`fam`（`GATEWAY_VERSION = "rev17` 赋值形制计数）＝唯一赋值行 :162 现读＝1 枚恒定 ✓＝票面「旧针退场 0／新针 1／fam 1」三期望值与现断言逻辑逐位自洽。
- **G-8 全册带引号 rev17y 钉仅两枚＝随钉面闭集直证**＝现跑 grep `rev17` 全命中面逐枚过：带引号 `"rev17y"` 钉仅 :2674＋:3224 两枚（＝票面随钉两枚恰覆盖）；其余 rev17 命中＝注释链/历史字样/`GATEWAY_VERSION = "rev17` fam 形制（INTK-0080 :2018／INTK-0081 :2205 皆 fam 计数＝bump 不变＝不随钉不破）＝「94 计数零变＝随钉非加格」断言机械成立。
- **G-9 基线现跑零先验红**＝`python tests/selftest_proxy.py` 当轮现跑＝**94/94 PASS exit 0**（现针 rev17y 在场）；rev17z 现网零命中（collector_proxy/selftest_proxy grep 各 0）＝滚更起点干净。
- **G-10 版本针赋值面∈写集＝CONSUME-BUMPADJ 案型反向确认合法**＝写集含 collector_proxy（S-1 一行 replace）＋单行性写成机械验收判据＝V3 `git diff --numstat ANCHOR..HEAD -- gateway/collector_proxy.py` ＝**1 1**＋hunk 只含 GATEWAY_VERSION 一行＝赋值面∈写集且写域白纸限定单行＝与 CONSUME 案（赋值面∉写集⇒零 bump 挂另票）镜像互斥皆自洽；V4 禁动面 diff 空＋四枚 blob 恒等（bdf90652/c6dad5dc/324e91c5/a7a86fda 或 OBSFIX 施工后新值＝开工 ANCHOR 现钉为准）＝与 OBSFIX 在飞写面互斥自洽。
- **G-11 countersign 两值独立复算同码**＝现算 sha256("OPS-1214-NEEDLE")[:16]＝`30c33db8a3d9e468` ✓／sha256("OPS-1214-NEEDLE-1")[:16]＝`d9e6277ce46b2d72` ✓。
- **G-12 编号四路复跑同象**＝tickets 正桶 NEEDLE 0 枚；drafts 恰本 draft 一枚；DECISIONS 命中现跑 5 行（:632/:657/:660/:668/:670＝票面所列前三行＋OBSFIX-ADJ 节新增两行排程点名＝全为沿册点名行）；MANIFEST 恰 :824 一处（2.56 节标题内点名）；CHANGELOG :3/:6 两行点名；OBSFIX 票现位命中 3 处（沿册点名）＝**零 OPS-1214-NEEDLE 票面在前＝票号可用**（命中面漂移仅沿册行增＝见 O3）。
- **G-13 分档复算**＝写集 4 枚 ≤5＝维护票薄票微档自洽；§五 path_globs exact 四枚与 §② 写集逐字对等；deny_globs 含 observability_container.py（OBSFIX 载荷零触）＋selftest_observability_container.py＝两票链写面互斥白纸。
- **G-14 登记面编码律现跑对钉**＝CHANGELOG.md 现跑＝BOM 在＋CRLF 444＋loneLF 0＝BOM+CRLF ✓；MANIFEST.md 现跑＝无 BOM＋CRLF 864＋loneLF 0＝noBOM+CRLF ✓；③-7 六面编码守卫 rec（:3221）＋④-7 四面编码守卫段（:2687 区）双册在册＝S-2.3「形制由 V1 内含直证」路径成立（守卫在册＝破形制即红）。
- **G-15 V5 点名册在盘＋V6 面值对真源**＝selftest_consume_legs/selftest_gate_registry/selftest_observability_container 三册在盘（后两册当轮先验已跑 8/8·21/21 绿＝OBSFIX 加项后全格随 OBSFIX 收口滚读）；仓根受版本文件现跑＝12 枚＝白名单十一件＋config.json.example 模板例外不计入＝STRUCTURE §四（:34-40「恰十一件·第 12 个＝机检判红」现读）＝V6＝11 与真源对钉（沿 GUARDPRIO G-14 同款读法）。

## 基线现跑读数（当轮）

- `selftest_proxy.py`＝**94/94 PASS** exit 0（现针 rev17y）。
- `selftest_gate_registry.py`＝8/8 exit 0·`selftest_observability_container.py`＝21/21 exit 0（V5 两册现势在场＝OBSFIX 未施工前值）。
- 链序现读＝HEAD 36049a8（OBSFIX 转正两笔后）；OBSFIX 施工笔 0 枚＝V0 当轮应呈停手。

## 观察（不阻断·随施工笔处置）

- **O1 S-1 内引 V4 误标**＝:28「单行性＝V4 numstat 1/1 坐实」——numstat 判据在册编号＝**V3**（V4＝禁动面 diff 空）＝两闸皆在册无歧义＝引用精度勘正（随施工笔落字）。
- **O2 S-2.3「③-7／③-7 编码守卫零触」字样重出**＝现册两编码守卫编号＝③-7（:3221 六面）＋④-7（:2687 区四面）＝宜作「④-7／③-7」＝措辞勘正。
- **O3 编号自查命中面漂移**＝票面 :13 列 DECISIONS:632/657/660 现跑增至 5 行（668/670＝OBSFIX-ADJ 排程点名）＋OBSFIX 票已搬桶出 drafts（命中随票走 tickets 正桶）＝全仍沿册点名行＝票号判定不变＝开工 ANCHOR 现读覆写条款已覆盖。
- **O4 V0 第二句「收口登记或节点4 绿读数在册呈报对拍」**＝人检对拍面＝归开工回执＋节点4 验收窗消费（本席票前不判）。

## 席位申报

- 本席全程只读复核＋只读现跑（selftest 不写仓·临时日志落 /tmp）＝零改码零改票面。
- 判词归签字席＝本回执为票前复核输入件（节点2），转正与否归主理呈拍/直裁。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 §五 同口径）。
- 判词件落位＝`.collab/audits/`（主理派工令指定）；不 commit＝随回执入仓由转正笔带（沿先例）。

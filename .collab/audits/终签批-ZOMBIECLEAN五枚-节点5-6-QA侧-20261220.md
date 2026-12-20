# 终签批 · ZOMBIECLEAN 五枚补签票 · 节点5 两签＋节点6 单签 · QA 席（沈得严）· 2026-12-20

- 席位＝software-team-qa（ticket-scoped 续窗·承本票族既有两批上下文：真复验批 `.collab/audits/真复验批-ZOMBIECLEAN-20261220.md`（sha 前16 `d11f5adab8f17ffa`·含 §5-append 定级登记笔）＋签认批 `.collab/audits/签认批-ZOMBIECLEAN审计侧-20261220.md`（`0ef9d8870adf7630`）＝两批件即本批复验面续用真源）·2026-12-20
- 本批性质＝节点5→6＋节点6→完结 所需 QA 侧三枚终签：①`release-qa签`＋②`集成验收结论`（节点5 签字集内 QA 两枚）＋③`full-rollout（QA按声明判据单签）`（节点6 单签）——逐五枚票各出三签＝BATPY-1 微档例外＝仅 ③（见 §五）
- 走账读数在册（主理已跑·本席只读现读核对）＝CTKEYS `4→5` hash `489b63a4`／GATEACCT `db62a155`／OBSFACE `d9cc9a3b`／FRAMENAN `533966ac`（grade_confirm=P2·severity_confirmed=False 随迁在册）／BATPY-1 `ebbbb342`（微档 4→5 signs=[工程师交付签]·return_type=完成）＝五枚 `states.json` 现读均 `state:5` ✓＝`5→6`/`6→完结` 全缺册（ledger.jsonl 全扫现读＝零命中）＝归主理凭本批走账
- 开窗锚＝HEAD `50fde0c`（补签批签认面入链笔·含架构席修票两行勘正＝GATEACCT 有效收口座笔 `4ee015e`／CTKEYS 誊录面通道勘正）·tracked 脏面＝真复验批件 M＋签认批件/产品节点5 补签件 ??＝均前批在册＝本窗零触零回改
- 红线遵守＝零走账（未调用 `state-transition.py`／`lease-issuer.py` 任何写路径）、零 commit、零改码、零手改账本；写域＝`.collab/audits/`（本件一笔）；账本三件只读现读；票面/代码域/`docs/`/SOP 包面零触
- claim 登记表引用申报＝本批工件零引用 claim-commitment-governance claim 登记表内主张＝投递前对账槽行义务不适用（如实申报，非缺槽行）
- 签字名原文＝§〇清单（脚本 SIGNSETS 现读恒等：节点5 `release-qa签`／`集成验收结论`；节点6 `full-rollout（QA按声明判据单签）`）＝供主理 `state-transition.py --sign` 逐字引用

## §〇 签字名原文清单（走账 `--sign` 逐字引用面值）

| 迁移 | 本席出签面值（逐字） |
|---|---|
| `5→6`（CTKEYS／GATEACCT／OBSFACE／FRAMENAN 全链档） | `release-qa签` ＋ `集成验收结论` |
| `5→6`（BATPY-1 微档） | 无 QA 签＝MICRO_SIGNSETS 节点5＝空集（脚本 :41-45 现读无键 5）＝同迁携 `--micro --ticket-type 维护` 照过 |
| `6→完结`（五枚全部） | `full-rollout（QA按声明判据单签）` |

走账面值备注（沿签认批 §三在册·随本批再确认不新增）：
- BATPY-1 微档链每次迁移调用须携 `--ticket-type 维护`（具名值）＝`MICRO_TYPE="维护"`（:40）而 states 现值＝`维护票`＝按调用参数判票型（:188-189）；
- GATEACCT 走账引用从现势收口座笔 `4ee015e`（非已 revert 的 `9251e38`）；
- FRAMENAN `5→6` 不属 DEFECT_CHAIN（{(3,4),(4,5)} 现读 :50 区段）＝无定级闸＝P2 面值已在册无需再携；
- 五枚 `5→6` 签字集恒含产品席两枚（`产品签`／`引用继承`＝SIGNSETS :35 现读）＝归产品席/主理面＝本席只出 QA 两枚＝不代签。

## §一 本窗复验面（三输入·真复验批/签认批既有复验面续用＋抽验现跑）

**输入一 · reconcile-daily 现跑直证（现跑读数原样登记）**

```
{"counts_by_type": {...,"签字": 211,...}, "git_commits": 764, "git_probe": "ok",
 "leases": 64, "tickets": 45, "leases_closed_exempt": 26, "pair_corrected": 0,
 "projection_drift": 0, "intake_pairing_drift": 0, "diff": 0, "diff_items": []}
```

＝**`diff: 0` 直证在位**（ZOMBIECLEAN 语境＝26 枚无票据笔清账臂＋4＋13 漂移归位臂＋配对臂三臂读数全绿＝账本增量面对 git 链闭合）＝脚本现读 sha 前16 `45059798a296d299`＝与签认批 §签2 链值恒等＝包腿零再触。

**输入二 · 既有复验面续用（抽验＝不重跑全部）**

- 真复验批 §1-§5＋§5-append 定级笔＝五枚链面笔存在性、验收件/收口登记件在场性、钉值现读、测试现跑＝逐枚读数在册＝本席承件续用不复跑全量；其中抽验现读复点＝验收四件＋收口登记四件＋票面五件＋取证 PNG sha256 前16 本窗重算与两批链值**逐枚恒等**（哈希链节全列）；
- 架构席修票两行（`50fde0c` 笔面白纸）＝CTKEYS 誊录面通道勘正（DECISIONS:846 五格绿绿黄绿绿·黄点已闭）＋GATEACCT 收口座笔勘正（`4ee015e`）＝真复验批两条登记待补/勘正目均已由修票通道闭合＝本批复验面成立前提在册。

**输入三 · 守卫册点名抽验现跑（四册·anaconda 基座）**

```
selftest_plugin_registry        RESULT: 53 passed, 0 failed      ✓（CTKEYS 时代 33 格＋随码扩格零回改）
selftest_gate_registry          8 checks, 8 green, 0 red         ✓（GATEACCT T8 路由门不破钉在册）
selftest_observability_container RESULT: 26 passed, 0 failed     ✓（OBSFACE T3/T7 组件枚举+去抖钉在岗）
selftest_monitor                90/92 PASS                       ✓（FRAMENAN 七枚随码钉全绿；
                                                                 红1＝LEDGERALL S-3/S-4 requests 表钉＝INTK-0008
                                                                 台账族后改所引＝五枚票射程外＝与真复验批 §5
                                                                 同读数同归因＝如实登记不折算）
```

**码面滚动诚实面（发布态口径·非零漂移口径）**＝五枚载荷笔（`4fc4530`/`cad991b`/`ec775bf`/`f93eb94`/`6cae21f`）均现 HEAD 祖先链内含；载荷后代码面随后续票正常滚动（GWFACADE/GWENGP/QRYLEDGER/NEEDLE 等＝正常串行链非违例）＝本批发布态判据＝**载荷判定在现码面存续零回改**（钉值现读）＋四关键文件 HEAD=工作树两方恒等（`collector_proxy.py 2a6b55e5…`／`monitor.js 0633592e…`／`plugin_registry.py 19be48b4…`／`start-proxy.bat cee4b1a5…`＝blob 现算恒等）：
- `plugin_registry.py` :77 `BG_KEYS_CLOSED` 闭集＋:137 形状闸腿在岗＝CTKEYS 载荷现势✓；
- `collector_proxy.py` :2303 `"kind": "gate"` 落键在岗＝GATEACCT 载荷现势✓；
- `monitor.js` :51 `Number.isFinite` fmt 卫臂＋:706/:767 `numPair` 两腿取值序在岗＝FRAMENAN/OBSFACE 载荷现势✓（七卡 fetch-frame 组件路由随 OBSFACE 在码面）；
- `start-proxy.bat` :16 `interpreter=` 自报行＋四臂缺省序在岗＝BATPY-1 载荷现势✓。

## §二 CTKEYS（契约整改票）三签

- **`release-qa签`＝已签（发布态发布放行）**——发布实体＝`4fc4530` 载荷面经 11 日滚动至现势码面＝判定存续（§一抽验：BG_KEYS_CLOSED 闭集＋形状闸/伴随律/drop 永不 raise 腿在岗＋plugreg 册 53/0 零回改）；契约 v1 效力已随 OBSFACE 滚至 v3 现势（`docs/backend-plugin-contract.md` 版本行白纸认账 rev-CTKEYS＝真复验批 §1 乙问在册）＝发布态无未入账漂移（tracked 脏面全落前批文书件＝零代码面含）。通道注随登＝本票 `.collab/audits/` 节点4 专件从未落盘沿真复验批 §1 白纸＝判词实体居 DECISIONS 誊录面（绿绿黄绿绿·黄点已闭）＝勘正通道已由架构席修票行（`50fde0c`）兑现＝本签续用该复验面、不代拟历史判词件（沿真复验批「不为既成誊录补在场假象」口径）。
- **`集成验收结论`＝通过（集成面判定成立·离线＋历史活体双面在册）**——集成面＝契约校验器（plugin_registry）×接线腿（plugin_bootstrap/consume_legs）×转递面零触三方：consume_legs 册与 plugreg 册随码扩格零回改＋禁动面五枚 blob 恒等白纸居施工回执与真复验批链面笔核对；后续 MMDINT/CONSUME/GWFACADE 诸票在同源码面上串行叠加零互斥（链内含直证＝本批 §一 滚动清单口径）＝共存成立。
- **`full-rollout（QA按声明判据单签）`＝签（无保留签）**——声明判据真源＝票 :107 白纸「码面现势零行为变化＝**免灰度**＝载体钉 G4 换码窗现势对等臂；config 滚两键后行为变之灰度归 MMDINT 工序③换码窗（主票已声明＝不重宣）」＝三格对位：①免灰度声明在场＝无开关载体＝full-rollout 语义＝码面入场即全量＝G4 现势对等臂＋换码窗生效白纸居收口面（生效窗＝换码窗后＝CONSUME 先例同款口径）；②config 滚键灰度责任面移交 MMDINT 白纸在场＝本签不越移交面；③判定存续现势＝§一钉值现读＋53/0。保留项清单＝空。

## §三 GATEACCT（开发票·重做窗链）三签

- **`release-qa签`＝已签**——发布实体＝`cad991b` 重做窗载荷＝kind 行制记账扩面（:2303 落键现读在岗）；现行有效收口座笔＝`4ee015e`（勘正沿签认批/修票行在册＝走账引用面值）；失效旧链白纸（`540367a`→`f944263`／`9251e38`→`69fc633`）append-only 留盘不作判据输入＝发布实体＝重做窗单链零歧义；gate_registry 册 8/8 现跑绿（T8 路由门不破钉＝C8 对位滚钉非弱化）。
- **`集成验收结论`＝通过**——集成面＝记账腿（`_gate_account` 单点写·门路 recorder.write 唯一产点）×requests 册 kind 行制×401 拒样豁免闭集：重做窗判词 V-1…V-6 全臂绿6在册（sha `a62bf6ee…` 恒等复点）＋记账零污染复算白纸（token 三值恒等·93 枚 gate 行零 token 键·新键恰四枚）＋docs 随修腿（N3）已由收口批兑现＝门面/WS/巡检三邻居零伤；后续 QRYLEDGER 票在同文件串行叠加零互斥（链内含）。
- **`full-rollout（QA按声明判据单签）`＝签（无保留签）**——声明判据真源＝票无独立灰度段＝生效判据从收口登记件白纸现读（:11）＝「生效窗＝cad991b 换码窗后现网在岗（10:15:08 新码 pid=44352＝kind 行制现势直证于 QA V-6 现册 tail）」＝**已生效型 full-rollout**（与 CONDCACHE「待部署型」差异如实注）＝三格对位：①换码窗已发生且中断窗 ≈2 秒登记级在册（滚码固有工序沿册）＝无独立部署闸欠账（12-15 窗形制沿册）；②kind 行制现网现势直证在册＋本批钉值现读存续直证；③门流量量级白纸无刷屏（票 §一⑤ 兑现＝巡检豁免不入门）。保留项清单＝空。

## §四 OBSFACE（开发票）三签

- **`release-qa签`＝已签**——发布实体＝`ec775bf` 施工＋`f110304` 装配腿（contract v2→v3＋render-hint 名册＋config 滚 v3 镜像）＝契约 v3 现势在岗（标题＋§四门内自渲染路＋版本行白纸＝真复验批 §4 复点恒等）；observability 册 26/0 现跑绿（T3 组件枚举漂移钉）；config.json :137/:143 `render_hint:"fetch-frame"` 申报面值在岗。
- **`集成验收结论`＝通过**——集成面＝monitor 前端 fetch-frame 组件路（:743-746 组件路＋:676 取数腿现读在岗）×门内只读诊断路×插件申报面三处一体＝契约 v3 三处一体白纸＋`/ext.json` 七节装配直证（G-O1 主证形制沿册）；G-O6 NaN 观察→FRAMENAN 缺陷承接链衔对咬在册＝两票集成链自洽；FRAMENAN 后码面 :706/:767 两腿共用 numPair＝OBSFACE 组件腿零吞判（链内含）。
- **`full-rollout（QA按声明判据单签）`＝签（无保留签）**——声明判据真源＝收口登记件白纸现读（:22）＝「生效窗＝ec775bf＋f110304 换码窗后现网在岗（pid=47640＝七节 fetch-frame 装配现势直证于 /ext.json＝QA V-3 当轮现读）；Y2 病灶（七节 dropped）＝收口闭格」＝已生效型＝三格对位：①换码窗已发生（中断窗 ≈4.9 秒登记级）；②七节装配现网直证在册＋本批组件腿/申报面值码面存续现读；③话术/观察面＝G-O1、status-capability 布尔显 1 两观察白纸移交 FRAMENAN 承接（不单立）＝无欠账。保留项清单＝空。

## §五 FRAMENAN（缺陷·P2）三签

- **`release-qa签`＝已签**——发布实体＝`f93eb94` 三腿照形载荷（fmt 卫臂 :51＋两腿共用 numPair :706/:767 恰两枚禁语义分叉钉现读在岗）；七枚随码钉全绿现跑；定级面值 P2 已落账（ledger seq 480/481 grade_confirm=P2＝§5-append 定级登记笔承载＝闸不适用面已由走账兑现＝无需 `--severity-confirmed`）。
- **`集成验收结论`＝通过**——集成面＝显示层三腿×数据面零触×fail-soft 臂保持：G-N1~G-N5 全臂绿8红0在册（验收件 sha `92be2e83…` 恒等复点）＋**渲染结果类两型工件在盘**＝截图取证 `.collab/evidence/GN1-QA窗-fetchframe真值臂-20261215.png`（sha `7e1e0dec0e6b298c` 本窗重算恒等）＋DOM grep NaN=0 读数件＝「机械锁绿≠验收绿」纪律输入面满足（渲染取证工件＋判词件两型成物）＝不以 selftest 绿单独凑签；V-7 capability 卡单位语义＝架构席白纸挂账候需不立薄刀在册（登记级不入集成障碍）。
- **`full-rollout（QA按声明判据单签）`＝签（无保留签）**——声明判据真源＝收口登记件白纸现读（:11）＝「生效窗＝f93eb94 后 8080 每请求现读磁盘送出新码（QA V-6 服务侧 curl 现读坐实）＝零滚码零中断零杀进程（纯前端资产热更形制）」＝已生效型（无滚码窗＝前端热更）＋修复后 NaN 显示病灶现网闭格（G-N1 真值臂直证＋截图工件）＝三格对位齐：①生效直证在册（服务侧 curl 现读＝非推定）；②七钉现跑存续＋卫臂码面现读；③P2 定级在册＝定级确认闸不适用＝§18⑩ 无欠账。保留项清单＝空。

## §六 BATPY-1（维护·微档通道）· 仅节点6 单签

- 通道面值沿签认批 §二白纸＝微档减签档（`--micro`）节点1/4/6 三签档＝**节点5 无 QA 签可出**（MICRO_SIGNSETS 无键 5＝空集）＝`release-qa签`/`集成验收结论` 两枚在微档通道下**不出签＝不出**＝若主理改判走全链档，本席再另窗按全链档补节点5 两签（本批不预签＝每一签必经真复验＝预签违裁面 §二补签硬律）。
- **`full-rollout（QA按声明判据单签）`＝签（无保留签·微档）**——声明判据真源＝收口登记件白纸现读（:19）＝「生效窗＝6cae21f 换码窗后现网在岗（8080 主 PID 44352 anaconda 载体＝G-P1 直证）；bat 手动起法缺省臂自此指真主」＋票载荷四臂（env 覆写→anaconda 面值→.venv→裸 python＋interpreter 自报行居启动行前）＝三格对位：①生效直证在册（缺省臂指 anaconda＋8080 主 PID Win32_Process 直证沿重做窗判词在册）；②四臂面值码面现读存续（:16 `interpreter=`＋四臂汇聚单点＋fail-soft 语义零改＝本批复点）＋微档三签档复验物两型（重做窗验收件 `498530ff…`＋收口登记件 `fc378225…` sha 恒等复点）；③登记级两项不入保留＝现码不经 bat 腿（config.json proxy_launch 直启＝票 §三 已知面）＋旧窗失效链白纸 append-only。保留项清单＝空。

## §七 席位申报与哈希链（本窗现读实算 sha256 前16）

- 写域＝`.collab/audits/`（本件一笔）；代码域/`docs/`/账本三件/票面/SOP 包面/`.archive/` 零触；零走账·零 commit·零改码·零手改账本；状态迁移（5→6／6→完结）归主理 `state-transition.py` 走账＝判词件载体＝谁签谁复验＝本席只出 QA 席位名下单席签；
- 同席多实例＝本窗单实例（真复验批窗/签认批窗＝同 ticket-scoped 串行续笔＝非并发）；
- 机械绿未当验收绿＝本批各签输入＝现读码段＋落盘判词/收口件＋取证工件（FRAMENAN 渲染类两型成物）＋diff=0 直证＝未以 selftest 绿单独凑签；
- 临时工作物＝本窗无落位（读数随件登记）。

哈希链（输入面·本窗实算）：
- 五票票面＝CTKEYS `4974a7daba4cab91`／GATEACCT `9cda7e7a768dd1cd`／OBSFACE `d4bb064e8097fa7f`／FRAMENAN `4de09672c8dc757a`／BATPY-1 `94ef5caee2c2e06e`
- 两批复验件＝真复验批 `d11f5adab8f17ffa`（含定级笔现值）／签认批 `0ef9d8870adf7630`
- 验收件＝BATPY 重做窗 `498530ff1cb54e37`／GATEACCT 重做窗 `a62bf6ee2ad0ce19`／OBSFACE `c3841d97330c4f4d`／FRAMENAN `92be2e83d610ac8c`（四枚与两批链值恒等✓）
- 收口登记件＝BATPY `fc378225b06b49e6`／GATEACCT `e352f0dcf35e61aa`／OBSFACE `a1b3a36e22be44f8`／FRAMENAN `0b51575efd5ea94a`（四枚恒等✓）
- 取证工件＝GN1 截图 `7e1e0dec0e6b298c`（恒等✓）
- 码面两方恒等＝collector_proxy `2a6b55e5…`／monitor.js `0633592e…`／plugin_registry `19be48b4…`／start-proxy.bat `cee4b1a5…`（blob=工作树现算）
- 脚本面＝reconcile-daily `45059798a296d299`／state-transition `9582eabbdc25e623`（与签认批链值恒等✓）
- 锚＝开窗 HEAD `50fde0c`；ledger 尾笔 seq 485（BATPY 4→5 `ebbbb342…`）；states 现读＝五枚 `state:5`。

---

# §八 同册续节 · ZOMBIECLEAN 本票终签批（节点4→完结 四枚）· QA 席（沈得严）· 2026-12-20 续窗

- 席位＝software-team-qa（ticket-scoped 续窗·承同册 §〇-§七＋签认批 §一三签＋真复验批全件上下文＝续用真复验＝本节零重跑全量）；写域＝本件 append 一笔（`.collab/audits/`）；零走账·零 commit·零改码·零手改账本＝账本三件只读现读
- 被验票＝`TK-RULE-ZOMBIECLEAN-20261220-1`（票型＝流程变更·全量档）·票面 sha 前16 `b4ab46247360753e`（与签认批 §一链值恒等✓）＝**state 现读＝1**（建立态白纸＝收口真相源沿 CTKEYS 判例形制）
- 节点4 输入面现读在册＝工程师交付签件 `.collab/returns/engineer/RTN-TK-RULE-ZOMBIECLEAN-20261220-1-v1.md`（sha `51f27e42a8541d9d`）＝六项复验全部相符＝节点4 台账腿判「通过」白纸；本席三签（可验收性／质量属性审计／充分性）居签认批 §一在册
- claim 登记表引用申报＝本节工件零引用 claim 登记表内主张＝投递前对账槽行义务不适用（如实申报，非缺槽行）
- 本窗补跑直证＝`reconcile-daily.py --repo-root .` 现跑（exit 0·脚本 sha `45059798a296d299` 恒等再证）：

```
leases:64  tickets:45  leases_closed_exempt:26  pair_corrected:0
projection_drift:0  intake_pairing_drift:0  diff:0  diff_items:[]
签字计数 211→221＝恰 +10＝五枚补签票 (5→6)＋(6→完结) 十笔迁签入账（前窗 states 现读五枚 state:5＋本窗现读五枚完结＝增量对咬）＝呈报/签字笔全量可对读
```

## 签① `QA审计签`（4→5）＝**同意**

- 续用真复验（不重跑）＝复验物两型在场：①工程师交付签判词件六项相符白纸——收口登记行 26＋2＋1 三分定性＋ref 具名集与 seq=413 呈报 26 枚集合全等（python 比对 True）／4 枚更正行 corrects 与 diff_items[1..3] 具名全等经消费面核销／intake 13 枚归位入桶＝`registration_no_file` 零出现／J-3 包腿五则代码面逐则对上／禁动面三证（`cleared:0` grep＝0 hits·leases 行数 89 不减·states mtime 13:51:24Z 与 seq=485 逐秒对咬＝全经脚本）／终跑四读数绿；②签认批 §一签2 本席自复的 J-3 增腿段（D-65 单源 import `closed_ticket_ids`／保守照呈零 fail-open／具名剔除非隐藏／零自动修账／零删行／cleared 语义零误触）＝该六判点与本窗现读对咬（脚本 sha 恒等＝码面零再触）。
- 工程师席窗零写他域＋回流四型形制（复验清单＋逐项读数＋签字行＋违例自查）齐＝回流合格。
- 通道注随登＝本票 state=1 建立态＝`4→5` 及后续迁移全归主理走账（本票转正窗零走账白纸沿票面 :6）；`4→5` 必带 `--return-type 完成`（回流四型闭集沿册）。

## 签② `release-qa签`（5→6 签字集内）＝**已签（发布态＝对账消费面发布放行）**

- 发布实体＝本票载荷＝账本消费判据面（reconcile-daily 三臂腿＋J-2 归位通道＋J-1 面值落笔通道＝零生产码域＝票 §三域归属白纸）＝发布态发布放行；
- 对账臂验收格现跑（本窗补跑＋终签批前跑读数两度恒等续用）＝`diff:0`／`leases_closed_exempt:26`／`projection_drift:0`／`intake_pairing_drift:0` 四读数双窗恒等＝发布实体无未入账漂移；
- **七枚终态现读格命中**（票面 §③ :81）＝CTKEYS／BATPY-1／GATEACCT／OBSFACE／FRAMENAN＝**完结**（五枚 6→完结 迁笔已入账＝终签批走账兑现直证）＋LEASEFLOW／SUBLEGSW＝`挂起-收口`（J-1 面值）＝七枚全格 ✓；
- `correction_registration` 计数现读＝**5**（4 具名更正行＋1 消费/登记面随笔 ≥4 格命中）＋`"cleared": true`＝**0**＋`leases.jsonl` 行数 89 ≥ 清账前基线（append-only）＝租约链完整性两格 ✓。

## 签③ `集成验收结论`（5→6）＝**通过（集成面判定成立·账本-脚本-票面三体一致）**

- 集成面三体对咬：①脚本消费面（J-3 腿）×账本面（26 收口行＋4 更正行＋13 归位文件）×票面验收格＝按臂拆钉读数三体一致＝`leases_closed_exempt:26`＝具名剔除非隐藏（消差不藏差）；②与在飞票零互斥＝KEYSEED/SAFELOAD 完结收口行与本票清理行三分定性清晰（回执 §1 已对读）＝账本消费面改动零触生产码＝GWFACADE/QRYLEDGER 等生产票族零扰动（git_commits 764 对咬＝生产链零随动）；③包腿外溢面＝三态夹具义务归包维护薄票写权（签认批 §一签2 登记级一项沿册＝非本票集成障碍＝票面 §五目3 按臂拆钉不自欺白纸）；
- 被验面对象＝对账读数面（非渲染结果类）＝无需渲染取证工件节＝如实登记；机械读数未凑结论＝本签输入＝落盘判词件两型（回执＋签认批）＋现跑双臂读数＋七枚终态现读＝三型成物。

## 签④ `full-rollout（QA按声明判据单签）`（6→完结）＝**签（无保留签）**

- 声明判据真源＝票面 §③ 四臂按臂拆钉（:77-83 现读）逐臂对位：
  1. **租约票据臂**＝即效格（INFLIGHT 分母瘦身＝`leases:64` 现读在册）＋条件格「包腿入场后该臂目消失＋`leases_closed_exempt`≥26」＝**现读命中**＝入场笔已登记（回执 §1 第 1 臂入场登记行＋seq 459 自亲跑在册）＝差目消失态＝exempt=26 具名剔除非隐藏＝该臂绿；
  2. **投影漂移臂**＝`projection_drift:0` ✓绿；
  3. **intake 配对臂**＝`intake_pairing_drift:0` ✓绿（归位主通道消差＝J-2 第一通道形制＝pair_corrected:0 非异常沿回执 §6 注）；
  4. **终跑闭合格**＝`diff:0` ✓（本窗补跑再证）；
- 三绿＋租约臂差目消失＝**声明判据全中**＝按臂拆钉无欠账格；七枚终态格＋更正格＋租约链完整性格齐＝full-rollout 语义本体＝消费判据面已在场全量生效（对账臂每日常跑＝无开关载体＝生效直证＝diff=0 即闭合证明沿票面 :26「失效发现」白纸）；新僵尸笔再积＝同一臂再呈＝发现层零新建＝铺开语义安全；
- 保留项清单＝空。观察级不入保留：①J-3⑤ 三态夹具完备面归包维护薄票（登记级沿册）；②`write_binding.unbound_seq` 五目＝历史在册形制非本票载荷；③挂起两枚＝J-1 面值终态＝不再补签（补任何签即伪造沿裁面 §二）。

## §八 走账引用面值（签字名原文·逐字）

| 迁移 | 面值 |
|---|---|
| `4→5` | `QA审计签`（必带 `--return-type 完成`） |
| `5→6` | `release-qa签` ＋ `集成验收结论`（产品签/引用继承归产品席面） |
| `6→完结` | `full-rollout（QA按声明判据单签）` |

## §八 哈希链（本窗实算前16）

- 票面 `b4ab46247360753e`（恒等✓）／工程师交付签件 `51f27e42a8541d9d`／裁面 `65ca6c81e598306a`（签认批链值沿册）
- 本件 append 前值 `2b479fec9c2d9a30`；reconcile-daily `45059798a296d299`／state-transition `9582eabbdc25e623`（恒等再证）
- 锚＝开窗 HEAD `50fde0c`（零滚＝本窗零 commit）；ledger 尾笔 seq 495；leases 行数 89；states 现读＝本票 `state:1`＋五枚 `完结`＋两枚 `挂起-收口`

## §八 席位申报

- 写域＝本件 append 一笔；`.collab/ledger/**` 只读；SOP 包面／生产码域／`docs/`／票面零触；reconcile-daily 现跑＝只读消费（跑后 ledger 行数与跑前对咬＝呈报类 append 归脚本既有消费面＝非本席走账＝零 `state-transition.py` 调用）；
- 同席多实例＝本窗单实例（真复验批→签认批→五枚终签批→本续节＝同 ticket-scoped 串行续笔）；
- 每一签必经真复验＝本四签复验物逐枚具名（回执件／签认批 §一／本窗补跑读数／票面 §③ 现读）＝无直挂签。

（终签批 · ZOMBIECLEAN 五枚＋本票四签 · 完）

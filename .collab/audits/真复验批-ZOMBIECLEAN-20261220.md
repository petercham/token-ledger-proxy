# 真复验批 · ZOMBIECLEAN 载荷① 五枚补签笔 · QA 席（沈得严）· 2026-12-20

- 票面＝`.collab/tickets/TK-RULE-ZOMBIECLEAN-20261220-1-zombie-ledger-cleanup.md` 载荷①表（#1/#2/#3/#4/#6 五枚）；裁面＝`.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md` §二（补签硬律＝每一签必经真复验；无复验直挂＝伪造签＝禁）。
- 本窗性质＝ticket-scoped 只读复验窗：零走账、零 commit、零改码；写域＝`.collab/audits/**`（本件）。追签先例＝CONDCACHE #118／REFLATENT #131。
- 复验方法＝①`git cat-file -e`＋`git log --oneline --all` 核链面笔存在性与内容对位；②`.collab/audits/` ls/grep 核验收件／收口登记件在场；③票文件本体存在性（`.collab/tickets/`）；④`states.json` 现读；⑤每枚至少一验点现跑（钉值现读／测试册现跑）。
- claim 登记表引用＝不适用（本批复验对象不引用 claim-commitment-governance claim 登记表内主张＝投递前对账槽行义务不适用，如实申报，非缺槽行）。
- 挂起两枚（OPS-1215-LEASEFLOW-1／TK-UNIGW-SUBLEGSW-20261213-1）核 `states.json` 现读均＝`挂起-收口`＝J-1 定案面值已落账＝不在本批复验对象（确认行）。

---

## 1. TK-UNIGW-CTKEYS-20261214-1（契约整改票）

**链面哈希核对**
- `7ceebee`（开票笔·架构席 draft）＝在场 ✓（票面＋契约 v1 draft 两件套随笔落盘）。
- `12d366a`（契约 v0→v1 转正＝主理代写通道誊入 docs/backend-plugin-contract.md）＝在场 ✓。
- 佐证链面另在场：施工笔 `4fc4530`（S-1/S-2/S-4/S-5）、节点4 验收通过笔 `0cb2ebf`、状态建立笔 `ff171b9`（state=1 如实保留白纸）。

**验收件路径与判读**
- 票面表该列面值＝「转正笔 7ceebee/12d366a＋**QA 五格绿底在场**」＝**验收件在 `.collab/audits/` 不在场**：`ls .collab/audits/`＋grep CTKEYS 无专件；git 全史 `--name-only` 亦无 CTKEYS 验收件名＝该件从未落盘过。
- QA 五格判词实体仅以 `.collab/decisions/DECISIONS.md` 誊录登记面在账（DEC-PROMO-2026-12-14-CTKEYS 节 :846＝「qa-ctkeys 五格判词＝**绿绿黄绿绿**＝总判可转正附一黄」）＝账面目值与票面表「五格绿底」措辞不符（一黄在册＝§六「禁查词表」丢字黄点＝转正笔 `12d366a` 已白纸闭合＝DECISIONS :847 黄点闭合登记在册）。
- 票本体在场＝`.collab/tickets/TK-UNIGW-CTKEYS-20261214-1-contract-key-extension.md` ✓。

**抽验点现跑**
- `gateway/plugin_registry.py` 现读钉值＝:77-78 `BG_KEYS_CLOSED` business_gate 键闭集（route_prefixes/method_scope/gate_target/gate_serve＋后扩 gate_kind）＋:6-18 形状闸/伴随律/drop 永不 raise 注释腿逐段在场＝契约 v1 三处一体之注册校验器腿在岗 ✓。
- `tests/selftest_plugin_registry.py` 现跑＝**53 passed 0 failed**（CTKEYS 时代 33 格＋后续 BHANDLER/REGCONSUME 随码扩格＝零回改在册）。
- `docs/backend-plugin-contract.md` 现读＝契约现势 v3，§版本行白纸认账「v0→v1＝rev-CTKEYS＝business_gate 扩两可选键」＝CTKEYS 载荷现行效力（乙问）✓。

**结论＝不符（登记待补）**——链面两笔（7ceebee/12d366a）相符 ✓，但票面表「QA 五格绿底验收件在 `.collab/audits/` 在场」一目不符＝专件从未落盘（判词实体居 DECISIONS 誊录面且读数为绿绿黄绿绿附一黄，非「绿底」）。补签走账前候主理择一：①按裁面 §二以 DECISIONS:844-871 三节＋链面四笔为复验物由 QA 席另窗补出专件判词后再走账；或 ②票面表勘正一行（「五格绿底」→「五格判词绿绿黄绿绿·黄点已闭合·誊录面在账」）后照裁面走账。本席不代拟历史判词件＝不为既成誊录补「在场」假象。

---

## 2. OPS-1215-BATPY-1（维护·微档通道）

**链面哈希核对**
- `6cae21f`（工程席换窗重做笔·start-proxy.bat 解释器缺省序钉真主）＝在场 ✓；失效旧链白纸在案（`01b4f67`→revert `91c4210`→装配裁定 `987ced8`）＝重做笔为现行有效面 ✓。
- 收口座笔 `4d96755`（架构席收口笔·租约两笔照登 7ec630ae…/56032e5d…＋QA 重做窗总判绿4黄0红0）＝在场 ✓。

**验收件路径与判读**
- `.collab/audits/节点4独立验收-OPS-1215-BATPY-1-重做窗.md`＝在场 ✓·总判行现读＝「红0·黄0·绿4（V-7…V-9）＋口径差1格定性在册（V-10＝勘误级非缺陷级）·备注3·**总判＝通过（收口门绿）**」（:14）。
- `.collab/audits/收口登记-OPS-1215-BATPY-1.md`＝在场 ✓。
- 票本体在场＝`.collab/tickets/OPS-1215-BATPY-1-bat-interpreter.md` ✓。

**抽验点现跑**
- `start-proxy.bat` 现读钉值＝:8-16 解释器缺省序四臂逐字对位载荷面值：`TOKEN_LEDGER_PYTHON` env 覆写 → `C:\ProgramData\anaconda3\python.exe` 面值 → `%~dp0.venv` → 裸 `python` 兜底 ＋ :16 `interpreter=` 自报行＝与 `6cae21f` 笔面描述逐一对咬 ✓。

**结论＝相符（可补签走账）**——微档三签档（入界自证签／工程师交付签／full-rollout 单签）复验物两型（重做窗验收件＋收口登记件）俱在场；本窗现读＋bat 现读钉值＝既成事实相符。

---

## 3. TK-UNIGW-GATEACCT-20261215-1（开发票）

**链面哈希核对**
- `cad991b`（工程席换窗重做笔·kind 行制记账扩面）＝在场 ✓。
- `9251e38`（原收口笔）＝git 对象在场 ✓，**但已被 `69fc633` revert 撤面**（失效链白纸＝`540367a`→`f944263`＋`9251e38`→`69fc633`＝装配笔 `987ced8` SEATVOID 裁定随动）＝现行有效收口座笔＝**`4ee015e`（重做窗版 v2）**·在册 ✓。
- 账目勘正一行随登＝票面表/裁面 §二「收口笔 9251e38＋QA 总判绿7」系旧失效链读数；现势有效读数＝重做窗版收口笔 `4ee015e`＋QA 重做窗总判**绿6黄0红0**。两链俱 append-only 留盘＝不违复验，走账时应从现势链引用。

**验收件路径与判读**
- `.collab/audits/节点4独立验收-TK-UNIGW-GATEACCT-20261215-1-重做窗.md`＝在场 ✓·总判行现读＝「红0·黄0·绿6（V-1…V-6 全臂）·备注5·观察2·**总判＝通过（收口门绿）**」（:14）＝现行有效验收件 ✓（旧判词失效留盘沿 append-only）。
- `.collab/audits/收口登记-TK-UNIGW-GATEACCT-20261215-1.md`＝在场 ✓。
- 票本体在场＝`.collab/tickets/TK-UNIGW-GATEACCT-20261215-1-gate-ledger-leg.md` ✓。

**抽验点现跑**
- `gateway/collector_proxy.py` 现读钉值＝:2255 起「一行入 requests 册·行制＝kind:"gate" 判别键」注释腿＋:2303 `"kind": "gate"` 落键在场＝cad991b 载荷在岗（票 §二代写通道随 `4ee015e` docs 随修行白纸现势）✓。
- `tests/selftest_gate_registry.py` 现跑＝**8 checks, 8 green, 0 red** ✓。

**结论＝相符（可补签走账）**——施工笔＋现行有效收口座笔＋重做窗验收件＋收口登记件四件俱在场；附账目勘正一行（9251e38＝已 revert 失效链白纸＝走账引用应从 `4ee015e`＋绿6读数）。

---

## 4. TK-UNIGW-OBSFACE-20261215-1（开发票）

**链面哈希核对**
- `ec775bf`（工程席施工笔·观察面自渲染腿·契约 v2→v3 三处一体）＝在场 ✓。
- `f110304`（主理代写通道装配腿·contract v2→v3 docs＋render-hint 名册＋config 滚 v3 镜像）＝在场 ✓。
- 收口座笔 `9bee236`（租约两笔照登 1b8cf279…/7487dbf5…＋QA 总判绿8黄0红0·备注5 逐枚处置）＋回执/判词入册笔 `42e6146`＝在场 ✓。

**验收件路径与判读**
- `.collab/audits/节点4独立验收-TK-UNIGW-OBSFACE-20261215-1.md`＝在场 ✓·总判行现读＝「红0·黄0·绿8（V-1…V-8 全臂）·备注5·观察2·**总判＝通过（收口门绿）**」（:13）。
- `.collab/audits/收口登记-TK-UNIGW-OBSFACE-20261215-1.md`＝在场 ✓（G-O6 NaN 观察定性裁a在册＝该观察后续由 FRAMENAN 缺陷票承接＝链衔对咬）。
- 票本体在场＝`.collab/tickets/TK-UNIGW-OBSFACE-20261215-1-obs-selfrender.md` ✓。

**抽验点现跑**
- `monitor/monitor.js` 现读＝:676 fetch-frame 取数腿注释＋:743-746 `sec.render_hint === "fetch-frame"` 组件路在场 ✓；`config.json` :137/:143 `render_hint: "fetch-frame"` 申报面值在岗 ✓。
- `docs/backend-plugin-contract.md` 现读＝标题「插件注册契约 v3（backend-plugin/v3）」＋§四 门内自渲染路（rev-OBSFACE）＋§版本行白纸「v2→v3＝rev-OBSFACE」＝契约 v3 现行效力（乙问）✓。
- `tests/selftest_observability_container.py` 现跑＝**26 passed 0 failed**（T3 组件枚举漂移钉在岗）✓。

**结论＝相符（可补签走账）**——施工＋装配＋验收＋收口四件俱在场且载荷现势在岗。

---

## 5. TK-UNIGW-FRAMENAN-20261215-1（缺陷）

**链面哈希核对**
- `f93eb94`（工程席缺陷票施工笔·fetch-frame 主数值位 NaN 修复·三腿照形）＝在场 ✓。
- 收口座笔 `3abb0fe`（三件并一·件一＝FRAMENAN 收口登记件·租约两笔照登 586e071a/680a553c＋QA 总判绿8红0随登）＋判词入册笔 `c9acbca`＋票前复核转正笔 `65e64f0`（建立 state=1·ticket_type＝缺陷·seq=111）＝在场 ✓。

**severity 字段面值（票面现读·判词内注）**
- 票面 grep `severity`／定级行／P0-P2 面值＝**票面与收口登记件、验收件三处均零命中＝severity 定级面值＝未在册**。账本具面值仅 `states.json`＝`{"state": 1, "ticket_type": "缺陷"}`。
- 后果随登（照裁面 §二 FRAMENAN 行面值）＝票型＝缺陷＝(3→4)(4→5) 两迁带 §18⑩ 定级确认前置签收在机械在岗＝补签走账窗须先落该票定级面值（P2 级则闸不适用；P0/P1 须先补「定级确认」签收字段）＝定级面值非本席职权自造＝登记待补、候主理/定级权属窗落值。

**验收件路径与判读**
- `.collab/audits/节点4独立验收-TK-UNIGW-FRAMENAN-20261215-1.md`＝在场 ✓·总判行现读＝「红0·黄0·绿8（V-1…V-8 全臂）·备注5·观察2·**总判＝通过（收口门绿）**」（:13）＝与收口笔面值「绿8红0」对咬 ✓。
- `.collab/audits/收口登记-TK-UNIGW-FRAMENAN-20261215-1.md`＝在场 ✓。
- 票本体在场＝`.collab/tickets/TK-UNIGW-FRAMENAN-20261215-1-framenan-nan.md` ✓。

**抽验点现跑**
- `monitor/monitor.js` 现读钉值＝:51 `Number.isFinite(x)` fmt 卫臂＋:706/:767 两腿共用 `numPair` 取值序行恰两枚（禁语义分叉·判词3）在场 ✓。
- `tests/selftest_monitor.py` 现跑＝rev-FRAMENAN 七枚随码钉**全绿**（卫臂五臂→en-dash／两腿取值序锁 legs=2 old=False／G-N1 数值标量42·数组计数3·缺位en-dash·布尔卡不再显1／G-N3 标量子行不破／G-N5 fail-soft 一行 unavailable／DOM grep NaN=0 hits=[]）✓。
- 全册读数如实登记＝现跑 **90/92 PASS·红1**＝该红格＝`LEDGERALL S-3/S-4` requests 表钉（INTK-0008 载荷面·后于本票的台账族改动所引）＝非 FRAMENAN 票射程＝FRAMENAN 基线读数（当时 92/92）与本票载荷面零冲突＝如实登记不折算。

**结论＝相符（可补签走账）**——链面三笔＋验收件（绿8红0）＋收口登记件俱在场；缺陷链两迁闸面注记＝severity 定级面值票面未在册＝走 (3→4)/(4→5) 迁移前候定级落值（登记待补一目·不碍本复验判词成立）。

---

## 总判（逐枚一行）

| # | 票号 | 结论 |
|---|---|---|
| 1 | TK-UNIGW-CTKEYS-20261214-1 | **不符（登记待补）**＝链面两笔相符，QA 五格绿底专件在 `.collab/audits/` 不在场（判词实体居 DECISIONS 誊录面·读数绿绿黄绿绿附一黄·黄点已闭合）＝补签前候另窗补专件或票面表勘正 |
| 2 | OPS-1215-BATPY-1 | **相符（可补签走账）**＝微档三签档复验物两型在场＋bat 现读钉值对咬 |
| 3 | TK-UNIGW-GATEACCT-20261215-1 | **相符（可补签走账）**＝附勘正一行：9251e38 已 revert＝现行有效＝4ee015e＋绿6读数 |
| 4 | TK-UNIGW-OBSFACE-20261215-1 | **相符（可补签走账）**＝契约 v3 现势在岗＋验收绿8 |
| 5 | TK-UNIGW-FRAMENAN-20261215-1 | **相符（可补签走账）**＝验收绿8红0＋七钉现跑全绿；注＝severity 定级面值票面未在册＝缺陷链两迁闸前候落值 |

- 挂起两枚确认行＝`OPS-1215-LEASEFLOW-1`／`TK-UNIGW-SUBLEGSW-20261213-1` states.json 现读＝`挂起-收口`＝J-1 面值已落账＝不属本批。
- 本窗合规自陈＝只读＋写出本判词件（`.collab/audits/` 本席写域）；零走账、零 commit、零改码；无账本外状态源引用；测试现跑＝只读消费（无写面触达）。
- 判词效力注＝本件＝真复验判词＝供主理走账补签输入（追签先例 #118/#131）＝各签仍归对应签字席按本件复验物出签＝本席不自写自判后续签链。

---

## §5-append · FRAMENAN 定级登记笔（2026-12-20 续窗 · QA 席 · 对本件 §5「severity 定级面值未在册」一目的闭合笔）

- 本笔性质＝定级登记（定级权限＝审计席复验·主理指派面值在册＝P0/P1 候人类终裁链本票不触发）；append-only＝§5 原判词行零回改＝§5「登记待补」一目由本笔闭合。
- 现读输入三件（本窗实算 sha 前16）＝票面 `4de09672c8dc757a`／节点4 验收件 `92be2e83d610ac8c`／收口登记件 `0b51575efd5ea94a`；锚＝开窗 HEAD `50fde0c`。
- **危害观测量现读归纳（定级输入＝三件白纸面，非推定）**：
  - 病灶＝显示层＝fetch-frame 骨架主数值位对非数值标量无卫臂→字面 "NaN"（有值假象误导形）；数据面有罪无罪票面白纸＝数据路 200＋键齐＋标量子行正常＝**非数据失真**；
  - 服务面＝收口登记件白纸「零滚码零中断零杀进程＝看护/三腿 1101/2001/3001/8787 全程零触」＝**非服务中断**；
  - 数据/密钥面＝节点4 V-8 即焚反证两册 sha 恒等＋key 明文零命中＝零损毁；
  - 残留观感项＝V-7 capability 卡 epoch→GB/s 单位语义＝收口窗已裁「白纸挂账候需不立薄刀」＝登记级不入危害面。
- **P1 三理由对位（DEF-LIVE-2 先例判框＝P2/P1 分界锚）**：①实发生产伤害→**无**（纯渲染腿＝无 GPU/算力/任务级伤害＝与 CONDENSEG 定级件 §四「已实发算力白烧＋册面污染」形态相反）；②主验收锚恒不可证→**无**（G-N1 七卡 DOM 逐枚读数＋截图工件 `7e1e0dec…` 已在盘直证）；③可达性恒缺口→**无**（修复后 f93eb94 载荷已生效＝8080 每请求现读新码 V-6 坐实）＝三理由均不入 P1。
- **定级登记面值＝P2**（观测量＝显示层误导形显示＋无实发伤害＋载荷已修复在岗＝P2 成立；无升级依据＝如实登记不升）。
- **流程后果（走账引用面值）**：P2 ∉ `GRADES_REQUIRING_CONFIRM {P0,P1}`（state-transition.py :50 现读）＝§18⑩ 定级确认前置签收闸对 (3→4)(4→5) 两迁**不适用**＝走账迁移携 `--severity P2` 照登即可、**无需** `--severity-confirmed`；账本 `grade_confirm` 字段将随迁笔落 "P2"。
- 双复核面如实登记＝CONDENSEG 双定级复核件系 P1 档义务面（§18⑩ 需确认收集）＝P2 档不入该收集＝本笔单席登记即闭合§5 待补目；若主理或后续 fresh 窗认更高档＝须重开双复核＋人类终裁链再改面值＝本笔构成 P2 事实面依据件。
- 本笔合规自陈＝写域仅本件 append（`.collab/audits/`）；零走账、零 commit、零改码；状态变更零手改账本＝定级面值经迁移笔 `--severity` 入账归主理走账。

（§5-append 定级登记笔·完）

# 签认批 · ZOMBIECLEAN 本票＋四补签票 · QA 审计侧 · 沈得严 · 2026-12-20

- 席位＝software-team-qa（ticket-scoped 续窗·承本窗真复验批件 `.collab/audits/真复验批-ZOMBIECLEAN-20261220.md` 上下文＝该件各小节即本批复验物）·2026-12-20
- 追签先例＝CONDCACHE #118／REFLATENT #131；三签合一预签先例＝VISQUERY #151；补签硬律＝裁面 §〇/§二「每一签必经真复验」＝本批各签复验物逐枚具名在册
- 写域＝`.collab/audits/`（本件＋真复验批件 §5-append 定级笔＝两笔）；零走账、零 commit、零改码、零手改账本
- claim 登记表引用申报＝本批工件零引用 claim-commitment-governance claim 登记表内主张＝投递前对账槽行义务不适用（如实申报，非缺槽行）
- 签字名原文＝§三清单（供主理 `state-transition.py --sign` 走账逐字引用＝名从脚本 SIGNSETS 现读：节点1「QA可验收性签」／节点2「QA质量属性审计签」／节点3「QA充分性签」／节点4「QA审计签」）

---

## §一 ZOMBIECLEAN 本票三签（票面 `TK-RULE-ZOMBIECLEAN-20261220-1`·票型＝流程变更·全量档）

### 签1 · 「QA可验收性签」（节点1 离开）＝同意挂签

- 复验物＝票面 §③ 验收标准段现读（本窗实算票面 sha `b4ab46247360753e`）＝验收格全部机械可判：四臂格（租约票据臂 INFLIGHT 分母瘦身读数／`leases_closed_exempt` ≥26／`projection_drift: 0`／`intake_pairing_drift: 0`）＋终跑 `diff: 0` 闭合格＋七枚僵尸票号 states 终态现读格＋`correction_registration` 计数 ≥4 格＋`"cleared": true` 计数＝0 格＋`leases.jsonl` 行数 ≥ 基线 append-only 格＝每格命令形制＋钉值成对＝无可判性缺口。
- 按臂拆钉诚实性＝J-3④ 定案随动在册（包腿入场条件格具名引用包维护薄票＝未入场态该臂照呈不称收口＝验收格不自欺）✓。

### 签2 · 「QA质量属性审计签」（节点2 离开）＝同意挂签

- 复验物＝`reconcile-daily.py`（SOP 包面·现读 sha `45059798a296d299`）J-3 增腿段逐段核：
  - **D-65 单源**＝`closed_ids()` :87-96＝判定界经 import 消费 `lease-issuer.closed_ticket_ids`（`lease-issuer.py` sha `1b6685db3a7c7048`·CLOSE_ACTIONS :50／closed_ticket_ids :123 在场）＝reconcile 内零复写收口判定＝同源分叉零发生 ✓
  - **保守照呈·零 fail-open**＝装载失败 except → 空集＝orphan 不剔＝漂移照呈（:95-96）＝判不动就照呈沿 `state_rank` 保守向同律 ✓
  - **具名剔除非隐藏**＝orphan＝租约票ID − states 键集 − closed 集（:347-351）＋剔除计数 `leases_closed_exempt` 照出读数 JSON（:388）＋配对臂核销计数 `pair_corrected`（:379-380, :389）＝消差不藏差 ✓
  - **零自动修账**＝本脚本全文件唯一写面＝`append_report`（:233-250·「呈报」类 append）＝无 `save_states`／无 states.json 写口／无 ledger/leases 行删改 ✓
  - **零删行**＝`correction_set`/`pair_items` 消费＝内存态过滤呈报面、账本行零触（:67-74「append-only＝消费不删行＝史实锚存续」注释腿兑现于码） ✓
  - **`cleared` 行语义零误触**＝:341-343 清集语义保留对齐 write-guard＝真在飞不误拦 ✓
- 登记级一项（不碍本签）＝裁面 J-3②⑤「随码自测夹具三态」＝包面 grep `leases_closed_exempt`/`pair_corrected` 仅本体命中＝未见随码夹具件＝该义务归专家包维护薄票写权面（主理装配面）＝如实登记候该薄票面闭合，非本票消费面改判缺陷。

### 签3 · 「QA充分性签」（节点3 离开）＝同意挂签

- 复验物＝票面 §② 规格三载荷 ↔ §③ 验收格覆盖对读：载荷①（七枚补签）→终态现读格＋链面推进臂 §五目4 自灭读数＋真复验批件判词面承载逐票实然；载荷②（26 枚无票据笔清账）→INFLIGHT 瘦身即效格＋`leases_closed_exempt` ≥26 格；载荷③（4＋13 漂移归位）→`projection_drift: 0`＋`intake_pairing_drift: 0` 按臂格＝三载荷全覆盖无漏项；
- 诚实面在册＝「未入场态本臂照呈＝本票不称收口」白纸＝充分性不自扩（不假装一格盖全）；禁第三通道（删行/手改/静默豁免）已入 §② 禁动面白纸 ✓。

---

## §二 四补签票 · 逐票签认行（真复验批件各小节＝复验物已在本窗上下文·不复用他席读数）

### OPS-1215-BATPY-1（维护票·微档通道）

- 「QA审计签」（节点4）＝**同意**——复验物＝真复验批件 §2（结论＝相符·可补签走账：重做窗 `6cae21f`＋收口座 `4d96755`＋验收件 `节点4独立验收-OPS-1215-BATPY-1-重做窗.md`（sha `498530ff1cb54e37`）红0黄0绿4＋收口登记件（sha `fc378225b06b49e6`）在场＋bat :8-16 解释器缺省序四臂现读对咬）；修票勘正后通道＝失效旧链白纸 `01b4f67`→revert `91c4210`→装配裁定 `987ced8` 在册、现行有效＝重做笔。
- 「QA可验收性签／QA质量属性审计签／QA充分性签」历史件同意行＝**同意在册**——但通道注随登＝按裁面 §二该票走**微档减签档（--micro·1/4/6 三签档）**＝脚本 MICRO_SIGNSETS（state-transition.py :41-45）节点1/2/3 签字集**不含三枚 QA 签**、节点4 签字集＝["工程师交付签"]亦不含「QA审计签」＝微档通道下 QA 侧唯一签＝**节点6「full-rollout（QA按声明判据单签）」**（该签属后续走账窗＝非本批＝届时另出微档 full-rollout 判词件为复验物）。若主理改走全链档＝本行各同意面全部生效照挂。

### TK-UNIGW-GATEACCT-20261215-1（开发票）

- 「QA审计签」（节点4）＝**同意**——复验物＝真复验批件 §3（相符：施工 `cad991b`＋重做窗验收件（sha `a62bf6ee2ad0ce19`）红0黄0绿6＋收口登记件（sha `e352f0dcf35e61aa`）在场＋`collector_proxy.py` :2255/:2303 kind 行制钉值现读＋`selftest_gate_registry.py` 8/8 绿）；修票勘正后通道＝**9251e38 已 revert（`69fc633`）＝走账引用从现势 `4ee015e`＋绿6读数**（批件 §3 勘正一行随登在册）。
- 「QA可验收性签」节点1＝同意（重做窗验收件＋收口登记件历史件在场）；「QA质量属性审计签」节点2＝同意（同上）；「QA充分性签」节点3＝同意（验收臂 V-1…V-6 全臂覆盖票面验收格）。

### TK-UNIGW-OBSFACE-20261215-1（开发票）

- 「QA审计签」（节点4）＝**同意**——复验物＝真复验批件 §4（相符：施工 `ec775bf`＋装配腿 `f110304`＋收口座 `9bee236`＋验收件（sha `c3841d97330c4f4d`）红0黄0绿8＋收口登记件（sha `a1b3a36e22be44f8`）在场＋契约 v3 现势在岗＋`selftest_observability_container.py` 26/0）；修票勘正后通道＝无失效链（该票链面单链·G-O6 观察→FRAMENAN 缺陷承接链衔对咬在册）。
- 「QA可验收性签」节点1＝同意；「QA质量属性审计签」节点2＝同意；「QA充分性签」节点3＝同意（各据＝批件 §4 复验物三型在场）。

### TK-UNIGW-FRAMENAN-20261215-1（缺陷·附定级面值）

- 「QA审计签」（节点4）＝**同意**——复验物＝真复验批件 §5＋本窗 §5-append 定级登记笔（相符：施工 `f93eb94`＋收口座 `3abb0fe`＋验收件（sha `92be2e83d610ac8c`）红0黄0绿8＋收口登记件（sha `0b51575efd5ea94a`）在场＋`monitor.js` fmt 卫臂/numPair 两腿钉值现读＋FRAMENAN 七枚随码钉全绿）；修票勘正后通道＝rev-2 黄1（C8 措辞）勘读法「零触天然保持禁滚钉」已在票面转正笔在册＋五钉 sha 恒等反证在册。
- **定级面值＝P2**（登记笔落 §5-append：观测量＝显示层 NaN 卫臂缺失＝非数据失真非服务中断；DEF-LIVE-2 三理由对位均不入 P1；P2 ∉ {P0,P1}＝§18⑩ 定级确认前置签收闸对 (3→4)(4→5) 不适用＝走账携 `--severity P2` 照登即可、无需 `--severity-confirmed`）。
- 「QA可验收性签」节点1＝同意；「QA质量属性审计签」节点2＝同意；「QA充分性签」节点3＝同意（各据＝批件 §5 复验物＋G-N1…G-N5 五格全臂）。

### 挂起两枚确认行（沿批件在册·不重复复验）

- `OPS-1215-LEASEFLOW-1`／`TK-UNIGW-SUBLEGSW-20261213-1`＝J-1 定案面值 `挂起-收口`（--human-direct 归人类直通入口）＝QA 侧零签可出＝补任何签即伪造沿裁面 §二白纸。

---

## §三 签字名原文清单（走账 `--sign` 逐字引用面值）

三签＋审计签通用名（四补签票与 ZOMBIECLEAN 共用·脚本 SIGNSETS 现读恒等）：

1. `QA可验收性签`（挂 1→2）
2. `QA质量属性审计签`（挂 2→3）
3. `QA充分性签`（挂 3→4）
4. `QA审计签`（挂 4→5）

后续节点 QA 面值预告（非本批出签·走账时归对应后续窗）：节点5 `release-qa签`＋`集成验收结论`；节点6（→完结）`full-rollout（QA按声明判据单签）`。

走账面值备注（走账侧现读发现·如实呈报不代改）：

- 4→5 迁移必带 `--return-type 完成`（脚本 :196-198 回流四型闭集强制）；
- FRAMENAN 两迁（3→4/4→5）携 `--severity P2`（P2 闸不适用＝无需 `--severity-confirmed`）；
- **BATPY-1 微档面值失配警注**＝脚本 `MICRO_TYPE = "维护"`（:40）而 states.json 现读该票 `ticket_type = "维护票"`＝`--micro` 迁移按**调用参数**判票型（:188-189 比参数面非 states 值）＝走 --micro 链时每次迁移调用须携 `--ticket-type 维护`（具名值）方可过闸；若携 `--ticket-type 维护票` 或不携＝REJECT「微档减签档仅票型＝维护可挂」＝属走账操作面值、非账本回改（states 现值禁手改沿票面禁动面）；
- 账目勘正沿批件随登＝GATEACCT 走账引用从 `4ee015e`（非已 revert 的 `9251e38`）。

---

## 哈希链（本批输入面 sha256 前16·本窗实算）

- ZOMBIECLEAN 票面 `b4ab46247360753e`／裁面 `65ca6c81e598306a`／真复验批件（append 定级笔前值）`df32aa8dcb2ed4d8`
- BATPY：验收-重做窗 `498530ff1cb54e37`／收口登记 `fc378225b06b49e6`
- GATEACCT：验收-重做窗 `a62bf6ee2ad0ce19`／收口登记 `e352f0dcf35e61aa`
- OBSFACE：节点4 验收 `c3841d97330c4f4d`／收口登记 `a1b3a36e22be44f8`
- FRAMENAN：票面 `4de09672c8dc757a`／节点4 验收 `92be2e83d610ac8c`／收口登记 `0b51575efd5ea94a`／截图取证件 `GN1-QA窗-fetchframe真值臂-20261215.png` `7e1e0dec0e6b298c`（在盘复核＝与节点4 件所记恒等）
- 脚本面：`reconcile-daily.py` `45059798a296d299`／`state-transition.py` `9582eabbdc25e623`／`lease-issuer.py` `1b6685db3a7c7048`
- 锚＝开窗 HEAD `50fde0c`；states 现读＝四补签票＋ZOMBIECLEAN 均 `state=1`（各票型面值随批件沿册）

## 席位申报

- 写域＝`.collab/audits/` 两笔（本件＋真复验批件 §5-append）；代码域／票面／账本三件／`docs/`／`.archive/`／SOP 包面零触；零 commit；
- 零走账＝未调用 `state-transition.py`／`lease-issuer.py` 任何写路径；本批签字面值＝判词件载体＝挂签迁移动作归主理走账（谁签谁复验＝本席只出 QA 席名下单席签，不代架构/产品席）；
- 机械锁绿未当验收绿沿册＝§一签2/§二各行输入＝现读码段＋落盘判词件＋取证工件，未以 selftest 绿单独凑签；
- 同席多实例＝本窗单实例；真复验批窗＝本窗前一续笔（同 ticket-scoped 上下文）＝非并发；
- 临时工作物＝本窗无落位（读数随件登记）。

（签认批 · ZOMBIECLEAN 审计侧 · 完）

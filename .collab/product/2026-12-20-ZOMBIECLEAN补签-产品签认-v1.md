# 签认回执 · ZOMBIECLEAN 补签批 · 产品席两签×四票 · 2026-12-20

- 席位：产品席（software-team-product，ticket-scoped 实例）
- 性质：ZOMBIECLEAN 执行窗补签批之产品侧签字＝对四张历史补签票出「产品交付签」＋「产品范围签」＝零走账零 commit 零代码（本窗只出判词件，写域＝`.collab/product/` 本件一枚）
- 判据三件＝①各票文件本体现读（`.collab/tickets/`）；②链面收口座笔现读（`git log --oneline -1` 逐枚）；③审计席真复验判词件 `.collab/audits/真复验批-ZOMBIECLEAN-20261220.md`（四枚相符判定＋CTKEYS 经架构席勘正行后通道成立）
- 前窗两签引用不重签＝本席早前已对 ZOMBIECLEAN 规则票本体出产品交付签／产品范围签＝回执件 `.collab/product/2026-12-20-ZOMBIECLEAN-产品两签-v1.md`（链上笔 e1a3649）＝该两签沿规则票面有效＝本窗只补四枚历史票，不重签不覆写
- claim 登记表引用＝未引用＝投递前对账槽行义务不适用（申报行，沿前窗两签同口径）
- 补签合法性依据＝裁面 `.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md` §二真复验补签律＋追签先例 CONDCACHE #118／REFLATENT #131＝本窗四签均以真复验判词件为复验物、签字实体落本件，走账挂签归主理经 state-transition.py

---

## 1. OPS-1215-BATPY-1（维护·微档通道＝用户运维体验面·解释器缺省序）

**现读佐证**：票体（定形四臂＋G-P1…P4＋rev-2）在场 ✓；链面重做笔 `6cae21f`＋收口座笔 `4d96755` 当轮现读在场（笔体自呈＝QA 重做窗总判绿4黄0红0＋G-P3 口径差勘误级白纸）；判词件 §2＝**相符（可补签走账）**＋`start-proxy.bat` :8-16 四臂钉值（env 覆写→anaconda 面值→.venv→裸 python＋interpreter 自报行）逐臂对咬直证。

- **产品交付签＝同意**——用户启动体验面实然修复：解释器缺省落回 .venv 致插件装载 fail-soft「门哑」的既患（ENV-MEMO 直证）由钉真主消除，＋interpreter 自报行补可观测臂＋回退臂保留他机可迁＝交付完整、重做窗总判绿。
- **产品范围签＝同意**——写面闭集单枚 `start-proxy.bat`＋不做清单白纸（不动 .venv 装机／不动 start.bat/Start.sh／不动 config proxy_launch）＝范围不伤其他交付面。

## 2. TK-UNIGW-GATEACCT-20261215-1（开发票＝gate 注册台账面·kind 行制记账扩面）

**现读佐证**：票体（设计判词五则＋G-A1…A6＋rev-2 两请示裁）在场 ✓；链面重做笔 `cad991b`＋现行有效收口座笔 `4ee015e`（重做窗版 v2）当轮现读在场；旧收口笔 `9251e38` 已被 `69fc633` 撤面＝失效链白纸（`4ee015e` 笔体自呈）＝走账引用从现势链；判词件 §3＝**相符（附勘正一行）**＋`collector_proxy.py` :2255/:2303 `kind:"gate"` 钉值＋`selftest_gate_registry` 8/8 现跑。

- **产品交付签＝同意**——门命中流量入 requests 册＝账本面补全（comfy 门路此前只兑服务腿册的可见性缺口闭合），kind 行制构造性零污染（`daily_report.py` 归因腿 `not r.get("kind")` 在册）＝用度报表 token 统计不受扩面影响＝既补全又不污染；重做窗总判绿6黄0红0。
- **产品范围签＝同意**——不做清单白纸＝服务腿册形制零动／任务级（prompt_id/outcome/wf_sig）零入内核册／报表形状零改＝两层账分立不伤产物面；勘正读数（现行有效＝`4ee015e`＋绿6）已落 ZOMBIECLEAN 票面载荷① #3 行＝引用源在册有据。

## 3. TK-UNIGW-OBSFACE-20261215-1（开发票＝监控可观测面·fetch-frame／契约 v3）

**现读佐证**：票体（设计判词六则＋G-O1…O6＋rev-2 排程裁）在场 ✓；链面施工笔 `ec775bf`＋装配腿 `f110304`＋收口座笔 `9bee236`＋回执入册笔 `42e6146` 当轮现读在场；判词件 §4＝**相符（可补签走账）**＋契约现势 v3 白纸认账 rev-OBSFACE＋`monitor.js` :743-746 fetch-frame 臂／`config.json` :137/:143 render_hint 申报面值在岗＋`selftest_observability_container` 26/0 现跑；G-O6 NaN 观察＝裁a 立缺陷票由 FRAMENAN 承接（链衔对咬，FRAMENAN 七钉现跑全绿＝观察已闭）。

- **产品交付签＝同意**——监视页可观测体验实然兑现：七节申报卡从「dropped 空壳」（Y2 病灶）到经门内只读路自渲染真数据＋断源臂 unavailable 一行 fail-soft 不拖整页＝用户看得见且坏源不炸页；NaN 残留观察已由后票闭环＝现势干净。
- **产品范围签＝同意**——门闭集只扩两枚 GET 只读前缀／default-deny 零放宽／组件枚举只扩通用一枚不扩七枚域词汇／契约 v2→v3＝向后兼容超集（缺 source_face 段退化为元数据卡现势合法）＝对外插件契约面不伤既有申报。

## 4. TK-UNIGW-CTKEYS-20261214-1（契约整改票＝business_gate 扩 gate_target/gate_serve 两可选键）

**现读佐证**：票体（§①′ 形状规格＋§② 写集闭集＋§③ G 系＋§六候裁三枚已落值）在场 ✓；链面开票笔 `7ceebee`＋契约 v0→v1 转正誊入笔 `12d366a` 当轮现读在场（笔体自呈＝黄点闭合＋QA 五格绿底转正措辞）；判词件 §1＝链面两笔相符 ✓＋载荷现行效力 ✓（契约现势 v3 谱系·§版本行白纸认账 v0→v1 rev-CTKEYS＋`plugin_registry.py` :77-78 BG_KEYS_CLOSED 四键闭集在岗＋`selftest_plugin_registry` 53/0 现跑）；原判「不符（登记待补）」一目＝票面表「QA 五格绿底专件」未落盘、判词实体居 DECISIONS 誊录面读数绿绿黄绿绿附一黄（黄点已由转正笔白纸闭合）——**该目经架构席修票权勘正已落字**＝ZOMBIECLEAN 票面载荷① #1 行「链面实然」改判措辞＋:54 修票随注（append 型修票·依据＝真复验判词件）现读在场＝裁面 §二补签通道成立。

- **产品交付签＝同意**——契约 v1＝向后兼容超集：三级回退链末臂＝现网逐字节对等（G4 格＋现网零两键现势）＝现势网关行为零变；`gate_target`（虚拟管理口身份）／`gate_serve`（服务腿真实回环口）两键语义落契约＝MMD 整合的产品集成语义前置已兑现且现行效力在岗（乙问✓）＝交付完整。
- **产品范围签＝同意**——写集闭集 exact＝契约一枚＋码面四枚（registry/bootstrap/两测试册）＋禁动面白纸（插件转递副本 blob 恒等／config 运行态零写／gate_registry 五段骨架零触／引擎模式 llm-basalt 零两键合法）＝插件面与引擎面两侧现形制皆不伤。

---

## 产品席无保留声明

四票现读＋真复验判词件对读，产品面无异议、无保留项。两处账目形制差——CTKEYS「五格绿底」措辞 vs 誊录面读数绿绿黄绿绿、GATEACCT 旧收口笔 `9251e38` 失效链读数——均系登记面勘正事项，已由架构席修票随注（append 型）落 ZOMBIECLEAN 票面且与审计席读数对齐＝登记级，不构成产品交付面异议。

## 签字表态（四票×两签）

| 票号 | 产品交付签 | 产品范围签 |
|---|---|---|
| OPS-1215-BATPY-1 | 同意 | 同意 |
| TK-UNIGW-GATEACCT-20261215-1 | 同意 | 同意 |
| TK-UNIGW-OBSFACE-20261215-1 | 同意 | 同意 |
| TK-UNIGW-CTKEYS-20261214-1 | 同意 | 同意 |

签字名原文供走账席引用：`产品交付签`／`产品范围签`（逐票挂签＝每票两枚，沿各票补签通道；挂签走账归主理经 state-transition.py）。

# TK-UNIGW-HOOK-20261213-1 开发票草稿（开发·刀四）：B 区挂点化＝GWABSORB／引擎观察两语义的插件挂点抽取（内核只出挂点位＋fail-soft 缺位现势对等·A 契约字节对等守卫格入验收）

- Status: **正式**（QA 票前复核黄放行（红0黄1＝G6 数字勘正）→候裁主理直裁 H-1 甲＋载体①（呈拍自检＝手段级）→黄一枚＋随修两则随修注落票→主理转正 2026-12-13·沿 KERNEL4 四票先例）；不落代码＝票面先行，施工候排刀闸点名。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`8e51cfc`（main＝origin 齐平）；`git status --porcelain`＝四枚未跟踪件全居 ENVFACT 在飞写集（`gateway/env_probe.py`·`gateway/env_profile.py`·`data-defs/env-profile-keys.md`＝工程席在飞票 TK-UNIGW-ENVFACT-20261213-1 产物＋`.collab/outbox/EXT-2026-12-13-NAS-AZERO-TOUCH-v1.md`＝主理出件）＝跟踪面零脏。
- 现场码 blob／行数（当轮 hash-object 现钉）：`gateway/collector_proxy.py` `b107a2f4433088e6b1894899dfc02e21a8934767`／**2265**；`gateway/plugin_registry.py` `324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／**212**；`gateway/observability_container.py` `a7a86fda51c3fd990df51fb5cb1e9e4d48b56811`／**110**；`tests/selftest_proxy.py` `934cd7aad54b967ad1693e4c5ab2b6a3f6839128`／**3253**。
- 前置票登记＝`TK-UNIGW-REG-20261213-1`（**完工在场**：节点4 收口在册，`gateway/plugin_registry.py` 现读在场 blob 上钉）＋`TK-UNIGW-OBS-20261213-1`（**完工在场**：收口登记笔 682bbfb 在册，`gateway/observability_container.py` 现读在场）。两枚均为消费对象在场制＝本票可审可转正。
- ENVFACT 撞面登记＝ENVFACT 写集（其租约段现读）＝env_probe/env_profile/data-defs 注记/tests/monitor_ext import 腿＝**不含 `gateway/collector_proxy.py`**（该枚在其 deny_globs）＝本票与其写集零交集；串行开工序沿排刀闸点名，本票不自排。
- 编号自查＝tickets 桶＋tickets/drafts＋`.collab/ledger/`＋全 `.collab/` grep "TK-UNIGW-HOOK"＋git log 全量 grep "HOOK" 当轮现读＝**全部零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-HOOK-20261213")[:16]`＝**`eb2d0c1a310a8fd4`**；含顺位后缀现算 `sha256("TK-UNIGW-HOOK-20261213-1")[:16]`＝`8d66ac5518adf45c`
- 候裁点＝一枚（H-1 挂点清单闭集）＝见 §六 候裁单列（起草席不自拍）。
- 止痛归因声明＝不适用
- 三问可答字段＝豁免申报一行＝机制本体真源＝设计 §四-2/-4 判词＋架构书 §六 刀四条目（已裁面），本票＝挂点位实装笔。
- 三域归属＝仓机制层
- 威胁实例背书＝推演标＋禁入排程重档＝挂点若做成「内核 import 插件代码取语义」＝红线（架构书 §七「内核永不 import 插件代码」）被结构性击穿＝插件域与内核域不可逆缠死；真源先例＝plugin_registry.py docstring 同款红线自述在册。零实发，如实标注。
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§六 刀四＋§七 红线；`.collab/designs/TK-UNIGW-20261213-design.md`（blob `64e2068d…`／292 行）§四-2/-4/总判词＋§六 刀四行；`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§二（业务门交接形制）＋§五（注册生命周期）。
- 产品符合性确认＝零用户可见行为变化（挂点缺位＝内核默认路径逐字节现势＝申报一行）。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- 架构书 §六（blob `185b1fc3…` :36-42）＝施工路线＋「每刀沿册投产硬门＝消费腿持 key 前置闸＋A 契约面零触碰＋append-only＋换窗权属用户口令（开发调试期换码窗主理自主沿长期裁定）」；§七（:44-48）＝「内核永不 import 插件代码；依赖图单向」。
- 设计 §四（blob `64e2068d…` :155-166）＝判定真源：**-2 B2 引擎观察面＝可拆（探针插件）**（纯 urllib＋TTL 缓存元组、无闸内状态、唯一外溢＝engine_live 进状态报文＝插件供值契约「键缺席语义」先例在册）；**-4 B4 GWABSORB＝可拆（契约改写插件候选）**（纯函数族、调用点三处可挂单一 hook、默认 opt-in 先例、400 合成文案字节对等＝NAS 契约面＝插件须字节级自证＝守卫格随册滚用）；**总判词**＝「B4 可挂点拆、B2 探针可拆、B1/B3 留内核（前者挂点化、后者随 chat 协议插件语义走）」。
- 设计 §四-1（:159）＝B1 排队闸「插件化＝挂点化非搬家」＋「此层收益薄，YAGNI，**不建议排刀，只登记**」；§四-3（:161）＝B3 usage「深耦合须留内核…拆走＝对字节契约风险最大的一类」。两枚＝本票**射程外点名**（不入挂点清单＝勿混入）。
- 契约 §二（blob `878c3212…` :51-55）＝业务门＝route_prefixes 流量交接口径＝**流量挂点非语义挂点**；契约 §五（:71-77）＝注册表＝内核侧声明件＋字段增删必经票三处一体。
- 现码锚（collector_proxy.py blob `b107a2f4…`／2265·当轮现读）：**GWABSORB 节**＝:1275-1359（注释块 :1275-1286／`_CTX_SLACK` :1287／`_ROOM_RE` :1288／`_FIT_RE` :1289／`_overflow_plan` :1292／`_anthropic_overflow` :1326／`_fit_rewrite` :1334；调用点三处＝:1555-1566 responses 面／:1726-1735 chat-first-400 面／:1812-1818 anthropic 面）；**引擎观察节**＝:313-510（`_ENGINE_LIVE_TTL_S` :314／`_engine_live_cache` :315 无锁重绑元组纪律白纸 :316-318／`_engine_key` :341／`_engine_fetch` :358／`_pos` :373／`_live_lineage` :377／`_live_prom` :409／`_live_llamacpp` :425／`_LIVE_PROM_NAMES` :450／`_engine_live_snapshot` :455／缓存写 :510）；**usage 解析节**＝:1224/:1231/:1237-1274（调用点 :1778/:1784——本票零触碰＝§四-3 判词在册）。
- A 契约面四键零触碰真源＝unified-status/v0 报文 `_gateway_status_payload` :653-698／chat 转发字节（:1361 Handler 族）／计量出口行契约（TK-METEREXIT-SYM-20261212-1 在册件产物＝`/ledger-metering` :1954 接线）／401 报文形制（GWKEYAUTH 册）。
- 字节对等守卫格现面＝`tests/selftest_proxy.py` INTK-0080 组（现读 :1985-2070＝静态六锚针＋A-5 旗关三形状字节对等＋旗开重放环）＝本票验收 G4 点名对象。
- 版本针先例册＝GWKEYAUTH A-9 互斥注（selftest_proxy :2008-2016 注释白纸）＝「版本字符串针随 bump 跟随＝族针一枚＋旧值零锁」先例在册。

## 〇、四字段自包含

### ① 目标

一句话终态＝内核新增挂点件一枚 `gateway/hook_registry.py`（挂点注册/调用/fail-soft 三原语）＋`collector_proxy.py` 两个语义族出**挂点位**（GWABSORB 三调用点前插一次挂点问讯、引擎观察快照取数位前插一次挂点问讯——**缺位＝现路径逐字节现势**）＋`tests/` 守卫一枚——**本票只定义挂点位与 fail-soft，不搬家任何语义**：GWABSORB 纯函数族、引擎观察探针族全部留在内核原位＝语义搬挂点后（实现体出内核入插件域）归插件重构刀另行开票（候裁面外登记＝见 §四）。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/hook_registry.py            ← S-1 新建：挂点注册内核件
gateway/collector_proxy.py          ← S-2 修改：两语义族挂点位（insert-only 纪律沿 GWABSORB S-3 先例）
tests/selftest_bzone_hooks.py       ← S-3 新建：机检守卫册
```

**S-1 挂点注册内核件**（纯 stdlib；import 面＝stdlib ∪ {plugin_registry}〔同内核族非插件代码，沿 OBS 容器先例〕；永不 import `collector_proxy`／永不 import 任何插件代码——红线＝架构书 §七）：

1. `HOOK_IDS` 挂点闭集枚举真源（码面＝唯一真源）＝**候裁 H-1 射程**＝缺省起草值 `{absorb_plan, absorb_rewrite, absorb_synth_message, engine_live_provider}` 四枚（B4 三函数对位三枚＋B2 探针对位一枚）。
2. 注册原语：`register_hook(hook_id, fn, source)`＝`hook_id ∉ HOOK_IDS`＝drop＋一行归因永不 raise（闭集形状查沿 K-6「禁查语义词表」两立律＝只查挂点号在场不查语义）；`get_hook(hook_id)`＝缺位返回 `None`；`clear_hooks()`＝测试复位腿。
3. 调用纪律（码面 docstring 白纸＋S-3 守卫钉）：`get_hook` **只允许缺位回落内核默认**＝返回值 `None` 是唯一缺位语义；挂点实现体抛任何异常＝调用侧 try/except 吞一行归因→内核默认（fail-soft＝F-4 族滚用）；挂点问讯＝单 dict 查表，缺位时零额外开销（热路径注释具名）。
4. 注册来源闸：注册原语只接受内核族调用（本票无声明式申报载体＝见候裁 H-1 附段与 §四）。

**S-2 collector_proxy 挂点位（insert-only·不触任何节奏线）**：

- **GWABSORB 三调用点各插一次问讯**（不删不移不改既有行）：
  - 调用点①（responses 面 :1563）：`plan = _hook_or("absorb_plan", ...) or 内核 _overflow_plan(...)` 形制＝挂点位在 `_overflow_plan(` 调用前；
  - 调用点②（chat-first-400 面 :1733-1735）：挂点位覆 `_overflow_plan` 与 `_fit_rewrite`（`_fit_rewrite` 按 H-1 拆两枚挂点号；缺省＝两枚各自缺位各自回落）；
  - 调用点③（anthropic 面 :1814-1817）：`_anthropic_overflow(` 调用前＝`absorb_synth_message` 挂点位。
- **引擎观察快照位问讯**（`_engine_live_snapshot` :480 缓存判定之后、adapters 分派之前）：挂点位＝`engine_live_provider`（命中＝其返回快照**仍写 TTL 缓存**＝缓存归内核、语义归挂点＝探针插件不绕缓存打热路径；缺位/异常＝现 adapters 逐字节现势）。
- 挂点问讯腿经 `hook_registry`（内核 import 内核＝合规；方向零倒置）。
- **零触碰清单**＝usage 三型解析（:1224/:1231/:1237-1274＋调用点 :1778/:1784）／排队闸 Gate 族 :153-302／`_gateway_status_payload` :653-698／鉴权族与 401 报文／`/ledger-metering` 接线与 envelope 装配／Recorder 族 :131-150／`GATEWAY_VERSION`（是否 bump＝候裁 H-1 连带面随拍登记；若裁 bump＝守卫随动沿 GWKEYAUTH 族针先例，本票缺省不 bump＝挂点缺位零行为变）。

**S-3 守卫册**（免真机 in-process＋现役 proxy 子进程套滚用夹具面）：

- T1 缺位对等钉＝零注册时 GWABSORB 旗开三形状（fit/synth/anchor-miss）与引擎观察 adapters 读数＝改动前逐字节对等（复用 INTK-0080 夹具语义自跑，不 import selftest_proxy）；
- T2 fail-soft 钉＝注册四挂点各一抛异常实现→各调用点读数＝内核默认逐字节对等＋stdout 一行归因在场；
- T3 闭集形状钉＝`register_hook("not-a-hook")`＝drop＋归因＋`get_hook` 仍 None；
- T4 热路径钉＝engine_live 挂点命中臂仍写 TTL 缓存（第二次问讯不触发 provider 二跑＝夹具计数断言）；
- T5 红线钉＝ast 扫 `hook_registry.py`＋`collector_proxy.py`：零插件词表零动态 import（`__import__`/`importlib` 字样零出现＝挂点注入走对象引用非名册查表）；
- T6 挂点号漂移钉＝`HOOK_IDS` 码面值集与 `collector_proxy.py` 问讯字面（ast 常量提取）对读＝漂移即红（单真源防三源沿 OBS T3 先例）；
- T7 词表纯度钉＝ast 扫 `hook_registry.py` 字符串常量集 ⊆ `HOOK_IDS` ∪ 归因文案族（域语义词零入件＝与 K-6 禁查词表两立律镜像）。
- 运行读数＝`python tests/selftest_bzone_hooks.py` 退出 0。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_bzone_hooks.py` 退出 0（T1–T7 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-3 三枚（写集闭集直证）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- docs/ config.json data/ monitor/ reporting/ gateway/plugin_registry.py gateway/observability_container.py gateway/keyauth.py` 输出**空**（A 契约文档面＋前置票产物零回改直证）；
- G4 **字节对等守卫格**＝`python tests/selftest_proxy.py` 退出 0 且 **INTK-0080 组零反转销账**（静态六锚针＋A-5 旗关三形状字节对等全绿＝挂点位插入不破节奏线直证；沿 GWABSORB「insert-only, no rhythm line touched」先例口径）；
- G5 回归沿册：`tests/selftest_gateway_status.py`·`tests/selftest_meter_exit.py`·`tests/selftest_monitor.py`·`tests/selftest_plugin_registry.py`·`tests/selftest_observability_container.py` 各退出 0（unified-status/v0·计量出口·观察面·注册面不回归）；
- G6 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **11** 恒等（仓根文件数恒等，沿 OBS 先例）；
- G7 红线机检读数＝S-3 T5 输出空违规集；
- G8 挂点闭集恒等读数＝S-3 T6 绿（码面↔问讯字面两面对读）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；缺省零注册＝零可见变化＝零换窗需求；挂点真实提供方上线＝插件重构刀另行开票另行观察（无独立灰度窗）。

**证伪条件（票级）**＝G3/G4 非空/红＝越界或破字节对等＝回退修票；G5 任一红＝A 契约或邻面回归＝缺陷票回流；G7/G8 违规集非空＝红线或三源漂移＝收口门回退。

### ④ 边界约束

- **本票射程＝挂点位＋fail-soft**；语义搬家（GWABSORB 实现体出内核、探针实现体出内核＝「LLM 插件域」实体化）＝**不在本票**＝归插件重构刀届时开票（三处一体随动届时裁）——本票只保证「挂点在位、缺位现势、fail-soft 兜底」三件。
- 排队闸挂点化＝设计 §四-1 判词「YAGNI 不建议排刀只登记」＝**不入本票挂点清单**（点名勿呈）；usage 解析挂点位＝§四-3 判词射程外；chat 协议转发面＝§四 总判词留内核；业务门（route_prefixes 流量交接）＝契约 §二 口径＝归路由门禁吸收门机制票射程——四枚均**不挂候裁**。
- 投产换窗权属＝用户口令专属；开发调试期换码窗主理自主沿长期裁定（架构书 §六 :41 白纸）＝本票开工前置闸＝**换码窗（主理自主沿册）**＋排刀闸点名＋缺位零可见变化＝无独立排窗义务。
- 同源与引用纪律＝挂点号单真源＝S-1 码面（T6 漂移钉）；本票不复写契约正文（只指不搬）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-HOOK-20261213-1]`＋Refs 三钉；施工笔起笔现读覆写 ANCHOR＋重钉 blob。
- 与在飞票关系＝ENVFACT 写集零交集（其 deny 含 collector_proxy＝登记在册）；OBS/REG 产物零回改（G3 直证）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs＝`gateway/hook_registry.py`·`gateway/collector_proxy.py`·`tests/**`（tests 通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/plugin_registry.py`·`gateway/observability_container.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`gateway/env_probe.py`·`gateway/env_profile.py`·`config.json`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/**`·`CHANGELOG.md`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`eb2d0c1a310a8fd4`（族体）／`8d66ac5518adf45c`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍）

- **候裁 H-1＝挂点清单闭集（`HOOK_IDS` 真源容）**：
  - 甲＝**四枚**（起草缺省值）＝`{absorb_plan, absorb_rewrite, absorb_synth_message, engine_live_provider}`＝B4 三纯函数各一对位＋B2 快照供值一枚；
  - 乙＝**两枚粗粒度**＝`{overflow_absorb, engine_live_provider}`＝GWABSORB 整语义一问讯覆三调用点（挂点少＝注入面小；但单挂点吞三调用点语义＝后续搬家刀需自行拆位＝挂点形状与 §四-4「调用点三处可挂单一 hook」判词的字面张力具名登记）；
  - 丙＝主理另定清单（含增删枚）。
  - 附段（随 H-1 一并呈）＝注册来源载体三选项：①仅内核族显式调用（起草缺省＝本票态）；②随 REG `load_declarations` 申报流挂 `hooks` 声明字段（＝契约字段增删＝三处一体＝契约文档＋plugin_registry 校验器＋守卫册随动＝扩票面写集入 docs/——**架构席写域不含 docs/＝转正前须主理定夺是否扩面**）；③另立 v1 契约载体票。推荐＝随甲枝带①（YAGNI＝提供方不在本票＝申报载体届时随插件重构刀三处一体开）。
- 随拍登记（非独立候裁）＝若任一枝致运行可见变化需 bump `GATEWAY_VERSION`＝族针随动沿 GWKEYAUTH 先例（守卫册族针一枚＋旧值零锁）。

**终裁在册（候裁 H-1＋附段注册来源载体三选项·主理已裁·手段级直裁·随黄线放行落笔·正文不回改）**

- **H-1 挂点清单闭集＝终裁＝甲**：挂点闭集四枚＝B4×3＋B2×1＝`{absorb_plan, absorb_rewrite, absorb_synth_message, engine_live_provider}`（起草缺省值转正即终值＝S-1 第1则码面四枚）。乙（粗粒度两枚 `{overflow_absorb, engine_live_provider}`）＝语义族并集吞三调用点语义＝**失拔插粒度＝驳回登记**；丙（主理另定清单）＝**未采登记**。
- **附段注册来源载体三选项＝终裁＝①仅内核族显式调用**（起草缺省成立＝本票态＝S-1 第4则现文即终值）。②随 REG `load_declarations` 挂 `hooks` 声明字段（契约字段增删＝三处一体＝写集入 docs/）＝**归插件重构刀另票**登记（届时随提供方上线随动开）；③另立 v1 契约载体票＝**YAGNI 驳回登记**。
- 随拍登记随甲成立＝甲枝挂点缺位零行为变＝缺省不 bump＝族针随动制沿 GWKEYAUTH 先例不变。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理拍，候裁 H-1 归主理直裁。）

**随修注（QA 票前复核黄线随修·append 段·正文不回改·本注为效力载体·真源＝`.collab/returns/qa/TK-UNIGW-HOOK1-prereview-receipt.md`〔判词＝黄＝放行·红零枚黄一枚 Y1·观察三枚 O1-O3·commit 639d921〕）**

- 随修注①（挂点回读语义写死·QA 观察枚 O3 转正必带）＝S-1 第3则调用纪律补一行白纸＝「挂点返回值在场（含假值）即终值；**仅 `None`＝缺位/异常→内核默认路径**」＝S-2 调用点①示例 `_hook_or(...) or 内核默认` 的 **`or` 回退语义禁用**（甲枝四枚下 falsy 恰等价缺席不出事，然清单返回域不可预设＝回读语义须写死非重合）＝施工时挂点位问讯形制以本注为准，`get_hook` 返回值判缺一律用 `is None`。正文 :52/:58 不回改。
- 随修注②（G6 恒等值 **11→10**·QA 黄 Y1 数字勘正）＝G6 判据面值＝`git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l`＝**10** 恒等（QA 当轮现跑直证＋REG/ENVFACT/WATCH/OBS 四枚先例同判据全钉 10＝票面「沿 OBS 先例」自述与其所引先例面值互斥勘正）。照登 11＝收口 G6 必假红。正文 :83 不回改，G6 效力面值以本注＝**10** 为准。

（终裁＋随修落笔＝架构席起草续接笔·2026-12-13；Status 不动＝drafting→正式转正笔归主理。）

**放行登记（主理·2026-12-13 转正笔·DEC-HOST-20261213-HOOKSEQ-FORMAL 在册）**

- 转正＝Status drafting→**正式**（搬桶 tickets/ 随本笔·沿 KERNEL4 先例形制：QA 票前复核黄放行→候裁主理直裁→随修注落票→转正）。
- 开工前置闸现状＝REG✅ OBS✅（消费对象在场制两枚已闭）；开工＝候排刀闸点名＋换码窗（开发调试期主理自主沿册）；与 SEQLEG 同文件撞面＝两票必串行（码段零重叠白纸在册），先后归排刀闸。

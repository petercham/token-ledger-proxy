# TK-UNIGW-SEQLEG-20261213-1 开发票草稿（开发·内核五件③账本容器 seq 腿）：last-seq 落位＝Recorder 容器补号＋重启续号持久化（历史行豁免枝＝append-only 必然推论·缺位不猜律滚用）

- Status: **正式**（QA 票前复核黄放行必带修注（红0黄2＝Y1 分离锁互斥救济形制＋Y2 G6 数字勘正）→候裁主理直裁 H-1/H-2/H-3/H-4 全甲（呈拍自检＝手段级）→黄两枚＋随修两则随修注落票→主理转正 2026-12-13·沿 KERNEL4 四票先例）；不落代码＝票面先行，施工候排刀闸点名。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`8e51cfc`（main＝origin 齐平）；`git status --porcelain`＝四枚未跟踪件全居 ENVFACT 在飞写集＋主理出件（登记同 HOOK 草稿票开端读数）＝跟踪面零脏。
- 现场码 blob／行数（当轮 hash-object 现钉）：`gateway/collector_proxy.py` `b107a2f4433088e6b1894899dfc02e21a8934767`／**2265**。
- 前置票登记＝无硬前置（本票只触 Recorder 族＝与 REG/OBS/ENVFACT/HOOK 写集零交集成立条件见 §④；HOOK 草稿若转正同触 collector_proxy＝两票串行序与撞面登记＝**以本票 §④ 为准**：HOOK＝挂点位 insert-only 段 :1555-1817/:480，本票＝Recorder 类 :131-150＋实例化段 :2208-2215＝码段零重叠，若主理排并发＝写集同文件＝并发违串行闸精神＝两票必串行，先后归排刀闸）。
- 编号自查＝tickets 桶＋tickets/drafts＋`.collab/ledger/`＋全 `.collab/` grep "TK-UNIGW-SEQLEG"＋git log 全量 grep "SEQLEG" 当轮现读＝**全部零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-SEQLEG-20261213")[:16]`＝**`7e0eec7d22c12462`**；含顺位后缀现算 `sha256("TK-UNIGW-SEQLEG-20261213-1")[:16]`＝`35c5442df4da8c09`
- 候裁点＝三枚（H-1 last-seq 载体落位／H-2 补号粒度／H-3 gate-events "seq" 撞名处置）＝见 §六 候裁单列（起草席不自拍）。
- 止痛归因声明＝不适用
- 三问可答字段＝豁免申报一行＝机制本体真源＝契约 §三 seq 两律（已裁面）＋架构书 §六 未定项「seq last-seq 落位」（本票＝该未定项的裁＋实装载体）。
- 三域归属＝仓机制层
- 威胁实例背书＝推演标＋禁入排程重档＝last-seq 若不落持久化＝每次重启序号从 1 重来＝消费侧（未来 seq 游标消费）拿到重复序号＝账本可定位性静默腐坏且无归因面；真源先例＝契约 K-2「现容器无此状态＝落位归容器票」白纸点名。零实发，如实标注。
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `185b1fc3…`／48 行）§一 内核五件③＋§六 :39/:42；`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§三 :59-63；DECISIONS（blob `b30284a5…`／388 行）CHECKOUT 链 K-2 随枚增补在册。
- 产品符合性确认＝台账新行新增一枚 `seq` 键（增性变化＝旧行零动）；`/ledger-metering` 出口行透传随带该键＝A 侧去重键 (machine_id, stream, file, offset) 零受影响＝申报一行。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- 架构书 §一 内核五件③（blob `185b1fc3…` :12）＝「账本容器＋行契约（Recorder 族锁+append+jsonl+fail-open；信封公共键 ts/plugin_id/row_schema_id/seq；seq 两律见契约 §三）」；§六 :39 票链末位「账本容器 seq 腿（last-seq 落位）」＋:42 未定项登记同名＝本票射程白纸。
- 契约 §三（blob `878c3212…` :57-63）＝**seq 两律（K-2 随枚增补采纳）**：①插件既有历史行无 seq＝迁移时由容器补号或历史行豁免（缺位不猜律沿册）；②重启续号须持久化 last-seq（现容器无此状态＝落位归容器票，正文只点名归侧）。＋信封公共键四枚（ts/plugin_id/row_schema_id/seq）＋「F-13 判不统一＝契约只锁信封公共键」＋JQ4 vport 改名另票先例（:63）。
- 现码记账面（collector_proxy.py blob `b107a2f4…`／2265·当轮现读）：**Recorder 类 :131-150**（`__init__(out_dir, prefix)`＝实例态仅 dir/prefix/lock/day/f 四枚＝**无 seq 状态**＝契约「现容器无此状态」直证；`write()` :139-150＝锁内日册切换＋append 一行＝**唯一实例写出口**）；三流实例化 :2208 `Recorder(out)`（requests）／:2212 `Recorder(out, "gate-events")`／:2215 `Recorder(out, "rejects")`（rev12/INTK-0001 注释在册）；台账行装配尾段 :1829-1837（CANON_INT setdefault :1836→`self.recorder.write(rec)` :1838＝行键现面无 seq）。
- **撞名事实（当轮现读·纪律①同名异实扫描项镜像）**：Gate 队列事件行自带 `"seq"` 键（排队序号：Gate._seq :160-161/:205-206，事件行 :226/:277）＝与信封公共键 `seq`（容器行序号）**同名异实**＝本票 H-3 射程；该键居 gate-events 流（C1 内部流非插件申报流）＝契约纪律①处置先例＝白纸装载映射/豁免登记枝，改名另票沿 vport 先例。
- 出口契约面＝TK-METEREXIT-SYM-20261212-1（已完工在册件）：行透传纯净锁（selftest_meter_exit G2 `set(out)==set(src)` 行键等集＝行增键出口随带＝该锁天然不破）；A 侧去重键 (machine_id, stream, file, offset)＝offset 制与 seq 正交（该票落定登记⑤在册）。
- append-only 沿册＝架构书 §六 :41 投产硬门＋契约 §三 :59「append-only 不改史」＝历史行补号须改旧文件＝违该律＝**历史行豁免枝＝已裁律的必然推论**（非候裁，登记见 §② S-2）。

## 〇、四字段自包含

### ① 目标

一句话终态＝`Recorder` 容器补两腿：**补号腿**（`write()` 内对缺 `seq` 键的行注入该流单调递增行序号，已有键零覆盖）＋**续号腿**（last-seq 持久化落位＝重启后从上次序号续号；落位载体＝候裁 H-1）——历史行一律豁免不改史、fail-open 律不破（序号面任何失败＝降级一行归因，记账永不阻塞）、`/ledger-metering` 出口与 unified-status/v0 零触碰。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/collector_proxy.py          ← S-1 修改：Recorder 类补两腿（＋实例化段随裁微连）
tests/selftest_seq_leg.py           ← S-2 新建：机检守卫册
CHANGELOG.md                        ← S-3 随册登记（若主理裁不 bump＝该枚零差分＝闭集内允许空触）
```

**S-1 Recorder 补腿（类体射程＝现读 :131-150，不外溢语义面）**：

1. **补号规则（写死）**：`write(rec)` 锁内、日册切换前、`json.dumps` 前：`if "seq" not in rec: rec["seq"] = <该流序号>`——**已带键的行零覆盖零重排**（＝gate-events 队列 seq 天然免撞＝H-3 甲枝载体）。序号＝per-Recorder 实例单调整数（粒度＝候裁 H-2）。
2. **续号腿**：`__init__` 装载 last-seq（读失败/缺位＝恢复链见 3）＋每次注入后持久化（载体与写形制＝候裁 H-1；持久化写必经原子形制＝temp＋`os.replace` 重绑，Windows 安全）。
3. **fail-soft 降级链（永不 raise＝沿容器 fail-open 律）**：持久化写失败＝内存计数继续＋stdout 一行归因（＝该运行期内序号连续、重启续号敞口如实归因）；last-seq 读失败/缺文件＝回落推导枝（当流最新日册尾行现读提取 seq＝只读尾行不扫全册；尾行无 seq 或无册＝从 1 起＋一行归因）＝**缺位不猜律**（沿契约 §三 ①括注）＝任何恢复读数只作起点不作断言。
4. `GATEWAY_VERSION` 版本针随册 bump（该键注释白纸「bump with each functional change」:105＝seq 入行＝功能变）＝**目标值当轮施工窗现读顺位随动不预写死**（沿 GWKEYAUTH 族针先例＝族针一枚＋旧值零锁；防与 OPS-1213-WLRETIRE 草稿 rev17v→rev17w 预占互踩）。
5. **零触碰清单**：`write()` 日册切换/append 语义与文件名形制（`{prefix}-{day}.jsonl`）零动；行装配面 :1829-1837 零动（注入只居容器写口）；`/ledger-metering` 读段/envelope 装配 :1039-1210 段零动；`_gateway_status_payload` :653-698 零动；Gate 族 :153-302 零动；鉴权/401/转发面零动；`ts` 缺省腿 :140 零动（信封另两键 plugin_id/row_schema_id＝插件申报流经注册装载器届时随插件刀＝**不入本票**＝只补 seq 一枚＝票名 seq 腿射程白纸）。

**S-2 守卫册**（免真机 in-process·Recorder 直实例化夹具＋临时 out_dir）：

- T1 补号正格＝同一 Recorder 连写三行→行内 seq＝1,2,3 单调＋日册跨切换（day 变）序号不清零（粒度甲枝断言＝随 H-2 终裁校核）；
- T2 零覆盖钉＝行自带 `seq`（含字符串/非 int 值变体）→写出行键值原样；
- T3 续号钉＝写 N 行→重实例化同 prefix→首行 seq＝N+1（载体落位两变体各跑＝按 H-1 终裁面）；
- T4 历史行豁免钉＝预置无 seq 旧日册→新行带 seq、旧册文件逐字节差分＝空；
- T5 fail-soft 钉＝载体文件不可写（只读夹具）→写行不 raise＋归因行在场＋内存序号连续；
- T6 恢复链钉＝last-seq 缺文件→尾行推导正确；尾行无 seq→从 1＋归因；
- T7 出口正交钉＝带 seq 行经 `/ledger-metering` 读腿夹具透传＝行键等集（G2 制滚用）＋游标 offset 语义零受影响。
- 运行读数＝`python tests/selftest_seq_leg.py` 退出 0。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_seq_leg.py` 退出 0（T1–T7 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-3 三枚（写集闭集直证）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- docs/ config.json data/ monitor/ reporting/ gateway/plugin_registry.py gateway/observability_container.py gateway/keyauth.py gateway/hook_registry.py` 输出**空**（契约文档面＋内核他件零回改；hook_registry 枚＝HOOK 草稿未转正时该路径不存在＝glob 零命中恒真＝防御性登记）；
- G4 `python tests/selftest_proxy.py` 退出 0（台账/出口/闸/转发全守卫不回归＝行增 seq 键不破既有行键断言＝若现读发现行键闭集断言＝随裁登记归因沿册）；
- G5 回归沿册：`tests/selftest_meter_exit.py`·`tests/selftest_gateway_status.py`·`tests/selftest_monitor.py` 各退出 0（G2 行透传锁＋状态报文零变直证）；
- G6 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **11** 恒等（仓根文件数恒等，沿先例；last-seq 载体落 out_dir＝运行树 data/ 侧＝不入仓面）；
- G7 append-only 直证＝`git -C <temp-out>` 不适用，改＝S-2 T4 旧册差分空＋码面 ast 扫 Recorder 族零对旧文件 open("w"/"r+b" 形制（append 口唯一）；
- G8 `python -c "import ast;t=ast.parse(open('gateway/collector_proxy.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 对 ANCHOR 恒等（import 面零增＝恢复链只吃 stdlib 已有件）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；新行带 seq＝增性变化＝A 侧 offset 去重正交零需换窗配套；在岗换码时点＝权属用户口令（开发调试期换码窗主理自主沿长期裁定＝架构书 §六 :41）。

**证伪条件（票级）**＝G4/G5 任一红＝行契约或出口回归＝缺陷票回流收口门回退；G7 非空＝append-only 击穿＝收口门回退；G2/G3 越界＝回退修票。

### ④ 边界约束

- 本票＝**seq 一枚**。信封另两公共键（plugin_id/row_schema_id）入 C1 行＝插件申报流实体化届时＝插件重构刀射程＝不入。历史行补号＝违 append-only＝豁免枝登记（§引用真源末条）＝不开候裁。
- 消费腿持 key 前置闸＝不适用直证（本票零新增径零新增消费腿；出口读腿既成件零触）。
- 票间关系＝与 HOOK 草稿（TK-UNIGW-HOOK-20261213-1）＝同文件不同码段＝**必串行**（先后归排刀闸，本票不排自己）；与 ENVFACT＝写集零交集（ENVFACT deny 含 collector_proxy＝当轮现读在册）；与 OPS-1213-WLRETIRE 草稿＝版本针顺位互踩风险具名＝族针随动制消解（S-1 第4条）。
- A 面挂账＝增性行键知会与否归主理（metering 先例＝契约已列 seq 为公共键＝非契约漂移；A 消费面 offset 制正交＝无强制动作＝如实申报不代改）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-SEQLEG-20261213-1]`＋Refs 三钉；施工笔起笔现读覆写 ANCHOR＋重钉 blob＋行号现钉（勿沿用本票行号）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs＝`gateway/collector_proxy.py`·`tests/**`·`CHANGELOG.md`（tests 通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/plugin_registry.py`·`gateway/observability_container.py`·`gateway/env_probe.py`·`gateway/env_profile.py`·`gateway/keyauth.py`·`gateway/ledger_watchdog.py`·`config.json`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/**`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`7e0eec7d22c12462`（族体）／`35c5442df4da8c09`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍）

- **候裁 H-1＝last-seq 持久化载体落位**（未定项本体＝契约「落位归容器票」点名对象）：
  - 甲＝**每流 sidecar 小文件**（起草缺省）＝`out_dir/ledger-seq.json`（`{prefix: int}` 单文件多流）＝每次注入后 temp＋`os.replace` 原子重绑＝读启动一次＋写每行一次（锁内串行＝无并发竞态；写量＝行量级小 JSON＝成本如实登记）；落 out_dir＝运行数据面不入仓（G6 恒等自洽）；
  - 乙＝**零载体文件＝尾行推导制**＝每次启动从当流最新日册尾行提取 seq（无额外状态文件＝泄漏/损坏面零；代价＝启动读文件＋历史豁免区尾行无 seq 时起点无断言＝恢复语义弱＝「重启续号」律的持久化要件实际落空＝结构性弱点具名）；
  - 丙＝主理另定（config 键载体＝架构席预警＝config＝申报面承载运行可变态＝违 Q5 甲装载形状律倾向，不建议）。
  - 推荐＝甲（乙作甲的损坏恢复枝已内嵌 S-1 第3条＝两枝非互斥于恢复面）。
- **候裁 H-2＝补号粒度**：甲＝**per-流（prefix 粒度）跨日单调**（起草缺省＝与 last-seq 载体一一对位＝流内可定位直用）；乙＝per-日册重置（日册自洽＝载体键含日期＝文件膨胀）；丙＝全 Recorder 全局单计数器（跨流共用＝流间序号互食＝可定位性差）。推荐＝甲。
- **候裁 H-3＝gate-events 行 `"seq"`（队列序号）与信封 `seq` 同名异实登记**（契约纪律①镜像扫描项·当轮现读直证 :226/:277）：甲＝**豁免登记＋零覆盖规则**（起草缺省＝S-1 补号规则「已有键零覆盖」天然免撞＝gate-events 流序号语义保持原实＝撞名债白纸登记于本票＋data-defs 届时随插件刀清理）；乙＝gate-events 队列键改名（`queue_seq`）＝C1 内部消费面随动＝**改名另票**沿 vport 先例（本票射程外）；丙＝gate-events 流整流豁免补号。推荐＝甲（乙另票届时随插件重构刀一并清）。

**终裁在册（候裁三枚＋新立 H-4·主理已裁·手段级直裁·随黄线放行落笔·正文不回改）**

1. **H-1 last-seq 持久化载体落位＝终裁＝甲**：载体＝`out_dir/ledger-seq.json` sidecar（`{prefix: int}` 单文件多流）＝每次注入后 temp＋`os.replace` 原子重绑（S-1 第2则写形制即终值）。乙（零载体尾行推导制）＝历史豁免区尾行无 seq 时起点无断言＝「重启续号」律的**持久化要件落空＝驳回登记**；丙（config 键载体）＝config＝申报面承载运行可变态＝**违 Q5 装载形状律＝驳回登记**。尾行推导制仍居 S-1 第3则＝系甲枝内损坏恢复枝＝不构成乙枝采纳。
2. **H-2 补号粒度＝终裁＝甲**：per-流（prefix 粒度）跨日单调（S-1 第1则 per-Recorder 单调整数＋T1 跨日不清零断言即终值）。乙（per-日册重置＝载体键含日期膨胀）／丙（全局单计数器＝跨流序号互食可定位性差）＝驳回登记。
3. **H-3 gate-events 同名异实＝终裁＝甲**：豁免登记＋零覆盖规则（S-1 第1则「已有键零覆盖」即终值＝queued :226／released :277 队列序号语义保持原实）。**撞名债补料随文本入票（QA O3 补料落字）**＝第三事件行 `admitted` :214 **不带 seq**＝甲枝零覆盖规则下该行将被注入**容器 seq**＝同一 gate-events 流内 `"seq"` 键**两实并存**（队列序号／容器行序号）＝本条连撞名债白纸一并登记。乙（改名 `queue_seq` 另票沿 vport 先例）＝**不预留**登记（届时随插件重构刀另票）；丙（整流豁免补号）＝驳回登记。
4. **新立 H-4（源自 QA 黄 Y1＝分离锁与补号腿机械互斥）＝终裁＝甲**：直证在册＝`tests/selftest_proxy.py` :868 `GEV_SEP_KEYS` 含 `"seq"`＋:1598/:1692 两枚「requests 流行零 seq 键」断言与补号腿必互斥（G2∧G4 不可同时满足）。**采 QA 救济形制**＝写集补 `tests/selftest_proxy.py` **条件枚**（H-4 甲枝转正即**必写枚**，见票尾写集补段）＋「分离键演化条款」白纸入票（见下行）＋G2/G4 枚举随动。乙（改断言另票消解）＝**不预留**登记；丙（requests 流豁免补号）＝目标①台账行补号落空＝驳回登记。
5. **分离键演化条款（白纸入票·H-4 甲枝效力条件·分离语义演化权归主理裁＝本次落字即在册）**＝红线六分离锁三元组（`GEV_SEP_KEYS` :868＋断言 :1598/:1692）之「requests 流行零 `seq` 键」语义须随本票演化＝**seq 已成信封公共键（契约 §三 :61 已裁面）→该分离断言随票演化属登记级演化**；演化形制＝S-4 守卫段内改写两枚断言＝`"seq"` 摘出分离射程（其余四分离键 `event`/`inflight_at_decision`/`heartbeats`/`forced` 照旧零渗入 usage 台账）＝演化落点在写集条件枚射程内＝G4「selftest_proxy exit 0」以含本演化形制为准；seq 成信封公共键**后**该断言的后续演化仍归主理裁＝不在本票预留。

**不挂候裁面（点名勿呈）**＝历史行豁免枝（已裁 append-only 律必然推论）／信封另两公共键（plugin_id/row_schema_id）入 C1 行＝插件重构刀射程／A 面增性行键知会与否＝主理面（票内如实申报已在册）。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理拍，候裁 H-1/H-2/H-3 归主理直裁。）

**写集补段（§② 写集闭集经本注补一枚＝H-4 甲枝效力·正文闭集不回改）**

```
tests/selftest_proxy.py             ← S-4 条件枚→转正必写枚（H-4 甲枝）：分离锁断言演化腿
                                       （"seq" 摘出 GEV_SEP_KEYS 分离射程或 :1598/:1692
                                        断言改写排除 seq＝其余四分离键照旧零渗入）
```

- G2 枚举随动＝写集闭集判据改 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ S-1..S-4 **四枚**（效力以本段为准）。

**随修注（QA 票前复核黄线随修·append 段·正文不回改·本注为效力载体·真源＝`.collab/returns/qa/TK-UNIGW-SEQLEG1-prereview-receipt.md`〔判词＝黄＝放行·红零枚黄二枚 Y1/Y2·观察四枚 O1-O4·commit 639d921〕）**

- 随修注①（G6 恒等值 **11→10**·QA 黄 Y2 数字勘正·与 HOOK 票随修注②同错同源一并勘正）＝G6 判据面值＝`git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l`＝**10** 恒等（QA 当轮现跑直证＋REG/ENVFACT/WATCH/OBS 四枚先例同判据全钉 10）。照登 11＝收口 G6 必假红。正文 :71 不回改，G6 效力面值以本注＝**10** 为准。
- 随修注②（登记级精度·QA 观察 O1/O2/O4 随带）＝①DECISIONS 票钉 `b30284a5…`／388 行＝480a131 时刻面值，现 HEAD 面已 `bc8d6287…`／404 行（所引 K-2 随枚增补内容两 blob 均在册＝事实不失真）＝施工笔起笔按票内 commit 纪律现读覆写钉值；②Recorder 实例态列举实为五枚属性（dir·prefix·lock·day·f）＝端点事实「无 seq 状态」不受影响；③`/ledger-metering` 读段区间尾实止 :1221（envelope return）＝零触碰射程以函数体为准。正文不回改，引用以本注为准。
- 随修注③（架构席微修笔·写集注释行同值随勘 **五→四**分离键）＝写集补段代码块内 S-4 条件枚注释行（原 :122）「其余五分离键照旧零渗入」＝转正笔面值勘正（:111 演化条款处五→四）同错残留第二处＝直证＝`tests/selftest_proxy.py` :868 `GEV_SEP_KEYS` 五枚、摘 `"seq"` 后余**四**枚（event/inflight_at_decision/heartbeats/forced）＝本微修笔就地改该一处面值＝本行为白纸登记（与转正笔并入勘正同族·主理微修单 2026-12-13）。

（终裁＋新立 H-4＋写集补段＋随修注＝架构席起草续接笔·2026-12-13；Status 不动＝drafting→正式转正笔归主理。）

**放行登记（主理·2026-12-13 转正笔·DEC-HOST-20261213-HOOKSEQ-FORMAL 在册）**

- 转正＝Status drafting→**正式**（搬桶 tickets/ 随本笔·沿 KERNEL4 先例形制）。H-4 甲转正＝`tests/selftest_proxy.py` 条件枚即转正必写枚生效（写集四枚）。
- 开工前置闸现状＝无硬前置成立（Recorder 族写段现读在场）；开工＝候排刀闸点名；与 HOOK 票同文件必串行、先后归排刀闸。

# TK-UNIGW-CONSUME-20261214-1 开发票草稿（开发·申报消费腿接线＝插件申报面→内核消费面·comfy-split-facade 首件消费）：内核装载面增申报→门实体接线腿（载体①＝沿 plugin_bootstrap 先例）＋门机制族节拍启动落名＝门转发腿生效窗开启；GATE 票产物只消费零回改；缺省/校验红＝零门注册＝现势对等

- Status: **正式**（主理转正 2026-12-14·QA 票前复核绿放行红0黄0观察4→搬桶 tickets/·候裁三枚主理直裁见文末主理终裁笔）。
- 票型＝开发（九类取一·施工票通道）
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`d480a8f`（main＝origin 齐平）；`git status --porcelain`＝两枚未跟踪件＝`archive/config-bak/config.json.pre-p5reg`＋`archive/config-bak/config.json.pre-subtoken-20261214`（P5 誊入前备份＝含本机私有 config 面值＝DECISIONS P5-C1STROKE 节白纸「不 commit·非脏债」＝如实登记沿册）。
- 现场码 blob／行数（当轮现读现钉）：
  - `gateway/plugin_registry.py` `324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／**212**（申报装载/校验面＝消费 API＝`load_declarations` → `{plugin_id: decl}` 有效集＋`read_plugin_declarations` mtime 热读＋`validate_plugin_declaration` 闭集形状闸＋K-6 主钉；docstring 白纸「消费腿接线属后续票＝本票主链零触碰」:29）
  - `gateway/gate_registry.py` `bdf906524fa7dae85b324bb6140d883a426af801`／**567**（门实体注册 API＝`register_gate(gate_key, entity)` 两参＝G-1 甲已在册·实体＝{target, route_prefixes, patrol_s/probe_timeout_s/obs_ttl_s 数值槽}＋`unregister_gate`＋挂腿注册面 `register_leg/clear_legs` 四空册＋`patrol_once`／`door_patrol` 环体＝**常驻启动权白纸归消费侧** :472-473）
  - `gateway/plugin_bootstrap.py` `fb091b04f5c5c055b62c47879aaf4d5789ad4828`／**60**（装载腿形制先例＝静态显式 import＋fail-soft＋零动态发现＝守卫册 T4 ast 钉白名单枚举形制在册）
  - `gateway/hook_registry.py` `d66a46bd59729eb19dfccecf73358d7798c83cc2`／**111**（HOOK_IDS 四枚闭集＝absorb 三枚挂点现无插件供＝absorb 族接线是否入射程＝候裁 G-C2 射程面）
  - `gateway/collector_proxy.py` `feb2e9c9bf583de417ff35b465d7bb8c3719c713`／**2651**（rev17y＝GATE 票完工态；问讯腿 `_gate_query` :122-134＋问讯两点位 :2045/:2404＋`_gate_relay` :1748＝**本票零触碰**；装载腿挂载点一问讯行 :2597＝现成挂载位＝接线段在其射程内随装载腿件走）
  - `gateway/plugins/llm_probe.py` `0d11b8df8f658e2c7f4985e573a9ed2d1a0fc6e5`／**265**（插件本体对内核零 import＝词表纯度/依赖单向先例在册）
  - `gateway/observability_container.py` `a7a86fda51c3fd990df51fb5cb1e9e4d48b56811`／**110**（申报 observability 段消费腿**已在岗**＝`load_declarations` import :43＋调用 :76＝「申报零消费」仅指门/看护/hook 三面＝防混白纸）
- 现势申报件面值（`config.json` gitignore 运行树当轮只读现读＝只具名结构面值＝零明文 key 回显）：`backend_plugins` 键一枚＝`comfy-split-facade`（contract＝backend-plugin/v0／domain＝mmd／engine＝comfyui／business_gate.route_prefixes 九枚＝/prompt /history /queue /view /object_info /system_stats /free /interrupt /ws／method_scope＝透传形状声明＝内核不改字节／observability 七段／metering.row_schema_id＝mmd-comfyui-task-metering/v0／guard_entries 三枚＝comfy-A:1101(D)·comfy-B:2001(T)·comfy-V6:3001(V)·model=comfyui 与 engine 同值 K-6 合闸／env_profile_deps 七键／strategy_refs·face_values·launch_flags_mirror＝C1 校验器零消费零回显面沿 GATE-P5-READY 件 C-D④）；申报件 `watch_url` 三枚带值上账＝**已裁不消费**（DECISIONS :539 watch_url 三枝落裁 (c) 照面值上账＝防混白纸见 §④）。
- 前置票登记（均已收口在岗＝对码面只读零回改）：REG（`324e91c5…`/212·收口登记在册）＋HOOK（`d66a46bd…`/111）＋OBS（`a7a86fda…`/110）＋ENVFACT＋SEQLEG＋DAYPROC（rev17x）＋**GATE 刚收口**（票面 blob `ab27173ed8c63ba5f2fd50e59479a28dc18b9a82`/133·收口登记册 `.collab/audits/收口登记-TK-UNIGW-GATE-20261214-1.md` blob `d303639e36d3b035edb54b40f2884c6fe20c70cf`/8·节点4 绿红0黄0备注4·租约 `8915358b…319568d`）；LLMPROBE（票面 blob `57f214ade11245a1ccf2b20720a5d1394fe998f8`/135·收口登记册在册）＝装载腿先例载体①在册。
- 编号自查＝tickets 桶＋drafts 桶＋全 `.collab/` grep＋`git log --all --grep` 四路当轮现读：精确串 `TK-UNIGW-CONSUME` **零命中**；宽松串 `CONSUME` 命中处全为语义词非票号（`EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1`＝A 面持 key 化知会件；`EXT-2026-12-14-SUBTOKEN-CONSUME-C1-v1`＝订阅腿收文回报件；DECISIONS/inbox 其余＝「消费腿」叙述词）＝零占号。日期族内同日票号 GATE/DAYPROC/LLMPROBE/GUARDPRIO 均不同主题段＝不撞。票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-CONSUME-20261214")[:16]`＝**`4a8a2631ab91cc77`**；含顺位后缀现算 `sha256("TK-UNIGW-CONSUME-20261214-1")[:16]`＝**`0b872f9bf05c8a69`**（两枚当轮现跑）。
- 候裁点＝三枚（起草席不自拍＝见 §六 候裁单列；终值＝主理裁）。
- 止痛归因声明＝不适用。
- 三问可答字段＝豁免申报一行＝真源全部已裁在册：GATE 票 §②S-2.4 白纸「申报→门实体的接线腿＝插件在岗时另段」（blob `ab27173e…`/133 :62）＋架构书 §六 :47「门转发腿生效窗＝C2 插件门注册在岗＝归消费腿接线票下一刀（载体①内核族显式调用接线）」（blob `9072509c0297fe7aa5e0dd9d29093f0e40673b73`/61）＋DECISIONS GATE-CLOSED 节 :622「消费腿接线票＝下一刀（现即可开＝我侧排程）」（blob `8c6f8401667296accae09ed1d3a590434a9dff30`/623）＋DEC-HOST-2026-12-14-P5STROKE-ACK 节 :559「消费腿接线票＝C1 侧排程＝知会义务在我侧（接线票开票/完工时随件通知）」。
- 三域归属＝仓机制层（内核装载面消费腿）。
- 威胁实例背书＝推演标：P5 登记料链已闭（申报上账直证＝GATE 验收备注①具名口径沿 DECISIONS P5-C1STROKE 节）但**上账≠消费**——`load_declarations` 有效集现只有 OBS 一个消费方；门转发腿（GATE 票产物）缺省零注册＝`_DOORS` 空册＝问讯恒缺位；接线腿不落则①GATE 票吸收的门机制族无消费方＝机制容器空转②comfy-split-facade 申报 business_gate 无承接面＝三件制③闭环落空④内核 relay 仍单径 upstream 8787＝分段部署（comfy-A/B/V6 三实例）在网关层无门可转。零实发，如实标注。
- 产品闸状态＝判定件指向＝架构书 §一 :13 内核五件②路由门禁＋§六 :47 生效窗行；契约 `docs/backend-plugin-contract.md`（blob `878c321279ce1d5ce7fb4eba666006accd073c3d`/88）§一 :22-23 business_gate 两键＋§二 :53 交门顺序（鉴权→default-deny 路由门禁→按 route_prefixes 交插件门）＋§五 :75 K-6；DECISIONS GATE-CLOSED/P5STROKE-ACK 两节。
- 产品符合性确认＝**本票＝可见行为变沿票**（与 REG/HOOK/GATE 缺省零注册票不同）：申报料已在运行树在岗＝接线落码即门注册即生效＝换码窗后现网门转发腿行为变（/prompt 族前缀落点由 relay upstream 改投门 target）＝换码窗权属与版本针 bump 见 §④ 硬钉；接线腿自身缺省面（申报缺位/校验红/装载失败）＝零门注册＝落码窗内现势逐字节对等（G4 字节对等组钉沿 GATE 先例）。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- GATE 票接线段白纸＝`.collab/tickets/TK-UNIGW-GATE-20261214-1-gate-mechanism.md`（blob `ab27173e…`/133）§②S-2.4 :62「`backend_plugins` 装载器（plugin_registry）零改（申报→门实体的接线腿＝插件在岗时另段＝若需＝随会签终值裁入 S-1/S-2 面＝不开新写枚）」＋G-1 乙驳回注「乙＝载体②申报驱动＝三处一体扩面＝归插件重构刀另票」:127——本票落点＝GATE 收口后「插件在岗」条件已成就（申报料 P5 上账在岗＝DECISIONS :539/:541）＝该「另段」即本票射程；plugin_registry 零改＝两票同款硬钉。
- 装载腿先例＝`gateway/plugin_bootstrap.py`（blob `fb091b04…`/60）＝载体①内核族装载面＝静态显式 import＋fail-soft＋挂载点＝collector_proxy main 启动段一问讯行 :2597（insert-only 先例在册）；红线共存白纸＝架构书 §七「内核永不 import 插件代码」射程＝主链内核件永不动态探插件＝装载腿属内核族装载面。
- 门实体注册消费面＝`gateway/gate_registry.py`（blob `bdf90652…`/567）`register_gate` :211-249（门键形状 GATE_KEY_RE＝PLUGIN_ID_RE 同族＝comfy-split-facade 的 plugin_id 形状合闸；实体数值槽缺省＝GUARD_CYCLE_S 1.0/probe .35/obs_ttl 5.0 已在册）＋`door_patrol` :461-479 常驻启动权白纸归消费侧＋`patrol_once` :482-520 一拍体（守卫册与消费侧单次驱动共用同一差分路）＋四空册挂腿 `register_leg` :140-166（空册缺省＝机制段自足＝禁预埋值面）。
- **关键现读发现（接线必要性直证）**＝`door_patrol`/`patrol_once` 在 collector_proxy 零调用（当轮 grep 直证＝调用命中仅 import/问讯/relay/free_obs 五点）＝门开态只由巡检拍驱动（`_gate_open` 只被 patrol 调用 :390-406）＝**只注册不开拍＝门永闭＝转发腿永不命中**＝接线腿射程必含节拍启动（候裁 G-C2 甲射程白纸）。
- 申报最小集与词表律＝契约 §一＋§五 :75 K-6（校验器在岗＝内核不解释语义册内容＝引擎名册永不立）；`strategy_refs`/`face_values`/`launch_flags_mirror`＝C1 零消费零回显（GATE-P5-READY 件 C-D④白纸＝blob `533ddba5100e11568de4de8c7ecc2a4b75ea6ac8`/232）。
- 看护侧 guard_entries 消费腿＝**不在本票射程**（理由具名）＝DECISIONS :541「看护侧 guard_entries 消费腿未接线＝三实例受守仍走 guard_services 现制（comfy-1101/2001/3001 端口同值）」＋GATE-P5-READY 件 C-D②旁注「申报名（comfy-A/B/V6）与 C1 现账同名端口条目的替换/并轨处置归 C1 运维与主理裁定面」＝watchdog 面接线＝同值双账并轨前置未裁＝本票不碰（点名勿呈入写集）。
- HOOK 面＝HOOK_IDS 四枚（absorb 三枚现无插件供＝语义搬家归 C2 插件重构刀＝GATE 票同款取向沿册）＝absorb 供值接线不入本票（G-C2 射程白纸）。
- 知会义务在册＝DEC-HOST-2026-12-14-P5STROKE-ACK 节（blob `8c6f8401…`/623 :559）「消费腿接线票＝C1 侧排程＝到料前 C2 零预设动作＝知会义务在我侧（接线票开票/完工时随件通知）」＝本票开票笔一并出 C2 知会交接件（见 §④ 与 outbox 件）。

## 〇、四字段自包含

### ① 目标

一句话终态＝内核装载面新增**申报消费腿接线段**——读 `plugin_registry.load_declarations` 有效集→对每枚有效申报把 `business_gate.route_prefixes`＋可派生 target **实体化注册**进 `gate_registry.register_gate`（载体①＝沿 plugin_bootstrap 先例静态显式＋fail-soft）——**＋门机制族巡检节拍启动落名**（`patrol_once` 驱动源在岗＝门开态可达＝GATE 票问讯/转发腿自落码窗缺省对等态转入**生效窗**）；申报缺位/校验红/装载失败＝零门注册＝现势逐字节对等（沿 REG/HOOK/GATE 缺省律）；GATE/REG/OBS/HOOK 四件码面与 collector_proxy 问讯转发段**只消费零回改**；契约四键/config.json/词表纯度三硬钉沿册；守卫册随码。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/plugin_bootstrap.py        ← S-1 修改：装载腿件内增「申报→门实体接线段＋节拍启动」
                                      （甲枝＝候裁 G-C1；乙枝＝改新建 gateway/plugin_wiring.py
                                      独立接线腿＝写枚＋1＝随 G-C1 落值同笔入闭集＝不落值不落枚）
tests/selftest_consume_legs.py     ← S-2 新建：消费腿守卫册（免真机 in-process 夹具）
CHANGELOG.md                       ← S-3 随册登记（版本针 bump 若落＝登记笔；裁不 bump＝闭集内空触）
```

**S-1 接线段（落位随候裁 G-C1＝本票两枝皆可承）**：

1. **申报读取腿**＝只经 `plugin_registry.load_declarations` 公开 API 读有效集（`{plugin_id: decl}`）；plugin_registry 本体零改（GATE 票同款硬钉滚用）；装载器 last-good/归因语义不重造。
2. **门实体派生段**＝每有效申报→`register_gate(门键, 实体)`；门键缺省取向＝plugin_id 直用（形状合 GATE_KEY_RE＝现读 comfy-split-facade 合闸）；`route_prefixes`＝申报面值直传（契约 §一 :22 闭集＝内核不筛不补）；`target` 派生源＝**票级开放字段**＝现读候选甲＝内核现 `upstream` 面值（现势 127.0.0.1:8787＝门转发＝relay 等价＝变沿最小面）／乙＝host 于 config 另立申报 target 键（**config.json 归 host 运行树**＝落乙＝host 随动笔＝本票零触 config 面只申报随动义务）＝落值随候裁 G-C2 一并呈（见 §六）。
3. **节拍启动段**＝`gate_registry` 巡检拍驱动源在岗（`patrol_once` 周期驱动＝形制随候裁 G-C2 落值呈枝＝候选甲＝单收纳线程内跑 `door_patrol` 环＝「一 task 一机制」零新环律的宿主对位＝C2 供体段同语义）；`_QUEUE_READ_LEGS` 等四空册缺省零装载＝机制段自足＝禁预埋值面（GATE G-2 甲律滚用）；数值槽＝register_gate 缺省值面已在册＝零新数值键。
4. **fail-soft＋热读口径**＝接线段整体 try 兜一行归因永不 raise（挂载点＝现成 :2597 一问讯行射程＝挂载方零中断）；申报热更（mtime 变）运行期不重接线＝**生效＝进程重启**（白纸登记＝热挂归后续票＝G-C3 呈面）；重复接线＝幂等（register_gate 重指定路＝close+re-add 已在册＝天然幂等直证）。
5. **词表纯度＋import 纯度**＝接线腿归内核族装载面＝零引擎词表零门语义词（`/prompt` 等前缀面值只经申报数据流进＝零字面量入件＝守卫 AST 字符串常量钉）；plugin_bootstrap（或 plugin_wiring）import 面⊆stdlib ∪ {plugin_registry, gate_registry}＝零插件 import 零 collector_proxy import＝架构书 §七红线＋GATE G8 同款 AST 钉。

**S-2 守卫册（免真机 in-process）**：

- C1 接线正格＝合成有效集（plugin_id＋business_gate 九前缀形制夹具）→接线→`_DOORS` 注册目对形（门键/前缀/target 三面对表）；
- C2 校验红臂＝engine≠model 漂移申报→装载器 drop→接线腿零注册（K-6 链路贯穿直证）；
- C3 缺省零注册钉＝键缺位/空列表/装载失败三臂＝问讯腿恒缺位＝现势对等（G4 组互锁）；
- C4 幂等臂＝二次接线＝重指定路一行归因＝注册目不倍增；
- C5 节拍在岗钉＝夹具 target 起 loopback listen→驱动巡检拍→门开态可达→`door_hit` 前缀命中；撤 listen→下一拍门闭＋门亡账亡（GATE T 系滚用）；
- C6 fail-soft 独立臂＝容器/装载面抛异常→吞一行归因→现路径不变＝永不 raise；
- C7 词表纯度＋import 纯度 AST 钉＝接线腿件字符串常量零前缀字面量零引擎词表＋import 根 ⊆ {stdlib ∪ 两件}；
- C8 零回改钉＝GATE/REG/HOOK/OBS/collector_proxy 五件 blob 恒等对钉（import 只读直证）。
- 运行读数＝`python tests/selftest_consume_legs.py` 退出 0。

### ③ 验收标准（全机械可判）

- G1 `python tests/selftest_consume_legs.py` 退出 0（C1–C8 全绿）＝**两环境口径**＝python3.13＋.venv3.11（INTK-0082 口径沿 GATE 先例）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ 写集闭集（G-C1 落值后 exact 枚数＝甲三枚/乙四枚）；
- G3 `git diff --name-only <ANCHOR>..HEAD -- docs/ config.json config.json.example data/ monitor/ reporting/ gateway/gate_registry.py gateway/plugin_registry.py gateway/collector_proxy.py gateway/hook_registry.py gateway/observability_container.py gateway/keyauth.py gateway/env_profile.py gateway/env_probe.py gateway/ledger_watchdog.py gateway/keys_pull.py` 输出**空**＝GATE 票产物＋契约面＋内核他件零回改直证；
- G4 `python tests/selftest_proxy.py` 退出 0（现势面零回归＝缺省臂字节对等组不反转＝HOOK/GATE 先例滚用；若版本针 bump＝④-8/③-8 两 rec 改钉随册＝DAYPROC/GATE 先例白纸）；
- G5 邻面回归各退出 0：`selftest_gate_registry`（8 格）·`selftest_plugin_registry`（24 格）·`selftest_observability_container`·`selftest_llm_probe`·`selftest_bzone_hooks`·`selftest_gateway_status`·`selftest_meter_exit`·`selftest_seq_leg`·`selftest_daily_report`·`selftest_keys_pull`·`selftest_env_profile`；**白纸排除册**＝`selftest_watchdog`（47/48 环境 flake 基线在册＝DECISIONS LLMPROBE 节 Y2 口径「G5 排除 selftest_watchdog 白纸＋基线钉备选」滚用）；
- G6 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **11** 恒等（当轮现跑＝11 直证；新落件全在 gateway/tests 子目录＝仓根零增减）；
- G7 A 契约四键零触碰直证＝diff 中 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`/`probe_allow_ips`/`_AUTH_401_BODY` 四词号差分行数＝0；
- G8 import 面差分钉＝接线腿件 import 根 ⊆ {stdlib ∪ plugin_registry ∪ gate_registry}（AST 制）＋collector_proxy import 根差分＝**空集**（本票零触碰主链＝与 GATE G8 差一枚对照＝装载腿挂载点 :2597 已在岗）。
- G9 **灰度直证（换码窗后待执行项·不入免真机收口门）**＝现网门转发腿生效对读＝CLI 探针具名：换码后对内核 POST `/prompt` 族前缀→开态门命中＝响应＝门 target 上游响应（对位 relay 语义）；上游停→下一拍门闭→现路径逐字节现势；两态各一行归因在场（`[gate-registry] gate ... opened/closed`）＝时点归换码窗工序（权属见 §④）。

**灰度判据（票内声明字段）**＝G1–G8 免真机全绿＝施工收口；落码窗内（未换码）＝运行进程现码不变＝现势零变；换码窗后＝生效窗开启（G-C2 target 落甲＝变沿最小＝relay 等价投；落乙＝现网分段投门＝A 侧 NAS 契约面零触沿册）。

**证伪条件（票级）**＝G4/G5 任一红＝现势回归＝收口门回退回流缺陷票；G7 非空＝A 契约击穿＝收口门回退；G2/G3 越界＝回退修票；G9 换码窗对读不一致＝生效窗回退＝回流缺陷票（换码窗权属见 §④）。

### ④ 边界约束（硬钉写死）

- **GATE 票产物零回改**＝`gateway/gate_registry.py` 全字节零动＋collector_proxy 问讯/转发腿五点位（:113-134/:1748/:2045-2048/:2404-2409）零动＝只消费其 API（G3 钉直证）。
- **契约四键零触碰＋A 契约/NAS 面零触**＝keyauth 族/401 报文/unified-status/v0/A 侧契约腿零触沿册（G7 钉）；`docs/**` 零触（三件套维护归 docs 面另票）。
- **config.json 零改**＝申报面值现势即输入＝运行树归 host（G3 钉）；若 G-C2 target 落乙＝host 随动笔＝本票只申报随动义务不开 config 写枚。
- **plugin_registry 零改**（GATE 票 S-2.4 同款钉滚用）；OBS/HOOK/ENVFACT/SEQLEG 码面零回改（G3 钉）。
- **词表纯度律延续**＝接线腿归内核侧＝插件零 import 内核；接线腿零插件 import＝装载腿若 import 插件本体＝静态白名单枚举形制沿用 T4 ast 钉（本票缺省零枚＝comfy-split-facade 插件本体在 C2 仓＝跨仓 import 违 Q3 甲＝门实体化不需要插件函数＝纯申报数据消费＝白纸）。
- **版本针 bump 随拍**＝接线生效＝可见行为变沿＝若落码即注册则 `GATEWAY_VERSION` rev17y→rev17z（目标值施工窗现读顺位不预写死＝族针一枚旧值零锁先例沿 GWKEYAUTH/LEDGERALL/GATE）＝主理拍随册义务。
- **换码窗权属**＝开发调试期换码窗主理自主沿册（架构书 §六 :48）；生效窗＝换码后；投产硬门沿册＝消费腿持 key 前置闸（GATE 票问讯位已在两闸后＝default-deny 不破＝零新触）＋A 契约面零触碰。
- **看护侧 guard_entries 消费腿＝不入本票射程**（点名勿呈）＝同值双账（guard_services 现制 vs 申报三枚）并轨处置归 C1 运维与主理裁定面（GATE-P5-READY C-D②旁注在册）＝watchdog 面零触。
- **hook absorb 族供值接线＝不入本票射程**（G-C2 射程白纸）＝语义搬家归 C2 插件重构刀（HOOK/GATE 同款取向沿册）。
- **watch_url 已裁不消费防混白纸**＝DECISIONS :539 三枝落裁 (c)＝申报件 watch_url 带值上账≠消费＝本票接线腿**零触交棒腿**（ledger_watchdog 面 G3 钉）＝接线≠启交棒＝两事勿混。
- **票间关系**＝SUBLEGSW（正式票·候口令窗·同文件 collector_proxy 涉面）＝若本票 G-C1 落乙枝仍零触 collector_proxy＝文件级零交集；若任何枝需 collector_proxy 随动＝必与 SUBLEGSW 串行＋触发修票＝白纸在册；GATE（已收口）＝只读消费；DAYPROC/HOOK/REG/OBS/ENVFACT/SEQLEG＝只读。
- **A 面挂账**＝门转发腿生效窗开启时点＝换码窗＝届时知会随本票开票笔交接件（见下）＝A 侧零动作＝如实申报。
- **知会义务白纸**＝DEC-HOST-2026-12-14-P5STROKE-ACK 节（:559）＝开票笔一并出 C2 知会交接件＝`.collab/outbox/EXT-2026-12-14-CONSUME-WIRING-C1-v1.md`（八字段规范卷形制·随本开票笔同笔落盘）＝内容三件套＝本票开票点名＋门转发腿生效窗预告＋watch_url 不消费口径镜像；完工时另笔知会沿该节义务（完工随件通知＝归完工回执链）。
- **回执与 commit 纪律**＝转正 commit subject 带 `[TK-UNIGW-CONSUME-20261214-1]`＋Refs 三钉；施工笔起笔现读覆写 ANCHOR＋重钉 blob＋行数现钉（勿沿用本票行号）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs＝`gateway/plugin_bootstrap.py`·`tests/**`·`CHANGELOG.md`（甲枝三枚＝tests 通配沿先例·票面 exact 为准）；**乙枝追加**＝`gateway/plugin_wiring.py`（随 G-C1 落值补开＝不落值不开枚）；
- deny_globs＝`gateway/collector_proxy.py`·`gateway/gate_registry.py`·`gateway/plugin_registry.py`·`gateway/hook_registry.py`·`gateway/observability_container.py`·`gateway/keyauth.py`·`gateway/env_profile.py`·`gateway/env_probe.py`·`gateway/ledger_watchdog.py`·`gateway/keys_pull.py`·`config.json`·`config.json.example`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/**`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`4a8a2631ab91cc77`（族体）／`0b872f9bf05c8a69`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＋`.collab/outbox/` 知会交接件一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍·终值＝主理裁）

- **候裁 G-C1＝接线载体落位**：
  - 甲＝**扩 `gateway/plugin_bootstrap.py`**（装载腿同件内增申报→门实体接线段＋节拍启动段＝载体①同族＝写枚最小＝挂载点 :2597 现成零动）；
  - 乙＝**新建 `gateway/plugin_wiring.py`** 独立接线腿（写枚＋1＝hook 装载与申报消费分件各责＝装载腿件现 60 行不膨胀）；
  - 丙＝主理另定。
  - 起草席呈报不裁：两枝皆不越硬约束（GATE 零回改/词表纯度/写域闭集）；甲＝改动面最薄沿 LLMPROBE P-2 ①甲先例；乙＝职责分离但 import 面同闭集＝纯度等价。
- **候裁 G-C2＝消费范围（含 target 派生源呈注）**：
  - 甲＝**仅门接线**＝申报 business_gate.route_prefixes→register_gate 实体化＋巡检节拍启动在岗（**节拍启动必含白纸**＝只注册不开拍＝门永闭＝转发腿永不命中＝现读直证 patrol 内核零调用）；target 派生源随票呈两值＝**甲-1＝内核现 upstream 面值**（relay 等价＝变沿最小）／**甲-2＝host 另立 target 键**（现网分段投门＝行为变更大＝host 随动笔）；四空册缺省零装载；
  - 乙＝门＋guard_entries→看护侧/观察容器接线（面宽＝watchdog 面＋OBS 面随动＝同值双账并轨前置未裁＝本席呈报＝现读证据链不支持＝理由具名 §引用真源看护侧条）；
  - 丙＝门＋hook（absorb 族供值接线＝现无插件供＝语义归 C2 重构刀＝本席呈报＝现无供源）；
  - 起草席呈报不裁。防混白纸＝无论何枝，**watch_url 不消费**（DECISIONS :539 已裁 (c)＝接线腿零触交棒腿）。
- **候裁 G-C3＝缺省语义（形制确认级）**：甲＝**沿 GATE/REG/HOOK 缺省律**＝接线腿 fail-soft＋申报缺位/校验红/装载失败＝零门注册＝现势逐字节对等；运行期申报热更不重接线＝生效＝进程重启（热挂归后续票）；乙＝主理另定（如运行期热重挂＝须随 GATE 差分律对表＝另裁面）。起草席呈报不裁＝甲为三先例同族形制。

**不挂候裁面（点名勿呈）**＝GATE 产物零回改（已裁沿册）／契约四键零触碰（已裁沿册）／config.json 零改（运行树权属已裁）／词表纯度（K-6＋§七已裁）／看护侧 guard_entries 接线与 hook absorb 接线（射程外点名）／watch_url（已裁 (c)）／版本针 bump 随册义务（先例已裁＝目标值施工窗现读）。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理拍，候裁三枚归主理落字。本票开票笔随出 C2 知会交接件＝DEC-HOST-2026-12-14-P5STROKE-ACK 知会义务履行笔。）

## 主理终裁（append·2026-12-14·DEC-HOST-2026-12-14-CONSUME-ADJ 誊录指针）

呈拍自检＝三枚各枝均不越硬约束（GATE 产物零回改／契约四键零触／config.json 零改／写域闭集）＝手段级直裁不呈拍：
- **G-C1＝甲**（扩 `plugin_bootstrap.py` 同件加申报→门实体接线段）＝载体①同族且挂载行 :2597 现成＝零新写枚零新挂载行；乙＝plugin_wiring 新枚在首件接线量下＝写枚＋1＋collector_proxy 再挂一行＝改动面反而更厚＝驳回（沿 LLMPROBE P-2 ①甲同款判）。
- **G-C2＝甲-1**（仅门接线＋节拍启动＋target＝内核现 `upstream` 面值 127.0.0.1:8787）＝门转发＝relay 等价＝变沿最小面直裁；甲-2 分段投门＝target 逐门派生属 C2 业务语义（申报面现无逐门 target 键＝host 随动＋C2 另笔在前）＝不采＝丙留路「甲-2 随 C2 申报扩键另票」在册；乙（guard_entries→看护面）＝同值双账并轨前置未裁（DECISIONS 在册）驳回沿册；丙（absorb hook 族）＝现无插件供值＝YAGNI 沿册。
- **G-C3＝甲**（沿 GATE/REG/HOOK 三先例缺省律＝fail-soft＋申报缺位/校验红＝零门注册现势对等；热重挂归后续票白纸）。
- QA 观察 O1 采一行＝G5 邻面册随租约签注补 `selftest_monitor`（.venv 口径沿 INTK-0082）一枚＝GATE G5 曾含沿例。
- 转正＝drafting→**正式**（搬桶）；排刀＝即时开工（无外部真闸；SUBLEGSW 候口令让位在册；GATE 产物只读消费）。

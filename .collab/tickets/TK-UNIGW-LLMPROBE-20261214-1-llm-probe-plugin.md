# TK-UNIGW-LLMPROBE-20261214-1 开发票草稿（开发·插件域本体首件）：B2 引擎观察面拆腿＝LLM 探针插件 v1＝三型解析族出内核入插件本体·经挂点 `engine_live_provider`＋注册载体接入内核（内核 adapters 回落腿去留＝候裁）

- Status: **正式**（主理转正 2026-12-14·搬桶 tickets/ 随转正笔·候裁三枚主理直裁全甲见文末终裁笔·随修注两枚 Y1/Y2 已落字）。票前复核＝QA 黄放行（红0黄2观察4·读数全属实·编号二签·回执走消息在册）。
- 票型＝开发（九类取一·施工票通道）＝「内核五件之后插件 N 件」家族的**第一枚插件本体票**。
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`14104f5`（HEAD·工作树干净 `git status --porcelain` 空）。现场码 blob／行数（当轮现钉）：`gateway/collector_proxy.py` `b405f60e6cfdfb4f5e342c6c1fb5a3b1a2f9ccc3`／**2551**（rev17x）；`gateway/hook_registry.py` `d66a46bd59729eb19dfccecf73358d7798c83cc2`／**111**；`gateway/plugin_registry.py` `324e91c515b3ea38e4d98ddb6ced1fef245d83fd`／**212**；`tests/selftest_proxy.py` `8a85b35ac44deb91686931cb68d3006e0873513f`／**3263**（94 格现势＝DAYPROC 收口钉）；`tests/selftest_bzone_hooks.py` `e268f5090fd8fba1718a42e68d3f45b81e9f8a34`／**368**（7/7）；`tests/selftest_plugin_registry.py` `814c94a2607cfb5aea325c143fed5d25c8c85aa9`／**243**（24/24）；`tests/selftest_gateway_status.py` `607a45ed43bc9c039e40c1ef43ef82bcb409b791`／**188**（18/18）；`config.json.example` `3cf927f24a3aa5e3915d83b9bf99d554ac150308`／**86**；`docs/backend-plugin-contract.md` `878c321279ce1d5ce7fb4eba666006accd073c3d`／**88**；`docs/unigw-architecture.md` `c6c5ed701d398311fe94f08176ca67034f7ea51a`／**61**；`docs/STRUCTURE.md` `1d7bdd6ba1ca37f60dbffbc8e17c6134b6ba010c`／**65**；载体面运行态＝`config.json`（git 外）`backend_plugins` 键**零在场**（grep 现读＝零注册现网态沿 REG 缺省口径）。
- 前置票登记＝`TK-UNIGW-HOOK-20261213-1`（**完工在场**：`gateway/hook_registry.py` 在岗＋挂点位④ `engine_live_provider` 已在 `collector_proxy.py:788-796`＝缓存判定后、adapters 分派前＋随修注① 判缺 `is not None`／`or` 回退禁用在册）＋`TK-UNIGW-REG-20261213-1`（**完工在场**：`gateway/plugin_registry.py` 在岗·24/24）。两枚均为消费对象在场制＝本票可审可转正。
- 编号自查＝tickets 桶＋tickets/drafts＋全 `.collab/` grep "TK-UNIGW-LLMPROBE"＋`git log --all --grep="TK-UNIGW-LLMPROBE"` 当轮现读＝**全部零命中**（host 预验＋本席复核双签）＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-LLMPROBE-20261214")[:16]`＝**`c09eca8cbeb3d9c1`**；含顺位后缀现算 `sha256("TK-UNIGW-LLMPROBE-20261214-1")[:16]`＝**`8b6c876d5c6516a4`**
- 候裁点＝三枚（拆腿深度／注册载体／插件体落位）＝见 §六 候裁单列·起草席不自拍。
- 止痛归因声明＝不适用（非缺陷票）
- 三问可答字段＝豁免申报一行＝机制本体真源＝设计 §四-2「B2＝可拆（探针插件）」判词＋§六 刀四（已裁面）＋HOOK 票挂点位实装笔在册（DEC-HOST-20261213-HOOK4-ADJ 载体①终裁）；本票＝语义搬家实装笔（插件域首本体）。
- 三域归属＝仓机制层（插件域第一本体＝LLM 引擎观察语义自内核出体）
- 威胁实例背书＝推演标＋禁入排程重档＝①插件反向成控制通道＝契约 §四「只读观测不得反向控制」＋MONITOR-ZONE 边界①被击穿＝探针写面须零（S-1 守卫钉）；②「内核永不 import 插件代码」红线（架构书 §七）被装载腿做成动态发现/名册查表＝插件域与内核域不可逆缠死＝装载形制＝候裁 P-2 具名射程；③探针插件绕 TTL 缓存直打引擎＝2s 预算与「never on relay hot path」节拍线破＝S-4 T2 钉封堵。三枚零实发，如实标注推演级。
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md`（blob `c6c5ed70…`／61 行）§六 刀四＋§七 红线；`.collab/designs/TK-UNIGW-20261213-design.md`（blob `64e2068d…`／292 行）§四-2/:160＋模块矩阵 B2 行 :93＋§六 刀四行 :207；`docs/backend-plugin-contract.md`（blob `878c3212…`／88 行）§一/§四/§五；DECISIONS 口径链＝DEC-HOST-20261213-CONTRACT-FINAL／SKELETON-ACK／DIVISION／PLUGIN-FACE／HOOK4-ADJ／ENVPROF 系／DEC-HOST-20261208-NAS-CONTRACT-FROZEN。
- 产品符合性确认＝缺省零注册态零用户可见行为变化（插件体在场不注册＝现势逐字节对等＝申报一行）；注册启用后 engine_live 读数面字节＝供给方换语义不变＝对外不可见（G4 字节对等＋灰度对读自证）。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## 引用真源（现读坐实·只指不搬）

- 设计 §四-2（blob `64e2068d…` :160）＝「**B2 引擎观察面＝可拆（探针插件）**：纯 urllib＋TTL 缓存元组、无闸内状态；唯一外溢＝engine_live 进状态报文＝插件供值契约（键缺席语义先例在册）；三型解析＝LLM 专属＝插件体」；模块矩阵 B1-B6 表 B2 行（:93·C2 对位＝仪表采样/系统探询）；§六 刀四行（:207）＝前置闸「字节对等守卫格全绿＋换码窗口令」。
- 契约 `docs/backend-plugin-contract.md`＝§一（:13-49）注册申报最小集＋「内核永不 import 插件代码，依赖图单向」（:49）；§四（:65-69）观察窗插入段＝只读不反向；§五（:71-77）注册生命周期＋字段增删必经票三处一体＋K-6 校验主钉禁查引擎词表。
- HOOK 票在册终裁＝DECISIONS `DEC-HOST-20261213-HOOK4-ADJ`＝挂点闭集四枚终裁甲＋**注册来源载体＝①内核族显式调用成立**（②触契约三处一体＝归插件重构刀另票；③v1 载体票＝YAGNI 驳回）；hook_registry.py docstring（blob `d66a46bd…` :29-32）白纸＝「提供方上线＝申报载体随插件重构刀三处一体届时另票」＝本票即该届时件的第一枚射程内本体。
- 现码锚（collector_proxy.py blob `b405f60e…`／2551·rev17x 当轮现读·设计旧锚 :319-513 已随 rev17x 漂移＝本票覆写）：**引擎观察族＝:622-828**（`_ENGINE_LIVE_TTL_S` :622／`_engine_live_cache` :623-625 无锁重绑元组纪律／`_prom_gauge` :627／`_engine_key` :649／`_engine_fetch` :666／`_pos` :681／`_live_lineage` :685／`_live_prom` :717／`_live_llamacpp` :733／`_LIVE_PROM_NAMES` :758／`_engine_live_snapshot` :763-828＝挂点问讯腿 :788-796＋adapters 分派腿 :797-828）；**族外消费两径**＝`_gateway_capabilities` 取数 :880＋`engine_live` 键 :941／`_gateway_status_payload` :970 取数 :992＋`engine_live` 键 :1006（unified-status/v0 B 区＝NAS 冻结面）；族内共享腿现读＝`_pos`/`_engine_key`/`_engine_fetch`/`_prom_gauge` 消费者全部居族内 :702-822（grep 直证＝族体闭集干净可整体搬家）。
- 挂点件真源＝`gateway/hook_registry.py`（blob `d66a46bd…`）＝HOOK_IDS 四枚闭集＋register_hook/get_hook/clear_hooks＋fail-soft；随修注① 效力面值＝返回值在场（含假值）即终值、仅 None＝缺位、判缺 `is not None`。
- 注册面真源＝`gateway/plugin_registry.py`（blob `324e91c5…`）＝config 键 `backend_plugins` 热读＋`validate_plugin_declaration` 闭集形状校验＋K-6 主钉（engine 非空＋同值律＋永不查引擎词表）＋load_declarations last-good 族；**注意＝申报最小集含 business_gate.route_prefixes 非空必填（:90）＝探针类插件（无业务门）走该申报面存在契约面张力＝P-2 附注具名**。
- 口径链＝rev17l「只吃引擎自报端点·永不吃启动配置·永不猜」（`_engine_live_snapshot` docstring :764-781 白纸）＋DEC-HOST-20261208-NAS-CONTRACT-FROZEN（engine_live 进状态报文 B 区字节契约不可变）＋「网关管事实不管优化·插件供策略不碰事实」（DEC-HOST-20261213-ENVPROF-SPLIT 收束口径）。
- 仓根白名单真源＝`docs/STRUCTURE.md` §四（:34-40·十一件恰集＋第 12 个长出＝机检判红）＋§六（:65·新目录/新仓根件必经架构席票面声明＋放行后执行席落位）＝本票 §六 P-3 连带义务点名真源。
- 字节对等/回归守卫格现面＝`tests/selftest_proxy.py` INTK-0080 组（:1991 起）＋`tests/selftest_gateway_status.py` GS-2 行键集钉（:86-87＝`{vport, engine, gpu_bind, vram_gb, available, current_tasks, engine_live}` 闭集）＋GS 面 `_engine_live_snapshot` patch 夹具（:134-142）＝本票 G4 点名对象。

## 〇、四字段自包含

### ① 目标

一句话终态＝引擎观察族三型解析本体（lineage 型／prom 型／llamacpp 型＋取数/引擎键/仪表读数小件）出内核入**插件本体新文件**，经既在挂点 `engine_live_provider`（hook_registry 四枚闭集在册）供值；插件注册经内核族显式装载腿（载体＝候裁 P-2）；`collector_proxy.py` adapters 分派回落腿去留＝候裁 P-1；**engine_live 进状态报文/capabilities 的字节契约零变化**＝唯一外溢按插件供值契约承接。本票＝插件 N 件家族第一枚本体票＝「挂点在位」到「语义在体」的实装笔。

### ② 规格

**写集闭集（exact 枚举·禁通配扩面·形制随 §六 候裁落定微调·缺省按起草推荐枝预占）：**

```
gateway/plugins/__init__.py         ← S-0 子包定义（P-3 甲枝＝包体；乙枝无此枚）
gateway/plugins/llm_probe.py        ← S-1 插件本体（命名随契约 id 族纪律＝plugin_id "llm-probe" 连字符＝注册主键面／模块名 llm_probe＝import 语法面＝一实两形白纸）
gateway/plugin_bootstrap.py         ← S-2 装载腿（内核侧·载体形制＝候裁 P-2）
gateway/collector_proxy.py          ← S-3 按 P-1：甲＝main 挂载段装载腿一问讯行（insert-only）／乙＝引擎观察族 :622-828 整族退役（装载腿同挂）
tests/selftest_llm_probe.py         ← S-4 新建：插件本体守卫册
```

**S-1 插件本体**（纯 stdlib；**import 面＝stdlib 闭集**＝永不 import 任何内核模块/插件代码＝provider 只吃入参 config dict 出快照；本件永不 import hook_registry＝注册方向＝装载腿把本件函数递给内核，反向零依赖＝依赖图单向契约 §一 :49）：

1. 搬家族＝`_prom_gauge`/`_engine_key`/`_engine_fetch`/`_pos`/`_live_lineage`/`_live_prom`/`_live_llamacpp`/`_LIVE_PROM_NAMES` 逐字节随迁（甲枝＝内核侧保留现势副本＝双轨；乙枝＝内核侧退役唯余本件）＋provider 入口 `provide_engine_live(c)`＝挂点签名＝入参 config dict、出 `{capacity, active, queued}` 或 None。
2. 口径随迁零走样硬钉＝「只吃引擎自报端点·永不吃启动配置·永不猜」＋`ProxyHandler({})` 防机器级 HTTP_PROXY 伪造探针＋任何失败→None（缺席不猜）＋2s 超时预算——docstring 与注释族逐段随迁（rev17l 口径字样在场＝守卫针）。
3. **TTL 缓存归内核**＝本件永不读写 `_engine_live_cache`／永不自带缓存＝缓存判定与写入腿（内核 :783-787/:795/:827）原位不动＝插件不绕缓存打热路径（HOOK 票 S-2 既裁语义）。
4. 写面零＝本件对引擎只 GET 零 POST 零控制面调用（契约 §四 只读不反向＝MONITOR-ZONE 边界①）。

**S-2 装载腿**（内核侧文件·候裁 P-2 射程＝缺省按载体①延伸形制预占）：`bootstrap_hooks(...)`＝对具名插件模块**静态显式 import＋`register_hook("engine_live_provider", fn, source="plugin:llm-probe")` 显式调用**＝fail-soft＝插件模块装载失败＝一行归因＋零注册现势（永不 raise）；零动态发现／零名册查表／`__import__`/`importlib` 字样零出现（装载腿自身 import 插件模块是否与架构书 §七「内核永不 import 插件代码」红线共存＝**候裁 P-2 具名呈裁·本席不自裁**）。挂载点（甲枝）＝collector_proxy main 启动段一问讯行（insert-only 沿 GWABSORB/HOOK 先例）。

**S-3 collector_proxy 随裁面**：
- 候裁 P-1 甲＝**双轨保留**：adapters 分派腿 :797-828＋族体 :622-828 全部保留＝插件缺位/异常＝现势逐字节回退（回退载体在场沿 SUBLEGSW 终裁甲精神）；改动＝仅 main 挂载段装载腿一行。
- 候裁 P-1 乙＝**adapters 退役**：:622-828 整族摘除（挂点问讯腿＋TTL 缓存判定/写入腿保留＝缓存归内核语义不变）＝grep 引擎观察族五名（`_live_lineage|_live_prom|_live_llamacpp|_LIVE_PROM_NAMES|_prom_gauge`）主链零命中＝插件＝唯一供值面；守卫随动＝`selftest_proxy` GS 面 patch 夹具＋`selftest_gateway_status` GS-2/GS serving 针随形演化（写集补 `tests/selftest_proxy.py`·`tests/selftest_gateway_status.py`＝沿 SEQLEG H-4 条件枚先例＝转正落裁后随裁补钉）＋**随修注 Y1（QA 黄①落字）＝乙枝采则写集另补 `tests/selftest_bzone_hooks.py` 条件枚**——T4（:219-259）「provider 抛异常＝现 adapters 逐字节现势」格回退目标随乙不复存在＝必随形演化（want 改 None 缺席语义对等）＝G8 口径注明「演化后册七绿」；甲枝零影响。
- 两枝共同零触碰清单＝`_engine_live_snapshot` 名与调用两径（:880/:992）不动／`engine_live` 键装配两径（:941/:1006）不动／`_gateway_status_payload`/capabilities 报文装配零触／挂点位 :788-796 字节不动／排队闸 Gate 族／usage 三型解析／GWABSORB 三挂点语义／鉴权族与 401／`GATEWAY_VERSION`（是否 bump＝随拍登记：缺省零注册＝零可见变化＝缺省不 bump；任一枝致可见变化＝族针随册 bump 沿 GWKEYAUTH/DAYPROC rev17x 先例）。

**S-4 守卫册**（免真机 in-process＋夹具面沿 HOOK/SUBLEGSW 先例）：
- T1 供值等价钉＝同夹具 config（lineage dict/list 两形状＋vllm/sglang prom＋llamacpp slots＋未知标号嗅探臂）下 `provide_engine_live` 输出与内核现势 adapters 输出**逐字节对等**（双 fixture 同跑＝甲枝对等直证；乙枝夹具＝唯一对等基准迁此册）；
- T2 TTL 不绕钉＝注册在岗后二次读数＝provider 不二跑（夹具计数断言＝沿 bzone_hooks T4 形制）＋挂点命中仍写内核 TTL 缓存；
- T3 fail-soft 钉＝provider 抛异常＝调用侧吞一行归因→内核默认（甲枝＝adapters 现势逐字节对等；乙枝＝None 缺席语义对等）；
- T4 红线 ast 钉＝S-1 文件 import 面 ⊆ stdlib 零内核模块零动态 import；S-2 装载腿 ast 扫＝零 `__import__`/`importlib`/名册查表（静态显式 import 白名单枚举在场）；
- T5 口径字面钉＝rev17l 口径字样（never guessed／never from startup-config／ProxyHandler）S-1 在场＋写面零＝零 POST 字样 ast 直证；
- T6 注册归因钉＝source 字符串 `plugin:llm-probe` 在场＋零装载态（插件缺位/装载失败）＝get_hook 恒 None＝现势对等（沿 bzone T1/T3 形制）；
- 运行读数＝`python tests/selftest_llm_probe.py` 退出 0。

### ③ 验收标准（全机械可判·形制分支钉随候裁落定）

- G1 `python tests/selftest_llm_probe.py` 退出 0（T1–T6 全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` 输出 ⊆ 写集闭集（exact 枚数随 P-1/P-3 落定）；
- G3 禁动面零触＝`git diff <ANCHOR>..HEAD -- docs/ config.json.example data/ monitor/ reporting/ gateway/plugin_registry.py gateway/hook_registry.py gateway/keyauth.py gateway/observability_container.py gateway/env_probe.py gateway/env_profile.py gateway/keys_pull.py` 输出**空**（A 契约文档面＋NAS 报文装配＋前置票产物零回改直证＝SUBLEGSW 式载体零改自证沿册）；
- G4 字节对等守卫格＝`python tests/selftest_proxy.py` 退出 0（94 格现势·INTK-0080 组零反转销账）＋`python tests/selftest_gateway_status.py` 退出 0（18/18·**GS-2 engine_live 行键集钉零反转**＝NAS B 区字节契约在场直证；乙枝＝随裁演化后计数·演化钉随票白纸）；
- G5 回归沿册各退出 0（沿 DAYPROC G5 形制）：`selftest_proxy`＋`selftest_bzone_hooks` 7＋`selftest_plugin_registry` 24＋`selftest_gateway_status` 18＋`selftest_meter_exit`＋`selftest_monitor`＋`selftest_observability_container`＋`selftest_env_profile`＋`selftest_keys_pull`＋`selftest_seq_leg`＋`selftest_watch_guard_contract`＋`selftest_registry`＋`selftest_daily_report`；**随修注 Y2（QA 黄②落字）＝名册对表排除口径白纸＝`selftest_watchdog` 不入本票 G5**（先例支撑三枚＝历史内核族票 G5 均未列＋OPS-1213-WLRETIRE 环境既成红 47/48 基线在册＋本票写集与 watchdog 族零交＝若施工面自选入册则挂 ≥47/48 基线不恶化钉）；
- G6 仓根受版本文件数恒等＝`git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc-l`＝**11**（P-3 甲＝子包零仓根增长·STRUCTURE 誊录后现势钉值）／**12**（P-3 乙＝仓根单文件长出＝STRUCTURE §四白名单誊录连带义务随裁＝归 host 誊录笔＋票面 P-3 乙声明已履行 §六 :65 票面声明义务）；
- G7 红线机检读数＝S-4 T4 ast 扫描输出空违规集（插件体 import 面闭集＋装载腿零动态 import）；
- G8 挂点语义恒等＝bzone_hooks 7/7 不回退（HOOK_IDS 四枚码面↔问讯字面两面对读钉零反转）＋S-4 T6 绿。

**灰度判据（票内声明字段）**＝缺省零注册态＝零可见变化＝零换窗需求（沿 HOOK 先例）；**注册启用窗**＝换码窗前 CLI 对读＝同一引擎同一拍窗内（≤TTL 2s 窗）旧码/新码各取一次 `/gateway/status`＋`/capabilities`：`engine_live` 三键（capacity/active/queued）取值等价＋键集/缺席语义/永不猜行为不变（引擎自报自然波动容差＝同窗两次读数差≤1 登记口径）＋GS-2 行键集不变＝两格齐绿收口；任格红＝回退（revert＋重启）＋缺陷票回流。

**证伪条件（票级）**＝G3 非空＝禁动面被触＝即停回退；G4 任一反转＝NAS 字节契约破坏＝即停上报（NAS-FROZEN 硬裁面）；G5 任一红＝邻面回归＝缺陷票回流；G7 违规集非空＝红线击穿＝收口门回退。

### ④ 边界约束

- **本票射程＝引擎观察族语义搬家＋装载腿**；GWABSORB 三挂点语义搬家＝另票（B4 探针不同族）；B1 排队闸挂点化＝§四-1 YAGNI 只登记／B3 usage＝§四-3 射程外／业务门流量挂点＝GATE 票射程＝四枚均不挂候裁（点名勿呈）。
- **完整 backend-plugin/v0 申报流不入本票**＝探针本体先走挂点供值面；申报最小集 business_gate 非空必填与探针类插件无门语义的契约张力＝P-2 附注具名＝若启用载体②＝契约字段增删三处一体另票（HOOK4-ADJ ②「归插件重构刀另票」登记在册）。
- 投产换窗权属＝用户口令专属；开发调试期换码窗主理自主沿长期裁定（架构书 §六）；缺省零注册＝无独立排窗义务。
- 同源与引用纪律＝engine_live 键契约真源＝状态报文码面＋NAS 冻结裁文＝本票不复写；挂点号真源＝hook_registry 码面（本票零改该件）。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-LLMPROBE-20261214-1]`＋禁 @＋Refs 三钉；施工笔起笔现读覆写 ANCHOR＋重钉 blob。
- 串行声明（同文件族＝排刀必串行·先后归排刀闸·本票不自排）＝与 `TK-UNIGW-GATE-20261214-1`（**正式·不在飞**＝候 C2 S-3 抽取供物体落账＝不落不施工）同文件 collector_proxy＝**本票完工收口后 GATE 票 ANCHOR 必重取**；与 `TK-UNIGW-SUBLEGSW-20261213-1`（**正式·不在飞**＝候用户口令窗）写集不交（其写集＝main keydist 挂载段＋start-keys-pull.bat＋CHANGELOG＝本票 main 挂载行若相邻＝施工笔现读对钉登记级）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs（随候裁落定·缺省按起草推荐枝）＝`gateway/plugins/**`·`gateway/plugin_bootstrap.py`·`gateway/collector_proxy.py`·`tests/**`（tests 通配沿先例·票面 exact 为准）；
- deny_globs＝`gateway/hook_registry.py`·`gateway/plugin_registry.py`·`gateway/keyauth.py`·`gateway/observability_container.py`·`gateway/env_probe.py`·`gateway/env_profile.py`·`gateway/keys_pull.py`·`gateway/ledger_watchdog.py`·`config.json`·`config.json.example`·`data/**`·`logs/**`·`monitor/**`·`reporting/**`·`docs/**`·`CHANGELOG.md`·`MANIFEST.md`·`start*.bat`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`c09eca8cbeb3d9c1`（族体）／`8b6c876d5c6516a4`（含后缀照登）；租约候架构签注后 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁单列（起草席不自拍·呈拍自检随行）

1. **候裁 P-1＝拆腿深度（adapters 回落腿去留）**：
   - 甲＝**双轨保留**（起草缺省推荐）＝插件本体＋内核 adapters 分派腿全保留＝插件缺位/异常现势回退＝改动面最薄＋回退载体在场（沿 SUBLEGSW 终裁甲「不可逆枝在无验证前驳回」精神＋HOOK 甲先例）＝代价＝同语义两实现并存＝漂移风险＝S-4 T1 双 fixture 对等钉＋bzone/G4 双册封堵登记级注记；
   - 乙＝**adapters 同票退役**＝:622-828 族体摘除＝单一供值面＝无漂移窗＝代价＝不可逆＋守卫随动面重（selftest_proxy/selftest_gateway_status 演化钉）＋回退＝git revert；
   - 丙＝主理另定（含拆两刀＝先甲后乙另笔）。
2. **候裁 P-2＝注册载体（装载腿形制·与「内核永不 import 插件代码」红线共存方式白纸）**：
   - ①内核族显式调用（HOOK4-ADJ 终裁在册＝本票态）＝内核侧装载腿 `plugin_bootstrap.py` **静态** import 具名插件模块＋register_hook 显式调用——红线读法张力具名呈裁：①甲＝红线射程＝主链内核件（collector_proxy/hook_registry 永不动态探插件）＝装载腿属内核族装载面＝静态白名单显式 import 合规（起草缺省＝装载腿自身＝内核代码·显式指名插件＝单一装载收口＝fail-soft）；①乙＝红线严读＝内核侧任何文件不得 import 插件＝替代＝装载腿挂仓根 `bootstrap.py`（既有启动件＝非 gateway/ 内核族＝其写域/仓根白名单在册零增长）调 register_hook＝插件入 gateway/plugins/ 由启动层显式注册＝是否「内核」边界＝呈裁；
   - ②config `backend_plugins` 声明＋装载器动读装载＝v1 是否启用＝**YAGNI 候裁**＝附张力白纸＝申报最小集 business_gate.route_prefixes 非空必填＝探针类插件无业务门＝启用②须契约字段增删三处一体（契约＋plugin_registry 校验器＋守卫册）＝重；
   - ③主理另定载体。
3. **候裁 P-3＝插件体落位**：
   - 甲＝仓内子包 `gateway/plugins/`（起草缺省推荐）＝仓根受版本文件 11 恒等不变（G6 钉 11）＝新目录声明义务＝本票面已履行 STRUCTURE §六 :65「新目录必经架构席票面声明」＝落位随放行由执行席；
   - 乙＝仓根单文件＝仓根 11→**12**＝STRUCTURE §四白名单誊录联动（归 host 誊录笔·登记级连带义务点名＝沿 DAYPROC「start-daily-report.bat 入册＝STRUCTURE 誊录归 host」先例）＋G6 钉值随裁改 12；
   - 丙＝主理另定落位（含 gateway/ 平铺单文件＝零仓根增长·gateway/ 目录语义零改＝STRUCTURE §二对读登记级）。
- 随拍登记（非独立候裁）＝任一枝致运行可见变化需 bump `GATEWAY_VERSION`＝族针随动沿 GWKEYAUTH/DAYPROC rev17x 先例（族针一枚＋旧值零锁）；缺省零注册＝缺省不 bump；S-1 命名（`llm-probe` id 面／`llm_probe` 模块面）若主理改命随裁落字。

## 七、主理终裁笔（2026-12-14 转正随笔）

呈拍自检＝三枚候裁各枝均不越硬约束（A 契约零触碰／NAS 冻结面有 G4 硬钉／契约面零变更——P-2 ② 若启用才触契约三处一体＝已白纸归另票不入本票射程／写域闭集）＝手段级形制选择＝主理直裁不呈拍：

- **P-1＝甲（双轨保留）**：插件本体＋内核 adapters 回落腿全保留＝改动面最薄＋回退载体在场（SUBLEGSW 终裁甲精神＋HOOK 甲先例同族）；漂移风险以 S-4 T1 双 fixture 逐字节对等钉＋bzone/G4 双册封堵＝登记级注记成立。乙枝守卫面重＋不可逆＝在插件本体首件未经验证前不采（同「不可逆枝在无验证前驳回」律）；「先甲后乙另笔」＝丙枝留路在册＝注册启用稳态后可另笔评估退役。
- **P-2＝①甲（内核族显式调用·装载腿 `gateway/plugin_bootstrap.py` 静态显式 import）**：HOOK4-ADJ 载体①终裁在册＝本裁为该终裁的射程内实装；红线读法采①甲读＝红线真源措辞＝架构书 §七「内核永不 import 插件代码」射程＝**主链内核件永不动态探插件**（collector_proxy/hook_registry 码面零插件 import＝G7 ast 机检钉不变）；装载腿＝内核族装载面·静态白名单指名单一插件·fail-soft＝与红线共存＝登记级白纸随本笔入册。①乙（装载腿挂仓根）＝仓根 bootstrap 新件＝白名单 11→12 誊录义务＋启动链改动面＝比①甲重且不增红线纯度＝驳回；②config 声明＋装载器＝YAGNI 驳回沿 HOOK4-ADJ ② 登记在册（business_gate 张力＝契约另票射程）；③无。
- **P-3＝甲（`gateway/plugins/` 子包）**：仓根受版本文件 11 恒等（G6 钉 11）＝STRUCTURE §六 新目录票面声明义务本票面已履行＝落位随放行由执行席；乙/丙无采必要（甲零仓根扰动）。
- 随修注落字＝Y1（:60 乙枝补 bzone 册条件枚＋G8 演化口径）＋Y2（G5 排除 selftest_watchdog 白纸）已改票面本体随本笔；观察 O1（族内锚段 :702-822→:670-822 勘正）／O2（口径字样按随迁原文或 case-insensitive 对齐＝施工面引用注）／O3（①乙未启用＝O3 消解）／O4（丙未采＝消解）。
- 转正＝本笔搬桶 drafts/→tickets/；排刀闸＝即时开工（无外部真闸＝GATE/SUBLEGSW 均不在飞且写集不交/串行声明在册）；租约候架构签注后 lease-issuer 实例化。

## 八、有效架构席重认核笔（2026-12-14）

- 背景＝原起草席 architect-llmprobe 席位作废（DEC-HOST-20261214-SEATVOID）＝本笔＝起草面重认核（非重写·正文零改）。
- 逐段核可＝①开端读数（现读复核 collector_proxy blob/行数与关键锚零漂）②S-0..S-4 规格与写集闭集自洽 ③禁动面/串行声明完备 ④G1-G8 机械可判 ⑤§五 租约呈报字段可实例化。
- 勘正项＝无
- 重认核签面＝architect（本席·software-team-architect 席位类型在册）

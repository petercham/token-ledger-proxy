# TK-UNIGW-MMDINT-20261214-1 整合收口主票（薄票转厚序）：MMD 内核整合＝本体追加供物体转递（P6 六格子刀）＋主仓装载（8080 门对 MMD 真通）＋8188 独立门面身份退役（注册两模式＋看护两级契约白纸＋申报扩键 gate_target 虚拟口语义＋工序内蕴顺序硬钉）

- Status: **active**（架构席 arch-mmdint 开票 2026-12-14·用户三裁批文到位＋主理票前复核通过＝rev-1 转正笔在册·候排刀）。
- 票型＝**整合收口主票**——用户裁定口径白纸＝DECISIONS DEC-HOST-2026-12-14-MMDINT-DIR「8188 退役、C 整合后 LLM/MMD 共用 8080 一个网关＝既定目标非候裁项」＋DECISIONS DEC-HOST-2026-12-14-MMDINT-ADJ（用户三裁＝裁一 8188 退役坐实／裁二 本体必须转递进主仓成 C 业务插件模块＝b1 语义／裁三 注册两模式＋看护两级契约语义成文）＋处置行点名「起架构席 arch-mmdint 开票 TK-UNIGW-MMDINT-20261214-1＝本票即该点名兑现」。
- 起草席位／修票权席位＝architect
- 止痛归因声明＝**不适用**（非缺陷票＝整合收口主票；现网 MMD 业务经 8188 独立进程**服务正常**＝用户可见零断供，本票收的是架构债＝门面双轨＋target 单源错指＋本体未归位三债）。
- 三问可答字段（现状根因具名到文件行号·当轮现读·blob 恒等覆写核验＝plugin_bootstrap `c6dad5dc` 零漂＝下列行号有效）：
  - **target 派生单一性**＝`gateway/plugin_bootstrap.py` :119-139 `〔_config_target_face〕`＝target 只读内核 config `upstream` 面值（G-C2 甲-1 白纸载体）＋ :189-199 `〔bootstrap_gates〕` 循环对**每一枚申报**灌同一 target＝MMD 门 `comfy-split-facade` 现注册 target＝`http://127.0.0.1:8787`（LLM 引擎·现读直证：config `upstream`＝`http://127.0.0.1:8787`）→ 8080 MMD 前缀**门在岗且开态**→ relay 到 LLM 引擎 → **404**＝直证①的真根因＝「路由缺位」语义在 LLM 引擎面（引擎无 /history /queue 等路由），非内核门缺位；
  - **bootstrap 挂载**＝`gateway/collector_proxy.py` :2597 `_plugin_bootstrap.bootstrap_hooks()`（装载腿＋接线腿一体挂载在岗）；门问讯/转发腿在岗＝collector_proxy :122-135 `〔_gate_query〕`／:1748 `〔_gate_relay〕`／POST :2044-2047／GET :2405-2408；门机制容器＝`gateway/gate_registry.py`（register_gate :211／door_patrol :461／door_hit :534＝GATE 票吸收段零改面）；
  - **申报面现值**＝`config.json`（gitignore 运行态面）backend_plugins[0]＝plugin_id `comfy-split-facade`／business_gate 仅 {route_prefixes 九路, method_scope 窄注入面值}＝**零 target 承载键**／guard_entries 三枚（comfy-A:1101／comfy-B:2001／comfy-V6:3001）申报在岗零消费（GUARDDECL 挂账腿未接）；看护顶层 `guard_services` 现读七枚＝llm-basalt:8787(1)／llm-strata:8787(0)／**gate-comfy-split:8188(1)**／comfy-1101(1)／comfy-2001(1)／comfy-1001(0)／comfy-3001(1)＝gate-comfy-split＝待清之债的守护源（裁一白纸）＝`gateway/ledger_watchdog.py` `〔read_guard_services〕` :344 只读顶层面现读直证（消费腿只此一源＝申报组进册腿未写＝§六 候裁③随新序重呈）。
- 三域归属＝内核门接线面（target 派生）＋插件申报契约面（business_gate 闭集扩键）＋看护档案归位面（GUARDDECL 射程＋裁三两级展开）。
- 威胁实例背书＝主理现网直证六件（DECISIONS MMDINT-DIR 节编号引用）＋ADJ 节裁二真相入账（本体从未在交出件内＝主理失察勘正）：①8080 MMD 前缀带有效 key 全 404（鉴权层已过）②8188（pid 46968·看护环守）同路由读通＝MMD 现由独立进程服务③申报面在岗·装载腿 :2597 挂载④门 target 单源＝config upstream＝现值 8787＝MMD 门无可指的分段运行时 target⑤本体 5128 行未转递（P6 交出件射程勘正在册）⑥看护 gate-comfy-split enabled:1 守 8188。推演面封堵＝门面双轨期＝key 鉴权只在 8080 单层有效而 8188 公网 bind（0.0.0.0·bat 白纸「bind = code default 0.0.0.0 (all NICs)」）＝MMD 面存在旁路入口＝本票收口即封堵。
- 产品闸状态＝判定件指向＝DECISIONS MMDINT-DIR 节＋**MMDINT-ADJ 节（用户三裁＝本票形态/契约真源）**＋GUARDDECL 节（看护档案归插件申报面·申报-消费契约）＋`docs/backend-plugin-contract.md`（blob `878c3212…`／88）§一 :22-23 business_gate 两键闭集＋CONSUME-ADJ 节（G-C2 甲-1 白纸／「丙留路随申报扩键另票」预留路线）。
- 产品符合性确认＝用户可见变化＝**正向整合**：8080 上 MMD 前缀由 404→业务读通（裁定目标本身）；8188 独立门面身份退役（公网入口收口＋看护残留条目清零＝裁一待清之债）；LLM 面逐字节零变（/v1/* 现路径＋401 default-deny 面零触）；MMD 现网服务零断供（切换前后 MMD 运行时进程在岗＝先接线后摘门面＝顺序硬钉 §②）；**已知面差如实呈**＝公网 /ws 事件流面随 8188 退役收口（现体 /ws＝minimal events·post-and-poll 主姿势＝A 侧若依赖 /ws 需随窗确认＝§④ 条五）。
- 前端三闸输入声明＝不适用（非前端类·申报一行）。
- 编号自查＝**rev-1 随滚复跑**（2026-12-14 现读）：tickets／drafts／DECISIONS／MANIFEST 四路 grep MMDINT＝命中＝本票票面一枚＋DECISIONS MMDINT-DIR／MMDINT-ADJ 两节点名＋MANIFEST 零命中＝票号本票独占无冲突；`git log --all --grep MMDINT`＝`3be502c`（DIR 笔）＋`ea3bbda`（ADJ 笔）＝登记面非票号面＝沿册。
- 开端读数（rev-1 转正轮现跑现读·覆写开票轮值）：ANCHOR＝**`ea3bbdad35f1f4236f6ef2a38946db35e9506933`**（HEAD 现读＝3be502c→ea3bbda＝MMDINT-ADJ 落账笔在册＝如实滚；主理批文预核「应仍 3be502c」按现读更正）；`gateway/plugin_bootstrap.py` blob `c6dad5dc`／209 行；`gateway/plugin_registry.py` blob `324e91c5`／212 行；`gateway/gate_registry.py` blob `bdf90652`／567 行（禁动面）；`gateway/collector_proxy.py` blob `86995707`／2651 行（GATEWAY_VERSION rev17z＝/capabilities 直证在岗）；`gateway/ledger_watchdog.py` blob `d37e1fb2`／1024 行（**候裁③随新序重呈＝并票则退禁动入写集**＝见 §六）；`tests/selftest_consume_legs.py` blob `20c58c66`／489 行；`tests/selftest_gate_registry.py` blob `e3f6a619`／614 行；`tests/selftest_plugin_registry.py` blob `814c94a2`／243 行；`tests/selftest_watchdog.py` blob `1a3f6991`／578 行；`tests/selftest_watch_guard_contract.py` blob `f92b0ef4`／191 行；插件仓 HEAD `71f7231`（冻结只读面）／`gateway/comfy_gateway.py` 现面 `fc033632`／5128 行（转递源）。
- **装载形态判定所需环境直证（rev-1 现跑）**：主仓当轮 `python`＝**3.13.14**＋`import aiohttp`→ImportError＋`import yaml`→ImportError＝内核主链进程现面**零三方依赖**白纸（collector_proxy stdlib 系＝`from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer` :64 直证）；插件仓现体＝aiohttp 系（`from aiohttp.web import AppRunner, TCPSite` :53／`web.WebSocketResponse` :3151/:4434／AppRunner+显式 TCPSite 段 :5086-5099）＋yaml 惰性 import（:509/:3692／safety_lines.py :103）＝插件现运行解释器＝bat 白纸 `GPY=C:\Work\ComfyUI-cu130\python\python.exe`（requirements.txt 列 aiohttp/pyyaml＝该环境在册）。
- countersign 呈报值＝族体 sha256("TK-UNIGW-MMDINT")[:16]＝**9984a68aad027f36**；含顺位后缀现算 sha256("TK-UNIGW-MMDINT-20261214-1")[:16]＝**d9dd11e6ab8683f1**

## ① 目标

让 8080 网关门面对 MMD 前缀**真通**（业务读通而非 relay-404），并沿用户三裁收三债：本体归位（comfy_gateway 业务本体转递进主仓成 C 业务插件模块＝裁二）＋8188 独立门面身份退役（公网入口收口＋看护残留 gate-comfy-split 条目摘除＝裁一）＋注册两模式/看护两级契约落码（裁三）。手段主枝（形态已落裁＝§六 候裁① 落裁登记 b1 语义）＝本体追加供物体转递（P6 六格验收形制＝子刀表 §②工序①）→ 主仓装载（装载形态判定 §②工序②＝**L2 独立回环服务腿**＝判定与风险白纸随节）→ 申报段扩键 `gate_target`（虚拟口语义＝§①′）→ 看护两级归位（GUARDDECL 消费腿并票呈清＝§六 候裁③）→ 8188 退役末棒（工序⑤）。

## ①′ 注册两模式＋看护两级契约（裁三白纸成文·票面落字）

判定件＝DECISIONS DEC-HOST-2026-12-14-MMDINT-ADJ 裁三。本票射程内契约语义四条：

1. **引擎模式**＝唯一端口注册（现态＝llm-basalt 8787）＝顶层 `guard_services` 条目制＝看护优先级排序归网关（GUARDPRIO priority 键已在岗＝沿册零触）。
2. **插件模式**＝一组端口打包注册（ComfyUI 内部口 1001/1101/2001/3001 一组＝插件申报面 `guard_entries` 承载）；**8188 保留为管理插件的内部虚拟端口**＝申报面身份（gate_target/路由语义挂虚拟口上）＝**不存在真实 8188 服务端口**（收口后 8188 零监听零进程＝G7 直证）。
3. **看护两级排序**＝插件级（含 8188 虚拟口身份）之间的优先级归网关（顶层面 priority 字段语义扩展覆盖插件级条目）；插件内部真实服务端口（各 ComfyUI 实例口）之间的看护优先级**归插件**＝落码律＝**申报顺序钉**＝消费腿并入花名册时插件组内**零重排**（GUARDDECL「实例顺序/时序留在插件内部」＋watchlist 契约「顺序仅为 advisory」两白纸的合并态兑现）＝GUARDDECL 申报-消费契约的两级展开。
4. **虚拟→真实解析腿**（本席设计字段·契约落形归 CT 票）＝gate_target 申报值＝插件虚拟口身份（`http://127.0.0.1:8188`＝记账/路由语义挂点）；服务腿真实监听口（回环内口·非 8188）由申报面同段**承载键**携带（本票设计名 `gate_serve`＝回环实口 URL）＝接线腿 target 派生＝`gate_target` 在场→解析至 `gate_serve` 面值→缺 `gate_serve` 则回退 gate_target 面值直用（现势对等律变体）。内核只做「读键解键」＝**零 MMD 端口名册零端口字面**（§④ 条三守卫钉沿前）。CT 契约整改票需同时闭集扩此两键（或 CT 收敛为单键直填实口＋8188 身份纯经插件级看护条目承载＝两形设计面等价＝CT 落形本席核可任一＝如实呈不擅裁）。

## ② 规格（写集闭集 exact·新序＝批文语义随现码复核修正·修正呈清见工序注）

**工序内蕴顺序硬钉（票面写死·违序＝MMD 裸奔＝节点4 FAIL 沿前）：**

    工序① 本体追加供物体转递（P6 六格验收形制＝子刀表 M-A..M-E·见下）
    工序② 契约扩键 CT 前置（docs/backend-plugin-contract.md 闭集扩 gate_target＋gate_serve＝CT 票先于/同窗于 S-1）
            ＋主仓装载码（S-1/S-2 形状闸＋接线腿 target 派生·S-4/S-5 守卫册随钉·绿）
    工序③ 主仓服务腿起（L2 独立进程·回环内口·与 8188 双轨并存＝对拍面）
            ＋config 运行态申报滚更（gate_target＝8188 虚拟身份＋gate_serve＝实回环口）
            ＋换码窗重启 8080 内核（装载腿生效＝换码窗权属用户口令＝DEC-HOST 重启权限分立案）
    工序④ 8080 MMD 路由现网通直证（带 key GET /history /queue /system_stats /object_info＝200 系
            ＋POST /prompt 端到端＝SIZEINJ G5 收口格随此窗在 8080 对读＝MMDINT-DIR 连带归位行在册）
            ＋看护两级对读（8080 unified-status 门态开态＋申报组进册与实况一致＝零双守）
    工序⑤ 才动退役末棒＝停 8188 进程（插件仓门面进程＝用户口令窗）＋摘顶层 gate-comfy-split 条目
            ＋摘顶层 comfy 手填四枚（1101/2001/1001/3001＝GUARDDECL 目标态＝只留引擎模式条目）
            ＋看护两级归位收口（插件级条目进顶层＝launch 指主仓服务腿链·含 8188 虚拟口身份记账
            ＋插件内部级＝申报组经消费腿进册·顺序钉零重排＝S-6 在岗后方可摘手填）
    ——③④ 未绿不得动⑤＝先接线后摘门面＝任何前置回退＝config 摘 gate_target/gate_serve 键＝target
    回退 upstream＝现势 404 面天然复原＝8188 进程双轨在岗未摘＝零断供零数据危害。

**工序序修正呈清（批文建议序 ①转递→②装载→③扩键→④对读→⑤摘除 的修正）**＝CT 扩键与接线码（批文③）前移至装载窗（批文②）之前＝理由＝扩键未落则门 target 只能指 upstream 8787＝404 面不变＝「装载即真通」不成立＝批文②的目标（8080 MMD 路由真通）实际达成点在工序③④。语义零变＝只滚窗口次序＝如实呈清。

**工序① 本体转递子刀表（厚刀拆刀·沿 P6 六格验收形制＝签名面/docstring 逐字随段/零 C2 import 直证/行为等价回执/契约四键零触防混/ws fail-soft 具名）：**

    M-A 登记刀（零码）＝供物体交接件 .collab/outbox/SUPPLYOBJ-MMD-BODY-v1.md＝转递源清单×blob×行数
        （本体＋依赖闭包 10 枚＋配置面 6 枚·清单见写集）＝收文登记 INTK 沿册。
        验收＝六格①⑤＝件内 blob 与插件仓 HEAD 71f7231 现读恒等。
    M-B 环境/画像叶＝gateway/plugins/comfy_split/{env.py, profile.py, stage_timing.py}
        ＋tests/selftest_comfy_split_parity.py 开册。验收＝六格①②④＝blob 恒等钉＋import 闭包格。
    M-C 图/规则叶＝{cond_split.py, split_graphs.py, split_rules.py, safety_lines.py}
        ＋gateway/plugins/comfy_split/{gateway_tiers.yaml, gateway_weights.yaml, gateway_safety_lines.yaml}
        ＋parity 册扩。验收＝六格①②④。
    M-D 申报/键叶＝{plugin_declaration.py, plugin_declaration.json, keyauth.py, facade_keys.example.json}
        ＋parity 册扩。验收＝六格①②⑤（申报面与内核 plugin_registry 消费面防混白纸）。
    M-E 本体刀＝comfy_gateway.py 5128 行整体逐字随迁（零拆刀零删节＝拆刀即等价风险面失控）
        ＋parity 册钉本体 blob＝冻结源 `fc033632`＋插件仓 facade_* 行为等价套件对主仓副本跑＝行为等价回执。
        验收＝六格全格＝⑥具名＝h_ws :3151／门 ws 代理 :4434／bridge supervisor fail-soft :2251-2270 随迁在场直证。
    M-F 服务腿载体刀（工序③侧·git 写集零含或 bat 一枚随裁）＝服务腿 launch＝config 运行态 launch cmd
        面值（GPY 系解释器＋--port 实回环口＝gitignore 面在册不入 git＝沿 SIZEINJ 先例）；人肉入口 bat
        是否立＝归主理裁（ops 面另笔＝YAGNI 默认不立）。

**主仓写面（engineer 租约承载·exact）：**

    gateway/plugins/comfy_split/**              ← 工序①子刀 M-B..M-E 落位（新子包＝LLMPROBE P-3 甲
                                                  gateway/plugins/ 先例沿册；仓根零扰动）
    tests/selftest_comfy_split_parity.py        ← 转递漂移守卫册（blob 恒等钉＋import 方向钉＝逐子刀扩）
    gateway/plugin_registry.py                  ← S-1 形状闸滚更＝business_gate 收可选键 gate_target/gate_serve
                                                  （非空字符串或键缺位＝零触其余闭集腿）
    gateway/plugin_bootstrap.py                 ← S-2 接线腿 target 派生＝逐申报 gate_target 在场→解析
                                                  gate_serve（缺位回退链＝§①′ 条 4）／两键俱缺→回退
                                                  _config_target_face()（现势逐字节对等钉）
    gateway/collector_proxy.py                  ← S-3 版本针一行 rev17z→rev18a（族针随册＝若落裁归 NEEDLE
                                                  另票则本枚退出写集＝§六 候裁④）
    tests/selftest_plugin_registry.py           ← S-4 扩键形状格随钉（在场合法／缺位对等／坏形 drop 三臂）
    tests/selftest_consume_legs.py              ← S-5 接线腿三臂格＝gate_target+gate_serve 在场→门实体 target
                                                  恰 gate_serve 值／仅 gate_target→直用其面值／俱缺→回退
                                                  upstream 恒等（现势对等钉）
    gateway/ledger_watchdog.py                  ← S-6 申报-消费腿两级展开（候裁③并票态＝read_guard_services
                                                  扩读 backend_plugins.guard_entries＝组内顺序钉零重排＝
                                                  read_guard_services :344 现读只顶层＝新腿并花名册）
    tests/selftest_watchdog.py                  ← S-7 消费腿守卫册（申报三枚进册＋顺序钉＋顶层零 comfy 手填
                                                  目标态对读臂；候裁③并票态）

**运行态面白纸（在册不入 git）**＝`config.json`（gitignore 域）＝backend_plugins[0].business_gate 补 gate_target（8188 虚拟身份面值）＋gate_serve（实回环口面值）＋顶层 guard_services 摘 gate-comfy-split／摘 comfy 手填四枚／插件级条目进册（launch 指主仓服务腿链）＝滚更登记落本票收口行＝沿 SIZEINJ 先例（commit `61f3cd3`）。

**插件腿仓侧写集＝转递源只读零改**：`C:/Work/Projects/comfy-split-gateway` 全仓本票零写（HEAD `71f7231` 冻结只读面＝转递源 blob 指纹真源）；本体转递＝**复制随迁＋恒等钉**非移动（插件仓本体保留至收口后归 C2 侧处置＝另案不在本票射程）。

**契约整改面（本票零写·前置另票）**＝`docs/backend-plugin-contract.md` §一 business_gate 闭集补 gate_target＋gate_serve 两可选键＋（若候裁③并票）guard_entries 两级消费语义注＝**CT 系契约整改票前置**（架构席 docs 零写域＝CT 先例）＝时序硬钉＝CT 落笔先于/同窗于 S-1 施工。

**禁动面白纸**＝gateway/gate_registry.py（机制已闭包·零改）／gateway/hook_registry.py／gateway/keyauth 族（内核侧）／gateway/env 族／gateway/keys_pull.py／gateway/observability_container.py／gateway/ledger_watchdog.py（**仅候裁③不并票态**＝并票则退禁动入写集＝S-6 另笔在册）／monitor/**／monitor.html／data/**／data-defs/**／docs/**／CHANGELOG.md／MANIFEST.md（登记归主理收口笔）／tests 其余各册／插件仓全仓。

**装载形态判定（批文责「ws/aiohttp 依赖落点按现码复核写实」＝三形复核＋判定＋风险白纸）：**

- **L1＝内核进程内起 aiohttp 服务腿**（同进程线程·门 target 指自身回环线口）＝环境直证＝主仓解释器 3.13.14 `import aiohttp`→ImportError＋`import yaml`→ImportError（现跑在册）＝采 L1 须在主链解释器 pip 装 aiohttp/pyyaml＝**内核进程零三方依赖闭集破**（collector_proxy stdlib 白纸 :64）＋本体 5128 行 crash 面（evict/显存账/GPU 读腿/safety_lines ctypes :32）全进 8080 主链进程＝任一炸＝8080 全灭＝原候裁①(a) 风险白纸全额适用＝**不作首选·不推荐**；
- **L2＝本体进主仓码域＋独立进程服务腿（判定采此）**＝码随迁 `gateway/plugins/comfy_split/`（裁二「本体进主仓」兑现于码域面），运行态＝独立进程跑回环内口（非 8188·公网零监听），内核门 target 经 §①′ 解析指其实口＝解释器＝aiohttp 在岗环境（GPY cu130 或另立 venv＝ops 面值归工序③ launch 面）＝主链进程保持 stdlib 纯净＋崩隔保住＝**与 b1 原语义逐字合致**（「码迁入主仓 gateway/、仍独立进程回环口、内核门指之」）；风险如实列＝①服务腿进程仍需宿主与看护（起停链＋两级看护归位＝工序③⑤）②本体两仓两份＝漂移守卫＝blob 恒等钉（parity 册）＋插件仓只读冻结③「只剩一个 8080」在端口可见面兑现＝公网监听仅 8080（服务腿回环内口＝LAN/公网不可见＝沿体 docstring federation law 同款形制）；
- **L3＝handlers 重写进 stdlib 主链**＝aiohttp.web app/router/middleware 三面＋`web.WebSocketResponse` 两面（:3151/:4434）无 stdlib 宿主＝**ws 升级面宿主缺位白纸**（GATE 票 ws fail-soft 登记沿前）＝ComfyUI /ws 事件流断供＝功能破＋5128 行重写＝等价性失控＝**不可行**。

判定＝**L2**。批文两择（内核内起服务腿 vs handlers 重写）按现码直证各有硬成本，L2＝b1 原语义的诚实载体＝用户裁定语义「本体进主仓＋只剩一个 8080（公网面）＋8188 无真实服务端口」在 L2 全部成立；若主理/用户明确要求同进程（L1）＝需对价＝pip 依赖入主链解释器＋崩隔放弃＝呈请显裁后才滚。

## ③ 验收标准（全机械可判·随新序滚更）

- G1 守卫册全绿＝python tests/selftest_plugin_registry.py／selftest_consume_legs.py／selftest_comfy_split_parity.py／selftest_watchdog.py（并票态）exit 0（原格零红＋S-4/S-5/S-7 加项在场绿＝总格数具名随回执）；
- G2 git diff --name-only ANCHOR..HEAD ⊆ §② 写面 exact（子刀逐枚核：M-B..M-E 各笔仅触 comfy_split/**＋parity 册；主接线笔仅触 S-1/S-2/S-3/S-4/S-5；并票笔仅触 S-6/S-7）；
- G3 禁动面 blob 恒等现跑＝gate_registry `bdf90652`／hook_registry／keys_pull／observability_container 零 diff／ledger_watchdog `d37e1fb2`（未并票态）；
- G4 现网对读（换码窗后）＝8080 带有效 key `GET /history`＝**200**（直证①症状消失）＋/queue /system_stats /object_info 三面同读＋MMD 读面与 8188 现读面对拍一致（双轨窗内）＋**SIZEINJ G5 收口格随此窗**（t2i 256 直证＋edit 字节对等＝两票共用一窗沿批文）；
- G5 LLM 侧零回归＝/v1/chat/completions 透传对读＋无 key 探针 401 default-deny 面逐字节不变＋selftest_proxy 全册 exit 0；
- G6 看护两级对读＝（并票态）申报三枚经消费腿进册＋组内顺序与申报面值逐位一致（顺序钉直证）＋插件级条目 priority 语义对读＋摘 gate-comfy-split/comfy 手填后看护环日志零 ERROR＝两级花名册与实况一致；
- G7 8188 退役收口直证（工序⑤后）＝8188 端口零监听（连接拒＝无真实 8188 服务端口＝裁三白纸兑现）＋服务腿实回环口读通＋MMD 业务经 8080 回归全绿（G4 复跑）；
- G8 转递防漂移直证＝主仓 comfy_split 各件 blob ≡ 冻结源 blob（M-A 件面值）＋本体 `fc033632` 恒等钉在场＋import 方向机检＝comfy_split 面对内核零 import（内核对 comfy_split 仅装载腿静态白名单＝方向单向＝LLMPROBE G7 先例形制）。

**灰度判据（票内声明字段）**＝有行为面变化（MMD 前缀 404→业务通）＝**必灰度**＝载体＝工序③换码窗（用户口令窗）＋回退判据白纸＝config 摘 `gate_target`/`gate_serve` 键→重启→target 回退 upstream＝现势逐字节对等复原（S-2 缺位回退钉＝G5 臂直证）；灰度窗内 8188 进程在岗不摘＝双路可对拍＝对拍不一致即回退。
**证伪条件（票级）**＝G4 仍 404＝接线未生效＝收口门回退；G2 越界＝回退修票；G5 任一回归＝LLM 面破＝回退；G8 漂移＝转递不等价＝回退修刀；工序⑤先于③④＝违序＝节点4 直判 FAIL。

## ④ 边界约束

- 本票零门机制变＝gate_registry 五段骨架逐字节零触（GATE 票已闭面）＝只滚 target 派生源、申报形状、看护花名册三处；
- gate_target/gate_serve＝**可选键**＝缺位即回退 upstream＝缺省律沿 REG/GATE/CONSUME 三先例＝现势对等钉（未滚更申报面的任何装载＝逐字节现势）；
- 内核零 MMD 业务语义白纸＝target 值由申报面承载（C 插件侧数据）＝内核不持 MMD 端口名册／不写 8188/任何端口字面量入码面（守卫册钉＝写集两码面 grep 端口字面零命中＝S-6 消费腿同钉＝读键不读端口名）；comfy_split 转递面保持零内核 import（依赖图单向＝LLMPROBE 红线读法沿册）；
- 8188 退役语义已落裁（候裁① 落裁登记）＝**物理进程退役＋端口退役＋身份保留为申报虚拟口**＝8188 公网 bind 随进程退役自然收口；看护残留 gate-comfy-split 条目＝裁一点名待清之债＝工序⑤末棒摘除＝前置未清先摘＝MMD 断供＝顺序钉沿册；
- /ws 事件流面差如实呈＝现 8188 公网 /ws（minimal events）随门面退役收口＝整合后 8080 relay 面 ws 升级不支持（GATE 票 fail-soft 白纸沿前）＝A 侧 post-and-poll 主姿势不受影响（本体 docstring 白纸「post-and-poll clients」）＝A 若依赖 /ws＝随窗确认＝补救（内核 relay ws 升级）归另案非本票射程＝登记不擅扩面；
- commit subject 前缀〔TK-UNIGW-MMDINT-20261214-1〕＋禁 at＋不 push（主理冻结）＋Refs 三钉（DECISIONS DEC-HOST-2026-12-14-MMDINT-ADJ 节 · P6 SUPPLYOBJ 5436e939＋M-A 新供物体 · countersign d9dd11e6ab8683f1）＋子刀笔另加〔M-x〕段位标。

## 五、租约＋countersign（呈报字段）

- seat=engineer；path_globs 呈报＝gateway/plugins/**·gateway/plugin_registry.py·gateway/plugin_bootstrap.py·gateway/collector_proxy.py·gateway/ledger_watchdog.py（并票态）·tests/**（exact 语义由 G2 验收臂承束＝租约面 tests/** 沿先例形制；子刀各笔另可发窄租约＝lease-issuer 实例化时按刀切）；
- deny_globs＝gateway/gate_registry.py·gateway/hook_registry.py·gateway/observability_container.py·gateway/collector_proxy 其余面（needle 一行外）·monitor/**·config.json*·data/**·data-defs/**·CHANGELOG.md·MANIFEST.md·docs/**·.collab/decisions/**·插件仓全仓；
- countersign 呈报＝9984a68aad027f36（族体）／d9dd11e6ab8683f1（含后缀照登）；租约候架构签注后实例化；
- 架构席本票笔写域＝.collab/tickets/ 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面（①②已落裁登记·③随新序重呈·④⑤照原呈保留）

1. **候裁①·8188→内核形态＝已落裁（J-形态·DECISIONS MMDINT-ADJ 裁二＋主理批文在册）**：采 **b1 语义**＝本体进主仓＋内核 8080 服务 MMD 路由＝本席原推荐 b2（本体留插件仓）**撤回不作数**。装载形态本席按现码复核落 **L2（独立回环服务腿）**＝§② 判定节白纸；原 (a)＝L1／(c)＝L3 的风险原文继续有效供追溯。厚刀拆子刀＝工序① 子刀表 M-A..M-F（六格验收形制沿 P6 先例）。
2. **候裁②·MMD 门 target 载体＝已落裁登记（J-gate_target·批文「照你推荐落①」）**＝申报扩键＝CONSUME-ADJ「丙留路随申报扩键另票」预留路线兑现＝虚拟口语义下申报段 gate_target 指插件虚拟口身份（解析腿＝§①′ 条 4＝gate_serve 承载实口）＝CT 契约整改票前置硬钉沿册。
3. **候裁③·GUARDDECL 消费腿并票与否＝随新序如实重呈＝本席重呈＝并票**＝理由＝工序⑤「顶层只留引擎模式条目」需摘 comfy 手填四枚＝消费腿（S-6）未接即摘＝实例看护裸奔＝违 GUARDDECL 顺序钉（①接消费腿→②对拍→③才删手填）；若主理裁不归＝工序⑤须拆 ⑤a（摘 gate-comfy-split＋停 8188）/⑤b（另票接消费腿＋摘手填四枚）＝拆法随裁滚票面。并票态写集扩＝ledger_watchdog.py＋selftest_watchdog.py（已列 §② exact）；两级消费腿现落工序④⑤＝写集具名呈清＝如上。
4. **候裁④·版本针归属**（照原呈保留）＝本票功能性变化＝rev17z→rev18a 随票（写集含 collector_proxy 一行）或归 NEEDLE 另票（OBSFIX-NEEDLE 先例）＝主理直裁。
5. **候裁⑤·换码窗排程**（照原呈保留·工序编号随新序滚）＝工序③⑤两处触进程/重启＝权属用户口令窗（DEC-HOST 重启权限分立案）＝主理排窗；SIZEINJ G5 收口格随工序④在 8080 对读＝两票共用一窗可省一窗（批文在册）。

**不挂候裁面（点名勿呈）**＝gate_registry 机制语义（GATE 票已闭）；LLM 主链 relay 路径（零触白纸）；401/鉴权面（keyauth 零触）；观察容器七段拒收整改（OBSFIX 射程外另案沿册）。

## 七、批文登记（三裁转正·J 系编号照登·2026-12-14）

- **J-形态**＝用户三裁之裁一＋裁二＝8188 退役既定坐实＋本体必须转递进主仓（批文斥问语义白纸＝「C2 的交出件不是早就给你了吗？为什么到现在还没进你的插件？！」＝裁定＝本体转递进主仓成 C 业务插件模块）＝候裁① 落裁＝b1 语义＝b2 撤回；DECISIONS MMDINT-ADJ 裁一/裁二行在册＝countersign 引用对位＝本票 rev-1 笔。
- **J-两模式**＝裁三＝引擎模式（唯一端口·看护排序归网关）＋插件模式（一组端口打包·8188 虚拟口身份无真实服务口）＋看护两级（插件级之间归网关·插件内部级归插件＝申报顺序钉落码）＝§①′ 白纸成文兑现。
- **J-gate_target**＝批文「候裁②照你推荐落①」＝申报扩键预留路线兑现＋虚拟口语义＝§六 候裁② 落裁登记兑现。
- 票前复核＝主理批文在册（「主理票前复核通过＋用户三裁到位＝本消息即批文」）；Status 滚 **active**（候排刀）；ANCHOR 滚 `ea3bbda`（现读如实核＝批文预核值 3be502c 已被 ADJ 笔推进＝更正）。

## rev-1（append·三裁滚票面转正笔·2026-12-14·正文随本笔滚·开票原文随滚覆盖处见 §六/§②/§③ 各节落裁标记）

- 滚票面性质＝批文转正（非节点5 签注＝租约签注候排刀另笔沿 OBSFIX rev-2 先例体例）；滚面＝本票面一枚＝零施工零改码零 commit（票面文件 untracked 态沿开票笔·不入 git 归主理收口笔沿册）。
- 滚面对位＝①§六 候裁①→落裁登记（b1＋L2 判定）②新增 §①′ 两模式两级契约白纸③§② 工序重排（子刀表 M-A..M-F＋装载形态判定节＋写集扩 S-6/S-7 呈清）④§③ 验收滚更（G4 随 SIZEINJ G5 同窗·G6 两级对读·G7 端口零监听·G8 防漂移新增）⑤开端读数现跑刷新（ANCHOR `ea3bbda`＋环境直证 aiohttp/yaml ImportError 新增）⑥§七 批文登记行（J-形态/J-两模式/J-gate_target）⑦Status draft→active。
- 回执义务履行＝新工序子刀表见 §②；新写集清单见 §②＋§五；ws/aiohttp 落点复核结论见 §② 装载形态判定节；两级看护改动面见 §①′ 条 3＋S-6/S-7；开端读数见头部。

（票体完）

## 收口笔（主理 2026-12-15·append-only·正文不回改）

- **Status 滚更**＝active → **closed**。
- 收口依据＝节点4 独立验收全绿：QA fresh 窗（qa-mmdint-node4c）判词件 `.collab/audits/QA-NODE4-TK-UNIGW-MMDINT.md`（入册 commit 3341dd1）＝G1-G8 八格全 PASS-with-notes＋工序序现场态不违序＋证伪五枚现行面全未触发。
- SIZEINJ G5（换码窗运行态验收）已另窗闭（QA-ACCEPT-TK-UNIGW-SIZEINJ-G5.md sha 0af0a09c）＝G4 换码窗格随现网对读直证闭合。
- 随判词入挂账观察两枚＝①S-3 版本针未滚（现面 rev17z＝候裁④收口面）②comfy-1001（enabled=0）残留顶层＝GUARDDECL 目标态 1/4 差。两枚入挂账薄票面候点名，不阻本票收口。
- 历史断供窗（12-14 21:56→00:10 ≈45min）＝用户直裁改序归因在册（DECISIONS :800/:805），判词三判据不判红。
- 落盘拦截插曲如实登记＝QA 席三次 Write 回显被敏感检测拦＝写入本身 19:17 已落盘（结构核验八格齐）；主理誊定重复本已删复归一。

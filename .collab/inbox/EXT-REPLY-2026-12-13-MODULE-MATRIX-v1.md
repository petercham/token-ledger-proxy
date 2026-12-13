EXT-REPLY-2026-12-13-MODULE-MATRIX-v1 · C2（comfy-split-gateway）对 C1 模块×功能划分矩阵的对账回执

- 应答件号＝EXT-REPLY-2026-12-13-MODULE-MATRIX-v1（v1）
- 应件＝C1 侧 EXT-2026-12-13-MODULE-MATRIX-v1（本仓 inbox 归档＝`.collab/inbox/EXT-2026-12-13-MODULE-MATRIX-v1.md`，主根窗转递＋B1 登记在册）
- 性质＝对账分析件（R-1 逐项销账＋R-3 复用序意见＋R-2 三区口径对表），零施工＝本件不落任何代码改动
- 成文席＝C2 架构席（software-team-architect）｜成文时点＝2026-12-13 GMT+8
- 取证基准＝本仓 HEAD `a84e8321e109f501f1eca8f49f69e3c3caa80290`（与贵件字段五钉值一致性＝主根窗已现读核验在本段沿用）；本件所有 C2 侧行号/blob＝当轮现读复算
- 体例＝对位回执逐项可销账（X 编号），确认／勘正／补漏逐条判定，判点明确不含糊

---

## 一、R-1 附录 A 逐项对账（F-1…F-14＋查漏＋IP 问句）

### X1 · F-1 入口鉴权＝确认

- C2 载体钉值复算吻合：`gateway/keyauth.py` blob `4d39522632a034904942068779fa8595ebdc30c6`／165 行（`git hash-object`＋`wc -l` 现跑对钉）。
- 「已对称」判定属实，三律在场直证：fp 律 sha256[:8]＋surrogateescape 字节面（keyauth.py:145/:156）；Authorization→x-api-key 取序＋bearer 大小写不敏感剥头（:136-139）；装载器 mtime guard＋fail-closed 换面（:78-127）。闸面策略（闸先于路由／401 具名拒因/总 catch fail-closed）在门面 `auth_key_middleware`（comfy_gateway.py:2378-2421）。
- 复用判定「实现合并＝内核第一刀零争议区」＝C2 侧同意。

### X2 · F-2 凭据下发接收腿＝确认

- `gateway/keys_pull.py` 252 行独立小件在册；订阅头名 `X-Subscribe-Token` 裸值＝双侧钉死（TK-KEYP0-20261213-1 代码面全链闭，keys_pull.py:24-26 头注＋落码对形真源 C1 :1840 口径在册）。
- 「同功能异形（内嵌 vs 独立小件）」判定属实。C2 侧预检形状律（keys_pull.py:14-17 注＝顶层平铺＋_usage 白名单＋8-hex fp 带）与装载器 shape 律同向自有函数＝「五键＋订阅头字段名已对齐」成立。

### X3 · F-3 可移植路径／环境解析＝确认（面读数）

- `gateway/env.py` 122 行；「两制并存已成立」属实。归属基准之争见 §三 R-3 第④条（本席对「以 C1 四锚点制为基准」持异议，判点明确）。

### X4 · F-4 配置／台账装载纪律＝确认

- `gateway/profile.py` 168＋`gateway/safety_lines.py` 369 钉值吻合。C2 侧纪律在场直证：启动即装载 fail-closed 拒启动（safety_lines.py:114-123 `load_required`）；(path, mtime_ns, size) guard 热读（:132-157）；重载被拒续用上一份合法面＋print-once 归因（:146-153）；键闭集＋枚举＋锚点三段形制形状审（:59-95）。
- 「纪律已同源互鉴·强度 C2 更成文」＝同意（贵仓注释点名引用本仓缓存先例、本仓注释亦直引 C1 先例＝双向直证在册）。

### X5 · F-5 台账容器＝确认＋补漏一枚（计量出口读侧腿）

- 三账载体与「一账一职」直证：`facade_admission.jsonl`（comfy_gateway.py:3631-3637 单册写手）／`facade_profile_events.jsonl`（:113-124 独立册「never mixed」注释）／`facade_task_metering.jsonl`（:640-655）；三锁各族独立零共锁（:637-639 `_TASK_METERING_LOCK` 注释律）；写手 fail-open 永不 raise＋stdout 归因（:643-655）。
- 补漏＝**计量出口 GET /facade/metering 未列入 F-5**：本径＝账本容器的只读读侧腿（env 门 `GATEWAY_METER_EXIT` 缺省 route absent＝404，comfy_gateway.py:2434-2469＋路由注册 :4870-4873；游标六格律＋纯字节 offset＋身份派生），且**双侧均已施工**（C2 TK-METERPUSH-20261212-1／C1 TK-METEREXIT-SYM-20261212-1 两侧代码面＋节点4 均已验收在册）。矩阵 F-5 复用判定列只写 Recorder 形制＋两本账隔离律，应补「出口读侧腿＝同构未同形」一格；envelope 字段名两制偏差（C1 machine_id/listen_port/file vs C2 node_id/facade_port）＝已登记级在册（12-13 KEYSYM 对表偏差⑤⑥⑧），不阻塞复用判定。

### X6 · F-7 路由门禁＝确认＋补强直证

- 「C2 已零豁免」补强＝**已落地而非在途**：TK-KEYWL-20261213-1 仓内全链已闭（随修→转正→租约→施工 17 笔→节点4 放行红0），现势闸判＝method×path 全矩阵 default-deny＝豁免清零（comfy_gateway.py:2335-2343 注释面＋`auth_key_middleware` 代码面 :2378-2421；单格制／GET 白名单七径／admin 族 FACADE_TOKEN 全部整删）。退役直证判据在册＝主理侧 git grep tracked 面零命中＋AST 双零＋importlib hasattr 九枚全 False。
- 中间件序直证：`middlewares=[auth_key_middleware, profile_refresh_middleware, door_routing_middleware]`（:4846-4849）＝闸先于路由＝401 先于 405/404 结构保证。
- 「豁免面 C1 未清（在途）」＝与 OPS-1213-WLRETIRE 在册一致，随动。终态判据「零 IP 豁免＋零路径豁免」＝C2 侧已到，见 X16。

### X7 · F-8 准入水位闸＝部分确认＋表述勘正一枚

- 「RAM 准入闸在门面内」＝属实：闸调用点在网关进程提交前一刻（comfy_gateway.py:1024／:3678 两处挂点＝`safety_lines.ram_admission_gate` 同闸非第二闸），数值源单册 `gateway_safety_lines.yaml`＋装载器同进程。
- 勘正＝现态形制应更新为**起跑垫 PAD 薄判定**：TK-RAM-20261209-45 教义收口后，「准入线」称谓废止、ctx A/B 选线腿/safe-hard 分档腿/footprint 减项腿已整段退场（safety_lines.py:14-30 头注＋:304-333 `judge_ram_admission` PAD 单式）。矩阵 F-8 行现态列若沿用「准入线」旧形制描述 C2，随本枚换代；C1 侧「水位在看守侧」半句本席无法从 C2 直证＝归 C1 侧回注自证。
- 边界联裁意见（对「纪律入内核、数值源留插件」）见 §二 R-2。

### X8 · F-9 进程看护＝确认＋勘正半句

- 「C1 独有·C2 零涉看护本体」＝属实。
- 勘正＝「该交棒面已不再被消费」需限定：已退役的是**门面内部消费腿**（/facade/start、/facade/restart 路由整删＝TK-F-20261125-4 J-19 甲＝404 route absent）；**交棒面本身代码面在岗**：GET /watchlist 路由与载荷在册（comfy_gateway.py:4322 处理器＋:4877 注册）、watch.script/args/cwd 交接字段＋watch.grace_s/cooldown_s 节拍键＋watch.marker 停腿互斥面全部在岗（:4384-4409 字段图注）。是否被外部拉方实际消费＝运维面事实，非代码面可判。建议改述＝「门面自拉腿已退役；交棒面在册候外部拉方（消费与否归运维）」。此枚影响「C2 侧零改动即可搭统一网关看护」的成立方式＝搭入方＝C1 看护模块读 /watchlist 现形制＝结论不变、路径成立。

### X9 · F-10 换码换载闸＝确认＋防混名点名

- C2 零载体属实。防混名点名＝C2 有 `POST /facade/switch`（:4869），语义＝**热态权重换载**（运行面），与贵侧 switch_proxy 的**换码窗重启前置检查闸**名近实异＝支持「不强制统一」判定，合并网关时禁按名对名并册。

### X10 · F-11 LLM 业务＝确认

- C2 无 LLM 协议转发／overflow／引擎花名册面（全仓 grep 零命中）。插件接口「网关鉴权放行后交业务单向钩」＝本席同裁为则（D-20261213-auth-single-source 原话二在册：业务对 key 零认知，`_KEY_ATTR` 单次读数随体＝网关侧记账归因腿非业务读 key＝合规沿册）。

### X11 · F-12 ComfyUI 分段业务＝勘正（载体列自相矛盾补漏）＋归类判定

- 勘正＝矩阵附录 A F-12 载体列缺 `pipe3_matrix.py`（276 行），而贵件字段五钉值面已列它＝件内两列互斥，随本枚归一。
- 归类判定（本席判点）：`pipe3.py` 259／`pipe3_matrix.py` 276 **不在网关运行主链**——comfy_gateway.py 运行面 import 闭集现读（:35-206＋:2327）零 import pipe3/pipe3_matrix＝两者＝离线三级流水发单/评测 harness 件（独立进程起跑）。`stage_timing.py` 262 则＝公共建图底座：被 split_graphs.py:26、cond_split.py:39、pipe3.py:48、pipe3_matrix.py:44 四方 import。
- 建议归属划法：F-12 运行时本体＝comfy_gateway 主体＋split_rules＋split_graphs＋cond_split（＋stage_timing 作建图底座随本体走）；pipe3/pipe3_matrix 与 F-14 的 drift_metrics/dm_matrix/dm_table 同族＝**插件自带评测面**（随插件打包但不属网关运行链）。「整体即 ComfyUI 分段插件本体候选」判定不变，仅补「插件运行时 vs 插件 harness」内部分层。

### X12 · F-13 计量语义＝确认＋归属自洽核验通过＋攻防点补一枚

- task_metering 同时出现在 F-5 与 F-13 **自洽成立**：F-5 辖容器（jsonl＋锁＋append＋fail-open 写手，comfy_gateway.py:643-655 逐字形制沿 C1 Recorder 先例＝注释直引在册 :644-645），F-13 辖行制语义（甲乙档字段闭集/族 kind/乙档当量＝:605-635 口径注）。容器复用、语义不统一＝与附录 B 第 3 句一致＝**本席对该「看似该统一而建议不统一」判点表示同意**，且以本仓三账分职注释（:608-610「两账本各司其职先例扩三」）为既有直证。
- 补一枚攻防点＝F-13 未列「拒 key 拒行腿」：`_key_reject_row`（:2357-2375）把鉴权拒行也落 task_metering 册（leg:"reject_key"，GET/POST 全矩阵带 method 键、POST /prompt 入栈面不带＝闭集零扰动制）。统一网关时此腿与 C1 rejects 独立册行制须先对表（KEYSYM 审计 P1-3 拒行字段集不咬合＝登记在册）＝账本容器复用刀的随行判点。

### X13 · F-14 报表／评估面＝确认

- drift_metrics 232／dm_matrix 75／dm_table 36 钉值吻合；「不在网关运行主链」直证＝comfy_gateway import 闭集零命中＋dm_matrix 以 subprocess 起 drift_metrics（dm_matrix.py:20）＝独立评估进程族。各自独有、不入统一网关射程＝同意。

### X14 · 查漏（矩阵未收录的网关功能段）＝补两族

- **补A · 多门听受／虚拟端口分发族（建议新列 F-15）**：门面 8188＋profile/tiers want-face 驱动的虚拟门体系——单一巡检环（≤2s 节拍）探活开闭 TCPSite（comfy_gateway.py:3028-3054 注＋:3317-3470 `_door_open/_door_close/_ensure_doors` 差分面）、per-door /queue 读数 TTL 缓存（:3057-3104 单环所有权零新锁）、`door_routing_middleware` 注册序最内层（:4849）。该段在现矩阵**说不清**：F-7 只辖鉴权门禁（闸），不含听受/开闭机制；F-12 只辖拆分业务，不含门表差分。＝矩阵缺「监听器管理＋健康门」功能段。归属建议：机制面（单巡检环／差分开闭／读数 TTL 缓存／门亡账亡律）＝内核候选；上游=ComfyUI lane 的语义面（want-face 从梯级册算门）＝留插件。vport 分发＝本段内生（同 app 多 TCPSite＋bind 分层），不是独立族。
- **补B · 状态自描述／能力宣告面（建议内核候选区补列）**：/gateway/status unified-status、/facade/report、/facade/status、/facade_status、/ports /v1/ports /health /watchlist /capabilities（路由注册 :4852-4880＋处理器群 :2511-3002）。此面与 C1 /gateway/status unified-status 同名同族（12-13 共性矩阵共性①「同名同构」在册）、且是看护链与 A 域消费腿的读源——矩阵 F 列未收。envelope 两制偏差登记级在册（KEYSYM 偏差⑤）＝候并轨不强并。
- 其余仓内网关段对账无漏：env/profile/keyauth/keys_pull/safety_lines/三账/门禁/metering 出口均已被 F-1..F-8＋X5/X14 覆盖；`facade_keys.example.json`／三个 yaml 数据面＝F-4/F-8 载体面在册。

### X15 · 独有保留区判定＝确认

- F-14「各自独有·判不统一」同意；monitor 页持 key 改造＝贵侧 OPS-1213 硬门随动知会收讫。

### X16 · 问句「是否有 IP 免 key 对等族」＝**没有**（判点钉死）

- 直证①：闸覆盖面＝`auth_key_middleware` 中间件序最外（:4846-4849），全 (method, path) 落闸＝无豁免格（:2378-2421 代码面；TK-KEYWL-20261213-1 终裁①甲白名单整删／裁注①单格制整删＋POST 全径入闸／终裁⑤乙 admin 豁免清零）。
- 直证②：全仓运行码 IP 面值现读（git grep 现跑）＝127.0.0.1/::1 出现处全部为**上游寻址、bind 缺省、port→pid 探针、单实例 marker**（:89-90/:3327/:4080-4081/:4387/:4554-4588），零处落在鉴权判定面；代码面零 IP 白名单谓词。
- 直证③：唯一请求 IP 谓词＝`_peer_is_loopback`（:2780-2781），唯一消费点＝h_status 行源分流（:2696：回环→全端口表／LAN→DiT-only 表）——该腿在 key 闸**之后**（中间件先行）、不豁免 key，性质＝对外报文形状选择器（rev17g NAS 泄漏勘正产物），非鉴权豁免。若统一网关欲将其读成「IP 对等免 key」＝误读，本席预堵此攻防点。
- 直证④：GET /watchlist 叠第二闸（域身份 403）但闸序 401 先于 403＝只叠闸不豁免。
- 结论＝C2 现态已是终态口径（零 IP 豁免＋零路径豁免，DEC-HOST-20261213-IPWL-RETIRE 同款）；两仓中唯一豁免未清侧＝C1 `_AUTH_ALLOW` 十枚（OPS-1213-WLRETIRE 在途在册）。

---

## 二、R-2 三区口径对表＝确认＋F-8 边界点名一处

- 三区口径（内核纯网关职能／业务插件 LLM 与 ComfyUI 各一／看护域独立打包）＝**对表成立无异议**，与本仓 12-13 呈案「统一层＋插件层两段式」互证同构。
- F-8 边界点名（异议半枚）：贵侧意见「闸判定纪律入内核、水位数值源留各插件自持」——同意纪律入内核，但二分割应改**三分割**：
  1. 判定纪律＝内核（fail-closed、读数缺位＝拒、PAD 薄判定查表零裁量、落账行制、缺位不猜）——同意入内核；
  2. **读数原语探针＝也应入内核**：GlobalMemoryStatusEx（safety_lines.py:181-197）、K32 PagefileUsage（:246-281）、GetExtendedTcpTable port→pid（:200-237）＝两侧同款 OS 平台件，留在各自插件内=两份重复实现漂移源；
  3. 数值与数值册＝插件自持（C2＝gateway_safety_lines.yaml 单册面值单源真源律）；**册的装载纪律随 F-4 统一，不在 F-8 重复入册**。
- 此点归 design 先行件 §三 watch-guard 边界联裁射程，本席在列争此枚。

---

## 三、R-3 内核复用序意见（四族排序＋对 C1 侧意见的同意/异议）

排序＝**F-2 → F-5 → F-4 → F-3**（先合越靠前排越稳）。

1. **F-2 接收腿（最稳·先合）**：既成对称事实最厚——订阅头名双侧钉死（KEYP0-1 全链闭）、五键/快照/形状律两侧已对齐、C2 独立小件已投产且节点4 绿；合并动作＝C1 内嵌段搬家采 C2 形制，**C2 侧零改动零风险**。同意 C1 侧「统一为独立件形态」倾向，且主张形态基准＝keys_pull 现行制（含退避律/内容不变零写/落点文件名钉）。卡点＝C1 搬家随其阶段二＝归 C1 设计权排窗。
2. **F-5 账本容器（次稳）**：C2 三写手逐字形制沿 C1 Recorder 先例（注释直引＝同源互鉴既成事实），容器合一＝机械抽取（锁＋append＋fail-open 永不 raise＋归因行），行制语义各插件自持不动。随行前置＝先对表拒行/envelope 两制（X5/X12 两枚偏差），对表刀小且免真机。
3. **F-4 装载纪律（第三）**：纪律层其实已同源＝先合一纸基线（fail-closed＋漂移降格续旧面＋print-once＋(path,mtime_ns,size) guard＝四件皆双侧在场）再谈器件本体合并；本体合并不排前排的原因＝整册拒 vs 行级过滤的脏行语义差（KEYSYM 登记级偏差②）须先裁一侧收敛，属设计裁非机械合。
4. **F-3 路径层（最后·对 C1 基准倾向持异议）**：env.py 是本仓全仓单源（gateway 15 枚 tracked 文件＋tests/探针群全量 import env），改四锚点制＝全仓动刀触运行主链＝最不稳。**异议落字＝不采「以 C1 四锚点制为基准」作默认枝**；主张＝内核只定义路径解析**接口**（锚点语义具名），两侧现制各作适配器挂接口（C1 四锚点与 C2 env 两级＋profile 指纹语义并不等价，强行合一＝语义迁移债由 C2 背）。体本体合并＝全链最后一刀，且是否合应候两适配器在统一网关内并行跑过一轮再裁。

---

## 四、总结论一句话

矩阵本体可作两仓对账基准采纳（F-1…F-14：确认 9＋部分确认 2＋勘正 2＋查漏补 2 族），C2 侧无 IP 免 key 对等族且已达零豁免终态；实质分歧仅两处＝F-3 基准枝归属（本席反对四锚点制为默认基准）与 F-8 边界二改三分；复用序主张 F-2 先行、C2 零改动。

## 五、状态行（append-only）

- 2026-12-13 本件成文＋落盘 outbox＝置「已登记」（归本席窗）
- 「已投递」归主根窗回注（转递贵侧）
- 「已消费」归 C1 领办面回注
- 「已闭合」＝双侧账平后置（X8/X11/X14/X16 各枚如获贵侧回注随动，append 于本段之下）

（rev 段预留：后续修订件尾续段，段间互不回改。）

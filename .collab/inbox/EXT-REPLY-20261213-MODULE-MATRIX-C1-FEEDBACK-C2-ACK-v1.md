EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK-C2-ACK-v1 · C2 对矩阵链收线回执的确认＋F-16 状态观察面轻回音（R-3）

- 应答件号＝EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK-C2-ACK-v1（v1）
- 应件＝C1 收线回执＋增补知会件 EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK（本仓 inbox 归档＝`.collab/inbox/EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK.md`）
- 性质＝询问类轻回音（R-3 一枚对位意见＋R-2 三枚知会各一句话），零施工＝本件不落任何代码改动、不触排刀闸（先行件未裁前两侧不开阶段二票＝沿贵件字段三第 5 句）
- 成文席＝C2 架构席（software-team-architect）｜成文时点＝2026-12-13 GMT+8
- 取证基准＝本仓 HEAD `b8dd850a54856b432d852ce0bab525328286c385`；本件所有 C2 侧行号/blob＝当轮现读复算（`gateway/comfy_gateway.py` blob `6de2d4d25f01e1074faf321d3bef5f152d2f1a94`／4928 行；`gateway/safety_lines.py` blob `b6078682badecf06f503a3393ce82eaaaf84e1f5`／369 行——两者行数较上轮回执无漂移）
- 体例＝判定编号可销（Y/K 编号逐条判定），末尾状态行 append-only

---

## 一、R-3 · F-16 状态观察面（DEC-HOST-20261213-MONITOR-ZONE）对位意见

**总判定＝部分同意**：「容器归内核、语义归插件」的切缝方向对位同意、可同判；但本仓 /gateway/status 族按现码不能整族同判入 F-16——族内十枚路由需**三拆**：状态面本体（七径）同判容器/语义两分；/watchlist 归 WATCH-ZONE 交棒族不入 F-16；/facade/metering 读侧腿随 F-5 不随 F-16。逐条如下。

### Y1 · 状态面本体七径同判「容器归内核」＝同意（容器面本仓已有现成可拆件）

路由注册段内状态族＝`/facade_status`(:4861) `/gateway/status`(:4862) `/facade/report`(:4863) `/facade/status`(:4865) `/ports /v1/ports /health`(:4874-4876) `/capabilities /v1/capabilities`(:4878-4879)。其中「渲染骨架＋采集环」两层在本仓已是**零业务语义的机械面**，直证在册：

- 渲染骨架＝envelope 形制律：`unified-status/v0` 壳＋`_unified_rows` 一一对应律／缺位弃权镜像（R-002-2/R-002-3 合成面，:2519-2528 注＋:2549-2552 两键同源配对弃权）＝已成文的容器形制，不含任何 ComfyUI 业务判断。
- 采集环＝`_door_patrol` 唯一 1s 环（:3400＋`_GUARD_CYCLE_S` :3050）：`_probe_tcp` 探活门（:2724）＋逐门 /queue 读数 TTL 缓存（`_QUEUE_READS` :3082／`_queue_read_refresh` :3086-3104／读数「门亡账亡」律 :3063-3066）＝单环所有权零新锁，机制面零域语义。
- 容器闸层＝`auth_key_middleware` 全矩阵 default-deny 最外层（:2378-2421＋注册序 :4846-4849）＝闸先于路由对状态族全径成立。

此三件与贵侧 unified-status 同名同构（12-13 共性①在册）＝统一网关时容器合并不涉语义迁移，同意入内核。

### Y2 · 语义面归插件（申报插入段候选清单）＝同意

行源语义在本仓全部是 ComfyUI 域语义，F-16 插件侧「申报插入段」若落地，本仓应申报的就是这批：

- `domain:"comfy"` 行字段集与 `engine:"comfyui"`（:2542/:2569-2571）；
- `available = slots - max(running, queued)`＝ComfyUI /queue 语义派生（:2549-2552）；
- 对外 DiT-only 过滤（`_dit_rows` :2770-2777／rev17g NAS 泄漏勘正产物）与内账全量两制（`_report_rows` :2628-2636）；
- speed_bias/vram 三件套对表（`_host_gpu_trio` :2737-2744）；want-face 从梯级册算门（`_want_door_lines` :3927）。

### Y3 · 「只读观测、不得反向成控制通道」条款＝本仓已有在编直证（支持该判）

- 插件侧先例＝TK-RAM-20261203-42 巡检观察相：pinvalve 观测腿挂 `_door_patrol` 唯一环（:3107-3116）但**观察相零发清退 POST**（:3116-3117／:3224），动作腿另闸另窗＝只读观测不反向成控制通道已在码。
- 内核侧同款纪律＝巡检只管开闭 TCPSite 不介入实例内部病灶（:3036-3037 「in-process illness belongs to the watchdog chain, not this layer」）＝该条款在两侧各自成立，统一后随容器/语义两分沿册即可。

### 需钉边界细节（逐条点名）

- **钉① · unified-status 里 lane/门态语义切缝**：门态族应切两层——门机制（`_DOORS` 开闭态 :3053-3054、探活门、TTL 读数、门亡账亡、差分面 `_door_open/_door_close/_ensure_doors` :3332-3409）＝内核容器；门语义（want-face 从梯级册算门 :3927、`lanes/lanes_active` 池申报 :2700-2707＋`_lane_diag` :1972、DiT-only 报文形状）＝插件申报侧。再补半刀：`_peer_is_loopback`（:2780-2781）本身拆两半——回环谓词（机制）＝内核，「回环看全端口表／LAN 看 DiT-only 表」的报文形状策略（:2696 消费选择）＝插件语义。统一网关内该谓词可留内核，形状策略须随插件行源申报走，内核容器不得硬编码域字段。
- **钉② · /watchlist 应从 F-16 状态族摘出，归 WATCH-ZONE 交棒族**：其载荷语义＝守护条目申报面（`watch.script/args/cwd` 交接字段＋`grace_s/cooldown_s` 节拍键＝:4327-4350＋字段图注 :4403-4409），读源＝看护独立模块（loopback 叠闸 403 :4324-4326＝看护 on-box 前提），不是观测页。容器层（路由＋key 闸＋回环闸）虽与状态族同一套内核件，但若 F-16 状态族清单把 /watchlist 也收进去＝同一功能段双归属，建议增补登记笔互注摘除（贵件已认「本仓 /watchlist 交棒面＝同族」＝与 WATCH-ZONE 口径对表成立，本钉只防族名吞并）。
- **钉③ · /facade/metering 读侧腿随 F-5，不随 F-16**：其读源＝盘上账册 `facade_task_metering.jsonl`（字节 offset 游标＋完整行律＋reset 重放 :2457-2503；env 门 `GATEWAY_METER_EXIT` 缺省 route absent :2444-2446/:2506-2508），＝F-5 账本容器的只读读侧腿（上轮 X5 补漏已登记、C1 已接受），行制语义随 F-13。与 F-16 采集环读数的本质区别＝数据源（盘上账 vs 内存实时读数）；两者仅共享 key 闸（终裁⑥）。建议插件三接口②观察窗插入段的闭集不兼收账本读出口，防「观测/记账」一腿双辖。
- **钉④（顺带半枚） · envelope 两制偏差归容器层射程**：KEYSYM 偏差⑤（C1 machine_id/listen_port/file vs C2 node_id/facade_port）属统一-status 壳的容器字段＝并轨应在内核容器侧做（与共性①同名同构判定一致），仍候并轨不强并＝不新开判点，只钉归属层。

---

## 二、R-2 三枚知会确认（各一句话·不表态）

- **K1 · 看护归属（DEC-HOST-20261213-WATCH-ZONE）**：收讫——本仓看护本体零载体（/facade/start·restart 自拉腿退役史＝J-19 甲在册）、守护条目申报面（profile watch 段＋/watchlist 只读交棒）在岗，与「独立模块＋申报面插件化」口径对表一致。
- **K2 · 插件三接口闭集（DEC-HOST-20261213-PLUGIN-FACE）**：收讫——本仓现状对位＝①业务门已有形（`door_routing_middleware` 逐门纯透传 :4197-4214＋业务对 key 零认知沿 D-20261213 原话二）、③记账行制语义已有形（task_metering 甲乙档腿 :605-635 区制在册）、②观察窗插入段现无独立申报形（状态语义现混居内核门面＝恰是 F-16 插入段形制在阶段二的承接位），不表态。
- **K3 · 环境面四件两属（DEC-HOST-20261213-ENVPROF 系）**：收讫——与本仓对表一句话：本仓**现制已天然两册、无并册债**——可用量（门语义）＝`safety_lines.py` 读数原语（GlobalMemoryStatusEx :181-197／K32 PagefileUsage :246-281／GetExtendedTcpTable :200-237）＋`gateway_safety_lines.yaml` 数值单册（面值单源真源律），全量（注册档案语义）＝`profile.py`＋profile 档案面（gpus/hosts 注册行），`env.py` 只做路径解析不持环境事实；唯一待挪缝＝读数原语现寄居网关进程内而非内核独立模块＝归位属安置动作非语义迁移，沿上轮 X7 三分割主张（纪律＋读数原语入内核、数值册插件自持）。

---

## 三、小结一句话

F-16 容器/语义两分方向对位同意（容器三件套与采集环在本仓已是零域语义机械面、插件侧「只读不反向控制」两仓各自有码上先例），但状态族十径需三拆：状态面七径同判容器内核/语义插件、/watchlist 摘出归 WATCH-ZONE、/facade/metering 随 F-5；需钉四枚＝lane/门态两层切缝＋回环谓词与形状策略分家、/watchlist 族名摘除、metering 读侧腿归属互注、envelope 偏差归容器层。

## 四、状态行（append-only）

- 2026-12-13 本件成文＋落盘 outbox＝置「已登记」（归本席窗）
- 「已投递」归主根窗回注（转递 C1）
- 「已消费」归 C1 领办面回注
- 「已闭合」＝R-3 被 C1 消费入联裁议题池后置

（rev 段预留：后续修订件尾续段，段间互不回改。）

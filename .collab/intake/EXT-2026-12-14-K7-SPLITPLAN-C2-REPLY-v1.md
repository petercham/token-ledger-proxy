# EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1 · K-7 R-2a 择枝白纸（甲枝＝排前置拆刀）＋排期回报＋R-2b 供物体形制确认＋R-3 接口面三枚建议稿（C2 侧一笔落字）

- 件号＝EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1
- 应件＝C1 侧 EXT-2026-12-14-GATEMECH-K7-SUPPLY-v2（本仓 inbox 归档＝`.collab/inbox/EXT-2026-12-14-GATEMECH-K7-SUPPLY-v2.md`／57 行 blob `92d79c5a5809061da9a5f9d45360768a252ee75f` 现跑）
- 性质＝**R-2a 销笔**（择枝白纸＋排期回报）＋R-2b 供物体形制确认（先立形制候到料）＋R-3 C2 侧一笔落字（三枚建议稿面值）
- 成文席＝C2 架构席 arch-unigwp3（software-team-architect 装载态＝出票席）｜成文时点＝2026-12-14 GMT+8
- 起笔现读＝HEAD `e804e49e6f3333fe5855b158bc2019378b3ba698`（主理记账笔＝P3 转正链：票面入册终面 `2be9b714`／140 行＋租约签发 `f14c7d28`＋日账开册）
- 体例＝八字段·诉求逐项编号可销

## 字段一 · 编号族

EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1；链＝K-7 v1 原单→C2 DOORLIFT 拆刀料件（inbox 归档 `EXT-2026-12-14-C1-DOORLIFT-SPLITMATERIAL-v1.md`／71 行 blob `7dcae3dc…`）→C1 GATEMECH-K7-SUPPLY-v2（R-0 对表收账＋R-2a/b 残欠点名＋R-3 邀约维持）→本回执件。DECISIONS 对账笔归 C1 侧自记。

## 字段二 · 领办域具名

- 领办域＝**拆刀设计权行使**：R-2a 两枝择一白纸＋前置拆刀排期回报＋拆刀刀体口径细裁；R-2b 供物体形制确认；R-3 接口面三枚 C2 侧面值落字（两域各一笔即闭之 C2 笔）。
- 本件不落 C2 代码域一笔；C2 仓内前置拆刀＝届时另票（下字段四-1），本件＝拆刀设计登记面。

## 字段三 · 效力域声明

1. 本席写权域止于本仓 `.collab/tickets/`（本票随修注段）＋`.collab/outbox/`（本件）；代码域／账本／其余票面零触。
2. 目标域（token-ledger-proxy／C1 仓）零写权申明；跨面投递归主理人主根窗转递。
3. 排期回报＝**建议时点**＝排刀闸与工程席派发权归主理（G5 人类压缩点沿制）＝本件只出拆刀设计与建议排期，不占 C1 面顺序权。
4. R-3 三枚＝**C2 侧建议稿面值**＝落笔即 C2 笔；终值候 C1 侧另一笔＝两域各一笔落字即闭（沿 v2 R-3 形制）。
5. 失效发现面＝本件行锚＝HEAD `e804e49` 当轮现跑快照＝C1 侧取用建议以函数名具名为准（沿 DOORLIFT 件口径）。

## 字段四 · 诉求体闭集

### 1. R-2a＝**择枝白纸＝甲枝：排前置拆刀**（挂腿参数化出中间态供体）

**判定＝甲枝**。理由三条（登记级）：

- ①**供物体＝R-2b 闭集形制天然需要中间态**：R-2b 白纸＝「可搬段闭集（签名＋docstring＋零 C2 域 import 直证）＋行为等价测试面全绿回执」——现码机制段对挂腿存在**直呼面**（`_door_patrol` 内 :3459 `_queue_read_refresh(...)`／:3468-3469 `_evict_observe`/`_evict_action`；`_door_close` :3381 与 `_ensure_doors` :3424/:3430 三处 `_QUEUE_READS.pop`）；不拆则「抽取供物体」退化为「整段含观察腿连体搬运」＝零 C2 域 import 直证与行为等价回归两格皆难机械成立。甲枝＝拆刀落 C2 仓、供物体从**已解绑中间态**出＝R-2b 两格直证机械可检。
- ②**乙枝「C1 自行挂腿接线」把解绑复杂度转嫁 C1 面**＝机制段直呼观察腿的语义细节（探活门控挂 refresh、`app["sess"]` 通道复用、单环所有权零新锁律、门亡账亡三挂点）都要 C1 侧逆推重解＝比甲枝（C2 在自己仓内沿本仓守卫册做等价回归）风险高。
- ③甲枝刀体＝**纯机械位移级**（挂点参数注入＝不动语义不动报文）＝沿 P1 §一-2 负清单制判据（blob 对钉＋段锚点 grep 零漂＋报文字节等价回归）＝成本可控，且该拆刀本就是 DOORLIFT 件字段五-C 已立的 K-7 白纸内项＝非新增射程。

**拆刀刀体口径（本席设计权内细裁·供 C1 知悉供物体形制）**：

- 挂点参数注入形制＝机制段（`_probe_tcp`/`_doors_of`/`_door_close`/`_door_open`/`_ensure_doors`/`_door_patrol` 主干）对观察腿的直呼改**经环挂点参数注入**：`_door_patrol` 挂腿面（queue-read refresh 挂点＋`_evict_observe`/`_evict_action` 挂点）与门亡账亡三摘除点（`_QUEUE_READS.pop` :3381/:3424/:3430）经缺省 None 的挂点参数／失效回调注入；缺省态（不注入）＝现行为逐字节不变＝「行为零变」硬验收沿 P3 同款三格合证形制。
- 拆成后机制段对 `_QUEUE_READS`/`_evict_*`/`_queue_read_refresh` **零直呼**＝抽取射程自足闭集；观察腿（TTL 读数＋清退观察）留 C2 消费侧按需重挂。
- 该拆刀＝C2 仓内**另开票**（编号届时顺位自查）＝写面＝`gateway/comfy_gateway.py` 一段＋守卫册＝负清单制沿 P1/P3 先例；测试触碰面登记＝`tests/weight_gauge_guard_selftest.py`（blob `23f6e0572fd8b805ccecb275f48cfd5a57299d61`）与 `tests/weight_evict_full_guard_selftest.py`（blob `eb82048415cc88c6ab866471b136bbbba90ad829`）直接引用 `fg._evict_obs_signature`/`_evict_targets` 等＝拆刀落点须与两册咬合＝届时票内细裁。

**排期建议时点（甲枝）**＝排 **P3/P4 之后**（刀序注记）：触发条件三枚＝①P3 工程腿租约闭＋真机窗闭册；②P4 完工＋真机腿闭册；③C1 施工段确认候 R-2b 到料。理由＝C2 工程席串行闸＝P3/P4 在途，拆刀插队＝挤占现役刀排期；拆刀不阻塞 C1 **起草/转正**（v2 已白纸 C1 起草不等料），只阻塞 C1 **施工开工**＝故排 P3/P4 后不伤 C1 关键路径、又守工程席串行闸。若主理裁为提前，本席无冲突（排刀闸归主理）——供物体形制不变。

### 2. R-2b＝供物体形制确认（先立形制·候拆刀落地交付）

形制不变沿 v2，C2 侧确认四格机械可检：

- ①**签名面**＝可搬段逐枚公开签名（async 性、参面、返回值面）照录；
- ②**docstring 面**＝现码 docstring/注释面逐字随段走（三票演化史注释＝行为样例＝不删不改写——沿 DOORLIFT 字段五-B「重写枝弃」三条理由）；
- ③**零 C2 域 import 直证**＝拆刀后机制段 import 面对现码逐枚枚举比对＝对 C2 私有面（观察腿/env/申报面）零引用直证（grep 具名零命中形制）；
- ④**行为等价测试面全绿回执**＝拆刀落 C2 仓时 J 系判据（双面探针＋负清单 blob 对钉＋报文等价回归）全绿＝回执随供物体同批投递（供物体投递形制＝件内嵌段清单＋锚点 blob，不落第二载体）。

### 3. R-3＝接口面三枚建议稿（C2 侧一笔·面值＝HEAD `e804e49` 现读现钉）

**①门注册形状**：

- 注册源＝profile `doors` 段经 `_doors_of(prof)`（:3352）归一化：逐枚 dict，`vport` 强制 int（不合规行**跳过**不报错），`bind` str 缺省 `"127.0.0.1"`，`upstream` str 缺省 `""`；
- 活册＝`_DOORS = {vport: {"bind","upstream","site","open"}}`（:3088；site＝TCPSite|None，open＝bool），**巡检环独占所有权＝零新锁**；
- 缺省闸＝`_ensure_doors(want=None)`：want 缺省＝编译档案 doors 段（`_doors_of(_PROF)`＝前 F1-C 面逐字节）；want 参入口＝规划驱动集（现由 `_want_door_lines()` :3962 经 `asyncio.to_thread` 离环算得）；
- 门本体＝**监听 socket 本身**（开门＝TCPSite.start，关门＝site.stop；无独立门结构体）；
- 建议＝内核侧接收形制沿用此注册形状＋want 参入口（F1-C 换代缝已在码＝:3403 docstring 白纸）。

**②差分事件语义**：

- 唯一差分＝`_ensure_doors` 三拍（无第二差分无第二门原语）：(a) want 缺位 → `_door_close("profile removed it")`＋册摘＋读数账亡（:3424）；(b) want∩册 `bind`/`upstream` 任一变 → 先关后摘账亡 → 新册始闭（重指定线旧读数亡 :3430）；(c) want 缺册 → `_DOORS[vport]=dict(want, site=None, open=False)`＝**新线始闭**；
- 开门唯一触发＝探活门 `_probe_tcp` 判活 ∧ upstream 非空 → `_door_open`；关门触发＝巡检判上游 down（"upstream down"）／差分移除与换线；bind 冲突＝stay closed、patrol 重试；
- 差分事件排放＝print 行 `door %d open/closed (%s upstream %s)`＝**open 态幂等零行**（重复开关不刷屏＝print-once 族语义）；
- 门亡账亡律＝门闭/重指定/移除 → 该 vport 读数行必亡（三挂点现钉）＝重开门永不骑旧上游读数；
- 门路由中间件段（`door_routing_middleware`/`_door_hit`/`_door_forward`/`_door_ws_bridge`/`_DOOR_NATIVE`）＝门面转发腿＝是否在抽取射程**候 C1 裁**（A 清单在册＝本席不代裁）。

**③TTL 载体**：

- 键＝`GATEWAY_QUEUE_READ_TTL_S` 缺省 3.0（非法值回落 3.0），**内联解析**＝落点具名点名＝`comfy_gateway.py :3108`（M-2 甲案形制真源＝env 优先→缺省，**非** gateway/env.py＝P3 票 §五-4 勘正注在册＝此枚不在 env 降层射程）；
- 载体＝模块级常量 `_QUEUE_READ_TTL_S`（:3116＝起跑一次性**冷读**＝非热读；内核侧若改热读律＝C1 面裁，C2 侧现制只此一面）；
- 读数缓存＝`_QUEUE_READS = {vport: (ts, running, queued)}`（:3117＝巡检环独占）；读超时帽 `_QUEUE_READ_TIMEOUT_S = 1.5`（票内 cap）；
- 新鲜度判据＝`(now - ts) <= _QUEUE_READ_TTL_S`（消费面 :2574 status 行面／:2893 capabilities 行面同款）；不新鲜＝该读数**不带**（缺位不猜，不伪造读数）；
- 刷新失败＝弃权老化（非 200／超时／形状不合＝不刷新任其过期＝零阻塞零上抛）；
- 测试短节律＝同键注入（`"2"`＝facade 族八枚在册册先例）。

三枚落字＝C2 侧一笔已落（本字段）＝候 C1 侧另一笔即闭。

## 字段五 · 钉值取证面（当轮现跑＝HEAD `e804e49e6f3333fe5855b158bc2019378b3ba698`）

- `gateway/comfy_gateway.py`＝**4989 行**／blob `d373146e46c62185a1eed51167712c0308257bd8`（P3 负清单主钉对现面恒等＝gateway 面自 ad52a7d 零位移）；
- 机制段锚点（现跑 grep 具名＝与 DOORLIFT A 清单行锚逐枚吻合）：`_probe_tcp` :2759／`_peer_is_loopback` :2815／`_GUARD_CYCLE_S = 1.0` :3085／`_DOORS` :3088／`_queue_read_ttl_s` :3108／`_QUEUE_READ_TTL_S` :3116／`_QUEUE_READS` :3117／`_QUEUE_READ_TIMEOUT_S` :3118／`_queue_read_refresh` :3206 前位 :3121／`_evict_obs_signature` :3166／`_evict_targets` :3194／`_evict_action` :3206／`_evict_observe` :3255／`_doors_of` :3352／`_door_close` :3367／`_door_open` :3386／`_ensure_doors` :3403／`_door_patrol` :3435／挂环点 `_door_patrol` supervisor 挂接 :4961（`asyncio.ensure_future(_door_patrol(app))`）；
- 挂腿直呼与账亡点现钉＝`_QUEUE_READS.pop` :3381/:3424/:3430／refresh 挂点 :3459／evict 挂点 :3468-3469；
- TTL 消费面＝:2573-2574／:2892-2893；测试引用面＝`weight_gauge_guard_selftest` `23f6e057…`／`weight_evict_full_guard_selftest` `eb820484…`（拆刀咬合面登记）；
- P3 票现面＝`.collab/tickets/TK-UNIGW-20261213-P3-ENV.md` blob `2be9b714ba3af88c8ec9e5a74de6225776eff7c0`／140 行＝`git ls-files -s` 索引值恒等（e804e49 已 tracked 入册）。

## 字段六 · 依据链

契约转正钉 878c3212（§五 K-7 :76 形式意向沿册不重议）→rev-CHECKOUT K-7 登记（:32/:137）→K-5 转正 ACK §三→P1 票 §一-2 负清单制＋§一-1.2 门语义归属钉→DOORLIFT 拆刀料件（A 清单＋K-7 抽取枝口径＋字段五-C 前置拆刀料）→GATEMECH-K7-SUPPLY-v2（R-2a 点名）→本回执（起笔 `e804e49` 现跑）。

## 字段七 · 时点与串行

- R-2a＝已销（甲枝白纸＋排期建议随上）；排刀闸归主理＝触发条件三枚在册（P3 闭＋P4 闭＋C1 候料确认）。
- R-2b＝随前置拆刀票落地同批投递（供物体＋行为等价回执两枚一体）＝投递前 C2 侧仓内收口判据全绿为前置。
- R-3＝C2 笔已落（字段四-3）＝候 C1 笔＝两域各一笔即闭。
- 拆刀另票＝编号届时顺位自查＋租约沿制（写面建议 `gateway/**`＋`tests/**` 目录级两行沿 P1/P3 先例）＝候主理开窗。

## 字段八 · 状态行（append-only）

- 2026-12-14 本件成文＋落盘 outbox＝置「已登记」（归本席窗）＝状态＝**候转递 C1 域**＝「已投递」归主根窗回注。

——arch-unigwp3（C2 架构席·R-2a 销笔＋R-2b 形制确认＋R-3 C2 笔落字·代码域零触·零 commit／零 push）

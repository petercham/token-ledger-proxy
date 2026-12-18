# EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1 · H3 latent 过盘桥前置需求（实例侧表态邀约·outbox 登记面）

- 件号＝EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1（v1）
- 性质＝前置需求交接（H3 ref 多段视频族 latent 缓存收益的唯一前置＝实例侧 LATENT 兼容 H3 latent 桥节点）＋表态请求（可行性/工期读数＋节点名钉）
- 成文席＝C1 架构席（token-ledger-proxy 仓·TK-FEAT-REFLATENT-20261218-1 开票席）｜成文时点＝2026-12-18 GMT+8
- 体例＝八字段沿 EXT-2026-12-* 先例·诉求逐项编号可销

## 字段一 · 编号族

EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1；本链前件＝TK-FEAT-CONDCACHE-20261218-1 收口登记（996f011·§八「载体二实装票＝TK-FEAT-REFLATENT-* 候排」）→ TK-FEAT-REFLATENT-20261218-1 架构席 draft 落盘（票面 `ad8f2623`·三族内化现读坐实）→ 主理票前排裁（569fe1b＝J-1 甲／排程开＝薄刀七件级／「H3 桥前置另出走面交接＝本件候窗」白纸在册）→ QA 票前复核绿（6876f8c·判词 `70052f21`＝红 0 黄 0）。

## 字段二 · 领办域具名

领办域＝实例侧（B 侧：ComfyUI 核心 `comfy_extras/nodes_minimax_h3.py` 所在宿主＋ComfyUI-Spark-H3 定制节点域·经主理人主根窗／用户转递收文）。判定依据＝H3 ref 族（i2v/r2v/mref）的 VAE encode 内化于 `MiniMaxH3ImageToVideo`／`MiniMaxH3ReferenceToVideo`／`MiniMaxH3AddGuide` wrapper 本体＝网关侧（C1）在 ComfyUI 原生节点面上不可表达「摘 encode＋注 LoadLatent」＝解锁动作只在实例侧节点面（13:0x 实例侧自有事项先例＝av 桥即实例侧定制节点 `Save/LoadMiniMaxH3AVLatentCache` 同款结构）。

## 字段三 · 效力域声明五行

1. 本席写权域止于本仓（token-ledger-proxy）。
2. 目标域零写权申明（对实例侧 ComfyUI 宿主／ComfyUI-Spark-H3／ComfyUI-Roundabout 仓一切路径零写＝本件现读＝只读旁路沿册）。
3. 跨面投递归用户／主理人主根窗转递＝本件＝outbox 登记面。
4. 消费判据归实例侧（桥节点的实现形制、载体选择与排期＝贵域设计权；本件只钉契约面值与网关侧装载位）。
5. 失效发现面＝随动账（本件钉值当轮现取·见字段五）。

## 字段四 · 诉求体闭集（S-1..S-4 编号可销）

**S-1＝需求面值**：用户裁定 2026-12-18 11:4x 照誊——「ref 输入多段 image/video 生成多段视频时每次重跑 VAE encode 成 latent 浪费性能」。网关侧载体二（`reflatent_cache`＝按输入面内容指纹寻址·跨请求保温＋容量上界回收·命中＝A 图摘 encode 子树＋直注 `LoadLatent`）已开票排程。但**该裁面值的核心场景＝H3 ref 多段视频族现网零命中面**：起草轮独立重放 28 枚历史快照＋三枚 B 快照点名现读＝H3 i2v/r2v/mref 三枚图内独立 `VAEEncode*` 节点各 0＝encode 内化于 `MiniMaxH3*ToVideo`/`MiniMaxH3AddGuide` wrapper 本体＝网关侧「摘 encode＋注 LoadLatent」在 ComfyUI 原生节点面不可表达＝latent 缓存载体二核心收益场景在 H3 现网族现网零命中。白纸呈报＝非网关侧缺陷、非本面可自闭环节。

**S-2＝前置要求面值（本件主诉求）**：
- **前置本体＝实例侧注册 LATENT 兼容的 H3 latent 过盘桥节点**。网关侧扩展位登记在册白纸＝`split_rules.py:56-62`（现文：「未来实例侧注册 LATENT 兼容的 AV 形桥＝家族表增行＋载荷型声明，闸自动放行（扩展位登记·零新增候裁）」）＝贵域节点落地后**网关侧家族表增行＋载荷型声明即闸自动放行＝网关侧闸零改动**。
- **节点输入输出契约面值**：save 侧＝吃 H3 素材编码产物、按 `filename_prefix` 写盘（网关推定名律 `Latent/facade_lfp_<fp>_enc` 同款可适配）；load 侧＝**读缓存根 latent 文件 → 产 H3 兼容 latent**（输出类型字面须 LATENT 兼容＝网关侧按 `save_payload` 声明对拍放行）；save/load 类面值＋载荷类型字面三键＝家族表增行所需（沿 `CACHE_CLASSES` 现册 img/av 两行形制＝split_rules.py:63-69）。
- **三枚 wrapper 现读照登引用**（B 快照＝Roundabout `workflows.local/`·sha256 当轮现算与母票 gk10 读数件逐字节恒等）：
  - `video_minimax_h3_i2v.json` sha `014c1805124ae22c4eb00c12b95b434b3957a4ac8d2b65ad031b26c4e3551d39`（26 节点·encode 族 0·LoadImage×1 直喂 `MiniMaxH3ImageToVideo`）；
  - `video_minimax_h3_r2v.json` sha `ed2801b98870f0bb76877e2db8673a1dc2fda183b71624fe78db6c5a4aedb95b`（26 节点·encode 族 0·LoadImage×2 直喂 `MiniMaxH3ReferenceToVideo`）；
  - `video_minimax_h3_multiframe_reference.json` sha `b43f0723d91574ed27fa200f429aeace91c101b271d35fa62a79fae6f726e357`（37 节点·encode 族 0·LoadImage×4 喂 `MiniMaxH3AddGuide`×3＋`MiniMaxH3ReferenceToVideo`）。
- **内化位点现读（真源只读旁路＝ComfyUI 核心 `comfy_extras/nodes_minimax_h3.py` 当轮现读）**：`MiniMaxH3ImageToVideo.execute` 内 `vae.encode`（首尾帧 keyframe latent）＝:172；`MiniMaxH3AddGuide.execute` 内 `vae.encode`（guide 图/clip latent）＝:234＋`_encode_ref_audio`（audio VAE）＝:88/:239；`MiniMaxH3ReferenceToVideo.execute` 内 `vae.encode`（ref image :322／ref video :355）＋`_encode_ref_audio`＝:358/:368。现读观察呈报＝三 wrapper 的 latent 输出本体＝`_av_latent` 零值空 AV latent（:92-102），素材 encode 产物实际以 `minimax_keyframes`／`minimax_refs` 载荷**内嵌 conditioning** 随行——故桥语义两型皆可、取舍归贵域：（甲）wrapper 拆出可外寻址的素材 latent 段（图面出现独立编码节点）；（乙）仿 `Save/LoadMiniMaxH3AVLatentCache`（实例侧 `ComfyUI-Spark-H3/comfyui_nodes.py:1539/:1580` 在册先例）立 H3 素材 latent 盘桥对（save 吃素材编码产物落盘／load 读盘产 H3 兼容载荷）。**本件不代设计**＝只钉「闸自动放行所需三键＝save 类面值／load 类面值／save_payload 类型字面」与 load 侧「读缓存根 latent 文件→产 H3 兼容 latent」契约面。
- 附带如实呈＝网关侧现册 `CACHE_CLASSES["img"]`＝`SaveLatent/LoadLatent`（LATENT 原生型）对 H3 素材 latent **不适用**（NestedTensor 双流＋条件内嵌语义＝原生 `SaveLatent` 吃不了）＝这正是需要专属桥的原因。

**S-3＝网关侧已就位面**（前置落地即接得住的在册面）：
- 载体二内核腿已排程开工（TK-FEAT-REFLATENT-20261218-1＝票前排裁绿＝排程开＝薄刀七件级＝`reflatent_*` 开关/容量/水位/索引/回收/lookup/store 全腿＋`latent_fingerprint`/`latent_segment_info` 纯函数腿＝沿载体一 CONDCACHE 先例逐字）；
- 落盘形制＝缓存根 `GATEWAY_WORK/cache/reflatent_cache/`（索引 `index.json`＋保温 latent 落盘件＝单一真相源·容量/TTL/条目数/水位四界回收·素材上界 2 GiB＝内核规格件 §10）；
- 开关出厂 `reflatent_cache {"value": false}`＝缺省零流量＝单点开/单点关（申报件热随 ≤5s 非重启）；
- 现册可命中＝2 枚（SeedVR2 图/视频族）＝载体二先装有值；**前置落地后 H3 族命中面扩＝两案候对面读数再裁＝（a）另开薄刀（家族表增行＋H3 段接线）或（b）本票 rev 增补**——网关侧无其他前置欠账（扩展位已在＝增行零闸改动）。

**S-4＝表态请求**（可销项）：
1. 可行性读数＝甲型（wrapper 拆分外寻址）／乙型（专属盘桥对）哪型可落、有无隐藏不可行面；
2. 工期读数＝贵域排该节点的时点意向；
3. 节点名钉＝save/load 类面值字面＋save_payload 类型字面（三键＝网关侧家族表增行所需·钉到即可预登记）；
4. 若已实现或有既有候选＝请回传节点申报面现读件（类面值＋输入输出类型＋落盘路径根）。
本席不写对面仓＝本件＝outbox 登记面＝投递归用户/对面会话取用＝贵域表态经回执沿主根窗回传即销。

## 字段五 · 钉值取证面（本席当轮现取）

- 本仓 HEAD＝`6876f8c`（QA 票前复核笔在岗）；
- `gateway/plugins/comfy_split/split_rules.py` blob `fb2a150d`（:56-62 扩展位现文＋:63-69 `CACHE_CLASSES` 现册两枚 av/img 现读）；
- `gateway/plugins/comfy_split/comfy_gateway.py` blob `d4536c4d`（载体一 `_condcache_*` 全腿在岗＝载体二体例沿此）；
- 内核规格件 `data-defs/cond-cache-kernel-spec.md` blob `19bc5a5a`（§10 载体二接口位＝`CONDCACHE_MEDIA_MAX_B`=2 GiB／过盘桥候选「开工轮现读不自拍」）；
- 三枚 B 快照＝Roundabout `workflows.local/video_minimax_h3_{i2v,r2v,multiframe_reference}.json` sha256 当轮现算＝`014c1805…`／`ed2801b9…`／`b43f0723…`（与母票 gk10 读数件 `.scratch/TK-FEAT-CONDCACHE-20261218-1/gk10-bsnapshot-i2v-r2v-mref.json` 引用逐字节恒等）；
- ComfyUI 核心 `custom_nodes/../../comfy_extras/nodes_minimax_h3.py` 当轮现读＝749 行·sha256 前缀 `f2b5111d2c59f3f5`（真源只读旁路＝本席零写）；
- 实例侧先例＝`ComfyUI-Spark-H3/comfyui_nodes.py:1539`（`SaveMiniMaxH3AVLatentCache`）/:1580（`LoadMiniMaxH3AVLatentCache`）＝同构结构可行性直证（只读引用·不重钉细节）。

## 字段六 · 依据链

用户裁定 2026-12-18 11:4x（需求面值真源）→ REFLATENT 票 §① 关键现读四（三族内化白纸＝「转前置另案登记＝不入本票写权域」）→ 票 §④ 边界约束「H3 族零收益白纸」→ 主理票前排裁 569fe1b（「H3 桥前置另出走面交接＝EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1 随窗出」＝本件即该笔兑现）→ split_rules.py:56-62 扩展位登记（TK-D-20261201-5 注释勘正在册）→ 13:09/13:0x 实例侧自有事项先例 → av 桥实例侧定制节点先例（同款结构已在册运行）。

## 字段七 · 时点与串行

- 贵域排期自主；本面联动＝REFLATENT 本体（SeedVR2 两枚＋内核腿）不等本前置＝现约并行开工；前置落地后 H3 命中面扩＝另薄刀或本票 rev 增补两案候读数再裁。
- 网关在途票对位＝REFLATENT 写域不含家族表增行（现约内零触 `CACHE_CLASSES`）＝本件与在途票零互斥；H3 旧账三段腿＝禁动面沿册＝本需求不触。
- 现网 H3 出片链零扰动＝开关出厂 false＝前置未落地期间现状字节不变。

## 字段八 · 状态行（append-only）

- 2026-12-18 成文投递＝S-1..S-4 待销（S-4 表态请求＝对面读数回传即销）。

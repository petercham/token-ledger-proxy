# TK-FEAT-REFLATENT-20261218-1 · 功能票：参考素材输入面 VAE-encode latent 跨请求保温（载体二 reflatent_cache＝跨会话输入 hash 缓存命中机制第二载体实装）

状态：**draft**（开票轮＝只写票面＝不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-FEAT-REFLATENT-20261218-1`
- 票型：功能（FEAT·单刀·新功能默认零流量）＝载体二实装票（母票 rev-2 裁定 B 白纸「代码实装归后续载体二实装票」＝本票即该票）
- 起草席位／修票权席位：架构席（arch-reflatent＝CONDCACHE 票链同机制上下文开票实例·零施工）
- 开端读数：ANCHOR＝`996f011`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-18 收口笔〔CONDCACHE收口〕在岗＝母票完结态直证）
- 需求面值真源＝**用户裁定 2026-12-18 11:4x**（主理转达·照誊见 §①，本席不另创方向）
- 前置票＝`TK-FEAT-CONDCACHE-20261218-1`（**released·收口登记八节在册** `.collab/audits/收口登记-TK-FEAT-CONDCACHE-20261218.md`＝§八「载体二实装票＝TK-FEAT-REFLATENT-*＝候排」＋开工前置「内核规格件」已落链）；`TK-DEF-CONDENSEG-20261218-1`（closed）
- 现册面值（起草轮现读在场）：
  - 内核规格件现值＝`data-defs/cond-cache-kernel-spec.md`（git blob `19bc5a5a`·sha256 `76efb63b…265cbd` 现算）＝**§10 载体二接口位在册**（FV 行制／`CONDCACHE_MEDIA_MAX_B`＝2 GiB／过盘桥候选「开工轮现读不自拍」／验收两态预留）；§12 附挂节名册已预宣 `reflatent_cache {"value": false}`／`reflatent_cache_cap {"value": 0}`；
  - 内核已实装面＝`split_rules.py`（blob `fb2a150d`：`cond_fingerprint` 具名纯函数＋`_condcache_file_digest` 素材摘要腿＋`CONDCACHE_FILE_REF_CLASSES`/`CONDCACHE_MEDIA_SUFFIXES` 适配层名册）＋`comfy_gateway.py`（blob `d4536c4d`：`cond_cache_switch_face`/`cond_cache_cap_face`/`cond_cache_disk_free`/`cond_cache_effective_cap`/`_condcache_index_load`/`_condcache_index_save`/`_condcache_sweep_locked`/`cond_cache_lookup`/`cond_cache_store`/`_condcache_presweep_presubmit`＝开关/容量/水位/索引/回收/预清理全腿·载体一实例）；
  - 申报面现值＝`plugin_declaration.json`（blob `0d2000b7`＝`cond_cache`/`cond_cache_cap` 两节在岗·`reflatent_*` **ABSENT 零预装**直证）＋`plugin_declaration.py`（blob `23a97c6a`＝`DECLARATION_ATTACHMENTS` 九枚闭集在册＝载体二扩两枚归本票）；
  - 两腿执行面＝`run_generic_ab`（两腿 A/B＝**载体二主战场**：A＝采样器＋全祖先含 encode 子树每次重跑）／`run_generic_tsplit`（三段 T/D/B＝载体一战场·rev-CONDCACHE 三叉在岗）——分派点 :1720-1721（cond 在位→tsplit，否则→ab）；img 桥＝`CACHE_CLASSES["img"]` SaveLatent/LoadLatent（split_rules.py:67 现读在册）＋A 桥推定名律 `Latent/facade_<tag>_ab`＋`_ab_save_face` FileLocator 直读先例＋D-2.3 落盘搬 input 根（LoadLatent enum＝input 根一层）先例；
  - **过盘桥扩展位白纸**＝split_rules.py:56-62 注释在册：「未来实例侧注册 LATENT 兼容的 AV 形桥＝家族表增行＋载荷型声明，闸自动放行（扩展位登记·零新增候裁）」＝H3 族 latent 桥前置的在册登记面（见 §① 关键现读）；
  - 观察项 O-2（母票收口登记 §七）＝真实 API upload 键形制 LoadImage→fp None 假阴＝降级安全面成立（28 枚历史快照全单键形制＋网关零注入）＝候名 `REFPARSE-CONDCACHE-1`「可并载体二票」＝本票处置见裁定三；
  - parity 册现钉＝P1 四钉＝载体一收口滚后现值（`fb2a150d`/`d4536c4d`/`23a97c6a`/`0d2000b7`）＝本票开工轮按「先落者为准后滚者为准」现值现算沿历票口径。
- 候裁点：**一枚** J-1（视频逐帧解码腿载体＝甲/乙/丙·见候裁单列·呈裁不自拍）。
- 止痛归因声明：不适用（效率面新增＝载体二保温，非缺陷兜底；载体一既有臂与两腿兜底语义零动）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝指纹计算＝网关进程内具名纯函数（encode 段 closure 面值＋素材字节/逐帧摘要）；索引读写＝网关进程内 `GATEWAY_WORK/cache/reflatent_cache/index.json` 单文件（tmp＋os.replace＋专属锁＝载体一体例逐字复用）——全在仓内执行面，无平台外 harness；
  ② 状态持有问＝**复用/扩展现有 cond_cache 索引体例＝如实申明「体例共用、函数实例分立」**（裁定一）＝新盘上状态面一块＝`cache/reflatent_cache/`（索引＋保温 latent 落盘件）居 `.work/` gitignore 观测域＝单一真相源＝缓存根（J-2 甲案同制）；载体一缓存根 `cache/cond_cache/` 零共目录零共锁零共索引；
  ③ 失效归属问＝全部 producer 自产可自修：指纹输入面变（素材字节/任一帧/encode 参数任一字节变）＝自动 miss 重算覆写；保温件被手删＝isfile 点验判缺重演；容量/TTL/水位＝回收腿自产（内核四界沿册）——与母票三答③同构。
- 三域归属：仓机制层。
- 威胁实例背书：不适用。
- 产品闸状态：用户裁定面值即产品闸在场（11:4x 裁＝需求本体照誊 §①）；零对外报文新增＝零对外词汇新增＝前端三闸输入声明＝不适用。
- 产品符合性确认：验收格全机械可判（提交图内 encode 类节点零在场＝G-L2）；关键例子＝同素材二投＝第二次提交 A 图无 encode 类节点＋LoadLatent 注入在位；素材一改（哪怕一帧）＝必 miss。
- 灰度判据（**具名声明必填**）：新腿流量开关＝申报面附挂节 `reflatent_cache.value` 布尔（载体二总闸·出厂落值 **false＝缺省零流量**）＋容量 `reflatent_cache_cap.value` 非负整数（出厂 0＝自动派生态）＝两节各立＝**单点开/单点关**（母票 rev-2/规格件 §12 预宣兑现＝J-1 甲案先例同制＝非候裁）；开＝人工改申报件热随 ≤5s（mtime 守卫装载腿沿 `_split_switch_face` 先例）＝无百分比载体（本仓无流量切分机制＝白纸沿册）；判据机械面＝G-L7（开关 false＝现路字节恒等）＋G-L2/G-L3（开关 true＝命中/未命中行为格）。开关面值两态之外无第三读数（非布尔＝装载腿缺省 False＋一行归因＝禁真值性猜值沿册）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋母票在册件＋内核规格件）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE）。

## ① 目标（需求面值全誊·用户裁定 2026-12-18 11:4x 照誊）

「ref 输入多段 image/video 生成多段视频时每次重跑 VAE encode 成 latent 浪费性能」＝把「参考素材→VAE encode→latent」这段**确定性编码段产物**从「每发随 A 腿重跑」改「按输入面内容指纹寻址·跨请求保温＋容量上界回收」，命中＝A 图摘 encode 子树、直注 LoadLatent（内核 §10 命中语义＝跳过 VAE encode 子树直注 latent load 注入面）。

现态对照（起草轮现读）：两腿 `run_generic_ab` A 图＝`apply_a`＝采样器＋全祖先（素材加载/预处理/VAEEncode 全含）每次全量提交 DiT 宿主＝encode 段每发重跑；三段 `run_generic_tsplit` 的 D 图叠 `apply_a` 同理。载体一（TE 段）已在 tsplit T 腿闭环＝本票＝同机制对 latent 输入面实例化。

### 适用面闭集（含关键开工轮现读复核·白纸为格·如实呈不自掩）

**关键现读义务兑现＝过盘桥候选名册＋三族内化复核（起草轮独立重放·不复用回执读数）**：

1. 28 枚历史快照（`.scratch/BREGSYNC-1217/facade-history-probe.json`）独立现读：**独立 `VAEEncode*` 节点在位＝4 枚**——`8c8e0d95`（Flux2 参考注入·4 枚 VAEEncode·输出喂 ReferenceLatent **不在切点 latent 链**＝面外）／`447c1349`（SeedVR2 图·VAEEncodeTiled→KSampler latent_image＝**可命中**）／`0eed2cb8`（SeedVR2·LoadVideo→VAEEncodeTiled→latent_image＝**可命中·视频面**）／`463c2038`（ACE 音频·VAEEncodeAudio＝cond=None 族 CONDENSEG 天然面外＋音频 latent 面本票白纸面外）；＝**收窄后真实可命中＝2 枚**；
2. 母票 G-K10 读数对位（O-4 口径注记在册）：gk10 读数件「encode 段在位 8 枚」＝字面 4＋**wrapper 4**（`MiniMaxH3ImageToVideo` 枚入 encode_family_nodes 字段＝该字段名实含 wrapper）；
3. **B 快照 i2v/r2v/mref 三枚点名独立复核＝三枚图内独立 `VAEEncode*` 节点各 0**（sha 对拍恒等：i2v `014c1805…`/r2v `ed2801b9…`/mref `b43f0723…`＝与母票 gk10 读数件三枚 sha256 逐字节一致）＝**encode 内化于 `MiniMaxH3ImageToVideo`／`MiniMaxH3ReferenceToVideo`／`MiniMaxH3AddGuide`×3 wrapper 坐实**（mref 枚＝1 wrapper＋3 AddGuide；素材面 LoadImage i2v 1／r2v 2／mref 4）；三枚 h3 锚点全在（i2v 锚点 92/125 在、r2v/mref 92/125/136/138 全在＝走 H3 旧账三段腿 `_run_h3_three_leg`＝**该腿＝禁动面沿册**）；
4. **结论（白纸登记）**：用户裁面值「ref 输入多段 image/video 生成多段视频」的**主现网族＝H3 i2v/r2v/mref＝三族均 wrapper 内化＝encode 子树不可外摘＝ComfyUI 原生节点面「摘 encode＋注 LoadLatent」不可表达＝载体二在 H3 现网族零命中面**。该收益若要成立＝前置＝实例侧注册 LATENT 兼容的 H3 latent 过盘桥节点（split_rules.py:56-62 扩展位登记在册＝家族表增行闸自动放行）＝**实例侧自有事项（13:0x 先例域）＝转前置另案登记＝不入本票写权域**（先例＝av 桥即实例侧定制节点 `Save/LoadMiniMaxH3AVLatentCache` 同款结构）；
5. 本票适用面闭集＝走 `run_generic_ab` 两腿且切点 `latent_image` 入边源类 ∈ `{"VAEEncode","VAEEncodeTiled"}` 的配方（现读可命中 2 枚＝SeedVR2 族）；面外白纸＝H3 旧账三段腿（wrapper 内化＋禁动面）／tsplit 三段配方（现读 cond 与 encode 共存枚数＝**0**＝两态共存面零现网实证＝YAGNI 面外＝再现另薄票）／`VAEEncodeAudio` 音频面／ReferenceLatent 注入型 encode（非切点 latent 链）／cond=None 族零扰动（指纹零触 cond 判定面）。

**开/缓开判断（本席呈报·排程归主理）**：票面规格/验收全机械可装＝**可开**；但用户裁面核心场景（H3 ref 多段视频）收益不在本票面＝若主理判需求面值＝H3 族，建议**缓开实体刀、先另案办实例侧 H3 latent 桥前置**；若判通用 encode 族（SeedVR2 图/视频修复链）＋未来非 H3 视频族值得先装＝本票照开（薄刀＝写域七件级）。候选段在位枚数照登＝字面 4／收窄可命中 2／wrapper 4／无段 20＝非近零但窄。

## 裁定段（开票席落值·四枚·J-1 除外呈裁）

### 裁定一＝内核共用＝规格层共用＋代码载体分立实例（不回填重构载体一腿）

- 取舍＝载体二**新立具名分立实例腿**：`reflatent_switch_face`／`reflatent_cap_face`／`reflatent_disk_free`／`reflatent_effective_cap`／`_reflatent_index_load`/`_save`／`_reflatent_sweep_locked`／`reflatent_cache_lookup`／`reflatent_cache_store`（comfy_gateway.py 随件＝P0 目录闭集零扩）＋常量册 `REFLATENT_TTL_S=259200`／`REFLATENT_MAX_ENTRIES=64`／`REFLATENT_MAX_TOTAL_B=8589934592`（派生公式静态护城河项同制）／`REFLATENT_SAFETY_PAD_B=4294967296`／`REFLATENT_VERSION=1`／`REFLATENT_MEDIA_MAX_B=2147483648`（2 GiB 素材上界＝规格件 §10 面值＝具名沿载体二前缀落码＋注释指规格件 §10 真源；规格件 §10 现文名 `CONDCACHE_MEDIA_MAX_B` 属载体实例面命名漂移＝本票按载体二实例名落码＝规格件勘正候修票另笔呈报＝不私改 data-defs 落位件）＋缓存根 `GATEWAY_WORK/cache/reflatent_cache/`＋专属锁（三锁各族独立零共锁沿册律）。
- 理由＝①「载体一既有臂零回改」＝本票禁动面白纸（G-L6 哈希恒等）＝回填参数化共用必触 cond 腿函数体＝破坏载体一验收钉；②内核共用真义＝规格件 Part A 四要素＋索引 schema 共用（`{"__v__":N, entries:{fp:{keys,bytes,ts,sig}}}` 逐字同 schema）＝rev-1 已定「内核＝规格复用非单例复用」；③开关/水位/回收各立＝母票 rev-2「单点开/单点关」白纸兑现＝分账各判（水位界按各自缓存根读数）。

### 裁定二＝指纹腿＝新具名纯函数 `latent_fingerprint`＋`latent_segment_info`（不复用 cond_fingerprint 本体·复用素材摘要腿调用）

- `latent_segment_info(g, sampler)`（split_rules.py 随件·具名纯函数·零 mutation·旁路＝**配方零新增字段＝fp/段描述不入配方**沿载体一口径）：切点采样器 `latent_image` 入边源节点类 ∈ `LATENT_ENCODE_CLASSES = {"VAEEncode", "VAEEncodeTiled"}`（适配层名册·面值闭集）＝段在位→返回 `{"encode": nid, "closure": ancestors(encode)∪{encode}, "consumers": consumers_of(encode)（全消费者重接面）}`；缺位/源类表外（含 wrapper 内化 H3 族、ReferenceLatent 注入型、Empty* 型）＝None＝面外（缺位不猜＝只紧不松）；多消费者不限（SeedVR2 双消费者直证：encode→KSampler latent_image＋SeedVR2Conditioning vae_conditioning＝重接腿按 consumers 全量）。
- `latent_fingerprint(g, lseg)`（具名纯函数）：输入三要素按内核 §2 载体二实例化——**要素①素材摘要**＝图片/音频＝`"F|<原面值>|<sha256全量hex>|<字节数>"`（**复用 `_condcache_file_digest` 调用＝其函数体零改**）；**视频＝逐帧解码字节摘要**＝行形制 `"FV|<原面值>|<帧数>|<帧宽>x<帧高>|<fps 面值>|<mode>|<逐帧sha256序串联hex>"`（规格件 §10 逐字；缺省 mode＝全帧＝保守解；`REFLATENT_MEDIA_MAX_B` 超限/解码失败＝fp None＝只紧不松；全帧解码耗时如实登记＝网关前置纯函数进程内成本 ≤ 重跑 encode 面＝登记不辩；解码腿载体＝**候裁 J-1**）；**要素③＝VAE loader 类面值（vae_name/ckpt_name 枚名沿 cond 面口径）＋encode 节点全部非连线入参面值行**（closure 内逐节点逐键 `"V|nid|key|<json.dumps>"`）＋结构半面行 `"S|nid|class_type|<edges>"`（限 closure 内）；指纹值＝`sha256(全行 sorted 换行连接)[:24]`；口径独立律沿册（与 structure_signature 互不复用＝G-L1 L-g 自钉）。
- 素材引用类名册（载体二适配层名册·split_rules.py 随件常量）＝`REFLATENT_FILE_KEY_FACES = {"LoadImage": "image", "LoadImageMask": "image", "LoadAudio": "audio", "LoadVideo": "file"}`（**具名键族＝文件名键点名读取**＝upload/其余键按普通面值入 V 行不入摘要＝**O-2 假阴在载体二面闭合**；表外未知类面值以素材扩展名结尾＝fp None 防漂移腿沿册（复用 `CONDCACHE_MEDIA_SUFFIXES` 调用＝常量零改）＋视频扩展名族 `.mp4/.mov/.webm/.mkv/.avi` 并入防漂移判据＝新常量 `REFLATENT_MEDIA_SUFFIXES` 或并入调用——落码细节归施工窗，判据面白纸）。
- `cond_fingerprint` 本体零改（G-L6 恒等钉）。

### 裁定三＝O-2 处置＝载体二面新腿闭合＋载体一面白纸承接母票转登（不触 cond 腿）

- 母票收口 §七 O-2「可并载体二票」的两可选＝本票选**「白纸承接母票转登」＋载体二自身面先装具名键族解析**（裁定二 `REFLATENT_FILE_KEY_FACES`）：carrier-two 指纹腿对 upload 键形制 LoadImage＝fp 有效非 None（G-L8 直证）；carrier-one `cond_fingerprint` 的 O-2 假阴面**本票零改**＝理由＝G-L6「cond 三腿函数体恒等＝载体一零扰动」验收硬格与「改 cond_fingerprint 本体」互斥＝改之＝载体一收口钉全滚＝违背「载体一既有臂零回改」；O-2 现网无触发证据（28 枚全单键形制＋网关零注入＝降级安全）＝候名 `REFPARSE-CONDCACHE-1` 薄票另案在岗＝**白纸承接＝非遗漏＝如实登记**。
- G-L8 格面＝载体二腿 upload 形制夹具直证＋carrier-one 现态假阴如实注（两态分明）。

### 裁定四＝命中/未命中行为面＝两腿 A 图叠「latent 桥」旁路＝tsplit 与 av/h3 全零触

- **开关开＋段在位＋fp 在位**时（仅 `run_generic_ab` 的 A 腿）：
  **命中路**＝A 图摘 encode 子树（carve＝closure 减共享＝closure 外有消费者的装载类双留沿 cond 面 carve 先例）＋注入 `LoadLatent`（id `"9012"`）按 consumers 重接全部原 encode 消费者；保温件从缓存根复制至 **input 根 flat**（LoadLatent enum 落点＝D-2.3 先例）＝当发瞬时件·当发收口删（J-2 甲案同制）；复制失败＝判缺降级＝具名删已复制件→现路照常（只紧不松）。encode 子树**整段零提交**＝机械判点＝提交图（`_submit` 桩捕获 A 图）内 `LATENT_ENCODE_CLASSES` 类节点零在场＋9012 在场（G-L2）；
  **未命中路（fp 在位）**＝现路 A 图**叠一枚 SaveLatent 注入**（id `"9011"` 吃 `[encode_nid, 0]`＋`filename_prefix = "Latent/facade_lfp_<fp>_enc"`＝推定名律）＋提交前预清理腿（**复用 `_condcache_presweep_presubmit` 调用＝体零改**＝消指纹名复用×counter 自增）；A `_wait` 后 `_ab_save_face` 同款 FileLocator 直读（具名 save_id 9011＝禁扫盘）→搬缓存根 `facade_lfp_<fp>_enc.latent`（单一真相源）→`reflatent_cache_store`（含水位前置拒存降级＝缓存根零残留＋一行具名归因 `reflatent refuse-store @fp=…`＋任务面零扰动沿 G-K9 形制）；output 落盘点当发收口删、缓存根保温不清；
  **开关 False／段不可识别／fp None**＝现路字节级现状（G-L7＋G-L5 零扰动）。
- 提交点＝A 腿 latent 落缓存根时点＝A 后续成败不清缓存（「已做的不该丢」内核 §4 沿册）；A submit 异常分支＝只清 output 落盘件＋input 瞬时件不清保温件（载体一裁定三同语义随动）。
- **禁动白纸**：`run_generic_tsplit` 本体（现读共存面 0 枚＝面外）／`_ab_bridge_paths`／`_run_h3_three_leg`／h3 T 段命名区段／cond 三腿＋全部 `_condcache_*` 腿（调用复用＝体恒等）／av 桥号面（DiT 结果缓存语义拒绝＝内核 §2.4 沿册）／cond 判定族（cond_split_info/cond_stale/apply_cond_*）／`structure_signature`。

## ② 规格（声明闭集＝本票唯一可写面·写域七件级）

1. `gateway/plugins/comfy_split/split_rules.py`（blob 现钉 `fb2a150d`＝ANCHOR 现算）
   - 新增 `LATENT_ENCODE_CLASSES`／`REFLATENT_FILE_KEY_FACES`（具名键族名册）／`latent_segment_info`／`latent_fingerprint`（含 FV 逐帧摘要腿按 J-1 裁定载体）＋防漂移扩展名随件；
   - 既有全部函数（含 cond 族六腿＋`_condcache_file_digest`＋`structure_signature`＋`derive`/`resolve_recipe`）**本体零改**（本票＝旁路纯函数＝配方面零扰动）；P0 目录闭集零扩。
2. `gateway/plugins/comfy_split/comfy_gateway.py`（blob 现钉 `d4536c4d`）
   - 新增载体二常量册＋缓存根＋专属锁＋`reflatent_switch_face`/`reflatent_cap_face`/`reflatent_disk_free`/`reflatent_effective_cap`/`_reflatent_index_load`/`_reflatent_index_save`/`_reflatent_sweep_locked`/`reflatent_cache_lookup`/`reflatent_cache_store`（裁定一形制＝沿载体一先例逐字＝mtime 守卫/last-good/print-once/原子写/四界回收/前置拒存）；
   - `run_generic_ab` 内三处分叉＝A 提交前（开关开＋段在位＋fp 在位→lookup：命中＝摘子树＋LoadLatent 注入＋复制瞬时件；未命中＝SaveLatent 叠注＋预清理）／A `_wait` 后搬运段（命中零执行；未命中 FileLocator 直读→搬缓存根→store）／收口清理腿（清 output 落盘件＋input 瞬时件、保温不清）；
   - 开关缺省 False＝上述全部旁路＝现路字节恒等；
   - 禁改函数体白纸＝`run_generic_tsplit`/`_ab_bridge_paths`/`_ab_save_face`/`_run_h3_three_leg`/`cond_cache_*` 全腿/`_condcache_*` 全腿（G-L6 哈希恒等钉）。
3. `gateway/plugins/comfy_split/plugin_declaration.py`（blob 现钉 `23a97c6a`）＝`DECLARATION_ATTACHMENTS` 扩两枚（`reflatent_cache`/`reflatent_cache_cap`）＋形状闸两枚（value 应布尔／应非负整数 bool 拒＝沿 split_switch/cond_cache 逐字同制）。
4. `gateway/plugins/comfy_split/plugin_declaration.json`（blob 现钉 `0d2000b7`＝LF 态·raw CRLF f95f721d 双态并收沿 parity 先例）＝新增 `"reflatent_cache": {"value": false}`＋`"reflatent_cache_cap": {"value": 0}` 两节（其余节字节零动）。
5. `tests/selftest_termdom_rename.py`（blob 现钉 `cceb1d55`）＝只增不减新臂（L 系指纹格／M 系行为格／N 系回收水位格＝见 §③ 各 G 格夹具定义；monkeypatch `cg._submit`/`cg._wait`/`_ab_leg_b`/`reflatent_disk_free`＋四界常量垫点＝P3 夹具先例）；既有臂（含 F/K/R/G-K 系）零回改。
6. `tests/selftest_comfy_split_parity.py`（blob 现钉 `4d53a67e`）＝P1 四钉随修滚更（开工轮现值现算沿「先落者为准后滚者为准」）＋册头随登一行；P0 计数 16 不变（零新文件）。
7. `.collab/returns/engineer/`（施工回执落位）＋夹具读数件 `.scratch/TK-FEAT-REFLATENT-20261218-1/`。

**禁动面（零触碰清单）**：载体一全部既有臂（cond 三腿＋`_condcache_*`＋`cond_fingerprint`＋`CONDCACHE_*` 常量册＝哈希恒等反验＝O-2 面零改白纸承接）；`run_generic_tsplit` 本体＋h3 旧账全腿（`_run_h3_three_leg`/T 段命名区段）；av 桥号面（`_ab_bridge_paths` av 分支＋save 注入）；passthrough 判定闸；`plugin_declaration.json` 其余节字节零动；`registry_face.py`；`gateway_weights.yaml`/`gateway_tiers.yaml`/`gateway_safety_lines.yaml`；配方缓存盘 `split_recipes/**` 零手工触；**B 快照图零触**（RoundAbout `workflows*.json`/`workflows.local/**` 真源只读白纸沿册＝本票现读＝只读旁路）；`models.local.yaml`/真表 `models.yaml` 零触；**实例进程零触**（开关翻转＝文件面改＝热随非重启）；ComfyUI 核心（SaveLatent/LoadLatent 落盘加载律只作判据参照零回填）；`data/**`；`monitor/**`；`gateway/collector_proxy.py`；`keyauth.py`；`config.json`；`docs/**`；链上史件零回改、账本零手写。

## ③ 验收标准（全部机械可判·QA 独立跑·G-L 系）

- **G-L1 指纹纯函数格**：termdom 整册 exit 0＝既有臂零回改＋新 L 系全绿：L-a 同图双算 fp 字面等；L-b 素材文件改一字节→fp 变；L-c `vae_name` 改一字→fp 变；L-d encode 非连线入参（如 tiled 参数）变→fp 变；L-e 未知类素材引扩展名→fp None；L-f 素材缺位→fp None；L-g 仅 widget 值不同＝structure_signature 恒等而 fp 不等（口径独立自钉）；L-h FV 逐帧格＝GIF 改一帧→fp 变＋帧数/宽高/fps 面值入行直证＋采样帧模式不入缺省；L-i 段识别格＝四型各判（切点 latent_image←encode 类＝段在位／←Empty 类＝None／wrapper 型＝None／ReferenceLatent 注入型＝None）。
- **G-L2 命中＝VAE encode 腿零提交（主机械判点·沿 G-K2 形制）**：夹具面同素材二投＝第一次 A 提交图含 encode 节点＋save 9011 注入＋索引一行＋缓存根一枚保温件；第二次 A 提交图内 `LATENT_ENCODE_CLASSES` 类节点**零在场**＋9012 LoadLatent 在场＋input 根瞬时件名＝第一次保温件名字面等＋收口后 input 瞬时件删尽＋缓存根保温在位。
- **G-L3 一帧改必 miss**：素材一改（视频夹具改一帧／图片夹具改一字节）三投＝第三次 A 提交图 encode 节点复现（必 miss＝字节摘要闭合直证）。
- **G-L4 载体一十格零回归点名**：termdom 册 **F-a…F-h／K-a/K-b/K-c 系／R-a…R-f／T12a-e／T11 系逐名在场读数绿**（载体一 G-K1~K10 承载臂零回改直证）；`run_generic_tsplit` 在册行为臂零新增红。
- **G-L5 28 枚重放零扰动格**：`.scratch/BREGSYNC-1217/facade-history-probe.json` 只读重放：derive/cond_split_info 读数与 CONDCACHE 收口基线（`gk5-final-replay-with-fp.json`／`gk10-latent-face-readonly-probe.json`）**逐字节一致**＋latent 段识别读数逐枚照登＝**独立 encode 节点在位 4 枚／收窄可命中 2 枚（447c1349/0eed2cb8）／wrapper 内化 4 枚／无 encode 20 枚**各归因照登（本票新读数件 vs 母票读数件对拍＝识别面一致＝零扰动）；26 枚零新增红口径沿 G-K5。
- **G-L6 零触碰与随滚格**：文本哈希恒等点名钉（tests 文本腿＝termdom T-9f src 读腿形制＝ANCHOR 起草轮现算值入册）＝`cond_fingerprint=d4d4b9cb`／`cond_cache_lookup=7f744f5e`／`cond_cache_store=1ae6ca4c`（**cond 三腿函数体恒等＝载体一零扰动**）＋`_condcache_index_load=c30224d8`/`_save=c2631eae`/`_sweep_locked=75fa9beb`/`switch=634395cb`/`cap=aca1d512`/`disk_free=d145144a`/`effective_cap=d78c5708`/`presweep=2ed61b6b`/`_condcache_file_digest=c07037f1`（调用复用＝体恒等）＋`_ab_bridge_paths=1099936c`/`_run_h3_three_leg=ab56ef68`/`run_generic_tsplit=795897de`（h3/av/tsplit 零触）；`git diff --name-only <本票ANCHOR>..HEAD` ⊆ §② 写域；parity 整册绿（P1 四钉滚更＋P0 计数 16 不变）；现册点名 selftest 族不新增红。
- **G-L7 开关缺省零流量格**：json 出厂面值 `"reflatent_cache": {"value": false}` 入链钉＋夹具面＝开关 False 时 `run_generic_ab` A 提交图与现路字节恒等（零 9011/9012 注入）＋缓存根零触（缺场面装载腿答 False 零写申报沿 K-c0/c1 形制）。
- **G-L8 O-2 具名键族格**：夹具面 upload 键形制 LoadImage（`image`＋`upload` 两键）→`latent_fingerprint` 按 `REFLATENT_FILE_KEY_FACES` 点名 `image` 键＝**fp 有效非 None**（载体二面假阴闭合直证）＋`cond_fingerprint` 现态假阴如实注在册（白纸承接＝载体一零改零回归＝O-2 候名薄票转登不撤）。
- **G-L9 回收与水位格（沿 G-K9 形制）**：夹具面 monkeypatch `reflatent_disk_free`＋四界常量垫点；场景一＝水位不足→LRU 驱逐→复读后存下；场景二＝仍不足→拒存＝归因日志行字面在位＋该发现路照常＋任务 success 并存＋缓存面零增长；场景三＝读数 None→该发不可缓存；R 系四界自钉＋索引具名点删反验（禁扫盘三族零新面沿册）。
- 夹具读数件随回执落 `.scratch/TK-FEAT-REFLATENT-20261218-1/`。

## ④ 边界约束

- **话术红线（三条）**：①禁「省重编 VAE」**跨票**话术——该收益只允许在本票（载体二）自身兑现面宣称＝载体一收口话术零回改（母票十格话术红线零命中现状不扩不缩）；②禁「结果缓存」（latent＝输入面确定性编码产物＝§2.4 闭集内合法，但话术仍禁该词＝DiT 结果复用语义拒绝沿册）；③**命中率不承诺**（输入面字面全等才命中＝任何 widget 变即 miss＝收口禁写「连续出片必然免 encode」）；全帧解码耗时如实登记（网关前置进程内成本 ≤ 重跑 encode 面＝登记不辩）。
- 假命中窄面沿母票同构：素材同名换内容＝字节摘要闭合；残余＝具名键族外未知类按名入指纹（防漂移扩展名腿兜大半）＝再现另票；fp 96-bit 截断碰撞＝容量 ≤64 规模概率面登记不追。
- H3 族零收益白纸（裁定见 §① 关键现读）：三族 wrapper 内化＝本票面外＝前置＝实例侧 LATENT 兼容 H3 latent 桥节点（扩展位登记在册＝家族表增行闸自动放行＝13:0x 实例侧自有事项）＝**转前置另案登记＝不入本票**；用户裁面值核心场景收益归属如实呈（开/缓开裁归主理）。
- tsplit 三段×encode 共存面现读 0 枚＝面外白纸＝再现另薄票；`VAEEncodeAudio` 音频面＝面外白纸；视频解码腿若 J-1 判甲案＝mp4 类解码失败→fp None＝该素材不可缓存（SeedVR2 视频枚 0eed2cb8 收益随解码腿载体＝如实呈）。
- 面外白纸沿册：前缀 KV/激活级保温（内核 §4）；tela serve 多实例（用例登记行不动）；cond=None 族天然面外（指纹旁路零触 cond 判定）。
- 同源引用纪律：指纹三要素真源＝用户裁面值＋内核规格件 §10＋现码现读；落盘/加载律真源＝ComfyUI 核心现读（SaveLatent/LoadLatent＝只作判据参照零回填）。
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔REFLATENT〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；开关开启＝另笔人工动作不入本票必判格；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/split_rules.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`、`.scratch/TK-FEAT-REFLATENT-20261218-1/**`
- path_globs（architect 臂）：**无**（本票零对表读数勘正件＝零 W-1 面；规格件 §10 `CONDCACHE_MEDIA_MAX_B` 命名勘正＝候修票另笔另租另票＝不入本票）
- deny_globs：`gateway/plugins/comfy_split/registry_face.py`、`gateway_weights.yaml`、`gateway_tiers.yaml`、`gateway_safety_lines.yaml`、`data/**`（含 `data-defs/cond-cache-kernel-spec.md` 落位件＝内容稿滚动通道另票）、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、`docs/**`、`.work/split_recipes/**`、RoundAbout 仓全路径（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/**`＝仓外白纸＝现读只读旁路）、ComfyUI 核心其余路径（真源只读）、RoundAbout `models.yaml`/`models.local.yaml`/`workflows*.json`/`workflows.local/**`（B 快照图＋注册表真表白纸点名）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 母票 CONDCACHE＝完结（收口登记＋§八解锁「REFLATENT 载体二候排」在册）＝**零互斥**；CONDENSEG＝closed 零互斥；
- 在途对位（任务面板＋账本现读·起草轮）＝无在途 engineer 施工票；`run_generic_ab`/`split_rules` 若开工窗再现同件票＝天然互斥＝放行前核对义务沿册（三核对形制：任何在途同件票收口笔在场＋parity P1 钉现值现算沿「先落者为准后滚者为准」）；
- 本票写 `comfy_gateway.py`/`split_rules.py` 现枚内随件＝**零扩目**（母票 rev-2 租约勘正注预宣兑现）；declaration 两枚入 engineer 臂＝J-1 甲案先例（S-5 沿例）＝非候裁。

## 候裁单列（一枚·呈裁不自拍）

- **J-1 视频逐帧解码腿载体**（FV 行制素材摘要面的解码实现）：**甲案（本席建议）**＝PIL `ImageSequence` 原生动图族（GIF/APNG/WebP 动图＝宿主解释器 PIL 9.4 在册可解）＋mp4/mov 等容器类＝解码失败→fp None＝不可缓存（只紧不松＝零新外部依赖＝「单一载体零第二变体」沿册）＝代价＝SeedVR2 视频枚（LoadVideo）不获收益；**乙案**＝ffmpeg CLI 子进程抽帧（宿主 PATH 现读 `C:\Work\AI-Service\ffmpeg\bin\ffmpeg.exe` 在位＋`subprocess` import 在册）＝收益＝视频面闭合；代价＝外部二进制版本/路径环境耦合＋解码面入网关进程外＝环境事实依赖（G5 型）；**丙案**＝安装 `av`/`imageio-ffmpeg` 权重入宿主解释器＝环境侧动作（13:0x 实例侧自有事项）＝本仓不承诺环境安装。随裁＝`latent_fingerprint` 解码腿删留＋G-L1 L-h 夹具族随之（甲案夹具＝GIF 族；乙案夹具加 mp4 合成帧族）。

（功能票 draft·完·候票前复核＋租约候主理排程）

---
## 主理票前排裁（2026-12-18 18:5x·票面 append·draft 正文零改写）

- **J-1 落值＝甲**（PIL 动图族＋mp4 解码失败→fp None 零新依赖＝只紧不松现 tag 路）——理由＝乙 ffmpeg 子进程＝spawn 面故障库在册＋宿主 PATH 依赖＝非缺省安全枝；丙＝实例侧自有事项不入本票；**视频族命中面随 H3 桥前置另案扩**（解码载体彼时随案并裁＝YAGNI 沿册＝手段类主理直裁不呈拍）。
- **排程落字＝开（薄刀七件级）**＝内核腿兑现＋SeedVR2 族两枚命中＋未来非 H3 视频族先装有值在册；**H3 族核心场景零命中＝前置在面外**＝实例侧 LATENT 兼容 H3 latent 桥节点另出走面交接（outbox 件＝EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1 随窗出）＝前置落地后命中面扩＝另薄刀或本票 rev 增补＝两案候前置读数再裁。
- 用户裁面如实呈报口径（随完工汇报）＝「latent 缓存立第二载体」按裁已排上链；H3 ref 场景的兑现闸＝实例侧桥节点（面外写权）＝非本面可自闭环节＝已出交接件候对面表态。
- 串行闸＝母票已完结＝零互斥现算；租约候票前复核绿后实例化（engineer 臂＝§② 七件级现枚随件零扩目）。

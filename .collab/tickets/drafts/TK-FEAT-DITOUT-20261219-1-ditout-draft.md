# TK-FEAT-DITOUT-20261219-1 · 功能票：D→V 桥面 DiT 段产出物跨请求保温（载体三 ditout_cache＝跨会话输入 hash 缓存命中机制第三载体实装）

状态：**draft**（开票轮＝只写票面＝不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-FEAT-DITOUT-20261219-1`
- 票型：功能（FEAT·单刀·新功能默认零流量）＝载体三实装票；定级格＝不适用（功能票零定级格沿册）
- 起草席位／修票权席位：架构席（arch-ditout·CONDCACHE/REFLATENT 票链同机制上下文开票实例·零施工）
- 开端读数：ANCHOR＝`e84aa52`（起草轮实跑 `git rev-parse --short HEAD`·EXT四案归档笔在岗）
- 需求面值真源＝**用户四轮对话收口裁定 2026-12-19 02:2x**（主理转达·照誊见 §①，本席不另创方向）
- 前置票（全完结态·起草轮现读）：
  - `TK-FEAT-CONDCACHE-20261218-1`（released·收口登记在册）＝载体一 cond_cache＝内核＋TE 段保温；
  - `TK-DEF-CONDENSEG-20261218-1`（closed）；
  - `TK-FEAT-REFLATENT-20261218-1`（released·完工回执在册 1447a7d）＝载体二 reflatent_cache＝本票写域先例形制真源；
  - `TK-OPS-CACHEON-20261219-1`（收口在册 b9ae312）＝载体一/二开关开闸现值（`cond_cache`/`reflatent_cache` 两节 value **true** 在岗）；
  - 前置候办另案＝`EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1`（outbox 交接件＝实例侧 LATENT 兼容 H3 latent 桥节点＝本票射程面外，见 §① 桥面判定）。
- 现册面值（起草轮现读在场·行锚随注）：
  - 内核规格件＝`data-defs/cond-cache-kernel-spec.md`（sha256 `76efb63b…265cbd` 在册＝**只指不搬**＝内容变更走内容稿滚动修票另笔＝本票零触 data-defs 落位件）；
  - 写域四件现钉（ANCHOR 现算）＝`split_rules.py` blob `ca941e8b`／`comfy_gateway.py` blob `f7b03ea4`／`plugin_declaration.py` blob `34716728`／`plugin_declaration.json` blob `8f2a7347`（LF 态·raw CRLF 双态并收沿 parity 先例）；tests 现钉＝`selftest_termdom_rename.py` `d3846a70`（148 格在岗）／`selftest_comfy_split_parity.py` `6bea7538`（55/0·P0 计数 16·P1 四钉现值＝上列四对）；
  - 申报面附挂节现值（plugin_declaration.json:112-126）＝五节在岗：`split_switch {"value": false}`＋`cond_cache {"value": true}`＋`cond_cache_cap {"value": 0}`＋`reflatent_cache {"value": true}`＋`reflatent_cache_cap {"value": 0}`；附挂节白名单闭集现值（plugin_declaration.py:58-62）＝十一枚（含载体一/二四枚）＝本票扩两枚归 §②-3；
  - D→V 桥面实装现读（行锚）：通用两腿/三段切点桥＝`_ab_bridge_paths`（comfy_gateway.py:1778-1798·函数体哈希钉 `1099936c` 沿 G-L6 册）＋配方 save/load 注入号 `9001`/`9002`（split_rules.py:789-790）＋img 桥家族表 `CACHE_CLASSES["img"]`＝SaveLatent/LoadLatent（split_rules.py:64-70）＋搬运段 FileLocator 直读→搬 input 根 flat（comfy_gateway.py:1957-1994 ab／:2831-2843 tsplit＝**网关中转字节面**）；载体二桥叠注腿 `9011`/`9012`（comfy_gateway.py:1836-2037）；H3 旧账三段腿＝`_run_h3_three_leg`（:2859-3017·函数体哈希钉 `ab56ef68` 沿册）＝`9001` SaveMiniMaxH3AVLatentCache（:2955）吃网关注入 `cache_path`＝`CACHE_DIR/<tag>_av.safetensors`（:2871＝网关自有 .work 路径）＋收口删（:3013-3017）；
  - 注入号闭集现值（起草轮全量现读）＝`9001`/`9002`（split_rules.py:789-790 通用配方 save/load；split_graphs.py:51 h3 `CACHE_NODE="9001"`）、`9002`/`9004`（cond_split.py:41 SAVE_COND/LOAD_COND）、`9003`/`9005`（cond_split.py:42 SAVE_EMPTY/LOAD_EMPTY）、`9006`（split_graphs.py:61 ANCHOR_NODE）、`9011`/`9012`（comfy_gateway.py:1904/1923 载体二）、cond 桥族 `"910%d" % (i+1)`（split_rules.py:945＝9101…9109 段）＝**本票注入号读数为零新增**（裁定三·见 §③ G-D8 零碰撞反验格）；
  - 28 枚历史快照（`.scratch/BREGSYNC-1217/facade-history-probe.json`）起草轮独立重放（prompt 五元组 [2] 图面直取·derive/cond/latent 只读旁路）＝**桥族归因桶（载体三命中面维度·新读数件随回执落 .scratch/）**：`run_generic_ab` img 桥 **12 枚**／`run_generic_tsplit` img 桥 **5 枚**＝**桥面在位即时可命中面＝17 枚**；generic 链 av 桥 6 枚（载荷闸 MINIMAX_H3_AV_LATENT 三信号面命中·非 h3 marker 快速通道）；passthrough 5 枚（no-exec-sampler 4＋multi-sampler-cut-ambiguous 1）；h3_markers_in 快速通道 **0 枚**（该快照集内）；＝与母票 encode 归因四桶 4/2/4/20（G-L5 在册）**不同维度登记＝不混账**；不预判收益（命中与否取决于同 key 二投流量形态）。
- 候裁点：**两枚** J-1（附挂节出厂落值·建议甲＝false 出厂）／J-2（generic 链 av 桥六枚纳入与否·建议不纳入）＝见候裁单列·呈裁不自拍。
- 止痛归因声明：不适用（效率面新增＝载体三保温，非缺陷兜底；载体一/二既有臂与两腿/三段兜底语义零动）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝指纹计算＝网关进程内具名纯函数（段闭包 canonical 化＋素材/TE 摘要腿）；索引读写＝网关进程内 `GATEWAY_WORK/cache/ditout_cache/index.json` 单文件（tmp＋os.replace＋专属锁＝载体一/二体例逐字复用）——全在仓内执行面，无平台外 harness；
  ② 状态持有问＝**复用内核索引体例＝「体例共用、函数实例分立」**（沿载体一/二裁定）＝新盘上状态面一块＝`cache/ditout_cache/`（索引＋保温 latent 落盘件）居 `.work/` gitignore 观测域＝单一真相源＝缓存根（J-2 甲案同制沿册）；与 `cache/cond_cache/`、`cache/reflatent_cache/` 零共目录零共锁零共索引；
  ③ 失效归属问＝全部 producer 自产可自修：指纹输入面变（段图任一节点/连边/widget 面值含 seed 任一字节变／素材任一字节变／TE 输入面变）＝自动 miss 重算覆写；保温件被手删＝isfile 点验判缺重演；容量/TTL/水位＝回收腿自产（内核四界沿册）——与母票三答③同构。
- 三域归属：仓机制层。
- 威胁实例背书：不适用。
- 产品闸状态：用户裁定面值即产品闸在场（2026-12-19 02:2x 四轮收口＝需求本体照誊 §①）；零对外报文新增＝零对外词汇新增＝前端三闸输入声明＝不适用。
- 产品符合性确认：验收格全机械可判（命中投 DiT lane 提交计数归零直证 G-D2；seed 变必 miss＝G-D3；开关缺省字节级不变＝G-D4）；关键例子＝同输入链＋同 seed 二投＝第二次 D/A 段零提交直续 V/B 段；seed 改一＝key 变＝全量重算＝「重投重新摇」语义零违。
- 灰度判据（**具名声明必填**）：新腿流量开关＝申报面附挂节 `ditout_cache.value` 布尔（载体三总闸·出厂落值候裁 J-1·建议甲 **false＝缺省零流量**）＋容量 `ditout_cache_cap.value` 非负整数（出厂 0＝自动派生态）＝两节各立＝**单点开/单点关**（内核 §12 形制兑现）；开＝人工改申报件热随 ≤5s（mtime 守卫装载腿沿 `_split_switch_face` 先例）＝无百分比载体（本仓无流量切分机制＝白纸沿册）；判据机械面＝G-D4（开关 false＝现路字节恒等）＋G-D2/G-D5（开关 true＝命中行为格）。开关面值两态之外无第三读数（非布尔＝装载腿缺省 False＋一行归因＝禁真值性猜值沿册）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋前置在册票件＋内核规格件指路）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT）。

## ① 目标（需求面值全誊·用户裁定 2026-12-19 02:2x 收口照誊）

「分段工作流把『段输入链 hash＋DiT 段工作流 hash』对应到 D 段产出物存下来，下次同 key 直接续 V 段不重烧 DiT」＝把「D（DiT 采样）段产出 latent」从「每发重烧」改「按全输入链指纹寻址·跨请求保温＋容量上界回收」，命中＝D/A 段整段零提交、桥面保温件直供 V/B 段。讨论收口要点（全为用户口径·票面照此落）：

1. **扣押点＝D→V 桥面＝网关自有边界**（A/B 桥＝`_ab_bridge_paths` 族＋save-latent 桥节点 9011/9012 先例＋H3 AVLatentCache 桥形制沿册）——**抽象律白纸：机制不认工作流不认权重＝key 含段工作流结构 hash（权重装载节点 widget 名天然在内），任何配方自动适用＝零 per-recipe 适配**；H3 族在此边界可命中（不受 wrapper 内化限制＝与载体二零命中面互补——命中面判定见下「桥面扣得到」现读）。
2. **key＝全输入链含 seed**＝段输入面（素材/TE 产出指纹沿载体一口径）＋DiT 段工作流 canonical 结构 hash＋seed——语义安全＝同输入必同产出＝命中返回「上次算的那个」；改 seed＝key 变＝全量重算＝「重投重新摇」语义零违（沿 12-18 裁定「DiT 结果缓存语义拒绝剔 seed」白纸＝**本载体不触犯：本载体 key 含 seed**）。
3. **存 D 段 latent 产出物**（桥文件本体），**mp4 不入册**（产出面＝用户标的物＝内核 §6 分离律沿宣）。
4. **话术契约**＝宣「命中返回上次产出物」不宣「等价重算/必同」——**GPU 非严格位级确定如实登记于契约面**（§④ 边界白纸行）。
5. **换血风险零设防**（用户裁「谁有病这么干」）＝不加 stat 腿；契约常识行一行「同名换血属运维事件＝清缓存根即净」不单设防线（§④）。
6. 开关/索引/回收四腿/TTL/条目数/Σbytes/水位拒存降级/专属锁/tmp＋os.replace 原子写＝**沿载体一/二两枚形制复用口径**（内核规格件 `data-defs/cond-cache-kernel-spec.md` sha `76efb63b` 在册＝只指不搬）。

### 扣押点两型确认＋「桥面扣得到」现读判定（起草轮独立现读·不复用他席读数）

**型一＝通用桥（`run_generic_ab`/`run_generic_tsplit`·img 桥家族）＝扣得到＝本票射程**：
D 段提交图自带切点 save 桥（recipe `save_id="9001"` SaveLatent·split_rules.py:900-904 apply_a 注入在岗）；D `_wait` 后搬运段＝`_ab_save_face` FileLocator 直读→`shutil.copyfile` 搬 input 根 flat（comfy_gateway.py:1961-1994／:2832-2843）＝**该搬运腿＝网关中转字节面＝扣押点在闸内**：同腿加拍「再复制一枚至缓存根」即扣到＝零新桥节点、零新注入号、零 D 段图改动（save 桥本就在位）。命中路＝保温件复制至 input 根 flat 当发瞬时件→`b_path` 按名替换→`_ab_leg_b` 现腿零改→D/A 段整段零提交。

**型二＝H3 专属桥（`_run_h3_three_leg`·AVLatentCache 桥对）＝扣得到与否如实判＋射程划界**：
现读＝该腿 av 桥文件落盘路径＝`CACHE_DIR/<tag>_av.safetensors`（:2871）＝**网关自命名**（网关注入 `cache_path` widget＝:2955-2957）＋收口删腿在网关手内（:3013-3017）＝**字节在路径意义上网关可达（可在删前复制保温）＝「扣得到」判定＝是（路径面）**。但实装＝必触 `_run_h3_three_leg` 现体＝该腿＝**禁动面白纸沿册**（G-L6 哈希恒等钉 `ab56ef68`＋CONDCACHE/REFLATENT 两票禁动白纸重申）＝**该扣取实装不入本票写权域＝登记为沿 `H3LATENTBRIDGE` 前置候办的独立观察**（前置交接件在册＝若前置落地带来该腿解禁另薄票），不混账。
旁注如实登＝28 枚快照内另有 **6 枚走 generic 链 av 桥**（载荷闸命中非 h3 快速通道）＝机械同型可扣（CACHE_DIR 网关名路径＋搬运腿同款）＝**纳入与否＝候裁 J-2**（建议不纳入＝本票命中面闭集＝img 桥）。

**载体三即时可命中面读数（照登·不预判收益）**：桥面在位＝**17 枚**（ab_img 12＋tsplit_img 5）；av 桥 6 枚（候裁 J-2 域）；passthrough 5 枚面外；h3 快速通道 0 枚（该快照集·现网 H3 流量经 marker 快速通道＝该族保温收益闸在型二解禁，如实呈）。话术红线：禁「省重编」「必然免」「结果缓存」正面表述沿宣；口径用「命中返回上次产出物」。

### 与内核 §2.4 关系（白纸如实登·不另创语义）

内核 §2.4「DiT 采样结果缓存＝语义拒绝」白纸所指＝**剔 seed 的内容指纹复用**（＝等价「同参重提交直接返旧片」）。本载体 key **含 seed 与全输入链**（§①-2 用户裁面值）＝同 key＝同一次计算的复现请求＝返回上次产出物＝保温非等价重算；12-18 裁定白纸「DiT 结果缓存语义拒绝剔 seed」＝**本载体不触犯**（用户裁 12-19 收口第 2 点白纸照誊）。规格件 §2.4 文面补「含 seed 载体实例」注＝**内容稿滚动修票另笔另租另票＝本票不私改 data-defs 落位件**＝指路不搬。

## 裁定段（开票席落值·五枚·J-1/J-2 除外呈裁）

### 裁定一＝内核共用＝规格层共用＋代码载体分立实例（不回填重构载体一/二腿）

- 载体三**新立具名分立实例腿**（comfy_gateway.py 随件＝P0 目录闭集零扩）：`ditout_switch_face`／`ditout_cap_face`／`ditout_disk_free`／`ditout_effective_cap`／`_ditout_index_load`／`_ditout_index_save`／`_ditout_sweep_locked`／`ditout_cache_lookup`／`ditout_cache_store`＝载体一/二九腿形制逐字复用（mtime 守卫/last-good/print-once/原子写 tmp＋os.replace/专属锁/四界回收/store 前置拒存降级）；
- 常量册（内核 §8 缺省沿册）＝`DITOUT_TTL_S=259200`／`DITOUT_MAX_ENTRIES=64`／`DITOUT_MAX_TOTAL_B=8589934592`（派生公式静态护城河项）／`DITOUT_SAFETY_PAD_B=4294967296`／`DITOUT_VERSION=1`（索引 `{"__v__":1}` 不合＝空索引全 miss 自然重演＝零迁移零清盘）；
- 缓存根＝`GATEWAY_WORK/cache/ditout_cache/`（J-2 甲案口径沿册＝`.work/` gitignore 观测域＝与 output/ 产出面禁同目录同盘可以＝内核 §6）；保温落盘件名族＝`facade_dfp_<fp>.latent`（网关自定名＝推定名由构造成立沿载体二具名重命名律）；专属锁三族各立零共锁沿册律；
- 理由＝载体一/二既有臂零回改＝本票禁动面白纸（G-D6 哈希恒等钉）；「内核共用」真义＝规格件 Part A 四要素＋索引 schema 共用＝规格复用非单例复用（rev-1 在册）；开关/水位/回收各立＝单点开/单点关兑现＝水位按各自缓存根分账。

### 裁定二＝指纹腿＝新具名纯函数 `ditout_fingerprint(g, recipe)`（不复用前两指纹本体·复用摘要腿调用）

落位 split_rules.py 随件·具名纯函数·零 mutation·旁路＝**配方零新增字段＝fp 不入配方**沿载体一/二口径。**对谁算＝对原图 g 的段闭包算，不对提交图算**（提交图含他载体桥叠注 9011/9012/910x＝对其算会让载体间开关态互相污染 key＝违「机制不认工作流」抽象律＝白纸定形）。

- **段闭包**＝`ancestors(g, cut_node) ∪ {cut_node}`（cut_node＝recipe.cut.cut_node＝执行采样器＝切点现势不动沿册）；
- **canonical 行三族**（内核 §2.2·行形制沿载体一 §9.3 沿册）：
  - 结构半面行 `"S|nid|class_type|<edges>"`＋面值行 `"V|nid|key|<json.dumps(v, ensure_ascii=False, sort_keys=True)>"`＝**闭包内逐节点逐键全量非连线入参面值**＝DiT 段工作流 canonical 结构 hash＝权重装载节点 widget 名（ckpt_name/vae_name/lora 枚名）与采样器全部 widget（**seed**/steps/cfg/lora 强度…）天然在内＝改 seed 一字＝V 行变＝key 变＝「重投重新摇」机制闭合（§①-2 兑现）；闭包外跨桥边不入行（桥边＝本机制自身面）；
  - 素材摘要行＝闭包内 `CONDCACHE_FILE_REF_CLASSES`/`REFLATENT_FILE_KEY_FACES` 名册类引用文件＝**复用 `_condcache_file_digest`／`_reflatent_fv_line` 调用＝其函数体零改**（F/FV 行制沿载体一口径＝「段输入链」素材腿）；表外未知类面值以素材扩展名族结尾＝fp None 防漂移腿沿册；
  - TE 输入面行＝`recipe.get("cond")` 在位＝行 `"T|<cond_fingerprint(g, cond) 值>"`＝**TE 产出指纹沿载体一口径**（cond_fingerprint 本体零改＝调用复用；同 TE 输入面＝同 cfp＝该腿等；cond 缺位（两腿）＝TE 链在闭包 V/S 行内已被全量覆盖＝行值 `"T|NC"` 固定占位）；
- 指纹值＝`sha256("\n".join(sorted(全部行))).hexdigest()[:24]`（96-bit 截断沿制＝容量 ≤64 规模碰撞概率面登记不追）；
- **None 出口清单**（只紧不松＝缺位不猜律）：① recipe 无 cut_node/闭包不可解析；② 素材引用面值非字符串/文件缺位/不可读；③ 素材字节 > 上界（复用 `REFLATENT_MEDIA_MAX_B` 调用＝常量零改）；④ 视频解码失败/PIL 缺位（J-1 甲案沿册）；⑤ 键族外未知类面值以素材扩展名族结尾；
- 口径独立律沿册＝与 `structure_signature`/前两 fp 互不复用（G-D1 自钉格＝仅 seed 不同＝structure_signature 恒等而 ditout fp 不等）；返回值只入网关内部寻址面＝零上报沿册。

### 裁定三＝注入号零新增＋扣押/命中全在网关中转腿面（机制图面与两载体相异处白纸）

- **本机制零新注入号**：D 段 save 桥 `9001`（recipe save_id）本就在位＝扣押＝搬运腿加拍复制缓存根（网关自有边界内字节操作）；命中＝保温件复制 input 根 flat→`b_path` 按名替换→`apply_b` 现腿按 LoadLatent enum 名读取（B 图 load 节点＝recipe `load_id="9002"` 既有形制）＝**全链零新桥节点**；
- 注入号零碰撞反验＝G-D8：现值闭集点名在册（9001/9002/9003/9004/9005/9006/9011/9012/9101-9109）＋新段位 grep 读数：本票代码面 902x-909x 段零字面＋注入号闭集函数体哈希恒等反验（derive 9001/9002 面值行零改）；
- 命中路计量面＝段整段零提交＝legs 面无 ("A",…)/("D",…) 行＋DiT lane `_submit` 桩计数零＋零 gauge/hot-register 计量（沿载体一 G-K2「零 pick/零 submit/零 wait/零计量」机械判点形制）。

### 裁定四＝命中/未命中行为面＝两执行腿各叠两分叉（tsplit 与 ab·av/h3 全零触）

**开关开＋桥族＝img＋fp 在位**时：
- `run_generic_ab`（两腿·A 腿＝D 段本体）：A `_submit` 前＝`ditout_disk_free()` None→该发不可缓存现路现状；lookup 命中＝保温件复制 input 根 flat（当发瞬时件·收口删）→**A 腿整段零提交**（零 submit/零 wait/零 legs 行/零计量）→b_path＝复制件名→直落 `_ab_leg_b`；复制失败＝判缺降级＝现路照常（只紧不松）；未命中＝现路字节级现状（save 桥本在＝不叠注任何节点）；
- `run_generic_tsplit`（三段·D 腿）：cond 面照载体一（T 腿可命中 cond_cache＝两载体独立正交＝**「T 命中＋D 命中＝直续 V 段」全命中链为验收例 G-D5**）；D `_submit` 前＝同款 lookup＝命中＝D 腿整段零提交＋b_path 替换；未命中＝现路现状；
- **扣押腿（未命中路的缓存写入）**＝搬运段既有 FileLocator 直读＋isfile 点验＋copyfile 成功后，加拍：`copyfile(srcp, DITOUT_ROOT/facade_dfp_<fp>.latent)`→`ditout_cache_store`（含前置水位检查＝不足先回收→复读→仍不足→拒存＝缓存根零残留＋一行具名归因 `ditout refuse-store @fp=…`＋任务面零扰动沿 G-K9 形制）；复制/store 失败＝缓存面零触＝该发现路照常（禁因缓存面炸任务面白纸沿册）；
- **提交点＝D 段产出落缓存根时点**＝D 后续（B/V 段）成败不清缓存（「已做的不该丢」内核 §4 沿册）；异常分支清理清单与载体二同款扩容（input 当发件清、保温不清）；
- **开关 False／桥族非 img／fp None**＝现路字节级现状（G-D4＋G-D6 零扰动）；
- **禁动白纸**：`_run_h3_three_leg` 本体＋h3 T 段命名区段／`_ab_bridge_paths`／av 桥家族表行与载荷闸三信号面（`detect_cut_payload`/`find_bridge`/`payload_gate`）／载体一全部 `_condcache_*`/`cond_cache_*` 腿＋载体二全部 `_reflatent_*`/`reflatent_cache_*` 腿（调用复用＝体恒等）／`cond_fingerprint`/`latent_fingerprint`/`latent_segment_info`/`cond_split_info`/`cond_stale`/`apply_cond_*`／`structure_signature`／passthrough 判定闸／`derive`/`resolve_recipe` 配方面（fp 不入配方）。

### 裁定五＝申报面附挂节＝扩两枚＋形状闸两式（出厂落值候裁 J-1）

- `plugin_declaration.py`＝`DECLARATION_ATTACHMENTS` 十一枚→十三枚（扩 `ditout_cache`/`ditout_cache_cap`）＋形状闸两枚（value 应布尔／应非负整数 bool 拒＝沿 split_switch/cond_cache/reflatent_cache 逐字同制）；
- `plugin_declaration.json`＝新增 `"ditout_cache": {"value": <候裁 J-1>}`＋`"ditout_cache_cap": {"value": 0}` 两节（其余节字节零动）；**建议甲（本席建议）＝value:false 出厂**＝沿两载体先例＝换码当天现行为字节级不变（G-D4）＝开闸另笔（CACHEON 先例＝OPS 薄票）；开关与容量两节正交沿册。

## ② 规格（声明闭集＝本票唯一可写面·写域七件级）

1. `gateway/plugins/comfy_split/split_rules.py`（blob 现钉 `ca941e8b`＝ANCHOR 现算）
   - 新增 `ditout_fingerprint`（裁定二·含段闭包 canonical 化腿具名随件）；
   - 既有全部函数（含 cond 族＋latent 族＋摘要腿＋`structure_signature`/`derive`/`resolve_recipe`）**本体零改**（本票＝旁路纯函数＝只调用复用）；P0 目录闭集零扩。
2. `gateway/plugins/comfy_split/comfy_gateway.py`（blob 现钉 `f7b03ea4`）
   - 新增载体三常量册＋`DITOUT_ROOT`＋专属锁＋九腿（`ditout_switch_face`/`ditout_cap_face`/`ditout_disk_free`/`ditout_effective_cap`/`_ditout_index_load`/`_ditout_index_save`/`_ditout_sweep_locked`/`ditout_cache_lookup`/`ditout_cache_store`＝裁定一形制沿载体一/二先例逐字）；
   - `run_generic_ab` 两处分叉＝A 提交前 lookup（命中＝A 零提交＋input 当发件＋b_path 替换；未命中＝现状）／搬运段扣押腿（既有复制成功后续拍→缓存根具名保温→store）＋收口清理腿扩容（ditout input 当发件入清单）；
   - `run_generic_tsplit` 同款两处分叉（D 提交前 lookup／D 搬运段扣押腿＋收口清单扩容）；
   - 开关缺省态（J-1 建议甲 false）＝上述全部旁路＝现路字节恒等；
   - 禁改函数体白纸＝`_run_h3_three_leg`/`_ab_bridge_paths`/`_ab_save_face`/`_ab_leg_b`/`cond_cache_*` 全腿/`_condcache_*` 全腿/`reflatent_cache_*` 全腿/`_reflatent_*` 全腿（G-D6 哈希恒等钉）。
3. `gateway/plugins/comfy_split/plugin_declaration.py`（blob 现钉 `34716728`）＝`DECLARATION_ATTACHMENTS` 扩两枚＋形状闸两枚（裁定五）。
4. `gateway/plugins/comfy_split/plugin_declaration.json`（blob 现钉 `8f2a7347`＝LF 态·raw CRLF 双态并收沿 parity 先例）＝新增 `ditout_cache`/`ditout_cache_cap` 两节（其余节字节零动）。
5. `tests/selftest_termdom_rename.py`（blob 现钉 `d3846a70`）＝只增不减新臂（D 系指纹格／GD 系行为格／回收水位格＝见 §③ 各 G-D 格夹具定义；monkeypatch `cg._submit`/`cg._wait`/`_ab_leg_b`/`ditout_disk_free`＋四界常量垫点＝P3 夹具先例）；既有臂（含 F/K/R/G-K/G-L/T 系 148 格）零回改。
6. `tests/selftest_comfy_split_parity.py`（blob 现钉 `6bea7538`）＝P1 四钉随修滚更（开工轮现值现算沿「先落者为准后滚者为准」）＋册头随登一行；P0 计数 16 不变（零新文件）。
7. `.collab/returns/engineer/`（施工回执落位）＋夹具读数件 `.scratch/TK-FEAT-DITOUT-20261219-1/`。

**禁动面（零触碰清单）**：载体一/二全部既有臂（cond 三腿＋`_condcache_*`＋latent 腿＋`reflatent_cache_*` 九腿＋两指纹本体＝哈希恒等反验）；`_run_h3_three_leg` 本体＋h3 T 段命名区段＋`split_graphs.py`/`cond_split.py` 两文件（h3 建图面）；av 桥号面与家族表行＋载荷闸三信号面；passthrough 判定闸；`plugin_declaration.json` 其余节字节零动；`registry_face.py`；`gateway_weights.yaml`/`gateway_tiers.yaml`/`gateway_safety_lines.yaml`；配方缓存盘 `split_recipes/**` 零手工触；B 快照图零触（RoundAbout `workflows*.json`/`workflows.local/**` 真源只读白纸沿册）；`models.local.yaml`/真表 `models.yaml` 零触；实例进程零触（开关翻转＝文件面改＝热随非重启）；ComfyUI 核心（SaveLatent/LoadLatent 落盘加载律只作判据参照零回填）；`data/**`（含 `data-defs/cond-cache-kernel-spec.md`＝§2.4 注记滚动另笔）；`monitor/**`；`gateway/collector_proxy.py`；`keyauth.py`；`config.json`；`docs/**`；链上史件零回改、账本零手写。

## ③ 验收标准（全部机械可判·QA 独立跑·G-D 系）

- **G-D1 指纹纯函数格**：termdom 整册 exit 0＝既有臂零回改＋新 D 系全绿：D-a 同图双算 fp 字面等（canonical 确定性）；D-b **seed 改一值→fp 变**（seed-in key 直证）；D-c `ckpt_name` 枚名改一字→fp 变（权重装载 widget 天然在内直证）；D-d 段内任一连边改→fp 变；D-e 素材文件改一字节→fp 变（载体一口径摘要腿）；D-f 仅 seed 不同＝`structure_signature` 恒等而 ditout fp 不等（口径独立自钉沿 §2.3）；D-g cond 在位投＝`T|<cfp>` 行在位＋cond 输入面变→fp 变；D-h None 出口点名族（素材缺位/未知类扩展名引文件/cut_node 缺位＝各 fp None）。
- **G-D2 命中＝D 段提交计数归零直证（主机械判点·沿 G-K2 形制）**：夹具面同输入链二投（开关 true）＝第一次 A/D 段照常提交＋搬运段扣押直证（缓存根一枚 `facade_dfp_<fp>.latent`＋索引一行）＋**DiT lane `_submit` 桩第一次计数在位**；第二次 legs 面无 ("A",…)/("D",…) 行＋DiT lane `_submit` 桩计数**归零**＋B 图 LoadLatent 入参名＝保温件名（input 当发复制件名字面等）＋收口后 input 当发件删尽＋缓存根保温在位＋零 gauge/hot-register 计量行。
- **G-D3 seed 变→全量重算臂**：三投＝第一次存、第二次同 seed 命中、第三次 seed 改一＝A/D 段提交复现（必 miss＝seed-in-key 闭合直证＝「重投重新摇」语义零违）。
- **G-D4 开关缺省零流量格（出厂态视 J-1）**：J-1 判甲＝json 出厂面值 `"ditout_cache": {"value": false}` 入链钉＋夹具面＝开关 False 时提交图与现路字节恒等＋缓存根零触（缺场面装载腿答 False 零写申报沿 K-c0/c1/GL-c0 形制）；开闸翻 true＝热随 ≤5s 装载腿在场直证。
- **G-D5 tsplit 三段全命中链格**：cond＋ditout 双开关 true＋二投＝第二次投 legs 面无 ("T",…) 行（载体一命中沿 G-K2 既有格复现）＋无 ("D",…) 行（载体三命中）＋V/B 腿在位＝「T 命中＋D 命中＝直续 V 段」全链直证；两载体索引/缓存根互零触（独立正交）。
- **G-D6 零触碰与随滚格**：文本哈希恒等点名钉（termdom T-9f src 读腿形制＝ANCHOR 起草轮现算值入册）＝载体一 `_condcache_*` 全腿＋`cond_fingerprint`＋载体二 `_reflatent_*` 全腿＋`latent_fingerprint`/`latent_segment_info`（调用复用＝体恒等）＋`_ab_bridge_paths=1099936c`/`_run_h3_three_leg=ab56ef68`/`run_generic_tsplit=<ANCHOR 现算>`（h3/av 零触注＝tsplit 本体＝本票写面＝其哈希滚值登记＋「tsplit 内 cond 分叉区段哈希恒等」子钉代替）；`git diff --name-only <本票ANCHOR>..HEAD` ⊆ §② 写域；**28 枚重放零扰动格**＝`.scratch/BREGSYNC-1217/facade-history-probe.json` 只读重放：derive/cond_split_info/latent 识别读数与在册基线读数件逐字节一致＋桥族归因桶逐枚照登（本票新读数件 vs REFLATENT 收口基线对拍＝识别面一致＝零扰动）。
- **G-D7 回收与水位格（沿 G-K9/G-L9 形制）**：夹具面 monkeypatch `ditout_disk_free`＋四界常量垫点；场景一＝水位不足→LRU 驱逐→复读后存下；场景二＝仍不足→拒存＝归因日志行字面在位＋该发现路照常＋任务 success 并存＋缓存面零增长；场景三＝读数 None→该发不可缓存（lookup 前置旁路）；R 系四界自钉＋索引具名点删反验（禁扫盘三族零新面沿册）。
- **G-D8 注入号零碰撞反验格**：现值闭集在册点名（9001/9002/9003/9004/9005/9006/9011/9012/9101-9109 各落位行锚）＋本票代码面 grep 读数＝902x-909x 注入字面 **0 命中**（零新注入号白纸兑现）＋derive/apply_a/apply_b 注入号面值函数体哈希恒等反验。
- **G-D9 话术三词 grep 零命中格**：本票链上工件（代码注释/回执/登记件）grep 「省重编」「必然免」「结果缓存」正面表述＝0 命中＋「上次产出物」口径在场抽查；GPU 非严格位级确定契约行＋同名换血运维事件行＝§④ 两行在位直证（文本腿字面点名）。
- 夹具读数件随回执落 `.scratch/TK-FEAT-DITOUT-20261219-1/`（含 28 枚重放新读数件＝桥族归因桶 17/6/5/0 照登）。

## ④ 边界约束

- **话术契约（红线四条）**：①宣「命中返回上次产出物」；**不宣「等价重算/必同」**——GPU 非严格位级确定＝同 key 重烧产物可微差＝保温语义本体＝契约面如实登记行一行（G-D9 点名）；②禁「结果缓存」措辞（内核 §2.4 话术面沿册＝本载体合法化依据＝key 含 seed＋全输入链＝§2.4 拒绝面＝剔 seed 等价复用＝两回事白纸分述不混宣）；③**命中率不承诺**（输入面字面全等才命中＝任何 widget 变即 miss＝收口禁写「连续出片必然免 DiT」）；④禁「省重编」跨票话术（该收益只允许本票自身兑现面宣称）。
- **换血风险零设防（用户裁白纸）**：不加 stat 腿＝不加 mtime/内容再校验族；契约常识行一行：「同名换血属运维事件＝清缓存根即净」不单设防线（G-D9 字面点名行）；
- 假命中残余如实登：非 fp 命名外部件同名换内容（命中路 input 当发件＝缓存根复制件＝具名 `facade_dfp_<fp>` 内容寻址名＝名等≈内容等沿载体一口径）＋96-bit 截断碰撞＝容量 ≤64 规模概率面登记不追；
- 射程面白纸：H3 旧账三段腿＝扣得到（路径面判定见 §①）但实装触禁动面＝**沿 H3LATENTBRIDGE 前置候办的独立观察＝不入本票不混账**；generic 链 av 桥六枚＝候裁 J-2（建议不纳入）；passthrough 族天然面外（无切点无桥无 fp）；tsplit×reflatent/ab×reflatent 既有组合＝正交零触（各载体各 key）；mp4 不入册白纸（产出面＝标的物＝内核 §6）；前缀 KV/激活级保温面外沿册（内核 §4）；
- 回收缺省值册＝内核 §8 沿册（TTL 259200/条目 64/Σbytes 8GiB 护城河/安全垫 4GiB）＝单枚 latent 体积大于载体一/二维度＝容量实态候开闸后读数另宣＝本票不预调（YAGNI＝cap 可配沿册）；
- 同源引用纪律：指纹输入面真源＝用户裁面值＋内核 §2＋现码现读；落盘/加载律真源＝ComfyUI 核心现读（SaveLatent/LoadLatent＝只作判据参照零回填）；内核规格件＝只指不搬（sha `76efb63b`）；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔DITOUT〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；开关开启＝另笔人工动作（CACHEON 先例 OPS 薄票）不入本票必判格；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/split_rules.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`、`.scratch/TK-FEAT-DITOUT-20261219-1/**`（＝沿载体二 b31131a4 形制现枚随件零扩目）
- path_globs（architect 臂）：**无**（本票零对表读数勘正件＝零 W-1 面；内核规格件 §2.4 载体三注记＝内容稿滚动候修票另笔另租另票＝不入本票）
- deny_globs：`gateway/plugins/comfy_split/split_graphs.py`、`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/registry_face.py`、`gateway_weights.yaml`、`gateway_tiers.yaml`、`gateway_safety_lines.yaml`、`data/**`（含 `data-defs/cond-cache-kernel-spec.md` 落位件＝内容稿滚动通道另票）、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、`docs/**`、`.work/split_recipes/**`、RoundAbout 仓全路径（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/**`＝仓外白纸＝现读只读旁路）、ComfyUI 核心其余路径（真源只读）、RoundAbout `models.yaml`/`models.local.yaml`/`workflows*.json`/`workflows.local/**`（B 快照图＋注册表真表白纸点名）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 前置＝CONDCACHE/CONDENSEG/REFLATENT/CACHEON 全完结＝**零互斥**；
- 在途对位（任务面板＋账本现读·起草轮）＝无在途 engineer 施工票；`comfy_gateway.py`/`split_rules.py` 开工窗再现同件票＝天然互斥＝放行前核对义务沿册（三核对形制：在途同件票收口笔在场＋parity P1 钉现值现算沿「先落者为准后滚者为准」）；
- 本票写 `comfy_gateway.py`/`split_rules.py` 现枚内随件＝零扩目（载体二租约 b31131a4 先例形制）；declaration 两枚入 engineer 臂＝S-5 沿例＝非候裁。

## 候裁单列（两枚·呈裁不自拍·归主理前排裁）

- **J-1 附挂节 `ditout_cache` 出厂落值**：**甲案（本席建议·主理口径已示意）**＝`{"value": false}` 出厂＝沿两载体先例＝换码当天现行为字节级不变（G-D4 缺省臂即按 false 装钉）＝开闸另笔 OPS 薄票（CACHEON 先例）；乙案＝出厂即 true＝换码当天即生效面＝违两载体收口口径＝本席不建议（如实呈）；随裁＝G-D4 装钉方向与完工汇报口径。
- **J-2 generic 链 av 桥六枚纳入与否**：**甲案（本席建议）**＝不纳入＝本票命中面闭集＝桥族 `img`（`bridge == "img"` 闸沿载体二形制）＝av 载荷闸三信号面零触纪律沿册＋跨主机可见性前提走 CACHE_DIR 网关名路径（非 input enum 面）＝命中路复制落位另立形制＝YAGNI；机械可扣面如实登记（§① 旁注）＝再现另薄票；乙案＝本票并 av 六枚＝写面扩 apply_b 桥面分叉＋载荷闸消费面扩＝票体量级升＝本席不建议（收益＝6/28 快照 av 桥流量形态未证）。
- （H3 专属桥面判定非候裁＝射程判定已白纸落 §①＋独立观察沿 H3LATENTBRIDGE 前置候办＝观察项随收口登记转登。）

（功能票 draft·完·候票前复核＋租约候主理排程）

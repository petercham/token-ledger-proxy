# TK-FEAT-CONDCACHE-20261218-1 · 功能票：cond 桥内容指纹缓存（TE 段跨请求保温·同素材同 prompt 连续请求 T 腿零提交）

状态：**draft**（起草落盘 2026-12-18·未放行未注入租约·票居 drafts/ 未搬桶·代码零改）

## 票头（登记区）

- 票 ID：`TK-FEAT-CONDCACHE-20261218-1`
- 票型：功能（FEAT·单刀·新功能默认零流量）
- 起草席位／修票权席位：架构席（本席＝CONDENSEG 票同一写域上下文开票实例·零施工）
- 开端读数：ANCHOR＝`b0286e8`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-18 11:2x 时点）
- 需求面值真源＝**用户裁定 2026-12-18 11:2x**（主理转达·照誊见 §①，本席不另创方向）
- 现册面值（起草轮现读在场）：
  - 桥号律白纸＝`gateway/plugins/comfy_split/comfy_gateway.py:2037` 注释「uuid4 hex 前 12 位·一 pid 一 run（门面零内部重试·重提交换新 pid）」；tag＝`job.pid[:12]`（:1789/:1864/:1983）；av 桥（:2071 `"cache_path": av_cache`）与 cond 桥（split_rules.py `COND_BRIDGE` save/load 注入 `"910%d" % (i+1)`＝split_rules.py:546/:568）共用该号面——**本票只接 cond 桥号面，av 桥号面零改**（裁定四）；
  - cond 桥注入/承接面＝split_rules.py `apply_cond_t()`（T 腿存·:535）＋`apply_cond_d()`（D 腿按名回填·:555）＋cond 面 recipe（`cond_split_info` :261·含 cond_split 验证臂）；失效腿 `cond_stale`（:325）在册；三段执行腿＝comfy_gateway.py `run_generic_tsplit`（:1852·推定名律 :1899-1918＋收口清理 :1965-1970）；
  - 配方缓存签名＝`structure_signature`（split_rules.py:408·图结构 sha256 前 16 位·**参数值零入签名＝白纸红线沿册**）——本票指纹**不得复用该口径**（图结构同＝素材可不同），新口径见裁定一；
  - 开关先例＝申报面附挂节 `split_switch {"value": bool}`（plugin_declaration.json）＋形状闸（plugin_declaration.py DECLARATION_ATTACHMENTS 白名单）＋mtime 守卫装载腿 `_split_switch_face`（comfy_gateway.py:4698）＝SWITCHCTRL 先例三件套形制；
  - CONDENSEG（`TK-DEF-CONDENSEG-20261218-1`·draft 已落盘）裁定 cond=None 族（ACE 族 audio_codes 不可存＝不拆 cond）＝**本票天然适用面外**（cond=None 无 cond 桥＝无指纹可算）；两票写域同面（split_rules.py cond 桥段）＝施工串行，放行次序归主理排（§状态机与串行闸注）。
- 前置票：无施工前置（母面＝`TK-UNIGW-TSPLIT-20261216-1` closed＝其载荷即在码面）；在途三核对见 §状态机与串行闸注。
- 候裁点：**一枚** J-1（灰度开关载体＝申报面附挂节 vs 备选·见 §候裁单列·呈裁不自拍）。
- 止痛归因声明：不适用（本票＝效率面新增＝TE 段保温，非缺陷兜底；既有两腿兜底语义零动）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝指纹计算＝网关进程内纯函数（closure widget 面值＋素材文件字节摘要）；索引读写＝网关进程内 `.work/cond_cache/index.json` 单文件（tmp＋os.replace 原子形制沿 recipes store 先例）——全在仓内执行面，无平台外 harness；
  ② 状态持有问＝**本票新增一块盘上状态面（如实登记）**＝索引 JSON＋embeddings 落盘件两型，居 `.work/`（gitignore 观测域）与 `models/embeddings/`（ComfyUI 原生加载域）＝单一载体零镜像（embeddings 文件本身＝ConditioningLoader 唯一真相源＝索引只是寻址面；文件缺位＝isfile 点验判缺＝状态自洽）；
  ③ 失效归属问＝全部 producer 自产可自修：指纹输入面变（素材/prompt/参数任一字节变）＝自动 miss＝自然重算覆写新行；落盘件被手删＝isfile 点验缺＝判缺重演（缺位不猜律承接）；容量/TTL＝回收腿自产（裁定三）。上游素材文件同名换内容＝窄假命中面＝白纸边界（§④）。
- 三域归属：仓机制层。
- 威胁实例背书：不适用。
- 产品闸状态：用户裁定面值即产品闸在场（11:2x 裁＝需求本体＝「网关连续出片形态 TE 不重算」）；零对外报文新增＝零对外词汇新增＝前端三闸输入声明＝不适用。
- 产品符合性确认：票内验收格全机械可判（腿提交计数＝G-K2）；关键例子＝同素材同 prompt 二投＝T 腿零提交直读落盘件；素材一改＝必 miss 重算。
- 灰度判据（**具名声明必填**）：新腿流量开关＝申报面附挂节 `cond_cache.value` 布尔（J-1 甲案载体·出厂落值 **false＝缺省零流量**）＝上线换码当天现行为字节级不变（开关缺省态）；开＝人工改申报件热随 ≤5s 生效（`_split_switch_face` mtime 守卫先例同制）＝灰度＝单点开/单点关，无百分比载体（本仓无流量切分机制＝白纸沿册）。判据机械面＝G-K7（开关 false＝现路字节恒等）＋G-K2（开关 true＝命中/未命中行为格）。开关面值两态之外无第三读数（非布尔＝装载腿缺省 False＋一行归因＝禁真值性猜值沿册）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋CONDENSEG 票面在场件）＝槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME/CONDENSEG 先例句式）。

## ① 目标（需求面值全誊·用户裁定 2026-12-18 11:2x 照誊）

「TE 段跨请求保温」＝把三段拆 cond 桥的交接件索引从"一 pid 一 uuid"接成"内容指纹"：同一组参考素材＋同一 prompt 的连续请求（网关连续出片形态），TE 段不重算，conditioning 直接命中已落盘件注入 D 腿 load 节点。

现态对照（起草轮现读）：三段腿 `run_generic_tsplit` 每发新 pid＝新 tag＝cond 桥落盘件按 tag 命名（`conditioning/facade_<tag>_ts[_ts_neg]_00001_.safetensors` → 搬 `models/embeddings/facade_<tag>_pos[_neg].safetensors`）→ **成功路收口全删**（:1965-1970）＝下一发同素材同 prompt 必重跑 TE 腿。本票＝把该交接件从「一 pid 一用即焚」改「按 TE 输入面内容指纹寻址·跨请求保温＋容量上界回收」，命中＝T 腿零提交、D 腿 `apply_cond_d` 按索引名直注 ConditioningLoader。

适用面闭集：走 `run_generic_tsplit` 的 cond 在位配方（cond=None 族＝CONDENSEG 判定面＝天然面外；H3 旧账三段腿 `_run_h3_three_leg`＝字节级零触腿＝面外白纸）。

## 裁定段（开票席落值·四枚·J-1 除外呈裁）

### 裁定一＝指纹口径＝新独立口径·落 split_rules.py 随件（零新文件）·不复用 structure_signature

**新增具名纯函数 `cond_fingerprint(g, cond)`**（落 split_rules.py·居 cond 桥段随件＝P0 目录闭集零扩申明）：

- 入参＝原图 g＋cond 面 dict（`cond_split_info` 产出形制：sampler/refs/closure/carve）；closure 缺位＝返回 None；
- 指纹输入三要素（用户裁面全入账）：
  **要素②③（prompt 文本＋TE 权重/参数面值）**＝closure 内每个节点的**全部非连线入参面值**（widget 面值：字符串＝prompt/tags/文本原文；loader 名＝clip_name/ckpt_name/unet_name/lora 枚名＝权重面值；TE 参数＝bpm/duration/lyrics_strength/widget 闸门等）＝`sorted(items)` 逐节点逐键 canonical 行 `"V|nid|key|<json.dumps(v, ensure_ascii=False, sort_keys=True)>"`；
  **要素①（参考素材字节摘要）**＝closure 内素材引用节点类名闭集 `CONDCACHE_FILE_REF_CLASSES = {"LoadImage": "image", "LoadAudio": "audio", "LoadImageMask": "image"}` 的面值 → 解析（绝对路径原样／相对路径 join `env.comfy_input()` 根）→ 逐文件 `sha256(字节全量)` 行 `"F|<原面值>|<sha256全量hex>|<字节数>"`；**文件缺位/不可读＝返回 None＝该图不可缓存**（落两腿/现 tag 路＝只紧不松）；
  **结构半面**＝closure 子图 `"S|nid|class_type|<edges>"` 行（structure_signature 同算法限 closure 内——结构半面入指纹＝「TE 计算图同构」的自证；与配方级 structure_signature 的关系＝口径独立：配方签名参数值零入（红线沿册），指纹面值全入＋素材字节摘要＝**互不复用互不替代**，G-K1 F-h 自钉两口径分离格）；
- 指纹值＝`sha256("\n".join(全部行)).hexdigest()[:24]`（96-bit 截断＝容量闭集 ≤64 条目规模下碰撞概率面登记 §④；行序＝逐行 sorted＝确定性）；
- **命中语义白纸＝字面全等才命中**：索引查 fp 字符串字面等＋该条目全部 keys 落盘件 isfile 点验全中＝命中；**不做模糊/部分/近似命中**——前缀 KV／激活级保温＝tela 前缀 KV 域＝ComfyUI 节点面做不到＝白纸划界不入本票射程；
- 防漂移腿：closure 内非白名单类节点的面值字符串若以素材扩展名（.png/.jpg/.jpeg/.webp/.gif/.mp3/.wav/.flac）结尾＝返回 None（未知类引文件＝不可摘要＝不可缓存＝只紧不松）。

### 裁定二＝灰度开关载体＝申报面附挂节（候裁 J-1）＋装载腿沿先例

`plugin_declaration.json` 新增附挂节 `"cond_cache": {"value": false}`（出厂缺省 false＝**上线即零流量**）；`plugin_declaration.py` DECLARATION_ATTACHMENTS 白名单扩名分一枚＋形状闸（节在场应对象／value 在场应布尔＝沿 split_switch/registry_paths 形状闸逐字同制）；装载腿 `cond_cache_switch_face()`＝comfy_gateway.py 内沿 `_split_switch_face` mtime 守卫形制（缺节/缺键/非布尔＝last-good 优先、无 good＝缺省 False＋print-once 归因）。附挂节非契约字段＝零契约滚更义务（face_values/split_switch 先例）。租约扩目经主理裁（J-1 呈裁）。

### 裁定三＝缓存载体与提交点＝TE 结果独立于 D 腿成败；容量回收有上界

- 索引＝`.work/cond_cache/index.json`（tmp＋os.replace 原子写＋专属 threading.Lock 本账专属独立沿 _ADMIN_WRITE_LOCK 先例；索引版本键 `{"__v__":1}`＝版本不合＝空索引全 miss 自然重演＝零迁移零清盘工序沿 RECIPE_VERSION 语义）；条目形制 `{fp: {"keys": {ref键: embeddings文件名}, "bytes": 累计字节, "ts": 最后使用时间戳int, "sig": wf_sig}}`；
- **提交点＝T 腿搬运完成时点**（TE 产物落 embeddings 即入索引），**非 D/B 成败时点**＝TE 段结果有效性独立＝D 腿执行败/B 腿败**不清缓存**（连续出片重试形态＝TE 已做的不该丢＝本票价值面本体）；既有「D 腿 submit 校验拒清 cond 桥件退两腿」分支（:1933-1940）在缓存路改为**只清 output 落盘件不清 embeddings 保温件**（两腿兜底图内 TE 重做语义零动＝cond 桥件清理分支语义随动登记）；
- 命中路：T 腿**整段零提交**（不 pick T 宿主／不 submit／不 wait／不 gauge 计量＝legs 面无 ("T",…) 行＝G-K2 机械判点）；embeddings 文件名直给 `apply_cond_d`；
- 未命中路（含开关开但 fp None）：现 tag 命名路**字节级现状**（G-K7 文本哈希恒等格钉）＋开关开且 fp 在位＝落盘件按 `facade_cfp_<fp>_pos/_neg.safetensors` 命名＋收口清理腿分叉＝**cond_dst（embeddings 保温件）不清、cond_src（output 落盘点）清**；
- **失效与容量回收判据（落盘面增长不可无上界＝硬判据）**：模块级常量三枚（tests 夹具面可 monkeypatch）`CONDCACHE_TTL_S = 259200`（72h）／`CONDCACHE_MAX_ENTRIES = 64`／`CONDCACHE_MAX_TOTAL_B = 8589934592`（8 GiB）；回收腿＝每次 store 后演出（事件驱动）：①索引条目落盘件缺位（isfile 点验）→ 删行；②now−ts > TTL → 删行＋删文件；③条目数 > MAX_ENTRIES 或 Σbytes > MAX_TOTAL_B → 按 ts 最旧 LRU 淘汰至界内；删除＝索引具名点删（禁扫盘三族零新面沿册）；落盘面上界＝64 枚 × 单枚字节受 Σbytes 闸＝**增长有上界＝G-K3 自钉格**；
- 启动清扫＝不做（YAGNI：手删自愈由 isfile 点验腿覆盖；TTL/LRU 事件驱动覆盖增长面）。

### 裁定四＝av 桥号面零改＝DiT 结果缓存语义拒绝白纸不入票

av 桥（切点 LATENT 载荷缓存）承载 DiT 段结果，非 TE 段——对 av 做内容指纹＝DiT 结果缓存＝跨请求复用采样输出＝语义面完全另一回事（等价「同参重提交直接返旧片」），**语义拒绝、白纸不入票**。本票写面虽含 comfy_gateway.py（开关腿/索引腿/tsplit 分派腿），av 号面与 h3 旧账腿以**函数体文本哈希恒等格**反验（G-K6）。

## ② 规格（声明闭集＝本票唯一可写面）

1. `gateway/plugins/comfy_split/split_rules.py`（blob 现钉 `762e5fb63bf554df207c0c7c3b14a8c227bb917c`＝ANCHOR 现算）
   - 新增 `CONDCACHE_FILE_REF_CLASSES` 常量册＋具名纯函数 `cond_fingerprint`（裁定一规格）；
   - `cond_split_info`/`cond_stale`/`apply_cond_t`/`apply_cond_d`/`derive`/`resolve_recipe`/`structure_signature` **本体零改**（指纹＝旁路纯函数＝配方面零扰动：cond 面 recipe **零新增字段**＝fp 不入配方）；
   - **P0 目录闭集零扩**（零新文件申明＝避开 REGCONSUME-2 式扩目裁）。
2. `gateway/plugins/comfy_split/comfy_gateway.py`（blob 现钉 `97b01b3b9eda8524f50181778254341b06929287`＝ANCHOR 现算）
   - 新增 `cond_cache_switch_face()` 装载腿（裁定二形制沿 _split_switch_face 逐字）＋索引腿 `cond_cache_lookup`/`cond_cache_store`（含回收腿·裁定三·锁＋原子写）＋三常量册；
   - `run_generic_tsplit` 内三处分叉：T 提交前（开关开＋fp 在位→查索引：命中＝跳 T 段直落 D 段；未命中＝**预清理腿**＝推定落盘名恰一点删 `os.remove(isfile)` 后提交＝消「指纹名复用 × 原生 counter 自增」的推定名失准＝指纹命名下 `_00001` 推定由构造成立）；搬运段（命中路零执行；未命中路缓存命名＋store）；收口清理腿（缓存条目在位＝cond_dst 不清）；D submit 异常分支清理语义按裁定三随动；
   - 开关缺省 False＝上述全部旁路＝现路字节恒等；
   - 禁改函数体白纸：`_run_h3_three_leg`／`_ab_bridge_paths`／h3 T 段 `conditioning/facade_` + tag 命名段（:1983-2050 区段）——G-K6 文本哈希恒等钉。
3. `gateway/plugins/comfy_split/plugin_declaration.py`（blob 现钉 `e5184650b3ff1ad8e74ad92cea4e0813051b2d13`）＝DECLARATION_ATTACHMENTS 扩一枚＋形状闸（J-1 甲案）。
4. `gateway/plugins/comfy_split/plugin_declaration.json`（ANCHOR 现算 blob＝`b5adb1eef9992679aa2a06b20fe1937a68b58ecb` 起草轮实跑；**差注如实登记**＝parity 册内现钉该枚为 `a4690f0e…`≠ANCHOR 现算值＝在途 INTK-0115 观测卡直修的申报面两节退场笔所改＝其随滚窗在岗＝本票开工轮 P1 钉按「先落者为准后滚者为准」律以开工轮现值现算沿历票口径）＝新增 `"cond_cache": {"value": false}` 节（J-1 甲案）。
5. `tests/selftest_termdom_rename.py`（cond_split 验证臂在册家）新臂只增不减：
   - **F 系指纹格**：F-a 同图双算 fp 字面等；F-b 素材文件改一字节→fp 变；F-c prompt 改一字→fp 变；F-d TE 权重枚名改→fp 变；F-e 未知类素材引扩展名→fp None；F-f 素材缺位→fp None；F-g cond=None 族→fp 不适用（None）；F-h 两图仅 widget 值不同＝structure_signature 恒等而 fp 不等（不复用口径自钉）；
   - **K 系行为格**（夹具面＝monkeypatch `cg._submit`/`cg._wait`/`cg._aux_pick`＋GATEWAY_WORK 指 temp＝P3 子进程环境钉先例）：K-a 同图二投＝第一次 T 提交计数 1＋索引一行＋EMBEDS 两枚；第二次 T 提交计数 **0**、legs 无 ("T",…)、emb 名＝第一次字面等；K-b 素材改字节三投＝T 提交计数 1（必 miss）；K-c 开关 False＝命名前缀面值＝tag 现路＋收口全删（现语义钉）；
   - **R 系回收格**：夹具面 put 条目 > MAX→LRU 淘汰行数＝超出数＋文件删除坐实；TTL 过期＝回收；EMBEDS 件手删→lookup 判缺→store 覆写行；条目数与 Σbytes 双界自钉。
6. `tests/selftest_comfy_split_parity.py`＝P1 四钉（split_rules/comfy_gateway/plugin_declaration.py/plugin_declaration.json）随修口径滚更（开工轮现值现算沿历票随修注句式）＋册头随登注释一行；P0 目录闭集零变（零新文件）。
7. `.collab/returns/engineer/`（施工回执落位）。

**禁动面（零触碰清单）**：av 桥号面语义面（`_ab_bridge_paths` av 分支＋:2069-2071 av save 注入＋h3 旧账 T/D/B 全腿＝G-K6 哈希恒等反验＝DiT 结果缓存语义拒绝白纸）；h3 快速通道（`h3_markers_in`/`_run_h3_three_leg`）；passthrough 判定闸；`plugin_declaration.json` 其余节字节零动（只新增 cond_cache 一枚节）；`registry_face.py`；`gateway_weights.yaml`/`gateway_tiers.yaml`/`gateway_safety_lines.yaml`；配方缓存盘 `split_recipes/**` 零手工触；**B 快照图零触**（RoundAbout `workflows*.json`／`workflows.local/**` 真源只读白纸沿册）；**`models.local.yaml`／真表 `models.yaml` 零触**；**实例进程零触**（零重启零 /free 零申报改动——开关翻转＝文件面改＝热随非重启）；ComfyUI 核心（nodes_cond.py SaveConditioning/ConditioningLoader 落盘加载律只作判据参照零回填）；`data/**`；`monitor/**`；`gateway/collector_proxy.py`；`keyauth.py`；`config.json`；`docs/**`；链上史件零回改、账本零手写。

## ③ 验收标准（全部机械可判·QA 独立跑）

- **G-K1 指纹纯函数格**：selftest_termdom_rename.py 整册 exit 0＝既有臂零回改＋F-a…F-h 全绿（其中 F-h＝「不得复用 structure_signature 口径」自钉）。
- **G-K2 三段腿行为格（腿提交计数＝主判点）**：夹具面 K-a＝**同素材二投＝TE 腿零提交直读落盘件**（第二次 `_submit` 被调集合无 "-T" 后缀 client_id＝计数 0；legs 面 [D,B]；emb 名命中字面等）＋K-b 素材一改＝指纹变必 miss（T 提交计数 1）＋K-c 开关 False 现语义钉；夹具读数件随回执落 `.scratch/TK-FEAT-CONDCACHE-20261218-1/`。
- **G-K3 容量与回收格**：R 系全绿＝落盘面（EMBEDS 保温件＋索引行）增长有上界自钉（条目 ≤MAX、Σbytes ≤MAX_TOTAL_B、LRU/TTL/缺位三回收腿各一击即中）；回收＝索引具名点删坐实（禁扫盘反验＝夹具面零 os.listdir/os.walk/通配符新调用）。
- **G-K4 CONDENSEG 五格零回归点名**：termdom 册 **T12a/T12b/T12c/T12d/T12e 逐名在场读数绿**＋T11a-f H3 系七枚绿（前提＝CONDENSEG 先放行收口＝次序见状态机注；若主理排本票先行，本格改为 CONDENSEG 验收窗对 T12 系五格点名绿＝两序各留一票判＝禁互欠）。
- **G-K5 在册快照离线重放格**：以 `.scratch/BREGSYNC-1217/facade-history-probe.json` 28 枚原图 prompt 面只读重放：derive/cond_split_info 读数**前后逐字节一致**（本票不改判定＝cond 读数零扰动）＋fp 腿对 28 枚逐枚演出：cond 在位枚＝fp 字面值照登（素材可解析时）或 None＋归因；cond=None 两枚（error 直证 sig `a04f072f6f3585d3`/`eb9af02421d3d180`）＝fp 不适用＝天然面外直证；**26 枚零新增红**（28 去 2＝CONDENSEG 票同尺读数对位）。
- **G-K6 零触碰与随滚格**：文本哈希恒等三钉＝`_ab_bridge_paths` 函数体／`_run_h3_three_leg` 函数体／h3 T 段命名区段现算 sha256 与 ANCHOR 值对拍（tests 文本腿形制沿 termdom T-9f src 读腿先例）；`git diff --name-only <本票ANCHOR>..HEAD` ⊆ §② 七件；parity 整册绿（P1 四钉滚更＋P0 计数 16 不变）；现册点名 selftest 族（proxy／registry_consume／consume_legs／switchctrl／termdom／parity／watch_guard_contract）不新增红。
- **G-K7 开关缺省零流量格**：plugin_declaration.json 出厂面值 `"cond_cache": {"value": false}` 入链钉＋夹具面＝开关 False 时 `run_generic_tsplit` 命名前缀＝`"conditioning/facade_" + tag + "_ts"` 字面恒等＋收口全删＝现路字节级不变（上线换码当天现网零流量直证）。

## ④ 边界约束

- **假命中窄面如实登记（只紧不松的反面）**：素材文件**同名换内容**（input 目录内原地替换文件）＋图其余全同＝fp 变（sha256 全量摘要在指纹 blob 内）＝真 miss——此面已由字节摘要闭合；残余＝白名单三类外未知类以 widget 面值引外部文件＝只按名入指纹（名等≠内容等）＝防漂移扩展名腿兜大半＋其余如实登记＝再现另票；fp 96-bit 截断碰撞＝容量 ≤64 规模下概率面登记不追；
- 本票**不承诺**命中率（TE 昂贵≠必命中＝输入面字面全等才命中＝seed 等任何 widget 变即 miss＝用户裁「字面全等」面值兑现＝收口话术禁写「连续出片必然免 TE」）；
- 本票**不触碰** DiT/采样结果复用（裁定四白纸）＝收口话术禁写「结果缓存」；前缀 KV/激活级保温＝tela 域＝ComfyUI 节点面不可表达＝白纸划界；
- TE 非确定性如实宣：同 fp 两次 TE 产物可微差（LLM 生成段）＝缓存＝接受该差＝保温语义本体＝登记不辩；
- H3 旧账三段腿零触＝H3 族不获本收益（白纸面外）；CONDENSEG cond=None 族＝天然面外（G-K5 直证格）；
- 同源引用纪律：指纹三要素真源＝用户裁面值＋closure 现码现读；落盘/加载律真源＝ComfyUI 核心现读（nodes_cond.py SaveConditioning/ConditioningLoader 现读在场＝只指不复写不回填）；两口径签名关系＝票内定义；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔CONDCACHE〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；开关开启（灰度启用）＝另笔人工动作不入本票必判格；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/split_rules.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`、`.scratch/TK-FEAT-CONDCACHE-20261218-1/**`
- path_globs（architect 臂）：**无**（本票零对表读数勘正件＝零 W-1 面）
- deny_globs：`gateway/plugins/comfy_split/registry_face.py`、`gateway_weights.yaml`、`gateway_tiers.yaml`、`gateway_safety_lines.yaml`、`data/**`、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、`docs/**`、`.work/split_recipes/**`、RoundAbout 仓全路径（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/**`＝仓外白纸＝write-guard 射程外靠票面白纸＋G-K6 反验）、ComfyUI 核心其余路径（真源只读）、RoundAbout `models.yaml`／`models.local.yaml`／`workflows*.json`／`workflows.local/**`（B 快照图＋注册表真表白纸点名）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- **在途对位（现册＋任务面板现读·起草轮）**：
  ① `TK-DEFECT-REFWIRE-20261217-1`＝节点4 验收在途（task #79 系）——engineer 臂含 **comfy_gateway.py**＋parity 册＝与本票写域交集两枚；
  ② `INTK-0115`＝直修在途（task #98）——含 **tests/\*\***＋申报面两枚＝与本票写域交集三枚；
  ③ `TK-DEF-CONDENSEG-20261218-1`（draft）——与本票交集＝split_rules.py cond 桥段＋termdom 册＋parity P1 钉＝**同写域两票＝串行**，放行次序归主理排（建议序＝CONDENSEG 先：判定腿补全＝G-K5 重放基线干净＋G-K4 五格在册可点名＝本票验收面更自足；两序皆可行＝主理裁）。
- **放行前核对义务（沿现册登记律）**：本票放行须核 ①REFWIRE 收口笔（comfy_gateway P1 钉滚更落 HEAD）；②INTK-0115 回执＋节点签在场（tests 面关闭）；③CONDENSEG 放行态与次序落字。三核对任一未满足＝本票不入开工窗＝串行闸排程归主理。
- parity P1 同钉多票＝先落者为准后滚者为准＝两票不同窗零互斥（CONDENSEG 先例注逐字承接）。
- 本票写 comfy_gateway.py＝与任何在途同件票天然互斥＝上述 ① 核对即该闸；验收见 av/h3 函数体哈希漂移＝非本票笔＝如实呈。

## 候裁单列（一枚·呈裁不自拍）

- **J-1 灰度开关载体**：甲案（建议）＝申报面附挂节 `cond_cache {"value": false}`＋白名单/形状闸两枚随滚＝沿 split_switch/registry_paths/status_exposure 先例三件套（先例皆经主理裁租约扩目 HU-* 笔在册＝本票同制候主理裁一笔）；乙案＝work_dir 独立开关面文件（零申报面白名单扩目＝但开关真源双载体＝违背条目35「开关真源在申报面」白纸律＝不建议）；丙案＝环境变量（＝非热随＝违背 ≤5s 生效先例面＝不建议）。随裁＝§② 件 3/4 删留。

## 放行登记（票面尾段 append）

（待放行笔）

（功能票 draft·完·待票前复核转正＋租约签注候主理排程·串行闸三核对见状态机注·J-1 候裁一枚在场）

---

## rev-1 段（append 2026-12-18·用户两笔架构裁定落票·append-only·draft v1 正文零改写）

本段三笔＝命名收口／内核-适配两层结构勘正（含内核接口规格与消费者名册）／租约路径集勘正＋验收增格 G-K8。本段与 draft v1 正文冲突处**以本段为准**；正文中把 cond 桥当模块本体的表述由本段白纸勘正（§rev-1 勘正笔），不回头改写。

### rev-1·裁定一＝命名收口

- 模块称谓定名＝**「跨会话输入 hash 缓存命中机制」**——此后收口话术、回执面、后续文书引用该模块时用此名；票头/正文自述称谓随滚（票标题字符串本身不动，见下条）。
- `cond_cache` 降级＝**「ComfyUI 侧首个载体实例名」**而非模块名——申报面附挂节名 `cond_cache`、开关装载腿名、常量前缀 `CONDCACHE_*`、索引路径 `.work/cond_cache/` 均为载体实例面命名（ComfyUI 适配层特定命名面），照旧在岗有效，不受本条更名影响。
- 票号 `TK-FEAT-CONDCACHE-20261218-1` 与全部历史文书引用（票面文件路径、账本登记、回执文件名、`.scratch/` 落位名）**不改写**＝引用不改写律。

### rev-1·裁定二＝模块独立性＝后端无关内核＋后端特定适配层（结构性勘正）

需求真源面（用户裁定照誊）：「一切多模态生成后端可抽象 TE/DiT/VAE 三段」——本模块必须是**后端无关的独立可复用内核**，不绑定 ComfyUI。draft v1 通篇以「三段拆 cond 桥的交接件索引」描述机制＝载体描述当模块本体＝本段结构性勘正比命名收口重。

**内核面（后端无关·消费者无关）＝四要素规格件**：
① **指纹口径**＝输入面内容摘要三要素＝素材字节摘要＋prompt＋编码段（TE）权重/参数面值——内核面只声明「输入面内容摘要」抽象；「素材」在内核面＝「被输入面引用的文件类对象」抽象表述，具体节点类白名单（LoadImage 类）归**适配层名册**；
② **索引体例**＝单文件索引（index.json 类）＋原子写（tmp＋rename 类）＋专属锁；版本键不合＝空索引全 miss 自然重演＝内核律（消费者无关）；
③ **命中语义**＝指纹字面全等＋keys 落盘件存在性点验全中＝命中；不做模糊/部分/近似命中（draft 裁定一该白纸段即内核口径本体，消费者无关）；
④ **回收判据**＝TTL／条目数／总字节三界＋按最后使用时戳 LRU 淘汰＋落盘件缺位点删（draft 裁定三三常量＝内核判据在 ComfyUI 载体的实例值）。

**内核接口规格概要**（细则规格件承载，见租约勘正笔；验收表述＝**「任何三段式后端可实现」**）：
- 指纹函数规格＝纯函数：入＝生成图描述＋编码段子图描述＋**适配层供的素材摘要行清单**；出＝指纹串或 None（＝不可缓存＝「只紧不松」为内核律）；canonical 行构成（面值行/素材摘要行/结构半面行）与 `sha256(全行)[:24]` 截断口径＝内核定义；素材解析（路径语义）与类白名单＝适配层职责，摘要行由适配层算好喂入；
- 索引 schema 规格＝`{"__v__":N}` 版本键＋条目 `{fp: {"keys":{…落盘件名}, "bytes":int, "ts":int, "sig":…}}`（`sig`＝消费者侧图签名关联字段，内核只存不释义不计算）；
- 命中/失效/回收 API 面规格＝`lookup(fp)`→(keys|miss)／`store(fp, keys, bytes)`／`sweep()`（三回收腿）——三面零「生成图」语义与零具体路径语义假设，路径与落盘语义全由消费者注入；存在性点验入参＝适配层提供的谓词/清单。

**适配层（后端特定）登记**＝ComfyUI 分段 cond 桥注入/承接（draft 的 `apply_cond_t`/`apply_cond_d`/`"910%d"` 号面/embeddings 搬运腿/开关装载腿/预清理腿＝全部适配层面）＝**首个消费者**，不是模块本体。draft §② 各件规格在「ComfyUI-cond 桥适配层实现面」内全部有效。

**消费者名册（rev-1 立册）**：

| 消费者 | 状态 | 说明 |
|---|---|---|
| ComfyUI 分段 cond 桥（本票 split_rules.py／comfy_gateway.py 面） | **在册·首个载体** | 本票全实现面＝draft v1 全部规格随滚于该面 |
| tela serve 多实例间（TE 常驻＋跨实例共享同一指纹索引场景） | **用例登记·面外** | 白纸：tela 面写权不在本册＝本票只产出内核接口规格（内核/适配边界清晰到 **tela 适配可另立票照规格接**）＝**不出 tela 工单**；tela 适配可行性核对（跨实例锁、并发可见性、索引载体是否需换共享载体）归后续另票 |

### rev-1·租约路径集勘正

- path_globs（architect 臂）由「无」勘正为增一枚：`data-defs/cond-cache-kernel-spec.md`＝**内核规格件落点**（本面可写·本席产出）。规格件本体由本席在放行轮/开工前轮落盘＝本轮遵前置指令「只写票不动代码不动租约」＝租约未实例化、规格件未写，路径先入票内租约段随签注滚。
- path_globs（engineer 臂）零变：代码内核仍落 `split_rules.py` 随件（P0 目录闭集零扩沿册）——但函数命名/注释以**消费者无关口径**写：`cond_fingerprint` 等名可保留载体实例名，docstring/注释必分述「内核面语义」与「ComfyUI 适配层语义」两层；`CONDCACHE_FILE_REF_CLASSES` 白名单常量在代码注释中归位为「适配层名册」条目（其规格归属＝规格件适配层名册节；物理落位仍随件 split_rules.py＝随件律不改结构归属表述）。
- draft 租约段其余条目（deny_globs／engineer 臂各枚）零变。

### rev-1·验收格增一格（G-K8·内核规格自洽格）

- **G-K8 内核规格自洽格**：内核面零 ComfyUI 特有假设泄漏——
  ① 规格件 `data-defs/cond-cache-kernel-spec.md` 内核定义各节零 ComfyUI 特定项（LoadImage 类白名单、embeddings/conditioning 路径、`"910%d"` 号面等**只允许出现在点名「适配层名册/示例」的节**）＋含验收表述「任何三段式后端可实现」字面在位；
  ② 代码面内核段（split_rules.py 指纹/lookup/store 核心腿）注释与命名零「模块本体＝cond 桥」式表述，ComfyUI 特定项以适配层名册归位标注；机械判点＝tests 文本腿点名内核三腿函数体内 `"LoadImage"`/`"embeddings"`/`"conditioning/"` 字面引用数对拍（白名单引用仅允许出现在适配层入参构造腿＝`cond_fingerprint` 若按规格改收素材摘要行清单，则内核腿该字面引用应为 0；若主理排期保留 draft 裁定一原形制＝常量暂居随件＝本格②以注释归位＋规格件①为主判，代码重构不强压本票＝如实两态判据）。
- G-K1…G-K7 零改；G-K8 与 G-K1 F-h（口径分离自钉）互不重叠。

### rev-1·draft v1 表述白纸勘正笔（正文不回头改）

- 票头与 §①「把三段拆 cond 桥的交接件索引从'一 pid 一 uuid'接成'内容指纹'」＝**首个载体（ComfyUI cond 桥）的实例描述**，非模块本体定义——模块本体＝rev-1 裁定二内核面四要素；
- draft 裁定一「落 split_rules.py 随件」／裁定二附挂节载体／裁定三索引路径与三常量＝ComfyUI 适配层实现选择（载体实例面）；其中**指纹三要素、字面全等命中语义、三界回收判据本身＝内核口径**，draft 各段为其现承载文字，效力随滚；
- 票标题「cond 桥内容指纹缓存」＝历史字符串保留（引用不改写律）＝后续引用该机制的正式称谓＝「跨会话输入 hash 缓存命中机制」。

（rev-1·完·J-1 候裁一枚仍在岗·租约段 architect 臂已随 rev-1 勘正待 B2 实例化·待票前复核转正）

---
## 放行登记（主理笔 2026-12-18 11:4x）
- 判定＝**放行**（同份票前复核＝可放行；rev-1 内核-适配边界判据 G-K8 两态皆机检确认）。
- 次序落字＝本票施工排在 TK-DEF-CONDENSEG-20261218-1 收口之后（G-K4 五格点名依赖）。
- J-1 落字＝已裁＝甲案（申报面附挂节 cond_cache value:false 出厂缺省）。
- 随附补项钉值：
  - S-4 钉态＝G-K8②钉**态乙**（保留 draft 裁定一原形制＋注释归位＋规格件①主判，不强压代码重构）；内核三腿名钉死＝`cond_fingerprint`／`cond_cache_lookup`／`cond_cache_store`（执行窗不自选）。
  - S-5 租约扩目确认＝declaration 两枚（plugin_declaration.py/.json）入 engineer 臂 path_globs 实例化；parity P1 随滚沿「先落者为准后滚者为准」。
  - S-6 注释性锚点勘注＝apply 面 load 注入行现读 :569（票头 :568 系一行漂，非验收钉值）。

# 节点4 独立验收判词 · TK-FEAT-CONDCACHE-20261218-1（跨会话输入 hash 缓存命中机制·载体一＝ComfyUI cond 桥内容指纹缓存）

- 席位＝QA 审计席 qa-concache-n4b（独立窗·新鲜眼睛·不采信施工回执自判）
- 验收对象＝施工笔 `f912c12`（开工锚 `2ec6c16`）＋随滚笔 `3b07b79`（AC-1 规格件勘正）＝HEAD
- 判据真源＝票面 §③ G-K1~G-K10（rev-1/rev-2 随滚＋J-1 甲／J-2 甲／S-4 态乙放行登记落字面值）
- 解释器＝`C:/Work/ComfyUI-cu130/python/python.exe`（全程独立复跑）
- QA 读数件留档＝`.scratch/TK-FEAT-CONDCACHE-20261218-1/qa/`（gk1-termdom.out／gk6-*.out×6／qa_gk5_replay.py＋qa_gk5_replay_old.json＋qa_gk5_replay_new.json＝28 枚双跑独立重放／diff 两枚／锚码两枚）
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔；本席零 git add／零 commit（走账归主理）

## 〇、输入面核对（前置）

- `git diff --name-only 2ec6c16..f912c12` ＝ 8 件＝§② 写域七件＋回执一枚＋规格件落位一枚＝⊆ 授权面（无越界件）✓
- `git diff --name-only f912c12..HEAD`（3b07b79）＝仅 `data-defs/cond-cache-kernel-spec.md`＋`.collab/architect/…内容稿-v1.md`＝随滚笔授权面内 ✓
- 规格件落位＝现读 sha256 前8 `76efb63b`＝票面 AC-1 勘正后现值＝与内容稿现读**逐字节恒等**（sha 全值一致＝`76efb63bd2114c5e…2265cbd`）✓
- 工作区＝HEAD 干净（仅未跟踪杂物 `gateway/plugins/.work/`＝零入链）✓

## 一、逐格读数表（全部本席独立复跑）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **G-K1** | termdom 册整册 exit 0＋F-a~F-h 逐名绿＋既有臂零回改 | exit 0＝**109 passed, 0 failed**；F-a/F-b/F-c/F-d/F-e/F-f/F-g/F-h 逐名点名绿（F-h＝widget-only diff 下 structure_signature 恒等而 fp 变＝口径独立自钉）；`git diff --numstat`＝termdom 册 **+639/−0**＝只增不减白纸坐实 | **绿** |
| **G-K2** | K-a 二投 T 提交计数 1→0／legs 无 ("T",…)／emb 名字面等＋K-b 素材一字节改必 miss＋K-c 开关 False 现语义钉 | K-a1 首发 T 计数 1＋索引一行＋缓存根两枚 `facade_cfp_` 保温件；K-a3 二投 **T 计数 0**＋`job2.legs` 无 ("T",…)＋D 注 ConditioningLoader 名＝首发缓存件名字面等；K-a4 命中路 D 提交时点 embeddings 两枚瞬时件在位（直读直证）；K-a5 收口删尽 embeddings／缓存根保温在位；K-b 素材一字节改＝T 计数 1（必 miss）；K-c 前缀字面恒等 `conditioning/facade_<tag>_ts[_ts_neg]`＋收口全删＋缓存根零文件零索引行 | **绿** |
| **G-K3** | R 系回收格全绿＋禁扫盘反验 | R-a LRU（行数≤MAX＋最旧件删）／R-b TTL／R-c 缺位点删＋覆存自愈／R-d Σbytes 双界／R-e 块内零扫盘族＋R-f 字面全等＋前缀 miss＝全绿；禁扫盘独立反验＝`git diff 2ec6c16..f912c12 -- gateway/plugins/comfy_split/` 全部新增行 grep `os.listdir|os.walk|os.glob|glob.glob|fnmatch|import glob`＝**零新调用**（exit 1 无匹配）；`shutil.disk_usage`＝单路径 stat 族＝票面注记放行口径吻合 | **绿** |
| **G-K4** | T12a-e 五枚＋T11 系七枚逐名点名绿 | T12a（widget-True）/T12a（widget-absent）/T12b/T12c/T12d/T12e 逐名在场绿；T11a/T11b/T11b2/T11b3/T11c/T11d/T11e/T11f 绿（H3 系七枚含 b2/b3 变体）；前提 CONDENSEG 已收口（b6bfac9）＝次序注兑现 | **绿** |
| **G-K5** | 28 枚快照离线重放＝derive/cond_split_info 前后逐字节一致＋fp 逐枚照登对回执对拍 | 本席独立两跑（开工锚 2ec6c16 旧码 vs HEAD 新码各 28 枚）＝recipe_json/cond_json/sig/why 四字段 mismatch **0**＝前后逐字节一致直证；分布＝why: ok 23／no-exec-sampler 4／multi-sampler 1＝cond 在位 5／cond=None 18／no-sampler 4／multi 1＝与回执 5/18/4/1 吻合；fp 逐枚字面照登 5 枚（e76aa69ae37d70ae9d823e74／d01045865530a655bfb71028 ×2／f3c6a07b0ad24e39ff6e1fb9／e0d8c7215f43e47ae819ed88）＝与施工读数件 `gk5-final-replay-with-fp.json` **fp 字面 mismatch 0**；两枚 error 直证 sig `eb9af02421d3d180`/`a04f072f6f3585d3` 在场＝fp 不适用＝天然面外 ✓；26 枚零新增红 | **绿** |
| **G-K6** | diff ⊆ 写域＋三枚禁动函数体哈希恒等＋点名 selftest 族不新增红 | diff 面见 §〇 ✓；三枚哈希本席独立对拍（锚码 vs HEAD 现码现算）＝`_ab_bridge_paths` `1099936ccf334947…`／`_run_h3_three_leg` `ab56ef6812084858…`／h3 命名段 `fe43862ac6e7b9e9…`＝**锚值与登记件 gk6-anchor-hashes.json 逐一恒等 IDENT**；点名族独立复跑＝proxy 94/94 exit 0＋registry_consume 46/0＋consume_legs 17/17＋switchctrl 23/0＋parity 55/0（P0 计数 16 不变钉在位）＋watch_guard_contract 22/0＝零新增红；parity P1 四钉随修注在位（旧→新 hash 对＋json 旧钉漂移差注沿「先落者为准后滚者为准」律） | **绿** |
| **G-K7** | 出厂 `cond_cache:{"value":false}` 入链钉＋开关 False 命名前缀字面恒等腿 | `git show f912c12:…json` 现读 `"cond_cache":{"value":false}`＋`"cond_cache_cap":{"value":0}` 入链 ✓；K-c0 申报缺省面直读 False／0＋K-c1 装载腿答 False 零写申报＋K-c 前缀字面恒等＋收口全删＝现路字节级不变三钉齐 | **绿** |
| **G-K8** | ①规格件 Part A 六字面 grep 全 0＋验收表述在位（现值 76efb63b）②态乙三腿字面读数 | ①本席独立 grep：Part A（§1–§8 行域）`LoadImage/embeddings/conditioning//910%d/GATEWAY_WORK/safetensors`＝**全 0**＋「任何三段式后端可实现」×3 在位＋现值 sha 前8 `76efb63b`＝票面现值 ✓（§〇 照誊行一枚 `conditioning/`＝非 Part A 域＝回执边界如实注成立）；②三腿函数体内三枚 ComfyUI 特定字面读数＝**全 0**（cond_fingerprint/cond_cache_lookup/cond_cache_store 各自对拍）＋适配层名册常量在位＝态乙两态读数兼得 | **绿** |
| **G-K9** | 水位三场 | 场景一＝首读低水位→sweep 驱逐一行（`rows==["fpb","fpc"]`＋最旧 `w_fpa` 文件删坐实）→复读→存下；场景二＝拒存日志行 `condcache refuse-store @fp=` 字面在位＋该发 T 提交 1＋legs 含 D／B＝**拒存与任务 success 并存**＋缓存根零增长（`not os.listdir(CONDCACHE_ROOT)`）；场景三＝`disk_free→None`→现 tag 命名＋T 照常＋缓存面零触；need 含 SAFETY_PAD＝C-4「待存体积＋安全垫」字面吻合 | **绿** |
| **G-K10③** | 28 枚重放零扰动＋段识别逐枚归因＋i2v/r2v/mref 三枚点名 | 零扰动＝G-K5 双跑 mismatch 0 复用直证（latent 面只读旁路＝新码 derive/cond 前后恒等）；三枚点名本席独立扫 B 快照（哈希对读数件吻合：i2v `014c1805…`／r2v `ed2801b9…`／mref `b43f0723…`）＝**独立 VAEEncode* 族读数三枚各 0**＋LoadImage 面 i2v 1／r2v 2／mref 4 枚＝与回执点名读数吻合＝「encode 内化于 MiniMaxH3* wrapper」读数成立；①②跨票预留登记（载体二实装票）＝票面白纸＝不判载体二可行性 | **绿** |

## 二、重点审查面结论（不只看绿）

1. **只紧不松律全路**：五型 None 出口清单化（①cond/闭包缺位③素材缺位/不可读④未知类扩展名防漂移⑤IO 异常＝机检落地＋拒存降级＝日志行＋现 tag 路＋任务零扰动并存亲验✓）；`fork① disk_free None→cfp=None` 预检＝与主理裁（rev-2 C-3 缺位不猜＋只紧不松白纸承面）语义吻合✓；命中路键集不合/复制半途中断＝具名删已复制瞬时件降级＝只紧不松✓。
2. **回收四界上界闭合**：条目数（R-a）／TTL（R-b）／缺位点删（R-c）／Σbytes∩有效 cap（R-d）各击各验✓；索引 tmp＋os.replace 原子写＋专属锁 `_CONDCACHE_LOCK` 独立沿 _ADMIN_WRITE_LOCK 先例✓；`__v__` 不合＝空索引全 miss 自然重演✓。
3. **开关 False 直证强度**：命名前缀字面恒等＋收口全删＋缓存根零触三钉＋K-c0/K-c1 装载面两钉＝直证充分✓（唯模块级 makedirs 建空目录一项＝见 O-3）。
4. **回执如实登记七项逐项定性**：①json 旧钉漂移随修注在位（parity 册头＋行内差注）＝沿律成立；②fork①＝主理已裁采＝代码语义吻合；③refuse need 含 PAD＝C-4 字面吻合；④键集对拍＋复制中断具名删＝代码在位；⑤§〇 照誊行一枚 `conditioning/`＝Part A 域外＝边界注如实；⑥夹具多垫桩（_aux_pick/gauge）＝零触生产判定面；⑦G-K10 读数 0＝本席独立扫吻合——**七项全部定性为如实登记，无一项构成偏差违例**。
5. **话术红线**：回执＋代码注释面 grep「必然免」＝0／「结果缓存」正面表述＝0（票面禁语两族均未出现）；收口称谓用「跨会话输入 hash 缓存命中机制」✓。
6. **DiT 结果缓存语义拒绝（裁定四）**：av 桥号面/`_ab_bridge_paths`/`_run_h3_three_leg`/h3 命名段三枚哈希恒等反验＝零触坐实✓。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否另薄票）

- **O-1（注释-实现窄差）**：`cond_fingerprint` docstring 声明五型 None 出口含「②素材引用节点面值非字符串/不可解析→None」，实现未拦此型（白名单类节点非字符串面值＝不产 F 行也不返回 None，fp 照常出值）。实测＝`image:123` 图 fp 出值。票面裁定一未立该出口为判据格＝F/K/R 系全绿不涉；风险面＝ComfyUI 现实中 image widget 面值非 str 几无可能＝**申报面自洽性微差**＝建议一行修（白名单类非 str 素材键→None）随后续薄票。
- **O-2（真实 API 形制假阴面）**：ComfyUI 前端/直提 API 图的 LoadImage 常带 `upload:"image"` 按钮面值＝本实现将白名单类节点**全部 str 面值**当素材路径解析→`input/image` 缺位→fp=None＝该枚不可缓存（降级现路＝任务零扰动＝只紧不松安全面成立，但载体一对该类图永不命中）。现网证据面＝28 枚历史快照 LoadImage 全为单键形制＋网关代码零注入 upload 键＝**当前生产路未见触发**；B 快照模板面确有 upload 字段（i2v 等三枚）＝若上游直提带 upload 图则 miss。建议＝后续薄票把白名单类素材键改「具名键族」（image/audio/mask）只解析在册键。
- **O-3（空目录创建面）**：`CONDCACHE_ROOT` 模块级 `os.makedirs`＝网关进程起跑即建缓存根空目录（开关 False 也在）＝G-K7「现路字节级不变」在写文件面成立（K-c 钉＝目录零内容零索引），目录面新增一枚空目录＝如实登记不构成违例。
- **O-4（G-K10 读数口径命名含混）**：施工读数件 `gk10-latent-face-readonly-probe.json` 的 `encode_family_nodes` 字段实装含 `MiniMaxH3*ToVideo` wrapper 类名（8 枚在位＝VAEEncode* 字面族 4＋wrapper 4）＝本席按字面 `VAEEncode*` 族扫＝4 枚＝分布不同但归因结论一致（点名三枚各 0 吻合）；字段名与内容口径不合＝**载体二实装票引用该读数时须对口径**＝登记防误导。

## 四、缺陷开出

**0 枚**。O-1/O-2 为观察项级（零验收格红＋零任务面风险＋现网无触发证据），是否合并开一修薄票归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论

**节点4 独立验收＝通过**（G-K1~G-K10 十格全绿＝逐格读数如上表；G-K10 ①②跨票预留沿票面白纸＝本票在岗③绿）。观察项四枚随件。后续＝节点5 签字集／节点6 full-rollout 另笔走账＝主理排；灰度开启（cond_cache.value→true）＝另笔人工动作不入本票。

（判词完·qa-concache-n4b·2026-12-18）

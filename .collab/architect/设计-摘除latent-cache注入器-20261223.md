# 设计：摘除 latent cache 直连解码旁路注入器

- 起草席位：架构席 `injector-removal-arch`（只做设计＋开票，不写生产代码）
- 开端读数：ANCHOR＝`025f4ce`（`git rev-parse --short HEAD` 现读，工作区 tracked 文件干净）
- 施工票：`.collab/tickets/TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1-latent-cache-injector-removal.md`（与本设计一一对应）
- 裁定来源：用户已拍板（主理人转达，不得重新征询）：停用 facade latent cache 注入器——`LoadLatent` / `LoadMiniMaxH3AVLatentCache` 直连解码旁路不得再被注入进投宿主的图。用户原话：「为什么上游会知道你分段的事情？你把这种东西告诉上游，不是噪声吗？现在就因为这些噪声导致投送一直出问题！」
- 锚点纪律：以下全部行号为起草轮现读 `comfy_gateway.py`（7280 行）／`split_rules.py`（1252 行）／`plugin_declaration.json`（184 行）／`cond_split.py`／`split_graphs.py` 所得，非凭提示转抄。

## 〇、一句话结论

摘除面＝**仅「命中缓存后向投宿主图注入直连解码节点」这一步**（两枚注入器：`9012` LoadLatent 命中路与 `9005` LoadMiniMaxH3AVLatentCache 空 latent 旁路；外加 ditout 命中路的 `b_path` 按名替换旁路）。**不是**删缓存子系统：指纹判定（`latent_fingerprint`／`ditout_fingerprint`）、落盘写入（`SaveLatent 9011` 叠注＋`reflatent_cache_store`／`ditout_cache_store` 扣押腿）、索引（`index.json`）全部保留，开关仍可读，未来删本体另票。摘除后命中缓存的任务一律回落为**正常段内生成**（A/D 段照常提交、照常采样、照常过桥喂 B），缓存只写不读。

## 一、现状：注入路径清单（文件:行，现读）

### 1.1 注入器总表（按「注入进宿主图的节点」计）

| # | 注入节点 | 载体/家族 | 注入点（文件:行） | 触发条件 | 命中后宿主图形态 |
|---|---|---|---|---|---|
| I-1 | `9012` `LoadLatent`（`CACHE_CLASSES["img"]["load"]`） | 载体二 reflatent（encode 子树 latent 命中） | `comfy_gateway.py:2132-2151`（`run_generic_ab` 命中路：`ag["9012"]` 构造＋`lseg["consumers"]` 全量重接＋`ag.pop(encode)`） | `bridge=="img"` 且 `reflatent_switch_face()` 且 `reflatent_cache_lookup(lfp)` 命中且复制到 `COMFY_IN` 成功（:2088-2108） | A 图整段 encode 子树摘除，采样器直接吃 `9012` 从缓存文件读 latent |
| I-2 | `9011` `SaveLatent`（`CACHE_CLASSES["img"]["save"]`） | 载体二 reflatent（未命中路落盘写入） | `comfy_gateway.py:2152-2162`（`elif lat_face:`） | 同开关开且 fp 在位但未命中 | A 图叠 `9011` 吃 `[encode_nid, 0]`，落 `Latent/facade_lfp_<fp>_enc_00001_.latent`；提交后 :2260-2284 搬运进缓存根 `facade_lfp_<fp>_enc.latent` 并 `reflatent_cache_store` |
| I-3 | ditout 命中路 `b_path` 按名替换（无新节点号，借用 `apply_b` 的 `load_id` 注入） | 载体三 ditout（D 段产出命中） | `comfy_gateway.py:2048-2079`（`run_generic_ab`）与 `:3399-3430`（`run_generic_tsplit`） | `bridge=="img"` 且 `ditout_switch_face()` 且 `ditout_cache_lookup(dfp)` 命中且复制到 `COMFY_IN` 成功 | A/D 段整段零提交，直落 `_ab_leg_b`；B 图由 `split_rules.apply_b`（`split_rules.py:1061-1079`）注入 `recipe["load_id"]` 类 `LoadLatent`，`latent` 输入＝缓存保温件文件名 `facade_dfp_<fp>.latent` |
| I-4 | `9005` `LoadMiniMaxH3AVLatentCache` | H3 旧账三段腿（空 latent 旁路） | `cond_split.py:258-260`（`build_dv`：`g[LOAD_EMPTY]`）＋重接 `:269-271` | H3 标记图走 `_run_h3_three_leg`（`comfy_gateway.py:3512`） | D 图直接从 `CACHE_DIR/<tag>_empty.safetensors`（T 段 `9003` SaveMiniMaxH3AVLatentCache 产出）读空 latent，省去 D 图内重建空 latent 的原节点链 |
| I-5 | `9003` `SaveMiniMaxH3AVLatentCache`（空 latent 写入侧） | H3 旧账三段腿 | `cond_split.py:245-247`（`build_t`） | 同 I-4 | T 图把 producer 的 slot-1 空 latent 落盘为 `<tag>_empty.safetensors` |

> 注：I-5 是 I-4 的写入配对，不单独构成「上游可见的分段内部结构」泄漏加重项，但 I-4/I-5 成对存在；本设计对 H3 腿的处置见 §2 刀 D（默认保留写入、摘旁路读，理由见 §2.4）。

### 1.2 桥本身（分段主干，零触——明确不在摘除面）

- 通用链过盘桥：`split_rules.apply_a`（`split_rules.py:1048-1058`，注入 `recipe["save_id"]` 类 `SaveLatent`／`SaveMiniMaxH3AVLatentCache`，`filename_prefix`＝`Latent/facade_<tag>_ab`，`comfy_gateway.py:1967-1982` `_ab_bridge_paths`）与 `apply_b`（`split_rules.py:1061-1079`，注入 `recipe["load_id"]` 类 `LoadLatent`／`LoadMiniMaxH3AVLatentCache`）。
- H3 旧账 D→V 桥：`comfy_gateway.py:3611-3614`（`dg["9001"]` `SaveMiniMaxH3AVLatentCache`，`cache_path`＝`<tag>_av.safetensors`）＋ `split_graphs.py:137-162` `build_b`（`LoadMiniMaxH3AVLatentCache` 吃 `av_cache`）。
- **边界**：这两处桥是分段主干的「过盘交接」，A 段产出、B 段消费是分段执行本身的必要形制，本票零触。用户裁定摘除的「注入器」特指 **latent cache（跨会话保温缓存）命中时的直连解码旁路**，即 I-1、I-3、I-4；I-2 是缓存写入叠注，随 I-1 的「只写不读」处置一并保留（见 §3）。`_bridge_cid`／`_submit_cid` 同值律（`comfy_gateway.py:4284-4305`）零触，`client_id` 不改名（`facade-bridge-<host>` 保留）。

### 1.3 保温件前缀族（缓存根内，零触落盘、零触索引）

| 前缀 | 载体 | 落位（现读） | 写入点 |
|---|---|---|---|
| `facade_lfp_` | 载体二 reflatent | `REFLATENT_ROOT`＝`env.work_dir()/cache/reflatent_cache`（`comfy_gateway.py:2329`） | `comfy_gateway.py:2269-2270`（`_REFLATENT_KEEP_PREFIX` :2338） |
| `facade_dfp_` | 载体三 ditout | `DITOUT_ROOT`＝`env.work_dir()/cache/ditout_cache`（`comfy_gateway.py:2641`） | `comfy_gateway.py:2237-2238`、`:3481-3482`（`_DITOUT_KEEP_PREFIX` :2650） |
| `facade_cfp_` | 载体一 cond_cache | `CONDCACHE_ROOT`＝`env.work_dir()/cache/cond_cache`（`comfy_gateway.py:2944`） | `comfy_gateway.py:3301-3302`（`_COND_EMBED_PREFIX` :2953） |

`facade_cfp_`（cond_cache）不在本票射程：它喂的是 `ConditioningLoader`（`911x` 节点按 embeddings 名回填），不含 `LoadLatent`／`LoadMiniMaxH3AVLatentCache` 直连解码旁路。按用户原话「LoadLatent / LoadMiniMaxH3AVLatentCache 直连解码旁路不得再被注入」字面边界，cond_cache 载体一零触（若后续要摘，另票）。

### 1.4 开关与申报面现读

- `plugin_declaration.json:145-156`：`reflatent_cache.value=true`（:146）、`ditout_cache.value=true`（:152）；`cond_cache.value=true`（:140）零触。开关装载腿 `reflatent_switch_face()`（`comfy_gateway.py:2342`）／`ditout_switch_face()`（:2654）为 mtime 守卫形制，缺省 False。
- 指纹判定纯函数：`split_rules.latent_segment_info`（:357）／`latent_fingerprint`（:403）／`ditout_fingerprint`（:531）——调用点闭集已核实：`latent_*` 仅 `comfy_gateway.py:2090/2092` 一处（`run_generic_ab`）；`ditout_fingerprint` 仅 `:2049` 与 `:3400` 两处。摘除注入后指纹函数失去调用点，**保留函数体**（不删，见 §2 刀 E），避免删本体票与本票互相咬。

### 1.5 调用链影响面（穷举）

| 调用链 | 现走注入器？ | 摘除后 |
|---|---|---|
| `run_split` → `run_generic_ab`（无 cond 配方，两腿） | 是：I-1（reflatent 命中）、I-3（ditout 命中）、I-2（未命中写入） | 命中路回落正常 A 段生成；写入路保留 |
| `run_split` → `run_generic_tsplit`（有 cond 配方，三腿） | 是：I-3（ditout 命中，tsplit 分叉 :3399-3430） | D 段照常提交生成；T 段 cond_cache 分叉零触 |
| `run_split` → `_run_h3_three_leg`（H3 标记图） | 是：I-4/I-5（空 latent 旁路） | 见 §2 刀 D：默认摘 I-4 读旁路、保 I-5 写入，D 图回落原节点链重建空 latent |
| `run_passthrough`（整图直投兜底） | 否：整图原样投，零注入 | 零触 |
| `split_graphs.build_b`（H3 V 段） | 是：`LoadMiniMaxH3AVLatentCache` 吃 `av_cache` | **零触**——这是分段主干桥（§1.2），非缓存命中旁路 |

音乐链与视频链分界：`find_bridge`（`split_rules.py:689-702`）按 `detect_cut_payload` 推导的切点载荷型与 `CACHE_CLASSES` 的 `save_payload` 字面对拍选族——`LATENT`→`img` 族（`SaveLatent`/`LoadLatent`），`MINIMAX_H3_AV_LATENT`→`av` 族（`SaveMiniMaxH3AVLatentCache`/`LoadMiniMaxH3AVLatentCache`）。纯音频/音乐图切点载荷为 `LATENT`，走 img 族，即 I-1/I-3 的射程；双流 H3 视频图切点载荷为 `MINIMAX_H3_AV_LATENT`，走 av 族，走 H3 旧账三段腿，即 I-4 的射程。两条链的注入器在不同函数里，须分刀摘（见 §2）。

## 二、摘除形制（逐刀）

设计裁定：**代码摘除为主，开关关断为辅**。只关 `reflatent_cache.value`／`ditout_cache.value` 不足以兑现裁定——代码里的注入路径仍在，开关一旦被热改回 true 噪声即复活；且 H3 空 latent 旁路（I-4）根本没有开关。反过来，只摘代码不动申报面，开关 true 仍在但无代码消费，属「死开关」，须在票内裁定是否改申报面（见 §2.5）。两刀同票，代码刀是主刀，申报刀是收口刀。

### 刀 A：reflatent 命中路注入摘除（`comfy_gateway.py:2081-2151`）

1. 删除 `run_generic_ab` 内 `if bridge == "img" and reflatent_switch_face():` 整段（:2088-2111）：`latent_segment_info`／`latent_fingerprint` 调用、`reflatent_disk_free` 读数、`reflatent_cache_lookup` 命中判定、保温件 `copyfile` 到 `COMFY_IN`、`latent_hit`／`lat_mid`／`lat_dst`／`lat_face` 变量的命中半。
2. 删除命中路 `if latent_hit:` 整块（:2132-2151）：`ag["9012"]` 构造、`lseg["consumers"]` 重接、`ag.pop(encode)`、悬空入边清理。
3. **保留未命中路写入叠注**（:2152-2162 `elif lat_face:` 段及 :2260-2284 搬运段）——但 `lat_face` 的赋值点（:2109-2111）随命中判定一起删，故写入叠注须改挂：改为在 `bridge == "img" and reflatent_switch_face()` 开关开且 fp 可算时直接叠注 `9011`（不做 lookup、不做复制）。即「只写不读」：写入面保留，读取面全灭。
4. `_reflatent_ab_clean()`（:2113-2124）随之简化：`lat_dst` 恒空（不再有 input 当发件），仅清 `9011` output 推定名件；清理语义对缓存根保温件仍零触。
5. 函数体内 `lseg`／`lfp` 变量的用途收敛为「写入叠注判定」：`lseg` 仍需 `latent_segment_info` 定位 encode 节点（`9011` 吃 `[encode, 0]`），`lfp` 仍需 `latent_fingerprint` 命名保温件。**指纹函数保留调用**（仅用于写入命名），不再用于命中判定。

### 刀 B：ditout 命中路旁路摘除（`comfy_gateway.py:2045-2079` 与 `:3396-3430`）

1. `run_generic_ab`：删除 `ditout_hit` 判定块（:2048-2063）与命中早返块（:2065-2079）。删除后 `dfp` 变量保留为「写入扣押判定」：`if bridge == "img" and ditout_switch_face():` 仍算 `ditout_fingerprint`（仅供 :2236 扣押腿写入），不再 `ditout_cache_lookup`、不再 `copyfile` 到 `COMFY_IN`、不再 `b_path` 按名替换、删除 `dout_keep_dst` 清单。
2. `run_generic_tsplit`：同形删除（:3399-3414 判定块与 :3415-3430 早返块）；`dfp` 保留供 :3480 扣押腿写入。
3. 扣押腿（`comfy_gateway.py:2227-2252`、`:3473-3496`）零触：A/D 段提交成功后把切点 save 桥落盘件复制进缓存根 `facade_dfp_<fp>.latent` 并 `ditout_cache_store`——写入保留，读取摘除。

### 刀 C：H3 空 latent 旁路摘除（`cond_split.py:245-271`）

1. `build_t`：删除 `g[SAVE_EMPTY]`（:245-247）——T 图不再落 `<tag>_empty.safetensors`。
2. `build_dv`：删除 `g[LOAD_EMPTY]`（:258-260）及 `latent_targets` 重接（:269-271）——D 图不再读空 latent 缓存文件；`latent_targets` 的消费者恢复吃原图内空 latent 产出节点（即 `build_dv` 的 `_t_member_ids` 摘除集之外保留的原节点链：`EmptyMiniMaxH3LatentAV` 等在册源，`split_rules.py:88-92` `NESTED_AV_LATENT_SOURCES`）。
3. `_run_h3_three_leg`（`comfy_gateway.py:3553-3572`）：`9003` 一致性校验腿（读 `th["outputs"]["9003"]["cache_path"]` 对拍 `empty_cache`）随 `9003` 退场一并删除；`:3677` 收口清理清单去掉 `empty_cache`；`build_dv` 调用签名去掉 `empty_cache` 参（:3595）。
4. `build_dv` 的 `empty_cache` 形参删除后，`cond_split.py` 内 `SAVE_EMPTY`／`LOAD_EMPTY` 常量（:42）退场。
5. **风险点（须在票内白纸）**：D 图回落原节点链后，空 latent 产出节点是否在 D 段 `_t_member_ids` 摘除集之外——起草轮现读 `build_dv` 摘除集＝`_t_member_ids(graph, producer)`（T 成员），空 latent 产出器若在 T 成员集内则 D 图回落后悬空。工程师席施工时须先用 `tests/selftest_comfy_split_parity.py` 的 H3 夹具验证 `validate_quiet`（`split_rules.py:1125-1134`）零悬空；若悬空，刀 C 的正解是把空 latent 产出器从 T 摘除集豁免（沿 `VAE_REQUIRED_PRODUCERS` 豁免形制，`cond_split.py:227`），而非恢复旁路。此为刀 C 唯一候验证点，见票 §②-3。

### 刀 D：申报面裁定（`plugin_declaration.json:145-156`）——**改**

裁定：**将 `reflatent_cache.value` 与 `ditout_cache.value` 由 `true` 改为 `false`**，`cap` 两节字节零动（:149-150、:155-156），`cond_cache` 两节零触。理由：

1. 代码摘除后开关已无消费点，但申报面留 `true` 会误导运维「缓存命中仍在服务」并诱发后续误开；改 `false` 与代码事实一致，符合「申报面即事实面」沿册。
2. `reflatent_cache`／`ditout_cache` 的开关装载腿（`reflatent_switch_face`／`ditout_switch_face`）**保留函数体**（刀 A/刀 B 的写入叠注仍读开关），故改申报面不产生死代码——写入面仍受开关控制，运维可关写入。指纹函数保留调用同理。
3. 备选「只摘代码、不改申报面」被否决：死开关 `true` 残留是噪声源的第二形态，且 parity 册（`tests/selftest_comfy_split_parity.py:280-290`）已在册钉住 `false→true` 换值历史，改回 `false` 是回滚到出厂态而非新裁，零新增候裁。
4. 本票**不**改 `split_switch`（:137）、`samecard_gate`（:158）等其他申报节。

### 刀 E：指纹函数与缓存本体保留（零触白纸）

以下全部**保留函数体、保留调用（写入侧）或保留函数体待删本体票**：

- `split_rules.py`：`CACHE_CLASSES`（:64-70）、`latent_segment_info`（:357）、`latent_fingerprint`（:403）、`ditout_fingerprint`（:531）、`find_bridge`（:689）、`apply_a`（:1048）／`apply_b`（:1061）——均保留。
- `comfy_gateway.py`：`reflatent_cache_lookup`／`reflatent_cache_store`（:2541／:2564）、`ditout_cache_lookup`／`ditout_cache_store`（:2855／:2878）、各 `*_switch_face`／`*_cap_face`／`*_disk_free`／`_effective_cap`／索引读写腿／回收四腿——全部保留。`reflatent_cache_lookup`／`ditout_cache_lookup` 摘除调用后变为无调用点函数，**本票不删**（删本体另票，含索引文件与缓存根清理）。
- `cond_split.py`：`build_t` 的 `SAVE_COND`（:242）保留；仅 `SAVE_EMPTY`／`LOAD_EMPTY` 退场。

### 刀 F：测试册滚更

- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉随 `comfy_gateway.py`／`split_rules.py`／`cond_split.py` 字节变化现值现算滚更（沿册形制，旧→新对注）；头注 :449-450「命中摘 encode 子树＋LoadLatent 9012 注入／未命中 SaveLatent 9011 叠注」与 :462-464 ditout 分叉描述随动改写为「只写不读」语义；增格：`9012`／`9011` 命中路不存在的机械钉（见 §四验收钉）。
- `tests/selftest_termdom_rename.py`：若其夹具引用 `9005`／`SAVE_EMPTY`／`LOAD_EMPTY`，随刀 C 滚更；起草轮 grep 未见该册含 reflatent/ditout 命中钉（仅 bridgecid/termdom 册命中关键词），工程师席施工时复核。
- `tests/selftest_bridgecid_gateface.py`：`_bridge_cid`／`_submit_cid` 同值律零触，本册零动。

## 三、命中后回落行为（摘除后）

摘除后「命中」概念在代码层面消亡：`reflatent_cache_lookup`／`ditout_cache_lookup` 不再被调用，缓存根内已有保温件**不再被读取**。回落行为逐链：

| 链 | 摘除前命中 | 摘除后（恒定） |
|---|---|---|
| 通用两腿（`run_generic_ab`） | A 段 encode 子树摘除、`9012` 读缓存 latent，采样器直吃缓存 | A 段完整提交：encode 子树照常执行、采样器照常采样、`apply_a` 注入的切点 `SaveLatent`（`recipe["save_id"]`）照常落盘搬运进 `COMFY_IN`，B 段 `apply_b` 注入的 `LoadLatent`（`recipe["load_id"]`）照常读当发桥文件。开关开时另叠 `9011` 写入保温（只写不读） |
| 通用三腿（`run_generic_tsplit`） | D 段整段零提交，直落 B 段读 `facade_dfp_<fp>.latent` | D 段照常提交：`apply_a`＋`apply_cond_d` 产物照常采样、切点桥落盘搬运、扣押腿照常写 `facade_dfp_<fp>.latent`（只写不读） |
| H3 三段腿（`_run_h3_three_leg`） | D 图 `9005` 读 `<tag>_empty.safetensors` 空 latent | D 图回落原节点链重建空 latent（`EmptyMiniMaxH3LatentAV` 等在册源），其余 T→D→V 三段零触 |
| 整图直投（`run_passthrough`） | 无注入 | 无注入（零触） |

**性能语义声明**：摘除后重复图不再省算（encode 子树与 D 段每次重算）。这是裁定兑现的直接代价，须在回执中如实登记「缓存命中加速面退场」；缓存写入面保留是为了不破坏未来删本体票的灰度观察窗口与写入侧指纹统计面，写入本身零宿主图噪声（`9011` 叠注是 A 图内节点，仍在宿主图内可见——见 §五风险 R-1）。

## 四、存量缓存处置

- **保留不读**：`cache/reflatent_cache/`（`facade_lfp_*`＋`index.json`）与 `cache/ditout_cache/`（`facade_dfp_*`＋`index.json`）存量保温件与索引**全部保留**，摘除后无代码读取它们（lookup 调用点已删），自然成为只读死库存。
- **不清理、不删索引**：本票不做存量清理（删本体另票时一并处理，含索引失效与缓存根目录处置）。理由：保留存量可供删本体票前的回归对照（删前/删后指纹与写入面行为比对）；清理动作属数据迁移面，维护票准入四判据（无数据迁移）要求本票不碰。
- **清理工具点名**：现有 `condcache_purge_tool.py`（`gateway/plugins/comfy_split/`）仅服务 `cond_cache`（`facade_cfp_`），**不在本票射程**，零触。若未来删本体票需要 reflatent/ditout 清理工具，另立工具票；本票不新建清理工具。
- **开关关断与存量关系**：`plugin_declaration.json` 改 `false` 后，写入叠注（`9011`）与扣押腿亦停写（开关读点保留），存量即冻结不再增长；若运维需要「只关读、留写」，可热改回 `true`（写入面随之恢复，读取面无代码可复活）——这是代码摘除相对纯关开关的优势。

## 五、验收钉（QA 独立复验，可执行）

1. **宿主图全文 grep 计数＝0**：对施工后 `comfy_gateway.py` 全文 grep `"9012"` 与 `CACHE_CLASSES\["img"\]\["load"\]` 命中路构造——计数＝0；`ditout_cache_lookup`／`reflatent_cache_lookup` 在 `comfy_gateway.py` 的调用点计数＝0（函数定义保留，调用删除）。
2. **H3 旁路计数＝0**：`cond_split.py` 全文 grep `SAVE_EMPTY`／`LOAD_EMPTY`／`LoadMiniMaxH3AVLatentCache` 计数＝0；`comfy_gateway.py` grep `9003` 一致性校验段计数＝0。
3. **写入面保留钉**：`comfy_gateway.py` grep `reflatent_cache_store` 调用点＝1（:2279 段）、`ditout_cache_store` 调用点＝2（:2247、:3491 段）、`ag["9011"]` 构造点＝1；`split_rules.py` grep `def latent_fingerprint`／`def ditout_fingerprint` 各＝1。
4. **桥主干零触钉**：`split_rules.py` `apply_a`／`apply_b` 函数体哈希恒等（施工前/后 `git diff` 该区段零行）；`comfy_gateway.py:4284-4305` `_bridge_cid`／`_submit_cid` 零 diff；`_ab_bridge_paths`（:1962-1982）零 diff。
5. **申报面钉**：`plugin_declaration.json` grep `"reflatent_cache"` 段 `value`＝`false`、`"ditout_cache"` 段 `value`＝`false`；`cap` 两节值＝0 零 diff；`git diff --stat` 仅 `plugin_declaration.json`／`comfy_gateway.py`／`cond_split.py`／`tests/*` 四类文件。
6. **自测全绿钉**：`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_bridgecid_gateface.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致）；新增格直证：构造命中夹具（伪造 index 命中）调 `run_generic_ab` 路径时 `9012` 不在提交图、`_submit` 调用次数与未命中路相等（段内生成恒定）。
7. **H3 悬空钉**：`build_dv` 产物 `validate_quiet`（`split_rules.py:1125`）对 H3 夹具返回 `[]`（刀 C 唯一候验证点，见 §2 刀 C-5）。

## 六、风险与回滚

| # | 风险 | 影响 | 缓解 |
|---|---|---|---|
| R-1 | `9011` SaveLatent 写入叠注仍在 A 图内（开关开时），宿主 `/history` 仍可见 `facade_lfp_<fp>_enc` 前缀件 | 分段内部信息仍有残留泄漏（但非直连解码旁路，非用户裁定射程） | 本票按「只写不读」保留写入；若用户后续裁定写入叠注亦摘，另票（删本体票时一并） |
| R-2 | 命中加速面退场：重复图每次重算 encode 子树与 D 段，GPU 时间上升 | 性能回落 | 裁定兑现代价，已在 §3 声明；回执如实登记 |
| R-3 | 刀 C 空 latent 回落悬空（空 latent 产出器在 T 摘除集内） | H3 图提交红 | §2 刀 C-5 豁免形制预案＋验收钉 7 前置验证；悬空未解前不合入 |
| R-4 | `reflatent_cache_lookup`／`ditout_cache_lookup` 成无调用点死函数 | 代码债 | 本票不删（删本体另票）；票内登记死函数名单 |
| R-5 | 开关改 `false` 与写入面联动：写入停写，缓存根冻结 | 存量不再增长（预期内） | 运维可热改回 `true` 恢复写入，读取面无复活路径（代码已摘） |

**回滚**：本票全部改动为代码删除＋申报面布尔值回滚，`git revert` 单提交可整票回滚（缓存本体与索引零触，存量文件未动，回滚后注入器即恢复）。无数据迁移、无 schema 变更、无宿主配置变更（宿主侧 ComfyUI 实例零触）。

## 七、边界约束（本设计不做）

- 不删缓存子系统本体（指纹函数、lookup/store、索引、回收腿、缓存根目录）——删本体另票。
- 不动 `cond_cache`（载体一，`facade_cfp_`）——不在 `LoadLatent`／`LoadMiniMaxH3AVLatentCache` 直连解码旁路射程内。
- 不动分段主干（`apply_a`／`apply_b` 桥、`_ab_bridge_paths`、`run_split` 分派、`run_passthrough`）。
- 不动 `_bridge_cid`／`_submit_cid` 同值律与 `client_id` 命名。
- 不改 `docs/`、不写生产代码（本件为设计件，施工由工程师席按票执行）。
- 刀 C 的空 latent 豁免形制（若验收钉 7 触发）须在施工回执中登记，不得静默扩大摘除集。

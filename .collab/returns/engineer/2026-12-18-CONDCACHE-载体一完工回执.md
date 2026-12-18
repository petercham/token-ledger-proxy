# 完工回执·TK-FEAT-CONDCACHE-20261218-1 载体一施工（回流四型＝完成）

- 席位＝工程师 eng-concache（engineer 臂租约 776e48b5＋补目 52fcc2f8）
- 开工锚＝`2ec6c16`（〔搬桶卫生笔〕＝本票派发前 HEAD）
- 完工 commit＝本回执随施工单 commit 入链（该 commit hash 以 `git log --format=%H -1 -- .collab/returns/engineer/2026-12-18-CONDCACHE-载体一完工回执.md` 复核；正文带 blob 滚值四对＋测试计数）
- push＝未做（票面纪律）；MANIFEST/账本/票面/docs＝零触

## 一、七件 diff 摘要

**A. `data-defs/cond-cache-kernel-spec.md`（新建）**＝`.collab/architect/cond-cache-kernel-spec-内容稿-v1.md` 字节照录（cp 落笔＝sha256 `1ef692990aa4e5ddbc65cd2646f99391a38db360a15ee7bfde0e3f207da45a7d` 与内容稿现读逐字节一致；§5.1 勘正未落＝照录最新值如实注）。

**B. `gateway/plugins/comfy_split/split_rules.py`（blob 7adcb7c9→fb2a150d·775→902 行）**＝新增 `CONDCACHE_FILE_REF_CLASSES`（LoadImage/LoadAudio/LoadImageMask 适配层名册）＋`CONDCACHE_MEDIA_SUFFIXES`＋`_condcache_file_digest`＋纯函数 `cond_fingerprint(g, cond)`：canonical 行制＝面值行 `V|`／素材摘要行 `F|<原面值>|<sha256hex>|<字节数>`／结构半面行 `S|nid|class_type|edges`（限 closure 内），`sha256("\n".join(sorted(lines))).hexdigest()[:24]`；五型 None 出口（cond/闭包缺位、素材不可解析、素材缺位/不可读、未知类面值以素材扩展名结尾、IO 异常）＝只紧不松。既有六函数（`cond_split_info/cond_stale/apply_cond_t/apply_cond_d/derive/resolve_recipe/structure_signature`）本体字节零改；注释头分述内核面/适配层两层（S-4 态乙）。

**C. `gateway/plugins/comfy_split/comfy_gateway.py`（blob e33b9e07→d4536c4d）**＝`run_generic_tsplit` 前插入 rev-CONDCACHE 块：常量册 `CONDCACHE_TTL_S=259200 / CONDCACHE_MAX_ENTRIES=64 / CONDCACHE_MAX_TOTAL_B=8589934592 / CONDCACHE_SAFETY_PAD_B=4294967296 / CONDCACHE_VERSION=1`；缓存根 `GATEWAY_WORK/cache/cond_cache/`（J-2 甲案）；`cond_cache_switch_face()`／`cond_cache_cap_face()`（mtime 守卫＋last-good＋print-once 沿 `_split_switch_face` 逐字同制·cap 非负整数闸 bool 拒）；`cond_cache_disk_free()`（`shutil.disk_usage` 单路径 stat）；`cond_cache_effective_cap()`＝`max(0, min(free−SAFETY_PAD, MAX_TOTAL_B))`（cap=0 自动派生）；索引腿 `_condcache_index_load/_save`（`{"__v__":1,"entries":…}`·tmp+os.replace·专属锁）；回收四腿 `_condcache_sweep_locked`（缺位点删→TTL→条目数→Σbytes∩cap·LRU ts 最旧）；`cond_cache_lookup`（字面全等＋isfile 点验＋ts 刷新）／`cond_cache_store`（前置水位→sweep→复读→仍不足拒存一行归因降级→过检查写行→sweep）／`_condcache_presweep_presubmit`。`run_generic_tsplit` 三处分叉：①T 提交前 lookup＝命中零 pick/submit/wait/gauge＋复制保温件入 embeddings 当发瞬时件（部分复制失败＝具名删已复制件降级）·未命中＝缓存命名 `facade_cfp_<fp>` ＋预清理腿＋标准 T 腿；②搬运段＝命中零执行·未命中 copy→缓存根保温＋store（拒存＝删 keep）；③收口清理腿＝只清 cond_src+cond_dst（embeddings 瞬时件），缓存根保温不清。开关 False＝现路字节级不变。**av 桥号面／`_ab_bridge_paths`／`_run_h3_three_leg`／h3 T 段命名区段零触**（G-K6 哈希恒等反验在册）。

**D. `plugin_declaration.json`（raw f95f721d·LF blob 0d2000b7）＋`plugin_declaration.py`（blob e5184650→23a97c6a）**＝json 新增 `"cond_cache":{"value":false}`＋`"cond_cache_cap":{"value":0}`（其余节字节零动）；py＝DECLARATION_ATTACHMENTS 扩两枚＋check_shape 两闸（value 应布尔／应非负整数 bool 拒）沿 split_switch 同制。

**E. `tests/selftest_termdom_rename.py`（846→约1480 行·只增不减）**＝t13 指纹格 F-a~F-h／t14 行为格 K0·K-c0·K-c·K-c1·K-a1~a5·K-b＋G-K9 三场（monkeypatch `cg._submit/_wait/_aux_pick/cond_cache_disk_free`＋四界常量垫点）／t15 回收格 R-a~R-f／t16 静态格（G-K6 三枚 ANCHOR sha 钉＋G-K8② 三腿字面读数＋白名单常量在位＋S-a/S-b 形状闸＋G-K8① 规格件读数）；main() 挂四臂；既有臂零回改。

**F. `tests/selftest_comfy_split_parity.py`**＝P1 四钉现值现算滚更（各钉前插 rev-CONDCACHE 随修注含旧→新 hash 对）＋册头随登一行；P0 计数 16 不变。

**G. 完工自检**＝见下三、四节；夹具读数件落 `.scratch/TK-FEAT-CONDCACHE-20261218-1/`（gitignored 不落链）。

## 二、全部测试读数（解释器＝C:/Work/ComfyUI-cu130/python/python.exe）

| 册 | 读数 | exit |
|---|---|---|
| selftest_termdom_rename | **109 passed, 0 failed** | 0 |
| selftest_comfy_split_parity | **55 passed, 0 failed**（P0 计数 16 不变） | 0 |
| selftest_proxy | 94/94 PASS | 0 |
| selftest_registry_consume | 46 passed, 0 failed | 0 |
| selftest_consume_legs | 17 checks, 17 green, 0 red | 0 |
| selftest_switchctrl | 23 passed, 0 failed | 0 |
| selftest_watch_guard_contract | 22 passed, 0 failed | 0 |

现册点名 selftest 族＝零新增红。

## 三、G-K1~K10 逐格自判

- **G-K1 指纹纯函数格＝自判过**：termdom 整册 exit 0＝既有臂零回改＋F-a~F-h 全绿（F-h＝widget-only diff 下 `structure_signature` 恒等而 fp 变＝口径独立律自钉）。
- **G-K2 三段腿行为格＝自判过**：K-a1 首发 T 计数 1＋索引一行＋缓存根两枚 `facade_cfp_` 保温件；K-a3 二投 **T 计数 0**＋legs 面无 ("T",…) 行＋D 注缓存件名字面等；K-a4 命中路 embeddings 瞬时件在位（直读直证）；K-a5 收口删尽 embeddings、缓存根保温在位；K-b 素材一字节改必 miss＝T 计数 1；K-c 开关 False 现语义钉（前缀字面恒等 `conditioning/facade_<tag>_ts[_neg]`＋收口全删＋缓存根零触）。夹具读数在 termdom 输出件。
- **G-K3 容量与回收格＝自判过**：R-a LRU（行数≤MAX＋最旧件删）／R-b TTL／R-c 缺位点删＋覆存自愈／R-d Σbytes 双界／R-e CONDCACHE 块零扫盘族 token 反验（`os.listdir/os.walk/os.glob/glob.glob/import glob` 零新面；`shutil.disk_usage`＝单路径 stat 族如实注）／R-f 字面全等＋前缀 miss。
- **G-K4 CONDENSEG 五格零回归点名＝自判过**：T12a/T12b/T12c/T12d/T12e 逐名在场绿＋T11a-f（含 T11b2/b3）H3 系七枚绿。
- **G-K5 在册快照离线重放格＝自判过**：`.scratch/BREGSYNC-1217/facade-history-probe.json` 28 枚只读重放＝derive/cond_split_info 前后**逐字节一致**（`gk5-final-replay-with-fp.json`）；fp 逐枚照登＝cond 在位 5（fp 字面值登册）·cond=None-ok 18·no-sampler 4·multi 1；cond=None 两枚 error 直证（`eb9af02421d3d180`／`a04f072f6f3585d3`）＝fp 不适用＝天然面外直证；26 枚零新增红。
- **G-K6 零触碰与随滚格＝自判过**：t16 三枚函数体 sha256 与开工锚 ANCHOR 对拍绿（`_ab_bridge_paths=1099936c…`／`_run_h3_three_leg=ab56ef68…`／h3 命名段=fe43862a…，锚值在册 `gk6-anchor-hashes.json`）；parity 整册绿（P1 四钉滚更＋P0 16 不变）；点名 selftest 族不新增红；`git diff --name-only 2ec6c16..HEAD` ⊆ §② 写域＝commit 后复验读数随本回执尾段。
- **G-K7 开关缺省零流量格＝自判过**：json 出厂面值 `"cond_cache":{"value":false}` 入链钉＋K-c0（申报缺省面 False 直读）＋K-c1（缺场面装载腿答 False 零写申报）＋K-c 开关 False 命名前缀字面恒等＋收口全删＝现路字节级不变。
- **G-K8 内核规格自洽格＝自判过（态乙口径）**：①规格件 §1–§8 域内 `LoadImage/embeddings/conditioning//910%d/GATEWAY_WORK/safetensors` grep 全 0＋「任何三段式后端可实现」字面 ×3 在位（§〇 用户裁照誊行含一枚 `conditioning/`＝非 Part A 节，如实注）；②内核三腿函数体内三枚 ComfyUI 特定字面引用读数全 0＋适配层名册常量 `CONDCACHE_FILE_REF_CLASSES` 在位＝**两态读数：态甲（重构后内核腿）未走＝本票按 S-4 态乙＝注释归位＋规格件①主判，读数全 0 同格兼得**。
- **G-K9 磁盘水位格＝自判过**：场景一＝首读低水位→sweep 驱逐一行→复读足→存下（驱逐行数＝超出数坐实）；场景二＝驱逐后仍不足→拒存日志行 `condcache refuse-store @fp=…`＋该发走现 tag 路（T 提交 1＋D/B legs）＋任务 success 并存＋缓存面零增长；场景三＝`cond_cache_disk_free` 返回 None→不可缓存（现 tag 命名＋任务照常＋缓存面零触）。
- **G-K10 ref latent 格＝③在岗自判过·①②跨票预留如实注**：28 枚重放 derive/cond 逐字节一致（latent 面只读旁路零扰动）＋段识别读数逐枚照登（`gk10-latent-face-readonly-probe.json`：img 桥候选段在位 8 枚／无 encode 段 20 枚各归因；h3 枚 0）＋**i2v/r2v/mref 三枚点名**（`gk10-bsnapshot-i2v-r2v-mref.json`：三枚 API 格式图内独立 `VAEEncode*` 节点＝**各 0**＝latent encode 内化于 `MiniMaxH3ImageToVideo/ReferenceToVideo/AddGuide` wrapper；素材面 LoadImage 在位＝i2v 1 枚／r2v 2 枚／mref 4 枚＝载体二识别面读数在册）。①同素材二投 encode 零提交、②一帧改必 miss＝随载体二实装票兑现＝本票登记预留（票面 rev-2 白纸）。

## 四、blob 滚值四对＋规格件 sha

| 件 | 旧 | 新 |
|---|---|---|
| split_rules.py | 7adcb7c9 | fb2a150d |
| comfy_gateway.py | e33b9e07 | d4536c4d |
| plugin_declaration.py | e5184650 | 23a97c6a |
| plugin_declaration.json | 册内旧钉 a4690f0e | 0d2000b7（LF 态·工作区 raw f95f721d＝CRLF 态由 parity 双态并收） |

规格件＝`data-defs/cond-cache-kernel-spec.md` sha256 `1ef692990aa4e5dd…45a7d`（与内容稿逐字节一致）。

## 五、如实登记项（偏差与在册漂移）

1. **json P1 旧钉漂移**：parity 旧钉 a4690f0e ≠ 开工 ANCHOR blob b5adb1ee（INTK-0115 在途改申报面未随滚 P1＝仓内既有漂移）＝按「先落者为准后滚者为准」以开工轮现值现算滚至 0d2000b7，随修注登记差注。
2. **fork① `disk_free() is None → cfp=None` 预检**＝票面值面外最小实现承接（G-K9 场景三在 tsplit 面的落点）＝呈报待裁认可。
3. **refuse-store 判定 need 含 SAFETY_PAD**＝写入前按「现用＋该发＋安全垫」计需＝配置值不豁免安全垫口径沿内核。
4. **命中路键集对拍**＝`set(hit)==set(refs)` 否则判缺降级；复制半途中断＝具名删已复制瞬时件再降级＝只紧不松。
5. **规格件 §〇 含一枚 `conditioning/`**＝用户裁照誊行语境（非 Part A 内核定义节）＝G-K8① 判据域（§1–§8）内全 0，边界如实注。
6. **测试夹具较票面三枚多垫准入/计量腿**（`_aux_pick`/gauge 桩）＝夹具面行为＝不改生产判定面。
7. **G-K10 三枚 B 快照图内独立 encode 节点读数＝0**＝载体二识别面（img 桥候选段）在 28 枚历史快照内 8 枚在位；三枚点名快照系 API 格式 wrapper 内化面＝读数照登不判载体二可行性（归载体二票）。

## 五之附·投递前对账槽行登记（缺槽行如实登记＝非静默投递）

本回执及本票交付件所引主张＝件内自证读数面（测试输出＋哈希对拍＋diff 摘要）＝本票链上**无 claim-commitment-governance claim 登记表实例件**（`.collab/` 现读无该件＝本席未立＝票面未立该工序格）＝「投递前对账」槽行**缺位**＝按席位义务如实登记缺槽行例外清单于此随件，不静默投递。若主理判本票需补立登记表＝随修票另笔。

## 六、写域复验

`git diff --name-only 2ec6c16..HEAD`（完工 commit 后跑）＝六改＋一新建＋一本回执＝⊆ §② 七件写域＋`.collab/returns/engineer/`；`.scratch/`（gitignored）与 `gateway/plugins/.work/`（未跟踪杂物）零入链＝逐文件 add。

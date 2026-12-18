# 完工回执·TK-FEAT-REFLATENT-20261218-1 载体二施工（回流四型＝完成）

- 席位＝工程师 eng-reflatent（engineer 臂租约 b31131a4＝写域七件级现枚随件零扩目）
- 开工锚＝`9591c65`（〔REFLATENT-QA三签〕＝本票派发前 HEAD·票面登记值）；开工段内另有架构三签追签笔 `fdde8de`（非本席工件＝见六、写域复验两读数）
- 完工 commit＝本回执随施工单 commit 入链（该 commit hash 以 `git log --format=%H -1 -- .collab/returns/engineer/2026-12-18-REFLATENT-载体二完工回执.md` 复核；正文带 blob 滚值四对＋测试计数＋G-L 自判）
- push＝未做（票面纪律）；MANIFEST/账本/票面/docs＝零触（沿 CONDCACHE 载体一先例＝换码上线归四段部署另票）

## 一、七件 diff 摘要

**A. `gateway/plugins/comfy_split/split_rules.py`（blob fb2a150d→ca941e8b·884→1104 行）**＝载体二识别腿＋指纹腿：四常量册 `LATENT_ENCODE_CLASSES={VAEEncode,VAEEncodeTiled}`／`REFLATENT_FILE_KEY_FACES`（LoadImage:image／LoadImageMask:image／LoadAudio:audio／LoadVideo:file＝具名键族点名＝O-2 整改臂＝upload 键按普通 V 行不入摘要）／`REFLATENT_VIDEO_SUFFIXES`（.mp4/.mov/.webm/.mkv/.avi）／`REFLATENT_MEDIA_MAX_B=2147483648`（§10 面值＝载体二实例名落码＝规格件命名漂移勘正候修票另笔）；`_reflatent_fv_line`＝FV 逐帧行（J-1 甲案＝PIL `ImageSequence` 经 **stdlib `importlib`** 惰性软装载＝P2 白纸 import 闭包 {aiohttp,yaml} 零扩目＝装载失败/零帧＝None）；`latent_segment_info(g, sampler)`＝段识别（切点 latent_image 入边源类∈闭集；closure 随机面零在场判＝is_sampler 引用承继＋具名 "seed" 键判据；consumers 全量重接面＋carve＝closure−共享装载双留沿 cond 面先例）；`latent_fingerprint(g, lseg)`＝canonical 行制 V/F|FV/S 三族＋`sha256[:24]`；六型 None 出口清单化（RG-1 承继）。**落位注**＝块插于 `is_sampler` 之后（G-L6 `_sbody` 哈希窗口＝col-0 注释行会被吸入前函数窗口＝两枚落位由哈希窗口约束驱动＝一次返工如实注）。既有全部函数本体零改（cond 族/`_condcache_file_digest`/`structure_signature`/`derive`/`resolve_recipe`＝十五枚哈希钉反验在册）。

**B. `gateway/plugins/comfy_gateway.py`（blob d4536c4d→f7b03ea4·6258→6257→…行随件）**＝九腿**代码分立实例**（载体一形制逐字复制）：`reflatent_switch_face`/`reflatent_cap_face`（mtime 守卫＋last-good＋print-once）／`reflatent_disk_free`（shutil 单路径 stat）／`reflatent_effective_cap`（cap=0 自动派生）／`_reflatent_index_load/_save`（`{"__v__":1,…}`＋tmp+os.replace＋专属锁 `_REFLATENT_LOCK`）／`_reflatent_sweep_locked`（回收四腿：缺位点删→TTL→条目数→Σbytes∩cap·LRU）／`reflatent_cache_lookup`（字面全等＋isfile 点验＋ts 刷新）／`reflatent_cache_store`（§5.4 前置水位→sweep→复读→仍不足拒存一行归因 `reflatent refuse-store @fp=…`→写行→sweep）；常量册 `REFLATENT_TTL_S/MAX_ENTRIES=64/MAX_TOTAL_B=8GiB/SAFETY_PAD_B=4GiB/VERSION=1`＋缓存根 `GATEWAY_WORK/cache/reflatent_cache/`＋`_REFLATENT_KEEP_PREFIX="facade_lfp_"`。`run_generic_ab` 三处分叉＝①A 提交前（开关开＋段在位＋fp 在位→lookup：命中＝carve 摘除＋`9012` LoadLatent 按 consumers 重接＋保温件复制 input 根 flat 当发瞬时件，复制失败＝判缺降级现路照常；未命中＝`9011` SaveLatent 叠注吃 `[encode,0]`＋推定名 `Latent/facade_lfp_<fp>_enc`＋预清理腿复用 `_condcache_presweep_presubmit` 调用体零改）＋`_reflatent_ab_clean`（A submit 异常/兜底分支＝只清 output 件＋input 当发件不清缓存根保温）；②A `_wait` 后搬运段＝`_ab_save_face(ah,"9011")` 具名 FileLocator 直读（禁扫盘）→缓存根具名重命名 `facade_lfp_<fp>_enc.latent`（J-2 甲案同制）→store（拒存＝删 keep）；③收口清理腿＝`lat_dst+lat_out` 删尽、缓存根保温不清。**`_run_h3_three_leg`／`run_generic_tsplit`／`_ab_bridge_paths`／`_ab_save_face`／cond 全腿零触**（G-L6 钉反验）。REF 块落位＝`run_generic_ab` 后、CONDCACHE 头前（`_condcache_presweep_presubmit` 哈希窗口约束＝一次返工如实注）。

**C. `plugin_declaration.json`（LF blob 0d2000b7→b720d86c·raw CRLF f3159f17）＋`plugin_declaration.py`（blob 23a97c6a→34716728）**＝json 新增 `"reflatent_cache":{"value":false}`＋`"reflatent_cache_cap":{"value":0}`（其余节字节零动）；py＝`DECLARATION_ATTACHMENTS` 扩两枚＋check_shape 两闸（value 应布尔／应非负整数 bool 拒）沿 cond_cache 闸逐字同制。

**D. `tests/selftest_termdom_rename.py`（1485→2185 行·只增不减）**＝t17 L 系（RL0·L-a·L-a2 多消费者形制·L-b·L-c·L-d·L-e·L-f·L-g 口径独立·L-h1 FV 行形制帧数/宽高/fps/mode 面值直证·L-h2 GIF 改一帧 fp 变·L-i 段识别四型＋seed 防御判）／t18 行为格（GL-c0·GL-c1·GL-c 开关 False 现路字节恒等＋缓存根零触；GL-a1 首发 encode 在场＋9011 前缀字面＋索引一行＋保温一枚；GL-a2 二投 encode 类零在场＋9012 注入＋consumers 重接字面＋carve 摘净；GL-a2b input 件 A 提交时点在位直证；GL-a3 收口 input 删尽保温在位；GL-b 一字节改必 miss；GL-d1 upload 键形制载体二 fp 非 None＝O-2 闭合；GL-d2 载体一 cond_fingerprint 现态假阴如实注＝白纸承接；RG-1 四型＝超限 None／mp4 解码失败 None／盘读数 None 不可缓存／拒存并存）／t19 GL-f 回收七格（LRU·TTL·缺位自愈·Σbytes 双界·禁扫盘文本反验·lookup 字面全等·G-L9 场景一水位回收复读存下）／t20 静态格（G-L6 十五枚函数体 sha256 全值入册＋RS-a/RS-b 形状闸＋G-L4 载体一 37 点名在场零红点名臂）；main() 挂四臂；既有臂零回改。

**E. `tests/selftest_comfy_split_parity.py`**＝P1 四钉现值现算滚更（各钉前插 rev-REFLATENT 随修注含旧→新 hash 对）＋册头随登一行；P0 计数 16 不变；P2 import 闭包零扩目（importlib＝stdlib 根）。

**F. 完工自检**＝见下二、三节；夹具读数件落 `.scratch/TK-FEAT-REFLATENT-20261218-1/`（gitignored 不落链＝`rl_gk5_replay.py`／`rl_gk5_replay_old.json`／`rl_gk5_replay_new.json`／`rl-gk10-attribution-summary.json`／`split_rules_anchor_9591c65.py`）。

## 二、全部测试读数（解释器＝anaconda＝aiohttp 3.8.5＋PIL 9.4.0 在册基座）

| 册 | 读数 | exit |
|---|---|---|
| selftest_termdom_rename | **146 passed, 0 failed**（＝基线 109＋新 37 格） | 0 |
| selftest_comfy_split_parity | **55 passed, 0 failed**（P0 计数 16 不变） | 0 |
| selftest_proxy | 94/94 PASS | 0 |
| selftest_registry_consume | 46 passed, 0 failed | 0 |
| selftest_consume_legs | 17 checks, 17 green, 0 red | 0 |
| selftest_switchctrl | 23 passed, 0 failed | 0 |
| selftest_watch_guard_contract | 22 passed, 0 failed | 0 |

现册点名 selftest 族＝零新增红。

## 三、G-L1~L9 逐格自判

- **G-L1 指纹纯函数格＝自判过**：termdom 整册 exit 0＋既有臂零回改＋L-a~L-i 全绿（L-g＝structure_signature 恒等而 fp 变＝口径独立自钉；L-h FV 行制四面值入行＋GIF 改一帧 fp 变；L-i 四型各判＋seed 防御判）。
- **G-L2 命中＝encode 零提交＝自判过（主机械判点）**：GL-a1 首发 A 图 encode 类节点在场＋9011 叠注（filename_prefix 字面 `Latent/facade_lfp_<fp>_enc`）＋索引一行＋缓存根保温一枚；GL-a2 二投 A 图 `LATENT_ENCODE_CLASSES` 类节点**零在场**＋9012 LoadLatent 在场（latent 值＝保温件名字面等）＋7/6 双消费者入边重接 `[9012,0]` 字面＋carve 节点摘净；GL-a2b input 根当发件 A 提交时点在位直证；GL-a3 收口 input 删尽＋缓存根保温在位。
- **G-L3 一帧改必 miss＝自判过**：GL-b 素材一字节改三投→encode 复现＋9011 新 fp 叠注；视频面 G-L3 闭合于 L-h2（GIF 改一帧→fp 变＝指纹层直证；行为层 miss 由指纹层 fp 变经 GL-b 同路机械承继＝两态分明如实注）。
- **G-L4 载体一十格零回归点名＝自判过**：t20 点名臂＝F-a…F-h／K 系全枚／G-K9 三场／R-a…R-f／T11a-f／T12a-e 37 枚逐名在场全绿＋整册 0 failed（基线 109 枚零回改）。
- **G-L5 28 枚重放零扰动格＝自判过**：`rl_gk5_replay_old/new.json`（old＝锚 `9591c65` 码面独立重放）＝28/28 derive/cond_split_info/structure_signature/cond_fingerprint 读数**逐字节一致**；与母票读数件对拍＝gk5（sig/why/fp）28/28＋gk10（sig）28/28；latent 段识别归因照登＝**独立 encode 族在位 4／收窄可命中 2（447c1349 fp=1fd7949aafe30cbe3bee7f40／0eed2cb8 段在位 fp=None＝LoadVideo mp4 解码失败 J-1 甲案白纸）／wrapper 内化 4／无 encode 20**（与票 §①-1 面值逐项吻合；8c8e0d95＝ReferenceLatent 注入型面外注在册；463c2038＝VAEEncodeAudio 表外白纸面外）。
- **G-L6 零触碰与随滚格＝自判过**：t20 十五枚函数体 sha256 **全值**与票面 ANCHOR 起草轮现算值 15/15 恒等（cond 三腿＋`_condcache_*` 七枚＋`_condcache_file_digest`＝调用复用体恒等；`_ab_bridge_paths`/`_run_h3_three_leg`/`run_generic_tsplit`＝h3/av/tsplit 零触）；parity 整册绿（P1 四钉滚更＋P0 16 不变）；点名 selftest 族零新增红；写域复验两读数随六节。
- **G-L7 开关缺省零流量格＝自判过**：json 出厂面值两节入链钉（GL-c0）＋GL-c1 缺场面装载腿答 False 零写申报＋GL-c 开关 False A 提交图与现路 `apply_a` 字节恒等（零 9011/9012）＋缓存根零文件零索引。
- **G-L8 O-2 具名键族格＝自判过**：GL-d1 upload 键形制 LoadImage（image＋upload 两键）→载体二 fp 有效非 None（假阴闭合直证）；GL-d2 载体一 `cond_fingerprint` 同夹具现态 None 如实注（白纸承接母票转登＝零改零回归＝候名 REFPARSE-CONDCACHE-1 薄票不撤）。
- **G-L9 回收与水位格＝自判过**：GL-f1 LRU 界／GL-f2 TTL／GL-f3 缺位点删＋覆写自愈／GL-f4 Σbytes 双界／GL-f5 REFLATENT 块禁扫盘三族文本反验／GL-f6 lookup 字面全等／GL-f7＝场景一（首读低→回收→复读→存下·驱逐行数＝超出数坐实）；场景二＝RG-1-4（refuse-store 日志行＋A/B 腿并存＋缓存根零增长）；场景三＝RG-1-3（读数 None→现路字节恒等＋任务照常＋缓存面零触）。
- **RG-1（QA 质量属性审计签补格）＝自判过**：四型 None 出口点名格在 t18 具名在岗（RG-1-1 超限／RG-1-2 mp4 解码失败／RG-1-3 盘读数 None／RG-1-4 拒存降级并存）。

## 四、blob 滚值四对

| 件 | 旧 | 新 |
|---|---|---|
| split_rules.py | fb2a150d | ca941e8b（LF/raw 同态） |
| comfy_gateway.py | d4536c4d | f7b03ea4（LF/raw 同态） |
| plugin_declaration.py | 23a97c6a | 34716728（LF/raw 同态） |
| plugin_declaration.json | 册内旧钉 0d2000b7 | b720d86c（LF 态·工作区 raw f3159f17＝CRLF 态由 parity 双态并收沿本册先例） |

## 五、如实登记项（偏差与在册漂移）

1. **块落位两枚由 G-L6 哈希窗口约束驱动**：载体二 split_rules 块置 `is_sampler` 后（避免 col-0 注释吸入 `cond_fingerprint` 函数体窗口）；REF 九腿块置 `run_generic_ab` 后、CONDCACHE 头前（避免吸入 `_condcache_presweep_presubmit` 窗口）＝各一次返工后十五枚钉 15/15 恒等复验在册。
2. **GL-b 行为格用图片夹具一字节改**；视频「改一帧」落 L-h2 指纹层＝G-L3 两例中视频例的机械闭合面在指纹函数层＋行为层经 fp 变同路承继＝两态分明如实注（非缺口＝票 G-L3 括注两型各自有格）。
3. **0eed2cb8（SeedVR2 视频枚）段识别在位但 fp None**＝LoadVideo mp4＝J-1 甲案解码失败白纸＝该枚收益随实例侧 H3/视频解码载体另案（票 §④ 白纸兑现）。
4. **自测夹具两处形制注**＝①SaveLatent 桩按 `filename_prefix` 分隔符归一（`os.path.join` Windows 反斜杠两态并收＝原生落盘律夹具镜像）；②GL-c/RG-1-3 现路对拍基准用 `_ab_bridge_paths` 同源构造（零比较面猜值）。
5. **selftest_proxy 首跑一次红＝仓外环境事实**：`MANIFEST.md` 工作面磁盘态出现 9 枚游离 LF（git 视同未改＝blob 零差＝非本席工件非码面回归）＝以 `git checkout -- MANIFEST.md` 恢复 canonical CRLF 磁盘态后 94/94 绿；另在锚 worktree（同 blob 面）复现同格＝该格敏感于磁盘行尾态＝如实登记（本票对 MANIFEST 零触＝恢复动作＝checkout 非编辑）。
6. **锚段内另有架构三签追签笔 `fdde8de`**（`.collab/architect/` 三枚＝arch-reflatent-sign 席工件）＝非本席写域＝写域复验按两读数分列（六节）。
7. **MANIFEST 版本针/账本/票面零触**＝沿 CONDCACHE 载体一先例（换码上线＝四段部署流程＝独立票闸；开关开启＝另笔人工动作不入本票）。
8. **全帧解码耗时登记不辩**＝FV 腿＝网关前置纯函数进程内成本 ≤ 重跑 encode 面（规格件 §10 随注兑现）。

## 五之附·投递前对账槽行登记（缺槽行如实登记＝非静默投递）

本回执及本票交付件所引主张＝件内自证读数面（测试输出＋哈希对拍＋diff 摘要）＝本票链上无 claim-commitment-governance claim 登记表实例件（票面 §「投递前对账槽行」白纸＝本票零引用该表＝槽行义务不适用）＝按席位义务如实登记槽行不适用／缺位于此随件，不静默投递（沿 REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE 先例句式）。

## 六、写域复验（两读数）

- `git diff --name-only fdde8de..`（本席工作面＝完工 commit 后复验＝`fdde8de..HEAD` 同值）＝六改＋一本回执＝`split_rules.py`／`comfy_gateway.py`／`plugin_declaration.py`／`plugin_declaration.json`／`selftest_termdom_rename.py`／`selftest_comfy_split_parity.py`／`.collab/returns/engineer/2026-12-18-REFLATENT-载体二完工回执.md`＝⊆ 租约 b31131a4 path_globs 写域✓
- `git diff --name-only 9591c65..HEAD`＝上述七件＋`fdde8de` 三枚 `.collab/architect/`（架构席追签笔＝非本席工件＝如实分列）
- `.scratch/`（gitignored）与 `gateway/plugins/.work/`（未跟踪运行时杂物）零入链＝逐文件 add。

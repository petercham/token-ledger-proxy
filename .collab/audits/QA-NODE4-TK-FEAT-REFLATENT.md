# 节点4 独立验收判词 · TK-FEAT-REFLATENT-20261218-1（跨会话输入 hash 缓存命中机制·载体二＝参考素材输入面 VAE-encode latent 保温）

- 席位＝QA 审计席 qa-reflatent-n4（独立窗·新鲜眼睛·不采信施工回执自判·逐格独立复跑）
- 验收对象＝施工笔 `1447a7d`（锚 `fdde8de`＝架构三签追签笔在岗；开工段起点 `9591c65`）
- 判据真源＝票面 §③ G-L1~G-L9＋主理排裁段（J-1 甲落值／排程开／H3 桥前置另出走面）＋RG-1 补格（QA 质量属性审计签）
- 测试解释器＝`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11·aiohttp 3.13.3＋PIL 12.1.0）全程主跑＋`C:/ProgramData/anaconda3/python.exe`（3.11.5·aiohttp 3.8.5＋PIL 9.4.0＝工程席自报基座）跨解释器对值复跑＝termdom/parity 两册两解释器读数恒等
- QA 读数件留档＝`.scratch/TK-FEAT-REFLATENT-20261218-1/`（qa_n4_gk5_replay.py＋qa_n4_gk5_replay_new.json＋qa_n4_gk5_summary.json＝28 枚独立重放／qa_n4_gl2_probe.py＋qa_n4_gl2_readings.json＝G-L2/L3/L7 独立行为探针（真装载腿经自写申报文件驱动＝开关不 monkeypatch）／qa_n4_gl9_probe.py＋qa_n4_gl9_readings.json＝G-L9 四界三场独立探针／qa_old_split_rules_fdde8de.py＋qa_old_comfy_gateway_fdde8de.py＝锚码两枚／qa_old_termdom_fdde8de.py＋qa_old_termdom_run.log＝票前 109 枚基线册跑新码／termdom·parity·点名族 log×7）
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔；本席零 git add／零 commit（走账归主理）
- 投递前对账槽行＝本票链上无 claim-commitment-governance claim 登记表实例件（票面白纸＝本票零引用该表＝槽行义务不适用）＝按席位义务如实登记随件不静默投递（沿 REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE 先例句式）

## 〇、输入面核对（前置）

- `git diff --name-only fdde8de..1447a7d` ＝ 6 改（split_rules.py／comfy_gateway.py／plugin_declaration.py／plugin_declaration.json／selftest_termdom_rename.py／selftest_comfy_split_parity.py）＋回执一枚 ＝ ⊆ 租约 b31131a4 path_globs 写域 ✓
- `git diff --name-only 9591c65..1447a7d` ＝ 上述七件＋`fdde8de` 三枚 `.collab/architect/`（架构追签笔＝他席工件＝如实分列不判写域违例）✓
- 工作区＝HEAD 干净（仅未跟踪杂物 `gateway/plugins/.work/`＝零入链＝沿历票口径）✓
- blob 滚值四对独立现算＝`fb2a150d→ca941e8b`／`d4536c4d→f7b03ea4`／`23a97c6a→34716728`／`0d2000b7→b720d86c` ＝与回执四对逐字恒等 ✓（json raw CRLF 双态并收沿 parity 先例＝`ls-files --eol`＝i/lf w/crlf 态吻合）
- 内核规格件现值＝`data-defs/cond-cache-kernel-spec.md` sha256 前8 `76efb63b` 在岗零触（本票禁动面白纸）✓

## 一、逐格读数表（全部本席独立复跑／独立重算）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **G-L1** | termdom 整册 exit 0（146 基线对回执）＋L 系逐名绿＋既有 F/K/R/T11/T12 臂零回改点名 | ComfyUI 解释器 exit 0＝**146 passed, 0 failed**（＝回执 146 恒等）；anaconda 解释器同 **146/0 exit 0**（跨解释器对值）；L-a/L-a2/L-b/L-c/L-d/L-e/L-f/L-g/L-h1/L-h2/L-i 逐名点名绿（L-g＝sig 恒等 fp 变口径独立自钉；L-h1＝FV 行形制 `FV|rl_ref.gif|2|8x8|24|full|<hex128>` 面值入行；L-i＝四型各判＋seed-in-closure=None）；**零回改双直证**＝①termdom 册 diff **+704/−0** 只增不减白纸 ②本席取 fdde8de 票前旧册（109 枚基线）跑新码＝**109 passed 0 failed exit 0** | **绿** |
| **G-L2** | GL-a 二投＝A 图 LATENT_ENCODE_CLASSES 类节点零在场＋9012 LoadLatent 注入字面＋双消费者重接 | **本席独立行为探针**（qa_n4_gl2_probe.py＝自写夹具图 SeedVR2 形制双消费者＋自写 _submit/_wait 桩＋开关经自写申报文件真装载腿驱动＝零 monkeypatch 开关）：GL-a1 首发＝encode 在场＋9011 `filename_prefix` 字面 `Latent/facade_lfp_56b58f2b2d464ee6791e3d4d_enc`＋索引一行 `__v__=1`＋缓存根保温一枚；GL-a2 二投＝**encode 类节点零在场**＋9012 `class_type=LoadLatent`＋`latent` 值＝保温件名 `facade_lfp_<fp>_enc.latent` 字面等＋7/6 双消费者入边重接 `["9012",0]` 字面＋carve 摘净（LoadImage 3／VAEEncode 4 摘；VAELoader 8＝closure 外有消费者 VAEDecode＝carve 双留律保留＝与票面 carve 语义吻合）＋零 9011；GL-a2b＝input 根当发件 A 提交时点在位直证；GL-a3＝收口 input 删尽＋缓存根保温在位；夹具读数件面 GL-a1/a2/a2b/a3 四格名绿对拍 ✓ | **绿** |
| **G-L3** | GL-b 素材一字节改必 miss＋L-h2 视频改帧指纹层两态分明 | 独立探针 GL-b＝素材一字节改三投→**encode 复现＋9011 新 fp 叠注＋9012 不在场**＋索引两行（新旧 fp 并登）直证；视频面＝L-h2（GIF 改一帧→fp 变）两解释器绿＋回执五之附②两态分明注核读＝行为层 miss 经指纹层 fp 变同路机械承继＝票 G-L3 括注两型各自有格成立 | **绿** |
| **G-L4** | 载体一十格逐名点名（含 cond 三腿哈希）零回归 | t20 点名臂＝F-a…F-h／K 系全枚／G-K9 三场／R-a…R-f／T11a-f／T12a-e **37 枚逐名在场全绿**；F/K/R/T11/T12/G-K 全族零红；cond 三腿哈希恒等＝本席独立重算（见 G-L6 行）；run_generic_tsplit 行为臂零新增红（tsplit 哈希钉恒等＋parity 55/0 两解释器）；旧册 109 枚跑新码全绿（见 G-L1 行双直证） | **绿** |
| **G-L5** | 28 枚重放独立两跑（锚 fdde8de 旧码 vs HEAD 新码）四字段逐字节一致＋归因四桶对票面复核＋与母票 gk5/gk10 读数件对拍 | **本席独立两跑**（qa_n4_gk5_replay.py＝锚 `fdde8de` git show 旧码 vs HEAD 新码＝旧 split_rules 与工程席夹具锚 `9591c65` 面 sha256 全值恒等 `8e9eb509…` 前置核对）：why/recipe_json/cond_json/sig/cond_fingerprint **五字段 mismatch 0＝28/28 逐字节一致**；对拍母票 gk5＝sig/why/fp **28/28**；对拍母票 gk10＝sig **28/28**＋encode_family_nodes 按母票原口径（去重类名集含 wrapper＝O-4 注记在册）**28/28 吻合**；归因四桶独立重算＝独立 encode 族在位 **4**（0eed2cb8/447c1349/463c2038/8c8e0d95）／收窄可命中 **2**（447c1349 fp=`1fd7949aafe30cbe3bee7f40`／0eed2cb8 段在位 fp=None＝LoadVideo mp4 J-1 甲案白纸）／wrapper 内化 **4**（614a7087/78cc5177/d13e6a9e/d1f0125f）／无 encode **20** ＝与票 §①-1／回执 rl-gk10 归因逐项吻合；与工程席读数件对拍＝eng new.json vs qa new.json 八字段 ×28 枚 **mismatch NONE**；26 枚零新增红口径沿 G-K5 | **绿** |
| **G-L6** | diff ⊆ 租约七件＋回执；十五枚哈希钉独立重算 15/15（含 _run_h3_three_leg ab56ef68／run_generic_tsplit 795897de） | diff 面见 §〇 ✓；**十五枚函数体 sha256 本席独立重算**（自写提取窗＝同语义）＝HEAD 现码值＝fdde8de 锚码值＝票面 ANCHOR 值 **15/15 三方恒等**（cond 三腿 `d4d4b9cb`/`7f744f5e`/`1ae6ca4c`＝载体一零扰动；`_condcache_*` 七枚＋`_condcache_file_digest c07037f1`＝调用复用体恒等；`_ab_bridge_paths 1099936c`／**`_run_h3_three_leg ab56ef68`**／**`run_generic_tsplit 795897de`**＝h3/av/tsplit 零触）；parity 整册两解释器 **55/0**＝P1 四钉现算＝钉值＝HEAD blob 全值 4/4（`ca941e8b5441a955…`/`f7b03ea47b5da700…`/`3471672840464927…`/`b720d86c76dccf0e…`）＋P0 计数 16 不变（STAGE=4 钉在位）；现册点名 selftest 族独立复跑零新增红＝proxy 94/94＋registry_consume 46/0＋consume_legs 17/17＋switchctrl 23/0＋watch_guard 22/0（exit 0 全） | **绿** |
| **G-L7** | 出厂 reflatent_cache false／cap 0 三方恒等＋GL-c 现路字节恒等＋缓存根零触 | 三方恒等＝①json 入链钉现读 `"reflatent_cache":{"value":false}`＋`"reflatent_cache_cap":{"value":0}` ②形状闸 RS-a 收出厂面＋RS-b 拒 `"yes"`/负值/bool cap ③装载腿 GL-c1 缺场面答 False 零写申报；**独立探针现路字节恒等**＝开关 False（真装载腿读自写申报文件）→A 提交图与 `apply_a` 现路 **JSON 逐字节恒等**（encode 在场＝零 9011/9012）＋缓存根零文件零索引；cap=0 自动派生腿 `reflatent_effective_cap`（cap>0 用配置／0＝max(0,min(free−PAD,8GiB))）代码读核＋G-L9 探针演出 ✓；模块级 makedirs 建空缓存根目录＝沿载体一 O-3 口径（见观察项 O-2） | **绿** |
| **G-L8** | O-2 upload 键形制＝GL-d1/d2 格（载体二 fp 非 None）＋载体一假阴白纸承接注在码核实 | GL-d1＝upload 键形制 LoadImage（`image`＋`upload` 两键）→`latent_fingerprint` **非 None**（两解释器绿＝具名键族 `REFLATENT_FILE_KEY_FACES` 点名 `image` 键＝upload 键按普通 V 行不入摘要＝载体二面 O-2 假阴闭合直证）；GL-d2＝载体一 `cond_fingerprint` 同夹具现态 None 如实注（白纸承接母票转登＝cond 三腿哈希恒等反验零改坐实＝候名 REFPARSE-CONDCACHE-1 薄票不撤）✓ | **绿** |
| **G-L9** | 回收四界＋拒存日志行＋任务 success 并存＋读数 None 三场＋禁扫盘文本反验 | **本席独立探针**（qa_n4_gl9_probe.py＝直驱九腿真身＋自写 disk_free 计数桩）：四界常量面值直读恒等（TTL 259200／MAX_ENTRIES 64／MAX_TOTAL 8GiB／PAD 4GiB／V=1）；条目数界 LRU＝超界最旧行＋件俱删；TTL 过期＝行＋件俱删；落盘件手删→lookup 判缺 None→sweep 具名点删行；Σbytes>界→LRU 淘汰至界内；**场景一**＝首读低→sweep 回收（olde 行＋件俱删·归因坐实 Σbytes 界＝TTL 界内对照）→复读（disk_free 调用计数 4＝回收复读坐实）→存下；**场景二**＝仍不足→拒存＝日志行字面 `[gateway] reflatent refuse-store @fp=… free=… need=…` 在位＋索引零行＋缓存面零增长；**场景三**＝disk_free None→拒存（free=None 归因行）＝缺位不猜；**任务 success 并存**＝RG-1-3/RG-1-4 夹具格＝现路字节恒等＋A/B 腿 legs 照常＋缓存零触（两解释器绿）；lookup 字面全等＋前缀 miss；同 fp 覆写＝旧具名件点删＋行覆写；**禁扫盘反验双跑**＝①GL-f5 块内零扫盘族字面绿 ②本席独立 grep＝diff 全部新增行（gateway 面）`os.listdir|os.walk|os.glob|glob.glob|fnmatch|scandir` **零命中**；`shutil.disk_usage`＝单路径 stat 族沿 R-e 口径 | **绿** |
| **RG-1** | 四型 None 出口点名格在场绿核读 | t18 具名在岗＝RG-1-1 超限（MEDIA_MAX_B 垫点→fp None）／RG-1-2 mp4 容器解码失败（J-1 甲＝PIL 不解容器→fp None）／RG-1-3 盘读数 None→不可缓存（现路字节恒等＋任务照常＋缓存零触）／RG-1-4 拒存降级并存（日志行＋A/B 并存＋零增长）＝**四型全绿**（两解释器）；`latent_fingerprint` docstring 六型 None 出口清单化代码读核＋调用侧盘 None／复制失败／键集不合三降级面在码 ✓ | **绿** |

## 二、重点审查面结论（不只看绿）

1. **只紧不松全路（九型 None 出口）**：指纹腿六型（①段/闭包缺位②素材键非字符串③素材缺位/IO④2GiB 超限⑤解码失败/PIL 缺位⑥键族外未知类扩展名结尾）＋行为三面（盘读数 None＝该发不可缓存／命中复制失败＝判缺降级现路照常／store 水位不足＝拒存零扰动）＝九型全路逐一对位机检或读码坐实，零升级错误路径、零猜值 ✓。
2. **9011/9012 注入号与 cond 910x 族零碰撞反验**：全插件四位数注入号枚举闭集＝{9001,9002,9003,9011,9012}＋cond T 腿 `910%d`（9101…910n，n≥1 形制永不落 9011/9012）；且 cond 在位→tsplit／cond 缺位→ab 分派互斥＝两族注入永不同图；28 枚历史快照节点 id 独立扫＝9000-9999 频段零在场＝宿主真图零撞面 ✓。
3. **run_generic_ab 三叉对现路（开关 False）零扰动直证强度**：本席探针走真装载腿（自写申报文件驱动开关＝非 monkeypatch）＋JSON 逐字节对拍 `apply_a` 现路＋缓存根/索引零触三钉；代码面＝分叉块 `bridge=="img" and reflatent_switch_face()` 短路在首＋`_submit` try/except 包壳原样上抛＋兜底分支 `_reflatent_ab_clean` 对零注入发＝两清单空＝清理面零触＝现路清理语义零扰动 ✓。
4. **carve 双留律与悬空防御**：命中路摘 closure−共享＝共享装载类（closure 外有消费者）双留沿 cond 面 carve 先例（探针 VAELoader 保留直证）；摘后残留入边具名摘除＝防御性零悬空腿＝只紧不松 ✓。
5. **MANIFEST 磁盘态漂移事件如实核读**：回执五之⑤＝工作面磁盘态 9 枚游离 LF→`git checkout --` 恢复 canonical；本席现读＝`git diff fdde8de..1447a7d -- MANIFEST.md` 零差＋工作区 status 零 MANIFEST 项＋磁盘态现读 CRLF 905/bare LF 0＋`ls-files --eol`＝i/lf w/crlf＋core.autocrlf=true＝**磁盘行尾态＝环境事实＝git 零差＝不判红**（该格敏感性沿册＝锚 worktree 复现注在回执）✓。
6. **话术红线全仓复核（三条）**：gateway/tests/skills 全面 grep＝「省重编」零正面命中（唯一注释面＝红线词自指禁语）／「结果缓存」正面表述＝0（代码/测试/配置面；av 桥号面哈希恒等＝DiT 结果复用语义拒绝坐实）／「必然免」＝0＋「命中率」两处均为「不承诺」否定式语境＝**红线零命中**；commit message 内三词仅以「零『…』」自查否定式出现＝不构成话术违例 ✓；全帧解码耗时登记不辩＝回执五之⑧在册 ✓。
7. **H3 族零命中白纸兑现**：本席 28 枚独立归因四桶＝wrapper 内化 4 枚点名（614a7087/78cc5177/d13e6a9e/d1f0125f）＋`LATENT_ENCODE_CLASSES={VAEEncode,VAEEncodeTiled}` 表外白纸（VAEEncodeAudio 不收＝音频面外）＋ReferenceLatent 注入型段 None（8c8e0d95）＝票 §①-4 结论独立复核成立＝H3 收益闸＝实例侧桥前置（outbox 件 a7d7ea3f 在册另案）＝非本票面缺陷 ✓。
8. **载体一共用纪律**：`_condcache_presweep_presubmit`/`_condcache_file_digest`＝调用复用体恒等（哈希钉 15/15 内）；三锁独立（`_REFLATENT_LOCK` 新立非复用）；两缓存根零共目录零共索引；形状闸沿 cond_cache 闸逐字同制（diff 读核）✓。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否另薄票）

- **O-1（gk10 读数件口径沿母票 O-4 注记）**：母票 `gk10-latent-face-readonly-probe.json` 的 `encode_family_nodes` 字段实装＝去重类名集含 `MiniMaxH3*ToVideo` wrapper（＝本席按母票原口径对拍 28/28 吻合＝按字面 `VAEEncode*` 族则 5 枚形制差＝分布差非读数差）；工程席回执对拍口径申明精确（vs gk10 只对 sig 28/28）＝无违例＝防后续引用者踩口径＝登记。
- **O-2（模块级空目录面沿载体一 O-3）**：`REFLATENT_ROOT` 模块级 `os.makedirs`＝网关起跑即建空缓存根（开关 False 也在）＝G-L7「现路字节恒等＋缓存根零触」在文件面成立（探针＝零文件零索引直证）＝目录面一枚空目录＝沿载体一已登记口径不构成违例。
- **O-3（`_wait` 中途失败路的 9011 落盘件清理归推定名律）**：A submit 成功但 `_wait` 异常→兜底 `run_passthrough` 路＝`_reflatent_ab_clean` 按构造推定名（`Latent/facade_lfp_<fp>_enc_00001_.latent`）具名点删＝若原生 counter 面与该推定不合（理论面＝预清理腿已消 counter 自增失准）则该件残留 output 区＝与现路 9001 桥件同失败路行为同型＝风险＝现路既有＝登记不追。
- **O-4（cap 缺省 0 下 sweep 有效 cap=0 的全清面沿载体一形制）**：`reflatent_effective_cap`＝0 时 sweep ③腿 `total_b > cap` 恒真＝新存条目落行后即被 LRU 清＝与载体一已验收同型语义（store 前置检查在写入前已拦＝实际可达面窄）＝沿册不另立。

## 四、缺陷开出

**0 枚**。观察项四枚均观察级（零验收格红＋零任务面风险＋两枚沿载体一已登记口径），是否并薄票归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论

**节点4 独立验收＝通过**（G-L1~G-L9 九格＋RG-1＝全绿＝逐格读数如上表；全格本席独立复跑／独立重算／独立探针，不采信回执自判；跨解释器对值＝ComfyUI 3.13.11 与 anaconda 3.11.5 两基座 termdom 146/0＋parity 55/0 恒等）。缺陷开出 0＋观察项四枚随件。后续＝节点5 签字集／节点6 full-rollout 另笔走账＝主理排；开关开启（reflatent_cache.value→true）＝另笔人工动作不入本票；H3 族收益兑现闸＝实例侧 LATENT 兼容 H3 latent 桥前置（outbox 件在岗＝面外另案）；换码上线＝四段部署流程沿册＝独立票闸。

（判词完·qa-reflatent-n4·2026-12-18）

# TK-FEAT-REFLATENT-20261218-1 · 架构生成签（节点3）· 2026-12-18

- 席位＝架构席新鲜实例（arch-reflatent-sign）；签种＝节点3「架构生成签」（生成放行·规格声明闭集与验收格一致性确认）。
- 追签性质白纸（沿同链 PRD 接收签/交付签同判）＝票前复核绿 `70052f21`＋租约 `b31131a4` 实例化＋1→2→3→4 走账（ledger seq 191/192/193＝signs 列三名在本票三笔迁移在册）先行＝本枚＝签面实体补全供链上完整；本窗不改票面、不动账本、不重开票。
- 开窗锚＝HEAD `9591c65`（本窗实跑）；票 ANCHOR＝`996f011`（起草轮在册）。
- 引用件 sha 指针（现读实算前 8）：票面＝`2eaf3c5a…`；内核规格件 `data-defs/cond-cache-kernel-spec.md`＝`76efb63b…265cbd`（blob `19bc5a5a` 恒等）；H3 桥交接件＝`a7d7ea3f…`；先例 `.collab/architect/2026-12-18-CONDCACHE-架构生成签-v1.md`＝`c329c8ee…`。
- 写域＝仅本件一枚（`.collab/architect/`）；git 零操作；claim 登记表申报＝零引用＝槽行义务不适用＝沿先例句式如实申报。

## 判据清单与逐项核对

### 一、§② 规格声明闭集七件＝本票唯一可写面·与租约 `b31131a4` 咬合

§② 七件＝①`split_rules.py`（新增 `LATENT_ENCODE_CLASSES`／`REFLATENT_FILE_KEY_FACES`／`latent_segment_info`／`latent_fingerprint`＋防漂移扩展名随件；cond 族六腿＋`_condcache_file_digest`＋`structure_signature`＋`derive`/`resolve_recipe` 本体零改；P0 目录闭集零扩）②`comfy_gateway.py`（载体二常量册＋缓存根＋专属锁＋九腿＋`run_generic_ab` 三处分叉＋禁改函数体白纸）③`plugin_declaration.py`（附挂节扩两枚＋形状闸两枚）④`plugin_declaration.json`（新增两节·其余节字节零动）⑤`tests/selftest_termdom_rename.py`（只增不减新臂）⑥`tests/selftest_comfy_split_parity.py`（P1 四钉随滚＋P0 计数 16 不变）⑦`.collab/returns/engineer/` 回执落位（＋`.scratch/TK-FEAT-REFLATENT-20261218-1/**` 夹具读数件）。

- **租约台账现读**＝`.collab/ledger/leases.jsonl` :65 恰一笔 REFLATENT（ts 2026-12-18T10:35:02Z）：engineer 臂 path_globs 八目＝`split_rules.py`／`comfy_gateway.py`／`plugin_declaration.py`／`plugin_declaration.json`／`tests/**`／`.collab/returns/engineer/`（＋seat-permissions engineer 行 delivery_paths 桶面默认）＋`.scratch/…/**` 桶；countersign 前缀 `architect:票面§②七件级白纸（现枚随件零扩目）＋票前复核绿70052f21＋主理排裁开＝开工窗开`；lease hash＝`b31131a4a9d94b9f…` ✓——§② 七件⊆租约目（两 tests 件居 `tests/**` 桶＝沿 REGCONSUME `0a30e565` 桶行先例）；票内租约段 architect 臂「**无**」白纸兑现＝本票零对表读数勘正件＝零 W-1 面＝规格件 §10 命名勘正候修票另笔另租另票不入本票 ✓。
- **overlap_waiver 面如实**＝租约行带 CONDENSEG＋CONDCACHE 同件重叠豁免登记（两票完结态＝`states.json`＋收口登记笔在册＝保守拦已解）＝同席非两窗同开 ✓。
- **钉值零漂移直证（本窗现算）**＝ANCHOR→HEAD 现算 `git diff --name-only 996f011..HEAD`＝**全部为治理文书**（四枚 QA 签件＋票面排裁 append＋outbox 件＋两枚产品签）＝**§② 代码/测试六枚零漂**＝`split_rules.py`=`fb2a150d`／`comfy_gateway.py`=`d4536c4d`／`plugin_declaration.py`=`23a97c6a`／`plugin_declaration.json`=`0d2000b7`／`selftest_termdom_rename.py`=`cceb1d55`／`selftest_comfy_split_parity.py`=`4d53a67e` 六枚本窗 `git hash-object` 现算与票面 §② 现钉**逐字恒等**（开工窗起锚至 HEAD 零漂移＝非票体虚值）✓。

### 二、G-L1~G-L9 九验收格与内核规格件（sha `76efb63b…`）逐格一致

| 验收格 | 内核规格件承载节 | 一致性 |
|---|---|---|
| G-L1 指纹纯函数格（L-a…L-i） | §2 三要素／纯函数规格／canonical 行制／`sha256(...)[:24]`＋§2.3 口径独立律（＝L-g「仅 widget 值不同＝structure_signature 恒等而 fp 不等」自钉）＋§10 FV 行形制与要素③实例（＝L-h/L-c/L-d 对应）＋§10 只认 encode 类切点（＝L-i 段识别四型） | ✓ |
| G-L2 命中＝encode 腿零提交（主机械判点） | §10 命中语义「跳过 VAE encode 子树、直注 latent load 注入面＝腿提交计数机械判点沿 G-K2 形制」＋§4 命中语义内核抽象＋§10 验收两态预留（①在位兑现） | ✓ |
| G-L3 一帧改必 miss | §10 验收两态②「素材一改（哪怕一帧）必 miss＝字节摘要闭合直证」＋FV 逐帧摘要行 | ✓ |
| G-L4 载体一十格零回归点名 | 非规格件承载格（载体一 CONDCACHE 票域验收面＝G-K 系）；前提「母票先收口」已兑现＝`996f011` 落 HEAD＝G-L4 承载臂在册可点名 ✓ |
| G-L5 28 枚重放零扰动格 | §10 过盘桥候选「识别只读旁路＝derive/cond 读数零扰动」＋四值归因照登（本窗独立复核三枚 B 快照 sha 恒等＝`014c1805…`/`ed2801b9…`/`b43f0723…`） | ✓ |
| G-L6 零触碰与随滚格（十五枚哈希恒等钉） | §9.4/§2.4「只接 cond 桥号面·av 桥号面零改」＋DiT 结果缓存语义拒绝内核判据＋§10 载体二分立实例（体例共用、函数实例分立＝载体一腿哈希恒等可判） | ✓ |
| G-L7 开关缺省零流量格 | §12 附挂节名册（`reflatent_cache {"value": false}` 出厂＝节先行入册随载体二实装轮滚）＋§12 开关/cap 正交申明（cap 零效力不动摇出厂零流量）＋§10 缓存根未开不触 | ✓ |
| G-L8 O-2 具名键族格 | §10 要素①素材摘要面（载体二实例化）＋§9.2 适配层名册口径＝`REFLATENT_FILE_KEY_FACES` 具名键族属 Part B 适配层新增名册；载体一 `cond_fingerprint` 假阴面白纸承接＝母票收口 §七 O-2 转登不撤＝两态分明 | ✓ |
| G-L9 回收与水位格（沿 G-K9 形制） | §5.1–§5.4 四界＋三回收腿 LRU/TTL/缺位＋拒存降级（先回收→复读→拒存＋一行具名归因＋禁因缓存面炸任务面）＋§5.5 同盘律＋§8 常量夹具可 monkeypatch＋§10「回收与水位＝内核四界共用·cap 节各立＝水位界按各自缓存根分账各判」 | ✓ |

九格无一与规格件口径冲突；规格件无票面验收格未承载的自造判据。G-L6 十五枚哈希钉值（`cond_fingerprint=d4d4b9cb`／`cond_cache_lookup=7f744f5e`／`cond_cache_store=1ae6ca4c`＋`_condcache_*` 七枚＋`_condcache_file_digest=c07037f1`＋`_ab_bridge_paths=1099936c`／`_run_h3_three_leg=ab56ef68`／`run_generic_tsplit=795897de`）＝票面 ANCHOR 现算在册＋QA 票前复核「独立重算 15/15 恒等」判词在账（`6876f8c`/`70052f21`）＝本窗采**引用继承不重采**口径（沿 CONDCACHE 节点5 读数件哈希恒等引用先例），另点名函数体在场核验：`cond_fingerprint`/`_condcache_file_digest`（split_rules :156/:175）、`cond_cache_lookup`/`cond_cache_store`/`_condcache_presweep_presubmit`/`run_generic_ab`/`run_generic_tsplit`/`_ab_save_face`（comfy_gateway :1801/:1820/:2128/:2152/:2192/:2204）逐名现读在位 ✓。

### 三、裁定一/二/三落值承接（执行窗不自选）

- **裁定一＝九腿具名分立实例沿载体一形制**＝`reflatent_switch_face`／`reflatent_cap_face`／`reflatent_disk_free`／`reflatent_effective_cap`／`_reflatent_index_load`／`_reflatent_index_save`／`_reflatent_sweep_locked`／`reflatent_cache_lookup`／`reflatent_cache_store` 九名落票 §②-2 逐名在册＝执行窗不自选 ✓；常量册六枚面值白纸（`REFLATENT_TTL_S=259200`／`MAX_ENTRIES=64`／`MAX_TOTAL_B=8589934592`／`SAFETY_PAD_B=4294967296`／`VERSION=1`／`MEDIA_MAX_B=2147483648`）＝前三与内核 §8 缺省值册等值（TTL 259200／条目 64／安全垫 4 GiB／护城河 8 GiB 沿册）＋缓存根 `GATEWAY_WORK/cache/reflatent_cache/` 与 §10 逐字 ✓。
- **裁定二＝`latent_fingerprint`＋`latent_segment_info` 新具名**＝票 §②-1 具名在册＋`LATENT_ENCODE_CLASSES = {"VAEEncode","VAEEncodeTiled"}` 面值闭集白纸＋复用腿点名（`_condcache_file_digest` 调用复用＝体零改；`CONDCACHE_MEDIA_SUFFIXES` 调用复用＝常量零改；`_condcache_presweep_presubmit` 调用复用＝体零改）＝三处「调用复用＝体恒等」与 G-L6 钉面自洽 ✓；`REFLATENT_MEDIA_SUFFIXES` 或并入调用之落码细节归施工窗＝判据面白纸（登记不阻签）。
- **裁定三＝O-2 处置**＝载体二面 `REFLATENT_FILE_KEY_FACES = {"LoadImage":"image","LoadImageMask":"image","LoadAudio":"audio","LoadVideo":"file"}` 具名键族闭合（G-L8 直证格）＋载体一面白纸承接母票转登（`REFPARSE-CONDCACHE-1` 候名薄票另案在岗不撤）＝与「cond 三腿函数体恒等＝G-L6 硬格」互斥关系如实登记＝非遗漏 ✓。
- **具名键族与 cond 面名册的哈希互斥申明（本窗补充登记）**＝`REFLATENT_FILE_KEY_FACES` 四键与现册 `CONDCACHE_FILE_REF_CLASSES`（split_rules :148 现读＝LoadImage/LoadAudio/… 三枚）存在键值重叠面（LoadImage:image 等）＝**新名册＝新具名常量＝cond 名册本体零改**＝两名册各立各消费＝具名键族闭合面不触载体一名册哈希＝与「调用复用＝体恒等」律同构（引用新名册非改写旧名册）✓。

### 四、三枚 wrapper 内化现读读数在位引用

- 三枚 B 快照＝本窗独立重算 sha256 恒等：`014c1805124ae22c…`（i2v）／`ed2801b98870f0bb…`（r2v）／`b43f0723d91574ed…`（mref）＝与票 §①-3、outbox 件字段五、母票 gk10 读数件三方逐字节对位 ✓；
- 读数内容三方一致＝三枚图内独立 `VAEEncode*` 节点各 0／h3 锚点全在（i2v 92/125；r2v/mref 92/125/136/138）／素材面 LoadImage i2v 1／r2v 2／mref 4＝走 H3 旧账三段腿 `_run_h3_three_leg`＝禁动面沿册（该函数 G-L6 哈希钉 `ab56ef68` 在列）✓；
- 内化位点真源读数（`comfy_extras/nodes_minimax_h3.py` 真源只读旁路＝outbox 件字段五登记 sha 前缀 `f2b5111d2c59f3f5`）＝i2v :172／AddGuide :234＋:88/:239／r2v :322/:355＋:358/:368／`_av_latent` 零值空 AV :92-102＝三枚 wrapper 内化坐实＝H3 现网族零命中面白纸＝前置走 outbox 面（`a7d7ea3f…`）＝本票面外 ✓。

### 五、主理排裁三笔落值承接（J-1 甲／排程开／H3 桥面外）

- J-1＝甲案落字（PIL 动图族＋mp4 解码失败→fp None）＝票 §②-1「FV 逐帧摘要腿按 J-1 裁定载体」＋G-L1 L-h 夹具＝GIF 族随裁落值；乙/丙拒理由在册（spawn 故障库＋宿主 PATH 依赖／实例侧自有事项）＝**候裁清零** ✓；
- 排程＝开（薄刀七件级）＝开工窗开（租约 countersign「开工窗开」白纸在册）；串行闸＝母票完结 `996f011`＋CONDENSEG closed＝零互斥现算＋同件在途票核对义务沿册（三核对形制在册）✓；
- H3 桥面外＝outbox `EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1`（`a7d7ea3f…`）候对面表态＝前置落地后命中面扩两案候读数再裁＝不入本票写权域 ✓。

### 六、灰度判据与生成放行面无现场裁量

票面灰度判据具名声明（`reflatent_cache.value` 出厂 false＝缺省零流量；`reflatent_cache_cap.value` 出厂 0＝自动派生态；开＝人工改申报件热随 ≤5s；判据机械面＝G-L7＋G-L2/G-L3；两态之外无第三读数＝非布尔装载腿缺省 False＋一行归因）＝票内声明字段在册＝本签读取比对零现场裁量（G4 人类压缩点核验面沿 `decision-pack.py` 装配）；开关开启＝另笔人工动作不入本票必判格；换码上线＝四段部署流程沿册＝部署动作独立票闸 ✓。

### 七、禁动面与 deny_globs 咬合

§② 零触碰清单（载体一全部既有臂＝哈希恒等反验／`run_generic_tsplit` 本体＋h3 旧账全腿／av 桥号面／passthrough 判定闸／申报件其余节字节零动／`registry_face.py`／三 yaml／配方缓存盘／B 快照图＋注册表真表／实例进程／ComfyUI 核心／`data/**`／`monitor/**`／`collector_proxy.py`／`keyauth.py`／`config.json`／`docs/**`／链上史件与账本）与票内租约段 deny_globs 逐项对应；仓外面（RoundAbout 全路径／ComfyUI 核心／`models*.yaml`／`workflows*.json`）＝白纸＋G-L6 `git diff --name-only <ANCHOR>..HEAD` ⊆ §② 写域后检＝声明如实 ✓。

### 八、话术红线三条与生成面自洽

①禁「省重编 VAE」跨票话术＝收益只允许本票自身兑现面宣称（载体一收口话术零回改）；②禁「结果缓存」词（latent＝输入面确定性编码产物＝§2.4 闭集内合法但话术禁词）；③命中率不承诺（输入面字面全等才命中）＋全帧解码耗时如实登记——三条与内核 §13/§2.4/§10 口径一致＝生成面零泛化话术根据在册 ✓。

## 结论

**签＝无条件签**（节点3 生成放行：§② 规格声明闭集七件与租约 `b31131a4` engineer 臂咬合（architect 臂零＝零 W-1 面白纸兑现）、G-L1~L9 九格与内核规格件 `76efb63b…` 逐格一致、裁定一/二/三落值逐名承接（九腿具名／`latent_fingerprint`＋`latent_segment_info` 新具名／`REFLATENT_FILE_KEY_FACES` 具名键族闭合＋cond 面哈希恒等互斥申明）、三枚 wrapper 内化读数 `014c1805`/`ed2801b9`/`b43f0723` 三方恒等在位引用、J-1 甲案落值引用在位、灰度判据票内声明零现场裁量、禁动面与 deny_globs 咬合、话术红线三条自洽——开工窗开、候裁清零、六枚代码/测试件锚至 HEAD 零漂移现算直证）。

**开工作面宣告**：票面状态仍以账本/状态机为真源（本签不手改）＝本三枚＝节点1/2/3 签面实体补全；追签性质白纸沿 CONDENSEG 先例；开工窗开＝主理排裁落字＋租约 countersign 在册。

## 席位纪律申报

- 本窗零检索外部信息（blob/租约/账本/行域/仓外快照哈希全部本仓＋真源只读旁路现读现算；G-L6 十五枚钉采引用继承不重采口径＝如实登记）；只写 `.collab/architect/` 三枚新签件，其余零触；git 零操作（不 add 不 commit，主理统一走账）。

（TK-FEAT-REFLATENT-20261218-1 架构生成签 v1 · 完）

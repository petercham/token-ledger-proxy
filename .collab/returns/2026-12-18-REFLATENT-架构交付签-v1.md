# TK-FEAT-REFLATENT-20261218-1 · 架构交付签（节点2）· 2026-12-18

- 席位＝架构席新鲜实例（arch-reflatent-sign）；签种＝节点2「架构交付签」（架构侧设计交付物完备性确认）。
- 追签性质白纸（沿同链 PRD 接收签同判）＝票前复核绿 `70052f21`＋租约 `b31131a4` 实例化＋1→2→3→4 走账（ledger seq 191/192/193）先行在册＝本枚＝签面实体补全；本窗不改票面、不动账本、不重开票。
- 开窗锚＝HEAD `9591c65`（本窗实跑）；票 ANCHOR＝`996f011`（起草轮在册）。
- 交付物声明（**零新规格件申明＝如实**）＝本票架构侧交付物＝**票内 §② 规格本体**（开票轮已落票面＝功能票规格自足形制沿 CONDCACHE 载体一先例的「票面规格＋内核规格件接口位」两件套）＋**内核规格件 §10 接口位**（已落链 `data-defs/cond-cache-kernel-spec.md`＝blob `19bc5a5a`·sha `76efb63b…265cbd` 本窗现算恒等）——**载体二代码＝现枚随件零扩目**（§10 白纸「代码落点＝split_rules.py／comfy_gateway.py 现件内随件＝租约已预留零扩目」＋票内租约段 architect 臂「无」＝本票零对表读数勘正件＝零 W-1 面）＝**本票无独立规格内容稿＝零新规格件如实申明**（规格件 §10 已为接口位真源＝本票不另立第二内容面＝防双真相源）。
- 引用件 sha 指针（本窗现读实算前 8）：票面＝`2eaf3c5a…`（与开票笔 `569fe1b` 版本逐字节恒等＝append 主理排裁段后现值）；内核规格件＝`76efb63b…265cbd`；H3 桥前置交接件 `.collab/outbox/EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1.md`＝`a7d7ea3f…`（落链笔 `3e23dcf` 登记值吻合）；先例 `.collab/architect/2026-12-18-CONDCACHE-架构交付签-v1.md`＝`3b7aa2dd…`。
- 写域＝仅本件一枚（`.collab/architect/`）；git 零操作；claim 登记表申报＝零引用＝槽行义务不适用＝沿先例句式如实申报。

## 交付物结构声明

- **层一＝内核规格件 §10（接口位·已落链）**：状态白纸「本规格件入册＋名册增行；代码实装归后续 `TK-FEAT-REFLATENT` 实装票」＝本票即该实装票＝接口位对实装票的规格供给义务已尽；§10 承载面＝对象类（§2.4 闭集内）／FV 逐帧行形制＋mode 缺省全帧／2 GiB 素材上界／要素③实例／命中语义（跳过 encode 子树直注 latent load）／缓存根＋索引体例共用＋回收四界共用 cap 各立／过盘桥候选（原生 img 桥在册＋实例侧自有节点枚名开工轮现读不自拍）／验收两态预留——九面对票 §②/裁定段全部有承载（见判据-2）。
- **层二＝票内 §② 规格（声明闭集＝本票唯一可写面·写域七件级）**：①`split_rules.py` 增 `LATENT_ENCODE_CLASSES`／`REFLATENT_FILE_KEY_FACES`／`latent_segment_info`／`latent_fingerprint`＋防漂移扩展名随件，既有函数（cond 族六腿＋`_condcache_file_digest`＋`structure_signature`＋`derive`/`resolve_recipe`）本体零改＝旁路纯函数＝配方面零扰动＝P0 目录闭集零扩；②`comfy_gateway.py` 增载体二常量册＋缓存根＋专属锁＋九腿（switch/cap/disk_free/effective_cap/index_load/index_save/sweep_locked/lookup/store）＋`run_generic_ab` 内三处分叉＋禁改函数体白纸；③`plugin_declaration.py` `DECLARATION_ATTACHMENTS` 扩两枚＋形状闸两枚；④`plugin_declaration.json` 新增两节（其余节字节零动）；⑤`tests/selftest_termdom_rename.py` 只增不减新臂；⑥`tests/selftest_comfy_split_parity.py` P1 四钉随滚＋P0 计数 16 不变；⑦`.collab/returns/engineer/` 回执落位＋`.scratch/` 夹具读数件——七件与租约 engineer 臂 path_globs 对位见生成签 §一（本签申明完备性）。
- **层三＝H3 桥前置 outbox 件交付登记（面外交付·不入本票写权域）**：`EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1`＝八段体例沿 EXT-2026-12-* 先例·S-1..S-4 编号可销——**交付登记在册**（笔 `3e23dcf`＝主理排裁三笔中「H3 桥前置另出走面交接」的兑现件）。

## 判据清单与逐项核对

1. **交付物在场且哈希钉死**＝内核规格件居 `data-defs/`（落链在岗·blob `19bc5a5a` 现算恒等＝票头「内核规格件现值」行吻合）；票面居 `.collab/tickets/drafts/`（`2eaf3c5a…` 现值＝正文零改写＋排裁段 append 在岗）；outbox 件居 `.collab/outbox/`（`a7d7ea3f…` 与落链登记吻合）✓。

2. **§10 接口位 ↔ 票面规格逐节对位无缺节**＝FV 行形制逐字→裁定二；2 GiB→`REFLATENT_MEDIA_MAX_B`（载体二实例名＝§10 现文 `CONDCACHE_MEDIA_MAX_B` 属载体实例面命名漂移＝票面白纸按载体二前缀落码＋勘正候修票另笔呈报不私改＝**该漂移如实登记＝两面值等值 `2147483648` 无歧义**）；命中语义→裁定四命中路＋G-L2；缓存根/索引/回收→裁定一＋G-L9；验收两态→G-L2/G-L3；过盘桥候选「开工轮现读不自拍」→§① 关键现读义务兑现（28 枚独立重放＝独立 encode 在位 4／收窄可命中 2／wrapper 4／无段 20 四值归因照登）＋§12 附挂节两枚→灰度判据＋§② 件 3/4 ✓——§10 无未被票面消费的自造规格面，票面无 §10 外新增内核口径（新增全为适配层实例面＝ComfyUI 特定项全在 Part B 侧＝内核/适配边界零泄漏沿 CONDCACHE 交付签同判）。

3. **载体二代码＝现枚随件零扩目申明如实**＝§② 七件全为现枚（无新文件＝P0 计数 16 不变白纸）；租约 engineer 臂 path_globs 六枚代码/测试件＋returns＋scratch＝与 §② 对位（`tests/**` 桶行沿 REGCONSUME 先例＝两 tests 件居桶内）；architect 臂零＝规格件 §10 `CONDCACHE_MEDIA_MAX_B` 命名勘正候修票另笔另租另票不入本票＝白纸在册 ✓。

4. **H3 桥前置 outbox 件交付登记核对（含桥语义两型观察）**：
   - 件在场＋效力域声明五行在位（本席写权域止于本仓／目标域零写权／跨面投递归用户·主根窗转递／消费判据归实例侧／失效发现＝随动账钉值当轮现取）✓；
   - S-2 契约三键（save 类面值／load 类面值／save_payload 类型字面＝家族表增行所需·沿 `CACHE_CLASSES` 现册 img/av 两行形制＝本窗现读 :63-69 两行在场吻合）＋扩展位 `split_rules.py:56-62` 现文引用本窗独立现读恒等（「未来实例侧注册 LATENT 兼容的 AV 形桥＝家族表增行＋载荷型声明，闸自动放行（扩展位登记·零新增候裁）」）＝**网关侧闸零改动承诺有代码注释根据** ✓；
   - **桥语义两型观察登记**（件内白纸＝对面选型读数候）＝（甲）wrapper 拆出可外寻址素材 latent 段／（乙）仿 `Save/LoadMiniMaxH3AVLatentCache`（实例侧 `ComfyUI-Spark-H3/comfyui_nodes.py:1539/:1580` 先例）立 H3 素材 latent 专属盘桥对——本席判定＝**该两型取舍归对面设计权＝件「不代设计」纪律自洽**；关键观察（三 wrapper latent 输出本体＝`_av_latent` 零值空 AV＝素材 encode 产物以 `minimax_keyframes`/`minimax_refs` 内嵌 conditioning 随行＝网关侧「摘 encode 注 LoadLatent」即便有桥非直译）如实入件＝对面选型读数对后续（a）另薄刀／（b）本票 rev 增补两案的分叉价值在册 ✓；
   - S-4 表态请求四可销项（可行性读数／工期读数／节点名钉三键／既有候选回传现读件）＋「贵域表态经回执沿主根窗回传即销」投递路径白纸＝本面 outbox 落账制自洽 ✓；
   - 三枚 wrapper 内化位点钉齐引用（`nodes_minimax_h3.py` 真源只读现读＝i2v execute `vae.encode` :172／AddGuide :234＋audio :88/:239／r2v :322/:355＋audio :358/:368＋`_av_latent` :92-102）＋三枚 B 快照 sha 本窗独立重算恒等（`014c1805…`/`ed2801b9…`/`b43f0723…`）✓。

5. **交付物无缺项申明**＝本票节点2 交付＝层一（接口位·已落链）＋层二（票内 §②）＋层三（outbox 前置件·面外交付）三面完备；**零新规格件＝非缺项**＝规格供给由内核规格件 §10 承载＝新立第二内容面反成双真相源风险＝如实申明沿票内「零 W-1 面」白纸；规格件 §10 命名勘正（`CONDCACHE_MEDIA_MAX_B`→载体二名）＝候修票另笔在岗＝不阻塞本交付面（面值等值已入票面常量册）✓。

## 结论

**签＝无条件签**——架构侧交付面完备：内核规格件 §10 接口位（sha `76efb63b…`）与票内 §② 七件级规格逐节对位无缺节、载体二代码现枚随件零扩目与租约 engineer 臂咬合、H3 桥前置 outbox 件 `a7d7ea3f` 交付登记在册（八段体例＋三键契约＋桥语义两型观察＝对面选型读数候＋表态请求四可销项）。宣告＝**交付面完备，开工窗开（薄刀七件级＝主理排裁落字在册）；H3 族命中面扩＝两案候对面读数再裁＝非本交付面欠账**。

## 席位纪律申报

- 本窗零检索外部信息（blob/租约/账本/行域/仓外快照哈希全部本仓＋真源只读旁路现读现算）；只写 `.collab/architect/` 三枚新签件；git 零操作（主理统一走账）。

（TK-FEAT-REFLATENT-20261218-1 架构交付签 v1 · 完）

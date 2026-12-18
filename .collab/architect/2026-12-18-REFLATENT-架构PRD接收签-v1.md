# TK-FEAT-REFLATENT-20261218-1 · 架构PRD接收签（节点1）· 2026-12-18

- 席位＝架构席新鲜实例（arch-reflatent-sign）；签种＝节点1「架构PRD接收签」（需求面值接收确认）。
- 追签性质白纸＝本票票前复核绿（`6876f8c`·判词 `70052f21`＝红0黄0）＋租约实例化（leases.jsonl :65＝`b31131a4…`·countersign `architect:` 前缀在册）＋状态机 1→2→3→4 走账（ledger.jsonl seq 190 建立＋seq 191/192/193 三笔签字迁移·signs 含「架构PRD接收签／架构交付签／架构生成签」三名）已在册先行＝本三枚＝签面实体补全供链上完整（沿 CONDENSEG 席位签追签先例 `.collab/architect/2026-12-18-CONDENSEG-架构席位签-v1.md` 形制）；本窗不重开票、不改票面、不动账本（状态变更必经脚本沿册）。
- 开窗锚＝HEAD `9591c65`（本窗实跑 `git rev-parse --short HEAD`＝QA 三签笔在岗）；票 ANCHOR＝`996f011`（起草轮在册＝CONDCACHE 收口笔＝母票完结态直证）。
- 写域＝仅本件一枚（`.collab/architect/`）；票面/代码域/租约/账本/audits/outbox 只读零写；git 零操作（不 add 不 commit，沿主理指令）。
- 引用件 sha 指针（本窗现读实算 sha256 前 8）：
  - 票面 `.collab/tickets/drafts/TK-FEAT-REFLATENT-20261218-1-ref-latent-cache.md`＝`2eaf3c5a…`（现值＝draft＋主理票前排裁 append 后·append-only 正文零改写＝与开票笔 `569fe1b` 版本逐字节恒等现算直证）
  - 内核规格件 `data-defs/cond-cache-kernel-spec.md`＝`76efb63b…265cbd`（git blob `19bc5a5a` 现算恒等＝票头现册面值吻合＝**§10 载体二接口位在册**＝本票开工前置已落链）
  - H3 桥前置交接件 `.collab/outbox/EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1.md`＝`a7d7ea3f…`（落链笔 `3e23dcf` 登记值吻合）
  - 先例句式 `.collab/architect/2026-12-18-CONDCACHE-架构PRD接收签-v1.md`＝`f29a504b…`／`.collab/architect/2026-12-18-CONDENSEG-架构席位签-v1.md`＝`af3085ec…`
- claim 登记表引用申报＝本签零引用 claim 登记表实例件（主张面全指票面在册件＋内核规格件＋仓内现读）＝投递前对账槽行义务不适用＝如实申报沿票头同判在册（票头「投递前对账槽行」行·REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE 先例句式）。

## 判据清单与逐项核对（需求面值接收）

1. **需求面值真源在场**＝票头白纸「需求面值真源＝用户裁定 2026-12-18 11:4x（主理转达·照誊见 §①，本席不另创方向）」；§① 照誊行「ref 输入多段 image/video 生成多段视频时每次重跑 VAE encode 成 latent 浪费性能」＝把「参考素材→VAE encode→latent」确定性编码段产物从「每发随 A 腿重跑」改「按输入面内容指纹寻址·跨请求保温＋容量上界回收」，命中＝A 图摘 encode 子树、直注 `LoadLatent`——机制方向与内核规格件 §10 命中语义行（「跳过 VAE encode 子树、直注 latent load 注入面」）逐字对位无歧义 ✓。

2. **rev-2 裁定 B 规格要点逐条接收（内核规格件 §10 现读逐条对位）**：
   - **对象类**＝确定性编码段产物之二（VAE encode＝seed 无关重跑同值＝§2.4 闭集内）＝票 §②/裁定四承载 ✓；DiT 结果缓存语义拒绝不变（禁动白纸含 av 桥号面＝§2.4 沿册）✓；
   - **FV 逐帧行形制**＝`"FV|<原面值>|<帧数>|<帧宽>x<帧高>|<fps 面值>|<mode>|<逐帧sha256序串联hex>"`＝§10 逐字 → 票裁定二要素①视频行形制逐字承接 ✓；缺省 mode＝全帧（保守解）沿 §10 YAGNI 注 ✓；
   - **素材上界 2 GiB**＝§10 面值 `CONDCACHE_MEDIA_MAX_B = 2147483648` → 票裁定二按载体二实例名 `REFLATENT_MEDIA_MAX_B` 落码＋注释指 §10 真源＝命名漂移勘正候修票另笔呈报、不私改 data-defs 落位件＝接收按「面值等值、实例名前缀化」口径 ✓；
   - **超限/解码失败＝fp None 只紧不松／全帧解码耗时如实登记**＝§10 两行 → 票裁定二＋话术红线③随段承接 ✓；
   - **要素③**＝closure 内 VAE loader 类面值＋encode 节点全部非连线入参面值行＝§10 → 票裁定二逐字承接 ✓；
   - **缓存根/索引/回收**＝§10「`GATEWAY_WORK/cache/reflatent_cache/`＋索引体例共用内核＋回收四界共用·cap 节各立＝水位界按各自缓存根分账各判」→ 票裁定一「体例共用、函数实例分立」＋新缓存根零共目录零共锁零共索引承接 ✓；
   - **过盘桥候选「开工轮现读不自拍」**＝§10 行 → 票 §① 关键现读义务兑现（起草轮独立重放 28 枚＋三枚 B 快照点名＝见判据-4）✓；
   - **验收两态预留**＝§10「同素材二投＝encode 节点零提交／一帧改必 miss」→ 票 G-L2/G-L3 兑现 ✓；
   - **§12 附挂节预宣兑现**＝`reflatent_cache {"value": false}`／`reflatent_cache_cap {"value": 0}` 名册预宣在 §10/§12 → 票灰度判据具名声明＋§② 件 3/4 兑现 ✓。

3. **适用面闭集与面外白纸接收**＝适用＝走 `run_generic_ab` 两腿且切点 `latent_image` 入边源类 ∈ `{"VAEEncode","VAEEncodeTiled"}` 的配方（现读可命中 2 枚＝SeedVR2 族）；面外白纸＝H3 旧账三段腿（wrapper 内化＋禁动面）／tsplit×encode 共存面（现读 0 枚＝YAGNI 面外＝再现另薄票）／`VAEEncodeAudio` 音频面／ReferenceLatent 注入型 encode／cond=None 族零扰动 ✓——面外各面均带现读实证非推测（见判据-4）。

4. **关键现读复核独立核验（本窗旁路只读现算·不复用回执读数）**：三枚 B 快照 sha256 独立重算＝i2v `014c1805…51d39`／r2v `ed2801b9…db95b`／mref `b43f0723…6e357`（RoundAbout `workflows.local/` 真源只读）＝与票 §①-3 及 outbox 件登记值**逐字节恒等**＝三枚图内独立 `VAEEncode*` 节点各 0＝encode 内化于 `MiniMaxH3*ToVideo`/`MiniMaxH3AddGuide` wrapper 坐实 ✓；`split_rules.py` :56-62 扩展位注释现读在场（「未来实例侧注册 LATENT 兼容的 AV 形桥＝家族表增行＋载荷型声明，闸自动放行」字面吻合）＋:63-69 `CACHE_CLASSES` 现册两行（av/img）在场 ✓；`comfy_gateway.py` 分派点 :1720-1721 现读吻合（cond 在位→tsplit，否则→ab）✓＝**H3 现网族零命中面白纸成立**＝用户裁面值核心场景收益归属如实呈（开/缓开裁已在主理排裁笔落字）。

5. **主理排裁三笔接收（票尾「主理票前排裁」段·`569fe1b` 笔落链）**：
   - **J-1 落值＝甲**＝PIL `ImageSequence` 动图族＋mp4 类解码失败→fp None＝零新外部依赖＝只紧不松；乙（ffmpeg 子进程）／丙（装 `av` 权重）拒理由在册；随裁＝解码腿删留＋G-L1 L-h 夹具族随甲案（GIF 族）＝**票内候裁清零** ✓；
   - **排程落字＝开（薄刀七件级）**＝内核腿兑现＋SeedVR2 族两枚命中＋未来非 H3 视频族先装有值在册 ✓；
   - **H3 桥面外**＝前置＝实例侧 LATENT 兼容 H3 latent 桥节点＝另出走面交接＝outbox 件 `EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1`（`a7d7ea3f…` 落链 `3e23dcf`）候对面表态＝前置落地后命中面扩＝另薄刀或本票 rev 增补两案候读数再裁＝**不入本票写权域** ✓；
   - 用户裁面如实呈报口径（「latent 缓存立第二载体」按裁已排上链＝H3 兑现闸＝实例侧桥节点＝非本面可自闭环节）接收 ✓。

6. **灰度判据具名声明接收**＝新腿流量开关＝申报面附挂节 `reflatent_cache.value` 布尔出厂 false＝缺省零流量＋容量 `reflatent_cache_cap.value` 出厂 0＝自动派生态＝两节各立＝单点开/单点关（§12 预宣兑现＝非候裁）；开＝人工改申报件热随 ≤5s；判据机械面＝G-L7＋G-L2/G-L3；两态之外无第三读数（非布尔＝装载腿缺省 False＋一行归因＝禁真值性猜值沿册）✓。

7. **状态机与放行链接收**＝票态＝established（ledger seq 190）＋1→2→3→4 三笔签字迁移在册（seq 191/192/193＝签面实体补全＝追签性质本签件白纸）；串行闸＝母票 CONDCACHE 完结（`996f011`）＋CONDENSEG closed＝零互斥现算；租约已实例化 `b31131a4…`（engineer 臂＝§② 七件级现枚随件零扩目·architect 臂无＝票内租约段白纸兑现）✓。

8. **三问可答字段／产品闸／止痛归因自洽接收**＝①执行点全在仓内（指纹具名纯函数进程内＋索引单文件 `cache/reflatent_cache/index.json`＝载体一体例逐字复用）；②状态持有如实登记新盘上面一块（缓存根索引＋保温 latent 件·`.work/` gitignore 观测域·单一真相源＝J-2 甲案同制·载体一缓存根零共）；③失效归属全部 producer 自产可自修（指纹输入面变＝自动 miss 重算覆写／保温件手删＝点验判缺重演／容量 TTL 水位＝回收腿自产）；产品闸＝用户裁定面值即产品闸在场·零对外报文新增；止痛归因不适用（效率面新增非缺陷兜底）✓。

## 结论

**签＝无条件签**（节点1 需求面值接收无歧义：用户裁定 11:4x「ref 输入多段 image/video 每次重跑 VAE encode 浪费性能」照誊在场＋rev-2 裁定 B 规格要点（FV 行形制／2 GiB 上界／命中语义／缓存根回收／验收两态／附挂节预宣）逐条对内核规格件 §10/§12 承接＋主理排裁三笔（J-1 甲／排程开／H3 桥面外另案）落字在册——候裁清零、关键现读独立复核恒等、H3 现网族零命中面白纸如实呈非隐瞒）。

## 席位纪律申报

- 本窗零检索外部信息（全部主张挂票面现读＋内核规格件＋仓内/仓外真源只读旁路现算＋账本租约只读现读）；只写 `.collab/architect/` 三枚新签件，其余零触；git 零操作（主理统一走账）。

（TK-FEAT-REFLATENT-20261218-1 架构PRD接收签 v1 · 完）

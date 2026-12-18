# QA-REFLATENT-票前复核-20261218 · 票前复核判词（TK-FEAT-REFLATENT-20261218-1 draft·票面质量与判据可机械性·只审票面）

- 复核席位：QA 席（qa-reflatent-prev＝票前复核窗·只读代码/票面/在场读数件＋本件唯一治理写入＝零改码零改票面零动租约零动账本＝不 commit）
- 复核对象：`.collab/tickets/drafts/TK-FEAT-REFLATENT-20261218-1-ref-latent-cache.md`（draft 正文＋主理票前排裁段·下称本票/REFLATENT）
- 先例句式＝`.collab/tickets/drafts/QA-PREREVIEW-CONDENSEG-CONDCACHE-20261218.md`（12-18 母票票前复核＝qa-prereview 窗产出＝同款形制：甲钉值抽查／乙票体自包含／丙判据机械性／丁写域串行闸／戊专项核对／己判定与须补项／庚诚实申报）
- 复核时点读数＝`git rev-parse --short HEAD` 现跑＝`569fe1b`（＝开票＋主理排裁笔）；票面 ANCHOR＝`996f011`（CONDCACHE 收口笔）＝在场 commit ✓；`git diff --name-only 996f011..HEAD`＝**恰一枚**＝`.collab/tickets/drafts/TK-FEAT-REFLATENT-20261218-1-ref-latent-cache.md`（draft 落盘＋排裁 append 笔）＝代码/测试六件 blob **ANCHOR..HEAD 零漂**（下述 A-1 对拍即证）；工作树 tracked 零脏（现跑＝仅未跟踪 `gateway/plugins/.work/` 一枚＝CONDCACHE 节点4 O-2 既有观察＝早于本窗＝本席零触如实呈）。
- 前置件现读在场＝母票收口登记 `.collab/audits/收口登记-TK-FEAT-CONDCACHE-20261218.md`（八节·§七 O-2/O-4 转登·§八 载体二解锁）✓；内核规格件 `data-defs/cond-cache-kernel-spec.md`（§10 载体二接口位／§12 附挂节预宣在位）✓；母票节点4 判词 `QA-NODE4-TK-FEAT-CONDCACHE.md`＋三签三件（可验收性/质量属性/充分性）在 `.collab/audits/` ✓。
- claim 投递前对账义务申报＝本复核件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋在场读数件只读复算）＝槽行义务不适用＝如实申报沿前票句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE）。
- 本席读数码片落 `.scratch/QA-REFLATENT-PREV/`（`gl6-hashspot.py`/`gl6-hashspot.json`/`b3-independent-scan.json`＝票面 §②-7 体例＝受命窗自设读数落位沿前例）。

---

## 甲·面值钉值与现读复算（复核席独立现读·不复用起草席回执）

### A-1 六件 blob 钉值对拍（票头＋§② 面值 vs 复核轮现算）

`git rev-parse 996f011:<path>` 与 `HEAD:<path>` 双跑现算：

| 件 | 票面钉值 | ANCHOR 现算 | HEAD 现算 | 判定 |
|---|---|---|---|---|
| split_rules.py | `fb2a150d` | 同值 | 同值 | ✓ |
| comfy_gateway.py | `d4536c4d` | 同值 | 同值 | ✓ |
| plugin_declaration.py | `23a97c6a` | 同值 | 同值 | ✓ |
| plugin_declaration.json | `0d2000b7` | 同值 | 同值 | ✓ |
| selftest_termdom_rename.py | `cceb1d55` | 同值 | 同值 | ✓ |
| selftest_comfy_split_parity.py | `4d53a67e` | 同值 | 同值 | ✓ |

另：内核规格件落位件现算＝git blob `19bc5a5a`＋sha256 前8 `76efb63b`＝与票头「内核规格件现值」双值恒等✓。六枚三方全等＝票面锚定面与 ANCHOR／HEAD 现势吻合；parity 册内 P1 四钉现钉值（`fb2a150d`/`d4536c4d`/`23a97c6a`/`0d2000b7`）现读 :90/:129/:160/:244 与票面「parity 册现钉＝P1 四钉＝载体一收口滚后现值」吻合 ✓（「先落者为准后滚者为准」开工轮现值现算条款在岗＝无漂＝天然满足）。

### A-2 G-L6 十五枚哈希钉独立重算（重点判据六·抽验面＝要求抽三枚＝本席全量重算十五枚）

沿 termdom 册内既有「def 行至下一非缩进行＝函数体 src 读腿→sha256」形制（现读先例实体＝`t16_condcache_static` G-K6 function-body sha256 腿 :1351-1386），对 ANCHOR `996f011` blob 现算十五枚：

`cond_fingerprint d4d4b9cb`／`cond_cache_lookup 7f744f5e`／`cond_cache_store 1ae6ca4c`／`_condcache_index_load c30224d8`／`_condcache_index_save c2631eae`／`_condcache_sweep_locked 75fa9beb`／`cond_cache_switch_face 634395cb`／`cond_cache_cap_face aca1d512`／`cond_cache_disk_free d145144a`／`cond_cache_effective_cap d78c5708`／`_condcache_presweep_presubmit 2ed61b6b`／`_condcache_file_digest c07037f1`／`_ab_bridge_paths 1099936c`／`_run_h3_three_leg ab56ef68`／`run_generic_tsplit 795897de`＝**十五枚现算前8 逐枚与票面钉值恒等＝15/15 OK**（读数件 `gl6-hashspot.json`）＝**起草轮现算值可复核性直证＝G-L6 哈希钉面可判成立**；其中 `_ab_bridge_paths`/`_run_h3_three_leg` 两枚与 termdom 册内既有 G-K6 钉（母票 ANCHOR 现算）逐字同值＝两票哈希钉跨票自洽（载体一零扰动基线未漂）。

### A-3 现读抽验一枚（题面指定）＝B 快照 i2v/r2v/mref 三枚独立 VAEEncode* 计数独立重放

独立重放＝不复用回执读数：三枚 B 快照现读自 RoundAbout `workflows.local/`（只读旁路＝零写实例侧）——

| 枚 | 票面 sha 前8 | 现算 sha256 全量 | VAEEncode* 计数 | 素材面 | H3 wrapper 面 |
|---|---|---|---|---|---|
| i2v | `014c1805` | `014c1805124ae22c…3551d39` 恒等 | **0** | LoadImage×1 | MiniMaxH3ImageToVideo×1 |
| r2v | `ed2801b9` | `ed2801b98870f0bb…aedb95b` 恒等 | **0** | LoadImage×2 | MiniMaxH3ReferenceToVideo×1 |
| mref | `b43f0723` | `b43f0723d91574ed…26e357` 恒等 | **0** | LoadImage×4 | MiniMaxH3ReferenceToVideo×1＋MiniMaxH3AddGuide×3 |

＝**三枚独立 `VAEEncode*` 节点各 0 直证复算成立**（起草席读数吻合＝encode 内化 wrapper 坐实）；三枚 sha 与母票 gk10 读数件 `.scratch/TK-FEAT-CONDCACHE-20261218-1/gk10-bsnapshot-i2v-r2v-mref.json` 三枚 sha256 逐字节恒等 ✓；mref「1 wrapper＋3 AddGuide」与 LoadImage 1/2/4 面逐项吻合 ✓（读数件 `b3-independent-scan.json`）。

### A-4 28 枚门面历史快照独立重放（§① 关键现读义务复算）

`.scratch/BREGSYNC-1217/facade-history-probe.json`（28 枚现算）只读重放＝独立 `VAEEncode*` 在位枚数与归因复算：

- 字面在位＝**4 枚**：`8c8e0d95`（4×VAEEncode→**全喂 ReferenceLatent**＝非切点 latent 链＝面外✓）／`447c1349`（VAEEncodeTiled→KSampler latent_image＋SeedVR2Conditioning vae_conditioning＝可命中✓·双消费者直证复算✓）／`0eed2cb8`（LoadVideo→VAEEncodeTiled→同上＝可命中·视频面✓）／`463c2038`（VAEEncodeAudio＝CONDENSEG cond=None 天然面外✓·`LATENT_ENCODE_CLASSES` 名册不含 Audio＝名册紧面兜住✓）；
- 收窄可命中＝**2 枚**（447c1349/0eed2cb8）✓；wrapper 内化（无独立 encode＋MiniMaxH3* 在位）＝**4 枚**✓；无 encode＝**20 枚**✓（4＋24＝28 自洽）；
- 四枚全图 `9011`/`9012` 注入号位碰撞扫描＝**零碰撞**（注入号面安全＝沿 9001/9002/910x 号面先例域）✓。

＝票面 §① 三族内化复核＋「H3 现网族零命中面」结论的读数面**全部独立复算吻合**＝票面「白纸登记」为实、非自掩。

### A-5 夹具挂点在场核验（G-L2 机械判点可行性）

现读 `comfy_gateway.py`（ANCHOR）：`_submit` :1497（模块级具名函数·A 腿提交点 :1842＝`_submit(dit_url, ag, "facade-"+tag+"-A")`＝monkeypatch `cg._submit` 可捕获 A 提交图＝**encode 腿零提交机械判点夹具可行**✓）；`_wait` :1508／`_ab_leg_b` :1758（:1890 调用点）／`_ab_save_face` :1801（FileLocator 直读先例＝具名 save_id 直读禁扫盘形制在册＝G-L3「未命中路 FileLocator 直读」挂点实存✓）；分派点现读 :1720-1721（cond 在位→tsplit／否则→ab）＝票面引用吻合✓；`reflatent_disk_free` monkeypatch＝新函数沿 `cond_cache_disk_free` 先例（母票 G-K9 三场夹具在册先例＝形制可抄）。
申报面在场核验：`plugin_declaration.json` grep `reflatent`＝**零命中**＝票面「ABSENT 零预装直证」✓；`plugin_declaration.py` `DECLARATION_ATTACHMENTS` 现值九枚闭集（…cond_cache, cond_cache_cap）＝票面「九枚在册＝载体二扩两枚归本票」✓；split_rules.py :56-62 扩展位注释「未来实例侧注册 LATENT 兼容的 AV 形桥＝家族表增行＋载荷型声明，闸自动放行（扩展位登记·零新增候裁）」现读在册✓＋`CACHE_CLASSES` img 桥 SaveLatent/LoadLatent :67 区在册✓；J-1 甲案载体面值现读：宿主钉解释器（start-proxy.bat 缺省序＝`C:\ProgramData\anaconda3\python.exe` 现存在场）PIL 版本现跑＝**9.4.0**＝票面「宿主解释器 PIL 9.4 在册可解」直证✓。

### A-6 载体一承载臂在册点名（G-L4 判据前置）

termdom 册（ANCHOR）现读 `rec(` 计数＝97 枚；G-L4 点名面逐名在场：F-a…F-h（8）✓／K-a1…a5·K-b·K-c·K-c0·K-c1（9）✓／R-a…R-f（6）✓／T12a-e（5）✓／T11a/b/b2/b3/c/d/e/f（8）✓＝载体一十格承载臂全部在册＝母票判词（`QA-NODE4-TK-FEAT-CONDCACHE.md` G-K1~K10 十格全绿＋收口登记 §三）在册＝G-L4「零回归点名」可判前提闭合。
G-L5 基线读数件在场＝`gk5-final-replay-with-fp.json`／`gk10-latent-face-readonly-probe.json`（工程窗＋QA 窗两套）✓＝「逐字节一致」对拍载体在场。

### A-7 O-2 机理现读复算（裁定三/G-L8 依据面）

`cond_fingerprint` 本体现读：`is_ref_cls` 类下**逐键**摘要——upload 键形制 LoadImage（`image`＋`upload` 两键）＝`upload:"image"` 字符串键值按路径摘要→input 根下无此文件→None＝fp None 假阴＝**母票 O-2 机理与票面陈述吻合**✓；载体二解＝`REFLATENT_FILE_KEY_FACES` 具名键族点名 `image` 键＝G-L8 夹具直证格机械可判✓；`cond_fingerprint` 本体零改＝G-L6 `d4d4b9cb` 恒等钉（A-2 已验）＝两态分明成立。

---

## 乙·票体四字段自包含性＝**齐＋自包含** ✓

票头登记区（票 ID／票型＝功能·单刀·新功能默认零流量／ANCHOR 实跑值／需求面值真源照誊标源／前置票两枚状态＋解锁引用／现册面值六段现读／候裁一枚声明／止痛归因不适用＋理由／三问可答三答齐／三域归属／产品闸状态／灰度具名声明必填兑现＝两附挂节出厂 false/0＋单点开关＋非布尔禁真值性猜值／claim 槽行如实申报）＋①目标（需求面值全誊＋适用面闭集＋开/缓开呈报）＋②规格（写域七件级＋禁动面零触碰清单）＋③验收（G-L1~L9 全机械格）＋④边界（话术红线三条／假命中窄面／H3 零收益白纸／tsplit 共存面外／同源引用纪律／回执与部署闸）＋租约段（engineer 臂八目＝七件＋scratch／architect 臂白纸无／deny 面含 data-defs 落位件＋RoundAbout 仓外白纸）＋状态机与串行闸注＋候裁单列一枚＋主理排裁三笔尾段＝全部引用载体路径甲节已验在场（唯一例外＝`EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1`＝主理排裁段「随窗出」＝复核轮 outbox 现读不在场＝与「候窗」口径一致＝见观察 O-3）。

## 丙·六判据逐项结论

### 判据一·需求面值照誊无走样＝**通过**

- 用户裁面「ref 输入多段 image/video 生成多段视频时每次重跑 VAE encode 成 latent 浪费性能」＝票 §① 首行照誊＋规格件 §10 :187 逐字同源比对**恒等**✓；
- rev-2 裁定 B 规格要点逐条对位：FV 行制（`"FV|<原面值>|<帧数>|<帧宽>x<帧高>|<fps 面值>|<mode>|<逐帧sha256序串联hex>"`＝票裁定二与规格件 §10 :188 **逐字一致**✓）／MEDIA_MAX_B＝2 GiB（票 `REFLATENT_MEDIA_MAX_B=2147483648` 面值恒等；名漂移＝规格件 §10 现文 `CONDCACHE_MEDIA_MAX_B` 属载体实例面命名＝票按载体二前缀落码＋勘正候修票另笔＋不私改 data-defs＝处置合规＝见观察 O-2 注）✓／要素③（VAE loader 类面值＋encode 节点全部非连线入参面值行＝与 §10 :189 对位✓）／命中跳 encode 子树（§10 :190「跳过 VAE encode 子树直注 latent load 注入面」↔票裁定四命中路「摘 encode 子树＋注 LoadLatent」✓＋§10 验收两态＝票 G-L2/G-L3 兑现✓）／落盘根（§10 :191 `GATEWAY_WORK/cache/reflatent_cache/` 逐字✓＋索引体例共用四界共用✓）／两附挂节（§12 预宣 `reflatent_cache false`/`reflatent_cache_cap 0` ↔票灰度段出厂落值逐项吻合✓）＝**要点零走样**。

### 判据二·验收格机械可判性（G-L1~L9 逐格）＝**九格全部可判**

| 格 | 判 | 依据（本窗现读） |
|---|---|---|
| G-L1 指纹纯函数 L-a…L-i | **可判** | 沿母票 F 系先例形制逐格＝fp 字面等/变/None 全可算；L-h FV 格＝GIF 逐帧夹具（PIL 9.4 在场 A-5✓）；L-i 四型段识别＝构造夹具四图各判＝可算 |
| G-L2 encode 腿零提交（重点） | **可判·夹具可行** | 机械判点＝`cg._submit` 桩捕获 A 提交图内 `LATENT_ENCODE_CLASSES` 类节点零在场＋9012 在场＝挂点 :1497/:1842 实存（A-5）＝沿母票 K-a3「T 提交计数 0」同款形制；第二次命中面＝缓存根保温件＋索引行＝夹具面自产（store 腿沿 K 系先例）＝全链可复跑 |
| G-L3 一帧改必 miss | **可判** | 字节摘要闭合＝F 系先例＋逐帧摘要＝第三次 A 图 encode 复现＝提交图断言＝可算 |
| G-L4 载体一十格零回归（重点） | **可判** | 承载臂 F/K/R/T11/T12 逐名在册现读（A-6）＝母票判词＋收口登记 §三 十格全绿基线在册＝逐名点名在场读数绿＝可机检 |
| G-L5 28 枚重放零扰动 | **可判** | 基线两读数件在场（A-6）＋票面归因读数（4/2/4/20）本席已独立复算吻合（A-4）＝新读数件 vs 母票读数件对拍＝可复算 |
| G-L6 零触碰与随滚（重点） | **可判** | 十五枚哈希钉独立重算 15/15 恒等（A-2）＝起草轮现算值可复核直证；`git diff --name-only` ⊆ 写域＋parity P1 滚更＋P0 16 不变＝母票同判据先例全链可跑 |
| G-L7 开关缺省零流量 | **可判** | json 出厂面值入链钉＋开关 False 现路字节恒等（零 9011/9012）＋缓存根零触＝沿 K-c0/c1 先例形制 |
| G-L8 O-2 具名键族 | **可判** | upload 键形制夹具（B 快照模板面即此形制＝gk10 读数件 widget_keys 直证在场）→fp 非 None＝载体二面闭合直证＋carrier-one 假阴如实注＝两态分明（A-7） |
| G-L9 回收水位 | **可判** | 沿母票 G-K9 三场先例逐字同制（monkeypatch `reflatent_disk_free`＋四界垫点＝挂点新函数沿先例可立） |

**渲染结果类对象核查（席律「机械锁绿≠验收绿」）**：本票验收面对象＝提交图结构断言／指纹字面／函数体哈希／索引行／盘面文件存在性＝**零渲染结果类对象**（出片面不入必判格＝沿母票 G-K 同构）＝无需渲染取证工件节＝判据面闭合。

### 判据三·内核-适配边界（零 ComfyUI 特定项泄漏入内核语义段）＝**通过**

- 本票＝载体二实装票＝**不触内核语义段**：`data-defs/cond-cache-kernel-spec.md` 入 deny（租约段白纸＋§② 裁定一「勘正候修票另笔另租另票＝不私改落位件」）＝Part A 现势零触直证路径在位✓；
- 票内新增 ComfyUI 特定项（`LATENT_ENCODE_CLASSES`/`REFLATENT_FILE_KEY_FACES`/LoadLatent·SaveLatent 号面/`MiniMaxH3*` 归因）全部落**适配层名册/现读登记语境**＝沿 G-K8 态乙先例（常量名册归位＋具名函数随件）＝与母票「内核三腿零字面」判据同构不扩；
- 新增两具名纯函数＝载体实例腿＝内核规格件 §10 接口位（FV 行制/要素③/命中语义）兑现面＝**规格→实装方向正确**；反证面：若实装窗把 ComfyUI 特定项写回 Part A＝G-K8① 六字面 grep 闸（母票先例 tests 文本腿在册）＋deny 租约双拦＝边界有闸。

### 判据四·三枚裁定段落值自洽＋主理排裁三笔与票面零矛盾＝**通过（话术自洽在册）**

- **J-1 落值＝甲** ↔票面自洽：票候裁单列甲案＝本席建议＋§④「若 J-1 判甲案＝mp4 解码失败→fp None＝该素材不可缓存（SeedVR2 视频枚 0eed2cb8 收益随解码腿载体＝如实呈）」＝落甲后票面无一处需改＝预案在位✓；J-1 随裁（解码腿删留＋L-h 夹具族随载体＝甲案夹具 GIF 族）↔G-L1 L-h 格面吻合✓；「视频族命中面随 H3 桥前置另案扩＝解码载体彼时随案并裁」与排裁段逐字呼应✓；
- **排程「开」与「H3 零命中面」读数并存话术自洽**＝票 §① 白纸「载体二在 H3 现网族零命中面」＋开/缓开呈报（收益闸在实例侧桥前置＝面外写权）＋排裁段「开」理由面值＝「内核腿兑现＋SeedVR2 族两枚命中＋未来非 H3 视频族先装有值」＋「H3 族核心场景零命中＝前置在面外」＋用户裁面如实呈报口径入排裁段＝**票面如实窄化宣称＝无「省重编 VAE」泛化话术**✓；§④ 红线①「禁跨票话术＝该收益只允许在本票自身兑现面宣称」＝排裁并存性由该红线承载＝自洽；（排裁段「SeedVR2 族两枚命中」读数口径见观察 O-1）；
- **H3 桥前置面外**＝票 §①「转前置另案登记＝不入本票写权域」＋排裁「outbox 件随窗出」＝两处口径一致✓（outbox 现读未见该件＝候窗状态一致＝O-3 登记）；
- 裁定一/二/三/四互洽面：裁定一「调用复用＝体零改」↔裁定二复用 `_condcache_file_digest`／裁定四复用 `_condcache_presweep_presubmit`↔G-L6 两枚恒等钉（A-2 验在）＝三处互相咬合✓；裁定三 G-L8 两态↔裁定二键族名册✓；裁定四禁动白纸↔§② 禁改函数体↔G-L6 哈希钉三处清单逐枚对齐（tsplit/ab_bridge/h3_leg 三枚皆在钉面）✓。

### 判据五·写域七件级零扩目＋禁动面完备性＝**通过**

- §② 七件↔租约 engineer 臂 path_globs 恰对位（七件＋scratch 读数件＝母票 §六「engineer 臂实例化漏枚」案型已修＝本票票内八目预列完备＝declaration 两枚入臂沿 S-5 沿例白纸）✓；architect 臂白纸无＝零对表勘正面自洽（data-defs 命名勘正另票）✓；
- 零扩目＝六件全部现枚内随件＝零新文件＝P0 计数 16 不变条款在位✓；
- 禁动面完备性：载体一全部臂（cond 三腿＋`_condcache_*`＋`cond_fingerprint`＋`CONDCACHE_*` 常量册）入哈希恒等反验✓（**含题面点名「载体一全臂零回改钉＝cond 三腿哈希恒等入 L6」＝三枚 d4d4b9cb/7f744f5e/1ae6ca4c 在 L6 钉面＝A-2 已独立验恒等**）；h3/tsplit/av/passthrough/配方面/申报其余节/真表/实例进程/ComfyUI 核心/docs/账本史件全列✓；deny 面含 RoundAbout 仓外白纸＋`data-defs` 落位件＋`.work/split_recipes/**`✓；
- 一处观察（不构成红）：G-L6 措辞「termdom T-9f src 读腿形制」——现读 T-9f 臂（:609）＝print 前缀清算腿（src 读腿族但非哈希腿）；哈希钉先例实体＝`t16_condcache_static`（G-K6 function-body sha256 腿）＝系注释性锚点引用精度微差（沿母票前例 S-6「注释性锚点非验收钉值」句式）＝见观察 O-2。

### 判据六·现读抽验一枚＝**完成·读数吻合**

题面指定＝独立重放 B 快照 i2v/r2v/mref 三枚独立 VAEEncode* 计数＝本席绕开回执、自 B 快照文件本体现读：**各 0**＝与起草席读数「各 0」吻合；三枚 sha256 与母票 gk10 读数件恒等；顺带全量 28 枚独立重放四值归因（4/2/4/20）全吻合＋9011/9012 零碰撞（A-3/A-4）。

## 丁·串行闸与租约预检

- 母票 CONDCACHE＝完结（收口笔 `996f011`＝ANCHOR 直证）·CONDENSEG＝closed＝零互斥现算✓；
- 在途核对：任务面板＋账本现读＝无在途 engineer 施工票（同件 `comfy_gateway.py`/`split_rules.py` 零在途写者）＝票面「零在途」自证成立（复核轮）；开工窗三核对形制（同件票收口笔在场＋P1 钉现值现算）在票内沿册✓；
- 租约候排裁绿后实例化＝排裁段「租约候票前复核绿后实例化（engineer 臂＝§② 七件级现枚随件零扩目）」＝本判词绿＝实例化前置满足（签发归 B2/主理，非本席）。

## 戊·观察项（不阻断放行）

- **O-1（口径注记·归主理收口话术面）**：排裁段开程理由「SeedVR2 族两枚命中」在 J-1 落甲后应读作「段识别可命中两枚／即时可缓存一枚（447c1349 图片面）＋0eed2cb8 视频面 mp4 解码失败→fp None＝不可缓存候视频解码载体另案」＝票 §④ 自身已白纸该面（「SeedVR2 视频枚收益随解码腿载体」）＝票面自洽无需改，惟收口/汇报话术取窄化口径防两账读数分裂；
- **O-2（引用精度微差·沿 S-6 句式）**：G-L6「termdom T-9f src 读腿形制」＝T-9f 现读为 print 前缀清算腿，哈希钉先例实体＝t16_condcache_static（G-K6）＝放行笔可随注一句锚点归位（注释性锚点非验收钉值＝不改不碍）；同笔登记规格件 §10 `CONDCACHE_MEDIA_MAX_B`→`REFLATENT_MEDIA_MAX_B` 命名勘正候修票在册＝本票落码名与值面值（2 GiB）双查无歧义；
- **O-3（状态在场登记）**：`EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1` 复核轮 `.collab/outbox/` 现读不在场＝与排裁段「随窗出」候窗口径一致＝桥前置另案落地前 H3 命中面扩=禁判面（票面已白纸）；
- **O-4（既有观察沿册）**：工作树未跟踪 `gateway/plugins/.work/`＝母票节点4 O-2 既有观察＝本席零触候归置。

## 己·总判

**判定＝可放行**（红 **0**·黄 **0**·观察 **4**＝均不阻断转正）。

票体四字段齐＋自包含；需求面值照誊与 rev-2 裁定 B 要点逐条对位无走样；G-L1~L9 九格全部机械可判（encode 腿零提交挂点实存夹具可行／L6 十五枚哈希钉独立重算 15/15 恒等／L4 载体一承载臂逐名在册基线在册）；内核-适配边界零泄漏（Part A 不触＋deny 在岗＋G-K8 先例闸可复用）；J-1 甲/排程开/H3 前置面外三笔与票面零矛盾＝票面如实窄化宣称无泛化话术；写域七件级零扩目＋禁动面完备（cond 三腿哈希恒等入 L6 已验）；现读抽验三枚独立重放读数吻合（各 0）＋28 枚全量归因复算吻合。须补项＝无（观察四枚＝话术口径/锚点精度/状态在场/既有观察＝放行笔可随带）。

## 庚·席位申报与白纸申明

- **白纸申明＝功能票零定级格**：本票票型＝功能（FEAT）＝定级条款不适用（D-20261218-GRADING 沿母票收口 §一白纸）＝本复核件**不出定级判词、不设定级格**；三问可答／候裁／话术红线判面已入丙节；
- 判词归签字席＝本件＝票前复核结论面（可放行＋观察清单）＝放行转正、租约实例化、节点1~3 三签、节点4 验收归各签字席/独立窗＝本席不自写自判（本席零触施工码＝票面尚未开工）；
- 写域＝`.collab/audits/`（本件一枚）＋`.scratch/QA-REFLATENT-PREV/`（读数三件）；票面/代码域/租约账本/`docs/`/`.archive/`/配方盘/RoundAbout 真源零写触（B 快照现读＝只读旁路＝零写直证）；**不 commit**（随主理收口笔入链·沿主理指令）；
- 全部直证＝本席现读复算（A-1…A-7），未采信账本外状态源；同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；
- claim 投递前对账义务＝本件零引用 claim 登记表实例件＝槽行义务不适用＝如实申报沿前票句式。

（QA-REFLATENT-票前复核-20261218 · TK-FEAT-REFLATENT-20261218-1 · 完）

# QA 可验收性签 · 节点1 · TK-FEAT-REFLATENT-20261218-1（参考素材输入面 VAE-encode latent 跨请求保温·载体二 reflatent_cache）· 2026-12-18

- 票 ID＝`TK-FEAT-REFLATENT-20261218-1`｜节点＝节点1「QA可验收性签」｜签种＝功能票前置签（节点1~3 三签之一）｜日期＝2026-12-18｜席位＝QA 白纸实例（qa-reflatent-sign·本窗单实例·未见同席第二并发实例）
- 引用件 sha256 指针（本窗现算）：
  - 票面件（draft 正文＋主理票前排裁段）＝`2eaf3c5af82329a0…`
  - 内核规格件落位件（`data-defs/cond-cache-kernel-spec.md`）＝`76efb63bd2114c5e…`（git blob `19bc5a5a`＝票头双值恒等）
  - 票前复核判词（`.collab/audits/QA-REFLATENT-票前复核-20261218.md`）＝`70052f216a978f14…`（＝链笔 `6876f8c` 登记值吻合）
  - 先例句式三枚＝`.collab/audits/QA-CONDCACHE-可验收性签-20261218.md`＝`1c5b65dbb3f67357…`／质量属性审计签＝`91c116034350286d…`／充分性签＝`9f0fd442998d5620…`
  - 28 枚快照探针（`.scratch/BREGSYNC-1217/facade-history-probe.json`）＝`e3083a2095e795c2…`（＝母票两窗同值＝三票共基线自证）
- 开窗锚＝HEAD `6876f8c`（票前复核判词入链笔）·ANCHOR＝`996f011`（CONDCACHE 收口笔＝票面锚定在场）·`git diff --name-only 996f011..HEAD` 现算＝**恰两枚治理件**（票 draft＋票前复核判词）＝代码/测试六件 ANCHOR..HEAD **零漂**直证
- 六件 blob HEAD 现算对拍＝`fb2a150d`（split_rules）／`d4536c4d`（comfy_gateway）／`23a97c6a`（plugin_declaration.py）／`0d2000b7`（plugin_declaration.json）／`cceb1d55`（selftest_termdom_rename）／`4d53a67e`（selftest_comfy_split_parity）＝与票面 §② 现钉逐枚恒等✓（＝票前复核 A-1 三方全等结论零漂沿认）
- 申报面现算＝`plugin_declaration.json` grep `reflatent`＝**0 命中**（HEAD 现值＝票面「ABSENT 零预装直证」在本窗复算成立✓）
- 工作树如实呈＝`?? gateway/plugins/.work/`（母票节点4 O-2 既有观察＝票前复核 O-4 沿册＝本席零触候归置）·tracked 零脏
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂票面在册件＋票前复核判词引用链＋仓内现码现读）＝投递前对账槽行义务不适用＝如实申报沿前票句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE）
- 签的性质与读数来源＝票前复核判词（`70052f21`＝可放行·红0黄0观察4）已在册＝**本签面引用其读数不重跑全量**（题面口径）；本窗义务＝①锚定面零漂现算（上行已跑）②**抽验一格**（见「抽验节」＝G-L6 哈希钉族 cond 三枚独立重算 3/3 恒等）③G-L1~L9 逐格可验收判定沿票前复核丙·判据二读数对位落签

## 抽验节（题面指定一格·本窗独立现算·不复用回执读数）

G-L6 哈希钉族抽 cond 三枚（`cond_fingerprint`/`cond_cache_lookup`/`cond_cache_store`＝载体一零扰动核心钉）：读腿形制现读先例实体＝termdom 册 `t16_condcache_static` `_body()`（:1359-1368＝`def <name>(` 行起至下一非缩进非注释行），对 HEAD blob 现算＝

`cond_fingerprint=d4d4b9cb`／`cond_cache_lookup=7f744f5e`／`cond_cache_store=1ae6ca4c`＝**3/3 与票面 G-L6 钉值恒等**（＝票前复核 A-2 全量 15/15 结论的抽样复算吻合＝起草轮现算值可复核性在本窗再证）

## 判据清单（G-L1~G-L9 逐格判「可验收/不可验收」）

| 格 | 判 | 依据（票前复核读数引用＋本窗现算对位） |
|---|---|---|
| **G-L1 指纹纯函数格 L-a…L-i** | **可验收** | 沿母票 F 系先例形制（可验收性签 G-K1 同构）＝fp 字面等/变/None 全可算；L-h FV 格＝J-1 甲案落值＝GIF 逐帧夹具（PIL 9.4.0 在场＝票前复核 A-5 现跑直证）；L-i 段识别四型＝构造夹具四图各判＝可算；`latent_segment_info`/`latent_fingerprint` 具名纯函数＝验收对象定形（裁定二落值） |
| **G-L2 encode 腿零提交（主机械判点）** | **可验收** | 机械判点＝monkeypatch `cg._submit` 桩捕获 A 提交图内 `LATENT_ENCODE_CLASSES` 类节点零在场＋9012 LoadLatent 在场＝挂点实存＝票前复核 A-5 现读（`_submit` :1497／A 腿提交点 :1842 具名调用）＝沿母票 G-K2「-T 后缀计数」同款形制；第二次命中面＝缓存根保温件＋索引行＝夹具面自产（store 腿沿 K 系先例）＝全链可复跑 |
| **G-L3 一帧改必 miss** | **可验收** | 字节摘要闭合＝F 系先例＋FV 逐帧摘要＝第三次 A 提交图 encode 节点复现＝提交图断言＝可算（内核 §10 验收两态之②兑现格） |
| **G-L4 载体一十格零回归点名** | **可验收** | 承载臂 F-a…F-h／K 系九名／R-a…R-f／T12a-e／T11 系八名逐名在册＝票前复核 A-6 现读（termdom 册 `rec(` 97 枚基数在册）；母票十格全绿基线（`QA-NODE4-TK-FEAT-CONDCACHE.md`＋收口登记 §三）在册＝逐名点名前提闭合 |
| **G-L5 28 枚重放零扰动** | **可验收** | 基线两读数件在场（`gk5-final-replay-with-fp.json`／`gk10-latent-face-readonly-probe.json`＝票前复核 A-6）；归因读数 4/2/4/20 票前复核 A-4 已独立复算吻合＝新读数件 vs 母票读数件逐字节对拍＝可复算；探针件 sha `e3083a20…` 本窗现算恒等（三票共基线） |
| **G-L6 零触碰与随滚** | **可验收** | 十五枚哈希钉＝票前复核 A-2 独立重算 15/15 恒等＋**本窗抽验三枚 3/3 恒等**（抽验节）；`git diff --name-only <ANCHOR>..HEAD` ⊆ §② 写域＝开工轮 git 现算（本窗已验 ANCHOR..HEAD 零漂＝开工后复跑即可）；parity P1 四钉滚更＋P0 计数 16 不变＝现册在场 |
| **G-L7 开关缺省零流量** | **可验收** | 出厂面值 `reflatent_cache {"value": false}` 入链钉＝json diff 现算（HEAD 现值 0 命中＝开工轮新增可核＝本窗已验 ABSENT 基线）；开关 False 态 A 提交图与现路字节恒等（零 9011/9012 注入）＋缓存根零触＝沿母票 K-c0/c1 先例形制（可验收性签 G-K7 同构） |
| **G-L8 O-2 具名键族** | **可验收** | upload 键形制夹具（`image`＋`upload` 两键 LoadImage）→`REFLATENT_FILE_KEY_FACES` 点名 `image` 键→fp 非 None＝载体二面假阴闭合直证＝夹具可构造（B 快照模板面即此形制＝票前复核判据二读数）；`cond_fingerprint` 现态假阴如实注＝两态分明＝机理票前复核 A-7 复算吻合 |
| **G-L9 回收与水位** | **可验收** | 沿母票 G-K9 三场先例逐字同制（可验收性签 G-K9 同构）＝monkeypatch `reflatent_disk_free`（新函数沿 `cond_cache_disk_free` 先例＝挂点可立）＋四界常量垫点；场景二判点＝拒存归因日志行字面（`reflatent refuse-store @fp=…`＝裁定四已钉）＋任务 success 并存＋缓存面零增长＝字面 grep＋断言双路可判；R 系四界自钉＋索引具名点删反验（禁扫盘三族零新面沿册） |

## 渲染结果类对象核查（席律「机械锁绿≠验收绿」）

本票验收面对象＝提交图结构断言／指纹字面／函数体哈希／索引行／盘面文件存在性／日志行字面＝**零渲染结果类对象**（出片面不入必判格＝G-L2 夹具 monkeypatch `_submit`/`_wait`＝零真实提交零 GPU 零出片；G-L5＝离线快照重放）＝无需渲染取证工件节＝判据面闭合＝签可沿机械格成立。

## 注记（均不改判、不阻签）

1. **票前复核观察四枚沿册引用**＝O-1（排裁段「SeedVR2 族两枚命中」收口话术取窄化口径＝J-1 落甲后应读作「段识别可命中两枚／即时可缓存一枚图片面＋0eed2cb8 视频面 mp4 解码失败→fp None 候另案」）／O-2（G-L6「T-9f src 读腿形制」系注释性锚点＝哈希钉先例实体＝`t16_condcache_static`＝本窗抽验已按后者形制跑＝锚点归位不改判）／O-3（`EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1` 开窗时点 outbox 不在场＝与「随窗出」候窗口径一致；本窗收口时点现读**已入链**＝链笔 `3e23dcf`＋件 sha256 `a7d7ea3f…`＝候窗→在场状态迁移如实登记＝桥语义两型取舍归对面沿件）／O-4（工作树未跟踪 `.work/` 既有观察）；
2. **行号面值非验收钉值沿 S-6 同式**＝票内 :1497/:1842/:1720-1721 等系起草轮现读＝验收对象＝函数体哈希与语义＝非行号；
3. **规格件 §10 `CONDCACHE_MEDIA_MAX_B`→落码 `REFLATENT_MEDIA_MAX_B` 命名勘正候修票另笔在册**（票裁定一白纸＝不私改 data-defs）＝验收轮数值面值（2147483648）单源指 §10＝名值双查无歧义。

## 结论行

**可验收性签＝通过（无条件签·附注记三枚不阻）**＝§③ G-L1~G-L9 九格逐格判「可验收」＝全部机械可判可复跑：夹具挂点（`_submit`/`_wait`/`_ab_leg_b`/`_ab_save_face`/`reflatent_disk_free`/四界常量）经票前复核 A-5 点名在场、本窗锚定面零漂复算成立；encode 腿零提交主判点（提交图类节点零在场＋9012 在场）实体可判；G-L6 哈希钉族本窗抽验三枚 3/3 恒等（全量 15/15 引用票前复核读数不重跑）；J-1 甲案落值后 L-h 夹具族定形（GIF）＝验收格无悬空面值。

（QA 可验收性签 · TK-FEAT-REFLATENT-20261218-1 节点1 · 完）

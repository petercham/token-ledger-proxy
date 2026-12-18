# QA 可验收性签 · 节点1 · TK-FEAT-CONDCACHE-20261218-1（跨会话输入 hash 缓存命中机制·载体一 cond 桥内容指纹缓存）· 2026-12-18

- 票 ID＝`TK-FEAT-CONDCACHE-20261218-1`｜节点＝节点1「QA可验收性签」｜签种＝功能票前置签（节点1~3 三签之一）｜日期＝2026-12-18｜席位＝QA 白纸实例（qa-concache-sign·本窗单实例·未见同席第二并发实例）
- 引用件 sha256 指针（本窗现算）：
  - 票面件（draft v1＋rev-1＋rev-2＋放行登记＋rev-2 收讫段·rev 冲突以 rev-2 为准）＝`7344373202d82189…`
  - 内核规格内容稿 v1（`.collab/architect/cond-cache-kernel-spec-内容稿-v1.md`）＝`1ef692990aa4e5dd…`（＝主理转达指针 `1ef69299` 前 8 吻合）
  - 先例句式件（`.collab/audits/QA-CONDENSEG-前置签-20261218.md`）＝`203b49bfd8c7a6d4…`
  - 28 枚快照探针（`.scratch/BREGSYNC-1217/facade-history-probe.json`）＝`e3083a2095e795c2…`（＝CONDENSEG 窗同值＝两票共基线自证）
- 开窗锚＝HEAD `e625dee`（CONDCACHE 规格件内容稿笔）·链条笔现读在场＝`f3e0976`（两票放行＋S-1..S-6 钉值）／`b6bfac9`（CONDENSEG 收口＝串行闸核对③兑现＝G-K4 点名前提在岗）／`f212916`（搬桶开工＋租约两臂入账）·`.collab/ledger/leases.jsonl` 末三笔＝CONDCACHE architect 臂 `85e2debb…`＋engineer 臂主体＋engineer 补目 `52fcc2f8…`（S-5 declaration 扩目）在场
- 钉码咬合现算＝ANCHOR `b0286e8` 四 blob＝`762e5fb6…`／`97b01b3b…`／`e5184650…`／`b5adb1ee…` 与票 §② 现钉逐字恒等；HEAD 现值＝split_rules `7adcb7c9…`（＝CONDENSEG 载荷后新钉＝parity P1 已滚＝核对①在册）／comfy_gateway `e33b9e07…`（＝REFWIRE 收口值＝核对①在册·无本票外漂移）／declaration 两枚＝ANCHOR 值零漂（本票开工轮随修口径滚更＝合法）
- 工作树如实呈＝` D .collab/tickets/drafts/TK-FEAT-CONDCACHE…md`（＝HEAD 内旧 draft 实例仍在＋本地删除未入链＝观察项 O-1）＋`?? .collab/product/…CONDCACHE-产品交付签…`（产品席在途工件＝本席零触）＋`?? gateway/plugins/.work/`（CONDENSEG O-2 既有观察＝零触）
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂票面在册件＋仓内现码现读＋哈希对表）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME/CONDENSEG 先例句式）
- 签的性质＝票已由主理放行（`f3e0976`＋rev-2 收讫笔）＝本签＝节点1 白纸签面补全（追签性质·沿 CONDENSEG 先例）＝本席不评放行决定本体、只判 §③ 验收格机械可判性

## 判据清单（G-K1~G-K10 逐格判「可验收/不可验收」）

| 格 | 判 | 依据（本窗现读·夹具挂点/判点实体在场核验） |
|---|---|---|
| **G-K1 指纹纯函数格** | **可验收** | 命令＝`python tests/selftest_termdom_rename.py` exit 0＋F-a…F-h 全绿＋既有臂零回改。夹具前提现读在场：册已用 `os.environ["GATEWAY_WORK"] = TMP`（:138＝素材 temp 夹具可行）；`structure_signature`（split_rules.py:478）＝F-h 对比对象可调用；`cond_split_info`(:320)/`cond_stale`(:395) 在场＝F-g cond=None 族构造可行；F 系＝纯函数入参图内联夹具（沿 T11/T12 形制在册）＝全机械判 |
| **G-K2 三段腿行为格（腿提交计数＝主判点）** | **可验收** | monkeypatch 三挂点现读在场＝`cg._submit`(comfy_gateway.py:1497)／`cg._wait`(:1508)／`cg._aux_pick`(:1658) 皆模块级具名函数；判点实体在场＝T 提交 client_id 字面 `"facade-"+tag+"-T"`(:1930)＝「被调集合无 -T 后缀」可机检；`job.legs.append(("T", aux_url))`(:1931)＋`job.legs` 结构(:312)＝「legs 面无 ("T",…) 行」可机检；`GATEWAY_WORK` 指 temp＝env.py:102 环境变量优先律在册＝夹具面可行。J-2 甲案落定＝命中 emb 名面值随裁滚字面已票面登记＝验收轮真源＝规格件 §9.4（缓存根保温件＋embeddings 当发瞬时件当发删）＝判点闭合 |
| **G-K3 容量与回收格** | **可验收** | 三常量（＋随滚四界＝水位界格面归 G-K9 两格不重叠沿票注）＝模块级常量夹具可 monkeypatch（票 §裁定三/rev-2 C-1 白纸在册）；判点＝索引行数＋文件删除坐实＋「禁扫盘反验」＝tests 文本 grep（夹具面零 `os.listdir`/`os.walk`/通配符新调用）＝文本腿可机检 |
| **G-K4 CONDENSEG 五格零回归点名** | **可验收** | 前提已兑现＝CONDENSEG 收口 `b6bfac9` 落 HEAD（放行次序落字＝CONDENSEG 先＝票 §状态机注走通）；T12a-e 五枚＋T11 系逐名现读在场（termdom 册 :661-722＝T11a/b/b2/b3/c/d/e/f 八名＋:765-821＝T12a-e 六 rec）＝stdout 逐名点名形制＝CONDENSEG 窗 73/0 先例同册可复跑 |
| **G-K5 在册快照离线重放格** | **可验收** | 探针件在盘（sha `e3083a20…`＝CONDENSEG 窗现值恒等＝28 枚基线两票共证）；cond=None 两枚 sig 钉值 `a04f072f6f3585d3`/`eb9af02421d3d180`＝与 CONDENSEG 基线件 flip 两枚钉值逐字吻合＝预言面可复算；derive/cond_split_info 逐字节对＋fp 腿 28 枚逐枚演出＋26 枚零新增红＝全离线机械 |
| **G-K6 零触碰与随滚格** | **可验收** | 三钉对象现读在场＝`_ab_bridge_paths`(:1778)／`_run_h3_three_leg`(:2015)／h3 T 段命名区段（现读 :2039-2044 区段＝票头 :1983-2050 系起草轮行号漂沿 S-6 同式＝函数体文本哈希对象＝tests 文本腿形制沿 termdom T-9f src 读腿先例在册）；`git diff --name-only <ANCHOR>..HEAD` ⊆ §② 七件＝git 现算；parity P1 四钉＋P0 计数 16 不变＝现册在场；点名 selftest 族＝CONDENSEG 窗七册全绿基线在册＝不新增红可对表 |
| **G-K7 开关缺省零流量格** | **可验收** | 出厂面值 `cond_cache {"value": false}` 入链钉＝json diff 现算（现 HEAD json blob 尚无该节＝开工轮新增可核）；夹具面命名前缀字面恒等对象在场＝`"conditioning/facade_"+tag+"_ts"`(:1919-1920) 字面在码＝行为＋文本双判；收口全删＝现语义既有腿 |
| **G-K8 内核规格自洽格** | **可验收** | ①本窗已预跑＝内容稿 Part A（§1–§8 行域）点名六字面 `LoadImage`/`embeddings`/`conditioning/`/`910%d`/`GATEWAY_WORK`/`safetensors` grep 读数 **0**（命中行全落 §〇照誊行/Part B/Part C 自证行＝§14 自证口径定义域外）＋验收表述「任何三段式后端可实现」字面在场 ×3（:16/:127/:228）；②态乙（S-4 钉值）＝内核三腿名钉死（`cond_fingerprint`/`cond_cache_lookup`/`cond_cache_store`＝§9.1）＋tests 文本腿点名＝开工轮对象＝判据两态皆机检（主理放行判语同判） |
| **G-K9 磁盘水位格** | **可验收** | 垫点在场＝`cond_cache_disk_free` monkeypatch 位（具名小函数开工轮新增·`import shutil` comfy_gateway.py:41 已在册＝零新 import 断言可核）＋四界常量夹具可 monkeypatch；场景二机械判点＝**拒存日志行＋任务 success 并存**＝日志行字面已钉票 C-4（`condcache refuse-store @fp=<fp> free=<bytes> need=<bytes>`）＝字面 grep 可判＋夹具面任务结果断言可判＋缓存面零增长坐实；场景三＝None→现 tag 路＋success 可判；`shutil.disk_usage`＝单路径 stat 族＝禁扫盘反验注沿 G-K3 不冲突 |
| **G-K10 ref latent 格** | **可验收（③在岗格）·①②登记预留如实** | ③＝28 枚快照重放逐字节一致＋段识别读数逐枚照登＋i2v/r2v/mref 三枚点名＝识别只读旁路＝离线机械可判（探针件同上）；①②（VAE encode 零提交/一帧改必 miss）＝随载体二实装票兑现＝主理 rev-2 收讫笔「两态如实认可」＝预留格白纸在册＝不构成本票缺格 |

## 渲染结果类对象核查（席律「机械锁绿≠验收绿」）

本票验收面对象＝纯函数读数／`_submit` 调用计数／legs 行列／索引行与文件存在性／文本哈希与 blob 恒等／日志行字面＝**零渲染结果类对象**（G-K2 夹具 monkeypatch `_submit`/`_wait`＝零真实提交零 GPU 零出片；G-K5/G-K10＝离线快照重放）＝无需渲染取证工件节＝判据面闭合＝签可沿机械格成立。

## 注记（均不改判、不阻签）

1. **G-K4「T11a-f 七枚」计数面值歧义沿册**＝该歧义已在 CONDENSEG 票链被放行笔 S-3 逐名钉死为八名（T11a/T11b/T11b2/T11b3/T11c/T11d/T11e/T11f）＝本票验收轮取逐名枚举为真源（沿 CONDENSEG 前置签注记先例）。
2. **G-K8① 量测域划界注**＝内容稿 §〇（:17）含用户裁定照誊行内 `conditioning/latent` 字面——§14 自证口径白纸定义量测域＝Part A（§1–§8）行域＝照誊行在域外＝读数 0 成立；执行窗 grep 脚本按 §1–§8 行域切＝防误量测。
3. **行号面值非验收钉值沿 S-6 同式**＝票 §②/G-K6 内 :1983-2050 等区段面值系起草轮现读＝CONDENSEG 载荷后已漂（现读 :2015 def/:2044 submit）＝验收对象＝函数体文本哈希与区段语义＝非行号。
4. **观察项 O-1＝票面两实例并存**＝HEAD 内 `.collab/tickets/drafts/` 旧 draft 实例未随搬桶笔退场＋工作树本地删除未入链＋两实例内容 DIFF（旧＝放行前版）＝账本卫生面候主理收口处置（本席零触不 add）；验收与签件一律以 `tickets/` 新路径实例为真源。

## 结论行

**可验收性签＝通过（无条件签·附注记四枚不阻）**＝§③ G-K1~G-K10 十格逐格判「可验收」＝全部机械可判可复跑：夹具面 monkeypatch 口径挂点（`_submit`/`_wait`/`_aux_pick`/`cond_cache_disk_free`/四界常量/GATEWAY_WORK env）逐一点名在场；腿提交计数主判点（`-T` 后缀 client_id 计数＋legs 行制）实体在码；G-K9「拒存日志行＋任务 success 并存」两判点均有字面钉值与夹具断言路径＝机械可判性成立。

（QA 可验收性签 · TK-FEAT-CONDCACHE-20261218-1 节点1 · 完）

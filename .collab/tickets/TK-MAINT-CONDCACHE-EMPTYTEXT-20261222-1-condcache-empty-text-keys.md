# 施工票：C 侧 cond 缓存防护——closure 文本键空值拒存（维护·功能变更·微档）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1`
- 票型：维护·功能变更（轻量工作分支·微档·甲案单点收敛）
- 起草席位／修票权席位：架构席 `cache-guard-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`c278bc5`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-22）
- 前置票：无（本票与 KEYGATE/PLUGCARD 等票零触码面交集；与载体一 CONDCACHE 原票为「原机制在册＋本票防护收紧」承继关系非互斥）
- 候裁点：零枚（主理人已裁＝做甲案；用户 L0 裁「该干的直接干」；裁决件 §三建议已定调，本票只细化落点不改方向）
- 候处置完成条件：无
- 止痛归因声明：不适用（防护票非缺陷兜底；根因在上游 A 侧丢参，本票＝C 侧止损面，两面无依赖并行）
- 裁决件真源＝`.collab/architect/裁决-C侧缓存防护-空caption拒存-20261222-v1.md`（架构席草案·主理人 2026-12-22 裁做甲案）；事故锚＝`.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`；方向锚＝`.collab/evidence/MUSIC3-00016-提示词缓存链核验-20261221.md` §判据 4
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**零新机制**＝防护落在既有具名纯函数 `cond_fingerprint`（split_rules.py:178）None 出口清单加第六型（只紧不松族沿五型先例）；缓存 lookup/store 两面守卫（comfy_gateway.py:3238 `if cfp`／:3335 `if cfp`）现成天然跳过＝零新开关零新腿零新探测；
  - ② 状态持有问＝**零新盘上状态面**＝防护判定为纯函数返回值收紧（无状态）；存量清理走缓存根 index.json＋条目件现势形制（工具化一次清·§②-4）＝零第二本账；
  - ③ 失效归属问＝防护腿失效＝检查不生效（fp 照算＝回缩到防护前语义）＝失效方向为「恢复旧行为」而非「误杀正常请求」＝风险面单向；正常请求误伤零路径（检查只针对文本键在场且值为空串/纯空白）。
- 三域归属：插件代码域（split_rules.py 指纹腿＋两守卫册）＋运维数据面（缓存根存量清理·一次性）；零契约域零 docs 域零内核域
- 威胁实例背书＝事故实件直证＝`facade_cfp_e0d8c7215f43e47ae819ed88_pos/neg.safetensors` 离线重算确证（裁决件 §〇-8：caption=""、lyrics=""、seed 全 0 模板原值图指纹已入库可被跨作业命中＝issue #9/#10 污染形态）
- 产品闸状态＝用户 L0 直拍（「该干的直接干」2026-12-22）＝产品闸在场；零对外报文新增＝零对外词汇新增
- 产品符合性确认＝验收格全机械可判（①-⑥ 判据皆纯函数直证＋在册读数对拍）；关键例子＝见 §③
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指裁决件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿 KEYGATE 票先例句式

## ① 目标（需求面值全誊·裁决与裁定在册）

主理人裁（2026-12-22）：采纳裁决件 §三建议＝**甲案**——`cond_fingerprint` 指纹腿增第六型 None 出口：closure 内节点具名文本键其值为空串/纯空白时 `return None`＝该发不可缓存。效果链＝cfp None → 缓存 lookup/store 两面天然跳过 → 该发走现 tag 命名照常执行＝空 caption 图永不入库、永不命中，上游丢参污染链在 C 侧物理截断（裁决件 §1.1 甲案）。

1. **文本键名册**＝另立新册 `CONDCACHE_TEXT_KEYS`＝首刀只钉 caption/lyrics 两枚文本键（MUSIC3 域现读实证键）；**不触** `split_rules.py:151` `CONDCACHE_FILE_REF_CLASSES` 素材名册；册留开集注释「后续域扩键随票」（主理人裁·裁决件 §三）；
2. **归因日志**＝随甲案加一行具名归因（形如 `[gateway] condcache skip-fingerprint: empty_text_keys`，沿 comfy_gateway.py:2859 ditout refuse-store／:2545/:2559 reflatent refuse-store 归因先例）＝运维可观测「为何该发没进缓存」（主理人裁·落点裁定见 §②-3 白纸）；
3. **存量缓存件处置**＝随票一步工具化清理既有空值指纹条目（e0d8… 毒条目＝缓存根 `CONDCACHE_ROOT`＝`env.work_dir()/cache/cond_cache/` 现读定位，comfy_gateway.py:2921）＝存量污染面一并清（主理人裁「工具化一次清」面·落位见 §②-4）；
4. **测试连带**＝守卫册两册滚更＋新夹具（§②-2/§②-3）；
5. **载体二不随动**＝`reflatent_cache` 首刀零触（latent 域同族事故再评估＝YAGNI 准入·裁决件 §三·主理人裁在册）；
6. **灰度判据**＝开关复用 `cond_cache.value` 总闸现势（防护随指纹腿生效，无独立开关）＝见 §④。

### 缺口盘点（裁决件在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 空值指纹（e0d8…）可入库跨作业复用＝上游丢参污染扩散（§2.1-1 核心收益面） | **本票主修面**＝第六型 None 出口物理截断 |
| G-2 | 存量 e0d8… 条目已入库、LRU 回收前持续可命中、无自愈（§2.3-2） | **本票随刀面**＝工具化一次清（§②-4） |
| G-3 | 上游 A 侧 MCP 腿丢参根因 | **票外面**＝上游修复面另案（本票＝C 侧止损面·裁决件 §三解耦并行裁定） |
| G-4 | 载体二 reflatent_cache 同族空值指纹风险（§2.2-4） | **首刀不随动**＝latent 域同族事故再评估（YAGNI·主理人裁在册） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

1. `gateway/plugins/comfy_split/split_rules.py`（指纹腿防护主面）
   - **增常量册** `CONDCACHE_TEXT_KEYS`（建议落位＝`CONDCACHE_FILE_REF_CLASSES` 邻域 :151 之后同段）＝面值 `{"caption", "lyrics"}`（键名闭集·首刀两枚）＋载注白纸两行：「后续域扩键随票」开集注释＋「不触 CONDCACHE_FILE_REF_CLASSES 素材名册·文本键与素材键两族分立」声明；
   - **改函数体** `cond_fingerprint`（:178-242）＝closure 扫描段（:210 起逐节点循环内）增第六型检查：closure 内节点的 `inputs` 具名键 ∈ `CONDCACHE_TEXT_KEYS` 且值为字符串且 `strip()` 后为空（空串/纯空白）→ `return None`；判定语义白纸三条（票面定值·工程师席不得现场改判）：
     - a. **只判字符串面值**＝键在场但值非字符串（如 None/数字）不属本型（该值走 V 行照算＝非空值语义不在本型射程）；连线入参（list 形制）不属本型（无面值可判＝S 族承载零扰）；
     - b. **检查时点**＝与该节点其余键同循环内判定（先于/后于该节点 V 行 append 皆可，判定为纯函数早退语义无副作用）＝任一击中即全图 fp None＝**零新增行族**＝正常图（无空文本键）指纹值与改前**逐字节恒等**（V/F/S 三族行集零变＝哈希钉滚值仅源于函数体字节变非指纹语义变）；
     - c. **docstring 随动**＝None 出口清单（:196-200）五型在册文追加第六型一行「⑥ closure 内具名文本键（CONDCACHE_TEXT_KEYS）值为空串/纯空白＝提示词缺位族＝该发不可缓存（只紧不松）」；
   - **禁动面（本文件内）**＝`CONDCACHE_FILE_REF_CLASSES`（:151）/`CONDCACHE_MEDIA_SUFFIXES`（:155）/`_condcache_file_digest`（:159）/载体二全族（`latent_fingerprint`/`latent_segment_info`/`_reflatent_fv_line` 及 :254+ 段载注）/`cond_split_info`/`apply_cond_t`/`apply_cond_d`/`derive`/`resolve_recipe`/`structure_signature` 函数体一律字节零触。
2. `tests/selftest_comfy_split_parity.py`（常量册哈希钉滚值＋None 出口格）
   - **随动** PINNED 册 `split_rules.py` 钉（:142）＝原值 `2235a0eed2b0eb1074d4a47ef4bc9fbd5477b668` 随施工后现值现算滚更＋随修注沿册（rev-CONDCACHE-EMPTYTEXT 形制·旧→新对注）；
   - **增格**＝None 出口六型格在册面补第六型直证（沿 F 系格形制内联夹具零仓外文件）；
   - **禁动面**＝其余 PINNED 枚零触；P0/P2/P3 其余判据零改。
3. `tests/selftest_termdom_rename.py`（F 系指纹格随动＋函数体哈希钉滚值）
   - **随动** t13 `t13_condcache_fingerprint`（:1001-）F 系指纹格＝新增三钉：F-i 空 caption 夹具（caption=""＋lyrics=""）→ fp None（拒缓存直证）；F-j 纯空白 caption（"   "）→ fp None；F-k 正常 caption（非空）→ fp 照算非 None 且与改前同图指纹值恒等（**零误伤直证＋语义恒等直证双件**）；夹具沿 t13 现势 `_mk()` 内联形制（caption 面经 `CLIPTextEncode.text` 键系＝键名册实际键面值以施工轮现读 music3 图实证为准，若现读键名非 caption/lyrics 面值则停手上报不得现场改册）；
   - **随动** G-L6 钉（:2452-2456）`("sr", "cond_fingerprint")` 哈希钉＝原值 `d7be16152e2bb9eb007a8b27ac7efc6bc69506b4878f63be9dff3d85a7daed2a` 随施工后现值现算滚更（_body 形制·随修注沿册）；
   - **随动** t24 G-D6 `zero_pins`（:3227-3231）`("sr", "cond_fingerprint")` 同值同滚（_body3 形制·与 G-L6 同笔收敛＝一次改判一钉零二次滚沿册）；
   - **随动** t20 :1635-1640 G-K8② 内核三腿函数体点名字面读数格＝若该格含 cond_fingerprint 源面字面断言则随第六型在册文随动（施工轮现读定夺，格面值零改判）；
   - **禁动面**＝G-L6/G-D6 其余在册钉全族恒等零滚（载体一 cond 三腿除 cond_fingerprint 一枚外／`_condcache_*` 全族／载体二九腿／tsplit/av/h3 族零触）；其余格零触。
4. **存量清理面（工具化一次清·主理人裁定）**＝新件 `gateway/plugins/comfy_split/condcache_purge_tool.py`（落位沿 `gateway/keybook_tool.py` 工具先例＝插件目录内独立工具件非网关运行时腿）＋随件自测 `tests/selftest_condcache_purge_tool.py`：
   - 行为规格＝读 `CONDCACHE_ROOT`（comfy_gateway.py:2921＝`env.work_dir()/cache/cond_cache/`·起草轮现读在册）index.json → 筛 fp 前缀命中在册毒条目面值（在册＝`e0d8c7215f43e47ae819ed88`·裁决件 §〇-8 实证；工具判据面值＝「fp 值 ∈ 显式点名清单」非模式猜删）→ 点名删除对应条目件（`facade_cfp_<fp>_pos/_neg.safetensors` 族）＋index.json 摘行＋一行归因 print；**默认 dry-run 列出待删清单，实删须显式旗标**；锁纪律＝实删经 `_CONDCACHE_LOCK` 同锁语义（工具独立进程运行窗须在缓存开关关态或网关停态＝票面白纸运维约束，工具启动时提示）；
   - 自测规格＝夹具 TMP 缓存根：有 e0d8 条目＋一正常条目 → dry-run 零删／实删只删点名条目＋正常条目字节恒等；
   - **禁动面**＝comfy_gateway.py 本体零触（工具为独立脚本非运行时挂腿）；缓存根目录结构/index 形制零改。
5. `.collab/tickets/`＝本票票面（已落件）；`.collab/returns/engineer/`＝施工回执落位；`.scratch/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1/`＝取证目录。

**归因日志落点白纸（主理人裁授权点·本票裁定）**：

- **裁定＝归因 print 落 `comfy_gateway.py` 调用面，不落 split_rules.py 指纹腿**。理由＝split_rules.py 全册纪律为**零 IO 零 print 纯函数面**（`cond_fingerprint` docstring 自证「具名纯函数·零 mutation」，全册无一处 print）＝向指纹腿注入 print 即破纯函数纪律且触 `("sr", "cond_fingerprint")` 函数体钉的「纯函数体零 IO」语义；而调用面 :3235 `cfp = split_rules.cond_fingerprint(g, cond)` 处增一行 `elif cond_cache_switch_face():` 已判真后的归因分支，恰沿 :2859/:2545 refuse-store 归因先例同制。
- **改面闭集（comfy_gateway.py 内·白纸三条）**＝① 只允许在 :3234-3238 开关段内加**一行 print 归因**（形如 `print("[gateway] condcache skip-fingerprint: empty_text_keys", flush=True)`·触发条件＝`cfp is None` 且开关开且总闸真值面）；② **禁改写入腿逻辑**＝`cond_cache_store` 及其调用段 :3335-3350 零触；③ `run_generic_tsplit` 函数体哈希钉随此一行滚值（G-D6 在册钉 :3189 族现值 `f34ba638fb5b…` 滚更＋随修注）＝该滚值系本白纸授权写面直证，非违钉。
- **print 触发面注记**＝`cfp is None` 成因含既有五型＋新第六型＝归因行文案固定为 `empty_text_keys` 族须能区分成因：施工细则＝第六型判定命中信息**不经指纹腿返回值携带**（纯函数签名零改·返回仍 str|None）＝归因行以「cfp None 即打通用行」收口，文案定为 `[gateway] condcache skip-fingerprint (fp=None): not-cacheable this job`（通用族）＝**若工程师席认为需要六型细分归因，停手上报候裁，不得自行扩指纹腿返回形制**。

**禁动面（零触碰清单·验收⑥对拍面）**：

- `gateway/plugins/comfy_split/comfy_gateway.py` 除 §②-3 白纸授权之一行 print 外全文件零触＝写入腿逻辑（:3335-3350）/`cond_cache_store`/`cond_cache_lookup`/索引腿/回收腿/开关腿/容量腿字节恒等（G-L6/G-D6 在册钉恒等直证）；
- `split_rules.py` 内除 §②-1 声明三面（新常量册＋cond_fingerprint 函数体＋docstring 出口清单行）外零触＝素材名册/摘要腿/载体二全族/配方族恒等；
- 契约键零新增零改（`CONTRACT_ID`/申报面/路由面零动）＝零契约滚版（裁决件 §1.3）；
- config 键零新增零改＝`cond_cache.value`/`cond_cache_cap.value` 申报段零触（灰度载体复用现势总闸）；
- 载体二 reflatent_cache 全族零触（YAGNI 准入在册）；载体三 ditout 全族零触；
- `docs/**` 零触；现网进程零触（**禁杀禁启禁重启**）；链上史件零回改、账本零手写；
- `C:\Work\ComfyUI-cu130\**`（仓外件·零改）。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（空 caption 图 fp None 直证）**＝`tests/selftest_termdom_rename.py` t13 新钉 F-i（caption=""＋lyrics="" 夹具）＋F-j（纯空白 caption）直证 `sr.cond_fingerprint(g, c) is None`＝测试册复跑全绿直证；
- **验收②（正常 caption fp 照算直证·零误伤）**＝t13 新钉 F-k＝非空 caption 夹具 fp 非 None 且 24 位字面＋**同图双算恒等**＋指纹值与改前基线一致（改前基线＝施工前对同夹具实算值·回执附读数）；
- **验收③（六型 None 出口格全绿）**＝parity 册 None 出口格（F-e 未知类引素材/F-f 素材缺位/F-g cond=None 既有五型在册格）＋第六型新格全绿＝两测试册复跑零红直证；
- **验收④（守卫册滚更后全绿）**＝`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_termdom_rename.py` 两册独立复跑全绿＝PINNED 钉/G-L6/G-D6 滚值与施工后码面现值现算一致（G-K8②/t20 读数格随动在场）；
- **验收⑤（存量 e0d8 毒条目清理直证）**＝清理工具自测册 `tests/selftest_condcache_purge_tool.py` 全绿（dry-run 零删/实删点名删/正常条目恒等三格）＋**实删步**＝对现势 `CONDCACHE_ROOT` 运行（开关关态窗）实删 e0d8… 在册条目＋回执附删前 index.json 快照/删后快照/一行归因读数三件；若起草后现势缓存根无 e0d8 条目（已被 LRU 回收或从未落盘）＝回执如实登记「零毒条目现势」并附目录 listing 直证＝视同验收⑤过（清理目标为零态即达成）；
- **验收⑥（禁动面零触）**＝`git diff --stat` 写域外零文件＋写域内 diff 对拍本票 §② 声明闭集逐面核验：comfy_gateway.py 仅 §②-3 白纸授权一行 print 区段（+`run_generic_tsplit` 钉滚值随动）；split_rules.py 仅新常量册/第六型检查/docstring 出口清单行三处；G-L6/G-D6 其余钉恒等零滚；契约键/config 键/路由/config.json 零改；
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）；
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主；清理工具实删步只在缓存开关关态窗运行（§②-4 运维约束）。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 载体＝**无新开关面**＝灰度载体＝`cond_cache.value` 总闸现势（缺省 false＝出厂零流量＝防护生效范围随总闸；总闸开态下防护随指纹腿即时生效）＝换码装载时点本身（四段部署流程＋人类闸沿册＝L2 用户专属）；
- **GR-1 放行向**＝正常 caption 请求（caption 非空）指纹照算、缓存 lookup/store 行为与改前字节对等恒等＝零误伤（验收②直证面）；
- **GR-2 拒存向**＝空 caption 请求（文本键空值）fp None＝零入库零命中＋归因一行在册＋该发走现 tag 命名照常执行任务面 success 不变（验收①直证面·沿 :2545/:2859 先例纪律）；
- **GR-3 存量向**＝清理后 `CONDCACHE_ROOT` 内零 e0d8… 前缀条目（验收⑤快照直证）；
- GR-1/GR-2/GR-3 机械判据面＝上述夹具测试册＋快照读数＝**本票零现网灰度量测**（缓存开关缺省关态＝零现网流量面）；
- **重启网关窗归用户排**＝生产环境动作（票面白纸：本票零现网动作，换码装载另票闸）。

## ⑤ 边界约束

- **裁决件方向禁改白纸**＝甲案已定（主理人裁），本票只细化落点；乙案（写入腿前置拒存）已被裁决件 §1.1 甲案推荐＋主理人裁弃＝不得翻案；
- **只紧不松律**＝防护语义只可能使「更多请求不可缓存」不可能使「更少请求不可缓存」＝正常请求指纹语义逐字节恒等（验收②）＝契约语义「出＝指纹串或 None」为向后兼容超集（裁决件 §1.3 零契约滚版）；
- **纯函数纪律**＝split_rules.py 指纹腿零 IO 零 print 零 mutation 沿册＝归因面外移调用面（§②-3 白纸）；指纹腿返回形制（str|None）零扩＝第六型细分归因须候裁；
- **存量清理只点名不猜删**＝判据面值＝显式 fp 点名清单（在册 e0d8c7215f43e47ae819ed88）＝禁模式匹配猜删（沿缺位不猜律）；工具默认 dry-run；
- **处置三禁沿册**＝不自动挪卡、不扩告警面（零新告警通道零 monitor 面）、不杀在场者；
- **残余面如实登**＝①载体二 reflatent_cache 同族风险悬空（latent 域同族事故再评估·YAGNI 在册）；②上游 A 侧丢参根因另案（本票＝止损面非根因面·裁决件 §2.3-1 诚实登记沿誊）；③键名册首刀两枚开集（后续域扩键随票）；
- **回退判据**＝本变更零生产数据迁移（存量清理除外·清理面本身为去毒方向），回退＝代码 revert（`git revert` 本票 commit 链）；重启网关窗归用户排（生产环境动作）；
- **开工前置**＝起草轮 `git status` 现读＝工作区在途未提交件全为 `.collab/` 证据/裁决/票面文档族（零代码域文件）＝与本票写域零冲突＝无需候处置；再现同写域在途票＝放行前核对义务沿册；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔CONDCACHE-EMPTYTEXT〕；push 冻结沿主理；换码上线＝四段部署流程沿册＝部署动作独立票闸；**无开闸动作**。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/split_rules.py`、`gateway/plugins/comfy_split/comfy_gateway.py`（**限 §②-3 白纸授权一行 print 归因区段**＝租约粒度为文件级则签注附白纸注记）、`gateway/plugins/comfy_split/condcache_purge_tool.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_condcache_purge_tool.py`、`.collab/returns/engineer/`、`.scratch/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1/**`
- path_globs（architect 臂）：`.collab/tickets/TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1-condcache-empty-text-keys.md`（已落件·零改）
- deny_globs：`gateway/collector_proxy.py`、`gateway/keyauth.py`、`gateway/keybook_tool.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/keyauth.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/profile.py`、`gateway/plugins/comfy_split/admin/**`、`docs/**`、`data/**`、`monitor/**`、`config.json`、`config.json.example`、`.collab/architect/**`、`.collab/decisions/**`、`.archive/**`、`C:\Work\ComfyUI-cu130\**`（仓外）、现网进程零触
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 前置＝零互斥（本票写域与 KEYGATE/PLUGCARD/P5GATE 等在册票零交集；起草轮现读在途票 #35 PLUGCARD 施工写域＝comfy_gateway.py 插件卡/三元组面＋plugin_declaration 族＝与本票 §② 声明面**文件有交集（comfy_gateway.py）但行区段零交集**＝放行前须核对 #35 已收口或至少其写面已落定＝若 #35 在途未收口则本票开工窗候其收口（串行闸注记·主理人排程裁）；
- 现网进程零触故本票开票轮零现网动作。

## 候裁单列（零枚·呈裁不自拍·主理人已裁甲案）

零枚（裁决件已定调方向＋主理人 2026-12-22 裁做；票面 §②-3 归因落点白纸系主理人裁授权内裁定「由你开票时定」，已白纸说明）。

## 风险登记入票

1. **键名册现读风险**＝t13 夹具 caption 面键名若与 music3 现网图实证键（caption/lyrics）不符＝停手上报候裁不得现场改册（§②-3 白纸）；
2. **哈希钉滚值面风险**＝cond_fingerprint 函数体改判预期内滚值两枚（G-L6/_body 形制＋G-D6/_body3 形制）＋run_generic_tsplit 体钉滚值一枚（授权一行 print 面）＝三枚滚值皆本票写面直证非违钉＝随修注沿册；其余在册钉族若现滚＝即越界证据（验收⑥对拍）；
3. **存量清理窗风险**＝工具实删与网关运行窗并发＝索引写竞态＝缓解＝§②-4 运维约束（开关关态或停态窗运行）＋dry-run 默认；
4. **cfp None 通用归因文案风险**＝归因行无法区分六型成因＝已白纸定通用文案收口＋细分需求停手候裁（§②-3 注记）＝运维可读性折中在册；
5. **与 #35 在途票文件交集风险**＝comfy_gateway.py 写面交集（行区段零交集）＝放行前串行闸核对（状态机段注记）。

（维护·功能变更微档票 draft·完·候票前复核＋租约候主理排程）
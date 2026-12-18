# QA-PRETICKET-TK-FEAT-DITOUT-20261219 · 票前复核判词（TK-FEAT-DITOUT-20261219-1 draft·载体三 ditout_cache＝D→V 桥面扣押 D 段产出跨请求保温·只审票面）

- 复核席位：QA 席（qa-ditout-pre＝票前复核窗·只读代码/票面/在场读数件＋本件唯一治理写入＝零改码零改票面零动租约零动账本＝不 commit 不 push）
- 复核对象：`.collab/tickets/drafts/TK-FEAT-DITOUT-20261219-1-ditout-draft.md`（draft 正文·下称本票/DITOUT＝现算 sha256 前8 `116ab338` 与指派面值恒等·168 行）
- 形制先例＝`.collab/audits/QA-REFLATENT-票前复核-20261218.md`（sha8 `70052f21`＝两载体先例第二枚＝甲钉值现读复算／乙票体自包含／丙判据逐项／丁串行闸租约预检／戊观察／己总判／庚申报）
- 复核时点读数＝`git rev-parse --short HEAD` 现跑＝`e51a0b2`（DITOUT 开票笔＝ANCHOR `e84aa52` 的下一笔）；票面 ANCHOR＝`e84aa52` 在场 ✓；`git diff --name-only e84aa52..HEAD`＝**恰一枚**＝本票 draft＝代码/测试六件 blob ANCHOR..HEAD **零漂**（A-1 对拍即证）；工作树 tracked 零脏（`git status --short` 现跑＝空＝REFLATENT 窗 O-4 未跟踪 `.work/` 观察本窗未见＝如实登）
- 前置件现读在场＝收口登记三册 `.collab/audits/收口登记-TK-FEAT-CONDCACHE-20261218.md`（sha8 `de06cd57`）／`收口登记-TK-FEAT-REFLATENT-20261218.md`（sha8 `64f92c30`）／`收口登记-TK-OPS-CACHEON-20261219.md`（sha8 `f3019589`）✓；内核规格件 `data-defs/cond-cache-kernel-spec.md` 现算 sha256＝`76efb63b…265cbd`＝与票头面值**逐字恒等**（git blob `19bc5a5a` 同 REFLATENT 窗值＝规格件零漂）✓；主理前排裁笔＝ledger 现读末段 `lead_ruling`（2026-12-18T18:41:08Z）＋状态机 `ticket_established` seq 213（hash 链 `a65a4d8d…`）✓
- 租约在场＝`leases.jsonl` 第 67 行 f00060e3（DITOUT engineer 臂六 glob 已实例化＝签注 `architect:116ab338` 与 draft sha8 咬合）；REFLATENT 先例租约 b31131a4（65 行）／CACHEON 1107c23e（66 行）在场
- claim 投递前对账义务申报＝本复核件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋在场读数件只读复算）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT）
- 本席读数码片落 `.scratch/QA-DITOUT-PREV/`（`ditout-prev-replay.py`/`ditout-prev-replay.json`＝受命窗自设读数落位沿前例；`.scratch/` 居 gitignore 域＝git check-ignore 现跑直证）

---

## 甲·钉值与现读复算（复核席独立现读现跑·不复用起草席回执）

### A-1 六件 blob 钉值对拍（票头＋§② 面值 vs ANCHOR/HEAD 双跑现算）

`git rev-parse e84aa52:<path>` 与 `HEAD:<path>` 双跑现算：

| 件 | 票面钉值 | ANCHOR e84aa52 现算 | HEAD e51a0b2 现算 | 判定 |
|---|---|---|---|---|
| split_rules.py | `ca941e8b` | 同值（ca941e8b5441a955…） | 同值 | ✓ |
| comfy_gateway.py | `f7b03ea4` | 同值（f7b03ea47b5da700…） | 同值 | ✓ |
| plugin_declaration.py | `34716728` | 同值（3471672840464927…） | 同值 | ✓ |
| plugin_declaration.json | `8f2a7347` | 同值（8f2a7347bafe0340…） | 同值 | ✓ |
| selftest_termdom_rename.py | `d3846a70` | 同值 | 同值 | ✓ |
| selftest_comfy_split_parity.py | `6bea7538` | 同值 | 同值 | ✓ |

六枚三方全等＝票面锚定面与 ANCHOR/HEAD 现势吻合；申报面附挂节现值现读（plugin_declaration.json:112-126）＝`split_switch false`＋`cond_cache true`＋`cond_cache_cap 0`＋`reflatent_cache true`＋`reflatent_cache_cap 0` 五节在岗＝与票头「CACHEON 开闸现值」吻合✓；`ditout` 字面在 declaration 两枚＝**零命中**＝ABSENT 零预装直证✓（读数件）。

### A-2 哈希钉独立重算（函数体 src 读腿＝沿 t16 `_body` 形制·对 ANCHOR blob 现算）

在册钉面值（REFLATENT 窗 A-2 十五枚＋本窗 t16 册内现读两枚全 hash）逐枚重算：`_ab_bridge_paths 1099936c`／`_run_h3_three_leg ab56ef68`／`run_generic_tsplit 795897de`／`cond_fingerprint d4d4b9cb`／`cond_cache_lookup 7f744f5e`／`cond_cache_store 1ae6ca4c`／`_condcache_index_load c30224d8`／`_condcache_index_save c2631eae`／`_condcache_sweep_locked 75fa9beb`／`cond_cache_switch_face 634395cb`／`cond_cache_cap_face aca1d512`／`cond_cache_disk_free d145144a`／`cond_cache_effective_cap d78c5708`／`_condcache_presweep_presubmit 2ed61b6b`／`_condcache_file_digest c07037f1`＝**15/15 现算前8 恒等＝零漂**（读数件 `ditout-prev-replay.json` hashpins 节）＝票面 G-D6 哈希钉面值可复核性直证；本票禁动白纸点名枚 `_run_h3_three_leg ab56ef68` 现值与 termdom 册内既有 G-K6 钉逐字同值＝三票哈希钉跨票自洽。

### A-3 28 枚历史快照桥族归因桶独立重放（题面格六＝起草席读数零采信）

`.scratch/BREGSYNC-1217/facade-history-probe.json`（28 枚现算在场）只读重放＝prompt 五元组 [2] 图面直取→`h3_markers_in` 分派＋`sr.derive` 纯函数（**零 lookup/零 store＝不触配方盘**）：

- `ab_img` **12**＋`tsplit_img` **5**＝桥面在位即时可命中 **17** ✓
- `generic_av` **6**（载荷闸三信号面命中＝非 h3 marker 通道）✓
- passthrough **5**（`no-exec-sampler` 4＋`multi-sampler-cut-ambiguous` 1）✓
- `h3_markers_in` 快速通道 **0** ✓

＝与票面 **17/6/5/0** 分桶**逐桶吻合**（母票 encode 四桶 4/2/4/20 不同维度＝票面不混账声明成立）。

### A-4 img 桥枚逐枚点验六枚（题面要求 ≥五枚＝本席跑六枚）

逐枚现读 prompt 图面五元组：sampler＝KSampler 在场＋`cut_payload=LATENT`＋save/load 类＝`SaveLatent`/`LoadLatent` 家族表字面＋`save_id 9001`/`load_id 9002`＋**seed widget 图面在位**（六枚全 True）＋切点下游闭包非空（2-4 节点）＝**img 桥在位六枚逐枚坐实**（`081f1408`/`0eed2cb8`/`163cbbf6`/`3d3cd0c4`/`3fbcfbbd`/`447c1349`＝读数件 img_face_checks6 节）。

### A-5 夹具挂点在场核验（G-D2 主判点可达性＝题面格三指定）

现读 comfy_gateway.py（ANCHOR）：`_submit` :1497＝模块级具名函数＝`cg._submit` monkeypatch 可捕＝**DiT lane 提交桩夹具可行**✓；A 腿提交点 :1939＋`job.legs.append(("A", dit_url))` :1943、tsplit D 腿提交点 :2809＋legs 行 :2822＝**命中＝整段旁路则 _submit 桩计数归零＋legs 无 ("A"/"D") 行两口径同时可达**✓；B 路消费形制现读＝`apply_b`（split_rules.py:913）按 `recipe.load_id`（=9002）注 LoadLatent 吃 `cache_path` 入参＝命中路「保温件复制 input 根 flat→b_path 按名替换→`_ab_leg_b` 现腿零改」链路挂点实存✓；搬运段扣押挂点＝ab :1961-1994／tsplit :2831-2843＝`_ab_save_face` FileLocator 直读＋isfile 点验＋`copyfile` 成功点后加拍＝点位实存✓；`ditout_disk_free` 沿 `cond_cache_disk_free` :2479／`reflatent_disk_free` :2181 先例可立✓；两册基线现跑＝termdom（宿主钉解释器 anaconda3＝aiohttp/PIL 9.4.0 在场）＝**148 passed, 0 failed**＋parity＝**55 passed, 0 failed**（P0 计数 16 不变条款在岗）＝票面「148 格在岗」「55/0」面值直证✓。

### A-6 注入号闭集与段位扫描独立现跑（题面格五）

五文件字符串面值全量 grep 现读：comfy_gateway {9001,9003,9011,9012}／split_rules {9001,9002}＋生成式 `"910%d"` 一枚（:945）／cond_split {9002,9003,9004,9005}（:41-42）／split_graphs {9001（:51）,9006（:61）}／declaration 两枚＝**全部落票面闭集 {9001…9006,9011,9012}＋910%d**＝闭集面值与落位行锚逐项吻合✓；**902x-909x 段位五文件零字面**（正则现跑＝读数件 inject 节）＝本票零新增声明的反验载体在场✓；`ditout` 字面全申报面零预装✓。

### A-7 指纹腿防污染机理现读（题面格七）

现读他两载体既有口径：reflatent 分叉 `latent_segment_info(g, smp)`/`latent_fingerprint(g, lseg)` 与 cond 面 `cond_fingerprint(g, cond)` 均**对原图 `g = job.graph` 算**；桥叠注（9011/9012＝`apply_a` 产物 `ag` 内注入；910x＝apply_cond_t/d 产物内注入）**从不写入 g**（`_strip` deepcopy 产物＝突变零外溢注释在册）＝**「对原图段闭包算」＝他载体开关态叠注不入 key 的机理由构造成立**＝票面裁定二白纸定形与前两载体既成事实同构✓；段闭包 `ancestors(g, cut_node) ∪ {cut_node}` 挂点＝`recipe.cut.cut_node` 面值现读在册（derive :791-793）＋`ancestors` :487 在场✓；9001 save 桥注入在提交图不在原图＝闭包天然不含本机制桥面✓。

---

## 乙·票体四字段自包含性＝**齐＋自包含** ✓

票头登记区（票 ID／票型＝功能·单刀·新功能默认零流量·定级格不适用沿册／ANCHOR 实跑值 `e84aa52`＝HEAD 下一笔现算咬合／需求面值真源照誊标源／前置票五枚状态现读＋EXT 候办点名／现册面值六段现读／候裁两枚呈裁不自拍／止痛归因不适用＋理由／三问可答三答齐／三域归属／产品闸状态／灰度具名声明必填兑现（附挂节两枚＋单点开/单点关＋非布尔禁真值性猜值）／claim 槽行如实申报）＋①目标（需求面值六点全誊＋扣押点两型判定＋17/6/5/0 读数照登＋§2.4 关系白纸分述）＋裁定段五枚（J-1/J-2 呈裁除外）＋②规格（写域七件级＋禁动面零触碰清单）＋③验收（G-D1~D9 全机械格）＋④边界（话术红线四条／换血零设防／假命中窄面／射程白纸／回收缺省／同源引用纪律／回执与部署闸）＋租约段（engineer 臂八目预列／architect 臂白纸无／deny 面含 data-defs 落位件＋RoundAbout 仓外白纸）＋状态机与串行闸注＋候裁单列两枚＋（票内无排裁段＝排裁已入 ledger＝见丙-10）＝全部引用载体路径甲节已验在场。

---

## 丙·复核十格（逐格 绿/黄/红＋一行判据）

| # | 格 | 判 | 一行判据（本窗现读现跑） |
|---|---|---|---|
| 1 | 需求面值忠实性 | **绿** | 四轮收口五要点逐项落位可追：抽象律→§①-1 白纸零 per-recipe＋G-D1 D-c 权重 widget 直证格；key 含 seed→§①-2＋G-D1 D-b＋G-D3；存 latent 非 mp4→§①-3＋§④ mp4 不入册白纸；话术「上次产出物」→§①-4＋§④①＋G-D9；换血零设防→§①-5＋§④契约行＝映射完备零缩水；夹带面零（28 枚读数/H3 候办均登记面非新需求）＝唯一保留＝面值真源为用户裁定主理转达、仓内无独立原文登记件＝见观察 O-1 |
| 2 | 语义红线 | **绿** | 内核 §2.4 原文现读（拒绝面＝「对采样段结果做内容指纹＝跨请求复用＝等价同参重提交返旧片」）与票 §①/§62 「本载体 key 含 seed＝保温非等价重算」**分述逐字对读不混宣**；票面「剔 seed」三处出现全在拒绝面引用语境、「结果缓存」四处全在禁宣/点验语境＝正面表述零出现；§2.4 文面注记走内容稿滚动修票另笔零私改 data-defs＝处置合规（滚动义务随收口转登＝观察 O-2） |
| 3 | 可验收性（G-D1~D9 逐格） | **绿** | 九格全机械可判：D1 纯函数 fp 字面等/变/None 可算；**D2 主判点挂点现读在场**（`_submit` :1497 模块级可桩＋legs 行 :1943/:2822 紧随提交＝命中整段旁路两口径同可达＝A-5）；D3 三投可跑；D4 出厂面值入链钉沿 K-c0/c1 先例；D5 载体一 T 命中既有格在册；D6 十五枚钉本窗 15/15 重算恒等＋基线读数件 gk5/gk10 两件在场；D7 沿 G-K9 三场先例；D8 段位扫描载体本窗已现跑；D9 文本腿 grep＝可判；**渲染结果类对象零**（验收对象＝提交图断言/指纹字面/哈希/索引行/盘件存在性）＝席律「机械锁绿≠验收绿」条款不触发（两载体同构沿册） |
| 4 | 写域闭集⊆租约＋禁动面自洽 | **绿** | §② 写域七件（四码面＋tests 两枚＋returns＋scratch 读数）⊆ 租约 f00060e3 六 glob（tests/** 并两枚沿 b31131a4 同款形制）；禁动白纸三清单（裁定四禁动段↔§② 禁改函数体↔G-D6 哈希钉）逐枚对齐且 `_ab_bridge_paths 1099936c`/`_run_h3_three_leg ab56ef68` 现值恒等（A-2）；deny 面⊇禁动清单（split_graphs/cond_split/data/**/RoundAbout 仓外/.work/split_recipes）＝自洽 |
| 5 | 注入号零新增反验＋零碰撞逻辑 | **绿** | 本窗五文件面值全量 grep＝闭集 {9001-9006,9011,9012}＋`"910%d"` 生成一枚逐锚吻合＋902x-909x 段位零字面＋ditout 零预装（A-6）；「零新桥节点」由裁定三构造性成立（9001 save 桥本在＝扣押＝网关搬运腿字节加拍＝不占图面号）＝零碰撞逻辑成立（段位覆盖微差见观察 O-4） |
| 6 | 桥面读数 17 枚独立重放 | **绿** | 本席绕开回执全量重放＝**17（ab 12＋tsplit 5）/av 6/passthrough 5/h3 0 逐桶吻合**＋逐枚点验六枚（≥五枚）img 桥五元组图面在位（seed widget 全在场＝A-3/A-4）；重放＝derive 纯函数只读旁路零触配方盘＝义务面合规 |
| 7 | 指纹腿污染防御 | **绿** | 「对原图 g 段闭包算不对提交图算」机理现读成立：他载体桥叠注居 apply_a/apply_cond 产物（deepcopy 零外溢）、前两载体指纹本体均对 g 算既成事实在册＝载体间开关态互不咬 key 由构造直证（A-7）；`structure_signature` 零参数值口径独立＝G-D1 D-f 自钉格承载 |
| 8 | 生效面/灰度/回退 | **绿** | mtime 守卫装载腿现读 `cond_cache_switch_face`（:2380·(mtime_ns,size) 缓存＋≤5s 热随＋last-good＋非布尔缺省 False print-once）＝ditout 九腿逐字复用形制可立；单点开/关＝两节各立（现册载体一/二两节形制在岗 A-1）；cap 0＝自动派生态与前两载体恒等（json:118/126 现读）；G-D4 开关 false 字节恒等＝沿 K-c0/c1/GL-c0 同制；形状闸两式沿 declaration.py:303-355 三层同制可扩展 |
| 9 | 话术红线预布 | **绿** | 票面 grep 三词全现读＝全部居禁宣/引用/点验语境、正面表述零出现；「GPU 非严格位级确定」契约行 §①-4＋§④① 双在位；「同名换血运维事件」行 §④ 在位；命中率不承诺 §④③ 在位；G-D9 grep 格＋两行字面点名格＝验收侧预布闭合 |
| 10 | 候裁处置 | **绿** | ledger 末两笔现读：`lead_ruling` 笔 J-1 采甲（false 出厂＝G-D4 装钉方向随甲）＋J-2 采甲（av 六枚不纳入＝闭集 `bridge=="img"` 闸沿 reflatent 分叉 `if bridge == "img"` 现形制✓）＋排程开＝与票面两候裁「建议甲」口径一致＝**票面零需返工**；H3 专属桥「射程判定沿票面白纸＝观察项随收口转登不混账」＝票 §① 型二＋候裁单列尾段与裁笔逐字咬合 |

---

## 丁·串行闸与租约预检

- 前置四票完结态现读：CONDCACHE（收口 `de06cd57` 在册）／CONDENSEG closed／REFLATENT（收口 `64f92c30`）／CACHEON（收口 `f3019589`＋开闸现值两节 true 在岗 A-1）＝**零互斥**✓
- 租约：f00060e3 **已实例化**（leases.jsonl:67＝签注 `architect:116ab338` 与 draft sha8 咬合＝seq 213 ticket_established 在册）＝本窗判词绿＝开工窗开（实例化归 B2 已完成＝非本席动作）；六 glob 无 `.scratch` 目＝与 b31131a4 实例化形制同款（观察 O-3）
- 在途核对：任务面板＋账本现读＝无在途 engineer 施工票（`comfy_gateway.py`/`split_rules.py` 零在途写者；CACHEON 已完结）＝票面「零在途」自证成立（复核轮）；开工窗三核对形制（同件票收口笔＋P1 钉现值现算「先落者为准后滚者为准」）在票内沿册✓
- 状态机：seq 213＝state 1（节点1 未离开）＝本件＝票前复核结论面在节点1 闸面内✓

## 戊·观察项（不阻断放行）

- **O-1（面值真源在场方式）**：需求面值真源＝「用户四轮对话收口裁定 2026-12-19 02:2x（主理转达）」＝仓内 `.collab/` 全 grep 仅票面自身命中＝无独立用户裁定原文登记件＝照誊忠实性由主理转达面负责、复核侧无法仓内字节级对拍＝沿 CONDCACHE 先例方式（REFLATENT 有规格件 §10 可逐字对拍、载体三无规格件前置立位）＝如实登记；主理收口笔宜随带面值原文入册一次；
- **O-2（规格件 §2.4 文面差·随收口转登义务）**：内核规格件现势 §2.4 可缓存对象类闭集**尚未含「含 seed 保温实例」豁免面**＝本票实装先于规格件文面＝票面 §① 已白纸处置（文面补注＝内容稿滚动修票另笔另租另票＝本票零私改 data-defs）＝**滚动修票义务应随本票收口登记转登**（防规格现势与实例面文面差长期并存＝沿 REFLATENT 窗 O-2 命名勘正同案型）；
- **O-3（租约实例化形制沿册）**：租约段票面预列 engineer 臂八目（含 `.scratch/TK-FEAT-DITOUT-20261219-1/**`）而实例化 f00060e3 六 glob 无该目＝与载体二 b31131a4 实例化形制**完全同款**＝`.scratch/` 居 gitignore 域＋席位守则临时工作物落 `.scratch/<票号>/`＝载体二夹具读数件六 glob 租约下实际落盘先例在场＝不构成红＝B2 口径登记；
- **O-4（G-D8 段位覆盖微差·非红）**：G-D8 段位 grep 面值「902x-909x」覆盖 9020-9099，闭集既有 9011/9012 至 9101 间 9013-9019 号段不在段位内＝但「零新注入号」强判据面＝G-D6 `git diff` ⊆ 写域＋新增行零 9xxx 字面可覆盖＝建议开工轮 G-D8 夹具可并一条「本票 diff 新增行 9xxx 字符串面值零命中」腿加强＝不改票面不碍判。

## 己·总判

**判定＝可放行**（绿 **10**·黄 **0**·红 **0**·观察 **4**＝均不阻断转正）。

六枚 blob 三方全等零漂；28 枚桥族归因桶本席独立重放 17/6/5/0 逐桶吻合＋逐枚点验六枚 img 桥在位；在册哈希钉 15/15 独立重算恒等；注入号闭集逐锚吻合＋902x-909x 段位零字面＋ditout 零预装；G-D2 主判点挂点（`_submit` 桩＋legs A/D 行）现读在场＝九格全机械可判且零渲染结果类对象；指纹「对原图算」防污染机理与前两载体既成构造同构；J-1/J-2 两甲排裁与票面零矛盾零返工；话术红线/§2.4 分述/换血零设防三面预布闭合。须补项＝无（观察四枚＝面值真源在场方式/§2.4 滚动修票随收口转登/租约实例化形制沿册/G-D8 段位加强建议＝放行笔随带）。

## 庚·席位申报与白纸申明

- **白纸申明＝功能票零定级格**：本票票型＝功能（FEAT）＝定级条款不适用＝本复核件不出定级判词；
- 判词归签字席＝本件＝票前复核结论面（可放行＋观察清单）＝节点1~3 三签、租约已在岗开工窗开、节点4 验收、收口归各签字席/独立窗＝本席不自写自判（票面尚未开工＝本席零触施工码）；
- 写域＝`.collab/audits/`（本件一枚）＋`.scratch/QA-DITOUT-PREV/`（读数两件）；票面/代码域/租约账本/`docs/`/`.archive/`/配方盘/RoundAbout 真源零写触（快照重放＝只读旁路＝derive 纯函数零 store 直证）；**不 commit 不 push**（随主理收口笔入链·沿主理指令）；
- 全部直证＝本席现读现跑（A-1…A-7），未采信账本外状态源与起草席回执读数；同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；
- claim 投递前对账义务＝本件零引用 claim 登记表实例件＝槽行义务不适用＝如实申报沿先例句式；
- 哈希链输入随登：draft `116ab338`｜ANCHOR `e84aa52`｜复核 HEAD `e51a0b2`｜收口三册 `de06cd57`/`64f92c30`/`f3019589`｜先例判词 `70052f21`｜租约 `f00060e3`（签注咬合 draft sha8）｜状态机 seq213 `a65a4d8d…`＝链闭合归主理收口笔。

（QA-PRETICKET-TK-FEAT-DITOUT-20261219 · TK-FEAT-DITOUT-20261219-1 · 完）

# TK-FEAT-CONDCACHE-20261218-1 · 架构生成签（节点3）· 2026-12-18

- 席位＝架构席新鲜实例（arch-concache-sign）；签种＝节点3「架构生成签」（生成放行·规格声明闭集与验收格一致性确认）。
- 开窗锚＝HEAD `e625dee`（本窗实跑）；票 ANCHOR＝`b0286e8`（起草轮）。
- 引用件 sha 指针（现读实算前 8）：票面＝`73443732…`；内核规格内容稿＝`1ef69299…`；先例席位签＝`af3085ec…`。
- 写域＝仅本件一枚（`.collab/architect/`·租约 architect 臂 `85e2debb`）；git 零操作；claim 登记表申报＝零引用＝槽行义务不适用＝沿先例句式如实申报。

## 判据清单与逐项核对

### 一、§② 规格声明闭集七件＝本票唯一可写面·与租约两臂咬合

§② 七件＝① `split_rules.py`（`cond_fingerprint` 纯函数＋`CONDCACHE_FILE_REF_CLASSES` 常量册随件·P0 目录闭集零扩）② `comfy_gateway.py`（开关装载腿＋索引腿 lookup/store 含回收＋三处分叉＋禁改函数体白纸）③ `plugin_declaration.py`（白名单扩枚＋形状闸）④ `plugin_declaration.json`（新增附挂节）⑤ `tests/selftest_termdom_rename.py`（F/K/R 系只增不减）⑥ `tests/selftest_comfy_split_parity.py`（P1 四钉随滚＋P0 计数零变）⑦ `.collab/returns/engineer/`（回执落位）。

- 现读租约台账 `.collab/ledger/leases.jsonl` CONDCACHE 笔在场（入账笔＝f212916）：engineer 臂＝七件＋`data-defs/cond-cache-kernel-spec.md` 落位一枚＋`.scratch/TK-FEAT-CONDCACHE-20261218-1/**`；architect 臂＝`.collab/architect/` 内容面——与 rev-1「architect 臂增 `data-defs/cond-cache-kernel-spec.md`」＋rev-2「engineer 臂零变＝七件＋scratch／architect 臂零变」勘正链咬合 ✓（两臂分立＝内容归 architect、物理落位归 engineer＝入账笔 reason 白纸在册）。
- rev-2 新增附挂节两型四枚（`cond_cache_cap`/`reflatent_cache`/`reflatent_cache_cap` 节）落点仍件③④两枚内＝零扩目申明吻合 ✓。
- **钉值滚更如实登记（沿 CONDENSEG 席位签 §三-1 同款处理）**：§② 起草钉（ANCHOR `b0286e8` 现算）＝split_rules `762e5fb6…`／comfy_gateway `97b01b3b…`；本窗现算 HEAD＝`7adcb7c98affdc6f…`（CONDENSEG 施工笔 533151a 滚更＝其 parity P1 现钉逐字咬合，CONDENSEG 席位签 §〇 表在册）／`e33b9e07a536eee5…`（REFWIRE 收口笔 `8cbb6e8` 滚更＝其 MANIFEST 2.59 节白纸在账）＝开工窗起锚至 HEAD 零漂移、账上有出处非票体虚值；`plugin_declaration.py` 现算 `e5184650…` 与票面现钉逐字吻合、`plugin_declaration.json` 现算 `b5adb1ee…` 与票面现钉吻合（票面差注＝parity 册旧钉 `a4690f0e…`≠ANCHOR 现算值＝INTK-0115 观测卡直修申报面退场笔所改＝开工轮 P1 按「先落者为准后滚者为准」现值现算沿历票口径）✓。

### 二、G-K1~G-K10 验收格与内核规格内容稿（sha `1ef69299`）逐格一致

| 验收格 | 内核规格承载节 | 一致性 |
|---|---|---|
| G-K1 指纹纯函数格（F-a…F-h） | §2 三要素／纯函数规格／canonical 三类行／`sha256[:24]`＋§2.3 口径独立律（＝F-h「不复用 structure_signature」自钉）＋§9.2/§9.3 适配层实例 | ✓ |
| G-K2 三段腿行为格（K-a/b/c＝腿提交计数主判点） | §4 命中语义（编码段整段零提交／提交点＝编码段产物落盘时点／未命中现路）＋§9.4 `run_generic_tsplit` 三处分叉＋J-2 甲案命中 emb 名面值格随滚（收讫笔） | ✓ |
| G-K3 容量与回收格（R 系·禁扫盘反验） | §5.1–§5.3 四界＋三回收腿 LRU/TTL/缺位＋§3 索引具名点删（零列举零通配）＋§6 落盘面上界自钉；rev-2 注＝夹具随滚四界、水位界格面由 G-K9 承、两格不重叠 | ✓ |
| G-K4 CONDENSEG 五格零回归点名 | 非规格件承载格（判定腿面＝CONDENSEG 票域）；前提「CONDENSEG 先放行收口」已兑现＝收口笔 `b6bfac9` 落 HEAD＝次序落字成立、T12 五格在册可点名 | ✓ |
| G-K5 快照离线重放格（28 枚·26 枚零新增红） | §13 面外白纸（cond=None 无桥无指纹可算＝G-K5 直证格对应）＋§10 识别只读旁路＝derive/cond 读数零扰动 | ✓ |
| G-K6 零触碰与随滚格（三函数体哈希恒等） | §9.4「本机制只接 cond 桥号面；av 桥号面零改」＋§2.4 DiT 结果缓存语义拒绝内核判据承载（draft 裁定四效力随滚＝判据升格） | ✓ |
| G-K7 开关缺省零流量格 | §12 附挂节名册（`cond_cache {"value": false}` 出厂＝G-K7 字面注在格）＋§9.4 未命中路现 tag 路字节级现状＋开关/cap 正交申明（cap 零效力不动摇出厂零流量） | ✓ |
| G-K8 内核规格自洽格（①②） | §14 自证口径本体（点名量测字面 Part A 行域 grep 全 0＋验收表述字面在位）＋G-K8② 随 S-4 态乙（§9.1 注释分述两层）；本窗独立复算 Part A 行域读数 0（交付签 §判据-2） | ✓ |
| G-K9 磁盘水位格（三场景＋拒存日志行＋任务 success 并存） | §5.4 拒存降级（先回收→复读→拒存＋一行具名归因＋「禁因缓存面炸任务面＝任务面零扰动」硬白纸）＋§5.5 同盘律＋§8 安全垫常量夹具可 monkeypatch | ✓ |
| G-K10 ref latent 格 | §10 载体二（③重放零扰动＋段识别逐枚照登＋i2v/r2v/mref 三枚枚名开工轮实证不自拍＝在岗格；①②跨票预留＝主理收讫笔「两态如实认可」） | ✓ |

十格无一与规格件口径冲突；规格件无票面验收格未承载的自造判据。

### 三、S-4 内核三腿名钉死（执行窗不自选）

放行登记 S-4 落字照引：「内核三腿名钉死＝`cond_fingerprint`／`cond_cache_lookup`／`cond_cache_store`（执行窗不自选）」——内核规格内容稿 §9.1 三腿名钉死表逐名吻合（落位＝split_rules.py 随件／comfy_gateway.py／comfy_gateway.py）；G-K8② 钉态乙（保留 draft 裁定一原形制＋注释归位＋规格件①主判，不强压代码重构）同节承接 ✓。

### 四、J-1 甲案已裁落字引用

放行登记主理笔落字照引：「J-1 落字＝已裁＝甲案（申报面附挂节 cond_cache value:false 出厂缺省）」——§② 件 3/4 删留随甲案＝两枚在岗（白名单扩枚＋形状闸＋附挂节）；rev-2 C-1 容量节沿 J-1 甲案同制非候裁随滚（收讫笔「C-1 容量配置项认可为非候裁随滚＝候裁清零」）＝规格件 §12 四枚附挂节名册与此一致 ✓。

### 五、灰度判据与生成放行面无现场裁量

票面灰度判据具名声明（申报面附挂节 `cond_cache.value` 出厂 false＝缺省零流量；开＝热随 ≤5s；判据机械面＝G-K7＋G-K2；两态之外无第三读数）＝票内声明字段在册；开关开启（灰度启用）＝另笔人工动作不入本票必判格；换码上线＝四段部署流程沿册＝部署动作独立票闸——本签不现场裁量任何灰度判据 ✓。

### 六、禁动面与 deny_globs 咬合

§② 零触碰清单（av 桥号面／h3 快速通道／passthrough 闸／申报件其余节字节零动／registry_face／三 yaml／配方缓存盘／B 快照图／真表／实例进程／ComfyUI 核心／data／monitor／collector_proxy／keyauth／config／docs／链上史件账本）与票内租约段 deny_globs 逐项对应；仓外面（RoundAbout／ComfyUI 核心）＝白纸＋G-K6 diff 后检＝声明如实 ✓。

## 结论

**签＝无条件签**（节点3 生成放行：§② 规格声明闭集七件与租约两臂咬合、G-K1~G-K10 十格与内核规格内容稿逐格一致、S-4 三腿名钉死承接吻合、J-1 甲案落字引用在位、灰度判据票内声明零现场裁量——开工窗开〔串行闸三核对齐：REFWIRE 收口笔／INTK-0115 回执节点签／CONDENSEG 收口 `b6bfac9`〕、rev-2 收讫生效、候裁清零）。

## 席位纪律申报

- 本窗零检索外部信息（blob/租约/行域读数全部本仓现读现算）；只写 `.collab/architect/` 三枚新签件，其余零触；git 零操作（不 add 不 commit，主理统一走账）。

（TK-FEAT-CONDCACHE-20261218-1 架构生成签 v1 · 完）

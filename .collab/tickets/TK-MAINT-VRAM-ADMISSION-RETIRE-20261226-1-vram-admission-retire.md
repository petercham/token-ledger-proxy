# 施工票：VRAM 准入拒发腿退役——显存调度归宿主，网关只管 RAM 缺口（维护）

状态：**draft（修订版）**（开票轮＝只写票面＋设计件；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1`
- 票型：维护（准入闸退役·显存判据整腿摘除＋RAM 腿同权重感知补齐）
- 起草席位／修票权席位：架构席 `vram-retire-arch`（开票实例·零施工）；修订席位：架构席 `vram-retire-revise`（**修订日期 2026-12-26**）
- 修订依据：调查一 `.collab/evidence/PRO5000-MUTUAL-IGNORANCE-AND-DYNAMIC-LOAD-KNOBS-20261226.md`（31,397 B）＋调查二 `.collab/evidence/COMPILE-TIME-POLICY-VERIFY-20261226.md`（15,251 B，md5 `d5bf10938e13c1205bca8cc1f2f3b791`）
- 开端读数：ANCHOR＝`fa7227b`（起草轮实跑 `git rev-parse HEAD`＝`fa7227ba49906186e1eee092919192d763b4889a`·2026-12-26）
- 设计件：`.collab/architect/设计-VRAM准入拒发腿退役-20261226.md`（§一退役面、§二保留面、§三行制、§四安全线、§五验收线——本票规格以设计件为真源，施工席按票施工，设计件与票面冲突时停手上报，禁现场裁量）
- 方向权威源：用户边界裁定（2026-12-26 06:24）：「同权重命中不 offload，非同权重自动 offload，就是 ComfyUI 自己管理的啊」＋「网关侧的 ComfyUI 分段插件的 /free 职责只需要补足 ComfyUI 不管理内存的缺口，VRAM 根本不需要你关心」；用户最新裁定（2026-12-26 订正轮，已成事实）：运行时职责收敛为保护内存不要卡死＋按内存实际决定是否先 `/free` 当前实例权重＋发 `/free` 前必须判断是否同权重（同权重不 `/free`，异权重 `/free` 后以空 prompt 消费腿复检）；加载/分页方式编译期定案（宿主启动 flag），运行时网关不发明分页/流式旋钮；VRAM 显存调度归 ComfyUI，网关不关心显存水位、不拒发
- 既有设计依据：`.collab/architect/设计-驻留感知准入-20261225.md` §四.0/§四.2/§四.3/§四.4、行 146；`.collab/architect/设计-AB两腿准入时序-20261225.md` §三表「判据口径零改」登记
- 前置票：`TK-MAINT-RESIDENT-ADMISSION-20261225-1`（已施工入链·本票退役其显存拒发半边、保留账本半边）；`TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`（校准入口四步序零改）；`TK-MAINT-ABLEG-ADMISSION-20261225-1`（`_ab_pre_b_reclaim` 消费腿先例形制）
- **拆分裁定：单票不拆**。理由：拒发腿（`_calibrate_vram_or_reject`）、门行水位旁报（`_tier_door_lines`）、读数函数（`_gpu_*_mib_by_uuid`/`_d_floor_mib`/`_admission_reject`）、yaml 面值（`d_floor_mib`）共享同一判据语义与同一行制（`unlock_ref="waterline"`）；RAM 腿同权重感知与显存腿同住 `_pre_submit_calibrate`（同权重判定输入 `_hot_lookup`＋`_weights_extract` 现有），与显存腿退役同单改动面。拆开则中间态「提交路径已放行、门行旁报仍落拒行」或「函数已摘、调用方仍在」任一态都会在生产面留半截语义。单票一次闭合，依赖序＝先摘调用方、后摘被调函数、最后摘 yaml 面值与钉滚更。
- 候裁点：**零枚**（退役面、保留面、行制、安全线去留、验收线均已由架构席定案）
- 候处置完成条件：无。
- 止痛归因声明：本票修的是「网关替宿主预判显存」这一结构性误位——不是地板线面值问题（`d_floor_mib` 16384 本身不改值，整条摘除）；验收以「free 低于旧地板仍提交命中＋RAM 腿/`_free` 回归」为通过线，禁以「拒发行消失」单独判绿。RAM 腿同权重感知是顺势闭合的缺口（调查一 §2.1 定谳）：不是另起功能，是把显存腿内的同权重知识迁到它真正决定 `/free` 的 RAM 分支。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`_calibrate_vram_or_reject`（sg.py:1805）改形为 `_resident_observe(seg, host_url, graph)`（只落归因行、永不拒）；唯一调用点 `_pre_submit_calibrate` :1943 随改新名；`_tier_door_lines` :6553 水位半摘除；读数函数/`_admission_reject`/`_resident_note` 摘除；yaml `d_floor_mib` 条目摘除；`_pre_submit_calibrate` RAM 不足分支改同/异权重分流（:1944-1947），新增 `_ram_reclaim_consume(host_url)` 消费腿函数。
  - ② 状态持有问＝`_HOT` 驻留账本机制零改（写点下界 `_wait` 成功才写、PID 指纹作废），价值重述为归因/观测面＋RAM `/free` 决策输入；`facade_admission.jsonl` 行制收紧（`waterline`/`resident_capacity`/`resident_capacity_uncalibrated` 退役，`verdict` 枚举零扩）；RAM 分流归因只落控制台行、台账行零改。
  - ③ 失效归属问＝显存不足由宿主装载/采样阶段原生失败（`_wait` 抛 `RuntimeError`、账本不写）；RAM 腿判定不足照常 `_free`＋复检/诚实拒发 `unlock_ref="ram_pad"`；显存读数缺位不再是任何拒发理由；消费腿失败吞并归因、永不 raise，复检照常。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/split_gateway.py`、`safety_lines.py`、`gateway_safety_lines.yaml` 三处）＋测试域（`tests/` 两册重定向＋守卫册钉滚更）；零 docs 域、零宿主源码域。
- 威胁实例背书＝现岗 8080 PID 66856 于 05:55:34 拉起后零提交 → `_HOT` 账本确定为空 → 当前任何提交都走无账本兜底水位拒发（GPU1 free 9,959 MiB < 地板 16,384）——账本命中面在网关重启后必然塌空，兜底拒发等于「每次网关重启后首批提交必拒」，结构性非偶发。
- 产品闸状态＝主理人派单在场（2026-12-26 架构席任务·含用户 06:24 两句方向裁定＋订正轮最新裁定）；零对外报文新增（`facade_admission.jsonl` 行制收紧、历史行零回改）。
- 产品符合性确认＝验收格全机械可判（§③ 桩测＋静态钉＋真机 A-5 补证读数）。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指在册证据＋现码现读＋用户方向裁定）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

把提交前准入的 VRAM 拒发腿整腿退役，VRAM 调度完全归 ComfyUI（`load_models_gpu` 补卸、同权重复用）；网关提交前只管 RAM 缺口（ComfyUI 不保护系统内存），并闭合 RAM 腿同权重感知缺口：

1. **无账本/作废兜底水位拒发退役**：`_calibrate_vram_or_reject` `:1898-1914` 最小 free < `_d_floor_mib()` 拒发删除；读数缺位 `{}` fail closed 拒行同步退役（§1.1-§1.2）。
2. **容量预判拒发退役**：异权重有标定分支 `footprint > total` 的 `resident_capacity` 拒发一并退役（§1.3）。
3. **改形为观测腿**：`_calibrate_vram_or_reject` → `_resident_observe`，只落 `leg:"resident"` 归因行、永不拒；门行水位旁报同步摘除（§1.4-§1.5）。
4. **安全线面值摘除**：`d_floor_mib` yaml 条目摘除（非降格 `note_only`），连带读数函数摘除（§2.3、§4.1）。
5. **保留面零改**：RAM 腿判定式（`_calibrate_ram_ok`/`_pad_gb` 安全垫 2048 MiB）、`_HOT` 驻留账本机制、gauges 标定积累（§2.1-§2.2）。
6. **RAM 腿同权重感知（新增施工面）**：RAM 不足分支发 `/free` 前先 `_hot_lookup`＋`_weights_extract` 比对当前图权重——同权重不发 `/free`（直接放行/复检，不因 RAM 吃紧误伤同权重驻留）；异权重发 `/free`＋空 prompt 消费腿复检（复用 `_ab_pre_b_reclaim` 先例形制）。RAM 拒发腿本体保留（`_pad_gb`＋复检＋fail-closed），安全垫 2048 MiB 零改（§2.1b）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`：
  1. `_calibrate_vram_or_reject`（`:1805-1919`）整体改形为 `_resident_observe(seg, host_url, graph)`：保留 `_hot_lookup` 读账本（指纹作废清键零改）；同权重落 `{leg:"resident", hit:"same", ...}` 放行行；异权重落 `{leg:"resident", hit:"different", ...}`（无 `footprint_mib`/`total_mib`/`capacity`/`unlock_ref`）；无账本/作废落 `{leg:"resident", hit:"none", ...}`（作废带 `resident_stale`）；**函数体禁含 `raise`、`_admission_reject`、`_gpu_free_mib_by_uuid`、`_gpu_total_mib_by_uuid`、`_d_floor_mib`**。唯一调用点 `_pre_submit_calibrate` `:1943` 随改新名。
  2. `_pre_submit_calibrate`（`:1922-1967`）RAM 不足分支改形（设计 §2.1b）：首判 `_calibrate_ram_ok` 不通过时先 `_hot_lookup(host_url)`＋`_weights_extract(graph)` 比对驻留集，三支分流——同权重命中：**不发 `_free`**，直接复检 `avail2`（不睡）；异权重命中：新增 `_ram_reclaim_consume(host_url)`（`_free`＋空 prompt `_AB_PRE_B_RECLAIM_GRAPH` `_submit`＋`_wait(timeout=120)` 消费，失败吞并归因永不 raise，成功删 `ab-pre-b-reclaim_00001_.latent`，沿 `_ab_pre_b_reclaim` :2358-2390 先例形制），**不睡** `_PRE_SUBMIT_RECHECK_S`；无账本/作废/空集：现行 `_free`＋睡 `_PRE_SUBMIT_RECHECK_S`＋复检零改。复检放行/诚实拒发（`_calibrate_ram_ledger`＋`_calibrate_reject`）形制零改；分流归因只落控制台行 `[gateway] ram admission %s seg=%s hit=%s host=%s free=%s`（`free=skipped/consumed/flag-only`），台账行零改。`_pre_submit_calibrate` docstring `:1925-1927`（「显存腿 GPU 级 free 对照 `d_floor_mib`（fail closed）」）与 `:1955` 注释（「显存腿首检在岗」）随动勘正。
  3. `_tier_door_lines`（`:6553-6611`）：删除 `free = _gpu_free_mib_by_uuid() if gpu_wanted else {}`（`:6576`）与 `if gpu:` 水位判定块（`:6589-6608`，含 `_admission_reject` 与 `decisions` 追加）；保留门行生成与 null-vport 声明零门律。`decisions` 参数与 `_want_admission_ledger`（`:6697-6722`）翻转落行机制整体摘除；`_want_door_lines`（`:6725`）docstring 随动勘正；`gpu_wanted` 变量随摘。**`_WANT_CACHE` 第 7 槽定案（审计 B-1·现读 `:6689-6694`/`:6768-6769`/`:6774`/`:6792` 定死）**：`_WANT_CACHE` 改 6 元组——定义注释 `:6689-6694` 的 `admission baseline` 槽随摘；写点 `:6768-6769`（fallback 路径，删 `(c[6] if c else {})` 第 7 元素）与 `:6792`（正常路径，删 `base` 第 7 元素）同改；`:6774` 的 `base = _want_admission_ledger(role, decisions, c[6] if c else {})` 调用连同 `decisions = []`（`:6772`）与 `c[6]` 读一并摘除。禁保留 `{}` 恒写占位（死字段）；验收：全仓 `c[6]` 与 `_want_admission_ledger` 零命中、`_want_door_lines` 正常与 fallback 两路径复跑零红。
  4. 摘除 `_gpu_free_mib_by_uuid`（`:6344-6362`）、`_gpu_total_mib_by_uuid`（`:6365-6389`）、`_d_floor_mib`（`:6337-6341`）、`_admission_reject`（`:6403-6416`）、`_resident_note`（`:6392-6400`）五函数；`_TIER_EVENTS` 锁注释（`:6419-6421`）随动勘正；前段注释块（`:6324-6336`）随摘除勘正。
  5. `_ram_admission_or_reject`（`:6443`）docstring `:6455-6457` 旧账勘正（「vram waterline leg stays byte-level untouched」→ 退役口径）；`_HOT` 头注 `:425-437`（「Consumer: `_calibrate_vram_or_reject` resident-admission front leg only... falls back to the waterline gate」）随动勘正为观测面＋RAM 分流口径；`_hot_lookup` docstring `:1774-1784`（「falls back to the free-waterline gate」）随动勘正；`_admission_ledger_write`（`:6425`）保留零改，docstring `:6426-6427`（「vram waterline face and the RAM admission leg share this writer」）随动勘正。
- `gateway/plugins/comfy_split/safety_lines.py`：
  1. 摘除 `d_floor_mib()`（`:160-163`）。
  2. 头注 `:30`「显存腿/门行既有语义零触（waterline 行制＝两侧垫制之显存侧在册合法面）」勘正为退役口径。`STATUS_ENUM`/`TOP_KEYS`/`_ANCHORED_SECTIONS` 零改。
- `gateway/plugins/comfy_split/gateway_safety_lines.yaml`：
  1. 摘除 `vram_lines.d_floor_mib` 条目（`:109-116`）；`vram_lines` 段其余四条零改。
  2. 头注 `:8-9` 豁免枚注释中 `d_floor_mib` 句删改（保留 `v768_activation_safe_mib` 豁免句）。
- `tests/`（共写走 C1）：
  1. `tests/selftest_resident_admission.py` 重定向（§③-1）：行制随 §三.2；G2 塞不下拒发格删除改异权重有标定放行；G3/G4 回落水位改放行 `hit:"none"`；G6 判定式逐字钉改新函数体静态钉；**格 1 反臂订正**：同权重 RAM 吃紧 → `_free` 零发、直复检放行；新增异权重 RAM 吃紧格：`_free` 一发＋空 prompt 消费腿复检放行。
  2. `tests/selftest_pre_submit_calibration.py` 重定向：G5 显存水位臂改新口径（free 低于旧地板/`gpu={}` → 放行＋RAM 行在位）；`D_FLOOR` 常量与 `_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid` 注入点摘除；夹具随动；**同步订正 RAM 分流格**：同权重 RAM 吃紧 → `_free` 零发；异权重 RAM 吃紧 → `_free` 一发＋`_submit`/`_wait` 消费腿复检。
  3. `tests/selftest_comfy_split_parity.py`：`gateway_safety_lines.yaml` sha1 钉载荷后现值现算滚更（注释登记本票号）；`split_gateway.py`/`safety_lines.py` 钉若在册一并现算滚更。
  4. `tests/selftest_termdom_rename.py`：**无改动面（审计 B-2 订正·现读钉面核实）**。该册哈希钉面只钉调用方函数体（如 `_run_h3_three_leg`），无 `_pre_submit_calibrate` 函数体钉；`_pre_submit_calibrate` 只作夹具桩（`:1234`、`:1286`、`:1876`、`:1952` 的 `lambda *a, **k: None`）。本票改形不触钉值，处置＝复跑零红、**禁凭空滚钉**（误滚钉即弱化零触钉）；红则停手上报。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1/`（真机取证件落位·若施工席自跑真机重验）。

**禁动面（零触碰清单·验收 §③-2 对拍面）**：`_calibrate_ram_ok`/`_calibrate_ram_ledger`/`_calibrate_reject`/`_pad_gb`/`_PRE_SUBMIT_RECHECK_S`（`:1731-1771`）、`_pre_submit_calibrate` 四步序结构（`:1922-1967`，仅 `:1943` 调用点改名＋RAM 分流改形＋docstring 勘正）、`_free`（`:2141-2145`）、`_ab_pre_b_reclaim`（`:2358`，消费腿先例零改、RAM 腿新函数独立写）、`_submit`/`_wait`/`_post`/`_get`、`_hot_register`/`_hot_lookup`/`_hot_clear_by_url`/`_HOT`（`:437-490`/`:1774-1802`）、`_gauges_footprint_for`/`_weight_gauge_register`/`_gauges_*`、`_ab_leg_b`/`_yield_reclaim`/`_ram_admission_or_reject`/`_weight_admission_or_reject` 函数体、`_samecard_gate_conflict`/`_lane_worker`、`_gap_shrink_reclaim`（shrink 归还）、`h_free`/`h_interrupt`、`split_rules.py`、`ram_floor`/`ram_context_fingerprint`/`ram_queue`/`ram_identity_c1`/`legacy`/`pending_fill` yaml 段、`docs/`、八挂点 `_pre_submit_calibrate` 调用点（`:2402/:2553/:3946/:4103/:4210/:4290/:4322/:4368` 计数恒 8、位置零移）。

### 2-1 观测腿形制（设计 §1.4）

- 读账本：`_hot_lookup(host_url)` 指纹校验＋作废清键行为零改；`want = _weights_extract(graph)` 零改。
- 三行形制逐字沿设计 §三.2；控制台归因行形制 `[gateway] resident admission %s seg=%s hit=%s host=%s names=%s`（放行三格各一发，禁静默）。
- 函数内禁读 free/total 读数（不调 `_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`）；禁调 `_gauges_footprint_for` 判容量（RAM 腿侧的 `_pre_submit_calibrate` `:1934` 读标定零改，与观测腿分立）。
- 观测腿只归因、不决定 `/free`：同权重知识的决策消费唯一在 RAM 分流（§2-2），禁施工席把分流逻辑塞回观测腿或抽单次缓存合并两次 `_hot_lookup`。

### 2-2 RAM 分流形制（设计 §2.1b）

- 分流判定：`entry` 非 None 且 `want` 非空且 `entry.get("names")` 非空时比集——`set(want) == set(entry.names)` 同权重；集不等异权重；其余（无账本/作废/任一空集）归无账本支。
- 同权重支：`_free` 零发、零睡眠、直接 `avail2` 复检；复检不足照常诚实拒发。**footprint 减项不豁免**（`_calibrate_ram_ok` 判定式逐字零改，首判与复检同式）。
- 异权重支：`_ram_reclaim_consume(host_url)`——`_free`＋`_submit(host_url, _AB_PRE_B_RECLAIM_GRAPH, _submit_cid(None, host_url))`＋`_wait(host_url, pid, timeout=120)`；消费异常（`_submit`/`_wait`/`_submit_cid` 双缺 raise）吞并落 `[gateway] ram reclaim consume failed @%s: %s`、永不 raise、仍进复检；成功删 `ab-pre-b-reclaim_00001_.latent`（best-effort）；不睡 `_PRE_SUBMIT_RECHECK_S`。
- 无账本支：`_free`＋睡 `_PRE_SUBMIT_RECHECK_S`＋复检，现行形制逐字零改。
- 归因行：`[gateway] ram admission %s seg=%s hit=%s host=%s free=%s`（hit=same/different/none；free=skipped/consumed/flag-only）；台账行（`_calibrate_ram_ledger`）零改、零新增键。
- `_ab_pre_b_reclaim` 本体零改；`_ram_reclaim_consume` 独立新函数，禁抽公共函数动既有票面面。

### 2-3 行制收紧（设计 §三.2）

- `unlock_ref` 闭集收紧为既有 RAM/其他 leg 面值（`ram_pad` 等）；`waterline`/`resident_capacity`/`resident_capacity_uncalibrated` 三值退役，`capacity` 字段退役。`verdict` 枚举仍为 `{"admitted", "rejected"}`，`rejected` 只由 `leg:"ram"` 产出；`leg:"resident"` 行一律 `admitted`。
- 历史账 `facade_admission.jsonl` 中既有 waterline/resident_capacity 行零回改零迁移（append-only 史面）。

## ③ 验收格（机械可判·禁以「改门控凑绿」验收）

### ③-1 桩测（`tests/selftest_resident_admission.py` 重定向＋`tests/selftest_pre_submit_calibration.py` 重定向）

1. **同权重命中放行**：账本 `{host: names=[A,B], pid=P}`、图身份集 `{B,A}`、free 注入低于旧地板、PID 现读 P、avail ≥ PAD → 放行；断言 `_gpu_free_mib_by_uuid` 零调用（函数已摘除＝注入点不存在，静态钉直证）、台账行 `leg:"resident", hit:"same"`、无 `unlock_ref`/`capacity` 键。
2. **异权重放行**：账本 names=[A]、图 names=[C]、avail ≥ PAD → 放行；断言行 `leg:"resident", hit:"different"`、`resident_names` 在位、无 `footprint_mib`/`total_mib`/`capacity`/`unlock_ref` 键（有标定注入 footprint 亦不拒——容量预判已退役）。
3. **宿主重启作废**：账本 pid=P、现读 PID Q≠P、avail ≥ PAD → 作废清键＋放行行 `hit:"none"` 带 `resident_stale: {old_pid, new_pid}`；`_HOT` 键已清。
4. **无账本放行**：`_HOT` 空、avail ≥ PAD → 放行行 `leg:"resident", hit:"none"`（无 `resident_stale` 字段）；显存 free 注入低于旧地板/`gpu={}` 亦放行（新口径核心断言）。
5. **写点下界**：`_submit` 拒发 → 账本零写入；`_wait` 成功 → 整表替换＋现读 PID；写时 PID 读数 None → 不写（沿既有格 5 零改）。
6. **静态钉**：`_resident_observe` 函数体 grep `raise`/`_admission_reject`/`_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`/`_d_floor_mib` 零命中；`_pre_submit_calibrate` 内 `_resident_observe(` 调用点恰一处；八挂点 `_pre_submit_calibrate(` 计数恒 8；`_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`/`_d_floor_mib`/`_admission_reject`/`_resident_note`/`safety_lines.d_floor_mib` 定义零命中（全仓 grep）；`_ram_reclaim_consume` 函数体含 `_AB_PRE_B_RECLAIM_GRAPH`＋`_wait` 且无 `raise`。
7. **RAM 腿回归**：`selftest_pre_submit_calibration.py` G1-G4、G5（新口径）、G5 AB 衔接臂全绿；`_calibrate_ram_ok` 判定式（`avail - footprint >= pad`）逐字在位。
8. **同权重 RAM 吃紧不 `/free`（格 1 反臂订正·核心新增）**：账本 names=[A,B]、图 `{B,A}`、avail < PAD、复检 avail ≥ PAD → **放行且 `_free` 调用计数零**（`free_calls == []`）；断言台账行 `leg:"resident", hit:"same"` 与 `leg:"ram"` 放行行在位。复检仍不足反臂：`_free` 零发＋`_calibrate_reject` 诚实拒发（`unlock_ref="ram_pad"`）。
9. **异权重 RAM 吃紧 `/free`＋消费腿复检（核心新增）**：账本 names=[A]、图 [C]、avail < PAD、复检 avail ≥ PAD → 放行；断言 `_free` 一发（`free_calls == [host_url]`）、`_submit` 一发（消费图 `_AB_PRE_B_RECLAIM_GRAPH` 形制）＋`_wait` 一发；消费失败反臂：`_submit`/`_wait` 抛异常 → 归因行在位、永不 raise、复检放行/诚实拒发照常。
10. **无账本 RAM 吃紧现行形制**：`_HOT` 空、avail < PAD → `_free` 一发＋睡 `_PRE_SUBMIT_RECHECK_S`（注入睡眠计数）＋复检放行（零改对照格）。

### ③-2 禁动面对拍

`git diff` 对拍 §② 禁动面清单零触（函数体字节恒等＋挂点计数恒 8＋yaml 其余段零改）。

### ③-3 守卫册复跑

`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_bridgecid_gateface.py`、`tests/selftest_scalar_return.py`、`tests/selftest_media_profile.py`、`tests/selftest_te_sm_adapt_v2.py`、`tests/selftest_hfree_vurl.py` 全绿（钉滚更只许载荷后现值现算＋注释登记本票号，禁改断言凑绿）。

### ③-4 真机 A-5 补证联动（施工后由真机席执行·架构席不自验·禁以桩测替代）

退役装载（单杀 8080、看门狗拉起）后，经 8080 门面一次真实提交（VERIFY6 `submit_graph.json`，sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`，在册指纹 `2a89b75336ee5c5e6e48dbae`）：

1. **GPU1 free 无下限要求（前置条件去条件化补回·审计 B-3）**：提交前须现读 GPU1（1101 宿主卡）free 并落证据，free 读数只作证据记录、不作前置门；**若 free 低于旧地板 16384 MiB 仍能提交并命中，属本票核心验收点**（旧口径下必拒）。free ≥ 16384 MiB 时退役路径未被行使：本格不判全绿，须等 free < 16384 的条件窗重跑或主理人裁另定补证——**不得以 free ≥ 16384 的命中放行判 A-5 全绿**。
2. **命中复核**：T 腿零提交（cond_cache 命中 `2a89b75336ee5c5e6e48dbae`）；1101 节点 15 字面量 `31.28`（`scalars["15.seconds"] == 31.28`）；产物 ffprobe 时长 ≈31.28 s；scalars 零漂移。
3. **RAM 腿回归**：`facade_admission.jsonl` 有 `leg:"resident"` 归因行（`hit` 按账本态）＋`leg:"ram"` 放行行在位；若 avail < PAD 触发段内 `/free`＋复检，复检放行行在位（网关侧 `_free` 调用计数口径，禁以宿主日志行数反推）。
4. **部署硬门形制**：停机前核查三宿主队列全空（1101/2001/3001）＋无在飞任务；单杀 8080 PID（现读为准）；看门狗拉起后探活再提交；**禁杀看门狗**；回滚＝`git revert` 单提交＋单杀 8080 装载旧码。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度阶段：**本票无灰度开关**（退役后行为二值：拒发腿不存在即全量放行；无账本/命中形态统一放行、仅归因行分流）。施工前 8080 旧码全量拒发（账本空）、施工后全量放行——切换点＝单杀 8080 装载时刻，停机窗口形制见 §③-4-4。
- 上线判据：§③-1 十格全绿＋§③-2 禁动面对拍零红＋§③-3 守卫册全绿（含 termdom 复跑零红·禁滚钉）→ 可入链（单提交收口）；§③-4 真机 A-5 补证全绿 → 验收签。**§③-4 全绿含前置条件已行使**：§③-4-1 的 free < 16384 MiB 条件窗已实测（free ≥ 16384 时不得判全绿，见 §③-4-1）。
- 回滚判据：任何 §③-1/§③-3 格红、或真机 §③-4 出现 RAM 腿拒发后仍被误放行、或 `leg:"resident"` 行缺位、或 §③-1 格 8/9 任一 `/free` 发放形态不符（同权重误发 `/free`、异权重缺消费腿）→ `git revert` 单提交＋单杀 8080 装载旧码（回落水位拒发现状）；禁只回滚一半（代码/yaml/钉须同提交同回滚）。

## ⑤ 回执与收口

- 施工席回流件落 `.collab/returns/engineer/`（形制沿既有 RTN 册）；QA 独立验收签落 `.collab/audits/`（架构席不自审）。
- 回执收口并笔：回执收口并笔。放行登记落位：票面尾段 append。

## 修订记录

- 2026-12-26 初稿（开票轮）：基于 HEAD `fa7227b` 现读复核落笔；方向权威源＝用户 06:24 两句裁定；退役面／保留面／行制／安全线／验收线定案。
- 2026-12-26 修订版（订正轮）：吸收调查一＋调查二两份已落盘调查结论。章节修订摘要：① 票头补修订依据、用户最新裁定、拆分裁定补 RAM 腿同住理由、三问①③补分流与消费腿；② §① 新增第 6 条 RAM 腿同权重感知目标；③ §② 写域补 `_pre_submit_calibrate` RAM 分流改形与 `_ram_reclaim_consume` 新函数（独立于 `_ab_pre_b_reclaim` 零改）、禁动面补 samecard/shrink 零触，新增 §2-2 RAM 分流形制、§2-1 补观测腿不决定 `/free`；④ §③-1 新增格 8（同权重 RAM 吃紧不 `/free`）与格 9（异权重 `/free`＋消费腿复检），格 1 反臂订正、格 6 静态钉补消费腿形制钉；⑤ §④ 回滚判据补格 8/9 `/free` 发放形态不符；⑥ 设计件 §六原样登记调查二 §六 未证项 6 项，守卫册缺失 `tests/ram_safety_lines_guard_selftest.py` 列开放项不阻塞。
- 2026-12-26 审计必补订正轮（`vram-retire-fix`，依据 `QA审计-VRAM准入拒发腿退役-修订版-20261226.md`）：B-1 §②-1.3 写死 `_WANT_CACHE` 第 7 槽 `c[6]` 随删定案（改 6 元组；写点 `:6768-6769`/`:6792` 删第 7 元素、`:6774` 调用连同 `c[6]` 读一并摘除、禁 `{}` 占位），设计 §1.5 与 §六开放项③同步改为已定案；B-2 §②-4 订正 termdom 误诊——无 `_pre_submit_calibrate` 函数体钉（钉面只钉调用方函数体，校准入口只作夹具桩），改形不触钉值，复跑零红禁凭空滚钉，设计 §4.2 同步订正；B-3 §③-4-1 补回设计 §5.2 条件句（free < 16384 MiB 条件窗），free ≥ 16384 时不得判 A-5 全绿，§④ 上线判据同步注明 §③-4 全绿含前置条件已行使。观察项 O-1～O-5 只在设计 §六登记、不改施工面。

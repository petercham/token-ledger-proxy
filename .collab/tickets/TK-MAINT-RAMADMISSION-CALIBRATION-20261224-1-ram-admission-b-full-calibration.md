# 施工票：插件引擎侧资源调度——提交前校准（段预估对照＋PAD 安全垫＋不足先 /free 再复检）（维护·功能变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化；**排程第一**——主理人裁定顺序：插件引擎侧调度票先行、看门狗兜底告警票次之、h_free V_URL 与缓存污染票其后）

## 票头（登记区）

- 票 ID：`TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`
- 票型：维护·功能变更（插件引擎侧资源调度主票·升格——原「B/full 两挂点补齐」扩为「提交前校准」调度面；非微档：含 footprint 减项复活前置门、段内 /free 复检腿、显存腿缺口登记）
- 起草席位／修票权席位：架构席 `memleak-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`c6e509c`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 现读核对（主理人现读事实复核·架构席二次现读·行号漂移登记）：`_gauges_footprint_for` `gateway/plugins/comfy_split/split_gateway.py:1591`、`_weight_gauge_register` `:1623`、`_gauges_load` `:1548`（缺位返空表）、`_gauges_path` `:1524`（`env.work_dir()/facade_weight_gauges.json`）、`_weights_extract` `:598`；`judge_ram_admission` `gateway/plugins/comfy_split/safety_lines.py:304`（PAD＝`ram_floor.safe_mb.value / 1024.0`·`:323`·退场腿点名 `:317-322`）、`ram_admission_gate` `:336`；`_ram_admission_or_reject` `:5647`、`_weight_admission_or_reject` `:1685`（`:1690` 注释自白 footprint 减项消费腿随四线退册同死）；A/D/T/V 挂点 `:2106`/`:3342`/`:3528`/`:3251`/`:3449`/`:3560`；B 腿 `_ab_leg_b` `:1948`（`_submit` `:1957`·注释 `:1956` 自白「B 段不入闸」）；full 腿 `run_passthrough` `:3594`（`_submit` `:3605`·注释 `:3598-3600` 自白「现码零闸」）；`_seg_register`/`_seg_release` `:1804-1809`（`SEG_JOBS` 在途面）；`_free` `:1779`；`_gap_shrink_reclaim` `:3710`（`:3759-3761` 读已退册 `ram_admission_lines.line_A_safe`）。**gauges 落盘现势（起草轮实跑直证）**：`find` 全仓无 `facade_weight_gauges.json`、`.work/` 目录不存在——标定样本面零积累。**显存腿现势**：`vram_lines` 段有 `d_floor_mib`（16384）/`danger_waterline_mib`（71367）/`v768_activation_safe_mib`（68367）常数，但**按段显存实测表查无**——显存读数只有 GPU 级 `_gpu_free_mib_by_uuid`（`nvidia-smi --query-gpu=memory.free`·`:5579`）与 want-door 水位线（`:5780-5812`）；`_resident_note`（`:5600`）自白驻留租户扣减为 0（观测权威未定）。施工当拍以现读为准，漂移即在回执登记。
- 前置票：无（与 `TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1` 零写域交集——本票只触 `split_gateway.py`/`safety_lines.py`（如需扩面见 §②-2 白纸），巡检票只触 `ledger_watchdog.py`；与 `TK-MAINT-HFREE-VURL-20261224-1` 零交集）。事故锚＝`.collab/evidence/MEMLEAK-宿主内存未释放-调查-20261224.md` §1.2/§1.5；职责定谳锚＝用户 2026-12-24 质问（「该不该先 /free」是插件引擎侧调度职责、非看门狗职责）＋主理人现读事实（票头）。
- **拆票理由（§〇·主理人派单要求说明）**：执行前校准与看门狗巡检**同源同垫**（都锚 `ram_floor.safe_mb` 2048 MiB），但**不适合同票**：① 写域分属两个进程域（看门狗独立进程 `ledger_watchdog.py` vs 网关插件 `split_gateway.py`），租约面、装载基线（改名暂存态）、回归册完全分立；② 挂点形制不同——巡检腿是周期巡检状态机，校准腿是提交前同步调度判定（握图、权重清单、gauges、宿主 priv4 读数，唯插件引擎侧可做）；③ 排程语义不同——本票先行（引擎侧调度是用户质问的职责归位），巡检票降格为兜底告警次之。合票会使两域回归互相牵连，拆票零交集可并行验收。故另拆本票（升格版）。
- 候裁点：
  - **C-1 footprint 减项复活的缺位语义**：主理人倾向已明示（「gauges 缺位时退回 PAD 薄判定，不得因缺标定而拒发既有可用任务；有标定时 footprint 须入对照」）——本票按主理人倾向**定值**（§②-2 工程选项登记表标注「主理人倾向·待用户 L0 拍板」），若用户 L0 异议则本票 §②-2 减项复活段删除、只剩 PAD 薄判定扩面。**倾向非裁定**——施工前须主理人转用户确认；未确认时施工席只落 PAD 薄判定扩面（B/full 挂点＋六腿统一入口），减项复活腿留候裁开关面（缺省关）。
  - **C-2 段内 /free 复检的失败处置**：复检仍不足时＝诚实拒发（本票定值·同 PAD 拒语义）还是让路等待重试？本票按「诚实拒发」定值（§②-3），理由＝既有准入拒语义 GR-1 零稀释；若主理人裁「等待重试」，须另票评估队列面（`ram_queue` 段 `registered_inactive` 在册·§13.5）。
- 候处置完成条件：C-1 用户 L0 确认落票面 append 后方可施工减项复活腿；PAD 薄判定扩面（B/full 挂点）不受 C-1 阻塞，可先行施工。
- 止痛归因声明：本票＝职责归位（「该不该先 /free」按段/按权重预估对照，天然属于插件引擎侧调度）＋准入面覆盖补齐（B/full 两挂点），非缺陷兜底；内存撑满的根因（staged 权重不回落）由看门狗兜底告警票与 h_free 票承接，本票保证「投宿主前现读余量、不足先段内回收、仍不足不硬投」。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**六腿统一提交前校准入口**（新具名函数 `_pre_submit_calibrate(seg, host_url, graph)`，居 `split_gateway.py` 提交腿邻域）：读 `avail` 实读 → 段预估 `footprint = _gauges_footprint_for(graph)`（有标定时入对照）→ 判定 `avail - footprint >= PAD`（无标定时退回 `avail >= PAD` 薄判定）→ 不足时先段内回收（向段宿主 POST `/free`，复用 `_free` 形制）→ 复检 `avail` → 放行 / 诚实拒发。A/D 腿沿 `_ram_admission_or_reject` 拒时让路形制；T/V/B/full 沿 `_weight_admission_or_reject` 拒时诚实失败形制——**校准腿是两闸体的上层调度编排，不改两闸体判定式**（§②-2 白纸）。
  - ② 状态持有问＝零新盘上状态面：读数探针 `avail_phys_gb()` 现成；footprint 面 `facade_weight_gauges.json` 现成（登记腿 `_weight_gauge_register` 在岗·缺位返空表）；拒行落既有 `facade_admission.jsonl`；复检间隔/样本门为 §②-2 工程选项（内存态节流键）。
  - ③ 失效归属问＝`avail` 读数 `None` → 诚实拒发（fail closed 沿册）；gauges 缺位/形制被拒 → 退回 PAD 薄判定（**不得因缺标定拒发**·主理人倾向定值）；段内 /free POST 异常 → 吞并归因一行后复检（复检读数决定放行/拒发，不因 POST 异常直接拒发）；footprint 减项复活腿失效 → 回落 PAD 薄判定（减项是收紧向，失效方向为「恢复旧行为」而非「误杀正常请求」）。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/split_gateway.py` 提交腿＋`safety_lines.py` 如扩面见 §②-2 白纸）＋测试域（`tests/` 滚更）；零 docs 域、零配置域、零宿主源码域。
- 威胁实例背书＝事故实证（报告 §1.5）＋职责定谳（用户质问原文）：无执行前校准的腿会硬投进已撑满的内存，放大事故面；「该不该先 /free」需要按段/按权重的预估消耗对照（图内 loader 清单 `_weights_extract`＋gauges 台阶＋宿主 priv4 读数），只有插件引擎侧握有这些面。现读直证：A/D/T/V 四腿提交前已接 PAD 薄判定（`:2106`/`:3342`/`:3528`/`:3251`/`:3449`/`:3560`），唯 B 腿与 full 腿零闸；footprint 标定腿（`:1591`/`:1623`）在岗但**零调用点**、落盘样本零积累（`.work/` 不存在）。
- 产品闸状态＝用户 L0 已裁职责归位（2026-12-24 质问）＋执行前校准方向（2026-12-24 追加裁定「一定在执行实例任务前校准可用内存余量」）；footprint 缺位语义主理人倾向在场、待用户 L0 拍板（C-1）；零对外报文新增（拒发语义 GR-1 诚实失败现成）。
- 产品符合性确认＝验收格全机械可判（§③：挂点静态直证＋注入读数放行/拒/复检三态直证＋gauges 缺位退薄判定直证＋台账行制直证）；关键例子见 §③。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋在册裁定 D-20261201/TK-RAM-20261209-45＋用户质问/追加裁定原文）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

用户质问定谳（2026-12-24）：「我们不是所有的每一款权重、每一段的内存消耗之前都做过测试记录吗？直接对照比较一下对应实例任务运行前的实际内存、显存余量，就知道该不该先执行 /free 了吧？这个工作不应该是看门狗的，而是 ComfyUI 分段插件的引擎侧资源调度管理职责，对吗」——**对**。主理人现读事实复核确认：标定腿在岗但已从准入判定退场、落盘样本零积累、看门狗进程不可见图与 gauges。故本票升格为插件引擎侧资源调度主票。

现码核对结论（架构席二次现读·写入票面作为规格前提）：

1. **标定腿在岗、零调用点**：`_gauges_footprint_for(graph)`（`:1591`）逐权重 max 取值（图内 loader 清单对 gauges 键）；`_weight_gauge_register`（`:1623`）提交成功回收时点 priv4 前后差登记（保守 max 更新·`samples++`）。但 `judge_ram_admission`（`safety_lines.py:304`）现行判定式只比 `avail >= PAD`，footprint 减项腿随 RAM-45 教义收口退册（`:317-322` 退场腿点名；`_weight_admission_or_reject` `:1690` 注释自白「footprint 减项消费腿随四线退册同死」）；`_weight_admission_or_reject`（`:1685`）只调 `ram_admission_gate`，**不消费 `_gauges_footprint_for`**（grep 直证零调用点）。
2. **标定样本面零积累**：`_gauges_path`（`:1524`）＝`env.work_dir()/facade_weight_gauges.json`；起草轮实跑 `find` 全仓查无该文件、`.work/` 目录不存在。`_gauges_load`（`:1548`）缺位返空表（docstring 自白「zero subtrahend = B3 缺标定不拒 semantic」）。**票内登记此现状，不得默认「记录齐全」**——footprint 复活须先过样本积累门（§②-2 前置门＋附票 `TK-OBS-WEIGHT-GAUGES-20261224-1`）。
3. **显存腿缺口登记**：`vram_lines` 段有 `d_floor_mib`（16384）/`danger_waterline_mib`（71367）/`v768_activation_safe_mib`（68367）常数，但**按段显存实测表查无**——显存读数只有 GPU 级 `_gpu_free_mib_by_uuid`（`nvidia-smi --query-gpu=memory.free`·`:5579`）与 want-door 水位线（`:5780-5812`）；`_resident_note`（`:5600`）自白驻留租户扣减为 0（观测权威未定）。本票显存侧只做「GPU 级 free 实读对照 `d_floor_mib`」（现成形制），**不发明按段显存 footprint**（缺口登记 §⑤）。

本票目标＝插件引擎侧提交前校准：**avail 实读对照（段预估 footprint 与本段权重 gauges 台阶）＋PAD 安全垫，余量不足先执行 /free（段内回收）再复检放行/拒发**；缺标定时退回 PAD 薄判定，六腿统一入口覆盖 A/D/T/V/B/full。

### 缺口盘点（现码在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | B 腿 `_submit` 前零准入闸（`:1957`） | **本票主修面之一**＝统一校准入口挂点 |
| G-2 | full 腿 `run_passthrough` `_submit` 前零准入闸（`:3605`） | **本票主修面之二**＝统一校准入口挂点 |
| G-3 | footprint 减项复活：标定腿零调用点、样本零积累 | **本票主修面之三**＝样本积累前置门＋减项复活（C-1 待拍板·缺位退薄判定） |
| G-4 | 不足时无「先段内 /free 再复检」调度腿（现成闸只拒不回收） | **本票主修面之四**＝校准入口内 /free 复检腿（A/D 沿让路形制、T/V/B/full 沿诚实失败形制） |
| G-5 | 按段显存实测表查无 | **登记不发明**：显存侧只用 GPU 级 free＋`d_floor_mib` 现成形制；按段显存标定另案评估 |
| G-6 | `_gap_shrink_reclaim` 读已退册 `ram_admission_lines.line_A_safe`（`:3759-3761`） | **登记不修**：现行 yaml 无此段 → `line_v` 恒 `None` → 恒 `skipped_waterline` 零 POST（死读·既有行为）——另案评估；本票验收面含「该腿行为零变化」直证 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`（统一校准入口新函数＋六腿挂点＋段内 /free 复检腿）——主生产代码写面。
- `gateway/plugins/comfy_split/safety_lines.py`（**仅在减项复活需扩 `judge_ram_admission` 签名时**：如扩面，须保持 PAD 薄判定语义恒等、新增 footprint 参数缺省 `None` 时逐字节同旧判定；**若减项复活在 `_pre_submit_calibrate` 内编排（推荐），`safety_lines.py` 字节零触**——施工席以推荐形制为准，扩面须停手上报候裁）。
- `tests/`（共写走 C1）：新增或滚更一册 `tests/selftest_pre_submit_calibration.py`（校准三态夹具）；`tests/selftest_comfy_split_parity.py` / `tests/selftest_termdom_rename.py` 若有六腿函数体哈希钉，随挂点滚值滚更（施工轮现读定夺，滚值现算＋随修注沿册）；`tests/ram_safety_lines_guard_selftest.py` 闸体钉零触（闸体字节零触）。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1/`（取证目录）。

**禁动面（零触碰清单·验收⑥对拍面）**：`gateway_safety_lines.yaml`、`_ram_admission_or_reject`（`:5647`）与 `_weight_admission_or_reject`（`:1685`）本体、`_yield_reclaim`、`_LEG_RECOVERY`、`_post_failure_unload`、`_gap_shrink_reclaim`（`:3710`·死读登记不修）、`_gauges_footprint_for`（`:1591`）与 `_weight_gauge_register`（`:1623`）本体、`h_free`/`h_interrupt`（另票）、`ledger_watchdog.py`、`config.json`、`docs/`、改名暂存半成品零触（施工须在主理人排程的装载基线上进行——若排程基线仍为暂存态，施工席停手上报，禁在暂存态上叠改）。

### 2-1 统一校准入口（新具名函数·居提交腿邻域）

- `_pre_submit_calibrate(seg, host_url, graph)`：提交前调度编排，返回 `None`（放行）或抛 `RuntimeError`（诚实拒发·形制同 `_weight_admission_or_reject` 拒行文案）。流程白纸（四步机械序·零裁量）：
  1. **实读 avail**：`safety_lines.avail_phys_gb()`（现成探针·`GlobalMemoryStatusEx`）；`None` → 落账拒行（`unlock_ref="ram_pad"`）＋诚实拒发（fail closed 沿册）。
  2. **段预估对照**：`footprint = _gauges_footprint_for(graph)`（C-1 拍板后启用；未拍板/减项腿缺省关时 `footprint = None`）。判定式：`footprint is not None` → `avail - footprint >= PAD`（PAD＝`ram_floor.safe_mb.value / 1024.0`·经 `safety_lines()` 现读·禁抄面值）；`footprint is None` → `avail >= PAD`（PAD 薄判定·缺标定不拒）。PAD 读数缺位（yaml 装载失败）→ 沿 `safety_lines()` 现成语义（启动 fail closed / 运行期续用上一份合法面），不新增异常面。
  3. **不足先段内 /free**：判定不满足时向段宿主 POST `/free`（复用 `_free` 形制 `:1779`·payload `{"unload_models": true, "free_memory": true}`）；POST 异常吞并归因一行后仍进复检（不因 POST 异常直接拒发）。复检间隔为 §②-2 工程选项（内存态节流键）。
  4. **复检放行/拒发**：复检 `avail` 按步骤 2 判定式重判——满足 → 落账放行行＋返回 `None`；仍不满足 → 落账拒行＋诚实拒发（A/D 腿拒时先 `_yield_reclaim` 让路再拒——沿 `_ram_admission_or_reject` 现成形制；T/V/B/full 拒时不让路——沿 `_weight_admission_or_reject` 现成形制；**让路射程零扩**）。
- **挂点白纸**：六腿各加一枚 `_pre_submit_calibrate` 调用，位置＝各腿现成闸调用点逐字替换（A `:2106`、D `:3342`/`:3528`、T `:3251`/`:3449`、V `:3560`、B `:1957` 前、full `:3605` 前）。替换语义：`_ram_admission_or_reject`/`_weight_admission_or_reject` 本体**保留不删**（回滚面与既有钉面），挂点改为调校准入口；若 QA 认为删本体钉面过大，施工席停手上报候裁（校准入口内复用两闸体判定式，挂点只换调用名）。B 腿顺序沿 `_gauge_pre` 先行现位（同旧票白纸）；full 腿沿 `_gauge_pre` 先行现位。
- **显存腿白纸**：校准入口内显存侧只读 GPU 级 `_gpu_free_mib_by_uuid()`（现成·`:5579`）对照 `_d_floor_mib()`（现成·`:5572`）——显存 free < `d_floor_mib` 时落账拒行（`unlock_ref="waterline"`·同 `_admission_reject` 行制）＋诚实拒发；**不发明按段显存 footprint**（缺口登记 §⑤）。显存读数缺位（nvidia-smi 异常返 `{}`）→ 沿 `_admission_reject` 现成形制落账 `free reading missing` 拒行（fail closed·与 want-door 水位线恒等）。

### 2-2 footprint 减项复活前置门（C-1 待拍板·缺省关）

- **前置门（样本积累门）**：减项复活腿启用条件＝`facade_weight_gauges.json` 在位且该图 loader 清单的**全部**权重均有 `footprint_gb > 0` 的 gauges 条目（`_gauges_footprint_for` 返非 None 即门过——全缺位返 None 时退薄判定；部分命中时沿现成 `max` 口径取已标定枚的最大值，**未标定枚不猜减项**——`_gauges_footprint_for` docstring 现成语义 `:1595-1596`）。样本积累观察由附票 `TK-OBS-WEIGHT-GAUGES-20261224-1`（只读观察）验收：观察窗内 gauges 条目数/样本数是否达到可消费状态；未达门时减项腿保持缺省关（PAD 薄判定扩面照常施工）。
- **缺位语义（主理人倾向·待用户 L0 拍板）**：gauges 缺位/形制被拒/图内权重全未标定 → **退回 PAD 薄判定，不得因缺标定而拒发既有可用任务**（`_gauges_load` docstring 现成语义「B3 缺标定不拒」）；有标定时 footprint 须入对照（步骤 2 减项式）。此倾向未拍板前，减项腿缺省关、施工席只落 PAD 薄判定扩面。
- **保守 max 更新律零触**：`_weight_gauge_register` 的面值不降更新（`:1657-1658`）与 `samples++` 零触——标定样本的积累由既有登记腿自然产生，本票不加采样器。
- **工程选项登记表（非裁定值·出处白纸·施工席只取本表值）**：
  | 参数 | 工程选项值 | 出处 |
  |---|---|---|
  | `/free` 后复检间隔 | 60s | 架构席工程选项：/free 旗标须下次 prompt 消费（报告 §1.3），60s 给旗标消费＋回落观察窗；裁定值来源缺位 |
  | 减项启用门 | `_gauges_footprint_for` 返非 None（全缺位退薄判定） | 现成函数语义 `:1591-1606`（非新裁定） |
  | `_due` 节流档 | 120s | 沿 `GUARD_ALARM_LOG_EVERY_S` 现成档（非新裁定） |

### 2-3 自测规格（`tests/selftest_pre_submit_calibration.py`）

- 夹具形制：monkeypatch `safety_lines.avail_phys_gb` 注入读数序列、mock `_free`/`_gpu_free_mib_by_uuid`/`_gauges_footprint_for`（沿 `ram_admission_gate` `readings` 注入先例·生产腿零变）；TMP gauges 文件夹具：
  - ① avail ≥ PAD 且显存充足 → 六腿均放行（`_submit` 照常）；
  - ② avail < PAD、段内 /free 后复检 avail ≥ PAD → 放行（复检腿直证·POST 形制全等）；
  - ③ avail < PAD、/free 后复检仍 < PAD → 诚实拒发（`_submit` 零调用·台账拒行全等）；
  - ④ gauges 缺位 → 退 PAD 薄判定（avail ≥ PAD 放行·**不得因缺标定拒发**）；gauges 有标定 → `avail - footprint >= PAD` 判定（footprint 入对照直证）；
  - ⑤ avail `None` → 诚实拒发（fail closed）；显存 free < `d_floor_mib` → `unlock_ref="waterline"` 拒行；
  - ⑥ `_gap_shrink_reclaim` 行为零变化：现行 yaml 无 `ram_admission_lines` → `line_v` 恒 `None` → `skipped_waterline` 零 POST（死读登记直证·本票不修）。

## ③ 验收标准（机械可判·QA 独立复跑）

1. **挂点静态直证**：`grep -n "_pre_submit_calibrate" split_gateway.py` 命中六腿挂点（A/D/T/V/B/full）且各位于该腿 `_submit` 前；`_ram_admission_or_reject`/`_weight_admission_or_reject` 本体与 `safety_lines.py`（减项未拍板时）零 diff。
2. **自测全绿**：`python tests/selftest_pre_submit_calibration.py` 六格全绿（§②-3）；若滚更 parity/termdom 钉，相关册全绿且滚值与施工后现算值一致。
3. **放行/复检/拒发三态直证**：① 充足放行；② 不足→/free→复检放行（POST 目标＝段宿主 URL、payload 全等）；③ 复检仍不足→诚实拒发且 `_submit` 零调用（夹具 ①-③ 绿）；台账行制全等（`leg:"ram"`/`unlock_ref:"ram_pad"` 或 `waterline`）。
4. **缺标定退薄判定直证**：gauges 缺位时 avail ≥ PAD 放行（不因缺标定拒发）；有标定时减项式判定生效（夹具 ④ 绿·仅 C-1 拍板后验收此格；未拍板时减项腿缺省关、此格记「待拍板」不得宣称已验证）。
5. **让路射程零扩**：A/D 拒时 `_yield_reclaim` 照常；T/V/B/full 拒时 `_yield_reclaim` 零调用（夹具 ①-③ 绿）；`_gap_shrink_reclaim` 行为零变化（夹具 ⑥ 绿）。
6. **禁动面对拍**：`git diff` 施工面只含 `split_gateway.py`（校准入口＋六挂点）、`tests/` 新册/滚更册、`.collab/tickets/`、`.scratch/`；`gateway_safety_lines.yaml`、`ledger_watchdog.py`、`config.json` 零 diff。
7. **候裁门**：C-1 未拍板时减项复活腿判「不可施工」（只落 PAD 薄判定扩面）；C-2 未裁时复检失败处置按「诚实拒发」定值施工（§②-1 步骤 4）——若主理人裁等待重试，停手上报。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- **启用条件**：装载基线确认后随网关正常重启生效——本票无开关面（校准是准入语义的职责归位，非可调策略）；减项复活腿缺省关，启用须样本积累门通过（附票验收）＋C-1 拍板双条件。
- **回滚判据**：上线后出现「avail 充足（≥ PAD 且显存充足）却被拒发」或「拒行未落账」→ 立即回滚校准入口挂点（`git revert` 形制·主理人排程）；出现「avail < PAD 仍硬投」→ 判校准入口失效，转架构席复核。
- **通过判据**：§③-1/2/3/5/6 全绿；上线后观察 ≥1 个工作日 `facade_admission.jsonl` 中校准放行/拒行形制与在册行制一致（无拒行事件则记「未触发·待自然事件」不得宣称已验证拒发腿）。

## ⑤ 边界（不做清单）

- 不改闸体判定式：`judge_ram_admission`/`ram_admission_gate` 字节零触（除非减项复活扩签名——须停手上报候裁）；不立新阈值（PAD 只来自 `ram_floor.safe_mb`；显存门只用 `d_floor_mib`）。
- 不发明按段显存 footprint：显存侧只用 GPU 级 free＋`d_floor_mib` 现成形制；按段显存标定（nvidia-smi 枚归因现成注释 `:5080` 自白「GPU 级总值无枚归因＝丙-3 判退」）另案评估。
- 不扩让路射程：A/D 拒时让路形制零触；T/V/B/full 拒时不让路。
- 不修 `_gap_shrink_reclaim` 死读（`:3759-3761` 读已退册 `line_A_safe`）——登记为存量残留另案评估（本票验收只直证其行为零变化）。
- 不改成功尾释放腿、不改 `h_free`/`h_interrupt`（另票）；不动 `ledger_watchdog.py`（兜底告警票）。
- 不做执行中复探（`runtime_guard_gate` pending_fill 在册·软线 2.3 候裁数不落值）——另票。
- 不动改名暂存半成品。

## 回执落位

- 施工回执：`.collab/returns/engineer/`（RTN 件·四字段）；QA 独立验收签：`.collab/audits/`。
- 挂点声明：回执须含六腿挂点现读摘录与 C-1 拍板状态声明。

# 施工票：看门狗内存兜底告警腿——端口活着但系统内存撑满的守卫缺位补齐（维护·功能变更）

状态：**draft（裁定已落·降格为兜底告警票·排程候主理串行派发）**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化；**排程次于插件引擎侧调度票 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`**）

## 票头（登记区）

- 票 ID：`TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1`
- 票型：维护·功能变更（守卫层兜底告警新形制——引入探针/阈值/兜底动作两面，须主理人排程后施工；**降格说明见 §〇**）
- 起草席位／修票权席位：架构席 `memleak-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`c6e509c`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 现读核对（调查报告行号漂移登记·起草轮现读为准）：调查报告称 `guard_cycle` `:985`、`port_is_up` `:1139`、`read_guard_roster` `:617`；现读（工作树，含未提交改动面）＝`guard_cycle` `gateway/ledger_watchdog.py:983`、`port_is_up` `:1139`（一致）、`read_guard_services` `:482`、`_validate_guard_item` `:398`、`read_guard_roster` `:610`（漂移 -7 行）。端口活着即 `continue` 在 `:1021-1024`。施工当拍以现读为准，漂移即在回执登记。
- 前置票：无（本票与同批 `TK-MAINT-HFREE-VURL-20261224-1` 写域正交——本票不触 `split_gateway.py`；与 `TK-MAINT-CONDCACHE-POISON-20261224-1` 零交集；执行前校准腿另拆 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`——拆票理由见该票 §〇）。事故锚＝`.collab/evidence/MEMLEAK-宿主内存未释放-调查-20261224.md` §1.4/§1.5/§1.6-3。
- **候裁点：零枚（用户 L0 已裁 2026-12-24·裁定原文见票尾 append；降格修订见 §〇）**：
  - C-1 动作档位＝分级：**告警 → /free → 复检仍超阈才受控重启**，不要盲目重启（重启一定导致当时任务失败）；3001 默认只告警。**降格后重启档改为「只告警不重启」**（in-flight 判据不可得·§〇 核对结论）；/free 广播保留为系统级兜底。
  - C-2 阈值＝**绑定 `ram_floor.safe_mb`（2048 MiB·D-20261201 裁定·单源真源）作可用内存安全垫**；本票**禁止再发任何建议阈值数值**（8GB/20GB/3 拍等一律删除）；连续拍数等纯工程参数以 §②-2.1 工程选项登记表声明出处，施工席不得冒充裁定值。
  - C-3 巡检范围＝只巡 `family == "comfyui"`（架构席推荐·用户未反对·默认采用）。
- 候处置完成条件：无（裁定已落；排程由主理人串行派发——插件引擎侧调度票先行，本票次之）。
- 止痛归因声明：本票＝事故面守卫层**兜底**补位（报告 §1.5 断点链④「看门狗只探端口、无内存阈值」），非缺陷兜底；按段/按权重预估对照与段内 /free 决策归插件引擎侧调度票，本票只做系统级兜底告警；宿主侧 /free 旗标语义与网关成功尾不发 /free 属另一断点（h_free 票 / 既有 HOTWIN 政策），本票不预设其修复。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`guard_cycle` 端口探活分支（`:1021-1024`）之后、端口 UP 路径内新增内存巡检子腿（具名函数 `mem_pressure_probe` + `mem_pressure_action`，独立于端口 DOWN 重拉腿）；采样节律复用既有 `watchdog_interval_s`（config.json 现值 5s·热读）；阈值判据直接消费 `gateway_safety_lines.yaml` 的 `ram_floor.safe_mb`（§②-1 消费方式核对结论）；连续超阈计数走 `st` 状态字典（防单拍抖动误触发）。
  - ② 状态持有问＝零新盘上状态面：阈值读 `gateway_safety_lines.yaml`（`GATEWAY_SAFETY_LINES` env 优先→缺省 `gateway/gateway_safety_lines.yaml`，沿 `env.py:29` 取档语义）；开关/档位字段读 config 既有热读面（`read_settings` / `_validate_guard_item` 扩字段）；连续超阈计数、分级阶段键与节流键全在内存 `states` 字典（`_due` 节流先例同制）；采样读数不落盘、不入账本。
  - ③ 失效归属问＝探针读数失败（ctypes 异常、进程枚举缺位）→ **fail-open 零动作**（端口探活腿照常、内存腿静默跳过并 `_due` 节流一行归因）——失效方向为「回缩到现状守卫语义」，绝不因探针故障误杀健康宿主；安全垫读数失败（yaml 缺位/窄解析失败）→ **巡检腿整体停用并 `_due` 节流一行归因**（绝不用猜值垫顶——面值单源律）；档位字段缺省/非法值 → `_bounded_range` 回落 `alarm`（3001 缺省即 `alarm`）；`mem_pressure_enabled` 缺省 false → 出厂零行为变化。
- 三域归属：守卫代码域（`gateway/ledger_watchdog.py`）＋配置域（`config.json` `backend_plugins[].guard_entries` 字段扩目）＋测试域（`tests/selftest_watchdog.py` / `selftest_watch_guard_contract.py` 滚更）；零 docs 域、零插件代码域、零宿主源码域。
- 威胁实例背书＝事故实证（报告 §1.4）：`guard_cycle` 唯一判据 `port_is_up`；全文件 `avail_phys|psutil|WorkingSet|FreeRAM|memory.*threshold` 零命中；用户亲证 1101/2001「强制关掉才释放、看门狗重拉」，日志 mtime 与重拉一致。
- 产品闸状态＝用户 L0 已裁方向（2026-12-24 派发面：「内存问题优先：1101/2001 强制关掉才释放，现实例是看门狗重拉的；系统内存撑满时所有服务无法运行」）＋裁定 append 三枚已拍（动作分级/2048 安全垫绑定/只巡 comfyui）＝在场。
- 产品符合性确认＝验收格全机械可判（§③ 夹具注入读数直证＋真实 yaml 解析直证＋分级动作序列直证）；关键例子见 §③。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指调查报告在册 FACT＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## 〇、降格说明（职责归位核对·架构席现读定谳）

用户 2026-12-24 质问定谳：「该不该先 /free」需要按段/按权重的预估消耗对照（图内 loader 清单、gauges 台阶、宿主 priv4 读数），只有插件引擎侧握有这些面——**是插件引擎侧资源调度职责，不是看门狗职责**。架构席现读复核三条事实：

1. **看门狗进程不可见调度面**：看门狗是独立进程（`sys.path` 仅 `gateway/` `:98`），只能看到端口与系统内存；插件引擎侧握有图、权重清单（`_weights_extract` `:598`）、gauges（`_gauges_footprint_for` `:1591`）与宿主 priv4 读数（`safety_lines.priv4_gb`）。按段决策天然属于引擎侧（`TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`）。
2. **in-flight 判据看门狗不可得**：网关侧在途面 `SEG_JOBS`（`_seg_register`/`_seg_release` `:1804-1809`）居网关进程内存，看门狗无共享状态面（`guard_entries`/状态字典只有端口与子进程句柄，grep `in_flight`/`SEG_JOBS` 零命中）；看门狗无法判「重启时是否有在飞任务」。
3. **重启档降格结论**：原 C-1 裁定「/free 后复检仍超阈才受控重启」的前提是「无在途任务时才重启」——判据不可得，故**重启档改为「只告警不重启」**并登记（§②-2 第三级封顶告警）；/free 广播保留，但**明示仅作系统级兜底**（无段/无权重预估、无复检放行语义），按段 /free 决策归引擎侧调度票。

本票降格后职责边界：**只守「端口活着但系统内存撑满」的兜底告警**（告警 → 系统级 /free 广播 → 复检仍超阈只告警不重启）；段内回收与准入放行/拒发归引擎侧调度票。

## ① 目标（需求面值全誊·裁定在册）

用户裁（2026-12-24 派发面）＝内存问题优先。事故形态＝**端口活着但系统内存被 staged 权重 + pinned RAM 副本撑满**（报告 §1.3/§1.5）：宿主进程不死、端口不 down，看门狗 `port_is_up` 恒真 → 永久 `continue`，只等进程被杀才重拉；系统内存撑满时所有服务无法运行。

本票目标＝在 `guard_cycle` 端口探活之外加**内存兜底告警腿**，判据绑定既有安全垫真源、动作分级不盲目重启（降格后职责边界见 §〇）：

1. **采样**：每巡检拍读系统可用物理内存（GB）与被守宿主进程的 Working Set（GB）——采样源与实现形制在 §②-1 白纸（Windows 原生 API，禁 psutil 依赖，沿仓内既有零新依赖纪律；读失败 fail-open）。
2. **判据**：可用内存 < `ram_floor.safe_mb`（2048 MiB·单源真源）即超阈；连续 N 拍超阈才进入兜底动作（N 为 §②-2.1 工程选项）；单拍抖动不触发。单进程 WS 上限判据**不设**（无裁定值来源——2048 MiB 只锚系统可用内存；WS 只作告警行读数呈现与复检回落证据，禁施工席自立 WS 阈值）。
3. **兜底动作分级（C-1 裁定＋降格·写死）**：第一级 **告警**（`_due` 节流）→ 第二级 **系统级 /free 广播**（向该宿主 POST `/free`——**明示仅作系统级兜底**：无段/无权重预估、无复检放行语义；按段 /free 决策归插件引擎侧调度票 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`）→ **复检**（间隔见 §②-2.1 工程选项）仍超阈 → **第三级只告警不重启**（in-flight 判据不可得·§〇 核对结论；`mem_pressure_action: "restart"` 档位值在字段解析面保留但执行腿封顶告警——施工席不得以任何手段重启，禁自创 `taskkill` 形制）。
4. **互斥顺序**：内存腿只在端口 UP 路径内运行，与端口 DOWN 重拉腿、依赖世代闸（`dep_gen`）、卡互斥（`card_exclusion_block`）零交集——不消费 `cooldown_s`/`gens`、不改 `st["last_launch"]`、不计入 SAFELOAD 连败计数（`fails`）。
5. **出厂零行为变化**：`mem_pressure_enabled` 缺省 false / 字段缺位 → 巡检腿不运行，`guard_cycle` 行为与改前恒等（守卫册哈希钉随动口径见 §②-3）。

### 缺口盘点（报告在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 看门狗只探端口、无内存阈值（§1.4） | **本票主修面**＝兜底告警腿＋安全垫绑定判据＋兜底动作两级（告警＋系统级 /free 广播） |
| G-2 | 宿主 /free 仅置旗标、空闲不消费（§1.3） | **本票只承认不修**：/free 广播动作后验收须复读可用内存是否回落证据，宿主侧立即消费改造另案（报告 §1.6-4 不建议本轮触碰） |
| G-3 | 网关成功尾不发 /free（§1.2） | **票外面**＝h_free 票与既有 HOTWIN 政策范畴，本票不预设 |
| G-4 | 3001 VAE 驻留契约（§1.4/§1.6-1） | **本票须避让**：3001 巡检腿默认只告警（第一级封顶）；升档须条目显式声明，禁一刀切重启 3001 |
| G-5 | 执行前校准与按段 /free 决策（B/full 挂点、footprint 对照） | **另拆票** `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`（插件引擎侧调度主票·写域在网关提交腿、与巡检腿零交集，理由见该票 §〇） |
| G-6 | 重启升档 in-flight 判据不可得（`SEG_JOBS` 居网关进程） | **降格登记**：重启档改为「只告警不重启」（§〇 核对结论）；in-flight 判据若未来经网关面暴露，重启档另票评估 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/ledger_watchdog.py`（巡检腿主面）——唯一生产代码写面。
- `config.json`（`backend_plugins[].guard_entries` 三 ComfyUI 条目字段扩目）——配置写面；字段值须与 §②-2.1 工程选项表一致，施工席不得自填阈值（阈值只能来自 `gateway_safety_lines.yaml`）。
- `tests/selftest_watchdog.py`、`tests/selftest_watch_guard_contract.py`（守卫册滚更＋新夹具）——测试共写走 C1。
- `.collab/tickets/`（本票票面 append 裁定与施工回执）、`.scratch/TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1/`（取证目录）。

**禁动面（零触碰清单·验收⑧对拍面）**：`gateway/plugins/comfy_split/*` 全族（含 `safety_lines.py`、`gateway_safety_lines.yaml`——本票**只读**该单，不 import、不改）、`gateway/collector_proxy.py`、`gateway/plugin_bootstrap.py`、`docs/`、宿主源码 `C:\Work\ComfyUI-cu130\ComfyUI`、启动脚本 `start_comfyui*.bat`、`split_gateway.py` 改名暂存半成品零触。

### 2-1 探针腿与安全垫消费方式（`gateway/ledger_watchdog.py` 新增具名函数）

**消费方式核对结论（架构席现读定夺·票内写死）**：看门狗是**独立进程**——`sys.path` 仅 `gateway/`（`:98`）、stdlib + `paths.py`，**禁 import 插件域 `safety_lines.py`**（居 `gateway/plugins/comfy_split/` 且依赖 `yaml`——本机默认 python 实测无 pyyaml；插件域装载律 fail-closed 与看门狗 fail-open 纪律亦冲突）。故巡检腿**直读 `gateway_safety_lines.yaml` 的 `ram_floor.safe_mb`**：取档 `GATEWAY_SAFETY_LINES` env 优先→缺省 `os.path.join(HERE, "gateway_safety_lines.yaml")`（沿 `env.py:29` 取档语义逐字，`HERE`＝`gateway/`）；只取 `ram_floor.safe_mb.value` 单值，**禁抄 2048 入码**（面值单源律 C2 族沿册）。

- `safety_pad_gb()`：直读 yaml 窄解析 `ram_floor.safe_mb.value` → GiB 换算（`/ 1024.0`，§15.0 台账口径）；窄解析白纸：只认 `ram_floor:` 段内 `safe_mb:` 键的 `value:` 整数行（缩进形制沿现行单 `:28-29`），**禁引入 yaml 库、禁解析其余段**；文件缺位/段缺位/值非整数/值 ≤ 0 → 返回 `None`（调用方停用巡检腿并 `_due` 节流一行归因，**绝不用猜值垫顶**）；读数带 `(mtime_ns, size)` 守卫缓存（沿 `safety_lines.py:132` 形制·人改单热生效）。
- `system_avail_gb()`：读系统可用物理内存（GB·float）。实现白纸：Windows 原生 `GlobalMemoryStatusEx`（ctypes·`kernel32`，与 `safety_lines.py:181` 同原语）；读失败/异常 → 返回 `None`（fail-open 信号，调用方零动作）。
- `proc_working_set_gb(pid)`：读单进程 Working Set（GB·float）。实现白纸：`ctypes` `OpenProcess`＋`K32GetProcessMemoryInfo`（与 `safety_lines.py:246` 同原语）；pid 缺位/进程已退出/权限异常 → 返回 `None`。**禁按端口反查进程**（端口→PID 映射无现成形制）；宿主进程 PID 来源声明：`st["proc"]` 仅覆盖看门狗亲拉实例，外部拉起的宿主无 PID——**无 PID 的宿主只走系统可用内存判据**，WS 只作告警行读数呈现，禁猜 PID。
- 三函数纯读、零副作用、零打印（归因 print 落巡检腿调用面，沿本仓先例）。

### 2-2 判据腿与分级动作（C-1/C-2/C-3 裁定落点）

- **开关与字段**（`_validate_guard_item` `:398` 扩目，沿 `_bounded_range` 回落纪律）：
  - 顶层（`read_settings` 热读面扩）：`watchdog_mem_pressure_enabled`（缺省 false）；`watchdog_mem_pressure_sample_s`（采样节律·缺省＝`watchdog_interval_s` 同拍，禁低于 5s 以免探针风暴——施工轮现读 `read_settings` `:262` 形制后定落点）；`watchdog_mem_pressure_consecutive_n`（连续超阈拍数）；`watchdog_mem_pressure_recheck_s`（/free 广播后复检间隔）。**阈值字段一律不入 config**——可用内存安全垫只来自 `gateway_safety_lines.yaml`（§②-1）；config 内任何 `*_gb`/`*_mb` 内存阈值字段出现即判违例。
  - 条目级（`guard_entries` 扩目）：`mem_pressure_action`（`alarm`/`free`/`restart`·缺省 `alarm`；3001 条目缺省 `alarm` 且升档须逐条显式声明才生效——§① G-4 避让钉）；`mem_pressure_enabled`（条目级覆盖·缺省继承顶层）。
  - 字段缺位/非法 → 回落缺省（开关 false＝腿不运行；档位 `alarm`）；内存字段解析失败只丢该条目内存腿，**不丢条目本身**（沿 `_validate_guard_item`「broken entry is skipped」纪律的反向——内存字段是附挂面，破了只关内存腿）。
- **判据**：端口 UP 且开关开且采样拍到期且安全垫读数在位时：`avail = system_avail_gb()`，`pad = safety_pad_gb()`；超阈条件＝`avail is not None and avail < pad`（**唯一判据**，无 WS 阈值）；`avail is None` → 探针盲拍＝该拍零计数、零动作、`_due` 节流一行归因（键 `memprobe`·120s 档沿 `GUARD_ALARM_LOG_EVERY_S`）；`pad is None` → 巡检腿整体停用、`_due` 节流一行归因（键 `memguard`·120s 档）。连续 `consecutive_n` 拍超阈 → 进入分级动作；任一拍不超阈 → 计数清零、阶段回落第一级。
- **采样节律**：默认随 `guard_cycle` 每拍（`watchdog_interval_s` 现值 5s）；若 `sample_s` > interval，内部按 `st["mem_last_sample"]` 节流。复检期间不重复触发（`st["mem_action_at"]` 节流键）。

- **兜底动作序列（写死·降格后·状态机 `st["mem_stage"]` ∈ {0, 1, 2}）**：
  - **第一级 告警**（`mem_pressure_action` ∈ {`alarm`, `free`, `restart`} 均先过）：`_due` 节流一行 `GUARD MEM-PRESSURE: <name>:<port> avail=<x>GB pad=<y>GB ws=<z or ->`（键 `memalarm`·120s 档）；零 HTTP、零进程动作。档位为 `alarm` 的条目在此封顶（3001 缺省即此档）。
  - **第二级 /free 广播（系统级兜底·明示）**（档位 ∈ {`free`, `restart`}）：向 `http://127.0.0.1:<port>` POST `/free` `{"unload_models": true, "free_memory": true}`（与 `split_gateway._free` `:1779` 同形 payload）；POST 异常吞并归因一行；置 `st["mem_action_at"]=now`、`st["mem_stage"]=2`，**复检拍**（`recheck_s` 后）复读 `avail`：不超阈 → 阶段清零（兜底 /free 生效）；仍超阈且连续计数重新满 → 第三级（**只告警不重启**，见下）。本级 /free 是**系统级兜底**——无段/无权重预估、无复检放行语义；按段 /free 决策归引擎侧调度票。
  - **第三级 只告警不重启（降格封顶·in-flight 判据不可得）**：复检仍超阈时只落升级告警行 `GUARD MEM-PRESSURE ESCALATED: <name>:<port> avail=<x>GB pad=<y>GB (free broadcast issued, still over threshold)`（键 `memesc`·120s 档），**零重启、零杀进程**。理由：网关侧在途面 `SEG_JOBS`（`_seg_register`/`_seg_release` `:1804-1809`）居网关进程内存，看门狗无共享状态面，无法判「重启时是否有在飞任务」；重启一定导致当时任务失败，故在判据不可得时重启档封顶告警。字段解析面保留 `mem_pressure_action: "restart"` 值（回落/解析形制零改），但执行腿**不得**以任何手段重启——施工席自创 `taskkill` 形制判违例。in-flight 判据若未来经网关面暴露，重启档另票评估。
  - 复读/复检期间不重复触发（`st["mem_action_at"]` 节流键）；任一拍 `avail >= pad` 阶段清零。
- **与 `card_exclusion_block` 的顺序**：内存腿在端口 UP 分支内（`:1021-1024` 之后），卡互斥判定只在端口 DOWN 重拉块（`:1109-1113`）——天然分立，零顺序冲突；降格后内存腿无重启动作，与卡互斥零关系。

### 2-2.1 工程选项登记表（非裁定值·出处白纸·施工席只取本表值）

| 参数 | 工程选项值 | 出处（架构席工程选项·非用户裁定） |
|---|---|---|
| `watchdog_mem_pressure_consecutive_n` | 3 | 架构席工程选项：防单拍抖动误触发的最小连续确认（`watchdog_interval_s` 现值 5s × 3 ＝ 15s 确认窗）；裁定值来源缺位，故登记为工程选项，未来改值随票 |
| `watchdog_mem_pressure_recheck_s` | 60 | 架构席工程选项：/free 旗标须下次 prompt 消费（报告 §1.3），60s 给旗标消费＋WS 回落观察窗；裁定值来源缺位，登记为工程选项 |
| `watchdog_mem_pressure_sample_s` 缺省 | ＝ `watchdog_interval_s` 同拍 | 沿 `read_settings` 热读形制；下限 5s（探针风暴防护·架构席工程选项） |
| `_due` 节流档 | 120s | 沿 `GUARD_ALARM_LOG_EVERY_S` 现成档（非新裁定） |

**禁抄面值白纸**：`2048` / `2.0`（GiB 换算）等安全垫面值**只可出现在本票引用行与 yaml 单内**，`ledger_watchdog.py` 代码面出现 `2048`/`2.0` 字面量即判违例（验收②静态扫描）。

### 2-3 测试滚更

- `tests/selftest_watchdog.py`：新增夹具——① 开关缺省/关态：`guard_cycle` 端口 UP 路径行为与改前恒等（零新日志行）；② 探针注入：`system_avail_gb`/`safety_pad_gb` 以 monkeypatch 注入读数序列——低于安全垫 1 拍不触发、连续 N 拍触发第一级告警行；③ `avail=None` 全盲拍零动作；④ `safety_pad_gb` 窄解析：现行 yaml 读数 == 2048 MiB；文件缺位/值非法 → `None` 且巡检腿停用；⑤ 兜底动作序列：档位 `free` 时告警→/free POST 形制直证（payload 全等、异常吞并）→复检不超阈阶段清零；复检仍超阈只落升级告警行、**零重启**（档位 `restart` 与 `free` 行为恒等封顶·进程动作面零调用直证）；⑥ `_validate_guard_item` 内存字段解析：缺省/非法回落、条目级覆盖、3001 缺省档位 `alarm`。夹具沿该册既有注入形制（现读定夺）。
- `tests/selftest_watch_guard_contract.py`：若册内有 `_validate_guard_item` 字段闭集/守卫契约钉，随字段扩目滚更（施工轮现读定夺，禁扩判据语义）。

## ③ 验收标准（机械可判·QA 独立复跑）

1. **开关关态恒等**：`watchdog_mem_pressure_enabled` 缺省/缺位时，`guard_cycle` 端口 UP 路径日志与改前逐行恒等（自测夹具 ① 绿＋QA 复跑）；`git diff` 只在内存腿新增函数与字段解析面，端口 DOWN 腿字节零触（`git diff -U0` 对拍）。
2. **安全垫单源直证**：`grep -n "2048\|2\.0" gateway/ledger_watchdog.py` 施工面零命中（面值只来自 yaml）；`safety_pad_gb()` 对现行 `gateway_safety_lines.yaml` 读数 == 2048 MiB（自测夹具 ④ 绿）；文件缺位/值非法 → `None` 且巡检腿停用（夹具 ④ 绿）；config.json 无任何 `*_gb`/`*_mb` 内存阈值字段（`grep` 直证）。
3. **判据计数**：注入读数序列 `avail` 低于安全垫 1 拍 → 零动作；连续 N 拍 → 恰一档第一级告警行；中间插入一拍正常读数 → 计数清零、重新计数（夹具 ② 绿）。
4. **探针全盲 fail-open**：`avail` 返回 `None` → 零动作、零重启、`_due` 节流归因行至多一条/120s（夹具 ③ 绿）。
5. **兜底动作序列**：档位 `free`：告警→/free POST（目标 `http://127.0.0.1:<svc port>`、payload 全等、异常吞并）→复检不超阈阶段清零；复检仍超阈只落升级告警行、**零重启**（夹具 ⑤ 绿）。档位 `restart` 与 `free` 执行行为恒等封顶（进程动作面零调用·`launch_guarded`/`taskkill` 零命中直证）；档位 `alarm`：只告警零 HTTP（夹具 ⑤ 绿）。**任意档位未连续满 N 拍即触发 /free 判红；任何档位出现重启/杀进程动作判红（降格封顶）**。
6. **字段回落**：`_validate_guard_item` 对内存字段缺省/非法值回落缺省且条目本身保留（夹具 ⑥ 绿）；3001 条目 `mem_pressure_action` 缺省为 `alarm`（配置直读）。
7. **真实 config/yaml 解析**：现行 `config.json`（`guard_entries` 三 ComfyUI 条目）经 `read_guard_roster` 解析后内存字段全部取缺省、巡检腿零运行（起草轮现读基线：`watchdog_interval_s: 5`、三条目字段闭集现读在册）；现行 yaml `ram_floor.safe_mb.value == 2048`（实读在册）。
8. **禁动面对拍**：`git status`/`git diff --stat` 施工面只含 `gateway/ledger_watchdog.py`、`config.json`、`tests/selftest_watchdog.py`、`tests/selftest_watch_guard_contract.py`（如动）、`.collab/tickets/`、`.scratch/`；`gateway/plugins/comfy_split/*`（含 `safety_lines.py` 与 `gateway_safety_lines.yaml`）与宿主源码零 diff。
9. **候裁门**：裁定已落 append（本票尾段）——施工席以 append 原文为裁定真源；阈值/动作值与 append 逐字一致（不一致判红，不得以工程选项表冒充裁定值）。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- **启用条件**：`watchdog_mem_pressure_enabled: true` 写入 `config.json` 后下个 `guard_cycle` 拍热生效（沿 `read_settings` 热读形制）——灰度第一步＝只开 `alarm` 档三条目，观察 ≥1 个工作日日志中 `GUARD MEM-PRESSURE` 命中频次与误报面；第二步（须主理人再裁）＝1101/2001 升 `free` 档（系统级兜底）；3001 维持 `alarm` 直至 VAE 锚重挂成本评估另票。**重启档降格封顶告警**——无第三步升档面（in-flight 判据不可得）。
- **回滚判据**：任一命中面出现「健康宿主被误判 /free」或探针读数异常行频次 > 1 行/120s 节流上限 → 立即将 `watchdog_mem_pressure_enabled` 置 false（热读回滚，零重启看门狗），回滚后守卫行为回落改前恒等（验收 ① 形制）。
- **通过判据**：连续 3 个工作日巡检运行无误报 /free、无探针全盲持续态（全盲归因行 ≤ 1 次/日），且至少一轮真实内存压力事件被第一级告警捕获并留行（无事件则判据记「未触发·待自然事件」不得宣称已验证兜底动作腿）。

## ⑤ 边界（不做清单）

- 不改宿主 `/free` 旗标消费语义（`ComfyUI/main.py:435-447`）；不改 `split_gateway.py` 成功尾释放腿；不改 `h_free`/`h_interrupt`（另票 `TK-MAINT-HFREE-VURL-20261224-1`）。
- 不 import 插件域 `safety_lines.py`；不给 `gateway_safety_lines.yaml` 写回；不引入 yaml 库或 psutil 等新依赖；不按端口反查 PID 猜测进程（PID 来源缺口声明见 §②-1）。
- 不巡检 LLM 宿主（8787/8080 等）——C-3 已裁只巡 `family == "comfyui"`，扩面另票。
- 不做宿主空闲自动卸载（报告 §1.6-4 不建议本轮）；不做 D/A 成功尾 /free（HOTWIN 政策冲突，报告 §1.6-5）。
- 不做执行前校准与按段 /free 决策——另拆 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`（插件引擎侧调度主票·写域在网关提交腿）。
- **不重启、不杀进程**（降格封顶）：in-flight 判据不可得（`SEG_JOBS` 居网关进程），重启档只告警；禁自创 `taskkill` 形制，禁以任何手段重启宿主。
- 不设单进程 WS 上限判据（无裁定值来源）；WS 只作告警行读数呈现。
- 3001 巡检默认只告警——/free 拆 VAE 锚的驻留契约冲突（报告 §1.6-1）须另票评估，不在本票内裁量。

## 回执落位

- 施工回执：`.collab/returns/engineer/`（RTN 件·四字段）；QA 独立验收签：`.collab/audits/`。
- 裁定 append 落位：本票票面尾段（C-1/C-2/C-3 裁定原文＋裁定人＋时间）。

---

## 裁定 append（用户 L0·2026-12-24·主理人转达）

> **C-1 动作档位**：先 /free，如果还无效再重启，**不要盲目重启，重启一定导致当时任务失败**。即分级动作：告警 → /free → 复检仍超阈才受控重启。3001 默认只告警（避 VAE 锚），其余档位票内写死。
>
> **C-2 阈值**：**内存保持 2048 安全垫**，这是早就定好的事情。主理人现读核对：`gateway/plugins/comfy_split/gateway_safety_lines.yaml:28-29` `ram_floor.safe_mb.value: 2048`（MiB，D-20261201 裁定）已是单源真源，消费面在 `safety_lines.judge_ram_admission`。**票内禁止再发 8GB/20GB/3 拍等建议值**——巡检判据必须绑定 `ram_floor.safe_mb`（2048 MiB）作可用内存安全垫，连续拍数等工程参数若需另定，在票内明示为工程选项并登记出处，不得冒充裁定值。
>
> **C-3 巡检范围**：沿架构席推荐（只巡 family=comfyui），用户未反对，默认采用。
>
> **架构席修订落实**：本票已按裁定全量修订——§②-1 消费方式核对结论＝看门狗独立进程禁 import 插件域 `safety_lines.py`（依赖 yaml、本机默认 python 无 pyyaml），巡检腿直读 `gateway_safety_lines.yaml` 的 `ram_floor.safe_mb`（窄解析、禁抄 2048 入码）；§②-2 分级动作写死（告警→/free→复检→重启，3001 只告警）；§②-2.1 工程选项登记表（consecutive_n=3 / recheck_s=60 / 采样下限 5s）明示为工程选项非裁定值；§③ 验收②静态扫描禁面值入码。候裁点清零。
>
> **降格修订（用户质问职责归位·2026-12-24）**：按段/按权重预估对照与段内 /free 决策归插件引擎侧调度票 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`；本票降格为兜底告警票——/free 广播保留但明示仅作系统级兜底，重启档改为「只告警不重启」（in-flight 判据 `SEG_JOBS` 居网关进程、看门狗不可见，§〇 核对结论）。排程次于引擎侧调度票。

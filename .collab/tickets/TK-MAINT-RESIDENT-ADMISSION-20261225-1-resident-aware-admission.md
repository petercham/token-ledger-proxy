# 施工票：驻留感知准入——插件侧驻留账本（扩 `_HOT`），同权重复用不再被迫卸载（维护）

状态：**draft**（开票轮＝只写票面＋设计件；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-RESIDENT-ADMISSION-20261225-1`
- 票型：维护（准入闸结构性缺口修复·显存腿驻留感知）
- 起草席位／修票权席位：架构席 `residency-admission-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`aa9edc7`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-25）
- 设计件：`.collab/architect/设计-驻留感知准入-20261225.md`（§三 账本规格、§四 决策矩阵、§五 射程、§六 验收线——本票规格以设计件为真源，施工席按票施工，设计件与票面冲突时停手上报，禁现场裁量）
- 事实源：`.collab/evidence/GPU1-OCCUPANT-20261225.md`（PID 70700 独占 19,090 MiB·free 5,049 < 地板 16,384）；`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md`（B 段 `unlock_ref="waterline"` 拒发）；宿主日志 `C:\Work\ComfyUI-cu130\c1101-console.log` 末次装载定谳（设计 §一.4·:12858/:12871 MiniMaxMusic3 族、:12873 Prompt executed、:12875 起 fresh 段零装载）；宿主源码事实（机主定谳·`ComfyUI/comfy/model_management.py:1011` 装载补卸／`:914-918` dynamic VRAM 旗标跳过卸载）
- 前置票：`TK-MAINT-ABLEG-ADMISSION-20261225-1`（已施工入链·本票零复改其代码）；`TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1`（校准入口四步序零改·本票只扩 `_calibrate_vram_or_reject` 签名与前段分支）
- **拆分裁定：单票不拆**。理由：账本键换位（§三.2）、补挂五点、决策矩阵三格、PID 指纹失效四件共享同一写面（`split_gateway.py` 的 `_HOT`/`_hot_register`/`_calibrate_vram_or_reject`）与同一验收面（驻留判定闭集）；拆开则中间态「账本已扩腿、准入未消费」或「准入已消费、补挂未齐」任一态都会在生产面留半截语义（T/B/V/full 补挂未齐前账本命中面残缺、决策矩阵先行上线即误放行）。单票一次闭合，依赖序＝写面内先账本后判定（施工席顺序自定·验收格闭集为准）。
- 候裁点：**零枚**（键、时机、失效检测、异权重容量预判、RAM 分立五项均已由架构席在设计件定案）
- 候处置完成条件：无。
- 止痛归因声明：本票修的是「准入闸盲看 free 水位、不认权重已驻留可复用」——不是显存地板线或判据口径问题（`d_floor_mib` 与判定式本体零改）；验收以「同权重命中零 free 判定放行＋异权重宿主自卸日志 N>0」为通过线，禁以「拒发行消失」单独判绿。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`_calibrate_vram_or_reject`（sg.py:1765）前段新增驻留分支（`_hot_lookup` 读账本＋指纹校验→同权重放行／异权重容量预判→无账本走现状判定式）；`_hot_register` 键由 lane 名换 `host_url`、值换 `{names, ts, pid}`，三现调用点改参＋T/B/V/full 五补挂点并排 `_weight_gauge_register`。
  - ② 状态持有问＝进程内内存 `_HOT` 单账本（扩腿·不落盘·不新造）；写点＝各腿 `_wait` 成功回收时点整表替换（下界性质·失败不写）；失效＝端口监听 PID 指纹不等/缺位作废清键＋`/free` 透传与 `h_free` 全清腿随键换位继承。
  - ③ 失效归属问＝指纹作废 → 回落现状水位闸（fail-closed）；异权重容量预判塞不下 → 诚实拒发 `unlock_ref="resident_capacity"`；写点异常吞并不成为第二失败源；RAM 腿判定不足照常 `_free`＋复检/拒发现路。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/split_gateway.py` 一处）＋测试域（`tests/` 新册＋既有册复跑）；零 docs 域、零宿主源码域、零配置域（yaml 面值零改）。
- 威胁实例背书＝GPU1 占用调查定谳：1101 宿主 PID 70700 独占 GPU1 19,090 MiB（宿主日志 :12858/:12871 末次装载 MiniMaxMusic3TEModel＋MiniMaxMusic3），free 5,049 < 地板 16,384 → music-split-verify4 前置门停手、只能手动停宿主腾卡；同权重重复提交同样被盲拒（结构性·非偶发竞态）。
- 产品闸状态＝主理人派单在场（2026-12-25 架构席任务·含机主两条追加裁定：1101 日志实证＋异权重矩阵改写）；零对外报文新增（准入拒/放行行制沿 `facade_admission.jsonl` 现成写手·`unlock_ref` 新增两枚 `resident_capacity`/`resident_capacity_uncalibrated`；拒/放行行新增字段 `resident_stale`/`resident_names`/`capacity`）。
- 产品符合性确认＝验收格全机械可判（§③ 桩测六格断言＋真机三格读数）。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指在册证据＋宿主源码定谳＋现码现读）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

把准入闸从「盲看 free 水位」改为「插件侧驻留账本感知」：

1. **驻留账本扩腿**：`_HOT`（sg.py:433）键换 `host_url`、值换 `{names, ts, pid}`；八挂点提交腿在 `_wait` 成功回收时点整表替换写账（T/B/V/full 补挂·设计 §三.2/§三.3）。
2. **宿主重启失效**：写入时记端口监听 PID（`safety_lines._pid_listening_on`），准入读时现读比对，不等/缺位 → 作废清键、回落水位闸（设计 §三.4）。
3. **决策矩阵三格**（设计 §四）：同权重命中 → 直接放行（零 free 判定、零停宿主）；异权重命中 → 放行并信任宿主装载时卸旧（容量预判塞不下才诚实拒发）；无账本/作废 → 现状水位闸 fail-closed。`/free` 禁发范围**仅限显存语境**（驻留分支前段禁发）；RAM 腿既有 `_free`＋复检原样保留（设计 §四.0.1）。`_calibrate_vram_or_reject` 判定式本体零改，驻留分支全部落在函数前段。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`：
  1. `_HOT` 扩腿：键 lane 名 → `host_url`（`_port_of` 归一）；值 `[{"name","kind","loaded_at"}]` → `{names: [...], ts: int, pid: int|None}`；头注 :425–433 改写为准入消费声明。`_hot_register` 签名 `host_url` 换参＋全函数 `try/except` 吞并归因（设计 §三.3）。
  2. 三现调用点改参：A（:2412）、D tsplit（:3756）、D h3（:3930）——传入 `dit_url`。
  3. 五补挂点（与 `_weight_gauge_register` 同 `try` 内并排）：B（`_ab_leg_b` :2252 邻域·`aux_url`）、T tsplit（:3639 邻域）、T h3（:3850 邻域）、V h3（:3961 邻域）、full（:4006 邻域·`D_URL`）；`internal` 形参逐点沿用现成排除集（桥件名走 `_internal_artifact_name` 机械排除·补挂点传 `()`）。
  4. 作废腿随键换位：`_hot_clear_by_url`（:475–481）改按 `upstream` 直清 `_HOT`（`_port_of` 归一）；`h_free`（:4941–4942）全清循环零改；lane 退役清键三处（:4436/:4529/:4539）改按 lane `url` 清。
  5. `_calibrate_vram_or_reject(seg)`（:1765）→ `_calibrate_vram_or_reject(seg, host_url, graph)`；前段新增驻留分支（`_hot_lookup` 读账本＋指纹校验→同权重放行／异权重容量预判→无账本走现状判定式 :1770–1782 逐字）；唯一调用点 :1806 随改。新增辅助 `_hot_lookup(host_url)`（指纹校验＋作废清键）与 `_gpu_total_mib_by_uuid()`（形制沿 `_gpu_free_mib_by_uuid` :5971 逐字·读 `uuid,memory.total`；可与 free 读数合发一探针，施工席现读定夺·禁另立第二探针族）。
  6. 归因：放行/拒发行经 `_admission_ledger_write` 同写手落 `facade_admission.jsonl`；`unlock_ref` 闭集新增 `resident_capacity`（异权重有标定塞不下）＋`resident_capacity_uncalibrated`（异权重无标定向放行·未做容量断言）；拒/放行行带 `leg:"resident"`/`hit`/`resident_names`/`resident_stale`/`capacity` 字段（有读数才带·缺位不猜）；控制台归因行 `print("[gateway] resident admission ...")`（设计 §四.4）。
     - **`capacity` 分流（验收必补定谳）**：`capacity:"measured"` 只在 footprint 与 total 两读数俱全且判定式执行后成立；total 读数缺位（`_gpu_total_mib_by_uuid()` 返 `{}`）与无标定同格归 `capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`（放行、`total_mib: None` 如实带），禁 `capacity:"measured"` 与 `total_mib: None` 并存。
- `tests/`（共写走 C1）：新增 `tests/selftest_resident_admission.py`（§③-1 桩测六格）；`tests/selftest_pre_submit_calibration.py` 复跑零红（G1 八挂点计数恒 8、G5 vram reject 入口行为零改断言保留）；守卫册 `tests/selftest_comfy_split_parity.py` 复跑。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-RESIDENT-ADMISSION-20261225-1/`（真机取证件落位·若施工席自跑真机重验）。

**禁动面（零触碰清单·验收 §③-2 对拍面）**：`_calibrate_vram_or_reject` 判定式本体（:1770–1782 逐字·驻留分支只在前段）、`_pre_submit_calibrate` 四步序（:1785–1830 零改·含 :1806 调用点仅随签名改参）、`_calibrate_ram_ok`/`_calibrate_reject`/`_calibrate_ram_ledger`、`_free`（:2004–2008）、`_submit`（:1854）/`_wait`（:1979）/`_post`/`_get`、`_weight_gauge_register`/`_gauges_*`（格二只读消费）、`safety_lines.py`（`_pid_listening_on` 现成复用）、`_ab_pre_b_reclaim`、`split_rules.py`、`split_graphs.py`、`cond_split.py`、yaml 配置、`docs/`。

### 2-1 账本扩腿（设计 §三）

- 写时身份集：`_weights_extract(graph)` 去重保序（与 `_registry_gate`/`_weight_gauge_register` 同一提取函数·禁另立第二提取面）；`internal` 排除集逐点沿用现成形制。
- 写时指纹：`safety_lines._pid_listening_on(_port_of(host_url))`；读数 `None` → **不写**（缺指纹不建账）。
- 命中判定：`set(want) == set(have)` 且 `want` 非空（空集不命中·设计 §三.5）；顺序无关。
- 写点永不成为第二失败源：全函数 `try/except`、异常吞并＋具名归因行（沿 `_weight_gauge_register` :1680–1682 先例）。

### 2-2 决策矩阵（设计 §四）

- **格一 同权重**：放行；断言面：`_gpu_free_mib_by_uuid` 零调用、驻留分支不发 `_free`。RAM 腿照常先行（`_pre_submit_calibrate` 序不变）：avail 充足 → RAM 段 `_free` 零调用；RAM 不足 → RAM 段 `_free`＋复检原样执行（显存语境禁发、RAM 语境保留·设计 §四.0.1）。
- **格二 异权重**：容量预判 `footprint_mib <= total_mib`（`_gauges_footprint_for` 读标定·`_gpu_total_mib_by_uuid` 读卡总量）；塞不下 → 拒发 `unlock_ref="resident_capacity"`、归因写明「新权重 footprint > 卡总量」＋三读数；**无标定** → 以 `d_floor_mib` 代理放行（登记 `capacity:"unmeasured"`＋`unlock_ref="resident_capacity_uncalibrated"`·未做容量断言·**禁止回落 free 水位判**）；驻留分支显存语境禁发 `_free`（自测钉死·RAM 段既有 `_free` 保留）。
- **格二 total 读数缺位（验收必补定谳·写死）**：`_gpu_total_mib_by_uuid()` 返 `{}`（`total_mib is None`）时，与无标定同格并入 `unmeasured`——放行＋`capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`＋`total_mib: None`（未做容量断言·账本下界不写）；**禁**落 `capacity:"measured"`（有标定只验放行＋未标定标记在位，禁以任务成功断言容量可行）。归因闭集按容量证据有无分流：任一读数（footprint / total）缺位即无容量证据归 `unmeasured`，两读数俱全才归 `measured`。施工修法：有标定分支 `total_mib is None` 时按 `unmeasured` 落行（非 `measured`），`_gpu_total_mib_by_uuid` docstring「缺位按 unmeasured 处理」与实现一致；新增 total 缺位自测格（§③-1 格 2）。
- **格三 无账本/作废**：现状判定式逐字执行（最小 free vs `d_floor_mib`·读数缺位 fail closed·`_admission_reject` 行制不变）；作废拒/放行行带 `resident_stale`。保留水位闸理由：驻留身份未知时的保守预筛、非重复回收腿（设计 §四.3）。

### 2-3 归因打印（设计 §四.4）

每格放行/拒发落 `facade_admission.jsonl` 一行；`unlock_ref` 闭集＝`waterline`（格三不变）＋`resident_capacity`（格二有标定塞不下）＋`resident_capacity_uncalibrated`（格二无标定向放行）；`resident_stale`/`resident_names`/`capacity` 为拒/放行行字段（非 `unlock_ref` 值）；控制台归因行各一发（禁静默放行）。

## ③ 验收格（机械可判·禁以「改门控凑绿」验收）

### ③-1 桩测六格（`tests/selftest_resident_admission.py`·夹具形制沿 `selftest_pre_submit_calibration.py` 的 `_Inject` 注入面·monkeypatch `_gpu_free_mib_by_uuid`/`_gpu_total_mib_by_uuid`/`safety_lines._pid_listening_on`/`_gauges_footprint_for`/`_free` 计数；`/free` 断言一律以**网关侧 `_free` 调用计数**（`_Inject.free_calls`）度量·分情形判定，**禁以宿主日志 `models unloaded.` 行数反推 `/free` 调用次数**——dynamic VRAM 模型旗标消费时显存显式跳过卸载、RAM 释放不打印该行，行计数会假绿）

1. **同权重命中放行**：账本 `{host: names=[A,B], pid=P}`、图身份集 `{B,A}`（顺序异）、free 注入 5,049（< 地板）、PID 现读 P、avail 注入 ≥ PAD → 放行；断言 `_gpu_free_mib_by_uuid` **零调用**、网关侧 `_free` 计数 **0**、台账行 `leg:"resident", hit:"same"`。**RAM 吃紧反臂**：avail 注入 < PAD → RAM 段 `_free` 一发合法（`free_calls == [host_url]`）、VRAM 腿仍旁路（`_gpu_free_mib_by_uuid` 零调用）、复检 avail ≥ PAD 放行。
2. **异权重放行＋塞不下拒发**：账本 names=[A]、图 names=[C]、footprint 注入 12,000 MiB、total 24,564 MiB、free 注入 5,049、avail ≥ PAD → 放行、网关侧 `_free` 计数 **0**（驻留分支显存语境禁发）、`hit:"different"`；反臂 footprint 30,000 > total → 拒发 `unlock_ref="resident_capacity"`、拒行带 footprint/total 读数。**无标定反臂**：footprint 注入 None → 放行＋台账行 `capacity:"unmeasured"`、`unlock_ref:"resident_capacity_uncalibrated"`，**只验放行＋未标定标记在位，禁以任务成功断言容量可行**（设计 §四.2 风险边界）。**total 缺位反臂（验收必补新增）**：footprint 注入 512 MiB（有标定）、`_gpu_total_mib_by_uuid` 注入 `{}` → 放行＋台账行 `capacity:"unmeasured"`、`unlock_ref:"resident_capacity_uncalibrated"`、`total_mib: None`、网关侧 `_free` 计数 **0**；**禁**落 `capacity:"measured"`（有标定只验放行＋未标定标记在位，禁以任务成功断言容量可行·设计 §四.2 total 缺位定谳）。
3. **宿主重启作废回落**：账本 pid=P、现读 PID Q≠P、free 注入 5,049 → 作废清键＋水位闸拒发 `unlock_ref="waterline"`、拒行带 `resident_stale`；反臂 free 注入 ≥ 地板 → 放行。
4. **无账本 fail-closed**：`_HOT` 空、free < 地板 → 拒（现状行制不变）；free 读数 `{}` → 拒 `free reading missing`。
5. **写点下界**：`_submit` 拒发（raise）→ 账本零写入；`_wait` 成功 → 账本整表替换为当发图身份集＋现读 PID；写时 PID 读数 None → 不写。
6. **既有册零红＋夹具签名随动（必补 4 写死形制·现读夹具后定案）**：`tests/selftest_pre_submit_calibration.py` 全格复跑（G1 八挂点计数恒 8、G5 臂 (i) vram reject 入口行为零改断言保留）；`tests/selftest_comfy_split_parity.py` 复跑。
   - **现读定谳（审计轮复核属实）**：G5（:266–286）全走 `_cal()`（:167–178）→ `cg._pre_submit_calibrate(seg, URL, GRAPH)`（:174），**不直调** `_calibrate_vram_or_reject`；随动面不在「直调夹具传参」，而在 `_Inject` 注入面与 `_HOT` 空态隔离，写死如下：
     - **签名变更前后形制**：`_calibrate_vram_or_reject(seg)` → `_calibrate_vram_or_reject(seg, host_url, graph)`；唯一生产调用点 :1806 随改传 `host_url, graph`。G5 不直调该函数，**无直调夹具需补参**（禁施工时凭审计 §六-4 初拟的「直调夹具传 `host_url, graph`」口头补——现读无此调用点）。
     - **夹具随动三件**（施工席须在 `_Inject` :92–156 做）：①新增注入点 `cg.safety_lines._pid_listening_on`（现行夹具零注入·`__enter__` 保存/恢复＋`__exit__` 还原形制沿 `avail_phys_gb` 先例），默认桩返固定 PID（如 `4242`）使指纹比对可控；②新增注入点 `cg._gpu_total_mib_by_uuid`（新函数·形制沿 `_gpu_free_mib_by_uuid` 注入先例）——G5 臂 (i)/(ii) 无账本臂不消费 total，注入默认返 `GPU_OK` 对应 total 即可；③**`_HOT` 空态隔离**：`_Inject.__enter__` 保存并清空 `cg._HOT`、 `__exit__` 还原（防施工席本地残留账本条目污染 G5 无账本臂判定）——G5 现有期望（free < 地板 → `unlock_ref="waterline"` 拒、`gpu={}` → `free reading missing`、臂 (i) `free_calls` 空）**在 `_HOT` 空态下逐字保留**，禁改期望；`_cal()` 的 `URL`/`GRAPH` 常量（:87–89）不变。
     - **桩返回值**：`_pid_listening_on` 桩返固定 int；`_gpu_total_mib_by_uuid` 桩返 `{uuid: int}`；`_HOT` 隔离后 `_hot_lookup` 返无账本 → G5 走现状判定式。
     - **期望断言增减**：G5 断言零增零减（无账本臂行为与现行逐字一致）；若施工后 G5 臂 (i) `free_calls` 非空或水位拒行消失，判红停手上报（驻留分支误命中空账本）。
   - 施工席遇行号漂移/调用点不闭集（`_calibrate_vram_or_reject` 调用点 ≠ 1）停手上报，禁现场裁量（设计 §八）。

### ③-2 禁动面对拍

`git diff` 对拍禁动面清单（`_calibrate_vram_or_reject` 判定式本体 :1770–1782 逐字零改、`_pre_submit_calibrate` 四步序零改、RAM 腿三函数零改、`_free`/`_submit`/`_wait` 零改、`safety_lines.py` 零改、yaml 零改）。

### ③-3 真机三格（施工后由 QA/真机席执行·架构席不自验·禁以桩测替代·`/free` 调用次数度量一律以网关侧计数/归因打印为准、宿主日志仅作自卸独立证据）

1. **同权重二次提交放行**：1101 驻留 music3（宿主日志末次装载 MiniMaxMusic3 族形制）后，再提交同权重 music3 分段任务 → 准入放行行 `hit:"same"` 在位、任务成功、零停宿主；**网关侧 `/free` 调用计数分情形判定**：avail ≥ PAD 且未触发回收 → 网关侧 `_free` 计数必须为 0（以网关归因打印/`_free` 调用计数为准·**禁以宿主日志 `models unloaded.` 行数度量**——dynamic VRAM 旗标跳过卸载时 RAM 释放不打印该行）；RAM < PAD 触发既有回收 → RAM 语境 `_free` 合法，但 VRAM 判定仍旁路（放行行 `hit:"same"` 证明）。
2. **异权重宿主自卸成立**：驻留 music3 后提交异权重任务 → 准入放行 `hit:"different"`、任务成功、宿主日志装载段出现 `models unloaded. N>0` 行（宿主自卸的独立证据——证明网关未代劳；该行只证宿主自卸、不反推网关侧 `/free` 调用次数）——无 N>0 行且任务成功＝自卸未被证实、验收不通过。
3. **拒发归因含账本读数**：异权重塞不下构造（或停宿主重拉后首发回落水位闸）→ 拒行含 `resident_names`/`resident_stale` 读数。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度阶段：**本票无灰度开关**（判定式本体零改＋命中放行只在账本有指纹可信条目时成立·无账本即现状行为·天然 fail-closed 退路）。
- 上线判据：§③-1 六格全绿＋§③-2 禁动面对拍零红 → 可入链；§③-3 真机三格全绿 → 验收签。
- 回滚判据：任何 §③-1 格红、或真机格 1 出现命中放行后宿主任务失败（账本假命中）→ 回滚本票 commit、回落现状水位闸（账本扩腿与判定分支同票同 commit、回滚即整体退场，禁只回滚一半）。

## ⑤ 回执与收口

- 施工席回流件落 `.collab/returns/engineer/`（形制沿既有 RTN 册）；QA 独立验收签落 `.collab/audits/`（架构席不自审）。
- 回执收口并笔：回执收口并笔。放行登记落位：票面尾段 append。

## 修订记录

- **2026-12-25 验收必补订正（验收报告出处：`.collab/audit/VERIFY-RESIDENT-ADMISSION-20261225.md` §三·带条件通过必补 1 枚）**：total 读数缺位归因定谳并入 `unmeasured`——`_gpu_total_mib_by_uuid()` 返 `{}`（`total_mib is None`）时异权重放行行落 `capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`＋`total_mib: None`（未做容量断言·账本下界不写），禁落 `capacity:"measured"`；落点 §② 写域 6（`capacity` 分流）、§②-2 格二 total 缺位段、§③-1 格 2 total 缺位反臂。施工修法：有标定分支 `total_mib is None` 时按 `unmeasured` 落行，`_gpu_total_mib_by_uuid` docstring 与实现一致；新增 total 缺位自测格。定谳口径：归因闭集按容量证据有无分流——任一读数（footprint / total）缺位即无容量证据归 `unmeasured`，两读数俱全才归 `measured`。
- **2026-12-25 审计必补修订（审计报告出处：`.collab/audit/AUDIT-RESIDENT-ADMISSION-20261225.md` §六·带条件通过闭合）**：
  - 必补 1（`/free` 语境区分＋验收口径改网关侧计数）：票头/①-3/§②-2/§③-1 格 1/2/§③-3 格 1 措辞同步限定显存语境（驻留分支禁发）；`/free` 断言改网关侧 `_free` 调用计数（`_Inject.free_calls`）分情形判定（avail ≥ PAD → 计数 0；RAM < PAD → RAM 段一发合法、VRAM 仍旁路）；禁以宿主日志 `models unloaded.` 行数反推 `/free` 调用次数。
  - 必补 2（异权重无标定放行风险边界）：§②-2/§②-6/§②-3/§③-1 格 2 无标定臂定名 `capacity:"unmeasured"`＋`unlock_ref="resident_capacity_uncalibrated"`、只验放行＋未标定标记、禁以任务成功断言容量可行。
  - 必补 3（无账本保留水位闸理由）：§②-2 格三补定性（驻留身份未知时的保守预筛、非重复回收腿·设计 §四.3）。
  - 必补 4（G5 夹具签名随动）：§③-1 格 6 写死现读形制——G5 经 `_cal()`→`_pre_submit_calibrate` 不直调 `_calibrate_vram_or_reject`（无直调夹具补参）；随动三件＝`_Inject` 新增 `safety_lines._pid_listening_on` 与 `_gpu_total_mib_by_uuid` 注入点＋`_HOT` 空态隔离；G5 期望断言零增零减。
  - 建议补（3 枚次要措辞订正）：票头 `unlock_ref` 新增两枚措辞订正为 `resident_capacity`＋`resident_capacity_uncalibrated`、字段 `resident_stale`/`resident_names`/`capacity` 另列；设计 §一.1/§一.2/§一.5 措辞订正同步（见设计修订记录）。

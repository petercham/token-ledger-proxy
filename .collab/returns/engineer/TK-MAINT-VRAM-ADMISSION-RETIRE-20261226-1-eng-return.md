# 完工回流件：TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 VRAM 准入拒发腿退役

- 回流席：工程师席 `vram-retire-eng`
- 回流类型：**完成**（施工＋自验全绿；真机 A-5 补证、8080 换件、入链另派）
- 工作区：`C:/Work/Projects/token-ledger-proxy`，施工前 HEAD `fa7227b`
- 依据：施工票 `.collab/tickets/TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1-vram-admission-retire.md`（md5 `9bc6d4740bb240d6bf8a712961c580a0`）、设计件 `.collab/architect/设计-VRAM准入拒发腿退役-20261226.md`（md5 `72072cc63d94e28711f0593d4405efb4`）、复审 `.collab/audits/QA复审-VRAM准入拒发腿退役-必补闭合-20261226.md`
- 纪律执行：未重启/杀任何进程、未提交真实请求、未 git commit/push（入链另派）；只改票 §② 写域五件。

## 一、改动文件清单（逐文件行数变化）

| 文件 | 旧行数 | 新行数 | 变化 |
|---|---|---|---|
| `gateway/plugins/comfy_split/split_gateway.py` | 8274 | 8109 | −165 |
| `gateway/plugins/comfy_split/safety_lines.py` | 369 | 365 | −4 |
| `gateway/plugins/comfy_split/gateway_safety_lines.yaml` | 187 | 178 | −9 |
| `tests/selftest_resident_admission.py` | 433 | 523 | +90 |
| `tests/selftest_pre_submit_calibration.py` | 514 | 546 | +32 |
| `tests/selftest_comfy_split_parity.py` | 1203 | 1240 | +37（钉滚更注释＋钉值） |

注：`git status` 脏面共 124 行（含 12 个已跟踪修改文件），其中本票写域 6 件；其余 6 件已跟踪修改（`.gitignore`、`gateway/ledger_watchdog.py`、`env.py`、`plugin_declaration.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_watchdog.py`）与未跟踪 `.collab/` 证据/设计件为施工前既有脏面，本席未触碰（已 stash 隔离验证，见 §四）。

## 二、每面施工完成情况

### 1. 显存腿退役：`_calibrate_vram_or_reject` → `_resident_observe`
- 新函数（原 :1805-1919 整段改形）：只读 `_hot_lookup`＋`_weights_extract`，三行形制逐字沿设计 §三.2——同权重 `hit:"same"`（`names: want`）、异权重 `hit:"different"`（`resident_names` 在位，无 `footprint_mib`/`total_mib`/`capacity`/`unlock_ref`）、无账本/作废 `hit:"none"`（作废带 `resident_stale`，无账本不带）；控制台归因行 `[gateway] resident admission admitted seg=%s hit=%s host=%s names=%s`。函数体无 `raise`、不读 free/total、不调 `_admission_reject`/`_gpu_*`/`_d_floor_mib`/`_gauges_footprint_for`。判定条件 `entry is not None and want and entry.get("names")`（空 names 集归 `hit:"none"`，与 RAM 分流分支判定同形）。
- 唯一调用点 `_pre_submit_calibrate` 随改新名（`_resident_observe(seg, host_url, graph)`，行尾注释顺手勘正）。

### 2. RAM 腿同权重感知（三支分流，设计 §2.1b）
- `_pre_submit_calibrate` 首判不足后先 `_hot_lookup(host_url)`＋`_weights_extract(graph)` 比集：同权重 → `[gateway] ram admission recheck … hit=same … free=skipped`，零 `_free`、零睡眠、直接复检；异权重 → `_ram_reclaim_consume(host_url)` 后落 `hit=different … free=consumed`，不睡；无账本/作废/任一空集 → 现行 `_free`＋睡 `_PRE_SUBMIT_RECHECK_S`＋落 `hit=none … free=flag-only`，形制逐字零改。复检块（含 `avail2 is None` fail closed、判定式、诚实拒发）共用零改；footprint 减项对三支逐字零改（同权重不豁免）。
- 新增 `_ram_reclaim_consume(host_url)`（独立于 `_ab_pre_b_reclaim` 本体零改）：`_free`＋`_submit(host_url, _AB_PRE_B_RECLAIM_GRAPH, _submit_cid(None, host_url))`＋`_wait(timeout=120)`；异常吞并落 `[gateway] ram reclaim consume failed @%s: %s` 永不 raise；成功删 `ab-pre-b-reclaim_00001_.latent`（best-effort）。
- docstring 勘正：`_pre_submit_calibrate` ②③ 步（显存腿 `d_floor_mib` fail closed 句退役）、复检注释「显存腿首检在岗」勘正。

### 3. 门行水位半摘除＋`_WANT_CACHE` 改 6 元组（审计 B-1 乙案）
- `_tier_door_lines`：删除 `gpu_wanted`/`free` 读数与 `if gpu:` 水位判定块（含 `_admission_reject` 与 `decisions` 追加）；保留门行生成与 null-vport/comfy_port 跳过律；`ledger`/`decisions`/`role` 参数保留作调用形兼容（`_want_door_lines` 仍传 `ledger=False, decisions=[]`），不产生副作用。docstring 随动勘正。
- `_want_admission_ledger` 函数整摘；`_WANT_CACHE` 改 6 元组（定义注释随改）；fallback 写点（原 :6768-6769）与正常写点（原 :6792）删第 7 元素；正常路径删 `decisions = []` 与 `base = _want_admission_ledger(...)` 调用。want 段头注释（水位半过滤描述、账本去重段）与 `_want_door_lines` docstring 随动勘正；`_samecard_gate_note`/头注两处历史提及 `_want_admission_ledger` 的注释一并勘正为 flip-only 族泛称（代码域零命中验收面）。

### 4. 五函数摘除＋前段注释块
- `_gpu_free_mib_by_uuid`、 `_gpu_total_mib_by_uuid`、 `_d_floor_mib`、 `_admission_reject`、 `_resident_note` 整摘；前段注释块（blade 4-C S1 e 水位规则）勘正为退役口径；`_TIER_EVENTS` 锁注释勘正（水位账提及删除）；`_admission_ledger_write` 保留零逻辑改（docstring 水位面句勘正）。

### 5. docstring/头注勘正（零行为触）
- `_HOT` 头注（观测面＋RAM 分流口径）；`_hot_lookup` docstring（作废回落 free-waterline 句 → 无账本口径）；`_ram_admission_or_reject` docstring（GR-2 双账句 → 退役口径）。

### 6. `safety_lines.py`
- 摘除 `d_floor_mib()`（原 :160-163）；头注 :30 水位行制句勘正为退役口径。`STATUS_ENUM`/`TOP_KEYS`/`_ANCHORED_SECTIONS` 零改。

### 7. `gateway_safety_lines.yaml`
- 摘除 `vram_lines.d_floor_mib` 条目（原 :109-116 整条，非降格）；`vram_lines` 段余四条（danger_waterline/v768/f2/f4）字节零改。头注 :8-9 豁免枚注释删 `d_floor_mib` 句（保留 `v768_activation_safe_mib` 豁免句，闭集两枚→一枚）。

### 8. 自测订正
- `tests/selftest_resident_admission.py` 重定向为十格：夹具去 GPU 读数注入（`_gpu_free`/`_gpu_total` 注入点不存在），加 `_submit`/`_wait`/睡眠计数与 `_yield_reclaim` 桩隔离（拒发让路 `_free` 与准入分流计数分账）；格 1 反臂订正（同权重 RAM 吃紧 `_free` 零发、直复检放行）；格 2 改异权重放行（无 capacity/footprint/total/unlock_ref 键、超量亦放行）；格 3 作废放行 `hit:"none"` 带 `resident_stale`；格 4 无账本放行；格 6 静态钉新写（`_resident_observe` 函数体禁命中、调用恰一处、八挂点恒 8、退役符号定义零命中、`_ram_reclaim_consume` 含消费图＋`_wait` 无 raise、生产 `gateway/*.py` `c[6]`/`_want_admission_ledger` 零命中）；新增格 8（同权重 RAM 吃紧不 `/free`＋复检仍不足诚实拒发减项不豁免）、格 9（异权重 `/free`＋消费腿复检＋消费失败双反臂）、格 10（无账本现行旗标形制＋睡眠计数）。
- `tests/selftest_pre_submit_calibration.py`：夹具去 `gpu`/`gpu_total` 注入、`hot`/`wait_exc` 分流注入；G1 行数随观测行重算（RAM 行 6＋resident 行 6）；G5 改新口径（放行＋resident/RAM 行在位）＋同权重/异权重分流格＋消费失败反臂。
- `tests/selftest_comfy_split_parity.py`：三钉现值现算滚更（`split_gateway.py` `1ad61b39…→7296f312…`（LF 归一态，raw `6b1b22a8…` 随注）、`safety_lines.py` `4baacc6a…→30e2008b…`、`gateway_safety_lines.yaml` `a5ea4a34…→30caecae…`），注释登记本票号。

## 三、施工后自验（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`，系统 Python 无 aiohttp）

| 册 | 结果 |
|---|---|
| `tests/selftest_resident_admission.py` | **30 passed, 0 failed** |
| `tests/selftest_pre_submit_calibration.py` | **51 passed, 0 failed** |
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed** |
| `tests/selftest_termdom_rename.py`（复跑零红、禁滚钉） | **233 passed, 0 failed** |
| `tests/selftest_bridgecid_gateface.py` | **12 passed, 0 failed** |
| `tests/selftest_scalar_return.py` | **30 green, 0 red**（4 gated） |
| `tests/selftest_hfree_vurl.py` | **17 passed, 0 failed** |

## 四、守卫册两红的基线核实（非本票引入）

`tests/selftest_media_profile.py`（A4a、A5b 两红）与 `tests/selftest_te_sm_adapt_v2.py`（退出码 1）跑红。经 `git stash push` 本票三件（`split_gateway.py`/`safety_lines.py`/`gateway_safety_lines.yaml`）后在 HEAD 基线复跑：media_profile 同样 28 green/2 red；te_sm_adapt_v2 退出码同样 1（安全删除确认弹窗中断于 fixture 清理阶段，与本票改动无关）——两册红均为施工前既有基线状态，与本票写域无关；`stash pop` 后本票三册（30/51/78）复跑确认无损。

## 五、grep 零命中证据

- `grep -rnE '_calibrate_vram_or_reject|_gpu_free_mib_by_uuid|_gpu_total_mib_by_uuid|_d_floor_mib|_admission_reject|_resident_note|_want_admission_ledger|c\[6\]' gateway/ --include='*.py'` → **0 命中**。
- `gateway_safety_lines.yaml` 中 `d_floor_mib` → **0 命中**；`safety_lines.py` 仅剩头注勘正句提及（「`d_floor_mib` 面值与读点整条摘除」），`split_gateway.py` 0 命中。
- 残留提及面：`tests/` 自测册内静态钉/头注提及退役符号（钉文需要）与 `.scratch/` 历史证据副本——均非代码域。
- `_resident_observe` 保留：定义 1 处、调用 1 处；`_pre_submit_calibrate(` 挂点计数恒 **8**。

## 六、禁动面对拍

`git diff` 逐函数体比对（HEAD vs 施工后）：`_calibrate_ram_ok`、`_calibrate_ram_ledger`、`_calibrate_reject`、`_pad_gb`、`_free`、`_ab_pre_b_reclaim`、`_submit`、`_wait`、`_hot_register`、`_hot_clear_by_url`、`_gauges_footprint_for`、`_weight_gauge_register`、`_weight_admission_or_reject`、`_samecard_gate_conflict`、`_lane_worker`、`_gap_shrink_reclaim` → **字节恒等**。`_hot_lookup`、`_ram_admission_or_reject`、`_admission_ledger_write` 三函数差异仅在票 §②-1.5 明文授权的 docstring 勘正行内，逻辑行零变。yaml diff 仅头注豁免枚句与 `d_floor_mib` 条目两处。

## 七、未做（另派）

- 8080 单杀换件、真机 A-5 补证（§③-4，含 free < 16384 MiB 条件窗）、git 入链提交。
- 守卫册 `tests/ram_safety_lines_guard_selftest.py` 不在册（设计 §六开放项），本票未新建。

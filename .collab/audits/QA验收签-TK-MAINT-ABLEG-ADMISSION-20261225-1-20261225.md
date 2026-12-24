# QA 独立验收签：TK-MAINT-ABLEG-ADMISSION-20261225-1（AB 两腿准入时序）

- 验收席：独立验收席 `ableg-admission-verify`（未参与本票施工）
- 验收日期：2026-12-25
- 仓库 HEAD（现读）：`aa9edc7`（`git rev-parse --short HEAD` 实测）
- 工作区状态（现读）：`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_pre_submit_calibration.py`、`tests/selftest_bridgecid_gateface.py`、`tests/selftest_termdom_rename.py` 四文件未提交 diff 为本票载荷；`gateway/plugins/comfy_split/plugin_declaration.json` 169 行未提交改动为既存 plugcard 系在途件、非本票所写，本验收不予判定。验收只读 + 独立复跑，除本签外未改任何文件，未 commit，现网进程 1101/2001/3001/8080 零杀零启零重启，未启动任何生成任务。
- 验收对象：票 `.collab/tickets/TK-MAINT-ABLEG-ADMISSION-20261225-1-ab-leg-admission-sequence.md`（§③ 为判据权威源）、设计 `.collab/architect/设计-AB两腿准入时序-20261225.md`、审计 `.collab/audits/QA审计-TK-MAINT-ABLEG-ADMISSION-20261225-1-20261225.md`（带条件通过 中 3 / 低 2）、回流件 `.collab/returns/engineer/RTN-TK-MAINT-ABLEG-ADMISSION-20261225-1-v1.md`（7,860 字节·与现读一致）。

## 结论：带条件通过

§③-1 / §③-2 / §③-3 / §③-5 逐项通过，审计五项（中 3 / 低 2）逐项闭合；§③-4 真机重验按派单本轮不执行、具名挂账候测试席（前置：8080 重启装载新代码 + GPU1 空闲 free ≥ 16,384 MiB）。机械绿不替代真机证据——本签不以三册全绿凑 §③-4 判绿。

## 逐项判定

### §③-1 G5 格滚更 — 通过

- 独立复跑 `tests/selftest_pre_submit_calibration.py`（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）：`RESULT: 50 passed, 0 failed`，EXIT 0。
- 臂 (i)：`G5 (i) vram reject: no /free action in calibrate entry`（现读 :285）在场，`_cal` 入口直调显存拒发（gpu free < d_floor）`free_calls` 为空，断言语义与基线原意一致（仅改名）。
- 臂 (ii)：`g5_ab_reclaim()` 六断言全绿（G5(ii)-1..6），夹具桩 `_wait`/`_ab_leg_b`/`_ab_save_face`/`_aux_pick` 等自建，消费 `_wait` 以 `timeout == 120` 识别消费腿、A 腿默认超时不误伤。
- G1 static 八挂点：`len(calls) == 8` 断言在册（:200），g1() 全绿。

### §③-2 A 段收口 → B 段准入间 `/free` 调用存在性 — 通过

- 落点现读：`run_generic_ab` 中 `_ab_pre_b_reclaim(dit_url, lane)` 在 A 段 `finally` 的 `_seg_release(apid)`（:2417）之后、搬运段 `if bridge == "img":`（:2419）之前（:2418）——恰在 A 段 `_wait`（:2407）返回后、搬运段之前。
- 消费图 `_AB_PRE_B_RECLAIM_GRAPH`（:2190-2196）与 `.scratch/TK-MAINT-HFREE-VURL-20261224-1/533v3-requests.json` 图体逐字一致（`EmptyLatentImage` 64×64 `batch_size: 1` → `SaveLatent` `samples: ["1", 0]`），仅 `filename_prefix` 由 `latents/hfree-evidence-533v3/` 换为 `latents/ab-pre-b-reclaim/`。
- 步骤序现读：`_free(dit_url)` → `_submit(dit_url, _AB_PRE_B_RECLAIM_GRAPH, _submit_cid((lane or {}).get("host"), dit_url))`（`front` 默认 `False`）→ `_wait(dit_url, reclaim_pid, timeout=120)` → 成功后 best-effort 删 `COMFY_OUT/latents/ab-pre-b-reclaim_00001_.latent`（`os.remove` 异常吞并、禁扫盘）。
- 不变量：函数内未触 `job.legs`/`_seg_register`/gauge 两读/`job.phase`（全函数 33 行现读确认）；失败（`_submit`/`_wait`/`_submit_cid` 双缺位 raise）`try/except Exception` 吞并＋`print("[gateway] ab pre-B reclaim consume failed @%s: %s")` 具名归因＋`return`，不 raise。
- G5(ii)-1..4 直证：`/free` 恰一发目标 `dit_url`、消费 `_submit` 恰一发图体逐字＋`front` 为 `False`、序 A→`/free`→消费→B、消费腿不入 `job.legs`（仅 `[("A", URL)]`）与 `_seg_register`；G5(ii)-5 直证消费 `_wait` 失败吞并、`_ab_leg_b` 照常进入。

### §③-3 零 diff 钉 — 通过

- `git diff aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py`：仅两 hunk（`@@ -2181,6 +2181,56` 新增常量＋函数、`@@ -2365,6 +2415,7` 一处调用行），新增 51 行、删除行数 0（增行含 diff 头计数 52）。
- `grep -E "^@@.*(run_generic_tsplit|_run_h3_three_leg|run_passthrough)"` → 零命中（exit 1）；函数体零触核实：`_pre_submit_calibrate`（:1785）、`_submit`（:1854）、`_wait`（:1979）、`_free`（:2004）、`_ab_leg_b`（:2234，现读行号为施工后位移）定义行均在 diff 外，新增行中仅对上述函数的调用/引用，无本体改动。
- `split_rules.py`、yaml、docs 零 diff（`git diff --name-only` 对三域空输出）；工作区四文件 diff 与回流件载荷清单一致。

### §③-5 炸穿律边界 — 通过

- 消费失败臂 G5(ii)-5：不 raise、`run_passthrough` 计数零增（`passthru == 0`）、`_ab_leg_b` 照常进入；归因行实测出现在复跑输出。
- 显存仍不足时 B 段 `_pre_submit_calibrate` 照常落 `unlock_ref="waterline"` 拒行：G5 入口直调臂（`G5 vram free < d_floor -> waterline reject row`）全绿，校准入口本体零改已由 §③-3 钉死。

### §③-4 真机重验（改线模板 `seconds=["13",1]` 下 music3 分段实跑 (a)–(d)）— 挂账（不通过本轮执行）

本轮不执行（须 8080 重启装载新代码 + GPU1 空闲前置）。现读 GPU1 free 5,049 MiB < 地板 16,384 MiB（`nvidia-smi` 实测，与派单一致），前置不成立。**具名挂账候测试席**：前置条件＝网关 8080 重启装载含本票施工的基线 + GPU1 free ≥ 16,384 MiB 且无作业在飞；判据＝(a) 配方判 scalar_return＋T 腿注入 `912<n>` 探针、读回 scalar；(b) D 腿 history 图节点 15 `seconds` 改写为探针值（≠ 120.0）；(c) flac 文件名＋ffprobe 时长 ≈ scalar 换算（容差 2s）；(d) 无 ShapeHardFail／无 passthrough 折叠／无两腿重跑；台账无 `role:"B"` waterline 拒行、metering `legs` 含全腿（AB 兜底情形以 `[["A",1101],["B",…]]` 为回收腿生效直证，tsplit 主路 (a)–(d) 不构成本票生效证据——审计低 2 分情形口径）。取证件落 `.scratch/TK-MAINT-ABLEG-ADMISSION-20261225-1/`。挂账不关闭本签结论；测试席取证后须另行验收签收口。

## 审计五项闭合逐项核验

| 审计项 | 核验结果 | 依据 |
|---|---|---|
| 中 1 bridgecid G-B1 臂① cap A→消费→B | 通过 | diff 现读：`len(cap)==3` 断言＋消费 cid 同值、`front` 默认 `False`、目标 `dit_url`、rows 补 `ab-reclaim` 行；独立复跑 G-B1-arm1 PASS，全册 `RESULT: 12 passed, 0 failed`。 |
| 中 2 termdom 桩消费腿显式分支 | 通过 | 两桩族（`_cc_install_stubs` / `_rl_install_stubs`）均按 `SaveLatent` 前缀 `latents/ab-pre-b-reclaim/` 显式分支记 `#sub-RECLAIM`、返回 `pid-RECLAIM-<cid>`、不写 `seen["graphs"]`；`_wait` 通用成功臂（`pid.split("-")[1]=="RECLAIM"` 非 `"A"`/`"D"`）；原段解析断言零改（diff 仅新增分支与补桩行，无原断言行删除）。独立复跑全册 `RESULT: 233 passed, 0 failed`。 |
| 中 3 counter 漂移漏删声明 | 通过 | `_ab_pre_b_reclaim` docstring 声明「counter 漂移时漏删属可接受噪音、不加扫盘补偿」，清理仍只删 `_00001_.latent`，禁扫盘律未变。 |
| 低 1 `_submit_cid` 双缺位 raise → 失败处置臂声明 | 通过 | docstring 与 `except` 分支注释均声明双缺位 raise 落入失败处置臂（具名归因、不 raise、消费腿整体跳过、照常进 B 段）。 |
| 低 2 §③-4 分情形声明 | 通过 | 回流件 ③ 低 2 段落分情形声明在册（AB 兜底直证 / tsplit 主路不构成生效证据）；本签 §③-4 挂账段沿同一口径登记。 |

## 基线崩点处置核验（施工席通报：两册 `_install_stubs` 补桩 `_pre_submit_calibrate`＋`_free` 静默放行）

属实且不削弱判据：

- `bridgecid`：`_install_stubs` 补桩 `_pre_submit_calibrate = _noop`，断言面为 cid 捕获（G-B1 八提交点 cid 恒等），与准入行为正交；`_free` 本册原已是 `_noop`。G-B1-arm1 新增断言在补桩下仍实跑 `run_generic_ab` 全链（A 提交→回收腿→B 提交）。
- `termdom`：`_cc_install_stubs` / `_rl_install_stubs` 补桩 `_pre_submit_calibrate` 与 `_free` 为静默放行 lambda，原假 `_submit`/`_wait` 计数与段解析断言零改（diff 无原断言行删除）。
- 背景成立：现读 GPU1 free 5,049 MiB < 地板 16,384 MiB，补桩前两册真读显存必拒发/崩——补桩消除的是现网显存依赖，判据面（cid 捕获、段解析、图体对拍）未被放行化。`pre_submit_calibration` 册校准判据本身以 `_Inject` 注入 gpu free 读数，零真读，G5 臂 (i) 零 `/free` 断言不受影响。

## 独立复跑读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

| 册 | 读数 | EXIT |
|---|---|---|
| `tests/selftest_pre_submit_calibration.py` | `RESULT: 50 passed, 0 failed` | 0 |
| `tests/selftest_bridgecid_gateface.py` | `RESULT: 12 passed, 0 failed` | 0 |
| `tests/selftest_termdom_rename.py` | `RESULT: 233 passed, 0 failed` | 0 |

## 验收签落位

本签落 `.collab/audits/QA验收签-TK-MAINT-ABLEG-ADMISSION-20261225-1-20261225.md`。本票待主理人排程入链；入链前 §③-4 真机挂账仍在册，禁以本签机械绿替代真机判据宣告完成。

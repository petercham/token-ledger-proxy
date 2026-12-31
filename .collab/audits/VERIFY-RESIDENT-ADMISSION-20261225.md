# 独立验收报告：TK-MAINT-RESIDENT-ADMISSION-20261225-1 驻留感知准入

- 验收席：residency-admission-verify（只读验收·未改任何代码/设计/票文件、未发请求、未重启进程、未 commit/push·唯一写出本报告一件）
- 验收基线：HEAD `1db63ed`；工作树未提交改动 5 改（`split_gateway.py` / `plugin_declaration.json` / `tests/selftest_comfy_split_parity.py` / `tests/selftest_pre_submit_calibration.py` / `tests/selftest_termdom_rename.py`）+ 1 新（`tests/selftest_resident_admission.py`）
- 复跑环境：`C:/Work/ComfyUI-cu130/python/python.exe`（Python 3.13.11·aiohttp 3.13.3 / yaml 在岗）
- 必读已全文现读：票（21,013 字节）、设计（38,748 字节·208 行）、审计复核（10,532 字节·必补 1–4 PASS 口径）
- **结论：带条件通过**——施工主体逐格 PASS（diff 零触边界、八挂点、判定式本体、六册复跑绿数）；必补 1 枚（total 读数缺位归因定谳·架构席订正设计 §四.2/§四.4 或给出不并入定谳理由）；parity P1 声明件红与派单"基线已红"前提不符，已纠正归因（工作树格式化引入·非本票写域·语义等价·见 §四）。

---

## 一、逐格验收（PASS/FAIL）

### 1. 零触边界——PASS

- `git diff --name-only` 仅 5 文件；`safety_lines.py` / `split_rules.py` / `split_graphs.py` / `cond_split.py` / `gateway_safety_lines.yaml` diff 0 行。
- 函数体 HEAD 对拍（byte-identical）：`_free`、`_submit`、`_wait`、`_calibrate_ram_ok`、`_calibrate_reject`、`_calibrate_ram_ledger`、`_weight_gauge_register`、`_ab_pre_b_reclaim` 全逐字零改。
- `_pre_submit_calibrate` 四步序：除唯一调用点 `_calibrate_vram_or_reject(seg)` → `(seg, host_url, graph)` 补参外其余 47 行逐字零改。
- `_calibrate_vram_or_reject` 判定式本体：HEAD 20 行中除签名行、docstring 扩段、两处 `_admission_reject` 调用补 `extra` 可选合并外，`free = _gpu_free_mib_by_uuid()` / `min(free.items(), …)` / `if fmib < _d_floor_mib():` / `free reading missing` 拒行逐字在位；驻留分支全部落在函数前段（:1817 起）。
- `_admission_reject` 加 `extra=None` 可选参数：`rec.update(extra)` 仅合并调用方传入的 `{"resident_stale": …}`，不含 `verdict`/`unlock_ref`/`d_floor_mib` 等既有键——既有拒发行形制未改变。属实。

### 2. 账本扩腿与八挂点——PASS

- `_hot_register(host_url, dg, internal)`：全函数 `try/except` 吞并＋具名归因行；写时 `_port_of` 缺位不写、`_pid_listening_on` 返 `None` 不写（缺指纹不建账）；身份提取走 `_weights_extract` 单源、`internal` 身份排除；整表替换。逐字属实。
- 八挂点补挂全覆盖（grep 实证 8 处调用 + 1 定义）：A（`dit_url`，`(b_path,)`）、B（`aux_url, bg, ()`）、T tsplit（`aux_url, tg, ()`）、D tsplit（`dit_url`，`(b_path,)`）、T h3（`aux_url, tg, ()`）、D h3（`dit_url`，`(empty_cache, av_cache, emb_name)`）、V h3（`aux_url, vg, ()`）、full（`D_URL, job.graph, ()`）。`internal` 排除集逐点沿用现成口径，补挂点传 `()`（桥件名经 `_internal_artifact_name` 机械排除）。全部位于 `_wait` 成功返回之后、`_weight_gauge_register` 并排。
- `_hot_clear_by_url` 改按 `upstream` 直清 `_HOT`（`_port_of` 缺位门）；`h_free` 全清循环零改；lane 退役/换绑三处（`_lane_worker` 死 lane、worker 退役、worker 换绑）清键改按 lane `url`。diff 属实。
- 观察项（非阻断）：键实际以原始 `host_url` 字符串存储（读写/清键同形制），`_port_of` 仅作缺位门、未归一存储——设计 §三.2 写死 `_port_of` 归一为键。现行写/读/清键路径 host_url 均取自同源变量（`dit_url`/`aux_url`/`D_URL`/透传 `upstream`），自测命中全绿，无实测断链；但同端口异形 URL 写入将断链。建议架构席确认：接受同源字符串键并订正设计，或补归一后滚钉。见 §五观察 1。

### 3. `_hot_lookup` 指纹作废——PASS

- 返 `(entry, resident_stale)` 二元组；条目非 dict → `(None, None)`；端口缺位 / PID 读数缺位 / PID 不等 → 清键作废，缺位返 `"pid_unreadable"`，不等返 `{"old_pid", "new_pid"}`；相等返 `(entry, None)`。无 TTL、无新鲜度推定。属实。

### 4. `_calibrate_vram_or_reject` 三格矩阵——PASS（total 缺位除外·见 §三）

- 同权重：`set(want) == set(have)` 且 `want` 非空 → 落 `leg:"resident", hit:"same"` 放行行并 return，零 free 判定、驻留分支不发 `_free`。
- 异权重：`_gauges_footprint_for` 有标定 → `footprint * 1024 > min(total.values())` 拒发 `unlock_ref="resident_capacity"`（拒行带 footprint/total/resident_names）；无标定 → 放行 `capacity:"unmeasured"`＋`unlock_ref="resident_capacity_uncalibrated"`，不回落 free 水位判。
- 无账本/作废：判定式本体逐字执行；作废拒行经 `extra` 合并 `resident_stale`；作废放行臂补写 resident 放行行带 `resident_stale`。
- `_gpu_total_mib_by_uuid()` 形制沿 `_gpu_free_mib_by_uuid`（`nvidia-smi --query-gpu=uuid,memory.total`，读失败返 `{}`），未另立探针族。

### 5. 验收口径复核——PASS

- `/free` 断言全部以网关侧 `_free` 调用计数（`_Inject.free_calls`）分情形：avail ≥ PAD → 0；RAM < PAD → RAM 段一发合法（`free_calls == [host_url]`）、VRAM 仍旁路。设计/票/新册三处一致。
- 新册六格覆盖：三格矩阵（格 1 同权重＋RAM 吃紧反臂、格 2 异权重放行＋塞不下拒发＋无标定反臂、格 3 PID 指纹作废回落）＋ PID 指纹作废清键断言 ＋ 无标定归因标记（`capacity`/`unlock_ref` 双钉）＋ 无账本 fail-closed ＋ 写点下界（PID None 不写）＋ 调用点唯一性静态直证。
- 旧矛盾措辞 grep：设计命中 2 行（§四.0-3、§四.2），均为"显存语境禁发"限定版；无无限定版「提交前禁发 /free」「任何 `_free` 调用＝施工红线」「零 `/free`」残留。票面同类零命中。

---

## 二、独立复跑绿数（Python 3.13.11·逐册 exit code 与 RESULT 行）

| 册 | 结果 | exit |
|---|---|---|
| `tests/selftest_resident_admission.py`（新·25 断言） | 25 passed, 0 failed | 0 |
| `tests/selftest_pre_submit_calibration.py`（50 断言） | 50 passed, 0 failed | 0 |
| `tests/selftest_termdom_rename.py`（233 断言） | 233 passed, 0 failed | 0 |
| `tests/selftest_bridgecid_gateface.py`（12 断言） | 12 passed, 0 failed | 0 |
| `tests/selftest_hfree_vurl.py`（17 断言） | 17 passed, 0 failed | 0 |
| `tests/selftest_comfy_split_parity.py` | 77 passed, **1 failed**（P1 `plugin_declaration.json`） | 0（册内恒返 0·绿数以 RESULT 行为准） |

- G5 断言零增零减复核：`git diff -U0` 对 `selftest_pre_submit_calibration.py` 的 `rec(`/断言行增减为空；`_Inject` 仅加 `gpu_total`/`pid_listening`/`hot` 注入点与 `_HOT` 空态隔离，桩默认值（PID 4242、GPU total 24564）未动既有期望。
- termdom 五哈希独立现算（复刻册内 `_body` 口径）：`_run_h3_three_leg` 115caac6 ✓、`_ab_leg_b` c33820e0 ✓、`run_generic_tsplit` 6ea8c730 ✓、cond-fork 区段 6dd4863b ✓、`_lane_worker` ff79ad89 ✓。
- parity `split_gateway.py` 钉独立现算：CRLF→LF 归一态 blob sha1 = `f81ea85c…` 命中钉值（raw 态 `a13dfc4a…` 随注双态并收）。

---

## 三、残余风险判定：total 读数缺位——必补 1 枚（带条件通过）

**实测复现**（内存注入、零发请求）：异权重命中、有标定 footprint 512 MiB、`_gpu_total_mib_by_uuid()` 返 `{}` → 准入**放行**，控制台行 `capacity=measured`，放行行带 `total_mib: None`。

**归因闭集核对**：设计 §四.2/§四.4 的 `unmeasured`/`resident_capacity_uncalibrated` 归因只覆盖 `footprint is None`（无标定）情形；`_gpu_total_mib_by_uuid()` 读数缺位（`{}`）未单列。施工 `_gpu_total_mib_by_uuid` docstring 自称"缺位按 unmeasured 处理"，但代码 `total_mib is None` 时落 `capacity:"measured"`——docstring 与代码自相矛盾，且放行行 `capacity:"measured"` 与 `total_mib: None` 并存，归因失真（宣称已测实际未测）。

**判定**：设计未单列、施工与设计均未覆盖该情形 → **带条件通过 + 必补 1 枚**：架构席订正设计 §四.2/§四.4，将 total 读数缺位并入 `unmeasured` 归因（放行行 `capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`），或给出不并入的定谳理由（含 `capacity:"measured"`＋`total_mib: None` 形制的保留理由）。**验收席不直接改设计/代码**；必补闭合后施工席按订正口径补修并滚钉、QA 复跑新册（建议补一枚 total 缺位反臂断言）。

---

## 四、parity P1 声明件红：派单前提纠正（非施工 FAIL）

派单称"P1 `blob pin plugin_declaration.json` 在 HEAD 基线已红"。**独立实测证伪**：HEAD 版 parity 册钉 `13d6202c…` == `git show HEAD:plugin_declaration.json` blob sha1 `13d6202c…`——HEAD 基线是绿的。工作树红的根因是 `plugin_declaration.json` 被格式化重排（`route_prefixes`/`sub_rows` 展开），blob 变 `bd74d33d…` 而钉未滚更；语义对比 `json.load(HEAD) == json.load(工作树)` 为 **True**，零语义变化。此改动不在本票写域（票 §② 写域仅 `split_gateway.py`＋`tests/`），归因属工作树卫生、非驻留准入施工引入。处置建议（主理人裁）：还原该文件格式化，或滚钉 `bd74d33d…` 入册。**不列本票必补**，但提交前须二选一闭合，否则 parity 册持续红。

---

## 五、观察项（非阻断）

1. **键未 `_port_of` 归一存储**（见 §一-2）：读写同源字符串依赖，形制偏离设计 §三.2 字面。建议架构席确认接受并订正设计，或施工补归一。
2. **空 names 写入**：`_hot_register` 对无权重图写 `names: []` 条目；读点 `want` 空走水位闸、`want` 非空走异权重分支（`resident_names: []`）。设计未明文禁空集写入；无实测危害，建议架构席确认口径。
3. **`_hot_lookup` 非 dict 条目**返 `(None, None)` 不作废清键；仅防御性路径（内存账本只由 `_hot_register` 写入），无实测危害。
4. **真机三格（票 §③-3）未在本验收执行**：同权重二次提交放行、异权重宿主自卸 `models unloaded. N>0`、拒发归因含账本读数——需 QA/真机席在停机窗口执行；本报告结论仅覆盖桩测六格＋diff 对拍。验收签（放行提交）须待真机三格与必补 1 枚闭合后另签。

---

## 六、结论

**带条件通过**：施工主体（账本扩腿、八挂点、指纹作废、三格矩阵、判定式本体零改、六册复跑绿数）逐格 PASS；必补 1 枚——total 读数缺位归因定谳（§三）。观察项 4 枚（§五）不阻断。parity P1 声明件红为工作树格式化引入、HEAD 基线绿（§四纠正），提交前须还原或滚钉。验收席未改设计/票/代码、未 commit/push、未替主理人放行提交。

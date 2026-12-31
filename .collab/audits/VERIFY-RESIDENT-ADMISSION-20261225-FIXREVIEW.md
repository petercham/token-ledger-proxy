# 复验报告：驻留感知准入 total 缺位必补最小修闭合复核

- 复验席：residency-admission-fix-verify（只读复验·未改任何代码/设计/票文件、未发请求、未重启进程、未 commit/push·唯一写出本报告一件；临时对拍物落 `.scratch/RESIDENT-FIXREVIEW/`，未进写域）
- 复验基线：HEAD `1db63ed`；工作树未提交改动 5 改（`split_gateway.py` / `plugin_declaration.json` / `tests/selftest_comfy_split_parity.py` / `tests/selftest_pre_submit_calibration.py` / `tests/selftest_termdom_rename.py`）+ 1 新（`tests/selftest_resident_admission.py`），与前次验收基线同构
- 复跑环境：`C:/Work/ComfyUI-cu130/python/python.exe`（Python 3.13.11）
- 必读已全文现读：订正后票（23,608 字节）、订正后设计（42,323 字节）、前次验收（11,215 字节）；现读代码 `split_gateway.py` 标定分支 :1828–1893 与 `_gpu_total_mib_by_uuid` :6133–6157、`tests/selftest_resident_admission.py` G2 全段 :223–281
- **结论：通过（可提交）**——必补 1 枚（total 读数缺位归因）逐格闭合；两钉现算值报告 §四，提交席按 §四滚更 parity 钉（`split_gateway.py` LF 归一钉 + `plugin_declaration.json` 钉或还原该文件格式化）后入链。复验席不替主理人放行提交。

---

## 一、独立复算 diff（旧钉 blob 与现文件对拍）——PASS

- 旧钉归属：parity 册现钉 `f81ea85cd7328fff385e763347d7129aedbc3970`（`git cat-file blob` 读出，430,788 字节，纯 LF 态）；`git rev-parse HEAD:gateway/plugins/comfy_split/split_gateway.py` = `cac04191…`，证 `f81ea85c` 为本票首轮施工后的中间钉、非 HEAD 钉。
- 对拍口径：旧钉 blob 与现文件（440,010 字节，8043 行 CRLF、零 lone LF）均做 CRLF→LF 归一后 `diff -u`（`.scratch/RESIDENT-FIXREVIEW/pin_delta.diff`，30 行）。**增量唯一一处 hunk（@@ -1829,7 +1829,26 @@）**：
  1. 插入 `total_mib is None` 分流分支（:1832–1850）：有标定而 total 读数缺位 → 放行 `capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`＋`total_mib: None`（账本下界不写——放行后写点仍在 `_wait` 成功回收处，分支本身无账本写）。
  2. 原塞不下判定行由 `if total_mib is not None and footprint * 1024 > total_mib:` 去 `total_mib is not None` 前置，改 `if footprint * 1024 > total_mib:`。
- 同/异权重/无账本三格、RAM 腿、判定式本体、八挂点：对拍 diff 除上述 hunk 外零行增减，逐字在位。标定分支现读复核：塞不下拒发（`resident_capacity`，拒行带 footprint/total）与塞得下 `capacity:"measured"` 放行行（:1876）均在 `total_mib is None` 分流之后，判定式执行前置闭合。
- `_gpu_total_mib_by_uuid` docstring（:6137–6138）「Reading failure = {} (缺位不猜; the caller treats a missing total as unmeasured capacity rather than a waterline judgement)」与实现一致：读失败返 `{}` → 调用侧 `total_mib is None` 走 `unmeasured` 落行。前次验收 §三 docstring/代码自相矛盾已消除。

## 二、归因闭集复核——PASS

- `capacity:"measured"` 全仓 grep 落点唯一：`split_gateway.py:1876`（塞得下放行行），位于 :1832 `total_mib is None` 分流之后、:1851 判定式执行之后——**无 `measured` 与 `total_mib: None` 并存路径**。`capacity:"unmeasured"` 落点三处齐：:1842（total 缺位）、:1886（无标定）、:1891（无标定控制台行），均配 `unlock_ref:"resident_capacity_uncalibrated"`。
- 三情形分流逐一属实：footprint 无标定（`_gauges_footprint_for` 返 None）→ `unmeasured`；total 缺位（`_gpu_total_mib_by_uuid()` 返 `{}`）→ `unmeasured`；两者皆缺位（footprint None 先行判定，total 不读）→ `unmeasured`；两读数俱全才 `measured`（塞不下拒 `resident_capacity`、塞得下放行）。闭集与订正后设计 §四.2 total 缺位定谳段＋§四.4 `capacity` 归因分流、票 §②-2 格二 total 缺位段逐字对应。
- `_free` 断言口径复核：total 缺位分支与无标定分支均在 `_calibrate_vram_or_reject` 前段 return，未触 `_free`（自测计数钉死，§三）。

## 三、独立复跑绿数（Python 3.13.11·逐册 exit code 与 RESULT 行）——PASS

| 册 | 结果 | exit |
|---|---|---|
| `tests/selftest_resident_admission.py` | **27 passed, 0 failed**（含 G2 total 缺位反臂 2 断言） | 0 |
| `tests/selftest_pre_submit_calibration.py` | **50 passed, 0 failed** | 0 |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed** | 0 |
| `tests/selftest_comfy_split_parity.py` | **76 passed, 2 failed**（仅两红：`split_gateway.py` 钉、`plugin_declaration.json` 钉，见 §四） | 0（册内恒返 0·绿数以 RESULT 行为准） |

- G2 total 缺位反臂断言逐字核实（`tests/selftest_resident_admission.py:259–280`）：footprint 注入 `512.0/1024.0`（512 MiB）、`total={}` → 断言放行＋行 `hit:"different"`＋`capacity:"unmeasured"`＋`unlock_ref:"resident_capacity_uncalibrated"`＋`total_mib is None`＋`footprint_mib == 512`＋`verdict:"admitted"`＋全行集无 `capacity:"measured"`；第二断言网关侧 `free_calls` 空、`gpu_free_calls == 0`、`gpu_total_calls == 1`。复跑输出行 `PASS G2 total-missing arm: ...` 两枚在位。
- **既有六格回归**：G2 现共 9 断言（`g2()` 函数区 `rec(` 计数），新增恰 2 枚 total 缺位断言；其余 7 枚（放行/塞不下拒发/无标定反臂）形制未动。G1/G3/G4/G5/G6 函数与断言零增零减（现文件 `rec(` 总数 27 = 25 旧 + 2 新，与前次验收 25 断言基线相符）；`main()` 六格调用序不变。`selftest_pre_submit_calibration.py` `git diff --numstat` = 11 增 0 删，零 `rec(` 断言行改动——仅 `_Inject` 注入面（`_gpu_total_mib_by_uuid` 24564 桩、`safety_lines._pid_listening_on` 固定 PID 桩、`_HOT` 空态隔离），G5 期望逐字保留。

## 四、两钉现算值（parity 复跑两红·供提交席滚更）

parity 册判定口径现读（`p1_blob_pins` :872–884）：`h_raw == pin or h_norm == pin`（raw 与 CRLF→LF 归一态任一命中）；`git_blob_sha1` = `sha1("blob <len>\0" + 内容)`。

### 1. `split_gateway.py`（本票合法改码·新钉独立现算）

| 态 | 现算值 |
|---|---|
| LF 归一（CRLF→LF） | **`0a5a9f9d0e4143c0364f1e4bc1cc1e99f5cd10b3`** |
| raw（工作面 CRLF） | `b39e03e2058254d6fc2ca660731b834387593148` |

- parity 复跑行：`FAIL P1 blob pin split_gateway.py got b39e03e2/0a5a9f9d`——与独立现算逐字一致（raw/LF-norm 双态）。
- **偏差登记（非 FAIL）**：派单称施工称 LF 归一钉 `88db08743ea95a6a94193cf2ff4531a9ccbba949`、raw `444eb17ce797f6d59e9d00978ae1f5ac775a8492`。独立现算 LF 归一 `0a5a9f9d…`、raw `b39e03e2…`，两值均不符施工称值；现文件 mtime `2026-12-25 10:57:41` 在派单所述插入之后，增量对拍证实现文件相对 `f81ea85c` 仅有 total 缺位分流一处 hunk——即施工称的钉值不对应现工作树任何态，提交席**以本报告 §四 现算值（LF 归一 `0a5a9f9d…`）为唯一滚更真源**，禁抄施工称值。归因提示：施工称值可能取自插入前/插入中途的中间态，复验不深挖，钉值以现算为准。

### 2. `plugin_declaration.json`（预存红·语义对比零变化）

| 面 | 现值 |
|---|---|
| PINNED 钉 | `13d6202c3eacb2126e23f54a4363a73de2b475a2`（== `git show HEAD:…` blob·HEAD 基线绿） |
| 工作树 raw / LF-norm（同值，文件纯 LF 300 行） | **`bd74d33de5c63b73efdccb8ed64620fdd45865a4`** |
| 语义对比 | `json.loads(HEAD 版) == json.loads(工作树版)` = **True**（零语义变化，纯格式化重排） |
| parity 册 diff | `plugin_declaration.json` 钉行零改动 |

- parity 复跑行：`FAIL P1 blob pin plugin_declaration.json got bd74d33d/bd74d33d`——与独立现算一致。处置沿前次验收 §四主理人裁：还原该文件格式化，或滚钉 `bd74d33d…` 入册；二选一闭合后 parity 册 78/78。**非本票必补**，提交前须闭合。

## 五、结论

**通过（可提交）**：必补 1 枚 total 缺位归因逐格闭合——diff 增量唯一（插入分流＋去前置）、归因闭集无 `measured`/`total_mib: None` 并存路径、docstring 与实现一致、四册复跑绿数（27/50/233，parity 76＋2 红仅钉未滚）、既有六格零削弱。两钉现算值 §四（`split_gateway.py` LF 归一 `0a5a9f9d0e4143c0364f1e4bc1cc1e99f5cd10b3`；`plugin_declaration.json` `bd74d33de5c63b73efdccb8ed64620fdd45865a4`）。提交席按 §四滚更 parity 钉后入链；本报告未替主理人放行提交。

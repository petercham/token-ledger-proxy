# QA 验收签 · TK-FEAT-SCALAR-RETURN-20261224-1 删闸收口（commit aa9edc7）

- 验收席：独立验收席（scalar-return-gate-verify）
- 验收对象：`aa9edc72db7bba474e55714cccb1a34422f6cee4`（HEAD 现读确认）
- 验收方式：只读核对 + 独立复跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）。未改任何施工文件、未 commit、零杀零启零重启现网进程。
- 验收日期：2026-12-24

## 结论：通过

问题：0 项（P0/P1/P2 均无）。全量回归红项 11 册已逐一归因，全部落在本票写域外（在途 `plugin_declaration.json` 脏改 / 环境面 / 安全删除护栏），无本票写域红项。

## 逐项证据

### 1. 提交清单恰为 7 件，`plugin_declaration.json` 不在内
- `git show --name-only aa9edc7` 现读 7 件：`.collab/evidence/PROBE-SAVESCALARPROBE-REGISTER-20261224.md`、`.collab/returns/engineer/RTN-TK-FEAT-SCALAR-RETURN-20261224-1-gate-removal.md`、`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`、`tests/selftest_termdom_rename.py`。
- `git status --short`：`gateway/plugins/comfy_split/plugin_declaration.json` 仍为工作区 `M`（未提交、在途），不在 aa9edc7 内。

### 2. 删闸现势
- `grep -rn shape_scalar_return_unavailable gateway/`（HEAD 工作树）：仅 `gateway/plugins/comfy_split/split_rules.py:276` 命中——code 闭集四枚注释引用（`shape_unreachable / shape_scalar_read_miss / shape_scalar_return_unavailable / shape_table_outside_cross_leg`，split_rules.py:275–276）；`split_gateway.py` 零命中。
- `git show aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py`：单 hunk（@@ -3454,31 +3454,17 @@）。删除 `run_generic_tsplit` 入口硬拒发闸块（注释段 + `_shape` 定义 + `if disposition == "scalar_return": raise ShapeHardFail(...)`）；`_shape` 定义下移到两阶段标记注释处；两阶段注释段措辞随删闸滚更。`run_split` 捕获点不在 diff 内（逐字未动）；hunk 之外执行腿字节零动。

### 3. 滚更五格现读
- `tests/selftest_scalar_return.py` B5（L353–415）：删闸后行为对照——`len(calls["submit"]) == 3`、`calls["wait"] == 3`、T 图 `9121`/`9122` 均为 `SaveScalarProbe`（`value: ["13", 1]`）、D 图 `dg["15"].inputs.seconds == 30.0`、`batch_size == 2`（等于伪造标量）、`exc is None`。
- 同册 B6e（L455–456）：`"shape_scalar_return_unavailable" not in src`（split_gateway.py 源文本零残留断言）。
- `tests/selftest_media_profile.py` A3g（L578–583）：`exc is None`、`len(calls["submit"]) >= 2`、`calls["wait"] >= 2`、`any(l[0] == "T" for l in job.legs)`、T 图 9121/9122 注入、D 图字面量改写（执行腿到达断言）。
- 同册 A6b（L441–442）：split_gateway.py 无 `shape_scalar_return_unavailable` 字面。
- 同册 A6c（L459–465）：锚点改到两阶段标记段——`gw_src.index("    # TK-FEAT-SCALAR-RETURN-20261224-1：两阶段执行腿口径——")` 至 `gw_gate.index("    _scalar_return =")`，fallback 词零命中判据不变。

### 4. 钉随滚现读（独立现算）
- termdom `run_generic_tsplit` 函数体 sha256（`_body3` 口径复算）：HEAD~1 = `fca530e630f4…` → HEAD = `d146ec62d7ed44dc5b10bd730a304bb9120cfa03b216886aa4c3684907b08619`，与册内两处钉吻合：G-L6 钉（`tests/selftest_termdom_rename.py:2554`）与 G-D6（`:3470–3471`）。
- parity `split_gateway.py` git blob：HEAD~1 = `f3ff2401b9be4cb068e66bcffd31525f9cdf2efa` → HEAD = `5b851cbc6beb216e5104b8579c01bd6247f8a2ee`，与册内钉（`tests/selftest_comfy_split_parity.py:749–750`）吻合。两代 raw 均无 CRLF（CRLF 计数 0），归一态与 raw 相同。

### 5. 探针前置现势（只读）
- `C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\nodes.py:293` `class SaveScalarProbe:` 在盘，注册表 `:331`、节点名 `:338`。
- `curl http://127.0.0.1:2001/object_info/SaveScalarProbe` → HTTP 200。

### 6. 边界零触
- `git show aa9edc7 -- gateway/plugins/comfy_split/split_rules.py`：零 diff（仅提交头）。
- `split_gateway.py` diff 仅入口闸块 + 注释 + `_shape` 下移一 hunk；`apply_cond_t` / `apply_cond_d`、`SaveConditioning`/`ConditioningLoader`、`CACHE_CLASSES`/`detect_cut_payload`、`run_generic_ab` / `run_passthrough` 均不在 diff 内，逐字未动。

### 7. 独立复跑读数
| 册 | 口径 | 读数 |
|---|---|---|
| `tests/selftest_scalar_return.py` | `SCALAR_RETURN_GATE_REMOVED=1` | 34 checks, 34 green, 0 red, 0 gated · exit 0 |
| `tests/selftest_scalar_return.py` | 默认态 | 30 checks, 30 green, 0 red, 4 gated · exit 0 |
| `tests/selftest_media_profile.py` | — | 24 checks, 24 green, 0 red · exit 0 |
| `tests/selftest_termdom_rename.py` | — | 233 passed, 0 failed · exit 0 |
| `tests/selftest_comfy_split_parity.py` | — | 77 passed, 1 failed · exit 0（唯一红 P1 `plugin_declaration.json`：`got 1f8ea8fd/c67d51b4`，系工作区在途脏改 `M` 同源，非本票） |
| `tests/selftest_condcache_lookup_poison.py`（poison 册） | — | 10 passed, 0 failed · exit 0 |

全量工作区回归（40 册，除上 6 册另跑 34 册）：红项逐一归因——
- `selftest_qryledger.py` F-6c/F-6d：`plugin_declaration.json` 在途脏改（`work=c67d51b4`）+ ANCHOR 历史闭集，与 parity P1 同源。
- `selftest_proxy.py` keydist ③-7：`MANIFEST.md` 编码护栏（本票外文件）。
- `selftest_consume_legs.py` C4：gate-registry 实时注册重复（环境活状态）。
- `selftest_watchdog.py`：现网看门狗锁占用（`duplicate launch rejected (lock 43976 busy)`）；`selftest_safeload_probe.py` G-SL5 为其邻册连带。
- `selftest_meter_exit.py` / `selftest_seq_leg.py` / `selftest_stdio_tee.py` / `selftest_taskerr.py` / `selftest_wsequiv_passthru.py`：`.scratch/*/guard` 安全删除批量护栏拦截（环境/权限面，断言未执行；未重试删除）。
- 其余 24 册 exit 0 全绿。红项无一触及 `split_gateway.py` / `split_rules.py` / `media_profile.py` / scalar_return 写域。

## 残留待办
- 真实 music 分段实跑听感验证待用户在场（本签不含真机实跑；本票验收面为删闸 + 两阶段执行腿桩化夹具走通）。

## 席位声明
本签为独立验收结论，判词按席位纪律归签字席落账；验收席未自写自判施工面，未改施工文件、未 commit。

# QA 验收签：TK-FEAT-SCALAR-RETURN-20261224-1（标量回传两阶段执行·插件侧）

- 验收席：独立验收席（scalar-return-verify）
- 验收日期：2026-12-24
- 仓库 HEAD（现读）：`f75e1a4`（判据票已入链，与任务书一致）
- 验收对象：`.collab/tickets/TK-FEAT-SCALAR-RETURN-20261224-1-scalar-return-two-phase.md`、`.collab/audits/QA审计-TK-FEAT-SCALAR-RETURN-20261224-1-20261224.md`（M-1/M-2 闭合要求）、`.collab/returns/engineer/RTN-TK-FEAT-SCALAR-RETURN-20261224-1-v1.md`（11897 字节，现读确认）、施工 diff（`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_scalar_return.py` 新建、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`）
- 验收性质：只读验收 + 独立复跑（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）。未改任何施工文件、未 commit、零杀零启零重启现网进程、未删闸。全部结论独立现读核对，未转述施工回执。

## 结论：带条件通过（Conditional Pass）

插件侧三锚点 + cond_cache 标量持久化真实成立、M-1/M-2 落点与判据边界钉死、硬拒发闸保留、宿主零改、边界零触、四本核心册独立复跑与回流件读数一致。**但有 2 项中级问题**：① gated G2/G4 无执行体（M-1 执行级断言未写死）；② L-2 探针注册形制口径在回流件与审计件中均写反（宿主 `get_output_from_returns` 迭代 ui 值，裸标量会在宿主侧 TypeError——须返元组/列表）。**两项未闭合前硬拒发闸不得删除**，探针注册前置验收回执按纠正后的形制重写。验收⑤「闸删除后走两阶段」半、gated G1–G4 启用复跑随删闸另行执行。

问题分级：**中 2 / 低 1**。无阻断级（插件侧交付无不可用硬伤）。

---

## 逐项验收结果

### 1. 写域与 HEAD — 通过

- `git status --short` / `git diff --stat` 现读：已跟踪改动仅 `gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`；新增 `tests/selftest_scalar_return.py`、`.collab/` 件群。全部落在票面写域 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`。
- `plugin_declaration.json` 脏改动 141 增 / 28 删为开工前在途（回流件与 parity P1 红项同源），本票零触——`git diff` 未见该文件在施工 diff 内，parity P1 红项归因于此（见第 7 项）。

### 2. 硬拒发闸保留 — 通过

- `grep shape_scalar_return_unavailable`（`gateway/plugins/comfy_split/`）现读：唯一 raise 点 `split_gateway.py:3466-3471`（`if _shape.get("disposition") == "scalar_return": raise ShapeHardFail(...)`），余为注释与 `split_rules.py:275-276` code 闭集定义（零改）。
- 闸位在 `run_generic_tsplit` 入口（def :3444），先于 cond_cache 分叉①（`cond_cache_switch_face()` :3495）与 T 腿 `_submit`（:3587）——逐字未删，B5 夹具独立复跑绿（`_submit` 零调用、legs 零 T/D）。

### 3. 三锚点 helper 与接线 — 通过

- helper 定义现读：`_scalar_probe_id` :1865（`"912%d" % (i+1)`）、`_inject_scalar_probes` :1872（形制 `{"class_type": "SaveScalarProbe", "inputs": {"value": [src, src_index]}}`、非 list 零注入、缺 src/src_index 跳过）、`_read_probe_scalars` :1893（读 `th["outputs"][probe_id]["scalar"][0]`；缺 outputs / 缺 probe_id / 缺 scalar 键 / 空列表 / 非数值（含 bool）五路 `shape_scalar_read_miss`）、`_rewrite_scalar_edges` :1925（逐条字面量改写；缺 node / 改写后 `validate_quiet` 非空同 code raise）、`_rewrites_to_scalars` :1949（edge_key `<node>.<input>`）、`_scalars_to_rewrites` :1957（缺子面 / 缺 edge_key raise `shape cache scalar miss @<edge_key>`）。
- ① 注入接线 :3553-3571：`apply_cond_t`（:3552）后、`_submit`（:3587）前；`tg is None` 既有两腿兜底逐字保留（:3553-3554），注入后 `validate_quiet(tg)` 非空 → `ShapeHardFail(code="shape_unreachable")`（:3564-3569），不走 `run_generic_ab`（M-2 钉死与回流件一致）。号段 912 与 910/911 零撞由 helper id 形制 + B1 夹具实证。
- ② 读标量接线 :3591-3611（M-1 钉死现读核实）：`th = _wait(...)`（:3592）捕获返回值后、内层 `try` 内 `_read_probe_scalars`（:3601）；内层 `finally`（:3603-3605）先行 `_seg_release(tpid)` + `_aux_gate_release(job)`；外层新增 `except split_rules.ShapeHardFail`（:3606-3608）剥 `job.legs` T 行后原样 `raise` 冒泡；既有 `except RuntimeError → run_generic_ab`（:3609-3611）逐字不动。`ShapeHardFail` 非 `RuntimeError` 子类（`split_rules.py:272`）天然不落兜底。释放对称性成立。
- ③ 改写接线 :3663-3683：`apply_a` / `apply_cond_d` 之后、`_submit(dit_url, dg)` 之前；`scalar_rewrites` 缺位守卫 raise（:3674-3678，禁带着连线进 D 腿）；`dg is None` 两腿兜底逐字保留（:3680-3681），非 scalar_return 路 `elif dg is None or validate_quiet(dg)` 逐字保留（:3682-3683）。
- 观察（不计问题）：读标量 raise 时 `_weight_gauge_register`（:3602）被跳过——gauge 登记非段释放 / 门释放配对面，不影响 M-1 释放对称性；回流件未明示此副作用，记录在册。

### 4. cond_cache 持久化（偏离票面二元组口径）— 通过（等价达成）

- 施工未采纳票面 `(dict(keys), dict(scalars))` 二元组扩形，改以独立只读腿 `cond_cache_scalars_lookup`（:3365-3384）实现：无条目 / 无 scalars 子面 / scalars 非 dict / 空 → None；不刷新 ts、不写索引。命中侧仅 `scalar_return` 调用（:3508-3515），缺子面 / 缺 edge_key → `_scalars_to_rewrites` hard_fail 零 D 腿提交。等价语义成立：命中侧用缓存标量改写、不重跑 T 腿；存量条目无 scalars 子面 → `shape_scalar_read_miss`。
- `cond_cache_lookup` 逐字零触：`git diff` 删除行反查（见第 6 项）未见该函数任何删除行；命中返 `dict(keys)`（:3362）、ts 刷新（:3360）、毒指纹名单门在位。poison 册独立复跑 10/10 实证。
- `cond_cache_store` 签名扩 `scalars=None`（:3387）+ 条件写子面 `**({"scalars": dict(scalars)} if isinstance(scalars, dict) and scalars else {})`（:3425-3426），缺省条目无 `scalars` 键（存量形制零漂移）；分叉② 调用点（:3647-3655）仅 `_scalar_return and scalar_rewrites` 时传入。termdom 233/233 实证。

### 5. L-2 探针 UI 形制定谳 — **问题（中级，见问题清单）**

独立现读宿主 `C:\Work\ComfyUI-cu130\ComfyUI\execution.py`：

- `get_output_from_returns`（:360-423）第 422 行 `ui = {k: [y for x in uis for y in x[k]] for k in uis[0].keys()}`——对每个 ui 值做 `for y in x[k]` 迭代展开。**裸标量 30.0 不可迭代，探针若返 `{"ui": {"scalar": 30.0}}`，宿主在执行期即抛 `TypeError`，标量永不进 history。**
- 宿主现行纯 UI 回显范式：`comfy_extras/nodes_preview_any.py:40` 返 `{"ui": {"text": (value,)}, "result": (value,)}`（元组单元素）；`nodes.py:1728`（SaveImage）返 `{"ui": {"images": results}}`（列表）。两范式下 :422 展开后 history 形制均为 `{"<key>": [value]}`。
- `execute` 路径（:477 `get_output_from_returns` → :575-580 `len(output_ui) > 0` 写 `ui_outputs`）与 history 组装（:832-840 `{"outputs": ui_outputs, "meta": meta_outputs}`）仅写 `ui_outputs[unique_id] = {"meta": ..., "output": enriched_output_ui}`，`comfy_execution/media_enrichment.py:52-74` 的 `enrich_output_with_media_metadata` 对非 dict 条目原样保留、无二次包裹。**故探针须返 `{"ui": {"scalar": (value,)}}`（或 `[value]`），history 回显 `{"scalar": [30.0]}`，插件按 `scalar[0]` 读正确。**
- **定谳**：插件侧 `_read_probe_scalars` 的 `scalar[0]` 索引与 history 形制一致、正确；但回流件 :78、:84 称「须返 `{"ui": {"scalar": <值>}}`（裸值，宿主列表化为 `[value]`）」与审计件 L-2「若写 `{"ui": {"scalar": value}}`（裸值）则宿主自动列表化为 `[value]`，若误写 `{"ui": {"scalar": [value]}}` 则回显 `[[value]]`」**两种写法定性均与宿主实码相反**——裸值是错的（TypeError），列表/元组才是对的（展开后恰一层）。该错误只影响写域外探针注册件（未部署），不影响插件侧交付；但删闸前置验收回执须按纠正后形制重写，否则探针在宿主侧跑不起来。

### 6. 边界零触 — 通过

`git diff HEAD -- gateway/plugins/comfy_split/split_gateway.py` 删除行逐条反查共 6 行，全部为预期外科改动：`cond_cache_store` 签名行、`"sig"` 条目行、`if tg is None or validate_quiet(tg):` 拆分行、`_wait(aux_url, tpid)` 捕获行、`cond_cache_store` 调用行、`if dg is None or validate_quiet(dg):` 拆分行。`git diff HEAD -- gateway/plugins/comfy_split/split_rules.py` 零输出（`apply_cond_t` / `apply_cond_d`、`SaveConditioning`/`ConditioningLoader`、`CACHE_CLASSES`/`detect_cut_payload`/`find_bridge`、`run_generic_ab` / `run_passthrough` 形制、`run_split` 捕获点、`_wait` 轮询语义、`cond_cache_lookup` keys/ts/毒指纹门逐字未动；B6f/B6g 源文本钉独立复跑绿）。宿主仓零改动（本验收只读宿主文件，未写）。

### 7. gated G1–G4 与回归 — 通过（gated 执行体缺口见问题清单）

- 默认运行：`30 checks, 30 green, 0 red, 4 gated`（独立复跑 exit 0）。
- `SCALAR_RETURN_GATE_REMOVED=1` 启用：`32 checks, 30 green, 2 red, 0 gated`——G1/G3 如实红（`闸未删：run_generic_tsplit raise shape_scalar_return_unavailable`），exit 1；未以 mock 冒充真机。**但 G2/G4 在启用态无任何读数**：`gated_integration`（:442-502）G2/G4 执行体仅 :501-502 注释占位（「待启用时补全断言面·本轮不执行」），启用时直接 fall-through 返回。回流件 :38 称 G2「执行级断言在 gated 区写死」与实码不符——M-1 执行级断言（raise 时 legs 零 T/D + register/release 配对各 1）**未写死**，审计硬门 1 的执行级覆盖未达成。
- 新册头部桩化口径（:9-18）钉死模块级 monkeypatch 清单 + try/finally 恢复原函数、不替换锚点 helper 与 `run_generic_tsplit` 主体，沿判据票导入隔离先例——L-3 闭合。
- 核心回归独立复跑：`selftest_media_profile.py` 24/24；`selftest_termdom_rename.py` 233/233；`selftest_condcache_lookup_poison.py` 10/10；`selftest_comfy_split_parity.py` 77/78（唯一红 P1 `plugin_declaration.json` blob pin，declaration 在途脏改同源、本票零触）。
- 全量 40 册回归红项逐一归因（无本票写域红项）：`selftest_parity` P1 declaration（在途）；`selftest_proxy` 100/101 唯一红 `keydist ③-7` 编码守卫 `MANIFEST.md`（该文件 git status 干净、本票未触）；`selftest_qryledger` F-6c/F-6d declaration ANCHOR 滚值（在途同源）；`selftest_safeload_probe` G-SL5 邻册 `selftest_watchdog` 绿（环境面）；`selftest_watchdog` 4 例子进程重拉集成（环境面）；`selftest_monitor` WinError 10013 socket 绑定（环境面）；`selftest_meter_exit` / `seq_leg` / `stdio_tee` / `taskerr` / `wsequiv_passthru` 尾行 `SAFE_DELETE_BULK_CONFIRM_REQUIRED` 守卫拦截（工具守卫面、exit 0，非代码红）。

---

## 问题清单（分级）

### 中级问题（删闸前须闭合，不闭合不得删闸 / 不得签删闸后验收）

- **M-3 gated G2/G4 无执行体，M-1 执行级断言未写死**：`tests/selftest_scalar_return.py:501-502` 仅注释占位；`SCALAR_RETURN_GATE_REMOVED=1` 启用实测只跑 G1/G3（32 checks 而非 34），G2（`_wait` 缺 scalar history → raise 时 legs 零 T/D + `_seg_register`/`_seg_release` 配对计数各 1）与 G4（全链两阶段 D 图字面量对拍）无断言。回流件 :38「G2 写死」与实码不符。**闭合要求**：补全 G2/G4 执行体（桩化口径同 G1/G3），启用态 34 checks 全红（闸在位）/ 删闸后全绿，删闸前复跑钉死。
- **L-2 探针注册形制口径写反**：回流件 :78、:84 与审计件 L-2 称探针须返裸值 `{"ui": {"scalar": <值>}}`、列表写法会回显 `[[value]]`；宿主实码 `execution.py:422` 迭代 ui 值，裸标量 TypeError，列表/元组写法展开后恰一层 `[value]`（先例 `nodes_preview_any.py:40` `{"text": (value,)}`、`nodes.py:1728` `{"images": results}`）。**闭合要求**：前置验收回执探针 `FUNCTION` 形制订正为 `{"ui": {"scalar": (value,)}, "result": ...}`（或 `[value]`），空 prompt `value=30.0` 提交回显 `outputs[<probe_id>]["scalar"] == [30.0]` + output 目录零新增落盘件实证后方可删闸。

### 低级问题（记录在册，删闸前顺带订正）

- **L-4 回流件行号漂移**：回流件 :15、:20、:26 称闸段 :3459–3471、锚点① :3563、② :3592/:3601、③ :3678——现读闸 raise :3466-3471（注释 :3457-3464）、② :3592/:3601 正确、③ 调用 :3678 邻域正确；回流件 :20「`_wait` 调用点 :3592」正确。漂移仅注释段首行口径，不影响判据。另回流件 :62 称新册「536 行」现读一致。

---

## 闸保留与探针前置待办状态

- **硬拒发闸保留**：`split_gateway.py:3466-3471` raise `shape_scalar_return_unavailable` 在位（B5 绿）。删闸硬门（票 §③-5 + 审计硬门 4）三者齐备后方可删：① M-3 G2/G4 执行体补全且 gated 启用复跑；② L-2 形制订正 + 探针注册验收回执在位；③ 验收 ①–⑦ 全绿（含本签带条件通过转无条件）。删除后 grep 钉死全仓无 raise 点（`split_rules.py:272-284` code 闭集定义不动）。
- **探针注册前置**：`SaveScalarProbe` 宿主 `comfy_extras/` / `nodes.py` / `custom_nodes/ComfyUI-Roundabout/` 零命中（任务书沿册，本验收未改宿主）；注册为写域外部署硬门、须用户确认，本轮未注册。注册侧按 L-2 纠正形制 `{"ui": {"scalar": (value,)}}`。

## 投递前对账

本验收工件未引用 claim 登记表（claim-commitment-governance 技能 templates／claim-register.md）内主张——所有判据均以现读行号与独立复跑读数为据，不依赖登记表槽行。投递前对账槽行缺位登记：**本工件无 claim 登记表引用，投递前对账不适用**（如实登记，非静默投递）。

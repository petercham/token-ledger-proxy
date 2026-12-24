# 施工票：标量回传两阶段执行（scalar_return 执行腿）

- 票号：TK-FEAT-SCALAR-RETURN-20261224-1
- 日期：2026-12-24
- 起草席：架构席
- 前置票：TK-FEAT-MEDIAPROFILE-20261224-1（判据票，已入链 HEAD `f75e1a4`）——本票消费判据票已产的配方 `shape` 字段（`split_rules.py:1123-1126`：`{"medium", "disposition", "edges"}`，`disposition` 闭集 `same_leg | scalar_return`）。
- 设计依据：`.collab/architect/设计-介质剖面-20261224.md`（下称《设计件》）§五（炸穿律 / 捕获点）、§七（§7.1 history 标量不可读定谳、§7.2 两阶段插入点与探针纯 UI 回显定案、§7.3 cond_cache 标量持久化定案归属回传票、§7.4 配方 `shape` 字段形制）。**本票行号一律以开票时现读为准**；设计件 §7.2 行号（`run_generic_tsplit` :3292 起、分叉① :3311、分叉② :3404）系判据票施工前口径、已漂移，施工以本票行号为准，漂移明细见回流交接（开票核对）。
- 票定位：**回传票**（设计件 §6.1 双票紧接之第二票）。实现处置 ② `scalar_return` 的两阶段执行：T 腿先跑 → 探针读标量 → 改写 D 图字面量，替代判据票期间的硬拒发闸；并把 cond_cache 标量持久化与探针注册前置写死。**落地且验收全绿后删除判据票硬拒发闸**。**fallback 全面废除**（用户硬裁定沿册）：本票内禁止一切 fallback 处置，任何一环异常一律炸穿。
- 写域：`gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`（只落本票、回流件、自测册）。**探针节点注册显式列为写域外前置**（见 §④），本票施工不写宿主任何文件。
- 边界：不改 `docs/`、不改 `.archive/`、不改宿主 `C:\Work\ComfyUI-cu130\ComfyUI`（含 `workflows.local/` 模板与 `custom_nodes/`）、不 commit（提交由主理人裁）、不改 `CACHE_CLASSES` / `detect_cut_payload` 类名表（设计件 §6.5 已定案「不动」）、不改 `run_split` 捕获点、不改 `apply_cond_t` / `apply_cond_d` 注入形制与 SaveConditioning / ConditioningLoader 语义。

## ① 需求

1. 实现处置 ② `scalar_return` 的两阶段执行：消费判据票已产的配方 `shape` 字段（`split_rules.py:1123-1126`），在 `run_generic_tsplit` 内落地「T 腿先跑 → 探针读标量 → 改写 D 图字面量 → 再提交 D 腿」。
2. 落地 cond_cache 标量持久化（设计件 §7.3 定案归属回传票）：分叉② `cond_cache_store` 增写 `scalars` 子面；命中侧 `cond_cache_lookup` 返 `scalars`，回传改写直接用缓存标量、不重跑 T 腿。
3. 仅当施工口径 ①②③ + cond_cache 标量持久化全部落地且验收全绿后，删除判据票硬拒发闸（`split_gateway.py:3316-3330`，`shape_scalar_return_unavailable` raise 点），`scalar_return` 配方改走两阶段执行腿。删除前后同轮自检（验收⑤）；删除不得动 `run_split` 捕获点（`split_gateway.py:2044-2047`）。

## ② 施工口径（三锚点，现读行号钉死）

行号基线（开票现读）：`run_generic_tsplit` 定义 `split_gateway.py:3303`；硬拒发闸 `:3316-3330`；分叉① cond_cache 查索引 `:3337-3378`（`cond_cache_lookup` 调用 `:3357`）；`apply_cond_t` 调用 `:3395`；`_submit(aux_url, tg, …)` `:3413`；`_wait(aux_url, tpid)` `:3418`（**现行丢弃返回值**）；分叉② 搬运段 + `cond_cache_store(cfp, keep_map, total_b)` 调用 `:3464`；D 腿 `apply_a` `:3472`、`apply_cond_d` `:3473`、`validate_quiet` `:3474`、`_submit(dit_url, dg, …)` `:3494`。`cond_cache_lookup` 定义 `:3224`（命中返 `dict(keys)` `:3248`、ts 刷新 `:3246`）；`cond_cache_store` 定义 `:3251`（条目写 `{keys, bytes, ts, sig}` `:3283-3285`）。`apply_cond_t` 定义 `split_rules.py:1285`（`SaveConditioning` 注入 `910<n>` `:1296`）；`apply_cond_d` 定义 `:1305`（`ConditioningLoader` 回填 `911<n>` `:1318`）；`ShapeHardFail` 定义 `:272-284`（code 闭集四枚）；`validate_quiet` 定义 `:1328`；`_wait` 定义 `split_gateway.py:1865`（轮询 `/history/{pid}`，`status_str == "success"` 返 `h[pid]` `:1879-1885`）；`run_split` 捕获点 `:2044-2047`。

### 锚点 ① 探针注入点

- 位置：`run_generic_tsplit` 内 `apply_cond_t` 调用（`:3395`）**之后**、T 腿 `_submit`（`:3413`）**之前**；网关侧直接改写 `apply_cond_t` 返回的 `tg`（`split_rules.apply_cond_t` 签名与 `910<n>` 注入形制**逐字不动**，注入在网关侧、非 split_rules 侧）。
- 触发：仅当 `recipe["shape"]["disposition"] == "scalar_return"` 且本发走未命中路（`cache_hit == False`）时注入；`same_leg` / 无 `shape` 键配方零注入。
- 形制：按配方 `shape.edges` 顺序逐边注入一枚探针，固定 id `912<n>`（`n` = 1 起按 `edges` 顺序枚举，与 `910<n>` / `911<n>` 号段零撞号）；节点形制钉死：
  ```python
  tg["912%d" % (i + 1)] = {"class_type": "SaveScalarProbe",
                           "inputs": {"value": [src, src_index]}}
  ```
  其中 `src` / `src_index` 取自对应 `edge` 的 `src` / `src_index`（§7.4 形制，`split_rules.py:1121-1126` 产出）。
- 注入后、提交前：`validate_quiet(tg)` 零悬空复验（现行 `:3396` 校验点前移至注入之后执行；悬空 → 沿现行 `return run_generic_ab(job, recipe, lane)` 两腿兜底腿——探针注入的悬空属网关自构图缺陷、非 shape 数据管线异常，兜底口径沿册不变）。`_pre_submit_calibrate("T", …)`（`:3398`）与 `_gauge_pre`（`:3399`）挂点不动。

### 锚点 ② 读标量点

- 位置：T 腿 `_wait` 拿到 history **之后**、cond 桥搬运段**之前**。`_wait` 调用 `:3418` 现行丢弃返回值 → 改捕获 `th = _wait(aux_url, tpid)`（`_wait` 本体轮询语义 `:1865-1887` 零改）。
- 读法：按锚点 ① 的探针 id 顺序逐边读 `th["outputs"][probe_id]["scalar"][0]`（UI 面直读，沿 `_ab_save_face` `split_gateway.py:2117-2133` 先例；UI 键名 `scalar`、列表取首元素，设计件 §7.2 定案）。
- 读不到处置（炸穿）：缺 `outputs` / 缺 `probe_id` / 缺 `scalar` 键 / `scalar` 为空列表 / 元素不可用 → raise `ShapeHardFail(code="shape_scalar_read_miss", edges=<本配方 shape.edges>)`，`_diag` 归因形制钉死：`shape scalar read miss @edge <node>.<input> (probe <probe_id>)` + 边清单。**零 D 腿提交、零 passthrough、零两腿重跑、零近似字面量、不报成功**。`ShapeHardFail` 非 `RuntimeError` 子类（`split_rules.py:272`），天然不落入 `:3423-3425` 的 `except RuntimeError → run_generic_ab` 兜底——施工须保证读标量代码不被任何 `except Exception` 吞没，raise 冒泡至 worker 既有 `except Exception` → `job.state = "error"` 硬失败出口（捕获点 `run_split` `:2044-2047` 零改）。
- 读到后：按 `shape.edges` 记 `rewrites = {node: {input: value}}`（供锚点 ③ / 分叉② 持久化消费）；`cfp` 在位时 `rewrites` 随分叉② 持久化（见 cond_cache 段）。

### 锚点 ③ 改写点

- 位置：D 腿 `apply_a`（`:3472`）与 `apply_cond_d`（`:3473`）**之后**、`_submit(dit_url, dg, …)`（`:3494`）**之前**；仅 `scalar_return` 配方执行改写（`same_leg` / 无 `shape` 键零改写）。
- 改写：逐条 `dg[node]["inputs"][input] = value`（连线 `[src, oi]` → 字面量）；标量来源二选一：未命中路取锚点 ② 的 `rewrites`；命中路取 `cond_cache_lookup` 返回的持久化 `scalars`（见 cond_cache 段）。
- 改写后：立即 `validate_quiet(dg)` 复验零悬空（现行 `:3474` 校验须覆盖改写后图——改写置于 `:3474` 校验**之前**，校验只跑一次；或改写后重验一次，施工回流件钉死所选形制）。悬空 → raise `ShapeHardFail(code="shape_scalar_read_miss", edges=shape.edges)`，`_diag` 前缀钉死 `shape rewrite dangling @<node>.<input>`；`dg` 缺 `node` → 同 code raise，`_diag` 前缀 `shape rewrite target missing @<node>`。零 D 腿提交、零 passthrough、零近似字面量。
- `rewrite_arch_suffix`（`:3476`）、`dfp` 扣押判定（`:3484-3487`）、`_gauge_pre` / `_pre_submit_calibrate("D", …)`（`:3488-3489`）挂点不动。

### cond_cache 标量持久化（归属本票）

- 分叉② `cond_cache_store` 增写 `scalars` 子面：签名扩 `scalars` 形参（`split_gateway.py:3251`），条目写形制 `{keys, bytes, ts, sig, scalars}`（现行 `:3283-3285` 扩字段）；`scalars` 值形制 `{edge_key: scalar}`，`edge_key` 钉死为 `"<node>.<input>"`（如 `"15.seconds"`，与锚点 ② `_diag` 边键同形）；仅 `scalar_return` 且 `rewrites` 非空时传入，非 `scalar_return` 发 `scalars` 缺省不写（旧索引条目无 `scalars` 键可读兼容）。`cond_cache_store` 调用点 `:3464` 随动传入锚点 ② 的 `rewrites`；拒存降级语义（`:3265-3272` 盘水位拒存、任务面零扰动）零改。
- 命中侧 `cond_cache_lookup`（`:3224`）返 `scalars`：命中返值扩为 `(dict(keys), dict(scalars or {}))` 二元组（唯一调用点 `:3357` 随动适配）；`keys` 存在性点验（`:3243-3245`）、ts 刷新（`:3246`）、毒指纹名单门（`:3232-3234`）逐字不动。
- 命中侧改写：`cache_hit == True` 且 `scalar_return` 配方时，D 腿改写直接用缓存 `scalars`，**不重跑 T 腿、不注入探针**；命中侧 `scalars` 缺子面或缺任一 `edge_key` → raise `ShapeHardFail(code="shape_scalar_read_miss", edges=shape.edges)`，`_diag` 前缀钉死 `shape cache scalar miss @<edge_key>`，零 D 腿提交、零 passthrough、零近似字面量（判据票期间命中侧 `scalar_return` 已硬拒发，本票上线后命中侧改走此腿）。
- `cfp` 缺位（指纹不可算 / 盘读数 None，`:3348-3356`）的 `scalar_return` 发：无持久化可落，分叉② 跳过 store 沿既有语义；未命中路锚点 ② 读标量 + 锚点 ③ 改写照常执行。

### 硬拒发闸删除时点

- 仅当锚点 ①②③ + cond_cache 标量持久化**全部落地且验收全绿后**，删除 `split_gateway.py:3316-3330` 硬拒发闸（`_shape` 判定 + `ShapeHardFail(code="shape_scalar_return_unavailable")` raise）。
- 删除前后同轮自检（验收⑤）：`scalar_return` 配方不再被闸拦截、走两阶段执行腿；`same_leg` 配方行为零变化。
- 删除不得动 `run_split` 捕获点（`:2044-2047`）。`ShapeHardFail` code 闭集四枚定义（`split_rules.py:272-284`）不动；`shape_scalar_return_unavailable` 删闸后不再由任何路径 raise，施工回流件须 grep 钉死全仓无 raise 点。

### 炸穿律边界

任何一环异常（探针缺失 / 读不到标量 / 改写后悬空 / 命中侧无持久化标量）**必须马上炸穿**：具名异常 `ShapeHardFail` + `_diag` 归因，**零 D 腿提交、零 passthrough、零两腿重跑、零近似字面量、不报成功**。炸穿律仅针对 shape 数据管线异常，**不触既有 `run_generic_ab` / `run_passthrough` 执行腿兜底面**（T 宿主缺位 `:3384`、桥件缺失 `:3434-3446`、T 腿 `_submit` / `_wait` 异常族 `:3423-3425` 等既有兜底口径逐字不变）。

## ③ 验收

验收席逐条独立复跑，任一不绿不得签。宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`；仓内测试以仓既有口径跑（`tests/` 自测册，新增 `tests/selftest_scalar_return.py` 覆盖验收 ①–⑤ 夹具）。

1. **探针注入 id / 形制**：合成 `scalar_return` 配方（`shape.edges` ≥ 2 边）走未命中路 → 断言 T 图含 `9121`、`9122`… 探针节点，`class_type == "SaveScalarProbe"`、`inputs == {"value": [src, src_index]}` 与 `edges` 逐边对拍；与 `910<n>` / `911<n>` 号段零撞号；`same_leg` 配方 T 图无 `912*` 节点。
2. **读标量命中与缺失两路**：夹具 history 含 `outputs["9121"]["scalar"] == [30.0]` → 断言 `rewrites` 正确；缺 `outputs` / 缺 `probe_id` / 缺 `scalar` 键 / 空列表四种缺失夹具 → 断言 raise `ShapeHardFail(code="shape_scalar_read_miss")`、`_diag` 含 `shape scalar read miss`、零 D 腿提交（无 `("D", …)` legs 行、无 D 腿 `_submit` 调用）、无 passthrough 整图提交。
3. **改写后零悬空 + 字面量对拍**：断言改写后 `dg[node]["inputs"][input]` 字面量等于 T 腿 history 探针标量值；`validate_quiet(dg)` 零悬空；改写后人为悬空夹具 → hard_fail 零提交。
4. **cond_cache 命中侧两路**：命中且 `scalars` 齐 → D 图用缓存标量改写、T 腿零提交（无 `("T", …)` legs 行、零探针注入）；命中但无 `scalars` 子面 / 缺 `edge_key` → raise `ShapeHardFail(code="shape_scalar_read_miss")` 零 D 腿提交。另断言 `cond_cache_store` 写入条目含 `scalars` 子面且 `edge_key` 形制 `"<node>.<input>"`；旧索引条目（无 `scalars` 键）命中侧 `scalar_return` → hard_fail（不误判为命中成功）。
5. **硬拒发闸删除前后行为对照**：删闸前 `scalar_return` 配方经 `run_generic_tsplit` → `shape_scalar_return_unavailable`、零提交；删闸后同配方走两阶段（探针注入 → 读标量 → 改写 → D 腿提交）；`run_split` 捕获点（`:2044-2047`）与 `derive` 侧 `shape_unreachable` / `shape_table_outside_cross_leg` 捕获行为零变化。
6. **既有三册回归**：`selftest_media_profile` 24/24、`selftest_termdom_rename` 233/233、`selftest_comfy_split_parity` 77/78（唯一红 P1 基线同源）；全量工作区回归红项逐项归因（施工前须复跑现读核对上述基线数字，不得以票面数字替代实测；新增红项须回流说明归属）。
7. **边界零触**：`git status` / diff 仅含 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`；宿主仓零改动；`apply_cond_t` / `apply_cond_d` 注入形制（`910<n>` / `911<n>`）、SaveConditioning / ConditioningLoader 语义、`CACHE_CLASSES` / `detect_cut_payload` 逐字不动；`_wait` 轮询语义零改（仅捕获返回值）；`cond_cache_lookup` / `cond_cache_store` 的 `keys` / `ts` / 毒指纹名单门语义零改。

## ④ 前置（探针注册·部署硬门）

- **前置动作**：注册 `SaveScalarProbe` 节点——`OUTPUT_NODE = True`、入参 `value`（Float 标量）、返回纯 UI 回显 `{"scalar": <值>}`、**零落盘**（无文件写出、无 history 落盘件）。注册落点二选一：宿主 `C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras/` 或实例侧 `custom_nodes/ComfyUI-Roundabout/`；**不在插件代码写域内**，须经主理人 / 用户确认后部署（部署硬门），与插件代码施工分属不同闸门。
- **前置现状（开票现读）**：宿主 `comfy_extras/`、`nodes.py`、`custom_nodes/ComfyUI-Roundabout/` 内 `SaveScalarProbe` 零命中；`execution.py:574-580` 只收 `output_ui` 非空节点进 history——探针须为 `OUTPUT_NODE` 且纯 UI 回显，否则标量永不进 history（设计件 §7.1 定谳）。
- **前置未完成时的施工边界**：插件侧代码与自测可先行交付（夹具以伪造 history 驱动读标量腿），但**硬拒发闸保留至探针注册验收通过**；未通过前 `scalar_return` 配方仍硬拒发 `shape_scalar_return_unavailable`、零提交。
- **前置验收标准**：空 prompt 提交探针（`value` 字面量，如 `{"value": 30.0}`）→ `/history/{pid}` 回显 `outputs[<probe_id>]["scalar"] == [30.0]`、且探针提交后宿主 output 目录零新增落盘件。验收通过回执落 `.collab/` 对应面，硬拒发闸删除动作以该回执为前置条件（验收⑤ 的删闸对照须在前置验收后执行）。

## ⑤ 边界

- **写域**：`gateway/plugins/comfy_split/**`（`split_gateway.py` 的 `run_generic_tsplit` 两阶段腿 + `cond_cache_lookup` / `cond_cache_store` `scalars` 子面；`split_rules.py` 仅当锚点实现确需时随动——`apply_cond_t` / `apply_cond_d` 形制零改）、`tests/**`（新增 `selftest_scalar_return.py`）、`.collab/**`（本票、回流件）。
- **明确不可写**：`docs/`、`.archive/`、宿主 `C:\Work\ComfyUI-cu130\ComfyUI` 任何文件（`comfy_extras/`、`nodes.py`、`custom_nodes/`、`workflows.local/*.json` 模板——探针注册见 §④ 前置）、`gateway/plugins/comfy_split/` 之外的网关代码。
- **禁改**：`CACHE_CLASSES` / `detect_cut_payload` / `NESTED_AV_*` 类名表 / `find_bridge`；`apply_cond_t` / `apply_cond_d` / `build_t` / `build_dv` 既有行为与注入形制；`run_split` 捕获点（`:2044-2047`）；`_wait` 轮询语义；`cond_cache_lookup` / `cond_cache_store` 的 `keys` / `ts` 刷新 / 毒指纹名单门语义；music3 模板接线（模板修复另票）。
- **纪律**：产出必落件、哈希链（B0 / 日终对账沿册）；状态变更经脚本，不得手改账本；临时工作物只落仓根 `.scratch/<票号>/`；禁止同席多实例并发。
- **回流**：施工回流件落 `.collab/` 对应面，含：三锚点落点现读行号与形制钉死、`cond_cache` `scalars` 子面读写对拍、硬拒发闸删除前后对照（验收⑤）、验收 ①–⑦ 复跑读数、边界零触 diff 证据、探针注册前置状态（已通过回执 / 未完成保留闸的说明）。

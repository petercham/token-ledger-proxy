# QA 审计：TK-FEAT-SCALAR-RETURN-20261224-1（标量回传两阶段执行）

- 审计席：QA 席（scalar-return-qa）
- 审计日期：2026-12-24
- 仓库 HEAD（现读）：`f75e1a4`（判据票已入链，与任务书一致）
- 审票对象：`.collab/tickets/TK-FEAT-SCALAR-RETURN-20261224-1-scalar-return-two-phase.md`（现读 17283 字节 / 90 行，与任务书一致）
- 参照基线（全部独立现读，未转述架构席回执）：`.collab/architect/设计-介质剖面-20261224.md` §五、§七；`gateway/plugins/comfy_split/split_gateway.py`、`split_rules.py`、`media_profile.py` 现读行号；宿主 `C:\Work\ComfyUI-cu130\ComfyUI\execution.py` / `nodes.py` / `comfy_extras/nodes_minimax_music.py` 现读。
- 审计性质：只审、不改票件、不施工、不 commit、不派发他人。

## 结论：带条件通过（Conditional Pass）

票件三锚点行号、cond_cache 持久化口径、删闸时点、探针前置硬门与炸穿律边界均与现码 / 设计件 §五、§七对得上，可施工；但存在 **2 项中级问题 + 3 项低级问题**，须按「施工前硬门清单」由施工席 / 主理人闭合后方可进入施工或删闸动作。**探针前置未完成前，插件侧可先行交付、硬拒发闸必须保留**——这一点票件已写死，审计确认无漂移。

问题分级：**中 2 / 低 3**。无阻断级（票件无不可施工的硬伤）。

---

## 逐项核对结果

### 1. 三锚点行号与现码一致性 — 通过

| 锚点 | 票面钉死 | 现读核对 |
|---|---|---|
| ① 探针注入点 | `apply_cond_t` 调用 :3395 之后、T 腿 `_submit` :3413 之前；`912<n>` 零撞 `910<n>` / `911<n>` | 现读 `split_gateway.py:3395` 为 `tg = split_rules.apply_cond_t(...)`、:3413 为 `tpid = _submit(aux_url, tg, ...)`；`split_rules.py:1296` `910%d`（apply_cond_t）、:1318 `911%d`（apply_cond_d）。号段零撞成立。 |
| ② 读标量点 | `_wait` 定义 :1865 返 `h[pid]`；调用 :3418 现行丢弃返回值 | 现读 :1865 `def _wait`、:1879-1885 `if pid in h ... return h[pid]`；:3418 现行 `_wait(aux_url, tpid)` 裸调用、返回值丢弃。`_ab_save_face` 先例 :2117-2133 为 UI 面直读，票面引用成立。 |
| ② 炸穿出口 | `ShapeHardFail`（`split_rules.py:272`）非 `RuntimeError` 子类，不落 :3423-3425 `except RuntimeError → run_generic_ab` | 现读 :272 `class ShapeHardFail(Exception)`；:3423-3425 `except RuntimeError: ... return run_generic_ab(...)`。成立。worker 出口 `_lane_worker` :4237 `except Exception as exc → job.state="error"` 现读在位；票面「:4212 起」系判据票口径，现读 :4237（漂移只报不改，见第 7 项）。 |
| ③ 改写点 | `apply_a` :3472 / `apply_cond_d` :3473 之后、`_submit(dit_url, dg)` :3494 之前；`validate_quiet` 零悬空 | 现读 :3472 `apply_a`、:3473 `apply_cond_d`、:3474 `validate_quiet(dg)`、:3494 `_submit(dit_url, dg, ...)`。成立。`validate_quiet` 定义 `split_rules.py:1328` 现读在位。 |

**注（中级问题 M-1，见下）**：锚点 ② 的读标量代码若置于 :3412-3425 的 `try` 块内，`ShapeHardFail` 虽不落 `except RuntimeError`，但 :3420 `finally` 会先执行 `_seg_release` / `_aux_gate_release`——票面未钉死读标量代码相对 `try/finally` 的落点；须在施工回流件钉死「读标量在 `try` 块之外（`_wait` 捕获后、`finally` 释放后）或显式不吞没」，否则虽不落兜底，但释放语义与 `legs` 清理路径存歧义。

### 2. cond_cache 持久化 — 通过

- `cond_cache_lookup` 现读 :3224 定义、命中返 `dict(keys)` :3248、ts 刷新 :3246、唯一调用点 :3357；`cond_cache_store` :3251 定义、条目 `{keys, bytes, ts, sig}` :3283-3285、唯一调用点 :3464。票面行号全部对上。
- 票面扩形制（`scalars` 子面、`edge_key "<node>.<input>"`、命中侧二元组 `(dict(keys), dict(scalars or {}))`、缺子面 / 缺键 → `shape_scalar_read_miss`、旧条目无 `scalars` 键兼容）与设计件 §7.3 定案一致（设计件 :278「分叉② `cond_cache_store` 增写 `scalars` 子面（键 = `cfp`，值 = `{edge_key: scalar}`）…命中侧无持久化标量 → **hard_fail**」）。
- 命中侧 `keys` 存在性点验 :3243-3245、毒指纹名单门 :3232-3234 票面声明逐字不动，现读在位。

### 3. 删闸时点 — 通过

- 硬拒发闸现读 `split_gateway.py:3316-3330`（入口即检、`shape_scalar_return_unavailable` raise），票面行号对上。票面删除条件「锚点 ①②③ + cond_cache 标量持久化全部落地且验收全绿后」与 §④ 前置验收回执前置条件双重锁定；删闸前后行为对照验收⑤在位。
- `run_split` 捕获点现读 :2044-2047（`try: resolve_recipe / except ShapeHardFail: raise`），票面声明删除不动该点——成立。验收⑤ 另要求 `derive` 侧 `shape_unreachable` / `shape_table_outside_cross_leg` 捕获行为零变化，现读 `split_rules.py:329` / :345 两 raise 点在位。

### 4. 探针前置硬门 — 通过（含低级问题 L-2）

- 三处零命中现读确认：`grep -rn SaveScalarProbe` 于宿主 `comfy_extras/`、`nodes.py`、`custom_nodes/ComfyUI-Roundabout/` 均零命中（exit 1）。
- history 链现读：宿主 `execution.py:574-580` 仅 `len(output_ui) > 0` 时写 `ui_outputs`；:834-840 组装 `{"outputs": ui_outputs, "meta": meta_outputs}`。`get_output_from_returns`（execution.py:360-425）只收 `ui` 非空的载荷——探针须 `OUTPUT_NODE` + 纯 UI 回显，否则标量永不进 history，与票面 / 设计件 §7.1 定谳一致。
- 前置未完成时插件侧可先行交付（伪造 history 驱动）、硬拒发闸保留至探针注册验收通过——票面 §④ 写死，确认无漂移。
- 前置验收标准（空 prompt 提交探针 `value=30.0` → `/history` 回显 `outputs[<probe_id>]["scalar"] == [30.0]`、output 目录零新增落盘件）可验：`[30.0]` 形制由 `get_output_from_returns` 的 `ui` 列表化（execution.py:423-425 `{k: [y for x in uis for y in x[k]]}`）保证，票面读法 `["scalar"][0]` 与之一致。

### 5. 炸穿律 — 通过

票面 §②「炸穿律边界」段与设计件 §五 :200「炸穿律边界」句逐项一致：仅针对 shape 数据管线异常；具名异常 `ShapeHardFail` + `_diag` 归因；零 D 腿提交、零 passthrough、零两腿重跑、零近似字面量、不报成功；不触 `run_generic_ab` / `run_passthrough` 兜底面（T 宿主缺位 :3384、桥件缺失 :3434-3446、T 腿 `_submit` / `_wait` 异常族 :3423-3425 逐字不变）。现读三处兜底点在位。

**注（中级问题 M-2，见下）**：票面锚点 ① 注入后 `validate_quiet(tg)` 悬空处置仍写「沿现行 `return run_generic_ab(job, recipe, lane)` 两腿兜底腿」——与炸穿律「零两腿重跑」表面冲突。票面以「探针注入的悬空属网关自构图缺陷、非 shape 数据管线异常」作区分论证，属可施工但须验收席在施工回流件中钉死判据（探针注入悬空 ≠ 读标量 / 改写悬空），否则验收② 的「无两腿重跑」断言与锚点 ① 的兜底口径在夹具层面易混淆。

### 6. 验收 ①–⑦ 闭环 — 通过

- ① 探针注入 id / 形制（≥2 边、912 段、与 910/911 零撞、`same_leg` 零注入）：可验，夹具可按 `split_gateway` 导入隔离口径（判据票 `tests/selftest_media_profile.py:482-527` 先例）驱动。
- ② 读标量命中与四种缺失两路：夹具 history 驱动，可验；`_diag` 含 `shape scalar read miss` + 零 D 腿提交断言明确。
- ③ 改写后零悬空 + 字面量对拍：可验。
- ④ cond_cache 命中侧两路 + `scalars` 子面写入 + 旧条目兼容：可验。
- ⑤ 删闸前后对照：删闸前 `shape_scalar_return_unavailable`、删闸后两阶段；捕获点零变化——可验。
- ⑥ 三册回归基线（`selftest_media_profile` 24/24、`selftest_termdom_rename` 233/233、`selftest_comfy_split_parity` 77/78 唯一红 P1 基线同源）+ 全量回归归因：票面已要求「施工前须复跑现读核对上述基线数字，不得以票面数字替代实测」——审计确认三册文件在位（`tests/` 现读）。本审计按「只审不施工」未复跑基线，验收席施工后须实测。
- ⑦ 边界零触：写域 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`；宿主零改动；`apply_cond_t` / `apply_cond_d` 形制、`_wait` 语义、`cond_cache` keys/ts/毒指纹门零改——可验。

### 7. 漂移核查 — 通过（票内已按现读落笔）

- 设计件 §7.2 行号漂移（原文 :3292 起 / 分叉① :3311 / 分叉② :3404）现读实为 :3303 起 / 分叉① :3337-3378 / 分叉② :3450-3469；§5.2 `run_split` :2017 / `resolve_recipe` :2036 现读 :2017 / :2045。票面行号基线（§② 段）全部按现读落笔（:3303、:3316-3330、:3337-3378、:3464、:3472-3474、:3494、:3224 / :3248 / :3246、:3251 / :3283-3285、:1865、:2044-2047），设计件未改属预期（漂移只报不改）。
- AceStep 带点订正无漂移：设计件 §80 注记 `EmptyAceStep1.5LatentAudio`（node_id 带点）vs Python 类名 `EmptyAceStep15LatentAudio`（无点）；票面未复写该类名，无漂移引入。
- `te_scalar_outputs` 登记确认：`media_profile.py:142-145` `TE_SCALAR_OUTPUTS = {"MiniMaxMusic3TextEncode": 1, "YuE2GenerateMusic": 1}`，与设计件 §5.3 :213 首批登记一致；`split_rules.py:389 / :397` 消费在位。票面未复写登记内容、无漂移。
- 附加漂移（低级 L-1）：票面 §② 锚点 ② 段写 worker 出口「`_lane_worker :4212 起`」，现读实际 `except Exception` 在 :4237（`def _lane_worker` :4183）。行号漂移 25 行，不影响施工口径，但回流件应以现读为准。

### 8. 四字段自包含 — 通过

需求（§①）/ 施工口径（§② 三锚点 + cond_cache + 删闸时点 + 炸穿律）/ 验收（§③ ①–⑦）/ 前置（§④ 探针注册部署硬门）/ 边界（§⑤ 写域与禁改清单）齐备。写域 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**` 明确；探针注册显式列为写域外前置（§④、§⑤ 明确不可写宿主 `C:\Work\ComfyUI-cu130\ComfyUI` 任何文件）。`split_rules.py` 仅「确需时随动」且 `apply_cond_t` / `apply_cond_d` 形制零改——与 §② 锚点 ①「网关侧直接改写 `tg`、注入在网关侧非 split_rules 侧」自洽。

---

## 问题清单（分级）

### 中级问题（施工前须闭合，不闭合不得删闸 / 不得签验收）

- **M-1 读标量代码相对 `try/finally` 的落点未钉死**：现行 :3412-3425 `try` 块内 `_wait` 与 `except RuntimeError → run_generic_ab` 兜底并存。票面要求「施工须保证读标量代码不被任何 `except Exception` 吞没」，但未钉死读标量是放在 `try` 块内（`finally` 释放先于 raise 冒泡，`job.legs` 的 T 行是否清理存歧义）还是块外（须显式处理 `_seg_release` / `_aux_gate_release` 对称性）。现读证据：`split_gateway.py:3412-3425`。**闭合要求**：施工回流件钉死落点 + 释放对称性 + `job.legs` 残留断言，并由验收② 夹具覆盖「读标量 raise 时 legs 无 T 行 / 无 D 行」。
- **M-2 锚点 ① 悬空兜底口径与炸穿律的区分判据未钉死**：票面锚点 ① 注入后 `validate_quiet(tg)` 悬空仍走 `run_generic_ab` 两腿兜底，以「网关自构图缺陷、非 shape 数据管线异常」区分，但验收② 要求读标量缺失「零两腿重跑」。两口径在夹具层面易混淆。现读证据：票面 §② 锚点 ① 末句 vs §② 炸穿律边界段；`split_gateway.py:3396-3397` 现行 `validate_quiet` 悬空 → `run_generic_ab`。**闭合要求**：施工回流件钉死「探针注入悬空 = 构图缺陷兜底」与「读标量 / 改写悬空 = 炸穿」的判据边界，并由验收① 夹具断言注入悬空走兜底、验收② 夹具断言读标量缺失不走兜底。

### 低级问题（记录在册，施工回流件顺带订正即可）

- **L-1 行号漂移**：票面锚点 ② 段「worker 既有 `except Exception`（`_lane_worker :4212 起`）」，现读 :4237。证据：`split_gateway.py:4183`（`def _lane_worker`）、:4237（`except Exception as exc`）。回流件以现读为准。
- **L-2 前置验收标准未明示探针返回形制**：票面 §④ 写探针「返回纯 UI 回显 `{"scalar": <值>}`」，宿主 `get_output_from_returns`（execution.py:360-425）对 `ui` 做列表化合并（`ui = {k: [y for x in uis for y in x[k]]}`），故 `/history` 回显为 `{"scalar": [30.0]}`。验收标准已写 `outputs[<probe_id>]["scalar"] == [30.0]`，与列表化形制一致——但探针注册件（宿主侧）若写 `{"ui": {"scalar": value}}`（裸值）则宿主自动列表化为 `[value]`，若误写 `{"ui": {"scalar": [value]}}` 则回显 `[[value]]`。**闭合要求**：前置验收回执须附探针 `FUNCTION` 返回形制原文（`{"ui": {"scalar": <值>}, "result": ...}`），由主理人确认后再删闸。
- **L-3 验收② 断言措辞**：「零 D 腿提交（无 `("D", …)` legs 行、无 D 腿 `_submit` 调用）、无 passthrough 整图提交」——夹具以伪造 history 驱动时，`_submit` 调用断言依赖 mock 计数；票面未钉死 mock 口径（`_submit` / `_wait` 桩化方式）。**闭合要求**：施工回流件钉死夹具桩化口径（沿判据票 `tests/selftest_media_profile.py` 导入隔离先例），验收席复跑时按该口径核对。

---

## 施工前硬门清单

1. **M-1 闭合**：施工回流件钉死读标量代码落点（相对 `try/finally`）与 `_seg_release` / `_aux_gate_release` 对称性；验收② 夹具断言读标量 raise 时 `job.legs` 零 T/D 行。
2. **M-2 闭合**：施工回流件钉死「探针注入悬空（构图缺陷兜底）」与「读标量 / 改写悬空（炸穿）」的判据边界；验收① / ② 夹具分头断言。
3. **前置硬门（部署闸）**：探针注册经主理人 / 用户确认后部署，落 `comfy_extras/` 或 `custom_nodes/ComfyUI-Roundabout/`（写域外）；前置验收回执落 `.collab/`，附探针 `FUNCTION` 返回形制原文（L-2）+ `value=30.0` 空 prompt 提交回显 `scalar == [30.0]` + output 目录零新增落盘件。**回执未到前硬拒发闸保留**，`scalar_return` 配方仍 `shape_scalar_return_unavailable` 零提交。
4. **删闸硬门**：锚点 ①②③ + cond_cache 标量持久化全部落地且验收 ①–⑦ 全绿 + 前置验收回执在位，三者齐备后方可删除 `split_gateway.py:3316-3330` 硬拒发闸；删除后 grep 钉死全仓无 `shape_scalar_return_unavailable` raise 点（`split_rules.py:272-284` code 闭集定义不动）。
5. **回归基线实测**：施工前复跑 `selftest_media_profile` / `selftest_termdom_rename` / `selftest_comfy_split_parity` 现读基线（票面数字不得替代实测），施工后全量回归红项逐项归因。
6. **边界零触**：`git status` / diff 仅含 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`；宿主仓零改动；`run_split` 捕获点 :2044-2047、`_wait` 轮询语义、`cond_cache_lookup` / `cond_cache_store` keys/ts/毒指纹门语义逐字不动。

---

## 投递前对账

本审计工件未引用 claim 登记表（claim-commitment-governance 技能 templates／claim-register.md）内主张——所有判据均以现读行号为据，不依赖登记表槽行。投递前对账槽行缺位登记：**本工件无 claim 登记表引用，投递前对账不适用**（如实登记，非静默投递）。

# 回流件：TK-FEAT-SCALAR-RETURN-20261224-1 标量回传插件侧（v1）

- 回流席：工程师席（scalar-return-eng）
- 票号：TK-FEAT-SCALAR-RETURN-20261224-1
- 施工口径：插件侧 + 测试 + 回流件（任务书本轮边界）；**硬拒发闸保留**、不删闸、不改宿主、不 commit（主理人另派入链席）
- HEAD（施工前现读）：`f75e1a4`
- 回流四型：**完成**（插件侧三锚点 + cond_cache 标量持久化 + 自测册全绿；验收⑤「闸删除后走两阶段」半与探针注册前置按票 §④ 显式待办，非本轮缺口）

## 施工范围与边界零触

写面（`git diff --stat` + 新文件，行号一律施工后现读核对）：

| 文件 | 改动 |
|---|---|
| `gateway/plugins/comfy_split/split_gateway.py` | helper 6 枚（:1865–1980 邻域）+ `cond_cache_scalars_lookup`（:3365）+ `cond_cache_store` 签名/条目扩 scalars 子面（:3387）+ `run_generic_tsplit` 三锚点接线 + 命中侧归一（:3444 起） |
| `tests/selftest_scalar_return.py` | 新建 536 行（B1–B6 + GATED 区） |
| `tests/selftest_termdom_rename.py` | 哈希钉随滚 4 处（G-L6 `cond_cache_store` 1ae6ca4c→763bd2d4；G-D6 `cond_cache_store` 同滚、`run_generic_tsplit` 25d3c95c→fca530e6、cond-fork 区段 983aa08f→7cb5f18a） |
| `tests/selftest_comfy_split_parity.py` | P1 blob pin `split_gateway.py` cf3940ef→f3ff2401（LF 归一态现算） |

零触（现读钉死）：硬拒发闸 raise :3466–3471 逐字不动（注释 :3457–3464；`shape_scalar_return_unavailable` raise 在位）；`run_split` 捕获点 :2158–2161（`try: resolve_recipe / except ShapeHardFail: raise`）逐字不动；`_wait` 轮询语义逐字不动（仅调用点 :3592 捕获返回值）；`apply_cond_t` / `apply_cond_d` 形制（`910<n>` / `911<n>`）逐字不动（注入在网关侧）；`split_rules.py` 零改（锚点 helper 全部落 `split_gateway.py`）；`cond_cache_lookup` 命中返值 / ts 刷新 / 毒指纹名单门逐字不动（单值形制保留——见下「cond_cache 形制决策」）；宿主 `C:\Work\ComfyUI-cu130\ComfyUI` 零改动；`plugin_declaration.json` 工作区脏改动（mtime 17:24，施工前已红）非本轮改动，未触。

## 锚点落点现读（施工后行号）

| 锚点 | 落点 | 形制 |
|---|---|---|
| ① 探针注入 | `apply_cond_t` 调用（:3550）后、`_submit(aux_url, tg, …)`（:3587）前，调用点 :3563 | helper `_inject_scalar_probes`（:1872）：按 `shape.edges` 顺序注入固定 id `912<n>`（`_scalar_probe_id` :1865），形制 `{"class_type": "SaveScalarProbe", "inputs": {"value": [src, src_index]}}`；注入后 `validate_quiet(tg)` 非空 → `ShapeHardFail(code="shape_unreachable")`（见 M-2 钉死） |
| ② 读标量 | `_wait` 调用 :3592 改捕获 `th`，读标量调用 :3601，内层 try 内、finally 释放前 | helper `_read_probe_scalars`（:1893）：逐边读 `th["outputs"][probe_id]["scalar"][0]`；缺 outputs / 缺 probe_id / 缺 scalar 键 / 空列表 / 非数值 → `ShapeHardFail(code="shape_scalar_read_miss")`，`_diag` 形制 `shape scalar read miss @edge <node>.<input> (probe <probe_id>)` + 边清单；命中返 `rewrites = {node: {input: value}}` |
| ③ 改写 | `apply_cond_d`（:3665）后、`_submit(dit_url, dg, …)`（:3701）前，调用点 :3678 | helper `_rewrite_scalar_edges`（:1925）：逐条 `dg[node]["inputs"][input] = value`；改写后 `validate_quiet(dg)` 非空 → 同 code raise，`_diag` 前缀 `shape rewrite dangling @<node>.<input>`；dg 缺 node → 同 code，`_diag` 前缀 `shape rewrite target missing @<node>`；`scalar_rewrites` 缺位守卫 raise（禁带着连线进 D 腿） |
| 命中侧改写 | 分叉① 命中后 :3514 | `_scalars_to_rewrites(cond_cache_scalars_lookup(cfp), _shape_edges)`：缺子面 / 缺 edge_key → `ShapeHardFail(code="shape_scalar_read_miss")`，`_diag` 前缀 `shape cache scalar miss @<edge_key>`；命中路不重跑 T 腿、不注入探针 |
| 分叉② 持久化 | `cond_cache_store` 调用点 :3653–3655 | 仅 `_scalar_return and scalar_rewrites` 时传入 `scalars=_rewrites_to_scalars(scalar_rewrites)`（edge_key `<node>.<input>`，:1949）；非 scalar_return 发缺省不写 |

## M-1 钉死：读标量代码相对 try/finally 的落点与释放对称性

**落点：内层 `try` 块内。** `_wait` 捕获 `th`（:3592）后、内层 `try` 内 `_read_probe_scalars`（:3601），其后 `_weight_gauge_register`，`finally`（:3603）先行 `_seg_release(tpid)` + `_aux_gate_release(job)`；外层 `except split_rules.ShapeHardFail`（:3606）剥 `job.legs` 中 T 行后**原样 `raise`** 冒泡至 worker 既有 `except Exception` → `job.state = "error"` 硬失败出口；外层 `except RuntimeError`（:3608）既有两腿兜底逐字不动。

论证：① `ShapeHardFail` 非 `RuntimeError` 子类（`split_rules.py:272`），天然不落 `except RuntimeError → run_generic_ab` 兜底；② 读标量置块外须另行手工处置 `_seg_release` / `_aux_gate_release` 对称性，块内 `finally` 保证 register（:3589）与 release（:3604）配对——与 `_ab_leg_b` 形制同款；③ 块内 raise 时 `job.legs` 的 T 行清理由外层 `except ShapeHardFail` 剥除（与 RuntimeError 臂同形），legs 终态零 T/D 行。

夹具覆盖：B2 五路缺失断言 raise code / `_diag` 前缀 / edges 携带（helper 级）；B6b 源文本钉 `_wait < 读标量 < finally < except ShapeHardFail < 剥 T 行` 序 + finally 内 `_aux_gate_release` 在位；执行级「raise 时 legs 零 T/D + register/release 配对计数各 1」断言在 gated 区 G2 写死（`SCALAR_RETURN_GATE_REMOVED=1` 启用，闸未删时如实红，不以 mock 冒充真机）。

## M-2 钉死：注入悬空判据边界

**判据边界：** ① 注入后 `validate_quiet(tg)` 悬空 = 探针边源（`edge.src`）不在 T 图（`apply_cond_t` 产物 = cond 闭包子树）——探针注入是本票新引入的构图动作，源缺位属 **shape 数据管线异常**，处置 `ShapeHardFail(code="shape_unreachable")` 炸穿，**不走 `run_generic_ab` 兜底**；② D 图 :3681 既有 `elif dg is None or validate_quiet(dg)` 悬空 → `run_generic_ab` 兜底是**既有基线行为**，逐字保留（两图处置分立：T 图注入后悬空是本票新异常面，D 图悬空是既有兜底面）。与票面锚点①原写「沿现行 run_generic_ab 兜底」不同——审计 M-2 闭合要求「回流件写死判据边界、验收①/②分头断言」；任务书已钉死取炸穿口径，本回流件以任务书 + 审计闭合要求为准，票面锚点①末句兜底口径在本票执行中不采纳（回流件注明差异）。

夹具：B1c 边源 `999` ∉ T 图 → 注入后 `validate_quiet` 非空（`9121.value->999`）；B6a 注入落点序钉；读标量 / 改写悬空断言在 B2 / B3 分头（零两腿重跑）。

## cond_cache 形制决策（偏离票面二元组口径·注明）

票面 §② 要求命中侧扩为 `(dict(keys), dict(scalars or {}))` 二元组。**未采纳**：现读核实 `cond_cache_lookup` 有既有消费面——`tests/selftest_termdom_rename.py`（R-f `is not None`、G 系行为格）与 `tests/selftest_condcache_lookup_poison.py`（P-2a / P-5a `got == keys`）按单值 keys 断言，二元组扩形会破两册；且唯一生产调用点 :3506（分叉①）之外无其它消费面。改以独立读腿 `cond_cache_scalars_lookup`（:3365）实现等价语义：纯只读、不刷新 ts、不写索引；命中侧仅 `scalar_return` 时调用（:3514），缺子面 / 非 dict / 空 → None → `_scalars_to_rewrites` hard_fail。`cond_cache_lookup` keys / ts / 毒指纹名单门语义逐字不动，poison 册 10/10、termdom 233/233 实证。`cond_cache_store` 签名扩 `scalars=None` 形参 + 条目 `**({"scalars": …} if 非空 dict else {})` 条件写键，缺省条目无 `scalars` 键（存量形制零漂移）。

## helper 形制

| helper | 落点 | 形制 |
|---|---|---|
| `_scalar_probe_id(i)` | :1865 | `"912%d" % (i + 1)` |
| `_inject_scalar_probes(tg, edges)` | :1872 | 原地改 tg 并返；非 list → 零注入；边缺 src/src_index → 跳过（注入后 validate_quiet 兜底） |
| `_read_probe_scalars(th, edges)` | :1893 | 命中返 `rewrites`；缺失五路 raise `shape_scalar_read_miss`（bool / 非数值元素亦 miss） |
| `_rewrite_scalar_edges(dg, rewrites, edges)` | :1925 | 原地改 dg 并返；缺 node / 改写后悬空 raise `shape_scalar_read_miss` |
| `_rewrites_to_scalars(rewrites)` | :1949 | `{node: {input: value}}` → `{edge_key: scalar}` |
| `_scalars_to_rewrites(scalars, edges)` | :1957 | `{edge_key: scalar}` → `rewrites`；缺子面 / 缺键 raise `shape_scalar_read_miss` |
| `cond_cache_scalars_lookup(fp)` | :3365 | 索引条目 `scalars` 子面副本或 None（纯只读） |

## 自测与回归读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）

新册 `tests/selftest_scalar_return.py`：**30 checks, 30 green, 0 red, 4 gated**。B1 注入 4 格、B2 读标量 6 格、B3 改写 3 格、B4 持久化 8 格、B5 闸在位 1 格、B6 落点源文本钉 7 格。gated G1–G4（闸后集成）在闸在位默认不执行、不计绿数；`SCALAR_RETURN_GATE_REMOVED=1` 强制启用时如实红（闸 raise）。

三册回归（施工前基线实测 → 施工后实测）：

| 册 | 基线 | 施工后 |
|---|---|---|
| `selftest_media_profile.py` | 24/24 | 24/24 |
| `selftest_termdom_rename.py` | 233/233 | 233/233（钉随滚 4 处后恢复） |
| `selftest_comfy_split_parity.py` | 77/78（唯一红 P1 blob pin plugin_declaration.json） | 77/78（同源唯一红；split_gateway.py pin 已随滚 f3ff2401） |
| `selftest_condcache_lookup_poison.py` | — | 10/10 |

## 闸保留与探针前置待办

- **硬拒发闸保留**：`split_gateway.py` 闸注释 :3457–3464、raise :3466–3471 逐字不动；scalar_return 配方仍 raise `shape_scalar_return_unavailable`、零提交（B5 断言：`_submit` 零调用、legs 零 T/D）。
- 探针注册是宿主侧部署硬门、须用户确认，本轮未注册：`SaveScalarProbe` 宿主 `comfy_extras/` / `nodes.py` / `custom_nodes/ComfyUI-Roundabout/` 零命中（票 §④ 现读沿册）。注册侧形制见 v2 订正段（L-2 订正：须返 `{"ui": {"scalar": (value,)}}` 元组单元素，**非裸值**）。
- **删闸前置条件**（票 §③-5 / 审计硬门 4）：前置验收回执在位 + 验收 ①–⑦ 全绿 + gated G1–G4 启用复跑全绿后，方可删除 raise :3466–3471 闸并 grep 钉死全仓无 `shape_scalar_return_unavailable` raise 点（code 闭集定义 `split_rules.py:272-284` 不动）。

## 低级项闭合

- **L-1**（票面 `_lane_worker :4212 起` 漂移）：现读 `_lane_worker` 定义 :4183、`except Exception` :4237；本回流件以现读为准，不改票件。
- **L-2**：**订正见 v2 订正段**（v1 原写裸值 `{"ui": {"scalar": <值>}}` 与宿主实码相反，已订正为元组/列表形制）。
- **L-3**：新自测册头部注释钉死桩化口径（模块级 monkeypatch `_submit` / `_wait` / `_aux_pick` / 段释放记号面垫点、try/finally 恢复原函数、只替换执行腿 I/O 面与记号面，不替换锚点 helper 与 `run_generic_tsplit` 主体；沿判据票 `selftest_media_profile.py` A3g 导入隔离先例）。

## 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance 技能 templates／claim-register.md）内主张——所有判据均以现读行号 / 实测读数为据，不依赖登记表槽行。投递前对账槽行缺位登记：**本工件无 claim 登记表引用，投递前对账不适用**（如实登记，非静默投递）。

---

# 订正段 v2（2026-12-24·M-3 补全 + L-2 订正 + 行号漂移订正）

- 订正口径：本段为 v1 的**尾段 append**，v1 正文只做行号漂移订正与 L-2 两处指针订正（不删改 v1 结论）；文件名保持 `RTN-TK-FEAT-SCALAR-RETURN-20261224-1-v1.md`，版本号以本段 `v2` 标识（验收席下轮按 v2 段核对）。**未删闸、未改宿主、未 commit；插件代码零改动**（本轮写面仅 `tests/selftest_scalar_return.py` + 本回流件）。

## 订正 1：M-3 gated G2/G4 执行体补全

`tests/selftest_scalar_return.py`（671 行）`gated_integration` 拆为共用桩骨架 `_install_gated_stubs`（桩化口径同册头部 L-3：模块级 monkeypatch 执行腿 I/O 面与段释放记号面、try/finally 恢复原函数、不替换锚点 helper 与 `run_generic_tsplit` 主体）+ `g1_g3` / `g2_read_miss` / `g4_inject_dangling` 四格执行体，删除原 :501–502 注释占位。

- **G2（M-1 执行级）**：`_wait` 伪造缺 scalar history 四路参数化（缺 outputs / 缺 scalar 键 / 空列表 / 元素非数值），逐路断言 `ShapeHardFail(code="shape_scalar_read_miss")` 冒泡、job.legs 零 `("T", …)` / `("D", …)` 行、`_seg_register` 与 `_seg_release` 配对计数各 1、`_aux_gate_mark` 与 `_aux_gate_release` 配对计数各 1、T 腿 `_submit` 恰 1 次、`run_generic_ab` 零调用（finally 先行释放后 raise 冒泡，释放对称）。
- **G4（M-2 执行级）**：`shape.edges` 边源改 `src="999"`（∉ T 图）→ 注入后 `validate_quiet(tg)` 悬空断言 `ShapeHardFail(code="shape_unreachable")` 炸穿、零 `run_generic_ab` 调用、零 `_submit` 调用、legs 零 T/D。判据边界写死在断言注释：T 图注入后悬空 = 探针边源不在 `apply_cond_t` 产物（cond 闭包子树）= shape 数据管线异常，炸穿不兜底；D 图 `validate_quiet` 悬空 → `run_generic_ab` 兜底是既有基线行为（`split_gateway.py:3681`），两图处置分立。
- **启用条件写死**（册头部注释 + 区段头注释）：四格均驱动真实 `run_generic_tsplit`，硬拒发闸在入口即检不可绕过——闸未删时启用态四格具名红（非静默绿），删闸后（探针注册验收回执在位）启用态 34 checks 全绿预期；helper 级 B2 / B1c 已闸在位覆盖读标量 / 注入层，执行级 legs / 释放对称 / 零 ab 计数断言只在删闸后可执行，不得以结构复刻冒充全链。

实测读数（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`）：默认态 **30 checks, 30 green, 0 red, 4 gated**（与 v1 一致）；启用态 `SCALAR_RETURN_GATE_REMOVED=1` **34 checks, 30 green, 4 red, 0 gated**——G1/G2/G3/G4 四格均具名红 `闸未删：run_generic_tsplit raise shape_scalar_return_unavailable`（G2 四路逐路明细在位），exit 1。桩骨架计数冒烟另验：`_install_gated_stubs` 安装后 `_submit`/`_wait`/`_seg_register`/`_seg_release`/`_aux_gate_mark`/`_aux_gate_release` 各计数 1、restore 后原函数复位。

## 订正 2：L-2 探针 UI 形制订正（宿主现读证据）

**v1 原写错误，订正如下**：探针 `FUNCTION` 须返 `{"ui": {"scalar": (value,)}, "result": ...}`（元组单元素，或等价列表 `[value]`），**非裸值 `{"ui": {"scalar": <值>}}`**。宿主现读证据（独立现读，未转述验收签）：

- `C:\Work\ComfyUI-cu130\ComfyUI\execution.py:422` `ui = {k: [y for x in uis for y in x[k]] for k in uis[0].keys()}`——对每个 ui 值做 `for y in x[k]` **迭代展开**；裸标量 `30.0` 不可迭代，探针返裸值时宿主在执行期即抛 `TypeError`，标量永不进 history。
- 范式 1：`C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras\nodes_preview_any.py:40` `return {"ui": {"text": (value,)}, "result": (value,)}`（元组单元素）。
- 范式 2：`C:\Work\ComfyUI-cu130\ComfyUI\nodes.py:1728` `return { "ui": { "images": results }, "result" : (images,) }`（列表）。

故元组/列表形制在 :422 展开后 history 回显恰一层 `{"scalar": [30.0]}`，插件侧 `_read_probe_scalars` 按 `scalar[0]` 读正确；裸值写法与列表会回显 `[[value]]` 的两种旧定性均与宿主实码相反。**注记**：票件 §④ 与 QA 审计件 L-2 同样写反（裸值定性），本轮只订正回流件、不改票件与审计件——**票面/审计件 L-2 形制待架构席订正**，前置验收回执按本订正形制重写（空 prompt `value=30.0` 提交回显 `outputs[<probe_id>]["scalar"] == [30.0]` + output 目录零新增落盘件实证后方可删闸）。

## 订正 3：回流件行号漂移订正

按施工后现读订正 v1 三处：硬拒发闸 raise :3466–3471（注释 :3457–3464）、`run_split` 捕获点 :2158–2161、锚点③ `apply_cond_d` :3665 / `_submit(dit_url, dg)` :3701 / D 图兜底 `elif` :3681。v1 原写闸段 :3459–3471、捕获点 :2159–2161 邻域、锚点③ :3673/:3700 邻域系注释段首行口径漂移，现读为准。

## 闸保留确认（v2 复核）

`grep shape_scalar_return_unavailable gateway/` 现读：`split_rules.py:276` code 闭集定义（零改）+ `split_gateway.py:3459` 注释 / `:3468` 唯一 raise 点 / `:3471` message；`gateway/` 内**唯一 raise 点为 `split_gateway.py:3467`**（`ShapeHardFail("shape_scalar_return_unavailable", …)`），其余 `ShapeHardFail(` raise 点为本票锚点 helper（:1911/:1917/:1935/:1943/:1969）与注入（:3565）/ 改写守卫（:3674）。闸保留不动，删闸前置条件不变：M-3 执行体补全（本段）+ L-2 形制订正（本段）+ 探针注册验收回执在位 + gated 启用态全绿后方可删。

## v2 投递前对账

与 v1 同口径：本订正段未引用 claim 登记表内主张，判据均以宿主现读行号 / 插件代码现读行号 / 实测读数为据。投递前对账槽行缺位登记：**本工件无 claim 登记表引用，投递前对账不适用**（如实登记，非静默投递）。

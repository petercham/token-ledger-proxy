# 施工票：介质剖面 / shape 一致性抽象（判据票）

- 票号：TK-FEAT-MEDIAPROFILE-20261224-1
- 日期：2026-12-24（修订版：用户定案 §6.1 回传主路径 + 审计 P1–P11 订正）
- 起草席：架构席
- 设计依据：`.collab/architect/设计-介质剖面-20261224.md`（下称《设计件》；本票与设计件冲突处以设计件为准并回流报告，不得静默改口径）
- 票定位：**判据票**（剖面表 + 跨腿判定 + 配方 `shape` 字段 + 接线缺陷判据）。标量回传执行腿（探针节点注册 + `run_generic_tsplit` 改写）由紧接的回传票落地（设计件 §6.1 建议双票紧接）；本票期间执行侧对 `scalar_return` 配方**硬拒发**（具名错误 `ShapeHardFail(code="shape_scalar_return_unavailable")`、零提交，见 R3），回传票落地后删除硬拒发闸、接管执行腿。**fallback 全面废除**（用户硬裁定）：本票及回传票内禁止一切 fallback 处置，异常一律炸穿。
- 写域：`gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`（只落本票与回流件）
- 边界：不改 `docs/`、不改 `.archive/`、不改宿主 `C:\Work\ComfyUI-cu130\ComfyUI`（含 `workflows.local/` 模板——music3 模板连线修复不在本票；探针节点注册不在本票）、不 commit（提交由主理人裁）、不改 `CACHE_CLASSES` / `detect_cut_payload` 类名表（设计件 §6.5 已定案「不动」）、不改 `run_generic_tsplit` 执行时序（回传票域）。

## ① 背景

C 侧分段插件只消费上游传进来的 ComfyUI 工作流，扮演的就是一个 ComfyUI；分段（T / D / V 三段）是内部实现，上游对分段无感知。现状已核实（设计件 §2）：

1. `audio_minimax_music_3.json`：TE 节点 `MiniMaxMusic3TextEncode` 第二输出 `seconds`（Float，实际生成时长）全图零消费者；空 latent `EmptyMiniMaxMusic3LatentAudio` 吃写死字面量 `seconds: 120.0`——接线缺陷，分段原样搬运到 D 图。
2. `gateway/plugins/comfy_split/` 对 `seconds` / `width` / `height` / `length` 零建模：`cond_split_info` 只对 `positive`/`negative` 两根 cond 边做祖先闭包，`apply_cond_t` / `apply_cond_d` 只搬 conditioning，配方无 shape 字段。
3. 空 latent 家族入参即介质物理属性（宿主 23 类已逐类复核 schema 与输出公式，设计件 §2.4），现行切点载荷轴 `CACHE_CLASSES`（av / img）只管桥搬运，与介质 shape 契约脱钩。
4. **history 标量可读性定谳：读不到**（设计件 §7.1）：宿主 `execution.py:574-580` 只把 `output_ui` 非空的节点写入 history，`MiniMaxMusic3TextEncode` 的 Float 标量无 `ui=` 载荷、非 `OUTPUT_NODE`，永不进 `/history`。回传须先注册探针 OUTPUT_NODE——故判据与回传分两票。

## ② 要求

### R1 剖面表（新模块）

- 落 `gateway/plugins/comfy_split/media_profile.py`（设计件 §6.2 已定案）。
- **类闭集（P11，以设计件 §2.4 为准）**：21 类入剖面登记 medium（image 8 + video 6 + audio 6 + av 1）+ 2 类表外登记 `None`（`EmptyLatentHunyuan3Dv2`、`EmptyTrellis2LatentStructure`）+ 4 类自产自洽（`MiniMaxH3ImageToVideo` / `MiniMaxH3ReferenceToVideo` / `MiniMaxH3UnifiedToVideo` → medium=av；`LTXVImgToVideo` → medium=video；四者 `self_contained: True`）。
- 每类登记 `medium` ∈ {image, video, audio, av}、`shape_params`（空间轴 / 时间轴字段名）、时间轴单位；`batch_size` 统一登记为批轴字段（设计件 §6.6）。
- 未登记一切类（含 `LTXVImgToVideoInplace`、未来新类）→ 判定返回 `None`。

### R2 判定纯函数（具名、零 mutation、零读参数值）

- `profile_for_keys(key_set)`（P1）：键集入参的纯函数，只看键集，返回 medium 或 `None`（判据顺序见设计件 §4.1：双轴→av、仅空间→image、仅时间→audio、无轴→`None`）；**禁用类名字符串后缀判据**。
- `profile_for_class(class_type)`：登记键查表后委托 `profile_for_keys`；类名只作登记键、不参与判定。
- `shape_cross_leg(g, sampler, cond)`：采样器 `latent_image` 上游类 ∈ 剖面表（medium 非 None）时，遍历 `shape_params ∪ {batch_size}` 入参：连线且源 ∈ cond 闭包 → 跨腿边 `{"node","input","src","src_index"}`；源 ∉ 闭包或字面量 → 同腿。返回 `(medium, cross_leg_edges, same_leg)` 形制（字段名以施工自洽为准，回流件钉死）。
- **cond=None（P7）**：不判跨腿——退化为 closure 空集，shape 随 D 图原样保留、两腿现状零扰动；cond=None 是既有两腿形态、非 fallback；若 cond=None 且 shape 连线源无法定位在任何可执行节点 → hard_fail 触发（`code="shape_unreachable"`），不许因 cond=None 掩盖不可达边。
- 采样器 latent_image 源类表外（`None`）且其入参含未登记的连线键且源 ∈ cond 闭包 → **hard_fail 触发条件**（判定函数返回硬失败信号，`derive` raise `ShapeHardFail(code="shape_table_outside_cross_leg")`、不出配方）；源 ∉ 闭包或无连线 → 不标记（正当不判定）。

### R3 配方字段与处置

- `derive` 配方新增 `shape` 字段（设计件 §7.4 形制：`{"medium": ..., "disposition": "same_leg|scalar_return", "edges": [...]}`）。
- 处置口径：自产自洽类 / 无跨腿边 → `disposition: "same_leg"`；有跨腿边且源 ∈ cond 闭包可执行 → `disposition: "scalar_return"`（主路径，配方出面携带回传映射）；`unverifiable` 或源不可达（不在可执行节点 / 源落 B/V 段）→ **hard_fail：`derive` raise `ShapeHardFail(code="shape_unreachable" | "shape_table_outside_cross_leg")`、处置落 `_diag`**（含 `code` + 跨腿/不可表达边清单，P2），**不出配方**。`disposition` 枚举只剩 `same_leg | scalar_return`（配方内），hard_fail 不入配方。
- **硬拒发闸（本票期间，替代已废除的过渡承接）**：回传腿未落地前，`run_generic_tsplit` 收到 `disposition == "scalar_return"` 配方时**硬拒发**——raise `ShapeHardFail(code="shape_scalar_return_unavailable")` + `_diag` 归因，零提交、不 passthrough、不 `run_generic_ab`。**闸位钉死**：先于 cond_cache 分叉①（`split_gateway.py:3311`）与 T 腿 `_submit`（:3387）、`legs.append(("T", ...))`（:3388）之前触发——`run_generic_tsplit` 入口即检 `recipe["shape"]["disposition"] == "scalar_return"` 拒发。硬拒发闸须在 diff 中具名标出（`shape_scalar_return_unavailable` 字面），回传票落地后删除该闸、接管执行腿。过渡态必须是可见的硬失败，绝不是静默退串行。
- **捕获点与硬失败出口形制（P2）**：捕获点钉死为网关入口 `run_split`（split_gateway.py:2017，`resolve_recipe` 调用点 :2036）——`ShapeHardFail` 冒泡至 worker 调用点 :4202 的既有 `except Exception`（:4212 起）即 `job.state = "error"`，**天然硬失败出口**：不走 `run_passthrough`、不走 `run_generic_ab`、零提交。回流件须钉死捕获点（`run_split` 包裹 `resolve_recipe` 调用，或 `run_generic_tsplit` 入口）与硬失败出口形制（任务级拒绝、不走 passthrough / `run_generic_ab`）；明示炸穿律仅针对 shape 数据管线异常，不触既有 `run_generic_ab` / `run_passthrough` 兜底面（T 宿主缺位 / 桥件缺失等）。
- `shape` 字段只入配方内部面与 `_diag`，零上报（边界约束④沿册）；`structure_signature` 不入 shape 字段（签名零含参数值沿册）。
- 既有配方无 `shape` 键时，`cond_stale` 等对拍腿不得误判脏（旧配方回放兼容）。

### R4 接线缺陷判据（识别 only，不改图）

- 落判据函数（`wiring_defect(g, sampler)` 或等价具名函数）：C1 丢弃型（TE Float 标量输出全图无消费者 + 空 latent 对应 shape 参数为字面量）、C2 弱一致型（TE `duration`/`max_duration` 入参与空 latent shape 字面量相等）、C3 不一致型（两者不等）、C4 健康连线型（TE 标量输出连线喂空 latent shape 参数）。
- **优先级（P8）**：C1 优先判定；允许双报——同一图可同时报 C1 与 C2/C3；C1 与 C4 互斥。
- 判据结果只入 `_diag`（内部诊断面），不改图、不上报、不影响 `derive` 返回值。
- TE 标量输出识别口径：以登记表 `te_scalar_outputs`（类 → 输出索引）声明，不以类名后缀猜。首批登记：`MiniMaxMusic3TextEncode`（输出 1，`seconds`）、`YuE2GenerateMusic`（输出 1，`seconds`，nodes_yue2.py:63）；`TextEncodeAceStepAudio15` 仅单输出 conditioning、无标量输出（判据落 C2/C3）。

### R5 零扰动约束

- 不改 `CACHE_CLASSES`、`detect_cut_payload`、三张 `NESTED_AV_*` 类名表、`find_bridge` 选型逻辑。
- 不改 `apply_cond_t` / `apply_cond_d` / `build_t` / `build_dv` 的既有行为（本票只在 `derive` 侧加判定与字段）。
- 不改 `run_generic_tsplit` 执行时序（探针注入 / 标量改写属回传票）；不注册探针节点；不动宿主任何文件；不改 `workflows.local/` 任何模板。

## ③ 验收

验收席逐条独立复跑，任一不绿不得签。宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe` 读 JSON 模板；仓内测试以仓既有口径跑（`tests/` 自测册）。

1. **剖面表逐项对设计件复核表**：`profile_for_class` 对设计件 §2.4 全部 23 类（21 类 medium + 2 类 `None`）返回 medium 与 shape_params 与 §2.4 逐项相等；4 类自产自洽 `self_contained: True` 且 medium 分列正确（H3 三类 av、`LTXVImgToVideo` video）。含任务书未点名的 `LTXVEmptyLatentAudio`（audio，时间轴 `frames_number`+`frame_rate`）、`StableCascade_EmptyLatentImage`（image，含 `compression` 附加轴）。未登记类（如 `LTXVImgToVideoInplace`）返回 `None`。
2. **判据用键集不用类名后缀（P1）**：`profile_for_keys({width, height, batch_size})` → image；`profile_for_keys({seconds, batch_size})` → audio；`profile_for_keys({batch_size})` → `None`；`profile_for_keys({width, height, length, batch_size})` → av。夹具以键集断言，不构造假类名验证。
3. **shape 连线三处置判据**：
   - same_leg：`image_boogu_image_edit_base.json`（width/height ← GetImageSize）→ `disposition: "same_leg"`、derive 照常出配方；
   - scalar_return：合成夹具——空 latent `seconds` 连线源在 cond 闭包内（TE 节点）→ 断言 `scalar_return` 配方与 `edges` 回传映射（`node`/`input`/`src`/`src_index` 四键齐备）；
   - batch_size 连线夹具（P9）：合成夹具——空 latent `batch_size` 连线源在 cond 闭包内 → 断言跨腿处置 = `scalar_return`（主路径），`edges` 含该 `batch_size` 边；
   - hard_fail：合成夹具——跨腿边源落 B/V 段（∉ 任何可执行节点集）→ `derive` raise `ShapeHardFail(code="shape_unreachable")` + `_diag` 含边清单 + 不出配方（无 `shape` 键）；执行侧拒绝零提交——验收席须能独立复跑断言「未提交 D 腿」（无 `("D", ...)` legs 行、无 passthrough 整图提交）。
   - 硬拒发闸夹具：`scalar_return` 配方经 `run_generic_tsplit` → raise `ShapeHardFail(code="shape_scalar_return_unavailable")`、零提交；断言 `job.legs` 无 `("T", ...)` 行且无 `("D", ...)` 行（闸位先于分叉①与 T 腿 `_submit`）、无 passthrough 整图提交；`job.state == "error"`（硬失败出口）。
   - cond=None：合成夹具——`cond_split_info` 返 `None` 且空 latent shape 连线源在原图祖先内 → derive 行为与本票前逐字一致（两腿现状），不判跨腿；补断言：源 id 不在图内 → raise `ShapeHardFail(code="shape_unreachable")`。
4. **接线缺陷判据入册**：现读 `audio_minimax_music_3.json` → C1 命中（TE `seconds` 输出零消费者 + 空 latent `seconds: 120.0` 字面量）；`audio_ace_step_ref2music.json` → C2 命中（TE `duration: 240` = 空 latent `seconds: 240`）；合成夹具 TE 标量输出连线喂空 latent → C4 命中；合成夹具数值不等 → C3 命中；C1 与 C2/C3 双报不排斥（P8）。判据不改图（图哈希不变）、不影响 derive 返回值。
5. **既有回归零红（P3）**：全部 `tests/selftest_*.py`（现仓 38 枚）全量复跑零红；新增本票自测册 `tests/selftest_media_profile.py` 全绿（覆盖验收 1–4 的夹具）。
6. **配方兼容**：旧配方（无 `shape` 键）经 `lookup` / `cond_stale` 对拍不误判脏；新配方 `shape` 字段不进入 `structure_signature`（签名对 shape 参数值变化不变）。
7. **边界零触核验**：`git status` / diff 仅含 `gateway/plugins/comfy_split/**`、`tests/**`、`.collab/**`；宿主仓零改动；`CACHE_CLASSES` / `detect_cut_payload` / `NESTED_AV_*` 三表逐字未动；`run_generic_tsplit` 执行时序零改动（硬拒发闸除外，须在 diff 中具名标出并经审计确认）；`grep -i fallback` 施工产物零命中处置语境（已废除/禁的否定语境除外）。

## ④ 边界

- **写域**：`gateway/plugins/comfy_split/**`（新增 `media_profile.py` + `split_rules.py` 的 `derive` 判定接入 + `ShapeHardFail` 定义 + `run_generic_tsplit` 的 `scalar_return` 硬拒发闸）、`tests/**`（新增 `selftest_media_profile.py`）、`.collab/**`（本票、回流件）。
- **明确不可写**：`docs/`、`.archive/`、宿主 `C:\Work\ComfyUI-cu130\ComfyUI` 任何文件（含 `workflows.local/*.json` 模板、探针节点注册）、`gateway/plugins/comfy_split/` 之外的网关代码。
- **禁改**：`CACHE_CLASSES` / `detect_cut_payload` / `NESTED_AV_*` 类名表 / `find_bridge`；`apply_cond_t` / `apply_cond_d` / `build_t` / `build_dv` 既有行为；music3 模板接线（模板修复另票）。
- **回传执行腿不做**：本票不注入探针、不读 history 标量、不改写 D 图；`scalar_return` 配方在回传票落地前由执行侧硬拒发闸拒绝（R3，具名错误、零提交）；cond_cache `scalars` 持久化腿归属回传票（设计件 §7.3 定案），本票不含此腿。如施工中发现 `shape` 字段形制不足，停手回流报告，不得自行扩为两阶段执行。
- **纪律**：产出必落件、哈希链（B0 / 日终对账沿册）；状态变更经脚本，不得手改账本；临时工作物只落仓根 `.scratch/<票号>/`；禁止同席多实例并发。
- **回流**：施工回流件落 `.collab/` 对应面（随仓口径），含：剖面表落点与字段钉死、`profile_for_keys` 键集判据读数、处置三态（same_leg / scalar_return / hard_fail）实测夹具、验收 1–7 的复跑读数、硬拒发闸的具名标出与回传票交接面（探针注入点 / 读标量点 / 改写点三处锚点）。

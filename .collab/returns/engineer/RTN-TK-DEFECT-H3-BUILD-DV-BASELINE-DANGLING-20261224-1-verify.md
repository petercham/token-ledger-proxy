# 验证回执（只读验证前置·§②-1 四项定谳·停手呈裁·零施工）

- 票 ID：`TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1`（H3 `build_dv` 旁路版基线悬空 i2v / t2v）
- 席位：工程师席 `h3dangling-invest`
- 开工/施工时 HEAD：`c2e1abd`（与派发所书一致；`git rev-parse HEAD` = `c2e1abd810cf8672c2b97a758920f206a6106693`）
- 本轮性质：**只读验证前置（§②-1 全部任务）**。全程零代码改动（`git diff --stat` 空；`git status --short -- gateway/ tests/` 空），零进程操作（G-4：零 taskkill／零杀 pid／零启现网 bat／零重启宿主；本轮未做任何宿主请求，仅本地文件现读 + 宿主解释器本地导入现算）。探测脚本落 `.scratch/TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1/`（verify.py / verify2.py / verify3.py + stdout + verify_out.json），未入 `gateway/`、`tests/`、`docs/`。**未 commit**。

## 0. 验证方法（复用刀 C 验证回执 §0）

- 模板面：宿主 `C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\*.json`，含 `h3` 字面、排除 `.bak` 变体，共 **22 枚**。
- 现网码面：`gateway/plugins/comfy_split/cond_split.py`（382 行）、`split_gateway.py`（7330 行）、`split_rules.py`（`validate_quiet` :1125）、`split_graphs.py`（`DECODE_SIDE` :53）。行号锚点以本轮现读为准：`build_dv` cond_split.py:251、`vae_backfill_closure` :176、`resolve_split_anchors` :94、`_t_member_ids` :137、`VAE_REQUIRED_PRODUCERS` :58、`VAE_CONSUMED_CLASSES` :63；strip 腿 split_gateway.py:3632-3639（`gone = set(DV_STRIP) - vae_backfill_closure(g, _t_member_ids(g, anchors["producer"]))` + pop 节点 + 清指向 gone 的边）；`DV_STRIP` :310 = `list(DECODE_SIDE) + ["119", "120", "181", "182"]`。
- 悬空复核方法：宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11），环境变量 `COMFY_ROOT=C:/Work/ComfyUI-cu130/ComfyUI`（cond_split 导入期 `env.comfy_out()` 需之，只读探测）；导入现码 `cond_split`／`split_rules`，对每枚模板现算 `resolve_split_anchors` → `build_dv`（旁路版纯版，9005 在岗口径）→ `validate_quiet`；并按 strip 腿现位逐字模拟 `gone = DV_STRIP - vae_backfill_closure(...)` 摘除 + 清线 → 再跑 `validate_quiet`。`DV_STRIP`/`DECODE_SIDE` 以 AST 读源码字面现读（不 exec `split_gateway` 整件——其导入会拉起 profile/safety_lines 启动腿，非纯读面）。**不改码**。

## 1. §②-1-1 悬空边复现：22 枚全表

### 1.1 纯 `build_dv` 产物（旁路版·9005 在岗·未加 strip 腿）

| # | 模板 | producer | `validate_quiet(build_dv)` |
|---|---|---|---|
| 1 | image_minimax_h3_t2i.json | — 锚点炸（无 TE 产出器） | 不适用（图像档，非三段腿面） |
| 2 | image_p_h3_image.json | — 锚点炸（无 TE 产出器） | 不适用（图像档，非三段腿面） |
| 3 | video_minimax_h3.json | 136 UnifiedToVideo | `[]` |
| 4 | video_minimax_h3_edit.json | 136 UnifiedToVideo | `[]` |
| 5 | video_minimax_h3_edit_sm120.json | 136 UnifiedToVideo | `[]` |
| 6 | video_minimax_h3_edit_teacache.json | 136 UnifiedToVideo | `[]` |
| 7 | video_minimax_h3_edit_vpack.json | 136 UnifiedToVideo | `[]` |
| 8 | video_minimax_h3_edit_vpack_sm89.json | 136 UnifiedToVideo | `[]` |
| 9 | **video_minimax_h3_i2v.json** | 104 ImageToVideo | **`['10.vae->11']`** ✓逐字复现 |
| 10 | **video_minimax_h3_i2v_continuation.json** | 104 ImageToVideo | **`['10.vae->11']`** ✓逐字复现 |
| 11 | video_minimax_h3_int8.json | 136 UnifiedToVideo | `[]` |
| 12 | video_minimax_h3_lift.json | 136 UnifiedToVideo | `[]` |
| 13 | video_minimax_h3_lift_edit.json | 136 UnifiedToVideo | `[]` |
| 14 | video_minimax_h3_lift_edit_sm120.json | 136 UnifiedToVideo | `[]` |
| 15 | video_minimax_h3_multiframe_reference.json | 136 ReferenceToVideo | `[]` |
| 16 | video_minimax_h3_r2v.json | 136 ReferenceToVideo | `[]` |
| 17 | video_minimax_h3_selflift.json | 136 UnifiedToVideo | `[]` |
| 18 | video_minimax_h3_selflift_edit.json | 136 UnifiedToVideo | `[]` |
| 19 | video_minimax_h3_selflift_edit_lora.json | 136 UnifiedToVideo | `[]` |
| 20 | video_minimax_h3_selflift_edit_sm89.json | 136 UnifiedToVideo | `[]` |
| 21 | **video_minimax_h3_t2v.json** | 131 ImageToVideo | **`['122.vae->119']`** ✓逐字复现 |
| 22 | video_minimax_h3_veda.json | 136 UnifiedToVideo | `[]` |

结论：**i2v 两枚 `['10.vae->11']`、t2v 一枚 `['122.vae->119']` 逐字复现；其余 18 枚生产模板 `[]`；两枚图像档无 TE 产出器、锚点炸，不属三段腿面。**（票面称“其余 19 枚”系把两枚图像档计入——实测口径：20 枚可拆生产模板中 3 悬空、17 枚 `[]`；含图像档共 22 枚。刀 C 回执 §1.1 亦记 22 枚中含两枚图像档无 TE 产出器。）

### 1.2 现行 strip 腿模拟（`gone = DV_STRIP - vae_backfill_closure` 摘除 + 清线后）——关键分化

| 模板 | strip 后 `validate_quiet` | 变化说明 |
|---|---|---|
| video_minimax_h3_i2v.json | `['10.vae->11']` | **残留**：`10` 留 D 图、`11` 仍在 DV 图内，但 `11` 被 `_t_member_ids` 例外下钻入 T 成员（见 §2.2），故 `build_dv`（`k not in _t_member_ids`）已把 `11` 摘出 D 图；`10` 未进 strip 集 → 悬空残留。 |
| video_minimax_h3_i2v_continuation.json | `['10.vae->11']` | 同上（`exempt=[]`）。 |
| video_minimax_h3_t2v.json | `[]` | **自愈**：`122` ∈ `DECODE_SIDE` 被 strip 摘除，其 `vae->119` 边随之清线（split_gateway.py:3636-3639）。`119` 本已被 `build_dv` 按 t_members 摘除（见 §2.2），strip 摘除为 no-op。 |
| 其余 17 枚生产模板 | `[]` | 恒等，无变化。 |

**定谳注记**：票面 §① 称“两边均为 `vae` 入边指向 `DV_STRIP` 摘除集内节点（`122` ∈ `DECODE_SIDE`、`119` ∈ 补充集）”——实测修正：**两族供给节点都不在 strip 集的摘除作用内——`11` ∉ `DV_STRIP`（实测 `DV_STRIP = ['121','122','130','950','92','119','120','181','182']`，`11` 不在内），`119` 虽 ∈ 补充集但已被 `build_dv` 先行摘除（`119 ∈ t_members`，见 §2.2）。两族纯产物悬空的真正根因同构：供给节点（`11`/`119`，均为 VAELoader）被 `_t_member_ids` 的 `VAE_REQUIRED_PRODUCERS` 例外下钻吸入 T 成员闭包，`build_dv` 按成员摘除；消费者 `VAEDecode`（`10`/`122`）∉ t_members 留 D 图。** 两族差异仅在 strip 腿阶段：t2v 的 `122` ∈ `DECODE_SIDE` 被 strip 摘除而自愈，i2v 的 `10` ∉ `DV_STRIP` 故残留。** 本回执按实测为准，票面行号/归属描述以此勘正（禁改票面，呈主理人知悉）。

## 2. §②-1-2 节点身份定谳

### 2.1 i2v 两枚（`video_minimax_h3_i2v.json` / `video_minimax_h3_i2v_continuation.json`，原图 26/24 节点）

- **`10`**：`class_type = VAEDecode`；入边 `vae = ['11', 0]`、`samples = ['14', 0]`（`14` = `SamplerCustomAdvanced`）；出边：`91.CreateVideo.images = ['10', 0]`（唯一消费者）。
- **`11`**：`class_type = VAELoader`（`vae_name = 'minimax_h3_video_vae_int8_convrot.safetensors'`，零输入装载类）。消费 `11:0` 的边：`10.vae` 与 **`104.MiniMaxH3ImageToVideo.vae`**（producer 自身的 vae 供给边）。
- **`11` 的 D 留存理由**：**不在 D 图**。`104` 类 ∈ `VAE_REQUIRED_PRODUCERS`（cond_split.py:58），`_t_member_ids` :150-152 例外下钻 `vae`/`audio_vae` 供给链至 VAELoader，实测 `11 ∈ t_members`（两枚均真）；`build_dv` :253-254 按 `k not in _t_member_ids` 摘除。故 `11` 在 T 图，不在 DV 图。
- **`10` 的 D 留存理由**：`10` ∉ `t_members`（实测 False）→ `build_dv` 保留；`10` ∉ `DV_STRIP`（实测 `gone` 九枚不含 `10`/`11`）→ strip 腿未摘。D 图内 `10.vae->11` 指向已摘出的 `11`，悬空。
- **形制判定**：`VAEDecode` ∉ `VAE_CONSUMED_CLASSES`（cond_split.py:63 = `{"SelfLiftH3Sampler", "MiniMaxH3AddGuide"}`），∉ `VAE_REQUIRED_PRODUCERS`；`VAELoader` 同样两表外。`vae_backfill_closure` 三枚全 `exempt = []`。

### 2.2 t2v 一枚（`video_minimax_h3_t2v.json`，原图 23 节点）

- **`122`**：`class_type = VAEDecode`；入边 `vae = ['119', 0]`、`samples = ['125', 0]`（`125` = `SamplerCustomAdvanced`）；出边：`130.CreateVideo.images = ['122', 0]`（唯一消费者）。
- **`119`**：`class_type = VAELoader`（`vae_name = 'minimax_h3_video_vae_int8_convrot.safetensors'`）。消费 `119:0` 的边：`122.vae` 与 **`131.MiniMaxH3ImageToVideo.vae`**（producer 自身 vae 供给边）。
- **`119` 的 D 留存理由**：**不在 D 图**。`131` 类 ∈ `VAE_REQUIRED_PRODUCERS`，`_t_member_ids` :150-152 例外下钻 `vae` 供给链至 VAELoader——verify2 全图普查实测 **`119 in_t_members=True`**（与 i2v 的 `11` 同构）；`build_dv` :253-254 按 `k not in _t_member_ids` 摘除。故 `119` 在 T 图，不在 DV 图（`119 ∈ DV_STRIP` 补充集只是 strip 腿的 no-op 摘除）。
- **`122` 的 D 留存理由（纯 build_dv 产物）**：`122` ∉ `t_members`（实测 False）→ `build_dv` 保留；`122 ∈ DECODE_SIDE`（split_graphs.py:53）→ strip 腿摘除，`vae->119` 边随清线自愈。
- **形制判定**：`VAEDecode` ∉ `VAE_CONSUMED_CLASSES`、∉ `VAE_REQUIRED_PRODUCERS`；`VAELoader` 两表外。`exempt = []`。

### 2.3 T 归属实测总表（verify2 全图普查）

| 模板 | VAEDecode | `in_t_members` | `in_DV_STRIP` | VAELoader（视频） | `in_t_members` | `in_DV_STRIP` |
|---|---|---|---|---|---|---|
| video_minimax_h3_i2v.json | `10` | False | False | `11` | **True** | False |
| video_minimax_h3_i2v_continuation.json | `10` | False | False | `11` | **True** | False |
| video_minimax_h3_t2v.json | `122` | False | True | `119` | **True** | True |
| 其余 17 枚生产模板 | `122` | False | True | `119` | False | True |

注：其余 17 枚 producer 均为 `MiniMaxH3UnifiedToVideo`/`MiniMaxH3ReferenceToVideo`（∉ `VAE_REQUIRED_PRODUCERS`），`vae` 供给边不下钻，故 `119 ∉ t_members`；纯 `build_dv` 产物中 `119` 留 D 图，但 `122.vae->119` 两端都在 D 图 → 无悬空。**只有 producer 类 ∈ `VAE_REQUIRED_PRODUCERS` 的三枚（i2v 两枚 + t2v）触发 `11`/`119` 被 T 闭包吸走 → 纯产物悬空。** i2v/t2v 的 `11`/`119` 均 `in_t_members=True` 已由 verify2 直接打印坐实（非推论）。

### 2.4 消费者 D 留存总表

| 边 | 消费者 | 消费者类 | 消费者留 D 图理由 | 供给节点 | 供给节点不在 D 图理由 |
|---|---|---|---|---|---|
| `10.vae->11` | `10` | VAEDecode | ∉ t_members 且 ∉ DV_STRIP | `11` | VAELoader，经 producer `vae` 例外下钻入 t_members（`104` ∈ VAE_REQUIRED_PRODUCERS） |
| `122.vae->119` | `122` | VAEDecode | ∉ t_members（纯 build_dv 产物）；strip 腿摘除（∈ DECODE_SIDE） | `119` | VAELoader，∈ t_members（实测 True，T 闭包吸走）且 ∈ DV_STRIP 补充集（strip 摘除为 no-op） |

## 3. §②-1-3 未覆盖原因定谳

**三选其一：消费者侧未豁免（`VAEDecode` 不在 `VAE_CONSUMED_CLASSES` 表内），叠加 i2v 的供给侧 T 闭包吸走。** 证据：

1. `vae_backfill_closure`（cond_split.py:176-212）判定面唯一 = 消费者类 ∈ `VAE_CONSUMED_CLASSES`（:63 = `SelfLiftH3Sampler` / `MiniMaxH3AddGuide`）+ ∉ t_members + `vae`/`audio_vae` 入边在场。**`VAEDecode` 两枚模板全图 `VAE_CONSUMED_CLASSES` 命中 = 0**（实测）；三枚 `exempt = []` 逐字可查。
2. 该闭包**本应**覆盖 `11`/`119` 的机理：若 `VAEDecode` 入表，沿 `vae` 入边上溯至 VAELoader 止（:206-208），`11`/`119` 即入 `exempt`，strip 腿 `gone = DV_STRIP - exempt` 保留它们——但两枚供给节点已被 `build_dv` 的 `t_members` 摘除（strip 腿豁免救不了——`vae_backfill_closure` 只消费于 strip 腿 :3632，不回填 `build_dv` 本体）；t2v 的 `119` 同理已被摘除，strip 豁免无实际保留效果。
3. 锚点集缺口不成立：`resolve_split_anchors` 四键（producer/clip_chain/cond_targets/latent_targets）对三枚均正常解析，无炸；`vae` 供给边不属锚点集本职（锚点集只管 cond/latent 重接）。
4. strip 集过宽不成立（对 i2v）：`10`/`11` 均 ∉ `DV_STRIP`；过宽只解释 t2v 的 `122` 入集，但该情形 strip 后自愈，非残留悬空根因。

**未覆盖原因定谳**：三枚纯产物悬空同构 = **`VAEDecode` 未列入 `VAE_CONSUMED_CLASSES`（消费者侧未豁免）+ 供给节点 `11`/`119` 被 `VAE_REQUIRED_PRODUCERS` 例外下钻吸入 T 成员（供给侧）双因**；strip 腿阶段仅 i2v 残留（`10` ∉ `DV_STRIP`），t2v 因 `122` ∈ `DECODE_SIDE` 自愈。

## 4. §②-1-4 处置候选评估（不自拍，呈主理人裁）

### 候选 (a) 补入 `vae_backfill_closure`（`VAEDecode` 入 `VAE_CONSUMED_CLASSES`）

- **改哪个函数/哪几行**：`cond_split.py:63` `VAE_CONSUMED_CLASSES` 增 `"VAEDecode"` 一行（`vae_backfill_closure` :176 本体零动，表驱动）。`split_rules.py` 零动。
- **影响哪些模板（实测模拟）**：全 20 枚生产模板逐枚模拟（verify3.py）——**18 枚新增 `119` 豁免**（`video_minimax_h3`、edit 族 5 枚、int8、r2v、t2v、veda 等现 `exempt=[]` 者），仅 lift 族 3 枚、multiframe_reference、selflift 族 4 枚已豁免者无新增；i2v 两枚新增 `11` 豁免。**波及面 = 18/20，非仅三枚。**
- **能否清零**：i2v —— **不能**。`11` 的豁免只作用于 strip 腿（split_gateway.py:3632），而 `11` 已被 `build_dv` 按 `t_members` 摘除；strip 腿 `dg.pop(nid)` 对已不存在的节点无操作。纯 `build_dv` 产物 `10.vae->11` 仍悬空。t2v —— strip 后本已 `[]`，豁免使 `119` 留 D 图（但 `122` 仍被 strip 摘除、`vae->119` 边清线，仍 `[]`）；纯产物仍 `['122.vae->119']`。
- **权重/内存代价**：18 枚 D 图新增 `119`（`minimax_h3_video_vae_int8_convrot.safetensors`）留存——VAE 权重在 D 宿主额外驻留/加载；i2v 的 `11` 豁免无实际保留效果（已被 `build_dv` 摘除）。VAE 权重文件大小本轮未实测（未读宿主 models 目录，零进程探测面内不取），代价量级呈裁时另测。
- **禁动面**：不触 `split_rules.py`、不触 `docs/`；`cond_split.py` :63 表行属候选写面（票 §②-2 已预登记）。但**单独 (a) 清不了 i2v 悬空**，须与 `build_dv`/`_t_member_ids` 侧联动（`11` 的 T 闭包吸走才是 i2v 根因），联动面超出票 §②-2 预登记。

### 候选 (b) strip 腿豁免（`11`/`119`/`10`/`122` 不被 strip）

- **改哪个函数/哪几行**：`split_gateway.py:310` `DV_STRIP` 减编号（改基线常量，注释 :3631 明示“`DV_STRIP` 常量基线面值零动（判据对账面）”——改动即动判据对账面）；或 strip 腿 :3632-3639 加显式豁免集。
- **影响哪些模板**：`11` 仅 i2v 两枚存在（全图普查：`11` 在 20 枚生产模板中仅 i2v 两枚为 VAELoader，其余 18 枚无 `11` 节点——编号豁免在其他模板无操作）；`119` 20 枚全有（VAELoader）但豁免只保 strip 腿，`122` 仍被摘除 → 边清线，悬空面不因 `119` 豁免而变；`10`/`122`（VAEDecode）豁免则 **V 段解码职责泄漏进 D 图**——`122` 是 `build_b`（split_graphs.py:137-171）解码图的 keep 集核心（:147），`10` 同理（i2v 的 V 段解码入口）。D 图留 VAEDecode = 解码在 D 宿主执行，与三段流水（T→D 采样→V 解码）分工冲突。且 `11`/`119` 已被 `build_dv` 摘除，strip 腿豁免对它们是 no-op。
- **能否清零**：i2v 需豁免 `11`（strip 腿豁免救不了 `build_dv` 摘除，见 (a)）；t2v 豁免 `119` 无效（`122` 摘除即自愈）；豁免 `122` 能清纯产物悬空但代价 = 解码职责泄漏。**单独 (b) 不能清零 i2v。**
- **解码侧职责泄漏面**：若豁免 `10`/`122`，D 图承担 VAEDecode + CreateVideo 前段，V 段（build_b）重复解码；D 宿主显存多担 VAE 解码。**禁动面**：`split_graphs.py:53` `DECODE_SIDE` 属候选写面预登记，但改 `DECODE_SIDE` 会同时影响 `build_a`（split_graphs.py:91）与 `DV_STRIP`——双腿波及，需另行定谳。

### 候选 (c) 锚点扩面（`resolve_split_anchors` 扩 `vae_targets` 等）

- **改哪个函数/哪几行**：`cond_split.py:94` `resolve_split_anchors` 返回集扩键（如 `vae_targets` = 消费 producer `vae` 供给的边集），`build_dv` :251 消费该键重接/保边。
- **影响面（实测）**：`resolve_split_anchors` 全仓调用点仅 3 处（cond_split.py:220 `build_t`、:252 `build_dv`、split_gateway.py:3566 三段腿一次解析）——**调用面闭集小**。但 `build_t`/`build_dv` 均 `anchors or resolve_split_anchors(graph)`，扩键须两腿同步消费，否则 `build_t` 侧 `vae` pop 语义（:227-230）与 `build_dv` 侧保边冲突。锚点扩面是**机制级**改动：`vae` 供给边目前只在 `_t_member_ids` 例外下钻（:159）与 `build_t` pop（:227-230）两处处理，扩键后须定谳“`vae` 供给边在 D 图保还是重接至 900x 注入”——**注入新节点超出票 §②-2 射程闭集**（刀 C 裁定已明示注入案不立行）。
- **能否清零**：机制上可（`11`/`119` 供给边纳入锚点后 `build_dv` 保边或重接），但**未定谳保/重接二选一**，且 `11` 的 T 闭包吸走须同步处理（`_t_member_ids` 例外下钻 vs D 图保边互斥）。**禁动面**：`cond_split.py` :94/:251 属候选写面预登记；`resolve_split_anchors` 是 T/D 两腿共用入口，扩键属**禁动面评估项**（票 §②-1-3 明列“锚点扩面 → `resolve_split_anchors` 禁动面评估”）——本轮定谳：扩键本身不触 `split_rules.py`，但触两腿共用面，**须主理人裁定保/重接口径后才可施工**。

### 呈裁表（三候选利害·不自拍）

| 候选 | 清 i2v `10.vae->11` | 清 t2v 纯产物 `122.vae->119` | 波及模板 | 代价 | 禁动面 |
|---|---|---|---|---|---|
| (a) `VAE_CONSUMED_CLASSES` 增 `VAEDecode`（cond_split.py:63） | ✗（`11` 已被 `build_dv` 按 t_members 摘除，strip 豁免救不了） | ✗（纯产物仍悬空；strip 后本已 `[]`） | 18/20 新增 `119` 豁免 | 18 枚 D 图 VAE 权重额外留存 | 不触 split_rules.py；须联动 `_t_member_ids`/`build_dv` 才清 i2v，超出 §②-2 预登记 |
| (b) strip 腿豁免（split_gateway.py:310 / :3632） | ✗（同上） | 豁免 `122` 可清但解码职责泄漏进 D 图 | `11` 仅 i2v 两枚；`119` 20 枚豁免无边效果；改 `DECODE_SIDE` 双腿波及 | D 宿主多担 VAE 解码显存、V 段重复 | 动 `DV_STRIP` 基线面值（:3631 判据对账面明示零动）；`DECODE_SIDE` 改动波及 `build_a` |
| (c) 锚点扩面（cond_split.py:94 + :251） | 机制可，需定谳保/重接 + 同步处理 T 闭包吸走 | 机制可 | 调用面闭集 3 处，但 T/D 两腿须同步消费 | 机制级改动；保边则 `11`/`119` 双图留存（权重代价），重接则须注入 900x 节点（超出 §②-2 射程、刀 C 注入案已裁不立行） | 不触 split_rules.py；触两腿共用入口，须裁口径 |

**本席不拍处置方向。** 三候选单独均不能清零 i2v 残留悬空（根因是 `11` 被 `_t_member_ids` 例外下钻入 T 成员而 `build_dv` 无对应保边机制）；t2v 在岗 strip 腿后已自愈，纯 `build_dv` 悬空是否需清零（验收①口径“旁路版 `build_dv` 产物”）须主理人按实测分化裁定。呈裁项：① i2v 清零是否以“`_t_member_ids` 例外下钻豁免 `11` 出 T 成员”或“`build_dv` 保 `vae` 供给边”新机制另裁（超出本票 §②-2 预登记）；② t2v 纯产物悬空是否算验收①必清（在岗 strip 腿已自愈）；③ 候选 (a) 的 18/20 波及是否接受。

## 5. 零落盘/纪律自证

- `git diff --stat` 空（开工与收工两次核验）；`git status --short -- gateway/ tests/` 空。未跟踪落盘仅 `.scratch/TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1/`（探测脚本 + stdout + verify_out.json）与本回执 `.collab/returns/engineer/RTN-TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-verify.md`。
- 零进程操作：零 taskkill／零杀 pid／零启 bat／零重启宿主；未向任何宿主端口发请求（只读探测 GET 亦未执行——本地现算已足够，无需现网探测）。
- 未 commit，未施工，未并发处理其他票。停手呈裁。

## 6. 主理人裁定回写（2026-12-24）

1. **i2v 处置：豁免供给节点出 T 成员**（用户裁定·推荐案）。供给节点（VAELoader）在 D 图另有消费者（VAEDecode）时不吸入 T 成员，供给节点双图留存。机制细节（与 build_t 的 keep-set / build_dv 的 exclude-set 双用如何协同、build_t 的 vae pop 语义是否使 T 图不需该节点）由施工席现读 `cond_split.py` 全文后在施工回执定谳；若定谳发现「出 T 成员」与「双图留存」冲突，停手上报，不得静默改机制。
2. **t2v 口径：不算必清**（用户裁定）。验收①改口径为「strip 腿后产物 `validate_quiet` 返回 `[]`」；t2v 在岗 strip 腿后已自愈，满足；必修面只剩 i2v 两枚。
3. **候选 (a)：不增**（用户裁定）。`VAE_CONSUMED_CLASSES` 表零动，18/20 枚波及不接受。
- 本回执尾段 append，仅记录裁定，不改既有验证内容。

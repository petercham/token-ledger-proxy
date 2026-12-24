# 回流件：H3 `build_dv` 基线悬空（i2v 供给节点双图留存）施工

- 票 ID：`TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1`
- 回流类型：**完成**
- 席位：工程师席 `h3dangling-eng`
- 开工 / 收工 HEAD：`c2e1abd`（与派发所书一致；施工未 commit，工作面仅两文件改动）
- G-4：全程零 taskkill / 零杀 pid / 零启现网 bat / 零重启宿主；未向任何宿主端口发请求（只读现读 + 宿主解释器本地导入现算）。探测脚本落 `.scratch/TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1/probe_dual.py`，未入 `gateway/`、`tests/`。

## 1. 机制定谳（施工前现读·冲突核查）

### 1.1 T 图 producer 失去 `vae` 边是否真 400 —— **真 400**

- 宿主 schema 现读：`comfy_extras/nodes_minimax_h3.py:127-147` `MiniMaxH3ImageToVideo.define_schema` 中 `io.Vae.Input("vae")` **无 `optional=True`**，`execute(cls, clip, vae, ...)` 位置必填；对照 `MiniMaxH3UnifiedToVideo`（`custom_nodes/ComfyUI-Roundabout/nodes.py:100`）与 `MiniMaxH3ReferenceToVideo`（`nodes_minimax_h3.py:254`）的 `vae` 均 `optional=True`——`VAE_REQUIRED_PRODUCERS = {"MiniMaxH3ImageToVideo"}` 的唯一性正是此 schema 事实。
- 宿主校验段现读：`execution.py` `validate_inputs`（:912-925 邻域）对 `input_category == "required"` 且 `x not in inputs` 记 `required_input_missing` / “Required input is missing”，提交拒绝（400 形制）。现役 `build_t` :231-236 自足律对 T 外入边 `pop` 键——`11` 出 T 成员后 `104.vae` 必被清线 → T 图提交 `required_input_missing`。
- **结论**：字面「供给节点出 T 成员」与 `build_t` 自足律 / pop 语义冲突，必致 T 图 400。禁静默改机制、禁改 `build_t` :227-230 pop 语义、禁动 `VAE_REQUIRED_PRODUCERS` 表值（派发禁动面已定）。裁定的「供给节点双图留存」唯一自洽实现＝**T 图保留例外下钻（`_t_member_ids` / `build_t` 逐字零动），DV 图按边集判据补回一份供给节点**——keep/exclude 互补结构不动，补回只作用于 `build_dv` 的 exclude 结果面。

### 1.2 豁免判据口径（边数据驱动·零认死）

`build_dv` 中：仅当 producer 类 ∈ `VAE_REQUIRED_PRODUCERS` 且其 `vae` / `audio_vae` 入边供给节点 `src` ∈ `t_members`，且 `src` 的消费边集中存在非 T 成员消费者（`_edge_consumers(graph, src, 0)` 中 `nid ∉ t_members`），才把 `src` 补回 DV 图（`_clone` 原节点逐字）。消费者全在 T 侧 → 不补回 → T 单图现势零变。判据只用「消费者是否在 t_members」边集，不认消费者类名（实测 i2v 两枚消费者为 `VAEDecode` `10`，t2v 为 `VAEDecode` `122`，均 ∉ t_members）。

### 1.3 双图留存实测（宿主解释器现算·§2 全表）

三枚 ImageToVideo 模板：供给节点在 T 图与 DV 图各一份（T 图 `vae` 边保全、`T_q=[]`；DV 图 strip 腿后 `strip_q=[]`）；其余 17 枚生产模板 `restored=[]` 恒等（producer ∉ `VAE_REQUIRED_PRODUCERS`，补回臂不触发）。

## 2. 施工面（diff 闭集）

| 文件 | 改动 |
|---|---|
| `gateway/plugins/comfy_split/cond_split.py` | `build_dv` :251 邻域：`t_members` 局部化 + 供给节点双图留存补回块（+17/-2 行）；`_t_member_ids` / `build_t` / `vae_backfill_closure` / 两表值逐字零动 |
| `tests/selftest_comfy_split_parity.py` | PINNED `cond_split.py` 钉滚更 `7ad97257…→c2b52b9de6506b02aa99c520ca89fd218e7d2e52`（raw/norm 双态现算一致）＋新增 P6 行为夹具格（合成 ImageToVideo 形制图：DV 零悬空＋T 图 `vae` 边保全＋消费者全 T 侧不补回） |

禁动面核验：`git diff` 对 `split_rules.py` / `split_gateway.py` / `split_graphs.py` = 0 行；`VAE_CONSUMED_CLASSES` / `VAE_REQUIRED_PRODUCERS` 表值零动；`plugin_declaration.json`、`docs/` 零触；strip 腿与 `DV_STRIP` 零动。

## 3. 验收自跑读数

### 3.1 全 22 枚 strip 腿后产物（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`，`COMFY_ROOT=C:/Work/ComfyUI-cu130/ComfyUI`，方法与验证回执 §0 一致：现算 `resolve_split_anchors → build_t / build_dv` + 逐字模拟 strip 腿 `gone = DV_STRIP − vae_backfill_closure` 摘除清线 → `validate_quiet`）

- 两枚图像档（`image_minimax_h3_t2i.json` / `image_p_h3_image.json`）：锚点炸，不适用（与验证回执 §1.1 恒等）。
- 20 枚可拆生产模板：**strip 后全部 `validate_quiet = []`**，其中 i2v 两枚由施工前 `['10.vae->11']` 清零；t2v 恒 `[]`；其余 17 枚恒 `[]`。`BAD=0`。
- T 图实测：三枚 ImageToVideo `T_vae=True`（`vae` 边保全）且 `T_q=[]`；其余 17 枚 `T_vae=False`（pop 现语义逐字）且 `T_q=[]`。

### 3.2 自测两册

- `python tests/selftest_comfy_split_parity.py`：**74 passed, 0 failed**（含 P6 新格 `P6_DUAL_OK`、P1 `cond_split.py` 新钉命中）。
- `python tests/selftest_bridgecid_gateface.py`：**11 passed, 0 failed**。
- `git diff --stat`：仅 `gateway/plugins/comfy_split/cond_split.py` + `tests/selftest_comfy_split_parity.py` 两文件。

## 4. 未决 / 呈报项

- 施工未 commit，停手上报主理人；换码装载走四段部署另闸。
- 机制冲突事实已定谳并落 §1：裁定「豁免出 T 成员」按双图留存实现（DV 侧补回、T 侧保留），非字面出 T 成员；若主理人坚持字面出 T 成员口径，须另裁 `build_t` 自足律 / pop 语义放行面（本票禁动面已排除）。

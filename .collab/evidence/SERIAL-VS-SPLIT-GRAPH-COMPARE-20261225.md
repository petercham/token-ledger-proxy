# 串行整图 vs 分段三段实际投宿主图：留存与逐节点对拍（2026-12-25）

- 执行席：serial-vs-split-graph-compare（只读调查席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V）
- 纪律：只读，零改代码/配置、零重启、零杀进程、零提交 prompt、零生成、零使用 key；唯一可写＝留存目录 `.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/` 与本报告。取证仅 GET `/history/<id>`、`/system_stats` 与现读文件/日志行。
- 对比对象：串行基线 prompt_id `43c0e195587f4b18afa908ae5c7c89bd`（kind_task passthrough、legs `[["full",1101]]`、lat_s 59.1、产物 `audio_minimax_music3_00034.flac` 65.190023 s）vs 分段 VERIFY7 prompt_id `24ba9756338c4e6f9aa0b14844275675`（legs `[["T",2001],["D",1101],["B",3001]]`、lat_s 76.3、产物 `audio_minimax_music3_00032.flac` 31.277279 s）。

## 结论（一句话）

**图面不存在不合理改动：串行图与分段三图全部差异可逐条归入预期形制（段间搬运桥 / 探针注入 / 标量改写 / 节点段切分），D 图除桥、探针、seconds 改写外与串行图逐值相同；conditioning 搬运链为原生 safetensors 直存直读 + 网关 `shutil.copyfile` 原样搬运，无重序列化、无 scale/offset 注入；漂移二分结论为 (A) 图面与搬运均保真，时长/曲调分叉来自 TE 自回归在两宿主上 logits 分叉导致 hidden_frames 序列不同（环境面清单见 §5，本报告不定谳根因）。**

---

## 1. 留存清单

留存目录：`.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/`

| 文件 | 字节数 | sha256 | 来源 |
|---|---|---|---|
| `serial_graph.json` | 2498 | `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f` | 逐字节拷贝自 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`（拷贝前 sha256 已核与任务给定一致）；另以 1101 history `3cfac95b-19e1-4d7d-97a4-08e7377689c6` 的 prompt[2] 提取 `serial_from_history.json`（2348 字节）对拍：与 submit_graph 的 prompt 字典**逐节点相等**（含节点 15 seconds 连线 `["13",1]`） |
| `split_T_graph.json` | 1531 | `4fbd1e553afd94f955f4bd399d9b645f22d15bac0d4e4fc17c13e5f5c8960f45` | **宿主 history 实测**：GET `http://127.0.0.1:2001/history/ee8fd33f-60ba-4454-bf4a-1dc36563a398`（HTTP 200，1993 字节）取 prompt[2] 提取；原始响应留存为 `host_history_2001_T.json` |
| `split_D_graph_rebuilt.json` | 1290 | `829e5acbf3c76903aa33e9ca7f860c220ed84d70c9957064504e495ee077cea7` | **重建**（见下）：1101 history 现读为空对象 `{}`（2 字节），D 腿宿主 prompt_id `a9e28664-7a2f-481a-a11e-835f98e25bfc` 条目已被后续宿主重启清空（串行基线证据 §五/VERIFY7 证据 §4 注已记 13239 `[start]` 重启锚）；按现码从串行图确定性重建，见 §1.1 |
| `split_B_graph.json` | 975 | `fbb53740f76c58b8bcdc5ba1fea8ba69c0518eb35d483d5b174b4d8efb75ba77` | **宿主 history 实测**：GET `http://127.0.0.1:3001/history/fadba2bb-4113-45f8-a7e2-7960d4e64d60`（HTTP 200，1487 字节）取 prompt[2] 提取；原始响应留存为 `host_history_3001_B.json` |

### 1.1 D 图重建依据与核对

- 重建链（现码，HEAD `ba3fe8e`）：`split_gateway.py:3839-3858` `run_generic_tsplit`：`apply_a(g, recipe, a_path)` → `apply_cond_d(ag0, recipe, emb_names)` → `_rewrite_scalar_edges(dg, scalar_rewrites, _shape_edges)`（seconds 连线→字面量）→ `rewrite_arch_suffix(dg, _host_sm(...))`。本席以 import 现码 `split_rules` 实际执行：
  - 配方：`data/comfy-split-leg/split_recipes/276c925f3487d03e.json`（cond closure/carve `["7","10","13"]`、refs positive=`["13",0]` / negative=`["10",0]`、sampler `"9"`、shape.edges `[{node:"15", input:"seconds", src:"13", src_index:1}]`、save_id `9001` / load_id `9002`、a_strip `["8","12","35","42","43"]`）。
  - `a_path = "Latent/facade_24ba9756338c_ab"`（`_ab_bridge_paths` :2395-2414）；`emb_names = {positive: facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors, negative: ..._neg.safetensors}`（`_COND_EMBED_PREFIX` :3320 ＋ VERIFY7 证据 §5 锚点②）。
  - `rewrite_arch_suffix(dg, "sm89")` 实测恒等返回（图内无 `*SM\d{2,3}` 后缀类名），D 图零架构改写。
  - 重建后 `seconds` 注入字面量 `31.28`（探针读回值）。
- **重建方法验证（控制实验）**：同一套 `apply_cond_t` ＋ 探针注入 `9121 value=["13",1]` 重建的 T 图与 2001 history 实测 T 图**逐节点相等**（Python `==` True，含 `_meta.title`），证明重建链与宿主实际投图同源；据此 D 图重建可信度同级。
- **D 图与 history 残留面值核对**（VERIFY7 证据 §5 锚点②，宿主 history 当时实测）：节点 15 `{"batch_size": 1, "seconds": 31.28}` 字面量 ✓ 与重建一致；`9111/9112 ConditioningLoader` 加载 `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors` ✓ 与重建一致；`9001 SaveLatent` 落 `facade_24ba9756338c_ab_00001_.latent`（filename 含网关 prompt_id 前缀 `24ba9756338c`）✓ 与重建的 `filename_prefix` 一致。
- **缺口如实报**：1101 D 腿 history 条目已灭失，D 图为重建件（文件名带 `_rebuilt` 后缀）；重建未覆盖面：无（重建后逐节点面值与 VERIFY7 证据三锚点全部对上；`rewrite_arch_suffix` 恒等已实测）。

### 1.2 节点清单（id + class_type）

| 图 | 节点 id → class_type |
|---|---|
| 串行（11 节点） | 6 UNETLoader；7 CLIPLoader；8 VAELoader；9 KSampler；10 ConditioningZeroOut；12 VAEDecodeAudio；13 MiniMaxMusic3TextEncode；15 EmptyMiniMaxMusic3LatentAudio；35 SaveAudio；42 VAEDecodeAudioTiled；43 ComfySwitchNode |
| T（6 节点） | 7 CLIPLoader；10 ConditioningZeroOut；13 MiniMaxMusic3TextEncode；9101 SaveConditioning（负）；9102 SaveConditioning（正）；9121 SaveScalarProbe |
| D 重建（6 节点） | 6 UNETLoader；9 KSampler；15 EmptyMiniMaxMusic3LatentAudio；9001 SaveLatent；9111 ConditioningLoader（负）；9112 ConditioningLoader（正） |
| B（6 节点） | 8 VAELoader；12 VAEDecodeAudio；35 SaveAudio；42 VAEDecodeAudioTiled；43 ComfySwitchNode；9002 LoadLatent |

---

## 2. 逐节点对拍表

差异类型：① 段间搬运（Save/LoadConditioning、SaveLatent/LoadLatent 桥）；② 探针注入（912<n>）；③ 标量改写（节点 15 seconds 由连线/字面量 → T 腿读回值）；④ 字面量值变化；⑤ 节点缺席/新增；⑥ 无差异。

| 节点 | 输入 | 串行图 | 分段对应图 | 差异类型 |
|---|---|---|---|---|
| 13 | clip | `["7", 0]` | T：`["7", 0]` | ⑥ |
| 13 | caption | `upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass` | T：逐字相同 | ⑥ |
| 13 | lyrics | 8 行歌词（逐字） | T：逐字相同 | ⑥ |
| 13 | seed | `0` | T：`0` | ⑥ |
| 13 | max_duration | `120.0` | T：`120.0` | ⑥ |
| 13 | cfg_scale | `1.7` | T：`1.7` | ⑥ |
| 13 | top_k | `50` | T：`50` | ⑥ |
| 9 | model | `["6", 0]` | D：`["6", 0]` | ⑥ |
| 9 | positive | `["13", 0]` | D：`["9112", 0]` | ① ConditioningLoader 9112 |
| 9 | negative | `["10", 0]` | D：`["9111", 0]` | ① ConditioningLoader 9111 |
| 9 | latent_image | `["15", 0]` | D：`["15", 0]` | ⑥ |
| 9 | seed | `0` | D：`0` | ⑥ |
| 9 | steps | `30` | D：`30` | ⑥ |
| 9 | cfg | `1.7` | D：`1.7` | ⑥ |
| 9 | sampler_name | `euler` | D：`euler` | ⑥ |
| 9 | scheduler | `simple` | D：`simple` | ⑥ |
| 9 | denoise | `1.0` | D：`1.0` | ⑥ |
| 15 | seconds | **`["13", 1]`（连线）** | D：`31.28`（字面量） | ③ 标量改写 |
| 15 | batch_size | `1` | D：`1` | ⑥ |
| 12 | samples | `["9", 0]` | B：`["9002", 0]` | ① LoadLatent 9002 |
| 12 | vae | `["8", 0]` | B：`["8", 0]` | ⑥ |
| 42 | samples | `["9", 0]` | B：`["9002", 0]` | ① LoadLatent 9002 |
| 42 | vae | `["8", 0]` | B：`["8", 0]` | ⑥ |
| 42 | tile_size / overlap | `1536` / `64` | B：`1536` / `64` | ⑥ |
| 43 | on_false / on_true / switch | `["12",0]` / `["42",0]` / `false` | B：逐值相同 | ⑥ |
| 35 | audio / filename_prefix | `["43", 0]` / `audio/audio_minimax_music3` | B：逐值相同 | ⑥ |
| 6 | unet_name / weight_dtype | `minimax_music3_dit_fp16.safetensors` / `default` | D：逐值相同 | ⑥ |
| 7 | clip_name / type / device | `minimax_music3_text_encoder_pruned_int8_convrot.safetensors` / `minimax` / `default` | T：逐值相同 | ⑥ |
| 8 | vae_name | `minimax_music3_dav.safetensors` | B：逐值相同 | ⑥ |
| 10 | conditioning | `["13", 0]` | T：`["13", 0]` | ⑥ |
| 9101/9102（T 新增） | conditioning / filename_prefix | —（缺席） | 9101 `["10",0]` / `conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg`；9102 `["13",0]` / `conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts` | ①＋⑤ SaveConditioning 桥 |
| 9121（T 新增） | value | —（缺席） | `["13", 1]` | ② 探针注入（history 实测 outputs `{"9121": {"scalar": [31.28]}}`） |
| 9111/9112（D 新增） | conditioning_name | —（缺席） | 9111 `facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors`；9112 `..._pos.safetensors` | ①＋⑤ ConditioningLoader 桥 |
| 9001（D 新增） | samples / filename_prefix | —（缺席） | `["9", 0]` / `Latent\facade_24ba9756338c_ab` | ①＋⑤ SaveLatent 桥 |
| 9002（B 新增） | latent | —（缺席） | `facade_24ba9756338c_ab_00001_.latent` | ①＋⑤ LoadLatent 桥 |
| 段切分缺席 | 串行节点在异段图缺席 | 6/9/15/9001/911x 仅 D；7/10/13/910x/9121 仅 T；8/12/35/42/43/9002 仅 B | — | ⑤ 节点缺席/新增（段切分本身） |

**逐项核查结论：**
- 节点 13 六项入参（caption、lyrics、seed、max_duration、cfg_scale、top_k）串行图与 T 图**逐字相同**（Python 全图比对零 DIFF；T 图亦与重建图相等）。
- 节点 9 seed/steps/cfg/sampler/scheduler/denoise 串行图与 D 图**逐字相同**；model/latent_image 连线同源。
- 节点 15 seconds 在串行图为**连线 `["13", 1]`**（非字面量；`120.0` 是节点 13 的 `max_duration` 上限，与节点 15 无直接字面量关系——勘正口径成立）；D 图为字面量 `31.28`（T 腿 9121 探针读回值），属 ③ 标量改写预期形制。
- D 图与串行图除桥节点（9001/9111/9112）、标量改写（15.seconds）外**无任何隐性改动**：程序化全量比对仅报 3 处 DIFF（9.positive、9.negative、15.seconds），batch_size、denoise、latent 尺寸、conditioning 连线方向、node class 均零变化；`rewrite_arch_suffix` 对 D 图恒等（无 SM 后缀类名）。

---

## 3. 差异分类汇总

| 类型 | 数量 | 判定 |
|---|---|---|
| ① 段间搬运（桥节点＋入边重接） | 桥节点 6 枚（9101/9102/9111/9112/9001/9002）＋重接入边 4 根（9.positive/negative、12.samples、42.samples） | 预期形制 |
| ② 探针注入 | 9121 一枚 | 预期形制 |
| ③ 标量改写 | 15.seconds 一处 | 预期形制 |
| ④ 字面量值变化 | **0** | — |
| ⑤ 节点缺席/新增（段切分） | T/D/B 各取串行图子集＋桥节点 | 预期形制 |
| ⑥ 无差异 | 其余全部输入 | — |
| **不合理项** | **0** | — |

---

## 4. conditioning 搬运保真度与 D 腿连线方向（追加必查面）

### 4.1 搬运链（网关侧，现码）

`split_gateway.py:3726-3810`（`run_generic_tsplit` 未命中路）：

1. T 图经 `apply_cond_t` 注入 9101（吃 `["10",0]` 负）/9102（吃 `["13",0]` 正），`filename_prefix` 形制 `conditioning/facade_cfp_<fp>_ts[_neg]`。
2. T 腿执行后，网关按推定名律读 `COMFY_OUT/conditioning/<base>_00001_.safetensors`（`os.path.isfile` 恰一次点验），`shutil.copyfile(src, EMBEDS/<emb>)` **整文件字节拷贝**到 `models/embeddings/facade_cfp_<fp>_{neg,pos}.safetensors`（:3804-3809）；随后再 `shutil.copyfile` 至 cond_cache 保温根（:3817-3822）。
3. D 图经 `apply_cond_d`（`split_rules.py:1335-1355`）注入 9111/9112 `ConditioningLoader`，唯一输入 `conditioning_name` = embeddings 面值文件名；KSampler `positive ← [9112,0]`、`negative ← [9111,0]`。

**全链无重序列化**：搬运两跳均为 `shutil.copyfile`（字节级），文件内容只由 T 宿主 `SaveConditioning` 写一次；缓存命中路亦为 `shutil.copyfile`（:3694）。

### 4.2 宿主侧序列化保真（`C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras\nodes_cond.py`）

- `SaveConditioning.execute`（:115 起）：`safetensors.torch.save_file({k: v.detach().to("cpu", copy=True).contiguous() ...}, metadata={"conditioning_options": json.dumps(values)})`——tensor 原 dtype 原样写入（无 dtype 转换、无缩放），options 中标量值进 JSON metadata、tensor 进 safetensors 主体。
- `ConditioningLoader.execute`（:67 起）：`comfy.utils.load_torch_file(..., safe_load=True, return_metadata=True)`，`sd.pop("conditioning")` ＋ 按 `conditioning_options` metadata 还原 options（列表/嵌套 dict 逐键还原）。单输入 `conditioning_name`（Combo 枚举），**无 scale/offset/任何变换参数**。
- T 腿 `SaveConditioning` inputs（9101/9102）与 D 腿 `ConditioningLoader` inputs（9111/9112）一一对应：9101（负，`["10",0]`）↔ 9111（`..._neg.safetensors`）、9102（正，`["13",0]`）↔ 9112（`..._pos.safetensors`）；文件名由网关推定名律在两侧同一 `emb_names` 字典下生成，无人工对号空间。
- 落盘件现况：`data/comfy-split-leg/cache/cond_cache/facade_cfp_2a89b75336ee5c5e6e48dbae_{pos,neg}.safetensors` 各 51,249,386 字节（mtime 2026-12-25 15:23，VERIFY7 提交时刻），index 条目 `bytes: 102498772`（两件之和）＋ `scalars: {"15.seconds": 31.28}`；收口清理后 `models/embeddings/` 与 `output/conditioning/` 下 2a89 瞬时件已按设计清除（现查零命中，属预期收口行为，非搬运缺失）。

### 4.3 D 腿 conditioning 连线方向

D 图（重建）KSampler 三根入边逐根对拍：

| 入边 | 串行图 | D 图 | 判定 |
|---|---|---|---|
| `positive` | `["13", 0]` | `["9112", 0]` | 正确：9112 为正 ConditioningLoader（`_pos` 件），源头 9102 吃 `["13",0]` |
| `negative` | `["10", 0]` | `["9111", 0]` | 正确：9111 为负 ConditioningLoader（`_neg` 件），源头 9101 吃 `["10",0]`（ConditioningZeroOut 输出） |
| `latent_image` | `["15", 0]` | `["15", 0]` | 正确：未动 |

无正负颠倒、无误接其他输入、无 ConditioningZeroOut 顺序问题（ZeroOut 仍在 T 图内、负件源头唯一）。

### 4.4 分叉源头二分判据

**结论：(A) 图面与搬运均保真，漂移全部来自 TE 自回归在两宿主上 logits 分叉导致 hidden_frames 序列不同。**

支持证据：
1. T 图与串行图节点 13 入参六项逐字相同（§2），TE 输入面零差异——唯一变量是执行宿主（2001 sm120 PRO 5000 vs 1101 sm89 RTX 4090）。
2. D 图除桥/探针/seconds 改写外与串行图逐值相同（§2 程序化全量比对仅 3 处预期 DIFF），DiT 采样面零差异。
3. conditioning 搬运为 safetensors 原 dtype 直存直读＋网关字节级 `copyfile`，无重序列化、无变换参数（§4.1-4.2）；D 腿正负连线方向正确（§4.3）。
4. TE 自回归停步帧数实测分叉：2001 T 腿 AR 末值帧 **784**（`c2001-console.log` 行 10654，`Prompt executed in 59.26 seconds` 行 10656）vs 1101 串行 AR 末值帧 **1632**（`c1101-console.log` 行 19671，`Prompt executed in 57.51 seconds` 行 19716）；seconds 读回 31.28 vs 连线派生约 65.26 s——分叉发生在 TE 自回归 logits 层面（同一 seed=0、同一输入），不在图面或搬运层。两宿主 TE 模型加载行逐字一致（`Model MiniMaxMusic3TEModel prepared for dynamic VRAM loading. 8758MB Staged. 0 patches attached. Force pre-loaded 154 weights: 674 KB.`：c2001 行 9294、c1101 行 13555），排除模型文件/权重差异。
5. 无 (B) 类条目：图面与搬运层未发现任何不保真项。

---

## 5. 执行环境差异清单（仅差异清单，不定谳根因）

| 面 | 1101（串行 full / D） | 2001（T） | 3001（V/B） | 来源 |
|---|---|---|---|---|
| GPU | RTX 4090（sm89，VRAM 24564 MB） | RTX PRO 5000 72GB Blackwell（sm120，VRAM 73138 MB） | 同 2001 | `start_comfyui.bat`（`venv_cu130_sm89`）/`start_comfyui_tv.bat`（`venv_cu130_sm120`）；`c1101-console.log` 行 15/18；`c2001-console.log` 行 15/18；GET `/system_stats` |
| venv | `venv_cu130_sm89` | `venv_cu130_sm120` | `venv_cu130_sm120` | 启动脚本命令行 |
| Python / torch | 3.13.11 / 2.13.0+cu130（实跑读回） | 3.13.11 / 2.13.0+cu130（实跑读回） | 3.13.11 / ComfyUI 0.44.2（日志行 21-22） | `c1101-console.log` 行 29-30；`c2001-console.log` 行 28-29；两 venv `python -c "import torch"` 只读读回 |
| ComfyUI 版本 | 0.44.2 | 0.44.2 | 0.44.2 | 各 console 日志头 |
| 启动参数 | `--listen 127.0.0.1 --port 1101 --auto-launch --preview-method auto --cuda-malloc --use-ck-attention` | `--listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12` | `--listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12` | `start_comfyui.bat` / `start_comfyui_tv.bat` / `start_comfyui_vae.bat` 命令行 |
| attention 后端 | `--use-ck-attention`；comfy_kitchen `cuda` 后端在册（行 13） | `--use-ck-attention`；comfy_kitchen `cuda` 后端在册（行 9） | `--use-ck-attention` | 启动脚本＋各 console 日志头（`Found comfy_kitchen backend cuda:`） |
| TE 模型加载 | `Model MiniMaxMusic3TEModel prepared for dynamic VRAM loading. 8758MB Staged. 0 patches attached. Force pre-loaded 154 weights: 674 KB.`（行 13555） | 逐字相同（行 9294） | 不涉及（B 图无 TE） | 各 console 日志 grep |
| DiT 模型加载 | `Model MiniMaxMusic3 prepared for dynamic VRAM loading. 4685MB Staged. 0 patches attached. Force pre-loaded 73 weights: 580 KB.`（行 13586） | 不涉及（T 图无 DiT） | 不涉及 | `c1101-console.log` |
| 模型权重文件 | 节点 7 同名 `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（`gateway/models/text_encoders/`，storage policy 行逐字一致：c2001 行 9291、c1101 行 13552） | 同左 | — | 节点 inputs ＋ console 日志 |
| int8_convrot / bf16 相关行 | comfy_kitchen 能力面含 `dequantize_int8_convrot_weight` 等（行 13）；无任务期 bf16/int8 专项日志行（查不到） | 能力面含同族 `dequantize_int8_convrot_weight`（行 9）；无任务期专项日志行（查不到） | — | 各 console 日志 grep |
| 其余 | `prepared for dynamic VRAM` / `Staged` 行两宿主 TE 逐字一致；`--highvram` 仅 3001；`--vram-headroom 12` 仅 2001/3001 | 同左 | 同左 | 启动脚本＋日志 |

环境面除 GPU 架构（sm89 vs sm120）与 VRAM 规模外，软件栈版本（Python/torch/ComfyUI）、TE 权重文件、模型加载日志、attention 参数均同源；`--highvram` / `--vram-headroom` 差异仅落在 3001（B 腿）与 2001 的显存调度面，不触及 T 腿 TE 计算路径的任何入参。**根因裁定不在本报告射程**（按派单：环境面只列差异清单）。

---

## 6. 自证

- 零提交/零生成/零 key：全程仅 GET `/history/<id>`（4 次，含 1101 D 腿空响应）与 `/system_stats`（3 次）＋只读文件/日志/venv 版本读回；未发任何 POST、未重启、未改任何文件（除留存目录与本报告）。
- 留存字节数已 Bash `wc`/Python `os.path.getsize` 验算（见 §1 表）；串行图 sha256 与任务给定 `1d7d4574…f0f` 一致；T 图重建控制实验与 history 实测逐节点相等。
- 缺口：1101 D 腿 history 条目灭失，D 图为重建件（`split_D_graph_rebuilt.json`），重建依据与核对见 §1.1。

# TE 权重量化供给与跟进时序定谳（只读）

- 定谳席：架构席（te-weight-quant-timing-arch）
- 核查仓：`C:\Work\ComfyUI-cu130\ComfyUI`（HEAD `e6515b16ed360b01bd6548bffaca193f88f181fb`，2026-11-06，ComfyUI v0.44.2；只读，未改任何文件/进程，未提交任何 prompt）
- 工作仓：`C:\Work\Projects\token-ledger-proxy`（`gateway/models/text_encoders/` 只列文件名，未读任何 key/密钥文件）
- 日期：2026-12-26
- 口径：只核 **TE/CLIP 文本编码器权重供给面**（blueprints 的 `models` 声明 `directory ∈ {text_encoders, clip}` + `widgets_values` 差集复核）。DiT 权重仅作同格式对照。**不**以代码入口（quant_ops 等）日期判权重供给时序；**不**以本机已下载子集判官方供给全貌；官方 model pack 内容不在本仓（仅 HuggingFace URL 引用），pack 内时序/内容未核到的写「未证」。

## 结论摘要（三问）

1. **(a) 配套 TE 权重量化跟进「很晚」？** 在 blueprint 供给面**不成立**：首批量化 TE 权重（`umt5_xxl_fp8_e4m3fn_scaled`、`qwen_2.5_vl_7b_fp8_scaled`、`gemma_3_12B_it_fp4_mixed`）与首批量化 DiT 权重同日 2026-02-20 进入（提交 `5fb8f06`）；int8_convrot 首批 TE 与 DiT 权重同日 2026-09-09 进入（提交 `54e03f5`）。逐家族滞后量级：**0 天（同批）**，无负向滞后证据。差异在**广度**不在**时序**：DiT int8_convrot 权重族群远多于 TE（见 §3）。
2. **(b) 很多 TE 无量化变体？** 在 blueprint 引用面**成立但口径受限**：19 个 TE 家族中 10 个仅见全精度/无精度标记变体、9 个有量化变体（按唯一文件 10/23 有量化标记）。但「blueprint 未引用量化变体」≠「官方未供给量化变体」——本机已下载子集已现 7 个 blueprint 未引用的量化 TE 文件（§2.2），证明 blueprint 面系统性低估供给；pack 内全貌未证。
3. **(c) 代码入口早于与权重供给晚于可否同时成立？** 可同时成立，但本轮实测**两者均非「晚」**：quant_ops 框架 2025-10-28（`8817f8f`）、int8_convrot 代码 2026-06-25（`1a510f0`）、首批量化 TE 权重 2026-02-20、首批 int8_convrot TE/DiT 权重 2026-09-09。此前判词的错误层：**以入口层日期（框架/代码）直接判供给层（权重文件）时序**——入口≠供给，两层日期互不蕴含。

## 1. TE 权重量化供给盘点（blueprints）

方法：`python3` 解析全部 117 个 `blueprints/*.json`，抽 `properties.models[]` 中 `directory ∈ {text_encoders, clip}` 的 `name`+`url`（唯一文件名 23 个）；再以全量 `.safetensors` 字符串差集复核 widgets-only 引用，未发现 models 声明面之外的 TE/CLIP 权重（差集 248 条均为 DiT/VAE/LoRA/视觉编码器/控制网等）。

### 1.1 唯一 TE 权重文件名表（23）

| # | 权重文件名 | 量化标记 | 首次进入 blueprint 的提交/日期 | 引用模板（示例） |
|---|---|---|---|---|
| 1 | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | fp8 | `5fb8f06` 2026-02-20 | Wan 2.2 / Wan Dancer / SCAIL-2 / VACE / Bernini-R 等 11 个 |
| 2 | `qwen_2.5_vl_7b_fp8_scaled.safetensors` | fp8 | `5fb8f06` 2026-02-20 | Qwen-Image / Qwen 2509/2511 / FireRed / LongCat / HunyuanVideo_1.5_repackaged 9 个 |
| 3 | `gemma_3_12B_it_fp4_mixed.safetensors` | fp4_mixed | `5fb8f06` 2026-02-20 | LTX-2.0 / LTX-2.3 8 个 |
| 4 | `clip_l.safetensors` | 无（全精度） | `7385eb2` 2026-04-26 | Flux.1 Dev / Krea Dev / Fill Dev |
| 5 | `t5xxl_fp16.safetensors` | fp16 | `7385eb2` 2026-04-26 | Flux.1 Dev / Krea Dev / Fill Dev / VOID |
| 6 | `qwen_3_4b.safetensors` | 无 | `5fb8f06` 2026-02-20 | Z-Image-Turbo 全系 / Flux.2 Klein 4B（9 个） |
| 7 | `qwen_0.6b_ace15.safetensors` | 无 | `5fb8f06` 2026-02-20 | ACE-Step 1.5 |
| 8 | `qwen_4b_ace15.safetensors` | 无 | `5fb8f06` 2026-02-20 | ACE-Step 1.5 |
| 9 | `mistral_3_small_flux2_bf16.safetensors` | bf16 | `dabfe73` 2026-05-11 | Flux.2 Dev（生图/编辑） |
| 10 | `ministral-3-3b.safetensors` | 无 | `dabfe73` 2026-05-11 | Ernie Image / Ernie Image Turbo |
| 11 | `ernie-image-prompt-enhancer.safetensors` | 无 | `dabfe73` 2026-05-11 | Ernie Image / Ernie Image Turbo |
| 12 | `qwen_3_06b_base.safetensors` | 无 | `04879a8` 2026-05-26 | Anima / Anima Base 1.0 / Anima LLLite |
| 13 | `qwen3.5_2b_bf16.safetensors` | bf16 | `04879a8` 2026-05-26 | Stable Audio 3 Medium / Base |
| 14 | `t5gemma_b_b_ul2.safetensors` | 无 | `04879a8` 2026-05-26 | Stable Audio 3 Medium / Base |
| 15 | `qwen3vl_8b_fp8_scaled.safetensors` | fp8 | `c44d261` 2026-06-17 | Boogu Image Edit / Boogu Turbo / Ideogram v4 |
| 16 | `minimax_music3_text_encoder_pruned_int8_convrot.safetensors` | **int8_convrot** | `54e03f5` 2026-09-09 | Text to Music (MiniMax Music 3) |
| 17 | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | **nvfp4_awq** | `54e03f5` 2026-09-09 | Image to Video (MiniMax H3) |
| 18 | `gemma4_e2b_it_int8_convrot.safetensors` | **int8_convrot** | `54e03f5` 2026-09-09 | LTX-2.5 3 个 |
| 19 | `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | **int8_convrot** | `54e03f5` 2026-09-09 | LTX-2.5 3 个 |
| 20 | `qwen3vl_8b_joyimage_edit_int8_convrot.safetensors` | **int8_convrot** | `54e03f5` 2026-09-09 | Joy Image Edit |
| 21 | `qwen3vl_4b_fp8_scaled.safetensors` | fp8 | `54e03f5` 2026-09-09 | Krea-2 Turbo（生图/风格） |
| 22 | `qwen3vl_4b_bf16.safetensors` | bf16 | `54e03f5` 2026-09-09 | Mage-Flow / Mage-Flow-Edit（4 个） |
| 23 | `umt5_xxl_fp16.safetensors` | fp16 | `54e03f5` 2026-09-09 | Wan Dancer |

> 计数：python 汇总唯一 `name` 共 **23** 个（上表 #1–#23），其中量化标记文件 10 个：#1、#2、#3、#15、#16、#17、#18、#19、#20、#21；无量化标记 13 个。
> 任务点名未命中：`clip_g`、`t5_xxl`、`llama*`、`hunyuan*`（文本编码器）、SD3 系 TE 权重——全仓 `grep -rni` blueprints **零命中**（仅 `EmptySD3LatentImage`/`ModelSamplingSD3` 节点类型与 `Hunyuan3D` 3D 模型命中，非 TE 权重）。`mxfp4` 全仓 `blueprints/`+`comfy/` **零命中**。`nvfp4` 在 blueprints 仅 #17 一处。

### 1.2 本机 `gateway/models/text_encoders/` 清单（已下载子集，非供给全貌）

共 19 个文件（另有占位 `put_text_encoder_files_here`）：

```
gemma-3-12b-it-heretic-v2_nvfp4.safetensors
gemma_3_12B_it_fp4_mixed.safetensors
minimax_music3_text_encoder_pruned_int8_convrot.safetensors
p-h3-image_prompt_upsampler_int8_convrot.safetensors
p-h3-image_text_encoder_int8_convrot.safetensors
qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors
qwen3vl_32b_minimax_h3_int8_convrot.safetensors
qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors
qwen3vl_4b_fp8_scaled.safetensors
qwen3vl_4b_int8_convrot.safetensors
qwen3vl_8b_fp8_scaled.safetensors
qwen3vl_8b_int8_convrot.safetensors
qwen3vl_8b_nvfp4.safetensors
qwen_0.6b_ace15.safetensors
qwen_2.5_vl_7b_fp8_scaled.safetensors
qwen_3_4b.safetensors
qwen_3_4b_fp4_mixed.safetensors
qwen_3_4b_fp8_mixed.safetensors
qwen_4b_ace15.safetensors
```

边界声明：本机目录是用户已下载子集（且与 `C:\Work\ComfyUI-cu130\ComfyUI\models\text_encoders\` 同 19 文件），**不得用作供给全貌证据**。但它证明两点：(i) blueprint 引用面低估供给——`qwen3vl_4b_int8_convrot`、`qwen3vl_8b_int8_convrot`、`qwen3vl_8b_nvfp4`、`qwen3vl_32b_minimax_h3_int8_convrot`、`qwen_3_4b_fp4_mixed`、`qwen_3_4b_fp8_mixed`、`p-h3-image_*_int8_convrot`、`qwen3.5_9b_*_w4a8`、`gemma-3-12b-it-heretic-v2_nvfp4` 等 9 个量化 TE 文件不在任何 blueprint 引用中；(ii) 本机子集本身的量化覆盖（17/19 带量化标记）**不能外推**为官方供给覆盖率。

## 2. 量化 TE 权重供给时序与 DiT 同格式对照

方法：`git log --reverse -S <文件名> -- blueprints/` 取首次出现提交（`--diff-filter=A` 文件级日期与之一致，多为批量新增提交：`5fb8f06` 2026-02-20、`7385eb2` 2026-04-26、`dabfe73` 2026-05-11、`04879a8` 2026-05-26、`c44d261` 2026-06-17、`54e03f5` 2026-09-09、`683421b` 2026-09-15）。日期粒度 = 模板入仓日，**非** HuggingFace pack 上传日（未证）。

### 2.1 日期对照表

| 格式 | TE 权重首次出现 | DiT 权重首次出现 | 滞后 |
|---|---|---|---|
| fp8（scaled / e4m3fn） | 2026-02-20：`umt5_xxl_fp8_e4m3fn_scaled`、`qwen_2.5_vl_7b_fp8_scaled`（`5fb8f06`） | 2026-02-20：`ltx-2-19b-dev-fp8`、`qwen_image_fp8_e4m3fn`、`wan2.2_t2v_high_noise_14B_fp8_scaled`（`5fb8f06`） | **0 天（同批）** |
| fp4_mixed | 2026-02-20：`gemma_3_12B_it_fp4_mixed`（`5fb8f06`） | 未查到 DiT fp4_mixed 蓝图引用（未证） | 不可比 |
| int8_convrot | 2026-09-09：4 个 TE（minimax_music3 / gemma4_e2b / gemma4-12b-ltx-2.5 / qwen3vl_8b_joyimage）（`54e03f5`） | 2026-09-09：`ltx-2.5-22b-distilled-transformer-comfy-int8-convrot`、`wan_animate_2_int8_convrot`、`wan2.1_14B_SCAIL_2_int8_convrot`、`mage_flow_int8_convrot`、`krea2_turbo_int8_convrot`、`joyai_image_edit_int8_convrot`、`seedvr2_3b_int8_convrot`、`minimax_h3_fl2va_pruned_int8_convrot`（`54e03f5`） | **0 天（同批）**；广度 DiT 8+ vs TE 4 |
| nvfp4 | 2026-09-09：`qwen3vl_32b_minimax_h3_nvfp4_awq`（`54e03f5`） | blueprints 无 DiT nvfp4 引用（未证） | 不可比 |

### 2.2 minimax_music 配套 TE 与 DiT 先后

- `blueprints/Text to Music (MiniMax Music 3).json`：模板 `A` 提交 `54e03f5` 2026-09-09（`git log --diff-filter=A`，新增非重组；`git show --name-status` 证 `A`）；行 105–117：`minimax_music3_dit_fp16.safetensors`（DiT，**fp16 全精度**）与 `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（TE，**int8_convrot**）；行 324–325 TE 的 HF URL `Comfy-Org/MiniMax-Music-3/resolve/main/text_encoders/...`。
- **先后：同日同提交，零滞后**；且方向相反于「TE 落后」叙事——该模型 TE 已量化、DiT 仍 fp16。
- MiniMax H3 同理：`blueprints/Image to Video (MiniMax H3).json` 行 162–182：DiT `minimax_h3_fl2va_pruned_int8_convrot` + TE `qwen3vl_32b_minimax_h3_nvfp4_awq`，同 `54e03f5` 2026-09-09。

## 3. 「很多 TE 根本没有细致工作」检验（家族计数）

按 TE 架构家族（19 家族，blueprint 引用面）：

**有量化变体（9 家族）**：UMT5（fp8）、Qwen2.5-VL 7B（fp8）、Qwen3-VL 4B（fp8）、Qwen3-VL 8B（fp8 + int8_convrot）、Qwen3-VL 32B（nvfp4_awq）、Gemma-3 12B（fp4_mixed）、Gemma-4 E2B（int8_convrot）、Gemma-4 12B（int8_convrot）、MiniMax Music3 TE（int8_convrot）。

**仅全精度/无精度标记（10 家族）**：CLIP-L（Flux 系）、T5-XXL（Flux 系，fp16）、Qwen3-4B（Z-Image 系）、Qwen3-0.6B（Anima 系）、Qwen ACE 0.6B（ACE-Step 系）、Qwen ACE 4B（ACE-Step 系）、Qwen3.5-2B（Stable Audio 3，bf16）、Mistral-3-Small（Flux.2，bf16）、Ministral-3-3B（Ernie 系）、Ernie prompt enhancer、T5Gemma（Stable Audio 3）。（注：家族按模型名/尺寸分计，ACE 0.6B 与 ACE 4B 分计；若按架构族合并则 18 族、9/9。）

计数：**10/19 家族（53%）在 blueprint 面无量化变体**；按唯一文件 13/23 无量化标记。

**区分**：「无量化变体」= blueprint 引用面事实（已证）；「未做细致工作」= 未证——(i) pack 内可能有未被模板引用的量化变体（本机子集已证此情况存在，见 §1.2）；(ii) 无精度标记的文件（`qwen_3_4b`、`qwen_3_06b_base`、`ministral-3-3b` 等）内部精度未核（未证）；(iii) clip_g / SD3 / llama / Hunyuan TE 在当前 blueprints 零引用，属「模板未覆盖」而非「无量化变体」证据。

## 4. 入口层 vs 供给层（判词错误层定位）

- quant_ops 框架：`8817f8f` 2025-10-28「Mixed Precision Quantization System (#10498)」。
- int8_convrot 代码首现：`1a510f0` 2026-06-25「Support int8 models. (#14636)」（`git log -S int8_convrot` 全仓首条）。
- 权重供给首现：量化 TE 2026-02-20、int8_convrot TE/DiT 2026-09-09。
- **可同时成立**：入口早于供给（框架 2025-10 → 首批权重 2026-02 → int8_convrot 代码 2026-06 → 首批 int8_convrot 权重 2026-09）。此前判词错误层：把「入口在岗」当作「供给不晚」的证据——两层日期互不蕴含；本轮改以权重文件名 `git log -S` 日期判供给时序，结论为「不晚（同批）」，但理由是权重日期本身，不是入口日期。

## 5. 未证项清单

1. 全部 HF pack（`Comfy-Org/*`、`Lightricks/LTX-2.5` 等）的权重上传日期与 pack 内完整文件清单——仓外，未核。
2. 无精度标记 TE 文件的内部精度（bf16/fp16/量化混合）——未读权重头（禁读/未做）。
3. DiT fp4_mixed、DiT nvfp4 的 blueprint 引用——未命中，pack 内是否存在未证。
4. clip_g / SD3 / llama / Hunyuan TE 官方量化供给——blueprints 零引用，pack 面未证。
5. 模板入仓日 ≠ 权重供给日：批量提交 `54e03f5`（2026-09-09）一次性入仓 20+ 模板，无法从仓内历史区分同一提交内各权重的 pack 实际发布时间。
6. 本机已下载子集的来源/下载时序——未核，不得外推。

## 锚点索引

- `comfy/quant_ops.py` 新增：`8817f8f` 2025-10-28。
- int8_convrot 代码首现：`1a510f0` 2026-06-25。
- 批量提交：`5fb8f06` 2026-02-20 / `7385eb2` 2026-04-26 / `dabfe73` 2026-05-11 / `04879a8` 2026-05-26 / `c44d261` 2026-06-17 / `54e03f5` 2026-09-09 / `683421b` 2026-09-15。
- Music 3 模板：`blueprints/Text to Music (MiniMax Music 3).json:105-117,324-325`。
- H3 模板：`blueprints/Image to Video (MiniMax H3).json:162-182,914-915`。

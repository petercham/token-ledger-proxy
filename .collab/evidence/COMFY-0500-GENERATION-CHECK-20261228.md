# COMFY-0500-GENERATION-CHECK-20261228 — ComfyUI 0.50.0 最小生图直投 1101 验收

- 执行席：env-rename-eng（串行独占）
- 日期：2026-12-28
- 结论：**PASS**。直投 1101 一笔最小生图成功，产物 PNG 落盘校验通过。

## 1. 前置摸底（只读）

### 1.1 权重清单

- `C:\Work\ComfyUI-cu130\ComfyUI\models\checkpoints\`（`CheckpointLoaderSimple` 枚举可见，共 5 枚）：
  - `ace_step_v1_3.5b.safetensors` 7.2G（音频模型）
  - `realvisxlV40_v40Bakedvae.safetensors` 6.5G（**SDXL 类，烘焙 VAE**）
  - `sam3.1_multiplex_fp16.safetensors` 1.7G（分割模型）
  - `yue2_3b_bf16.safetensors` 7.3G（音频模型）
  - `yue2_3b_int8_convrot.safetensors` 3.7G（音频模型）
- `ComfyUI\models\unet\` 与 `\vae\` 为空目录；`gateway\models\diffusion_models\` 有 flux/krea2/minimax 等大权重与 text_encoders（与 CheckpointLoaderSimple 枚举无关，本轮不用）。
- 宿主无 `extra_model_paths.yaml`（未查到），`CheckpointLoaderSimple` 枚举与 checkpoints 目录一致。

### 1.2 选用理由

选 `realvisxlV40_v40Bakedvae.safetensors`：唯一 SDXL 类图像 checkpoint，自带烘焙 VAE，单节点 `CheckpointLoaderSimple` 出 MODEL/CLIP/VAE 三输出，无需拼装 CLIP/VAE 分离权重（unet/vae 目录为空）。其余 checkpoint 均为音频/分割模型，不适于最小生图。

### 1.3 节点 inputs 形制（`/object_info/<node>` 现读）

- `CheckpointLoaderSimple`：required `ckpt_name`（枚举含选用权重）
- `EmptyLatentImage`：required `width` / `height` / `batch_size`（INT）
- `CLIPTextEncode`：required `text`（STRING）/ `clip`
- `KSampler`：required `model` / `seed` / `steps` / `cfg` / `sampler_name`（含 euler）/ `scheduler`（含 simple）/ `positive` / `negative` / `latent_image` / `denoise`
- `VAEDecode`：required `samples` / `vae`
- `SaveImage`：required `images` / `filename_prefix`

## 2. 提交图 JSON（全文）

```json
{
  "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "realvisxlV40_v40Bakedvae.safetensors"}},
  "2": {"class_type": "CLIPTextEncode", "inputs": {"text": "a red apple on a wooden table", "clip": ["1", 1]}},
  "3": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["1", 1]}},
  "4": {"class_type": "EmptyLatentImage", "inputs": {"width": 256, "height": 256, "batch_size": 1}},
  "5": {"class_type": "KSampler", "inputs": {"seed": 1, "steps": 4, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0, "model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0], "latent_image": ["4", 0]}},
  "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
  "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": "envtest/gen_check"}}
}
```

提交方式：`POST http://127.0.0.1:1101/prompt`（直投，绕过 8080，无 key）。零改代码/配置/模板，零重启/杀进程，零 `/free`，零 git 操作。提交上限 1 次，实际提交 1 次。

## 3. 提交结果

- HTTP **200**
- 响应：`{"prompt_id": "bd26b6de-1c24-4f9b-a186-6a7c67730e7d", "number": 2, "node_errors": {}}`

## 4. history 终态摘录

轮询 `GET /history/<prompt_id>`，首次轮询（提交后约 5s）即终态：

- `status.status_str` = **success**，`completed` = true
- `outputs["7"].images` = `[{"filename": "gen_check_00001_.png", "subfolder": "envtest", "type": "output", "metadata": {"kind": "image", "width": 256, "height": 256}}]`
- messages：`execution_start`（ts 1798432631843）→ `execution_cached`（`nodes: []`，冷提交无缓存命中）→ `execution_success`（ts 1798432636256）
- 执行耗时：start → success 约 **4.4 秒**（4413 ms；含首轮询 5s 间隔，真实执行 ≤4.4s）
- `execution_cached`：空集 `[]`（冷提交预期，实测一致）

## 5. 产物校验

- 路径：`C:\Work\ComfyUI-cu130\ComfyUI\output\envtest\gen_check_00001_.png`
- 字节数：**103,474**（>0）
- PNG 签名：`\x89PNG\r\n\x1a\n` 校验通过
- IHDR：256 × 256，与提交图一致

## 6. 未证项

- 仅验证 1101（sm89 overlay）单宿主最小 SDXL 生图；2001/3001（sm120 overlay）本轮未做生成实跑（此前仅 system_stats / object_info 枚举）。
- 8080 网关分段实跑仍未证（见 ENV-RENAME-BASE-OVERLAY-20261228.md §9：key 闸 401，凭据纪律未读 key 册）。
- 未验证图像内容语义（仅结构/签名/尺寸校验）；未验证多步/高分辨率/其他权重。

## 7. 零触核验

- 提交 1 次，无重试；未重启、未杀进程、未发 `/free`、未改代码/配置/模板、未做 git 操作。
- 原始回执留存：`C:\Work\ComfyUI-cu130\ComfyUI\.work\env-rename-20261228\gen_check_{prompt,submit,history}.json`。

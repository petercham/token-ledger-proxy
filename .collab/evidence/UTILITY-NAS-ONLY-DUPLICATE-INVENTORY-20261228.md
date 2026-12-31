# UTILITY-NAS-ONLY-DUPLICATE-INVENTORY-20261228（只读普查）

日期：2026-12-28
纪律：只读——零删除、零移动、零改任何文件（除本报告与 TSV）、零重启、零装包、
零 NAS 写入、零下载、零自动下载。本轮只出清单，不执行移除、不改寻址。

## 一、口径

- 排除（DiT/TE/VAE 主干）：`diffusion_models`、`checkpoints`、`unet`（DiT）；
  `text_encoders`、`clip`（TE）；`vae`、`vae_approx`（VAE）。
- 其余全部按 Utility 候选：controlnet、photomaker、grounding-dino、rembg、
  insightface、clipseg、latent_upscale_models、sams、bert-base-uncased、BiRefNet、
  background_removal、upscale_models、facexlib、ultralytics、embeddings、veda、
  loras、TTS、cosyvoice、image2text 及发现的其他权重目录。
- 只计权重/模型二进制（`.safetensors`、`.pth`、`.pt`、`.onnx`、`.bin`、`.dat`、
  `.ckpt`、`.gguf`）；`put_*_here` 占位、`.json`/`.yaml` 不计。junction 只计实体一份。
- 本地扫描面：`C:/Work/Projects/token-ledger-proxy/gateway/models/`（权威实体面）
  为主；另查 `C:/Work/ComfyUI-cu130/ComfyUI/models/`（仅 junction + LLM/configs/
  ultralytics/veda/yolo 空目录，无实体权重）及 `C:/Work/` 下其他 ComfyUI 包 models
  目录：ComfyUI-aki-v3.2 / ComfyUI-cu121 / SD-ComfyUI / AI-Service/IP-Adapter /
  AI-Service/roop / LLM / LLM/Basalt 均无实体权重残留（roop 仅 GFPGANv1.4.pth
  332.48 MiB 与 inswapper_128.onnx 528.58 MiB 两枚历史残留，属 AI-Service 非
  ComfyUI 栈，不计入本轮 gateway/models 口径，单列备忘）。
- NAS 双根：`\\Nas65a682\ai\Resource\Models`（1,354 个权重文件、1,235 个唯一 basename）
  与 `\\NAS65A682\SD-Share\models`（1,234 个权重文件、1,150 个唯一 basename）。
  先建「basename（大小写不敏感）→ 路径/字节数」索引，再按本地 basename 匹配；
  仅对命中的候选算 NAS 侧 sha256。

## 二、汇总数字（明确）

| 指标 | 文件数 | 字节数 | GiB |
|---|---|---|---|
| Utility 本地实体总字节数 | 382 | 85,059,711,951 | **79.218** |
| `EXACT_HASH` 可移除候选（须先改 yaml 指 NAS 再移除，本轮不执行） | 57 | 30,193,217,745 | **28.1196** |
| — 驻留敏感类子集（loras/TTS/cosyvoice/image2text/photomaker/veda） | 25 | 18,154,9xx,xxx | **16.9057** |
| — 非敏感子集 | 32 | 12,038,3xx,xxx | **11.2139** |
| `NAME_ONLY`（仅名字命中、哈希未证，不计安全节约） | 11 | 16,134,949,840 | 15.0268 |
| `SAME_NAME_DIFF_HASH`（同名异哈希） | 0 | 0 | 0 |
| `NAS_MISSING`（双根无同名文件，强行 NAS-only 前缺口） | 314 | 38,731,544,366 | **36.0716** |
| 若全部 EXACT_HASH 移除后本地 Utility 剩余 | 325 | 54,866,494,206 | **51.0984** |

注：EXACT 敏感/非敏感拆分字节数以 TSV 为准（脚本现算：敏感 25 枚 16.9057 GiB、
非敏感 32 枚 11.2139 GiB，两者合计 = 28.1196 GiB）。驻留敏感类 exact-duplicate
**不视为无条件安全**：loras/TTS/cosyvoice 的启动/显存驻留与网关加载路径依赖本地
实体，强行 NAS-only 须另行评估加载延迟与驻留语义（用户已说强行 NAS-only，但本报告
显式标注风险层，不混报）。

## 三、四档明细（逐文件一行见 TSV）

### EXACT_HASH（57 枚，按顶层目录）

- **BiRefNet**（1，0.4139 GiB）：`BiRefNet/General.safetensors` → NAS
  `\\Nas65a682\ai\Resource\Models\Local\background_removal\General.safetensors`
  （sha256 9ab37426…a154，本地 BiRefNet 目录已由 NAS 追加行覆盖，本地件可移除候选）。
- **background_removal**（1，0.4139 GiB）：`background_removal/birefnet.safetensors`
  → NAS `Local\background_removal\birefnet.safetensors`（同 sha256，RMBG 侧同理可移除）。
- **bert-base-uncased**（1，0.4102 GiB）：→ SD-Share `bert-base-uncased/model.safetensors`
  （注：`model.safetensors` 同名泛滥，8 处命中均同 sha256——命中集合已全列 TSV；
  移除前须以目录语义确认插件读的是该条目而非其他同名条目）。
- **clipseg**（1，0.5617 GiB）：`clipseg/.../pytorch_model.bin` → SD-Share 多处
  （Clip_seg / Clip_vision / ViT 多个目录同 sha256，均为 CLIP ViT 权重）。
- **controlnet**（7，5.8592 GiB）：body_pose_model.pth、facenet.pth、hand_pose_model.pth
  → SD-Share ControlNet/annotator/openpose 多处；control_sd15_random_color.pth →
  ai/Resource/Models/ControlNet；control_v11f1e_sd15_tile / control_v11p_sd15_canny /
  control_v11p_sd15_openpose → SD-Share ControlNet。yaml 键 `controlnet` 已有
  SD-Share 追加行——**此 7 枚中 6 枚已可由现有 yaml 追加行直达 NAS**。
- **cosyvoice**（2，0.9466 GiB）：campplus.onnx、CosyVoice-BlankEN/model.safetensors
  → ai/Resource/Models/Speech/CosyVoice（敏感类）。
- **facexlib**（1，0.1020 GiB）：detection_Resnet50_Final.pth → SD-Share facexlib /
  Facefusion。
- **grounding-dino**（2，1.5200 GiB）：groundingdino_swinb_cogcoor.pth、
  groundingdino_swint_ogc.pth → SD-Share Segment/GroundingDINO。yaml 无键（硬路径
  `models_dir/grounding-dino`），移除前须先建 junction 或改插件寻址。
- **insightface**（10，0.7160 GiB）：antelopev2 与 buffalo_l 全套 onnx →
  SD-Share insightface（多处同 sha256）。yaml 无键（硬路径），同上。
- **loras**（19，14.8484 GiB）：boogu_image_turbo_*、FilmVelvia3、gemma-3-12b-it、
  krea2_*（9 枚）、MiniMax-H3-FL2VA/Ref2VA-Acc-8Step、minimax_h3_fl2v_*、motion_helper
  → ai/Resource/Models/Local/loras 或 LoRA/（敏感类，NAS-only 须评估驻留）。
- **rembg**（7，0.8677 GiB）：u2net/u2netp/u2net_human_seg/u2net_cloth_seg/
  isnet-general-use/isnet-anime/silueta → SD-Share Rembg（yaml 键 `Rembg` 已接入）。
- **sams**（1，0.3493 GiB）：sam_vit_b_01ec64.pth → SD-Share Segment/SAM（yaml 键
  `sams` 已有 SD-Share 追加行）。
- **TTS**（4，1.1107 GiB）：feat1.pt、feat2.pt、wav2vec2bert_stats.pt、
  IndexTTS-2.5/qwen0.6bemo4-merge/model.safetensors → ai/Resource/Models/Speech/IndexTTS/2.0
  （敏感类）。

### NAME_ONLY（11 枚，15.0268 GiB）—— 不计安全节约

全部为 cosyvoice（4：Fun-CosyVoice3-0.5B 的 flow.decoder.estimator.fp32.onnx、
flow.pt、hift.pt、llm.pt）与 TTS（7：IndexTTS-2.5 的 gpt.pth、s2mel.pth、
hf_cache 的 semantic_codec/w2v-bert-2.0 model.safetensors、Qwen3-TTS 的
VoiceDesign 与 Tokenizer model.safetensors）——NAS 有同名文件但**字节数不同**
（多为 CosyVoice-300M / IndexTTS 1.5·2.0 等不同版本，哈希未证且尺寸不符）。
此类**禁止按重复处理**：须先确认版本与内容一致或补传同版本后重算哈希。

### NAS_MISSING（314 枚，36.0716 GiB）—— 强行切换前缺口

按顶层目录：embeddings 288 枚（0.9592 GiB，全部为网关本地生成的 facade/cond
缓存类权重，NAS 无同名——属运行期产物，非可迁移权重）；image2text 2 枚
（16.1436 GiB）；loras 11 枚（9.2659 GiB）；TTS 5 枚（3.3443 GiB）；
cosyvoice 3 枚（3.6914 GiB）；photomaker 1 枚（1.6764 GiB）；
latent_upscale_models 1 枚（0.6432 GiB）；veda 1 枚（0.2565 GiB）；
ultralytics 1 枚（0.0289 GiB，yoloe-26s-seg.pt）；upscale_models 1 枚
（0.0623 GiB）。**强行 NAS-only 前须先补传或确认这些文件**，否则宿主将 404。

## 四、yaml 映射现状（现读）

- 网关权威 `gateway/models/extra_model_paths.yaml`：`birefnet`（BiRefNet 本地 +
  NAS Local/background_removal 双行）、`ViT` / `dlib` / `FaceRestore` / `Rembg`
  （均 SD-Share）、`controlnet` / `upscale_models` / `sams` / `clip_vision`
  （均带 NAS 追加行）、`TTS` / `loras` / `embeddings` / `photomaker` /
  `image2text` / `veda` / `ultralytics` 等仅本地键。
- 硬路径键类（无 yaml 键，`models_dir/<键>` 直读）：bert-base-uncased、clipseg、
  grounding-dino、facexlib、insightface——移除本地实体须先建 junction 或改插件
  寻址，yaml 改动无效。
- 宿主 `ComfyUI/extra_model_paths.yaml` 与网关派生一致（五键 + birefnet 双行）。

## 五、风险标注与下一步建议

1. **安全节约上限 28.1196 GiB**（57 枚 EXACT_HASH），其中非敏感子集 11.2139 GiB
   可优先评估（BiRefNet/background_removal/bert/clipseg/controlnet/facexlib/
   grounding-dino/insightface/rembg/sams）；敏感子集 16.9057 GiB（loras 14.8484 GiB
   为大头）须单独评估驻留/加载延迟，**不得与非敏感混报为无条件安全**。
2. controlnet 7 枚与 sams 1 枚已有 yaml NAS 追加行，移除后立即直达；其余键
   （rembg 已有 `Rembg` 键但本地实体仍在、grounding-dino/insightface 等硬路径）
   须先完成寻址改造（junction / 键接入）再移除。
3. NAME_ONLY 11 枚与 NAS_MISSING 314 枚（36.0716 GiB）是强行 NAS-only 的硬缺口：
   须先补传同版本权重或确认版本等价并重算哈希，不得以同名当同内容。
4. 建议下一步分两票：① 非敏感 EXACT_HASH 寻址改造 + 移除（逐键重启验）；
   ② 敏感类 NAS-only 可行性评估（驻留/延迟实测）后再裁定是否移除。
5. 本轮零执行：未删除、未移动、未改 yaml、未重启、未装包、未写 NAS。

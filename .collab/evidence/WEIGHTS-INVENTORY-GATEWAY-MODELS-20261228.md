# 全机非 LLM 权重普查 + 扩展模型路径现状调查

- 普查日期：2026-12-28（现读，禁止转述旧回执）
- 执行席：weights-inventory-eng（工程师席）
- 纪律：纯只读。零改任何文件、零移动/删除/建 junction、零杀进程、零重启、零提交 prompt；唯一落盘即本报告。
- 方向权威源：用户裁定——①全机非 LLM 权重统一收归网关 `gateway/models/`；②每个 ComfyUI 包的 `extra_model_paths.yaml` 仅指向网关 models；③网关复刻各宿主的扩展路径 yaml 并统一扫描。本轮只普查 + 出草案，不写任何 yaml、不做任何搬迁。

## ① 普查方法与扫描根清单

方法：只用文件枚举（`find -printf "%s\t%p"`）、`ls -la`、`readlink`、`find -type l` / `-xtype l`、grep、读 yaml/.gitignore/stat。阈值口径：主表以 >100 KiB（102400 字节）权重文件为准；小型文件（<100 KiB）仅在有归类意义时点名；同体积 ≠ 同内容，未做哈希（只读纪律下未算 sha256，故“重复”分两级：同名同字节＝强疑似副本；仅同字节异名＝待哈希确认，未定谳为副本）。junction/symlink 计数：`find` 默认不跟随目录 symlink，故宿主 `models/<junction>` 下的网关实体不被重复计入宿主实体表；网关实体只在 §⑤/§② 网关区单列一次，宿主侧以“别名路径”登记。

扫描根（全部独立现读）：

| # | 扫描根 | 结果 |
|---|---|---|
| 1 | `C:/Work/ComfyUI-cu130/ComfyUI/`（在岗宿主 1101/2001/3001） | 主战场，见 §② |
| 2 | `C:/Work/ComfyUI-cu121/ComfyUI/` | 仅 cosyvoice 9 文件，无活动 yaml |
| 3 | `C:/Work/ComfyUI-cu126.deprecated/ComfyUI_windows_portable/ComfyUI/` | 已废弃；models 空（未枚举到 >100 KiB 权重）；有 NAS 指向 yaml |
| 4 | `C:/Work/SD-ComfyUI/ComfyUI/` | 旧包，34 文件 >100 KiB |
| 5 | `C:/Work/Projects/token-ledger-proxy/gateway/models/` | 网关集中存储，83 文件 >100 KiB |
| 6 | `C:/Work/Projects/token-ledger-proxy/`（除 gateway/models） | 仅 `.scratch/`、`.work/` 缓存产物（cond_cache/facade_cache，非源权重） |
| 7 | `C:/Work/LLM/` | LLM 本体，排除（§③） |
| 8 | `C:/Work/SD-webui-10002/20002/40002-Flexible/Art/ACGN` | 无 >1 MiB 权重（模型走 NAS extra yaml） |
| 9 | `C:/Work/AI-Service/`、`C:/Work/SD-Share/`、`C:/Work/LoRA-Trainer/`、`C:/Work/LoRA-scripts/` | 评分/训练/旧 webui 模型库，见 §② 各区与 §⑥ |
| 10 | `C:/Work/Projects/` 其余（baigong-*/basalt-*/comfy-split-gateway/comfy-tela/strata-official） | 仅 `.scratch` 夹具/缓存；basalt-fork `ops/ref2v_cache*` 有 4 份 conditioning 缓存（非源权重） |
| 11 | `C:/Work/compute-pool-gateway/`、`C:/Work/SmartGateway/` | 无权重 |

全机 `*extra_model_paths*` 枚举：共 8 个文件（见 §④），无 `user/default/extra_model_paths.yaml`，无 `*_extra_model_paths.yaml` 变体。

## ② 权重总表（按类别分组；路径/字节/归属/别名）

归属标注：`实体`＝真实文件；`junction→`＝宿主目录为 symlink 指向网关（目标已实测存在）。字节均为十进制。

### A. 网关集中存储实体 `C:/Work/Projects/token-ledger-proxy/gateway/models/`（83 文件 >100 KiB，合计 452,416,652,951 字节 ≈ 421 GiB）

**A-1 checkpoints（捆绑 checkpoint，5）**

| 字节 | 文件 |
|---|---|
| 7,699,743,341 | `checkpoints/ace_step_v1_3.5b.safetensors`（音频/音乐生成） |
| 6,938,040,706 | `checkpoints/realvisxlV40_v40Bakedvae.safetensors`（SDXL 生图） |
| 1,745,546,848 | `checkpoints/sam3.1_multiplex_fp16.safetensors`（分割） |
| 7,799,983,228 | `checkpoints/yue2_3b_bf16.safetensors`（音频/音乐 LLM 类权重——非 LLM 对话本体，属音频生成；见 §③ 边界说明） |
| 3,960,938,800 | `checkpoints/yue2_3b_int8_convrot.safetensors`（同上量化版） |

**A-2 diffusion_models（扩散 DiT / 视频 / 音乐 DiT，15）**

| 字节 | 文件 |
|---|---|
| 4,787,825,604 | `diffusion_models/acestep_v1.5_turbo.safetensors`（音乐） |
| 38,696,411,408 | `diffusion_models/drama3_int8experts_bf16.safetensors`（视频 DiT） |
| 24,603,575,736 | `diffusion_models/drama3_w4a8experts_bf16.safetensors`（视频 DiT） |
| 9,818,935,984 | `diffusion_models/flux-2-klein-9b-kv-fp8.safetensors` |
| 5,827,874,779 | `diffusion_models/flux3-image-klein-int8-convrot.safetensors` |
| 13,492,686,496 | `diffusion_models/krea2_raw_int8_convrot.safetensors` |
| 13,492,686,496 | `diffusion_models/krea2_turbo_int8_convrot.safetensors` |
| 20,970,379,616 | `diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors` |
| 20,970,379,616 | `diffusion_models/minimax_h3_hybrid_fl2va_ref2va_b25-49_int8_convrot.safetensors` |
| 20,970,379,616 | `diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors` |
| 4,914,197,682 | `diffusion_models/minimax_music3_dit_fp16.safetensors`（音乐 DiT） |
| 2,502,161,682 | `diffusion_models/minimax_music3_dit_int8_convrot.safetensors`（音乐 DiT） |
| 21,213,068,840 | `diffusion_models/p-h3-image_int8_convrot.safetensors` |
| 7,256,783,064 | `diffusion_models/qwen_image_2.1_int8_convrot.safetensors` |
| 8,334,897,976 | `diffusion_models/seedvr2_7b_int8_convrot.safetensors`（视频超分） |

**A-3 loras（LoRA，28）**

| 字节 | 文件 |
|---|---|
| 155,110,280 | `loras/H3_Combat_V2.safetensors` |
| 155,110,296 | `loras/H3_Fight_Flow_V1.safetensors` |
| 1,372,450,680 | `loras/MiniMax-H3-FL2VA-Acc-8Step.safetensors` |
| 1,372,450,680 | `loras/MiniMax-H3-Ref2VA-Acc-8Step.safetensors` |
| 155,110,272 | `loras/Motion_Repair_V2.safetensors` |
| 596,451,528 | `loras/MysticXXX_MMH3-V1.safetensors` |
| 149,165,944 | `loras/Restore_Enhance_Improve_rank16_v1_H3-lora.safetensors` |
| 1,353,036,872 | `loras/boogu_image_turbo_hotfix_lora_rank_128_bf16.safetensors` |
| 1,353,036,872 | `loras/boogu_image_turbo_lora_rank_128_bf16.safetensors` |
| 1,956,195,976 | `loras/dmad_minimax_h3_4step_full_critic_comfyui.safetensors` |
| 628,203,616 | `loras/gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors`（LoRA 挂接语言模型，但本体为 LoRA 增量，归收归；见 §③ 边界） |
| 469,291,992 | `loras/krea2_darkbrush.safetensors` |
| 469,291,992 | `loras/krea2_dotmatrix.safetensors` |
| 469,291,992 | `loras/krea2_kidsdrawing.safetensors` |
| 469,291,992 | `loras/krea2_neondrip.safetensors` |
| 469,291,992 | `loras/krea2_rainywindow.safetensors` |
| 469,291,992 | `loras/krea2_retroanime.safetensors` |
| 469,291,992 | `loras/krea2_softwatercolor.safetensors` |
| 469,291,992 | `loras/krea2_sunsetblur.safetensors` |
| 469,423,778 | `loras/krea2_turbo_lora_rank_64_bf16.safetensors` |
| 469,291,992 | `loras/krea2_vintagetarot.safetensors` |
| 1,956,171,984 | `loras/minimax_h3_fl2v_lightx2v_turbo_4step_v0.1_comfy.safetensors` |
| 1,956,192,992 | `loras/minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors` |
| 1,956,193,000 | `loras/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` |
| 1,956,193,000 | `loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` |
| 1,956,193,000 | `loras/minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` |
| 1,107,655,568 | `loras/motion_helper.safetensors` |
| 187,384 | `loras/motion_speed_slider_mmh3_v1.1.safetensors` |
| 913,314,512 | `loras/qwen_image_2.1_turbo_lora_avg_rank_178_bf16.safetensors` |

**A-4 text_encoders（TE 文本编码器，19）**

| 字节 | 文件 |
|---|---|
| 8,323,737,296 | `text_encoders/gemma-3-12b-it-heretic-v2_nvfp4.safetensors` |
| 9,447,702,218 | `text_encoders/gemma_3_12B_it_fp4_mixed.safetensors` |
| 9,196,611,886 | `text_encoders/minimax_music3_text_encoder_pruned_int8_convrot.safetensors` |
| 9,748,117,724 | `text_encoders/p-h3-image_prompt_upsampler_int8_convrot.safetensors` |
| 5,120,870,504 | `text_encoders/p-h3-image_text_encoder_int8_convrot.safetensors` |
| 6,724,090,780 | `text_encoders/qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors` |
| 27,141,342,152 | `text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors` |
| 15,687,142,551 | `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` |
| 5,242,467,968 | `text_encoders/qwen3vl_4b_fp8_scaled.safetensors` |
| 4,858,559,240 | `text_encoders/qwen3vl_4b_int8_convrot.safetensors` |
| 10,588,637,512 | `text_encoders/qwen3vl_8b_fp8_scaled.safetensors` |
| 9,350,798,360 | `text_encoders/qwen3vl_8b_int8_convrot.safetensors` |
| 6,305,221,764 | `text_encoders/qwen3vl_8b_nvfp4.safetensors` |
| 1,191,588,248 | `text_encoders/qwen_0.6b_ace15.safetensors` |
| 9,384,670,680 | `text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors` |
| 8,044,982,048 | `text_encoders/qwen_3_4b.safetensors` |
| 3,479,416,193 | `text_encoders/qwen_3_4b_fp4_mixed.safetensors` |
| 5,631,994,051 | `text_encoders/qwen_3_4b_fp8_mixed.safetensors` |
| 8,379,154,232 | `text_encoders/qwen_4b_ace15.safetensors` |

**A-5 vae（VAE，15）**

| 字节 | 文件 |
|---|---|
| 337,431,732 | `vae/ace_1.5_vae.safetensors` |
| 335,304,388 | `vae/ae.safetensors` |
| 1,565,647,484 | `vae/drama3_codec.safetensors` |
| 167,664,710 | `vae/flux1_vae_bf16.safetensors` |
| 336,211,292 | `vae/flux2-vae.safetensors` |
| 336,211,292 | `vae/flux3-vae.safetensors` |
| 605,254,808 | `vae/minimax_h3_audio_vae_fp32.safetensors` |
| 5,207,808,496 | `vae/minimax_h3_video_vae_fp16.safetensors` |
| 2,811,065,184 | `vae/minimax_h3_video_vae_int8_convrot.safetensors` |
| 216,696,128 | `vae/minimax_music3_dav.safetensors` |
| 3,146,996,440 | `vae/p-h3-image_vae_int8_convrot.safetensors` |
| 675,509,688 | `vae/qwen_image_2.1_vae_bf16.safetensors` |
| 253,806,246 | `vae/qwen_image_vae.safetensors` |
| 334,641,162 | `vae/sdxl_vae.safetensors` |
| 501,324,814 | `vae/seedvr2_ema_vae_fp16.safetensors` |

**A-6 空子目录（仅占位文件 0 字节）**：`clip/`（`put_clip_or_text_encoder_models_here`）、`unet/`（`put_unet_files_here`）。各子目录另有 0 字节占位 `put_*_here`（共 7 个，见 §⑤）。

**别名（同一实体，宿主侧）**：A-1～A-5 全部实体在 `C:/Work/ComfyUI-cu130/ComfyUI/models/` 下有且仅有 5 条 junction 别名（`checkpoints/`、`diffusion_models/`、`loras/`、`text_encoders/`、`vae/`，mtime 2026-12-22 23:58，目标均为网关对应子目录，已实测可达）。其余宿主均无指向网关的链接。

### B. 在岗宿主实体权重 `C:/Work/ComfyUI-cu130/ComfyUI/models/`（junction 外的真实实体，310 文件 >100 KiB，合计 20,878,281,156 字节 ≈ 19.4 GiB）

**B-1 TTS（音频/TTS 模型，14 文件 >100 KiB，含 374,866 字节 `feat2.pt`）**

| 字节 | 文件 | 类别 |
|---|---|---|
| 607,290,935 | `TTS/IndexTTS-2.5/codec.pth` | 音频编解码 |
| 374,866 | `TTS/IndexTTS-2.5/feat2.pt` | 音频特征 |
| 3,259,599,833 | `TTS/IndexTTS-2.5/gpt.pth` | TTS 主干（音频生成） |
| 449,228,171 | `TTS/IndexTTS-2.5/hf_cache/bigvgan/bigvgan_generator.pt` | 声码器 |
| 28,036,335 | `TTS/IndexTTS-2.5/hf_cache/campplus_cn_common.bin` | 说话人嵌入 |
| 177,183,712 | `TTS/IndexTTS-2.5/hf_cache/semantic_codec/model.safetensors` | 语义编解码 |
| 177,183,712 | `TTS/IndexTTS-2.5/hf_cache/semantic_codec_model.safetensors` | 同上副本（同字节异路径，待哈希定谳，见 §⑥） |
| 2,329,131,983 | `TTS/IndexTTS-2.5/hf_cache/w2v-bert-2.0/conformer_shaw.pt` | 音频编码器 |
| 2,322,063,736 | `TTS/IndexTTS-2.5/hf_cache/w2v-bert-2.0/model.safetensors` | 音频编码器 |
| 1,192,135,096 | `TTS/IndexTTS-2.5/qwen0.6bemo4-merge/model.safetensors` | 情感模型（音频侧） |
| 414,908,601 | `TTS/IndexTTS-2.5/s2mel.pth` | TTS 韵律 |
| 3,833,402,552 | `TTS/qwen3_tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign/model.safetensors` | TTS 语音设计 |
| 682,293,092 | `TTS/qwen3_tts/Qwen3-TTS-12Hz-1.7B-VoiceDesign/speech_tokenizer/model.safetensors` | 语音分词器 |
| 682,293,092 | `TTS/qwen3_tts/Qwen3-TTS-Tokenizer-12Hz/model.safetensors` | 语音分词器（同字节异路径，待哈希） |

**B-2 embeddings（文本反转/embedding，289 文件，合计 1,029,916,608 字节 ≈ 0.96 GiB）**——逐文件明细：

- `facade_*` 系列 82 文件（6,331,008 / 7,949,560 / 10,668,592 / 10,621,152 / 31,326,368 字节四档）：facade_073e73b5e7da、facade_0d28bd28381b、facade_110f0bfc8794、facade_13d7abe7e7fb、facade_14259f7f0945、facade_16a868c11964、facade_17c84c508eb2、facade_1d609c104f0、facade_1dcfc5e242c1、facade_1f078758a2cb、facade_26046f1e51d7、facade_3d74ec6b6517、facade_3eae8598331d、facade_4ceff9671396、facade_5712197d4411、facade_5759b4f58f7c、facade_58382d037b12、facade_5a3d52af3b36、facade_644f49aeb2c5、facade_73384667c715、facade_7a179e00160d、facade_7b5a0b14eb16、facade_7e7cd020b6ca、facade_7fd21fc39f3e、facade_82fd80f8f9f1、facade_886808ed2f56、facade_8ad01604b81b、facade_8bff9b49fb43、facade_8c4b522eb08b、facade_8e0a80a48bba、facade_94fb67431f2f、facade_95d026f338f3、facade_9b75e5f83e6c、facade_9f2b2ccc915e、facade_a0f5523ac2ba、facade_a25e4ce6780a、facade_ad1d8dbee4b6、facade_aeeb4c7bd431、facade_b012920aff20、facade_b0cb45684aad、facade_b19085e61624、facade_b6748272c7e5、facade_c2e7327ba620、facade_c9836c442785、facade_c9fe165f3e0b、facade_ceee48239b23、facade_d0bc41375439、facade_d5168371824f、facade_d840a1153e4e、facade_dac4cf171326、facade_db6fff70289c、facade_dde4e06ecbbc、facade_e35cbeabfd9c_neg、facade_e35cbeabfd9c_pos、facade_e9ada473b759、facade_f2c8b43ca8b6、facade_f54a015a4229、facade_f80d424af33d、facade_fe3e88e0c2af、facade_m4_te_nvfp4_awq.safetensors。类别：网关 facade 生成的文本反转 embedding（运行产物，非源权重，收归时需裁决是否纳入；见 §⑦）。
- `mx_s4242_*` / `mx_s4243_*` 20 文件（各 1,004,120 字节）：mx_s4242_B0_10、mx_s4242_R10_10、mx_s4242_R14_10、mx_s4242_R20_10、mx_s4242_R8_10、mx_s4242_S10_10、mx_s4242_S14_10、mx_s4242_S8_10、mx_s4242_T8R_10、mx_s4242_T8_10、mx_s4243_B0_10、mx_s4243_R10_10、mx_s4243_R14_10、mx_s4243_R20_10、mx_s4243_R8_10、mx_s4243_S10_10、mx_s4243_S14_10、mx_s4243_S8_10、mx_s4243_T8R_10、mx_s4243_T8_10。类别：实验 embedding。
- `snowleopard_768p5s20_3stage.safetensors`（86,864,832 字节）：embedding/视频相关。
- 其余 embeddings 小文件（<100 KiB，合计未逐列）使总数达 289；>100 KiB 共 81 个。

**B-3 其余单体（8 文件 >100 KiB）**

| 字节 | 文件 | 类别 |
|---|---|---|
| 444,473,596 | `background_removal/birefnet.safetensors` | 抠图 |
| 690,592,672 | `latent_upscale_models/minimax_h3_latent_upscaler_3d_fp16.safetensors` | 潜空间放大 |
| 1,799,993,138 | `photomaker/photomaker-v2.bin` | 人脸/照片生成 |
| 375,042,383 | `sams/sam_vit_b_01ec64.pth` | 分割（SAM） |
| 31,072,171 | `ultralytics/yoloe-26s-seg.pt` | 分割检测（YOLO） |
| 66,857,836 | `upscale_models/RealESRGAN_x4plus.safetensors` | 超分放大 |
| 9,791,388 | `vae_approx/taeh3.safetensors` | VAE 近似解码 |
| 275,415,648 | `veda/minimax_h3_t2va_veda_8nfe_600step_preview_fp8.safetensors` | 视频生成蒸馏 |

**B-4 宿主 `models/` 空目录**：`LLM/`（空）、`audio_encoders/`、`clip/`、`clip_vision/`、`configs/`、`controlnet/`、`custom_nodes/`、`detection/`、`diffusers/`、`frame_interpolation/`、`geometry_estimation/`、`gligen/`、`hypernetworks/`、`model_patches/`、`motion_models/`、`onnx/`、`optical_flow/`、`other/`、`poses/`、`style_models/`、`unet/`、`wildcards/`、`yolo/` 均无 >100 KiB 权重（有的仅 0 字节占位）。注意：`unet/` 为真实空目录，网关侧 `unet/` 亦空——diffusion_models 扫描键已覆盖 unet 语义（见 §⑧）。

### C. `C:/Work/ComfyUI-cu130/ComfyUI/` models 之外（8 文件 >100 KiB）

| 字节 | 文件 | 类别/性质 |
|---|---|---|
| 4,219,088 | `custom_nodes/ComfyUI-Drama3/.scratch/TK-D3-FORK-D3/full.safetensors` | 试验夹具（.scratch） |
| 23,992 | `custom_nodes/ComfyUI-Drama3/.scratch/TK-D3-FORK-D2/chain3d.safetensors` | 试验夹具（<100 KiB，点名） |
| 97,016 | `custom_nodes/ComfyUI-Spark-H3/assets/adaln_curve_projection.safetensors` | 节点资产（<100 KiB，点名） |
| 1,230,345 | `custom_nodes/TTS-Audio-Suite/engines/rvc/training/assets/mute/0_gt_wavs/mute40k.spec.pt` | RVC 训练资产 |
| 1,902,521 | `custom_nodes/TTS-Audio-Suite/engines/video/openseeface/models/lm_model0_opt.onnx` | 人脸检测 ONNX |
| 568,302 | `custom_nodes/TTS-Audio-Suite/engines/video/openseeface/models/mnv3_detection_opt.onnx` | 人脸检测 ONNX |
| 51,249,386 ×2 | `output/conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00003_.safetensors` 与 `_ts_neg_00003_.safetensors` | conditioning 输出缓存，非源权重 |
| 25,170,136 ×4 | `output/image-te-compare/{1101,2001}/{pos,neg}_00001_.safetensors` | TE 对照实验输出缓存，非源权重 |

另：`custom_nodes/comfyui_controlnet_aux` 内 3 个 <50 KiB 骨骼 adjmat `.pt`（mano/smpl，10–48 KiB）为节点数据，非权重主体；`TTS-Audio-Suite/runtimes/*` 内 4 个 `.pth` 为 Python site-packages 标记文件（48–151 字节），非权重。宿主根目录无 >100 KiB 权重。

### D. `C:/Work/ComfyUI-cu121/ComfyUI/models/cosyvoice/`（9 文件 >100 KiB，实体，无 junction）

| 字节 | 文件 | 类别 |
|---|---|---|
| 988,097,824 | `Fun-CosyVoice3-0.5B/models/FunAudioLLM--Fun-CosyVoice3-0.5B-2512/snapshots/master/CosyVoice-BlankEN/model.safetensors` | TTS 底模（音频生成） |
| 28,303,423 | `.../snapshots/master/campplus.onnx` | 说话人嵌入 |
| 1,326,216,933 | `.../snapshots/master/flow.decoder.estimator.fp32.onnx` | TTS 流模型 |
| 1,329,116,148 | `.../snapshots/master/flow.pt` | TTS 流模型 |
| 83,202,622 | `.../snapshots/master/hift.pt` | 声码器 |
| 2,024,669,519 | `.../snapshots/master/llm.pt` | TTS 语言主干（音频侧 LLM，见 §③ 边界） |
| 2,024,682,701 | `.../snapshots/master/llm.rl.pt` | TTS RL 主干 |
| 969,451,579 | `.../snapshots/master/speech_tokenizer_v3.batch.onnx` | 语音分词器 |
| 969,451,503 | `.../snapshots/master/speech_tokenizer_v3.onnx` | 语音分词器 |

cu121 其余 `models/*` 子目录为空；cu121 全包除 models 外无 >100 KiB 权重；`extra_model_paths.yaml` 不存在（仅 `.example` 与 tests 夹具）。

### E. `C:/Work/SD-ComfyUI/ComfyUI/models/`（34 文件 >100 KiB，实体）

| 字节 | 文件 | 类别 |
|---|---|---|
| 440,449,768 | `bert-base-uncased/model.safetensors` | 文本编码器（BERT） |
| 603,143,713 | `clipseg/models--CIDAS--clipseg-rd64-refined/snapshots/583b388deb98a04feb3e1f816dcdb8f3062ee205/pytorch_model.bin` | 分割（CLIPSeg） |
| 209,267,595 | `controlnet/body_pose_model.pth` | 姿态检测 |
| 1,445,236,277 | `controlnet/control_sd15_random_color.pth` | 控制网 SD1.5 |
| 1,445,235,023 | `controlnet/control_v11f1e_sd15_tile.pth` | 控制网 SD1.5 |
| 1,445,234,681 | `controlnet/control_v11p_sd15_canny.pth` | 控制网 SD1.5 |
| 1,445,235,707 | `controlnet/control_v11p_sd15_openpose.pth` | 控制网 SD1.5 |
| 153,718,792 | `controlnet/facenet.pth` | 人脸识别 |
| 147,341,049 | `controlnet/hand_pose_model.pth` | 手部姿态 |
| 109,497,761 | `facexlib/detection_Resnet50_Final.pth` | 人脸检测 |
| 938,057,991 | `grounding-dino/groundingdino_swinb_cogcoor.pth` | 接地检测 |
| 693,997,677 | `grounding-dino/groundingdino_swint_ogc.pth` | 接地检测 |
| 9,983,919,738 | `image2text/internlm-xcomposer2-vl-7b/pytorch_model-00001-of-00002.bin` | VLM（多模态理解，见 §③ 边界） |
| 7,350,094,452 | `image2text/internlm-xcomposer2-vl-7b/pytorch_model-00002-of-00002.bin` | VLM（同上） |
| 143,607,619 | `insightface/models/antelopev2/1k3d68.onnx` | 3D 人脸 |
| 5,030,888 | `insightface/models/antelopev2/2d106det.onnx` | 人脸关键点 |
| 1,322,532 | `insightface/models/antelopev2/genderage.onnx` | 性别年龄 |
| 260,665,334 | `insightface/models/antelopev2/glintr100.onnx` | 人脸识别 |
| 16,923,827 | `insightface/models/antelopev2/scrfd_10g_bnkps.onnx` | 人脸检测 |
| 143,607,619 | `insightface/models/buffalo_l/1k3d68.onnx` | 3D 人脸（与 antelopev2 同字节） |
| 5,030,888 | `insightface/models/buffalo_l/2d106det.onnx` | 人脸关键点（同字节） |
| 16,923,827 | `insightface/models/buffalo_l/det_10g.onnx` | 人脸检测 |
| 1,322,532 | `insightface/models/buffalo_l/genderage.onnx` | 性别年龄（同字节） |
| 174,383,860 | `insightface/models/buffalo_l/w600k_r50.onnx` | 人脸识别 |
| 151,108,832 | `loras/FilmVelvia3.safetensors` | LoRA |
| 176,069,933 | `rembg/isnet-anime.onnx` | 抠图 |
| 178,648,008 | `rembg/isnet-general-use.onnx` | 抠图 |
| 44,173,029 | `rembg/silueta.onnx` | 抠图 |
| 175,997,641 | `rembg/u2net.onnx` | 抠图 |
| 176,194,565 | `rembg/u2net_cloth_seg.onnx` | 抠图 |
| 175,997,641 | `rembg/u2net_human_seg.onnx` | 抠图（与 u2net.onnx 同字节） |
| 4,574,861 | `rembg/u2netp.onnx` | 抠图 |
| 375,042,383 | `sams/sam_vit_b_01ec64.pth` | 分割（与 cu130 B-3 同名同字节，见 §⑥） |
| 334,695,179 | `vae/vae-ft-mse-840000-ema-pruned.ckpt` | VAE |

另：`C:/Work/SD-ComfyUI/4xNomos8kSCHAT-L.pth`（331,564,661 字节，放大/评分模型，根目录散落，非 models 内）。

### F. 其他非 LLM 权重库（>1 MiB 抽样全列要点，合计未全量加总）

- `C:/Work/AI-Service/`（评分/换脸服务，非 ComfyUI 宿主）：CLIP-ViT-H-14 `pytorch_model.bin`/`open_clip_pytorch_model.bin` 各 3,944,69x,xxx 字节（多处同字节副本：Score/CLIP-ViT-H-14…、Score/HPSv2/…、Score/PickScore/laion/…）；HPSv2 `HPS_v2.pt` 8,063,374,362、`HPS_v2.1_compressed.pt` 1,972,490,005、`HPS_v2_compressed.pt` 1,972,484,501；PickScore `model.safetensors` 3,944,552,236 ×2（Score/PickScore/yuvalkirstain 与 Score/PickScore_v1）；`facefusion-webapi/.assets/models/` 20+ ONNX（arcface_w600k_r50 174,383,860 与 E 区 buffalo_l 同字节；inswapper_128 554,253,681 ×2：facefusion 与 Score/test/ComfyUI-Portrait-Maker）；Portrait-Maker `face_landmarks.pth` 7,628,335、`face_skin.pth` 53,289,463、`makeup_transfer.pth` 50,475,351；efficiency-nodes `sd15_resizer.pt`/`sdxl_resizer.pt` 各 12,628,977。类别：识别/评分/人脸处理（非 LLM）。
- `C:/Work/SD-Share/`（旧 webui 共享库，>1 MiB 共 229 文件）：`extensions/sd-webui-controlnet/models/` control_*_fp16 8 份各 722,596,338 字节 + t2iadapter_* 7 份（154,004,748 / 154,742,029 / 77,179,015 / 37,385,998）；`models/BLIP/model_base_caption_capfilt_large.pth` 896,081,425；`models/Codeformer/codeformer.pth` 376,637,898；`models/ControlNet/annotator/downloads/`（hed/leres/lineart 等 8 份）；`extensions/.../models/lora/*.pt` 4 份（37,935,329 / 19,132,065 / 19,139,425 ×2）。其余 200+ 文件未逐列（多为 LoRA/VAE/ControlNet 旧库），收归前需另出全量子清单（见 §⑨）。
- `C:/Work/LoRA-Trainer/青龙的AI工具230706/musicgen/`：facebook/musicgen-large `state_dict.bin` 6,514,108,999、`compression_state_dict.bin` 236,001,935；musicgen-melody `state_dict.bin` 2,771,415,924；t5-base `model.safetensors` 891,646,390 + `pytorch_model.bin` 891,691,430（同模型双格式副本）。类别：音频生成（MusicGen，含其 TE t5-base）。
- `C:/Work/LoRA-scripts/`：`huggingface/hub/models--openai--clip-vit-large-patch14/.../pytorch_model.bin` 1,710,671,599（TE）；`output/` LoRA 训练产物 20+ 份（`YuanmingYuan_Prodigy*.safetensors` ~155,888,9xx ×10、`bdsqlsz*.safetensors` ~78,018,8xx ×10 等）。类别：训练产物 LoRA。

### G. 缓存/夹具（非源权重，明确排除出收归实体表但登记在册）

- `C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/`：`cache/cond_cache/*.safetensors`（数十份，最大 80,019,700 ×2 等）、`facade_cache/*_ab_av.safetensors`（4,960,984 / 5,736,408 等）；`.scratch/IMAGE-TE-RESIDUAL-COMPARE-20261225/`、`TE-LEG-RESIDUAL-COMPARE-20261225/` conditioning 副本（25,170,136 / 56,099,050 / 80,019,690 等）。性质：运行缓存/实验输出，可再生。
- `C:/Work/Projects/comfy-split-gateway/.scratch/`：hot_comfy 夹具权重（htclip_s 13,631,488、hto1/hto2/htunet1/htunet2 11,534,336–12,582,912、guard/qa_registered 11,534,336）、`TK-RAM-20261204-44/live/segbridge/*.safetensors`（5,807,448 ×4、14,374,872 ×1）等——测试夹具，非生产权重。
- `C:/Work/Projects/basalt-fork/ops/ref2v_cache*`：`snowleopard_768p5s20_*.safetensors` 14,374,872 ×4（cond 缓存）。
- `C:/Work/Projects/basalt-fork/build/*.bin`：编译产物（expert_tier_* 16–48 MiB 等），非权重。

## ③ LLM 排除清单与依据

排除原则：语言模型本体（对话/推理主干，含 GGUF 量化体与分片 safetensors）不收归网关 models；但其以“扩散/音频/视频/TE 角色”被 ComfyUI 宿主消费的权重仍收归（见边界说明）。

**排除本体（`C:/Work/LLM/`，>1 MiB 共 34 文件，合计 146,185,861,352 字节 ≈ 136 GiB）**：

| 类别 | 路径要点 | 依据 |
|---|---|---|
| Basalt 语言主干 | `LLM/Basalt/models/mtp-bf16/tensors/*.bin`（mtp.layers.0.* 专家/注意力/MLP 分片，单文件最大 3,355,443,200） | 语言模型推理张量，非扩散/TE 宿主消费 |
| Strata 语言主干 | `LLM/Strata/archive/mtp-build/mtp-q2_0.gguf`（889,017,216）；`LLM/Strata/data/packs/iq3_s/dense.bin`（1,538,035,200） | GGUF/量化包语言主干 |
| Claude 系 30B | `LLM/models/Muse-Glimmer-1.5-30B-NVFP4/model-00001~00005-of-00005.safetensors`（2.2–4.5 GiB ×5）+ `...-assistant/model.safetensors`（1,870,224,384） | 30B 语言模型本体 |
| Qwen3.6-27B | `LLM/models/Qwen3.6-27B-GGUF/Qwen3.6-27B-Q4_K_M.gguf`（16,817,244,384）；`Qwen3.6-27B-MTP-GGUF/...-MTP.gguf`（17,106,773,120） | 27B 语言模型 GGUF |
| Qwen3.8-Flash-Next | `LLM/models/Qwen3.8-Flash-Next/IQ3_S/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf`（54,817,524,224）等 | 语言模型 GGUF |

**边界说明（未排除、仍收归的“语言模型形态但宿主角色非 LLM 本体”）**：

- 网关 `text_encoders/` 的 qwen3vl/gemma/qwen_3_4b/qwen_4b 等：以 TE/prompt-upsampler 角色被 ComfyUI 消费，已在网关集中存储，继续收归。
- 网关 `checkpoints/yue2_3b_*`：音频/音乐生成 checkpoint（ComfyUI checkpoint 扫描键），收归。
- 网关 `loras/gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors`：仅 LoRA 增量，非本体，收归。
- cu121 `cosyvoice/.../llm.pt`、`llm.rl.pt`：TTS 语言主干，属音频生成链（models/cosyvoice），建议收归到 `gateway/models/tts/`（见 §⑦），但执行前需与 TTS 插件的加载路径核实（§⑨）。
- `SD-ComfyUI/models/image2text/internlm-xcomposer2-vl-7b/*`（17.3 GiB）：VLM 理解模型，非扩散/TE 宿主消费；**建议排除**（与 LLM 本体同类），如裁定纳入则单列 `gateway/models/vlm/`。
- MusicGen 的 t5-base：TE 角色，收归建议（§⑦）；MusicGen state_dict 本体属音频生成，收归建议。

`C:/Work/ComfyUI-cu130/ComfyUI/models/LLM/` 目录为空（无权重），无排除项。

## ④ extra_model_paths 现状表（全文抄录）

结论先行：**在岗宿主 cu130 没有活动 `extra_model_paths.yaml`**——`main.py:139-141` 仅在 `ComfyUI/extra_model_paths.yaml` 存在时加载，当前该文件不存在（只有 `.example`）；4 个启动 bat（`start_comfyui.bat`、`start_comfyui_tv.bat`、`start_comfyui_vae.bat`、`start_comfyui_pro5000_dit.bat`）均未传 `--extra-model-paths-config`，`user/default/` 下亦无 yaml。故 cu130 当前**纯靠本地 `models/` 目录**工作，网关集中存储靠 §② 的 5 条 junction 生效。`utils/extra_config.load_extra_path_config` 为加载入口（第 6 行起）。

### ④-1 `C:/Work/ComfyUI-cu130/ComfyUI/extra_model_paths.yaml.example`（2,489 字节，mtime 2026-08-06 18:01:40）——全文

```yaml
#Rename this to extra_model_paths.yaml and ComfyUI will load it

#config for comfyui
#your base path should be either an existing comfy install or a central folder where you store all of your models, loras, etc.

#comfyui:
#     base_path: path/to/comfyui/
#     # You can use is_default to mark that these folders should be listed first, and used as the default dirs for eg downloads
#     #is_default: true
#     checkpoints: models/checkpoints/
#     configs: models/configs/
#     loras: models/loras/
#     vae: models/vae/
#     text_encoders: |
#          models/text_encoders/
#          models/clip/
#     diffusion_models: |
#          models/unet/
#          models/diffusion_models/
#     clip_vision: models/clip_vision/
#     style_models: models/style_models/
#     embeddings: models/embeddings/
#     diffusers: models/diffusers/
#     vae_approx: models/vae_approx/
#     controlnet: |
#          models/controlnet/
#          models/t2i_adapter/
#     gligen: models/gligen/
#     upscale_models: models/upscale_models/
#     latent_upscale_models: models/latent_upscale_models/
#     custom_nodes: custom_nodes/
#     datasets: datasets/
#     hypernetworks: models/hypernetworks/
#     photomaker: models/photomaker/
#     classifiers: models/classifiers/
#     model_patches: models/model_patches/
#     audio_encoders: models/audio_encoders/
#     background_removal: models/background_removal/
#     frame_interpolation: models/frame_interpolation/
#     geometry_estimation: models/geometry_estimation/
#     optical_flow: models/optical_flow/
#     detection: models/detection/


#config for a1111 ui
#all you have to do is uncomment this (remove the #) and change the base_path to where yours is installed

#a1111:
#     base_path: path/to/stable-diffusion-webui/
#     checkpoints: models/Stable-diffusion
#     configs: models/Stable-diffusion
#     vae: models/VAE
#     loras: |
#          models/Lora
#          models/LyCORIS
#     upscale_models: |
#                   models/ESRGAN
#                   models/RealESRGAN
#                   models/SwinIR
#     embeddings: embeddings
#     hypernetworks: models/hypernetworks
#     controlnet: models/ControlNet


# For the canonical list of supported keys and extensions, see folder_paths.py.

#other_ui:
#    base_path: path/to/ui
#    checkpoints: models/checkpoints
#    gligen: models/gligen
#    custom_nodes: path/custom_nodes
```

### ④-2 `C:/Work/ComfyUI-cu130/ComfyUI/tests/execution/extra_model_paths.yaml`（73 字节，mtime 2026-01-18 20:51:28）——全文（仅测试夹具，不被启动加载）

```yaml
# Config for testing nodes
testing:
    custom_nodes: testing_nodes
```

### ④-3 `C:/Work/ComfyUI-cu121/ComfyUI/extra_model_paths.yaml.example`（1,527 字节，mtime 2026-12-06 02:43:41）——全文

```yaml
#Rename this to extra_model_paths.yaml and ComfyUI will load it


#config for a1111 ui
#all you have to do is change the base_path to where yours is installed
a111:
    base_path: path/to/stable-diffusion-webui/

    checkpoints: models/Stable-diffusion
    configs: models/Stable-diffusion
    vae: models/VAE
    loras: |
         models/Lora
         models/LyCORIS
    upscale_models: |
                  models/ESRGAN
                  models/RealESRGAN
                  models/SwinIR
    embeddings: embeddings
    hypernetworks: models/hypernetworks
    controlnet: models/ControlNet

#config for comfyui
#your base path should be either an existing comfy install or a central folder where you store all of your models, loras, etc.

#comfyui:
#     base_path: path/to/comfyui/
#     # You can use is_default to mark that these folders should be listed first, and used as the default dirs for eg downloads
#     #is_default: true
#     checkpoints: models/checkpoints/
#     clip: models/clip/
#     clip_vision: models/clip_vision/
#     configs: models/configs/
#     controlnet: models/controlnet/
#     diffusion_models: |
#                  models/diffusion_models
#                  models/unet
#     embeddings: models/embeddings/
#     loras: models/loras/
#     upscale_models: models/upscale_models/
#     vae: models/vae/

#other_ui:
#    base_path: path/to/ui
#    checkpoints: models/checkpoints
#    gligen: models/gligen
#    custom_nodes: path/custom_nodes
```

### ④-4 `C:/Work/ComfyUI-cu121/ComfyUI/tests/inference/extra_model_paths.yaml`（89 字节，mtime 2026-12-06 02:43:41）——全文（测试夹具）

```yaml
# Config for testing nodes
testing:
    custom_nodes: tests/inference/testing_nodes
```

### ④-5 `C:/Work/ComfyUI-cu126.deprecated/ComfyUI_windows_portable/ComfyUI/extra_model_paths.yaml`（5,303 字节，mtime 2026-07-09 20:13:12）——全文（废弃包，全部指向 NAS `//NAS65A682/...` 与 `C:/Work/SD-webui-10002-Flexible/`，无一指向网关）

```yaml
#Rename this to extra_model_paths.yaml and ComfyUI will load it

#config for a1111 ui
#all you have to do is change the base_path to where yours is installed
a1111:
    base_path: C:/Work/SD-webui-10002-Flexible/

    checkpoints: |
        //NAS65A682/SD-Share/models/Stable-diffusion
        //NAS65a682/AI/Resource/Models/CKPT
        //NAS65A682/SD-Share/models/inpaint
    configs: //NAS65A682/SD-Share/models/Stable-diffusion
    animatediff_models: //NAS65A682/SD-Share/models/AnimateDiff
    birefnet: //NAS65A682/SD-Share/models/BiRefNet
    blip: //NAS65A682/SD-Share/models/Blip
    clip: |
        //NAS65A682/SD-Share/models/Clip
        //NAS65A682/SD-Share/models/Clip/clip_image_encoder
        //NAS65A682/SD-Share/models/Clip_vision
        //NAS65a682/AI/Resource/Models/CKPT/Flux/Clip
        //NAS65A682/SD-Share/models/Clip/clip_text_encoder
        //NAS65a682/AI/Resource/Models/CKPT/HunYuanDiT/t2i_1.1/clip_text_encoder
        //NAS65a682/AI/Resource/Models/CKPT/Kolors/text_encoder
        //NAS65A682/SD-Share/models/Clip
    clip_vision: |
        //NAS65A682/SD-Share/models/Clip/clip_image_encoder
        //NAS65A682/SD-Share/models/Clip_vision
        //NAS65a682/AI/Resource/Models/Clip/image_encoders
    clip_text_encoder: |
        //NAS65A682/SD-Share/models/Clip/clip_text_encoder
        //NAS65a682/AI/Resource/Models/CKPT/Flux/Clip
        //NAS65a682/AI/Resource/Models/CKPT/HunYuanDiT/t2i_1.1/clip_text_encoder
        //NAS65a682/AI/Resource/Models/CKPT/Kolors/text_encoder
        //NAS65a682/AI/Resource/Models/Clip/text_encoders
    clipseg: //NAS65A682/SD-Share/models/Clip_seg
    codeformer: //NAS65A682/SD-Share/models/Codeformer
    controlnet: |
        //NAS65A682/SD-Share/models/ControlNet
        //NAS65a682/AI/Resource/Models/ControlNet
    diffusers: //NAS65a682/AI/Resource/Models/CKPT
    dlib: //NAS65A682/SD-Share/models/Dlib
    # embeddings = 文本反转模型
    embeddings: //NAS65A682/SD-Share/models/embeddings
    FaceRestore: |
        //NAS65A682/SD-Share/models/FaceRestore
        //NAS65A682/SD-Share/models/Codeformer
    facexlib: //NAS65A682/SD-Share/models/facexlib
    frame_enhancer: //NAS65A682/SD-Share/models/Facefusion
    grounding-dino: //NAS65A682/SD-Share/models/Segment/GroundingDINO
    hypernetworks: //NAS65A682/SD-Share/models/hypernetworks
    inpaint: //NAS65A682/SD-Share/models/inpaint
    insightface: //NAS65A682/SD-Share/models/insightface
    instantid: //NAS65A682/SD-Share/models/IP-Adapter/InstantID
    ipadapter: //NAS65A682/SD-Share/models/IP-Adapter
    Janus: //NAS65a682/AI/Resource/Models/LLM
    LLM: //NAS65a682/AI/Resource/Models/LLM
    loras: |
        //NAS65A682/SD-Share/models/Lora
        //NAS65A682/SD-Share/models/LyCORIS
        //NAS65a682/AI/Resource/Models/LoRA
    onnx: //NAS65A682/SD-Share/models/insightface
    Rembg: //NAS65A682/SD-Share/models/Rembg
    Segment: |
        //NAS65A682/SD-Share/models/Segment/SAM
        //NAS65A682/SD-Share/models/Segment/SAM2
        //NAS65A682/SD-Share/models/ultralytics/segm
        //NAS65A682/SD-Share/models/Segment/GroundingDINO
        //NAS65A682/SD-Share/models/Rembg
    sams: //NAS65A682/SD-Share/models/Segment/SAM
    sam2: //NAS65A682/SD-Share/models/Segment/SAM2
    style_models: |
        //NAS65A682/SD-Share/models/Sdxl_styles
        //NAS65A682/SD-Share/models/ControlNet
        //NAS65a682/AI/Resource/Models/Style
    ultralytics: //NAS65A682/SD-Share/models/ultralytics
    ultralytics_bbox: //NAS65A682/SD-Share/models/ultralytics/bbox
    ultralytics_segm: //NAS65A682/SD-Share/models/ultralytics/segm
    unet: |
        //NAS65A682/SD-Share/models/UNET
        //NAS65a682/AI/Resource/Models/CKPT/Kolors/unet
        //NAS65a682/AI/Resource/Models/CKPT/Flux/unet
        //Nas65a682/ai/Resource/Models/CKPT/wan/unet
        //Nas65a682/ai/Resource/Models/CKPT/Ideogram
        //NAS65A682/SD-Share/models/CKPT/ZImage
        //Nas65a682/ai/Resource/Models/CKPT/QwenImage
        //Nas65a682/ai/Resource/Models/CKPT/HunYuanVideo
        //Nas65a682/ai/Resource/Models/CKPT/PixelDiT
        //Nas65a682/ai/Resource/Models/CKPT/BooguImage
        //Nas65a682/ai/Resource/Models/CKPT/LongCat
        //Nas65a682/ai/Resource/Models/CKPT/Krea
    upscale_models: |
        //NAS65A682/SD-Share/models/HATGAN
        //NAS65A682/SD-Share/models/ESRGAN
        //NAS65A682/SD-Share/models/RealESRGAN
        //NAS65A682/SD-Share/models/SwinIR
        //NAS65A682/SD-Share/models/GigaGAN
    vae: |
        //NAS65A682/SD-Share/models/VAE
        //NAS65a682/AI/Resource/Models/CKPT/Flux/VAE
        //NAS65a682/AI/Resource/Models/CKPT/SDXL/VAE
        //NAS65A682/SD-Share/models/VAE
    vae_approx: //NAS65A682/SD-Share/models/VAE_approx
    ViT: //NAS65A682/SD-Share/models/ViT

    fonts: //NAS65A682/ai/Resource/Fonts/

#other_ui:
#    base_path: path/to/ui
#    checkpoints: models/checkpoints
#    gligen: models/gligen
#    custom_nodes: path/custom_nodes
```

### ④-6 `C:/Work/ComfyUI-cu126.deprecated/ComfyUI_windows_portable/ComfyUI/extra_model_paths.yaml.example`（存在，未逐行抄录；与 ④-5 同包示例文件，内容为通用模板，非活动配置）

### ④-7 `C:/Work/SD-ComfyUI/ComfyUI/extra_model_paths.yaml`（1,959 字节，mtime 2025-06-17 08:43:00）——全文（旧包，全部指向 NAS，无一指向网关）

```yaml
#Rename this to extra_model_paths.yaml and ComfyUI will load it

#config for a1111 ui
#all you have to do is change the base_path to where yours is installed
a1111:
    base_path: C:/Work/SD-webui-10002-Flexible/

    checkpoints: //NAS65A682/SD-Share/models/Stable-diffusion
    configs: //NAS65A682/SD-Share/models/Stable-diffusion
    blip: //NAS65A682/SD-Share/models/Blip
    clip: //NAS65A682/SD-Share/models/Clip_vision
    clip_vision: |
        //NAS65A682/SD-Share/models/Clip_vision
        //Nas65a682/ai/Resource/Models/Clip/vision_encoders
    clipseg: //NAS65A682/SD-Share/models/Clip_seg
    controlnet: //NAS65A682/SD-Share/models/ControlNet
    embeddings: //NAS65A682/SD-Share/models/embeddings
    facexlib: //NAS65A682/SD-Share/models/facexlib
    grounding-dino: //NAS65A682/SD-Share/models/Segment/GroundingDINO
    hypernetworks: //NAS65A682/SD-Share/models/hypernetworks
    inpaint: //NAS65A682/SD-Share/models/inpaint
    insightface: //NAS65A682/SD-Share/models/insightface
    instantid: //NAS65A682/SD-Share/models/IP-Adapter/InstantID
    ipadapter: //NAS65A682/SD-Share/models/IP-Adapter
    loras: |
         //NAS65A682/SD-Share/models/Lora
         //NAS65A682/SD-Share/models/LyCORIS
    rembg: //NAS65A682/SD-Share/models/rembg
    sams: //NAS65A682/SD-Share/models/Segment/SAM
    style_models: |
                  //NAS65A682/SD-Share/models/Sdxl_styles
                  //NAS65A682/SD-Share/models/ControlNet
    unet: //NAS65A682/SD-Share/models/UNET
    upscale_models: |
                  //NAS65A682/SD-Share/models/ESRGAN
                  //NAS65A682/SD-Share/models/RealESRGAN
                  //NAS65A682/SD-Share/models/SwinIR
    vae: //NAS65A682/SD-Share/models/VAE
    vae_approx: //NAS65A682/SD-Share/models/VAE_approx

#other_ui:
#    base_path: path/to/ui
#    checkpoints: models/checkpoints
#    gligen: models/gligen
#    custom_nodes: path/custom_nodes
```

### ④-8 `C:/Work/SD-ComfyUI/ComfyUI/extra_model_paths.yaml.example`（存在，通用模板，非活动配置，未逐行抄录）

汇总：活动 yaml 仅 2 个（④-5 废弃包、④-7 旧包，均指 NAS）；在岗 cu130 与 cu121 均无活动 yaml；**无任何 yaml 指向网关 `gateway/models/`**。网关集中存储目前仅靠 cu130 的 5 条目录 junction 生效。

## ⑤ 网关 models 现状

- 子目录结构（7 个）：`checkpoints/`、`clip/`、`diffusion_models/`、`loras/`、`text_encoders/`、`unet/`、`vae/`。全部实体清单见 §②-A（83 文件 >100 KiB，452,416,652,951 字节）。
- 占位文件（0 字节，7 个）：`checkpoints/put_checkpoints_here`、`clip/put_clip_or_text_encoder_models_here`、`diffusion_models/put_diffusion_model_files_here`、`loras/put_loras_here`、`text_encoders/put_text_encoder_files_here`、`unet/put_unet_files_here`、`vae/put_vae_here`。
- `.gitignore`（`C:/Work/Projects/token-ledger-proxy/.gitignore` 第 9–10 行）：

  ```
  # MMD weights central store — runtime data plane, never commit (TK-MAINT-MMDMODELS-CENTRAL-20261222-1)
  gateway/models/
  ```

  即网关 models 整目录忽略、永不提交（运行数据面）。注意：新增子目录（如 §⑦ 建议的 `embeddings/`、`tts/`）自动落入该忽略规则，无需改 .gitignore。
- 已有 vs 缺失：已收归 5 族（checkpoints/diffusion_models/loras/text_encoders/vae）；**缺失**：embeddings（宿主 289 文件全在本地）、TTS（IndexTTS/qwen3_tts/cosyvoice 全在宿主/cu121 本地）、background_removal、latent_upscale_models、photomaker、sams、ultralytics、upscale_models、vae_approx、veda、controlnet、clip、clip_vision、diffusers、audio_encoders 等宿主扫描键均无网关子目录。`unet/`、`clip/` 仅占位（与宿主侧同样为空，diffusion 扫描键已由 diffusion_models 覆盖）。

## ⑥ 重复 / 孤儿 / 混杂风险面

1. **同名同字节强疑似实体副本（未哈希，须执行前 sha256 定谳）**：
   - `sam_vit_b_01ec64.pth`（375,042,383 字节）×2：cu130 `models/sams/` 与 SD-ComfyUI `models/sams/`——两实体，收归后一删一 junction。
   - `semantic_codec/model.safetensors` 与 `semantic_codec_model.safetensors`（177,183,712 ×2，cu130 TTS 内）；`Qwen3-TTS-12Hz-1.7B-VoiceDesign/speech_tokenizer/model.safetensors` 与 `Qwen3-TTS-Tokenizer-12Hz/model.safetensors`（682,293,092 ×2）；`u2net.onnx` 与 `u2net_human_seg.onnx`（175,997,641 ×2，SD-ComfyUI rembg）；insightface antelopev2 与 buffalo_l 的 1k3d68/2d106det/genderage（同字节三组）；`arcface_w600k_r50.onnx`（174,383,860，AI-Service facefusion 与 SD-ComfyUI buffalo_l）；`inswapper_128.onnx`（554,253,681 ×2，AI-Service 两处）；CLIP-ViT-H `pytorch_model.bin` 3,944,736,097 ×3 与 `open_clip_pytorch_model.bin` 3,944,692,325 ×3（AI-Service 三处）；PickScore `model.safetensors` 3,944,552,236 ×2；MusicGen t5-base 双格式（safetensors 891,646,390 vs pytorch_model.bin 891,691,430，非同字节，属双格式冗余）。
2. **同字节异名（未定谳副本，可能是不同权重恰同尺寸，禁凭字节判定）**：网关 loras `krea2_*` 9 份各 469,291,992（风格 LoRA，极可能各异内容）；`minimax_h3_*` diffusion 3 份各 20,970,379,616（fl2va/hybrid/ref2va 三变体）；`boogu_image_turbo_*` 1,353,036,872 ×2；`MiniMax-H3-FL2VA/Ref2VA-Acc-8Step` 1,372,450,680 ×2；`flux2-vae`/`flux3-vae` 336,211,292 ×2；`krea2_raw`/`krea2_turbo` 13,492,686,496 ×2。收归/去重前必须 sha256。
3. **宿主混杂面**：cu130 `models/` 38 个子目录中仅 5 个是 junction，其余 33 个为真实目录（含 289 个 embeddings、14 个 TTS、8 个单体）；宿主侧“已集中”与“未集中”并存，易误判为已收归。
4. **断链**：`find -xtype l` 全扫仅 1 条断链，与权重无关：`C:/Work/SD-ComfyUI/ComfyUI/web/extensions/pysssss/WD14Tagger -> /c/Work/SD-ComfyUI/ComfyUI/custom_nodes/ComfyUI-WD14-Tagger/js`（目标不存在）。5 条网关 junction 均可达，无断链。
5. **非 models 散落权重**：`C:/Work/SD-ComfyUI/4xNomos8kSCHAT-L.pth`（331,564,661，根目录）；`custom_nodes/` 内 TTS-Audio-Suite 与 openseeface 内嵌权重 3 份（§②-C）；`AI-Service/` 评分/换脸模型库（非 ComfyUI 宿主体系）；`SD-Share/` 229 份旧库；`LoRA-scripts/output/` 训练产物。
6. **NAS 依赖面**：④-5、④-7 全部指向 `//NAS65A682/...`；本机 SD-webui 三包无本地权重，模型全靠 NAS extra yaml。NAS 可达性未测（只读普查未 ping/挂载验证，见 §⑨）。

## ⑦ 收归建议落点与停机窗口分级（只判不做）

落点命名：沿用宿主扫描键名（`gateway/models/<扫描键>/`），与 §⑤ 现有 7 目录一致；新增目录自动被 .gitignore 覆盖。

| 建议落点 | 收归对象 | 分级 |
|---|---|---|
| `gateway/models/embeddings/` | cu130 `models/embeddings/` 289 文件（1.03 GiB） | **热生效**：先建网关目录并搬入实体，再把宿主 `embeddings/` 换为 junction（与既有 5 族同法）；搬迁瞬间宿主需停写（facade 持续写 embedding 产物），建议停机窗口内做、且需裁决 facade 产物是否纳入集中（见 §⑨-3） |
| `gateway/models/tts/`（新增键） | cu130 `models/TTS/`（IndexTTS-2.5、qwen3_tts）、cu121 `models/cosyvoice/`（9 文件，8.9 GiB） | **需停机窗口**：TTS 插件加载路径以宿主 models/TTS 为锚（未见 extra yaml 覆盖），搬迁须在 TTS 宿主停机时做；cosyvoice 在 cu121 包内，cu121 非在岗，搬迁可空档做，但需先核 TTS 插件是否读 cu121 路径 |
| `gateway/models/background_removal/`、`latent_upscale_models/`、`photomaker/`、`sams/`、`ultralytics/`、`upscale_models/`、`vae_approx/`、`veda/` | B-3 八单体（合计约 3.8 GiB） | **热生效**：建目录→搬实体→宿主子目录换 junction；单体文件小、数量少，停机窗口内批量完成即可 |
| `gateway/models/controlnet/`、`clip/`、`clip_vision/`、`diffusers/`、`audio_encoders/` 等 | 暂无宿主实体（空目录） | **零成本**：只建空目录 + 占位（或直接靠 §⑧ yaml 指向网关空目录），无搬迁 |
| `gateway/models/musicgen/` 或并入 `diffusion_models/`+`text_encoders/` | LoRA-Trainer MusicGen state_dict（8.8 GiB）+ t5-base（0.9 GiB） | **空档可做**：非在岗宿主消费；t5-base 按 TE 角色进 `text_encoders/`，MusicGen 本体建议独立 `musicgen/` 键（需核插件加载键） |
| `gateway/models/score/` 或维持原地 | AI-Service 评分/换脸库 | **建议不收归**（非 ComfyUI 宿主扫描键，服务独立进程）；若裁定收归，需先定义扫描键 |
| SD-Share 229 份、LoRA-scripts/output、SD-ComfyUI 旧包 34 份 | 旧 webui/训练产物 | **建议不收归**（历史归档性质）；若收归需先出全量子清单并裁决 NAS 依赖（§⑨） |
| `gateway/models/vlm/`（可选） | internlm-xcomposer2-vl-7b（17.3 GiB） | **建议排除**（VLM 本体同 §③ LLM 类）；裁定纳入才建键 |

停机窗口分级总览：**A 级（必须停机窗口）**：embeddings（facade 写）、TTS（IndexTTS/qwen3_tts/cosyvoice 加载路径锚定）。**B 级（热生效/空档）**：B-3 八单体、空目录补建、MusicGen、SD-ComfyUI 旧包。**C 级（不收归）**：LLM 本体（§③）、AI-Service 评分库、SD-Share 旧库、缓存/夹具（§②-G）。

## ⑧ 统一 extra_model_paths 目标形制草案（只落草案，不写任何 yaml）

设计要点（复刻现宿主扫描键闭集，全部相对网关 `base_path`）：

```yaml
# 网关权威定义（草案，存放建议：gateway/models/extra_model_paths.yaml）
# 各宿主 ComfyUI/extra_model_paths.yaml 仅含一行 base_path 指向网关，或直接引用本文件。
gateway:
    base_path: C:/Work/Projects/token-ledger-proxy/gateway/models/
    is_default: true
    checkpoints: checkpoints/
    configs: configs/
    loras: loras/
    vae: vae/
    text_encoders: |
        text_encoders/
        clip/
    diffusion_models: |
        unet/
        diffusion_models/
    clip_vision: clip_vision/
    style_models: style_models/
    embeddings: embeddings/
    diffusers: diffusers/
    vae_approx: vae_approx/
    controlnet: |
        controlnet/
        t2i_adapter/
    gligen: gligen/
    upscale_models: upscale_models/
    latent_upscale_models: latent_upscale_models/
    custom_nodes: C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/
    hypernetworks: hypernetworks/
    photomaker: photomaker/
    classifiers: classifiers/
    model_patches: model_patches/
    audio_encoders: audio_encoders/
    background_removal: background_removal/
    frame_interpolation: frame_interpolation/
    geometry_estimation: geometry_estimation/
    optical_flow: optical_flow/
    detection: detection/
    sams: sams/
    ultralytics: ultralytics/
    yolo: yolo/
    photomaker: photomaker/
    tts: tts/
    veda: veda/
    onnx: onnx/
```

宿主侧派生形制（每个 ComfyUI 包 `extra_model_paths.yaml`）：

```yaml
# 宿主派生：仅指向网关权威定义
# 方案 A（推荐，单点维护）：宿主不自带 yaml，启动脚本加 --extra-model-paths-config "C:/Work/Projects/token-ledger-proxy/gateway/models/extra_model_paths.yaml"
# 方案 B：宿主 yaml 仅含一行：
#   gateway: !include C:/Work/Projects/token-ledger-proxy/gateway/models/extra_model_paths.yaml  # 需核 ComfyUI yaml 解析是否支持 include（未证，见 §⑨-4）
```

说明：①扫描键闭集以 cu130 `.example`（④-1）为准，补入宿主实际存在但示例缺失的 `sams/`、`ultralytics/`、`yolo/`、`veda/`、`onnx/`、`tts/`；②`custom_nodes` 保持宿主本地（插件不收归网关）；③`diffusion_models` 保留 `unet/` 前置（兼容旧 unet 扫描键）；④草案中 `base_path` 用 Windows 绝对路径（`C:/...`），与 NAS yaml 的 `//` UNC 写法区分——网关本机路径无 UNC 需求；⑤本轮未验证 `is_default`、`tts`/`veda` 等自定义键是否被 folder_paths 识别（见 §⑨-4），落地前需以代码核实。

## ⑨ 未证项

1. **重复定谳未做**：全部“同字节”结论仅凭字节数，未算 sha256；§⑥-1/⑥-2 的副本与否须执行前逐对哈希定谳。
2. **NAS 可达性未测**：`//NAS65A682/...` 是否可达、SD-Share 实际权重是否在 NAS 上，本轮未验证（只读普查未做网络探测）。
3. **facade embedding 写入语义未核**：cu130 `models/embeddings/` 的 facade_* 是否由网关运行时持续写入（影响 embeddings 收归的停机窗口与是否纳入集中）；本轮仅枚举，未追踪写入方代码。
4. **自定义扫描键合法性未核**：`tts`、`veda`、`sams`、`ultralytics`、`yolo`、`onnx` 是否在当前 ComfyUI `folder_paths.py` 键闭集中、`is_default` 行为、yaml `!include` 是否支持——均未读代码核实，§⑧ 草案待核。
5. **SD-Share 全量未逐列**：229 份 >1 MiB 权重仅列要点（§②-F）；若裁定收归需另出全量子清单。
6. **TTS/cosyvoice 加载路径未核**：TTS 插件实际从宿主 `models/TTS` 还是 extra yaml/绝对路径加载，未追踪插件代码；cosyvoice 在 cu121 包内的消费方未确认。
7. **cu126 示例文件未逐行抄录**：④-6、④-8 仅确认存在（通用模板），如需全文可另读。
8. **小于 100 KiB 的权重未全量枚举**：主表阈值 100 KiB 以下仅点名（feat2.pt、adjmat、adaln 等）；如需零遗漏需降阈值重扫（预计增量以 KB 级节点数据为主）。
9. **网关 `clip/`、`unet/` 为空**：是否有工作流实际依赖这两个键未核（当前宿主侧亦空，风险低但未证）。
10. **无 `.sft` 文件**：全机扫描根内未发现 `.sft` 扩展名权重（`.sft` 可能是误植扩展名，已按票面范围纳入枚举但零命中）。

---

- 报告落盘：`C:/Work/Projects/token-ledger-proxy/.collab/evidence/WEIGHTS-INVENTORY-GATEWAY-MODELS-20261228.md`
- 本轮零写操作（除本报告）、零移动/删除、零 junction 变更、零进程操作、零 prompt 提交。

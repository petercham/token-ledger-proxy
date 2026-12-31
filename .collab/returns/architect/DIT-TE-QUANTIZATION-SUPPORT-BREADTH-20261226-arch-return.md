# 回流件：DIT-TE-QUANTIZATION-SUPPORT-BREADTH-20261226

- 席位：架构席（dit-te-compat-arch）· 日期：2026-12-26
- 交付：`.collab/evidence/DIT-TE-QUANTIZATION-SUPPORT-BREADTH-20261226.md`（新建）+ 本回流件
- 纪律：全程只读；零改代码/权重/配置、零进程操作、零提交图、零 /free。ComfyUI git 历史只读查询。

四问判词：

1. **全局框架：成立且统一。** `comfy/quant_ops.py` `QUANT_ALGOS` 注册 9 种格式（fp8×2 / nvfp4 / mxfp8 / int8_tensorwise（含 convrot）/ convrot_w4a4 / asym_w4a8_int8 / w6a8_int8），经 `comfy/ops.py` `mixed_precision_ops` 的 Linear/Embedding/MoEExperts + CastBiasWeightContext 统一承载，DiT 与 TE 共用同一框架。MXFP4 不存在（全仓零命中）；int8 仅 int8_tensorwise 一族。
2. **DiT 更细致：部分成立，仅限模板供给面。** 引擎层 DiT 与 TE 共用同一 SDPA/量化分发，无 DiT 专属量化分支；官方 blueprints 中 int8_convrot 模板 20 个、DiT 侧占多数（权重发布节奏），但 flux 等 DiT 无 convrot 特化代码（`comfy/ldm/` 内 convrot 仅 wan/model_animate2 与 seedvr/vae）。反例：minimax_music DiT 本身纯 fp16。
3. **TE 跟进薄弱 / 孤例论：不成立。** TE 通用量化入口完整：`llama_detect`（hunyuan_video.py:11-23）与 `t5_xxl_detect`（sd3_clip.py:23-33）统一探测 `comfy_quant`；`SDClipModel`（sd1_clip.py:109-120）有 quant_config 时走 mixed_precision_ops。官方模板量化 TE 不止 minimax_music：gemma4_e2b_it / qwen3vl_8b_joyimage_edit int8_convrot、qwen3vl_32b nvfp4_awq、qwen3vl_4b / umt5_xxl fp8。真实差别是 TE 的 `full_precision_mm=True`（反量化后通用 matmul）取舍，非缺失。
4. **时序「很晚」：不成立（框架与 TE 入口均早于 minimax_music）。** git 可达（12176 提交）：混合精度系统 8817f8fc1（2025-10-28）→ nvfp4 2026-01-05 → mxfp8 2026-03-14 → int8 1a510f042（2026-06-25）→ convrot int4 2026-07-09 → MiniMax-H3 57500fc5b（2026-08-02）→ minimax_music efd4e951a（2026-08-13）。minimax_music 晚于 int8 约 7 周、晚于 H3 仅 11 天；TE 家族量化入口随框架诞生即在岗。「官方包」本地无 model pack 载体（仅 blueprint HuggingFace URL 引用），覆盖面判边界未证。

关键锚点：`comfy/quant_ops.py:211-265`；`comfy/ops.py:1301-1375,1454-1870,1872-1885,1903-1930`；`comfy/model_management.py:2030-2120`；`comfy/model_detection.py:1382-1384`；`comfy/text_encoders/hunyuan_video.py:11-23`；`sd3_clip.py:23-33`；`comfy/sd1_clip.py:109-120`；`comfy/text_encoders/minimax_music.py:68-75`；`gpt_oss.py:488-491`；DiT 抽样 `ldm/flux/layers.py:175,291`、`ldm/wan/model.py:9,44`、`ldm/hunyuan_video/model.py:66,94`、`ldm/pixart/blocks.py:35-38`；blueprints int8_convrot 20 模板。

未证项：官方 model pack 内容与时序（无本地载体）；blueprints 量化权重实际 comfy_quant 分布（权重本体不在仓内，以文件名推断）；各 TE 构造器 full_precision_mm 实际取值未全量核；jina_clip_2/sam3_clip 等未接量化入口的文件是否经其他路径支持量化；DiT 量化乘法在 sm89/sm120 的实际命中；MXFP4 在其他分支是否存在（当前 HEAD 零命中）。

# DIT-TE-QUANTIZATION-SUPPORT-BREADTH-20261226：DiT / TE 量化支持广度与时序只读定谳

- 席位：架构席（dit-te-compat-arch）· 日期：2026-12-26
- 纪律：全程只读；零改代码/权重/配置、零进程操作、零向宿主提交图、零 /free。ComfyUI 仓 git 历史只读查询（`log`/`show`/`grep`），源码现读 file:line，blueprints 只读扫描。唯一新建文件＝本报告与回流件 `.collab/returns/architect/DIT-TE-QUANTIZATION-SUPPORT-BREADTH-20261226-arch-return.md`。
- 用户新陈述（待核实）：「ComfyUI 对 DiT 权重的标准型号和 int8 及官方包里的型号都有更细致的量化和引擎优化；但是 TE 看起来跟进 int8_convrot 很晚，甚至很多的 TE 根本没有做相应的细致工作。」
- 前轮基线：`.collab/evidence/DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226.md`（minimax_music TE 的 int8_convrot 机制、DiT fp16 通用路径）。

## §一 结论先行（四问判词）

1. **全局量化框架：成立且统一。** comfy 侧经 `comfy/quant_ops.py` `QUANT_ALGOS` 注册 9 种格式（float8_e4m3fn / float8_e5m2 / nvfp4 / mxfp8 / int8_tensorwise（含 convrot）/ convrot_w4a4 / asym_w4a8_int8 / w6a8_int8），经 `comfy/ops.py` `mixed_precision_ops` 的 `Linear`/`Embedding`/`MoEExperts` + `CastBiasWeightContext` 统一承载，DiT 与 TE 共用同一框架。**不存在 DiT 专属量化框架、TE 另有劣质框架**。MXFP4 不存在（全仓 grep 零命中）；int8 仅 `int8_tensorwise` 一族，无独立 `int8` 格式名。
2. **DiT 更细致：部分成立但须限定为「官方模板权重供给」而非「引擎代码细致程度」。** 引擎层：DiT 家族（flux/wan/hunyuan_video/pixart/minimax_music）普遍走 `operations.Linear` + `ComfyAttention` + `optimized_attention`，与 TE 共用同一 SDPA/量化分发；量化支持由 `model_config.quant_config`（`detect_layer_quantization`）统一触发，DiT 无专属分支。官方 blueprints 中 int8_convrot 权重 20 个模板、DiT 侧（unet_name）占多数（wan/ltx/mage-flow/krea2/h3 等），故「DiT 侧量化型号多」在**模板供给面**成立；但引擎代码层无证据表明 DiT 量化路径比 TE 更细致——TE 的 int8_convrot 走的是同一 `TensorWiseINT8Layout` 与同一 `int8_linear`。反例：minimax_music DiT 本身为纯 fp16 权重（上轮定谳），flux DiT 无任何 convrot 特化代码（`comfy/ldm/` 内 convrot 仅命中 `wan/model_animate2.py` 与 `seedvr/vae.py`）。
3. **TE 跟进薄弱 / 孤例论：不成立。** TE 家族通用量化入口完整且早于 minimax_music：`llama_detect`（`hunyuan_video.py:11-23`）与 `t5_xxl_detect`（`sd3_clip.py:23-33`）对全部 llama/T5 系 TE 统一探测 `comfy_quant` 并注入 `quantization_metadata`；`SDClipModel`（`sd1_clip.py:109-120`）有 `quant_config` 时走 `mixed_precision_ops(full_precision_mm=True)`，`minimax_music.py:68-75` 与 `gpt_oss.py:488-491` 直接走 `mixed_precision_ops`。官方 blueprints 的 TE 量化型号不止 minimax_music：`gemma4_e2b_it_int8_convrot`、`qwen3vl_8b_joyimage_edit_int8_convrot`、`gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot`（int8_convrot）、`qwen3vl_32b_minimax_h3_nvfp4_awq`、`qwen3vl_4b_fp8_scaled`、`umt5_xxl_fp8_e4m3fn_scaled`（fp8/nvfp4）。**minimax_music 的 int8_convrot 是 TE 家族中普通的一例，非孤例。** 真正的差别是：`full_precision_mm=True` 的 TE 路径（`sd1_clip.py:114`）走反量化后通用 matmul 而非量化乘法——这是 TE 侧的保守选择，不是「没有做细致工作」。
4. **时序「很晚」：不成立（框架与 TE 家族入口均早于 minimax_music）。** git 历史可达（12176 提交）：混合精度量化系统 `8817f8fc1`（2025-10-28）→ nvfp4 `6da00dd89`（2026-01-05）→ mxfp8 `1c5db7397`（2026-03-14）→ int8 `1a510f042`（2026-06-25）→ convrot int4 `73e84d5ec`（2026-07-09）→ convrot embedding `3d41e3ea4`（2026-07-28）→ MiniMax-H3（首个 convrot DiT+TE 官方支持）`57500fc5b`（2026-08-02）→ **minimax_music TE `efd4e951a`（2026-08-13）**。minimax_music 晚于框架约 9 个月、晚于 int8 约 7 周；「跟进 int8_convrot 很晚」对 minimax_music 本身成立，但**TE 家族的量化入口（llama_detect/t5_xxl_detect/SDClipModel）随混合精度系统诞生即在岗**，官方模板中的 fp8/nvfp4 TE 早于 minimax_music 出现。**「官方包里的型号」无独立载体**：本地仓无 model pack 清单（无 `*model*pack*` 文件），官方型号仅以 `blueprints/*.json` 的 HuggingFace URL 引用为载体，包内实际权重不在仓内——「官方包」层面的覆盖面无法从本地源码证实，判边界未证。

## §二 全局量化框架层

### 2.1 格式注册表（`comfy/quant_ops.py`）

| 格式 | 注册锚点 | storage | layout | quantize_input |
|---|---|---|---|---|
| `float8_e4m3fn` | `quant_ops.py:211-216` | float8_e4m3fn | TensorCoreFP8E4M3Layout | 默认 True |
| `float8_e5m2` | `quant_ops.py:217-221` | float8_e5m2 | TensorCoreFP8E5M2Layout | 默认 True |
| `nvfp4` | `quant_ops.py:222-227` | uint8（打包） | TensorCoreNVFP4Layout | 默认 True |
| `mxfp8` | `quant_ops.py:230-236`（`_CK_MXFP8_AVAILABLE` 时） | float8_e4m3fn | TensorCoreMXFP8Layout | 默认 True |
| `int8_tensorwise` | `quant_ops.py:238-243` | int8 | TensorWiseINT8Layout | **False**（weight-only 量化乘法） |
| `convrot_w4a4` | `quant_ops.py:245-250` | int8（打包 int4） | TensorCoreConvRotW4A4Layout | False |
| `asym_w4a8_int8` | `quant_ops.py:252-257` | int8 | AsymW4A8Int8Layout | False |
| `w6a8_int8` | `quant_ops.py:259-265` | int8 | AsymW4A8Int8Layout | False |

- 全部 layout 均来自 `comfy_kitchen`（`quant_ops.py:7-46` 导入与降级桩）；`QUANT_ALGOS` 是唯一格式真源，`comfy/ops.py:1301` `_load_quantized_module` 按 `comfy_quant` JSON 的 `format` 字段查表分发（`ops.py:1306-1375` 各格式 scale 解析，含 `ops.py:1327-1331` int8 convrot 分支）。
- **MXFP4 零命中**：全仓 `comfy/` grep `mxfp4`/`MXFP4` 无任何结果——用户提及的「MXFP4」在当前源码中不存在（仅 MXFP8）。

### 2.2 算子承载（`comfy/ops.py`）

- `mixed_precision_ops(quant_config, compute_dtype)`（`ops.py:1454-1870`）生成 `MixedPrecisionOps`：`Linear`（`:1461-1611`，含 `forward_comfy_cast_weights` 反量化/量化乘法分流）、`MoEExperts`（`:1613-1767`）、`Embedding`（`:1769-1868`，fp8/int8_tensorwise 逐行反量化查表，含 convrot 回转 `ops.py:1796-1799`）。
- 量化乘法分发：`QuantizedTensor.__torch_dispatch__` 注册的 layout 算子（`comfy_kitchen/tensor/int8.py:415-424` `int8_linear` 等），`MixedPrecisionOp.can_use_quantized_matmul`（`ops.py:1447-1451`）与 `get_disabled_quant_formats`（`ops.py:1872-1885`，按 `supports_*_compute` 的 major 阈值禁用）决定是否走量化乘法。
- 融合入口：`linear_input_act`（`ops.py:1082-1118`）供 llama/DiT 的 gated MLP 融合量化乘法 + 激活；`use_quantized_matmul`（`ops.py:1888-`）运行时切换。
- 设备门：`model_management.py:2030-2120` `supports_fp8_compute`（major≥9）、`supports_nvfp4_compute`（major≥10）、`supports_mxfp8_compute`（major≥10）、`supports_int8_compute`（无 major 阈值）——**int8 是四者中门槛最低的**，sm89/sm120 均过。

### 2.3 加载触发：DiT 与 TE 共用同一探测

- DiT：`model_detection.py:1382-1384` `detect_layer_quantization` → `model_config.quant_config` → `pick_operations`（`ops.py:1903-1908`）返回 `mixed_precision_ops`。
- TE：`sd.py:1889-1892`（MINIMAX 分支）与 `hunyuan_video.py:19-21`（`llama_detect`）、`sd3_clip.py:29-31`（`t5_xxl_detect`）同名探测 → `quantization_metadata` → 各 TE 构造器注入 `mixed_precision_ops`（`sd1_clip.py:112-117`、`minimax_music.py:73-74`、`gpt_oss.py:490-491`）。
- **探测与分发代码 DiT/TE 完全同源**，差异仅在 TE 的 `full_precision_mm=True` 默认（`sd1_clip.py:114`）与 minimax_music 的 `full_precision_mm` 缺省 False（`minimax_music.py:74`）。

## §三 DiT 侧覆盖面

### 3.1 引擎优化共用（抽样实证）

| 家族 | `operations.Linear` | ComfyAttention / SDPA | 量化入口 |
|---|---|---|---|
| flux | `ldm/flux/model.py:86-96` | `ldm/flux/layers.py:175,291` ComfyAttention；`math.py:17` `optimized_attention` | `quant_config` 统一触发（`pick_operations`） |
| wan | `ldm/wan/model.py:517-522,1049` | `model.py:9,44` ComfyAttention | 同上；`model_animate2.py:122-123,187` 有 convrot 量化特化（Wan-Animate2） |
| hunyuan_video | `ldm/hunyuan_video/model.py` | `model.py:7,66,94` ComfyAttention + `optimized_attention` | 同上 |
| pixart（SD3 系） | `ldm/pixart/blocks.py:35-38,99-100` | `blocks.py:10,28,93` ComfyAttention | 同上 |
| minimax_music | `ldm/minimax_music/dit.py:72-73,99,112,135-136` | `dit.py:69,90-92` ComfyAttention + `optimized_attention_for_device` | 同上（当前权重纯 fp16，未触发） |

- DiT 家族无任何「量化专属 Linear 变体」——量化全部经 `operations` 注入的 `MixedPrecisionOps.Linear`，与 TE 同一类。`comfy/ldm/` 内 grep `convrot` 仅命中 `wan/model_animate2.py` 与 `seedvr/vae.py` 两处特化，其余家族零 convrot 代码。
- **「更细致」的引擎层证据不存在**：DiT 与 TE 的 Linear/Attention/SDPA 分发代码同源，DiT 的 `optimized_attention`（全局后端）与 TE 的 `small_input` 强制 `attention_pytorch` 差异是输入规模策略，不是量化细致程度。

### 3.2 模板供给面（blueprints 只读扫描）

- `blueprints/*.json` 中含 `int8_convrot` 的模板 **20 个**；`unet_name`（DiT）侧如 `wan2.1_14B_SCAIL_2_int8_convrot`、`ltx-2.5-22b-distilled-transformer-comfy-int8-convrot`、`minimax_h3_fl2va_pruned_int8_convrot`、`qwen_image_edit_2509_int8_convrot`、`krea2_turbo_int8_convrot` 等占多数；TE 侧（`clip_name`）仅 3 个 int8_convrot 文件名（gemma4_e2b_it、qwen3vl_8b_joyimage_edit、minimax_music3）。
- DiT 量化模板多于 TE 量化模板——这是**官方权重发布节奏**的事实（DiT 量化权重先行发布），不是引擎代码覆盖差异。且 TE 模板另有 fp8/nvfp4 量化型号（见 §4.2），总量化 TE 模板数不低。
- 本地仓无 model pack 清单文件（`find -iname "*model*pack*"` 零命中）；「官方包里的型号」在本地仅以 blueprint 的 HuggingFace URL 引用存在，权重本体不在仓内——官方包覆盖面**边界未证**。

## §四 TE 侧覆盖面

### 4.1 通用量化入口（非孤例）

- **llama 系**：`hunyuan_video.py:11-23` `llama_detect` 探测 `comfy_quant` → `llama_quantization_metadata`；全部 `te(..., llama_quantization_metadata=None)` 构造器（flux.py:130,189,238、gemma4.py:1712、hunyuan_image.py:94、ideogram4.py:71、qwen_image.py、qwen3vl.py 等 30+ 处）统一注入 `model_options["quantization_metadata"]` → `Llama2_` 的 `ops=operations`（`llama.py:925-941`）。
- **T5 系**：`sd3_clip.py:23-33` `t5_xxl_detect` → `t5_quantization_metadata`；`SDClipModel`（`sd1_clip.py:109-120`）有 `quant_config` 时走 `mixed_precision_ops(..., full_precision_mm=True)`，无则 `manual_cast`。
- **直接构造**：`minimax_music.py:68-75`（bf16 + `mixed_precision_ops(quant_config, dtype)`）、`gpt_oss.py:488-491`（`mixed_precision_ops(..., full_precision_mm=True)`）。
- **CLIP/其他**：`sd1_clip.py` 的 SDClipModel 入口覆盖 CLIP-L/G、T5、byt5 等全部走 `model_class(..., self.operations)` 的 TE；`jina_clip_2.py`、`sam3_clip.py` 等未命中 `quantization_metadata` 的文件属纯前向 TE（反例保留：并非每个 TE 文件都接量化入口，但主流 llama/T5/CLIP 路径均已接）。

### 4.2 官方模板中的量化 TE（孤例论证伪）

`blueprints/*.json` 的 `clip_name` 唯一量化文件名（去重后）：

- int8_convrot：`gemma4_e2b_it_int8_convrot`、`qwen3vl_8b_joyimage_edit_int8_convrot`、`minimax_music3_text_encoder_pruned_int8_convrot`、`gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot`
- fp8 / nvfp4：`qwen3vl_32b_minimax_h3_nvfp4_awq`、`qwen3vl_4b_fp8_scaled`、`umt5_xxl_fp8_e4m3fn_scaled`

**minimax_music 的 int8_convrot 与 gemma4、qwen3vl 的 int8_convrot TE 同批在册**，且 TE 侧 fp8/nvfp4 型号亦在册——「很多的 TE 根本没有做相应的细致工作」不成立。真正存在的 TE 侧差异是 `full_precision_mm=True`（`sd1_clip.py:114`）：T5/CLIP 系量化权重先反量化再通用 matmul，而非量化乘法；minimax_music 与 DiT 侧的 `full_precision_mm` 缺省 False 才走量化乘法。这是**性能/精度取舍**，源码层面有意为之（`sd1_clip.py:114-115` 日志「Using MixedPrecisionOps for text encoder」），非缺失。

### 4.3 minimax_music 在 TE 家族中的位置

- 引入提交 `efd4e951a`（2026-08-13）与 int8 框架（2026-06-25）间隔约 7 周、与 convrot int4（2026-07-09）间隔约 5 周——**晚于框架，但与 MiniMax-H3（2026-08-02，首个 convrot DiT+TE 官方支持）仅差 11 天**，属同批次跟进，非「很晚」。
- 其 int8_convrot 支持复用既有 `mixed_precision_ops` + `TensorWiseINT8Layout` 框架，提交本身未新增量化代码（`efd4e951a` 的 `ops.py` 改动仅 14 行，`quant_ops.py` 零改动）——「TE 跟进 int8_convrot 很晚」若指「TE 家族需要等到 2026-08 才支持」，则**证伪**：框架与 llama/T5 探测入口 2025-10-28 即在岗，官方 fp8 TE 模板更早。

## §五 时序证据（git 历史可达，12176 提交）

| 事件 | 提交 | 日期 |
|---|---|---|
| 混合精度量化系统 | `8817f8fc1` Mixed Precision Quantization System (#10498) | 2025-10-28 |
| 旧 scaled fp8 并入混合精度系统 | `43071e3de` (#11000) | 2025-12-05 |
| nvfp4 初始支持 | `6da00dd89` (#11635) | 2026-01-05 |
| mxfp8 | `1c5db7397` (#12907) | 2026-03-14 |
| int8 models | `1a510f042` (#14636) | 2026-06-25 |
| convrot int4 | `73e84d5ec` (#14859) | 2026-07-09 |
| int8 convrot embedding | `3d41e3ea4` (#15035) | 2026-07-28 |
| MiniMax-H3（convrot DiT+TE） | `57500fc5b` (#15224) | 2026-08-02 |
| int8_convrot VAE | `bbda83647` (#15334) | 2026-08-05 |
| asym w4a8_int | `344b43989` (#15308) | 2026-08-07 |
| **MiniMax Music 3（TE int8_convrot）** | `efd4e951a` (#15570) | **2026-08-13** |

- 结论：量化框架与 TE 探测入口**先于** minimax_music TE 约 9 个月；int8 先于 minimax_music 约 7 周。minimax_music 是 int8_convrot 的**晚期使用者**，不是 TE 家族的晚期支持者。时序断言「TE 跟进 int8_convrot 很晚」若指 TE 家族整体，则**证伪**；若仅指 minimax_music 型号本身，则成立但平凡（新模型支持总是晚于框架）。
- 「官方包」时序无法证：本地无 model pack 发布记录，blueprints 的 HuggingFace URL 不含发布时间戳——官方包覆盖面的时序判**边界未证**。

## §六 未证项清单

1. 官方 model pack 的实际内容与发布时序——本地仓无载体（仅 blueprint URL 引用），需外部查证，本席禁检索自救，故判边界未证。
2. blueprints 模板中量化 TE/DiT 权重的实际 `comfy_quant` 格式分布（模板只给文件名，权重本体不在仓内）——int8_convrot/fp8/nvfp4 的归属以文件名推断，未逐一解析权重头。
3. 各 TE 家族构造器对 `full_precision_mm` 的实际取值（`sd1_clip.py:114` 为 True；`minimax_music.py:74` 缺省 False；其余 llama 系构造器未逐一核）——量化乘法 vs 反量化通用 matmul 的实际分流未全量核实。
4. `jina_clip_2`、`sam3_clip` 等未接 `quantization_metadata` 的 TE 文件是否经其他路径支持量化权重——未逐文件核实。
5. DiT 侧 `quant_config` 触发后各家族 Linear 的量化乘法实际命中（`get_disabled_quant_formats` 的设备门在 sm89/sm120 上的实测）——属运行时事实，静态未证。
6. MXFP4 在其他分支/未来版本是否存在——当前 HEAD（v0.44.2）零命中，仅证当前版本。

## 附：证据来源清单

- 框架：`comfy/quant_ops.py:7-46,211-265`；`comfy/ops.py:1301-1375,1447-1451,1454-1870,1872-1885,1903-1930`；`comfy/model_management.py:2030-2120`；`QUANTIZATION.md:46-71`。
- DiT 抽样：`comfy/ldm/flux/model.py:86-96`、`ldm/flux/layers.py:175,291`、`ldm/flux/math.py:17`；`ldm/wan/model.py:9,44,517-522`、`ldm/wan/model_animate2.py:122-123,187`；`ldm/hunyuan_video/model.py:7,66,94`；`ldm/pixart/blocks.py:10,28,35-38,99-100`；`ldm/minimax_music/dit.py:69,72-73,90-92`；`comfy/model_detection.py:1382-1384`。
- TE 抽样：`comfy/text_encoders/hunyuan_video.py:11-23`；`sd3_clip.py:11-33`；`sd1_clip.py:109-120`；`minimax_music.py:68-75`；`gpt_oss.py:488-491`；`llama.py:925-941`；`flux.py:130,189,238`；`gemma4.py:1712`；`hunyuan_image.py:94`；`ideogram4.py:71`；`sd.py:1889-1892,2015`。
- git：`8817f8fc1`（2025-10-28）、`6da00dd89`（2026-01-05）、`1c5db7397`（2026-03-14）、`1a510f042`（2026-06-25）、`73e84d5ec`（2026-07-09）、`3d41e3ea4`（2026-07-28）、`57500fc5b`（2026-08-02）、`bbda83647`（2026-08-05）、`efd4e951a`（2026-08-13）。
- blueprints：`int8_convrot` 命中 20 个模板；`clip_name` 量化文件名去重清单（§4.2）；本地无 `*model*pack*` 载体。

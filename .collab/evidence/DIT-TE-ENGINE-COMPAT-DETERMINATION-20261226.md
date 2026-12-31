# DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226：DiT 与 TE 引擎兼容性只读定谳

- 席位：架构席（dit-te-compat-arch）· 日期：2026-12-26
- 纪律：全程只读；零改代码/配置/权重、零进程操作（未杀/启任何进程）、零向宿主提交图、零调用 /free。源码现读 file:line；权重元数据只读解析 safetensors 头（未加载张量数据进计算）。唯一新建文件＝本报告与回流件 `.collab/returns/architect/DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226-arch-return.md`。
- 宿主：2001 = RTX PRO 5000 72GB（sm_120）；1101 = RTX 4090（sm_89）。ComfyUI 0.44.2、torch 2.13.0+cu130 两宿主同版（基线件已证）。
- 用户假设（待核实）：「DiT 在 sm120 与 sm89 上没有这种漂移，所以 ComfyUI 的 DiT 段引擎更成熟；TE 段没有对应的兼容，特别是 int8、bf16 等不同型号之间的『旋转或者什么的』相应兼容。」

## §一 结论先行（三问判词）

1. **严重性归因：成立，归因为执行路径分化，非权重、非分段。** TE 段的漂移源于两条已源码坐实的路径差异叠加：(a) 160 层 int8_tensorwise+convrot 反量化/量化乘法（`TensorWiseINT8Layout`→comfy_kitchen `int8_linear`/`dequantize_int8_convrot_weight_dtype`），分发闸含共享内存上限等设备相关量；(b) bf16 计算 dtype（两宿主 `should_use_bf16` 均真）下 SDPA 后端按架构自动选。DiT 段无量化、fp16 通用 matmul、euler 确定性 ODE，无离散放大器，故残差仅 0.26%～0.58% rel_l2。**DiT「无大漂移」与「引擎更成熟」无因果证据；可由 fp16 通用路径 + 无 AR 离散放大机制充分解释。**
2. **int8-bf16 兼容缺口：部分成立，但须重新界定。** 源码可证：ComfyUI 对 int8_tensorwise+convrot 有完整的跨架构分发（sm≥7.5 布局门、`major>=8` cutlass 门、convrot fused/回退双路），sm89 与 sm120 **都走同一套代码、都不被禁用**——不存在「TE 段没有兼容」。真正缺口是**数值逐位兼容**而非功能兼容：convrot 的两条量化/反量化路径（fused kernel 与显式 Hadamard 回转）数学等价但**逐位等价未证**，且 fused 闸含 `shared_memory_per_block_optin`（sm120 与 sm89 上限不同），同一形状在两卡上可能落入不同 kernel。bf16 侧：TE 强制 bf16（`minimax_music.py:70`），DiT fp16 权重经 `unet_manual_cast` 在两卡上均保持 fp16 计算（`model_management.py:1194-1195`），故 bf16/int8 漂移只在 TE 侧存在——这是**权重形制差异**，不是「型号兼容缺失」。
3. **「DiT 更成熟」：不成立（证据不足，严禁由残差小推出）。** 源码与实测共同指向：残差差异由 (i) 量化与否、(ii) 采样器确定性（euler ODE vs multinomial AR）、(iii) 停步离散判定 三个结构因素决定，与「成熟度」无对应指标。DiT 与 TE **共用同一 SDPA 分发**（`attention_pytorch`→`comfy.ops.scaled_dot_product_attention`），不存在 DiT 独享的注意力兼容层。臂 1↔臂 3 残差未拆分 DiT 与 V 解码来源（未证项保留），故连「DiT 跨 sm 残差 ≤0.0058」本身都还包含 V 腿 3001 的贡献，不能单独归功 DiT 引擎。

## §二 DiT 与 TE 的加载 / 线性层 / 注意力路径

### 2.1 DiT：fp16 通用 matmul，无量化

- 模型类：`comfy/ldm/minimax_music/dit.py:174` `MiniMaxMusic3DiT`（36 层 `ContinuousTransformer`，`:138-141`）；`Attention`（`:66-93`）的 `to_qkv`/`to_out`、`GLU`、`FeedForward` 全部用传入的 `operations.Linear`。
- 加载链：`comfy/model_base.py:2694-2696` `MiniMaxMusic3(BaseModel)` 用 `unet_model=MiniMaxMusic3DiT`；`BaseModel.__init__` `model_base.py:183-188` 无 `custom_operations` 时走 `comfy.ops.pick_operations(...)`。
- 无量化坐实：DiT 权重 `minimax_music3_dit_fp16.safetensors` 只读头解析＝**374 张量全 F16、0 个 `comfy_quant`、0 个 `weight_scale`**；`comfy/model_detection.py:1382-1384` `detect_layer_quantization` 零命中 → `model_config.quant_config` 缺位 → `pick_operations`（`comfy/ops.py:1903-1908`）跳过 `mixed_precision_ops` 分支。权重 dtype 为 fp16 时 `unet_manual_cast` 返回 None（`comfy/model_management.py:1193-1195`），两宿主 fp16 均支持（`should_use_fp16`），故 DiT 计算 dtype 在 sm120 与 sm89 上**同为 fp16**，线性层走 `disable_weight_init`/`manual_cast` 的 `CastBiasWeightContext`→`torch.nn.functional.linear`（`comfy/ops.py:891-923`、`comfy/ops.py:455-458`），**无反量化、无量化乘法**。
- 注意力：`dit.py:90-92` `optimized_attention_for_device(q.device)`（无 small_input）→`attention.py:972-985` 非 small_input 且无 mask 时返回全局 `optimized_attention`（默认 `attention_pytorch`，`:934-936`）→`attention_pytorch`（`:594-635`）→`comfy.ops.scaled_dot_product_attention`（`:615`）。

### 2.2 TE：bf16 + int8 convrot 混合精度

- 模型类：`comfy/text_encoders/minimax_music.py:68` `MiniMaxMusic3TEModel(MiniMaxMusic3AR)`；`ar.py:152-159` `MiniMaxMusic3AR` 主干为 `Llama2_`（`comfy/text_encoders/llama.py:921`），另有 RVQ depth 解码器（`ar.py:115-149`）。
- 加载链：`comfy/sd.py:1887-1894` MINIMAX 分支 `detect_layer_quantization` 命中 → `model_options["quantization_metadata"]`；`minimax_music.py:68-75` 构造时 `dtype = torch.bfloat16`，`operations = comfy.ops.mixed_precision_ops(quant_config, dtype)`（`quant_config is not None` 时）。
- 权重形制（只读头解析）：`minimax_music3_text_encoder_pruned_int8_convrot.safetensors` 共 648 张量：**160 层 int8_tensorwise+convrot（I8 权重 + F32 `[N,1]` per-row `weight_scale`），全部 160 个 `comfy_quant` JSON 逐字一致为 `{"format": "int8_tensorwise", "convrot": true, "convrot_groupsize": 256}`；其余 167 个 `.weight` 全 BF16 明文**（embedding / audio_heads / norm 等）。`comfy/ops.py:1319-1331` 将该 JSON 解析为 `layout_type=TensorWiseINT8Layout`（`quant_ops.py:238-243`，`storage_t=int8`、`quantize_input=False`）。
- 线性层路径：`MixedPrecisionOps.Linear.forward`（`comfy/ops.py:1526-1591`）→`forward_comfy_cast_weights`（`:1494-1511`）→`CastBiasWeightContext`（`:485-504`）→`cast_bias_weight`（`:361-462`）：量化权重经 `weight.dequantize()`（`:392`、`:455-458`）或走 `QuantizedTensor` 的 `__torch_dispatch__` 注册算子 `int8_linear`（`comfy_kitchen/tensor/int8.py:415-424`）。**即：TE 每层大线性层在 sm89/sm120 上都是 int8 量化乘法（权重已旋转、激活在线旋转后 row-wise 量化），而非反量化后 fp16/bf16 通用 matmul 的唯一路径**——`_full_precision_mm` 默认 False（`comfy/ops.py:1494-1510`）。
- 注意力：主干 `llama.py:1025` `optimized_attention_for_device(x.device, mask=..., small_input=True)` →`attention.py:972-977` small_input 且 pytorch_attention_enabled →`attention_pytorch`；RVQ depth 解码器 `ar.py:71` 同样 `small_input=True`。**TE 与 DiT 最终都落到 `comfy.ops.scaled_dot_product_attention`**，无 TE 专属注意力后端。

### 2.3 SDPA 共用与后端优先级

- `comfy/ops.py:66-75` `SDPA_BACKEND_PRIORITY = [FLASH_ATTENTION, CUDNN_ATTENTION, EFFICIENT_ATTENTION, MATH]`（`sdpa_kernel(..., set_priority=True)`，`:92`）；`q.nelement() < 1024*128` 时直通裸 `F.scaled_dot_product_attention`（`:83-85`），后端由 torch 按设备能力自动选。**优先级表本身不按 sm 写分支**（基线件 §4.2 已证），差异在各后端的可用性与累加顺序——属运行时事实，静态代码查不到实际命中后端（未证项）。
- DiT 注意力输入规模（seq 长度 × 32 头 × 64 dim）与 TE 主干（seq × 32 头 × 128 dim）跨 `1024*128` 阈值的情形不同，但两者均经同一 `attention_pytorch` 入口；**「DiT 走 SDPA、TE 走别的注意力」不成立**。

## §三 「旋转」界定与 sm89/sm120 分发差异

### 3.1 rot 的确切含义（源码可证）

「convrot」中的 rot **不是**位置旋转 embedding（RoPE），**不是**权重置换，**是分组 Hadamard 正交旋转**：

- 契约：`QUANTIZATION.md:70-71` `convrot`＝「Enables grouped Hadamard rotation; export rotated weights with per-row scales」；`convrot_groupsize` 默认 256。
- 量化侧：`comfy_kitchen/tensor/int8.py:129-150` `quantize(..., convrot=True)` 要求 `is_weight and per_channel`，走 `quantize_int8_convrot_weight`（权重先旋转再 row-wise INT8 量化）；导出侧权重已是旋转后的 int8 + per-row scale（本文件 160 层即此形制）。
- 运行时侧：`comfy_kitchen/backends/cuda/__init__.py:2151-2436` `int8_linear(..., convrot, convrot_groupsize)` 对**激活**做配对的分组 Hadamard 旋转后 row-wise 量化（fused `quantize_int8_rowwise_convrot64`，`:2274-2290`），再与已旋转权重做 int8 GEMM；反量化侧 `dequantize_int8_convrot_weight_dtype`（`:1811-1835`）「rotate them back」。
- 与 RoPE 的区别：DiT/TE 的 RoPE 是 `dit.py:46-63` / `llama.py` 的位置编码旋转，作用于 q/k；convrot 作用于**权重与激活的通道维**，目的是压制 per-channel outlier 以使 int8 量化可行。用户假设中的「旋转或者什么的」即指此。

### 3.2 sm89 与 sm120 的分发差异（源码可证部分）

| 分发点 | 锚点 | sm89（4090） | sm120（PRO 5000） | 结论 |
|---|---|---|---|---|
| int8 布局可用性 | `model_management.py:2101-2120` `supports_int8_compute`（无 major 阈值，NVIDIA 皆 True）→`comfy/ops.py:1881-1884` `get_disabled_quant_formats` 不禁用 `int8_tensorwise` | 可用 | 可用 | **双卡同走量化路径，无 fallback 到通用 matmul 的架构分流** |
| TensorWiseINT8Layout 门 | `comfy_kitchen/tensor/int8.py:87` `MIN_SM_VERSION=(7,5)` | 满足 | 满足 | 无差异 |
| CUTLASS int8 dequant 门 | `backends/cuda/__init__.py:382-392` `major >= 8` | 满足 | 满足 | 双卡同走 CUTLASS dequant 路（`int8_linear` `:2365-2402`） |
| Turing 融合 int8 路 | `:371-379` `_cuda_device_should_use_turing_kernels` 仅 Turing | 不命中 | 不命中 | 无差异 |
| convrot fused 闸 | `:533-540` `_should_use_convrot_fused_kernel`：`group_size==256 ∧ k%256==0 ∧ k≤16384 ∧ (k≤5120 ∨ k≥8192) ∧ _convrot_fused_shared_memory_fits` | 由 m/k 与共享内存定 | 同规则 | **唯一设备相关量是 `_max_dynamic_shared_memory_per_block`（`:465-476`，`shared_memory_per_block_optin`）**：两卡上限不同 → 同一 (m,k) 可能一卡 fused、一卡回退到显式 Hadamard 旋转 matmul（`:2294-2297`） |
| m=1 GEMV | `:2219-2267` `convrot_m1_supported`（含共享内存判定） | 由共享内存定 | 由共享内存定 | 同上；TE AR 解码多为 m=1，命中与否随卡而异 |
| 反量化双路 | `:1821-1835` `_should_use_convrot_dequant_kernel`（纯 k/group_size 判定，无 sm）→fused kernel 或显式回转 | 同规则 | 同规则 | 规则同，但 fused kernel 本体为编译二进制（`_C`），逐位行为静态不可见 |

**可证**：分发代码在 sm89/sm120 上是同一份 Python 闸逻辑，差异仅经 `torch.cuda.get_device_capability` / `get_device_properties`（共享内存上限）传入；不存在「sm120 有 convrot 兼容、sm89 没有」或反之的分支。**只能推断、需运行时 dump 才能证**：(1) 实际命中的 kernel（fused vs 回退）在两卡上是否一致——取决于各卡 `shared_memory_per_block_optin` 实测值，本次未读 GPU 属性；(2) 两条量化/反量化路径是否逐位等价——代码注释称「all paths agree」（`int8_linear` `:2173-2174`），但这是意图声明，非逐位证明；(3) CUTLASS/cuBLASLt int8 GEMM 在 sm89 与 sm120 上的累加顺序是否相同（编译期 cubin 差异不可见）。

## §四 「DiT 无大漂移」归因与放大机制区分

### 4.1 三个结构因素（源码可证）

1. **量化与否**：DiT 全 fp16 通用 matmul（§2.1），TE 160 层 int8 convrot 量化乘法（§2.2）。量化乘法的激活旋转+row-wise 量化在两卡上 kernel 分发不同（§3.2），是 TE 逐位漂移的直接来源；DiT 无此面。
2. **采样器确定性**：KSampler 用 euler（`comfy/samplers.py:1389-1398` `sampler_object`→`ksampler`→`comfy/k_diffusion/sampling.py:190-212` `sample_euler`）：`s_churn=0` 时 `gamma=0`、**无任何随机抽取**，纯 ODE 步进 `x = x + d*dt`；唯一随机源是初始 latent 噪声（节点 15 EmptyLatent + 采样器 seed）。TE 的 AR 则每帧 `sample_topk`→`torch.multinomial`（`ar.py:35-42`，`:262` 独立 `torch.Generator`），在 `_guided_c0` 的 top-k 第 50 名阈值（`ar.py:179-184`）与 CDF 边界处把逐位微差离散化为不同 token。
3. **停步离散判定**：TE `ar.py:293` `pending_code == stop_token` 决定帧数；DiT 固定 30 步、无停步。停步帧差 168～848 帧（基线 §二）是离散轨迹分叉的结果，不是连续误差的度量。

### 4.2 放大差异的区分口径

- DiT 跨 sm 漂移是**连续量**：输入（conditioning + 初始噪声）逐位相同的前提下，fp16 GEMM/SDPA 累加顺序差异只产生 O(2⁻¹¹) 量级的 latent 扰动，经 30 步 ODE 平滑传播，实测波形 rel_l2 ≤0.005813 且首个 >1% 发散点在 3.78 s 之后（基线件）。
- TE 跨 sm 漂移是**离散放大**：bf16/int8 前向漂移（生图 TE 对照已证前向漂移普遍存在，max abs diff 0.85 量级）经 top-k 边界翻转 → multinomial 选不同 token → feedback embedding 与 KV cache 连锁分叉 → 停步帧独立演化（基线件 §4.3 因果链）。帧 0 已不同、帧 100 max diff 62.19，证实分叉自首帧起。
- 故「DiT 无大漂移」**主要由 fp16 通用路径 + 无离散 AR 放大机制解释**；「引擎更成熟」既无源码对应（DiT/TE 共用 `attention_pytorch` 与 `CastBiasWeightContext` 框架），也无实测对应（残差未拆分 V 腿）。**严禁把残差小等同引擎更成熟。**

## §五 最小实测方案（只描述，不执行）

拆分 DiT 与 V 解码残差、做反向隔离的最小集：

1. **反向隔离（同 DiT、TE 跨 sm）**：分段臂 T=1101、D=2001、V=2001（或 V=3001 保持不变以与臂 1↔臂 3 对照口径一致），同图同 seed，恰好一次提交；判据：停步帧应与臂 2（全量 1101）一致而非臂 1，且波形与臂 1 的发散应自采样 0 起——证「停步与首采样发散只跟 TE 的 sm 走」。
2. **DiT-only 残差隔离**：固定 TE 输出（同宿主执行缓存命中或 SaveConditioning 落盘回放），D 腿在 2001 与 1101 各跑一次、V 腿固定同一宿主（3001），latent 经 SaveLatent 探针落盘后逐元素对比——把 DiT 跨 sm 的 latent 残差从波形总残差中剥离，剩余即 V 解码贡献。
3. **V-only 残差隔离**：同一 latent 文件分别送 3001 与 2001 的 VAEDecodeAudio 节点，波形逐元素对比——直接量化 V 腿跨 sm 残差；若 V 残差 ≈0，则臂 1↔臂 3 总残差可全归 DiT。
4. **convrot 路径 dump（证 §3.2 未证项）**：在两宿主各取一层 int8 convrot Linear 的输入，记录 `int8_linear` 实际分支（fused/回退）与反量化后权重逐元素对比——需在宿主加探针节点/日志，属另票施工，不在本只读定谳内。

## §六 未证项清单

1. 两宿主实际 SDPA 后端命中（flash/cudnn/efficient/math）与 `q.nelement()` 阈值两侧分布——静态不可见，需日志/探针。
2. convrot fused/回退分支在 sm89 与 sm120 上对同一 (m,k) 的实际命中差异——取决于 `shared_memory_per_block_optin` 实测值，未读。
3. fused 与显式 Hadamard 回转两路的逐位等价性——代码意图声明「all paths agree」，未逐位验证。
4. CUTLASS/cuBLASLt int8 GEMM 在 sm89 与 sm120 上的累加顺序——编译期 cubin 不可见，需运行时 dump。
5. 臂 1↔臂 3 残差（0.002582～0.005813 rel_l2）的 DiT/V 拆分——未做（§五方案 2/3 未执行）。
6. 反向隔离（T 在 1101、D 在 2001）——未做。
7. 同宿主新鲜重跑（绕过执行缓存）逐位可复现性——基线件已登记，未证。
8. DiT 在两宿主上的实际 `manual_cast_dtype` 日志值（应为 None/fp16）——由 `unet_manual_cast` 代码推导，未读启动日志。

## 附：证据来源清单

- 基线：`.collab/evidence/TE-SM-DRIFT-NATURE-DETERMINATION-20261226.md`（§一～§五）；`TE-SM-THREEWAY-COMPARE-ARM3-COMPLETE-20261226.md`（§四三路波形）；`TE-SM-NURSERY-THREEWAY-20261226.md`（§六三路波形）。
- 源码：`comfy/ldm/minimax_music/dit.py:46-93,138-141,174`；`comfy/text_encoders/minimax_music.py:68-75`；`comfy/ldm/minimax_music/ar.py:35-42,71,115-149,152-159,179-184,262,293`；`comfy/text_encoders/llama.py:921,1025`；`comfy/ldm/modules/attention.py:594-635,934-936,972-985`；`comfy/ops.py:66-92,361-462,485-504,891-923,1290-1381,1440-1591,1872-1885,1903-1930`；`comfy/quant_ops.py:87-284`；`comfy/model_base.py:183-188,2694-2696`；`comfy/sd.py:1887-1894,2339-2367,535-544`；`comfy/model_detection.py:1382-1384`；`comfy/utils.py:1467-1472`；`comfy/model_management.py:1136-1211,1910,1977,2030-2120`；`comfy/samplers.py:1389-1398`；`comfy/k_diffusion/sampling.py:190-212`；`QUANTIZATION.md:46-71`。
- comfy_kitchen（site-packages 0.2.42）：`tensor/int8.py:87-200,415-424`；`backends/cuda/__init__.py:371-392,465-546,1718-1835,2151-2436`；`registry.py:25,180-235`。
- 权重元数据（只读头解析）：TE `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（648 张量：I8 160 / BF16 167 / F32 160 / U8 161；160 个 `comfy_quant` 全为 `int8_tensorwise+convrot, groupsize 256`）；DiT `minimax_music3_dit_fp16.safetensors`（374 张量全 F16，0 量化键）；VAE `minimax_music3_dav.safetensors`（121 张量全 F32，0 量化键）。

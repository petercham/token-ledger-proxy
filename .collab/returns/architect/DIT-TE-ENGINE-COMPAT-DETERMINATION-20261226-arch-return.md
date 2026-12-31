# 回流件：DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226

- 席位：架构席（dit-te-compat-arch）· 日期：2026-12-26
- 交付：`.collab/evidence/DIT-TE-ENGINE-COMPAT-DETERMINATION-20261226.md`（唯一新建证据件；回流件即本件）
- 纪律：全程只读；零改代码/配置/权重、零进程操作、零向宿主提交图、零 /free。权重元数据只读解析 safetensors 头，未加载张量数据。

## 三问判词

1. **严重性归因：成立，归因为执行路径分化，非权重、非分段。** TE 160 层 int8_tensorwise+convrot 量化乘法 + bf16 + SDPA 后端按架构自动选 → logits 逐位漂移 → top-k 边界翻转 → AR 分叉（停步帧差 168～848 帧）。DiT 全 fp16 通用 matmul、无量化、euler 确定性 ODE（`sampling.py:190-212`，gamma=0 无随机抽取），残差仅 0.26%～0.58% rel_l2。**DiT「无大漂移」由 fp16 通用路径 + 无离散 AR 放大机制充分解释，与「引擎更成熟」无因果证据。**
2. **int8-bf16 兼容缺口：部分成立，须重新界定。** 源码可证 ComfyUI 对 int8+convrot 有完整跨架构分发：`supports_int8_compute` 无 major 阈值（`model_management.py:2101-2120`）、CUTLASS 门 `major>=8` 双卡皆过（`backends/cuda/__init__.py:382-392`）、convrot fused/回退双路同规则——**不存在「TE 段没有兼容」**。真正缺口是**数值逐位兼容**：convrot fused 闸含 `shared_memory_per_block_optin`（设备相关），两卡可能落入不同 kernel；fused 与显式 Hadamard 回转逐位等价未证。bf16 只在 TE 侧存在（`minimax_music.py:70` 强制 bf16，DiT 两卡均 fp16），属权重形制差异，非型号兼容缺失。
3. **「DiT 更成熟」：不成立（证据不足）。** DiT 与 TE 共用同一注意力分发（`attention_pytorch`→`comfy.ops.scaled_dot_product_attention`）与 `CastBiasWeightContext` 框架；残差差异由量化与否、采样器确定性、停步离散判定三个结构因素决定。臂 1↔臂 3 残差未拆分 DiT 与 V 腿（3001），连「DiT 跨 sm 残差 ≤0.0058」都含 V 腿贡献。**严禁把残差小等同引擎更成熟。**

## 关键文件:行号锚点

- DiT 无量化：`dit.py:174`（MiniMaxMusic3DiT）、`model_base.py:2694-2696`、`ops.py:1903-1908`（pick_operations 跳过 mixed_precision）、`model_detection.py:1382-1384`、`model_management.py:1193-1195`（fp16 权重 manual_cast=None）；权重头：374 张量全 F16、0 `comfy_quant`。
- TE 混合精度：`text_encoders/minimax_music.py:68-75`（bf16 + mixed_precision_ops）、`sd.py:1887-1894`、`ops.py:1319-1331`（int8_tensorwise+convrot 解析）、`quant_ops.py:238-243`、`ops.py:1494-1511,455-458`（dequantize 路径）；权重头：160 个 `comfy_quant` 全为 `{"format":"int8_tensorwise","convrot":true,"convrot_groupsize":256}`，167 个 `.weight` 全 BF16。
- 注意力共用：`attention.py:594-635,934-936,972-977`；`ops.py:66-92`（SDPA_BACKEND_PRIORITY + 1024*128 阈值）；TE `llama.py:1025`、`ar.py:71`（small_input=True）。
- convrot 语义：`QUANTIZATION.md:70-71`（分组 Hadamard 旋转）；`comfy_kitchen/tensor/int8.py:129-150,182-200`；`backends/cuda/__init__.py:1811-1835`（反量化回转）、`:2151-2436`（int8_linear 分发）、`:533-546,465-476`（fused 闸与共享内存上限）。
- 采样放大：`ar.py:35-42`（multinomial）、`:179-184`（top-k 阈值）、`:262`（独立 Generator）、`:293`（停步）；`samplers.py:1389-1398`、`k_diffusion/sampling.py:190-212`（euler 确定性）。

## 未证项清单

1. 两宿主实际 SDPA 后端命中（flash/cudnn/efficient/math）。
2. convrot fused/回退分支在 sm89 与 sm120 对同一 (m,k) 的实际命中差异（取决于 `shared_memory_per_block_optin` 实测值）。
3. fused 与显式 Hadamard 回转两路的逐位等价性（代码意图声明，非证明）。
4. CUTLASS/cuBLASLt int8 GEMM 在 sm89/sm120 的累加顺序（编译期 cubin 不可见）。
5. 臂 1↔臂 3 残差的 DiT/V 拆分；反向隔离（T 在 1101、D 在 2001）未做。
6. 同宿主新鲜重跑（绕过执行缓存）逐位可复现性；DiT 两宿主实际 `manual_cast_dtype` 日志值。

## 最小实测方案（报告 §五，仅描述未执行）

反向隔离（T=1101/D=2001）+ 固定 TE 回放的 DiT-only latent 对比 + 同 latent 的 V-only 对比 + convrot 分支 dump。

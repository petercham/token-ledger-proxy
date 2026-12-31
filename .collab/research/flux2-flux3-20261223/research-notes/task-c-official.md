---
task_id: c
objective: 官方一手材料——BFL 发布博客 / GitHub 参考推理仓 / 模型卡 / 许可证原文
status: complete
confidence: high
falsifier: 若官方口径显示 5.6B 含文本编码器、或 flux3 不必 upsampler、或 4B/9B 许可证无差异，则相关结论反转
---

## Sources（来源登记）
[1] BFL FLUX.2 [klein] 发布博客 | https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence | 官方 | 2026-01-15
[2] GitHub black-forest-labs/flux2 README | https://github.com/black-forest-labs/flux2 | 官方 | 2026-01-15（KV Mar 12）
[3] BFL FLUX 3 Image Klein 发布博客 | https://bfl.ai/blog/flux-3-image-klein | 官方 | 2026-10-15
[4] GitHub black-forest-labs/flux-3-image-klein README | https://github.com/black-forest-labs/flux-3-image-klein | 官方 | 2026-10-15
[5] docs.bfl.ai Release Notes | https://docs.bfl.ai/release-notes | 官方 | 快照 2026-12-17
[6] BFL flux-2-klein 模型页 | https://bfl.ai/models/flux-2-klein | 官方 | 检索 2026-12-22
[7] mflux FLUX 3 Image Klein README（第三方实现） | https://github.com/LXD-8/mflux/raw/5171ae15e84f81046f9685fd77bf0bafa3187b61/src/mflux/models/flux3/README.md | 第三方实现 | 2026 年

## Findings（只放事实·标 FACT）
### 架构与参数
- flux2 klein 9B：9B 流匹配模型 + 8B Qwen3 文本嵌入器，步数蒸馏至 4 步；4B：Qwen3-4B 文本编码器（[1]；[2] 表）。蒸馏版与 Base（50 步）并存；9B KV 为编辑场景 KV 缓存变体。FACT
- flux3 Klein：5.6B 参数，发布博客明文「Parameter counts are for the image generator, as each publisher reports them; text encoders are not counted」——**5.6B 排除文本编码器**。[3] FACT
- flux3 文本编码器＝Qwen3-VL-4B（约 4B 参数，BF16 8.9GB/int8 4.9GB；[7] 与 ComfyUI 仓库文件实测一致，本地实装 qwen3vl_4b_int8_convrot）。prompt upsampler＝9B VLM（Qwen3.5-9B 微调，Apache 2.0）[4]。FACT
- flux3 distilled 16 步无 CFG；Base 50 步 CFG 3.5（博客写 CFG 3.5，GitHub 表写 CFG 4，存在分歧——发布博客与仓表口径不一致，报告须并列标明）。[3][4] FACT

### 速度与显存
- flux3 distilled 速度表（官方 GitHub benchmark 图，1024×1024 T2I：GB300 0.55s / DGX Station 0.59s / RTX PRO 6000 3.9s / RTX 5090 4.1s / DGX Spark 7.3s / RTX 5070 7.7s / RTX 4070 8.9s；编辑：0.97/0.93/6.2/7.2/16.2/17.3/18.9s）——按 GPU 最快构建（Blackwell NVFP4、RTX INT8），单图一次运行，RTX 结果为 ComfyUI。[4] FACT
- flux3 Base 速度表（1024×1024 T2I：DGX Station/GB300 1.7s / PRO 6000 11.4s / RTX 5090 12.5s / RTX 5070 34.0s / RTX 4070 38.0s / DGX Spark 43.8s；编辑：3.7/3.7/23.3/27.4/83.0/90.7/97.1s）。[4] FACT
- flux3 B200 峰值显存（1024×1024，无 upsampler）：distilled bf16 31GB / fp8 26GB / nvfp4 25GB；base 31/29/26GB。生成器权重 BF16 11.2GB、FP8 5.6GB；INT8 可跑 8GB VRAM（RTX 3070 级）。[4][3] FACT
- flux2 klein 速度/显存（官方模型页 [6]）：9B 蒸馏 GB200 ~0.5s / RTX 5090 ~2s / 19.6GB；9B Base ~6s/~35s/21.7GB；4B ~0.3s/~1.2s/8.4GB；4B Base ~3s/~17s/9.2GB。博客称 4B 约 13GB（RTX 3090/4070+），GitHub 称 ~8GB——存在分歧（口径：是否含文本编码器/是否 offload 未明）。[1][2][6] FACT

### 提示词链路
- flux3：**必须 prompt upsampler**——官方三处明文「do not use the model without it」「Do not use either model without the prompt upsampler」「--no-pup sends the prompt as typed, and the results are noticeably weaker」[4]；upsampler 为 9B Qwen3.5-9B 微调，Apache 2.0，默认开启。FACT
- flux2：klein 蒸馏版（4B/9B/9B KV）官方未要求 upsampler（Qwen3 文本嵌入器直编）；仅 FLUX.2 [dev]「benefits significantly from prompt upsampling」（Mistral-Small-3.2-24B）[2]。FACT

### 能力面
- flux3：原生 4K、最多 10 张参考图、边界框（bounding boxes）控制、像素级编辑；flux2 klein：T2I/单参考/多参考编辑，社区实测 400 万像素编辑（聚合站口径，承重待核，见 task-d）。[3][2] FACT
- flux2 官方称「matches or exceeds Qwen's quality at a fraction of the latency and VRAM」且 Elo vs Latency 测于 GB200 bf16——内部评测口径。[1] FACT

### 许可证
- flux2：4B（蒸馏/Base）Apache 2.0；9B/9B KV/Base/dev 为 FLUX Non-Commercial License（原称 FLUX.1-dev Non-Commercial，博客明示改名无实质变更）。[1][2] FACT
- flux3：权重 FLUX Kommunity License（年营收 < $5M 可商用）；prompt upsampler Apache 2.0；参考代码 Apache 2.0。[3][4] FACT
- flux3 权重与编码器分立：Qwen3-VL 文本编码器 Apache 2.0。[7] FACT

## Analysis（自家综合·标 INFERENCE/JUDGMENT）
- 5.6B 口径坐实排除文本编码器（官方明文）；实际部署总参数约 9.6B（生成器 5.6B + 编码器 4B），与 flux2 klein 9B（9B+8B）真实总规模对比须以此为准。INFERENCE
- flux3 速度优势在消费级 GPU 显著（RTX 5090 distilled 4.1s vs flux2 9B 蒸馏 ~2s——**flux2 9B 在 RTX 5090 上反而更快**；flux3 在 RTX 4070 上 8.9s vs flux2 4B 1.2s（5090 口径）不可直接比——硬件口径不同，须分硬件列）。INFERENCE
- upsampler 是 flux3 的硬依赖：本地实装已在盘 qwen3.5_9b_flux3_prompt_upsampler_w4a8 但模板未接链——按官方口径，当前本地 flux3 实际处于「无 upsampler」退化态，质量主张不可直接套用官方数字。JUDGMENT

## Support（顶梁柱主张的支撑摘录）
- Claim: flux3 必须 prompt upsampler
  Source: [4]
  Support: README 三处明文「do not use the model without it」；upsampler 为 9B Qwen3.5-9B 微调，默认开启。
- Claim: 5.6B 排除文本编码器
  Source: [3]
  Support: 官方博客脚注明文「Parameter counts are for the image generator … text encoders are not counted」。
- Claim: flux2 4B/9B 许可证差异
  Source: [1][2]
  Support: 模型概览表：4B Apache 2.0；9B/9B KV FLUX Non-Commercial License。

## Conflicts / Gaps（冲突与缺口）
- flux3 Base CFG：博客 3.5 vs GitHub 表 4——存在分歧，未核实。
- flux2 4B 显存：博客 ~13GB vs GitHub ~8GB——口径未明（是否含编码器）。
- flux2 官方无可引用的人类偏好分项/学术基准数字（见 task-a）。

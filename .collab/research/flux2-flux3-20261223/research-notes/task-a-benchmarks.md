---
task_id: a
objective: 标准化基准实测——GenEval 等学术基准在 flux2/flux3 上是否有可回溯一手分数（官方 release / 论文 / 权威榜单）
status: complete
confidence: high
falsifier: 若找到任一模型的官方 GenEval/T2I-CompBench 分数，则「学术基准缺口」结论反转，须重排维度权重
---

## Sources（来源登记）
[1] sota2 GenEval 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-geneval-and-efficiency-metrics | 榜单聚合站 | 2026-07-02
[2] EPFL-VITA flux2-klein-1step-rdm 模型卡 | https://huggingface.co/epfl-vita/flux2-klein-1step-rdm | 第三方论文模型卡（arXiv:2607.02375） | 2026-07-02
[3] INCModel3 FLUX.2-klein-9B-MXFP8-RTN-AutoRound 模型卡 | https://huggingface.co/INCModel3/FLUX.2-klein-9B-MXFP8-RTN-AutoRound | 第三方量化模型卡 | 2026 年（未标日期）
[4] Intel-AI FLUX.2-klein-4B-MXFP4-RTN-AutoRound 模型卡 | https://huggingface.co/intel-ai/FLUX.2-klein-4B-MXFP4-RTN-AutoRound/blob/29723cf1866ce25f8befc18a3b1f01c7cec7cf43/README.md | 第三方量化模型卡 | 2026 年（未标日期）
[5] sota2 GenEval 2 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-2-compositional-and-efficiency-metrics | 榜单聚合站 | 2026-05-12
[6] BFL FLUX.2 [klein] 发布博客 | https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence | 官方 | 2026-01-15
[7] BFL FLUX 3 Image Klein 发布博客 | https://bfl.ai/blog/flux-3-image-klein | 官方 | 2026-10-15
[8] fluxbbs 聚合转载 | https://fluxbbs.com/black-forest-labs-flux3-image-klein-2026 | 聚合站 | 2026-10

## Findings（只放事实·标 FACT）
- BFL 两篇发布博客（[6][7]）与两仓 README（flux2/flux-3-image-klein）均未公布 GenEval/T2I-CompBench/DSG-1K/DrawBench/CLIPScore 任何学术基准分数；官方评测面仅为内部 Elo（Pareto 图）与 AA 人类偏好榜。FACT
- GenEval（原版）第三方可回溯读数存在于量化/蒸馏衍生模型卡，非官方原生 checkpoint：klein-4B BF16 GenEval 82.19（Intel-AI AutoRound 评估 [4]）；klein-9B BF16 0.856（INCModel3 vllm-omni harness [3]）；sota2 汇总 Native 4 步 1024×1024 读数 84（4B）/84（9B）/83（base-9B 50×2）/78（base-4B 50×2），2026-07-02。FACT
- GenEval 2（GenEval2，2026 年新版）FLUX.2-Klein-9B（RTX 6000 Ada）Prompt Compositionality 34.16、Atom 79.06、Object 95.82、Attribute 88.86、Count 57.55、Position 75.13、Verb 37.55（sota2 汇总 [5]）。FACT
- EPFL-VITA 论文模型卡自报 4 步 teacher（klein-4B）standard-mmdet GenEval 0.7944（553 prompts），并明示 GenEval 部分在分布内（训练生成池含 17.6% GenEval prompts），T2I-CompBench 未测。[2] FACT
- flux3 相关学术基准检索：GenEval 唯一命中为 fluxbbs 聚合站「Klein 得分 0.87，与全量版差距不超过 3 个百分点」[8]——聚合站、无一手来源回链、与官方博客口径无对应，**判定不可承重**（主理人先前自研稿曾采信同源数字，已证不可回溯，禁止复用）。FACT
- 官方博客 flux3 仅以内部 Elo 对比（vs klein 9B +91 T2I/+70 编辑）与参数口径说话；无任何学术基准数字。[7] FACT

## Analysis（自家综合·标 INFERENCE/JUDGMENT）
- **学术基准缺口坐实**：flux2 有第三方 GenEval/GenEval 2 读数（但均为衍生模型卡/聚合汇总，官方原生 checkpoint 数字未由 BFL 公布）；flux3 学术基准面**零可回溯一手数字**。INFERENCE
- GenEval 第三方读数不可直接对比：评估 harness 不同（vllm-omni vs AutoRound 自评 vs standard-mmdet）、量化口径不同（BF16/MXFP8/MXFP4），且 sota2 数字与模型卡数字存在量级/精度差异（如 9B 0.856 vs 84）。存在分歧，差异源于 harness 与量化。INFERENCE
- flux2 GenEval 读数约 82-86（第三方）与 flux3 的 UNKNOWN 无法构成对比格；报告须在维度 3 标注缺口，不可以 fluxbbs 0.87 填格。JUDGMENT

## Support（顶梁柱主张的支撑摘录）
- Claim: BFL 官方未公布 GenEval 等学术基准分数
  Source: [6][7]
  Support: 两篇发布博客与两仓 README 全文检索无 GenEval/T2I-CompBench/DSG-1K/DrawBench 数字，官方评测仅内部 Elo 图表与 AA 榜。
- Claim: flux3 学术基准唯一聚合站数字不可回溯
  Source: [8]
  Support: fluxbbs 称「GenEval 0.87」，无引用来源，官方博客无对应数字；与主理人撤回稿曾采信的同源数字一致，证不可回溯。

## Conflicts / Gaps（冲突与缺口）
- 9B GenEval：INCModel3 0.856（BF16，vllm-omni）vs sota2 84（Native 4 步）——口径差（harness/分辨率/量化）未核实，存在分歧。
- 最能降不确定性的证据＝BFL 官方模型卡或论文公布的原生 checkpoint GenEval；目前未找到。

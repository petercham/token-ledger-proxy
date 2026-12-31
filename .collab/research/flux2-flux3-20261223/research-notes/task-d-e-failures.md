---
task_id: d+e
objective: 独立实测与负面反馈（线索 D）+ 反向检索：flux3 失败模式与 flux2 优势残面（线索 E）
status: complete
confidence: medium
falsifier: 若找到 flux3 姿势/视角、多图合成失败模式的官方或独立实测证据，则「flux3 失败面」结论反转
---

## Sources（来源登记）
[1] techgogogo FLUX 3 Image Klein 测评报告 | http://www.techgogogo.com/2026/10/16/flux-3-image-klein-benchmark-review | 第三方实测博客 | 2026-10-16
[2] tw.theblockbeats.news 快讯 | http://tw.theblockbeats.news/flash/372219 | 媒体转述 | 2026-10
[3] char-edit-bench 数据集 | https://huggingface.co/datasets/trjfcgsgsaz/char-edit-bench/blob/main/runs/2026-10-23/comparison.md?code=true | 独立实测（本地 ComfyUI） | 2026-10-23
[4] codedeepai Qwen-Image-2.1 vs FLUX.2 Klein | http://codedeepai.com/blog/qwen-image-2-1-vs-flux-2-klein | 独立实测 | 2026 年（未标日期）
[5] gitcode FLUX 3 Klein 文字渲染实战 | https://blog.gitcode.com/e93259a8141300a346550fd264130952.html | 第三方实测/教程 | 2026 年
[6] howtogen Flux Klein 文字渲染 Q&A | https://howtogen.com/q/how-to-fix-unreadable-text-in-images-generated-by-flux-klein | 社区问答 | 2026 年
[7] outputweekly FLUX 3 Klein vs FLUX 3 Image | https://outputweekly.com/news/flux-3-klein-vs-flux-3-image | 媒体分析 | 2026 年（快照 Nov 3, 2026）
[8] dev.to FLUX.3 Klein vs Seedream 5.5 | https://dev.to/kevin7yi/flux3-klein-vs-seedream-55-picking-an-image-model-for-text-heavy-designs-11i6 | 第三方分析 | 2026 年
[9] GitHub flux-3-image-klein README | https://github.com/black-forest-labs/flux-3-image-klein | 官方 | 2026-10-15

## Findings（只放事实·标 FACT）
- flux3 中文长文本排版实测差：techgogogo 六题实测中文错字密度高（「渔女」「渔民老鹈鹕」「鲸鲨馆」等），图表刻度/占比与提示词不符（柱状图 0/5/19/10/10 刻度对不上，饼图品牌标签错位）。[1] FACT
- flux3 物理常识/镜像一致性实测差：落地镜自拍中镜内女孩发型、手机朝向、桌杯缺失；角色四宫格多视角中抱猫手数、门牙、草莓位置不一致；左撇子咖啡馆左右手/时钟 3:45 均错。[1] FACT
- flux3 多图编辑实测残留：参考图左右男生互换后残留原男生手部/肩部特征。[1] FACT
- Reddit 社区首批反馈（媒体转述 [2]）：姿势调整、视角切换失败案例；有人认为不如上一代 4B；第三方 200 编辑任务盲测 flux3 6.93 vs Nano Banana 2.1 7.20，成本为后者五分之一；姿势调整与多图合成易错。FACT（单一来源转述，置信度有限）
- flux3 官方模型卡 Limitation（经 [5][7] 转述官方）：文字渲染可能不准确或扭曲；bbox 仅引导位置/尺度非硬约束，元素可能越界/缺失。FACT
- flux3 中文/非拉丁文字：techgogogo 实测中文差；dev.to 评测称小字与非拉丁脚本是短板。[1][8] FACT
- flux2 klein 9B 文本渲染实测弱于 Qwen-Image 2.1：codedeepai 同 prompt 10 类 26 作业盲测，英文文本 4.06 vs 4.78（0-5）、天城文 3.33 vs 4.83（55/55 字符全错）；但人像肤质/真实感、编辑指令遵循（5/5）、速度（28.2s vs 51.8s 中位）占优。[4] FACT
- flux2 klein 4B 优势残面：Apache 2.0 许可证、RTX 3090/4070 可跑、5090 约 1.2s 出图；LoRA 生态（如 AI2Kit 训练方案，社区报道）。[4][9]（LoRA 生态为单一社区来源，置信度有限）
- flux3 速度优势在本地 ComfyUI 独立实测（char-edit-bench [3]）：RTX 5060 Ti 16GB 双卡，FLUX.3 Klein int8 编辑 8.1-30s vs FLUX.2 Klein 9B KV FP8 16.3-23.5s vs Qwen 36-50s——flux3 编辑在该实测中更快；但该实测无自动质量评分（仅定性画廊）。FACT
- flux2 9B KV 优势：官方称多参考编辑比 4B 更快、质量相等；本调研未找到独立实测验证。单一来源（官方），置信度有限。FACT
- flux3 upsampler 缺失退化：官方明文短 prompt 结果「noticeably weaker」[9]；本地实装模板未接 upsampler 链＝实际处于退化态。FACT

## Analysis（自家综合·标 INFERENCE/JUDGMENT）
- flux3 失败面集中于：中文/密集排版、物理一致性（镜像/手数）、多视角身份一致、多图合成残留——与 AA 整体 Elo 高分并存，说明人类偏好榜对这些失败模式不敏感（偏好投票偏好整体观感）。INFERENCE
- flux2 9B 残面：真实感/人像、编辑指令遵循、亚秒级交互；文本渲染与非拉丁脚本弱。flux2 4B 残面：许可证（Apache 2.0）+ 消费级显存。INFERENCE
- flux3 的 upsampler 依赖是部署风险：本地未接链时官方数字不可套用；char-edit-bench 实测用了官方 INT8 upsampler，故其速度/质量数字含 upsampler 前处理，与未接链的本地实装不可直接类比。JUDGMENT

## Support（顶梁柱主张的支撑摘录）
- Claim: flux3 中文/密集排版实测差
  Source: [1]
  Support: 六题实测中文错字密度高，图表刻度与占比与提示词不符。
- Claim: flux2 9B 文本渲染弱于 Qwen-Image 2.1
  Source: [4]
  Support: 同 prompt 26 作业盲测英文 4.06 vs 4.78、天城文 3.33 vs 4.83。

## Conflicts / Gaps（冲突与缺口）
- flux3 失败面证据多为单源博客（techgogogo）与媒体转述（Reddit/盲测），无官方确认；char-edit-bench 无自动评分。
- flux2 4B/9B 在 AA 之外的独立质量对比缺失（本调研未见同口径第三方盲测）。

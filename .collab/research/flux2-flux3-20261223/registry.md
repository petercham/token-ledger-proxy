# registry.md · 批准来源池（flux2/flux3 调研）

只收可追溯来源，一行一条：编号｜标题｜URL｜类别｜时点｜承载主张。verify_citations.py 以此为批准池（sources.json 由本件转出）。

| 编号 | 标题 | URL | 类别 | 时点 | 承载主张 |
|---|---|---|---|---|---|
| S1 | FLUX.2 [klein]: Towards Interactive Visual Intelligence（BFL 博客） | https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence | 官方 | 2026-01-15 | 9B+8B Qwen3 编码器/4 步蒸馏、4B Apache 2.0、9B 非商业、13GB VRAM、FP8/NVFP4 提速、GB200 bf16 测速口径 |
| S2 | black-forest-labs/flux2 README | https://github.com/black-forest-labs/flux2 | 官方 | 2026-01-15 | 模型概览表（步数/许可）、9B KV、dev prompt upsampling、4B ~8GB |
| S3 | FLUX 3 Image Klein: open weights, 5.6B parameters（BFL 博客） | https://bfl.ai/blog/flux-3-image-klein | 官方 | 2026-10-15 | 5.6B 排除编码器、+91/+70 内部 Elo、11.2GB/5.6GB、INT8 8GB、RTX 5090 ~4s/4070 <9s、Kommunity 许可 |
| S4 | black-forest-labs/flux-3-image-klein README | https://github.com/black-forest-labs/flux-3-image-klein | 官方 | 2026-10-15 | 必须 upsampler、16 步/50 步、速度表图（distilled/base）、B200 显存表、Qwen3-VL-4B 编码器、10 参考图/4K/bbox |
| S5 | docs.bfl.ai Release Notes | https://docs.bfl.ai/release-notes | 官方 | 2026-12-17 快照 | FLUX 3 Image Klein 2026-10-15 发布、Distilled 16 步 CFG 1、Base 50 步 CFG 3.5、4K/10 参考图、API 价 $0.009 |
| S6 | BFL flux-2-klein 模型页 | https://bfl.ai/models/flux-2-klein | 官方 | 2026-12-22 检索 | 9B ~0.5s(GB200)/~2s(5090)/19.6GB；4B ~0.3s/~1.2s/8.4GB；Base 50 步数据 |
| S7 | AA-Image-T2I v2.1 开放权重榜 | https://artificialanalysis.ai/zh/image/leaderboard/text-to-image/open-weights | 权威榜单 | 快照 2026-12-22 | T2I Elo：flux3 Klein 1038±11；9B 929±10；4B 835±12 |
| S8 | AA-Image-Editing v2.1 开放权重榜 | https://artificialanalysis.ai/image/leaderboard/editing?open-weights=true&trk=public_post_comment-text | 权威榜单 | 快照 2026-12-22 | Editing Elo：flux3 Klein 1069±13；9B 1013±13；4B 940±16 |
| S9 | arena.ai FLUX.2 klein 9B Text-to-Image Art | https://arena.ai/leaderboard/image/text-to-image/art/models/flux.2-klein-9b-29wh | 权威榜单 | 更新 2026-12-16 | Art 1078±6，#67/90 |
| S10 | arena.ai FLUX.2 klein 9B Image Edit Commercial Design | https://arena.ai/leaderboard/image/image-edit/single-image-commercial-design/models/flux.2-klein-9b-29wh | 权威榜单 | 更新 2026-12-09 | Commercial Design 1228±7，#44/51 |
| S11 | sota2 GenEval 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-geneval-and-efficiency-metrics | 榜单聚合站 | 2026-07-02 | 第三方 GenEval 读数（衍生模型口径） |
| S12 | sota2 GenEval 2 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-2-compositional-and-efficiency-metrics | 榜单聚合站 | 2026-05-12 | FLUX.2-Klein-9B GenEval 2 分项 |
| S13 | EPFL-VITA flux2-klein-1step-rdm 模型卡 | https://huggingface.co/epfl-vita/flux2-klein-1step-rdm | 第三方论文模型卡 | 2026-07-02 | 4 步 teacher GenEval 0.7944（部分在分布内） |
| S14 | INCModel3 FLUX.2-klein-9B-MXFP8-RTN-AutoRound 模型卡 | https://huggingface.co/INCModel3/FLUX.2-klein-9B-MXFP8-RTN-AutoRound | 第三方量化模型卡 | 2026 年 | 9B BF16 GenEval 0.856 / MXFP8 0.853 |
| S15 | Intel-AI FLUX.2-klein-4B-MXFP4-RTN-AutoRound 模型卡 | https://huggingface.co/intel-ai/FLUX.2-klein-4B-MXFP4-RTN-AutoRound/blob/29723cf1866ce25f8befc18a3b1f01c7cec7cf43/README.md | 第三方量化模型卡 | 2026 年 | 4B BF16 GenEval 82.19 / MXFP4 79.97 |
| S16 | techgogogo FLUX 3 Image Klein 测评报告 | http://www.techgogogo.com/2026/10/16/flux-3-image-klein-benchmark-review | 第三方实测博客 | 2026-10-16 | flux3 中文/物理/多视角/多图编辑失败案例 |
| S17 | tw.theblockbeats.news 快讯 | http://tw.theblockbeats.news/flash/372219 | 媒体转述 | 2026-10 | Reddit 社区反馈、200 任务盲测 6.93 vs 7.20（单一来源） |
| S18 | char-edit-bench 数据集 | https://huggingface.co/datasets/trjfcgsgsaz/char-edit-bench/blob/main/runs/2026-10-23/comparison.md?code=true | 独立实测 | 2026-10-23 | ComfyUI 编辑计时（RTX 5060 Ti 双卡） |
| S19 | codedeepai Qwen-Image-2.1 vs FLUX.2 Klein | http://codedeepai.com/blog/qwen-image-2-1-vs-flux-2-klein | 独立实测 | 2026 年 | 同 prompt 26 作业：文本渲染与真实感分化 |
| S20 | gitcode FLUX 3 Klein 文字渲染实战 | https://blog.gitcode.com/e93259a8141300a346550fd264130952.html | 第三方实测/教程 | 2026 年 | 官方 Limitation 转述：文字可能不准确/扭曲 |
| S21 | howtogen Flux Klein 文字渲染 Q&A | https://howtogen.com/q/how-to-fix-unreadable-text-in-images-generated-by-flux-klein | 社区问答 | 2026 年 | 长文本 ~9 字符上限（社区经验） |
| S22 | outputweekly FLUX 3 Klein vs FLUX 3 Image | https://outputweekly.com/news/flux-3-klein-vs-flux-3-image | 媒体分析 | 2026 年（快照 Nov 3） | AA Elo 1119 vs 1043、文本渲染软肋、本地 INT8 速度 |
| S23 | dev.to FLUX.3 Klein vs Seedream 5.5 | https://dev.to/kevin7yi/flux3-klein-vs-seedream-55-picking-an-image-model-for-text-heavy-designs-11i6 | 第三方分析 | 2026 年 | 小字/非拉丁脚本短板（单一来源） |
| S24 | mflux FLUX 3 Image Klein README | https://github.com/LXD-8/mflux/raw/5171ae15e84f81046f9685fd77bf0bafa3187b61/src/mflux/models/flux3/README.md | 第三方实现 | 2026 年 | Qwen3-VL-4B 编码器确认、upsampler 18.8GB、LoRA 生态 |
| S25 | AIM-T2I: Text-to-Image Model Leaderboard | https://aimultiple.com/text-to-image-models | 独立实测榜单 | 2026-12-04 | 业务提示词榜：FLUX 3 Klein 0.35（第 14/14）·prompt rewriting 关 |

去重声明：fluxbbs 聚合转载（GenEval 0.87）未入池（不可回溯）；baike.baidu.com / madebyagents.com 等聚合站仅作线索，未承重、未入池。

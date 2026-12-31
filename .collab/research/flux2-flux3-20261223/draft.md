# flux2 / flux3 差异测评比较分析报告

- 日期＝2026-12-23；档位＝Full report；领域＝software-tech（Shortlist Comparison / Decision Pack 形态）
- 读者＝单人运维决策者（本机 ComfyUI 分段流水线，已实装 flux2 klein 9B KV fp8 与 flux3 klein int8 convrot）
- 本报告只回答「flux2 与 flux3 在生成上各维度差多少、选哪个、边界条件」，不做不可逆部署决策；不外发
- 证据标签闭集：FACT（来源直载）/ INFERENCE（由来源推出）/ JUDGMENT（权衡判断）/ UNKNOWN（未找到可靠证据）/ STALE（超 12 月）

---

## 摘要（结论先行）

**flux3 Klein 在人类偏好与整体质量上领先 flux2 klein 9B，且参数更少、消费级 GPU 速度更优；但它有三个硬前提——必须接 prompt upsampler、中文/密集排版与物理一致性实测弱、许可证为 Kommunity（$5M 门槛）。flux2 klein 4B 是唯一可商用的全自由选项（Apache 2.0），flux2 klein 9B 真实感与编辑指令遵循占优、RTX 5090 上蒸馏版约 2s 反而比 flux3 快。**[7][8][1][3][4]

一句话选型：**默认生成/编辑用 flux3（且必须接 upsampler）；需要商用权重或亚秒交互用 flux2 klein 4B；需要真实感人像与精细编辑指令时 flux2 klein 9B 仍有残面。** JUDGMENT

---

## 1. 定义与边界

决策语境：存量两代并存的本机 ComfyUI 流水线（T/D/V 三段），决策是「默认用哪代、何时切另一代、是否替换」。硬约束：单机 GPU（RTX 5090/4070/3070 级口径）、本地离线、ComfyUI 兼容、商用可能性待核。闭源 FLUX.2 [pro] / FLUX 3 Image 仅作参照列，不评分。[5]

## 2. 候选全集

| 候选 | 代 | 步数 | 本地实装 | 评分 |
|---|---|---|---|---|
| FLUX.2 [klein] 4B | flux2 | 4（蒸馏）/50（Base） | 未实装 | 评分 |
| FLUX.2 [klein] 9B | flux2 | 4（蒸馏）/50（Base） | 实装 9B KV fp8 | 评分 |
| FLUX 3 Image Klein | flux3 | 16（蒸馏）/50（Base） | 实装 int8 convrot | 评分 |
| FLUX 3 Image Klein Base | flux3 | 50（CFG 3.5） | 未实装 | 评分 |
| FLUX.2 [pro] / FLUX 3 Image | — | — | 未实装 | 参照列（不评分） |

## 3. 核心指标与口径（字段表）

九维字段见 research-plan §三。口径约定：速度/显存按硬件与量化分列，不跨口径比较；质量分两套坐标系——BFL 内部 Elo 与 Artificial Analysis（AA）人类偏好 Elo，**禁跨体系相减**；学术基准（GenEval 等）仅收可回溯一手数字，聚合站数字不承重。

## 4. 关键玩家（候选矩阵）

逐格三标；`UNKNOWN` 后注明缺什么证据。参数口径：官方「参数」为生成器参数，文本编码器不计（flux3 官方明文 [3]；flux2 博客 9B+8B 编码器明文 [1]）。

| 维度 | flux2 klein 4B | flux2 klein 9B | flux3 Klein（蒸馏） | flux3 Klein Base |
|---|---|---|---|---|
| 1. 参数与架构 | 4B 生成器 + Qwen3-4B 编码器，4 步蒸馏（FACT [1]） | 9B 生成器 + Qwen3-8B 编码器，4 步蒸馏；9B KV 编辑变体（FACT [1][2]） | 5.6B 生成器（不计编码器）+ Qwen3-VL-4B 编码器，16 步无 CFG（FACT [3][4][24]） | 50 步，CFG 3.5（博客）/4（仓表，存在分歧）（FACT [3][4]） |
| 2. 图像质量（综合） | AA T2I 835±12、Editing 940±16（FACT [7][8]） | AA T2I 929±10、Editing 1013±13（FACT [7][8]） | AA T2I 1038±11、Editing 1069±13（FACT [7][8]） | UNKNOWN（缺：Base 版无独立 AA 榜单证据） |
| 3. 指令遵循（学术基准） | GenEval 第三方 BF16 82.19（FACT [15]）；聚合汇总口径另见 [11]；官方原生 UNKNOWN | GenEval 第三方 0.856（FACT [14]）；GenEval 2 Prompt Comp. 34.16（FACT [12]）；1 步衍生版部分在分布内读数 0.7944（FACT [13]） | UNKNOWN（缺：官方/一手学术基准证据；聚合站 0.87 不可回溯） | UNKNOWN（缺：学术基准证据） |
| 4. 文本渲染 | 独立盲测英文 4.06/5、天城文 3.33/5（FACT [19]） | 独立盲测英文 4.06/5、天城文 3.33/5（FACT [19]） | 官方 Limitation：文字可能不准确/扭曲；中文实测差（FACT [20][16]） | UNKNOWN（缺：Base 文本渲染独立实测） |
| 5. 多图编辑/参考图/边界框/分辨率 | 多参考编辑支持；400 万像素编辑（社区聚合口径，承重待核，INFERENCE） | 多参考编辑；9B KV 编辑更快（官方单一来源，FACT [2]） | 最多 10 张参考图、原生 4K、边界框、像素级编辑（FACT [3][4]） | 同蒸馏版能力面（FACT [4]） |
| 6. 生成速度 | RTX 5090 ~1.2s（1024²，官方模型页）（FACT [6]）；4070 UNKNOWN（缺：官方 4070 数字，博客仅称 13GB 可跑） | RTX 5090 ~2s（FACT [6]）；4070 UNKNOWN | 1024² T2I：5090 4.1s / 4070 8.9s（INT8 ComfyUI）；2048²：5090 15.0s / 4070 50.4s（FACT [4]） | 1024² T2I：5090 12.5s / 4070 38.0s（FACT [4]） |
| 7. 显存占用 | 官方 ~8.4GB（5090，模型页）vs ~13GB（博客），存在分歧（FACT [6][1]） | 19.6GB（5090，模型页）（FACT [6]） | B200 峰值：distilled bf16 31GB / fp8 26GB / nvfp4 25GB；INT8 8GB 可跑（FACT [4]） | B200 峰值：bf16 31GB / fp8 29GB / nvfp4 26GB（FACT [4]） |
| 8. 提示词链路 | 无 upsampler 要求（Qwen3 编码器直编）（FACT [2]） | 同 4B（FACT [2]） | **必须 prompt upsampler**（9B Qwen3.5-9B 微调，Apache 2.0，默认开启）（FACT [4]） | 必须（FACT [4]） |
| 9. 许可证与商用 | Apache 2.0（FACT [1][2]） | FLUX Non-Commercial（FACT [1][2]） | FLUX Kommunity（年营收 < $5M 可商用）（FACT [3]） | 同蒸馏版（FACT [4]） |

**字段覆盖自检**：矩阵 4 候选 × 9 维 = 36 格；UNKNOWN 格 4（flux3 Base 质量/文本渲染 + flux3 学术基准 + 4B/9B 4070 速度）；单源格主要为 flux2 9B KV 速度主张与 4B 显存口径。登记于 evaluation.md。

## 5. 内行必答问题

1. **真实同类生产环境失败案例**：flux3 中文长文本排版错字密度高、图表刻度/占比错、落地镜镜像一致性崩、多视角身份不一致、多图编辑残留原图特征——独立实测博客六题全过不过，详见 §7。[16]
2. **迁移与回滚成本**：两代均为 ComfyUI 原生节点，权重/编码器/VAE 三件套互不通用（flux2 用 Qwen3 编码器，flux3 用 Qwen3-VL-4B）；切换＝换三件套 + 工作流（flux3 需接 upsampler 链）。本机实装已双线在盘，回滚成本低（工作流级，非代码级）。INFERENCE
3. **社区负面反馈集中区**：flux3——姿势调整/视角切换失败、中文差（媒体转述 Reddit + 独立博客）；flux2——文本渲染弱、天城文全错（独立盲测）。[17][19]
4. **许可走向**：flux2 9B 非商业许可为既有口径（改名无实质变更）；flux3 Kommunity $5M 门槛为新口径，需注意「权重商用」与「出图商用」是不同权利面。[1][3]
5. **团队技能栈差距**：本仓已实装双线工作流，技能栈差距为零；缺口在 flux3 upsampler 链未接（模板未接链），属工序缺口非技能缺口。FACT（本地实装背景，主理人核实）
6. **真问题还是叙事**：flux3「5.6B 击败 9B」叙事成立于人类偏好榜（AA T2I +109、Editing +56，区间无重叠 [7][8]），但学术基准面缺口未坐实；其失败面（中文/物理一致性）与偏好榜高分并存，说明偏好榜对失败模式不敏感。INFERENCE

## 6. 特有信息源（层级）

①官方博客/仓/模型页（S1-S6）；②权威榜单 AA/arena（S7-S10）；③独立实测（S16-S19、S25）；④第三方模型卡（S13-S15、S24）。聚合站（fluxbbs/baike/madebyagents）仅作线索，承重零采用。

## 7. 证据对比（维度详解）

### 7.1 质量：人类偏好面（共识）
flux3 Klein 在 AA 两榜均领先 flux2 klein 9B 且 95% 区间无重叠（T2I 1038±11 vs 929±10；Editing 1069±13 vs 1013±13，AA 快照 2026-12-22）。[7][8] BFL 内部 Elo 对比（+91 T2I / +70 Editing）方向一致但属另一坐标系，**禁相减**。[3] 另一快照口径下 flux3 Klein AA 读数曾报 1119 vs 闭源 flux3 Image 1043，须以快照日区分，禁与本快照 1038 直接混读。[22] arena.ai 旁证：klein 9B Art 1078±6、Commercial Design 1228±7。[9][10]

### 7.2 指令遵循：学术基准缺口（坐实）
flux2：第三方 GenEval 读数存在但均为衍生模型卡/聚合汇总（4B BF16 82.19 [15]；9B BF16 0.856 [14]；GenEval 2 分项 [12]；sota2 聚合汇总 [11]；1 步衍生版部分在分布内读数 [13]），官方原生 checkpoint 数字未公布。flux3：**零可回溯一手学术基准数字**——聚合站 fluxbbs 的「0.87」无来源回链、与官方博客无对应，判定不可承重（主理人先前自研稿曾采信同源数字，已证不可回溯，禁止复用）。故维度 3 对 flux3 写 UNKNOWN，不猜。INFERENCE

### 7.3 文本渲染（存在分歧·口径不同）
flux2：独立盲测英文文本弱于 Qwen-Image 2.1（4.06 vs 4.78）、天城文 55/55 全错（3.33 vs 4.83）；但人像真实感与编辑指令遵循占优；可读文本约 9 字符上限社区口径。[19][21] flux3：官方模型卡 Limitation 明示文字可能不准确/扭曲；中文长文本实测错字密度高；小字与非拉丁脚本短板有第三方对比旁证。[20][16][23] 两代文本渲染均非强项，中文场景均弱于 Qwen 系。INFERENCE

### 7.4 编辑与布局
flux3：最多 10 张参考图、原生 4K、边界框（bbox 仅引导位置/尺度非硬遮罩）、像素级编辑——能力面最全。[3][4] flux2：多参考编辑支持，9B KV 编辑比 4B 更快（官方单一来源，置信度有限）。[2] 独立实测（RTX 5060 Ti 双卡 ComfyUI）：flux3 int8 编辑 8.1-30s vs flux2 9B KV 16.3-23.5s vs Qwen 36-50s，flux3 在该实测中更快（无自动质量评分，仅定性）。[18]

### 7.5 速度与显存（分硬件分量化列）
flux2 蒸馏版在消费级 GPU 极快：4B RTX 5090 ~1.2s/8.4GB；9B RTX 5090 ~2s/19.6GB。[6] flux3 蒸馏版：5090 4.1s、4070 8.9s（1024² T2I，INT8 ComfyUI）；2048² 5090 15.0s、4070 50.4s。[4] **注意**：RTX 5090 上 flux2 9B 蒸馏版（~2s）反而比 flux3（4.1s）快；flux3 速度优势主要体现在相对同代 Base（约 6 倍）和相对 Qwen 的 API 延迟对比上。[6][4] 显存：flux3 B200 峰值 bf16 31GB（含编码器与运行时开销），INT8 可下探 8GB（RTX 3070 级）；flux2 4B 显存口径存在分歧（博客 ~13GB vs 模型页 8.4GB，口径未明）。[1][4][6]

### 7.6 提示词链路（硬差异）
flux3 **必须**接 prompt upsampler（9B Qwen3.5-9B 微调），官方三处明文「do not use without it」，短 prompt 结果「noticeably weaker」；第三方实现口径下接 upsampler 全栈显存约 18.8GB。[4][24] 本机实装 upsampler 权重在盘但模板未接链——**当前本地 flux3 实际处于退化态，官方数字不可直接套用**。JUDGMENT flux2 klein 无此要求（仅 dev 版受益于 upsampling）。[2]

### 7.7 许可证（商用边界）
flux2 4B Apache 2.0（全自由）；9B/9B KV 非商业许可。flux3 Kommunity（年营收 < $5M 可商用出图，权重商用另需授权）。[1][3] 本仓当前实装的 flux2 9B KV 与 flux3 均为非全自由口径，商用前须逐条核授权文本（模型卡 LICENSE.md）。INFERENCE

## 8. 场景侧重：Shortlist Comparison → 推荐与「何时不推荐」

**推荐**：
- 默认生成/编辑（本机 ComfyUI）→ **flux3 Klein 蒸馏 + upsampler 链接通**（AA 两榜领先、10 参考图、4K、bbox、INT8 8GB 可跑）。JUDGMENT
- 亚秒交互/实时预览、或商用权重 → **flux2 klein 4B**（Apache 2.0、5090 ~1.2s、8.4GB）。JUDGMENT
- 真实感人像/精细编辑指令、且在 RTX 5090 级硬件 → **flux2 klein 9B**（~2s、编辑指令遵循实测 5/5）。JUDGMENT

**何时不推荐**：
- 中文长文本/密集排版/图表 → 三者均弱，优先 Qwen 系（文本渲染实测占优）；flux3 中文实测差。INFERENCE
- 需要物理一致性强保证（镜像/多视角身份）→ flux3 实测失败面明显，PoC 须先验证。INFERENCE
- 未接 upsampler 链的 flux3 → 不推荐直接投产（官方明文退化）。JUDGMENT

## 9. 风险、未知与代价

- **学术基准缺口**：flux3 GenEval 等数字 UNKNOWN，维度 3 结论不可定量；flux2 数字亦仅第三方衍生口径；聚合榜中 flux3 Klein 的 AIM-T2I 类读数（如 0.35 口径）未给出可回溯评测细节，承重有限。[25]
- **upsampler 依赖**：flux3 质量数字含 upsampler 前处理；未接链时实际质量下降幅度无量化证据。
- **AA 快照漂移**：AA-Image-Editing 两次快照值差 6 Elo（1069 vs 1063），榜单滚动更新，引用须标快照日。
- **BFL 内部 Elo 不可外推**：+91/+70 为内部评测口径，与 AA 差值（+109/+56）方向一致但不可相减。
- **显存口径分歧**：flux2 4B 显存 ~8.4GB vs ~13GB；flux3 B200 峰值 31GB 为全栈口径（DiT+编码器+运行时），与「生成器权重 11.2GB」不同口径。

## 10. 社区负面反馈（内行必答）

见 §5 第 3 条。flux3：姿势/视角失败、中文差、多图合成残留（独立博客 + Reddit 转述，单一来源为主，置信度有限）；flux2：文本渲染弱、非拉丁脚本全错（独立盲测）。[16][17][19]

## 11. 不适配场景

中文密集排版、图表数字生成、镜像/物理一致性强需求、未接 upsampler 的 flux3 部署、商用权重分发（flux2 9B/flux3 均非全自由许可）。

## 12. 采用前注意

1. 接通 flux3 upsampler 链（权重在盘，模板待接）再做任何质量 PoC，否则结论无效。
2. 商用前逐条核对 LICENSE.md（flux2 9B 非商业；flux3 Kommunity $5M 门槛与「权重商用 vs 出图商用」分立）。
3. 4070/3070 级硬件须用 INT8 构建（flux3 参考代码无 int8 路径，须走 ComfyUI int8 文件）；flux2 4B 4070 速度官方未公布，PoC 须自测。
4. flux3 Base CFG 口径存在分歧（博客 3.5 / 仓表 4），微调前以仓表为准并实测确认。

## 13. PoC 计划

1. **upsampler 接通 PoC**：flux3 蒸馏 + INT8 + upsampler 链 vs 无 upsampler 链，同 prompt 盲测（10 组）——验证退化幅度。
2. **中文排版 PoC**：三代同 prompt 中文海报/图表各 5 张，逐字核错——验证中文弱是否如实测。
3. **速度 PoC**：本机 GPU（5090/4070）1024² 与 2048² T2I/编辑计时——补官方缺失的 4070 flux2 数字。

## 14. ADR 草案

- **决策**：默认生成/编辑＝flux3 Klein 蒸馏（upsampler 接通后）；亚秒/商用＝flux2 klein 4B；真实感人像＝flux2 klein 9B。
- **依据**：AA 两榜领先（§7.1）、速度/显存分硬件对比（§7.5）、许可证分级（§7.7）。
- **代价**：flux3 学术基准 UNKNOWN；upsampler 链为硬依赖；中文场景不适配。
- **回滚**：双线权重已在盘，工作流级切换。

## 15. 跟踪计划

- AA 榜单滚动更新：下次引用须刷新快照（本报告快照 2026-12-22，超过 3 个月重查）。
- 官方是否公布 flux3 学术基准数字：若公布，维度 3 UNKNOWN 须重排。
- 本地 flux3 upsampler 链接通后，复测 §7.6 退化幅度结论。

---

## 参考文献

[1] FLUX.2 [klein]: Towards Interactive Visual Intelligence | https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
[2] black-forest-labs/flux2 README | https://github.com/black-forest-labs/flux2
[3] FLUX 3 Image Klein: open weights, 5.6B parameters | https://bfl.ai/blog/flux-3-image-klein
[4] black-forest-labs/flux-3-image-klein README | https://github.com/black-forest-labs/flux-3-image-klein
[5] docs.bfl.ai Release Notes | https://docs.bfl.ai/release-notes
[6] BFL flux-2-klein 模型页 | https://bfl.ai/models/flux-2-klein
[7] AA-Image-T2I v2.1 开放权重榜 | https://artificialanalysis.ai/zh/image/leaderboard/text-to-image/open-weights
[8] AA-Image-Editing v2.1 开放权重榜 | https://artificialanalysis.ai/image/leaderboard/editing?open-weights=true&trk=public_post_comment-text
[9] arena.ai FLUX.2 klein 9B Text-to-Image Art | https://arena.ai/leaderboard/image/text-to-image/art/models/flux.2-klein-9b-29wh
[10] arena.ai FLUX.2 klein 9B Image Edit Commercial Design | https://arena.ai/leaderboard/image/image-edit/single-image-commercial-design/models/flux.2-klein-9b-29wh
[11] sota2 GenEval 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-geneval-and-efficiency-metrics
[12] sota2 GenEval 2 榜单 | https://www.sota2.com/research/sota/text-to-image-generation-on-geneval-2-compositional-and-efficiency-metrics
[13] EPFL-VITA flux2-klein-1step-rdm 模型卡 | https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
[14] INCModel3 FLUX.2-klein-9B-MXFP8-RTN-AutoRound 模型卡 | https://huggingface.co/INCModel3/FLUX.2-klein-9B-MXFP8-RTN-AutoRound
[15] Intel-AI FLUX.2-klein-4B-MXFP4-RTN-AutoRound 模型卡 | https://huggingface.co/intel-ai/FLUX.2-klein-4B-MXFP4-RTN-AutoRound/blob/29723cf1866ce25f8befc18a3b1f01c7cec7cf43/README.md
[16] techgogogo FLUX 3 Image Klein 测评报告 | http://www.techgogogo.com/2026/10/16/flux-3-image-klein-benchmark-review
[17] tw.theblockbeats.news 快讯 | http://tw.theblockbeats.news/flash/372219
[18] char-edit-bench 数据集 | https://huggingface.co/datasets/trjfcgsgsaz/char-edit-bench/blob/main/runs/2026-10-23/comparison.md?code=true
[19] codedeepai Qwen-Image-2.1 vs FLUX.2 Klein | http://codedeepai.com/blog/qwen-image-2-1-vs-flux-2-klein
[20] gitcode FLUX 3 Klein 文字渲染实战 | https://blog.gitcode.com/e93259a8141300a346550fd264130952.html
[21] howtogen Flux Klein 文字渲染 Q&A | https://howtogen.com/q/how-to-fix-unreadable-text-in-images-generated-by-flux-klein
[22] outputweekly FLUX 3 Klein vs FLUX 3 Image | https://outputweekly.com/news/flux-3-klein-vs-flux-3-image
[23] dev.to FLUX.3 Klein vs Seedream 5.5 | https://dev.to/kevin7yi/flux3-klein-vs-seedream-55-picking-an-image-model-for-text-heavy-designs-11i6
[24] mflux FLUX 3 Image Klein README | https://github.com/LXD-8/mflux/raw/5171ae15e84f81046f9685fd77bf0bafa3187b61/src/mflux/models/flux3/README.md
[25] AIM-T2I: Text-to-Image Model Leaderboard | https://aimultiple.com/text-to-image-models

# research-plan · flux2 / flux3 差异多维测评调研

- 日期＝2026-12-23；席位＝产品席（plugcard-product）；档位＝**Full report**（用户明确要求「分析报告」）
- 领域路由＝software-tech（技术候选比较）；骨架＝九段 Shortlist Comparison / Decision Pack 形态（候选全集→统一维度对比表→短名单附由）
- 技能必载已读：deep-research SKILL.md / methodology.md / domains/software-tech.md / notes-format.md / quality-gates.md

## 一、问题与决策语境

**用户原话（权威源）**：「我想知道 flux2/3 的差异，具体在生成上各维度的测评比较分析报告，你能给我吗？对照业界标准化的多模态模型测评」

决策语句翻译：本机（单人运维·ComfyUI 分段流水线）已实装两代开放权重模型，决策者需要一份有证据的维度对比，回答「flux2 与 flux3 在生成质量各维度上差多少、选哪个、边界条件是什么」。新建还是存量？＝存量两代并存，决策是「默认用哪代／何时用哪代／是否替换」。硬约束＝单机 GPU（RTX 5090/4070/3070 级口径）、本地离线、ComfyUI 兼容、商用可能性待核。

## 二、候选全集（行）

| 代 | 候选 | 本地实装 | 评分 |
|---|---|---|---|
| flux2 | FLUX.2 [klein] 4B | 未实装（仅 9B） | 评分 |
| flux2 | FLUX.2 [klein] 9B | 实装 fp8 KV（9.8G，text_encoders/qwen3vl_8b_fp8_scaled，type=flux2；注册条目 flux2-klein-image-edit-turbo；族册 mmd_weights.yaml 登记） | 评分 |
| flux3 | FLUX 3 Image Klein 5.6B 蒸馏版 16 步 | 实装 int8 convrot（5.8G，qwen3vl_4b_int8_convrot，type=flux3；注册 flux3-klein；workflows.local/image_flux3_klein_image_edit.json） | 评分 |
| flux3 | FLUX 3 Image Base 50 步 | 未实装 | 评分 |
| 闭源参照 | FLUX.2 [pro] / FLUX 3 Image | 未实装 | 仅参照列，不评分 |

## 三、字段表（列，检索前定稿）

1. 参数规模与架构（生成器参数、文本编码器、蒸馏步数）
2. 图像质量（综合画质）
3. 指令遵循（GenEval / T2I-CompBench / DSG-1K / DrawBench / CLIPScore 等标准化基准）
4. 文本渲染
5. 多图编辑 / 参考图 / 边界框 / 分辨率上限
6. 生成速度（按硬件分口径：RTX 5090 / 4070 / 3070 级）
7. 显存占用（按量化口径：BF16/FP8/INT8/NVFP4）
8. 提示词链路（是否必须 prompt upsampler）
9. 许可证与商用边界

## 四、线索拆分（P1，每条带可推翻条件）

- **线索 A**：标准化基准实测——GenEval 等学术基准在 flux2/flux3 上是否有可回溯一手分数（官方 release / 论文 / 权威榜单）。可推翻：若找到任一模型的官方 GenEval/T2I-CompBench 分数，则「学术基准缺口」结论反转，须重排维度权重。
- **线索 B**：人类偏好评测——Artificial Analysis AA-Image-T2I / AA-Image-Editing（开放权重）Elo 与分项（文本渲染等子项）。可推翻：若官方或 AA 公布分项口径不一致（如 AA 版本口径变更），须并列写清差异来源，不得直接相减。
- **线索 C**：官方一手材料——BFL 官方发布博客 / GitHub 参考推理仓（flux-3-image-klein 仓有 Benchmarks 速度表）/ 模型卡 / 许可证原文。产品能力主张只采官方层级。特别核实：flux3 是否必须 prompt upsampler、5.6B 参数口径是否排除文本编码器、flux2 klein 4B/9B 许可证差异。
- **线索 D**：独立实测与负面反馈——第三方盲测、社区实测（姿势/视角、多图合成失败模式）、prompt upsampler 缺失时质量退化证据。反向检索必做：只看官方＝幸存者偏差。
- **线索 E（反向检索）**：flux3 的失败模式与 flux2 的优势残面——如 4B 的亚秒级实时交互、Apache 2.0 许可证、LoRA 生态；flux3 人体解剖/密集排版不稳的证据。

## 五、证据与引用纪律

- 标签闭集 FACT/INFERENCE/JUDGMENT/UNKNOWN/STALE（英文）；措辞分级：共识/存在分歧（并列写清口径差异）/个人推测（显式标注）。
- 三关：口径关（BFL 内部 Elo 与 AA Elo 不同坐标系，禁跨体系相减）；时点关（榜单快照标日期，超 12 月标 STALE）；三角关（关键结论 ≥2 独立来源，单源标「单一来源，置信度有限」）。
- claim-specific：产品能力→官方文档/发布记录；速度/显存→官方基准表或可复现实测；质量→人类偏好榜或学术基准；许可→许可证原文。聚合站（fluxbbs 等）只作线索，承重必回一手来源；主理人自研稿曾采信的聚合站 GenEval 数字已证不可回溯，禁止复用。
- 矩阵逐格三标；GenEval 等无证据格写 UNKNOWN（缺＿＿证据），不猜。
- registry 只收可追溯来源，一行一条（编号｜标题｜URL｜类别｜时点｜承载主张）；同源转载去重。
- 定稿前跑 verify_citations.py（fail-closed，exit 1 必修）；Gate 0–5 自检＋评分卡写 evaluation.md。

## 六、写域与纪律

写域仅 `.collab/research/flux2-flux3-20261223/**`（research-plan / research-notes/ / registry.md / draft.md / evaluation.md）。零改业务代码、零碰现网进程（1101/2001/3001/8080/8787）、不 commit、不外发。

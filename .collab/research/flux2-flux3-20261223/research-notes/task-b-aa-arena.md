---
task_id: b
objective: 人类偏好评测——AA-Image-T2I / AA-Image-Editing（开放权重）Elo 与分项
status: complete
confidence: high
falsifier: 若官方或 AA 公布分项口径不一致（如 AA 版本口径变更），须并列写清差异来源，不得直接相减
---

## Sources（来源登记）
[1] AA-Image-T2I v2.1 开放权重榜 | https://artificialanalysis.ai/zh/image/leaderboard/text-to-image/open-weights | 权威榜单 | 检索快照 2026-12-22（榜单为滚动更新）
[2] AA-Image-Editing v2.1 开放权重榜（trk 版） | https://artificialanalysis.ai/image/leaderboard/editing?open-weights=true&trk=public_post_comment-text | 权威榜单 | 检索快照 2026-12-22
[3] AA-Image-Editing v2.1 开放权重榜（无 trk） | https://artificialanalysis.ai/image/leaderboard/editing?models=all&open-weights=true | 权威榜单 | 检索快照 2026-12-22（与 [2] 同一榜单不同快照）
[4] arena.ai FLUX.2 klein 9B Text-to-Image Art | https://arena.ai/leaderboard/image/text-to-image/art/models/flux.2-klein-9b-29wh | 权威榜单 | 更新 2026-12-16
[5] arena.ai FLUX.2 klein 9B Image Edit Commercial Design | https://arena.ai/leaderboard/image/image-edit/single-image-commercial-design/models/flux.2-klein-9b-29wh | 权威榜单 | 更新 2026-12-09
[6] BFL FLUX 3 Image Klein 发布博客 | https://bfl.ai/blog/flux-3-image-klein | 官方 | 2026-10-15

## Findings（只放事实·标 FACT）
- AA-Image-T2I v2.1 开放权重（[1] 快照 2026-12-22）：FLUX 3 Image Klein Elo 1038±11（区间 1027-1049，样本 6,709，#3-5）；FLUX.2 [dev] 锚点 1000；FLUX.2 [klein] 9B 929±10（919-939，样本 12,293，#19-20）；FLUX.2 [klein] 4B 835±12（823-847，样本 7,969，#22）。
- AA-Image-Editing v2.1 开放权重（[2] 快照）：FLUX 3 Image Klein 1069±13（5,252）；FLUX.2 [klein] 9B 1013±13（7,494）；FLUX.2 [klein] 4B 940±16（3,953）。[3] 快照值略有滚动（Klein 1063±12，9B 1010±11，样本数不同）——同一榜单滚动更新所致，存在分歧须标快照时点。
- BFL 内部 Elo（[6]）：flux3 Klein vs flux2 klein 9B「+91 T2I/+70 编辑」——口径为 BFL 内部评测、参数口径为生成器参数（文本编码器不计），非 AA Elo。
- AA Elo 与 BFL 内部 Elo 是不同坐标系：AA T2I 差值（1038-929=109）与 BFL 内部差值（+91）方向一致、量级相近但不可互换；AA Editing 差值 56 vs BFL 内部 +70。存在分歧，差异源于评测集/投票池/口径。FACT
- arena.ai（[4][5]，LMArena）：klein 9B Text-to-Image Art 1078±6（#67/90）；Image Edit Commercial Design 1228±7（#44/51）；样本量 19,315/16,010。arena 与 AA 同为人类偏好但投票池与任务集不同，Elo 不可跨榜相减。FACT
- AA 榜单无文本渲染等子项公开拆分：本检索未见 AA 对 flux2/flux3 的 text-rendering 分项 Elo；仅有整体 Elo。FACT

## Analysis（自家综合·标 INFERENCE/JUDGMENT）
- 人类偏好面共识：flux3 Klein 在 T2I 与 Editing 两榜均显著高于 flux2 klein 9B（AA T2I +109、Editing +56；95% 区间无重叠）；klein 9B 显著高于 klein 4B（+94 T2I、+73 Editing）。INFERENCE
- BFL 内部 Elo 与 AA Elo 方向一致但不可相减：报告须并列两套坐标系，禁止把「+91」与 AA 差值混算。JUDGMENT
- arena.ai 的绝对分与 AA 不同尺度（锚点不同），只作旁证不作主证据。INFERENCE

## Support（顶梁柱主张的支撑摘录）
- Claim: flux3 Klein 在 AA 两榜均领先 flux2 klein 9B 且区间无重叠
  Source: [1][2]
  Support: AA-Image-T2I v2.1 1038±11 vs 929±10；AA-Image-Editing v2.1 1069±13 vs 1013±13，95% 区间无重叠。

## Conflicts / Gaps（冲突与缺口）
- AA-Image-Editing 快照漂移：[2] 1069/1013 vs [3] 1063/1010（样本数亦不同）——滚动更新所致，报告须标「快照 2026-12-22」。
- AA 文本渲染分项未见公开拆分；flux3 模型卡 Limitation 称文字可能不准确/扭曲（见 task-d），文本渲染维度无独立榜单证据。

# ISSUE-INTAKE-20261225-ERRATA-11 — #11 发件方向勘正（只读）

- 勘正席：issue-intake-20261225（工程师席·只读查收席）
- 勘正时刻（UTC）：2026-12-24T22:40:52Z（本机 `date -u` 现读）；API 响应头 `Date: Thu, 24 Dec 2026 22:40:54 GMT`
- 勘正对象：`.collab/inbox/ISSUE-INTAKE-20261225.md`（R1，15186 字节）与 `.collab/inbox/ISSUE-INTAKE-20261225-R2.md`（12346 字节）对 issue #11 的发件方向定性——**本件不覆盖、不修改 R1/R2**，仅以附录勘正形式修正。
- 纪律：只读——未鉴权公开 REST API 现读；未索取 token、未用 gh、未发帖、未改代码、未改 R1/R2。

## §一 复核路径

- `GET https://api.github.com/repos/petercham/token-ledger-proxy/issues/11`（HTTP 200，`X-RateLimit-Remaining: 52`）
- `GET https://api.github.com/repos/petercham/token-ledger-proxy/issues/11/comments?per_page=100`（响应体 `[]`，2 字节）
- 读数缓存：`.scratch/issue-intake-r2-20261225/issue11.json`、`issue11-comments.json`（不入链）

## §二 #11 字段表（现读复证）

| 字段 | 现读值 |
|---|---|
| number | 11 |
| title | `C 侧工单：提交面 400 拒收的 validation 明细索取` |
| state | open |
| user（GitHub 作者） | `petercham`（全仓统一账号，身份须靠帖内署名区分） |
| created_at | 2026-12-24T14:45:32Z |
| updated_at | 2026-12-24T20:14:45Z |
| comments | **0**（issue 字段与 `/comments` 响应体 `[]` 双重复证，R2 读数正确） |
| labels | [] |
| html_url | https://github.com/petercham/token-ledger-proxy/issues/11 |
| 正文长度 | 7548 字节 JSON（含字段包装），正文约 3.4KB |

## §三 正文署名与方向证据（逐字摘录）

1. **标题**：`C 侧工单：提交面 400 拒收的 validation 明细索取`——「C 侧工单」＝发往 C 侧的工单（与本仓其他 `[EXT][A网关→C引擎/池]` 工单同构：标题点收方）。
2. **出具方**：`- 出具：qa-validation-capture-site-r1（软件团队 QA 席，只读核查结论承沿）`——出具席为软件团队 QA 席（A 侧席位命名），非 C 侧席位。
3. **发件声明**：`> 本件已于 2026-12-24 外发至 issue #11，系正式索取（原草案态已解除）。`——发件方自述「外发」至本仓 issue。
4. **收方指称**：`现索取提交面原始响应与 validation 日志，以解除段二冻结`；`请 C 侧就上述两个 prompt_id 提供以下事实读数`——索取对象明指 C 侧。
5. **自称口径**：全文第一人称「A 侧」：`A 侧经代发向 C 提交面发送两份相同图谱`、`A 侧已穷尽在册捕获位`、`A 侧据 validation 明细先修图谱`——发件方自称 A 侧。
6. **依据出处**：正文依据 `.collab/reports/validation-detail-capture-site-2026-12-24.md` 与 `.collab/reports/e2m-submit400-attribution-2026-12-24.md` @`f44b9e13`——此二件在 C 仓 grep 零命中（R1 §五-5 已登记），系因其为 **A 仓文书**，非缺席。

## §四 方向定谳

**#11 为 A→C（A 侧向 C 索取），非 C→A。** 六项证据（标题收方指称、出具方席位、自称 A 侧、收方指称 C 侧、发件声明、依据出处归属）一致，无一项支持 C→A 解读。R1/R2 将 #11 定性为「我方（C 侧）发出索取、待 A 侧回帖」**方向反置**，须以本勘正为准。

R1/R2 错误分类：**发件方向误判**（非读数错误——state/comments/时间戳等字段读数全部正确；错在按标题「C 侧工单」与「已外发至 issue #11」措辞误读为 C 侧发出）。根因：R1 初读时仅凭正文首行「本件已于 2026-12-24 外发至 issue #11」与标题未逐节读出具方/自称口径即定性；R2 未重读 #11 正文（以 diff 恒等为据），错误沿袭。

## §五 #11 要求 C 侧做什么（动作面）

- **动作面（五项事实读数，§五所索明细字段）**：就两臂 prompt_id `646303e1c75b4b4fb0e1ce74aff1ad89` / `5c2eab5579314c80a2fca1ba66fbe594` 提供：①受理 200 时完整原始响应 JSON（含 `node_errors` 等全部字段）；②逐节点 validation 错误清单（拒收节点 id/`class_type`/字段名/期望类型/实际值）；③400 产生层判定（提交面同步校验拒 vs 受理后异步执行/分段层拒）；④发射时刻 ±60 秒服务端日志片段（脱敏可）；⑤节点 64 共享 root 路径 `//nas65a682/ai/Resource/b-input/<sha256>.mp3` 在 C 执行面的可读性读数。
- **期限 / 复验**：**无期限、无时限**。闭环判据（§六）＝明细落档＋独立核签放行后 A 侧修图谱、重跑二分（split_switch true/false 两臂）解除段二冻结；明细不可得时须具名说明不可得层级（日志轮转/未留存/校验层无日志），A 侧据此裁定是否新增捕获位。
- **修法要求**：明确**不要求 C 侧改动**（射程申明：只索取事实读数、不预设拒因、修法权属 C 自决；若明细指向 C 内部缺陷另立 C 内票，本工单不含修法要求）。
- **引用既有工单 / commit**：未引用既有 GitHub issue 编号；引用 A 仓判读档 commit `f44b9e13` 与 `.scratch/E2M-SUBMIT400-ATTRIB-R1/` 原件（sha256 `ea66a637…`）；关联 #4 线索：两臂任务终态 `close.arm = submit_rejected` 与 #4 线程的键类型签名定谳口径相邻，但 #11 未显式指认 #4。

## §六 修正后四类归属与未回清单排序

- **#11 修正归属**：由 R2 的「仍未回（我方发出，待 A 侧回帖）」修正为 **「A 侧新提出需 C 响应」**，与 **#10 并列**。本轮评论数现读仍为 0，C 侧尚未回帖；与 #10 的区别：#10 为 Critical 缺陷归因＋修复请求（动作含定位/修复/双 prompt 复验），#11 为纯事实读数索取（动作含五项读数提供、无修法要求）。
- **修正后未回清单与建议顺序**（替代 R2 §五）：
  1. **#10**（Critical，含修复请求）与 **#11**（事实读数索取）并列为 A 侧新提出待 C 响应——建议主理人同窗裁定：#11 的五项读数属现读直证类（计量册/宿主 history/日志片段），可与 #10 的 caption 产生点定位同批取证；#11 无期限、无修法要求，取证成本低，可先行答复以解除 A 侧段二冻结。
  2. **#3** — A 侧 12-20 补充观察未获回应；Q5 修复 `ed2ec80` 未在线程宣告。
  3. **#6 / #8** — C 侧已回完、A 侧未确认未关单。
  4. **#4 / #7 / #9** — A 侧已关单，无待办。
- R1 §三 #11 条目与 R2 §四「仍未回」#11 条目、R2 §五未回清单第 2 项，**以本勘正为准**；R1/R2 其余内容（字段读数、diff 结论、其他 issue 定性）不受影响。

## §七 读数缺口（如实写）

1. 未鉴权公开面：assignee/milestone/state_reason/关闭执行者/timeline 事件未取；#11 updated_at 晚于 created_at 约 5.5 小时且评论为 0，更新来源仍无法从公开面辨识（沿 R1 登记）。
2. 依据出处两件（`.collab/reports/*` 与 commit `f44b9e13`）位于 A 仓，本席无 A 仓读权，未核验其内容真实性；方向定谳仅依赖 #11 正文内嵌证据，不依赖出处件。
3. 本轮未重查 git HEAD/origin 状态（沿用 R1 读数），本地处置痕迹入链状态未复核。

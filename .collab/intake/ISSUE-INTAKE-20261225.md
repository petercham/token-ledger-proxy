# ISSUE-INTAKE-20261225 — A 侧 GitHub 工单查收报告（只读）

- 查收席：issue-intake-20261225（工程师席·只读查收席）
- 查收时刻（UTC）：2026-12-24T21:00:50Z（本机 `date -u` 现读）
- 仓库：`C:\Work\Projects\token-ledger-proxy`，HEAD `e8f6e5b9bdc9ee8b2a6f187673263682cb1f22dd`（2026-12-25 04:41:38 +0800）
- 纪律：全程只读——零写 GitHub、零改代码、零重启、零进程操作、零 commit。唯一落盘件＝本报告。全部读数独立现读，未转述任何旧回执。

## §一 远程 / 认证 / 读取路径与时间戳（读数真实性声明）

| 项 | 现读结果 |
|---|---|
| origin | `git remote -v` → fetch/push 均为 `https://github.com/petercham/token-ledger-proxy.git` |
| gh CLI | 不可用：`gh: command not found`（exit 127） |
| 远程可达性 | `git ls-remote --heads origin` 成功，`refs/heads/main` = `025f4ce6ceb0293f19fde7de623ac5915c54a403`（注意：本地 HEAD `e8f6e5b` 领先 origin/main，本地有未推送提交） |
| issue 读取路径 | **未鉴权公开 REST API**：`curl https://api.github.com/repos/petercham/token-ledger-proxy/issues?state=all&per_page=100`（经环境 `HTTP(S)_PROXY`），响应头 `X-RateLimit-Limit: 60 / Remaining: 57`。未索取、未使用任何明文 token/key；无可用凭据时按任务口径改用公开面。 |
| 评论读取 | 同路径逐件 `GET /issues/{n}/comments?per_page=100`（#1–#11 共 11 次），均 200，落 `.scratch/issue-intake-20261225/` 只读缓存（不入链） |
| 鉴权限制说明 | 读到的是**公开面**：issue 正文/评论/状态/作者/时间戳/标签/评论数齐全；未读到私有元数据（如 issue 的 assignee/milestone 内部字段未逐项核，state_reason 等未取）。仓内证据以 `git log --oneline --all --grep=...` 与 `.collab/` 目录现读核对。 |

## §二 issue 全量表（11 件，open 9 / closed 3——实为 open 8 / closed 3，含 #1/#2/#5 closed）

> 作者全部为 `petercham`（同一 GitHub 账号代 A/C/B 多窗投递，见各帖署名），故「A 侧来件」按标题/正文署名识别，不按作者区分。

| # | 标题（截断） | 状态 | 作者 | 创建 | 更新 | 评论数 | 标签 |
|---|---|---|---|---|---|---|---|
| 11 | C 侧工单：提交面 400 拒收的 validation 明细索取 | open | petercham | 2026-12-24T14:45:32Z | 2026-12-24T20:14:45Z | 0 | — |
| 10 | [MUSIC] Facade latent cache injection bypasses prompt conditioning in minimax_music_3 execution | open | petercham | 2026-12-22T11:55:58Z | 2026-12-24T00:42:05Z | 2 | — |
| 9 | [MUSIC] Facade latent cache injection bypasses prompt conditioning in minimax_music_3 execution（与 #10 同题） | open | petercham | 2026-12-22T11:54:53Z | 2026-12-22T12:20:55Z | 1 | — |
| 8 | [EXT][A网关→C引擎/池] 执行窗内败对 F-11R/F-16 console日志册补装进度问询 ＋ outputs登记面追复（#7随行一问） | open | petercham | 2026-12-20T22:03:22Z | 2026-12-22T12:50:38Z | 3 | — |
| 7 | [EXT][A网关→C引擎/池] rev-era 全域产物可达性断链综合案（#3 续案） | open | petercham | 2026-12-20T10:09:45Z | 2026-12-20T14:40:53Z | 2 | — |
| 6 | [EXT][A网关→C引擎/池] 上传素材投递腿残余三诉求（核鲜收窄后） | open | petercham | 2026-12-19T14:21:10Z | 2026-12-20T11:58:21Z | 9 | — |
| 5 | [EXT][A网关→C引擎/池] 权重配供登记缺席三枚（registry_register 腿） | closed | petercham | 2026-12-19T14:17:31Z | 2026-12-20T02:26:37Z | 3 | — |
| 4 | [EXT][A网关→C引擎/B池] 快败 video 任务宿主败因文本随行性问询 | open | petercham | 2026-12-19T13:02:01Z | 2026-12-20T10:10:05Z | 9 | — |
| 3 | [EXT][A网关→C引擎/B池] 音频族产物采回腿结构性缺口（EXT-2026-12-19-CB-AUDIOARTIFACT） | open | petercham | 2026-12-19T12:42:31Z | 2026-12-20T10:10:04Z | 4 | — |
| 2 | C2→C 三格到料（ONBOARD 收讫 ACK＋M-F launch 供料＋BODYMAP 刀序挂起通报） | closed | petercham | 2026-12-14T14:54:01Z | 2026-12-19T12:42:23Z | 15 | cross-face |
| 1 | NAS 算力池网关对接配合项：:8080 新增 GET /gateway/status 统一状态面 | closed | petercham | 2026-11-23T11:51:42Z | 2026-12-20T02:29:42Z | 8 | — |

- 编号连续性：本仓最大编号即 **#11**；**#12–#14 在本仓不存在**。历史线索中「#14 RoundAbout B 侧来件」属另一仓 `HJH-AILab/RoundAbout`，本仓 `git log` 有投递状态行回注 commit `c44c8e9`（2026-12-23T02:19:49Z），不属于本仓 issue 面。
- #11 正文自述「已于 2026-12-24 外发至 issue #11」且 updated_at（20:14:45Z）晚于 created_at（14:45:32Z）约 5.5 小时，但**评论数 0**——更新来源未在公开面可辨（正文编辑或系统事件），如实登记。

## §三 A 侧来件逐件处置核对表

> 「已回 GitHub」判据＝公开 API 评论中存在对应署名回帖（comment id + 时间戳）；「只写本地件」＝`.collab/` 文件存在但 GitHub 评论面无对应帖。方向注：#11 系我方（C 侧）发出索取，非 A 侧来件；#1/#2 系 NAS/C2 来件，非 A 侧。

### #10 minimax_music_3 提示词条件化旁路（Critical，A 侧 compute-pool-gateway 报）
- 诉求一句话：A 侧实测 minimax_music_3 执行图被 6 节点「cache replay」替换、提示词被旁路，请求 C 侧归因注入器来源。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md`（9432B，2026-12-22 23:47 工作树文件，**未被 git 跟踪、从未入链**）；调查件 `.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`（21486B，同样未跟踪）；另 `.collab/evidence/MUSIC3-00016-质量归因-20261221.md`、`.collab/evidence/MUSIC3-00016-提示词缓存链核验-20261221.md`（未跟踪）。
- 是否已回 GitHub：**已回一次**——comment `7950629944`（2026-12-22T12:20:52Z，7591 字），正文开头与本地 outbox 件逐字一致（6 节点 B 腿正常架构定性、caption 空串根因），即本地件已投递但**入链缺席**。其后 A 侧已回帖 comment `8014894118`（2026-12-24T00:42:05Z，4555 字）：撤回「注入器」框架，请求 C 侧在 facade/D→B 交接链定位 caption 空串产生点并提供网关收到的图谱/交接日志，修复后经真实 MCP→B→C 路径双 prompt 复验。
- 当前态：**已回待确认（且有 A 侧新一轮待答请求）**——首轮回帖已发，A 侧纠正与新请求尚未见 C 侧回应；本地证据链多件未入链。

### #9 同题重复发
- 诉求一句话：与 #10 完全同题，相隔一分钟重复开单。
- 我方本地件：无独立件（处置并入 #10 的 outbox 件与调查件）。
- 是否已回 GitHub：**已回**——comment `7950631555`（2026-12-22T12:20:55Z，241 字）：指明重复件、完整回帖在 #10，请求移步跟踪并关闭。
- 当前态：**重复件·已指引未关单**（仍 open，关闭动作无证据）。

### #8 F-11R/F-16 console 日志册补装进度问询 ＋ outputs 登记面追复
- 诉求一句话：问 console 日志册补装进度＋两枚作业配对行终态读数；追复 history 完成态 `outputs` 无产物登记是否为已知行为。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261221-ISSUE8-PAIRLINE-OUTPUTS-v1.md`（commit `310764b`，2026-12-21，已跟踪入链）；`.collab/outbox/EXT-REPLY-20261222-ISSUE8-F16-FOURITEMS-v1.md`（commit `a11a89b`，已跟踪）；QA 验收签 `.collab/audits/QA验收签-ISSUE8回帖件-20261221.md`（commit `9c655ca`）。
- 是否已回 GitHub：**已回两次**——comment `7898611208`（2026-12-21T01:26:18Z，4547 字）与本地 `310764b` 件标题/正文一致；comment `7951540174`（2026-12-22T12:50:38Z，4825 字）与 commit `a11a89b` 消息所载 comment id 恒等。中间 A 侧帖 `7899345857`（12-21）为对拍回执。
- 当前态：**已回待确认**——末帖为 C 侧 12-22 四项索取回执，A 侧之后无新帖；单仍 open。任务线索中「曾称未发 GitHub」与现读不符：现读证实两帖均已发出且入链留痕。

### #7 rev-era 全域产物可达性断链综合案
- 诉求一句话：三族完成态五格采回零幸存，候 C 侧 console 直证五问闭集。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261220-ISSUE7-REACHABILITY-v1.md`（commit `a6bd049`，已跟踪）。
- 是否已回 GitHub：**已回**——comment `7886105741`（2026-12-20T11:46:11Z，3181 字）；A 侧末帖 `7888638553`（14:40:53Z）已自认根因为 A 侧双前缀拼路回归、复投自证通过，并随行一问（即 #8 第二问）。
- 当前态：**已回·A 侧自闭环**（根因在 A 侧、已修；单仍 open，无关闭证据）。

### #6 上传素材投递腿残余三诉求
- 诉求一句话：413 体量闸限额值、multipart 正样例形制、references 槽供给时序三问。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261220-UPLOADR3-DEFUSION-v1.md`；inbox 镜像 commit `e643077`；装载预告帖镜像 commit `482810f`。
- 是否已回 GitHub：**已回**——comment `7878986912`（2026-12-20T02:26:35Z，2134 字，逐答三诉求＋误诊勘正）；后续 C 侧帖 `7884608327`（v0→v1 知会）、`7885827727`（装载预告）、`7886262272`（装载完成通告，11:57:48Z 末帖）。
- 当前态：**已回待确认**——末帖为 C 侧装载通告，A 侧未见回帖；413 限额面值等三诉求的最终 A 侧受领确认无证据。

### #5 权重配供登记缺席三枚
- 诉求一句话：三枚权重 403 `not_in_registry`，请求登记或明示永不供。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261219-REGISTRY3-ACK-v1.md`（commit `4e1096d`）。
- 是否已回 GitHub：**已回并闭环**——comment `7868721503`（12-19）、A 侧复打五格回执 `7877161193`（12-20）、C 侧收口确认 `7878987183`（12-20T02:26:36Z）；issue 状态 **closed**。
- 当前态：**已处置已回已关闭**。

### #4 快败 video 任务宿主败因文本随行性问询
- 诉求一句话：五枚 video 任务终态 failed 且败因文本为空，问 console error 行有无 exception_message 本体。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261219-DITFASTFAIL-ACK-v1.md`；`.collab/outbox/EXT-REPLY-20261220-V1V4G2-DEFINITIVE-v1.md`；commit `7a9687e`、`4372e3e`（勘正两帖入链）。
- 是否已回 GitHub：**已回多轮**——C 侧帖 `7868798979`、`7878986641`（代射四发＋G2 定谳）、`7879913639`（端口勘正）、`7884763120`（随行更正，12-20T10:10:05Z 末帖）。
- 当前态：**已回待确认**——末帖为 C 侧勘正，A 侧无后续回帖；单仍 open。

### #3 音频族产物采回腿结构性缺口
- 诉求一句话：mp3 未入 /comfy/view 可服务域致 A 侧采回永断，六问候裁＋四候选修复腿供裁。
- 我方本地件：`.collab/outbox/EXT-REPLY-20261219-AUDIOARTIFACT-4Q-v1.md`（commit `08da1e9`）；inbox 工单镜像 commit `0da173e`。
- 是否已回 GitHub：**已回**——comment `7868798709`（2026-12-19T14:28:28Z，2295 字，Q1/Q2/Q3/Q6 逐答＋Q5 门面 status 透传缺陷认领）。A 侧末帖 `7884762859`（12-20T10:10:04Z）补充跨族观察（image/video/audio 三族五格采回零幸存）。
- 当前态：**已回待确认**——A 侧补充观察之后 C 侧无回应；Q5 认领的修复有本地施工证据（`ed2ec80` TK-OPS-VIEWSTAT 完结入链），但 GitHub 线程内未见 C 侧回帖宣告该修复。

### #11 提交面 400 拒收 validation 明细索取（我方发出，非 A 侧来件）
- 诉求一句话：我方（C 侧）向 A 侧索取提交面原始响应体与 validation 日志，解除段二冻结。
- 我方本地件：**仓内无对应 outbox 件**；正文自称依据 `.collab/reports/validation-detail-capture-site-2026-12-24.md` 与 `.collab/reports/e2m-submit400-attribution-2026-12-24.md`，现读 grep 全仓 `.collab/` **零命中**，`.collab/reports/` 目录无此两件（缺席，如实登记）。
- 是否已回 GitHub：不适用（我方发出）。评论数 0，A 侧无任何回应证据。
- 当前态：**已发未回**——等待 A 侧回帖。

### #1 / #2（非 A 侧，附带核对）
- #1（NAS 网关配合项）：C 侧已回 8 帖、实装 commit `e8fa875`，末帖 `7879026441` 两诉求判闭，**closed**。
- #2（C2→C 三格）：C 侧已回 15 帖往来，末帖 `7867229692` 收口确认，**closed**。

## §四 未回清单与建议处置顺序（只呈建议，不动手）

未回 / 待答清单（按优先级建议）：

1. **#10** — A 侧 12-24 帖 `8014894118` 的请求待答：定位 caption 空串产生点、提供网关收到的图谱/交接日志、双 prompt 复验。**优先级最高**（Critical 单、A 侧已纠正框架并明确请求）。
2. **#11** — 我方索取已发 0 回复（发出约 6.5 小时）；建议先核实正文自称出处两份报告在何仓何处（本仓缺席），再决定是否催办。**待 A 侧回帖，非我方待答。**
3. **#9** — 重复件已指引关闭但仍 open；建议随 #10 答复一并请 A 侧关闭（或由有权限席位关闭）。
4. **#3** — A 侧 12-20 补充观察（跨族五格采回零幸存）未获 C 侧回应；且 Q5 认领修复（`ed2ec80`）未在线程内宣告。建议补一帖对齐。
5. **#6** — C 侧装载通告（`7886262272`）后 A 侧无受领帖；413 限额面值的最终确认状态不清，建议核对后决定是否收口。
6. **#8 / #4 / #7** — 均已回完、末帖为 C 侧或 A 侧自闭环，单仍 open；建议主理人逐单裁定是否关闭（关闭动作属写操作，本轮未做）。

## §五 读数缺口（如实写）

1. **鉴权限制**：gh 不可用且无可用 GitHub 凭据，全部读数取自未鉴权公开 REST API（限额 60 次/时，读取时余 57）。公开面未覆盖：issue 的 assignee/milestone/state_reason 等内部字段未核；#11 updated_at 晚于 created_at 但评论为 0 的更新来源无法从公开面辨识。
2. **评论正文**：已逐件拉取评论并核对开头/关键段（#8/#9/#10 全文要点已读），但未逐字全文复核全部 59 条评论（#2 有 15 条、#4/#6 有 9 条）；「已回」判据以 comment id/时间戳/署名/正文首段对位本地件为准。
3. **本地件跟踪态缺口（重要）**：#9/#10 的回帖件与调查件（`.collab/outbox/EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md`、`.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md` 等）**工作树存在但未被 git 跟踪、从未入链**，与 #8 两件（已入链 `310764b`/`a11a89b`）形成对照——GitHub 已发 ≠ 本地已入链。
4. **本地 HEAD 领先 origin/main**（`e8f6e5b` vs `025f4ce`）：部分本地处置痕迹可能尚未推送，远程仓面与本地仓面存在时差；本报告以本地 HEAD 为准。
5. **#11 出处件缺席**：正文引用的两份 `.collab/reports/` 报告在本仓 grep 零命中，可能在 A 仓或未落盘，无法核验。
6. **作者单一**：11 件全部作者 `petercham`，A/C/B 侧身份仅能靠帖内署名区分；若有同账号代投的未署名帖，无法从作者字段判别。

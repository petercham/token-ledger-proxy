# ISSUE12-WORKFLOW-ATTACHMENT-INVEST-20261229 · A 侧 issues 是否随帖附带工作流（只读调查）

- 调查席：issue-workflow-attachment-invest（只读调查席 / software-team-engineer）
- 调查时点：2026-12-29（本机现读；API 响应头 Date 与 X-RateLimit 现读见 §三）
- 工作仓：`C:\Work\Projects\token-ledger-proxy`；origin `https://github.com/petercham/token-ledger-proxy.git`
- 纪律与写面：全程只读。零写 GitHub（禁评论/回帖/关单）、零改任何代码与配置、零重启/杀进程、零提交请求、零 git 写操作。唯一允许写入的文件＝本报告。GitHub author 全仓同一账号 `petercham`，A/C 身份靠帖内署名区分。
- 证据性质：所有结论独立现读。本地查收件仅作落点对照，须再以 GitHub API 现读复核——本报告的判定以 API 现读全文为准，本地件转录不作证据。

## 一、结论先行

**A 侧没有在任何一枚受查 issue（#12 / #11 / #10 / #8 / #3 / #6）的正文或评论里随帖附带工作流**——六枚 issue 的 body 与全部 25 条评论中：**附件文件零命中、完整可提交的工作流 JSON 内嵌零命中、外链工作流文件零命中**。A 侧出现的只是「提及」形态：以文件名＋sha256、节点 id 列表、图谱指纹（sha256＋字节数）或截断示意 JSON 的形式引用工作流，而非把工作流本身带进帖里。

最接近「附带」的例外为 **#10 正文**：内嵌两段 JSON 摘录（期望结构与实测结构），但两段均以 `...` 截断、含注释与伪语法、非合法 JSON，仅为结构示意骨架，不是可提交的模板图（详见 §二 #10 行）。**#12**（本问主目）连示意 JSON 都没有：A 侧 comment `8175316840` §2.1 只给图谱指纹与 entry_params 四键参数、槽位取值摘要，完整图谱仅以 A 仓提交哈希指针引用。

## 二、判据与逐 issue 取证

### 判据（钉死）

每处逐项核查四类「带工作流」形制：

1. **附件文件**：GitHub `user-attachments` / `uploads.github` 链接、`.json`/`.zip` 文件名、Markdown/HTML 图片嵌入；
2. **内嵌工作流 JSON 代码块**：节点 `class_type` / `inputs` / 数字键节点字典等工作流结构特征，且为完整可提交图（非截断示意）；
3. **外链文件**：指向工作流文件的 URL（`raw.githubusercontent`、GitHub blob `.json`、任意 `.json`/`.zip` 外链）；
4. **明确文字提及「附工作流/模板/图」但无实际载荷**：区分「提及」与「附带」。

### 取证表

| issue | A 侧发帖落点（署名 A / 创单） | ①附件 | ②内嵌工作流 JSON | ③外链文件 | ④仅提及 | 判定 |
|---|---|---|---|---|---|---|
| **#12** | body 2026-12-28T13:44:42Z（创单）；comment `8175316840` 2026-12-29T05:20:43Z（A 侧回帖 v2） | 零命中 | 零命中（完整图谱）；唯一 ```json 块为 entry_params 四键请求参数，非工作流 | 零命中 | 有：§2.1「当次实际投送的工作流图谱证据」标题下仅给 `graph_sha256`＋`graph_bytes=1957`＋「内层 14 节点」＋槽位摘要，指向 A 仓提交 `3ccab726` §三／取证件 `ced9ee88` | **无附带** |
| **#11** | body 2026-12-24T14:45:32Z（A→C 索取，ERRATA-11 定谳） | 零命中 | 零命中（完整图谱）；请求体写占位符 `{"prompt": <11 节点 API 形图谱>}`，`class_type` 仅出现在所索字段清单中 | 零命中 | 有：节点 id 列表 `14, 18, 40, 44, 49, 50, 51, 52, 64, 68, 74`＋三节点字段值；「完整图谱原文」仅指 A 侧 `.scratch/.../history_A_646303e1c75b4b4fb0e1ce74aff1ad89.json`（sha256 `ea66a637…`），未入帖 | **无附带** |
| **#10** | body 2026-12-22T11:55:58Z（创单）；comment `8014894118` 2026-12-24T00:42:05Z（A 侧回帖） | 零命中 | **有两段截断示意**（非完整图）：body L79–86「Expected Workflow Structure」与 L92–101「Actual Execution Structure Observed at Runtime」——两段均含 `...` 省略、注释与伪语法（`positive:[13]`、`VAEDecodeAudio(samples←[9002,0])`），非合法 JSON；模板仅以文件名＋sha256 引用（`t2m_minimax_music3.json`，`sha256=30d199b0…cb32089`） | 零命中 | 有：body 称模板「11 total nodes」；`8014894118` 仅复述模板文件名与 11 节点计数 | **无完整附带；仅截断示意** |
| **#8** | body 2026-12-21（A 两问合帖）；comment `7899345857`（A 侧对拍回执） | 零命中 | 零命中（`class_type` 仅见于 C 侧帖的拒码名 `missing_class_type`） | 零命中 | 无工作流提及（「附带一问」为协调用语，非附带文件） | **无附带** |
| **#3** | body 2026-12-19T12:42:31Z（创单）；comment `7867262287`、`7867300844`、`7884762859`（A 侧） | 零命中 | 零命中 | 零命中 | 有：「工作流」仅为域内散文（workflow output 树、SaveAudioAdvanced 节点约定），证据一律以 A 仓 `findings.md`／commit 指针引用 | **无附带** |
| **#6** | body 2026-12-19T14:21:10Z（创单）；A 侧评论 `7878859386`、`7879121246`、`7879913309`、`7884763317` | 零命中 | 零命中（`7884608327` 的 ```json 块为 `/gateway/status` 统一状态面 schema 样例，非工作流） | 零命中 | 无工作流提及（「附带一句」为协调用语） | **无附带** |

**全局硬断言复核**：对六枚 issue 的 body＋全部 25 条评论全文检索 `user-attachments`、`uploads.github`、`raw.githubusercontent`、`![`、`<img`、任意 `https?://…\.(json|zip)` 外链、GitHub blob `.json`——**零命中**。全部评论中仅有的 http URL 为内网 `192.168.31.148:8080` 探针地址（#12 `8175316840` §2.4、#6 两帖）与指向本仓 issue #7 的链接（#3 `7884762859`），无一指向工作流文件。

### 本地查收件是否已记录「随帖附带与否」

- `.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`：逐字转录了 comment `8175316840` 全文（含 §2.1 图谱指纹与 entry_params），但**未作「是否附带工作流」的判定**——仅记录 A 侧以指纹＋参数＋槽位摘要举证。
- `.collab/inbox/ISSUE-INTAKE-20261225.md`、`-R2.md`、`-ERRATA-11.md`：仅记录诉求、回帖对账与发件方向，**未核查任何 issue 是否附带工作流载荷**。
- `.collab/decisions/ISSUE12-DECISION-20261228.md`：grep「附带／附件」零命中，判词以码面＋运行态为据，未涉及 A 侧附带形态。

即：**本地件均未预判本问题，本报告的 API 现读为唯一判定依据。**

## 三、API 读数方法与可得性声明

- 读取路径：**未鉴权公开 REST API**，`curl`/`python urllib` 发只读 GET，无 `gh` CLI（本机 `gh: command not found`），未索取/使用任何明文 token。端点：`GET /repos/petercham/token-ledger-proxy/issues/{12,11,10,8,3,6}` 与 `GET .../issues/{n}/comments?per_page=100`，全部 HTTP 200。
- 读数：#12 body 6000 字符＋2 条评论；#11 body 2933＋1 条；#10 body 17589＋3 条；#8 body 793＋4 条；#3 body 8370＋5 条；#6 body 1239＋10 条。合计 6 枚 body、25 条评论全文均已现读并逐段核查（原始 JSON 缓存于 `.scratch/issue12-workflow-attach-invest-20261229/`，不入链）。
- 限流可得性：读取时 `X-RateLimit-Limit: 60`，逐发 `Remaining` 由 59 递减至 55，无 403/429；读到的是公开面——正文、评论全文、状态、时间戳齐全；未读到的私有元数据（assignee/milestone/timeline 事件）与本问无关，不影响判定。
- 身份区分：GitHub author 全为 `petercham`；A 侧发帖以帖内署名识别（#12 body「发起域＝A」、`8175316840`「发起域＝A（NAS 算力池网关侧）」；#11 ERRATA-11 六项证据定谳 A→C；其余以帖首署名「A 网关域」识别）。C 侧帖（`8155868469`、`8049463506`、`7950629944`、`8049464234`、`7898611208`、`7951540174`、`8049466454`、`7868798709`、`8049464961`、`7878986912` 等）未纳入「A 侧附带」判定面，但已全量扫描以防漏判。
- 判别口径说明：#10 两段 JSON 虽带 `class_type`/`inputs` 结构特征，但含 `...` 省略与伪语法、无法解析为合法 JSON、且标题自述「from our template, before any modification」（期望）与「embedded in output FLACs」（实测），属证据示意而非模板本体，故判「截断示意」而非「附带完整工作流」；#11/#12 的 `class_type`/`"prompt"` 命中经逐行复核均为字段清单/占位符/请求参数，非节点字典。

## 四、与 #12 回执的关系

### 4.1 A 侧两次活体读数是否引用了随帖工作流或任务 ID

- **引用了任务 ID，未引用（也未附带）工作流。** comment `8175316840` §1.2 复验 R2 给出驱动钟 `2026-12-28T17:30:23Z`、task_id `t-c49bf0baca3b5f03`；§1.3 本发实弹给出驱动钟 `2026-12-29T05:10:09Z`、task_id `t-59bf5363bfa5a8dc`；两次均附 CONSUME-LEG stage 链（place 准入 ok → `prompt_return http_status=403`）与回包原文 `{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`。
- 工作流侧仅以**指纹＋参数＋槽位摘要**举证（§2.1：`graph_sha256=5fe72dda…ce77`、`graph_bytes=1957`、内层 14 节点、entry_params 四键 JSON、`474.inputs.prompt` 等槽位取值），并以判定件 v2 `96c69535` 判词「图谱正确、403 非图谱所致」收口——即 A 侧自证的正是「403 与图谱无关」，其举证链本身不依赖向 C 侧交付完整工作流。

### 4.2 我方回执 v2/v3 拟发段是否需要引用该工作流

**不需要。** 现读 `.collab/outbox/ISSUE12-REPLY-20261229-v2.md`、`-v3.md`、`-v3-FOR-POST.md`：三件均仅引用 comment `8175316840` 与两枚 task_id（`t-c49bf0baca3b5f03`、`t-59bf5363bfa5a8dc`），grep「工作流／图谱／class_type／graph_sha」**零命中**。回执真因链证据全部出自我方一手面：`split_gateway.py` `_registry_gate`/`_weights_gate`/`_registry_weight_face` 拒码分流、`registry_face.py` `declared_paths`/`registry_load` 装载链、`plugin_declaration.json:165–183` 申报段现读，以及 8080 运行态装载/日志读数（详见 `.collab/decisions/ISSUE12-DECISION-20261228.md` 与 403 查收件 §五）。

**结论**：A 侧未随帖附带工作流**不构成回执证据缺口**——A 侧的 403 反驳证据是其运行态日志与 task_id（帖内已载），我方回执的反证链是本仓码面与运行态实证，二者均不依赖 A 侧工作流本体。若后续需以完整图谱复现，应向 A 侧索取其在册留存行（`3ccab726` §三／`ced9ee88` 取证件所指），而非指望 issue 线程内已有载荷。

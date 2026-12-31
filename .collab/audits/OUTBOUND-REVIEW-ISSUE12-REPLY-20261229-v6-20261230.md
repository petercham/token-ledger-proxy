# 外发交接件规范审查 · ISSUE12-REPLY-20261229-v6 双审报告（OUTBOUND-REVIEW）

- 审查席：QA 席（issue12-reply-v6-qa，串行单席）
- 审查日期：2026-12-30（现读核证）
- 审查性质：独立双审（fact_review + commitment_review）＋ diff 完整性现算 ＋ 外发交接件规范 14 条逐条判定（常设清单 `.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 第二节）。只读：零改被审件/生产代码/配置/申报面/测试件，零进程操作，零 HTTP 提交，零 git 写，零 GitHub 写，零投递。唯一落盘件＝本报告。
- 工作仓：`C:/Work/Projects/token-ledger-proxy`，HEAD 现读 `9f562992db280af9b331d96dcdfc6cc6710657e2`，与派单给定一致。

## ① 被审件钉死

| 件 | 路径 | 行数 | 字节 | sha256 | 本席现算 |
|---|---|---|---|---|---|
| 被审件 v6 全件 | `.collab/outbox/ISSUE12-REPLY-20261229-v6.md` | 98 | 16,581 | `a40e95f279aceef3f173db5f2dc9afb581479a9de66c322064d86dc5a990c070` | 一致 ✓ |
| 被审件 v6 拟发段 | 同上 L18–L98（`^---$` 分界后，含 `# 拟发正文` 标题行） | 81 | 13,411 | `5d3695413ebbb1093886532d91643e9006f2028224258f864f9759b7f92fd053` | 一致 ✓ |
| 对照基座 v5-FOR-POST | `.collab/outbox/ISSUE12-REPLY-20261229-v5-FOR-POST.md` | 55 | 7,841 | `74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077` | 一致 ✓（施工前后不变，见下） |
| 起草回流件 | `.collab/returns/engineer/回流件-ISSUE12-REPLY-v6起草.md` | 48 | 5,878 | `2135e2d0a774c58f0cf45062e09b9d4734f795cba2ab98dbbfdf29a0263a932a` | 一致 ✓ |
| 对策件 | `.collab/architect/对策分析-A侧新回复N1N2N3-20261230.md` | 193 | 25,391 | `ea1358e3234ffa01140fa72a6ca4ffe215dbb7963383d1d53d2f3299a276e948` | 一致 ✓（§⑥ E 全读） |
| 复核件 | `.collab/architect/复核-对策分析与取证-N1N2N3-20261230.md` | 191 | 38,161 | `af34e826706718da6afebb6baaff48a4a6a857285902f59b18566aae8a539c56` | 一致 ✓（M-1/M-2/M-3、§④、§⑤ 全读） |
| 取证证据件 | `.collab/evidence/FAILED-TERMINAL-RUNTIME-FORENSICS-20261230.md` | 133 | 20,167 | `a3ac26a3cbd47fb11a8c6997b1f726e9649561420fc3b221607b4963a007443c` | 一致 ✓ |
| 查收报告 | `.collab/inbox/ISSUE-NEW-REPLIES-INTAKE-20261230.md` | 190 | 25,364 | `bdf3711c6d38056eab23f1546d21d3c1824dba93f51503af4c7602eb4d05cfb1` | 一致 ✓ |
| 外发规范常设清单 | `.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` | 111 | 14,821 | `0cd7e77d3c3e63c34bc8135f96f82e4fd45d6fcab2475e4b622207bc9bb2dd93` | 现算（派单未给值） |

- 施工前后核（append-only 佐证）：起草回流件载起草前与写后两次 `sha256sum`——v5-FOR-POST `74df11a0…` 前后一致；v5 源 `.collab/outbox/ISSUE12-REPLY-20261229-v5.md`（89 行 / 16,090 B）`4616ddc6…` 前后一致。本席现读 v5-FOR-POST sha 与派单/回流件三方一致，未见被改写痕迹。
- v6 元数据段（L1–L17）外发门字段现状：`fact_review` / `commitment_review` / `outbound_review_report` 标「待复审（v6 尚未过 QA 双审）」，`authorization` / `send_channel` 标「待回填」；状态头 L3「未发，审计通过前不得发帖」在位。拟发段不夹元数据，`^---$` 全件计数 1（L17）。

## ② diff 完整性现算

**方法**：本席独立 Python 现算（未采信起草回流件自报）。以 `^---$` 分界取 v6 第二段（L18–L98）作拟发段，与 v5-FOR-POST 全文逐行 `difflib.SequenceMatcher`（autojunk=False）对拍，另对保留段逐段比 sha256。结果：

- 拟发段钉死：81 行 / 13,411 B，sha256 `5d36954…f92fd053`（与派单一致）。
- **保留段逐字节相等**：
  - 前 35 行（标题＋订正段＋修复三件＋三问 ①②③ 答复）：`segl[:35] == v5l[:35]` 为真，两段 sha256 均为 `16c5e0d57a089e2c134fb3307754279cda26243f280281a6e5a7d93d8aceab09`。
  - 未完事项 1（mode 覆盖，v6 L58 / v5 L39）：逐行相等。
  - 落款行（v6 L98 / v5 L55）：逐行相等。
  - opcode 序列：`equal v5[1:36]` → `insert`（三问 ③ 补句 2 行）→ `equal v5[37:39]` → `replace` 未完事项 2 → `equal` 空行 → `replace` 索取节标题 → `equal` 空行 → `replace` 索取节旧 6 项正文 → `equal` 空行 → `replace` 用途行 → `equal v5[54:55]`。无保留段内任何 `−` 行，未润色、未改写。
- **改写段（3 处，均符合对策 §6.2 与复核 M-3）**：
  1. 三问 ③ 答复后补句（v6 L54）：「本发 200 受理已由 A 侧同形发证实（见 403 消除确认段），准入闸取全部申报实例并集的判定不变」——对策 §6.2「三问 ②（实例名映射）保留原答，补一句」落实（注：v6 落位在三问 ③ 段尾，系三问段序 ①②③ 中映射答复的后置补句，内容与对策要求同义，判定不扣）。
  2. 未完事项 2 拆两腿（v6 L59）：(a) `GET /comfy/admin/registry-status` HTTP 腿待持凭席位在白名单 IP 带真实 key 复打，承 v5 原文、维持「不宣称该接口已在线放行」；(b) 提交面 200 受理已由 A 侧活体自报（comment `8180758554` §1.1，归属 A 侧读数），并维持区分声明「只证明提交面准入闸（`_registry_gate`）已过，不等于 registry-status HTTP 腿已放行」。§四同形复验与 §四.1 消除判据转述承 v5 保留。
  3. 索取节改为残余索取三项（v6 L86–L96）：明示 ①④⑤ 已收（图谱 sha `5fe72dda…`、1957 字节恒等；403 与 200 发响应体原文；两发时刻＋任务 ID 齐全），不再索取；残余仅：端点口径确认（确认对应，非索取端点本身）、请求头 UA 与来源 IP（鉴权只报指纹/前后缀）、客户端版本/提交工具与重试次数。用处行收窄为「核对端到端受理口径与复打同形请求」。
- **新增段（5 处，顺序与依据）**：
  1. 403 消除确认（L61–L63）：采信 A 侧 comment `8180758554` §1.1 自报读数，归属 A 侧；我方只确认序关系与修复部署时点相容（8080 启动 16:05:09 +08:00 = 08:05:09Z，晚于两修复源 mtime；本发晚于启动约 1 小时 5 分钟）；判词射程止于准入事实。
  2. 端点口径澄清（L65–L68）：两条门面提交路、`submit: "/prompt"` 宣告字面与门面 `/comfy/prompt` 对应、403 码反证两发实落 `/comfy/prompt`、`base_url` 非 C 侧接口字段、`192.168.31.148` 本机 LAN 与 `sync_caller_ips` 的 `192.168.31.230` 他机不可混用。
  3. 贵方三问答复（L70–L76）：三问 ① 给值（订正 N2 §五 `status.messages` 前提——门面 `status` 无 `messages` 键；异常节点 461 / `HjhSaveImage`、前驱 454/9002/457 已完成、异常文本首行全文、V 段/3001 双面互证）；三问 ② 规则层给值（网关 `uuid4().hex` 与宿主原生 `/prompt` 独立生成、1:N、无派生、进程内映射终态释放、直连段宿主取 history 姿势、门面查宿主 id 恒 `unknown_prompt_id`）；三问 ③ 给值（C 侧 `_wait` 单帧 `[:200]`＋repr 与 `_named_close_stub` 最终 `[:200]` 为起源、A 侧再封顶、取全量走段宿主直连/账本 `error_head` ≤512、无须放宽）。
  4. 终态 failed 断点（L78–L80）：我方独立判定——排除准入/形状/权重/段宿主提交被拒/网关超时合成层，断点定到「段宿主执行窗内」；明示不复述贵方「断点层已定（C 执行面）」口径。
  5. filename_prefix 责任面（L82–L84）：461 `filename_prefix="image/Qwen_image_2.1"` 与 N1 §三/N3 §2.2 提交图谱逐键一致、C 侧分段派生逐键未改写、败因是文件名部分含 `.` 被宿主存盘校验拒绝；请 A 侧修正、C 侧不揽责、不改渲染面、不放宽封顶；「图谱正确」判词射程限准入面、不延及存盘参数合法性。
- 新增/改写段**无自加断言**：新增行零裸行号锚（`[:200]` 为封顶切片字面值，`:801/:901/:990` 属逐字节保留的 v5 未完事项 1 原行）；新增承重断言逐条回指输入件（见 §③）。承重断言仅采自对策件、复核件、取证证据件、查收报告与 A 侧帖内原文，无起草席自创读数。

## ③ fact_review

拟发段每条承重断言逐条对输入件核验（保留段为 v5 已审基座，本节重点核新增/改写段与回归抽核）：

| # | 断言（拟发段落点） | 证据锚点 | 判定 |
|---|---|---|---|
| F1 | 三问 ① 写给值：异常节点 `node_id="461"`、`node_type="HjhSaveImage"`，前驱 `454`/`9002`/`457` 已执行完成 | 取证 §4.1/§4.2：3001 原生帧 `execution_error` 帧 `executed=["454","9002","457"]`；账本行 2 同值 | PASS |
| F2 | 三问 ① 异常文本首行全文 `[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c \| Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)` | 取证 §3.1 行 1 `error_head`（163 字符）与 §4.2 3001 原生 `exception_message` 首行逐字一致；复核 §3.1/§3.2 独立复核全等 | PASS |
| F3 | 三问 ① 段归因 V 段/3001，账本臂 B `leg=["V", 3001]` 与 3001 原生 history 直连双面互证，`client_id="facade-bridge-V"` 亦互证 | 取证 §③ 行 1、§④.1 `[3]` 键；复核 §3.2 三面互证 | PASS |
| F4 | 三问 ① 前提订正：门面 `GET /comfy/history/{pid}` 的 `status` 只出 `status_str` 与 `completed`，无 `messages` 键；网关从不留存宿主消息帧 | 复核 §② 表 `history_entry` :362-379 成立（工作树） | PASS |
| F5 | 三问 ② 网关 `prompt_id`（`178aaa75e56f4a0285249aa143d7550d`）由受理层 `uuid4().hex` 生成（32 位 hex）；host 标识 `bf1e70a0-…` 由段宿主原生 `/prompt` 独立生成；1:N、无派生、进程内映射终态释放 | 复核 §② 表 `h_prompt:5251`、`_submit:2047`、`_seg_release:2222-2223`；取证 §① 两标识钉死 | PASS |
| F6 | 三问 ② `GET /comfy/history/{host prompt_id}` 恒回 `{"unknown_prompt_id": …}`；门面 history 只查网关受理层键 | 复核 §② 表 `h_history:5310-5327` 键空间隔离成立；查收报告 §3.2 N2 §1.2 实测 `unknown_prompt_id` 回包 | PASS |
| F7 | 三问 ③ 封顶起源在 C 侧：`_wait` 单帧 `[:200]`＋repr、`_named_close_stub` 最终 `[:200]`；A 侧三处 `[:200]` 为读入再封顶；`final.last_error` 与 C `close.error` 逐字同值 | 复核 §② 表 `_wait:2185/2187`、`_named_close_stub:405-407` 成立，§3.2 重构逐字全等；查收报告 §4.2 三段静态链 | PASS |
| F8 | 三问 ③ 取全量走段宿主直连原生面或 task-errors 账本（`error_head` ≤512，含段归因）；放宽出包封顶不恢复已失帧 | 复核 §4.2/§4.3 裁定；取证 §1.1 `_TASK_ERROR_HEAD_MAX=512` | PASS |
| F9 | filename_prefix 责任面：461 `filename_prefix="image/Qwen_image_2.1"` 与 N1 §三/N3 §2.2 提交图谱全文逐键一致（含 `format="png"` 与其余键值） | 复核 §4.1：N1/N3 fenced JSON raw sha `5fe72dda…`、1957 B；461 `inputs` 与 3001 原生图谱逐键相同 | PASS |
| F10 | filename_prefix 责任面：C 侧分段派生逐键未改写；败因是文件名部分含 `.` 被宿主存盘校验拒绝；请 A 侧修正、C 侧不揽责 | 复核 §4.2 裁定（`apply_b` 只白名单深拷贝＋注入 `9002`＋rewire，不触 `inputs` 值）；取证 §⑥ 断点性质 `io_nodes.py:1653` | PASS |
| F11 | filename_prefix 责任面：「图谱正确」判词射程限准入面（403 非图谱所致），不延及执行参数合法性、不构成对 461 存盘参数背书 | 复核 §4.3 回帖口径原文 | PASS |
| F12 | 403 消除确认：2026-12-29T09:10:51Z 同形发 1，`prompt_return http_status=200`、`prompt_id 178aaa75…`、task `t-0f3aade1e5e678b2`；归属 A 侧；8080 启动 16:05:09 +08:00 晚于两修复源 mtime、本发晚于启动约 1 小时 5 分钟 | 查收报告 §3.2 N2 §1.1 原文；取证 §② 8080 08:05:09Z；v5 已审 mtime 锚承接 | PASS |
| F13 | 未完事项 2(b)：200 受理只证明提交面准入闸已过，**不等于** `GET /comfy/admin/registry-status` HTTP 腿已放行 | 对策 §6.1 区分声明；复核 §5.1「未见任何证据表明 registry-status HTTP 腿已放行」 | PASS |
| F14 | 未完事项 2(a)：registry-status 须过内核 key 闸＋`NASGateway/` UA ∧ IP ∈ `sync_caller_ips`（仅 `192.168.31.230`），无合法免 key 测试路径，待持凭席位复打 | v5 已审段承接；复核 §② `sync_caller_ips` 锚 | PASS |
| F15 | 端点口径澄清：门面提交路仅 `POST /comfy/prompt` 与 `POST /comfy/generate`；`/prompt` 为段宿主原生路径与 `/comfy/ports` 宣告字面；403 `registry_path_unset` 只由 `/comfy/prompt` 准入闸链产出 | 复核 §② 表路由锚与 `_registry_403_body` 调用点闭集结论 | PASS |
| F16 | 端点口径澄清：`base_url` 非 C 侧接口字段；`192.168.31.148` 本机 LAN 与 `sync_caller_ips` 的 `192.168.31.230` 他机无包含关系 | 复核 §② `h_ports` 锚注（`base_url` 仅 `collector_proxy.py:16` 注释字面、非接口字段）；查收报告载 `192.168.31.148` | PASS |
| F17 | 索取节已收登记：① 请求体全文（图谱 sha256 `5fe72dda33cbf2f9cfc4a41b08020958a93c81ec1dfe7c011c68dbe06454ce77`、1957 字节恒等）；④ 状态码＋响应体（403 与 200 发均有原文）；⑤ 时刻＋任务 ID 两发齐全 | 查收报告 §3.2 N1 图谱独立复算 1957 B / sha 恒等、§3.5 总账 | PASS |
| F18 | 索取节残余三项（端点口径确认/请求头/客户端版本·工具与重试次数），不重复索取已到手的 ①④⑤ | 对策 §6.2；复核 §5.1 | PASS |
| F19 | 终态 failed 断点：只定到「段宿主执行窗内」，排除准入/形状/权重/提交被拒/超时层；不复述贵方「断点层已定（C 执行面）」 | 对策 §5.1 排除层；复核 §5.1/§5.3 射程；取证 §4.2 时序 `execution_start → execution_cached（nodes: []）→ execution_error` | PASS |
| F20 | 保留段回归：订正段真因链、修复三件、43/51 枚读数、mode 覆盖、HTTP 腿限定语 | 逐字节相等已证（§②），未回退 v5 已 PASS 项 | PASS |

重点抽查结论（派单 6 点）：
1. 三问 ① 写给值，未误写门面 `messages` 字段（F1–F4）：PASS。
2. filename_prefix 责任面写 A 侧图谱参数、C 侧不揽责、判词射程限准入面（F9–F11）：PASS。
3. 未把 A 侧 200 受理误写成 registry-status HTTP 腿已放行（F13、未完事项 2(a)）：PASS。
4. 裸行号锚只用复核勘正后值：新增/改写段零裸行号锚（仅 `[:200]` 切片字面与保留的 `:801/:901/:990`）；未新引工作树行号冒充 HEAD 事实（见观察项 O-1 关于保留段 v5 旧锚的登记）：PASS。
5. 未复述 A 侧「断点层已定」为我方结论（F19）：PASS。
6. 索取节不再索取已到手的 ①④⑤（F17–F18）：PASS。

**fact_review 判词：PASS@issue12-reply-v6-qa**（20 条承重断言全命中，零必改）

## ④ commitment_review

| # | 承诺面核查 | 判定 |
|---|---|---|
| C-I | 无未证承诺：拟发段无「即时给值 / 放宽封顶 / 代码改动 / 投递效力认定 / A 侧已承诺提供」类断言；三问 ① 以取证已到手的值给答，非受领姿势承诺 | PASS |
| C-II | 索取措辞为请求形：「请确认…」「请贵方修正…」、残余三项均为请示；无命令式/担保式表述；鉴权只报指纹/前后缀、严禁明文 key | PASS |
| C-III | 未把取证姿势写成已完成的 HTTP 复打：registry-status HTTP 腿明确「待持凭席位…复打」「不宣称已在线放行」；进程内 mock 与进程内现读均如实标注「零网络」「未取得生产进程控制台日志摘录」 | PASS |
| C-IV | 外发门字段如实标待复审/待回填：`fact_review`/`commitment_review`/`outbound_review_report` 待复审、`authorization`/`send_channel` 待回填、`claims` 待双审后回填（注明承 v5 C1–C13 与新增承重断言清单） | PASS |
| C-V | 状态头「未发」在位（L3），「审计通过前不得发帖」 | PASS |

**commitment_review 判词：PASS@issue12-reply-v6-qa**（零必改）

## ⑤ 14 条外发规范逐条判定

| # | 清单项 | 判定 | 依据 |
|---|---|---|---|
| A1 | 状态头「未发」在位 | PASS | v6 L3「未发，审计通过前不得发帖」 |
| A2 | 拟发段与元数据段分界 | PASS | `^---$` 全件计数 1（L17），L18 `# 拟发正文`；拟发段 81 行 / 13,411 B sha `5d36954…` 独立复算 |
| A3 | 收件人单一、目标可达 | PASS | L4 单一目标 GitHub issue #12；载 A 侧末帖 N3 `8181102472`（2026-12-29T09:34:41Z）及 N2/N1 comment id 与时点 |
| A4 | append-only、旧版保留 | PASS | v6 新件；v5-FOR-POST `74df11a0…` 与 v5 源 `4616ddc6…` 起草前后两次 sha256sum 一致（回流件载），本席现读一致 |
| B1 | 零明文凭据 | PASS | 拟发段全文扫描：`gh[pousr]_` / `github_pat_` / `Authorization: Bearer` / `key\|token\|password\|secret = <值>` 零命中；32 位 hex `prompt_id` 与 64 位图谱 sha 均为业务标识，经查收报告/取证锚佐证 |
| B2 | 零占位词、零未替换 `〔…〕` | PASS | 拟发段按占位词闭集（`待定`/`暂定`/`待补`/`TBD`/`TODO`/`待确认`/`placeholder`/`〔`）全词字面扫描零命中；`待复审`/`待回填` 仅在元数据段、不入拟发段 |
| B3 | 不可考项未充外部确认 | PASS | registry-status HTTP 腿、生产进程控制台日志均具名「待复打」「未取得」；403 消除归属 A 侧自报、我方只确认序关系相容；不可考未写成已确认事实 |
| B4 | 承重断言证据锚点可复核 | PASS | §③ 20 条承重断言逐条回指对策件/复核件/取证件/查收报告/A 侧 comment id 并现读命中 |
| C1 | QA 内容审计 PASS 先行 | PASS | 本报告即 v6 双审落盘件，落盘时点早于任何投递；v5 基座经 v4 链 PASS 承接 |
| C2 | fact_review 与 commitment_review 双审独立 | PASS | 本报告 §③、§④ 分节独立判词；出具席 `issue12-reply-v6-qa` ≠ 起草席 `issue12-reply-v6-draft`；两判词均由审查席独立现算给出（沿 v4 报告同席分节先例） |
| C3 | 人类 authorization 记录在位 | 待回填 | v6 元数据 `authorization: 待回填`；常设授权（retro 勘误注 2026-12-29 `human:主理用户`）须由外发席回填引用后方能判 PASS |
| C4 | 外发门字段登记 | 待回填 | 字段形制已登记，但 `fact_review`/`commitment_review`/`outbound_review_report`/`authorization`/`send_channel` 均未回填；投递前按 §⑦ 回填 |
| D1 | 外发交接件规范审查报告落盘 | PASS | 本报告落 `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v6-20261230.md`，钉死被审件行数/字节/sha |
| D2 | 外发后回读 EXACT MATCH 并回流件登记 | 待回填 | 未发状态，预期待回填；外发席发帖后回读逐字比对并回流件登记 comment id、时点、字节数与 sha256 |

计数：**PASS 10 / FAIL 0 / 不适用 0 / 待回填 3（C3、C4、D2）**。待回填三项均为投递前/投递后工序，不构成内容缺陷；任一回填缺证不得发。

## ⑥ 必改项与观察项

- **必改项：0 项**（编号 B1… 无）。fact_review、commitment_review、diff 完整性与 14 条内容安全闸全部通过；改写/新增段符合对策 §6.2 与复核 M-3，未完事项 2 拆分、索取节残余三项、三问 ① 给值、filename_prefix 责任面均落实。
- **观察项**：
  - O-1：保留段逐字节承接 v5 时，v5 旧行号锚（如 `registry_face.py:57–66`、`split_gateway.py:832` 等）原样保留——系 append-only 保留要求所致、非 v6 新增；新增/改写段已按 M-1/M-2 纪律零新引工作树行号。v5 旧锚口径若日后入链固化行号后须另票滚更，本轮不阻塞。
  - O-2：C2 沿 v4 报告同席分节双判词先例判定 PASS；若主理人要求双审须两名不同审查人，则投递前另派第二审查人复核 §③ 或 §④ 一节即可闭合，本报告判词不受影响。

## ⑦ 外发席回填清单（五字段逐字）

| 字段 | 回填值 | 依据 |
|---|---|---|
| `fact_review` | `PASS@issue12-reply-v6-qa` | 本报告 §③ |
| `commitment_review` | `PASS@issue12-reply-v6-qa` | 本报告 §④ |
| `outbound_review_report` | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v6-20261230.md` | 本报告落点 |
| `authorization` | `human:主理用户`（常设授权，引用 retro 勘误注 2026-12-29 与本报告总判词 PASS） | 常设清单 2026-12-29 勘误注 |
| `send_channel` | `approved_send`（仅在 authorization 在位与本报告 14 条回填闭合后置位） | 常设清单 C3/C4 |

回填动作属外发席元数据段回填；拟发段字节须保持 `5d3695413ebbb1093886532d91643e9006f2028224258f864f9759b7f92fd053` 不变，投递前再核一次拟发段 sha256；只发拟发段（`^---$` 第二段）。

## ⑧ 总判词

**OUTBOUND-REVIEW v6: PASS**

- `fact_review: PASS@issue12-reply-v6-qa`
- `commitment_review: PASS@issue12-reply-v6-qa`
- 14 条：PASS 10 / FAIL 0 / 不适用 0 / 待回填 3（C3、C4、D2）。必改项 0 项，观察项 2 项。
- 放行条件：外发席按 §⑦ 回填五字段并复核拟发段 sha256 不变后，只发拟发段；发帖后执行 D2 回读 EXACT MATCH 并回流件登记。

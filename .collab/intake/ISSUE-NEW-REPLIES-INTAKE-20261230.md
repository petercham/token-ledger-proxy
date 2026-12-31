# ISSUE-NEW-REPLIES-INTAKE-20261230 · A 侧 issues 新回复只读查收报告

- 查收席：issue-new-intake-20261230（只读查收席 / software-team-engineer）
- 查收时点：2026-12-29T09:59:47Z（API 响应头 `Date: Tue, 29 Dec 2026 09:59:47 GMT` 首读；本机 +08:00 为 2026-12-30 17:59）
- 工作仓：`C:/Work/Projects/token-ledger-proxy`；`git remote -v` 现读 origin＝`https://github.com/petercham/token-ledger-proxy.git`（fetch/push 一致，与任务给定一致）；HEAD `9f562992db280af9b331d96dcdfc6cc6710657e2`（与上一轮基线同 HEAD）
- 纪律与写面：全程只读。零写 GitHub（禁评论/回帖/关单/建 issue）、零改任何代码与配置、零重启/杀进程、零提交任何请求至 8080/8787/1101/2001/3001、零 git 写操作。唯一允许写入的文件＝本报告。GitHub author 全仓同一账号 `petercham`，A/C 身份靠帖内署名区分。
- 读取路径：**未鉴权公开 REST API**，Python `urllib` 发只读 GET，无 `gh` CLI，未索取/使用任何明文 token。端点：`GET /rate_limit`、`GET /repos/petercham/token-ledger-proxy/issues?state=all&sort=updated&direction=desc&per_page=100`、12 枚 issue 逐枚 `GET /issues/{n}/comments?per_page=100`，全部 HTTP 200。原始响应缓存于 `.scratch/issue-new-intake-20261230/`（不入链）。

---

## ① 基线与核查范围

### 1.1 基线（上一轮查收件）

`.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`（查收时点 2026-12-29T05:43:51Z）已知最新：issue #12 comment `8175316840`（`2026-12-29T05:20:43Z`）。当时全仓 12 枚 issue、66 条评论（六枚受查 issue #12/#11/#10/#8/#3/#6 共 25 条评论）。

`.collab/evidence/ISSUE12-WORKFLOW-ATTACHMENT-INVEST-20261229.md` 判定：六枚 issue 的 body 与全部 25 条评论中附件文件零命中、完整可提交工作流 JSON 内嵌零命中、外链工作流文件零命中，仅提及形制（文件名＋sha256、节点 id 列表、图谱指纹＋字节数、截断示意 JSON）。

我方 #12 回执 v5 投递件 `.collab/outbox/ISSUE12-REPLY-20261229-v5-FOR-POST.md` 本席现读复核：55 行 / 7,841 B，sha256 `74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077`，与任务给定一致，**尚未投递**。

### 1.2 本轮核查范围与读数

| 项 | 读数 |
|---|---|
| issues 列表 | `GET /issues?state=all…per_page=100` HTTP 200，共 **12 枚**（与基线同数，**零新增 issue**）；`X-RateLimit-Limit: 60` |
| 限流余量 | 首读 `rate_limit` remaining **60**；issues 列表后 59；逐枚评论拉取后递减至 **51**（末次 `comments_4`）；全程无 403/429 |
| 评论全量 | 12 枚逐枚 `GET /issues/{n}/comments?per_page=100`，HTTP 200，合计 **69 条**（基线 66 条） |
| updated_at 对照 | 除 #12 外，其余 11 枚 updated_at 与基线表逐枚相同（#8 `2026-12-24T23:26:15Z`、#6 `…T23:26:13Z`、#3 `…T23:26:11Z`、#10 `…T23:26:09Z`、#11 `…T23:26:07Z`、#4 `…T22:28:11Z`、#7 `…T22:28:09Z`、#9 `…T22:28:05Z`、#1 `2026-12-20T02:29:42Z`、#5 `…T02:26:37Z`、#2 `2026-12-19T12:42:23Z`），零位移 |
| 评论计数对照 | #12 由基线 **2 → 5**；#11 1、#10 3、#8 4、#3 5、#6 10、#1 8、#2 15、#4 10、#5 3、#7 3、#9 2，与基线逐枚相同 |
| 新增判定标准 | comment id 与时间戳晚于基线已知最新（`8175316840` / `2026-12-29T05:20:43Z`） |

**结论：新增面全部集中在 issue #12，共 3 条新评论；#11/#10/#8/#3/#6 及 #1/#2/#4/#5/#7/#9 零新增、零遗漏；无新增 issue。**

---

## ② 新增清单表

| # | issue | comment id | 作者（GitHub） | created_at（UTC） | updated_at | body 字符数 | 一句话摘要 |
|---|---|---|---|---|---|---|---|
| N1 | #12 | `8180359451` | petercham（帖内署名 A：架构席 `arch-c-evidence-supplement-r1`） | 2026-12-29T09:05:23Z | 同 created（未编辑） | 6,596 | 补充证据件：TK-4 发（403 发）实际投送图谱**全文 JSON**＋请求行/头形制＋stage 链＋403 回包原文 |
| N2 | #12 | `8180758554` | petercham（帖内署名 A：NAS 算力池网关侧） | 2026-12-29T09:20:58Z | 同 created（未编辑） | 10,744 | 新草案 v1：403 已消除（09:10:51Z 发 1 得 prompt_id），但执行终态 failed；提全量消息帧/执行标识映射/截断封顶**三问** |
| N3 | #12 | `8181102472` | petercham（帖内署名 A：架构席 `arch-c-failed-terminal-supplement-r2`） | 2026-12-29T09:34:41Z | 同 created（未编辑） | 16,721 | N2 补充证据件：终态 failed 本发投送数据全文（图谱全文再载）＋收到数据全文（list_tasks/get_task/history）＋截断面三段静态链披露 |

- 最新 comment id：`8181102472`（2026-12-29T09:34:41Z）。
- 三条 body 的 sha256（本席以 API 现读 body 的 UTF-8 编码自算）：N1 `1b22b6b97fb1bbd97345cc260ed9f14af7dcbffb5322b319e92a47c8bc73bda9`；N2 `40356e7e35fac855c1a15707ab2482692a23d1ffd2e1efe0950727a367e4243b`；N3 `d7294a2ccea53a4c022f2cc34ca11f64e494f6dd595e48b3f1c3eed94132e57d`。
- **状态不一致事实（照录供裁定，与基线 8175316840 同型）**：三条帖内均自称「草案 v1，候主理人审签后转递投递；成文席不投递」（N1 §六、N2 效力域声明、N3 §六），但三条均已在 GitHub #12 公开可见；N1、N3 另自称「关联已投递件」并引用 N2 等提交哈希锚（如 N3 称 N2 为「已投递件」`b79b091f`、comment `8180758554`）。
- 三条帖内**零提及 v5、零提及「索取」/「实际请求数据」**（grep 计数 0）——三条均成文于 v5 投递之前（v5 尚未投递），其索取节内容未被 A 侧承接；N1/N3 的证据补齐系承沿 v2 链（`477dee5f`、`96c69535` 等锚），非对 v5 索取节的回应。

---

## ③ 逐项原文摘录与六项索取对表

### 3.1 v5 索取节原文（对表基准）

v5 `ISSUE12-REPLY-20261229-v5-FOR-POST.md` §「索取贵方实际请求数据」六项（L44–53）：

1. 实际提交的请求体原文：`POST /comfy/prompt` 的 prompt graph JSON 全文；如无法贴全文，则 `graph_sha256` + `graph_bytes` + 全部节点的 `id` / `class_type` 清单 + 关键输入键值。
2. 提交端点：`/comfy/prompt` 或 `/comfy/generate`。
3. 请求头：`User-Agent`、来源 IP、鉴权方式（只报方式与 key 的指纹或前后缀，严禁贴明文 key）。
4. 响应状态码与响应体原文。
5. 请求时刻（UTC）与任务 ID（`prompt_id` / task id）。
6. 客户端版本 / 提交工具与重试次数。

### 3.2 N1 · comment `8180359451`（2026-12-29T09:05:23Z）

**承重原文摘录：**

- 案由（§一）：「已投递的 C 回帖 v2 只给图谱指纹（`graph_sha256`/`graph_bytes`）、`entry_params` 四键与槽位摘要，未附实际投送给 C 的完整图谱 JSON 原文，也未附实际请求行/头形态——C 侧无法复现投送。本件补齐本体：实际投送图谱全文（留存行 `graph` 键原文）、请求行与头形制、stage 链与回包原文。」
- 请求行（§二）：

```http
POST http://192.168.31.148:8080/prompt HTTP/1.1
```

- 头形制表（§二）：`Authorization`＝`Bearer <门面 token fp8 2818a2b4>`（占位形，零明文）；`Content-Type`＝`application/json`；`Content-Length`＝`1957`（`= len(payload_bytes)`）。端口来源披露：留存行 `landing` 只存 host＋path 不存端口，`:8080` 系 S0 门面探针所见，「`/prompt` 落点端口以 place 响应 `base_url` 现值为准」。
- 图谱全文（§三，单行 JSON，14 节点）。本席独立复算：解析该代码块后 `json.dumps(graph, ensure_ascii=False).encode()` 得 **字节数 1957、sha256 `5fe72dda33cbf2f9cfc4a41b08020958a93c81ec1dfe7c011c68dbe06454ce77`**，与帖内登记及留存行 `graph_sha256`/`graph_bytes` **恒等**。节点 id：`451`／`453`／`454`／`456`／`457`／`461`／`468`／`469`／`474`／`475`／`476`／`477`／`478`／`479`；class_type 闭集：`UNETLoader`、`CLIPLoader`、`VAELoader`、`QwenImage21Cache`、`TextEncodeQwenImage21`、`EmptyLatentImage`、`ComfySwitchNode`、`VAEDecode`、`HjhSaveImage`、`RandomNoise`、`KSamplerSelect`、`BasicScheduler`、`CFGGuider`、`SamplerCustomAdvanced`。权重三枚：`qwen_image_2.1_int8_convrot.safetensors`、`qwen3vl_8b_int8_convrot.safetensors`、`qwen_image_2.1_vae_bf16.safetensors`。
- stage 链与回包（§四）：驱动钟 `2026-12-29T05:10:09Z`（task `t-59bf5363bfa5a8dc`）；`prompt_return elapsed_ms=11.7, ok=false, http_status=403`；A 面回包原文：`{"jsonrpc": "2.0", "id": 2, "result": {"content": [{"type": "text", "text": "landing submit failed: http=403 {\"error\": \"registry_path_unset\", \"unlock_ref\": \"registry_path_declare\"}"}], "isError": true}}`；result 行 `resp_body` 逐字 `{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，零 `node_errors`。
- 凭据红线：全文零明文 key/token；`Authorization` 只写占位形（fp8 `2818a2b4`、桥键 fp8 `394f6125`）。

**六项对表（N1）：**

| v5 索取项 | N1 情况 | 判定 |
|---|---|---|
| ① 请求体原文 | §三 图谱全文 JSON 载入（14 节点），本席复算 sha/bytes 恒等 | **有（全文）** |
| ② 提交端点 | 给出 `POST http://192.168.31.148:8080/prompt`，但**非** v5 列的 `/comfy/prompt` 或 `/comfy/generate`；端口未在留存行内载，帖内如实披露 | **部分有（端点形制与 v5 列举不同）** |
| ③ 请求头 | `Authorization`（占位形＋fp8）、`Content-Type`、`Content-Length` 在场；**`User-Agent`、来源 IP 缺席**（仅 host 侧 IP `192.168.31.148`） | **部分有（缺 UA 与来源 IP）** |
| ④ 状态码＋响应体 | `http_status=403`＋`resp_body` 原文＋A 面 `submit_body` 全字 | **有** |
| ⑤ 时刻＋任务 ID | 驱动钟 `2026-12-29T05:10:09Z`、task `t-59bf5363bfa5a8dc`、留存行 `sent_at_wall` 载 | **有** |
| ⑥ 客户端版本/工具＋重试次数 | 未载（仅提 `http.client.HTTPConnection`、HTTP/1.1、直通臂调用点） | **无** |

### 3.3 N2 · comment `8180758554`（2026-12-29T09:20:58Z）

**承重原文摘录：**

- 件号/性质：`EXT-2026-12-30-C-EXECUTION-ERROR-FULL-FRAMES-v1`；领办域＝C 执行面：`GET /comfy/history/{pid}` 终态 `status_str=error` 的全量消息帧（`status.messages`）与宿主侧执行日志、执行标识映射、败因串截断封顶面。
- 403 已消除事实（§1.1，复测回执 `08d8ec8a`）：驱动钟 `2026-12-29T09:10:51Z`、task `t-0f3aade1e5e678b2`、prompt_id `178aaa75e56f4a0285249aa143d7550d`；A 面回包原文 `{"task_id": "t-0f3aade1e5e678b2", "prompt_id": "178aaa75e56f4a0285249aa143d7550d", "status": "dispatched"}`，`isError: false`；`prompt_return elapsed_ms=213.3, ok=true, http_status=200`。判词原文：「TK-4 发的 403 `registry_path_unset` 本发未复现——**403 已消除**。该判词射程止于准入事实；终态 `failed` 属发射后执行面读数，不在其射程内。」
- 终态 failed（§1.2，只读定性回执 `351130ea`）：`GET /comfy/history/178aaa75e56f4a0285249aa143d7550d` HTTP 200、BYTES=2365；`status={"status_str": "error", "completed": true}`；`close={"outcome": "error", "arm": "execution_error", "error": <200 字符截断串>}`；`outputs={}`（零产物）；host prompt_id `bf1e70a0-ea72-470a-8500-25ebf26c4cf3` 在 history 无 entry：`GET /comfy/history/bf1e70a0-…` HTTP 200、BYTES=61，body=`{"unknown_prompt_id": "bf1e70a0-ea72-470a-8500-25ebf26c4cf3"}`。
- `close.error` 全文（§2.2，200 字符截断，末尾无闭合）：

```text
[host] bf1e70a0-ea72-470a-8500-25ebf26c4cf3 failed: ['["execution_start", {"prompt_id": "bf1e70a0-ea72-470a-8500-25ebf26c4cf3", "timestamp": 1798535459936}]', '["execution_cached", {"nodes": [], "prom
```

- 三问（§三）原文要点：1）全量消息帧——请提供 `178aaa75…` 的 `status.messages` 全量或等价宿主侧执行日志，含 `exception_message` 与异常节点 `node_id`；2）执行标识映射——host 执行标识 `bf1e70a0-…` 与 A 面 prompt_id `178aaa75…` 的映射关系、生成环节、对应规则（1:1／1:N／派生形）；3）`close.error` 200 字符截断的封顶面——C 侧成帧封顶还是 A 侧读入截断，若 C 侧封顶请确认可否放宽或经其他接口取全量。
- §五不做什么：不重开 registry_path 准入（403 已消除）；不重开图谱正确性；零新契约、零扩接口；不动已在册口径。

**六项对表（N2）：**

| v5 索取项 | N2 情况 | 判定 |
|---|---|---|
| ① 请求体原文 | 无图谱全文；仅 `graph_sha256=5fe72dda…`、`graph_bytes=1957`＋指纹恒等声明，`entry_params` 四键在场 | **无全文（仅指纹＋参数）** |
| ② 提交端点 | 仅散见 `/prompt`（landing path）、`/comfy/history` 读面；无 v5 列举端点定性 | **部分有** |
| ③ 请求头 | 无（仅 fp8 提及） | **无** |
| ④ 状态码＋响应体 | `prompt_return http_status=200`＋`resp_body` 原文（prompt_id/node_id）＋A 面回包全字＋history entry 键集 | **有** |
| ⑤ 时刻＋任务 ID | 驱动钟 `2026-12-29T09:10:51Z`、task `t-0f3aade1e5e678b2`、prompt_id `178aaa75…`、host prompt_id `bf1e70a0-…`、时标链 | **有** |
| ⑥ 客户端版本/工具＋重试次数 | 未载 | **无** |

### 3.4 N3 · comment `8181102472`（2026-12-29T09:34:41Z）

**承重原文摘录：**

- 案由（§一）：补齐 N2 草案三处缺口——①本发投送图谱全文不在草案内；②收到侧子集缺项（`list_tasks` 行缺 `slot_id`/`machine`/`dispatched_at`/`fp`/`progress_node` 等，`get_task` 409 信封缺 `error` 三键形、`created_at`/`object`）；③Q3 截断面披露不全（只披露 A 读侧 `submit_proxy.py:2468-2489` 的 `[:200]`，未披露写入侧 `_abort` 的 `finalize(...[:200])` 与 `_qdfix_fail_reason`/`_preconverge_check` 静态链）。
- 投送数据全文（§二）：请求行同 N1（`POST http://192.168.31.148:8080/prompt HTTP/1.1`）；头形制表同 N1；§2.2 图谱全文 JSON 与 N1 逐字同图（本席复算：14 节点、1957 字节、sha256 `5fe72dda…` 恒等）；`entry_params` 四键原文。
- 收到数据全文（§三）：驱动钟 `2026-12-29T09:10:51Z`；CONSUME-LEG 10 行逐行誊录（`gate` ts 1798535458.7328196 → `passthrough_return` elapsed_ms=225.6 ok=true）；`list_tasks` 命中行全字段（`task_id=t-0f3aade1e5e678b2`、`slot_id=s-0002`、`status=finished`、`progress_node=90`、`machine=AI-Space002`、`model=roundabout`、`task_type=t2i`、`fp=394f6125`、`engine_pid=178aaa75…`、`final.outcome=failed`、`final.run_time_s=45.821`、`final.last_error` 为 200 字符截断串）；`get_task` 409 信封全形（`error.message="task not completed"`、`type/code="task_not_completed"`、`task.status="failed"`、`progress=90`、`created_at=1798535458`、`fail_reason` 同截断串）；C 门面 history entry 全文（`status_str=error`、`completed=true`、`outputs={}`、`prompt` 5 元 list 首元 prompt_id、次元 `"gateway"`、第三元 14 节点图谱，尾两元本次读数未载）；host 标识回包 `{"unknown_prompt_id": "bf1e70a0-…"}`。
- 截断面三段静态链（§4.2，A 侧 `gateway/submit_proxy.py` 现读）：①读侧 `get_task` `:2468-2489`，`:2484` `out["fail_reason"] = _fr_val[:200]`；②写入侧 `_abort` `:1020-1043`，`:1036` `self.ledger.finalize(tid, "failed", last_error=str(last_error)[:200])`；③败因来源 `_qdfix_fail_reason` `:586-617` 取序 `exception_message`（entry 顶层／`status` 嵌套）→ `status.messages` 逐帧 → `close.error` 第四源，`"; ".join(seen)[:200]`（`:617`）；`_preconverge_check` `:1133-1181` 以 `HISTORY_QUERY_SEG + "/" + pid` 现读 C history 命中 `error`/`failed` 即收敛。
- §4.3 如实登记：异常节点与异常文本在 A 侧读数内不可复原；断点层已定（C 执行面），「哪个节点、什么异常」未定。
- 凭据：全文零明文 key/token；`Authorization` 只写「Bearer 头在场、值不载」；`get_task` 头 `MCP-Protocol-Version: 2025-06-18`、桥键 fp8 `394f6125`。

**六项对表（N3）：**

| v5 索取项 | N3 情况 | 判定 |
|---|---|---|
| ① 请求体原文 | §2.2 图谱全文 JSON 载入，与 N1 同图，本席复算 sha/bytes 恒等 | **有（全文）** |
| ② 提交端点 | `POST http://192.168.31.148:8080/prompt`（端口未在留存行内载，如实披露）；非 v5 列举的 `/comfy/prompt` 或 `/comfy/generate` | **部分有（端点形制与 v5 列举不同）** |
| ③ 请求头 | `Authorization`（占位形）、`Content-Type`、`Content-Length`；`get_task` 头 `MCP-Protocol-Version` 在场；**`User-Agent`、来源 IP 缺席** | **部分有（缺 UA 与来源 IP）** |
| ④ 状态码＋响应体 | `prompt_return http_status=200`＋`resp_body` 原文＋A 面回包全字＋history entry 全文＋409 信封全形 | **有** |
| ⑤ 时刻＋任务 ID | 驱动钟 `2026-12-29T09:10:51Z`、task `t-0f3aade1e5e678b2`、prompt_id `178aaa75…`、host prompt_id `bf1e70a0-…`、sent_at_wall/时标链 | **有** |
| ⑥ 客户端版本/工具＋重试次数 | 未载（`MCP-Protocol-Version` 为 get_task 头，非提交客户端版本；重试次数无） | **无** |

### 3.5 三条合计：六项索取总账

| v5 索取项 | 是否已有载荷 | 备注 |
|---|---|---|
| ① 请求体原文 | **是**（N1 §三、N3 §2.2 全文，sha 自验恒等） | 首次附带工作流本体；N2 仅指纹 |
| ② 提交端点 | **部分** | 实载 `/prompt`（host `192.168.31.148`，端口以 place 响应 `base_url` 现值为准），非 v5 列举的 `/comfy/prompt` 或 `/comfy/generate` |
| ③ 请求头 | **部分** | Authorization（占位形＋fp8）/Content-Type/Content-Length 有；**User-Agent、来源 IP 缺** |
| ④ 状态码＋响应体 | **是**（403 发与 200 发均有原文） | 含 A 面 `submit_body` 全字、history entry、409 信封 |
| ⑤ 时刻＋任务 ID | **是** | 两发驱动钟、双钟 task_id、prompt_id、host prompt_id 全在册 |
| ⑥ 客户端版本/工具＋重试次数 | **否** | 三条均未载 |

### 3.6 工作流本体判定（沿用上一轮四类形制）

- **①附件文件**：三条全文 grep `user-attachments`／`uploads.github`／`raw.githubusercontent`／`<img`／`![`／`.json`／`.zip` 外链——**零命中**。仍无附件、外链、图片嵌入。
- **②内嵌工作流 JSON**：**N1 §三与 N3 §2.2 各载入一段完整可提交工作流 JSON**（单键外壳 `{"prompt": …}`、14 节点 `class_type`/`inputs` 字典、本席解析复算字节数与 sha256 恒等）——**这是 A 侧首次在 issue 线程内附带工作流本体**（上一轮六枚 issue 25 条评论判定为零）。N2 无图谱全文，仅指纹＋`entry_params`。
- **③外链文件**：零命中。
- **④仅提及**：N2 为提及形（指纹＋参数＋判定件锚）。

---

## ④ 新增中与我方在修主题相关的事实要点

1. **403 消除已获 A 侧活体自报**：N2 §1.1／N3 §3.1 载 2026-12-29T09:10:51Z 同形发 1（`qwen_image_2_1`、1024×1024、seed 42、无 ref）`prompt_return http_status=200`、受理回包含 `prompt_id=178aaa75e56f4a0285249aa143d7550d`，判词「**403 已消除**」。该时点晚于 v5 所载修复部署/8080 启动（2026-12-29 16:05:09 +08:00 ＝ 08:05:09Z）约 1 小时，与 v5「两发 403 均先于修复部署」不冲突；但 v5 的 HTTP 腿「待复打确认」表述与 A 侧已实跑受理的读数已错位——v5 若按现稿投递，索取节与「HTTP 腿待复打」前提将与 A 侧已给的 200 受理读数重复对表。
2. **新断点转移至执行面**：受理后终态 `failed`——C 门面 history `status_str="error"`、`completed=true`、`close.arm="execution_error"`、`outputs={}` 零产物；A 台账 `final.outcome="failed"`、`run_time_s=45.821`、`progress_node=90`。N2 §1.3 判词射程：断点层＝C 执行面；「哪个节点、什么异常」未定（败因串截断于 `execution_cached` 第二帧 `"prom`）。
3. **执行标识映射新问题**：host 执行标识 `bf1e70a0-ea72-470a-8500-25ebf26c4cf3` 仅现于败因串，在 C history 无 entry（`unknown_prompt_id`）；与 A 面 prompt_id `178aaa75…` 的映射关系 A 侧读数内未定——这是 v5 三问之外的新问题面。
4. **截断封顶面披露**：N3 §4.2 给出 A 侧 `submit_proxy.py` 三处 `[:200]` 静态链（读侧 `get_task` `:2484`、写入侧 `_abort` `:1036`、`_qdfix_fail_reason` `:617`）；A 侧静态对号显示其 `final.last_error` 与 C `close.error` 逐字同值（均 200 字符），故封顶面归属（C 成帧 vs A 读入）仍待 C 侧确认——N2 三问 3。
5. **图谱正确性承沿**：N1/N2/N3 均承沿判定件 v2 `96c69535` 判词「图谱正确、403 非图谱所致」，且本轮图谱指纹与判定发恒等（`5fe72dda…`、1957 字节）；N1/N3 图谱全文与 N1/N3 自报恒等已由本席独立复算确认。**未对图谱本体提出任何异议或新事实。**
6. **对 v5 的异议/要求**：三条均**未提及 v5**（v5 未投递），故无针对 v5 的异议或要求；但 N2 三问（全量消息帧/标识映射/截断封顶）构成**新的索取面**，与 v5 索取节不同源。N2/N3 亦未对 v5 所载修复三件（删 `_MODE_CLOSED`、双层容错、403 码表透传）提出异议——该修复面在三条中无提及（关键词 `registry-status`／`registry-content-sync`／`music` 三条计数均为 0）。
7. **music / registry-status / registry-content-sync / 提交端点主题**：三条无 music 模型提及、无 `registry-status`/`registry-content-sync` 接口提及；提交端点实载为 `/prompt`（非 `/comfy/prompt` 或 `/comfy/generate`），帖内以 `submit_proxy.py` 落盘口径与 place 响应 `base_url` 解释端口/路径来源。

---

## ⑤ 需用户裁定的问题清单

1. **v5 投递是否暂停/修订**：A 侧已自报 403 消除（200 受理）并转入执行终态 failed 新三问；v5 现稿仍以「HTTP 腿待复打确认」与索取六项为前提。若 v5 照投，索取节六项中四项（①④⑤全有、②③部分）已被 N1/N3 覆盖，⑥仍缺；且 v5 未覆盖 N2 三问。是否先修订 v5（吸收 N1/N3 已给数据、改写索取节为仅缺 ⑥＋UA/来源 IP＋端点形制确认）再投，或 v5 暂缓、改以 N2 三问为下一回执主线？
2. **N2 三问是否受领、由谁领办**：全量消息帧（`status.messages` 全量或宿主侧执行日志，含 `exception_message` 与异常节点 `node_id`）、执行标识映射（host `bf1e70a0-…` vs A 面 prompt_id `178aaa75…` 的生成环节与对应规则）、`close.error` 200 字符截断封顶面归属（C 成帧 vs A 读入，放宽上限或替代取全量姿势）。是否先出架构裁定再回帖？
3. **端点形制差异如何处置**：A 侧实际提交为 `POST http://192.168.31.148:8080/prompt`（端口未在留存行内载），与 v5 索取节列举的 `/comfy/prompt` 或 `/comfy/generate` 不一致。是否确认该端点即我方提交面（place 响应 `base_url` 派生），或需在回帖中具名澄清路径口径？
4. **缺项是否继续索取**：`User-Agent`、来源 IP（③）、客户端版本/提交工具与重试次数（⑥）三条均未给。是否在下一回帖继续索取，还是判为非承重、据已有数据先行复打？
5. **草案自称「未投递」但已公开的效力处理**：N1/N2/N3 帖内均自称草案 v1 候审签未投递，实已发于 GitHub #12（与基线 8175316840 同型）。是否按已投递现态受领并回帖，还是先向 A 侧确认投递效力？
6. **本席未作的判定**：是否由运行态维护席现读 8080 进程 `status.messages` 全量帧与宿主 console 日志以答 N2 三问 1/2；截断封顶面归属（C 成帧 vs A 读入）是否需码面核查后具名给值——本查收报告未作任何代码面或运行态核查。

---

## ⑥ 核查边界

- 本报告为**只读查收**：全程仅发未鉴权 GitHub REST GET；零写 GitHub、零改代码/配置、零进程操作、零 HTTP 提交至 8080/8787/1101/2001/3001、零 git 写。唯一写面＝本报告；原始 API 响应缓存于 `.scratch/issue-new-intake-20261230/`。
- 本席未作任何判定性结论：403 消除、执行终态 failed、断点层归属、截断封顶面归属等均为 A 侧帖内读数原文转录与指纹自验，未独立复核 A 侧运行态、未复跑任何请求、未核我方码面。
- 未投递任何回帖；v5 投递件仅做只读哈希/行字节核对，未改动。
- 读到的是公开 API 面：正文、评论全文、状态、时间戳齐全；未读到的私有元数据（assignee/milestone/timeline 事件、评论编辑历史）与本问无关。新增判定以 comment id/时间戳晚于基线 `8175316840` / `2026-12-29T05:20:43Z` 为标准；三条新评论 `updated_at == created_at`，无编辑痕迹。
- 凭据红线：本报告全文零明文 key/token；仅记 fp8 指纹（`2818a2b4`、`394f6125`）与哈希值。
- 证据链：N1/N2/N3 帖内依据链提交哈希锚（`477dee5f`、`3ccab726`、`96c69535`、`046becc5`、`3389dd6c`、`ced9ee88`、`08d8ec8a`、`351130ea`、`22264eac`、`b79b091f`）仅照录帖内声明，本席未核验这些 A 仓提交是否存在或内容。

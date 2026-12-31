# QA 独立复核：ERRBODY-COMPARE 与 DIFF-0008-SWITCH 两份只读调查备忘事实锚点

- QA 席：diff-errbody-qa（独立复核，不自写自判被复核结论；假说排序不替备忘定谳，只核所引事实锚点与「已证实／未证实」标注是否诚实）
- 日期：2027-01-01
- 被复核件：
  - `.collab/eng/ERRBODY-COMPARE-20270101.md`（21915 字节，2027-01-01 03:06:37）
  - `.collab/eng/DIFF-0008-SWITCH-20270101.md`（25127 字节，2027-01-01 02:59:45）
- 性质：只读复核。**未修改被复核两件及任何其他现有文件**；本件为唯一新建文件。
- 现读基线（QA 读取时点）：Basalt `C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/serve/`；本仓 `gateway/collector_proxy.py`、`config.json`；账本 `.work/ledger/{requests,rejects,gate-events}-2027-01-01.jsonl`（活文件，QA 时点 requests 8694 行、gate-events 1058 行、rejects 3 行）；本机日志 `C:\Users\AI-Space002\.workbuddy\logs\2026-12-31\` 三件 + `logs\2027-01-01\`；`models.json`。账本／日志为追加写活文件，计数一律按 `ts`／时间戳前缀复跑，行号锚点以 QA 时点快照为准。

## 结论先行

**有条件通过。** 核心事实锚点全部对上：Basalt 两路径 400 错误体差异、反代原样透传、L386 路径三重证据、L386／L43 字段、00:08:18–00:08:45 窗口与 00:08:43 三账本零行、`prompt==298408`／`prompt==99233`／`gen==24000` 全日零命中。两处表述性 FAIL（PTL「全部 8 条链」计数、DIFF「`000本机模型` 全仓 0 命中」检索范围）与 ERRBODY §2 多处行号区间偏置，均不推翻任何机制结论，可订正后入仓；订正前不判「可入仓」。

必补项（3 项，见 §3）：① ERRBODY PTL 链计数订正并冻结快照时点；② DIFF `000本机模型` 检索范围订正；③ ERRBODY §2 行号区间订正。

## 1. 逐项判定表

### A. ERRBODY-COMPARE 锚点

| # | 锚点（备忘声称） | 判定 | 现读核对 |
|---|---|---|---|
| A1 | `/v1/responses` 超窗 400 回四字段 `{message, type: invalid_request_error, param: "input", code: "context_length_exceeded"}`，出处 `handler_chat.py:277/138/149`，code 由 `"context" in str(e)` 启发式决定、超窗两句式恒命中 | **PASS** | 三处逐字命中：`handler_chat.py:138`、`:149`、`:277` 均为 `ResponsesError(str(e), "input", "context_length_exceeded" if "context" in str(e) else None)`；`api/responses.py:48-60` `ResponsesError` 默认 `status=400`、`kind="invalid_request_error"`，`error_body()` 恒序列化四字段（键恒在、值可为 `None`）。`prompt.py:40-49` `room_error`／`overflow_error` 文案均含子串 `context`；`settle()` `:144-153`（`room=ctx-8-n`，`clip` 且 `room<1` 抛 `room_error`，否则 `max_new>room` 抛 `overflow_error`）与备忘 §1.1 一致。 |
| A2 | `/v1/chat/completions` 超窗 400 只回 `{"error": {"type", "message"}}`，无 `param` 键、无 `code` 键（键缺位），出处 `handler.py:867-873` 泛化兜底 | **PASS** | `handler.py:867` `except ValueError`，`:868-869` responses 分支走 `responses_error_body`，`:873` else 分支（chat 路径）`{"error": {"type": "invalid_request_error", "message": str(e)}}`，无 `param`／`code` 键。`handler_chat.py:62` chat 的 `svc.prepare` 不捕获、`:71` `primed` 首拉抛错冒泡至同一兜底，与备忘 §1.2／§1.3 一致。附带核对 §1.3：`BadBody` `:863-866`、`EngineError` `:858/860`、404 `:852-853`（带 `code: "unknown_url"`）行号均对。 |
| A3 | `collector_proxy.py` 主路 HTTPError 分支 `_send_fixed(e.code, e.headers, data)` 原样回上游字节；唯一改写腿是 `/v1/messages` absorb 文案合成；现行 `absorb_engine_contract` 缺位（关）、`alias400_retry=true`；L386 行无 `fit`／`model_retry`／`synth` 键 | **PASS（结论）**，行号区间附注见下 | 外层 `except urlerr.HTTPError`（`:3244`）取 `data`（`:3256/3259-3260`：重试终局取 `first_body`，否则 `first_body` 复用或 `e.read()`），`:3295` `self._send_fixed(e.code, e.headers, data)`；`_send_fixed` 定义 `:2744` 以原状态码／原头（`_clean_headers` 清洗）／原 `data` 发送。synth 改写腿 `:3265-3281` 仅 `kind == "anthropic"`（`/v1/messages`）、只改 `obj["error"]["message"]` 并落 `rec["synth"]`；fit 重放 `:3116-3127`、alias400 兜底重试 `:3128-3168` 均只换请求体、不改回样错误体（双 400 回样取首发 `first_body`）。`config.json` 现读：`absorb_engine_contract` **缺位**、`alias400_retry: true`、`upstream_error_capture: true`、`upstream_error_max_bytes: 512`。L386 键集逐项核：`fit`／`model_retry`／`synth` 均缺位。**行号区间偏置（不影响结论，列入必补 ③）**：备忘 §2.1 称主路分发 `:2959-2981`（实为 `def do_POST` `:2927`、分发 `:2965-2981`）、HTTPError 分支 `:3263-3306`（实为 `:3244-3295`）、非 200 直接读路径 `:3234-3244`（该区间实为非 200 记账／捕获段，回样 `_send_fixed` 在 `:3193`）；§2.2 称 absorb fit 重放 `:3141-3153`（实为 `:3116-3127`，`:3141` 起为重试腿注释）、alias400 兜底重试 `:3154-3195`（实为 `:3128-3168`）、双 400 取首发 `:3266-3271`（实为 `:3252-3260`）；`_pass_post` 称 `:2840-2945`（实为定义 `:2839`、至 `:2926`）。 |
| A4 | L386 路径定谳为 `/v1/chat/completions` 的三重证据：账本行不记路径（`route` 键仅 `kind == "responses"` 行落，`collector_proxy.py:3081-3082`）；gate-events 同秒准入行 route 逐字一致；`upstream_error` 仅 type+message 两键 | **PASS** | `collector_proxy.py:3081-3082` `if kind == "responses": rec["route"] = path`，chat／messages 行不落路径键；L386 无 `route`／`method`／`path`。gate-events L48 原文：`{"event": "admitted", "ts": "2027-01-01 00:08:18", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 129103}`，与 L386 的 model／key／fp／ts 逐字一致（下一准入行 L49 为 00:08:54 本机会话）。L386 `upstream_error` 仅 `error` 子对象 `type`+`message` 两键；`_capture_upstream_error`（`:2383-2400`）保留 `error` 子对象全键，故 responses 超窗捕获应含 `param`／`code`。第三重证据（无 `route`）为构造规则的推论而非独立观测，备忘 §2.3／§3 已如实标注，诚实。 |
| A5 | 本机全部 8 条 PTL 链出自走 chat 路径的本机会话、`[PTL] Detected` 引用的判别内容是 message 文本、日志无 code 引用 | **FAIL（计数）**；子项见下 | **A5-1 计数 FAIL**：PTL 调查件 §A 自身计为 7 链（`WS-old` 5 + 当前日志 1 + 主日志 12:24 的 1 链，见 PTL §结论先行 1、§A 表 4 条 + 注 3 条），备忘 §4.1 称「PTL 调查件 §A，8 条链全量」已与所引源件不符；且 ERRBODY 落盘时点（03:06）日志已新增运行时 `[PTL] Detected` 行（`WS`：01:58、02:09、02:19、02:30、02:36、02:48 共 6 行，`WS-old` 5 行，合计 11 行运行时 Detected），「本机全部 8 条」未冻结快照时点、不可复现。**A5-2 chat 路径归属 PASS（倾向级）**：全部运行时 Detected 行同属会话 `0015d6d4-…`；`models.json` 唯一 `127.0.0.1` 条目 `002本机模型` url 为 `http://127.0.0.1:8080/v1/chat/completions`。日志行不带 route、未与账本逐行对号，备忘 §4.2 已标注为「强倾向推断而非单行级定谳」，标注诚实。**A5-3 message 文本判别 PASS**：11 行运行时 Detected 均为 `error="400 request exceeds the context window: prompt (N tokens) + max tokens (M) exceeds …"` 或 `… leaves no room …`，即上游 `message` 文本逐字回显，Detected 行内无 `code`／`param` 引用；日志中 `context_length_exceeded` 的命中全部为调查期工具命令回显与讨论笔记（`[BashTool]`／`[Sandbox*]` 行），非 PTL 运行时行。备忘 §4.1「日志行中未见任何 `code`／`param` 的引用」若不加限定则过宽，应限定为 Detected 行。 |
| A6 | 本机磁盘无 000 侧客户端日志（`logs/2027-01-01/` 仅 sdk 子目录） | **PASS** | 现读 `C:/Users/AI-Space002/.workbuddy/logs/2027-01-01/` 顶层仅 `sdk/` 子目录（内含 `sdk/conversations/` 会话日志），无工作区日志；与 PTL 调查件 §证据表注、ERRBODY §4.2 一致。 |

### B. DIFF-0008-SWITCH 锚点

| # | 锚点（备忘声称） | 判定 | 现读核对 |
|---|---|---|---|
| B1 | `.work/ledger/requests-2027-01-01.jsonl` L386 字段：ts 00:08:18、seq=1157897、model=`muse-glimmer-1.5-30b`、model_alias=`002终端`、key=`陈翯`、fp=`31acd3ee`、ip=`192.168.31.230`、fwd=`192.168.31.1`、prompt=new_prompt=268247、cached=0、gen=0、gen_ms=94、error=400、room=-6111；行无 max_tokens 字段；24555 仅出现在 L43（00:01:01，prompt 250629） | **PASS** | L386 原文逐字段对上（`src=proxy`、`upstream_error` room_error 形文案、`seq=1157897`，前后行 L385=1157896、L387=1157898 连续）。`room = 262144 − 8 − 268247 = −6111`（`CTX_SLACK=8`，`prompt.py:14`）。全日 8694 行中行级 `max_tokens` 键 0 命中；`24555` 在本日 `upstream_error` 中仅 L43 一次（`prompt (250629 tokens) + max tokens (24555) exceeds …`，gen_ms=93，seq=1157554），`requests-2026-12-31.jsonl` 亦仅 21:57:45 一次（prompt 263056），与备忘 §1.3 一致。 |
| B2 | 00:08:18–00:08:45 窗口 21 行（L386–L406）唯一模型行 L386；L404（00:08:42）为 `GET /comfy/queue`（fp 2818a2b4、status 200）；00:08:43 在 requests/rejects/gate-events 三本账本均 0 行 | **PASS** | 按 `ts` 含两端复跑：21 行 L386–L406，前行 L385 为 00:08:17、后行 L407 为 00:08:47，边界干净；除 L386 外其余 20 行全为 `GET /comfy/*` 网关行（`fp=2818a2b4`、`plugin_id=comfy-split-gateway`），无 `model_alias`。L404 原文：`{"ts": "2027-01-01 00:08:42", "src": "proxy", "method": "GET", "route": "/comfy/queue", "fp": "2818a2b4", "ip": "192.168.31.230", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 0, "kind": "gate", "qf": 1, "seq": 1157915}`，无 model／prompt／gen。00:08:43：requests 0 行、rejects 全日仅 3 行（00:26:58／01:19:45／02:40:59）、gate-events 窗口内仅 L48（00:08:18 admitted），三本均 0。附带复跑 00:08:19–00:19:18 共 499 行（L388–L886），`002终端` 0 次，与备忘 §2.2 一致。 |
| B3 | `000本机模型` 精确串全仓 0 命中；`prompt==298408`／`prompt==99233`／`gen==24000` 全日 0 命中 | **FAIL（检索范围）**；字段计数 PASS | **字段计数 PASS**：全日 8694 行字段级复跑 `prompt==298408` 0、`prompt==99233` 0、`gen==24000` 0（`gen>=24000` 亦 0）。**`000本机模型` 0 命中 FAIL**：字面全仓 grep 不成立——`.collab/` 内命中 5 件（本备忘自含 9 行、ERRBODY 4 行、`REPLY-EXT-2027-01-01-0008-v3.md` 1 行、fix3 回执 1 行、fix3-QA 3 行）；备忘 §3 表中「仓内回函 v3 只写『000 自己本机的后端』，未用该精确串」亦不成立（v3 命名规则澄清行逐字含 `000本机模型`）。**实质范围成立**：`docs/`、`gateway/`、`tests/`、`.work/ledger/` 及本机 `models.json` 中精确串 0 命中；本机 `models.json` 仅 2 条（`5090-Qwen3.8-flash-next-iq3_s`、`002本机模型`），无 `002终端`、无 `000本机模型`、无 `hy4.1-flash`。即「无 000 侧原始定义／日志材料」成立，但「全仓 0 命中」表述错误，应收窄为原始材料面。 |

## 2. 诚实性核查（已证实／未证实标注）

- ERRBODY §0.4／§4.2 对「客户端必须看到 `code` 才触发」标注为「本机材料不证实，且有反向倾向证据」并明确「未达单行级定谳」，与现读（Detected 引 message 文本、chat 400 无 code）相符；§5 假说排序中第 1／第 2 项均标注依赖未证前提，排序不作定谳——**标注诚实**。
- DIFF §0／§3 对 000 侧数值（298,408／99,233／24,000／「完全相同」）标注为用户转述、本机无记录，与 B2／B3 现读相符；§4 排序第 1 项标注「000 侧该单 PTL 链无」——**标注诚实**。
- 两备忘的假说排序与「最可能解释」属推断，QA 不复核其真伪（超出本次锚点复核口径），仅核其所引事实锚点——已如上逐项落表。

## 3. 必补项（订正后入仓）

1. **ERRBODY §0.4／§4.1／§4.2 PTL 计数**：删去「本机全部 8 条链／PTL 调查件 §A，8 条链全量」绝对表述；改为冻结快照口径（如「PTL 调查件 §A 所列 7 链（WS-old 5 + WS 1 + MAIN 1）」或注明 QA／调查时点与运行时 Detected 行数 11），并把「日志无 code 引用」限定为「Detected 运行时行内无 `code`／`param` 引用」。
2. **DIFF §0.2／§3 `000本机模型` 检索结论**：改为「`docs/`、`gateway/`、`tests/`、`.work/ledger/` 与本机 `models.json` 0 命中；`.collab/` 内仅见于用户澄清转述链（v3 命名规则澄清行等）及调查备忘自述，无 000 侧原始定义／日志／账本材料」；删除「回函 v3 未用该精确串」一句。
3. **ERRBODY §2.1／§2.2 行号区间**：按 §1 表 A3 附注订正（`do_POST` `:2927`、分发 `:2965-2981`；HTTPError 外层 `:3244-3295`、回样 `:3295`；非 200 直接读回样 `:3193`；fit 重放 `:3116-3127`；兜底重试 `:3128-3168`；双 400 取首发 `:3252-3260`；`_pass_post` `:2839-2926`）。纯引用订正，不涉结论。

## 4. 结论

**有条件通过。** A1–A4、A6、B1–B2 全部 PASS；A5 计数 FAIL、B3 检索范围 FAIL，均为表述／计数订正，不推翻备忘的任何机制结论（两路径错误体差异、透传、L386 路径、窗口构成）。必补 ①②③ 订正并复核后可入仓。

## 5. 边界

- 本次只复核任务所列 A／B 锚点；未复核两备忘的假说排序真伪、§6 可修面初判、以及未列入任务的旁证（如 STQ launch 配置、tokenizer 哈希等），不作结论。
- 账本与本机日志为活文件，计数与行号以 QA 读取时点快照为准；后续追加不追溯本报告。
- 写入面自证：仅新建本件 `.collab/audits/DIFF-ERRBODY-20270101-QA.md`；未触及被复核两件及任何其他现有文件。

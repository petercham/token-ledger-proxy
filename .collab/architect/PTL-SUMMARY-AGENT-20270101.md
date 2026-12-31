# PTL 摘要 Agent 解析目标与 00:08:18 后无跟进调查件

- 调查席：ptl-summary-arch（架构席，只读调查）
- 调查对象：002 本机（WorkBuddy 客户端 5.14.2）会话日志 + 本机账本 `.work/ledger/requests-2027-01-01.jsonl` + `C:\Users\AI-Space002\.workbuddy\models.json`
- 性质：只读。未修改任何文件（本件为唯一落盘）、未重启/杀进程、未发请求、未读取或回显任何 apiKey 等凭据值（models.json 仅报 id/name/url/max* 数值与 apiKey 是否存在）。
- 快照说明：账本为追加写活文件，调查期间行数仍在增长；下文所有计数均按 `ts` 窗口冻结复跑两次一致（00:08:18–00:19:18 窗口 501 行、行号 386–886 两次复跑相同）。日志行号均为 1 起始。

## 结论先行

1. **PTL 后摘要 Agent 解析目标（本机实测机制）：`agent='cli'`，无显式模型（auto），统一解析为 `default-marked='hy4.1-flash'`。** 本机全部已见 PTL 链（工作区 old.log 5 链 + 当前日志 1 链 + 主日志 12:24 1 链）无一例外；`contextSummary` 仅以 `[MCP][registerAgent] agent=contextSummary` 形式出现，从未以 `AgentManager.getModel` 的 agent 名出现；getModel 行不携带 url / maxOutputTokens 字段。`hy4.1-flash` 在本机 `models.json` 中**不存在条目**（该文件仅 2 条），故摘要走的是云端默认标记模型，不走本机登记条目——倾向 **(i) 云端默认摘要模型**。
2. **00:08:18 这一单在本机会话日志中没有任何 PTL 压缩链。** 账本第 386 行的 `002终端`（prompt=268247，400，gen=0）来源为远程客户端 `192.168.31.230` / 指纹 `31acd3ee` / 键标签 `陈翯`，直打代理；本机 WorkBuddy 会话 `0015d6d4-…` 当时走 `002本机模型`（127.0.0.1），00:06:46 已转 idle，00:08:53 才以新 run 恢复。因此本地日志无法、也无需为该单提供 PTL 后解析行——PTL/摘要若发生，发生在远程客户端一侧。000 侧所述 `00:08:42 prompt 298,408 → 00:08:43 99,233 进 / 24,000 出` 在 2027-01-01 00:08:42–00:08:43 窗口内**查无配对行**（窗口内无 prompt 298408 / 99233 行；00:08:42 唯一行为账本 L404 的 `/comfy/queue` 网关行，00:08:43 无行；`gen=24000` 在 2026-12-31 有 7 次，见 §5，均非该窗），002 侧无法坐实该对数值。24,000 的归属倾向仍为 **(i)**（机制上摘要恒解析 hy4.1-flash），但见 §5：`gen=24000` 在 2026-12-31 曾经本机代理以 `002终端` 与 `002本机模型` 两别名实发 7 次，说明 24,000 也可能是客户端显式请求的 max_tokens，并非只能是未登记条目——**(ii) 未登记条目不是必需解释**；000 侧具体一单的归属仍未决，需 000 侧客户端日志定谳。
3. **00:08:18 后 11 分钟无跟进：对本机会话已坐实为「idle 等待下一次输入」，不是重试耗尽；对 `002终端` 远程客户端，002 侧只能坐实「11 分钟内零二次命中代理」，等待输入 / 放弃 / 版本差异无法在 002 侧区分。** 本机会话状态机证据：00:08:53 恢复 run 时 `elapsedSinceLastTransitionMs=126731`（自 00:06:46 idle 起）；00:09:01.951 转 idle 后，下一 run 于 00:19:23.792 出现，`elapsedSinceLastTransitionMs=621841`（≈10 分 22 秒），期间日志无任何带时间戳的行（00:10:01.975 → 00:19:23.435 缺口 562 秒），全程无 `ptlRetryCount`、无 `RUN_FAILED`、无 PTL/Compact 行；同一 pid=85180、同一会话、step 序号 6952→6954→6955 连续。代理在该窗口内持续正常服务其他别名（`002本机模型` 13 次 + `Qwen3.8-Flash-Next-ISTA_IQ3_S` 39 次，零错误）。

## 前提修正：`002终端` ≠ 本机 WorkBuddy 会话

| 别名 | 来源（账本安全字段） | 2027-01-01 00:00–00:19:18 命中 |
|---|---|---|
| `002终端` | ip=`192.168.31.230`，fp=`31acd3ee`，键标签 `陈翯`（2026-12-31 全日 705 次，来源恒定同一三元组） | 仅 2 次，均为 400：00:01:01 prompt=250629（账本 L43，seq=1157554）；00:08:18 prompt=268247（账本 L386，seq=1157897） |
| `002本机模型` | ip=`127.0.0.1`，fp=`514c6a7e`，键标签 `机主` | 00:08:54 起连续成功（见 §4） |
| `Qwen3.8-Flash-Next-ISTA_IQ3_S` | — | 窗口内 39 次，全部成功 |

故「002终端 00:08:18 后 11 分钟零请求」为真，但其零请求主体是远程客户端，不是本机 WorkBuddy 会话；本机 WorkBuddy 会话在同一时段的活动完整记录于工作区日志（00:08:53–00:09:01 有 3 次模型调用，00:19:23 恢复）。

## 证据表

日志简称：`WS-old` = `C:\Users\AI-Space002\.workbuddy\logs\2026-12-31\token-ledger-proxy__c6840a75cebe9917893beda741b2af0e.old.log`（覆盖 2026-12-31 18:11:56 → 2027-01-01 01:58:15）；`WS` = 同名 `.log`（01:58:15 → 02:00+）；`MAIN` = `C:\Users\AI-Space002\.workbuddy\logs\2026-12-31\5.14.2__3b982bb2433f088037decaacb83baf3c.log`。`2027-01-01\` 目录下无工作区日志（仅 `sdk\conversations\`），跨午夜内容均在上述三件中。只计带时间戳前缀的运行时行；日志中嵌入的工具输出回显行（如 `[SandboxPipeHandle] processExit … stdout="…[PTL] Detected…"`、调查脚本源码行）不计为事件。

### A. PTL 链的摘要解析（全部已见链一致）

| 时间 | 位置 | 证据（脱敏摘录） |
|---|---|---|
| 2026-12-31 20:22:42.806 | WS-old L26503–26505 | `[PTL] Detected input-length error … prompt (288052 tokens) + max tokens (12267) exceeds the context (262144)`；`ptlRetryCount=0/3`；`Phase A begin: compactAndSummarize(force=true)` |
| 20:22:42.807 / .984 / .992 | WS-old L26508 / L26519 / L26525 | `[Compact] … tokenCount=66337/262144 (25.3%, threshold=90.0%), force=true, compactType=emergency-auto, trigger=ptl`；紧跟 `[AgentManager.getModel] agent='cli' has no explicit model (auto); resolved to default-marked='hy4.1-flash'`（多行同形） |
| 20:22:42.988 | WS-old L26522 | `[MCP][registerAgent] agent=contextSummary mcpServers=[] (count=0) grantMcpAccess=false`（唯一 `contextSummary` 出现形制） |
| 20:23:43.984 / 20:23:44.002 / .146 | WS-old L26939 / L26945–26946 / L27025–27026 | `Summary Agent succeeded: 4115 estimated tokens`；`Compression complete`；`COMPACT_ENDED … from=compacting to=idle`；`[PTL] Phase A SUCCESS … compacted + continue dispatched (compactRecovery=1)` |
| 2026-12-31 22:01:13.654 | WS-old L30219–30224 | `[PTL] Detected … prompt (303222 tokens) + max tokens (12267) exceeds the context (262144)`；`ptlRetryCount=0/3`；`[Compact] … tokenCount=86827/262144 (33.1%), force=true, historyLen=28, compactType=emergency-auto, trigger=ptl` |
| 22:01:13.826 / .828 / .835 | WS-old L30235 / L30237 / L30241 | 同形 getModel 行：`agent='cli' has no explicit model (auto); resolved to default-marked='hy4.1-flash'`（3 行，紧跟 COMPACT_STARTED 与 contextSummary 注册之后） |
| 22:01:13.830 | WS-old L30238 | `[MCP][registerAgent] agent=contextSummary …` |
| 22:01:49.939 / .956 / 22:01:50.104 | WS-old L30263 / L30269–30270 / L30344–30345 | `Summary Agent succeeded: 5668 estimated tokens`；`Compression complete`；`COMPACT_ENDED … to=idle`；`[PTL] Phase A SUCCESS` |
| 2027-01-01 01:58:16.688 | WS L151–156 | `[PTL] Detected … prompt (410895 tokens) leaves no room to answer in the context (262144)`；`ptlRetryCount=0/3`；`[Compact] … tokenCount=183907/262144 (70.2%), force=true, compactType=emergency-auto, trigger=ptl` |
| 01:58:16.861 / .863 / .892 | WS L167 / L169 / L173 | 同形 getModel 行：`agent='cli' … resolved to default-marked='hy4.1-flash'` |
| 01:58:16.866 / 02:00:05.854 | WS L170 / L206 | `agent=contextSummary` 注册行；`Summary Agent succeeded: 10198 estimated tokens` |
| 2026-12-31 12:24:01.561 | MAIN L6995 / L7001–7002 | `Summary Agent succeeded: 11832 estimated tokens`；`Compression complete`；`COMPACT_ENDED … to=idle`；紧邻 getModel 行同为 `agent='cli' … 'hy4.1-flash'`（MAIN L6970、L6975、L6997、L6998） |

全量分布复核（带时间戳行）：WS-old `getModel` 3540 行、WS 142 行，**全部**为 `('cli', default-marked='hy4.1-flash', no-explicit/auto)`，零显式模型、零其他 agent 名、零其他解析目标；`contextSummary` 在两件中各仅 5 / 1 行，均为 `registerAgent`。WS-old 另有 22:07、22:20、22:29 三条 PTL 链（L34184、L36715、L39255），其后 getModel / 注册 / Summary 形制与上表相同（Summary 7078 / 9237 / 11538 estimated tokens）。

### B. 00:08:18 前后 ±5 分钟：无 PTL 压缩链

| 检索 | 结果 |
|---|---|
| WS-old / WS 中带时间戳 `2027/1/1 00:` 的 `[PTL]` / `[Compact]` / `Summary Agent succeeded` / `Compression complete` / `COMPACT_ENDED` / `ptlRetryCount` / `contextSummary` | **各 0 行**（WS-old 的 `[PTL] Detected` 全文件仅 5 行，分布于 20:22、22:01、22:07、22:20、22:29；WS 全文件仅 1 行，01:58:16） |
| WS-old L45897–L46358（00:07:46–00:10:01） | 无 PTL/Compact/Summary 行；活动为本机会话 `0015d6d4-…` 的普通模型调用：00:08:53.163 `RUN_PREPARING … elapsedSinceLastTransitionMs=126731`（L45947）、00:08:54.073 `MODEL_STREAM_STARTED`（L46046）、00:08:55.980 `finish_reason="tool_calls"`（L46050）、账本对应行 L412（00:08:54，`002本机模型`，prompt=168141，gen=498）；00:09:01.951 `AGENT_ENDED … to=idle`（L46314） |
| 时间戳行缺口 | L45854（00:06:46.432，`AGENT_ENDED … to=idle`）→ L45947（00:08:53.163）idle 127 秒；L46358（00:10:01.975）→ L46359（00:19:23.435）**562 秒零带时间戳行**（00:11–00:18 无任何运行时行） |
| 00:19:23 恢复 | L46469 `RUN_PREPARING … elapsedSinceLastTransitionMs=621841`（≈10 分 22 秒），随后 step 6955（L46580，input_tokens=170029）——与 00:08:53 的 step 6952–6954 序号连续，同一 pid=85180、同一会话 |

即：00:08:18 在日志中**未检出** PTL 压缩链；该窗口内实际出现的只有本机会话的 idle → 新 run → idle → 长 idle → 新 run。无重试计数、无 `RUN_FAILED`、无挂起/关闭标记（唯一 `RUN_FAILED … reason=interceptor-error` 形制仅见于各 PTL 链内，00 时段为 0）。

### C. 账本 00:08:18 本单

账本 L386：`ts=2027-01-01 00:08:18, seq=1157897, model=muse-glimmer-1.5-30b, model_alias=002终端, key=陈翯, fp=31acd3ee, ip=192.168.31.230, prompt=268247, new_prompt=268247, gen=0, gen_ms=94, error=400`，`upstream_error.message="request exceeds the context window: prompt (268247 tokens) leaves no room to answer in the context (262144); requests are never truncated"`。该日 `002终端` 仅此与 L43（00:01:01，prompt=250629，400）两次。

## 账本窗口计数表（`.work/ledger/requests-2027-01-01.jsonl`，安全字段）

| 窗口 | 总行 | 按 alias | LLM 行（带 model_alias） | 错误 |
|---|---|---|---|---|
| 00:08:18–00:19:18（含起点） | 501（L386–L886） | `002终端` 1、`002本机模型` 13、`Qwen3.8-Flash-Next-ISTA_IQ3_S` 39、`(none)` 448（网关 `/comfy/*` 等） | 53 | 400 ×1（即 L386 本单），其余 500 行无 error |
| 00:08:19–00:19:18（严格之后） | 499（L388–L886） | `002终端` **0**、`002本机模型` 13、`Qwen3.8-Flash-Next-ISTA_IQ3_S` 39、`(none)` 447 | 52 | 0 |
| 00:03:18–00:13:18（±5 分钟） | 467（L149–L640） | `002终端` 1、`002本机模型` 31、`Qwen3.8-Flash-Next-ISTA_IQ3_S` 29、`(none)` 406 | 61 | 400 ×1（L386），其余无 error |

窗口内首批 LLM 行（严格之后）：L412 00:08:54 `002本机模型` prompt=168141 gen=498；L416 00:08:56 prompt=169029 gen=549；L418 00:09:00 prompt=169628 gen=168；L471 00:10:07 `Qwen3.8-Flash-Next-ISTA_IQ3_S` prompt=60940 gen=342——均为正常成功调用，与 002终端 400 无续跑关系。

## models.json 交叉核对（脱敏：只报数值与 url，apiKey 仅报存在）

`C:\Users\AI-Space002\.workbuddy\models.json` 共 **2 条**：

| id / name | url | maxInputTokens | maxOutputTokens | maxAllowedSize |
|---|---|---|---|---|
| `5090-Qwen3.8-flash-next-iq3_s` | `http://[2408:8207:60ad:6cb0:706b:f65c:1fb2:4b01]:8000/v1` | —（未声明） | —（未声明） | —（未声明） |
| `002本机模型` | `http://127.0.0.1:8080/v1/chat/completions` | 262144 | **16384** | 229376 |

- `hy4.1-flash`：**在 models.json 中不存在**（全文检索 0 命中）；它是 getModel 行中的 `default-marked` 云端默认标记，非本机登记条目，其输出上限不在本机任何文件中声明——002 侧无法给出该默认模型的 maxOutputTokens 数值。
- `002本机模型` 上限 16384 < 24000；故若 24,000 出自本机登记条目直发，应与 models.json 声明冲突。结合 §5 的历史先例，更可能的解释是客户端请求侧显式 max_tokens 或摘要走云端默认，而非条目声明。
- `002终端` 在 `models.json` 与仓内 `config.json` 中均无条目/别名定义（config.json 全文检索 `002终端` 0 命中）；其别名来源不在本次核查面内，不作推断。

## 24,000 归属：倾向 (i)，但 (ii) 非必需解释

- **机制证据支持 (i)**：本机 7 条已见压缩链（WS-old 7 次 `Summary Agent succeeded` + WS 1 次 + MAIN 1 次）无一例外经 `cli`（auto）→ `hy4.1-flash`；若 000 侧客户端为同一 5.14.2 代码路径，其 PTL 摘要同样应走云端默认——但这是**机制推断**，000 侧该单的实际解析行在 000 侧日志，本次未见。
- **反向先例削弱「24,000 只能是未登记/云端」**：`requests-2026-12-31.jsonl` 中 `gen=24000` 共 7 次（全日 `gen>=24000` 仅此 7 次，均为恰好 24000）：`002终端` L673（00:07:56，prompt=79612，gen=24000，gen_ms=274047）；`002本机模型` L3788（01:09:18）、L23598（08:30:56）、L25869（09:11:45）、L27082（09:30:17）、L35536（12:21:28）、L36736（12:42:22）。即 24,000 曾经本机代理以两个本机别名实发，与 `002本机模型` models.json 的 16384 声明不一致——说明 `gen` 上限实际受客户端请求 max_tokens 支配，而非条目声明。2027-01-01 全日（复跑时点）`gen>=24000` 为 0 次。
- **000 所述数值对不上 002 账本**：限定于 2027-01-01 00:08:42–00:08:43 窗口——窗口内无 `prompt=298408` / `prompt=99233` 的行，00:08:42 唯一行是网关 `/comfy/queue` 行（L404，seq=1157915），00:08:43 无行；`gen=24000` 在 2026-12-31 有 7 次（见上条），均不在该窗口。故 002 侧不能把 000 的 24,000 归入本账本任何条目，也不能排除其在 000 侧引擎/代理之外的记账口径。

## 未决 / 推断区分

**已坐实（本机证据直接给出）：**

- 本机所有 PTL 链摘要解析：`cli`（auto）→ `hy4.1-flash`；`contextSummary` 仅 MCP 注册出现；getModel 行无 url/maxOutputTokens。
- `hy4.1-flash` 不在 models.json；`002本机模型` maxOutputTokens=16384。
- 00:08:18（L386）是远程客户端 `002终端` 的 400，非本机 WorkBuddy 会话；本机会话日志 00 时段零 PTL 链。
- 本机会话 00:08:18 后「无跟进」= idle 等待下一次输入（状态机 elapsed 计数 + 562 秒零日志缺口 + step 连续 + 同 pid 恢复）；不是重试耗尽（无 ptlRetryCount / RUN_FAILED）。
- 002终端 在 00:08:19–00:19:18 及该日其后（复跑时点）零命中代理；代理整体在该窗口正常服务其他别名。

**推断（机制外推，未直接观测）：**

- 000 侧客户端若走同一 5.14.2 PTL 代码路径，其摘要应同样解析为 hy4.1-flash（倾向 (i)）；000 侧 24,000 出自云端默认摘要模型的可能性高于「未登记本机条目」。
- 002终端 远程客户端 00:08:18 后无二次命中的原因（等待用户输入 / 放弃 / 其客户端版本差异）无法由 002 侧日志与账本区分。

**未决（需 000 侧材料）：**

- 000 侧 `00:08:42 prompt 298,408 → 00:08:43 99,233 进 / 24,000 出` 的客户端日志（PTL 后 getModel 解析行）与该 24,000 的实际归属条目。
- `002终端` 别名的定义来源（models.json / config.json 均无）。
- `hy4.1-flash` 云端默认模型的输出上限数值（本机任何文件均未声明）。

## 附：检索方法

- 日志：对 WS-old、WS、MAIN 三件按正则 `[PTL]`、`[Compact]`、`Summary Agent succeeded`、`Compression complete`、`COMPACT_ENDED`、`ptlRetryCount`、`contextSummary`、`AgentManager.getModel` 全量检索，并按时间戳前缀过滤；00:03:18–00:13:18 与 00:08:18–00:19:18 窗口按时间戳逐行复核（含 >45 秒时间戳缺口检测）。
- 账本：按 `ts` 窗口解析 JSONL，`model_alias` 分组计数，只提取 ts/seq/alias/model/prompt/gen/error/ip/fp/key（键标签）等安全字段；窗口计数复跑两次一致。
- models.json：只提取 id/name/url/max* 数值，apiKey 字段仅确认存在性，未读取值。

# 平台缺陷报障（v2）：上下文压缩撞输出上限被截断仍判成功，失败原样重发致超窗 400 循环

- 状态：**未发**（外发交接件规范审查通过前不得外发）
- 日期：2026-12-29
- 版本：v2，取代 v1；v1 原件保留未改（2592 字节，sha256 `ee8caf4f72cf7cd3bef99ce54d15d82e4f50f41c8d7b271fbbd6a3c5bdcfbab5`）
- 收件人：WorkBuddy 平台方（单一收件人；实际投递由用户转发）
- 出具：token-ledger-proxy 项目（本机 8080 网关 + 8787 推理引擎）
- 外发门（外发席登记，最终值以 QA 审查报告为准）：
  - outbound_type: `report`
  - claims: 见 QA 内容审计与主张表（`.collab/audits/` 本轮审查报告）
  - fact_review: 见 QA 内容审计报告
  - commitment_review: 见 QA 承诺审查报告
  - authorization: `human:主理用户`（常设，授权记录引 `OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 勘误注 · 2026-12-29）
  - send_channel: `approved_send`（仅授权语义；实际投递由用户执行）
- 证据锚点（内部元数据，**不随件外发**）：
  - 台账原文：`data/requests-2026-12-28.jsonl`（6 条 `leaves no room to answer`）、`data/requests-2026-12-29.jsonl`（13 条；主理人 12:30 现算）
  - 引擎拒绝行新形：`.collab/decisions/收口登记-TK-SERVE-PPEST-20261229-1-20261229.md` 窗后补记 A6 实测（生产 11:23:50 seq 982802 N=337648；合成 11:24:41 N=700152）
  - 引擎拒绝行旧形：`.collab/tickets/TK-SERVE-PPEST-20261229-1.md` §1.1（用户原文两例）
  - 平台日志：`C:\Users\AI-Space002\.workbuddy\logs\2026-12-28\5.13.2__3dd093ac93ba81f4fc7f55d8c2190106.log`（:15242 / :15260 / :15261 / :15270 / :15281 / :15284；12-28 两行 :5644 / :5673）
  - 引擎上限：`GET http://127.0.0.1:8787/health`（2026-12-29 12:36 现读，10 字段全文见正文）
  - 客户端模型配置：`maxInputTokens: 262144`、`maxOutputTokens: 16384`、协议 `openai-responses` 为报障人（客户端侧）提供的配置值；`models.json` 本机私有件本次读取被拒绝共享，未现读复核（见 QA 审计必改 B4；正文已改标「由报障会话所在客户端提供」，不以我方已复核口吻陈述）
  - 变更点（相对 v1）：
    1. v1 的「12-22 起 69 条 / 12-25 21 条 / 12-28 12 条 / 12-29 3 条」经现算不实（12-22—12-27 各日均为 0；12-28 为 6 条、12-29 为 13 条），本版改为现算值 19 条（12-28 6 + 12-29 13；窗口「截至 12-29 12:30 现算」，12:38 复算仍 19 条）；
    2. v1「附」中的本机路径指针行已删除，证据改为正文内嵌原文；
    3. v1「313k→314k 单调上涨」无台账依据，已删除，改为按台账数列实值；
    4. 本版按 QA 事实审计（`QA审计-PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v2-20261229.md`）修订 5 项必改：表 seq 更正、健康检查贴 10 字段全文、旧形照票面摘录、客户端配置改标来源、标题/一句话加客户端侧观察限定。

---

# 拟发正文

## 标题

上下文压缩输出停在输出上限（16,384）仍判「成功」、失败后原样重发，致超窗请求循环被拒（400）——据客户端会话侧观察（详见证据 6）

## 一句话

据客户端会话侧观察（详见证据 6，该三条为客户端侧读数，出具方服务端不可复核）：在「本机模型」（`maxInputTokens: 262144` / `maxOutputTokens: 16384`）配置下，会话上下文接近上限时客户端触发的摘要压缩，输出停在 16,384 tokens 仍被判定成功；随后同一份超窗上下文被反复重发，无退避、无裁剪兜底，请求被后端推理引擎持续 400 拒绝。以下证据均为原文照录（响应体、访问台账、引擎日志、平台日志），不以本机路径或附件指针代替证据本体。

## 环境

- 客户端：WorkBuddy 桌面端 5.13.2（主日志 `5.13.2__3dd093ac93ba81f4fc7f55d8c2190106.log`）
- 模型条目「本机模型」配置（**由报障会话所在客户端提供，供平台方对照客户端侧配置核实**）：`baseURL: http://127.0.0.1:8080/v1`、协议 `openai-responses`、`maxInputTokens: 262144`、`maxOutputTokens: 16384`。其中 `baseURL` 与同机平台日志 `url=http://127.0.0.1:8080/v1/chat/completions` 相符；`maxInputTokens: 262144` 与同机平台日志上下文预算 `budget=262144` 及后端引擎 `max_context: 262144` 相符；另同机日志另一次压缩显示 `maxOutput=32768`，说明该字段随模型条目/会话配置取值，`16384` 一项以报障客户端配置为准。
- 后端推理引擎：模型 `muse-glimmer-1.5-30b`，硬上限 262,144 token。健康检查响应原文（2026-12-29 12:36，`GET /health`）：

  ```json
  {"status": "ok", "max_context": 262144, "model": "muse-glimmer-1.5-30b", "images": true, "api_key": false, "loaded": true, "loading": false, "service": "basalt", "percent": null, "swap": null}
  ```

## 证据 1 · 客户端收到的 400 响应体原文（2026-12-29 11:23:50，prompt 337,648）

```json
{"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (337648 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}
```

## 证据 2 · 网关访问台账原文（完整 JSON 行，逐字节照录）

2026-12-28 18:43:21（本轮超窗的首条）：

```json
{"ts": "2026-12-28 18:43:21", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (295272 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "gen_ms": 94, "new_prompt": 0, "prompt": 0, "cached": 0, "gen": 0, "seq": 910993}
```

2026-12-29 01:50:35（用户报障所指事故时刻）：

```json
{"ts": "2026-12-29 01:50:35", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (351491 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "gen_ms": 93, "new_prompt": 0, "prompt": 0, "cached": 0, "gen": 0, "seq": 933398}
```

2026-12-29 11:23:50（重启后第 3 例，与证据 1 同一条）：

```json
{"ts": "2026-12-29 11:23:50", "src": "proxy", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "ip": "192.168.31.230", "fwd": "192.168.31.1", "model_alias": "002终端", "error": 400, "upstream_error": {"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (337648 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}, "gen_ms": 47, "new_prompt": 0, "prompt": 0, "cached": 0, "gen": 0, "seq": 982802}
```

字段说明：`error: 400` 为网关回给客户端的 HTTP 状态；`upstream_error` 为客户端收到的完整错误体；被拒请求 `prompt/cached/gen` 均为 0（未进入生成，无 usage，故客户端侧显示 token 为 0）；`gen_ms` 为往返耗时（毫秒）；`key`/`fp`/`ip` 为本机内部访问记录中的调用方标签与内网地址，为保持原文可校验未做删改。

## 证据 3 · 2026-12-28 至 12-29 12:30 全部超窗 400 汇总（19 条，每条对应台账一行）

| 日期时间 | 调用方 | 模型别名 | 报文 prompt tokens | 往返 ms | seq |
|---|---|---|---|---|---|
| 12-28 18:43:21 | 陈翯 | 002终端 | 295,272 | 94 | 910993 |
| 12-28 19:42:05 | 陈翯 | 002终端 | 268,158 | 62 | 914173 |
| 12-28 22:47:56 | 机主 | 002本机模型 | 354,044 | 109 | 923740 |
| 12-28 23:26:18 | 陈翯 | 002终端 | 323,997 | 109 | 925548 |
| 12-28 23:34:08 | 陈翯 | 002终端 | 313,803 | 77 | 926002 |
| 12-28 23:41:51 | 陈翯 | 002终端 | 296,973 | 62 | 926585 |
| 12-29 00:01:17 | 机主 | 002本机模型 | 276,939 | 77 | 927973 |
| 12-29 00:02:51 | 陈翯 | 002终端 | 328,588 | 93 | 928053 |
| 12-29 00:39:49 | 陈翯 | 002终端 | 316,460 | 109 | 929892 |
| 12-29 00:57:48 | 陈翯 | 002终端 | 380,208 | 687 | 930732 |
| 12-29 01:20:38 | 陈翯 | 002终端 | 370,355 | 93 | 931846 |
| 12-29 01:40:52 | 陈翯 | 002终端 | 377,767 | 110 | 932862 |
| 12-29 01:50:35 | 陈翯 | 002终端 | 351,491 | 93 | 933398 |
| 12-29 02:00:27 | 陈翯 | 002终端 | 582,905 | 125 | 933903 |
| 12-29 04:56:43 | 陈翯 | 002终端 | 364,223 | 108 | 942635 |
| 12-29 04:57:44 | 陈翯 | 002终端 | 329,996 | 94 | 942674 |
| 12-29 05:40:44 | 陈翯 | 002终端 | 400,097 | 94 | 947361 |
| 12-29 11:23:50 | 陈翯 | 002终端 | 337,648 | 47 | 982802 |
| 12-29 11:34:54 | 陈翯 | 002终端 | 370,297 | 77 | 983459 |

合计 19 次（陈翯 17、机主 2）：12-28 共 6 次（18:43—23:41），12-29 共 13 次（00:01—11:34）；采集窗口截至 12-29 12:30，12:38 复算仍 19 条。全部 19 条 `upstream_error` 的 message 句式逐字相同，仅括号内 token 数不同；全部 19 条 `prompt/cached/gen` 为 0、往返 47–687 ms（多数 47–110 ms），即每次都在进入生成前被拒。

## 证据 4 · 推理引擎拒绝日志原文

旧形（报障时引擎控制台摘录、上报口径修复前；两例，照报障记录原文，未补前缀）：

```
s1 done pp=184732/0c tg=0 end=error
error: engine reported … prompt (295914 tokens) leaves no room to answer in the context (262144); requests are never truncated
```

```
pp=242215/0c   （同型第二例，报文 prompt (394244 tokens)，context 同 262144）
```

说明：摘录未含 `[server] ` 前缀、中段以 `…` 省略；完整打印形制为 `[server] s1 done …` 与 `[server] error: engine reported {e}`（对照证据 4 新形与证据 1 完整措辞）。其中 `pp=184732` 是旧版按「字符数÷4」打的显示估算（184732×4＝738,928 字符），括号内 295,914 是引擎真实 tokenize 计数；真值 > 262,144，拒绝为正确行为。

新形（2026-12-29 04:57 我方升级引擎后，同一类拒绝）：

```
[server] s1 done  pp=337648/0c  ctx=262144  room=-75512  tg=0  end=error
```

`room = 262144 − 8 − 337648 = −75512`（现值=报文真值）。合成对拍样本（1,000,000 字符＝「上下文超窗对拍测试。」×100,000，直发引擎）：报文 `prompt (700152 tokens)`，日志 `[server] s1 done  pp=700152/0c  ctx=262144  room=-438016  tg=0  end=error`，`room = 262144 − 8 − 700152 = −438016`。我方改动仅限日志上报口径，400 判定逻辑未动。

## 证据 5 · 客户端压缩链路日志原文（对照样本）

同版本 5.13.2、本机另一会话，2026-12-29 00:54 的一次压缩（摘要请求走云端模型、输出 6,254 tokens，未撞 16,384 上限，属正常压缩样本）：

```
[2026/12/29 00:54:00.870] [Warning] [pid=57912] [cbc-kw=AGENT_TASK] [shouldCompact] Context-window overflow risk (main): estimatedInput=271239 + maxOutput=128000 = 399239 >= budget=300000 → blocking compaction
[2026/12/29 00:54:01.087] [Info] [pid=57912] [SessionRunStateMachine] transition | sessionId=0015d6d4-4ca7-4fd0-805e-82f5ed822b91 | event=COMPACT_STARTED | from=idle | to=compacting | lifecycle=compacting | busy=true | queueBusy=true | elapsedSinceLastTransitionMs=213 | reason=compact-max-token
[2026/12/29 00:54:01.087] [Info] [pid=57912] [Compact:MaxToken] Main agent compaction started, progress emitted
[2026/12/29 00:54:01.138] [Info] [pid=57912] [cbc-kw=MODEL_REQUEST] [ModelProvider] Sending request: agent=cli, model=deepseek-v4.1-flash, requestId=01a2bd92c0a0700999854f507d9930c4, stream=true, url=https://www.workbuddy.cn/v2/chat/completions
[2026/12/29 00:54:34.126] [Info] [pid=57912] [Compact:MaxToken] Summary Agent succeeded: 6254 estimated tokens
[2026/12/29 00:54:34.137] [Info] [pid=57912] [Compact:MaxToken] Compression complete
```

同版本另一次压缩（2026-12-28 14:26，摘要请求发往「本机模型」`http://127.0.0.1:8080/v1/chat/completions`）：

```
[2026/12/28 14:26:21.935] [Warning] [pid=57912] [cbc-kw=AGENT_TASK] [shouldCompact] Context-window overflow risk (main): estimatedInput=237892 + maxOutput=32768 = 270660 >= budget=262144 → blocking compaction
[2026/12/28 14:26:22.199] [Info] [pid=57912] [cbc-kw=MODEL_REQUEST] [ModelProvider] Sending request: agent=cli, model=custom-local:002本机模型, requestId=01a2bb541f637dd096884cc73b865155, stream=true, url=http://127.0.0.1:8080/v1/chat/completions
```

两相对照可见：压缩链路以 `Summary Agent succeeded: <n> estimated tokens` + `Compression complete` 为成功判据；正常样本只到 6,254 tokens 便收尾，而「本机模型」配置下 `maxOutputTokens: 16384`。

## 证据 6 · 客户端侧观察（出具方服务端不可复核，具名列出）

以下三条为使用「本机模型」的客户端会话侧的读数与行为观察，出具方（网关/引擎侧）无法读取客户端会话内部计数，列此仅供平台方对照客户端日志核实，**不作为我方已证实事实**：

1. 摘要压缩调用共 19 次，其中 16 次输出 token 数恰为 16,384（与报障人所述配置 `maxOutputTokens: 16384` 相等），即摘要输出被输出上限截断。
2. 被截断的压缩仍被判为「成功」（对照证据 5 的成功判据，未见长度校验）。
3. 压缩失败或截断后，客户端未做退避与裁剪，把同一份超窗上下文反复原样重发，形成证据 2/3 的 400 循环。

服务端可复核的对应后果只有一条：证据 3 所列 19 次超窗拒绝，每次在 47–687 ms 内被拒、无生成（usage 为 0）。

## 诉求（建议）

1. 压缩输出截断检测：`finish_reason=length` 或输出 token 数等于 `maxOutputTokens` 时，不得判定压缩成功。
2. 压缩成功判定增加「确实缩短」校验：压缩后上下文 token 数须小于压缩前，否则视为失败。
3. 压缩失败后的重试增加退避与裁剪/兜底策略，不得原样重发；重试次数封顶并给出可见报错。

## 边界与说明

- 后端引擎每次 400 拒绝均为正确行为（硬上限 262,144，超限拒收、不截断；证据 1/4 已列），不是缺陷。
- 我方已修的是引擎拒绝路径的日志上报口径（2026-12-29 04:57 起生效）：拒绝行 `pp` 报真实 tokenize 计数并附 `ctx=262144 room=<负差值>`；此前旧版 `pp` 为「字符数÷4」估算（证据 4 旧形）。判定逻辑未改。
- 证据 6 的三条计数与判定为客户端侧观察，出具方不可复核，已具名标注。
- 「环境」段客户端模型条目配置由报障会话所在客户端提供；`maxOutputTokens: 16384` 与协议 `openai-responses` 两项，出具方（服务端）未读取客户端配置文件、未独立复核（同机日志另见 `maxOutput=32768` 与 `/v1/chat/completions` 调用形制），供平台方对照客户端配置核实。
- 本件为缺陷报障（report），非承诺件；所述诉求为改进建议，不构成对平台方行为的任何既有事实主张。

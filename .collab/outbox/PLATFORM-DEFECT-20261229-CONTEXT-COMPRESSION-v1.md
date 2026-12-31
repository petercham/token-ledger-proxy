# 平台缺陷报障：上下文压缩撞输出上限仍判"成功"，失败原样重发致 prompt 单调膨胀

- 日期：2026-12-29
- 报障人：token-ledger-proxy 项目（本机 8080 网关 + 8787 引擎）
- 状态：待用户转发；为我方出件，非本仓库代码

## 一句话

会话上下文接近上限时客户端触发摘要压缩，但摘要输出恰好撞 maxOutputTokens=16,384 被硬截断，平台仍判"压缩成功"，随后把同一份超窗上下文原样重发、无退避无裁剪兜底，导致 prompt 从 313k 单调涨到 314k，请求被后端引擎连续 400 拒绝（每次 0.04 秒退回，未生成）。

## 环境

- WorkBuddy 桌面端（主日志 `5.13.2__3dd093ac93ba81f4fc7f55d8c2190106.log`，2026-12-28）
- 「本机模型」配置：`http://127.0.0.1:8080/v1`、协议 `openai-responses`、`maxInputTokens: 262144`、`maxOutputTokens: 16384`
- 后端引擎硬上限 262,144 token，超限即拒

## 现象与证据

1. **19 次压缩里 16 次输出恰好 16,384 tokens**（与该配置 maxOutputTokens 相等）→ 摘要被硬截断。
2. **截断了却仍判"压缩成功"** → 疑似只认 HTTP 200，不校验摘要是否完整/是否真的缩短上下文。
3. **失败后原样重发**：无退避、无裁剪兜底 → prompt 长度单调上涨（313k → 314k）。
4. 引擎日志同一秒两条（12-29 凌晨）：

   ```
   s1 done pp=184732/0c tg=0 end=error
   error: engine reported ... prompt (295914 tokens) leaves no room to answer in the context (262144); requests are never truncated
   ```

   同型第二处（00:20:31）：`pp=242215/0c` / `prompt (394244 tokens)`。
   其中 `pp` 是引擎的字符÷4 估算值，括号里是真实 tokenize 计数；真值超 262,144，引擎拒绝是正确行为。
5. 本地网关台账 `data/requests-*.jsonl` 同句式 400 累计：12-22 起 69 条；其中 12-25 单日 21 条、12-28 12 条、12-29 3 条（台账字段 `upstream_error` 均为 `request exceeds the context window`）。

## 诉求

1. 压缩输出截断检测：`finish_reason=length` 或输出 token 数 == maxOutputTokens 时不得判成功。
2. 压缩成功判定加"确实缩短"校验：压缩后上下文 token 数须小于压缩前。
3. 失败重试加退避与裁剪兜底，不得原样重发；重试次数封顶。

## 附

- 我方已同步修引擎侧上报口径：拒绝路径的 `pp` 标 `est` 或报真实计数＋上限差值；400 判定逻辑不动。
- 本机可查证据：`data/usage-report-2026-12-28.md`、`data/requests-2026-12-28.jsonl`、`data/requests-2026-12-29.jsonl`。

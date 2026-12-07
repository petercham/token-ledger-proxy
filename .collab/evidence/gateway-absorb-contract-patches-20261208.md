# 契约补丁移交反代网关吸收（交接件）

- 日期：2026-12-08
- 状态：待网关面立案吸收；吸收完成前生产引擎继续带补丁跑（0.5.5+patch），吸收完成后的新 fork（0.7.1 线）不再保留这些补丁。
- 裁定依据（用户 2026-12-08）："③在新的 fork 中不再保留，打包提交给反代网关吸收，将来逐步过渡成我们只维护反代网关和引擎之间的契约的形式，大家各自独立维护各自的领域。"
- 源仓：`C:\Work\Projects\basalt-fork` main（相对上游 v0.5.5 的补丁），本文档逐笔给出行为规格 + 测试断言 + 网关侧落点建议。

## 总则

- 这些补丁全部住在 serve 层（Python HTTP 前端），不碰引擎内核——所以网关侧用纯 HTTP 改写/报错合成即可等价实现，不需要引擎配合。
- 网关位置：`C:\Work\Projects\token-ledger-proxy\gateway\collector_proxy.py`（rev17m）。
- 过渡纪律：网关侧每吸收一条，验证 NAS 面无感后，下一个引擎换窗批次里撤对应引擎补丁。一次只动一边，绝不双实现同时生效（幂等冲突：如网关 clamp 过 max_tokens 后引擎又 clamp 一次是良性，但报错文案路径只允许一处合成）。

---

## A. context-fit：max_tokens 自动贴合余量（5d005b8a）

**引擎现行为（补丁后）**：prompt + max_tokens 超出上下文窗口时，不再 400，而是把 max_tokens 缩短到 `context - prompt - CTX_SLACK(8)` 后照常服务。上游缺省是硬 400（`--fit-max-tokens` 上游 off，我们翻成 on）。
**动机**：NAS/客户端习惯把 max_tokens 顶满全窗口（Strata 训练出的习惯），换后端后撞 400 墙（上游 issue #460）。
**网关落点建议**：对话请求转发前无法预知引擎侧 token 数——两种做法：
  1. （推荐）不改请求，改为"400 重写重发"：捕获引擎 400（见 B 的判别关键词），按报错里回传的 prompt/context 数字重算 max_tokens 单发重放。引擎报错文本含精确数字（见下），可解析。
  2. 或继续让引擎补丁做 clamp（这条最后撤，风险最低）。
**验收断言**（源自 serve/tests/test_context_overflow.py）：
- 超窗请求最终 200 且 completion 上限 = 余量；
- `prompt + max_new + 8 > context` 为超窗判据（CTX_SLACK=8）。

## B. Anthropic 风格溢出报错文案（13e3a7b1 + df51fc + b8ce6f94）

**行为规格**：`/v1/messages` 超窗 400 的 `error.message` 以 Anthropic 原句开头（关键词合同，Claude Code 系按文案决定行为）：
- 仅 prompt 超窗：`prompt is too long: N tokens > M maximum`
- prompt+max_tokens 超窗：`input length and `max_tokens` exceed context limit: N + M > C`
- 其后接 Basalt 自己的说明句；OpenAI/Responses 路径文案不变。
**测试钉死**（test_context_overflow.py 摘录）：
- status 400、`application/json`；
- message 含 `"exceeds the context window"`、`"prompt (N tokens)"`；
- 关键词判别：`budget is None or prompt > CTX - CTX_SLACK - 1` → 期望 "prompt is too long"，否则期望 "input length and `max_tokens` exceed context limit"；
- OpenAI 路径：`error.code == "context_length_exceeded"`、`error.param == "input"`。
**网关落点建议**：网关按状态码+文本关键词判别溢出 400 后**原样透传**即可（引擎 0.7.1 原生文案不是 Anthropic 句式——所以网关需要"文案合成层"：从引擎 400 文本解析出 N/M/C 数字，重新按上述句式合成，再按请求是 /v1/messages 还是 /v1/chat/completions 选形态）。这是本交接件里网关侧工作量最大的一块。

## C. Responses 形态溢出形状（b8ce6f94）

**行为规格**：`/v1/responses` 的溢出错误体形状钉死为 `{"error": {...}}` Responses 形状（非 OpenAI chat 形状）。网关合成层须同样区分三种 API 形态（messages / chat / responses）。

## D. max_tokens 被缩短时记日志（4f6c8ac6）

**行为规格**：clamp 发生时在服务端日志记一行（原值→新值）。网关吸收后由网关台账记（collector 已有逐请求记录，加一个 `fit` 字段即可）。NAS 不消费此条，纯可观测性。

## E. 单模型容忍：未知模型名不 404（47559998）

**行为规格**：引擎只挂一个模型时，任何非空 model 名都由该模型服务；响应里 `model` 字段回**服务模型真名**（不回请求名）。多模型保持严格 404（名字是路由键）。缺失/空/null 名仍 404，且 404 体按各 API 自身形状。
**测试钉死**（test_model_name.py 摘录）：
- 任意名 → 200，响应 `"model": "<ALIAS>"`，不回显请求名（`assertNotIn("gpt-x")`）；
- 空名 → 404：Anthropic 形 `{"type":"error","error":{...}}`、OpenAI 形 `{"error":{...}}`。
**网关落点建议**：网关侧一行即可——转发前若 `engine_capacity==1`/单模型声明，把 model 字段改写成引擎声明的 alias（或干脆透传+捕获 404 后重写为单模型服务）。注意响应 model 字段回真名这一条 NAS 已依赖。

## F. STATS 门控：BASALT_CONSOLE_STATS=1 才发 STATS（00c3209b）

**行为规格**：serve 层只在环境变量 `BASALT_CONSOLE_STATS=1` 时向控制台/管道发 STATS 行。我们靠它控制台账数据面（网关从引擎 stdout 读 STATS 记账，不想发的批次关掉）。
**网关落点建议**：这条**不是 HTTP 契约**，是进程管道契约，网关吸收形态不同——若 0.7.1 的 STATS/日志格式变化，网关台账改从 `/metrics` 或 HTTP 响应 usage 字段取数后，这条补丁自然作废。**优先级：升 0.7.1 时先验证网关台账对新版本 usage/metrics 的取数是否完整，完整则此补丁直接弃，不用吸收。**

---

## 撤销顺序建议（换窗批次）

1. F（STATS）——升 0.7.1 时直接验证弃用，零吸收成本。
2. E（单模型名）——网关一行改写即可吸收，先做。
3. D（clamp 日志）——随 A 吸收。
4. A+B+C（context-fit + 三形态报错合同）——网关合成层成套做，NAS 回归通过后再撤引擎侧。

## 给网关面的回归清单（吸收完成的定义）

对 NAS 面（经网关）跑：
- 超窗请求 ×3 形态（messages/chat/responses）：messages 形态文案含 Anthropic 两句式关键词；chat 形态 code=context_length_exceeded；responses 形态形状钉死；
- fit 场景：max_tokens 顶满 → 200 且用量上限=余量；
- 任意 model 名 → 200 且 model 回真名；空名 → 对应形态 404；
- 台账：fit 事件在 /v1/ledger 可见 fit 标记。

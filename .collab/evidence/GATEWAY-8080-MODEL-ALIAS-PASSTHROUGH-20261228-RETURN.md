# 回流件：GATEWAY-8080-MODEL-ALIAS-PASSTHROUGH-20261228

- 回流类型：**完成**
- 调查席：alias-passthrough-invest（只读调查席）
- 证据件：`.collab/evidence/GATEWAY-8080-MODEL-ALIAS-PASSTHROUGH-20261228.md`
- 性质：纯只读——未改任何代码/配置/日志，未杀进程、未重启、未提交、未发任何探针请求；仅新建本回流件与证据件两文件。

## 一、做了什么

1. **转发路径 model 处理逐行锚定**：通读 `gateway/collector_proxy.py` do_POST（:2678-2953）顶闸/对话腿、`_pass_post`（:2598-2677）、`_gate_relay`（:2306-2348）、`_gate_dispatch`（:2350-2465）、do_GET（:2955-3136）兜底 relay；核 `gateway/keyauth.py` 鉴权面；全仓 `gateway/` grep `model`/`alias`/映射表；核 `config.json` 全 40 键（无 model 映射键）。
2. **日志取证**：`data/requests-2026-12-{21..28}.jsonl`、`gate-events-2026-12-{26,27,28}.jsonl`、`rejects-2026-12-{26,27,28}.jsonl` 全量解析统计；定位 2026-12-28 10:18:11（陈翯）与 10:33:57（机主）两条 400 行及同秒成功对照、±10 分钟窗口 232 行分布、近七日 400 明细（58 行）与 12 月全量基线（167143 LLM 行 / error 887）。
3. **台账 model 记录面**：核 `rec["model"]` 双轨来源（请求体初值 :2806 → 响应覆盖 :2898-2899）与 `/ledger-*` 读数面（:3052-3086）。
4. **引擎侧只读定位**：`C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json`（单模型 alias）+ `runtime/basalt-v0.10.0-windows-x64/serve/` 的 `handler.py:768-786` 单模型兜底、`router.py:200-202` multi 判定、`router.py:242-257` service_for、`handler.py:832-838` ValueError→400、`handler_chat.py:33-84` 校验面。
5. **挂账核查**：`git grep "002终端"`（排除 data/）零命中；`.collab/tickets/` 无 model 别名/透传相关票；git log 别名提交均为 Comfy/过渡别名面。

## 二、锚点

- 网关零映射：`collector_proxy.py:2738-2804`（转发组装与 `urlreq.Request(up, data=body)`，model 未读未改）、`:2753-2759` 与 `:2833-2844`（唯一两处 body 改写，均不触 model）、`keyauth.py:384-413`（auth_ok_decide 只看 key）、`:2692-2698`（401 落行才读 model）。
- 台账双轨：`collector_proxy.py:2806`（请求体初值）、`:2898-2899`（响应覆盖）、`:2902-2903`（HTTPError 记码不落体）。
- 呈报时刻：`requests-2026-12-28.jsonl` seq 881341（10:18:11，陈翯 fp 31acd3ee，`002终端`，400，77ms）与 seq 882167（10:33:57，机主 fp 514c6a7e，`002本机模型`，400，78ms）；同秒各有 muse 成功行；`gate-events` 同秒 admitted 行 seq 95878/95879、96031/96032。
- 引擎兜底：`Basalt/.../serve/handler.py:775-779`（单模型未知非空 model 兜底 shown()）、`router.py:200-202`（multi）、`handler_pages.py:138-149`（缺失/空白 → 404）、`handler.py:832-838`（ValueError → 400）。
- 统计：12-22~12-28 `error:400` 别名行 58 行（12-28: 4）；12-26 gate-events 9130 行 100% 别名、成功行 final model 100% `muse-glimmer-1.5-30b`。

## 三、未证项

1. **400 的确切上游错误报文**：网关只记 `error` 码、不落上游错误体；引擎日志正文未读。须受控复现或引擎日志另票取证——这是区分「请求体其他字段校验失败」与「引擎状态类 400」的唯一缺口。
2. **间歇性成因**：同别名同 fp 同日既有成功又有 400，单看 model 无法解释；请求体未留存，未证。
3. **`/v1/messages`、`/v1/responses` 面**：无 gate-events 覆盖、无 400 样本，间歇性未证（代码面同为透传）。
4. **Strata 旧档期（12-04~12-13）400 成因**：未定位 Strata 源码，未证。
5. 取证时点快照：data/ 仍在追加，今日计数为 10:46 左右读数，后续行可能增加。

## 四、风险

- **结论边界**：已定谳「网关零映射零校验 + 错误在引擎校验层 + 非 model 名称匹配层」，但 400 触发字段未定谳；若据本件直接在网关加 model 校验/映射，射程可能错（引擎单模型兜底本可服务任意非空别名，400 与别名字符串本身无关）。
- **台账误读风险**：按 `requests` final model 统计会掩盖别名流量（成功行被引擎响应改写），别名流量面须以 `gate-events.model` 统计；400 行 model 保留别名、token 全零，不污染 token 统计。
- **本次零写入风险**：未触代码/配置/日志/进程；证据件与回流件为新建文件，未提交（提交权归主理人）。

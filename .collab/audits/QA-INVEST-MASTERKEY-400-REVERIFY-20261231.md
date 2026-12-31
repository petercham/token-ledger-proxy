# QA 复验：机主 key HTTP 400 排查件订正闭合复验

MASTERKEY-400-REVERIFY: PASS

- 复验席：QA 席（masterkey400-reverify），独立现读复验，未改任何代码/配置/账本/报告，未重启进程，未回显明文凭据（只用 fp）。
- 复验对象：订正后报告 `.collab/audits/INVEST-MASTERKEY-400-20261231.md`（164 行）；QA 上轮结论件 `.collab/audits/QA-INVEST-MASTERKEY-400-20261231.md`（FAIL-带必改 2 条）。
- 复验口径：逐条核对订正闭合，不采信架构席自报行号；源码现读 `gateway/collector_proxy.py`（`_send_fixed(` 全枚举 24 处 + 全仓 `return 400`/`send_response(4xx|5xx)` 检索）；不重新复算账本数字（上轮独立复算已通过）。
- 结论：必改 1、必改 2 均闭合，全文零残留过宽/不严表述。必改条数：0。

## 一、必改 1 复验：本地 400 产点清单与「对话中继路径无本地 400」收窄

### 1.1 八处产点行号与源码现读逐一吻合

| 报告清单行 | 函数 | 报告行号 | 源码现读 | 触发条件 | 发出点 |
|---|---|---|---|---|---|
| :84 | `_ledger_page`（`/ledger-recent`） | :1705 | `return 400, {"ok": False, "error": "limit must be an integer"}` | `limit` 非整数（int() 抛 TypeError/ValueError） | do_GET `_send_fixed(status, ...)` :3419（经 `_ledger_recent_payload` :1829–1832 委派 `_ledger_page`） |
| :85 | `_ledger_page` | :1713 | `return 400, {"ok": False, "error": "before must be an integer byte offset"}` | `before` 非整数字节偏移 | 同上 :3419 |
| :86 | `_ledger_rejects_page`（`/ledger-rejects`） | :1849 | `return 400, {"ok": False, "error": "limit must be an integer"}` | `limit` 非整数 | do_GET `_send_fixed(status, ...)` :3428 |
| :87 | `_ledger_rejects_page` | :1857 | `return 400, {"ok": False, "error": "before must be an integer byte offset"}` | `before` 非整数字节偏移 | 同上 :3428 |
| :88 | `_metering_exit_payload`（`/ledger-metering`） | :1983 | `return 400, {"ok": False, "error": "shape_error: stream must be one of requests, rejects"}` | `stream` 非 `requests`/`rejects` | do_GET `_send_fixed(status, ...)` :3449 |
| :89 | `_metering_exit_payload` | :1991 | `return 400, {"ok": False, "error": "shape_error: since must be an integer byte offset"}` | `since` 非整数字节偏移 | 同上 :3449 |
| :90 | `_metering_exit_payload` | :1994 | `return 400, {"ok": False, "error": "shape_error: since must be an integer byte offset"}` | `since` 为负数 | 同上 :3449 |
| :91 | `_metering_exit_payload` | :1997 | `return 400, {"ok": False, "error": "shape_error: file must be a YYYY-MM-DD day key"}` | `file` 非 `YYYY-MM-DD` 日键 | 同上 :3449 |

- 全仓 `return 400` 检索恰 8 处，全部在上表函数内，无第九处；报告「共 8 处」计数与现读一致。
- 发出点 :3419/:3428/:3449 均为 do_GET 的 `_send_fixed(status, ...)`（变量 status），上游/门 handler 透传类发送点（:2574/:2581/:2631/:2648/:2857/:2905/:2914/:2917/:3193/:3295/:3482/:3489）与本地 400 发出点区分明确：前者 `resp.status`/`e.code` 上游声明状态透传，后者 `status` 来自只读面校验函数。报告 §2.1 行 72–78 与附录行 155 枚举与 `_send_fixed(` 全枚举（24 处）现读逐点吻合（含 §2.1 行 76 门处理器 502 :2589/:2609/:2627/:2641/:2701/:2706、主路兜底 502 :3302、do_POST 401 :2957、do_GET 401 :3387，另 :2925 对话面异常兜底 502 现读存在，不影响 400 定谳）。

### 1.2 对话中继路径无本地 400 产点的源码支撑

- 对话中继路径（do_POST 主路 / do_GET 透传 / 门分发）本地自产状态码现读枚举仅：401（鉴权顶闸 :2957/:3387）与 502（上游不可达/处理器异常/主路兜底 :2589/:2609/:2627/:2641/:2701/:2706/:2925/:3302/:3496），无字面量 `_send_fixed(4xx/5xx)` 其他产点；全仓 `send_response(4xx|5xx)` 检索仅 :3496 的 502。
- 其余发送点全部为上游/门 handler 声明状态的透传（`resp.status`、`e.code`、门 `resp.get("status")`），400 只经引擎 `urlerr.HTTPError` 透传（如 :3295 `self._send_fixed(e.code, e.headers, data)`、:2581/:2905/:2917 同形），本地代码无任何对话路径 `return 400`。
- 报告 §1.4（行 66）、§2.1 标题与正文（行 70/78）、§2.3 判据 (b)（行 104）均已收窄为「对话中继路径无本地 400 产点」并明示「本地 400 仅只读账本/计量面参数校验」，附录行 155 同步补变量 status 透传点与只读面 400 八处。

### 1.3 全文残留检索

- 对订正后报告全文 grep：`从不产 400`、`本地无 400`、`网关本地从不`、`_send_fixed\(4` 无命中；`无本地 400`/`对话中继路径无本地 400` 命中（行 66/70/78/104）均为收窄后的正确表述；`本地 400 产点` 命中（行 80）为清单引入句。零残留过宽表述。
- 订正记录行 163 对必改 1 的改动位置描述（§2.1 标题与正文、§1.4、§2.3 判据 (b) 三处收窄 + §2.1 补 8 处清单 + 附录枚举条）与报告实际行位逐条相符。

## 二、必改 2 复验：error 字段表述订正

- §1.1 表头（行 13）现为「无 error 键（成功）」，「error==None（成功）」已消除；表内前日机主行（行 17）现为「另 3 行无 model_alias，无 error 键」，「error 亦 None」已消除。
- §1.1 注（行 20）现为「成功行无 `error` 键（显式 `error:null` 行数为 0，两日全量复核）；带 `error` 键的行 error 取值仅 400（两日合计 46 行，当日 15 + 前日 31）…」，「error 取值集合只有 None 与 400」已消除；全文 grep `error==None`、`error.*None` 无命中（`error==400` 命中行 13/24/59 系「error 等于 400」计数口径，语义正确，不属必改 2 范围）。
- 订正记录行 164 对必改 2 的三处改动描述（表头、§1.1 注、前日机主行）与实际行位逐条相符，计数数值不变声明与表内数值一致（2,311 / 1,762 无 error 键行数、上轮复算通过）。

## 三、结论

- 必改 1（漏报本地 400 产点）：8 处产点函数名、return 400 行号、触发条件、发出点与源码现读逐一吻合；对话中继路径无本地 400 有发送点全枚举支撑；全文零残留过宽表述；订正记录与实际改动一致。
- 必改 2（error 字段表述）：三处改写逐行确认，零残留；订正记录与实际改动一致。
- 账本数字未在本轮复算（按复验任务口径，上轮 QA 独立复算已通过）。
- 结论：MASTERKEY-400-REVERIFY: PASS，必改 0 条。

# 回流件 TK-RESP-LEDGER-20261229-1：/v1/responses 并入 chat 主路施工

- 票 ID：TK-RESP-LEDGER-20261229-1
- 席位 ID：resp-ledger-eng（工程师席 · 执行权席位）
- 实例 ID：resp-ledger-eng（一票一新鲜实例 · 本刻唯一在席）
- 回流态：**完成**
- 施工基线：`git HEAD = 9958094`（**未提交、未 push**——入链由主理人另裁）
- 规格源（现读全文）：票 `.collab/tickets/TK-RESP-LEDGER-20261229-1.md`（34,700 B / 243 行 / sha256 `0e632fc3364a5e512c6e52db1b9da8467d45eb453660feb5c961028e28351c56`，修订 1）＋ QA 复审件 `QA复审-TK-RESP-LEDGER-20261229-1-20261229.md`（判词「通过——可施工，必补 0 条」）＋ QA 审计件 `QA审计-TK-RESP-LEDGER-20261229-1-20261229.md`
- 施工前基线哈希（现读，与复审件逐字一致）：`gateway/collector_proxy.py` 3638 行 `40405069e733c5be9db9af14f083e27563733b7a21ef117c875197f6c27c7841`；`tests/selftest_proxy.py` 3901 行 `ac6ae20bfcf77e1810bd4e45206dd711080d0ac358f9977ea5baeb612c73b7a7`
- 施工后哈希：`gateway/collector_proxy.py` 3694 行 `09cb4332d1422179174156ca81ba628af88a4045e22f1f0990b41bcd80bf12f2`；`tests/selftest_proxy.py` 4354 行 `252be5002251cd7682e025b99161aceb6a26165c4a1e0715ec2afc3f908caffd`
- 两件行尾/编码：noBOM＋全 CRLF（裸 LF 计数 0），与既有编码守卫面一致
- 写域纪律：仅改 `gateway/collector_proxy.py` 与 `tests/selftest_proxy.py` 两件；无 commit / 无 push / 未重启 8080 / 未动任何进程·宿主·引擎 / 未碰 `config.json` / 未发真实请求（测试册自带临时端口 18787·18080 与临时 ledger 目录）/ `.collab/` 只增不删

---

## ① 改动清单（与票 §3.2 M1-M8 / §3.4 随修逐条核销）

### 1.1 `gateway/collector_proxy.py`（3638 → 3694 行，+65 / −9）

| 票位 | 落点行号（施工后现读） | 实测内容 |
|---|---|---|
| **M1** | **:2931** | `if path not in ("/v1/chat/completions", "/v1/messages", "/v1/responses"):`（分流元组扩一枚） |
| **M2** | **:2948** | `kind = "anthropic" if path.startswith("/v1/messages") else ("responses" if path == "/v1/responses" else "openai")`（闭集 `{openai,anthropic,responses}`） |
| **M3** | **:2981** | `elif key and kind in ("openai", "responses"):`（`upstream_key_env` Bearer 兜底头与 chat 对等；:2977-2979 客户端自带 Authorization 优先，未动） |
| **M4-a** | **:2110-2136** | 新增纯函数 `usage_from_responses(obj)`（紧邻 `usage_from_anthropic` 之后）：`resp`/`hold`/`u`/`det` 四行统一容器规则逐字照票 §二-②；`model = hold.get("model")`（O-8）；`failed` 三态 `"response.failed"` / `"upstream_stream_error"` / `""`（O-2）；非 dict 安全（`not isinstance(obj, dict)` 直返零值） |
| **M4-b** | **:2161-2162** ＋ **:2171-2172** | `usage_from_sse` 内 `anthropic`/`else` 二分改三分（`elif kind == "responses": got = usage_from_responses(obj)`，签名未变）＋合并行 `if got.get("failed"): out["failed"] = got["failed"]` |
| **M4-c** | **:3176-3178** | 非流式 JSON 分支 :3124 区改三分支调用同一纯函数（`anthropic` / `responses` / 其余 openai） |
| **M5** | **:3047-3048** | `if kind == "responses": rec["route"] = path`（**仅** responses 行加键；`path` = `self.path.split("?",1)[0]`；chat/messages 行零新键） |
| **M6** | **:3185-3186** | `if kind == "responses" and got.get("failed") and not rec.get("error"): rec["error"] = got["failed"]`（落在 :3187 `for k in ("prompt","cached","gen"):` 之前 · `if resp.status == 200:` 块内） |
| **M7** | **:296** | `GATEWAY_VERSION = "rev18a"`（`rev17z`→`rev18a`；注释内追加本票 bump 归因，**不含**任何禁写字面） |
| **M8-a** | **:3-9** | 模块 docstring：端点枚举补 `/v1/responses`（:3）＋新增 3 行 usage 读法/`route`/字节零改说明（:7-9） |
| **M8-b** | **:2806-2809** | `_pass_post` 首行下插入 4 行注释：`/v1/responses` 自分流进主路 → 本分支不可达＝死腿（代码零改，删除另票） |
| **M8-c** | **:2834-2837** | `:2788-2792` "known boundary ②" 注追加 4 行：boundary ② **CLOSED**，本分支成死腿、body 零改 |
| **M8-d** | **:2926-2930** ＋ **:2947** | 分流点归因注释（5 行）＋ `return self._pass_post(body)` 行尾注（`/v1/responses` 不再到此） |

**显式禁改（负向清单，逐条复核）**：:2968 `if kind == "openai" and _retry_config(cfg):`（入口改写门）／:2990 `force_include_usage … and kind == "openai" …`（stream_options 补键）／:3065 `if ((_absorb or (kind == "openai" and _retry_config(cfg)))`（400 预读）／:3095 `and kind == "openai" and _retry_config(cfg):`（重试判定）——**四处代码门全部未扩至 responses**（T9 首条钉）；`_pass_post` 旧 responses fit 分支（现 :2838-2881）**代码零改**（`git diff -U0` 该段仅注释行变更）；闸段、anthropic synth（:3225，仍 `kind == "anthropic"`）、`_forward_headers` / `_gate_account` / `_ledger_page` / `_pump` / `_start_chunked` / `_send_fixed` 零改；`config.json` / `config.json.example` 零改（本票零新增配置键）。

### 1.2 `tests/selftest_proxy.py`（3901 → 4354 行，+467 / −14）

| 面 | 落点行号 | 内容 |
|---|---|---|
| responses fixture 常量 | **:139-176** | `RESPJSON_BYTES`（非流式 response 对象，usage 顶层、`cached_tokens:100`）、`_resp_ev()`、`RESP_SSE_CREATED/DELTA/COMPLETED`、`RESP_SSE_BLOCKS`（completed 侧 `cached_tokens:111`）、`RESP_SSE_FAILED_BLOCKS`、`RESP_SSE_ERROR_BLOCKS` |
| `_sse_raw` | **:369-384** | FakeUpstream 原生 `event:`/`data:` 分块写腿（逐块 `_chunk`＋0.05s 间隔，尾随 0-chunk） |
| 新 case 族 | **:427-446** | `_RESP_CASES = ("respjson","respsse","respsse_failed","respsse_error","resphold")`，自计 SEEN（含 `"hold"` 标记供 `seen_holds()` 识别 `resphold`） |
| `_settle_ledger` | **:595-608** | 逐字形制照票 §3.4-2（排空助手，紧邻 `ledger()` 之后） |
| **T5 臂** | **:1641-1725** | gate stage（cfg2：`max_inflight=1` / `queue_beat_s=0.4` / `gate_wait_s=1.0`）：`resphold` 占槽 → `/v1/responses?case=respsse` 流式请求入队 → `: ping` → 释放 → 收口断言 |
| **T1/T2/T3/T4a/T4b/T6-default/T7a/T7b/T7c/T9 臂** | **:2292-2519** | 十二枚新 `rec()`（含 T9 静态钉；见 §②） |
| **C 段重写（B2）** | **:2651-2682** | `chatsynth` → `_settle_ledger` 取快照 → `respnative` → `respfit200` → `ledger(min_rows=rows_before+2)`；断言 `+2`、两行均 `route=/v1/responses` 且无 `kind`、**多重集**（不按下标）：恰一行 `error==400`/`prompt==gen==0`，恰一行 `prompt==321 gen==87 cached==0 model=="fake-model" fit=={...}`；失败文案改「boundary ② closed」 |
| **T6 absorb=ON 臂** | **:2684-2700** | C 段两行成果再断言：客户端 200 逐字节、`respfit200` 上游命中 2 次、行含四键 `fit` 且无 `error` |
| 版本针 ①（`rev17n` 键/`_psrc`） | **:2549** | `'GATEWAY_VERSION = "rev18'`；`"rev17m": _psrc.count("rev17m")` 断 0 保留 |
| 版本针 ②（`revfam`/`_asrc`） | **:3145** | `'GATEWAY_VERSION = "rev18'`；`rev17p/rev17o/rev17n` 三枚 0 针保留 |
| 版本针 ③（`_kneed`） | **:3694** ＋ **:3705-3706** | 增键 `"rev18a": _asrc.count('"rev18a"')`；断言改 `rev17y==0 and rev17z==0 and rev18a==1` |
| 版本针 ④（`_vneed`） | **:4259** ＋ **:4262** | 增键 `"rev18a": _wsrc.count('"rev18a"')`、`fam` 改 `rev18`；断言 `rev17y==0 and rev17z==0 and rev18a==1 and fam==1` |

**§3.4 其余项**：§3.4-3（`:2830/:2845` `_pass_post branch` 注释文案）**未改**（票面「可随改」，断言本体与语义均无需动，留原文避免无谓 diff）；§3.4-4 其余既有臂零放宽零删除；§3.4-5 未改 `tests/selftest_qryledger.py`、未改任何 ANCHOR。

**abc 观察项顺手对齐**：
- **O-R1**：`rev17n` 裸字面已纳入机械钉（T9 臂 `b17n==0`，施工后实测 0；`rev17m` 实测 0），白纸约束「新注释不写版本号」全程遵守。
- **O-R2**：`grep -n 'kind == "openai"'` 现命中 7 行＝**代码门 4 处（:2968 / :2990 / :3065 / :3095，全部未扩）＋注释 3 行（:933 / :2960 / :3099）**；票面 T9 所载 `:929/:2910/:3047` 系施工前读数，M 系插入后整体平移，本件按现读登记；原 :2931 已按 M3 改为 `kind in ("openai","responses")` 退出 grep 现场（实测 1 处，:2981）。
- **O-R3**：票 §二-② 所引 `if got.get("model"): rec["model"] = got["model"]` 施工前实为 :3136-3137、**施工后现读 :3192-3193**（M 系插入后平移）。

---

## ② T1-T10 逐项读数（自验实跑，`python tests/selftest_proxy.py` 后读）

| T | 判据 | 自验读数 | 判 |
|---|---|---|---|
| **T1** | 非流式入账 | `RESP-LEDGER T1` PASS：`status=200 client_bytes_equal=True row={'src':'proxy','route':'/v1/responses','model':'fake-model','key':'Selftest User','fp':'086e5f5c','prompt':321,'cached':100,'gen':87,'new_prompt':221,'gen_ms':2,'seq':59}`、`error`/`kind` 缺位、`upstream_seen=1`、`request_bytes_unchanged=True` | PASS |
| **T2** | 流式入账 + 零 `stream_options` | `RESP-LEDGER T2` PASS：`status=200 client_bytes_equal=True`（== 三块 SSE 拼接）、`row={'route','model':'fake-model','prompt':321,'cached':111,'gen':87,'gen_ms':164,'decode_tok_s':530.5}` 无 `error`、`upstream_seen=1`（delta）、`stream_options_injected=False` | PASS |
| **T3** | 400 透传＋入账（absorb 缺省） | `RESP-LEDGER T3` PASS：`status=400 bytes_equal=True`（== `RESP400(FIT_SENTENCE)` 四键原样）、`row={'route':'/v1/responses','error':400,'prompt':0,'gen':0}`、`no_fit_synth_retry=[]`、`upstream_error_keys=['code','message','param','type']`（顶层仅 `error`）、`hits_delta=1` | PASS |
| **T4a** | 流内 `response.failed` | `RESP-LEDGER T4a` PASS：`status=200 bytes_equal=True`、`row={'route','error':'response.failed','prompt':0,'gen':0}` | PASS |
| **T4b** | 流内 `event: error`（O-2） | `RESP-LEDGER T4b` PASS：`status=200 bytes_equal=True`、`row={'route','error':'upstream_stream_error','prompt':0,'gen':0}` | PASS |
| **T5** | 过同一闸 | `RESP-LEDGER T5` PASS：`queued={'route':'/v1/responses','event':'queued','stream':True,'limit':1,'inflight_at_decision':1}`、`released={'event':'released','forced':False,'heartbeats':1,'waited_ms':410}`、`pings=1`、`st(status_lines=1,data_frames=3,timeout=False)`、`waited_row={'route','queue_wait_ms':410,'prompt':321,'cached':111,'gen':87}`、`pinned_row={'route','prompt':321,'gen':87}`、`hold_status=200`、`final={'inflight':0,'queued':0}` | PASS |
| **T6-缺省** | absorb 键缺位 | `RESP-LEDGER T6 (absorb key absent)` PASS：`status=400 bytes_equal=True`（`RESP400(PATCH_SENTENCE)`）、`row={'route','error':400,'prompt':0,'gen':0}` 无 `fit`、`hits_delta=1`（零重放） | PASS |
| **T6-开态** | absorb=true | `RESP-LEDGER T6 (absorb flag ON)` PASS：`hits=2`、`body_equal=True`、`row={'route','prompt':321,'cached':0,'gen':87,'model':'fake-model','fit':{'from':70000,'to':62136,'prompt':200000,'context':262144}}` 无 `error` | PASS |
| **T7a** | build_report 计数 | `RESP-LEDGER T7a` PASS：`req_row=True`（`| 请求数 | 1（失败 0） |`）、`models_row=True`（`| fake-model | 1 | 87 |`）、`key_row=True`（`| Selftest User | 1 | 87 | 321 |`）、md 1077 字符 | PASS |
| **T7b** | 无 route 过滤（静态） | `RESP-LEDGER T7b` PASS：`html_report_route_lines=0`、`monitor_route_filters=0`、`monitor_r_route_uses=6`；`daily_report_route_lines` 恰 1 行＝既有注释 `Recorder routes each row to its own ts day…`（非 key 引用，见 §④-3） | PASS |
| **T7c** | `/ledger-recent` 含该行 | `RESP-LEDGER T7c` PASS：`status=200 total=64 rows=64 responses_rows=8`，命中行 `route=="/v1/responses"` 且无 `kind` | PASS |
| **T9** | 静态钉 | `RESP-LEDGER T9` PASS：`counts={'gate_alias':1,'gate_usage':1,'gate_read':1,'gate_retry':1,'m3_bearer':1,'ver18a':1,'ver17x':0,'q17y':0,'q17z':0,'q18a':1,'b17m':0,'b17n':0}`、`gate_prefixes=['/comfy','/facade/status']`（不含 `/v1`） | PASS |
| **T8** | 零回归（四命令） | 见 §③ | PASS（口径见 §④-1） |
| **T10** | 写域复核 | `git diff --name-only` 仅本票两件 + 7 件**施工前即 M**的他人旧改；禁改面逐个零命中（`reporting/` `monitor/` `docs/` `config*.json` `gateway/keyauth.py` `gateway/plugins/**` `tests/selftest_qryledger.py`） | PASS |

**B2（C 段）实测读数**：`INTK-0080 C` PASS：`ledger_rows 71->73`、`new=[{'route':'/v1/responses','error':400,'prompt':0,'cached':0,'gen':0,'model':'m','fit':None}, {'route':'/v1/responses','error':None,'prompt':321,'cached':0,'gen':87,'model':'fake-model','fit':{'from':70000,'to':62136,'prompt':200000,'context':262144}}]`、`chat_400_bytes_equal=True no_code_param_injected=True responses_400_bytes_equal=True responses_fit_status=200`。

---

## ③ 先验 / 后验读数（四命令，本席独立实跑）

| 命令 | 先验（施工前，HEAD 9958094 工作区） | 后验（施工后） | 判 |
|---|---|---|---|
| `python tests/selftest_proxy.py` | **123/124 PASS**，FAILED：`keydist ③-7 …`（1 枚） | **135/136 PASS**，FAILED：`keydist ③-7 …`（同 1 枚）——连跑两遍读数逐字相同 | 新红 0；臂数 +12 |
| `python tests/selftest_daily_report.py` | 20/20 PASS | 20/20 PASS | 零变 |
| `python tests/selftest_qryledger.py` | 12/15 PASS，FAILED：`F-3c`, `F-6c`, `F-6d` | 12/15 PASS，FAILED：`F-3c`, `F-6c`, `F-6d` | 零新增红 |
| `python tests/selftest_monitor.py` | 106/106 PASS | 106/106 PASS | 零变 |

- **`selftest_qryledger` 失败名集逐字相等（B3 收窄口径达标）**：先验与后验 `FAILED:` 整行 sha256 均 `bc6620ce0c0148084e671bf5c583df220a7882baf307d7e9b57846541cfef745`（逐字相等），失败集 ⊆ `{F-3c, F-6c, F-6d}`，PASS ≥ 12/15。
- **臂集差集（先/后逐枚对拍，忽略 detail）**：新增 12 枚（`RESP-LEDGER T5 / T1 / T2 / T3 / T4a / T4b / T6(键缺位) / T7a / T7b / T7c / T9 / T6(开态)`）＋ 1 枚**改名**（`INTK-0080 C`，按 B2 重写）；**无任何既有臂翻转状态**（`status changed = []`）。
- **absorb 族与闸族既有臂**：`INTK-0080 A / A-5 / B / C2 / A-2`、`gate:*` 全族（含 `gate:gate-events queued line visible while still queued`、`gate:gate_wait_s expiry forwards`、`gate:fifo order preserved`、`gate:non-chat never gated` 等）全 PASS。
- **跑后 `git status`**：与跑前逐字相同（`tests/selftest_proxy.py` 与 `gateway/collector_proxy.py` 为本票改动，另 7 件为先验既存 M，零新增未跟踪文件）。

---

## ④ 残余风险与边界登记

1. **`selftest_proxy.py` 先验既有红 1 枚（非本票致因、非本票写域）**：`keydist ③-7` 编码守卫——`MANIFEST.md` 现为 **LF（无 CRLF）**，该文件自 `c86d176`（PREVIEW 收口）后未动、HEAD 本体即红；`MANIFEST.md` **不在本票写域**，未触碰。⇒ T8 的「`selftest_proxy` 全量 PASS」按现状口径落地为「**除该枚先验红外零新增红**（先验 123/124 → 后验 135/136，红名集逐字相同）」，本件如实登记，未掩红、未改守卫、未改 `MANIFEST.md`。
2. **T1 的 `key==KEY` 落地形制**：测试 cfg 带 `key_labels: {KEY_FP: "Selftest User"}`，故行内 `key` 值是配置标签 `Selftest User`、指纹在 `fp`（`086e5f5c` == `KEY_FP`）。⇒ 断言按 `key == KEY_LABEL and fp == KEY_FP` 双夹落定（等价面：本枚 key 的身份两键齐证）。属断言形制落地，非行为偏差。
3. **T7b 的「grep 零命中」实测修正**：`reporting/daily_report.py` 全文件含 `route` 一词 **1 处**，为 :71 既有注释（`Recorder routes each row to its own ts day`，非 JSON 键引用，施工前即存在）；`html_report.py` 0 处。⇒ 静态钉断言「零 **route 键** 引用（`"route"` / `'route'` / `['route']`）＋ html_report 零命中＋ monitor 零 `filter(...route...)`」，并把该注释行原文打进 detail 以便 QA 复核；未改 `reporting/*`（禁改写域）。
4. **上上游命中计数一律用 delta**：`case=respsse` 在 T5（gate stage）已打过 1 次、`respnative`/`respfit200`/`patchresp` 在本票多处臂使用，故 T2/T3/T6/T4 系臂采用 `SEEN` 切片或 `upstream_hits()` 前后差（读数见 §② `upstream_seen=1` / `hits_delta=1` / `hits=2`），不用绝对值，避免臂间耦合。
5. **T5 时序余量（非阻断，登记）**：gate stage `gate_wait_s=1.0`；T5 在 `: ping`（≈0.41s）到达后即释放占槽，实测 `waited_ms=410`、`forced=False`、`heartbeats=1`、`inflight_at_decision=1`、终态 `inflight=0/queued=0`。若宿主极端卡顿使释放晚于 1.0s，闸会 `forced` 过期放行（`inflight` 刻意超额＝既有语义）→ 该臂会**响亮翻红**而非静默错判；本机连跑两遍均 PASS。
6. **`_pass_post` 死腿保留**：`/v1/responses` 分支代码零改（只加不可达注释），删除留独立清理票；`absorb_engine_contract` 缺省语义零变（A-5 臂原样 PASS）。
7. **T8 白纸（O-3）**：502/连接异常路径「恰一行」由构造保证（`self.recorder.write(rec)` 全函数唯一写点在 :3266、`try/finally` 内单点），与 chat/messages 同源；本票未另设臂（票面已登记）。
8. **未触项复核**：`config.json` / `config.json.example` 零改动（本票零配置键）；`gateway/keyauth.py`、`gate_registry.py`、`gateway/plugins/**`、`reporting/*`、`monitor/*`、`docs/`、`.archive/`、`tests/selftest_qryledger.py` 全部零 diff；`gate_registry` 在册前缀仍 `{"/comfy","/facade/status"}`（T9 实测）。
9. **部署面**：`GATEWAY_VERSION` 自报需重启 8080 才可见；重启/灰度**不在本票**（未重启、未杀任何进程），由主理人另裁。
10. **投递前对账义务**：本件未引用 claim-commitment-governance 技能 `templates/claim-register.md` 任何实例表内主张（自查：全件为施工读数与落点登记，无外引 claim 登记表）⇒ 该项不触发；本件不构成对外承诺面。

---

## ⑤ 交回主理人的短读数

- 改动文件与规模：`gateway/collector_proxy.py` 3638→3694 行（+65/−9）；`tests/selftest_proxy.py` 3901→4354 行（+467/−14）。`git diff --stat`（本票两件）：`2 files changed, 532 insertions(+), 23 deletions(-)`。
- T 读数汇总：T1/T2/T3/T4a/T4b/T5/T6(缺省)/T6(开态)/T7a/T7b/T7c/T9 **12 枚新臂全 PASS**；C 段（B2）重写 PASS（`71->73` 两行多重集断言）；T8 四命令：proxy 135/136（先验 123/124，唯一红 `keydist ③-7` 为先验既有）、daily_report 20/20、qryledger 12/15（失败集逐字同先验 ⊆ {F-3c,F-6c,F-6d}）、monitor 106/106；T10 写域零越界。
- 未提交、未 push、未重启 8080。

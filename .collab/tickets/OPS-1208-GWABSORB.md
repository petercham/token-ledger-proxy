# OPS-1208-GWABSORB 网关吸收 Basalt 引擎契约补丁六案（维护票·微档·rev bump 票·起草席＝架构席）

## 票头（登记区）

- 票 ID：`OPS-1208-GWABSORB`
- 票名：/monitor 之外另一面＝反代网关吸收 Basalt serve 层契约补丁 A~F（context-fit 重放／Anthropic 溢出文案合成／Responses 形状与形态选择／台账 fit 字段／单模型容忍换窗验证／STATS 门控换窗验证）——网关侧纯 HTTP 改写，引擎零配合
- 票型：**维护票（微档·rev bump＝GATEWAY_VERSION rev17m→rev17n）**——契约迁移吸收票（用户 2026-12-08 裁定：Basalt fork 完全还原上游，serve 层补丁移交本网关吸收，过渡为「只维护网关↔引擎契约、各自独立维护各自领域」）
- 来源＝人类输入 INTK-0080（已登记）＋裁定 DEC-HOST-20261208-GWABSORB（`.collab/decisions/DECISIONS.md` :25-29 现读在册，含用户原话 ⟦③在新的 fork 中不再保留，打包提交给反代网关吸收，将来逐步过渡成我们只维护反代网关和引擎之间的契约的形式，大家各自独立维护各自的领域。⟧）；交接件原件＝`.collab/evidence/gateway-absorb-contract-patches-20261208.md`（sha256[:16]＝`2429650ff0a78ac4`，本席当轮 `sha256sum` 实跑一致；六补丁行为规格＋测试钉死＋落点建议＋撤销顺序＋回归清单全在件内，本票①②③按它展开）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`1e74a15`（`git rev-parse --short HEAD`；主理指令所述 `192f150`＝rev17m 代码笔，`1e74a15`＝其后 INTK-0080 立案登记笔，本票基线取 HEAD 现值）；`git status --porcelain`＝**0**；`wc -l gateway/collector_proxy.py`＝**1343**（与主理锚一致）；`GATEWAY_VERSION = "rev17m"`（:88 现读）。基线五套（当轮实跑）：selftest_proxy **45/45**（主理指令写 46＝rev17l 退役 gate-follow 后两枚随退，现跑 45 为准）、selftest_gateway_status **15/18 在岗红**（GS-2/GS-4/GS-5 三枚红＝rev17m `engine_live` 键面既成漂移未同步测试，**非本票责任，归因照登，修复归属见 H-3**）、selftest_monitor **79/79**、selftest_registry **6/6**、selftest_daily_report **15/15**。编码守卫现跑：collector_proxy.py／selftest_proxy.py／config.template.json／MANIFEST.md＝noBOM＋全 CRLF；**CHANGELOG.md＝带 BOM＋全 CRLF（既有态，本票改动须保持 BOM 在场不删）**。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿）→ **v2**（按主理 H-2 裁定修订：chat 溢出错误体改网关合成注入；本席同步登记 ②-0-7 前提勘正——「NAS 今天已见 chat code 字段」经真机＋源码双重证伪）→ **v3**（用户硬裁 DEC-HOST-20261208-NAS-CONTRACT-FROZEN＝H-2 注入指示撤回、NAS 契约面禁触、三形态一律 fork 现态字节对等——票面回退 v1 合成口径，勘正 ②-0-7 被硬裁背书；H-2 判定行按裁定史入册）→ **v4**（按主理更正令：①/准入自查升格引用用户硬裁原话；②-0-7 补 fork 实码 grep 行号钉死；③ 增「三形态错误体字段闭集对等」硬闸锁一枚，主套预期 52→53）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**5**（gateway/collector_proxy.py、tests/selftest_proxy.py、config.template.json、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **对外契约变化面已裁**：NAS↔网关面**零变化（用户硬裁冻结·原话入册）**——用户 2026-12-08 原话＝⟦确定当前修改，一定不要触碰和 NAS 的契约面⟧（DEC-HOST-20261208-NAS-CONTRACT-FROZEN）＝合成/重放/透传结果**字段闭集与 fork 现态相等（不多不少）**。本票目标＝把今天 fork+patch 引擎向 NAS 呈现的既有行为（fit 照常服务／Anthropic 句式溢出文案／Responses 形状／单模型容忍）原样搬进网关；网关↔引擎面按 v0.7.1 原生形状走。/health、/capabilities、/gateway/status、/monitor* 、ext.json 键面零动；新增面＝config 新键 `absorb_engine_contract`（缺省 false＝行为零变，开/关属部署态而非代码面）＋台账 rec 新可选字段 `fit`（JSONL 增字段，消费端 NAS 不读台账该字段＝交接件 D 案原文「NAS 不消费此条」）。
2. **口径已裁**：用户 2026-12-08 对答口径在册＝状态码 400 透传零合成；B/C 锁的是 error.message 文案关键词合同（Claude Code 系按 message 字符串匹配决定重试/压缩，Anthropic 无溢出专用 code）；实现优先确定性字段映射、无结构化字段才允许文本正则兜底——本席②-0 源码实证 v0.7.1 **无结构化 N/M/C 字段**（正则枝按该口径激活，且为钉死句法非启发式）。机制细节属技法面＝本席 A-x 自裁。候裁 3 枚（H-1/H-2/H-3，见候裁单列）。
3. **可机械验收**：③＝闭集核验＋静态锁（verbatim＋计数）＋行为锁（假上游三形态溢出/重放/兜底/pass-through 逐枚）＋主套＋回归对基线（含在岗红套如实登记不恶化）＋编码锁＋版本钉 rev17n。
4. **不触真源与邻面**：`monitor/**`、`reporting/**`、`gateway/` 其余四件、`config.json`（本机不入仓）、`data/**`、`logs/**`、四邻测试套零触碰；在岗 8080/8787 不触（selftest 走 throwaway 端口沿例）。

### 影响面分析必答栏

- 装载面变化：collector_proxy.py 增合成/重放函数组＋do_POST HTTPError 分支一处＋_pass_post responses 枝一处＋`import re`；config.template.json 增一键；重启＝**主理候窗部署**（在岗 8080 换 rev17n 须重启，票④注明）。
- 用户会话面变化（flag 开＝换窗后）：NAS 无感——fit 请求由 400 变 200（＝今天 fork 补丁在场时的既有体验保持）、messages 溢出文案 Anthropic 句式在场（＝今天体验保持）。flag 关＝字节级零变化（透传沿例）。
- 反例枚举（明确不影响面）：①flag 关态全部行为——判据＝吸收代码路径唯一入口＝`_absorb_on` 布尔闸，③-3 行为锁「flag off 三形态 400 字节等透传」钉死；②非溢出 400（畸形体／坏参数）——判据＝锚句 miss 即 None＝透传（A-2 fail-open），③-3 垃圾 400 锁钉；③patch 态引擎＋flag 开误配双跑——patch 态 messages 文案已 Anthropic 句式打头，锚句（上游原句打头）不中＝不合成＝天然防双实现，登记于 A-5；④流式转发节奏/SSE 头/Content-Length——合成与重放只发生在引擎 400 未发客户端前（`responded`＝False 面），既有「upstream 401/500 passes through」「SSE headers before upstream finishes」「mid-stream failure no 2nd response」锁保持；⑤gate 语义——重放在同闸位内完成，不二次 acquire/release，gate 锁面保持。

---

## 票体四字段（自包含）

### ① 目标

把 Basalt fork serve 层六条契约补丁吸收进反代网关，使 fork 完全还原 v0.7.1 后 NAS 面合同不变：**A** context-fit（超窗＋max_tokens 可缩＝网关捕获引擎 400→按报错数字重算 max_tokens→单发重放→照常 200，限单发防环）；**B** Anthropic 溢出文案合成（仅 /v1/messages：按钉死句法把上游原句转写为 Anthropic 两句式关键词＋原句拼接，形状 `{"error":{"type":"invalid_request_error","message":…}}` 与 fork 现态逐字对等）；**C** 三形态形状选择（messages 合成／chat 透传＝fork 现态无 code/param 不注水（硬裁在册）／responses 原生形状透传＋fit 重放枝）；**D** 台账 rec 加 `fit` 字段（from/to/prompt/context）＋stdout 一行贴合日志（对等 fork shortening_note 可观测性）；**E/F 换窗验证条款**（源码实证 v0.7.1 已原生 E、网关零消费 F＝零施工，验证项入换窗回归＝③-9）。撤销顺序 **F→E→D→A+B+C**、一次只动一边、绝不双实现同时生效（机制化＝config 缺省 off 闸，见 A-5；引擎补丁撤除归 Basalt 工作面换窗批次，本票不越面）。

### ② 规格

#### ②-0 取证必答栏（起草席当轮源码直读实证·`C:\Work\Projects\basalt-fork` git 现读）

1. **v0.7.1（还原目标）溢出 400 响应体真实形状**（`git show v0.7.1:serve/...` 现读）：
   - 源头＝`serve/prompt.py` 两枚裸 `ValueError`（无结构化字段、无专用类）：
     - room 句（prompt 独吞窗口）：`request exceeds the context window: prompt ({N} tokens) leaves no room to answer in the context ({C}); requests are never truncated`；
     - fit 句（prompt+max_tokens 超窗）：`request exceeds the context window: prompt ({N} tokens) + max tokens ({M}) exceeds the context ({C}); requests are never truncated. Send a smaller max_tokens (at most {R} here), or start the server with --fit-max-tokens (or set "fit-max-tokens": true in the "engine" section or a model entry of the --config file) to shorten it to the room left`——**R＝C-CTX_SLACK-N 已由引擎算好回传**（`max(0, room)`），网关无需自算即得重放值。
   - 渲染层：chat/messages 溢出走 handler 外层 `except ValueError` → `400 {"error":{"type":"invalid_request_error","message":<原句>}}`——**chat 无 code 字段**；responses 走 `_responses` 内层捕获 → `ResponsesError(str(e),"input","context_length_exceeded" if "context" in str(e) else None)` → `{"error":{"message":…,"type":"invalid_request_error","param":"input","code":"context_length_exceeded"}}`——**responses 原生带结构化 code/param**。
   - **结论（用户口径落定）**：三形态均**无结构化 N/M/C 数字字段**（responses 只有 code/param），数字只在两句钉死上游句式内＝「文本正则解析数字」枝按口径激活；该枝非启发式＝对 v0.7.1 钉死句法的锚定解析（锚 miss＝不合成不重放＝原样透传 fail-open，A-2）。字段映射枝＝responses code/param 原生形状走透传。
   - `CTX_SLACK = 8` 钉于 prompt.py（"the engine rejects prompt + max_new + 8 > context"）；超窗判据＝`prompt + max_new + 8 > context`（交接件 A 案一致）。
2. **fork 现态（NAS 今天所见＝本票合同目标）**：`git show main:serve/handler.py` :942-943 ＝ `except ContextOverflow as e: raise ValueError(e.anthropic_text())`——messages 溢出 message＝Anthropic 句 + `"; "` + 上游原句；关键词选择规则（prompt.py anthropic_text verbatim 语义）＝`max_new is None or N > C - 8 - 1` → `prompt is too long: {N} tokens > {C-9} maximum`；否则 → ``input length and `max_tokens` exceed context limit: {N} + {M} > {C-8}``。外层渲染＝`{"error":{"type":"invalid_request_error","message":…}}`（**messages 路径 fork 也用该 wrapper，非 Anthropic `{"type":"error"}` 壳**——fork 钉死测试 `body["error"]["message"]` 坐实）。合成层逐字对等此形状（＝NAS 无感定义＝对等 fork 现态，不对等「理论 Anthropic」）。
3. **E 案 v0.7.1 原生在场**（`git show v0.7.1:serve/handler.py` do_POST 段现读）：`if self.svc is None and not router.multi and isinstance(requested, str) and requested.strip(): self.svc = router.shown()`＋注释「#456 …The reply names the served model, never the requested one」＋`self.svc.request_ctx.model = self.svc.model  # always the served name`；空名/缺名→`_unknown_model`＝anthropic `{"type":"error","error":{"type":"not_found_error","message":…}}`／其余 `responses_error_body(…, code="model_not_found")`——fork 补丁 47559998 语义已被上游吸收（merge-base 校验：fork 补丁笔不在 v0.7.1，但同源功能块 v0.7.1 在场）＝**E 零网关施工，换窗验证条款**。
4. **F 案网关零消费**：`grep STATS gateway/*.py`＝**0**（rev17l 起引擎读数走 /metrics，:500-560 段在册；usage 从响应体/SSE 取，:1050-1079 现读）＝STATS 管道行断供不影响台账＝**F 零施工，换窗验证条款（台账 usage 取数完整＝③-9 第④项）**。
5. **网关落点锚（本席当轮现读 collector_proxy.py）**：`:945`＝`if path not in ("/v1/chat/completions","/v1/messages"): return self._pass_post(body)`（**/v1/responses 现走 _pass_post 透传无台账行**）；`:951-955` req_obj 已解析；`:971-977` 请求体改写先例（force_include_usage：改 req_obj→`json.dumps` 重编码，Content-Length 由 urlopen 依 data 重发——`_HOP_HEADERS` :94 含 content-length＝转发头不带陈旧 CL，实证）；`:1018-1027` urlopen 起点；`:1082-1091` HTTPError 现样透传（`responded` False 时 `_send_fixed(e.code, e.headers, data)`）＝**A/B 拦截窗＝该透传之前且 responded＝False 内**；`:1084-1085` responded True 时只 close_connection（gate 心跳已发面的边界，见④）；`:1020/:1109` rec 构造与 `recorder.write`；`:759-768 _clean_headers`、`:815-830 _send_fixed`（精确 Content-Length 纪律在场）；imports :54-67 **无 `re`**（S-1 须补）。
6. **基线漂移登记**：proxy 45（指令 46＝rev17l 退役随退）；gateway_status 15/18 三红（GS-2 行键闭集／GS-4 engine slots available／GS-5 键闭集＝rev17m engine_live 未同步）——本票闭集不含 gateway_status 测试与其键面，验收按「对基线不恶化」口径＋H-3 归属呈报。
7. **H-2 前提勘正（修票轮 v2 现跑实证·登记在册；v4 补 grep 行号钉死）**：主理 H-2 裁定理由「chat 形态 code 字段＝NAS 今天经网关已见」经两路证伪——
   - ①真机直测（v2 修票轮在岗 8080＝patch 态引擎实跑）：giant-prompt chat 溢出 400 体＝`{"error": {"type": "invalid_request_error", "message": "request exceeds the context window: prompt (500052 tokens) leaves no room to answer in the context (262144); requests are never truncated"}}`＝**无 code/param**；
   - ②源码（v4 按更正令补行号，`git show main:...` 现读）：`serve/tests/test_context_overflow.py` 全文 grep 命中＝仅 :72-73 两行（`body["error"]["code"] == "context_length_exceeded"`／`body["error"]["param"] == "input"`），其落点＝该循环内 `if path == "/v1/responses":` 分支专属（仅 responses 形态断言）；`serve/handler.py` grep `context_length_exceeded` 命中＝:780/:791/:880 三处，全在 `_responses`/`_responses_prepare` 路径（chat/messages 溢出走外层 `except ValueError` → wrapper 无 code）；测试用例表 APIS 三路径共用断言面亦无 chat 形态 code 断言。
   - **＝chat 形态该字段今天不存在**（交接件回归清单该枚系对清单作用域的误读，与 H-2 裁定同源）。该勘正与用户硬裁 DEC-HOST-20261208-NAS-CONTRACT-FROZEN 同构（硬裁＝「交接件摘录与 fork 实码冲突时以 fork 实码为准，差异归因登记」＝本行兑现；H-2 注入指示被撤回；主理归因更正笔 `447f4ab` 同口径在册）。票面终态口径＝三形态一律 fork 现态字节对等：messages 仅 message 字段合成、chat 纯透传（不注水 code/param）、responses 原生透传＋fit 重放。

#### ②-1 声明闭集（本票唯一可写仓内面）

```
gateway/collector_proxy.py                 (S-1 函数组＋S-2 do_POST 枝＋S-3 _pass_post responses 枝＋GATEWAY_VERSION→rev17n)
tests/selftest_proxy.py                    (S-4 新增行为锁组＋静态锁；既有断言零改动)
config.template.json                       (S-5 新键 absorb_engine_contract 缺省 false)
CHANGELOG.md                               (S-6 rev17n 登记节·保持既有 BOM)
MANIFEST.md                                (S-6 第二节同拍登记)
.collab/tickets/OPS-1208-GWABSORB.md       (本票本体，登记面，不计施工验收 diff 面)
```

其余全部零触碰，含：`monitor/**`、`gateway/ledger_watchdog.py`、`gateway/switch_proxy.py`、`gateway/paths.py`、`gateway/watchdog-*`、`config.json`（本机不入仓，flag 置 true 属主理换窗部署动作）、`reporting/**`、`data/**`、`logs/**`、`docs/**`、`tests/` 其余套、`README.md`、`INSTALL.md`、`.collab/drafts/**`、`.collab/decisions/**`、`C:\Work\Projects\basalt-fork\**`（他仓零触＝「一次只动一边」物理面）。

#### ②-2 禁动面

- 转发契约红线（主理硬约束转录）：不改上游响应节奏；SSE 头只发一次（`responded` 语义零动）；Content-Length 纪律（_send_fixed 精确 CL 零改）。合成/重放只发生在「引擎 400 未发客户端前」＝`responded == False` 且 `gate_headers_sent == False` 面；重放限单发（一请求最多一次重放，二次 400 即落透传/合成终态，无第三发）。
- gate 语义零动：不增删 acquire/release；重放在同闸位内进行。
- 台账既有字段语义零动：CANON_INT 兜底、model 回写、error 记账、queue_wait_ms 等零改；`fit` 为新增可选字段。
- 既有测试锁零改动：selftest_proxy 45 枚逐名保持（含 401/500 透传、SSE 时序、断连记账、gate 组、port-preflight 组）；只新增不重排。
- 不改引擎面：不向引擎发新查询、不读引擎进程面、不依赖 fork 补丁在场。

#### ②-3 逐条施工规格

**S-1 模块级函数组（插入位＝`usage_from_sse` 之后、class 区之前；imports 补 `re`）**：

```
_CTX_SLACK = 8                     # pinned cross-repo constant (basalt v0.7.1 serve/prompt.py)
_ROOM_RE = re.compile(r"^request exceeds the context window: prompt \((\d+) tokens\) leaves no room to answer in the context (\d+);")
_FIT_RE = re.compile(r"^request exceeds the context window: prompt \((\d+) tokens\) \+ max tokens \((\d+)\) exceeds the context (\d+); requests are never truncated\. Send a smaller max_tokens \(at most (\d+) here\)")

def _overflow_plan(err_body, path, req_obj):
    # err_body=引擎 400 原始字节；json 取 error.message（取不到＝None）
    # 返回 None（锚 miss＝透传）｜("fit", n, m, c, room)（_FIT_RE 中且 room>=1 且 req_obj 有该形态 int max 字段且现值>room）
    #          ｜("synth", n, m_or_None, c)（_ROOM_RE，或 _FIT_RE 但 room==0／无 max 字段可改＝不可修＝只文案）

def _anthropic_overflow(n, c, m, orig):
    # 逐字复刻 fork anthropic_text：
    #   m is None or n > c - _CTX_SLACK - 1 -> f"prompt is too long: {n} tokens > {c - _CTX_SLACK - 1} maximum; {orig}"
    #   else -> f"input length and `max_tokens` exceed context limit: {n} + {m} > {c - _CTX_SLACK}; {orig}"

def _fit_rewrite(req_obj, path, room):
    # chat: "max_completion_tokens"(int 在场) 否则 "max_tokens"(int)；messages: "max_tokens"(int)；responses: "max_output_tokens"(int)
    # 返回 (新 req_obj 副本, from_val)；无可改字段返回 None（＝不重放）
```

纪律：五锚 verbatim（③-2 grep -F 锁）；常量 8 一处定义；`re` 进 imports 字母序位。

**S-2 do_POST 吸收枝（现读 :1026-1027 `with urlreq.urlopen(...)` 改为带一次性重放的打开；:1082 HTTPError 外层 except 加合成终态）**：

```
_absorb = bool(cfg.get("absorb_engine_contract"))        # 每请求读一次，置于 kind 判定后
# (a) 打开改包装：
try:
    resp = urlreq.urlopen(req, timeout=1800)
except urlerr.HTTPError as first:
    plan = _overflow_plan(first.read(), path, req_obj) if (_absorb and first.code == 400 and not responded and not gate_headers_sent) else None
    if plan and plan[0] == "fit":
        new_obj, from_val = _fit_rewrite(req_obj, path, plan[4])
        print("[gateway] max_tokens %d shortened to %d: prompt (%d) leaves that much of the context (%d)" % (from_val, plan[4], plan[1], plan[3]), flush=True)  # D 对等可观测
        req_obj = new_obj
        body = json.dumps(req_obj).encode()
        req = urlreq.Request(up, data=body, headers=headers, method="POST")
        resp = urlreq.urlopen(req, timeout=1800)          # 单发重放；再 400 走外层 except（终态，无第三发）
        rec["fit"] = {"from": from_val, "to": plan[4], "prompt": plan[1], "context": plan[3]}
    else:
        raise
# (b) 外层 except urlerr.HTTPError（现 :1082）data=e.read() 之后、_send_fixed 之前：
if _absorb and e.code == 400 and kind == "anthropic" and not responded and not gate_headers_sent:
    plan = _overflow_plan(data, path, req_obj)
    if plan and plan[0] == "synth":
        obj = json.loads(data)  # 锚命中已保证可解析（_overflow_plan 内已 json 面判定，此处复用其判定结果）
        obj["error"]["message"] = _anthropic_overflow(plan[1], plan[3], plan[2], obj["error"]["message"])
        data = json.dumps(obj).encode()   # 字段闭集与 fork 现态相等＝只改 message，不增键（硬裁在册）
        self._send_fixed(400, {"Content-Type": "application/json"}, data)
        rec["synth"] = True
        # 其余形态（chat/responses）与锚 miss＝落入现样透传（fork 现态形状＝chat 无 code/param、responses 原生带 code/param）
```

纪律：(a)(b) 两处插入不重排既有 relay 块；`responded`/`close_connection`/gate finally 语义零动；`_overflow_plan` 对非 JSON／无 message／锚 miss 一律 None；重放复用同 headers 字典与 up 目标（CL 由 urlopen 依新 body 重发，②-0-5 实证）。

**S-3 _pass_post responses 枝（现读 :925-933 except HTTPError 内，`self._send_fixed(e.code, e.headers, data)` 之前）**：`_absorb and path == "/v1/responses" and e.code == 400 and not responded` 且 `_overflow_plan(data, path, parsed_req_obj)`（parsed_req_obj＝此枝内对 body 就地 json.loads，非 dict＝跳过）返回 fit → `_fit_rewrite` 改 `max_output_tokens`、单发重发、结果走现有成功 relay 路径（仍无台账行，沿 _pass_post 语义）、stdout 一行同 D 句式；synth/None＝现样透传（responses 原生 code/param 形状保持＝C 案落点）。

**S-4 tests/selftest_proxy.py 新增锁（插入位＝既有 45 枚之后段尾，名字锁定）**：
- `INTK-0080 A: over-window chat with inflated max_tokens -> gateway single replay refits to 200 (ledger fit field)`——假上游第一次回 v0.7.1 fit 句 400（含 at most R 数），第二次断言收到的 body max_tokens＝R 并回 200；台账行读回 `fit` 字段 from/to 对等。
- `INTK-0080 A: replay is single-shot (second 400 lands as passthrough, exactly 2 upstream hits)`——假上游两次都 400：命中计数＝2，客户端收引擎原 400 字节。
- `INTK-0080 B: /v1/messages unfixable overflow synthesizes Anthropic wording; keywords + original sentence, fork-parity wrapper`——room 句 400→客户端 400 body：`error.message` 含 `prompt is too long:` 与 ` tokens > ` 与原句 `request exceeds the context window`；wrapper 键集＝{error:{type,message}}。
- `INTK-0080 C: chat 400 and responses 400 stay byte-identical passthrough (fork-current shapes; no code/param injected on chat — hard-ruling NAS-contract-frozen)`——chat fit 句 flag 开＝透传等字节（无 code/param 注入＝字段闭集对等 fork 现态）；responses 原生 `{"error":{message,type,param,code}}` 等字节（另例 responses fit＝重放 200 且无台账行）。
- `INTK-0080 C2: three-shape overflow error-body field CLOSED-SETS equal fork-current samples (chat {type,message} / messages {type,message} / responses {message,type,param,code}) — hard-ruling NAS-contract-frozen gate`——三形态各一组：合成/重放/透传后客户端所见 `error` 对象键集经 set() 比对＝与 fork 现态样板键集**相等（不多不少）**（chat＝{type,message} 无 code/param、messages＝{type,message}、responses＝{message,type,param,code}）；任一形态多出或缺失任一键＝本枚 FAIL（更正令硬闸：字段闭集对等＝用户 2026-12-08 硬裁机械面）。
- `INTK-0080 A-2: unanchored 400 (garbage body / malformed json) passes through untouched`。
- `INTK-0080 A-5: absorb_engine_contract absent/false -> all three shapes pure passthrough incl. patched-engine wording`（fork 句式打头 400 在场也不合成＝锚不中实证）。
- 静态锁 `INTK-0080 static: five pinned anchors + _CTX_SLACK=8 + GATEWAY_VERSION rev17n + template key default false`（grep -F 面）。
- flag 开态由临时 cfg 注入（沿既有 cfg dict 直传面 :705 现读），不触本机 config.json。

**S-5 config.template.json**：`"force_include_usage": true,` 行后追加 `"absorb_engine_contract": false,`（键注释归 comment 键沿例；BOM/编码守卫沿现跑）。

**S-6 CHANGELOG.md（保持 BOM）＋MANIFEST.md 登记**：rev17n 节（本票占 rev 号＝网关功能改动）＝一句话摘要：吸收 Basalt 契约补丁 A/B/C/D 入网关（400 判别→fit 单发重放／messages Anthropic 文案合成／三形态形状选择／台账 fit 字段），E/F 经源码实证＝v0.7.1 原生/网关零消费＝换窗验证条款零施工；`absorb_engine_contract` 缺省 false＝部署即零行为变，换窗批次置 true；撤销顺序与一次只动一边纪律在册。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `1e74a15`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only 1e74a15 | grep -vE '^(gateway/collector_proxy\.py|tests/selftest_proxy\.py|config\.template\.json|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1208-GWABSORB\.md)$' | wc -l` ＝ **0**。
2. **静态锁**：`grep -cF '_CTX_SLACK = 8' gateway/collector_proxy.py`＝1；`_ROOM_RE`/`_FIT_RE`/`_overflow_plan`/`_anthropic_overflow`/`_fit_rewrite` 定义行 `grep -cF` 各 **1**；`grep -c 'absorb_engine_contract' gateway/collector_proxy.py`＝**3**（do_POST/_pass_post 读取＋注释零虚增；以实际为准登记＝起草预裁施工后逐枚归因）；`grep -cF '"absorb_engine_contract": false' config.template.json`＝**1**；`grep -n 'GATEWAY_VERSION = "rev17n"' gateway/collector_proxy.py | wc -l`＝**1** 且 `rev17m` 计数＝**0**。
3. **主套全绿＋新锁**：`python tests/selftest_proxy.py` 退出码 **0**，末行两数相等且 **≥53**（45 基线＋≥8 新锁＝S-4 名单含 C2 字段闭集硬闸；八枚新断言名逐名 PASS 贴原始输出）；既有 45 枚逐名 PASS 零回归（flag 关态＝新代码路径默认不激活＝天然保持）。
4. **回归对基线不恶化**：selftest_monitor **79/79**；selftest_registry **6/6**；selftest_daily_report **15/15**；selftest_gateway_status **≥15/18 且红集合仍＝{GS-2,GS-4,GS-5}**（既成红沿开端读数，新增红＝本票责任即 FAIL）。
5. **邻面零触碰**：`git diff 1e74a15 -- monitor/ reporting/ gateway/ledger_watchdog.py gateway/switch_proxy.py gateway/paths.py gateway/watchdog-launcher.py gateway/watchdog-console.bat config.json tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py | wc -l` ＝ **0**。
6. **编码守卫**：collector_proxy.py／selftest_proxy.py／config.template.json noBOM＋全 CRLF 断言式退出码 **0**；CHANGELOG.md **BOM 在场**＋全 CRLF（`raw[:3]==b'\xef\xbb\xbf'` 断言）；MANIFEST.md noBOM＋CRLF。
7. **在岗面不触**：验收全程不重启 8080、不置 flag true（换窗部署归主理）；selftest 端口 18080/18787 跑毕 LISTENING 计数＝0（port-preflight 锁在场自证）。
8. **重放与红线行为锁**：S-4 之 single-shot 锁＋「upstream 401/500 passes through」「SSE headers before upstream finishes」「mid-stream no 2nd response」既有锁保持（＝③-3 内逐名）；`git diff 1e74a15 -- gateway/collector_proxy.py | grep -cE '^-.*(responded|close_connection|gate\.|_send_fixed|_start_chunked|_pump)'`＝**0**（禁动面机检：既有节奏行零删除）。
9. **交接件末节回归清单 verbatim 转验收（吸收完成定义）**：
   - 「超窗请求 ×3 形态」→ 机械面＝S-4 B/C 三枚（假上游钉 v0.7.1 原生体；chat 枚按硬裁＝**透传等字节不注水**——交接件该枚与 fork 实码冲突以实码为准＝②-0-7 归因在册；messages 枚＝Anthropic 关键词；responses 枚＝形状钉死透传）＋**C2 字段闭集对等硬闸**（更正令增锁＝三形态 error 对象键集 set 相等不多不少）；
   - 「fit 场景 max_tokens 顶满→200 用量上限=余量」→ S-4 A 枚（重放 body max＝R；R 取引擎回传数）；
   - 「任意 model 名→200 回真名；空名→对应形态 404」＝**E 案＝换窗验证条款**（v0.7.1 原生，②-0-3 源码证）→ 真引擎换窗批次跑，机械闸不入（本票网关零代码可锁）；
   - 「台账 fit 事件可见」→ S-4 A 枚台账读回锁（＋H-1 路由名呈报）；
   - 「台账 usage 对新版本取数完整」＝**F 案换窗验证条款**→ 换窗批次对拍 ledger usage 非零率与 /metrics 读数，机械闸不入（无网关代码变更可锁）。
   换窗批次 NAS 真机回归（真引擎三形态）＝主理程序人类核验面；机械面以假上游钉源证体兜前置。

### ④ 边界约束

- **票间关系**：吸收票（INTK-0080/DEC-HOST-20261208-GWABSORB）；与 GPUOVERFLOW/GPUSPLIT/GPUDEDUP/MONFE/GPUFIT/PORTPREFLIGHT/INTK-0079 零交叠（monitor 面零触）。
- **一次只动一边（硬纪律）**：网关吸收（本票）与引擎补丁撤除（Basalt 面换窗批次）＝两侧两动作，flag 缺省 false 机制化＝代码可先部署行为不生效；置 true＝换窗部署动作＝主理候窗程序（重启在岗 8080 归主理；本票施工与验收不触在岗）。误配双跑（patch 引擎＋flag 开）＝锚不中天然不合成（②反例③＋S-4 最后一枚锁钉）。
- **契约红线（硬裁冻结）**：/v1/chat/completions、/v1/messages、/v1/responses 成功路径字节节奏零改；错误路径＝三形态一律 **fork 现态字节对等（字段闭集不多不少＝DEC-HOST-20261208-NAS-CONTRACT-FROZEN）**：messages 溢出仅 message 字段合成、chat 纯透传（不注入 code/param）、responses 纯透传（原生形状自带 code/param＝零动）；/health、/gateway/status、/capabilities、/ports、/slots、/metrics、/monitor*、ext.json 零触。
- **已知边界（如实登记）**：①gate 心跳已发（SSE 排队心跳已写头）之 400 请求＝不合成不重放＝沿现 close_connection（边界＝并发闸满＋排队＋超窗三条件叠合，命中即回流另票）；②/v1/responses 吸收重放无台账行（沿 _pass_post 既有无台账语义；fit 事件对该形态只有 stdout 一行）；③CTX_SLACK=8 为跨仓钉死常量——引擎升版改该常数即合同漂移，命中即回流件（换窗验证条款含 v0.7.1 该值复核）；④/v1/completions 等其余路径一律透传不吸收（NAS 实测消费面＝三形态，超出即另票）；⑤flag 开＋fit 后引擎仍可能因引擎侧独立原因 400＝单发终态透传，不追环。
- **运行面**：重启依赖＝在岗 8080 换 rev17n 须主理候窗重启（flag 关态重启无行为风险）；selftest 不触在岗。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1208-GWABSORB/`，完工清零；单一工程师席新鲜实例、同席禁多实例。
- **链衔接与程序**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；message 挂票号；push 归主理。主理程序＝完整走 1→2→3（接收签→设计交付签→租约签注发租派工）。
- **交付与回执**：完工回执＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③-1..8 读数＋新断言逐名＋③-9 机械四枚对拍＋`.scratch/` 自查清零；落位由主理程序定。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`gateway/collector_proxy.py`、`tests/**`、`config.template.json`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1208-GWABSORB.md`
- deny_globs：`monitor/**`、`gateway/ledger_watchdog.py`、`gateway/switch_proxy.py`、`gateway/paths.py`、`gateway/watchdog-launcher.py`、`gateway/watchdog-console.bat`、`config.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`.collab/decisions/**`、`tests/selftest_monitor.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_proxy.py` 全绿退出码 0（≥53/53）＋③-4 回归对基线不恶化＋③-5 邻面 diff＝0＋③-2 静态锁全中——测试环境判据，不依赖重启在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜机制裁＝「400 重写重发」非转发自预检**：网关无 tokenizer 无法转发改写前预知 prompt token 数；交接件 A 案推荐枝即此。重放值直接取引擎回传 `at most {R} here`（②-0-1 fit 句实证）＝零自算零漂移。转发前改写请求体路线弃＝盲改必错（不知 prompt 实长）。
- **A-2｜锚 miss＝fail-open 透传（绝不合成未知 400）**：两句锚定＝v0.7.1 钉死句法；任何非锚 400（chat 坏参、上游异体、未来版本措辞漂移）＝原样透传＝最坏退化＝今天行为。禁启发式数字嗅探（用户口径＋防误合成）。
- **A-3｜文案合成合同对象＝fork 现态字节对等（不对等「理论 Anthropic」）**：fork messages 溢出 wrapper＝`{"error":{"type":"invalid_request_error","message":…}}`（②-0-2 钉死测试坐实），非 Anthropic 官方 `{"type":"error"}` 壳；NAS 今天所见即此，换窗无感定义＝该 wrapper＋关键词句＋原句拼接逐字对等。
- **A-4｜正则枝＝口径内主枝非兜底枝**：②-0-1 实证 v0.7.1 无结构化 N/M/C 字段（responses 只有 code/param）——用户口径「仅当无结构化字段时才允许文本正则」条件已由源码满足；该枝＝对钉死句法的确定性锚定解析（版本钉 v0.7.1＋miss 透传双兜），非启发式。字段映射枝＝responses 原生形状走透传。证据登记级＝**源码直测**（git show v0.7.1 逐段现读，非估算）。
- **A-5｜flag 缺省 false＝「一次只动一边」机制化**：代码先行部署（rev17n）零行为变；置 true 与引擎还原换窗同批＝主理程序；误配双跑（patch 引擎×flag 开）＝messages 锚不中不双合成（patch 文案打头 Anthropic 句，锚句＝上游原句打头不中）；chat/responses＝纯透传天然幂等（硬裁口径）——两向均无害（S-4 末枚锁钉 patch 文案不合成面）。
- **A-6｜E/F 零施工＝源码实证降档为换窗验证条款**：E v0.7.1 原生（②-0-3）；F 网关零消费（②-0-4，rev17l 后读数走 /metrics）。交接件「网关一行改写」建议按实证作废记裁（＝覆盖须在票面记裁义务的兑现处）。验证项入 ③-9 换窗清单不入机械闸。
- **A-7｜重放复用同 headers/up/timeout，body 重编码**：CL 纪律由 urlopen 依 data 重发＋_HOP_HEADERS 剥陈旧 CL（②-0-5 先例实证）；不新建连接语义。
- **A-8｜GATEWAY_VERSION bump rev17n**：网关功能改动占 rev 号（沿 :88 注释口径「bump with each functional change」），与 css 类维护票不 bump 先例区分。
- **A-9｜新 rec 名挂 INTK-0080 前缀**（名单见 S-4），沿「锁名挂输入号」先例。

## 候裁单列（H-x·判定结果入册·v2）

- **H-1｜「台账 fit 在 /v1/ledger 可见」的路由名**：现读全仓 `grep -rn "v1/ledger"`＝仅交接件自身命中＝网关无该 HTTP 路由（台账实体＝`requests-YYYY-MM-DD.jsonl` Recorder 面）。**判定＝主理采信票口径（2026-12-08）**：兑现＝台账 JSONL 行含 fit 字段＋读回锁；不新增 GET 路由（新契约面另立项）；票面归因照登交接件路由名与实面差异＝②-0-6/H-1 行在册。
- **H-2｜交接件回归清单「chat 形态 code=context_length_exceeded」**：**裁定史两笔入册**——①主理曾裁「驳回票默认口径改网关合成注入」（2026-12-08），据此 v2 修票；本席同期登记 ②-0-7 前提勘正（真机＋源码双路证伪「NAS 今天已见 chat code」：fork 测试钉死落点＝responses 分支专属，chat 溢出体今天无 code/param）；②用户硬裁 **DEC-HOST-20261208-NAS-CONTRACT-FROZEN**（2026-12-08 03:4x）＝⟦确定当前修改，一定不要触碰和 NAS 的契约面⟧＝H-2 注入指示**撤回**、全案合同对象唯一＝fork 现态字节对等、交接件摘录与 fork 实码冲突以实码为准差异归因登记。票面终态（v3）＝回 v1 口径：chat 纯透传不注水，勘正 ②-0-7 即硬裁「归因登记」之兑现。
- **H-3｜selftest_gateway_status 在岗红 15/18**：**判定＝归主理另案直修（2026-12-08，主理现跑复核三红均 engine_live 相关）**，不挂本票；本票验收按「对基线 15/18 不恶化」口径不变（③-4）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（错误路径合成属既有合同搬运，无新状态机机制）；三域归属＝仓机制层（网关 HTTP 层）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝契约迁移类输入，产品闸不适用＝用户裁定＋交接件即验收样张；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝机械判据③-1..8＋换窗批次 NAS 真机回归③-9＋人类核验两段在岗；投递前对账槽行＝不适用（本票工件不引用 claim 登记表实例件——②-0 全部为源码直测读数，就地登记证据级）。

## 可施工性判定（架构席自评）

- 挂点实读在册：插入锚六处（②-0-5 全部当轮现读行号 verbatim）；imports 缺 `re` 实证；fork 句式对等样板（②-0-2 anthropic_text 语义）；v0.7.1 两句锚全文（②-0-1 verbatim 可直贴编译）；tests 挂点＝tmp 台账读回面 :232/:957/:1212 在场、cfg 注入面 :705 在场、假上游 `_fixed` 帮助面 :122 在场。
- 判别力自评：③-1/③-5 对越领地判红；③-2 对规则走样/版本未钉/键缺省错向判红；③-3 八枚行为锁对「不重放/多发环/文案走样/形状注水/字段闭集增减（C2 硬闸）/锚 miss 乱合成/flag 失效」逐一对红；③-8 对节奏行被删判红；③-9 对「自测绿但合同搬运缺枚」判红（假上游钉源证体＝与真引擎换窗同断言面）。
- 未实跑面（留施工/QA/换窗）：真 v0.7.1 引擎在场回归＝换窗批次主理程序（E/F 两枚换窗条款在此面收口）；gate 心跳叠合边界无 harness＝已如实登记④①。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1208-GWABSORB **v3**（v1 起草 → v2 按 H-2 修票＋②-0-7 前提勘正 → v3 按用户硬裁 DEC-HOST-20261208-NAS-CONTRACT-FROZEN 回退注入＝三形态 fork 现态字节对等终态）· 开端 HEAD 实测 `1e74a15`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 源码取证居 basalt-fork git 对象库现读 · ②-0-7 勘正真机直测居在岗 8080（patch 引擎）· 起草实核居本仓 .collab/ · 2026-12-08

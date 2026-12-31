# QA 审计：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 设计修订 1（入口改写主修复）

- 席位：QA 席（沈得严）
- 日期：2026-12-28
- 审计对象：
  - `.collab/architect/设计-8080别名400重试-20261228.md`（修订 1，299 行，现读全文）
  - `.collab/tickets/TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`（95 行，现读全文）
  - `.collab/returns/architect/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订1.md`（43 行，现读全文）
- 锚点现读：`gateway/collector_proxy.py` :2093-2159（`_overflow_plan` / `_fit_rewrite`）、:2678-2953（`do_POST` 对话腿）、:3255-3302（`main()` 一次性加载）；`tests/selftest_proxy.py` :37-45、:80-91、:213-350（FakeUpstream）、:1025、:2041-2085（absorb 臂先例）；`config.json` / `config.json.example` 五键 grep；`gateway/keyauth.py` `model` grep；`gateway/collector_proxy.py` canonical 名 grep；`data/requests-2026-12-28.jsonl` / `data/gate-events-2026-12-28.jsonl` 今日计数复核；证据基线 `GATEWAY-8080-MODEL-ALIAS-PASSTHROUGH-20261228.md` 只读核实（§一-1.3、§一-1.6、§二锚点与设计一致）。
- 性质：只读审计，零文件改动（除本判词件），零进程操作。判词按签字矩阵归 QA 审计席出具；设计/票修订权不在本席，不得代改。

---

## 总体判词：带条件通过（必补 5 项，闭合后方可派施工席）

三条用户裁定全部落实于设计：入口改写为主修复（§四-0，谓词/顺序/台账齐全）、触发字段不以定谳为前提（兜底重试与报文捕获腿独立成立，§一-1.6、§四-1、§六）、派发落专家席位（本票审计后才派，票 §二写域闭合）。锚点行号与现行代码逐行对上（:2731 解析、:2753-2759 补键、:2790 `ev["model"]`、:2806 `rec["model"]` 初值、:2898-2899 响应覆盖、:2816-2846 absorb fit、:2902-2931 终局、:2949 唯一落盘点、:3261 `load_config` 一次性加载、:3292 `Handler.cfg` 类级绑定）。五键现行在 `config.json` / `config.json.example` / 代码 / selftest 全缺位（grep 零命中），canonical 名在 `gateway/collector_proxy.py` 与 `gateway/keyauth.py` 零命中——fail-closed 现状逐字节对等成立。

但有 5 项必补：2 项设计内自相矛盾/缺口（B-1 记账 model 覆盖使 T1/T11 断言掩盖、§六-1 捕获面与 §四-4 回样互斥下「回样第一个」在 synth 外层 except 中落不到盘）、1 项票面验收断言自相矛盾（T7 与 T3/T6/T8 捕获在场口径冲突）、1 项 T4 护栏退化路径未给谓词函数落点（§七-2 与 §四-1 谓词 3 的实现位未钉）、1 项设计 §三-3.1 与票 §二-3 对非 bool `upstream_error_max_bytes` 的收敛缺位（bool 是 int 子类）。闭合后设计与票可施工；B-1 / B-2 / B-3 须架构席修订设计与票面文字，不可施工席自行裁量。

---

## 逐项结论（10 项重点）

### 1. 入口改写落点与时序：通过（有必补 B-1 附带）

设计 §四-0-1、§二边界表、票 §二-1-1 钉死：插在 :2731-2737 `req_obj` 解析后、:2753-2759 补键之前，改写先行、补键在后、只编码一次。现行代码 :2753-2759 补键确为 `req_obj = dict(req_obj)` 拷贝后重编码（:2757-2759），改写先行时拷贝天然保留已改写 `model`，反序则带回原别名——设计推断与代码相符。谓词四条齐全（§四-0-2）：`kind == "openai"`（:2728 分 kind）、`alias400_retry` 为真、双声明（`engine_single_model` 真且 `engine_canonical_model` 非空字符串）、`req_obj` 为 dict 且 `req_obj.get("model")` 与 canonical 不同。任一谓词假时不改写、逐字节对等（§三-3.3 真值表、T12）。落点要求「只编码一次」已写死，但未钉「改写点在补键未触发时如何编码」——§四-0-1 已给实现提示（「改写置键后若补键未触发则在改写点编码一次」），施工席须按此走，验收以 T11 上游请求体断言为准，判通过。

### 2. fail-closed 语义：通过

§三-3.1 / §三-3.3 真值表 + 票 §二-3：五键现行全缺位时行为仍现状；`alias400_retry` 缺省提案 true + 双声明缺位 = 不改写；`engine_canonical_model` 空/非字符串时改写与重试整体失效；`engine_single_model` 缺省 false 时整体失效（多模型防护）。现读核实 `config.json` / `config.json.example` / 代码五键 grep 零命中，`force_include_usage: true` 在岗——现状逐字节对等基线成立。非 bool `alias400_retry` / `upstream_error_capture` 按 `bool(v)` 收敛（`absorb_engine_contract` 先例 :2729），`engine_single_model` 按「为真」判定。判通过。

### 3. canonical 名来源：通过

§三-3.2 / §四-0-4 / §七-3 静态钉 1：唯一来源 = config 显式声明，代码内零硬编码。现读 grep `muse-glimmer-1.5-30b` 于 `gateway/collector_proxy.py` 零命中；全仓仅命中 `eval/flux-bench/`（与本票写域无关的评分面），不构成第二数值源问题。设计 §三-3.2 例示 `config.json.example` 填示例名时标注「填引擎启动配置的唯一 alias」——该示例名落在 example 件而非代码，合规。判通过。

### 4. 记账：通过（但见 B-1：响应覆盖掩盖断言）

§四-0-3 / §六-3：改写后 `rec["model"]` 初值（:2806）即 canonical，原别名只落 `rec["model_alias"]`；非改写路径无 `model_alias`；重试行落 `model_retry`、改写行不落。现读 :2806 初值读 `req_obj.get("model")`、:2790 `ev["model"]` 同源读 `req_obj` 现值——改写插在两者之前，两面一致，设计与代码相符。判通过（断言面缺口见 B-1）。

### 5. 兜底重试腿（降格）：通过（有必补 B-4 附带）

§四-1 七谓词全真才至多重试 1 次：`code == 400`、path、 `not responded and not gate_headers_sent`、重试使能三合一、`model` 与 canonical 不同、本请求未重试、absorb fit 未命中。改写使能时谓词 5 恒假、重试自然不触发（§四-0-5 / §四-1-5）。重试 body 由当前 `req_obj` 派生（§四-3，禁原始 body 重组、保留 `include_usage` 补键），headers 沿用首发、timeout 1800（§四-3）。双 400 回样取第一个（§四-4 提案），与 §六-2 捕获第二个互补。两腿共用 `retried` 标志与 `model_retry` 台账键（§四-0-5）；absorb fit 判定先行、fit 重发失败不进重试腿（§五-1、§2.1 边界表）。现读 :2818-2846 absorb 判定先行、:2843 重发抛错落外层 except 不重入 :2816——结构与设计一致。判通过（谓词 3 的纯函数落点见 B-4）。

### 6. 报文捕获腿：通过（有必补 B-2 附带）

§六-1 / §六-2 / 票 §二-4：仅 `upstream_error_capture` 为真时落 `upstream_error` 子键；输入面仅上游错误体字节，禁落请求体/key/Authorization（`_capture_upstream_error(data, limit)` 签名结构钉死）；截断上限 `upstream_error_max_bytes` 缺省 512 字节（字节截断）；解析成功且顶层 dict 时只保留 `error` 子键，解析失败保留截断原始字节（utf-8 `errors=replace`）；连接错无报文不落（:2932 `except Exception` 现路径）；捕获失败静默 `try/except`；一次逻辑请求只落一行、`recorder.write` 唯一落盘点 :2949 不变。判通过（§六-1 触发面第三处 :2901 与 §四-4 回样互斥的落盘细节见 B-2；截断上限 bool 子类收敛见 B-5）。

### 7. config 键形制：通过（有必补 B-5 附带）

§三-3.1 键表 + 票 §二-3：五键缺省与收敛规则自洽（`alias400_retry` 缺省 true、`engine_canonical_model` 缺位、`engine_single_model` 缺省 false、`upstream_error_capture` 缺省 true、`upstream_error_max_bytes` 缺省 512）。开关须重启网关生效（§一-1.5、票 §一-1.1、票 §四部署说明）——现读 :3261 `load_config` 一次性、`Handler.cfg = cfg` 类级绑定、无热重载，设计表述属实。判通过（`upstream_error_max_bytes` bool 子类收敛缺位见 B-5）。

### 8. 测试面 T1–T13：通过（有必补 B-1 / B-3 附带）

§七-2 臂表 T1–T13 齐全：T11 入口改写臂（上游命中 1 次、上游请求体 `model` == canonical、其余键逐字一致、ledger `model` == canonical 且 `model_alias` 在场、无 `model_retry`）；T12 双声明缺位零改写；T13 已是 canonical 无改写；T1–T10 覆盖重试/捕获/护栏/互斥臂。落点 `tests/selftest_proxy.py` 复用 fake upstream harness 成立：现读 `FakeUpstream` :213、`SEEN` 计数 :42-45、absorb 臂先例 :2041-2085（配置翻转重启 proxy 测）、`UP_PORT 18787` / `PX_PORT 18080` 先例。判通过（T1/T11 断言被 :2898-2899 响应覆盖掩盖见 B-1；T7 断言形态自相矛盾见 B-3）。

### 9. 写域闭合：通过

票 §二：仅 `gateway/collector_proxy.py`（对话腿 do_POST 及 :2093-2159 邻近新增纯函数）、`config.json`、`config.json.example`、`tests/selftest_proxy.py`；明确禁改 `keyauth.py`、引擎面、插件面、`docs/`、`.archive/`、`audits/`、key 册、git 写操作。设计 §二-2 边界表与之对齐（`/v1/messages`、`/v1/responses`、门分流、`_pass_post`、keyauth、引擎、Comfy 插件面零触）。判通过。

### 10. 遗漏/自相矛盾：有必补（见 B-1～B-5）

改写与吸 fit 交互（fit 在 :2833-2844 改 max 字段、改写在 :2731 段改 model，两面正交，设计 §二边界表已钉「改写先行于补键」但 fit 重发用 `req_obj` 现值——改写后 fit 重发仍带 canonical，属预期，判无矛盾）；流式已发字节护栏（谓词 3 机械护栏已钉）；`/v1/messages` 排除（§四-5 理由齐全）；记账 model 覆盖处 :2898-2899 与改写初值——设计 §四-0-3 已声明「与响应覆盖结果一致，无需额外覆盖逻辑」，但该声明掩盖了 T1/T11 断言的区分能力，见 B-1。其余矛盾见必补清单。

---

## 必补项（闭合后方可派施工席；架构席修订设计/票面文字，本席不代改）

### B-1（设计 §四-0-3、§七-2 T1/T11；票 §三-1、§三-6）——响应覆盖掩盖改写断言，T1/T11 须加区分断言

现行代码 :2898-2899 `if got.get("model"): rec["model"] = got["model"]`——成功响应后台账 `model` 一律被上游响应 model 覆盖。现行 `USAGE_TAIL`（`tests/selftest_proxy.py` :89-91）的 `model` 为 `"fake-model"`，非 canonical。后果：T11 若用现行 fake upstream 的 200 响应，台账 `model` 将被覆盖为 `"fake-model"` 而非 canonical——T11 现行断言「ledger `model` == canonical」会直接 FAIL；反之若施工席为过断言把 fake upstream 的 200 响应 model 改成 canonical，则 T11 断言「ledger model == canonical」将同时被「改写」与「响应覆盖」两条路径满足——断言失去对改写腿的区分能力（未改写的逐字节透传路径在响应 model == canonical 时也会通过）。T1 同病：重试 200 响应 model == canonical 时，`model` 断言不证明重试 body 的 model 是 canonical（上游命中次数与第二请求体 model 断言才证明）。

必补：T11 与 T1 须二选一钉死并写进设计 §七-2 与票 §三：(a) fake upstream 的 200 响应 model 故意置为与 canonical 不同的哨兵值（如 `"fake-model"`），断言改为「ledger `model` == 哨兵值（证明响应覆盖仍生效）**且** `model_alias` 在场 **且** 上游第一请求体 `model` == canonical」——以 `model_alias` 在场 + 上游请求体断言作改写证明，ledger model 断言只验覆盖；或 (b) 200 响应 model 置 canonical 并同时断言 `model_alias` 在场（改写证明靠 `model_alias` + 上游请求体，ledger model 断言降为覆盖回归）。两种均可，须架构席择一写入，施工席禁自行选定。另须在 T11 断言中补「`gate_events` 入闸行 `model` == canonical」（设计 §四-0-3 已要求回流件坐实，须升为 T11 断言，否则 :2790 同源读数无机械验收）。

### B-2（设计 §六-1 触发面与 §四-4 回样规则的落盘细节）——终局捕获在「回样第一个 400」路径下的报文来源未钉

§六-1 列捕获三处：:2901 `rec["error"] = resp.status`、:2902 `except HTTPError`、:2932 连接错不落。§四-4 提案回样第一个 400，§六-2 要求捕获第二个 400 报文。现行代码 :2902-2931 外层 except 中，`data` 取法（:2907-2911）已处理 `first_body` 复用与 `e.read()`——但重试发生后，第二次 urlopen 抛出的 HTTPError 落入外层 except 时，`first_body` 仍指**首发**字节（§五-2 明确「重试腿重发后若抛错，同样由外层 except 终局处理，`first_body` 语义扩展为首发 400 字节」）。若捕获直接用该 `data`，重试场景落盘的将是首发报文而非 §六-2 要求的第二个 400 报文，与 §四-4「两面信息不互斥」自相矛盾。

必补：设计须在 §六-2 或 §五-2 增一行钉死重试终局的捕获字节来源：重试重发抛错时须读入第二个 HTTPError 的 `e.read()`（或在重试段内读入并置独立变量），捕获取第二个报文；未重试时取唯一 400 报文；absorb fit 重发失败时取 fit 重发的终局报文（§六-2 已写，但须与 §五-2 的 `first_body` 复用机制区分——fit 重发抛错时 `e is consumed_first` 为假、`e.read()` 自然取到第二报文，现状已满足；重试腿须对齐同一判别）。票 §二-2-4 / §二-4 须同步增此约束，否则施工席按 `data` 复用实现将静默落首发报文，T2 断言（`upstream_error` == 400-B）无从构造。

### B-3（票 §三-6 T7 与 §三-3、设计 §七-2 T7）——T7 断言形态自相矛盾，须在裁定前钉死缺位时的捕获预期

设计 §七-2 T7 写「ledger 行与改动前逐键一致（无 `model_retry` / `upstream_error`——捕获缺位提案取真时本臂改断言 `upstream_error` 在场但 `model_retry` 缺位，以主理人对 §三缺省裁定为准）」；票 §三-6 T7 写「断言形态以主理人 §二-3 缺省裁定为准：`upstream_error_capture` 缺位取真时断言 `upstream_error` 在场、`model_retry` 缺位」。两处都把断言形态挂到裁定上——但 §三-3.1 已提案 `upstream_error_capture` 缺省 true、且设计 §一-1.5 与回流件 §④-2 已呈裁定。施工席在裁定前须按提案实现（票 §三-7 明载），则 T7 断言形态此刻即可钉死：五键全缺位时 400 原样回样、upstream 命中 1 次、`model_retry` 缺位、`upstream_error` **在场**（缺省 true 的捕获腿生效）、`model`/`model_alias` 缺位。现行 T7 文字的括号内二选一若不收敛，施工席可能按「无 `upstream_error`」实现缺省 true（即捕获缺位误判为关），导致捕获腿缺省语义反转。

必补：架构席在设计 §七-2 T7 与票 §三-6 T7 收敛为单形态断言：缺位提案 true 下 `upstream_error` 在场、`model_retry` 缺位；若主理人裁定缺省 false，再只改 T7 一行期望（票 §三-7 已允许此变更面）。同时 T3「`upstream_error` 按捕获开关落（或缺位）」须改写为与 T7 同口径的明确断言（T3 场景须显式声明捕获开关取值，禁「或」）。

### B-4（设计 §七-2 T4、§二-3、§四-1 谓词 3；票 §三-4、§二-2-1）——T4 退化谓词纯函数落点未钉

设计 §七-2 T4 退化形态要求「`_retry_config` / 谓词函数对 `gate_headers_sent=True` 返回假（设计要求谓词抽为可单测纯函数，见 §二-3 `_retry_config` 扩展）」；票 §三-4 同写「退化为谓词纯函数单测（`gate_headers_sent=True` → 假）」。但 §二-3 现行只列 `_rewrite_config(cfg)` / `_retry_config(cfg)`「集中读双声明旗标」——签名只收 `cfg`，无法接收 `gate_headers_sent` / `responded` / `code` / `retried` / `fit_hit` 等谓词输入。现行设计未钉谓词纯函数的签名与落点，施工席无法按退化形态实现单测。

必补：设计 §二-3 增谓词纯函数形制：如 `_retry_predicates(...)` 或 `_retry_config` 扩展为接收（`cfg`, `code`, `path`, `responded`, `gate_headers_sent`, `req_model`, `canonical`, `retried`, `fit_hit`）并返回布尔，改写使能谓词同样抽为纯函数（`_rewrite_predicates`），T4 退化形态断言该函数在 `gate_headers_sent=True` / `responded=True` 时返回假。票 §二-2-6「谓词抽为可单测纯函数」须同步写明函数名与签名，否则 T4 退化路径无验收抓手。

### B-5（设计 §三-3.1、票 §二-3）——`upstream_error_max_bytes` 收敛缺 bool 子类臂

设计 §三-3.1 与票 §二-3 均写「缺位 / 非 int / `<= 0` → 512」。Python 中 `bool` 是 `int` 的子类：`isinstance(True, int)` 为真，`True` 的数值值为 1，`<= 0` 判定为假——若按字面 `isinstance(v, int)` 收敛，`upstream_error_max_bytes: true` 将被收敛为上限 1 字节，截断语义反转。现行设计未钉 bool 排除。

必补：设计 §三-3.1 与票 §二-3 的收敛规则增「bool 值按非 int 收敛 → 512」（与 `_fit_rewrite` :2151 `isinstance(v, int) and not isinstance(v, bool)` 先例一致），并在 T5 断言中补一格：`upstream_error_max_bytes: true` 时 `upstream_error` 长度 ≤ 512（非 1 字节）。此项为收敛规则文字订正，不动状态机结构。

---

## 观察项（不阻塞施工，施工席回流件须登记或随动）

- **O-1**：设计 §一-1.6 与回流件 §③ 称「`gate-events` 11/12 条入闸行」，本席现读复核今日 `gate-events-2026-12-28.jsonl` 中 `route == "/v1/chat/completions"` 行共 6065 行、stream 恒 `True`——「11/12 条」系复核时点对 400 两笔入闸行的局部读数（两笔入闸行各一条），非全日总量。设计 §一-1.6 已限定口径（「含每条 400 的两笔入闸行」），判无误导，但建议架构席在修订时补一句「全日入闸行 6065」以防后人误读为总量。证据基线 §二-2 已有近七日总量口径，可对照。
- **O-2**：设计 §一-1.6 称「03:23:11 无同秒成功笔」，本席复核今日 6 条 400 的 seq（863693 / 881341 / 882167 / 882549 / 883811 / 893862）与回流件 §③ 一致，5 条同秒接续的表述与主理人台账新增证据相符，判无误。
- **O-3**：`config.json.example` 示例 canonical 名（设计 §三-3.2 允许填示例名）与代码零硬编码静态钉（§七-3-1）分属两个文件，施工席须注意 example 件示例名不被 grep 钉误判——票 §三-8 静态钉只 grep `gateway/collector_proxy.py`，example 件不在钉面，判无冲突。
- **O-4**：设计 §四-0-1「只编码一次」与现行补键 :2759 `body = json.dumps(req_obj).encode()` 的交互：改写点须在补键之前置键，若改写点自行编码而补键又编码一次，虽结果等价但违反「只编码一次」钉。T11 上游请求体断言可捕获双编码导致的字节差异，判以 T11 验收为准，不单列必补。
- **O-5**：`git status` 现有 5 个 `tests/selftest_*.py` 已修改（与本票无关的既有在途改动）与 `.collab/architect/` 等未跟踪件——本票写域复核（票 §三-9）须以施工前 `git status` 快照为基线对账，禁把既有在途改动误算为本票写域越界。

---

## 审计结论

总体：**带条件通过**。必补 B-1～B-5 全部为设计/票面文字修订（断言形态、捕获字节来源、谓词函数形制、收敛规则），无机制结构变更需求，闭合后直接派施工席。B-1、B-2、B-3 须在施工前闭合（否则 T1/T2/T7 断言无区分能力或自相矛盾）；B-4、B-5 可随 B-1～B-3 同批修订一并闭合。复审时本席只核 B-1～B-5 落位与文字一致性，不重审已通过 10 项。

审计席不代改设计或票；必补项闭合由架构席执行，复审由 QA 席（本席或指定席）出具。

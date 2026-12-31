# QA 复审：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 设计修订 3（canonical 来源改后端实时登记）

- 席位：QA 复审席（沈得严 · alias400-qa-reverify）
- 日期：2026-12-28
- 复审对象（现读全文）：
  - `.collab/architect/设计-8080别名400重试-20261228.md`（351 行，58,235 字节）
  - `.collab/tickets/TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`（117 行，25,047 字节）
  - `.collab/returns/architect/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订3.md`（40 行）
  - 前序判词对照：`.collab/audits/QA审计-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订1.md`（B-1～B-5 原文）
- 锚点现读：`gateway/collector_proxy.py` :808、:857-878（`_engine_gpu_snapshot` TTL 先例）、:902-916（`_engine_key`）、:919-939（`_engine_fetch`，`opener.open(req, timeout=2)`、任何失败 `return None`）、:2093、:2135-2159（`_fit_rewrite` bool 子类先例 :2151）；`tests/selftest_proxy.py` :69-71（`GET_THRU_HITS`）、:89-91（`USAGE_TAIL` model `"fake-model"`）、:240-242（`_case` 取 query `case=`）、:352-372（`do_GET` 扁平形制回 `{"models":["fake-model"]}`）、:1229/:1532（客户端 `/v1/models` 透传臂）；`config.json` / `config.json.example` 五键 grep 零命中；`gateway/collector_proxy.py` 内 `fake-model` / 三新键 grep 零命中。
- 性质：只读复审，零文件改动（除本判词件），零进程操作。复审判词归 QA 席出具；设计/票修订权不在本席，不得代改。

---

## 总体判词：带条件通过（必补 3 项，闭合后方可派施工席）

修订 3 的主改形本身成立：canonical 来源改后端实时登记、双声明两键退役、TTL 30s 取数腿、谓词加 `canonical` 入参与 `_canonical_from_models` 纯函数剥离、测试面 T9/T12 重订——9 项重点中 6 项通过，B-1～B-5 在新形制下落位全部核实成立（§五对照）。但有 3 项必补：**1 项是重试腿可达性结构缺陷**——T1/T2 端到端前提在「同一缓存读数」形制下不可达，设计 §七-2 T1 注的构造建议（`stream` / 路径使改写谓词假）与谓词集事实不符；**1 项是 `_canonical_from_models` 的 `id` 脏值语义自相矛盾**（§二-3 行过滤 vs §四-0-4 整体 None）；**1 项是 FakeUpstream `models-*` 臂选择机制未钉**（探针 fetch 无 query，`case=` 无法区分）。三项均为设计/票面文字订正，无机制结构变更需求，闭合后直接派施工席。

---

## 逐项结论（9 项重点）

### 1. canonical 来源改形：通过（有必补 2 附带）

`_engine_models_snapshot(c)` 复用 `_engine_key` / `_engine_fetch`（设计 §二-3、§四-0-4），`GET upstream + "/v1/models"`、筛 `status.value == "loaded"` 行、恰好 1 枚且 `id` 非空字符串才取 canonical；0 或 ≥2 枚、取数 None / 非 200 / 非 list / `id` 脏值 → None → 不改写逐字节对等。引擎登记面锚点（`handler.py:546-550`、`router.py:259-265`、`service_core.py:203-212`）与主理人现读一致，`/v1/models` 返回全部已配置模型（含占位行）须按 `status.value` 筛选的钉死成立。`data` 缺位 / 行非 dict / `status` 非 dict 三臂在 §二-3 纯函数描述中实质覆盖（`data` 缺位经 `.get` → 非 list → None），但 `id` 脏值在「一枚有效 loaded + 一枚 id 脏 loaded」混杂时的语义在 §二-3 与 §四-0-4 间冲突，见必补 2。

### 2. 双声明两键退役彻底性：通过

grep 复核：设计正文 `engine_canonical_model` / `engine_single_model` 残留仅 §三-3.1 退役声明（:114）、§八 U-5 取消项（:295）、修订 1 记录（:308/:312）、修订 3 记录（:336/:351）；票残留仅 §二 写域禁新增（:37）、§二-1-6 禁新增（:48）、§二-3 退役声明（:67）、§三-7 取消（:84）、§三-8 静态钉（:85）、修订 3 记录（:108）。键表、谓词（`_retry_config` 只读 `alias400_retry`，§二-3 :98）、真值表（§三-3.3 改「`alias400_retry` × canonical 读数」）中两键已全部摘除；多模型防护改为 loaded 行数实测（§四-6）。票 §三-8 静态钉「`grep -n "engine_canonical_model\|engine_single_model" gateway/collector_proxy.py` 零命中」在位（设计 §七-3 缺此钉，列观察项 O-1）。

### 3. TTL 与热路径纪律：通过（有必补 1 附带）

`_ENGINE_MODELS_TTL_S = 30.0` 定值与理由写清（§四-0-4：后端登记漂移以分钟计，换模型至多 30s 收敛、上游 GET 摊到每 30s 一次，与 GPU 探针 2.0s 展示面节拍区分）；全失败静默永不 raise（`_engine_fetch` 自带 `except Exception: return None`，:938-939 现读相符）；触发门仅 `alias400_retry` 为真且 `kind == "openai"`（§二-3、§四-0-4、T10 断言取数 0 次）；缓存命中零上游调用、过期至多一次 best-effort 重取，沿 `_engine_gpu_snapshot` :857-878 形制（现读相符）。取数失败不阻塞主腿、不新增 400 来源的表述成立（fail-soft），首次/过期重取同步等待 ≤2s 的时延面列观察项 O-2。必补 1（None 是否入缓存）与本项的缓存纪律直接相关，须随必补 1 一并钉死。

### 4. 谓词改形：通过

`_rewrite_predicates(cfg, path, req_obj, canonical)` / `_retry_predicates(cfg, code, path, responded, gate_headers_sent, req_model, canonical, retried, fit_hit)` 签名钉死（设计 §二-3 :99-100、票 §二-2-6）；谓词不做 IO，`canonical` 由调用方传入；`_retry_config` 只读 `alias400_retry`、不收谓词输入；兜底重试谓词 4 改「开关为真 + canonical 在位」（§四-1 :167）；改写使能时谓词 5 恒假不变（§四-1-5）；`_canonical_from_models(body_text)` 纯函数剥离 IO 钉死（§二-3 :97），T4 退化断言以关键字参数打谓词函数（§七-2 T4、票 §三-4）与签名一致。`req_obj` 非 dict 时 `req_model` 取值未钉，列观察项 O-3。

### 5. B-1～B-5 在新形制下落位：通过

- **B-1**：§四-0-3 哨兵值 `"fake-model"`（与现行 `USAGE_TAIL` :91 同值）+ 三面合取（上游第一请求体 `model` == canonical 且 `model_alias` 在场且 `gate_events` 入闸行 `model` == canonical）原样保留，T1/T11 落位一致；台账终值 `model` 断言降为响应覆盖回归。
- **B-2**：§五-2 / §六-2 重试终局读第二个 HTTPError 的 `e.read()`、禁复用 `first_body` 首发字节，落位不变；票 §二-2-4、§二-4-2、§三-2 同步。
- **B-3**：§七-2 T7 单形态（前提改为三新键缺位 + FakeUpstream `/v1/models` 扁平形制 → canonical = None；`upstream_error` 在场、`model_retry` / `model` / `model_alias` 缺位），T3 显式声明捕获开关取值。票 §三-3、§三-6 T7 一致。
- **B-4**：签名随 `canonical` 读数移动，谓词纯函数原则不变；取数解析另剥 `_canonical_from_models`。设计 §二-3 与票 §二-2-6 一致。
- **B-5**：`upstream_error_max_bytes` bool 子类臂（§三-3.1、T5）落位不变。

设计文末对照表（:340-349）与票文末对照表（:110-117）与正文落位逐行核对一致。**但 B-1 的 T1 落位本身不可达**（见必补 1）——B-1 的哨兵/三面合取机制成立，T1 的前提构造未钉且按现形制不可达；该项不计入 B-1 闭合失败，单列必补 1。

### 6. 测试面重订：通过（有必补 1、必补 3 附带）

FakeUpstream `do_GET` 新增 `/v1/models` 应答臂 `models-single` / `models-zero` / `models-multi` / `models-fail` / `models-garbage` 钉死（§七-1）；命中分开计数断言 TTL 缓存（`GET_THRU_HITS` 先例，:2432 delta 读数形制）；T9 改 loaded ≥2 臂、T12 改取数面缺位三臂、T11/T13 钉 `models-single`、T4 谓词签名更新；既有臂零回归论证成立（现行 `do_GET` :352-372 扁平形制 `{"models":["fake-model"]}`，`data` 非 list → canonical = None，自然落取数面缺位分支）。T3/T5/T6/T7/T8/T10/T13 前提可构造；**T1/T2 前提不可达**（必补 1），**`models-*` 臂的 harness 选择机制未钉**（必补 3）。

### 7. 记账与两腿形制未动：通过

改写后 `rec["model"]` 初值即 canonical、`model_alias` 子键、§四-0-3 三面合取；兜底重试降格（§四-1～4.7 零改保留）、报文捕获 §六、双 400 回样取首（§四-4）、absorb 互斥（§五）、两腿共用 `retried` / `model_retry`（§四-0-5）全部保留。记账终值 `model` 被响应覆盖的事实在 §四-0-3 钉死，未以终值作改写证明。

### 8. 写域闭合：通过

票 §二：仅 `gateway/collector_proxy.py`（对话腿 do_POST + 探针取数腿区 :857-939 邻近 + 辅助函数区 :2093-2159 邻近）、`config.json`、`config.json.example`（新增 §二-3 三键，禁新增退役两键）、`tests/selftest_proxy.py`。无引擎侧、无宿主侧改动；`keyauth.py` / 插件面 / `docs/` / key 册 / git 写操作明确禁改。设计 §二-2 边界表与之对齐。

### 9. L1 清单：通过

`engine_canonical_model` 填值与 `engine_single_model` 填真两项取消；`alias400_retry` 缺省 true（含「缺省 true + 取数面缺位 = 不改写」）、`upstream_error_capture` 缺省 true / `upstream_error_max_bytes` 512、双 400 回样取首三项维持；TTL 30s 执行层自决不列 L1。设计 §八 U-5（:295）、票 §三-7（:84）、回流件 §④（:35-39）三处一致。票 §二-3 实例件填值句仅提 `alias400_retry` 与 `upstream_error_capture` 两键，`upstream_error_max_bytes` 缺位取缺省行为等价，列观察项 O-4。

---

## 必补项（闭合后方可派施工席；架构席修订设计/票面文字，本席不代改）

### 必补 1（设计 §七-2 T1 :264、T2 :265、§四-0-5 :158、§四-1 :167-168；票 §二-2-1 :52、§三-1 :78、§三-2 :79）——T1/T2 前提在「同一缓存读数」形制下结构不可达

改写谓词集（`alias400_retry` 真 + `path` 命中 + canonical 在位 + `req_obj` dict 且 `model` ≠ canonical）与重试谓词 4/5（`alias400_retry` 真 + canonical 在位 + 请求体 `model` ≠ canonical）同集：canonical 在位时改写必先触发（首发即 canonical → 重试谓词 5 恒假）；改写未触发的情形 canonical 必为 None（取数面缺位 / 多 loaded）或开关假 → 重试谓词 4 恒假。设计 §四-0-5 与票 §二-2-1 钉死「canonical 读数与改写腿共用同一缓存读数」，故重试腿在一切现实时序下不可达（TTL 30s 与 400 的 30–78 ms 量级间不存在可构造的重取窗口）。设计 §七-2 T1 注的构造建议「`stream` / 路径使改写谓词假」与谓词集事实不符：`stream` 不在改写谓词集，路径须为 `/v1/chat/completions` 才能进入重试腿——两条建议均无效；「以 `models-single` + 改写谓词单测分离验证」等于退化为谓词级单测，但设计将其留作施工席自行选定，施工席无法按 T1 现行端到端断言（upstream 命中 2 次、第二次请求体 `model` == canonical）实现。

必补：架构席二选一钉死，施工席禁自行选定：

- **（a）使重试腿可达**：钉死「None 不入缓存 / 重试时强制重取」纪律（同步改 §四-0-5 与票 §二-2-1「同一缓存读数」表述），并钉 FakeUpstream 状态切换臂（如首取 `models-fail`、重试取数 `models-single`）供 T1/T2 构造；同时登记首次/过期重取同步等待 ≤2s 的时延面；或
- **（b）承认重试腿为防御性结构**：T1/T2 退化为谓词级单测（`_retry_predicates` 全真 + `_canonical_retry_obj` 产体断言，类 T4 退化形态），撤回端到端命中 2 次断言；T12/T7 覆盖改写未使能时的端到端行为。

### 必补 2（设计 §二-3 :97、§四-0-4 :154；票 §二-1-6 :48）——`_canonical_from_models` 的 `id` 脏值语义自相矛盾

§二-3 写「行非 dict / `status` 非 dict / `id` 非非空字符串 → 该行不计 loaded；loaded 行计数 1 → 返回其 `id`」——按此规则「一枚有效 loaded + 一枚 `status.value == "loaded"` 但 `id` 缺位/非字符串」混杂时计数为 1，返回有效行 `id`。§四-0-4 写「取数失败（None / 非 200 / 非 list / `id` 缺位或非字符串）→ canonical = `None`」——按此规则任一 loaded 行 `id` 脏值即整体 None。两规则在混杂情形下给出相反结论，且后者是 fail-closed 偏向（多 loaded 一枚不可识别时返回另一枚会把多模型局面掩盖成单模型）。

必补：架构席钉死单一规则：任一 `status.value == "loaded"` 行的 `id` 缺位 / 非字符串 / 空字符串 → 整体返回 `None`（不做行过滤计数）；同时补 pin `data` 缺位（键不存在）与 `body_text` 为 None → `None`（现行文字仅以「`data` 非 list」与「非 JSON」间接覆盖）。

### 必补 3（设计 §七-1 :258；票 §二 :37、§三-6 :83）——FakeUpstream `models-*` 臂选择机制未钉

探针 fetch 为 `GET upstream + "/v1/models"`（无 query 字符串），而现行 `do_GET` 的 `case=` 解析取 query（`_case` :240-242）。按现形制，探针取数永远命中默认扁平形制臂（canonical = None），`models-single` / `models-zero` / `models-multi` / `models-garbage` 臂永不被取数腿命中，T9/T11/T12 的端到端断言无从构造。设计 §七-1 仅写「新增 `/v1/models` 臂按 `case=` 区分（与 `do_POST` case 形制同族）」，未钉探针无 query 时的切换机制。

必补：架构席钉死 harness 选择机制——如模块级状态变量（如 `MODELS_CASE`，各臂设值后发请求、臂间重置）或计数切换臂——并钉重置纪律（臂间清零、与 `GET_THRU_HITS` delta 读数配合）；同时钉 `models-garbage` 臂的载荷形制（单枚 loaded 行 `id` 缺位，与必补 2 规则对位）。

---

## 观察项（不阻塞施工，施工席回流件须登记或随动）

- **O-1**：设计 §七-3 静态钉缺「`engine_canonical_model` / `engine_single_model` 代码 grep 零命中」一条（票 §三-8 :85 有）。建议补入设计钉面，保持两件静态钉对齐。
- **O-2**：取数腿首次/过期重取时主对话腿同步等待 ` _engine_fetch` 的 timeout 2s（:932 现读）。设计 §四-0-4「不阻塞主对话腿」应理解为失败不阻断（fail-soft）；施工席回流件登记该时延面。必补 1（a）方案采纳时此面放大，须一并登记。
- **O-3**：`_retry_predicates` 调用方在 `req_obj` 非 dict 时 `req_model` 的取值未钉（建议传 `None`，`_canonical_retry_obj` 非 dict → `None` 兜底已在 §二-3 :94 钉死）。
- **O-4**：票 §二-3 实例件填值句仅列 `alias400_retry` 与 `upstream_error_capture`，`upstream_error_max_bytes` 缺位取缺省 512 行为等价；建议补一句显式化，避免施工席漏读 §三-7。
- **O-5**：回流件 §③「写域自证」称设计/票正文两键残留仅限历史修订记录与退役声明——本席 grep 复核与之相符；§七-1 `models-single` 载荷的 `"models":[...]` 内容未钉具体行（解析只看 `data`，无碍）。
- **O-6**：`GET_THRU_HITS` 同时计入客户端直透 `/v1/models` 透传臂（:1229/:1532 先例），取数腿命中断言须用 delta 切片（:2432 先例）隔离；§七-1 已指「分开计数」，施工席回流件登记采用的切片口径。

---

## 复审结论

总体：**带条件通过**。必补 1～3 全部为设计/票面文字订正（可达性钉死、纯函数规则钉死、harness 机制钉死），无机制结构变更需求，闭合后直接派施工席。必补 1 须在施工前闭合（否则 T1/T2 断言无构造路径）；必补 2、必补 3 随必补 1 同批修订一并闭合。复审时本席只核修订 3 改形面与 B-1～B-5 落位，不重审已通过的记账/两腿/写域形制。

复审席不代改设计或票；必补项闭合由架构席执行，闭合后由 QA 席复核落位。

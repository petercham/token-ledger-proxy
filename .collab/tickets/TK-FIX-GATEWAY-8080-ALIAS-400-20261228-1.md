# 施工票 TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1：网关 8080 入口别名改写（主修复）＋400 兜底重试＋上游错误报文捕获

- 票号：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1
- 日期：2026-12-28（修订 1：2026-12-28，主修复改形为入口改写；修订 2：2026-12-28，闭合审计 B-1～B-5；修订 3：2026-12-28，canonical 来源改后端实时登记，双声明两键退役；修订 4：2026-12-28，闭合 QA 复审必补 1～3：重试腿强制重取、脏 id 单一 fail-closed 规则、FakeUpstream `models-*` 臂切换机制）
- 配套设计：`.collab/architect/设计-8080别名400重试-20261228.md` 修订 4（机制全文以设计件为准，本票为自包含施工约束）
- 证据基线：`.collab/evidence/GATEWAY-8080-MODEL-ALIAS-PASSTHROUGH-20261228.md`（取证时点 12-28 10:46）＋设计 §一-1.6 今日台账复核（6 条 400 同秒接续 5 条、两笔 model 均为别名）
- 席位：施工席执行，QA 席独立验收；主理人裁定 L1 缺省值（§三-7）与复现证据件前置（§一-2）。

## 一、背景

网关 8080 对话腿 `gateway/collector_proxy.py` do_POST :2678-2953 对上游请求逐字节透传，`model` 未读未改（:2738-2804、:2804），引擎 Basalt v0.10.0 单模型兜底本可服务任意非空别名；但 12-22~12-28 `error:400` 别名行 58 行（同别名同 fp 同日既成功又有 400，间歇性、单看 model 无法解释），且 400 错误报文从未取证（:2902-2911 只记 `error` 码、:2931 原样回样不落盘）。今日台账复核（设计 §一-1.6）定谳两条独立问题线：**别名透传隐患**（结构性，网关把别名发往 8787 靠引擎兜底）与 **400 触发字段**（今日 6 条 400 同秒接续成功 5 条、两笔 model 均为同一别名，证明 400 非 model 匹配层，触发字段未定谳）。本票实现三条腿：

1. **入口改写腿（主修复，修订 1 / 修订 3 改形）**：对话腿组装上游请求前（:2731 `req_obj` 解析后），若 `req_obj["model"]` 与后端实时登记的 canonical 不同，直接置为 canonical 再编码转发——上游只见在册名，别名永不发往 8787；`rec["model"]` 初值即 canonical，原别名只落 `rec["model_alias"]` 子键。canonical 来源唯一 = 取数腿 `GET upstream + "/v1/models"`、筛 `status.value == "loaded"` 行恰好 1 枚（§二-1-6），取数面缺位 / 非唯一时 fail-closed 不改写；不复写 config、不显式声明单模型前提。仅 `/v1/chat/completions` 生效。
2. **兜底重试腿**：改写未使能时，上游 400 至多重试 1 次，只改 `model` 为 canonical（与改写腿共用同一取数腿读数），其余 body 字节不变；仅 `/v1/chat/completions`、仅未发任何字节时、仅 canonical 在位时生效。改写使能时谓词恒假、自然不触发。
3. **诊断腿**：上游非 200 时把错误体截断落台账行 `upstream_error`，禁落请求体内容、key 明文、Authorization 头。

修复目标是用户面症状（别名请求不再间歇 400 报错），**禁**以 model 白名单/映射表为解。

### 1.1 逐行锚点（施工以现读为准，行号为设计落盘时读数）

- 首发：:2815 `resp = urlreq.urlopen(req, timeout=1800)`；首发 400 入口 :2816 `except urlerr.HTTPError as first`；absorb fit 判定 :2818-2844（fit 重发 :2843）；非 fit `raise` :2846。
- 终局错误：:2902 `except urlerr.HTTPError as e`；`data` 取法 :2907-2911（`first_body` 复用）；anthropic synth 改写 :2914-2930；回样 :2931 `_send_fixed`；连接错 :2932-2938。
- 落盘：:2941-2949 唯一 `recorder.write(rec)` 点；`rec` 初值 :2805-2807；成功覆盖 model :2898-2899。
- body 改写先例：:2753-2759 `stream_options.include_usage` 补键（重试须由已补键的 `req_obj` 派生，禁回原始字节）；absorb 辅助 `_overflow_plan` :2093-2124、`_fit_rewrite` :2135-2159、`_FIT_RE` :2090。
- 配置：`main()` :3261 `load_config` 一次性加载、`Handler.cfg = cfg` :3292——**旗标改动须重启网关生效，无热重载**。

### 1.2 复现前置输入（挂账，施工不等待；修订 1 改为验证腿）

复现席位直投 8787 做单变量扰动矩阵抓 400 报文，证据件 `GATEWAY-8080-MODEL-ALIAS-400-REPRO-20261228.md` **截至本票落盘未见落盘**。施工席**不等它**：入口改写腿 + 兜底重试腿 + 报文捕获腿按设计 §四/§六全量实现；若复现定谳为（甲）某字段触发，字段清洗分支**须待复现证据件落盘后另行修订票**再施工，禁凭猜测预置清洗规则；若（乙）复现不出 / 状态类，本票三腿独立成立。复现证据件**改为验证腿**：改写使能后实跑验证 400 是否消失，复现席任务另派，不阻塞本票施工。复现证据件落盘后施工席在回流件中登记「本票与复现结论的兼容性」一行。

### 1.3 既有先例

absorb fit 重放（:2833-2844）已有「400 后改 max 字段重发」先例；本票重试腿与之**互斥**（fit 优先、至多一发重发，设计 §五）。`absorb_engine_contract` 缺位 = 零行为变的缺省先例（:2729）。

## 二、写域（租约声明）

- 允许写：`gateway/collector_proxy.py`（仅对话腿 do_POST、探针取数腿区 :857-939 邻近新增 `_engine_models_snapshot` / `_canonical_from_models`、辅助函数区 :2093-2159 邻近新增纯函数）；`config.json`（新增 §二-3 三键，值按 §二-3 / 主理人裁定）；`config.json.example`（同键形制 + comment 说明）；`tests/selftest_proxy.py`（新增 T1-T13 臂 + FakeUpstream `/v1/models` 应答臂，复用现有 harness）。**禁**在 `config.json` / `config.json.example` 新增 `engine_canonical_model` / `engine_single_model` 两键（修订 3 退役）。
- **明确禁改**：`gateway/keyauth.py`（鉴权面零触）；引擎一切面（`C:/Work/LLM/Basalt/**`）；`gateway/plugins/**`（Comfy 插件面）；`gateway/` 其余模块；`docs/`、`.archive/`、`audits/`；key 册与 `config.json` 中既有 key 相关键（`auth_key_files` 等零动）；git 写操作（提交由主理人另行裁定）。
- 进程纪律：施工与自测只用 selftest harness 的临时端口与临时 ledger 目录（`UP_PORT 18787` / `PX_PORT 18080` 先例），**禁杀 / 重启在岗 8080 与 8787**；部署重启动作不在本票（主理人另行裁定）。

### 2.1 入口改写腿施工约束（主修复，修订 1 新增 / 修订 3 取数腿改形）

1. 落点：对话腿 `do_POST` :2731-2737 `req_obj` 解析后、:2753-2759 `stream_options.include_usage` 补键之前；**改写先行、补键在后**，均作用于同一 `req_obj`，最终只编码一次 `body`。
2. 使能谓词（设计 §四-0-2，签名 `_rewrite_predicates(cfg, path, req_obj, canonical)`）：`kind == "openai"`（`/v1/chat/completions`）、`alias400_retry` 为真（缺省提案 true）、canonical 在位（取数腿读数非 `None`）、`req_obj` 为 dict 且 `req_obj.get("model")` 与 canonical 不同。任一谓词假 → 不改写、逐字节对等（T12/T13）。
3. 改写：`_rewrite_model` 浅拷贝只改 `model` 键，其余键逐字保留；改写后 `rec["model"]` 初值（:2806）即 canonical，原别名只落 `rec["model_alias"]` 子键，**禁落请求体其他内容**；未改写行零新键。`gate_events` 的 `ev["model"]`（:2790）读 `req_obj` 现值，改写后为 canonical——回流件须坐实该读数。**改写证明钉死为三面合取**（T11 断言）：上游第一请求体 `model` == canonical **且** `model_alias` 在场 **且** `gate_events` 入闸行 `model` == canonical；台账终值 `model` 是 :2898-2899 上游响应 model 覆盖面读数，断言只验覆盖回归，禁以终值 `model` 作改写证明（设计 §四-0-3）。
4. canonical 名**禁硬编码**于代码（grep 钉死 §三-6）；多模型防护：loaded 行 ≥2 枚 → canonical = None → 改写腿整体失效（fail-closed，设计 §四-6）。
5. `/v1/messages`、`/v1/responses`、门分流、`_pass_post` **零触**；改写不触补键逻辑本体。
6. **取数腿 `_engine_models_snapshot(c, force_refresh=False)`**（设计 §四-0-4）：复用 `_engine_key`（:902-916）+ `_engine_fetch`（:919-939，timeout 2、失败 None）；`GET upstream + "/v1/models"`，解析 `data` 列表、筛 `status.value == "loaded"` 行：loaded 行恰好 1 枚且 `id` 非空字符串 → canonical；其余情形 → `None`。**`id` 脏值语义单一 fail-closed 规则（必补 2 钉死）**：`body_text` 为 `None` / 非 JSON / 顶层非 dict / `data` 缺位或非 list → `None`；逐行须为 dict 且 `status` 为 dict 且 `status.get("value") == "loaded"` 才计 loaded，非 loaded 行（含 `status` 脏值）不计、不影响结果；**任一 loaded 行的 `id` 缺位 / 非字符串 / 空串 → 整体 `None`**（禁跳过脏行取其余有效行）；loaded 行 0 或 ≥2 枚 → `None`。解析/筛选纯函数 `_canonical_from_models(body_text)` 剥离 IO（与 `_engine_models_snapshot` 共用同一规则，禁内联第二实现）。TTL 缓存 `_ENGINE_MODELS_TTL_S = 30.0`，沿 `_engine_gpu_snapshot`（:857-878）形制；**None 不入缓存纪律（必补 1-(a)）**：缓存只存成功的 canonical 字符串，取数结果为 `None` 时不写缓存（不更新缓存值与时间戳）；`force_refresh=True` 旁路 TTL 强制重取一次（仅重试判定段调用，§二-2-1）。全失败静默永不 raise；触发门仅 `alias400_retry` 为真且 `kind == "openai"`——**入口腿与重试判定段两处调用点均须先过此门（修订 5 R-1），入口腿已守、重试判定段返工补齐**。不读引擎启动配置文件、不探测 `multi`；`config.json` / `config.json.example` 禁新增 `engine_canonical_model` / `engine_single_model`。

### 2.2 兜底重试腿施工约束

1. 触发谓词七合取（设计 §四-1）：`code == 400`、`path == "/v1/chat/completions"`、`not responded and not gate_headers_sent`、重试使能（`alias400_retry` 为真 **且** canonical 读数在位，§二-3）、请求体 `model` ≠ canonical、未重试过、absorb fit 未命中。任一谓词假 → 现路径逐字节对等。改写使能时谓词 5 恒假 → 兜底重试自然不触发。**重试腿可达性钉死（必补 1 选 (a)，禁他法）**：入口改写读数取 TTL 缓存读数；首发 400 进入重试判定段时，调用方**先**以 `_engine_models_snapshot(c, force_refresh=True)` 强制重取一次（旁路 TTL、至多一次，同步等待上限 2s），谓词 4 的 canonical 取**本次强制重取读数**；强制重取仍为 `None` → 不重试。原「同一缓存读数」表述废止——重试腿端到端可达的唯一构造是「首取失败（None 不入缓存）→ 别名转发 → 400 → 强制重取成功 → 重试」（设计 §四-0-5）；`req_obj` 非 dict 时调用方传 `req_model=None`。**前置门（修订 5 R-1，技术所有权复核）**：`force_refresh` 调用须先过 `kind == "openai" and _retry_config(cfg)` 门，门外直接 `raise` 走外层终局，禁先取数后判谓词——`alias400_retry` 置假时对话腿 400 零 `/v1/models` GET（T14 断言）；现实现 :3042-3053 缺此门，工程师返工补齐。
2. 重发：由当前 `req_obj` 派生（`_canonical_retry_obj` 浅拷贝只改 `model`），headers 沿用首发 `headers`、`timeout=1800`、至多一发。重试段读入 `first_body` 的条件由 `_absorb and ...` 扩展为 `(_absorb or _retry_on) and first.code == 400 and not responded and not gate_headers_sent`；读取失败静默（`except Exception: first_body = b""`）。
3. 台账：重试实际发出时 `rec["model_retry"] = {"from": <原 model>, "to": <canonical>, "result": "ok" | <终局码>}`；未重试行零新键；改写腿与重试腿互斥（改写行不落 `model_retry`）。**一次逻辑请求只落一行**，禁为重试另落行。
4. 双 400 回样：**回样第一个 400**（理由见设计 §四-4；若主理人裁定回样第二个，只改本行与 T2 期望）。`upstream_error` 记第二个 400 报文——**重试终局捕获字节来源钉死**：重试重发抛错落外层 `except` 时 `first_body` 仍指首发字节，捕获禁直接用 `data` 复用的 `first_body`，须判别 `e is consumed_first` 为假后读第二个 HTTPError 的 `e.read()` 取终局报文（与 absorb fit 重发现状判别对齐；未重试时取 `first_body`，设计 §五-2 / §六-2）。回样面与捕获面互斥：回样取第一个、捕获取终局报文。
5. canonical 名**禁硬编码**于代码（grep 钉死 §三-6）；多模型防护：loaded 行 ≥2 枚 → canonical = None → 重试腿整体失效（设计 §四-6）。
6. 辅助函数 `_rewrite_model` / `_canonical_retry_obj` / `_retry_config` / `_capture_upstream_error` 落模块级（紧邻 `_fit_rewrite` :2135-2159 之后）；取数腿 `_engine_models_snapshot` / `_canonical_from_models` 落探针区（紧邻 `_engine_gpu_snapshot` :857-878 / `_engine_fetch` :919-939）。**谓词抽为可单测纯函数，签名钉死**：`_retry_predicates(cfg, code, path, responded, gate_headers_sent, req_model, canonical, retried, fit_hit)`（全部合取返回 `bool`；`canonical` 由调用方传入、谓词不做 IO；`gate_headers_sent=True` / `responded=True` 时返回 `False`）；`_rewrite_predicates(cfg, path, req_obj, canonical)`（入口改写谓词同形纯函数）。`_retry_config(cfg)` 只读 `alias400_retry`、不收谓词输入，谓词判定不在 `_retry_config` 内；T4 退化断言打谓词函数（设计 §二-3）。

### 2.3 config 键形制（提案缺省，L1 呈主理人裁定）

| 键 | 类型 | 提案缺省 | 语义 |
|---|---|---|---|
| `alias400_retry` | bool | `true`（入口改写缺省使能） | 改写 + 兜底重试总开关；缺位 → 取真；非 bool → `bool(v)` 收敛。**缺省 true + 取数面缺位（canonical 读数为 None）= 不改写**（fail-closed） |
| `upstream_error_capture` | bool | `true` | 报文捕获开关；缺位提案取真 |
| `upstream_error_max_bytes` | int | `512` | 截断上限（字节）；缺位 / 非 int / ≤0 → 512。**bool 值按非 int 收敛 → 512**（`bool` 是 `int` 子类，`isinstance(True, int)` 为真且数值值为 1，禁收敛为 1 字节上限；与 `_fit_rewrite` :2151 `isinstance(v, int) and not isinstance(v, bool)` 先例一致） |

修订 3 退役：`engine_canonical_model`、`engine_single_model` **摘除出键表**——canonical 由取数腿实时供给（设计 §四-0-4），单模型前提由 loaded 行数实测（§四-6）；施工席禁在 `config.json` / `config.json.example` 新增这两键。`config.json` 实例件填值：仅 `alias400_retry` 与 `upstream_error_capture` 的实例值**待主理人裁定**（§三-7）——裁定前施工席在 `config.json` 中按提案缺省填（`true` / `true`），并在回流件中登记待裁项；`engine_canonical_model` 实例填值与 `engine_single_model` 填真两项**取消**。`config.json.example` 同步增键与 comment 说明（旗标改动须重启网关生效）。

### 2.4 报文捕获施工约束

1. 触发：对话腿上游非 200（:2901 非 200 响应、:2902 HTTPError 终局）；连接错（:2932）无上游报文不落。仅 `upstream_error_capture` 为真。
2. **重试终局捕获字节来源钉死**：重试重发抛错落外层 `except` 时 `first_body` 仍指首发字节，捕获禁直接用 `data` 复用的 `first_body`——须判别 `e is consumed_first` 为假后读第二个 HTTPError 的 `e.read()` 取终局（第二个 400）报文；未重试时取 `first_body`；absorb fit 重发失败时 `e is consumed_first` 为假、`e.read()` 自然取到 fit 重发终局报文（与 fit 重发现状对齐，设计 §五-2 / §六-2）。
3. `_capture_upstream_error(data, limit)`：只收 `(data, limit)`；前 `limit` 字节截断；JSON 解析成功且顶层 dict → 只保留 `error` 子键；解析失败 → 截断原始字节 `utf-8` 解码 `errors="replace"`。**禁落请求体、key 明文、Authorization 头**（函数签名结构上触达不到）。
4. 捕获失败静默（`try/except Exception: pass`），不影响回样与落盘。

## 三、验收标准

1. **T1 兜底重试成功（改写未使能时）**：**必补 1-(a) 构造（钉死）**：发 POST 前设 `MODELS_SEQUENCE = ["models-fail", "models-single"]`，首发入口取数失败（None 不入缓存）→ 别名逐字节转发 → 首发 400 → 重试判定段 `force_refresh` 强制重取命中 `models-single`（canonical 在位）→ 重试 200（**响应 model 置哨兵值 `"fake-model"`**，与 canonical 不同）；客户端 200；upstream 对话腿命中 2 次；第二次请求体 `model` == canonical、其余键与首发逐字一致（含 `stream_options.include_usage`）；`MODELS_HITS` delta == 2；ledger 一行 `error` 缺位、`model_retry.result == "ok"`、`model` == 哨兵值 `"fake-model"`（只验 :2898-2899 响应覆盖回归；重试证明靠 upstream 命中 2 次 + 第二请求体 `model` 断言，禁以台账终值 `model` 作证明）；发后 `_reset_models_state()`。
2. **T2 双 400 回样**：**必补 1-(a) 构造（同 T1，钉死）**：`MODELS_SEQUENCE = ["models-fail", "models-single"]`，首取失败 → 别名转发 → 首发 400-A → 强制重取成功 → 重试 400-B；客户端回样 == 400-A（提案）；upstream 对话腿命中 2 次；`MODELS_HITS` delta == 2；ledger 一行 `error == 400`、`upstream_error` 为 400-B 截断报文、`model_retry.result == 400`（捕获字节来源：重试终局读第二个 HTTPError 的 `e.read()`，禁复用 `first_body` 首发字节，§二-2-4 / §二-4-2）；发后 `_reset_models_state()`。
3. **T3 非 400 不重试**：401 / 429 / 500 各一；**显式声明捕获开关取值**：`upstream_error_capture` 缺省取真（提案）；客户端原样回样；upstream 命中 1 次；无 `model_retry`；`upstream_error` **在场**（缺省 true 捕获腿生效）。
4. **T4 流式已发字节不重试**：`gate_headers_sent` 先行场景客户端不收到第二响应头、upstream 命中 1 次；若构造不出心跳先行场景，退化为谓词纯函数单测：`_retry_predicates(cfg, 400, "/v1/chat/completions", responded=False, gate_headers_sent=True, req_model="别名", canonical="fake-canonical", retried=False, fit_hit=False)` 返回假、且 `responded=True` 时返回假（纯函数签名见 §二-2-6；`canonical` 由调用方传入、谓词不做 IO；`_retry_config` 只读 `alias400_retry`、不收谓词输入）。两种形态须在回流件中登记采用哪种。
5. **T5 报文捕获截断与零泄漏**：上游 400 报文 > 512 字节；`upstream_error` 长度 ≤ 上限；非 `error` 顶层字段不落；静态钉：`_capture_upstream_error` 函数体不引用 `self.headers` / `Authorization` / `upstream_key_env` / 请求 `body`；**bool 子类臂**：`upstream_error_max_bytes: true` 时 `upstream_error` 长度 ≤ 512（非 1 字节，§二-3）。
6. **T6-T13**：T6 请求 `model` == canonical（`models-single` 臂）→ 400 不重试；**T7 开关缺位零回归（单形态断言，缺省提案真值：`alias400_retry` 缺省 true、`upstream_error_capture` 缺省 true；FakeUpstream `/v1/models` 回扁平形制 → canonical = None）**：400 原样回样、upstream 命中 1 次；ledger 行与改动前逐键一致**除** `upstream_error` 在场一项——`upstream_error` **在场**、`model_retry` **缺位**、`model` / `model_alias` 缺位（取数面缺位 fail-closed）；若主理人裁定 `upstream_error_capture` 缺省 false，再只改 T7 这一行期望为 `upstream_error` 缺位，禁再挂二选一（§三-7）；T8 absorb fit 锚命中 → 只走 fit、无 `model_retry`；**T9 多模型防护（loaded ≥2 臂）**：`models-multi` 臂 + `alias400_retry` 真 → 无重试、upstream 命中 1 次、无 `model_alias` / `model_retry`；**T10 `/v1/messages` 400** → 无重试（`models-single` 臂下 `/v1/models` 取数调用 0 次，触发门 `kind == "openai"`）；**T11 入口改写臂**：别名请求 + `models-single` 臂（canonical = `"fake-canonical"`）+ `alias400_retry` 真 → upstream 命中 **1 次**，上游请求体 `model` == canonical、其余键逐字一致；改写证明三面合取：`model_alias` 在场 **且** 上游第一请求体 `model` == canonical **且** `gate_events` 入闸行 `model` == canonical；200 响应 model 置哨兵值 `"fake-model"`、ledger `model` == 哨兵值（只验响应覆盖回归）、无 `model_retry`；`MODELS_HITS` delta == 1（专用 proxy 子进程内断言 TTL 缓存，设计 §七-1）；**必补 2 脏 id 臂**：`_canonical_from_models` 纯函数断言——`body_text` 为 `None` → `None`、`data` 缺位 → `None`、一枚有效 loaded + 一枚 loaded 但 `id` 缺位 → 整体 `None`、一枚 loaded `id` 为空串 / 非字符串 → `None`；**T12 取数面缺位零改写**：`models-zero`（零 loaded）/ `models-fail`（401）/ `models-garbage`（`data` 缺位扁平形制）/ `models-bad-id`（loaded 行 `id` 缺位）四臂别名请求 → 别名原样转发、upstream 命中 1 次、ledger 无 `model_alias` / `model_retry`；各臂发 POST 前设 `MODELS_MODE`、发后 `_reset_models_state()`、`MODELS_HITS` delta == 1；**T13 已是 canonical 无改写**：请求 `model` == `"fake-canonical"` + `models-single` 臂 → ledger 无 `model_alias` / `model_retry`。**T14 开关关闭零取数（修订 5 R-1）**：`alias400_retry=false` 配置重启段 + 对话腿 400（`models-single` 臂在位，证明取数门先于谓词）→ `MODELS_HITS` delta == 0、upstream 对话命中 1 次、无 `model_retry`、无 `model_alias`、回样原样 400；与 T4 纯函数侧 `_retry_config(False) is False` 互补。**FakeUpstream `/v1/models` 臂切换机制（必补 3 钉死）**：探针 fetch 无 query，臂选择不走 `case=`——模块级 `MODELS_MODE` / `MODELS_SEQUENCE` / `MODELS_HITS`，`do_GET` 先判 `urlparse(self.path).path == "/v1/models"`（通用 `case=` 分支之前），序列非空时 `pop(0)`、耗尽回落 `MODELS_MODE`、未设回落现行扁平形制零回归；发 POST 前设状态、发后 `_reset_models_state()` 复位，命中断言用 delta 切片口径；TTL 缓存断言在专用 proxy 子进程内做（设计 §七-1）。
7. **L1 裁定项（验收基准）**：`alias400_retry` 缺省值（提案 true，含「缺省 true + 取数面缺位 = 不改写」语义）、`upstream_error_capture` 缺省值、`upstream_error_max_bytes` 缺省值、双 400 回样取首 / 取末——验收以主理人裁定值为准；裁定前施工按设计 §三 / §四-4 提案值实现并在回流件登记待裁项。裁定变更只动 §二-3 缺省表与 T2 / T7 期望，禁改状态机结构。`engine_canonical_model` 实例填值与 `engine_single_model` 填真两项**取消**；取数 TTL 30s 执行层自决（§L2）。
8. **静态钉**：`grep -n "muse-glimmer-1.5-30b" gateway/collector_proxy.py` 零命中（canonical 名不硬编码，修订 3 后取数腿供给）；`grep -n "model" gateway/keyauth.py` 零命中；`grep -n "_rewrite_model" gateway/collector_proxy.py` 命中面仅对话腿与辅助函数定义；`grep -n "engine_canonical_model\|engine_single_model" gateway/collector_proxy.py` 零命中（双声明两键退役，代码不读）；`tests/selftest_proxy.py` 全量 PASS（既有臂零回归）；既有 `absorb` 臂（:2041-2085 先例）零回归。
9. **写域复核**：`git status` 仅 `gateway/collector_proxy.py`、`config.json`、`config.json.example`、`tests/selftest_proxy.py` 有改动；`git diff` 无 `gateway/keyauth.py`、插件面、引擎面、docs 面。
10. **回归面**：改动前后各跑一次 `python tests/selftest_proxy.py` 全量；结果在回流件登记（PASS 数 / 失败臂 / T4 采用形态 / 复现证据件兼容性一行）。

## 四、部署说明（不在本票执行）

旗标改动须重启网关（`main()` :3261 一次性加载，无热重载）。上线顺序建议：先开 `upstream_error_capture`（诊断腿，零回样影响）观察一日至两日 `upstream_error` 归因 → 再重启使 `alias400_retry` 缺省 true 生效，入口改写随后端实时登记自动使能（canonical 由取数腿供给，无需填值）；任一腿异常可整体关闭回滚（`alias400_retry` 置假 = 逐字节对等现状）。本票施工席只落代码与配置实例值，**不重启在岗进程、不部署**；部署窗口由主理人裁定。

## 修订记录

**修订 1（2026-12-28）**：按用户新裁定主修复改形——原「400 后至多重试 1 次、改 model 重发」降格为兜底（§二-2），新增入口改写腿为 §二-1 主修复（:2731 `req_obj` 解析后、补键之前置 canonical，`rec["model"]` 初值即 canonical、原别名落 `rec["model_alias"]`）；`alias400_retry` 缺省提案由 false 改为 true（§二-3，含「缺省 true + 双声明缺位 = 不改写」fail-closed 语义）；验收增补 T11–T13（§三-6）；§一-2 复现证据件改为验证腿（改写使能后实跑验证 400 是否消失，复现席任务另派）。写域不变；报文捕获腿（§二-4）零改。

**修订 2（2026-12-28）**：闭合 QA 审计判词「带条件通过（必补 5 项）」B-1～B-5 + O-1。只闭合必补项，§二-1 入口改写主修复形制、谓词集、两腿互斥、§二-4 捕获腿既定形制一律不改形、不重开；L1 提案清单维持修订 1 原案不变（`alias400_retry` 缺省 true、`upstream_error_capture` 缺省 true / 512、双 400 回样取首、实例填值与填真部署时裁定）。

| 必补项 | 闭合落位（票） | 闭合落位（设计） |
|---|---|---|
| B-1 响应覆盖掩盖改写断言 | §二-1-3（三面合取钉死）、§三-1（哨兵值）、§三-6 T11（哨兵值 + 三面合取 + `gate_events` 入闸行断言） | §四-0-3、§七-2 T1 / T11 |
| B-2 重试终局捕获字节来源 | §二-2-4、§二-4-2（新增触发面第 2 条）、§三-2 | §五-2、§六-2 |
| B-3 T7 断言形态收敛 | §三-3（显式开关取值，`upstream_error` 在场）、§三-6 T7（单形态） | §七-2 T3 / T7 |
| B-4 T4 退化谓词纯函数落点 | §二-2-6（`_retry_predicates` / `_rewrite_predicates` 签名钉死）、§三-4 | §二-3、§七-2 T4 |
| B-5 bool 子类收敛 | §二-3 键表、§三-5（bool 臂） | §三-3.1、§七-2 T5 |
| O-1 防误读说明 | — | §一-1.6 |

**修订 3（2026-12-28）**：按用户新裁定 canonical 来源改后端实时登记——新增取数腿 `_engine_models_snapshot`（复用 `_engine_key` / `_engine_fetch`，`GET upstream + "/v1/models"` 筛 `status.value == "loaded"` 行恰好 1 枚即 canonical，TTL 30s、全失败静默）；`engine_canonical_model`、`engine_single_model` 双声明两键从键表、谓词、真值表、静态钉、T9/T12 一律退役，多模型防护改为 loaded 行数实测；`_rewrite_predicates` / `_retry_predicates` 签名随 canonical 读数移动，`_retry_config` 只读 `alias400_retry`；测试面重订 FakeUpstream `/v1/models` 应答臂（`models-single` / `models-zero` / `models-multi` / `models-fail` / `models-garbage`）、T9 loaded ≥2 臂、T12 取数面缺位三臂。记账、兜底重试、报文捕获、双 400 回样取首、absorb 互斥不动。L1 清单取消 `engine_canonical_model` 实例填值与 `engine_single_model` 填真两项。

| 必补项 | 修订 2 落位 | 修订 3 落位 | 是否仍成立 |
|---|---|---|---|
| B-1 响应覆盖掩盖改写断言 | §二-1-3（三面合取）、§三-1、§三-6 T11 哨兵值 | 哨兵值 + 三面合取原样保留；canonical 由取数腿供给（`fake-canonical`） | **成立**，落位不变 |
| B-2 重试终局捕获字节来源 | §二-2-4、§二-4-2、§三-2 | 捕获腿零改 | **成立**，落位不变 |
| B-3 T7 断言形态收敛 | §三-3、§三-6 T7 单形态 | 单形态原样保留；前提改为三新键缺位 + `/v1/models` 扁平形制 → canonical = None | **成立**，落位不变 |
| B-4 T4 退化谓词纯函数落点 | §二-2-6 签名钉死、§三-4 | 签名随 canonical 读数移动，谓词不做 IO；取数解析另剥 `_canonical_from_models` | **成立**，签名移动、纯函数原则不变 |
| B-5 bool 子类收敛 | §二-3 键表、§三-5 | `upstream_error_max_bytes` 键行未动（五键减双声明为三键） | **成立**，落位不变 |
| O-1 防误读说明 | §一-1.6 | §一-1.6 未动 | **成立**，落位不变 |

**修订 4（2026-12-28）**：闭合 QA 复审判词「带条件通过（必补 3 项）」。只闭合必补 1～3，§二-1 入口改写主修复形制、谓词集、两腿互斥、§二-4 捕获腿、双 400 回样取首、写域一律不重开；必补 1 选 **(a)**（端到端重试可达性保留）。

| 必补项 | 选型 / 规则 | 闭合落位（票） | 闭合落位（设计） |
|---|---|---|---|
| 1 T1/T2「同一缓存读数」不可达 | **(a)** None 不入缓存 + 重试强制重取（`force_refresh` 旁路 TTL，至多一次）；原「同一缓存读数」表述废止 | §二-1-6 :48、§二-2-1 :52、§三-1 :78、§三-2 :79 | §二-3 :96/:105、§四-0-4 :159-160、§四-0-5 :163、§四-1 :172、状态机 :183、§七-2 T1 :274 / T2 :275 |
| 2 `_canonical_from_models` 脏 `id` 自相矛盾 | 单一 fail-closed 规则：任一 loaded 行 `id` 缺位 / 非字符串 / 空串 → 整体 `None`；pin `body_text` 为 `None` 与 `data` 缺位两臂 | §二-1-6 :48、§三-6 :83 | §二-3 :97-102、§四-0-4 :159、§七-2 T11 :284 / T12 :285 |
| 3 FakeUpstream `models-*` 臂选择机制未钉 | 模块级 `MODELS_MODE` / `MODELS_SEQUENCE` / `MODELS_HITS`；`do_GET` 先判 `/v1/models`，序列 `pop(0)`、耗尽回落 `MODELS_MODE`、未设回落扁平形制零回归；发后 `_reset_models_state()` 复位；`MODELS_HITS` delta 切片；TTL 断言专用 proxy 子进程 | §三-6 :83 | §七-1 :263-268、§七-2 T1/T2/T11/T12 |

选 (a) 取舍理由：强制重取只发生在首发 400 之后、至多一次、同步等待上限 2s（`_engine_fetch` timeout 2 先例），不进入 200 快路径；None 不入缓存使首取瞬时失败不把 `None` 锁死 30s，成本仅 TTL 内重复取数（取数失败场景）。(b) 退化为谓词级单测会丢失「首取失败 → 强制重取 → 重试」真实时序的端到端回归面，故未采纳。L1 清单维持修订 3 更新不变。

**修订 5（2026-12-28，技术所有权复核）**：架构席独立复核六项技术选择（`.collab/architect/技术所有权复核-8080别名400-20261228.md`），五项确认、一项修订。修订 R-1：重试判定段 `force_refresh` 调用前置门缺位——现实现 :3042-3053 在 `elif not plan and first.code == 400 … and kind == "openai":` 内无条件强制取数，谓词才判 `alias400_retry`；入口腿（:2918）与 `first_body` 读入条件（:3013）已带 `_retry_config(cfg)` 门，唯独本段未带。`alias400_retry` 置假时对话腿 400 仍发一次 `/v1/models` GET（最坏 ≤2s），违反 §二-1-6 / §二-2-1 触发门钉死与 §四「置假 = 逐字节对等现状」回滚承诺。闭合落位：§二-1-6、§二-2-1（前置门钉死）、§三-6 增 T14 开关关闭零取数臂；设计 §四-0-4、§四-1 谓词 4、§七-2 T14 同步。返工范围：`gateway/collector_proxy.py` 重试判定段 1 处前置门 + `tests/selftest_proxy.py` 增 T14；谓词签名、状态机、取数腿、config 键零改，T1–T13 零回归预期。工程师按本修订返工，QA 复审修订 5 闭合后方可独立验收。

# 回流件 TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1：8080 别名 400 修复施工

- 票 ID：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1
- 席位 ID：alias400-eng（工程师席）
- 实例 ID：alias400-eng（一票一新鲜实例）
- 回流态：**完成**
- 完工 HEAD：`b8a5a41`（未提交、不 push——入链另派）
- commit：无（未提交）
- 施工基线：设计 `.collab/architect/设计-8080别名400重试-20261228.md` 修订 4（69,630 字节，现读全文）+ 票 29,757 字节 + QA 复审判词「通过可施工」

## ① 完成范围（文件级，与票 §二逐条核销）

写域四件全部施工，落点行号以现读为准：

### `gateway/collector_proxy.py`（3377 → 3634 行）

1. **取数腿**（探针区，紧邻 `_engine_gpu_snapshot` :857-878 / `_engine_fetch` :919-939 之后）：
   - `_ENGINE_MODELS_TTL_S = 30.0`（:886）+ `_engine_models_cache`（仅成功 canonical 入缓存）。
   - `_canonical_from_models(body_text)`（:890）：纯函数，单一 fail-closed 规则——None / 非 JSON / 顶层非 dict / `data` 缺位或非 list → None；行须 dict 且 `status` 为 dict 且 `status.get("value") == "loaded"` 才计 loaded；任一 loaded 行 `id` 缺位 / 非字符串 / 空串 → 整体 None；恰好 1 枚 → 返回 id，0 或 ≥2 → None。
   - `_engine_models_snapshot(c, force_refresh=False)`（:925）：复用 `_engine_key` + `_engine_fetch`（timeout 2、失败 None），`GET upstream + "/v1/models"`；TTL 内命中零上游调用；None 不写缓存（不更新值与时间戳）；`force_refresh=True` 旁路 TTL 至多一次；全失败静默永不 raise。
2. **纯函数区**（紧邻 `_fit_rewrite` 之后，:2234-2326）：`_retry_config`（只读 `alias400_retry`，缺位取真、非 bool 按 `bool(v)` 收敛）、`_upstream_error_config`（`upstream_error_capture` 缺位取真；`upstream_error_max_bytes` 缺位 / 非 int / ≤0 → 512，bool 按非 int 收敛）、`_rewrite_predicates(cfg, path, req_obj, canonical)`、`_retry_predicates(cfg, code, path, responded, gate_headers_sent, req_model, canonical, retried, fit_hit)`、`_rewrite_model` / `_canonical_retry_obj`（只动 `model` 一个键）、`_capture_upstream_error(data, limit)`（前 limit 字节截断；解析成功且顶层 dict 只保留 `error` 子键；解析失败保留截断原始字节 `utf-8` errors=`replace`）。
3. **入口改写腿（主修复）**：`do_POST` `req_obj` 解析后（:2908-2924）、`stream_options.include_usage` 补键之前；触发门仅 `kind == "openai"` 且 `alias400_retry` 为真；改写只置键不编码，补键段后单次编码（禁双重编码）；改写后 `rec["model"]` 初值即 canonical（:2806 读 `req_obj` 现值），原别名只落 `rec["model_alias"]` 子键（:3005）；`gate_events` 入闸行 `ev["model"]` 读 `req_obj` 现值自动为 canonical；改写腿只改写不记 `model_retry`。
4. **兜底重试腿（降格）**：首发 `except HTTPError` 内 fit 判定先行；fit 未命中才进重试判定——先 `_engine_models_snapshot(cfg, force_refresh=True)` 强制重取一次（入口改写读数不用于谓词 4），七谓词全真才至多重试 1 次；重试 body 由当前 `req_obj` 派生（`_canonical_retry_obj`，保留 `include_usage` 补键），headers 沿用首发、timeout 1800；`retried` 标志与 `model_retry` 台账键两腿共用；重试终局读第二个 HTTPError 的 `e.read()` 落 `_retry_terminal_body`，外层 `except` 回样取首发 `first_body`、捕获取终局报文（禁复用 `first_body` 首发字节）。首发读入条件由 `_absorb and ...` 扩展为 `(_absorb or (kind == "openai" and _retry_config(cfg))) and first.code == 400 and not responded and not gate_headers_sent`；plan 判定仍只在 `_absorb` 内（absorb 关时 fit 零行为变）。
5. **报文捕获腿（§六）**：上游非 200 固定体/SSE 响应（:3138）与 `except HTTPError` 终局（:3182）落 `upstream_error` 子键，仅 `upstream_error_capture` 为真；捕获失败静默 `try/except Exception: pass`；连接错（`except Exception`）无上游报文不落；一次逻辑请求只落一行，`recorder.write(rec)` 唯一落盘点不变。

### `config.json` / `config.json.example`

- `config.json`（:13-15）：新增 `alias400_retry: true`、`upstream_error_capture: true`、`upstream_error_max_bytes: 512`。
- `config.json.example`（`absorb_engine_contract` 之后）：同三键 + comment 追加旗标说明（须重启网关生效、缺省 true + 取数面缺位 fail-closed、bool 按非 int 收敛）。
- **禁新增退役两键**：`engine_canonical_model` / `engine_single_model` 两件均零命中（已验）。

### `tests/selftest_proxy.py`（3440 → 3877 行）

- `FakeUpstream.do_GET`：`/v1/models` 先判（通用 `case=` 之前），模块级 `MODELS_MODE`（默认 None）/ `MODELS_SEQUENCE`（默认 []）/ `MODELS_HITS`（默认 []），序列 `pop(0)`、耗尽回落 `MODELS_MODE`、未设回落现行扁平形制零回归；六模式载荷 `models-single` / `models-zero` / `models-multi` / `models-fail` / `models-garbage` / `models-bad-id`；`_reset_models_state()` 复位；命中断言用 delta 切片。
- 新增 `a400*` case 族（`a400fit` / `a400first` / `a400second` / `a400any` / `a400big` / `a400alias` / `a400already` / `a400alias200` / `a400msg`），自带 pre 计数。
- T1–T13 臂（:2296 起）：T1/T2 必补 1-(a) 构造 `MODELS_SEQUENCE = ["models-fail", "models-single"]`；T4 退化谓词单测；T5 截断 + bool 子类臂；T6/T7/T9/T10/T11/T12/T13/T8（fit 优先互斥）。

## ② 未完范围／阻塞点

无。

## ③ 验收自测读数

- **全量自测**：`python tests/selftest_proxy.py` → **122/123 PASS**（唯一 FAIL 为基线既有 `keydist ③-7` 编码守卫：`MANIFEST.md` 全 LF 污染，非本票写域；HEAD 基线对照同为 98/100，基线时 `collector_proxy.py` / `selftest_proxy.py` 行尾亦未通过守卫）。
- **T1–T13 全部 PASS**（run4.log 逐行）：T1 `mh_delta=2 hits=2 second_model=fake-canonical rest_equal=True row_retry result ok row_model=fake-model`；T2 回样 `first-400-A`、`upstream_error` 记 `second-400-B`、`model_retry.result == 400`；T3 401/500 命中 1 次、`upstream_error` 在场；T4 谓词 `gate_headers_sent=True` / `responded=True` → False；T5 截断 ≤512 字节 + 纯函数只保留 `error` + bool 子类臂 512；T6 已是 canonical 无重试；T7 键缺位 + 扁平形制仅 `upstream_error` 在场；T9 loaded ≥2 无重试；T10 `/v1/messages` 无重试且 `/v1/models` 取数 0 次；T11 三面合取（上游第一请求体 `model` == canonical 且 `model_alias` 在场且 `gate_events` 入闸行 `model` == canonical，`mh_delta=1`，`model` 终值哨兵 `fake-model`）；T12 四臂别名逐字节透传；T13 已是 canonical 无改写；T8 fit 重发 2 次、无 `model_retry`。
- **静态钉**（grep 三件零命中）：`grep -n "muse-glimmer-1.5-30b" gateway/collector_proxy.py` 零命中；`grep -n "engine_canonical_model\|engine_single_model" gateway/collector_proxy.py` 零命中；`grep -n "model" gateway/keyauth.py` 零命中。另钉 `_capture_upstream_error` 函数体不含 `self.headers` / `Authorization` / `upstream_key_env` / `body`（selftest 静态钉 PASS）。
- **既有臂零回归**：absorb（INTK-0080 A/B/C/C2/A-2）与 GET 401 / Content-Encoding 透传臂全部 PASS。

## ④ 边界申报

- 写域仅四件：`gateway/collector_proxy.py`、`config.json`、`config.json.example`、`tests/selftest_proxy.py`。`config.json` 在 HEAD 未跟踪（既有状态）；其余三件为 `git diff` 唯一改动（另有 6 件既存未提交改动，非本票触碰）。
- **L2 自决三项登记**（主理人自决，施工即按此实现）：① `alias400_retry` 缺省 **true**（含「缺省 true + 取数面缺位 = 不改写」fail-closed 语义：取数失败 / loaded 行 0 或 ≥2 → 逐字节原样转发）；② `upstream_error_capture` 缺省 **true**、`upstream_error_max_bytes` 缺省 **512**（字节截断；bool 值按非 int 收敛 → 512）；③ 双 400 回样取**第一个** 400（捕获腿记第二个 400 报文，与回样互补）。另：取数 TTL `_ENGINE_MODELS_TTL_S = 30.0`（执行层自决）；canonical 名代码内零硬编码。
- 未提交、不 push、不杀 8080 进程（入链与部署另派）。
- **偏差／观察项**（非阻塞）：
  1. T5：报文 > 512 字节时截断后 JSON 解析失败，按设计 §六-2 保留截断原始字节（字符串形态、长度 ≤ 512）；`should-not-land` 等非 error 字段在截断面内可能残留——「解析成功只保留 `error` 子键」由 ≤512 纯函数断言钉死。实现与设计一致，T5 断言按此双形态拆分。
  2. QA 复审观察项 O-1（票 §一-2 背景句「共用同一取数腿读数」措辞与 §二-2-1 分读数纪律张力）：施工以票 §二-2-1 / 设计 §四-0-5 为准（入口 TTL 缓存读数与重试判定强制重取读数分开），代码按此实现。
  3. T8 拟用既有 `fit200` case，但其 pre 计数已被 INTK-0080 A 臂耗尽（恒 200 首发），改用独立 `a400fit` case（首发 FIT 报文、重发 200）保住 fit 优先互斥回归面。
  4. 自测 harness 中 `main()` 补 `global MODELS_MODE, MODELS_SEQUENCE, MODELS_HITS` 声明（原缺失会局部遮蔽，模式赋值不生效）——harness 面修复，断言语义不变。
  5. `do_GET` `/v1/models` 先判臂仅在 `MODELS_SEQUENCE` / `MODELS_MODE` 已设时接管；未设时落回既有 `case=401` / `case=gzip` 形制（既有 GET 锁零回归）。

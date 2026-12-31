# QA 验收：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1（8080 别名 400 修复，含设计修订 5）

- 席位：QA 独立验收席（沈得严 · alias400-verify）
- 日期：2026-12-28
- 验收对象：HEAD `b8a5a41` 之上未提交工作树（设计修订 5 定版 + 票修订 5 + 两份施工回流 + 修订 5 复审判词「修订 5 闭合通过」）
- 性质：独立验收——零改代码、零进程操作（未杀/重启 8080 或任何宿主）、零 key 册触碰。结论以现读代码与独立跑测为据，不复述回流/复审结论。
- 验收依据：施工票 §三 验收清单（T1–T14 + 静态钉 + 写域复核）；设计件 `.collab/architect/设计-8080别名400重试-20261228.md` 修订 5。

## 总体结论：验收通过，可部署

本票四件写域内改动逐项与 §三 对位：入口改写、兜底重试、报文捕获、取数腿、修订 5 R-1 前置门与 T14 全部现读属实；独立全量跑测 123/124 PASS、T1–T14 全部 PASS；唯一 FAIL 经 HEAD 基线对照定谳为本票施工前已存在的基线问题（`keydist ③-7`，`MANIFEST.md` 编码污染，非本票写域）。config.json 三键已在位。必补清单：无（仅登记观察项 2 枚，不阻塞部署）。部署动作（单杀 8080 换件）不在本验收执行，由部署席按放行闸另行执行。

## 1. 写域边界 —— 通过

- `git status` 已跟踪改动共 9 件，其中本票 3 件：`gateway/collector_proxy.py`（+283 行）、`config.json.example`（+3 键）、`tests/selftest_proxy.py`（+461 行）。
- `config.json` 为 `.gitignore:4` 忽略的未跟踪实例件（HEAD 无此文件），三键现读在位（见 §4），属票面写域。
- 其余 6 件已跟踪改动经 diff 现读：`tests/selftest_comfy_split_parity.py` / `selftest_condcache_writeback.py` / `selftest_condcache_writeback_decouple.py` / `selftest_media_profile.py` / `selftest_scalar_return.py` / `selftest_te_sm_adapt_v2.py` 均为同一处解释器路径改名（`C:/Work/ComfyUI-cu130/python/python.exe` → `py-base-cu130/python/python.exe`，ENV-RENAME-BASE 票面），非本票触碰。
- `gateway/keyauth.py`、`gateway/plugins/**`、引擎面、`docs/`、`audits/` 零改动；`.collab/` 为文书面。无其他代码文件被本票改动。

## 2. 代码现读核验 —— 通过

- **取数腿**（:886-945）：`_canonical_from_models` 纯函数单一 fail-closed 规则——None/非 JSON/顶层非 dict/`data` 缺位或非 list → None；仅 dict 行且 `status` 为 dict 且 `status.get("value")=="loaded"` 计 loaded；任一 loaded 行 `id` 缺位/非字符串/空串 → 整体 None；恰好 1 枚返回 id，0 或 ≥2 → None。`_engine_models_snapshot` TTL 30.0s，None 不写缓存，`force_refresh` 旁路 TTL，全失败静默永不 raise。
- **纯函数区**（:2234-2329）：`_retry_config` 缺位取真、非 bool 按 `bool(v)` 收敛；`_upstream_error_config` 上限缺位/非 int/≤0 → 512，`isinstance(limit, bool)` 先行排除 → bool 收敛 512；`_rewrite_predicates` / `_retry_predicates` 签名与票 §二-2-6 钉死一致、谓词不做 IO；`_rewrite_model` / `_canonical_retry_obj` 浅拷贝只动 `model`；`_capture_upstream_error(data, limit)` 输入面仅两参，截断 → 解析成功且顶层 dict 只保留 `error` 子键，否则截断原始字节解码。
- **入口改写腿**（:2918-2924）：门 `kind == "openai" and _retry_config(cfg)`，TTL 缓存读数 → 谓词 → `_rewrite_model`；改写先行、补键在后、单次编码（补键分支与 `_rewritten` 分支二选一）；`rec["model_alias"]` 仅改写实际发生时落键（:3004-3005）；`gate_events` 入闸行 `ev["model"]` 读 `req_obj` 现值（:2979，位于改写后），改写后为 canonical。
- **兜底重试腿**（:3013-3084）：first_body 读入条件含 `(_absorb or (kind == "openai" and _retry_config(cfg)))`；fit 判定先行；修订 5 前置门 `and kind == "openai" and _retry_config(cfg)` 在 `elif` 条件内，`force_refresh=True` 取数（:3057）只在门内执行，门外落 `else: raise`，禁先取数后判谓词；重试由当前 `req_obj` 派生、headers 沿用首发、timeout 1800、至多一发；重试终局 `_retry_terminal_body = _retry_err.read()`（:3077），外层 except 回样取 `first_body` 首发字节、捕获取终局报文（:3156-3161），`e is consumed_first` 判别未重试时取 `first_body`。
- **捕获腿**（:3142-3147、:3186-3191）：非 200 固定体/SSE 与 HTTPError 终局两落点，仅 `upstream_error_capture` 为真，捕获失败静默；连接错 `except Exception`（:3193）无上游报文不落。
- **静态钉**：`grep -c "muse-glimmer-1.5-30b" gateway/collector_proxy.py` = 0（canonical 名零硬编码）；`grep -c "engine_canonical_model\|engine_single_model"` = 0（双声明两键退役）；`grep -c "model" gateway/keyauth.py` = 0；`_rewrite_model` / `_canonical_retry_obj` 命中面仅定义 + 对话腿两调用点（:2922、:3062）。

## 3. 逐项验收票 §三 —— 通过（独立跑测读数见 .scratch/alias400-verify-selftest.log）

| 验收项 | 读数 / 判据 | 结论 |
|---|---|---|
| T1 兜底重试成功（必补 1-(a) 构造） | `mh_delta=2 hits=2 first_model=别名-001 second_model=fake-canonical rest_equal=True row_retry.result=ok row_model=fake-model` | PASS |
| T2 双 400 回样取首、捕获取终局 | 回样首发、`upstream_error` 记 `second-400-B`、`model_retry.result==400`、`mh_delta=2` | PASS |
| T3 非 400 不重试（401/500 臂 + 429/401/500 谓词臂） | 命中 1 次、`upstream_error` 在场、无 `model_retry` | PASS |
| T4 流式已发字节不重试（谓词退化形态） | `_retry_predicates` gate_headers_sent/responded → False、干净谓词 → True | PASS |
| T5 截断与零泄漏 + bool 子类臂 | `ue_len=512`（str 截断原始字节）、≤limit 只保留 `error` 子键、`max_bytes=true` → 512 非 1 字节；静态钉输入面仅 (data, limit) | PASS |
| T6 已是 canonical 无重试 | 命中 1 次、无 `model_retry`、无 `model_alias` | PASS |
| T7 开关缺位零回归（fail-closed） | 三键缺位 + 扁平形制 → 400 原样回样、命中 1 次、`upstream_error` 在场、`model_retry`/`model`/`model_alias` 缺位 | PASS |
| T8 absorb fit 优先互斥 | fit 重发、命中 2 次、落 `fit` 键、无 `model_retry` | PASS |
| T9 多模型防护（loaded ≥2） | 命中 1 次、无 `model_retry`、无 `model_alias` | PASS |
| T10 /v1/messages 400 无重试 | `models_delta=0`（触发门 kind == "openai"） | PASS |
| T11 入口改写三面合取 | `upstream_model=fake-canonical` 且 `alias=别名-T11` 且 `gate_model=fake-canonical`、`mh_delta=1`、无 `model_retry`、终值哨兵 `fake-model`；纯函数脏 id 五臂 fail-closed | PASS |
| T12 取数面缺位零改写（四臂） | models-zero / models-fail / models-garbage / models-bad-id 均别名逐字节转发、命中 1 次、`mh_delta=1`、无 `model_alias`/`model_retry` | PASS |
| T13 已是 canonical 无改写 | 无 `model_alias`、无 `model_retry` | PASS |
| T14 开关关闭零取数（修订 5 R-1） | `alias400_retry=false` 重启段：回样原样 400、`mh_delta=0`、`hits_delta=1`、无 `model_retry`/`model_alias` | PASS |

## 4. 部署前置核 —— 通过

- `config.json`（未跟踪实例件）现读：`alias400_retry: true`、`upstream_error_capture: true`、`upstream_error_max_bytes: 512` 三键在位；退役两键 `engine_canonical_model` / `engine_single_model` 缺位。`config.json.example` 同三键 + comment 旗标说明（须重启网关生效、缺省取真、取数面缺位 fail-closed、bool 按非 int 收敛）已落。
- 旗标须重启网关生效（`main()` 一次性加载、无热重载），属部署动作，本验收未执行。
- 三键缺位 fail-closed 行为有测试覆盖：T7（三键缺位 + 扁平形制 → canonical None → 逐字节原样转发、捕获缺省取真在场、零新键）；T12（四种取数面缺位臂 → 零改写零重试）；T14（开关置假 → 零取数）；T9（loaded ≥2 → canonical None → 两腿整体失效）。代码侧 None 不入缓存纪律（:941-943）与 `_retry_config` / `_upstream_error_config` 缺位取真已现读属实。

## 5. 独立跑测 —— 123/124，唯一 FAIL 为基线既有

- 独立运行 `python tests/selftest_proxy.py`（harness 临时端口与临时 ledger 目录，零在岗进程操作）：**123/124 PASS**，T1–T14 全部 PASS（读数见 §3）；唯一 FAIL `keydist ③-7` 编码守卫，per-file 向量 `gateway/keyauth.py: True, gateway/collector_proxy.py: True, tests/selftest_proxy.py: True, CHANGELOG.md: True, MANIFEST.md: False, config.json.example: True`——本票写域三件均为 True，污染面仅 `MANIFEST.md`。
- HEAD 基线对照（复审席留存 `.scratch/alias400-head-baseline.log`，本席复核）：HEAD 版本自测 **99/100 PASS**，唯一 FAIL 同为 `keydist ③-7`，per-file 向量逐字一致。定谳：该 FAIL 在本票施工前已存在于 HEAD 基线，非本票引入。

## 6. 结论与必补清单

**验收通过，可部署。** 必补清单：无。部署席单杀 8080 换件的放行闸已开（入链与部署另派，部署后建议按票 §四顺序先观察 `upstream_error` 归因）。

观察项（不阻塞部署，登记备查）：

1. `keydist ③-7` / `MANIFEST.md` 编码污染为基线既有问题，属 keydist 票域（非本票写域），由 keydist 席处置，本票不返工。
2. T5 报文 >512 字节截断后 JSON 解析失败时按设计 §六-2 保留截断原始字节（非 error 顶层字段在截断面内可能残留）；`error` 子键收窄由 ≤512 纯函数断言钉死——实现与设计一致，属既定形态，非缺陷。

# QA 复验结论：G-12 `docs/STRUCTURE.md` 扩充设计件 5 条必改订正

G12-DESIGN-REVERIFY: PASS

- 席位：QA 席（g12-structure-design-reverify）
- 日期：2026-12-31
- 复验件：`.collab/architect/G-12-structure-expand-design-20261231.md`（177 行，未跟踪、未提交）
- 盲审件：`.collab/audits/QA-G-12-STRUCTURE-DESIGN-20261231.md`（G12-DESIGN-QA: FAIL-带必改 5 条）
- 基线：HEAD `b6276560d2002a7f2ebb96c435dbf10d6f13bc01`（`git rev-parse HEAD` 现读一致）
- 复验范围：只读，不改设计件 / 文档 / 代码，未提交。逐条核订正后口径与现读事实。

---

## 逐条闭合证据

### 必改 1（§七.5 注入点守卫时态）—— 闭合

- 设计件 §七.5（L98）现态口径写死：「**现态守卫状态＝14 行 / 11 文件全部带 `if X not in sys.path` 守卫**（HEAD `b627656` 现读逐点复核：每行上一行均为守卫 `if`；历史注记：G-10 施工前基线有无守卫 5 行 / 4 文件，G-10 已全部补守卫，**零删除**）」。
- 亲手 `grep -n -B1 "sys.path.insert"` 现读：gateway/ 11 行（plugin_registry、keys_pull、ledger_watchdog、observability_container、switch_proxy、env_profile、plugin_bootstrap×3、collector_proxy×2）+ plugins/comfy_split/ 3 行（condcache_purge_tool、offline_derive、split_gateway），**14 行全部上一行均为 `if X not in sys.path` 守卫**（抽样全量 14 点逐行核），11 文件计数一致。
- 全文 `grep "无守卫 5 行"` 仅命中 L98 一处，且明确标注为「G-10 施工前基线（历史注记）」，非现态口径；另一处「无守卫册断言」（L86）为 `plugins/__init__.py` 无守卫册断言的正当表述，与必改 2 口径一致。无残留现态误写。

### 必改 2（§七.1 p7 覆盖面夸大）—— 闭合

- 设计件 §七.1（L86）写死：「`p7_package_markers()`（**只扫 `gateway/__init__.py` 与 `plugins/comfy_split/__init__.py` 两枚**，在场＋AST 零 import 断言）……；`plugins/__init__.py` 的在场/零 import **无守卫册断言**，靠人工核对（Q3 断言覆盖三枚人工核对口径，不得写成 p7 覆盖三枚）」。
- 亲读 `tests/selftest_comfy_split_parity.py:1229-1241` 的 `p7_package_markers()` 函数体：`for rel in (gateway/__init__.py, plugins/comfy_split/__init__.py)`，docstring 亦明示「两枚」，与订正口径逐字对齐。Q3（L139）同步写死 `plugins/__init__.py` 无册断言人工核对。

### 必改 3（结论先行计数与 §三.2 矛盾）—— 闭合

- 设计件结论先行 L12 改为：「**扩充＝新增 §七一节（七子节）＋订正 §一/§二/§五 三节＋§四补 D-5 注记**」，与 §三.2「订正三节」表（§一/§二/§五）、§3.3「新增 §七包边界权威面（七个子节）」及 §4.2 施工顺序对齐。
- 全文 `grep "增四节"` 零命中。

### 必改 4（§二 delivery_paths `tests/` 枚举矛盾）—— 闭合（采 (a) 六区）

- 设计件 §3.2 §二行（L80）改写：「五区 → **六区**枚举：`gateway/ plugins/ monitor/ reporting/ docs/ models/`——`data-defs/` 删；`plugins/`、`models/` 补入；`tests/` 维持保留现位区（与 `config-examples/` / `service-examples/` / `legacy/` / `.collab/` 同列保留现位区行，**不入** delivery_paths 六区交付面枚举）」。
- 全文 `grep "七区"` 零命中。

### 必改 5（D-5 落点未写死）—— 闭合

- 双落点写死，三处一致：
  1. §二 D-5 定性注记（L59）：「G-12 施工**双落点登记备查**（§四补「已知未对齐项」注记 ＋ §七.6 防漂移机检表补一行），**不处置该文件**」；
  2. §3.3 §七.6（L101）：「**D-5 双落点登记（写死）**：§四补「已知未对齐项」注记（`config.json.pre-expviz-20261216` 已跟踪、白名单机检现跑 12 行 ≠ 期望 11 行、G-3 处置射程、本票不处置）**且** §七.6 防漂移机检表补一行同款 D-5 断言行（两处均在场，缺一即 Q8 不过）」；
  3. Q8（L144）：判据为「读 STRUCTURE §四注记 **且** §七.6 防漂移机检表 D-5 行」；期望「§四注记与 §七.6 表行**两处均在场**（缺一不过）」。
- 「或」式二选一表述全文已无残留；Q8 判据为「且」。

---

## 顺手补项未引入新矛盾

- `eval/` 注记（L61）：写死「未跟踪评测域（G-2 处置射程，入链或忽略二选一待主理人裁定），本票不登记为现行区；须写死『未跟踪待裁』状态，不得写成现行区」——与盲审观察项处置一致，未入现行区口径。
- 缺口清单落点与 §3.3 子节定义相符：M-2 → §七.1（包域声明 + 闭集指针，L44 对位 L85-86）；M-3 → §五补行 + §七.7 引用关系指针（L45 对位 L103）。与 §3.3 七子节定义无错位。
- 缺口清单结论未动：缺登记 5 处（M-1～M-5）、漂移 5 处（D-1～D-5）表逐行在册；写域闭集未动（§4.1 唯一写入 `docs/STRUCTURE.md` 一件，§五 MANIFEST 默认不含、条件触发须主理人裁定）。

---

## 结论

5 条必改逐条闭合，订正与 HEAD `b627656` 现读事实一致，顺手补项未引入新矛盾。**G12-DESIGN-REVERIFY: PASS**，可开施工票。

投递前对账：本结论件未引用 claim 登记表（claim-commitment-governance templates/claim-register.md 实例件）内主张，全部锚点为本仓代码 / 设计件现读复算；如实登记缺槽行例外——内部 QA 复验件，不外发、不引用外部契约主张。

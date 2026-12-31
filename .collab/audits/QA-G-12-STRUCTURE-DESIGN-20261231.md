# QA 盲审结论：G-12 `docs/STRUCTURE.md` 扩充设计件

G12-DESIGN-QA: FAIL-带必改

- 席位：QA 席（g12-structure-design-qa）
- 日期：2026-12-31
- 审件：`.collab/architect/G-12-structure-expand-design-20261231.md`（175 行）
- 基线：HEAD `b6276560d2002a7f2ebb96c435dbf10d6f13bc01`（`git rev-parse HEAD` 现读一致）
- 审法：只读盲审，未改设计件 / 文档 / 代码，未提交。全部数字亲手现读复算（`git ls-files` / `grep -rn` / `wc -l` / AST 扫描 / `expected_now()` 实调 / parity 册实跑）。
- 总评：**缺登记 5 处 + 漂移 5 处逐条属实，无漏项夸大；扩充方案大方向成立（骨架保留 + §七七子节 + 写域单件 + 指针不复制正文）。但 §七.5 守卫时态错误、p7 覆盖面夸大、结论先行计数与自家 §三.2 相矛盾、D-5 落点未写死、§二 `tests/` 枚举自相矛盾，须订正后方可施工。** 必改 5 条，见 §三。

---

## 一、缺口清单核实（设计称缺登记 5 + 漂移 5：逐条属实）

### 缺登记 M-1～M-5

| # | 核实结果 | 亲手现读证据 |
|---|---|---|
| M-1 `plugins/` | 属实 | `plugins/__init__.py`（15 行）在场、`llm_probe.py` 在场；STRUCTURE §二五区、§五目录语义表均无 `plugins/` |
| M-2 `plugins/comfy_split/` | 属实 | `plugins/comfy_split/__init__.py`（20 行）在场；`grep comfy_split docs/STRUCTURE.md` 零命中 |
| M-3 `models/` | 属实 | `git ls-files models` 仅 `models/extra_model_paths.yaml` 一枚；STRUCTURE §五无 `models/` 行 |
| M-4 `.archive/`/`.keys/`/`.work/` | 属实 | `.gitignore` 三行在册（`.keys/`、`.archive/`、`.work/`）；STRUCTURE §一四区枚举无此三域 |
| M-5 import 形制裁定 | 属实 | STRUCTURE 无 import 形制任何登记；G-10 §四.1/§四.2、§〇.3/§〇.4 裁定在册 |

### 漂移 D-1～D-5

| # | 核实结果 | 亲手现读证据 |
|---|---|---|
| D-1 `data/`、`data-defs/` 现行区 | 属实 | `ls` 两目录均缺位；STRUCTURE §一运行时 ignore 域含 `data/`、§二五区含 `data-defs/`、§五含 `data-defs/` 行；`.gitignore` 已无 `data/` 行 |
| D-2 `gateway/` 迁入件 6 件 | 属实 | `ls gateway/*.py` = **18** 枚（含 `__init__.py`）；STRUCTURE §五仅登记 6 件；内核族 `keyauth`/`hook_registry`/`plugin_registry`/`gate_registry`/`env_probe`/`env_profile`/`plugin_bootstrap` 等未登记 |
| D-3 `docs/` 迁入件 3 类 | 属实 | `ls docs/` = **14 个 `.md` + 3 张 `.png`**；STRUCTURE §五仅「STRUCTURE.md＋README.md＋既有截图」 |
| D-4 delivery_paths 五区枚举 | 属实 | STRUCTURE §二五区为 `gateway/ monitor/ reporting/ data-defs/ docs/`；`plugins/__init__.py:6-7` 仍含「原 gateway 下 plugins/」历史字面 |
| D-5 白名单机检 12 ≠ 11 | 属实 | §四命令现跑 **12 行**（十一件 ＋ `config.json.pre-expviz-20261216`）；`git log -- config.json.pre-expviz-20261216` 溯源 `83f08d8`（2026-12-16）一致 |

### 其它现读表（设计 §一）逐项复算

- 目录在场 / `data/`、`data-defs/` 缺位：与设计 §一 一致（`ls -d` 亲跑）。
- 三枚 `__init__.py` 行数 **15 / 15 / 20**：`wc -l` 一致；AST import 语句数三枚均为 **0**（`python3 ast` 亲跑）。
- `comfy_split/` 17 枚 `.py` + 5 枚非 `.py` ＝ 22 枚：`expected_now()` 实调 = **22**（含 `__init__.py`）；`git ls-files plugins/comfy_split/` = 24 枚，差额为 `admin/admin.html` + `admin/admin.js` 两枚——**admin/ 子目录属 G-13 散件射程、P0 闭集只扫 `os.listdir(PKG)` 非递归**，设计 §一口径（17 + 5 = 22）与 parity P0 应到集一致，无误。
- 注入点 **14 行 / 11 文件**（`gateway/` 11 行 + `plugins/comfy_split/` 3 行）：`grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 亲跑逐文件计数一致。
- 相对 import 零命中：`grep -rn '^from \.' gateway/ plugins/ --include="*.py"` exit 1（零命中）。
- tests 对 STRUCTURE 零依赖：`grep -rln 'STRUCTURE' tests/` exit 1（零命中）。
- `gateway_profile.json` / `config.json` 均在仓根、未跟踪：`git ls-files` 两者均空，文件在场；`.gitignore` 含 `/gateway_profile.json` 与 `config.json` 行。
- `gateway_profile.json` 落仓根依据（技术闸 v2 默认值）：设计 §3.2 口径与 `.gitignore` 注记「generic static profile files at the repo root」一致。

### 漏项核查（有无设计未列的缺登记 / 漂移）

- `eval/`：在场（`eval/flux-bench/`），**未跟踪**（`git ls-files eval/` = 0 枚）、STRUCTURE 未登记、设计件亦未提。未跟踪运行时域不入 delivery_paths；G-10 §〇.3 已将其列为「保留现位区/评测面，出界」。**不构成 G-12 必改**，但建议架构席在 §五补一行「评测域 `eval/` 未跟踪、保留现位」观察注记（可选，非阻断）。
- `monitor/`、`reporting/`、`legacy/`、`config-examples/`、`service-examples/` 的 STRUCTURE §五登记与现态抽查一致（`monitor/` 六件、`reporting/` 两件在场），无新增漂移。
- `gateway/` 18 枚 `.py` 中 `safeload_probe.py`、`stdio_tee.py`、`keybook_tool.py`、`keys_pull.py`、`benchmark-registry.json`（非 `.py`）在设计 §3.2 的包域摘要名单外——设计 §3.2 称「内核族（paths/keyauth/hook_registry/plugin_registry/gate_registry/env_probe/env_profile/plugin_bootstrap）」，与 `gateway/__init__.py` docstring 的内核族名单一致（工具件 / 探针件未列属摘要口径，§七.1 指针回 `__init__.py` 兜底）。**不构成必改**，施工席落笔时宜注明「内核族名单以 `gateway/__init__.py` 为准」。

---

## 二、G-10 事实一致性核实

| 设计主张 | 核实 |
|---|---|
| 两枚零 import `__init__.py`（G-10 §二 裁定） | 属实：AST 扫描三枚 import 语句数均为 0；G-10 §二「新增两枚（`gateway/__init__.py`、`plugins/comfy_split/__init__.py`）、`plugins/__init__.py` 不动」。**设计 §一写「三枚在场、零 import 语句」为现态表述（非 G-10 裁定表述），无误，但 §七.1 / §八须区分「G-10 新增两枚」与「`plugins/__init__.py` 既有件」**——设计 §七.1 写「三包在场、包标记件路径与行数」未区分新旧，属可接受摘要；Q2/Q3 按三枚验收无误。 |
| 注入点 14 行 / 11 文件 | 与 G-10 §〇.3 / §6.4-5 逐项一致（亲跑复算）。 |
| 相对 import 零执行 / 有条件可转 | 属实：`grep '^from \.'` 零命中；G-10 §四.2 终裁「有条件可转、生效前提＝装载入口统一」，设计 §七.4 承接一致。 |
| §七.5 守卫口径「无守卫 5 行 / 4 文件已补守卫；有守卫 9 行 / 7 文件保留不动；零删除」 | **时态错误（必改 1）**：G-10 §〇.3 / §三 / §6.4-5 的「无守卫 5 行」是 G-10 **施工前基线**；HEAD `b627656` 现态 14 行**全部**带 `if X not in sys.path` 守卫（亲跑 `grep -B2 sys.path.insert` 逐行核：`collector_proxy.py:79-82`、`keys_pull.py:57-58`、`ledger_watchdog.py:98-99`、`switch_proxy.py:46-47` 等全部已补）。设计 §七.5 以施工前时态写「已补守卫」而不注明「G-10 施工后终态＝14 行全守卫」，施工席按此落笔会把历史口径誊为现态，违 §七.6「先查代码后查文档」防漂移纪律。 |
| p7_package_markers 覆盖两枚 `__init__.py` | 设计 §七.1 称 p7 为「三枚 `__init__.py`」发现机制：**夸大（必改 2）**。现读 `tests/selftest_comfy_split_parity.py:1229` 的 `p7_package_markers()` 只扫 `gateway/__init__.py` 与 `plugins/comfy_split/__init__.py` 两枚；`plugins/__init__.py` 无任何守卫册在场/零 import 断言（`grep -rn 'plugins/__init__' tests/*.py` 仅 parity 头注提及）。设计 Q3 要求 AST 扫三枚是施工后验收口径（合理），但 §七.1 把 p7 写成三枚覆盖是事实错误。 |
| §七.2 装载入口链（`start-proxy.bat` → `python gateway/collector_proxy.py`；插件直跑；tests 夹具 17 册扁平 / 包前缀） | 属实：G-10 §〇.4 逐条一致；亲跑 `grep -rln '^import split_gateway as' tests/*.py` = **17 册**；`tests/selftest_llm_probe.py:44-49` 为 `sys.path.insert(0, ROOT)` + `import plugins.llm_probe`（包前缀）——设计 §七.2 形制分两类表述与现读一致。 |
| §七.3 `gateway/` 保留扁平五枚名单 | 属实：G-10 §四.2 保留扁平表为 `collector_proxy` / `ledger_watchdog` / `switch_proxy` / `keybook_tool` / `plugin_bootstrap` 五枚，设计 §七.3 一致。 |
| `plugins/__init__.py`「STRUCTURE §六 :65」引用持续成立 | 属实：现读 `plugins/__init__.py:4-5` 含 `docs/STRUCTURE.md §六 :65` 字面；STRUCTURE §六 占 L63-65，内容行在 :65。§六零改即保此引用。 |

---

## 三、必改（5 条，须订正后方可开施工票）

### 必改 1（设计 §七.5，L96）：注入点守卫时态错误

现文：「守卫统一状态（无守卫 5 行 / 4 文件已补 `if X not in sys.path` 守卫；有守卫 9 行 / 7 文件保留不动；**零删除**）」。

问题：HEAD `b627656` 现态 14 行**全部**带守卫（`collector_proxy.py:79-82`、`keys_pull.py:57-58`、`ledger_watchdog.py:98-99`、`switch_proxy.py:46-47` 等亲跑核实）。「无守卫 5 行」是 G-10 施工前基线口径。按现文落笔，§七.5 将把历史口径写成现态，§七.6 防漂移机检（Q4 只验行/文件计数、不验守卫状态）亦无法发现该漂移。

订正要求：§七.5 改为现态口径——「终态：14 行 / 11 文件**全部**带 `if X not in sys.path` 守卫（G-10 §三补守卫 5 行 / 4 文件后终态）；零删除；守卫状态以现读 `grep -B1 sys.path.insert` 为准」。如需保留历史口径，须明确标注「G-10 施工前基线（非现态）」。

### 必改 2（设计 §七.1，L84）：p7 覆盖面夸大

现文：「发现机制登记：`tests/selftest_comfy_split_parity.py` 的 `p7_package_markers()`（在场＋AST 零 import 断言）与 `p2_import_closure()`」——并在 §七.1 语境下读作三枚 `__init__.py` 的发现机制。

问题：`p7_package_markers()`（`tests/selftest_comfy_split_parity.py:1229`）只断言两枚（`gateway/__init__.py`、`plugins/comfy_split/__init__.py`）；`plugins/__init__.py` 无守卫册断言（亲跑 `grep -rn 'plugins/__init__' tests/*.py` 仅头注提及）。

订正要求：§七.1 写死「p7 覆盖两枚（`gateway/`、`plugins/comfy_split/`）；`plugins/__init__.py` 零 import 仅以 Q3 AST 现读验收，无守卫册在岗——如须闭合，建议架构席另立「`plugins/__init__.py` 入守卫册」观察项（非本票射程）」。禁止把 p7 写成三枚覆盖。

### 必改 3（设计 L12 结论先行）：「增四节、订正三节」计数与 §三.2 自家口径矛盾

现文 L12：「**扩充＝增四节、订正三节**」；但 §三.2 表订正三节（§一 / §二 / §五），§3.3 新增 §七一节（七个子节），§4.2 亦为订正 §一、§二、§五 + §四补注记 + 新增 §七。

问题：实际是**新增一节（§七，含七个子节）、订正三节、§四补一条注记**；「增四节」无出处（若以子节计应为七子节；若以 §七 + §四注记计应为二）。计数自相矛盾会使施工席 / QA 对「扩充面」理解分歧（Q9 骨架零改逐段核对即以此为基准）。

订正要求：L12 改为「**扩充＝新增 §七一节（七个子节）、订正三节（§一/§二/§五）、§四补 D-5 登记注记**」，并与 §三.2 / §4.2 对齐。

### 必改 4（设计 §3.2 §二 delivery_paths 表，L78）：`tests/` 枚举与行尾注明自相矛盾

现文：「五区 → 七区枚举：`gateway/ plugins/ monitor/ reporting/ docs/ models/ tests/`——……`tests/` 维持保留现位区（不入 delivery_paths 交付面，行尾注明）」。

问题：`tests/` 列入七区枚举的同时注明「不入 delivery_paths 交付面」——枚举本身即 delivery_paths 清单，`tests/` 入枚举即入交付面，与「保留现位区」口径（现 STRUCTURE §二 L27「保留现位区：……`tests/`」）冲突。亲读确认 STRUCTURE §二现行五区不含 `tests/`，`tests/` 在「保留现位区」行。

订正要求：二选一并写死——(a) 七区枚举为 `gateway/ plugins/ monitor/ reporting/ docs/ models/`（六区），`tests/` 维持「保留现位区」行不变；或 (b) 若确要把 `tests/` 纳入 delivery_paths，须给出理由并删除「不入交付面」注明。推荐 (a)，与 §3.2「`data-defs/` 删、补 `plugins/`、`models/`」的净增减口径一致（五区 → 六区）。

### 必改 5（设计 §二 D-5 注记 L59、§3.1 L70、§七.6 L99）：D-5 登记落点未写死

现文三处表述不一：L59「在 §四 补一条「已知未对齐项」注记**或** §七.6 防线节登记」；L70「仅按 §3.2 订正处补 D-5 登记注记」；L99「含 D-5 登记：白名单机检现跑 12 ≠ 期望 11……本节登记备查」。

问题：落点「§四或§七.6」二选一未定，Q8 判据「STRUCTURE §四/§七.6 已登记该漂移」也以「§四/§七.6」并列写，施工席任意落一处均可通过 Q8，但 Q9「§四机制零改（仅补 D-5 登记注记）」与 §七.6 防漂移表职责边界不清——若只落 §七.6，§四读者读不到漂移；若只落 §四，§七.6 机检表缺 D-5 行。

订正要求：写死落点与分工——例如：**§四**补一条「已知未对齐项」注记（机检现跑 12 行，多出 `config.json.pre-expviz-20261216`，期望值仍十一件、不处置、G-3 射程）；**§七.6** 防漂移机检表增一行 D-5（断言：现跑 12 行 ≠ 期望 11 行，登记备查）。Q8 判据同步改为「§四注记在位**且**§七.6 表行在位」。

---

## 四、其余核实通过项（无必改）

1. **写域闭集与出界**：只改 `docs/STRUCTURE.md` 一件足够闭合缺口（缺登记 / 漂移全部为文档登记面问题，代码现态已是终态）。禁止触碰面完整：业务代码、parity 钉值与 `tests/` 判据、装载入口（`start-proxy.bat` / `bootstrap.py` / `plugin_bootstrap.py`）、`MANIFEST.md`（条件项）、`.collab/` 历史件、`config.json.pre-expviz-20261216` 均写死；tests 零读 STRUCTURE 亲跑确认（`grep -rln 'STRUCTURE' tests/` 零命中），扩充不触发改册。
2. **MANIFEST 条件项**：§五写死默认不含、触发须主理人裁定、施工席不得自行补登、回流件须注明裁定出处——可验；Q1 要求附裁定出处兜底。§2.54 先例（`gateway/plugins/__init__.py` 新建登记）现读属实，设计引用正确。
3. **指针不复制正文边界**：§3.3 各子节均为「事实摘要 ≤1 行 + 真源指针 + 发现机制」形制，红线回 `__init__.py`、裁定回 G-10 设计件、判定回 parity 册、兜底先例回 MANIFEST §2.2；§七.7 单向指针禁反向誊录写死。可施工。
4. **§四仅补 D-5 注记边界**：除必改 5 的落点未写死外，机制零改（排序集、模板例外、机检命令、期望值十一件不动）表述清晰，Q9 逐段核对可验。
5. **骨架零改声明**：§三锚定行（`project_root: "."`，STRUCTURE L6）与 §六变更纪律（L63-65）零改声明与现读一致；§六 :65 行号引用亲跑确认。
6. **Q1～Q12 可机检性**：Q1（`git diff --name-only`）、Q2（`wc -l` 15/15/20）、Q3（AST 零 import）、Q4（14/11）、Q5（相对 import 零命中）、Q7（`data-defs` 零现行残留，历史语境例外已区分）、Q8（12 行 + 登记）、Q9（逐段 diff）、Q11（`git diff --stat -- tests/` 空）、Q12（parity 全绿；实跑 **94 passed, 0 failed**，P0 22 枚、P7 两枚 PASS）全部可机检、无自证式条目。Q6（`plugins/`、`models/` 登记对齐）与 Q10（指针不复制正文）为读面判据，需人工读 §五/§七 逐条核——属文档验收固有读面，判据已写明读点与期望，非自证。Q12「`split_gateway.py` 钉零滚更」为回归防护口径，实跑确认钉 `46ef4c7a…` 在册。
7. **施工顺序 §4.2**：先复核现读表、任一不符停手报主理人；订正 §一/§二/§五 + §四注记 + §七；跑 Q1～Q12；回流件不提交——可执行。
8. **风险表 §七**：文档漂移、机检受影响、顺手扩范围、指针失效、MANIFEST 自行触发五类风险均有防线对应，指针登记到节号不登记行号口径与 G-10 append-only 订正口径一致。

## 五、结论

**G12-DESIGN-QA: FAIL-带必改**。缺口核实：设计称缺登记 5 + 漂移 5 **逐条属实**，无夸大、无漏项（`eval/` 未跟踪评测域为可选观察注记，非必改）。扩充方案可施工性总体成立，但 **5 条必改**（§三：§七.5 守卫时态、§七.1 p7 覆盖夸大、L12 计数矛盾、§3.2 `tests/` 枚举矛盾、D-5 落点未写死）须架构席订正后复审。订正不涉及代码 / 文档施工面，复审范围限于上述 5 处定位。

投递前对账：本结论件未引用 claim 登记表（claim-commitment-governance templates/claim-register.md 实例件）内主张，全部锚点为本仓代码 / 治理件现读复算；如实登记缺槽行例外——内部 QA 审计件，不外发、不引用外部契约主张。

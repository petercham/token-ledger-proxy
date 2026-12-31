# G-12 设计：`docs/STRUCTURE.md` 扩充为包边界权威面

- 席位：架构席（g12-structure-design-arch-2）
- 日期：2026-12-31（系统日期现读确认，与派单一致）
- 基线 HEAD：`b627656`（G-10 `TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1` 已入链；推送待网络恢复，与本设计无关）
- 依据：① 治理盘点拆票 v2.1（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`）关系表/执行顺序（G-12 前置＝票 4 完成 → G-10 → G-12）；② G-10 设计件 `.collab/architect/G-10-import-normalize-design-20261231.md` §七（G-12 为「G-10 完成后另票」）＋ §四.2（`gateway/` 侧相对 import「有条件可转」生效前提）；③ 治理盘点 G-12 原始定义（`.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md` L135：补 gateway / plugins / comfy_split / tests / reporting / monitor 的分包边界与职责表，前置 G-8/G-9/G-10 完成）。
- 写域：本设计件仅落 `.collab/architect/`。**本件不改任何代码、不改任何文档、不提交、不重启服务。** 施工票另立。

## 结论先行

1. **缺登记 5 处、漂移 5 处**（§二缺口清单表）：`plugins/`、`models/`、`.archive/`、`.keys/`、`.work/` 均未登记；`data/`、`data-defs/`、`gateway/` 迁入件清单、`docs/` 迁入件清单、`delivery_paths` 五区枚举与白名单机检现跑值均已与代码现态漂移。
2. **扩充＝新增 §七一节（七子节）＋订正 §一/§二/§五 三节＋§四补 D-5 注记**：保留 §一～§六 骨架（§三锚定行、§四白名单条款机制不动），在 §五之后新增 §七包边界权威面（七个子节），并订正 §一四区枚举、§二 delivery_paths、§五目录语义表。**`docs/STRUCTURE.md` 仍为唯一规范真源；包内红线正文不复制**——§七只登记「红线在何处、在何时生效、违反时如何发现」，正文指针回 `__init__.py` / G-10 设计件 / parity 册。
3. **写域闭集＝`docs/STRUCTURE.md` 一件**。`MANIFEST.md` 登记**默认不含**，列为条件项（§五）：仅当主理人裁定 STRUCTURE 扩充须同步 MANIFEST 时，施工席补一行登记笔——条件触发与否由主理人裁，设计不预设。
4. **本票不含**：相对 import 转换（`gateway/` 侧仍「有条件可转」，生效前提＝装载入口统一，独立票）；装载入口统一本身；G-13 散件清理；MANIFEST 其它章节；仓根白名单 `config.json.pre-expviz-20261216` 的处置（§二 D-5：既存漂移登记备查，不在本票射程，另票处置）。

---

## 一、现读基线（全部现读自 HEAD `b627656`，2026-12-31）

| 项 | 现态 |
|---|---|
| 目录在场 | `gateway/` `plugins/` `models/` `.archive/` `.work/` `.keys/` `docs/` `monitor/` `reporting/` `tests/` `legacy/` `config-examples/` `service-examples/` 均在场；`data/`、`data-defs/` **缺位**（票 3、票 4 完成态） |
| 包标记 | `gateway/__init__.py`（15 行）、`plugins/__init__.py`（15 行）、`plugins/comfy_split/__init__.py`（20 行）三枚在场，**零 import 语句**（G-10 §二 裁定） |
| 包内文件 | `gateway/` 18 枚 `.py`（含 `__init__.py`）；`plugins/` 根 2 枚（`__init__.py`、`llm_probe.py`）；`plugins/comfy_split/` 17 枚 `.py`（含 `__init__.py`，G-10 后 P0 应到集 22 枚＝17 枚 `.py` + 5 枚非 `.py` 件〔`gateway_keys.example.json` / `gateway_safety_lines.yaml` / `gateway_tiers.yaml` / `mmd_weights.yaml` / `plugin_declaration.json`〕，口径见 parity 册） |
| 注入点 | `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` ＝ **14 行 / 11 文件**（`gateway/` 11 行 + `plugins/comfy_split/` 3 行），与 G-10 §〇.3 / 施工回流件逐项一致 |
| 相对 import | `grep -rn '^from \.' gateway/ plugins/ --include="*.py"` ＝ **零命中**（G-10 §四 终裁：本票零转换） |
| 白名单机检 | §四命令现跑输出 **12 行**（十一件排序集 ＋ 已跟踪 `config.json.pre-expviz-20261216`）≠ §四期望 11 行（见 §二 D-5） |
| `.gitignore` | `.keys/`、`.archive/`、`.work/`、`models/*`（`!models/extra_model_paths.yaml` 例外）、`/gateway_profile.json` 在册；`data/` 行已删（票 3）；`gateway/models/` 行已滚至 `models/*`（票 2） |
| `gateway_profile.json` / `config.json` | 均在仓根、均未跟踪（gitignore 域），与票 3 落点一致 |
| tests 对 STRUCTURE 的依赖 | `grep -rln 'STRUCTURE' tests/` ＝ **零命中**——扩充 `docs/STRUCTURE.md` 不触发任何 tests 册改动（QA 只需文档与代码现态对齐断言，不需改判据） |
| 红线正文载体 | 包域/依赖单向红线正文在三枚 `__init__.py` docstring；import 闭集正文在 `plugins/comfy_split/__init__.py`（对位 parity P2）；装载链正文在 G-10 设计件 §〇.4；`sys.path.insert` 兜底先例登记在 `MANIFEST.md` §2.2 |

---

## 二、缺口清单（缺登记 / 漂移）

口径：缺登记＝现态事实在 STRUCTURE.md 无任何登记；漂移＝登记条文与代码现态矛盾。全部现读复算（§一），非照抄评估件。

### 缺登记（5 处）

| # | 缺登记项 | 现态证据 | 应登记落点 |
|---|---|---|---|
| M-1 | `plugins/` 包域（仓根平级子包） | `plugins/__init__.py` 在岗，`llm_probe.py` 在场；STRUCTURE §二/§五 仅有 `gateway/` 等五区，无 `plugins/` | §五目录语义表补行 + §七.1 包域声明 |
| M-2 | `plugins/comfy_split/` 包域与 import 闭集红线 | `plugins/comfy_split/__init__.py` 在岗（G-10 新补）；STRUCTURE 无任何 `comfy_split` 字面 | §七.1（包域声明 + 闭集指针） |
| M-3 | `models/` 权重寻址区 | `models/extra_model_paths.yaml` 在场、`git ls-files models` 仅此一枚；STRUCTURE §五 无 `models/` 行 | §五补行 + §七.7 引用关系指针（寻址正文在 `MANIFEST.md` §2.54 族登记与 `models/extra_model_paths.yaml` 本身） |
| M-4 | `.archive/`、`.keys/`、`.work/` 三个 gitignore 域 | `.gitignore` 三行在册（票 5、票 3）；STRUCTURE §一四区枚举无此三域 | §一四区枚举补行 |
| M-5 | import 形制裁定与双重装载判定（扁平保留 / 相对 import 有条件可转 / 注入点 14 行） | G-10 §四.1/§四.2、§〇.3/§〇.4 裁定在册；STRUCTURE 无 import 形制任何登记 | §七.3～§七.6（指针式登记） |

### 漂移（5 处）

| # | 漂移项 | 登记现状 | 现态事实 |
|---|---|---|---|
| D-1 | `data/` 与 `data-defs/` 在册为现行区 | §一运行时 ignore 域含 `data/`；§二 delivery_paths 五区含 `data-defs/`；§五目录语义表含 `data-defs/` 行 | `data/` 与 `data-defs/` 目录均缺位（票 3、票 4 已完成）；`.gitignore` 的 `data/` 行已删 |
| D-2 | `gateway/` 迁入件清单 | §五登记 6 件（collector_proxy / ledger_watchdog / switch_proxy / watchdog-launcher / watchdog-console.bat / paths） | `gateway/` 现 18 枚 `.py`（含 `__init__.py`）；内核族 `keyauth`/`hook_registry`/`plugin_registry`/`gate_registry`/`env_probe`/`env_profile`/`plugin_bootstrap` 等未登记 |
| D-3 | `docs/` 迁入件清单 | §五登记「STRUCTURE.md＋README.md＋既有截图」 | `docs/` 现 14 个 `.md` 件 + 3 张截图（`backend-plugin-contract.md`、`product-requirements.md`、`unigw-architecture.md` 等均未登记） |
| D-4 | `delivery_paths` 五区枚举与 `gateway/plugins/` 字面 | §二列 `gateway/ monitor/ reporting/ data-defs/ docs/` 五区 | `plugins/`、`models/` 平级提升后五区枚举不完备；`plugins/__init__.py` docstring 仍有 `gateway 下 plugins/` 历史字面（历史件口径，本票不改代码） |
| D-5 | 白名单机检现跑值 ≠ 期望 | §四期望恰十一行 | 现跑 12 行：多出已跟踪 `config.json.pre-expviz-20261216`（`git log --oneline` 溯源 `83f08d8`，2026-12-16 入链，属 G-3 `config*.pre-*` 处置射程） |

> D-5 定性：这是**既存漂移**，非 G-12 引入；G-12 施工**双落点登记备查**（§四补「已知未对齐项」注记 ＋ §七.6 防漂移机检表补一行），**不处置该文件**（处置属 G-3 另票，禁顺手 `git rm --cached`）。

> 观察项注记（非缺口、不入 STRUCTURE 现行区口径）：`eval/` 为未跟踪评测域（G-2 处置射程，入链或忽略二选一待主理人裁定），本票不登记为现行区；G-12 施工若在 §一/§五 枚举中顺带提及 `eval/`，须写死「未跟踪待裁」状态，不得写成现行区。

---

## 三、扩充方案（章节结构与每节登记内容）

施工席可直接按本节逐节施工，无需再设计。**总原则**：STRUCTURE.md 是布局与包边界的权威面，**不复制红线正文**——凡已有正文载体（`__init__.py` docstring、G-10 设计件、parity 册、MANIFEST §2.2）的条目，一律登记「事实摘要（≤1 行）＋真源指针＋发现机制（机检/守卫册）」，正文只在真源一处维护。

### 3.1 保留不动（骨架与机制）

- §三锚定行：零改（`project_root: "."` 与 `.workbuddy/swb-anchor` 对等机制不变）。
- §四白名单条款机制：排序集、模板例外、机检命令本身零改；仅按 §3.2 订正处补 D-5 登记注记（不改期望值、不改命令——期望值仍为十一件，漂移项登记备查）。
- §六变更纪律：零改（本票扩充本身即 §六「架构席票面声明」先例的履行，施工回流件须注明此点）。

### 3.2 订正三节

| 节 | 订正内容（写死口径） |
|---|---|
| §一四区枚举 | 运行时 ignore 域行：删 `data/`，补 `.work/`（运行态账本/日志）、`.keys/`（凭据面）、`.archive/`（历史备份，整体 gitignore）、仓根 `gateway_profile.json`（静态档案）；注明 `data/` 已于票 3 消亡（`.collab/architect/…v2.1.md` 票 3）、`gateway_profile.json` 落仓根（技术闸 v2 默认值）。人类域行不变。 |
| §二delivery_paths | 五区 → 六区枚举：`gateway/ plugins/ monitor/ reporting/ docs/ models/`——`data-defs/` 删（票 4 完成：9 件已迁入 `docs/` / `gateway/` / `reporting/`，目录缺位）；`plugins/`、`models/` 补入；`tests/` 维持保留现位区（与 `config-examples/` / `service-examples/` / `legacy/` / `.collab/` 同列保留现位区行，**不入** delivery_paths 六区交付面枚举）。`config.json.example` 模板例外行不变。 |
| §五目录语义表 | `gateway/` 行：迁入件改为包域摘要——「服务主链包（18 枚 `.py`，含 `__init__.py`）：反代（collector_proxy）＋看护（ledger_watchdog）＋换载闸（switch_proxy）＋内核族（paths/keyauth/hook_registry/plugin_registry/gate_registry/env_probe/env_profile/plugin_bootstrap）」；新增 `plugins/` 行（插件域本体：`llm_probe` + `comfy_split/` 分段插件，装载方向内核→插件）；新增 `models/` 行（权重寻址区：仅 `extra_model_paths.yaml` 入仓，权重实体 gitignore）；`data-defs/` 行删除；`docs/` 行改为「规范＋说明域（STRUCTURE.md 本文件为布局真源，14 件 `.md` 文档＋3 张截图，逐件清单以 `ls docs/` 现读为准，不在 STRUCTURE 内穷举）」；锚性约定（包根＝仓根）行不变。 |

### 3.3 新增 §七包边界权威面（核心扩充，七个子节）

**§七.1 包域声明（`gateway/`、`plugins/`、`plugins/comfy_split/`）**
登记：三包在场、包标记件路径与行数（`gateway/__init__.py` 15 行 / `plugins/__init__.py` 15 行 / `plugins/comfy_split/__init__.py` 20 行）、零 import 语句断言口径、包域一句话摘要。**红线正文不复制**——依赖单向红线（内核族不 import 插件代码）与 import 闭集红线（stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪ `keyauth`）的正文指针回各自 `__init__.py` docstring；发现机制登记：`tests/selftest_comfy_split_parity.py` 的 `p7_package_markers()`（**只扫 `gateway/__init__.py` 与 `plugins/comfy_split/__init__.py` 两枚**，在场＋AST 零 import 断言）与 `p2_import_closure()`（闭包判定）；`plugins/__init__.py` 的在场/零 import **无守卫册断言**，靠人工核对（Q3 断言覆盖三枚人工核对口径，不得写成 p7 覆盖三枚）。

**§七.2 装载入口链**
登记：三条入口——① 生产直跑 `start-proxy.bat` → `python gateway/collector_proxy.py`（脚本直跑、`__package__` 为空）；② 插件直跑 `python plugins/comfy_split/split_gateway.py`；③ tests 夹具（`sys.path.insert(0, PKG)` 顶层扁平 `import split_gateway` 17 册 / `sys.path.insert(0, ROOT)` 包前缀 `import plugins.llm_probe`）。正文指针回 G-10 设计件 §〇.4。登记「装载入口统一＝独立票、本节不含」一句，防后人误读为已统一。

**§七.3 import 形制裁定（扁平保留面）**
登记：`plugins/comfy_split/` 全部 17 枚 `.py` 保留扁平 import（双重装载判定：包上下文与直跑/顶层夹具非包上下文并存，相对 import 只在包上下文成立）；`gateway/` 侧 `collector_proxy`/`ledger_watchdog`/`switch_proxy`/`keybook_tool`/`plugin_bootstrap` 保留扁平（函数体内惰性 import 混用 + `__main__` 直跑入口）。正文指针回 G-10 §四.1/§四.2。机检断言登记：`grep -rn '^from \.' gateway/ plugins/ --include="*.py"` 期望零命中。

**§七.4 相对 import「有条件可转」与生效前提**
登记：`gateway/` 侧 `env_profile`/`observability_container`/`plugin_registry`/`keys_pull` 四枚逐文件可转（顶层唯一包内 import），**生效前提＝装载入口统一**（`collector_proxy.py` 也走包上下文 `import gateway.collector_proxy`，现行不存在）；前提未达即不转，禁止「统一好看」式扩大转换。状态字面写死：**未生效（前提未达）**。正文指针回 G-10 §四.2 终裁。

**§七.5 注入点口径（`sys.path.insert` 14 行 / 11 文件）**
登记：计数口径（行/文件双口径，`gateway/` 11 行 + `plugins/comfy_split/` 3 行）、**现态守卫状态＝14 行 / 11 文件全部带 `if X not in sys.path` 守卫**（HEAD `b627656` 现读逐点复核：每行上一行均为守卫 `if`；历史注记：G-10 施工前基线有无守卫 5 行 / 4 文件，G-10 已全部补守卫，**零删除**）、每行各对应一条独立装载链、无单一入口可下沉。逐点清单正文指针回 G-10 §〇.3（不在 STRUCTURE 内复列 14 行逐点表，避免双源漂移）。机检断言登记：`grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 行数恒为 14、文件数恒为 11；验收以（文件，注入点语句特征）定位、行号按插入点上方增行顺延（G-10 §6.4-5 判据）。

**§七.6 包边界防漂移机检**
登记：§七.1～§七.5 的机检断言汇总表（断言命令 / 期望值 / 守卫册），以及「本节任一断言红＝包边界漂移，先查代码后查文档，禁止以改文档对齐代码掩盖代码漂移」纪律。**D-5 双落点登记（写死）**：§四补「已知未对齐项」注记（`config.json.pre-expviz-20261216` 已跟踪、白名单机检现跑 12 行 ≠ 期望 11 行、G-3 处置射程、本票不处置）**且** §七.6 防漂移机检表补一行同款 D-5 断言行（两处均在场，缺一即 Q8 不过）。

**§七.7 引用关系与权威面边界**
登记：本文件＝布局与包边界权威面；红线正文权威面＝三枚 `__init__.py`；import 裁定权威面＝G-10 设计件；import 闭包判定权威面＝parity 册；`sys.path.insert` 兜底先例登记权威面＝`MANIFEST.md` §2.2；白名单机检权威面＝本文件 §四。**单向指针、禁止反向复制**：`__init__.py` docstring 与 G-10 设计件**不得**反向誊录 STRUCTURE 正文（防双源漂移）；G-12 扩充后，`plugins/__init__.py` 中「STRUCTURE §六 :65」字面引用已随 §六保留不动而持续成立（§六零改即为此保留）。

---

## 四、写域闭集与施工顺序

### 4.1 写域闭集

- **唯一写入：`docs/STRUCTURE.md`**（订正 §一/§二/§五，新增 §七；§三/§四机制/§六零改，§四仅补 D-5 登记注记）。
- **禁止触碰面**（写死）：全部业务代码（`gateway/`、`plugins/`、`monitor/`、`reporting/`）；parity 钉值与 `tests/` 任何判据（tests 零读 STRUCTURE，扩充不触发改册）；装载入口本身（`start-proxy.bat`、`bootstrap.py`、`plugin_bootstrap.py`）；`MANIFEST.md`（条件项见 §五）；`.collab/` 历史件；`config.json.pre-expviz-20261216`（D-5，G-3 射程）。
- 施工前置：无代码前置（G-8/G-9/G-10 均已入链，票 2/3/4/5 完成态已现读确认）。

### 4.2 施工顺序

1. 施工席先以 §一现读表逐项复核（目录在场、`__init__` 行数、注入点 14/11、相对 import 零命中、白名单机检 12 行）——任一复核值与本设计不符即停手报主理人，禁止凭设计件数字盲写。
2. 订正 §一、§二、§五；§四补 D-5 登记注记；§三、§六零改（`git diff` 须可逐段核对）。
3. 新增 §七（七子节按 §3.3 逐节落笔，指针式登记、正文不复制）。
4. 跑 §六 QA 验收要点全部断言，逐项报数。
5. 回流件落 `.collab/returns/engineer/`，**不提交**，回报主理人（入链裁定归主理人）。

---

## 五、MANIFEST.md 登记：条件项（默认不含）

默认：本票**不改 `MANIFEST.md`**（MANIFEST 是历史登记册，STRUCTURE 扩充是权威面更新而非历史事件；`docs/STRUCTURE.md` 自带 §七.7 引用关系，权威面闭合不依赖 MANIFEST）。
条件触发：若主理人裁定「STRUCTURE 扩充须同步 MANIFEST 登记」（如 MANIFEST §2.54 先例中 `gateway/plugins/__init__.py` 新建登记），施工席补一行登记笔（票号、日期、写域＝`docs/STRUCTURE.md` 一件、§七七子节摘要、G-10/G-8/G-9 前置已入链），并在回流件中注明触发裁定出处。**设计不预设触发**；施工席无主理人裁定不得自行补登。

---

## 六、QA 验收要点（文档与代码现态逐点对齐，可机检断言清单）

| # | 断言 | 命令 / 判据 | 期望 |
|---|---|---|---|
| Q1 | 写域闭集 | `git diff --name-only` | 恰 `docs/STRUCTURE.md` 一件（MANIFEST 条件项除外，须附主理人裁定出处） |
| Q2 | 包标记在场与行数 | `wc -l gateway/__init__.py plugins/__init__.py plugins/comfy_split/__init__.py` | 15 / 15 / 20 行 |
| Q3 | 包标记零 import | AST 扫描三枚 `__init__.py` 的 import 语句数（或 `grep -n '^import \|^from ' …`） | 零命中；`gateway/` 与 `plugins/comfy_split/` 两枚须与 parity `p7_package_markers()` 断言同口径；`plugins/__init__.py` 无册断言，人工核对零 import |
| Q4 | 注入点计数 | `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py" \| wc -l`；`grep -rln … \| wc -l` | 14 行 / 11 文件 |
| Q5 | 相对 import 零命中 | `grep -rn '^from \.' gateway/ plugins/ --include="*.py"` | 零命中 |
| Q6 | `plugins/`、`models/` 登记对齐 | 读 STRUCTURE §五/§七.1；`ls plugins/ plugins/comfy_split/ \| head`；`git ls-files models` | `plugins/` 平级子包与 `comfy_split/` 包域已登记；`models/` 登记仅 `extra_model_paths.yaml` 入仓 |
| Q7 | `data/`、`data-defs/` 零残留登记 | `grep -n 'data-defs' docs/STRUCTURE.md`；`grep -n '\bdata/' docs/STRUCTURE.md`（须区分历史说明语境） | 无现行区登记残留；仅允许「已消亡/已迁入」历史说明语境 |
| Q8 | 白名单机检与 D-5 双落点登记 | §四机检命令现跑；读 STRUCTURE §四注记 **且** §七.6 防漂移机检表 D-5 行 | 12 行（十一件 ＋ `config.json.pre-expviz-20261216`）；§四注记与 §七.6 表行**两处均在场**（缺一不过）；不改期望值、不处置文件 |
| Q9 | 骨架零改 | `git diff docs/STRUCTURE.md` 逐段核对 | §三锚定行、§四排序集/命令、§六变更纪律零改；§一/§二/§五仅订正、§七新增 |
| Q10 | 指针不复制正文 | 读 §七各子节：红线正文是否誊录进 STRUCTURE | 红线/裁定正文仅指针（`__init__.py` / G-10 设计件 / parity 册），无正文复写 |
| Q11 | tests 零触 | `git diff --stat -- tests/` | 空（扩充不触发任何 tests 改动） |
| Q12 | 守卫册回归（防误伤） | `python tests/selftest_comfy_split_parity.py` | 全绿（P0 恰 22 枚、`p7_package_markers()` PASS、`split_gateway.py` 钉零滚更） |

---

## 七、风险与出界条件

| 风险 / 出界条件 | 防线 |
|---|---|
| 文档口径与代码漂移（本票的原始病灶：§一/§二/§五 已漂移 5 处） | §七.6 防漂移机检表（Q2～Q8 可机检断言）；§七.7 单向指针禁反向誊录；施工前置复核（§4.2-1）与 QA Q9 逐段核对 |
| 白名单机检受影响 | §四排序集与机检命令**零改**（仅补 D-5 登记注记），机检期望值仍为十一件；D-5 既存漂移不因本票扩散、不处置（G-3 另票） |
| 施工席「顺手」扩范围：改 `__init__.py` 红线正文、补相对 import、删注入点、改 MANIFEST 其它章节、清理 G-13 散件 | §4.1 禁止触碰面写死；任一越界即停手回滚（`git diff` 逐文件核对，Q1 兜底） |
| 指针失效（G-10 设计件 / parity 册后续修订导致 §七指针指向过期内容） | §七各子节指针登记到**节号**（G-10 §四.1/§四.2/§〇.3/§〇.4、parity `p7_package_markers()`/`p2_import_closure()`），不登记行号；G-10 设计件为 append-only 订正口径，节号稳定 |
| MANIFEST 条件项被自行触发 | §五写死：无主理人裁定不得补登；Q1 要求附裁定出处 |

**本票不含（出界声明）**：相对 import 转换（`gateway/` 侧有条件可转，生效前提＝装载入口统一）；装载入口统一本身；G-13 散件清理；MANIFEST 其它章节；`config.json.pre-expviz-20261216` 处置（G-3）；`gateway/` 与 `plugins/` 内任何代码改动。

---

## 八、与其它权威件的引用关系

| 权威件 | 关系 |
|---|---|
| `docs/STRUCTURE.md`（本票扩充件） | 布局与包边界权威面；§七.7 登记全部单向指针 |
| 三枚 `__init__.py` docstring | 红线正文权威面（依赖单向 + import 闭集）；STRUCTURE 指针回，不复制 |
| G-10 设计件（`.collab/architect/G-10-import-normalize-design-20261231.md`） | import 裁定权威面（§四.1/§四.2、§〇.3/§〇.4）；G-12 为其 §七「完成后另票」承接 |
| `tests/selftest_comfy_split_parity.py` | import 闭包判定与包标记断言权威面（`p2_import_closure()` / `p7_package_markers()`） |
| `MANIFEST.md` §2.2 | `sys.path.insert` 兜底先例登记权威面；本票默认不改 MANIFEST（§五条件项） |
| 拆票 v2.1 / 治理盘点 G-12 原文 | 本票依据；G-12 前置（票 4 → G-10 → G-12）已全部满足 |

投递前对账：本件未引用 claim 登记表（claim-commitment-governance templates/claim-register.md 实例件）内主张，全部锚点为本仓代码 / 治理件现读复算；按义务面如实登记缺槽行例外——内部架构设计件，不外发、不引用外部契约主张。

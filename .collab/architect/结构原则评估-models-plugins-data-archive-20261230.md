# 结构原则评估：models / plugins 提升平级、data 并入 gateway、archive→.archive（含 data / data-defs 存在性增补）

- 评估席：架构席（gov-audit-arch）
- 评估日期：2026-12-30
- 工作目录：`C:\Work\Projects\token-ledger-proxy`
- 性质：只读评估。未改动任何代码、未移动/删除/重命名任何文件、未执行 git 写操作、未外发。唯一写入为本件。
- HEAD 现读：`9f56299 fix(gateway): /v1/responses 并入主路——入台账并过排队闸（TK-RESP-LEDGER-20261229-1）`，分支 `main`。

## ① 方法与现读锚点

本轮全部结论锚定本席独立现读（未照单全收主理人转述）：

| 复核面 | 命令/方法 | 现读读数 |
|---|---|---|
| `data/` 构成 | `os.listdir` + 逐文件字节分类 | 156 件、总 350,766,139 字节；`requests-*.jsonl` 54 件、`gate-events-*.jsonl` 23 件、`rejects-*.jsonl` 17 件、`usage-report-*.md` 53 件、单件 9 件（`auth-keys.json`、`direct-keys.json`、`gateway_profile.json`、`key-snapshot.json`、`ledger-seq.json`、`daily-report.log`、`ledger-service.log` + 2 件 `auth-keys.json.bak-*`）；`data/comfy-split-leg/` 为空目录树（0 件文件，4 子目录） |
| `data-defs/` | 逐文件首行 + `git grep` 引用计数 | 9 件，逐文件引用见 §③-2 |
| `gateway/models/` | `os.walk` 递归计数 | 563 件文件、41 子目录；唯一入仓文件 `extra_model_paths.yaml` |
| `archive/` | `git ls-files archive` | 30 件已跟踪（`config-bak/` 43 件磁盘）；`.archive/` 不存在 |
| 依赖/导入 | `git grep`（`data-defs`、`gateway/models`、`plugins`、`extra_model_paths`、`archive`、`gateway_profile`）+ 读 `env.py`、`paths.py`、`plugin_bootstrap.py`、`plugin_declaration.py`、`gateway/plugins/__init__.py`、`extra_model_paths.yaml` | 见各节锚点 |
| config 指向 | 读 `config.json` / `config.json.example` 路径类键 | `out_dir=@here/data`、`auth_key_files=['data/auth-keys.json']`、`direct_key_files=['data/direct-keys.json']`、`key_snapshot_file=data/key-snapshot.json`、`plugin_agg_key_file=C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg/.agg_key`（绝对路径） |
| `.gitignore` | 全文现读 | 含 `data/`、`gateway/models/*` + 例外 `!gateway/models/extra_model_paths.yaml`、`.work/`、`.scratch/`；**无 `archive/` 行** |
| 既有裁定 | 读 `env.py:20-25` 注释、`plugin_declaration.py` 迁址登记、`extra_model_paths.yaml` 头注、`gateway/plugins/__init__.py` 包声明 | 见各节 |

## ② 逐条判词

### 原则 1：models 和 plugins 都从 gateway 包提升出来，与 gateway 平级

**判词：有条件合理。** 方向成立（基座与插件/资产分离），但两件的改动代价与风险量级完全不同：`plugins` 提升是纯代码搬迁、可独立成票；`models` 提升是数据面寻址权威面的整体改址、须与宿主 junction 同步，**不能与 plugins 同票、不能一并执行**。逐件拆判如下。

#### 1.1 `plugins` 提升平级：合理（代价可控，条件明确）

**事实锚点：**

- `gateway/plugins/` 现仅含 `__init__.py`（823 字节，声明「依赖图单向＝内核侧装载腿静态显式装载本包具名模块，反向零依赖」）、`llm_probe.py`（12,040 字节）、`comfy_split/`（19 件）。`gateway/plugins/__init__.py` 是唯一带包标记的插件目录。
- 装载方式是静态显式 import：`gateway/plugin_bootstrap.py:175/185` `import plugins.comfy_split.plugin_declaration` 与 `import plugins.comfy_split.split_gateway`，依赖 `sys.path` 含 `gateway/`（`plugin_bootstrap.py:102` `sys.path.insert(0, HERE)`，HERE＝`gateway/`）。插件内兄弟叶靠 `plugin_bootstrap.py:178-180` 以 `pkg_dir`（插件申报件 `__file__` 的目录）插入 `sys.path` 头部解析（扁平 import：`import env`、`from profile import load`、`import registry_face` 等，见 `split_gateway.py:66/87/95/101/285/287/289/290`）。
- `gateway/plugins/comfy_split/env.py:20-25` 的上溯逻辑硬编码「HERE 实义 `gateway/plugins/comfy_split/`，ROOT＝`gateway/plugins/`，dirname 两级＝仓根」（`REPO_ROOT = dirname(dirname(ROOT))`），且 `PROFILE_PATH` 缺省指向 `REPO_ROOT/data/gateway_profile.json`、`TIERS_PATH`/`SAFETY_LINES_PATH`/`WEIGHTS_PATH` 缺省为 HERE 现成件。**提升一级后 `REPO_ROOT` 计算少一层**，必须同步改 `env.py` 上溯数与注释。
- 测试面：27 件测试以 `PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")` 锚定（`git grep` 实测）；`tests/selftest_consume_legs.py:806-807` 与 `tests/selftest_llm_probe.py:333-334` 钉死静态 import 白名单 `["plugins.comfy_split.plugin_declaration", "plugins.comfy_split.split_gateway"]`；`tests/selftest_qryledger.py:377-382` 钉 `gateway/plugins/comfy_split/` 前缀零增。
- `gateway/collector_proxy.py:116` 注释自述「`gateway/plugins/` 零 import＝G7/T4 ast 钉双侧」——内核对插件的静态 import 边界有守卫钉，改名须同步滚更守卫。

**条件与代价：**

1. `plugins/` 提升为仓根 `plugins/` 后，`plugin_bootstrap.py` 的 `sys.path` 插入点须由 `gateway/` 改为仓根（或双插），`import plugins.comfy_split.*` 语法不变但解析根变化；同时 `gateway/` 自身的扁平 import（`import hook_registry` 等）不受影响。
2. `env.py` 上溯层数由「两级」改为「一级」，`REPO_ROOT` 与 `PROFILE_PATH` 缺省值须同步重算并滚更 `tests/selftest_comfy_split_parity.py:294` 的段头迁址登记钉。
3. 27 件测试的 `PKG` 路径字面、2 处静态 import 白名单钉、`selftest_qryledger.py` 前缀钉全部滚更。代价集中在测试钉面，不涉及运行时行为变化。
4. `llm_probe.py` 的 `PKG_DIR` 上跳三级（`llm_probe.py:41` 注释「上跳三枚＝paths.py」）须同步调整。
5. 提升后 `plugins/` 与 `gateway/` 平级，`gateway/plugins/__init__.py` 的「包内件永不 import 内核模块」红线语义保留，但 `plugin_bootstrap.py` 的静态 import 须改经仓根路径解析——建议在同票内补 `plugins/__init__.py` 声明义务（`docs/STRUCTURE.md` §六「新目录/新仓根件必经架构席票面声明」）。

**结论：** plugins 提升平级判「合理」，但须独立成票（建议编号接治理盘点 G-10 之后），改动面＝`plugin_bootstrap.py` 装载根、`env.py` 上溯、`llm_probe.py` 上跳、27 件测试 PKG 钉、2 处 import 白名单钉。风险中。

#### 1.2 `models` 提升平级：有条件合理（须与宿主寻址权威面同窗改址，条件比 plugins 严格得多）

**事实锚点：**

- `gateway/models/` 现 563 件文件、41 子目录，主体为权重资产（`embeddings/` 290 件、`loras/` 31 件、`diffusion_models/` 16 件、`vae/` 17 件等）；唯一入仓文件 `gateway/models/extra_model_paths.yaml`（`.gitignore` 例外行 `!gateway/models/extra_model_paths.yaml`）。
- **代码侧零引用**：`git grep` 对 `gateway/models`、`MODELS_DIR`、`models_root`、`models_dir` 在 `*.py` 中 **0 命中**——`gateway/models` 不是代码模块，而是宿主（ComfyUI）经 `extra_model_paths.yaml` 寻址的数据面。`extra_model_paths.yaml` 头注自述「网关权威权重寻址表（单点生成源）。宿主 yaml 由本文件逐字誊写派生，禁止手改宿主 yaml 键表」，`base_path: .` + 段级 `is_default: true`，键值均为相对子目录名（`checkpoints`、`diffusion_models`、`loras`…），注释明写「网关相对目录（= gateway/models/<子目录>）」。
- 既有裁定 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1`：`gateway/models/` 为集中存储包，各宿主 `extra_model_paths.yaml` 仅指向网关 models 路径（junction 形制）；`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`（C-0 甲案）：落点 `gateway/models/`。宿主侧 junction 目标在仓外（`C:\Work\ComfyUI-cu130\ComfyUI\models\<子目录>` 等），本仓 `git grep` 不可见，须以宿主侧实读为准——本席未触仓外文件，此点登记为「改址票前置实读项」。
- `gateway/models/` 内的 8 件 `.py`（`grounding-dino/*.cfg.py`、`image2text/internlm-xcomposer2-vl-7b/*.py`）是随权重包携带的第三方模型定义文件，非本仓源码。

**条件与代价：**

1. 提升后 `gateway/models/` → `models/`：`extra_model_paths.yaml` 的 `base_path: .` 语义随文件一并移动（文件本身在 `models/` 内，相对子目录键不变），但**注释「= gateway/models/<子目录>」须改**，且宿主侧每份派生 yaml 的 `gateway:` 段路径须重指 `models/`（逐字誊写派生，改一处源、宿主侧同步誊写）。
2. **宿主 junction 目标必须同窗重指**：各宿主 `models/<子目录>` 的 junction 现指 `gateway/models/<子目录>`；提升后须全部重指 `models/<子目录>`，且须在停机窗口内执行（宿主在岗时改 junction 有损坏风险）。这是 `models` 提升与 `plugins` 提升的本质区别——前者触及运行中宿主的寻址，后者只触及代码装载。
3. `.gitignore` 的 `gateway/models/*` 与例外行 `!gateway/models/extra_model_paths.yaml` 须改为 `models/*` 与 `!models/extra_model_paths.yaml`，且改动前须确认 `models/` 无其他入仓文件（现读仅 `extra_model_paths.yaml` 1 件）。
4. 既有三项裁定（唯一权重寻址、MMD 集中存储 C-0 甲案）须以修订裁定形式翻新落点表述，否则裁定与实盘长期分叉。
5. 仓内 `.collab/` 文档中 `gateway/models/` 引用 118+ 处（`git grep` `archive` 类计数口径不同，此为 `gateway/models` 字面在 `.md` 中出现次数量级）——文档面不强制同步，但 `docs/` 与 `MANIFEST.md` 的寻址表述须随改。

**结论：** models 提升平级判「有条件合理」，条件＝与宿主 junction 重指同窗执行 + `extra_model_paths.yaml` 派生面同步 + `.gitignore` 改写 + 裁定翻新；**禁止与 plugins 提升合并为一票**。风险高（停机窗口、宿主寻址）。

### 原则 2：data 应该放进 gateway，因为这是 gateway 的核心静态数据

**判词：不合理（原话前提不成立）。** 现行 `data/` 根本不是「核心静态数据」，而是台账运行态 + 凭据 + 日志的混合面；整体搬入 `gateway/data/` 只会把混合面原封不动地塞进基座包，与数据语义分家裁定（`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`：`data/` 语义＝项目自身相对静态数据，运行态迁 `.work/`，`gateway_profile.json` 归 `data/`）的意图相反，且与「gateway 只提供网关基座」原则 1 自相矛盾。详细证据见 §③-3，结论先行：`data/` 应**消亡而非搬迁**，静态面与运行面分流后 `gateway/data/` 不应存在。

### 原则 3：archive 应该是 .archive

**判词：合理（代价极低，但须同步 `.gitignore` 与入链状态）。**

**事实锚点：**

- `archive/` 现仅 `config-bak/` 一层，磁盘 43 件，`git ls-files archive` = 30 件已跟踪（其余 13 件为未跟踪/忽略残留）；`.archive/` 不存在。
- **代码零引用**：`git grep` 在 `*.py` 中 `archive[/\\]` **0 命中**；`.gitignore` 无 `archive/` 行；`bootstrap.py`、`start.bat`、`start.sh`、`start-proxy.bat` 无 `archive` 字面。改名不触及任何运行时代码或启动脚本。
- 与既有约定一致：`.work/`、`.scratch/`、`.collab/`、`.venv/`、`.workbuddy/` 均为点前缀「非代码杂物面」（`env.py:12` 注释「点前缀=非代码杂物面」）；`archive/` 是唯一未点前缀的历史杂物目录，改名后与全仓约定对齐。

**条件与代价：**

1. 改名须经 `git mv` 保留历史（30 件已跟踪），并在 `.gitignore` 中视策略决定是否忽略 `.archive/`（建议忽略——历史备份件不再入链，保留磁盘可追溯性；若忽略，30 件须先行 `git rm --cached` 或保留跟踪二选一，不得含糊）。
2. `.collab/` 文档中 `archive/` 字面出现 118 次（`git grep` `.md` 计数），属历史引用，不强制回改；但 `docs/` 与 `MANIFEST.md` 的现行表述须同步。
3. `archive/config-bak/` 内含 `auth-keys.json.pre-*`、`facade_keys.json.pre-*` 等凭据备份件（`auth-keys.json.pre-fp-migration-20261214` 383 字节等），改名前应确认其是否仍需保留——若不再需要，改名票可一并处置，但不得与改名混做同一动作（先改名保历史，再另票清理）。

**结论：** 判「合理」，可独立成低风险票；唯一注意点是 `.gitignore` 策略与凭据备份件的保留裁定须先行。

## ③ 增补评估：data/ 与 data-defs/ 存在本身反模式

### ③-1 存在性判定：区分「目录形态问题」与「内容问题」

用户原话「`data/` 和 `data-defs/` 这两个包的存在本身我就认为非常反模式」——本席判定：**两者均为反模式，但反模式的性质不同**。

| 目录 | 判定 | 性质区分 |
|---|---|---|
| `data/` | **存在本身反模式**（内容问题为主） | 现行 `data/` 156 件中 147 件是运行态（`requests-` 54 + `gate-events-` 23 + `rejects-` 17 + `usage-report-` 53 = 147 件，350 MB 规模主体），另含凭据（`auth-keys.json`、`direct-keys.json`）与日志（`daily-report.log`、`ledger-service.log`）与唯一静态件 `gateway_profile.json`。一个目录同时承载「台账运行态 + 凭据 + 日志 + 静态档案」四种语义，`.gitignore` 整体忽略后其内容对版本库不可见——这不是「数据包」，而是**未分流的运行数据倾倒区**。数据语义分家票已把插件运行态迁往 `.work/`（`data/comfy-split-leg/` 现为 0 件空目录树），但账本运行态仍在 `data/`，分家只完成一半。 |
| `data-defs/` | **存在本身反模式**（目录形态问题为主） | 9 件全部是「随包分发面」的静态定义/注记（价表、键名册、规格件、机制注记），无一是运行数据。它们被塞进一个名为 `data-defs` 的「数据定义」目录，实为**文档与配置资源的杂物筐**：规格件（`cond-cache-kernel-spec.md` 23,389 字节）与代码实现同为真源却分置两处；价表（`api-price-table.csv`）被 `reporting/html_report.py` 以注释引用而非代码读取；键名册（`env-profile-keys.md`）被代码注释引用而非代码读取。命名「data-defs」暗示「数据定义」，但内容是「随包分发的文档/资源」，形态与语义不匹配。 |

**结论：** `data/` 的反模式在**内容**（四语义混放、运行态未分流）；`data-defs/` 的反模式在**形态**（文档/资源不该以「数据定义包」形式存在）。两者都应消亡，但消亡方式不同：`data/` 拆分分流，`data-defs/` 按件归宿。

### ③-2 data-defs/ 9 件逐文件归宿

逐文件判定（依据：是否被代码读取、是否随包分发、是否规格真源）：

| 文件 | 现读锚点 | 归宿 | 理由 |
|---|---|---|---|
| `api-price-table.csv`（2,461 字节） | 仅 `reporting/html_report.py:311/314/337` 以注释引用；8 个 `.md` 引用 | **`reporting/` 附带资源**（如 `reporting/api-price-table.csv`）或 `docs/` 附带件 | 价表是省钱计算器的静态输入，归宿应与唯一消费方 `reporting/` 同处；不进 `gateway/data/`（非网关基座数据） |
| `backend-plugins-note.md`（2,846 字节） | `tests/selftest_plugin_registry.py:51/233` 以 `os.path.join(ROOT, "data-defs", …)` 钉存在；首行自述「随包分发面·`config.json.example` `backend_plugins` 键位」 | **`docs/`**（如 `docs/backend-plugins.md`） | 随包分发的配置键注记，属文档面；测试钉须同步改路径 |
| `benchmark-registry.json`（3,182 字节） | `gateway/collector_proxy.py:1233/1241` 以 `os.path.join(_PKG_ROOT, "data-defs", "benchmark-registry.json")` **代码读取**；`tests/selftest_registry.py:29` 钉路径 | **随代码的资源目录：`gateway/benchmark-registry.json`**（或 `gateway/resources/`） | 唯一被生产代码读取的 `data-defs` 件，应随其消费方 `gateway/` 走，不该独立成包；`collector_proxy.py` 的 `_PKG_ROOT` 拼接须同步改 |
| `cond-cache-kernel-spec.md`（23,389 字节） | `split_gateway.py:2750/3055/3365`、`split_rules.py:146/466/512/682` 以注释指为「内核规格真源」；35 个 `.md` 引用 | **`docs/`**（如 `docs/cond-cache-kernel-spec.md`） | 规格真源属文档面；代码注释引用须同步改路径，但规格内容不进代码包 |
| `env-profile-keys.md`（2,948 字节） | `gateway/env_probe.py:45`、`gateway/env_profile.py:12/45` 以注释指为「键名册真源＝三处一体」；`tests/selftest_env_profile.py:41` 钉路径 | **`docs/`**（如 `docs/env-profile-keys.md`） | 键名册是档案形制文档，属文档面；「三处一体」钉须同步改路径 |
| `gate-mechanism-note.md`（4,065 字节） | `*.py` 引用 **0**；3 个 `.md` 引用；首行自述「门机制面注记（随册面·data-defs）」 | **`docs/`** | 纯注记文档，无代码消费；归文档面 |
| `guard-services-note.md`（2,059 字节） | `*.py` 引用 **0**；7 个 `.md` 引用；首行自述「`guard_services` 样例注记（随包分发面）」 | **`docs/`** | 随包分发的配置样例注记，属文档面 |
| `keys-pull-note.md`（4,196 字节） | `gateway/keys_pull.py:22/38` 以注释指为「注记真源」；4 个 `.md` 引用 | **`docs/`** | 形制注记属文档面；代码注释引用须同步改路径 |
| `render-hint-components.md`（2,635 字节） | `gateway/observability_container.py:8/52` 注释「只指不搬＝防三源漂移」；`tests/selftest_observability_container.py:63` 钉路径 | **`docs/`** | 组件名册注记属文档面；「三处一体随登」钉须同步改路径 |

**归宿汇总：** 7 件入 `docs/`（`backend-plugins-note`、`cond-cache-kernel-spec`、`env-profile-keys`、`gate-mechanism-note`、`guard-services-note`、`keys-pull-note`、`render-hint-components`）；1 件入 `gateway/` 资源位（`benchmark-registry.json`）；1 件入 `reporting/`（`api-price-table.csv`）。**`data-defs/` 整体消亡，无一文件进入 `gateway/data/`**——因为 `gateway/data/` 本身不该存在（见 §③-3）。

### ③-3 与原则 2 的关系重判：data 应消亡而非搬迁

原则 2 的前提「`data/` 是 gateway 的核心静态数据」与现读事实不符：

- 现行 `data/` 156 件中**静态件仅 1 件**（`gateway_profile.json` 10,766 字节），其余 155 件为运行态、凭据或日志。把 155 件运行态/凭据/日志整体搬入 `gateway/data/` 不改变其混合语义，只会让基座包背上 350 MB 运行数据。
- `config.json` 的 `out_dir=@here/data`、`auth_key_files=['data/auth-keys.json']`、`direct_key_files=['data/direct-keys.json']`、`key_snapshot_file=data/key-snapshot.json` 四键均以仓根 `data/` 为基准；`plugin_agg_key_file` 绝对路径 `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg/.agg_key` 指向已空的 `data/comfy-split-leg/`（运行态已迁 `.work/comfy-split-leg/`，该键现行值已失效或残留）。搬迁须同步改这 5 个键 + `config.json.example` + `gateway/ledger_watchdog.py:816` 的 `os.path.join(dirname(cfg), "data", "gateway_profile.json")` + `gateway/plugins/comfy_split/env.py:25` 的 `PROFILE_PATH` 缺省 + `plugin_declaration.py:117` 的 `GATEWAY_PROFILE` 注入值——**搬迁代价高于分流代价**。
- 数据语义分家裁定（`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`）的语义是「`data/`＝项目自身相对静态数据（本机算力资源、算力卡、权重实例资源消耗量），运行态迁 `.work/`，`gateway_profile.json` 归 `data/` 且整体 gitignore」。该裁定保留了 `data/` 作为静态面，但**未把运行态（账本 `requests-`/`gate-events-`/`rejects-`/`usage-report-`）迁出**——现读证明分家只完成插件侧，账本侧仍在 `data/`。原则 2 若执行，将把未完成的账本分家问题原封不动搬进 `gateway/`。

**重判结论：**

1. **原则 2 改写为：`data/` 消亡，静态面与运行面分流。** `gateway/data/` 不应存在。
2. 静态支持数据的推荐形制（按件）：
   - `gateway_profile.json`（本机算力资源档案）：保留为**本机配置文件**，落点建议 `gateway_profile.json` 置于仓根或 `config/` 语义目录，**整体 gitignore**（现行已 gitignore，语义不变）；`env.py` 的 `PROFILE_PATH` 与 `ledger_watchdog.py:816` 的解析须同步改基准。代价：2 处解析点 + `plugin_declaration.py` 注入值 + 13 件测试的 `FIX_PROFILE` 夹具（夹具多为临时目录，改动小）。
   - `benchmark-registry.json`：随代码资源位 `gateway/`（见 §③-2）。
   - `api-price-table.csv`：`reporting/` 附带资源（见 §③-2）。
3. 运行面去向：`requests-`/`gate-events-`/`rejects-`/`usage-report-` 账本面归 `.work/`（与插件运行态同域），`config.json` 的 `out_dir` 由 `@here/data` 改为 `@here/.work/ledger`（或 `@pkg/.work`）；凭据面（`auth-keys.json`、`direct-keys.json`、`key-snapshot.json`）归本机密钥目录（如 `gateway/` 旁的 `.keys/` 点前缀目录或保留仓根 `.keys/`），**整体 gitignore**，`auth_key_files`/`direct_key_files`/`key_snapshot_file` 同步改；日志面（`daily-report.log`、`ledger-service.log`）随 `out_dir` 一并迁 `.work/`。
4. `data/comfy-split-leg/` 空目录树（0 件文件）直接清理——运行态已迁 `.work/comfy-split-leg/`，该空树是分家残留。

## ④ 修订后的治理目标树（基于本评估）

标注：【保留】＝用户原话原样保留；【收窄】＝评估收窄了原话；【推翻】＝评估推翻原话。

```
token-ledger-proxy/
├── gateway/                        # 基座：网关内核模块（collector_proxy / paths / keyauth / plugin_bootstrap / plugin_registry / gate_registry / ledger_watchdog …）
│   ├── benchmark-registry.json     # 【data-defs 归宿】唯一被生产代码读取的静态件，随消费方走
│   └── …（其余基座 .py 不变）
│
├── plugins/                        # 【保留·收窄】原则 1：从 gateway/plugins/ 提升平级；独立成票，含 env.py 上溯、27 件测试 PKG 钉、import 白名单钉滚更
│   ├── __init__.py                 # 包声明（现 gateway/plugins/__init__.py 迁入）
│   ├── llm_probe.py
│   └── comfy_split/                # 插件本体（split_gateway.py 9,043 行拆分另票 G-8/G-9）
│
├── models/                         # 【保留·收窄】原则 1：从 gateway/models/ 提升平级；须与宿主 junction 重指同窗执行，独立成票
│   ├── extra_model_paths.yaml      # 网关权威权重寻址表（单点生成源；宿主 yaml 逐字派生）
│   └── <41 子目录权重资产>          # .gitignore: models/* + 例外 !models/extra_model_paths.yaml
│
├── docs/                           # 文档面：7 件 data-defs 注记/规格件归宿 + 现有 docs 件
│   ├── backend-plugins.md          # ← data-defs/backend-plugins-note.md
│   ├── cond-cache-kernel-spec.md   # ← data-defs/cond-cache-kernel-spec.md
│   ├── env-profile-keys.md         # ← data-defs/env-profile-keys.md
│   ├── gate-mechanism-note.md      # ← data-defs/gate-mechanism-note.md
│   ├── guard-services-note.md      # ← data-defs/guard-services-note.md
│   ├── keys-pull-note.md           # ← data-defs/keys-pull-note.md
│   ├── render-hint-components.md   # ← data-defs/render-hint-components.md
│   └── …（现有 STRUCTURE.md / backend-plugin-contract.md 等不变）
│
├── reporting/
│   ├── api-price-table.csv         # 【data-defs 归宿】唯一消费方 reporting/html_report.py 同处
│   └── …（daily_report.py / html_report.py 不变）
│
├── .work/                          # 【推翻原则 2】运行面统一域：插件运行态（comfy-split-leg）+ 账本运行态（requests-/gate-events-/rejects-/usage-report-）+ 日志
│   ├── comfy-split-leg/
│   └── ledger/                     # ← 原 data/ 的账本运行态（out_dir 改指 @here/.work/ledger）
│
├── .keys/                          # 【推翻原则 2】本机凭据面（整体 gitignore）：auth-keys.json / direct-keys.json / key-snapshot.json
├── gateway_profile.json            # 【推翻原则 2】本机算力资源档案（整体 gitignore，落点仓根或 config/ 语义目录二选一，须票面裁定）
│
├── .archive/                       # 【保留】原则 3：archive/ → .archive/（git mv 保历史；.gitignore 策略与凭据备份件保留裁定先行）
│   └── config-bak/
│
├── .collab/  tests/  monitor/  eval/  tools/  legacy/  …   # 不变（eval/ 入链或忽略另票 G-2；legacy/ 历史面保留）
├── config.json.example             # 路径键同步：out_dir / auth_key_files / direct_key_files / key_snapshot_file
└── config.json                     # 本机生成件（gitignore），随 config.json.example 同步改键
```

**目标树是否需要再修订：** 需要。主理人已呈现的修订树若按用户三条原话执行（`data/` 整体进 `gateway/data/`、`data-defs/` 合并进 `gateway/data/`），与本评估 §③-3 的推翻结论冲突——`gateway/data/` 应从目标树中删除，`data/` 的 155 件运行态/凭据/日志须分流至 `.work/` 与 `.keys/`，`data-defs/` 9 件按 §③-2 逐文件归宿（7 入 `docs/`、1 入 `gateway/`、1 入 `reporting/`）。`models/` 与 `plugins/` 的提升方向保留，但须拆为两张独立票（`models` 含宿主 junction 同窗条件）。

## ⑤ 三条原则判词汇总

| # | 原则（用户原话） | 判词 | 一句话理由 |
|---|---|---|---|
| 1 | models 和 plugins 提升平级，gateway 只提供基座 | **有条件合理** | `plugins` 提升代价可控（独立票，改装载根/上溯/测试钉）；`models` 提升须与宿主 junction 同窗重指 + 寻址权威面同步，两者禁止合票 |
| 2 | data 放进 gateway，因其为核心静态数据 | **不合理（推翻）** | 现行 `data/` 156 件中静态件仅 1 件（`gateway_profile.json`），其余 155 件为运行态/凭据/日志；整体搬入 `gateway/data/` 只搬混合面，与分家裁定及原则 1 自相矛盾。改写为：`data/` 消亡，运行面→`.work/`、凭据面→`.keys/`、静态档案→仓根本机配置文件，`gateway/data/` 不存在 |
| 3 | archive 应该是 .archive | **合理** | 代码零引用、`.gitignore` 无行、与 `.work/`/`.scratch/` 点前缀约定一致；仅需 `git mv` 保历史 + `.gitignore` 策略与凭据备份件保留裁定先行 |

增补判定：`data/` 与 `data-defs/` 存在本身均为反模式——`data/` 为内容反模式（四语义混放、账本运行态未分流），`data-defs/` 为形态反模式（文档/资源不该成「数据定义包」）；两者均应消亡，`data-defs/` 9 件逐文件归宿见 §③-2。

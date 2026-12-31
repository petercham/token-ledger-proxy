# 回流件：data 语义分家 gauges 归位订正 + 施工席未提交改动只读核实

- 回流席：架构席 `data-semantic-split-gauges-revise`
- 票：`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`（设计件 `.collab/architect/设计-data语义分家-20261225.md`、票件 `.collab/tickets/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md`）
- 时间：2026-12-25 22:22
- 本轮性质：**只写 `.collab/` 文档，生产代码零改动**。施工席 7 个未提交改动保持原样、未碰未还原；`.work/`、`data/`、`.scratch/` 下文件未动；未停/启任何进程。

## 一、订正 diff 要点（gauges 归位 `.work/` → `data/`，用户裁定驱动）

用户最新裁定：「我们之前探测过的各种权重的内存、显存数据就是应该放在 data 里面吧」——`facade_weight_gauges.json`（权重 footprint 标定样本：内存/显存资源消耗量探测数据）按 `data/` 支持数据语义归位，与 `gateway_profile.json` 并列本机专属支持数据、不入 Git；`data/` 整体已 gitignore，无需新增行。原订正版归 `.work/`（依据 `_gauges_path()` 单源 work_dir + 现存缺位）已改。

### 设计件改写面

| 落点 | 改动 |
|---|---|
| 修订记录 | 新增 gauges 归位订正轮记录（落点表达式、写域、缺位判据、同步改写面） |
| §1.3 | gauges 现存缺位再核：`data/comfy-split-leg/` 与 `data/` 顶层均无；`.work/comfy-split-leg/` 唯一文件亦非 gauges（见第三节） |
| §1.4 | `split_gateway.py` 消费面表：`_gauges_path()` :1533 标例外——改指 `env.REPO_ROOT/data/`，不随 work_dir |
| §二归位清单 | gauges 行：归位改 `data/facade_weight_gauges.json`；依据改用户裁定＋§3.5；现存缺位脚本零动作、在盘移 `data/` |
| §3.1 原则 | 勘正注：gauges 例外，`split_gateway.py` 写域由禁动面改为仅 `_gauges_path()` 一处＋两处注释 |
| §3.5（新增） | 落点表达式钉死 `os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`（与 `REPO_ROOT` 两级上溯同源，禁自算上溯/单级错位/经 work_dir）；写域三处（函数体＋:1509、:1512-1514 注释）；调用面复核（仅 `_gauges_load()` :1561 读、`_weight_gauge_register` :1673 写）；缺位零减项放行逐行核对（:1556-1600 stat 异常→`guard=None`→空册，与路径无关；缓存键 `path` 换绑；写回 tmp＋`os.replace` 单源跟随）→不受影响 |
| §4.1 | 前置增 gauges 现存态核；步骤 2：gauges 在盘单独移至 `data/` 而非 `.work/`，缺位零动作并明示 |
| §4.2 | 脚本职责 ①增 gauges 现存态核、②增 gauges 移位、④增 gauges 处置行 |
| §五 A-1 | 增 gauges 处置判据（缺位零动作具名登记；若在盘移位前后字节相等且 `.work/` 不存在） |
| §五 A-3 | 增 gauges 落点读回核（直启读回 `data/facade_weight_gauges.json`；缺位 `_gauges_load()` 返回 `{}` 无异常） |
| §五 A-7 | 零触面增 `split_gateway.py` 仅 `_gauges_path()` 一处＋两处注释 |
| §六边界 | `split_gateway.py` 例外仅三处；`_gauges_load`/`_weight_gauge_register` 等函数体零改；gauges 内容只搬落点 |

### 票件改写面

| 落点 | 改动 |
|---|---|
| 修订记录 | 新增 gauges 归位订正轮记录 |
| 票头三问① | 增 `split_gateway.py:1533` `_gauges_path()` 一处落点改指 `env.REPO_ROOT/data/`＋两处注释；脚本职责增 gauges 移位 |
| 三域归属 | 插件代码域增 `split_gateway.py（仅 _gauges_path()）`；数据面搬迁增 gauges → `data/facade_weight_gauges.json` 若在盘 |
| path_globs | 显式加进 `split_gateway.py`（仅 :1533＋:1509/:1512-1514）；禁超目改写为「除 `_gauges_path()` 外全部」 |
| §①-1/§①-2 | §①-2 增 gauges 归位 `data/` 句 |
| §②写域 | 新增 `split_gateway.py` 写域条（三处）；脚本职责 ①②④ 增 gauges 处置 |
| §②禁动面 | `split_gateway.py` 括号例外；`facade_weight_gauges.json` 只搬落点至 `data/` |
| §③-A1 | 增 gauges 处置判据（同设计 §五 A-1） |
| §③-A3 | 增 gauges 落点读回核（同设计 §五 A-3） |
| §③-A7 | 增 `split_gateway.py` 仅三处；gauges 移位除外字节相等读数 |

**承接确认**：B-1..B-5（`REPO_ROOT` 两级上溯、三缓存统一改写、看门狗仅靠缺位回落、脚本重建源空目录、行号勘正）、运行态→`.work/`、`gateway_profile.json`→`data/`、三 yaml 插件包内零动、`.gitignore` 补 `.work/`、搬迁整体移动＋索引前缀改写、A-1..A-7 硬门——逐字承接、零改动。订正后：设计件 38,066 B / md5 `dfdcf4c53d3bd4523d6dd7c243a041b3`；票件 23,853 B / md5 `97b24a28ea1020a9209ff7e8815f5ebf`。

## 二、施工席 7 个未提交文件只读核实结论（`git diff` 逐文件读）

核实口径：与订正后票面逐项对拍（B-1 `REPO_ROOT` 两级上溯与 `PROFILE_PATH`/`work_dir()` 缺省、plugin_declaration 只换值不删键、ledger_watchdog env＋缺省、`.gitignore` 补 `.work/`、两枚 tests 滚更点）。结论：**7 文件全部可承接，无需回滚重做**（详见下表）。

| # | 文件 | 结论 | 理由（逐项对拍） |
|---|---|---|---|
| 1 | `.gitignore` | **可承接** | `data/`（:5）后增 `.work/`（含注释＋票号），`data/` 行零改。符合 §② 与设计 §3.4。 |
| 2 | `gateway/plugins/comfy_split/env.py` | **可承接** | 新增 `REPO_ROOT = os.path.dirname(os.path.dirname(ROOT))`（:19）——两级上溯，与票 §②「`os.path.dirname(ROOT)`」原表述不同但**语义等价且更严谨**：施工席注块已自证 `ROOT` 实义＝`gateway/plugins/`、两级上溯＝仓根、`dirname(ROOT)` 单级＝`gateway/` 判红；`PROFILE_PATH` 缺省改 `REPO_ROOT/data/gateway_profile.json`、`work_dir()` 缺省改 `REPO_ROOT/.work`；`HERE`/`ROOT` 旧定义、`TIERS_PATH`/`SAFETY_LINES_PATH`/`WEIGHTS_PATH` 零动。B-1 落点正确。 |
| 3 | `gateway/plugins/comfy_split/plugin_declaration.py` | **可承接** | `RUNTIME_ENV` 仅两值换：`GATEWAY_WORK`→`.work/comfy-split-leg`、`GATEWAY_PROFILE`→`data/gateway_profile.json`；键闭集与 `COMFY_ROOT`/`PYTHONUNBUFFERED` 零改（只换值不删键）；段头补一行迁址登记（原注释零改写）。符合 §② 与 §3.2。 |
| 4 | `gateway/ledger_watchdog.py` | **可承接** | `prof_path` 改 `os.environ.get("GATEWAY_PROFILE") or os.path.join(dirname(cfg), "data", "gateway_profile.json")`（env 优先＋缺失/空串回落、config 锚定形制保留）；注释 :799 订正为 `data/gateway_profile.json`；零 gateway import（直读 env 变量）；mtime 守卫缓存与 fail-open 零改。符合 §② 与 §3.3/B-3。 |
| 5 | `tests/selftest_comfy_split_parity.py` | **可承接** | 两枚钉滚更（`env.py`、`plugin_declaration.py`），钉值取 CRLF→LF 归一态现算值，raw 态随注并收。架构席独立复算：`git_blob_sha1`（`blob <len>\0`＋内容）口径下 LF 态 `3080beac…`/`dbc5eedd…` 与 PINNED 逐枚相等、raw 态 `1265cc04…`/`ba5280f4…` 与注释并收值逐枚相等——**现算无误**；P1 判据 `h_raw == pin or h_norm == pin`（:921）双态均可过。 |
| 6 | `tests/selftest_termdom_rename.py` | **可承接** | G-V5-b 段 `meter` 路径仅一处：`ROOT/data/comfy-split-leg/facade_task_metering.jsonl` → `ROOT/.work/comfy-split-leg/facade_task_metering.jsonl`；断言语义零变。符合 §②。注：该钉要求 metering 账已搬至 `.work/`，搬迁前自测必红——与票面「施工前须确认 metering 账已搬至 .work/」一致，属预期中间态。 |
| 7 | `tests/selftest_watchdog.py` | **可承接** | 夹具 `prof_dir`：`tmp/data/comfy-split-leg` → `tmp/data`，`prof_path` 直指 `tmp/data/gateway_profile.json`；注释同步。符合 §② watchdog 新缺省形制。 |

**与订正票面的一处衔接缺口（非回滚项）**：施工席 7 文件中尚无 `split_gateway.py` 的 `_gauges_path()` 订正（订正轮新增写域，施工席被 502 掐断时票面尚未订正）。该项由工程师席续作时补：`_gauges_path()` 改指 `os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`＋:1509、:1512-1514 两处注释订正；补后须滚更 parity（`split_gateway.py` 若在 PINNED 闭集内）——续作时现读核对，架构席未预设。

## 三、`.work/comfy-split-leg` 唯一文件判定

**判定：误搬件（运行产物单文件误置）——处置由工程师席在搬迁脚本阶段对齐，架构席未动。**

证据（只读核实，2026-12-25 22:19）：

- `ls -la`：`.work/comfy-split-leg/` 下除唯一文件 `facade_profile_events.jsonl`（533 B）外，仅三个空子目录 `bench_out/`、`cache/`（含空 `cond_cache/`、`ditout_cache/`、`reflatent_cache/`）、`facade_cache/`——目录骨架像「搬迁预置空壳」，但 `cache/` 下三个空子目录无任何落盘件，源树 `data/comfy-split-leg/` 仍完整 171 个文件（架构席复核 `find … | wc -l = 171`，与主理人核实一致）。
- 唯一文件内容头：单行 JSONL，`ts: 1798208082`、`event: plugin_declaration_drift`，内容为 comfy-A/B/V6 申报 `enabled=1` 而档案 `watch.script` 缺位的漂移归因行——**这是插件运行期 `plugin_declaration.py` 正常写出的 profile 事件（`_default_event_write` 面），不是搬迁产物**。时间戳 1798208082 对应 2026-12-25 22:14 左右（与 `.work/` 目录创建时间 22:14 一致），即施工席启动过一次带新 `GATEWAY_WORK` 注入的插件进程（或 `work_dir()` 被求值并写入一次事件）时落下的。
- 结论：非占位误建（内容是真实运行期写入，非空占位）；非 gauges 误搬（文件名与 gauges 无关，gauges 仍现存缺位）；是**运行产物单文件误置于预置空骨架**——说明施工席已验证过新注入落点可写，但整树搬迁尚未执行（源树 171 文件完整、`data/gateway_profile.json` 未建成、`.scratch/` 无搬迁脚本，与主理人核实一致）。
- 处置：工程师席续作时搬迁脚本前置检查须把 `.work/comfy-split-leg/` 视为「已存在但仅含单文件误置件」——订正后票面 §② 脚本职责①原判据「目标已存在停手上报，禁覆盖」须由工程师席在脚本中对该唯一文件单独处置：该 `facade_profile_events.jsonl` 是运行期 append-only 事件账，**禁删、禁覆盖**；脚本应先将其并入搬迁后的 `.work/comfy-split-leg/`（即随子树整体移动后自然归位），或在前置检查中具名登记「目标残留 1 枚运行产物单文件，搬迁后并入」并停手待主理人确认。架构席只判定、不动文件。

## 四、工程师席续作清单

1. **代码差异补齐**：7 文件已落、可承接；补订正轮新增写域——`split_gateway.py` 仅 `_gauges_path()` :1533 改指 `os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`＋:1509、:1512-1514 两处注释订正（函数外逻辑零改）；补后现读核对 parity `split_gateway.py` 钉（在闭集内则滚更，口径同 §② 现行先例：钉值取 CRLF→LF 归一态 `git_blob_sha1` 现算值、raw 态随注并收）；缺位直启自证 `_gauges_load()` 返回 `{}` 无异常。
2. **自测四册**：`selftest_comfy_split_parity.py`、`selftest_watchdog.py` 全绿；`selftest_termdom_rename.py`、`selftest_condcache_purge_tool.py` 在搬迁后跑（termdom metering 钉要求账已搬）。自测全绿**不得**单独判绿，须 §③ A-1..A-7 一并通过。
3. **停机窗口搬迁脚本**（落 `.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/`，禁落 `tools/`）：前置检查（8080/看门狗未运行、在飞 job＝0、启动环境无残留旧 `GATEWAY_WORK`/`GATEWAY_PROFILE`；`.work/comfy-split-leg/` 残留唯一误置文件处置具名登记、禁删禁覆盖）；整体移动 `data/comfy-split-leg/`→`.work/comfy-split-leg/`；`gateway_profile.json` 单独移至 `data/gateway_profile.json`；**gauges 处置**：现存缺位（架构席已核 `data/` 顶层、`data/comfy-split-leg/`、`.work/comfy-split-leg/` 均无）→脚本零动作并明示具名登记；若施工期发现 gauges 实际在盘→单独移至 `data/facade_weight_gauges.json` 而非 `.work/`；显式重建源空目录；三缓存 index 前缀改写（`keys` 值 `data/comfy-split-leg`→`.work/comfy-split-leg`，`entries` 键与 `bytes/ts/sig` 零改；reflatent 无 index 则跳过＋空断言）；对拍报告（文件数/总字节/entries 数/配方数/metering 字节数/gauges 处置行）。
4. **重启验收 A-1..A-7**：A-1 搬迁对拍（含 gauges 处置判据：缺位零动作具名登记，或移位前后字节相等且 `.work/comfy-split-leg/facade_weight_gauges.json` 不存在）；A-2 索引改写对拍；A-3 重启后落点读回（含缺省读回核＋**gauges 落点读回核：`_gauges_path()` 读回仓根 `data/facade_weight_gauges.json`，缺位 `_gauges_load()` 返回 `{}`**）；A-4 看门狗读 profile 命中；A-5 三缓存根读回＋cond 命中复核（限一次提交，经主理人排程）；A-6 自测四册全绿；A-7 零触面核验（`split_gateway.py` 仅三处、`data/` 顶层零变、gauges 移位除外）。
5. **回滚预案**（§③-0 预声明）：验收失败停 8080 与看门狗 → `RUNTIME_ENV` 两值、`env.py` 缺省、`watchdog` 缺省、`_gauges_path()` 改回旧形制 → `.work/comfy-split-leg/` 移回 `data/comfy-split-leg/`、index 前缀改回 → 重启 → A-3/A-4 复验。

## 五、自证

- 生产文件零改动：订正后 `git status`（`.gitignore gateway/ tests/ data/ .work/ .scratch/`）仍仅施工席 7 个 `M` 文件，`split_gateway.py` 未出现在脏面；架构席仅改动 `.collab/architect/` 设计件与 `.collab/tickets/` 票件（均未跟踪文件）＋本回流件。
- 订正后字节数与 md5：设计件 38,066 B / `dfdcf4c53d3bd4523d6dd7c243a041b3`；票件 23,853 B / `97b24a28ea1020a9209ff7e8815f5ebf`（`wc -c`＋`md5sum` 实测）。
- 未停/启进程，未动 `.work/`、`data/`、`.scratch/` 下任何文件。

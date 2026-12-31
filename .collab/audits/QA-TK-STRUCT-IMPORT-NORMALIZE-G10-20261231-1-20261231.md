# QA 验收结论：TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1

G10-IMPORT-QA: PASS

- 验收席：g10-import-qa（独立验收，只读；未提交、未重启服务、未改任何受验文件）
- 验收对象：`.collab/returns/engineer/TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1-ENGINEER-RETURN.md`（工程席自报，待入链）
- 基线：HEAD `69a7b49`（`69a7b4983d7ef011d4f4b921b6c4d8643aed928a`）
- 设计依据：`.collab/architect/G-10-import-normalize-design-20261231.md`（终验 PASS）

## 一、写域闭集核对（PASS）

`git status --short -- gateway plugins tests` ＋ `git diff --stat` 现读：

| 件 | 读数 |
|---|---|
| `gateway/collector_proxy.py` | 6 ++++--（两处补守卫，各净增 1 行） |
| `gateway/keys_pull.py` | 3 ++-（一处补守卫） |
| `gateway/ledger_watchdog.py` | 3 ++-（一处补守卫） |
| `gateway/plugin_bootstrap.py` | 2 +-（仅 :183 注释一行） |
| `gateway/switch_proxy.py` | 3 ++-（一处补守卫） |
| `tests/selftest_comfy_split_parity.py` | 33 ++++++++++++++++++++++++（PINNED 增条目＋STAGE 注释＋p7 断言） |
| `gateway/__init__.py`（新增，867 B） | 零 import 声明件 |
| `plugins/comfy_split/__init__.py`（新增，1282 B） | 零 import 声明件 |

合计 `6 files changed, 43 insertions(+), 7 deletions(-)`，恰合设计 §6.1 闭集。`gateway/split_gateway.py`、`gateway/observability_container.py`、`config.json` diff 零行（零触）。五处补守卫 diff 逐件现读：均为 `if X not in sys.path:` 包装行独立成行＋插入语句缩进，注入表达式零变（`_SCRIPT_DIR`／`os.path.join(_PKG_ROOT, "monitor")`／`os.path.dirname(os.path.abspath(__file__))`／`HERE` 逐字一致）；顺延量 collector_proxy +2、其余四处 +1，与设计 §三／§6.4-5 一致。`plugin_bootstrap.py` diff 仅 :183 注释补「保留理由＝插件兄弟叶扁平 import 形制（G-10 裁定）」，:105 未动。parity 册 diff 仅 PINNED 增 `__init__.py`（M-E）＋STAGE 注释 21→22 枚＋新增 `p7_package_markers()` 与 `main()` 调用行；P0/P1/P2/P3 四函数体零触。

## 二、零副作用与钉值（PASS）

- 两枚 `__init__.py` AST 直证：`ast.walk` 检 `ast.Import`／`ast.ImportFrom` 命中零条。
- `git hash-object plugins/comfy_split/__init__.py` 现算 `71fb110d08468661d3d892c8c2cb8d81167f3821`，与 PINNED 钉值逐字一致（`gateway/__init__.py` 现算 `e5cd8676883e14da11b0cea70cd81621a9f32276`，非 P0 钉面，无需入册）。
- 仓根 `.venv\Scripts\python.exe -c "import gateway; import plugins.comfy_split"`：`aiohttp`／`split_gateway`／`collector_proxy` 均未入 `sys.modules`（`gateway` 与 `plugins.comfy_split` 本身在场）。
- `grep -rn 'from \.' gateway/ plugins/comfy_split/ --include="*.py"`：零命中（退出码 1）。
- `grep -rn 'sys.path.insert' gateway/ plugins/comfy_split/ --include="*.py"`：**14 行 / 11 文件**（gateway/ 11 行＋plugins/comfy_split/ 3 行），与设计 §〇.3 逐点计数一致，无增无删（注：全仓 grep 会混入 tests/ 等出界面文件，计数口径以设计 §〇.3 的 `gateway/ + plugins/comfy_split/` 双口径为准）。

## 三、九册独立复跑（八册全绿，consume_legs 既存红）

| 守卫册 | 解释器 | QA 复跑读数 |
|---|---|---|
| `selftest_comfy_split_parity.py` | `.venv\Scripts\python.exe` | **94 passed, 0 failed**（P7 四行 PASS） |
| `selftest_bzone_hooks.py` | `.venv\Scripts\python.exe` | **7 green, 0 red** |
| `selftest_plugin_registry.py` | `.venv\Scripts\python.exe` | **77 passed, 0 failed** |
| `selftest_consume_legs.py` | `.venv\Scripts\python.exe` | **15 green, 5 red**（见 §四定谳） |
| `selftest_termdom_rename.py` | 基座 `C:\Work\ComfyUI-cu130\py-base-cu130\python.exe`（.venv 缺 aiohttp，册头口径） | **232 passed, 0 failed** |
| `selftest_registry_consume.py` | 基座 `C:\Work\ComfyUI-cu130\py-base-cu130\python.exe` | **56 passed, 0 failed** |
| `selftest_llm_probe.py` | `.venv\Scripts\python.exe` | **6 green, 0 red** |
| `selftest_gate_registry.py` | `.venv\Scripts\python.exe` | **8 green, 0 red** |
| `selftest_env_profile.py` | `.venv\Scripts\python.exe` | **17 passed, 0 failed** |

## 四、consume_legs 既存红定谳（亲手 stash 基线复核）

工作树复跑：`20 checks, 15 green, 5 red`（C8×3＋C9×2）。`git stash -u` 回基线 HEAD `69a7b49`（两枚 `__init__.py` 撤走、六文件 diff 全撤）复跑同一册：同样 `20 checks, 15 green, 5 red`，15 条 PASS 行与 3 条 FAIL 行（observability_container blob、C9 sha1、C9 行数）逐字相同；`git stash pop` 后 `git status --short` 与 `git diff --stat` 与 stash 前快照逐字一致（STATUS_IDENTICAL / DIFFSTAT_IDENTICAL），`git stash list` 空。

**订正工程席回流件 §四「FAIL 行逐字相同」表述**：2 条 C8 collector_proxy FAIL 行**不逐字相同**——基线 blob `1b7d39c90f8750850177cde48525608152000007`／行数 3739 vs 工作树 blob `190dd35b37be72cbcd6aed76bfc4d26ce6bdd570`／行数 3741（差恰为本票两处补守卫各净增 1 行的必然后果）；`want` 侧（`f1b7b5b09efc574d5f38b6080a523f70621f1dd4`／3377）与另一四行逐字一致。定谳不受影响：基线 HEAD 本身已红（钉值锚在 `collector_proxy.py` 3739 行／blob 1b7d39c 的更早状态，`observability_container.py` blob 漂移、C9 `split_gateway.py` h_prompt 段 110 行 vs 钉 108 行同为基线既存），本票对 `collector_proxy.py` 仅守卫包装、零触 `split_gateway.py`／`observability_container.py`，红的归因不在本票。

**钉值滚更处置**：consume_legs C8/C9 钉值滚更（`collector_proxy.py` blob＋行数、`observability_container.py` blob、`split_gateway.py` h_prompt 段哈希＋行数）不在本票写域闭集内，须另立处置票或并入后续票（工程席回流件 §六意见采纳）；本票结论不以该册绿为前提，验收面为其余八册全绿＋基线红定谳闭合。

## 五、红线核对（PASS）

无凭据明文（diff 全面复核）；无 `config.json` 改动；QA 本席未提交、未重启服务、未改任何受验文件；stash 往返完整恢复已逐字核对。

## 结论

**G10-IMPORT-QA: PASS**——写域闭集、零 import 包标记、五点补守卫、parity 册滚更、九册读数（八绿＋一既存红基线定谳）全部与设计 §三／§6.4-5 一致，可入链。consume_legs 钉值滚更另立处置。

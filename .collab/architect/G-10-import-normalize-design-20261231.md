# G-10 设计：包标记与 import 归一（`gateway/` 与 `plugins/comfy_split/`）

- 票号：TK-STRUCT-IMPORT-NORMALIZE-G10-20261231-1（施工票另立，本件为设计先行）
- 基线 HEAD：`0106b0f`（G-9 单提交；`git log -1 --oneline` 现读确认，2026-12-31）
- 前置：G-8/G-9 已入链（`registry_status.py` / `shape_gate.py` / `weights.py` 叶外移完成）
- 写域：本设计件仅落 `.collab/architect/`；施工写域见 §七。**本件不改任何代码、不重启任何服务、不提交。**
- 结论先行：**部分可归一**——`__init__.py` 包标记与 `gateway/` 侧 `paths`/`env_probe`/`plugin_registry` 等纯内核族相对 import 可归一；`plugins/comfy_split/` 全部兄弟叶 import 与 `gateway/` 的 `HERE` 插入腿**须保留扁平形制**，理由为双重装载实测（§四.1/§四.2 判定依据）。`sys.path.insert` 收敛为「守卫形保留、去重合并、零删除」。

---

## 〇、现读行号表

行号全部现读自 HEAD `0106b0f`（grep/Read/AST 扫描）。分类口径：扁平＝`import xxx`/`from xxx import`（无包前缀、靠 `sys.path` 注入解析）；相对＝`from . import`/`from .xxx import`；已带包前缀＝`plugins.comfy_split.*`/`plugins.llm_probe`；仅标准库/第三方＝import 根 ⊆ stdlib ∪ {aiohttp, yaml, psutil}。

> **基线与在途改动注记（O-5，订正 2026-12-31）**：本设计基线为 HEAD `0106b0f`；工作树现存 `gateway/collector_proxy.py` 未提交在途改动（+45 行 `_overflow_prompt_tokens`，账本 400 超窗真实输入量修复的独立在途票，非本设计席所为）。该 diff 锚在 :2229，**`:79-80` 注入点行号未漂移**。G-10 施工须与该在途改动错开：补守卫基于工作树现态定位，**禁止回退或覆盖**在途改动，入链前与在途改动隔离（主理人裁定）。

### 〇.1 `gateway/`（17 个 `.py`，`gateway/__init__.py` 缺位）

| 文件 | 行数 | import 形制 | 关键 import 行（现读） |
|---|---|---|---|
| `collector_proxy.py` | 3694 | 扁平（同目录小件 6 枚）+ 函数体内扁平 | :79-80 `sys.path.insert`；:85 `from paths import expand_path`；:96 `import keyauth as _keyauth`；:110 `import hook_registry`；:117 `import plugin_bootstrap`；:123 `import plugin_registry`；:132 `import gate_registry`；:318 函数体内 `from paths import load_config`；:82 `import monitor_ext`（monitor 目录注入） |
| `env_probe.py` | 334 | 仅标准库/第三方 | :27-31 stdlib；:35 `import psutil`（try）；零包内 import |
| `env_profile.py` | 160 | 扁平（1 枚） | :35 `sys.path.insert(0, HERE)`（`if HERE not in sys.path` 守卫）；:37 `from env_probe import (...)` |
| `gate_registry.py` | 651 | 仅标准库 | 零包内 import |
| `hook_registry.py` | 111 | 仅标准库 | 零包内 import |
| `keyauth.py` | 441 | 仅标准库 | 零包内 import |
| `keybook_tool.py` | 320 | 扁平（1 枚顶层 + 1 枚函数体内） | :37 `import keyauth`；:55 函数体内 `import paths`；:319 `if __name__ == "__main__"` |
| `keys_pull.py` | 275 | 扁平（1 枚） | :57 `sys.path.insert(0, dirname(abspath(__file__)))`（**无守卫**）；:59 `from paths import expand_path, load_config` |
| `ledger_watchdog.py` | 1593 | 扁平（函数体内 6 枚） | :98 `sys.path.insert(0, HERE)`（**无守卫**）；:202/:336/:418/:682 `from paths import expand_path`；:1355 `from paths import ports_from_config` |
| `observability_container.py` | 142 | 扁平（1 枚） | :41 `sys.path.insert(0, HERE)`（守卫）；:43 `from plugin_registry import load_declarations` |
| `paths.py` | 118 | 仅标准库 | :117 函数体内 `import pprint`；零包内 import |
| `plugin_bootstrap.py` | 451 | 扁平（3 枚）+ 已带包前缀（3 枚） | :102 `sys.path.insert(0, HERE)`（守卫）；:105 `sys.path.insert(0, _REPO_ROOT)`（守卫）；:107-109 `import hook_registry/plugin_registry/gate_registry`；:178 `import plugins.comfy_split.plugin_declaration`；:183 `sys.path.insert(0, pkg_dir)`（守卫）；:184 `import plugins.comfy_split.split_gateway`；:217 `import plugins.llm_probe` |
| `plugin_registry.py` | 293 | 扁平（1 枚） | :62 `sys.path.insert(0, HERE)`（守卫）；:63 `import paths` |
| `safeload_probe.py` | 206 | 仅标准库 | 零包内 import |
| `stdio_tee.py` | 70 | 仅标准库 | 零包内 import |
| `switch_proxy.py` | 425 | 扁平（函数体内 2 枚） | :46 `sys.path.insert(0, HERE)`（**无守卫**）；:182 `from paths import load_config`；:408 `from paths import ports_from_config` |
| `watchdog-launcher.py` | 67 | 仅标准库 | 零包内 import |

### 〇.2 `plugins/comfy_split/`（16 个 `.py`，`__init__.py` 缺位；`plugins/__init__.py` 已在岗，15 行）

| 文件 | 行数 | import 形制 | 关键 import 行（现读） |
|---|---|---|---|
| `cond_split.py` | 397 | 扁平（3 枚） | :27 `from profile import urls`（try 块）；:31 `import env`；:39 `from stage_timing import PROMPT, build_graph` |
| `condcache_purge_tool.py` | 212 | 扁平（1 枚） | :43 `sys.path.insert(0, HERE)`（守卫）；:45 `import env` |
| `env.py` | 148 | 仅标准库 | 零包内 import（:19 `REPO_ROOT = dirname(ROOT)` 一级上溯） |
| `media_profile.py` | 186 | 仅标准库 | 零包内 import |
| `offline_derive.py` | 221 | 扁平（2 枚） | :59 `sys.path.insert(0, HERE)`（守卫）；:61 `import env`；:62 `import split_rules` |
| `plugin_declaration.py` | 799 | 扁平（1 枚函数体内） | :655 函数体内 `import env`；其余 stdlib |
| `profile.py` | 168 | 扁平（1 枚） | :18 `import env` |
| `registry_face.py` | 664 | 扁平（1 枚函数体内） | :109 函数体内 `import plugin_declaration as _pdecl`；:36-41 stdlib + yaml |
| `registry_status.py` | 141 | 扁平（1 枚） | :20 `import registry_face as _registry_face`（G-8 新模块，扁平形制已定） |
| `safety_lines.py` | 365 | 扁平（1 枚） | :39 `import env` |
| `shape_gate.py` | 41 | 仅标准库 | 零 import（G-9 新模块） |
| `split_gateway.py` | 8918 | 扁平（12 枚）+ `sys.path` 兜底 1 枚 | :66 `import env`；:87-88 `from profile import load/load_full`；:95 `import plugin_declaration`；:101-104 `import registry_face / registry_status / shape_gate / weights`（:101 `import registry_face as _registry_face`；:102 `import registry_status as _registry_status`；:103 `import shape_gate as _shape_gate_mod`；:104 `import weights as _weights_mod`——G-8/G-9 扁平形制已定）；:288 `from cond_split import ...`；:290 `from split_graphs import ...`；:292 `import split_rules`；:293 `import safety_lines`；:5428 `sys.path.insert(0, _GATEWAY_DIR)`（上溯三级补 `gateway/`，守卫）；:5429 `import keyauth`；:8917 `if __name__ == "__main__"` |
| `split_graphs.py` | 224 | 扁平（4 枚） | :22 `import env`；:26 `from stage_timing import ...`；:27 `from cond_split import ...`；:29 `from split_rules import EXEC_SAMPLERS` |
| `split_rules.py` | 1507 | 扁平（2 枚） | :44 `import env`；:45 `import media_profile` |
| `stage_timing.py` | 262 | 扁平（2 枚） | :31 `from profile import urls`（try 块）；:36 `import env` |
| `weights.py` | 78 | 仅标准库 | :17 `import os`（G-9 新模块） |

全仓 AST 扫描确认：`gateway/` 与 `plugins/comfy_split/` 内 `from .` / `from ..` 相对 import **零在岗**；已带包前缀 import 仅 `plugin_bootstrap.py:178/:184/:217`（及 `tests/selftest_llm_probe.py:48`）。

### 〇.3 `sys.path.insert` 全部注入点（生产代码面，排除 `.scratch/`、`.venv/`；**逐点计数 14 行＝`gateway/` 11 行 + `plugins/comfy_split/` 3 行**，`grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 现读）

> 计数口径（行/文件双口径，全文统一）：下表 17 行中 `bootstrap.py:26-27`、`reporting/` 两枚、`legacy/`+`eval/` 各合并为一行（共 5 行属出界面），逐点计数以 `gateway/` + `plugins/comfy_split/` 的 14 行 / 11 文件为准；`gateway/` 侧补守卫的无守卫 **5 行 / 4 文件**逐点列于 §三；有守卫 **9 行 / 7 文件**。

| 注入点 | 守卫 | 目的 |
|---|---|---|
| `bootstrap.py:26-27` | 无 | 仓根 + `gateway/`（`paths.py` 查找） |
| `gateway/collector_proxy.py:79-80` | 无 | `_SCRIPT_DIR`（gateway/）+ `_PKG_ROOT/monitor`（`monitor_ext`） |
| `gateway/env_profile.py:35` | `if HERE not in sys.path` | gateway/（`env_probe`） |
| `gateway/keys_pull.py:57` | 无 | gateway/（`paths`） |
| `gateway/ledger_watchdog.py:98` | 无 | gateway/（`paths`） |
| `gateway/observability_container.py:41` | `if HERE not in sys.path` | gateway/（`plugin_registry`） |
| `gateway/plugin_bootstrap.py:102` | `if HERE not in sys.path` | gateway/（内核族小件） |
| `gateway/plugin_bootstrap.py:105` | `if _REPO_ROOT not in sys.path` | 仓根（`plugins.*` 包解析） |
| `gateway/plugin_bootstrap.py:183` | `if pkg_dir not in sys.path` | `plugins/comfy_split/`（插件兄弟叶） |
| `gateway/plugin_registry.py:62` | `if HERE not in sys.path` | gateway/（`paths`） |
| `gateway/switch_proxy.py:46` | 无 | gateway/（`paths`） |
| `plugins/comfy_split/condcache_purge_tool.py:43` | `if HERE not in sys.path` | 插件目录（`env`） |
| `plugins/comfy_split/offline_derive.py:59` | `if HERE not in sys.path` | 插件目录（`env`/`split_rules`） |
| `plugins/comfy_split/split_gateway.py:5428` | `if _GATEWAY_DIR not in sys.path` | gateway/（`keyauth` A 叶） |
| `monitor/monitor_ext.py:58` | （守卫形，`str(_GATEWAY_DIR)`） | gateway/ |
| `reporting/daily_report.py:22` / `reporting/html_report.py:25` | 无 | gateway/（`paths`） |
| `legacy/scheduler.py:52` / `eval/flux-bench/run_bench.py:15` | — | 保留现位区/评测面，**出界** |

### 〇.4 装载入口链

1. **生产启动**：`start-proxy.bat:19` → `python gateway/collector_proxy.py --config ...`（**脚本路径直跑**，`__package__` 为空、`__name__ == "__main__"`，脚本目录自动入 `sys.path[0]`）；`collector_proxy.py:79-80` 再插 gateway/ 与 monitor/；顶层扁平 import 6 枚内核族；:117 `import plugin_bootstrap` → 其 :102/:105 插 gateway/ 与仓根 → :107-109 扁平 import 内核族 → 函数体内 :178/:184 以**包前缀** `plugins.comfy_split.*` 装载插件（`plugins/__init__.py` 已在岗，`comfy_split/__init__.py` 缺位靠命名空间包解析），:183 先插 `pkg_dir` 使插件兄弟叶扁平 import 可解析 → `split_gateway.py:5428` 上溯三级补 gateway/ 解析 `keyauth`。
2. **插件独立直跑**：`split_gateway.py:8917` `if __name__ == "__main__": main()`；脚本目录自动入 `sys.path[0]`，扁平兄弟叶 import 全部成立（parity P3c/P3d 以 `cwd=PKG` 子进程直证 `import split_gateway` 与 `split_gateway.py -h`）。
3. **tests 夹具**：49 册（`ls tests/selftest_*.py` 现读）、66 处 `sys.path.insert`（`grep -rn "sys.path.insert" tests/*.py` 现读，含 `selftest_comfy_split_parity.py:1285/:1317/:1378` 三处字符串字面注入样本）；其中 `import split_gateway` 顶层扁平夹具 17 册（bridgecid_gateface / condcache_lookup_poison / extenum_passthru / facade_route_arm / hfree_vurl / p5gate_samecard / preview_bridge / pre_submit_calibration / registry_consume / registry_hash_content_sync / registry_sync / resident_admission / switchctrl / taskerr / termdom_rename / viewstat_passthru / wsequiv_passthru）。形制分两类：① `sys.path.insert(0, PKG)` 后**顶层扁平** `import split_gateway as cg`（如 `tests/selftest_termdom_rename.py:147`）；② `sys.path.insert(0, ROOT)` 后包前缀 `import plugins.llm_probe`（`tests/selftest_llm_probe.py:48`）。parity `p2_import_closure()`（`tests/selftest_comfy_split_parity.py:1130-1153`）AST 只认 `n.level == 0` 的 `ImportFrom`，相对 import 不计入 import 根判定。

---

## 一、处置裁定总览

| 面 | 裁定 |
|---|---|
| `gateway/__init__.py` | **新增**，空包标记 + 头注释（形制对齐 `plugins/__init__.py`：只声明包域与依赖单向红线，零 import） |
| `plugins/comfy_split/__init__.py` | **新增**，同上（零 import；不得 `import split_gateway` 等——否则包导入即拉起 aiohttp/服务面） |
| `plugins/__init__.py` | **不动**（已在岗） |
| `gateway/plugins/` 残留 | **不存在**（现读 `ls` 无此目录；G-1 提升已完成，盘点 G-10 原始口径的 `gateway/plugins/comfy_split/__init__.py` 路径已漂移，§六.1 登记差异） |
| `gateway/` 相对 import 转换 | **部分可转**：仅 `paths`/`env_probe`/`plugin_registry` 三个叶子依赖且**无函数体内惰性 import 混用**的文件可转（§四.2 逐文件表）；`collector_proxy.py`、`ledger_watchdog.py`、`switch_proxy.py`、`keybook_tool.py` 函数体内惰性 import 与顶层扁平 import 混用，须保留扁平（§四.2 判定依据） |
| `plugins/comfy_split/` 相对 import 转换 | **零转换**，全部保留扁平（§四.1 双重装载判定：顶层扁平装载面与包前缀装载面并存，相对 import 只在包上下文成立，直跑/顶层夹具面即 `ImportError: attempted relative import with no known parent package`） |
| `sys.path.insert` 收敛 | **保留全部注入点**，仅做：无守卫 → 补 `if X not in sys.path` 守卫（`collector_proxy.py:79-80`、`keys_pull.py:57`、`ledger_watchdog.py:98`、`switch_proxy.py:46`）；`plugin_bootstrap.py:183` 注释补「保留理由＝插件兄弟叶扁平 import 形制（G-10 裁定）」；**零删除** |

---

## 二、`__init__.py` 补件裁定

- `gateway/__init__.py`：新增。内容仅限包域声明（服务主链：反代 + 看护 + 换载闸 + 内核族）+ 依赖单向红线（内核族不 import 插件代码）。**零 import 语句**，防 `import gateway` 误拉 `collector_proxy` 服务面。
- `plugins/comfy_split/__init__.py`：新增。内容仅限包域声明（ComfyUI 分段插件本体）+ import 闭集红线（stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪ `keyauth`，对齐 parity P2）。**零 import 语句**，防包导入即触发 `split_gateway.py:66` 顶层 `import env` 链与 aiohttp 依赖。
- `plugins/__init__.py`：不动。
- **P0 accommodation 机制（订正 2026-12-31，必改 1 闭合）**：`p0_dir_closure()`（`tests/selftest_comfy_split_parity.py:1106-1112`）取 `os.listdir(PKG)` 非点文件集与 `expected_now()`（PINNED 键集）做 `present == exp` 精确比对，补 `plugins/comfy_split/__init__.py` 后 `present` 恒为 22 枚，**不做 accommodation 必判红**。裁定选 **(b) `__init__.py` 入 PINNED 应到集、blade 标 `M-E`**（21 → 22 枚，复用 G-8 `registry_status.py` / G-9 `shape_gate.py`+`weights.py` 新模块入册先例，零判定结构改动）：施工席新建 `__init__.py` 后以 `git hash-object` 现算钉值入 `PINNED`（raw 态 / CRLF→LF 归一态 `or` 语义现算，与 §5.2 口径一致），`STAGE` 计数注释随登 `rev-IMPORT-NORMALIZE-G10` 链条。`__init__.py` 零 import，P2 闭包自动满足（import 根集为空 ⊆ 闭集）；P1 钉现算滚更与 `split_gateway.py` 钉零滚更口径并存（§5.2）。
- `gateway/__init__.py` **不在 P0 射程**（P0 只扫 `plugins/comfy_split/` 目录），可按 §六 QA 点 4 的 AST 零 import 断言单独验。**在场断言现无在岗**（`grep -n "__init__" tests/selftest_bzone_hooks.py tests/selftest_plugin_registry.py` 零命中，O-3 订正），施工票在 §6.1 唯一落点 `tests/selftest_comfy_split_parity.py` 新增断言（两枚 `__init__.py` 在场且零 import），`selftest_plugin_registry.py` 不读 `plugins/comfy_split/` 目录闭集，不得承载此断言。

---

## 三、`sys.path.insert` 收敛方案

收敛目标＝**去重与守卫统一，零删除**。14 行 / 11 文件注入点（`gateway/` 11 行 + `plugins/comfy_split/` 3 行，§〇.3）逐点对应一条独立装载链（§〇.4），删除任一行都会在某条装载链上断 import；MANIFEST.md §2.2 已登记 `sys.path.insert` 是 `importlib` 从文件路径加载的兜底形制先例。

- 补守卫（幂等化，无守卫 **5 行 / 4 文件**）：`collector_proxy.py:79`（`sys.path.insert(0, _SCRIPT_DIR)`）、`collector_proxy.py:80`（`sys.path.insert(0, os.path.join(_PKG_ROOT, "monitor"))`）、`keys_pull.py:57`（`sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`）、`ledger_watchdog.py:98`（`sys.path.insert(0, HERE)`）、`switch_proxy.py:46`（`sys.path.insert(0, HERE)`）各改为 `if X not in sys.path:` 形（与 `plugin_bootstrap.py:102` 先例同形：`if` 包装行独立成行 + 插入语句缩进，净增 1 行/处）。**行号顺延口径**（与 §6.4-5 一致：以（文件，注入点语句特征）定位，行号按插入点上方增行数顺延）：`collector_proxy.py` 两处连续注入点补守卫各净增 1 行，其后所有代码行号顺延 +2（§〇.1 该文件后续锚点 :85/:96/:110… 顺延 +2 属预期）；`keys_pull.py` / `ledger_watchdog.py` / `switch_proxy.py` 各净增 1 行，注入点之后所有代码行号顺延 +1。`collector_proxy.py:79-80` 补守卫须基于工作树现态定位（O-5：在途 +45 行 diff 锚 :2229，:79-80 未漂移，禁止回退/覆盖在途改动）。
- 保留不动（有守卫 **9 行 / 7 文件**）：`env_profile.py:35`、`plugin_bootstrap.py:102/:105/:183`、`plugin_registry.py:62`、`observability_container.py:41`、`condcache_purge_tool.py:43`、`offline_derive.py:59`、`split_gateway.py:5428`——各对应一条独立装载链（§〇.4），无单一入口可下沉（`plugin_bootstrap` 只在 8080 进程内走，插件直跑与 tests 夹具不经过它）。**有守卫 9 行文件行号零变**（本票零触其守卫块）。`plugin_bootstrap.py:183` 唯一改动为注释补记「保留理由＝插件兄弟叶扁平 import 形制（G-10 裁定）」，不改插入语句本身（O-2）。
- 回滚口径：本票为纯 import 形制改动，`git revert` 单提交即全量回滚；`__init__.py` 两枚为新增文件，删除即回滚；无配置/数据/服务面变更，**不需重启任何服务**（施工后仅跑守卫册）。

---

## 四、相对 import 转换判定

### 4.1 `plugins/comfy_split/`：零转换（判定依据＝双重装载实测）

`plugins/comfy_split/` 共 16 枚 `.py`（含 `split_gateway.py` 本体）/ 15 枚兄弟叶同时存在两种装载上下文：

- **包上下文**：`plugin_bootstrap.py:184` `import plugins.comfy_split.split_gateway` ——此时 `__package__ == "plugins.comfy_split"`，相对 import 可成立。
- **非包上下文**：① 插件直跑 `python plugins/comfy_split/split_gateway.py`（`start` 形制 + parity P3d 子进程直证）；② tests 夹具 `sys.path.insert(0, PKG)` 后 `import split_gateway`（`selftest_termdom_rename.py:147` 等 17 册顶层扁平夹具）——此时 `__package__ == ""`，任何 `from . import env` 立即 `ImportError`。

两种上下文在现行代码中**同时在岗且都有守卫册钉住**（P3c/P3d 钉直跑面；`plugin_bootstrap` 链钉包面）。相对 import 转换须二选一：要么放弃直跑/顶层夹具面（触 parity P3 + 17 册 tests，属 G-10 出界），要么把所有装载入口改为包前缀（触 `plugin_bootstrap` 白名单钉 C7/T4 与 tests 形制，属 G-12/G-13 外的装载重构）。**故裁定：全部 16 枚保留扁平 import**，`__init__.py` 仅作包标记，扁平 import 在包上下文下仍由 `plugin_bootstrap.py:183` 的 `pkg_dir` 注入解析，与现状逐字节等价。

### 4.2 `gateway/`：逐文件判定

| 文件 | 裁定 | 依据 |
|---|---|---|
| `env_profile.py` | **可转**：`from env_probe import ...` → `from .env_probe import ...` | 顶层唯一包内 import；`env_probe` 仅 stdlib；:35 守卫插入可删 |
| `observability_container.py` | **可转**：`from plugin_registry import ...` → `from .plugin_registry import ...` | 顶层唯一包内 import；:41 守卫插入可删 |
| `plugin_registry.py` | **可转**：`import paths` → `from . import paths` | 顶层唯一包内 import；:62 守卫插入可删 |
| `keys_pull.py` | **可转**：`from paths import ...` → `from .paths import ...` | 顶层唯一包内 import；:57 插入可删 |
| `collector_proxy.py` | **保留扁平** | :79-80 插入点还服务 `monitor_ext`（monitor 目录，非包内）；顶层 6 枚扁平 import + :318 函数体内 `from paths import ...` 混用；`__main__` 直跑入口（`start-proxy.bat:19`）`__package__` 为空，相对 import 全部失效 |
| `ledger_watchdog.py` | **保留扁平** | :98 插入服务 `importlib` 文件路径加载先例（MANIFEST §2.2 登记）；6 处函数体内 `from paths import ...` 惰性 import |
| `switch_proxy.py` | **保留扁平** | :46 插入同 MANIFEST §2.2 先例；:182/:408 函数体内惰性 import |
| `keybook_tool.py` | **保留扁平** | :37 顶层 `import keyauth` + :55 函数体内 `import paths` 混用；`__main__` 直跑入口 :319 |
| `plugin_bootstrap.py` | **保留扁平** | :107-109 内核族扁平 import 与 :178/:184/:217 包前缀 import 并存；:102/:105/:183 插入各服务不同装载链（§〇.4）；相对 import 只解决前者，解决不了后者 |
| 其余 8 枚（`env_probe`/`gate_registry`/`hook_registry`/`keyauth`/`paths`/`safeload_probe`/`stdio_tee`/`watchdog-launcher`） | **无 import 可转** | 零包内 import |

**转换后插入点删除口径**：`env_profile.py`/`observability_container.py`/`plugin_registry.py`/`keys_pull.py` 四枚转换后，`HERE`/`sys.path.insert` 段可删；但 `plugin_registry.py:DEFAULT_CONFIG_PATH` 依赖 `paths.PKG_DIR`，转换后 `from . import paths` 仍在顶层，语义不变。**前提条件**：四枚文件在包上下文下被 import——`plugin_registry` 经 `collector_proxy:123` 扁平 import，`collector_proxy` 自身保留扁平，`plugin_registry` 转相对 import 后在 `collector_proxy` 的扁平装载链下 `__package__` 为空 → **同样失效**。故四枚转换的**生效前提**是 `collector_proxy.py` 也走包上下文（`import gateway.collector_proxy`），而该入口现行不存在（`start-proxy.bat` 直跑脚本文件）。**终裁：`gateway/` 侧相对 import 转换整体降为「有条件可转」——本票不执行，留待装载入口统一票（G-12 扩充前置或独立装载重构票）**；本票 `gateway/` 侧仅补 `__init__.py` + 补守卫。判定逻辑零触：未达生效前提即不转，禁止「统一好看」式扩大转换范围。

---

## 五、风险与出界条件

### 5.1 装载顺序风险防护（施工后必跑守卫册清单）

| 守卫册 | 覆盖面 | 必绿判据 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` | P0 目录闭集（**22 枚**，含 `__init__.py` 入 PINNED M-E）/ P1 逐枚 blob 钉 / P2 import 闭包 / P3 行为基线（含直跑 `import split_gateway` + `-h`） | 全绿；`__init__.py` 钉值 `git hash-object` 现算入册（§二/§5.2） |
| `tests/selftest_bzone_hooks.py` | 内核族 import 根 ⊆ stdlib 白名单 | 全绿（`__init__.py` 零 import 不破白名单） |
| `tests/selftest_plugin_registry.py` | 申报读取腿（`load_declarations`） | 全绿 |
| `tests/selftest_consume_legs.py` | `plugin_bootstrap` 包前缀装载白名单钉 C7（:806-808 三枚静态显式 import 钉，O-1 补） | 全绿 |
| `tests/selftest_termdom_rename.py` | `import split_gateway as cg` 顶层扁平夹具面 | 全绿（本票零触该面，回归确认） |
| `tests/selftest_registry_consume.py` | `import split_gateway` 顶层夹具（17 册之一，O-1 补） | 全绿（本票零触该面，回归确认） |
| `tests/selftest_llm_probe.py` | `import plugins.llm_probe` 包前缀面 | 全绿 |
| `tests/selftest_gate_registry.py` | `gate_registry` 导入面 | 全绿 |
| `tests/selftest_env_profile.py` | `env_profile` → `env_probe` 链 | 全绿 |

### 5.2 parity 钉值滚更口径

- `split_gateway.py` 钉现值：`46ef4c7a75cf88b15d5647375f0445404d28c11f`（`tests/selftest_comfy_split_parity.py:960`，现读）。本票**不改 `split_gateway.py` 任何行**（§四.1 零转换），钉值零滚更；施工席须现读 HEAD 钉值复核，禁止照抄本设计件值。
- 凡本票触动的 `.py`（`collector_proxy.py`/`keys_pull.py`/`ledger_watchdog.py`/`switch_proxy.py` 四枚补守卫）——四枚均**不在 parity PINNED 应到集**（PINNED 只收 `plugins/comfy_split/` 21 枚 → 本票后 22 枚，§二），钉值面零影响；但 `plugin_bootstrap.py` 若仅补注释（§〇.3 裁定）亦不在 PINNED。
- 钉值现算方法（沿 G-9 设计 §6.3 先例）：`git hash-object` 口径，raw 态与 CRLF→LF 归一态以 `or` 语义现算（`p1_blob_pins()` 现读 `h_raw == pin or h_norm == pin`，O-4：禁止误作「双态均须相等」）；任何一枚钉值变动须在 parity 注释链尾随登 `rev-IMPORT-NORMALIZE-G10` 链条，禁止静默改钉。
- `plugins/comfy_split/__init__.py` **入 P0 应到集、blade `M-E`**（§二 accommodation 选 (b)），P0 计数 **21 → 22 枚**；`gateway/__init__.py` 不在 P0 射程。`split_gateway.py` 钉 `46ef4c7a…` 零滚更。

### 5.3 出界条件（任一断言未达成即停手）

1. 任一守卫册（§5.1）红且归因到本票改动 → 停手回滚，禁止为修复而扩大转换范围。
2. `__init__.py` 引入任何 import 语句（包导入拉起服务面）→ 停手。
3. 任何 `.py` 出现相对 import 且未先确认全部装载入口走包上下文 → 停手（§四.2 前提未达）。
4. `sys.path.insert` 任一注入点被删除 → 停手（本票零删除裁定）。
5. `split_gateway.py` 业务 def 或 import 行被触碰 → 停手（本票零触）。
6. `tests/` 判定结构（P0/P1/P2/P3 判据）被修改 → 停手；唯一例外＝`__init__.py` 入 PINNED `M-E`（§二 accommodation (b)：增一枚 PINNED 条目 + `STAGE` 计数注释随登，**不改判据函数体**）与 `__init__.py` 在场/零 import 断言新增（§六 QA 点 4）。`p0_dir_closure()` / `p1_blob_pins()` / `p2_import_closure()` / `p3_behaviour_baseline()` 四函数体零触。
7. 施工席自行 `git commit` → 停手（主理人裁定后入链，G-8/G-9 先例）。

---

## 六、写域闭集、禁止触碰面、施工顺序、QA 验收要点

### 6.1 写域闭集（施工票据本设计开出）

- 新增：`gateway/__init__.py`、`plugins/comfy_split/__init__.py`（零 import 声明件）。
- 修改（仅补守卫/注释）：`gateway/collector_proxy.py`（:79-80，基于工作树现态、O-5 隔离在途改动）、`gateway/keys_pull.py`（:57）、`gateway/ledger_watchdog.py`（:98）、`gateway/switch_proxy.py`（:46）、`gateway/plugin_bootstrap.py`（:183 注释补保留理由——唯一改动行，插入语句本身零触；:105 注释 `:175/:185` 行号漂移登记为装载入口统一票观察项 O-2，本票不顺手订正）。
- 修改（唯一落点，订正 2026-12-31）：`tests/selftest_comfy_split_parity.py` —— ① `__init__.py` 入 `PINNED`（blade `M-E`，钉值 `git hash-object` 现算）+ `STAGE` 计数注释随登；② 新增断言两枚 `__init__.py` 在场且零 import。`selftest_plugin_registry.py` 不读 `plugins/comfy_split/` 目录闭集，不得承载此断言。

### 6.2 禁止触碰面

- `gateway/` 与 `plugins/comfy_split/` 全部 `.py` 的业务逻辑、import 行、def 体（除 §6.1 五枚的守卫/注释行）。
- `docs/`（含 `STRUCTURE.md`）、`MANIFEST.md`、`bootstrap.py`、`start-proxy.bat`、`.archive/`、`audits/`。
- `split_gateway.py` 业务 def 搬运（G-9 已收口）、G-12 STRUCTURE 扩充、G-13 散件清理、任何业务逻辑变更。

### 6.3 施工顺序

1. 新增两枚 `__init__.py`（零 import）。
2. 四枚补守卫 + `plugin_bootstrap.py:183` 注释补记（`collector_proxy.py` 基于工作树现态，O-5 隔离在途改动）。
3. `tests/selftest_comfy_split_parity.py`：`__init__.py` 入 `PINNED` `M-E`（现算钉值）+ `STAGE` 计数注释 + 在场/零 import 断言。
4. 跑 §5.1 全部九册守卫册全量复跑，逐册报数。
5. 回流件落 `.collab/returns/engineer/`，**不提交**，回报主理人（入链时与 `collector_proxy.py` 在途改动隔离裁定）。

### 6.4 QA 验收要点

1. `git diff` 写域闭集逐文件核对：零业务逻辑行、零 import 行变更（除 §6.1 守卫/注释）。
2. 两枚 `__init__.py` 零 import 语句（AST 直证）；`python -c "import gateway; import plugins.comfy_split"` 在仓根下零副作用（不拉 aiohttp/服务面）。
3. §5.1 九册全量独立复跑全绿；parity P0 恰 **22 枚**（含 `__init__.py` `M-E`）、`split_gateway.py` 钉 `46ef4c7a…` 零滚更、`p0_dir_closure` / `p1_blob_pins` / `p2_import_closure` / `p3_behaviour_baseline` 四函数体零触（`git diff` 仅 `PINNED` 增条目 + 注释 + 断言）。
4. `grep -rn 'from \.' gateway/ plugins/comfy_split/` 零命中（本票零相对 import 转换，§四终裁）。
5. `grep -rn 'sys.path.insert' gateway/ plugins/comfy_split/` 注入点计数不减：基线 **14 行 / 11 文件**（`gateway/` 11 行 + `plugins/comfy_split/` 3 行）。**注入点位置与注入内容不变；行号按插入点上方增行数顺延，验收时以（文件，注入点语句特征）定位而非裸行号；已注守卫的 9 行 / 7 文件行号零变。** 补守卫 4 文件逐个核对（注入点特征与顺延量见 §三）：`collector_proxy.py` :79 `sys.path.insert(0, _SCRIPT_DIR)` 与 :80 `sys.path.insert(0, os.path.join(_PKG_ROOT, "monitor"))`——注入点上方增行 2，后续行号顺延 +2；`keys_pull.py` :57 `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`——注入点上方增行 1，后续行号顺延 +1；`ledger_watchdog.py` :98 `sys.path.insert(0, HERE)`——注入点上方增行 1，后续行号顺延 +1；`switch_proxy.py` :46 `sys.path.insert(0, HERE)`——注入点上方增行 1，后续行号顺延 +1。判据为注入点集合不变（14 行逐一对应、无增无删）且无守卫 5 行仅被 `if X not in sys.path` 包装、注入表达式零变；裸行号漂移按顺延量验收，不得以行号不变为判据。

---

## 七、本票不含（出界声明）

- G-12 `docs/STRUCTURE.md` 扩充（包边界权威面，G-10 完成后另票）。
- `gateway/` 侧相对 import 转换（§四.2 前提未达：装载入口统一另票）。
- `split_gateway.py` 业务 def 搬运（G-9 已收口）。
- G-13 散件清理（`admin/`、`spike_ws_bridge.py` 等）。
- `monitor/`、`reporting/`、`bootstrap.py` 的 import 归一（非本票写域）。

## 九、订正记录（2026-12-31，闭合 QA 盲审 `G10-DESIGN-QA: FAIL-带必改`，审计件 `.collab/audits/QA-G-10-IMPORT-DESIGN-20261231.md`）

- **必改 1（P0 accommodation 硬伤）— 已闭合**：§二/§5.2/§6.1/§6.4-3 订正为 accommodation 选 **(b)**——`plugins/comfy_split/__init__.py` 入 `PINNED` 应到集（blade `M-E`，钉值 `git hash-object` 现算，`or` 语义），P0 计数 **21 → 22 枚**；§5.3-6 例外边界写死（仅增条目 + 注释 + 断言，四判据函数体零触）；§6.1 唯一落点改为 `tests/selftest_comfy_split_parity.py`。原「P0 恰 21 枚不扩 / 零滚更」表述全部替换。
- **必改 2（注入点计数）— 已闭合**：§〇.3 补计数口径注（**14 行 / 11 文件＝`gateway/` 11 行 + `plugins/comfy_split/` 3 行**，表行合并与逐点计数区分）；§三重写为「无守卫 5 行 / 4 文件补守卫 / 有守卫 9 行 / 7 文件保留不动」逐点枚举；§6.4-5 基线改为 14 行 / 11 文件、判据改为「注入点集合不变 + 行号按插入点上方增行数顺延」。
- **必改 3（目录/tests 计数漂移）— 已闭合**：§〇.2 改「16 个 `.py`」；§4.1 改「16 枚 `.py`（含 `split_gateway.py` 本体）/ 15 枚兄弟叶」；§〇.4-3 改「49 册、66 处（含 parity 册 3 处字符串字面注入样本）」并列 17 册顶层扁平夹具清单。
- **必改 4（行号错位）— 已闭合**：§〇.2 `registry_status.py` :22 → **:20**；`weights.py` :13 → **:17**；`split_gateway.py` 补 **:101 `import registry_face`** 并逐行列 :101-104 四行别名 import 全量现读（`grep` 复核无同类漏列）。
- **O-1（守卫册缺口）— 已处理**：§5.1 补 `tests/selftest_consume_legs.py`（C7 白名单钉 :806-808，包前缀装载链直接守卫）与 `tests/selftest_registry_consume.py`（顶层夹具回归），九册。
- **O-2（`:105` 注释漂移）— 已登记**：§6.1 写死 `plugin_bootstrap.py:183` 注释为唯一改动行，`:105` 注释 `:175/:185` 漂移登记为装载入口统一票观察项，本票不顺手订正。
- **O-3（在场断言矛盾）— 已订正**：§二 改为「现无在场断言（两册 `__init__` 零命中），施工票新增」，§6.1 唯一落点 parity 册。
- **O-4（钉值双态语义）— 已订正**：§5.2 写死 `p1_blob_pins()` `or` 语义（`h_raw == pin or h_norm == pin`），禁止误作「双态均须相等」。
- **O-5（工作树在途改动）— 已注明**：§〇 首段基线注记 + §三 + §6.3：`collector_proxy.py` 未提交 +45 行在途改动（diff 锚 :2229，:79-80 未漂移），G-10 施工基于工作树现态、禁止回退/覆盖，入链隔离待主理人裁定。
- 订正纪律执行：仅原地订正设计件本体，零代码改动、零服务重启、零提交；全部行号/计数以现读复核为准。

## 九之二、订正记录（2026-12-31，闭合 QA 复审 `G10-DESIGN-REVERIFY: FAIL-带必改`，审计件 `.collab/audits/QA-G-10-IMPORT-DESIGN-REVERIFY-20261231.md`，必改 2 条，均为上一轮必改 2 残留）

- **必改 1（§6.4-5 行号判据自相矛盾）— 已闭合**：改前 §6.4-5 判据为「注入点计数不减、行号不变」（以裸行号判据验收，补守卫只加包装行），与 §三 补守卫块形（`if` 包装行独立成行 + 插入语句缩进，净增 1 行/处）矛盾，施工后 `grep` 逐点行号必然下移、判据恒红。改后：§6.4-5 判据改为「注入点位置与注入内容不变；行号按插入点上方增行数顺延，验收时以（文件，注入点语句特征）定位而非裸行号；已注守卫的 9 行 / 7 文件行号零变」，并逐个列出 4 个补守卫文件及其注入点特征（文件＋原行号＋语句特征）与行号顺延量：`collector_proxy.py` :79 `sys.path.insert(0, _SCRIPT_DIR)`、:80 `sys.path.insert(0, os.path.join(_PKG_ROOT, "monitor"))`——注入点上方增行 2，后续行号顺延 +2；`keys_pull.py` :57 `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`——注入点上方增行 1，后续行号顺延 +1；`ledger_watchdog.py` :98 `sys.path.insert(0, HERE)`——注入点上方增行 1，后续行号顺延 +1；`switch_proxy.py` :46 `sys.path.insert(0, HERE)`——注入点上方增行 1，后续行号顺延 +1；§三补守卫条同步载明同表顺延量与 §〇.1 `collector_proxy.py` 后续锚点顺延 +2 属预期。设计结论、parity 钉值、注入点清单本身未动。
- **必改 2（§三计数口径不自洽）— 已闭合**：改前 §三为以单一「处」计数写无守卫补守卫 / 有守卫保留不动（前者数字对应文件数、后者数字无对应枚举，同一计数单位不成立）；改后全文统一为行/文件双口径——无守卫 **5 行 / 4 文件**、有守卫 **9 行 / 7 文件**、合计 **14 行 / 11 文件**（`gateway/` 11 行 + `plugins/comfy_split/` 3 行），与逐点枚举表逐项对得上。同步改动：§〇.3 计数口径注、§三补守卫/保留不动两条、§三引言、§6.4-5 基线、§八差异登记、上一节「九、订正记录」必改 2 条（改前旧计数与行号不变判据全部替换为现行行/文件双口径与顺延口径）。全文凡以「处」计数的注入点表述已同步改行/文件双口径（其余「处」字为 import 枚数、tests 册数等非注入点计数，不在本次口径内）。
- 订正纪律执行：仅原地订正设计件本体，零代码改动、零服务重启、零提交；`gateway/collector_proxy.py` 在途改动与 `tests/` 工作树改动未触碰；注入点行号/语句特征以现读 HEAD `0106b0f` 复核为准。

## 八、与盘点口径差异登记

| 盘点 G-10 原始口径 | 现读事实 | 处置 |
|---|---|---|
| 补 `gateway/plugins/comfy_split/__init__.py` | `gateway/plugins/` 已于 G-1 提升至仓根 `plugins/comfy_split/`，目录不存在 | 路径滚更至 `plugins/comfy_split/__init__.py` |
| 扁平 import 改包内相对 import | 双重装载实测：直跑/顶层夹具面 `__package__` 为空，相对 import 全部失效（§四.1/§四.2） | 裁定为「部分可归一」：本票零相对 import 转换，`gateway/` 侧降为有条件可转 |
| 收敛 `sys.path.insert` 装载形制 | 14 行 / 11 文件注入点（`gateway/` 11 行 + `plugins/comfy_split/` 3 行）各对应独立装载链，无单一入口可下沉 | 收敛为守卫统一 + 注释补记，零删除 |
| 补 `__init__.py` 后 P0 目录闭集 | `p0_dir_closure()` 精确相等（22 ≠ 21 判红） | accommodation 选 (b)：`__init__.py` 入 PINNED `M-E`，P0 21 → 22 枚 |

# QA 终验结论：G-10 import 归一设计订正版（第三轮终验）

G10-DESIGN-REVERIFY3: PASS

- 待终验件：`.collab/architect/G-10-import-normalize-design-20261231.md`（全文 259 行，现读核对）
- 对照件：`.collab/audits/QA-G-10-IMPORT-DESIGN-REVERIFY2-20261231.md`（`G10-DESIGN-REVERIFY2: FAIL-带必改`，唯一必改：文末订正记录残留旧计数「无守卫 4 处 / 有守卫 10 处」与旧判据「计数不减且逐点行号不变」）
- 基线：HEAD `69a7b49`（`git rev-parse --short HEAD` 现读）；终验全程只读，未改设计件/代码，未重启服务，未提交。

## 一、零残留核查（派单 a）

设计件全文 grep 读数（`grep -n` 现读）：

| 检索式 | 读数 |
|---|---|
| `4 处` | 零命中（rc=1） |
| `10 处` | 零命中（rc=1） |
| `逐点行号不变` | 零命中（rc=1） |
| `[0-9]+ 处` 宽口径复核 | 仅 3 处命中，均为非注入点计数：:90 tests 夹具「66 处 `sys.path.insert`（tests/*.py）」；:148 `ledger_watchdog.py`「6 处函数体内惰性 import」；:237 订正记录转述该 tests 计数——与注入点旧口径无关 |

:248/:249 仍以「改前」转述旧口径，但**未出现旧数字字面**：:248 转述改前判据为「注入点计数不减、行号不变」（裸行号判据表述，非「逐点行号不变」字面）；:249 转述改前形制为「以单一『处』计数写无守卫补守卫 / 有守卫保留不动（前者数字对应文件数、后者数字无对应枚举，同一计数单位不成立）」，未带 `4 处`/`10 处` 数字。两条均明确标注「改前」并对接「改后」现行口径（:248 改后顺延口径 + 4 文件特征/顺延量；:249 改后 5 行 / 4 文件、9 行 / 7 文件、合计 14 行 / 11 文件）。读者按「改前 / 改后」框架阅读，不会把转述误读为现行口径。判据满足。

## 二、现行口径自洽（派单 b）

- **§〇.3:62-64**：逐点计数 **14 行＝`gateway/` 11 行 + `plugins/comfy_split/` 3 行**；计数口径注统一行/文件双口径：无守卫 **5 行 / 4 文件**、有守卫 **9 行 / 7 文件**；17 行表与逐点计数区分已注。
- **§三:122**：补守卫无守卫 **5 行 / 4 文件**，逐行列 5 个注入点特征（`collector_proxy.py:79` `_SCRIPT_DIR`、`:80` `os.path.join(_PKG_ROOT, "monitor")`、`keys_pull.py:57`、`ledger_watchdog.py:98`、`switch_proxy.py:46`）。**顺延句已勘正**：以（文件，注入点语句特征）定位、行号按插入点上方增行数顺延；`collector_proxy.py` 两处各净增 1 行、后续顺延 +2；`keys_pull.py` / `ledger_watchdog.py` / `switch_proxy.py` 各净增 1 行、后续顺延 +1。上一轮观察项（原 §三:122 拗口表述）已无残留。
- **§三:123**：保留不动有守卫 **9 行 / 7 文件**，逐行列 9 个注入点（`env_profile.py:35`、`plugin_bootstrap.py:102/:105/:183`、`plugin_registry.py:62`、`observability_container.py:41`、`condcache_purge_tool.py:43`、`offline_derive.py:59`、`split_gateway.py:5428`）；**有守卫 9 行文件行号零变**。
- **§6.4-5:221**：基线 **14 行 / 11 文件**；判据为顺延口径（注入点位置与注入内容不变、行号按插入点上方增行数顺延、以（文件，注入点语句特征）定位而非裸行号；已注守卫 9 行 / 7 文件行号零变）；4 个补守卫文件逐个列注入点特征与顺延量（+2 / +1 / +1 / +1），判据明文「不得以行号不变为判据」。与 §三:122 逐句一致。
- **逐点枚举合计 14 行**：5（无守卫）+ 9（有守卫）＝ 14 行；文件口径 4 + 7 = 11 文件；§〇.3 逐点表 14 行逐一对应（`gateway/` 11 行 + `plugins/comfy_split/` 3 行）。

## 三、设计结论未被本轮改动（派单 c）

- 结论先行（:7）：**部分可归一**；`gateway/__init__.py` + `plugins/comfy_split/__init__.py` 两枚零 import 包标记（:98-99、:110-111）。
- `sys.path.insert` 14 行守卫统一、零删除（:104、§三、§6.4-5）。
- `plugins/comfy_split/` 相对 import **零转换**（:103、§四.1）；`gateway/` 侧降为有条件可转、本票不执行（:154）。
- parity P0 计数 **21 → 22 枚**（§二:113、§5.2:179、§6.4-3:219）；`split_gateway.py` 钉 `46ef4c7a75cf88b15d5647375f0445404d28c11f` **零滚更**（§5.2:176、§6.4-3:219）。

全部在场，与复验 2 闭合结论一致。

## 四、注入点锚点抽样现读（HEAD 69a7b49）

`grep -rn "sys.path.insert" gateway/ --include="*.py"` 11 行、`plugins/comfy_split/` 3 行，逐行与 §〇.3 逐点枚举吻合，抽样证据：

- `gateway/collector_proxy.py:79` `sys.path.insert(0, _SCRIPT_DIR)`、`:80` `sys.path.insert(0, os.path.join(_PKG_ROOT, "monitor"))` —— 无守卫 2 行（§三:122）。
- `gateway/keys_pull.py:57` `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`、`:98`（`ledger_watchdog.py:98` `HERE`）、`switch_proxy.py:46` `HERE` —— 无守卫 3 行。
- `gateway/plugin_bootstrap.py:102` `HERE`、`:105` `_REPO_ROOT`、`:183` `pkg_dir`；`plugins/comfy_split/split_gateway.py:5428` `_GATEWAY_DIR` —— 有守卫行。
- `grep -rn 'from \.' gateway/ plugins/comfy_split/` 零命中（相对 import 零在岗，与 §〇/§四 判定一致）。

## 五、结论

- 上一轮唯一必改（订正记录旧计数/旧判据残留）已闭合：:236 同步为现行口径，:248/:249 改前转述无旧数字字面、框架清晰不构成矛盾；全文 grep 三式零残留。
- 现行口径全文自洽：5 行 / 4 文件 + 9 行 / 7 文件 = 14 行 / 11 文件；§三:122 顺延句与 §6.4-5 一致；已注守卫 9 行行号零变表述保留。
- 设计结论未被本轮改动；抽样锚点与逐点枚举逐一吻合。

**G10-DESIGN-REVERIFY3: PASS** —— 设计件订正闭合，可开施工票。

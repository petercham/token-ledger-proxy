# QA 复审结论：G-10 import 归一设计订正版

G10-DESIGN-REVERIFY: FAIL-带必改

- 待审件：`.collab/architect/G-10-import-normalize-design-20261231.md`（32,407 字节，原地订正，文末「九、订正记录」）
- 对照件：`.collab/audits/QA-G-10-IMPORT-DESIGN-20261231.md`（`G10-DESIGN-QA: FAIL-带必改`，4 必改 + 5 观察）
- 基线：HEAD `0106b0f`；复审全程只读，未改设计件/代码，未重启服务，未提交；工作树 `gateway/collector_proxy.py` 在途改动未触碰。

## 一、逐条闭合核实（现读设计件原文，非仅订正记录）

| 项 | 判定 | 证据（设计件正文行号 / 现读复核） |
|---|---|---|
| 必改 1（P0 accommodation） | 闭合 | §二:113 选 (b) 入 PINNED blade `M-E`、21→22、`git hash-object` 现算；§5.3-6:188 例外边界写死（增条目+注释+断言、四判据函数体零触）；§6.1:199 唯一落点 `selftest_comfy_split_parity.py`；§6.4-3:219 P0 恰 22 枚。现读复核：`p0_dir_closure()`（parity:1106-1112）确为 `present == exp` 精确相等；PINNED AST 实算 21 条；`split_gateway.py` 钉 `46ef4c7a…` 与 `git hash-object` 现算同值；`git_blob_sha1`（:1086-1087）算法与 `git hash-object` 同形（`sha1("blob N\0"+raw)`），未跟踪新文件可现算；`M-E` 为现行 blade、STAGE=4 已覆盖。 |
| 必改 3（计数） | 闭合 | §〇.2:39「16 个 `.py`」、§4.1:132「16 枚（含本体）/15 枚兄弟叶」、§〇.4-3:90「49 册、66 处（含 parity 册 3 处字符串字面样本）」+ 17 册清单。现读复核：`ls plugins/comfy_split/*.py`=16；`ls tests/selftest_*.py`=49；`grep sys.path.insert tests/*.py`=66。 |
| 必改 4（行号） | 闭合 | §〇.2:51 `registry_status.py:20`、:58 `weights.py:17`、:54 `split_gateway.py:101-104` 四行别名 import 逐行列全。现读复核：:20 `import registry_face`、:17 `import os`、:101-104 四行逐行一致。 |
| O-1 | 闭合 | §5.1:167 补 `selftest_consume_legs.py`（C7 :806-808）、:169 补 `selftest_registry_consume.py`，九册。现读复核：C7 白名单静态钉在 `selftest_consume_legs.py:806-812`。 |
| O-2 | 闭合 | §6.1:198 写死 `plugin_bootstrap.py:183` 注释为唯一改动行、:105 漂移登记装载入口统一票观察项。现读复核：:105 注释引 `:175/:185`，实际装载 :178/:184，漂移属实。 |
| O-3 | 闭合 | §二:114「在场断言现无在岗」，§6.1 唯一落点 parity 册。现读复核：两册 `grep -n "__init__"` 零命中。 |
| O-4 | 闭合 | §5.2:178 写死 `p1_blob_pins()` `or` 语义。现读复核：parity:1127 `h_raw == pin or h_norm == pin`。 |
| O-5 | 闭合 | §〇:15 基线注记、§三:122、§6.3:213 均载在途 +45 行、锚 :2229、:79-80 未漂移、禁止回退/覆盖、入链隔离待裁定。现读复核：`git diff` 三 hunk 首锚 `@@ -2229`、+45 行；`grep` 确认 :79-80 未漂移。 |
| 范围未扩大 | 闭合 | §四.2:154 终裁零相对 import 转换、§6.2 禁止触碰面未削弱、§6.1 五枚守卫/注释写域闭集不变。 |

## 二、必改（2 条，均为必改 2 残留）

### 必改 1：§6.4-5 判据「逐点行号不变」与补守卫方法自相矛盾，施工必红

- 设计件 §6.4-5:221 写死：「注入点计数不减：基线 14 处……，**逐点行号不变（补守卫只加 `if not in sys.path` 包装行）**」。
- 同件 §三:122 补守卫方法为改为 `if X not in sys.path:` 形（块形，包装行独立成行、插入语句缩进），即每补一处守卫必新增一行，插入语句行号下移 1；`collector_proxy.py:79-80` 两处连续插入补守卫下移 2，且 §〇.1:21 该文件后续锚点（:85/:96/:110…）同步漂移。
- 矛盾：按 §三 方法施工后，`grep -rn 'sys.path.insert'` 的逐点行号必然改变，§6.4-5 判据恒红，施工席按 §5.3-1 停手。文末订正记录:236 称判据已改为「计数不减且逐点行号不变」，记录与正文一致但判据本身不可执行。
- 应订正为何：判据改「注入点集合不变（14 个插入点逐一对应、无增无删）且无守卫 4 文件的插入语句仅被 `if X not in sys.path` 包装」类口径，删除「逐点行号不变」；§〇.1 `collector_proxy.py` 后续锚点注记行号漂移为预期（或在 §三 补一句包装后行号下移属正常）。

### 必改 2：§三「无守卫 4 处 / 有守卫 10 处」计数口径与逐点枚举不自洽

- §三:122 称「无守卫 4 处」列 `collector_proxy.py:79-80`、`keys_pull.py:57`、`ledger_watchdog.py:98`、`switch_proxy.py:46`——按插入行计为 **5 行**（:79 与 :80 各一处），按文件计为 4 文件。
- §三:123 称「有守卫 10 处」枚举 `env_profile.py:35`、`plugin_bootstrap.py:102/:105/:183`、`plugin_registry.py:62`、`observability_container.py:41`、`condcache_purge_tool.py:43`、`offline_derive.py:59`、`split_gateway.py:5428`——逐点枚举仅 **9 行**（7 文件），无第 10 处对应枚举。
- 现读复核：`grep -rn "sys.path.insert" gateway/ plugins/` 共 14 行，无守卫 5 行 / 有守卫 9 行（与 §〇.3:62 的 14 处总量一致）。§三 枚举本身完整无漏，但 4/10 标签在同一计数单位下不成立（4 对应文件数、10 对应无枚举的数）。
- 应订正为何：统一计数单位——要么按插入行写「无守卫 5 行（4 文件）补守卫 / 有守卫 9 行保留不动」，要么按文件写「无守卫 4 文件 / 有守卫 7 文件」；订正记录:236 同步改。

## 三、结论

- 上一轮 4 必改中必改 1/3/4 与 5 观察项已在设计件正文逐条闭合，抽样现读锚点（parity P0/P1 机制、PINNED 21 条、`split_gateway.py:101-104`、:20/:17 行号、注入点 14 处、16 枚/49 册/66 处）全部吻合；订正未扩大范围。
- 必改 2 的计数订正虽已落 §〇.3 与 §6.4-5 基线（14 处），但 §6.4-5 行号判据与 §三 计数标签残留两处自相矛盾，施工席按现判据验收必红。故判 FAIL-带必改（2 条），闭合后可判 PASS。

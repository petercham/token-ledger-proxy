# QA 盲审结论：G-10 import 归一设计件

G10-DESIGN-QA: FAIL-带必改

- 待审件：`.collab/architect/G-10-import-normalize-design-20261231.md`（24,207 字节，设计席 `g10-import-design-arch` 落盘）
- 基线：HEAD `0106b0f`（`git log -1` 现读确认；审计全程只读，未改任何代码/设计件本体，未提交）
- 审法：盲审——设计席结论不采信，全部行号/计数/形制以本席现读（Read/grep/AST/`git hash-object`/`python -c` 只读实测）为准；设计件行号与现读不符处以现读为准登记。

## 一、总判

设计件核心技术判定（双重装载→`plugins/comfy_split/` 零相对 import 转换、`gateway/` 侧降为有条件可转、守卫补丁零删除、parity 钉零滚更）经独立现读与实测**成立**；但 §二/§5.2/§6.1 的 `__init__.py` 补件与 P0 口径存在一处**可施工性硬伤**（补件即触发 parity P0 判红、且设计未给出不改判定结构的 accommodation 机制），另有三处计数/行号事实错误与 §5.1 守卫册覆盖缺口。硬伤未闭合前施工席按 §6.3 施工必在步骤 4 撞红并按 §5.3-1 停手。故判 FAIL-带必改（必改 4 条，详 §三）。

## 二、独立核实成立项（证据摘要）

1. **双重装载判定成立（盲审要点 1）**
   - 包前缀装载：`gateway/plugin_bootstrap.py:178` `import plugins.comfy_split.plugin_declaration`、`:184` `import plugins.comfy_split.split_gateway`，`:182-183` 先 `if pkg_dir not in sys.path: sys.path.insert(0, pkg_dir)`；`:217` `import plugins.llm_probe`。设计件 §〇.1/:178/:183/:184、§〇.4-1 现读一致。
   - 非包上下文：`plugins/comfy_split/split_gateway.py:8917` `if __name__ == "__main__": main()`（文件 8917 行）；`start-proxy.bat:19` `"%PY%" gateway\collector_proxy.py --config ...` 脚本直跑。
   - tests 顶层扁平 import 实测命中 **17 册**（`grep -rn "^import split_gateway" tests/`：bridgecid_gateface:78、condcache_lookup_poison:50、extenum_passthru:86、facade_route_arm:65、hfree_vurl:72、p5gate_samecard:119、preview_bridge:87、pre_submit_calibration:74、registry_consume:196、registry_hash_content_sync:172、registry_sync:127、resident_admission:86、switchctrl:90、taskerr:109、termdom_rename:147、viewstat_passthru:58、wsequiv_passthru:112），均为 `sys.path.insert(0, PKG)` 后顶层 `import split_gateway as cg`。设计件 §〇.4-3「40 册」表述不准（见必改 3），但「顶层扁平装载面并存」事实成立。
   - `__package__` 双路径实测（`python -c` 只读子进程，仓根 cwd）：`shape_gate`/`weights`/`env` 三枚扁平路径 `__package__=''`、`__name__='shape_gate'` 等；包前缀路径 `__package__='plugins.comfy_split'`、`__name__='plugins.comfy_split.shape_gate'` 等。`registry_status` 扁平路径在本机解释器因缺 `yaml`（经 `registry_face.py:41`）先行失败，未能读到 `__package__`，但 `registry_status.py:20`（现读行号，设计件 :22 错位 2 行）为扁平 `import registry_face`，与三枚纯净叶同形制。
   - 相对 import 失败语义实测：`__package__=''` 命名空间下 `exec('from . import nonexistent_leaf')` → `ImportError: attempted relative import with no known parent package`，与设计件 §4.1 断言逐字一致。
2. **注入点普查成立（盲审要点 2，计数除外）**
   - 全仓 `sys.path.insert` 生产面现读：`gateway/` 11 处 + `plugins/comfy_split/` 3 处 = **14 处**（设计件称 13，见必改 2）；逐处行号与守卫形制复核：无守卫 4 处（`collector_proxy.py:79-80`、`keys_pull.py:57`、`ledger_watchdog.py:98`、`switch_proxy.py:46`）与设计件 §〇.3、§三、§6.1 一致；有守卫 10 处（`env_profile.py:34-35`、`plugin_bootstrap.py:101-102/:104-105/:182-183`、`plugin_registry.py:61-62`、`observability_container.py:40-41`、`condcache_purge_tool.py:42-43`、`offline_derive.py:58-59`、`split_gateway.py:5427-5428`）一致；`monitor/monitor_ext.py:57-58`（`if str(_GATEWAY_DIR) not in sys.path`）与设计件 §〇.3 一致；`reporting/daily_report.py:22`、`reporting/html_report.py:25` 无守卫、`bootstrap.py:26-27` 无守卫、legacy/eval 出界——与设计件一致。
   - 「补守卫、零删除」无漏注入点、无可删误判：14 处各对应独立装载链（§〇.4 链路逐点对应成立）；`collector_proxy.py:79-80` 还服务 `monitor_ext`（`:82` try import），删除/收敛会断 monitor 腿，设计件 §4.2 判定成立。
3. **目录/`__init__.py` 缺位与包结构成立（盲审要点 3）**
   - `gateway/__init__.py`、`plugins/comfy_split/__init__.py` 现读缺位；`gateway/plugins/` 不存在；`plugins/__init__.py` 在岗 15 行（零 import，包域声明）；`gateway/` 恰 17 枚 `.py`、`plugins/comfy_split/` 恰 16 枚 `.py`（设计件 §〇.2 称 17 枚，见必改 3）；`plugins/` 下仅 `__init__.py`、`llm_probe.py`、`comfy_split/`（+`__pycache__`），`plugins/__init__.py` 不动判定成立。
   - 补零 import 声明件不改现行解析行为：命名空间包→常规包转换下，包前缀路径实测 `plugins.comfy_split.shape_gate/weights/env` 均可解析；`collector_proxy.py` 直跑为脚本文件执行（解释器规则 `__name__=='__main__'`、`__package__==''`），与 `gateway/__init__.py` 在否无关。设计件 §二/§四.2「生效前提＝`collector_proxy.py` 走包上下文、本票不执行相对 import 转换」成立。
4. **parity 口径成立（盲审要点 4，P0 accommodation 除外）**
   - `tests/selftest_comfy_split_parity.py:960` 钉 `split_gateway.py` = `46ef4c7a75cf88b15d5647375f0445404d28c11f`（现读）；`git hash-object plugins/comfy_split/split_gateway.py` 现算同值，零滚更结论成立（本票不改 `split_gateway.py`）。
   - PINNED 实算 **21 条**（AST `literal_eval`），含 `split_gateway.py`、`registry_status.py`、`shape_gate.py`、`weights.py` 等；`STAGE=4` 注释「P0 恰 21 枚」一致。四枚补守卫文件（`collector_proxy.py`/`keys_pull.py`/`ledger_watchdog.py`/`switch_proxy.py`）均不在 PINNED（PINNED 只收 `plugins/comfy_split/` 21 枚），钉值面零影响成立。
   - 相对 import 全仓零在岗：`grep -rn "^from \." gateway/ plugins/ tests/` 零命中；包前缀 import 仅 `plugin_bootstrap.py:178/:184/:217`（+ `tests/selftest_llm_probe.py:48`）——与设计件 §〇.1 末行一致。
5. **§四.2 `gateway/` 逐文件判定抽查成立**
   - `env_profile.py:35/:37`、`observability_container.py:41/:43`、`plugin_registry.py:62/:63`、`keys_pull.py:57/:59` 顶层唯一包内 import + 守卫插入，AST 核实；`collector_proxy.py:79-80/:85/:96/:110/:117/:123/:132/:318`、`ledger_watchdog.py:98/:202/:336/:418/:682/:1355`、`switch_proxy.py:46/:182/:408`、`keybook_tool.py:37/:55/:319`、`plugin_bootstrap.py:101-109/:178/:184/:217` 行号逐条现读一致；其余 8 枚 AST 顶层 import 根 ⊆ stdlib ∪ `{__future__}`（`env_probe`/`gate_registry`/`hook_registry`/`keyauth`/`paths`/`safeload_probe`/`stdio_tee`/`watchdog-launcher`），零包内 import 成立。`plugins/comfy_split/` 16 枚顶层扁平兄弟叶 import 根 AST 复算与 §〇.2 表一致（`split_gateway.py` 扁平 12 枚含 `keyauth` 兜底腿）。
6. **施工顺序/出界条件大体写死**：§6.1 写域闭集（新增两 `__init__.py` + 五枚守卫/注释 + 一册在场断言）、§6.2 禁止触碰面（业务逻辑/import 行/def 体、`docs/`、`MANIFEST.md`、`bootstrap.py`、`start-proxy.bat`、`.archive/`）、§5.3 七条出界条件（含「相对 import 未先确认全部装载入口走包上下文→停手」「注入点删除→停手」「`split_gateway.py` 业务 def/import 行触碰→停手」）均可执行；回滚口径（`git revert` 单提交 / 删 `__init__.py` + 撤守卫）成立。

## 三、必改（4 条；设计件哪一节、问题、应订正为何、现读证据）

### 必改 1（硬伤）：`plugins/comfy_split/__init__.py` 补件与 parity P0 目录闭集冲突，设计未给出 accommodation 机制（§二、§5.2、§6.1、§6.4-3）

- 问题：设计件 §二/§5.2/§6.4-3 断言「`__init__.py` 不入 P0 应到集，P0 恰 21 枚零变」，但 P0 判定机制现读为**目录文件集精确相等**：`tests/selftest_comfy_split_parity.py:1106-1112` `p0_dir_closure()` 取 `os.listdir(PKG)` 中所有非点文件 `present`，与 `expected_now()`（PINNED 21 条键集）做 `present == exp` 精确比对。补 `plugins/comfy_split/__init__.py` 后 `present` 恒为 22 枚，P0 立即判红（`extra=['__init__.py']`），与「P0 恰 21 枚零变」直接矛盾。
- 证据：现读 `p0_dir_closure()` 上述行号；PINNED AST 实算 21 条；`ls plugins/comfy_split/*.py` 现读 16 枚（目录内另有 `gateway_keys.example.json` 等 5 枚非 `.py`，合计 21，与 PINNED 对齐——目录闭集是全文件集，不是 `.py` 集）。
- 应订正为何：三选一并写死其一——(a) parity 册 `p0_dir_closure()` 增加 `__init__.py` 显式豁免（判定结构改动，须按 §5.3-6 评估「仅允许新增在场断言」的边界，豁免≠改判据但须主理人裁定）；(b) 施工票将 `__init__.py` 纳入 PINNED 应到集（P0 21→22，`STAGE` 注释随登 `rev-IMPORT-NORMALIZE-G10` 链条，钉值以 `git hash-object` 现算）；(c) `__init__.py` 落位改 `plugins/comfy_split/__init__.py` 之外的包标记形制（不推荐，脱离 Python 包语义）。同时 §6.1「`tests/selftest_comfy_split_parity.py` 或 `tests/selftest_plugin_registry.py` 二选一」须改为**唯一落点**并与所选 accommodation 一致——若选 (a)/(b) 只能落 parity 册，`selftest_plugin_registry.py` 不读 `plugins/comfy_split/` 目录闭集，无法承载豁免/入册。`gateway/__init__.py` 不在 P0 射程（P0 只扫 `plugins/comfy_split/`），该枚可按 §6.4-2 AST 零 import 断言单独验。
- 影响：不订正则 §6.3 步骤 4 守卫册必红、按 §5.3-1 停手，施工不可落地。

### 必改 2：`sys.path.insert` 注入点计数错（§〇.3、§6.4-5）

- 问题：§6.4-5 基线称「13 处含 `plugin_bootstrap` 3 处」；现读 `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py"` 共 **14 处**（`gateway/` 11 + `plugins/comfy_split/` 3）。§〇.3 表本身 17 行（逐点行号与守卫形制与现读一致，其中 `bootstrap.py:26-27`、`reporting/` 两枚、`legacy/`+`eval/` 各合并为一行），错误仅在 §6.4-5 的「13 处」口径——该口径应为 **14 处**（`gateway/`+`plugins/comfy_split/` 生产面）。
- 证据：现读 grep 14 行清单（`collector_proxy.py:79/:80`、`env_profile.py:35`、`keys_pull.py:57`、`ledger_watchdog.py:98`、`observability_container.py:41`、`plugin_bootstrap.py:102/:105/:183`、`plugin_registry.py:62`、`switch_proxy.py:46`、`condcache_purge_tool.py:43`、`offline_derive.py:59`、`split_gateway.py:5428`）。
- 应订正为何：§6.4-5 基线改为「14 处（`gateway/` 11 + `plugins/comfy_split/` 3）」，判据改为「计数不减且逐点行号不变」；§〇.3 补注计数口径（表行合并与逐点计数区分），避免施工席按 13 计数误判。

### 必改 3：目录计数与 tests 册数事实错（§〇.2、§〇.4-3、§4.1）

- 问题：(i) §〇.2 称 `plugins/comfy_split/`「17 个 `.py`」——现读 `ls plugins/comfy_split/*.py | wc -l` = **16**；(ii) §4.1/§〇.2/§〇.4 称「全部 16 枚兄弟叶」——除 `split_gateway.py` 外兄弟叶为 **15 枚**（16 枚总数含 `split_gateway.py` 本体）；(iii) §〇.4-3 称「40 册、65 处 `sys.path.insert`」——现读 `ls tests/selftest_*.py | wc -l` = **49**，`grep -rn "sys.path.insert" tests/*.py` = **66** 处（计数口径未声明；`tests/selftest_comfy_split_parity.py` 含 3 处字符串字面注入样本 `:1285/:1317/:1378` 混入 grep 计数）。
- 证据：现读 `ls`/`grep` 计数如上；`import split_gateway` 顶层命中 17 册（§二-1 清单）。
- 应订正为何：§〇.2 改「16 个 `.py`」；§4.1/§〇.2「16 枚兄弟叶」统一改「16 枚文件（含 `split_gateway.py` 本体）/ 15 枚兄弟叶」；§〇.4-3 改「49 册、66 处（含 parity 册 3 处字符串字面样本）」并声明计数口径。计数错误不影响判定方向，但 §〇 现读行号表的权威性须订正，否则施工席对账时误判漏项。

### 必改 4：`registry_status.py` 行号错位 + `split_gateway.py` import 行号表一处错位（§〇.2）

- 问题：§〇.2 称 `registry_status.py:22 import registry_face`——现读该行为空行，`import registry_face as _registry_face` 在 **:20**；称 `weights.py:13 import os`——现读 :13 为 docstring 行，`import os` 在 **:17**；称 `split_gateway.py:102-104 import registry_status / shape_gate / weights`——现读 :102 `registry_status`、:103 `shape_gate`、:104 `weights` 一致，但 :101 亦有 `import registry_face` 未在表内点名（表 :87-88/:95/:102-104 漏 :101）。另 §〇.1 `plugin_bootstrap.py` 表称 `:178`、`:183`、`:184`、`:217` 一致，但行号表注 `:105` 注释引 `:175/:185`——现读 `:105` 注释引 `:175/:185`（与装载腿实际 :178/:184 偏差，系源码注释既有漂移，非设计件新增错误，登记为观察项 O-2）。
- 证据：现读 `sed -n` 输出：`registry_status.py:20`、`weights.py:17`、`split_gateway.py:101-104`。
- 应订正为何：§〇.2 三处行号订正为 :20 / :17，并补 `split_gateway.py:101 import registry_face`；行号表以现读为准的纪律（§〇 首段）要求订正，避免施工席按错行号定位。

## 四、观察项（不阻断施工，订正时一并处理或登记）

- O-1：§5.1 守卫册清单未含 `tests/selftest_registry_consume.py`（§〇.4-3/§四.1 称「P3c/P3d 钉直跑面；`plugin_bootstrap` 链钉包面」——`plugin_bootstrap` 包前缀装载链的直接守卫册为 `tests/selftest_plugin_registry.py` 与 `tests/selftest_consume_legs.py`（:806-808 白名单三枚钉），`selftest_plugin_registry.py` 现读仅覆盖 `load_declarations` 申报腿（:137/:168/:174/:181/:191），未见 `plugin_bootstrap._load_plugin_runtime` 包前缀装载断言。建议 §5.1 补 `selftest_consume_legs.py`（或注明包面由哪册钉住），并补 `tests/selftest_registry_consume.py`（`import split_gateway` 顶层夹具 17 册之一）回归确认。
- O-2：`gateway/plugin_bootstrap.py:105` 源码注释引 `:175/:185`，实际包前缀装载在 :178/:184（源码既有漂移，非本票引入）；施工补 `plugin_bootstrap.py:183` 注释时可顺手订正 :105 注释行号，或登记为装载入口统一票观察项。`plugin_bootstrap.py:183` 注释补记本身未在 §〇.3 表行标注「待补」状态，施工票应明确该注释为唯一改动行。
- O-3：§二 称 `__init__.py` 由「独立守卫册 `selftest_bzone_hooks`/`selftest_plugin_registry` 族的文件在场断言覆盖」——现读两册 `grep -n "__init__"` 零命中，无在场断言在岗；§6.1 要求施工新增断言，与 §二「已覆盖」表述矛盾。订正 §二 表述为「现无在场断言，施工票新增」。
- O-4：§三/§5.2 钉值现算方法称「raw 态与 CRLF→LF 归一态双态并收」——parity `p1_blob_pins()` 现读为 `h_raw == pin or h_norm == pin`（或关系），设计件「双态并收」表述可保留但施工席须按 `or` 语义复核，禁止误作「双态均须相等」。
- O-5：`gateway/collector_proxy.py` 工作树现存未提交改动（+45 行 `_overflow_prompt_tokens`，mtime 2026-12-31 08:19，审计开始前即在岗，非本席所为）。施工席补守卫时须基于该工作树现态定位 `:79-80`（现读行号未漂移），入链前须与该在途改动隔离（§6.3-5「不提交」+ 主理人裁定），避免误纳。

## 五、结论

- 核心判定（零相对 import 转换 / 有条件可转降级 / 守卫零删除 / parity 钉零滚更）独立现读与实测成立，可施工方向无误。
- 但必改 1（P0 accommodation 缺失）为硬伤：按现行 §6.1-§6.3 施工必触发 P0 判红。必改 2-4 为计数/行号事实订正。
- 闭合必改 1-4 后，设计可判 PASS；必改 1 的三选一 accommodation 须经主理人裁定（涉 parity 判定结构边界）。
- 审计未改任何代码/设计件本体，未重启服务，未提交；全部实测为只读 `python -c`/`git hash-object`/`grep`/`AST`。

# QA 独立验收：TK-STRUCT-PLUGINS-HOIST-20261230-1

- 验收席：plugins-hoist-qa（software-team-qa 验收席）
- 验收对象：单提交 `19adcddfeb5631fc9c5ee8aa7386735ad12ac6f5`（基线 `8226c6f`）
- 依据：拆票 v2.1 票 1（`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`，472 行 / 50,495 B，sha256 `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f`，现读一致）；G-7 对拍件（sha256 `1d31f937f4b91eca4234b88d15304130e107d411f39e3034737a522ef28f9ce6`，现读一致）；G-1 核对件（sha256 `6d78b0e049f21e1fb6a78d95b74611ca05955118eb9f75c9c46c34d6c195ebcc`，与拆票输入锚点表一致）；工程师席回执（92 行 / 11,138 B，sha256 `f2be66e3d111be2e105589445dcdb4cda277dd12dca271312937007b4c73dbcd`，与派单一致）。
- 方式：零信任工程师席回执，全部现算。解释器 `C:/Work/ComfyUI-cu130/py-base-cu130/python.exe`（aiohttp/yaml 在岗）。只读验收：零代码改动、零提交、零 git 写（基线对照用一次性 `git worktree` 后已 `remove --force` 清理）、零外发；唯一写入为本报告。
- 工作树状态：`git status --porcelain` 已跟踪面零 ` M`（324 条均为 `??` 未跟踪 `.collab/` 等历史件，HEAD `19adcdd`），已跟踪工作树干净。

## 总判词

**PLUGINS-HOIST-QA: PASS-带必改**

- 搬迁本体、§B 代码锚、§C-1/§C-2 引用面全量清零、G-7 步骤 2/3（改绑、退役、钉复算、termdom 改指、白名单）、八册验收册实跑、基线红定谳（consume_legs / qryledger）全部独立复核成立。
- **唯一必改＝★ 出界点**：`19adcdd` 混入 `gateway/models/extra_model_paths.yaml` HJH 五键 diff（+13 行），该文件在票 1 禁止触碰面（`gateway/models/`）内，按 G-1 核对件（§③-1、§④）应保留工作树未提交、待票 2 / HJH 链单提交处理。内容无害但归属越界，须主理人派单闭合（处置口径见 §7，QA 只给技术判定与风险，不改写提交历史）。
- 附带观察（非必改）：`selftest_registry_consume.py` R7b 本提交后红，但红点源于主仓未跟踪权重文件 `gateway/models/*/tokenizer.json` 等含 `synonym` 字面（R7b 以 `os.walk(ROOT/gateway)` 全量扫描未跟踪面），基线 worktree（无权重实体）56/56 绿——环境面红点，非本提交引入；主仓在场权重实体下该册必红，与提交内容无关。登记备查，不计必改（见 §6.3）。

## 1. 搬迁本体

- `git show --name-status 19adcdd`：60 files changed, 311 insertions / 290 deletions（与派单一致）；22 个 rename（R074–R100），全部形如 `{gateway/plugins => plugins}/...`；`gateway/plugins/comfy_split/keyauth.py` 删除（175 行，`git show 8226c6f:... | wc -l` = 175）；`gateway/plugins/comfy_split/gateway_keys.example.json` 删除 + `plugins/comfy_split/gateway_keys.example.json` 新增（内容仅 `_usage` 示例命令一处字面差：`python gateway/plugins/...` → `python plugins/...`，已逐行核 diff）。
- 纯 rename 件（R100）：admin/admin.html、admin/admin.js、cond_split.py、gateway_safety_lines.yaml、gateway_tiers.yaml、media_profile.py、mmd_weights.yaml、plugin_declaration.json、plugin_declaration.py、profile.py、registry_face.py、safety_lines.py、split_graphs.py、split_rules.py、stage_timing.py——diff 0 行。带改动 rename（R074–R099）：`__init__.py`（4 行）、condcache_purge_tool.py（2 行）、env.py（17 行）、offline_derive.py（2 行）、split_gateway.py（35 行）、llm_probe.py（6 行），均逐件核 diff 为路径/注释/上溯类改动，无业务逻辑改动。
- 落位：`plugins/` 顶层存在，`gateway/plugins/` 不存在；`git ls-files plugins/` = 22 件，`git ls-files gateway/plugins/` = 0；基线 `git ls-tree -r 8226c6f -- gateway/plugins/` = 23 件（22 搬迁 + keyauth.py 退役），账平。

## 2. §B 代码锚

- `gateway/plugin_bootstrap.py`：新增 `_REPO_ROOT = os.path.dirname(HERE)` + `sys.path.insert(0, _REPO_ROOT)`（仓根插入居首）；删 `:181-184` keyauth 摘册重解析段（`sys.modules.get("keyauth")` 判叶归属 + `del sys.modules["keyauth"]`）及配套 docstring 白纸，滚为 G-7 退役注。现读 `:175` `import plugins.comfy_split.plugin_declaration`、`:185` `import plugins.comfy_split.split_gateway`——两者经仓根 `sys.path` 解析成立（实跑 `python -c "import sys; sys.path.insert(0,'.'); import plugins.comfy_split.plugin_declaration"` → `plugins import OK`）。
- `plugins/comfy_split/env.py`：`REPO_ROOT` 由 `dirname(dirname(ROOT))` 改 `dirname(ROOT)`（两级→一级），`ROOT = dirname(HERE)`（`plugins/`）。实跑 import 探测：`env.REPO_ROOT == 仓根`，`PROFILE_PATH` 缺省指仓根 `data/gateway_profile.json`。
- `plugins/llm_probe.py`：`PKG_DIR` 由三级 `dirname(dirname(dirname(__file__)))` 改两级 `dirname(dirname(__file__))`，注释同步。实跑：`lp.PKG_DIR == 仓根`。
- `gateway/collector_proxy.py:116` 注释 `gateway/plugins/` → `plugins/`；`gateway/ledger_watchdog.py:803` 注释 `gateway/plugins/comfy_split/profile.py` → `plugins/comfy_split/profile.py`。两处均为注释行，语义零动。

## 3. §C-1/§C-2 引用面全量清零（验收 #4）

- 跟踪面：`git grep -n 'gateway/plugins' -- '*.py' '*.json' '*.yaml'` = **0 命中**（基线 `8226c6f` 同口径非零，基线 `git grep -n` 命中多件）。
- 工作树补查：`grep -rn 'gateway/plugins' gateway/ tests/ --include='*.py'` = **0 命中**；全仓 `grep -rn 'gateway/plugins'`（排除 `.git/`、`.collab/`、历史 `docs/`、`archive/`、`.work/`）仅剩 `.scratch/` 历史取证件（非射程）。补核：再排除 `.scratch/` 后另有 5 处命中，全部为历史/非生产面——`.workbuddy/memory/2026-12-19.md`（记忆件，无流程效力）、`CHANGELOG.md:17-18` 与 `MANIFEST.md:806-807`（2026-12-14 新建事件的 append-only 历史登记，旧路径当时为真，回改即篡改史面，与拆票 §C 普查「历史件不回改」口径一致）；无扩展名全量 `-l` 清单另含 `__pycache__/*.pyc` 与 `logs/*.log`（构建产物/运行日志，非源码面）。生产代码与测试面（票面验收 #4 口径）清零成立。
- 30 件测试：`git diff --name-only 8226c6f 19adcdd -- tests/` = 30 件（与回执一致）；minus 行含 `gateway/plugins` 锚共 49 行（PK×24 件标准锚 + §C-2 多行 join / `git show HEAD:` / DECL_FILE·PKG_DIR 功能锚 / docstring 残留），逐件改完。回执称「34 处」系标准锚计数口径（`"gateway", "plugins", "comfy_split"` 形），非全量 minus 行数——QA 以 49 行逐行复核为准，结论清零成立。
- 普查表外逐条抽查：
  - qryledger F-6d：改通用全树 `/comfy_split/` 后缀枚举 + 具名 delta（`anc_set − {comfy_gateway.py, gateway_weights.yaml, keyauth.py} ∪ {condcache_purge_tool.py, media_profile.py, mmd_weights.yaml, offline_derive.py, split_gateway.py}`），历史 ANCHOR 路径零动。实跑 F-6d PASS（基线红 → 本票绿，见 §6.2）。
  - 11 件 docstring 残留：parity / facade_route_arm / extenum / media_profile / llm_probe / hfree_vurl / p5gate_samecard / termdom / taskerr / switchctrl / viewstat 逐件 diff 已核为 `gateway/plugins/` → `plugins/`。
  - `gateway/keyauth.py:423` docstring：B 叶路径字面改 `plugins/comfy_split/keyauth.py:166` 并补 G-7 步骤 2/3 退役注（现读 `:423-427` 一致）。
  - llm_probe T6 子进程插序：原 `(gateway, srcdir)` 两插 → 现 `(ROOT, srcdir, gateway)` 三插（insert(0) 后插靠前，顺序 gateway→srcdir→仓根，损坏包居首遮蔽真包）。实跑 T6 PASS（`6 checks, 6 green`）。
  - termdom T-9f 枚举：三件 `("split_gateway.py", "keyauth.py", "safety_lines.py")` → 两件（B 叶文件退役，A 叶打印面不在 PKG 枚举射程），注释随滚。

## 4. G-7 步骤 2/3

- 改绑：`plugins/comfy_split/split_gateway.py` import 段新增 `_GATEWAY_DIR = os.path.join(dirname(dirname(dirname(abspath(__file__)))), "gateway")`（一级 `plugins/`、二级仓根、三级补 `gateway/`）+ `sys.path.insert(0, _GATEWAY_DIR)`，`import keyauth as _keyauth` 唯一解析 A 叶。实跑（PKG cwd 装载形制）：`_keyauth.__file__ == C:\Work\Projects\token-ledger-proxy\gateway\keyauth.py`，`_GATEWAY_DIR == 仓根\gateway`，`fp_of('testkey123') == 87d45252`；CLI 两入口 `split_gateway.py --fp testkey123` 与 `gateway/collector_proxy.py --fp testkey123` 均输出 `87d45252`。
- B 叶退役核定：基线 B 叶六函数 `keys_path/keys_shape_ok/keys_load/key_fp_from_headers/fp_of/fp_tool_leg`；A 叶仅有 `fp_of`（`:416`）、`fp_tool_leg`（`:430`），四函数 A 叶无对应。工作树 grep 四函数名（排除 `.collab/`、`.git/`、历史面）：仅注释/钉名提及（split_gateway 退役注、parity/termdom 钉注），零活调用；`fp_of` 活引用全部指向 A 叶（collector_proxy、keybook_tool、split_gateway `_keyauth.fp_of`、测试夹具 `cg._keyauth.fp_of`）。原唯一活引用 `tests/selftest_termdom_rename.py:807-808` T9d `keys_path()` 钉已处置：改指 A 叶 `fp_of` 律钉（`cg._keyauth.__file__` 尾段 `gateway/keyauth.py` + `fp_of("fixture-key-9") == sha256(b"fixture-key-9")[:8]`），实跑 PASS。
- parity P1 钉逐钉复算（git blob SHA-1 `sha1("blob <len>\0"+内容)`，raw ∪ CRLF→LF 归一双态）：
  - P0 闭集 19 → 18（`keyauth.py` 退役，PINNED 条目随删）；基线 `ls-tree` 20 枚 comfy_split 顶层（19 PINNED + keyauth 钉在列）→ HEAD 18 枚，`ls-tree` 逐枚与 PINNED 钉值命中。
  - `keyauth.py` 钉 `e5e7468c…` 退役（基线 `ls-tree` 命中 `e5e7468c0bb268ab18a1a86b44ab7be776e4b962`）。
  - `env.py` `3080beac…` → `9c95abe5…`：现算 norm `9c95abe568b5…` 命中、raw `9bfb080e87d7…` 命中注释随注。
  - `split_gateway.py` `676c6626…` → `643b0ec5…`：现算 norm `643b0ec557dd…` 命中、raw `ec3cc2f425e6…` 命中。
  - `gateway_keys.example.json` `277bdb11…` → `0adaebab…`：raw=norm `0adaebaad367…` 命中。
  - `condcache_purge_tool.py` `091227e7…` → `12110ee7…`：raw=norm `12110ee7c995…` 命中。
  - `offline_derive.py` `1e0fb741…` → `cf9cf7bd…`：raw=norm `cf9cf7bd0241…` 命中。
- `KERNEL_LEAF_ALLOWED = {"keyauth"}` 白名单增补合理性：P2 import 闭包允许集 = stdlib ∪ 第三方 ∪ 兄弟叶（`SIBLING_LEAVES` 由 PINNED 派生，keyauth.py 退役后自动出集）∪ `KERNEL_LEAF_ALLOWED`；`keyauth` 不在 `KERNEL_BANNED` 闭集（collector_proxy/plugin_registry/…）内，系 G-7 裁定唯一合法内核叶例外，增补一枚最小且与 P2 零内核引用钉不冲突（实跑 parity P2 全绿）。

## 5. 实跑验收册（py-base-cu130）

| 册 | 派单期望 | QA 实跑 |
|---|---|---|
| `selftest_comfy_split_parity.py` | 78/78 | **78 passed, 0 failed** ✓ |
| `selftest_termdom_rename.py` | 232/232 | **232 passed, 0 failed** ✓ |
| `selftest_offline_derive.py` | 14/14 | **14 passed, 0 failed** ✓ |
| `selftest_registry_hash_content_sync.py` | 54/54 | **54 passed, 0 failed** ✓ |
| `selftest_registry_sync.py` | 34/34 | **34 passed, 0 failed** ✓ |
| `selftest_llm_probe.py` | 6/6 | **6 checks, 6 green, 0 red** ✓ |
| `selftest_plugin_registry.py` | 77/77 | **77 passed, 0 failed** ✓ |
| `selftest_facade_route_arm.py` | 16/16 | **16 passed, 0 failed** ✓ |

八册全部全绿，无红点分属问题。

## 6. 基线红定谳（`git worktree` 检出 `8226c6f` 实跑对照）

### 6.1 consume_legs：15/19，C8/C9 基线同红
- HEAD 实跑：19 checks, 15 green, 4 red——C8（collector_proxy blob `717172f…` vs 钉 `f1b7b5b0…`、行数 3694 vs 3377）、C9（h_prompt 段 sha1 `b2c333ed…` vs `b2a531df…`、段行数 110 vs 108）。
- 基线 `8226c6f` 实跑：19 checks, 15 green, 4 red——C8 blob `89622b4…`（基线 blob 本身）vs 同钉 `f1b7b5b0…`、行数同 3694 vs 3377；C9 sha1/行数与 HEAD 逐值相同（`b2c333ed…` / 110 vs 108）。
- 判定：C8/C9 红点在基线即存在且钉锚定旧 3377 行基线，非本票引入；本票 collector_proxy 仅注释一行，blob 变化仅此一行级差，钉锚过期属既有问题，登记备查。

### 6.2 qryledger：HEAD 13/15（F-3c/F-6c），基线 12/15（F-3c/F-6c/F-6d）
- HEAD 实跑：13/15 PASS，红 F-3c（named-arm body-hash vs ANCHOR 169619b）、F-6c（parity P1 declaration blob roll-consistent）。
- 基线实跑：12/15 PASS，红 F-3c、F-6c、**F-6d**（missing comfy_gateway.py/gateway_weights.yaml、extra 五件）。
- 判定：F-3c/F-6c 基线同红、与本票无关；F-6d 本票改后转绿，符合回执登记。剩余两红非本票引入。

### 6.3 registry_consume：HEAD 55/56（R7b），基线 worktree 56/56——环境面红点，非本提交引入
- HEAD 实跑：55 passed, 1 failed——R7b `hits=['tokenizer.json:synonym', 'vocab.json:synonym', …]`。
- 基线 worktree 实跑：56 passed, 0 failed。
- 根因现读：R7b 以 `os.walk(ROOT/gateway)` 扫描全部 `*.py/*.yaml/*.json` 找 `synonym` 字面；命中文件 `gateway/models/bert-base-uncased/tokenizer.json`、`gateway/models/cosyvoice/.../vocab.json` 等均为**未跟踪权重实体**（`git ls-files gateway/models` 仅 `extra_model_paths.yaml` 1 件；基线 worktree 无权重实体故绿）。本提交 `gateway/` 改动面仅 collector_proxy/keyauth/ledger_watchdog/plugin_bootstrap + plugins 搬迁（`git diff --name-only` 核实），未触任何 `tokenizer.json`/`vocab.json`。
- 判定：R7b 红点系主仓在场权重实体的环境面（扫描射程含未跟踪面），非本票引入；回执「registry_consume 55/56（R7b 基线同红）」表述不精确（基线 worktree 实测 56/56），但结论「非本票引入」成立。登记观察，不计必改——R7b 扫描射程收窄（排除 `gateway/models/` 未跟踪权重面）属另票议题。

## 7. ★ 出界点：`extra_model_paths.yaml` HJH 五键混提（必改）

- 实测：`git diff 8226c6f 19adcdd -- gateway/models/extra_model_paths.yaml` = +13 行（`birefnet` 后端键 + `ViT`/`dlib`/`FaceRestore`/`Rembg` 四键，含 NAS UNC 路径与 junction 耦合注释），无其他改动。内容仅 HJH 五键，与 HJH 启用链（`hjh-enable-eng` 20261228）归属一致。
- 越界定性：拆票 v2.1 票 1 禁止触碰面明列 `gateway/models/`；G-1 核对件 §③-1 定性该 diff 为 HJH 启用链待确认收尾、无 QA 签锚点，§④ 处置「HJH 启用链确认后单提交；与结构搬迁票排序在前」，且 §③-4/§④-2 要求票 1 前 G-1 闭合、在途 diff 不得混入结构提交。本提交违反此排序与禁止面。
- 处置判定（技术判定，执行由主理人定）：内容无害（纯新增键表、无业务逻辑、与 HJH 启用链一致），但归属越界。必改口径二选一：
  - **（推荐）保持已提交内容、另行登记归属修正件**：不回退历史（回退会连带撤销已验收的搬迁提交、成本高且无收益）；由主理人派单落归属修正件（登记本 diff 归属 HJH 启用链、补 QA 签锚点或确认 HJH 链已含随修），并在票 2（models 提升）前复核 junction 目标与 NAS 路径。风险：短窗口内该 diff 归属未决，票 2 施工前须先闭合登记。
  - **回退该枚至工作树**：仅当主理人裁定「结构提交须纯净」时执行（`git revert` 仅该文件 hunk 或重做提交），风险：重做提交须重跑八册 + 基线红复核，成本高于登记口径；且 HJH 启用链在场状态不受影响（权重/junction 仓外未动）。
- QA 不擅自改写提交历史；工作树现已干净（已跟踪面零 ` M`），无残留未提交 HJH diff。

## 8. 原件未动

- 拆票 v2.1 sha256 `7ff96146…62341f`（472 行 / 50,495 B）现读一致；G-7 对拍件 `1d31f937…9ce6` 一致；G-1 核对件 `6d78b0e0…5ebcc` 一致；工程师席回执 `f2be66e3…bcd`（92 行 / 11,138 B）与派单一致。HEAD 为 `19adcdd`，无提交后追加写入。

## 必改闭合路径

1. ★ 出界点（§7）：主理人裁定处置口径（推荐登记归属修正件），派对应席位闭合；闭合前票 2 不得开工。
2. 观察项（非必改）：registry_consume R7b 扫描射程含未跟踪权重面、consume_legs C8/C9 钉锚过期、qryledger F-3c/F-6c ANCHOR 滞后——登记备查，另票处置，不阻塞本票 PASS-带必改的搬迁本体结论。

— plugins-hoist-qa 验收签，2026-12-30

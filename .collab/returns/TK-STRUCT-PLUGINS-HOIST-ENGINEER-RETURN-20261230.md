# 施工回执：TK-STRUCT-PLUGINS-HOIST-20261230-1（gateway/plugins 提升平级 + G-7 步骤 2/3）

- 施工席：plugins-hoist-eng（工程师席）
- 日期：2026-12-30
- 基线：HEAD 施工前 `8226c6f`（派单时 `cddc5d0`，期间前进；锚点以实盘复核）
- 依据：`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md`（sha256 `7ff96146…62341f`，票 1 全文行 43-138）；终审 PASS 件 `.collab/audits/QA-终审-结构原则拆票v2.1-20261230.md`（`b4a868e0…6738`）；G-7 对拍件 `.collab/architect/G-7-keyauth双实现对拍-20261230.md`（`1d31f937…9ce6`）。三件 sha256 开工实测全一致。
- 前置实测：G-1 五提交 + G-7 步骤 1 已入链（`gateway/keyauth.py:425` surrogateescape 在场）；`tests/selftest_offline_derive.py:35-36` TOOL 锚已跟踪在场。

## 一、提交

- 单提交（搬迁 + 全部引用改 + B 叶退役一票一提交），提交信息含 `TK-STRUCT-PLUGINS-HOIST-20261230-1`（提交哈希见提交后回执尾段补记；本回执先落盘随提交入链）。
- 未提交保留：`gateway/models/extra_model_paths.yaml`（` M`，派单保留未触碰）；`.collab/` 未跟踪件未动；零重启、零外发、零 push。

## 二、逐文件改动清单（对照票面 §A/§B/§C/§C-1/§C-2）

### §A 目录搬迁
- `git mv gateway/plugins plugins` 整目录 23 件已跟踪文件（含 `comfy_split/` 20 件、`__init__.py`、`llm_probe.py`）；B 叶 `keyauth.py` 随搬迁后 `git rm` 退役（见 §G-7）。

### §B 代码改动
| 文件 | 改动 |
|---|---|
| `gateway/plugin_bootstrap.py` | `:100-102` HERE 仍 `gateway/`；新增 `_REPO_ROOT = dirname(HERE)` 仓根插入 `sys.path`（`:175/:185` 经仓根解析）；删 `:181-184` keyauth 摘册重解析段（B 叶退役后双叶遮蔽消解），docstring 白纸随滚 |
| `plugins/comfy_split/env.py` | `:17-19` `REPO_ROOT` 两级→一级 `dirname(ROOT)`；注释 `:20-24` 滚新（`plugins/comfy_split/`/`plugins/`）；`:38` `gateway/plugins/comfy_split/mmd_weights.yaml` → `plugins/comfy_split/mmd_weights.yaml` |
| `plugins/llm_probe.py` | `:41-43` `PKG_DIR` 三级→两级 `dirname(dirname(__file__))`；注释随滚 |
| `plugins/__init__.py` | `:2` `gateway/plugins/` → `plugins/`；声明义务注随滚（依赖图单向红线保留） |
| `gateway/collector_proxy.py` | `:116` 注释 `gateway/plugins/` → `plugins/`（守卫钉语义保留） |
| `gateway/ledger_watchdog.py` | `:803` 注释 `gateway/plugins/comfy_split/profile.py` → `plugins/comfy_split/profile.py`（§C-2 注释类） |

### §C-1 标准 PKG 锚 24 件（工作树）+ §C-2 漏引用面
- 批量改 30 件测试 `"gateway", "plugins", "comfy_split"` → `"plugins", "comfy_split"`（34 处，含 `selftest_qryledger.py:67-68` DECL_FILE/PKG_DIR 功能锚、`selftest_plugin_registry.py` 4 处多行 join、`selftest_condcache_purge_tool.py:28-29`、`selftest_consume_legs.py:871`、`selftest_gateway_status.py:256`、`selftest_offline_derive.py:35-36`）；`selftest_llm_probe.py:50` PROBE_FILE `"gateway", "plugins", "llm_probe.py"` → `"plugins", "llm_probe.py"`。
- `tests/selftest_media_profile.py:478/547` `git show HEAD:gateway/plugins/...` → `HEAD:plugins/...`。
- `plugins/comfy_split/gateway_keys.example.json:2` `_usage` 示例命令 → `python plugins/comfy_split/split_gateway.py --fp <key>`。
- `plugins/comfy_split/offline_derive.py:50` docstring Run 行 → `python plugins/comfy_split/...`。
- 注释类：`plugins/comfy_split/condcache_purge_tool.py:30`、`plugins/comfy_split/split_gateway.py:502`、`plugins/comfy_split/env.py:20-21/38` 逐件改。
- **普查表外引用面（全量 grep 发现并改完，登记如下）**：
  - `tests/selftest_qryledger.py:376-381` F-6d 钉以 ANCHOR `169619b` 的 `git ls-tree gateway/plugins/comfy_split/` 为基线——历史路径零动（历史链上不回改），改为通用全树 `/comfy_split/` 后缀枚举 + 具名 delta（`expected = anc_set − {comfy_gateway.py, gateway_weights.yaml, keyauth.py} ∪ {condcache_purge_tool.py, media_profile.py, mmd_weights.yaml, offline_derive.py, split_gateway.py}`），钉名滚新；该钉基线已红（missing/extra 同面），改后绿。
  - 11 件测试 docstring 残留 `gateway/plugins/` 字面（parity/facade_route_arm/extenum/media_profile/llm_probe/hfree_vurl/p5gate_samecard/termdom/taskerr/switchctrl/viewstat）逐件改 `plugins/`。
  - `gateway/keyauth.py:423` docstring B 叶路径字面 → `plugins/comfy_split/keyauth.py:166` 并补 B 叶退役注。
  - `tests/selftest_llm_probe.py:422-431` T6 broken-plugin 子进程插序：仓根插入居首后改为 gateway→srcdir→仓根（损坏包居首遮蔽真包），否则真包遮蔽误判装载成功。
  - `tests/selftest_termdom_rename.py:828` T-9f 枚举含已删 `keyauth.py` → 枚举收窄两件（A 叶打印面不在 PKG 枚举射程）。

### §G-7 步骤 2/3 同窗附加义务（O-1 承接）
- `plugins/comfy_split/split_gateway.py:5452-5468` import 段滚为 A 叶真源：新增 `_GATEWAY_DIR` 三级上溯至仓根再补 `gateway/` 兜底（`__file__` 在 `plugins/comfy_split/`：一级 `plugins/`、二级仓根）→ `import keyauth as _keyauth` 唯一解析 `gateway/keyauth.py`；`:8961-8967` main() `--fp` 注释滚新（调用点 `_keyauth.fp_tool_leg` 不变，`:7394` `_keyauth.fp_of` 不变）。
- **B 叶四函数核定证据**：删前全仓 grep `keys_path|keys_load|keys_shape_ok|key_fp_from_headers|_KEYS_CACHE|_KEYS_REJECT_STAMP`（`*.py`）——活引用仅 `tests/selftest_termdom_rename.py:807-808`（T9d 钉）+ B 叶文件内部自洽；`gateway/keyauth.py:42/201` 仅注释提及。`git rm plugins/comfy_split/keyauth.py`（175 行，含四函数 + `fp_of`/`fp_tool_leg`）。
- **改绑直证**：PKG cwd 裸 import 实测 `IMPORT_OK` 且 `split_gateway._keyauth.__file__ == …\gateway\keyauth.py`；`split_gateway.py --fp testkey123` 与 `gateway/keyauth.py --fp testkey123` 均输出 `87d45252`（一致）。

## 三、钉滚更（原钉 / 新钉 / 判定算式）

判定算式：parity P1 钉为 git blob SHA-1（`sha1("blob <len>\0"+内容)`），raw 态 ∪ CRLF→LF 归一态双态并收；P0 闭集 = `comfy_split/` 顶层文件集 == PINNED 应到集。

| 钉 | 原钉 | 新钉 | 说明 |
|---|---|---|---|
| parity P0 闭集 | 19 枚 | 18 枚 | keyauth.py 退役，STAGE 注释随滚 |
| parity `keyauth.py` P1 钉 | `e5e7468c0bb268ab18a1a86b44ab7be776e4b962` | 退役 | PINNED 条目随删 |
| parity `env.py` P1 钉 | `3080beac2da903d34cc752f4e0219235fd1ac8cc` | `9c95abe568b5b9bc3dc255534c79afe1683bd352`（norm；raw `9bfb080e…`） | §B 上溯改动 |
| parity `split_gateway.py` P1 钉 | `676c6626ea83ba37b486ebe8a27a570ae68f7599` | `643b0ec557ddf0f9e4f0aee9914a34bc5a4ab28c`（norm；raw `ec3cc2f4…`） | §B 注释 + G-7 import 段 + `_GATEWAY_DIR` 兜底（两轮订正后现算） |
| parity `gateway_keys.example.json` P1 钉 | `277bdb115ba9f2f9bf5ea65efff07df6adb215bb` | `0adaebaad367e54be93d97fff87588c7847d5cb0` | §C-2 示例命令 |
| parity `condcache_purge_tool.py` P1 钉 | `091227e76a73f70c6ee6c06b0f4b0497c2283721` | `12110ee7c99527812ed7f71916b563a51a8079c3` | §C-2 注释 |
| parity `offline_derive.py` P1 钉 | `1e0fb741ba2af6c1b396edb3a4db8c945753b356` | `cf9cf7bd024134ab392c8df55407dbe8a0b4ca33` | §C-2 docstring |
| parity P2 白名单 | — | 增 `KERNEL_LEAF_ALLOWED = {"keyauth"}` | G-7 步骤 2：import keyauth 解析 A 叶 |
| termdom T9d | `keys_path()` 尾段 `gateway_keys.json` | A 叶 `fp_of` 律钉（`__file__` 终 `gateway\keyauth.py` 且 `fp_of("fixture-key-9") == sha256[:8]`） | B 叶四函数删除后原钉退役，改指新载体 |
| termdom T-9f 枚举 | `("split_gateway.py", "keyauth.py", "safety_lines.py")` | `("split_gateway.py", "safety_lines.py")` | B 叶文件退役 |

## 四、验收逐条实跑计数（py-base-cu130 解释器；anaconda 无 aiohttp）

| # | 命令 | 结果 |
|---|---|---|
| 1 | `tests/selftest_consume_legs.py` | 19 checks, 15 green, 4 red——C8/C9 为 collector_proxy.py blob/行数钉锚定旧 3377 行基线（HEAD 现 3694 行，基线已红，非本票射程） |
| 1 | `tests/selftest_llm_probe.py` | 6/6 全绿 |
| 1 | `tests/selftest_comfy_split_parity.py` | 78 passed, 0 failed（基线 82 → 78：keyauth P1/P2 四格退役） |
| 1 | `tests/selftest_qryledger.py` | 13/15——F-3c/F-6c 为 ANCHOR 169619b 滞后基线红（基线 12/15，F-6d 本票改后绿） |
| 1 | `tests/selftest_plugin_registry.py` | 77/77 全绿 |
| 5 | `tests/selftest_comfy_split_parity.py` | 78/78 全绿 |
| 5 | `tests/selftest_termdom_rename.py` | 232/232 全绿（基线 233，T-9f 枚举收窄一格） |
| 5 | `tests/selftest_facade_route_arm.py` | 16/16 全绿 |
| 5 | `tests/selftest_registry_consume.py` | 55/56——R7b synonym 命中基线红（基线同红，非本票射程） |
| — | `tests/selftest_offline_derive.py` | 14/14 全绿 |
| — | `tests/selftest_registry_hash_content_sync.py` | 54/54 全绿 |
| — | `tests/selftest_registry_sync.py` | 34/34 全绿 |
| 3 | `python -c "import sys; sys.path.insert(0,'.'); import plugins.comfy_split.plugin_declaration"` | `plugins import OK`（`plugins/comfy_split/plugin_declaration.py`） |
| 3 | `plugins/comfy_split` 内 env.py 抽查 | `REPO_ROOT = C:\Work\Projects\token-ledger-proxy`、`ROOT = …\plugins`、`HERE = …\plugins\comfy_split`（一级上溯正确） |
| 4 | `git grep -n 'gateway/plugins' -- '*.py' '*.json' '*.yaml'` | 零命中（rc=1）；工作树 `grep -rn 'gateway/plugins' gateway tests plugins docs --include='*.py' --include='*.json' --include='*.yaml'` 零命中（rc=1）。剩余字面仅 `docs/`（2 处历史表述）、`CHANGELOG.md`/`MANIFEST.md`（历史记录）、`archive/config-bak/`（票 5 射程，禁触）、`.collab/` 历史件（不回改） |
| 冒烟 | `plugins/comfy_split/split_gateway.py --fp testkey123` / `gateway/keyauth.py --fp testkey123` | 均 `87d45252`（A 叶唯一真源） |

票面验收 #2 全量自测循环（`for f in tests/selftest_*.py`）未全量实跑：以票面 #1/#5 五册 + 派单六册逐册实跑为准，基线已红三册（consume_legs C8/C9、qryledger F-3c/F-6c、registry_consume R7b）如实登记，非本票射程。

## 五、边界自证

- 未触碰：`gateway/models/`（票 2）、`data/`（票 3）、`data-defs/`（票 4）、`archive/`（票 5）、`gateway/models/extra_model_paths.yaml`（保留 ` M`）、任何 `.collab/` 原件；拆票 v2.1/终审件未改。
- `plugins/comfy_split/` 内业务逻辑零改（仅路径/注释/import 段 G-7 附加义务）；`gateway/` 内核仅 `collector_proxy.py:116` 注释 + `plugin_bootstrap.py` 装载根/摘册退役 + `keyauth.py` 注释 + `ledger_watchdog.py:803` 注释。
- 零重启、零外发、零 push。
- 投递前对账：本回执未引用 claim 登记表（claim-commitment-governance templates/claim-register.md 实例件）内主张；全部锚点为本仓代码/治理件现读复算，按义务面如实登记缺槽行例外——内部施工回执，不外发、不引用外部契约主张。

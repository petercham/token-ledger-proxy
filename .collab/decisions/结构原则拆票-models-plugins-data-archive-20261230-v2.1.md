# 结构原则拆票 v2.1：models / plugins 提升平级、data 分流消亡、data-defs 迁移、archive→.archive

- 拆票席：架构席（struct-split-revise-v21）
- 修订日期：2026-12-30
- 工作目录：`C:\Work\Projects\token-ledger-proxy`
- 性质：**append-only 修订**。原件 `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.md`（453 行 / 47,140 字节 / sha256 `e4e4f83157001b3c694212cee4f0184dc4588ed610b26e4d3099c8c1b06096a8`）只读不动。**v2.1：闭合 QA 复核（`8d7a975f…`）2 项必改（票 2 注释行号 :8→:6、票 1 §C-2 补 selftest_offline_derive.py:35），其余逐字照搬 v2**；另订正一处术语观察项（parity 钉「sha256 钉」→「git blob SHA-1 钉」，钉值与滚更义务不变）。未改动任何代码、未移动/删除/重命名任何文件、未执行 git 写操作、未外发。唯一写入为本件。五张票结构不变（票 1 plugins 提升、票 2 models 提升、票 3 data 消亡、票 4 data-defs 迁入、票 5 archive 点化），仅订正上述两处必改与术语表述。
- HEAD 现读：`9f56299 fix(gateway): /v1/responses 并入主路——入台账并过排队闸（TK-RESP-LEDGER-20261229-1）`，分支 `main`。

## 输入锚点（开工前实测 sha256，全部一致）

| 输入 | 期望 sha256 | 实测 |
|---|---|---|
| `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230.md`（v1 原件，只读引用不改） | `63c2690b686e1800857258e1caa88beb93ace982f8992af506f5794a57f57565` | ✓ 一致（405 行 / 30,852 字节） |
| `.collab/audits/QA-审计-结构原则拆票-20261230.md`（独立审计，本件落实 M-1～M-7） | `fc7223b3391013e4cd769fac0d580ef1499c681f93bf3d12e60a1bd46c2537bd` | ✓ 一致（153 行 / 21,285 字节） |
| `.collab/architect/技术闸收敛-推荐默认值-20261230-v2.md`（落点默认值依据） | `f966c6ea62cb60db5e4c120300c317af7a1a2524db212d427ba1549c8f5b40a7` | ✓ 一致（167 行 / 22,043 字节） |
| `.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md` | `48a70e4b9fe0eed36af51a025ac2d4f2fdd77a2967993847eb67e624f0c9df22` | ✓ 一致（198 行 / 27,221 字节） |
| `.collab/architect/G-1入链核对-在途diff-20261230.md` | `6d78b0e049f21e1fb6a78d95b74611ca05955118eb9f75c9c46c34d6c195ebcc` | ✓ 一致（96 行 / 12,690 字节） |
| `.collab/architect/G-7-keyauth双实现对拍-20261230.md` | `1d31f937f4b91eca4234b88d15304130e107d411f39e3034737a522ef28f9ce6` | ✓ 一致（223 行 / 23,840 字节） |
| `.collab/audits/QA-复核-技术闸收敛v2-20261230.md`（技术闸 v2 第二 QA 复核） | `8bb1fc52cfe071aae296a20f9a2d1ef1be96b105488dfd8784a844304a5db2e5` | ✓ 一致（109 行 / 11,427 字节）；总判词 **PASS**，M-1～M-7 全部落实——「落点默认值待 v2 复核通过后方可施工」的等待条件已解除，票 3 / 票 5 按技术闸 v2 默认值直接写死（不再注明「待复核」） |

## 修订对照表（审计 M-1～M-7 与 O-1 落实位置）

| 项 | 落实位置（本件节） | 内容摘要 |
|---|---|---|
| M-1 | 票 1 §A、§C | PKG 标准锚订正为工作树 **24 件** / 已跟踪 **23 件**（补 `tests/selftest_qryledger.py` 与未跟踪 `tests/selftest_registry_hash_content_sync.py`，`:67` DECL_FILE 功能锚显式入清单）；「31 个文件」无口径废弃，改分口径普查表（跟踪 `*.py` 斜杠形 **13 件**、任意形 **19 件**、跟踪面全部类型 **233 件**、工作树 `gateway+tests+docs` 斜杠形 **13 件**）；`comfy_split/` 已跟踪件 **20 件**（整目录 **22 件**） |
| M-2 | 票 1 §B、§C、验收 #4 | 补断测引用面 5 处：`selftest_llm_probe.py:50` PROBE_FILE、`selftest_media_profile.py:478/547` 的 `git show HEAD:gateway/plugins/...`、`gateway_keys.example.json:2` 示例命令、未跟踪 `offline_derive.py:50` docstring 斜杠形；多行 `os.path.join` 形 6 件逐行锚定；验收 #4 由 `grep -v '#'` 改为全量清零 |
| M-3 | 票 2 §逐文件改动清单 | 子目录数 **41 → 70**（含 4 空目录）；563 件文件数、仅 `extra_model_paths.yaml` 已跟踪、注释锚订正为 `:6`（`:8` 为 `diffusion_models: \|` 键行，不触碰，见 v2.1 必改 1） |
| M-4 | 票 3 §归宿清单、§A、§B、§C | 字节锚订正为派发时点快照（审计双证 354,133,357 字节；本席复测 354,270,480 字节，`find` 求和与 `du -sb` 双证——`data/` 为运行态 live 目录，须施工前重测）；补 `selftest_watchdog.py:868-870` 夹具滚更、`direct_key_files` 展开补齐义务、`key_snapshot_file` 消费点锚、`.work/ledger/` 先建目录、`plugin_agg_key_file` 仅 `config.json` 有 |
| M-5 | 票 5 §逐文件改动清单、§人类闸候选二、验收 #1 | 凭据相邻面口径对齐技术闸 v2：**19 件**（6 凭据备份 + 13 `config.json.pre-*`，11 含 `key_snapshot_token` 键 / 2 不含），注明 13 件未跟踪 `.bak-*` 磁盘件；验收 #1 改用已跟踪件 `config.json.pre-termdom-20261215`；`git rm --cached` 顺序改为先 `git mv archive .archive` 后摘索引 |
| M-6 | 票 1 §前置、票 4 §前置、执行顺序建议 | 票 1 与票 4 均补 G-1 入链核对前置（G-1 NOT-READY：`split_gateway.py` 916 行段、`registry_face.py` 103 行段等已修改，整目录 `git mv` 与注释改动不得混提在途 diff）；票 4「可与票 1 并行」改为与全局执行顺序一致 |
| M-7 | 票 3 §A、§B、§人类闸；票 5 §人类闸；票 3 §B、票 4 row 4 | `.keys/` 候选 B（`gateway/.keys/`）已否决不得并列；`gateway_profile.json` 落仓根、`.archive/` 整体 gitignore（A）按技术闸 v2 默认值写死；票 3 / 票 4 路径锚改票 1 后 `plugins/` 形制并注明 |
| O-1 | 关系表 G-7 行、票 1 §前置（G-7 收敛附加义务） | G-7 收敛步骤 1/2/3（A:422 补 `surrogateescape`、票 1 同窗改绑 A 叶、删 B 叶四函数）承接口径：步骤 1 票 1 前可独立小票（已裁定无依赖）；步骤 2/3 **并入票 1 同窗附加义务**——票 1 施工须同窗完成 B 叶改绑与四函数删除，票 1 验收含 G-7 收敛钉滚（parity B 叶 sha 钉退役、termdom `keys_path()` 钉改指）；不另立独立票，不得遗漏 |

## 拆票原则

1. 五张票互不合并、各自独立验收；`models/` 提升（票 2）与 `plugins/` 提升（票 1）禁止合票（评估件 §②-1.2 条件 2）。
2. 落点类已收敛：`gateway_profile.json` 落点（仓根）、`.keys/` 落点（仓根）、`.archive/` 是否整体 gitignore（A）——三项已由技术闸收敛 v2 给出推荐默认值并经第二 QA 复核 **PASS**（`QA-复核-技术闸收敛v2-20261230.md`），票 3 / 票 5 按默认值直接写死、仅保留「待确认例外」口径（用户有偏好时推翻，执行席按例外改）；`gateway/.keys/` 已被技术闸 v2 直接否决，不得并列。唯停机窗口（票 2）仍为真人闸。
3. 每票写清：射程文件、禁止触碰面、验收命令、回滚方式、人类闸项（无则写「无」）。
4. 施工席执行前须以实盘复核本票行锚点（本票行号锚定于 HEAD `9f56299`，若施工前 HEAD 已前进，须以实盘为准，不得凭本票行号盲改）。票 3 / 票 4 路径锚按票 1 完成后 `plugins/` 形制标注，施工时以实盘为准。

---

## 票 1：plugins/ 提升平级（从 gateway/plugins/ 提升至仓根 plugins/）

- 票号：`TK-STRUCT-PLUGINS-HOIST-20261230-1`
- 依据：评估件 §②-1.1（判词：合理）；治理盘点 M-05（无包标记、扁平 import）。
- 射程与风险：纯代码搬迁，风险中（装载根与上溯层数变化）。独立成票。

### 逐文件改动清单

**A. 目录搬迁（`git mv` 保历史）**

| 源 | 目标 |
|---|---|
| `gateway/plugins/`（整目录：`__init__.py`、`llm_probe.py`、`comfy_split/` **20 件**；已跟踪 **22 件**，现读复算） | `plugins/`（仓根） |

**B. 代码改动**

| 文件 | 改动 |
|---|---|
| `gateway/plugin_bootstrap.py` | 装载根：`:100-102` `HERE` 仍为 `gateway/`（内核小件装载不变）；新增仓根插入 `sys.path`（`os.path.dirname(HERE)`），使 `:175` `import plugins.comfy_split.plugin_declaration` 与 `:185` `import plugins.comfy_split.split_gateway` 经仓根解析；`:178-180` `pkg_dir` 插入逻辑语义不变（插件申报件 `__file__` 目录随搬迁自动指向 `plugins/comfy_split/`） |
| `plugins/comfy_split/env.py` | 上溯层数：`:17-19` `HERE`＝`plugins/comfy_split/`、`ROOT`＝`plugins/`，`REPO_ROOT` 由 `dirname(dirname(ROOT))` 改为 `dirname(ROOT)`（两级→一级）；`:20-25` 注释同步改写；`:25` `PROFILE_PATH` 缺省（`REPO_ROOT/data/gateway_profile.json`）随 `REPO_ROOT` 自动重算，**本票不改 `data/` 落点**（data 分流另票 3）；`:38` 注释 `gateway/plugins/comfy_split/mmd_weights.yaml` 同步改 `plugins/comfy_split/mmd_weights.yaml` |
| `plugins/llm_probe.py` | `:41-43` `PKG_DIR` 上跳三级→两级（`dirname(dirname(__file__))`）；`:41` 注释同步 |
| `plugins/__init__.py` | 迁入后声明义务：`docs/STRUCTURE.md` §六「新目录/新仓根件必经架构席票面声明」——本票落位即声明，`__init__.py` 内「依赖图单向」红线语义保留，`gateway/plugins/` 字面改 `plugins/` |
| `gateway/collector_proxy.py` | `:116` 注释「`gateway/plugins/` 零 import」改 `plugins/`（守卫钉语义保留） |

**C. 测试钉滚更与引用面普查（现读复算，禁止照抄评估件或 v1 口径）**

普查口径（现读复算，2026-12-30；跟踪面与工作树面分列，v1「31 个文件」无口径已废弃）：

| 口径 | 件数 |
|---|---|
| 标准 PKG 锚 `os.path.join(ROOT, "gateway", "plugins", "comfy_split")` 工作树 `tests/` | **24 件** |
| 标准 PKG 锚已跟踪（`git grep`） | **23 件**（工作树 24 件中未跟踪 1 件：`tests/selftest_registry_hash_content_sync.py`，G-1 入链本体，G-1 先行后必入跟踪，票 1 锚须含） |
| 跟踪 `*.py` 斜杠形 `gateway/plugins/comfy_split`（`git grep -l`） | **13 件**：`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/condcache_purge_tool.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`selftest_extenum_passthru.py`、`selftest_facade_route_arm.py`、`selftest_hfree_vurl.py`、`selftest_media_profile.py`、`selftest_qryledger.py`、`selftest_switchctrl.py`、`selftest_termdom_rename.py`、`selftest_viewstat_passthru.py` |
| 跟踪 `*.py` 任意形 `gateway/plugins`（含多行 `os.path.join` 形） | **19 件**（上表 13 件 + `gateway/collector_proxy.py`、`gateway/plugins/__init__.py`、`gateway/plugins/comfy_split/llm_probe.py`、`tests/selftest_llm_probe.py`、`selftest_p5gate_samecard.py`、`selftest_taskerr.py`） |
| 跟踪面全部类型斜杠形 `gateway/plugins/comfy_split` | **233 件**（含 `.collab/` 历史件与 `docs/`，历史件不回改） |
| 工作树 `gateway/`+`tests/`+`docs/` 斜杠形（排除 `.collab/`） | **13 件**（= 跟踪 `*.py` 斜杠形 13 件；工作树另有未跟踪 `gateway/plugins/comfy_split/offline_derive.py:50` 斜杠形 1 件，见 §C-2） |

- **§C-1 标准 PKG 锚 24 件（工作树）**：`tests/selftest_bridgecid_gateface.py`、`selftest_comfy_split_parity.py`、`selftest_condcache_lookup_poison.py`、`selftest_condcache_writeback.py`、`selftest_condcache_writeback_decouple.py`、`selftest_extenum_passthru.py`、`selftest_facade_route_arm.py`、`selftest_hfree_vurl.py`、`selftest_media_profile.py`、`selftest_p5gate_samecard.py`、`selftest_pre_submit_calibration.py`、`selftest_preview_bridge.py`、`selftest_qryledger.py`、`selftest_registry_consume.py`、`selftest_registry_hash_content_sync.py`（未跟踪，G-1 入链后入跟踪）、`selftest_registry_sync.py`、`selftest_resident_admission.py`、`selftest_scalar_return.py`、`selftest_switchctrl.py`、`selftest_taskerr.py`、`selftest_te_sm_adapt_v2.py`、`selftest_termdom_rename.py`、`selftest_viewstat_passthru.py`、`selftest_wsequiv_passthru.py` —— 逐件将 `"gateway", "plugins", "comfy_split"` 改为 `"plugins", "comfy_split"`。其中 `tests/selftest_qryledger.py:67` `DECL_FILE` 为功能锚（`plugin_declaration.json` 打开路径），非注释，须显式改行；`:68` `PKG_DIR` 与 `:377-382` 前缀钉（`"gateway/plugins/comfy_split/"`）同改。
- **§C-2 其他形式引用（逐行锚定，不得带过）**：
  - 多行 `os.path.join(ROOT, "gateway", "plugins", "comfy_split", …)` 形 6 件：`tests/selftest_condcache_purge_tool.py:28-29`（`TOOL` 锚）、`tests/selftest_consume_legs.py:871`、`tests/selftest_gateway_status.py:256`、`tests/selftest_plugin_registry.py:357/365/374/610` —— 逐行改路径字面。
  - `tests/selftest_llm_probe.py:50` `PROBE_FILE = os.path.join(ROOT, "gateway", "plugins", "llm_probe.py")`——功能锚（被测文件路径），须显式改行；`:333-334` 白名单钉不变（见下）。
  - `tests/selftest_media_profile.py:478` 与 `:547`：`["git", "show", "HEAD:gateway/plugins/comfy_split/split_rules.py"]` / `cond_split.py`——`git mv` 后 HEAD 路径变 `plugins/comfy_split/...`，两处 `git show` 会失败，须改 HEAD 路径字面。
  - `gateway/plugins/comfy_split/gateway_keys.example.json:2` `_usage` 文本含 ``python gateway/plugins/comfy_split/split_gateway.py --fp <key>``——示例件随迁后运行命令失效，须改 `plugins/comfy_split/split_gateway.py`。
  - 未跟踪的 `gateway/plugins/comfy_split/offline_derive.py:50`（docstring 斜杠形 `Run: python gateway/plugins/comfy_split/offline_derive.py`）——G-1 入链后入跟踪，票 1 须同步滚（随入链提交一并改或在票 1 施工时以实盘为准确认）。
  - 未跟踪的 `tests/selftest_offline_derive.py:35-36`（`TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split", "offline_derive.py")`）——与 `gateway/plugins/comfy_split/offline_derive.py:50` 并列入射程（搬迁后 `gateway/plugins/comfy_split` → `plugins/comfy_split`，须改 `"gateway", "plugins", "comfy_split"` 为 `"plugins", "comfy_split"`）；该测试文件未跟踪、属 G-1 入链同批，先后关系：**G-1 入链先行，票 1 施工时已跟踪**。
  - 注释类：`gateway/ledger_watchdog.py:803` 注释、`plugins/comfy_split/condcache_purge_tool.py:30` 注释、`plugins/comfy_split/split_gateway.py:502` 注释、`plugins/comfy_split/env.py:20-21/38` 注释 —— 逐件改路径字面或注释。
- 静态 import 白名单钉（2 处）：`tests/selftest_consume_legs.py:806-807` 与 `tests/selftest_llm_probe.py:333-334` 钉死 `["plugins.comfy_split.plugin_declaration", "plugins.comfy_split.split_gateway", "plugins.llm_probe"]`（三枚）——import 语法不变，**钉值不变**，仅需复跑确认解析根变化后仍命中。
- `tests/selftest_comfy_split_parity.py:294` 段头迁址登记钉（`GATEWAY_PROFILE` 缺省）随 `env.py` 上溯改动同步复核。

### 禁止触碰面

- `gateway/` 内核模块逻辑（`collector_proxy.py`、`keyauth.py`、`paths.py` 等）——仅允许 `collector_proxy.py:116` 一行注释改动。
- `plugins/comfy_split/` 内业务逻辑（`split_gateway.py`、`split_rules.py`、`registry_face.py` 等）——仅路径/注释类改动，禁止顺带拆分（G-8/G-9 另票）。
- `gateway/models/`、`data/`、`data-defs/`、`archive/`、`.gitignore`、宿主侧 junction。
- `plugins/comfy_split/admin/` 前端件（G-13 另票）。
- G-7 收敛步骤 1/2/3 除票 1 施工附加义务外，禁止在票 1 外顺带施工（见 §前置）。

### 前置

- **G-1 入链核对完成（M-6）**：G-1 核对件总判词 `NOT-READY`——11 个已修改文件全部须按源票分提交，`gateway/plugins/comfy_split/split_gateway.py`（916 行段）、`registry_face.py`（103 行段）、`tests/selftest_comfy_split_parity.py` 等均已修改。票 1 整目录 `git mv` `gateway/plugins/` 若在 G-1 未闭合时施工，在途未验收 diff 会被混入结构提交。G-1 闭合（含 parity P0 闭集 18→19 扩目已入链）后方可施工。
- G-7（`keyauth.py` 双实现对拍）先行：`plugins/comfy_split/keyauth.py` 随本票搬迁，路径变化若与 G-7 对拍结论交叉须先定性，避免对拍结论引用失效路径。
- **G-7 收敛附加义务（O-1 承接）**：G-7 对拍件 §⑥ 收敛步骤 1/2/3 未被任何票承接，本票承接口径如下——
  - 步骤 1（A 叶 `fp_of` :422 补 `("utf-8", "surrogateescape")`，与 B :166 及闸面三处全对齐）：与票 1 无依赖，票 1 前可独立小票完成，消除指纹口径分叉；若未先独立完成，票 1 施工须同窗补齐（不得以搬迁替代）。
  - 步骤 2（B 叶改绑）：`split_gateway.py:7394` 的 `_sync_key_fp` 与 `:8966` 的 `main()` `--fp` 腿改绑 A 叶 `fp_of`/`fp_tool_leg`，其余四函数（`keys_path`/`keys_shape_ok`/`keys_load`/`key_fp_from_headers`）删除——**并入票 1 同窗附加义务**（票 1 提升 `plugins/` 时 B 叶路径将变，收敛与搬迁同窗处理避免二次改绑）；施工前须以 `plugin_bootstrap` 装载腿实测验证 A 叶可达性，不可达则先落薄包装中间形态（G-7 R-1）。
  - 步骤 3（删除与钉滚）：B 叶文件删除；`selftest_comfy_split_parity.py:438` B 叶 sha 钉退役；`selftest_termdom_rename.py:807-808` `keys_path()` 册名钉改指新载体或随四函数删除一并退役；`selftest_facade_route_arm.py` / `selftest_registry_consume.py` / `selftest_termdom_rename.py` 的 `cg._keyauth.fp_of` 调用面随改绑自然指向 A 叶。票 1 验收含上述钉滚复跑。

### 人类闸

无。

### 验收命令

```bash
# 1. 影响面全绿（白名单钉 + 装载 + 钉面）
python tests/selftest_consume_legs.py
python tests/selftest_llm_probe.py
python tests/selftest_comfy_split_parity.py
python tests/selftest_qryledger.py
python tests/selftest_plugin_registry.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. 装载回归探针：仓根解析 plugins 包
python -c "import sys; sys.path.insert(0,'.'); import plugins.comfy_split.plugin_declaration; print('plugins import OK')"
# 4. 生产代码零残留（全量清零，禁止 grep -v '#' 形制——放过含 # 的代码行与 docstring 行）
git grep -n 'gateway/plugins' -- '*.py'   # 应零命中
grep -rn 'gateway/plugins' gateway/ tests/ --include='*.py'   # 工作树补查（未跟踪件不在 git grep 面，含 offline_derive.py:50）
# 5. G-7 收敛附加义务钉滚复跑（步骤 2/3）
python tests/selftest_comfy_split_parity.py
python tests/selftest_termdom_rename.py
python tests/selftest_facade_route_arm.py
python tests/selftest_registry_consume.py
```

### 回滚方式

`git mv plugins gateway/plugins` 整体搬回；`plugin_bootstrap.py`、`env.py`、`llm_probe.py`、`collector_proxy.py` 四处改动以 `git checkout -- <文件>` 还原；测试钉以同一提交整体回退（本票单提交入链，回滚即 `git revert` 该提交）。

---

## 票 2：models/ 提升平级（从 gateway/models/ 提升至仓根 models/，与宿主 junction 同窗重指）

- 票号：`TK-STRUCT-MODELS-HOIST-20261230-1`
- 依据：评估件 §②-1.2（判词：有条件合理）；既有裁定 `TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1`（唯一权重寻址）、`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`（C-0 甲案落点 `gateway/models/`）。
- 射程与风险：**高**（停机窗口、宿主寻址）。禁止与票 1 合票。

### 逐文件改动清单

| 面 | 改动 |
|---|---|
| 目录搬迁 | `git mv gateway/models models`（整体搬迁，含 **563 件文件、70 子目录**（含 4 空目录 `TTS/CosyVoice`、`TTS/dramabox`、`TTS/higgs_audio_v3`、`TTS/openseeface`；现读复算 `find -type d` 70 / `find -type f` 563）；权重文件被 `.gitignore` 忽略，`git mv` 仅跟踪 `extra_model_paths.yaml` 一件，权重实体以文件系统搬迁为准，搬迁前逐子目录 sha256 盘点——盘点以实测清单为准，不得凭 v1「41 子目录」口径） |
| `models/extra_model_paths.yaml` | `:6` 注释「网关相对目录（= gateway/models/<子目录>）」改 `models/<子目录>`（**唯一注释锚**：现读确认 `:6` 文本 `# —— 内置键：网关相对目录（= gateway/models/<子目录>）——`，须随搬迁同步改写「= gateway/models/<子目录>」为「= models/<子目录>」；`:8` 为 `diffusion_models: \|` 键行，不触碰）；`base_path: .` 与各键相对子目录名**不变**（文件本身在 `models/` 内，相对语义随文件移动）；头注「网关权威权重寻址表」保留 |
| `.gitignore` | `gateway/models/*` → `models/*`；`!gateway/models/extra_model_paths.yaml` → `!models/extra_model_paths.yaml`（改动前确认 `models/` 无其他入仓文件，现读仅 `extra_model_paths.yaml` 1 件） |
| 宿主侧（仓外，停机窗口内） | 每宿主 `extra_model_paths.yaml` 派生件：`gateway:` 段路径由 `gateway/models` 重指 `models/`（逐字誊写派生，禁止手改宿主 yaml 键表）；每宿主 `models/<子目录>` junction 目标由 `gateway/models/<子目录>` 重指 `models/<子目录>` |
| 裁定翻新 | 落修订裁定件：`TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1` 与 `TK-MAINT-MMDMODELS-CENTRAL-20261222-1` 的落点表述由 `gateway/models/` 改 `models/`，标注本票为翻新依据 |
| 文档面 | `docs/` 与 `MANIFEST.md` 的 `gateway/models/` 现行寻址表述随改；`.collab/` 历史件（118+ 处）不回改，记回流件 |

### 停机窗口与回滚点

- **停机窗口（人类闸）**：须主理人/人类确认窗口时段与宿主停机顺序（1101/2001/3001 三宿主 + 8080 网关）。窗口内顺序：停三宿主 → 停 8080 → 搬迁 `gateway/models` → 重指 junction → 重指宿主 yaml → `.gitignore` 改写 → 起宿主逐段探活 → 起 8080 → 分段实跑验收。
- **前置实读**：宿主侧 junction 目标与宿主 yaml 现值在本仓不可见（仓外 `C:\Work\ComfyUI-cu130\ComfyUI\models\<子目录>` 等），施工席须在窗口前以宿主侧实读列出 junction 清单与 yaml 派生清单，附回流件；未实读不得进窗口。
- **回滚点**：窗口内任一宿主探活失败即停手回滚——删新 junction、重建旧 junction 指回 `gateway/models/<子目录>`（搬迁前先备份 `gateway/models` 目录结构盘点，权重实体搬回原位）、宿主 yaml 恢复原誊写、`extra_model_paths.yaml` 与 `.gitignore` 以 `git checkout --` 还原、重起宿主探活。回滚后须以分段实跑确认寻址恢复，方可报回滚完成。

### 禁止触碰面

- `plugins/`、`gateway/` 内核代码、`data/`、`data-defs/`、`archive/`、`.collab/` 历史件。
- 权重文件内容（纯搬迁，禁止重压缩/转码/改名）。
- `models/extra_model_paths.yaml` 的键表内容（仅注释改动，键值与 `base_path` 不变）。

### 前置

- G-1 入链核对先行：`gateway/models/extra_model_paths.yaml` 当前为已修改状态（` M`，见治理盘点 §④.1），须先确认在途 diff 是否属本票范围外改动，禁止把在途改动与搬迁混入同一提交。

### 人类闸

**人类闸：停机窗口确认**（窗口时段、宿主停机顺序、回滚决策人）。

### 验收命令

```bash
# 1. 搬迁盘点对等（搬迁前后逐子目录 sha256 清单比对）
# 2. 寻址表解析
python -c "import yaml,json; d=yaml.safe_load(open('models/extra_model_paths.yaml',encoding='utf-8')); print(d['gateway']['base_path'], d['gateway']['is_default'])"
# 3. 忽略规则核对
git check-ignore -v models/checkpoints   # 应命中 models/*
git ls-files models                       # 应仅 models/extra_model_paths.yaml
# 4. 宿主侧：逐宿主 junction 目标核查 + extra_model_paths.yaml 派生核查（窗口内实读）
# 5. 探活与实跑：1101/2001/3001 /system_stats + 8080 /health + 一次分段实跑（split_switch=true）
```

### 回滚方式

见「停机窗口与回滚点」回滚顺序；代码侧单提交 `git revert`，权重实体与 junction 按盘点清单物理搬回。

---

## 票 3：data/ 分流消亡（运行面 → .work/、凭据面 → .keys/、静态档案 → 仓根本机配置文件）

- 票号：`TK-STRUCT-DATA-DISSOLVE-20261230-1`
- 依据：评估件 §②-2（原则 2 推翻）、§③-1/§③-3（`data/` 存在本身反模式）；数据语义分家裁定 `TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`（账本侧分家未完成，本票补齐）。
- 射程与风险：中（config 键与解析点多处，须全量复跑）。**禁止整体搬入 `gateway/data/`**。
- 落点默认值（技术闸收敛 v2，**第二 QA 复核 PASS**，直接写死）：`gateway_profile.json` 落**仓根**（整体 gitignore）；凭据面落**仓根 `.keys/`**（整体 gitignore）；`gateway/.keys/` 已被技术闸 v2 直接否决，不得并列。仅保留「待确认例外」口径（用户有偏好时推翻）。

### data/ 现有 156 件归宿清单（按运行态/凭据/静态分类，逐目录计数）

现读计数（评估件 §① + 本席复核）：`data/` 深度 1 共 **156 件文件**；字节锚为**派发时点快照**——审计双证 354,133,357 字节（`find` 求和与 `du -sb` 双证），本席复测 354,270,480 字节（同双证，复测间已漂移 137,123 字节），`data/` 为运行态 live 目录，**字节锚不作硬锚，施工前须重测**；分类件数 156（54/23/17/53/1/2/3/2/1）属实。子目录 `data/comfy-split-leg/` 为 0 件文件空目录树（深度 2 子目录 4 个 `bench_out/`、`cache/`、`facade_cache/`、`split_recipes/`，另 `cache/` 下嵌 3 个深度 3 子目录）。

| 类别 | 归宿 | 件数 | 构成 |
|---|---|---|---|
| 运行态：账本 | `.work/ledger/` | 147 | `requests-*.jsonl` 54 件 + `gate-events-*.jsonl` 23 件 + `rejects-*.jsonl` 17 件 + `usage-report-*.md` 53 件 |
| 运行态：状态件 | `.work/ledger/` | 1 | `ledger-seq.json`（62 字节，序列状态属运行态，非凭据） |
| 日志 | `.work/ledger/` | 2 | `daily-report.log`、`ledger-service.log`（随 `out_dir` 迁入） |
| 凭据 | `.keys/`（仓根，默认值） | 3 | `auth-keys.json`、`direct-keys.json`、`key-snapshot.json` |
| 凭据备份残留 | `.keys/`（保历史，默认） | 2 | `auth-keys.json.bak-g2-20261220`、`auth-keys.json.bak-wfverify-20261219` |
| 静态档案 | 仓根 `gateway_profile.json`（默认值，整体 gitignore） | 1 | `gateway_profile.json`（10,766 字节，本机算力资源档案） |
| 空目录树残留 | 删除 | 0 件文件 | `data/comfy-split-leg/`（深度 2 子目录 4 个，运行态已迁 `.work/comfy-split-leg/`） |

合计：156 件文件 + 1 空目录树。迁移后 `data/` 目录整体删除，`.gitignore` 的 `data/` 行随之删除（或保留作防御性忽略，执行席在回流件中说明选择）。

### 逐文件/逐键改动清单

**A. config 键（`config.json` 与 `config.json.example` 同步）**

| 键 | 现值 | 目标值 |
|---|---|---|
| `out_dir` | `@here/data` | `@here/.work/ledger` |
| `auth_key_files` | `['data/auth-keys.json']` | `['.keys/auth-keys.json']`（经 `gateway/paths.py` `LIST_PATH_FIELDS` 按 config 目录展开，语义成立） |
| `direct_key_files` | `['data/direct-keys.json']` | `['.keys/direct-keys.json']` **且同步补展开或改绝对路径**（现无 `expand_path` 消费：`gateway/keyauth.py:320-337` 以 config 原值 `os.path.getmtime(p)` / `load_direct_keys(p)` 直读，靠启动 CWD 命中；改址后不补即 CWD 漂移静默 fail-closed） |
| `key_snapshot_file` | `data/key-snapshot.json` | `.keys/key-snapshot.json`（不经 `paths.py`：`gateway/collector_proxy.py:3595-3596` 启动段单独 `expand_path(..., cfg.get("config_dir"))`；`gateway/keys_pull.py:90-91` 同样单独展开——落点改址后两处展开点继续按 config 目录解析） |
| `plugin_agg_key_file` | `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg/.agg_key`（绝对路径，已指向已空目录） | `C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/.agg_key`（**失效键值修正**：现行值指向已空目录、全仓 `.agg_key` 零命中；`.agg_key` 由运行时生成，本票只改 config 键值、不造件） |

注：`plugin_agg_key_file` 仅 `config.json`（未跟踪本机件）有，`config.json.example` 无该键——两件同步指**其余 4 键**，`plugin_agg_key_file` 只改 `config.json`。

**B. 代码解析点（票 1 后 `plugins/` 形制）**

| 文件 | 改动 |
|---|---|
| `gateway/ledger_watchdog.py:816` | `os.path.join(dirname(cfg), "data", "gateway_profile.json")`（config 目录锚定形制）→ 删 `data` 一级：`os.path.join(dirname(cfg), "gateway_profile.json")`（仓根落点默认值；待确认例外改 `config/` 一级） |
| `plugins/comfy_split/env.py:25`（票 1 后路径；票 1 前为 `gateway/plugins/comfy_split/env.py:25`） | `PROFILE_PATH` 缺省 `os.path.join(REPO_ROOT, "data", "gateway_profile.json")`（REPO_ROOT 锚定形制，票 1 后 `REPO_ROOT` 已由两级改一级上溯）→ 删 `data` 一级：`os.path.join(REPO_ROOT, "gateway_profile.json")`（仓根落点默认值；待确认例外改 `config/` 一级）；`GATEWAY_PROFILE` 环境变量优先语义不变。两处解析点锚点不同形（config 目录锚定 vs REPO_ROOT 锚定），禁止以「同形」口径统改 |
| `plugins/comfy_split/plugin_declaration.py:113-117`（票 1 后路径；票 1 前为 `gateway/plugins/comfy_split/plugin_declaration.py:113-117`） | `RUNTIME_ENV["GATEWAY_PROFILE"]` 注入值 `"C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json"` → 仓根绝对路径 `"C:/Work/Projects/token-ledger-proxy/gateway_profile.json"`；`:111-112` 迁址登记注释同步。**施工附加义务**：改注入值后 `tests/selftest_comfy_split_parity.py:299` 对 `plugin_declaration.py` 的 git blob SHA-1 钉（现值 `dbc5eedd8a719fc26cc3ee4f39839cd818c483a5`）必失效，须以 CRLF→LF 归一态现算滚更（钉值取归一态现算值、raw 态随注沿双态先例），改钉属合法改码随修，不得视为测试弱化 |
| `tests/selftest_watchdog.py:864-870` | 夹具滚更：现以 `prof_dir = os.path.join(tmp, "data")`（`:868`）+ `prof_path = os.path.join(prof_dir, "gateway_profile.json")`（`:870`）钉 config 目录锚定形制，落点改仓根后须改指 `tmp/gateway_profile.json`（config 目录直属），否则夹具继续断言旧落点、与 `ledger_watchdog.py:816` 新形制脱节 |
| `.gitignore` | 新增 `.keys/`（整体 gitignore）；仓根 `gateway_profile.json` 行；`data/` 行删除（或保留防御性忽略，执行席说明） |

**C. 物理迁移**：先建 `.work/ledger/` 目录（现不存在，现读 `ls .work/` 仅 `bench_out/`、`cache/`、`comfy-split-leg/`、`facade_cache/` + 1 日志件）→ `data/` 的 147+1+2 件运行态/日志件移入 `.work/ledger/`（`.work/` 已 gitignore）；凭据 5 件移入 `.keys/`（仓根，整体 gitignore）；`gateway_profile.json` 移入仓根；`data/comfy-split-leg/` 空目录树删除；`data/` 目录删除。

### 落点默认值与待确认例外（技术闸收敛 v2，第二 QA 复核 PASS）

| 项 | 默认值（写死） | 待确认例外 |
|---|---|---|
| `gateway_profile.json` 落点 | 仓根 `gateway_profile.json`（整体 gitignore） | 用户有偏好新建 `config/` 语义目录时，执行席按例外改 `ledger_watchdog.py:816`（config 目录锚定）/ `env.py:25`（REPO_ROOT 锚定）/ `plugin_declaration.py:116-117` 的解析基准为 `config/` 一级，验收命令不变 |
| `.keys/` 落点 | 仓根 `.keys/`（整体 gitignore，`.gitignore` 增 `.keys/` 行） | `gateway/.keys/` 已被技术闸 v2 直接否决（与「gateway 只提供网关基座模块」原则冲突），**不进入待确认例外，不得并列** |

### 禁止触碰面

- `.work/comfy-split-leg/` 现行插件运行态（已分家完成，禁止回迁）。
- `gateway/models/`、`plugins/`、`data-defs/`、`archive/`、`.collab/`。
- 插件业务逻辑（`split_gateway.py` 等）——仅 `env.py`、`plugin_declaration.py` 的路径/注释改动。
- `config.json` 的非路径键（listen/upstream/闸键等）。

### 前置

- G-1 入链核对先行：`gateway/plugins/comfy_split/split_gateway.py`（916 行段）、`registry_face.py`（103 行段）当前为已修改状态（` M`），须先确认在途 diff 与本票 `env.py`/`plugin_declaration.py` 改动不交叉。
- G-1 闭合后、票 1 完成后施工（路径锚按票 1 后 `plugins/` 形制；以实盘为准）。

### 人类闸

落点类已收敛（技术闸 v2 默认值写死，无需闸）：`gateway_profile.json` 落仓根、`.keys/` 落仓根。**无**（仅停机窗口为真人闸，属票 2）。

### 验收命令

```bash
# 1. 账本与配置面全绿
python tests/selftest_proxy.py
python tests/selftest_daily_report.py
python tests/selftest_qryledger.py
python tests/selftest_watchdog.py
python tests/selftest_keys_pull.py
python tests/selftest_keybook_tool.py
python tests/selftest_auth_dualpath.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. data/ 残留核查：git status 无 data/ 条目；test ! -d data
# 4. config.json.example 可解析 + 路径键零 data/ 字面
python -c "import json; c=json.load(open('config.json.example',encoding='utf-8')); print(c['out_dir'], c['auth_key_files'], c['direct_key_files'], c['key_snapshot_file'])"
git grep -n 'data/auth-keys\|data/direct-keys\|"data", "gateway_profile' -- '*.py' '*.json' '*.example' || true
# 5. 运行回归：重启 8080 后 /health + 一次对话请求入账（requests-*.jsonl 落 .work/ledger/）
```

### 回滚方式

config 键与解析点以单提交 `git revert` 还原；物理文件以搬迁前盘点清单移回 `data/`（`.work/ledger/` → `data/`、`.keys/` → `data/`、`gateway_profile.json` 回 `data/`）；`.gitignore` 行以同一提交还原。回滚后以 `tests/selftest_proxy.py` + `tests/selftest_daily_report.py` 复跑确认。

---

## 票 4：data-defs/ 逐文件迁移（7 件入 docs/、benchmark-registry.json 入 gateway/、api-price-table.csv 入 reporting/）

- 票号：`TK-STRUCT-DATADEFS-MIGRATE-20261230-1`
- 依据：评估件 §③-2（逐文件归宿表）。
- 射程与风险：低（纯搬迁 + 引用点同步，文件内容零改动）。

### 逐文件改动清单

| # | 源 | 目标 | 引用点同步 | 校验方法 |
|---|---|---|---|---|
| 1 | `data-defs/api-price-table.csv` | `reporting/api-price-table.csv` | `reporting/html_report.py:311/314/337` 注释 `data-defs/api-price-table.csv` → `reporting/api-price-table.csv` | `python tests/selftest_daily_report.py`（reporting 面）；`git grep -n 'data-defs' -- '*.py'` 零命中 |
| 2 | `data-defs/backend-plugins-note.md` | `docs/backend-plugins.md` | `tests/selftest_plugin_registry.py:51`（`NOTE` 锚）与 `:233`（T5 存在钉）改 `docs/` 路径 | `python tests/selftest_plugin_registry.py` |
| 3 | `data-defs/benchmark-registry.json` | `gateway/benchmark-registry.json` | `gateway/collector_proxy.py:1232-1234`（`os.path.join(_PKG_ROOT, "data-defs", "benchmark-registry.json")`）与 `:1240-1242`（错误回执 `looked_at` 拼接）改 `os.path.join(_PKG_ROOT, "benchmark-registry.json")`；`tests/selftest_registry.py:29`（`REGISTRY` 锚）改 `os.path.join(HERE, "benchmark-registry.json")` | `python tests/selftest_registry.py`；`python tests/selftest_proxy.py`（capabilities 面，`collector_proxy.py` 读取路径）；`git grep -n 'data-defs' -- '*.py'` 零命中 |
| 4 | `data-defs/cond-cache-kernel-spec.md` | `docs/cond-cache-kernel-spec.md` | `plugins/comfy_split/split_gateway.py:2750/3055/3365`（票 1 后路径；票 1 前为 `gateway/plugins/comfy_split/split_gateway.py`）、`plugins/comfy_split/split_rules.py:146/466/512/682`（票 1 后路径）注释真源路径改 `docs/`；`tests/selftest_termdom_rename.py:1797/1807/1812` 钉路径改 `docs/` | `python tests/selftest_termdom_rename.py`；`python tests/selftest_comfy_split_parity.py` |
| 5 | `data-defs/env-profile-keys.md` | `docs/env-profile-keys.md` | `gateway/env_probe.py:45`、`gateway/env_profile.py:12/45` 注释改 `docs/`；`tests/selftest_env_profile.py:41`（`ROSTER` 锚）改 `docs/` | `python tests/selftest_env_profile.py` |
| 6 | `data-defs/gate-mechanism-note.md` | `docs/gate-mechanism-note.md` | 无 `.py` 引用（现查 0 命中）；仅 `.md` 引用（3 个文件），不强制回改，记回流件 | `git grep -n 'data-defs' -- '*.py'` 零命中 |
| 7 | `data-defs/guard-services-note.md` | `docs/guard-services-note.md` | 无 `.py` 引用（现查 0 命中）；仅 `.md` 引用（7 个文件），不强制回改，记回流件 | `git grep -n 'data-defs' -- '*.py'` 零命中 |
| 8 | `data-defs/keys-pull-note.md` | `docs/keys-pull-note.md` | `gateway/keys_pull.py:22/38` 注释改 `docs/` | `python tests/selftest_keys_pull.py` |
| 9 | `data-defs/render-hint-components.md` | `docs/render-hint-components.md` | `gateway/observability_container.py:8/52` 注释改 `docs/`；`tests/selftest_observability_container.py:63`（`NOTE` 锚）改 `docs/` | `python tests/selftest_observability_container.py` |

搬迁方式：`git mv` 逐件保历史；迁移后 `data-defs/` 目录删除。**文件内容零改动**：迁移前后逐件 sha256 对等表附回流件。

### 禁止触碰面

- 9 件文件内容（纯搬迁，禁止顺带编辑正文）。
- `gateway/models/`、`data/`、`archive/`、`plugins/`、`tests/`（除上表钉锚文件）、`.collab/`。

### 前置

- **G-1 入链核对完成（M-6）**：`gateway/plugins/comfy_split/split_gateway.py`（916 行段）已修改（` M`），票 4 row 4 注释改动若在 G-1 未闭合时施工，在途未验收 diff 会被混入结构提交。G-1 闭合（11 个已修改文件按源票分提交、parity P0 闭集 18→19 扩目已入链）后方可施工。
- 与票 1 关系：G-1 闭合后**可与票 1 并行**（与全局执行顺序 G-1 → G-7 → 票 1 → 票 4 一致；并行须按施工时实盘路径锚，row 4 按票 1 后 `plugins/` 形制改）；若与票 1 同批施工，`split_gateway.py`/`split_rules.py` 注释改动须在同一文件内错开行号，避免冲突。

### 人类闸

无。

### 验收命令

```bash
# 1. 逐文件校验（见上表）
python tests/selftest_registry.py
python tests/selftest_plugin_registry.py
python tests/selftest_env_profile.py
python tests/selftest_observability_container.py
python tests/selftest_keys_pull.py
python tests/selftest_daily_report.py
python tests/selftest_termdom_rename.py
python tests/selftest_proxy.py
# 2. 全量自测循环
for f in tests/selftest_*.py; do echo "== $f"; python "$f" || exit 1; done
# 3. 引用残留核查
git grep -n 'data-defs' -- '*.py' || true   # 应零命中
test ! -d data-defs
# 4. 内容对等核查（回流件附 sha256 前后对等表）
```

### 回滚方式

`git mv` 反向搬回 `data-defs/`；引用点改动以单提交 `git revert` 还原。

---

## 票 5：archive → .archive（git mv 保历史）

- 票号：`TK-STRUCT-ARCHIVE-DOT-20261230-1`
- 依据：评估件 §②-3（判词：合理）。
- 射程与风险：低（代码零引用）。
- 策略默认值（技术闸收敛 v2，**第二 QA 复核 PASS**，直接写死）：`.archive/` 整体 gitignore（A）；凭据备份件改名保历史 + `git rm --cached` 摘 30 件（磁盘保留，零删除）。仅保留「待确认例外」口径（用户明确要求保留版本历史链时改走 B；用户确认某批备份无复盘价值时另立清理票）。

### 逐文件改动清单

| 面 | 改动 |
|---|---|
| 目录搬迁 | `git mv archive .archive`（保历史；`archive/config-bak/` 43 件磁盘、30 件已跟踪，另 13 件 `.bak-*` 磁盘件经 `.gitignore:20` `*.bak-*` 忽略——现读复算：`git ls-files --others -i --exclude-standard archive` 13 件） |
| `.gitignore` | 按默认值 A 增 `.archive/` 行（顺序：先 `git mv archive .archive` 后 `git rm --cached -r .archive` 摘 30 件、再增 `.gitignore` 行；施工前路径仍为 `archive/`，`.archive/` 不存在，不得先摘索引） |
| 凭据备份件 | 按默认值处置（见 §人类闸候选二回写） |
| 文档面 | `docs/` 与 `MANIFEST.md` 的 `archive/` 现行表述随改；`.collab/` 历史件（118 次引用）不回改，记回流件 |

### 人类闸候选（已收敛为默认值 + 待确认例外，技术闸收敛 v2）

**候选一：`.archive/` 是否整体 gitignore——默认值＝A（整体 gitignore）**

| 做法 | 内容 |
|---|---|
| A（默认值） | `.gitignore` 增 `.archive/` 行；**先 `git mv archive .archive`、再 `git rm --cached -r .archive` 摘 30 件已跟踪件（磁盘文件保留）、最后增 `.gitignore` 行**——顺序不得颠倒 |
| B（待确认例外） | 仅当用户明确要求保留版本历史链时改走 B：不写 `.gitignore` 行，30 件继续跟踪 |

**候选二：`archive/config-bak/` 内凭据备份件保留——默认值＝改名保历史 + 摘索引、零删除**

凭据相邻面实测（技术闸 v2 §④ 口径，本席复算一致）：已跟踪凭据备份 **6 件**（`auth-keys.json.pre-fp-migration-20261214`、`auth-keys.json.pre-s2probe-20261215`、`auth-keys.json.pre-stratafp-20261215`、`facade_keys.json.pre-s2probe-20261215`、`facade_keys.json.pre-stratafp-20261215`、`facade_keys.json.retired-20261216`）+ 已跟踪 `config.json.pre-*` **13 件**（**11 件含 `key_snapshot_token` 键**：`pre-bplan-s2-20261215`、`pre-ctkeys-roll-20261214`、`pre-guardroll-20261215`、`pre-launchpath-fix-20261215`、`pre-legpathfix-20261215`、`pre-meterexit-open-20261215`、`pre-obsface-roll-20261215`、`pre-termdom-20261215`、`pre-termdom-c2-20261215`、`pre-windowless-20261215`、`pre-wintitle-20261215`；**2 件不含**：`pre-p5reg`、`pre-subtoken-20261214`）= **19 件凭据相关**，全部随 `git rm --cached -r .archive` 摘除（30 件摘除射程内）。另 13 件未跟踪 `.bak-*` 磁盘件随 `.archive/` 整体 gitignore 处理。**执行席不得以 v1「凭据备份件共 7 件」清单施工**——按 7 件清单会漏摘 11 件含 token 键备份。改名票零删除；若用户确认某批备份无复盘价值，另立清理票处置，不并入改名票。

### 禁止触碰面

- `archive/config-bak/` 内文件内容（纯改名，禁止顺带编辑或删除）。
- 除 `.gitignore` 外的任何代码、配置、测试文件（代码零引用，禁止借票改动）。
- `data/`、`gateway/`、`plugins/`、`docs/`（除现行表述同步）。

### 前置

- G-1 入链核对完成（全局前置，11 个已修改文件按源票分提交；本票射程与在途 diff 无交叉，但全局顺序 G-1 先行）。

### 人类闸

策略已收敛（技术闸 v2 默认值写死，无需闸）：`.archive/` 整体 gitignore（A，先 `git mv` 后 `git rm --cached`）+ 凭据备份件改名保历史、摘索引零删除。**无**（仅停机窗口为真人闸，属票 2）。

### 验收命令

```bash
# 1. 历史连续性（用已跟踪件；v1 示例 config.json.bak-20261208-gate6 为未跟踪 .bak-* 磁盘件，git log 零输出，验不了）
git log --follow --oneline .archive/config-bak/config.json.pre-termdom-20261215 | head -5
# 2. 跟踪状态与策略一致（默认值 A）
git ls-files .archive | wc -l    # A：应为 0
test -d .archive/config-bak && test ! -d archive
# 3. 代码零引用复核
git grep -n 'archive[/\\]' -- '*.py' || true   # 应零命中
```

### 回滚方式

`git mv .archive archive`；`.gitignore` 行以 `git checkout -- .gitignore` 还原；候选 A 的 `git rm --cached` 以 `git add .archive` 重新纳入还原。

---

## 与 G-1～G-14 的关系表

| 新票 | 关系 | 说明 |
|---|---|---|
| 票 1（plugins 提升） | **细化 G-10**（部分）+ 新增 | G-10 是「包标记与 import 归一」（扁平→相对 import），新票 1 是目录提升，两者正交：新票 1 先行，G-10 在提升后结构上做；新票 1 补 `plugins/__init__.py` 声明义务，G-10 仍保留 `comfy_split/__init__.py` 与相对 import 归一。**G-7 收敛步骤 2/3 并入票 1 同窗附加义务（O-1）**；步骤 1 票 1 前可独立小票 |
| 票 2（models 提升） | **新增**（盘点无对应 G-x） | 评估件原则 1 收窄拆分；与 G-3 的 `.gitignore` 改写部分重叠（`models/*` 行归本票，`config*.bak-*` 模式归 G-3）；与 G-1 的 `extra_model_paths.yaml` 在途 diff 核对共享前置 |
| 票 3（data 分流消亡） | **新增**（细化 L-18 + 分家裁定未完成账本侧） | 盘点 L-18 仅登记 `data/` 与 `data-defs/` 命名混淆，本票落实分流；与 G-1 无交叉（G-1 为入链，含 11 个已修改文件在途 diff 核对——本票前置同为该核对，`split_gateway.py`/`registry_face.py` 不在本票射程内） |
| 票 4（data-defs 迁移） | **新增** | 评估件 §③-2 逐文件归宿；与 G-12（`docs/STRUCTURE.md` 扩充）不冲突，建议 G-12 前置可含本票完成（docs 面定型后扩充） |
| 票 5（archive→.archive） | **新增** | 盘点未立对应 G-x；与 G-3 的 `archive/config-bak/` 备份归档处置部分重叠（G-3 处置仓根 5 件 `.bak-XXX`，本票处置 `archive/` 目录本体，两者独立） |
| G-1（入链） | **保持不变**，前置强化 | 11 个已修改文件（`gateway/models/extra_model_paths.yaml`、`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/split_gateway.py` + 8 件测试册）须先核对在途 diff 是否含未验收改动，方可随 `offline_derive.py` / `selftest_registry_hash_content_sync.py` 入链；本票群全部前置于 G-1 核对完成（票 1、票 4 §前置已补，M-6） |
| G-7（keyauth 对拍） | **保持不变**，仍为 G-8/G-9 前置 | 新增交叉关系：票 1 搬迁 `plugins/comfy_split/keyauth.py`，故 G-7 对拍（只读）先行于票 1 施工，避免对拍结论引用失效路径；G-8/G-9 前置仍为 G-7 + 票 1 完成（拆分在提升后结构上做，避免双重搬迁）。**收敛步骤 1/2/3 承接（O-1）**：步骤 1 票 1 前独立小票（已裁定无依赖）；步骤 2/3（票 1 同窗改绑 A 叶、删 B 叶四函数）并入票 1 施工附加义务，不得遗漏 |
| G-2、G-3、G-4、G-5、G-6、G-8、G-9、G-10、G-11、G-12、G-13、G-14 | **保持不变** | G-8/G-9 前置追加「票 1 完成」；G-12 前置可追加「票 4 完成」；其余射程与本票群无交叉 |

## 执行顺序建议

```
G-1 入链核对（11 个已修改文件在途 diff）→ G-7 keyauth 对拍
→ 票 1 plugins 提升（含 G-7 收敛步骤 2/3 同窗附加义务）→ 票 4 data-defs 迁移
→ 票 3 data 分流消亡（落点默认值已收敛：gateway_profile.json 落仓根、.keys/ 落仓根）
→ 票 5 archive→.archive（策略默认值已收敛：整体 gitignore A、凭据备份件摘索引零删除）
→ 票 2 models 提升（人类闸：停机窗口确认，最后执行）
→ G-8 / G-9 split_gateway.py 拆分 → G-10 import 归一 → G-12 STRUCTURE 扩充
（G-2/G-3/G-4/G-5/G-6/G-11/G-13/G-14 按原盘点顺序独立推进，与本票群无硬依赖）
```

## 人类闸清单汇总

| 票 | 人类闸项 |
|---|---|
| 票 1 | 无 |
| 票 2 | **停机窗口确认**（窗口时段、宿主停机顺序、回滚决策人） |
| 票 3 | 无（落点默认值已收敛：`gateway_profile.json` 落仓根、`.keys/` 落仓根；技术闸 v2 第二 QA 复核 PASS） |
| 票 4 | 无 |
| 票 5 | 无（策略默认值已收敛：`.archive/` 整体 gitignore A、凭据备份件改名保历史摘索引零删除；技术闸 v2 第二 QA 复核 PASS） |

投递前对账：本件未引用 claim 登记表（claim-commitment-governance templates/claim-register.md 实例件）内主张，全部锚点为本仓代码 / 治理件现读复算；按义务面如实登记缺槽行例外——内部架构拆票修订件，不外发、不引用外部契约主张。

## v2.1 必改落实位置

| 项 | 落点（v2.1 行号） | 内容 |
|---|---|---|
| 必改 1（票 2 注释行号 `:8`→`:6`） | L153（票 2 逐文件改动清单）＋ L27（修订对照表 M-3 行） | `:6` 注释为唯一注释锚，须同步改写「= gateway/models/<子目录>」为「= models/<子目录>」；`:8` 为 `diffusion_models: \|` 键行，不触碰 |
| 必改 2（票 1 §C-2 补 `selftest_offline_derive.py:35`） | L87（§C-2，`offline_derive.py:50` 条目之后并列） | `TOOL` 锚 `gateway/plugins/comfy_split` → `plugins/comfy_split`；该测试文件未跟踪、属 G-1 入链同批，先后关系：G-1 入链先行，票 1 施工时已跟踪 |
| 术语观察项订正（非必改） | L241（票 3 §B `plugin_declaration.py` 行） | parity 钉「sha256 钉」订正为「git blob SHA-1 钉」（`p1_blob_pins` 判定算式 `sha1("blob <len>\0"+内容)`），钉值 `dbc5eedd…` 与滚更义务不变 |

## v2.1 输入锚点复核（开工前实测 sha256，全部一致）

| 输入 | 期望 sha256 | 实测 |
|---|---|---|
| `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.md` | `e4e4f83157001b3c694212cee4f0184dc4588ed610b26e4d3099c8c1b06096a8` | ✓ 一致（453 行 / 47,140 字节） |
| `.collab/audits/QA-复核-结构原则拆票v2-20261230.md` | `8d7a975f3305225e63c3fec5b57a5a6b7649b1658f890394418bad84db5d47cf` | ✓ 一致 |
| `.collab/audits/QA-审计-结构原则拆票-20261230.md` | `fc7223b3391013e4cd769fac0d580ef1499c681f93bf3d12e60a1bd46c2537bd` | ✓ 一致 |

现读确认：`gateway/models/extra_model_paths.yaml:6` 注释「内置键：网关相对目录（= gateway/models/<子目录>）」属实、`:8` 为 `diffusion_models: |` 键行；`tests/selftest_offline_derive.py:35` `TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split",` 属实（该文件未跟踪，与 G-1 入链本体同批）；`gateway/plugins/comfy_split/offline_derive.py:50` Run 示例行属实；`tests/selftest_comfy_split_parity.py` 的 `p1_blob_pins` 为 git blob SHA-1 判定算式（`git_blob_sha1`）。v2 原件只读未动，本件为唯一写入；零代码改动、零文件移动/删除/重命名、零 git 写、零外发。

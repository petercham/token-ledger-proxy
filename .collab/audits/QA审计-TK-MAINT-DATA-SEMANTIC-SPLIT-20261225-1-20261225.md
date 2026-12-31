# QA 审计：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1（data/ 语义分家）

- 审计席：data-semantic-split-audit（QA 席·只审不改·零施工·零 commit·零停启进程·零搬文件）
- 审计基准：用户裁定三条（① `data/` 语义＝项目自身相对静态支持数据；② 运行态迁 `.work/`；③ `gateway_profile.json` 迁入 `data/` 本机专属不入 Git）
- 审件（审计前 Bash 自验字节数，HEAD 现读 `fa7227b`）：
  - 设计件 `.collab/architect/设计-data语义分家-20261225.md`＝27,198 B ✓（全文读）
  - 票件 `.collab/tickets/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md`＝17,221 B ✓（全文读）
- 全部结论独立现读核对（源码／实测树／git 状态），未转述架构席回执。

## 结论：带条件通过

六大必核项中基线复核、改法完整性、归位清单、零触面、开放项挂账总体成立；存在 **4 枚必补**（B-1 硬伤，B-2/B-3/B-4 轻必补）与 1 枚建议勘正（B-5）。必补闭合前禁施工放行；B-1 不闭合则 env.py 改法落错目录、验收 A-3 读回会假绿。

---

## 一、逐项核验

### 1. 基线复核表属实性——通过（两处行号勘正，见 B-5）

| 设计定谳 | 现读核验 | 判定 |
|---|---|---|
| `.gitignore` 无 `.work/` 行（24 行，`data/` 在 :5） | 全文现读：24 行，无 `.work/`；`ls .work`＝No such file | 通过 |
| `env.py` `work_dir()` 缺省 `os.path.join(ROOT, ".work")`（:101-105） | :101-105 逐字属实（但 `ROOT` 语义见 B-1） | 通过（附 B-1） |
| `plugin_declaration.py:113-115` 注入值 | :113 `GATEWAY_WORK`、:114-115 `GATEWAY_PROFILE` 绝对字面，属实 | 通过 |
| 注入时机 `plugin_bootstrap.py:175-177` setdefault 先行 | :175 import 申报面、:176-177 逐键 `setdefault`，再 import 运行时 :185 | 通过 |
| `ledger_watchdog.py:813-815` 读 profile 硬编码 | :813-815 `dirname(cfg)/data/comfy-split-leg/gateway_profile.json` 属实；注释 :799 同形；零 gateway import 律 :806 在位 | 通过 |
| `facade_weight_gauges.json` 现存缺位 | `ls` 实测不存在 | 通过 |
| `split_gateway.py` 缓存根与 `_METER_FILE`/`_gauges_path` 落点 | `CACHE_DIR` :302、`_METER_FILE` :1089／:1111／:5465、`_gauges_path()` :1532-1533、`CONDCACHE_ROOT` :3333、`DITOUT_ROOT` :3030、`REFLATENT_ROOT` :2718、`_ADMIN_AUDIT_FILE` :7290／:7458、`_profile_refresh` :233 皆经 `env.work_dir()`／`env.PROFILE_PATH` 单源 | 通过 |
| 其余消费面：`split_rules.py:1229`、`cond_split.py:33`、`condcache_purge_tool.py:49`、`stage_timing.py:39`、`plugin_declaration.py:655`、`keyauth.py:64`、`env.py:109` bin_dir | 逐一现读属实 | 通过 |
| 实测树：`data/` 872M、171 文件、cond 17／ditout 64 条 entries、配方 27、`facade_task_metering.jsonl` 16,247,556 B、`gateway_profile.json` 10,766 B、`gateway_keys.json` 340 B、cache 100 文件 | Bash 现算逐项相等（du/find/python 读 index） | 通过（`facade_cache/` 145M／30 文件未单独 du 复算，非阻断） |
| `split_recipes/*.json` 零绝对路径 | grep `C:/\|C:\\\|token-ledger-proxy` 零命中 | 通过 |
| `plugin_declaration.json` 唯一已跟踪脏文件（144 增／29 删）、`RUNTIME_ENV` 只在 .py | `git status`／`git diff --stat`／grep 零命中属实 | 通过 |
| 三 yaml 入链 | `git ls-files` 三 yaml＋`gateway_keys.example.json` 在册 | 通过 |

### 2. 索引绝对路径硬伤——通过（附 B-2）

- `cond_cache_lookup` :3548-3572 命中判据逐 `keys.values()` 做 `os.path.isfile(p)`（:3567-3569）属实；`ditout_cache_lookup` :3244-3264 同形（:3259-3261）；回收/清理腿逐值点验（:3536、:3627、:2918、:2979、:3232、:3294）属实。
- 实测两 index：`__v__=1`，entries 17／64，`keys` 值为 `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg\cache\…` 绝对路径（cond 用 `negative`／`positive`，ditout 用 `latent`），字段闭集 `bytes/ts/sig/keys`。纯搬迁必 miss 的推论成立。
- 设计 §1.9／§4.1 与票 §② 脚本职责③、§③-A2 的「整体移动＋索引前缀改写、禁删 index 重建」覆盖 cond／ditout 两在位 index，改写前后键集合＋`bytes/ts/sig/__v__` 对拍、逐值 `isfile` 全中，机械可执行。脚本落 `.scratch/<票号>/` 禁 `tools/` 属实（票 §② 与设计 §4.2 一致）。
- **缺口见 B-2**：reflatent 同写绝对路径但当前空目录，票面只写「空目录无索引零改」，未设空断言。

### 3. 改法完整性——通过（附 B-1）

- `plugin_declaration.py` 只换值不删键、保留 `comfy-split-leg` 子段名：属实且必要（删键会落 `.work/` 根，见 §3.2 理由成立）。
- 全仓 grep `comfy-split-leg` 残留面：生产代码仅 `plugin_declaration.py:113-115` 与 `ledger_watchdog.py:799/814`（注释＋硬编码），其余为 tests 夹具（`selftest_termdom_rename.py:3916`、`selftest_watchdog.py:864-870`）与 `archive/config-bak/` 历史备份（零触适当）。`GATEWAY_WORK`／`GATEWAY_PROFILE` 生产消费仅 `env.py:19-20/103` 与注入点，tests 夹具皆 temp 隔离。
- tests 滚更点属实：`selftest_termdom_rename.py:3916-3917` metering 路径点名；`selftest_watchdog.py:864-870` `prof_dir = tmp/data/comfy-split-leg`。未漏册。
- `.gitignore` 补 `.work/`、watchdog 改读 `GATEWAY_PROFILE` env＋缺省、env.py 缺省改 `data/gateway_profile.json`：三项改法方向成立；**env.py 缺省的 `ROOT` 落点错误见 B-1**。

### 4. 归位清单——通过

- `gateway_profile.json`→`data/`：纯本机算力档案（gpus/hosts/comfy_root 等），唯一需长期驻留支持数据，依据成立；不入 `.work/` 的理由（缺位即 fail-open 空表、TE-SM-ADAPT 比对关与看门狗面静默降级）与读侧 fail-open 形制吻合。
- `facade_weight_gauges.json`→`.work/`：`_gauges_path()` :1533 单源 `env.work_dir()`；缺位＝空册零减项放行（:1509-1514 注释＋`_gauges_load` docstring :1556-1559）属实；现存缺位空册零减项语义现读核实通过。观测账非静态档案的定性成立。
- `gateway_keys.json`→`.work/`：`keyauth.keys_path()` :64 单源 `env.work_dir()`，随 work_dir 迁，依据成立。
- 三 yaml 保持插件包内零动：入链声明册、`env.py:24-36` env 优先／HERE 缺省解析不涉 work_dir，成立。
- `bench_out/`（`bin_dir()` :109 派生）、`facade_cache/`（`CACHE_DIR` :302）、`split_recipes/`（:1229）随 work_dir 迁，成立。

### 5. 停机窗口与零触面——通过（附 B-3、B-4）

- 冷读定谳属实：`CACHE_DIR`／`CONDCACHE_ROOT`／`DITOUT_ROOT`／`REFLATENT_ROOT`／`cond_split.py:33`／`stage_timing.py:39`／`condcache_purge_tool.py:49`／`PROFILE_PATH` 皆 import 时求值；注入 setdefault 不覆已在场值（§③-0 前置读数＋A-3 进程实际读回已设硬门）。宿主零触成立。
- 零触面白纸完整：`data/` 顶层（`requests-*`／`rejects-*`／`gate-events-*`／`daily-report.log`／`ledger-seq.json`／`ledger-service.log`／`auth-keys.json`／`direct-keys.json`／`key-snapshot.json`）、`gateway/models/`、`config.json`／`config.json.example`（`plugin_agg_key_file` 在 `config.json:338`、退役注释 `collector_proxy.py:1296-1301` 属实）、`.collab/`／`.scratch/` 历史件、`plugin_declaration.json` 脏面排除，票 §② 禁动面与 §③-A7 逐项对齐。
- `gateway_keys.json.bak-*` 两枚随子树移动禁清理：设计 §4.3 已写（实测两枚在位）。

### 6. 开放项 O-1..O-5——通过

O-1（`gateway_keys.json` 删除与否）、O-2（RUNTIME_ENV 绝对路径随迁址）、O-3（`data/` 顶层核心数据面后续票）、O-4（profile 再编译写侧）、O-5（`plugin_agg_key_file` 退役指针）皆合理挂账，票 §⑥ 镜像，施工规格零现场裁量，未被偷偷扩大进本票。O-4 现网写腿未见（grep 生产代码仅读面）的定性属实。

---

## 二、必补项（逐枚编号）

### B-1（必补·硬伤）env.py `ROOT` 语义勘正——缺省改法落错目录

现读 `env.py:17-18`：`HERE = dirname(__file__)`＝`gateway/plugins/comfy_split/`，`ROOT = dirname(HERE)`＝**`gateway/plugins/`**，非仓根。设计 §1.5「缺省为仓根 `gateway_profile.json`」与 §3.2「改为 `os.path.join(ROOT, "data", "gateway_profile.json")`」、票 §② env.py 改法 1 与 §①-1「缺省 `.work` 形制……与注入值同指」均按 `ROOT`＝仓根误写：按票面施工，缺省会落 `gateway/plugins/data/gateway_profile.json`，与注入值 `data/gateway_profile.json` **不同指**。同理 `work_dir()` 缺省实为 `gateway/plugins/.work`，非仓根 `.work/`。

闭合要求：缺省改法改用两级上溯（`os.path.dirname(os.path.dirname(HERE))` 或立具名 `REPO_ROOT`），并同步勘正设计 §1.1／§1.5／§3.2 与票 §①-1／§② 表述；验收 A-3 补直启 `env.py` 时缺省读回核（无 `GATEWAY_PROFILE` env 时 `PROFILE_PATH` 应指仓根 `data/gateway_profile.json`）。生产注入面不受影响（setdefault 恒注入），但缺省面若不修，直启/探针腿读到错位路径即静默 fail-open。

### B-2（必补）reflatent 索引改写腿缺位——空断言或三缓存统一改写

reflatent store 同写绝对路径：`keep2 = os.path.join(REFLATENT_ROOT, …)`（:2658）→ `reflatent_cache_store(lfp, {"latent": keep2})`（:2668）→ `entries[fp] = {"keys": dict(keys), …}`（:2985）；读侧 `reflatent_cache_lookup` :2945-2947 同为 `isfile` 判据。当前 `reflatent_cache/` 空目录（实测 `os.listdir` 为空）故暂无 index，票 §② 脚本③「`reflatent_cache/` 空目录无索引零改」现状成立，但搬迁窗口前若 8080 仍在跑、reflatent 被写入，脚本会漏改写 → 搬后 reflatent 全部 miss。闭合要求二选一：脚本前置断言 reflatent 目录空（非空停手上报），或改写腿泛化为三缓存统一（有 index 则改写、无 index 则跳过）；A-2 同步扩为三 index 或显式空断言。设计 §1.9「三缓存全部 miss」表述同步勘正为「两在位 index 全 miss、reflatent 现空」。

### B-3（必补·轻）看门狗 env 注入来源勘正

设计 §3.3「watchdog 进程由 `run-ledger-watchdog.bat` 拉起，env 注入须随启动脚本挂账」与现读不符：`run-ledger-watchdog.bat` **不在本仓**（`.gitignore:10` 仅列名，`ls` 实测不存在，属运行树专属件），票 path_globs 与 §② 写域亦不含该脚本。闭合要求：定案为 watchdog 仅靠缺省回落（`dirname(cfg)/data/gateway_profile.json`）为唯一依赖路径，删改设计 §3.3「须随启动脚本挂账」表述；或在票 §③-0 前置读数补「看门狗进程 env 无残留旧 `GATEWAY_PROFILE`」读数。A-4 非空表硬门已在位，不依赖 bat。

### B-4（必补·轻）空壳目录形制定死

整目录 `Move-Item`/robocopy `/MOVE` 后源 `data/comfy-split-leg/` 不存在，设计 §4.1(4)／§4.3「保留原空壳目录不删」与票 §② 脚本职责②未对齐（脚本只写整体移动，未写重建空目录；A-1 却以「`data/comfy-split-leg/` 残留文件数＝0（空壳目录保留）」判据）。闭合要求：脚本显式重建空目录，或改判据为「源目录不存在或文件数＝0」，A-1 与 §②.3 同步。

---

## 三、建议勘正（非阻断）

### B-5 §1.4 消费面表两处行号勘正

- `:6433` 实为 `facade_admission.jsonl` 写点（:6433-6435），`facade_profile_events.jsonl` 写点在 `split_gateway.py:206-207` 与 `plugin_declaration.py:655-656`；设计 §1.4 表「profile 事件 :6433」与 §1.1「缓存根常量……:6433 等」同勘。
- `task-errors` 写点为 :1218-1221（设计表 :1217 差 1-4 行），不影响单源结论。

---

## 四、投递前对账槽行

本审计报告零引用 claim-commitment-governance 技能 templates／claim-register.md 内主张（主张面全指现读源码＋实测树＋git 状态＋用户裁定）＝槽行义务不适用＝如实申报。

## 五、审计落盘自验

报告落 `.collab/audits/QA审计-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261225.md` 后 Bash 自验字节数回执（见审计席回报）。

# QA 复核：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 订正闭合（B-1..B-5）

- 复核席：data-semantic-split-reverify（QA 席·只复核·零施工·零代码/票件/设计件改动·零重启·零搬文件）
- 复核基准：审计件 `.collab/audits/QA审计-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261225.md`（结论带条件通过·必补 B-1..B-4＋建议 B-5 原文）
- 复核件（Bash 自验字节数，HEAD 现读 `fa7227b`）：
  - 设计件 `.collab/architect/设计-data语义分家-20261225.md`＝31,529 B ✓（全文读）
  - 票件 `.collab/tickets/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md`＝19,625 B ✓（全文读）
- 全部结论独立现读订正段＋现读代码锚点，未转述订正席汇报。

## 总判词：放行施工

五枚逐枚复核全 PASS，订正落点与审计闭合要求逐条对位；无残留必补。

---

## 逐枚复核

### B-1 env.py ROOT 一级错位——PASS

- 锚点现读：`env.py:17-18` `HERE = dirname(abspath(__file__))`（`gateway/plugins/comfy_split/`）、`ROOT = dirname(HERE)`＝`gateway/plugins/`；`:19-20` `PROFILE_PATH` 缺省 `ROOT/gateway_profile.json`、`:103` `work_dir()` 缺省 `ROOT/.work`——一级错位属实，注入（`plugin_declaration.py:113-115` 现值 `data/comfy-split-leg`）与缺省两路现不同指。
- 订正落点：设计 §1.1 勘正注（`ROOT` 实义非仓根、缺省实为 `gateway/plugins/.work` 与 `gateway/plugins/gateway_profile.json`）、§1.5、§3.2 定案立具名 `REPO_ROOT = os.path.dirname(ROOT)`（`ROOT`＝`gateway/plugins/`，上溯一级即仓根＝自 `HERE` 两级上溯）、`PROFILE_PATH` 缺省改 `REPO_ROOT/data/gateway_profile.json`、`work_dir()` 缺省改 `REPO_ROOT/.work`；票 §①-1、§② env.py 改法、票头三问① 同步。
- HERE 现成件零动：设计 §3.2 与票 §② 均明写 `TIERS_PATH`/`SAFETY_LINES_PATH`/`WEIGHTS_PATH`（:24-36）零动；现读代码确认三者缺省均用 `HERE`、仅 :20 与 :103 用 `ROOT`，`ROOT` 无其他消费者——`REPO_ROOT` 替换不波及 yaml 册。
- A-3 缺省读回核补齐：设计 §五 A-3 与票 §③-A3 均补「未设 `GATEWAY_WORK`/`GATEWAY_PROFILE` 时直启 `env.py`，`work_dir()` 应读回仓根 `.work`、`PROFILE_PATH` 应指仓根 `data/gateway_profile.json`；读回 `gateway/plugins/.work` 或 `gateway/plugins/gateway_profile.json` 即判红」。注入值改后 `.work/comfy-split-leg` 与 `data/gateway_profile.json` 与缺省两路同指仓根（缺省为 `.work` 根 vs 注入子段 `comfy-split-leg` 的形制差异为设计 §3.2 已裁定的保留键形制，非 B-1 缺口）。

### B-2 reflatent 索引改写腿——PASS

- 锚点现读：`split_gateway.py:2658` `keep2 = os.path.join(REFLATENT_ROOT, …)`、`:2668` `reflatent_cache_store(lfp, {"latent": keep2})`、`:2985` `entries[fp] = {"keys": dict(keys), …}`、读侧 `:2945-2947` 逐 `keys.values()` `os.path.isfile` 判据——同形绝对路径属实。
- 订正落点：设计 §1.9「两在位 index 全 miss、reflatent 现空」表述勘正＋定案三缓存统一、§4.1 索引改写（三缓存统一＋前置空断言：非空且无 index 停手上报）、§4.2 脚本职责①③、§五 A-2；票 §② 脚本职责①（reflatent 空断言）、③（有 index 则改写、无 index 则跳过）、§③-A2（reflatent 无 index 时断言「落盘件数＝0 且无 index」）同步扩/加空断言。审计闭合要求二选一已按「三缓存统一＋前置空断言双保险」落实。

### B-3 看门狗 env 注入来源——PASS

- 锚点现读：`git ls-files` 无 `run-ledger-watchdog.bat`、`ls` 实测不存在、`.gitignore:10` 仅列名——bat 不在本仓属实；`gateway/watchdog-launcher.py` grep `GATEWAY_PROFILE|GATEWAY_WORK` 零命中，全仓 `*.bat` grep 零命中——启动路径无注入属实。`ledger_watchdog.py:813-815` 硬编码 `dirname(cfg)/data/comfy-split-leg/gateway_profile.json` 现读属实。
- 订正落点：设计 §3.3 定案「仅靠缺省回落」——`run-ledger-watchdog.bat` 不在本仓、写域不含启动脚本、唯一依赖路径＝config 锚定缺省 `dirname(cfg)/data/gateway_profile.json`，删改「须随启动脚本挂账」表述；§4.4 同步。票 §③-0 前置读数补「看门狗进程 env 无残留旧 `GATEWAY_PROFILE`」读数。A-4 非空表硬门在位、不依赖 bat。

### B-4 /MOVE 后源空壳判据——PASS

- 订正落点：设计 §4.1(2) 移动后脚本显式重建源空目录 `data/comfy-split-leg/`、§4.3 保留空壳判据（目录存在且 `find -type f | wc -l == 0`）、§五 A-1；票 §② 脚本职责②（显式重建源空目录）、§③-A1（源目录存在且文件数＝0）。脚本重建与判据双面同步，审计二选一已按「脚本显式重建」落实。

### B-5 §1.4 行号勘正——PASS

- 锚点现读：`split_gateway.py:6433-6434` 为 `facade_admission.jsonl` 写点；profile 事件写点 `:206-207`（`facade_profile_events.jsonl`）与 `plugin_declaration.py:655-656`；task-errors 写点 `:1218-1221`（`env.work_dir()`＋前缀拼接）。四处行号全部属实。
- 订正落点：设计 §1.1 `:6433` 已标注「facade_admission 写点」；§1.4 表 task-errors `:1218-1221`、profile 事件 `:206-207`、admission `:6433`、plugin_declaration 行 `:655` 全部勘正。A-7 口径复核：设计 §五 A-7 写「§3 列明的四文件（`plugin_declaration.py`、`env.py`、`ledger_watchdog.py`、`.gitignore`）＋两枚 tests 滚更」，票 §③-A7 枚举六路径（四生产文件＋两 tests）——数与集合一致，「四文件」勘正属实。

---

## 复核落盘自验

报告落 `.collab/audits/QA复核-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261225.md` 后 Bash 自验字节数回执（见复核席回报）。

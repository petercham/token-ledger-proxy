# 回流件 · TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1（完成）

- 席位：工程师席（g12-structure-eng，一票一新鲜实例）
- 日期：2026-12-31
- 基线 HEAD：`b627656`（`git diff --name-only` 施工前已跟踪改动 0 件；工作树未跟踪 `.collab/` 历史件未触）
- 唯一依据：设计件 `.collab/architect/G-12-structure-expand-design-20261231.md`（复验 PASS）
- 写域闭集：唯一写入 `docs/STRUCTURE.md`（+70 / −7）。未提交，未重启服务。

## 一、施工前复核读数（设计 §一逐项现读，全部与设计一致）

| 复核项 | 设计值 | 现读值 |
|---|---|---|
| 目录在场 | `gateway/ plugins/ models/ .archive/ .work/ .keys/ docs/ monitor/ reporting/ tests/ legacy/ config-examples/ service-examples/` 在场 | 一致（`ls -d` 全部命中） |
| `data/`、`data-defs/` | 缺位 | 一致（`ls -d` 均 `No such file or directory`） |
| 包标记行数 | 15 / 15 / 20 | 一致（`wc -l`） |
| 零 import | 三枚零 import 语句 | 一致（AST 扫描 import 语句数 0 / 0 / 0；行首 `grep` 命中的为 docstring 正文，AST 为准） |
| 注入点 | 14 行 / 11 文件（`gateway/` 11 + `plugins/comfy_split/` 3） | 一致；逐点 `grep -B1` 复核 14 行上一行均为 `if X not in sys.path` 守卫 |
| 相对 import | `^from \.` 零命中 | 一致（grep exit 1） |
| 白名单机检 | 12 行（十一件 ＋ `config.json.pre-expviz-20261216`） | 一致（`git ls-files` 现跑 12 行；该文件入链 `83f08d8`） |
| 包内文件数 | `gateway/` 18 枚 `.py`；`plugins/` 根 2 枚；`plugins/comfy_split/` 17 枚 `.py` | 一致（`ls` 计数） |
| `git ls-files models` | 仅 `extra_model_paths.yaml` | 一致 |
| `docs/` | 14 件 `.md` + 3 张截图 | 一致（`monitor-hardware.png` / `monitor-ledger.png` / `savings-calculator.png`） |
| `grep -rln 'STRUCTURE' tests/` | 零命中 | 一致（exit 1） |
| `.gitignore` | `.keys/` `.archive/` `.work/` `models/*` `+!models/extra_model_paths.yaml` `/gateway_profile.json` 在册；`data/` 行已删 | 一致（`grep -n` 命中 9/11/12/16/18 行，无 `^data/`） |

复核无出入，未停手；未凭设计数字盲写（§五 `docs/` 行以 `ls docs/` 现读 14+3 落笔）。

## 二、diff 逐段摘要

- §一运行时 ignore 域行：删 `data/`；补 `.work/`（运行态账本/日志）、`.keys/`（凭据面）、`.archive/`（历史备份，整体 gitignore）、仓根 `gateway_profile.json`（静态档案）；注 `data/` 票 3 消亡（v2.1 票 3）与 `gateway_profile.json` 落仓根（技术闸 v2 默认值）。人类域行不变。
- §二 delivery_paths：五区 → 六区 `gateway/ plugins/ monitor/ reporting/ docs/ models/`；删 `data-defs/`，补 `plugins/`、`models/`；加注 `data-defs/` 票 4 完成（9 件已迁入 `docs/` / `gateway/` / `reporting/`，目录缺位）。保留现位区行（含 `tests/`）与模板例外行零改，`tests/` 不入六区。
- §四：仅在机检代码块后补 D-5「已知未对齐项」注记（`config.json.pre-expviz-20261216` 已跟踪、白名单机检现跑 12 行 ≠ 期望 11 行、G-3 处置射程、本票不处置）。排序集、机检命令、期望值逐字未动。
- §五目录语义表：`gateway/` 行改为包域摘要（18 枚 `.py` 含 `__init__.py`、内核族清单）；新增 `plugins/` 行与 `models/` 行；删 `data-defs/` 行；`docs/` 行改规范域口径（14 件 `.md`＋3 截图，逐件以 `ls docs/` 现读为准不穷举）；保留现位行加注 `tests/` 不入六区；锚性约定行零改。
- §三锚定行、§六变更纪律：**零改**（diff 逐段核对：无 `project_root` / 期望恰十一行 / 变更纪律行 `-/+`）。
- §七新增（七子节，指针式登记、正文不复制）：§七.1 包域声明（行数 15/15/20、零 import 断言口径、p7 只扫两枚、`plugins/__init__.py` 人工核对、红线指针回 docstring）；§七.2 装载入口链（三入口，指针回 G-10 §〇.4，登记装载入口统一＝独立票）；§七.3 import 形制裁定（扁平保留面，机检 `^from \.` 零命中）；§七.4 相对 import 有条件可转（四枚可转、生效前提＝装载入口统一、状态写死「未生效（前提未达）」）；§七.5 注入点口径（14 行/11 文件全部带守卫现态、G-10 施工前无守卫 5 行历史注记、逐点清单指针回 G-10 §〇.3、机检 14/11）；§七.6 防漂移机检表（断言汇总 + D-5 双落点第二处表行）；§七.7 引用关系与权威面边界（单向指针、禁反向誊录）。
- `MANIFEST.md` 未动（条件项，无主理人裁定）。

## 三、Q1～Q12 逐项读数（设计 §六）

| # | 断言 | 读数 | 结论 |
|---|---|---|---|
| Q1 | 写域闭集 | `git diff --name-only` ＝ 恰 `docs/STRUCTURE.md` 一件 | PASS |
| Q2 | 包标记行数 | 15 / 15 / 20 | PASS |
| Q3 | 包标记零 import | AST 扫描三枚 import 语句数 0 / 0 / 0 | PASS |
| Q4 | 注入点计数 | 14 行 / 11 文件 | PASS |
| Q5 | 相对 import 零命中 | grep exit 1（零命中） | PASS |
| Q6 | `plugins/`、`models/` 登记对齐 | §五 + §七.1 已登记；`git ls-files models` ＝ 仅 `extra_model_paths.yaml` | PASS |
| Q7 | `data/`、`data-defs/` 零残留现行区登记 | 仅两处「已删 / 已消亡」历史说明语境（§二注、§一注），无现行区登记残留 | PASS |
| Q8 | 白名单机检与 D-5 双落点 | 机检现跑 12 行；§四注记 + §七.6 表行两处均在场；期望值未改、文件未处置 | PASS |
| Q9 | 骨架零改 | §三锚定行、§四排序集/命令、§六变更纪律无 `-/+`；§一/§二/§五仅订正、§七新增 | PASS |
| Q10 | 指针不复制正文 | §七各子节红线/裁定仅指针（`__init__.py` / G-10 设计件 / parity 册）；§七内无 14 行逐点表（逐点表指针回 G-10 §〇.3） | PASS |
| Q11 | tests 零触 | `git diff -- tests/` 空（0 行） | PASS |
| Q12 | parity 守卫册回归 | `python tests/selftest_comfy_split_parity.py`：exit 0，**94 passed, 0 failed**；P0 closed-set exact（expect 22 files）、P2 import roots closed、P7 两枚 package marker present + zero-import PASS | PASS |

## 四、出界自证

未触碰：全部业务代码、`tests/` 任何判据、parity 钉值、`start-proxy.bat` / `bootstrap.py` / `plugin_bootstrap.py`、`MANIFEST.md`（条件项无裁定）、`.collab/` 历史件、`config.json.pre-expviz-20261216`。未提交，未重启服务。入链裁定归主理人。

## 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部数字为本仓现读复算；按义务面如实登记缺槽行例外——内部工程回流件，不外发、不引用外部契约主张。

# QA 独立验收 · TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1

G12-STRUCTURE-QA: PASS

- 席位：QA 席（g12-structure-qa，独立实例）
- 日期：2026-12-31
- 基线 HEAD：`b627656`（未提交 diff）
- 工程回流件：`.collab/returns/engineer/TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1-ENGINEER-RETURN.md`
- 设计依据：`.collab/architect/G-12-structure-expand-design-20261231.md`（复验 PASS）
- 验收方式：只读复跑，不改 `docs/STRUCTURE.md` / 代码 / tests，未提交，未重启服务。

## 写域核对

- `git diff --name-only` ＝ 恰 `docs/STRUCTURE.md` 一件（`git diff --stat`：1 file changed, 70 insertions(+), 7 deletions(-)）。
- `git diff --stat -- tests/` 为空；`git diff --stat -- MANIFEST.md` 为空（MANIFEST 未动，无主理人裁定，符合设计条件项）。

## 逐项 Q 读数（独立复算）

| # | 断言 | QA 独立读数 | 结论 |
|---|---|---|---|
| Q1 | 写域闭集 | `git diff --name-only` 恰 `docs/STRUCTURE.md` 一件 | PASS |
| Q2 | 包标记行数 | `wc -l`：gateway 15 / plugins 15 / comfy_split 20 | PASS |
| Q3 | 包标记零 import | AST 扫描三枚 import 语句数 0 / 0 / 0 | PASS |
| Q4 | 注入点计数 | `grep -rn "sys.path.insert" gateway/ plugins/` ＝ 14 行 / 11 文件（gateway 11 + comfy_split 3）；逐行 `-B1` 复核上一行均为 `if X not in sys.path` 守卫（14/14） | PASS |
| Q5 | 相对 import 零命中 | `grep -rn '^from \.' gateway/ plugins/` exit 1（零命中） | PASS |
| Q6 | plugins / models 登记对齐 | §五补 plugins/models 行、§七.1 包域声明在场；包内计数 gateway 18 / plugins 根 2 / comfy_split 17 与现读一致；`git ls-files models` 仅 `extra_model_paths.yaml` | PASS |
| Q7 | data / data-defs 零残留现行区登记 | `grep -n "data-defs\|data/" docs/STRUCTURE.md` 仅两处历史语境（§一票 3 消亡注记、§二票 4 删除注记），无现行区登记残留 | PASS |
| Q8 | 白名单机检与 D-5 双落点 | 机检现跑 12 行（十一件 ＋ 已跟踪 `config.json.pre-expviz-20261216`）；§四注记（行 49）与 §七.6 表行（行 112）两处均在场；期望值未改、文件未处置（仍在场且已跟踪） | PASS |
| Q9 | 骨架零改 | diff 逐段核对：§三锚定行、§四排序集/命令/期望值、§六变更纪律无 `-/+`；§一删 `data/` 补 `.work/`、`.keys/`、`.archive/`、`gateway_profile.json`；§二五区→六区、删 `data-defs/` 补 `plugins/`、`models/`，保留现位区含 `tests/` 不入六区；§四仅补 D-5 注记；§五 gateway 包域摘要、plugins/models 新增行、data-defs 删除、docs 规范域口径 | PASS |
| Q10 | 指针不复制正文 | §七七子节逐节指针式登记：红线正文指针回三枚 `__init__.py` docstring（§七.1 括注 `stdlib ∪ {aiohttp, yaml} ∪ 兄弟叶 ∪ keyauth` 为设计 §3.3 逐字给定的 ≤1 行事实摘要，非正文复写）；裁定指针回 G-10 设计件；无 14 行逐点表（§七.5 指针回 G-10 §〇.3） | PASS |
| Q11 | tests 零触 | `git diff --stat -- tests/` 空（0 行） | PASS |
| Q12 | parity 守卫册回归 | 独立运行 `python tests/selftest_comfy_split_parity.py`：exit 0，**94 passed, 0 failed**；P0 closed-set exact（expect 22 files）PASS；P2 import roots closed PASS；P7 两枚 package marker present + zero-import PASS（仅扫 gateway 与 comfy_split，`plugins/__init__.py` 人工核对口径与 §七.1 / §七.6 表行一致） | PASS |

## §七 口径专项核实

- §七.1 p7 口径：只扫两枚，`plugins/__init__.py` 在场/零 import 无守卫册断言、靠人工核对——与 §七.1 正文及 §七.6 两行表行口径一致；QA 已人工核对三枚 AST 零 import。
- §七.4 状态：写死「未生效（前提未达）」，生效前提＝装载入口统一（现行不存在），无扩大转换表述。
- §七.5 现态：14 行 / 11 文件全部带守卫现态；历史注记 G-10 施工前无守卫 5 行 / 4 文件、零删除；逐点清单指针回 G-10 §〇.3。

## 红线核实

- 无凭据明文：diff 全量扫描 `api[_-]?key|password|secret` 无命中。
- `config.json.pre-expviz-20261216` 未处置：仍在场（13066 字节，2026-12-16）且已跟踪，§四注记与 §七.6 均登记 G-3 处置射程、本票不处置。
- 未重启服务：QA 验收全程只读，未执行任何启停动作。

## 结论

全部 Q1～Q12 独立复算 PASS，写域闭集恰一件、骨架零改、§七指针式登记口径符合复验 PASS 的设计。验收通过，入链裁定归主理人。

## 投递前对账

本结论件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部读数为本仓现读复算；按义务面如实登记缺槽行例外——内部 QA 验收件，不外发、不引用外部契约主张。

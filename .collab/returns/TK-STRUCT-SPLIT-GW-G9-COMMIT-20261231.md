# TK-STRUCT-SPLIT-GW-G9-20261231-1 提交回执件

- 票号：TK-STRUCT-SPLIT-GW-G9-20261231-1
- 席位：工程师席（g9-split-commit，单提交席）
- 提交哈希：`0106b0f`
- 提交信息：`struct(g9-split): 声明/权重纯函数叶外移至 shape_gate.py 与 weights.py（TK-STRUCT-SPLIT-GW-G9-20261231-1）`

## 提交前核对

- HEAD：`5607d82`（G-8），`git rev-list --left-right --count origin/main...HEAD` = `0 0`（与 origin/main 同步）
- `git status --short` 跟踪文件改动仅 `plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py` 两件；`git stash list` 为空（无 stash 残留）
- 逐件 `git add` 6 件后 `git diff --cached --name-status` 恰为下表 6 件，无多余

## 提交内件清单（`git show --name-status HEAD` 实读）

| 状态 | 路径 |
|---|---|
| A | `plugins/comfy_split/shape_gate.py` |
| A | `plugins/comfy_split/weights.py` |
| M | `plugins/comfy_split/split_gateway.py` |
| M | `tests/selftest_comfy_split_parity.py` |
| A | `.collab/returns/engineer/TK-STRUCT-SPLIT-GW-G9-ENGINEER-RETURN-20261231.md` |
| A | `.collab/audits/QA-TK-STRUCT-SPLIT-GW-G9-20261231-1-20261231.md` |

6 files changed, 238 insertions(+), 55 deletions(-)。

## 排除说明

- 设计件 `.collab/architect/G-9-split-gateway-decl-weights-design-20261231.md` 与施工票 `.collab/tickets/TK-STRUCT-SPLIT-GW-G9-20261231-1-dispatch-v1.md` 未入链：`git show --name-status 5607d82` 实读 G-8 提交仅含 3 件（新建叶 + split_gateway + parity），设计/票面不随施工提交入链，本提交照此。
- 本回执件（第 7 件）仅落盘工作树、不入被报提交本身：G-8 实绩其提交回执件 `.collab/returns/TK-STRUCT-SPLIT-GW-G8-COMMIT-20261230.md` 亦未入 5607d82，属事后落盘件；哈希在提交后才可得，入链须二次提交或 amend，与单提交形制冲突，故不入链。

## 提交后核对

- `git log -1 --oneline`：`0106b0f struct(g9-split): 声明/权重纯函数叶外移至 shape_gate.py 与 weights.py（TK-STRUCT-SPLIT-GW-G9-20261231-1）`
- `git show --name-status HEAD`：上表 6 件齐全、无多余
- `git status --short --untracked-files=no`：空（跟踪文件无残留改动）
- `git rev-list --left-right --count origin/main...HEAD`：`0 1`

## 未 push 声明

本票只提交本地，**未执行 `git push`**；ahead 1 待主理人另行裁定推送。

# COMFY-V1-FORWARD T1 入链提交回执

- 票号：TK-FEAT-COMFY-V1-FORWARD-20270101-1
- 席位：工程师席（comfy-v1-forward-t1-commit）
- 日期：2027-01-01
- 工作区：C:/Work/Projects/token-ledger-proxy（分支 main）

## 基线核对（动手前现读）

- HEAD：`036ab60` docs: 推送重试与 RoundAbout 上游核对回执（与派单预期一致）
- `git status`：3 件已跟踪修改（split_gateway.py / selftest_comfy_split_parity.py / selftest_termdom_rename.py）+ 11 件未跟踪
- `git diff --stat`：3 files changed, 82 insertions(+), 3 deletions(-)

## 凭据扫描

对 9 件待提交件 grep 扫描常见凭据模式（`sk-` / `AKIA` / `ghp_` / `gho_` / `xox*` / `API_KEY|SECRET|PASSWORD|BEARER` 赋值 / `x-api-key` 明文值 / `Authorization: Bearer` 赋值 / 私钥头）：

- `sk-` / `AKIA` / `ghp_` / `gho_` / `xox*`：零命中
- `API_KEY|SECRET|PASSWORD|BEARER` 赋值：零命中
- `x-api-key` 明文值：零命中
- 私钥头：零命中
- `Authorization: Bearer` 赋值：1 处命中——`tests/selftest_comfy_v1_forward.py:195` `"Authorization": "Bearer fixture-secret"`，现读核实为 F3 头白名单测试夹具假值（同段 `x-api-key: fixture-key`），用于断言 Authorization / x-api-key 不转发，非真实凭据。

结论：零真实凭据命中，准入链。

## 暂存集核对

显式 `git add` 逐件（未用 `git add -A`/`.`）；`git diff --cached --stat` + `--name-status` 核对，暂存集与派单清单完全一致（9 件，无多余、无缺件）：

| 状态 | 路径 |
|---|---|
| M | plugins/comfy_split/split_gateway.py |
| A | tests/selftest_comfy_v1_forward.py |
| M | tests/selftest_termdom_rename.py |
| M | tests/selftest_comfy_split_parity.py |
| A | .collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md |
| A | .collab/audits/COMFY-V1-FORWARD-DESIGN-QA-20270101.md |
| A | .collab/audits/COMFY-V1-FORWARD-DESIGN-reverify-20270101.md |
| A | .collab/audits/COMFY-V1-FORWARD-T1-QA-20270101.md |
| A | .collab/returns/COMFY-V1-FORWARD-T1-return-20270101.md |

汇总：9 files changed, 870 insertions(+), 3 deletions(-)。

## 提交

- 提交 hash：`fe419d6`
- message：`feat(comfy): /comfy/v1/* 能力面转发腿（TK-FEAT-COMFY-V1-FORWARD-20270101-1）`（正文：h_v1_forward + 4 路由；T-0/parity 钉滚更；设计+审计+回流件）

## 推送

- 第 1 次普通 `git push`：失败（`fatal: unable to access 'https://github.com/petercham/token-ledger-proxy.git/': Recv failure: Connection was reset`，exit 128）。
- 第 2 次绕代理 `git -c http.proxy= -c https.proxy= push`：成功，`036ab60..fe419d6 main -> main`（exit 0）。

## 提交后核对

- `git status`：`Your branch is up to date with 'origin/main'`；`git rev-list --left-right --count origin/main...HEAD` = `0 0`（ahead 清零）。
- 工作树：无已跟踪改动残留；仅剩清单外未跟踪件（见下，未带入本提交）。

## 清单外未跟踪件（未带入，逐件列名）

- `.collab/eng/YUE2-COVER-8080-SEG-VERIFY-20270101.md`
- `.collab/eng/YUE2-COVER-RUN-20270101.md`
- `.collab/eng/YUE2-COVER-RUN2-20270101.md`
- `.collab/eng/YUE2-COVER-RUN3-20270101.md`
- `.collab/eng/YUE2-COVER-RUN4-20270101.md`

（归属 YUE2-COVER 另线，本票不带入；仍为未跟踪状态。）

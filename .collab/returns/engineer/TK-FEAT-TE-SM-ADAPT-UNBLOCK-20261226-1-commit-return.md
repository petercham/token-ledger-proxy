# 回流件：三票分三提交入链（DATA-SEMANTIC-SPLIT → VRAM 退役 → TE-SM 去拦）

- 席位：入链席（te-sm-unblock-commit-3way）
- 任务：13 个已跟踪 M 文件按三票边界拆分入链，**不 push**（push 须主理人另行裁定）
- 起点 HEAD：`fa7227b`；提交前 `git status --short` / `git diff --stat HEAD` 现读核对：M 恰 13 件、无新增跟踪件、无 `split_rules.py` 改动，与派发权威输入一致。
- 终态 HEAD：`f12fcf3`；`git status --short | grep -v '^??' | wc -l` = **0**（M 清零）；`git log --oneline -4` 见末节。
- 未 push 声明：全程零 `git push`；`git log --oneline @{upstream}..HEAD | wc -l` = 26（ahead 26，含此前既有未推提交，本轮新增 4 枚）。

## 一、三提交 hash 与文件清单

| # | hash | 票号 | 文件集合（`git show --name-only` 复验） |
|---|------|------|------------------------------------------|
| 1a | `dbb1379` | TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 | `gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`（同文件 hunk 部分） |
| 1b | `1406ddb` | TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1（整文件件补齐，与 1a 同票） | `.gitignore`、`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/env.py`、`gateway/plugins/comfy_split/plugin_declaration.py` |
| 2 | `c855fbb` | TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 | `gateway/plugins/comfy_split/gateway_safety_lines.yaml`、`gateway/plugins/comfy_split/safety_lines.py`、`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_pre_submit_calibration.py`、`tests/selftest_resident_admission.py`、`tests/selftest_watchdog.py` |
| 3 | `f12fcf3` | TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 | `gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_te_sm_adapt_v2.py`、`tests/selftest_termdom_rename.py` |

13 件覆盖核对：整文件件各入恰一票（DATA 4 件、VRAM 5 件、去拦 1 件）；同文件件三件按 hunk 拆入三票（split_gateway 27 hunk：DATA 2 / VRAM 16 / 去拦 9；parity 5 hunk：DATA 3 / VRAM 2 / 去拦 1（split_gateway 钉链式注释段按票分段）；termdom 5 hunk：DATA 2 / 去拦 3，VRAM 零 hunk）。无任何 hunk 跨票语义交错，未触发停手上报。

## 二、拆分方法

1. 备份全量脏面：`git diff HEAD` 三同文件件存 `.scratch/te-sm-unblock-commit-3way/full-diff-backup.patch`（1039 行），以 hunk 序号（`grep '^@@' | cat -n` 口径）抽取分段 patch，脚本 `.scratch/te-sm-unblock-commit-3way/split_hunks.py`。
2. 钉值中间态现算验证：parity/termdom 钉值为 git blob sha1（`sha1("blob <len>\0"+归一后内容)`）。提交 1 应用 `_gauges_path` 迁址 hunk 后现算 `1ad61b39…` 命中 DATA 段链注；提交 2 应用 VRAM hunk 后现算 `7296f312…` 命中；提交 3 应用去拦 hunk 后现算 `9a316627…` 命中终钉。parity 的 `split_gateway.py` 钉按链式注释分段（DATA 段入提交 1、VRAM 段入提交 2、TE-SM-UNBLOCK 段入提交 3），钉值随段滚更。
3. 提交 1 用 `git stash push --keep-index` 收起提交 2+3 剩余后暂存三同文件件提交；pop 恢复后发现 `--keep-index` 在空索引下把整文件四件一并回退至 HEAD（未入 1a），遂以 `1406ddb` 补入同票整文件四件，提交信息明标“拆分暂存遗漏补入”。此为唯一过程偏差，文件集合与 hunk 归属无误，未改票体四字段、未 amend、未整文件混票。
4. 提交 2、3 改用“相对新 HEAD 现算”法：从备份抽取 hunk 应用后现算钉值验证，parity 钉段按现读内容 Edit 补入；逐提交 `git show --stat` 复验文件集合与 hunk 归属；提交 2 后唯一未暂存为 `tests/selftest_te_sm_adapt_v2.py`（提交 3），提交 3 后 M 清零。

## 三、验收依据（提交信息已载）

- 提交 1：搬迁已执行、A-1..A-7 独立验收通过（`.collab/audits/QA验收签-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261226.md`）。
- 提交 2：施工验收通过（`.collab/audits/QA验收-VRAM准入拒发腿退役-施工-20261226.md`）；提交信息注明 A-5 当时挂账已由提交 3 的去拦闭合。
- 提交 3：施工验收 md5 `ef54e56bed309759913a921ad872661e` + A-5 复签 md5 `fe11cb47bd7958cdf14152927856a3d1`（可入链）。
- Basalt 边界：`.collab/evidence/BASALT-FIRST-RESIDENT-HEADROOM-SOURCE-20261226.md`（md5 `0424a807e637d9783a3b155b28df3d06`），13 件与 Basalt 保护面零交集。

## 四、Pro5000 VRAM 保护硬约束核查

- `grep vram-headroom|highvram|lowvram|normalvram` 命中面核查结果：**提交前 `git diff HEAD` 零命中；四提交 `git diff fa7227b HEAD` 零命中**。宿主 bat（`start_comfyui_tv.bat` / `start_comfyui_vae.bat`）、看门狗拉起参数、`--vram-headroom 12` 零触；`data/gateway_profile.json`、`config.json`、`plugin_declaration.json` 镜像面零触（未以订正镜像为由改任何 flag 值）。
- 提交 2 信息已注明：网关显存准入腿退役只摘网关侧 `d_floor_mib` 盲判，Pro5000 双实例（2001/3001）宿主侧 `--vram-headroom 12` 保护原样保留、网关零下发面。

## 五、提交后读数

```
$ git status --short | grep -v '^??' | wc -l
0
$ git log --oneline -4
f12fcf3 TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 去拦恢复正常分段入链（A-5 复签通过可入链）
c855fbb TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 VRAM 准入拒发腿退役入链（施工验收通过）
1406ddb TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 数据语义分家整文件件补齐（与 dbb1379 同票·拆分暂存遗漏补入）
dbb1379 TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 数据语义分家入链（搬迁已执行·A-1..A-7 独立验收通过）
```

未跟踪件（`.collab/`、`data/`、`eval/` 等）一律未入；零进程操作、零提交请求、零 /free。**未 push**，待主理人另行裁定。

# RTN · TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1 工程师回流件（仓根收敛 · 票 1「两撤」）

- 席位：工程师（rootconverge-t1-eng）· 一票一新鲜实例 · 票间串行
- 派单：主理人 2026-12-31；票面自包含内容见派单文书（`TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1`，写域闭集＝`.gitignore` 两行 / `.playwright-cli/` 8 件摘索引＋删目录 / `tools/` 唯一件 `git mv`＋`rmdir` / 可选根级缓存清理）
- 设计依据：`.collab/architect/ROOT-CONVERGE-20261231.md` **§六 票 1（L273-287）＋§3.1 甲档改动面**；设计件已过三轮 QA（盲审＋复验＋复验2＋终判 `.collab/audits/QA-ROOT-CONVERGE-REVERIFY3-20261231.md` ＝ `PASS`）
- 基线 HEAD：`bd1431d35d0ae3864f2ae0a1872de23c76b99100`
- 回流四型：**完成**（写域闭集内全部动作落盘，判据 1–6 逐条实跑见 §三）
- 探活状态：未重启、未停任何进程；8080／8787／1101／2001／3001 零触碰（本票零代码、零配置、无窗口）

## 一 施工记录（固定顺序，逐条落盘）

| 步 | 动作（实跑） | 读数 |
|---|---|---|
| 1 | `.gitignore` 尾部增 **2 行**：注释行 `:41` ＋ 规则行 `:42` | `git diff --cached -- .gitignore` ＝ `+3` 行（空行＋注释＋规则）；规则现读＝`/.playwright-cli/`（锚定根级），注释行＝`# playwright-cli tool output — never commit (TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1)` |
| 2 | `git rm --cached` 8 件 `page-2026-12-15T*.yml`（件名现读自 `git ls-files .playwright-cli`，恰 8 件） | 输出 8 行 `rm '.playwright-cli/page-…yml'`；索引口径注记见 §三-4 |
| 3 | `rm -rf .playwright-cli`（整目录含 3 件被 `.gitignore:20 *.log` 忽略的 `console-*.log`） | `ls -d .playwright-cli` → `No such file or directory` |
| 4 | `git mv tools/migrate-mmd-models.ps1 .collab/evidence/migrate-mmd-models.ps1` | `git diff --cached --summary` ＝ `rename {tools => .collab/evidence}/migrate-mmd-models.ps1 (100%)`；`--numstat` ＝ `0	0`（零字节改动） |
| 5 | `rmdir tools`（显式删空目录；git 不跟踪空目录） | `ls -1A tools` → `No such file or directory`；`rmdir` 返回 0 |
| 6 | 可选：`rm -rf __pycache__ .pytest_cache`（根级两枚可再生缓存，均不在跟踪面：`__pycache__/` 由 `.gitignore:24` 在册、`.pytest_cache` 靠自身 `.gitignore` 自忽略） | 两路径现读 `No such file or directory` |

**根级盘点**：`ls -1A` 施工前 39 条 → 施工后 **35 条**（−`.playwright-cli` −`tools` −`__pycache__` −`.pytest_cache`）；根级目录 24 → **20 个**（清缓存后口径，同设计件 §3.1「24 → 22（清缓存 20）」）；受版本管理根文件仍 12 件（判据 3 口径 11）。

## 二 迁移 blob 对拍（`git mv` 保跟踪，逐值现读）

| 件 | 迁前 | 迁后 | 结论 |
|---|---|---|---|
| `migrate-mmd-models.ps1` | `fab26864538dc3b5ad5b43b45a926c20cf34138b`（`git ls-files -s tools/migrate-mmd-models.ps1`，基线 `bd1431d`） | `fab26864538dc3b5ad5b43b45a926c20cf34138b`（`git ls-files -s .collab/evidence/migrate-mmd-models.ps1`） | **一致**（rename 100%，mode 100644 不变） |

溯源读数（迁前跑）：`git log --format=%H -1 -- tools/migrate-mmd-models.ps1` ＝ `ff5f968df4c1b3afe739b23ab12cfa129854e515`（该路径在迁后已无索引条目，此为本席迁前现读记录）。

## 三 验收判据逐条读数（禁写「全绿／零红」，逐条给实测值）

| # | 判据 | 实测读数 | 判 |
|---|---|---|---|
| 1a | `git ls-files .playwright-cli \| wc -l` | **0** | 过 |
| 1b | `git check-ignore -v .playwright-cli` | **见下方「口径偏差登记」——施工末态下 bare 形无输出（rc=1）**；目录形 `git check-ignore -v .playwright-cli/` → `.gitignore:42:/.playwright-cli/	.playwright-cli/`；子路径形 `git check-ignore -v .playwright-cli/page-x.yml` → `.gitignore:42:/.playwright-cli/	.playwright-cli/page-x.yml` | 过（形制须照下登记用） |
| 2a | `git ls-files tools \| wc -l` | **0** | 过 |
| 2b | `ls -1A tools` | `ls: cannot access 'tools': No such file or directory`（`rmdir` 已删） | 过 |
| 2c | `git ls-files -s .collab/evidence/migrate-mmd-models.ps1` vs 迁前 | `fab26864538dc3b5ad5b43b45a926c20cf34138b` ＝ 迁前同值（§二） | 过 |
| 3 | `git ls-files \| grep -v / \| grep -v '^config.json.example$' \| wc -l` | **11**（§四机检原样） | 过 |
| 4a | `git status --porcelain -- ':!.collab/'` | **10 行**：`M  .gitignore` 1 行 ＋ `D  .playwright-cli/page-2026-12-15T*.yml` 8 行 ＋ `D  tools/migrate-mmd-models.ps1` 1 行（如实偏差见下） | 过（行数同值，行形见登记） |
| 4b | `git diff --cached --name-status` | **10 条**：`R100	tools/migrate-mmd-models.ps1	.collab/evidence/migrate-mmd-models.ps1` ＋ `M	.gitignore` ＋ 8 行 `D	.playwright-cli/page-…yml`；`git diff --cached --name-only \| wc -l` ＝ 10 | 过 |
| 4c | `git diff --stat -- gateway plugins tests docs reporting monitor` | **空**（`git diff --stat` 全仓未暂存 diff 亦空） | 过 |
| 5 | `tests/selftest_comfy_split_parity.py`（`.venv\Scripts\python.exe`） | **施工前** `RESULT: 93 passed, 1 failed`／`FAILED: P1 blob pin split_gateway.py`；**施工后** 逐字同值；两轮 `^  PASS` 行各 97、`^  FAIL` 行各 2；两轮文本 diff 仅 3 处随机临时目录名不同（P3c 1 行、P5 2 行）＝断言结论逐项一致。**基线既红（parity 93/1，红项 P1 blob pin＝`tests/selftest_comfy_split_parity.py:960` 钉 `46ef4c7a…` 与 index blob `7c0313b3…` 不等），本票零 `.py` 改动，读数逐字不变＝不新增红；禁写「全绿／零红」** | 过（与基线对表一致） |
| 6 | `grep -rn "playwright-cli" --include="*.py" --include="*.bat" --include="*.md" gateway plugins docs tests reporting monitor README.md INSTALL.md` | **零命中（rc=1）** | 过 |

### 口径偏差登记（两处，据实，非掩饰）

1. **判据 1b 的命令形制**：规则行 `/.playwright-cli/` 带尾斜杠＝**仅匹配目录**。施工中间态（已 `git rm --cached`、目录仍在磁盘）bare 形 `git check-ignore -v .playwright-cli` **命中**（rc=0，输出 `.gitignore:42:/.playwright-cli/	.playwright-cli`）；**目录 `rm -rf` 之后磁盘上已无该路径**，git 视其为非目录路径 ⇒ bare 形改判无输出（rc=1）。**保护面实测在位**：目录形（`… .playwright-cli/`）与子路径形（`… .playwright-cli/page-x.yml`）均命中 `:42` ＝ 下次 playwright-cli 产出不会被 `git add .` 卷进链（防复犯目的达成）。**建议 QA/复验判据 1 第二半改用目录形或子路径形**；规则本体按票面闭集写作 `/.playwright-cli/`，本席未擅改形制（若要 bare 形恒命中须去尾斜杠，属改票面，非本席权限）。
2. **判据 4a 的 rename 行形**：设计件期望 10 行中含 `R  tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1` 一行；实跑 **pathspec `':!.collab/'` 会把 rename 两端拆开**——新端在 `.collab/` 下被过滤掉，旧端遂显示为 `D  tools/migrate-mmd-models.ps1`。**行数仍恰 10**；未过滤的 `git status --porcelain` 显示 `R  tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1`，`git diff --cached --name-status` 显示 `R100`（4b）。rename 事实由 4b 与 §二 承载。

## 四 改动清单（暂存集，提交前读数）

`git status --porcelain`（提交前，含治理面未跟踪件）：

```
R  tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1
M  .gitignore
D  .playwright-cli/page-2026-12-15T04-46-35-572Z.yml
D  .playwright-cli/page-2026-12-15T05-15-54-090Z.yml
D  .playwright-cli/page-2026-12-15T05-15-58-621Z.yml
D  .playwright-cli/page-2026-12-15T05-20-13-883Z.yml
D  .playwright-cli/page-2026-12-15T05-20-43-539Z.yml
D  .playwright-cli/page-2026-12-15T05-30-24-309Z.yml
D  .playwright-cli/page-2026-12-15T05-30-31-339Z.yml
D  .playwright-cli/page-2026-12-15T05-31-21-003Z.yml
?? .collab/architect/ROOT-CONVERGE-20261231.md
?? .collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md
?? .collab/audits/QA-ROOT-CONVERGE-REVERIFY-20261231.md
?? .collab/audits/QA-ROOT-CONVERGE-REVERIFY2-20261231.md
?? .collab/audits/QA-ROOT-CONVERGE-REVERIFY3-20261231.md
```

- **写域内 10 条**（1 rename ＋ 1 修改 ＋ 8 删除）；**治理文书 5 件**（设计件 1 ＋ 审计件 4）按票面「沿先例入链」一并提交，**正文零改动**（均为既有未跟踪件，原样 `git add`）。
- 本回流件 1 件（`.collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1-v1.md`）。
- 原始读数留档：`.scratch/ROOTCONVERGE-T1/parity-pre.txt`、`parity-post.txt`、`readings-post.txt`（`.gitignore:28 .scratch/` 已忽略，不入链）。

## 五 守卫册读数（禁写「全绿／零红」）

| 册 | 解释器 | 施工前 | 施工后 | 结论 |
|---|---|---|---|---|
| `tests/selftest_comfy_split_parity.py` | `.venv\Scripts\python.exe` | 93 passed, 1 failed（FAILED: P1 blob pin split_gateway.py） | 93 passed, 1 failed（FAILED: 同名） | 逐字一致 |

- 本票**零 `.py`／`.bat`／`.sh`／`.json`／`.yaml` 改动**（判据 4c 空 diff 自证），故只回归 parity 一册（票面判据 5 指定册）；watchdog／safeload_probe／watchdog_heartbeat 三册不在本票判据面、本席未跑、不据此下任何回归结论。
- parity 既存红（P1 blob pin）**非本票引入、本票不处置**，归因见设计件 §3.1（`d3d749a` 改 `split_gateway.py` 4 行而钉未随滚）；修复另立票，属 `plugins/comfy_split/**` 与 parity 钉写域，不在本票闭集内。
- 跑册 `exit code` 两轮均 0（该册在失败项存在时亦返回 0，故以 `RESULT:` 行为准，不以退出码为准）。

## 六 登记

1. **归档脚本失效登记（票面指定一行）**：`migrate-mmd-models.ps1` 归档仅存历史：脚本默认目标 `gateway/models` 已失效（模型树已在仓根 `models/`），**禁再执行**。现读：`ls -d gateway/models` 失败、脚本既有入链史 `ff5f968`/`094e09f`；归档位 `.collab/evidence/migrate-mmd-models.ps1`（blob 不变）。
2. **覆盖关系登记**：`.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md` **L183** 目标树把 `tools/` 列在「不变」那一行 —— **本票撤 `tools/` 覆盖该行**；覆盖关系已由设计件 **§八** 登记（该件非规范真源；布局真源 `docs/STRUCTURE.md` 中 `tools/` 零字面登记，本票 `docs/STRUCTURE.md` 零改动）。
3. **8 件 playwright 快照处置登记**：默认路径＝**删磁盘**（票面选定；设计件 §七 的退路「`git mv` 入 `.collab/evidence/`」**未启用**）；历史可溯 `83f08d8`（`git log --oneline -- .playwright-cli` 迁前读数），链上可从父提交取回。
4. **缓存清理登记**：根级 `__pycache__/`、`.pytest_cache/` 已删（可再生；不入链、不涉任何断言；`.gitignore:24` 已覆盖 `__pycache__/`，`.pytest_cache` 仍靠自身 `.gitignore` 自忽略，本票未为它增忽略行——不属票面闭集）。
5. **写域零越界自证**：未碰 `.keys/`、`.work/`、`models/`、`.scratch/`（仅新增 `.scratch/ROOTCONVERGE-T1/` 自有读数件）、`.collab/` 既有件正文、`docs/STRUCTURE.md`、`tests/`、`MANIFEST.md`、`README.md`、`INSTALL.md`、任何 `.py`/`.bat`/`.sh`/`.json`/`.yaml`；未重启、未杀进程；未删其它未跟踪件。

## 七 提交与推送

- 提交：写域 10 条 ＋ 治理文书 5 件 ＋ 本回流件，单提交；message ＝ `struct: 仓根收敛票1——撤 .playwright-cli/ 与 tools/（两撤，零代码改动）`
- 提交 hash：**见本节末追记槽**（自指限制：承变更的提交 hash 只能在其后取得，故本件以「追记提交」把 hash 与 push 结果登记回本件；追记**只改本文件本品节**，不改任何写域件）。
- 推送：`git -c http.proxy= -c https.proxy= push origin main`（只试一次，失败即止）。

**追记槽（提交与推送后回填 · 2026-12-31 17:19 +0800）**

- **commit hash：`01ff1413b50b0ee34832d4584ad5c910e2508d6f`**（`struct: 仓根收敛票1——撤 .playwright-cli/ 与 tools/（两撤，零代码改动）`，16 条路径入链＝写域 10 ＋ 治理文书 5 ＋ 本回流件 1；`git status --porcelain` 提交后为空）
- **push 结果：成功** —— `git -c http.proxy= -c https.proxy= push origin main` ⇒ `To https://github.com/petercham/token-ledger-proxy.git` `bd1431d..01ff141  main -> main`，exit 0（一次即成，未重试）
- **`git status -sb`（推后）：`## main...origin/main`**（ahead/behind 清零，无 `[ahead n]` 后缀）；**`git status --porcelain`：空**（工作树 clean，含 `.collab/` 面亦无未跟踪件）
- 追记说明：本槽由**追记提交**回填（自指限制），追记只改本文件本节，不改任何写域件；追记提交 hash 见 `git log --oneline -- .collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1-v1.md`（该件有两条历史：承变更的 `01ff141` ＋ 本条追记）。

## 八 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部数字为本仓命令现读复算；按义务面如实登记缺槽行例外——内部工程回流件，不外发、不引用外部契约主张。

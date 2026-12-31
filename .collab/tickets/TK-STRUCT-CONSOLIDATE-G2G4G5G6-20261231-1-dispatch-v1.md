# TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1 施工票（G-2/G-4/G-5/G-6 四票合并）

- 派单：主理人 · 2026-12-31
- 设计依据：`.collab/architect/G-2-G-4-G-5-G-6-consolidation-design-20261231.md`（406 行，含订正记录）
- 设计盲审：`.collab/audits/QA-G-2-G-4-G-5-G-6-CONSOLIDATION-DESIGN-20261231.md`（FAIL-带必改 6 条，已订正）
- 设计复验：`.collab/audits/QA-G-2-G-4-G-5-G-6-DESIGN-REVERIFY-20261231.md`（`G2-G4-G5-G6-DESIGN-REVERIFY: PASS`，6 条必改全部闭合）
- 用户裁定（2026-12-31）：G-4 合并为 audits/designs/intake；G-5 architect/ 只留设计/裁定/ADR/评估；G-6 v9/v3 终版；G-2 eval 正式资产入链。
- 基线：HEAD `d3d749a`（G-13 已闭环）。

## 一 任务（照设计件 §二 逐项执行，映射表为施工唯一依据）

### 1. A-0 盘点门（施工第一步，差额即停手报）
施工前现读复核：`.collab/audit/` 5（0T/5U）、`audits/` 232T、`.collab/design/` 3（0T/3U）、`designs/` 2T、`.collab/inbox/` 64（61T/3U）、`intake/` 13T、`.collab/architect/` 100 件（99 射程＋设计件本身，64T/36U）、`outbox/` 90（73T/17U）、`eval/` 59（0T）。audits 未跟踪现读可能为 78（含盲审审计件落盘 1 件，复验件已登记）——A-0 门按"已跟踪数"核，77/78 未跟踪差额不阻施工（存量不入本票射程）；已跟踪数与设计件不符即停手报。

### 2. G-4 三组合并（72 件）
- 已跟踪件 `git mv`、未跟踪件 `mv`＋`git add` 入链；目标路径＝新目录内同名直迁（同名冲突已证为空集）。
- audit/ 5 件 → audits/；design/ 3 件 → designs/；inbox/ 64 件 → intake/（git mv 61 件、git add 3 件）。
- 合并后旧三目录空 → 显式 `rmdir`（磁盘零文件验收）。

### 3. G-5 architect/ 分面（99 件射程＋设计件本身 1 件）
- 照设计件 §2.2 逐件表：留位 37 件（21T＋16U）原地不动（未跟踪留位件随本票 `git add` 入链）；迁出 62 件（43T＋19U）按表目标目录迁移——decisions/ 17、audits/ 17、returns/ 26、tickets/ 2（已跟踪 `git mv`、未跟踪 `mv`＋`git add`）。
- 迁入一律平面层（`.collab/returns/`、`.collab/tickets/` 平面，非 `returns/architect/`、`returns/engineer/`、`tickets/drafts/` 子目录）。
- 设计件本身 `G-2-G-4-G-5-G-6-consolidation-design-20261231.md` 随本票 `git add` 入链留位 architect/。
- 回流件登记旧址→新址映射表（99 件）。

### 4. G-6 outbox 收口索引件
- 新建 `.collab/outbox/INDEX.md`：终版指针 ISSUE12 v9、PLATFORM-DEFECT v3（以**文件名**为准，注记 v9 标题行误载"v6"遗留）；已外发版本登记"无"（16 件内 `已外发` 零命中、状态头均为未发）；FOR-POST 变体 4 枚标注"投稿变体，非正式版"保留原名；v1–v8 旧版保留不删；outbox 余 1 件未跟踪 `EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md` 登记"不入本票射程"。
- 16 件 ISSUE12/PLATFORM-DEFECT 随本票 `git add` 入链（全未跟踪）。

### 5. G-2 eval 入链
- `.gitignore` 在 `*.log` 行后补 `!eval/flux-bench/runs/*.log` 例外行（紧邻 `*.log` 行后，保留两枚日志入链）。
- `git add eval/` 入链 56 件（59 减 3 枚 `__pycache__/*.pyc`，pyc 被忽略不入链）。
- 新建 `eval/README.md`（仓级收口说明，不重复 `flux-bench/README.md`）：测评目的、flux-bench 结构、复现命令（`run_bench.py` 1101 生成 / `score.py` 8787 VLM 裁判）、结果口径（flux3 不接 upsampler、本地 30B 非人工标注）。
- `docs/STRUCTURE.md` 补登记 2 处：§二保留现位区枚举追加 `eval/`、§五补一行（不入六区枚举、不计白名单十一件）。

## 二 写域闭集（设计件 §三 原文，越界即停手报）

| 类别 | 文件集 |
|---|---|
| `git mv` | G-4：inbox 61 件 → intake/；G-5：architect/ 迁出 43 件 → decisions/audits/returns/tickets |
| `mv`＋`git add` | G-4：audit 5＋design 3＋inbox 3（11 件）；G-5：迁出 19 件＋留位 16 件＋设计件本身 1 件；G-6：outbox 16 件 |
| `git add` | eval/ 56 件 |
| 新建 | `.collab/outbox/INDEX.md`、`eval/README.md` |
| 行级改动 | `.gitignore`（`!eval/flux-bench/runs/*.log` 例外行）、`docs/STRUCTURE.md`（2 处 eval 登记） |
| 协作面 | 设计件、盲审件、复验件、施工票面、回流件（随提交席入链） |
| **禁改** | 全部代码域（gateway/、plugins/、tests/）、docs/ 余下、.archive/、models/、仓根其余文件；audits/ 77（78）枚未跟踪存量不入链；旧三目录内任何件除映射表外不得多迁 |

## 三 自测（施工席收尾必跑，输出落 `.scratch/CONSOLIDATE-20261231/selfcheck.txt`）

1. 旧三目录（`.collab/audit/`、`.collab/design/`、`.collab/inbox/`）磁盘零文件。
2. `git ls-files .collab/audits/ | wc -l` == 254（232+22）；designs == 5；intake == 77。
3. `ls .collab/architect/ | wc -l` == 37（留位）；留位前缀 grep 判据（设计件 §四 A-3）通过。
4. `git ls-files .collab/decisions/ | wc -l` == 39；returns == 168；tickets == 123。
5. INDEX.md 终版指针 grep：v9、v3 在位、"已外发"登记为"无"。
6. `git ls-files eval/ | wc -l` == 56；`eval/README.md` 在位；`.gitignore` 例外行在位、两枚 .log 已跟踪。
7. 白名单机检 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort` 恰 11 行。
8. 正文零改：`git diff --cached --numstat` 仅 `.gitignore`（+1）与 `docs/STRUCTURE.md`（2 处登记）有内容改动，其余全 rename/add；rename 相似度 100% 抽检。
9. `git status` 暂存集恰等于写域（计数以 §二 集合相加为准，施工席在回流件列出总件数）。

## 四 交付

- 回流件：`.collab/returns/TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1-ENGINEER-RETURN.md`，含：A-0 盘点复核结果、逐组施工记录、99 件旧址→新址映射表、自测原始输出指针、暂存集计数核对。
- **不提交 git**（提交由主理人另派提交席收口）；零代码改动、零服务重启；不接触凭据。

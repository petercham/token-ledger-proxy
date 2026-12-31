# QA 独立验收：票 5 archive → .archive（TK-STRUCT-ARCHIVE-DOT-20261230-1）

ARCHIVE-DOT-QA: FAIL-带必改

- 验收席：archive-dot-qa（未参与施工，新鲜眼光复验）
- 被验提交：`424a9fa`（基线 `014da14`，HEAD 现行）
- 依据：派单 `.collab/tickets/TK-STRUCT-ARCHIVE-DOT-20261230-1-dispatch-v1.md`、票面 `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` L358-415、工程回执 `.collab/returns/TK-STRUCT-ARCHIVE-DOT-20261230.md`（只作起点，全部亲手复核）

## 逐项判定

| # | 验收项 | 判定 | 实测证据（亲手复跑） |
|---|---|---|---|
| 1 | `git log --follow --oneline .archive/config-bak/config.json.pre-termdom-20261215 \| head -5` 输出非空（票面 L404-405 历史连续性） | **不通过** | 新路径 follow 输出为空（exit 0，零行）；`git show -M --name-status 424a9fa` 显示 30 件全部为 `D`，无 `R100` rename 记录。判读见 §验收 #1 独立判读 |
| 2 | `git ls-files .archive \| wc -l` = 0；`test -d .archive/config-bak && test ! -d archive` | 通过 | 0；`.archive/config-bak` 在位，`archive/` 不存在；`git ls-files archive` = 0 |
| 3 | `git grep -n 'archive[/\\]' -- '*.py'` 零命中 | 通过 | 零命中（exit 1） |
| 4 | `git status --porcelain` 无 archive/.archive 残留 | 通过 | 无 `.archive/` 或 `archive/` 待提交条目；仅余 `.collab/` 他席未跟踪文档件（非本票射程） |
| 5 | 提交射程：只动 `.gitignore` + MANIFEST.md + 30 件摘索引登记，无代码/配置/测试改动 | 通过 | `git show --stat 424a9fa`：32 files changed = `.gitignore`（+2）+ `MANIFEST.md`（+1/-1）+ 30 件 `archive/` 删除登记；无文件内容编辑 |
| 6 | 三步顺序证据：30 件非「直接删旧路径新建空目录」假搬迁 | 通过（实质） | `git show -M` 无 rename 记录（单提交净化形态，见 #1 判读）；磁盘 `.archive/` 44 件（=30 已跟踪 + 14 未跟踪忽略），`find .archive -type f` = 44；30/30 件 `git hash-object --path=<旧路径>` 对 `HEAD~1` blob 全一致（亲手全量复算，mismatches=0） |
| 7 | `.gitignore` 含 `.archive/` 行且 `check-ignore` 命中 | 通过 | diff：`.keys/` 行后增注释 + `.archive/`（L11）；`git check-ignore -v` 已跟踪摘除件与未跟踪 `.bak-*` 两件均命中 `.gitignore:11` |
| 8 | MANIFEST.md 逐处判读：L812 现行改、L192/L952 历史保留 | 通过 | L812 改为 `.archive/config-bak/config.json.pre-p5reg`（现行证据引用）；改后 `grep -n 'archive/' MANIFEST.md` 仅余 L192、L952，均为描述「当时/11-12 段」历史叙述，与派单 §二-5 判别准则一致；`grep -rn 'archive/' docs` 零命中 |
| 9 | 影响面三册亲手复跑 | 通过 | 单次调用、日志重定向 `.scratch/TK5-qa-*.log`：watchdog 95 passed 0 failed（exit 0）、parity 78 passed 0 failed（exit 0）、keybook 19 passed 0 failed（exit 0）；与工程席报数一致 |
| 10 | 凭据面：19 件凭据相关备份全部不在 `git ls-files`、磁盘全部保留 | 通过 | `HEAD~1` 凭据相关跟踪件 = 19；现 `git ls-files` 残留 0；磁盘缺失无；抽查 3 件（`config.json.pre-termdom-20261215`、`auth-keys.json.pre-s2probe-20261215`、`config.json.pre-p5reg`）磁盘 hash 与 `HEAD~1` blob 一致（只比哈希，未输出内容） |

## 验收 #1 独立判读

**实测**：新路径 `git log --follow --oneline .archive/...` 为空；旧路径 `git log --follow --oneline -- archive/...` 输出非空，链为 `424a9fa` → `6bdcfd5` → `4dd3e37` → `a1ee277`。

**真因（独立结论，不采信工程席「策略 A 预期」一语带过）**：`git mv` 后若单独成提交，`.archive/` 会进入提交树，`--follow` 即可从新路径回溯旧路径历史；本票按派单 §三「不允许拆成两个提交」单提交落盘，`git mv` + `git rm --cached` 的净效果是提交树中只有旧路径 30 件删除登记（`git show -M` 全为 `D`、无 `R`），`.archive/` 从未进入任何提交树，`--follow` 无路径可追——**空输出是单提交约束的必然读数，不是施工次序错误，也不是策略 A 本身的必然属性**。

**实质影响评估**：历史链未断裂——旧路径 follow 链连续至文件首次入册，磁盘内容 30/30 与 `HEAD~1` blob 哈希一致（零删除、零编辑实证）。但票面验收 #1 字面命令在单提交方案下必然失败，票面验收口径与派单单提交约束存在内在冲突。

## 必补项

1. **票面验收口径修订**（落点：票面 L401-411 验收命令，非施工返工）：验收 #1 改用旧路径 `git log --follow --oneline -- archive/config-bak/config.json.pre-termdom-20261215` 验历史连续性，并标注「单提交摘索引方案下新路径 follow 必为空、非缺陷」；或由主理人裁定后续同型票是否放开拆提交以保留 rename follow 链。施工实体无返工项，本提交可维持在 HEAD。

## 结论

施工实体（射程、零删除、内容哈希、跟踪摘除、gitignore、MANIFEST 判读、三册影响面、凭据面）全部达标；唯一不通过为验收 #1 字面命令，其失败源于票面口径与派单单提交约束冲突，必补项落在票面验收命令修订。无代码/配置改动、无凭据明文输出、无 8080/看门狗触碰、无残留进程。

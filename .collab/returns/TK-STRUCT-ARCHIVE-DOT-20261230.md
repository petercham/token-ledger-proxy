# 回流件：票 5 archive → .archive（TK-STRUCT-ARCHIVE-DOT-20261230-1）

类型：**完成**
席位：software-team-engineer（archive-dot-eng，一票一新鲜实例）
提交：`424a9fa`（单提交，基线 HEAD `014da14`）
日期：2026-12-30

## 一、施工前基线复算（实测 vs 票面/派单）

| 项 | 实测 | 票面/派单 | 出入说明 |
|---|---|---|---|
| HEAD | `014da14` | `014da14` | 一致 |
| `git ls-files archive` | 30 | 30 | 一致 |
| `git ls-files --others -i --exclude-standard archive` | **14** | 票面 13 / 派单 14 | 票面差 1 件——第 14 件为 `config.json.bak-20261230-predatadissolve`（票 3 搬迁当日新落盘），派单已预告「复算为准」，以实测 14 为准 |
| `find archive -type f` | 44 | 44 | 一致（30 + 14） |
| 目录结构 | 仅 `archive/` + `archive/config-bak/` | 同 | 一致 |
| `.archive/` 施工前存在 | 否 | 否 | 一致（先摘索引禁令适用） |
| `git grep 'archive[/\\]' -- '*.py'` | 零命中 | 零命中 | 一致 |
| `docs/` 搜 `archive/` | 零命中 | 零命中 | 一致 |

19 件凭据相关处置核对（只比文件名，未读内容）：
- 6 凭据备份件全部在已跟踪清单内 ✓（auth-keys.json.pre-fp-migration-20261214 / pre-s2probe-20261215 / pre-stratafp-20261215；facade_keys.json.pre-s2probe-20261215 / pre-stratafp-20261215 / retired-20261216）
- 13 件 `config.json.pre-*` 全部在已跟踪清单内 ✓（pre-bplan-s2 / pre-ctkeys-roll / pre-guardroll / pre-launchpath-fix / pre-legpathfix / pre-meterexit-open / pre-obsface-roll / pre-p5reg / pre-subtoken / pre-termdom / pre-termdom-c2 / pre-windowless / pre-wintitle）
- 全部 19 件随 `git rm --cached -r .archive` 一并摘索引（30 件摘除射程内），未按 v1「7 件」清单施工；凭据内容只做存在性/跟踪状态校验，未输出任何 key 明文或 token 键值。

## 二、三步顺序执行证据（提交内已执行，顺序不可颠倒）

1. `git mv archive .archive` → `find .archive -type f` = 44；`test -d .archive/config-bak` 通过；`test ! -d archive` 通过。
2. `git rm --cached -r .archive` → 摘 30 件（git 输出 30 行 `rm '.archive/...'`）；摘后 `git ls-files .archive | wc -l` = 0；磁盘 `find .archive -type f` 仍 44（零删除）。
3. `.gitignore` 增行（`.keys/` 行后，L10-11）：注释「票 5：.archive/ 整体 gitignore（策略默认值 A）」+ `.archive/`。`git check-ignore -v` 两样证实（已跟踪摘除件与未跟踪 `.bak-*` 均命中 L11）。

内容零损硬证：30/30 件以 `git hash-object --path=<旧路径>` 对 `HEAD~1` blob 哈希逐一比对，mismatches=0。注：`git show` 与磁盘字节直比有 21 件差，根因为 `core.autocrlf=true` 的 CRLF→LF 提交归一化（`git show` 出 LF、磁盘存 CRLF，行数 345=345、去 CR 后逐字节相同），非内容编辑。

## 三、MANIFEST.md 现行表述逐处判读

| 位置 | 判读 | 处置 |
|---|---|---|
| L192（§2.8 2026-11-16 轮） | 历史叙述段：描述 11-12 段不存在的 `archive/` 回滚件说法被更正的事实记录 | 保留原文 |
| L812（§2.54 TK-UNIGW-LLMPROBE-20261214-1） | 现行证据引用：指向仍在用的备份件 `config.json.pre-p5reg` 作直证 | 改为 `.archive/config-bak/config.json.pre-p5reg` |
| L952（§2.66 TK-OPS-SEATLIVE-20261219-1） | 历史叙述段：记录 27bbf23 载荷时「备份三枚入册 archive/config-bak/」的当时动作 | 保留原文 |

复核：改后 `grep -n 'archive/' MANIFEST.md` 仅余 L192、L952 两处历史叙述；`grep -rn 'archive/' docs` 零命中。

## 四、验收命令实跑（票面 L401-411 + 派单 §二-6，提交后复跑）

- `git log --follow --oneline .archive/config-bak/config.json.pre-termdom-20261215`：新路径为空——策略 A 预期行为（`.archive/` 从未进提交历史，删除提交无 rename 目标）；以旧路径复跑 `git log --follow --oneline -- archive/config-bak/config.json.pre-termdom-20261215 | head -5` 输出非空（`424a9fa` → `6bdcfd5` → `4dd3e37` → `a1ee277`），历史链连续。
- `git ls-files .archive | wc -l` = **0**；`test -d .archive/config-bak && test ! -d archive` 通过。
- `git grep -n 'archive[/\\]' -- '*.py'` 零命中。
- `git status --porcelain` 无 `.archive/` / `archive/` 待提交残留（仅余仓内既有未跟踪 `.collab/architect/` 等他席文档件，非本票射程；跟踪面零修改）。
- 磁盘 `.archive/` 44 件保留。

## 五、影响面复跑（代码零改动，单次调用，日志 `.scratch/TK5/full.log`）

- `tests/selftest_watchdog.py`：95 passed, 0 failed（exit 0）
- `tests/selftest_comfy_split_parity.py`：78 passed, 0 failed（exit 0）
- `tests/selftest_keybook_tool.py`：19 passed, 0 failed（exit 0）

全绿，无红册，无需与票 4 基线归因。

## 六、射程自证与待拍项

- 提交 `424a9fa`：32 files changed（30 件 `archive/` 删除登记 + `.gitignore` + `MANIFEST.md`），无代码、配置、测试文件改动；`.collab/` 历史件未回改（118 次引用记此）。
- 未碰 8080/看门狗进程，未发真实 LLM 请求，无后台守护进程残留。
- 待拍项：无（策略已收敛为默认值 A，无人类闸）。

# 派单：票 5 archive → .archive（TK-STRUCT-ARCHIVE-DOT-20261230-1）

席位：software-team-engineer（一票一新鲜实例）
票面：`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` L358-415（已 QA 终审 PASS）
现场基线（主理人 2026-12-30 实测）：HEAD `014da14`（票 3 已闭环）；`git ls-files archive` 30 件；`git ls-files --others -i --exclude-standard archive` **14 件**（票面写 13，差 1 件——施工前现读复算，以实测为准）；磁盘 `find archive -type f` 44 件；目录仅 `archive/` + `archive/config-bak/`；代码面 `git grep 'archive[/\\]' -- '*.py'` 零命中；MANIFEST.md 3 处现行引用（L192、L812、L952）。

## 一、红线

1. **顺序不可颠倒**：先 `git mv archive .archive` → 再 `git rm --cached -r .archive` 摘索引 → 最后增 `.gitignore` 行。施工前 `archive/` 仍在、`.archive/` 不存在，**不得先摘索引**（先摘索引会摘掉不存在路径、30 件脱离跟踪链断裂）。
2. **零删除**：`archive/` 内文件内容一律不编辑、不删除；19 件凭据相关备份件（6 凭据备份 + 13 `config.json.pre-*`，其中 11 含 `key_snapshot_token` 键）全部随摘索引处置，**禁止按 v1「7 件」清单施工**（会漏摘 11 件含 token 键备份）。未跟踪 `.bak-*` 磁盘件随 `.archive/` 整体 gitignore，磁盘保留。
3. **射程闭集**：除 `.gitignore`、MANIFEST.md 现行表述同步外，不得改任何代码、配置、测试文件。`docs/` 搜无 `archive/` 引用（实测为空）——若施工时现读发现新命中，只同步现行表述、不回改历史叙述段（历史段引用属记录事实，判别准则：描述「当前存放于 archive/」的改，描述「当时备份到 archive/」的留）。
4. `.collab/` 历史件 118 次引用不回改，记回流件。
5. 不碰 8080/看门狗进程；不发真实 LLM 请求；凭据备份件内容只许程序内校验存在性/跟踪状态，禁止输出 key 明文与 token 键值。
6. 自测纪律：单次调用、输出重定向单日志；禁止起后台守护进程；每批收尾清查残留进程。

## 二、施工清单

1. 施工前复算基线：`git ls-files archive | wc -l`、`git ls-files --others -i --exclude-standard archive | wc -l`、`find archive -type f | wc -l`、凭据相关 19 件逐名核对在跟踪清单内（只比文件名，不读内容）；把实测值写进回执（与票面 30/13/44 的出入逐条说明）。
2. `git mv archive .archive`（保历史）。
3. `git rm --cached -r .archive`（摘 30 件，磁盘保留）；核 `git ls-files .archive | wc -l` = 0。
4. `.gitignore` 增 `.archive/` 行（位置：`.keys/` 行附近，附注释「票 5：.archive/ 整体 gitignore（策略默认值 A）」）。
5. MANIFEST.md 现行表述同步：L192、L812、L952 三处 `archive/` → `.archive/`（逐处判读是否现行表述；历史叙述段保留并在回执说明）；搜 `grep -rn 'archive/' docs MANIFEST.md` 复核无现行遗漏。
6. 验收命令逐条实跑（票面 L401-411）：
   - `git log --follow --oneline .archive/config-bak/config.json.pre-termdom-20261215 | head -5`（历史连续性，输出非空）
   - `git ls-files .archive | wc -l` = 0；`test -d .archive/config-bak && test ! -d archive`
   - `git grep -n 'archive[/\\]' -- '*.py'` 零命中
   - `git status --porcelain` 无 `.archive/` 内文件待提交残留（摘索引后工作区应干净，`archive/` 与 `.archive/` 均不出现在未跟踪清单）
7. 影响面复跑：本票代码零改动，只跑路径相关册 `tests/selftest_watchdog.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_keybook_tool.py`（单次调用、日志重定向 `.scratch/TK5/full.log`）；预期全绿，红册须与票 4 基线逐册归因。

## 三、交付

- 单提交：`maint(struct): archive 点化 .archive（整体 gitignore、凭据备份摘索引零删除）(TK-STRUCT-ARCHIVE-DOT-20261230-1)`。若 `git rm --cached` 后 `.gitignore` 改动与 `git mv` 在同一提交，说明顺序在提交内已执行（提交消息注明三步顺序）；不允许拆成两个提交。
- 回执：`.collab/returns/TK-STRUCT-ARCHIVE-DOT-20261230.md`：基线复算（实测 vs 票面差值说明）、三步顺序执行证据、19 件处置核对、MANIFEST 逐处判读、验收命令实跑输出摘要、影响面册结果。
- 完成后 SendMessage 回主理人：只给结论 + 提交哈希 + 回执路径 + 待拍项。不回贴全文。

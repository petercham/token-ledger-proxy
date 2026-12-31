ROOT-CONVERGE-T1-QA: PASS

# 票 1 独立验收（仓根收敛·两撤）TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1

- 验收席：QA（rootconverge-t1-qa · 沈得严）· 一票一新鲜实例
- 票：`TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1`（底稿 `.collab/architect/ROOT-CONVERGE-20261231.md` §六 票 1 · L273-287）
- 基线：`bd1431d35d0ae3864f2ae0a1872de23c76b99100`（票面基线 HEAD）
- 现读 HEAD（本件落盘前）：`2e27247362003dfff15264bcf2ade86f1fd6b585`＝承变更提交 `01ff1413b50b0ee34832d4584ad5c910e2508d6f` ＋ 追记提交 `2e27247`
- 被验件：`01ff141`（16 路径）＋ `2e27247`（回流件追记 1 路径）；线索件 `.collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1-v1.md`（**只作线索，读数全部由本席现读现跑复算**）
- 口径依据：`.collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`／`…-REVERIFY-20261231.md`／`…-REVERIFY2-20261231.md`／`…-REVERIFY3-20261231.md`（`PASS`，设计件 449 行）
- 全程只读：未改码、未改配置、未重启、未杀进程、未提交、未建任何临时文件；唯一写入＝本件（`.collab/audits/`＝本席授权写域）
- **终判：PASS（必改 0 条 · 观察 5 条 · 口径偏差 2 条均判「可接受（口径偏差）」）**

---

## 一 写域闭集核对（`git show` 实读，16 路径逐条对位）

`git show --name-status --format="" 01ff141`（**16 行**）：

| 类 | 路径 | 状态 | 闭集判 |
|---|---|---|---|
| 治理文书 | `.collab/architect/ROOT-CONVERGE-20261231.md` | `A` | 在闭集（票面允许「治理文书 5 件入链」） |
| 治理文书 | `.collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md` | `A` | 同上 |
| 治理文书 | `.collab/audits/QA-ROOT-CONVERGE-REVERIFY-20261231.md` | `A` | 同上 |
| 治理文书 | `.collab/audits/QA-ROOT-CONVERGE-REVERIFY2-20261231.md` | `A` | 同上 |
| 治理文书 | `.collab/audits/QA-ROOT-CONVERGE-REVERIFY3-20261231.md` | `A` | 同上 |
| 写域·rename | `tools/migrate-mmd-models.ps1` → `.collab/evidence/migrate-mmd-models.ps1`（**`R100`**） | `R100` | 在闭集（票面 `git mv` 唯一件） |
| 写域·回流件 | `.collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1-v1.md` | `A` | 在闭集（回流件 1 件） |
| 写域·gitignore | `.gitignore` | `M` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T04-46-35-572Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-15-54-090Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-15-58-621Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-20-13-883Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-20-43-539Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-30-24-309Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-30-31-339Z.yml` | `D` | 在闭集 |
| 写域·删除 | `.playwright-cli/page-2026-12-15T05-31-21-003Z.yml` | `D` | 在闭集 |

- 合账：8 `D` ＋ 1 `R100` ＋ 1 `M` ＋ 6 `A`（治理 5 ＋ 回流 1）＝ **16 路径**，与 `git show --stat 01ff141`「16 files changed, 1115 insertions(+), 834 deletions(-)」同值。
- **越界面扫（逐条空证）**：
  - `git diff bd1431d..HEAD --stat -- gateway plugins tests docs reporting monitor models config.json config.json.example` → **空**（代码域／文档域／配置域零改动）。
  - `git diff bd1431d..HEAD --name-status --diff-filter=MD -- .collab` → **空**（`.collab/` **既有件零改动**；6 枚 `.collab/` 路径全为 `A` 新增，无 `M`／`D`）。
  - 追记提交 `2e27247`：`git show --name-status 2e27247` ＝ **1 路径** `M .collab/returns/engineer/RTN-…-v1.md`（5 插入／4 删除）；`git show 2e27247` 逐行读：**只改 §七「追记槽」块**（槽标题加时点 ＋ 3 行「待回填」→ 实值 ＋ 1 行追记说明），§一–§六、§八**零改动**；不改任何写域件（与 `01ff141` 写域面零交叉）。合闭集。
  - 其它未跟踪面：`git status --porcelain` **空**；`git status -sb` ＝ `## main...origin/main`（**ahead/behind 清零**）。`git rev-parse origin/main` ＝ `2e27247…` ＝ HEAD；`git ls-remote origin refs/heads/main` ＝ `2e27247…`（**远端已到 HEAD**）。

---

## 二 判据 1（`.playwright-cli` 撤 ＋ 忽略规则）

| 项 | 本席现读 | 判 |
|---|---|---|
| `git ls-files .playwright-cli` | **空（0 行）** | 过 |
| 基线在册数对照 | `git ls-tree -r --name-only bd1431d .playwright-cli \| wc -l` ＝ **8**（恰为所删 8 件；全史 `git log --all --name-only -- .playwright-cli \| sort -u` 亦仅此 8 名，**`console-*.log` 从未入过链** ⇒ `rm -rf` 整目录只清未跟踪/被忽略物，无跟踪面损失） | 过 |
| `.gitignore` 新行形制 | `git diff bd1431d..01ff141 -- .gitignore` ＝ `+3` 行（空行＋注释行＋规则行）；`--numstat` ＝ **`3  0  .gitignore`**；现读位置：**L41** 注释 `# playwright-cli tool output — never commit (TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1)`、**L42** 规则 `/.playwright-cli/` | 过（与票面「新增一行 `/.playwright-cli/`＋附一行注释」同形） |
| `git check-ignore -v .playwright-cli/`（**目录形**） | 命中 `.gitignore:42:/.playwright-cli/	.playwright-cli/`，**rc=0** | 过 |
| `git check-ignore -v .playwright-cli/page-x.yml`（**子路径形**） | 命中 `.gitignore:42:/.playwright-cli/	.playwright-cli/page-x.yml`，**rc=0** | 过 |
| `git check-ignore -v .playwright-cli`（**bare 形**） | **无输出，rc=1**——复现施工席所报 | 见 **O-1 裁定** |
| 副作用扫 | `git ls-files \| git check-ignore --stdin \| wc -l` ＝ **0**（**无任何已跟踪件被新规则误伤**）；`.gitignore` 内 `!` 反悔规则仅 L19／L21（与本规则无关，无覆盖冲突） | 过 |
| 复活路径（只读判断，不建文件） | 规则带尾斜杠＝**仅匹配目录**；本仓 playwright-cli 产物落 `<cwd>/.playwright-cli/`（目录＋其下文件）⇒ 目录形与子路径形均命中 `:42`（上两行实测）＝ **下次产出不会被 `git add .` 卷进链**，防复犯目的达成 | 过 |
| 历史可溯 | `git log --oneline -- .playwright-cli` → `01ff141`（删）／`83f08d8`（引入）；8 件内容可从 `bd1431d` 取回 | 过 |

---

## 三 判据 2（`tools/` 撤 · rename 保 blob）

| 项 | 本席现读 | 判 |
|---|---|---|
| `git ls-files tools` | **空（0 行）** | 过 |
| 磁盘 `ls -1A tools` | `ls: cannot access 'tools': No such file or directory`（**目录不存在**，`rmdir` 已落） | 过 |
| 归档位在位 | `.collab/evidence/migrate-mmd-models.ps1` 存在（11025 字节，mtime 2026-12-22 23:58）；`sha256` ＝ `1349753bbb3ba10cdd2f273cd04b40fc76ecfc65a464b7a1b6fcb585ab441bef` | 过 |
| blob 恒等 | `git rev-parse bd1431d:tools/migrate-mmd-models.ps1` ＝ **`fab26864538dc3b5ad5b43b45a926c20cf34138b`**；`git rev-parse HEAD:.collab/evidence/migrate-mmd-models.ps1` ＝ **同值**；`git ls-tree HEAD .collab/evidence/` 该件行 ＝ `100644 blob fab2686…` | 过 |
| 零字节改动 | `git diff bd1431d:tools/migrate-mmd-models.ps1 HEAD:.collab/evidence/migrate-mmd-models.ps1 --stat` → **空**；`git show 01ff141 --name-status` 该行 **`R100`**；`git show --stat 01ff141` 该行 `{tools => .collab/evidence}/migrate-mmd-models.ps1 \| 0` | 过 |
| 旧路径口径验（G-13 教训） | `git diff bd1431d..HEAD --name-status -- tools` → `D	tools/migrate-mmd-models.ps1`——**这条是 pathspec 截断的结果，不是 rename 丢失**：pathspec 限 `tools` 时新端在 `.collab/` 被滤掉，配对不可能成立。rename 事实由**全域**读数承载（`git show --name-status 01ff141` 的 `R100` ＋ blob 恒等）。**登记为 O-3（判据口径注记）**，非工程席必改 | 过（口径注记） |

---

## 四 判据 3（仓根受管文件恰集）

- `git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l` ＝ **11**，逐名现读：`.gitignore`／`CHANGELOG.md`／`INSTALL.md`／`MANIFEST.md`／`README.md`／`bootstrap.py`／`requirements.txt`／`start-daily-report.bat`／`start-proxy.bat`／`start.bat`／`start.sh`。
- 含 `config.json.example` 的根级受管总数 ＝ `git ls-files | grep -v / | wc -l` ＝ **12**（与回流件「受版本管理根文件仍 12 件（判据 3 口径 11）」同值）。
- 磁盘根级盘点：`ls -1A | wc -l` ＝ **35**；其中目录 **20** 个（`.archive` `.collab` `.git` `.keys` `.scratch` `.venv` `.work` `.workbuddy` `config-examples` `docs` `eval` `gateway` `legacy` `logs` `models` `monitor` `plugins` `reporting` `service-examples` `tests`）。**无 `tools`、无 `.playwright-cli`**。与回流件「35 条／目录 20 个」逐值一致。
- **判据 3 过。**

---

## 五 判据 4（索引口径）与偏差②

现时已提交，`git status --porcelain` 为空（**空是对的**，非判据失效）；本席以 commit 实体复算索引口径：

| 复算命令 | 读数 |
|---|---|
| `git show --name-status --format="" 01ff141` | 16 行（8 D＋1 R100＋1 M＋6 A） |
| `git show --stat 01ff141` | 16 files changed, 1115 insertions(+), 834 deletions(-) |
| `git diff bd1431d..01ff141 --numstat -- .gitignore` | `3  0  .gitignore`（＝空行＋注释＋规则，**与 expected 同值**） |
| `git diff --name-status bd1431d..HEAD -- ':!.collab/'`（复现施工席 4a 的 pathspec 形） | **10 行**：`M .gitignore` ＋ 8 `D .playwright-cli/page-…yml` ＋ **`D tools/migrate-mmd-models.ps1`** |
| `git diff bd1431d..HEAD --stat -- ':!.collab/'` | 10 路径（**用于票面「期望 10 行」对表：行数 10 成立**） |

- **偏差②复现成功且成因可证**：pathspec `':!.collab/'` 过滤掉 rename 新端（在 `.collab/` 下），旧端遂落回 `D`。**行数 10 与票面期望同值**；rename 事实由 `git diff --cached --name-status`（施工时）与本席现读 `git show --name-status 01ff141` 的 **`R100`** 承载。
- **裁定：可接受（口径偏差）**。理由：(1) 判据 4 的目的是「索引口径下写域改动条数恰为 10」，行数达值；(2) rename 事实不借该字形而失证——commit 实体里 `R100`＋blob `fab2686` 恒等为机械硬证；(3) 偏差方向是「显示形退化」而非「掩盖改动」（若真为 `D`，则 `.collab/evidence/migrate-mmd-models.ps1` 应为 `A` 新增且内容不等，现读恰为 `R100`＋同 blob，排除）。**建议**：后续复验/审计的判据 4 形制改「`git status --porcelain`（不排除 `.collab/`）取 R 行，或 `git diff --cached --name-status` 取 R100 行」，避免再被 pathspec 拆端误导（属判据口径修订，非工程席必改）。

---

## 六 判据 5（守卫册 · 与基线对表）

**两解释器分列现跑（本席本轮自跑，不引回流件读数）**：

| 解释器 | `RESULT:` 行 | `FAILED:` 行 | `^  PASS` 行数 | `^  FAIL` 行数 | exit |
|---|---|---|---|---|---|
| `.venv\Scripts\python.exe tests/selftest_comfy_split_parity.py` | **`RESULT: 93 passed, 1 failed`** | **`FAILED: P1 blob pin split_gateway.py`** | **97** | **2**（1 真 FAIL 记录 ＋ 1 `FAILED:` 汇总行） | 0 |
| `C:\ProgramData\anaconda3\python.exe tests/selftest_comfy_split_parity.py` | **`RESULT: 93 passed, 1 failed`** | 同名 | **97** | **2** | 0 |

- 两解释器读数**逐项一致**；两轮文本 diff 仅 **3 行**随机临时目录名不同（P3c 1 行、P5 2 行＝`C:\Users\…\Temp\parity_comfy_split_<rnd>` 与 `…_p5_<rnd>`），断言结论逐项相同。与回流件所报（93/1、同名、97/2、diff 3 处）**逐值吻合**。
- **基线对表（本席独立复算，非引用回流件）**：红项钉值现读 `tests/selftest_comfy_split_parity.py:960` ＝ `46ef4c7a75cf88b15d5647375f0445404d28c11f`；`git rev-parse bd1431d:plugins/comfy_split/split_gateway.py` ＝ **`7c0313b33b03ece500e1d2a82a669c7f779c6c8d`**，`git rev-parse HEAD:plugins/comfy_split/split_gateway.py` ＝ **同值**（本票零 `plugins/`／`tests/` 改动，判据 4c 空 diff 自证）⇒ **该红在基线与 HEAD 两侧同态，本票未新增红**。
- **不得写「全绿／零红」**：本席据实写「`93 passed, 1 failed`（`RESULT` 行口径）／逐行计数 97 PASS＋1 FAIL 记录」，不改写、不淡化。
- **判据 5 过（与基线对表一致＝不新增红）**。另见 **O-4**（`RESULT` 行计数少计 4 的记录口径注记，属既存测试脚本形制，非本票引入）。

---

## 七 判据 6（全仓复发 grep）

- `grep -rn "playwright-cli" --include="*.py" --include="*.bat" --include="*.md" gateway plugins docs tests reporting monitor README.md INSTALL.md` → **零命中（rc=1）**。**过**。
- 扩大面（不改判据，仅自检）：排除 `.collab/`／`.git/`／`.venv/`／`.scratch/`／`.work/`／`models/`／`logs/`／`legacy/`／`.workbuddy/`／`.keys/`／`eval/` 后全仓命中 **仅 2 行**＝`.gitignore:41`（注释）与 `.gitignore:42`（规则本体）——**除本票自己新增的忽略行外无第二处引用**。
- `docs/STRUCTURE.md` 中 `tools` **零字面**（`grep -n "tools" docs/STRUCTURE.md` 零命中）；`MANIFEST.md` 中 `migrate-mmd-models`／`tools/` **零字面** ⇒ 本票不产生文档漂移（两份文档均按票面禁改面零改动）。

---

## 八 观察（5 条，均非必改）

**O-1 口径偏差①（判据 1b bare 形 rc=1）—— 裁定「可接受（口径偏差）」**
- 复现：目录已 `rm` 后 `git check-ignore -v .playwright-cli` 无输出 rc=1；目录形／子路径形均命中 `:42`（本件 §二 实测）。
- 成因（规则语义，非施工瑕疵）：规则 `/.playwright-cli/` **带尾斜杠＝只匹配目录**；磁盘上该路径已不存在，git 视其为普通文件路径，规则不命中。若要让 bare 形恒命中，须去掉尾斜杠（`/.playwright-cli`）——**那属改票面写域闭集**，工程席无此权限，其「未擅改形制」的处理**正确**。
- 保护面结论：**在位**（目录形＋子路径形实测命中；`git ls-files | git check-ignore --stdin` ＝ 0 无跟踪件误伤）。
- 建议（口径修订，交主理人随票带走）：今后复验/审计的判据 1 第二半**固定写「目录形 `… .playwright-cli/` 或子路径形 `… .playwright-cli/page-x.yml` 命中 `.gitignore:42`」**，勿再用 bare 形。

**O-2 口径偏差②（判据 4a pathspec 拆 rename 呈 `D`）—— 裁定「可接受（口径偏差）」**（论证见 §五）

**O-3 旧路径验 rename 的 pathspec 陷阱（口径注记）**
- `git diff bd1431d..HEAD --name-status -- tools` 返回 `D`，**不可据以判「rename 丢失」**：pathspec 限域后新端被滤，配对不成立。正确验法＝**全域** `git show --name-status <commit>` 取 `R100` ＋ blob 恒等（本席按此判过）。建议把这条写进后续结构类票的验收口径模板。

**O-4 parity 册 `RESULT` 行计数少计 4（**既存**测试脚本形制，非本票引入）**
- 现读机制：`RESULT:` 行的打印在 `p6_dangling_supply_dual_pins()` 尾部（`tests/selftest_comfy_split_parity.py:1443`），而 `p7_package_markers()` 在 `main()` 里于其后调用（`:1220`）→ 4 条 P7 记录（2 枚 `__init__.py` × present/zero-import）**在 RESULT 行打印之后才记入** `PASS`。故 `RESULT: 93 passed` 实为**截断读数**，真实逐行记录 ＝ **97 PASS＋1 FAIL**（本席逐行计数实测，两解释器一致）。
- 影响面：仅读数表述口径。票 1 判据 5 的裁定值（失败项名、与基线同态、不新增红）**不受影响**；且本票 `tests/` 零改动，该形制**非本票引入**。
- 处置建议：另立观察/缺陷件归 `tests/selftest_comfy_split_parity.py`（把 RESULT 打印移到 `main()` 末尾）；今后引用 parity 读数须**同时**给「RESULT 行」与「逐行计数」两值，禁只引 `93`。

**O-5 治理文书 5 件由工程席 `git add` 入链（`A` 态）—— 合票面、留痕提示**
- 事实：`01ff141` 含 5 枚 `A`（设计件 1 ＋ 前四轮 QA 审计件 4）；均为**未跟踪件原样入链**（`A` 而非 `M`，故**未改其正文**；`.collab` 既有件 `MD` 过滤为空证）。
- 裁定：票面写域闭集明确允许「治理文书 5 件入链」，合闭集；跨席写域面因是「首次入链、零正文改动」，不构成改他席产出。
- 留痕局限（如实登记）：这些件在入库前无链上对象，**「入链字节＝各席原产字节」不可由 git 证否**，只能由回流件声明（§四「正文零改动，原样 `git add`」）＋本席抽读其结论标签自洽（前 3 枚 `FAIL-带必改`／末枚 `PASS`，与设计件三轮订正史吻合）支持。今后建议治理件由产出席自行首入链。

---

## 九 票据文本登记核对（票面指定两行 ＋ 违规表述扫）

| 核对项 | 现读落点 | 判 |
|---|---|---|
| 「`migrate-mmd-models.ps1` 归档仅存历史、**禁再执行**」 | 回流件 **§六-1**（L~68）：「`migrate-mmd-models.ps1` 归档仅存历史：脚本默认目标 `gateway/models` 已失效（模型树已在仓根 `models/`），**禁再执行**。…归档位 `.collab/evidence/migrate-mmd-models.ps1`（blob 不变）」 | 在位（含失效原因＋新落位） |
| 「覆盖 结构原则评估… **L183**」 | 回流件 **§六-2**：「`.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md` **L183** 目标树把 `tools/` 列在『不变』那一行——**本票撤 `tools/` 覆盖该行**；覆盖关系已由设计件 **§八** 登记」 | 在位 |
| 违规表述「守卫册全绿／零红」是否写入回流件或提交信息 | `grep -n "全绿\|零红\|全部通过\|all green\|ALL PASS"` 回流件 → **3 行命中，全为禁令句语境**：L31「（**禁写**「全绿／零红」，逐条给实测值）」、L44「**禁写**「全绿／零红」」（列在读数格内）、L78「## 五 守卫册读数（**禁写**「全绿／零红」）」；**无一句断言性使用**。`git log -2 --format=%B` 的提交信息 → **零命中** | 合规（禁令句引文不算违规表述） |
| 回流件读数与本席现读是否同值 | 93/1＋同名失败、97 PASS 行、2 FAIL 行、16 路径、根级 35 条/20 目录、blob `fab2686`、`.gitignore` +3 行、判据 3＝11 —— **逐值与本席现读吻合**，未见虚报 | 一致 |

---

## 十 现读留痕（本席本轮原始命令与读数）

```
git log --oneline -5                 -> 2e27247 / 01ff141 / bd1431d / f9eb73d / 9497112
git status -sb                        -> ## main...origin/main（无 ahead/behind 后缀）
git status --porcelain                -> 空
git show --name-status --format="" 01ff141 | wc -l  -> 16
git show --stat 01ff141               -> 16 files changed, 1115 insertions(+), 834 deletions(-)
git show --name-status 2e27247        -> M .collab/returns/engineer/RTN-…-v1.md（1 路径；+5/-4，只改 §七 追记槽）
git diff bd1431d..HEAD --stat -- gateway plugins tests docs reporting monitor models config.json config.json.example -> 空
git diff bd1431d..HEAD --name-status --diff-filter=MD -- .collab -> 空
git diff bd1431d..01ff141 --numstat -- .gitignore -> 3  0  .gitignore；现读 L41 注释 / L42 /.playwright-cli/
git check-ignore -v .playwright-cli/              -> .gitignore:42 命中 rc=0
git check-ignore -v .playwright-cli/page-x.yml    -> .gitignore:42 命中 rc=0
git check-ignore -v .playwright-cli               -> 无输出 rc=1（复现；O-1）
git check-ignore -v .playwright-cli/console-x.log -> .gitignore:42 命中 rc=0
git ls-files | git check-ignore --stdin | wc -l   -> 0（无跟踪件误伤）
git ls-tree -r --name-only bd1431d .playwright-cli | wc -l -> 8
git log --all --name-only -- .playwright-cli | sort -u     -> 仅 8 枚 page-*.yml（console-*.log 从未入链）
git ls-files .playwright-cli | wc -l  -> 0 ；git ls-files tools | wc -l -> 0
ls -1A tools                          -> No such file or directory
ls -1A .playwright-cli                -> No such file or directory
git rev-parse bd1431d:tools/migrate-mmd-models.ps1  -> fab26864538dc3b5ad5b43b45a926c20cf34138b
git rev-parse HEAD:.collab/evidence/migrate-mmd-models.ps1 -> fab26864538dc3b5ad5b43b45a926c20cf34138b（同值）
git diff bd1431d:…ps1 HEAD:…ps1 --stat -> 空；sha256 1349753bbb3b…bef（11025 字节）
git diff bd1431d..HEAD --name-status -- tools -> D tools/migrate-mmd-models.ps1（pathspec 截断；O-3）
git diff bd1431d..HEAD --name-status -- ':!.collab/' | wc -l -> 10（M＋8D＋D；O-2）
git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l -> 11
git ls-files | grep -v / | wc -l      -> 12
ls -1A | wc -l -> 35 ；ls -1A 目录项 -> 20
.venv python tests/selftest_comfy_split_parity.py      -> RESULT: 93 passed, 1 failed / FAILED: P1 blob pin split_gateway.py（97 PASS 行、2 FAIL 行、exit 0）
anaconda python tests/selftest_comfy_split_parity.py   -> 同值；两轮 diff 仅 3 行随机 temp 目录名
git rev-parse bd1431d:plugins/comfy_split/split_gateway.py -> 7c0313b3…；HEAD 同值；钉值 46ef4c7a…（:960）不等＝既存红同态
grep -rn "playwright-cli" --include=*.py --include=*.bat --include=*.md gateway plugins docs tests reporting monitor README.md INSTALL.md -> 零命中 rc=1
grep -n "tools" docs/STRUCTURE.md -> 零命中；grep -n "tools/\|migrate-mmd-models" MANIFEST.md -> 零命中
grep -n "全绿\|零红\|全部通过" 回流件 -> 3 行（L31/L44/L78，全为禁令句）；git log -2 %B -> 零命中
git ls-remote origin refs/heads/main -> 2e27247362003dfff15264bcf2ade86f1fd6b585（＝HEAD）
```

---

## 十一 结论与处置

1. **PASS（必改 0 条）**：票 1 六条判据逐条现跑/现读全过——写域 16 路径**零越界**（代码/文档/配置域 diff 空、`.collab` 既有件零改）；`.playwright-cli` 8 件已摘索引且全史仅此 8 件（无跟踪面损失），忽略规则 `/.playwright-cli/` 落 L42，「防卷链」保护面经目录形/子路径形双实测在位；`tools/` 已空且目录已删，唯一件 `R100` 归档至 `.collab/evidence/`，blob `fab26868…` 迁前后同值、零字节改动；判据 3 ＝ **11**；判据 4 索引口径 10 条与期望同值（偏差②已证为 pathspec 显示形退化）；判据 5 两解释器均 **93 passed, 1 failed**、失败名仍 `P1 blob pin split_gateway.py`，且该红基线与 HEAD 两侧同态 ⇒ **不新增红**（**本席不写「全绿／零红」**）；判据 6 零命中。两份登记（归档禁再执行／覆盖 L183）在位，回流件与提交信息无违规表述。远端已同步（`origin/main` ＝ HEAD），工作树 clean。
2. **两条口径偏差均判「可接受（口径偏差）」**（O-1 判据 1b bare 形 rc=1；O-2 判据 4a pathspec 拆 rename 呈 `D`）——**均指向判据写法，不指向施工结果**；建议由主理人把修订形制随后续票带走（判据 1 二半用目录形/子路径形；判据 4 用未过滤 `git status --porcelain`（含 `.collab/` 行）或 `git diff --cached --name-status` 取 `R` 行）。
3. **三条后续件建议（非本票必改、不在本票写域）**：
   - **O-4**：`tests/selftest_comfy_split_parity.py` 的 `RESULT` 行计数少计 4（P7 在 RESULT 打印后记入；L1443 vs L1220）——另立观察/缺陷件归该册，并把「`93 passed` 为截断读数、真实 97 PASS＋1 FAIL」写进后续引用口径。
   - **O-3**：结构类票验收口径模板增补「rename 验法只认全域 `git show --name-status` 取 `R100`＋blob 恒等，禁以 pathspec 限域输出判 rename 有无」。
   - **O-5**：治理文书入链今后由产出席首入，避免跨席写域留痕局限。
4. 本席本轮**只读**，唯一写入＝本件（`.collab/audits/QA-TK-STRUCT-ROOT-CONVERGE-RETIRE-20261231-1-20261231.md`）；未改码、未改配置、未重启、未提交、未建临时文件。

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，未引用外部契约主张；全部读数、行号、blob 值、跑册计数均为本席本轮现读/现跑复算（两解释器分列）。按义务面如实登记缺槽行例外——内部验收结论件，不外发。

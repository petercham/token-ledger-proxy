ROOT-CONVERGE-DESIGN-QA: FAIL-带必改

# 仓根收敛设计件盲审审计结论（ROOT-CONVERGE-20261231）

- 审计席：QA（rootconverge-qa）
- 被审件：`.collab/architect/ROOT-CONVERGE-20261231.md`（324 行）｜基线 HEAD `bd1431d`
- 基线工作树：`git status --porcelain` ＝ 仅 `?? .collab/architect/ROOT-CONVERGE-20261231.md`（其余 clean，无已修改文件）
- 审法：盲审——不采信设计件数字，逐项现读复算（只读：未改码、未改配置、未重启、未提交、未发写请求；跑了 4 册现成 selftest 的基线读数＋一枚 127.0.0.1:43176 的 bind 只读探测）
- 结论：**FAIL-带必改**（必改 8 条 · 观察 7 条）。方向论证（乙档两撤一收、丙档否决）现读成立；不通过点集中在三类：(a) 基线陈述不实（守卫册并非全绿，五处引用同一错前提）；(b) 换件窗口步骤按现文不可直接执行（停看门狗范围未定义、目标目录缺位）；(c) 改动面/验收判据的字面清单、命令语义、号数对不上现读。

---

## 一 复核通过项（现读一致，可供施工票直接引用）

| 项 | 设计件值 | 现读值 | 判 |
|---|---|---|---|
| 仓根条目 | 39＝24 目录＋15 文件 | `ls -1A \| wc -l`=39；目录 24（含 `.git` `.venv` `.work` `.scratch` `.workbuddy` `.keys` `.archive` `.collab` `.playwright-cli` `.pytest_cache` `__pycache__` `gateway` `plugins` `monitor` `reporting` `docs` `models` `tests` `eval` `config-examples` `service-examples` `legacy` `logs` `tools`）＋文件 15 | ✓ |
| 受版本管理根文件 | 12（白名单 11＋`config.json.example`） | `git ls-files \| grep -v / \| wc -l`=12；去例外 11（`.gitignore CHANGELOG.md INSTALL.md MANIFEST.md README.md bootstrap.py config.json.example requirements.txt start-daily-report.bat start-proxy.bat start.bat start.sh`） | ✓ |
| 根级未跟踪运行件 | 3（`config.json`、`gateway_profile.json`、`relaunch-now.flag`） | 盘上 3 件、`.gitignore:4/:12/:22` 在册 | ✓ |
| 跟踪件按目录 | `.collab`1292·`eval`57·`tests`51·`plugins`26·`gateway`20·`docs`17·`.playwright-cli`8·`monitor`6·`legacy`5·`service-examples`3·`reporting`3·`config-examples`2·`tools`1·`models`1 | `git ls-files \| awk -F/ 'NF>1{print $1}' \| sort \| uniq -c` 逐项同值（14 个根级目录） | ✓ |
| 体量 `du -sm` | models 771957·.work 948·.scratch 402·.git 93·eval 69·.collab 28·.venv 27·tests 4·plugins 4·logs 3 | 现跑同值（771957 / 948 / 402 / 93 / 69 / 28 / 27 / 4 / 4 / 3） | ✓ |
| `models/` 条目 | 43 | `ls -1 models \| wc -l`=43 | ✓ |
| `.playwright-cli` | 11 件＝8 tracked `page-2026-12-15T*.yml`（`83f08d8`）＋3 `console-*.log`（`*.log` 忽略）；`.gitignore` 无行、check-ignore 无命中 | `git ls-files .playwright-cli`=8 件（逐名与设计件 §3.1 列 8 名一致）；`git log --oneline -- .playwright-cli`→`83f08d8`；`ls -1A`=11 件（3 枚 console log）；`git check-ignore -v .playwright-cli` rc=1（无命中）；`git check-ignore -v .playwright-cli/console-…log`→`.gitignore:20:*.log` | ✓ |
| `.playwright-cli/` 引用面 | 代码/文档零引用、STRUCTURE 零登记 | `grep -rn playwright gateway plugins docs tests reporting monitor eval README.md INSTALL.md MANIFEST.md CHANGELOG.md bootstrap.py start*.bat start.sh config.json config.json.example requirements.txt service-examples config-examples legacy tools` 零命中（命中仅 `.workbuddy/memory/*.md` 历史记忆件，非代码/文档面）；`grep -n "playwright\|tools" docs/STRUCTURE.md` rc=1 | ✓ |
| `tools/` | 仅 1 件 `migrate-mmd-models.ps1`、已跟踪（`094e09f`/`ff5f968`）；缺省 `$GatewayModels=…\gateway\models`；`gateway/models` 现缺位；全仓零引用 | `ls -1A tools`=1 件；`git log -- tools/migrate-mmd-models.ps1` 两笔同号；脚本 `:27-28` 两参数缺省值如述；`ls -d gateway/models` rc=2；`ls -1A gateway`=21 条目无 models；`grep -rn "migrate-mmd-models"` 仅 `.collab/` 历史件＋本设计件；`grep -rn "tools/" gateway plugins docs tests reporting monitor eval` 零命中 | ✓ |
| `logs/` | 26 件 `.log`、最新 `ledger-watchdog.log` 在写；`.gitignore:33 logs/` 任意深度 | `ls -1 logs \| wc -l`=26；mtime 2026-12-31 16:34（首读）／16:39（复读）在写；`git check-ignore -v logs/`→`.gitignore:33:logs/`；`.work/logs/x` 亦命中（先 `.gitignore:16:.work/`） | ✓ |
| `config.json` 无 logs 键 | 现读无 `log_dir`/`logs` 键 | `json.load` 键清单无 log 类键（`out_dir`=`@here/.work/ledger` 在 `:4`）；`config.json.example` 同样零 log 键；`grep -rn log config-examples/` 零命中 | ✓ |
| 代码锚 3 处 | `ledger_watchdog.py:101`（派生 `:102-104,709`）、`safeload_probe.py:46`、`watchdog-launcher.py:28` | 逐行现读一致；`ledger_watchdog.py:1215/1253` 的 `collector-proxy.log`/`engine-child.log` 亦由 `dirname(LOG_PATH)` 派生（自动随动，零改动） | ✓（但少列 3 处字面，见 B-4） |
| 其它锚行 | `paths.py:20`、`paths.py:7-8`、`:27-31`；`STRUCTURE.md:14/:66`；`watch-guard-contract.md:36`；`start.bat:12/14`、`start-proxy.bat:19`、`start-daily-report.bat:13`、`start.sh:13`；`config.json:46`；`start.bat:5`/`start-proxy.bat:14`/`start-daily-report.bat:8`（`.venv`） | 逐行现读全部一致 | ✓ |
| tests 计数 | `sys.path.insert` 66 行/41 文件；`"gateway"` 82；`"plugins"` 41；`"reporting"` 7；`ROOT=dirname(dirname(__file__))` 多册；`grep -rln STRUCTURE tests/` 零命中 | 逐项现跑同值；`dirname(os.path.dirname(` 命中 18 册；`selftest_auth_dualpath.py:53`、`selftest_comfy_split_parity.py:94` 确为 ROOT 夹具行 | ✓ |
| tests 只改 LOG_PATH 到临时夹具 | `selftest_watchdog.py:118/:855`、`selftest_safeload_probe.py:119`；无路径断言 | 三行现读一致；`grep -rn "LOG_DIR" tests/` 零命中、`grep -rn "'logs'\|\"logs\"" tests/` 零命中、`PKG_ROOT` 在 tests 零命中 | ✓ |
| §七.6 机检现值 | `__init__.py` 15/15/20；注入点 14 行/11 文件；`^from \.` 零命中；白名单 11 行 | 现跑全部一致（`wc -l` 15/15/20；`grep -rn sys.path.insert gateway plugins` 14/11；`grep -rn '^from \.'` 0；`git ls-files \| grep -v / \| grep -v '^config.json.example$' \| wc -l`=11） | ✓ |
| `.collab/evidence/` 可入 | 不被忽略、可 `git mv` | `git check-ignore -v .collab/evidence/x.ps1` rc=1；目录无同名件（`ls .collab/evidence \| grep -i "migrate\|\.ps1"` rc=1）；G-13 §2.2 先例现读在册 | ✓ |
| `.gitignore:33` 保留写法 | 无前缀斜杠＝任意深度 | `git check-ignore -v logs/abc.log .work/logs/abc.log`→`:33` 与 `:16` 分别命中 | ✓ |
| `.pytest_cache` | `.gitignore` 无行、靠自身 `.gitignore` 自忽略 | `git check-ignore -v .pytest_cache/CACHEDIR.TAG`→`.pytest_cache/.gitignore:2:*` | ✓ |
| 丙档否决的支撑事实 | A-1 锚在 `STRUCTURE:66`、`paths.py:20`＋`:42-47` 两分支、5 处启动脚本、VBS `:23-25` 自算 `pkg`、tests 66 行/41 册 | 逐项现读一致（`paths.py:42-47` `@here`/`@pkg` 两分支在位；VBS `:22-25` 计算、`:32` 启动） | ✓（行号小错见 B-7） |
| F-1/F-2/F-3 属实 | service 两件指 `data/`；INSTALL 两处指 `legacy/README.md`；`bootstrap.py:69` 回落 `@here/data` | `.service:14-15` `data/systemd.log`；`.plist:20,22` `data/launchd.log`；`INSTALL:26/:123` 指 `legacy/README.md`（`legacy/` 现无 README）；`docs/README.md:1` 标题仍是 `# legacy/ · 旧读日志方案的可选兼容件`；`bootstrap.py:69` `@here/data`；`MANIFEST.md:547` 载 `legacy/README.md → docs/README.md git mv` | ✓（F-4 口径见 B-8） |
| 被引件在位 | G-12/G-13 设计件、结构原则评估、治理盘点、RELEASE-OPS-1123-ROOTLAYOUT-T1 | 五枚 `ls` 均在 | ✓ |
| MANIFEST 无需随动 | 票1/票2 禁改 MANIFEST | `grep -n "tools/" MANIFEST.md` 零命中；`MANIFEST.md:11` 自述「仓内条目以当次实际提交为准，不在此写死随版本变化的计数」 | ✓ |
| 结论标签算术 | 24→21 目录、14→12 受管理根级目录、甲档 24→22、其余 21 个根级目录 | 与现读一致（24−3=21、14−2=12、24−2=22） | ✓ |

---

## 二 必改（逐条：编号/位置/问题/依据现读）

### B-1 守卫册基线并非全绿——五处共用同一错前提（阻塞：票1 判据5、票2 判据6 按现文必判红）

- **位置**：设计件 L112（§3.1 合规路径「守卫册**零红**」）、L160（§3.2 合规路径「守卫册**零红**（`python tests/selftest_comfy_split_parity.py` 全绿…）」）、L216（§3.4 矩阵「守卫册｜零红｜零红」）、L265（票1 判据5「…→ **全绿**」）、L285（票2 判据6「…→ 全绿」）
- **问题**：五处把「守卫册全绿／零红」写作基线事实与验收目标；HEAD `bd1431d`（工作树 clean）现跑并不全绿。
- **依据现读**（`.venv/Scripts/python.exe` 与 `C:\ProgramData\anaconda3\python.exe` 各跑）：
  - `tests/selftest_comfy_split_parity.py` → **`RESULT: 93 passed, 1 failed`**，FAILED＝`P1 blob pin split_gateway.py`（明细行 `got d76e678a/7c0313b3`）。钉值在 `tests/selftest_comfy_split_parity.py:960` ＝ `46ef4c7a75cf88b15d5647375f0445404d28c11f`；现算归一态 blob `7c0313b3…` ＝ `git ls-files -s plugins/comfy_split/split_gateway.py` 的 index blob。**两解释器同结果 ⇒ 与解释器无关。**
  - 归因候选（现读）：`git show --stat d3d749a`（TK-STRUCT-SCATTER-G13-20261231-1）改了 `plugins/comfy_split/split_gateway.py` 4 行；`git show d3d749a -- tests/selftest_comfy_split_parity.py` **零 diff** ⇒ 该提交未随滚 PINNED。
  - `tests/selftest_watchdog.py` → `.venv` `93 passed, 2 failed`（`relaunched pid is the fake service`、`wake flag triggers fast relaunch`）；anaconda `94 passed, 1 failed`（`wake flag triggers fast relaunch`，实测 1.62s vs 阈值 1.5s，复跑同值）。
  - `tests/selftest_safeload_probe.py`（.venv）→ `17 passed, 2 failed`（`G-SL5 neighbor selftest_watchdog.py green`、`G-SL5 neighbor selftest_p5gate_samecard.py green`）；后者根因 `ModuleNotFoundError: No module named 'aiohttp'`（`.venv` 无 aiohttp，属解释器环境）。
  - `tests/selftest_watchdog_heartbeat.py` → `12 passed, 0 failed`（本次四册中唯一全绿）。
- **必改**：① 把基线陈述改成上述真实读数，明确「parity 的 P1 blob pin 红、watchdog 册红为**既存**、非本票引入」；② 票1 判据5／票2 判据6 改为**与基线对表**口径（「跑前后逐册 PASS/FAIL 计数与失败名一致＝不新增红」），删「全绿／零红」字样，并写明跑册所用解释器（`.venv` 缺 aiohttp 会级联红邻册）；③ 把该既存红登记为另立的观察项／缺陷（不在本结构票写域内擅改）。

### B-2 换件窗口「停看门狗」范围未定义——本机在岗 2 枚 watchdog 进程＋热备语义

- **位置**：L147（§3.2 改动面「窗口动作」①）、L277（票2 写域「窗口动作」）、L301（§七 风险表同窗原子行）
- **问题**：步骤① 只写「停看门狗」，未定义停**哪些**进程、如何判零残留；而驻留实例携带旧内存常量（`LOG_PATH`/`LOG_DIR` 是模块级常量），只要还有一枚活着就会继续 `open(…, "a")` 往根 `logs/` 写／建文件，票2 判据3「根 `logs/` 缺席」即不成立。
- **依据现读**：
  - `Get-CimInstance Win32_Process`：在岗 **2 枚** `gateway/ledger_watchdog.py` —— pid 70988（`.venv\Scripts\python.exe`，父 66176）→ pid 53292（`C:\ProgramData\anaconda3\python.exe`，父 70988），两者创建时间同为 2026-12-26 05:35:48；53292 带子进程 34648 `cmd /c start-proxy.bat --no-pause` → 6936 `gateway\collector_proxy.py`（`netstat` 8080 LISTENING）。
  - 只读 bind 探测 `127.0.0.1:43176` → `WinError 10048`（看门狗锁口 **BUSY**，锁在岗）。
  - `gateway/ledger_watchdog.py:1367-1383` 的 `--lock-wait` 循环（并见 `service-examples/Token ledger watchdog.vbs:12-14`「hot standby … takes over the moment the old one exits」）＝接管语义；`gateway/ledger_watchdog.py:190` 每行日志 `open(path or LOG_PATH, "a")`（open 即建文件）。
- **必改**：窗口写成可执行序列并带判据：「停**全部** `ledger_watchdog.py` 实例 → 判零残留（进程清单 `ledger_watchdog.py` 计数＝0）→ 判锁口空闲（`safeload_probe` 锁臂同形制 bind 成功）→ 才 move」，并说明如何防止热备接管／二次自启（例如同一时刻全部停＋不留 standby，或先锁窗再停）。

### B-3 窗口步骤缺 `.work/logs` 前置创建（按现文步骤② 必失败）

- **位置**：L130（§3.2 目标树「`logs/` ← 新：原 logs/ 26 件迁入；由 ledger_watchdog.py 自动 makedirs」）、L147／L277（步骤②「`logs/*` 26 件 move 至 `.work/logs/`」）
- **问题**：`.work/logs` 现不存在；`ledger_watchdog.py:104` 的 `os.makedirs(LOG_DIR, exist_ok=True)` 只在**改码后起看门狗（步骤④）**才执行，晚于步骤②。逐件 move 到不存在的目标目录必失败。
- **依据现读**：`ls -d .work/logs` rc=2；`ls -1A .work`＝`bench_out` `cache` `comfy-split-leg` `facade_cache` `facade_profile_events.jsonl` `ledger`（无 `logs`）。
- **必改**：步骤② 补 `mkdir -p .work/logs` 前置，或改写为整目录 `mv logs .work/logs`（并同步该行注释，删去「自动 makedirs」作为迁移前置的暗示，改为「启动后 makedirs 作兜底」）。

### B-4 改动面少列 3 处 `logs` 字面——并与票2 自设判据2 相撞

- **位置**：L138-142（改动面表）、L152（「3 行常量＋3 处字面」）、L210（§3.4 矩阵「6 行（3 常量＋3 字面）」）、L281（票2 判据2 的人工核对口径）
- **问题**：现读另有三处带路径语义的 `logs` 字面未列入写域，其中两处会被判据2 的人工核对判红。
- **依据现读**（`grep -rn "logs" --include="*.py" gateway plugins reporting monitor bootstrap.py` ＋ bat 面）：
  - `gateway/ledger_watchdog.py:97`：`PKG_ROOT = os.path.dirname(HERE)   # 包根＝config/logs/flag 锚`（注释含 `config/logs` 路径语义；与 `:101` 同文件同行段）
  - `gateway/safeload_probe.py:44`：`PKG_ROOT = os.path.dirname(HERE)   # 仓根＝config/logs 锚`
  - `gateway/watchdog-console.bat:12`（**已跟踪交付件，GBK+CRLF，`chcp 936`**）：`echo 服务请从运行树里启动（含 config.json 和 logs/ 的那一份）。`
  - 另一处仅文件名、无路径语义（可留、建议一行登记）：`gateway/switch_proxy.py:392` `Check ledger-watchdog.log and marker …`
- **必改**：把 `:97`、`:44`、`watchdog-console.bat:12` 三处写入票2 写域（逐行给 现文→改后）；若主张不改，须在票面明说并同步修正判据2 的口径（否则判据2 与写域自相矛盾）；`L152`/`L210` 的计数改为实际值；`watchdog-console.bat` 注明编码与换行约束（沿 `MANIFEST.md:551`「GBK 字节面／BOM+CRLF 保持」先例）。

### B-5 票1 验收判据两条命令语义错（按现文跑会假通过／无法判定）

- **位置**：L264（判据4）、L262（判据2）
- **问题与依据**：
  1. L264「`git diff --name-only` → 仅 `.gitignore` ＋ 8 件 `D`（删除态）＋ 1 对 rename」：`git rm --cached` 与 `git mv` 改的是**索引**；`git diff`（工作树↔索引）不会列出它们，按现写命令将得空输出＝判据恒过。应改 `git diff --cached --name-only`（或 `git status --porcelain`），并给期望行（8 行 `D  .playwright-cli/page-…yml`、1 行 `R  tools/migrate-mmd-models.ps1 -> .collab/evidence/migrate-mmd-models.ps1`、1 行 `M  .gitignore`）。
  2. L262「`ls tools` → 缺位」：`git mv` 迁走唯一件后磁盘可残留空目录（git 不跟踪空目录）；判据须写 `rmdir tools`（或改判 `git ls-files tools` 零行 ＋ `ls -1A tools | wc -l`=0）。
- **必改**：两条判据按上改，并在票面写明 `git status --porcelain` 的期望全集（含 8 件 `D` 是否伴 `??` 视 `.gitignore` 与 `git rm --cached` 的先后顺序而定——建议固定顺序：先加 `.gitignore` 行 → 再 `git rm --cached` → 再 `rm -rf`）。

### B-6 「gateway/ 18 枚 .py＋`__init__.py`」计数自相矛盾（20 vs 21）

- **位置**：L66（§二 行12 关键事实栏）
- **依据现读**：`git ls-files gateway | wc -l`=**20**；`git ls-files gateway | grep -c '\.py$'`=**18**（含 `__init__.py`）；余 2 枚＝`benchmark-registry.json`、`watchdog-console.bat`；`docs/STRUCTURE.md:58` 亦作「18 枚 `.py`，含 `__init__.py`」。设计件写法读作 18+1+1+1＝21。
- **必改**：改写为「18 枚 `.py`（含 `__init__.py`）＋ `benchmark-registry.json` ＋ `watchdog-console.bat` ＝ 20」。

### B-7 引文行号／编号错 5 处

| # | 设计件位置 | 设计件写 | 现读 |
|---|---|---|---|
| a | L185（§3.3 自启件锚） | 转义为 `VBS :36 拼 gateway\ledger_watchdog.py` | 该件共 **33 行**；拼装行在 `service-examples/Token ledger watchdog.vbs:32`（`:33` 为 `shell.Run`） |
| b | L185 | `.service:9`（绝对 `/opt/.../gateway/...`） | 实为 `token-ledger.service:11`（`ExecStart=…/gateway/ledger_watchdog.py`）；`:9` 是 `WorkingDirectory=/opt/token-ledger-proxy` |
| c | L190（§3.3 部署面） | `token-ledger.service:10` `WorkingDirectory=/opt/token-ledger-proxy` | 实为 `:9`（`:11` 为 ExecStart；`:10` 是注释「改成实际 python3 路径」） |
| d | L229（§四 不收示例目录） | VBS 注释 `:8-11`「复制/挪位会破坏锚且静默失败」 | 实为 `:3-9`（`:8-9` 两行为原文；`:10-11` 是别的段） |
| e | L29（§一 基线表 `tools/` 行） | 脚本「正文第 **4** 条 cu130 五子目录实体 move 至 gateway/models/」 | `tools/migrate-mmd-models.ps1:12` 是枚举第 **3** 条（1–7 编号；第 4 条是 junction 回指走 `:13`） |

- **必改**：逐处订正（实质论证不受影响，但被引件为施工/验收读面，号数须对）。

### B-8 F-4 计数口径与票3 验收判据不自洽（按判据跑会「零命中＝通过」而旧口径仍在）

- **位置**：L45（§1.1 F-4 行）、L290-291（票3 写域＋验收）
- **依据现读**（python 精确匹配，非 grep 子串）：
  - 含 `data/`：README **6** 行（68,156,157,158,182,262）、INSTALL **3** 行（36,84,103）、`docs/product-requirements.md` **3** 行（26,27,28）、service 样例 4 处 ⇒ **16**；
  - 另含 `@here/data`／`@pkg/data`／`~/data`（无斜杠）：README `:76`（`@here/data` 表格行）、`:83`（`@here/data`/`@pkg/data`/`~/data` 路径说明）、INSTALL `:60`（`out_dir` 默认 `@here/data`）⇒ 合计 **19**（＝F-4 所列口径）。
  - 票3 验收写 `grep -rn "data/" README.md INSTALL.md docs/product-requirements.md service-examples/` 零命中 —— 该 pattern **抓不到** README:76/83、INSTALL:60，按判据跑会报「零命中＝通过」而 `@here/data` 旧口径仍在。
- **必改**：① 票3 验收 pattern 改为能覆盖 F-4 自身列举的形式（例 `grep -rn 'data/\|@here/data\|@pkg/data\|~/data' …`）；② F-4 行标明计数口径（「`data/` 16 处 ＋ `@here/data` 等 3 处 ＝19 处」）；③ 注：若用宽 pattern，须排除假阳性 `README.md:168` 的 `usage-data.js`（非 data 目录）。

---

## 三 观察（不阻塞）

- **O-1 与所引权威件的冲突未登记**：`.collab/architect/结构原则评估-models-plugins-data-archive-20261230.md:183` 的目标树把 `tools/` 列在「不变」；本件撤 `tools/` 实为覆盖该行。该件非规范真源（真源＝`docs/STRUCTURE.md`），不阻塞；建议设计件/票面加一行登记。
- **O-2 `STRUCTURE.md:66` 改写措辞易歧义**：`config/logs/relaunch-now.flag 三锚` → 设计件写 `config/.work/logs/relaunch-now.flag 三锚`，斜杠连写会被读成一条路径。建议改「`config` / `.work/logs` / `relaunch-now.flag` 三锚」，并保留原句「全部上溯锚**包根**＝仓根」不变。
- **O-3 `watchdog-launcher.py:28` 是死常量**：`grep -n "LOG" gateway/watchdog-launcher.py` 仅 `:28` 一行（本文件内零消费）。改它＝一致性、不改行为；把它与另两枚常量并称「3 处代码锚」略夸，建议票面如实标注。
- **O-4 票2 判据7 L286 的「8 文件」口径**：设计件 §3.2 改动面表有 8 行，但去重后是 **5 个文件**（`ledger_watchdog.py`／`safeload_probe.py`／`watchdog-launcher.py`／`docs/STRUCTURE.md`／`docs/watch-guard-contract.md`）、改动点 **9 处**（若加 `.gitignore` 注释＝10 处、B-4 三处则 13 处）。建议改「件＋行」实数。
- **O-5 判据4 的 `python gateway/safeload_probe.py` 不是纯只读探针**：其第 ③ 臂会 `touch relaunch-now.flag`（`gateway/safeload_probe.py:140-175`；docstring `:16-19`；`--wake-timeout-s` 缺省 15s）。票面须注明该副作用（会在根落 `relaunch-now.flag`），避免被当纯只读检查在非窗口期误跑。
- **O-6 `config-examples/` 引用面计数偏小**：设计件称「5 处 README/MANIFEST 引用」；现读约 6 处（README:85,89,90,291 ＋ MANIFEST:11,42-43）。不影响否决理由。
- **O-7 只读范围内不可复算项（列明不采信为已核）**：①「宿主 junction 8 条指向 `models/`」——仓外宿主面，本席未复算；②「对端机 `logs/` 无外部脚本／人肉 `tail` 习惯」——外部环境假设，非现读事实。

---

## 四 现读命令留痕（选摘，均为只读）

```
git rev-parse HEAD                                   -> bd1431d35d0ae3864f2ae0a1872de23c76b99100
git status --porcelain                               -> ?? .collab/architect/ROOT-CONVERGE-20261231.md（余 clean）
ls -1A | wc -l                                       -> 39
git ls-files | grep -v / | wc -l                     -> 12 ；去 config.json.example -> 11
git ls-files | awk -F/ 'NF>1{print $1}' | sort | uniq -c   -> 14 目录逐项同设计件
git ls-files .playwright-cli | wc -l                 -> 8 ；git log --oneline -- .playwright-cli -> 83f08d8
git check-ignore -v .playwright-cli                  -> rc=1（无命中）
git check-ignore -v .playwright-cli/console-…log     -> .gitignore:20:*.log
git check-ignore -v logs/ .work/logs/                -> .gitignore:33:logs/ ; .gitignore:16:.work/
git check-ignore -v .pytest_cache/CACHEDIR.TAG       -> .pytest_cache/.gitignore:2:*
git check-ignore -v .collab/evidence/x.ps1           -> rc=1（不被忽略）
ls -1 logs | wc -l                                   -> 26 ；ls -lt logs | head -> ledger-watchdog.log 2026-12-31 16:34/16:39
ls -d gateway/models ; ls -1A gateway | wc -l        -> rc=2 ; 21
du -sm models .work .scratch .git eval .collab .venv tests plugins logs -> 771957/948/402/93/69/28/27/4/4/3
grep -rn "sys.path.insert" gateway plugins --include=*.py | wc -l -> 14 ；文件 11
grep -rn "sys.path.insert" tests --include=*.py | wc -l         -> 66 ；文件 41
grep -rn '"gateway"' tests --include=*.py | wc -l                -> 82 ；"plugins" 41 ；"reporting" 7
wc -l gateway/__init__.py plugins/__init__.py plugins/comfy_split/__init__.py -> 15 15 20
grep -rn '^from \.' gateway plugins --include=*.py | wc -l      -> 0
grep -rn "logs" --include=*.py gateway plugins reporting monitor bootstrap.py -> 3 锚 + 6 字面（见 B-4）
grep -rn "logs" docs/ --include=*.md                             -> STRUCTURE.md:14, :66, watch-guard-contract.md:36
grep -n "logs" README.md INSTALL.md MANIFEST.md CHANGELOG.md    -> 零命中
tests/selftest_comfy_split_parity.py（.venv 与 anaconda 各一次）-> 93 passed, 1 failed（P1 blob pin split_gateway.py）
tests/selftest_watchdog.py（.venv / anaconda）                   -> 93/2 ; 94/1（wake flag triggers fast relaunch 1.62s）
tests/selftest_safeload_probe.py（.venv）                        -> 17 passed, 2 failed（G-SL5 邻册级联；p5gate 缺 aiohttp）
tests/selftest_watchdog_heartbeat.py（.venv）                    -> 12 passed, 0 failed
Get-CimInstance Win32_Process（python/cmd）                      -> 70988 → 53292 → 34648 cmd → 6936 collector_proxy（8080）
bind 127.0.0.1:43176（只读试占即关）                              -> WinError 10048 BUSY
```

跑册与探测均未落盘（复跑后 `git status --porcelain` 仍仅设计件一枚未跟踪；`ls -1A logs | wc -l` 仍 26；根条目仍 39）。

---

## 五 处置建议（仅供主理人裁）

1. B-1～B-8 全部由架构席原地订正设计件（不需改结构方案）；B-1 另需把「parity P1 blob pin 红」登记为独立观察/缺陷（本结构票写域不覆盖 `plugins/comfy_split/split_gateway.py` 与 parity 钉）。
2. 乙档两票拆分与「窗口独立成步」的口径可留；票2 窗口步骤按 B-2/B-3 改后须再过一次 QA（窗口步骤可执行性核）。
3. 票3（F-1～F-4）写域与验收判据按 B-8 改后独立复核。

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部锚点为仓内文件/行号现读复算；按义务面如实登记缺槽行例外——内部审计结论件，不外发、不引用外部契约主张。

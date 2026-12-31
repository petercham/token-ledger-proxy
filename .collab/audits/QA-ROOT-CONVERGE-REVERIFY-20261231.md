ROOT-CONVERGE-REVERIFY: FAIL-带必改

# ROOT-CONVERGE 设计件订正后复验（ROOT-CONVERGE-20261231）

- 复验席：QA（rootconverge-reverify·沈得严）
- 被复验件：`.collab/architect/ROOT-CONVERGE-20261231.md`（订正后 **380 行**；前一轮 324 行）｜基线 HEAD `bd1431d35d0ae3864f2ae0a1872de23c76b99100`
- 对照：`.collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`（前一轮盲审 `ROOT-CONVERGE-DESIGN-QA: FAIL-带必改`·必改 8 条 B-1~B-8·观察 7 条 O-1~O-7·178 行）
- 现读工作树：`git status --porcelain` ＝ **2 行**（`?? .collab/architect/ROOT-CONVERGE-20261231.md`、`?? .collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`）＝ 与前一轮基线相比**无新增改动**，无已修改文件
- 审法：不采信「改好了」的自我声明——逐条回现读复算：复跑 4 册 selftest（`.venv` 4 册＋anaconda 复 1 册）· `127.0.0.1:43176` bind 只读探针 1 次 · 进程/端口/启动夹/注册表现读 · 逐文件逐行 grep/python 精确计数。**全程只读**：未改码、未改配置、未重启、未提交、未发写请求；复跑后 `logs/` 仍 26 件、根条目仍 39、`relaunch-now.flag` mtime 仍 12-15 14:12（未被探针 touch）
- **结论：FAIL-带必改（必改 2 条 · 观察 8 条）**。B-1~B-8 **八条全部落实到位、八条抽核的新写事实全部属实**（含四册跑册读数我独立复跑一致）；不通过点是**订正自身带入或残留的两处**：① 票 2 判据 2 的命令与期望读数不一致（按现文跑必得 5 行而非 4 行，且其中 1 行不含 `".work"`）——属上一轮 B-4 改判据时的算术漏项；② §四「本机」启动夹快捷方式指向 VBS 的现读陈述不属实（现读唯一启动夹项指向 `gateway\watchdog-console.bat`）。**方向面（乙档两撤一收 · 丙档否决）与三票拆分口径复验后仍成立**，两条必改均为一句话级订正，不触及方案与事实底座。

---

## 一 必改复核：B-1~B-8 逐条对位（现设计行号 · 现读复算）

| # | 现设计位置（订正后行号） | 上一轮必改要求 | 现读复验 | 判 |
|---|---|---|---|---|
| B-1 | L14（§〇 第 4 条）· L114（§3.1 守卫册基线）· L181（§3.2 合规路径）· L237（§3.4 矩阵「守卫册」行）· L286（票 1 判据 5）· L307（票 2 判据 6） | 五处「零红／全绿」改实测基线＋改「与基线对表＝不新增红」＋注明解释器 | 六处现读均已是实测读数与「禁写全绿／零红」；全文 `grep -n "全绿\|零红"` 命中的 7 行**全部**是禁令句或订正记录引「改前」（L114/L181/L286/L307 为禁令、L358 为订正记录）——**无残留断言**。四册数字我独立复跑（见 §五）：parity **93 passed, 1 failed**（FAILED `P1 blob pin split_gateway.py`）；`selftest_watchdog.py` **.venv 93/2**（`relaunched pid is the fake service`、`wake flag triggers fast relaunch`）／**anaconda 94/1**（仅 `wake flag triggers fast relaunch`）；`selftest_safeload_probe.py`（.venv）**17/2**（`G-SL5 neighbor selftest_watchdog.py green`、`G-SL5 neighbor selftest_p5gate_samecard.py green`）；`selftest_watchdog_heartbeat.py` **12/0**——**与设计件所载逐项同值**。钉值面：`tests/selftest_comfy_split_parity.py:960` ＝ `46ef4c7a75cf88b15d5647375f0445404d28c11f`；`git ls-files -s plugins/comfy_split/split_gateway.py` ＝ `100644 7c0313b33b03ece500e1d2a82a669c7f779c6c8d 0`；`git hash-object` 同值；`git show --numstat d3d749a -- plugins/comfy_split/split_gateway.py` ＝ `2 2`（改 4 行）；`git show d3d749a -- tests/selftest_comfy_split_parity.py` **零 diff**（8 行全为 commit 头） | **通过** |
| B-2 | L158-169（§3.2「窗口可执行序列」W1–W8 全表）· L155（改动面「窗口动作」行指向该表）· L299（票 2 写域照录 W1–W8）· L323（§七 风险行同改） | 窗口写成可执行序列＋判据，含停全量/零残留/锁口空闲/防热备 | 表在位、票 2 逐字照录。现读复核：在岗 `gateway/ledger_watchdog.py` **恰 2 枚**——pid **70988**（`.venv\Scripts\python.exe`，父 66176 已消亡）→ pid **53292**（`C:\ProgramData\anaconda3\python.exe`，`ParentProcessId=70988`），两者 `CreationDate` 同为 **2026/12/26 5:35:48**；53292 子 34648 ＝ `cmd.exe /c ...\start-proxy.bat --no-pause` → 6936 ＝ `gateway\collector_proxy.py`（`netstat` `0.0.0.0:8080 LISTENING`）——与设计件逐值一致。`--lock-wait` 语义现读在 `gateway/ledger_watchdog.py:1365-1383`（`while True` bind 重试＋`deadline`）、VBS `:12-14`「hot standby … takes over the moment the old one exits」；`open(...,"a")` 即建文件在 `:190` | **通过** |
| B-3 | L134（§3.2 目标树 `logs/` 注）· L164（W3 行）· L299（票 2 W3） | 补 `mkdir -p .work/logs` 前置，删「自动 makedirs 作迁移前置」暗示 | 三处均改为显式 W3 前置＋「`ledger_watchdog.py:104` 的 makedirs 只在改码后起看门狗时才跑＝启动后兜底」。现读：`ls -d .work/logs` → `No such file or directory`（rc=2），`ls -1A .work` ＝ `bench_out / cache / comfy-split-leg / facade_cache / facade_profile_events.jsonl / ledger`（**无 logs**）；`sed -n '104p' gateway/ledger_watchdog.py` ＝ `os.makedirs(LOG_DIR, exist_ok=True)` | **通过** |
| B-4 | L143／L146／L149（改动面表新增 3 行）· L173（9 处/4 文件＋3 处/2 文件＝12 处/6 文件）· L231（§3.4 矩阵）· L291-298（票 2 写域）· L303（判据 2 人工核对口径） | 3 处漏列字面入写域＋计数改实数＋判据与写域不自相矛盾 | 三处字面现读确认：`gateway/ledger_watchdog.py:97` ＝ `PKG_ROOT = os.path.dirname(HERE)                            # 包根＝config/logs/flag 锚`；`gateway/safeload_probe.py:44` ＝ `PKG_ROOT = os.path.dirname(HERE)                          # 仓根＝config/logs 锚`；`gateway/watchdog-console.bat:12` ＝ `echo     服务请从运行树里启动（含 config.json 和 logs/ 的那一份）。`（**GBK 字节面已证**：首 16 字节 `40 65 63 68 6f 20 6f 66 66 0d 0a 63 68 63 70 20`＝`@echo off\r\nchcp `，`grep -n chcp` → `:2:chcp 936 >nul`，**CRLF 已证**）。改动面计数我逐件对表：**9 处 / 4 文件**＝`ledger_watchdog.py:101,:97,:698`（3）＋`safeload_probe.py:46,:44,:13,:29`（4）＋`watchdog-launcher.py:28`（1）＋`watchdog-console.bat:12`（1）；**文档 3 处 / 2 文件**＝`docs/STRUCTURE.md:14`（现文含 ``· `logs/` ·``）＋`:66`（现文 `config/logs/relaunch-now.flag 三锚`）＋`docs/watch-guard-contract.md:36`（现文 `logs/guard-<name>.log`）＝**12 处 / 6 文件**；计 `.gitignore:33` 注释＝13/7。`gateway/switch_proxy.py:392` 现读 ＝ `print("    !! watchdog did not relaunch. Check ledger-watchdog.log and "`（纯文件名）＋L154 登记「不改」；`watchdog-launcher.py` 死常量已证（`grep -n "LOG"` 仅 `:28`）。**唯判据 2 的「恰 4 行」算术错** → 见 §二 R-B-1 | 通过（计数与写域）／**判据 2 未通过** |
| B-5 | L283（判据 2）· L285（判据 4） | 判据 4 改 `git diff --cached`／`git status --porcelain` 期望＋固定施工顺序；判据 2 补 `rmdir tools` | L285 现文含「索引口径」「期望 10 行＝8 `D`＋1 `R`＋1 `M`」「固定施工顺序：先加 `.gitignore` 行 → 再 `git rm --cached` → 再 `rm -rf`」＋「该顺序下无 `??`」；L283 现文 `git ls-files tools` 零行＋`ls -1A tools \| wc -l`＝0＋显式 `rmdir tools`（L278 写域同步）。前提复核：`.gitignore` 末行（39 行）**无** `.playwright-cli` 行（`grep -n playwright .gitignore` rc=1）、`git check-ignore -v .playwright-cli` rc=1（无命中）→ 新增行确为必需。残留口径问题见 R-O-1（治理面未跟踪件） | **通过**（含 1 条观察） |
| B-6 | L66（§二 行 12 `gateway/`） | 改写为 18 枚 `.py`（含 `__init__.py`）＋2＝20 | 现文已是该写法。现读：`git ls-files gateway \| wc -l`＝**20**；`grep -c '\.py$'`＝**18**；非 `.py` 恰 `gateway/benchmark-registry.json`＋`gateway/watchdog-console.bat`；`docs/STRUCTURE.md:58` 同口径「18 枚 `.py`，含 `__init__.py`」 | **通过** |
| B-7 | a：L206（VBS）· b：L206（`.service`）· c：L211（部署面）· d：L250（VBS 注释）· e：L29（脚本第 3 条） | 5 处行号/编号订正 | 逐处现读：**a** `service-examples/Token ledger watchdog.vbs` 共 **33 行**，`:32` ＝ `launchLine = q & py & q & " " & q & pkg & "gateway\ledger_watchdog.py" & q & " --lock-wait 86400"`，`:33` ＝ `shell.Run launchLine, 0, False`；**b** `token-ledger.service:11` ＝ `ExecStart=/usr/bin/python3 /opt/token-ledger-proxy/gateway/ledger_watchdog.py`，`:9` ＝ `WorkingDirectory=/opt/token-ledger-proxy`（`:10` 为注释）；**c** 同 `:9`；**d** VBS `:3-9` 为「DO NOT copy this .vbs into the Startup folder…」段，原文在 `:8-9`（`:10-11` 属别段）；**e** `tools/migrate-mmd-models.ps1:12` ＝ `3. cu130 五子目录实体 move 至 gateway/models/`（枚举第 3 条），`:27`/`:28` 两参数缺省在位 | **通过** |
| B-8 | L45（§1.1 F-4）· L312（票 3 写域）· L313（票 3 验收） | F-4 补计数口径；票 3 写域逐行；验收 pattern 覆盖 `@here/data` 且不误伤 | 我以 python 精确匹配复算：含 `data/` 者 ＝ README **6** 行（`68,156,157,158,182,262`）＋INSTALL **3** 行（`36,84,103`）＋`docs/product-requirements.md` **3** 行（`26,27,28`）＋service 样例 **4** 处（`.service:14,15`／`.plist:20,22`）＝**16**；无斜杠 token 者 ＝ `README.md:76`、`README.md:83`、`INSTALL.md:60`＝**3**（另有 `bootstrap.py:69` 单列 F-3 ／票 3 写域）＝**19**，与设计件逐行一致。验收 pattern 实跑 `grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/` → **19 行**，与 16＋3 命中集**逐一对应、无额外假阳性**；`README.md:168` 现读含 `usage-data.js`、不含 `data/` 斜杠，**不在 pattern 射程**（该行未被命中，已验证）；`docs/README.md:1` ＝ `# legacy/ · 旧读日志方案的可选兼容件`；`INSTALL.md:26`／`:123` 两处指 `legacy/README.md` 在位 | **通过** |

---

## 二 必改（2 条）

### R-B-1 票 2 判据 2 的期望读数与命令不自洽（按现文跑必得 5 行，且第 5 行不含 `".work"`）

- **位置**：设计件 **L303**（票 2 · 验收判据 · 第 2 条）
- **现文**：「`grep -n "LOG_DIR = \|LOG_PATH = \|^LOG = " gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → **恰 4 行**（`ledger_watchdog.py:101`/`:102`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），**均含 `".work"`**」
- **现读复算**（同一命令，逐字照跑）→ **5 行**：
  ```
  gateway/ledger_watchdog.py:101:LOG_DIR = os.path.join(PKG_ROOT, "logs")           # rev17h: ...
  gateway/ledger_watchdog.py:102:LOG_PATH = os.path.join(LOG_DIR, "ledger-watchdog.log")
  gateway/ledger_watchdog.py:103:_CRASH_LOG_PATH = os.path.join(os.path.dirname(LOG_PATH), "watchdog-crash.log")
  gateway/safeload_probe.py:46:LOG_PATH = os.path.join(PKG_ROOT, "logs", "ledger-watchdog.log")
  gateway/watchdog-launcher.py:28:LOG = os.path.join(ROOT, "logs", "ledger-watchdog.log")
  ```
  **根因**：第三段备选 `LOG_PATH = ` 无词边界，**子串命中** `:103` 的 `_CRASH_LOG_PATH = …`；而该行按设计件自己的改动面表（L142）是「由 `LOG_DIR` 派生、**零改动**」，改后它不含 `".work"`（其值来自 `os.path.dirname(LOG_PATH)`）。⇒ 判据按现文跑，**行数判红 ＋ 「均含 `.work`」判红**（假红），与 L142／L291 写域自相矛盾。
- **依据**：上列命令输出（本席现跑）；`sed -n '142p'` 设计件「`:102` `LOG_PATH`、`:103` `_CRASH_LOG_PATH`… **零改动**」。
- **改法（任选其一，建议①）**：
  1. 命令加行首锚：`grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → 我现跑得 **恰 4 行**（`ledger_watchdog.py:101`、`:102`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），四行均将含 `".work"`；
  2. 或保留原命令、把期望改为「**5 行**（含 `:103` `_CRASH_LOG_PATH`＝派生行、零改动、不含 `.work`）」。
- **阻塞性**：阻塞票 2 验收（判据按现文必误判红）；不触及结构方案。

### R-B-2 §四「本机启动夹快捷方式指向 VBS」不属实（现读指向 `gateway\watchdog-console.bat`）

- **位置**：设计件 **L250**（§四 理由 3 · 不收示例目录行）
- **现文**：「…且**本机与对端机的 Windows 启动夹快捷方式指向的就是 `service-examples\Token ledger watchdog.vbs` 这条路径**（README:108、INSTALL:66），挪动＝下次开机自启静默失效」
- **现读复算**：
  - 用户启动夹 `C:\Users\AI-Space002\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup` 现存 **1 枚**快捷方式：`Token Ledger 看门狗控制台.lnk`（2026-12-06 04:20:46）。其二进制（`od -c` 现读）内嵌目标路径 = `gateway` ＋ `watchdog-console.bat`，全路径段 `...\token-ledger-proxy\gateway\watchdog-console.bat`；**无 `service-examples`、无 `.vbs` 字面**。
  - 全用户启动夹 `C:\ProgramData\…\StartUp` 仅 `desktop.ini`；`HKCU\…\Run` 与 `HKLM\…\Run` 两组注册表**均无** Token Ledger 条目。
  - 反向证据：`legacy/startup_bat_backup_20261123/Token ledger watchdog.vbs.disabled.fromStartup`（VBS 启动夹项**已被停用并归档**，`git ls-files legacy` 在册）。
  - 文档面（`README.md:108`、`INSTALL.md:66`）确写「启动夹放指向 `service-examples/Token ledger watchdog.vbs` 的快捷方式」——**那是给用户的操作指引，不等于本机现态**；「对端机」已按 O-7 列不可复算，但「**本机**」这半句是可直接现读证否的陈述。
- **依据**：上列启动夹列举＋lnk 字节 ＋ 注册表现读 ＋ `git ls-files legacy` 三件。
- **影响与订正方向**：
  - 结论方向**不变**（仍不动 `service-examples/`：VBS 的 `pkg` 自算锚、文档指引面、对端机未知都仍是理由），但**论证句须改实**：改为「本机启动夹现读指向 `gateway\watchdog-console.bat`（旧 VBS 启动夹项已归档至 `legacy/startup_bat_backup_20261123/*.disabled.fromStartup`）；对端机未复算；`service-examples/` 仍为锚件——挪动须改 VBS `pkg` 计算且与 README:108／INSTALL:66 的用户指引不符」。
  - **附带对本票有利的现读事实（建议一并写入 W1 依据）**：本机自启实走 `watchdog-console.bat:22` → `gateway/watchdog-launcher.py`；该件现读 `__main__`（`:59-67`）＝ 锁空闲则 `os.execv(PY,[PY,WD])` 起看门狗，**锁被占则 `already_running()` 打印后 `sys.exit(0)`**（`tail_log` 原地接管循环**已不在现行代码**，仅见于 `.workbuddy/memory/2026-11-22.md` 历史记忆件）⇒ **本机无「锁一空即自动接管」的隐形替补**，W1「停全量→判 0」不会被自启链复活。（VBS 的 `--lock-wait 86400` 热备语义仍在，但该入口在本机已停用——这条恰好说明 W1 的「禁逐停」仍必要，因现存 2 枚中一枚即为 `--lock-wait` 候补。）

---

## 三 观察（不阻塞，8 条）

- **R-O-1 票 1 判据 4 的「期望 10 行」未计入治理面未跟踪件**。现读 `git status --porcelain` 已含 `?? .collab/architect/ROOT-CONVERGE-20261231.md` 与 `?? .collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`（本轮将增第三枚复验件）；票 1 施工时这些件若仍未入链，porcelain 会 **>10 行**，判据按「恰 10 行」对表会误判红。建议补一句「除 `.collab/` 治理面未跟踪件外」或改 `git status --porcelain -- ':!.collab/'`。
- **R-O-2 票 2 判据 2 的残存 `logs` 白名单未含「英文词形」**。现读同批文件内另有 4 处 `logs` 属英文动词/名词：`ledger_watchdog.py:231`（`re-logs at most once`）、`:232`（`logs immediately`）、`:462`（`logs so every view`）、`:946`（`logs one`），另有 `switch_proxy.py:305`（`only logs on completion`）。按现文「只允许落（a）(b)(c) 三类」严格读，这 5 行不在三类字面内（虽属「无路径语义」）。建议白名单补一类「（d）英文词 `logs`／`re-logs`（无路径语义）」以免人工核对时误判红。
- **R-O-3 §一 `legacy/` 行「磁盘另 1 件未跟踪」不全**。L31 现文只列 `comfy_watchdog.py.bak-pre-stagger`；现读另有 `legacy/startup_bat_backup_20261123/Token Ledger 看门狗控制台.bat.bak-rev17d.fromStartup` 亦未跟踪（命中 `.gitignore:29 *.bak-*`）⇒ 实为 **2 件**未跟踪（1 顶层＋1 嵌套）。跟踪件 5 枚与「backup 目录 2 件」的读数本身正确。
- **R-O-4 订正记录「订正前行号」无原件留档，不可二次对账**。现盘 `find .collab -iname "*ROOT-CONVERGE*"` 仅两件（设计件＋上轮审计件），**无 `*.pre-*` 副本**（`.gitignore:30 *.pre-*` 已在册，格式现成）⇒ 订正记录 L356-365 所列「原位置（订正前行号）」本席无法复核。抽核可自洽的部分：未被增行扰动的段落行号与现文一致（L29 `tools/` 行、L45 F-4 行、L66 `gateway/` 行、L112 §3.1 合规路径行）——与「增行集中在 §3.2 表之后」的位移逻辑相符，**未见矛盾**。建议后续原地订正留 `*.pre-<票号>` 留档。
- **R-O-5 窗口序列未覆盖「窗口内二次启动」**。W1–W8 封了热备与在线搬，但未写：W1–W5 之间若有人双击 `start.bat`／`gateway/watchdog-console.bat` 或机器重启触发自启，会以**旧常量**起回看门狗并重建根 `logs/`（`ledger_watchdog.py:190` open 即建文件）。建议 W1 加半句「窗口内禁二次启动（含开机自启／控制台快捷方式）」。窗口为有人值守操作，风险低。
- **R-O-6 §二 `plugins/` 关键事实漏 `plugins/llm_probe.py`**。L67 写「`plugins/__init__.py` 15 行 + `comfy_split/` 17 枚 `.py`」；现读 `git ls-files plugins | grep -c '\.py$'` ＝ **19** ＝ `plugins/__init__.py`＋`plugins/llm_probe.py`＋`comfy_split/` 17 枚（后者 17 数目本身正确）；`docs/STRUCTURE.md` 的 plugins 行亦写 `llm_probe.py + comfy_split/`。建议补「＋`llm_probe.py`」。
- **R-O-7 §一 `.playwright-cli` 行「（入链提交 `83f08d8`，2026-12-15）」日期口径混写**。`git log -1 --format='%ad' 83f08d8` ＝ **2026-12-16 20:21:20 +0800**（提交主题 `TK-UNIGW-TSPLIT-20261216-1`）；2026-12-15 是 8 件快照文件名日期。建议写「快照日 2026-12-15／入链 `83f08d8`（2026-12-16）」。
- **R-O-8 票 3 验收首条命令的读数歧义**。L313 写 `grep -rn "@here/data" bootstrap.py gateway/paths.py` → 「`bootstrap.py` 零命中（`gateway/paths.py:7` 为 docstring 示例，属禁改面、可留）」——命令本身会输出 `gateway/paths.py:7` 一行（现读 `:7` ＝ `@here/data          -> <directory containing the config file>/data`），agg 读数非零。建议拆成单件命令 `grep -rn "@here/data" bootstrap.py`（期望零命中），paths.py 另列「允许留」清单。

---

## 四 换件窗口 W1–W8 可执行性与竞态（逐 W 复验）

| 步 | 设计件动作 | 现读复验 | 竞态判定 |
|---|---|---|---|
| W1 | 停**全部** `ledger_watchdog.py` 实例；禁「停一枚等一枚」；禁在线搬 | 在岗 2 枚（70988 → 53292，创建时间同 2026/12/26 5:35:48）；53292 子链 `cmd 34648 → collector_proxy 6936`；`logs/ledger-watchdog.log` mtime 16:49（在写） | **必要且正确**：一枚持锁、一枚 `--lock-wait` 候补（`:1365-1383`＋VBS `:12-14`），逐停必被接管。**无隐形第三重**：自启链 `watchdog-console.bat:22 → watchdog-launcher.py` 现读锁占即 `sys.exit(0)`（`:59-67`），不驻留 tail 接管（旧行为仅在 `.workbuddy/memory/2026-11-22.md` 记忆件，非现行代码）；`Get-CimInstance` 现读亦无 `watchdog-launcher.py` 驻留进程 |
| W2 | 判锁口 `127.0.0.1:43176` bind 成功 | 我独立跑只读 bind 探针 → **`WinError 10048`（BUSY）**，与设计件「现读 BUSY」一致；探针即试即关，无残留 | 可判可过（W1 后应 FREE）。注：`netstat` 不列该口（bind-only、非 listen），**判据须用 bind 探针，不能用 netstat**——设计件取 bind 同形制 correct |
| W3 | `mkdir -p .work/logs`（或整目录 `mv`） | `.work/logs` 现读缺位（`ls -d` rc=2）；`.work` 现存 6 条目 | 前置必需，取「不自某 makedirs」口径 correct |
| W4 | 根 `logs/` 26 件 move → `.work/logs/` | `ls -1 logs | wc -l` ＝ **26** | W1 后无写者（唯一写者＝看门狗 `:190`/`:709`），同盘 move 可成 |
| W5 | 代码已改（写域 9 处代码行），先改后起 | 9 处/4 文件计数核实（§一 B-4） | 顺序正确：文件先迁、代码后改之间不得起进程 |
| W6 | 起看门狗 | `start.bat:12`（`start … "%PY%" gateway\ledger_watchdog.py`）、`watchdog-console.bat:22`（launcher）、`python gateway/ledger_watchdog.py` 三条入口现读均在 | 无需改 → 起后探活有效 |
| W7 | `/health` 200 ＋ `.work/logs/ledger-watchdog.log` 新 `heartbeat ok` 行 | 心脏行出处现读在 `ledger_watchdog.py:1453`（`log_fn("heartbeat ok: probe %d up, …")`）；探针判据 `safeload_probe.py:13`＋`HEARTBEAT_NEEDLE`（`:58`）在册 | 可判；`grep -c` 递增可机检 |
| W8 | 根 `logs/` 仍缺位；`/ext.json` 可用；回流登记读数 | collector_proxy 侧 `/ext.json` 路由现读在册（`collector_proxy.py:1257` 路由表 `"ext": "/ext.json"`；`:1416/:1438` 提及同一路由） | 可判 |
| 探针副作用 | 票 2 判据 4 注记 `safeload_probe.py` ③ 臂 `touch relaunch-now.flag` | 现读：`arm_wake()` 在 `:140`，touch 逻辑在 `:154-157` 段，docstring ③ 臂在 `:16-19`，`--wake-timeout-s` 缺省 `15.0`（`:184`） | 注记与行号属实；本席本次**未跑该探针**（避免落 touch），改以代码现读核 |

**竞态结论**：W1→W8 顺序无竞态；「停全量 → 锁空 → 建目录 → 迁 → 改码 → 起 → 探活 → 收尾」是唯一无幽灵日志的偏序。残留敞口＝R-O-5（窗口内人为二次启动）。

---

## 五 现读留痕（选摘；均为只读，复跑未落盘）

```
git status --porcelain                                -> 2 行（两枚 .collab 未跟踪件；无 M/A/D）
git rev-parse HEAD                                    -> bd1431d35d0ae3864f2ae0a1872de23c76b99100
ls -1A | wc -l ; 目录数                                -> 39 ；24 目录（+15 文件）
git ls-files | grep -v / | wc -l ; 去 config.json.example -> 12 ; 11
git ls-files | awk -F/ 'NF>1{print $1}' | sort | uniq -c  -> .collab 1292 / .playwright-cli 8 / config-examples 2 / docs 17 / eval 57 / gateway 20 / legacy 5 / models 1 / monitor 6 / plugins 26 / reporting 3 / service-examples 3 / tests 51 / tools 1
git ls-files gateway | wc -l ; grep -c '\.py$'        -> 20 ; 18（非 .py：benchmark-registry.json、watchdog-console.bat）
wc -l docs/STRUCTURE.md                               -> 155
.venv\Scripts\python.exe tests/selftest_comfy_split_parity.py    -> RESULT: 93 passed, 1 failed（FAILED: P1 blob pin split_gateway.py）
.venv\Scripts\python.exe tests/selftest_watchdog.py              -> RESULT: 93 passed, 2 failed（relaunched pid is the fake service / wake flag triggers fast relaunch）
C:\ProgramData\anaconda3\python.exe tests/selftest_watchdog.py   -> RESULT: 94 passed, 1 failed（wake flag triggers fast relaunch）
.venv\Scripts\python.exe tests/selftest_safeload_probe.py        -> RESULT: 17 passed, 2 failed（G-SL5 neighbor selftest_watchdog.py green / G-SL5 neighbor selftest_p5gate_samecard.py green）
.venv\Scripts\python.exe tests/selftest_watchdog_heartbeat.py    -> RESULT: 12 passed, 0 failed
tests/selftest_comfy_split_parity.py:960              -> ("46ef4c7a75cf88b15d5647375f0445404d28c11f", "M-E")
git ls-files -s plugins/comfy_split/split_gateway.py  -> 100644 7c0313b33b03ece500e1d2a82a669c7f779c6c8d 0
git hash-object plugins/comfy_split/split_gateway.py  -> 7c0313b33b03ece500e1d2a82a669c7f779c6c8d
git show --numstat d3d749a -- plugins/comfy_split/split_gateway.py -> 2  2
git show d3d749a -- tests/selftest_comfy_split_parity.py           -> 零 diff（输出仅 commit 头 8 行）
git log -1 --format='%h %ad' 83f08d8 --date=iso        -> 83f08d8 2026-12-16 20:21:20 +0800
git ls-files .playwright-cli                          -> 8 件（page-2026-12-15T04-46-35-572Z … 05-31-21-003Z，与设计件 L102 所列 8 名逐一相同）
ls -1A .playwright-cli | wc -l                        -> 11
git check-ignore -v .playwright-cli                   -> rc=1（无命中）；grep -n playwright .gitignore -> rc=1
ls -1 logs | wc -l ; ls -lt logs | head -1            -> 26 ；ledger-watchdog.log 2026-12-31 16:49
ls -d .work/logs                                      -> 不存在（rc=2）；ls -1A .work -> bench_out cache comfy-split-leg facade_cache facade_profile_events.jsonl ledger
git check-ignore -v logs/ .work/logs/                 -> .gitignore:33:logs/ ; .gitignore:16:.work/
config.json 键面（json.load）                          -> 41 键，无任何 *log* 键；out_dir=@here/.work/ledger；guard_services=[llm-basalt,llm-strata,comfy-1001]
gateway 侧 logs 字面 grep                              -> :97 :101 :231 :232 :462 :698 :946（lw）／:13 :29 :44 :46（sp）／:28（launcher）／switch_proxy:305 :392；bat 面 :12（GBK 二进制命中）
docs 侧 logs 字面 grep                                 -> STRUCTURE.md:14 :66 ；watch-guard-contract.md:36；README/INSTALL/MANIFEST/CHANGELOG 零命中
grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/ -> 19 行（与 F-4 口径逐行对上）
python 精确计数（README 6+2 / INSTALL 3+1 / pr 3 / 服务样例 4） -> 16+3 = 19
grep -rn "playwright" gateway plugins docs tests reporting monitor README.md INSTALL.md -> 0
grep -rn "migrate-mmd-models"（多目录+MANIFEST）        -> 0 ；grep -rn "tools/" gateway plugins docs tests reporting monitor eval -> 0
grep -rn "sys.path.insert" gateway plugins | wc -l/-l -> 14 行 / 11 文件 ；grep -rn '^from \.' -> 0
wc -l gateway/__init__.py plugins/__init__.py plugins/comfy_split/__init__.py -> 15 15 20
grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' 三件              -> 4 行（修正命令后）
grep -n 'LOG_DIR = \|LOG_PATH = \|^LOG = '（设计件现文命令）-> 5 行（含 ledger_watchdog.py:103）
bind 127.0.0.1:43176（只读试占即放）                     -> WinError 10048 BUSY
Get-CimInstance Win32_Process                         -> 70988(.venv,父66176) 2026/12/26 5:35:48 → 53292(anaconda,父70988) 同刻 → 34648 cmd /c start-proxy.bat --no-pause → 6936 collector_proxy；无 watchdog-launcher.py 驻留
netstat -ano | :8080                                  -> 0.0.0.0:8080 LISTENING 6936（+:43176 无 listen 条目＝bind-only）
Startup(用户)                                          -> 仅 "Token Ledger 看门狗控制台.lnk" → …\gateway\watchdog-console.bat
Startup(全用户) / HKCU Run / HKLM Run                   -> 无 Token Ledger 条目
git ls-files legacy                                    -> 5 枚（含 startup_bat_backup_20261123/ 2 枚：….bat.fromStartup、….vbs.disabled.fromStartup）
```

复跑后状态核对：`git status --porcelain` 仍 2 行、`ls -1 logs | wc -l` 仍 26、`ls -1A | wc -l` 仍 39、`relaunch-now.flag` mtime 仍 `Dec 15 14:12` —— **复验零副作用**。

---

## 六 红线面核验（第 3 项要求）

- 现读 `git status --porcelain` ＝ **2 行**，两件均在授权面内：`.collab/architect/ROOT-CONVERGE-20261231.md`（架构席写域）与 `.collab/audits/QA-ROOT-CONVERGE-DESIGN-20261231.md`（本席写域）。
- **无已修改（` M`/`M `）文件、无已暂存条目、无删除、无仓根新增件** ⇒ 设计件「只出设计·零代码改动·零配置改动·零重启·零提交」在其自身面成立；本席复验亦零写入（唯一写入＝本件）。
- 本件落位 `.collab/audits/`（授权写域），未触代码域／`docs/`／`.archive/`／`tests/`／`.scratch/`。

---

## 七 处置建议（供主理人裁）

1. R-B-1、R-B-2 均为**一句话级订正**（不改方案、不改三票拆分、不改 12 处/6 文件写域），请架构席原地改后由本席点对点复核该两处（可只复这两行，不需再全篇复验）。
2. B-1 既存红（parity P1 blob pin ＋ watchdog／safeload_probe 册）已在设计件定性与分流（不属本结构票写域）；建议主理人另立缺陷票承接 parity 钉随滚（`plugins/comfy_split/split_gateway.py` ↔ `tests/selftest_comfy_split_parity.py:960`），与结构三票并行、不混窗。
3. 票 1／票 2／票 3 的写域与判据在 R-B-1 改后即可作为施工票底稿；票 2 的 W1–W8 建议照录并补 R-O-5 半句。

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，未引用任何外部契约主张；全部锚点与读数为本仓文件/行号/命令现读复算，四册跑册读数由本席本轮独立复跑（非转引上轮审计件）。按义务面如实登记缺槽行例外——内部审计结论件，不外发。

# RTN · TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1 工程师回流件（仓根收敛 · 票 2「收 `logs/` 入 `.work/logs`」含换件窗口 W1–W8）

- 席位：工程师（rootconverge-t2-eng）· 一票一新鲜实例 · 票间串行
- 派单：主理人 2026-12-31（派工口径要点；与设计件冲突以设计件正文为准）
- 设计依据：`.collab/architect/ROOT-CONVERGE-20261231.md` **§3.2「窗口可执行序列」L158-169 ＋ §六 票 2 L289-308**；设计件已过三轮 QA（盲审＋复验＋复验2，终判 PASS）
- 基线 HEAD：`463ddec9c97b4916891ee7add6231004c8aeb7f2`（**与派单文书所载 `2e27247` 不同**——现读 `git log`：`2e27247` 为 `463ddec` 的父提交，`463ddec` 主题 `audit: 票1 ROOT-CONVERGE-T1 独立验收件单件补链（ROOT-CONVERGE-T1-QA: PASS，零正文改动）`，即另席在本票派单后落的票 1 验收补链笔。`git merge-base --is-ancestor 2e27247 HEAD` 为真，两值同源、无分叉；开工时 `git status --porcelain` 为空、`origin/main` ahead/behind ＝ 0/0）
- 回流四型：**完成**——写域 12 处 / 6 文件 ＋ **1 枚随修锚钉**（`tests/selftest_watchdog.py`，主理人裁 甲 授权滚钉）＝ **7 文件**；换件窗口 W1–W8 已闭合、运行态健康；判据 1–7 逐条实跑，判据 6 经滚钉＋现场清理后与设计件参考基线（93/2 或 94/1）吻合，详见 §五、§六、§七.9
- 探活状态：换件窗口已执行（停 2 枚看门狗 → 迁日志 → 改码 → 起 1 枚看门狗）；**8080／8787／1101／2001／3001 零触碰**

---

## 一 窗口前基线（W1 之前）

| 项 | 读数 | 取法 |
|---|---|---|
| 窗口起始时间戳 | **2026-12-31T17:34:47+0800** | `date +%Y-%m-%dT%H:%M:%S%z` |
| HEAD | `463ddec9c97b4916891ee7add6231004c8aeb7f2` | `git rev-parse HEAD` |
| `git status --porcelain` | **空（0 行）** | 工作树 clean（票 1 验收件已由另席入链，无遗留未跟踪件） |
| 分支 | `main`，`origin/main...HEAD` ＝ `0 0` | `git rev-list --left-right --count` |
| 在岗 `ledger_watchdog.py` | **2 枚**：pid **70988**（`.venv\Scripts\python.exe …\gateway\ledger_watchdog.py`）、pid **53292**（`C:\ProgramData\anaconda3\python.exe …\gateway\ledger_watchdog.py`）；两枚 CreationDate 同为 **2026/12/26 05:35:48** | `Get-CimInstance Win32_Process` 按 `Name -match 'python'` ＋ `CommandLine -match 'ledger_watchdog\.py'` 过滤（**注**：不加 `Name` 过滤会多出工具自身的 powershell 包装进程，属假阳性，已排除） |
| 根 `logs/` | **26 件**（名＋大小清单落 `.scratch/TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1/logs-pre-manifest.tsv`，非入链） | `ls -1l logs` |
| `.work/logs` | **缺位**（`ls -d .work/logs` → `No such file or directory`，rc=2） | 同上；`.work` 现读 6 条目＝`bench_out, cache, comfy-split-leg, facade_cache, facade_profile_events.jsonl, ledger` |
| 心跳计数（迁前） | `grep -c "heartbeat ok" logs/ledger-watchdog.log` ＝ **5288**；该件 mtime `2026-12-31 17:29:49.707` | 活件、随看门狗追加 |
| 探活 | `/health` 8080＝**200**、8787＝**200**、`/ext.json`＝**200** | `curl -o /dev/null -w '%{http_code}'` |
| 四册守卫册改前基线 | 见 §五 | `.venv\Scripts\python.exe` |

## 二 换件窗口 W1–W8 逐项读数

| 步 | 时刻 | 动作（实跑） | 判据读数 | 判 |
|---|---|---|---|---|
| **W1** | 17:37:58.974 → 17:38:00.318 | 锁窗：**同一时刻全部停** —— 单条 `Stop-Process -Id 70988,53292 -Force` 一次发两枚，**未用 `/T` 杀树、未逐停**（`--lock-wait` 热备语义见 `gateway/ledger_watchdog.py:1366-1383`） | 停后立刻 `Get-CimInstance Win32_Process`（`Name -match 'python'` ＋ `CommandLine -match 'ledger_watchdog\.py'`）→ **REMAIN_COUNT=0**；随后 `/health` 8080＝**200**、8787＝**200**（两枚守护进程未受牵连，无 `/T` 连坐） | 过 |
| **W2** | ~17:38:05 | 判锁口空闲：`socket.bind(('127.0.0.1',43176))` | **attempt 1 即 BIND OK → 43176 FREE**（未重试、未等）；**未用 `netstat` 作旁证**（该口 bind-only 非 listen，netstat 不列） | 过 |
| **W3** | 17:38:07.762 → 17:38:07.943 | `mkdir -p .work/logs`（**未依赖** `ledger_watchdog.py:104` 的 `os.makedirs`，那只要 W6 之后才跑） | `mkdir` rc=0；`ls -ld .work/logs` → `drwxr-xr-x … .work/logs` | 过 |
| **W4** | 17:38:10.436 → 17:38:11.260 | 26 件逐件 `mv -n logs/<f> .work/logs/<f>`（同盘 move、零拷贝、不删证据）；迁毕 `rmdir logs` | 迁前 `ls -1A logs`＝26（**无 dotfile**）；迁后 `ls -1A .work/logs`＝**26**；`ls -1A logs`＝0 且 `rmdir logs` rc=0 → `ls -d logs` → `No such file or directory`；**逐件名＋大小对账**：`diff logs-pre-manifest.tsv logs-post-manifest.tsv` → **IDENTICAL（rc=0）** | 过 |
| **W5** | ~17:38:20 → 17:39:10 | 改码：4 个代码文件 9 处 ＋ 2 个文档文件 3 处 ＝ **12 处 / 6 文件**（逐点见 §四）；`py_compile` 三枚 `.py` rc=0 | `git diff --name-only` ＝ 6 文件（⊂ 写域）；`git diff --numstat` ＝ 12 增 12 删；`git diff --stat -- plugins tests reporting monitor models` **空**；零 `.json` 改动 | 过 |
| **W6** | 17:39:15 | 起看门狗（**脱离工具进程树**）：`.venv\Scripts\python.exe` 作启动器跑 `subprocess.Popen([anaconda_py, "gateway\\ledger_watchdog.py"], cwd=仓根, creationflags=0x1000208, close_fds=True, stdin/stdout/stderr=DEVNULL)` | 启动 pid ＝ **92088**；`creationflags` ＝ `DETACHED_PROCESS(0x8)｜CREATE_NEW_PROCESS_GROUP(0x200)｜CREATE_BREAKAWAY_FROM_JOB(0x1000000)` ＝ 0x1000208（**未用 `CREATE_NEW_CONSOLE`，未混用管道重定向**）；**未改环境**（Popen 未失败，未走干净环境退路）；起后等 8s 判：看门狗进程在场 **1 枚**（pid 92088，PPID 113572，CREATED 2026/12/31 17:39:15）、`/health` 8080＝**200**、8787＝**200** | 过 |
| **W7** | 17:39:37 → 17:39:38 | 探活：`/health` ＋ 心跳行 ＋ 探针 | `/health` 8080＝**200**；`.work/logs/ledger-watchdog.log` 出现新 `heartbeat ok` 行，**mtime 2026-12-31 17:39:15.433 晚于 W6（17:39:15）**；`grep -c "heartbeat ok"` **5288 → 5289（+1）**；`python gateway/safeload_probe.py` → **rc=0，三臂 ALL PASS**（见 §三） | 过 |
| **W8** | 17:39:41 | 收尾核对 | 根 `logs/` **仍缺位**；`GET /ext.json`（8080）＝**200**；`/health` 8080＝200、8787＝200；`.work/logs` 26 件；`git status --porcelain` ＝ 6 行 ` M `（写域 6 文件） | 过 |

### W1 停掉的 pid 列表

| pid | 解释器 | CommandLine | 处置 |
|---|---|---|---|
| **70988** | `.venv\Scripts\python.exe` | `…\.venv\Scripts\python.exe …\gateway\ledger_watchdog.py` | `Stop-Process -Force`（与 53292 同一次调用） |
| **53292** | `C:\ProgramData\anaconda3\python.exe` | `"C:\ProgramData\anaconda3\python.exe" …\gateway\ledger_watchdog.py` | 同上 |

停后 REMAIN_COUNT＝0；未触及 `collector_proxy.py`(8080)、LLM 引擎(8787)、comfy 侧任何进程。

### W6 起进程登记

- **pid ＝ 92088**，`C:/ProgramData/anaconda3/python.exe C:/Work/Projects/token-ledger-proxy\gateway\ledger_watchdog.py`
- **解释器 ＝ `C:\ProgramData\anaconda3\python.exe`**（与 W1 停掉的 53292 同解释器；启动器进程用 `.venv\Scripts\python.exe` 仅作 Popen 发起方，非看门狗本体解释器）
- **启动通道 ＝ python `subprocess.Popen` ＋ `DETACHED_PROCESS｜CREATE_NEW_PROCESS_GROUP｜CREATE_BREAKAWAY_FROM_JOB`**（未用 `explorer.exe start.bat`；未用 `start.bat`／`watchdog-console.bat`／`watchdog-launcher.py`）
- 窗口内**未人为二次启动**（W1–W5 期间零 `start.bat`／`watchdog-console.bat`／`watchdog-launcher.py` 调用）
- 起后看门狗自写启动行（`.work/logs/ledger-watchdog.log`）：`[2026-12-31 17:39:15] watchdog started; pid=92088; probe=127.0.0.1:8080; interval=5s (live from config); …; python=C:\ProgramData\anaconda3\python.exe; lock=43176; wake=…\relaunch-now.flag` —— **`python=` 与所选解释器一致，`wake=` 锚在仓根**

### 窗口后持续观测（收尾复验）

- 17:51:17 复读：`/health` 8080＝200、8787＝200、`/ext.json`＝200；根 `logs/` 仍缺位；`.work/logs` 仍 26 件；`grep -c "heartbeat ok"` ＝ **5290**（5289 → 5290，与 `gateway/ledger_watchdog.py:1451` 的 600s 节律对齐：17:39:15 → 约 17:49 后下一拍）

## 三 探针读数（判据 4）与副作用登记

```
$ .venv\Scripts\python.exe gateway/safeload_probe.py      # 17:39:37 → 17:39:38
lock arm PASS: lock port 43176 busy (watchdog resident)
heartbeat arm PASS: last 'heartbeat ok' age 23s (<= 1200s threshold, 600s rhythm)
wake arm PASS: guard loop answered the wake flag within 15.0s (ring alive)
safeload probe: ALL PASS (rc=0)
```

- **参数面现读**：该探针只有 `--config` / `--log` / `--wake-timeout-s` 三个选项，**无可跳第 ③ 臂的开关**（`gateway/safeload_probe.py:182-186` 现读）⇒ 按设计件**跑全量**。
- **副作用（设计件 QA O-5 已预告，实测确认）**：第 ③ 臂 `touch relaunch-now.flag`（`:140-175`）——该件窗口前已存在（mtime 原为 `Dec 15 14:12`），跑后 mtime 更新为 **2026-12-31 17:39:37.765**；并触发看门狗一轮提前探活，`.work/logs/ledger-watchdog.log` 新增一行 `[2026-12-31 17:39:37] wake flag touched -> probing now`。该 flag 为 `.gitignore:22` 已忽略件，不入链、不扰 `git status`。**探针只在窗口内跑了一次，未在窗口外当只读检查跑**。

## 四 改动逐点对照（写域 12 处 / 6 文件 ＋ 随修钉 1 处 ＝ 7 文件）

| # | 文件:行 | 改前 | 改后 | 面 |
|---|---|---|---|---|
| 1 | `gateway/ledger_watchdog.py:97` | `# 包根＝config/logs/flag 锚` | `# 包根＝config / .work/logs / relaunch-now.flag 三锚` | 注释（等号左侧与对齐空白原样保留） |
| 2 | `gateway/ledger_watchdog.py:101` | `LOG_DIR = os.path.join(PKG_ROOT, "logs")` ＋尾注 `every log file lives under logs/` | `LOG_DIR = os.path.join(PKG_ROOT, ".work", "logs")` ＋尾注 `every log file lives under .work/logs/` | **常量**（尾注同行为可选改，已改，不增写域行） |
| 3 | `gateway/ledger_watchdog.py:698` | docstring `logs/guard-<name>.log` | docstring `.work/logs/guard-<name>.log` | 文档串（**本处触 F-3 锚钉，见 §六 B-1**） |
| 4 | `gateway/safeload_probe.py:13` | `② 心跳尾读＝logs/ledger-watchdog.log 尾窗内` | `② 心跳尾读＝.work/logs/ledger-watchdog.log 尾窗内` | 文档串 |
| 5 | `gateway/safeload_probe.py:29` | `Usage（…从仓根 config.json/logs/ 派生）` | `Usage（…从仓根 config.json / .work/logs 派生）` | 文档串 |
| 6 | `gateway/safeload_probe.py:44` | `# 仓根＝config/logs 锚` | `# 仓根＝config / .work/logs 两锚` | 注释 |
| 7 | `gateway/safeload_probe.py:46` | `LOG_PATH = os.path.join(PKG_ROOT, "logs", "ledger-watchdog.log")` | `…os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")` | **常量** |
| 8 | `gateway/watchdog-launcher.py:28` | `LOG = os.path.join(ROOT, "logs", "ledger-watchdog.log")` | `…os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")` | **常量**（**该件内死常量**，见 §七-2） |
| 9 | `gateway/watchdog-console.bat:12` | `echo     服务请从运行树里启动（含 config.json 和 logs/ 的那一份）。` | `…（含 config.json 和 .work/logs/ 的那一份）。` | 文案（**GBK 字节面原地写回**，见下） |
| 10 | `docs/STRUCTURE.md:14` | `…（历史备份，整体 gitignore）· \`logs/\` · 根级 \`config.json\`…` | 删该行 `logs/` 字面（`.work/` 括号内已写「运行态账本/日志」，收口后单源） | 规范 |
| 11 | `docs/STRUCTURE.md:66` | `内代码的 config/logs/relaunch-now.flag 三锚` | `内代码的 \`config\` / \`.work/logs\` / \`relaunch-now.flag\` 三锚`（斜杠分隔） | 规范（原句「全部上溯锚**包根**＝仓根」零改） |
| 12 | `docs/watch-guard-contract.md:36` | `std 追加 logs/guard-<name>.log` | `std 追加 .work/logs/guard-<name>.log` | 契约 |
| **13** | **`tests/selftest_watchdog.py:1218`**（原 `:1213`，因上方插入 5 行注而上移）＋ `:1212-1216` 随修注 5 行 | `"launch_guarded": "9c0f5c23"` | `"launch_guarded": "b1876c74"` ＋ 滚正注 5 行 | **随修锚钉（票面增补，主理人裁 甲 授权；见 §七.9）** |

**`.bat` 编码硬约束实测（逐字节）**

| 项 | 改前 | 改后 | 结论 |
|---|---|---|---|
| 字节数 | 792 | 798（+6 ＝ `.work/` 6 字符） | 符合单行替换增量 |
| UTF-8 BOM | 无 | 无 | 保持 |
| CRLF 数 | 23 | **23** | 保持 |
| LF 数 / 裸 CR | 23 / 0 | 23 / 0 | 保持 |
| `split(b'\r\n')` 段数 | 24 | **24** | 行数仍 24 |
| 第 12 行 `decode('gbk')` | 含 `logs/` | 含 `.work/logs/` | 目标命中 |
| `git diff --numstat` 该件 | — | **1 增 1 删**（无整文件重写） | 过 |

写回方式：python `open(...,'rb')` → `split(b'\r\n')` → 第 12 行 `decode('gbk')` 替换 → `encode('gbk')` → `join` 回写；**未以 UTF-8 重存、未改造行尾**。

**行尾保持自证（另 5 文件）**：`git show HEAD:<f>`（仓内 blob 为 LF 归一形）与工作树对比，`ledger_watchdog.py` 1594 CRLF、`watchdog-launcher.py` 66 CRLF＋BOM、`docs/STRUCTURE.md` 155 CRLF 与改前逐值一致；`safeload_probe.py`、`watch-guard-contract.md` 为 LF-only、改前改后同（`git diff` 的 `LF will be replaced by CRLF` 告警系 `core.autocrlf` 对 blob 归一化的既有提示，非本席引入）。各件字节增量与 12 处替换逐字符吻合（`ledger_watchdog.py` +47、`safeload_probe.py` +33、`watchdog-launcher.py` +9、`STRUCTURE.md` +5、`watch-guard-contract.md` +6、`.bat` +6）。

## 五 验收判据 1–7 逐条读数（禁写「全绿／零红」）

### 判据 1 — 旧拼法零命中

命令（设计件原文，含三段 OR）**按原样跑得 2 命中**，逐段分解后判明为**第三段自命中新写法**的假红：

| 段 | 命令 | 读数 |
|---|---|---|
| alt1 | `grep -rn 'PKG_ROOT, "logs"' gateway/ --include="*.py"` | **ZERO** |
| alt2 | `grep -rn 'ROOT, "logs"' gateway/ --include="*.py"` | **ZERO** |
| alt3 | `grep -rn '"logs", "ledger-watchdog' gateway/ --include="*.py"` | **2 行**：`safeload_probe.py:46`、`watchdog-launcher.py:28` —— 两行均已是新写法 `".work", "logs", "ledger-watchdog.log"`，**子串本身含 `"logs", "ledger-watchdog`**，故 alt3 对改后新形态恒命中，**无法区分新旧**（结构性自命中，非真实残留） |

**严格判别式（本席自造，替代口径）**：python 遍历 `gateway/*.py` 全部 `"logs"` 字面，判其前一实参是否为 `".work"` ⇒
**`"logs"` 字面共 3 处，非 `".work"` 前缀者 0 处**（3 处＝`ledger_watchdog.py:101`、`safeload_probe.py:46`、`watchdog-launcher.py:28`）。**旧拼法绝迹成立。**

> 偏差登记：判据 1 的**命令原文**不可达零（alt3 自命中），设计件 §3.2「旧拼法零命中」的**意图**经上述严格判别式证成。请 QA 采严格判别式或删 alt3。

### 判据 2 — 常量行（带行首锚）＋字面面人工核对

`grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → **恰 4 行**：

| 行 | 内容 | 含 `".work"`？ |
|---|---|---|
| `ledger_watchdog.py:101` | `LOG_DIR = os.path.join(PKG_ROOT, ".work", "logs")   # …` | **含** |
| `ledger_watchdog.py:102` | `LOG_PATH = os.path.join(LOG_DIR, "ledger-watchdog.log")` | **不含**（派生行、零改动，据实写明，**不写「四行均含」**） |
| `safeload_probe.py:46` | `LOG_PATH = os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")` | **含** |
| `watchdog-launcher.py:28` | `LOG = os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")` | **含** |

- **反例自证**：无行首锚的旧写法 `grep -n "LOG_DIR = \|LOG_PATH = \|^LOG = "` 同批跑得 **5 行**（子串命中 `:103 _CRASH_LOG_PATH`）＝假红，R-B-1 改法成立。
- **字面面人工核对**（`grep -n 'logs' <5 文件>`）残存命中**逐行归类**：

| 类 | 行 | 判定 |
|---|---|---|
| (a) `.work/logs` 新组合 | `ledger_watchdog.py:97,101,698`；`safeload_probe.py:13,29,44,46`；`watchdog-launcher.py:28`；`watchdog-console.bat:12`（GBK 解码核） | 允许 |
| (b) 无路径语义 | `guard-%s.log`（`ledger_watchdog.py:709`，`LOG_DIR` 派生、零改动） | 允许 |
| (c) 纯文件名 | `switch_proxy.py:392` `Check ledger-watchdog.log and …`（**本票不改**，见 §七-1；该行无 `logs` 子串，故不在本次 `logs` grep 命中内，单列核对） | 允许 |
| (d) 英文词形 | `ledger_watchdog.py:231`（`re-logs at most once`）、`:232`（`logs immediately`）、`:462`（`them in logs so every view`）、`:946`（`additionally logs one`）、`switch_proxy.py:305`（`only logs on completion`） | 允许 |

- **两行注释新措辞已核**：`ledger_watchdog.py:97` ＝ `# 包根＝config / .work/logs / relaunch-now.flag 三锚`；`safeload_probe.py:44` ＝ `# 仓根＝config / .work/logs 两锚`（均斜杠分隔）。
- **`ledger_watchdog.py:101` 同行尾注**已顺手改为 `every log file lives under .work/logs/`（同行内改注释，不增写域行）。

### 判据 3 — 目录与忽略规则

| 项 | 读数 |
|---|---|
| 根 `logs/` | `ls -d logs` → `No such file or directory`（**缺位**） |
| `.work/logs/` | **26 件**，逐件名＋大小与迁前清单 `diff` **IDENTICAL** |
| `.work/logs/ledger-watchdog.log` | 存在；mtime **2026-12-31 17:39:15.433** 晚于 W6（17:39:15）；收尾 17:51 复读仍在写（心跳 5290） |
| `git check-ignore -v .work/logs/x` | `.gitignore:16:.work/	.work/logs/x`（命中；`:33:logs/` 亦在册，`git check-ignore -v logs` 仍命中该行） |

### 判据 4 — 窗口探活

| 项 | 读数 |
|---|---|
| `GET /health` | 8080＝**200**、8787＝**200**（窗口后 17:39:26 / 17:39:41 / 17:51:17 三次复读均 200） |
| `grep -c "heartbeat ok" .work/logs/ledger-watchdog.log` | 迁前 **5288** → W7 **5289** → 17:51 **5290**（**递增**） |
| `gateway/safeload_probe.py` 心跳臂 | **PASS**（三臂 ALL PASS，rc=0，原文见 §三；副作用已登记） |

### 判据 5 — §四白名单与包边界机检

| 命令 | 期望 | 实测 | 判 |
|---|---|---|---|
| `git ls-files \| grep -v / \| grep -v '^config.json.example$' \| sort` | 11 行 | **11 行**（`.gitignore CHANGELOG.md INSTALL.md MANIFEST.md README.md bootstrap.py requirements.txt start-daily-report.bat start-proxy.bat start.bat start.sh`） | 过 |
| `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py" \| wc -l` | 14 | **14** | 过 |
| `grep -rln "sys.path.insert" gateway/ plugins/ --include="*.py" \| wc -l` | 11 | **11** | 过 |
| `grep -rn '^from \.' gateway/ plugins/ --include="*.py"` | 零命中 | **0** | 过 |

### 判据 6 — 守卫册回归（与基线对表）

**跑册解释器：`.venv\Scripts\python.exe`（Python 3.11.5）**，全部轮次同一解释器；**未用 anaconda 复核**（两读数分列一节从缺——只有一套解释器读数）。

本册读数分**四段**留档（禁只引末值）：

| 段 | 时点 | 册 | RESULT | 逐行 PASS/FAIL | 失败名 |
|---|---|---|---|---|---|
| ① 改前基线（**含 B-2 环境残留污染**） | 17:35–17:37 | parity | `93 passed, 1 failed` | 97 / 1 | `P1 blob pin split_gateway.py` |
| | | **watchdog** | **`92 passed, 3 failed`** | **92 / 3** | `relaunched pid is the fake service`、`wake flag triggers fast relaunch`、`E-arm throwaway port/lock free after cleanup` |
| | | safeload | `17 passed, 2 failed` | 17 / 2 | `G-SL5 neighbor selftest_watchdog.py green`、`G-SL5 neighbor selftest_p5gate_samecard.py green` |
| | | heartbeat | `12 passed, 0 failed` | 12 / 0 | — |
| ② 改后·钉未滚（2 轮） | 17:40–17:44 | parity | `93 passed, 1 failed` | 97 / 1 | 同名（**逐字未变**） |
| | | **watchdog** | **`91 passed, 4 failed`（两轮同）** | **91 / 4** | 上述两项既存红 ＋ `abs-bat no-cwd-key -> …port up (E-arm)`（B-2）＋ **`F-3 named arm body hashes == ANCHOR (16 pins)`（B-1）** |
| | | safeload | `17 passed, 2 failed` | 17 / 2 | **失败名逐字未变** |
| | | heartbeat | `12 passed, 0 failed` | 12 / 0 | **逐字未变** |
| ③ **滚钉＋现场清理后（终读数）** | 17:53–17:55 | parity | `93 passed, 1 failed` | 97 / 1 | 同名（**逐字未变**） |
| | | **watchdog · RUN1** | **`94 passed, 1 failed`** | **94 / 1** | `relaunched pid is the fake service` |
| | | **watchdog · RUN2** | **`93 passed, 2 failed`** | **93 / 2** | `relaunched pid is the fake service`、`wake flag triggers fast relaunch` |
| | | safeload | `17 passed, 2 failed` | 17 / 2 | `G-SL5 neighbor selftest_watchdog.py green`（邻册仍 1 红故该格仍红，报因＝`relaunched pid is the fake service`）、`G-SL5 neighbor selftest_p5gate_samecard.py green` |
| | | heartbeat | `12 passed, 0 failed` | 12 / 0 | — |

**对表结论（逐条给实测，不写「全绿／零红」）**

- **设计件参考基线 ＝ `selftest_watchdog.py` 93/2 或 94/1**。段③两遍终读数 **94/1 与 93/2**，**与参考基线吻合**（差在 `wake flag triggers fast relaunch` 那格偶发红——RUN1 绿 RUN2 红，即该册在册的时序偶发项）。
- **F-3 锚钉**：段③两遍均 `PASS … drift={}`（滚钉前为 `FAIL`，drift 含 `launch_guarded`）。
- **E-arm 两格**：段③两遍均 `PASS abs-bat no-cwd-key -> watchdog real launch port up (E-arm)` ＋ `PASS E-arm throwaway port/lock free after cleanup` —— **恢复常态**（段①/② 的翻面系 B-2 环境残留所致，见 §六 B-2）。
- **parity**：三段（①/②/③）均 `93 passed, 1 failed`，逐行 97/1，失败名 `P1 blob pin split_gateway.py` **逐字未变**。按票 1 QA 观察 O-4 口径**两值并列**登记：RESULT 行 `93 passed, 1 failed` ＋ 逐行计数 `PASS=97 / FAIL=1`（`p7_package_markers()` 4 条记录在 RESULT 行之后入账）。
- **safeload / heartbeat 两册**：三段失败名与计数**逐字未变**（safeload 两格系邻册级联红，`selftest_watchdog.py` 仍有 1 红故该格按实仍红——不粉饰为绿）。
- **段① 的 92/3 与段③ 的 94/1、93/2 不可直接相减**：段① 带 B-2 污染（`E-arm throwaway …cleanup` 红即其签名，且彼时 `port up` 由残留进程代答而假绿）；**清理后的可比读数是段③**，与设计件参考基线同档。两笔读数**均照实登记**。
- 既存红（parity `P1 blob pin`；watchdog 册 `relaunched pid is the fake service`／`wake flag triggers fast relaunch`；safeload 册两格邻册级联）**非本票引入、本票不处置**，归因沿设计件 §3.1。
- 跑册读数原文留档：`.scratch/TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1/{base,post,post2,final1,final2,final}-*.txt`（`.gitignore:28 .scratch/` 已忽略，不入链）。

### 判据 7 — 写域与 diff 形状

| 项 | 读数 |
|---|---|
| `git diff --name-only` | **7 文件**：`docs/STRUCTURE.md`、`docs/watch-guard-contract.md`、`gateway/ledger_watchdog.py`、`gateway/safeload_probe.py`、`gateway/watchdog-console.bat`、`gateway/watchdog-launcher.py`（写域 6）＋ `tests/selftest_watchdog.py`（随修钉，主理人裁 甲 授权，见 §七.9）；**未增 `.gitignore`**，见 §七-3 |
| `git diff --numstat` | `2/2`、`1/1`、`3/3`、`4/4`、`1/1`、`1/1`、`6/1` ⇒ **18 增 13 删 / 7 文件**（写域 6 文件＝12 增 12 删；随修钉＝6 增 1 删） |
| `git diff --stat` | `7 files changed, 18 insertions(+), 13 deletions(-)` |
| 零 `.json` 改动 | `git diff --name-only \| grep '\.json$'` → **零命中**；`config.json`／`config.json.example` 未触 |
| `git diff --stat -- plugins reporting monitor models` | **空**（`tests/` 面仅 `selftest_watchdog.py` 一件，`git diff --name-only -- tests/` ＝ 恰 1 行） |
| `git diff -- gateway/watchdog-console.bat` | **1 增 1 删**（`--numstat` ＝ `1	1`），逐字节核 GBK/CRLF 未变（§四表） |

## 六 判据 6 的两项新红（已定位 → 已发四字段求助包 → 主理人已裁 → 已闭合）

### B-1 · 本票写域内改动引入 — 处置权在写域外

- **现象**：`tests/selftest_watchdog.py` 新增红 `F-3 named arm body hashes == ANCHOR (16 pins)`。
- **根因**：该册 `:1212` `ANCHOR_ARM_HASH` 是 16 枚函数体的 sha256 钉（`:1229-1232` 用 `ast.get_source_segment` 对每个 `body` 语句拼接后取 hash）。本票写域内的 `gateway/ledger_watchdog.py:698` 改动落在 `launch_guarded` 的 **body[0]（docstring）** 内 ⇒ 该枚钉随动：`launch_guarded` **9c0f5c23 → b1876c74**。
- **独立复算（本席自跑，非抄）**：现源重算 16 枚 hash ⇒ **drift 恰 1 枚（仅 `launch_guarded`）**；把 `:698` 在内存里改回旧文本再算 ⇒ 得回 **9c0f5c23**（与锚钉逐字节相同）⇒ **因果闭环**，该红唯一来源＝`:698` 这一处 docstring 改动。
- **为何停手**：本票禁改面明写「`tests/`（全部）」；滚钉需改 `tests/selftest_watchdog.py`（第 7 个文件，出写域闭集）；回退 `:698` 则写域从设计件定死的「12 处 / 6 文件」退成 11 处。两条路都需授权，**未擅动**。
- **候裁两案**：（甲）授权滚钉 `launch_guarded` 9c0f5c23 → b1876c74 ＋ 按该册既有体例（F-3 块上方五段「随修注 … 现值现算滚正」）加一行本票滚正注（该册在册先例：历次 `ledger_watchdog.py` 合法改码均同此处置）；（乙）回退 `:698`，写域退为 11 处 / 6 文件，代价是 `:698` docstring 仍留旧路径字面。

### B-2 · 非本票改动引入 — 窗口前既有测试残留

- **现象**：`selftest_watchdog.py` E-arm 两格翻面——改前 `port up` PASS ＋ `cleanup` FAIL；改后两轮均 `port up` FAIL ＋ `cleanup` PASS（恰互换）。
- **根因（已定位到具体进程）**：**PID 110716**，创建 **2026/12/31 16:57:17**（早于本席窗口起点 17:34:47 约 37 分钟），`C:\ProgramData\anaconda3\python.exe …\.scratch\DEF-QA-CWDEMPTY\selftest\fake_listener.py 19122 …`。该进程占 throwaway 端口 19122 且从不 `accept`，`listen(8)` backlog 已被历次跑册的连接打满 ⇒ 新 listener `s.bind(("127.0.0.1",19122))` 得 `OSError: [WinError 10048]`；backlog 满后非阻塞 `connect_ex` 由「成功」转「挂起→10035」⇒ `port_up` 由 True 转 False。
- **本席取证**：① 手工重建同源 fixture，fixture 看门狗 `wd.log` 显示 `relaunch issued` 两次、`fake.pid` 写入 2 个 pid，但端口始终起不来；② 前台直跑 `fake_listener.py 19122` ⇒ `OSError: [WinError 10048]`；③ `Get-CimInstance` 抓到 PID 110716 及其命令行。**该红与 12 处改动无关**（改前基线那格 `cleanup` FAIL 即它的签名）。
- **候裁**：是否准本席 `Stop-Process -Force` 清掉 PID 110716（纯 `.scratch` 测试夹具，不在 8080/8787/comfy 保护面内，但杀它不是本票授权动作）。

### 主理人裁定（2026-12-31，收求助包后回文）

- **B-1 → 准（甲）授权滚钉**：准改 `tests/selftest_watchdog.py` **仅一处** `ANCHOR_ARM_HASH["launch_guarded"]` `9c0f5c23` → `b1876c74`，并按该册在册体例（`:1195-1211` 已有五段「随修注 … 载荷后现值现算滚正＝旧→新＝其余 15 枚臂零触」）补一段本票滚正注。
- **票面口径增补**：本票写域由设计件「12 处 / 6 文件」→ **「12 处 / 6 文件 ＋ 1 枚随修钉（`tests/selftest_watchdog.py` 1 处 hash＋随修注）」＝ 7 文件**；判据 7 的 `git diff --name-only` 闭集＝那 6 文件 ＋ `tests/selftest_watchdog.py`（＋可选 `.gitignore` 注释）。详见 §七.9。
- **B-2 → 现场已变，不必也不得再杀任何进程**：主理人现读 `fake_listener` 真实进程＝0、`Get-NetTCPConnection -LocalPort 19122` ＝ NO listener，PID 110716 已自行消失。本席复核一致（见下）。
- **B-2 根因不入本票修复**，只在回流件「观察／后续」一节登记一行（主理人另立观察条），见 §七.10。

### 闭合实测

| 项 | 读数 |
|---|---|
| 端口 19122 bind 探针（本席复核） | **BIND OK → free**（无残留 listener） |
| 端口 43982 bind 探针（本席复核） | **BIND OK → free** |
| `fake_listener` 真实 python 进程数（本席复核） | **0**（`Name -match 'python'` 过滤后） |
| 滚钉后 `selftest_watchdog.py` F-3 格 | 两遍均 `PASS … drift={}` |
| 滚钉后 E-arm 两格 | 两遍均 **PASS / PASS**（恢复常态） |
| 滚钉后 watchdog 册终读数 | **RUN1 `94 passed, 1 failed`（94/1）**、**RUN2 `93 passed, 2 failed`（93/2）** —— 与设计件参考基线 93/2 或 94/1 **吻合** |

### 状态

- 工作树：**7 文件**改动已落盘（6 写域 ＋ `tests/selftest_watchdog.py` 随修钉）＋ 本回流件；按 §八 提交与推送。
- 运行态：**已就绪且健康**（看门狗 pid 92088 在岗、写 `.work/logs/ledger-watchdog.log`、`/health` 三面 200、探针 ALL PASS、心跳递增、根 `logs/` 缺位）。

## 七 登记

1. **`gateway/switch_proxy.py:392` 不改（票面指定登记）**：该行为 `print("    !! watchdog did not relaunch. Check ledger-watchdog.log and "` —— 纯文件名、**无路径语义**（读者按文件名在日志域找即可，不构成路径契约）⇒ 不改。旁证：同件 `:305` 为英文词形 `only logs on completion`（无路径语义，亦不改）。
2. **`gateway/watchdog-launcher.py:28` 为死常量（票面指定登记）**：该行 `LOG = os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")` 在本文件内**零消费**（`grep -n "LOG" gateway/watchdog-launcher.py` 仅此一处，`__main__` 只读 `LOCK`／`PY`／`WD`）⇒ 改它**仅一致性、不改变行为**。
3. **`.gitignore` 未改（可选面，本席选择不动）**：规则本体 `:33 logs/` 保留（无前缀斜杠＝任意深度匹配，仍覆盖 `.work/logs/`）；设计件的「同处加一行注释」为**建议项**，本席未采纳，理由是 `.gitignore:16 .work/` 已覆盖 `.work/logs`（判据 3 的 `check-ignore` 实测命中 `:16`）、加注释会多出第 7 个写域文件而无功能收益。⇒ 本票写域**实为 12 处 / 6 文件**（非 13 处 / 7 文件）。
4. **迁移方式登记**：采用 `mkdir -p .work/logs` ＋ 逐件 `mv`（设计件二选一之**前者**），非整目录 `mv`；逐件对账清单留 `.scratch/TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1/logs-{pre,post}-manifest.tsv`。
5. **窗口内禁二次启动自证**：W1（17:38:00）→ W5 完成（17:39:10）期间未调用 `start.bat`／`gateway/watchdog-console.bat`／`gateway/watchdog-launcher.py`／任何会起看门狗的通道；起看门狗仅 W6 一次。
6. **写域零越界自证**：未碰 `config.json`／`config.json.example`／`plugins/**`／`README.md`／`INSTALL.md`／`.collab/` 既有件正文／`.work/` 内既有账本／`gateway/` 其余文件（含 `switch_proxy.py`）；`tests/` **仅** `selftest_watchdog.py` 一处随修钉（主理人裁 甲 授权，见 §七.9），**该册其余断言零改、`tests/` 其余文件零改**；未重启、未杀 8080／8787／comfy 侧任何进程（**B-2 的 PID 110716 亦未杀**——本席未对其执行任何 kill，其自然消失）；临时件只落 `.scratch/TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1/`。
7. **探针副作用登记**：见 §三（`relaunch-now.flag` mtime 更新至 2026-12-31 17:39:37.765 ＋ 触发一轮提前探活）。
8. **票 1 基线 hash 偏差登记**：派单文书载 HEAD `2e27247`，实读 `463ddec`（票 1 验收件补链笔，为其子提交）；无分叉、工作树 clean。
9. **票面增补登记（B-1 滚钉授权）**——本票唯一一处写域外改动，主理人明裁授权：
   - **设计件未预见此钉随动**：设计件 §3.2／§六 票 2 把 `gateway/ledger_watchdog.py:698` docstring 列入改动面（12 处之一），但未预见该 docstring 系 `launch_guarded` 的 `body[0]`，而 `tests/selftest_watchdog.py` 的 `ANCHOR_ARM_HASH` 对 16 枚函数体逐个取 sha256 钉 ⇒ 合法改码必然带动该钉。
   - **主理人裁 甲（滚钉）而非 乙（回退 :698）**，理由（照录裁定）：`:698` 改的是陈旧路径字面、与设计件「12 处」口径一致；滚钉是该册在册先例（历次 `ledger_watchdog.py` 合法改码均同此处置，见该册 `:1195-1211` 五段随修注）。
   - **改动实形**：`tests/selftest_watchdog.py` 共 **6 增 1 删**——5 行滚正注（`:1212-1216`）＋ 1 行 hash（`:1218`，原 `:1213`）`"launch_guarded": "9c0f5c23"` → `"b1876c74"`。**该册其余任何断言零改、`tests/` 其余任何文件零改**；CRLF 1306 → 1311（＋5 行）、`split(b'\r\n')` 1307 → 1312，行尾形制未变；`py_compile` rc=0。
   - **钉值现算自证**：滚钉后现源重算 16 枚 hash，`drift={}`（全 16 枚与 ANCHOR 相符）；`launch_guarded` 现值 `b1876c74` 即本票改后现算值。
   - **本票方案（乙档·定点收敛）不动 `ANCHOR_ARM_HASH` 之外的任何钉**。
   - **口径**：本票写域＝**12 处 / 6 文件 ＋ 1 枚随修钉 ＝ 7 文件**；判据 7 的 `git diff --name-only` 闭集＝那 6 文件 ＋ `tests/selftest_watchdog.py`（`.gitignore` 注释为可选项，本席未采纳，故闭集恰 7 文件）。
10. **观察／后续（B-2，不入本票修复，主理人另立观察条）**：`tests/selftest_watchdog.py` E-arm（`abs-bat no-cwd-key -> …port up (E-arm)` / `E-arm throwaway port/lock free after cleanup` 两格）在失败时可能残留 `fake_listener.py` 进程占住 throwaway 端口 19122；历次复跑使该残留进程 `listen(8)` backlog 打满后，两格会**互换**（`port up` 由「残留进程代答」的假绿转红、`cleanup` 由红转绿），并使后续任何票跑该册都读到假红。**建议**：E-arm 收尾补一个兜底的端口/进程清理（或失败时也保证 kill），并在该册加一格「跑前 19122 空闲」前置断言。**本票未改该册 E-arm 任何代码或断言**。

## 八 提交与推送

- 提交面：写域 **6 文件** ＋ 随修钉 `tests/selftest_watchdog.py` ＋ 本回流件 ＝ **8 条路径**，**显式 `git add` 逐件**（严禁 `git add -A`／`git add .`；工作树未出现他人件）。
- message：`struct: 仓根收敛票2——收 logs/ 入 .work/logs（12处/6文件+锚钉滚正）`
- 推送：`git -c http.proxy= -c https.proxy= push origin main`（失败只试一次即停）。

**追记槽（提交与推送后回填 · 2026-12-31 17:58 +0800）**

- **commit hash：`72f2c0de6551bd28894f119859a15653102c09b1`**（`struct: 仓根收敛票2——收 logs/ 入 .work/logs（12处/6文件+锚钉滚正）`；`8 files changed, 309 insertions(+), 13 deletions(-)`＝写域 6 文件 12 增 12 删 ＋ 随修钉 `tests/selftest_watchdog.py` 6 增 1 删 ＋ 本回流件新建 1 件；`git status --porcelain` 提交后为空）
- **push 结果：成功** —— `git -c http.proxy= -c https.proxy= push origin main` ⇒ `To https://github.com/petercham/token-ledger-proxy.git` `463ddec..72f2c0d  main -> main`，**rc=0，一次即成，未重试**（无 `index.lock` 冲突）
- 追记说明：本槽由**追记提交**回填（自指限制：承变更的提交 hash 只能在其后取得），追记**只改本文件本节**，不改任何写域件与随修钉；追记提交 hash 见 `git log --oneline -- .collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1-v1.md`（该件有两条历史：承变更的 `72f2c0d` ＋ 本条追记）。

## 九 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部数字为本仓命令现读复算；按义务面如实登记缺槽行例外——内部工程回流件，不外发、不引用外部契约主张。

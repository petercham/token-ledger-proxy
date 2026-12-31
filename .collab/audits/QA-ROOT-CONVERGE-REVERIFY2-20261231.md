ROOT-CONVERGE-REVERIFY2: FAIL-带必改

# ROOT-CONVERGE 设计件第二轮订正后复验（点对点 · ROOT-CONVERGE-20261231）

- 复验席：QA（rootconverge-reverify·沈得严）
- 被复验件：`.collab/architect/ROOT-CONVERGE-20261231.md`（**419 行**；上一轮复验时 380 行；首轮 324 行）
- 对照：`.collab/audits/QA-ROOT-CONVERGE-REVERIFY-20261231.md`（本席上一轮 `FAIL-带必改`·必改 2 条 R-B-1/R-B-2·观察 8 条·163 行）
- 复核方式：**点对点**（不复跑四册守卫册、不做整篇重审）——逐条开现读复算：命令实跑、文件逐行、启动夹/注册表不重查（该读数按上一轮留痕引用，本轮窗口内未变）。**只读**：未改码、未改配置、未重启、未提交；唯一写入＝本件
- 现读工作树（本件落盘前）：`git status --porcelain` ＝ **3 行**，全为 `.collab/` 下 `??`：本设计件、盲审件、上一轮复验件（落盘本件后应 4 行）
- **结论：FAIL-带必改（必改 1 条 · 观察 5 条）**。上一轮 2 条必改**全部闭合**（R-B-1 改法①自验成立、R-B-2 改实且结论未动）；8 条观察**逐条落到位**；订正记录自洽、正文无「零红／全绿」残留断言、首行/§〇 标签与全文一致、结构方案与三票拆分未动；红线面干净。**唯一不通过点＝§〇 结论先行第 3 句残留旧数字「代价＝3 行代码」，与 §3.2/§3.4/票 2 的「9 处 / 4 文件」相撞**（与首轮 B-6 同类：同一标的两个数），一句话级订正。

---

## 一 R-B-1／R-B-2 闭合复核

### R-B-1（票 2 判据 2，现 **L303**）— 闭合 ✓

| 要求 | 现文/现读 | 判 |
|---|---|---|
| 命令改行首锚 | L303 现文 `grep -nE '^(LOG_DIR\|LOG_PATH\|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` | ✓ |
| 我现跑是否恰 4 行 | **实跑 4 行**：`ledger_watchdog.py:101`(`LOG_DIR`)、`ledger_watchdog.py:102`(`LOG_PATH`)、`safeload_probe.py:46`、`watchdog-launcher.py:28` | ✓ |
| 是否据实写「仅三行含 `.work`、`:102` 派生不含」 | L303 现文：「其中**三行改后含 `".work"` 字面**（`:101` `LOG_DIR`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），`:102` 为派生行（`os.path.join(LOG_DIR, "ledger-watchdog.log")`，零改动、**不含 `".work"` 字面**——据实写明，不写「四行均含」）」 | ✓ 逐字对上 |
| 反例注（旧写法子串命中 `:103` 得 5 行） | L303 现文有完整反例段；我实跑旧无锚命令 → **5 行**（含 `ledger_watchdog.py:103` `_CRASH_LOG_PATH = …`） | ✓ |
| 白名单补英文词形 | L303 现文补第四类「（d）**英文词形 `logs`／`re-logs`（无路径语义）**：`ledger_watchdog.py:231/232/462/946`、`switch_proxy.py:305`」；现读逐行：`:231` `re-logs at most once`、`:232` `logs immediately`、`:462` `them in logs so every view`、`:946` `logs one`、`switch_proxy.py:305` `only logs on completion` | ✓ 行号全对 |
| 附带（`:101` 同行尾注） | L303 现文注明 `every log file lives under logs/` 属写域内同行可顺手改；现读 `:101` 确含该尾注 | ✓ |

### R-B-2（§四 不收示例目录行，现 **L250**）— 闭合 ✓

| 要求 | 现文/现读 | 判 |
|---|---|---|
| 「本机」半句改实 | L250 现文「**本机现态不走 VBS（QA R-B-2 订正）**：用户启动夹现读唯一项 `Token Ledger 看门狗控制台.lnk` 指向 `gateway\watchdog-console.bat`（lnk 内嵌字符串现读 `gateway`＋`watchdog-console`、无 `service-examples`／`.vbs`；全用户启动夹仅 `desktop.ini`、HKCU/HKLM Run 无 Token Ledger 条目）」 | ✓ 与上轮留痕一致 |
| VBS 项归档 | 现文引 `legacy/startup_bat_backup_20261123/Token ledger watchdog.vbs.disabled.fromStartup`（git 在册）；我核 `git ls-files legacy` 含该枚 | ✓ |
| README/INSTALL 降为用户指引面 | 现文「它是**用户指引面的具名路径**（`README.md:108`、`INSTALL.md:66` 都写…）」 | ✓ |
| 对端机不可复算 | 现文「**对端机按其自装方式可能指向该路径（仓外，未复算，O-7）**」 | ✓ |
| 结论仍「不收 `service-examples`」 | 现文结论句「⇒ 挪动＝VBS 锚重算＋文档指引失配＋对端机已装快捷方式不可控…为省一个根目录去动开机自启锚＝不划算」；§四 三条理由与 §二 row 21 判决未动 | ✓ |
| W1 补 launcher `:59-67` 锁占 `exit(0)` 无第三重替补 | 已在**两处**落：L162（W1 行尾「**无隐形第三重**（本机自启链现读，QA 复验现读）…该件 `__main__`（`:59-67`）＝锁空闲则 `os.execv(PY,[PY,WD])`…**锁被占则 `already_running()` 打印后 `sys.exit(0)`**（无驻留 tail 接管；进程清单现读无 `watchdog-launcher.py` 驻留）」）＋L299（票 2 写域「窗口动作」行照录） | ✓ 两处自洽 |

---

## 二 观察 8 条逐条落点复核（现读抽核）

| # | 要求 | 现文位置/文本 | 判 |
|---|---|---|---|
| R-O-1 | 票 1 判据 4 排除治理面 `??` | **L285**：「判据取索引口径且**必须排除治理面未跟踪件**（现读 `git status --porcelain` 已有 2 枚 `??`：本设计件＋QA 审计件，票 1 施工时可能再增审计/回流件——不排除会得 >10 行误判红，QA R-O-1）：`git status --porcelain -- ':!.collab/'`…期望 **10 行**＝8 `D`＋1 `R`＋1 `M`」 | ✓ |
| R-O-2 | 白名单第四类英文词形 | **L303**（见 §一） | ✓ |
| R-O-3 | §一 `legacy/` 未跟踪 **2 件** | **L31** 现文：「**磁盘另有 2 件未跟踪**（均命中 `.gitignore:29 *.bak-*`）：顶层 `comfy_watchdog.py.bak-pre-stagger` ＋ 嵌套 `startup_bat_backup_20261123/Token Ledger 看门狗控制台.bat.bak-rev17d.fromStartup`」；我现跑 `ls -1A` 两件在场、`git check-ignore -v` 两行均命中 `.gitignore:29:*.bak-*` | ✓ |
| R-O-4 | 无留档如实登记 | 订正记录 **L400**：明写「原 324 行版本**无 `*.pre-*` 留档、不可复原**（如实登记，不追溯补造）」＋今后口径（订正前落 `.collab/architect/<件名>.pre-<票号>.md`）＋第三方留痕支撑（复验审计件所引行号）。**无追造** | ✓ |
| R-O-5 | W1 补「窗内禁人为二次启动」 | **L162** 行末「**窗口内禁人为二次启动**（QA R-O-5）：W1–W5 期间不得双击 `start.bat`／`gateway/watchdog-console.bat`／启动夹快捷方式、亦不得让机器开机自启，否则会以**旧常量**起回看门狗并重建根 `logs/`（`ledger_watchdog.py:190` open 即建文件）」；**L299** 票 2 写域同步半句 | ✓ |
| R-O-6 | §二 `plugins/` 19 枚 `.py` | **L67** 现文「**19 枚 `.py`**（`git ls-files plugins | grep -c '\.py$'` ＝19）＝`plugins/__init__.py`（15 行）＋`plugins/llm_probe.py`＋`comfy_split/` 17 枚 `.py`」；我现跑 `grep -c '\.py$'`＝**19**、`comfy_split` 17、`wc -l __init__.py`＝15 | ✓ |
| R-O-7 | 日期口径拆分 | **L28**「快照日 2026-12-15／入链提交 `83f08d8`（2026-12-16，`git log -1 --format=%ad --date=iso` 现读 `2026-12-16 20:21:20 +0800`，主题 `TK-UNIGW-TSPLIT-20261216-1`）」＋**L63**「快照 2026-12-15／入链 `83f08d8` 2026-12-16」；我现跑该 `git log` 同值 | ✓ |
| R-O-8 | 票 3 `@here/data` 拆单件命令 ＋ `paths.py:7` 入「允许留」 | **L313**：「`grep -rn "@here/data" bootstrap.py`（**单件命令**，QA R-O-8：不得与 `gateway/paths.py` 同批跑，否则输出含 `gateway/paths.py:7` 一行、读数非零）→ 零命中；**`gateway/paths.py` 不列入本判据**…**允许留**（另列「允许留」清单：`gateway/paths.py:7`）」 | ✓ |

**顺带补实两处**（非审计件要求，防误读）：**W2（L163）** 已加「该口 bind-only、非 listen，**`netstat` 不列该口，不得拿 `netstat` 空行当「已空闲」旁证**」——与上轮复验现读一致（`netstat -ano` 确无 `:43176` 条目）；**W7（L168）** 已加心跳行出处锚 `gateway/ledger_watchdog.py:1453`（我现读 `:1453` ＝ `log_fn("heartbeat ok: probe %d up, guards=%d, cycle=%d")` ✓）＋`HEARTBEAT_NEEDLE` `safeload_probe.py:58`（现读 `:58` ✓） | ✓

---

## 三 新引入矛盾扫描（含首行标签、残留断言、数字）

| 检查 | 现读结果 | 判 |
|---|---|---|
| 首行/§〇 标签与全文一致 | L1 标题不变；**L7 结论标签**「乙档·两撤一收；24→21；受管根目录 14→12」与 §3.4 矩阵 L229/L230 同值 | ✓ |
| 「零红／全绿」残留断言 | `grep -n "全绿\|零红"` 命中 **6 行**：L114／L181／L286／L307（**均为禁令句**「不得写」「禁写」）＋L358（订正记录引「改前」）→ **无断言性残留** | ✓ |
| 旧行号残留 | `git status --porcelain` 3 行、`ls -1 logs`＝26、`grep -nE '^(LOG_DIR\|LOG_PATH\|LOG) = '`＝4 行、旧无锚命令＝5 行——与现文所写逐项同值 | ✓ |
| 订正记录自洽 | 第二轮记录 **L386** 声明「行号＝本轮订正前设计件行号（＝复验审计件所引的订正后行号，两轮对表基准一致）」；我抽对：R-B-1 指 **L303**、R-B-2 指 **L250**、R-O-1 指 **L285**、R-O-2 **L303**、R-O-5 **L162**、R-O-6 **L67**、R-O-7 **L28/L63**、R-O-8 **L313** —— 与上一轮审计件所引行号逐一吻合（该轮所引 L303/L250/L285/L31/L162/L67/L28/L313 全命中） | ✓ |
| 订正记录自称「不改方案」与实际 | 对比两轮：乙档两撤一收、丙档否决、三票拆分（票 1/2/3）、写域 **12 处 / 6 文件**（L173／L231／L291／L308 四处同值）**均未动** | ✓ |
| 现文计数四处同值 | L166（W5「9 处代码行」）／L173（「3 常量＋6 路径字面＝9 处/4 文件」）／L231（矩阵「9 处/4 文件」）／L291（票 2 写域「12 处/6 文件」）＋L308（判据 7「6 文件」）——**四处自洽** | ✓（但见 R2-B-1） |
| §二 row 23 `logs/` 行数字 | L77「26 件 `.log`、最新 16:34 在写；`.gitignore:33`；3 处代码锚（…）」——「3 处代码锚」指 3 枚常量锚，非改动计数；与 §3.2 不冲突（见观察 R2-O-1/R2-O-5） | ✓ |
| 投递前对账行在位 | **L346**（第一轮末）＋**L419**（第二轮末）两行均在，无静默缺槽 | ✓ |

---

## 四 必改（1 条）

### R2-B-1 §〇 结论先行第 3 句残留旧数字「代价＝**3 行代码**」——与 §3.2/§3.4/票 2 的「9 处 / 4 文件」相撞

- **位置**：设计件 **L13**（§〇 结论先行的四句 · 第 3 条）
- **现文**：「…STRUCTURE §一:14 自己把「日志」写进 `.work/` 的括号里、同时又把 `logs/` 单列，现态即语义双写。**代价＝3 行代码＋1 个换件窗口**（与 G-13 `_ADMIN_DIR` 同形制：同窗原子落盘、窗口后探活）；**不做无窗口的在线搬迁**。」
- **现读/现文对表**：
  - 同一件内四处写 **9 处 / 4 文件**：L166（W5）、L173（「3 常量＋6 路径字面＝9 处 / 4 文件」）、L231（§3.4 矩阵「代码行改动｜9 处 / 4 文件」）、L291（票 2 写域「12 处 / 6 文件」含代码 9 处）；
  - 「3」只等于其中的**常量条数**（`:101`、`safeload_probe.py:46`、`watchdog-launcher.py:28`），不含 6 处路径字面（`ledger_watchdog.py:97,698`、`safeload_probe.py:13,29,44`、`watchdog-console.bat:12`）；文档面另有 **3 处 / 2 文件**（`docs/STRUCTURE.md:14,66`、`docs/watch-guard-contract.md:36`）未计。
- **性质**：与首轮 **B-6**（「18＋1＋1＋1 读作 21」计数自相矛盾，判必改）**同类**——同一标的（本票代码改动量）在结论面与细则面出现两个数；§〇 是施工席与主理人最先读的面，按「3 行」理解会低估写域（少改 6 处路径字面即漏改→探活心跳断代）。
- **改法（一句话）**：L13 改「代价＝**9 处 / 4 文件**代码（3 常量＋6 路径字面）＋**3 处 / 2 文件**文档（`docs/STRUCTURE.md:14,66`、`docs/watch-guard-contract.md:36`）＋1 个换件窗口」；或退一步写「代价＝**9 处代码**＋1 个换件窗口」。
- **阻塞性**：阻塞（结论面数字须与写域一致，否则按旧数施工必漏 6 处）；不触及方案与三票拆分。

---

## 五 观察（不阻塞，5 条）

- **R2-O-1（L77 §二 row 23）未同步 O-3 的「死常量」标注**：L77 写「3 处代码锚（…`watchdog-launcher.py:28`）」，而 L294／L371 已按 O-3 标注该行「本文件内死常量（`grep -n "LOG"` 仅此一行、零消费），改它仅一致性」。建议 L77 括注「（`:28` 为死常量，仅一致性）」以免 §二 与 §3.2 口径不一。现读复核：`grep -n "LOG" gateway/watchdog-launcher.py` → 仅 `:28`。
- **R2-O-2（`--lock-wait` 块起锚两处不一）**：**L162**（W1）引 `gateway/ledger_watchdog.py:1365-1383`、**L359**（第一轮记录）引 `:1367-1383`；现读该块实跨 **`:1366-1383`**（`:1366-1368` 为注释、`:1369` `deadline`、`:1371` `while True`、`:1383` `time.sleep`）。两者皆覆盖判据，建议统一 `:1366-1383`。
- **R2-O-3（§3.4 矩阵 L237「三册」vs 票 2 判据 6「四册」）**：矩阵行写「回归 parity＋watchdog **三册**，与基线对表一致」；判据 6（L307）实列 **4 册**（parity／watchdog／safeload_probe／heartbeat）。建议改「四册（parity／watchdog／safeload_probe／heartbeat）」。（属首轮既有瑕疵，非本轮引入。）
- **R2-O-4（订正记录标题不对称，纯可读性）**：L350 标题为「## 订正记录」、L384 为「## 订正记录（第二轮 · 复验）」。建议首轮标题补「（第一轮 · 盲审）」便于施工席对表。
- **R2-O-5（时点读数未标时点）**：L30／L77「最新 `ledger-watchdog.log` mtime 2026-12-31 16:34＝在写」为写作时点读数；现读已为 16:49（后又有写入），属正常增长的活件。建议加「写作时点读数」四字，免施工席复核时误判漂移。（`ledger-watchdog.log` 在写＝W1 必要性的正面证据，不宜改写。）

---

## 六 现读留痕（本轮新增，均为只读）

```
wc -l .collab/architect/ROOT-CONVERGE-20261231.md                -> 419
git status --porcelain                                           -> 3 行（?? 设计件 / ?? 盲审件 / ?? 复验件）
grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py
                                                                 -> 4 行（:101 :102 safeload:46 launcher:28）
grep -n "LOG_DIR = \|LOG_PATH = \|^LOG = " （旧无锚写法） → 5 行（多 :103 _CRASH_LOG_PATH）
git ls-files plugins | grep -c '\.py$'                          -> 19（comfy_split 17）
ls -1A legacy legacy/startup_bat_backup_20261123                -> 顶层 5 项＋backup 3 件
git check-ignore -v legacy/comfy_watchdog.py.bak-pre-stagger "legacy/…/…bat.bak-rev17d.fromStartup"
                                                                 -> 均 .gitignore:29:*.bak-*
git log -1 --format='%h %ad %s' --date=iso 83f08d8               -> 83f08d8 2026-12-16 20:21:20 +0800 TK-UNIGW-TSPLIT-20261216-1
ls -1A .playwright-cli                                           -> 11（8 yml ＋ 3 console-2026-12-15T*.log）
grep -n "heartbeat ok" gateway/ledger_watchdog.py                -> :1453 ；safeload_probe.py:58 HEARTBEAT_NEEDLE
grep -n "LOG" gateway/watchdog-launcher.py                       -> 仅 :28
awk NR=1362..1384 gateway/ledger_watchdog.py                     -> 块实跨 :1366-1383
grep -n "全绿\|零红" 设计件                                       -> 6 行（L114/181/286/307 禁令 ＋ L358 订正记录引改前）
grep -n "3 行代码" 设计件                                          -> L13（唯一一处）
```

---

## 七 处置建议

1. R2-B-1 为**一处数字订正**（L13），改后本席可只复该行；其余面本轮已判定闭合，无需再验。
2. 5 条观察可同轮顺手改，不阻塞票 2 施工；其中 R2-O-1／R2-O-3 关系施工席读面口径统一，建议一并改。
3. 首轮 B-1 的 parity P1 blob pin 既存红仍按原建议另立缺陷票并行，不混窗。

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，未引用外部契约主张；全部读数与行号为本席本轮现读/现跑复算（四册 selftest 读数与启动夹/注册表读数按上一轮本席留痕引用，本轮未重跑，已注明）。按义务面如实登记缺槽行例外——内部审计结论件，不外发。

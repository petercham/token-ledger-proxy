ROOT-CONVERGE-T2-QA: PASS
（必改 0 条 · 观察 9 条 · 口径偏差裁定 1 条＝判「可接受（口径偏差）」）

# 票 2 独立验收（仓根收敛·收 `logs/` 入 `.work/logs`，含换件窗口 W1–W8）`TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1`

- 验收席：QA（rootconverge-t2-qa · 沈得严）· 一票一新鲜实例 · **本票唯一验收席位**
- 票：`TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1`（底稿 `.collab/architect/ROOT-CONVERGE-20261231.md` §3.2 L138-183 窗口序列 · §六 票 2 L289-308）
- 被验件：承变更提交 **`72f2c0de6551bd28894f119859a15653102c09b1`**（8 路径）＋ 追记提交 **`5742a1287a5c61031a3993b7ad08dddbc5101c13`**（回流件 1 路径）；线索件 `.collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1-v1.md`（**只作线索；本件所有读数由本席现读现跑复算，不抄回流件**）
- 现读 HEAD（本件落盘前）：`5742a12…`；`git status --porcelain` **空**（本件为落盘后唯一新增 `??`）；`git status -sb` ＝ `## main...origin/main`（ahead/behind 0/0）
- 口径依据：设计件三轮 QA 终判 PASS（`QA-ROOT-CONVERGE-DESIGN-20261231.md`／`…-REVERIFY-…`／`…-REVERIFY2-…`／`…-REVERIFY3-…`）＋主理人**票面增补裁定（甲案：授权滚钉）**（见 §五）
- 只读纪律：未改码、未改配置、未重启、未杀进程、**未跑 `gateway/safeload_probe.py`**（该件第 ③ 臂会 `touch relaunch-now.flag` 触发一轮提前探活，属非只读探针，本席未跑，探活证据取「现读文件＋心跳计数增量＋`/health`」）、未 `git add`/`commit`/`push`；唯一写入＝本件（`.collab/audits/`＝本席授权写域）。附带副作用如实披露：跑四册 selftest 会刷新 `tests/__pycache__/*.pyc`（`.`gitignore:24` 在册、不入链；跑后 `git status --porcelain` 仍空）
- **机械锁绿≠验收绿**（本席职权四行）：本票被验面**不含渲染结果类对象**（无 UI／海报／logo 交付），该条人工闸触发条件不成立，故本件不设渲染取证工件节

---

## 一 写域闭集核对（`git show` 实读，8 路径逐条对位）

`git show --name-status --format="%H %s" 72f2c0d`（**8 行**）：

| 类 | 路径 | 状态 | 闭集判 |
|---|---|---|---|
| 写域·代码 | `gateway/ledger_watchdog.py` | `M` | 在闭集（设计件改动面表 3 处） |
| 写域·代码 | `gateway/safeload_probe.py` | `M` | 在闭集（4 处） |
| 写域·代码 | `gateway/watchdog-launcher.py` | `M` | 在闭集（1 处·死常量） |
| 写域·代码（GBK/CRLF） | `gateway/watchdog-console.bat` | `M` | 在闭集（1 处） |
| 写域·规范 | `docs/STRUCTURE.md` | `M` | 在闭集（2 处） |
| 写域·契约 | `docs/watch-guard-contract.md` | `M` | 在闭集（1 处） |
| **随修钉**（票面增补·甲案授权） | `tests/selftest_watchdog.py` | `M` | 在闭集（授权 1 处 hash ＋ 5 行滚正注，见 §五） |
| 写域·回流件 | `.collab/returns/engineer/RTN-TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1-v1.md` | `A` | 在闭集（回流件 1 件） |

- 合账：`git diff --numstat 463ddec..72f2c0d` ＝ `291/0`（回流件）＋ `2/2`（STRUCTURE）＋ `1/1`（watch-guard-contract）＋ `3/3`（ledger_watchdog）＋ `4/4`（safeload_probe）＋ `1/1`（.bat）＋ `1/1`（launcher）＋ `6/1`（随修钉）⇒ **写域 6 文件恰 12 增 12 删**（＝12 处替换，行对行），`git diff --stat` ＝ `8 files changed, 309 insertions(+), 13 deletions(-)`。
- 追记提交 `5742a12`：`git show --name-status 5742a12` ＝ **1 路径** `M`（回流件）；`--numstat` ＝ `4 3`；逐行读 diff：改的只是 **§八「追记槽」块内**（槽标题加时点 ＋「待填」两行→实值两行 ＋ 新增 1 行追记说明），承变更正文（§一–§七、§九）零改动。**开工文书说「追记两行」，实测形制为该节 4 增 3 删——同节、同目的，非越界**（如实登记，见 O-6）。
- **越界面逐条空证**：
  - `git diff --name-only 463ddec..72f2c0d -- config.json config.json.example` → **空（0 行）**（配置域零改；且现读 `grep -n 'logs' config.json config.json.example` 零命中＝配置内本无 logs 键）。
  - `git diff --name-only 463ddec..72f2c0d -- plugins reporting monitor models` → **空**（四交付区零改）。
  - `git diff --name-only 463ddec..72f2c0d -- tests/` → **恰 1 行** `tests/selftest_watchdog.py`（甲案授权面，不外溢）；`tests/` 其余 50 件零改。
  - `git diff --name-status --diff-filter=MD 463ddec..72f2c0d -- .collab` → **空**（`.collab/` 既有件零改；唯一 `.collab` 路径为 `A` 新增回流件）。
  - `gateway/` 其余 17 件（含 `switch_proxy.py`）零改——`git diff --name-only 463ddec..72f2c0d -- gateway/` ＝ 恰 4 行（ledger_watchdog／safeload_probe／watchdog-launcher／watchdog-console.bat）。
  - `.gitignore` 零改（设计件「同处补注释」为**建议项**，回流件 §七-3 登记未采纳及理由；本席核 `.gitignore:33 logs/` 与 `:16 .work/` 规则本体俱在、覆盖实测成立，见 §六 判据 3）。

---

## 二 12 处 / 6 文件逐点对位（本席逐 hunk 现读）

`git diff 463ddec..72f2c0d -- <f>` 逐件读原文，与设计件 §3.2 改动面表逐行对位：

| # | 文件:行 | 设计件要求 | 改后现文（本席现读） | 判 |
|---|---|---|---|---|
| 1 | `gateway/ledger_watchdog.py:97` | 注释改三锚（斜杠分隔） | `PKG_ROOT = os.path.dirname(HERE)    # 包根＝config / .work/logs / relaunch-now.flag 三锚` | 过 |
| 2 | `gateway/ledger_watchdog.py:101` | `LOG_DIR` 改 `.work/logs` | `LOG_DIR = os.path.join(PKG_ROOT, ".work", "logs")   # rev17h: every log file lives under .work/logs/`（同行尾注可选项已顺手改，**不增写域行**） | 过 |
| 3 | `gateway/ledger_watchdog.py:698` | docstring 路径字面 | `DETACHED_PROCESS + std appended to .work/logs/guard-<name>.log — the shape for` | 过（**触 F-3 钉，见 §五**） |
| 4 | `gateway/safeload_probe.py:13` | 文档串 | `② 心跳尾读＝.work/logs/ledger-watchdog.log 尾窗内` | 过 |
| 5 | `gateway/safeload_probe.py:29` | 文档串 | `Usage（生产缺省＝全部从仓根 config.json / .work/logs 派生）：` | 过 |
| 6 | `gateway/safeload_probe.py:44` | 注释改两锚 | `PKG_ROOT = os.path.dirname(HERE)   # 仓根＝config / .work/logs 两锚` | 过 |
| 7 | `gateway/safeload_probe.py:46` | `LOG_PATH` 改 | `LOG_PATH = os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")` | 过 |
| 8 | `gateway/watchdog-launcher.py:28` | `LOG` 改（死常量） | `LOG = os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")` | 过（死常量，核查见 §十-②） |
| 9 | `gateway/watchdog-console.bat:12` | `echo` 文案 | 第 12 行 GBK 解码＝`  echo     服务请从运行树里启动（含 config.json 和 .work/logs/ 的那一份）。` | 过（字节面见 §三） |
| 10 | `docs/STRUCTURE.md:14` | **删 `logs/` 字面** | 该行现文 `… · .archive/（历史备份，整体 gitignore）· 根级 config.json / …`；`sed -n '14p' \| grep -o logs \| wc -l` ＝ **0**（`.work/` 括号「运行态账本/日志」在，单源收口成立） | 过 |
| 11 | `docs/STRUCTURE.md:66` | 三锚斜杠分隔 | `锚性约定（票裁 A-1）：gateway/ 内代码的 `config` / `.work/logs` / `relaunch-now.flag` 三锚＋`@pkg` 语义（A-2）全部上溯锚**包根**＝仓根（部署面＝部署根），代码深度变化不漂移。`（原句「全部上溯锚**包根**＝仓根」零改） | 过 |
| 12 | `docs/watch-guard-contract.md:36` | 路径字面 | `…开＝headless：std 追加 .work/logs/guard-<name>.log＋CREATE_NO_WINDOW 臂（OPS-1215-WINLESS-RETRO 票）` | 过 |
| 13 | `tests/selftest_watchdog.py`（授权钉） | —（票面增补） | `ANCHOR_ARM_HASH["launch_guarded"] 9c0f5c23 → b1876c74` ＋ 5 行滚正注 | 过（见 §五） |

- **派生面零改动自证**：`:102 LOG_PATH`／`:103 _CRASH_LOG_PATH`／`:104 os.makedirs`／`:105-106 CHILD_LOG_NAME/ENGINE_LOG_NAME`／`:709 guard-%s.log` 未入 diff（`git diff` 该件仅 3 hunk，行号 97/101/698）；运行态实测派生物已随动落新址（§六 判据 3：`.work/logs` 26 件含 `collector-proxy.log`／`engine-child.log`／`watchdog-crash.log`）。

---

## 三 `.bat` GBK/CRLF 字节面（本席逐字节复算）

| 项 | 读数（本席现读） | 判 |
|---|---|---|
| `git diff --numstat 463ddec..72f2c0d -- gateway/watchdog-console.bat` | **`1  1`**（单行替换，**无整文件重写**） | 过 |
| `git diff` 原文 | 仅 `@@ -9,7 +9,7 @@` 一 hunk，`-`/`+` 各 1 行，`cat -A` 见其余行逐字节不变（行尾 `$` 无 `^M`，为 blob 的 LF 归一形） | 过 |
| 现读字节 | 798 字节（改前 769 blob／792 盘面，+6 ＝ `.work/` 6 字符） | 过 |
| BOM | 无（`b[:3] != b'\xef\xbb\xbf'`） | 保持 |
| CRLF / LF / 裸 CR | **23 / 23 / 0**；`split(b'\r\n')` 段数 ＝ **24**（行数 24 不变） | 保持 |
| 第 12 行 `decode('gbk')` | 含 `.work/logs/`；`decode('utf-8')` **UnicodeDecodeError**、整件 `decode('utf-8')` 亦失败 ⇒ **GBK 字节面未被 UTF-8 重存**、无乱码 | 过 |
| 其余 6 件行尾/BOM 保持（`git show 463ddec:f` vs `72f2c0d:f` vs 工作树三列比） | ledger_watchdog 1594 行两侧同（工作树 CRLF 1594）；watchdog-launcher **BOM 保持 True**、66 行同；safeload_probe 206 行 LF-only 同；STRUCTURE 155 行同；watch-guard-contract 88 行 LF-only 同；selftest_watchdog **1306→1311**（+5 行，与 5 行滚正注吻合）；`core.autocrlf=true`（工作树 CRLF 检出形，非本票引入） | 过 |

---

## 四 随修锚钉（B-1）合法性与最小性

### 4.1 主理人裁定（甲案）合法性

- 设计件原写「写域 12 处 / 6 文件」＋判据 7「`git diff --name-only` ⊂ 6 文件」，**未预见** `gateway/ledger_watchdog.py:698` 的 docstring 系 `launch_guarded` 的 `body[0]`，而 `tests/selftest_watchdog.py` 的 `ANCHOR_ARM_HASH` 对 16 枚函数体逐个取 sha256 前 8 位钉 ⇒ 合法改码必然带动该钉。
- 主理人已裁**甲案**（授权滚钉、写域扩为 7 文件），理由：`:698` 改的是陈旧路径字面、与设计件 12 处口径一致；且该册在册先例（`:1195-1211` 五段随修注）本就是历次合法改码的处置。
- 回流件是否单列登记：**是** —— §七.9「**票面增补登记（B-1 滚钉授权）**」，写明 甲（滚钉）／乙（回退 `:698`，写域退 11 处）两案与裁定理由（照录），并单列「改动实形」「钉值现算自证」「闭集口径」。**过**。
- 本席追认其**最小性**：`git diff 463ddec..72f2c0d -- tests/selftest_watchdog.py` **仅 1 hunk**（`@@ -1209,8 +1209,13 @@`）：5 行注释 ＋ 1 行 hash 替换（`6 增 1 删`）；该册其余断言零改、`tests/` 其余文件零改（§一 越界空证）。CRLF 1306→1311 形制不变。

### 4.2 本席独立复算（ast 遍历现源，口径＝该册 F-3 块 `ast.get_source_segment(body)` + `"\n".join` + `sha256[:8]`，与册内实现同形）

```
arms found: 16
drift: {}
launch_guarded now: b1876c74
```

- ① `launch_guarded` 现算 ＝ **`b1876c74`** ＝ 钉值（一致）。
- ② **16 枚 drift ＝ `{}`**（零漂）。
- ③ **反事实还原（因果闭环）**：把 `:698` 该行字符串在内存中由 `.work/logs/guard-<name>.log` 还原为旧文本 `logs/guard-<name>.log`（6 字符差）后重算 ⇒ `launch_guarded` ＝ **`9c0f5c23`**（＝旧钉逐字节相同），且此刻 drift 恰为 `{'launch_guarded': ('b1876c74','9c0f5c23')}` 一枚 ⇒ **唯一漂移源就是 `:698` 那一行**（`main` 的 `b7d2f8c4` 未变，main 本体零改）。施工席所报「因果闭环」**经本席独立复算成立**。
- 本席复算口径说明：`gateway/*.py` 有件带 UTF-8 BOM（`watchdog-launcher.py`），ast 遍历须按 `utf-8-sig` 读；`ledger_watchdog.py` 无 BOM，`encoding='utf-8'` 即可（与册内 `open(WD_SCRIPT, encoding="utf-8")` 同）。

---

## 五 判据 1–7 逐条复跑（全部本席现跑，读数不引回流件）

### 判据 1 — 旧拼法零命中（含 **D-1 口径偏差裁定**）

| 段 | 本席实跑读数 |
|---|---|
| alt1 `grep -rn 'PKG_ROOT, "logs"' gateway/ --include="*.py"` | **零命中（rc=1）** |
| alt2 `grep -rn 'ROOT, "logs"' gateway/ --include="*.py"` | **零命中（rc=1）** |
| alt3 `grep -rn '"logs", "ledger-watchdog' gateway/ --include="*.py"` | **2 行**：`safeload_probe.py:46`、`watchdog-launcher.py:28` —— 两行**均已是新写法** `".work", "logs", "ledger-watchdog.log"`，该子串恒含于新形 |

- **严格判别式（本席自跑，ast 遍历 `gateway/*.py` 全部 `"logs"` 字符串字面）**：

```
gateway\ledger_watchdog.py:101   preceding-is-work=True
gateway\safeload_probe.py:46     preceding-is-work=True
gateway\watchdog-launcher.py:28   preceding-is-work=True
total "logs" literals: 3 | non-.work: 0
```

  ⇒ `"logs"` 字面恰 **3 处**，**全部**以 `".work", "logs"` 形出现，**非 `.work` 前缀者 0 处**。旧拼法绝迹**成立**。
- **D-1 裁定：可接受（口径偏差）——责任在判据命令写法，不在施工结果。**
  - 依据行：设计件 L302 自述「注意新写法 `".work", "logs"` 自身含 `"logs"` 段，故判据取『旧拼法零命中』而非『`"logs"` 零命中』」——**其自身意图**就是只否定旧拼法；而 alt3 试的正是「新形自身含有的子串」，属**结构性自命中**，改对之后必红，与设计件自陈意图相悖 ⇒ 判据设计缺陷。
  - 施工侧无责：写域闭体外零改（§一）、新形逐处与设计件表一致（§二）、严格判别式证成「旧拼法绝迹」。
  - **建议改法（交主理人随票带走，不阻签）**：判据 1 命令改为 ① `grep -rnE '(PKG_ROOT|ROOT|LOG_DIR), "logs"' gateway/ --include="*.py"` → 零命中；② 新形在位正判 `grep -rn '\.work", "logs"' gateway/ --include="*.py"` → 恰 3 行；或径用本席的 ast 严格判别式（`"logs"` 字面计数 ＝3、非 `.work` 前缀 ＝0）。**删 alt3**。

### 判据 2 — 常量行（行首锚）＋字面面归类

- `grep -nE '^(LOG_DIR|LOG_PATH|LOG) = ' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py` → **恰 4 行**：

| 行 | 现文 | 含 `".work"` |
|---|---|---|
| `ledger_watchdog.py:101` | `LOG_DIR = os.path.join(PKG_ROOT, ".work", "logs")   # …` | 含 |
| `ledger_watchdog.py:102` | `LOG_PATH = os.path.join(LOG_DIR, "ledger-watchdog.log")` | **不含**（派生行、零改动） |
| `safeload_probe.py:46` | `LOG_PATH = os.path.join(PKG_ROOT, ".work", "logs", "ledger-watchdog.log")` | 含 |
| `watchdog-launcher.py:28` | `LOG = os.path.join(ROOT, ".work", "logs", "ledger-watchdog.log")` | 含 |

- 含 `".work"` 行计数实测 ＝ **3**（`| grep -c '".work"'`）；反例自证：无行首锚旧写法同批跑得 **5 行**（子串命中 `:103 _CRASH_LOG_PATH`）＝假红，R-B-1 改法成立。
- **字面面普查 `grep -n 'logs' gateway/ledger_watchdog.py gateway/safeload_probe.py gateway/watchdog-launcher.py gateway/watchdog-console.bat gateway/switch_proxy.py`**（`.bat` 为 GBK 二进制匹配；本席另以 python 按 GBK 解码复核第 12 行）——残存命中逐条归类：

| 类 | 命中行 | 判 |
|---|---|---|
| (a) `.work/logs` 新组合 | `ledger_watchdog.py:97,101,698`；`safeload_probe.py:13,29,44,46`；`watchdog-launcher.py:28`；`watchdog-console.bat:12`（GBK 解码核） | 允许 |
| (b) 无路径语义 | `ledger_watchdog.py:709`（`guard-%s.log`，`LOG_DIR` 派生、零改动） | 允许 |
| (c) 纯文件名 | `switch_proxy.py:392`（现读 `print("    !! watchdog did not relaunch. Check ledger-watchdog.log and "`——无 `logs` 子串，故不在 `logs` grep 命中内，本席单列现读核；**本票不改、已登记**） | 允许 |
| (d) 英文词形 | `ledger_watchdog.py:231`（`re-logs at most once`）、`:232`（`logs immediately`）、`:462`（`them in logs so every view`）、`:946`（`additionally logs one`）、`switch_proxy.py:305`（`only logs on completion`） | 允许 |

- 两行注释新措辞现读：`ledger_watchdog.py:97` ＝ `# 包根＝config / .work/logs / relaunch-now.flag 三锚`；`safeload_probe.py:44` ＝ `# 仓根＝config / .work/logs 两锚`（均斜杠分隔）。**判据 2 过**。
- 扩面自检（不改判据）：`grep -rn 'logs' docs/ | grep -v '\.work/logs'` → **零命中**；`grep -rn '"logs"' --include="*.py"` 于 `gateway/` 之外（剔除 `.venv`/`.scratch`）→ **零命中**；`grep -rn 'logs' README.md INSTALL.md start*.bat start.sh legacy/ service-examples/ monitor/ reporting/ plugins/ eval/` → 仅 `plugins/comfy_split/gateway_keys.example.json` 一行 `_usage` 里英文词形 `key ledger`（无路径语义，与 `logs/` 无关）。

### 判据 3 — 目录与忽略规则

| 项 | 本席现读 | 判 |
|---|---|---|
| 根 `logs/` | `ls -d logs` → `No such file or directory`（**rc=2**，缺位） | 过 |
| `.work/logs/` | `ls -1A \| wc -l` ＝ **26**（逐件名＋大小全列；`ledger-watchdog.log` 2371887／`collector-proxy.log` 95841／`engine-child.log` 2735／`watchdog-crash.log` 0／`guard-*.log` 16 枚／`_launcher_try.log`／`_wd_direct.log`／`watchdog-console.log`／`watchdog-expviz.log`／两枚 `.old`） | 过 |
| 迁前/迁后清单对账 | `.scratch/…/logs-{pre,post}-manifest.tsv` 本席 `diff` → **IDENTICAL（rc=0）**，26 行逐值同 | 过 |
| `ledger-watchdog.log` mtime | 本席首读 **2026-12-31 17:59:21.607**（晚于 W6 17:39:15）、续读 **18:09:23**（在写） | 过 |
| `git check-ignore -v .work/logs/x` | **`.gitignore:16:.work/	.work/logs/x`**（命中 rc=0） | 过 |
| 规则本体在位（补充形） | `git check-ignore -v logs/ledger-watchdog.log` → **`.gitignore:33:logs/`**（rc=0）；`git check-ignore -v logs/` → `.gitignore:33:logs/`（rc=0）；**bare 形 `git check-ignore -v logs` → 无输出 rc=1**（路径不存在时带尾斜杠的目录规则不匹配）——见 **O-2** | 过 |

- 另核「无孤儿写手往旧址重建 `logs/`」：根 `logs/` 自 W4 至本席复核（约 30 分钟、跨 3 轮心跳＋18:03 一轮 guard 重拉）**仍缺位**；`.work/logs` 内 26 件无新增旧名、无 `logs/` 复活迹象 ⇒ W4「文件先迁」与 W5「代码已改」未留中间态（`ledger_watchdog.py:190` `open(...,"a")` 未打到旧址）。

### 判据 4 — 窗口探活（只读面，本席未跑探针）

| 项 | 本席现读 | 判 |
|---|---|---|
| `GET /health` 8080 | **200**（`curl -s -m 4 -o /dev/null -w "%{http_code}"`，未 POST、未带 key） | 过 |
| `GET /health` 8787 | **200** | 过 |
| `GET /ext.json` | **200** | 过 |
| 看门狗进程 | `Get-CimInstance`（`Name -match 'python'` ∧ `CommandLine -match 'gateway[\\/]ledger_watchdog\.py'`）→ **计数 ＝ 1**：**pid 92088**，ppid 113572，**created 2026/12/31 17:39:15**，exe `C:\ProgramData\anaconda3\python.exe` | 过（与回流件 W6 逐值同） |
| 进程自证（日志侧） | `grep 'watchdog started' .work/logs/ledger-watchdog.log` 末行 ＝ `[2026-12-31 17:39:15] watchdog started; pid=92088; … python=C:\ProgramData\anaconda3\pyth…`（**日志文件自身**独立佐证 pid／时刻／解释器） | 过 |
| 端口锁归属 | `Get-NetTCPConnection -LocalPort 43176` → **State=Bound，OwningProcess=92088**（现读＝看门狗持有；该口 bind-only 非 listen，设计件「不得拿 netstat 空行当空闲」的口径成立） | 过 |
| `heartbeat ok` 计数 | **本席分段复核**：`watchdog started`(行 22215) 之前的 `heartbeat ok` 行数 ＝ **5288**（＝回流件「迁前 5288」，独立吻合）→ 之后新增 4 行（17:39:15／17:49:19／17:59:21／18:09:23）→ **现读 5292**（递增，600s 节律） | 过 |
| `relaunch-now.flag` | 现读存在、**mtime ＝ 2026-12-31 17:39:37.765300**（＝回流件所报，逐毫秒同）；日志同行 `[2026-12-31 17:39:37] wake flag touched -> probing now` | 过（**属预期**：设计件 QA O-5 已注该探针第 ③ 臂 touch 该 flag，`.gitignore:22` 在册、不入链、不扰 `git status`） |
| 探针三臂 | 本席**未跑**（非只读探针，本席职权「不得跑」）；回流件 §三 留原文 `lock arm PASS / heartbeat arm PASS / wake arm PASS / safeload probe: ALL PASS (rc=0)` 与 `.scratch/…` 留档一致，且**现态旁证齐备**：43176 Bound(92088)、心跳年龄 23s ≪ 1200s 阈、`wake flag touched` 后 600s 节律未断、18:03 起 guard 重拉生效 ⇒ 三臂结论自洽可采 | 过（采信＋旁证） |

### 判据 5 — §四白名单与包边界机检

| 命令 | 期望 | 本席实测 |
|---|---|---|
| `git ls-files \| grep -v / \| grep -v '^config.json.example$' \| wc -l` | 11 | **11**（逐名：`.gitignore` `CHANGELOG.md` `INSTALL.md` `MANIFEST.md` `README.md` `bootstrap.py` `requirements.txt` `start-daily-report.bat` `start-proxy.bat` `start.bat` `start.sh`） |
| `grep -rn "sys.path.insert" gateway/ plugins/ --include="*.py" \| wc -l` | 14 | **14** |
| `grep -rln "sys.path.insert" gateway/ plugins/ --include="*.py" \| wc -l` | 11 | **11** |
| `grep -rn '^from \.' gateway/ plugins/ --include="*.py" \| wc -l` | 0 | **0** |

**判据 5 过**。另：仓根磁盘现读 34 条目 ＝ 19 目录 ＋ 15 文件（含 `config.json`／`gateway_profile.json`／`relaunch-now.flag` 三枚未跟踪运行件）；无 `logs`、无 `tools`、无 `.playwright-cli`。

### 判据 6 — 守卫册回归（本席自跑四册 ＋ 补 anaconda 读数；**禁写「全绿／零红」**）

**本席现跑读数（四册 × 两解释器，逐册给 `RESULT` 行 ＋ 逐行计数 ＋ 失败名）**：

| 册 | 解释器 | `RESULT:` 行 | PASS/FAIL 逐行 | 失败名 | 基线对表 |
|---|---|---|---|---|---|
| `selftest_comfy_split_parity.py` | `.venv` | `93 passed, 1 failed` | **97 PASS / 1 FAIL**（票 1 QA O-4：RESULT 为截断读数，P7 4 条在 RESULT 后入账） | `P1 blob pin split_gateway.py`（逐字未变） | ＝基线 93/1 ✓ |
| `selftest_watchdog.py` | `.venv` **RUN1** | `93 passed, 2 failed` | 93/2 | `relaunched pid is the fake service`（fake pid=[78400]）、`wake flag triggers fast relaunch` 1.64s | ＝基线「93/2 或 94/1」内 ✓ |
| `selftest_watchdog.py` | `.venv` **RUN2** | `93 passed, 2 failed` | 93/2 | 同上两格（fake pid=[110576]） | 稳定复现 |
| `selftest_watchdog.py` | **anaconda**（本席补跑，闭合设计件「两读数分列」缺口） | **`94 passed, 1 failed`** | 94/1 | 仅 `wake flag triggers fast relaunch` 1.62s | ＝基线 anaconda 94/1 ✓ |
| `selftest_safeload_probe.py` | `.venv` | `17 passed, 2 failed` | 17/2 | `G-SL5 neighbor selftest_watchdog.py green`（邻册报因 `wake flag triggers fast relaunch`）、`G-SL5 neighbor selftest_p5gate_samecard.py green` | ＝基线 17/2 ✓（邻册级联，逐字未变） |
| `selftest_watchdog_heartbeat.py` | `.venv` | `12 passed, 0 failed` | 12/0 | — | ＝基线 12/0 ✓ |

- **F-3 锚钉格**：本席三跑（`.venv`×2、anaconda×1）均 `PASS F-3 named arm body hashes == ANCHOR (16 pins)  drift={}`。
- **E-arm 两格**：本席三跑均 `PASS abs-bat no-cwd-key -> watchdog real launch port up (E-arm)` ＋ `PASS E-arm throwaway port/lock free after cleanup`（**常态**，未见回流件段①的翻面）。
- **对表结论**：四册读数 ＝ `parity 93/1` · `watchdog 93/2（.venv）与 94/1（anaconda）` · `safeload 17/2` · `heartbeat 12/0` —— 与设计件参考基线**逐册一致＝不新增红**；红项名全为既存红（parity P1 blob pin／watchdog 两格时序偶发红／safeload 邻册级联）。
- **残红归因核**：`relaunched pid is the fake service` 与 `wake flag triggers fast relaunch`（1.62–1.64s vs 1.5s 阈）两枚在本次三跑里互换出现（anaconda 只红后者），属**时序偶发**；回流件 §六 B-2 的 E-arm 残留归因（PID 110716 `fake_listener.py 19122`、backlog 打满致两格互换）与本席现读不冲突：**现读残留 ＝ 0**。
- **环境残留已清（本席现读）**：`Get-CimInstance`（`Name -match 'python'` ∧ `CommandLine -match 'fake_listener'`）→ **0 枚**；`Get-NetTCPConnection -LocalPort 19122` → **0 listener**；python `socket.bind(('127.0.0.1',19122))` → **BIND OK（free，即时 close）**；`43982` 同 `BIND OK`；看门狗仍 **1 枚 pid 92088**（本席三次跑册**未**扰动运行态）；根 `logs/` 跑后仍缺位、`.work/logs` 仍 26 件、`git status --porcelain` 仍空。
- **回流件读数与本席独立可核部分**：施工席留档 `.scratch/TK-STRUCT-ROOT-CONVERGE-LOGS-20261231-1/` 的 `RESULT` 行现读为 `base 92/3`、`post 91/4`、`post2 91/4`、`final1 94/1`、`final2 93/2`、`final-safeload 17/2`、`final-heartbeat 12/0`、`final-parity 93/1` —— 与回流件 §五 表**逐值同**（自洽）。
- **判据 6 过**（与基线对表一致＝不新增红；本席**不写「全绿／零红」**）。

### 判据 7 — 写域与 diff 形状

| 项 | 本席现读 |
|---|---|
| `git diff --name-only 463ddec..72f2c0d` | **7 文件**＝写域 6（`docs/STRUCTURE.md`、`docs/watch-guard-contract.md`、`gateway/ledger_watchdog.py`、`gateway/safeload_probe.py`、`gateway/watchdog-console.bat`、`gateway/watchdog-launcher.py`）＋ `tests/selftest_watchdog.py`（甲案授权钉） |
| `git diff --name-only \| grep '\.json$'` | **零命中**（零 `.json` 改动） |
| `git diff --stat 463ddec..72f2c0d` | `8 files changed, 309 insertions(+), 13 deletions(-)`（含回流件 291 新增；写域 6 文件＝12 增 12 删） |
| `git diff --numstat -- gateway/watchdog-console.bat` | `1  1` |

**判据 7 过**（计 `.gitignore:33` 注释的 7 文件形制本票未采纳，回流件 §七-3 有其理由，设计件该处为**建议项**，不判红）。

---

## 六 窗口证据自洽核（W1–W8）

| 步 | 回流件读数 | 本席独立复核 | 判 |
|---|---|---|---|
| W1 | 17:37:58 一次 `Stop-Process -Id 70988,53292 -Force`；停后 `REMAIN_COUNT=0`；`/health` 8080/8787 仍 200 | **日志侧独立佐证**：`watchdog started` 序列末三笔＝`[2026-12-26 05:35:48] pid=53292` → 中间**无**任何启动行 → `[2026-12-31 17:39:15] pid=92088`；`[2026-12-26 05:35:48] pid=53292` 与回流件所报 53292 创建时间**逐值吻合**（外部佐证）。pid **70988 无启动行**（`grep 'pid=70988'` 零命中）——与「`--lock-wait` 备用实例未持锁、无启动日志」一致，但该枚身份**不可独立复算**（见 O-7）。停后无热备接管的现态＝单枚 92088 | 过（含 O-7 标注） |
| W2 | `bind(127.0.0.1:43176)` **attempt 1 即 BIND OK**；未用 netstat 旁证 | 本席现读该口 **State=Bound，Owner=92088**（＝W6 之后新实例持锁）；W2 时刻读数不可重放（时点性），但「现态口被 92088 持／停后空闲可 bind」逻辑自洽；设计件 W2 口径（只用 bind 探针）被照录 | 过（时点读数采信） |
| W3 | `mkdir -p .work/logs` rc=0；未依赖 `:104` makedirs | 现读 `.work/logs` 在场，`ledger_watchdog.py:104` makedirs 为**启动后兜底**（W4 早于 W6，故须显式建＝口径正确） | 过 |
| W4 | 26 件逐件 `mv -n`，同盘零拷贝，`rmdir logs` rc=0，清单 `diff` IDENTICAL | 本席 `diff pre/post` ＝ **IDENTICAL（rc=0）**；`.work/logs` 现 26 件；根 `logs/` 缺位 | 过 |
| W5 | 4 代码文件 9 处 ＋ 2 文档 3 处 ＝ 12 处／6 文件；`git diff --name-only` ⊂ 写域；`-- plugins tests reporting monitor models` 空 | 本席逐 hunk 复算 ＝ 12 处（§二 表），`tests/` 除授权钉外空、`plugins/reporting/monitor/models` 空 | 过 |
| W6 | 起 pid **92088**，解释器 anaconda，`creationflags=0x1000208`（DETACHED｜NEW_PROCESS_GROUP｜BREAKAWAY_FROM_JOB），cwd 仓根 | 现读进程 **pid 92088 / created 2026/12/31 17:39:15 / exe anaconda**；日志 `watchdog started; pid=92088; … python=C:\ProgramData\anaconda3\pyth…`；日志同刻有 `proxy relaunch route: via its launch script (proxy_launch)`（非 bat／launcher 通道）＋ `heartbeat ok … cycle=0` ＝启动即打首跳（该册 F-3「首跳注」行为一致）。`creationflags` 数值本身不可现读（时点性），采信 | 过 |
| W7 | `/health` 200；心跳 **5288→5289**；探针 ALL PASS | 本席现读：`heartbeat ok` 在 `watchdog started` **之前恰 5288 行**（独立复算＝迁前值），之后 ＋4 → 现 5292（递增）；`/health` 200；`relaunch-now.flag` mtime **17:39:37.765** ＋ 日志行 `[2026-12-31 17:39:37] wake flag touched -> probing now` 双证探针第 ③ 臂在窗口内跑过 | 过 |
| W8 | 17:39:41 收尾：根 `logs/` 缺位、`/ext.json` 200、`.work/logs` 26 件 | 本席 18:0x 复核同态（＋17:51／17:59／18:09 三次心跳续写证明运行面持续健康） | 过 |
| **W1–W5 禁人为二次启动** | 回流件 §七-5 自证 | **仅凭回流件声明**（属**自陈，无法由机器独立否证**）；弱旁证＝`watchdog started` 序列在 17:38–17:39:15 之间零中间启动行（若旧常量实例起回会留 `watchdog started` 行并重建根 `logs/`，现读**两者皆无**）。**如实标注，不算必改**（见 O-8） | 标注 |

- 窗口时序：W1 17:37:58 → W6 17:39:15（现读进程创建时间**同值**）→ W7 17:39:37（flag mtime **同值**）→ W8 17:39:41，与现读运行态（pid 92088 创建≈17:39）**全链一致**。

---

## 七 同步面

| 项 | 本席现读 |
|---|---|
| `git status -sb` | `## main...origin/main`（**无 ahead/behind**） |
| `git rev-parse HEAD` | `5742a1287a5c61031a3993b7ad08dddbc5101c13` |
| `git rev-parse origin/main` | **同值 `5742a12…`**；`git rev-list --left-right --count origin/main...HEAD` ＝ **`0 0`** |
| 推送留痕 | `git reflog show origin/main` → `5742a12 refs/remotes/origin/main@{0}: update by push`、`72f2c0d @{1}: update by push`、`463ddec @{2}: update by push`（本地跟踪引用由 push 更新，与回流件 §八 追记同源） |
| `git ls-remote origin refs/heads/main` | **本环境网络不可达**（`fatal: unable to access … Recv failure: Connection was reset`）⇒ 远端实态**未由本席联外核**（见 O-4） |
| `git status --porcelain` | **空**（本席落盘后仅本审计件 `??`） |

---

## 八 禁词检查

- `grep -n "全绿\|零红\|全部通过"` 回流件 → **2 行**，均为**禁令句语境**：L108「## 五 验收判据 1–7 逐条读数（**禁写**「全绿／零红」）」、L197「**对表结论（逐条给实测，不写「全绿／零红」）**」；**无一句断言性使用**。**合规**。
- 承变更提交信息（`git log -1 --format=%B 72f2c0d`）→ **零命中**；追记提交信息亦无。**合规**。

---

## 九 登记行核对（票面指定 6 项，逐条在位）

| # | 应登记 | 回流件落点 | 判 |
|---|---|---|---|
| ① | `gateway/switch_proxy.py:392` 不改 ＋ 理由 | **§七-1**：纯文件名无路径语义；旁证同件 `:305` 英文词形 | 在位 |
| ② | `watchdog-launcher.py:28` 死常量仅一致性 | **§七-2**：本文件内零消费（`grep -n "LOG"` 仅该行；`__main__` 只读 `LOCK`/`PY`/`WD`）→ 改它仅一致性、不改行为 | 在位（本席核 `grep -n 'LOG' gateway/watchdog-launcher.py` 命中仅该行） |
| ③ | `.gitignore:16` 已覆盖 `.work/logs`、未加注释（写域恰 6 文件） | **§七-3**：规则 `:33 logs/` 保留、建议项未采纳＋理由（`:16 .work/` 已覆盖、加注释多出第 7 件无功能收益）；判据 3 `check-ignore` 实测命中 `:16` | 在位（本席核 `.gitignore` 零 diff、`:16`/`:33` 双命中实测） |
| ④ | B-2 残留观察条（E-arm 失败可能残留 `fake_listener.py` 占 19122、backlog 打满致两格互换；本票未修、登记后续） | **§七-10**（含「建议：E-arm 收尾补兜底清理＋跑前 19122 空闲前置断言」「本票未改该册 E-arm 任何代码或断言」） | 在位 |
| ⑤ | 探针副作用（`relaunch-now.flag`） | **§三**（实测确认 mtime 更新至 17:39:37.765 ＋ 触发一轮提前探活；只窗口内跑过一次）＋ **§七-7** | 在位（本席实测 mtime 同值） |
| ⑥ | 票面增补（B-1 滚钉） | **§七.9**（单列、写明甲/乙两案与裁定理由、改动实形、现算自证、闭集口径） | 在位 |

---

## 十 观察（9 条，均非必改）

**O-1 滚正注首句措辞与实态不符（「main 唯一改动」）**
- 现读 `tests/selftest_watchdog.py:1212-1216` 5 行注首句＝`…＝main 唯一改动＝gateway/ledger_watchdog.py:698 docstring`。实态：本票 `main` 本体**零改**（该钉 `b7d2f8c4` 未动，本席 drift 复算空证），被改的是 `launch_guarded` 的 `body[0]`——该注**次句**已自陈「`该 docstring 系 launch_guarded body[0] 故本钉随动`」，故读者不致误解，但「main 唯一改动」为历次随修注的模板措辞、此处**不准**。
- 影响：注释措辞，零功能影响。**建议**：后续任一触该册的票顺手把该句改为「唯一改动＝`launch_guarded` body[0]（`:698` docstring）」；本票不必返工。

**O-2 回流件括注 `git check-ignore -v logs` 仍命中——bare 形现读不命中**
- 本席实测：bare 形 `git check-ignore -v logs` → 无输出 **rc=1**（路径已不存在，带尾斜杠的目录规则 `:33 logs/` 不匹配非目录路径）；**可复现形**：`git check-ignore -v logs/` → `.gitignore:33:logs/`（rc=0）、`git check-ignore -v logs/ledger-watchdog.log` → `.gitignore:33:logs/`（rc=0）、`git check-ignore -v .work/logs/x` → `.gitignore:16:.work/`（rc=0）。
- 影响：判据 3 的**实质成立**（规则本体在位、覆盖双证），仅回流件括注的**命令形**需加尾斜杠才可复现。属判据写法/时点口径，**建议**后续引用固定写「`… -v logs/` 或 `… -v logs/<file>`」。同型先例＝票 1 QA 审计件 O-1（bare 形 rc=1）。

**O-3 判据 6 的 anaconda 解释器读数在回流件缺失（自陈）——本席已补跑闭合**
- 设计件判据 6 要求「回流件须登记跑册解释器（`.venv`／anaconda 两读数分列）」；回流件 §五 首行自陈「**未用 anaconda 复核**（只有一套解释器读数）」——**如实披露，未粉饰**。
- 本席以 `C:/ProgramData/anaconda3/python.exe tests/selftest_watchdog.py` 补跑 → **`94 passed, 1 failed`**（仅 `wake flag triggers fast relaunch` 1.62s；F-3 PASS drift={}；E-arm 两格 PASS），与设计件 anaconda 基线 94/1 **吻合**。缺口已由本席读数闭合，**不作为必改**；建议今后回流件若只跑一套解释器，提前照此形制显式声明并请 QA 补跑。

**O-4 远端 `ls-remote` 本环境不可达（未联外核）**
- `git -c http.proxy= -c https.proxy= ls-remote origin refs/heads/main` → `Recv failure: Connection was reset`（本席环境出网受限）。推送事实由 ① 本地 tracking ref `origin/main == HEAD`、② `reflog` 的 `update by push` 两条独立留痕佐证；**远端真值未采信为已核**。建议主理人另在可出网面复核一次。

**O-5 判据 7 原文「`tests` 面空」与甲案授权后实态冲突（口径需留一笔）**
- 设计件 §3.2／票 2 判据 7 写「`git diff --stat -- plugins tests reporting monitor models` → 空」；甲案授权后 `tests/selftest_watchdog.py` 为合法改动件，该子句**不再可达空**（本席现读：`tests/` 恰 1 行）。
- 授权与实态在回流件 §六 主理人裁定 ＋ §七.9 均已登记，施工侧无责；**建议**主理人在设计件订正记录或票面增补册留一行「判据 7 的 `tests` 空集口径改为『`tests/` 仅 `selftest_watchdog.py` 一处随修钉』」，免后续复验误判红。

**O-6 追记提交形制与派单文书所载不同（4 增 3 删 vs「两行」）**
- `git diff 72f2c0d..5742a12 --numstat` ＝ `4 3`（受改＝回流件）；逐行读：改动**全在 §八「追记槽」节内**（槽标题加时点 1 行改 ＋ 两行「待填」→ 实值 2 行改 ＋ 新增 1 行追记说明）。派单文书说「只改回流件追记槽两行」＝**口径偏窄**；实质（只改追记槽、零触写域件）**成立**，`git show --name-status 5742a12` 仅 1 路径自证。非必改，如实登。

**O-7 pid 70988 身份不可独立复算（自陈面）**
- `grep 'pid=70988' .work/logs/ledger-watchdog.log` **零命中**（备用实例未持锁→无启动行，与 `--lock-wait` 语义一致）：其解释器（`.venv`）与创建时间（2026-12-26 05:35:48）**无法由存活证据复算**，只能取 W1 过程清单自陈。同刻 53292 的创建时间有日志 `watchdog started; pid=53292`（2026-12-26 05:35:48）外部佐证，可作旁证链。**属「无法由机器独立否证」项，如实标注**。

**O-8 W1–W5「禁人为二次启动」自证＝自陈**
- 回流件 §七-5 为自陈；机器侧可用弱旁证＝`watchdog started` 序列在 17:38–17:39:15 零中间启动行 ＋ 根 `logs/` 未复活 ＋ 现读单枚 92088。**不能独立否证，亦无反证**。如实标注（派单明示不算必改）。

**O-9 `tests/` 侧一处旧措辞残字（英文词形，无路径语义；tests 属禁改面）**
- `tests/selftest_watchdog_heartbeat.py:22` 注释含 `real logs/ never…`（英文 `logs/` 词形，语义＝"never touches the real logs dir"，无路径契约）；在 `tests/` 禁改面内、本票不动。**建议**归该册的后续票顺手改「real `.work/logs`」。

---

## 十一 口径偏差裁定（1 条）

- **D-1（判据 1 的 alt3 结构性自命中）→ 裁定「可接受（口径偏差）」**：论证见 §五 判据 1。责任落**判据命令写法**（与设计件自陈「取旧拼法零命中而非 `"logs"` 零命中」的意图相悖），**不落施工结果**；替代判别式（本席已跑通）：alt1／alt2 零命中 ＋ 新形正判 `grep -rn '"\.work", "logs"' gateway/ --include="*.py"` ＝3 行 ＋ ast 严格判别式（`"logs"` 字面 3 处、非 `.work` 前缀 0 处）。建议后续判据 1 删 alt3 或改前实参锚定形 `grep -rnE '(PKG_ROOT|ROOT|LOG_DIR), "logs"'`。

---

## 十二 现读留痕（本席本轮原始命令与读数）

```
git log --oneline -6        -> 5742a12 / 72f2c0d / 463ddec / 2e27247 / 01ff141 / bd1431d
git status --porcelain      -> 空 ；git status -sb -> ## main...origin/main（ahead/behind 0/0）
git show --name-status 72f2c0d  -> 8 路径（6 写域 M ＋ tests/selftest_watchdog.py M ＋ 回流件 A）
git show --name-status 5742a12  -> 1 路径 M 回流件（--numstat 4/3，只在追记槽节内）
git diff --numstat 463ddec..72f2c0d -> 291/0、2/2、1/1、3/3、4/4、1/1、1/1、6/1
git diff --stat 463ddec..72f2c0d    -> 8 files changed, 309 insertions(+), 13 deletions(-)
git diff --name-only … -- config.json config.json.example -> 空
git diff --name-only … -- plugins reporting monitor models -> 空
git diff --name-only … -- tests/ -> tests/selftest_watchdog.py（1 行）
git diff --name-status --diff-filter=MD … -- .collab -> 空
git diff --numstat … -- gateway/watchdog-console.bat -> 1  1
bat 字节：798 B / BOM 无 / CRLF 23 / LF 23 / 裸CR 0 / segs 24 / L12 decode('gbk') 含 .work/logs/ / 整件 utf-8 解码失败（GBK 未被 UTF-8 重存）
行尾保持：ledger_watchdog 1594→1594；watchdog-launcher BOM True→True、66→66；safeload 206→206；STRUCTURE 155→155；wgc 88→88；selftest_watchdog 1306→1311
ast 复算 16 枚 ANCHOR：arms=16，drift={}，launch_guarded=b1876c74；反事实还原 :698 → launch_guarded=9c0f5c23（drift 仅此一枚）
判据1：alt1 rc=1 / alt2 rc=1 / alt3 2 行（safeload_probe.py:46、watchdog-launcher.py:28，均新写法）；ast "logs" 字面 3 处、非 .work 前缀 0 处
判据2：^(LOG_DIR|LOG_PATH|LOG) =  恰 4 行、含 ".work" 3 行；旧无锚形 5 行（:103 假红）
判据3：ls -d logs -> rc=2；ls -1A .work/logs | wc -l -> 26；pre/post manifest diff -> IDENTICAL
       预读 ledger-watchdog.log mtime 17:59:21.607 → 续读 18:09:23（在写）
       check-ignore -v .work/logs/x -> :16:.work/ ；-v logs/ledger-watchdog.log -> :33:logs/
       -v logs/ -> :33:logs/ ；-v logs（bare）-> 无输出 rc=1
判据4：curl 8080/health 200、8787/health 200、8080/ext.json 200（只 GET，无 key）
       Win32_Process：ledger_watchdog 计数=1（pid 92088, ppid 113572, created 2026/12/31 17:39:15, anaconda）
       Get-NetTCPConnection -LocalPort 43176 -> Bound, OwningProcess 92088
       heartbeat ok：started 行前 5288 行；现总 5292（17:39:15→17:49:19→17:59:21→18:09:23）
       relaunch-now.flag mtime 2026-12-31 17:39:37.765300
判据5：11 / 14 / 11 / 0
判据6：parity(.venv) 93/1（97 PASS/1 FAIL，P1 blob pin split_gateway.py）
       watchdog(.venv) RUN1 93/2、RUN2 93/2；watchdog(anaconda) 94/1
       三跑 F-3 PASS drift={}；E-arm 两格三跑全 PASS
       safeload(.venv) 17/2；heartbeat(.venv) 12/0
       残留：fake_listener python 进程 0、Get-NetTCPConnection 19122 = 0、bind 19122/43982 = OK free
       跑后：根 logs 仍缺位、.work/logs 仍 26、git status 仍空、看门狗仍 1 枚 pid 92088
判据7：diff 7 文件（6+钉）；零 .json；bat numstat 1/1
同步：HEAD=5742a12；origin/main=5742a12；left-right 0 0；reflog「update by push」
      ls-remote origin -> Connection was reset（出网受限，未联外核）
禁词：回流件 2 行均为禁令句；提交信息零命中
仓根：34 条目＝19 目录＋15 文件；无 logs / tools / .playwright-cli
```

---

## 十三 结论与处置

1. **终判：`ROOT-CONVERGE-T2-QA: PASS`（必改 0 条）**。票 2 六条验收判据＋写域闭集＋窗口证据逐条经本席现读/现跑复核全过：
   - **写域零越界**：8 路径＝写域 6 文件（12 处／12 增 12 删）＋甲案授权随修钉 1 ＋回流件 1；`config.json`／`config.json.example`／`plugins`／`reporting`／`monitor`／`models`／`.gitignore`／`.collab` 既有件／`gateway` 其余 17 件**全零改**；追记提交只改回流件追记槽。
   - **12 处逐点与设计件表一致**（§二 表，含 `.bat:12` GBK 字节面、`STRUCTURE.md:14` 已删 `logs/` 字面、`:66` 三锚斜杠分隔新措辞）。
   - **GBK/CRLF 保持**：`.bat` 798 B／BOM 无／CRLF 23／24 行／第 12 行 GBK 含 `.work/logs/`／整件非 UTF-8 可解；`numstat 1/1` 单行替换；另 6 件行尾/BOM 三列比对一致。
   - **锚钉滚正合法且最小**：`launch_guarded` 现算＝`b1876c74`＝钉；16 枚 **drift={}**；反事实还原 `:698` 得回 `9c0f5c23`（唯一漂移源闭环）；该册仅 1 hunk（5 行注＋1 行 hash），其余断言零改。
   - **运行态健康（只读实证）**：8080／8787 `/health` 200、`/ext.json` 200；看门狗**恰 1 枚** pid 92088（17:39:15 起、anaconda、持 43176 锁口 Bound）；心跳 5288（迁前）→**5292**（递增，600s 节律）；根 `logs/` 缺位、`.work/logs` 26 件（迁前后清单 IDENTICAL）；`relaunch-now.flag` mtime 17:39:37.765 与日志 `wake flag touched` 双证探针在窗口内跑过（副作用属预期，O-5 已预告）。
   - **判据 5／7 机检值全中**（11／14／11／0；7 文件、零 `.json`）；**判据 6 与基线对表一致＝不新增红**（parity 93/1·97 PASS＋1 FAIL；watchdog 93/2（.venv）×2 与 **94/1（anaconda，本席补跑）**；safeload 17/2 邻册级联；heartbeat 12/0；F-3 绿、E-arm 两格绿；19122 残留 0、19122/43982 bind free）。**本席不写「全绿／零红」。**
   - **窗口 W1–W8 自洽**：日志侧独立佐证 53292（2026-12-26 05:35:48）→ 零中间启动 → 92088（17:39:15）；W6 时刻／解释器／flag mtime／心跳基准逐值吻合。
   - **禁词合规**（仅禁令句）、**六项登记全在位**（含甲/乙两案与理由）。
2. **口径偏差 1 条（D-1）裁「可接受（口径偏差）」**：判据 1 alt3 结构性自命中——责任在判据命令写法（与设计件自陈意图相悖），施工结果无责；替代判别式本席已跑通（见 §十一）。
3. **后续件建议 4 条（非本票必改，交主理人随票带走）**：
   - D-1／O-2 的**判据写法修订**（判据 1 删 alt3 或改前实参锚定；判据 3 的 `check-ignore` 引用固定用 `logs/` 尾斜杠形或子路径形）。
   - O-5：判据 7 的 `tests` 空集口径在甲案授权后需在设计件/票面增补册留一行订正。
   - O-3／O-4：回流件「两解释器分列」缺口由本席补跑闭合（94/1）；远端推送请主理人在可出网面复核一次（本席 `ls-remote` 不可达）。
   - O-1／O-9：两处注释措辞（`tests/selftest_watchdog.py:1212` 的「main 唯一改动」、`tests/selftest_watchdog_heartbeat.py:22` 的 `real logs/`）建议归后续触该两册的票顺手勘正，零功能影响。
4. 本席本轮**只读**（唯一写入＝本件）；未 `git add`／`commit`／`push`（主理人另派补链）；未跑 `gateway/safeload_probe.py`（非只读探针，本席职权禁止）；未重启／杀任何进程。

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，未引用外部契约主张；全部读数、行号、字节数、hash、跑册计数均为本席本轮现读/现跑复算（跑册解释器两套分列：`.venv\Scripts\python.exe`（3.11.5）／`C:\ProgramData\anaconda3\python.exe`（3.11.5））；`git ls-remote` 一项失败已如实登记。按义务面如实登记缺槽行例外——内部验收结论件，不外发。

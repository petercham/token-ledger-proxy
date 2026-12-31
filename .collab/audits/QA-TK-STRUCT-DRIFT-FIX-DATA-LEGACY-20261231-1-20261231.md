ROOT-CONVERGE-T3-QA: PASS
（必改 0 条 · 观察 4 条 · 口径偏差裁定 2 条——D-1／D-2 均判「可接受（口径偏差）」；含 2026-12-31 **附记·O-1 扩域复验**（提交 `6eaea75`，扩域通过、必改仍 0），见文末）

# 票 3 独立验收（仓根收敛·`data/`／`legacy/` 漂移正文修复，零重启零行为变更）`TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1`

- 验收席：QA（rootconverge-t3-qa · 沈得严）· 一票一新鲜实例 · **本票唯一验收席位**（独立复审，不采信施工席自报数字，全部读数由本席现读现跑复算）
- 票：`TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1`（设计依据 `.collab/architect/ROOT-CONVERGE-20261231.md` **§1.1 L38–46（F-1~F-4）＋ §六 票 3 L310–313**，sha256 `c7d16317…a2bb`）
- 被验件：承变更提交 **`7e139c0b133f9f12971e9fb7a50cbaaf3883723d`**（`8 files changed, 249 insertions(+), 23 deletions(-)`）＋ 追记提交 **`40cba97d423c0805b98fa8afbcc8d7a334a5994f`**（1 路径＝回流件追记槽）
- 线索件：`.collab/returns/engineer/RTN-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-v1.md`（**只作线索**；本件每条读数独立复算，不抄回流件）
- 现读基线：`git rev-parse HEAD` ＝ `40cba97…`（`git log --oneline -4` ＝ `40cba97` / `7e139c0` / `c12f12e` / `5742a12`）；`git status --porcelain` **空**（本件为落盘后唯一 `??`）；`git status -sb` ＝ `## main...origin/main`（无 ahead/behind 段）；`git rev-list --left-right --count origin/main...HEAD` ＝ `0	0`
- 只读纪律：未改码、未改配置、未重启、未杀进程、**未跑 POST／未带 key**、**未跑 `gateway/safeload_probe.py`**（该件第 ③ 臂 `touch relaunch-now.flag`，属非只读探针）、**未跑 `bootstrap.py --init`**（写 `config.json`）、未 `git add`/`commit`/`push`；HTTP 只 GET 本机回环；唯一写入＝本件（`.collab/audits/`＝本席授权写域）
- 只读替代披露（1 处）：派单项 9 要求 `py_compile bootstrap.py`——该命令会在仓根写 `__pycache__/bootstrap.cpython-313.pyc`（改文件），违本席只读纪律；本席改以**内存 `compile()`**等价核语法（rc=0），且跑后 `git status --porcelain` 仍空、该 pyc mtime 仍为施工席时点 `2026-12-31 18:21:30.743`（未被本席重写）
- **机械锁绿≠验收绿**（本席职权四行）：本票被验面为**纯文档／自启样例／缺省值字面**，不含渲染结果类对象（无 UI／海报／logo／报表渲染交付），该条人工闸触发条件不成立，故本件不设渲染取证工件节
- 取数时点：**2026-12-31T18:28:27+0800**（`date` 现读）

---

## 一 写域闭集核对（`git show` / `--numstat` 实读）

### 1.1 承变更 `7e139c0`（8 路径）

`git show --name-status 7e139c0`：

| # | 类 | 路径 | 状态 | 闭集判 |
|---|---|---|---|---|
| 1 | 写域·文档 | `README.md` | `M` | 在闭集（8 行） |
| 2 | 写域·文档 | `INSTALL.md` | `M` | 在闭集（**6 行**，含主理人订正增补的 F-2 两行） |
| 3 | 写域·文档 | `docs/product-requirements.md` | `M` | 在闭集（3 行） |
| 4 | 写域·文档 | `docs/README.md` | `M` | 在闭集（1 行＝标题） |
| 5 | 写域·自启样例 | `service-examples/token-ledger.service` | `M` | 在闭集（2 行＝`:14,:15`） |
| 6 | 写域·自启样例 | `service-examples/com.token.ledger.plist` | `M` | 在闭集（2 行＝`:20,:22`） |
| 7 | 写域·缺省值 | `bootstrap.py` | `M` | 在闭集（1 行＝`:69`） |
| 8 | 写域·回流件 | `.collab/returns/engineer/RTN-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-v1.md` | `A` | 在闭集（回流件 1 件） |

合账：`git diff c12f12e..7e139c0 --numstat` ＝ `226/0`（回流件）＋ `8/8`＋`6/6`＋`3/3`＋`2/2`＋`2/2`＋`1/1`＋`1/1` ⇒ **写域 7 文件恰 23 增 23 删**；`git show --shortstat 7e139c0` ＝ `8 files changed, 249 insertions(+), 23 deletions(-)`（249＝226＋23），与派单口径逐值吻合。

### 1.2 追记提交 `40cba97`（1 路径）

`git show --name-status 40cba97` ＝ **1 路径** `M`（回流件）；`git diff --numstat 7e139c0..40cba97` ＝ `3	2`；`git diff -U0 7e139c0..40cba97` 的 hunk 仅 `@@ -219,2 +219,3 @@`（§八「追记槽」块内）⇒ 承变更正文（§一–§七、§九）零改动，非越界。

### 1.3 23 处逐行字符级复算（本席 python `difflib` 现算，非目视）

以 `git show c12f12e:<f>` 与工作树（CRLF→LF 归一）逐字符比，每件「每行只 1 处最小替换」，增量逐字符可对账：

| 件 | 字符数 旧→新 | 字符差 | 字节差（UTF-8） | 行级替换形制 |
|---|---|---|---|---|
| `README.md` | 20262 → 20342 | **+80** | +80 | `:68,76,156,157,158,182,262` 各 `data`→`.work/ledger`（+8）×7 ＋ `:83` 三示例（`@here/`·`@pkg/`·`~/` 各 +8）×3 ⇒ 共 10 处×+8 |
| `INSTALL.md` | 7311 → 7339 | **+28** | +28 | 4 处 `data`→`.work/ledger`（+8×4＝+32）− 2 处 `legacy/README.md`→`docs/README.md`（−2×2＝−4） |
| `docs/product-requirements.md` | 8293 → 8317 | **+24** | +24 | `:26,:27,:28` 各 +8 |
| `docs/README.md` | 481 → 495 | +14 | **+31** | 标题重写（删 ` legacy/ ·` 10 字符，增 `（原 legacy/ 目录，已迁至 docs/）` 24 字符；件内含 CJK ⇒ 字符差 ≠ 字节差，非矛盾。回流件 §三 记 +31 与本席**字节**复算一致） |
| `service-examples/token-ledger.service` | 501 → 513 | **+12** | +12 | `:14,:15` 各 `data`→`.work/logs`（4→10，+6） |
| `service-examples/com.token.ledger.plist` | 755 → 767 | **+12** | +12 | `:20,:22` 各 +6 |
| `bootstrap.py` | 8762 → 8770 | **+8** | +8 | `:69` 一处 +8 |

- 逐 hunk 字符级替换明细（本席现算，抽关键四行）：
  - `README.md:158`：`old[3:7]='data'` → `new[3:15]='.work/ledger'`，**`usage-data.js` 逐字节原样**（同行其余 0 改）。
  - `README.md:262`（该行 800+ 字）：**仅** `old[47:51]='data'` → `new[47:59]='.work/ledger'`（+8 字符），其余全字符等——「只换 `data/`→`.work/ledger/`」成立。
  - `bootstrap.py:69`：`old[51:55]` 段替换，`cfg.get("out_dir") or …` 逻辑、`HERE` 实参、缩进与整行结构零动（`git diff` 该 hunk 显示 `out = expand_path(cfg.get("out_dir") or "@here/.work/ledger", HERE)`）。
  - `docs/README.md:1`：见 §四。

### 1.4 越界面逐条空证

| 命令 | 读数 |
|---|---|
| `git diff c12f12e..7e139c0 --stat -- gateway plugins tests reporting monitor models config.json config.json.example` | **空（0 行）** |
| `git diff c12f12e..7e139c0 --stat -- docs/STRUCTURE.md docs/watch-guard-contract.md` | **空（0 行）** |
| `git diff c12f12e..7e139c0 -- gateway \| wc -l` | **0**（运行代码零改，与「零行为变更」自洽） |
| `sed -n '7p' gateway/paths.py` | `    @here/data          -> <directory containing the config file>/data` ⇒ **未被改**（允许留清单第 1 项在位） |
| `README.md:168` | `git diff -U0 c12f12e..7e139c0 -- README.md \| grep '^@@'` 新范围＝`68`、`76`、`83`、`156,3`、`182`、`262` ⇒ **168 不在任何 hunk 内**；且 `git show HEAD:README.md \| sed -n '168p'` 与工作树 `:168`（去 CR）`diff` 输出空＝**逐字节相同** |
| `git diff -- config.json \| wc -l` | **0**（配置面零改） |

---

## 二 判据 1–5 逐条（本席实跑）

### 判据 1 — 文档面旧口径零命中　**过**

`grep -rnE 'data/|@here/data|@pkg/data|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/` ⇒ **零命中，rc=1**（本席现跑）。
改前基线独立复算：`git grep -nE '同上 pattern' c12f12e -- 同四路径` ⇒ **19 行**（`README.md` 8 · `INSTALL.md` 4 · `docs/product-requirements.md` 3 · `.plist` 2 · `.service` 2），与设计件 §1.1 F-4「19 处」计数吻合。
（另核 `docs/README.md` 正文非零命中：本席现读该件全文，`data/`／`legacy/` 字形**仅**第 1 行历史括注 1 处，其余行零命中 ⇒ 写域第 4 件正文无残存旧口径。）

### 判据 2 — `bootstrap.py` 缺省值　**过**

`grep -rn "@here/data" bootstrap.py`（单件命令，未与 `gateway/paths.py` 同批）⇒ **零命中，rc=1**。

### 判据 3 — `legacy/README.md`　**过（含 1 处禁改面残留，裁定见 §四 D-1）**

| 面 | 读数 |
|---|---|
| `grep -rn "legacy/README.md" README.md INSTALL.md` | **零命中，rc=1**（写域内清零） |
| `grep -rn "legacy/README.md" README.md INSTALL.md docs/` | **1 行命中**：`docs/STRUCTURE.md:12` ＝ `| 规范域 | \`docs/\` | 规范＋说明域（本文件、README.md〔原 legacy/README.md〕、截图配图） |` |
| 改前基线 | `git grep -n "legacy/README.md" c12f12e -- README.md INSTALL.md docs/` ⇒ 3 行（`INSTALL.md:26`、`INSTALL.md:123`、`docs/STRUCTURE.md:12`）⇒ 写域内 2 行已清、禁改面 1 行留 |

### 判据 4 — 两自启样例 `data` 零命中　**过**

`grep -n "data" service-examples/token-ledger.service service-examples/com.token.ledger.plist` ⇒ **零命中，rc=1**。
上下文现读（语义核）：
- `.service:14-15` ＝ `StandardOutput=append:/opt/token-ledger-proxy/.work/logs/systemd.log` ／ `StandardError=append:/opt/token-ledger-proxy/.work/logs/systemd.log`（位于 `Restart=always`／`RestartSec=5` 之后，`[Install]` 之前，原位未动）；
- `.plist:20` ＝ `<key>StandardOutPath</key>` 之值、`:22` ＝ `<key>StandardErrorPath</key>` 之值，两值同改 `/opt/token-ledger-proxy/.work/logs/launchd.log`。
- **语义合理性**：票 2 已把运行日志域收口到 `.work/logs`（`gateway/ledger_watchdog.py:101 LOG_DIR`；盘上 `.work/logs` 现读 **26 件**在位，根 `logs/` 缺位）⇒ 自启样例指向同一域，不再指已消亡的 `data/`，无第二真源。**判：合理**。（目录前提的边角注记见 O-3。）

### 判据 5 — `python bootstrap.py --check`　**过**

`python bootstrap.py --check` ⇒ **EXIT=0**；stdout 摘要：`8 × [OK]`（Python 3.13.14·win32／必需文件齐全 16 个／数据目录可写 `…\.work\ledger`／引擎上游可达 127.0.0.1:8787／防重复端口 43177 空闲／监控页自带 `/monitor`／key_labels 4 条／nvidia-smi 2 张卡）＋ `2 × [注意]`（8080 已被监听／未装 psutil）＋ 结论行「可以启动（2 条注意事项，不影响记账）」——与回流件 §五 判据 5 转录**逐行一致**（本席现跑对拍）。
只读性：跑后 `git status --porcelain` 仍**空**、`git diff -- config.json` **0 行** ⇒ `--check` 未写盘、`config.json` 未被触碰。**未跑 `--init`**。

---

## 三 判据 6/7 — diff 闭集与形状　**过**

- 判据 6：`git diff c12f12e..7e139c0 --numstat` 逐件 `8/8`、`6/6`、`3/3`、`2/2`、`2/2`、`1/1`、`1/1`（§1.1）；两处 `--stat` 空（§1.4）。
- 判据 7（形状）：
  - **行尾／无整文件重写**：7 件工作树 CR 行数＝HEAD CR 行数，**逐件相等**：`README 349/349`、`INSTALL 127/127`、`product-requirements 144/144`、`docs/README 14/14`、`.service 18/18`、`.plist 24/24`、`bootstrap.py 244/244`（且各件总行数亦相等）。
  - **语法**：内存 `compile()` rc=0（替代 `py_compile`，理由见本件卷首披露）。
  - **word-diff 目视**：`git diff c12f12e..7e139c0 --word-diff=plain -U0` 全 23 hunk 逐处读过——**每处仅路径／字面前缀替换**，无字段名、数字、标点、语义改动；`README:158` 的 `usage-data.js`、`README:262` 的 800+ 字余文、`INSTALL:26/:123` 的 `legacy/collector_log.py`（该件实体仍在 `legacy/`）与括注句均原样。

---

## 四 两处口径偏差裁定（D-1／D-2）

### D-1　判据 3 在 `docs/STRUCTURE.md:12` 残留 1 处命中　→ **裁：可接受（禁改面历史括注）**

- 现读上下文（本席 `sed -n '10,16p' docs/STRUCTURE.md`）该行处在「§一 区划表」的规范域行：`| 规范域 | \`docs/\` | 规范＋说明域（本文件、README.md〔原 legacy/README.md〕、截图配图） |`。
- 该字串是**括号内的历史来源标注**（「**原** legacy/README.md」），不作当前路径引导；而 F-2 的两处（`INSTALL.md:26`／`:123`）是「需按 `legacy/README.md` 手工配 profile」的**现行操作指引**——两者不同类。
- 且 `docs/README.md:1` 已改标题去掉 `legacy/` 的当前路径引导（见 D-2 附核），历史追溯由括注承担，口径一致。
- `docs/STRUCTURE.md` 系本票派单明列**禁改**件（`git diff c12f12e..7e139c0 -- docs/STRUCTURE.md` 空）⇒ 施工席**无权**改，未改即为正确处置。
- **结论：可接受**；**但判据式需 scoped**——设计件 §六 票 3 判据 3 原文 `grep -rn "legacy/README.md" README.md INSTALL.md docs/` **在该禁改面下结构上不可达**（必留 1 行）。建议后续把判据式订正为 `… README.md INSTALL.md docs/ --exclude=STRUCTURE.md`（等价：只跑 `README.md INSTALL.md`，本席实测 rc=1 零命中）。**责任在判据写法，不在施工结果。**

### D-2　判据 8 的 `grep -c "usage-data"` 读数＝2（判据原文期望 0）　→ **裁：可接受（判据式写法瑕疵）**

- 本席复现：`git diff c12f12e..7e139c0 -- README.md | grep -c "usage-data"` ⇒ **2**（与回流件读数同）。
- 成因定位（本席独立复核，非采信）：`:158` 是写域内**合法改动行**、行内含 `usage-data.js`；unified diff 的 `-`／`+` 一对把该串**各打印一次** ⇒ 计 2。**不是** `:168` 被动过。
- 三条独立自证（本席现跑）：① `git diff -U0 … -- README.md | grep '^@@'` 新范围＝`68`/`76`/`83`/`156,3`/`182`/`262`，**不含 168**；② `usage-data` 行位 HEAD 与工作树**同为 2 行**（`:158`、`:168`）；`:168` 两版 `diff` 输出空＝**逐字节相同**；③ `:158` 行内 `usage-data.js` 改前改后逐字节同（字符级 diff 仅 `data`→`.work/ledger` 一处）。
- **替代判据（本席已跑通，建议采用）**：
  1. `git diff -U0 c12f12e..7e139c0 -- README.md | grep '^@@'` 的行号集合**不含 168**（156,3 覆盖 156–158）；
  2. `diff <(git show HEAD:README.md | sed -n '168p') <(sed -n '168p' README.md | tr -d '\r')` **空输出**；
  3. `git show c12f12e:README.md | grep -c "usage-data"` ＝ `grep -c "usage-data" README.md` ＝ **2**（行位集合 {158,168} 不变）。
- **附核 `docs/README.md:1` 新标题**：现文 `# 旧读日志方案的可选兼容件（原 legacy/ 目录，已迁至 docs/）`——本席逐字读过：无错字、无缺字；不再以 `legacy/` 作**当前**路径引导（`legacy/` 仅出现于「原」括注内），与 `docs/STRUCTURE.md:12` 既有括注口径对齐；该件其余 13 行零改（`--numstat` `1/1`）。**判：措辞合理，通过。**

---

## 五 零行为／零运行面（只读现读）

| 项 | 读数 | 判 |
|---|---|---|
| 运行代码零改 | `git diff c12f12e..7e139c0 -- gateway \| wc -l` ＝ 0；`--stat -- plugins reporting monitor models tests` 空 | 过 |
| `bootstrap.py:69` 行为等价 | `config.json:4` 现读 `"out_dir": "@here/.work/ledger"` ⇒ `cfg.get("out_dir")` 为真，`or` 右侧回落值不被求值 | 过（零行为变更成立） |
| 测试册回归风险 | `grep -rn "@here/data" tests/ gateway/ plugins/` ⇒ 仅 `gateway/paths.py:7`＋两枚 `__pycache__/*.pyc`（二进制，非源面）；`grep -rn 'out_dir") or\|or "@here' tests/` ⇒ 零命中；`grep -rln bootstrap tests/*.py` 的 5 册均指 `gateway/plugin_bootstrap.py`（与根 `bootstrap.py` 无关）⇒ **无册钉该默认值** | 过（本席**未跑**测试册：运行代码零改、跑册会落 `__pycache__` 写盘违只读纪律，且非本票判据面） |
| 8080 `/health` | **200** | 过 |
| 8787 `/health` | **200**（另 `8787/` 亦 200） | 过 |
| 8080 `/ext.json` | **200**，size **6719 B** | 过（票 2 收尾断言「`/ext.json` 可用」仍成立） |
| 看门狗实例数 | `Get-CimInstance Win32_Process` CommandLine 匹配 `gateway[\\/]ledger_watchdog\.py` ⇒ **1 枚**（PID **92088**，`C:/ProgramData/anaconda3/python.exe …\gateway\ledger_watchdog.py`） | 过（票 2 无第二作业被引入） |
| 根 `logs/` | `ls -d logs` ⇒ `No such file or directory`（rc=2）**仍缺位** | 过（票 2 成果未被票 3 回退） |
| `.work/logs` | **26 件**在盘，最新 `ledger-watchdog.log`（2372246 B，mtime 18:19:25） | 过（26＝票 2 读数，未减） |
| 心跳 | `grep -c "heartbeat ok"` ＝ **5293**；末行 `[2026-12-31 18:19:25] heartbeat ok: probe 8080 up, guards=4, cycle=481`；节拍 10 分钟（17:29:49→17:39:15→17:49:19→17:59:21→18:09:23→18:19:25）⇒ 次笔约 18:29，本席读时 18:28:27 未到 | 过（非异常） |
| 根 `relaunch-now.flag` | 在盘（票 2 窗口期探针副产物，`.gitignore:22` 在册忽略件） | 注记：非本票产物、不入链 |

---

## 六 同步面

| 项 | 读数 |
|---|---|
| `git rev-parse HEAD` | `40cba97d423c0805b98fa8afbcc8d7a334a5994f` |
| `git rev-parse origin/main` | `40cba97d423c0805b98fa8afbcc8d7a334a5994f`（＝HEAD，本地 remote-tracking 一致） |
| `git rev-list --left-right --count origin/main...HEAD` | `0	0`（ahead/behind 零） |
| `git status -sb` | `## main...origin/main`（无 ahead/behind 段） |
| `git ls-remote origin main`（出网现跑） | `40cba97d423c0805b98fa8afbcc8d7a334a5994f	refs/heads/main` ⇒ **远端已同步**（本环境出网可达，非票 2 时的 reset 情形；远端实测与回流件 §八「push 成功 `c12f12e..7e139c0`」自洽） |
| `git status --porcelain` | 空（本件落盘后仅 `?? .collab/audits/QA-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-20261231.md`） |

---

## 七 禁词与登记核对（回流件 §逐项在位）

| 项 | 本席复核 | 判 |
|---|---|---|
| 禁词（回流件） | `grep -n "全绿\|零红\|全部通过" 回流件` ⇒ **恰 1 行**＝`:113` `## 五 验收判据 1–8 逐条读数（禁写「全绿／零红」）` ＝**禁令语境** | 过 |
| 禁词（提交信息） | `git log -1 --format='%s%n%b' 7e139c0 \| grep -n "全绿\|零红\|全部通过"` ⇒ rc=1 **零命中**（`40cba97` 同理） | 过 |
| **票面口径订正登记** | §七.1 在册：`INSTALL.md` 写域 **4 行→6 行**（增补 F-2 的 `:26,:123`），票面由 7 文件/21 行 → **7 文件/23 行**；本席核 `INSTALL.md --numstat` ＝ `6/6`、改前行号集 {26,36,60,84,103,123}＝订正后口径 | 过 |
| **允许留清单** | §六 3 行俱在：`gateway/paths.py:7`（本席现读该行仍含 `@here/data`，未改）、`docs/STRUCTURE.md:12`（§四 D-1）、`README.md:168`（未动自证在 §五判据 8） | 过 |
| **`README.md:168` 未动自证** | §五 判据 8 三条（hunk 不含 168／行数 2→2／`:158` 行内串不变）＋§六 清单行 | 过（本席按 §四 D-2 独立复跑，结果同） |
| **施工笔误自纠登记** | §七.6 在册（`INSTALL.md:84` 首次误写占位串、同席即时覆盖）；本席核：终态该行＝`3. 用真实接入地址发一轮对话，\`.work/ledger/requests-今天.jsonl\` 多一行，\`key\`（姓名）、\`fp\`（8 位码）、\`prompt\`、\`gen\` 正确。`；`grep -n "wrong\|\.replace" INSTALL.md` ⇒ **rc=1 零命中**；字符级 diff 该行仅一处 `data`→`.work/ledger` | 过（终态零残留） |
| **观察条** | §七.7 在册（`CHANGELOG.md`／`MANIFEST.md` 内 `data/` 属历史变更记录、`docs/STRUCTURE.md:14` 属已消亡说明、如需清理归后续票）；本席复核计数：`grep -cE 'data/' CHANGELOG.md` ＝ **8**、`MANIFEST.md` ＝ **5**，与回流件所引行数吻合；`docs/STRUCTURE.md:14` 确含「`data/` 已于票 3 消亡」说明文字 | 过 |
| 另三项登记 | §七.2（`docs/README.md` 标题自拟措辞）、§七.3（日志域取 `.work/logs`）、§七.4（`bootstrap.py:69` 零行为变更） | 过 |
| 投递前对账 | §九 在册：未引 claim 登记表、如实登记缺槽行例外（内部工程回流件、不外发）——**义务面已履行** | 过 |

---

## 八 观察条（非本票必改，交主理人裁处）

**O-1（新增发现·建议立尾票或书面扩域）**：`config-examples/` 两件示例配置仍是旧口径 `out_dir`——
- `config-examples/windows-5090-single-gpu.json:4` ＝ `"out_dir": "@here/data",`
- `config-examples/ubuntu-pro5000-4090-dual-gpu.json:4` ＝ `"out_dir": "@here/data",`
- 证据链：`git grep -nE 'data/|@here/data|@pkg/data|~/data' -- config-examples/` ⇒ 上述 2 行；`git log --oneline -- config-examples` ⇒ 最后触该面为 `921fb37`（2026-11-21 改名票）＋`6564b50`，**本票之前从未更新**。
- 定性：与 F-3（`bootstrap.py:69` 缺省 `@here/data`）、F-4（文档 19 处）**同族**的「旧口径残存」，且属**用户指引面**（用户拷样例即得 `out_dir=@here/data`，而 `data/` 已于票 3 消亡）；设计件 §1.1 F-4 的 19 处计数**未纳入**该面（F-4 pattern 未扫 `config-examples/`）⇒ 属**设计件计数漏项**。
- **不判施工缺陷**：`config-examples/` 本票写域之外（§六 票 3 写域闭集 7 文件写死），施工席未触为**正确**（`git diff c12f12e..7e139c0 -- config-examples` 空）。若主理人判须同票收口，最小动作＝**书面扩域 2 行**（每件 `:4` 一行 `@here/data`→`@here/.work/ledger`），非返工；否则建议立尾票随「旧口径绝迹」一并收口。（本席另核 `auth_key_files` 面：`config.json.example:18` 已为 `.keys/auth-keys.json`，`MANIFEST.md:691` 的 `data/auth-keys.json` 仅历史说明，无活引用——不另立条。）

**O-2（票档完整性）**：本票**无独立票件落 `.collab/tickets/`**——`grep -rln "TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1" .collab/` ⇒ 仅命中设计件 ＋ 回流件；票面口径订正（`INSTALL.md` 4→6 行）只存于派单对话与回流件 §七.1，落件面无对应票档。建议主理人补一件票档（或把派单文书入链），以便日终对账可溯；**不影响本票结论**。

**O-3（既有前提注记·非本票引入）**：两自启样例的 `append:`／`StandardOutPath` 指向 `/opt/token-ledger-proxy/.work/logs/…`，而 `.work/logs` 现读由运行态（看门狗 `os.makedirs(LOG_DIR)`）创建 ⇒ 目标机**首次**由 systemd/launchd 直起该服务时，若目录尚未建，`append:` 可能起不来。该前提在改前（`data/systemd.log`）**同样存在**（`data/` 亦须先存在），本票未加重也未消除；建议该样例旁注一句「先确保 `.work/logs/` 存在」或入 INSTALL，归后续票。

---

## 九 结论与处置

1. **终判：`ROOT-CONVERGE-T3-QA: PASS`（必改 0 条）**。12 项核查逐条经本席现读／现跑复核通过：
   - **写域闭集无越界**：`7e139c0` 8 路径＝写域 7 文件（23 增 23 删，逐件 8/6/3/2/2/1/1）＋回流件 1；`40cba97` 仅回流件追记槽（hunk `@@ -219,2 +219,3 @@`）；`gateway`／`plugins`／`tests`／`reporting`／`monitor`／`models`／`config.json`／`config.json.example`／`docs/STRUCTURE.md`／`docs/watch-guard-contract.md`／`config-examples` **全零改**；`gateway/paths.py:7` 未改；`README.md:168` 未在 hunk 内且逐字节同。
   - **判据 1–5 全中本席读数**：判据 1 零命中 rc=1（改前 19 行，本席复算吻合）／判据 2 零命中 rc=1／判据 3 写域内零命中＋禁改面 1 行（D-1）／判据 4 两件零命中且日志域与票 2 同源／判据 5 `--check` EXIT=0 且不写盘。
   - **判据 6/7 形状闭合**：numstat 逐件对账＋两处 `--stat` 空；7 件 CR 行数与 HEAD 逐件相等（无整文件重写）；字符合算逐件可对账（+80／+28／+24／+14 字符(＝+31 字节)／+12／+12／+8）；语法 `compile()` rc=0；word-diff 23 hunk 全为路径／字面替换，`README:262` 仅一处 +8 字符。
   - **判据 8 复现 2 并裁可接受（D-2）**，替代判据已跑通。
   - **零行为零运行面**：运行代码零改、`config.json` 未动、`--check` 只读；`/health` 8080=200、8787=200、`/ext.json`=200（6719 B）；看门狗恰 1 枚（PID 92088）；根 `logs/` 仍缺位、`.work/logs` 26 件（票 2 成果零回退）；心跳 5293、节拍 10 分钟正常。
   - **同步面**：HEAD＝origin/main＝`40cba97`，ahead/behind `0 0`，`ls-remote` 实测远端同 hash（出网可达，闭环）。
   - **禁词合规**（回流件恰 1 行属禁令句、提交信息零命中）、**八项登记全在位**（票面口径订正／允许留清单／`:168` 未动自证／笔误自纠／观察条／标题措辞／日志域／零行为）。
2. **口径偏差裁定 2 条**：D-1（判据 3 禁改面残留）与 D-2（判据 8 `grep -c` 假红）**均裁「可接受（口径偏差）」**——责任在判据式写法，施工结果无责；两条替代判据已写入 §四，建议主理人随即订正设计件判据面（`docs/STRUCTURE.md` 禁改与否一并定）。
3. **后续建议 3 条**（非本票必改）：O-1 ＝ `config-examples/` 2 行旧口径（设计件 F-4 计数漏项；最小扩域 2 行或立尾票）——**本席特此升级提示**：该面是用户拷样例的入口，与票 3 立票主旨「旧口径绝迹」直接相关，建议主理人不要随票带走太久；O-2 ＝ 票档缺位（建议补件入链）；O-3 ＝ `.work/logs` 目录前提旁注（归后续票）。
4. 本席本轮**只读**（唯一写入＝本件）；未 `git add`／`commit`／`push`；未重启／杀进程；未跑 `safeload_probe.py`／`bootstrap.py --init`；未跑测试册（理由见 §五）。

---

## 十 证据哈希链（本席现算，供事后对账）

- 被验提交：`40cba97d423c0805b98fa8afbcc8d7a334a5994f`（HEAD）／`7e139c0b133f9f12971e9fb7a50cbaaf3883723d`（承变更）／`c12f12e045711b76b349f4560b0ad6760cc151f6`（基线）
- 7 写域件 HEAD blob sha（`git ls-tree HEAD`）：
  `README.md a713f55a7d9bb8f4616402055a7102ea3ebc3919` · `INSTALL.md bda4a6a1ec1f3cfcd3d06c940d14d67380a2b80a` · `docs/product-requirements.md 5c651ad9cf9c3676ba68a2664781f42dcdb80e8b` · `docs/README.md 8d290d734f57751af91ce8d66349439742de4770` · `service-examples/token-ledger.service d50881783fdf051c113659cf2cffff0edee8c5f1` · `service-examples/com.token.ledger.plist 4c55dd08f8691037a33d617e8ed5894aade4461c` · `bootstrap.py e84584e18b8d22aad3211428ee438e7dd3855d39`
- 工作树 sha256（本席 `sha256sum`，含 CRLF 原貌）：
  `README.md f5b5f276…83fb` · `INSTALL.md 7ff738aa…b276` · `docs/product-requirements.md 4b1451b5…c8c7f` · `docs/README.md 67ccf57b…1637` · `service-examples/token-ledger.service f39c322f…e836` · `service-examples/com.token.ledger.plist 35514741…7902` · `bootstrap.py 678fc00e…d07`
- 线索件 sha256：`.collab/returns/engineer/RTN-…-v1.md 5f26c05e20916df46671aa08513153d5046163b22f922306cae21b57aed3324e`；设计件 `ROOT-CONVERGE-20261231.md c7d16317c3c5281df451e93d2f3c0fb948593cb7417fbfab1ca7a301dd40a2bb`

---

投递前对账：本件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，未引用外部契约主张；全部行号、字节数、字符差、hash、行计数均为本席本轮现读／现跑复算（`python` ＝ 3.13.14）。按义务面如实登记缺槽行例外——内部验收结论件，不外发。

---

# 附记·O-1 扩域复验（2026-12-31T18:39:33+0800 · 本席现读现跑）

> 触发：主理人裁定本席观察 **O-1 同票收口·书面扩域**（票 3 写域 7 文件/23 行 → **9 文件/25 行**），`rootconverge-t3-eng` 已本地提交 **`6eaea75adb69ff533c5bf19aec0c3f50e186bc38`**。本附记**只追加、不改前文读数**；首行签判 `ROOT-CONVERGE-T3-QA: PASS` **维持不变**（复验未出必改项）。

## 附-1 扩域提交闭集（`git show` 现读）

`git show --name-status 6eaea75` ⇒ **3 路径**：`M .collab/returns/engineer/RTN-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-v1.md`、`M config-examples/ubuntu-pro5000-4090-dual-gpu.json`、`M config-examples/windows-5090-single-gpu.json`。
`--numstat` ⇒ `50/1`（回流件）＋`1/1`（ubuntu 件）＋`1/1`（windows 件）；`--shortstat` ⇒ `3 files changed, 52 insertions(+), 3 deletions(-)`。
回流件侧 hunk 仅两处：`@@ -7 +7 @@`（:7「回流四型」行同步改注「初版 7 文件/23 行 ⇒ 现 9 文件/25 行，见 §十」）＋`@@ -227,0 +228,49 @@`（§十 扩域登记 ＋ §十一 追记槽，纯追加）⇒ 承变更正文零回改。

## 附-2 两件 config-examples 逐 hunk（本席现读 + 字符级拟算）

- `git diff 40cba97..6eaea75 -- config-examples/` ⇒ **2 个 hunk，各 `@@ -4 +4 @@`**，内容同一形制：`-  "out_dir": "@here/data",` → `+  "out_dir": "@here/.work/ledger",`（word-diff 显示仅 `[-"@here/data",-]{+"@here/.work/ledger",+}` 一段）。
- 缩进（2 空格）／双引号／尾逗号／行尾 CRLF **原样**：`git diff … -- config-examples/ | cat -A` 两对行尾均 `$` 无异常、`^M` 面无差异；两件 `工作树 CR 行数＝总行数＝17` 且与 HEAD 相等（`17/17` **两件皆然**）⇒ **非整文件重写**。
- 字符级（本席 python `difflib`，CRLF→LF 归一）：windows `735 → 743`（**+8**）、ubuntu `734 → 742`（**+8**）；非 equal 段**仅 line 4 一处** ⇒ 无夹带字符、无邻行波及。
- JSON 合法性：`json.load` 两件 **rc=0**（本席现跑），`out_dir` 现读均＝`@here/.work/ledger`，键数各 **15**（键面无增删，仅值变）；两件其余键（`listen`／`upstream`／`lock_port` 等）零改（numstat `1/1` 佐证）。
- 与同源面一致：`config.json:4` 现读＝`"out_dir": "@here/.work/ledger"`（本席现读，未改），票 3 已改的 `bootstrap.py:69` 缺省回落同值 ⇒ 代码缺省／运行配置／示例配置三面同源。

## 附-3 判据复跑（扩域后射程）

| 检查 | 本席现跑读数 | 判 |
|---|---|---|
| 扩展判据 `grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/ config-examples/`（**五路径**，含扩域面） | **零命中，rc=1** | 过 |
| `grep -rn "@here/data" config-examples/` | **零命中，rc=1** | 过 |
| `grep -rn "@here/data" config-examples/ README.md INSTALL.md docs/product-requirements.md service-examples/ bootstrap.py` | **零命中，rc=1** | 过 |
| `git diff 40cba97..6eaea75 --stat -- gateway plugins tests reporting monitor models config.json config.json.example docs/ service-examples/ README.md INSTALL.md bootstrap.py` | **空**（`--name-only` 计数 **0**）⇒ 原 7 文件 23 行**零回改**、运行代码／配置零改 | 过 |
| `git diff 40cba97..6eaea75 --name-only` | 恰 3 行（两 config-examples ＋ 回流件），无外溢 | 过 |

## 附-4 回流件登记核对

- **§十「主理人裁定·O-1 扩域登记（同票收口·书面扩域，非返工）」在位**（本席现读 `:231`–`:276`）：10.1 依据（引本席 O-1 原句＋设计件 F-4 计数漏项＋裁定「7 文件/23 行 → 9 文件/25 行」）／10.2 逐行对照（`#24`／`#25` 两行前后值）／10.3 校验读数表／10.4 提交与推送面（3 路径＋message）。
- 口径一致：`:7`（§回流四型行）已同步为「初版 7 文件/23 行 …… 现为 9 文件/25 行，见 §十」，与 §十、与本席读数的 `9 文件/25 行` 一致，无自相矛盾。
- 禁词：回流件仍**恰 1 行** `:113`（禁令句）；`6eaea75` message `grep -n "全绿\|零红\|全部通过"` ⇒ **rc=1 零命中**。
- **§十一 追记槽现态＝占位**（`:275`「commit hash：（追记提交回填）」、`:276`「push 结果：（追记提交回填）」）⇒ 未回填（自指限制：hash 只能在其后取得）；并入下条 O-5。

## 附-5 同步面与 push 未达（**O-5·非必改**）

| 项 | 本席现读 |
|---|---|
| `git rev-parse HEAD` | `6eaea75adb69ff533c5bf19aec0c3f50e186bc38` |
| `git rev-parse origin/main` | `40cba97d423c0805b98fa8afbcc8d7a334a5994f`（**未随新提交推进**） |
| `git status -sb` | `## main...origin/main [ahead 1]` |
| `git status --porcelain` | 仅本审计件 `?? .collab/audits/QA-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-20261231.md` 一条（施工席**未**把审计件并入提交，符合「待复验附记后另派单件补链」） |
| `git ls-remote origin main`（本席现跑，timeout 20s） | **无输出／不可达**；`curl -s -o /dev/null -w %{http_code} https://github.com` ＝ **`000`** |
| 对照读数 | 本席**首轮验收时点 18:28:27** 同命令 `ls-remote` 曾成功返回 `40cba97…refs/heads/main` ⇒ 属**网络由通转断的间歇故障**，非凭证／非提交面问题 |

- **O-5：交付待网恢复（非必改，非施工质量）**。理由：①两次 push 失败均为传输层错误（首败 rc=128 连不上、重试 rc=128 `Recv failure: Connection was reset`），施工席按令**停手未循环重试**（符合纪律）；②本席现跑双证（`ls-remote` 无响应＋`curl` http_code `000`）与主理人读数一致，故障在外部网络／传输层，**不在提交内容**；③本席首轮可达、现不可达，进一步支持「间歇性传输故障」定性。
- **待办（交主理人，网恢复后一次性收口 3 件）**：① `git push origin main`（当前 ahead 1）；② 本审计件补链（现态 `??`）；③ 回流件 §十一 追记槽回填（须一笔追记提交登记 6eaea75 与 push 结果）。**本席不得写「已推／已同步」。**

## 附-6 复验判定

1. **扩域通过**：`6eaea75` 3 路径＝扩域 2 文件（各 1 行值替换、CRLF／缩进／标点原样、JSON 合法 rc=0、字符级 +8 无夹带）＋回流件 §十／§十一；原 7 文件 23 行**零回改**（越界 `--stat` 空、`--name-only` 0 行）；扩展判据五路径**零命中 rc=1**；回流件 §十 口径与 §七 行、与本席读数三方一致。
2. **必改 0 条**；首行签判维持 **`ROOT-CONVERGE-T3-QA: PASS`**。（本席首轮 PASS 结论与其附记 O-1 的处置至此**闭环**：O-1 由「观察·建议尾票或扩域」转为「已扩域收口」——见附-6 第 1 条；O-2／O-3 仍为观察，未变。）
3. **观察条累计 4 条**：O-1（已由本扩域收口，闭）· O-2（票档缺位）· O-3（`.work/logs` 目录前提旁注）· **O-5（push 未达·交付待网恢复）**。
4. 判据式订正建议**新增 1 项**（并入首轮 D-1 的订正清单，交主理人）：判据 1 的射程建议由四路径扩为**五路径**（增 `config-examples/`），使「旧口径绝迹」判据与票面现写域（9 文件）同射程——否则扩域后的新增面**不在任何判据的机检射程内**（本席本轮系手工扩展路径后复跑）。**属判据面订正，非施工缺陷。**
5. 本席本轮仍**只读**：唯一写入＝本件（追加附记＋文首计数行）；未 `git add`/`commit`/`push`；未重启／杀进程；未跑 POST／`safeload_probe.py`／`bootstrap.py --init`。

**证据链（附记增补）**：`6eaea75adb69ff533c5bf19aec0c3f50e186bc38`（扩域提交）· 父 `40cba97…`；`origin/main` 仍 `40cba97…`；两件 config-examples 扩后 HEAD blob（`git ls-tree HEAD config-examples/` 现读）：`windows-5090-single-gpu.json 086ad54659a608bd0879b7fbad2b145ac15d4ad4`、`ubuntu-pro5000-4090-dual-gpu.json 089030cee884a4f1dadf39c9b1e562d44f4c0c49`。

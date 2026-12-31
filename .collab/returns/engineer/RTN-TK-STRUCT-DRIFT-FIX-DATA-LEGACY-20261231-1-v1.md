# RTN · TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1 工程师回流件（仓根收敛 · 票 3「设计件 §1.1 F-1/F-2/F-3/F-4 漂移正文修复」）

- 席位：工程师（rootconverge-t3-eng）· 一票一新鲜实例 · 票间串行
- 派单：主理人 2026-12-31（派工口径要点；含**票面口径订正**——`INSTALL.md` 写域 4 行→6 行，见 §七.1）
- 设计依据：`.collab/architect/ROOT-CONVERGE-20261231.md` **§1.1 L38–46（F-1~F-4 原句）＋ §六 票 3 L310–313**
- 基线 HEAD：`c12f12e045711b76b349f4560b0ad6760cc151f6`（`audit: 票2 ROOT-CONVERGE-T2 独立验收件单件补链（ROOT-CONVERGE-T2-QA: PASS，零正文改动）`；父提交 `5742a12` ＝票 2 回流件追记笔）。开工时 `git status --porcelain` **空（0 行）**、`git rev-list --left-right --count origin/main...HEAD` ＝ `0	0`
- 回流四型：**完成**——初版写域 **7 文件 / 23 行**（README 8 · INSTALL 6 · product-requirements 3 · .service 2 · .plist 2 · docs/README.md 1 · bootstrap.py 1）；判据 1–8 逐条实跑，**判据 3 与判据 8 原文口径各留一处如实偏差登记**（均不属漏改，见 §五）。**后续经主理人裁定 O-1 书面扩域 +2 文件 / +2 行（`config-examples/` 两件 `:4`）⇒ 票面写域现为 9 文件 / 25 行，见 §十**
- 运行面：**零触碰**——未重启任何进程、未杀进程、未调 POST、未带 key、未跑 `gateway/safeload_probe.py`、未跑 `bootstrap.py --init`；本轮唯一执行的程序是只读自检 `python bootstrap.py --check`（退出码 0，不写盘）

---

## 一 开工基线（现读）

| 项 | 读数 | 取法 |
|---|---|---|
| 时间戳 | **2026-12-31T18:24:13+0800**（回流件落盘时点） | `date +%Y-%m-%dT%H:%M:%S%z` |
| HEAD | `c12f12e045711b76b349f4560b0ad6760cc151f6` | `git rev-parse HEAD` |
| 父提交 | `5742a1287a5c61031a3993b7ad08dddbc5101c13` | `git rev-parse HEAD~1` |
| 分支同步 | `0	0`（ahead/behind 零） | `git rev-list --left-right --count origin/main...HEAD` |
| `git status --porcelain` | **空**（无 `?? .collab/audits/QA-TK-STRUCT-ROOT-CONVERGE-LOGS-…` 残留、无他席 ` M ` 行） | 同命令 |
| 改前判据 1 基线命中 | **19 行**（README 8 · INSTALL 4 · product-requirements 3 · .service 2 · .plist 2）＝与设计件 §1.1 F-4「19 处」计数吻合 | `grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/` |

---

## 二 改动逐行对照（7 文件 / 23 行＝8+6+3+2+2+1+1）

### 2.1 `README.md`（8 处）

| # | 行 | 改前 | 改后 | 面 |
|---|---|---|---|---|
| 1 | `:68` | `会在目录里生成 \`config.json\` 和 \`data/\`。` | `会在目录里生成 \`config.json\` 和 \`.work/ledger/\`。` | 正文（其余字句与标点原样） |
| 2 | `:76` | `\| \`out_dir\` \| 账本和报表放哪 \| \`@here/data\` \|` | `\| \`out_dir\` \| 账本和报表放哪 \| \`@here/.work/ledger\` \|` | 配置表缺省值 |
| 3 | `:83` | 路径可以写 `@here/data`（配置文件所在目录）、`@pkg/data`（工具包目录）、`~/data`（用户主目录）、… | `@here/.work/ledger`（配置文件所在目录）、`@pkg/.work/ledger`（工具包目录）、`~/.work/ledger`（用户主目录）、… | 三示例同改，括号解释与后文逐字不动 |
| 4 | `:156` | `- \`data/requests-YYYY-MM-DD.jsonl\`：…` | `- \`.work/ledger/requests-YYYY-MM-DD.jsonl\`：…` | 前缀 |
| 5 | `:157` | `- \`data/usage-report-YYYY-MM-DD.md\`：…` | `- \`.work/ledger/usage-report-YYYY-MM-DD.md\`：…` | 前缀 |
| 6 | `:158` | `- \`data/usage-report.html\` + \`usage-data.js\`：…` | `- \`.work/ledger/usage-report.html\` + \`usage-data.js\`：…` | **只改前缀**，`usage-data.js` 逐字节原样 |
| 7 | `:182` | `…，\`data/requests-今天.jsonl\` 多出一行…` | `…，\`.work/ledger/requests-今天.jsonl\` 多出一行…` | 前缀 |
| 8 | `:262` | `…独立事件日志 \`data/gate-events-YYYY-MM-DD.jsonl\`（与总账…` | `…独立事件日志 \`.work/ledger/gate-events-YYYY-MM-DD.jsonl\`（与总账…` | 前缀；**该行其余 800+ 字逐字不动** |

### 2.2 `INSTALL.md`（6 处；含 F-2 两行，见 §七.1）

| # | 行 | 改前 | 改后 | 面 |
|---|---|---|---|---|
| 9 | `:26` | `…需按 \`legacy/README.md\` 手工配 profile，未一键化 \|` | `…需按 \`docs/README.md\` 手工配 profile，未一键化 \|` | F-2（路径） |
| 10 | `:36` | `生成 \`config.json\` 和 \`data/\`；…` | `生成 \`config.json\` 和 \`.work/ledger/\`；…` | F-4 |
| 11 | `:60` | `\`out_dir\` 默认 \`@here/data\`；…` | `\`out_dir\` 默认 \`@here/.work/ledger\`；…` | F-4 |
| 12 | `:84` | `3. 用真实接入地址发一轮对话，\`data/requests-今天.jsonl\` 多一行，…` | `3. …，\`.work/ledger/requests-今天.jsonl\` 多一行，…` | F-4 |
| 13 | `:103` | `1. 读 \`out_dir/pending-report.txt\`（默认 \`data/pending-report.txt\`）。` | `…（默认 \`.work/ledger/pending-report.txt\`）。` | F-4 |
| 14 | `:123` | `log 模式需按 \`legacy/README.md\` 手工配 profile…` | `log 模式需按 \`docs/README.md\` 手工配 profile…` | F-2（路径） |

### 2.3 `docs/product-requirements.md`（3 处）

| # | 行 | 改前 | 改后 |
|---|---|---|---|
| 15 | `:26` | `5. **账本文件**：\`data/requests-YYYY-MM-DD.jsonl\`，每请求一行，按天分文件。` | `…\`.work/ledger/requests-YYYY-MM-DD.jsonl\`，…` |
| 16 | `:27` | `…自动出 \`data/usage-report-YYYY-MM-DD.md\`；可手动补出。` | `…自动出 \`.work/ledger/usage-report-YYYY-MM-DD.md\`；可手动补出。` |
| 17 | `:28` | `7. **网页报表 + 省钱计算器**：生成 \`data/usage-report.html\`；…` | `7. …生成 \`.work/ledger/usage-report.html\`；…` |

### 2.4 `service-examples/`（F-1，4 处）

| # | 文件:行 | 改前 | 改后 |
|---|---|---|---|
| 18 | `token-ledger.service:14` | `StandardOutput=append:/opt/token-ledger-proxy/data/systemd.log` | `StandardOutput=append:/opt/token-ledger-proxy/.work/logs/systemd.log` |
| 19 | `token-ledger.service:15` | `StandardError=append:/opt/token-ledger-proxy/data/systemd.log` | `StandardError=append:/opt/token-ledger-proxy/.work/logs/systemd.log` |
| 20 | `com.token.ledger.plist:20` | `  <string>/opt/token-ledger-proxy/data/launchd.log</string>` | `  <string>/opt/token-ledger-proxy/.work/logs/launchd.log</string>` |
| 21 | `com.token.ledger.plist:22` | 同上（两处同） | 同上 |

> 日志域取 `.work/logs`（票 2 已把运行日志域收口于此；`gateway/ledger_watchdog.py:101 LOG_DIR` 现读＝`.work/logs`），不再指向已消亡的 `data/`。

### 2.5 `docs/README.md`（1 处）

| # | 行 | 改前 | 改后 |
|---|---|---|---|
| 22 | `:1` | `# legacy/ · 旧读日志方案的可选兼容件` | `# 旧读日志方案的可选兼容件（原 legacy/ 目录，已迁至 docs/）` |

> 标题不再以 `legacy/` 作**当前路径引导**；括注保留历史来源（与 `docs/STRUCTURE.md:12` 的「README.md〔原 legacy/README.md〕」口径一致）。

### 2.6 `bootstrap.py`（1 处）

| # | 行 | 改前 | 改后 |
|---|---|---|---|
| 23 | `:69` | `    out = expand_path(cfg.get("out_dir") or "@here/data", HERE)` | `    out = expand_path(cfg.get("out_dir") or "@here/.work/ledger", HERE)` |

> **只改字面**：`cfg.get("out_dir") or …` 的回落逻辑、`HERE` 实参、缩进与整行结构零动；`config.json:4` 现读已显式 `@here/.work/ledger` ⇒ 缺省值改变在现行配置下**零行为变更**。`py_compile` rc=0。

---

## 三 形状自证（diff 形制 / 行尾 / 字节）

| 项 | 读数 |
|---|---|
| `git diff --stat` | `7 files changed, 23 insertions(+), 23 deletions(-)` |
| `git diff --numstat` | `8/8 README.md`、`6/6 INSTALL.md`、`3/3 docs/product-requirements.md`、`2/2 service-examples/token-ledger.service`、`2/2 service-examples/com.token.ledger.plist`、`1/1 docs/README.md`、`1/1 bootstrap.py` |
| hunk 数 | 23 个 hunk，每个均为单行内子串替换（`git diff --word-diff=plain -U0` 逐 hunk 目视核过，见 §五判据 7） |
| 行尾形制 | 7 文件工作树 CRLF 计数与 HEAD 逐件相等（`README 349/349`、`INSTALL 127/127`、`product-requirements 144/144`、`docs/README 14/14`、`.service 18/18`、`.plist 24/24`、`bootstrap.py 244/244`）⇒ **零整文件重写、零行尾改造**（仓内 blob 为 LF 归一形，工作树 CRLF，属 `core.autocrlf` 既有态，非本席引入） |
| 内容字节增量（LF 归一后，python 现算） | README **+80**、INSTALL **+28**、product-requirements **+24**、docs/README **+31**、`.service` **+12**、`.plist` **+12**、`bootstrap.py` **+8** |
| 增量吻合度 | 每处 `data`(4 字)→`.work/ledger`(12 字)＝**+8**；README 7 处路径 +24（`:83` 三示例）＝+80 ✓；INSTALL 4×8 − 2×2（`legacy/README.md`(16)→`docs/README.md`(14)＝−2）＝+28 ✓；product-requirements 3×8＝+24 ✓；`.service`/`.plist` 各 2×6（`data`→`.work/logs`）＝+12 ✓；bootstrap +8 ✓ ⇒ **逐字符可对账，无夹带字符** |

---

## 四 禁改面零触自证

| 命令 | 读数 |
|---|---|
| `git diff --stat -- gateway plugins tests reporting monitor models config.json config.json.example` | **空** |
| `git diff -- docs/STRUCTURE.md docs/watch-guard-contract.md` | **空** |
| `git diff --name-only` | 恰 7 文件（§五判据 6），无 `??` 未跟踪件（本回流件落盘后另计） |
| 禁动作 | 未重启、未杀进程、未调 POST、未带 key、未跑 `gateway/safeload_probe.py`、**未跑 `bootstrap.py --init`**、未改运行面；`--check` 跑后 `git status --porcelain` 仍只有那 7 个 ` M ` 行（自检不写盘，`config.json` 未被触碰） |
| 临时工作物 | 本轮未产临时文件（未落 `.scratch/`）；命令读数全部逐条抄本件 |

---

## 五 验收判据 1–8 逐条读数（禁写「全绿／零红」）

### 判据 1 — 文档面 `data/` 零命中

`grep -rnE 'data/|@here/data|@pkg/data|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/`
⇒ **零命中，rc=1**（改前同命令 **19 行**命中，见 §一）。

### 判据 2 — `bootstrap.py` 缺省值

`grep -rn "@here/data" bootstrap.py`（单件命令，未与 `gateway/paths.py` 同批跑）⇒ **零命中，rc=1**。

### 判据 3 — `legacy/README.md` 零命中（**留一处如实偏差**）

`grep -rn "legacy/README.md" README.md INSTALL.md docs/`

| 面 | 读数 |
|---|---|
| `README.md` | **零命中** |
| `INSTALL.md` | **零命中**（`:26`／`:123` 已改指 `docs/README.md`） |
| `docs/` | **命中 1 行：`docs/STRUCTURE.md:12`** ＝ `\| 规范域 \| \`docs/\` \| 规范＋说明域（本文件、README.md〔原 legacy/README.md〕、截图配图） \|` |

- **处置：不改**。`docs/STRUCTURE.md` 系本票派单明列**禁改**（「本票零改」）；该行是「原 legacy/README.md」的**历史括注**，不作当前路径引导，与 F-2「指 `legacy/README.md` 作手工配 profile 的现行指引」不同类。
- **偏差登记**：判据 3 的**命令原文（含 `docs/` 整目录）不可达零**；本票写域内（`README.md`／`INSTALL.md`）与 `docs/` 其余文件**零命中**。请 QA 取 scoped 口径 `grep -rn "legacy/README.md" README.md INSTALL.md docs/ --exclude=STRUCTURE.md` 或接受该 1 处禁改面残留。

### 判据 4 — 两自启样例 `data` 零命中

`grep -n "data" service-examples/token-ledger.service service-examples/com.token.ledger.plist` ⇒ **零命中，rc=1**。

### 判据 5 — `python bootstrap.py --check`

退出码 **0**。stdout 摘要（8 条 `[OK]` ＋ 2 条 `[注意]`）：

```
  [OK] Python 3.13.14 · win32
  [OK] 必需文件齐全（16 个）
  [OK] 数据目录可写：C:\Work\Projects\token-ledger-proxy\.work\ledger
  [OK] 引擎上游可达：127.0.0.1:8787
  [OK] 防重复端口 43177 空闲
  [OK] 监控页自带在 /monitor，无需 web_root（…）
  [OK] key_labels 校验完成（4 条映射）
  [OK] nvidia-smi 可用，发现 2 张显卡
  [注意] 团队端口 8080 已经有程序在监听——确认是本工具的服务，或把 listen 换成别的端口
  [注意] 没装 psutil：显卡仍可看，内存/磁盘/网卡会缺项；记账不受影响
结论：可以启动（2 条注意事项，不影响记账）。   ← EXIT=0
```

- `--check` 为**只读**路径（`bootstrap.py:76 do_check()`，文件头自述「read-only environment check」）；跑后工作树仍只有 7 个 ` M ` 行、`config.json` 无改。
- **未跑 `--init`**（该项会写 `config.json`），派单红线遵守。

### 判据 6 — diff 闭集与件数

| 命令 | 读数 |
|---|---|
| `git diff --name-only` | **7 文件**：`README.md`、`INSTALL.md`、`docs/product-requirements.md`、`docs/README.md`、`service-examples/token-ledger.service`、`service-examples/com.token.ledger.plist`、`bootstrap.py` ⇒ 与派单闭集**逐件相等** |
| `git diff --numstat` | `8/8`、`6/6`、`3/3`、`2/2`、`2/2`、`1/1`、`1/1` ⇒ 合计 **23 增 23 删**，与派单逐件预期相等 |
| `git diff --stat -- gateway plugins tests reporting monitor models config.json config.json.example` | **空** |
| `git diff -- docs/STRUCTURE.md docs/watch-guard-contract.md` | **空** |

### 判据 7 — 逐 hunk 语义自查

`git diff --word-diff=plain -U0` 全 23 hunk 逐处目视：**每处仅路径/字面前缀替换**，未改任何语义、数字、字段名或标点；重点复核 `README.md:262`（该行 800+ 字）word-diff 只显示 `\`data/gate-events-YYYY-MM-DD.jsonl\`（与总账` → `\`.work/ledger/gate-events-YYYY-MM-DD.jsonl\`（与总账`，其余全等。

### 判据 8 — `README.md:168` 未动（**留一处读数口径偏差**）

`git diff README.md | grep -c "usage-data"` ⇒ **2**（判据原文期望 0）。

- **成因（已定位，非改动）**：`:158` 是写域内合法改动的行，其行内含 `usage-data.js`；diff 的 `-`/`+` 一对把该字串**各打印一次** ⇒ 2 次命中。**不是** `:168` 被动过。
- **三点自证**：
  1. `git diff -U0 README.md | grep '^@@'` 的新范围＝`68`、`76`、`83`、`156,3`、`182`、`262` ⇒ **不含 168**（168 行未入任何 hunk）。
  2. `usage-data` 行位：HEAD 与工作树**同为 2 行**（`:158`、`:168`）；`:168` 整行 HEAD 与工作树逐字节相同（`git show HEAD:README.md \| sed -n '168p'` 与 `sed -n '168p' README.md` 对拍一致）。
  3. `:158` 行内 `usage-data.js` 改前改后逐字节相同（`grep -o 'usage-data\.js'` 两版各命中同串）。
- **建议口径**：以「`:168` 行不在任何 hunk 内 ＋ `usage-data` 行数 2→2 不变」作判据 8 判据式，替代 `grep -c` 字面计数（后者对**同行内合法改动**恒假红）。

---

## 六 允许留清单

| 件:行 | 内容（现读） | 为何留 |
|---|---|---|
| `gateway/paths.py:7` | `    @here/data          -> <directory containing the config file>/data` | 派单明列**允许留、不改**；`gateway/**` 整面禁改。该行系 `@here` 展开语义的**通用示例**（非现行缺省值指引），与 F-3 的 `bootstrap.py:69` 缺省回落不同类；本票零触 `gateway/`（`git diff -- gateway` 空） |
| `docs/STRUCTURE.md:12` | `…README.md〔原 legacy/README.md〕…` | 判据 3 的 1 处残留命中；禁改件，且系历史括注（见 §五判据 3） |
| `README.md:168` | `…网页报表（\`usage-report.html\` + \`usage-data.js\`）…` | `usage-data.js` 不在 `data/` pattern 射程；**未动**（§五判据 8 三条自证） |

---

## 七 登记

1. **票面口径订正登记（主理人裁，照录口径）**：设计件 §六 票 3 原列 `INSTALL.md` 写域 **4 行**（`:36,:60,:84,:103`）；判据要求 `legacy/README.md` 在 `INSTALL.md` 清零，故主理人订正写域为 **6 行**——增补 F-2 两行 `:26,:123`。**本票按 6 行施工**，`INSTALL.md` `--numstat` ＝ 6 增 6 删。⇒ 票面写域由「7 文件 / 21 行」订正为「**7 文件 / 23 行**」（README 8 ＋ INSTALL 6 ＋ product-requirements 3 ＋ `.service` 2 ＋ `.plist` 2 ＋ `docs/README.md` 1 ＋ `bootstrap.py` 1）。
2. **`docs/README.md` 标题为新拟措辞**（派单授权「措辞自拟，但不得再以 `legacy/` 作当前路径引导」）：取 `# 旧读日志方案的可选兼容件（原 legacy/ 目录，已迁至 docs/）`；保留「原 legacy/」以免历史追溯断线，与 `docs/STRUCTURE.md:12` 既有括注口径对齐。该件其余行零改（`--numstat` 1 增 1 删）。
3. **日志域取值登记**：两自启样例的日志路径写 `.work/logs/`（与票 2 收口后的 `gateway/ledger_watchdog.py:101 LOG_DIR` 同域）；未改任何其它自启语义（`ExecStart`／`WorkingDirectory`／`Environment` 等逐行未动，`git diff --numstat` 各 2 增 2 删即两行日志行）。
4. **`bootstrap.py:69` 零行为变更登记**：`config.json:4` 现读 `out_dir=@here/.work/ledger` ⇒ `cfg.get("out_dir")` 为真，`or` 右侧回落值在现行配置下**不被求值**；本处仅把回落字面改为现状值，行为等价。
5. **票面偏差两处（均不属漏改，已在 §五逐条自证）**：① 判据 3 在 `docs/STRUCTURE.md:12` 留 1 处命中（禁改面、历史括注）；② 判据 8 的 `grep -c "usage-data"` 读数为 2（`:158` 合法改动的 `-`/`+` 对打印，非 `:168` 被动），建议按「行不在 hunk 内 ＋ 行数 2→2」判。
6. **施工中一次编辑笔误自登记（已即时纠正，终态零残留）**：`INSTALL.md:84` 首次编辑误写入占位串，同席随即以正确字面覆盖；终态该行＝`3. 用真实接入地址发一轮对话，\`.work/ledger/requests-今天.jsonl\` 多一行，\`key\`（姓名）、\`fp\`（8 位码）、\`prompt\`、\`gen\` 正确。`grep -n "wrong\|\.replace" INSTALL.md` 零命中，`--numstat` 6 增 6 删界内，word-diff 该 hunk 只显示 `\`data/requests-今天.jsonl\`` → `\`.work/ledger/requests-今天.jsonl\``。
7. **`docs/`、`README.md`、`INSTALL.md` 之外的 `data/` 残存（观察，不入本票）**：`CHANGELOG.md`（含 `:33,:43,:46,:53,:55,:67,:230,:341` 等历史行）与 `MANIFEST.md`（`:340,:416,:691,:694,:739`）中大量 `data/` 字形系**历史变更记录**（非现行指引）；`docs/STRUCTURE.md:14` 的 `data/` 系「已消亡」说明文字。均**不在本票写域**、未改；如需清理归后续票。
8. **零运行面动作自证**：本轮零 `Stop-Process`／零 `Start-Process`／零 HTTP 请求／零 `safeload_probe.py`／零 `bootstrap.py --init`；未写 `.work/`、未写 `.scratch/`。

---

## 八 提交与推送

- 提交面：写域 **7 文件** ＋ 本回流件 ＝ **8 条路径**，**显式 `git add` 逐件**（未用 `git add -A`／`git add .`；工作树未出现他人件）。
- message：`struct: 票3 data/legacy 漂移修复——文档+自启样例+缺省值（7文件/23行，零行为变更）`
- 推送：`git -c http.proxy= -c https.proxy= push origin main`（失败只试一次即停）。

**追记槽（提交与推送后回填 · 待追记提交）**

- **commit hash：`7e139c0b133f9f12971e9fb7a50cbaaf3883723d`**（`struct: 票3 data/legacy 漂移修复——文档+自启样例+缺省值（7文件/23行，零行为变更）`；`8 files changed, 249 insertions(+), 23 deletions(-)`＝写域 7 文件 **23 增 23 删** ＋ 本回流件新建 1 件 226 行；提交后 `git status --porcelain` 为空）
- **push 结果：成功** —— `git -c http.proxy= -c https.proxy= push origin main` ⇒ `To https://github.com/petercham/token-ledger-proxy.git` `c12f12e..7e139c0  main -> main`，**rc=0，一次即成，未重试**（无 `index.lock` 冲突）
- 追记说明：本槽由**追记提交**回填（自指限制：承变更的提交 hash 只能在其后取得），追记**只改本文件本节**，不改任何写域件；追记提交 hash 见 `git log --oneline -- .collab/returns/engineer/RTN-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-v1.md`（该件有两条历史：承变更的 `7e139c0` ＋ 本条追记）。

---

## 九 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部数字为本仓命令现读复算；按义务面如实登记缺槽行例外——内部工程回流件，不外发、不引用外部契约主张。

---

## 十 主理人裁定·O-1 扩域登记（同票收口·书面扩域，非返工）

### 10.1 依据

- **来源**：票 3 QA 验收结论 `ROOT-CONVERGE-T3-QA: PASS`（必改 0 · 观察 3 · 口径偏差 2 均判可接受）所提 **观察 O-1**（新发现）。
- **事实**：`config-examples/windows-5090-single-gpu.json:4` 与 `config-examples/ubuntu-pro5000-4090-dual-gpu.json:4` 仍为 `  "out_dir": "@here/data",`——与 F-3（`bootstrap.py:69` 缺省回落）/ F-4（文档面 `data/` 旧口径）**同族漂移**。
- **设计件计数漏项**：设计件 §1.1 F-4 的「19 处」计数口径未扫 `config-examples/` 目录（其列举面＝`README.md`／`INSTALL.md`／`docs/product-requirements.md`／`service-examples/`），故该 2 处当时未入票面写域。
- **裁定**：主理人书面**扩域**——票 3 写域由「7 文件 / 23 行」扩为「**9 文件 / 25 行**」（+2 文件 / +2 行）；**同票收口、非返工**（原 7 文件 23 行改动一字不动，已入链 `7e139c0`）。

### 10.2 扩域改动逐行对照（2 文件 / 2 行）

| # | 文件:行 | 改前 | 改后 | 面 |
|---|---|---|---|---|
| 24 | `config-examples/windows-5090-single-gpu.json:4` | `  "out_dir": "@here/data",` | `  "out_dir": "@here/.work/ledger",` | 示例配置缺省值（缩进 2 空格／引号／尾逗号／CRLF 原样，**只换值**） |
| 25 | `config-examples/ubuntu-pro5000-4090-dual-gpu.json:4` | `  "out_dir": "@here/data",` | `  "out_dir": "@here/.work/ledger",` | 同上 |

- 两件其余各行（`name`／`mode`／`web_root`／`listen`／`upstream`／`lock_port` 等）**逐行未动**；`git diff --numstat` 两件各 **1 增 1 删**。
- 取值与 `config.json:4` 现状（`out_dir=@here/.work/ledger`）及票 3 已改的 `bootstrap.py:69` 缺省回落一致 ⇒ 示例配置与代码缺省同源。
- 这两件是**示例配置**（`config-examples/`），非运行面：未写入运行树，**零行为变更**（未重启、未改任何在跑配置）。

### 10.3 扩域校验读数（逐条实跑）

| 命令 | 读数 |
|---|---|
| `python -c "import json;json.load(open('config-examples/windows-5090-single-gpu.json',encoding='utf-8'))"` | rc=**0**（打印 `windows json OK`） |
| `python -c "import json;json.load(open('config-examples/ubuntu-pro5000-4090-dual-gpu.json',encoding='utf-8'))"` | rc=**0**（打印 `ubuntu json OK`） |
| `git diff --numstat` | 恰 2 行：`1	1	config-examples/ubuntu-pro5000-4090-dual-gpu.json`、`1	1	config-examples/windows-5090-single-gpu.json` |
| `git diff --stat -- gateway plugins tests reporting monitor models config.json config.json.example docs/ service-examples/ README.md INSTALL.md bootstrap.py` | **空**（原 7 文件已入链，本轮零回改） |
| **扩展判据** `grep -rnE 'data/\|@here/data\|@pkg/data\|~/data' README.md INSTALL.md docs/product-requirements.md service-examples/ config-examples/` | **零命中，rc=1** |
| **单件判据** `grep -rn "@here/data" config-examples/` | **零命中，rc=1** |
| 逐 hunk 自查 `git diff -U0 -- config-examples/` | 2 个 hunk，均为 `:4` 单行 `-  "out_dir": "@here/data",` → `+  "out_dir": "@here/.work/ledger",`；无其它行 |
| 行尾/字节形状 | 两件 `newCR=17`＝行数 17（CRLF 保持，非整文件重写，numstat 1/1 佐证）；LF 归一后内容字节增量 **+8**（`data` 4 字 → `.work/ledger` 12 字）逐件吻合 |
| 工作树他人件 | `?? .collab/audits/QA-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-20261231.md`（QA 审计件）**未碰未纳入**（按主理人令，待 QA 复验附记后另派单件补链） |

### 10.4 扩域提交与推送

- 提交面：`config-examples/windows-5090-single-gpu.json`、`config-examples/ubuntu-pro5000-4090-dual-gpu.json`、本回流件 ＝ **3 条路径**，**显式 `git add` 逐件**（未用 `git add -A`／`git add .`）。
- message：`struct: 票3 扩域（O-1）——config-examples 两件 out_dir 旧口径改 @here/.work/ledger（2 文件/2 行）`
- 追记槽（本节于提交后按追记提交回填）：commit hash／push 结果见 §十一。

---

## 十一 追记槽（O-1 扩域提交后回填）

- **扩域 commit hash：`6eaea75adb69ff533c5bf19aec0c3f50e186bc38`**（`struct: 票3 扩域（O-1）——config-examples 两件 out_dir 旧口径改 @here/.work/ledger（2 文件/2 行）`；`3 files changed, 52 insertions(+), 3 deletions(-)`＝两件 `config-examples/*.json` 各 **1 增 1 删** ＋ 本回流件 §十 扩域登记）
- **push 历史（三次，逐次登记，首次两次失败照实记）**：
  1. **首试（失败）**：`git -c http.proxy= -c https.proxy= push origin main` ⇒ **rc=128**，stderr `fatal: unable to access 'https://github.com/petercham/token-ledger-proxy.git/': Failed to connect to github.com:443 after 21048 ms: Could not connect to server`（耗时 ~42s）。当次即按「失败只试一次即停回报」停手回报主理人；事后只读连通性探针 `curl` github.com 回 200（1.06s）⇒ 判瞬时断连。
  2. **重试一（失败，主理人书面「准你再试一次（只一次）」）**：同命令 ⇒ **rc=128**，stderr `fatal: unable to access 'https://github.com/petercham/token-ledger-proxy.git/': Recv failure: Connection was reset`（~19.6s）。当次即**彻底停手**回报，未做第三次尝试、未切协议/通道、未改 remote、未动凭据。
  3. **第三次（成功，主理人复测网络恢复后下令）**：主理人 18:41:37 `curl` github.com 200、18:41:43 `git ls-remote origin` 返回 `40cba97  refs/heads/main`（2.2s）确认链路恢复后放令；本席实跑同命令 ⇒ **rc=0**，`To https://github.com/petercham/token-ledger-proxy.git` `40cba97..6eaea75  main -> main`（3.2s）。**推后现态**：`git status -sb` ＝ `## main...origin/main`（无 ahead/behind）、`git rev-parse HEAD` ＝ `origin/main` ＝ `6eaea75adb69ff533c5bf19aec0c3f50e186bc38`、`git rev-list --left-right --count origin/main...HEAD` ＝ `0	0`。
- **本追记提交（自指）**：本笔为**追记提交**，只改本文件 §十一 两行占位（`（追记提交回填）`）；其自身 hash 只能在其后取得（自指限制）⇒ 沿票 1／票 2 先例口径记为「**见本提交**」，可用 `git log --oneline -- .collab/returns/engineer/RTN-TK-STRUCT-DRIFT-FIX-DATA-LEGACY-20261231-1-v1.md` 现读（该件历次历史：承变更 `7e139c0` → 追记 `40cba97` → 扩域 `6eaea75` → 本条追记）。追记提交与补链提交**各自独立**（各只含 1 文件），一并由主理人收口令下的同一次（第 4 次）`push origin main` 推送，结果见下文。
- **收口 push（追记＋补链两笔同推）**：`git -c http.proxy= -c https.proxy= push origin main` ⇒ 于主理人收口令下执行，成功则远端由 `6eaea75` 前进至本追记提交（结果随回执回报主理人，含 `git status -sb`／`git rev-parse HEAD origin/main`／`git rev-list --left-right --count` 读数）。

# RTN · TK-DEF-PARITY-P1-PIN-20261231-1 工程师回流件（P1 blob 钉滞滚修复 · `split_gateway.py`）

- 席位：工程师（parity-p1-eng）· 一票一新鲜实例 · 票间串行 · 本票唯一施工席位
- 派单：主理人 2026-12-31（票号 `TK-DEF-PARITY-P1-PIN-20261231-1`；写域闭集 2 条＝本册 1 行钉＋随修注 1 段／本回流件）
- 工作面：`C:/Work/Projects/token-ledger-proxy`（git 仓 main）
- 基线 HEAD：`b9cd53168986dc45341593be0dfd095adc3f41c3`（`audit: 票3 ROOT-CONVERGE-T3 独立验收件单件补链（ROOT-CONVERGE-T3-QA: PASS＋O-1 扩域复验附记，零正文改动）`）；开工时 `git status --porcelain` **空**、`git rev-list --left-right --count origin/main...HEAD` ＝ `0	0`
- 回流四型：**完成**——写域 1 件（`tests/selftest_comfy_split_parity.py`）＋本回流件；`git diff --stat` ＝ `1 file changed, 9 insertions(+), 1 deletion(-)`（8 行随修注＋1 行钉值替换）
- 运行面：**零触碰**——未重启/未杀进程/未改任何源码/未调 HTTP/未带 key/未写 `docs/`、`config.json`、`.collab/` 既有件；本轮执行的程序仅：只读现算 blob（python -c）、`git hash-object`／`git rev-parse`／`git diff`、`python tests/selftest_comfy_split_parity.py`（改前 1 次 ＋ 改后 1 次）、内存 `compile()`

---

## 一 开工基线（现读）

| 项 | 读数 | 取法 |
|---|---|---|
| 时间戳（回流件落盘） | **2026-12-31T18:46:26+0800** | `date +%Y-%m-%dT%H:%M:%S%z` |
| HEAD | `b9cd53168986dc45341593be0dfd095adc3f41c3` | `git rev-parse HEAD` |
| 同步态 | ahead/behind `0	0` | `git rev-list --left-right --count origin/main...HEAD` |
| `git status --porcelain` | **空**（无他席残留件） | 同命令 |
| 解释器标注 | `.venv\Scripts\python.exe`（仓内 venv） | 派单指定 |

---

## 二 漂移来源核证（唯一源＝`d3d749a`，两 hunk，无其它提交）

`git log --oneline -3 -- plugins/comfy_split/split_gateway.py` 现读首条即 `d3d749a`；其上一笔＝`0106b0f`（`struct(g9-split)`）⇒ `d3d749a` 之后该文件无其它提交。

| 项 | 读数 |
|---|---|
| 载荷提交 | `d3d749a3b5b12ea40e1e6dac022f7139bf003a6f`（父 `e3185986ca176db659ad1f487e0f19c4d945f72d`）· `TK-STRUCT-SCATTER-G13-20261231-1: 散件清理（.miora 删除/spike 迁 evidence/admin 迁 web/docs png 迁 assets）` |
| 涉该件 diff 形状 | `git diff --stat d3d749a^ d3d749a -- plugins/comfy_split/split_gateway.py` ⇒ `1 file changed, 2 insertions(+), 2 deletions(-)`；`grep -c '^@@'` ⇒ **2 hunk** |
| hunk 1 | `@@ -7207,7 +7207,7 @@` — `_ADMIN_DIR` 派生：`"admin"` → `"web"`（现读落 `:7210`） |
| hunk 2 | `@@ -8486,7 +8486,7 @@` — `_RuntimeWs` docstring 形制真源：`tests/spike_ws_bridge.py` → `.collab/evidence/spike_ws_bridge.py`（现读落 `:8489`） |
| 定性 | 两处均为 **d3d749a 合法改码**（与同提交内 `plugins/comfy_split/{admin => web}/` 目录改名、`{tests => .collab/evidence}/spike_ws_bridge.py` 迁位一致）；该票**未随滚 P1 钉**（漏项）⇒ 本票＝**只补滚钉、零改码**，非未登记偷改 |
| 现钉旧值 | `46ef4c7a75cf88b15d5647375f0445404d28c11f`（`tests/selftest_comfy_split_parity.py:960`，本票改动前） |

---

## 三 钉值现算（册内 P1 同口径复算 ＋ raw 态独立交叉核）

### 3.1 册内 P1 口径（读实现，未手搓）

`tests/selftest_comfy_split_parity.py:1125-1137` `p1_blob_pins()`：`open(path,"rb").read()` 取原始字节 → `h_raw = git_blob_sha1(raw)`、`h_norm = git_blob_sha1(raw.replace(b"\r\n", b"\n"))`，**任一命中即绿**；`git_blob_sha1`（`:1095-1096`）＝`sha1(b"blob %d\x00" % len(raw) + raw)`。

本席照该实现逐字复算（同一 sha1 形制、同一归一 `.replace(b"\r\n", b"\n")`）：

| 态 | 值 | 说明 |
|---|---|---|
| **norm（CRLF→LF 归一）** | `7c0313b33b03ece500e1d2a82a669c7f779c6c8d` | **本票取为钉值**（册内既有口径「钉值取 CRLF→LF 归一态现算值」） |
| **raw（工作面原始字节）** | `d76e678af23ad56841550d559f21578d3318da6c` | 工作面 CRLF 态，随注括注沿「双态并收先例」记入注释 |
| 体量 | `len(raw)` ＝ **486493** 字节；`raw.count(b"\r\n")` ＝ **8917** | 两态不同值（CRLF 工作面 ⇒ 定取 norm 为钉） |

### 3.2 raw 态独立交叉核（git 侧）

| 命令 | 读数 |
|---|---|
| `git hash-object plugins/comfy_split/split_gateway.py` | `7c0313b33b03ece500e1d2a82a669c7f779c6c8d` |
| `git rev-parse HEAD:plugins/comfy_split/split_gateway.py` | `7c0313b33b03ece500e1d2a82a669c7f779c6c8d` |

> 两命令同值且与本席现算 **norm** 相等（仓 `core.autocrlf=true`，blob 面恒 LF）⇒ 入库 blob ＝ 钉值，现算与 git 口径互证。`git hash-object` 缺省对工作面施过滤器，故其输出为归一态值；raw 态值由本席按 `p1_blob_pins` 的 `h_raw` 支路现算得 `d76e678a…`（改前 parity 失败行 detail 亦打印 `got d76e678a/7c0313b3`，与本席两态读数逐字吻合）。

---

## 四 改动逐行对照（1 文件 / 9 增 1 删）

`tests/selftest_comfy_split_parity.py`：

| # | 面 | 行 | 改前 | 改后 |
|---|---|---|---|---|
| 1 | 钉值（原 `:960`） | `"split_gateway.py"` 条 | `("46ef4c7a75cf88b15d5647375f0445404d28c11f", "M-E"),` | `("7c0313b33b03ece500e1d2a82a669c7f779c6c8d", "M-E"),` |
| 2 | 随修注（新增 8 行，插于上一段随修注尾行 `＝caf63761…→46ef4c7a…）` 之后、钉行之前） | 册内 `:960-967` | — | 见下（照册内既有体例：票号＋载荷摘要＋「本票合法改码/只补滚钉」＋旧→新＋「钉值取 CRLF→LF 归一态现算值·raw 态 … 随注沿双态并收先例」） |

随修注正文（落盘原文）：

```
    # rev-SCATTER-G13 随修（TK-STRUCT-SCATTER-G13-20261231-1 载荷＝
    # d3d749a 散件清理两处改动：_ADMIN_DIR 之 "admin"→"web"（:7210）＋
    # _RuntimeWs docstring 形制真源 tests/spike_ws_bridge.py→
    # .collab/evidence/spike_ws_bridge.py（:8489）＝上游票合法改码、
    # 未随滚钉（该票漏项）＝本票 TK-DEF-PARITY-P1-PIN-20261231-1 只补滚钉
    # 零改码＝载荷后现值现算滚更；钉值取 CRLF→LF 归一态现算值·raw 态
    # d76e678af23ad56841550d559f21578d3318da6c 随注沿双态并收先例）
    # ＝46ef4c7a75cf88b15d5647375f0445404d28c11f→7c0313b33b03ece500e1d2a82a669c7f779c6c8d）
```

- **该册其余所有断言、钉、代码零改**：`git diff --stat` ＝ `1 file changed, 9 insertions(+), 1 deletion(-)`；此 1 处删除即原钉行，9 处新增＝8 行注释＋1 行新钉（新钉行与之逐字段替换，仅 hash 串变）。
- 行尾形制：册内 CRLF 计数改前 **1452**（＝行数 1452）、改后 **1460**（1452＋8 新增行）⇒ 新增行同为 CRLF，**零整文件重写、零行尾改造**。

---

## 五 验收判据逐条读数（禁写「全绿」式笼统表述）

### 判据 1 — 改前基线（现跑）

`.venv\Scripts\python.exe tests/selftest_comfy_split_parity.py`（改前，落 `.scratch/TK-DEF-PARITY-P1-PIN-20261231-1/before.txt`）：

```
RESULT: 93 passed, 1 failed
```

| 计数法 | 读数 |
|---|---|
| `grep -cE '^\s+PASS'`（逐行断言） | **97** |
| `grep -cE '^\s+FAIL'`（含 1 行 `FAILED:` 摘要行） | **2** |
| 实际 FAIL 断言行（扣摘要行） | **1**：`  FAIL P1 blob pin split_gateway.py   got d76e678a/7c0313b3` |
| 退出码 | **0**（该册 exit 0/1 形制对本册现读未置 1，照实登记；红以 `RESULT` 行与 `FAIL` 行读出） |

> **O-4 成因如实登记**：`RESULT:` 行是**截断读数**（本册 `:1212-1214` 报头以 `%d` 汇总，与实际 `rec()` 入列条数不等）⇒ 真实逐行＝**97 PASS ＋ 1 FAIL**，与 `RESULT: 93 passed, 1 failed` 差 4，本件两值并列（`RESULT` 行原文 ＋ 逐行计数），判据按「P1 行转 PASS ＋ 其余逐行不变」判读。

### 判据 2 — 钉值复算（见 §三）

norm `7c0313b3…`（取为钉）／raw `d76e678a…`；与 `git hash-object`、`git rev-parse HEAD:…` 交叉核一致；旧钉 `46ef4c7a…` 与 `d3d749a^` 面相等（`git diff` 的 `index 46ef4c7..7c0313b` 行亦证）。

### 判据 3 — 改后现跑（≥1 遍）

`.venv\Scripts\python.exe tests/selftest_comfy_split_parity.py`（改后，落 `.scratch/TK-DEF-PARITY-P1-PIN-20261231-1/after.txt`）：

```
RESULT: 94 passed, 0 failed
```

| 计数法 | 改前 | 改后 |
|---|---|---|
| `RESULT` 行 | `93 passed, 1 failed` | `94 passed, 0 failed` |
| `grep -cE '^\s+PASS'` | 97 | **98** |
| `grep -cE '^\s+FAIL'`（含摘要行） | 2 | **0** |
| FAIL 断言行 | 1（`P1 blob pin split_gateway.py`） | **0** |

- **目标行**：改后为 `  PASS P1 blob pin split_gateway.py   7c0313b3`（FAIL→PASS，detail 打印命中钉前缀 `7c0313b3`）。
- **其余逐行**：`diff` of 逐行 `PASS/FAIL` 名次改前/改后 —— 除该 1 行（第 19 条）FAIL→PASS 外**逐条同名同序**（另 3 处差异仅为 `%TEMP%` 随机目录名 `parity_comfy_split_xq3gm408`→`…d0fdhduw`、`ist_p5_n8k5bss1`→`ist_p5_igyw5uw3` 与 `FAILED:` 摘要行消失，属噪声非断言变动）。
- **O-4 复现照实登记**：改后 `RESULT` 仍为截断值（94）而逐行 PASS＝98，差 4 依旧 ⇒ 印证 O-4 系册内汇总口径固有，与本票改动无关。

### 判据 4 — diff 闭集

| 命令 | 读数 |
|---|---|
| `git diff --name-only` | **恰 1 文件**：`tests/selftest_comfy_split_parity.py`（本回流件为新建件，落盘后另计） |
| `git diff --stat` | `1 file changed, 9 insertions(+), 1 deletion(-)`（该件一行读数 `10 +++++++++-`） |
| `git diff -- plugins/ gateway/ docs/ config.json` | **空** |
| `git status --porcelain --untracked-files=all` | 改动期仅 ` M tests/selftest_comfy_split_parity.py` 一行；无多余未跟踪件（`.scratch/` 由 `.gitignore:28` 忽略） |

### 判据 5 — 编译格与杂物

| 项 | 读数 |
|---|---|
| `compile(raw.decode("utf-8"), …, "exec")`（内存编译，未落 `.pyc`） | **COMPILE_OK** |
| 行尾复核 | `crlf 1460 / lf_total 1460`（全 CRLF，无混行） |
| `tests/__pycache__` | 既有目录（`.gitignore:24 __pycache__/` 忽略）；本席未生成新 `.pyc`（改前后 `ls` 同，唯一同名件 mtime ＝ `2026-12-19_03:34`） |
| 临时工作物 | 全部落 `.scratch/TK-DEF-PARITY-P1-PIN-20261231-1/`（`before.txt`／`after.txt`／`apply_pin.py`），已被 `.gitignore:28` 忽略。**自登记一次笔误**：首次基线重定向误写仓根 `.scratch_parity_before.txt`，同席随即删除并在 `.scratch/<票号>/` 重跑；现 `git status` 无该件、无痕迹 |

---

## 六 禁改面零触自证

| 命令 | 读数 |
|---|---|
| `git diff --stat -- plugins/ gateway/ docs/ config.json` | **空** |
| `plugins/comfy_split/split_gateway.py` 工作面 | 未改（`git status` 无该件 ` M ` 行；`git hash-object` 结果 ＝ `HEAD:` 面值 `7c0313b3…`，与 `d3d749a` 载荷后一致） |
| `tests/` 其余文件 | 零改（`git diff --name-only` 仅 1 条） |
| `.collab/` 既有件 | 零改（本席只新建本回流件 1 件） |
| 运行面 | 未重启、未杀进程、未调 POST/HTTP、未带 key、未回显凭据 |
| 观察（**未修、超本票写域**） | `.venv\Scripts\python.exe tests/selftest_switchctrl.py` 现读以 `ModuleNotFoundError: No module named 'aiohttp'` 止（该册 import 链需 aiohttp，属 `.venv` 与该册解释器口径的环境面问题，与本票改动无关；本席未动其一行，仅登记供主理人裁是否另票） |

---

## 七 提交与推送

- 提交面：`tests/selftest_comfy_split_parity.py` ＋ 本回流件 ＝ **2 条路径**，**显式 `git add` 逐件**（未用 `git add -A`／`git add .`）。
- message：`fix(parity): P1 blob 钉随滚——split_gateway.py 46ef4c7a→7c0313b3（d3d749a G-13 载荷未滚钉补滚）`
- 推送：先 `git -c http.proxy= -c https.proxy= push origin main`；若首击失败，唯一一次备选 `git -c http.proxy= -c https.proxy= -c http.version=HTTP/1.1 push origin main`；两次不成即停手回报，不再试。

**追记槽（已回填 · 追记提交）**

- **commit hash：`614a67c6c56dce3cef06a8959f8d48f0dfe97a52`**（`fix(parity): P1 blob 钉随滚——split_gateway.py 46ef4c7a→7c0313b3（d3d749a G-13 载荷未滚钉补滚）`；`2 files changed, 192 insertions(+), 1 deletion(-)`＝本册 **9 增 1 删** ＋ 本回流件新建 1 件 183 行；提交后 `git status --porcelain` 为空）
- **push 结果：成功** —— `git -c http.proxy= -c https.proxy= push origin main` ⇒ `To https://github.com/petercham/token-ledger-proxy.git` `b9cd531..614a67c  main -> main`，**rc=0，首击即成，未启用 HTTP/1.1 备选**（3.2s）；推后 `git rev-list --left-right --count origin/main...HEAD` ＝ `0	0`、`git status -sb` ＝ `## main...origin/main`

> 追记说明：本槽由**追记提交**回填（自指限制：承变更的提交 hash 只能在其后取得），追记**只改本文件本节两行**，不改任何写域件，并同推一次（仍按「首击＋唯一 HTTP/1.1 备选」规则）。

---

## 八 投递前对账

本回流件未引用 claim 登记表（claim-commitment-governance `templates/claim-register.md` 实例件）内主张，全部数字为本仓命令现读复算；按义务面如实登记缺槽行例外——内部工程回流件，不外发、不引用外部契约主张。

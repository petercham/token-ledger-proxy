# VERIFY · TK-MAINT-AUTH-DUALPATH-20261225-1 直通腿施工独立验收

- 验收席：auth-dualpath-verify（独立验收席·只验收不改代码）
- 验收日：2026-12-25
- 工作区：`C:\Work\Projects\token-ledger-proxy`，ANCHOR HEAD `2d16c88fbacad0e011467cf73c963548414003ee`（实读与主理人给定一致）
- 解释器（本验收全程唯一）：`C:/Work/ComfyUI-cu130/python/python.exe` Python 3.13.11（`aiohttp 3.13.3` 可用）；仓根 `.venv` 为空目录，不可用；系统 `python`（3.13.14）仅作零明文辅助核，未用于册实跑。
- 验收方式：全部结论以本席现读代码＋实跑册为准，施工席回执仅作对照，不采信。

## 结论

**带条件通过（非代码缺陷条件）**：本票施工面全部判据独立复现通过，唯一红格 `keydist ③-7` 经 stash 基线对照定谳为预存红（与干净 HEAD 逐字一致）；施工席回执中 `selftest_termdom_rename.py` 崩溃注记在本验收口径解释器下**不复现**（干净 HEAD 与工作树均为 233/0）——属回执口径误记（系系统 `python` 无 aiohttp 所致），非施工缺陷。两项条件均为登记/注记面，无代码必补。

## 逐项验收

### 1. 租约与禁区 —— 通过

- `git status --short`：已修改仅 `config.json.example`、`gateway/keyauth.py`、`tests/selftest_proxy.py`；新增仅 `tests/selftest_auth_dualpath.py`（其余 `??` 均为历史未跟踪件，与本票无关）。
- `git diff --stat`：`config.json.example +3`、`gateway/keyauth.py +131/−2`（实测 131 行增量）、`tests/selftest_proxy.py +44/−23`（实测 67 行改动含上下文），与施工席自报一致。
- 禁区 `git diff -- gateway/collector_proxy.py gateway/plugins config.json data/`：**0 行**。
- 目内四件齐备。

### 2. 代码独立复核（现读 `git diff -- gateway/keyauth.py` 全文）—— 通过

- `load_direct_keys`：`except (OSError, ValueError)` 具名；顶层 `isinstance(doc, dict)` 判非 dict → `None`；`raw == "_usage"` 载体行排除；`isinstance(raw, str)` ＋ `raw.strip()` 判空；label 同样 `isinstance`＋`strip()` 判空；重复键后写覆盖（`face[raw] = label.strip()` 顺序赋值，无拒分支）；不扩 `load_keybook`。
- `direct_key_ring`：`cfg.get("direct_key_files")` 非 list → `files = ()`（不复用 `tuple(... or ())` 字符拆分形）；缓存键 `(files_tuple, mtimes_tuple)`，mtime＋size 守卫；`alive` 旗标：全缺位/不可读 → `None`，册在但无可用行 → 空 dict → 直通腿恒拒；状态变化才打印，零 key 材质。
- `_direct_key_hit`：AST 独立核——`for` 体内恰 1 处 `hmac.compare_digest`（line 366），`for` 体内 `Return` 数 0、`Break` 数 0；命中 `hit = hit or m` 全比不短路；`if not ring: return False` 在循环外。
- `auth_ok_decide`：原 `if not ring: return False` 早退已删；改为 `if ring and fp in ring: return True` 后直通腿 `try: return _direct_key_hit(raw, cfg) except Exception: return False`，直通异常只判直通拒；仍以 `raw_key(headers)` 同一视图取 raw；直通命中仍只发 `sha256(raw)[:8]`（`fp_of`/`key_identity` 未动）。
- 禁动函数零 diff：`git diff -U0` 对 `raw_key`/`key_identity`/`load_keybook`/`key_ring`/`auth_ok` 的 `def` 行零触碰；diff 仅含：文件头 docstring 追加段、`import hmac`、三新函数、`auth_ok_decide` 改写。
- `config.json.example`：新增段仅路径形制 `"data/direct-keys.json"`，无真实 key 值。

### 3. 新册实跑 —— 通过（11/11，exit 0）

`python tests/selftest_auth_dualpath.py`（ComfyUI 解释器）实跑：

| 格 | 结果 |
|---|---|
| .1 Bearer＋x-api-key＋Basic 经 `_basic_key_view` 实调（现读 line 177） | PASS |
| .2 双腿未命中 → decision False | PASS |
| .3 指纹命中回归（direct_key_files 缺位） | PASS |
| .4 两腿俱在俱未命中 → False | PASS |
| .5 储位缺位 fail-closed 六子面（缺键/不可读/顶层非 dict/非 list 型/JSON 语法损坏/无可用行）＋指纹腿不受扰 | PASS |
| .6 热读轮换：新键命中、旧键 401、零重启 | PASS |
| .7 恒时静态钉：utf-8 编码邻接＋for 体内调用＋零 break＋for 体内零 return | PASS |
| .8 零明文回显：夹具全串 `not in` 子进程 stdout/stderr＋`git check-ignore` 命中 | PASS |
| .9 指纹环缺位（缺失＋空）＋直通命中 → 放行 | PASS |
| .10 直通册缺位＋指纹命中 → 放行（两腿互放） | PASS |
| .11 活体子进程无 key POST `/v1/chat/completions` 与 `/comfy/*` → 401 字节精确 | PASS |

### 4. 既有册实跑＋基线对照 —— 通过（红格/崩溃均定谳）

- `tests/selftest_keybook_tool.py`：**19 passed, 0 failed**，exit 0。
- `tests/selftest_proxy.py`（工作树）：**99/100**，exit 1，唯一红 `keydist ③-7`（`MANIFEST.md: False`）。
- 基线对照（`git stash push -u` → 干净 HEAD `2d16c88` 实跑 → `git stash pop`，对照期间零写入）：
  - `selftest_proxy.py` 基线：**100/101**，唯一红同为 `keydist ③-7`，`per-file` 字典逐字一致（`MANIFEST.md: False`，其余五面 True）→ **预存红定谳，与本票施工无关**。
  - `selftest_termdom_rename.py` 基线：**233 passed, 0 failed**，exit 0；工作树同解释器复跑：**233 passed, 0 failed**，exit 0 → 施工席所称「干净 HEAD 同样在 `import split_gateway` 处 `ModuleNotFoundError: No module named 'aiohttp'` 崩溃」**在本验收标准解释器下不复现**，系施工席用了无 aiohttp 的解释器口径误记；工作树与基线一致，本票零回归。
- `git stash pop` 后 `git diff --stat` 与施工前一致（3 文件，175 增 / 26 删），工作树恢复确认。

### 5. 滚更合法性 —— 通过

现读 `tests/selftest_proxy.py` diff：

- ④-3：`cd_pair` 拆为 `cd_keyauth`（==1）／`cd_proxy`（==0）逐面针，`decide_membership` 由 `return fp in ring` 改钉 `if ring and fp in ring:`，均带票号具名注释，属语义改钉非弱化。
- ③-4 AST 零差锁：整条退役，源码注释具名登记退役理由（直通腿合法改写 `auth_ok_decide`、新锚点尚不存在）与新语义替代（新册 11 格＋拆分针）；`ip_delta_keyauth` 针同注释退役，`collector_proxy` 侧 `ip_delta` 仍钉；未静默删。
- `digest`／`P0-fix` 读 cp.py 的针：diff 无该段改动。

### 6. 零明文 —— 通过

- `grep -rn 'sk-' gateway/keyauth.py tests/selftest_auth_dualpath.py tests/selftest_proxy.py config.json.example`：`keyauth.py`、新册、`config.json.example` 零命中；`selftest_proxy.py` 命中全部为既有 `sk-*-marker` 测试夹具（line 39–1297），非本次增量。
- `git diff` 增量行 `sk-` 计数：**0**（含新册）；施工件无明文值。

## 必补清单

**代码必补：0 枚。**

## 非阻塞登记项（条件面）

1. 施工回执 `.scratch/TK-MAINT-AUTH-DUALPATH-20261225-1/RTN-...md` 中 `selftest_termdom_rename.py` 崩溃注记口径错误（实际以标准解释器两面全绿），建议回执席更正注记（解释器面），不阻塞入链。
2. `keydist ③-7`（MANIFEST.md 编码守卫）预存红，基线对照已定谳；入链时按预存红登记，不计入本票回归。

## 验收边界

未改任何代码/票/设计；未发生产 HTTP（活体子进程钉由新册自带随册执行）；未用任何真实 key 值；未启停 8080/宿主；零提交。

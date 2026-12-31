# 回流件 TK-SERVE-PPEST-20261229-1：Basalt serve 超窗拒绝路径上报口径纠正（施工）

- 票 ID：TK-SERVE-PPEST-20261229-1（修订 1）
- 席位 ID：serve-pp-eng（工程师席 · 执行权席位）
- 实例 ID：serve-pp-eng（一票一新鲜实例 · 本刻唯一在席）
- 回流态：**完成**（A6 为重启窗挂账项，按票 §四「分档声明（O-14）」不阻断施工完成判定）
- 施工基线：`basalt-fork` 分支 `upgrade/v0.10.0`，`HEAD = a22ab8d04c51b1a57f366bfb6d63fc7ed9e10a70`（**未 commit、未 push、未建分支**）；`token-ledger-proxy` `HEAD = 9f56299`（本仓零可执行件改动，只增本回流件）
- 规格源（现读）：票 `.collab/tickets/TK-SERVE-PPEST-20261229-1.md`（262 行 / 44,519 B / sha256 `8505cecfaeb83fac586424d7757f84b91c6e0dcfca44bf52a0fba3916427f360`）＋ QA 审计件 `QA审计-TK-SERVE-PPEST-20261229-1-20261229.md`（判词「带条件通过」，B1-B4 必补）＋ QA 窄复审件 `QA复审-TK-SERVE-PPEST-20261229-1-20261229.md`（判词「带条件通过（B1-B4 闭合，余轻必补 B5；降到施工注即可读作通过）」）
- 主理人裁定（现场执行）：**B5 降为施工注**（票面不动），按施工注口径执行并在此登记（见 §⑤）
- 写域纪律：只改 5 件（`serve/prompt.py`、`serve/service_core.py`、`serve/service_finish.py`、`serve/tests/test_live_usage.py`、`serve/tests/test_context_overflow.py`，与票 §3.1 一致）；**无 commit / 无 push / 未建分支 / 未 git add -A / 未 amend / 未 force / 未 --no-verify**；**未重启 8787 与 8080**、未动任何进程·宿主·引擎、未碰密钥册、未发真实模型请求；`gateway/`、`config.json`、`tests/selftest_proxy.py`、`.collab/` 既有件、fork 既有脏件 26 条、`serve.bak-*` 与 `runtime/.../serve` 符号链接一律零触；**只跑本地单测（`.venv-test/Scripts/python.exe -m pytest`），未拉起任何端口服务**
- 临时物落位（**与派单文书的偏差，如实登记**）：落 `C:/Work/Projects/token-ledger-proxy/.scratch/TK-SERVE-PPEST-20261229-1/{before,after}/`，**不落 basalt-fork/.scratch** —— 依票 §3.1「临时物…（落在本项目仓根，不落 basalt-fork）」；实测 basalt-fork `.gitignore` **无 `.scratch/` 行**（仅有 `build*/ bin/ pack/ logs/ *.log __pycache__/ .pytest_cache/ *.pyc /.venv/ /models/ ...`），落 fork 会令 fork porcelain 多一条 `?? .scratch/` 并打破 A8 的「既有脏件 26 条」基线；派单文书所引「`.gitignore:19` 已忽略」实为 **proxy 仓** `.gitignore:19 = .scratch/`（`git check-ignore -v` 实测：proxy 命中 `.gitignore:19:.scratch/`，fork 未命中、exit=1）。故按票执行。

---

## ① 改动清单（票 §3.2 M1-M7 逐条核销，行号为施工后现读）

### 1.1 `serve/prompt.py`（198 → 203 行，+8 / −3）

| 票位 | 施工后行号 | 实测内容 |
|---|---|---|
| **M6** | **:1-6** | 模块 docstring **原地改述、行数零变**（仍 6 行）：第 5-6 行改为「…those paths extend. The engine's count stays on / the object even when the refusal for it is raised, so the closing log line shows that count, not the estimate.」；**三串禁入实测=0**（见 §② A5-1） |
| **M1** | **:69** | `self.no_room_ctx: int | None = None  # the context of a context_no_room refusal (the log's room figure)`（落在 `:68 self.n: int | None = None` 之后） |
| **M2** | **:133-146** | `settle()`：`:138` `self.n = n              # the engine's count: kept even when the cap below is refused`（**在** `:139 room = ctx - CTX_SLACK - n` **之前**）；`:142` `self.no_room_ctx = ctx`（**在** `:143 raise room_error(n, ctx)` **之前**）；docstring 补一句「The count is kept on the object even when it refuses.」（+:134-136 两行改一行、净 +1 行） |
| **M3** | **:162-164** | `explain()` 的 `context_no_room` 支：`:163 self.n = f["prompt"]` 与 `:164 self.no_room_ctx = f["context"]` 之间插入后即 `return`（`context_overflow` 支 `:159-161` **未动**） |

**显式禁改（逐条复核零变）**：`:12 CTX_SLACK = 8` 未动；`:37-40 room_error`／`:43-51 overflow_error`／`:54-56 kv_room_error` 三个报文串**逐字节未动**（两枚 hash 等值，见证 §② A5-2）；`:139` 的 `room = ctx - CTX_SLACK - n` 算式与 `:140-146` 分支条件（`room < 1` / `min(max_new, room)` / `overflow_error` 支）未动；`set_counted`（`:126-132`）未动。

### 1.2 `serve/service_core.py`（531 → 534 行，+7 / −4）

| 票位 | 施工后行号 | 实测内容 |
|---|---|---|
| **M4** | **:125-128** | 签名尾追加 keyword-only：`, *, est: bool = False, ctx: int | None = None, room: int | None = None` |
| **M4** | **:129-133** | docstring 补 `est`/`ctx`/`room` 各一句（**不含三禁串**；措辞用 "a refusal for room only"） |
| **M4** | **:135** | `pp = f"pp={prompt_total}{'est' if est else ''}/{t.get('cache_n') or 0}c"` |
| **M4** | **:146** | `groups = [pp] + ([f"ctx={ctx}"] if ctx is not None else []) + ([f"room={room}"] if room is not None else []) + [tg]`（**两处同形 `is not None`**，未写 `if ctx`/`if room`） |

**禁改复核**：`:149 groups.append("end=" + …)` 位置与字面未动；`:156` 前缀 `[server] {slot_tag(slot)} done  ` 未动；`request_timings`（`:159-184`）未动；`service_core.py:10 from serve.prompt import CTX_SLACK`（原有）未动、未新增循环导入（`service_finish → prompt` 单向，`prompt` 不引 `service_*`）。

### 1.3 `serve/service_finish.py`（148 → 155 行，+8 / −1）

| 票位 | 施工后行号 | 实测内容 |
|---|---|---|
| **M5** | **:8** | `from serve.prompt import CTX_SLACK, tokens_known`（新增导入行） |
| **M5** | **:103-107** | `est = not tokens_known(ids) and not (last.get("prompt_read") is not None and last.get("finish") == "cancel")`／`_nr = getattr(ids, "no_room_ctx", None)`／`ctx = room = None`／`if _nr is not None and getattr(ids, "n", None) is not None: ctx, room = _nr, _nr - CTX_SLACK - ids.n`（落在 `:102 seen = prompt_tokens_seen(...)` 之后、`:108 account = self.accounting` 之前） |
| **M5** | **:152-154** | `done_line(...)` 调用追加 `est=est, ctx=ctx, room=room`（前三行位置参不变） |

### 1.4 测试（M7 · 票 §四 A1-A3 断言臂）

- `serve/tests/test_context_overflow.py`（120 → 152 行，+33 / −1）：顶部 import 增 `contextlib / io / threading / time` 与 `ContextOverflow as ContextOverflowError`（避免与文件内 `class ContextOverflow(unittest.TestCase)` 同名）；新增两枚测试：**:122 `test_a_refusal_keeps_the_engine_count_on_the_prompt`**（A1）、**:135 `test_the_refusal_done_line_carries_the_count_the_context_and_the_room`**（A2）。
- `serve/tests/test_live_usage.py`（660 → 665 行，+5 / −0）：`test_done_line_formats` 尾部（**:91-95**）增两枚断言（A3 的 `est` 形与 `ctx/room` 形）；既有逐字节断言一字未改。

**合计**：`git diff --stat serve/` ＝ `5 files changed, 61 insertions(+), 9 deletions(-)`。

---

## ② A1-A5 / A7 / A8 逐项实测读数

| 判据 | 读数 | 判 |
|---|---|---|
| **A1** 单元 · 拒绝后对象有真值 | `PromptText(ByteTokenizer(), "x"*295914, clip=True).settle(295914,262144,262144)` 抛 `ContextOverflow`；`str(e)` = `request exceeds the context window: prompt (295914 tokens) leaves no room to answer in the context (262144); requests are never truncated`（**逐字节**，与票面同串）；`p.n == 295914`、`len(p) == 295914`、`p.no_room_ctx == 262144` | PASS（`test_a_refusal_keeps_the_engine_count_on_the_prompt` 实跑 PASSED） |
| **A2** 单元 · 拒绝行形制 | `_finish_request(st, "/v1/chat/completions", ids=p, n=0, finish="error", cancel=threading.Event(), last={}, before=getattr(engine,"last",None), reused0=None, prompt_ms0=None, arrived=time.time())` → stdout 恰为 `[server] s1 done  pp=295914/0c  ctx=262144  room=-33778  tg=0  end=error`（`room = 262144-8-295914 = -33778`；6 个必填关键字写全，`admitted`/`kv_refused` 用默认） | PASS（`test_the_refusal_done_line_carries_the_count_the_context_and_the_room` 实跑 PASSED） |
| **A3** 单元 · est 形制与零回归 | `done_line(0, 184732, 0, "error", False, None, None, 0.0, est=True)` == `[server] s1 done  pp=184732est/0c  tg=0  end=error`；同参**不传** `est` 仍为 `[server] s1 done  pp=184732/0c  tg=0  end=error`（默认零变）；`tests/test_live_usage.py`（原 8 处逐字节断言）与 `tests/test_console_paint.py`、`tests/test_done_line_tallies.py`、`tests/test_parallel_slots.py` 全部原样 PASS（四文件合跑 103 passed / 70 subtests passed） | PASS |
| **A4** 全量测试（B1 订正） | 施工**前**：`3352 passed, 22 failed, 91 skipped, 5893 subtests passed in 699.21s`（落 `before/pytest-baseline.txt`）；施工**后**：`3354 passed, 22 failed, 91 skipped, 5893 subtests passed in 691.36s`（落 `after/pytest-after-full.txt`）。**PASS +2 = 本票新增两枚测试**；FAIL 数 22→22 零增（失败名集见 §③-2，全为 Windows 环境类，与写域文件无关） | PASS（口径见 §④-1） |
| **A5-1** 报文 parity 主判据（diff 面） | `git -C basalt-fork diff -U0 serve/prompt.py \| grep -E '^[+-][^+-]' \| grep -cE 'request exceeds the context window\|leaves no room\|never truncated'` → **0** | PASS |
| **A5-2** 等价硬钉（hash 面，**B5(a) 施工注口径：内容定位取段**） | 基线（施工前复算，与票面钉值一致）：`CTX_SLACK` 行 = `1745d3bb5c25df3897d9099539904598b80dffef9cff035bf03c630236d444f8`；`room_error..kv_room_error` 段 = `71b5c53ed0c6a621f9ebd29d80f8a4cd0938491a598688f87fd0d048a52b4a7e`。施工后按**内容定位**复取：`s=$(grep -n '^CTX_SLACK = 8' serve/prompt.py \| cut -d: -f1)`（=12）→ 同 hash；`a=$(grep -n '^def room_error' …)`=37、`b=$(grep -n '^def kv_room_error' …)`=54 → `sed -n "${a},$((b+2))p"` 同 hash。另取 `awk '/^def room_error/,/^def kv_room_error/' serve/prompt.py \| sha256sum`：前后同 `c749410d220a83bcf0abb13838937b34db8ccf4be42e23636b2049628148f3c2`。**M6 原地改述零增删行 → `sed -n '12p'` / `'37,56p'` 两枚行号锚亦仍等值**（同两枚 hash） | PASS |
| **A5-3** 夹具旁证（**B5(b) 施工注口径：分半串＋绝对路径**） | `grep -c "leaves no room" basalt-fork/serve/prompt.py` = **1**；同串 `token-ledger-proxy/tests/selftest_proxy.py` = **1**；`grep -c "to answer in the context"` 两侧各 **1**（共 4 条命令全部命中）。另走 python 逐字节比对（`python -B`，不落字节码）：引擎 `str(room_error(295914,262144))` 与网关夹具 `ROOM_SENTENCE % (295914,262144)` → `equal: True`。**未跑 `tests/selftest_proxy.py`**（O-13 口径），无 `.pytest_cache` 产生于 proxy 仓 | PASS |
| **A7** 静态钉 | `git -C basalt-fork diff --stat serve/` ＝ 只含 5 件（`prompt.py 11`、`service_core.py 11`、`service_finish.py 9`、`test_context_overflow.py 34`、`test_live_usage.py 5`）；全仓 `git diff --stat` 另含 **先验脏件** `ops/bench_slots.py`（` M`，票 §四 A8 基线清单第 1 条，本席零触：+18/−3 与施工前一致）；`grep -c "engine reported" serve/service.py serve/service_raw.py` = **2 / 2**（与改前相等），两文件零 diff | PASS（口径见 §④-2） |
| **A8-1** 快照法主判据 | 开工 → `before/status-before.txt`（头部手写 `# taken-at: 2026-12-28T18:01:06Z (local 2026-12-29 02:01:06 +0800)`，O-R1）；完工 → `after/status-after.txt`（头部 `# taken-at: <同形>`）。**正文（去头部一行）diff**：仅 fork 侧多出本票 5 条 ` M serve/...`，其余**逐行相同**；**proxy 侧 0 行差异**（前后各 257 条＝7 ` M` ＋ 250 `??`） | PASS（口径见 §④-3） |
| **A8-2** fork 侧 | `git -C basalt-fork status --porcelain serve/` ＝ **恰 5 行**（5 个被改文件，全 ` M`）；全仓 porcelain 26 → **31 条**（+5 = 本票 5 件）；既有脏件 26 条零触（`ops/bench_slots.py` diff 与 `?? ops/*` 23 项、`?? .workbuddy/`、`?? handoff/` 全在快照 diff 外） | PASS |
| **A8-3** proxy 侧 | 现脏 257 条（快照法与票面 256 的 +1 系他席在册产出，非本票致因）；**本票在该仓只落两处**：`.scratch/TK-SERVE-PPEST-20261229-1/**`（`.gitignore:19` 已忽略，`git check-ignore` 实测命中 → 不进 porcelain）与本回流件（`?? .collab/returns/engineer/回流件-TK-SERVE-PPEST-20261229-1-施工.md`，**在 after 快照之后**才落盘）→ **after 快照后 proxy 仅新增本回流件这一条 `??`**（见 `after/status-post-return.txt` 与 §④-4） | PASS |

### A6（挂账项 · 不阻断）

**A6 待重启后补测**（票 §四「分档声明（O-14）」：A6 为重启窗挂账项，不阻断施工完成判定；**未重启 8787、未发任何真实请求**）。

补测时按票判据的**预期读数**（供重启窗执行者对拍）：
- 首轮、`extra` 为空、prompt 真实 token 数 N > 262136 的超窗请求，`settle()` 支拒绝，同一秒两行：
  - `error: engine reported request exceeds the context window: prompt (N tokens) leaves no room to answer in the context (262144); requests are never truncated`
  - `s1 done  pp=N/0c  ctx=262144  room=-(N-262136)  tg=0  end=error`
- 两个在册案型：`N=295914 → room=-33778`；`N=394244 → room=-132108`（`room = 262144 - 8 - N`）
- HTTP 状态 400 与 `error.message` 与改前**同字节**（报文零改，A5 三判据已钉）
- **若实测两处 N 仍不等 → 判不通过回炉**（票原句保留：说明还有第三条路径把估算带进 done 行）
- 射程限定（O-4）：只对 `settle` 支成立；`engine/process_batch.py:319` slot 级二次判（`size()=n+len(extra)` vs `pp=n`）是另一面，不进本判据

---

## ③ 先验 / 后验读数

### 3.1 测试册（本地单测，`.venv-test/Scripts/python.exe -m pytest -q`，`pytest.ini` 的 `testpaths = serve/tests tools`）

| 时刻 | 读数 | 落盘 |
|---|---|---|
| 施工前（基线） | **3352 passed, 22 failed, 91 skipped, 5893 subtests passed** in 699.21s | `before/pytest-baseline.txt` |
| 施工后 | **3354 passed, 22 failed, 91 skipped, 5893 subtests passed** in 691.36s | `after/pytest-after-full.txt`、`after/pytest-after-failures.txt` |

- PASS 差 **+2** ＝ 本票新增两枚测试（`test_a_refusal_keeps_the_engine_count_on_the_prompt`、`test_the_refusal_done_line_carries_the_count_the_context_and_the_room`）；subtests 数 5893 → 5893 零变（两枚新测试不含 subTest）。
- **FAIL 数 22 → 22，零新增红**。失败名集（施工后全量 22 条，`after/pytest-after-failures.txt`）：`test_crash_traceback` 1、`test_death_note` 2、`test_image_sources` 1、`test_kv_metrics` 1、`test_lifecycle` 1（＋2 SUBFAILED）、`test_lifeline` 2、`test_protocol_facts` 3、`test_salty_api` 10、`tools/test_check_file_lines` 1。逐条失败因**全为环境类**：`signal.SIGKILL` 在 Windows 不存在、`os.setpgid` 不存在、`WinError 32` 临时文件被占、`WinError 1314` 建符号链接无特权、Windows 退出码 `-11 != 11`、局域网 URL 探活 403、`launch-history/*.bak` 未分类——**与写域 5 件无关**。
- 先验失败名集（对拍）：施工前对同一批失败文件复跑得 19 条（`before/pytest-baseline-failing-files.txt`，含 `test_lifecycle` 的 2 枚 SUBFAILED），差额 3 条落在 `test_crash_traceback` 与 `test_death_note`（不在该子集内，全量基线总数 22 = 19 + 3，与施工后 22 条逐枚同名）。

### 3.2 与本票相关的 5 个测试册（施工后单跑）

`serve/tests/test_context_overflow.py` ＋ `test_live_usage.py` ＋ `test_console_paint.py` ＋ `test_done_line_tallies.py` ＋ `test_parallel_slots.py` → **103 passed, 70 subtests passed in 45.44s**（零红）。A1/A2/A3 三枚目标测试 `-v` 单跑：3 passed（`after/A1-A3-verbose.txt`），直读读数落 `after/A1-A3-readings.txt`。

### 3.3 文件哈希（施工前后，`sha256sum`）

| 文件 | 施工前 | 施工后 |
|---|---|---|
| `serve/prompt.py` | `6fdcb47455a7f7343c549805892f900f9797250c328bd2a90f7751829d535318`（198 行） | `b57c0bf3b20be1a152bd266723fe487c26be9ae6d185d8fbdf8c174e77fcb373`（203 行） |
| `serve/service_core.py` | `761b1e4f4be69340063dedb6ec090f286f6c52ed910f081a20c87fba668f705c`（531 行） | `a5754da17daea20c80f3d12255b59a3f1f7bf74c0e599696b1877d3f537d7025`（534 行） |
| `serve/service_finish.py` | `06a20800ff6a2a0e83cd76c248a19a10e171aa6c6558353a1ba61ed6fff7a93b`（148 行） | `e6b63d571e154e30e62746da5eb38bba09077237c8fef69aeadc4756a34922f8`（155 行） |
| `serve/tests/test_live_usage.py` | `ade9ad5fda1754f8d3b76fb3d0a049e01bfee644cc2bd337ffa8876ec1f6ce99`（660 行） | `f389052d06ac3b18583e6f24c38d904cc3e1d94bb22fec84f4fb0a9e26de5120`（665 行） |
| `serve/tests/test_context_overflow.py` | `949793d7af04471fec293adc48d9eeea6f3d0aa26a608df1035f21b07554e395`（120 行） | `ce145378c98ea4393325515195ab99389d263b0283670a7089da74118656c7e6`（152 行） |

落盘：`before/sha256-before.txt`、`after/sha256-after.txt`、`after/patch-5files.diff`（票 §五 **R5** 要求的补丁留痕：`git -C basalt-fork diff serve/` 全文）。

---

## ④ 残余风险与边界登记

1. **A4 基线非全绿（如实登记，非本票致因）**：票 §四 A4 原文「全量测试…全绿」。施工**前**基线即为 `22 failed / 3352 passed`，全为 Windows 环境类（见 §③-1）。故本票按「**FAIL 数零增（22→22、失败名集同名）＋ PASS 恰 +2（新增测试）**」判 A4 达成；未掩红、未改任何测试册去迁就环境、未跳过任何测试。
2. **A7 的 `git diff --stat` 含先验脏件**：全仓 `--stat` 有 6 行，第 1 行 `ops/bench_slots.py`（+18/−3）是票 §四 A8 基线清单第 1 条 ` M` 项，**本席零触**（前后 diff 内容一致）。判据按 `git diff --stat serve/` 的 5 件成立。
3. **A8-1「前后 diff 为空」的落地读法（施工读法，O-R2 同口径）**：本票自身要改 fork 的 5 件 → 该 5 条 ` M` **必然**出现在 after 快照。故判据落地为「**before/after 正文 diff 的全部差异恰为本票 5 件（fork 侧 5 条 ` M`），proxy 侧 0 差，其余逐行相同**」；两仓快照头部各有一行 `# taken-at:` 时间戳（O-R1），比较时以 `tail -n +2` 排除头部（原始整文件 diff 仅两行时间戳不同，可复核）。
4. **after 快照后才落本回流件**：A8 的 after 快照**先取**、回流件**后写**（遵从主理人嘱）。写后另取 `after/status-post-return.txt` 作探针：相对 `after/status-after.txt` 恰 +1 行 `?? .collab/returns/engineer/回流件-TK-SERVE-PPEST-20261229-1-施工.md`，其余逐行相同（见该文件 diff）。
5. **临时物落位偏差**：按票 §3.1 落 proxy 仓根 `.scratch/`（忽视派单文书「落 basalt-fork/.scratch」的措辞，理由与实测见件头）；fork 仓 `.gitignore` 无 `.scratch/` 行，落 fork 会污染 A8 基线。
6. **A6 挂账**：见 §② A6；**未重启 8787**（重启＝部署动作，归主理人择时；票位④「重启前不得再改 `serve/` 下同名文件」——本席施工已收口，此后不再改这 5 件）。
7. **R1-R9 原样登记（票 §五，不算本票缺陷）**：
   - **R1** `error: engine reported {e}` 前缀对服务端 `settle` 拒绝是误导（本案 295914 那条即 Python 侧 `room_error` 文本）；本票不改，如改另票并同步 outbox 引文口径。
   - **R2** 被拒请求的 prompt 计数进 `account.totals["prompt"]`、`history["prompt_tokens"]`、`serve/prometheus.py:287/290` 两枚计数，本票后为**真值**（原为估算），`prompt_ms` 仍为空；这是纠正不是新口径。
   - **R3** 文本路径不存在用估算拒人的分支（`_prepare_text`/`_fit` 已核）。
   - **R4** `engine/process_batch.py:311-319` slot 级二次判的 `size()=n+len(extra)` 与 done 行 `pp=n` 可不等＝另一面，本票不动。
   - **R5** 上游 0.10.1 若动 `prompt.py`，按 `after/patch-5files.diff` ＋ 两枚段 hash 回放。
   - **R6（O-1）** `est` 会改所有「引擎未计数即终止」的既有失败行（EngineDied／ensure_loaded 抛错／队列取消／计数前 disconnect 等 `n is None` 的 `end=error/cancel/disconnect`）——`pp=<估>/0c` → `pp=<估>est/0c`；**对外可见日志面变化**，须随回流件带出并同步 outbox/运维口径；不改。
   - **R7（O-7＋O-10）** ①`split_err` 字段非整数时退化为无字段 → `explain()` 不写 `self.n` → 该支打 `est`（现引擎三码字段恒为整数，不可达）；②`prompt_tokens_seen` 的 `min()` 支在本文本路不可达，`est` 判据无缺口。
   - **R8（O-8）** `_start_request` 与排队期 `st["prompt_tokens"]=len(ids)` 在 `settle` 之前求值 → 瞬时快照仍显示估算，不落盘、不进 history；不改。
   - **R9** outbox 转引的「12-22 起 69 条 `upstream_error`」未逐条数账，本席亦未数账，不影响任一裁定。
8. **未触项复核**：`serve/engine/**`、`serve/service_prompt.py`、`serve/service_think.py`、`serve/handler*.py`、`serve/util/**`、`serve/web/**`、`serve/prometheus.py`、`serve/service.py`、`serve/service_raw.py`、`ops/**`、`runtime/basalt-v0.10.0-windows-x64/serve.bak-20261221-official/**`、`C:/Work/LLM/Basalt/**`、proxy 的 `gateway/` `tests/` `docs/` `config.json` 全部**零 diff**（`git -C basalt-fork diff --name-only` 仅 5 件本票文件 ＋ 先验 `ops/bench_slots.py`）。
9. **基线项 `service_core.py:314 fit_max_tokens`（fork 默认值）与 `runtime/.../serve` 符号链接指向关系**：未触（无拷贝步骤，未创建/删除任何链接；`serve.bak-*` 只作 diff 参照、未作回滚源）。
10. **投递前对账义务**：本件未引用 claim-commitment-governance 技能 `templates/claim-register.md` 的任何 claim 登记表实例件（自查：全件为施工读数与落点登记，无外引 claim 登记表主张）⇒ 投递前对账槽行义务**不触发**；本件不构成对外承诺面。

---

## ⑤ B5 施工注执行记录（主理人裁定：票面不动、现场按施工注执行）

- **B5(a)（A5-2 取哈希方式）**：**两法并用**。①按内容定位：`grep -n '^CTX_SLACK = 8'` 得行号 → 取该行哈希；`grep -n '^def room_error'` / `'^def kv_room_error'` 得 37/54 → 取 `37..56` 段哈希；另取 `awk '/^def room_error/,/^def kv_room_error/'` 段哈希。②M6 对 `prompt.py:1-6` 的 docstring 改动**原地改述、零增删行**（6 行 → 6 行），故 `sed -n '12p'` / `'37,56p'` 的**行号锚亦未漂**。三法所得前后值均等：`1745d3bb…d444f8`（`CTX_SLACK` 行）、`71b5c53e…52b4a7e`（报文构造全段）、`c749410d…8148f3c2`（awk 段）。
- **B5(b)（A5-3 旁证方式）**：改用**分半串＋绝对路径**四条 grep（`leaves no room` / `to answer in the context` × 两仓各 = 1），另以 `python -B` 逐字节比对引擎 `str(room_error(295914,262144))` 与网关夹具 `ROOM_SENTENCE % (295914,262144)` → `equal: True`。**未跑 `tests/selftest_proxy.py`**，未在 proxy 仓产生 `.pytest_cache`（O-13 口径）；`-B` 亦避免在 fork `serve/` 下写字节码。
- **O-R1**：`before/status-before.txt` 首行手写 `# taken-at:` 时间戳（UTC ＋ 本地时区双记）；after 快照同形。
- **O-R3**：`plan = _overflow_plan` 的 grep 命中两处（`:3079` chat fit 重放腿 / `:3227` synth 腿）——本票**未读改网关任何行**，A5 只走 A5-1/A5-2/A5-3 三判据，不依赖该定位。

---

## ⑥ 交回主理人的短读数

- 改动 5 件：`serve/prompt.py` 198→203 行（+8/−3）、`serve/service_core.py` 531→534（+7/−4）、`serve/service_finish.py` 148→155（+8/−1）、`serve/tests/test_context_overflow.py` 120→152（+33/−1）、`serve/tests/test_live_usage.py` 660→665（+5/−0）；`git diff --stat serve/` ＝ `5 files changed, 61 insertions(+), 9 deletions(-)`。
- pytest：施工前 `3352 passed / 22 failed / 91 skipped`，施工后 `3354 passed / 22 failed / 91 skipped`（PASS **+2**＝新增两枚）；失败 22 条同名、全为 Windows 环境类（施工前基线即红）。
- A1 PASS（`p.n=295914`、`len(p)=295914`、`p.no_room_ctx=262144`、报文逐字节）；A2 PASS（`[server] s1 done  pp=295914/0c  ctx=262144  room=-33778  tg=0  end=error`）；A3 PASS（`pp=184732est/0c` 形制 ＋ 默认形零变）；A4 达成（口径见 §④-1）；A5-1=**0**、A5-2 两枚 hash 前后等值、A5-3 四条 grep 全 1 ＋ python 逐字节 `True`；A7 成立（`diff --stat serve/` 仅 5 件、`engine reported` 2/2 不变）；A8 成立（`serve/` porcelain 恰 5 行；快照正文 diff 仅这 5 条 ` M`、proxy 0 差）；**A6 挂账待重启窗**（预期：`N=295914 → room=-33778`、`N=394244 → room=-132108`）。
- 未 commit / 未 push / 未建分支 / 未重启 8787 或 8080 / 未动进程·宿主·引擎 / 未发真实请求。

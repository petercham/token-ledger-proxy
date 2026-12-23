# QA 验收签：TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1（返工版）

- 席位：QA 席（wdhb-qa2）
- 日期：2026-12-23
- 被验回流件：`.collab/returns/engineer/RTN-TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1-v1.md`（已先读；结论全部独立复证，未采信自报读数）
- 结论：**可入链**

## A1 改动面

- `git status --short` / `git diff --name-only`：tracked 修改恰 `gateway/ledger_watchdog.py`、`tests/selftest_watchdog.py` 两文件；新文件恰 `tests/selftest_watchdog_heartbeat.py` 未跟踪。
- `gateway/safeload_probe.py`、`config.json`：`git diff --numstat` 零输出、`git status --short` 无条目，零触。
- diff 逐行核：`log()` 形制 + `_INPLACE_ACTIVE` 新增（见 A2）；`log_fn` 透传 `**kw`；心跳调用一处改 `inplace=True`；`tests/selftest_watchdog.py` 仅 F-3 锚值 `7725b098→25f9a7cc` + 返工注三行。

## A2 log() 形制与唯一 inplace 点

- `gateway/ledger_watchdog.py:161` 模块级 `_INPLACE_ACTIVE = False`。
- `:164` `def log(msg, path=None, console=True, inplace=False)`；`:180-182` inplace 写 `"\r" + line + "\x1b[K"`、`flush()`、不换行、置标志 True；`:184-186` 普通行标志 True 时先 `sys.stdout.write("\n")` 收束并清标志，再 `print`；`:178` `console=False` 整段跳过控制台，标志零触；`:188-190` 文件腿逐字未动（append `line + "\n"`，`path or LOG_PATH`）。
- `grep -n 'inplace=True'`：代码调用恰 1 处（`:1444` 心跳调用）；另 `:168` 为 docstring 文本，非调用。
- `grep -n 'console=False'`：代码调用 0 处（仅 `:167` docstring 文本）；心跳调用处已无 `console=False`，形参保留。
- 心跳周期 600s（`:1440`）、文案 `heartbeat ok: probe %d up, guards=%d, cycle=%d`、落点 `LOG_PATH` 零触。

## A3 stdout 字节探针（QA 独立，与测试册分离）

临时 `path=` + `redirect_stdout`，用例间重置 `_INPLACE_ACTIVE=False`，依次调：心跳 cycle=1（inplace）→ 心跳 cycle=2（inplace）→ 事件 `DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger` → 心跳 cycle=3（inplace）。实测捕获：

```
STDOUT repr: '\r[2026-12-23 18:17:17] heartbeat ok: probe 8080 up, guards=4, cycle=1\x1b[K\r[2026-12-23 18:17:17] heartbeat ok: probe 8080 up, guards=4, cycle=2\x1b[K\n[2026-12-23 18:17:17] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger\n\r[2026-12-23 18:17:17] heartbeat ok: probe 8080 up, guards=4, cycle=3\x1b[K'
```

断言全过：两跳之间无 `\n`（首段 `split("cycle=2")[0]` 无换行）；事件前恰一个前导 `\n` 收束（`\x1b[K\n[` 出现 1 次）；事件后心跳以 `\r` 写在新行（stdout 以 `\x1b[K` 结尾）；总计 `\r` 3 次、`\n` 2 次；标志终态 True。文件含全部四行、每行 `\n` 结尾（4 个换行、末尾换行）。附加探针：预置 `_INPLACE_ACTIVE=True` 后 `console=False` 调用 stdout 为 `''`、标志保持 True。

## A4 三册复跑（`C:/ProgramData/anaconda3/python.exe`，QA 独自跑）

| 册 | exit | 计数 |
|---|---|---|
| `tests/selftest_watchdog_heartbeat.py` | 0 | 11 passed, 0 failed |
| `tests/selftest_watchdog.py` | 0 | 95 passed, 0 failed |
| `tests/selftest_safeload_probe.py` | 0 | 19 passed, 0 failed（含 G-SL5 邻册 watchdog 95/95、p5gate 25/25） |

## A5 F-3 哈希锚现算

按 `tests/selftest_watchdog.py` F-3 算法（`ast.parse` 取 `main` 函数体各 `ast.get_source_segment` 以 `\n` 连接后 `sha256().hexdigest()[:8]`）独立现算：`main` 体哈希 = `25f9a7cc`（lineno=1346），与文件现值 `:1219` `"main": "25f9a7cc"` 一致；旧值 `7725b098` 仅存于 `:1203` 随修注注释中。锚为现算滚正，非抄回执。

## A6 钉判别力（读 `tests/selftest_watchdog_heartbeat.py` 断言本体）

- HB-1 `:78-80`：字节级断言 `out.startswith("\r")` 且 `"\n" not in out` 且 `"\x1b[K" in out`，真。
- HB-2 `:88-90`：恰两个 `\r`、无 `\n`。
- HB-3 `:96-110`：真实覆盖 心跳→事件→心跳 序列；断言 `\n[2026`、`\r` 计数 2、总 `\n` 恰 2（1 收束 + 1 事件行尾）、`\x1b[K` 结尾。
- HB-4 `:121-124`：断言 `\x1b[K\n` 恰 1 次、总 `\n` 恰 3、`\r` 恰 1，确证标志清除后第二事件不二次收束。
- HB-6 `:138-143`：预置标志 True 后 `console=False` 断言 stdout `''` 且标志仍 True。
- HB-7 `:150-155`：心跳调用窗含 `inplace=True` 且全文件 `inplace=True)` 计数恰 1。

## 结论

A1–A6 逐项成立，证据均由 QA 独立复证（diff / grep / 字节探针 repr / 三册 exit 与计数 / 现算哈希）。**可入链**。未 commit、未改任何代码、未启动/重启现网进程。

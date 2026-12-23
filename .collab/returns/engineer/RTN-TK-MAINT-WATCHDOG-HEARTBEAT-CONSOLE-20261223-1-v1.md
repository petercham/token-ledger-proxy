# 回流件：TK-MAINT-WATCHDOG-HEARTBEAT-CONSOLE-20261223-1（返工版）

- 回流四型：完成
- 席位：工程师席（wdhb-eng）
- 日期：2026-12-23
- 返工说明：本件覆盖首版回流件。用户口径已改——首版「`console=False` 控制台静音」作废，改为**心跳在控制台单行原地更新**（`\r` 回车重写同一行）；事件行落新行，之后心跳在此新行继续更新。文件心跳腿全程零触。
- 未 commit，入链待主理人收口。现网进程零启动/零重启（重启由用户自行处理）。

## 改动面（`git diff` 三文件）

### 1. `gateway/ledger_watchdog.py`

| 行（改后） | 改动 |
|---|---|
| :157-160 | 模块级状态 `_INPLACE_ACTIVE`（bool）＋注释：`log()` 仅主循环单线程调用（含其直调的辅助函数），无锁安全；初值 False。 |
| :164 | `log(msg, path=None, console=True, inplace=False)`：`inplace=True`（仅心跳）控制台写 `"\r" + line + "\x1b[K"`（ANSI 清行尾，Windows Terminal / cmd 均支持，防新行短于旧行残留）并 flush、不换行、置 `_INPLACE_ACTIVE=True`；普通行在 `_INPLACE_ACTIVE` 为 True 时先写 `"\n"` 收束心跳行再 `print` 自行并清标志；`console=False` 写入不触标志。docstring 同步说明。 |
| file 腿 | 文件写入段逐字未动：仍 append `line + "\n"`；周期 600s、行文案 `heartbeat ok: probe %d up, guards=%d, cycle=%d`、落点零触。 |
| :1360 | `log_fn = lambda m, **kw: log(m, log_path, **kw)`（首版已落，透传 `inplace`；所有普通 `log_fn(msg)` 调用语义零变）。 |
| :1441-1444 | 心跳调用改 `inplace=True`（移除首版 `console=False`）；全文件 `inplace=True)` 调用形恰 1 处。 |

### 2. `tests/selftest_watchdog_heartbeat.py`（返工重写，11 格）

- HB-1 `inplace=True`：文件收到、stdout `\r` 前缀＋无 `\n`＋含 `\x1b[K`（字节级断言）；
- HB-2 连续两跳：恰两段 `\r` 重写、无 `\n`，文件两行；
- HB-3 心跳→事件→心跳：事件行前导 `\n` 收束、心跳在事件行下一行继续原地更新；
- HB-4 心跳→两事件：收束换行恰 1 次（标志清除）；
- HB-5 默认 `log()`：文件与 stdout 均收到、stdout 带换行（回归）；
- HB-6 `console=False` 保留钉：只写文件、stdout 静默、不触 `_INPLACE_ACTIVE`；
- HB-7 源级钉：心跳调用带 `inplace=True` 且全文件恰 1 处。
- 形制：importlib 载模块、显式 `path=` 临时文件（模块 `LOG_PATH` 全局零触、真实 `logs/` 零写）、`redirect_stdout` 捕获、用例间重置 `wd._INPLACE_ACTIVE`，零启动主循环。

### 3. `tests/selftest_watchdog.py`（F-3 锚滚正）

- `main` 体哈希锚 `7725b098 → 25f9a7cc`（仅心跳调用一处改动，现值现算），返工注落 F-3 注释；其余 15 枚臂零触。

## 测试读数

| 册 | 读数 |
|---|---|
| `tests/selftest_watchdog_heartbeat.py` | 11 passed, 0 failed |
| `tests/selftest_watchdog.py` | 95 passed, 0 failed（经 safeload G-SL5 邻册） |
| `tests/selftest_safeload_probe.py` | 19 passed, 0 failed |
| `python -m py_compile gateway/ledger_watchdog.py` | OK |

## 未触面

- 心跳周期 600s、文案、文件落点、`gateway/safeload_probe.py` 零触（safeload 尾读存活探针不受影响）；
- 无现网进程启动/重启；无 commit。

# OPS-1215-WINLESS-RETRO — 看护无窗服务臂（windowless）补立票面

- 席位＝架构席（补立·2026-12-15）＝对已入场生产改动追认票面
- 覆盖笔＝13f675d（comfy-leg 归位无窗服务：名册 windowless 开关＋guard-<name>.log 落点）
          ＋ bd4ffc9（windowless 臂旗标 DETACHED→CREATE_NO_WINDOW 修正）
- 性质＝主理人亲笔已入场改动（用户裁定 2026-12-15 03:03＝亲笔部分不作数）＝
  架构席补立正式票面供工程席对位复审＋QA 验收；票面署名＝架构席。

## ① 病灶与裁定依据

- 用户裁定＝门面腿（comfy-leg）是虚拟口形态服务，不该有控制台窗口；引擎腿
  （bat＋带标题窗）保持 2026-12-06 裁定形制。
- 现势改动（现读直证）：`_validate_guard_item`（ledger_watchdog.py :361 起）
  加 per-entry `windowless`（默认 0＝现势零变）；`launch_guarded`（:582 起）
  加 windowless 臂＝headless：std 追加 `logs/guard-<name>.log`＋非窗旗标。

## ② 修法（含 bd4ffc9 对 13f675d 自身缺陷的当场修正）

- **旗标选型（bd4ffc9 改判）**：windowless 臂 Windows 侧用
  `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP`，**非** `DETACHED_PROCESS`。
  直证＝DETACHED 下 cmd.exe 中介链的孙代 python 丢失继承的 std 句柄→门面
  print 全哑（guard-comfy-leg.log 0 字节）且腿死；NO_WINDOW（隐藏控制台）
  保留句柄继承＝腿活 8189 up 自报行落日志。架构席认可此改判＝NO_WINDOW 是
  "无可见窗＋保 std 继承"的正确载体，DETACHED 是"完全无控制台"另一语义。
- 名册开关＝per-entry 而非全局＝引擎腿零触（现势窗臂原样保留）。

## ③ 设计缺陷认定与整改要求（架构席判词·要求工程席改）

- **缺陷 W-1（logf 句柄泄漏面脆弱形制）**：`launch_guarded` 里 windowless 臂
  开 `logf` 后，收尾用 `try: logf.close() except NameError: pass` 兜非
  windowless 分支未定义 logf＝用异常做分支控制流＝码味差且掩盖真错。
  整改＝把 logf 初始化 `logf = None` 置于分支前、收尾 `if logf: logf.close()`，
  移除 NameError 兜底。低风险单件薄改，工程席随下一张 watchdog 票并刀即可。
- **缺陷 W-2（logf 与子进程同写竞态白纸缺位）**：windowless 臂把父侧
  `guard-<name>.log` 句柄交给子进程追加，父侧 `log_fn` 亦可能写同名/同目录
  日志——须白纸该文件＝子进程独占 std 面、父侧 log_fn 不与之交叠，否则
  跨进程 append 交错。QA 验收格增设读该 log 连续性测（见 G-W2）。

## ④ 验收格（QA 独立跑）

- G-W1 名册现读：comfy-leg windowless=1、引擎腿 windowless 缺省=0
  （`read_guard_roster` 直证＝其余条目仍走带标题窗臂）。
- G-W2 无窗腿在岗：起看护后 comfy-leg 无新窗＋`logs/guard-comfy-leg.log`
  非零字节且含 serve 自报行＋8189 探活开；log 行序连续无父子交叠断行。
- G-W3 回归：`selftest_watchdog.py` 全绿（现册 63 格基线，整改 W-1 后复跑
  不新增红）。
- G-W4 旗标直证：windowless 臂 creationflags 含 CREATE_NO_WINDOW(0x08000000)
  不含 DETACHED_PROCESS(0x8)（selftest 加断言臂或码面 grep 直证）。

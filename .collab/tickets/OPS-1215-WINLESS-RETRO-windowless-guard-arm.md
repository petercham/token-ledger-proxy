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

## ⑤ 架构席裁决（2026-12-15·路由件＝watch-guard 契约 T1 先验红三枚）

**红因定性**：`selftest_watch_guard_contract.py` T1 三枚红＝`+['windowless']`
drift——`_validate_guard_item`（13f675d）规范化返回**恒含** windowless 键
（缺省 False），而测试侧锚定闭集 `GUARD_ITEM_KEYS`（16 键，锚 cc342d7 现读）
未随滚＝三枚样例全漂。工程席 stash 复跑直证＝存量红属实，非 S-1 载荷引入。
**该红＝契约 §十 三处一体机检门在岗咬响**（改码未随文即红＝设计如此），
与 CONTRACTID RETRO 的差别＝那族是无门连漏、这族是有门咬响——门没坏，
是三处一体没滚齐。

**裁决＝扩键进闭集（甲），不收紧名册**。判词三条：
1. `windowless`＝条目级**载体形制事实**（有无控制台窗），与 `enabled`
   （可关）同层合法——它是名册形状的正确字段；换载体方案（如按
   role=facade 推导）＝身份层与表面形制层混写＝违花名册分层三字段制
   （每标签只持一层），且 B 案后无窗开关仍需留给未来 headless 腿；
2. 收紧名册＝回退用户已裁生产行为（comfy-leg 无窗＝用户裁定 2026-12-15）
   ＝为测绿改行为＝方向违例；
3. 缺省 0＝现势零变＝向后兼容超集＝与 enabled 缺省 1 同缺省形制。

**三处一体滚面（watch-guard/v0 不滚版本**＝§十 滚则无 bump 条款＝描述件
照录＋测试断言随动即闭；沿 §十"字段增删必经票"走本票射程**）**：
- 码面＝`ledger_watchdog.py::_validate_guard_item`——已在岗（13f675d）零动；
- 文档照录面＝`docs/watch-guard-contract.md` §2 闭集表增一行：
  `| windowless | 无窗服务臂开关（0/1 制同 enabled：0/false/"0"/"false"/"off"＝关）| 缺省 0（现势带标题窗零变）；开＝headless：std 追加 logs/guard-<name>.log＋CREATE_NO_WINDOW 臂（OPS-1215-WINLESS-RETRO 票）| `
  ＝docs/＝架构席红线＝**此行由架构席已具文、经主理代写通道誊入**；
- 测试断言面＝`tests/selftest_watch_guard_contract.py` GUARD_ITEM_KEYS 增
  `"windowless"`（16→17 键）＋注源改指本票＝tests/ 共写走 C1＝工程席执行。

**连带白纸（插件侧镜像零动判词）**：`plugin_declaration.py` GUARD_KEYS
（guard_entries 申报形状 15 键照登面）**零动**＝windowless 只在 config
手填面＋未来 headless 腿需要，申报面现无该需求＝YAGNI 不预扩；若日后
申报条目须携 windowless＝另次三处一体（申报形状闸＋本表＋T1 族）另票。

**验收格（并入本票）**：G-W5＝`selftest_watch_guard_contract.py` 滚齐后
**22/22 全绿 exit 0**（19＋3 转正）；G-W6＝文档照录行／码面键／测试断言
三面对等 grep 直证（`windowless` 三面各一命中）。

**纪律登记**：13f675d 落码时只跑 `selftest_watchdog` 未跑
`selftest_watch_guard_contract`＝三处一体脱节的**第三例**（前两例＝
CONTRACTID 两漏）＝并入 CONTRACTID RETRO 的机制观察：凡动契约校验器码面，
验收束必点名其契约守卫册（watch-guard→selftest_watch_guard_contract／
backend-plugin→plugreg＋consume＋parity）——此条随收口登记入纪律。

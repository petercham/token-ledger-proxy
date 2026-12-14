# OPS-1215-WDDEDUP-RETRO — 看护窗口去重（tail/adopt 堆叠根治）补立票面

- 席位＝架构席（补立·2026-12-15）＝对已入场生产改动追认票面
- 覆盖笔＝0127407（看护去重：锁占时重复启动不再开第二扇窗）
- 性质＝主理人亲笔已入场改动补立；票面署名＝架构席，供工程席对位复审＋QA 验收。

## ① 病灶

- 现场＝四扇同标题 `[看门狗]` 窗＝锁 43176 唯一看护本体在位，但 launcher
  在锁占时进 tail 窗并等锁释放 `execv --lock-wait 86400` 接管 → 用户每回
  Start-Process 多叠一扇；owner 死后多窗竞速接管＝同标题窗堆叠。

## ② 修法（0127407 现势）

- `watchdog-launcher.py`：`tail_log()`（含 owner 死接管 execv）删除，换
  `already_running()`＝打两行归因＋`sleep(3)`；主入口锁占分支
  `already_running(); sys.exit(0)`（不再 `--lock-wait 86400` 等待接管）。
  锁空分支＝`os.execv(PY, [PY, WD])`（去掉 `--lock-wait` 参数）。
- `watchdog-console.bat` 尾 `pause` → `if errorlevel 1 pause`＝rc=0（去重自退）
  不暂停＝重复窗自关，永远只剩一扇看门狗窗。

## ③ 设计判定与整改要求（架构席判词）

- **根治方向认可**：窗堆叠＋竞速接管是比"缺一份备用接管"更严重的运维污染；
  去重＝正确取舍。
- **缺陷 D-1（失去 owner-death 自动接管＝看护树单点须白纸＋缓解）**：
  旧 tail+adopt 虽有堆叠副作用，但附带"看护本体死后由 tail 窗 execv 接管"
  这一自愈腿；0127407 删除接管后＝看护本体若崩溃/被杀，8080/8787/guard
  全族失去监管，直到用户手按快捷方式复起（DECISIONS 2e0465d 已白纸
  "该入口须用户手按"）。架构席判定＝看护本体是常驻 serve_forever 环、
  只在崩溃/重启时死＝概率低，可接受，**但**须满足：
  (a) 白纸登记"看护本体无自动再拉起＝单点，复起须人工入口"随本票落账；
  (b) 缓解建议入册（择一，归主理窗执行，非本票代码射程）＝开机自启/计划任务
      拉起 `watchdog-console.bat`，或看护本体加异常兜底永不退出主环。
- **缺陷 D-2（sleep(3) 无归因落盘）**：`already_running()` 只 print 到该重复
  窗（3s 后自关），用户看不到历史＝重复启动尝试无痕。整改＝可选：在
  `already_running()` 里 best-effort 向 LOG 追加一行"duplicate launch rejected
  (lock busy) pid=.. ts=.."（只读锁判定后追加，不碰锁本体）。非硬门，
  随下一 watchdog 票并刀。

## ④ 验收格

- G-D1 去重：锁 43176 被持时再跑 launcher＝打两行归因→rc=0→3s 自退；
  bat 因 rc=0 不 pause＝无第二扇驻留窗（netstat 仍单持锁）。
- G-D2 锁空起：无持锁时跑 launcher＝execv 看护本体成功、看门狗自主重拉
  8080（夹具：杀掉 8080 后 ≤interval 内重现监听）。
- G-D3 单点白纸：DECISIONS/运行手册含"看护本体无自动再拉起"白纸一行
  ＋至少一条缓解（开机自启或本体兜底）在册＝架构席核账，非跑测格。
- G-D4 回归：selftest_watchdog 全绿（launcher/bat 不在 selftest 射程＝
  以 G-D1/G-D2 现场夹具为准）。

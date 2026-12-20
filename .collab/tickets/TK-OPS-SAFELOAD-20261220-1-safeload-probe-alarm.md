# TK-OPS-SAFELOAD-20261220-1 · 装载窗安全前置自动化（三查脚本腿＋重拉连败告警腿）

## 一、票源与裁定（自包含）

- 票源＝DECISIONS.md `DEC-HOST-2026-12-20-ZHICAI4` 直裁一＋架构席裁面 `.collab/architect/裁面-SAFELOAD-立项-20261220.md`（本票直装其 §二 SAFELOAD-1 形制＋§五 G 系判据；施工口径以其为准）。
- 事故锚＝MANIFEST 2.78 装载注记（12-20 装载窗自杀未遂＝带病看护体上杀门面候自愈＝12 分钟断码窗＝用户手动重启看门狗救活）＋「开工前置三查」硬纪律行在册。
- 病灶码面坐实（裁面 §一锚二）＝`ledger_watchdog.py` guard_cycle 无连败计数零升级具名行＝「重拉十几次全秒死」与「偶发一败」日志面不可分辨。

## 二、载荷两腿（同源同域＝一格两腿）

1. 三查脚本腿＝新文件 `gateway/safeload_probe.py`（沿 env_probe.py 落位先例）三臂具名判行＋总退出码闭集（0＝全过／2＝任一不满足具名归因）：①锁口 bind 测试（watchdog 锁口占用直证＝沿 watchdog-launcher.py lock_busy 形制）②心跳尾读（logs/ledger-watchdog.log 尾窗 heartbeat ok 在场＝年龄阈与 600s 节律对齐）③重拉链试演（touch relaunch-now.flag→尾读窗内 wake 行回读＝看护环活体直证＝门面在岗态零扰动）。
2. 连败告警腿＝`ledger_watchdog.py` guard_cycle 加 per-service 连败计数：端口下＋冷却过＋发起重拉计一；端口见上清零；达 N＝具名 `GUARD ALARM: <name>:<port> relaunch failed <n> consecutive`（升级复报沿 _due 节流先例）；新 config 键 `watchdog_fail_alarm_n`（有界热读缺省 5＝沿 watchdog_*_s 族制）。只在败路落码＝健康路零新行（反向不落码沿 LLMCOCAP 先例）。

## 三、§F 测项（G-SL1..5 照裁面 §五）

- G-SL1 三臂夹具三态（全过／锁口空／心跳断代）各具名判行＋退出码闭集；G-SL2 试演臂 touch→wake 行回读＋看护死夹具臂红；G-SL3 连败达 N 恰一具名 ALARM 行（节流窗内不复报）＋端口见上清零＋先验红旧码该格红；G-SL4 健康路日志面零新增＋config 键缺位/坏值回缺省 5；G-SL5 邻册回归 selftest_watchdog 全绿＋p5gate/llmcocap 零伤。
- 新钉册＝`tests/selftest_safeload_probe.py`；随修＝`tests/selftest_watchdog.py`。

## 四、纪律与回流

先验红在册→两腿→随修→复跑全册→回流 `.collab/returns/engineer/RTN-TK-OPS-SAFELOAD-20261220-1-v1.md`。零 commit／零走账／票面四字段零触。租约写域＝`gateway/safeload_probe.py` `gateway/ledger_watchdog.py` `tests/selftest_watchdog.py` `tests/selftest_safeload_probe.py`（四枚恰集）。解释器基座＝C:/ProgramData/Anaconda3/python.exe。无开关随码（config 键＝阈值参数非特性开关）。闸性白纸＝三查落地＝程序性前置非机械硬闸（裁面 §七如实登记随票）。

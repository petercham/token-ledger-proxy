# RTN-TK-OPS-SAFELOAD-20261220-1-v1 · 回流件（完成型）

- 席位＝工程席（software-team-engineer）· 2026-12-20
- 票＝TK-OPS-SAFELOAD-20261220-1（维护·微档·租约 0cef97fa）＝载荷两腿全部完成
- 回流四型＝**完成**（G-SL1..5 全格在册直证＝新册 19/19 绿＋邻册回归绿）
- 解释器基座＝C:/ProgramData/Anaconda3/python.exe（全部测试跑此基座）

## 一、改动文件清单（四枚＝租约恰集内·零写域外触）

| 文件 | 型 | git hash-object |
|---|---|---|
| `gateway/safeload_probe.py` | 新（腿一·三查脚本腿） | `7e7d03263530afeb53781b28deed1eba8dd76b77` |
| `gateway/ledger_watchdog.py` | 改（腿二·连败告警腿） | `1df4017cb508ad76f34e3e92251bf71e90d8fcf7` |
| `tests/selftest_safeload_probe.py` | 新（G-SL 系钉册） | `e5716b45ce2a8dbff74289703cbc7cd5db29ebd3` |
| `tests/selftest_watchdog.py` | 随修（F-3 钉随码滚正一枚） | `6b7c1287fe0a8fb28062c746bcc7c6016a24f22b` |

git status 现读＝本票改动恰此四枚（工作区另有一枚未跟踪 `制定模块功能划分矩阵.miora`＝非本席产物＝零触如实随登）。

## 二、两腿落码口径（对裁面 §二逐件核对）

### 腿一＝`gateway/safeload_probe.py`（三臂＋总退出码闭集）

- ①锁口 bind 臂＝`lock_busy(port)` 沿 `watchdog-launcher.py` lock_busy 同形制
  （bind 成功＝空闲＝看护没跑 FAIL 具名；OSError＝占用＝在岗 PASS）；
- ②心跳尾读臂＝`logs/ledger-watchdog.log` 尾窗（64KB）`heartbeat ok` 在场＋
  年龄阈 `HEARTBEAT_MAX_AGE_S = 2×600s`（与心跳节律面值对齐注在册）；
- ③重拉链试演臂＝touch `relaunch-now.flag`→**offset 锚定**只读 touch 后新落
  字节等 `"wake flag touched -> probing now"`（`ledger_watchdog.py:1095`
  既有 wake 语义）＝历史 wake 行永不误读＝当拍活体直证；门面在岗态零扰动
  （看护环本就周期探活＝touch 只提前一拍＝只 touch 不杀不拉）。
- 具名判行三臂各一行 PASS/FAIL＋尾行汇总；退出码闭集 0＝全过／2＝任一不满足
  （归因在具名判行内）。
- 零 import ledger_watchdog／零 gateway 互 import＝自持 stdlib（沿 env_probe.py
  同族落位先例）；config 键 `watchdog_lock_port` 自读缺省 43176。
- CLI＝生产缺省全从仓根派生＋`--config/--log/--wake-timeout-s` 夹具覆位。

### 腿二＝`gateway/ledger_watchdog.py` guard_cycle 连败告警

- 新参 `fail_n`（缺省 `DEFAULT_FAIL_ALARM_N=5`）＝main() 每拍
  `read_fail_alarm_n(args.config)` 热读传入＝沿 watchdog_*_s 族制（有界
  `_bounded` 单漏斗＝缺位/坏值/越界回缺省 5＝具名归因行经
  `_cfg_fallback_notice` 既有面）；
- 计数：`states[svc]["fails"]`（setdefault 补键）＝「端口下＋冷却过＋发起重拉」
  计一（CreateProcess 层败与「拉得起但秒死」同计＝正是让两种形态可分辨的线）；
  端口见上（顶枝 `port_is_up` continue 路）清零；
- 达 N＝`GUARD ALARM: <name>:<port> relaunch failed <n> consecutive` 恰一行；
  升级复报沿 `_due` 节流先例（`GUARD_ALARM_LOG_EVERY_S=120` 同 CARD_HOLD 档）；
- **只在败路落码**＝健康路（端口见上）与顺延路（card_exclusion_block blocked
  continue 在计数之前）零新行＝反向不落码沿 LLMCOCAP 先例；
- main() 唯一改动＝guard_cycle 调用位补 fail_n 实参（＝F-3 `main` 钉
  ba73f27a→bb6fb719 随滚随修注在册）。

## 三、测试读数（全部 Anaconda3 基座）

### 先验红在册（G4PRIORRED 先例形制）

- 旧码（现 `ledger_watchdog.py` 无告警腿＋探针缺位）先跑新册：
  **RESULT: 3 passed, 16 failed**＝
  - G-SL1/G-SL2 六枚红（探针文件缺位）；
  - G-SL3 五枚红（alarm leg 缺位＝read_fail_alarm_n／fail_n 参缺位判定）；
  - G-SL4 读键臂五枚红（read_fail_alarm_n 缺位）；
  - 三枚旧码即绿＝基线直证＝G-SL4 健康路零新行格＋G-SL5 邻册两枚
    （selftest_watchdog 95/0＋p5gate 25/0）。

### 两腿完工后复跑

- `tests/selftest_safeload_probe.py`＝**19 passed, 0 failed**（G-SL1..5 全格）；
- `tests/selftest_watchdog.py`＝**95 passed, 0 failed**（随修 F-3 main 钉滚正后）；
- `tests/selftest_p5gate_samecard.py`＝**25 passed, 0 failed**（邻册零伤）；
- `tests/selftest_watch_guard_contract.py`＝**22 passed, 0 failed**
  （T4 import-node count==18 与 stdlib∪{paths} 钉＝腿二零新 import 直证）。

## 四、违例自查（两则自证）

1. **写域外零触自证**＝git status 现读改动恰四枚＝均在租约 path_globs
   （gateway/**、tests/**、.collab/returns/engineer/**）内；
   `.collab/tickets/`、`config.json`、`.collab/ledger/`、票面四字段零触
   （config 测试全用夹具文件＝temp 内自写）；零 commit、零走账。
2. **健康路零新行自证**＝G-SL4 健康路格（端口见上三拍）日志面
   `lines=0` 直证；guard_cycle 改动只在 `port_is_up==False` 败枝内落码；
   `fails` 键只进 states 内存结构＝零新账本零新文件（沿禁第二本账面）；
   探针＝只读＋一枚既有 wake flag touch＝生产日志面历史行零改。

## 五、闸性如实登记（随票·裁面 §七口径）

三查脚本落地＝**程序性前置**（主理开工窗程序确认消费脚本读数）＝非机械硬闸
＝无任何机制强制「未跑脚本禁换码」＝若要硬闸＝装配面另议（不在本票射程）。

## 六、边界与未做

- KEYSEED-1（凭据工序腿）＝另票（TK-OPS-KEYSEED-20261220-1 候排）＝本票零触；
- GATEWAY_VERSION 滚针＝不随本票顺带（写面不含 collector_proxy＝裁面 §六
  勿蹭口径在册）；
- 探针消费面（装载窗自动跑三查）＝归主理开工窗程序＝非本票载荷。

—— 工程席（柯会码）· 回执哈希链＝上表四枚 git hash-object 现值。

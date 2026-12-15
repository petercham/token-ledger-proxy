# TK-UNIGW-WDGRACE-20261215-1 施工回执 v1（工程席·回流四型＝完成）

- 票＝`.collab/tickets/TK-UNIGW-WDGRACE-20261215-1-watchdog-grace-bounded.md`（Status＝active·四臂裁定白纸＝臂1裁a／臂3裁申报保留·本席照票执行不重开裁定）
- 席位＝engineer·租约两枚现读对号（leases.jsonl :42-43）＝笔一 hash `35b18b3fe92bd435`（`gateway/ledger_watchdog.py`＋`tests/selftest_watchdog.py`）／笔二 hash `e44d271fe7314b83`（`.collab/returns/engineer/`）
- 起笔 HEAD 现读＝`6c6ba07`（票面 ANCHOR＝`1e43d12c`＝开票窗面；本席起笔时 ANCHOR 之后已有收文/开票两笔在册＝开工前工作树对两载荷文件零脏）

## §一 写集逐枚清单

| 写面 | 动作 | 落位读数 |
|---|---|---|
| `gateway/ledger_watchdog.py` | 修改（臂1＋臂2＋臂3＋臂1.5） | 见 §二 |
| `tests/selftest_watchdog.py` | 修改（臂2夹具＋臂4 A/B 重塑·C1 共写） | 见 §三 |
| `.collab/returns/engineer/TK-UNIGW-WDGRACE1-施工回执-v1.md` | 新建（本件） | — |

零触面核验＝`git status --porcelain` 除上三枚外零本席写面：`config.json`／`gateway/plugins/**`／`docs/**`／`start-*.bat`／生产日志零写（`.playwright-cli/`、`archive/config-bak/*` 两枚 untracked 系他方在册物＝本席未触）。生产面零触＝全程未杀生产进程／未滚码窗／未动 config（selftest 只动临时端口 19080/19090/19091/19120/19122 与临时锁 43976/43980/43982 族）。

## §二 watchdog 四臂落位（改后现场直读行号）

- **臂1 新分支**＝引擎守卫段 `:1179-1198`：原 `elif grace` 拒重拉臂改 `else:` 顺次判定＝子死＋端口 down（本块可达面恒等）→ `:1189-1190` 打具名行 `engine down (…) child dead: grace not applicable, {left:g}s of launch grace skipped`（串值与 000 仓 1b2036b 具名行 `grace not applicable, Ns of launch grace skipped` 对位）→ 直落 cooldown 判定（重拉腿/cooldown skip 腿语义零改动）；①`child_alive` 慢加载腿（`:1181-1185`）零回退。
- **臂1.5 横幅旁路自可见**＝启动横幅段 `:1081-1089`：`guard0` 为 ON 且 `eport0` 命中 `read_guard_services` 端口集合时打 `engine guard: legacy engine block bypassed by guard_services roster on port {eport0}`（落形＝横幅后同段现算集合＝票面授权工程席定形）。
- **臂2 告警收口**＝`_cfg_fallback_notice` `:195-221`（label/面值/值域/fallback 四要素入行＋`_CFG_WARN_HOLDER`＋`CFG_WARN_EVERY_S=300.0` 限流＝同 (label,raw) ≥300s 复打一次、组合变化即复打、首打不依赖时钟原点）；`_bounded` 两臂告警 `:226`/`:229`；`_bounded_range` 两臂告警 `:336`/`:339`；调用点归因注入＝`watchdog_interval_s`/`watchdog_relaunch_cooldown_s`（:240-243）、`engine_grace_s`（:286-287）、`guard_services[<name>].grace_s/cooldown_s/stabilize_s/wait_timeout_s`（:377-392）。越界仍返 fallback＝clamp 不采＝语义零动白纸兑现。
- **臂3 申报行**＝svc 头注 `"grace_s"` 行 `:307-311`＝改为 DECLARED ONLY 具名申报（解析＋校验在场、svc guard_cycle 不消费、双拉防护＝child_alive+cooldown、保留＝watchlist payload 兼容、补消费另票）；只动注释。
- **头注措辞对位**＝`:56-61`（`engine_grace_s` 注释改「仅我方子进程加载期静默；子死＋端口关＝grace 不适用直落 cooldown」）＋`:73-76`（`cooldown + grace` 措辞改 cooldown 承担＋grace 只静默加载期）。

## §三 selftest 落位与计数前后

- **臂4 重塑**＝原 `engine relaunch suppressed inside grace`／`after grace a single relaunch follows` 两枚缺陷行为钉退役，改 A/B 双态：
  - 用例 A `:520-560`＝杀引擎（子死＋端口 down＋grace 窗内）→ 断言 `grace not applicable` 具名行在场＋重拉在 ≤cooldown+interval（测试窗 1s+2s，预算 5.0s 含启动 slack）＋重拉引擎重新开端口（独立一枚）；
  - 用例 B `:562-607`＝慢加载 fake（`FAKE_SLOW_SERVICE` :63-78＝子活 8s 后才开端口＋独立探针口 EPORT2=19091 防与 A 段竞态）→ 断言①腿 `still loading; skip relaunch` 在场＋加载窗内重拉计数恰 +1（首发）＝慢加载保护不回退钉；
  - 集成段 `engine_grace_s` 3→8（A 态需要「杀掉→下一探针（~2s）仍在 grace 窗内」的时序窗＝票面 §二臂4.1 测试窗参数口径的工程落形，偏差白纸见 §六）。
- **臂2 单元夹具**＝`:111-115`（`wd.LOG_PATH` 重定向临时目录＝生产日志零新写验收钉）＋`:132-199` 段六枚＝301→fallback 120 语义不变钉／三要素告警行钉／同组合限流一枚钉／新组合复打钉／界内 300 负对照零告警钉／svc `cooldown_s=99999`→None＋`using default chain` 归因钉；段尾 cfg 复位防脏面外溢。
- **计数前后**＝基线 **63**（anaconda 基座口径·QA 判词现跑直证）→ 改后 **70**（63 −退役 2 ＋新增 9＝臂2 六枚＋臂4 三枚）＝现跑读数。

## §四 自验读数（完工门）

| # | 命令口径 | 读数 | 判定 |
|---|---|---|---|
| G-W4 | `C:\ProgramData\anaconda3\python.exe tests/selftest_watchdog.py` | `RESULT: 70 passed, 0 failed`·exit 0 | 绿·全册零红＝基线不回归＋新例全绿 |
| G-W1 直证 | 同跑日志面 | `engine down (basalt:19090) child dead: grace not applicable, 5.453s of launch grace skipped` → 同周期 `ENGINE DOWN … -> relaunch` → `engine relaunch issued`（16:15:08 一对）；B 态 `our child pid=6648 is alive and still loading; skip relaunch`（16:15:13）＋8s 加载窗计数仅 +1 | 绿·A/B 双态具名行在场 |
| G-W2 直证 | 同跑单元段 | `config out of range: engine_grace_s=301 outside [1,300]; using fallback 120`＋限流 lines=1＋非数值臂新行＋界内零告警＋`guard_services[arm2-svc].cooldown_s=99999 … using default chain` | 绿·三要素入行＋限流在场 |
| 回归 | `C:\ProgramData\anaconda3\python.exe tests/selftest_proxy.py` | `94/94 PASS`·exit 0 | 绿·proxy 面零波及 |
| G-W3 | `git status --porcelain` | config.json／plugin_declaration.json 零改动 | 绿·行为零变＋只注释面 |

注＝.venv 桩口径 relaxed pid 一枚红沿册＝已知非回归不作判据（票面 §四白纸）；G-W1 生产侧格与 G-W5 横幅换代窗格归看护换代窗（主理排程·本席生产面零触）。

## §五 claim 登记表引用申报

本回执零引用 claim 登记表（主张出处＝仓内现码现读＋票面白纸＋自验现跑输出）＝投递前对账槽行不适用＝如实申报（沿票 §claim 面同口径）。

## §六 偏差白纸

1. 票面 §二臂2.3「复用 `_due` 形制＋模块级 holder」＝本席落形为**独立** `_CFG_WARN_HOLDER`＋自带限流判定（首打不依赖 `holder.get(slot, 0.0)` 与 `time.monotonic()` 大原点值的组合＝Windows 下 monotonic 非零起点会吞首告警——`_due` 原形制在「进程启动即热读 config」场景有时序险；语义面值（300s 限流＋组合变化即复打）不变＝形制偏差照登）。
2. 臂1 具名行前缀补 `engine down (…) child dead:` 上下文段＝票面形如串值 `grace not applicable, {left:g}s of launch grace skipped` 逐字在场（grep 可对照 000 仓）＝前后缀为日志可归因需要。
3. 臂4 集成段 `engine_grace_s` 3→8＋A 态等待预算 2.6s→5.0s＋case B 前新增「等 A 重拉 pid 落盘」腿＝测试时序窗为 A/B 双态新语义重排（票面「测试窗参数 1s+2s」口径保持＝cooldown+interval 不变）；两枚退役例的断言强度（计数恰==1/==2）换成增量计数口径＝防他段合法重拉污染（现跑直证）。
4. 本窗两次文件读取遭用户侧拒绝共享（selftest 旧 :120-380 段、watchdog 旧 :350-500 段内容未见）＝施工未依赖未读面（四臂落点均在已读面内＋改后全册绿＋proxy 回归绿＝波及面以现跑直证兜底）；照登不隐。
5. 票面 G-W4 分母口径「63±2 量级」＝实际 70（+7 净增＝新增 9 −退役 2）＝超出 ±2 但票面同时钉「全绿零新增红」＝以现跑全绿为准，分母偏差照登。

## §七 纪律自证

- commit 一笔（subject 带票号 trailer 沿册形制）＝两载荷文件＋本回执；未 push（冻结归主理）。
- 只写租约两域三文件＝watchdog／selftest／returns/engineer 回执；票面四字段零触；账本零手改。
- 回流四型＝**完成**（本件即回流件）。

（回执完·回流四型＝完成）

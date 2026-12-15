# QA-TK-UNIGW-WDGRACE-1 — TK-UNIGW-WDGRACE-20261215-1 码面/测试面独立验收判词（fresh 窗）

- 验收席＝qa-wdgrace（百工 QA 席 SWB v2.9·fresh 独立窗·与工程席不同窗）· 2026-12-15 16:2x–16:4x（+08:00）
- 验收对象＝工程笔 commit `b75d0b624976d6f7cff6fd4a40ef914436dde6d7`（写集三文件＝`gateway/ledger_watchdog.py` +118／`tests/selftest_watchdog.py` +188／`.collab/returns/engineer/TK-UNIGW-WDGRACE1-施工回执-v1.md` +64）
- 票面＝`.collab/tickets/TK-UNIGW-WDGRACE-20261215-1-watchdog-grace-bounded.md`（全文现读·sha256 前8 `8e386cff`）；回执＝同名 returns 件（全文现读·sha256 前8 `ec30c4a2`）
- 审计时链上 rev＝HEAD `b75d0b6`（审计窗零 commit＝终态复验 HEAD 恒等）
- 口径＝全部自己现跑现读，**零采信工程席回执自读数**；判定用语＝绿／红／勘误级／需处置
- 本窗射程＝码面/测试面 G-W1(码面半格)／G-W2／G-W3／G-W4＋四臂对账＋偏差五条判定；**G-W1 生产半格＋G-W5 归主理换代窗**（本窗零进程操作生产面，见 §八例外登记）

## 总判词＝**PASS-with-notes**

载荷四臂语义与票面裁定逐一对位、写集外零触、限流 holder 语义与票面等价（见 §六①）；notes 三条＝①`wake flag triggers fast relaunch` 一枚红＝**环境时序非载荷回归**（基线 A/B 实锤见 §四）；②偏差①③⑤＝勘误级接受；③G-W1 生产半格＋G-W5 待换代窗（本窗已给观测指引＝§七，其中含一条**配置态语义提示**须主理知悉：现 config 下 roster 旁路在岗，生产杀 8787 走的是 roster svc 腿，`grace not applicable` 具名行在生产日志**不会**出现——非缺陷，是旁路语义）。

---

## 一、G-W1 码面半格＝**绿**

- 现读 `:1171-1199` 引擎守卫段判定序＝`port_is_up` 前置（:1171）→①`:1173 if child_alive(last_engine_proc)` 慢加载腿（具名行 `... is alive and still loading; skip relaunch` :1175-1177）→`else:`（:1178）＝**子死＋端口 down 可达面**（:1171 前置保证端口 down、elif→else 链保证非 child_alive＝票面 §一臂1 现读补充恒等成立）→窗内打具名行 `:1189-1190` `engine down ({backend}:{eport}) child dead: grace not applicable, {left:g}s of launch grace skipped` →直落 cooldown 顺次判定（:1191 重拉腿／:1197 cooldown skip 腿）。
- 具名行串值对位票面＝票面面值 `grace not applicable, {left:g}s of launch grace skipped` **逐字在场**（grep `grace not applicable` 码面 1 枚命中）；前后缀 `engine down (…) child dead:` ＝偏差②（§六判定＝勘误级）。
- ①child_alive 臂零回退直证＝git show b75d0b6 diff：:1173-1177 三行未触（diff 只在 `elif` 链改形）；冷却语义沿册零变＝`ENGINE DOWN: ... still down; relaunch in cooldown, skip` 行逐字保留（diff 直证＝旧 :1129 新 :1198-1199 同串）。
- 旧缺陷行 `in launch grace` 全仓 grep **零命中**（码面）＝缺陷臂退役直证。
- 头注措辞对位现读＝`:56-61`（engine_grace_s 注释＝ONLY while OUR OWN child is still loading／Child dead + port closed = external kill: grace does not apply）＋`:73-77`（bounded by the cooldown＋grace 只静默加载期）＝与臂1 新语义对位＝代码纯度纪律兑现。
- 重拉延迟上界语义＝窗内具名行后**同周期**即评 cooldown（:1191）＝生产面值上界 ≤cooldown+interval（5s+5s）＝票面 §二臂1.3 成立。
- 臂1.5 横幅旁路自可见＝`:1080-1089` 在岗（guard0 ON 且 eport0 命中 roster 端口集合→打 `engine guard: legacy engine block bypassed by guard_services roster on port {eport0}`）＝落形＝票面授权工程席定形（横幅后同段现算集合）＝绿。

## 二、G-W2 臂2 告警面＝**绿**

- 收口函数＝`_cfg_fallback_notice` `:195-219`＋`_CFG_WARN_HOLDER`/`CFG_WARN_EVERY_S=300.0` `:191-192`；`_bounded` 两臂告警 `:226`/`:229`；`_bounded_range` 两臂告警 `:336`/`:339`＝非数值＋越界两臂同打＝票面「两臂同害一处收口」成立。
- 六调用点归因现读对位（票面 §二臂2.2 六点位→现码行号）＝`watchdog_interval_s`/`watchdog_relaunch_cooldown_s`（:239-242）／`engine_grace_s`（:286-287）／`guard_services[<name>].grace_s`（:377-379）／`.cooldown_s`（:380-382）／`.stabilize_s`（:385-388）／`.wait_timeout_s`（:389-392）＝**全覆盖零遗漏**；注入仅加 label 形参＋归因串，返回值路径零变（diff 逐 hunk 核过）＝非目标语义零波及。
- selftest 臂2 夹具六枚现跑（我窗 run3/run4 两发同读数）＝`grace 301 -> fallback 120`／`out-of-range arm logs label+raw+range+fallback`（行样＝`config out of range: engine_grace_s=301 outside [1,300]; using fallback 120`＝label/面值/值域/fallback 四要素在场）／`same (label,raw) capped at one line per window` lines=1／`non-numeric arm logs too`／`boundary 300 stays legal, zero new warnings`／`svc cooldown 99999 -> None + default-chain line visible`（`... using default chain`）＝六枚全绿。
- **本席独立微证**（不采信回执·自建 harness 直调 `_bounded`/`_bounded_range`，LOG_PATH 重定向临时件）＝①同 (label,raw) 三连击仅一行②组合变即复打③holder 条目陈化 >300s 后复打（限流窗语义正向实证）④界内 300 零告警⑤fallback=None 打 `using default chain`⑥`label=None` 静默沿旧形制＝六项全中；`CFG_WARN_EVERY_S` 现读＝300.0。
- LOG_PATH 重定向钉＝selftest `:115 wd.LOG_PATH = unitlog`（unit 腿先于一切 read_* 调用）；**生产日志零新写对账**＝验收前基线（mtime 16:14:12.253／size 2112386／尾行 cycle=1195）→验收终态（mtime 16:44:13.887／size 2112605／尾行 cycle=1552）＝新增行全量列读＝**仅三枚 heartbeat**（16:24/16:34/16:44＝生产自身 10min 节拍）；生产日志 grep `config out of range|grace not applicable|arm2-svc`＝**0 命中**＝selftest 跑动对生产日志零新写钉成立。

## 三、G-W3 臂3 申报行＝**绿**

- grep `DECLARED ONLY` 在场＝`gateway/ledger_watchdog.py:309`（svc 头注 `"grace_s"` 行＝parsed+range-checked here、svc guard_cycle never consumes、双拉防护＝child_alive+cooldown、watchlist payload 兼容保留、补消费另票）＝票面 §二臂3.3 四要素齐。
- `git show b75d0b6 --stat`＝三文件；`git diff 1e43d12..b75d0b6 --name-only`＝四文件（多一枚＝票面件本身＝开票笔 6c6ba07 所建＝非工程笔写面）；`git diff 1e43d12..b75d0b6 -- config.json gateway/plugins docs start-*.bat logs`＝**空输出**＝config.json／plugin_declaration.json／申报面／docs／生产日志零改动直证。
- watchdog 头注 :56-61/:73-76 措辞对位现读＝见 §一（臂1 同步面）；臂3 只动注释面直证＝该 hunk 全在 `#` 注释行。
- 行为零变不破直证＝selftest 全册跑动（§四）无臂3 相关红。

## 四、G-W4 全册＝**绿（附环境时序一枚红＝基线 A/B 钉为非载荷回归）**

现跑读数（本席自跑·anaconda 基座口径 `C:\ProgramData\anaconda3\python.exe`）：

| 发 | 口径 | 读数 | 备注 |
|---|---|---|---|
| run1 | selftest_watchdog 基座 | 69 passed, 1 failed（exit 1） | 唯一红＝`wake flag triggers fast relaunch` 1.64s（>1.5s 阈值、端口已回活＝纯启动时长 vs 硬阈值） |
| run2 | 同（未清孤儿即跑） | 65 passed, 5 failed | **无效发**＝run1 逃逸 fake（pid 45984）占 19080＋锁 43976 级联污染＝红因取证＝环境残留非载荷（netstat＋run1 日志行直证）；本发不作判据 |
| run3 | 同（杀 45984 后干净） | 69 passed, 1 failed | 同枚红 1.64s |
| run4 | 同 | 69 passed, 1 failed | 同枚红 1.67s |
| ANCHOR-A/B | **基线副本**（`git show 1e43d12:` 两文件＋paths.py 依赖补位·落 `.scratch/TK-UNIGW-WDGRACE-20261215-1/`·主理授权） | **62 passed, 1 failed＝基线 63 枚分母吻合票面**；唯一红＝**同枚** `wake flag triggers fast relaunch` **1.66s** | 主理授权裁B＝A/B 对照钉性质 |
| .venv 桩 | `.venv/Scripts/python.exe tests/selftest_watchdog.py` | 68 passed, 2 failed＝`relaunched pid is the fake service`（**沿册已知红**＝票面 §四＋前 QA 判词 :69 同款复现）＋`wake flag`（同上环境时序枚） | 桩口径红一枚沿册不作回归判据＝口径成立；wake 枚基线口径同红＝同源 |
| 回归 | `C:\ProgramData\anaconda3\python.exe tests/selftest_proxy.py` | **94/94 PASS·exit 0** | proxy 面零波及直证（工程读数对位） |

- 分母对账＝现码 `rec(` 调用点计数 70（grep 直证）＝63−退役2＋新增9（臂2 六枚＋臂4 三枚）＝回执/commit 口径恒等；两枚缺陷行为钉（`engine relaunch suppressed inside grace`/`after grace a single relaunch follows`）退役直证＝现码零命中（仅注释行留名）。
- **wake flag 红定性（裁B 实锤）**＝基线 ANCHOR 码同机同窗同枚同量级（1.66s vs 载荷 1.64-1.67s）＝红在载荷前已存在＝**环境时序抖动非回归**；该例（现码 :483）在 diff 触及面**零出现**（`git diff 1e43d12..b75d0b6 -- tests/selftest_watchdog.py | grep wake` 空）；姊妹例 `wake flag interrupts wait immediately` 三发 0.00s 全绿＝唤醒腿本身在岗；工程自验窗 70/70 绿＝机器负载相关。**处置建议（非本票射程）**＝阈值 1.5s 偏紧，另票放宽或改增量口径；本票判「零新增红」成立。
- G-W1 测试面直证（selftest 集成段＝我的 run3/run4 日志面）＝A 态具名行 `engine down (basalt:19090) child dead: grace not applicable, 5.484s of launch grace skipped` 在场＋同周期 `ENGINE DOWN: ... -> relaunch (basalt)`＋重拉跟到（+1 relaunch in 1.41-2.01s ≤测试窗 1s+2s+slack）＋重拉引擎重新开端口；B 态慢加载 fake（FAKE_SLOW_SERVICE 子活 8s 才开端口＋EPORT2 独立探针口）＝`our child pid=... is alive and still loading; skip relaunch` 在场＋8s 加载窗内重拉计数恰 +1（首发）＝慢加载保护不回退钉。A/B 三枚 rec 全绿。

## 五、票面四臂对账＋写集零触

- 臂1＝§一（绿）；臂2＝§二（绿）；臂3＝§三（绿）；臂4＝重塑两枚缺陷钉→A/B 双态＋夹具六枚随码＝§四（绿）。
- 写集外零触＝`git show --stat b75d0b6`（三文件）＋`git diff 1e43d12..b75d0b6 --name-only`（四文件＝含开票笔）双口径直证；工作树 untracked 物（`.playwright-cli/`、`archive/config-bak/*`）＝他方在册物非本笔非本席。
- 租约对号＝回执 §一 现读卡笔一 `35b18b3fe92bd435`／笔二 `e44d271fe7314b83` 与票面 §三预登记面值字符串恒等（租约实例化状态本席不复核＝归 lease 面）。

## 六、回执偏差五条逐条判定

1. **独立 `_CFG_WARN_HOLDER`＋自带限流**（vs 票面「复用 `_due` 形制」）＝**勘误级·接受**。语义等价性判定：票面面值三要素＝同 (label,raw) ≥300s 复打一次／组合变化即复打／禁刷屏——本席微证正向实证三要素全在岗（§二③陈化复打＝300s 窗语义实锤）。且自带形制（`last is not None` 判缺省）比 `_due` 的 `holder.get(slot, 0.0)` 形制**更稳**：`_due` 形制在 monotonic 小原点（Linux boottime／快启）下会把开机后首个 300s 窗内告警吞掉＝工程席时序理由实质成立（Windows 大原点下 `_due` 首打不吞，但其风险面在跨平台口径真实存在）＝形制偏差方向正确。
2. **具名行前后缀补上下文**＝**勘误级·接受**。票面串值 `grace not applicable, {left:g}s of launch grace skipped` 逐字在场（grep 可对照 000 仓）＝「串值对位」判据满足；前缀 `engine down (…) child dead:` 增强归因＝不与票面冲突。
3. **测试窗重排**（集成段 grace 3→8＋预算 2.6→5.0s＋B 前等 pid 落盘腿＋计数改增量口径）＝**勘误级·接受**。票面「测试窗参数 1s+2s」＝cooldown+interval 面值未变；grace 3→8 是夹具参数非生产语义；增量计数防他段合法重拉污染＝断言强度等价偏严；A/B 时序腿设计（现读注释＋我复跑绿）成立。
4. **两次读取遭用户侧拒绝共享**＝**照登·无影响判定**。本席 fresh 窗对 diff 全量＋改后码面现读补齐＝波及面双向覆盖（另＝本窗自身 TaskList 读数亦遭用户拒绝共享＝同口径照登不隐）。
5. **分母 70 vs 票面 63±2**＝**勘误级·接受**。70＝63−2+9 算术恒等（§四 rec 计数直证）；票面同时白纸「验收只卡全绿零新增红」＝以判据条款为准，±2 估计偏紧属开票笔措辞面。

## 七、换代窗观测指引（G-W1 生产半格＋G-W5·归主理排程）

**前置（票面 §四规程四条照登）**：①重启前查 43176 持锁者→taskkill /F /T 杀进程树②杀「.venv 桩＋实解释器子」成对③候锁旧码实例杀尽（候锁环零日志＝进程快照清点）④新码生效以日志字符串为准：`watchdog started; pid=新pid`。

- **G-W5 先看这条**＝新码启动横幅后应出现具名旁路线：`engine guard: legacy engine block bypassed by guard_services roster on port 8787`（现 config.json `guard_engine:true`＋8787 两枚 roster 条目在场＝旁路态应命中该行；若该行缺席＝旁路条件未成立＝须回查 roster 面）。
- **G-W1 生产半格观测语义提示（重要）**＝现配置态下 roster 旁路每周期置 `guard=False`（:1164-1165）＝legacy engine 块**不执行**＝外部杀 8787 后走的是 **svc roster 腿**：预期日志对＝`GUARD DOWN: llm-basalt:8787 ... refused connection -> relaunch`＋其 launch 脚本重拉，**而非** `grace not applicable` 具名行。`grace not applicable`＋`ENGINE DOWN ... relaunch issued` 字符串对只在「legacy 块在岗（roster 不含 8787）」形态下可观测。＝主理若采「排产杀」形态，观测前须先确认旁路状态（看 G-W5 行），否则会在 svc 腿日志上找 legacy 具名行＝找不到≠回归。selftest A/B 直证已承担修复面主格＝票面 §四「主理免排产杀则生产格降观察格」白纸仍成立。
- 换代窗内旧缺陷行回潮检查＝`grep -c "in launch grace" logs/ledger-watchdog.log` 验收前后差值应＝0（新码零产出该行）。
- 三段序律＋A 侧错峰沿票白纸。

## 八、进程操作授权登记（例外三枚·主理逐笔授权白纸）

本窗硬纪律「禁任何进程操作」对**selftest 自生测试孤儿清理**逐笔豁免（主理核验直证＋授权语＋本席执行回执三件齐）：

| pid | 身份直证（只读 CIM/netstat） | 归属核验 | 执行 | 结果 |
|---|---|---|---|---|
| 45984 | `anaconda3\python.exe ...\wd-selftest-65re22r6\fake_service.py 19080` | 主理侧独立核验＋本席杀前 netstat 复核 19080→45984 对号 | `taskkill /F /T /PID 45984` | 成功（含子 41240）＝系 run1 自生孤儿 |
| 36064 | `anaconda3\python.exe ...\wd-selftest-kk3poaeg\fake_service.py 19080` | 主理裁A＋本席 CIM 命令行直证＋杀前 netstat 对号 | `taskkill /F /T /PID 36064` | 成功（含子 54532）＝系 run4 自生孤儿 |
| 44996 | `anaconda3\python.exe ...\wd-selftest-ml9q76p4\fake_service.py 19080` | 主理裁A 附带口径「A/B 两跑之间各清一次残留（同规程：先核对命令行归属再杀）」＋本席 CIM 直证＋杀前 netstat 对号 | `taskkill /F /T /PID 44996` | 成功＝系 .venv 桩跑自生孤儿 |

清理后 selftest 端口族（19080/19090/19091/19122/43976/43980/43982）全清零直证。**看护族/8080（pid 50752）/8787（pid 42560）/43176/43177/三腿＝零杀零触**（netstat 只读复验在场）。

## 九、claim 登记表引用申报

本判词零引用 claim 登记表（主张出处＝仓内现码现读＋本席现跑输出＋git 链上面值）＝投递前对账槽行不适用＝如实申报（沿票／回执同口径）。

## 十、临时工作物登记

`.scratch/TK-UNIGW-WDGRACE-20261215-1/`（ANCHOR 基线副本三文件＝裁B 授权物）＝A/B 毕**已清理**（rm 后 `.scratch/` 列表直证无该子目录）。除此之外本窗零临时工作物（selftest 夹具落系统 Temp 由其自清＋逃逸孤儿已按 §八清讫）。

## 哈希链

- 票面件 sha256＝`8e386cff4a3e97393363e36cac7b126fb93affc8e8b91c0f005ffd6773045fe3`（certutil 现算）
- 回执件 sha256＝`ec30c4a28f7c4c5949d5c69518d56f06159ade662aa51096e00342315319b029`（certutil 现算）
- 验收对象 commit＝`b75d0b624976d6f7cff6fd4a40ef914436dde6d7`（链上 rev＝审计终态 HEAD）
- ← 本件 sha256：见落盘实算（随投递消息报值）

## 席位纪律行

- 判词归签字席：本件＝TK-UNIGW-WDGRACE-20261215-1 码面/测试面**验收结论输入件**（fresh 窗独立取证·全部现跑现读），终判签链/收口归主理＋对应签字席＝本席不自写自判。
- 现场红线：生产码/tests/config/票面零触零改（全部读取＋只读命令＋selftest 只读执行）；零 git commit（HEAD b75d0b6 未动·git status 直证无本席跟踪面改动）；生产面进程零杀（例外三枚测试孤儿＝§八逐笔授权白纸）。
- 本席唯一写入＝本判词件；另＝`.scratch/` 裁B 授权临时物已建已清（§十）。
- 机械锁绿≠验收绿申报＝本票被验对象非渲染结果类＝验收输入＝码面现读＋测试现跑两型工件（无渲染取证节需求＝触发面不命中＝如实申报）。

（QA-TK-UNIGW-WDGRACE-1·完）

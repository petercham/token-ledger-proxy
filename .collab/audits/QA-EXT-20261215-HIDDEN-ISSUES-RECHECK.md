# QA-EXT-20261215-HIDDEN-ISSUES-RECHECK — 外部移交件八项独立审计复验判词

- 审计席＝qa-handoff-recheck（fresh 独立窗·百工 QA 席 SWB v2.9）·日期＝20261215 15:2x（+08:00）
- 来件指认＝.collab/inbox/EXT-2026-12-15-GW-HIDDEN-ISSUES-HANDOFF-002.md（000 终端移交·网关隐藏问题族八项对照自检清单）
  - 本席 certutil 现算 SHA256＝`d8fecf3898ab7a11da617b48ca8a391588de1d9c5e2b558fbecd6b35aac92a99`＝与收文登记册载前缀 `d8fecf38` 吻合＝来件完整性自证通过
  - 收文登记件＝.collab/ledger/intk-20261215-000-handoff-hidden-issues.md（其内主理自查表只读对照·**不作本席输入依据**，本席全部判定为现场现读自证）
- 审计时链上 rev＝git HEAD `dd2a6332a2c84991845f92fae68390fd8afd97b0`（inbox 副本当时为未跟踪态＝如实登记）
- 审计口径＝逐项现场现读（文件+行号／命令输出摘录）·零凭记忆·零采信主理自查；本席零触生产码/tests 内容/config，零 git commit（主理冻结在岗）
- 判定用语五档＝命中／免疫／未现形／不适用／潜在命中＋风险级（P1/P2/P3）

---

## 一、八项逐条判词

### 1. grace 静默期误杀「外部杀」重拉 — **潜在命中（码面命中·运行面被旁路）·P2**

**码面（缺陷形制在场·修复未合入）**：
- 现读 gateway/ledger_watchdog.py 引擎守卫段判定序＝①:1114 `if child_alive(last_engine_proc)` →②:1119 `elif last_engine_launch is not None and now - last_engine_launch < grace:`（:1120-1122 打 `in launch grace, Ns left; skip relaunch`）→③:1123 cooldown 段。与来件 §一 缺陷判定序逐字同构：②不区分 grace 窗内端口关闭成因，外部杀（壳退出 child_alive=False）落②即拒重拉。
- 全仓 grep `grace not applicable` **零命中**＝来件所述修复形制（commit 1b2036b 分支具名行）未合入本仓。
- 历史实锤：logs/ledger-watchdog.log `in launch grace` 共 **329 行**（按日期分布 11-22×2／11-23×240／11-24×87），最近出现 **2026-11-24 01:28:09**（行 2726；行 2719-2726 连续八帧形态实录）。

**运行面（当前被 roster 旁路＝本席与主理自查的关键分歧点）**：
- :1105-1106 每周期核：`if guard and ecmd and eport in {x["port"] for x in read_guard_services(args.config)}: guard = False`——guard_services 现载 8787 条目（config.json：llm-basalt:8787 enabled=1、llm-strata:8787 enabled=0；:1105 端口集合不过滤 enabled，两枚均计入）＝**legacy engine 块每周期被置 OFF**，:1119 grace 分支当前不被执行。
- 引擎 8787 现由 svc 侧看护：guard_cycle（:658-777）判定序＝:745 child_alive → :763 cooldown（llm-basalt cooldown_s=30），**零 grace 分支**（grep 全文件 grace 消费面仅 :1119-1122 engine 块）。实机旁证：当日 14:06:11 comfy-A/B/V6 三腿 down → 同秒 `relaunch issued`（行 19216-19221），svc 族无 grace 卡滞。
- 启动横幅误导（观测面小疵）：行 19231 打 `engine guard ON ... grace=300s`，而 roster 旁路在其后每周期生效——横幅不反映旁路。

**风险实质**：缺陷码作为 live fallback 留在树内——一旦 guard_services 中 8787 条目被删/改名/校验失败丢弃（_validate_guard_item 丢单条目形制），legacy 块即复活并以 grace=300s 执行＝外部杀后重拉延迟上界 ≤300s。当前窗口被 roster 形制遮蔽≠码面已修。

**与主理自查分歧登记**：主理表判「命中（engine 段）」；本席判「潜在命中」——engine 段码面命中成立，但当日运行面被 :1105-1106 旁路，「8787 被外部杀重拉上界 300s」的现势断言在现行 config 下不成立（现势上界≈cooldown 30s+interval 5s 经 svc 侧）。

### 2. 值域函数越界静默回退 — **命中（同形·双函数·零告警）·P2**

- `_bounded`（engine 侧）:185-192：`if not MIN_S <= v <= MAX_S: return fallback`——越界返 fallback **非 clamp**；MIN_S=1.0／MAX_S=300.0（:107-108）；DEFAULT_ENGINE_GRACE_S=120.0（:208）。函数体零日志行＝完全静默。
- `_bounded_range`（svc 侧）:286-293：`if not lo <= v <= hi: return fallback`——同款形制；svc grace_s 解析于 :329-330（区间 [1.0, MAX_SVC_S=3600.0]，:283），cooldown 越界 fallback=None→回落全局 cooldown 同样静默（:331-332）。
- 运行副本面值现读＋生效自证：config.json `engine_grace_s=300`＝**恰坐 [1,300] 上界（含界合法）**；日志行 19231 `grace=300s`＝该面值确被执行面读取——**写 301 即静默掉回 120**＝边界一格之外语义跳变（静默期骤减＝朝双实例方向），运维按面值推断必失准。
- 插件申报条目现读：gateway/plugins/comfy_split/plugin_declaration.json :73 `grace_s: 600`／:93、:113 `grace_s: 300`＝走 svc 值域 [1,3600] 合法存活；申报校验面 plugin_declaration.py :209-211 同区间（该面越界出 errors 列表＝非静默，与 config 面静默形成对照）。
- 现值无已被吞现例（本席核 config 全部 grace/cooldown/interval/stabilize/wait_timeout 面值均在各自值域）——命中面＝形制在场＋零告警，不在场现例如实登记为「未现形」。
- **叠加发现（独立于来件）**：`svc["grace_s"]` 消费面 grep **零命中**＝svc 侧 grace_s 只解析不消费＝**死参数**（watchlist 移交面 comfy_gateway.py :4605 注释自称「看门狗节拍交接面」，实际本仓 svc 执行面不消费）＝比「越界静默」更深的语义漂移：配置人写合法值也无效。两值域（[1,300] vs [1,3600]）分属两函数＝改配置人不知条目走哪条值域。

### 3. 未杀持锁者→新码不生效（lock-wait 重启规程） — **架构面命中·实例治理面未现形·P3**

- lock-wait 架构在场：:1007 `deadline = time.monotonic() + max(0.0, args.lock_wait)`，:1009-1021 候锁循环（bind 失败→sleep 0.25 重试至 deadline→`duplicate launch rejected` 退场）；`--lock-wait` 缺省 0.0。候锁实例挂起期零日志＝不可观测面（与来件 §四 口径一致）。
- 当日（14:33 看护换代）新码被生产执行的字符串铁证（本席现读）：
  - 行 19230 `[14:33:45] watchdog started; pid=39148; ... lock=43176`；
  - 行 19233 `proxy relaunch route: via its launch script (proxy_launch)`；
  - 行 19235 `[14:33:46] relaunch issued: pid=51760 cmd=['C:\\WINDOWS\\system32\\cmd.exe', '/c', 'C:\\Work\\Projects\\token-ledger-proxy\\start-proxy.bat', '--no-pause']`——与 config.json `proxy_launch` 现值**逐字一致**（本席现读两面值对勘）＝新实例的 config 读取面＋重拉路由确被生产进程执行；（如实注：该铁证证明 cmd 数组面值被执行，不直接证明 bat 内容本身＝bat 内容真值沿 git 面）。
  - 持锁延续：行 19236-19240 心跳 cycle 119→239→359→479 递增＝同一实例持续在环。
  - 当日反面对照在场：行 19162 `duplicate launch rejected (lock 43176 busy) ... pid=17544`（06:34:13）＝锁闸本身在岗工作。
- 规程四条（来件 §三）本仓**无文档落位**：grep docs/ `持锁|lock-wait|重启规程` 零命中＝规程风险面命中（下一次换代若只启新不杀持锁者，本仓同样中招），实例治理面当日未现形。

### 4. 多实例残留＋候锁抢锁 — **未现形·P3**

- 锁持有：Get-NetTCPConnection 43176 → `127.0.0.1 43176 Bound 39148`＝单持有者。
- 看护族现数（Get-CimInstance 命令行过滤 ledger_watchdog）＝**仅两枚成对**：28632（.venv 桩，ParentProcessId=48948）→ 39148（真解释器 `C:\ProgramData\anaconda3\python.exe`，ParentProcessId=28632），同 CreationDate 14:33:45＝桩+主父子对＝锁由 39148 持＝与行 19230 pid 自洽。
- 候锁孤儿：进程面零其他 ledger_watchdog 进程＝零孤儿（候锁无日志不可证历史，进程快照证现势）。
- 挂账沿登：.venv 桩+主双谱系＝WDDEDUP D-1 在册候裁，本席不重复立案只指不搬。

### 5. relaunch 壳悬挂语义 — **免疫（同形设计语义·零误改痕迹）·P3**

- launch_guarded（:584-635）：windowed 臂 `CREATE_NEW_CONSOLE | CREATE_NEW_PROCESS_GROUP`（:620-621），windowless 臂 `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP`（:612-613，附 2026-12-15 实测注：DETACHED 会断孙进程 std 继承故弃）；child_alive（:637-647）poll 的正是该 cmd 壳。
- `_DETACHED_PROCESS`（:113）**仅定义零消费**（creationflags 四处消费点 :612/:620/:870/:899 均非 DETACHED）＝无任何分离语义被误加的痕迹。
- start-proxy.bat 现读：前台直跑 `"%PY%" gateway\collector_proxy.py ...`＋`--no-pause` 分支 `exit /b`＝壳随服务生命周期悬挂＝「关掉＝断服务」开关语义（bat 标题行自述同款）。与来件 §五 定性一致＝设计语义非缺陷。

### 6. 测试解释器口径敏感 — **命中（本席现跑复现）·P3**

- tests/selftest_watchdog.py 在岗；.venv 桩谱系在场（pyvenv.cfg：home=C:\ProgramData\anaconda3，trampoline 形制）。
- 本席双口径现跑读数（同机同刻）：
  - 基座解释器 `C:\ProgramData\anaconda3\python.exe tests/selftest_watchdog.py` → **RESULT: 63 passed, 0 failed**；
  - .venv 桩 `C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe tests/selftest_watchdog.py` → **RESULT: 62 passed, 1 failed，FAILED: relaunched pid is the fake service**＝与来件 §六 pid 断言必红形制完全同款复现（桩 Popen 派生真解释器子进程致 issued pid≠假服务 pid）。
- 本仓例数 63 枚（≠来件仓 52 枚＝两仓谱系不同＝如实登记不混称）。

### 7. 日志时间戳显示层损坏 — **未现形·P3**

- 本仓 logs/ledger-watchdog.log 字节面直证（python rb 读尾段 repr）：`b"...[2026-12-15 14:43:46] heartbeat ok...\r\n...[2026-12-15 15:24:01] heartbeat ok: probe 8080 up, guards=4, cycle=598\r\n"`＝日期数字节面现形正常。
- 节律自洽反证：心跳行间隔 ≈600s（14:43:46/14:53:51/15:03:56/15:14:01/15:24:01）＋cycle 计数 119→239→359→479→598 等差递增＋取数时刻 `date`＝Dec 15 15:23 与末行 15:24:01 自洽＋stat mtime=15:14:01 恒新。来件 §七 显示层异常形在本仓未现形。

### 8. 换件窗目标文件占用 — **不适用（形制不匹配）·P3**

- 本仓生产载荷＝python/bat 文本面（git tracked 覆盖零占用）；仓内无在岗 exe 热换场景（引擎 exe 谱系居仓外 C:\Work\LLM\Basalt\runtime\ 等，归各自包管理路径，非本仓换件面）。来件 §八 杀进程→覆盖兜底形制在本仓无对应目标。

---

## 二、处置建议（立票射程＋窗口约束）

**建议立票（合并一枚薄票）**：
- **#1＋#2 同文件（gateway/ledger_watchdog.py）合并一枚薄票**（射程建议）：
  1. engine 块 grace 判定补「子进程已死＋端口 down→grace 不适用」具名分支（照来件修复形制移植），**或**主理裁决废弃 legacy engine 块（roster 旁路已常态化运行＝删除 legacy 块＋启动横幅改打真实生效路由＝二选一，射程内含此决策点）；
  2. `_bounded`/`_bounded_range` 越界→具名告警行（clamp-vs-fallback 语义沿来件候裁口径＝本票先补告警不先改语义）；
  3. svc grace_s 死参数处置（消费 or 摘除 or 文档行注明不消费＝三选一入票）；
  4. selftest 扩双态用例 A/B（子死＋grace 窗内→即重拉／子活＋grace 窗内→skip）。
  - 窗口约束＝看护换代窗（按 §一.3 规程四条：先查持锁者→杀桩+主成对→杀尽候锁→以日志字符串证据验收新码）＋A 侧联调期错峰。
- **#3＋#6 文档杂项随批（收口窗）**：运行文档补「重启规程四条」＋「selftest 须基座解释器（anaconda）现跑，.venv 桩口径必红一枚属已知非回归」两行；docs/ 现零落位＝本席实读坐实。
**不立票**：#4（现盘干净·候锁不可观测面沿登）／#5（设计语义防误改＝文档行可并入杂项批：「勿给启动 bat 加 start/分离语义——破坏 child_alive 信号」）／#7（未现形）／#8（不适用）。

**与主理自查判词的分歧清单（供裁）**：#1 本席判「潜在命中」非「命中」（roster 旁路运行面证据在上）；#6 本席判「命中」非「潜在命中」（双口径现跑复现）；#2 本席新增「grace_s svc 侧死参数」发现（来件与主理表均未含）。

---

## 三、席位纪律行

- 判词归签字席：本件为外部移交件八项对照的**审计结论输入件**（fresh 窗独立取证），终判/立票归主理裁＋票面签链；本席不自写自判。
- 现场红线：生产码/tests 内容/config 零触零改（selftest 为只读执行＝跑动不改动，夹具落系统临时目录自动清理）；看护/8080/三腿/8787 零杀零触（netstat/CIM 只读）；零 git commit（主理冻结在岗·HEAD dd2a6332 未动）。
- 本席唯一写入＝本判词件；件成 sha 见下。
- 临时工作物＝无（全部取证为只读命令＋临时夹具由 selftest 自清）。
- 来件原件哈希链＝d8fecf3898ab7a11da617b48ca8a391588de1d9c5e2b558fbecd6b35aac92a99（与入册前缀吻合）。

（QA-EXT-20261215-HIDDEN-ISSUES-RECHECK·完）

# TK-UNIGW-WDGRACE-20261215-1 — 开发票：看护隐藏问题族四臂（grace 误杀／值域静默／svc grace_s 死参数／selftest 双态钉）

- 席位＝架构席（开票·开发票票型·薄票）· 2026-12-15 · Status＝**closed**（四臂合入 b75d0b6＋QA 终判 PASS-with-notes 247212ee＋换代窗 17:02:58 新码生效 G-W5 直证＋G-W1 生产格观察口径兑现＝收口登记件 `.collab/ledger/win-20261215-wdgrace-generation-change-window.md`）
- 起票依据＝000 终端移交件 `.collab/inbox/EXT-2026-12-15-GW-HIDDEN-ISSUES-HANDOFF-002.md`（只读·sha 前缀 d8fecf38）＋QA fresh 窗独立复验判词 `.collab/audits/QA-EXT-20261215-HIDDEN-ISSUES-RECHECK.md`（SHA 前8 4faa4cfd）＋主理自查登记件 `.collab/ledger/intk-20261215-000-handoff-hidden-issues.md`（参考）
- 票面全部面值＝本窗现场现读（文件+行号）·ANCHOR＝HEAD `1e43d12ceb92edbb1db92621bfd9f1e50a833691`
- 射程四臂＝§二裁定；载荷文件＝`gateway/ledger_watchdog.py`＋`tests/selftest_watchdog.py`（C1 共写）两枚＝单文件族薄票

## 一、病灶（现码现读定位·ANCHOR 1e43d12c）

### 臂1 病灶＝grace 窗内不分成因拒重拉（QA 判「潜在命中 P2」）

- 引擎守卫段判定序现读＝:1112 `if not port_is_up(LEDGER_HOST, eport):` 前置 →①:1114 `if child_alive(last_engine_proc)` →skip（慢加载保护）→②:1119 `elif last_engine_launch is not None and now - last_engine_launch < grace:`（:1120-1122 打 `in launch grace, {left:g}s left; skip relaunch`）→③:1123 cooldown 段重拉／:1129 cooldown skip。与移交件 §一 缺陷判定序逐字同构＝②不区分 grace 窗内端口关闭成因（外部杀＝壳退出 child_alive=False 落②即拒重拉）。
- 全仓 grep `grace not applicable` **零命中**＝000 仓修复形制（commit 1b2036b）未合入本仓。
- 旁路现读＝:1105-1106 roster 旁路在岗（`eport in {x["port"] for x in read_guard_services(args.config)} → guard=False`）；config.json 现载 8787 两枚（:50-67 llm-basalt enabled=1、:70-87 llm-strata enabled=0；:1105 端口集合不过滤 enabled＝两枚均计入）＝legacy engine 块每周期被置 OFF＝**缺陷码 live fallback 留树**：guard_services 中 8787 条目被删/改名/被 `_validate_guard_item`（:296-305 缺件丢单条目形制）丢弃＝旁路失效→legacy 块复活并以 grace=300s（config.json :31 `engine_grace_s: 300`）执行＝外部杀后重拉延迟上界 ≤300s。
- 历史实锤沿 QA 判词在册＝logs/ledger-watchdog.log `in launch grace` 329 行（11-22/23/24 实录）。
- 观测面小疵同段在册＝启动横幅 :1028-1030 打 `engine guard ON ... grace={grace0:g}s` 不反映 :1105 每周期旁路＝误导运维。
- 本窗现读补充＝②分支在本仓块形制下**可达面恒等于「子死＋端口 down」**（:1112 前置保证端口 down、:1114 elif 链保证非 child_alive）＝grace skip 在本仓启动壳悬挂形制（移交件 §五 设计语义）下**无合法使用态**＝真慢加载保护全由① child_alive 承担（:640-643 函数头注自述同款）。该现读＝臂1 裁 a 的安全依据。

### 臂2 病灶＝值域函数越界/非数值静默回退（QA 判「命中 P2」）

- `_bounded`（engine 侧）:185-192＝非数值（:186-189）与越界（:190-191）**两臂均返 fallback 零日志**；值域 [MIN_S=1.0, MAX_S=300.0]（:107-108）；DEFAULT_ENGINE_GRACE_S=120.0（:208）。现值 config.json :31 `engine_grace_s: 300`＝恰坐上界（含界合法）＝写 301 即静默掉回 120＝边界一格语义跳变（静默期骤减朝双实例方向）。
- `_bounded_range`（svc 侧）:286-293＝同款两臂静默；svc grace_s 解析 :329-330（区间 [1.0, MAX_SVC_S=3600.0]）、cooldown 越界 fallback=None→:763 回落全局 cooldown 同样静默（:331-332）。
- 申报校验面对照＝plugin_declaration.py :209-211 越界出 errors 列表＝**非静默**＝与 config 面静默形成同仓双标对照。

### 臂3 病灶＝svc `grace_s` 死参数（QA 新发现）

- 解析面在场（:329-330）＋申报面在场（plugin_declaration.json :73 comfy-A 600／:93 comfy-B 300／:113 comfy-V6 300；GUARD_KEYS plugin_declaration.py :39 含 grace_s）＋watchlist 交棒面在场（comfy_gateway.py :4531 payload 携带、:4605 注释自称「看门狗节拍交接面」）——**消费面零命中**：svc 腿 guard_cycle（:658-777）判定序＝:686 port up →:745 child_alive skip →:763 cooldown relaunch＝**全链无 grace 分支**（grep 全文件 grace 消费面仅 :1119-1122 engine 块）。
- 现读注释面已含误导＝watchdog 头注 :267 `"grace_s": 300, # quiet window after a launch (model loading)`＝自称消费语义与实际执行面不符。

### 臂4 病灶＝selftest 无 A/B 双态钉且现存两例钉在缺陷行为上

- `tests/selftest_watchdog.py` 基线＝anaconda 基座解释器口径 **63 例全绿**（QA 判词现跑直证；.venv 桩口径必红一枚＝pid 断言＝已知非回归沿册）。
- **关键现读**＝现存例 :454 `engine relaunch suppressed inside grace`（杀引擎 fake＝子死＋端口 down＋grace 窗内→断言 skip 出现＋`engine relaunch issued` 计数==1）＋:463 `after grace a single relaunch follows`＝**两例把臂1 缺陷行为钉为预期**＝臂1 修复后必红。本臂射程＝**重塑该段（:434-464）为 A/B 双态**，不是简单 +2 例。

## 二、设计判词（架构席现读码后裁定·工程席照形施工）

### 臂1 二选一决策点＝**裁 a）照 000 仓 1b2036b 语义形制修，b）废弃 legacy 块不采**

**裁定＝a**。落形（本仓移植形制，语义对位 000 §一，细节以本仓现读块形制为准）：

1. :1119 ②分支改判＝grace 窗内且「子死＋端口 down」（本块可达面恒等＝见 §一 臂1 现读补充）→**grace 不适用**＝打具名日志行 `grace not applicable, {left:g}s of launch grace skipped`（串值与 000 仓具名行对位＝两仓可对照）后**直落 ③ cooldown 判定**（形制＝②③合并成顺次判定：窗内先打具名行→`last_engine_launch is None or now-last_engine_launch >= cooldown` →重拉／否则 :1130 cooldown skip 行现势保持）。
2. ①child_alive 腿（:1114-1118）与 cooldown 语义**零改动**＝真慢加载（子活端口未开）保护不回退＝双实例防护语义保留。
3. 重拉延迟上界＝由 ≤grace(300s) 收敛至 **≤cooldown+interval**（生产面值 5s+5s≈10s）。
4. 头注同步＝:71 `duplicate launches are bounded by cooldown + grace` 与 :56 `engine_grace_s` 注释行按新语义改措辞（代码纯度纪律＝注释与行为对位）。
5. 横幅误导小疵顺带修＝启动横幅段（:1028-1032）在 roster 旁路态（eport0 ∈ services0 端口集合）打一行具名旁路线（形如 `engine guard: legacy engine block bypassed by guard_services roster on port {eport0}`）＝`services0` 读取（现 :1033）先于横幅或按集合现算，落形由工程席定，**旁路状态必须在启动日志自可见**。

**裁 a 弃 b 的理由（现读为据）**：
- b（废弃 legacy 块）＝拆掉 :1105-1106 旁路失效场景下的**唯一守护者兜底网**——QA 判词风险实质行在册：8787 roster 条目被删/改名/校验丢弃＝legacy 块即复活；废弃块则 roster 失效＝引擎 8787 彻底无守＝把「缺陷 fallback」换成「零 fallback」＝风险方向放大而非消除。
- b 写面外溢：`guard_engine`/`engine_launch`/`engine_grace_s` 三键及其 planned-downtime 开关语义（头注 :58-62）与类型级门豁免语义随块退役＝config.json 面值键成孤儿＝与本票臂3「死参数须申报」的处置方向自相矛盾；且触启动横幅＋selftest 集成段 :404-465 六枚现存例整体报废＝越出薄票射程与「零触 config」硬纪律。
- a 写面最小（单文件两腿＋tests）、语义与 000 仓单形制可对照、000 侧实测延迟上界已证（≤5s 实测）。
- **b 的反证条件（留白候裁）**：若主理裁「8787 永久归 roster 管理」＝guard_services 8787 条目治理钉＋tests 钉死在场，且 legacy 块所携开关/门豁免语义被独立迁移验证＝该块成可证死代码＝另票废弃沿此反证重启。

### 臂2 裁定＝补具名告警行；clamp-vs-fallback 语义不动（000 仓候裁项不采）

1. `_bounded`/`_bounded_range` 各加归因参数（label 串＝键名归因，缺省 None）；**非数值臂与越界臂两臂都打**（两臂同害＝同一规则一处收口）：形如 `config out of range: {label}={raw!r} outside [{lo},{hi}]; using fallback {fb}`（fallback=None 时打 `using default chain` 字样＝cooldown_s 腿归因仍需可见＝落形由工程席定，**label＋面值＋值域三要素必在场**）。
2. 调用点注入归因＝:200-201（watchdog_interval_s/watchdog_relaunch_cooldown_s）、:245（engine_grace_s）、:329-330（guard_services grace_s）、:331-332（cooldown_s）、:335/:338（stabilize_s/wait_timeout_s）。
3. **限流钉（防新噪缺）**＝config 每周期热读＝同 (label, raw) 组合 ≥300s 复打一次（复用 `_due` :650-655 形制＋模块级 holder），组合变化即复打＝禁每周期刷屏。
4. 告警走模块级 `log()`（:151）＝selftest 单元腿直调 read_* 时须重定向 `wd.LOG_PATH` 到临时目录＝**selftest 跑动对生产日志文件零新写＝验收钉**。
5. clamp 不采白纸＝越界仍返 fallback＝语义不动只补告警（000 §二 建议的 clamp 属其候裁项，本票不采；若主理后裁 clamp＝另票）。

### 臂3 三选一处置＝**裁「申报保留」**（补消费／删解析均不采）

1. **补消费不采**（现读为据）＝svc 腿现判定序 :745 child_alive＋:763 cooldown 已完整承担双拉防护（grace 的合法语义＝慢加载保护＝已被①承担）；给 svc 腿加 grace 分支＝**把臂1 刚修的缺陷形引入 svc 腿**＝同票自相矛盾。
2. **删解析不采**＝grace_s 键在 config 面（三条目）＋申报面（GUARD_KEYS :39＋校验腿 :209-211 值域卡）＋watchlist payload（comfy_gateway.py :4531）三面在场＝删解析＝申报契约断裂性变更＝触 plugin 申报面＝越出本票写域与薄票射程。
3. **申报保留落形**＝watchdog 头注 :267 注释行改具名申报（现值 `(model loading)` 措辞与实际不符＝改成真值）：`grace_s`＝解析＋校验在场、**svc 执行面不消费**（双拉防护＝child_alive+cooldown）、保留＝watchlist 交棒 payload 兼容＋候需另票＝一行落件即可。
4. 插件侧注释行（plugin_declaration.py :358／comfy_gateway.py :4605「看门狗节拍交接面」措辞）＝plugin 面**不入本票写域**＝随收口窗文档杂项批另笔（沿 QA 判词处置建议 #3＋#6 随批口径）。
5. **补消费的反证条件（留白候裁）**：若主理给 svc 侧真需「启动后静默期」（如反复崩于加载期的 agent 防连拉），另票开＝且以臂1 修复合入为前置＝缺陷形不随带渗漏。

### 臂4＝selftest 双态用例 A/B（防回退钉）＋现存缺陷行为钉重塑

1. **重塑 :434-464 集成段**＝现存 `engine relaunch suppressed inside grace`／`after grace a single relaunch follows` 两例（钉缺陷行为＝臂1 后必红）改写为：
   - **用例 A（子死＋grace 窗内→本周期即重拉）**＝现杀 fake2 腿形保留，预期改＝窗口内出现具名行 `grace not applicable`＋`engine relaunch issued` 计数在 ≤cooldown+interval（测试窗参数 1s+2s）内达到 ≥2＝修复钉。
   - **用例 B（子活＋grace 窗内→skip）**＝新增慢加载 fake（启动延时开端口＝子活端口 down）＝预期＝①腿 `is alive ... skip relaunch` 具名行在场＋窗内 `engine relaunch issued` 计数不增＝慢加载保护不回退钉。
2. 臂2 单元夹具格随码入 selftest（三臂＝越界告警／非数值告警／界内静默负对照＋wd.LOG_PATH 重定向）。
3. 例数口径＝基线 63（anaconda 基座解释器）；改后分母＝现跑读数（63±2 量级）＝验收只卡**全绿零新增红**＋.venv 桩口径已知红一枚沿册不作回归判据。

## 三、写域与租约

- 写面＝`gateway/ledger_watchdog.py`（臂1 判定段＋横幅旁路线＋头注措辞对位／臂2 两函数＋调用点归因＋限流／臂3 头注申报行）＋`tests/selftest_watchdog.py`（随码＝走 C1）。
- 零触面白纸＝`config.json`／`gateway/plugins/**`／`docs/**`／`start-*.bat`／生产日志与运行实例＝全部零写入（臂3 插件侧注释行随收口窗文档批另笔＝见 §二臂3.4）。
- 租约面值预登记（sha256(票号)[+后缀][:16] 现算沿 FRAMENAN/BATPY 先例公式恒等自证＝FRAMENAN 三枚复算吻合）：
  - 族体＝`architect:d7ca52d4a1f6832e`
  - 笔一（载荷）＝`architect:35b18b3fe92bd435`·path_globs＝`["gateway/ledger_watchdog.py","tests/selftest_watchdog.py"]`
  - 笔二（回执落盘）＝`architect:e44d271fe7314b83`·path_globs＝`[".collab/returns/engineer/"]`
- 签注/实例化＝候主理排程经 `lease-issuer.py` 执行＝本票只出面值白纸不落租约（§7 唯一生产权时序沿册）。
- 账本建立（state-transition.py ticket_type 面值）归主理落笔＝本窗零跑（硬纪律＝只写票面一个文件）。

## 四、验收格（每臂至少一格现跑直证）

- **G-W1（臂1 直证）**＝selftest 集成段现跑：A 态具名行 `grace not applicable, Ns of launch grace skipped` 在场＋重拉在测试窗参数 cooldown+interval 内跟到；B 态①腿具名 skip 行在场＋窗内零重拉。生产侧加验格（看护换代窗内执行）＝外部杀 8787 后 ≤cooldown+interval 内见 `grace not applicable`＋`ENGINE DOWN ... relaunch issued` 字符串对；主理免排产杀则生产格降观察格＝selftest 直证为主格。
- **G-W2（臂2 直证）**＝selftest 单元夹具现跑＝301→fallback 120＋告警行含 label/面值/值域三要素；非数值臂告警在场；界内值负对照零告警；限流格＝同组合两周期仅一行。
- **G-W3（臂3 直证）**＝头注申报行 grep 具名在场＋行为零变＝selftest 全册绿即不破直证＋`git status` 读 config.json/plugin_declaration.json 零改动。
- **G-W4（臂4 直证）**＝`tests/selftest_watchdog.py` 全册绿（**基座解释器 anaconda 口径** `C:\ProgramData\anaconda3\python.exe` 现跑·63 例基座＋新例＝分母现读全绿）＋.venv 桩口径红一枚（pid 断言）＝沿册已知非回归。
- **G-W5（横幅旁路自可见）**＝换代窗启动日志见旁路态具名行（§二臂1.5 落形）。

**窗口约束（白纸）**＝载荷合入与生效以**看护换代窗执行**＋A 侧联调期错峰＋沿三段序律（先恢复守护者再动被守护者）。
**看护换代窗规程四条照登（沿移交件 §三／QA §一.3）**：
1. 重启前必查持锁者：`Get-NetTCPConnection 43176` 取 OwningProcess→`taskkill /F /T /PID <pid>` 杀进程树；
2. Windows 父死不子死＝必须杀「.venv 桩＋实解释器子」成对；
3. 候锁旧码实例须杀尽（候锁环零日志＝不可观测面＝进程快照清点）；
4. 新码生效以**日志字符串证据**为准（`watchdog started; pid=新pid`＋臂1/臂2 具名行），勿以重启动作本身为准。

## 五、不做清单（YAGNI＋射程外）

- clamp 语义不采不改（候裁沿 000 册）；svc 腿不补 grace 分支（§二臂3.1）；插件面注释行不触（收口窗文档批）；`guard_engine` 开关语义与类型级门豁免零触；候锁可观测性改造另案（移交件 §四 挂账）；#4 多实例残留／#5 壳悬挂／#7 显示层／#8 换件窗＝QA 判词不立案沿册；重启规程四条落 docs/ 文档行＝收口窗杂项随批（本票零触 docs/）。

## claim 登记表引用申报

- 本票零引用 claim 登记表（主张出处＝仓内现码现读＋QA 判词件＋移交件在册）＝投递前对账槽行不适用＝如实申报。

（开票完·Status=active·租约候 lease-issuer 实例化·工程排程候主理）

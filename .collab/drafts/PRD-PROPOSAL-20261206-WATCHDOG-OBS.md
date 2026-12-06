# P-2 看门狗可观测面 —— 产品票提案（未登记·未放行）

- 日期：2026-12-06 · 席位：架构（百工软件团队）· 性质：**提案草案**，需产品席＋架构席会签后方可登记为产品票；本件不启任何施工
- 来源：产品席分析件 `.collab/drafts/PRD-ANALYSIS-20261206-MONITOR-UI.md`（sha256＝`619d20d2308c07a4927efa2398ac7b5c2f45dcd341a278c7db08bb89f07d2fcc`）P-2＋路由建议「需产品票」组
- 现状实据（实读）：看门狗无任何 HTTP 面；可观测面只有文本日志 `logs/ledger-watchdog.log`（ledger_watchdog.py :126-134）、10 分钟心跳行（:896-903）、DOWN/ENGINE DOWN/relaunch 事件行、`port_gens` 每端口重拉计数（:892-894, :918, :953）、guard_services 名册与探测态（`states` :860, :1007-1009）、`logs/guard-*.log` 每服务控制台输出。看门狗死亡时 8080 一切正常、UI 全绿——最需告警的静默失效形态（:897-898 注释自述 2026-11-23/24 真实发生过）。

---

## 一、方案三段（文件桥，零新端口）

1. **看门狗→状态文件**：看门狗主循环每轮（现 interval 5s 级，config 热读 :904）把自身运行态原子写一个 JSON 状态文件。看门狗不新增端口、不开 HTTP、不新增线程。
2. **反代→只读本地路由** `GET /watchdog/status`：读该文件秒回；文件缺/坏＝回明确缺态 JSON（见 §四降级语义）。沿用 `answer()` 「读缓存文件秒回、不达上游、不产账本行」既有边界（monitor_ext.py :588-618 先例；collector_proxy.py :50-52 边界声明）。
3. **UI 健康小卡**：/monitor 页加一张守护卡（名册＋心跳新鲜度＋重拉计数），数据源＝新路由，独立容错（断卡不牵连其余渲染，沿两源容错纪律 monitor.js :7-8）。

## 二、状态文件落位裁定（本席按 STRUCTURE.md 四区枚举裁定）

**裁定＝`logs/` 区**，文件名 `logs/watchdog-status.json`。

- STRUCTURE.md §一四区枚举中，运行时 ignore 域＝`data/` · `logs/` · 根级 config.json/flag/*.log，「本机运行态件，.gitignore 在册实证，永不入库」（STRUCTURE.md :14）。
- `logs/` 已 `.gitignore` 在册（.gitignore `logs/` 行实证）；`data/` 虽同域但既有语义＝账本与报表产物面（requests-*.jsonl、usage-report-*.md），且 data/ 内件是 NAS/报表的读面——看门狗运行态混入会扩大 data/ 暴露语义。
- 看门狗全部既有可观测产物已聚在 logs/（`LOG_DIR`＝logs/，ledger_watchdog.py :94-99；guard-*.log、watchdog-crash.log 实据在岗）＝同区聚合，读者人肉 tail 与机读 JSON 同址。
- 落位即 gitignore 域，**不触仓根白名单九件条款与 delivery_paths**（STRUCTURE.md §二/§四），无需白名单变更票。

## 三、状态文件 schema 字段表（v1）

顶层对象，`object: "watchdog.status"`＋`schema_version: 1`。全部字段来自看门狗**已有运行态**（下标注释真源行），零新增探测动作：

| 键 | 类型/约束 | 真源（看门狗内部） | 语义 |
|---|---|---|---|
| `object` | 字符串，恒 `"watchdog.status"` | — | 契约自识 |
| `schema_version` | 整数 1 | — | 演进门（见兼容口径） |
| `ts` | 数值（epoch 秒） | 写入时刻 `time.time()` | **心跳时间戳**——新鲜度唯一判据 |
| `pid` | 整数 | `os.getpid()` | **锁主 PID**＝当前持有单实例锁（43176，:104）的看门狗进程号 |
| `lock_port` | 整数（恒 43176 生产值） | `WATCHDOG_LOCK_PORT` :104 | 自述锁端口（只写不新监听） |
| `started_at` | 数值（epoch 秒） | 进程启动时记一次 | 换脑/重启可辨（pid＋started_at 对＝同一世系） |
| `interval_s` / `cooldown_s` | 数值 | `read_settings` :904 | 当前生效节奏（config 热读现值） |
| `cycle` | 整数，单调 | :895/:1012 | 循环轮数——死锁/卡死可辨（ts 新但 cycle 不动＝卡在轮内） |
| `proxy_port` | 整数（恒 8080 生产值） | `LEDGER_PORT` :103 | 被守主端口 |
| `proxy_up_last` | 布尔 | 上一轮 `port_is_up` 判定 :909 | 最近一次主端口探测结果（不做窗口聚合，如实单点） |
| `port_gens` | 对象 `{ "<port>": <int> }` | `port_gens` :894/:918/:953 | **每端口重拉计数**（进程世系内累计） |
| `guards` | 数组，条目见下 | `states` :860/:1007-1009 | **名册条目态** |
| `guards[].name` | 字符串 | guard_services 名 :999 | 服务名 |
| `guards[].port` | 整数 | :962 起条目 | 端口 |
| `guards[].up` | 布尔 | `guard_cycle` 探测结果（states 现值） | 最近一次探活 |
| `guards[].enabled` | 布尔（缺省 true） | 条目 `enabled` 热读（:63-67 口径） | 开关态——false＝计划停机不是故障 |
| `guards[].last_relaunch` | 数值或 null | guard_cycle 内记时（现 port_gens bump 同源时刻） | 该条目最近重拉时刻 |
| `engine_guard` | 布尔 | `read_engine_settings` :925 | 引擎守护总开关（false＝计划停机口径） |
| `wd_version` | 字符串 | 建议新增常量 `WATCHDOG_VERSION`（与 GATEWAY_VERSION :88 同风格的**自报版本**，随看门狗代码改动 bump） | **版本**——排障时判定在岗看门狗是哪一脑（对齐 rev17k 类「旧脑」事故口径） |

约束：键闭集＝v1 契约，加键走改版（schema_version 不变前提下**只增可选键**允许，删改键须 bump schema_version）；写盘失败＝吞错继续（沿 `log()` :133-134 best-effort 纪律），不重试不升级告警。

### 新旧兼容口径

- **无既有消费方**（新契约）：第一版即钉 `object`＋`schema_version`，为的是**将来**演进有门可判，不是兼容负担。
- 消费侧（`/watchdog/status` 与 UI）读取规则：`schema_version` 缺失或高于已知的最大整数 → 按缺态处理（见 §四），**不做猜测性降级解析**——文件是看门狗与反代同仓同步演进的本机件，跨版本窗口＝换脑瞬间的秒级，缺态显示比误读便宜。
- 文件写＝临时名＋rename 原子替换（防读半文件；rename 在 Windows 同盘原子）；读侧解析失败＝等同缺态。
- 消费方新增＝UI 一张卡＋一条本地路由；NAS 无感知（不并入 /gateway/status envelope——该面五字段＋ports 行闭集双锁，selftest_gateway_status GS-1/GS-2，任何顺手加字段都要跨域协商，产品件 §③-4 判定沿用）。

## 四、失败降级语义（UI 三态，不伪装）

| 情形 | `/watchdog/status` 应答 | UI 健康卡 |
|---|---|---|
| 文件在＋可解析＋`ts` 新鲜（`now-ts ≤ max(3×interval_s, 30s)`，反代侧计算） | 原样透传＋`fresh: true` | 绿：名册逐条（up/enabled）、心跳 `Xs 前`、重拉计数、版本号 |
| 文件在＋可解析＋`ts` 过期 | 原样透传＋`fresh: false`＋`stale_s` | **红字「看门狗失联（最后心跳 X 分前）」**＋末次名册快照（灰显）——绝不显示全绿 |
| 文件缺／不可解析／schema_version 不认识 | `{"ok":false,"object":"watchdog.status","error":"missing|unreadable","ts_serve":<反代时刻>}`（HTTP 200，状态在体内不在码里，沿 /health 类本地路由秒回风格） | 红字「看门狗状态缺失」——不伪装成 0，不隐藏卡片 |
| 路由本身断（反代没起＝没有页面可看；路由异常） | — | 卡片区按两源独立容错纪律只坏该卡，状态行如实报 |

关键原则（产品件 P-2 原口径继承）：**「看门狗死了」必须呈现为红色可见态**。现状是看门狗死亡时 UI 零感知；新卡把静默失效翻成显式告警。心跳阈值放反代侧计算（单一真源），文件内不预计算新鲜度。

## 五、红线自检（逐条对账）

1. **看门狗不新增端口、不开 HTTP**：v1 全部新监听＝零。状态文件是写盘动作，不是监听面。产品件 §③-5「看门狗加 HTTP 服务端口」否决条款遵守。
2. **依赖图单向**：看门狗→文件（写）；反代→文件（读）；UI→反代（读）。无反向写、无进程间调用、无 IPC。看门狗不读反代任何产物（它已只读 config.json）。
3. **编排知识不进看门狗**：状态文件只写看门狗**已经持有**的运行态（states/port_gens/cycle/settings——真源行已在 §三标注）。它不因为这张卡新增任何探测、判定或编排动作；「只拉起＋探活」本体零改。
4. **不触 NAS 契约**：新数据走新路由 `/watchdog/status`；/gateway/status envelope 五字段＋ports 行闭集、/v1/capabilities、/health、/ports 零触碰。
5. **本地路由边界不破**：新路由不达上游、不产账本行（collector_proxy.py :50-52 声明面）。
6. **仓结构纪律**：落位 logs/＝gitignore 运行时区，不触仓根白名单/delivery_paths；无需 STRUCTURE 变更。
7. **gitignore 在册实证**：`logs/` 在 .gitignore（实核），状态文件永不入库。

## 六、实施拆分预判（会签后开票参考，本提案不裁）

- 看门狗写文件段（ledger_watchdog.py 单函数＋主循环一行调用＋WATCHDOG_VERSION 常量）＋selftest_watchdog 补断言 → 后端维护票一张。
- 反代 `/watchdog/status` 路由（answer() 形态先例）＋selftest 补断言 → 可与上票合并或另开，会签时裁。
- UI 健康卡（monitor.js＋selftest_monitor 冒烟）→ 前端维护票一张；**必须后于/同于**前两段（数据源先在场）。
- 灰度判据全部走 selftest 面，不依赖在岗服务。

## 七、待决点（留给会签席）

- 心跳新鲜度阈值口径（3×interval 下限 30s 为样张）——UI 侧最终措辞归产品席。
- 卡片是否显示 `pid`（人类排障有用 vs 噪声）——归产品席。
- `wd_version` 常量的引入与既有 CHANGELOG bump 纪律挂接——归架构席会签时并入票面。

## 八、放行程序

本件＝提案草案，**不登记、不放行、不启施工**。登记前置＝产品席＋架构席会签（会签后方可立产品票，字段/边界契约以会签后版本为真源）。跨席投递经主理人。

—— 架构席 · 提案 v1 · 实核居本仓 .collab/ · 2026-12-06 · 引用实物：ledger_watchdog.py（49,057 B）、monitor_ext.py answer()（:588-618）、STRUCTURE.md §一/§二/§四、.gitignore

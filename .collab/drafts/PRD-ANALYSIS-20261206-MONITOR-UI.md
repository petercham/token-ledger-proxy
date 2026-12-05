# 监视器 UI 与前端数据流程 —— 产品分析件（只读分析，不改代码）

- 日期：2026-12-06 · 席位：产品（百工软件团队）
- 对象：token-ledger-proxy 仓 `monitor/`（/monitor 页）＋ 8080 反代数据面 ＋ 报表面 ＋ 看门狗可观测面
- 性质：分析件（PRD-ANALYSIS），非 PRD、非票；所有结论基于现读实物，引用处标文件与行号/函数名；未核实处明标「未验证」
- 架构前提（不得推翻，本文只在框架内提优化）：8080 反代＝纯被动转发；禁止给网关加"调 LLM 做运维决策"；依赖图单向；看门狗只"按服务自带脚本拉起＋探活"；NAS 是 /health、/v1/capabilities、/gateway/status、/ports 的既有消费方，破坏性变更受限。

---

## ① 现状盘点

### 1.1 UI 构成（全部自持，零注入）

单页 `monitor/monitor.html`（111 行），由 8080 反代本地路由 `/monitor` 直出（`monitor/monitor_ext.py::answer()` :596-618；反代接入点 `gateway/collector_proxy.py::do_GET` :1030-1048）。页面资源四件同源：`/monitor.css`、`/monitor.js`、`/monitor-sprite.svg`，不加载任何其他网页资源（monitor.html :7-12 注释与 README 第六节口径一致）。

页面区块（monitor.html）：
1. 模型状态卡（:37-52）——状态徽标、读取/生成进度、闸态固定行（最大并发/在跑/闸排队/引擎排队）
2. 指标卡网格 `#metrics`（:56）——速度、每 GPU（按 UUID 绑定）、PCIe 线路（单曲线领先卡）、CPU（含主频）、系统内存、每物理硬盘、每已连接网卡；卡片增删按 `data-mx-section` 分区清理（monitor.js :186-200）
3. 上下文占用环表＋显存专家层/系统内存/显卡温度三进度（:60-77）
4. 最近请求表（9 列）＋totals 汇总行（:80-91）
5. 对话缓存卡（:95-105）

退役件：`monitor/ext.js`（336 行）——旧注入式监控的 shim，仅供尚未恢复的官方页过渡（monitor_ext.py :612-616 注释；README :210、:223），仍按槽位号分桶、不修串卡缺陷。**现役主面只有 monitor.html＋monitor.js。**

### 1.2 数据流图景：谁产生 → 谁传输 → 谁渲染 → 什么节奏

**源一：本机硬件采样（自产）**
- 产生：`monitor_ext.py::Sampler`（:393-567）守护线程，1 秒一拍（run :422-429）；RAM/swap/每盘 I/O/每网卡速率走 psutil；GPU 走 `nvidia-smi --query-gpu`（18 字段，GPU_INTERVAL=2s，:73）；每卡 PCIe 吞吐走 `dmon -s t -c 2`（实测 ~1.4s wall，:298-343）；CPU 实时主频走 PDH ctypes（PdhClock :97-166）。
- 桥接：闸观测 `push_gate()`（:75-94）由反代在每次请求放行后推快照（collector_proxy.py :993 `_push_gate`），30 秒新鲜度内并入 `/ext.json` 的 `gate` 段（monitor_ext.py :561-565）。
- 传输：`GET /ext.json`＝反代本地路由读缓存快照秒回（answer :602-603），不碰上游、不进账本。
- 节奏：采样 1s（GPU 段实际 2s）；HTTP 只读快照，永远秒回。

**源二：引擎指标（转发）**
- 产生：8787 引擎（config.json `upstream=http://127.0.0.1:8787`，`engine_backend=basalt`）的 `/metrics` 与 `/slots`。
- 传输：反代 `do_GET` 透传（:1049-1083），浏览器未带 Authorization 时自动补 `upstream_key_env` 环境变量 key（:1053-1059）。
- 渲染：monitor.js `fetchMetrics()`（:756-773，Bearer 用 localStorage 键 `strata.apikey`，:84-110）、`fetchSlots()`（:741-755）；401/403 出 key 输入框。

**前端主循环**
- `monitor.js::tick()`（:775-841）：每 1000ms（TICK_MS :27）并发拉三路——`/ext.json`（超时 2.5s）、`/metrics`（3.5s）、`/slots`（2.5s）；两源各自容错（任一路断不影响另一路渲染，:788-821）；渲染异常只坏本拍并显式报状态行（:822-829，2026-11-19 修复）。
- 波形历史在浏览器内存攒 180 点＝3 分钟（HISTORY :26），速度线优先用引擎侧 `history`（:315-323）。

**报表面（与监视器的关系＝并列产物，无数据互通）**
- `reporting/daily_report.py`：`.md` 日报，由反代常驻线程自动出（collector_proxy.py `_report_scheduler_loop` :1109-1124；data/daily-report.log 实据在岗）。
- `reporting/html_report.py`：`data/usage-report.html`＋`usage-data.js` 侧车（:117-128, :428），交互查询（按天/周期/起止/按人）＋省钱计算器（:311-337）。**手动命令生成**，日报线程不刷它（README :158、验收清单 :185；data/ 目录现无 html 文件——未验证历史是否被清理或从未生成过）。
- **关键断点：`usage-report.html` 没有 8080 路由**。`answer()` 只认 monitor 资产与 /ext.json、/health；报表 HTML 躺在 data/ 磁盘上，局域网用户如何访问（拷文件/共享盘/本地打开）——未验证。监视页与网页报表互不链接。

**看门狗侧（ledger_watchdog.py）——可观测数据目前完全不被 UI 消费**
- 有的：`logs/ledger-watchdog.log` 文本日志（log :126-134）、每 10 分钟健康心跳行（:896-903）、每次 DOWN/ENGINE DOWN/relaunch 事件行、`port_gens` 每端口重拉计数（:892-894, :918, :953）、guard_services 名册与探测态（:959+）、`logs/guard-*.log` 每服务控制台输出。
- 缺的：看门狗无任何 HTTP 面；`/monitor` 页看不到"谁在守着这台机、守了哪些服务、上次重拉是什么时候"。看门狗死了，UI 毫无感知（只有 /ext.json 状态行正常，反而显得一切安好）。

**既有对外契约（不得破坏）**
- `/gateway/status` unified-status/v0：envelope 五字段锁＋ports 行闭集锁（`tests/selftest_gateway_status.py` GS-1/GS-2 :71-103；payload 真身 collector_proxy.py :506-545）——NAS 算力池消费。
- `/v1/capabilities`（:998-1013, `_capabilities_payload` :460-503）、`/health`、`/ports`（NAS 侧口径）；`/ext.json` 契约由 `tests/selftest_monitor.py`（:1-33 声明面）锁路由与字段形态。

---

## ② 问题与优化空间清单

格式：现状 → 问题 → 影响 → 建议方向 → 影响面（前端/后端/契约兼容）｜优先级｜是否触碰 NAS 契约

### P-1 标签页不可见时轮询不停止（高｜纯前端｜不触 NAS）
- 现状：`tick()` 无条件每 1s 三路 fetch（monitor.js :775-841），无 `document.visibilityState` 判断、无订阅退避。
- 问题：每个打开 /monitor 的浏览器标签页都持续打引擎 `/metrics`＋`/slots`（隐藏标签页浏览器节流不可依赖——未验证各浏览器实际行为）；团队多人常开、或一人开多页时，对 8787 引擎形成每秒 N 倍的纯观测负载。
- 影响：引擎被观测流量打扰（basalt 满载时 /metrics 应答变慢又进一步触发 3.5s 超时误报「引擎连不上」的连锁观感）；无谓的网络与 CPU 开销。
- 建议方向：`visibilitychange` 时降频或暂停（隐藏页 10s 一拍或直接停，回前台立即补拍）；这同时天然限制多标签页并发。
- 影响面：仅 monitor.js；零契约变化。

### P-2 看门狗健康态在 UI 上是盲区（高｜前端＋本地只读面｜不触 NAS）
- 现状：看门狗只有文本日志（ledger_watchdog.py :126-134）＋10 分钟心跳行（:896-903）；`/monitor` 页没有任何"守护进程本身活着吗、守了谁、最近重拉过谁"的呈现。
- 问题：本包的产品承诺是"这台机器的记账与监控永远在线，由看门狗兜底"；但用户无法在唯一的人机界面上验证这个兜底本身。看门狗死亡时 8080 仍正常（它只在端口死时补拉），UI 一切绿色——恰恰是最需要告警的静默失效形态（2026-11-23/24 的"silent watchdog deaths"注释 :897-898 说明这类事故真实发生过，对策只做到日志层）。
- 影响：故障定位靠人肉 tail 日志；"部署后自检"（README :187）无法在 UI 上闭环。
- 建议方向（守单向依赖红线）：看门狗每轮把 `{ts, guards:[{name,port,up}], port_gens, last_relaunch}` 写一个状态文件（看门狗→文件，方向不变）；反代新增只读本地路由（如 `/watchdog/status`）读该文件；/monitor 页加一张小卡（守护名册＋心跳新鲜度）。文件不存在/过期＝卡片显式红字"看门狗状态缺失"，不伪装成 0。
- 影响面：看门狗加写文件动作（其本体逻辑不变，符合"只拉起＋探活"）；反代加一个本地只读路由（answer() 形态先例在 :602-618）；前端加卡。**不触碰 /gateway/status envelope 与 ports 行闭集**——新数据走新路由，NAS 无感知。

### P-3 账本/报表与监视页互不相通，网页报表无在线入口（高｜前端＋本地只读路由｜不触 NAS）
- 现状：监视页只见引擎内存里的最近请求（/metrics，引擎重启即清零）；真正持久的按人账本（data/requests-*.jsonl）与交互报表 usage-report.html 只能手动跑命令生成、只能开本地文件（见 ①.2 断点；html_report.py :396 页脚自述"不随日报自动刷新"）。
- 问题：用户视角"看机器"与"看账"是两个割裂世界，且后者门槛高（命令行）。README :185 自己都承认这是两条独立命令。
- 影响：看门人打开 /monitor 只能看到瞬时；要回答"这个人这个月花了多少"需要 SSH 跑命令。省钱计算器（html_report.py :311-337）的展示价值被访问路径埋掉。
- 建议方向：分两步、都可独立立项——
  a) 反代新增只读本地路由（如 `/report`）直出 data/usage-report.html＋usage-data.js（沿用 answer() 的"读缓存文件秒回、缺文件回空态页"模式）；报表新鲜度标注"生成于何时"（页内已有 sinceStr 口径可借用）。
  b) 日报线程出完 .md 后顺手重跑 html_report 是否可行/必要——涉及自动刷新频率与写盘纪律，建议留待产品票权衡，不在本文裁定。
- 影响面：新本地路由（纯只读、不进账本、不达上游——沿用 :50-52 既有边界声明）；前端加链接；data/ 读写边界不变。NAS 契约无涉。

### P-4 三源轮询的节奏未按数据时效分层（中｜纯前端为主｜不触 NAS）
- 现状：/ext.json（1s 采样）、/metrics（引擎实时）、/slots（引擎实时）三路统一 1s 全速拉（monitor.js :27, :778-781）；但 GPU 段实际 2s 才有新值（monitor_ext.py :73），dmon 吞吐更是 ~1.4s 一次性窗口；请求表、对话缓存这类低频数据也在每 1s 全量重取＋innerHTML 重绘。
- 问题：单一 TICK_MS 对所有数据一刀切；每拍全量 /metrics（含引擎侧 history 数组＋全部 requests）是最大的一路载荷。
- 影响：带宽与引擎应答压力（同 P-1）；渲染抖动面变大（每拍全重绘）。
- 建议方向：前端分频——硬件卡保 1s，/metrics 与 /slots 降到 2-3s（闸排队徽标类实时性要求低，engine queued 本来就随 /metrics 走）；或把 TICK_MS 做成 URL 参数（`?slow=1`）供长期挂墙投影用。不做后端合并接口（/slots 并入 /metrics 属引擎契约，本包不动上游，否决）。
- 影响面：monitor.js 取数调度层；零契约变化。

### P-5 数据新鲜度不可见：页面只说"正常"，不说数据多新（中｜纯前端｜不触 NAS）
- 现状：状态行只报连通性（monitor.js :827-839）；`/ext.json` 自带 `ts`（monitor_ext.py :433）但前端不显示、也不比对；GPU 段与 RAM 段时效不同（2s vs 1s）用户无从分辨。`gate` 段有 30s 新鲜度门槛（:563），过期后字段整体缺席——前端此时闸态显示"—"，与"从未开启"不可区分（monitor.js :264 的 `lim="—"` 两态合一）。
- 问题："正常·显卡 N 张·每秒刷新"是自我声明不是证据；若采样线程活着但 nvidia-smi 卡死返回旧值（subprocess timeout=8s 上限内），UI 无感。
- 影响：排障时先怀疑 UI 还是先怀疑采样，没有依据。
- 建议方向：状态行追加各源最后更新秒差（ext ts / metrics ts / gate ts）；gate 段缺失时区分"闸关闭"与"闸观测过期"两文案（数据在：`/v1/capabilities` 的 admission_gate.enabled 是本地口径，或 ext.json 现字段即可判定）。
- 影响面：monitor.js＋一处文案；零契约变化。

### P-6 排队闸只有瞬时快照，无事件趋势（中｜前端＋/ext.json 可选扩展字段｜不触 NAS）
- 现状：闸态（inflight/queued/limit/waited_total/beat_total）只有当前值（monitor_ext.py :561-565）；逐事件历史在 data/gate-events-*.jsonl（daily_report.py :66-107 消费出日报排队闸统计节），UI 上无曲线、无"本日拦截 N 次/最长等待"。
- 问题：闸是本网关唯一主动决策面，其历史价值只落在 T+1 日报；当天闸有没有开始扣人、扣多久，看监控页答不了。
- 影响：调 `max_inflight` 只能凭感觉，改完也无当日反馈曲线。
- 建议方向：最小改法纯前端——对已推送的 gate 段（beat_total/waited_total 是累计量）本地做差分攒当日闸事件小曲线，零后端改动；进阶改法 push_gate 侧带当日累计计数进 ext.json（可选新增字段，现有前端/自测对新增字段容忍——monitor_ext.py :76-77 注释明示"字段缺席可容忍"）。
- 影响面：优先纯前端；若加字段＝/ext.json 只增不改（自测 selftest_monitor.py 的路由/字段测试是"包含"口径，新增键不破锁——需在票内复核该测试断言形态，未验证其是否锁 ext.json 键闭集）。NAS 不消费 /ext.json（消费口径见 README :184 验收与 /gateway/status 锁），不触契约。

### P-7 退役 shim ext.js 的存量维护债（中｜前端＋文档｜不触 NAS）
- 现状：ext.js（336 行）与 monitor.js（845 行）是两套平行实现，格式化/卡样/字段口径已分叉（ext.js 无 PCIe/CPU 主频/闸态、按槽位分桶带串卡缺陷）；包内保留理由仅是"官方页还残留注入行"的过渡（monitor_ext.py :612-616）。
- 问题：过渡期没有退出条件与截止判定——shim 会一直背着"不修复的已知缺陷"（README :223 自己标注），新读者容易把两套当两套现役面。
- 影响：维护面噪声（改卡样要不要同步 shim？）；官方页若长期未恢复，用户看到的仍是旧缺陷页。
- 建议方向：立一次性运维核对：确认 8787 官方 index.html 已无 `<script src="/ext.js">` 行（README :217-222 步骤是否已在在岗机执行——未验证），确认后 ext.js 与 `web_root` 兼容口径一并归档退役（走 CHANGELOG＋tag，不做代码级大删）。
- 影响面：文档/归档动作为主；路由 `/ext.js` 保留至确认无引用。零契约风险。

### P-8 Sampler 发布后仍可变更已发布快照（低｜后端小修｜不触 NAS）
- 现状：`snapshot()` 只 `dict(self.data)` 浅拷贝（monitor_ext.py :411-413），而 `out["gpus"] = self._gpus`（:559）把同一个列表对象发进快照后，下一个非 GPU 拍还会对同批 dict 做 `g.setdefault(...)`（:553-556）——对已发布对象有写动作；JSON 序列化与写动作并发时理论上可读到半更新行。
- 问题：数据竞态窗口小（同键 setdefault 实际不改值）但违背"HTTP handler 只读缓存快照"的设计声明（:28-29 注释）。
- 影响：极低概率的 /ext.json 异形行；前端已有单拍容错（monitor.js :788）能兜住。
- 建议方向：GPU 列表发布时做一次深拷贝，或 setdefault 移到锁内构建新列表。一行级修正，搭任何后端票顺带做。
- 影响面：monitor_ext.py 内部；/ext.json 输出形态不变。

### P-9 版本与页面互证缺失（低｜纯前端｜不触 NAS）
- 现状：反代自报版本 `GATEWAY_VERSION="rev17k"`（collector_proxy.py :88）只进 /capabilities；/monitor 页脚（monitor.html :108）不含版本。
- 问题：排障截图里看不出在岗页面/在岗反代是哪一脑；README :223 的"旧脑"类事故（:303-304）都以"哪版在岗"为定性前提。
- 建议方向：状态行或页脚把 /ext.json（可加 gateway_version 透传）或复用既有路由的版本显示出来；一处小字。
- 影响面：前端＋ext.json 可选新增键（同 P-6 兼容口径）。

### P-10 多标签页/多机场景无轻载投影形态（低｜前端｜不触 NAS）
- 现状：页面无为挂墙/仪表盘优化的轻载模式（全卡全速渲染）；每台机各开各的 /monitor（README :208 明确"远程看到的是服务器数据"）。
- 问题：想在大屏常驻看多机时只能开 N 个全速页（放大 P-1/P-4）。
- 建议方向：暂不立项，与 P-1/P-4 落地后重新评估（大概率够用了）。

---

## ③ 不值得做（过度设计识别）

1. **WebSocket/SSE 推送改造**——数据源头本身就是 1-2s 采样、受众是局域网看门人，1s 轮询＋P-1/P-4 降频后压力可控；引入推送通道＝新连接管理、重连语义、反代新增非被动转发形态，触碰"纯被动转发"架构裁定的灰区，收益配不上风险。
2. **服务端时序库/历史查询**——浏览器 3 分钟波形＋日报/网页报表的持久面已覆盖"当场看"与"事后查"两端；自建时序存储是新数据面、新保留策略、新磁盘纪律，无既有用户诉求支撑（未验证存在此类需求）。
3. **监视页内嵌报表全量功能（把 html_report 搬进 /monitor）**——两套渲染哲学不同（实时快照 vs 区间查询），合并＝单文件膨胀＋维护双真源；P-3 的路由联通方案达到同样的用户价值。
4. **给 /gateway/status 塞监视器数据**——该路由有五字段 envelope＋行闭集双锁（selftest GS-1/GS-2）且是 NAS 契约面；任何"顺手加字段"都要走跨域协商，而监视器并不需要 NAS 视图。
5. **看门狗加 HTTP 服务端口**——新监听面、新锁端口、新防火墙话术；P-2 的文件桥方案零新端口即达目的。
6. **在 UI 里做"智能建议/自动调参"**——直接违反架构红线（不得调 LLM 做运维决策；网关只设闸不决策）。无论用什么技术都不做。
7. **重写前端框架化（引入构建链/组件库）**——现有零依赖自持哲学是本包可移植性的卖点（README 全文无 node 依赖；selftest_monitor.py :77-153 用无框架 DOM 桩跑冒烟）；重写毁掉这条既有保证。

---

## ④ 路由建议（给主理人）

**可直接立维护票（纯前端，零契约，风险最低）**
- P-1 可见性降频＋P-4 分频取数：合一张前端维护票（同一 tick 调度层改动，selftest_monitor.py 的 node 冒烟面需同步补 fetch 调用次数断言）。
- P-5 新鲜度显示＋P-9 版本显示：合一张小票（状态行文案层）。
- P-6 纯前端差分曲线：单独维护票（若只做本地差分层）。

**需产品票（新增本地只读路由，先立字段/边界契约再开工）**
- P-2 看门狗状态文件＋`/watchdog/status` 路由＋UI 卡：涉两进程新增交接物（文件 schema、新鲜度语义、缺文件三态），须先登记契约再实现；不改看门狗"只拉起＋探活"本体，不触 NAS 契约。
- P-3a `/report` 只读路由：涉 data/ 暴露边界（哪些文件可出、缺文件形态、是否含 usage-data.js 中的按人数据——局域网暴露面口径需要人类确认），建议产品票＋呈拍一条。

**需一次性运维核对＋文档票**
- P-7：先核实在岗官方页是否仍带注入行（运维核对，非代码），确认后再排归档退役票（CHANGELOG＋tag＋README 第六节收口）。

**顺带搭载**
- P-8 一行级竞态修正：挂到任一后端票顺带做，不单独立项。

**暂缓/观察**
- P-10、以及 P-3b（日报线程自动重跑 html_report）——等 P-3a 落地后看真实使用行为再议。

**契约红线复述（本清单全部遵守）**：以上无一触碰 /gateway/status envelope 五字段与 ports 行闭集、/v1/capabilities、/health、/ports 的 NAS 消费形态；/ext.json 侧仅允许"新增可选键"方向的扩展（P-6/P-9），禁改既有键语义；所有新路由维持"本地路由不达上游、不产账本行"边界（collector_proxy.py :50-52）。

---

## 附：证据索引（关键引用）

| 断言 | 实物 |
|---|---|
| 每秒三路轮询 | monitor/monitor.js :27 TICK_MS, :775-784 |
| GPU 采样 2s／dmon ~1.4s | monitor/monitor_ext.py :73 GPU_INTERVAL, :298-303 注释 |
| /ext.json 只读快照 | monitor_ext.py :28-29 设计声明, :411-413 snapshot(), :602-603 answer() |
| 闸观测推式桥＋30s 新鲜度 | monitor_ext.py :75-94, :561-565；collector_proxy.py :993 |
| /metrics 透传＋key 回退 | collector_proxy.py :1049-1083（:1053-1059 env 补 key） |
| /gateway/status 闭集锁 | :506-545 payload；tests/selftest_gateway_status.py GS-1/GS-2 :71-103 |
| 看门狗无 HTTP 面／心跳 10min | gateway/ledger_watchdog.py :126-134, :896-903, :892-894 |
| 网页报表手动生成、无 8080 路由 | reporting/html_report.py :396 页脚；README :158, :165-168, :185；monitor_ext.answer() :596-618 路由清单 |
| 日报自动线程 | collector_proxy.py :1109-1124；data/daily-report.log 实据 |
| ext.js 退役过渡口径 | monitor_ext.py :612-616；README :210, :223 |
| 未验证券 | usage-report.html 的局域网访问方式；浏览器隐藏页节流行为；selftest_monitor.py 是否锁 /ext.json 键闭集；在岗官方页注入行是否已移除 |

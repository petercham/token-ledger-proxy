# 完工回执 · INTK-0001 台账分账＋计数分离（回流四型＝完成）

- 席位＝工程师席 engineer-2（重建实例，前一实例宿主崩溃中止）· 2026-12-10/11
- 真源＝`.collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md`（sha256 c9315d33…，含 §六 rev1 V5′ 裁定）· 租约＝INTK-0001 hash fcd30ef9…（leases.jsonl 在飞笔在册）
- 基线 ANCHOR＝`083f02e` 现读复核坐实；本回执＝完工回流件口径。

## 一、改动面清单（＝变更面闭清单五枚逐一对应）

| 闭清单枚 | 落点 |
|---|---|
| 1 写面 | `gateway/collector_proxy.py`：POST 顶闸 rec401 与 GET 兜底闸 rec401 改经 `Handler.reject_rec = Recorder(out, "rejects")`（沿 gate-events :1771 先例＝零新机制）落 `rejects-{day}.jsonl`；rec401 字段集增 `method`（POST/GET），既有字段零删减；stdout `auth reject` 计数行保留＝审计义务不减 |
| 2 读面 | `_ledger_page`：rows 跳过 `auth_reject: true` 行（含当日 requests 日文件存量旧拒行＝读取侧按行 marker 过滤，不回填不改写历史）；total 由物理 `\n` 计数改按行过滤计数（64 KiB 前向分块＝内存有界纪律不变）；字节游标与分页语义零变化 |
| 3 计数面 | `/ledger-recent` 响应新增 `auth_rejects` 字段＝rejects 日文件行数＋requests 日文件存量拒行数；台账视图顶部新增「今日鉴权拒绝 N 条」（`#req-rej` 按钮面） |
| 4 查看面 | 新只读端点 `GET /ledger-rejects?limit&before`（`_ledger_rejects_page`＝同款有界游标分页）；不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`＝default-deny 按分流位置覆盖（placement 即保证沿 LEDGERALL S-2）；前端拒绝查看面复用现表壳（method 小字进时间列＝GET/POST 可辨；复用 st-btn 类＝monitor.css diff＝0） |
| 5 版本面 | `GATEWAY_VERSION` rev17r→rev17s；CHANGELOG 新节＋MANIFEST §2.47 各挂 INTK-0001 |

改动文件＝`git diff --name-only 083f02e` 全集：`gateway/collector_proxy.py`、`monitor/monitor.js`、`monitor/monitor.html`、`tests/selftest_proxy.py`、`tests/selftest_monitor.py`、`CHANGELOG.md`、`MANIFEST.md`（＋本回执＋`.collab/evidence/` 三枚取证件）。

测试面同步（判据在册最小集）：LEDGERALL ③-1 `total 251→250`／③-1b `count 251→250`（直修单 V2 钉死唯一既有断言同步位）；INTK-0081 A wrong-key 锁读数源改 rejects 文件（新 helper `reject_rows`/`find_rej_row`＝断言面零改）；selftest_monitor 既有锁面零触碰，node smoke 桩 IDS 四组补 `req-rej`（keep-in-sync 注释义务沿 2.46 先例）。

## 二、V 系逐条读数（命令原文在 .scratch 日志，收尾清零＝读数照登本件）

- **V1 闭集核验＝PASS**：`git diff --name-only 083f02e`＝上表七文件＝path_globs 白名单外集 0。untracked 逐枚归因：`.collab/evidence/20261210-ledgersplit-{ledger,rejects}-1400.png`＋`-readings.json`＝本席取证件；`.collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md`＋`.collab/drafts/INTK-IN-20261210-LEDGERSPLIT.md`＝开工快照即在场的本单登记面（非本席产出）；`.collab/config/`＝开工快照即在场的既存 untracked（非本席产出，如实照登）；`.scratch/INTK-0001/` 完工清零。
- **V2 审计不少账锁＝PASS**：selftest_proxy 现跑——`INTK-0001 V2` 锁 PASS＝GET(/favicon.ico)＋POST(wrong key) 各一拒 → rejects 日文件恰多 2 行（methods=['GET','POST']）＋requests 日文件零增长（requests_growth=0）；LEDGERALL ③-1 total=250／③-1b count=250 同步读数落绿。
- **V3 台账净面锁＝PASS**：注入 2 枚存量 auth_reject 行后 `/ledger-recent`——rows 内 auth_reject 行数＝0、total 不含拒行（③-2 三页 disjoint/monotonic 既有锁不恶化＝PASS 读数在册 pages=100/100/50 monotonic=True）。
- **V4 计数与查看面锁＝PASS**：`auth_rejects`=17＝rejects 文件 15＋存量 2（求和构造对账 PASS）；`/ledger-rejects` 免 key 401 字节对等＋带 key 200（total=rejects 文件行数 18，methods 含 GET/POST）；grep 计数 `_AUTH_ALLOW`＝1、`_PROBE_ALLOW_ROUTES`＝1（两闭集零改动）。
- **V5′ 五套对开工快照零增长＝PASS**（§六 甲案口径）：
  - 开工快照（当轮现跑，前实例日志仅引用未抄·现跑复核一致）：registry 6/6 绿；daily_report 15/15 绿；proxy 75/75 绿（gate:3rd stream survives full queue with heartbeats＝flaky 集在册：前实例 run1 红 run2 绿＋本席开工跑绿）；monitor 78/80 失败行集合 {`ext.json optional key gate_at only`, `ext.json without a fresh push carries neither gate nor gate_at`}；gateway_status 15/18 失败行集合 {GS-2, GS-4, GS-5}。
  - 完工复跑：registry 6/6；daily_report 15/15；proxy **78/78**（三枚新锁入列；两跑皆绿）；monitor 78/80 失败行集合＝开工快照逐枚同集合；gateway_status 15/18 失败行集合＝开工快照逐枚同集合。**新失败枚＝0。**
  - 如实登记一处中间读数：完工前中间跑（proxy-run2）曾红一枚 `Content-Encoding relayed + usage still accounted`（该锁读 `rows[-1]` 无轮询＝写盘滞后时序面，与本单改动面零交叠——它读的是 POST 用量行，非拒行）；随后两跑（run3＋验收终跑）皆 78/78 PASS＝登记为 flaky 候选观察项，不入判红面（验收终态对开工快照零增长成立）。
- **V6 真机取证＝PASS**（throwaway 19099 实例＋假引擎＋Edge headless=new，非在岗 8080）：
  - 证件＝`.collab/evidence/20261210-ledgersplit-ledger-1400.png`（台账视图：DOM 40 行、零「拒」徽章、零 favicon/none 拒行、顶部按钮「今日鉴权拒绝 10 条」）＋`20261210-ledgersplit-rejects-1400.png`（拒绝查看面：行内 `none /favicon.ico GET`／`c2b62a05 chat/completions POST`＝GET/POST 可辨；页脚自报 rev17s）＋`20261210-ledgersplit-readings.json`（对账读数）。
  - 计数对账＝显示 N=10＝rejects 日文件 8 行＋requests 日文件存量拒行 2＝reconciles=true（浏览器页带 key 运行，读数期零新增 401；seed 期构造 GET×2＋POST×1 真 401＋页自身运行期 GET 拒行 5＝审计链全量在册）。
- **V7 契约红线锁＝PASS**：`git diff 083f02e -- monitor/monitor_ext.py gateway/switch_proxy.py gateway/paths.py gateway/ledger_watchdog.py reporting/ monitor/monitor.css`＝逐件 0（--stat 空输出）；monitor.js 属闭集内改动在册。
- **V8 版本与登记＝PASS**：`grep -c 'GATEWAY_VERSION = "rev17s"' gateway/collector_proxy.py`＝1；CHANGELOG/MANIFEST 各含 INTK-0001 节。

## 三、遗留项（既存红灯·§六 裁定口径·不入本单判红面）

1. monitor 两枚 gate_at 断言红＝`ext.json optional key gate_at only`／`ext.json without a fresh push carries neither gate nor gate_at`（锚点＝tests/selftest_monitor.py:1493-1509 精确集合差集锁；归因指针＝DF-INTK-20261210-LEDGERSPLIT.md §六-2＝断言侧缺陷，修归主理排另案）。
2. gateway_status 三枚红＝GS-2／GS-4／GS-5（锚点＝tests/selftest_gateway_status.py:86 六键闭集锁 vs collector_proxy.py:657 rev17l engine_live 在册功能键；归因指针＝§六-1＝旧案重挂提醒主理）。
3. proxy `gate:3rd stream survives full queue with heartbeats`＝flaky 集（两跑互验在册）。
4. proxy `Content-Encoding relayed + usage still accounted`＝本轮观察到一次红后连续两跑绿＝flaky 候选如实登记（见 V5′ 段）。

## 四、过程如实登记

- 开工初段 `collector_proxy.py :700-1040` 与 `selftest_proxy.py :2120-2160/:2340-2460` 读取被宿主敏感值共享闸门拒绝＝已按纪律发四字段求助包×2 并转入非阻塞准备（零写等待）；主理放行落地后现读复核全部坐实再动工。求助包解除登记。
- 架构钉锚点全部现读复核成立（rec401 :1346-1349/:1631-1635、Recorder 缺省 prefix、gate-events 先例 :1771、_ledger_page :859/:870/:929-936、rec401 无 method 字段）。
- 施工中发现 `_lget` 帮助器自带 key＝V4 免 key 401 探针改裸 `conn()` 直发（测试形制修正，非断言放宽）。
- 禁 git 写操作除本完工 commit 外零触碰；不 push（归主理）；在岗 8080 换 rev17s＝主理候窗部署动作，本席零碰。

## 五、commit

- 见 git log（信息含 INTK-0001）：功能件 commit＋collab 登记件 commit（沿 INTK-0079 两笔先例）。commit hash 以回报消息为准（本件落盘先于 commit）。

—— 工程师席 engineer-2 · 回流四型＝完成 · 2026-12-11

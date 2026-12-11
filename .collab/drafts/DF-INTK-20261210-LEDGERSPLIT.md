# INTK-0001 台账分账＋计数分离 · 直修单（不出票·不上签字链）

> 出品席位＝架构席（顾长远）·2026-12-10 · 开端 ANCHOR＝`083f02e`（当轮 `git rev-parse --short HEAD` 实跑）
> 依据＝`.collab/drafts/INTK-IN-20261210-LEDGERSPLIT.md`（INTK-0001，sha256＝`27952d6fe3a6319a9c332851997712df80af4ac62fb1b45290d69a1907b9dff2`）
> 形制真源＝skills/sop/references/cross-instance-protocol.md R6（只指不搬）；判定判据真源＝lead 卡「需求进入通道路由」表审查审计行（只指不搬）。

---

## 一、通道判定登记（架构席判·两问归席·主理不代判）

**范畴先判闸**（R6.1a）：本轮无在飞施工票（`.collab/ledger/` 租约台账无在飞笔；tickets 族 OPS 诸票均已闭合）＝「加改动挂在在飞票范畴内」案型不成立 → 入「需求进入通道」侧审查审计行直修分流判定。两制定序申明：范畴闸判票之有无（本笔＝零新票），非替代非并集。

**直修双轨档三条件逐条核**：

1. **成文判据＝PASS**：决策者审计戳破原话逐字在册 INTK-IN-20261210-LEDGERSPLIT.md（INTK-0001 登记笔＋哈希在册），改向已由决策者选定＝选项①「分账＋计数分离」。
2. **真根因已由取证钉死＝PASS**（本席当轮现读复核，主理锚点全部坐实）：
   - POST 面 `gateway/collector_proxy.py:1346-1349`：`rec401 = {... "error": 401, "auth_reject": True, "route": path}` 经 `self.recorder.write(rec401)`（:1349）写出；
   - GET 面 `:1631-1635`：同构 rec401 同一 `self.recorder.write`（:1635）；
   - 两者同实例＝`Handler.recorder = Recorder(out)`（:1767，缺省 prefix＝`requests`），Recorder.write 按日开 `{prefix}-{day}.jsonl`（:116-136）→ 拒行与用量行同本 `requests-{day}.jsonl`＝污染本体①；
   - `/ledger-recent` 页面＝`_ledger_page`（:859 起），路径＝`recorder.dir + requests-{day}.jsonl`（:870），total＝日文件**物理行数**前向 `\n` 计数（:929-936）＝拒行必然入总数＝污染本体②；
   - 台账行无 method 字段（现读 rec401 两面字段集＝ts/src/model/key/fp/ip/error/auth_reject/route）＝GET/POST 不可分辨＝污染本体③。
   - 副臂（零设计裁定面）亦并行成立：方向已由决策者裁定（选项①三档呈拍在册），残余＝命名/机制/锁同步＝技法面，设计裁定面零残留。
3. **零契约变更＝PASS**：NAS/引擎契约面（`/v1/chat/completions`、`/v1/messages`、`/capabilities`、`/gateway/status`、`/ext.json`、`/health`、`/metrics`、`/slots`、`/ports`）零触碰；`/ledger-recent` 与新增拒绝只读端点＝内部监控面（沿 OPS-1208-LEDGERALL 票头在册口径「新增只读端点属监控面扩展」），行为改动与消费方 monitor.js 同一变更集内完全同步；台账表列结构与分页机制由决策者不可动项钉死＝对外可观察面守恒。

**结论＝直修档适用成立**：intake 记账（INTK-0001 已在册）＋工程师席直修（租约经 lease-issuer 以 INTK-0001 号签发）＋取证验收（渲染面真机工件必交）；不出票、不上六节点签字链。不出票理由＝需设计裁定（零）∨需跨席协调（零——gateway/monitor/tests 三面同归工程席一席）∨契约变更（零）三皆不成立，票链留存条件不触发。

---

## 二、直修单（R6.1 形制三要件）

- **单头 intk 号**＝INTK-0001
- **取证锚**＝§一条件2 钉证指针组（行号＝当轮现读，非引旧）
- **零契约申明**＝对外契约面零变化；内部监控面变化＝/ledger-recent 行面与总数口径＋新增拒绝只读端点＋monitor 查看面，全部同变更集自同步。

### 本轮不可动项（R6.2 参数级闭集·承接决策者既有裁面，逐枚照登）

1. 台账页「最近请求」表既有列结构（时间/状态/输入/复用/输出/预填充 T/S/解码 T/S/显存命中率）与分页机制（limit≤500、before 字节游标）＝零变化。
2. 401 审计记账义务不可删（OPS-1208-GWKEYAUTH S-2 设计内行为）：每次拒绝仍必落一行记录＋`[gateway] auth reject` 状态行 print 保留＝只改落盘去处与展示面，不减审计。
3. 拒面记录新增字段必含 `method`（GET/POST 可分辨）。

### 变更面闭清单（R6.3 属性级·完工回报唯一口径·清单外属性变化＝未报备＝回报失真）

1. **写面**：两回收401 落盘从 `requests-{day}.jsonl` 改落独立日志（建议名 `rejects-{day}.jsonl`；机制沿 gate-events 先例＝第二个 Recorder 实例 `Recorder(out, "rejects")`，:1771 同款形例＝零新机制）；rec401 字段集增 `method`（POST 面＝`"POST"`、GET 面＝`"GET"`），既有字段零删减。
2. **读面**：生效后 `/ledger-recent` 的 `rows` 与 `total` 即刻不含任何 `auth_reject` 标记行——**含当日 switch 前已写入 requests 文件的存量拒行**（当日即净，不待换日；过滤手段归技法面，字节游标与分页语义零变化）。
3. **计数面**：台账视图顶部新增「今日鉴权拒绝 N 条」一行；N＝今日鉴权拒绝事件全量真值＝rejects 文件行数＋当日 requests 文件存量拒行数（构造锁见 §四 V4）。
4. **查看面**：拒绝行独立查看面在场（经新增只读端点取数；行面可辨 route＋method＋ts＋key/fp/ip）。
5. **版本面**：`GATEWAY_VERSION` rev17r→rev17s（功能性改动＝:90 注释定义 each functional change bump，必 bump）；CHANGELOG/MANIFEST 登记节挂 INTK-0001。

渲染需求若越出本清单（如需动 css）＝越界＝停手回报主理，不得自行扩面。

---

## 三、施工面路径集（租约请求·以 INTK-0001 号签发·报主理经 B2/lease-issuer 实例化）

```
path_globs：
  gateway/collector_proxy.py
  monitor/monitor.js
  monitor/monitor.html          （首选 diff＝0——复用既有 #req-totals 面＋既有表行面即 js 可办；确需增元素方动用）
  tests/selftest_proxy.py
  tests/selftest_monitor.py
  CHANGELOG.md
  MANIFEST.md
  .collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md   （本单本体·登记面·不计施工 diff）
  .collab/evidence/**                              （真机取证存档面·只增不改他件）

deny_globs（越界即拒）：
  monitor/monitor.css、monitor/monitor_ext.py、monitor/ext.js、monitor/monitor-sprite.svg、
  gateway/switch_proxy.py、gateway/ledger_watchdog.py、gateway/paths.py、
  reporting/**、
  tests/selftest_gateway_status.py、tests/selftest_registry.py、tests/selftest_daily_report.py、tests/selftest_watchdog.py、
  config*.json、data/**、logs/**、docs/**、README.md、INSTALL.md、
  .collab/tickets/**、.collab/decisions/**、.collab/ledger/**
```

架构签注值（供 lease-issuer `--countersign`）＝`architect:INTK-0001-LEDGERSPLIT`（签注格式约束＝COUNTERSIGN_SIGNER 前缀校验在册）。

---

## 四、验收（取证工件＋回流件口径·全机械可判）

> 母本仓根跑，基线＝ANCHOR `083f02e`；回执逐条附命令原文与读数；禁 git 写操作。

- **V1 闭集核验**：`git diff --name-only 083f02e` 过滤 §三 path_globs 白名单外集＝**0**；untracked 逐枚归因照登＝本单、`.collab/evidence/` 新增取证件、`.scratch/INTK-0001/`（完工清零后不在场）。
- **V2 审计不少账锁**：selftest_proxy 现跑——POST 面错误 key 一次＋GET 面无 key 一次 → `rejects-{day}.jsonl` 各多一行（共 2），行内 `method` 值＝`"POST"`/`"GET"` 各 1；同时刻 requests 日文件行数零增长。既有 LEDGERALL ③-1/③-1b 锁读数同步（`total` 251→250、keyless probe 拒行入 rejects 断言新增）＝**唯一既有断言同步位**，其余既有断言零改动。
- **V3 台账净面锁**：注入含 `auth_reject` 存量行的日文件后 `/ledger-recent`——`rows` 中无 auth_reject 行、`total` 不含拒行；分页 disjoint/monotonic 既有锁不恶化。
- **V4 计数与查看面锁**：`/ledger-recent` 响应含拒绝计数字段，值＝rejects 行数＋当日 requests 存量拒行数（构造两枚验证求和）；新拒绝只读端点＝带 key 200／免 key 401 字节对等（default-deny 沿 LEDGERALL S-2「placement 即保证」形制＝不入 `_AUTH_ALLOW`）。
- **V5 五套回归全绿＋最小锁同步**：selftest_proxy、selftest_monitor、selftest_gateway_status、selftest_registry、selftest_daily_report 退出码均 0；monitor 侧 LEDGERALL 两源锁（selftest_monitor.py:399-417，含 `auth_reject` 徽章行断言）＝**徽章行保留零触碰**（拒行退出台账视图后该行天然惰性，锁天然绿）＝monitor 既有锁零同步预期；若施工判定须拆徽章行＝停手回报。
- **V6 真机取证（渲染面＝直修档真机必交）**：两截图＋读数 JSON 落 `.collab/evidence/`（前缀 `20261210-ledgersplit-`）——①台账视图截图：无 `none` 模型行／无拒行，顶部见「今日鉴权拒绝 N 条」且 N＝rejects 行数＋存量拒行数对账读数；②拒绝查看面截图：GET/POST 可辨。任一缺＝该枚 FAIL，仅 js 静态锁不算 V6。
- **V7 契约红线锁**：`git diff 083f02e -- monitor/monitor_ext.py gateway/switch_proxy.py gateway/paths.py gateway/ledger_watchdog.py reporting/ monitor/monitor.css monitor/monitor.js`（monitor.js 例外于 css 外——js 属闭集内）＝即逐件：monitor_ext.py／switch_proxy.py／paths.py／watchdog／reporting/**／monitor.css diff＝**0**；`_AUTH_ALLOW`（:724）与 `_PROBE_ALLOW_ROUTES`（:735）两闭集零改动（grep verbatim 计数各＝1）。
- **V8 版本与登记**：`grep -c 'GATEWAY_VERSION = "rev17s"' gateway/collector_proxy.py`＝1；CHANGELOG/MANIFEST 各含 INTK-0001 节。

完工回执＝回流件口径四型（回执四要素沿回执模板·只指不搬）回报主理；commit 归主理程序，施工席不 push。

---

## 五、已知边界与如实登记

- `reporting/daily_report.py`「失败计数」依数据源自动生效：分账后新日报告天然不含拒行；历史日不回改、不回填。日后若决策者要把拒绝事件纳入报告口径＝另票，本单不预修。
- `gateway/switch_proxy.py` 的 quiet-window 判定已自跳 auth_reject 行（该文件内注释在册）＝分账后行为天然保持，diff＝0（V7 钉）。
- **基线读数诚实登记**：本席本轮现跑五套 selftest 之尝试被用户拒绝对模型共享该输出（敏感值拒绝）＝五套基线计数不在本单在册，改由施工席当轮现跑对钉（V2/V5 首步＝基线现跑读数照登，禁抄旧数）。
- 投递前对账槽行＝不适用（本单不引用 claim 登记表实例件内主张——全部锚点＝本仓代码现读行号＋链上登记件在册读数）。
- 临时工作物只落仓根 `.scratch/INTK-0001/`，完工前清零；禁磁盘根裸路径／宿主 Temp 区／仓外自建目录。
- 执行席＝工程师席新鲜单实例（同席禁多实例）；架构席零碰代码本体；跨席交互一律经主理人。

—— 架构席 · DF-INTK-0001 v1 · 2026-12-10 · ANCHOR `083f02e`

---

## 六、rev1 · V5 基线红灯口径裁定（架构席判据生产权·append-only·§四 V5 正文零回改）

**事实登记（工程席回执＋本席现读复核）**：锚点 `083f02e` 干净树两跑对钉——registry／daily_report 绿；proxy＝gate:3rd stream heartbeats 时序 flaky（run1 红 run2 绿）；monitor＝两枚同枚两跑红（ext.json `disk` 键入 gate_at 精确差集断言）；gateway_status＝GS-2/GS-4/GS-5 两跑红（ports 行键闭集外多 `engine_live` 键）。三处均在 INTK-0001 变更面闭清单与 deny 面外。

**裁定＝甲案「基线不劣于」口径，V5 语义改写如下（本段为准，V5 原文降格为基线理想态描述）**：

- V5′ 每套套＝开工时点当轮现跑登记**失败行集合快照**（逐枚失败 rec 名具名，禁只记计数）；完工验收复跑同套，判据＝**失败行集合对开工快照零增长**（新失败枚＝红；既存枚复现＝不劣＝绿判）。
- 时序 flaky 枚处置＝两跑互验：同枚两跑一红一绿＝登记 flaky 注记（rec 名＋两跑读数），验收复跑该枚再红但落在开工已登记 flaky 集内＝不劣不判红。
- 既存确定性红灯＝**如实登记遗留项随回执**（rec 名＋锚点＋归因指针），不入本单验收判红面。

**理由**：①先例在册同构——OPS-1208-GWABSORB 票面 :9 开端读数已登「gateway_status 15/18 在岗红＝GS-2/GS-4/GS-5＝rev17m engine_live 键面既成漂移未同步测试，归因照登」＋:214 H-3 既裁「归主理另案，本票验收按对基线 15/18 不恶化口径」＝同款红灯同款口径已走过一遍，本单沿例不另立。②乙案（先修基线再验收）违直修档轻量原则：两枚红灯与本单改动面零交叠，纳入＝扩变更面闭清单＝撞 R6.3 唯一口径＋需新租约触 deny 面＝成本倒挂。③丙案＝甲案加登记簿，实质同判；甲案自带登记面（失败集合快照随回执），不另立簿。

**缺陷归属面裁定（只定归属不修，修归后续票/主理排程）**：

1. **GS-2/GS-4/GS-5＝断言过时，代码侧为真源**。现读钉证：`gateway/collector_proxy.py:657` 注释在册「rev17l transition alias…NAS may migrate to this」＝`engine_live` 系 rev17l（2026-12-08 用户裁定）登记在册的功能性键（OPS-1208-GWABSORB 票面多处互指），非漂移事故；`tests/selftest_gateway_status.py:86` 行键闭集锁仍按六键旧面＝测试面未随 rev17l 同步。H-3（GWABSORB :214）既裁「归主理另案直修」——**该另案未执行，红灯存续至 083f02e＝旧案重挂提醒主理**，处置权在主理（直修或缺陷票），不挂 INTK-0001。
2. **monitor 两枚 gate_at 断言＝断言侧缺陷（过时＋脆弱形制双因），代码侧为真源**。现读钉证：`monitor/monitor_ext.py:487` `out["disk"]` 系磁盘 I/O 卡功能键（文件头注 :7 在册＋monitor.js 磁盘卡渲染＋selftest_monitor.py:369 自锁 disk subs 渲染在场）＝`disk` 为登记在册合法键；`tests/selftest_monitor.py:1493-1509` 两枚断言以**精确集合差集**（`keysB - keysA == {"gate","gate_at"}`／`set(snapN.keys()) == keysA`）钉 ext.json 顶层键＝任何合法新增键必碎该锁＝形制本身对键面演化零容忍，属断言脆弱性叠加未随 disk 键上线同步。引入笔未由本席钉至 commit（归因归后续票 pickaxe），归属面裁定＝tests/selftest_monitor.py 断言面。
3. **proxy gate heartbeats 枚＝时序 flaky 登记**，非代码性（工程席两跑互验在册），入 V5′ flaky 集。

**对租约影响＝零**（裁定不扩写集不触 deny；遗留两枚修归主理排另案，届时另租约）。

—— 架构席 · DF-INTK-0001 rev1（V5′ 裁定段）· 2026-12-10

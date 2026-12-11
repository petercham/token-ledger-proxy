# OPS-1211-KEYPULL — NAS key 快照接收腿（只喂标签归因覆盖层，零喂鉴权键环）（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`OPS-1211-KEYPULL`
- 票名：新增 key 快照接收腿＝定时 pull 供给侧下发端点 → 运行树快照册落盘 → 只作 `key_identity` 标签归因回退层；鉴权键环零喂；腿停用或供给侧不可达时本面行为＝现势字节对等
- 票型：**维护票（微档·rev bump＝GATEWAY_VERSION rev17t→rev17u 候选·施工票通道）**——新增功能面（出站拉取腿）＋标签层扩展，非缺陷修复
- 来源＝INTK-IN-20261211-KEYDIST 在册 R-2 路由条款（`.collab/drafts/INTK-IN-20261211-KEYDIST.md` :19「供给侧就绪知会到达即开接收腿维护票」）；触发实例＝INTK-IN-20261211-KEYDIST-SUPPLY 收件登记（INTK-0002，sha256=`6f2302c1db38c7ce78c75ef80a0e651da1c6c5e0b1ec8a6c1318a03fe16bc4c9`；供给侧原件＝compute-pool-gateway 仓 `.collab/outbox/EXT-llmproxy-keydist-supply-ready-2026-12-11.md`＝只指针引用不复写）；供给侧活度/形状/fp 律对齐/token 载体四组实值读数＝沿 INTK-SUPPLY 件「本面实证核验」段在册（本席不复跑外部端点）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`1cc01e2`（`git rev-parse --short HEAD`）；`git status --porcelain`＝**2**（两枚未跟踪登记面件＝INTK-IN-…-KEYDIST-SUPPLY.md＋OPS-1211-SWITCH-WINDOW-RUNBOOK.md，均不入本票写域）；`wc -l gateway/collector_proxy.py`＝**1872**；`wc -l gateway/keyauth.py`＝**217**；`wc -l tests/selftest_proxy.py`＝**2690**；`GATEWAY_VERSION = "rev17t"`（collector_proxy.py :104 现读）；主套当轮实跑 selftest_proxy **81/81 PASS**（`python tests/selftest_proxy.py`，退出码 0）。
- 关键现势钉点（本席现读）：本面标签优先级链＝`keyauth.key_identity`：①册内 label（`ring.get(fp)` :73-75）→②config `key_labels` 兼容覆盖层（:77）→③fp 自身（:77 兜底）；键环＝`key_ring(cfg)` 读 `auth_key_files` 各册 mtime 热读并集（:127-161）＝fp 册形制（OPS-1211-KEYSYM ②枝甲已落盘）；`load_keybook` 已含"_usage"载体行跳过＋脏行跳过（:116-123）。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 通道判定登记（直修双轨档逐条核·主理工作单指令项）

直修档适用面＝缺陷戳破＋最小改戳破点。逐条核：①本单无被戳破的失败主张——R-2＝新诉求非缺陷（INTK-0001 收件登记已钉双诉求分流，R-1 已闭合销账）；②有新增功能面＝出站拉取线程＋新 config 键族＋标签链扩展（非缺陷戳破的最小改动形态）；③需验收锁扩展（新 rec＋零差分反锁）；④含跨机况面接线（token 注入＋config 键）需租约框定。四枚均不贴合直修口径＝**直修双轨不适用，出维护票**。维护票准入＝轻量工作分支（载体施工票通道、通道五类口径不变、准入四判据），未达判据转流程变更票重审。

### 分档判据读数（微档入档）

- 声明闭集文件数＝**5**（gateway/keyauth.py、gateway/collector_proxy.py、tests/selftest_proxy.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中（同族先例＝OPS-1211-KEYSYM 五文件面入微档）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证·轻量档口径＝体例四查全列＋引用面必查，本体/链条面按射程申报）

1. **零对外契约变更**：401 报文字节对等面（`_AUTH_401_BODY`）／成功转发路径／SSE 纪律／白名单闭集／台账表列结构与分页机制／/capabilities·/ext.json·/gateway/status 键面——全部零动。新增行为＝**出站** HTTP GET（非入站契约面）；新 config 键缺省全停用＝不升键＝行为与现势对等。NAS 契约冻结裁定在册沿守。
2. **口径已裁**：方向与四契约点（全量快照 fp8→label＋"_usage"版本行／pull 向／订阅 token 校验头 X-Subscribe-Token／零明文）已由契约真源（对面仓 TK-KEYDIST-20261211-design，只指不搬）与供给侧就绪知会裁死；本席裁**落点枝**（见②核心裁点）；候裁两枚＝标签权威优先级（PD-1，跨面权威语义归决策者）＋rev 占号（PD-2，主理放行拍）。
3. **可机械验收**：③节＝闭集核验＋主套只增不减＋鉴权链零差分反锁＋拉取/标签/隔离/停用/纯度六组行为锁＋回归对快照＋编码锁。
4. **不触真源与邻面**：`monitor/**`、`reporting/**`、`bootstrap.py`、`config.json`（不入仓）、`data/**`、`logs/**`、四邻测试套、`docs/**`、生产树（`D:\Strata-toolkit\token-ledger-proxy`）、在岗 8080/8787、对面两仓（compute-pool-gateway／comfy-split-gateway 全路径）——零触碰。

### 影响面分析必答栏

- 装载面变化：collector_proxy.py 增 keydist 拉取 daemon 线程（`daemon=True` 先例＝`_report_scheduler_loop` :1851 形制）＋四 config 键读取；keyauth.py 增 `snapshot_labels(cfg)` 回退腿（mtime 守卫缓存＝`KEYS_CACHE` 先例形制）＋`key_identity` 优先级链末端插入一层回退。
- 用户会话面变化：带 key 会话的鉴权判定**零变化**；变化仅在台账/报表署名面＝某 fp 若本地无 label 而快照有 label，归因从 8 位码变为快照 label（报表口径变化＝PD-1 相关，随优先级呈拍）。
- 反例枚举（明确不影响面）：①`auth_ok`／`auth_ok_decide`／`key_ring` 三函数体零差分（③-4 机械反锁）＝default-deny 闸、fail-closed、键环比对语义零触；②台账行字段结构、rejects 分账、分页游标零触；③白名单/探活/401 报文零触；④无新增入站端点（手动刷新端点自决不建，理由见②S-5）。

---

## 票体（自包含·四字段）

### ① 目标

本面建成 NAS key 快照接收腿：按间隔从供给侧下发端点 pull 全量快照（fp8→label 平铺＋"_usage"载体行），原子落盘运行树快照册，**只**作 `key_identity` 标签归因回退层；鉴权键环零喂入；`key_snapshot_url` 为空（缺省）＝腿整体停用＝本面行为现势对等。终态一句：联调开闸时本面可消费供给侧归因，且供给侧任何故障形态对在岗鉴权零影响。

### ② 规格

**S-1 config 键族（config.json 机况面；本票只改代码读取面＋释义候裁）**

```
key_snapshot_url            缺省 ""      ＝下发端点全 URL（空＝腿停用；禁硬编码地址，DEC-HOST-20261207-NO-HARDCODED-PATHS）
key_snapshot_file           缺省 "data/key-snapshot.json"（运行树，不入 git）
key_snapshot_token          缺省 ""      ＝本面专属订阅 token（供给侧人递；纯入 config.json＝不入 git 先例面；禁入代码/日志/台账/报错回显；env 载体不采＝与本机况面 config 键纪律一致，本席自决不列候裁）
key_snapshot_pull_interval_s 缺省 3600   ＝>0 生效；启动首拉一次，此后按间隔
```

**S-2 拉取面（居 collector_proxy.py 本体，不入 keyauth＝网络/调度面属策略面；OPS-1211-KEYSYM「策略面不入 keyauth」对称口径）**

- daemon 线程 `name="keydist-snapshot-pull"`，`daemon=True`（先例 `_report_scheduler_loop`）；线程主循环**总 catch 包装**（P0 纪律沿册：任何异常不得杀进程，异常→stdout 状态行→下轮继续）。
- fetch＝`urllib.request`（本面 :66 `urlreq` 先例）GET，头 `X-Subscribe-Token: <token>`，timeout 10s。
- 失败闭集＝非 200／`urlerr.HTTPError`／OSError·timeout／JSON 解析失败／顶层非 mapping：任一命中＝**保留旧快照文件不动**，stdout 状态一行（仅含失败类型名＝`type(exc).__name__`/状态码；**零 token 回显**）；下轮再试。供给侧不可达＝零影响沿用本地册＝不阻断任何在岗鉴权（③-3a/3e 锁）。
- 成功＝响应体 JSON 顶层 mapping 直筛后**原子写**（同目录 tmp＋`os.replace`）；形制过滤沿 `load_keybook` 语义：脏行（非 8hex 小写键／非空串 label）跳过不写；`"_usage"` 行**原样保留落盘**（见 S-4）。日志与台账零 key 明文零 token。

**S-3 标签读面（居 keyauth.py，纯读零网络）**

- 新增 `snapshot_labels(cfg)`：读 `key_snapshot_file`，mtime+size 守卫缓存（`KEYS_CACHE` 先例形制）；行过滤沿 `load_keybook`（"_usage"跳过、脏行跳过）；返回 `{fp: label}` 或 None（不可读＝None＝回退层缺席＝现势行为）。
- **路径单用途负锁**：`key_snapshot_file` 出现在 `auth_key_files` 路径集＝拒绝读（返回 None）＋状态行一次性——快照册不得兼作闸册（快照 payload 形制与 fp 闸册同形，运营误接线会把供给侧 fp 喂进键环＝本锁机械封堵该面；键环函数体本身零改，见③-4）。
- `key_identity` 优先级链插入回退层（缺省实现＝PD-1 候选甲）：册内 label → config `key_labels` → **snapshot label** → fp 自身。链插入点写成单行回退腿＝PD-1 改裁只动该行＋锁随勘。`key_identity` 总 catch 面零改（快照读异常被既有总 catch 吞＝降级 fp，不 drop socket）。

**S-4 `_usage` 行处置**：落盘原样保留（供给侧语义自决＝收件面同样不解析不解释不消费）；不进闸面（`load_keybook` 下划线载体行先例跳过）；不进标签层；不进日志/台账。

**S-5 手动刷新端点＝自决不建**（架构席裁量登记）：定时拉（缺省 3600s）＋启动首拉已覆盖联调需要；入站端点＝新攻击面＋鉴权分流新增面，YAGNI。联调期若需即时刷新＝改主配置换窗或重启进程（机况面工序归主理）。

**声明闭集（本票唯一可写面）**：`gateway/keyauth.py`、`gateway/collector_proxy.py`、`tests/selftest_proxy.py`、`CHANGELOG.md`、`MANIFEST.md`（票本体草稿态居 `tickets/drafts/`）。

**禁动面（零触碰清单）**：`auth_ok`／`auth_ok_decide`／`key_ring` 函数体（③-4 零差分锁）；`_AUTH_401_BODY` 与白名单闭集与两处闸口接线；台账表列结构／分页机制／rejects 分账；`monitor/**`／`reporting/**`／`bootstrap.py`／`config.json.example`（候裁未裁不入）／`config.json`（不入仓）／`data/**`／`logs/**`／四邻测试套／`docs/**`／`.archive/**`／生产树／在岗进程／对面两仓全路径。

### ③ 验收标准（全机械可判·母本仓根跑·基线＝ANCHOR `1cc01e2`·验收全程禁 git 写操作·回执逐条附命令原文与读数）

1. **闭集核验**：`git diff --name-only 1cc01e2 | grep -vE '^(gateway/keyauth\.py|gateway/collector_proxy\.py|tests/selftest_proxy\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets(/drafts)?/OPS-1211-KEYPULL\.md)$' | wc -l` ＝ **0**。
2. **主套不恶化（只增不减）**：`python tests/selftest_proxy.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥81**（基线 81/81 当轮实跑在册）。
3. **新增 rec `keydist snapshot pull: label-only overlay + ring isolation`**（selftest_proxy 内；夹具＝throwaway 本地 ThreadingHTTPServer 供快照，测面非断言面＝H-2 先例）：
   - **3a 拉取六态**：token 匹配→200 快照落盘＋夹具实测收到 `X-Subscribe-Token` 头＝true；夹具回 401／超时／非 JSON／顶层非 map／含脏行 五态各自＝旧快照文件内容不变（读回比对）＋无异常逃逸线程＋stdout 行内无 token 值。
   - **3b 标签链**：fp 不在环不在 `key_labels` 仅在快照→tag＝快照 label；fp 册内 label 在场→册 label 胜；fp 在 `key_labels`→`key_labels` 胜（候选甲缺省序＝PD-1，改裁锁随勘）。
   - **3c 闸隔离**：快照含某 fp，以该 fp 对应裸 key 打闸＝**401 字节对等**（`_AUTH_401_BODY` 逐字节）＝快照不授予闸权；四态探针（无 key／Bearer／x-api-key／错 key）复用现 rec 零恶化。
   - **3d 路径单用途反锁**：cfg `key_snapshot_file` ∈ `auth_key_files`→`snapshot_labels` 返回 None（拒读）＋该 fp 不进环＋不进标签层。
   - **3e 停用态**：`key_snapshot_url=""`（缺省）→拉取线程不启动（夹具面 fetch 调用计数＝0）＋标签层缺席→行为＝现势（tag 回 fp）。
   - **3f token 纯度**：夹具哨兵 token 串值，对当轮 stdout 捕获全文＋测试产生的台账/日志文件 `grep -cF <哨兵值>`＝**0**。
4. **鉴权链零差分反锁**（selftest 内 python 断言，AST 面）：对 `gateway/keyauth.py` 解析 AST，`auth_ok`／`auth_ok_decide`／`key_ring` 三函数 `ast.dump` 与 ANCHOR `1cc01e2` 版本（`git show 1cc01e2:gateway/keyauth.py` 同 AST 比对）逐枚相等，退出码 **0**＝default-deny／fail-closed／键环比对语义零触的机械坐实。
5. **回归对快照**：selftest_monitor **≥78/80** 红集 ⊆ {gate_at×2}、selftest_registry **6/6**、selftest_daily_report **15/15**、selftest_gateway_status **≥15/18** 红集 ⊆ {GS-2,4,5}（对 1211 施工快照零新增；退出码逐套具名）。
6. **邻面零触碰**：`git diff 1cc01e2 -- monitor/ reporting/ bootstrap.py config.json.example tests/selftest_monitor.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py tests/selftest_gateway_status.py | wc -l` ＝ **0**（example 候改属候裁，未裁钉 0）。
7. **编码守卫**：改动的 .py 三件＝noBOM＋全 CRLF（python 断言退出码 0；CHANGELOG.md 带 BOM＋CRLF 既有态保持，沿 KEYSYM 口径）。
8. **版本锁**：PD-2 裁 bump＝`"rev17t"` 计数 **0**／`"rev17u"` 计数 **1**（selftest 版本钉断言随动归施工票内闭环）；不 bump＝`"rev17t"` 计数 **1**。按裁值验。
9. **非机械判据（如实申明·不入机械闸）**：在岗激活＝主理机况工序（config.json 写四键＋token 注入＋换窗，见⑤-4），完工回执不含在岗读数；供给侧真网联调＝票成＋OPS-1211 Runbook 两件齐后呈窗口令（INTK-SUPPLY 路由在册）。

### ④ 边界约束与租约

**租约段（待架构签注由 B2 lease-issuer 实例化）**

```
path_globs:
  - gateway/keyauth.py
  - gateway/collector_proxy.py
  - tests/**
  - CHANGELOG.md
  - MANIFEST.md
```

此外面禁写。建议 deny_globs（越界即拒·显式列出重点）：`monitor/**`、`reporting/**`、`bootstrap.py`、`config.json.example`（候裁未裁不入）、`config.json`、`data/**`、`logs/**`、`docs/**`、`.archive/**`、`.collab/**`（票本体登记笔归主理）、对面两仓全路径、生产树 `D:\Strata-toolkit\token-ledger-proxy` 全路径。

**约束行**

1. **在岗鉴权链参数级零触碰**（主理工作单闭集转录＋③-4 机械反锁）：default-deny 闸／fail-closed／键环比对语义零触——接收腿只喂标签归因层。
2. **台账表列结构／分页机制零触碰**；台账/日志/仓内文件零明文 key 零订阅 token（③-3f）。
3. **OPS-1211 换窗 Runbook 冲突约束**：本票产物＝盘上品，生效候口令；本票换窗与 KEYSYM fp 册迁移换窗同窗或分窗＝主理排程（本票不触键册迁移面）；施工与验收全程禁触碰在岗 8080/8787 进程；联调开闸序＝本票成＋Runbook 两件齐呈窗口令。
4. **commit 归主理**；起草/施工席位禁 git 写操作；完工回执落 `.collab/receipts/`（照回流四型与回执七节骨架）。
5. **对面面零写**：供给侧/门面差额经交接件指针（INTK-SUPPLY／OPS-1211-KEYSYM 知会件），契约四点真源＝对面仓 TK-KEYDIST-20261211-design＝只指不搬不复写。

**候裁单列（起草席不自行拍）**

- **PD-1（呈决策者）跨面标签权威语义**：远端快照 label 与本地归因的优先级三候选——**甲＝本地三层全在前（册 label > key_labels > 快照 > fp）＝推荐**（不引入跨面标签权威，快照只补空缺，供给侧 label 改动不会改写本地已登记署名）／乙＝快照插册 label 之后（供给侧与本地登记撞名时供给侧半优先）／丙＝快照最高（＝承认跨面标签权威，供给侧改名直接改写本面报表署名）。缺省实现按甲（代码结构＝单行回退腿，改裁只动一行＋③-3b 锁随勘）。本票不擅自定。
- **PD-2 rev 占号**：rev17t→rev17u 采否＝主理放行拍（行为变化面＝新 config 键族＋归因可见面；倾向 bump）。
- **候裁-3**：`config.json.example` 四新键＋释义随动（沿 KEYSYM 候裁同款：裁改＝闭集扩容＋③-1/③-6 随动重出 v2；裁不改＝过时随收口另案）。

**票间关系**：前置真源＝OPS-1208-GWKEYAUTH（闸语义与两律）＋OPS-1211-KEYSYM（fp 册形制落地＝接收腿落点前置）；触发链＝INTK-IN-20261211-KEYDIST（R-2 路由条款）→ INTK-IN-20261211-KEYDIST-SUPPLY（解锁信号）；并行约束＝OPS-1211-SWITCH-WINDOW-RUNBOOK（换窗归决策者口令）；沿册待拍不重复：生产键册第四枚 `cb34e937` 命名/退役（Runbook 候裁在册）。

（草稿态：未开票、未签注租约、未施工。租约段待签注实例化后方可开工。）

---

## 勘正节 v2（2026-12-11 · PD-1 撤销改判落票 · append-only·v1 原文零回改）

### 裁定语义复位（依据真源）

- 裁定真源＝`.collab/drafts/PD-20261211-SNAPSHOT-LABEL-AUTHORITY.md` 收口节：决策者原话（2026-12-11 14:29·逐字）「这是两套不同的接入方法，自持 key 是直接接入 Agent 平台的接入方式，NAS 网关是间接接入的方式，不要混淆」〔主理人蒸馏＝效力注记在册，可回溯原话〕。
- 候裁 PD-1（甲/乙/丙＝同一标签权威优先链排序）**前提不成立＝撤销**。两本署名各属各接入面：本面键册 label＝自持 key **直接接入** Agent 平台面署名；NAS 快照 label＝经 NAS 算力池网关**间接接入**面署名。不存在跨面排序/覆盖问题。
- 作废声明：②S-3 缺省实现（候选甲三层回退链＝册 label > config key_labels > 快照 label > fp）**方向作废**——快照标签不得并入直接接入流量的署名链；③-3b 标签链锁随勘作废换形（下文 3b'）。PD-1 呈拍件收口注销（件内收口节已在册＝本面只引不搬）。

### 归因链重设＝接入面隔离归因

**面判定函数**（新增 `face_of(ua, ip)` 居 keyauth.py＝归因策略面）：

```
indirect（间接接入）＝ 请求 User-Agent 以 "NASGateway/" 前缀开头
                       ∧ 连接源 IP ∈ key_snapshot_source_ips（新 config 键）
direct（直接接入）  ＝ 其余全部（缺省侧）
```

**归因链（按面分流）**：

- direct 侧：`tag = 册内 label → config key_labels → fp 自身`＝**现势链逐字节零变**（keyauth.py :73-77 现段原样保留，外层包面判定）。快照层对 direct 侧**零在场**。
- indirect 侧：`tag = 快照 label（fp∈快照册）→ "NASGW" 面标签（不在册＝NAS 池内未分发 key，不回落 fp 免混面）`。本面册/config 层对该侧**零介入**（两本署名各归各面＝互不穿透）。
- 鉴权链零触碰不变：`auth_ok`／`auth_ok_decide`／`key_ring` 函数体零改（③-4 AST 零差分反锁沿册沿用不变）。**面判定只喂署名，不喂任何闸判定**——indirect 判定不授予、不撤销闸权（401 字节对等锁扩至间接面探针）。

**识别形制裁定（本席裁·理由＋边界）**：

1. 载体＝User-Agent 前缀 `NASGateway/<供给端版本>`（缺省缺段＝`NASGateway/unknown`）。UA 属转发透传头族（`_HOP_HEADERS` 黑名单外＝上游 UA 原样透传至本闸），NAS 网关转发腿改其 UA 即可打标。
2. **为何不采源 IP 单判**：NAS 网关自身的直接接入客户端与池内转发流量**同连接源 IP**（＝192.168.31.230，同机同出口）——源 IP 单判会把该 IP 上的直接接入流量误标 indirect＝恰犯裁定禁的"混淆"。`key_snapshot_source_ips`（**缺省 `[]`＝空＝间接面停用**；形制＝精确 IPv4 列表，沿 `probe_allow_ips` 先例＝无 CIDR 无通配）仅作**必要条件**，单独不构成充分判定；机况面联调窗置 `["192.168.31.230"]`（主理机况工序＝token 注入同先例腿）。**代码零硬编码地址**（沿 DEC-HOST-20261207-NO-HARDCODED-PATHS 口径＋S-1 禁硬编码地址申明）。
3. 双条件合取＝抗 spoof 姿态：伪造打标只会把署名挪进对端署名册（最坏＝NASGW/快照 label 面内混＝本面键册署名链不被污染＝两本隔离目标守住）。
4. **spoof 敞口如实登记（非机械可锁面）**：本闸在 LAN、无 TLS，源 IP 与 UA 均可伪造＝归因面固有敞口（沿 401/rec 面既有风险口径），闸权不受其影响。
5. 落选形制登记：X-Forwarded-For＝`rec["fwd"]` 既有语义（首跳）不可占用；新自定义光标头＝新增入站解析面（本面纪律＝白名单闭集零扩）；共享 key＋源 IP 组合归因＝撞 fp 署名链＝混淆回潮，排除。
6. 台账零扩列：indirect 署名（NASGW/快照 label）＋ip 列已可辨面；不新增面列＝台账表列结构与分页机制不可动项沿册零触。

**接线形制（落点字段登记·本席 v2 现读在场数）**：`key_identity(headers, cfg, ip=None)` 增缺省参（None＝面判定输入缺席＝恒 direct＝行为现势对等＝安全侧缺省）；`face_of` 读 `headers.get("User-Agent")`＋ip＋cfg 新键。三处调用点随勘补传 `client_ip(self)`＝chat 主链 :1429／401 POST :1372／401 GET :1669；`key_tag` 包装（keyauth.py:83）现仓零调用＝零消费者触达。`key_identity` 总 catch 面零改不变。

**跨面协调候裁（不擅改对面契约冻结红线）**：

- **PD-3（呈 A 侧·经主理投递）转发腿 UA 打标**：A 侧四契约点（全量快照 fp8→label＋"_usage"／pull 向／X-Subscribe-Token／零明文）＝冻结面零触碰；UA 打标＝供给侧转发腿**增量动作**＝跨面协调＝本席不擅改对面契约，呈 A 侧拍。对侧端版本串取值随票回签。
- **过渡态语义**：UA 打标未就位前＝全部流量归 direct＝行为＝现势字节对等（快照层缺席＝与停用态同形）；打标就位当刻起间接面归因生效。无撕裂态、无顺序依赖＝A 侧动作节奏不受本票约束。
- 配套 config 键：`key_snapshot_source_ips`（缺省 `[]`＝空＝间接面停用；精确 IPv4 列表，沿 `probe_allow_ips` 形制先例）——**候裁-4**：该键＋释义是否随 `config.json.example` 随动＝并入候裁-3 同拍（example 面沿册禁动直至裁改）。S-1 config 键族增量＝**四键→五键**（新面判定键一枚）；声明闭集仍＝**5 文件**（微档口径零变）。

### 其余设计沿册不变（v1 在册沿用）

快照落盘（S-2 拉取线程／失败闭集／原子写）／失败语义／token 注入／`_usage` 处置（S-4）／路径单用途负锁（S-3）／手动端点不建（S-5）／AST 零差分反锁——全部零变。③-3a／3c／3d／3e／3f／③-4／③-5～③-9 逐条沿用；租约 path-globs **零变化**（新面判定居 keyauth.py＝已在 globs；台账列结构／分页机制零触＝monitor 不涉）。

### ③ 验收锁勘正对照（3b 换形·余沿册）

- ~~3b 标签链（候选甲缺省序）~~ **作废**，换：
  - **3b' 接入面隔离归因**（selftest 内）：①UA 前缀＝NASGateway/ ∧ 夹具连接源 IP（loopback）∈ 夹具置 `key_snapshot_source_ips`，fp 仅在快照册→tag＝快照 label；②同 UA 同 IP，fp **同时在**本面册/`key_labels` 与快照册且 label 不同→tag＝**快照 label**（间接面本面层零介入锁）；③UA 非前缀，fp 在快照册不在册/`key_labels`→tag＝**fp 自身**（direct 侧快照零在场锁）；④UA 前缀合规但连接源 IP ∉ `key_snapshot_source_ips`→direct 链；⑤indirect＋fp 不在快照册→tag＝`NASGW`（不回落 fp）。
  - **3c 扩形**：401 字节对等探针集扩两枚＝UA＝NASGateway/ 探针＋快照在册 fp 探针（闸权与面判定解耦锁＝快照与面判定均不授予/不撤销闸权）。
  - **接线在场锁（3b'-W）**：3b' ①③ 经**完整 HTTP 请求腿**（夹具打闸→台账回读 tag）验证，非仅 keyauth 直调——防调用点漏传 ip 致间接归因静默失效（缺省 None＝direct＝失效方向＝现势对等＝安全侧，但需锁可见）。
- 主套只增不减基数不变（≥81）；新 rec 名随勘＝`keydist snapshot pull: face-isolated attribution + ring isolation`。

### 待拍面重列（v2 口径）

| 候裁 | 归属 | 内容 | 缺省/倾向 |
|---|---|---|---|
| ~~PD-1~~ | — | **撤销**（决策者 14:29 裁定·见上） | — |
| PD-2 | 主理 | rev 占号 rev17t→rev17u 采否 | 倾向 bump（沿 v1） |
| PD-3 | A 侧（经主理） | 转发腿 UA 打标 `NASGateway/<版本>` | 过渡态零依赖＝不阻塞本票施工 |
| 候裁-3 | 主理 | config.json.example 键释义随动 | 范围扩至五键（含 `key_snapshot_source_ips`）沿 v1 口径 |
| 候裁-4 | 主理 | `key_snapshot_source_ips` 释义随 example 随动 | 并入候裁-3 同拍 |

＝候裁四枚在册（PD-2／PD-3／候裁-3／候裁-4），无零候裁＝呈报如实。

### 租约段更新申明

path_globs／deny_globs **沿 v1 零变化**（识别腿居 keyauth.py＋collector_proxy.py 读取面＝已覆盖；不触 monitor 展示面；台账归因列零新增）。签注仍待 B2 lease-issuer 实例化。

### v2 开端读数（勘正席当轮实跑）

- `git rev-parse --short HEAD`＝**1cc01e2**（ANCHOR 未动）；`git status --porcelain`＝**4**＝两枚 v1 登记未跟踪件＋票本体＋PD 呈拍件（均不入本票写域）；
- `wc -l gateway/collector_proxy.py`＝**1872**／`gateway/keyauth.py`＝**217**／`tests/selftest_proxy.py`＝**2690**；`GATEWAY_VERSION = "rev17t"`（:104 现读）；
- 主套当轮实跑 `python tests/selftest_proxy.py`＝**81/81 PASS**（退出码 0；日志落 `.scratch/OPS-1211-KEYPULL/selftest_run.log`＝仓内受控面，用毕随票销）；
- 面判定在场性预核（本席现读）：`key_tag` 包装（keyauth.py:83）现仓零调用点＝签名扩展零消费者触达；`key_identity` 调用面＝chat 主链 :1429＋401 POST :1372＋401 GET :1669 三处（新参缺省 None＝向后兼容）。

（勘正席＝架构席·v2；本票放行前零施工不变。票内零明文 key/token 申明沿册保持。）

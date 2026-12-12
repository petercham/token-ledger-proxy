# TK-METEREXIT-SYM-20261212 设计先行件：C1 计量出口面（与 C2 对称形制）

- Status：**草稿（设计先行件）**——不开发票、不改代码、不请租约、零真机；`gateway/**` 本席零改
- 席位＝arch-metersym1（架构席）｜日期＝2026-12-12｜现读基线＝HEAD `d1dc655a387f8af559007e4ac1a46371491a98fe`（git rev-parse 当轮现拉）
- 代码真源＝`gateway/collector_proxy.py`＝blob `3296b7beabefd3160e25fb256c8c85686a2ed48f`／**1993 行**（当轮现读）；`gateway/keyauth.py`＝blob `148bc0d364e32de748b620af7fcd40d0afb04aeb`／311 行；`gateway/paths.py`＝blob `b5047fc32957b1adae1dcf7a44b225f45bc8034f`／114 行
- 数据面现读＝`data/`（out_dir＝config `"out_dir": "@here/data"`）＝requests-{day}.jsonl 自 2026-11-06 起按日滚动、rejects/gate-events 族同形制，当轮目录实测 82 枚文件

## §〇 用户裁定引用（本设计的需求本体）

用户裁定原话逐字（经主理转述在册）：

> 「并且同样应该和 LLM 相同功能对称设计」

口径四点：①C1（本网域 LLM 反代网关）须有**同功能计量出口面**供 A（NAS 算力池网关＝管理员唯一日常管理终端）汇聚；②网域内多 C2 且 A 是唯一汇聚终端——C1 同样处于「多机部署可能＋A 汇聚」语境；③消费方形制＝甲案「A 定时拉取」已在 C2 侧闭环（TK-METERPUSH-20261212-1），C1 对称预期同向＝本件 §二 对比论证后采信；④C2 侧出口面先例（端点形制/envelope 八键/游标六格/env 门/身份派生两键/负清单）＝对称参照系，**但形制对齐指功能语义对称，不指把 C2 文件结构照抄进 C1**（任务单白纸「勿强行照抄 C2 形制以致 C1 侧写面大改」）。

C2 先例真源＝姊妹仓 `comfy-split-gateway/.collab/designs/TK-METERPUSH-20261212-design.md`（含修订注α＝身份定形「既有面派生两键 (machine_id, port) 零新 env」＋甲案终裁），他域写权面＝只指不搬。

---

## §一 现状底账（全部当轮现读＝本设计与后续票的共同底账，行号锚点逐枚照登）

1. **账本写面**＝`Recorder` 类（collector_proxy.py :130-149）：
   - 按日滚动开册＝`{prefix}-{day}.jsonl`（:147，`buffering=1` 行缓冲追加，`day` 取 `rec["ts"][:10]`＝写入时刻日；跨日首写即换册 :141-148）；`self.lock`（:134/140）＝同 Recorder 实例写读同锁可用。
   - 三族册：`requests`（主 Recorder，main :1943 挂载）、`gate-events`（:1947）、`rejects`（:1950，INTK-0001 auth-reject 审计流＝与用量账分册白纸）。
   - 路径面值＝`requests-{day}.jsonl`／`rejects-{day}.jsonl`（读面 :771-772、:917 现读同款）。
   - **无轮转、无清理、无上限**＝册只增（现读 data/ 面 2026-11-06 起全量在册）＝补拉语义成立前提，与 C2「册不轮转＝用户裁④」同语义在场。
2. **既有只读 HTTP 面**＝`GET /ledger-recent`（do_GET 内 :1682-1686）／`GET /ledger-rejects`（:1690-1695）：
   - 分页游标语义＝**字节 offset 反向游标**（`?limit=&before=<byte-offset>`，limit 缺省 100 钳 500；`_ledger_page` :754-888／`_ledger_rejects_page` :907 起）；非数值 `before`／`limit`＝**400 `{"ok": false, "error": "..."}`**（:776-777、:784-785）。
   - 接线纪律白纸＝两径**刻意不入 `_AUTH_ALLOW`、不入 `_PROBE_ALLOW_ROUTES`，靠 do_GET 默认拒闸「按位置」覆盖**（:1678-1681「this placement IS the guarantee」、:1687-1689）＝C1 侧「零新鉴权代码」的既有先例本体。
3. **鉴权闸（C1 既有闸）**＝key 族 default-deny：
   - 策略面＝`_AUTH_ALLOW` 十径免 key 白名单（代码硬钉 :689-691）＋`_PROBE_ALLOW_ROUTES` 四径探活 IP 白名单（:700）＋401 报文字节常量 `_AUTH_401_BODY`（:688）。
   - 闸口接线＝`do_POST` :1371（`path not in _AUTH_ALLOW and not _auth_ok(...)`）与 `do_GET` :1665-1677（白名单 ∧ 探活合取例外 ∧ `_auth_ok`）；401 落审计一行 `rec401`（:1671-1674＝`auth_reject:true`＋`route`＋`method:"GET"`，进 rejects 册）。
   - 判定件＝`gateway/keyauth.py`：`auth_ok`（:258-268 fail-closed 总 catch 包装）／`auth_ok_decide`（:271-288＝`sha256(raw)[:8]` 查 fp 环）／`key_ring`（:221-255＝`auth_key_files` fp 册并集 mtime 热读免重启）；collector_proxy 别名绑定 :98-99（`_auth_ok = _keyauth.auth_ok`）。
   - **凭证形态差异如实登记**＝C1 无 `FACADE_TOKEN` 式 admin 令牌；C1 既有闸＝API key（Bearer/x-api-key，fp 册判同）。对称落点在「既有闸按位置覆盖、零新鉴权代码、零新凭证」原则层，不在校验算法层（§二-3）。
4. **身份既有面派生**（对称 C2「(machine_id, port) 零新 env」的 C1 对应物）：
   - machine_id＝`_gateway_status_payload`（:636）内 `(cfg.get("machine_id") or "").strip() or socket.gethostname()`（:646）＝config 声明优先、回退真实主机名、**永不空**；报文键 `machine_id` 在 :677。
   - 端口＝`vport = int(str(cfg.get("listen","")).rpartition(":")[2])`（:647-651，IPv6 host 含冒号律沿 main :1915-1917 同款 rpartition）；`listen` 面值样例 `"0.0.0.0:8080"`（config.json :6／config.json.example）。
   - 结论＝C1 侧**已有 machine_id＋listen 端口两键派生腿**（现用于 `/gateway/status` unified-status/v0 envelope :675-681），出口面直接复用＝零新 env 零新 config 键（身份类）。
5. **opt-in 载体形制差异如实登记**＝C2 用 env 门（`GATEWAY_METER_EXIT`）；C1 进程 env 面仅 `upstream_key_env` 间接引用（:344/:1405/:1701），**全部开关均为 config 键热读**（先例：`key_snapshot_url` 空＝整腿停用 main :1927-1928＋config 注释白纸「缺省空＝整腿停用」；`guard_engine`/`absorb_engine_contract`/`max_inflight=0` 同款缺省关语义）。
6. **路由回落语义**＝do_GET 局部面（capabilities/status/monitor/ledger 两径）逐一 `return`，未命中者**透传 upstream**（:1696 起）＝「路由未注册」在 C1 的自然态＝透传给引擎吃引擎的 404（与 C2「404 route absent」语义等价、字节来源不同＝如实登记，见 §3.1）。
7. **服务日志**＝`ledger-service.log`（`_append_line` :1732-1738 fail-safe；main :1966 启动行）＝出口腿归因行可沿此族形制（stdout＋可选日志行，见 §五）。

---

## §二 形制对比与推荐（本设计核心呈裁面）

### 2.1 消费方向：A 拉取 vs C1 推送（对称核对＝不重开已裁案，对比论证后采信）

| 判项 | 甲＝A 定时拉取（C2 已闭环先例） | 乙＝C1 主动推送 |
|---|---|---|
| 鉴权 | 既有闸按位置覆盖＝零新面（/ledger-recent 先例直证） | C1→A 出站需 A 签发新凭证＝违「零新凭证」对称条 |
| 断线补偿 | 游标自愈＋册不轮转＝C1 零状态 | C1 持游标/缓冲/退避＝状态机错位（生产者背消费可用性） |
| A 挂了 | C1 无损（被动受询） | C1 须缓冲重推 |
| 与 C2 对称 | 同向＝A 侧一套巡检腿吃两域（LLM＋comfyui） | 不对称 |

**推荐＝甲案（A 定时拉取），采信 C2 终裁同向。** 三条独立直证：①C1 已有 A 消费关系在位（`/gateway/status` unified-status/v0＝NAS 算力池消费在册 :637-638 白纸）＝同一巡检节拍挂计量拉取＝边际成本零；②C2 侧乙案归档不采白纸可滚用（推送枝需新凭证与零新凭证取向相抵）；③C1 无任何出站任务先例除 key 快照**拉**腿（:1927 起）——C1 进程 outbound 常驻腿方向感＝「拉」在册。**呈裁收口建议＝本项不重开呈用户**（C2 已终裁＋对称指令白纸），归票面按甲案入实施。

### 2.2 游标形制：C1 按日分册 vs C2 单册字节 offset（本设计主裁项）

C2 单册单值字节 offset 的前提＝「一册只增不轮转」。C1 账本按日滚动成多册（§一-1），册名单调可排（ISO 日期字典序＝时间序）。三枝对比：

| 枝 | 形制 | 利 | 弊 |
|---|---|---|---|
| 甲 **复合游标 `<day>:<offset>`**（倾向） | `since=2026-12-13:4096`；day＝册日期键，offset＝该册内字节偏移；续拉＝自 day 册起按日序扫后续册 | 与写面零耦合＝写面（Recorder 按日滚动）零改动直证；单册 append-only＝offset 册内单调；旧册被人工清理→游标日落空＝可检（reset 格触发）；游标人类可读可排障 | 游标两元组非单数值＝与 C2 字面不完全同形；须定「游标日后继枚举」律（按 ISO 字典序枚举 > day 的在册册） |
| 乙 虚拟全局 offset（拼接序全局字节位） | `since=<int>`＝所有在册日册按日序拼接后的全局字节 offset | 与 C2 字面同形（单数值） | 每拍需 Σ前置册 size（O(册数) 现算）；**旧册被清理/补写＝全局坐标全体漂移**＝C1 data/ 面历史册手工归档是既成运维现实（现读 82 枚文件跨 37 日）＝漂移不是低频边缘；游标不可读 |
| 丙 ts 时间戳游标 | `since=<ts>`；返回 ts≥游标行 | 跨册稳健 | 秒级粒度＝同秒重/漏歧义须 A 去重；C1 行无任务号类唯一键（§一 行族无 prompt_id 等价物）＝去重键难立；每次全扫 |

**推荐＝甲枝（复合游标 `<day>:<offset>`）。** 功能语义与 C2 完全对称（字节 offset 主游标＋缺省全量＋越界 reset＋封顶续拉＋非行首对齐），差异只在游标字面多一枚日键＝**这正是「不照抄」的正确落点**：C2 单册是 C2 的写面实态，C1 按日册是 C1 的写面实态（`requests-{day}.jsonl` 形制已投产＝INTK-0001 分册案在册）；出口面适配读面、不动写面＝写面改动面零。
- **跨册晚写残留如实登记**＝`Recorder.write` 按 `rec["ts"][:10]` 选册（:139-148），ts＝写入时刻日 → 正常情况下某日册只在该日实况时段被追加；系统时钟回拨（NTP 校正）可致旧日册在游标越过后仍被追加＝该晚行漏拉。登记级＝窗口＝时钟回拨量内跨日边界行；判据建议＝A 侧汇聚键取 `(machine_id, day, offset)`＝行身份天然去重（重放格幂等），漏拉敞口如实入 A 域 EXT 件知会。
- **游标非数值/缺日键**＝400（沿 :784-785 先例三段体）。
- **游标越界**＝`offset > 该册 size` 或 **游标日册不存在**（清理/换机）→ 从**最早在册册 0 位**重放＋`reset:true`＝沿 C2 reset 语义（不 4xx＝拉腿不因本地册事件断流）。

### 2.3 鉴权对称落点（原则层对称，算法层各自既有）

- C1 落点＝**新增 GET 径刻意不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`，接线居 do_GET 默认拒闸之后**（:1665-1677 闸已在前）＝与 `/ledger-recent`（:1678-1686）／`/ledger-rejects`（:1687-1695）同位置纪律＝**零新鉴权代码**（既有白纸「this placement IS the guarantee」滚用）。
- A 侧凭证＝A 在 C1 持一枚合法 key（fp 册在册一行）＝**零新凭证体系**；key 环 mtime 热读（keyauth :221-255）＝撤权免重启＝与 C2 admin token 撤销语义对等。
- 与 C2 差异如实登记＝C2 用 `FACADE_TOKEN` admin 族前缀闸，C1 既有闸＝API key 族；两仓各自「既有闸零新鉴权」＝对称在「复用既有闸＋零新凭证＋零新鉴权代码」三律层，不在 token 形态层（KEYSYM 「对称方向＝向上对齐非向下拉平」律滚用：两仓各自对齐自己的既有闸族，不互搬凭证）。
- 401 审计副作用登记＝A 拉取若 key 误配＝C1 rejects 册多一行 `auth_reject`（:1671-1674 既有形制）＝天然可见可查，无需新告警面。

### 2.4 身份键对称（C2 裁定②的 C1 对应面）

C2 终裁身份＝既有面派生两键 `(machine_id, facade_port)` 零新 env。C1 对应物现读坐实＝`machine_id` 派生表达式（:646）＋`listen` 端口派生（:647-651）——**两键派生腿在 C1 已在位且已入 `/gateway/status` 报文**（:677/663）＝出口 envelope 直接复用＝零新 env、零新 config 键（身份类）、零新派生代码（拼合逻辑与 status payload 同源＝守卫格可机械对钉「出口身份键＝/gateway/status 同拍读数等值」）。
- 同机单实例律在 C1 在场＝`lock_port` 防重复 bind（:1910-1913「another proxy already runs, nothing to do」）⇒ 每机一枚反代＋listen 端口值 ⇒ (machine_id, listen_port) 网域内天然唯一＝C2 修订注α 7.2-6 同款结构保证。

---

## §三 出口契约草案（甲案落点＝C1 侧契约本体·A 侧消费实现不在本设计射程）

### 3.1 端点形制

- `GET /ledger-metering`（命名沿 C1 `/ledger-*` 族先例；终名归票面小择，见开放项⑥）。
- **默认关（opt-in，载体沿 C1 config 键族）**＝config 键 `meter_exit_enabled` 缺省 `false`/缺席＝路由不在 do_GET 局部面应答＝请求落入透传腿由 upstream 回 404/502＝**「route absent」语义与 C2 等价、404 字节来源＝upstream 而非本地钉**（§一-6 白纸滚用；`key_snapshot_url` 空＝整腿停用先例同律＝缺省零行为变化零面暴露）。载体不选 env 的理由白纸＝C1 开关族全部 config 键热读免重启（§一-5 先例枚枚），env 载体在本仓无先例＝引入第二配置面违本仓配置纪律；**与 C2 的 env 门差异属载体适配，功能对称条（缺省关＋显式开）不破**。
- **404/401 分立沿 C2 先例**＝无 key/错 key＝401（`_AUTH_401_BODY` 字节常量，闸在前 :1665-1677）；开关关＝非 401 而是上游 404（带 key 也 404）＝两态可分判。
- 参数＝`since=<游标>`（缺省＝从最早在册日册 0 起全量）；非数值/畸形游标＝400 三段体（:784-785 shape 先例）。
- 读文件并发纪律＝requests 流读段可用 `Handler.recorder.lock`（:134）**同 Recorder 锁族内读**；rejects 流同理 `reject_rec.lock`；只返回完整行（截到最后一个换行符）＝append 中途半行不可见＝与 C2 撕裂尾行格对称。

### 3.2 响应 envelope（行 schema 引用不重定义）

- 行体＝册内 JSON 对象原样数组（requests 行字段闭集真源＝写面行族现读；本设计**不新增/不改名/不重排**任何行字段＝守卫格「出口行＝册行字节等值」机械可钉）。
- envelope **八键闭集**（与 C2 八键逐位对称，身份两键换名沿 C1 既有面）：

  `{ "machine_id": <§2.4 派生>, "listen_port": <int|照登>, "cursor_from": <入参游标读值>, "cursor_next": <下次续拉游标>, "reset": <bool>, "head_ts": <本批首行 ts 观察值>, "tail_ts": <本批末行 ts 观察值>, "rows": [ <册行对象...> ] }`

- 体量封顶沿 C2 面值＝单次 `MAX_ROWS` 2000＋`MAX_BYTES` 1MiB、**首行豁免**（单行超限仍发一行防死锁）、触顶 `cursor_next` 截断续拉；载体＝config 键 `meter_exit_max_rows`/`meter_exit_max_bytes`（缺省即上述面值；键名/面值归票面定夺＝开放项④）。
- 游标六格沿 C2 全集（字面适配复合游标）：①缺省＝全量；②续拉不重不漏（游标＝本批末行行末 (day, offset)）；③畸形 400；④越界（offset 超 size／游标日册缺）＝`reset:true` 从最早在册册重放；⑤MAX 双封顶首行豁免；⑥非行首入参对齐**下一行首**。

### 3.3 流闭集（呈参项②）

- 首发腿＝**requests 用量流单流**（＝A 汇聚「用量分析」诉求本体）。
- `rejects` 审计流是否入出口＝开放呈参：C2 metering 册含拒发行（leg reject_key）＝功能对称面倾向收录；但 C1 rejects 册含 ip/route 面＝敏感性升一档且 A 诉求本体是用量。**倾向＝首发只开 requests 流，rejects 流另票再裁**（负清单不封死）。
- gate-events（排队闸事件流）不入出口（观测面自观测克制＝无汇聚诉求在册）。

### 3.4 敏感性如实登记

出口行含 `key`（label）＋`fp`（8-hex）＝零明文（fp 律沿 keyauth :291-297 面值）；label＝人名标签非凭证；可读面＝持 key 者（A 唯一管理终端语境）＝暴露面与既有 `/ledger-recent` 同域同族，无新增明文类。

---

## §四 负清单（本设计明确不做什么＝边界白纸，对称 C2 负清单六条）

1. **不落 A 侧汇聚实现**＝汇聚/统计/报表归 A 域（NAS 侧 D:/compute-pool-gateway）；本设计只定 C1 侧出口契约；A 侧消费判据归领办域，EXT 素材另呈（§五-3）。
2. **不新建凭证、不新建鉴权代码**＝闸覆盖靠接线位置（§2.3）；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 两闭集**不扩**（出口径刻意不入＝default-deny 由位置保证）；fp 册/键环零改动。
3. **日册滚动策略不因此改**＝Recorder 按日滚动（:141-148）、分册形制（requests/rejects/gate-events）、`buffering=1`、无轮转无上限＝全部零触；不为出口做聚合册/镜像册/搬家（真源搬家禁＝各机账本真源留本地律滚 C2 侧同款裁定）。
4. **出口默认关**＝`meter_exit_enabled` 缺省 false＝缺省零行为变化＝现网每一台 C1 默认态与今日字节一致。
5. **不碰语义面**＝出口＝观测面只读腿：零参与转发（do_POST relay）/排队闸（Gate）/鉴权判定/键环；出口腿任何异常＝该拍失败一行归因（fail-open 精神＝读面异常不拖服务，与 Recorder 写面吞错纪律对称）。
6. **不建轮转/上限/清理反向机制**＝§3.2 封顶只约束单次响应＝不反向裁剪册；历史册人工归档是既成运维现实＝出口以 reset 格适配之、不禁止之。
7. **不改既有读面**＝`/ledger-recent`/`/ledger-rejects` 分页语义（反向 `before` 游标＝人用查看面）零触＝出口面（正向 replay 游标＝机器消费面）独立另径，两族各司其职。

## §五 失效发现面＋票型建议

1. **C1 侧归因**＝出口 handler 异常＝stdout 一行 `[gateway] metering exit read failed: <原因>`（fail-open 块归因形制沿 auth fail-closed 状态行先例 keyauth :267）；出口不往任何台账写（防第四本账＝观测面自观测克制）。
2. **A 侧（素材归 EXT）**＝拉取失败归因码面沿 C1 keydist 拉腿失败归因形制（非200/超时/JSON 坏＝保留旧态一行状态日志）；实例无读数＝`/gateway/status` 离线镜像同语义在册承接。
3. **对咬面**＝A 汇聚行数 vs C1 各日册行数（游标重放到底＝行数对得上）＝机械可判归 A 域消费判据；本面义务终点＝契约行字节等值＋游标单调（册内）＋reset 信号如实。
4. **票型建议**（候本设计转正后）＝**C1 侧出口薄票**（建议编号 `TK-METEREXIT-SYM-20261212-1`）：写面候选＝`gateway/collector_proxy.py`（do_GET 内局部径一枚＋游标/replay 读函数一枚（形制近 `_ledger_page` 的正向版）＋config 缺省键；估 ≤80 行）＋`tests/` 新守卫格。免真机守卫格骨架：默认关＝非局部应答（透传态）格／无 key 401 字节对等格／畸形 since 400 格／缺省全量格／游标续拉不重不漏格（含**跨日册续拉**格）／出口行＝册行字节等值格／撕裂尾行不可见格／越界 reset 重放格（含游标日册缺失格）／封顶截断续拉＋首行豁免格／身份两键＝`/gateway/status` 同拍读数等值格／envelope 八键闭集格。真机随窗＝换码窗 curl 自拉一发（轻腿）。
5. **countersign 现算白纸**＝`sha256("TK-METEREXIT-SYM-20261212")[:16]` ＝ **`1054e91547be881a`**（当轮 python hashlib 现算；正式值以开票笔现算为准）。

---

## 开放呈参项清单（归票面/用户定夺，本设计不代裁）

| # | 项 | 本席倾向 |
|---|---|---|
| ① | 消费方向甲/乙 | 甲＝A 拉取（建议**收口不重开**＝C2 终裁对称指令在册，归票面确认） |
| ② | rejects 审计流是否入出口 | 首发不开，另票再裁 |
| ③ | 游标字面形制（复合 `<day>:<offset>` vs 两参数 `since_day=`＋`since_off=`） | 复合单参数（少一枚参数＝A 侧游标单字段存储） |
| ④ | 体量封顶 config 键名与面值（2000/1MiB 沿 C2 面值否） | 沿 C2 面值 |
| ⑤ | 时钟回拨晚写敞口的 A 侧承接（汇聚键 (machine_id, day, offset) 去重） | 入 EXT 素材知会 A 域 |
| ⑥ | 端点终名（`/ledger-metering` vs `/metering`） | `/ledger-metering`（沿 /ledger-* 族） |

开放项数量＝**6**（其中①建议票面直接收口）。

## 附·投递前对账义务申报

本设计件**未引用** claim-commitment-governance 技能 templates/claim-register.md 内登记主张（全部数值/口径出处＝本仓文件现读行锚＋blob 成对＋姊妹仓设计件只指不搬＋主理转述裁定白纸），投递前对账槽行**不适用**＝如实申报缺槽行理由（无所引 claim 登记条目；非静默投递）。

## 附·纪律申明

- 本稿＝草稿：账本零手写、租约未请、`gateway/**`＋`tests/**`＋`data/**` 本席零改、真机零触、key/token 零明文入件（fp/label 例值沿现册观测域直读，非明文凭证值）。
- 判词归签字席；排产候主理；修码归工程席。

（设计先行件草稿完）

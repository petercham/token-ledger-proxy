# TK-METEREXIT-SYM-20261212-1 工程席施工回执（eng-metersym1）

- 席位＝eng-metersym1（工程席·执行权）｜开工现读＝HEAD `06d0be7`（git log 当轮现拉坐实）
- 票＝`.collab/tickets/TK-METEREXIT-SYM-20261212-1-metering-exit.md`（转正现钉 sha256[:16]＝`36a2187296aa74d7` 当轮现算对钉 ✓·含随修注①＝写集三枚 exact＋bump rev17u→rev17v 点名）
- 设计＝`.collab/designs/TK-METEREXIT-SYM-20261212-design.md`（sha256[:16]＝`bc60b4ac6393cf55` 当轮现算对钉 ✓）
- 代码真源对钉开工现读＝`gateway/collector_proxy.py` blob `3296b7beabefd3160e25fb256c8c85686a2ed48f`／1993 行 ✓；`gateway/keyauth.py` blob `148bc0d364e32de748b620af7fcd40d0afb04aeb`／311 行 ✓（零触面）
- 开工门＝`.collab/ledger/leases.jsonl` 尾枚现读对号＝`TK-METEREXIT-SYM-20261212-1`／seat=engineer／ts 2026-12-12T17:59:20Z／hash 面值 `9057d64392d8b4cf1b1d207b74d0acb3b6f46f506dda840a1550de859011fe1f` ✓照登；seat-permissions.json 现读＝`.collab/config/seat-permissions.json` 在岗（随修注①③两面皆现读已执）
- 上游件知悉＝QA 票前回执 `.collab/returns/qa/TK-METEREXIT-SYM1-prereview-receipt.md`（红0黄三已随修闭·G2/G5 登记级观察在册）；姊妹先例＝C2 仓 TK-METERPUSH-20261212-1 票＋facade_meter_exit_guard_selftest.py（游标六格断言族形制真源·只读对照）

## 施工范围（租约三枚 exact）

1. `gateway/collector_proxy.py`＝do_GET 局部径一枚＋游标/replay 读函数一枚＋config 门/体量读值＋envelope 装配＋GATEWAY_VERSION bump（:104 rev17u→rev17v）
2. `tests/selftest_meter_exit.py`＝新守卫册（G1–G6 免真机判据格）
3. `tests/selftest_proxy.py`＝仅版本针改钉段（KEYPULL 族＋keydist ③-8 两面 rev17u→rev17v 同笔）

硬禁照登＝Recorder 写段全族／行字段构造／三闭集／keyauth 全件／两既有读面／Gate／转发段／data/** 零触；seat-permissions 配置零改；账本零手写行。

## 施工节账（append-only·每节一 commit）

- [x] 节0＝回执骨架落盘（本笔）
- [x] 节1＝collector_proxy.py 施工（端点＋游标读函数＋config 门＋envelope＋bump :104）
- [x] 节2＝tests/selftest_proxy.py 两面对钉同笔（rev17u→rev17v 计数针随动）
- [x] 节3＝tests/selftest_meter_exit.py 新守卫册（G1–G6）
- [x] 节4＝守卫册自跑＋邻面回归（selftest_proxy.py 全量＋邻册）全绿读数入账
- [x] 节5＝零污染自证＋完工收线节（commit 链＋各钉值＋push 状态）

（回执骨架·后续节 append）

---

## 节1＋节2 施工收线（commit 8ef52cb）

- `gateway/collector_proxy.py` 新 blob＝`8f508d7d5d8d7e424a4d914ffd8cbfa67432446d`（+223/-1 行）：
  - 接线＝do_GET 内 `gpath == "/ledger-metering"` 局部径，居默认拒闸（`not _auth_ok(...)`）之后、`/ledger-rejects` 径之后＝与两既有 ledger 径同 placement 纪律（「this placement IS the guarantee」滚用）；刻意不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`（两闭集字节零改）。
  - config 门＝`_meter_exit_settings(cfg_path)` 每拍热读（沿 `_probe_ip_ok` 先例）＝`meter_exit_enabled` 缺省 false/缺席＝局部面不应答＝落透传腿吃上游 404（route absent 语义＝与 401 分立两格）；fail-closed＝config 不可读＝门关＋缺省体量。
  - 游标/replay 读函数＝`_metering_exit_payload`（正向分页版，形制近 `_ledger_page`）：六格全沿 C2——缺省 0 全量／非数值＋负值 400 `shape_error: since must be an integer byte offset`（具名面值票 §一-4）／since>size 或 file 册不存在＝`reset:true` 从该 stream 最早在册册 0 重放不 4xx／非行首对齐下一行首／`meter_exit_max_rows` 2000＋`meter_exit_max_bytes` 1048576 双封顶首行豁免触顶 `cursor_next` 截断续拉。
  - `file` 参数＝日期键 `YYYY-MM-DD`（`_METER_DAY_RE` 严格核＝兼路径安全闸）；实体册名＝`{prefix}-{file}.jsonl` 拼合（面值 :771-772 同款）；缺省 file＝该 stream 最早在册册；各册各游标；跨日续拉＝本册读空（空 rows）→`file` 观察值前进下一册（末册保持现册＝沿 QA 观察注「按保持现册钉」）。
  - envelope 九键＝`{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`；rows＝册行原样数组（零增删改名）；畸形行跳过不 500（沿 :819 语义）；只返回完整行（撕裂尾半行不可见）。
  - 读并发＝requests 流持 `Handler.recorder.lock`／rejects 流持 `Handler.reject_rec.lock`（各册各锁本体零改）。
  - 身份两键＝`_gateway_identity(cfg)` 单源抽取（machine_id/listen 派生段自 `_gateway_status_payload` :646/:647-651 逐字抽出＝status 面行为字节等值＝守卫 G6 钉「出口身份两键＝/gateway/status 同拍等值」）＝零新 env 零新身份 config 键。
  - 失效发现面＝handler 异常 stdout 一行 `[gateway] metering exit read failed: <原因>`（fail-open 不 raise＝票 §一-7）；出口零往任何台账写。
  - bump＝`GATEWAY_VERSION` :104 `rev17u`→`rev17v`（功能改动必 bump 纪律＝随修注①案 a）。
- `tests/selftest_proxy.py` 新 blob＝`04bfecd62411cac6e5e3e51240d97db1a5648697`（仅版本针改钉段两枚＝KEYPULL 族 `rev17s/rev17v`＋keydist ③-8 `rev17t/rev17v/fam`，同笔随修注①白纸 :2599-2600 先例）。
- 零触自证＝写面 git diff 恰两枚（本笔 numstat 在册）；`Recorder` 类本体／行字段构造／三闭集／`keyauth.py`（blob 复算仍＝`148bc0d364e32de748b620af7fcd40d0afb04aeb` 分毫未动）／`/ledger-recent` `/ledger-rejects` 两面／Gate／转发段／`data/**` 零触；seat-permissions 配置零改；账本零手写行。

## 节3 守卫册收线（commit 0e4830b）

- `tests/selftest_meter_exit.py` 新 blob＝`5a214c60d059c4e7b6f7fd07dbdd88e6369b1d0f`（598 行·noBOM＋CRLF 编码守卫沿册）。
- 形制＝in-process ThreadingHTTPServer(127.0.0.1:0 临时端口) 跑真实 do_GET 全链＋in-process fake upstream（任意 GET→404＝route absent 字节来源上游白纸）＝免真机硬门沿 OPS-1208/selftest_proxy 先例；夹具册二进制写（offset 对钉确定）；假 key fp 册（零真实凭证入册）。
- 当轮读数＝**GREEN（G1–G6 全绿·复跑两轮一致）**：
  - G1＝门缺省/显式 false 带合法 key→上游 404（非 401 分立格）；开门带 key→200 envelope；门闭无 key→闸先拦 401（两格勿并钉）。
  - G2＝rows 逐元素 json 等值＋逐行键集零增删改名＋畸形行跳过不 500＋撕裂尾不入 rows＋出口层行体注入字样反钉。
  - G3＝无 key/错 key 401 `_AUTH_401_BODY` 字节对等；两闭集不含新径静态钉；接线位源码序钉（径在闸拦语之后）；401 落 rejects 审计行（auth_reject＋method GET＋route=/ledger-metering＋error 401）；出口读段零写调用反钉。
  - G4＝六格全中：缺省全量 cursor_next=末行行末／中段两拍拼接独立复算守恒无重／abc·-1·1.5→400 具名面值／since>size＋file=2099-01-01 两枚→reset:true 从最早册 0 重放不 4xx／行中入参对齐下一行首／max_rows=2 循环截断收敛行数守恒＋max_bytes=10 首行豁免仍发一行且游标推进（防死锁）。
  - G5＝stream=gate-events/all/REQ→400；双流 rows 纯净互不混；跨日续拉（d1 读空→file 观察值前进 d2→两册拼接守恒）；出口五拍前后三册 (mtime_ns,size,全字节) 恒等；读段持对应 Recorder 锁＋双流锁路由静态钉。
  - G6＝九键闭集键名逐枚；machine_id/listen_port＝同拍 `_gateway_status_payload` 读值等值＋`_gateway_identity` 单源三方等值钉；身份新 env 字样反钉；异常 ts/缺 ts 行仍全量返回（观察不入判定）＋head_ts/tail_ts 观察值照登。

## 节4 邻面回归读数（当轮入账）

- `tests/selftest_proxy.py` 全量＝**93/93 PASS**（含改钉两枚 KEYAUTH ④-8／keydist ③-8 rev17v 针绿＋KEYAUTH/keydist 全族面绿＋编码守卫六面绿）。
- `tests/selftest_meter_exit.py`＝GREEN（上节）。
- `tests/selftest_daily_report.py`＝15/15 PASS；`tests/selftest_monitor.py`＝81/81 PASS；`tests/selftest_registry.py`＝6/6 PASS。
- `tests/selftest_gateway_status.py`＝15/18（GS-2/GS-4/GS-5 三红＝`engine_live` 键面既有红＝**stash 对照坐实＝HEAD 既有态与刀无关**，登记级照登归口；本刀 `_gateway_identity` 抽取后该册 GS-3 machine_id 面/GS-2 vport 面保持绿＝行为字节等值旁证）。
- 仓内无独立 keyauth 守卫册＝keyauth 族面在 selftest_proxy.py 内（④-3/④-8 段）＝已覆盖。

## 节5 零污染自证＋收线

- `.scratch/TK-METEREXIT-SYM-20261212-1/`＝守卫册夹具区（guard 内建自清＋收笔 rm 复核零残留）；tests 面零污染＝git status 干净。
- `data/**` 真实账本零触＝本席全程未跑真机服务；今日册 size 现读 261198 字节（观测域只读）。
- 施工 commit 链＝`0e14363`（回执骨架）→`8ef52cb`（代码面＋两面对钉）→`0e4830b`（守卫册）→本回执收线笔。
- 版本面值直证＝`GATEWAY_VERSION = "rev17v"`（:104 现读）。
- 未做面（如实申报）＝换码窗重启＋真机轻腿两枚（§三真机随窗）＝归主理排窗（任务单白纸「不重启服务、不跑真机冒烟」）；CHANGELOG/MANIFEST 记账笔＝不在本票写集三枚闭集内＝零触碰照登（归主理/文档面另笔）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全数出处＝仓内现读行锚＋链上笔 hash 现算＋C2 先例件只读对照）。

（工程席施工回执·eng-metersym1·收线）

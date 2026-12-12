# OPS-1213-WLRETIRE — 豁免面白名单退役刀（路径十枚＋IP 四枚同刀清零·浏览器/本机消费腿持 key 化·时序硬门锁）

## 票头（登记区）

- 票 ID：`OPS-1213-WLRETIRE`
- 票名：`_AUTH_ALLOW` 十枚＋`_PROBE_ALLOW_ROUTES` 四枚＋`_probe_ip_ok`＋config 键 `probe_allow_ips` 同刀退役清零；monitor 浏览器面/switch_proxy 本机腿持 key 化（禁旁路＝零第二 auth 源）；清零刀 commit 以验证回执落盘为前置硬门
- 票型：**维护票（normal 档·rev bump＝GATEWAY_VERSION rev17v→rev17w·施工票通道·安全形制退役）**——裁定执行票，非缺陷修复
- 来源链（四枚具名）：
  1. 用户裁定 `DEC-HOST-20261213-UNI-GATEWAY`（⟦看一下 C2 侧发来的 key 模块对称性设计工单。我的目标是：1、不影响当前 NAS 侧产品 A 和 C1、C2 已经打通的事实，仍然能够按原计划节奏推进投产；2、逐步把 C1、C2 的 key 鉴权、记账等纯网关职能统一成一套，趋向于合并为一个网关，而看门狗、ComfyUI 分段这些业务能力变成网关插件。⟧；切换硬门四条＋阶段一口径在册）；
  2. 用户裁定 `DEC-HOST-20261213-IPWL-RETIRE`（⟦IP 白名单是要退役的接入形制，这种方案非常不安全⟧＝IP 免 key 制定性必退役项；边界＝`key_snapshot_source_ips` 合取收紧面不在射程）；两节现读＝DECISIONS.md 尾部（blob 随冻结笔，起草轮现读全文）；
  3. C2 提案收件 `.collab/inbox/EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1.md`（blob `df0cf214c7e8189b9c98c463f1e44f65eb003919`／50 行＝起草轮 hash-object 复跑与回执/出件套件在册值逐位一致；R2-1 逐字 ⟦业务归业务，key 鉴权归鉴权，不要把鉴权和业务耦合到一起。所有业务都与 key 无关，网关负责完成鉴权后放行到业务，业务只负责执行网关下达的指令！⟧＝禁一切旁路/特例/第二 auth 源；R2-3 对钉基准八枚＝①白名单常数整删 grep 零命中③看门狗持域内 key④监控侧注入 key⑧换码前消费腿 key 注入就位核证＝真机前置硬门）；
  4. 我方回执 `.collab/outbox/EXT-REPLY-20261213-WLRETIRE-C1-RECEIVER.md`（rev-1 升格段在册）＋A 面知会 `.collab/outbox/EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1.md`（R-1 两腿持 key 化＋R-2 供给侧首下发三件套＋R-3 时序备案；状态＝已投递候 A 回执）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`5cbbb6a`；`git status --porcelain | wc -l`＝**0**；`GATEWAY_VERSION = "rev17v"`（collector_proxy.py :104）。现场码 blob／行数：`gateway/collector_proxy.py` `8f508d7d5d8d7e424a4d914ffd8cbfa67432446d`／**2215**；`gateway/keyauth.py` `148bc0d364e32de748b620af7fcd40d0afb04aeb`／**311**（face_of :104／snapshot_labels :134 现读）；`tests/selftest_proxy.py` `04bfecd62411cac6e5e3e51240d97db1a5648697`／**3189**；`gateway/switch_proxy.py` `b6cdd64e6da1103c328d45e7780c69c834d38a8d`／**402**；`monitor/monitor.js` `258ff5e110f703678708bb56f434b8d38dc0e0ee`／**1132**；`monitor/ext.js` `a9c5b60dfb81f33773062178cc8c44d663753444`／**336**；`gateway/ledger_watchdog.py`／**1024**。
- 基线守卫读数（当轮实跑·逐套具名）：selftest_proxy **93/93**（两次实跑＝87/93→93/93，首轮六红全居 gate 族＝计时敏感偶发，P3 宽容带观察在册沿登；验收口径＝复跑全绿＋若红居该族复跑销红具名）；selftest_monitor **79/81**（gate_at×2 既成红＝断言侧过时，LEDGERALL 收口在册）；selftest_gateway_status **15/18**（GS-2/4/5 既成红＝另案在册）；selftest_watchdog **47/48**（「relaunched pid is the fake service」＝环境敏感既成红当轮现读在册）；selftest_registry **6/6**；selftest_daily_report **15/15**；selftest_meter_exit **6/6**。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工，S-1 清零刀另受 S-5 时序硬门二次闸）

### 分档判据读数

- 声明闭集文件数＝**6**（gateway/collector_proxy.py、gateway/switch_proxy.py、tests/selftest_proxy.py、config.json.example、CHANGELOG.md、MANIFEST.md；不含票本体）——超微档 ≤5 阈值＝入 **normal 档**（不硬凑微档申明；GWKEYAUTH 五枚微档先例为对照面）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 攒批枚数账＝不适用（单票；刀笔独立不入他票攒批）。

### 准入自查（票面自证）

1. **对外契约变化面已裁**：401 报文 `_AUTH_401_BODY` 字节对等面零动（NAS 契约冻结红线）；**变化面＝免 key 豁免清零本身**＝由两道用户裁定坐实的接入形制退役（DEC-UNI-GATEWAY／DEC-IPWL-RETIRE），属裁定执行非契约漂移；A 契约腿（NAS 轮询/探活腿）持 key 化写权在 A＝EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1 已出件挂账，A 未就位则刀不 commit（S-5）。
2. **口径已裁**：退役对象与射程由裁定件裁死；浏览器侧注入形制归本面自裁（C2 件 R2-1＋回执 R-4③ 双源在册）＝本票 S-2 落形制；本机腿 key 载体一枚候裁（见候裁单列 H-1）。
3. **可机械验收**：③节＝grep 零命中退役直证＋行为锁（免 key 401/持 key 200 两侧＋Basic 形制锁）＋守卫册随裁（反转变体逐名）＋fp 律零变锁（keyauth blob 零差分）＋邻面回归对基线＋编码锁。
4. **不触真源与邻面**：`gateway/keyauth.py` 整件零差分（S-6 硬锁）；`key_snapshot_source_ips`／face_of／snapshot_labels／订阅腿族零触碰（合取收紧面＝裁定点名不在射程）；`monitor/monitor.js` 目标零触碰（现 key 机制已在场）；在岗 8080/8787 零触（换码权属决策者沿 SVC-RESTART-DIVISION）。

### 影响面分析必答栏

- 装载面变化：collector_proxy.py＝两个白名单常数＋`_probe_ip_ok` 整删＋两处闸接线去豁免项＋GET/POST 401 响应补 `WWW-Authenticate` 头（body 零动）＋`_basic_key_view` 取头改写腿（新小函数，策略面）；switch_proxy.py＝health() 腿补 Authorization 头；config.json.example＝`probe_allow_ips` 键删＋comment 鉴权段释义重写；守卫册＝随裁反转。**机况面（不入本票写域）**：运行树 config.json 的 `probe_allow_ips` 移除＝主理换码窗批次工序。
- 用户会话面变化：浏览器首访任意页面/路径（含 /monitor）＝原生凭据窗（key 入 password 字段）一次，此后同源 fetch 自动带凭据；无 key 会话＝全路径 401（含昔日白名单十径与 IP 免 key 四径）；A/NAS 腿持 key 化后无感（同 key 同 fp 律）。
- 反例枚举（明确不影响面）：①A—C1 已打通的**带 key** 腿零变化（成功路径零动）；②看门狗探活＝裸 TCP `port_is_up`（ledger_watchdog.py :614-629 `socket.connect_ex`，现读坐实）＝无 HTTP 头面＝天然零触；③引擎上游腿 collector_proxy :568（出站打 engine /health＝引擎无闸）零触；④排队闸语义——401 短路仍在 gate acquire 之前（既有 untouched 锁随裁保留）；⑤`key_snapshot_source_ips` 合取面与订阅腿五键零触（票外边界）；⑥拒行分账/台账面零动（rejects-*.jsonl 语义不变，豁免清零后拒行只增不减属预期）。
- 已知面损如实登记：`monitor/ext.js`（退役 shim，:318 fetch 不带 key）退役后 401＝Strata 控制台页若仍载旧注入行则该卡显 "collector not running"＝诚实降级（web_root 已弃用口径在册，不入修复射程，观察面）。

---

## 票体（自包含·六裁面）

### S-1 退役闭集＝四件整删＋配置键作废（清零刀本体）

删除面（现读行号钉死，collector_proxy.py）：

```
_AUTH_ALLOW            :705-707（十枚常数）
_PROBE_ALLOW_ROUTES    :716（四枚常数）＋:710-715 其说明注释块
_probe_ip_ok           :718-733（整函数）
GET 闸接线             :1864-1869 → `if not _auth_ok(self.headers, cfg):`
                        （去 gpath not in _AUTH_ALLOW 项＋去 probe 合取项）
POST 闸接线            :1572 → `if not _auth_ok(self.headers, cfg):`
                        （去 path not in _AUTH_ALLOW 项）
注释引用面（grep 字面必须随清）：:712／:929-930／:1019／:1856／:1880／:1889／:1898
```

config.json.example：`"probe_allow_ips": [],`（:17）整行删；:23 comment 鉴权段重写——删「白名单十径…免 key 放行」句与 `probe_allow_ips` 释义句，改写为「一切路径一律持 key（Authorization: Bearer／x-api-key／浏览器原生 Basic 凭据窗三取头形制＝同 key 同判定）」；`key_snapshot_source_ips` 释义句中「沿 probe_allow_ips 先例」字样改「精确 IPv4 列表先例」（去字面）。

CHANGELOG／MANIFEST 登记节＋GATEWAY_VERSION rev17v→rev17w＋守卫册版本针随动（见 S-6）。

**退役直证判据（写死）**：

```
grep -rn "_AUTH_ALLOW\|_PROBE_ALLOW_ROUTES\|_probe_ip_ok\|probe_allow_ips" \
  gateway/collector_proxy.py gateway/switch_proxy.py tests/selftest_proxy.py config.json.example
→ 四文件合计命中 ＝ 0
```

**例外如实登记（非静默）**：`gateway/keyauth.py` docstring／face_of 注释含 `probe_allow_ips` 溯源字样＝该件受 S-6 零差分硬锁＝零命中面豁免该件一枚，具名归因（零变锁优先于 grep 纯度；改注释＝破 fp 律锁，取大保小）。

### S-2 monitor 浏览器面持 key 形制（本面自裁＝Basic 原生凭据窗枝；禁旁路三条硬约束在册）

**硬约束**（沿 R2-1 解耦裁定＋回执 R-4③）：零免 key 路径（含静态资产）、零环回内路、零第二 auth 源——auth 判定唯一真源＝fp 册三件套，任何取头形制只喂同一判定。

**裁定枝＝浏览器原生 HTTP Basic 凭据窗**（候选枝比较后落字）：

| 枝 | 判定 | 理由 |
|---|---|---|
| **甲＝Basic 凭据窗（采）** | 401 响应补 `WWW-Authenticate: Basic realm="gateway"` 头（GET/POST 两面恒加＝零路径判别；body 仍 `_AUTH_401_BODY` 字节零动＝NAS 契约红线守住）；浏览器顶层导航弹原生凭据窗＝用户输入 key（password 字段）→ 浏览器对同源后续全部请求（含 monitor.js 全部 fetch）自动重放凭据＝**monitor.js／ext.js 装载面零改** | 免 key 页面引导不存在＝白名单不复活；同源自动重放＝一次输入全站生效；判定仍是同一枚 key 进同一环 |
| 乙＝首访 401 页内提示输入 | **否**（结构性不可行） | 白名单清零后 /monitor 的 HTML 本身 401＝页面与 JS 永不可达＝「页内提示」无载体＝除非静态面留豁免＝换名复活违例 |
| 丙＝URL 参数注入 | **否** | key 入 URL＝日志/历史/Referer 三面泄漏面＋每次资产请求带参＝第二载体违例风险最高 |

取头改写腿（策略面新小函数，居 collector_proxy 本体＝**不入 keyauth**）：`_basic_key_view(headers)`——`Authorization` 前缀 `Basic `（大小写不敏感沿 RFC 先例）→ base64 解码 → 冒号拆 `user:pass`＝key 取 pass，pass 空则取 user；解码失败/非 UTF-8 可解＝返回原 headers（诚实回落＝该请求走原判定）；产出 headers 视图（Basic 枝＝`{"x-api-key": <解码 key>}` dict）喂 `_auth_ok` 与 `key_identity` 两处＝**改取头不改身份**（C2 R2-3⑤ admin 退役同款口径）。既有 `strata.apikey` localStorage＋Bearer 腿（monitor.js :89-113/:830/:866/:980/:992 现读在场）零动＝两取头形制共存、同 key 同环。

**真机两场景取证（人类核验件·③-9）**：①带 key（凭据窗输入）＝/monitor 正常渲染＋硬件卡出数；②取消凭据窗＝全路径 401（页面不可达＝诚实终态）＋台账拒绝行入账（ip/route/fp=none 面）。截图落 `.collab/evidence/OPS-1213-WLRETIRE/`。

### S-3 本机守护/切换腿——现场码勘正后裁定：看门狗零改码，switch_proxy /health 腿持 key

**事实勘正（当轮现读，先于裁定）**：
1. 看门狗（gateway/ledger_watchdog.py）对反代/引擎的探活＝**裸 TCP**（`port_is_up` :614-629 `socket.connect_ex`；:616 注释具名「用 connect_ex 不用 urllib」）＝无 HTTP 请求＝无 key 可注＝**S-3 看门狗腿＝零改码**（TCP 可达性与 key 闸正交）；其 `fetch_watchlist`（:379）消费对象＝C2 门面 /watchlist（C1 collector_proxy 不服务该径＝现读零命中）且 :772 在册「watchdog no longer 消费」——C1 侧无该腿敞口。
2. **fp 册单向性硬事实**：OPS-1211-KEYSYM 枝甲后 `auth_key_files` 册只存指纹（sha256 不可逆）＝「沿 auth_key_files 同册现读取裸 key」在形制上不可能。本机进程要**出示**凭证只能从客户端侧裸 key 载体取——该载体＝消费者侧凭证存储（浏览器侧同款＝localStorage），**不是**网关 auth 源＝不触 R2-1 唯一真源条款（真源条款管验证面不管消费者凭证面，具名登记防误读）。

**裁定**：真实 HTTP /health 消费腿＝`gateway/switch_proxy.py` `health()`（:311-318，换窗安静判据用）——补 `Authorization: Bearer <key>`，key 载体＝候裁 H-1；无 key 可用＝该腿诚实显 401/ERR（既有错误面语义，禁静默当 PASS）。collector_proxy :568 出站 engine /health＝引擎无闸面零触。watchdog-launcher／ledger_watchdog 整件 diff＝0（③-5 机检）。

### S-4 Strata／NAS 消费腿＝本仓零改码＋外部挂账登记

- NAS A 面（腿①状态轮询／腿②IP 探活改持 key）：写权在 A＝知会件 EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1 已出（已投递态在册），**回执候**＝该回执＋真机核证＝S-5 刀门前置件①。
- Strata 侧消费腿（腿④）：控制台注入已弃用（web_root 弃用口径在册）＝若决策者页面仍载 ext.js 旧线＝S-2 反例面诚实降级，用户侧自证销账，不入本票码面。
- 本票对 A／Strata／C2 三面＝零写零代改（效力域五行沿出件在册）。

### S-5 时序硬门＝清零刀 commit 受验证回执前置闸（本票最关键裁）

**风险具名**：看门狗自动重拉＝盘上新代码借尸还魂。豁免清零若先于消费腿就位落盘，任一次自动重拉即把「四腿未就位＋豁免已清零」的断供态拉上在岗＝投产节奏硬门（用户目标①）被击穿。

**落码序三拍（写死）**：

```
拍一（票放行即可施工）＝前置兼容件：S-2 取头改写腿＋WWW-Authenticate 头
  ＋S-3 switch_proxy 持 key 腿＋守卫册新增锁（只加不减容忍＝白名单在场时
  这些腿同样无害）＋版本针不动。可 commit（主理）。
拍二（验证候，非施工候）＝两枚验证回执落盘：
  E-① A 腿持 key 核证件 .collab/evidence/OPS-1213-WLRETIRE-A-LEGS-VERIFIED.md
      ＝A 侧回执引用＋网关在岗观察（A 源 IP 对 /gateway/status /ext.json
      带 key 200＋fp 署名行；IP 探活腿旧免 key 请求转 401 后消失/转持 key）；
  E-② 订阅腿首下发验证件 .collab/evidence/OPS-1213-WLRETIRE-KEYDIST-FIRSTDROP.md
      ＝快照文件落盘现读（wc/hash）＋一行状态日志＋shadow 负锁在场。
  两枚缺任一＝拍三不开工（票内租约效力面追加条件＝回执不盘上＝刀不签注）。
拍三＝清零刀（S-1）＝单 commit：施工许可＝E-①E-② 盘上＋QA 闸（沿
  DEC-HOST-20261208-DEPLOY-QA-GATE）；commit message 必引两枚回执路径；
  commit 后即候用户开换码窗（口令窗归决策者，SVC-RESTART-DIVISION）。
```

**中间窗执行机制（票内写死）**：E-①E-② 落盘前，S-1 任何字面（常数删除/闸接线改写/example 键删）**不落工作树**＝刀笔居票面＋起草席草稿区，验证销账后一次性实例化施工——任何时点盘上代码＝「白名单在场」或「验证过的清零后态」两态之一，无中间断供态可供看门狗借尸。

### S-6 验收锁（全机械可判＋两枚人类取证）

1. **闭集核验**：`git diff --name-only <ANCHOR> | grep -vE '^(gateway/collector_proxy\.py|gateway/switch_proxy\.py|tests/selftest_proxy\.py|config\.json\.example|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1213-WLRETIRE\.md|\.collab/evidence/)$' | wc -l` ＝ **0**（刀笔与前置件可两笔，闭集同一）。
2. **退役直证 grep 零命中**：S-1 四文件面四词号 ＝ **0**（keyauth 例外具名沿 S-1）。
3. **守卫册随裁（tests/selftest_proxy.py 逐名反转销账）**：
   - 静态锁反转变体：`allowline`／`probeset`／`probegetonly` 三针现值＝各 1 → 终态各 **0**（:2177/:2190 现读）；`_AUTH_401_BODY` verbatim 针保持 **1**。
   - 行为锁反转：现 rec「INTK-0081 whitelist closed set: … keyless all 200」（:2355-2365）→ 改判＝**免 key 六径全 401 字节对等＋持 key 各 200** 两侧断言；现 rec「PROBE-IP-ALLOW: listed IP keyless GET … 200」（:2411-2425）→ 改判＝**列 IP 免 key 四径全 401**（IP 维度不再有任何证明力＝FG-TRUST-PROOF 口径落锁）＋`cfg_p["probe_allow_ips"]` 注入段随删。
   - 新增 Basic 行为锁（rec 名锁定 `WLRETIRE basic face: prompt header + decode leg + no second source`）：GET /monitor 无 key＝401＋`WWW-Authenticate` 头在场；`Authorization: Basic b64(":key")`＝200；pass 空取 user 变体＝200；解码失败＝诚实回落走原判定（错 key Basic＝401）。
   - harness 补 key 腿枚举归因（沿 GWKEYAUTH H-2 先例）：:631-669 pollExt/health push 助手、:1215-1217 `/health` 200 锁、:1228-1232 /gateway/status 形貌锁等免 key 调用点逐枚补 key＋完工回执列清单归因。
4. **主套不恶化**：selftest_proxy 终态全绿（基线 93/93＋新锁只增不减；gate 族计时敏感偶发红＝复跑销红＋具名归因沿开端读数）。
5. **邻面回归对基线（93/93 族全跑口径）**：selftest_monitor ≥**79/81**（gate_at×2 既成红不恶化）；selftest_gateway_status ≥**15/18**（GS-2/4/5 既成红不恶化）；selftest_watchdog ≥**47/48**（环境敏感既成红不恶化）＋**ledger_watchdog.py／watchdog-launcher.py 整件 diff＝0** 机检（S-3 零改码直证）；selftest_registry **6/6**；selftest_daily_report **15/15**；selftest_meter_exit **6/6**。
6. **fp 律零变锁**：`git diff <ANCHOR> -- gateway/keyauth.py | wc -l` ＝ **0**＋`git hash-object gateway/keyauth.py` ＝ `148bc0d364e32de748b620af7fcd40d0afb04aeb`（blob 全等＝强于 AST 差分口径，直取）；辅锁＝monitor/monitor.js diff＝0（S-2 甲枝零改直证）＋monitor/ext.js diff＝0。
7. **401 报文对等锁**：守卫册 `_AUTH_401_BODY` 字节锁在场＋在岗/夹具 401 body 逐字节对等（NAS 解析不改＝契约冻结红线机检）。
8. **编码守卫**：闭集内 py/json.example 件 noBOM＋全 CRLF（CHANGELOG BOM 态沿既有）——python 断言式退出码 0。
9. **人类取证两枚（非机械·收口环节）**：S-2 真机两场景截图件＋S-5 两枚验证回执件在盘（E-①E-② 内容规格见 S-5）。

### 租约段

```
path_globs:
  - gateway/collector_proxy.py
  - gateway/switch_proxy.py
  - tests/selftest_proxy.py
  - config.json.example
  - CHANGELOG.md
  - MANIFEST.md
  - .collab/evidence/OPS-1213-WLRETIRE*      （取证件登记面）
```

此外面禁写。**租约附加效力条件（S-5 写死入签注段）**：S-1 清零刀段的实例化签注须 E-①E-② 两枚验证回执在盘后方可签发；前置件段（S-2/S-3/S-6 新增锁）无此前置。

### 边界与票间关系

- 本票不裁：订阅腿五键配置（主理 config 工序）；换码窗执行与重启时点（权属决策者）；C2 对等面（其仓自走 TK-KEYWL-20261213-1）；A 侧消费代码（写权在 A）。
- 承票链：OPS-1208-GWKEYAUTH（白名单十枚出生票＝本票即其退役面）→ DEC-HOST-20261209-PROBE-IP-ALLOW（IP 四枚出生裁定＝本票清零面）→ OPS-1211-KEYSYM（fp 册＝S-3 单向性事实来源）→ 本票；对钉基准＝C2 R2-3 八枚。
- 对称终态对钉（两终端）＝零 IP 豁免面＋零路径豁免面＋key 唯一真源（fp 册三件套＋NAS 域内册）＝各面在场 auth 源一枚。

### 候裁单列

- **候裁 H-1**＝switch_proxy 本机腿裸 key 载体：候选①环境变量（沿 TOKEN_LEDGER_PYTHON 机况先例＝DEC-BAT-PATHS-LOCAL 同源链）；候选②config 新键（客户端凭证段）。两候选均＝消费者侧凭证面非网关 auth 源（S-3 具名登记）；推荐①（不入任何可同步文件＝泄漏面最小）。归主理放行拍。
- **候裁 H-2**＝`monitor/ext.js` 退役 shim 的 401 显样是否顺手收（删该 shim＝第三文件面）；推荐不收＝观察面沿登（web_root 已弃用口径在册）。

（草稿态：未开票、未签注租约、未施工；S-1 刀段受 S-5 二次闸。）

---
## 主理放行拍（2026-12-13 05:0x·append-only）

- 候裁 H-1＝**采候选①环境变量**（名 `TOKEN_LEDGER_GATEWAY_KEY`；switch_proxy 启动 bat 不改＝消费侧自设，INSTALL 增一行释义随前置件笔；不入 config 键不入仓内任何可同步文件＝泄漏面最小，沿 TOKEN_LEDGER_PYTHON 机况先例）。
- 候裁 H-2＝**不收**（ext.js 退役 shim 显样＝观察面沿登，web_root 弃用口径在册，不扩写域）。
- 放行＝维护票（normal 档）程序确认齐备：来源链四枚在册／准入自查四条过／验收全机械可判＋两枚人类取证／租约段闭集六件＋S-5 附加效力条件写死。**拍一（前置兼容件）即刻可施工；拍三（清零刀）租约签注受 E-①E-② 前置闸（E-①＝A 回执候、E-②＝订阅腿首下发候，两闸均在外部挂账面）。**

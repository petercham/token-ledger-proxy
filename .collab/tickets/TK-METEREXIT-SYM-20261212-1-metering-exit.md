# TK-METEREXIT-SYM-20261212-1 功能薄票：C1 计量出口面（GET /ledger-metering·双流各册各游标·用户裁定「按此定型开票走全链！」已落）

- Status: **已转正**（QA 票前复核放行·红0黄三随修①在册·用户裁 2026-12-13 D-20261213-meterexit-sym-ruling）——转正笔＝出票席 git mv 去 drafts 桶＋本 Status 行改钉＝主理令在册；正文与随修注①零回改
- 席位＝arch-metersym1（架构席·出票席）｜起笔现读＝HEAD `e145837`（git log 当轮现拉坐实）
- 契约真源＝`.collab/designs/TK-METEREXIT-SYM-20261212-design.md`（245 行·sha256[:16]＝`bc60b4ac6393cf55`·blob `8c84bf18358cb2540bb23210d49dd9ebfb2b87cd`）——**引用不回放**：§〇–§五正文＋§六修订注α（用户两笔勘正 α1/α2 逐字＋游标重议＋双流契约＋九键 envelope）全在此件在册。
- 用户裁定在册（主理转述 2026-12-13 01:2x 逐字）＝「按此定型开票走全链！」＝注α 修订后定形版获裁通过；α1/α2 两笔勘正原话逐字在设计 §6.1 在册。
- 代码真源＝`gateway/collector_proxy.py`＝blob `3296b7beabefd3160e25fb256c8c85686a2ed48f`／**1993 行**（HEAD `e145837` 面当轮现读·本票起笔零换码）；`gateway/keyauth.py` blob `148bc0d364e32de748b620af7fcd40d0afb04aeb`／311 行（只读引用零触面）。
- 编号自查＝tickets 桶＋tickets/drafts＋ledger grep "TK-METEREXIT" 全枚举当轮现读：设计件/回执两枚＝设计先行件族非票**不占号**＝票号 `TK-METEREXIT-SYM-20261212-1` 零命中＝可用。
- countersign 对钉＝主理白纸在册 `sha256("TK-METEREXIT-SYM-20261212")[:16]`＝**`1054e91547be881a`**（设计 §五-5 出件笔现算＋主理开票令白纸「沿此不重签」）＝本票效力值。登记级照登＝C2 先例 METERPUSH-1 正式值含顺位后缀（其票头勘正行在册），本面含后缀现算值＝`sha256("TK-METEREXIT-SYM-20261212-1")[:16]`＝`456a01807567686e`——两值并存照登＝若签核席按 C2 先例复核对钉，勘正行即此；不重签、以主理白纸 `1054e91547be881a` 行账。
- 票型准入自查＝C1 门面**新增只读入站面一枚**（GET 局部径＋config 门读取＝新行为面零语义面参与）→ 功能票（薄刀）型成立＝先例＝OPS-1208-LEDGERALL（/ledger-recent 只读面）／OPS-1208-GWKEYAUTH（default-deny 闸）／KEYPULL（config 空＝整腿停用缺省关先例）；非测量票（形制已由用户定裁＝零测项）。
- **引用精度勘正一枚（设计/回执→票面具名面值）**＝三族 Recorder 挂载行面值现读定形＝`Handler.recorder = Recorder(out)` **:1936**／`gate_rec` **:1940**／`reject_rec` **:1943**（设计 §一-1 与回执 append 所引 :1943/:1947/:1950＝当轮窗口目测偏差＝登记级勘正，语义零变；本票起笔现读坐实面值＝上列三枚＝后续守卫/租约以本票面值为输入）。

## 〇、四字段自包含

- **①背景链**＝用户裁定「并且同样应该和 LLM 相同功能对称设计」（C2 计量出口面 TK-METERPUSH-20261212-1 已闭环在先＝A＝NAS 算力池网关＝管理员唯一日常管理终端须汇聚全网域用量）＋勘正两笔 α1（游标去 day 标签＝「只要把日志粒度和记录字段做到位，剩下的都是查询筛选的问题」）＋α2（「拒绝日志和 token/生产日志……分别记录……已有形制的东西就不要新造！」）＋定裁「按此定型开票走全链！」＝本票。面现状锚（票体所需枚，设计 §一/§6.2 全量在册）：按日滚动写面＝`Recorder`（:130-149；:147 buffering=1；:141-148 跨日换册；:139-148 按 `rec["ts"][:10]` 选册）；两册路径面值＝`requests-{day}.jsonl`/`rejects-{day}.jsonl`（:771-772/:917）；挂载＝main :1936/:1943；既有只读径接线纪律＝:1678-1681（「this placement IS the guarantee」）/:1687-1689；默认拒闸＝do_GET :1665-1677（401 报文 `_AUTH_401_BODY` :688＋rejects 审计行 :1671-1674）；身份派生＝:646（machine_id 永不空）/:647-651（vport rpartition 沿 main :1915-1917 同款）。
- **②定性一句话**＝本票＝C1 门面新增**一枚只读 GET 端点** `GET /ledger-metering?stream=&file=&since=`：按流（requests/rejects）按册（既有日册名资源）读文件、按纯字节 offset 游标切行、九键 envelope 包装返回——**零触碰写段／零触碰语义面（转发/排队闸/鉴权判定）／零新鉴权代码（key 闸按接线位置覆盖）／零新凭证／零新 env／零日期游标**。
- **③直证（现读面，非事故）**＝A 已消费 `/gateway/status`（unified-status/v0 :636-681＝NAS 算力池读面白纸 :637-638）＝同一巡检腿挂计量拉取边际成本零；C1 行粒度字段已到位（设计 §6.2 证成锚：ts 秒级 :1467＋key/fp/ip/fwd :1468-1472＋prompt/cached/gen :1545-1546＋gen_ms/new_prompt/decode_tok_s/CANON_INT setdefault :1584-1591/:101＋rejects 行 :1384-1386/:1671-1674）＝A 侧按字段筛选零需游标带日期＝α1 在行面当场成立。
- **④代价账声明**＝新增一个 GET 入站面＝攻击面增量＝既有 key 闸护＋**默认关（config 门 `meter_exit_enabled` 缺省 false＝请求落透传腿吃上游 404＝route absent 语义）**双薄＝不开＝现网每一台 C1 与今日字节一致；门＝热读（沿 `_probe_ip_ok` 热读先例 :702-717＝只在 `gpath=="/ledger-metering"` 命中时才读一次 config＝其余路径零成本）；读段持各册 Recorder 锁一次（毫秒级）；单次响应封顶触顶续拉＝A 侧循环腿归 A 域；册不轮转不清理＝出口零反向触册。

## 一、定形（引用设计 §三/§六不回放·闭集·开放项按倾向全部落定＝不留候裁）

1. **端点**＝`GET /ledger-metering`（开放项⑥落定＝沿 `/ledger-*` 族名）。接线位置＝do_GET 局部面、**默认拒闸之后**（同 :1682/:1690 两径先例纪律）；**刻意不入 `_AUTH_ALLOW`（:689-691）不入 `_PROBE_ALLOW_ROUTES`（:700）**＝无/错 key＝401 `_AUTH_401_BODY` 字节对等（:1676）＋rejects 审计行照落（:1671-1674）＝零新鉴权代码。
2. **默认关（config 门）**＝`meter_exit_enabled` 缺省 false/缺席＝局部面不应答＝请求落透传腿由 upstream 回 404（带 key 亦 404）＝与 401 分立两格（沿 C2「404 route absent 与 401 分立」先例＝C1 语义等价态＝404 字节来源＝upstream 白纸登记）。门＝**每拍热读**（沿 `_gate_params`/`_probe_ip_ok` 热读免重启先例）＝开门＝config 改键即效零换码窗；换码仅代码面部署所需（看门狗托管重启）。
3. **双流契约（α2 落定＝契约要素）**＝`stream` 参数闭集 **{requests, rejects}**＝与既有两册一一对应（:771/:772/:917＋挂载 :1936/:1943）；非闭集值＝400；**缺省 stream=requests**（主用量流＝A 汇聚诉求本体；rejects 显式取用）。**各册各游标、rows 单流纯净**（一响应 rows 全等一册＝守卫可钉）；不合并、不新建统一流/第三册/聚合册（违 α2 白纸）。
4. **游标（α1 落定＝开放项③' 随本票落定）**＝**每册纯字节 offset 单数值**：
   - `file` 参数＝册名资源标识（**不含流前缀的日期键** `YYYY-MM-DD`；实体册名由 stream＋file 拼出＝`{prefix}-{file}.jsonl` 面值 :771-772 直构）；**缺省 file＝该 stream 最早在册册**（缺省态＝全量重放语义＝沿 C2「缺省全量」格；A 稳态按观察值换册＝见 5）。
   - `since`＝该册内字节 offset；六格全沿 C2 票 G4 骨架：**缺省 0＝全量／续拉不重不漏（`cursor_next`＝本批末行行末偏移）／非数值 400（`{"ok":false,"error":"shape_error: since must be an integer byte offset"}`＝沿 :784-785 三段体先例，具名面值定形）／越界（since＞该册 size 或 file 册不存在）＝`reset:true`＋从该 stream 最早在册册 0 重放（不 4xx＝fail-safe 沿 C2 reset 语义）／非行首入参对齐取下一行首／`meter_exit_max_rows` 2000＋`meter_exit_max_bytes` 1048576 双封顶＋首行豁免（开放项④落定＝面值沿 C2）＝触顶 `cursor_next` 截断续拉。**游标零日期标签零筛选语义**＝册名＝资源标识与游标正交（α1 直译）。
5. **envelope 九键闭集（开放项⑦落定＝九键）**＝
   `{ "machine_id": <派生>, "listen_port": <int|null>, "file": <本批 rows 所在册日期键>, "cursor_from": <入参读值>, "cursor_next": <下次续拉游标|null>, "reset": <bool>, "head_ts": <本批首行 ts 观察值|null>, "tail_ts": <本批末行 ts 观察值|null>, "rows": [ <册行对象原样...> ] }`
   ——行体＝册内 JSON 对象**原样数组**＝零新增/零改名/零重排（G2 字节等值机械对钉）；`file` 观察键＝A 稳态换册机制（A 游标簿键＝(machine_id, stream, file观察值)→offset；观察值变＝新册从 0 起＝稳态增量读）。`machine_id`＝:646 表达式读值、`listen_port`＝:649-651 读值（不可解析＝null 照登沿 vport 先例 :651）＝**身份两键既有面派生零新 env**（与 C2 裁定②同款＝守卫格钉「出口身份两键＝/gateway/status 同拍读数等值」）。
6. **读并发纪律**＝requests 流读段持 `Handler.recorder.lock`（:134）、rejects 流读段持 `Handler.reject_rec.lock`（各册各锁＝锁本体零改）＋只返回完整行（截到最后一个换行符）＝append 中途半行不可见（撕裂格守卫钉）。
7. **失效发现面**＝handler 异常＝stdout 一行归因（`[gateway] metering exit read failed: <原因>` 形制沿 auth 状态行先例 keyauth :267＋`[gateway]` 前缀族）＋fail-open＝读面异常不拖服务不 raise；出口不往任何台账写（防第四本账）。

## 二、射程（写集闭集·禁通配扩面）

```
gateway/collector_proxy.py        ← do_GET 局部径一枚＋游标/replay 读函数一枚（正向分页版，形制近 _ledger_page :754）＋config 门/体量读值＋envelope 装配（估 ≤80 行·设计 §五-4 预算）
tests/selftest_meter_exit.py      ← 新守卫册（§三 G1–G6 免真机判据格；命名沿仓内 selftest_*.py 族先例）
```

- **零触枚举（点名勿并）**：`Recorder` 类本体全部（:130-149 含 :147 开册制/:141-148 换册制/:139 选册律）＝按日滚动策略不因出口改（负清单条 3 直证面）；requests/rejects 行字段构造全部（:1467-1472/:1496/:1545-1555/:1573-1591＋:1384-1386/:1671-1674）＝出口零注入；`_AUTH_401_BODY`/`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 三闭集字节零改（G3 静态钉）；`keyauth.py` 全件零触（blob 对钉 `148bc0d3…`）；`/ledger-recent`（:1682-1686）/`/ledger-rejects`（:1690-1695）两面分页语义零触＝查看面与出口面分立（负清单条 7）；`Gate`/转发腿 do_POST 全段/monitor 族/paths.py/keydist 快照腿零触；`config.json` 本体不改（开门＝运维窗笔用户自改；config.json.example 注释更新＝可选运维窗笔不入本票写集）；`tests/` 其余各册零触。
- **本票新文件面**＝tests 新册一枚（代码面单文件＝设计 §五-4 预算兑现）。

## 三、判据（机械可判·免真机硬门 G 系列＋真机轻腿）

**免真机硬门（收口门·in-process 夹具沿 OPS-1208/selftest_proxy 先例）**：

- **G1 config 门两格分立**＝`meter_exit_enabled` 缺省 → 带合法 key GET → 非局部应答（落透传腿＝夹具 upstream 回 404 直证「route absent 语义」格）；门开 → 路由在位见 G2+。带 key 门闭＝非 401（与 G3 分立减两格勿并）。
- **G2 出口行＝册行字节等值格**＝夹具册（多行含畸形行/撕裂尾）→ `rows` 逐元素＝册逐行 `json.loads` 等值＋出口层零增/零删/零改名键静态钉＋畸形行跳过不 500（沿 :819 先例语义）。
- **G3 key 闸按位置覆盖直证格**＝开门态：无 key → 401 `_AUTH_401_BODY` 字节对等；错 key → 同格；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 两闭集不扩静态钉＋接线位静态钉（局部径在闸之后＝placement 保证直读）；401 落 rejects 审计行照落断言（method GET＋route）。
- **G4 `?since=` 游标六格断言族**＝①缺省（file 缺省＝最早在册册，since 缺省 0）＝全量＋`cursor_next`＝末行行末；②since＝中段 → 续拉不重不漏（两拍拼接＝册全行集守恒）；③since 非数值 → 400 `shape_error` 三段体；④since＞size 或 file 不存在 → `reset:true`＋从最早在册册 0 重放（不 4xx）；⑤since 非行首 → 对齐下一行首（不吞半行不重发）；⑥行数/字节触顶 → `cursor_next` 截断＋A 式循环收敛行数守恒＋首行豁免格（单行超 MAX_BYTES 仍发一行）。
- **G5 双流分立与册零写格**＝`stream` 闭集外值 400；requests/rejects 各流 rows 纯净（一响应不混两册行）；跨日续拉格（A 按观察换册：旧册读空→file 观察值前进→新册 0 起，两册拼接不重不漏）；出口调用前后两册文件 `(mtime_ns,size,全字节)` 恒等断言（写面零触直证）＋读路持对应 Recorder 锁静态钉。
- **G6 身份与 envelope 闭集格**＝九键闭集键名逐枚断言；`machine_id`/`listen_port` ＝同拍 `_gateway_status_payload` 读值等值断言（派生单源）；`head_ts`/`tail_ts` 观察值＝本批首末行 ts（观察不入判定＝不参与游标过滤断言）。

**真机随窗（交付账·候主理排窗·轻腿）**：
1. 换码窗自拉自验 curl 一发＝开门（config 改键热读即效）带 key → 200 九键 envelope＋身份两键直读对钉；无 key → 401；门闭带 key → 上游 404。
2. 回归两面＝`/ledger-recent`/`/ledger-rejects` 既有探针重放绿＋data/ 两册行数只增（基线随窗现读）。

**灰度判据（票内声明字段）**＝§三 G1–G6 免真机全绿＝施工收口；真机腿 1/2 入交付账不阻塞收口（沿 C2 姊妹票 §三形制）。

**证伪条件（票级）**＝真机窗「开门带合法 key 仍非 200」或「rows 与册行不等值」或「rows 混流」≥1 例＝收口门回退修票；游标/参数面值漂移＝参数级复议呈报（**复议只及参数字面形制，不及 α1 去日期游标/α2 双流分立/用户定裁本体**）。

## 四、生效前置与并发（点名）

- 代码面＝换码＋反代进程重启生效（看门狗托管沿册）；**门/体量＝config 热读**（沿 `_gate_params`/`_probe_ip_ok` 免重启先例）＝开门/调体量零换码窗＝两段零耦合＝可先换码（门闭零行为）后开门。
- 开门运维笔＝`config.json` 置 `"meter_exit_enabled": true`（用户/运维窗笔＝非代码面非本票写集）；A 侧 key 一枚入 fp 册（`data/auth-keys.json` 既有形制＝零新凭证运维笔）。
- 在途租约现读自查＝`.collab/ledger/leases.jsonl` 尾枚当轮现读＝OPS-1208-GWKEYAUTH（ts 2026-12-08T02:22:24Z，path_globs `gateway/collector_proxy.py`＋`tests/**`＝同文件族）＝其后续 KEYSYM/KEYPULL 施工链已投产在 HEAD 在册＝账本尾无更新租约行＝现读面**无在途同文件族冲突**；票面兜底条款保留＝**起施工笔现读 leases 尾为准**·若届时在途则同文件族串行候收口。
- 真机随窗与矩阵窗串行闸＝错峰律沿册。

## 五、租约＋countersign（呈报字段·不手写账本）

- 仓内腿呈报：seat=engineer，path_globs＝`gateway/**`＋`tests/**`（沿仓内 leases 先例形制）；exact 写面＝`gateway/collector_proxy.py`＋`tests/selftest_meter_exit.py`（§二闭集）。
- `data/**` 不请写租约＝观测域（出口只读册；A 侧不触本仓）。
- countersign＝**`1054e91547be881a`**（主理白纸沿册不重签＝对钉行见票头；含后缀现算值 `456a01807567686e` 照登备勘正＝登记级）。
- 账本零手写＝租约行候架构签注后由 lease-issuer.py 实例化（本席开票笔不请租约不签注）。

## 六、候裁面＝**空**（开放项六枚全部按强倾向落定＝用户「按此定型开票走全链！」覆盖）

落定登记（对应设计 §6.6 表）：①消费方向＝甲案 A 拉取（终裁收口）；③' 参数载体＝`stream`＋`file`＋`since` 三参数（file 日期键不含流前缀＝拼合面值直构 :771-772 对钉）；④体量＝config 键 `meter_exit_max_rows`＝2000／`meter_exit_max_bytes`＝1048576（沿 C2 面值）；⑤回拨晚写敞口＝A 侧去重键 (machine_id, stream, file, offset)＝EXT 素材知会 A 域（不入契约代码面）；⑥端点名＝`/ledger-metering`；⑦envelope＝九键（`file` 观察键在册）。
- **不挂候裁面（点名勿呈）**＝α1 游标去日期（用户勘正定死）；α2 双流分立（用户勘正定死）；甲/乙方向（定裁）；新凭证/新 env（零＝定死）；行字段入册注入（写面零触定死）。

## 七、负清单（沿设计 §四七条·票体复述不重定义）

1. 不落 A 侧汇聚实现（汇聚/统计归 A 域 D:/compute-pool-gateway；EXT 素材设计 §五-2/§6.3 在册＝成文投递归主理）。
2. 不新建凭证不新建鉴权代码（key 闸按位置覆盖＝fp 册/键环零改动；两白名单闭集不扩）。
3. 日册滚动策略不因出口改＝Recorder 写段/分册形制/buffering=1/无轮转无上限全零触；不做聚合册镜像册（真源搬家禁＝各机账本真源留本地）。
4. 出口默认关＝`meter_exit_enabled` 缺省 false＝缺省零行为变化＝现网每台 C1 与今日字节一致（G1 直证）。
5. 不建轮转/上限/清理反向机制（封顶只约束单次响应；历史册人工归档既成运维现实＝以 reset 格适配不禁止）。
6. 不碰语义面（转发/排队闸/鉴权判定零参与）；读面异常不拖服务（stdout 归因一行＝fail-open）。
7. 不改既有读面（/ledger-recent·/ledger-rejects 反向游标查看面零触＝出口正向 replay 面独立另径各司其职）。

## 八、沿账关联与分立（点名勿并）

- **设计先行件 TK-METEREXIT-SYM-20261212（含注α）**＝契约真源（引用不回放）；本票＝其 §五-4 建议编号顺位的正式开票。
- **姊妹仓 C2 票 TK-METERPUSH-20261212-1**＝对称先例（六格游标门/reset/封顶/默认关形制出处＝只借语义不并码；C2 票已闭环在册）。
- **OPS-1208-LEDGERALL／OPS-1208-GWKEYAUTH／OPS-1211-KEYSYM／OPS-1211-KEYPULL**＝既有读面接线/默认拒闸/key 族/缺省关先例＝本票零改其制只沿其形。
- **INTK-0001（分册案）**＝rejects 分册形制出处＝α2 裁定之既有形制本体＝本票只出流零改其制。
- **A 侧 EXT 件**＝消费面素材（含去重键 (machine_id,stream,file,offset) 知会）归主理成文投递＝与本票互不阻塞。

## 九、纪律申明

- 本稿＝草稿：账本零手写、租约未请未签注、`gateway/**`＋`tests/**`＋`data/**` 本席零改、真机零触、key/token 零明文入件。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全数出处＝仓内现读行锚＋设计/回执件 blob 成对＋链上裁定转述白纸）。
- 转正 commit subject 带 `[TK-METEREXIT-SYM-20261212-1]`＋Refs 三钉（用户定裁与两勘正（设计 §6.1 逐字）· 设计正文 blob `8c84bf18` · countersign 对钉行）。
- 判词归签字席；排产候主理；修码归工程席；AMEND 体例沿册。

（票体完）

## 附·随修注①（出票席修票笔·2026-12-13·真源＝QA 票前独立复核回执 `.collab/returns/qa/TK-METEREXIT-SYM1-prereview-receipt.md`（入链 d267acf→cbfe613→da80f90·sha256[:16]＝`c7eb9e1d85c76e1a`·总判＝放行＋黄随修·红零枚黄三条））

就地具名修形制（沿 C2 姊妹票 SENDGUARD/KEYSYM 修票惯例＝引用面值精度面就地勘正＋本节登记账；既成段语义不回改）。修票笔＝Y1 写集扩容（主理裁定案 a 落定形）＋Y3 登记级补记；零触契约语义与判据骨架（G1–G6 不变）。沿签 `1054e91547be881a` 不重签。

- **①〔黄Y1·§二 写集闭集扩容＝三枚 exact（主理裁定案 a＝声明 bump＋写集扩容）〕**＝QA 直证碰撞坐实＝仓内功能改动每笔 bump 纪律白纸＝`GATEWAY_VERSION = "rev17u"  # self-reported in /capabilities; bump with each functional change`（collector_proxy.py **:104**）；本票＝功能改动＝**bump rev17u→rev17v 声明入本票**；bump 后 `tests/selftest_proxy.py` 版本针必红——受影响针面**两枚**现读点名：其一＝KEYPULL keyauth 族版本锁段（**:2600-2612**＝`_kneed["rev17s"]==0 and _kneed["rev17u"]==1` 断言行 :2612，针读源 `_asrc`＝collector_proxy.py 全文）；其二＝keydist ③-8 版本锁段（**:3146-3149**＝`_vneed["rev17t"]==0 and _vneed["rev17u"]==1 and _vneed["fam"]==1`，针读源 `_wsrc`＝同文件 :3109）——两面对 collector_proxy.py 的 `"rev17u"` 计数同拍归零＝不收口必红。定形写死＝**§二 写面闭集增第三枚 exact＝`tests/selftest_proxy.py`（改动面＝仅上述两枚版本针改钉段：`rev17u`→`rev17v` 计数针随动＋注释随动沿「同 INTK-0080/0081 family-needle 先例＝版本针随 bump 改钉」既有白纸 :2599-2600）**；施工时 bump（:104 一枚改钉）＋两面对钉**同笔落**＝三处一体不可拆。§二 原闭集块效力随本注续写不覆写：现势三枚＝`gateway/collector_proxy.py`＋`tests/selftest_meter_exit.py`＋`tests/selftest_proxy.py`（仅版本针改钉段）。§五 租约呈报 exact 三枚随动（path_globs 不变）。
- **②〔黄Y2·用户终裁仓盘独立登记笔补登（登记面·主理令归出票席代执）〕**＝用户裁定两笔＋定裁此前仅在册＝主理转述白纸＋设计 §6.1/票头引用面，**仓盘 `.collab/decisions/` 桶独立登记笔缺位**＝本修票轮补登＝新建 `.collab/decisions/D-20261213-meterexit-sym-ruling.md`（单独 commit＝登记件本体另笔在册可追）。效力点名＝开放项六枚按强倾向落定＝候裁面空（票 §六 已按此落）。
- **③〔黄Y3·§四 租约现读真源补记〕**＝§四「在途租约现读自查」行现读真源补＝「leases.jsonl 尾枚」之外**＋项目面 `.collab/config/seat-permissions.json` 现读**（注入制换代在册＝leases.jsonl 尾停 OPS-1208-GWKEYAUTH 2026-12-08＝租约实例化真源已迁注入面＝`instantiated_from .scratch/seat-permissions-proj-*.json` 尾行白纸在册）＝两面皆现读＝起施工笔兜底条款随动＝**起施工笔现读 leases.jsonl 尾＋seat-permissions.json 现势为准**。登记级零判据输入。

（随修注①完·逐条对位 QA 黄Y1/Y2/Y3·红零枚无需红修·契约语义与 G1-G6 判据零动·countersign `1054e91547be881a` 不重签）

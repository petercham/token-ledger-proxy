# TK-METEREXIT-SYM-20261212-1 票前独立复核回执（qa-metersym1·fresh-eyes）

- 复核对象＝`.collab/tickets/drafts/TK-METEREXIT-SYM-20261212-1-metering-exit.md`（出票席报 sha 待现算对钉）
- 体例先例＝C2 姊妹仓 `.collab/returns/qa/TK-METERPUSH1-prereview-receipt.md`
- 纪律＝全程只读＋只写本回执；不改票面/设计/代码；真机零触；跑码只读一律仓内现行 python
- 状态：**进行中**（骨架锚笔）

## 一、钉值对账（哈希与链上锚·本席当轮独立现算）

- 哈希四枚现算全中：票草稿 sha256[:16]＝**efe23f0a5319dfea** ✓（现算全式 `efe23f0a5319dfeabc38aad88579dd73…` 前 16 逐字符＝出票席自报值；107 行 ✓＝票面行数吻合）／设计件 sha256[:16]＝**bc60b4ac6393cf55** ✓（现算全式前 16 吻合；245 行 ✓；blob `git hash-object`＝**8c84bf18358cb2540bb23210d49dd9ebfb2b87cd** ✓＝票头/回执 blob 面值吻合）／countersign 现算 sha256("TK-METEREXIT-SYM-20261212")[:16]＝**1054e91547be881a** ✓＝票头效力值逐字符吻合／含后缀现算 sha256("TK-METEREXIT-SYM-20261212-1")[:16]＝**456a01807567686e** ✓＝登记级照登值吻合。
- 链上锚三笔现拉：**e145837**（设计注α笔＝票面「起笔现读＝HEAD e145837」基线 ✓）→ **da0243e**（票草稿笔·父笔＝e145837 ✓＝基线声明属实；写集＝恰 drafts 一枚 ✓）→ **091ccbe**（开票腿回执笔·父笔＝da0243e ✓）。三笔俱在 main 链 ✓。
- 代码真源对钉：`git ls-tree HEAD gateway/collector_proxy.py`＝blob **3296b7beabefd3160e25fb256c8c85686a2ed48f** ✓＝票面/设计面值；行数 **1993** ✓；`gateway/keyauth.py`＝blob **148bc0d364e32de748b620af7fcd40d0afb04aeb** ✓／**311 行** ✓（票面「311 行」吻合）。
- 编号自查复核：tickets 正式桶＋drafts＋ledger.jsonl grep "TK-METEREXIT"＝drafts 一枚（本草稿）外**零命中** ✓＝「不占号」成立。
- countersign 取用判定（任务单点名）＝**绿**：C2 先例正式值确含顺位后缀（其票沿签 `e2cd8520069a61ad`＝含后缀现算值＝C2 回执 §〇 在册），本票方向相反＝效力值取**不含后缀**主理白纸值＋含后缀值登记级照登备勘正＝方向差有据＝主理白纸「沿此不重签」为权源（白纸指令覆盖惯例；C2 设计 §六-4「正式值以开票笔现算为准」在本票的读法＝开票笔白纸选定沿主理值＝自洽）；两值并存＋勘正行在册＝签核席若按 C2 惯例对钉有白纸路径＝形制合规无需随修。〔但白纸出处的仓内独立登记缺位＝见 §八黄 Y3〕
- 跑码口径：sha 现算与行数现读用仓内惯例解释器 `python`（沿 KEYPULL 票起草笔同款 `python tests/selftest_proxy.py` 实跑形制）；真机零触（无端口触碰、无 GET/POST 端点、无重启）。

## 二、定形忠实性（已裁要素逐条对咬＝零新议零走样）

- **α1（游标零日期标签）**＝票 §一-4 游标＝每册纯字节 offset 单数值＋`file`＝册名资源标识（日期键不含流前缀＝拼合面值 `{prefix}-{file}.jsonl` 对钉 :771-772）＋白纸「游标零日期标签零筛选语义＝册名与游标正交」✓＝设计 §6.3 乙枝四句白纸逐条落票＝零走样；`cursor_from`/`cursor_next` 纯数值 ✓（§6.5 效力随写不落原文＝票体已是现势值）。
- **α2（双流分立各册各游标）**＝票 §一-3 `stream` 闭集 **{requests, rejects}**＋与两册一一对应（:771/:772/:917＋挂载 :1936/:1943）＋缺省 stream=requests（落定级小择＝设计 §6.4 未定缺省值＝用户 α2「分别记录禁新造」不破）＋非闭集 400＋rows 单流纯净＋「不合并/不新建统一流/第三册」白纸 ✓；gate-events 不入＝沿设计 §3.3 原判（α2 后仍在册）。
- **九键 envelope 闭集**＝§一-5 键名序 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}` 逐键对设计 §6.5 九键 ✓（＝C2 八键＋`file` 观察键＝适配差登记沿册）；行体＝册行原样数组零增删改名 ✓。
- **config 门缺省关＋404/401 分立**＝§一-2 `meter_exit_enabled` 缺省 false/缺席＝局部面不应答＝透传腿吃 upstream 404（带 key 亦 404）＝与无/错 key 401 `_AUTH_401_BODY` 分立两格 ✓＝设计 §3.1 逐字对咬；门＝每拍热读沿 `_probe_ip_ok` 热读先例（:702-717 现读属实＝config 热读免重启白纸在码 :706-708）✓；key_snapshot_url 空＝整腿停用缺省关先例＝config.json.example 注释白纸现读在位 ✓。
- **身份两键零新 env**＝machine_id＝:646 表达式（现读＝`(cfg.get("machine_id") or "").strip() or socket.gethostname()`＝永不空 ✓）＋listen_port＝:649-651 rpartition/ValueError→None（现读 ✓）＝与 `_gateway_status_payload` 同源派生 ✓；票体零新 env 字样 ✓。
- **既有 key 闸按位置覆盖零新鉴权**＝§一-1 接线位＝默认拒闸之后＋刻意不入两白名单闭集（:689-691/:700 现读属实）✓。
- 结论＝定形要素全部按已裁落票体＝**零新议零走样**（缺省 stream/file 两枚小择＝票面声明落定＝设计白纸授权「归票面」范围内）。

## 三、对钉面零漂移（票内行号逐枚现读＋Recorder 勘正独立复核）

票面所引 collector_proxy.py 行号逐枚现读（blob 3296b7be 面＝HEAD 面）：

- `Recorder` 类 :130-149 ✓（:134 self.lock／:139 选册律 `rec.get("ts")[:10]`／:141-148 跨日换册／:147 开册 `buffering=1`）——全部命中。
- 两册路径面值 :771/:772（`requests-{day}`/`rejects-{day}`）✓／:917（rejects 读面同款）✓。
- do_GET 路由段：默认拒闸 :1665-1677 ✓（401 报文 `_AUTH_401_BODY` :688 ✓＋rec401 GET 审计行 :1671-1674 `method:"GET"` ✓）；接线纪律白纸 :1678-1681（「this placement IS the guarantee」:1681 ✓）；`/ledger-recent` :1682-1686 ✓；`/ledger-rejects` :1690-1695 ✓；透传腿起 :1696 ✓；`_AUTH_ALLOW` :689-691 ✓／`_PROBE_ALLOW_ROUTES` :700 ✓；热读先例 `_probe_ip_ok` :702-717 ✓。
- 读面先例 `_ledger_page` def :754 ✓（票 §二「形制近 _ledger_page :754」）；400 三段体先例 :776-777/:784-785 ✓（面值 `"before must be an integer byte offset"` 在位＝票内新面值 `shape_error: since must be an integer byte offset`＝具名定形新字面＝票面自declare＝不算漂移）；畸形行跳过 :819 ✓。
- 行字段族：ts 秒级 :1467 ✓／key/fp/ip :1468-1469＋fwd :1470-1472 ✓／prompt/cached/gen :1545-1546 ✓／gen_ms :1584／new_prompt :1587／decode_tok_s :1588-1589／CANON_INT setdefault :1590-1591＋面值 :101 ✓；rejects 行 POST 面 :1384-1386 ✓。
- 身份段 :646（machine_id）/:647-651（vport）✓＋main 同款 rpartition :1915-1917 ✓；unified-status/v0 :636-681（NAS 算力池白纸 :637-638 ✓）。
- 闸 POST 面 :1371 ✓（key 闸挂点段）。
- **Recorder 挂载勘正独立复核＝属实**：现读 `Handler.recorder = Recorder(out)` **:1936**／`Handler.gate_rec = Recorder(out, "gate-events")` **:1940**／`Handler.reject_rec = Recorder(out, "rejects")` **:1943** ＝票面值三枚全中；设计 §一-1/回执 append 所引 :1943/:1947/:1950 确系偏七行（代码 blob 未变＝设计面值纯目测偏差）＝勘正登记级成立、语义零变。
- keyauth.py 锚随读：`key_ring` def :221 ✓（设计 §一-3 :221-255 ✓）／`auth_ok` def :258＋总 catch 归因行 :267（票 §一-7 归因形制出处）✓／`auth_ok_decide` def :271＋`sha256(raw)[:8]` 查环 :287-288 ✓。
- **判定：锚点逐枚命中＝零漂移**（含勘正一枚复核属实）。

## 4. 写面闭集完备性（零触枚举覆盖性＋两枚 exact 够刀性）
（待做）

## 5. 判据机械可判性（G1–G6＋真机轻腿两枚）
（待做）

## 6. 候裁面空核验
（待做）

## 7. 鉴权接线（既有 key 闸覆盖 GET 面对咬）
（待做）

## 8. 在途租约与冲突（leases.jsonl 尾枚现读）
（待做）

## 9. 总结判＋红黄清单
（待做）

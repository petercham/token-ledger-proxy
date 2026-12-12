# TK-METEREXIT-SYM-20261212-1 票前独立复核回执（qa-metersym1·fresh-eyes）

- 复核对象＝`.collab/tickets/drafts/TK-METEREXIT-SYM-20261212-1-metering-exit.md`（出票席报 sha 待现算对钉）
- 体例先例＝C2 姊妹仓 `.collab/returns/qa/TK-METERPUSH1-prereview-receipt.md`
- 纪律＝全程只读＋只写本回执；不改票面/设计/代码；真机零触；跑码只读一律仓内现行 python
- 状态：**收线**（总判＝放行＋黄随修·红零枚黄三枚）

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

## 四、写面闭集完备性＋两枚 exact 够刀性

- 独立复核「代码面只需 `collector_proxy.py` 一枚」成立：本仓**无独立路由注册表文件**——全部 GET 路由＝do_GET 内联 if 链（:1601/:1617/:1682/:1690 现读），新局部径＝该文件内插一段；config 门/体量读值＝`load_config` 热读腿已在件（:123-127→paths.py 零触）；游标/replay 读函数＝模块级 def 与 `_ledger_page` 同处（:754 同文件）；envelope 装配＝do_GET 段内。`keyauth.py` 零路由零涉（KEYSYM 策略面留本体白纸 :85-91 在码）＝**两枚 exact 对代码面够用** ✓；估 ≤80 行与设计 §五-4 预算一致。
- 零触枚举覆盖性独立扫面：出口刀可能触面＝Recorder 写段/行字段/三闭集/两既有读面/Gate/转发/monitor/paths/keyauth/keydist 腿/`_query_params`(:891 共用读参腿，零改需要)/`client_ip`/`_send_fixed`——票面具名＋「其余零触」兜底语义涵盖；`data/**` 观测域不请写租约＝沿 gitignore 律 ✓。
- 〔黄 Y1〕**写面闭集与 GATEWAY_VERSION 换码纪律碰撞未处置**：仓内纪律＝常数自注白纸 "bump with each functional change"（:104）＋CHANGELOG 惯例＝凡功能性面必 rev bump（连 INTK-0001 直修都 rev17r→s；KEYPULL 微档 rev17t→u）。本票＝新增功能面→按惯例应 bump rev17u→rev17v；但 bump 后 `tests/selftest_proxy.py` KEYPULL 版本针锁（现读 :2600-2612＝`rev17u` 计数须＝1／`rev17s`＝0）**必红**＝须同窗改钉该针＝`tests/selftest_proxy.py` 施工第三枚＝在票 §二 闭集之外（§二 白纸「tests/ 其余各册零触」）；若相反选择零 bump＝违常数白纸＋CHANGELOG 惯例且 `/capabilities` 自报版本与实际功能漂移。先例＝KEYPULL 回执自证「自票字面针与 bump 构造性互斥＝随 bump 改钉归因在册」＝该随动腿历来在写集内解决＝本票漏列。两案随修（任一即可）：a) 票面声明 bump rev17u→rev17v＋`tests/selftest_proxy.py` 版本针随动改钉一枚扩容入写集；b) 票面声明零 bump＋归因登记（沿直修族「GATEWAY_VERSION 零 bump」先例）。不触契约语义与 G 判据成立性＝黄非红。
- 〔黄 Y3·登记级〕§四 在途租约结论对 `leases.jsonl` 字面真（见 §八）；但本仓租约面 **2026-12-11 起已换代**＝KEYPULL 收口笔 `0ef9e23` 白纸「project seat-permissions injection」＝现行在岗面＝`.collab/config/seat-permissions.json`（项目面注入制），且 CHANGELOG INTK-0008（2026-12-11）所登 lease hash `95beeb42` 未入 `leases.jsonl`（尾仍停 2026-12-08＝现读坐实）。＝「起施工笔现读 leases 尾为准」兜底条款的字面真源已换代＝勘正建议＝票 §四 兜底行补「＋项目面 seat-permissions 现读」一句。不阻断（票自带现读兜底＋本仓现无第二在途同文件族＝两面现读均零冲突）。

## 五、判据机械可判性（G1–G6 逐判＋真机轻腿口径）

- **G1 config 门两格分立——可判 ✓**：夹具 upstream（selftest_proxy 假上游先例在册）两态＝门缺省带 key GET→非局部应答＝夹具上游回 404 直证「route absent 语义」格；门开→G2+ 路由在位；「门闭带 key＝非 401」与 G3「开门无 key＝401」两格输入面分立（闸先于局部面＝门闭无 key 亦 401＝票 §一-2 白纸只断「带 key 亦 404」＝与实码语义自洽勿并）。
- **G2 出口行＝册行字节等值格——可判 ✓**：夹具册多行含畸形行/撕裂尾→`rows` 逐元素 json.loads 等值＋出口层零增删改名键静态钉＋畸形行跳过不 500（沿 :819 先例）。措辞注（登记级·沿 C2 回执同名先例）＝「字节等值」标签下判据本体＝loads 等值＋键集静态钉（envelope 经 json.dumps 重序列化＝行文本字节恒等不作断言＝实现「原样」由零增删改名断言约束）＝不碍可判性。
- **G3 key 闸按位置覆盖直证格——可判 ✓**：401 `_AUTH_401_BODY` 字节对等断言（常量现读 :688 可抄）＋两闭集不扩静态钉＋接线位静态钉（局部径在闸之后＝源码序直读＝:1682/:1690 同族先例 harness 在册）＋401 落 rejects 审计行断言（method GET＋route＝:1671-1674 现读形制）。
- **G4 游标六格断言族——可判 ✓**：①缺省全量＋`cursor_next`＝末行行末（夹具可算）；②中段两拍拼接行集守恒；③非数值 400 具名面值（票面具名定形新字面在册＝`shape_error: since must be an integer byte offset`）；④since＞size 或 file 不存在→`reset:true`＋最早在册册 0 重放不 4xx（夹具任意构造）；⑤非行首对齐下一行首；⑥双封顶（config 旋钮 `meter_exit_max_rows`/`meter_exit_max_bytes` 存在＝夹具注小值）＋首行豁免格（单行超 MAX_BYTES 仍发一行＝夹具单行巨行可构造）＋触顶截断续拉循环守恒。六格全夹具面机械可判＝无低频格依赖真机。
- **G5 双流分立与册零写格——可判 ✓**：闭集外值 400／rows 单流纯净／跨日续拉（夹具两册 D1→D2 观察换册拼接守恒）／出口前后两册 `(mtime_ns,size,全字节)` 恒等断言／读路持对应锁静态钉（AST/源码核）。观察注（登记级）＝「最后一册读空→file 观察值」终格票面未字面钉死（沿设计 §6.3「空 rows 信号续换」推读＝无下一册＝观察值保持现册最自然）；夹具断言按「保持现册」钉即可＝若要字面定死可随修补半句＝不影响判据成立性。
- **G6 身份与 envelope 闭集格——可判 ✓**：九键键名逐枚断言；machine_id/listen_port＝同拍 `_gateway_status_payload` 读值等值（夹具 config 注 machine_id/listen 两键即可对钉＝派生单源现读 :646/:649-651 成立）；head_ts/tail_ts＝本批首末行 ts＋「观察不入判定」＝rows 与 ts 观察值无关性断言（夹具注异常 ts 行仍全量返回即可判）。
- **真机轻腿两枚口径清晰 ✓**＝换码窗 curl 三态（开门带 key 200 九键＋身份两键对钉／无 key 401／门闭带 key 上游 404）＋两既有读面探针重放绿＋data/ 两册行数只增（基线随窗现读）＝交付账不阻塞收口＝沿 C2 姊妹票 §三形制。灰度判据声明字段＋证伪条件（含「复议只及参数字面不及 α1/α2/定裁本体」边界）在册 ✓。

## 六、候裁面空核验

- 票 §六 白纸「候裁面＝空」＋落定登记六枚（①甲案收口／③' 三参数／④ 2000/1048576／⑤EXT 素材／⑥端点名／⑦九键）＝与设计 §6.6 开放项现数 6（①③'④⑤⑥⑦）逐枚对表闭合 ✓。
- 票体全文扫残留：无「候裁」「呈参」「另票再裁（契约要素级）」字样残条；「不挂候裁面」点名清单（α1/α2/甲乙/新凭证/行字段注入）与设计注α效力段一致 ✓；gate-events 不入＝设计 §3.3 原判（无汇聚诉求在册）非候裁 ✓。**判定＝候裁面真空 ✓**。

## 七、鉴权接线对咬（关键判项）

- 现码实态＝do_GET **默认拒闸护整个 GET 面**（:1652-1677＝H-1 default-deny 白纸「everything that fell through to the pass-through surface needs a key」＋无 /v1/ 前缀测试）——**非只护 POST**：闸覆盖 GET 成立 ✓。POST 面另有一枚 :1371（两闸分立各护各方法）。
- 票 §一-1 接线位「do_GET 局部面、默认拒闸之后（同 :1682/:1690 两径先例纪律）」＝与现码路由实态逐字节对咬 ✓：两既有 ledger 径正居闸后（:1682/:1690）＝「this placement IS the guarantee」（:1681）滚用合法。
- 两白名单闭集（`_AUTH_ALLOW` :689-691／`_PROBE_ALLOW_ROUTES` :700）不含新径＝闸必拦；`/ledger-metering` 亦不受探活 IP 例外（helper 只在 GET 面按 `_PROBE_ALLOW_ROUTES` 成员合取＝新径不入闭集＝例外不扩）✓。
- 门闭态接线自洽＝无 key→闸先拦 401；带 key→落透传腿 :1696 吃上游 404＝票「404 字节来源＝upstream」白纸与码对咬 ✓。零新鉴权代码主张成立 ✓。**判绿**。

## 八、在途租约与冲突（leases.jsonl 尾枚现读）

- 尾枚现读＝**OPS-1208-GWKEYAUTH**（ts 2026-12-08T02:22:24Z，path_globs `gateway/collector_proxy.py`＋`tests/**`＋config.template.json＋CHANGELOG＋MANIFEST）＝票 §四 所述尾枚 ts/文件族逐字段吻合 ✓；`leases.jsonl` 全档 7 行、KEYSYM/KEYPULL/METEREXIT 计数＝0/0/0 ✓＝「账本尾无更新租约行＝无在途同文件族冲突」对 leases.jsonl 面**字面真** ✓。
- 租约面换代观察＝见 §四黄 Y3（2026-12-11 起项目面 `seat-permissions.json` 注入制＝现读该面＝engineer 行无在途当票注入＝两面现读均零冲突＝结论不变、勘正建议随修）。
- 票 §五 租约呈报形制＝seat=engineer＋path_globs 目录级两枚＋exact 两枚＋「账本零手写候 lease-issuer.py 实例化」＝沿册 ✓。

## 九、总判与红黄清单

**总判＝放行＋黄随修（红零枚·黄三枚）**。票面契约与用户两勘正＋定裁零冲突；钉值四枚哈希＋链上三笔＋行号锚全量零漂移；G1–G6 全机械可判＋真机轻腿口径清晰；候裁面真空；鉴权接线对咬成立；租约呈报沿册。黄清单：

- **〔Y1〕GATEWAY_VERSION bump 与写集闭集碰撞未处置**（票 §二/§五）＝功能面按仓内纪律必 bump→KEYPULL 版本针锁（tests/selftest_proxy.py :2600-2612）必红→随动改钉第三枚在闭集外；随修两案任一（声明 bump＋写集扩容一枚／声明零 bump＋归因登记）。＝三枚中唯一触闭集完备性者，建议转正前随修落定形。
- **〔Y2〕仓盘无「按此定型开票走全链！」终裁独立登记笔**＝DECISIONS.md/ledger.jsonl 现读零枚 METEREXIT 笔；α1/α2 逐字在设计 §6.1 在册、终裁仅票/回执「主理转述」引用＝登记面完备性补笔归主理（票面引用自洽＝不阻断）。
- **〔Y3〕§四 租约现读真源换代补记**＝兜底行补「＋项目面 .collab/config/seat-permissions.json 现读」（2026-12-11 起注入制换代在册）。

落笔归出票席随修（Y1 票面二案择一；Y3 一行补记），Y2 归主理登记面；均不阻转正流转。转正后租约实例化＋换码窗排期归主理。

## 十、纪律申明

本席写面＝本回执一枚（骨架笔 d267acf＋节1-3笔 cbfe613＋本收线笔）；票稿/设计/现码/tests/租约真账/`data/**` 零改；真机零触（文件现读＋哈希现算＋git 对象只读＋`wc -l`/行数只读；反代端口未触、端点未 GET/POST、无重启）；跑码只读＝仓内惯例 `python`（沿 KEYPULL 起草笔同款口径）；claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部出处＝仓内现读行枚＋链上笔 hash 现算＋C2 先例件只读对照）。判词归签字席；本回执＝票前复核意见，非验收判词。

（完·QA 票前独立复核回执·qa-metersym1）

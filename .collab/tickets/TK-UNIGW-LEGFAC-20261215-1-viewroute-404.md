# TK-UNIGW-LEGFAC-20261215-1 — 缺陷票：`/view/<pid>` 未注册路由被 502 兜底臂吞成 `runtime_handler_failed`（R-2 红复现）＋R-1 空读数判词（非缺陷·状态回注）

- 席位＝架构席（开票·缺陷票·薄票）· 2026-12-15 · Status＝**active**（租约两笔已落册：笔一 hash e5ba12dbde4557fd／笔二 hash cd65f5e593038cef／countersign architect:77831727984097da·公式复算三值恒等＝短票号口径沿 WDGRACE 先例）
- 起票依据＝A 侧来件 `.collab/inbox/EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1.md`（sha 前8 cfc0fd68·R-1/R-2 两项诉求）＋主理现读登记（团队窗内·参考不作判据）＋本票开票轮现读现跑（下列全部面值当轮直证）
- ANCHOR＝HEAD `e41ae3189ced165cdeb5733c019eb9141f1b0726`（现读直证）
- 射程＝R-2 一臂修复（门面 runtime 适配器 502 兜底臂分形制）＋R-1 判词回注（零码）；载荷文件＝`gateway/plugins/comfy_split/comfy_gateway.py` ＋ `tests/**`（C1 共写·parity 随修滚钉）＝单文件族薄票
- 顺位自查＝tickets/drafts/DECISIONS/MANIFEST/outbox 五路 grep `LEGFAC` 落笔前现跑零命中＝顺位成立

## 一、现场读数（开票轮现读现跑·全部具名）

### 臂R-1（history 空读数）＝**非缺陷**·判词白纸

1. **受理与完成对账（账本直证）**＝`data/comfy-split-leg/facade_task_metering.jsonl:15195` 提交行 `ts=1797329843`（＝本地 18:17:23）prompt_id `cec5798ee1564c489a7db59f285d9df8`／key `A侧联调-1215`／fp `2818a2b4`／kind_task passthrough；`:15197` 收口行 `ts=1797329867`（＝18:17:47）`leg=close outcome=done lat_s=23.2 legs=[["full",1101]]`＝**该单已出片**（终态具名＝done，非清理非失败）。
2. **A 侧空读数归因＝轮询落在执行窗内**＝`data/requests-2026-12-15.jsonl:23067-23068`＝A 侧 IP `192.168.31.127` 对该 pid 的 `GET /history/<pid>` 仅两笔＝18:17:25 与 18:17:31，**均落在 18:17:23→18:17:47 执行窗内**；门面 `h_history`（`gateway/plugins/comfy_split/comfy_gateway.py:2375-2380`）现读＝`done = {j.pid: j.history_entry() for j in JOBS.values() if j.state in ("done","error")}`→`done.get(pid, {})`＝**running 态作业对 /history 面返 `{}` 属现码设计语义**（完成唯一权威源＝state 翻转沿 :2056 注释在册）。＝A 当时空 `{}` 与该语义逐字吻合。
3. **窗后回读非空（主理现读＋本席对账）**＝`requests:23088` 起 18:38:53 后同 pid 读回 200；主理现读 entry 本体非空＝`status success / completed=True / outputs={"3":{"audio":[{"filename":"indextts25_00007.flac","type":"output"}]}}`＝终态面值在册。
4. **候因对账**＝主理列「17:02:59 重启窗（history 内存面）」＝**不成立**：看护换代 17:02:58（`logs/ledger-watchdog.log:19250` watchdog started pid=12752＋17:02:58 relaunch issued pid=3952）早于该单受理 **75 分钟**，作业在新进程内正常收口＝重启窗与该 pid 零交集；「A 解析陷阱」（`/history/<pid>` 返 entry 本体非 `{pid:…}` 包裹层）＝**形制差在册**（:2380 单键 GET 直接 `json_response(done.get(pid, {}))`，ComfyUI 原生该腿返 `{pid: entry}` 包裹层——A 若按原生包裹层解析单键读亦吻合其"空"描述），与本因（执行窗 timing）**不互斥、同向并存**，A 复跑断言即可分辨。
5. **判词**＝R-1 无缺陷＝走状态回注销账：回执给 A 三要素＝①该 pid 终态 **已出片**（done·23.2s·产物 `indextts25_00007.flac` output 腿）；②解析口径提示＝门面 `/history/<pid>` 返 **entry 本体**非原生 `{pid:…}` 包裹层；③轮询口径提示＝执行窗内该腿按现码语义返 `{}`＝**轮询须持续到非空**（或对 /queue 面旁证）。＝A 字段七「复跑回读断言」现成可跑。
6. **已知边界登记（零扩面）**＝`JOBS`＝模块级 dict（:318）＝进程换代即失、grep 全文件零持久化/恢复腿＝「清理过早」候因在换代窗形态下**结构性成立但非本单成因**（本单窗后回读非空直证）；如需跨换代 history 持久面＝另票，本票零触。

### 臂R-2（`/view/<pid>` 502）＝**红复现·缺陷成立**·根因定位白纸

1. **路由册现读**＝`comfy_gateway.py:5036`（`_build_app` 路由闭集）只注册 `add_get("/view", h_view)`——**`/view/{pid}` 不在册**（对位 `/history` 族在册两枚 :5033-5034＝`/history`＋`/history/{pid}`）；`h_view`（:2392-2398）＝query 形制透传（`B_URL + "/view?" + query_string`）。冻结源面同样＝`git show 1cdb9af:…/comfy_gateway.py` 现读 :5053-5056 同款（fc033632 时代即无该路由）＝**从来不是门面在册路由**；ComfyUI 原生亦无 `/view/<pid>`（原生 pid→产物＝客户端先 `/history/<pid>` 读 filename 再拼 `/view?query`＝A 侧两步组合已在主理对拍直证 OK：`/view?filename=indextts25_00007.flac&subfolder=&type=output` 经 8080＝200·115933B·与上游 1101 直读 sha256 恒等 `200edc83…`）。
2. **502 成因链（现读码＋现跑探针直证）**＝
   - 内核工作请求 → 门面 handler `handle_request`（:5378）→ `asyncio.run_coroutine_threadsafe(_runtime_fixed_async(req), LOOP)`（:5397）；
   - `_runtime_fixed_async`（:5342-5376）以 mocked-request 喂 `app._handle(mr)`（:5357）；**aiohttp 对未注册路径的本征返回＝`app._handle` 抛 `HTTPNotFound`**＝本席 GPY 解释器（`C:\Work\ComfyUI-cu130\python\python.exe`＝门面 L2 服务腿解释器沿 SUPPLYOBJ 格二白纸）aiohttp **3.13.3** 现跑直证：route-miss → `RAISES: HTTPNotFound`（`isResponse: True`＝HTTPException 系 Response 子类）；
   - 三层中间件（auth/profile/door :5029-5031）零异常捕获臂（现读 :4471-4490 door 腿直 `await handler`），异常穿透 `_runtime_fixed_async`（该函数零 try）上抛；
   - `handle_request` 兜底臂 `except Exception as exc:`（:5399）＝HTTPNotFound 被吞 → **一律折 502 `runtime_handler_failed`**（:5401-5406）＝A 读数 502 具名码逐字对上。
   - 异常具名 print 行（:5400）因 WINCONSOLE 日志停写只在 8080 控制台窗可见＝**取证面受限如实登记**（同案 OBS 族在册）；核销旁证＝`requests:23069/23090/23097/23203` 四笔 `/view/<pid>` 502＋`requests:22797-22798/23202` query 形制 `/view` 200＝同窗两形制分叉＝路由未命中唯一差异面。
3. **缺陷判词**＝双件缺陷合一臂：①**形制混面**＝「路由未命中」（客户端契约外路径＝本征 404 类）与「运行时异常」（本征 502）被 :5399 一臂同折 502＝违反 A 件白纸申报契约（"产物不存在时应回 404 类具名码而非 502"）与 default-deny 不放宽律的可诊断性；②`_runtime_fixed_async` 的「永不 raise」注释语义（:5382）实际靠上层兜底臂兑现＝兜底臂**不分类吞 HTTPException** 即缺陷点（HTTPException 本身是 Response＝可折 fixed 零损失）。

## 二、设计裁定（架构席现读码后裁定·工程席照形施工）

### 裁定一＝`/view/<pid>` **不在门面实现**（裁 b；a＝history outputs→filename 解析转 query 不采）

理由（现读为据）：
- 门面契约申报面现读＝capabilities hint `submit:/prompt / poll:/history / events:/ws`（:3036/:3135）＝**路由闭集内无 `/view/<pid>`**＝实现它＝契约面扩项（须随 capabilities/申报件滚＝触 OBSFACE 契约 v3 形制链），超出缺陷票射程；
- 两步组合＝ComfyUI 原生标准姿势且本窗已字节级直证可用（格一 R-2.1 末段）＝A 侧消费形态（post-and-poll）零增负担；
- YAGNI＝新增「pid→产物解析」腿＝history 内存面耦合进视图腿（JOBS 换代失面结构性放大到产物读路径），引入新失效面而非消除。
- **反证条件（留白候裁）**：若主理后裁「门面契约扩便利腿＝一步取产物」＝另票走契约申报扩项（capabilities 路由列表＋h_view 解析臂＋G 格验收）沿 DECLROLL/OBSFACE 随滚形制，本票零预。

### 裁定二＝502 兜底臂分形制（本票唯一码改臂）

落形（约束给死，细节落形由工程席定）：

1. 在 `handle_request`（:5397-5406）异常链**在 `except Exception` 之前增设 `except web.HTTPException as exc` 臂**（或等价落点＝`_runtime_fixed_async` :5357 `app._handle` 外围捕获后按现 fold 序折回——两处其一，**不改中间件层**＝auth 401 腿零扰动），把 aiohttp 本征 HTTPException（404 route-miss／405 method-not-allowed 等）**折成其自身 status 的 fixed 响应**；
2. 具名错误体＝ComfyUI 同款三段体形制：`{"error":{"message":"route not registered","type":"route_error","code":"route_not_registered"}}`（route-miss 面值；405 等其他 HTTPException 同臂按 `exc.status` 透传＋同族 code 归因＝闭集两值：`route_not_registered`／`http_error_<status>` 落形由工程席定，**具名 code 必在场**）；
3. **502 臂语义零退让**＝非 HTTPException 的运行时异常仍走 :5399-5406 现臂（永不 raise／default-deny 不放宽／具名 print 行保持）＝回归邻面验收钉；
4. 404 臂 print 行与 502 臂同规格（一行具名＝控制台可见面沿 WINCONSOLE 停写现状如实）；
5. 注释对位＝:5382「任何异常＝502 具名 fixed」措辞按新语义改（代码纯度纪律＝注释与行为对位）。
6. 零扩面白纸＝本臂不碰 `h_view` 本体、不碰 `h_history`、不碰 door 族（:4391-4408）、不新增路由。

### 裁定三＝R-1 臂零码（判词回注式销账）

R-1 按 §一 判词走状态回注：回执落贵方 outbox（应 A 件字段七两要素＝对账＋状态回注），随回执附解析/轮询口径提示两行；A 复跑回读断言（history 非空＋view 非 502——后者语义按裁定二修正后＝`/view/<pid>` 应读 404 具名而非 200，见 §三 验收格 G-2）＝双侧账平后置。**R-1 回执投递义务沿席位「投递前对账」条目＝本回执零引用 claim 登记表＝如实申报缺槽行不适用。**

## 三、验收格（G 格·归 QA fresh 窗）

- **G-1（R-1 回读断言·现码即可跑）**＝带 key `GET /history/cec5798ee1564c489a7db59f285d9df8` → 200 且 entry 本体非空＋`status.status_str=success`＋`completed=true`＋`outputs` 含 `indextts25_00007.flac`；全量 `/history` 含该 pid 键；＝A 复跑同款。
- **G-2（R-2 修复后对读三笔）**＝①带 key `GET /view/cec5798e…` → **404**＋`error.code` 具名（闭集内）＋零 `runtime_handler_failed` 字样；②带 key `GET /view?filename=indextts25_00007.flac&subfolder=&type=output` → 200＋字节对等（sha256 对 1101 上游直读恒等＝`200edc83…` 基线沿主理对拍在册）；③不带 key 同两腿 → 401 现制零扰动（auth outermost 律）。
- **G-3（502 臂回归邻面）**＝运行时异常臂不回退＝现跑构造（或 mock `_runtime_fixed_async` 抛非 HTTPException）→ 仍 502 `runtime_handler_failed`＋print 一行；基座口径全绿＝`tests/selftest_comfy_split_parity.py`（GPY·PINNED 随修滚后现值）＋`selftest_proxy.py` 94/94＋`selftest_gate_registry.py`／`selftest_plugin_registry.py`／`selftest_consume_legs.py` 邻册零波及；新行为钉落 tests（`/view/<pid>`→404 具名＋HTTPException 分臂单元钉；落册新文件名归工程席＝tests/** 写域内）。
- **G-4（换代窗/滚码窗约束·如触进程白纸）**＝门面腿居内核进程装载态＝滚码须重启 8080＝**三段序律白纸**（旧看护先停→8080 停→新看护拉起自拉 8080＝沿 12-15 换代窗执行主体对账形制）＋新码生效以日志字符串证据为准（禁以重启动作本身为准）；持锁者先查 `Get-NetTCPConnection 43176` 规程沿 WDGRACE 票在册四条。

## 四、写面硬约束（白纸入票）

1. **MMDINT 转递漂移守卫面**＝冻结源钉 `comfy_gateway.py` blob **`fc0336326fcca356a0023b0c251e69ee3bb94074`／5128 行**（SUPPLYOBJ-MMD-BODY-v1 格一＋DECISIONS 806/814/824/856/873 五笔在册）。**主仓副本现面已非该钉**＝现读 `git ls-files -s` ＝ blob **`9506cf0a8b996a23cfb3dd7f3ff8f18b1f97b848`／5488 行**（M-E 入册后历经 HANDLER S-2／E 段现场咬随修／OBSFACE rev 三次合法随修滚更＝parity 册 `tests/selftest_comfy_split_parity.py:83` PINNED 已随钉＝先例白纸链在册）。
2. **分叉处置口径（本票裁）**＝受控分叉沿先例：主仓副本＝装载态权威面（内核 runtime 腿消费）；插件腿仓 HEAD `bb64df4` 内 `gateway/comfy_gateway.py` 仍 `fc033632`＝**转递源历史参照面·只读冻结沿册（本票零写插件仓）**；本票载荷笔＝主仓副本合法改码＝**parity PINNED :83 随修滚＝载荷后新 blob 现值现算＋随修注**（沿 OBSFIX/CONSUME/HANDLER-S2 随修先例口径＝合法改码非弱化）；插件仓 HEAD 冻结**不需废止声明**——冻结对象＝转递源基线（1d3f407 时代），主仓演化已由 PINNED 随修注逐笔显影＝分叉可审计即合规。若主理后裁「插件仓反向随修对齐」＝另票（写面在插件仓＝非本席/本窗射程）。
3. 写面闭集＝`gateway/plugins/comfy_split/comfy_gateway.py` ＋ `tests/**`（parity 滚钉＋新行为钉）；`gateway/collector_proxy.py`／`gate_registry.py`／`plugin_declaration.*`／config／docs **零触**。

## 五、租约签注面值（countersign＝架构席唯一生产权履行·台账落笔归主理 lease-issuer）

- 签注族体＝`architect:77831727984097da`（sha256("TK-UNIGW-LEGFAC-20261215-1")[:16] 现算）；含顺位后缀现算笔一＝`architect:e5ba12dbde4557fd`（+"-1"）／笔二＝`architect:cd65f5e593038cef`（+"-2"）＝沿 OPS-1214-NEEDLE/GATEACCT 呈报对钉形制。
- 笔一 path_globs＝`gateway/plugins/comfy_split/comfy_gateway.py` ＋ `tests/**`（C1 共写沿全链先例形制）；笔二 path_globs＝`.collab/returns/engineer/`（回执落盘面＝沿 MMDINT/GATEACCT 笔二形制）。
- overlap 豁免理由串（`--allow-overlap`）＝交集对象＝TK-UNIGW-MMDINT-20261214-1／HANDLER-20261215／OBSFACE-20261215 诸租约笔＝**均已闭窗残留非在途写者**（WDGRACE 换代窗 17:02:58 收口登记在册＝e41ae31 收口笔直证）＝OPS-1214-NEEDLE overlap_waiver 先例形制沿册。

## 六、不做清单（YAGNI＋射程外）

- `/view/<pid>` 便利腿不实现（§二裁定一反证条件在册）；JOBS/history 跨换代持久面不建（另票候裁）；`h_view` 上游取数腿零触；door 路由族／auth 族／capabilities 申报面零触；插件仓零写；WINCONSOLE 日志停写根因＝OPS 族另案（本票只登记取证面受限）；R-1 码面零改。

## claim 登记表引用申报

- 本票零引用 claim 登记表（主张出处＝仓内现码现读＋账本现跑＋A 来件在册）＝投递前对账槽行不适用＝如实申报。

（开票完·Status=draft·租约候 lease-issuer 实例化·工程排程候主理）

## 六、施工完工笔（工程席 2026-12-15·append-only·正文不回改）

- 载荷 commit＝`cca53ce`（main·四文件＝comfy_gateway.py +29/-2＋parity PINNED 滚钉＋selftest_facade_route_arm.py 新钉册＋回执）＝写集零越界直证。
- 兜底臂分形制落形（票面留白处落形自决具名）＝code 闭集 404→`route_not_registered`／其余 HTTPException→`http_error_<status>`；type 统一 `route_error`；落点＝handle_request 异常链位＝中间件层零改＝auth 401 腿零扰动。
- parity 随修滚新钉＝comfy_gateway.py blob `9506cf0a`→`8a92c134…`／5514 行（raw 归一双态恒等＋ls-files 复算对钉直证）；插件仓零写。
- tests＝新册 12/12 双谱系双绿（anaconda 3.8.5＋GPY 3.13.3）＋parity 51/51＋proxy 94/94＋gate_registry/plugin_registry/consume_legs 全绿；watchdog 三枚红＝ANCHOR worktree 同机同窗对拍同红＝环境时序非回归（对拍后即清）。
- 进程面＝8080/看护零触＝G-1/G-2 现网对读候 QA 验收窗＋8080 滚码窗（三段序律沿册）；R-1 零码照裁。
- 回执件＝`.collab/returns/engineer/TK-UNIGW-LEGFAC1-施工回执-v1.md`。

## 七、节点4 验收收口笔（主理 2026-12-15·append-only·正文不回改）

- **Status 滚更**＝active → **closed**。
- 判词件＝`.collab/audits/QA-NODE4-TK-UNIGW-LEGFAC.md`（sha 前8 a59d8e19）＝G-2/G-3/G-4 PASS＋G-1 补验改判 PASS＝四格全绿。
- G-1 处置登记＝原判 FAIL（JOBS 换代失面＝§一-6 白纸边界被滚码工序触发＝判据时序互斥非码回归）→主理采 QA 呈裁案②＝新码下重投同款任务（wf_sig 逐字恒等＝同图）轮询到非空按字面重跑＝PASS。
- 随票挂账两枚＝①history 跨换代持久面另票候裁（§一-6 不做清单在册＋QA 案③同向）②后票 G 格拟定须预设滚码窗回读口径（时序互斥登记存续）。
- 滚码窗对账＝19:34:47 看护自查重拉（看护未动＝非换代形态·三段序律不触）；A 侧回执成稿＝outbox REPLY-v1（911a5d5）候转交。

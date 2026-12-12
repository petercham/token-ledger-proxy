# TK-METEREXIT-SYM-20261212-1 节点4 独立验收回执（QA 席 qa-metersymn4·fresh-eyes）

- 席位＝qa-metersymn4（QA 席·审计与验收结论面）｜验收现读＝HEAD `883fb84`（git log 当轮现拉坐实·main 直链）
- 票＝`.collab/tickets/TK-METEREXIT-SYM-20261212-1-metering-exit.md`（当轮现算 sha256[:16]＝`36a2187296aa74d7` 对钉 ✓·含随修注①＝写集三枚 exact＋bump rev17u→rev17v）
- 设计＝`.collab/designs/TK-METEREXIT-SYM-20261212-design.md`（当轮现算 sha256[:16]＝`bc60b4ac6393cf55` 对钉 ✓）
- 租约尾枚现读＝leases.jsonl 尾行 `ticket_id=TK-METEREXIT-SYM-20261212-1／seat=engineer／hash 9057d64392d8b4cf…` 对号 ✓
- 施工链现读＝`0e14363`（回执骨架·numstat 仅 .collab 回执一枚 +27）→`8ef52cb`（代码面 +223/−1＋selftest_proxy 8/6）→`0e4830b`（守卫册 598/0）→`883fb84`（回执收线 53/5）＝回执所报链逐笔对号 ✓
- fresh-eyes 申明＝本席未参与该票施工、未参与票前复核；全部判项现跑现读直证，不轻信回执。

## 总判

**放行（七判项全绿·红零枚·黄零枚·登记级观察三枚照登·见文末观察清单）。**

## 判项1 代码面直证（现读 diff 0e14363..883fb84＋HEAD 现面）＝绿

- **接线位＝既有 key 闸 GET 支之后**：现读 HEAD do_GET——默认拒闸 `if (gpath not in _AUTH_ALLOW and not (…_PROBE_ALLOW_ROUTES…) and not _auth_ok(...))` 拦语＋401 `_AUTH_401_BODY`＋rejects 审计行在前；`gpath == "/ledger-metering"` 局部径在其后（且居 `/ledger-recent`/`/ledger-rejects` 两径之后＝同 placement 纪律滚用）；新径不在 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`（diff 内两闭集零改行＝唯一提及为注释行）。缺 key 请求打 `/ledger-metering` 必先撞 401 非 404/放行＝守卫 G3 运行态直证（401 字节对等＋rejects 审计行 auth_reject/method GET/route=/ledger-metering/error 401 四字段断言）＋源码序静态钉（闸拦语 index < 新径 index）双证。
- **config 门缺省关＝404 与 401 分立**：`_meter_exit_settings` 每拍热读（沿 `_probe_ip_ok` 先例）＝`meter_exit_enabled` 缺省 false/缺席→局部面不应答→落透传腿吃上游 404（route absent）；门闭带 key＝非 401（G1 夹具 fake upstream 404 直证）；门闭无 key＝闸先拦 401（G1 边界格直证）；fail-closed＝config 不可读→门关＋缺省体量（代码直读）。热读只在该 gpath 调用（其余路径零成本）＝diff 直读 ✓。
- **游标六格语义在册**（代码直读＋G4 六格断言全中）：①缺省 file＝最早在册册/since 缺省 0＝全量＋`cursor_next`＝末行行末；②中段续拉两拍拼接独立复算守恒无重；③非数值/负 since→400 `shape_error: since must be an integer byte offset`（具名面值票 §一-4 对钉）；④since＞size 或 file 册不存在→`reset:true` 从该 stream 最早在册册 0 重放不 4xx（含该 stream 无册＝200＋reset:true 格）；⑤非行首入参对齐下一行首（逐字节回探＋分块前探行可大于块）；⑥`meter_exit_max_rows` 2000＋`meter_exit_max_bytes` 1048576 双封顶＋首行豁免（`if rows and byte_used+…` 短路钉）＋触顶 `cursor_next` 截断续拉循环行数守恒＋首行豁免后游标推进防死锁格。
- **九键 envelope 闭集**＝`{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`＝G2/G6 键集逐枚断言＋rows 逐元素册行 json 等值＋零增删改名静态钉＋畸形行跳过不 500＋撕裂尾半行不可见。
- **身份两键与 /gateway/status 同拍同值**＝`_gateway_identity` 派生段自 `_gateway_status_payload` 原表达式逐字抽出（machine_id 永不空＋vport rpartition/ValueError→null）；G6 三方等值钉（出口 machine_id＝status machine_id、出口 listen_port＝status ports[0].vport、`_gateway_identity` 直读等值）；`_gateway_status_payload` 本体零改（diff hunk 仅在其前插入新函数）。
- **零新凭证/零新鉴权代码**＝diff 全量 grep：新增行零 `os.environ` 引用、零新凭证装载调用；`gateway/keyauth.py` blob 现钉 `148bc0d364e32de748b620af7fcd40d0afb04aeb` 与票面开工现读面值分毫未动（git ls-tree 883fb84 直读）；两白名单闭集字节零改（G3 静态钉＋diff 直读双证）。

## 判项2 守卫册亲跑＋邻面回归＝绿

- `python tests/selftest_meter_exit.py`（仓内惯例解释器 `python` 现用＝沿票前回执跑码口径）：
  - 第一轮＝**G1–G6 全绿·GREEN 行进位**（GREEN 行在 `sys.exit(main())` 返回 0 路径上＝等价 exit 0）；
  - 第二轮＝**GREEN 再现·全 6 族 [PASS]**；
  - 追加三轮（exit 码直捕轮）＝**6 族 [PASS] 全中·零 FAIL/RED 断言行**，唯 stdout 多一行 `[safe-delete][SAFE_DELETE_BULK_CONFIRM_REQUIRED]`＝本 QA 会话沙箱安全删除层对守卫册夹具自清（`.scratch/TK-METEREXIT-SYM-20261212-1/guard` 批量删除超阈）的环境层拦截痕迹＝**非断言失败**（断言面五轮 30/30 全 PASS 无一红）；拦截后本席未绕闸重试删除（纪律）。＝五轮两轮全净 GREEN＋三轮断言全绿仅夹具自清被环境闸拦＝两轮一致判据成立。
- 邻面亲跑（exit 码直捕）：`selftest_proxy.py`＝**93/93 PASS·exit 0**（含改钉两枚 rev17v 针绿）；`selftest_daily_report.py`＝**15/15·exit 0**；`selftest_monitor.py`＝**81/81·exit 0**；`selftest_registry.py`＝**6/6·exit 0**。
- 守卫册编码面＝noBOM＋全 CRLF 现算 ✓（bytes 29029/598 行对钉回执 598 行）。

## 判项3 既有红面独立坐实（GS-2/4/5）＝绿（既有红坐实＝与 bump/新支无关）

- HEAD `883fb84` 现跑 `tests/selftest_gateway_status.py`＝**15/18·FAILED 三枚＝GS-2 row keys（`engine_live` 键面）／GS-4 gate off+engine slots 4→available 3／GS-5 declared row keys stay the closed set**＝与回执所报三红逐枚同名对号 ✓。
- 对照法＝`git worktree add .scratch/wt-meterexit-base 0e14363`（施工骨架＝代码面未动态）现跑同册＝**15/18·同三枚红（GS-2/GS-4/GS-5）逐项读数一致**＝无刀态同样红＝**既有红坐实＝与 bump/新支零关**（根因＝`engine_live` 键为 rev17l 既有行为、守卫册行集闭集未随动＝归口既有态）。对照 worktree 用毕已 `git worktree remove` 回收。
- 附注：GS 册在 HEAD 与 base 两态 exit 码同为非零（红在＝exit 1）＝读数一致含 exit 面。

## 判项4 版本针三面对钉＝绿

- `gateway/collector_proxy.py:104`＝`GATEWAY_VERSION = "rev17v"` ✓（现读）。
- `tests/selftest_proxy.py` KEYPULL 族 `_kneed`＝`"rev17v": _asrc.count('"rev17v"')`＋断言行 `_kneed["rev17s"]==0 and _kneed["rev17v"]==1` ✓（改钉段沿白纸先例注释随动）。
- 同册 keydist ③-8 `_vneed`＝`rev17t:0/rev17v:1/fam:1` ✓（93/93 内两枚绿直证）。
- 全仓 grep `rev17u` 残留枚举＝代码面（gateway/＋tests/）除 selftest_proxy.py :2600-2602 历史注释（白纸先例注释随动沿册）外**零残留**；其余命中全在 `.collab/` 历史账本文档＝历史面零动 ✓。

## 判项5 写面闭集＝绿

- `git diff --name-only 0e14363..883fb84`＝恰四枚＝`gateway/collector_proxy.py`＋`tests/selftest_proxy.py`＋`tests/selftest_meter_exit.py`＋`.collab/returns/engineer/TK-METEREXIT-SYM1-exec-receipt.md`（回执笔）＝三枚 exact＋回执 ✓ 零超集。
- 逐笔 numstat＝8ef52cb（collector +223/−1＋proxy 8/6·两枚）／0e4830b（守卫册 598/0·一枚）／0e14363、883fb84（仅回执·.collab 面）＝逐笔亦不越集。
- collector 内 hunk 枚数＝4＝（:101 版本行／:633 前插 `_gateway_identity`／:999 区插计量出口族段／:1894 do_GET 局部径）＝`Recorder` 类本体（:130-149）／两 Recorder 挂载／行字段构造段／`_ledger_recent`/`_ledger_rejects` 两既有读面／Gate／do_POST 转发段＝全部不在任何 hunk 范围＝零触（diff 枚举直证）；`data/**` 不在 diff＝零触 ✓；守卫册 G5 五拍前后三册 `(mtime_ns,size,全字节)` 恒等＋读段 `open(...,"rb")` 只读面钉＋零写调用反钉＝运行态直证。
- `keyauth.py` 不在 diff＋blob `148bc0d3…` 对钉 ✓。

## 判项6 零明文纪律＝绿

- 新支 diff 新增行零真实 key/token/凭证字面（明文扫描＝diff 全量正则枚举 `sk-…`/`Bearer …`/apikey 赋值＝零命中）；新册夹具 key＝`"sk-mg-<redacted-c1>"` 假 key 占位（fp 册假键沿 selftest_proxy 口径）＋`auth-keys.json` 字样仅夹具路径名＝零真实凭证入册 ✓。

## 判项7 真机零触属实＝绿

- 本席全程未重启任何服务、未对 18181 等真实门面发过任何请求、未触真实 `data/**` 册；守卫册/邻册均为 in-process 临时端口夹具（127.0.0.1:0）＝真机实例零触。真机轻腿两枚（§三真机随窗）＝候主理排窗，不属本判项。

## 登记级观察三枚（不阻放行·点名勿并）

1. **守卫册夹具自清与沙箱安全删除层的交互**＝本 QA 会话五轮中三轮收尾 `shutil.rmtree(SCRATCH)` 被环境层 `SAFE_DELETE_BULK_CONFIRM_REQUIRED` 拦（夹具残留 27 文件在位）；被拦后本席遵规未绕闸重试删除；断言面不受影响（六族五轮全 PASS）。工程席当轮 GREEN＋自清零残留＝环境差异如实照登。真源＝本会话 `.scratch/mqn4/guard-run*.log`。
2. **「派生单源」字面精度**＝`_gateway_identity` 为自 `_gateway_status_payload` 逐字抽出之同形两腿（status 面本体零改＝行为字节等值）＝两同形表达式并存而非调用共享；票面判据＝「同表达式读值＋同拍等值＋零新 env」＝守卫 G6 三方等值钉已闭＝登记级措辞观察，不构成违例。
3. **GS-2/4/5 既有红归口提示（登记级）**＝既有态三红＝`engine_live`（rev17l 行为）与 selftest_gateway_status 行集闭集未随动＝非本票射程；是否立维护随动票归主理裁。

## 纪律申明

- 只读＋跑测试＝零改码：本席 git status 于验收全程干净（除本回执新笔）；未触代码面／未触 data/**／未触账本手写。
- 本回执＝本席唯一新增交付件；commit 前 sha256[:16] 由主理回报现算。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全数出处＝仓内现读行锚＋链上笔 hash 现算＋五轮日志实跑直证）。
- 判词归签字席；本回执＝验收结论面落件＝总判放行随回执呈主理。

（QA 节点4 验收回执·qa-metersymn4·收线）

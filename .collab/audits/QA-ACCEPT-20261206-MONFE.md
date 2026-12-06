# QA-ACCEPT-20261206-MONFE · OPS-1206-MONFE 完工独立验收（节点3→4·QA充分性签）

- 日期：2026-12-06 · 席位：QA（第二层独立验收·新眼复审）· 载体：租约段＋B5
- 对象：票 `OPS-1206-MONFE`（现读 sha256 `459a570ef2d196df05987a0f25661dcda9e5f7fbe48feed8ca8fe83a3b8479e3`，与票面/QA 前件登记一致）· commit `51b68c244ba134105c6fb6fe11089a2003a7d57c`（现读 HEAD）
- 上游回执：`.collab/returns/ENGINE-RETURN-OPS-1206-MONFE.md`（本席现读实算 sha256 `254d6d1881acbe02e90c1569cb2ab8264246e9af3cd984487b8ddb5c93434eac`＝回流件申报前缀 `254d6d18…` 相符）
- 写面自证：本席仅新落本件（`.collab/audits/` 本席写域闭集）；代码域/tests/票面/回流面零触碰；验收全程 git 只读（diff/show/status/rev-parse）＋测试运行（临时端口，不触在岗 8080/8787）。

## 验收结论（一句）

**通过·签**。六套测试本席亲跑全绿且读数与回流申报逐一对账一致；Y-1/Y-2 两黄项经断言实现原文核读均闭结；③-4/③-6/③-7 复核读数全合；工程席如实申报的修桩经机制判读不影响断言判别力（且为保真必需）。零红项。

## 一、六套亲跑读数 vs 回流申报（本席实跑，命令＝回流同款）

| 命令 | 本席读数 | 申报值 | 对账 | 退出码 |
|---|---|---|---|---|
| `python tests/selftest_monitor.py` | **67/67 PASS** | 67/67 | ✓ | 0 |
| `python tests/selftest_proxy.py` | **46/46 PASS** | 46/46 | ✓ | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 18/18 | ✓ | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 6/6 | ✓ | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 15/15 | ✓ | 0 |
| `python tests/selftest_watchdog.py` | **RESULT: 35 passed, 0 failed** | 35 passed, 0 failed | ✓ | 0 |

- ③-2 附加锁：总数 67 ≥ 64 ✓；S-7 七名逐名 PASS 行在本席输出在场（含 `ext.json optional key gate_at only`＝③-5 判点 ✓），逐名 detail 读数与回流所贴一致（如 `handler=1 hiddenDelta=0 hiddenArm=10000 visArm=1000 visDelta=3`、`ext=8 met=3 slots=3 caps=1`、`A=6 B-A=['gate','gate_at']`、`c=['4…','4…','7…','0…']`）。
- 运行位点自证：`git status --porcelain` 对三施工文件无未提交改动（仅 `.collab/` 治理件未跟踪），`git rev-parse --short HEAD`＝`51b68c2`＝被测即验收对象。

## 二、关键 diff 核读（git show 51b68c2）

- `monitor/monitor.js`（＋124 行区）：S-1 隐藏拍置于 `tick()` 开头零 fetch 直挂 `armLoop(TICK_HIDDEN_MS)`；`armLoop` 单挂点＋`visibilitychange` 仅在挂的是 10s 空拍时缩回 1s（A-2 单循环）；旧 `TICK_MS` 常量名与 `setTimeout(tick, TICK_MS)` 已消失（尾行改 `TICK_EXT_MS`）；S-2 `engineDue` 时戳门控＋`metCache/slotsCache` 跨拍只读；S-3 状态行 `硬件 Xs`/`闸 Ys`（`gate_at` 缺席不显示）＋钳零；S-4 `fetchCapabilities()` 一次性（AbortController 2.5s，失败省略不重试）；S-5 `renderGateCurve`：delta<0 清零重建、gate 缺席冻结（`gatePrev` 保留）、`pruneStaleGateCard` 豁免 `card-gate-curve`。
- `monitor/monitor_ext.py`：全票 diff＝4 插 1 删＝S-6 逐行拷贝（`out["gpus"] = [dict(g) for g in self._gpus]`）＋两行注释＋S-3 `out["gate_at"] = g.get("_at")` 一行（居 gate 新鲜分支 :565-568 内，与 gate 段同生死）——与 A-7「两行＋两行注释」口径相符 ✓。
- `tests/selftest_monitor.py`（＋398 行区）：`_CADENCE_SMOKE` 三模式桩在场；既有 `_NODE_SMOKE`/`_GATE_SMOKE` 补 `visibilityState:"visible"` 缺省＋虚拟时钟；P-8 行为锁居 :1202-1219。

## 三、黄项判定（读断言实现原文，不信回执自述）

### Y-1 判定：**闭结（路径证实）**

断言实现原文（selftest_monitor.py :1169-1200）逐步核读：① `_GATE_STATE=None`＋`_sample()` 取基线键集 A（:1173-1177）→ ② `m.push_gate({...})` **真实推送入口**（经 monitor_ext.py :82-87 写 `_GATE_STATE["_at"]=time.time()`）→ ③ `_sample()` 后 **HTTP `get("/ext.json")`** 取键集 B（:1181-1184）→ 断言 `B−A=={gate,gate_at}` 精确集＋gate 五键闭集＋`gate_at` 为 float 且 `abs(gate_at−time.time())<30` 新鲜（:1186-1191）→ ④ 辅 rec：清 `_GATE_STATE` 再 `_sample()`→HTTP 键集回 A 且不含 gate/gate_at（:1192-1200）。全链不经任何 fixture 直喂 `SAMPLER.data`；`_gpu_at=time.time()` 仅跳真 nvidia-smi、不造 gate。本席实跑 detail `A=6 B-A=['gate','gate_at'] gate=['beat_total','inflight','limit','queued','waited_total']`＋辅 rec `extra=[]` 在场。判别力另证：P-8 断言（:1213-1219）三锁（列表不同一/行 dict 不同一/s1 内容不回写漂移）在旧代码 `out["gpus"]=self._gpus` 下 `s1["gpus"] is s2["gpus"]` 必 False→判红——回流申报的变异实测方向与本席机制判读一致。

### Y-2 判定：**闭结（两实现判果不同证实）**

桩序列原文（:948-962）：beat_total 3→7（+4，CURVE1）→`__gate=undefined` 缺席一拍（CURVE2）→**跳升 10**（CURVE3）→回落 2（CURVE4）。断言原文（:1056-1064）锁 `_beats(CURVE3)=="7"`：冻结实现（`gatePrev` 保留）缺席拍后跳升 db=10−7=3→累计 4+3=7；「缺席清基线」变体（`gatePrev=null`）则跳升拍只建基线不差分→累计停在 4≠7→**该断言判红**。两实现判果 7 vs 4 不同成立。本席实跑 detail `c=['4…','4…','7…','0…']`：CURVE1=4、CURVE2=4（冻结）、CURVE3=7（跳升只 +3）、CURVE4=0（负差重建不报负）。文案锁同断言内：四读数全含「自本页打开」全不含「本日」＋js 源级「本日」不在场（:1060-1062）；S-3 两文案判点 `g0` 三模式读数（观测过期/观测过期/未开启）与实现 :263-273 分支对位。

## 四、③ 复核读数（本席亲跑）

- **③-4**：`git diff 824a1db 51b68c2 -- gateway/ monitor/ext.js monitor/monitor.html monitor/monitor.css | wc -l` ＝ **0** ✓（后端与退役面零触碰）。
- **③-6**：三件逐件 bytes 现读：`monitor/monitor.js noBOM CRLF=947 loneLF=0 OK`／`monitor_ext.py noBOM CRLF=622 loneLF=0 OK`／`selftest_monitor.py noBOM CRLF=1232 loneLF=0 OK`——无 BOM、全 CRLF、零混行尾 ✓。
- **③-7**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1** ✓（未 bump）。
- **③-1 登记面**：`git diff --name-only 824a1db 51b68c2`＝6 文件＝闭集五文件＋`.collab/returns/HOST-NOTE-20261206-SERIALGATE-SELFCOUNT.md`（主理登记笔，431f049 引入、先于工程师施工；`git show 51b68c2 --stat` 本笔 commit 仅触闭集五文件）。回流开头已如实登记该出入＝非施工面越界，登记在案，不构成红项。

## 五、修桩判定（工程席如实申报项）

申报：harness 桩 `insertAdjacentHTML` 只把外层卡 id 登记进 `children`（对齐真实 DOM——原桩把 `-v/-s` 子节点也塞进 children，致 gate 区 prune 误伤曲线卡值节点）。机制判读（monitor.js :198-202 `pruneSection` 只遍历 `host.children`＋:535-540 豁免集）：真实 DOM 里 `children` 只含外层卡，`-v/-s/-sp` 系孙节点永不可被 prune 触及；原桩过度登记反而对**正确实现**制造假红（豁免 `card-gate-curve` 时值节点仍被误删）。修桩后判别力不降：若实现漏掉 `new Set(["card-gate-curve"])` 自身豁免，外层卡（在 children、mxSection=gate、不在 seen）即被 prune——该测仍判红路径在位；`_GATE_SMOKE` 既有「旧 card-gate 残留被清」断言的外层卡登记与可移除语义保持。**判定：修桩不影响断言判别力，且为桩面对真实 DOM 的保真必需；如实申报处置当。**

## 六、观察项（非红项，入观察不拦签）

1. 健康账素材三则（分频波形变稀／桩虚拟时钟语义／修桩 children 口径）已由回流如实登记，与本席判读一致，转主理收口。
2. `.scratch/OPS-1206-MONFE/` 留档件按票④「完工前清零」应由主理收口指令后清理（回流§七已申报待令）；本席写域外不动。
3. 回流件与票体、QA 前件目前均居未跟踪态（`.collab/` 治理面未 commit）＝落位归主理程序，非工程面缺口。

## 哈希链

- 票 `459a570ef2d196df05987a0f25661dcda9e5f7fbe48feed8ca8fe83a3b8479e3`
- ← 回流 `254d6d1881acbe02e90c1569cb2ab8264246e9af3cd984487b8ddb5c93434eac`（本席现读实算）
- ← 本件 sha256：见落盘实算（随投递消息报值）

签字声明：**QA充分性签：OPS-1206-MONFE（commit 51b68c2）**——节点3→4 迁移闸本席面通过，零红项。

# ENGINE-RETURN-OPS-1206-MONFE · 完工回流件（回流四型之「完成」）

- 席位：工程师（software-team-engineer）· 日期 2026-12-06
- 票：`OPS-1206-MONFE`（票 sha256 前缀 `459a570e…` 现读与 QA 评审件登记一致；票体零触碰）
- 租约 hash：`0a990047cfb2aa584fc62200ed580b64a636f6bd7b0e25c22d7a97933104e257`（path_globs 内写盘，越界零发生）
- commit：`51b68c244ba134105c6fb6fe11089a2003a7d57c`（信息含票号；未 push＝推送归主理）
- 开端 HEAD（本席施工起笔实测）：`431f049`；票 ANCHOR＝`824a1db`，`git diff --name-only 824a1db HEAD` 仅多一笔 `.collab/returns/HOST-NOTE-20261206-SERIALGATE-SELFCOUNT.md`＝主理登记笔（431f049 引入，先于本席施工），非本票施工面，如实登记。

## 一、改动摘要

| 规格 | 落点 | 实现要点 |
|---|---|---|
| S-1 可见性降频 | monitor.js | `TICK_HIDDEN_MS=10000`；`tick()` 开头 `document.visibilityState==="hidden"` → 不发任何 fetch、不动渲染、`armLoop(TICK_HIDDEN_MS)`；`document.addEventListener("visibilitychange",…)` 回可见且当前挂的是 10s 空拍 → `armLoop(TICK_EXT_MS)` 即时缩回全速（H-1 落定＝10s 空拍样）。单循环单挂点 `armLoop`（先 clearTimeout 再 setTimeout；A-2 时戳门控单循环）。旧行 `setTimeout(tick, TICK_MS)` 全部消失，旧 `TICK_MS` 常量名不保留 |
| S-2 分频取数 | monitor.js | `TICK_EXT_MS=1000`＋`TICK_ENGINE_MS=2500`；每拍 /ext.json 必拉；/metrics 与 /slots 仅 `!lastEngineAt || now-lastEngineAt>=TICK_ENGINE_MS` 时拉并更新 `lastEngineAt`，否则复用上一拍 `metCache`/`slotsCache` 渲染（跨拍只读）；401/403 key 框逻辑与两源独立容错语义零变，只是低频触发 |
| S-3 新鲜度秒差 | monitor_ext.py＋monitor.js | monitor_ext.py gate 新鲜分支内追加一行 `out["gate_at"] = g.get("_at")`（顶层可选键，随 gate 段同生死）；状态行绿态追加 ` · 硬件 Xs`（Date.now/1000−ext.ts 取整·钳零）与 ` · 闸 Ys`（gate 段缺席时不显示）；异常态文案零改。闸两文案（H-2 落定＝本期做）：`lim="—"` 拆两样——gate 缺席且一次性 capabilities 快照报 `capacity.admission_gate.enabled === false` → 「最大并发 未开启」；否则（含快照拿不到）→ 「最大并发 观测过期」（如实：不知晓不伪装） |
| S-4 反代版本 | monitor.js | 页面打开一次性 `fetchCapabilities()`（`/v1/capabilities`，AbortController 2.5s）；成功 → 绿态追加 ` · 反代 <version>`；失败/超时整段省略、不重试不上红；同一快照供 S-3 闸文案；不周期刷新（A-5） |
| S-5 闸差分曲线 | monitor.js | `renderGateCurve`：相邻两拍 gate 段 `waited_total`/`beat_total` 差分成 `card-gate-curve`（`ensure()` 插 `#metrics`，`data-mx-section="gate"`，走 `pruneStaleGateCard` 的 gate 区清理路径、豁免自身 id）；delta<0 → 缓冲清零重建不报负数；gate 缺席拍 → 冻结不差分（基线保留）；大数字＝本页会话累计被等待次数（beat delta 和），小字＝`自本页打开 · 累计等待 Xs`，波形＝每分钟 beat 差分和（HISTORY 长环形缓冲）；文案无「本日」（全 js 源亦无该字串） |
| S-6 竞态一行修 | monitor_ext.py | `out["gpus"] = [dict(g) for g in self._gpus]`（发布逐行拷贝）；后拍 `setdefault` 只写私有 `_gpus`。monitor_ext.py 全票 diff＝两行＋两行注释（A-7 口径；git show 可核） |
| S-7 冒烟断言 | tests/selftest_monitor.py | 见下节逐名 |
| S-8 登记 | CHANGELOG.md＋MANIFEST.md | CHANGELOG 倒序置顶 `## monitor-cadence (2026-12-06) · OPS-1206-MONFE` 节（不占 rev 号）；MANIFEST 第二节新增 2.33 同拍登记节 |

## 二、S-7 七项断言实现要点与原始 PASS 行

桩面：新增 `_CADENCE_SMOKE` harness 三模式（full／caps404／capsdisabled）；两既有桩（`_NODE_SMOKE`/`_GATE_SMOKE`）补 `visibilityState:"visible"` 缺省＋虚拟时钟（主循环挂拍推进 vnow；`_GATE_SMOKE` 显式驱动每拍虚拟推进 2.6s，保持既有「每拍拉引擎源」覆盖面语义；`_NODE_SMOKE` budget 6→12＝分频后跑到 /metrics 第二次 200 分支所需拍数，节拍结构不变）。harness 桩 `insertAdjacentHTML` 只把外层卡 id 登记进 `children`（对齐真实 DOM 层级——首跑时桩把 `-v/-s` 子节点也塞进 children 导致 gate 区 prune 误伤曲线卡值节点，已修桩面，monitor.js 零牵连）。

```
PASS  cadence constants and visibility gate present, old single-cadence gone
PASS  cadence-visibilitychange gated  handler=1 hiddenDelta=0 hiddenArm=10000 visArm=1000 visDelta=3
PASS  cadence-engine sources downshifted  ext=8 met=3 slots=3 caps=1
PASS  freshness: status line carries source ages  line='正常 · 显卡 0 张 · 每秒刷新 · 硬件 0s · 闸 3s · 反代 rev-test'
PASS  gateway version from one-shot capabilities  caps=1 full='正常 · 显卡 0 张 · 每秒刷新 · 硬件 0s · 闸 3s · 反代 rev-test' 404='正常 · 显卡 0 张 · 每秒刷新 · 硬件 0s · 闸 3s'
PASS  gate diff curve (session scope)  c=['4<small>次</small>|自本页打开 · 累计等待 1.0s', '4<small>次</small>|…1.0s', '7<small>次</small>|…2.0s', '0<small>次</small>|…0.0s'] g0='最大并发 观测过期 · …'/'最大并发 观测过期 · …'/'最大并发 未开启 · …'
PASS  cadence smoke harness ran all three modes (full/caps404/capsdisabled)
PASS  ext.json optional key gate_at only  A=6 B-A=['gate', 'gate_at'] gate=['beat_total','inflight','limit','queued','waited_total']
PASS  ext.json without a fresh push carries neither gate nor gate_at  extra=[]
PASS  P-8 published snapshot rows isolated  same-list=False row-content-drift=False
```

- 名 1 `cadence-visibilitychange gated`：hidden 拍 fetch 计数零增量（hiddenDelta=0）＋挂拍间隔＝10000；回可见经捕获的 visibilitychange handler 即时缩回 1000；恢复拍 fetch 恢复（visDelta=3）。
- 名 2 `cadence-engine sources downshifted`：静态锁（三常量在场＋`document.visibilityState`＋`"visibilitychange"` 在场＋`setTimeout(tick, TICK_MS)` 不在场——见上「constants … gone」行）＋行为锁：连续 8 拍（每拍虚拟 1s）→ ext=8、met=3、slots=3，met×2≤ext 成立、slots==met。
- 名 3 `freshness…`：状态行含「硬件 0s」「s ·」「闸 3s」（fixture gate_at＝vnow−3）。
- 名 4 `gateway version…`：full 态含「反代 rev-test」且 caps 调用数＝1（多拍不重复拉）；caps404 态不含「反代」。
- 名 5 `gate diff curve (session scope)`：beat_total 3→7（+4）→缺席一拍（冻结仍 4）→**跳升 10**（冻结实现只 +3＝7）→回落 2（重建归 0 不报负）；三读数文本全含「自本页打开」全不含「本日」；附带 S-3 两文案判点（full/caps404 态「观测过期」、capsdisabled 态「未开启」）。
- 名 6 `ext.json optional key gate_at only`：见 Y-1 回应。
- 名 7 `P-8 published snapshot rows isolated`：`SAMPLER._gpus` 置已知行、`_gpu_at=time.time()` 强制非 GPU 拍（不触真 nvidia-smi）、`_sample()` → s1，再两拍 → s2；断言列表不同一＋行 dict 不同一＋s1 内容与首次发布逐字段相等（不回写）；辅证 `_gpu_at=time.time()` 令 GPU_INTERVAL 跳过全部 nvidia-smi 调用。

S-7 外另落三项辅助 rec（静态锁一项／三模式 harness 在场一项／gate 缺席不含 gate_at 一项）＝总数 57→**67**（≥64 达标；S-7 七名逐名 PASS 如上）。

## 三、六套测试原始读数（完工当轮实跑，退出码全 0）

| 命令 | 读数 | 退出码 |
|---|---|---|
| `python tests/selftest_monitor.py` | **67/67 PASS** | 0 |
| `python tests/selftest_proxy.py` | **46/46 PASS** | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 0 |
| `python tests/selftest_watchdog.py` | **RESULT: 35 passed, 0 failed** | 0 |

## 四、③ 七条验收读数（回执自测）

1. **③-1 闭集核验**：`git diff --name-only 431f049 | grep -vE '^(monitor/monitor\.js|monitor/monitor_ext\.py|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md)$' | wc -l` ＝ **0**（本席按施工起笔 HEAD `431f049` 跑；票面 ANCHOR `824a1db` 形态同命令读数＝1，唯一出入＝主理登记笔 `HOST-NOTE-20261206-SERIALGATE-SELFCOUNT.md`，先于本席施工，见开头如实登记段）。
2. **③-2 主套全绿**：67/67 PASS，退出码 0，S-7 七名逐名 PASS。
3. **③-3 五套回归**：46/46、18/18、6/6、15/15、35 passed 0 failed，退出码全 0。
4. **③-4 后端与退役面零触碰**：`git diff 431f049 -- gateway/ monitor/ext.js monitor/monitor.html monitor/monitor.css | wc -l` ＝ **0**。
5. **③-5**：`ext.json optional key gate_at only` PASS 行在场（上节原始输出）。
6. **③-6 编码守卫**：三文件逐件 `noBOM+CRLF OK, loneLF=0`（monitor.js／monitor_ext.py／selftest_monitor.py 全 CRLF 无混行尾）。
7. **③-7**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**。

## 五、QA 黄项点名回应

- **Y-1**（第 6 断言须经真实路径）：该断言不以 fixture 直喂 `SAMPLER.data` 造 gate_at——实现＝先清 `m._GATE_STATE=None` → `SAMPLER._sample()` 取基线键集 A → `m.push_gate({...})`（经 `push_gate` 写 `_GATE_STATE["_at"]`）→ `_sample()` → **HTTP `get("/ext.json")`** 取键集 B，断言 B−A＝{gate, gate_at}＋gate 五键闭集＋`gate_at` 为 float 新鲜时刻；随后清 `_GATE_STATE` 再 `_sample()` → `/ext.json` 键集回到 A 且不含 gate/gate_at（辅 rec）。原始读数 `A=6 B-A=['gate','gate_at']`。判别力辅证（变异实测）：把 S-6 行还原成 `out["gpus"] = self._gpus` 重跑 → `FAIL P-8`（66/67）后还原复绿——断言真实判红非摆设。
- **Y-2**（缺席拍后须跳升使两实现判果不同）：桩序列已含跳升拍——3→7→(缺席一拍)→**10**→回落 2。冻结实现读数 4/4/**7**/0；「缺席清基线」变异实现（`else { gatePrev = null; }`）变异实测读数 4/4/**4**/0 → 该断言判红（变异轮原始 FAIL 行在册），还原复绿。回执贴 CURVE3 读数＝`7<small>次</small>`。

## 六、写入清单（字节数＋sha256 前 16 位，前＝431f049 blob，后＝HEAD blob）

| 文件 | 前 | 后 |
|---|---|---|
| monitor/monitor.js | 46,013 `6abfb7c1c210202c` | 52,073 `c8142adc9812ba53` |
| monitor/monitor_ext.py | 26,004 `556ed59e89d7b180` | 26,324 `a852e2328126a5c7` |
| tests/selftest_monitor.py | 44,961 `c639d61f9d7c0bbe` | 64,858 `30124facc3940a02` |
| CHANGELOG.md | 60,366 `26ba3c18fbaf0128` | 61,376 `bf2489aa9fb515bd` |
| MANIFEST.md | 113,786 `6e1891f17888c1e6` | 116,184 `b9acb39e8e90ff40` |

租约外零写入；票体四字段零触碰；deny 面（gateway/、ext.js、monitor.html/css/svg、config*、四套他测等）diff＝0（③-4 实测）。

## 七、`.scratch/` 自查与落位

临时工作物全部居 `.scratch/OPS-1206-MONFE/`（六套 final-*.txt 读数留档＋reg.py 登记脚本）；变异实验用过的 `monitor.dbg.js` 已删。留档件待主理收口指令后清理（完工回执引用其中原始读数，故暂留）。

## 八、健康账素材（回流登记）

1. 分频后本地波形缓冲变稀（A-3 预期内）：速度窗语义从 3 分钟变 ~7.5 分钟，入观察。
2. `_NODE_SMOKE` budget 6→12＝分频后既有「/metrics 200 分支两拍」覆盖所需节拍变多；桩虚拟时钟只在主循环挂拍推进，fetch 超时桩不推进——未来加后台取数需同步桩面。
3. harness 桩 children 只登记外层卡 id＝修桩面对齐真实 DOM；既有 `_GATE_SMOKE` 桩未动该语义（其既有断言不依赖子节点被 prune），保持原样。

—— 工程师席 · 完工回流「完成」 · commit `51b68c244ba134105c6fb6fe11089a2003a7d57c` · 哈希链：票 `459a570e…`（QA 件登记）→ QA 评审件 `b11ca0b7…`（现读）→ 本件随投递消息附 sha256。

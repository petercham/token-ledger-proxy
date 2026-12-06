# QA-REVIEW-20261206-MONFE · OPS-1206-MONFE 可验收性评审件（QA 可验收性签）

- 日期：2026-12-06 · 席位：QA（只读评审＋签署，零代码写入）
- 评审对象：`.collab/tickets/OPS-1206-MONFE.md` v1（维护票·施工票通道，起草席＝架构席）
- 任务来源：主理人指派（评审＋签署；落位 `.collab/returns/` 为指派指名落位）
- 对账申报：本件不引用 claim 登记表实例（仓内现无该表实例件），投递前对账槽行义务不触发。

## 结论

**可验收。** 七项 S-7 断言名全部锁定且各自可判真伪；对票面自称的五类失败模式（未分频／无门控／必选键被改／竞态未修／口径写成本日）逐名均有判别力；③节七条验收命令全部机械可跑、期望读数可判。判据漏洞无红级；四项黄级注记见下，属施工与完工回执口径注记，不阻塞可验收性判定——QA 完工验收时将按 Y-1/Y-2 点名核读断言实现与原始输出。

## 哈希与锚点实核（本席当轮实算）

| 项 | 宣称 | 实算 | 判定 |
|---|---|---|---|
| 本票文件 sha256 | 起 `459a570e…` | `459a570ef2d196df05987a0f25661dcda9e5f7fbe48feed8ca8fe83a3b8479e3`（certutil SHA256） | 符 |
| 来源产品件 sha256／字节 | `619d20d2…`／21,575 B | `619d20d2308c07a4927efa2398ac7b5c2f45dcd341a278c7db08bb89f07d2fcc`／21,575 B | 符 |
| ANCHOR | `824a1db` | `git rev-parse --short HEAD`＝`824a1db`；`git cat-file -t 824a1db`＝commit | 符 |
| 开端 git status | 空 | porcelain＝3 行全未跟踪（本票＋产品件＋shim 核实件，皆 `.collab/` 登记面）；跟踪面干净、`git diff --name-only 824a1db`＝空 | 符（未跟踪登记件不入闭集机检，见 Y-3 附带注） |

## 挂点抽核（票引行号 vs 本席现读）

全部对上，无虚引：monitor.js `:27`＝`TICK_MS=1000`、`:264`＝`lim = gate ? fmt(gate.limit) : "—"`、`:732-841`＝fetchExt/tick 区（`:775-841` 现无可见性判断属实）、`:776`/`:840`＝两处 `setTimeout(tick, TICK_MS)`、`:829-838`＝状态行异常/绿态文案；monitor_ext.py `:73`＝`GPU_INTERVAL=2.0`、`:411-413`＝`snapshot()`、`:433`＝`out = {"ok":…, "ts": now}`、`:554-556`＝跨拍 `setdefault`、`:559`＝`out["gpus"] = self._gpus`（竞态属实）、`:561-565`＝gate 新鲜分支；selftest_monitor.py `:622`/`:647`＝`__tick` 捕获驱动机制属实、`:795-802`＝字段断言逐键 `in`「包含」口径属实（非键闭集锁——准入自查①属实）；collector_proxy.py `:88`＝`GATEWAY_VERSION = "rev17k"`、`:147-148`/`:277-281`＝`waited_total`/`beat_total` 与 gate snapshot、`:998-1013`＝`/v1/capabilities` 应答属实，payload 内 `gateway.version`（:465）与 `capacity.admission_gate.enabled`（:477-478）两键在场——S-3/S-4 消费面真实可得。

## 基线与③节机检实跑（本席当轮，ANCHOR 即 HEAD）

| 命令 | 期望 | 实跑读数 |
|---|---|---|
| `python tests/selftest_monitor.py` | ≥64/64（基线 57/57） | **57/57 PASS**，退出码 0 |
| `python tests/selftest_proxy.py` | 46/46 | **46/46 PASS** |
| `python tests/selftest_gateway_status.py` | 18/18 | **18/18 PASS** |
| `python tests/selftest_registry.py` | 6/6 | **6/6 PASS** |
| `python tests/selftest_daily_report.py` | 15/15 | **15/15 PASS** |
| `python tests/selftest_watchdog.py` | 35 passed, 0 failed | **RESULT: 35 passed, 0 failed** |
| node 在场（两冒烟桩不 skip） | — | node v24.14.0 |
| ③-6 编码守卫三文件 | CRLF＋无 BOM | 三件皆 noBOM＋CRLF |
| ③-7 `grep -n 'GATEWAY_VERSION = "rev17k"' … \| wc -l` | 1 | 1 |
| ③-1／③-4 命令形态 | 0 | 当轮（零施工态）皆输出 0，命令形态可跑成立 |

③-2 末行格式 `%d/%d PASS` 现读属实（selftest_monitor.py :834），`≥64` 与逐名 PASS 行（rec() 打印断言名 :70-71）机械可判。

## 七项断言判别力判定（逐名）

| 断言名 | 可判真伪 | 对目标失败模式判别力 |
|---|---|---|
| `cadence-visibilitychange gated` | ✓ | 无门控→hidden 拍 fetch 计数非零即红；桩经既有 `__tick` 驱动＋两桩补 `visibilityState:"visible"` 缺省防误伤——机制现读 :622/:647 支持，桩补点可落 |
| `cadence-engine sources downshifted` | ✓ | 静态锁（三常量＋visibilitychange 在场、`setTimeout(tick, TICK_MS)` 不在场——改写为 `TICK_EXT_MS` 后不含该子串，无误绿）＋行为锁（≥6 拍 metrics≤ext/2，未分频→6>3 红）双保险，组合可判 |
| `freshness: status line carries source ages` | ✓ | 未做秒差→`硬件 `/`闸 ` 缺席即红；gate fixture 带 `gate_at` 路径明确 |
| `gateway version from one-shot capabilities` | ✓ | 未做→「反代」缺席红；非一次性→该 URL 调用数>1 红；404 分支→不含「反代」红 |
| `gate diff curve (session scope)` | ✓ | 口径写成本日→「本日」在场即红；beat 回落重建→读数报负即红；「冻结不差分」分支见 Y-2 黄注 |
| `ext.json optional key gate_at only` | ✓ | 必选键被删/改名→⊇ 锁红；新增键越界→⊆{gate_at} 锁红；「gate_at 行未落 _sample」见 Y-1 黄注 |
| `P-8 published snapshot rows isolated` | ✓ | 竞态未修→`s1["gpus"] is not s2["gpus"]` 直接红（:559 未改则同一对象）；行 dict 不同一＋内容不回写双判；`_gpu_at=time.time()` 强制非 GPU 拍避开真 nvidia-smi——路径现读 :537/:552-558 支持 |

票「判别力自评」五类失败模式点名复核：未分频→第2项红；无门控→第1项红；必选键被改→第6项红；竞态未修→第7项红；口径写成本日→第5项红。**五类全部可判红，判据主体成立。**

## 红项

无。

## 黄项（不阻塞签署；完工验收按此点名核读）

- **Y-1（第6项实现路径）**：票写「integration 段（:764-776 假数据）喂 gate 段后验键集」——该 harness 现直接喂 `SAMPLER.data`，不经 `_sample()`。若第6项以 fixture 直喂方式造 `gate_at`，则「`_sample()` 内 `out["gate_at"]=g.get("_at")` 一行未落」不会判红（只证明透传不破）。完工回执须能看出该断言经 `push_gate → _sample() → /ext.json` 路径取键集；QA 验收现读断言实现确认。
- **Y-2（第5项序列判别力）**：票示例序列（3→7→7 中途缺席一拍→期望累计 4）对「冻结不差分」与「不冻结」两实现数值同果（皆 4），该支判别力依赖桩喂缺席拍后 `beat_total` 跳升（如 10）——票未锁定该后续读数。建议桩补一跳，回执贴该拍读数。
- **Y-3（③-6 守卫口径）**：`b'\r\n' in raw` 只证至少一处 CRLF，混行尾文件也过——沿用基线口径属抽样守卫；另③-1 的 `git diff --name-only` 不含未跟踪文件，`.collab/` 下新增未跟踪登记件不入闭集机检（本评审当轮实测 porcelain＝3 未跟踪，皆登记面），闭集锁对跟踪面成立、未跟踪面靠②-1 声明＋回执写入清单核对。
- **Y-4（第2项行为锁上界盲区）**：「metrics≤ext/2」对「降过头」（如 30s 一拉）判绿，数值面靠 `TICK_ENGINE_MS` 常量静态锁兜——组合判别力可接受，仅登记。

## 顺带评价：OPS-VERIFY-20261206-EXTJS-SHIM.md（QA 口径一句）

证据强度合格：核心判定由第 2-4 条在岗实探直接证据（8787 官方页无注入行、app.js 零引用、8787 不服务 /ext.js）支撑，第 6 条 logs 弱证据已如实自标局限——证据强度与「不在岗」结论相称，可作后续归档退役票的合格运维依据。

—— QA 席 · 本件哈希链：评审件 sha256 见完工回执（落盘后实算随投递消息）；上游链笔＝票 sha256 `459a570e…`＋来源件 `619d20d2…`。
签字声明：QA可验收性签：OPS-1206-MONFE v1

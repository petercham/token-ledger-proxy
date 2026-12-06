# OPS-1206-MONFE 监视页取数节奏与如实性包（维护票·施工票通道）

## 票头（登记区）

- 票 ID：`OPS-1206-MONFE`
- 票名：/monitor 前端取数节奏（可见性降频＋分频）＋状态行如实性（新鲜度秒差＋反代版本）＋闸当日差分曲线＋snapshot 竞态一行修
- 票型：**维护票（L3 载体＝施工票通道）**
- 来源＝产品席分析件 `.collab/drafts/PRD-ANALYSIS-20261206-MONITOR-UI.md`（sha256＝`619d20d2308c07a4927efa2398ac7b5c2f45dcd341a278c7db08bb89f07d2fcc`，21,575 字节，实核）路由建议「可直接立维护票（纯前端，零契约）」组：P-1＋P-4＋P-5＋P-9＋P-6（最小改法）＋P-8（搭车）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`824a1db`；`git status --porcelain`＝空。基线套：selftest_monitor **57/57**、selftest_proxy **46/46**、selftest_gateway_status **18/18**、selftest_registry **6/6**、selftest_daily_report **15/15**、selftest_watchdog **35 passed**（当轮实跑，退出码均 0）。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 准入自查（票面自证）

1. **零对外契约变更**：/gateway/status envelope 五字段锁＋ports 行闭集、/v1/capabilities、/health、/ports、/metrics /slots 透传形态——全部零触碰；/ext.json 仅新增可选键 `gate_at`（新增方向，selftest_monitor 字段断言为「包含」口径——实读 :795-802 逐键 `in` 判定，非键闭集锁）。
2. **口径已裁**：节奏常量取值由本票票裁（A-1～A-6），全部真未裁面上候裁（H-1～H-2），零自行裁定越界。
3. **可机械验收**：③节＝命令＋期望读数；selftest_monitor.py 新增冒烟断言为判据主体（S-7 列名）。
4. **不触真源**：不改任何后端路由与 NAS 消费面；不触 monitor/ext.js（退役归运维核实后续归档票，见 `.collab/returns/OPS-VERIFY-20261206-EXTJS-SHIM.md`）。

---

## 票体四字段（自包含）

### ① 目标

把产品件「可直接立维护票」组一次落齐，全部落在监视页自身取数/渲染层＋monitor_ext.py 两行级小修：

- **P-1**：标签页隐藏时取数降频（`visibilitychange` 门控，回前台立即补拍）——止住隐藏标签页对 8787 引擎的每秒 N 倍纯观测流量（monitor.js :775-841 现无可见性判断）。
- **P-4**：三源分频——`/ext.json` 保 1s，`/metrics`＋`/slots` 降到 2.5s（monitor.js :27 单一 `TICK_MS=1000` 一刀切；GPU 段实际 2s 才有新值，monitor_ext.py :73）。
- **P-5**：状态行显示各源数据秒差（ext `ts` 现有在场但前端不显示，monitor_ext.py :433；`/ext.json` gate 段新增可选键 `gate_at` 透推送时刻，monitor_ext.py :561-565 处）＋闸态两文案（「闸未开启」vs「闸观测过期/无推送」，现 `lim="—"` 两态合一，monitor.js :264）。
- **P-9**：状态行显示在岗反代版本——前端**一次性**拉既有本地路由 `/v1/capabilities`（collector_proxy.py :998-1013 应答，`gateway.version` 真源＝`GATEWAY_VERSION` :88），零后端 diff。
- **P-6（最小改法）**：排队闸「自本页打开」差分小曲线——纯前端对 gate 段累计量（`waited_total`/`beat_total`，collector_proxy.py :147-148/:277-281）做差分攒曲线，不动 /ext.json 必选键、不动 push 侧。
- **P-8（搭车）**：`snapshot()` 浅拷贝竞态一行修——`out["gpus"] = self._gpus`（monitor_ext.py :559）改为发布时逐行拷贝，后拍 `setdefault`（:554-556）只写私有对象，兑现「HTTP handler 只读缓存快照」设计声明（:28-29）。

### ② 规格

#### ②-1 声明闭集（本票唯一可写仓内面）

```
monitor/monitor.js                       (S-1..S-5)
monitor/monitor_ext.py                   (S-3 gate_at 一行 ＋ S-6 竞态一行)
tests/selftest_monitor.py                (S-7 新增冒烟断言)
CHANGELOG.md                             (S-8 登记节)
MANIFEST.md                              (S-8 登记节)
.collab/tickets/OPS-1206-MONFE.md        (本票本体，登记面，不计施工验收 diff 面)
```

其余全部不入闭集零触碰，含：`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`monitor/ext.js`（退役另票）、`monitor/monitor.html`、`monitor/monitor.css`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`。

#### ②-2 禁动面

- `gateway/` 全域 diff＝0（③-4 机检）：不改后端路由、不改 GATEWAY_VERSION、不触 NAS 消费契约（/gateway/status 五字段＋ports 行闭集 / `/v1/capabilities` / `/health` / `/ports` / `/metrics` / `/slots` 透传）。
- `monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css` diff＝0：新卡与新文案全走 js 动态插卡（`ensure()`/`cardHtml` 既有机制，monitor.js :113-133/:188-195）与 `mx-status` 状态行（monitor.html :110 区域经 js 写 textContent）。
- `/ext.json` 必选键（`ok` `ts` `gpus` `ram` `swap` `disks` `net` `pcie_txrx_supported` `cpu_name` `cpu_mhz` `disk` `gpu_query_fields` 与 gate 段五键）语义与形态零改；**只允许新增顶层可选键 `gate_at`**（S-3）。
- 波形 HISTORY 语义不重采样（A-3）：不引入窗口重算。

#### ②-3 逐条施工规格（落位到文件＋结构）

**S-1（P-1）可见性降频·monitor.js 主循环**：
- 新增 `const TICK_HIDDEN_MS = 10000;` 与 `document.addEventListener("visibilitychange", …)` 注册；`tick()` 开头判 `document.visibilityState === "hidden"`：隐藏拍**不发任何 fetch**、不动渲染，直接 `setTimeout(tick, TICK_HIDDEN_MS)`。
- 回到可见：下一拍照常全速（隐藏空拍最长 10s，即回前台 ≤10s 内必有一拍；A-4 接受此最坏延迟，不做额外唤醒事件——可见性事件本身已即时重置节奏，见下）。
- 施工纪律：`setTimeout(tick, TICK_MS)` 旧行（:776/:840）按 S-2 节奏常量改写，旧 `TICK_MS` 常量名不保留（S-7 断言 `setTimeout(tick, TICK_MS)` 不在场）。

**S-2（P-4）分频取数·monitor.js**：
- 常量替换：`TICK_EXT_MS = 1000`（主循环节拍）＋`TICK_ENGINE_MS = 2500`（/metrics 与 /slots 共同下限间隔）。
- 主循环仍每 `TICK_EXT_MS` 一拍；每拍内 `/ext.json` 必拉；`/metrics`、`/slots` 仅在 `now - lastEngine >= TICK_ENGINE_MS` 时拉并更新 `lastEngine`，否则复用上一拍的 `met`/`slots` 缓存渲染（缓存对象跨拍只读）。
- 401/403 key 输入框逻辑（:763-766）与两源独立容错（:788-829）语义零变，只是低频触发。

**S-3（P-5）新鲜度秒差·monitor_ext.py＋monitor.js**：
- monitor_ext.py：在 gate 新鲜分支（:562-565）内追加一行 `out["gate_at"] = g.get("_at")`（顶层可选键；push 从未发生或过期时该键与 gate 段一并缺席）。
- monitor.js 状态行（:834-837 绿态文案）追加 ` · 硬件 Xs`（X＝`Date.now()/1000 - ext.ts`，取整）与 ` · 闸 Ys`（Y＝同法对 `ext.gate_at`；gate 段缺席时不显示闸秒差）。异常态文案（:829-833）零改。
- 闸态两文案：`renderState` 的 `lim="—"`（:264）拆两样——gate 段缺席时，若一次性 capabilities 快照（S-4）报 `capacity.admission_gate.enabled === false` 显示「最大并发 未开启」，否则显示「最大并发 观测过期」。capabilities 拿不到时退「观测过期」样（如实：不知晓不伪装）。

**S-4（P-9）反代版本·monitor.js**：
- 页面打开时**一次性** `fetch("/v1/capabilities")`（无鉴权，本地路由；collector_proxy.py :998-1013 现成应答），取 `gateway.version` 存变量；成功则状态行绿态追加 ` · 反代 <version>`；失败/超时（2.5s）则整段省略，不重试不上红（排障语义＝版本缺席时如实缺席）。
- 该一次性快照同时供 S-3 闸文案使用；不周期刷新（A-5：闸开关热改属低频运维动作，页内文案为尽力口径，已在文案措辞里体现）。

**S-5（P-6）闸差分曲线·monitor.js**：
- 页内缓冲：记住上一拍 gate 段的 `waited_total`/`beat_total`；每拍 gate 段在位时差分（delta<0＝进程重启计数归零→缓冲清零重建；gate 段缺席→冻结不差分）累积进 `HISTORY` 长度环形缓冲。
- 渲染：状态卡下方一张小曲线卡（`ensure()` 插入 `#metrics`，`data-mx-section="gate"`，走既有 `pruneSection("gate")` 清理路径 :530-532），大数字＝本页会话内累计被等待次数（beat delta 和），小字＝`自本页打开 · 累计等待 Xs`，波形＝每分钟差分和序列。零新 css、零 html 改动、零后端。
- 如实性：曲线口径＝**本页会话**，非自然日（进程累计量跨重启不归零显示由 delta<0 重建兜住）；文案不得写「本日」。

**S-6（P-8）snapshot 竞态一行修·monitor_ext.py**：
- :559 `out["gpus"] = self._gpus` → `out["gpus"] = [dict(g) for g in self._gpus]`（行内值全为标量，逐行浅拷贝＝行级深拷贝）。
- :554-556 的 `setdefault` 保持作用于 `self._gpus` 私有对象（不再触及已发布对象）。输出形态零变。

**S-7 新增 selftest_monitor.py 冒烟断言（判据主体·名字锁定）**：

- `cadence-visibilitychange gated`：node 冒烟桩补 `document.visibilityState`＋`addEventListener` 捕获 handler；置 hidden 后驱动一拍（经既有 `__tick` 捕获机制，:622/:647）→ fetch 计数零增量；回可见驱动一拍 → fetch 恢复。既有 `_NODE_SMOKE`（:77-204）与 `_GATE_SMOKE`（:545-691）两桩同步补 `visibilityState: "visible"` 缺省，防既有断言被门控误伤。
- `cadence-engine sources downshifted`：静态锁：`TICK_EXT_MS`、`TICK_ENGINE_MS`、`TICK_HIDDEN_MS` 三常量在场＋`document.visibilityState` 与 `"visibilitychange"` 在场＋`setTimeout(tick, TICK_MS)` 不在场；行为锁：连续驱动 ≥6 拍（每拍间隔模拟 ≥2.5s）→ `metrics 调用数 ≤ ext 调用数的 1/2`（fetch 计数器分源计数）。
- `freshness: status line carries source ages`：冒烟末行输出 `mx-status` textContent，断言含 `硬件 ` 与 `s ·` 样（fixture ext.ts＝now → 显示 0-1s 区间）；gate fixture 带 `gate_at` → 断言含 `闸 `。
- `gateway version from one-shot capabilities`：桩 fetch 对 `/v1/capabilities` 返回 `{gateway:{version:"rev-test"}}` → 状态行含 `反代 rev-test` 且该 URL 调用数＝1（多拍不重复拉）；桩返回 404 → 状态行不含 `反代`。
- `gate diff curve (session scope)`：桩喂 gate 段 beat_total 递增（3→7→7，中途缺席一拍）→ 断言累计被等待次数读数＝4、缺席拍冻结不差分；beat_total 回落（进程重启样）→ 缓冲重建不报负数。文案含「自本页打开」不含「本日」。
- `ext.json optional key gate_at only`：integration 段（:764-776 假数据）喂 gate 段后 `/ext.json` 键集 ⊇ 原必选键集，且新增键 ⊆ `{"gate_at"}`；gate 缺席快照不含 `gate_at`。
- `P-8 published snapshot rows isolated`：置 `SAMPLER._gpus` 为已知行、`_gpu_at = time.time()`（强制走非 GPU 拍分支避免真 nvidia-smi）、`_sample()` 后取 `s1 = SAMPLER.snapshot()`，再 `_sample()` 两次后取 `s2`——断言 `s1["gpus"] is not s2["gpus"]`、行 dict 不同一、`s1["gpus"]` 内容与首次发布一致（后续拍不回写已发布对象）。

**S-8 `CHANGELOG.md`＋`MANIFEST.md` 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## monitor-cadence (2026-12-xx) · OPS-1206-MONFE`）＝一句话摘要：取数分频＋可见性降频＋状态行秒差/版本＋闸会话差分曲线＋snapshot 竞态一行修；注明 /ext.json 仅新增可选键 `gate_at`、/gateway/status 等 NAS 面零触碰。MANIFEST 第二节加同拍登记节。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `824a1db`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only 824a1db | grep -vE '^(monitor/monitor\.js|monitor/monitor_ext\.py|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-MONFE\.md)$' | wc -l` ＝ **0**。
2. **本票主套全绿**：`python tests/selftest_monitor.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥ 64**（57 基线＋S-7 七项；S-7 各断言名逐名 PASS，回执贴原始输出）。
3. **回归零破坏**：`python tests/selftest_proxy.py` ＝ **46/46**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；`python tests/selftest_watchdog.py` ＝ **35 passed, 0 failed**；退出码均 0。
4. **后端与退役面零触碰**：`git diff 824a1db -- gateway/ monitor/ext.js monitor/monitor.html monitor/monitor.css | wc -l` ＝ **0**。
5. **/ext.json 必选键不破**：`python tests/selftest_monitor.py` 输出含 `ext.json optional key gate_at only` PASS 行（断言内嵌：必选键 ⊇＋新增键 ⊆{"gate_at"}＋gate 缺席不含 gate_at）。
6. **编码守卫**：改动三文件 `python -c "raw=open('monitor/monitor.js','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw"` 同款逐文件（monitor.js／monitor_ext.py／selftest_monitor.py）退出码 **0**（CRLF＋无 BOM，随基线同形——实核现状三件皆 CRLF noBOM）。
7. **GATEWAY_VERSION 不 bump**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（辅检；主判据＝③-4）。

### ④ 边界约束

- **票间关系**：与 ext.js 归档退役零交集（该 shim 本票零触碰；运维核实件已判定不在岗，退役另立归档票）；与 P-2 看门狗可观测提案（`.collab/drafts/` 产品票提案）零文件交集——本票不含 `/watchdog/status` 任何内容。
- **契约红线**（复述自产品件 §④ 并经起草席实读核对）：/gateway/status envelope 五字段＋ports 行闭集锁（selftest_gateway_status GS-1/GS-2）不动；/v1/capabilities 响应零改（本票只读消费）；/ext.json 仅 `gate_at` 可选新增；所有本地路由既有边界（collector_proxy.py :50-52「不达上游、不产账本行」）不破。
- **运行面**：本票零重启依赖——monitor.js/monitor_ext.py 随反代换脑生效；测试全程临时端口 19091，不触在岗 8080/8787。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-MONFE/`，完工前清零；单一工程师席新鲜实例、同席禁多实例。
- **交付与回执**：完工回执先行＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③七条读数＋`.scratch/` 自查；落位由主理人程序定。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`monitor/monitor.js`、`monitor/monitor_ext.py`、`tests/selftest_monitor.py`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-MONFE.md`
- deny_globs：`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_monitor.py` 全绿退出码 0（≥64/64）＋③-3 五套回归全绿＋③-4 后端/退役面 diff＝0——测试环境判据，不依赖换脑、不依赖在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜TICK_ENGINE_MS＝2500**：产品件给 2-3s 区间；GPU 段实际 2s 出新值（monitor_ext.py :73），2.5s 落在两源时效之间且不慢于闸徽标可感延迟。
- **A-2｜分频实现＝时戳门控（lastEngine 复用缓存）而非双 setTimeout 循环**：单循环单清理路径，可见性门控只需挂一处；双循环引入交错竞态。
- **A-3｜波形窗口语义不重采样**：/metrics history 引擎侧序列照常直用（monitor.js :315-323），本地 push 缓冲随分频自然变稀（速度窗从 3 分钟变 ~7.5 分钟）——无既有文案宣称「3 分钟」，不为此加插值（YAGNI）；入健康账观察。
- **A-4｜隐藏页＝10s 空拍而非彻底停表**：保留回前台 ≤10s 兜底拍；visibilitychange 事件即时性使实际恢复远快于此。
- **A-5｜capabilities 一次性拉取，不周期刷新**：版本＝进程级静态；闸开关文案为尽力口径并在措辞体现（S-3）。
- **A-6｜P-6 曲线口径＝本页会话**：waited_total/beat_total 是进程累计量（collector_proxy.py :147-148），前端差分只能界定到本页打开；「当日」需 push 侧带当日键＝产品件「进阶改法」，不在本票最小改法范围。
- **A-7｜monitor_ext.py 仅两行**（gate_at 一行＋竞态一行）：闸秒差不另加独立推送通道，复用 gate 新鲜分支。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- **H-1｜隐藏页策略二值**：10s 空拍（票面样张）vs 彻底暂停取数（回前台才拍）——若团队挂墙投影需要隐藏页仍攒曲线，改判走彻底暂停另修 S-1。
- **H-2｜P-5 闸两文案是否本期做**：文案拆依赖 capabilities 一次性快照（S-4 顺带）；若决策者认为两态措辞有歧义，可砍到只保留「—」现样（修票删 S-3 第三段），秒差不受影响。

## 健康账登记（回流素材）

1. 分频后本地波形缓冲变稀（A-3），若用户抱怨速度线变平＝窗口语义信号，入后续观测。
2. `document.visibilityState` 桩补点让既有两冒烟桩覆盖面略增（S-7 第一锁），若未来加后台 Worker 取数需同步桩面。
3. gate 段无推送时 `gate_at` 与 gate 段整体缺席＝同键生死期；将来 push 侧带当日累计（产品件进阶改法）时 `gate_at` 语义应保持稳定。

## 可施工性判定（架构席自评）

- 挂点实读在册：tick/fetch 层（monitor.js :732-841）、状态行（:827-839）、`lim="—"` 两态（:264）、gate 新鲜分支（monitor_ext.py :561-565）、snapshot（:411-413/:559）、capabilities 应答（collector_proxy.py :998-1013 消费面只读）、两冒烟桩驱动机制（selftest_monitor.py :622/:647 `__tick` 捕获）。
- 判别力自评：S-7 对「未分频/无门控/必选键被改/竞态未修/口径写成本日」逐名判红；③-1/③-4 对越领地判红；③-6 对编码走样判红。
- 未实跑面（留施工/QA）：S-7 各桩首跑（visibility 桩补点与 fetch 分源计数）。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1206-MONFE v1 · 开端 HEAD 实测 `824a1db`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

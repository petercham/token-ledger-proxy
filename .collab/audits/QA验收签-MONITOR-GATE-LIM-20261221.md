# QA验收签-MONITOR-GATE-LIM-20261221 · 工程师席回流件独立验收（QA 席·沈得严·新鲜实例）

- 日期＝2026-12-21 · 席位＝QA（独立验收·未参与本票实现）· 载体＝租约段＋B5 · 本件居 `.collab/audits/`（本席写域）
- 验收对象＝`.collab/returns/engineer/RTN-MONITOR-GATE-LIM-20261221-v1.md`（完成型回执·现读全文 91 行）
- 载荷＝`monitor/monitor.js`（改后哈希 `56823bc4bdf1142b9b9972bffd43a5b93a0af078`·现算吻合）＋ `tests/selftest_monitor.py`（改后哈希 `b98cdfa98f5a8bc5a39f83090ca1a27dba3d7cda`·现算吻合）
- 验收方式＝全程只读＋测试实跑＋一次性 git stash 基线对照（验毕即 pop 复原，哈希复核吻合）＋临时边界探针（落 `.scratch/RTN-MONITOR-GATE-LIM-20261221/`·验毕已清理·零交付面残留）
- 缺陷背景＝用户裁定「网关自有配置永不可失读」：监控页「最大并发」恒显「观测过期」＝形制缺陷。

## 总判定

**通过·签**（附 1 黄项观察登记＋2 项登记级观察，不构成退回输入）。

六判据：判据 1/2/3/5 绿，判据 4 绿（附黄项 H-1），判据 6 三边界各出判定（红 0·黄 1·绿 2）。工程师席诊断坐实、修复有效、零回归、写域合规；用户裁定核心命题「正常路径必显网关自有数值」经现网三面读数与夹具双向坐实。

## 判据逐项判定

### 判据 1 · 独立复现诊断 ＝ 绿

- **旧卡点坐实**：`git show HEAD:monitor/monitor.js` 现读——旧 :1237-1240 确为 `if (met) { renderState(met, ext && ext.gate, slots); renderSpeed(met); }`，`met` 缺席（/metrics 挂起/需 key/未加载）时 `renderState` 整行不被调用，状态行冻在 HTML 初始文案（`monitor.html:50`「并发 —/— · 闸排队 — · 引擎排队 —」现读在案）。回执描述属实。
- **旧限值链降格坐实**：旧 :285-289 现读确为 `if (gate) lim=fmt(gate.limit); else if (capsSnap…enabled===false) lim="未开启"; else lim="观测过期";`——gate 段缺席且 caps 快照不可用时无条件落「观测过期」。回执描述属实。
- **新调用点解耦坐实**：改后 :1254-1257 现读＝`if (ext || met) renderState(met, ext && ext.gate, slots, ext);` 自 `if (met)` 块解耦移出；`renderState` 第 1 参 `met` 允许 null（函数体 `live`/`requests` 走 `(m && m.live) || {}` 空对象兜底·现读 :234-235 坐实 null 安全）。「renderState 不再被 met 单点卡死」属实（残留边界见判据 6-B）。

### 判据 2 · 测试实跑 ＝ 绿

跑法＝仓内既有口径 `python tests/selftest_monitor.py`（测试文件头注 `python selftest_monitor.py`·本席亲跑）。

| 项 | 本席亲跑读数 | 对账 |
|---|---|---|
| 改后 | **92/94 PASS** | 与回执申报一致 |
| 改前基线（git stash 回旧版实跑·验毕 pop 复原） | **90/92 PASS** | 与回执申报一致 |
| 改前红项 | `LEDGERALL S-3/S-4`＋`INTK-0008`（renderRejects/renderRequests 段） | 与改后红项**恰同两条**＝「改前即红·零干系·零新增红·零回归」坐实（git stash 对照独立验证，非轻信回执） |
| 新增用例①（ext.json gate 段驱动限值行） | PASS·`GL1="最大并发 6 · 运行 0 · 闸排队 0 · 引擎排队 0"` | 与回执申报一致 |
| 新增用例②（/metrics 挂起不冻结限值行） | PASS·`hung=0`＋撤挂起后 `GL3` 仍显「最大并发 6」 | 与回执申报一致 |
| 既有判点同步（gate diff curve 卡撤销） | PASS·full 显「最大并发 7」／caps404 显「闸状态未知」／capsdisabled 显「未开启」＋全文零「观测过期」 | 与回执申报一致 |

复原核验：stash pop 后两文件哈希现算＝`56823bc4…`／`b98cdfa9…`，与回执尾注一致，工作区零污染。

### 判据 3 · 写域合规 ＝ 绿

- `git diff --name-only` 现读＝恰 `monitor/monitor.js`、`tests/selftest_monitor.py` 两文件。
- `git diff --stat -- gateway/ config.json` 零输出＝禁动面零触坐实。
- 未跟踪件中与本票相关者仅 `.collab/returns/engineer/RTN-MONITOR-GATE-LIM-20261221-v1.md`（回执目，派工写域内）；其余未跟踪件（CARDMUTEX 票面/DECISIONS 草案/MUSIC3/TTS 证据等）系他票在册产物，非本票写面，不计入。
- 零 commit（回执自证＋git status 现读吻合）。

### 判据 4 · 语义合规 ＝ 绿（附黄项 H-1）

- **「观测过期」字面全废**：Grep `monitor/monitor.js` 现读——「观测过期」仅存于 :231/:232/:294/:295 四处**注释**（均为「废除此文案」的说明性引用），渲染字面零残留；`monitor/` 其余文件零命中。测试判点已同步反转（全文零「观测过期」断言·实跑 PASS）。
- **正常路径必显数值**：现网 `GET :8080/ext.json` 实读 `gate={inflight:1,queued:0,limit:6,…}`、`gate_at` 在案；`GET :8080/v1/capabilities` 实读 `admission_gate={enabled:true,max_concurrency:6}`；`config.json` `max_inflight=6` 现读——三面一致（见判据 5）。新限值链 :297-305 现读＝gate 段在（`limit>0`）→ `fmt(gate.limit)` 显数值，正常路径（网关在跑·gate 段每拍新鲜·30s 窗·monitor_ext.py:470-475 现读）必显「最大并发 6」，不会把网关自有值说成不知道。
- **黄项 H-1（必补·下详）**：gate 段在场但 `limit` 为 null/键缺席时，`Number(null)=0`/`Number(undefined)=NaN` 均落 `≤0` 支显「未开启」——把「网关没报 limit」误报成「网关声明关闸」，与用户裁定「不可失读」精神相悖（虽非「观测过期」旧病复发，仍是把自有状态说错）。**必补**＝`limit` 非正整数时退 caps 快照或「闸状态未知」，不得显「未开启」。

### 判据 5 · 现网一致性 ＝ 绿

现网只读三面（零进程动作）：

| 面 | 读数 | 判定 |
|---|---|---|
| `:8080/ext.json` | `gate.limit=6`·`gate_at=1797838855`（新鲜） | 一致 |
| `:8080/v1/capabilities` | `admission_gate.max_concurrency=6`·`enabled=true` | 一致 |
| `config.json` | `max_inflight=6` | 一致 |

三面一致＝修复后监控页显「最大并发 6」有据（走 gate 段真源）。注：现网 8080 仍跑旧码（回执 §生效面界定白纸声明·换码窗归主理裁），本签为代码面验收，现效候换码窗兑现——落盘≠现效，沿宣不隐。

### 判据 6 · 边界挑刺 ＝ 红 0·黄 1·绿 2

本席以工程师夹具 `_GATELIM_SMOKE` 同款骨架派生临时探针（落 `.scratch/RTN-MONITOR-GATE-LIM-20261221/`·验毕已清理）实跑五边界，读数如下：

| 边界 | 实跑读数 | 判定 |
|---|---|---|
| **A** ext 与 met 双缺席 | 状态行不画（`if (ext \|\| met)` 双假），冻在 HTML 初始文案「并发 —/— · 闸排队 — · 引擎排队 —」 | **绿**·登记级 OBS-1：两源全断属真断网态，初始占位＝诚实占位非谎报；状态行 `mx-status` 另显「连不上 /ext.json 与 /metrics」明示断连，用户可辨。建议（非必补）＝占位文案可更明示「等待数据」。 |
| **B** gate 段在场但 `limit=null`／键缺席 | 实跑显「最大并发 **未开启**」（`Number(null)=0`→≤0 支） | **黄 H-1**（必补·见判据 4）：把「网关没报 limit」误报成「网关声明关闸」。正常路径不触发（monitor_ext 每拍出 gate 段恒带 limit·现网读数坐实），但异形/降级拍可触发，且语义上违「自有配置永不可失读」。补法＝limit 非正整数时按 gate 段缺席走 caps→未知链。 |
| **C** gate 段 `limit=0`（闸关） | 实跑显「未开启」 | **绿**：网关自有语义「未开闸」如实显式，非谎报数字非「读不到」，合回执 §②-1 设计。 |
| **D** gate 与 caps 双缺席（met 在场） | 实跑显「最大并发 **闸状态未知**」 | **绿**：诚实未知，零「观测过期」，合设计。 |
| **E** gate 段与 gate 段限值冲突（快照 vs gate 段） | 限值链 gate 段优先（:297 先判），caps 仅兜底 | **绿**：单源优先无歧义；实测夹具 full 模式 caps 报 7、gate 段缺席拍显 7，gate 段在场拍显 gate.limit，无交叉污染。 |

**黄项必补清单（H-1 一枚）**：
1. `monitor/monitor.js:298`——`lim = (Number(gate.limit) > 0) ? fmt(gate.limit) : "未开启"` 改为仅当 `Number.isInteger(gate.limit) && gate.limit === 0` 时显「未开启」；`limit` 为 null/undefined/非整数/负数时退 caps 快照链，caps 亦不可得则显「闸状态未知」。并补一条夹具断言（gate 段 `limit=null` → 不显「未开启」）。

**登记级观察（非必补）**：
- OBS-1（边界 A）：双源全断冻初始占位，建议占位文案明示「等待数据」（可另立薄票，不阻断本签）。
- OBS-2：既有 2 红（LEDGERALL/INTK-0008）系改前在册历史红，与本票零干系已坐实；建议主理另立票册跟踪，勿使其长期悬红淹没未来回归信号。

## 纪律自证（QA 席）

- 本席仅新落本件（`.collab/audits/` 写域闭集）；代码域/`docs/`/票面/回流面零触碰；临时探针落 `.scratch/<票号>/` 且验毕清理，零交付面残留。
- 验收全程 git 只读（show/diff/status/stash 对照即 pop 复原）＋测试实跑＋Grep/curl 现读；零 commit、零 add。
- 不引用账本外状态源；所有判据挂仓内现读锚（命令＋读数在册）。
- 判词归签字席沿册：本件＝QA 独立验收结论件（节点 4 判词面），状态机登记归主理 B2 `state-transition.py`，本席不碰 states.json。
- 投递前对账槽行＝不适用申明：本件零引用 claim 登记表实例件内主张（全部主张挂仓内现读锚），如实申报。
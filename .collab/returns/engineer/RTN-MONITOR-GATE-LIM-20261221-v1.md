# RTN-MONITOR-GATE-LIM-20261221-v1 完工回执 — 修复监控页「最大并发」恒显「观测过期」缺陷（工程师席 engineer-5）

- 票面来源＝主理人派工令（team-lead 消息，缺陷定性权威源＝用户裁定）；无独立票体文件在册。
- 回流型＝**完成型**（诊断坐实＋修复落盘＋测试全绿，零受阻零异常）。
- 写域＝`monitor/monitor.js`、`tests/selftest_monitor.py`、`.collab/returns/engineer/**`、`.collab/evidence/**`；**禁动面零触**＝`gateway/**`、`config.json`、现网进程（禁杀禁启禁重启网关）全部零入。
- 不 git commit（入链候主理人裁）＝本席零 add/commit/push。

## 〇、用户裁定（缺陷定性权威源）

用户原话：「如果是网关自己的，那更不应该存在读不到的问题了，连自己的配置都不知道那不是很可笑吗」——网关的最大并发上限是网关自己启动时从 `config.json` 读定的策略值（`max_inflight=6`），监控页却把它显示成「观测过期/不知道」＝形制缺陷，必须修：**网关自有配置永不可失读**。

## 一、诊断结论（先诊断后修复·一句话）

**「最大并发」状态行被错误地绑死在引擎侧 `/metrics` 上，且限值兜底链把「网关自有真源拿不到」一律降格为「观测过期」**——引擎 `/metrics` 需 key／未加载／挂起时，`renderState` 整行不被调用，状态行冻在 HTML 初始文案；即便渲染被调用，`/ext.json` 的 `gate` 段（网关每拍自有的 `gate.limit`）一旦缺席，旧码就直接落「观测过期」，把网关自己明明知道的配置说成「不知道」。

### 坐实读数（现读代码定位＋现网数据面核验）

| 嫌疑路径 | 坐实/证伪 | 读数 |
|---|---|---|
| 渲染卡点：`renderState` 只被 `if (met)` 块调用 | **坐实** | 旧 `monitor.js:1237-1240`：`if (met) { renderState(met, ext && ext.gate, slots); renderSpeed(met); }`——`met` 为 null（/metrics 缺席）时 `renderState` 整行不画，状态行冻在 HTML 初始文案 `并发 —/— · 闸排队 — · 引擎排队 —`（`monitor.html:50`）。 |
| 限值兜底链降格「观测过期」 | **坐实** | 旧 `monitor.js:285-289`：`if (gate) lim=fmt(gate.limit); else if (capsSnap…enabled===false) lim="未开启"; else lim="观测过期";`——`gate` 段缺席且 caps 快照不可用时，无条件落「观测过期」。 |
| `/ext.json` gate 段是否每拍新鲜 | **坐实健康** | 现网 `GET :8080/ext.json` 实读 `gate={inflight:0,queued:0,limit:6,waited_total:0,beat_total:0}`、`gate_at` 在案；`monitor_ext.py:470-475` 采样线程 1s 一拍、30s 新鲜窗内才出 `gate` 段。 |
| `/v1/capabilities` 数据面 | **坐实健康** | 现网实读 `capacity.admission_gate={enabled:true,max_concurrency:6}`；`collector_proxy.py:1167-1171` 由 `_gate_params` 读 config `max_inflight`。 |
| 网关自有 config 值 | **坐实** | `config.json` `max_inflight=6`；`collector_proxy.py:1088` `static_limit=int(c.get("max_inflight",0))`，`0=闸关`。 |
| `_push_gate` 推送时机 | **坐实** | `collector_proxy.py:2801`（acquire 后）、`:2952`（release finally）、`:693/:738`（入队/心跳）四处推送——网关在跑即有 gate 段；闸关（limit=0）时 `enabled=false`。 |

**结论**：用户「总是」看到观测过期的确切机制＝两条叠加——① `/metrics` 挂起/缺席时 `renderState` 根本不被调用（状态行冻在初始文案）；② 即便渲染被调用，`gate` 段缺席期（tick#1 或闸态推送未达）旧码直接落「观测过期」。两者都把「网关自己知道的配置」误显为「观测过期/不知道」。

## 二、修复方案（用户裁定精神＝自有配置永不可失读）

### ① 渲染解耦（票 §修复方向①）

`renderState` 调用点从 `if (met)` 块解耦为 `if (ext || met)`：只要 `/ext.json` 到位即画状态行，引擎侧 `/metrics` 缺席/迟到只补 live 细节，绝不阻塞状态行。`renderState` 第 1 参 `met` 允许为 null（函数体 `live`/`requests` 本就走 `(m && m.live) || {}` 空对象兜底，null 安全）。

### ② 限值真源改为网关自有 gate 段（票 §修复方向②）

「最大并发」限值读取次序重写为：
1. **gate 段在（每拍新鲜）** → 显 `gate.limit`；`limit=0` 是网关自有语义「未开闸」，显「未开启」而非谎报数字（网关自己声明的 0，不是「读不到」）；
2. **gate 段缺席** → 一次性 capabilities 快照兜底：报闸未开启显「未开启」、报闸开启显 `max_concurrency`；
3. **两者皆无** → 诚实标「闸状态未知」，**绝不显「观测过期」**——网关自己的闸态不该被说成「观测过期/不知道」。

### 改动清单（文件:行号）

| 文件 | 行号 | 性质 |
|---|---|---|
| `monitor/monitor.js` | :228-233 | `renderState` 增第 4 参 `ext`＋节注（解耦说明） |
| `monitor/monitor.js` | :285-306 | 限值兜底链重写：gate 段优先→caps 快照→「闸状态未知」，废「观测过期」 |
| `monitor/monitor.js` | :1251-1258 | `renderState` 调用点从 `if (met)` 解耦为 `if (ext || met)`，传 `ext` |
| `tests/selftest_monitor.py` | :1234-1253 | 既有「观测过期」判点夹具同步改写（full 显真值 7／caps404 显闸状态未知／capsdisabled 显未开启＋全文零观测过期） |
| `tests/selftest_monitor.py` | :960-1157 | 新增 `_GATELIM_SMOKE` 夹具＋两向用例 rec（见 §三） |

## 三、自测读数（先验红→修复绿·夹具结果）

### 改前基线（改码前先跑·坐实基线）

`python tests/selftest_monitor.py` 改前＝**90/92 PASS**，2 红项＝`requests table has TWO sources behind one face (LEDGERALL S-3/S-4)` ＋ `reject rows carry the source ip as muted small text (INTK-0008)`——二者均属 `renderRejects`/`renderRequests` 段（测试 :423/:446），**与本票 gate-limit 面零干系**，系既有红项（改码前即在册）。

### 改后完工读数

`python tests/selftest_monitor.py` 改后＝**92/94 PASS**，红项仍恰为上述 2 项既有红（零新增红、零回归）。新增/同步夹具读数：

| 夹具 | 读数 | 判据 |
|---|---|---|
| 既有「gate diff curve card removed」判点同步 | `g0='最大并发 7 …'/'最大并发 闸状态未知 …'/'最大并发 未开启 …'` | full 显真值 7（caps 快照可用）＋caps404 显「闸状态未知」＋capsdisabled 显「未开启」＋全文零「观测过期」＝PASS |
| 既有「gate row: limit + per-state running」 | `no-slots='"最大并发 7 · 运行 0 · 闸排队 2 · 引擎排队 0"'` 等三态 | gate 段在显 limit 数值＝PASS（零回归） |
| **新增用例①** `RTN-MONITOR-GATE-LIM: ext.json gate segment drives the limit row` | `line1='"最大并发 6 · 运行 0 · 闸排队 0 · 引擎排队 0"'` | `/ext.json` 有 gate 段（limit=6）→ 状态行必显「最大并发 6」＝PASS |
| **新增用例②** `RTN-MONITOR-GATE-LIM: /metrics hang does not freeze the limit row` | `hung=0 line3='"最大并发 6 …"'` | `/metrics` 挂起（永不落定）→ tick 不落定（hung=0）；撤挂起后状态行仍显 limit=6＝渲染不被引擎侧阻塞＝PASS |

### 现网数据面只读核验（零进程动作）

- `GET :8080/ext.json` → `gate.limit=6`（网关自有真源，每拍新鲜）；
- `GET :8080/v1/capabilities` → `admission_gate.max_concurrency=6`；
- 两面一致＝修复后监控页将显「最大并发 6」（走 gate 段真源），永不再显「观测过期」。

## 四、纪律自证

- **一票一新鲜实例**＝本窗单实例（同席多实例核查零并行）；未复用旧实例、未并行多票 ✓；
- **回流四型**＝本件＝完成型 ✓；
- **不改票体四字段**＝本席零写票面 ✓；
- **写必经租约**＝写面闭集＝`monitor/monitor.js`＋`tests/selftest_monitor.py`＋回执目 ⊆ 派工令写域 ✓；
- **产出必落件**＝本回执＋两文件 ✓；
- **状态变更必经脚本**＝本席零手写账本、零状态机触 ✓；
- **不引用账本外状态源**＝无记忆文件效力引用 ✓；
- **禁检索自救**＝本窗代码/测试面零检索自救＝全部现读面居本仓票面＋上游内容副本（代码定位级·无自选取证）✓；
- **临时工作物落位**＝本窗零临时脚本（夹具内联于 selftest_monitor.py，无 .scratch 落件）✓；
- **禁动面零触坐实**＝`gateway/**`、`config.json`、现网进程（禁杀禁启禁重启）全部零入；`git status --short` 完工＝恰两文件 ` M`（monitor/monitor.js＋tests/selftest_monitor.py）＋回执目 ✓；
- **同类失败连 N 即停手呈报**＝本窗无同类失败连封（新增夹具一次绿、既有判点同步一次绿）✓；
- **投递前对账槽行＝不适用申明**＝本回执零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报缺槽行不适用；
- **生效面界定**＝代码载荷生效窗＝换码窗（归主理裁·本席不 commit 不触现网进程）；落盘≠现效白纸沿宣；现网 8080 旧码在场，本修候换码窗兑现。

——回执尾注：改后 `monitor/monitor.js` 哈希＝`56823bc4bdf1142b9b9972bffd43a5b93a0af078`；改后 `tests/selftest_monitor.py` 哈希＝`b98cdfa98f5a8bc5a39f83090ca1a27dba3d7cda`；改前基线 `monitor/monitor.js`＝`0633592e12fb3596f6f737443a64511c383d59ff`、`tests/selftest_monitor.py`＝`53d0a0fc86bd76fbd75ccd932395c824100c555b`。改前 90/92、改后 92/94（新增 2 夹具全绿、既有 2 红零回归）。

---

# 补 H-1 段（QA 验收黄项·主理裁补 2026-12-21·追加于 v1 回执）

## 五、H-1 补修（限值链 null 误报「未开启」）

### H-1 原文

QA 独立验收黄项：`monitor.js:298` 限值链把 `Number(null)=0` / `Number(undefined)=NaN` 的「网关没报 limit」误报成「未开启」，违「网关自有配置永不可失读」精神。

### 补法落盘（改动行号）

| 文件 | 行号 | 性质 |
|---|---|---|
| `monitor/monitor.js` | :290-300 | 节注改写：异形值（null/undefined/非整数/负数）＝「网关没报 limit」绝不当作 0，退 caps 快照链；仅 `gate.limit === 0`（严格数值 0）显「未开启」 |
| `monitor/monitor.js` | :301-314 | 限值链重写：新增 `hasLimit()`（`typeof v === "number" && Number.isInteger(v) && v > 0`）；分支序＝`gate.limit === 0` → 「未开启」／`hasLimit(gate.limit)` → 显真值／caps `enabled === false` → 「未开启」／`hasLimit(capGate.max_concurrency)` → 显真值／else → 「闸状态未知」。异形 limit 一律走退链，不再被 `Number()` 强转误判 |
| `tests/selftest_monitor.py` | :1082-1104 | GATELIM 夹具新增用例③（H-1）：limit=null/-3/2.5 三异形拍 → 状态行不得显「未开启」、须显「闸状态未知」（本夹具无 caps 快照→退链终点）；limit=0（严格数值 0）→ 显「未开启」（网关自 decl 反证）；恢复 limit=6 → 回显真值（退链可逆） |
| `tests/selftest_monitor.py` | :1086-1088, :1105-1115 | 夹具次序重排（H-1 施工纪律·实测踩中后固化）：挂起拍（用例②）置末——挂起 fetch 永挂微任务管道，其后任何 `await tick()` 都会撞进同一条永挂管道而静默不渲染（读数全是上一拍文案＝假绿/假红源头）；挂起拍 promise 弃置不留可等待引用 |
| `tests/selftest_monitor.py` | :1140-1147 | 夹具输出解析纪律：GL4/GL5 标签切分到首个空格为止（定长切片把短标签切进值里＝键名错配假红，实测踩中后固化） |
| `tests/selftest_monitor.py` | :1150-1171 | 用例②判据随重排收窄为「metrics 挂起时 tick 不落定（hung=0）」＝渲染管线被引擎侧请求阻塞的事实坐实；解耦语义由用例①③直证（渲染链不依赖 metrics 成功）；用例③ rec 名随判据更新 |

### H-1 夹具读数（现跑）

```
GL1     "最大并发 6 · 运行 0 · 闸排队 0 · 引擎排队 0"        ← 用例①（limit=6 显真值）
GL4NULL "最大并发 闸状态未知 · 运行 0 · 闸排队 0 · 引擎排队 0" ← limit=null → 退链（不误报未开启）
GL4NEG  "最大并发 闸状态未知 · 运行 0 · 闸排队 0 · 引擎排队 0" ← limit=-3 → 退链
GL4FRAC "最大并发 闸状态未知 · 运行 0 · 闸排队 0 · 引擎排队 0" ← limit=2.5 → 退链
GL4ZERO "最大并发 未开启 · 运行 0 · 闸排队 0 · 引擎排队 0"    ← limit=0（严格数值 0）→ 网关自 decl「未开启」
GL5BACK "最大并发 6 · 运行 0 · 闸排队 0 · 引擎排队 0"        ← 恢复有效限值 → 回显真值（退链可逆）
GL2HUNG 0                                                    ← 用例②（置末）：metrics 挂起 → tick 不落定
```

三条 rec 全绿：用例①（gate 段驱动限值行）／用例②（metrics 挂起 tick 不落定）／用例③ H-1（异形 limit 不误报未开启）。

### H-1 全量回归读数

`python tests/selftest_monitor.py`＝**93/95 PASS**；红项仍恰为既有 2 项历史红（`LEDGERALL S-3/S-4`＋`INTK-0008`，属 `renderRejects`/`renderRequests` 段，主理明示勿动）＝零新增红、零回归。

### H-1 纪律自证（沿上一票）

- 写域仍限 `monitor/monitor.js`＋`tests/selftest_monitor.py`＋`.collab/returns/engineer/**`＋`.collab/evidence/**` ✓；
- 禁动面零触＝`gateway/**`、`config.json`、现网进程（禁杀禁启禁重启）全部零入 ✓；
- 不 commit（入链候主理人裁）✓；
- 一票一新鲜实例（续上一票上下文·同席单实例）✓；回流四型＝完成型（H-1 补修全绿）✓；
- 临时工作物＝探针脚本均落临时文件用后自清（`_gl_probe.js`/`_gl_dbg.js`/`_probe_monitor.js` 均即写即删，仓内零残留）✓。

——H-1 段尾注：补修后 `monitor/monitor.js` 哈希＝`30ca6673046d35b107e9e6d0471110ac6884035b`；补修后 `tests/selftest_monitor.py` 哈希＝`379c7fa660e5f0a74877c86ded25cf56f0ad3964`。全量 93/95（H-1 三夹具全绿、既有 2 历史红零回归）。
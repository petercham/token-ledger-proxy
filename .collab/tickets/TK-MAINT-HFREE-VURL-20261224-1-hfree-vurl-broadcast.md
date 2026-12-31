# 施工票：h_free / h_interrupt 补 V_URL——人工干预面 3001 盲区封堵（维护·微档）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-HFREE-VURL-20261224-1`
- 票型：维护·微档（两处循环加一枚常量·验收面是本票的全部工作量）
- 起草席位／修票权席位：架构席 `memleak-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`c6e509c`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 现读核对（调查报告行号漂移登记·起草轮现读为准）：报告称 `h_free` `:4538`、`h_interrupt` `:4554`、`V_URL` `:144`、`_free` `:1779`；现读（工作树，改名半成品暂存态）＝**全部一致**（`h_free` `:4538-4551`、`h_interrupt` `:4554-4566`、`V_URL` `:144`、`_free` `:1779-1783`）。施工当拍以现读为准，漂移即在回执登记。
- 前置票：无（与 `TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1` 写域正交——本票只触 `split_gateway.py` 两函数，守卫票不触网关；与 `TK-MAINT-CONDCACHE-POISON-20261224-1` 零交集）。事故锚＝`.collab/evidence/MEMLEAK-宿主内存未释放-调查-20261224.md` §1.2/§1.3/§1.6-2。
- 候裁点：**零枚**（方向在册：报告 §1.6-2「改动最小」＋派发面四项之二；影响面评估在册＝零，仅扩大广播面）。验收证据面口径（§③）由架构席定值——若 QA 认为「空 prompt 消费」取证形制需主理人另裁，停手上报，不得现场改判。
- 候处置完成条件：无。
- 止痛归因声明：本票封堵人工干预面盲区（`/comfy/free`、`/comfy/interrupt` 不触达 3001），**不是**内存释放主修——宿主 /free 旗标语义使单补循环不产生即时释放（报告 §1.3/§1.6-2），故本票验收以「旗标被消费/模型实际卸载」为通过线，禁以「请求发出」判绿。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`split_gateway.py` `h_free`（`:4540`）与 `h_interrupt`（`:4561`）的 `for base in (D_URL, T_URL)` 循环各加 `V_URL` 一枚；`_free` 本体（`:1779`）与 `_post` 调用形制零触。
  - ② 状态持有问＝零新状态面：广播循环纯读全局 `V_URL`（`:144`·`_profile_apply` `:186` 刷新形制现成）；`h_free` 既有 `_HOT` 观察腿（`:4549-4550`）零触。
  - ③ 失效归属问＝`_post` 异常已 `except: pass` 吞并（`:4543-4544`/`:4564-4565`）——3001 不可达时 D/T 腿照发、响应照返 `{}`；失效方向为「广播面部分缺失」而非「干预面整体失效」，与改前恒等。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/split_gateway.py` 两函数）＋测试域（`tests/` 滚更＋真机取证）；零 docs 域、零宿主源码域、零配置域。
- 威胁实例背书＝事故实证（报告 §1.2 FACT）：`h_free` 循环 `for base in (D_URL, T_URL)`——V_URL（`:144`，默认 `http://127.0.0.1:3001`）未入列；`h_interrupt` 同形只发 D/T；用户/消费方走 `/comfy/free` 亦不触达 3001（既有事实复核成立）。
- 产品闸状态＝用户 L0 已裁方向（2026-12-24 派发面四项之二明确列票）＝在场；零对外报文新增（路由 `/comfy/free`、`/comfy/interrupt` 现成，响应形制 `{}` 恒等）。
- 产品符合性确认＝验收格全机械可判（§③：循环成员静态直证＋HTTP 触达取证＋旗标消费取证三件）；关键例子见 §③。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指调查报告在册 FACT＋本仓现码现读）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

派发面四项之二（2026-12-24）：`split_gateway.py:4538/:4554` 只对 D_URL/T_URL 发，V_URL 3001 漏发复核成立——开一张票补齐。

1. `h_free`（`POST /comfy/free`，路由注册 `:6700`）：广播面 D_URL/T_URL → **D_URL/T_URL/V_URL**。
2. `h_interrupt`（`POST /comfy/interrupt`，路由注册 `:6701`）：广播面 D_URL/T_URL → **D_URL/T_URL/V_URL**。
3. **验收防假绿（本票核心）**：宿主 `/free` 只是置旗标（`ComfyUI/server.py:1294-1313` 现读在册），消费点在 `ComfyUI/main.py:435-447`——**执行完一个 prompt 之后**才 `unload_all_models()`。故「POST 发出且 200」不构成释放证据；验收须证明 **3001 侧旗标被消费且模型实际卸载**（证据面 §③-3：发 /free 后再提交一枚空 prompt，读 3001 console `N models unloaded.` / `Prompt executed` 后的卸载行，或进程 WS 回落读数）。`h_interrupt` 侧验收须证明 3001 收到 interrupt（宿主 `/interrupt` 立即生效语义与 /free 不同——施工轮现读 `ComfyUI/server.py` interrupt 处理确认生效时点后定取证面，禁套用 /free 的空 prompt 形制）。

### 缺口盘点（报告在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | `h_free`/`h_interrupt` 漏发 V_URL（§1.2） | **本票主修面**＝两循环加 V_URL |
| G-2 | 宿主 /free 仅置旗标、空闲不消费（§1.3） | **本票不修宿主**：验收以空 prompt 消费取证承认该语义；宿主侧立即消费改造另案（报告 §1.6-4） |
| G-3 | 3001 VAE 驻留契约（§1.4/§1.6-1） | **本票须登记副作用**：人工 `/comfy/free` 命中 3001 后，下次 VAE 解码重载税约 2-3 GB/数秒——这是人工干预的预期语义（用户显式发 free 即接受拆锚），**不**因此在本票内豁免 3001；但回执须一行登记该副作用，QA 验收时不得以「3001 WS 未回落」判红（拆锚后重载是预期） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`（`h_free` `:4538-4551`、`h_interrupt` `:4554-4566` 两函数体）——唯一生产代码写面。
- `tests/`（共写走 C1）：新增或滚更一册 `tests/selftest_hfree_vurl.py`（形制沿仓内 selftest 先例·施工轮现读 `tests/` 既有册定夹具形制）；若 `tests/selftest_comfy_split_parity.py` 或 `tests/selftest_termdom_rename.py` 有 `h_free`/`h_interrupt` 函数体哈希钉，随两函数体滚值滚更（施工轮现读定夺，滚值现算＋随修注沿册）。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-HFREE-VURL-20261224-1/`（真机取证件落位）。

**禁动面（零触碰清单·验收⑤对拍面）**：`_free` 本体（`:1779-1783`）、`_post`/`_get` 调用形制、`_HOT` 观察腿（`:4549-4550`）、路由注册（`:6700-6701`）、`_LEG_RECOVERY`（`:3631-3632`）、`_post_failure_unload`（`:3668`）、`_yield_reclaim`（`:5754`）、`ledger_watchdog.py`、`split_rules.py`、`condcache_purge_tool.py`、宿主源码、启动脚本、`docs/`、改名暂存半成品零触（`split_gateway.py` 现为暂存态 R，施工须在主理人排程的装载基线上进行——若排程基线仍为暂存态，施工席停手上报，禁在暂存态上叠改）。

### 2-1 `h_free` 改面（`:4538-4551`）

- 循环元组 `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`，顺序白纸：**V_URL 追加在末尾**（D/T 既有顺序与异常吞并语义恒等，3001 触达失败不影响前两腿）。
- 其余零触：`payload = await request.json()`（`:4539`）、`_post(base, "/free", payload)`（`:4542`）、`except: pass`（`:4543-4544`）、`_HOT` 清理腿（`:4549-4550`）、`return web.json_response({})`（`:4551`）字节恒等。

### 2-2 `h_interrupt` 改面（`:4554-4566`）

- 循环元组 `(D_URL, T_URL)` → `(D_URL, T_URL, V_URL)`，顺序白纸同 §②-1。
- 其余零触：`payload = {}` 初始化与 `can_read_body` 分支（`:4555-4560`）、`_post(base, "/interrupt", payload)`（`:4563`）、`except: pass`（`:4564-4565`）、`return web.json_response({})`（`:4566`）字节恒等。

### 2-3 自测规格（`tests/selftest_hfree_vurl.py`）

- 夹具形制：mock `_post` 记录 `(base, path, payload)` 调用序列；调用 `h_free`/`h_interrupt`（async 形制沿既有自测册的 aiohttp 测试夹具现读定夺）后断言：
  - ① `h_free` 调用集 `== {D_URL, T_URL, V_URL}`，path 恒 `/free`，payload 透传请求体；
  - ② `h_interrupt` 调用集 `== {D_URL, T_URL, V_URL}`，path 恒 `/interrupt`，无 body 时 payload 为 `{}`；
  - ③ 任一 base 的 `_post` 抛异常时其余两腿照发、响应仍 `{}`（异常隔离直证）；
  - ④ `h_free` 的 `_HOT` 清理腿仍执行（改前语义恒等直证）。
- 夹具零起真实 HTTP、零触真实宿主（纯函数面直证）；真机取证走 §③-3 施工回执件。

## ③ 验收标准（机械可判·QA 独立复跑）

1. **循环成员静态直证**：`grep -n "for base in" split_gateway.py` 中 `h_free` 与 `h_interrupt` 两处循环元组均含 `V_URL`，且顺序为 `(D_URL, T_URL, V_URL)`；`_free` 本体与 `_post` 调用形制零 diff。
2. **自测全绿**：`python tests/selftest_hfree_vurl.py` 全绿（§②-3 四格）；若滚更 parity/termdom 钉，相关册全绿且滚值与施工后现算值一致。
3. **真机旗标消费取证（防假绿核心·施工回执必附 `.scratch/TK-MAINT-HFREE-VURL-20261224-1/` 件）**：
   - 前置：3001 宿主在岗且已加载模型（现读 3001 console 有 `loaded completely` 行）；记录发 /free 前 3001 进程 WS 基线读数。
   - 步骤：向网关 `POST /comfy/free`（payload `{"unload_models": true, "free_memory": true}`）→ 向 3001 提交一枚空 prompt（最小合法图，施工轮现读宿主 prompt 提交形制定夺）→ 等 `Prompt executed`。
   - 通过线（**三选一证据面，须在回执中指明所用面**）：(a) 3001 console 出现 `N models unloaded.`（N>0）行；(b) 3001 进程 WS 在空 prompt 执行后较基线回落 ≥ 1 GB；(c) 宿主 `/object_info` 或等价读面显示模型已卸（施工轮现读定夺）。**仅「POST 返回 200」或「/free 请求发出」判红**。
   - 反例面：3001 断开（端口 down）时发 /comfy/free，D/T 腿仍触达、响应仍 `{}`（异常隔离真机面，取证可选·自测 ③ 为主证）。
4. **h_interrupt 真机触达取证**：向 3001 提交一枚长 prompt 后立即 `POST /comfy/interrupt`，现读 3001 console 出现 interrupt 生效行（施工轮现读宿主 interrupt 处理定行文面）或当前 prompt 被中断——取证件落 `.scratch/`；若宿主 interrupt 生效面无 console 行，施工席停手上报候裁，禁以「请求发出」判绿。
5. **禁动面对拍**：`git diff` 施工面只含 `split_gateway.py` 两函数体（`git diff -U0` 行数闭集：两处循环行＋其余零触）、`tests/` 新册/滚更册、`.collab/tickets/`、`.scratch/`；`_free`、路由注册、`_HOT` 腿零 diff。
6. **副作用登记**：回执含一行「3001 拆锚副作用」登记（§① G-3）——缺登记判回执不全。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- **启用条件**：装载基线确认（改名暂存态已收口或主理人明示在暂存基线上施工）后随网关正常重启生效——本票无开关面（广播面扩目是干预语义的纠正，非可调策略），灰度＝先在 3001 空闲窗口（无 V 腿作业在飞）发一次 /comfy/free 走 §③-3 取证，确认无副作用外溢后再宣告完成。
- **回滚判据**：真机取证出现「3001 收到 /free 但空 prompt 后模型未卸载且 WS 无回落」→ 判宿主旗标消费面异常，**不回滚代码**（循环扩目本身无害），转宿主侧另案并回执登记；出现「D/T 腿触达回归」→ 立即回滚两循环行（`git revert` 形制·主理人排程）。
- **通过判据**：§③-1/2/3/5 全绿＋§③-4 取证在册＋§③-6 登记在册。

## ⑤ 边界（不做清单）

- 不改宿主 `/free` 旗标语义、不改 `ComfyUI/main.py`/`server.py`；不给 /free 加「立即卸载」旁路。
- 不改成功尾释放腿（`run_generic_ab`/`run_generic_tsplit`/`_run_h3_three_leg`/`run_passthrough` 的 finally 均不发 /free——既有 HOTWIN 政策范畴）。
- 不改 `_free` 本体、不给 `_free` 加 V_URL 参数（本票只动两个 HTTP handler 的广播循环；`_post_failure_unload`/`_yield_reclaim` 的路由面另案）。
- 不改 3001 VAE 驻留契约（`--highvram`＋锚节点）；本票只扩大人工干预触达面，副作用登记不豁免。
- 不动 `ledger_watchdog.py`（看门狗内存巡检另票）。

## 回执落位

- 施工回执：`.collab/returns/engineer/`（RTN 件·四字段）；QA 独立验收签：`.collab/audits/`。
- 真机取证件：`.scratch/TK-MAINT-HFREE-VURL-20261224-1/`（console 摘录＋WS 读数＋/free/interrupt 响应）。

# 施工票：空 caption conditioning 缓存污染——命中侧防污染＋存量坏件清盘（维护·功能变更）

状态：**draft（裁定已落·排程候主理串行派发）**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-CONDCACHE-POISON-20261224-1`
- 票型：维护·功能变更（双面票：命中侧代码收紧＋存量清盘执行；两面写域分立、验收分列，施工可分两段——清盘段不依赖代码段）
- 起草席位／修票权席位：架构席 `memleak-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`c6e509c`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 现读核对（起草轮现读为准·调查报告行号漂移登记）：报告称 cond_cache 命中分叉 `:3185-3222`；现读（工作树）＝命中分叉 `:3199-3231`（`cond_cache_switch_face()` 门 `:3199`、`cond_cache_lookup(cfp)` `:3210`、命中判定 `set(hit) == set(refs)` `:3211`、`cache_hit = True` `:3222`）——漂移约 -14 行，施工以现读为准。`cond_cache_lookup` 现读 `:3095-3116`、`cond_cache_store` `:3119-3156`、`cond_fingerprint` 第六型现读 `split_rules.py:237-238`（`CONDCACHE_TEXT_KEYS` `:162`）。**关键现势（起草轮实跑直证）**：`data/comfy-split-leg/cache/cond_cache/index.json` 仍含 `e0d8c7215f43e47ae819ed88` 条目（`ts: 1797988657`＝2026-12-23 09:17 被命中刷新、`bytes: 81658324`），两件 `facade_cfp_e0d8c7215f43e47ae819ed88_{pos,neg}.safetensors` 各 40,829,162 B 仍在盘（mtime 2026-12-21 02:20）；`condcache_purge_tool.py` 已落盘（`POISON_FP_LIST` 点名、dry-run 默认）**但未 --apply**。`cond_cache.value: true`（`plugin_declaration.json:139-141`）——命中路仍在岗。
- 前置票：`TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1`（已施工验收·第六型 None 出口＋清理工具落盘）；本票＝该票存量清盘段**未执行**＋命中侧回溯缺口的收尾票（承继非重开：第六型本身零改）。
- **候裁点：零枚（用户 L0 已裁 2026-12-24·裁定原文见票尾 append）**：
  - C-1 清盘执行授权＝**授权 `--apply`，停态窗口执行**（网关停态或 `cond_cache` 开关关态——工具运维约束现读在册 `:49-50`）；实删由施工席在窗口内执行，架构席不代删。
  - C-2 命中侧收紧形制＝**甲（名单门）**：`cond_cache_lookup` 命中判定前增毒条目名单门（§②-1 方案甲）；方案乙删除。
- 候处置完成条件：无（裁定已落；两段可独立排程，顺序白纸：名单门先行、清盘后行）。
- 止痛归因声明：本票＝C 侧污染面收尾（报告 §2.4：空 caption conditioning 保温件可被跨作业命中、T 腿整段跳过）；上游 A 侧丢参根因属 A 侧另案（既有票 `TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1` 止痛归因声明在册），本票不预设其修复。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**双面**：(a) 代码面＝`cond_cache_lookup`（`:3095`）命中判定前增毒条目名单门（方案甲·已裁）；(b) 数据面＝既有工具 `condcache_purge_tool.py --apply` 在停态窗口内实删（清盘段·已授权）。两面独立可验、互不依赖。
  - ② 状态持有问＝名单门常量落 `split_gateway.py`（模块级 `CONDCACHE_POISON_FP` 闭集常量·与工具 `POISON_FP_LIST` 面值同值——**两处名单真源须在回执中声明对齐关系**，未来扩名单须双笔同改，禁单改其一）；清盘段零新状态面（工具现成·index 形制零改）。
  - ③ 失效归属问＝名单门失效（常量缺位/拼错）→ 回落现状（毒条目可命中）而非误杀正常条目（名单只点名 e0d8 一枚 fp）；清盘段失败（index 不可读/条目件缺位）→ 工具 rc=2 零删面、如实呈——失效方向均为「恢复现状」非「误删正常缓存」。
- 三域归属：插件代码域（`split_gateway.py` lookup 腿）＋运维数据面（缓存根存量清盘·一次性）＋测试域（`tests/` 滚更）；零 docs 域、零宿主源码域、零 `split_rules.py` 域（第六型零改）。
- 威胁实例背书＝事故实证（报告 §2.4）：命中件 `facade_cfp_e0d8c7215f43e47ae819ed88_{pos,neg}.safetensors` 指纹＝「caption=""、lyrics=""、seed 全 0」模板原值图，conditioning shape `[1, 623, 32768]`；`49658e31` legs=`[[D,1101],[B,3001]]`（无 T 腿）产物技术面全绿；起草轮现读直证毒条目 ts 被刷新至 2026-12-23 09:17（证明第六型落地后仍有作业命中该坏件——**第六型只挡新发 fp，不回溯既有索引**，`cond_cache_lookup` 只验键集＋文件存在）。
- 产品闸状态＝用户 L0 已裁方向（2026-12-24 派发面四项之三明确列票）＋裁定 append 两枚已拍（清盘授权 --apply 停态窗口 / 命中侧甲名单门）＝在场。
- 产品符合性确认＝验收格全机械可判（§③：lookup 名单门夹具直证＋清盘前后 index/文件清单对拍＋空 caption 图不可命中真机/夹具双证）；关键例子见 §③。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指调查报告在册 FACT＋既有票在册裁定＋本仓现码现读）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

派发面四项之三（2026-12-24）：空 caption conditioning 缓存污染（线 2 真凶）——`split_gateway.py:3185-3222` cond_cache 命中时 T 腿整段零提交，复用空 caption 模板指纹 `e0d8c7215f43e47ae819ed88` 的保温件（shape `[1,623,32768]`）。任务要求：开票前现读核对命中路是否仍在岗、与第六型 `None` 出口覆盖面是否重叠；票内区分「缓存键防污染」与「既有坏件清盘」两件事。

**现读核对结论（起草轮·写入票面作为规格前提）**：

1. **命中路仍在岗**：`cond_cache.value: true`（`plugin_declaration.json:139-141`），`run_generic_tsplit` 命中分叉 `:3199-3231` 现成，`cond_cache_lookup` `:3095` 仅验「索引在位＋keys 值文件存在」——**无任何文本键/指纹来源复核**。
2. **第六型覆盖面不回溯**：`cond_fingerprint` 第六型（`split_rules.py:237-238`）只在**新发**计算 fp 时对空文本键返回 `None` → 新空 caption 图 fp=None → lookup/store 天然跳过。**既有索引条目（e0d8）在第六型落地前已入库，fp 计算不再触碰该条目**——lookup 侧零复核，故 2026-12-23 09:17 仍被命中（ts 刷新直证）。两件事正交：第六型＝**防新毒件入库**；本票＝**封堵既有坏件命中＋清盘**。
3. **ditout/reflatent 与本票正交**：两开关均 `value: false`（`plugin_declaration.json:145-156`），注入器已摘除（`TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1` 已验收）；本票只触 cond_cache 载体一，零触载体二/三。

### 缺口盘点（报告在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | 既有毒条目 e0d8 仍在索引＋两件在盘、可被跨作业命中 | **本票主修面**＝清盘段（工具 --apply）＋命中侧名单门（方案甲·C-2） |
| G-2 | 新空 caption 图入库（第六型已挡） | **已修·零改**：`split_rules.py` 第六型在册，本票验收只做回归直证（§③-4） |
| G-3 | 上游 A 侧丢参根因 | **票外面**＝A 侧另案，本票＝C 侧收尾 |
| G-4 | 载体二 reflatent 同族空值指纹风险 | **首刀不随动**（既有票 YAGNI 裁定在册·开关 false） |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`（`cond_cache_lookup` `:3095-3116` 命中判定前名单门＋模块级名单常量）——代码段唯一生产代码写面。
- `gateway/plugins/comfy_split/condcache_purge_tool.py`（**只读执行·零改**：若 C-2 裁定名单扩目须同步工具 `POISON_FP_LIST`，那是名单扩目另票，本票零改工具）——清盘段只执行不改码。
- `data/comfy-split-leg/cache/cond_cache/`（清盘段数据面：`index.json` 摘行＋两件具名点删——**运行时数据面非代码面**，执行须 C-1 授权窗口；git 零触——该目录为运行时缓存面不在版本控制内，施工轮现读 `git status` 确认）。
- `tests/`（共写走 C1）：新增或滚更 `tests/selftest_condcache_lookup_poison.py`（名单门夹具）；`tests/selftest_termdom_rename.py`/`selftest_comfy_split_parity.py` 若有 `cond_cache_lookup` 函数体哈希钉，随改面滚更（施工轮现读定夺）。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-CONDCACHE-POISON-20261224-1/`（清盘前后清单取证）。

**禁动面（零触碰清单·验收⑤对拍面）**：`split_rules.py` 全族（第六型/`CONDCACHE_TEXT_KEYS`/`cond_fingerprint` 字节零触）、`cond_cache_store`（`:3119`）、`cond_cache_switch_face`（`:2898`）、命中分叉调用面（`:3199-3231` 除 lookup 本体外零触）、`condcache_purge_tool.py` 本体、`plugin_declaration.json`（开关现值零改）、`ledger_watchdog.py`、`docs/`、改名暂存半成品零触。

### 2-1 命中侧防污染（方案甲·C-2 裁定后施工）

- 模块级常量（落位＝`cond_cache_lookup` 定义上方邻域，沿本文件常量册形制）：`CONDCACHE_POISON_FP = frozenset({"e0d8c7215f43e47ae819ed88"})`——面值与 `condcache_purge_tool.py:44` `POISON_FP_LIST` 同值；常量旁注两行白纸：「命中侧纵深防御＝清盘外第二道门；名单扩目须工具 `POISON_FP_LIST` 双笔同改」。
- `cond_cache_lookup` 改面（`:3095-3116`）：函数入口 `if not fp: return None`（`:3101-3102`）之后增一行 `if fp in CONDCACHE_POISON_FP: return None`（归因 print 落 lookup 调用面或 lookup 内一行——白纸：**lookup 内一行 print** `[gateway] condcache lookup refused: poison fp=%s`，沿本文件 lookup 族归因先例；若 QA 认为 print 破坏 lookup 纯读语义，停手上报候裁，禁自改调用面）——命中判定（`:3103` 锁内）之前早退，**不刷新 ts、不写索引**（毒条目命中尝试零副作用直证）。
- 语义白纸三条（施工席不得现场改判）：
  - a. 名单门只判 fp 字面全等（`in` frozenset）——禁模式/前缀猜判（沿缺位不猜律）；
  - b. 名单门在锁外早退——零锁内新增临界区，`cond_cache_lookup` 其余逻辑（索引读、键集点验、ts 刷新）字节恒等；
  - c. 名单门与第六型正交：第六型挡「新发 fp=None」，名单门挡「既有毒 fp 命中」——两门独立，任一失效另一门仍在（失效方向见票头三问③）。

### 2-2 既有坏件清盘（执行段·C-1 授权后执行）

- 执行工具：既有 `gateway/plugins/comfy_split/condcache_purge_tool.py`（零改）——先 dry-run（默认）列待删清单 → 主理人/用户确认清单 → 窗口内 `--apply` 实删。
- 执行窗口白纸（工具运维约束现读 `:49-50`）：网关停态 **或** `cond_cache` 开关关态运行；窗口外执行判违例（工具启动时打印 `LOCK_ADVISORY`，回执须附该行摘录）。
- 清盘面白纸：`index.json` 摘 `e0d8c7215f43e47ae819ed88` 行（原子写 tmp＋os.replace·工具现成）＋具名点删 `facade_cfp_e0d8c7215f43e47ae819ed88_{pos,neg}.safetensors` 两件；其余条目字节恒等（工具 `select_poison` 面值全等筛·禁模式猜删）。
- 取证：执行前后 `index.json` 条目数与两件文件清单摘录落 `.scratch/TK-MAINT-CONDCACHE-POISON-20261224-1/`；dry-run 输出与 --apply 输出各存一份。
- 失败回退：`--apply` rc=2（index 不可读）→ 零删面、停手上报；部分删除（`kept` 非空）→ 回执如实登记、不得宣称清盘完成。

### 2-3 自测规格（`tests/selftest_condcache_lookup_poison.py`）

- 夹具：TMP 索引＋TMP 条目件（沿 `tests/selftest_condcache_purge_tool.py` 夹具形制现读定夺）：
  - ① 毒 fp 在索引且两件在盘 → `cond_cache_lookup("e0d8…")` 返回 `None`、索引 ts 未刷新、零写面；
  - ② 正常 fp 在索引且两件在盘 → 照常命中返回 keys、ts 刷新（零误伤直证）；
  - ③ 毒 fp 不在索引 → 返回 `None`（名单门与缺位同出·无副作用直证）；
  - ④ `CONDCACHE_POISON_FP` 面值与工具 `POISON_FP_LIST` 集合全等（双真源对齐直证·施工轮现读工具常量后定夹具 import 形制）。

## ③ 验收标准（机械可判·QA 独立复跑）

1. **名单门静态直证**（方案甲施工后）：`grep -n "CONDCACHE_POISON_FP" split_gateway.py` 命中常量定义与 lookup 早退两处；`cond_cache_lookup` 其余逻辑（锁内索引读/点验/ts 刷新）与改前逐行恒等（`git diff -U0` 对拍）。
2. **名单门夹具全绿**：`python tests/selftest_condcache_lookup_poison.py` 四格全绿（§②-3）；若滚更 parity/termdom 钉，相关册全绿。
3. **空 caption 图不可命中保温件（验收核心·双证）**：
   - 夹具证：`cond_cache_lookup("e0d8c7215f43e47ae819ed88")` 返回 `None`（§③-1/2）；
   - 真机/夹具证（任一）：(a) 提交 caption=""＋lyrics="" 图 → `cond_fingerprint` 返回 `None`（第六型回归直证）→ 命中分叉落现 tag 路、legs 含 `("T", …)` 行（T 腿实跑直证）；(b) 若 C-1 清盘已执行，index 中无 e0d8 行且两件文件缺位（`ls` 直证）——**两证缺一判红**（只清盘不加门则未来同族毒件可复发；只加门不清盘则毒件继续占盘且门外复核缺位）。
4. **第六型回归零误伤**：正常 caption（非空）图指纹照算非 None 且与改前同图指纹值恒等（`tests/selftest_termdom_rename.py` F 系格现成·QA 复跑绿）；`split_rules.py` `git diff` 零行。
5. **清盘段验收**（C-1 执行后）：dry-run 输出列出且仅列出 e0d8 一枚待删 fp；--apply 输出 `purged fp=e0d8…` 且 rc=0；执行后 index 条目数较前减 1、两件文件缺位、其余条目 keys 路径与字节数逐条恒等（前后清单对拍）；窗口合规证据（`LOCK_ADVISORY` 行摘录＋执行时网关/开关态声明）在回执在册。
6. **禁动面对拍**：`git diff --stat` 施工面只含 `split_gateway.py`（lookup 段＋常量）、`tests/` 新册/滚更册、`.collab/tickets/`、`.scratch/`；`split_rules.py`、`condcache_purge_tool.py`、`plugin_declaration.json`、`ledger_watchdog.py` 零 diff。
7. **候裁门**：C-2 未裁定方案甲时代码段判「不可施工」（只剩清盘段可排程）；C-1 未授权时清盘段判「不可执行」。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- **启用条件**：代码段随网关正常重启生效（名单门无开关面·常量闭集）；清盘段在授权窗口内一次性执行——**顺序白纸：名单门先行（代码段），清盘后行（数据段）**——先封命中门再删件，避免窗口外毒件被命中（ts 刷新直证的复发面）。
- **回滚判据**：名单门上线后正常 fp 命中率异常下降（命中日志/legs 面 T 腿出现率异常升高且非空 caption 图）→ 立即回滚 lookup 早退行（`git revert` 形制·主理人排程）；清盘段误删正常条目 → 条目件已删不可逆，**故 dry-run 清单经主理人确认是硬门**，确认缺位判执行违例。
- **通过判据**：§③-1/2/3/4/6 全绿＋（C-1 执行后）§③-5 全绿；两段独立验收、独立签件。

## ⑤ 边界（不做清单）

- 不改第六型与 `CONDCACHE_TEXT_KEYS`（`split_rules.py` 零触）；不扩文本键册（扩键另票）。
- 不改 `cond_cache_store`、不改命中分叉调用面、不改 `cond_cache` 开关现值（`true`）。
- 不改 `condcache_purge_tool.py` 本体（名单扩目另票双笔同改）。
- 不触载体二/三（`reflatent_cache`/`ditout_cache` 开关 false·注入器已摘除）；不触 `ledger_watchdog.py`。
- 不做「lookup 侧复算指纹来源」重构（名单门是纵深防御的最小形制；全量复算另案评估）。
- 不代删缓存件——清盘实删只在 C-1 授权窗口内由施工席执行，架构席零代劳。

## 回执落位

- 施工回执：`.collab/returns/engineer/`（RTN 件·四字段·代码段与清盘段分段回执）；QA 独立验收签：`.collab/audits/`。
- 清盘取证件：`.scratch/TK-MAINT-CONDCACHE-POISON-20261224-1/`（dry-run/--apply 输出＋前后 index/文件清单）。

---

## 裁定 append（用户 L0·2026-12-24·主理人转达）

> **缓存污染 C-1**：授权 `--apply`，停态窗口执行。
>
> **缓存污染 C-2**：甲（名单门）。
>
> **架构席修订落实**：票头候裁点清零——§②-1 名单门（方案甲）为代码段真源；§②-2 清盘段以授权窗口执行（网关停态或 `cond_cache` 开关关态·工具运维约束 `:49-50`），dry-run 清单经主理人确认仍为硬门（§④ 回滚判据在册）。候裁点清零。

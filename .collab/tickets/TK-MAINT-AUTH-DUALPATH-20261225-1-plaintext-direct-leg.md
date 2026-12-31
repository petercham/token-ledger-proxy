# 施工票：双接入方式兼容——恢复明文 key 直通腿，与现有指纹闸并存（维护）

状态：**draft**（开票轮＝只写票面＋设计件；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-AUTH-DUALPATH-20261225-1`
- 票型：维护（鉴权闸结构性缺口修复·恢复 12-11 KEYSYM ②枝甲整删的明文全量比对腿为兼容臂）
- 起草席位／修票权席位：架构席 `auth-dualpath-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`2d16c88`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-25）
- 设计件：`.collab/architect/设计-双接入兼容-明文key直通腿-20261225.md`（§三 裁决 1–6、§四 灰度判据、§五 射程、§六 挂账项——本票规格以设计件为真源，施工席按票施工，设计件与票面冲突时停手上报，禁现场裁量）
- 事实源：`.collab/evidence/AUTH-DUALPATH-INVEST-20261225.md`（入口×判定总表、LLM/MMD 逐跳 trace、根因定谳、历史回归、缺失落点）；用户裁定（2026-12-25 派单在册：指纹专服务于算力池架构 C 终端与集中网关通讯、明文 key 专服务于 WorkBuddy 这类 Agent 客户端直通、两种接入方式都要兼容）
- 前置票：`TK-MAINT-KEYGATE-20261222-1`（已施工入链·插件侧闸退役、鉴权收归内核顶闸·本票零复改插件侧）；`OPS-1211-KEYSYM`（指纹册一步切·历史事实）
- **拆分裁定：单票不拆**。理由：直通 loader、判定函数改写、静态锁滚更共享同一写面（`gateway/keyauth.py`）与同一验收面（`tests/selftest_auth_dualpath.py`＋`selftest_proxy.py` 滚更）；拆开则中间态「loader 已立、判定未接」或「判定已接、静态锁未滚」任一态都会在生产面留半截语义。单票一次闭合，依赖序＝先 loader 与缓存、后判定改写、再自测与滚更（施工席顺序自定·验收格闭集为准）。
- 候裁点：**零枚**（存储形制、判定落点、适用面边界、册面修复程序、安全钉、验收面六项均已由架构席在设计件定案）
- 候处置完成条件：无。
- 止痛归因声明：本票修的是「8080 顶闸只有指纹查集一条判定、明文 key 直通腿在 12-11 被整删无兼容臂」——不是指纹册面值问题（`cb34e937` 补册另挂账·§六.1）；验收以「直通命中放行＋指纹命中回归＋双腿未命中 401」为通过线，禁以「自测册全绿」单独判绿（须 §③-2 禁动面对拍＋§③-3 静态钉一并通过）。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`auth_ok_decide`（ka.py:271-288）改写为双腿析取（指纹腿先、直通腿后）；新增 `load_direct_keys`／`direct_key_ring`／`_direct_key_hit` 三函数；`cp.py` 两处顶闸（:2690、:3012-3015）接线零改。
  - ② 状态持有问＝进程内内存 `DIRECT_KEYS_CACHE`／`DIRECT_KEYS_STATE`（mtime＋size 守卫·形制同 `KEYS_CACHE`）；写点＝直通册文件热读缓存；缺位/不可读 → `None` → 直通腿恒拒（fail-closed），指纹腿零受影响。
  - ③ 失效归属问＝直通腿异常（读文件、比对）→ 直通腿按拒处理、指纹腿判定继续；`direct_key_files` 缺键/空/不可读 → 直通腿恒拒；直通册脏行跳过；`auth_ok` 外层总 catch 零改。
- 三域归属：网关内核代码域（`gateway/keyauth.py` 一处＋`config.json.example` 模板）＋测试域（`tests/` 新册＋`selftest_proxy.py` 滚更）；零 docs 域、零插件域、零宿主域、零 `config.json` 机面域、零生产册域（`data/` 零写）。
- 威胁实例背书＝证据件 §3 根因定谳：8080 无直通腿（结构性）＋指纹册与全量 key 存储不同步（触发）；同一 key 经 WorkBuddy 走 LLM 能接通（指纹在册或直连 8787）、MMD `/comfy/*` 接不通（顶闸先行、指纹不在册即 401）。直通腿缺失使「补 key」只能走补指纹册这条路。
- 产品闸状态＝主理人派单在场（2026-12-25 架构席任务·含用户两条需求裁定：指纹服务算力池、明文服务 Agent 直通）；零对外报文新增（401 body 字节零改、拒行面零新增字段）。
- 产品符合性确认＝验收格全机械可判（§③-1 八格桩测＋§③-2 禁动面对拍＋§③-3 静态钉）。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表（claim-commitment-governance 技能 templates／claim-register.md）内主张（主张面全指在册证据件＋现码现读＋用户裁定）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。
- path_globs：`gateway/keyauth.py`、`config.json.example`、`tests/**`（含新增 `tests/selftest_auth_dualpath.py` 与滚更册 `tests/selftest_proxy.py`）、`.collab/tickets/**`、`.scratch/TK-MAINT-AUTH-DUALPATH-20261225-1/**`（租约段实例化字段·对齐 §② 写域：`gateway/keyauth.py` 单枚＋`config.json.example` 单枚＋`tests/**` 桶行＋`.collab/tickets/**`＋`.scratch/<票号>/**`·租约候主理排程后经 B2 lease-issuer 实例化·禁超目：`gateway/collector_proxy.py`／`gateway/plugins/**`／`config.json`／`data/**` 均不在目内）。

## ① 目标（需求面值全誊·裁定在册）

恢复明文 key 直通腿，与现有指纹闸并存（设计 §二 定案总表）：

1. **直通腿存储**：独立明文文件 `data/direct-keys.json`（`{"<raw key>": "<label>", ...}` 平铺·`_usage` 载体同款纪律），经新增 config 键 `direct_key_files`（list）挂载；`data/` 已在 `.gitignore:5` 排除（设计 §三.1）。
2. **判定改写**：`auth_ok_decide`（ka.py:271-288）改为双腿析取——指纹腿先（`fp in ring` 逐字保留）、直通腿后（逐枚 `hmac.compare_digest` 全比不短路）；`cp.py` 两处顶闸零改（设计 §三.2）。
3. **并集无分流**：两腿对所有入口无条件并集，不按 UA/IP/路径区分；`face_of` 与 `key_snapshot_source_ips` 归属归因面零动；`data/key-snapshot.json` 维持 0 枚（设计 §三.3）。
4. **册面程序**：`cb34e937` 补册程序入设计件 §三.4（机主手工）；**本票不含补册执行、不含生产直通腿启用**（设计 §六.1–.2 挂账）。
5. **安全钉**：明文文件禁入 git、日志/台账零明文、失败统一 401（不泄露拒腿）（设计 §三.5）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/keyauth.py`：
  1. 新增 `load_direct_keys(path)`：顶层须为 dict；`_usage` 跳过；键须为非空字符串（`strip()` 后非空）、值须为非空字符串 label（`label.strip()` 后判空，同 `load_keybook` :215 形制），否则跳行不抛；不可读/顶层非 dict → `None`；读文件异常面点名 `except (OSError, ValueError)`（`ValueError` 含 JSON 语法损坏 `json.JSONDecodeError`，同 `load_keybook` :204）。**不做长度/前缀校验**（key 形制由发行方决定，禁猜 `sk-` 等前缀）。**重复键后写覆盖**：JSON 对象重复键由 `json.load` 静默后写覆盖（先写丢弃、后写生效），逐行赋值即此语义——禁另立拒绝/报错分支。
  2. 新增 `direct_key_ring(cfg)`：形制同 `key_ring`（ka.py:221-255）——按 `direct_key_files` 并集、mtime＋size 守卫缓存（`DIRECT_KEYS_CACHE`／`DIRECT_KEYS_STATE` 两模块变量）；无可读册 → `None`；有册但无可用行 → 空 dict；状态行只报 `ok`/`empty`/`none` 计数，**禁打印任何 key 值**。**非 list 型守卫**：读 `direct_key_files` 时先判 `isinstance(..., list)`，非 list 型（字符串/数字/dict）→ 视为缺位 → 返回 `None`、直通腿恒拒、不抛（禁沿 `key_ring` 现行 `tuple(cfg.get(...) or ())` 形制把字符串拆成逐字符路径）。
  3. 新增 `_direct_key_hit(raw, cfg)`：读 `direct_key_ring(cfg)`；`None`/空 → `False`；逐枚 `hmac.compare_digest(raw.encode("utf-8", "surrogateescape"), cand.encode("utf-8", "surrogateescape"))`——**逐枚全比不短路**（先算 `m` 再 `hit = hit or m`，循环内零 `return`）；异常 → 由 `auth_ok_decide` 的 `try/except` 兜为直通腿拒。
  4. 改写 `auth_ok_decide`（ka.py:271-288）：**现行 `if not ring: return False` 早退行删除（B1·甲形钉死）**——早退行在 `raw_key` 提取之前，保留则指纹册缺位时直通腿恒不可达；删除后两腿各自判空：指纹腿 `if ring and fp in ring: return True`（`ring` 为 `None`/空 dict 时判 False、继续判直通腿），直通腿在后（`try: return _direct_key_hit(raw, cfg) except Exception: return False`）；`raw` 空 → `False` 保留在两腿之前（空头两腿皆拒，与现行一致）。**禁保留早退行、禁采乙形**（保留早退＋登记「指纹册缺位 ⇒ 直通腿亦拒」——乙形未采）。伪码与设计 §三.2 逐字一致。
  5. 头 docstring 的册形制迁移段（ka.py:14-22）补直通腿登记（与 KEYSYM 枝甲段并列，禁改写历史段）；新增段须登记时序面（直通腿全比循环与册规模成正比、与命中位置无关·设计 §三.2）。
- `config.json.example`：登记 `direct_key_files` 模板键（路径示例 `["data/direct-keys.json"]` only，禁真实 key 值）。
- `tests/`（共写走 C1）：新增 `tests/selftest_auth_dualpath.py`（§③-1 十一格）；`tests/selftest_proxy.py` 按 §③-3 滚更清单改钉（按读面分列：读 `keyauth.py` 的针必红、读 `collector_proxy.py` 的针零红）。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-AUTH-DUALPATH-20261225-1/`（临时工作物落位·若施工席自跑取证）。

**禁动面（零触碰清单·验收 §③-2 对拍面）**：`gateway/collector_proxy.py` 全文（两处顶闸、别名绑定 `_auth_ok`/`_auth_ok_decide`、`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`/`_AUTH_401_BODY`、`_basic_key_view` 零改）；`gateway/plugins/comfy_split/split_gateway.py` 全文；`gateway/keyauth.py` 的 `raw_key`/`key_identity`/`key_tag`/`face_of`/`snapshot_labels`/`load_keybook`/`key_ring`/`auth_ok`/`fp_of`/`fp_tool_leg` 零改；`config.json` 机面文件（施工席不写 `direct_key_files`、不写任何册文件）；`data/auth-keys.json`/`data/key-snapshot.json`/`data/comfy-split-leg/gateway_keys.json`（生产册零写）；8787 Basalt 侧全仓；`docs/`；宿主 ComfyUI 源码。

### 2-1 直通腿存储与 loader（设计 §三.1）

- 册形平铺 `{"<raw key>": "<label>"}`；`_usage` 载体跳过；脏行（键空/值空/非字符串）跳过不抛；顶层非 dict／不可读 → `None`；异常面点名 `except (OSError, ValueError)`（含 JSON 语法损坏）；重复键后写覆盖（先写丢弃）。
- `direct_key_ring` mtime＋size 守卫热读，换代语义与 `key_ring` 一致（改文件即生效、零重启）；`DIRECT_KEYS_STATE` 状态行 transitions only、只报计数、零 key 值；读 `direct_key_files` 先判 `isinstance(..., list)`，非 list 型 → 视为缺位 → `None`（不抛）。
- fail-closed：`direct_key_files` 缺键/空 list/路径不可读/顶层非 dict/非 list 型/JSON 语法损坏 → `None` → 直通腿恒拒（不影响指纹腿）；直通册无可用行 → 空 dict → 恒拒。

### 2-2 判定改写（设计 §三.2）

- 双腿析取顺序：指纹腿先（逐字保留 `fp` 律行，命中行改 `if ring and fp in ring: return True`）、直通腿后；`raw` 空恒拒。**现行 `if not ring: return False` 早退行删除（B1·甲形钉死）**：删除后两腿各自判空——指纹册缺位时指纹腿判 False、直通腿独立放行（§③-1.9）；直通册缺位时指纹腿独立放行（§③-1.10）。禁保留早退行、禁采乙形。
- 取头与前缀零新分支：吃同一 `raw_key` 视图（Authorization 优先、Bearer 大小写不敏感剥离、x-api-key 次之）与 `_basic_key_view`（Basic→x-api-key 视图）；直通腿对 Basic 视图同样生效。Basic 钉调用链：`_basic_key_view`（cp.py:2689／3011 实调）→ `_auth_ok`（cp.py:99 别名 `_keyauth.auth_ok`）→ `auth_ok_decide`。
- 常量时间比对：逐枚 `hmac.compare_digest`，utf-8/surrogateescape 字节面；全比不短路（循环内零 `return`、先算 `m` 再或；三项静态钉见 §③-1.7）。
- **两册禁重复登记＝程序约定、非代码钉（B4）**：指纹册与直通册禁登记同一 key 系机主程序纪律——独立 loader、指纹册只存哈希、直通册只存明文，运行时无代码面可检测同一性；施工席禁宣称「代码级防重」。若后续裁定代码钉，须另行裁决另立票。
- `key_identity` 归因零改：直通命中仍只发 `sha256(raw)[:8]` 指纹；直通册 label 不进归因面（禁施工席扩 `key_identity`）。
- 时序面登记：直通腿全比循环与册规模成正比、与命中位置无关；指纹腿 O(1) 查集零变；401 拒行全量审计在册（设计 §三.2）。

### 2-3 并集与快照面（设计 §三.3）

- 两腿对所有入口无条件并集：`auth_ok_decide` 内零 UA/IP/路径条件分支（禁 `face_of` 接入判定）。
- `data/key-snapshot.json` 维持 0 枚；`key_snapshot_source_ips` 归属归因面零动；`snapshot_labels` 单用途负锁（ka.py:141-166）零动。

### 2-4 安全钉（设计 §三.5）

- `data/direct-keys.json` 落 `data/` 域（`.gitignore:5` 已排除）；施工席落地后跑 `git check-ignore -v data/direct-keys.json` 复核钉死（§③-3 静态钉）。
- 日志/台账/拒行零明文：状态行只报计数；`_direct_key_hit`/`auth_ok_decide` 禁 `print` 任何 raw/candidate 值。
- 失败统一 401：`_AUTH_401_BODY` 字节零改、同一 `WWW-Authenticate` 头；拒行面不写 `leg` 字段（不泄露拒腿）。

## ③ 验收格（机械可判·禁以「改门控凑绿」验收）

### ③-1 新自测十一格（`tests/selftest_auth_dualpath.py`·夹具形制沿 `selftest_proxy.py` 的 tmp 册注入（`write_keybook` 先例）＋ `keyauth` 直调先例（`selftest_proxy.py:3084` 起）；夹具 key 一律测试假 key `test-direct-*` 形制、「no real key material」；tmp 配置注入 `direct_key_files` 指向 tmp 直通册，**禁写生产册**；原八格＋B1 两枚册缺位格（.9/.10）＋B5a 顶闸 placement 格（.11），B5b/B5c 并入 .1/.5）

1. **直通命中（三种头形制）**：tmp 直通册含假 key；`Authorization: Bearer <key>` → 命中；`x-api-key: <key>` → 命中；Basic 视图 → 命中。**Basic 钉调用链（B5b 钉死）**：先以 `base64` 构造 `Authorization: Basic <b64(user:pass)>`（key 置密码字段，沿 cp.py:1563 `key = pw if pw else user` 形制），调 `collector_proxy._basic_key_view(headers)` 得改写视图（`x-api-key` 视图），再以该视图调 `keyauth.auth_ok_decide(view, cfg)` 断言命中——**禁**手工构造 `x-api-key` 视图冒充 Basic 钉（须经 `_basic_key_view` 实调）；顶闸实调链：`_basic_key_view`（cp.py:2689／3011）→ `_auth_ok`（cp.py:99 别名 `_keyauth.auth_ok`）→ `auth_ok_decide`。
2. **直通未命中 401**：直通册在位、请求 key 不在册且指纹不在 ring → 401 字节钉死。
3. **指纹命中回归**：指纹册在位、直通册缺位（`direct_key_files` 缺键）→ 指纹 key 命中（直通腿 fail-closed 不影响指纹腿）。
4. **双腿皆未命中 401**：两册皆在位、请求 key 两腿皆无 → 401。
5. **存储缺位 fail-closed**：`direct_key_files` 缺键／路径不可读／顶层非 dict／**非 list 型**（字符串值）／**JSON 语法损坏**（`json.load` 抛 `ValueError`，B5c）→ 直通腿恒拒、指纹腿零受影响；直通册存在但无可用行 → 同上。
6. **热读换代**：改 tmp 直通册文件（mtime 变化）→ 新 key 命中、旧 key 401，零重启。
7. **常量时间比对静态钉**：grep `hmac.compare_digest` 在 `gateway/keyauth.py` 的计数 ≥1 且全部调用点同行/相邻行带 `.encode("utf-8"`（沿 `selftest_proxy.py:2270-2286` 的 P0-fix 静态钉形制）；直通腿循环不短路——三项静态钉（B2）：①`_direct_key_hit` 函数体内 `break` 计数为 0（`_fn_span` 函数级缩进段形制，selftest_proxy.py:2724-2729）；②`compare_digest` 调用点位于 `for` 循环体内（`_ast_fn` 形制：`ast.parse`＋`FunctionDef`＋`ast.dump`，遍历 `For` 节点确认调用在 `For` 体内，selftest_proxy.py:3066-3074）；③循环内零 `return`（逐枚全比源码序钉）。
8. **无明文回显断言**：自测报告（stdout）与拒行/状态行中不含夹具明文 key 全串——断言实现形制为夹具 key 全串 `in` stdout 的否定断言（`fixture_key not in captured_stdout`，及 stderr／报告面同口径：`fixture_key not in captured_stderr`、`fixture_key not in report_text`）；`git check-ignore -v data/direct-keys.json` 命中。夹具 key 形制 `test-direct-*` 与真实 key 形制区分（前缀在册）。
9. **指纹册缺位＋直通命中放行（B1·甲形对应格）**：指纹册缺位（`auth_key_files` 指向不可读路径或空册，`key_ring` → `None`/空 dict）、直通册在位含假 key → 直通 key 命中放行（删除 `if not ring` 早退后的对称语义）。
10. **直通册缺位＋指纹命中回归（B1 对称格）**：指纹册在位、直通册缺位（`direct_key_files` 缺键）→ 指纹 key 命中放行（`auth_ok_decide` 直调钉死两腿独立性：直通腿 `None` 恒拒不影响指纹腿）。
11. **顶闸在分流前回归钉（B5a·八格主干为 `keyauth` 直调面，本格承载 placement 钉，不挂账 §③-4）**：以 tmp 配置启子进程（沿 `selftest_proxy.py` 活体夹具形制），无 key POST `/v1/chat/completions` 与 POST `/comfy/*` 均 401 字节钉死（顶闸在 `_gate_query` 分流之前、两入口先过闸）；§③-4 真机格只复验重启后同面，不替代本格。

### ③-2 禁动面对拍

`git diff` 对拍禁动面清单：`gateway/collector_proxy.py` 全文零改、`gateway/plugins/comfy_split/split_gateway.py` 全文零改、`gateway/keyauth.py` 的 `raw_key`/`key_identity`/`key_tag`/`face_of`/`snapshot_labels`/`load_keybook`/`key_ring`/`auth_ok`/`fp_of`/`fp_tool_leg` 零改、`config.json` 零改、生产册零写。

### ③-3 既有册滚更清单（施工必然变红·逐针改钉并具名登记·禁静默删·按读面分列：读 `keyauth.py` 的针必红、读 `collector_proxy.py` 的针零红——`digest` 针读 cp.py、直通腿落 `keyauth.py`、不影响其计数，禁笼统写「四针改钉」）

| 册 | 钉位 | 读面 | 变红原因 | 滚更形制 |
|---|---|---|---|---|
| `tests/selftest_proxy.py` | `:2211-2257` INTK-0081 静态锁 `digest == 0` | `collector_proxy.py`（`_asrc`） | 直通腿 `compare_digest` 落 `keyauth.py`，cp.py 计数零变 | **预期零红**；如新增 `keyauth.py` 侧 `compare_digest ≥1` 分件针，须具名登记为「新增分件针」而非「改针」（只加不弱化） |
| `tests/selftest_proxy.py` | `:2270-2286` P0-fix 静态钉（调用点 encode 相邻性） | `collector_proxy.py`（`_asrc`） | 直通腿在 `keyauth.py`，cp.py 调用点集合零变 | **预期零红**；施工席复跑确认（原清单漏列，本订正补列闭清单完整性） |
| `tests/selftest_proxy.py` | `:2715-2780` keyauth ④-3 锁 `cd_pair == 0` | `keyauth.py`＋`collector_proxy.py` 求和 | `keyauth.py` 引入 `compare_digest(` → 求和必红 | `cd_pair` 拆为两针：`collector_proxy` 侧 `compare_digest(` 计数仍 0；`keyauth` 侧 ≥1 |
| `tests/selftest_proxy.py` | `:2715-2780` `fplaw_surrogate == 2`／`decide_membership == 1`／`decide_fp_ring == 2` | `keyauth.py` | `return fp in ring` 行删除 → `decide_membership` 必红；`fplaw_surrogate`／`decide_fp_ring` 伪码保留 → 预期仍 2 | `decide_membership` 针改为指纹腿命中行 `if ring and fp in ring:` 计数 1；`fplaw_surrogate`／`decide_fp_ring` 施工席现读复核计数（预期 2，禁猜） |
| `tests/selftest_proxy.py` | `:3080` keydist ③-4 AST 零差锁（`auth_ok`／`auth_ok_decide`／`key_ring` vs ANCHOR `1cc01e2`） | `keyauth.py`（现读 vs `git show 1cc01e2`） | `auth_ok_decide` 改写 → AST 不再相等 | 该锁语义是「KEYPULL 未动 auth 链」——直通腿施工后此锁须**整条退役或改锚**（改锚到本票施工基线 commit），并在回执具名登记退役理由与新锚语义变化（原「KEYPULL 未动 auth 链」→新「直通腿施工后未再动 auth 链」）；**禁静默删** |
| `tests/selftest_proxy.py` | `:2695-2713` 四态行为锁 | 活体子进程（`auth_key_files` 注入、直通册缺位） | 夹具注入未变；直通册缺位时四态行为逐字不变（甲形删除早退后指纹腿语义等价） | 预期零红（`direct_key_files` 缺位 → 直通腿 fail-closed）；施工席复跑确认 |
| `tests/selftest_termdom_rename.py` | T-5「auth 零扰动」等鉴权钉 | 插件侧 | 顶闸接线零改、默认态（无直通册）行为不变 | 预期零红；施工席复跑确认 |
| `tests/selftest_keybook_tool.py` | `--fp` 工具腿 | `fp_tool_leg` | `fp_tool_leg` 零改 | 预期零红 |

### ③-4 重启与真机格（施工后由 QA/真机席执行·架构席不自验）

- **8080 需重启装载**（顶闸是内核本体代码、`ka.py` 函数体改写、非插件静态 import；`key_ring` 的 mtime 热读只管册文件、不管代码）。施工席回执须登记「重启 8080 后装载」；QA 验收在重启后复跑。
- 真机格（停机窗口排程允许时）：直通假 key（仅限验收夹具 key、禁生产 key）经 `POST /v1/chat/completions` 与 `POST /comfy/*` 两入口均过 8080 顶闸（通过线＝过顶闸、非 8787 接受——8787 仍认单 key，见设计 §四回滚判据注）；指纹 key 回归仍通；无 key 401 字节钉死。
- 本票不含宿主（1101/2001/3001）启停。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度阶段：**本票无灰度开关**（直通册缺位时判定逐字等同现行指纹闸·fail-closed 退路天然成立；启用直通腿＝机主手工写 `data/direct-keys.json`＋`config.json` 键，两步都可独立撤销：删键即退役直通腿零重启、删文件即 fail-closed）。
- 上线判据：§③-1 十一格全绿＋§③-2 禁动面对拍零红＋§③-3 滚更后 `selftest_proxy.py` 全绿、`selftest_termdom_rename.py`／`selftest_keybook_tool.py` 复跑零红 → 可入链；§③-4 重启后真机格全绿 → 验收签。
- 回滚判据：任何 §③ 格红、或真机格出现直通命中后上游 401/502（直通腿放行但上游 key 不匹配——既有双闸事实，非本票引入；真机格通过线＝过 8080 顶闸）→ 回滚本票 commit、回落现行指纹闸（判定改写与直通 loader 同票同 commit、整体回滚，禁只回滚一半）。

## ⑤ 回执与收口

- 施工席回流件落 `.collab/returns/engineer/`（形制沿既有 RTN 册）；QA 独立验收签落 `.collab/audits/`（架构席不自审）。
- 回执收口并笔：回执收口并笔。放行登记落位：票面尾段 append。

## 修订记录

- 2026-12-25 开票（架构席 `auth-dualpath-arch`）：设计件与票面初版落盘；ANCHOR `2d16c88`；零施工零 commit。
- 2026-12-25 修票（架构席 `auth-dualpath-arch-revise`）：闭合审计必补 B1–B7——B1 §②.4 甲形钉死删 `if not ring` 早退＋八格扩十一格（.9/.10 册缺位格）；B2 §③-1.7 三项静态钉（`break` 计数 0＋`for` 体内 AST 钉＋循环内零 `return`）；B3 §②.1／§②.3 loader 守卫（非 list 型 `isinstance`、空 label `strip()` 判空、重复键后写覆盖、`except (OSError, ValueError)`）；B4 §②.2 两册禁重复登记登记为程序约定、非代码钉；B5 §③-1.1 Basic 调用链、§③-1.5 JSON 语法损坏格、§③-1.11 顶闸 placement 钉（不挂账 §③-4）；B6 票头 `path_globs` 实例化字段；B7 §③-1.8 夹具全串 `in` stdout 否定断言形制；另吸收审计 INTK-0081 订正：§③-3 按读面分列（`digest`/P0-fix 读 cp.py 零红、`cd_pair`/`decide_membership`/③-4 读 `keyauth.py` 必红）。只改设计＋票两件、零施工零 commit。

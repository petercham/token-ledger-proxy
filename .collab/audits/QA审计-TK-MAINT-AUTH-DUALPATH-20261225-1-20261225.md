# QA 审计：TK-MAINT-AUTH-DUALPATH-20261225-1 双接入兼容（明文 key 直通腿）设计件＋施工票

- 审计席：auth-dualpath-audit（只审不施工·全程只读·零发请求·零进程操作·零 key 值使用·零改代码/设计/票/config/data）
- 审计对象：
  1. 设计：`.collab/architect/设计-双接入兼容-明文key直通腿-20261225.md`（36,002 B）
  2. 票：`.collab/tickets/TK-MAINT-AUTH-DUALPATH-20261225-1-plaintext-direct-leg.md`（17,539 B，draft）
  3. 证据件：`.collab/evidence/AUTH-DUALPATH-INVEST-20261225.md`（19,305 B）
- 现读锚：HEAD `2d16c88`（`git log` 实测，与两件 ANCHOR 一致）；工作区审计前状态＝未跟踪文件在册（设计/票/证据均未提交，与 draft 态一致）
- 审计方式：逐项现读 `gateway/keyauth.py` 全文（311 行）、`gateway/collector_proxy.py` 顶闸/取头/401 面、插件 `split_gateway.py`、三册滚更钉位、config 两件与册面计数（只读指纹/计数，零明文打印）；③-4 AST 锁以 `git show 1cc01e2:gateway/keyauth.py` 实算复核；`.gitignore` 以 `git check-ignore -v` 实测。**未在审计中读取或输出任何明文 key 值**（全程只报指纹、行号、计数）。

## 结论：带条件通过（B1–B7 施工前必补闭合后方可施工；无退回级缺陷）

设计六项裁决经现读复核**总体属实**，落点、零改面声明、滚更清单方向正确。条件来自两处真实歧义（伪码与票面顺序冲突、fail-closed 语义未钉到可实现粒度）与几处验收钉缺口——均为施工前可订正的票面/设计面问题，不触及裁决本身。

## 逐项复核结果

### 一、判定改写正确性——属实（两处必补：B1、B2）

1. `auth_ok_decide` 现读 `keyauth.py:271-288` 与设计 §一.1 转述逐字一致：`ring = key_ring(cfg)` → `if not ring: return False` → `raw = raw_key(headers)` → `if not raw: return False` → `fp = hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]` → `return fp in ring`。**单点唯一判定成立**。
2. 取头面现读一致：`raw_key`（:39-50）Authorization 优先、Bearer 前缀 `raw[:7].lower() == "bearer "` 大小写不敏感剥离、x-api-key 次之；`_basic_key_view`（cp.py:1538-1571）Basic 解码为 `x-api-key` 视图、非可解码时原样回退——设计「零新取头分支、直通腿吃同一 `raw`」可实现且与现行一致。顶闸两处现读：do_POST `cp.py:2690`、do_GET `cp.py:3012-3015`，均在 `_gate_query` 分流（:2719）与闸后路由臂（:3032 起）之前；`_auth_ok = _keyauth.auth_ok`（cp.py:99）；`_AUTH_401_BODY`（:1500）与 `WWW-Authenticate: Basic realm="gateway"`（:2708、:3023）字节在册。方法面 grep 零命中 `do_PUT/do_DELETE/do_HEAD/do_PATCH/do_OPTIONS`，与设计 §一.1 一致。
3. **必补 B1（顺序歧义·中）**：设计 §三.2 伪码（:102-116）先取 `ring`、`raw`，指纹命中 `return True`，否则 `try: return _direct_key_hit(raw, cfg)`；票 §②.4（:49）同。**但两件均未明示现行 `if not ring: return False` 早退行如何处置**。现行形制在 ring 为空/None 时**先于** `raw_key` 提取直接拒——若施工席按伪码把空环早退保留在前，直通腿在指纹册缺位时恒不可达（直通册有 key 也 401），与设计 §三.1「直通腿 fail-closed 不影响指纹腿」的对称表述（指纹册缺位时直通腿应独立放行？）以及 §四「直通册缺位时判定逐字等同现行指纹闸」互为镜像——票面须钉死二选一：**（甲）删除 `if not ring` 早退，改指纹腿为 `if ring and fp in ring: return True`（伪码已是此形）**，或 **（乙）保留早退并登记「指纹册缺位 ⇒ 直通腿亦拒」**。审计倾向（甲）——伪码已写此形，且与 `key_identity` 的 `if ring:` 守卫同款；但无论取哪一形，须在票 §②.4 与设计 §三.2 同步钉死并加一条对应八格（见 B5）。现行 dry-run 实测（只读调用）：ring 空时 `auth_ok_decide` 恒 `False`，含带头情形——早退行为属实。
4. **必补 B2（时序面钉的静态化·中）**：设计 §三.2 钉死「逐枚全比不短路、先算 `m` 再 `hit = hit or m`、循环内零 `return`」，方向正确（`any()` 短路与 `or` 短路均泄命中位置）。但票 §③-1.7 的静态钉只写「循环内零 `return`」——**零 `return` 不等于全比**：`if m: break` 或 `if hit: continue` 亦可绕过该钉。须补钉：`_direct_key_hit` 函数体内出现 `break` 计数为 0，且 compare_digest 调用点位于 `for` 循环体内（AST 或源码序钉）。同时现行 keyauth.py 内 `compare_digest(` 计数为 0（grep 实测：`_ksrc.count("compare_digest(")` 针当前依赖此值），新腿引入后 §三.6 拆针方案可实现。
5. 空头/缺头/非 UTF-8 面：`raw_key` 对缺头返回 `""`，`if not raw: return False` 在两腿前拦截，与现行一致；非 UTF-8 头字节在 `raw.encode("utf-8", "surrogateescape")` 面不抛（闸面律在册），直通腿比对须同 encode——票 §②.2 已钉，属实。直通命中后归因：`key_identity`（:53-96）零改时只发 `sha256(raw)[:8]`，直通册 label 不进归因——设计 §三.1/§三.2 钉死，属实；但须注意 `key_identity` 的 `ring.get(fp)` 仍只查指纹环，直通命中请求在台账行 `key` 字段回落 `key_labels` 或 fp 本身，设计已声明「形制完全相同」，属实。

### 二、存储与热读——基本属实（必补 B3、B4）

1. `.gitignore` 实测：`.gitignore:4` `config.json`、`:5` `data/`；`git check-ignore -v` 对 `data/auth-keys.json`、`data/key-snapshot.json`、`config.json`、`data/direct-keys.json` **四件全部命中**——设计 §三.1/§三.5 排除声明属实。现读 config：`auth_key_files=["data/auth-keys.json"]`、`direct_key_files` 缺位（两件 config.example 与机面 config 均零命中，grep 实测）；册面计数：`data/auth-keys.json` 共 10 键含 `_usage`、指纹 9 枚；`data/key-snapshot.json` 仅 `_usage`（0 枚）；`key_labels` 4 枚；`key_snapshot_source_ips` 1 枚——与设计 §三/证据件计数一致。
2. **必补 B3（fail-closed 语义未钉到可实现粒度·中）**：设计 §三.1 与票 §②.1 对 `direct_key_files` 的形制异常未逐字定义：**非 list 型值**（如字符串/数字）时 `tuple(cfg.get(...) or ())` 会把字符串拆成逐字符路径（`key_ring` 现行形制同病，`keyauth.py:228`）——须钉 `isinstance(..., list)` 守卫，否则字符串值会逐字符 `getmtime` 抛 OSError 被 `except OSError` 吞为 None，行为虽 fail-closed 但为偶然而非钉死；**空 label**：票 §②.1 只写「值须为非空字符串 label」，须明确 `label.strip()` 后判空（`load_keybook` :215 同款）；**重复键**：JSON 对象重复键由 `json.load` 静默后写覆盖——须登记「后写覆盖、先写丢弃」或断言拒绝，二选一钉死。另：`load_direct_keys` 读文件异常面须与 `load_keybook` 对齐 `except (OSError, ValueError)`（JSON 损坏抛 `json.JSONDecodeError` 亦为 `ValueError` 子类），票未点名 ValueError 面。
3. **必补 B4（两册禁重复登记无代码钉·低）**：设计 §三.4.4 钉「禁两册重复登记同一 key」，但现行 `load_keybook` 与新 `load_direct_keys` 是两条独立 loader，**无任何代码面可检测「同一 key 既在指纹册又在直通册」**（指纹册只存哈希、直通册只存明文，运行时无法比对同一性）。审计判定：此为**程序约定**而非代码钉——须在票 §六挂账或 §②.4 中显式登记「无代码断言、靠机主程序纪律」，禁施工席在回执中宣称已「代码级防重」。若架构席坚持代码钉，唯一可实现形制是 `direct_key_ring` 加载时对候选 key 计算 `fp_of` 并与指纹环求交、命中即跳行+状态行计数——但这会把指纹律引入直通 loader，属新增语义，须架构席另行裁决；本审计不擅自定案，只要求票面如实区分「程序约定」与「代码钉」。

### 三、零改面声明——属实（建议补 B6 租约字段）

1. 插件侧现读：`split_gateway.py:7491-7493` middlewares 仅 `profile_refresh_middleware`、`door_routing_middleware`；`_post`/`_get`（:1979-1987）唯一头 `Content-Type: application/json`——零闸属实。8787 `serve/handler.py` 本仓外不可达（审计环境 `/c/Work/LLM/Basalt/` 不存在），**本项以证据件 §1 现读采信、未独立复验**——审计如实申报此未复验面（证据件行号与设计 §一.4 一致，跨仓零改声明无代码面可查，风险可接受）。
2. 顶闸两处接线零改属实（`_auth_ok(authv, cfg)` 单点收口）。票写域（keyauth.py / config.json.example / tests/ / .collab/tickets/ / .scratch/）覆盖改动面且不漏 `config.json.example` 模板键与 tests 滚更册；`config.json` 机面与生产册零写声明与设计 §三.1 一致。**建议补 B6（低）**：票面尚无 `path_globs` 字段（全票 grep 零命中，仅 :43「写域（租约体例声明）」文字段）。既有票惯例（如 OPS-1211-KEYSYM drafts）以 `path_globs:` 字段落租约面；本票 draft 态「租约候主理排程后经 B2 lease-issuer 实例化」可解释缺位，但须在施工前由主理人/架构席补 `path_globs` 实例化字段（keyauth.py、config.json.example、tests/**、.collab/tickets/**、.scratch/**），否则 write-guard 租约段无法对齐写域。

### 四、滚更清单真实性——属实，四针必红实证（补：P0-fix 针亦须滚）

1. **INTK-0081 `digest == 0`**（selftest_proxy.py:2211-2257）：`_aneedles["digest"] = _asrc.count("hmac.compare_digest")`，读的是 `collector_proxy.py`（`_asrc`）。**现读订正**：此针读 cp.py 而非 keyauth.py——直通腿引入 compare_digest **不**在 cp.py，此针**预期零红**（设计 §三.6 表格称「compare_digest 从 0 变 ≥1」未区分读面，票 §③-3 拆针方案「cp.py 仍 0 ＋ keyauth ≥1」方向正确但与现行针的读面重复）。须在滚更清单中订正：`digest` 针本身零红；真正变红的是下面两针。票 §③-3 首行「针改：collector_proxy.py 内仍为 0（分件钉死）＋keyauth.py 内 ≥1」——若施工席照此新增 keyauth 侧针，属合法「只加不弱化」，但须具名登记为「新增分件针」而非「改针」。
2. **④-3 `cd_pair == 0`**（:2755、:2778）：`_ksrc.count("compare_digest(") + _asrc.count("compare_digest(")` —— keyauth.py 引入 compare_digest 后**必红**，拆为两针方案属实。另注：`fplaw_surrogate == 2`（:2738）针读 `sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]`，直通腿若复用同款 encode 拼写但非此全串（比对用 `.encode` 而非 sha256），计数不受影响；`decide_membership == 1`（:2740）针读 `return fp in ring`——设计伪码改为 `if ring and fp in ring: return True` 后此针**必红**，须改钉为 `if ring and fp in ring:` 计数 1，票 §③-3 已点名「现读定夺」，属实。`decide_fp_ring`（:2739）读 `fp = hashlib.sha256(...)` 赋值行，伪码保留此行则计数仍 2，须施工席现读确认（票已要求，属实）。
3. **③-4 AST 零差锁**（:3062-3082）：审计以 `git show 1cc01e2:gateway/keyauth.py` 实算——`auth_ok`、`auth_ok_decide`、`key_ring` 三函数 AST dump 与现行**全等（绿）**。`auth_ok_decide` 一改写即红，整条退役/改锚方案属实且必须具名登记，票 §③-3 已钉「禁静默删」——属实。改锚形制须注意：若改锚到本票施工基线 commit，则 `auth_ok_decide` 改写后的 AST 须与新锚相等，等于把锁变成「相对施工基线零差」——须在回执登记此语义变化（原锁语义是「KEYPULL 未动 auth 链」，新锚后语义是「直通腿施工后未再动 auth 链」），禁只改 commit 号不登记语义。
4. **四态行为锁**（:2695-2713）：夹具以 `auth_key_files` 注入、直通册缺位时预期零红——属实（前提是 B1 顺序钉死：若保留 `if not ring` 早退，四态锁的脏行负锁 `st4_dn == 401` 亦不受影响；但若按甲形删除早退，四态锁仍须零红——两种形制下该锁均应零红，施工席复跑确认即可）。**建议补（低，归入 B5）**：滚更清单漏列 `selftest_proxy.py:2270-2286` P0-fix 针——该针读 `_asrc`（cp.py）`hmac.compare_digest(` 调用点 encode 相邻性，当前真空为真；直通腿在 keyauth.py 不影响此针，预期零红，但清单未列须施工席复跑确认，审计建议在 §③-3 增一行「预期零红」以闭清单完整性。
5. `selftest_termdom_rename.py`：grep 鉴权相关断言仅 T-5 插件侧零 401 语义与 `fp_of` 夹具调用（:236、:3720）——顶闸接线零改、插件零闸不变，预期零红属实。`selftest_keybook_tool.py`：仅 `import keyauth as ka` 与 `keybook_tool`，`fp_tool_leg` 零改——预期零红属实。

### 五、验收线可执行性——八格基本可执行（必补 B5 三枚钉）

八格覆盖直通命中（Bearer/x-api-key/Basic）、未命中 401、指纹回归、双未命中、缺位 fail-closed、热读换代、常量时间静态钉、无明文回显——主干可执行。**必补 B5（中）**：
- （a）**顶闸在分流前回归钉**：八格全为 `keyauth` 直调面，无一条钉「顶闸先于路由分流」——若施工席误改 cp.py 接线或改 `auth_ok` 包装，八格全绿仍可漏。须补一格：以 tmp 配置启子进程（沿 selftest_proxy.py 活体夹具形制）验证无 key POST `/v1/chat/completions` 与 `/comfy/*` 均 401 字节钉死（或明确挂账至 §③-4 真机格并在票面注明「八格不含顶闸 placement 钉，placement 钉由 §③-4 真机格承载」——二选一，禁两边都空）。
- （b）**Basic 视图直通钉的取头路径**：八格.1 称「Basic 视图（`_basic_key_view` 改写后）→ 命中」，但 `_basic_key_view` 在 cp.py、八格若只直调 `auth_ok_decide` 须先手工构造视图——须钉夹具调用形态（直调 `_basic_key_view` 后再 `auth_ok_decide`），否则施工席可能以手工 x-api-key 视图冒充 Basic 钉。须在 §③-1.1 写明调用链。
- （c）**直通册 JSON 损坏钉**：八格.5 含「顶层非 dict」但未含「JSON 语法损坏（`json.load` 抛 ValueError）」——与 B3 的 ValueError 面同一缺口，须补格或并入 .5 枚举。
另：8080 需重启装载声明属实——`keyauth.py` 是内核本体代码（cp.py:92 `import keyauth as _keyauth`），Python 进程内不热重载，`key_ring` 的 mtime 热读只管册文件；票 §③-4 与设计 §三.6 一致。

### 六、安全与纪律——属实（建议补 B7 一枚）

1. 票与设计全文 grep 明文 key 形制（`sk-`、长 Bearer 串）仅命中「禁猜 `sk-` 等前缀」讨论句——**零真实明文值**，属实。补册程序 §三.4 钉「只进请求头/环境变量、禁落盘、席位不索取不接收」——可执行。日志零明文：状态行只报计数（设计 §三.1 例外钉）、拒行面零明文、401 字节零改——属实。**建议补 B7（低）**：设计 §三.5.3 要求自测断言「自测 stdout 报告中不含夹具明文 key 全串」，但八格.8 只写「自测报告（stdout）与拒行/状态行中不含夹具明文 key 全串」——须明确断言实现形制（夹具 key 全串 `in` stdout 的否定断言），并注明夹具 key 形制 `test-direct-*` 与真实 key 形制区分（现行 `KEY_WRONG` 先例在册）。另：直通册文件在 `data/` 域内但 `data/` 亦含台账等运行时文件——设计已声明「备份面单点可控」理由，审计采信，不另立条件。

### 七、射程与挂账——属实

射程（闸腿判定改写＋loader＋自测＋滚更）未越界：补册执行、生产直通腿启用、8080 启停、8787 改动均在 §六挂账且票 §①.4/§② 声明零触。挂账清单（cb34e937 补册、生产启用、8080 重启、8787 双闸、直通 label 归因、③-4 退役、投递前对账槽行）完整；槽行申报「零引用 claim 登记表」经审计抽查（票/设计主张面全指证据件＋现码＋用户裁定）属实。**一处订正**：设计 §六.6 与票 §③-3 对 ③-4 退役的登记落点表述不一（设计写「须在施工回执具名登记」，票 §③-3 写「并在回执具名登记退役理由」）——实质一致，审计不立条件，施工席回执须同时含退役理由与新锚语义变化登记。

## 必补清单（施工前闭合，编号/落点/严重度）

| 编号 | 落点 | 内容 | 严重度 |
|---|---|---|---|
| B1 | 设计 §三.2 伪码（:102-116）＋票 §②.4（:49） | 钉死 `if not ring: return False` 早退的去留：甲形删早退改 `if ring and fp in ring: return True`（伪码已是此形）或乙形保留并登记「指纹册缺位⇒直通腿亦拒」；两件同步，并加一条对应八格（指纹册缺位＋直通册在位时直通命中/拒） | 中 |
| B2 | 票 §③-1.7（:92） | 常量时间静态钉补强：`_direct_key_hit` 内 `break` 计数为 0 且 compare_digest 调用点位于 `for` 循环体内（AST/源码序钉），防 `if m: break` 绕过「循环内零 return」 | 中 |
| B3 | 票 §②.1（:46）＋设计 §三.1（:95） | `direct_key_files` 非 list 型守卫（`isinstance`）、空 label 以 `strip()` 后判空、重复键后写覆盖登记；`load_direct_keys` 异常面点名 `except (OSError, ValueError)` 含 JSON 损坏 | 中 |
| B4 | 票 §②.4/§六＋设计 §三.4.4 | 两册禁重复登记如实登记为「程序约定、无代码断言」；若要代码钉须架构席另行裁决（不擅自定案） | 低 |
| B5 | 票 §③-1（:86-93） | 补三钉：(a) 顶闸在分流前回归（活体夹具或挂账 §③-4 并注明）；(b) Basic 钉写明 `_basic_key_view`→`auth_ok_decide` 调用链；(c) 直通册 JSON 语法损坏格 | 中 |
| B6 | 票头（:3 邻域） | 施工前补 `path_globs` 实例化字段（keyauth.py、config.json.example、tests/**、.collab/tickets/**、.scratch/**）对齐租约段 | 低 |
| B7 | 票 §③-1.8（:93） | 无明文回显断言写明实现形制（夹具全串 `in` stdout 否定断言）与 `test-direct-*` 夹具区分 | 低 |

另订正（不立条件，施工席现读时一并处理）：设计 §三.6 首行与票 §③-3 首行对 INTK-0081 `digest` 针的读面表述不精确——该针读 `collector_proxy.py`，直通腿不影响其计数，预期零红；新增 keyauth 侧针须登记为「新增分件针」而非「改针」。P0-fix 针（selftest_proxy.py:2270-2286）未列入滚更清单，预期零红，须复跑确认。

## 审计边界申报

- 8787 `serve/handler.py` 本仓外不可达，以证据件 §1 现读采信、未独立复验。
- 未运行任何 selftest 册（审计轮零执行、零进程操作）；③-4 AST 实算仅用 `git show` 只读。
- 本审计件不含任何明文 key 值；仅报指纹、行号、计数。

## 审计结论

**带条件通过**：设计六项裁决与票面射程、零改面声明、滚更方向经现读复核属实；B1–B7（3 枚中、4 枚低）闭合后方可施工。审计通过前本票不施工。

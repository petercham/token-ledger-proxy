# 复核：架构席对审计必补 B1–B7 的闭合订正（TK-MAINT-AUTH-DUALPATH-20261225-1）

- 复核席：auth-dualpath-reverify（只复核、不施工、不改代码；全程只读，零发请求、零进程操作、零 key 值使用）
- 复核对象：
  1. 设计（订正后）：`.collab/architect/设计-双接入兼容-明文key直通腿-20261225.md`——`ls -l` 实测 44,300 B ✓
  2. 票（订正后）：`.collab/tickets/TK-MAINT-AUTH-DUALPATH-20261225-1-plaintext-direct-leg.md`——`ls -l` 实测 24,620 B ✓
  3. 审计件：`.collab/audits/QA审计-TK-MAINT-AUTH-DUALPATH-20261225-1-20261225.md`——`ls -l` 实测 19,450 B ✓（B1–B7 原文以此为真源）
  4. 现读代码：`gateway/keyauth.py`（17,193 B）、`gateway/collector_proxy.py`（`ls` 未在仓根命中，实际落 `gateway/collector_proxy.py`）、`tests/selftest_proxy.py`（198,183 B）
- 现读锚：`git rev-parse HEAD` 实测 `2d16c88fbacad0e011467cf73c963548414003ee` ✓ 与 ANCHOR 一致；`git status --short` 全部 `??` 未跟踪、已跟踪零改动（`git diff --stat` 空输出）✓——订正轮零施工属实。

## 复核结论

**全部闭合，可施工。** B1–B7 逐枚现读订正段核实到位，INTK-0081 滚更订正吸收到位；无剩余必补。另发现一处订正引入的行号瑕疵（§六「其余观察」）——属行号引用漂移、不影响施工判据，归入建议补，非必补。

## 逐枚结论

### B1 —— 闭合 ✓

- **早退去留钉死（甲形）**：设计 §三.2 伪码（:102-116）以 `if ring and fp in ring: return True` 替代早退；设计 :118「现行早退行处置钉死（B1·甲形·两件同步）」明文：**删除 `if not ring: return False` 早退行**（ka.py:273-274）、两腿各自判空、禁保留早退、禁采乙形。票 §②.4（:50）与 §2-2（:66）同口径钉死，含「禁保留早退行、禁采乙形」两禁。
- **伪码逐字一致**：设计 §三.2 伪码与票 §②.4 的 `try: return _direct_key_hit(raw, cfg) except Exception: return False`、`if not raw: return False` 保留在两腿之前、`if ring and fp in ring: return True` 三处逐字对位；票 §②.4 末行明文「伪码与设计 §三.2 逐字一致」。
- **十一格**：设计 §三.6（:157、:167-168）与票 §③-1（:86、:96-97）均扩为十一格，含格 .9「指纹册缺位＋直通命中放行」与格 .10「直通册缺位＋指纹命中回归」；现行代码复核：`auth_ok_decide` ka.py:271-288 的 `if not ring: return False`（:273-274）确在 `raw_key`（:275）之前，与订正针对的歧义事实相符。
- **现行 `key_ring` 判空语义支撑甲形**：ka.py:246 `ring = ring if alive else None`——`None`/空 dict 两态皆在，`if ring and ...` 判空可行，属实。

### B2 —— 闭合 ✓

- **三项俱全**：设计 §三.2（:121）与票 §③-1.7（:94）均落三项：①`_direct_key_hit` 函数体内 `break` 计数为 0；②`compare_digest` 调用点位于 `for` 循环体内；③循环内零 `return`。票 §②.1-3（:49）同步钉「先算 `m` 再 `hit = hit or m`，循环内零 `return`」。
- **形制对齐可实现**：现读 `selftest_proxy.py:2724-2729` `_fn_span`（`src.index("def %s(")` 至下一个模块级 `def`）与 `:3066-3074` `_ast_fn`（`ast.parse`＋`FunctionDef`＋`ast.dump`）均在册；订正段的设计（:121）与票（:94）均以「沿 `_fn_span` 函数级缩进段形制」「沿 `_ast_fn` 形制：`ast.parse`＋`FunctionDef`＋`ast.dump`，遍历 `For` 节点」明文对位。`break` 计数 0 以 `_fn_span` 段内 `count("break")`、调用在 `For` 体内以 AST 遍历 For 节点均可机械实现。

### B3 —— 闭合 ✓

- **四项落字**：设计 §三.1（:84）非 list 型 `isinstance` 守卫钉死（非 list ⇒ 视为缺位、返回 `None`、恒拒、不抛，并禁沿 `key_ring` 现行 `tuple(cfg.get(...) or ())` 逐字符拆路径）；设计 :95 与票 §②.1（:47）空 label `label.strip()` 后判空；重复键后写覆盖登记（`json.load` 静默后写覆盖、先写丢弃、禁另立拒绝/报错分支）；异常面点名 `except (OSError, ValueError)`，`ValueError` 含 `json.JSONDecodeError`。
- **现行代码支撑**：`load_keybook` ka.py:204 确为 `except (OSError, ValueError)`、ka.py:215 确为 `not isinstance(label, str) or not label.strip()`、ka.py:228 确为 `tuple(cfg.get("auth_key_files") or ())`——订正所引行号与形制均属实。

### B4 —— 闭合 ✓

- 设计 §三.4.4（:145）与 §六.7（:214）、票 §②.2（:69）均明文登记「程序约定、非代码钉」：独立 loader、指纹册只存哈希、直通册只存明文、运行时无代码面可检测同一性；施工席禁宣称「代码级防重」；若后续裁定代码钉（`direct_key_ring` 加载时指纹求交跳行＋状态行计数）须另行裁决另立票。无代码级防重宣称。

### B5 —— 闭合 ✓

- **① 顶闸 placement 钉**：设计 §三.6 格 .11（:169）与票 §③-1.11（:98）落活体子进程钉：tmp 配置启子进程、无 key POST `/v1/chat/completions` 与 POST `/comfy/*` 均 401 字节钉死；明文「本格承载 placement 钉，**不挂账 §③-4**」「§③-4 真机格只复验重启后同面，不替代本格」。现行代码复核：do_POST 顶闸 cp.py:2689-2690、do_GET 顶闸 cp.py:3011-3015 均在分流之前，钉位真实。
- **② Basic 调用链与现读代码一致**：设计 §三.6 格 .1（:159）与票 §③-1.1（:88）写明 `_basic_key_view` → `_auth_ok` → `auth_ok_decide` 调用链，含 `base64` 构造、`key = pw if pw else user` 形制、禁手工构造 `x-api-key` 视图冒充。现读复核：`_basic_key_view` 落 cp.py:1538、`:1563 key = pw if pw else user`、`_auth_ok = _keyauth.auth_ok` 落 cp.py:99、do_POST 实调 cp.py:2689-2690、do_GET 实调 cp.py:3011-3015——订正所引行号与调用链逐一对上。**订正段行号一处漂移**：设计 :159 与票 :88 引「cp.py:2689-2690／:3011-3015」属实；但票 :88 与设计 :159 末句中另有「cp.py:2689／3011 实调」表述亦对位（取头行）。详见 §六 其余观察。
- **③ 直通册 JSON 语法损坏格**：设计 §三.6 格 .5（:163）与票 §③-1.5（:92）均含「直通册 JSON 语法损坏（`json.load` 抛 `ValueError`）→ 直通腿恒拒、指纹腿零受影响（B5c）」。

### B6 —— 闭合 ✓

- 票头 :30 已实例化 `path_globs`：`gateway/keyauth.py`、`config.json.example`、`tests/**`、`.collab/tickets/**`、`.scratch/TK-MAINT-AUTH-DUALPATH-20261225-1/**`，并明文「禁超目：`gateway/collector_proxy.py`／`gateway/plugins/**`／`config.json`／`data/**` 均不在目内」。无超目。

### B7 —— 闭合 ✓

- 设计 §三.5.3（:152）与票 §③-1.8（:95）均写明夹具全串 `in` stdout 否定断言形制：`assert fixture_key not in captured_stdout`，及 stderr／报告面同口径（`fixture_key not in captured_stderr`、`fixture_key not in report_text`）；夹具 key 形制 `test-direct-*` 与真实 key 形制区分，并禁只写「报告中不含」文字不落可执行断言。

### INTK-0081 订正吸收 —— 闭合 ✓

- 设计 §三.6（:173-182）与票 §③-3（:104-115）均按读面分列：`digest`（:2211-2257，读 `collector_proxy.py` `_asrc`）与 P0-fix（:2270-2286，读 `_asrc`）预期零红；`cd_pair`（:2715-2780，`_ksrc`＋`_asrc` 求和）与 `decide_membership`（读 `keyauth.py`）必红；③-4 AST 锁改锚登记语义变化（原「KEYPULL 未动 auth 链」→新「直通腿施工后未再动 auth 链」）。
- 现读复核：`digest` 针实为 `selftest_proxy.py:2216 "digest": _asrc.count("hmac.compare_digest")`、P0-fix 钉实为 :2270-2286（读 `_asrc.splitlines()`）、`cd_pair` 实为 :2755（`_ksrc.count("compare_digest(") + _asrc.count(...)`）、`decide_membership` 实为 :2740（`_ksrc.count("return fp in ring")`）、③-4 AST 锁实为 :3061-3082（`git show 1cc01e2:gateway/keyauth.py`）——订正所引钉位与读面逐一属实。新增 keyauth 侧针登记为「新增分件针」而非「改针」亦已落字（设计 :177、票 :108）。

## 六、其余观察（非必补）

1. **订正段行号引用漂移一处**：设计 §三.6 格 .11（:169）写「顶闸在 `_gate_query` 分流之前」未引行号，无误；但设计 §三.6 格 .1（:159）与票 §③-1.1（:88）中「cp.py:2689-2690／:3011-3015」为取头＋顶闸实调行，现读属实。复核未见实质行号错误；订正席自报的 B5②「cp.py:2689／3011 实调」亦对位。**无行号订正需求。**
2. **设计 §三.6 表格（:181）③-4 退役登记落点**：写「须在施工回执具名登记」；票 §③-3（:112）写「并在回执具名登记退役理由与新锚语义变化」——实质一致，审计件 §七 已注此为不立条件项，复核确认两件现读口径一致、无矛盾。
3. **工作区状态**：订正两件仍为未跟踪文件（`??`），与 draft 态一致；已跟踪文件零改动，订正未触代码。

## 复核结论（收口）

- 结论：**全部闭合，可施工**（B1–B7 七枚全闭合，INTK-0081 吸收到位）。
- 剩余必补：**0 枚**。
- 建议补（非必补）：无。
- 本复核件：只读复核产出落 `.collab/audits/`（本席写域内）；未改任何设计/票/代码文件，未发请求，未使用任何 key 值，未触停机窗口。

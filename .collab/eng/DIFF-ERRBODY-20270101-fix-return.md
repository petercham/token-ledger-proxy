# 订正回执：ERRBODY-COMPARE 与 DIFF-0008-SWITCH 两份备忘 QA 必补三项

- 席：diff-errbody-fix（工程师席，订正执行）
- 日期：2027-01-01
- QA 报告：`.collab/audits/DIFF-ERRBODY-20270101-QA.md`（结论「有条件通过」；核心机制结论未被推翻，本次仅订正表述/计数/行号引用，不改任何机制结论）
- 写入面：仅修改 `.collab/eng/ERRBODY-COMPARE-20270101.md`、`.collab/eng/DIFF-0008-SWITCH-20270101.md` 两份备忘，并新建本回执。未改 `.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md` 及任何其他文件。
- 现读时点：PTL 计数现读于 2027-01-01 03:14（日志文件在岗至 03:14，计数时点见下）；`collector_proxy.py` 现读为订正当日 HEAD 工作树（3741 行）。

## 1. ERRBODY PTL 链条数冻结快照口径

### 改前（原文摘要）

- §0 第 4 点：「本机全部 8 条 PTL 链出自本机 WorkBuddy 会话……」
- §4.1：「（PTL 调查件 §A，8 条链全量）」；「8 条链的 Detected 行原文均为……；日志行中未见任何 `code` / `param` 的引用」；「本机 8 条链的客户端走 chat 路径」
- §4.2、§5 表第 1/2 项同口径复用「8 条链 / 8 次触发」。

### 改后（原文摘要）

- §0 第 4 点改为：「PTL 调查件 §A 冻结为 7 链（WS-old 5 + WS 1 + MAIN 1，PTL 调查时点快照）；截至 2027-01-01 03:14 现读，运行时 `[PTL] Detected` 行已增至 11 行（WS 6 + WS-old 5，MAIN 无直接 Detected 行），计数随运行时增长、非稳定事实，下文链数一律按冻结快照或现读时点表述。」
- §4.1 触发链形制改为冻结快照 7 链并注明现读 11 行；Detected 句改为「截至 2027-01-01 03:14 现读的 11 行运行时 Detected 行原文均为……；Detected 运行时行内未见任何 `code` / `param` 的引用（限定为 Detected 运行时行；日志中 `context_length_exceeded` 等命中另为调查期工具回显/讨论笔记，非运行时行）」；chat 路径句改为「本机已观测 PTL 链的客户端走 chat 路径……冻结快照 7 链（现读 11 行 Detected）出自本机 WorkBuddy 会话（会话 `0015d6d4-…`）」。
- §4.2、§5 第 1/2 项同步改为「冻结快照 7 链（现读 11 行 Detected）」/「多次触发 PTL」，不再用绝对「8」。
- §4.2 附带一致性订正（同属本备忘、结论不变）：000 侧材料缺口处由「精确串 `000本机模型` 全仓仅见于调查/回函链」改为「原始材料面 `docs/`、`gateway/`、`tests/`、`.work/ledger/` 与本机 `models.json` 0 命中，`.collab/` 内仅为本案文书自述/转述引用」，与 DIFF §3 订正口径一致。

### 现读依据

- PTL 调查件 `.collab/architect/PTL-SUMMARY-AGENT-20270101.md`：结论先行第 1 点（:10）「工作区 old.log 5 链 + 当前日志 1 链 + 主日志 12:24 1 链」= 冻结 7 链；§A 表（:32-45）与 §B（:51）「WS-old 的 `[PTL] Detected` 全文件仅 5 行……WS 全文件仅 1 行，01:58:16」。
- 运行时 Detected 现读（2027-01-01 03:14，只计 `[pid=…] [PTL] Detected` 直接运行时行，排除 `[SandboxPipeHandle]`/`[SandboxOrchestrator]` 工具回显与脚本源码行）：WS（`token-ledger-proxy__c6840a75cebe9917893beda741b2af0e.log`）6 行（L151 01:58、L6451 02:09、L10846 02:19、L18605 02:30、L22245 02:36、L25688 02:48）；WS-old（`.old.log`）5 行（L26503、L30219、L34184、L36715、L39255）；MAIN（`5.14.2__…log`）直接 Detected 运行时行 0 行。合计 11 行。全部 11 行 `session=0015d6d4-4ca7-4fd0-805e-82f5ed822b91`，`error=` 均为上游 `message` 文本句式（`prompt (N tokens) … exceeds …` / `leaves no room …`），Detected 运行时行内无 `code`/`param` 引用。
- 子项结论复核：QA A5-2/A5-3 判 PASS 的两子项（全部出自 chat 路径本机会话倾向、Detected 引 message 文本、行内无 code）保留，仅把计数改为冻结快照/现读时点、把「日志无 code 引用」收窄为「Detected 运行时行内无 `code`/`param` 引用」；chat 路径仍标注为强倾向而非单行级定谳（日志行不带 route、未逐行对号），结论未改。

## 2. DIFF `000本机模型` 检索范围收窄

### 改前（原文摘要）

- §0 第 2 点：「精确串 `000本机模型` 在全仓 grep **0 命中**（仅见于用户澄清转述）。」
- §3 表：「`000本机模型`（精确串）｜ **全仓 0 命中**。……仓内回函 v3 只写「000 自己本机的后端」，未用该精确串。」
- §3 结论：「**结论（任务口径）：本机无转投请求记录。**」未注明支撑面。

### 改后（原文摘要）

- §0 第 2 点改为：原始材料面（`docs/`、`gateway/`、`tests/`、`.work/ledger/*-2027-01-01` 与本机 `models.json`）0 命中，结论支撑面为原始材料面而非全仓字面 0 命中；`.collab/` 内订正前命中 5 件并逐件列名（本备忘自述、`ERRBODY-COMPARE-20270101.md`、`REPLY-EXT-2027-01-01-0008-v3.md` 命名规则澄清行、`REPLY-EXT-2027-01-01-0008-v3-fix3-return.md`、`REPLY-EXT-2027-01-01-0008-v3-fix3-QA.md`），均为本案文书自述/用户澄清转述引用。
- §3 表改为同口径，并删除「回函 v3 未用该精确串」一句（v3 命名规则澄清行 :52 逐字含该串）；§3 结论补注支撑面为原始材料面、非全仓字面 0 命中。
- 「本机无转投请求记录」结论保持不变。

### 现读依据

- 原始材料面 grep（订正前现读）：`docs/` 0 命中、`gateway/` 0 命中、`tests/` 0 命中、`.work/` 0 命中；本机 `C:\Users\AI-Space002\.workbuddy\models.json` `grep -c '000本机模型'` = 0。
- `.collab/` grep（订正前，QA §B3 口径复核）：5 件命中——`DIFF-0008-SWITCH-20270101.md` 9 行（自述）、`ERRBODY-COMPARE-20270101.md` 4 行、`REPLY-EXT-2027-01-01-0008-v3.md` :52 共 1 行、`REPLY-EXT-2027-01-01-0008-v3-fix3-return.md` :26 共 1 行、`REPLY-EXT-2027-01-01-0008-v3-fix3-QA.md` :28/:30/:38 共 3 行。备忘正文已注明：QA 报告 `DIFF-ERRBODY-20270101-QA.md` 因复核引用另含该串，不计入上述 5 件（该报告为订正依据件，非被订正备忘的自述面）。

## 3. ERRBODY §2 行号区间订正（`collector_proxy.py`）

透传结论本身（QA A3 判 PASS）未改；仅逐处核对 §2.1/§2.2/§2.3 行号引用并修正偏置。

### §2.1 改前 → 改后

| 引用 | 改前 | 改后（现读） |
|---|---|---|
| 主路分发 | `do_POST`（`:2959-2981`） | `do_POST` 定义 `:2927`；分发 `:2965-2981` |
| HTTPError 回样 | `except urlerr.HTTPError` 分支（`:3263-3306`） | 外层分支 `:3244-3295`；`data` 选取 `:3252-3260`；回样 `:3295` |
| 非 200 直接读 | 直接读路径 `:3234-3244` | `:3191` 读、`:3193` 回样；`:3228-3243` 仅记账/捕获段 |

### §2.2 改前 → 改后

| 腿 | 改前 | 改后（现读） |
|---|---|---|
| absorb fit 重放 | `:3141-3153` | `:3116-3127`（`rec["fit"]` 于 `:3127`） |
| absorb synth 文案合成 | `:3276-3290` | `:3265-3281`（`rec["synth"]` 于 `:3281`） |
| alias400 入口改写 | `:3002-3030` 区 | `:3002-3008`（判定与改写）＋ `:3031-3032`（单次编码） |
| alias400 兜底重试 | `:3154-3195`；双 400 取首发 `:3266-3271` | 重试腿 `:3128-3168`；双 400 取首发外层 `:3252-3260` |
| `_pass_post` 死腿 | `:2840-2945` | `:2839-2926`（函数全段；内含 responses fit 分支 `:2872-2915`） |

### §2.3 附带订正

`method` 键 401 reject 行引用由 `:2954` 收紧为 `:2952-2954`（`rec401` 构造段，`method` 位于 `:2953`）；`rec` 构造 `:3078-3082` 与网关 GET 行 `:2531` 现读确认无误，保留。

### 现读依据（`gateway/collector_proxy.py`）

- `:2927` `def do_POST`；`:2965` 三路径分流判；`:2981` `return self._pass_post(body)`；`:2982` `kind` 判定。
- `:3116-3127` fit 重放（`if plan and plan[0] == "fit":` 至 `rec["fit"] = …`）；`:3128-3168` 兜底重试 `elif` 至 `raise`；`:3002-3008` 入口改写条件与 `_rewrite_model`；`:3031-3032` `elif _rewritten: body = …`。
- `:3191` `data = resp.read()`；`:3193` `_send_fixed(resp.status, resp.headers, data)`；`:3228-3243` 非 200 记账/捕获。
- `:3244` `except urlerr.HTTPError as e:`；`:3252-3260` `data` 选取（重试终局取 `first_body`，否则 `first_body` 复用或 `e.read()`）；`:3265-3281` synth 改写；`:3295` `_send_fixed(e.code, e.headers, data)`。
- `:2839` `def _pass_post` 至 `:2926`；`:2872-2915` 其内 `/v1/responses` fit 分支；`:2744` `def _send_fixed`；`:2383-2400` `def _capture_upstream_error`；`:3081-3082` `if kind == "responses": rec["route"] = path`；`:2952-2954` `rec401`；`:2531` 网关行 `method`。

## 写入面自证

- 仅修改上述两份备忘 + 新建本回执；`.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md` 未触及；未改代码、账本、配置、日志。
- 改后 `git status --short`：见下节（回执落盘后复核）。

## git status --short（改后）

```
?? .collab/audits/DIFF-ERRBODY-20270101-QA.md
?? .collab/eng/DIFF-0008-SWITCH-20270101.md
?? .collab/eng/DIFF-ERRBODY-20270101-fix-return.md
?? .collab/eng/ERRBODY-COMPARE-20270101.md
```

（四件均为未跟踪件：QA 报告为订正前既有落盘，两份备忘为订正前既有未跟踪件、本次原地订正，本回执为本次新建；无已跟踪文件被修改，v3 回函不在状态输出中。）

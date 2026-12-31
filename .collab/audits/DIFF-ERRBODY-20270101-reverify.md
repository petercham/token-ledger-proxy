# 复验报告：ERRBODY-COMPARE 与 DIFF-0008-SWITCH 两份备忘 QA 必补三项订正复核

- 复验席：diff-errbody-reverify（独立复验，不采信工程回执自述；逐项现读核对）
- 日期：2027-01-01
- 首轮 QA：`.collab/audits/DIFF-ERRBODY-20270101-QA.md`（结论「有条件通过」，必补 ①②③）
- 工程回执：`.collab/eng/DIFF-ERRBODY-20270101-fix-return.md`（仅作待核对的改动声明，不作证据）
- 被复验件：
  - `.collab/eng/ERRBODY-COMPARE-20270101.md`
  - `.collab/eng/DIFF-0008-SWITCH-20270101.md`
- 性质：只读复验。**未修改任何现有文件**；本件 `.collab/audits/DIFF-ERRBODY-20270101-reverify.md` 为唯一新建文件。未重启/杀进程、未发请求、未回显任何凭据值（`models.json` 仅报 id/name/url/max* 数值与 apiKey 是否存在）。
- 现读基线：`gateway/collector_proxy.py`（3741 行，mtime 2026-12-31 09:50）；本机 `C:\Users\AI-Space002\.workbuddy\models.json`；`.collab/architect/PTL-SUMMARY-AGENT-20270101.md`。

## 结论先行

**复验 PASS，可入仓。** 三项必补全部订正到位：① ERRBODY PTL 计数已改为冻结快照 7 链 + 订正时点（03:14）运行时现读 11 行并注明随运行时增长，「日志无 code 引用」已收窄为 Detected 运行时行内无 `code`/`param` 引用，chat 路径倾向与 Detected 引 message 文本两子项保留且未夸大为单行定谳；② DIFF `000本机模型` 检索范围已收窄为原始材料面 0 命中，`.collab/` 订正前 5 件逐件列名，已删除「v3 未用该串」表述，「本机无转投请求记录」已注明支撑面；③ ERRBODY §2 全部抽查行号区间与现读 `collector_proxy.py` 对上，透传结论未被改动。无必补项。

## 1. 必补 ①：ERRBODY PTL 计数冻结快照口径 —— PASS

### 1.1 冻结 7 链与 PTL 源件对号

现读 PTL 调查件：结论先行第 1 点为「工作区 old.log 5 链 + 当前日志 1 链 + 主日志 12:24 1 链」= 7 链；§A 表列 WS-old 20:22、22:01 两链 + 注 WS-old 另有 22:07、22:20、22:29 三链（合计 WS-old 5），WS 01:58:16 一链，MAIN 12:24 一链；§B 亦记「WS-old 的 `[PTL] Detected` 全文件仅 5 行……WS 全文件仅 1 行，01:58:16」。构成与 ERRBODY §0 第 4 点「PTL 调查件 §A 冻结为 7 链（WS-old 5 + WS 1 + MAIN 1，PTL 调查时点快照）」逐字对上。

ERRBODY 全文现读：§0 第 4 点、§4.1 触发链形制、§4.2、§5 表第 1/2 项均已改为「冻结快照 7 链（现读 11 行 Detected）」口径，并注明「截至 2027-01-01 03:14 现读，运行时 `[PTL] Detected` 行已增至 11 行（WS 6 + WS-old 5，MAIN 无直接 Detected 行），计数随运行时增长、非稳定事实，下文链数一律按冻结快照或现读时点表述」。对 ERRBODY 与 DIFF 两件 grep `8 条链|8 次触发|全部 8`：零命中（仅工程回执引用改前原文时出现）。绝对「8 条」表述已清除。

边界说明：11 行运行时现读数为订正时点（03:14）快照表述，本次复验核对的是备忘文本口径与 PTL 冻结构成的一致性，未对已继续增长的活日志重做计数——备忘已明示计数随运行时增长、非稳定事实，故不追溯活日志。

### 1.2 「日志无 code 引用」收窄

ERRBODY §4.1 现读：「Detected 运行时行内未见任何 `code` / `param` 的引用（限定为 Detected 运行时行；日志中 `context_length_exceeded` 等命中另为调查期工具回显/讨论笔记，非运行时行）」。已由首轮 QA 指出的过宽「日志行中未见任何」收窄为 Detected 运行时行限定，与首轮 QA A5-3 现读（11 行 Detected 均为上游 `message` 文本句式）相符。

### 1.3 两子项保留且未夸大

- Detected 引 message 文本：§4.1 保留并以 03:14 现读 11 行逐句式（`prompt (N tokens) + max tokens (M) exceeds …` / `leaves no room …`，即上游 `error.message` 逐字回显）表述。
- chat 路径倾向：§0 第 4 点、§4.1 均保留「强倾向推断而非单行级定谳」标注；§4.2 明记「日志行不带请求 `route` 字段、未与账本行逐一对号……未达单行级定谳——是「本机条目唯一为 chat + Detected 引 message 文本」的双重倾向，而非逐单对号」。未被夸大为单行定谳。

## 2. 必补 ②：DIFF `000本机模型` 检索范围收窄 —— PASS

### 2.1 文本订正核对

- DIFF §0 第 2 点现读：原始材料面（`docs/`、`gateway/`、`tests/`、`.work/ledger/*-2027-01-01` 与本机 `models.json`）0 命中，结论支撑面为原始材料面而非全仓字面 0 命中；`.collab/` 内订正前命中 5 件逐件列名（`DIFF-0008-SWITCH-20270101.md` 自述、`ERRBODY-COMPARE-20270101.md`、`REPLY-EXT-2027-01-01-0008-v3.md` 命名规则澄清行、`REPLY-EXT-2027-01-01-0008-v3-fix3-return.md`、`REPLY-EXT-2027-01-01-0008-v3-fix3-QA.md`），并注明 QA 报告因复核引用另含该串、不计入上述 5 件。§3 表同口径复述。
- 「v3 未用该精确串」已删除：对 DIFF grep `未用该精确串|未用该串|v3 未用` 零命中；§3 表改为「命名规则澄清行逐字含该串」。独立核对 v3 原件 `.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md`：`000本机模型` 命中仅 :52 一行，与订正表述相符。
- 「本机无转投请求记录」支撑面已注明：§0 第 2 点与 §3 结论均补注支撑面为原始材料面（`docs/`、`gateway/`、`tests/`、`.work/ledger/` 与本机 `models.json`），非全仓字面 0 命中。

### 2.2 五件命中独立抽查

现读确认五件均在岗且命中行与回执所述订正前计数一致：DIFF 自述 9 行、ERRBODY 4 行、v3 :52 一行、`REPLY-EXT-2027-01-01-0008-v3-fix3-return.md` :26 一行、`REPLY-EXT-2027-01-01-0008-v3-fix3-QA.md` :28/:30/:38 共 3 行。「5 件」为订正前口径（备忘 §0 第 2 点已明示「订正前命中 5 件」）；此后新增的 QA 报告、订正回执与本复验件因复核/订正引用另含该串，属订正后新增文书，不影响订正前口径的成立。

### 2.3 原始材料面独立抽查（0 命中）

- `docs/`、`gateway/`、`tests/`、`.work/ledger/`（全目录，覆盖 `*-2027-01-01` 子集）grep `000本机模型`：均零命中。
- 本机 `models.json` 现读：仅 2 条（`5090-Qwen3.8-flash-next-iq3_s`；`002本机模型`，url `http://127.0.0.1:8080/v1/chat/completions`，maxInputTokens=262144、maxOutputTokens=16384、maxAllowedSize=229376），全文无 `000本机模型`、无 `002终端`。与 DIFF §3 表相符。

## 3. 必补 ③：ERRBODY §2 行号区间订正 —— PASS

现读 `gateway/collector_proxy.py` 逐处抽查（行号与 ERRBODY §2.1/§2.2/§2.3 现读表述一致）：

| 引用 | 抽查结果 |
|---|---|
| `do_POST` 定义 `:2927`、分发 `:2965-2981` | :2927 `def do_POST`；:2965 三路径分流判；:2981 `return self._pass_post(body)` |
| HTTPError 外层 `:3244-3295`、`data` 选取 `:3252-3260`、回样 `:3295` | :3244 `except urlerr.HTTPError`；:3252-3260 重试终局取 `first_body` / 复用或 `e.read()`；:3295 `self._send_fixed(e.code, e.headers, data)` |
| 非 200 直接读 `:3191`、回样 `:3193`；记账/捕获段 `:3228-3243` | :3191 `data = resp.read()`；:3193 `_send_fixed(resp.status, resp.headers, data)`；:3228 `else:` 起记账段 |
| fit 重放 `:3116-3127`（`rec["fit"]` 于 :3127） | :3116 `if plan and plan[0] == "fit":`；:3127 `rec["fit"] = …` |
| 兜底重试 `:3128-3168` | :3128 `elif … first.code == 400 …`；:3168 `raise`（腿终点） |
| synth `:3265-3281`（`rec["synth"]` 于 :3281） | :3265 `if (_absorb and e.code == 400 and kind == "anthropic" …)`；:3281 `rec["synth"] = True` |
| alias400 入口 `:3002-3008` ＋ 编码 `:3031-3032` | :3002 `if kind == "openai" and _retry_config(cfg):`；:3008 `_rewritten = True`；:3031-3032 `elif _rewritten: body = json.dumps(req_obj).encode()` |
| `_pass_post` `:2839-2926`（内含 responses fit 分支 `:2872-2915`） | :2839 `def _pass_post`；:2926 为函数末行（:2927 起 `do_POST`）；responses fit 分支条件 :2874、分支至 :2915 `return` |
| 401 reject `:2952-2954`（`method` 于 :2953） | :2952-2954 `rec401` 构造，:2953 `"method": "POST"` |
| route 键 `:3078-3082`（`:3081-3082`）／网关行 `:2531` | :3078 `rec = {…}`；:3081-3082 `if kind == "responses": rec["route"] = path`；:2531 `"src": "proxy", "method": self.command, "route": route` |

透传结论未被改动：ERRBODY §0 第 2 点、§2.1、§2.2 结论段、§6 均保留「`data` 为上游字节原值 / 错误体字节原样透传（仅头清洗，不动 body）/ 本机 8080 对 chat/responses 的 400 错误体不做任何归一化或注水」原口径；本次仅行号引用订正，与首轮 QA A3「结论 PASS、行号区间偏置」判别一致。

## 4. 结论

**复验 PASS，可入仓。** 必补 ①②③ 全部订正到位，无必补项；两份备忘的机制结论（两路径错误体差异、反代原样透传、L386 路径、窗口构成）未被订正过程改动。

## 5. 边界

- 本次只复验首轮 QA 三项必补的订正落位；未复核两备忘的假说排序真伪、§6 可修面初判及其他未列锚点。
- 账本、日志为追加写活文件；PTL 运行时计数以订正时点 03:14 快照表述为准，本次未对活日志重做计数（备忘已明示随运行时增长）。
- 写入面自证：复验前 `git status --short` 仅有四件未跟踪件（首轮 QA 报告、两份备忘、订正回执），无已跟踪文件被修改；本次仅新建本复验报告，未触及两份备忘、订正回执、首轮 QA 报告、PTL 调查件及任何其他现有文件。

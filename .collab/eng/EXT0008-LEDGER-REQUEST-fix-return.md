# EXT0008-LEDGER-REQUEST 订正回执（QA 必补 2 项）

- 落盘席：ext0008-ledger-request-fix（工程师席）
- 日期：2027-01-01
- 被订正件：`.collab/eng/EXT0008-LEDGER-REQUEST-20270101.md`（原 189 行，未入仓）
- 依据：`.collab/audits/EXT0008-LEDGER-REQUEST-20270101-QA.md`（QA 席只读复核报告，未改）
- 范围：仅订正 QA 必补 2 项（§1.3 键集计数、§3 判读规则表两键 / `route` 缺位 / 四键加注）；结论骨架不动；未改 QA 报告、未改任何其他既有件、未改代码 / 账本 / 配置。

---

## 必补 1：§1.3 gate-events L48 键集计数 9 → 10

- **改前原文**（§1.3，L48 段）：
  > 键集（9 个）：`event, inflight_at_decision, ts, route, model, key, fp, limit, stream, seq`。
- **改后原文**：
  > 键集（10 个）：`event, inflight_at_decision, ts, route, model, key, fp, limit, stream, seq`。
- **现读依据**：现读 `.work/ledger/gate-events-2027-01-01.jsonl` 第 48 行原文：
  `{"event": "admitted", "inflight_at_decision": 0, "ts": "2027-01-01 00:08:18", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 129103}`
  JSON 解析键集顺序：`['event', 'inflight_at_decision', 'ts', 'route', 'model', 'key', 'fp', 'limit', 'stream', 'seq']`，计数 **10**。所列清单逐项均在场，仅计数写错；清单本身未增删。

## 必补 2：§3 判读规则表——两键仅排除 responses，chat / messages 靠 gate-events `route` 补判；四键行加注超窗句式前提

- **改前原文**（§3 表三行）：
  > | requests 行 `route` 缺位 | 仅知非 responses（chat 或 messages）；须以 `upstream_error` 键集或 gate-events 准入行补判 | `collector_proxy.py:3081-3082` + §2.3 |
  > | `upstream_error.error` 四键（含 `param`/`code`） | responses 形（超窗时 `param="input"`、`code="context_length_exceeded"`） | ERRBODY §1.2 |
  > | `upstream_error.error` 两键（仅 `type`+`message`） | chat 超窗形（`param`/`code` 键缺位） | ERRBODY §1.2、§2.3 |
- **改后原文**：
  > | requests 行 `route` 缺位 | 仅知非 responses（chat 或 messages）；须以 gate-events 准入行 `route` 补判（`upstream_error` 键集仅能排除 responses，不能区分 chat / messages） | `collector_proxy.py:3081-3082` + §2.3 |
  > | `upstream_error.error` 四键（含 `param`/`code`） | responses 形（超窗句式前提下：`param="input"`、`code="context_length_exceeded"`；非超窗 400 四键亦可能为通用兜底 `param=None`/`code=None`，见补充边界） | ERRBODY §1.2、§1.3 |
  > | `upstream_error.error` 两键（仅 `type`+`message`） | 非 responses 形（超窗句式下 chat 形；`param`/`code` 键缺位）；chat / messages 二选一仍须 gate-events `route` 补判 | ERRBODY §1.2、§2.3 |
- **现读依据**：
  - §2.1 原文（被订正件 §2.1，订正前已在场、未动）：「故 **requests 行 `route` 在场 ⇔ 该行是 `/v1/responses` 行**（对 LLM 主路行而言）；`route` 缺位只能判为 chat 或 messages 二选一，不能单独区分二者（需靠 `upstream_error` 键集 / gate-events 准入行 `route` 补判）。」——§3 表改后与此自洽：两键（仅 `type`+`message`）只能判「非 responses」，chat 与 `/v1/messages` 二选一须靠 gate-events 准入行 `route`（`collector_proxy.py:3062` 无条件落盘，§2.2）补判；四键判读加注「超窗句式前提」，与 §3 补充边界「非超窗 400 不适用键集判读」对齐。
  - QA 报告 §3.3 应改口径（两键行 →「非 responses 形（超窗句式下 chat 形；chat / messages 二选一仍须 gate-events `route` 补判）」；`route` 缺位行 →「须以 gate-events 准入行 `route` 补判（`upstream_error` 键集仅能排除 responses，不能区分 chat / messages）」；四键行加注「超窗句式前提」）已逐项落实。

## 订正后自检

- `grep '键集（9 个）'`：无命中；`grep '键集（10 个）'`：命中 §1.3 一处。
- `grep 'chat 超窗形'`：无命中（旧表述已消除）；`grep '非 responses 形'`：命中 §3 两键行；`grep '超窗句式前提下'`：命中 §3 四键行。
- 除上述 §1.3 一行与 §3 表三行外，被订正件其余文字未动。

## git status

写回执前现读 `git status --short`（订正已落、回执未写时）：

```
?? .collab/audits/EXT0008-LEDGER-REQUEST-20270101-QA.md
?? .collab/eng/EXT0008-LEDGER-REQUEST-20270101.md
```

即：订正前 `git status` 已为这两件未跟踪（QA 报告为任务开始前既有未跟踪件，本席未改）；本席改动仅被订正件一件（内容订正，仍未跟踪）。写回执后 `git status --short` 仅多出本回执件一行：

```
?? .collab/eng/EXT0008-LEDGER-REQUEST-fix-return.md
```

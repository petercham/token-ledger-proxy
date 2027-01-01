# QA 复验：EXT0008-LEDGER-REQUEST-20270101 两项必补订正

- 复验席：ext0008-ledger-request-reverify（QA 席，只读复验，未改被审件）
- 被审件：`.collab/eng/EXT0008-LEDGER-REQUEST-20270101.md`
- 订正回执：`.collab/eng/EXT0008-LEDGER-REQUEST-fix-return.md`
- 首轮 QA 报告：`.collab/audits/EXT0008-LEDGER-REQUEST-20270101-QA.md`
- 复验时刻：2027-01-01（账本仍在追加；本复验以 L48 / L386 / L27375 / L27467 / L1470 / L1471 / L1488 现读为准）
- 结论：**两项必补全 PASS，可入仓。** 其余内容抽查未被订正波及。

---

## 1. 必补 1：§1.3 键集计数「9 个」→「10 个」—— PASS

现读 `.work/ledger/gate-events-2027-01-01.jsonl` 第 48 行并 JSON 解析：

- 原文与被审件 §1.3 逐字一致：`{"event": "admitted", "inflight_at_decision": 0, "ts": "2027-01-01 00:08:18", "route": "/v1/chat/completions", "model": "muse-glimmer-1.5-30b", "key": "陈翯", "fp": "31acd3ee", "limit": 8, "stream": true, "seq": 129103}`。
- 解析键集顺序：`['event', 'inflight_at_decision', 'ts', 'route', 'model', 'key', 'fp', 'limit', 'stream', 'seq']`，计数 **10**。
- 被审件 §1.3 现为「键集（10 个）：`event, inflight_at_decision, ts, route, model, key, fp, limit, stream, seq`」，与解析键集逐项相符，清单本身无增删。
- 残留 grep：全文 `键集（9 个）` 零命中；`键集（10 个）` 仅 §1.3 一处。

## 2. 必补 2：§3 判读规则表三行语义订正 —— PASS

现读 §3 表三行（与订正回执「改后原文」逐字一致）：

| 行 | 现读语义 | 核实 |
|---|---|---|
| `requests 行 route 缺位` | 仅知非 responses（chat 或 messages）；须以 gate-events 准入行 `route` 补判（`upstream_error` 键集仅能排除 responses，不能区分 chat / messages） | PASS：不再以 `upstream_error` 键集补判 chat / messages |
| `upstream_error.error` 两键 | 非 responses 形（超窗句式下 chat 形；`param`/`code` 键缺位）；chat / messages 二选一仍须 gate-events `route` 补判 | PASS：两键仅排除 responses，不再直判 chat |
| `upstream_error.error` 四键 | responses 形（**超窗句式前提下**：`param="input"`、`code="context_length_exceeded"`；非超窗 400 四键亦可能为通用兜底 `param=None`/`code=None`，见补充边界） | PASS：含超窗句式前提与非超窗兜底转注 |

自洽核实：

- 与 §2.1（被审件 L96）「`route` 缺位只能判为 chat 或 messages 二选一，不能单独区分二者」一致——§3 三行均不再把 `route` 缺位或两键读作 chat 单判，chat / messages 二选一统一收归 gate-events `route`（§2.2：`collector_proxy.py:3062` 无条件落盘）。
- 与 §3 补充边界（L139「非超窗 400 不适用键集判读……键集判读只对超窗句式……的 400 成立」）一致——四键行的超窗句式前提与补充边界同口径。
- 残留 grep：全文 `chat 超窗形` 零命中；`非 responses 形` 命中 §3 两键行；`超窗句式前提下` 命中 §3 四键行。

非阻塞观察（沿首轮 QA 观察项口径，不构成必补）：§2.1 L96 括号内「需靠 `upstream_error` 键集 / gate-events 准入行 `route` 补判」与 §2.3 L111「两键 → chat 形」仍为 chat / responses 二元对照语境下的简写；§3 订正后的三行规则已对 chat / messages 二选一作出限定，简写不构成对 §3 的覆盖或矛盾。入仓后如做口径统一可再收紧，不阻塞本次入仓。

## 3. 其余内容未被订正波及（抽查）—— PASS

- 文件仍 **189 行**（`wc -l` 现读）。
- §1 对照行抽查属实：requests L386（16 键、`prompt=268247`、`error=400`、`upstream_error.error` 两键、无 `route`）与 L27375（16 键、`prompt=298680`、`error=400`、两键、无 `route`）现读与被审件 §1.1 / §1.2 一致；gate-events L1470 / L1471（`route` 皆 `/v1/chat/completions`、`seq` 130525 / 130526）与 §1.3 一致；L27467（`prompt=96404`、无 `error`）与 §1.4 一致；当日 requests `288879` 子串命中 0。
- §4 四项索要清单仍在：① 10:11:30 `prompt=288,879` 行 + gate-events 同秒准入行；② 00:08:42–00:08:43 窗口；③ 10:10:04 前后 ±10 分钟 400 行；④ 000 侧 `002终端` 条目声明值（参照，非账本）。
- `git status`：被审件、首轮 QA 报告、订正回执均为未跟踪件，订正未波及已入仓件。

## 4. 结论

- 必补 1（§1.3 键集计数 9 → 10）：**PASS**。
- 必补 2（§3 三行：`route` 缺位 / 两键仅排除 responses 且 chat·messages 须 gate-events `route` 补判 / 四键行超窗句式前提，与 §2.1 二选一表述及 §3 补充边界自洽；全文无「键集（9 个）」「chat 超窗形」残留）：**PASS**。
- **两项全 PASS，可入仓。**

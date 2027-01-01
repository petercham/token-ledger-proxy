# QA 独立复核：EXT0008-LEDGER-REQUEST-20270101

- 复核席：ext0008-ledger-request-qa（QA 席，只读复核，未改被审件）
- 被审件：`.collab/eng/EXT0008-LEDGER-REQUEST-20270101.md`（189 行，未入仓，`git status` 仅此一 untracked 件）
- 复核时刻：2027-01-01 约 10:41（账本仍在追加；复算口径与时刻见 §3-3）
- 结论：**有条件通过——必补 2 项（§1.3 键数、§3 两键判读限定）闭合后可入仓**。其余逐项 PASS。必补均为文字订正，不动结论骨架。

---

## 1. §1 本机对照行

### 1.1 requests L386 / L27375 全文逐字段比对 —— PASS

现读 `.work/ledger/requests-2027-01-01.jsonl` L386 与 L27375 原文，与被审件 §1.1 / §1.2 逐字一致：

- L386：`ts=2027-01-01 00:08:18`、`prompt=268247`、`gen_ms=94`、`seq=1157897`，`upstream_error.error` 仅 `type`+`message` 两键，message 内嵌 `268247` / `262144`，键集 16 个，顺序与被审件所列 `ts, src, model, key, fp, ip, fwd, model_alias, error, upstream_error, prompt, gen_ms, new_prompt, cached, gen, seq` 完全相同。
- L27375：`ts=2027-01-01 10:10:04`、`prompt=new_prompt=298680`、`gen_ms=110`、`seq=1184886`，键集与 L386 完全相同（16 键、同序），差异仅在被审件所列四项 + message 内嵌数字。
- 两行均无 `route` / `room` / `method` / `fit` / `model_retry` / `synth`，与被审件「缺位键」及 §1.2 末段表述一致。`key` 现值均为显示名「陈翯」，无真实凭据值。

### 1.2 gate-events 同秒行（L48、L1470/L1471）—— **FAIL（键数 1 处）**，绑定表述 PASS

现读 `.work/ledger/gate-events-2027-01-01.jsonl`：

- L48（00:08:18 该秒唯一行）：原文与被审件 §1.3 逐字一致，`route=/v1/chat/completions`，`inflight_at_decision=0`，`seq=129103`，与 L386 三元组 `model`/`key`/`fp` 逐字一致。
- L1470 / L1471（10:10:04 该秒仅此两行）：原文与被审件逐字一致，`route` 皆 `/v1/chat/completions`，`inflight_at_decision` 6 / 7，`seq` 130525 / 130526。
- 同秒 requests 侧成功行 L27381（`prompt=66473`、`gen=382`、`seq=1184892`）现读属实；两账本 `seq` 属不同命名空间、**无法 1:1 绑定**的表述属实，且两条准入行 `route` 一致故路径定谳不受绑定歧义影响——与 `.collab/eng/ERR101004-INVEST-20270101.md` §3 结论一致。

**必补（改前原文 → 应改口径）**：

- 改前（§1.3，L48 段）：「键集（9 个）：`event, inflight_at_decision, ts, route, model, key, fp, limit, stream, seq`。」
- 应改：键集实为 **10 个**（所列 10 项逐项均在场，计数写错）。改为「键集（10 个）：……」即可，清单本身无需增删。

### 1.3 §1.4 本机 10:11:30 对照 —— PASS（额外发现属实）

现读 requests L27467：`ts=2027-01-01 10:11:30`，`prompt=96404`、`cached=96344`、`gen=180`、`gen_ms=3859`、`model_alias=002终端`、无 `error` 键（成功行），与被审件 §1.4 一致（被审件未列 `new_prompt=60` / `decode_tok_s`，未作穷举主张，不计差）。gate-events L1488 同秒准入行 `route=/v1/chat/completions` 属实（该秒 gate-events 仅此一行）。当日账本子串 `288879` 命中 **0**，属实。

---

## 2. §2 落盘条件代码锚点与 config 现读

逐锚点现读 `gateway/collector_proxy.py`，行号与语义均准确：

| 锚点 | 核实 |
|---|---|
| `route` 仅 `kind=="responses"` 落 `:3081-3082` | PASS。`if kind == "responses": rec["route"] = path`，注释「only responses rows carry `route`」原样在场 |
| kind 分派 `:2982` | PASS。`/v1/messages` 前缀 → `anthropic`；`path == "/v1/responses"` → `responses`；其余 → `openai` |
| gate-events `ev["route"] = path` 无条件 `:3062`（`_gate_event` `:3057-3070`） | PASS。函数内无条件赋值；全量复算 gate-events 1848 行 `route` 零缺位，全部为 `/v1/chat/completions`（含 `queued`/`released` 事件） |
| `upstream_error` 捕获只留 `error` 子键 + 截断上限 `:2383-2400` | PASS。`:2393` 前 `limit` 字节截断；`:2398-2399` 解析成功且顶层 dict 且含 `error` 时返回 `{"error": obj["error"]}`；`:2397`/`:2400` 解析失败 / 非 dict / 无 `error` 时落纯字符串 |
| `_upstream_error_config` `:2311-2320` | PASS。`upstream_error_capture` 缺位取真；`upstream_error_max_bytes` 缺位 / 非 int / ≤0 收敛 512（代码另排除 bool，属细枝末节，被审件未提不计差） |
| prompt 记账腿独立于捕获开关 `:3233-3235`、`:3291-3294` | PASS。两处均无 `_cap_on` 门控（`:3291` 仅以 `_capture_source` 在场为条件）；`_overflow_prompt_tokens` 起始 `:2234`，`_FIT_RE`/`_ROOM_RE` 锚点解析属实 |
| 落盘条件 `:3238-3243` / `:3282-3287`；`fwd` `:3083-3085`；`model_alias` `:3090-3091`；`new_prompt` `:3308` | PASS，逐行核对无误 |
| `route` 例外形制 `:2531`（GET handler）、`:2954` / `:3384`（401 拒绝行） | PASS，三处均带 `route` |
| config 现读 | PASS。`config.json`：`upstream_error_capture=true`、`upstream_error_max_bytes=512`、`alias400_retry=true`，`absorb_engine_contract` 缺位（=关），与 §2.3 一致 |

观察项（不计 FAIL）：§2.4 称 `room`「仅见于 `_overflow_plan` / `_fit_rewrite` 内部判定与注释」略不穷举（`_ROOM_RE`、记账腿 docstring 等亦含 `room` 字样）；实质结论「账本不落 `room` 键」经全量复算属实（requests 全日 `room` 键命中 0），`room` 一律按 `262144 − 8 − prompt` 派生的口径正确。

---

## 3. §2/§3 引用与判读规则

### 3.1 ERRBODY 引用 —— PASS

- `.collab/eng/ERRBODY-COMPARE-20270101.md` §1.2 逐字段对照表：responses 超窗四字段（`message`/`type`/`param="input"`/`code="context_length_exceeded"`，code 条件性）、chat 超窗两字段（`type`+`message`，`param`/`code` 键缺位非置空）——被审件 §2.3 引用准确。
- §2.3（账本路径字段：仅 responses 落 `route`）、§2.1（`_send_fixed` 原样透传）、§1.3（非超窗 400：responses 通用兜底 `param=None`/`code=None` 四键、chat `BadBody` 两键）、§4（PTL 判别口径未证实、反向倾向证据）——被审件各处引用位置与内容对位无误。
- ERR101004 §3（两条 gate 行 `route` 皆 chat、无法 1:1 绑定不影响定谳）引用准确。

### 3.2 「当日 400 行 `upstream_error` 键集全为 `type`+`message` 两键」—— PASS

复算口径：现读 `.work/ledger/requests-2027-01-01.jsonl` 全量逐行 JSON 解析，筛选 `error == 400`，统计 `upstream_error` 在场性与 `upstream_error.error` 键集；复算时刻 2027-01-01 约 10:41:54（账本仍在追加，复算时文件 29,113 行；首次复算 29,081 行时计数已为 14，追加期间 400 计数未变）。

复算结果：`error=400` 共 **14 行**（L43、L386、L5220、L5718、L6249、L6823、L7147、L7738、L27263、L27290、L27375、L27435、L27450、L28891），`upstream_error` 全部在场，`upstream_error.error` 键集**全部为 `type`+`message` 两键**，零 `param`/`code`，且 14 行 message 均为超窗句式（`request exceeds the context window: …`）。与被审件 §2.3「14 行、全部两键、零 `param`/`code`」一致；非 `kind=gate` 行 `route` 命中 0，亦复算属实。

### 3.3 §3 判读规则表 —— **FAIL（必补 1 项限定）**，其余行 PASS

表内缺位 / 纯字符串 / `prompt` 在场但 `upstream_error` 缺位 / 同秒多条准入行四行规则正确，依据行号对位；补充边界（截断风险、非超窗 400 不适用键集判读、`model_alias` 旁证）亦正确。

**必补（改前原文 → 应改口径）**：

- 改前（§3 表「`upstream_error.error` 两键」行）：「两键（仅 `type`+`message`）→ chat 超窗形（`param`/`code` 键缺位）」；且「`route` 缺位」行称「须以 `upstream_error` 键集或 gate-events 准入行补判」。
- 问题：两键只能判「非 responses」，不能区分 chat 与 `/v1/messages`（messages 的上游错误体键集在 ERRBODY 未予对照，被审件亦无证据）；§2.1 已正确写明「`route` 缺位只能判为 chat 或 messages 二选一」，§3 表行与之不自洽——按表字面用两键补判会把 messages 行误判为 chat。
- 应改：两键行改为「两键（仅 `type`+`message`）→ 非 responses 形（超窗句式下 chat 形；chat / messages 二选一仍须 gate-events `route` 补判）」；「`route` 缺位」行改为「须以 gate-events 准入行 `route` 补判（`upstream_error` 键集仅能排除 responses，不能区分 chat / messages）」。四键行建议同步加注「超窗句式前提」（补充边界已有此限定，表内加注可防单读误用）。

---

## 4. §4 索要清单覆盖与凭据面

### 4.1 四项覆盖主线问题 —— PASS

- ① 10:11:30 `prompt=288,879` 行 + gate-events 同秒全部准入行：覆盖协议路径、错误体结构与 9,801 差额（298,680 − 288,879）逐字段比对判读。
- ② 00:08:42–00:08:43 窗口全部 LLM 主路行 + gate-events：覆盖「转投 000 本机模型」那一发；本机同窗口仅 `kind=gate` GET 行 L404（00:08:43 无行）属实，00:08:54 `002本机模型` 行（L412，`prompt=168141`）区分属实。
- ③ 10:10:04 ±10 分钟（10:00:04–10:20:04）`error=400` 全部行：覆盖交叉比对；本机同窗口三笔 400（L27375 `298680`、L27435 `294404`、L27450 `294775`）为当日 400 行中连续三笔，现读属实。
- ④ `models.json` `002终端` `maxInputTokens`/`maxOutputTokens` + `url`：已注明为客户端声明值、网关账本不记（账本仅有实际 `prompt` 读数与 message 内上限数字），参照定位正确。

四项与主线问题（协议路径、错误体结构、9,801 差额成因、00:08:42 转投那一发）一一对应，无遗漏主线；各收讫判据可执行（无行 / 无 400 时要求明确回执）。

### 4.2 凭据值误抄 —— PASS

全文 `key` 一律为显示名「陈翯」（fp、IP 同账本模板）；无 `sk-` / `Bearer` / 密码 / 真实凭据值；§4 摘录要求对 000 侧 `key` 脱敏为显示名或 `fp`。`git status` 仅被审件一 untracked 件，`.collab/outbox/REPLY-EXT-2027-01-01-0008-v3.md` 未动（§6 自证属实）。

---

## 5. 结论

- **必补 2 项**（闭合后可入仓）：
  1. §1.3：gate-events L48 键集计数「9 个」→「10 个」（清单本身无误）。
  2. §3：两键判读行与「`route` 缺位」行补 chat / messages 不可区分的限定（两键仅排除 responses，chat / messages 须靠 gate-events `route`）；建议四键行同步加注超窗句式前提。
- 其余逐项 PASS：§1 对照行全文与绑定表述、§2 全部代码锚点与 config 现读、ERRBODY / ERR101004 引用、当日 400 行键集复算（14 行全两键）、§4 四项索要覆盖与凭据面、§5 未定谳项边界、§1.4 额外发现（L27467 `prompt=96404` 成功行）。

观察项（非必补）：§2.4 `room` 出处枚举不穷举；§2.2「准入行键集见 §1.3」仅指 `admitted` 形（`queued`/`released` 键集不同，但三类事件均带 `route`）；§4-②「L404 起」宜明示窗口内仅 L404 一行。订正时可一并收紧，不阻塞入仓。

# FITMAX 调查件：fit-max-tokens 开关差异能否解释 002 报 400 / 000 成功（只读）

- 调查席：架构席（fitmax-arch）
- 日期：2026-12-31
- 性质：只读调查；零扰——未改任何代码/配置，未重启/杀任何进程，未发请求，未回显凭据。唯一写操作为本件落盘。
- 已核实前提（不重新假设）：002 本机 8787 报 `prompt (263056 tokens) + max tokens (24555) exceeds the context (262144)`；000 侧回执 EXT-2026-12-31-002（2026-12-31 22:15–22:20 +0800）称 000 引擎配置 `models[0]` 有 `fit-max-tokens=true`、`max-context=262144`，网关 config.json 无 `absorb_engine_contract` 键（默认 False），运行引擎命令行含 `--max-context 262144`，模型名形如 `…STQ-3.50…`。
- 源码面：`C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/`（002 现行加载版本）。

## 一、002 现行 fit-max-tokens 状态（现读复核）

| 项 | 现读值 | 证据 |
|---|---|---|
| 8787 监听进程 | PID 32264，`python.exe -m serve.server --engine-bin C:\Work\LLM\Basalt\runtime\basalt-v0.12.0-windows-x64\bin\basalt.exe --config C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.12.0.json` | `Get-NetTCPConnection -LocalPort 8787` + `Get-CimInstance Win32_Process -Filter ProcessId=32264` |
| 命令行 fit 开关 | 无 `--fit-max-tokens` | 同上命令行全文 |
| 实际加载配置 | `launch/glimmer-1.5-30b-0.12.0.json`：`models[0].model = …\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`，`alias = muse-glimmer-1.5-30b`，`max-context = 262144`；`engine` 段仅 `vram-reserve-mib` / `ram-reserve-mib` | 配置全文 22 行（models[0] 行 4–12、engine 行 14–17） |
| 配置内 fit 键 | **无**：模型条目与 `engine` 段均无 `fit-max-tokens` 键；`launch/` 全目录 grep 零命中；`start-basalt.bat` grep 零命中 | 配置现读 + grep |
| 默认值 | **off**：`data/flags.toml:542-544` `fit-max-tokens.flag = {action = "switch", scope = "entry"}`、`default = "off"`；解析链 `serve/config.py:892-894`（argparse 默认取自 flags.toml）、`serve/config.py:35,333-334`（scope=entry → 模型条目或 `engine` 段可设）、`serve/service_core.py:319`（`fit_max_tokens: bool = False`） | flags.toml:542-544；config.py；service_core.py:319 |
| **结论** | **002 现行 fit-max-tokens = OFF** | 上述合取 |

与此前 `CTX400-INVEST-20261231.md` 的引用（配置无键、flags.toml 默认 off）**一致**，本轮现读复核通过，无出入。

## 二、引擎源码：fit-max-tokens 到底做什么（0.12.0 serve 层）

### 2.1 fit 只动 max_new，不动 prompt / messages

fit 的唯一落点是 `PromptText.clip` 布尔位，构造点全部形如 `clip=unset or self.fit_max_tokens`：

- 文本路径：`serve/service_prompt.py:325`（`_prepare_text`）；
- ids 路径：`serve/service_prompt.py:446-466`（`_fit`）；
- 原始补全：`serve/handler_raw.py:203, 403`；续写流：`serve/service_stream.py:91`。

`clip` 的语义（`serve/prompt.py:78`）："max_new is a cap: cut to the room the context leaves"。裁剪只发生在计数结算点 `PromptText.settle()`（`prompt.py:144-155`）：

```python
room = ctx - CTX_SLACK - n          # CTX_SLACK = 8，prompt.py:14
if self.clip:
    if room < 1: raise room_error(n, ctx)
    max_new = min(max_new, room)
elif max_new > room:
    raise overflow_error(n, max_new, ctx)
```

ids 路径 `_fit`（`service_prompt.py:457-465`）同构：`room < 1` 抛 `room_error`；`max_new > room` 时 fit 则 `log_shortening(...)` 后 `max_new = max(1, room)`，不 fit 则抛 `overflow_error`。`PromptText` 的 `text` 字段全程原样（`prompt.py:73`），无截断、无摘要、无改写；`room_error` 文案明写 "requests are never truncated"（`prompt.py:40-43`）。裁短时仅打印一条日志 `max_tokens {asked} shortened to {cap}…`（`prompt.py:35-37`）。

### 2.2 room ≤ 0（prompt 本身超窗）：报错，不裁 max_tokens 到 0，不截断 prompt

- 文本路径 `settle()`：`clip=True`（fit 开）时 `room < 1` → `raise room_error(n, ctx)`（`prompt.py:148-150`）。本单 `room = 262144 - 8 - 263056 = -920 < 1` → **fit 开时照样 400**，只是文案换成 `room_error`（"leaves no room to answer in the context …; requests are never truncated"），而非 `overflow_error`。
- ids 路径 `_fit`：`fit and room < 1` 进入首分支，`room < 1` → `raise room_error`（`service_prompt.py:457-459`），同样 400。
- **不存在"把 max_tokens 砍到 0"的分支**：`settle()` 的 `min(max_new, room)` 与 `_fit` 的 `max(1, room)` 都在 `room ≥ 1` 的守卫之后执行，产出恒 ≥ 1。源码中没有任何 fit 分支把 max_new 置 0。
- **"0 / 缺省 = 不限" 是入口语义，与 fit 无关**：`service_prompt.py:322-324`：请求缺 `max_tokens` 或 ≤ 0（`unset`）时，入口先把它翻译为 `max_new = ctx - CTX_SLACK`（262136）并强制 `clip=True`——即"不限"在本实现里被表达为"整窗上限 + 可裁短"，不是 0、不是下游默认。`handler_raw.py:199-201`、`service_stream.py:85-90` 同构（`max(1, …)` / `else 4096` 兜底）。因此即便某处出现 0，也会在入口被替换，不会以 0 进入结算。

### 2.3 报错文案 "at most N here" 与 fit 分支的衔接

`overflow_error`（`prompt.py:46-54`）：`room = ctx - CTX_SLACK - n`，文案尾段 `Send a smaller max_tokens (at most {max(0, room)} here), or start the server with --fit-max-tokens … to shorten it to the room left`。本单 room = -920 → `max(0, -920) = 0` → 打印 "at most 0 here"，与 002 实报原文逐字吻合。

衔接关系：`overflow_error` 仅在 **fit 关且 `max_new > room`** 时产生（`prompt.py:152-153`）；文案里的 fit 建议针对的是 `0 < room < max_new` 的情形——开 fit 后 `settle()` 走 clip 分支把 max_new 裁到 room、正常出答。**当 room ≤ 0 时，fit 建议是无效的**：开 fit 后报错从 `overflow_error` 切换为 `room_error`，状态码仍 400。引擎 ERR 侧的 `context_overflow` 也经 `PromptText.explain()`（`prompt.py:162-168`）映射回同一 `overflow_error` 文案，口径一致。

## 三、模型 / tokenizer 差异核

| 项 | 002（本机现读） | 000（仅回执已给信息） |
|---|---|---|
| 模型文件 / 名 | `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`，alias `muse-glimmer-1.5-30b` | 形如 `…STQ-3.50…`（回执原文，未给全名） |
| max-context | 262144（配置 + 引擎命令行双处） | 262144（回执） |
| tokenizer | 内嵌于 `.basalt` 包（单文件 19,307,681,444 字节），serve 层从包加载 | 未给 |

- 002 本仓内 grep `STQ` 零命中；000 侧无任何本机可读的配置/模型包/引擎注册信息。
- 两侧模型名属于不同命名族（Glimmer-1.5-30B vs `…STQ-3.50…`），**同一模型 / 同一 tokenizer：未证实**（按任务口径，无法本机证实即标未证实）。即便模型不同，fit 语义由 serve 层代码决定（§二），与具体模型无关；模型差异只可能影响分词数本身。

## 四、结论

**fit 开关差异单独不能解释"同一任务在 002 报 400、在 000 成功"。**

- 若两边收到的 prompt 分词数相同（都 263056、room = -920），fit=true 时 000 侧同样 400——文案从 `overflow_error` 变为 `room_error`（`prompt.py:148-150` / `service_prompt.py:457-459`），不生成任何 token。fit 只在 `0 < room < max_new`（prompt 能进窗、只是输出上限超窗）时把 max_new 裁到 room 而不拒单。
- 因此 000 侧成功 ⟹ 000 实际发往引擎的 prompt 必然比 263056 短（或其分词数本身 < 262136），即压缩/改写发生在引擎与网关 fit 机制之外的上游（客户端/harness 侧最可能），或 000 侧请求体与 002 侧本就不同。fit 差异只是 002 报错文案与 000 行为差异的伴随现象，不是充分解释。
- 002 现行 fit=OFF 已现读复核，与 CTX400 引用一致；开 fit 只能治 max_tokens 超窗型 400，治不了本单型 prompt 超窗型 400（与 CTX400 §五一致）。

## 五、未证实项（6 项）

1. 000 实际发往引擎的 prompt 分词数（是否 < 262136）——需 000 侧引擎 PT 行 / 账本核，本机不可达。
2. 000 模型 `…STQ-3.50…` 与 002 `Muse-Glimmer-1.5-30B-NVFP4-DFlash` 是否同一模型 / 同一 tokenizer——本机无 000 模型包与配置，无法证实。
3. 000 引擎版本（回执未给）——fit 语义锚定 0.12.0 serve 层源码；若版本不同需复核其 fit 分支。
4. 000 客户端 / harness 是否做了上下文压缩、阈值与版本差异——回执未含。
5. 002 侧 `max_tokens (24555)` 的填入方——引擎与本机代理均无产生点（沿用 CTX400 §三未证实结论）。
6. `basalt.exe` 二进制内部对 `clip=1` 的最终裁剪是否与 serve 层 `settle()` 完全一致——只读到 serve 层 `clip=1` 传递（`engine/process_batch.py:99-100`、`engine/process_solo.py:119-120`），未反汇编引擎；但 PT 后 serve 层已先行结算，引擎侧 ERR 亦映射回同一文案（`prompt.py:162-168`），该项不影响本结论。

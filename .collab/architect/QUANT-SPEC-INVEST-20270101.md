# 量化规格差异只读调查：NVFP4 vs “SQT 3.50”（早期记录写作 “STQ-3.50”，写法未定谳，本件不归一）

- 调查席：架构席（quant-spec-arch）
- 日期：2027-01-01
- 性质：只读调查。未编辑/保存/重启任何进程，未发任何请求，未回显任何凭据。
- 范围：本机 `C:/Work/LLM/Basalt/`（运行时 `runtime/basalt-v0.12.0-windows-x64/`、启动配置 `launch/`）与本仓 `models/llm/Basalt-pack/` 权重包；000 侧材料本机不存在，凡涉 000 侧一律标“未核实”。
- 术语纪律：用户所称 000 侧 “SQT 3.50” 与早期记录 “STQ-3.50” 写法未定谳，本件并列引用、不擅自归一；“量化规格”在本件中指权重包内张量量化格式（区别于 `kv` 缓存格式，见 §2.3）。

## 结论先行

1. **量化规格不改分词器、不改 token 数。** 本机分词器（`vocab.json`/`merges.txt`/`token_type.json`/`tokenizer.json`/`chat_template.jinja`）是打包在 `.basalt` 文件内部的独立 `tokenizer/*` 段，与装权重张量的 `gguf` 段物理分离（`serve/engine/modelfile.py:1-2, 63-70`；`tools/model_file.py:331-401` 段表结构）。现读实证：本机两枚 NVFP4 包（`…-NVFP4-DFlash.basalt` 与 `…-NVFP4.basalt`）的全部 5 个 `tokenizer/*` 段 SHA-256 逐一全等，而 `gguf` 段字节数分别为 19,275,161,600 与 17,404,715,008、meta 段也不同——张量内容随变体而变，分词器段不随之变。计数路径上，引擎以 GENT 接收渲染文本并回 PT 行结算真实分词数（`serve/prompt.py:1-5`；`serve/engine/process_solo.py:235-239`），`settle()` 仅以 `ctx - CTX_SLACK - n` 判 room（`serve/prompt.py:144-155`），全链无任何量化分支。因此**假设 tokenizer 相同，同一 messages 渲染出的 prompt token 数必然相同，与权重量化格式无关**（机制推断，依据见 §3.1；“3.50 类包的 tokenizer 段是否与本机一致”属未核实，见 §4）。
2. **量化不能解释“本机 prompt=268,247 报 400、000 侧 99,233 成功”。** 差额 169,014 token 是输入文本长度差，不是计数口径差：若两请求 messages 相同，分词数应相同，不会出现 268,247 与 99,233 两种读数。更可能的原因是**两请求实际送达的 messages 不同**——即客户端 PTL（prompt-too-long）压缩后保留的历史不同（机制推断；PTL 链本身 000 侧未核实，见 §3.3）。另有一个与量化无关的次要混淆变量：若 000 侧 `max-context` 启动值大于本机 262,144，同一 268,247 的 prompt 亦可能在 000 侧不超窗（本机包 meta 内模型固有 `museglimmer.context_length = 1048576`，现读值；但 000 侧 launch 未核实）——该变量能解释“同 prompt 一侧 400、一侧成功”，解释不了 99,233 与 268,247 的计数差。
3. **本机 400 样例本身与量化无关。** `launch/glimmer-1.5-30b-0.12.0.json:8` 现读 `max-context = 262144`；`prompt.py:14` `CTX_SLACK = 8`，故 `room = 262144 - 8 - 268247 = -6111 < 1`，`settle()` 在 `clip` 分支直接抛 `room_error`（`prompt.py:148-150`）。`fit-max-tokens` 只裁 `max_new`（`prompt.py:151` 的 `min(max_new, room)`），room 已为负时无可裁——与任务背景“fit 只裁 max_tokens、不救 prompt 本身超窗”一致。本机 launch 现读 `fit-max-tokens: true`（`launch/glimmer-1.5-30b-0.12.0.json:17`），该样例仍 400 正是此机制的预期表现。`data/flags.toml`（运行时目录下，见 §2.2）中**无任何与权重量化挂钩的开关**，亦无 `SQT`/`STQ`/`3.50` 字样；唯一名为 `kv` 的量化开关是 KV 缓存存储格式（`flags.toml:67, 75`），本机取 `int8`，影响显存占用与 KV 池 room 拒绝（`prompt.py:57-59` 的 `context_kv_room`），不影响分词计数；本样例 prompt 已超硬上限，KV 格式与否均不改变该结论。

## 1. 本机分词器从哪里加载：`.basalt` 内部段，非独立文件

### 1.1 加载链（file:line 锚点）

- `serve/engine/modelfile.py:1-2` 模块头明示：“Nothing is unpacked: the tokenizer is read from its sections into memory”——不解包，分词器从 `.basalt` 文件的段（sections）读入内存。
- `serve/engine/modelfile.py:63`：`TOKENIZER_SECTIONS = ("vocab.json", "merges.txt", "token_type.json", "tokenizer.json", "chat_template.jinja")`。
- `serve/engine/modelfile.py:66-70`：`tokenizer_files(mf)` 只从 `mf.read("tokenizer/" + n)` 取上述段，缺 `tokenizer/vocab.json` 即抛 `ValueError`；不存在从仓外目录读分词器的分支（唯一目录分支是 mock 引擎，见下）。
- `serve/engine/modelfile.py:100-124`：`model_config()` 打开 `ModelFile(path)`，`cfg["tokenizer"] = tokenizer_files(mf)`（:124），与 `args = ["--model", path]`（:110）并列——服务器侧分词器与引擎侧模型同源于同一 `.basalt` 文件。
- `serve/server.py:304`：`TOKENIZER_NEEDED = ("vocab.json", "merges.txt", "token_type.json")`；`serve/server.py:312-324` `tokenizer_of(files)` 由上述三件 + `tokenizer.json` 的 `pre` 字段（缺省 `"qwen35"`）构建 `ST.Tokenizer`；`serve/server.py:409-427` `build_model()` 在非 mock 时用 `cfg["tokenizer"]`（即包内段）构造 `tok`，仅 mock 引擎走 `--tokenizer` 目录分支（:410-412）。
- `serve/server.py:500-501`：聊天模板优先取包内 `chat_template.jinja`，缺失才用运行时捆绑的 `serve/chat_template.jinja`。
- 计数实际路径：`serve/service_prompt.py:310-325` `_prepare_text()` 先 `render_text(messages, …)` 渲染，再以 `PromptText(self.tok, text + tail, …)` 交引擎分词；`serve/prompt.py:1-5` 明示“the engine tokenizes it (GENT) instead of the server”；`serve/engine/process_solo.py:235-239` 收到引擎 `PT` 行后 `text.set_counted(int(f[1]), int(f[2]), self.max_context)`；`serve/prompt.py:84-92` 的 `ids()` 仅为需要 id 的路径用服务器侧同源 tokenizer 复算。

### 1.2 现读实证：分词器段与张量段分离

对本机两枚 NVFP4 包只读枚举段表并计算 `tokenizer/*` 段 SHA-256（未解包、未改动文件）：

| 段 | `…-NVFP4-DFlash.basalt`（launch 现用） | `…-NVFP4.basalt` |
|---|---|---|
| `tokenizer/chat_template.jinja` | 17,034 字节，`ea996e9c9830d740c1527fbd51a3dd88ef2633bbfce9a6e969b2d617af5f5be3` | 17,034 字节，`ea996e9c9830d740c1527fbd51a3dd88ef2633bbfce9a6e969b2d617af5f5be3` |
| `tokenizer/merges.txt` | 5,431,037 字节，`c764d0b89fe342cb9c0fe69cd027ef70b0318fd9ce80a6c8fedb98c848768f51` | 5,431,037 字节，`c764d0b89fe342cb9c0fe69cd027ef70b0318fd9ce80a6c8fedb98c848768f51` |
| `tokenizer/token_type.json` | 606,144 字节，`b7cc55d74bfd62384abf68ab165e771aa4150ca22d8b84416684f74cee7072ed` | 606,144 字节，`b7cc55d74bfd62384abf68ab165e771aa4150ca22d8b84416684f74cee7072ed` |
| `tokenizer/tokenizer.json` | 703 字节，`2f50abc3c168abd7138a3f6fffc197d0adf102d1b72b20a1c77769cf23117ccb` | 703 字节，`2f50abc3c168abd7138a3f6fffc197d0adf102d1b72b20a1c77769cf23117ccb` |
| `tokenizer/vocab.json` | 4,442,420 字节，`a22c018797d1e8b9fffb71950110a0bde98647c46972dff8e72bc8d896de98fa` | 4,442,420 字节，`a22c018797d1e8b9fffb71950110a0bde98647c46972dff8e72bc8d896de98fa` |
| `gguf`（张量段） | 19,275,161,600 字节 | 17,404,715,008 字节 |
| `meta` 段 | 9,688,740 字节 | 9,670,874 字节 |

结论：两个权重变体的张量段与 meta 段不同，分词器 5 段字节数与哈希全等。**量化/变体差异落在 `gguf`/`meta` 段，分词器段与之正交**（已证实：本机两 NVFP4 包之间）。

### 1.3 量化类型是否随之改变分词器或分词结果

- 机制上否：分词器的全部输入是 `tokenizer/*` 段（`vocab.json` 词表、`merges.txt` 合并表、`token_type.json` 类型、`tokenizer.json` 的 `pre` 预分词类型，`server.py:312-324`），以及渲染模板 `chat_template.jinja`。权重量化格式只存在于 `gguf` 张量段与 `meta.gguf_kv` 的量化元数据中（本机包现读：`general.file_type = 45`、`general.quantization_version = 2`、`general.architecture = 'museglimmer'`、`museglimmer.vocab_size = 202048`；`tokenizer.json` 现读 `pre = "museglimmer"`、`vocab_size = 202048`、`n_merges = 439802`）。计数代码中没有任何读取 `file_type`/`quantization_version`/张量格式的分支（`prompt.py`、`service_prompt.py:310-329`、`process_solo.py:235-239` 全链已核）。
- 诚实边界：以上证实的是“分词器段与张量段分离、计数代码无量化分支”。“000 侧 3.50 类包的 `tokenizer/*` 段是否与本机逐哈希一致”**未核实**——本机没有 3.50 类包可比。理论上若 3.50 类包是另一条转换链产出，理论上可能（但无本机证据支持）携带不同的 `tokenizer.json`/`chat_template.jinja`；定谳需 §4 的材料。

## 2. 本机 launch 配置与 `flags.toml` 现读

### 2.1 `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.12.0.json` 全文现读（23 行，无凭据字段）

```json
{
 "version": 2,
 "models": [
  {
   "model": "C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt",
   "alias": "muse-glimmer-1.5-30b",
   "gpu": "0",
   "max-context": 262144,
   "kv": "int8",
   "vision": "dynamic",
   "max-running": 8
  }
 ],
 "engine": {
  "vram-reserve-mib": 700,
  "ram-reserve-mib": 2048,
  "fit-max-tokens": true
 },
 "server": {
  "host": "127.0.0.1",
  "port": 8787
 }
}
```

要点：模型文件名含 `NVFP4-DFlash`（:5）；上限 `max-context = 262144`（:8）；`kv = "int8"`（:9，KV 缓存格式，非权重量化）；`fit-max-tokens = true`（:17）。同目录 `glimmer-1.5-30b-0.10.0.json` 现读除缺 `fit-max-tokens` 外其余字段相同（模型/上限/kv 皆同），故 0.12.0 相对 0.10.0 的实例配置差异仅此一项。

### 2.2 `flags.toml` 的位置与性质

- 任务口径写作 `data/flags.toml`；现读澄清：该文件在**运行时目录** `C:/Work/LLM/Basalt/runtime/basalt-v0.12.0-windows-x64/data/flags.toml`（120,873 字节），`serve/flag_table.py:1, 15` 明示其为“every flag and config key of `basalt`, `basalt-bench` and the server, declared once”，`PATH = ROOT / "data" / "flags.toml"`；`serve/config.py:30` 以 `ENGINE_FLAGS = flag_table.load()["engine"]` 载入。它是**引擎/服务器标志的声明目录**（schema），不是实例开关值；实例取值在 launch JSON（§2.1）与命令行。
- `C:/Work/LLM/Basalt/data/`（顶层）现读无 `flags.toml`（仅 `bench/`、`profiles/`、`expert-profile-notag.bin`），勿混淆。

### 2.3 与量化挂钩、可能影响 max-context / token 计数 / 截断的开关盘点

逐项 grep `flags.toml`（`quant|nvfp|SQT|STQ|3\.50`、`context`、`truncat` 等）结果：

| 开关 | 位置 | 是否影响 token 计数 / 上限 / 截断 | 说明 |
|---|---|---|---|
| `max-context` | `flags.toml:115-117` | **影响上限**：KV/状态容量，默认 8192；`serve/engine/process.py:224-225, 340` 取引擎 READY 报告的 `--max-context` 为 `max_context`，`settle()` 以此为 ctx | 本机实例值 262,144（launch :8）。权重量化不改此值；实例配置可改。 |
| `fit-max-tokens`（任务排除项，仅登记） | `serve/service_prompt.py:325-328, 457-465`；`serve/service_core.py:327` | 影响 `max_new` 裁剪，不影响 prompt 计数；room < 1 时仍抛 `room_error` | 本机已开（launch :17），见结论 3。 |
| `kv` | `flags.toml:67-75` | **不影响分词计数**；影响 KV 池容量与 `context_kv_room` 拒绝（`prompt.py:57-59`） | 取值含 `nvfp4`（KV 4-bit，`flags.toml:70`）等，但这是**缓存**格式，与权重包文件名里的 NVFP4 含义不同。本机 `int8`（launch :9）。 |
| `kv-resident` / `kv-disk` / `kv-pool` | `flags.toml:78, 81` 等 | 不影响分词计数；影响 KV 驻留/落盘与池容量 | 本机 launch 未设，取声明缺省。 |
| `answer-room` | `flags.toml:689-691`；`serve/service_core.py:500-505` | 影响思考预算内保留的输出 token，不影响 prompt 计数与超窗判定 | 本机 launch 未设，取 `auto` 缺省。 |
| `max-new` | `flags.toml:112-114` | 输出上限，`settle()` 的另一判据 | 请求侧 `max_tokens`，非配置开关。 |
| 权重量化开关（`quant` / `SQT` / `STQ` / `3.50`） | **全文 grep 零命中** | — | 权重量化是包内 `gguf` 段内容（`meta.gguf_kv.general.file_type` 等），不是运行时标志；无开关可切换。唯一出现 `nvfp4` 作权重量化语义的是 `dmtp-weights`（`flags.toml:251-252`，drafter 投影，choices `bf16`/`nvfp4`，仅 `qwen4exp` 模型），与 glimmer 无关。 |

## 3. 判定：仅量化不同时，同一 messages 的 prompt token 数是否相同？

### 3.1 已证实

- 分词器与模板来自 `.basalt` 的 `tokenizer/*` 段，与 `gguf` 张量段分离（§1.1、§1.2 哈希实证）。
- 计数链（渲染 → GENT → 引擎 PT → `settle()`）中没有任何量化输入（§1.1、§3.2）。
- `settle()` 的超窗判据只依赖 `n`（分词数）、`max_new`、`ctx` 与 `clip`（`prompt.py:144-155`）；`clip` 只由 `fit_max_tokens` 或 `max_new` 未设决定（`service_prompt.py:325`）。
- 本机两 NVFP4 包分词器段哈希全等（§1.2）——同量化家族内变体不改分词器。

### 3.2 机制推断（有代码锚点、无 3.50 类包实测）

- **假设两包 `tokenizer/*` 段（5 段）与渲染模板相同，同一 messages 的 prompt token 数必然相同**，权重量化格式（NVFP4 或 3.50 类）不进入任何计数环节。理由：计数输入集合 = {渲染文本（含模板）、vocab/merges/token_type/pre}，量化元数据不在集合内。
- 因此“同一请求在本机报 400、在 000 侧成功”若真为**同一 messages**，量化不是合理解释；候选解释收窄为：(a) 000 侧 `max-context` 启动值更大（同 prompt 可容纳）；(b) 000 侧 `tokenizer/*` 段或模板不同（计数口径不同，需 §4 材料证伪/证实）；(c) 两请求并非同一 messages（见 §3.3）。

### 3.3 99,233 vs 268,247 差额的归属

- 算术：`268247 - 99233 = 169014`；`262144 - 8 - 268247 = -6111`（本机超窗）；`99233 + 24000 = 123233 ≤ 262136`（000 侧所称 in/out 在 262,144 上限下也容得下，故“99,233 成功”本身不要求 000 侧上限更大）。
- **若两请求 messages 相同，同一分词器不可能给出 268,247 与 99,233 两种计数**（§3.2）。差额 169,014 只能来自送达文本不同或分词器/模板不同。任务背景已坐实本机侧该请求 prompt 本身超 262,144 硬上限；000 侧 00:08:43 的 99,233 在两日账本查无此行（归属未定谳，本件不复核账本）。在“双方同为 WorkBuddy 5.14.2、Basalt 0.12.0、权重 muse glimmer 1.5 30b”前提下，分词器/模板同源的先验较高，**差额更可能来自客户端 PTL 压缩后保留的历史不同**：即本机侧送达的是未压缩（或压缩不足）的长历史，000 侧送达的是经 PTL 压缩、摘要替换后的短历史。量化格式与 PTL 压缩行为无代码关联（PTL 在客户端/网关侧，Basalt 计数链只认渲染文本），故量化既不能产生 169,014 的差额，也不能解释压缩与否的差异。
- 诚实标注：PTL 链是否在本机/000 侧以何种参数触发、00:08:42→00:08:43 两侧送达的 messages 是否确有差异——**未核实**（本机无 000 侧客户端日志，见 §4）。“更可能”系机制推断，非定谳。

### 3.4 无法从本机判定

- 000 侧所用 `.basalt` 包的确切文件名、量化格式的真实含义（“SQT 3.50”/“STQ-3.50”写法未定谳，语义未核实）。
- 000 侧包的 `tokenizer/*` 5 段哈希与本机是否一致；其 `tokenizer.json` 的 `pre`、`chat_template.jinja` 是否一致。
- 000 侧 launch 配置的 `max-context`、`kv`、`fit-max-tokens` 取值。
- 000 侧 00:08:43 “99,233 进 / 24,000 出成功续跑”对应的请求体与客户端 PTL 链。

## 4. 能定谳 000 侧的材料清单（索取项）

以下材料齐备后，§3.2 的机制推断可升级为定谳；缺任一项，对应结论保持“未核实”：

1. **000 侧 launch 配置全文**（对应本机 `launch/glimmer-1.5-30b-0.12.0.json` 的同位文件）：定谳 `model` 文件名、`max-context`、`kv`、`fit-max-tokens` 是否与本机同值——排除 (a) 上限混淆变量。
2. **000 侧模型包确切文件名与包内 `meta` 量化字段**：文件名（是否含 `3.50`/`SQT`/`STQ` 等字样）、`meta.gguf_kv.general.file_type` / `general.quantization_version`，以定谳量化格式的真实含义与写法归一问题。
3. **000 侧包的 `tokenizer/*` 5 段 SHA-256**（按 §1.2 同法只读计算，不解包）：与本机表逐一比对——全等则排除 (b) 分词器/模板口径差异，计数差只能归因于输入文本不同；不等则定位到具体段（`vocab.json`/`merges.txt`/`token_type.json`/`tokenizer.json`/`chat_template.jinja`），再分段复核。
4. **000 侧 00:08:42→00:08:43 客户端日志的 PTL 链**：压缩触发点、压缩前后 messages 长度（token 数）、摘要替换记录；并附 00:08:43 请求的 `prompt_tokens`/`completion_tokens` 账本行或上游回执——定谳 99,233 的归属与“输入文本不同”假设。
5. **本机 00:08:18 样例的同位证据（可选补强）**：网关/上游回执中该请求的 `prompt_tokens = 268247`、`max_tokens = 24555` 与 400 报文原文，锁定本机侧计数与拒绝判据（本件已凭任务背景坐实数值，报文原文未复核）。
6. **000 侧 Basalt 运行时版本与 `serve/prompt.py` 计数链是否与本机 0.12.0 一致**（如有本地改动，附 diff 或文件哈希）：排除引擎侧计数逻辑分叉。

## 附：核查方法与纪律自证

- 只读操作：文件读取、目录枚举、对 `.basalt` 段表的只读枚举与 `tokenizer/*` 段 SHA-256 计算（`tools/model_file.py` 的 `ModelFile` 只读路径，未解包、未写缓存；运行 Python 时置 `PYTHONDONTWRITEBYTECODE=1` 防写 `__pycache__`）。未编辑/保存/重启任何文件或进程，未发任何请求，未回显任何密钥/凭据。
- 锚点纪律：结论中的计数、加载、上限与开关主张均带 `file:line` 或现读值；凡本机无据者一律写“未核实”，不臆断 000 侧状态。
- 写入面：仅新增本调查件 `.collab/architect/QUANT-SPEC-INVEST-20270101.md`（架构席写域），未触其他文件。

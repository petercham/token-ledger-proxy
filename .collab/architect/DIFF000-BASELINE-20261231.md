# DIFF000 调查件：本机基线 + 000 侧只读比对方案（只读调查）

- 调查席：架构席（diff000-arch）
- 日期：2026-12-31
- 性质：**只读调查**。本轮唯一写操作＝新建本件；未改任何代码/配置、未重启或杀进程、未 POST、未带 key、未回显任何凭据值。
- 基线 HEAD（现读）：`078ce469f464297dfd832bb34a1f9eef79e0685d`（2026-12-31 18:50:59+08:00，`HEAD == origin/main`，实测一致）。工作树另有两件未跟踪调查件（`CTX400-INVEST-20261231.md`、`EMBVENV-INVEST-20261231.md`），与本件无关。
- 前置件：`.collab/architect/CTX400-INVEST-20261231.md`（8787 上下文 400 计数矛盾只读定位）。本件 §一中标注"沿用 CTX400 现读"的项，本轮未重读，以前置件为准。

## 〇、已给事实的来源标注（本机不可复核部分）

下列事实由主理人转述 000 侧运行维护方报告，**本机未复核**（000 侧对象不在本机仓：实测 `git cat-file -t 4a423f7c…`＝对象缺失；分叉基 `1063952ca64760484740ab2ef4101d674bfcb874` 在本机在册，`git cat-file -t`＝commit，`git log -1`＝`1063952 merge: remote commits into local line`）：

| 事实 | 来源 |
|---|---|
| 000 本地 HEAD＝`4a423f7c481579bd125ddd7e28f0a70861de29e5`（tree `72ee772d…`，parent `f9cebda…`，作者 petercham），运行代码与该 commit 逐字节一致（`git diff HEAD` 为空） | 000 侧报告（未复核） |
| merge-base＝`1063952ca64760484740ab2ef4101d674bfcb874`；000 本地 11 个独占提交，远端 647 个独占提交；`git push --dry-run` 实测 non-fast-forward 被拒；远端 `main=078ce46` 从未包含 `4a423f7` | 000 侧报告（未复核） |
| 现象：同一任务、同一请求发本机 8080→8787 报 400「prompt 263056 + max_tokens 24555 exceeds 262144」；原封不动改发 000 侧则完成上下文压缩并处理成功 | 用户/主理人转述（未复核） |

**处置红线（主理人已定，本件沿用）**：000 侧不许 push、不许合并 647 个提交（与压缩问题无关、风险大）；只做只读比对。

## 一、本机基线：压缩相关关键词现读

### 1.1 检索口径

范围：`gateway/`（含全部 `.py` 与 `benchmark-registry.json`）、`plugins/`（全部文件）、`bootstrap.py`、`config.json.example`、`config-examples/`（两份样例）。模式（大小写不敏感）：

```
compress|compaction|summar|truncat|compact|fit[-_ ]max[-_ ]tokens|absorb_engine_contract|max_tokens|max_completion_tokens|prune|history.*cut|context.*window|overflow
```

本机实机配置 `config.json` 另以"键名全表 + 目标键在否"方式核（只读键名，不回显值；凭据类键不输出）。

### 1.2 命中清单（逐文件，含判定）

**`gateway/collector_proxy.py`——全部命中，均为"超窗处置/记账截断"，无一处改写 prompt 内容：**

| 行 | 命中 | 判定 |
|---|---|---|
| 41 | 注释：ledger row marked `body_truncated` | 响应体记账截断，非 prompt |
| 2188 | 注释：`absorb_engine_contract` 配置旗标（默认 false＝纯透传） | 开关声明 |
| 2196–2197 | `_ROOM_RE` / `_FIT_RE`：引擎超窗 400 文案锚点正则 | 400 后解析，非转发改写 |
| 2200 | `def _overflow_plan(...)` | 400 后判定 fit/synth/None |
| 2234–2263 | `def _overflow_prompt_tokens(...)` | 从 400 文案解析真实 prompt token 数落账本 |
| 2266–2271 | `_anthropic_overflow(...)` | /v1/messages 超窗文案合成 |
| 2274–2298 | `def _fit_rewrite(...)`：仅把 max 字段（chat `max_completion_tokens` 优先、否则 `max_tokens`；messages `max_tokens`；responses `max_output_tokens`）置为引擎回传余量 | **唯一的 max_tokens 改写点，且只在 400 后重放** |
| 2804–2835 | `_pump` 响应体 `truncated` 记账 | 响应体截断，非 prompt |
| 2872 | `_pass_post` 内 `absorb_engine_contract` 闸（现已注释为 dead leg：`/v1/responses` 已改走主路径） | 开关闸 |
| 2881–2893 | `_overflow_plan` / `_fit_rewrite` 调用（dead leg 内） | 同上 |
| 2983 | `_absorb = bool(cfg.get("absorb_engine_contract"))`，每请求读一次 | 开关读点 |
| 3045、3180–3304 | `truncated` / `body_truncated` / `gzip.decompress` / `_overflow_prompt_tokens` 落账 | 响应体/账本，非 prompt |
| 3109–3127 | 主路径 400 后：`plan` 为 fit 时 `_fit_rewrite` 改 max 并单发重放，`rec["fit"]` 落账 | 唯一执行改写点（gated） |
| 3267–3294 | 400 后 `_overflow_plan` / `_anthropic_overflow` / `_overflow_prompt_tokens` | 文案合成 + 记账 |

**`gateway/benchmark-registry.json:34`**——"all 6 routes ran to max_tokens" 的历史运行记录字符串。非功能。

**`gateway/` 其余文件**（`switch_proxy.py`、`ledger_watchdog.py`、`gate_registry.py`、`keyauth.py`、`plugin_bootstrap.py`、`plugin_registry.py`、`env_probe.py`、`env_profile.py`、`paths.py`、`hook_registry.py`、`keys_pull.py`、`keybook_tool.py`、`observability_container.py`、`safeload_probe.py`、`stdio_tee.py`、`watchdog-launcher.py` 等）：**零命中**。

**`plugins/`——全部命中为误报（权重文件名/错误文案/结果字段）：**

| 文件:行 | 命中 | 判定 |
|---|---|---|
| `comfy_split/media_profile.py:29, 68` | "compression"（StableCascade 附加轴注释） | 介质剖面注释，非对话上下文 |
| `comfy_split/mmd_weights.yaml:61–76` | `*_pruned_*` 权重文件名 | 量化权重命名，非截断 |
| `comfy_split/offline_derive.py:186` | `"summary: "` 日志行 | 派生摘要日志 |
| `comfy_split/split_gateway.py:174, 4587–4606, 5985–6011` | `summary` 字段（回包字段透传） | 结果汇总字段 |
| `comfy_split/split_gateway.py:1191, 1220, 1240, 3737` | 错误文案 `[truncated]` 尾标 / `"header truncated"` | 日志/错误文本截断 |

**`bootstrap.py`：零命中。**

**`config.json.example`**：`:13` `"absorb_engine_contract": false`；`:29` 的长注释中含 `absorb_engine_contract`（rev17n 说明）与 `upstream_error_max_bytes`（上游错误报文截断上限，非 max_tokens）。无其他压缩/上下文键。

**`config-examples/windows-5090-single-gpu.json`、 `config-examples/ubuntu-pro5000-4090-dual-gpu.json`：零命中**（两份均无 `absorb_engine_contract` 键 → 缺位取 False）。

### 1.3 转发函数当前行为锚点（现读，`collector_proxy.py`）

首发转发路径（主路径 `do_POST` 对话腿）：

| 锚点 | 行为 |
|---|---|
| `:3002–3008` 入口别名改写 | 仅当 `kind == "openai"` 且 `alias400_retry` 为真、谓词全真时，`_rewrite_model`（`:2362–2369`）把 `model` 置为 canonical，**只动 model 一个键，其余键逐字保留** |
| `:3024–3030` | 仅当 `force_include_usage` 且 `kind == "openai"` 且 `stream is True` 时补 `stream_options.include_usage = True` |
| `:3032` | 仅在已改写 model 但未补键时单次重新编码 `body` |
| `:3077` | `urlreq.Request(up, data=body, …)` 首发 |
| `:2839–2845` `_pass_post`（非对话端点） | 原始 `body` 字节直发，无解析 |
| 全文 `req_obj[` 赋值点 | **仅 `:3029`（`stream_options`）一处**；全文无 `messages` 赋值、无 `max_tokens`/`max_completion_tokens`/`max_output_tokens` 赋值（后者只出现在正则 `:2197`、文案合成 `:2271`、键名元组 `:2280–2284` 与 `_fit_rewrite` `:2295–2297`） |

结论：**首发转发对 `messages`、`max_tokens`、`max_completion_tokens`、`max_output_tokens`、`tools` 零改写**。`max_tokens` 的唯一改写是 `:3118` 的 `_fit_rewrite`，且 gated 在 `absorb_engine_contract` 且仅在收到引擎 400 后执行一次重放。

### 1.4 本机配置开关现读（键名/布尔值，不含凭据）

- 本机 `config.json` 顶层键全表现读：**无 `absorb_engine_contract` 键**（缺位 → `bool(cfg.get(...))` = False）；`upstream=http://127.0.0.1:8787`、`listen=0.0.0.0:8080`；`guard_services` 中 `llm-basalt`（8787）`enabled=1`、`llm-strata`（8787）`enabled=0`。
- 模板 `config.json.example:13` 显式 `false`。
- 引擎侧 `fit-max-tokens`：本轮未重读引擎 launch 配置（该文件在仓外 `C:\Work\LLM\Basalt\launch\`）。沿用 CTX400 现读结论：launch 配置 engine 段与模型条目均无该键、`start-basalt.bat` 无 `--fit-max-tokens`、`flags.toml` 默认 `off`。**本轮以此为既有事实引用，不冒充本轮复核**；000 侧对照时按 §四同口径重读两端（本机可顺带重读以坐实）。

### 1.5 本机基线结论

1. **本仓无任何上下文压缩/截断/摘要行为**：`gateway/`、`plugins/`、`bootstrap.py` 无历史截断、摘要生成、窗口滑动、prompt 改写；三份配置无压缩/阈值类开关。唯一"超窗处置"是代理 fit 重放（只裁 max_tokens、gated 在 `absorb_engine_contract`、本机未开）与引擎侧 `fit-max-tokens`（沿用 CTX400 现读：未开）。
2. **算术边界**：本单 `room = 262144 − 8 − 263056 = −920 < 1`，prompt 本身已超上下文。fit 类开关（引擎或代理）只裁 max_tokens，**救不了本单**；要过关必须先让 prompt 变短。这一点决定了 §三判定树的方向。
3. 响应体侧的 `body_truncated`/`_pump` 截断与错误文案 `[truncated]` 尾标，均为记账/日志卫生，与请求 prompt 无关，**不算压缩**。

## 二、比对方案：分叉基为轴、T1 逐行、其余分级（不做全量 diff）

### 2.1 原则

- **禁止全量 diff**：`1063952..4a423f7`（11 提交）对 `1063952..078ce46`（647 提交）全量 diff 噪音不可用。比对轴一律取**公共祖先 `1063952`**：先回答"000 的 11 个提交改了什么"，再回答"远端 647 个提交是否已在 T1 文件上改过同类行"。
- **代码在场 ≠ 已执行**：凡 T1 命中必须再核执行面（开关是否开、路径是否死腿、运行进程是否装载该文件）——本仓已有先例：`_pass_post` 的 responses 分支是注释自承的 dead leg（`:2840–2843`）。
- **能力 ≠ 发生**：代码 diff 只证明"有此能力"，要归因"压缩发生了"，须 §2.4 的行为证据之一。

### 2.2 步骤 0：前置核验（000 侧导出后、本机比对前）

1. 本机确认导出物完整：`git bundle verify`（bundle 路线）或 patch 清单 11 件齐全（format-patch 路线）。
2. 本机 `git fetch` 仅在主理人裁定下执行；**默认只读导入到临时对象库**（`git clone --no-local` 的临时仓或 `git init` + `git fetch <bundle>` 到 `refs/import/DIFF000`），**不并入 `main`、不改工作树**。本席不代行此步（属装配/入链动作，超出本件只读授权）。
3. 核 000 侧导出时记录的 `HEAD`/`merge-base`/`git diff HEAD` 空与否与 §〇 转述一致；不一致即停手回主理人，不自行调和。

### 2.3 步骤 1：文件清单与分级（先清单、后逐行）

000 侧先出清单（§四指令 2–3），本机按下列三级处置：

| 级别 | 范围 | 处置 |
|---|---|---|
| **T1 压缩嫌疑（必逐行）** | `gateway/collector_proxy.py`、`gateway/switch_proxy.py`、`bootstrap.py`、`config.json.example`、`config-examples/*`；以及 §1.1 同口径 grep 在 `1063952..4a423f7` 的 patch 内命中的**任何**文件（即便文件名不在此列，也升 T1） | `git diff 1063952 4a423f7 -- <文件>` 逐 hunk 审；再以 `git diff 1063952 078ce46 -- <同文件>` 对照远端侧是否已改同行，防把远端既有行为误记为 000 独占 |
| **T2 引擎参数面（必核开关）** | 引擎 launch 配置（仓外 `*launch*.json`）、启动脚本（`start-basalt.bat` 等）、`config.json` 的 `engine_launch`/`guard_services` 段（只取键名与 `fit-max-tokens`/`max-context`/`absorb_engine_contract` 布尔值）、`flags.toml` 默认值 | 只比对开关与 `max-context` 数值，不比对模型路径等噪声；凭据类字段不导出 |
| **T3 噪声（只看 `--stat`，不逐行）** | 看门狗/心跳/启动脚本时序、监控页、ComfyUI 分段、键册、账本格式、`.collab/`、tests 钉值等 | 仅确认未被 §1.1 关键词命中；命中即升 T1。已知 000 独占的 WDGRACE-1（看门狗 grace 修复）、GWNOISE-1 预期落此级，但**须以关键词复核兜底**，不得按提交名直接放行 |

### 2.4 步骤 2：逐行比对口径与判据

逐行比对只在 T1/T2 内进行，判据：

**算"压缩相关"（任一命中即记为嫌疑，需行为证据佐证才可定谳）：**

- (a) 首发转发前改写 `req_obj` 的 `messages`/`tools`/`max_tokens`/`max_completion_tokens`/`max_output_tokens`（新增或放宽改写点）；
- (b) 新增摘要/截断/历史窗口/阈值触发逻辑（`summar|compact|truncat` 等实义命中，而非日志文案）；
- (c) `absorb_engine_contract` 默认值/缺位语义变更，或 `_fit_rewrite` 逻辑放宽（不限于 400 后、不限于 room≥1）；
- (d) `fit-max-tokens` 开关在 launch 配置/启动脚本/flags 默认中由 off 变 on，或 `max-context` 数值大于 262144；
- (e) 新增对客户端请求体的预处理调用（估算 token、预算分配、历史裁剪函数）。

**算噪声（不算压缩相关）：**

- 看门狗 grace/心跳/拉起时序、端口/lock 值、日志措辞、别名改写（`model`）、`stream_options.include_usage` 补键、响应体记账截断（`body_truncated`）、账本字段增删、测试钉值、`.collab/` 文档。

**行为证据（归因"压缩发生了"至少需一项，代码 diff 不足）：**

- (i) 000 侧该请求账本行 `prompt` 值显著小于 263056（或引擎 PT 行同口径更小）→ 压缩发生在转发之前（客户端层或代理首发改写层）；
- (ii) 000 侧账本行带 `fit` 字段（`collector_proxy.py:3127`）→ 代理 fit 重放执行过；
- (iii) 000 侧客户端/harness 日志有压缩触发记录。

### 2.5 步骤 3：处置边界

比对结论只出"层归属 + 证据等级"，**不施工、不改配置、不 push**。若 T1 出现 (a)/(b)/(e) 类实义改动，另立票评估是否回港；若仅开关差异，另立票评估是否在 000 侧关停/对齐（注意 §1.5-2：fit 开关救不了 room<1 的本单型请求，不应以"打开开关"作为处置结论）。

## 三、三层区分判定树

压缩（或使其可处理）只能发生在三层之一。判定顺序：先查两层开关与代码（确定性证据），再用账本 prompt 数值定层，最后残余归客户端。

```
同一请求：本机 400（prompt 263056 + max 24555 > 262144，room=-920）vs 000 成功
│
├─ Q1【代理层 L2】000 侧 absorb_engine_contract 是否为真，且 11 提交是否改动 T1 转发代码？
│    ├─ 为真 且 有 fit 账本行 → L2 fit 重放执行过（但 room=-920 时 _overflow_plan
│    │   返 synth 而非 fit，:2223-2227 → 仅能解释 max 超窗、不能解释本单 prompt 超窗；
│    │   若 000 prompt 与本机同为 263056，L2 归因不成立，回 Q3）
│    ├─ 为真 但无 fit 行 → L2 未执行，排除 L2
│    └─ 为假（或缺位）/ T1 转发代码未动 → L2 排除（本机基线 §1.3：首发零改写）
│
├─ Q2【引擎层 L3】000 侧 fit-max-tokens 是否为真（launch 配置/启动脚本/flags 默认）？
│    ├─ 为真 → 引擎侧 clip 会裁 max 至 room（room<0 仍 room_error，prompt.py:40-43
│    │   口径，见 CTX400 §五）→ 同样不能解释 prompt 本身超窗的成功；除非 000 侧
│    │   max-context > 262144（Q2 须同查），否则 L3 排除
│    └─ 为假 → L3 排除
│
└─ Q3【客户端层 L1·残余】L2、L3 均排除 → 压缩发生在客户端/harness：
     000 侧真正发出的 prompt 已变短（预期：账本 prompt ≪ 263056）。
     佐证：000 侧 harness 版本/阈值与本机不同、压缩日志、或同口径重发时
     账本 prompt 数值差。L1 是本单的默认归因（与"原封不动发过去就完成压缩"
     的用户原话吻合），但须账本 prompt 数值坐实，方可由"最可能"升为"已证实"。
```

**关键算术护栏**（防误判）：`room = 262144 − 8 − 263056 = −920 < 1`。`_overflow_plan`（`:2223`）要求 `room >= 1` 才返 fit；引擎 `fit-max-tokens` 的 clip 同样只裁 max。**因此任何只动 max_tokens 的开关（L2/L3）都不可能让 prompt=263056 的请求成功。** 若 000 侧账本显示 prompt 仍 ≈263056 却成功，判定树落入未证实分支：须另查 000 侧引擎版本/max-context/引擎内部截断行为（本仓无此证据面，列入 §五）。

## 四、给 000 侧维护方的只读导出指令清单

> 交付方式：经主理人转运，**本席不直连 000 侧**。所有命令只读；导出物只落 000 本地临时目录（如 `C:\Work\DIFF000-export\`，路径以 000 侧实际为准），**不入 000 仓工作树、不提交**。逐条执行后把输出文本回传主理人；第 6、7 条的路径占位符 `<…>` 由维护方按其本机实际填写后再执行。

### 红线（先读）

1. 只读：**禁 `push` / `pull` / `merge` / `checkout` / `reset` / `clean` / `stash`**；禁改任何文件、配置、脚本。
2. **禁重启、禁杀进程**（含看门狗、8080、8787、引擎）；禁 POST、禁实测请求、禁调任何接口。
3. **禁带 key**：禁 `cat`/`type` 任何含凭据的配置或键册文件；禁回显任何 key/token/cookie/私钥；第 5 条只导出键名与两个布尔/数值开关。
4. 导出物只做 `bundle`/`format-patch`，**不整仓拷贝、不压缩打包整个工作树**。

### 指令 1：身份核验（与 §〇 转述对号）

```bat
git rev-parse HEAD
git log -1 --format="%%H %%cI %%an %%s"
git status --short
git diff --stat HEAD
git merge-base HEAD origin/main
git branch -vv
```

期望：HEAD＝`4a423f7c…`；`git status --short` 与 `git diff --stat HEAD` 为空；merge-base＝`1063952c…`。任一不符即停手回主理人。

### 指令 2：11 个独占提交的清单与文件清单（分级输入）

```bat
git log --oneline 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
git log --oneline --stat 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
git diff --stat 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
git diff --name-status 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
```

### 指令 3：同口径关键词 grep（两端对象对比，防只查一端）

```bat
git grep -n -i -E "compress|compaction|summar|truncat|compact|fit[-_ ]max[-_ ]tokens|absorb_engine_contract|max_tokens|max_completion_tokens|prune" 4a423f7c481579bd125ddd7e28f0a70861de29e5 -- gateway plugins bootstrap.py config.json.example config-examples
git grep -n -i -E "compress|compaction|summar|truncat|compact|fit[-_ ]max[-_ ]tokens|absorb_engine_contract|max_tokens|max_completion_tokens|prune" 1063952ca64760484740ab2ef4101d674bfcb874 -- gateway plugins bootstrap.py config.json.example config-examples
git diff 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5 -- gateway/collector_proxy.py gateway/switch_proxy.py bootstrap.py config.json.example config-examples
```

输出存为文本文件一并回传（diff 可能较长，原文回传、不摘抄）。

### 指令 4：导出 11 个提交（供本机拉取比对，二选一）

```bat
REM 方式 A（推荐）：bundle 增量导出
git bundle create C:\Work\DIFF000-export\DIFF000-11commits.bundle 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
git bundle verify C:\Work\DIFF000-export\DIFF000-11commits.bundle
git bundle list-heads C:\Work\DIFF000-export\DIFF000-11commits.bundle

REM 方式 B（备选）：format-patch
git format-patch -o C:\Work\DIFF000-export\patches 1063952ca64760484740ab2ef4101d674bfcb874..4a423f7c481579bd125ddd7e28f0a70861de29e5
```

说明：本机已在册 `1063952`（§〇），故增量 bundle 可直接导入本机临时对象库，无需整仓。`git bundle verify` 必须通过后才转运。

### 指令 5：000 侧配置开关——只导出键名与两个开关值（禁回显文件原文）

```bat
REM 5a. 代理 config.json：仅顶层键名 + absorb_engine_contract 布尔值 + guard_services 的 name/port/enabled
python -c "import json; d=json.load(open(r'<000侧 config.json 绝对路径>', encoding='utf-8')); print('TOP_KEYS:', sorted(d.keys())); print('ABSORB:', 'absorb_engine_contract' in d, d.get('absorb_engine_contract')); print('UPSTREAM:', d.get('upstream')); print('LISTEN:', d.get('listen')); [print('GUARD:', g.get('name'), g.get('port'), 'enabled=', g.get('enabled')) for g in d.get('guard_services', [])]"

REM 5b. 引擎 launch 配置：仅键名 + fit-max-tokens / max-context 值
python -c "import json; d=json.load(open(r'<000侧 launch 配置 json 绝对路径>', encoding='utf-8')); print('TOP_KEYS:', sorted(d.keys())); print('FIT_MAX_TOKENS:', d.get('fit-max-tokens', d.get('fit_max_tokens', '<缺位>'))); print('MAX_CONTEXT:', d.get('max-context', d.get('max_context', '<缺位>'))); print('ENGINE_KEYS:', sorted((d.get('engine') or {}).keys()) if isinstance(d.get('engine'), dict) else d.get('engine'))"

REM 5c. 启动脚本只查 fit-max-tokens 一词（PowerShell，只读）
Select-String -Path "<000侧 start-basalt.bat 绝对路径>" -Pattern "fit-max-tokens"
```

另只读核运行进程命令行中的引擎参数（不含凭据；如命令行含 token/key 类字样，先脱敏再回传）：

```powershell
Get-CimInstance Win32_Process -Filter "Name='basalt.exe'" | Select-Object ProcessId, CommandLine
Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'collector_proxy' } | Select-Object ProcessId, CommandLine
```

### 指令 6：000 侧该请求账本行（判定树 Q1/Q3 的行为证据，只读）

先在指令 5a 输出中取 `out_dir` 键名对应的目录（**只取目录路径，不回显配置原文**），再在账本 `requests` 册中定位该请求行（时间/模型以主理人给定的成功请求时刻为准），回传该行中**仅**：`ts`、`model`、`status`、`prompt`、`prompt_tokens`（如有）、`completion_tokens`、`fit`（如有）、`body_truncated`（如有）。**禁回传 `key`/`fp`/`ip`/`fwd`/请求体/响应体。**

```bat
REM 模板（<LEDGER_PATH> = out_dir 下 requests 册实际文件，维护方填写）
python -c "import json,sys; [print({k: r.get(k) for k in ('ts','model','status','prompt','prompt_tokens','completion_tokens','fit','body_truncated') if k in r}) for line in open(r'<LEDGER_PATH>', encoding='utf-8') if line.strip() and (lambda r: '263056' in str(r) or r.get('status') in (200,400))(json.loads(line))]"
```

如账本为其他格式（非 JSONL），改为只读 grep 该时刻/模型行并按上列字段裁剪回传。

### 指令 7：客户端/harness 识别（判定树 Q3 佐证，只读）

```powershell
REM 000 侧发出该请求的客户端进程：父链与版本字符串，只读
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match '8787|8080' } | Select-Object ProcessId, ParentProcessId, Name, CommandLine
```

只回传进程名、父进程链与版本标识；命令行含凭据的先脱敏。不做任何版本升级/配置调整。

## 五、未证实项

| # | 未证实项 | 影响 |
|---|---|---|
| U-1 | 000 侧 HEAD/tree/parent/作者、11 vs 647 分叉数、`git diff HEAD` 为空、push 被拒——均为 000 侧报告，本机未复核（对象不在本机） | §二比对须先以指令 1 对号；不符即停手 |
| U-2 | 000 侧 `absorb_engine_contract` 现值、`fit-max-tokens` 现值、`max-context` 数值、11 提交是否碰 T1 文件 | 判定树 Q1/Q2 悬置；须指令 3/5 |
| U-3 | 000 侧成功请求的账本 `prompt` 数值（是否 ≪263056）与 `fit` 字段有无 | 判定树 Q3 只能给"最可能"，不能升"已证实" |
| U-4 | 本机引擎 launch 配置 `fit-max-tokens` 未开——沿用 CTX400 现读，本轮未重读仓外文件 | 本机侧 L3 排除依赖前置件；顺带重读成本低，建议补 |
| U-5 | 若 000 侧 prompt ≈263056 却成功：000 侧引擎版本/max-context/引擎内部截断行为 | 本仓无证据面；须另立只读调查（引擎侧），本件不预判 |
| U-6 | 24555 的填入方（客户端 harness 内部默认值/推理预算推导） | CTX400 §六未证实；与压缩归因正交，本件不追 |

## 六、结论（摘要级，细节见上）

- **本地基线一句话**：本仓（HEAD `078ce46`）无任何上下文压缩/截断/摘要功能，首发转发对 `messages` 与 `max_tokens` 零改写，唯一超窗处置是 gated 未开的 fit 重放；本单 prompt 本身超窗（room −920），fit 类开关救不了。
- **比对方案**：以 `1063952` 为轴，只审 11 个提交；T1（转发/配置/启动脚本）逐行 + 关键词兜底升格，T2 只核开关，T3 只看 `--stat`；代码 diff 只定"能力"，归因须账本 `prompt`/`fit` 行为证据。
- **判定树**：先排代理（Q1）与引擎（Q2）两层开关/代码，残余归客户端（Q3）；`room<1` 算术护栏排除"仅动 max_tokens 的开关能解释本单成功"。
- **给 000 侧**：身份对号 → 清单 + 同口径 grep → bundle 增量导出 → 配置只出键名与开关值 → 账本行裁剪回传 → harness 识别；全程只读、禁 push/合并/重启/POST/带 key。

本件为只读调查件，未入链、未提交（按主理人"唯一写操作＝新建本件"授权执行），待主理人裁定后续（导入比对/另立票）。

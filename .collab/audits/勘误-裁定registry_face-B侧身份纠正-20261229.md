# 勘误 · 裁定 registry_face B 侧身份纠正（append-only 勘误件）

- 落件席：架构席（`registry-face-ruling-revise`）
- 日期：2026-12-29
- 性质：**append-only 勘误件**，针对既有裁定件 `.collab/architect/裁定-C侧registry_face定位与注册表消费架构-20261229.md`（214 行，34,292 B，sha256 `ee2dc927016a4d054b6bba3eb9fd0afe74656c5e369ada0db1e9ee2ffd94159a`）。**不覆写原件**：原件哈希、字节、行数自本勘误件落盘起保持不变；本件为唯一纠正载体，引用原件时一律以本件锚点为准。
- 配套修订：`.collab/tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`（尚无施工执行，原位修订；修订后注明本勘误件路径与修订日期）。
- 纪律与写面：纯只读现读复核＋只写文书；零改生产代码／配置／申报面／测试件，零进程操作，零 HTTP 提交，零 git 写，零外发。唯一写入＝本勘误件与上述施工票原位修订。
- 勘误缘起（用户纠正原话，逐字）：「B 侧网关这个说法就不成立，B 侧只是一个 MCP 服务，它决定了能够编译什么权重及配套的工作流出来，都是由其权重、工作流注册表和工作流模板统一数据唯一真源的」
- 读态规则：本文全部行号、代码事实、哈希由本轮独立现读取得；主理人已现读核实的内容均经本轮逐项复核，未盲信。每条承重断言附绝对路径＋行号锚点。

---

## 〇、勘误总判

| # | 勘误项 | 结论 |
|---|---|---|
| E-1 | B 侧身份表述 | **错误并纠正**：B 侧不是网关服务。B 侧＝**MCP 服务（`mcp_server.py`，`MCPServer(name="comfyui-roundabout")`）＋ 权重／工作流注册表与工作流模板的统一数据唯一真源**。文件路径 `.../ComfyUI-Roundabout/gateway/registry.py` 只是上游仓内路径，**不构成「B 侧是网关服务」的证据**；`gateway/` 目录名同样不构成服务身份证据。C 侧 8080 是网关，B 侧不是。 |
| E-2 | 裁定 B-8 锚点 | **结论成立、锚点错误**：B-8 的实质结论（无可供 C 侧渲染消费的 ModelSpec／模板语义快照出口）仍成立，但裁定引的 `gateway/handlers.py:593,660`（REST `/v1/models` 的 `ModelCard`）**不是 B 侧对外面**——B 侧对外面是 MCP `mcp_server.py`。锚点改引 MCP 面六工具（见 §一）。 |
| E-3 | Q1 结论 | **不变**：保留直读腿主定位不变。论证锚点由 `handlers.py` 改为 MCP 面；并补一条：C 侧直读的是**与 B 侧同一份数据文件**（`models.yaml ∪ models.local.yaml` ＋ `workflows/*.json`），不是第二份真源；直读腿是读时渲染适配，不是真源复制。 |
| E-4 | Q2 结论 | **不变，但「交还哪一层」须改写**：语义校验权交还的不是 MCP/REST 出口，而是 **B 侧数据真源的加载期 `_build` 全量校验（`gateway/registry.py:391-558`）**。MCP/REST 只是消费已校验生效册的摘要面；C 侧最小结构闸是渲染安全线，不是第二判官。 |
| E-5 | `registry-status` 与 A 侧对拍 | **判据不调，只改主体表述**：`effective_semantic_sha256` 与 A 侧对拍对象维持裁定 §3.3-3／§4.3 原形制；主体由「B 网关」改述为「B 侧数据真源的加载期生效册」。详见 §四。 |

**一句话总判**：本勘误只纠正**身份表述与证据锚点**，不改动裁定五问的任何判词：Q1 保留直读腿、Q2 删闭集交还语义权、Q3 按层定粒度、Q4 码表拆分、Q5 修订施工票——五判词全部不动，变的只是「B 侧是什么」以及「无快照出口的证据引哪一面」。

---

## 一、问一：B 侧身份改写后的准确表述（现读锚点）

### 1.1 准确表述（后续文书唯一口径）

> **B 侧＝MCP 服务 ＋ 权重／工作流注册表与工作流模板的统一数据唯一真源。** 它决定了能够编译什么权重及配套的工作流出来；注册语义的唯一真源是数据文件本身（`models.yaml ∪ models.local.yaml` ＋ `workflows/*.json` ＋ `workflows.local/*.json`），`gateway/registry.py` 的 `Registry._build` 是该数据真源的加载期全量校验器；MCP 服务（`mcp_server.py`）与上游仓内 REST handler（`gateway/handlers.py`）只是消费已校验生效册的摘要面，**不是服务身份本体**。**B 侧不是网关**；网关是 C 侧 8080。

### 1.2 现读证据（独立复核，主理人读数逐项坐实）

| 面 | 现读事实 | 锚点 |
|---|---|---|
| MCP 服务身份 | `mcp = MCPServer(name="comfyui-roundabout", version=VERSION, instructions=SERVER_INSTRUCTIONS)`，文件级唯一 MCP 服务入口 | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/mcp_server.py:220` |
| `list_models` 只回编译语义摘要 | 逐 `registry.all()` 只回 `{name, mode, capabilities, description, defaults, aliases}`——无 `bindings`、无 `template`、无 `workflow` 文件 | `mcp_server.py:248-260` |
| `get_tool_info` 只回字段生效性摘要 | `→ toolinfo.compact(...)`；`compact()` 在 `:470-471` 剥掉 `workflow` 与 `bindings`，只留选型必需字段生效性 | `mcp_server.py:264-275`；`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/toolinfo.py:459-471` |
| `get_workflow` 是任务后回读、非注册语义出口 | 三层查找：ComfyUI 队列 → history → `task_store` 快照；入参是 `prompt_id`／任务 `task_id`，回已提交任务的图 JSON，不是注册表模板导出 | `mcp_server.py:743-773` |
| `manage_workflows` 只做 list／deploy | `action=list` 回 `wfdeploy.snapshot()`（来源／同步状态）；`action=deploy` 把模板部署到 `workflows.local/` 实例；**不导出模板内容** | `mcp_server.py:1109-1134` |
| `reload` 只回模型名列表 | `registry.load_from_settings()` 后回 `{"ok": True, "models": [s.name ...]}`，无任何语义载荷 | `mcp_server.py:777-780` |
| `health` 只回计数 | 回 `{"gateway": "ok", "comfy_reachable": ..., "models": len(registry.all()), "version": ...}`，仅计数与连通性 | `mcp_server.py:784-796` |
| 数据真源与加载期校验 | `Registry._build` 解析并校验整份 `models.yaml`：顶层 mapping、workflow 存在性、JSON 可解析、非 UI workflow、params/bindings 归一、mode 闭集、显存档位、合并序、构造 `ModelSpec` 后 `_validate_bindings`＋`_validate_references` 全量校验；校验失败直接抛异常不修改实例状态 | `gateway/registry.py:391-558`（mode 闭集 `:511-513`；`_validate_bindings`／`_validate_references` 调用 `:546-547`） |
| `ModelSpec` 本身不可序列化 | `ModelSpec` 含 `workflow_path: Path` 与 `template: dict`（加载期实材化整份工作流图）；`:474` 档位选择调用 `vram.total_vram_gb()` 硬件相关态——无可供 C 侧渲染消费的纯语义快照形制 | `gateway/registry.py:217-253`、`:474` |

### 1.3 `handlers.py:593,660` 的身份定谳（为何不能作 B 侧服务面证据）

- `handlers.py:590-594` 的 `list_models` 是 REST `ModelList(data=[ModelCard(id=s.name, created=BOOT_TS) ...])`，`:657-660` 的 `reload_registry` 回 `{"reloaded": True, "models": registry.names()}`。**行号事实本身无误**，但该文件是上游仓内 REST handler 层，与 MCP 服务面并存；以它作为「B 侧对外面」锚点会把 B 侧误读为 REST 网关服务。
- 更关键：即便把 REST 面算在内，`/v1/models` 回的 `ModelCard` 只有 `id`＋`created`，`reload` 只回模型名列表——**REST 面同样没有任何 ModelSpec／模板语义快照出口**。故 B-8 的结论在 MCP 面与 REST 面两面复核下**双双成立**，只是裁定只引了其中一面且把那一面误称「B 侧网关」。本勘误把证据锚点改为 MCP 面为主、REST 面为附证，结论不变。

---

## 二、问二：Q1 保留直读腿的结论是否成立

**结论：成立。** 裁定 :17 Q1 判词、:52 甲案采纳、:53 乙案否决、:54 丙案否决的**判词本身全部不动**；变的只有论证锚点与一条新增论据：

| 原裁定位置 | 原论证（勘误前） | 勘误后论证 |
|---|---|---|
| :38 B-8 | 「B 侧网关仅 `/v1/models` 回 `ModelCard`……无快照出口」＋锚点 `handlers.py:593,660` | 「B 侧 MCP 面六工具（`list_models`／`get_tool_info`／`get_workflow`／`manage_workflows`／`reload`／`health`）无一回 `ModelSpec`／`bindings`／模板语义快照；REST `handlers.py:593,660` 同样只回 `ModelCard`／模型名列表」＋锚点 `mcp_server.py:220,248-260,264-275,743-773,777-780,784-796,1109-1134`；`toolinfo.py:459-471`；`registry.py:217-253,474` |
| :52 甲案 | 「无快照出口（B-8）」 | 同上，锚点改为 MCP 面；补新增论据见下 |
| :53 乙案 | 「B 侧无 `ModelSpec` 序列化状态出口（`handlers.py:593,660`）」 | 「B 侧 MCP 面无 `ModelSpec` 序列化状态出口（`mcp_server.py:248-260` 只回摘要、`toolinfo.py:470-471` 剥 `bindings`、`manage_workflows` 不导出模板内容）」 |
| :54 丙案 | 「② 零 torch 下的 `vram_gb` 申报面档位替代……无 B 侧对应物（B 用 `vram.total_vram_gb()`，`registry.py:474`）」 | 不动：`registry.py:474` 是数据真源加载期校验内的硬件档位选择，非服务面证据，锚点合法，保留 |
| :69 | 「B 侧无对应纯件」 | 不动：`assert_no_ref_placeholder` 是 C 侧渲染后守卫，B 侧 MCP 面与 REST 面均无对应纯件；表述「B 侧」指数据真源侧，不涉网关身份，保留 |
| :33 B-3 | 「B 侧权威词表」 | 不动：mode 闭集锚点 `registry.py:511-513` 是数据真源加载期校验，表述准确，保留 |
| :100 | 「与 B `registry.py:512` 同源」 | 不动：`registry.py:512` 是数据真源加载期校验的 mode 闭集，锚点合法，保留 |

### 2.1 新增论据：直读腿读的是同一份数据文件，不是第二份真源

C 侧 `registry_face.py` 直读的载体（`registry_face.py:2-35,30`）与 B 侧 `Registry._build` 加载的载体**是同一批文件**：申报段 `registry_paths` 三实例同指 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`，并自动拼 `models.local.yaml`（同目录），工作流模板取 `workflows/` 与 `workflows.local/`（`registry_face.py:369-376 resolve_workflow_path` 对表 B `registry.py:97-114,421-428`）。因此：

- **直读腿不是真源复制**：C 侧零转存、不落第二份镜像册（`registry_face.py:2-35` 模块头白纸）；它读时把同一份数据文件渲染成提交图 JSON，`(mtime_ns,size)` 守卫换代即重读，落位后不驻留任何注册数据副本。
- **直读腿的本质是「读时渲染适配」**：C 侧是编排进程，提交 `POST /comfy/prompt` 前必须把注册语义渲染成完整图；B 侧各宿主进程内的 `Registry` 生效册是进程内存态，MCP 面只回摘要（§1.2），故 C 侧只能对同一份数据文件做读时渲染适配——这正是直读腿不可移除的机制理由，比「无快照出口」更根本。
- **Q1 判词由此得到加强而非削弱**：用户「架空」直觉命中的是直读腿上的**语义裁判权**（漂移词表＋整份拒＋错误折叠），不是直读腿本身；删闭集（Q2）剥夺裁判权后，直读腿与数据真源的同源关系反而更干净。

---

## 三、问三：Q2「语义校验权交还 B 侧」应改写为交还哪一层

**结论：不变，但主体表述须改写。** 裁定 :18 Q2 判词、:88-90 三案裁定、:94-102 可落地机制的**处置本身全部不动**；变的只有「交还 B 侧」这四个字的指称对象：

| 原裁定位置 | 原表述（勘误前） | 勘误后表述 |
|---|---|---|
| :18 Q2 判词 | 「语义校验权完全交还 B 侧」；「语义单源＝B 侧 `registry.py:512` 及其 `_build` 全量校验」 | 判词不变；「交还 B 侧」明确指称：**交还 B 侧数据真源的加载期 `_build` 全量校验（`registry.py:391-558`）**。MCP/REST 出口不承语义校验权 |
| :97 | 「B 侧宿主 `_build` 启动即拒（`registry.py:511-513,546-547`），且 B 的 `/v1/models` 与 reload 结果忠实反映其生效册（`handlers.py:593,660`）」 | 「B 侧数据真源的加载期 `_build` 启动即拒（`registry.py:391-558`，mode 闭集 `:511-513`，`_validate_bindings`／`_validate_references` `:546-547`）；MCP 面 `list_models`（`mcp_server.py:248-260`）与 `reload`（`:777-780`）只回**已校验生效册的摘要**（模型名／能力／默认值），忠实反映生效册**是否装载成功**，但不回语义载荷」 |
| :98 | 「段别错误若真被 A 推入，B 侧在装载/请求期拒」 | 不动：指数据真源加载期 `_build` 抛异常（`registry.py:401-402` 校验失败直接抛异常、不修改实例状态），保留 |
| :89 | 「共享常量（C import B 侧 `gateway/registry.py`）」 | 不动：`gateway/registry.py` 是上游仓内路径表述，锚点合法；「B 侧」指称数据真源所在上游仓，保留 |
| :90 | 「语义校验权完全交还 B 侧」 | 判词不变；指称对象按上行改写：交还**数据真源加载期 `_build` 全量校验**，MCP/REST 只是消费已校验生效册的摘要面 |
| :100 | 「`weight_registry`／`workflow_registry` 的语义真源归 A 侧全局统一注册表（与 B `registry.py:512` 同源……）」 | 不动：`registry.py:512` 是数据真源加载期校验锚点，保留 |

**改写后的分工（写死）**：语义裁判权唯一在 **B 侧数据真源的加载期 `_build` 全量校验**（workflow 存在性／JSON 可解析／非 UI workflow／params 类型与 choices/min-max／bindings 重复／`_validate_bindings`／`_validate_references`，`registry.py:391-558`）。MCP 面（`mcp_server.py`）与 REST handler（`gateway/handlers.py`）只消费已校验生效册并回摘要，不新增、不复核语义。C 侧最小结构闸（删 `_MODE_CLOSED`、收窄 `_FIELD_TYPES`）是**渲染安全线**——只保「可直读、可渲染、结构未损」，不是第二判官；任何条目若语义坏形，唯一裁断点是 B 侧数据真源的 `_build` 抛异常，C 侧只做 fail-closed 准入与具名归因。

---

## 四、问四：`GET /comfy/admin/registry-status` 的 `effective_semantic_sha256` 与 A 侧对拍对象是否随之调整

**结论：不调判据，只改主体表述。** 裁定 §3.3-3、§4.3 的一致性公式、字段形制与 `ok` 定义**一字不动**：

- `effective_semantic_sha256` 仍为 `registry_load()` 生效 `state["instances"]` 的规范化语义摘要（仅 `{实例名: {entries, shared, vram_gb}}`，排除 `base` 本机绝对路径），`state is None` 时为 `null`。
- A 侧对拍对象仍为「A 全局统一注册表（与 B 数据真源同源）」：`current_registry_sha256 == A_global_models_yaml_sha256`（单源）／逐实例 hash 全等（多源）∧ `load_state == "ok"` ∧ `rejection_count == 0` ∧ `entry_rejections == []` ∧（A 无 local 层期望 ∨ `effective_semantic_sha256 == A_expected_merged_semantic_sha256`）。
- **唯一改动是主体表述**：原裁定 :97「让 A 侧把『C 磁盘／生效面』与『A 全局统一注册表（与 B 同源）』机械对拍」中「与 B 同源」改述为「**与 B 侧数据真源（`models.yaml ∪ models.local.yaml` ＋ `workflows/*.json`）同源**」；对拍判据本身零变化，无新增字段、无阈值变化、无状态机变化。

**无实质调整的依据**：`registry-status` 的对拍对象从来不是「B 网关服务返回的模型列表」，而是**数据文件字节 hash 与生效语义摘要**——这两个量由 C 侧直读同一份数据文件现算，与 B 侧是 MCP 服务还是网关无关。身份纠正只影响文书对 B 侧的称谓，不影响任何机械判据。

---

## 五、全仓残留「B 侧网关」／以 `handlers.py` 为 B 侧服务面证据的表述：grep 清单与逐条处置

### 5.1 grep 口径

- `grep -rn "B 侧网关|B侧网关|B 侧.*网关|handlers\.py" .collab/`（本轮现跑）；
- `grep -rn "B 侧网关|B侧网关|B 侧.*网关|handlers\.py" docs/`（本轮现跑，零命中）；
- 另以 `grep -rn "handlers\.py:593|handlers\.py:660|/v1/models" .collab/` 复核 `handlers.py` 锚点与 `/v1/models` 服务面引用面，逐条排除非 B 侧语境（LLM 引擎 `/v1/models`、C 侧 8080 透传面、上游仓 diff 清单等）。

### 5.2 处置清单

| # | 命中位置 | 命中原文（节选） | 处置 |
|---|---|---|---|
| R-1 | `.collab/architect/裁定-C侧registry_face定位与注册表消费架构-20261229.md:38`（B-8） | 「B 侧网关仅 `/v1/models` 回 `ModelCard`……」＋锚点 `handlers.py:593,660` | **已由本勘误件 E-2 纠正**：原件不覆写（append-only），锚点改引 MCP 面（§一 §1.2）；结论不变 |
| R-2 | 同件 :53（乙案否决） | 「B 侧无 `ModelSpec` 序列化状态出口（`handlers.py:593,660`）」 | **已由本勘误件 §二纠正**：锚点改引 `mcp_server.py:248-260,264-275,1109-1134` 与 `toolinfo.py:470-471`；否决判词不变 |
| R-3 | 同件 :97（§3.3-3） | 「B 的 `/v1/models` 与 reload 结果忠实反映其生效册（`handlers.py:593,660`）」 | **已由本勘误件 §三纠正**：改述为数据真源加载期 `_build` 拒＋MCP 面摘要；对拍判据不动 |
| R-4 | 同件 :17、:18、:33、:52、:54、:69、:89、:90、:98、:100 | 「B 侧」／「B 侧权威词表」／「B 用 `vram.total_vram_gb()`」／「B 侧无对应纯件」／「C import B 侧 `gateway/registry.py`」等 | **不动**：逐条核对锚点均为数据真源加载期校验（`registry.py:511-513,474,391-558`）或上游仓内路径，非网关服务身份表述；本勘误件 §二 §三已逐条登记保留理由 |
| R-5 | `.collab/architect/裁决-C侧缓存防护-空caption拒存-20261222-v1.md:5` | 「A 侧 MCP→B 侧 RoundAbout→C 侧网关链路丢失」 | **不动**：命中「C 侧网关」指 C 侧 8080，合法；「B 侧 RoundAbout」指上游仓本体，非「B 侧网关」表述；该件为 12-22 历史裁决草案，链路描述本身正确 |
| R-6 | `.collab/outbox/EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1.md:14` 及 :21、:26、:29、:30、:36、:38、:42、:47、:68 | 「网关侧（C1）……实例侧（B 侧……）」系列 | **不动**：全文「网关侧」均指 C1（C 侧 8080），「B 侧」指实例侧宿主与 RoundAbout 仓，未称 B 侧为网关；历史已外发登记面，不回改 |
| R-7 | `.collab/evidence/ROUNDABOUT-HJH-DIFF-20261228.md:13,37,66` | `gateway/handlers.py` 列于上游仓 diff 文件清单与功能增量说明 | **不动**：是上游仓文件级 diff 登记（增 `generate_music_tracked` 等），非「B 侧对外面／服务身份」证据；路径称谓合法 |
| R-8 | `.collab/tickets/OPS-1123-*`、`.collab/architect/技术所有权复核-8080别名400-20261228.md`、`.collab/architect/设计-8080别名400重试-20261228.md`、`.collab/tickets/TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md` 及 `.collab/returns/`、`.collab/drafts/`、`.collab/inbox/`、`.collab/outbox/` 中全部 `/v1/models` 命中 | LLM 引擎 `/v1/models`、C 侧 8080 透传与别名重试取数面 | **不动**：`/v1/models` 语境为 LLM 引擎（8787）或 C 侧 8080 透传面，与 B 侧 MCP 服务无关；`handlers.py` 在本批命中中零出现 |
| R-9 | `.collab/architect/设计-注册表hash状态与全局统一内容同步-20261229.md` 全文 | 零「B 侧网关」命中；「B 侧」命中 :19、:39、:145、:230、:259 均为 `gateway/registry.py:512` 数据真源加载期校验锚点或 `weights.yaml` 下载索引称谓 | **核对无误，不动**：:145「② B 侧下载索引 `weights.yaml`」仅称「B 侧下载索引」，不称网关，身份表述无误；设计件为定案真源，本轮只读核对不改（见 §六） |
| R-10 | `docs/` 全仓 | 零命中 | **不动**：无残留 |

**残留结论**：全仓「B 侧网关」表述仅存于裁定件三处（R-1～R-3），已由本勘误件纠正；其余命中均经逐条核对为合法称谓（C 侧网关／上游仓内路径／数据真源加载期校验锚点／LLM 引擎面），**不改**。施工票（本轮原位修订件）原稿零「B 侧网关」命中、零 `handlers.py` 命中（已现读全文核对），身份纠正落于其 `registry.py:512` 锚点的指称补注（见 §七）。

---

## 六、设计件只读核对登记（`设计-注册表hash状态与全局统一内容同步-20261229.md`）

- :145「② B 侧下载索引 `weights.yaml`」：现读原文为排除项清单「② B 侧下载索引 `weights.yaml`」，**仅称「B 侧下载索引」，不称网关**，身份表述无误——**登记为「核对无误」不动**。
- 设计件 :19、:39、:230、:259 的 `gateway/registry.py:512` 锚点均为数据真源加载期 mode 闭集校验，合法，不动。
- 设计件为定案真源，本轮只读核对、零改动；如后续需补 B 侧身份注脚，须另票（本勘误件不越权改动设计件）。

---

## 七、施工票原位修订对位（`TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`）

本勘误件落盘同时，施工票按裁定 §六必改清单＋本轮身份纠正原位修订（票尚无施工执行，可原位修订；原件 sha256 `778017f682ac77f0aa86374ab96fa78efc645c07196bd0ebdad6d859075bd74b`、21,298 B、157 行）。修订条目逐条对位如下，**无丢项**：

| 修订条目 | 落位 | 对位来源 |
|---|---|---|
| 票头新增「勘误引用」行 | 票头登记区 | 本勘误件路径＋日期（2026-12-29） |
| :32 裁定要点：删「扩围 `_MODE_CLOSED`」改「删除 `_MODE_CLOSED` 与 mode 闭集分支」 | §①目标 | 裁定 §六.2 行 1（设计 D-4／票 S-7） |
| :51 `load_state` 三值扩为四值 `ok\|degraded\|last_good_kept\|unavailable`；增 `rejection_count`、`entry_rejections`、`effective_from` 收紧 | §② S-2 | 裁定 §六.2 行 4、§4.2／§4.3 |
| :72 校验序「扩围后 `_entry_shape_bad` 全量形状预检」改「C 侧最小结构闸全量预检」 | §② S-4 | 裁定 §六.2 行 2（设计 §3.4-5／票 S-4） |
| S-7 整段重写：删 `_MODE_CLOSED` 而非扩围、收窄 `_FIELD_TYPES`、增 `declared_paths_ex()`／`last_rejections()`、完整 403 码表、同步改 `split_gateway.py:5183-5185` 与 `:908-916` | §② S-7 | 裁定 §六.2 行 1、行 3；§3.3、§5.2、§5.3 |
| A-4 一致性公式加 `rejection_count==0 ∧ entry_rejections==[]` | §③ A-4 | 裁定 §六.2 行 5、§4.3 |
| A-5「过扩围后 `_entry_shape_bad`」改「过最小结构闸」 | §③ A-5 | 裁定 §3.3-4 |
| A-6 坏形断言改 `registry_load_rejected`＋`detail`，增逐条模板 skip → `degraded`＋`registry_degraded` 格与「music 三枚无词表过闸」格 | §③ A-6 | 裁定 §六.2 行 5、§5.2 |
| 灰度判据补 `rejection_count==0` | §③灰度步 1 | 裁定 §4.3、§6.3 部署门 |
| 写域 `registry_face.py` 由「仅 :76 一行扩围」扩为「删 `_MODE_CLOSED`、收窄 `_FIELD_TYPES`、增 `declared_paths_ex`／`last_rejections`／`degraded` 状态出口」，仍零新增 .py 件 | §④写域 | 裁定 §六.2 行 6 |
| 测试钉影响面 `selftest_registry_consume.py` 补 R1d／R8b 零改登记与 `music` 正例；parity 滚更口径补 P0 18 枚不变 | §④测试钉影响面 | 裁定 §6.3 |
| :90「逐字对表 B 侧 `gateway/registry.py:512`」补指称注：`registry.py:512` 为 B 侧数据真源加载期 `_build` 校验锚点（非 MCP/REST 服务面）；:138「B 侧 `gateway/registry.py:512` 已含 `music`」补同注 | §② S-7（已重写）、§④部署硬门 | 本勘误件 E-1／§三 |
| 禁动面、OBS-1～OBS-6、部署硬门「单杀 8080 一次」等其余条款 | 全文 | 裁定 §6.3：全部成立，零改 |

修订后票体四字段（目标／规格／验收标准／边界）完整性与影响面一致性已自查：S-7 重写后与 A-6 验收格、写域登记、测试钉影响面三处口径同拍；`load_state` 四值在 S-2、A-4、灰度判据三处同拍；403 码表在 S-7 与 A-6 同拍。

---

## 八、边界约束与自证

- **禁动面（本轮零触碰）**：`gateway/` 全部生产代码与测试件、`plugin_declaration.json`、RoundAbout 上游仓源码与 git 元数据、任何权重二进制、三宿主进程与配置、`docs/`、`.archive/`、`audits/`、裁定原件（append-only，哈希不变）、设计件（定案真源，只读核对）。
- **唯一写入**：本勘误件（新文件）＋施工票原位修订（票尚无施工执行）。
- **自证**：本轮纯只读现读复核（`mcp_server.py`、`gateway/toolinfo.py`、`gateway/registry.py`、`gateway/handlers.py` 逐行锚点）＋ grep 全仓 `.collab/` 与 `docs/`；零改生产代码／配置／申报面／测试件，零进程操作，零 HTTP 提交，零 git 写，零外发。Q1／Q2 判词不变，B-8 结论不变，`registry-status` 判据不变——仅身份表述与证据锚点纠正。

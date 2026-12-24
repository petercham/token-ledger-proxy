# QA 审计 — ISSUES-DISPOSITION-20261225 回帖草稿（2026-12-25）

- 审计席：issues-disposition-qa（QA 审计席·本链唯一在岗）
- 审计时刻：2026-12-25（本机现读）
- 工作仓：`C:\Work\Projects\token-ledger-proxy`，HEAD `85b47d37f69ca9512416dfdc3e41269f0398f6b3`（现读一致）
- 纪律：只读审计——零改草稿/源文件、零发 GitHub、零 commit。凡草稿载 commit/行号/日志行一律现读复核；复核不了的明说「未核」，不放行。
- 待审件：处置备忘 `.collab/inbox/ISSUES-DISPOSITION-20261225.md`（6118B/44行）；草稿 #11/#10/#3/#6/#8 五枚 `.collab/decisions/EXT-REPLY-20261225-ISSUE{11,10,3,6,8}-v1.md`（字节数/行数与任务预告一致）。
- 查收口径：`.collab/inbox/ISSUE-INTAKE-20261225.md`（R1）、`-R2.md`、`-ERRATA-11.md` 已全文现读。

## 逐枚结论总表

| 枚 | 结论 | 关键依据 |
|---|---|---|
| #11 | **PASS** | 全部证据锚点现读命中；定谳两臂同节点 64 宿主同步拒成立；不可得项具名声明齐 |
| #10 | **PASS** | 码面三点＋两防护 commit＋cond_cache 现态全命中；产生点二分结论与码面自洽；复验诚实列待授权 |
| #3 | **PASS** | `ed2ec80` 在链且 diff 属实；h_view 现码逐字命中；Q1/Q3 不可考口径与查收材料一致 |
| #6 | **PASS** | `client_max_size` 全仓零覆写现读属实；草稿明示不单方关单；排产口径不越权 |
| #8 | **PASS** | `a11a89b`/`310764b` 在链；败因册 12-20 起算现读属实；收口确认不单方关单 |
| 处置备忘 | **PASS** | 处置表方向/现态与 ERRATA-11 勘正后口径一致；发布门「审计通过前不发」已写明 |

**总判：六件全部 PASS，无必补项。** 五枚草稿可进入主理人发帖裁定环节（本席不代发、不代签字）。

---

## 一、#11 草稿复核（PASS）

### 1.1 证据锚点逐项现读

| 草稿断言 | 现读结果 |
|---|---|
| `facade_task_metering.jsonl:135231–135234` 两臂 submit/close 配对 | ✅ 逐字命中：135231/135233 submit 行（甲 `646303e1…` ace-step/split、乙 `5c2eab55…` passthrough，`wf_sig: a666ab717e5fac55`）；135232/135234 close 行 `outcome: error`、`legs: []`、`lat_s: 0.7/0.6`、`gpu_s_norm: 0.7/0.6` |
| `task-errors-2026-12-24.jsonl:7–8` HTTPError/submit_rejected | ✅ 逐字命中：甲 `22:35:57`、乙 `22:36:37`（+08:00），`error_class: HTTPError`、`error_head: HTTP Error 400: Bad Request`、`arm: submit_rejected`。与草稿 §4 时标一致 |
| `c1101-console.log:12788–12847` 五个 `LoadAudio 64` 校验块 | ✅ 逐字命中：校验头行 12788/12794/12833/12839（output 9001）与 12845（output 74）；sha256 路径行 12790/12796/12835/12841/12847，全日志 `77cf47cb` 命中总数＝5，无第六块。校验消息 `Invalid audio file: //nas65a682/ai/Resource/b-input/77cf47cb…mp3` 逐字一致 |
| `split_gateway.py:4843` 受理 200 体 `{"prompt_id","node_id"}` | ✅ 逐字命中：`return web.json_response({"prompt_id": ext, "node_id": ext})` |
| `_post` :1843 HTTPError 不读响应体 | ✅ 命中：:1843–1847 `OPENER.open(req).read()` 一次性读体，urllib 遇 HTTPError 即抛异常，不进入 `json.loads`；无任何 HTTPError 捕获点 |
| `h_prompt` :4736–4842 入队异步 | ✅ 命中：:4734 `Job(ext, kind, graph, cid…)`、:4841 `_metering_submit_row`、:4842 `print("[gateway] queued…")` 后 :4843 return；函数内无宿主 `/prompt` 调用 |
| `apply_a` `split_rules.py:1251` save 桥 | ✅ 命中：:1251 `def apply_a`，:1254 `_strip` 摘解码侧，:1255–1260 注入 `recipe["save_id"]` save-cache 节点 |
| c2001/c3001 mtime 22:20/21:24、零命中 | ✅ 命中：`c2001-console.log` mtime Dec 24 22:20、`c3001-console.log` Dec 24 21:24；`77cf47cb` 命中数均为 0 |
| `leg-console.log` 为 12-15 旧件 | ✅ 命中：mtime Dec 15 00:51，内容仅启动横幅，无 queued/failed 行 |

### 1.2 定谳与诚实声明

- **400 产生层定谳成立**：submit 行在场（受理闸全过）→ close 行 `legs: []`（首腿登记前失败）→ 败因册 `submit_rejected`/`HTTPError` → 宿主控制台五块 `LoadAudio 64` 同步校验拒。链条闭合，非网关同步拒发（网关 400 为具名三段体：现读 `:4750–4751` `{"type": "shape_error", "code": "missing_prompt_graph"}` status=400；`:1029–1030` `missing_class_type`；`:874–894` `bad_generate_body`），非异步执行窗内拒（无腿进入执行窗）。草稿「网关 400 为具名 `error.type/code` 形制」属实。
- **宿主日志无时间戳的 ±60s 序列锚定口径诚实**：草稿 §2 明确「宿主控制台日志无时间戳、无 prompt_id，无法机械断言某个具体块对应某个 prompt_id」；§4 明确「无法按 ±60 秒机械切片」，改以序列锚定片段＋败因册时标，未以「全日志无第二种拒因」越界推断单块对应关系（该句仅作拒因唯一性陈述，与证据相符）。
- **节点 64 未做 UNC 现网探测如实声明**：草稿 §5 明示「本席未对 UNC 路径做现网探测（只读纪律），判定只依据宿主校验结果，不外断 NAS 侧文件本身的存在性」。现读旁证：`ComfyUI/input/77cf47cb….mp3` 不存在（Test-Path＝False）、宿主根无 `extra_model_paths.yaml`——与草稿「宿主 input 根无该件、配置无 `extra_model_paths.yaml`、无 nas65a682 映射」一致（本席核到文件不存在，未核其余宿主配置全域映射，草稿仅陈述此两点，属实）。
- **不可得项具名**：宿主 400 JSON 体（node_errors）查无落盘点、期望类型/取值范围未外断——与 `_post` 代码事实一致，未把未验证断言写成定谳。
- 发件纪律：草稿仅给事实读数，不含单方关单/修法承诺；「图谱修复方向属 A 侧修图谱射程」与 ERRATA-11 §五「不要求 C 侧改动」一致。

---

## 二、#10 草稿复核（PASS）

### 2.1 码面三点抽查现读

| 草稿断言 | 现读结果 |
|---|---|
| `h_prompt` 只取 `body.get("prompt")`，无 caption 读/写 | ✅ 命中：`h_prompt` 函数体（:4736–4843）`caption` 出现 0 次；唯一 body 取值 `:4742 graph = body.get("prompt")` 与 `:4831 cid = body.get("client_id")` |
| 计量行只落 `wf_sig`/族/`kind`/`steps` 等五键 | ✅ 命中：`_metering_submit_row` :1433–1451 落 `ts/leg/prompt_id/wf_sig`，:1443 `family`、:1446 `kind_task`、:1447–1448 `kind_w`、:1449–1451 `_METER_EU_ORDER`（:1302 `("steps","width","height","frames","batch")`）逐键入账；全段无 caption/lyrics |
| `apply_a` 只摘解码侧、注入 save 桥，cond 闭包原样保留 | ✅ 命中：`split_rules.py:1251–1261` 仅 `_strip(a_strip)`＋注入 save 节点；函数不触 TE/cond 节点（草稿「cond 闭包子树保留原样」为派生语义陈述，与代码无触碰面一致；本席核函数本体，未逐项核 recipe `a_strip` 面值——无反证） |

### 2.2 防护在位与现态

- commit `3792aa8`（第六型 None 出口）在链（`merge-base --is-ancestor`＝YES）；现码 `split_rules.py:163 CONDCACHE_TEXT_KEYS = {"caption", "lyrics"}`、:238 `if k in CONDCACHE_TEXT_KEYS and isinstance(v, str) and not v.strip(): return None` 逐字命中。
- commit `3a58418`（e0d8 名单门）在链（YES）；现码 `split_gateway.py:3189 CONDCACHE_POISON_FP = frozenset({"e0d8c7215f43e47ae819ed88"})` 逐字命中。
- `data/comfy-split-leg/cache/cond_cache/` 现读 37 件、无 `e0d8*`（PowerShell 现读：count=37、e0d8=0）——与草稿「37 件无 `e0d8*`」逐字一致。
- 产生点定谳「入站图到达网关前已空串」：与码面无触碰点自洽；且 12-22 调查件（`.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md`，376 行）第 11 行「提示词（caption）在提交图中为空串」「丢失发生在 A 侧 MCP→B 侧 RoundAbout→C 侧 gateway 链路中」同向。注：该调查件现为未跟踪（`??`，未入链）——草稿引用其 D 腿 `/history` 间接读数，不构成事实错误；仅登记为挂账观察（见 §六）。
- `Job.graph_frozen` 内存律：✅ `:329 self.graph_frozen = copy.deepcopy(graph)`（Job 对象内，JOBS 内存字典），草稿「仅存内存、重启即清」属实；计量册仅留 `wf_sig`（结构签名）与族/kind 键——属实。

### 2.3 复验诚实性

草稿 §三明示「本席本轮不自行执行」「需真机生成…列为**待用户授权项**」，口径预声明（MCP→B→C 路径、V-S1 全图 sentinel＋caption 非空断言、waveform/fingerprint 度量、前置条件贵方先修 B→C 交付段）——本席未自行生成复验数据，草稿未把未执行复验写成已验证结论。发件纪律合格。

---

## 三、#3 / #6 / #8 复核（全部 PASS）

### 3.1 #3（PASS）

- commit `ed2ec80` 在链（YES）；`git show` diff 逐字命中：`gateway/plugins/comfy_split/comfy_gateway.py` `h_view` 补 `status=r.status`（注释 rev-VIEWSTAT「404+0B 出门面成 200+空体」），与草稿「`h_view` 补 `status=r.status` verbatim 透传」一致。现码 `split_gateway.py:4883 return web.Response(body=body, status=r.status, …)` 命中（注：草稿证据落点写 `split_gateway.py`，commit diff 实际动 `comfy_gateway.py`——系改名票 `TK-MAINT-COMFY-GATEWAY-RENAME` 后的现文件名，草稿引用现码路径，读数成立，无误导）。
- 草稿引装载直证帖 `7886262272`（19:55 HKT、404/200＋7,615,501B）属查收材料登记（备忘 §四引述），本席未重读 GitHub（只读审计限于本地件复核）；本地旁证 commit `677e3f4`（在链）commit message 逐字载「view 404 真码翻绿＋真坐标 200/7.6MB/audio-mpeg＋装载通告帖 7886262272」，与草稿数字自洽。Q1/Q3 不可考口径（未过网关/内存 history）与查收材料 R2 §四「已回待确认」及备忘 §四一致。
- 发件纪律：草稿只宣告修复＋维持不可考，无越界承诺。

### 3.2 #6（PASS）

- 全仓 `client_max_size` grep 零命中（PowerShell 扫 `gateway/` 全部 py/json＝0；`main.py` 无该键）——现行 1 MiB 默认（aiohttp 框架默认）属实。
- 草稿拟发正文第 12 行明示「本帖确认排产口径，**不作关单动作**（关单由贵方受领确认后处置）」；第 2 条排产口径「立 C 内薄票排产」为待立票表述，未把未施工的覆写写成已完成；「装载后另行知会并附超限探针读数」为未来动作预告，无已验证断言伪装。h_upload :4895、路由 :7346 逐字命中。
- A 侧采认帖 `7879121246` 第四节（32 MiB）口径与查收材料一致；草稿未单方关单。

### 3.3 #8（PASS）

- commit `a11a89b` 在链（YES），commit message 逐字载「已发 GitHub comment 7951540174」；本地件 `.collab/outbox/EXT-REPLY-20261222-ISSUE8-F16-FOURITEMS-v1.md` 已跟踪入链（`ls-files --error-unmatch` 命中）。
- commit `310764b` 在链（YES），系 12-21 首回件；草稿两轮回执时序（`7898611208` 12-21 配对行＋outputs 定性、`7951540174` 12-22 四项索取回执）与查收材料 R2 §四一致。
- 败因逐字时点断代：现读 `data/comfy-split-leg/task-errors-*.jsonl` 最早为 `2026-12-20`，12-18/12-19 窗无败因册——「败因册起算 2026-12-20，时点断代」属实；草稿维持不可考口径，与 R2 §四 #8「C 侧已回两帖、A 侧无回帖」一致。
- 发件纪律：收口确认「C 侧不单方关闭」，未新增问目；`677e3f4` 引用（console 日志册补装/API-DOC v6）经在链核实成立。

---

## 四、处置备忘一致性复核（PASS）

- 处置表 §一：#11 方向「A→C（ERRATA 定谳）」、open/评论 0；#10 A→C open、A 侧 `8014894118` 待答；#3/#6/#8「C 已回待确认」；#4/#7/#9「closed（2026-12-24T22:28Z 批量）」——逐项与 R2 §二全量表＋ERRATA-11 §四/§六一致：#11 与 #10 并列为「A 侧新提出需 C 响应」，R1/R2 原「我方发出」误判已被勘正口径覆盖，无残留旧口径。
- #4/#7/#9 无草稿正确（R2 §三三件关单帖时间 22:28:04/07/10Z，间隔 3/7 秒，同窗批量关单，采认关单无待办）。
- §六 发布门：「全部五件草稿为**未发**状态。主理人验落盘后另派审计席审；**审计通过前任何草稿不得发帖**」——已写明。本席核验五枚草稿头行均标「未发（审计通过前不得发帖）」，与发布门一致。
- 备忘 §二–§四证据落点与本审计逐项现读结果一致（行号、commit、时标、件数无出入）。
- 备忘 HEAD `85b47d37f69ca9512416dfdc3e41269f0398f6b3` 与本席现读 HEAD 一致。

## 五、发件纪律专项复核（无违规）

五枚草稿逐枚扫描：无单方关单承诺（#6/#8 明示不单方关闭；#11/#10 为事实读数/定位回帖；#3 为修复宣告）；无承诺改动未立票项（#6 覆写明示「待立 C 内薄票」、#11 400 体捕获明示「若需只能由 C 侧立票补捕获位」）；无承诺未授权真机复验（#10 复验列待用户授权项）；无把未经验证断言写成定谳（#11 节点 64 UNC 存在性明示未核、±60s 序列锚定口径诚实声明、#10「网关侧无法再往上定位」如实收口）。

## 六、挂账观察（非必补项，不阻断发帖）

1. `.collab/evidence/MUSIC3-A侧issue9-10-提示词旁路归因-20261222.md` 现为未跟踪件（`??`）；#10 草稿引用其 D 腿 `/history` 间接读数。事实本身经现读成立，建议发帖前由主理人裁定是否补入链（不构成草稿事实错误）。
2. 五枚草稿与处置备忘均未入链（落盘未发态），与备忘「零 commit」纪律一致；入链与发帖顺序由主理人裁定，本席不代决。
3. #3 草稿证据落点写 `split_gateway.py`，而 `ed2ec80` diff 实际动 `comfy_gateway.py`（改名票后现文件名）——读数经现码命中，无须订正；仅登记以备后续查阅。

## 审计结论

**六件 PASS，无必补项。** 五枚回帖草稿的事实断言与证据锚点经逐项现读核实成立，诚实声明（不可得项、时点断代、未探测项、待授权复验）齐备，发件纪律无违规。审计通过后，是否发帖、发帖顺序由主理人裁定；本席不代发、不代签字。

# ISSUE12 判词 v2 · GitHub issue #12（EXT-2026-12-28-C-VIEWHISTORY-MOUNT-ARTIFACT-v1）

- 出具：架构席（issue12-arch），2026-12-28 现读核证；v2 返工：架构席（issue12-arch-revise），2026-12-28，闭合 QA 审计 `.collab/audits/QA审计-ISSUE12-20261228.md` 三必补①②（必补③落草稿 v2）。v1 原件 `.collab/decisions/ISSUE12-DECISION-20261228.md`（13837 字节，sha256 `6d175803356804d1d4e055fb355be1c41c4ccd0be26012613ba956dc1f90c049`）保留未改；零新断言，订正措辞与审计要求逐字对齐。
- 工单：A 网关侧投递，2026-12-28T13:44:42Z 创单，零评论。工作仓 `C:\Work\Projects\token-ledger-proxy`，HEAD `9958094`（2026-12-28 17:36 +0800）。
- 纪律：只读核查＋判词＋回帖草稿，落盘即停。零改代码、零重启、零进程操作、零 commit、零 push、零写 GitHub。证据一律现读码面/文档/运行态；查无落盘点写「不可考」。
- 判词性质：逐诉求定性（已在册／需补挂／不可考），不作施工承诺、不预设修法以外的施工时序。

## 总判

**三诉求中两诉求已在册满足，一诉求部分在册＋一处 v5 文本已被 v6 取代。零补挂项。** #12 的「补挂」前提与既有判词（DECISIONS.md:982–986 ARTFETCH-VIEWROUTE 定性）不咬合：两路路由自始已注册，历史 404 案卡点为 A 侧裸路径缺 `/comfy` 前缀，非路由未挂。唯一与 v5 文本的字面差集（不存在 filename 的 200 空 body）已被 v6（2026-12-20 在册装载）＋#3 Q5 认领修复取代，#12 若按 v5 字面索取 200 空 body，系与已受领修复翻案。

## 诉求① 取回路由补挂（`/comfy/view`＋`/comfy/history/{pid}`）

### 1.1 现态（证据 file:行）

- **注册在册**：`gateway/plugins/comfy_split/split_gateway.py:7622–7625`——`add_get("/comfy/history", h_history)`、 `add_get("/comfy/history/{pid}", h_history)`、`add_get("/comfy/view", h_view)`，居 `_build_app()`（:7584 起）路由册；该构面被 main() 独立启动与内核装载 runtime 共用（:7585–7596 注释），故两形态同册。`/comfy/view/<pid>` 未注册（与 v5 §2.4/§7、v6 §2.4/§7 一致，#12「不做什么」亦排除）。
- **`/comfy/view` 处理器**：`h_view`（:5262–5272）——`T_URL + "/view?" + request.query_string` 原样透传 query，`status=r.status` verbatim 透传，`content_type=r.content_type or "image/png"` 回显。`T_URL` 默认 `http://127.0.0.1:2001`（:143，热读覆盖 :185）。rev-VIEWSTAT（TK-OPS-VIEWSTAT-20261220-1，commit `ed2ec80`）补 `status=r.status` 腿，注释（:5266–5270）明载此前上游 404+0B 出门面成 200 空体的缺陷与本修。
- **`/comfy/history` 与 `/{pid}` 处理器**：`h_history`（:5234–5251）——`pid` 在位且命中 done/error 集 → 回 `done[pid]` **entry 本体**（非 `{pid: entry}` 包裹层）；在途 → `{}`（200）；不在 JOBS → `{"unknown_prompt_id": pid}`（rev-VISQUERY :5239–5250）；无 `pid` → 回 `{pid: entry}` 全字典，只含 done/error。entry 构造 `Job.history_entry`（:362–379）＝`{prompt: [pid, "gateway", graph, {}, ""], outputs, status: {status_str: done→"success"／error→"error", completed: bool}}`（另有已 close 时加键 `close` stub，:372–378，加键超集律）。
- **outputs 三键来源**：`job.outputs` 逐字整包取自终段宿主 entry 的 `outputs`——V 段 `run_split` 尾 `job.outputs = vface`（:4363）、直通 `run_passthrough` `job.outputs = h.get("outputs", {})`（:4392）、AB 收集臂 `_ab_face` `job.outputs = (ab_entry or {}).get("outputs") or {}`（:2318）。rev-EXTENUM（TK-OPS-EXTENUM-20261220-1，commit `54ac382`）已摘除枚举/筛选/重打包腿，宿主实产坐标整包透传。网关侧不增删、不改写 `filename`/`subfolder`/`type`。
- **闸面**：rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1，:7591–7596）插件侧 key 闸已退役，`/comfy/*` 鉴权归内核顶闸统一承载（`door_routing_middleware` innermost，闸先于路由）。运行态无 key 实测：`GET /comfy/history`、`GET /comfy/view?...`、`GET /comfy/history/{32hex}`、`GET /comfy/view/x` 均 401 内核逐字体（先于 404/405，见 §运行态探活）。

### 1.2 与 v5 差集

| v5 条款 | 现态 | 差集判定 |
|---|---|---|
| §2.2 全量 history＝`{pid: entry}`，只含 done/error | :7622＋:5251 逐字一致 | **无差集** |
| §2.3 `/{pid}` 回 entry 本体、执行窗内 `{}`、status 双键 | :5238–5249、:362–379 一致 | **无差集**；两处后 v5 增量：未知 pid 具名空态键 `unknown_prompt_id`（rev-VISQUERY）、已 close 加键 `close`——加键超集，非破坏 |
| §2.4 view query 原样透传、回原字节＋content_type | :5262–5272 一致 | **无差集** |
| §2.4 不存在 filename → 上游空 body 200／`Content-Length: 0` | 现腿＝上游 status verbatim 透传；宿主 1101 直读：不存在 filename → **404**、0 字节 | **有差集，但 v6 已取代**：v6 §2.4（2026-12-20）重写为「上游 404 verbatim 透传，失败信号＝HTTP 状态码非 200」，VIEWSTAT 修复已入链并在 #3 Q5 回帖（`EXT-REPLY-20261225-ISSUE3-v1.md`）宣告。按 v5 字面索取 200 空 body＝要求回退已受领修复 |
| §1.1 两层 key 闸 | 闸语义面对齐（401 先于路由实测）；层数口径与 rev-KEYGATE 后码面（内核单一顶闸）不一致 | 内部口径漂移（v5/v6 文本未随 KEYGATE 滚），A 侧可观察面零差集 |

### 1.3 处置判词

**已在册，无补挂。** 两路已在 :8080 门面路由册注册，handler 形制与 v5 §2.2/§2.3/§2.4 对齐（除已被 v6 取代的空 body 条款）。#12 ① 的补挂前提不成立——与 ARTFETCH-DISCRIM-R1 判词（DECISIONS.md:986「卡点＝路径前缀缺失非路由未挂」）及 A 侧受领帖一致。若 A 侧仍见 404，须按前缀缺失／key 未过闸两因复核，C 侧无注册层待办。

## 诉求② 执行完成帧产物元数据必报

### 2.1 现态（证据 file:行）

- **完成帧无 `output_paths`**：`_lane_worker` 成功分支 `_deliver({"type": "execution_success", "data": {"prompt_id": job.pid, "timestamp": int(time.time())}}, job)`（:4864–4867），数据面仅 prompt_id＋timestamp。v5/v6 §3.2 帧族规格亦无 `output_paths` 键。
- **码面（`gateway/`＋`tests/`）grep `output_paths` 零命中**；文档命中仅限 A 侧工单原件与已入链回帖/intake 转述件（返工现读复核命中清单见回流件：`inbox/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md`、`inbox/EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1.md`、`inbox/EXT-2026-12-19-CB-AUDIOARTIFACT-TICKET-v1.md`、`decisions/EXT-REPLY-20261225-ISSUE3-v1.md`、`outbox/EXT-REPLY-20261219-AUDIOARTIFACT-4Q-v1.md`、`outbox/EXT-REPLY-20261220-ISSUE7-REACHABILITY-v1.md`、`intake/INTK-0118-f05evidence.md`、`intake/INTK-0119-f05evidence-b.md`），C 侧从未生产该键（F05 工单字段三第 3 点：A 消费 completed 帧携带 `output_paths`（契约占位键面）→缺失退 /history 兜底解析）。`get_task`/`data_url` 在码面（`gateway/`＋`tests/`）亦零命中。
- **history leg 在册**：`outputs[*][*]` 三键经终段宿主 entry 整包透传（见 §1.1），`status.completed` 布尔＋`status_str` 在位。

### 2.2 与 v5 差集

v5 §3.2 未承诺完成帧携产物元数据；诉求的二选一（完成帧 `output_paths` **或** history 可查三键）中，**history leg 已满足**。完成帧缺 `output_paths` 与 v5/v6 文本无差集；该键系 A 侧契约占位键（F05 工单原文），C 侧从未生产。

### 2.3 处置判词

**已在册满足（history leg），完成帧 `output_paths` 不属 C 侧缺口。** #12「二者至少其一」判据已由 history leg 兑现；为完成帧新增 `output_paths` 键系扩新接口，与 #12「不扩新接口」及 v5/v6 §3.2 帧规格均不符。验收时应以 history/{pid} 三键在场为完成帧元数据判据。

### 2.4 附核实项：`get_task` 对语音任务返回 `object="image"` 的字段映射错误

**结论：非 C 侧成因。** 证据：

- 码面（`gateway/`＋`tests/`）grep `get_task`/`data_url` 零命中；`data_url` 仅见于 A 侧工单文本（`.collab/inbox/EXT-2026-12-19-CB-AUDIOARTIFACT-TICKET-v1.md:34`），无任何 C 侧 handler、字段构造或回包模板。C 侧 history entry 顶层键集为 `prompt`/`outputs`/`status`（＋加键 `close`），无 `object` 键（:362–379）；WS 帧面仅 `type`/`data`，无 `object` 键（:4864–4867 等）。
- **非 C 侧成因（键集证伪：history entry 顶层键集与 WS 帧面均无 `object` 键、码面 `get_task`/`data_url` 零命中）；实际来源不可考——A 侧 get_task 映射层系待 A 侧自证的唯一候选面，本席不作定谳。** F05 工单字段七第 ④ 项所指 A 侧码面（submit_assembly.py :1009–1035/:939–965、task_ledger.py finalize :170）不在本仓不可核，F05/AUDIOARTIFACT 工单原文亦未载 `object="image"` 字面（返工现读复核），故来源归因只支持「非 C 侧成因」，不支持定谳。C 侧 outputs 透传对语音任务实产 `audio` 坐标（v5 §2.3 样例 `audio` 键＋宿主直读 `images`/`audio` 键均由宿主原报，网关零类型特判）。

## 诉求③ `registry_path` 申报段补齐

### 3.1 现态（证据 file:行）

- **申报件在位**：`gateway/plugins/comfy_split/plugin_declaration.json:165–183`——`registry_paths.instances` 三行：`comfy-A`、`comfy-B`、`comfy-V6`，`models` 均指向 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`（另带 `vram_gb`）。形状闸 `plugin_declaration.py:521–560`（节应对象、instances 非空数组、条目闭集与 name 唯一）。
- **读腿**：`registry_face.declared_paths()`（:85–130）**每调用现读申报文件**（:97–100），节缺位/条目非法全剔后为空 → `([], "registry_path_unset")`；`local` 层＝同目录 `models.local.yaml` 存在时并入。
- **拒码分流**：`split_gateway.py:908–916`——`_registry_entry_or_none` 未命中时，`why == "registry_path_unset"` → 403 `registry_path_unset`，其余 → 403 `not_in_registry`（admission_error 三段体）。申报件在位时读腿不为空，`registry_path_unset` 分支不可达；不在册名继续 403 `not_in_registry`——与诉求③ 预期逐字一致。

### 3.2 与 v5 差集

无差集。v5 §2.12 拒码闭集表 `registry_path_unset`（申报段缺位＝禁猜路径）／`not_in_registry`（名/别名不在册）与现码分流一致；申报路径值源系申报段（码面零路径字面，:99–100 注释）。

### 3.3 处置判词

**已在册（申报已给值），`registry_path_unset` 在已申报面不可达。** 申报路径以 C 侧具名给值为准（见回帖草稿 §三）。不在册名单 403 `not_in_registry` 维持。**未做带 key 活体实测**（本席无明文 key 可用，两册仅存 sha256 指纹，见探活注记）——申报后消除的运行态读数列入 A 侧受控活体验收；码面＋申报件现读为据。

## 运行态探活（2026-12-28 只读 GET，零改动）

| 探针 | 读数 |
|---|---|
| `127.0.0.1:8080/health` | 200 `{"ok":true}` |
| `127.0.0.1:1101/system_stats` | 200 |
| `127.0.0.1:2001/system_stats` | 200 |
| `127.0.0.1:3001/system_stats` | 200 |
| `8080/comfy/history`（无 key） | 401 内核逐字体 `missing or wrong API key` |
| `8080/comfy/view?filename=x.png&subfolder=&type=output`（无 key） | 401 |
| `8080/comfy/history/00000000000000000000000000000000`（无 key） | 401 |
| `8080/comfy/view/x`（无 key） | 401（先于 404） |
| 宿主 `1101/history`（直读，无 key 闸） | 200，1 条 entry；顶层键 `meta/outputs/prompt/status`；`outputs["4"]["images"][0]` 键含 `filename/subfolder/type`（＋`metadata`）；`status_str=success`、`completed=true` |
| 宿主 `2001/history`、`3001/history` | 200，0 条目 |
| 宿主 `1101/view` 真坐标（取末条 outputs 读数拼 query） | 200，1,075,364 字节，`image/png` |
| 宿主 `1101/view` 不存在 filename | **404**，0 字节（v6 语义，非 v5 200 空 body） |

**带 key 探针未做**：`data/auth-keys.json`（9 条）与 `.work/comfy-split-leg/gateway_keys.json`（6 条）仅存 sha256 前 8 位指纹＋标签（`keyauth.py:28–31`），明文 key 不落盘，本席无可用明文凭据；环境变量无可用 `$KEY`。两册指纹交集 4 条（仅内核册 5、仅插件册 2）。`/comfy/history`、`/comfy/history/{pid}`、`/comfy/view`、`POST /comfy/generate` 的带 key 运行态读数以码面核查为准，活体验证列入验收。

## 与既有判词冲突核对

- **ARTFETCH-DISCRIM-R1 / DECISIONS.md:986**：定性「卡点＝路径前缀缺失非路由未挂」，回账 issue #2 comment 7866248376。**仍成立**，#12 ① 与之一致，非冲突——#12 系同案重述，判词维持。
- **#3 Q5 / VIEWSTAT（`ed2ec80`）**：view status verbatim 透传已认领修复，`EXT-REPLY-20261225-ISSUE3-v1.md` 已宣告。#12 ①「不存在 filename 时上游空 body 200 语义不破」与该已受领修复**冲突**——判词以 v6/修复口径为准，不回退。
- **#8 outputs 登记面**：`EXT-REPLY-20261225-ISSUE8-v1.md`「outputs 登记面定性」与现码整包透传（EXTENUM）一致，无冲突。
- **F05 工单**：`output_paths` 系 A 侧契约占位键＋history 兜底链设计，与诉求② 附核实项结论一致（非 C 侧成因）。
- **#6 413 / registry 相关**：#6 系 `client_max_size` 排产，与 #12 无交集；registry_path_unset/not_in_registry 分流与 v5 §2.12、REGISTRY-SYNC 既有判词无冲突。

## 验收口径确认（或修正建议）

A 侧一发受控活体验收四项中三项确认可行，**两处口径须修正**：

1. **view 拉取字节非空**：确认。取数姿势＝先 `history/{pid}` 读 `outputs[*][*]` 三键、再拼 `/comfy/view` query（v5/v6 §2.4 两步组合）；宿主直读已证真坐标 200＋1,075,364B。
2. **history/{pid} 含三键**：确认。`outputs[*][*]` 成员含 `filename/subfolder/type`（宿主原报整包透传；宿主直读已证）。注：`/{pid}` 回 entry 本体，执行窗内 `{}`，须轮询至非空。
3. **generate 端到端 `data_url` 非空**：**口径修正**——C 侧 `POST /comfy/generate` 成功回包仅 `{prompt_id, node_id}`（:288–290 v5/v6），无 `data_url` 字段（全仓零命中）。端到端判据应改为：generate 受理 → `history/{pid}` 非空且含三键 → `/comfy/view` 拉取字节非空。`data_url` 系 A 侧台账回填字段，归 A 侧映射层。
4. **registry_path 申报后消除**：确认判据方向。申报件已在位（:165–183）；验收应以在册注册名提交不落 `registry_path_unset`、不在册名落 `not_in_registry` 为双判据。补充：不存在 filename 的 view 失败信号判据以 **404** 为准（v6），非 v5 的 200 空 body。

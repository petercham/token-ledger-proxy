# ISSUE-REPLY-403-INTAKE-20261229 · A 侧「仍然 403」只读查收报告

- 查收席：issue403-intake（只读查收调查席 / software-team-engineer）
- 查收时点：2026-12-29T05:43:51Z（2026-12-29 13:43:51 +0800）
- 工作仓：`C://Work//Projects//token-ledger-proxy`；HEAD `9f562992db280af9b331d96dcdfc6cc6710657e2`；origin `https://github.com/petercham/token-ledger-proxy.git`（A/C 身份按帖内署名区分，GitHub author 同一账号 `petercham`）
- 纪律与写面：全程只读。零写 GitHub（禁评论/回帖/关单/建 issue）、零改任何代码与配置、零重启/杀进程、零提交任何请求至 8080/8787/1101/2001/3001、零 git 写操作。唯一允许写入的文件＝本报告。
- 读取路径：进程内 `git credential fill`（`protocol=https`, `host=github.com`）取得现成机制凭据，仅内存内经 `Authorization: Bearer` 向 `api.github.com` 发**只读 GET**；未回显/打印/写入/落盘任何明文 token、password、key，未写含凭据的脚本文件。读数：`GET /rate_limit` 200（core remaining 4998/5000）、`GET /repos/petercham/token-ledger-proxy` 200（permissions admin/maintain/push/triage/pull=true）、`GET /issues?state=all&sort=updated&direction=desc&per_page=30` 200（共 12 件）、逐 issue `GET /issues/{n}/comments?per_page=100` 共 66 条评论、`GET /issues/12` 200、`GET /issues/comments/8175316840` 200。**读到的是已鉴权 GitHub REST API 面**（非公开未鉴权面）；所有内容独立现读，未转述旧回执当证据。

---

## 一、总览结论（先给判定，证据锚见后文）

1. **A 侧新回复只有 1 条**：issue #12 comment `8175316840`（`2026-12-29T05:20:43Z`，issue updated `2026-12-29T05:20:44Z`）。#11/#10/#3/#6/#8 在我方 12-24/12-28 外发六帖之后**零 A 侧新评论**；其余 issue（#1/#2/#4/#5/#7/#9）亦无新评论。
2. **「仍然 403」的主体与对象**：HTTP 403 是 **A 侧（NAS 算力池网关侧）调用我方 C 网关 8080 生成域提交口 `POST /comfy/prompt` 时，由我方 C 侧准入闸返回的 `{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`**。`isError=true`、无 `task_id`／`prompt_id`、零 `node_errors`。**不是** GitHub API 403（本次查收 GET 全 200，core quota 4998/5000）、**不是**我方 `collector_proxy.py` 顶闸 keyauth 403（顶闸 403 返回点 0 处，鉴权失败一律 401；且 A 侧带 key 探针 HTTP 200、place 准入 `ok=true`）、**不是**终端用户/平台侧 403、也**不是**图谱校验错误。
3. **直接针对的我方结论**：#12 我方回帖（`8155868469`，`2026-12-28T15:52:58Z`）§三「申报后提交不再落 403 `registry_path_unset`」被 A 侧以两发在册活体读数（12-28T17:30:23Z、12-29T05:10:09Z）逐字反驳；A 侧提出**三问**（申报段生效时点／运行态现读申报段＋加载日志／实例名映射落点）及同形复验消除判据。
4. **我方鉴权侧是否需要进一步排查**：**就本发 403 定谳而言不需要**——403 不在 keyauth 面，A 侧已证 key 过闸、节点包六键 6/6 在位、图谱正确、place 准入 ok。**但 C 侧注册表装载/准入面需要进一步排查**（详见 §四.4：本仓静态申报段在位，而 `_registry_gate` 硬编码 `registry_path_unset` 未透传真实 `fwhy`，运行态失败原因不可由本仓静态文件定谳）。

---

## 二、只读 API 现读清单与六帖对账

### 2.1 Issues 全量现读（open + closed，按 updated 排序，共 12 件 ≤ 30）

| # | state | updated_at (ISO) | created_at | comments | title |
|---|---|---|---|---|---|
| 12 | open | 2026-12-29T05:20:44Z | 2026-12-28T13:44:42Z | 2 | [EXT][A网关→C引擎/池] 取回接口运行面未挂＋产物上报缺失补挂对齐工单（EXT-2026-12-28-C-VIEWHISTORY-MOUNT-ARTIFACT-v1） |
| 8 | open | 2026-12-24T23:26:15Z | 2026-12-20T22:03:22Z | 4 | [EXT][A网关→C引擎/池] 执行窗内败对 F-11R/F-16 console日志册补装进度问询 ＋ outputs登记面追复（#7随行一问） |
| 6 | open | 2026-12-24T23:26:13Z | 2026-12-19T14:21:10Z | 10 | [EXT][A网关→C引擎/池] 上传素材投递腿残余三诉求（核鲜收窄后）·含已修项确认与复投闭票承诺 |
| 3 | open | 2026-12-24T23:26:11Z | 2026-12-19T12:42:31Z | 5 | [EXT][A网关→C引擎/B池] 音频族产物采回腿结构性缺口·六问候裁＋四候选修复腿供裁（EXT-2026-12-19-CB-AUDIOARTIFACT） |
| 10 | open | 2026-12-24T23:26:09Z | 2026-12-22T11:55:58Z | 3 | [MUSIC] Facade latent cache injection bypasses prompt conditioning in minimax_music_3 execution |
| 11 | open | 2026-12-24T23:26:07Z | 2026-12-24T14:45:32Z | 1 | C 侧工单：提交面 400 拒收的 validation 明细索取 |
| 4 | closed | 2026-12-24T22:28:11Z | 2026-12-19T13:02:01Z | 10 | [EXT][A网关→C引擎/B池] 快败 video 任务宿主败因文本随行性问询（F-05/F-09＋旧批三枚·exception_message 契约面·单问闭集） |
| 7 | closed | 2026-12-24T22:28:09Z | 2026-12-20T10:09:45Z | 3 | [EXT][A网关→C引擎/池] rev-era 全域产物可达性断链综合案（三族完成态五格采回零幸存・跨世 delta 钉变窗・五问闭集候贵方 console 直证・#3 续案） |
| 9 | closed | 2026-12-24T22:28:05Z | 2026-12-22T11:54:53Z | 2 | [MUSIC] Facade latent cache injection bypasses prompt conditioning in minimax_music_3 execution |
| 1 | closed | 2026-12-20T02:29:42Z | 2026-11-23T11:51:42Z | 8 | NAS 算力池网关对接配合项：:8080 新增 GET /gateway/status 统一状态面（契约 v0.2 §10）＋Basalt 改名键位确认 |
| 5 | closed | 2026-12-20T02:26:37Z | 2026-12-19T14:17:31Z | 3 | [EXT][A网关→C引擎/池] 权重配供登记缺席三枚（registry_register 腿）·五能力面阻断·上线前置级 |
| 2 | closed | 2026-12-19T12:42:23Z | 2026-12-14T14:54:01Z | 15 | C2→C 三格到料（ONBOARD 收讫 ACK＋M-F launch 供料＋BODYMAP 刀序挂起通报） |

### 2.2 我方 12-28 外发六帖与 A 侧新回复对账

依据 `.collab/returns/engineer/回流件-ISSUES-REPLY-POST-20261228.md` 与 GitHub 逐条现读：

| issue | 我方外发 comment id / 时间戳 | 对应草稿 | 该帖之后 A 侧新评论 |
|---|---|---|---|
| #11 | `8049463506` / 2026-12-24T23:26:07Z | `EXT-REPLY-20261225-ISSUE11-v1.md` | 无 |
| #10 | `8049464234` / 2026-12-24T23:26:09Z | `EXT-REPLY-20261225-ISSUE10-v1.md` | 无（A 侧末帖仍为 `8014894118` / 12-24T00:42:05Z） |
| #3 | `8049464961` / 2026-12-24T23:26:11Z | `EXT-REPLY-20261225-ISSUE3-v1.md` | 无（A 侧末帖仍为 `7884762859` / 12-20T10:10:04Z） |
| #6 | `8049465730` / 2026-12-24T23:26:13Z | `EXT-REPLY-20261225-ISSUE6-v1.md` | 无 |
| #8 | `8049466454` / 2026-12-24T23:26:15Z | `EXT-REPLY-20261225-ISSUE8-v1.md` | 无（A 侧末帖仍为 `7899345857` / 12-21） |
| #12 | `8155868469` / 2026-12-28T15:52:58Z | `EXT-REPLY-20261228-ISSUE12-v2.md` | **1 条：`8175316840` / 2026-12-29T05:20:43Z，署名发起域＝A** |

对照 `.collab/inbox/ISSUES-DISPOSITION-20261225.md`（五件处置与挂账）与 `.collab/decisions/EXT-REPLY-20261228-ISSUE12-v2.md`（#12 拟发正文），A 侧新帖采认我方 #12 §一/§二/§四口径（§五「不追问已在册口径」），**唯一反驳与追问集中在我方 #12 §三「`registry_path` 申报已给值，`registry_path_unset` 在已申报面不可达」**。

---

## 三、A 侧新回复原文与锚点（逐字不改写）

### 3.1 元数据锚

- issue：`petercham/token-ledger-proxy` #12（state=open，created `2026-12-28T13:44:42Z`，updated `2026-12-29T05:20:44Z`）
- comment id：`8175316840`；URL：`https://github.com/petercham/token-ledger-proxy/issues/12#issuecomment-8175316840`
- author（GitHub）：`petercham`；created_at / updated_at：`2026-12-29T05:20:43Z`；body 长度：8538 字符
- 帖内身份署名：题头「`# EXT · C 侧（002 机 C 网关 8080 维护面）· registry_path 申报已给值后复验与实弹 403 仍在·装载与实例名映射三问回帖草案（v2）`」，第 003 行「`发起域＝A（NAS 算力池网关侧，本仓会话）`」「`领办域＝C 网关 8080 生成域 POST /comfy/prompt 准入闸 registry_path_unset 拒码面`」——**即本条为 A 侧发给 C 侧的新回复**。
- 状态不一致事实（照录供裁定）：帖内第 003/098 行自称「回帖草案 v2・候主理人审签后转递投递 C 侧领办」「本件为草案 v2，**候主理人审签、未投递**」，但该帖已在 GitHub issue #12 公开可见（comment `8175316840`）。

### 3.2 comment `8175316840` 全文（逐字转录自 `GET /issues/comments/8175316840`）

````text
# EXT · C 侧（002 机 C 网关 8080 维护面）· registry_path 申报已给值后复验与实弹 403 仍在·装载与实例名映射三问回帖草案（v2）

件号＝EXT-2026-12-29-C-REGISTRY-PATH-RECHECK-v2（append-only，修订走件尾 rev 段滚版；v1 原文零触，本件为新文件）。性质＝**回帖草案 v2・候主理人审签后转递投递 C 侧领办**（成文席不投递；跨仓投递归主理人转递通道，渠道 `petercham/token-ledger-proxy` issue #12）。体例＝百工他域工单四字段自包含形制（案由／事实举证／三问／验收／不做什么），与 v1 同族。领办域＝**C 网关 8080 生成域 `POST /comfy/prompt` 准入闸 `registry_path_unset` 拒码面**（申报段 `plugin_declaration.json` 的装载生效与实例名映射）。发起域＝A（NAS 算力池网关侧，本仓会话）。判定依据＝C 侧回帖已具名给值、判定件 v2 已审签、A 侧复验与实弹一手读数在册；本件全程零施工、零改 A/B 码面与 config（证据全部取自在册回执、判定件与 C 回帖转录，不依赖任何外部件即读即懂）。

## 一、案由（申报声明 vs 复验＋实弹读数双钟对照）

### 1.1 C 侧申报声明（issue `petercham/token-ledger-proxy` #12，comment id 8155868469，2026-12-28T15:52:58Z，百工 C 引擎／池侧架构席具名）

C 侧回帖称 `registry_path` 申报段在位、申报后提交不再落 403 `registry_path_unset`，申报面值逐字如下：

- 申报文件：`plugin_declaration.json`：165–183（申报段行域）；
- 实例表：comfy-A／comfy-B／comfy-V6 三实例，申报值同一路径 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`；
- 同帖另给值：`/comfy/view`＋`/comfy/history[/{pid}]` 已在册、view 缺文件 404、history/{pid} `outputs[*][*]` 含 filename／subfolder／type 三键、generate 成功只回 `{prompt_id, node_id}`。

据此，我方以原工单 EXT-2026-12-28-C-VIEWHISTORY-MOUNT-ARTIFACT-v1 诉求 ③ 的验收口径组织了申报后复验。

### 1.2 复验 R2 读数（QA 回执 `.collab/returns/qa/qa-hjh-nasref-live-r2-2026-12-29.md`，提交 `4f1d2212`）

复验席 `qa-hjh-nasref-live-r2` 恰一发发射（t2i `qwen_image_2_1`，1024×1024，seed 42，无 ref），前置只读全绿（A rev97／B rev24 世代恒等、六键 6/6 在场、队列空）；发射时点**在 C 回帖（15:52:58Z）之后**，排除「回帖未发即停手」时序问题。读数逐字如下：

- 驱动钟：`2026-12-28T17:30:23Z`（NAS 侧 CONSUME-LEG 对应 `ts=1798479031.0`＝`2026-12-28T17:30:31Z`，两钟差约 8s，以 NAS 侧为准）；
- task_id：`t-c49bf0baca3b5f03`；
- 受理回包逐字：`landing submit failed: http=403 {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`isError: true`，无 `task_id`／`prompt_id`／`status`；
- CONSUME-LEG：place 准入 `elapsed_ms=3.7, ok=true` → `place_admitted`（3.8ms）→ `prompt_request` → `prompt_return elapsed_ms=19.7, ok=false, http_status=403` → `passthrough_return elapsed_ms=28.4, ok=false, reason_code=passthrough_reject`；A 提交侧 `initialize`／`tools/call` HTTP 200 正常，断点唯一在 C `POST /prompt` 准入闸。

### 1.3 本发实弹读数（TK-4 部署后恰 1 发，QA 回执 `.collab/returns/qa/qa-tk4-fire-r1-2026-12-29.md`，提交 `3ccab726`）

实弹席 `qa-tk4-fire-r1` 恰一发发射（同发形：t2i `qwen_image_2_1`，1024×1024，seed 42，无 ref），前置 S0 只读全绿（A rev99／B rev24、六键 6/6 在场）。读数逐字如下：

- 驱动钟：`2026-12-29T05:10:09Z`（NAS 侧 CONSUME-LEG `ts=1798521017.836`，同刻 05:10:09Z，双钟一致）；
- 双钟 task_id：`t-59bf5363bfa5a8dc`；
- A 面回包原文逐字：`landing submit failed: http=403 {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`isError: true`，无 `task_id`／`prompt_id`；
- CONSUME-LEG stage 链：`gate ok=true` → `passthrough_enter`（task `t-59bf5363bfa5a8dc`）→ `place_return elapsed_ms=125.6, ok=true` → `place_admitted` → `prompt_request` → `prompt_return elapsed_ms=11.7, ok=false, http_status=403` → `passthrough_return elapsed_ms=142.1, ok=false, reason_code=passthrough_reject`；place 准入 ok、断点唯一在 C `POST /prompt` 准入闸。

### 1.4 定性（不作内部根因裁断）

申报声明已给值（1.1），运行态 403 未消除（1.2、1.3）：「申报后提交不再落 403」在两次在册活体读数下**未证实**。双钟对照逐字同字面：C 回帖 2026-12-28T15:52:58Z 称申报后不再落 403，复验 R2 2026-12-28T17:30:23Z 发 1 仍 403（task `t-c49bf0baca3b5f03`），本发 2026-12-29T05:10:09Z 发 1 仍同字面 403（task `t-59bf5363bfa5a8dc`）。申报段是否落盘／装载／实例名映射是否对位属 C 侧内部面，我方只读面无法直证，**本件不作内部根因定谳**，只请 C 侧逐项给值（见 §三）。§二先行排除「图谱问题导致 403」这一在册已证伪的归因面：投送图谱已由判定件 v2 终判正确，403 断点只剩申报生效与映射面。

## 二、事实举证（本 v2 的核心补强）

本节补齐 v1 缺口：当次实际投送的工作流图谱证据与 403 事实举证原文，证明投送的不是拼接错误图谱、403 回包零节点错误、place 准入 ok，断点唯一在 C `POST /prompt` 准入闸。

### 2.1 当次实际投送的工作流图谱证据（本发留存行，提交 `3ccab726` §三）

本发留存 pending＋result 两行（`task_id=t-59bf5363bfa5a8dc`，seq 1／2）同源恒等，图谱指纹逐字如下：

- `graph_sha256=5fe72dda33cbf2f9cfc4a41b08020958a93c81ec1dfe7c011c68dbe06454ce77`、`graph_bytes=1957`；
- 外壳单键 `{"prompt": …}`，内层 14 节点（模板 30 节点剪去 L1–L16 占位族后所得；剪枝规则真源见取证件 `ced9ee88` §二）；
- entry_params 四键原文（pending=result 同源恒等，逐键全等）：

```json
{"prompt": "OUTPUT-FETCH live retest: a single blue square centered on a plain white background, minimal flat graphic. (pure text-to-image, no reference images)", "model": "qwen_image_2_1", "size": "1024x1024", "seed": 42}
```

- 图内槽位：`474.inputs.prompt`＝`…(pure text-to-image`、`474.inputs.negative_prompt`＝`reference images)`（拆分规则真源见取证件 `ced9ee88` §一）、`475.inputs.noise_seed=42`；L1–L16 节点零在场、`474.inputs.images.*` 全缺席。

### 2.2 对照结论（判定件 v2 `96c69535` 已审签）

判定件 v2（`arch-tk2-verdict-v2-r1-2026-12-29.md`，提交 `96c69535`）独立重跑读数：L1–L6 全绿——L2 bindings 九键逐键恒等（prompt／negative_prompt 按拆分函数比对九键 `equal=true`、width／height 由 size 拆分 1024／1024、seed 42、steps／cfg／sampler_name／scheduler 走模板缺省）、L5 `pruned == expected_pruned` 集合相等 `{L1..L16}`；差异归集白名单 D-1 ×3（cfg 1／sampler_name `euler`／scheduler `simple`）、D-2 ×1（剪枝集合相等）、D-3 ×1（steps 模板缺省 25），**零白名单外差异**；PRE 对拍通过（重编码代理口径如实登记：行内无原始 `payload_bytes`，以重编码复算为可机检代理，pending 与 result 双行 sha／bytes 恒等），坐实留存图谱即实际投送图谱。判词逐字：「**图谱正确、403 非图谱所致**」。投送的不是拼接错误图谱。

### 2.3 403 事实举证原文（本发）

- A 面回包逐字：`landing submit failed: http=403 {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`（`isError=true`，无 `task_id`／`prompt_id`）；
- CONSUME-LEG stage 链：`place_return ok=true`（`elapsed_ms=125.6`）→ `place_admitted` → `prompt_request` → `prompt_return elapsed_ms=11.7, http_status=403` → `passthrough_return elapsed_ms=142.1, ok=false, reason_code=passthrough_reject`；
- result 行 `resp_body` 逐字同上：`{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`http_status=403`，**零 `node_errors`**。

place 准入 ok、断点唯一在 C `POST /prompt` 准入闸；拒因不在图谱校验面，属 C 侧准入面 `registry_path_unset`（`registry_path_declare`）。

### 2.4 C 门面六键 6/6（排除「节点包未就绪」可能）

本发 S0 读数（`2026-12-29T05:09:23Z`）：`GET http://192.168.31.148:8080/comfy/object_info`（Bearer 门面令牌 fp8 `2818a2b4`，内存读断言）HTTP 200、BYTES=5077721；六键 `HjhLoadAudio/HjhLoadImage/HjhLoadVideo/HjhSaveAudio/HjhSaveImage/HjhSaveVideo` 6/6 PRESENT；R2 承沿同读数。节点包在册在场，「节点包未就绪」可能排除。

## 三、三问（请 C 侧逐项给值，不作定谳）

1. **申报段生效时点**：`plugin_declaration.json:165–183` 申报段是否已随换码装载现效？装载完成时点为何（换码／重启时刻）？请与本发读数时点（驱动钟 `2026-12-29T05:10:09Z`）对位说明：本发发射时申报段是否已现效。若尚未装载，请给装载排期（具名时点，禁「尽快」类不可判值）。
2. **运行态现读申报段＋加载日志**：现效 `plugin_declaration.json` 申报段内容（comfy-A／comfy-B／comfy-V6 三行现读摘录）与装载日志（申报段被加载的痕迹）请给值。特别请说明：现读 `plugin_declaration.json:165-183` 的 models 基路径与运行态实际加载的申报段是否一致；本发（驱动钟 `2026-12-29T05:10:09Z`）时，运行态读到的申报段值是否为 1.1 所报路径 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`。
3. **实例名映射落点**：我方提交实际落到哪个实例名（comfy-A／comfy-B／comfy-V6 哪一枚）？申报键与实际实例名是否一致？准入闸取哪个实例的申报段？若为装载问题，请给装载完成时点；若为实例名映射问题，请给实际落点实例名与申报键对照。

回执要素＝口径给值式：三问逐项具名给值（时点、现读摘录、落点实例名），附装载日志或路由清单摘录一枚；回执落贵方 outbox，投递归主理转递窗。时效＝随贵面下一收口拍；禁「尽快」类不可判值。

## 四、验收

贵侧三问给值后，我方以发 1 同形复验为判据（独立 QA 席另窗执行，单轮、凭据自携，命令中 key 只用 `$KEY` 占位符，验收记录零明文凭据、只记 fp8 形或具名引用）：

1. **消除判据**：同形复验——`generate_image`／`qwen_image_2_1`，1024×1024，seed 42，无 ref——受理回包含 `prompt_id` 且无 403（无 `registry_path_unset`）即消除；仍得 403 `registry_path_unset` 则维持未消除，按三问给值继续排查。
2. **消除后续跑**：受理消除后，按原 4 发形（t2i＋ref 夹具：t2v `minimax_h3_fl2va`、图像 ref NAS 路径加载 `krea2_style_reference_local`＋`image_refs`、music t2m `minimax_music_3`）另窗复跑；判据承沿 C 回帖修正口径：generate 受理 → `GET /comfy/history/{pid}` 非空且 `outputs[*][*]` 含 filename／subfolder／type 三键 → 按三键拼 `/comfy/view` 拉取字节非空 → A 台账 `output_paths` 与 C history 逐字命中。

## 五、不做什么

- **零新契约、零扩接口**：不新立契约，不要求新增任何生成域路；两步组合（history 读三键 → view 取字节）为唯一姿势（原工单 §四承沿）。
- **不追问已在册口径**：`/comfy/view`＋`/comfy/history[/{pid}]` 在册、view 缺文件 404、history/{pid} 三键、generate 成功只回 `{prompt_id, node_id}` 等 C 回帖已给值项采认，不复议、不复核。
- **零改 A/B 码面**：不要求 A 改取回腿／提交腿，不要求 B 侧任何动作；A 侧随动止于验收一发与读数回注。
- **不动准入闸语义**：`registry_path_unset` 禁猜路径口径、`not_in_registry`、`references_unsupplied`、`generate_render_failed`、权重准入闸扁平形制、401 两层闸与错误闭集语义全部零改；`/comfy/prompt` 字节零动。
- **不重开图谱正确性**：图谱正确性已由判定件 v2 `96c69535` 终判（判词「图谱正确、403 非图谱所致」）；本件只问申报生效与映射，不作图谱归因、不重跑图谱对照。
- **不触 LLM 域**：`/v1/*` 与内核面零涉及；本件不施工、不预设修法、不动历史判词。
- **纯净扫描**：全文零明文 key／token；凭据只写 fp8 形或具名引用（桥键 fp8 `394f6125`、门面令牌 fp8 `2818a2b4`、命令中 key 只用 `$KEY` 占位符），不写值。

效力域声明：本件为草案 v2，**候主理人审签、未投递**；成文席写权域止于本件（`.collab/outbox/`）；对 002 机与贵面仓内一切路径零写申明；跨仓投递归主理人转递通道（渠道 `petercham/token-ledger-proxy` issue #12）；消费判据归属贵面侧；失效发现面＝随动账各自负责。

投递前对账义务申报：本件所引主张均出在册提交哈希锚（判定件 v2 `96c69535`、实弹回执 `3ccab726`、TK-4 部署 `3389dd6c`／终判 `046becc5`、复验 R2 `4f1d2212`、C 回帖 comment id `8155868469`、v1 草案 `5030d397`、取证件 `ced9ee88`）与一手读数登记；未引用 claim 登记表（claim-register）内主张，如实登载非静默跳过。

依据链（提交哈希锚）：判定件 v2 `96c69535`、实弹回执 `3ccab726`、TK-4 部署 `3389dd6c`、TK-4 终判 `046becc5`、复验 R2 `4f1d2212`、C 回帖 comment id `8155868469`、v1 草案 `5030d397`、取证件 `ced9ee88`、TK-2 票 `26b019cb`。

（件尾自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行) 见下行）

本件自哈希登记＝sha256(本行之前全文)＝**2f0997e7e06ba961d83f94104c2c53332b4a551ee8e89d341ace7d9bddda778e**

````

### 3.3 被针对的我方 #12 回帖 §三原文（comment `8155868469`，`2026-12-28T15:52:58Z`）

```text
## 三、`registry_path` 申报已给值，`registry_path_unset` 在已申报面不可达

申报段在位（`plugin_declaration.json:165–183`），C 侧具名给值如下：

| 实例名 | models 基路径 |
|---|---|
| `comfy-A` | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` |
| `comfy-B` | 同上 |
| `comfy-V6` | 同上 |

同目录 `models.local.yaml` 存在时由读腿自动并入。申报后提交不再落 403 `registry_path_unset`；不在册名/别名继续 403 `not_in_registry` 拒放（`split_gateway.py:908–916` 分流在册）。
```

### 3.4 #12 创单正文（A 侧 `2026-12-28T13:44:42Z`）与 403 相关原文

```text
3. **image／video／music 三类入口 403 `registry_path_unset`**：`landing submit failed: http=403`——语义提交路准入在注册表申报段缺位处拒放，注册名尚未进入「在册与否」判定。

### 诉求 ③ registry_path 申报段补齐

请贵侧补齐注册表申报段（`registry_path` 申报面）；申报后，入口 `403 registry_path_unset`（§2.12：注册表申报段缺位＝禁猜路径）在已申报面消除——已注册名提交不再以 `registry_path_unset` 拒放。申报路径以贵侧具名给值为准；A 侧零猜测（禁猜路径口径保留）。申报后仍不在册的名单继续以 `403 not_in_registry` 拒放（语义不变，不混并）。

4. **registry_path 申报后消除**：同一已注册名提交不再返回 `403 registry_path_unset`（200 受理，或仅当名确不在册时 `403 not_in_registry`——两码区分如实登记）。
```

---

## 四、「403」主体与对象判定（引文依据）

**判定**：403 是 **A 侧（NAS 算力池网关）向 C 侧（我方，002 机 / `192.168.31.148:8080`）发起生成域提交时，C 侧 `POST /comfy/prompt` 准入闸返回的 HTTP 403**，响应体逐字 `{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`isError=true`。主体＝我方 C 网关准入闸（返回方）／A 侧 landing submit（收受方）；对象＝A 侧提交的 `generate_image`／`qwen_image_2_1` 等生成请求在 C 侧注册表申报/装载面被拒放。

逐字引文依据（均出 comment `8175316840`）：

1. §1.2 复验 R2（驱动钟 `2026-12-28T17:30:23Z`，task `t-c49bf0baca3b5f03`）：「`landing submit failed: http=403 {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`isError: true`，无 `task_id`／`prompt_id`／`status`」；「`place 准入 elapsed_ms=3.7, ok=true` → `place_admitted`（3.8ms）→ `prompt_request` → `prompt_return elapsed_ms=19.7, ok=false, http_status=403` → `passthrough_return elapsed_ms=28.4, ok=false, reason_code=passthrough_reject`；A 提交侧 `initialize`／`tools/call` HTTP 200 正常，断点唯一在 C `POST /prompt` 准入闸。」
2. §1.3 本发实弹（驱动钟 `2026-12-29T05:10:09Z`，task `t-59bf5363bfa5a8dc`）：「A 面回包原文逐字：`landing submit failed: http=403 {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`isError: true`，无 `task_id`／`prompt_id`」；「`gate ok=true` → `passthrough_enter` → `place_return elapsed_ms=125.6, ok=true` → `place_admitted` → `prompt_request` → `prompt_return elapsed_ms=11.7, ok=false, http_status=403`」。
3. §2.3 定性：「`result` 行 `resp_body` 逐字同上：`{"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`，`http_status=403`，**零 `node_errors`**。」「place 准入 ok、断点唯一在 C `POST /prompt` 准入闸；拒因不在图谱校验面，属 C 侧准入面 `registry_path_unset`（`registry_path_declare`）。」
4. §2.1/§2.2 排除图谱因：判定件 v2 `96c69535` 判词逐字「**图谱正确、403 非图谱所致**」；§2.4「`GET http://192.168.31.148:8080/comfy/object_info`（Bearer 门面令牌 fp8 `2818a2b4`，内存读断言）HTTP 200、BYTES=5077721；六键 `HjhLoadAudio/HjhLoadImage/HjhLoadVideo/HjhSaveAudio/HjhSaveImage/HjhSaveVideo` 6/6 PRESENT；R2 承沿同读数。」

**候选解释排除表**：

| 候选解释 | 判定 | 依据 |
|---|---|---|
| A 侧在 GitHub 上操作遇 403（API rate limit / 权限 / 仓库权限） | **排除** | 本次只读 GET 全 200；`GET /rate_limit` core remaining 4998/5000；repo permissions 全 true；A 侧回包为应用 JSON 错误体而非 GitHub API 错误体 |
| A 侧调用我方 8080 服务收到 HTTP 403 | **成立（本发真值）** | 上引 §1.2/§1.3/§2.3 逐字回包与 stage 链 |
| 我方 8080 keyauth 鉴权 403 | **排除** | `collector_proxy.py` 全文 `403` 零命中；鉴权失败为 401 @ :2923/:3340；A 侧带 key 探针 200、place 准入 ok |
| A 侧转述终端用户/平台收到 403 | **排除** | 回包来自 A 侧自身 `landing submit failed` 与 CONSUME-LEG `prompt_return`，非第三方平台 |
| 图谱错误 / 节点包未就绪导致 403 | **排除** | 判定件 v2 判词「图谱正确、403 非图谱所致」、零 `node_errors`、六键 6/6 PRESENT |

**不可考部分**：C 侧运行态申报段是否已装载、装载完成时点、实际落点实例名与申报键是否对位，A 侧明示「属 C 侧内部面，我方只读面无法直证，**本件不作内部根因定谳**」；本席只读亦无法直证 A 机运行态，须以 C 侧运行态现读/日志补证。

---

## 五、我方 8080 鉴权面与 403 代码面只读交叉核对（零明文 key）

### 5.1 `gateway/collector_proxy.py` 顶闸 403 返回点核查

- 全文 `grep "403"` = **0 命中**；顶闸无 403 返回点。鉴权失败一律 HTTP **401**，body 为 `_AUTH_401_BODY`（:1572，`{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}` 字节精确 engine 0.7.1 形制），并附 `WWW-Authenticate: Basic realm="gateway"`。
- `do_POST` :2893：`authv = _basic_key_view(self.headers)`（:2904）；分支 `if path not in _AUTH_ALLOW and not _auth_ok(authv, cfg)`（:2905）→ 写 `rejects-<day>.jsonl`（:2918–2921）→ **`_send_fixed(401, ...)` @ :2923** → return。
- `do_GET` :3272：`/capabilities` 与 `_monitor_ext.answer` 本地臂先行（:3275/:3299，200）；穿透臂 `if (gpath not in _AUTH_ALLOW and not (gpath in _PROBE_ALLOW_ROUTES and _probe_ip_ok(...)) and not _auth_ok(authv, cfg))`（:3329–3332）→ 写 rejects 行（:3335–3338）→ **`_send_fixed(401, ...)` @ :3340** → return。
- 结论：任何 key 缺失/错配只会落 401，不会产生 403；A 侧所述 403 与顶闸无关。

### 5.2 `gateway/keyauth.py` 判定链（file:line 现读）

- `auth_ok(headers, cfg)` :371–381：fail-closed 包装，任何异常打印 `decision error (<type>) -> rejecting` 并返 False，绝不外泄到连接层。
- `auth_ok_decide(headers, cfg)` :384–413：`ring = key_ring(cfg)`（:385）→ `raw = raw_key(headers)`（:386，Authorization/x-api-key/已改写视图，无新 header 分支）→ 空即 False（:387–388）→ `fp = hashlib.sha256(raw.encode("utf-8","surrogateescape")).hexdigest()[:8]`（:407）→ **指纹腿** `if ring and fp in ring: return True`（:408–409）→ **直通腿** `try: return _direct_key_hit(raw, cfg)`（:410–413，异常＝直通腿拒）；两腿析取，不再有 `if not ring: return False` 早退。
- `load_keybook(path)` :198–230：指纹册 JSON `{"<fp8>": "<label>", "_usage": ...}`，顶层非 dict 或不可读返 None；非 8 位小写十六进制 fp、空 label、`_usage` 均剔除（脏行不抛）。
- `key_ring(cfg)` :233–267：读 cfg `auth_key_files`，mtime+size 守卫热读；全不可读返 None＝fail-closed；按文件序 `ring.update`（后册同 fp 覆 label）；状态迁移仅打印 none/empty/ok，无 key 材料。
- `load_direct_keys(path)` :274–307：明文直通册独立装载器（与 `load_keybook` 结构隔离，保证指纹册零明文律）；顶层 dict 校验、非空 raw/label、跳过 `_usage`。
- `direct_key_ring(cfg)` :310–351：cfg `direct_key_files` 非 list 视为缺位（B3 非字符切分守卫）；mtime+size 热读；全不可读返 None；状态迁移仅打印状态词。
- `_direct_key_hit(raw, cfg)` :354–368：`hmac.compare_digest` 全环比较、无短路，hit 累积 OR，仅依赖环大小而非命中位置。

### 5.3 `config.json` 与两册在位情况（只报键名与指纹，绝不打印明文 key）

- `config.json` 键在位：`direct_key_files`（list, len 1）= `["data/direct-keys.json"]`；`auth_key_files`（list, len 1）= `["data/auth-keys.json"]`；`key_labels`（dict, len 4）= 指纹键 `514c6a7e`/`9eb6250d`/`31acd3ee`/`b21d2552`；`key_fp` **不在位**；`direct_key_labels` 不在位。
- `data/auth-keys.json`：除 `_usage` 共 **9 条**，全部为 8-hex 指纹键：`9eb6250d`, `31acd3ee`, `b21d2552`, `514c6a7e`, `2818a2b4`, `3cf17374`, `4e4127cb`, `e54f8553`, `f6d9412f`。含 A 侧 §2.4 所述门面令牌 fp8 `2818a2b4`。label 值不打印。
- `data/direct-keys.json`：除 `_usage` 共 **4 条**，原始明文 key 均不打印；四条 raw key 的 `sha256[:8]` 指纹依次为 `514c6a7e`, `9eb6250d`, `31acd3ee`, `b21d2552`，与 `config.json` `key_labels` 四枚指纹一一对应。
- 结论：双接入腿（指纹环＋明文直通环）均在职；无 key 形态缺位导致 403 的迹象（且 keyauth 只返 401）。

### 5.4 实际 403 的代码面候选定位（生成域注册表准入闸）

**主路径（与 A 侧回包逐字节同形）**：

1. `gateway/plugins/comfy_split/split_gateway.py:5181`（`h_prompt` 入栈前置）：`rej = _weights_gate(graph, ext)`；命中拒即 `_metering_submit_row(..., rej=rej, ...)`（:5190）并 `return web.json_response(rej[1], status=rej[0])`（**:5191**）。
2. `:715 _weights_gate(graph, prompt_ext)` → `:729` `if not _split_switch_face(): return None`（直投基线模全闸旁路）；分段模 True → `:731 rej = _registry_gate(graph, prompt_ext)`。
3. `:774–800 _registry_gate(graph, prompt_ext)`：`names = _weights_extract(graph)`（:785，空则 None :786–787）→ `face, fwhy = _registry_weight_face()`（:788）→ **`:789–791` `if face is None: return 403, {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}`**；否则 `:792–799` 缺权重枚返 `403 {"error": "not_in_registry", "weights": missing, "unlock_ref": "registry_register"}`。
4. `:736–771 _registry_weight_face()` → `:747 _registry_face.registry_load()`；`state is None` 即 `:749 return None, (why or "registry_path_unset")`。
5. `gateway/plugins/comfy_split/registry_face.py:85–130 declared_paths()`：单源 `plugin_declaration.DECLARATION_PATH`（`plugin_declaration.py:25–26`，env `GATEWAY_DECLARATION` 或 `gateway/plugins/comfy_split/plugin_declaration.json`）；文件读败（:102）、`registry_paths` 非 dict（:105）、`instances` 非 list（:108）、合法条目剔后为空（:129）均返 `([], "registry_path_unset")`。
6. `registry_face.py:205–281 registry_load()`：declared_paths 缺位 → `(guard("unset","registry_path_unset"), None, pwhy)`（:214–224）；否则逐实例 `yaml.safe_load(open(e["models"], encoding="utf-8"))`（:236–237）——`FileNotFoundError` 记 `absent_seen` 跳过（:238–240）、解析或形状败抛 `ValueError`（:241–271）；全部实例 `FileNotFoundError` → `why = "absent"`（:266–267）；`state is None` 且无 last-good 时仍返 `state=None`（:272–281）。

**代码级重要事实（实读锚，供主理人裁定）**：`_registry_gate` :788 已取得 `_registry_weight_face()` 的 `fwhy`，但 **:790–791 在 `face is None` 时硬编码 `registry_path_unset`／`registry_path_declare`，未透传 `fwhy`**。因此 A 侧所见扁平 403 体**不唯独表示「申报段缺位」**——凡 `registry_load()` 返回 `state=None`（`models.yaml` 不存在、YAML 解析败、条目形状拒、实例基路径全缺位且无 last-good）均会落成同一字面 `registry_path_unset`。A 侧三问聚焦申报段装载与实例名映射与该事实同向，但仅凭 403 字面不能定谳其内部根因。

**本仓静态文件现读（不可外推 A 机运行态）**：`gateway/plugins/comfy_split/plugin_declaration.json:165–183` 确有 `registry_paths.instances` 三实例（`comfy-A`/`comfy-B`/`comfy-V6`），`models` 均为 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`，与 C 侧 #12 §三给值逐字一致；本仓文件 185 行、6936 字节。此为**静态文件现读**，不证明 A 侧运行态 `192.168.31.148:8080` 进程实际装载该文件或该路径可解析。

### 5.5 「哪类请求在哪一行返 403」候选定位表

| 请求类别 | 返回码与响应体 | 代码行锚 | 与本发关系 |
|---|---|---|---|
| POST/GET 无 key 或错 key | **401** `{"error":{"type":"authentication_error","message":"missing or wrong API key"}}` | `collector_proxy.py:2923` / `:3340` | 排除（A 已过闸） |
| `POST /comfy/prompt`（graph 可提权重枚、分段模 True、注册面 `state=None`） | **403** 扁平 `{"error":"registry_path_unset","unlock_ref":"registry_path_declare"}` | `split_gateway.py:790–791` via `:5181`/`:5191`；`registry_face.py:205–281` | **本发主候选（逐字同形）** |
| `POST /comfy/prompt`（注册面可用、权重枚缺） | **403** `{"error":"not_in_registry","weights":[...],"unlock_ref":"registry_register"}` | `split_gateway.py:798–799` | 排除（回包无 weights） |
| `POST /comfy/generate`（注册面不可用） | **403** 嵌套 `{"error":{"message":...,"type":"admission_error","code":"registry_path_unset"}}` | `split_gateway.py:908–916` | 排除（回包为扁平形制，非嵌套） |

**定谳所需证据（本席未自行发任何请求）**：A 机运行态 `GATEWAY_DECLARATION` 环境变量值与现效 declaration 文件 `registry_paths` 段摘录；8080 控制台 `[gateway] registry face unset`／`[gateway] registry face rejected`／`[gateway] registry weight face degraded`／`[gateway] intake refused` 归因行；三实例 `models.yaml` 文件存在性与 YAML 形状；A 侧实际提交落点实例名与 `split_switch_face()` 现值；带 key 的 `GET /comfy/ports` 或 `/comfy/status` 查询面回显。

---

## 六、A 侧新诉求 / 质疑清单（逐条引原文，出 comment `8175316840`）

1. **对「申报后不再落 403」的直接反驳**（§1.4）：「申报声明已给值（1.1），运行态 403 未消除（1.2、1.3）：「申报后提交不再落 403」在两次在册活体读数下**未证实**。」「双钟对照逐字同字面：C 回帖 2026-12-28T15:52:58Z 称申报后不再落 403，复验 R2 2026-12-28T17:30:23Z 发 1 仍 403（task `t-c49bf0baca3b5f03`），本发 2026-12-29T05:10:09Z 发 1 仍同字面 403（task `t-59bf5363bfa5a8dc`）。」
2. **三问 ① 申报段生效时点**（§三.1）：「`plugin_declaration.json:165–183` 申报段是否已随换码装载现效？装载完成时点为何（换码／重启时刻）？请与本发读数时点（驱动钟 `2026-12-29T05:10:09Z`）对位说明：本发发射时申报段是否已现效。若尚未装载，请给装载排期（具名时点，禁「尽快」类不可判值）。」
3. **三问 ② 运行态现读申报段＋加载日志**（§三.2）：「现效 `plugin_declaration.json` 申报段内容（comfy-A／comfy-B／comfy-V6 三行现读摘录）与装载日志（申报段被加载的痕迹）请给值。特别请说明：现读 `plugin_declaration.json:165-183` 的 models 基路径与运行态实际加载的申报段是否一致；本发（驱动钟 `2026-12-29T05:10:09Z`）时，运行态读到的申报段值是否为 1.1 所报路径 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`。」
4. **三问 ③ 实例名映射落点**（§三.3）：「我方提交实际落到哪个实例名（comfy-A／comfy-B／comfy-V6 哪一枚）？申报键与实际实例名是否一致？准入闸取哪个实例的申报段？若为装载问题，请给装载完成时点；若为实例名映射问题，请给实际落点实例名与申报键对照。」
5. **回执要素与时效**（§三末段）：「回执要素＝口径给值式：三问逐项具名给值（时点、现读摘录、落点实例名），附装载日志或路由清单摘录一枚；回执落贵方 outbox，投递归主理转递窗。时效＝随贵面下一收口拍；禁「尽快」类不可判值。」
6. **验收消除判据**（§四.1）：「同形复验——`generate_image`／`qwen_image_2_1`，1024×1024，seed 42，无 ref——受理回包含 `prompt_id` 且无 403（无 `registry_path_unset`）即消除；仍得 403 `registry_path_unset` 则维持未消除，按三问给值继续排查。」
7. **消除后续跑**（§四.2）：「受理消除后，按原 4 发形（t2i＋ref 夹具：t2v `minimax_h3_fl2va`、图像 ref NAS 路径加载 `krea2_style_reference_local`＋`image_refs`、music t2m `minimax_music_3`）另窗复跑；判据承沿 C 回帖修正口径：generate 受理 → `GET /comfy/history/{pid}` 非空且 `outputs[*][*]` 含 filename／subfolder／type 三键 → 按三键拼 `/comfy/view` 拉取字节非空 → A 台账 `output_paths` 与 C history 逐字命中。」
8. **不做什么 / 边界声明**（§五，供裁定范围）：「零新契约、零扩接口」「不追问已在册口径」「零改 A/B 码面」「不动准入闸语义（`registry_path_unset` 禁猜路径口径、`not_in_registry`、`references_unsupplied`、`generate_render_failed`、权重准入闸扁平形制、401 两层闸与错误闭集语义全部零改；`/comfy/prompt` 字节零动）」「不重开图谱正确性」「不触 LLM 域」「纯净扫描：全文零明文 key／token；凭据只写 fp8 形或具名引用（桥键 fp8 `394f6125`、门面令牌 fp8 `2818a2b4`、命令中 key 只用 `$KEY` 占位符），不写值」。

---

## 七、待主理人裁定项

1. **对 A 侧 #12 三问的领办归属与给值口径**：是否由 C 侧运行态维护席现读 002 机 `192.168.31.148:8080` 的 `GATEWAY_DECLARATION`、现效 `plugin_declaration.json:165–183`、装载/拒发日志与实例名映射并具名给值；本报告为只读查收，不代写回帖、不执行任何外发动作。
2. **对我方 #12 §三表述的处置**：是否承认「申报后提交不再落 403」在两次活体读数下未证实并订正口径；是否将 §5.4 的 `_registry_gate` 未透传 `fwhy` 事实纳入排查（即 403 字面不可单独证明申报段缺位）。
3. **A 帖效力域与投递状态不一致**：A 帖题头/件尾自称「回帖草案 v2・候主理人审签后转递投递」「未投递」，但实已发在 GitHub #12；是否按已投递现态受领、以及主理人转递通道如何接续，待裁。
4. **鉴权侧进一步排查必要性**：本发 403 不在 keyauth 面（A 已证带 key 200、place 准入 ok），故 keyauth 侧无本发必查项；是否仍需就 `2818a2b4` 等指纹环做无关例行核对，由主理人裁量。
5. **本席写面与凭据自证**：本报告唯一写面＝`.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`；全文零明文 key/token/password，仅记 8-hex 指纹与哈希；所有 GitHub 操作为只读 GET，无 POST/PATCH/DELETE，无 git 写操作，无本机服务请求。


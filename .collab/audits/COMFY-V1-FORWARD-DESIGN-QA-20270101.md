# 审计：8080 `/comfy/v1/*` 能力面转发腿设计件

- 日期：2027-01-01（本地）
- 席位：质量席（comfy-v1-forward-qa）
- 被审件：`.collab/architect/COMFY-V1-FORWARD-DESIGN-20270101.md`（176 行，落笔时未入链，工作树 `??` 状态）
- 性质：只读审计。未改任何代码/注册表/工作流/权重，未手拉进程，未 git commit/push。全部行号为审计时现读。

## 结论先行

**有条件通过。** 转发腿核心裁定（handler 层显式转发至固定 `D_URL`、body 零改写、只转发 `Content-Type`、顶闸零二次鉴权、pending 异步约束、产物 url 直指 1101 登记为已知面）经现读核实成立；但设计件存在 **5 项必补**，其中必补 1（DELETE 经 8080 不可达）与必补 2（T-0 计数 14→19 错误）必须在派票 1 前订正——按现设计派单，施工席会产出经 8080 不可达的死路由且自测假绿，并按错误目标数滚 T-0 钉。必补订正后可进票 1 施工。

---

## 一、落点与路由闭集 —— 基本通过，计数不通过

**通过部分（现读证据）：**

- `_build_app` 路由注册段现读 `plugins/comfy_split/split_gateway.py:8377-8423`，`return app` 在 8432；设计所称插入点（`/comfy/admin` 注册行 8423 之后、`return app` 之前）与 handler 落位（`h_upload` 5318-5338 之后、`h_object_info` 5341 之前）均可落。
- 现有路由与新增 5 枚无冲突：现册无任何 `/comfy/v1/*` 注册；未注册路径经 `handle_request` 的 `HTTPException` 兜底折 `404 route_not_registered`（8792-8821），与依据件 `YUE2-COVER-8080-SEG-VERIFY-20270101.md` §3 实测一致。
- 5 枚上游路径与 RoundAbout `gateway/routes.py:39-51` 对位：`POST /v1/audio/music`（39）、`GET /v1/audio/tasks/{id}`（40）、`DELETE /v1/audio/tasks/{id}`（41）、`GET /v1/models`（50）、`GET /v1/models/{model_id}`（51）。禁通配、余路径落 404 兜底的裁定与 default-deny 纪律一致。
- 「不是门转发腿」论证成立：`_door_hit`（6772-6780）依赖 `request.url.port`，`_runtime_fixed_async`（8713-8719）注释明示 `make_mocked_request` 无 host、port 为 None 恒零命中；`_DOOR_NATIVE`（6742-6744）确为 ComfyUI 原生路径闭集，不含 `/v1/*`。

**不通过部分：**

1. **T-0 计数错误（必补 2）**：设计 §6.1 A-1 称「既有 14 枚 + 新增 5 枚 = 19 枚（关闸时）」，系误抄 `tests/selftest_termdom_rename.py:18-19` 的过期头注。现读 T-0 实测面：`t0_router_closure`（202-229 行）`expect_off` 为 20 枚（`RENAMED_11` 11 + `TRANSITION_LEG` 1 + `STATUS_FACE` 1 + `UPLOAD_LEG` 1 + `ADMIN_FACES` 2 + `GENERATE_LEG` 1 + `REGISTRY_SYNC_LEG` 1 + `REGISTRY_HASH_CONTENT_SYNC_LEG` 2），`T0a` 断言文案即「(20)」，`T0d` 断言开 `GATEWAY_METER_EXIT` 闸仅 +1 `/comfy/metering`。正确目标：关闸 **20 → 25**、开闸 21 → 26（若 5 枚全注册）；T-0 须同步加 method×path 存在性钉（GET 与 DELETE 共用一路径，路径集去重后仍计 5，但须逐方法钉死，沿 T0f 2369-238 行 `T0f` 先例）。
2. **未覆盖的 RoundAbout `/v1/*` 面未显式出域（必补 5）**：`routes.py:31-81` 另有 `POST /v1/images/generations`、`POST /v1/images/edits`、`POST /v1/images/remove-background`、`POST /v1/audio/speech`、`POST /v1/videos/generations`、`GET/DELETE /v1/{images,videos}/tasks/{id}`、`GET /v1/{audio,images,videos}/files/{name}`、`/health`、`/admin/reload`、`/roundabout/*`。设计未声明这些面为何不在射程。对验收目标 yue2-cover 不构成阻碍：四轮实跑只用 `POST /v1/audio/music` + `GET /v1/audio/tasks/{id}` + `/view`（依据件 §1、RUN4 回执第 36/41/42 行），`models.local.yaml:481-483` 的 yue2-cover 亦只走 music 档。但设计须显式写「其余 `/v1/*` 出域、另票」，否则「5 枚即完整能力面」的读法会误导后续消费。

## 二、目标选段 —— 通过

- `D_URL` 现读 `split_gateway.py:145`：`_URLS.get("D", "http://127.0.0.1:1101")`；`_profile_apply`（181-189）按 profile `hosts[].name == "D"` 重绑。设计「读模块级 `D_URL` 现值、禁硬编码」与 `h_upload`（5327-5328）、`h_object_info`（5342）先例一致。
- 段别注（139-144：D=1101、T=2001、V=3001）与 `/comfy/prompt` full 落点 `_submit(D_URL, ...)`（4417）现读一致；`_aux_pick`（2262）确按 services 判定辅助段。
- 「固定 D_URL、不按 model 查段、不回落 T/V」与代码现状一致：`plugin_declaration.json` 的 `registry_paths.instances` 三实例同指 `custom_nodes/ComfyUI-Roundabout/models.yaml`；RoundAbout 能力面为整图单实例执行（`handlers.py:390-404` `music_generations` → `generate_music_tracked` → 同进程 ComfyUI 客户端），不走本仓分段链。
- `task_store` 进程内归属现读坐实：`gateway/tasks.py:1-13` 头注明「进程内内存表」，`task_store = TaskStore()`（120 行）；`handlers.py:476-488` `video_task` 查 `task_store.get`，未命中 404 `task_not_found`。轮询必须回原实例的裁定成立；D 不可达返 502 具名、不回落 T/V 的裁定成立。

## 三、透传语义 —— 基本通过，DELETE 前置条件缺失（必补 1）

**通过部分：**

- `_gate_dispatch`（`gateway/collector_proxy.py:2591-2625`）docstring 明示 method/path+query/头/body 零字节改写；`_runtime_fixed_async`（8713-8719）同样零改写。`[Verse]`/`[Chorus]` 逐字到达上游的链路论证成立。
- 头白名单只转发 `Content-Type` 与 `_door_forward`（6799-6803）先例一致；剥 `Authorization`/`x-api-key` 的依据充分：RoundAbout `gateway/config.py:293-294` `auth_enabled = auth_required and bool(api_keys)`，三宿主 bat（`start_comfyui.bat:131`、`start_comfyui_tv.bat:105`、`start_comfyui_vae.bat:66`）均无 `OPENAI_GATEWAY_API_KEYS` 注入（现读 grep 零命中），`auth:false` 与依据件实测一致；上游 `verify`（`gateway/auth.py:32-35`）在 `auth_enabled` 为假时直接放行。
- 剥前缀一次的依据成立：`_ALIAS_PREFIX = "/comfy"`（6753）、`_strip_alias_prefix`（6756-6762）单点剥一次；`_door_path_face`（6765-6769）「匹配面/转发面一并派生」形制可沿用。
- 响应 verbatim 回传（`h_upload` 5331-5333 形制）、不流式分片、pending 语义透传（`handlers.py:119-140` `_start_async_task` 立即返 200 + `{id, object:"image_generation.task", status:"pending", created_at}`；`schemas.py:44-47` `is_async` = `background=="pending"` 或 `async:true`）均与现读一致；`_OPENAI_STATUS`（463-472）映射在上游完成。

**不通过部分（必补 1）：**

- **DELETE 路由经 8080 不可达**：`collector_proxy.py` 仅定义 `do_POST`（2927）与 `do_GET`（3319），**无 `do_DELETE`**（全仓 `gateway/` grep 零命中）。`BaseHTTPRequestHandler` 对未定义方法直接回 501，请求永不进入顶闸与 `_gate_dispatch`。设计 §1.2 注册 `DELETE /comfy/v1/audio/tasks/{id}`、§4.1 称「DELETE 取消同转发」、§5.1 称顶闸覆盖，均为假命题；且 §7.1 票 1 写域不含 `collector_proxy.py`、§八明列禁动——按现设计，DELETE 路由只在 `_build_app` 直测（A-3 自测册）中「假绿」，经 8080 恒 501。V-1～V-5 亦无一枚 DELETE 判据，验收面完全漏测。
  - 处置二选一，派票 1 前必须裁定并订正设计：(a) **删除 DELETE**，能力面收窄为 4 枚（POST music / GET tasks / GET models / GET models/{id}），T-0 目标改为 20 → 24（开闸 21 → 25），取消任务经 1101 直连另行说明；(b) **扩写域**，票 1 增 `collector_proxy.py` 的 `do_DELETE`（顶闸 + `_gate_query` → `_gate_dispatch`，沿 `do_GET` 3376-3379 顶闸与 3456 `_gate_query` 支形制），并补 V-6 DELETE 经 8080 真机判据。在裁定前，不得按「5 枚」派单。

## 四、产物腿 —— 基本通过，兜底面登记不全（必补 4）

**通过部分：**

- `h_view`（5297-5307）以 `request.query_string` 原样转发 `T_URL + "/view?" + query_string`，上游 status verbatim 透传。RoundAbout 产物 url 的主形制确为原生 `/view?filename=...&subfolder=...&type=output`：`gateway/pipeline.py:88-97` `_native_view_url`，`generate_music`（999 起，1106 行）`au.ref` 在场时即用此形制；四轮实跑产物 URL 均为 `http://127.0.0.1:1101/view?...`（依据件 §1 表）。设计 §4.2「三参语义一一对应」成立。
- 「三宿主共享 `output/`」假设现读证据比设计所引更强：三 bat 均 `cd /d C:\Work\ComfyUI-cu130\ComfyUI`（`start_comfyui.bat:71`、`start_comfyui_tv.bat:67`、`start_comfyui_vae.bat:40`），且无 `--output-directory`/`--user-directory` 覆盖——ComfyUI `output/` 由 cwd 派生，同 cwd 即同目录。设计所引行号（131/105/66）与启动行现读一致。

**不通过/缺口部分（必补 4）：**

- 设计 §4.2 只写「`pipeline.py:97` `/view?` + `viewer.py:98` 同形」，未提 `generate_music` 的兜底分支：`au.ref` 缺位时产物落 `store.save` 并回 `/v1/audio/files/{name}`（`pipeline.py:1099-1109`；`handlers.py:624-630` `get_audio_file`）。该面不在 5 枚注册内。V-4 双取字节比对只对 `/view` 形制成立；若某次回包 url 为 `/v1/audio/files/*`，`/comfy/view` 双取必败。设计须补：V-2/V-4 前置断言「完成回包 `output.data[].url` 形制为 `/view?...`，否则停手报链（不以直连 1101 冒充经 8080 验收）」，并登记 `/v1/audio/files/{name}` 为出域面。
- V-4 判据本身可复跑：同 `filename/subfolder/type` 经 `/comfy/view` 与直连 `1101/view` 双取 sha256 恒等 + ffprobe 可解码、时长 > 0——与四轮实跑取证形制一致。`h_view` 无 try/except 的既有事实（T 段不可达时异常折 `handle_request` 502）设计未提，可作观察项，不阻断。

## 五、鉴权 —— POST/GET 通过，DELETE 随必补 1 处理

- 顶闸先于路由分流：`do_POST`（2939）、`do_GET`（3376-3379）现读一致；`/comfy/*` 不在 `_AUTH_ALLOW`（1575-1577）闭集；申报 `business_gate.route_prefixes: ["/comfy", "/facade/status"]`、`gate_kind: "handler"` 现读在册（`plugin_declaration.json`），`/comfy/v1/*` 天然在前缀内，申报零扩成立。
- handler 零二次鉴权与 KEYGATE 退役登记（`split_gateway.py:8424-8431`「插件进程内 handle_request 零闸语义」）一致；无 key 请求顶闸即 401 的实测见依据件 §3 表（`POST /comfy/v1/audio/music` 无 key → 401）。
- 与 `/comfy/generate`（8381，`_registry_h_generate` 896 起）不冲突的裁定成立：后者走读腿渲染 → 拆分判定/准入闸/入栈/计量受理链，能力面整图单实例执行不走该链——属能力面固有语义，设计已如实登记「不走拆分链、不走准入闸、不走计量」，不构成漏网。
- DELETE 的鉴权覆盖随必补 1：`do_DELETE` 缺位使「顶闸覆盖全部 5 枚」不成立；若走处置 (b)，`do_DELETE` 顶闸须与 `do_GET` 同形（`_AUTH_ALLOW` 排除 + `_auth_ok`）。

## 六、验收判据 V-1～V-5 —— 覆盖面基本成立，V-3 取证路径缺失（必补 3）

**通过部分：**

- V-1：`list_models`（`handlers.py:591-594`）回 `ModelList(data=[...])`，`get_model`（598-601）按 `registry.resolve` 应答；带 key 200 且 `data` 含 `yue2-cover` 可复跑（依据件 §3 已实测 `GET 1101/v1/models/yue2-cover` → 200）。
- V-2：`background:"pending"` 异步提交 + 轮询至 `status:"completed"`（`_OPENAI_STATUS` 466 行 `succeeded → completed`）可复跑；轮询间隔 ≥10s、上限 30 分钟写死。同步模式 600s 上限风险裁定成立：`_make_session`（5810-5812）`ClientTimeout(total=600)`，`handle_request` 等待上限 1800s（8781-8782）——handler 侧 session 超时先于内核等待上限咬住；`models.local.yaml:483` 注「整曲较慢（3 分钟歌 ≈ 10+ 分钟），建议 background=pending」现读一致。§3.4/§7.2 R-1「消费与验收一律走 pending」约束写死，成立。
- V-5：`/comfy/status`、`/comfy/queue`、`/comfy/generate`、`/comfy/prompt` 探活级回归 + termdom/parity 全绿可复跑（「探活级」的期望状态码定义交票 2 细化，见观察项）。
- 响应内产物 url 绝对化直指 1101 的已知面登记（§3.5）充分：`handlers.py:67-76` `_absolutize` 以 `settings.public_base_url or request.url.origin()` 补全，经转发时 origin 为 `127.0.0.1:1101`；零改写律下不重写 url、收口需 RoundAbout 侧 `PUBLIC_BASE_URL`（`config.py:270`）另立票——裁定与证据一致。

**不通过部分（必补 3）：**

- **V-3 的 prompt_id 获取路径不存在**：设计写「`GET 1101/history/{prompt_id}`（task 完成回包反查 prompt_id）」，但 `video_task` 完成回包（`handlers.py:490-508`）只含 `id/object/status/created_at/model/output/size`，**无 `prompt_id` 字段**。`prompt_id` 只存在于上游进程内 `task_store`（`tasks.py:36`，由 `on_submit` 回填），对外暴露面仅 `/roundabout/admin/queue`（`admin.py:155-162`）与 cancel 回包（`handlers.py:555`），均不在本设计转发面内。V-3 按现文执行，执行席在轮询完成后无从取得 prompt_id，会停手。须订正为可执行取法，例如：完成回包取产物 `filename` → `GET 1101/history`（全量）按 `outputs` 文件名匹配定位 prompt_id → 再取 `history/{prompt_id}` 验节点 25（`audio_yue2_music_cover.json` 节点 25 现读为 `YuE2GenerateMusic`，`inputs.lyrics` 在册）逐字一致 + `status_str == "success"`；或直连 `1101/roundabout/admin/queue` 取 prompt_id 后走 history。节点 25 逐字判据本身成立（RUN4 回执第 42 行即以此形制验过）。
- V-3 亦须明确 history 验的是**提交原始图**（上游 ComfyUI history 记录的渲染后图），与「body 零改写」链路的对位关系——现设计未点明，订正时一并写清（验的是上游渲染后节点 25 的 lyrics 输入，而非 8080 收到的原始 body）。

## 七、拆票与回滚 —— 基本通过，换件纪律与回滚措辞须收紧

**通过部分：**

- 票 1 写域闭集（`split_gateway.py` + 新自测册 `tests/selftest_comfy_v1_forward.py` + termdom T-0 滚更 + parity blob 钉滚更 + 回流件）方向正确：parity 钉确为 `git_blob_sha1` 现算（`tests/selftest_comfy_split_parity.py:1103-1142` P1 格），改 `split_gateway.py` 后必滚；A-3 自测册的 FakeUpstream 夹具格（剥前缀、body 逐字、头白名单、status 透传、502 具名、query 原样）覆盖设计语义面，可复跑。
- 2 票串行、不并行、不拆更细的裁定成立；票 2 只读实跑、无写面（除 `.scratch/` 探针与回流/证据件）成立。
- 单杀 8080 换件与看门狗纪律现读有先例：`TK-DEF-CONDCACHE-WRITEBACK-20261226-1` 部署回流「单杀 8080 旧 PID → 看门狗拉起新 PID；三宿主 PID 全程未变」；`TE-SM-ADAPT-UNBLOCK` 部署回流同形（`taskkill /PID` 单杀、看门狗 2 秒内拉起、宿主 PID 零变）。设计 §7.1 票 2「单杀 8080 换件（禁手拉段宿主进程）」与之对齐。

**不通过/缺口部分：**

- **必补 1 衍生**：若 DELETE 走处置 (b)，票 1 写域须增 `collector_proxy.py` 并在 §八禁动面中删该行；若走处置 (a)，票 1 验收 A-1/A-3 须删 DELETE 格。现设计两处写域/禁动面与 5 枚主张自相矛盾。
- **回滚措辞须收紧（并入必补 5 或订正时一并改）**：§7.2「`git revert` 该提交 + 重启 8080」未写死换件纪律。须改为「`git revert` 票 1 单提交 → 单杀 8080（`taskkill /PID`）→ 看门狗自拉 → 宿主 1101/2001/3001 零触 → `/health` 探活」，与票 2 换件同律；否则执行席可能手拉 8080 进程。
- V-4 的 `/v1/audio/files/*` 兜底面登记缺失（见必补 4）；票 2 判据须同步补 url 形制断言。

---

## 必补项清单（派票 1 前订正）

1. **DELETE 去留裁定**：`collector_proxy.py` 无 `do_DELETE`，`DELETE /comfy/v1/audio/tasks/{id}` 经 8080 恒 501。选 (a) 删 DELETE 收窄为 4 枚（T-0 目标 20 → 24），或 (b) 票 1 扩写域加 `do_DELETE`（顶闸 + `_gate_query` → `_gate_dispatch`）并补 V-6 DELETE 真机判据。同步订正 §1.2、§4.1、§5.1、§7.1 写域、§八禁动面。
2. **T-0 计数订正**：现值关闸 20 枚（`t0_router_closure` 202-229 行），非设计所称 14。5 枚全注册时目标为关闸 25 / 开闸 26；4 枚时为 24 / 25。新增 method×path 逐方法钉（GET/DELETE 同路径）。
3. **V-3 prompt_id 获取路径订正**：`video_task` 完成回包无 `prompt_id`。写死取法（全量 `GET 1101/history` 按产物文件名定位，或直连 `1101/roundabout/admin/queue`），并点明验的是上游渲染后节点 25 的 `inputs.lyrics`。
4. **V-4 产物 url 形制断言**：完成回包 `output.data[].url` 须为 `/view?...` 形制才走双取比对；`/v1/audio/files/{name}` 兜底面（`pipeline.py:1099-1109`）登记出域，命中即停手报链，不以直连 1101 冒充。
5. **范围与换件纪律收尾**：显式声明 RoundAbout 其余 `/v1/*`（images/videos/speech/files 等，`routes.py:31-81`）出域另票；§7.2 回滚改为单杀 8080 + 看门狗自拉 + 宿主零触的写死形制。

## 观察项（不阻断，可随订正一并处理）

- O-1：`h_view` 无 try/except，T 段不可达时异常折 `handle_request` 502 `runtime_handler_failed`；V-4 失败时须区分「T 段不可达」与「output 目录分家」两种归因。
- O-2：V-5「探活级」的期望状态码未定义（如 `/comfy/generate` 空 body 应为 400 `shape_error` 族），交票 2 细化。
- O-3：V-2 的 `reference_audio` 取值形制应沿 RUN4 `request.json` 现值（`input/` 下文件名），设计未点明文件名 vs 路径，执行席禁自创。
- O-4：设计 §2.1「`models.local.yaml` 亦在同一插件目录」与申报 `instances` 只指 `models.yaml` 的事实并存——选段裁定不受影响，但订正时可注明 local 文件不在申报 instances 闭集内。

# 设计：8080 网关 `/comfy/v1/*` 能力面转发腿

- 日期：2027-01-01（本地）
- 席位：架构席（comfy-v1-forward-arch）
- 依据件：`.collab/eng/YUE2-COVER-8080-SEG-VERIFY-20270101.md`（带 key 实测：`POST /comfy/v1/audio/music` 恒 `404 route_not_registered`；8080 `/comfy/*` 为进程内 handler 分发，门转发腿 runtime 形制恒零命中）
- 性质：**只出设计，不改代码、不改注册表/工作流/权重、不手拉进程、不 commit/push。** 全部行号为落笔时现读。

> **修订记录（2027-01-01，QA 审计有条件通过后按 5 项必补订正）**：①删 DELETE 路由，收窄为 4 枚（依据见 §一.2）；②T-0 计数订正为关闸 24 / 开闸 25 并补 method×path 钉（§六.1）；③V-3 prompt_id 取法写死为全量 history 按产物文件名定位（§六.2）；④V-4 加 `/view` 形制前置断言（§六.2）；⑤补范围声明与回滚纪律改写为「单杀 8080 + 看门狗自拉 + 宿主零触」（§一.4、§七.2）。观察项（h_view 异常臂、V-5 探活期望码、V-2 reference_audio 现值、models.local.yaml 申报面）已在相应节顺带回应。

## 〇、结论先行

**可实施，拆 2 张票（1 施工 + 1 部署验收，串行）。** 转发腿唯一落点＝`split_gateway.py` 的 `_build_app` 路由册新增 4 枚 handler 路由，handler 内以 body 原样转发至 D 段实例（`D_URL`）的同名 RoundAbout 路径。**不扩 `_DOOR_NATIVE`、不走门转发腿、不做按 model 查段、不回落 T/V、不改 `h_view`、不含 DELETE 取消腿。** 关键风险：①响应内产物 url 由上游 `_absolutize` 绝对化为直指 1101（零改写律下登记为已知面，不在本票收口）；②同步模式受 `_make_session` 600s 总超时约束，验收与消费一律走 `background:"pending"` 异步模式。

---

## 一、转发腿落点

### 1.1 裁定：`_build_app` 路由册新增 handler 路由（唯一落点）

- 文件：`plugins/comfy_split/split_gateway.py`
- 路由册函数：`_build_app`（路由注册段现读 `split_gateway.py:8377-8423`，`return app` 在 8432）。
- 插入点：**`/comfy/admin` 注册行（8423）之后、`return app`（8432）之前**，新增一组带头注的注册行（与 8381 `/comfy/generate`、8411-8422 admin 家族的「紧邻同域、/comfy 门前缀零扩」先例同形）。
- handler 函数：新增 `h_v1_forward(request)`（通用转发腿，一枚函数服务全部 4 路），落位在 `h_upload`（5318-5338）之后、`h_object_info`（5341）之前——与既有「上游原样转发」handler 家族（`h_view`/`h_upload`/`h_object_info`）同域相邻，复用其姿势。

### 1.2 注册的 4 枚路由（逐枚注册，禁通配）

| 方法 | 路由 | 上游路径（剥 `/comfy` 前缀一次后） |
|---|---|---|
| POST | `/comfy/v1/audio/music` | `/v1/audio/music` |
| GET | `/comfy/v1/audio/tasks/{id}` | `/v1/audio/tasks/{id}` |
| GET | `/comfy/v1/models` | `/v1/models` |
| GET | `/comfy/v1/models/{model_id}` | `/v1/models/{model_id}` |

上游路由真源：RoundAbout `gateway/routes.py:39-51`（`music_generations`、`video_task`、`list_models`、`get_model`）。**不注册通配 `/comfy/v1/*`**——注册层 default-deny 纪律（TERMDOM 刀一 8362-8376 头注：保证面从门层迁到注册层），其余 `/comfy/v1/*` 路径继续落 `handle_request` 的 `404 route_not_registered` 兜底（8792-8821）。

**DELETE 取消腿不含（裁定收口）**：内核 `gateway/collector_proxy.py` 仅有 `do_POST`（2927）与 `do_GET`（3319），无 `do_DELETE`——DELETE 经 8080 恒落 BaseHTTPRequestHandler 默认 `501`，且本设计写域不含 `collector_proxy.py`（§七.1、§八禁动面）。故 `DELETE /comfy/v1/audio/tasks/{id}`（上游 `cancel_video_task`）**不注册**；经 8080 的任务取消需求登记为未来另票（需先补 `do_DELETE` 顶闸腿 + 门分派，属内核面改动），本设计不含。T-0 method×path 钉须显式断言该路零注册（§六.1 A-1）。

### 1.3 为什么不是其他位置

- **不是门转发腿**：见 §五.3（`_door_hit` 6772-6780 依赖 `request.url.port` 命中 `_DOORS`；runtime 形制 `make_mocked_request` 无 host、port 为 None，`_runtime_fixed_async` 头注 8718-8719 明示恒零命中）。
- **不是 `collector_proxy.py` 内核层**：内核 `_gate_dispatch`（`collector_proxy.py:2591-2625`）只做进程内分派、零字节改写；能力面转发是插件业务面行为，归插件 handler（同 `h_upload` 先例）。
- **不是新开监听端口/虚拟门**：profile `doors` 段（`_doors_of` 6140-6153）是独立虚拟门牌面，与 8080 门前缀面互不相干，另开门牌超出本票射程。

### 1.4 范围声明（出域另票）

本设计**只覆盖三组**：`/v1/audio/music` 提交、`/v1/audio/tasks/{id}` 轮询、`/v1/models` + `/v1/models/{model_id}` 模型面。RoundAbout 其余 `/v1/*`（`routes.py:31-81`：`/v1/images/*`、`/v1/videos/*`、`/v1/audio/speech`、`/v1/audio/files/*`、`/v1/images/files/*`、`/v1/videos/files/*` 等）**出域，另票**——不因「同一转发腿可复用」而在本票顺带扩面；新增任何一组须重新过落点/选段/超时面评估。`models.local.yaml` 不在申报 `registry_paths.instances` 闭集内（`plugin_declaration.json:165-182` 只指 `models.yaml`），本设计不依赖其申报面：转发腿只打 `D_URL`，注册表内容由上游进程内加载（`models.local.yaml` 为 RoundAbout 侧 local 合并件）。

---

## 二、转发目标与选段

### 2.1 目标：固定 `D_URL` 单点（现读 `split_gateway.py:145`）

- `D_URL` 由 `_profile_apply`（181-189）按 profile `hosts[].name == "D"` 重绑，默认 `http://127.0.0.1:1101`（145 行）。handler 内**读模块级 `D_URL` 现值**（同 `h_upload` 5327-5328、`h_object_info` 5342 先例），禁硬编码端口字面。
- **不做按 model 查段**：现行代码与申报中不存在「模型名 → 段实例」的映射机制。`plugin_declaration.json:165-182` 的 `registry_paths.instances` 三实例同指同一文件 `custom_nodes/ComfyUI-Roundabout/models.yaml`；`models.local.yaml` 亦在同一插件目录（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/`），三宿主是同一份 RoundAbout 代码的三个进程，模型面在三实例上字节相同。RoundAbout 能力面请求是**整图单实例执行**（`handlers.py:390-404` `music_generations` → `generate_music_tracked` → 同进程 ComfyUI 客户端 `/prompt`），不走本仓分段拆分链（`run_split`/`_submit` 4417），因此不存在「按模型拆段」的现行机制可复用。

### 2.2 audio 档归 D 段的判定依据（查现行代码与实测，不猜）

1. **段别定义**：D = DiT 主生成段 1101（`split_gateway.py:139-144` 段别名面注）；`/comfy/prompt` 的 full 段落点即 `D_URL`（4417 `_submit(D_URL, ...)`）。
2. **同源律先例**：`h_upload` 头注（5310-5312）「D 段宿主同源律：LoadImage 属采样器祖先＝上传落点必与 D 段执行宿主同源＝宿主取 `D_URL` 对表值现腿」——能力面整图执行宿主同理取 D。
3. **实测**：四轮 yue2-cover 均投 1101 成功（`YUE2-COVER-RUN-20270101.md:5,35,41`；`auth: false` 亦在 1101 `/health` 实证）。

### 2.3 多实例（1101/2001/1001）选段规则

- **写死单点 D_URL**：2001（T=TE 段）、3001（V=VAE 段）是分段链的辅助段宿主（`_aux_pick` 2262 按 `services` 判定），不承载整图能力面；1001 在岗无监听（RUN 回执第 33 行「1001 无监听（非标门牌，本次未用）」），不在选段候选内。
- **不回落**：D 不可达时 handler 返回 `502` 具名 `upstream_unreachable`（沿 `h_upload` 5334-5338 惯例），**不回落 T/V**。理由：①任务状态 `task_store` 是上游进程内内存态（`handlers.py:476-488` `video_task` 查 `task_store.get`），任务归属提交实例不可迁移——轮询必须回原实例；②整图落 TE/VAE 专用实例违背段别分工。未来若要引入按 model 选段 + 任务归属登记面，另立票，本设计不预留半成品。

---

## 三、路径与 body 语义

### 3.1 路径：剥 `/comfy` 前缀一次，上游原样

- handler 内由 `request.path` 派生上游路径：`request.path[len(_ALIAS_PREFIX):]`（`_ALIAS_PREFIX = "/comfy"`，6753 行；剥法同 `_strip_alias_prefix` 6756-6762 的单点剥一次语义），`{id}`/`{model_id}` 路径参数随 `request.path` 原样带入，query 串 `request.query_string` 原样拼接（同 `_door_path_face` 6765-6769 的「匹配面/转发面一并派生」形制）。
- 上游只认裸 RoundAbout 路径（`/v1/...`），带 `/comfy` 前缀直打上游必 404。

### 3.2 body：原样字节

- `body = await request.read()` 后以 `data=body` 转发（同 `_door_forward` 6799、`h_upload` 5319-5328）。**零解析、零改写**：歌词中的 `[Verse]`/`[Chorus]` 分段标记逐字到达上游（与 `_gate_dispatch` 零字节改写纪律 2591-2625、`_runtime_fixed_async` 8717-8719 一致）。
- 空 body 的 GET 同样原样（`request.can_read_body` 判定，`_door_forward` 6799 先例）。

### 3.3 头：只转发 `Content-Type`，剥鉴权头

- 转发头白名单：仅 `Content-Type`（`_door_forward` 6800-6803 先例）。
- **剥 `Authorization` 与 `x-api-key`**：上游 RoundAbout `auth:false` 实证（RUN 回执第 35 行 `1101 /health → auth: false`；`gateway/config.py:293-294` `auth_enabled = auth_required and bool(api_keys)`，三宿主 bat 无 `OPENAI_GATEWAY_API_KEYS` 注入）。网关顶闸已在内核层消费 key（§五.1），转发 key 到 loopback 上游无任何校验收益、只增泄漏面。`_forward_headers` 透传进来的头在 handler 内一律不转发（除 Content-Type）。

### 3.4 响应：status/body/content_type verbatim 回传

- `web.Response(body=out, status=r.status, content_type=r.content_type or "application/json")`（`h_upload` 5331-5333 形制；GET 轮询/模型面同款）。**不做流式分片**：`_runtime_fixed_async` 折 fixed 响应（8751-8753 `resp.body`），转发腿读全上游 body 再回传——与 `_door_forward` 6808-6810 一致。
- **异步 pending 语义透传**：上游 `background:"pending"`（或 `async:true`）时 `_start_async_task` 立即返回 200 + `{id, object:"image_generation.task", status:"pending", created_at}`（`handlers.py:119-140`）；同步模式则阻塞至生成完成再回结果（`handlers.py:400-404`）。转发腿**不代轮询、不改 status 枚举**（`_OPENAI_STATUS` 463-472 映射在上游完成）；客户端凭返回的 `id` 轮询 `GET /comfy/v1/audio/tasks/{id}`。
- **超时面**：`_make_session`（5810-5812）`ClientTimeout(total=600)`；`handle_request` 等待上限 1800s（8781-8782）。同步模式长生成（yue2-cover 整曲 10+ 分钟，`models.local.yaml:483` 注「建议 background=pending」）会撞 600s 上游超时 → 转发腿 502 具名。**裁定：能力面消费一律走 pending 异步模式**，同步模式仅限短任务。

### 3.5 已知面登记：响应内产物 url 直指 1101（零改写律下不收口）

- 上游 `_absolutize`（`handlers.py:67-76`）以 `request.url.origin()` 补全产物相对 url——经转发时上游见到的 origin 是 `127.0.0.1:1101`，故 `data[].url` 回包形如 `http://127.0.0.1:1101/view?filename=...&subfolder=...&type=output`，直指 1101、绕过 8080 鉴权面。
- **裁定：转发腿零改写，不重写 url**（与 `_door_forward`/`h_upload` 纪律一致；改写需解析 JSON body、破坏零字节改写律）。产物取回经 1101 直连 `/view`（loopback，auth:false，与四轮实跑通道一致）或经 `/comfy/view` 皆可（§四）。若未来要收口到 8080，须在 RoundAbout 侧设 `PUBLIC_BASE_URL`（`handlers.py:71` `settings.public_base_url` 优先），**非本仓改动**，另立票。

---

## 四、轮询与产物腿

### 4.1 轮询 `GET /comfy/v1/audio/tasks/{id}`

- 与提交同规则：剥前缀 → `D_URL` 同路径转发，body/头/status 语义同 §三。**必须回 D**（task_store 进程内归属，§二.3）。上游未命中返回 404 `task_not_found`（`handlers.py:487-488`），verbatim 透传，不在网关侧合成。
- **取消腿（DELETE）不含**：见 §一.2 裁定收口（内核无 `do_DELETE`，恒 501；取消经 8080 登记未来另票）。

### 4.2 产物取回 `/comfy/view` 与 RoundAbout `/view` 语义等价性

- **等价**：RoundAbout 产物 url 形制为原生 ComfyUI `/view?filename=...&subfolder=...&type=...`（`pipeline.py:97` `"/view?" + urlencode(params)`；`viewer.py:98` 同形；`comfy_client.py:248-254` `fetch_image` 同三参取图）。`h_view`（5297-5307）以 `request.query_string` 原样转发至上游 `/view`，三参语义一一对应，无需任何改写。
- **唯一差异＝落点**：`h_view` 转发至 `T_URL`（2001，5298-5299），而能力面产物由 D 进程生成。现读三宿主启动脚本均无 `--output-directory`/`--user-directory` 覆盖（`start_comfyui.bat:131`、`start_comfyui_tv.bat:105`、`start_comfyui_vae.bat:66`），同 base 目录共享 `output/`，故 T 侧 `/view` 可读 D 产物。**本票零改 `h_view`**（既有面，不动落点）；以验收 V-4 的双取字节比对兜底证实。登记风险 R-2：若未来分实例 output 目录，`/comfy/view` 需另票评估落点。观察项：`h_view`（5297-5307）无 `try/except` 归因区分——上游不可达时异常穿出，由 `handle_request` 502 `runtime_handler_failed` 兜底（8822-8829），与 `h_upload` 的具名 502 形制不一；本票零改，登记观察，不在本票顺带修。

---

## 五、鉴权与边界

### 5.1 鉴权：顶闸已覆盖，handler 内零二次鉴权

- 顶闸先于一切路由分流：`do_POST`（`collector_proxy.py:2939`）、`do_GET`（3376-3379）；`/comfy/*` 不在免 key 闭集 `_AUTH_ALLOW`（1575-1577）。门命中依赖申报 `route_prefixes: ["/comfy", "/facade/status"]`（`plugin_declaration.json:7-10`），`/comfy/v1/*` 天然在 `/comfy` 前缀内，**申报零扩**。
- handler 内**不做任何 key 校验**（KEYGATE 退役先例：`split_gateway.py:8424-8431`「插件侧 key 闸退役……插件进程内 handle_request 零闸语义」）。无 key 请求在顶闸即 401，不达 handler（实测 `POST /comfy/v1/audio/music` 无 key → 401，证据件 §3）。

### 5.2 与 `/comfy/generate` 不冲突、不重复

- `/comfy/generate`（8381，`_registry_h_generate` 896-905）＝注册名 + 语义参数 → 读腿取图 → 渲染整图 → 进分段受理链（拆分判定/准入闸/入栈/计量）。`/comfy/v1/audio/music` ＝RoundAbout 能力面，整图单实例执行（D），**不走拆分链、不走准入闸、不走计量**——这是能力面固有语义，非漏网；两提交路共存先例即 `h_prompt`（8377）与 `_registry_h_generate`（8381）「两条提交路各自 handler 共用受理链」之外的能力面分流。调用方按需选面：要分段/计量走 `/comfy/generate`，要 RoundAbout 能力面契约走 `/comfy/v1/*`。

### 5.3 与门转发腿 `_DOOR_NATIVE` 的关系：不能只扩闭集

- `_door_forward`（6794-6817）只在 `door_routing_middleware`（6856-6886）判定 `request.url.port` 命中 `_DOORS`（`_door_hit` 6772-6780）且裸路径命中 `_DOOR_NATIVE`（6742-6744）时触发。runtime 形制下 `make_mocked_request` 的 URL 无 host、port 为 None（`_runtime_fixed_async` 8718-8719 注释明示），**8080 上门转发腿恒零命中**——扩 `_DOOR_NATIVE` 加 `/v1/audio/music` 在 8080 上不会有任何效果。
- 且 `_DOOR_NATIVE` 是 ComfyUI 原生路径闭集，`/v1/*` 是 RoundAbout 插件路径，语义域不同。故**唯一落点是 handler 层显式转发**（§一）。`_DOOR_NATIVE` 零改。

---

## 六、验收判据（写死、可复跑）

### 6.1 施工票验收（单元 + 静态钉）

- **A-1 路由册闭集**：`_build_app()` 注册面枚举 == 应到集。**现读基线订正**：`tests/selftest_termdom_rename.py` 的 `t0_router_closure`（202-229 行）关闸实为 **20 枚**（T0a 断言）、开闸 **21 枚**（T0d delta `/comfy/metering`）——头注 18-19 行「恰 14 枚」系过期文案，以函数实测为准。本票新增 4 枚后目标：**关闸 24 枚、开闸 25 枚**；T-0 闭集钉滚更（`expect_off` 并入 4 枚新路径集，T0a 计数 20→24、T0d delta 零变）。
- **A-1b method×path 逐方法钉**（同路径不同方法钉法，沿 T0f `("POST", "/comfy/upload/image") in method_paths` 先例，235-243 行）：新增 method×path 钉断言四组在位——`("POST", "/comfy/v1/audio/music")`、`("GET", "/comfy/v1/audio/tasks/{id}")`、`("GET", "/comfy/v1/models")`、`("GET", "/comfy/v1/models/{model_id}")`；**反向钉**：`("DELETE", "/comfy/v1/audio/tasks/{id}")` 零注册（§一.2 裁定），且裸 `/v1/...` 零注册（命名空间纪律，`_build_app` 只挂 `/comfy` 前缀面）。
- **A-2 parity 钉**：`tests/selftest_comfy_split_parity.py` 中 `split_gateway.py` blob sha 钉现算滚更（现算后落值，附随修注）。
- **A-3 新自测册** `tests/selftest_comfy_v1_forward.py`（FakeUpstream 夹具，不起真进程），全绿：
  - 路径剥前缀：`/comfy/v1/audio/music` → 上游 `/v1/audio/music`；`/comfy/v1/audio/tasks/{id}` 参数原样。
  - body 零改写：含 `[Verse]`/`[Chorus]` 的 lyrics 逐字到达 FakeUpstream。
  - 头：上游只收到 `Content-Type`；`Authorization`/`x-api-key` 不转发。
  - status 透传：上游 200/404/500 原样回传；上游不可达 → 502 `upstream_unreachable` 具名三段体。
  - query 原样：`/comfy/v1/models?x=1` → 上游带 `?x=1`。

### 6.2 部署验收（真机，经 8080，带 key；key 只在内存取用、永不落盘）

- **V-1 鉴权面**：无 key `GET /comfy/v1/models` → 401；带 key → 200 且 `data` 含 `yue2-cover`；带 key `GET /comfy/v1/models/yue2-cover` → 200。
- **V-2 异步提交**：带 key `POST /comfy/v1/audio/music`（`background:"pending"`，固定 seed，lyrics 含 `[Verse]`/`[Chorus]`，`reference_audio` 沿 RUN4 现值 `"yue2_reference_song.flac"`（`.scratch/yue2-cover-run4/request.json`，input 目录同名文件在位），`response_format:"url"`）→ 200 + `{id, status:"pending"}`；轮询 `GET /comfy/v1/audio/tasks/{id}` 至 `status:"completed"`（轮询间隔 ≥10s，上限 30 分钟）。
- **V-3 history 逐字**：**prompt_id 取法写死**——`video_task` 完成回包（RoundAbout `handlers.py:490-508`）无 `prompt_id` 字段，prompt_id 只在上游进程内 `task_store`，故**不从任务回包取**；执行全量 `GET http://127.0.0.1:1101/history`，按完成回包产物文件名（`YuE2_cover_*.flac`，在 entry 序列化文本中检索，沿 RUN4 `verify_history.py` 先例）在 entries 中定位 `prompt_id` 键；取该 entry 的 `prompt[2]` 渲染图，核节点 **25（`YuE2GenerateMusic`）** 的 `inputs.lyrics` 与提交体 lyrics **逐字一致**（含 `[Verse]`/`[Chorus]` 分段标记），且 `status.status_str == "success"`。验的是**上游渲染后**的节点 25（非提交原文回显），以证转发 body 零改写穿透上游渲染链。不选 `/roundabout/admin/queue`（`admin.py:172-198` 仅含 running/pending + 任务表快照，完成态任务不在队列、快照保留期不可保证，稳定性差于 history 永久记录）。
- **V-4 产物字节**：**前置断言**——完成回包 `data[].url` 须为 `/view` 形制（`.../view?filename=...&subfolder=...&type=...`）才进入双取比对；若为 `/v1/audio/files/{name}` 形制（上游 `pipeline.py:1099-1109`：`au.ref` 缺位时产物落网关缓存 store，非 `/view` 形制且不在转发面内），**停手报链**，不以 `/v1/audio/files` 冒充通过。前置断言通过后：产物经 `GET /comfy/view?...` 与直连 `GET 1101/view?...`（同 `filename/subfolder/type`）双取，sha256 恒等；`ffprobe` 校验可解码、时长 > 0。
- **V-5 零扰回归**：带 key `GET /comfy/status` → 200、`GET /comfy/queue` → 200（形制不变）；探活级期望码写死——`POST /comfy/generate` 与 `POST /comfy/prompt` 探活级只发缺字段/空体请求，期望 **400 具名 `shape_error`**（不触发真实生成、不期待 200）；`selftest_termdom_rename.py`、`selftest_comfy_split_parity.py` 全绿。

### 6.3 判据红线

任一判据未过＝不收口；V-3 逐字不一致或 V-4 字节不等＝转发腿 body/产物面缺陷，立即停手报链，不以「产物能出」放行。

---

## 七、拆票建议

### 7.1 拆法：2 张票，串行

| 票 | 内容 | 写域（文件路径集） | 依赖 |
|---|---|---|---|
| **票 1（施工）** `TK-FEAT-COMFY-V1-FORWARD-20270101-1` | `h_v1_forward` handler + `_build_app` 4 枚路由注册 + 新自测册 `tests/selftest_comfy_v1_forward.py` + termdom T-0 闭集钉滚更（关闸 24 / 开闸 25 + method×path 钉，§六.1 A-1/A-1b）+ parity blob 钉滚更 + 回流件 | `plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_v1_forward.py`（新建）、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/`（回流件） | 无（前置：本设计件） |
| **票 2（部署验收）** `TK-DEPLOY-COMFY-V1-FORWARD-20270101-1` | 单杀 8080 换件（禁手拉段宿主进程）+ V-1～V-5 真机实跑 + 回流件 | `.collab/evidence/`（或 `.collab/returns/`）、`.scratch/comfy-v1-forward-20270101/`（探针与结果，禁 key 落盘） | 票 1 入链后串行 |

- **不并行**：票 2 的真机判据依赖票 1 的换件；两票写域互不相交，但时序上必须串行。
- **不拆更细**：handler 与路由注册同文件同提交面（parity 钉单点滚更）；测试钉与施工同票（先例：parity 钉随滚单提交）。

### 7.2 风险与回滚点

- **R-1（超时）**：同步模式撞 `_make_session` 600s 上限 → 502。缓解：消费与验收一律 `background:"pending"`；票 2 判据 V-2 写死 pending。
- **R-2（共享目录假设）**：`h_view` 落 T_URL 依赖三宿主共享 `output/`（§四.2）。缓解：V-4 双取字节比对兜底；本票零改 `h_view`。
- **R-3（产物 url 直指 1101）**：§3.5 已登记为零改写律下的已知面；收口需 RoundAbout 侧 `PUBLIC_BASE_URL`，另立票。
- **R-4（D 段停机）**：转发腿 502 具名，不回落（§二.3）；看门狗 `guard_entries`（`plugin_declaration.json:59-119`）负责拉起，转发腿不做健康检查（同 `h_upload` 惯例）。
- **回滚点（写死，与 CONDCACHE-WRITEBACK / TE-SM-UNBLOCK 部署先例对齐）**：换件与回滚纪律＝**单杀 8080 + 看门狗自拉 + 宿主零触**——只杀 8080 进程，段宿主（1101/2001/3001）一律不杀、不手拉；8080 由看门狗自拉恢复，绝不人工拉起。票 1 为单提交（handler + 路由 + 测试钉），`git revert` 该提交后按同一纪律（单杀 8080 → 看门狗自拉）即恢复原状；**零数据面改动**（不触注册表/工作流/权重/申报件），回滚无残留。票 2 只读实跑，无写面。

---

## 八、禁动面声明

本设计不改：`gateway/collector_proxy.py`、`plugins/comfy_split/plugin_declaration.json`、`_DOOR_NATIVE`、`h_view`/`h_upload`/`h_prompt`/`_registry_h_generate`、RoundAbout 侧任何文件（`models.yaml`/`models.local.yaml`/`workflows.local/`）、权重表、启动脚本。施工票 1 写域闭集见 §7.1。

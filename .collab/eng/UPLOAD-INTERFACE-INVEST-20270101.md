# 调查件：网关「推送/上传最新版本权重、工作流注册表、工作流库到本地（002）」接口事实核查

- 调查席：工程席（只读调查，唯一写入本件）
- 日期：2027-01-01
- 口径：A＝NAS 算力池网关（上游）；本仓 8080 反代为 C 网关；002＝本机。
- 问目：当前网关（本仓 `gateway/collector_proxy.py` 与 `plugins/comfy_split/`，及 RoundAbout 侧 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/`）有没有给 A 提供「推送/上传最新版本权重、工作流注册表、工作流库到本地」的接口？
- 方法：现读代码（路由注册面、handler、写盘逻辑）＋历史文书核对。全部结论带文件路径＋行号。

## 〇、结论速览（三类逐项判定）

| 类别 | 判定 | 形态 |
|---|---|---|
| 权重（二进制权重文件） | **无推送接口** | 只有拉取提示：RoundAbout `gateway/weights.py` 按 `weights.yaml` 拼 HF 下载直链/curl 命令供人执行；网关不接收、不下载、不落盘权重文件。 |
| 工作流注册表（models.yaml / 权重注册表声明） | **有推送接口（已实现）** | `POST /comfy/admin/registry-content-sync`（`split_gateway.py:8421-8422` 注册，handler `:7920`）：A 以 JSON 文本推 `weight_registry` / `workflow_registry`，校验哈希后原子写本地 `models.yaml`。另有只推版本触发重读的 `POST /comfy/admin/registry-sync`（`:8415`，零写文件）。 |
| 工作流库（workflows/*.json） | **有推送接口（已实现）** | 同一 `registry-content-sync` 的 `workflow_library` 键：A 推 `{path, sha256, content}` 文本数组，路径白名单校验后原子写本地 `workflows/`。RoundAbout 侧 `POST /roundabout/admin/workflows/deploy` 只是本地模板→实例层复制，非外部推送。 |

关键区分：**content-sync 推的是「声明文本」（YAML/JSON），不是权重二进制**；权重本体始终靠本地按注册表去 HF/modelscope 自拉（人工执行 curl 命令或运维下载）。注册表/工作流库的推送接口已实现且带双层鉴权（内核 key 闸＋`NASGateway/` UA ∧ `sync_caller_ips` 精确 IP 合取）；RoundAbout 原生侧（宿主内 gateway 包）无任何接收外部推送的端点，只有本地文件直读＋本地部署。

## 一、路由面：`gateway/collector_proxy.py`（8080 内核本体）

### 1.1 只有两个入口方法，无 PUT/DELETE/PATCH

- `do_POST`：`gateway/collector_proxy.py:2927`
- `do_GET`：`gateway/collector_proxy.py:3319`
- 全文无 `do_PUT` / `do_DELETE` / `do_PATCH` / `do_HEAD` 定义（grep 零命中）。
- `_read_body`：`:2708`（Content-Length / chunked 读体，仅内存缓冲）。

### 1.2 POST 分流（`do_POST` :2927 起）

1. 顶闸先行：`:2939` `_auth_ok` 不过且路径不在 `_AUTH_ALLOW` → 401（`:2957`）。
2. 主路三路（`:2965` 判定）：`/v1/chat/completions`、`/v1/messages`、`/v1/responses` → LLM 对话主路（gate＋账本行）。
3. 其它 POST：先查 `_gate_query(path)`（`:2973`）命中门实体则 `_gate_account` 委托转发（`:2980`）；未命中落 `_pass_post(body)`（`:2981`）。
4. `_pass_post`（`:2839`）：纯透传——`urlreq.Request(upstream + self.path, data=body, method="POST")`（`:2844-2845`），原样回包。**不落盘、不解析、不接收文件。**

### 1.3 GET 面

- 本地应答：`/capabilities`、`/v1/capabilities`（`:3322`）、monitor 扩展本地路由（`:3341`）、`/gateway/status`（`:3396`）等；其余经 key 闸后透传上游（`:3359-3389` 闸段）。

### 1.4 上传/推送类专项核查（collector_proxy 内）

- 无 `/upload`、`/push` 路由；无 `multipart/form-data` 处理；无 body 写磁盘逻辑（grep `upload|multipart` 仅命中注释与 `_push_gate` 观测推送 `:788`，与文件上传无关）。
- 唯一「拉取」类：`gateway/keys_pull.py`（订阅腿）——本机**主动 GET** 供给侧快照端点（`keys_pull.py:24-28` 机理：GET＋`X-Subscribe-Token` 头＋原子写 `.keys/key-snapshot.json`；`:46` 供给侧端点未建成时安全空转）。方向是本地拉，非 A 推入；且拉的是 key 快照，不是权重/注册表/工作流库。

### 1.5 `/comfy/*` 不在 collector_proxy 自身路由表

`/comfy/*` 由插件进程内挂载：`gateway/plugin_bootstrap.py:184-186` `import plugins.comfy_split.split_gateway` 并 `start_runtime`，`:194-195` 注「plugin runtime loaded in-process」；鉴权归内核 key 闸统一承载（`split_gateway.py:8424-8428` 注释，插件侧 key 闸已退役）。故上传/同步类接口都在 `plugins/comfy_split/split_gateway.py`，见第二节。

## 二、权重通道：只有拉取（pull），无推送（push）

### 2.1 本仓 `plugins/comfy_split/weights.py` 不是下载器

- `plugins/comfy_split/weights.py:1-15` 模块头自述：G-9 第二刀外移的三个纯函数（`weights_shape_ok` :23、`internal_artifact_name` :47、`weights_extract` :59）——权重名提取与形状校验。**无下载、无落盘、无网络调用**（依赖闭集仅 `os`）。

### 2.2 下载机制在 RoundAbout 侧 `gateway/weights.py`：只拼提示，不执行下载

- `download_url`：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/weights.py:121-132`——按 `weights.yaml` 的 `repo`/`path` 拼 `{mirror}/{repo}/resolve/{main|master}/{path}` 直链。
- `download_command`：同文件 `:135-145`——返回一行 `curl -L -o {models_root}/{dir}/{file} {url}` 文本。
- 用途（模块头 `:6-12`）：①「权重未安装」400 报错里附可复制的下载命令；②按需体检 `GET /roundabout/admin/weights`、MCP `check_weights`。明确「不做启动全量预扫、不在每发生成前 preflight」。
- `check()`（`:263-325`）：只扫描工作流引用与磁盘有无，返回缺失清单＋每条 `command`/`url`（`:302-303`）。**全文件无 `urlopen`/`requests`/`subprocess` 执行下载**——下载动作由人/运维手工执行 curl。
- 体检端点：`gateway/routes.py:60` `GET /roundabout/admin/weights` → `admin.weights_status`（`admin.py:254`），只读。

### 2.3 `weights.yaml` 来源与同步方向

- `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/weights.yaml` 头部（:1-13）：「内置工作流引用的权重 → 下载来源（唯一真源）」，维护方式＝「新增/下线工作流时同步本文件」——即随 RoundAbout 仓 git 维护的静态索引，无任何 HTTP 同步接口。
- `gateway/weights.py:30` `INDEX_FILE = BASE_DIR / "weights.yaml"`，`:77-87` `_ensure()` 按 mtime 热跟随本地文件改动。方向：本地文件 → 网关读；无 A→本地推送、无本地→A 上报。

### 2.4 本仓权重族册 `mmd_weights.yaml`

- `plugins/comfy_split/mmd_weights.yaml:1` 权重族册（准入白名单真源）；`plugins/comfy_split/env.py:40-43` 经 `GATEWAY_WEIGHTS` 环境变量或 `HERE/mmd_weights.yaml` 本地直读。`split_gateway.py:501` 同样注「loaded through env.WEIGHTS_PATH」。纯本地文件读，无同步接口。

### 2.5 权重判定

**无推送接口**。权重本体获取＝本地按 `weights.yaml` 索引去 HF（hf-mirror）/ModelScope 自拉（人工执行 `curl` 命令，命令由网关拼好放进 400 报错/体检响应）。A 侧不能把权重文件推给 002；`registry-content-sync` 的 `weight_registry` 键推的只是 models.yaml 声明文本，不是权重文件（见第三节）。

## 三、注册表 / 工作流库同步：`plugins/comfy_split/split_gateway.py` 有已实现的 A→本地推送接口

### 3.1 路由注册面（`split_gateway.py:8377-8423`）

| 方法 | 路径 | handler | 行号 |
|---|---|---|---|
| POST | `/comfy/prompt` | `h_prompt` | :8377 |
| POST | `/comfy/generate` | `_registry_h_generate` | :8381 |
| POST | `/comfy/upload/image` | `h_upload` | :8384 |
| GET | `/comfy/history`、`/comfy/history/{pid}`、`/comfy/queue`、`/comfy/view`、`/comfy/object_info`、`/comfy/system_stats` | 各 h_* | :8385-8390 |
| POST | `/comfy/free`、`/comfy/interrupt` | `h_free`/`h_interrupt` | :8391-8392 |
| GET | `/comfy/status`、`/facade/status` | `h_gateway_status` | :8395-8396 |
| GET | `/comfy/ports`、`/comfy/ws` | `h_ports`/`h_ws` | :8405-8406 |
| POST | `/comfy/admin/split-switch` | `h_admin_switch` | :8411 |
| POST | `/comfy/admin/registry-sync` | `h_admin_registry_sync` | :8415 |
| GET | `/comfy/admin/registry-status` | `h_admin_registry_status` | :8420 |
| POST | `/comfy/admin/registry-content-sync` | `h_admin_registry_content_sync` | :8421-8422 |
| GET | `/comfy/admin` | `h_admin_page` | :8423 |

无 PUT/DELETE 注册；无 multipart/文件接收路由（唯一 multipart 路由 `/comfy/upload/image` 见 3.4）。

### 3.2 `POST /comfy/admin/registry-sync`（版本指令腿，零写文件）

- handler：`split_gateway.py:7446` 起；docstring `:7447-7463` 白纸：「同步指令受理腿（非注册表管理腿）：只带版本＋实例范围，受理后作废读腿守卫缓存＋同步强制重读＋回执重读结果；**零写注册表文件、零转存、零内容校验**」。
- 闭集拒收：`:7481-7486` 带 `_SYNC_CONTENT_KEYS` 内容键 → 400 `content_not_accepted`，「接口无接收内容通道」；`:7487` 体闭集恒为 `{"registry_version", "instances"}`。
- 鉴权：内核 key 闸 401 先于路由（docstring `:7451`）＋handler 内 `NASGateway/` UA ∧ 申报段 `sync_caller_ips` 精确 IPv4 合取（`:7529-7530`，不合 403 `caller_not_pool_gateway`）；版本单调：低于最高版 409 `stale_version`（`:7545`），等于最高版幂等臂（`:7557`）。
- 意义：A 只发「已更新到 vX」指令，本地按已有磁盘文件重读——**文件本身须先由别的方式落位**（git/人工），本接口不搬运内容。

### 3.3 `POST /comfy/admin/registry-content-sync`（内容落位腿，A→本地推送，已实现）

- handler：`split_gateway.py:7920` 起；docstring `:7921-7929`：三类内容（`weight_registry` → models.yaml；`workflow_registry` → 合成进同一 models.yaml；`workflow_library` → workflows/*.json）经哈希校验、最小结构闸预检、本机独有保护后**原子落位**、写后强制重读、失败全量回滚。
- 体形制：`:7966-7967` 允许键 `registry_version`＋`instances`＋至少一个内容键；`weight_registry`/`workflow_registry` 恒为 `{sha256: 64 hex, content: UTF-8 文本}`（`:7989-8001`，单文件 ≤2 MiB）；`workflow_library` 恒为 `{manifest_sha256, files: [{path, sha256, content}]}`（`:8002-8024`，≤512 枚、单文件 ≤2 MiB）；整包 ≤16 MiB（`:7936-7954`，超限 413）。
- 校验链：UA∧IP 403（`:7956`）→ 形制 400 → 名册 400（`:8026-8034`）→ 版本单调 409（`:8036`）→ 载荷 sha256 比对 400 `hash_mismatch`（`:8044-8062`）→ 合成冲突 400 `content_field_conflict`（`:8106-8108`）→ 结构闸预检 400（`:8121-8127`）→ 备份 → 原子写 → 写后重读失败全量回滚（`:8217-8243`）。
- 落盘机制：`_content_sync_atomic_write`（`:7782-7797`，同目录 tmp＋fsync＋`os.replace`）；`_content_sync_safe_target`（`:7800-7831`，路径白名单：禁 `..`/盘符/UNC/反斜杠/`.bak` 段、realpath 须落在 `workflows/` 内、目标非符号链接）；写序 `models.local.yaml`（仅本机独有保护并入时，`:8157-8166`）→ `models.yaml` → `workflows/<path>` 字典序（`:8204-8211`）；写后重读（`:8230`），失败回滚（`:8231-8243`）。
- 鉴权：与 registry-sync 同制两层 AND——内核 key 闸 401 先于路由＋`_content_sync_caller_ok`（`:7626-7639`，`NASGateway/` UA 前缀 `:7269` ∧ `sync_caller_ips` 精确 IPv4，申报段现值 `plugins/comfy_split/plugin_declaration.json:184` `["192.168.31.230"]`），不合 403 `caller_not_pool_gateway`（`:7642-7650`）。
- 落点：`models.yaml` 路径取申报段 `registry_paths.instances[0]`（`:8090`），现值三实例同指 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`（`plugin_declaration.json:165-183`）；`workflows/` 取其同目录（`:8111`）。
- 测试在册：`tests/selftest_registry_hash_content_sync.py`、`tests/selftest_registry_sync.py`（grep 命中）。

### 3.4 `GET /comfy/admin/registry-status`（A 拉取状态，非推送）

- handler：`split_gateway.py:7679` 起；只读零状态变更（docstring `:7680`）：文件字节 sha256、四值 load_state、逐实例申报路径与 hash、守卫代、内容 hash。方向＝A 主动 GET 拉取本地状态，与 content-sync 构成「A 推内容 / A 拉状态」配对。鉴权同上两层（`:7684`）。

### 3.5 `POST /comfy/upload/image`（输入素材上载，非权重/注册表/工作流库）

- handler：`split_gateway.py:5318-5338`：要求 multipart（`:5321-5325` 非 multipart → 400 `missing_multipart_body`），body＋原 `Content-Type`（含 boundary）原样转发至 D 段宿主 `POST /upload/image`（`:5327-5329`），上游回包 verbatim 透传。**落盘由 ComfyUI 宿主（input 目录）完成，网关零写盘**。用途＝参考图/素材上载供 `LoadImage` 消费，非权重、非注册表、非工作流库推送。

### 3.6 读腿（本地文件直读，无 HTTP 同步）

- `plugins/comfy_split/registry_face.py:7-11` 模块头：载体＝文件直读 `models.yaml` ∪ `models.local.yaml`＋`(mtime_ns,size)` 守卫装载器，热改下一读拍生效；「不转存＝守卫缓存非镜像册」「禁动面白纸＝本件对 RoundAbout 上游仓零写」。
- `plugins/comfy_split/registry_status.py` 仅 hash/状态计算。`split_gateway.py:98-102` 同注。常规更新路径＝本地文件改动后读腿热感知；`registry-sync` 只是给 A 一个「请重读」的显式指令口。

### 3.7 RoundAbout 侧（宿主内 gateway 包）：无接收外部推送的端点

- 路由全表 `gateway/routes.py:31-81`：生成类 POST（`/v1/images/*`、`/v1/audio/*`、`/v1/videos/*`）、GET 查询/文件、`/admin/reload`（`:55`，`handlers.py:657-660` 仅 `registry.load_from_settings()` 重读本地文件）、admin 只读面（`GET /roundabout/admin/state|queue|weights|workflows|tool-info`）、`POST /roundabout/admin/workflows/deploy`（`:63` → `admin.py:99-112` → `wfdeploy.deploy`：`wfdeploy.py:113-158`，`shutil.copyfile` 本地模板→`workflows.local/` 后热加载，body 只有 `{workflow, as_name?, force?}` 名字，无内容接收）、看板类。**无 upload/push/PUT 路由，无 multipart 接收，无写 models.yaml/weights.yaml/workflow JSON 的端点。**
- `gateway/registry.py:574-615` `load()`/`load_from_settings()`：`yaml.safe_load(models_file.read_text(...))`（`:584`）本地读盘＋`_merge_local_models`（`:618`）合并 `models.local.yaml`。`registry.py:426` 工作流模板 `json.loads(wf_path.read_text(...))` 本地读。
- 鉴权：`gateway/auth.py:32-45` `verify()`——Bearer/api-key/x-api-key 恒定时间比对；`settings.auth_enabled` 关时全放行。仅生成/管理面通用鉴权，无「仅 A 可推」的专用门。

### 3.8 本地→A 上报接口：无

- 全仓 grep `NASGateway` 仅命中 `split_gateway.py` 的入向 UA 校验（`:7269` 及注释/403 文案）；无任何出向 POST/PUT 客户端向 A 上报注册表/工作流库。`registry-status` 是 A 拉取（GET），非本地推送。

## 四、历史文书：上传路由裁定现状

1. **`/comfy/upload/image`（素材上载）已设计、已实现、已生效**：
   - 工单 `.collab/intake/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1.md`；领办票 `.collab/tickets/TK-UNIGW-UPLOADR-20261216-1-comfy-upload-route.md`（:15-18：原样字节透传至受管宿主 `/upload/image`，裸 `/upload/image` 维持不注册）。
   - 回帖 `.collab/outbox/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-REPLY-v1.md`：R-1（:5-12）补注册完成＋上线终验（空体 400 `missing_multipart_body`、真 PNG multipart 200）；R-2（:14-17）定性为遗漏（非有意不露出），命名空间纪律：裸径不注册。
   - 契约登记：`docs/backend-plugin-contract.md:168` rev-UPLOADROUTE 段。
   - 后续勘正 `.collab/outbox/EXT-REPLY-20261220-UPLOADR3-DEFUSION-v1.md`：multipart 正样例（字段名 `image`、原样透传、1 MiB 体量闸待放宽表态）——仍是素材上载，与权重/注册表/工作流库推送无关。
2. **注册表同步两接口已实现**（与「上传路由」不同线）：
   - `registry-sync`：TK-FEAT-REGISTRY-SYNC-20261225-1（`split_gateway.py:7447` docstring；测试 `tests/selftest_registry_sync.py`）。
   - `registry-content-sync`＋`registry-status`：TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1（`split_gateway.py:7604-7613` 头注；测试 `tests/selftest_registry_hash_content_sync.py`）。
   - 设计/审计件在 `.collab/`（registry-sync 产品/架构/工程件链，任务 #163-169 在册）。
3. **权重推送接口：无设计、无实现、无否决文书**——现行形态一直是 `weights.yaml` 索引＋curl 命令提示（RoundAbout `gateway/weights.py` 头注 `:1-15`），从未立过「A 推权重文件」的接口票；`docs/` grep `upload` 仅命中 `backend-plugin-contract.md:168` 的素材上载登记。

## 五、最终判定（三类）

1. **权重**：**无推送接口**。只有拉取提示：`gateway/weights.py:121-145`（RoundAbout 侧）按 `weights.yaml` 拼 HF 直链与 `curl` 命令，`GET /roundabout/admin/weights`（`routes.py:60`）只读体检；本仓 `plugins/comfy_split/weights.py` 仅形状/提取纯函数（:23/:47/:59）。`registry-content-sync` 的 `weight_registry` 只推 models.yaml 声明文本，不含权重文件。
2. **工作流注册表**：**有推送接口（已实现）**。`POST /comfy/admin/registry-content-sync`（`split_gateway.py:8421-8422` 注册，`:7920` handler，`weight_registry`/`workflow_registry` → 原子写 `models.yaml`，`:7782-7797` 落盘机制，`:8044-8062` 哈希校验，`:8157-8211` 写序）；辅助 `POST /comfy/admin/registry-sync`（`:8415`，`:7446` handler，仅版本指令触发重读，`:7481-7486` 内容键拒收）；状态回拉 `GET /comfy/admin/registry-status`（`:8420`，`:7679` handler）。鉴权：内核 key 闸 401 先于路由＋handler 内 `NASGateway/` UA ∧ `sync_caller_ips`（现值 `192.168.31.230`）精确 IPv4 合取，403 `caller_not_pool_gateway`。
3. **工作流库**：**有推送接口（已实现）**。同一 `registry-content-sync` 的 `workflow_library` 键（`:8002-8024` 形制，`:7800-7831` 路径白名单，`:8210-8211` 写 `workflows/<path>`）；RoundAbout 侧 `POST /roundabout/admin/workflows/deploy`（`routes.py:63`，`wfdeploy.py:113-158`）仅本地模板→实例层复制，非外部推送；RoundAbout 无任何接收外部工作流内容的端点。

补充：`POST /comfy/upload/image`（`split_gateway.py:8384` 注册，`:5318` handler）是已实现且已生效的**输入素材** multipart 上载透传（落盘在 ComfyUI 宿主），与权重/注册表/工作流库三类推送无关，不应混计。

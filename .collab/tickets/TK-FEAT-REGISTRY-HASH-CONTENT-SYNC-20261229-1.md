# TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 · 注册表 hash 状态查询＋A 侧全局统一内容同步

状态：draft（架构席起草，待主理放行）

## 票头（登记区）

- 票 ID：`TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1`
- 票型：开发
- 起草席位／修票权席位：架构席（软件团队 architect）
- 日期：2026-12-29
- 需求权威源（用户原话逐字）：「而且你应该提供一个当前注册表的 hash 状态查询接口，和一个允许 A 侧把全局统一的权重注册表、工作流注册表、工作流库同步过来的接口。」
- 设计真源：`.collab/architect/设计-注册表hash状态与全局统一内容同步-20261229.md`（D-1~D-4 裁定、接口契约、边界约束）
- 勘误引用：`.collab/architect/勘误-裁定registry_face-B侧身份纠正-20261229.md`（2026-12-29）——B 侧身份纠正为「MCP 服务＋权重／工作流注册表与工作流模板统一数据唯一真源」（非网关），裁定 `B-8` 锚点由 `handlers.py` 改引 `mcp_server.py` MCP 面；Q1／Q2 判词不变，本票随裁定 §六必改清单＋身份纠正于 2026-12-29 原位修订（票尚无施工执行）
- 前序件（只读引用，零改）：`设计-注册表同步接口-20261225.md`、`设计-网关唯一权重寻址-20261228.md`、`.collab/evidence/ROUNDABOUT-HJH-DIFF-20261228.md`、`.collab/evidence/REGISTRY-PATH-403-RUNTIME-INVEST-20261229.md`
- 候裁点：**无**——D-1~D-4 全部收敛落值于设计件，无「施工席定夺」悬空句
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝C 网关 8080 内核进程内 handler 门分发 → `split_gateway.handle_request` → `_runtime_fixed_async` → 两枚新 handler `h_admin_registry_status` / `h_admin_registry_content_sync`；零新监听套接字、零后台任务，解析/原子写/重读在请求内同步完成；
  ② 状态持有问＝C 侧无注册数据镜像副本；注册真状态仍为申报段 `registry_paths` 指向的实例侧文件（`models.yaml ∪ models.local.yaml` 与 `workflows/*.json`），进程内仅沿用既有的 `_SYNC_HIGHEST_VERSION`（单调守卫 best-effort，重启复位）与守卫缓存；回滚备份落于 `env.work_dir()/registry-content-backups/`，不污染 RoundAbout 仓；
  ③ 失效归属问＝两接口所有拒放均具名回执（400/401/403/409/413/422/500 与 `load_state`/`detail`）；失效面归属分立：C 侧工程师负责路由/形制/校验/原子落位/回滚/读腿删闭集与 403 归因，A 侧负责版本单调生成、内容真源与哈希声明、调用时序。
- 三域归属：仓机制层（分段插件 handler 面）。
- 产品闸状态：已过用户直授需求闸（需求权威源＝用户原话；无独立产品解析件）。
- 前端三闸输入声明＝不适用（本票零前端面；`admin.html`/`admin.js` 零改）。

## 票体四字段（自包含）

### ① 目标

在 C 网关 8080 分段插件 handler 面新增两枚接口，闭环 A 侧与终端 C 的注册表状态对账与全局统一内容落位：

1. `GET /comfy/admin/registry-status`：返回当前注册表的**文件字节 sha256**、版本、装载态（`ok`/`degraded`/`last_good_kept`/`unavailable`）、条目数、守卫代、last-good 状态、逐实例申报路径与对应 hash、生效语义摘要、拒因计数与逐条拒因；使 A 可机械判定「我方是否与全局统一注册表一致」（字节 hash ∧ 装载态 ok ∧ 零拒因 ∧ 语义摘要合取，`ok` 定义含零结构拒＋零逐条模板 skip＋`effective_from=="file"`）。
2. `POST /comfy/admin/registry-content-sync`：允许 A 侧把**全局统一的权重注册表、工作流注册表、工作流库**三类文本内容推送到 C，经哈希校验、形状预检、本机独有条目保护后**原子落位、写后强制重读、失败全量回滚**，零重启感知注册面。

裁定要点（详见设计件与裁定件 `裁定-C侧registry_face定位与注册表消费架构-20261229.md`、勘误件 `勘误-裁定registry_face-B侧身份纠正-20261229.md`）：**另立新接口**，不扩既有 `POST /comfy/admin/registry-sync`（旧接口闭集与 `_SYNC_CONTENT_KEYS` 400 `content_not_accepted` 机械防线零改）；`instances` 名册沿用申报面 `comfy-A`/`comfy-B`/`comfy-V6`，不引入 `D/T/V`；随票**删除** `registry_face.py:76 _MODE_CLOSED`（删闭集而非扩围含 `music`）并收窄 `_FIELD_TYPES` 为渲染安全最小结构闸，语义校验权交还 B 侧数据真源的加载期 `_build` 全量校验（`gateway/registry.py:391-558`），同步按完整 403 码表透传 `_registry_gate` 的 `fwhy`——否则 A 推送含 `mode: music` 的内容必被读腿拒载、接口无意义；B 侧为 MCP 服务＋统一数据唯一真源（非网关），C 侧直读的是与 B 侧同一份数据文件、非第二份真源。

### ② 规格

#### S-1 两新路由与鉴权边界

| 项 | 接口一（状态查询） | 接口二（内容同步） |
|---|---|---|
| 方法/路径 | `GET /comfy/admin/registry-status` | `POST /comfy/admin/registry-content-sync` |
| handler | `h_admin_registry_status`（只读零状态变更、不落 `_admin_audit_row`） | `h_admin_registry_content_sync`（受理/拒放落 `_admin_audit_row("registry_content_sync", _sync_key_fp(request), old_v, new_v)` 五键形制；幂等臂不落） |
| 注册点 | `split_gateway.py::_build_app()` 紧邻 `:7652` 增两行 | 同左 |
| 鉴权（两层 AND） | 内核 key 闸 401 先于路由 ＋ handler 内 `NASGateway/` UA ∧ `request.get("client_ip")` ∈ `sync_caller_ips` 精确 IPv4 合取（403 `caller_not_pool_gateway`） | 同左；复用 `_sync_caller_ips_face()`（`:7227-7292`）与 `_runtime_fixed_async` 的 `mr["client_ip"]` 注入行（`:7964`）；禁 `face_of` 直调、禁 `X-Forwarded-For` 兜底 |

内核 `collector_proxy.py`、`plugin_declaration.json`、`plugin_declaration.py`、管控页 `admin/*` 一律零改；`/comfy` 已在申报 `route_prefixes`，零扩申报面、零新监听套接字。

#### S-2 `GET /comfy/admin/registry-status` 响应契约

- `hash_algorithm: "sha256-raw-bytes"`；`current_registry_sha256`：单源（全部实例 `(models,local)` 路径集合相同，现即此情形）＝`models.yaml` 原始字节 sha256；多源＝按实例名排序的 `[{"name","models_sha256","local_sha256"}]` 经 UTF-8 `json.dumps(sort_keys=True,separators=(",",":"),ensure_ascii=False)` 序列化后的 sha256，并置 `single_source_file:false`；禁以首见实例代表全体。读字节同时 `os.fstat(fd)` 取 `(st_mtime_ns,st_size)` 供 `guard` 同拍，防 TOCTOU。
- `declared_paths[]`：逐实例 `{name, models, models_sha256, local, local_sha256, vram_gb}`（不存在文件 hash 为 `null`）；`guard[]`：逐实例 `{name, models, models_mtime_ns, models_size, local, local_mtime_ns, local_size, vram_gb}`；`guard_generation`＝`_guard_key(paths)` 规范化 UTF-8 JSON 的 sha256 hex（守卫代，换代即变、跨重启可复算）。
- `registry_version`＝`_SYNC_HIGHEST_VERSION`（未受理为 `null`）；`load_state`/`detail` 扩为四值 `ok|degraded|last_good_kept|unavailable`（旧接口 `h_admin_registry_sync` 回包仍维持三值 `_sync_reload_state(state,why)`（`:7538-7545`）语义兼容，新接口使用四值状态机）；`last_good`＝`"last-good" in (why or "")`；`effective_from`∈`"file"|"last_good"|"none"`；增 `rejection_count`（int）与 `entry_rejections`（`[{"instance","name","reason","layer":"load|template"}]`，由 `registry_face.last_rejections()` 旁供）。`ok` 定义：所有申报实例文件级解析成功 ∧ 结构零拒 ∧ 消费层逐条模板 skip 数 0 ∧ `effective_from == "file"`；`degraded`：存在逐条模板 skip 或某实例文件级拒而其余实例装载成功（`state` 非 None、拒因非空）；`last_good_kept`：磁盘整体拒载回退上一份合法面，永不报 `ok`；`unavailable`：`state is None`（含申报段缺位）。
- `effective_semantic_sha256`＝`registry_load()` 生效 `state["instances"]` 的规范化语义摘要（仅 `{实例名: {entries, shared, vram_gb}}`，**排除 `base` 本机绝对路径**，UTF-8 `sort_keys=True,separators=(",",":")`），`state is None` 时为 `null`。
- `entry_count`、`per_instance_entry_count`、`entry_names`（`_sync_effective_names(state)` 排序去重）、`content_hashes`（现算自磁盘、零进程状态：`weight_registry_sha256`、`workflow_registry_sha256`、`workflow_library_manifest_sha256`）、`computed_at`、`effective_by_s: 0`。
- 申报段缺位：`declared_paths=[]`、`load_state="unavailable"`、`detail="registry_path_unset"`、hash 全 `null`，不报 500、不猜路径。

#### S-3 三类内容身份与落点（写死）

| 内容键 | 落点（由申报面派生，码面零路径字面） | 格式与消费面 |
|---|---|---|
| `weight_registry` | `declared_paths()` 各实例的 `models` 路径（现三实例同指 `.../ComfyUI-Roundabout/models.yaml`） | UTF-8 YAML 文本，顶层 mapping；`registry_face.registry_load()` 唯一真源，读时 `_merge_local` 并入 `models.local.yaml` |
| `workflow_registry` | **不另立文件**：按模型名对 `models.<name>` 工作流声明字段浅覆盖后合成进同一 `models.yaml` | UTF-8 YAML/JSON mapping `{"models":{...}}`；与 `weight_registry` 同字段冲突即 400 `content_field_conflict` |
| `workflow_library` | `dirname(declared_paths()[0]["models"]) + "/workflows/"` 下 `<path>`；**零写 `workflows.local/`（含 `workflow_lib/`）** | UTF-8 JSON 模板（顶层 mapping，对表 `_template_raw:422-425`）；`resolve_workflow_path` local 优先保护、`_TPL_CACHE` 守卫自动换绑 |

**明确排除（零写零搬运）**：`gateway/models/` 权重二进制与 `gateway/models/extra_model_paths.yaml`、`weights.yaml`、`device_weights.yaml`、`models.local.yaml`（仅按 S-6 本机独有保护做前置合并后原子写）、`workflows.local/`、`*.bak*`、RoundAbout 源码与 git 元数据。

#### S-4 请求体闭集、校验序与硬阈值

- 闭集：必填 `{"registry_version": str(非空,<=256), "instances": [str,...](非空)}` ＋ 三内容键 `weight_registry`/`workflow_registry`/`workflow_library` **至少一枚在场**，其余缺位＝不动对应落点（禁隐式清空）。多键 → 400 `bad_content_sync_body`。
- 内容形制：`weight_registry`/`workflow_registry`＝`{"sha256": "<64 hex>", "content": "<UTF-8 文本>"}`；`workflow_library`＝`{"manifest_sha256": "<64 hex>", "files": [{"path","sha256","content"}]}`。`sha256`＝`content` UTF-8 字节 sha256；`manifest_sha256`＝`files` 按 `path` 字典序的 `[{"path","sha256"}]` 规范化 JSON sha256。
- `instances` 必为 `declared_paths()` 名册子集（`comfy-A`/`comfy-B`/`comfy-V6`）；含 `D`/`T`/`V` 或未知名 → 400 `unknown_instance`；申报段缺位 → 400 `registry_path_unset`。
- 体积与路径硬闸：`Content-Length` 与 `await request.read()` 双检，总 body ≤ **16 MiB**（413 `payload_too_large`）、单文件 `content` ≤ 2 MiB、`files` ≤ 512 枚；`path` 相对路径且匹配 `^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\.json$`，禁 `..`/盘符/UNC/反斜杠/`.bak`，`os.path.realpath` 必落在 `workflows_root` 内且目标非符号链接/junction（400 `unsafe_target_path`）。
- **校验序写死**：内核 key 闸 401 → UA∧IP 403 → 体形制/体积 400/413 → `instances` 名册 400 → 版本单调 409 → 载荷 sha256 比对 400 `hash_mismatch` → 合成与冲突检测 400 `content_field_conflict` → C 侧最小结构闸全量预检（删 `_MODE_CLOSED` 后 `_entry_shape_bad` 收窄形制，禁新接口成为第二词表生产者）＋模板 JSON 顶层 dict 校验 400 `registry_shape_rejected` → 备份 → 原子写 → 写后强制重读。
- **版本单调双键**：低于 `_SYNC_HIGHEST_VERSION` → 409 `stale_version`；等于最高版且内容 sha256 全同 → 200 幂等 `applied:false`；等于最高版而内容不同 → 409 `content_mismatch_for_version`。

#### S-5 原子落位、回滚与 last-good 交互

- 备份：`env.work_dir()/registry-content-backups/<ts>-<version-safe>/` 备份将被覆盖的 `models.yaml`、`models.local.yaml` 与每个 `workflows/<path>` 原字节＋`index.json`（sha256 清单）；不污染 RoundAbout 仓工作树。
- 写序：`models.local.yaml`（仅当有保护并入）→ `models.yaml` → `workflows/<path>` 按字典序；单文件以同目录 `<target>.<pid>.<ts>.tmp` 写 `"wb"`（逐字 UTF-8 字节、零格式化重排）→ `flush()+os.fsync()` → `os.replace()`；独立 `_CONTENT_SYNC_LOCK` 串行化本写面。
- 任一步异常或写后 `_registry_face.registry_load()` 得 `state is None`/`why` 非空 → 按备份逆序同形原子写**全量回滚**，临时文件 `try/finally` 清理；分别回 500 `content_apply_failed` / 422 `registry_reload_rejected`（`detail` 载具名拒因、`rolled_back:true`），`_SYNC_HIGHEST_VERSION` 不更新。
- **禁调 `registry_face.invalidate()`**（清 `_CACHE` 会摧毁 last-good 保旧入口，理由同 `split_gateway.py:7413-7418`）；正常路径因落盘前已同闸预检不触发 last-good，落位后拒载一律回滚报错，**绝不把 `last_good_kept` 当成功**。
- 成功：先 `_admin_audit_row` 落行 → 更新 `_SYNC_HIGHEST_VERSION` → 回包 `{ok, registry_version, applied:true, reload:"ok", detail, instances, names, current_registry_sha256, guard_generation, local_preserved, local_kept, files_written, backup_dir, effective_by_s:0}`；幂等臂 `applied:false`、`files_written:[]`。

#### S-6 本机独有条目保护

- 写 `models.yaml` 前计算差集＝写前磁盘 `models.yaml` 的 `models` 键集 − 合成后全局 `models` 键集；逐条把本机独有条目（现网候选 `utility-seedvr2-upscale-video`）以原节点形态并入 `models.local.yaml.models`（同名保留 local 现值不覆、新名追加），复用 `_merge_local`（`registry_face.py:162-181`）；回包 `local_preserved` / `local_kept`。
- `workflows.local/`（含 `workflow_lib/` 六枚 B 真源图与本机改版模板）零覆盖、零删除，由 `resolve_workflow_path` local 优先律持续保护。

#### S-7 读腿删闭集与 403 归因随修（必要条件）

- **删 `_MODE_CLOSED` 而非扩围**（终态单源，裁定 §3.3）：`registry_face.py:76` 删除 `_MODE_CLOSED` 常量与 `_entry_shape_bad` `:142-144` 的 `mode` 闭集分支，C 侧不再因 `mode` 值拒绝任何条目；mode 语义权威唯一在 B 侧数据真源加载期 `_build` 的 `gateway/registry.py:511-513`（非 MCP/REST 服务面）。现网 `models.yaml:801/901/990` 三枚 `mode: music` 条目随之无词表过闸；`_merge_local`、last-good 臂零改。过渡止血口径「扩围含 `music`」仅作现网应急登记，**不得作为单源终态**。
- **`_FIELD_TYPES` 收窄为渲染安全最小结构闸**（名称与语义同步改写，不再称「闭集形状闸」）：只保留会直接导致 C 渲染器崩溃／误注入的结构约束——顶层 mapping、条目 mapping、`workflow` 非空字符串、`bindings`/`defaults`/`params` 若在场须为 dict、`aliases` 若在场须为非空字符串列表、`capabilities` 若在场须为字符串列表、`references` 若在场须为 dict（保 `R8b` 非 dict 拒钉）；不再以类型闸冒充 B 侧 `_build` 的 `ParamSpec.validate` 类型／choices／min-max 语义校验（`registry.py:136-169,172-214`）。
- **新增旁供面**：`declared_paths_ex()` 返回 `(paths, code, detail)`（申报侧四因细归因：`declaration_read_failed`／`registry_paths_section_missing`／`registry_paths_instances_invalid`／`registry_path_unset_no_valid_instance`）；`declared_paths()` 返回结构不变、仍为 `(paths, why)` 二元并折叠 `why="registry_path_unset"`，保全部既有钉零改。`last_rejections()` 读取面：消费层逐条 skip 与装载层拒因共用同一归因清单，不改 `registry_load()` 三元返回签名、不改 `_registry_weight_face()` 二元签名；`_registry_gate` 由「仅 `face is None` 拒」改为「`load_state != "ok"` 一律 403 拒发」（逐条 skip 只保好条目可见性与坏条目具名定位，不放行降级面）。
- **完整 403 码表**（裁定 §5.2）：申报侧四因 → 主码 `registry_path_unset`（族码兼容）＋ `declared_paths_ex()` 的 `code`／摘要作 `detail`（`h_admin_registry_sync` 的 S5b 仍须 `detail == "registry_path_unset"`）；全部实例 `models.yaml` 缺位且无 last-good → `registry_file_absent`；YAML 解析失败／顶层非 mapping／local 非 mapping／`_merge_local` 坏形 → `registry_parse_failed`；条目结构坏形／整份拒／last-good 保旧 → `registry_load_rejected`；消费层逐条模板 skip／权重面空 → `registry_degraded`；面有效但提交图权重不在册 → `not_in_registry`（原码零改）；带参考槽无供给面 → `references_unsupplied`（原码零改）。`unlock_ref`：申报侧四因 `registry_path_declare`，其余装载／降级面 `registry_register`。
- **透传最小改动点**：`split_gateway.py:788-791` 按上表由 `fwhy`＋`last_rejections()`＋`load_state` 生成 403 体（`registry_path_unset` 分支保留现字面保 R5a）；`:5183-5185` `intake refused` 打印补带 `detail` 摘要；`:908-916` `_registry_h_generate` 的 `hit is None` 分支复用同一码表映射函数，保证 `/comfy/generate` 与 `/comfy/prompt` 两路归因一致（禁两路分叉）；S1–S8 零改。

### ③ 验收标准（施工席自验＋QA 独立复跑逐格取证）

| # | 验收格 | 机械判据 |
|---|---|---|
| A-1 | 路由与零新监听 | `handle_request` 下 `GET /comfy/admin/registry-status` 与 `POST /comfy/admin/registry-content-sync` 可达；GET 前者 200、POST 前者 405；零 `TCPSite` 增量；`selftest_termdom_rename.py` 路由闭集滚为 20 枚且全绿 |
| A-2 | 鉴权四面 | 无 key/错 key → 401；有 key 而 UA 不合或 IP 不合或 `client_ip` 缺位 → 403 `caller_not_pool_gateway`；UA∧IP 全合但无 key → 401；两接口同判 |
| A-3 | hash 口径与多实例 | 单源时 `current_registry_sha256 == sha256sum(models.yaml)`（现 `725ab5b3…`）、`single_source_file:true`、`declared_paths[]` 三实例 hash 全同；构造多实例分叉夹具时 `single_source_file:false` 且顶层 hash 等于规范化多源摘要，非首见实例值；`guard_generation` 随文件 `(mtime_ns,size)` 变化而变化；`effective_semantic_sha256` 不含本机 `base` 路径 |
| A-4 | 一致性判定 | 构造「磁盘含 `music` 且 sha 等于 A 全局、但读腿拒载」夹具：`load_state != "ok"`、`effective_semantic_sha256 == null`，A 侧公式判不一致；删闭集＋落位后 `load_state:"ok"` ∧ `rejection_count == 0` ∧ `entry_rejections == []` ∧ `effective_from == "file"` 且字节 hash／语义摘要全成立才判一致 |
| A-5 | 三类内容落位与生效 | 单笔推 `weight_registry`＋`workflow_registry`＋`workflow_library`：三内容 sha256 校验通过；`models.yaml` 合成文本过最小结构闸 `_entry_shape_bad`；`workflows/*.json` 落位；写后 `registry_status` 紧随更新且 `names` 含新名、新名可提交、被摘名 403 `not_in_registry`；进程 pid 零变、零重启 |
| A-6 | `music` 过闸与 403 归因 | `ace-step-1.5-turbo`/`ace-step-1.5-turbo-ref`/`yue2-3b` 三枚 `mode: music` 条目在合并后 43 条目全量过闸（无 mode 词表）；人为写入坏形条目时 `_registry_gate` 回 403 `registry_load_rejected`＋`detail` 具名拒因，不再误报 `registry_path_unset`；逐条模板 skip 时 `load_state == "degraded"` 且 `_registry_gate` 回 403 `registry_degraded`＋`entry_rejections` 具名；申报缺位仍回 403 `registry_path_unset`（既有钉绿） |
| A-7 | 本机独有保护 | 夹具 `models.yaml` 含独有条目 `utility-seedvr2-upscale-video`、A 全局表不含它：落位后该条目出现在 `models.local.yaml` 且 `local_preserved` 列出、合并后 `names` 仍含它；`workflows.local/` 与 `workflow_lib/` 六图字节 sha256 落位前后逐字恒等 |
| A-8 | 安全与体积 | `../x.json`、`C:/x.json`、`\\NAS\x.json`、`a/bak.json`、`x.json` 符号链接、单文件 >2 MiB、总 body >16 MiB、`files` >512 枚全部具名 400/413 且**零落盘、零备份**；sha256 不符 → 400 `hash_mismatch` 零落盘 |
| A-9 | 幂等、版本与回滚 | 同版同内容重复 N 次 → 200 `applied:false`、审计行仅 1 行、零重写；旧版 → 409 `stale_version`；同版异内容 → 409 `content_mismatch_for_version`；模拟第 2 文件写失败与写后形状拒载两臂 → 所有已写文件按备份逐字节恢复、临时文件零残留、`_SYNC_HIGHEST_VERSION` 不更新、回 500/422 `rolled_back:true` |
| A-10 | 审计与旧面零回归 | 新接口受理/403/409/413/422/500 各落 `comfy-admin-audit.jsonl` 一行五键（幂等与 400/401 不落）；`selftest_registry_sync.py` S1–S8、`selftest_registry_consume.py`、`selftest_switchctrl.py`、`selftest_plugin_registry.py` G-C2、`selftest_comfy_split_parity.py` 滚更后全绿；整图路与计量零回归 |

#### 灰度判据（票内声明，机械比对，无现场裁量）

- 灰度步 1（单台终端试推）：A 先调 `GET /comfy/admin/registry-status` 存基线 → 推三类内容 → 再调 status 对账；判据＝`ok:true`、`reload:"ok"`、`load_state:"ok"`、`rejection_count == 0`、`current_registry_sha256 == A 全局表 sha256`、`local_preserved` 与预期一致、`music` 三枚在 `names` 内，且网格内无 403 `registry_load_rejected`／`registry_degraded`。
- 灰度步 2（全域）：全部终端 C 由上步判据逐台通过，任一台失败即按备份回滚并经 A 重发；判据＝5 分钟内全域 `load_state!="ok"` 终端数为 0。
- 回滚判据：任一终端出现「落位后 `load_state!="ok"` 或本机独有条目丢失或 `workflows.local/` 被改」→ 按 `registry-content-backups/` 恢复并停止全域推进（本接口 422/500 臂已自动回滚，人工回滚仅在自动回滚失效时启用）。

### ④ 边界

#### 写域（施工票声明闭集）

- `gateway/plugins/comfy_split/split_gateway.py`：两枚新 handler、两行路由注册、`_registry_gate` 的 `fwhy` 透传随修（`:788-791` 按完整 403 码表）、`:5183-5185` 打印补 detail、`:908-916` `_registry_h_generate` 复用同一码表映射、必要私有辅助函数（hash/guard 序列化、原子写与回滚、路径白名单、形状预检）；**旧 `h_admin_registry_sync` 与 `_SYNC_CONTENT_KEYS` 零改动**。
- `gateway/plugins/comfy_split/registry_face.py`：删 `_MODE_CLOSED` 与 `_entry_shape_bad` 的 `mode` 闭集分支、收窄 `_FIELD_TYPES` 为渲染安全最小结构闸、增 `declared_paths_ex()`／`last_rejections()`／`degraded` 状态出口；**仍零新增 .py 件**（保 parity P0 目录闭集 18 枚不动）。
- `tests/selftest_registry_hash_content_sync.py`（新建行为钉册）及 §测试钉影响面所列既有测试册的随修。
- `.collab/returns/engineer/` 回流件与 `.collab/evidence/` 取证件（施工/验收阶段落位）。
- 运行期授权落位面（仅经新接口执行，非施工席手改）：`models.yaml`、`workflows/*.json`、必要时 `models.local.yaml` 的本机独有保护合并，以及 `env.work_dir()/registry-content-backups/` 备份。

#### 测试钉影响面

| 钉册 | 影响与处置 |
|---|---|
| `tests/selftest_termdom_rename.py:187-212` | 路由闭集 18→20，增两常量并滚更 T0a 文案 |
| `tests/selftest_comfy_split_parity.py:858,884` | `split_gateway.py`/`registry_face.py` 源 sha256 钉载荷后现算滚更（CRLF→LF 归一态＋raw 双态并收先例）；P0 目录闭集仍 18 枚、P2 import 闭集不变；P4/P5 文本钉核零冲突 |
| `tests/selftest_registry_sync.py` S1–S8 | **零改全绿**（旧接口闭集与 `content_not_accepted` 不动，含 S5a `last_good_kept`、S5b `detail == "registry_path_unset"`） |
| `tests/selftest_registry_consume.py:262-263,565-567` | `registry_path_unset` 钉零改；`:241-251` R1d 与 `:674-689` R8b last-good 钉、`:508-512` R4c `not_in_registry` 钉零改；新增 `music` 三条目无词表过闸正例与 `degraded` 格 |
| `tests/selftest_plugin_registry.py` G-C2、`tests/selftest_switchctrl.py` | 申报文件零改 → 应直接绿，复跑确认 |
| 新建 `tests/selftest_registry_hash_content_sync.py` | 覆盖 A-1~A-10 全部验收格 |

#### 部署硬门

- **需要重启 8080 一次**：两新路由在 `_build_app()` 启动时一次构建，`registry_face` 删闭集改动仅在 8080 进程内生效，**无热加载**；须空闲窗单杀 8080 并按 `start-proxy.bat` 重启。
- **不杀**看门狗、1101/2001/3001 三宿主（B 侧数据真源加载期 `_build` 的 `gateway/registry.py:511-513` 已含 `music`，三宿主零改码零重启；该锚点为数据真源校验，非 MCP/REST 服务面）。
- 重启后 `_SYNC_HIGHEST_VERSION` 复位、守卫缓存清空、读盘自愈；放行之先必须以 `GET /comfy/admin/registry-status` 验 `load_state:"ok"` ∧ `rejection_count == 0` 与 `current_registry_sha256`，再允许 A 侧推内容。
- 施工席禁止自行开窗重启；重启与前验/后验须按主理人窗口核准执行。

#### 禁动面

`gateway/collector_proxy.py`、`gateway/keyauth.py`、`gateway/gate_registry.py`、`gateway/plugin_bootstrap.py`、`gateway/plugin_registry.py`、`gateway/hook_registry.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`plugin_declaration.py`、`gateway/plugins/comfy_split/admin/*`、`gateway/models/` 实体与 `gateway/models/extra_model_paths.yaml`、`docs/`、`.archive/`、`audits/`、RoundAbout 仓源码与 git 元数据、任何权重二进制、三宿主进程与配置。

#### 非阻塞观察项（不阻塞本票施工）

- OBS-1：`comfy-A/B/V6`（申报面）与 `D/T/V`（运行态宿主）命名债另票；两接口不接受段别名，不扩大分叉。
- OBS-2：`_SYNC_HIGHEST_VERSION` 进程内单调守卫跨 8080 重启复位（旧接口已登记），持久化另票。
- OBS-3：`sync_caller_ips` 与 `key_snapshot_source_ips` 双账须同拍维护（旧接口已登记）。
- OBS-4：权重二进制实体与 NAS 只读寻址继续由 `设计-网关唯一权重寻址-20261228.md` 承载，本接口零搬运；A 侧权重就绪性核验另票。
- OBS-5：`workflow_registry` 与 A 侧 `registry.json` 逐字段等价性建议联调抽样核对留证。
- OBS-6：`env.work_dir()/registry-content-backups/` 只增不清，轮转清理策略另票。

## 租约段签注位（由 B2 实例化，架构席本票不代签）

- 本票写域按上「写域」小节机械约束；租约段由执行期 `lease-issuer.py` 以 `architect:` 前缀签注后实例化，非本起草件内容。

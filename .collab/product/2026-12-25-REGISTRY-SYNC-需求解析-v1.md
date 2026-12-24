# 需求解析件 · REGISTRY-SYNC（B 注册表同步接口）v1

- 落件席：产品席（registry-sync-product，只读需求落纸席）
- 日期：2026-12-25
- 性质：需求解析 + 验收标准（只落需求，不含设计、不含代码、不 commit）
- 依据：全部事实以下列现读为准，未转述任何旧回执；引文只指现读文件行号

## 一、需求原话（权威源，逐字照录）

> 「ComfyUI 分段插件需要通过 C 网关主体向外暴露一个更新 B 注册表的接口，以便处在算力池架构环境的时候，可以让全域的算力池网关在更新了注册表之后对各台终端的 C 下达同步指令」

解析要点（不改方向）：
1. 需求主体是**分段插件**（本仓 `gateway/plugins/comfy_split/`，原 C2 腿，现折入 C 网关 8080 进程内 handler 形制）。
2. 暴露方式是**通过 C 网关主体**向外暴露——即不另起监听口，走 C 网关（8080 内核 `collector_proxy` 经门表分发的）现有对外面。
3. 接口语义是**更新 B 注册表**：由全域的算力池网关（A 侧）触发，作用于各台终端的 C。
4. 触发时序：算力池网关**在更新了注册表之后**再下达同步指令——即写先于同步通知，同步指令是「已更新，请同步」的通知/触发，不是写操作本身的替代。

## 二、事实复核表（独立现读）

| # | 事实 | 现读证据 |
|---|---|---|
| F1 | 架构四节点定谳：A＝NAS 算力池网关，B＝NAS RoundAbout MCP 插件，C1＝本仓终端 LLM 反代网关，C2＝终端 ComfyUI 分段网关；无第五节点 | `.collab/decisions/DECISIONS.md:191-193`（DEC-HOST-20261211-TERMS-FACADE） |
| F2 | C1/C2 合并为唯一 C 网关 8080：用户裁定「以后就不存在独立的 ComfyUI 分段网关了，只有一个唯一的 C 网关 8080」 | `.collab/inbox/EXT-2026-12-15-A-CGW-INTEGRATION-CONTRACT-v1.md:4`（INTK-0557） |
| F3 | 分段插件现以 handler 形制折入 8080 内核进程内：`start_runtime`，AppRunner 无 site、零新监听套接字，路由经内核门表分发 | `gateway/plugins/comfy_split/split_gateway.py:7125-7140`；`gateway/plugin_bootstrap.py:104-106`（内核 import 插件装载面，插件零反向 import 内核） |
| F4 | `/comfy/*` 面现注册于 split_gateway：`POST /comfy/prompt`、`/comfy/generate`、`/comfy/upload/image`、`/comfy/free`、`/comfy/interrupt`、`POST /comfy/admin/split-switch`、`GET /comfy/admin` 等；插件进程内 `handle_request` 零闸，鉴权归内核 key 闸统一承载 | `split_gateway.py:7078-7113`、`split_gateway.py:7115-7121`（auth_key_middleware 整挂退役注） |
| F5 | 实例侧注册表＝RoundAbout `models.yaml ∪ models.local.yaml`（字段族 workflow/mode/capabilities/aliases/bindings/defaults/params/vram_adaptive/route/timeout/output_node 等），是生成域语义登记唯一真源；现网口径**不转存、不转义、只读不写、不接管注册表管理** | `docs/product-requirements.md:81-88, 103-104`（条目 28-31）；`.collab/decisions/HR-20261217-REGISTRY-CONSUME.md:4-7` |
| F6 | C 侧注册表消费腿＝`registry_face.py`：文件直读（路径源＝`plugin_declaration.json` 申报段 `registry_paths`，码面零路径字面，缺位具名拒 `registry_path_unset`），(mtime_ns,size) 守卫装载器，热改 ≤5s 零重启感知；合并语义对表 RoundAbout 仓 `gateway/registry.py` | `registry_face.py:2-34, 85-130`；`docs/product-requirements.md:31`、AC-2 |
| F7 | B 侧注册表写入先例＝向 RoundAbout 仓（HJH-AILab/RoundAbout）投递注册工单（issue #14，flux2-klein/flux3-klein 纯文生图模板），写面在 B 侧仓内 `models.yaml`/`gateway/registry.py` | `.collab/decisions/EXT-2026-12-23-FLUX-KLEIN-T2I-REGISTRATION-v1.md:35-38, 87` |
| F8 | 内核侧另有三枚注册面：`gateway/plugin_registry.py`（插件申报注册表，`load_declarations`）、`gateway/gate_registry.py`（门表，`_DOORS`）、`gateway/hook_registry.py`（挂点注册表）；三者均为 C 侧内核自持装载面，非 A/B 侧维护 | `gateway/plugin_registry.py:2`；`gateway/gate_registry.py:27`；`gateway/hook_registry.py:34-36` |
| F9 | 算力池网关（NAS）访问面判定 `face_of`：User-Agent 以 `NASGateway/` 开头 **且** 连接 IP ∈ `key_snapshot_source_ips`（精确 IPv4 列表）合取才标 indirect；该判定**仅归因、不授予/不撤销任何权限**，鉴权真源仍是 key 闸（fp 指纹册） | `gateway/keyauth.py:104-127`（docstring 明写 ATTRIBUTION ONLY） |
| F10 | 本仓其余「registry」命中：`data-defs/benchmark-registry.json`（基准数据）、`tests/selftest_registry.py`（历史 GPU 册）、Windows 注册表（env_probe）——与本需求无关 | grep 命中面复核（`gateway/collector_proxy.py:1162` 等） |

## 三、「B 注册表」身份判定

### 结论：候选①（实例侧 RoundAbout 注册表）证据最强，但不主观拍定——列为「倾向①、待架构席/主理人裁」

| 候选 | 身份 | 支持证据 | 反证/张力 |
|---|---|---|---|
| **① 实例侧 RoundAbout 注册表**（`models.yaml ∪ models.local.yaml`，host `gateway/registry.py` loader 面） | B 侧（RoundAbout）维护的模型语义登记真源 | F5（唯一真源定谳）、F6（C 侧 `registry_face` 直读其语义）、F7（B 侧注册写入先例＝改 `models.yaml`）、用户原话「更新 B 注册表」与 A 侧「更新了注册表之后」时序吻合：A 侧更新 B 侧注册表是既有协作形态 | 现网定谳「不接管注册表管理、我方只读不写」（F5）与「文件直读 (mtime,size) 守卫热改 ≤5s 已在岗」（F6）——若只是热读文件，新增同步接口的增量价值（为何需要显式下达指令而非继续轮询热读）须在设计时回答；且各终端实例的注册表基路径是**终端本地**申报面（`registry_paths.instances[].models`），A 更新的 B 侧注册表如何落到各终端本地文件，原文未明示 |
| ② 内核插件申报注册表 `plugin_registry` / `gate_registry` / `hook_registry` | C 侧内核自持装载面 | 名义上都叫「注册表」；`gate_registry` 自述「门开态＝注册表内健康标志」 | A 侧无权/无既有通道更新 C 内核申报面；用户原话限定「B 注册表」，与 C 内核面身份不符；F8 |
| ③ `benchmark-registry.json` / 历史 GPU registry | 数据定义/历史册 | grep 命中 | 与「ComfyUI 分段插件」「B」均无关联，排除 |

**待裁项（不许本席拍定）**：候选①的「更新」落点——是 A 更新 B 侧（NAS）注册表后，同步指令只是通知各终端 C「请重新拉取/重读」（拉模式通知），还是同步指令载荷携带注册表内容由 C 落地（推模式写）？现网「不转存」硬闸（`docs/product-requirements.md:101`、AC-3）与「只读不写」（registry_face 模块头 :30）若继续有效，推模式写本地注册表文件即与现网定谳冲突，须架构席裁是否破例/如何破例。本席倾向：**同步指令＝通知/失效信号，C 侧只做重读（失效守卫缓存、重跑 `registry_load` 并回执），不由 C 代写注册表文件**——理由是 F5/F6 现网定谳与不转存硬闸；但此倾向不构成设计决定，列开放项 O-1。

## 四、调用方与同步语义（需求层解析）

- **写方**：全域的算力池网关（A 侧，NAS）。A 先更新 B 注册表（候选①口径下＝RoundAbout 侧 `models.yaml` 等），更新完成后再向各台终端的 C 下达同步指令。C 不是写方。
- **读方/接收方**：各台终端的 C（8080 网关主体，分段插件 handler 面）。接收后动作＝使本地注册面感知更新：需求层只要求「同步」可观测（新注册名可提交、被摘名拒放、查询面回显更新，与 AC-2 语义一致）；具体是失效守卫缓存重读、还是按指令版本重拉，归架构席（见 O-1/O-2）。
- **推 vs 拉**：原话「下达同步指令」＝**推**（A 主动逐台下达）。需求层不要求 C 侧轮询 A；但 C 侧既有 (mtime,size) 热读仍可保留为兜底（设计取舍，O-3）。
- **载荷应含什么**（需求层最小集，字段形制归架构席）：至少应含**注册表版本标识**（版本号或内容哈希，来源与计算方待裁 O-2）与**目标范围**（全部实例 / 具名实例列表）；**不应默认携带注册表全量内容**——与「不转存」硬闸冲突的可能性须先裁（O-1）。增量 vs 全量：若最终裁为携带内容，则全量/增量二选一须明示，默认倾向「版本号 + 失效通知、内容仍由 C 侧既有读腿取」（理由同上）。
- **C 收到后的动作**（需求层）：刷新本地注册面（失效守卫缓存、重读）→ 以回执确认（建议回执含：收到的版本标识、重读结果 ok/具名拒因、本地生效版本）；若 C 侧重读失败（如 `registry_path_unset`、形状闸拒），应具名回执而非静默成功（沿 registry_face 具名拒因词汇）。
- **幂等与重复下达**：同一版本标识重复下达应为无害成功（幂等），不重复落审计/不重复重读副作用；版本回退（旧版本标识晚到）应拒或忽略并具名回执（待架构席定 O-4）。
- **鉴权**：A 侧调用须过 C 网关鉴权。现网已有 NASGateway UA ∧ IP 合取的**归因面**（F9），但该判定明写不授予权限；需求层要求：同步接口的鉴权**不得只靠 UA∧IP 归因**，须叠加 key 闸（fp 指纹册，`x-api-key` 形制）或架构席裁定的等价凭证；无 key/错 key 拒放且拒因可观测（沿 AC-11 写面同闸口径）。是否对该接口额外加 UA∧IP 合取硬门，列 O-5。
- **暴露面归属**：倾向挂在分段插件 handler 面（`/comfy/*` 域内，如 `/comfy/admin/registry-sync` 形制——路径名仅示例，归架构席），理由：注册面消费腿 `registry_face` 居插件内（F6）、`/comfy/admin/*` 写面先例已在（F4）、插件 handler 经内核门表分发零新监听（F3）。反面理由：若裁定同步指令需触及内核申报面，则归内核；本席倾向不构成决定，列 O-6。

## 五、开放项清单（架构席/主理人裁，数量：6）

- **O-1 注册表内容是否随指令下发**：通知失效（C 只重读）还是携带内容（C 落地）？若携带，是否破例「不转存/只读不写」现网定谳。
- **O-2 版本标识来源**：版本号/哈希由谁计算（A 侧更新时生成？B 侧 registry loader 派生？C 侧重读后自算？），形制与单调性保证。
- **O-3 既有热读与新接口的关系**：(mtime,size) 热读是否保留为兜底；两者冲突时以谁为准。
- **O-4 幂等与回退处置**：重复下达、乱序/旧版本晚到、部分终端未达时的处置与重试责任方（A 侧重发 / C 侧主动拉取兜底）。
- **O-5 鉴权形制**：key 闸复用是否足够；是否叠加 NASGateway UA ∧ IP 合取硬门；凭证由谁持有/下发。
- **O-6 暴露面归属与路径**：插件 handler 面 `/comfy/*` 还是内核面；接口路径、方法、请求/响应形制、审计行形制。

## 六、验收标准（供架构席拆票转票面验收格）

- **V-1 接口存在性**：C 网关 8080 对外可达同步接口（路径/方法按架构席落点）；无新监听套接字（handler/门表分发形制，零新口）。
- **V-2 鉴权拒绝面**：无 key、错 key 请求被拒（拒因可观测）；仅有 NASGateway UA∧IP 而无有效凭证时亦被拒（若 O-5 裁定叠加硬门，则 UA/IP 任一不合亦拒）。
- **V-3 同步生效可观测**：A 下达同步指令后，C 侧注册面在可承诺时延内反映更新——新注册名可提交、被摘名具名拒放（`not_in_registry`）、查询面回显更新；零重启、零换码。
- **V-4 回执确认**：C 每次受理回执含版本标识与重读结果；重读失败以具名拒因回执（不静默成功）。
- **V-5 幂等**：同一版本标识重复下达 N 次，终态与单次下达一致，无重复副作用（审计行/重读行为按架构席裁定核验）。
- **V-6 零冲突**：既有 `/comfy/*` 面（prompt/generate/ports/status/admin 等）行为零回归；整图路、拆分、计量、key 闸零回归（沿 AC-5 口径）。
- **V-7 不转存复核**（若 O-1 裁定通知失效）：C 侧不新增注册数据副本面（workflow 图、bindings、params 声明等不落入我方 yaml/json 册）；若 O-1 裁定携带内容，则本格改写为架构席裁定的载荷落地与清理判据。
- **V-8 审计可追溯**：每次同步指令受理/拒放落审计行（时刻、调用方身份、版本标识、结果），形制沿既有写面审计行口径。

## 七、本席边界自述

本件只落需求解析与验收标准；「B 注册表」身份证据不足以拍定，已列候选与待裁项；暴露面归属、载荷形制、鉴权形制、版本标识均列开放项，未替架构席做设计决定。未写代码、未 commit、未派发他人。

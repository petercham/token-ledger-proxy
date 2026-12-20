# C 服务对外接口文档（8080 网关）

本文是 A 侧对接 C 服务的接口真源，覆盖生成域与 LLM 域的全部对外面。全部数值与形制以运行中的服务现态为准（本版＝码面现读刷新整版），样例中的凭据与键标签一律脱敏。

## 本版变更摘要（v5→v6·装载窗 2026-12-20 生效）

- W1＝**WS 事件面换代（§3.2 整节重写）**：对上游＝与「同图不分段直投 ComfyUI 原生 WS」逐帧等价（唯一变换＝prompt_id 重映射）。帧族回全（`executing`/`executed`/`execution_cached`/`execution_interrupted` 在场＋未知新帧型默认前转）；`progress` **语义换义**＝原生逐段形制（`node`/`value`/`max`，多节点各起算可回退），旧「带重投影钳位零节点键」口径废止；会话边界帧（start/success/error）对上游恰各一枚。适配提示：此前按「全局 [0,1] 单调」消费 progress 的需改按 node 面自解。
- W2＝**`outputs` 坐标面整包透传（§2.3 注）**：宿主实产什么坐标就报什么坐标（.flac 等此前被筛格式回面）＝超集增量＝键面三层结构不变、旧值全在；`abspath` 类合成键退场（从未入契约口径）。
- W3＝**`/comfy/view` 真状态码（§2.4 注）**：上游 404/403 verbatim 透传（此前伪装 200 空体＝已认领缺陷修腿生效）。按「200 空体＝未命中」写的重试分支装载后自然收敛。
- W4＝**`GET /gateway/status` 换代 `unified-status/v1`（§4.8 重写）＋闸变更**：顶层 `domain`/`ports[]` 退场不留双形 → `domains[]` 逐在岗域嵌段；该路**退出免 key 闭集**，改探针 IP 白名单闸（GET-only·白名单外 401 fail-closed）；逐实例 `gpu` 对象（卡型＋显存容量/现值）随域回包。
- W5＝§1.1 免 key 豁免闭集随滚（`/gateway/status` 移出）。

## 历史变更摘要（v4→v5）

逐枚列变更行，视角＝A 侧迁移成本：

- G1＝新增 `POST /comfy/generate`（§2.12）＝语义提交路（注册名直提·零图必填）。A 侧零迁移成本：旧路 `/comfy/prompt` 字节零动，两条提交路并存共用同一受理链与同一追踪/取产物链路（§3.1）。
- G2＝生成域路由闭集 12 路 → **15 路**（history 双形制计一枚沿册）：新增 `/comfy/generate`＋控制面两枚（`POST /comfy/admin/split-switch`、`GET /comfy/admin`）。A 侧无需消费控制面面（同闸、只读人用页＋开关写面）。
- G3＝具名拒码面扩五枚（只落 generate 路新面，旧面零变）：400 `bad_generate_body`／403 `registry_path_unset`／403 `not_in_registry`／403 `references_unsupplied`／500 `generate_render_failed`（§2.12 闭集表＋§6 随滚）。
- G4＝查询面加键：`GET /comfy/ports` 与 `GET /comfy/status` 各并一顶层 `registry` 键（超集律＝只加键；读腿缺位＝整键缺位＝A 侧解析器不得依赖其存在）。
- G5＝`/comfy/ports` 面值勘正：v4 所述「`dit_ports: []`＋`routable: false` 退化形制」**退场**——现面＝runtime 兜底臂现读 D 段实例出行（§2.10 现读重写）。「数量/占用两问只认 `/comfy/status`（§2.9）」律不变，A 侧解析器无需改动即不破。
- G6＝§2.9 外露态现值滚登记面：C 侧白名单 `comfy-A`（D 段）在岗＝现面 `ports[]` 键出现含一行；缺省态契约（§2.9/§7）零变。
- G7＝新增 §2.14 执行语义注记（三段拆不可拆语义／缓存开关四节现值／拒存降级／覆盖缺口随宣）＝可观察说明，零新增任务契约承诺、零改任何回执形制。
- G8＝过渡别名 `GET /facade/status` 维持在岗（退役另笔沿册）。

## 0. 服务面总览

- 单一对外入口＝**`http://<C机IP>:8080`**（监听 `0.0.0.0:8080`；本机当前 LAN IPv4 地址由 C 侧另行提供，非永久承诺）。除 8080 外无任何可连对外口。
- 同一 8080 口承载两个业务域，按命名空间划界：
  - **生成域＝`/comfy/*`**（ComfyUI 分段网关全部对外路）；
  - **`/v1/*`＝LLM 域专属命名空间**——生成域对 `/v1` 下任何路径零承诺。
- 内核版本＝**`rev17z`**（`GET /capabilities` 回包 `gateway.version` 字段自述）。
- LLM 上游引擎（basalt）与生成域上游实例均由内核/插件进程内代理，A 侧不直连。
- 生成域上游三实例段账按段别对外可见（**D＝主生成段／T／V**，可见于 `GET /comfy/status` 的 `segments[]`）；实例虚拟端口身份缺省不外露，仅 C 侧显式启用外露时出现在 `ports[]`（见 §2.9）。
- 请求分流次序（对外可观察语义）：**鉴权顶闸（default-deny）→ 门前缀问讯**。
  - 不带 key 或 key 不在内核册：任何非豁免路一律 401，**先于** 404/405；
  - 路径命中 `/comfy` 前缀（`path == "/comfy"` 或 `path` 以 `"/comfy/"` 开头）：转生成域处理；进门后按去前缀裸路径匹配；
  - 未命中前缀：落 LLM 面或上游透传。
- 免 key 豁免闭集（代码内置常量，配置文件不可扩展）：`/capabilities`、`/v1/capabilities`、`/ext.json`、`/monitor`、`/monitor.js`、`/monitor.css`、`/monitor-sprite.svg`、`/ext.js`、`/health`。**不含任何生成域路、不含 `/ledger-metering`、v6 起不含 `/gateway/status`**（该路改探针 IP 白名单闸，见 §4.8）。

## 1. 鉴权

### 1.1 两层闸

生成域路串联两层 key 闸，**两层都过才通**；LLM 路只过第一层。

| 层 | 覆盖面 | 拒答形制 |
|---|---|---|
| 内核 key 闸 | 8080 全部非豁免路 | §1.3 逐字 body |
| 生成域 key 闸（门闸） | 仅 `/comfy/*` 路 | §1.4 具名三段体 |

- 两册 key 台账均由 C 侧签发登记；A 侧只持 key 值，不见台账内容。台账文件为热加载：C 侧补录即生效，无需重启。
- 实用判读：不带 key／key 不在内核册 → 内核 401；key 在内核册但不在生成域册 → 打生成域路时门闸 401。

### 1.2 取头制式

- 凭据头＝`x-api-key: <API_KEY>` 或 `Authorization: Bearer <API_KEY>`。
- `Authorization` 取序先于 `x-api-key`；`bearer ` 前缀大小写不敏感剥除。
- **必须喂裸 key**。用 HTTP Basic 包裹喂生成域门 → 指纹落错值 → 门闸 401 `invalid_key`。内核一层回包携带的 `WWW-Authenticate: Basic` 提示头不构成生成域路的凭据形制。
- key 值经 C 侧登记的指纹（`sha256` 前 8 位十六进制）反查，明文 key 不落盘；A 侧无需感知指纹面。

### 1.3 内核 401（default-deny 顶闸）

不带 key 打任何非豁免路，响应体逐字：

    {"error": {"type": "authentication_error", "message": "missing or wrong API key"}}

响应头恒带 `WWW-Authenticate: Basic realm="gateway"`（`Content-Length: 82`）。该形制为字节级承诺（下游解析器零改动约束）。

### 1.4 生成域门闸 401（具名三段体）

门闸拒绝回包为三段体，`code` 四值闭集：

    {"error": {"message": "<具名因由>", "type": "auth_error", "code": "keys_unset|key_unset|invalid_key|key_auth_error"}}

| code | 触发 | 当前 message 文本 |
|---|---|---|
| `keys_unset` | 门闸台账不可用 | `"gateway key ledger not available"` |
| `key_unset` | 未提供任何 key 头 | `"no gateway key provided"` |
| `invalid_key` | key 指纹不在门闸册（含 Basic 包裹喂门） | `"gateway key not registered"` |
| `key_auth_error` | 门闸内部异常 | `"gateway key gate error"` |

注意：门闸 401 具名面须先通过内核闸才能触达。A 侧解析以 `code` 四值闭集为准；`message` 文本不作跨版硬断言。

## 2. 生成域路由全表（`/comfy/*`）

对外可达闭集＝下表 15 路（history 双形制）。全部两闸必过。另：过渡别名一枚（下行注）＋env 闸计量读腿一枚（缺省缺位，见 §5 末注）。

| 路 | 方法 | 用途 |
|---|---|---|
| `/comfy/prompt` | POST | 提交工作流（整图直递） |
| `/comfy/generate` | POST | 语义提交（注册名直提·零图必填）§2.12 |
| `/comfy/upload/image` | POST | 输入素材上载 |
| `/comfy/history` | GET | 完成态列表 |
| `/comfy/history/{pid}` | GET | 单任务取回 |
| `/comfy/queue` | GET | 在途队列 |
| `/comfy/view` | GET | 产物字节读取 |
| `/comfy/object_info` | GET | 节点库全量 |
| `/comfy/system_stats` | GET | 单实例系统状态 |
| `/comfy/free` | POST | 整机卸载 |
| `/comfy/interrupt` | POST | 中断 |
| `/comfy/ws` | GET(升级) | 事件帧 |
| `/comfy/status` | GET | 活数据主查询面 |
| `/comfy/ports` | GET | 能力自述 |
| `/comfy/admin/split-switch` | POST | 控制面·拆分开关写面（带审计行） |
| `/comfy/admin` | GET | 控制面·人用管控页（HTML） |

控制面两枚在同一两层 key 闸内（与提交面同闸）；A 侧常规消费面不涉及，只需知其在册（命名空间纪律＝全部落 `/comfy` 前缀内）。

过渡兼容注一行：`GET /facade/status`＝`GET /comfy/status` 的等价别名（将退役，勿用于新代码）。

不带 `/comfy` 前缀的生成域路径（如裸名 `/history`、`/queue`、`/prompt`、`/upload/image`）不属于生成域命名空间：进门问讯不命中，落上游透传，由 LLM 上游作答 404 `{"error": {"message": "not found"}}`（带 key 时）。

### 2.1 POST /comfy/prompt（提交·整图直递）

- 请求体：

      {"prompt": { …workflow graph（节点字典）… }, "client_id": "<可选字符串>"}

  非字符串 `client_id` 按未提供处理。
- 成功回包（200）：

      {"prompt_id": "9085fe2790004f9a8bd9b8db573dc1a6", "node_id": "9085fe2790004f9a8bd9b8db573dc1a6"}

  `prompt_id` 由网关自生成（uuid4 hex，32 位小写十六进制），两键同值；后续 `/comfy/history`、`/comfy/ws`、`/comfy/queue` 全以该 id 为键。
- 无选路面：提交即入任务级 FIFO，目的地由网关内部车道体系自派；A 侧零选路参数。
- 错误语义：

  400 shape 族（三段体）——缺图：

      {"error": {"message": "missing prompt graph", "type": "shape_error", "code": "missing_prompt_graph"}}

  伪图（任一节点缺 `class_type`）：

      {"error": {"message": "graph node(s) without class_type", "type": "shape_error", "code": "missing_class_type"}, "nodes": ["<节点键>", …], "prompt_ext": "<32hex>"}

  `nodes`＝缺 `class_type` 的节点键名枚举（不回显载荷）；`prompt_ext`＝本次提交的反查标识。

  403 权重族（**扁平形制，非三段体**）：

      {"error": "weights_manifest_missing", "unlock_ref": "weights_register"}
      {"error": "weights_not_registered", "weights": ["<缺失权重名>", …], "unlock_ref": "weights_register"}

  401：两形制见 §1。

- 快照形制随行（沿在册口径不复写）：图内 link 引用值须为字符串节点键形制——**整数 link 值（如 `[10270, 0]` 混形）直投必 400**（ComfyUI 校验器 KeyError 拒），归一义务在 A 侧快照侧（口径真源＝EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1 rev-3 随登记段）。

### 2.2 GET /comfy/history（完成态列表）

回包＝`{pid: entry}` 字典，只含已完成（done）或失败（error）的作业。entry 行制见 §2.3。

### 2.3 GET /comfy/history/{pid}（单任务取回）

- **回包＝entry 本体，不是 `{pid: entry}` 包裹层**。
- 执行窗内返回 `{}`（200）：该面只列 done/error 作业；完成唯一权威源＝状态翻转。**轮询须持续到非空**（或旁证 `/comfy/queue`）。
- 未知 pid／已易失 pid 同样返回 `{}`（200），与执行窗内读数不可分辨（易失性见 §3.3）。
- entry 形制与样例：

      {"prompt": ["9085fe2790004f9a8bd9b8db573dc1a6", "gateway", { …graph 回显… }, {}, ""],
       "outputs": {"3": {"audio": [{"filename": "indextts25_00007.flac", "subfolder": "", "type": "output"}]}},
       "status": {"status_str": "success", "completed": true}}

  - `prompt[0]`＝pid；`prompt[1]`＝网关内部提交标签（当前值 `"gateway"`；A 侧勿按该标签字面值做跨版硬断言）；
  - `outputs`＝产物索引（按 `outputs[*]` 键取数，标准姿势见 §2.4）。**v6 起＝宿主实产坐标整包透传**（零类型筛选＝.flac 等此前被筛格式回面＝超集增量：键面三层不变、旧值全在；合成键如 `abspath` 退场＝从未入契约口径）；
  - `status.status_str`：done→`"success"`、error→`"error"`；`status.completed`＝布尔。

### 2.4 GET /comfy/view（产物读取）

- `GET /comfy/view?filename=&subfolder=&type=`：query 原样透传至上游输出读取接口，回 body 原字节＋对应 content_type。
- 正确姿势＝两步组合（ComfyUI 原生标准姿势）：
  1. `GET /comfy/history/<pid>` 读 `outputs[*][*].filename / subfolder / type`；
  2. 拼 `/comfy/view` query 取字节。
- **`/comfy/view/<pid>` 不存在**（未注册路）＝404 具名（§6 第一式）。
- **v6 起状态码语义修正**：不存在的 filename → 上游 404 **verbatim 透传**（此前＝网关转写丢失上游 status 致伪装 200 空体＝已认领缺陷修腿生效）。装载窗直证＝缺文件探针带 key 现读 `404`；真坐标 `audio/ComfyUI_00022.mp3` 现读 `200`＋7,615,501B＋`audio/mpeg`。**A 侧失败信号＝HTTP 状态码非 200**（旧「200 空 body＝失败」判据自本装载起不再需要，按码判即可）。
- 产物文件在 C 机实例 output 目录跨服务重启持久。

### 2.5 GET /comfy/queue

回包＝两键闭集：

    {"queue_running": [[pid, graph], …], "queue_pending": [[pid, graph], …]}

### 2.6 GET /comfy/object_info

代理主实例原样回包＝ComfyUI 节点库全量（约 3.9 MB JSON）。大体积，不宜高频。

### 2.7 GET /comfy/system_stats

代理主实例原样回包（节选形制）：

    {"system": {"os": "win32", "comfyui_version": "0.44.2", "required_frontend_version": "1.57.6", …},
     "devices": [ …单卡行… ]}

该回包＝单实例视角（主实例），非三实例全景。上游不可达时网关回 502（body＝error 字符串）。

### 2.8 POST /comfy/free · POST /comfy/interrupt

- 整机语义＝向全部上游实例扇出（单实例失败不影响回包）。
- 回包恒 `{}`（200）。
- `/comfy/free`＝整机卸载语义（清空热态记录）；`/comfy/interrupt`＝body 透传上游。

### 2.9 GET /comfy/status（活数据主查询面）

**A 侧「主生成段实例数量与占用」的正面答案在此面。**

回包为**角色聚合行制**：逐段别一行作答，缺省态零实例虚拟端口身份外露。

- 回包 schema（字段级）：

| 键 | 类型 | 语义 |
|---|---|---|
| `segments` | 数组，每段别一行 | 生成域段活数据行（角色聚合行制，零虚拟端口身份） |
| `segments[].role` | str | 段别（当前账：`D`＝主生成段／`T`／`V`；数据源缺失时该段行不出现，不造第三态） |
| `segments[].instances` | int | 该段受管实例数 |
| `segments[].instances_up` | int | 该段 TCP 现测可达实例数（每请求现测，非缓存） |
| `segments[].all_open` | bool | 该段服务门全开态（段内全部实例门开放＝AND；段无实例时该键不出现） |
| `segments[].in_flight` | int | 该段在途作业数（提交点归因合计，非总量复制；无在途＝0） |
| `instances_total` | int | 受管实例总数（顶层聚合标量） |
| `instances_up` | int | TCP 现测可达实例总数（顶层聚合标量） |
| `in_flight_total` | int | 在途作业总数（顶层聚合标量） |
| `ports` | 数组，仅外露实例一行 | **可选键**：仅当 C 侧按实例名显式启用身份外露时出现；缺位＝整键不出现（**缺位 ≠ 无实例**） |
| `ports[].name` | str | 外露实例账名（C 侧登记实例名，跨版稳定） |
| `ports[].vport` | int | 外露实例虚拟端口 |
| `ports[].role` | str | 外露实例段别（D/T/V 面值，与 `segments[].role` 同源） |
| `ports[].open` | bool | 服务门开放态 |
| `ports[].upstream_up` | bool | 该实例 TCP 可达性（每请求现测） |
| `ports[].in_flight` | int | 该实例在途作业数（提交点归因） |
| `registry` | 数组，逐受管实例逐注册名一行 | **可选键**（rev-REGCONSUME 加键）：注册语义行 `{name, instance, mode, capabilities, aliases}`——与 `GET /comfy/ports` 同一行源（单一读腿零第二套回显）；读腿缺位＝整键缺位（缺位不猜）；词汇原样零翻译 |
| `role`（顶层） | str | 网关自报角色（与 `segments[].role` 两键不同源，勿混）；数据源缺失时该键不出现 |
| `last_good` | str | 最近一次可用档位标识；数据源不可用时该键不出现 |

- 样例（缺省态＝零实例身份外露，脱敏自真实读数；`registry` 行节选）：

      {"segments": [
         {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
         {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
         {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}
       ],
       "instances_total": 3, "instances_up": 3, "in_flight_total": 0,
       "registry": [{"name": "<注册名>", "instance": "comfy-A", "mode": "<image|video|…>",
                     "capabilities": [ … ], "aliases": [ … ]}, …],
       "role": "local-split",
       "last_good": "gen-image"}

- **现值注（外露态）**：C 侧当前已按 A 申领启用实例身份外露白名单 `comfy-A`（D 段）＝现面回包含 `ports[]` 键、恰含该实例一行（六键形制见上表）。缺省态契约继续有效：A 侧解析器**仍不得依赖 `ports[]` 键存在性作硬前提**；白名单增减由 C 侧操作并具名知会。
- **主生成段（DiT）实例数量＝`segments` 中 `role == "D"` 行的 `instances` 之和**（当前恒等＝1）；勿以段行总数当 DiT 实例数。
- **主生成段占用＝`segments` 中 `role == "D"` 行的 `in_flight` 之和**。
- **语义注（段计数行存在性）**：`segments[]` 逐段别计数行（D/T/V）的存在性**不得作解析前提**——某段行可因该段数据源缺失而不出现（不造第三态）；A 侧对缺位段行按「该段数据不可用」处置＝不猜零不猜无实例。`ports[]` 同款缺位律见上行。
- **候选可登性＝`role == "D"` 行的 `instances`／`instances_up`／`all_open` 三键联合判读**（数量在场、TCP 现测可达、服务门全开）。
- **实例虚拟端口身份缺省不外露**：缺省态回包全文零出现任何虚拟端口字面。A 侧若确需逐实例身份（如实例名＋虚拟端口＋段别三元组用于候选登记），可向 C 侧提出实例身份外露需求，由 C 侧按实例名白名单定向启用（启用后 `ports[]` 键出现、只含白名单命中行；实例名→段别/端口的映射由 C 侧维护并向 A 侧具名提供）。鉴权两层闸在该外露态下不变。
- 旧形制（逐实例 `ports[]` 全量行＋顶层逐虚拟端口 `in_flight` map）已退场，不留双形过渡。
- **回包不含 `queued` 键**：本面无排队语义，该键不出现。
- 本面每请求实时计算，非缓存复用。

### 2.10 GET /comfy/ports（能力自述）

- 回包形制（现读）：

      {"ok": true,
       "gateway": {"port": 8188, "bind": "127.0.0.1", "submit": "/prompt", "poll": "/history",
                    "events": "/ws", "version": "rev17g"},
       "dit_ports": [ …现读 D 段行… ],
       "routable": <bool>,
       "server_time": <epoch int>,
       "registry": [ …同 §2.9 registry 行… ]}

- **`port: 8188` 是网关自述的虚拟身份声明，不是可连地址**——现势形态下 8188 无任何监听；A 侧一律经 8080 打本面各路。该字段只作版本自述语义锚点。
- `version: "rev17g"`＝生成域网关组件自报版本号，与内核 `rev17z` 两值并存非矛盾。
- 回包内 `submit/poll/events` 三值＝进门后的内部裸路径名；**对外可达名一律带 `/comfy` 前缀**（`/comfy/prompt`、`/comfy/history`、`/comfy/ws`）。
- **`dit_ports` 面值勘正（本版）**：v4 所述「`dit_ports: []`＋`routable: false` 退化形制」已退场——现面＝兜底臂以现读受管 D 段实例出行：逐行 `{vport, engine, up, max_concurrency}`＋`available`/`current_tasks` 两键**成对缺位律**（上游队列现读失败＝两键同时缺位，不造 null 第三态）；`routable`＝有行且逐行 up。实例不活＝该行零出现（停机零外现痕）。**「无行」不等于「无实例」**（TCP 现测瞬时态）。
- 生成域实例数量/占用真值**只认 `GET /comfy/status`（§2.9）**——本面 `dit_ports` 只作 D 段可路由性参考读数。
- `registry` 键＝可选加键（§2.9 同键同读腿；读腿缺位＝整键缺位）。
- 生成域能力自述只认 `/comfy/ports`；`/v1/*` 命名空间下无任何生成域承诺。

### 2.11 POST /comfy/upload/image（输入素材上载）

- 请求＝`multipart/form-data`，字段名 **`image`**（ComfyUI 原生形制）；文件落生成域受管宿主 input 目录。
- 应答＝ComfyUI 原生 JSON verbatim：`{"name": "<引擎文件名>", "subfolder": "", "type": "input"}`——`name` 字段回填后续 `/comfy/prompt` 载荷的 `LoadImage.image` 输入。
- 校验臂：请求缺 `multipart/` 内容类型 → 400 具名三段体 `{"error": {"message": "missing multipart body", "type": "shape_error", "code": "missing_multipart_body"}}`；受管宿主不可达 → 502 具名 `{"error": {"message": "upstream unreachable", "type": "upstream_error", "code": "upstream_unreachable"}}`。
- 上载落点与提交执行宿主同源（同一受管宿主），上传后即刻可被同门面提交的图消费。

### 2.12 POST /comfy/generate（语义提交·注册名直提）〔本版新增〕

- 定位＝语义提交渲染路：注册名＋语义参数 → 网关直读实例侧注册表（RoundAbout `models.yaml`∪`models.local.yaml` 读腿）取条目→渲染整图 → 进与 `/comfy/prompt` **同一套**受理链（形状闸／准入闸／入栈／计量共用，两条提交路各 handler＝`/comfy/prompt` 字节零动）。A 侧零图必填、零选路参数。
- 请求体闭集：

      {"model": "<注册名或别名（非空字符串）>",
       "params": { …语义参数对象（缺省 {}）… },
       "client_id": "<可选字符串>",
       "seed": <可选整数>}

  - `model`＝注册名或别名（别名解析＝词汇原样零翻译）；命中册∪别名现读；
  - `params` 键按条目 bindings 路径落图；未绑定键＝无操作（上游宿主语义对等＝零报错零回显）；
  - **现读注（如实登记）**：闭集申报面含顶层 `seed`，但码面现腿当前只消费 `model`/`params`/`client_id` 三键——**seed 实际落点位＝`params` 内**（按条目 bindings 绑定），顶层 `seed` 位现在零消费；A 侧现行姿势＝seed 入 `params`；
  - 集合外顶层键零消费。
- A 侧消费点（沿在册口径，本版不复写正文）：`model`＝B 册名**原名直提**（A 点名名 ≡ B 册名逐字一致，口径真源＝EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1 rev-3）；热改语义＝注册表增/摘名 **≤5s 生效零重启**（mtime 守卫巡检；增名回显随动＋新名可提交／摘名旧名＋别名双拒＋回显回落，两臂已在活体证成在册）。
- 成功回包（200）＝与 `/comfy/prompt` **同形制**（零新键）：

      {"prompt_id": "<32hex>", "node_id": "<32hex>"}

  后续追踪、取产物全链路沿 §3.1 不变。
- **legs 回执形制（C 侧台账面，不入对外回包）**：任务收口台账行 `{ts, leg:"close", prompt_id, outcome, lat_s, legs}`，`legs`＝提交点执行腿登记换算 `[[seg, port], …]`（段别面值 `T/D/V/A/B/full`）＝三段案型与两腿案型（§2.14）在台账面的组成读数；对外回包零 legs 键＝A 侧解析器零新增义务。
- 拒码闭集（本路面具名；三段体除权重族外）：

| HTTP | type | code | 触发口径 |
|---|---|---|---|
| 400 | `shape_error` | `bad_generate_body` | body 非 JSON 对象／`model` 缺位或空／`params` 非对象 |
| 403 | `admission_error` | `registry_path_unset` | 注册表申报段缺位＝禁猜路径 |
| 403 | `admission_error` | `not_in_registry` | 名/别名不在册（册现读；热改 ≤5s） |
| 403 | `admission_error` | `references_unsupplied` | 条目带参考图族槽（`references` 下 images/videos/audios 任一非空）＝**参考图族入册中，当前该配方拒收**（语义路缺参考图供给面）＝提交前拒放、不落计量 |
| 500 | `gateway_error` | `generate_render_failed` | 渲染败（注册条目内容质量归注册表维护方＝「取到就能用、取不到就拒放」）／渲染结果含参考占位字面（`__REF*` 守卫臂同落本码） |
| 403 | —（**扁平形制**） | `weights_manifest_missing` / `weights_not_registered` | 权重准入闸＝与 `/comfy/prompt` 同腿同形制（注册名在册 ≠ 权重放行） |
| 401 | — | 两形制见 §1 | 两层闸任一层拒 |

  注意：403/400 拒放均**不落计量提交行**（受理前拒）；`message` 文本不作跨版硬断言，解析以 `code` 闭集为准。
- **开关两态一行**：`split_switch` 现值＝`false`（在册模＝classify 判定＋闸源归一注册表）；`true`＝直通模（`kind:"passthrough"`、准入闸旁路）——**两态下本路提交/回包形制零差**，A 侧无需感知。

### 2.13 控制面（备注枚·不入 A 侧消费面）

`POST /comfy/admin/split-switch`＝上条开关的受闸写面（key 闸同提交面，写面带审计行）；`GET /comfy/admin`＝人用管控页（HTML）。两枚均在 `/comfy` 命名空间内、两闸内；A 侧无消费义务，只作路由闭集完整性登记。

### 2.14 执行语义注记（拆分／缓存／覆盖缺口·A 侧可观察面）〔本版新增〕

本节＝生成执行内部优化的对外可观察说明：**零新增任务契约承诺、零改任何回执形制**；任务面（提交/追踪/产物）语义与 §2/§3 完全一致。

- **cond=None 族两腿现状路（不可拆的不拆）**：三段拆分（T/D/V）以 conditioning 可存盘为前提。带不可存盘选项的 conditioning 配方（在册族＝ACE1.5：`TextEncodeAceStepAudio1.5` 在 `generate_audio_codes` 真值位产出 `audio_codes`＝核心 SaveConditioning 存盘臂必拒）＝网关**前置判定该配方 cond 面不落**＝走两腿现状路（TE 段随主生成段执行＝**不可拆的不拆**）；判定＝纯图类面值＋闸门 widget 扫描，先于执行（现面＝不再白烧一次 T 段；该前置缺口旧案型 OBS-TSPLIT-1 已在册收口）。A 侧可观察面＝任务结果与时延面零扰动；legs 组成差异只落 C 侧台账面（§2.12 legs 注）。
- **缓存两载体开关四节现值**（申报面现值·热读生效 ≤5s 零重启）：

| 节 | 现值 | 语义 |
|---|---|---|
| `cond_cache.value` | **true（开闸态）** | 载体一＝TE 段（conditioning）跨请求保温 |
| `cond_cache_cap.value` | 0 | 容量配置项；**0＝自动派生态**（见下行口径） |
| `reflatent_cache.value` | **true（开闸态）** | 载体二＝参考素材 VAE-encode latent 跨请求保温 |
| `reflatent_cache_cap.value` | 0 | 同上 |

  cap 自动派生口径＝有效上界＝`max(0, min(缓存根盘可用 − 安全垫 4 GiB, 静态护城河 8 GiB))`（逐载体独立；两缓存根、两索引、专属锁各自分立）。条目数界 64／TTL 72h／LRU 回收＝C 侧内部参数，只作容量口径宣，不构成对外承诺面。
- **拒存降级＝与任务 success 并存**：容量/水位不足时该条目不落缓存，恰一行日志归因 `[gateway] condcache refuse-store @fp=…`／`[gateway] reflatent refuse-store @fp=…`，该任务照常执行至 success＝**任务面零扰动**；拒存不锁后续请求（下发现场复判）。回切＝两枚 value→false 另笔，不需重启。
- **话术边界（硬宣）**：缓存面＝网关执行链内部对输入段的保温优化，**不是结果缓存**；**命中率不做任何承诺**（指纹全等＋落盘件在场才命中；任一输入面不确定＝该发不可缓存）；「省重编 VAE」「必然免」类正面表述＝不成立表述，本文零采用。
- **已知覆盖缺口随宣（两枚）**：
  1. **参考图族（语义路）＝入册中**：`/comfy/generate` 对带参考图族槽条目当前 403 `references_unsupplied` 拒收（§2.12）；供给/剪枝正刀＝另票候排。**旧路 `/comfy/prompt` 不受影响**（A 侧经 `/comfy/upload/image` 自备素材入图即可用，链路已闭环在册）。
  2. **H3 族 × 载体二＝当前零命中面**：H3 族 encode 段内化于工作图（无可摘子树）＝reflatent 保温面对 H3 族当前零命中；收益闸＝实例侧桥前置（候对面表态在册＝EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1）。当前兑现面窄口径＝SeedVR2 图片族＋非 H3 族的重复素材场景；两收口兑现面口径逐字不外推。

## 3. 异步语义与追踪链路

### 3.1 提交→追踪→取产物标准链路

1. 提交二选一：`POST /comfy/prompt`（整图）或 `POST /comfy/generate`（注册名＋语义参数，§2.12）→ 得 `prompt_id`（两路同形制）；
2. 追踪三选一/并用：
   - 轮询 `GET /comfy/history/<pid>` 直至回包非空（done/error 才出现）；
   - `GET /comfy/queue` 观察 `queue_running/queue_pending` 中的 pid；
   - `GET /comfy/ws` 事件帧推送（§3.2）。
3. `GET /comfy/history/<pid>` 读 `outputs` → 拼 `GET /comfy/view` query 取产物字节。

### 3.2 WebSocket 事件面（v6 整节重写＝逐帧等价律）

- `GET /comfy/ws?clientId=<str>`：带 key＋Upgrade 头，网关完成 RFC6455 握手（101）后裸帧交事件流。不带 key 的 upgrade 请求同样 401 先闸。
- **定态语义**：上游消费本 WS ＝ 消费「同一工作流不分段直投 ComfyUI 原生 WS」，交互消息面**逐帧等价**——网关对帧的唯一变换＝`prompt_id` 重映射（段宿主 pid → 上游提交的网关 pid＝任务路由职责本体）；一切投影、钳制、剥键、白名单丢弃均已退场。
- 连上即收一帧 `status`（连接开局队列事实）：

      {"type": "status", "data": {"status": {"exec_info": {"queue_remaining": <int>}}}}

- 帧族＝原生帧册全集在场（原生在该任务形态下会出的图事件帧全部前转）：
  - `executing`（`node`＝当前执行节点号；`node=null` 的会话收哨帧抑制不外发）；
  - `progress`＝**原生逐段形制**：`{"prompt_id":<网关 pid>,"node":"<节点号>","value":<当前步>,"max":<该节点总步>}`——多节点各自起算、段间可回退；**旧「全局 [0,1] 带投影单调」口径废止**（翻案源自作者裁定）；
  - `executed`（节点出图坐标）／`execution_cached`（缓存命中）／`execution_interrupted`（中断事实）；
  - 会话边界帧归一＝任务聚合计入网关职责：`execution_start`（`prompt_id`＋`timestamp`）与 `execution_success` 对上游**恰各一枚**（分段不会多发）；
  - `execution_error` 对上游恰一枚（任务级＝网关合成，`data.exception_message` 携错因；v6 起并带原生键 `exception_type`＝网关侧失败具名辨识键，如 `gateway_lane_execution_error`；宿主内部键缺位＝「无宿主节点失败」事实面）；段级 error 帧抑制入册不外发；
  - **未知新帧型默认前转**（未来兼容臂）。
- 定向推按任务归属连接闭合：提交路 `client_id` 与 `/comfy/ws?clientId` 对齐即定向收帧通道；不带 `clientId` 亦可（按连接闭合语义广播）——语义沿原生不变。

### 3.3 history 语义边界（易失性）

- 任务登记面为内存态、无持久化机制：服务重启窗内，旧 pid 的 `/comfy/history/<pid>` 读回 `{}`（200），`/comfy/queue`、`/comfy/ws` 同样失明。
- **重提方式**：对「旧 pid 读到空」不判故障，按重提新作业（提交→轮询至非空→两步取产物）复跑全链路。任务↔产物持久登记归 A 侧；C 侧只保活期内取数。
- 产物文件本身跨重启持久（§2.4）。
- 8080 重启前后 C 侧将提前通知；地址/版本/闸配置变化同样提前通知。

## 4. LLM 域路由（`/v1/*` 及内核面）

以下全部在 8080 同一口；鉴权＝内核 key 闸（§1.3），豁免集内者免 key。本节样例为脱敏节选。

### 4.1 POST /v1/chat/completions

- OpenAI Chat Completions 形制（`model`、`messages`、`max_tokens`、`stream` 等）。
- 并发闸＝6：超并发进网关排队按序等待、不拒绝；排队期流式请求先收 `: keep-alive` 心跳行；等待上限 600s，届期照样转发。
- 成功回包（stream=false，节选）：

      {"id": "chatcmpl-<id>", "object": "chat.completion", "created": <epoch>,
       "model": "qwen3.8-flash-next-iq3_s",
       "choices": [{"index": 0, "message": {"role": "assistant", "content": "…" | null,
                                            "reasoning_content": "…"},
                    "finish_reason": "stop" | "length"}],
       "usage": {"prompt_tokens": <int>, "completion_tokens": <int>, "total_tokens": <int>,
                 "prompt_tokens_details": {"cached_tokens": <int>},
                 "completion_tokens_details": {"reasoning_tokens": <int>}},
       "timings": { … }}

- 流式＝SSE `data:` 块逐片（`object:"chat.completion.chunk"`）＋排队期 `: keep-alive` 注释行。
- 错误码：401（§1.3）；上游引擎错误沿上游回包透传（网关不改字节）。
- 该路不落生成域计量行；对话计量以 `src:"proxy"` 行落 requests 册（§5）。

### 4.2 POST /v1/messages

Anthropic Messages 形制透传。成功回包（节选）：

    {"id": "msg_<id>", "type": "message", "role": "assistant",
     "model": "qwen3.8-flash-next-iq3_s",
     "content": [{"type": "thinking", "thinking": "…", "signature": ""}],
     "stop_reason": "max_tokens", "usage": {"input_tokens": <int>, "output_tokens": <int>,
                                             "cache_read_input_tokens": <int>},
     "timings": { … }}

### 4.3 GET /v1/models

回包＝上游引擎原样（节选）：

    {"object": "list",
     "data": [{"id": "qwen3.8-flash-next-iq3_s", "owned_by": "basalt",
               "status": {"value": "loaded"}, "meta": {"n_ctx": 262144},
               "architecture": {"input_modalities": ["text", "image"],
                                "output_modalities": ["text"]}, …}],
     "models": [ …同 data 镜像… ]}

不带 key＝401（§1.3 逐字体）。

### 4.4 GET /health（免 key）

内核本地应答：`{"ok":true}`。注意：此为内核本地心跳应答，不是引擎健康状态（引擎健康读 §4.7 `/capabilities` 的 `engine_health` 段）。

### 4.5 GET /metrics（带 key）

上游引擎指标 JSON 透传（节选）：`{"engine": {"model": "qwen3.8-flash-next-iq3_s", "max_context": 262144, "version": "0.7.2", …}}`。

### 4.6 GET /monitor · GET /ext.json（免 key）

`/monitor`＝人用监控页（HTML）；`/ext.json`＝其数据接口：

    {"ok": true, "ts": <epoch float>, "ram": {"used": <int>, "total": <int>},
     "cpu_name": "AMD Ryzen 9 7950X 16-Core Processor", …}

机器观测面，只读可用，非任务契约面。

### 4.7 GET /capabilities · GET /v1/capabilities（免 key）

两条同处理器，由内核作答＝LLM 面能力自述。两条回包字节对等。形制（节选）：

    {"ok": true, "object": "gateway.capabilities",
     "gateway": {"kind": "llm-ledger-proxy", "version": "rev17z", "listen": "0.0.0.0:8080",
                 "upstream": "http://127.0.0.1:8787",
                 "endpoints": {"chat": "/v1/chat/completions", "messages": "/v1/messages",
                               "models": "/v1/models", "health": "/health",
                               "metrics": "/metrics (needs engine key)", "monitor": "/monitor",
                               "ext": "/ext.json", "capabilities": "/v1/capabilities"}},
     "capacity": {"admission_gate": {"enabled": true, "max_concurrency": 6},
                  "concurrency_model": {"kind": "llm_slot_parallelism", "unit": "decode-slots", …},
                  "engine_live": {"capacity": 6, "active": <int>, "queued": <int>}, …},
     "engine_health": {"status": "ok", "max_context": 262144, "model": "qwen3.8-flash-next-iq3_s", …},
     "benchmarks": { …基准登记表… },
     "server_time": <epoch int>}

`concurrency_model` 说明：decode-slots≠独立 worker 实例数，调度方不得按槽数当实例。

### 4.8 GET /gateway/status（unified-status/v1·带 key·探针白名单闸）〔v6 换代〕

**闸变更**：本路退出免 key 闭集，改「GET-only＋探针 IP 白名单」闸＝白名单内源带 key 直读、白名单外源 401 fail-closed（装载窗直证＝本机回环免 key 401）。白名单由 C 侧配置维护，A 侧探针源需登记。

v1 回包（装载窗现读样例·脱敏）：

    {"schema": "unified-status/v1", "machine_id": "AI-Space002", "generated_at": <epoch int>,
     "domains": [
       {"domain": "llm",  "sections": {"kernel/llm-status": { …services[] 行含 engine/engine_port/gpu… }}},
       {"domain": "comfy","sections": {"status-capability": {…}, "status-unified": { …ports[] 行含 gpu… }}}
     ]}

- 顶层 `domain`/`ports[]`（v0 形制）**已退场不留双形**；换代判据＝`schema` 字段值。
- `domains[]`＝网关按在岗域枚举逐域嵌段（段内＝各域自身状态面原样透传＝网关零第二本账）；逐域 fail-soft＝单域取数败不拖全面（该段回 `error` ∈ {`gate_unregistered`, `handler_timeout`, `payload_invalid`} 三值闭集）。
- 逐实例 `gpu` 对象＝`{"name":<引擎自报卡型>, "vram_total_gb":<float>, "vram_free_gb":<float·源缺位则键缺位>}`（现读样例＝llm 行 RTX PRO 5000 72GB／comfy 入口行 RTX 4090 含 free）。
- 语义定版＝网关只呈报两类后端（llm/mmd）各自在岗状态；插件内部工序（分段内部实例/整合策略）零入本面——`/comfy/status` `segments[]` 只剩角色计数，身份行零出现（装载窗文本级机判直证）。
- `generated_at`＝epoch 秒整数律沿 v0。

### 4.9 容量/能力面分界

- LLM 面自述＝`/capabilities`（免 key）；生成域面自述＝`GET /comfy/ports`＋活数据＝`GET /comfy/status`（带 key）。
- 两面各自独立作答：`/capabilities` 不含生成域虚拟端口；`/comfy/status` 不含 LLM 槽位。

## 5. 计量出口 · GET /ledger-metering

- 鉴权＝内核 key 闸（不在豁免集）。当前开闸态＝已开（热加载开关，缺省/关态时该路落上游透传面＝上游 404，与 401 分立两格）。
- 参数：
  - `stream` ∈ 闭集 {requests, rejects}（缺省 requests）；
  - `file`＝日键：**实际日键以回包 envelope 的 `file` 字段为准，不要自行拼历法日键**；
  - `since`＝纯字节偏移游标（缺省 0）；非数值/负＝400（message 含 `"since must be an integer byte offset"`）；越界→`reset:true` 从该 stream 现存最早册的 0 偏移重放＝永不 4xx。
- 游标语义：`cursor_next`＝最后已消费行之后的字节偏移（截断位即续拉位）；非行首入参自动对齐下一行首；只回完整行；本册读空＋`file` 值前进＝换册信号；`rows`＝册内 JSON 对象原样数组（零增/零删/零改名，畸形行跳过）。行数/字节双封顶，首行豁免，触顶 `cursor_next` 截断续拉。
- envelope＝九键闭集 `{machine_id, listen_port, file, cursor_from, cursor_next, reset, head_ts, tail_ts, rows}`。
- 行形制（脱敏）——LLM 对话行：

      {"ts": "…", "src": "proxy", "model": "qwen3.8-flash-next-iq3_s", "key": "<label>", "fp": "<fp8>",
       "ip": "…", "prompt": …, "cached": …, "gen": …, "gen_ms": …, "new_prompt": …,
       "decode_tok_s": …, "seq": <int>}

- 生成域门命中行以 `kind:"gate"` 判别：

      {"ts": "…", "src": "proxy", "method": "GET", "route": "/comfy/status", "fp": "<fp8>",
       "ip": "…", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200,
       "gen_ms": <int>, "kind": "gate", "seq": <int>}

- 归因方式：按 `kind:"gate"` 判别生成域行族、按 `route` 前缀 `/comfy/` 做生成域过滤；勿按 `plugin_id` 现值做跨版本硬断言（历史行保持写入时的旧值＝记录只追加不回改）。
- A 侧只消费不改写：读面只读既有滚动册，无写路径；两流（requests/rejects）各册各锁、永不合并。
- **插件侧计量读腿注（本版随宣）**：生成域另有同族读腿 `GET /comfy/metering`（读任务计量册＝submit/close 两相行含 §2.12 legs 形制），注册受进程 env 闸 `GATEWAY_METER_EXIT` 控制＝**缺省关＝路缺位＝404 具名**；与本章内核计量出口＝**两条不同腿**。A 侧计量消费面维持 `/ledger-metering` 零变化。

## 6. 错误语义汇总（解析用闭集）

| 状态 | body 形制 | 触发 |
|---|---|---|
| 401 | 内核逐字体（§1.3）或门闸四具名三段体（§1.4） | 任一层闸拒（含 Basic 包裹喂门＝`invalid_key`） |
| 403 | 权重族扁平形制（§2.1/§2.12） | 提交段权重准入 |
| 403 | admission 族三段体 `code` ∈ {`registry_path_unset`, `not_in_registry`, `references_unsupplied`}（§2.12） | 语义提交路准入（注册表面） |
| 400 | shape 族三段体（§2.1）；`bad_generate_body`（§2.12）；`missing_multipart_body`（§2.11）；`/ledger-metering` 参数错（§5） | 提交段图校验／语义体形校验／上载体形校验／计量参数 |
| 404 `route_not_registered` | `{"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}` | `/comfy` 前缀内但路由册未命中（含 `/comfy/view/<pid>`、缺省态 `/comfy/metering`） |
| 405 `http_error_405` | `{"error": {"message": "http error 405", "type": "route_error", "code": "http_error_405"}}` | `/comfy` 前缀内方法不匹配（如 `GET /comfy/prompt`） |
| 500 `generate_render_failed` | `{"error": {"message": "workflow render failed for registered name", "type": "gateway_error", "code": "generate_render_failed"}}` | 语义提交路渲染败（§2.12） |
| 502 `runtime_handler_failed` | `{"error": {"message": "runtime handler failed", "type": "runtime_error", "code": "runtime_handler_failed"}}` | 生成域真运行时异常 |
| 502 `upstream_unreachable` | `{"error": {"message": "upstream unreachable", "type": "upstream_error", "code": "upstream_unreachable"}}` | 上载路透传臂宿主不可达（§2.11） |
| 上游 404 | `{"error": {"message": "not found"}}` | 前缀未命中的路落上游透传（非网关答） |

## 7. 约束与不做清单

- `/comfy/view/<pid>` 一步式便利路＝未实现（404 具名即其现状）；两步组合（§2.4）为唯一可用姿势。该扩项如需，走契约扩项流程另行议定。
- `/v1/*`＝LLM 域专属命名空间：生成域对 `/v1` 下任何路径零承诺；未来多插件各占 `{插件别名}/*` 前缀，`/comfy`＝本插件别名。
- 无选路参数、无生成域 SSE（无 stream 路）、无持久化 history、无自动发凭据、无跨机产物搬运（产物文件在 C 机实例 output 目录，经 `/comfy/view` 读字节）。
- 生成域实例虚拟端口身份缺省不外露（§2.9）；A 侧解析器不得依赖 `ports[]` 键在缺省态出现，也不得硬编码任何虚拟端口读数。
- 参考图族（语义路 `/comfy/generate`）＝入册中＝当前对带参考图族槽条目拒收（403 `references_unsupplied`，§2.12/§2.14）；旧路 `/comfy/prompt` 素材自备面不受影响。
- 缓存面（§2.14）＝执行链内部输入段保温优化＝非结果缓存；命中率零承诺；收益面按 §2.14 窄口径宣，不外推。
- 本文零凭据明文：`<API_KEY>`／`<label>`／`<fp8>` 为占位符；真实凭据经既有转交载体自携。

## 8. 对接示例（凭据自携，值不入文）

```bash
# 免 key 面
curl -s http://<C机IP>:8080/health
curl -s http://<C机IP>:8080/capabilities

# 不带 key → 内核 401 逐字体
curl -s -i http://<C机IP>:8080/v1/models

# 生成域主查询面（数量/占用）
curl -s -H "x-api-key: <API_KEY>" http://<C机IP>:8080/comfy/status

# 语义提交（注册名直提·seed 入 params）
curl -s -X POST -H "x-api-key: <API_KEY>" -H "Content-Type: application/json" \
  -d '{"model":"<注册名>","params":{"prompt":"…","seed":1217003}}' \
  http://<C机IP>:8080/comfy/generate

# 未注册路 → 404 route_not_registered
curl -s -H "x-api-key: <API_KEY>" http://<C机IP>:8080/comfy/view/anything

# 计量拉取
curl -s -H "x-api-key: <API_KEY>" "http://<C机IP>:8080/ledger-metering?stream=requests&since=0"
```

版本＝`rev17z`（内核自述版本，取自 `GET /capabilities`）；文档版本＝**v6**；文档基准日＝**2026-12-20**（装载窗＝三腿合窗换码生效日）。本版＝滚版件：W1-W5 五笔随装载生效入文（§3.2 整节重写＝逐帧等价律＋progress 换义／§2.3 outputs 整包透传／§2.4 view 真状态码／§4.8 unified-status/v1 换代＋闸变更／§1.1 免 key 闭集随滚）；v5 正文沿为基线未另挂滚版段。

（件尾自哈希登记＝sha256(本行之前全文·含上一行行末换行，不含本行)见下行）

本件自哈希＝aaf483b60c80a7cf0a1e63c13eb1fe18b6759e28640ac56517348500501b5244

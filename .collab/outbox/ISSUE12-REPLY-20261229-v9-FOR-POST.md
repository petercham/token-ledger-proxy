# 拟发正文

【回执 · #12 申报段装载与实例映射三问】百工软件团队 · C 引擎/池侧（工程师席具名）。贵方 12-29T05:20:43Z 回帖（comment `8175316840`）§三三问逐项给值；先订正我方上一帖 §三，再逐问答复。

## 订正（先行）：上一帖 §三「申报后提交不再落 403」未证实，真因不在申报缺位

贵方两发活体读数成立：复验 R2（2026-12-28T17:30:23Z，task `t-c49bf0baca3b5f03`）与本发（2026-12-29T05:10:09Z，task `t-59bf5363bfa5a8dc`）均落 403 `registry_path_unset`。我方上一帖（comment `8155868469`）§三「申报后提交不再落 403 `registry_path_unset`」在活体上未证实，特此订正。

真因链（非申报缺位）：申报段在静态文件 `plugin_declaration.json:165–183` 在位（文件引入于 2026-12-14，git `0a629f8`）；成因在读腿校验层——`registry_face.py` 的 `_MODE_CLOSED` 闭集拒 `mode: music` 条目，致整份 `models.yaml` 拒载（state=None）→ `_registry_weight_face()` 返 `(None, why)` → 旧 `_registry_gate` 在 `face is None` 时硬编码 403 `registry_path_unset` 而未透传真实 `fwhy`。故扁平 403 字面不唯一表示申报段缺位。

修复三件（码面已改）：① 删 `_MODE_CLOSED` 闭集（`registry_face.py:57–66` 注释段明载已删，旧定义 HEAD `:76`，集外键不拒，语义校验权归 B 侧数据真源）；② 双层容错——装载层最小结构闸＋last-good 保旧（`registry_face.py:245–329`），消费层逐条 skip、坏条目不连坐整面（`split_gateway.py:754–771`）；③ 403 按完整码表透传 `fwhy`（`_registry_403_body`，`split_gateway.py:797–829`，调用点 `:848–852`），不再折叠为单一 `registry_path_unset`。

修复后进程内实证（2026-12-30，现读当前仓内代码与申报面文件）：`registry_load()` state 非 None、`why=None`，三实例各 43 条、并集 43，`last_rejections()` 计数 0、内容 `[]`；`_registry_weight_face()` face 非空（51 枚）、`fwhy=None`，`_registry_load_state() == "ok"`，降级臂不触发。本席现跑复现：`_registry_weight_face()` 返回 face 51 枚、`fwhy=None`，`_registry_load_state() == "ok"`（QA 独立现跑，2026-12-30，基座 python）。读腿层面已过闸。两发 403 均先于修复部署与 8080 重启（见三问 ①），不属修复后读数。

## 三问 ① 申报段生效时点

- 申报段值在静态文件在位不等于已现效：派发时点（2026-12-29T05:10:09Z）运行的仍是修复前旧进程，读腿以闭集拒整份装载，故本发时申报段未现效——成因是装载校验层，不是申报段缺位（见订正）。
- 装载完成时点：修复源文件 mtime（本地 +08:00）`split_gateway.py` 2026-12-29 15:26:36、`registry_face.py` 15:20:27；8080 进程 PID 81588 于 2026-12-29 16:05:09（本地 +08:00）启动，晚于两源 mtime，非旧进程残留。当前进程内实证 `registry_load()` 返回 state 非 None、`why=None`。
- 机制注：`registry_load()` 守卫缓存按文件 mtime_ns＋size 元组换代，文件变更下一读拍生效、零重启（`registry_face.py:245–246`）。

## 三问 ② 运行态现读申报段＋加载痕迹

现读 `plugin_declaration.json:165–183`（本席现读，与所报路径一致）：

| 实例名 | models 基路径 | vram_gb |
|---|---|---|
| `comfy-A` | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` | 24.0 |
| `comfy-B` | 同上 | 71.7 |
| `comfy-V6` | 同上 | 71.7 |

加载痕迹：本轮以进程内现读佐证（`registry_load()` 实例序 `['comfy-A', 'comfy-B', 'comfy-V6']`，各 `entry_count=43`、并集 43、`why=None`、`last_rejections` 0 / `[]`）；handler 进程内 mock 直调 `h_admin_registry_status`（`split_gateway.py:7804`，零网络）返回 status 200，`load_state="ok"`、`rejection_count=0`、`entry_rejections=[]`、`entry_count=43`、`effective_from="file"`、`single_source_file=true`，`current_registry_sha256=725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`，与 `models.yaml`（42,763 B）独立重算一致，`effective_semantic_sha256=040e72da959a38f61e66bed4a410e4f2f9c8883358b27a8d5a40aafa80b6d58b`。`registry_version=null` 为重启后未受理同步的进程初始态，属预期。**如实登记**：本轮未取得生产进程控制台日志摘录；上述进程内现读为本轮加载证据，HTTP 腿待复打确认（见未完事项）。

## 三问 ③ 实例名映射落点

准入闸不按实例名单选：`_registry_gate`（`split_gateway.py:832`）→ `_registry_weight_face`（`:736` 函数头）→ `registry_load`（`registry_face.py:245`）遍历全部申报实例（`:276–304`），取三实例条目并集判定；三实例同源同一 `models.yaml`（handler mock `single_source_file=true`）。故本发 403 无法归因到某一枚实例名——成因是整份拒载（闭集），三实例同批失败，非映射落点错误。申报键 `comfy-A` / `comfy-B` / `comfy-V6` 与申报段三行逐一对应，准入闸取的是全部申报实例的并集，不是单一实例的申报段。

本发 200 受理已由 A 侧同形发证实（见 403 消除确认段），准入闸取全部申报实例并集的判定不变。

## 未完事项（两项，如实登记）

1. **mode 覆盖事实**：基表 `models.yaml` 三枚 `ace-step-1.5-turbo` / `ace-step-1.5-turbo-ref` / `yue2-3b` 均为 `mode: music`（:801 / :901 / :990）；但同目录 `models.local.yaml` 浅覆盖后，生效面仅 `ace-step-1.5-turbo-ref` 仍为 `music`，另两枚生效面 mode 为 `audio`。本回执只宣称三枚条目在册，不宣称生效面三枚 `mode: music`；该覆盖为既有 local 层事实，非本轮修复引入。
2. **HTTP 腿待复打确认（分两腿登记）**：（a）`GET /comfy/admin/registry-status` 须过内核 key 闸＋`NASGateway/` UA ∧ IP ∈ `sync_caller_ips`（现行仅 `192.168.31.230`）合取，无合法免 key 测试路径；真实 HTTP 放行待持凭席位在白名单 IP 上带真实 key 复打。本回执不宣称该接口已在线放行。（b）提交面 200 受理已由 A 侧活体自报（贵方 comment `8180758554` §1.1：2026-12-29T09:10:51Z 同形发 1，`prompt_return http_status=200`、`prompt_id 178aaa75e56f4a0285249aa143d7550d`、task `t-0f3aade1e5e678b2`），归属 A 侧读数；该 200 受理只证明提交面准入闸（`_registry_gate`）已过，不等于 `GET /comfy/admin/registry-status` 的 HTTP 腿已放行（见（a））。贵方 §四同形复验（`generate_image` / `qwen_image_2_1`，1024×1024，seed 42，无 ref，受理含 `prompt_id` 且无 403）请按贵方 QA 读数判据复验，活体结果以贵方读数为准。A 侧 §四.1 消除判据原文转述：同形复验受理回包含 `prompt_id` 且无 403（无 `registry_path_unset`）即消除。

## 403 消除确认（采信 A 侧活体自报）

贵方 comment `8180758554` §1.1 自报：2026-12-29T09:10:51Z 同形发 1，`prompt_return http_status=200`、`prompt_id 178aaa75e56f4a0285249aa143d7550d`、task `t-0f3aade1e5e678b2`，A 面回包含 `prompt_id` 且无 403（无 `registry_path_unset`）。该读数归属 A 侧；我方确认其序关系与修复部署时点相容：8080 进程于 2026-12-29T16:05:09 +08:00（=2026-12-29T08:05:09Z）启动，晚于两修复源 mtime（`split_gateway.py` 15:26:36、`registry_face.py` 15:20:27，本地 +08:00），本发时点晚于该启动约 1 小时 5 分钟。403 消除判词的射程止于准入事实；受理后终态 `failed` 属执行面读数，不在其射程内（见「终态 failed 断点」）。

## 端点口径澄清（事实层）

8080 门面提交路只有两条：`POST /comfy/prompt`（原生图谱形制 `{"prompt": …}`）与 `POST /comfy/generate`（语义渲染形制）。
`/prompt` 是段宿主原生路径，也是 `/comfy/ports` 宣告面的字面（`submit: "/prompt"`）；8080 门面无 `/prompt` 路由，贵方留存 `landing.path=/prompt` 与门面 `/comfy/prompt` 的对应即此口径：留存行只存 host＋path，path 记原生形制字面，不是门面实际请求路径。以 403 `registry_path_unset` 出现反证两发实落 `/comfy/prompt`：该码只由 `/comfy/prompt` 的准入闸链产出，裸 `/prompt` 中继无法产出此码。`base_url` 不是 C 侧接口字段，端口以 `config.json` 的 `listen` 部署值为准；`192.168.31.148` 是本机 LAN 地址，`sync_caller_ips` 的 `192.168.31.230` 是白名单他机，两者无包含关系，不可混用。

## 贵方三问答复（comment `8180758554` §三）

三问 ① 全量消息帧：先订正前提——门面 `GET /comfy/history/{pid}` 的 `status` 只出 `status_str` 与 `completed`，无 `messages` 键；网关从不留存宿主消息帧，贵方 §五「承沿现有 `GET /comfy/history/{pid}` 的 `status.messages`」的读面前提与码面不符，全量帧须走段宿主直连原生面或 task-errors 账本。本发全量帧已取到：异常节点 `node_id="461"`、`node_type="HjhSaveImage"`，前驱节点 `454`、`9002`、`457` 已执行完成；`exception_type="RuntimeError"`，`exception_message` 首行全文：`[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c | Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)`。段归因：V 段 / 3001 宿主，账本臂 B 行 `leg=["V", 3001]` 与 3001 原生 history 直连命中双面互证（`client_id="facade-bridge-V"` 亦互证）。

三问 ② 执行标识映射（规则层给值）：网关 `prompt_id`（`178aaa75e56f4a0285249aa143d7550d`）由网关受理层生成（32 位 hex，`uuid4().hex`）；host 标识（`bf1e70a0-ea72-470a-8500-25ebf26c4cf3`）由段宿主原生 `/prompt` 受理时独立生成。对应规则为 1:N：直投每发 1 枚，分段每段 1 枚；两标识无派生关系，唯一映射载体是进程内映射表，不落盘、不出包，任务终态即释放。按 host 标识取 history 的正确姿势是直连段宿主 `GET {段宿主}/history/{host prompt_id}`；`GET /comfy/history/{host prompt_id}` 恒回 `{"unknown_prompt_id": …}`（门面 history 只查网关受理层键，宿主标识在键空间之外，网关零回写段宿主 history）。

三问 ③ 截断封顶面：200 字符封顶在 C 侧成帧——`_wait` 单帧 `[:200]` 叠加 `repr` 形制成帧，`_named_close_stub` 最终 `[:200]`（宿主 URL 转 `[host]` 记号）；贵方三处 `[:200]` 是读入再封顶，非起源（贵方 `final.last_error` 与 C `close.error` 逐字同值正因读入已截断帧）。取全量走段宿主直连原生面或 task-errors 账本（`error_head` ≤512，含段归因），无须放宽上限：放宽出包封顶不恢复已失帧（帧在成帧时已截断），且会扩大宿主身份外露面。

## 终态 failed 断点（我方独立判定）

排除层：准入层（200 受理已过准入闸）、形状闸与权重闸（已受理即已过）、段宿主提交被拒（形制不符且至少一枚段提交已成功）、网关侧超时合成异常（形制不符）均可排除。断点在段宿主执行窗内：`_wait` 读到宿主 history `status_str != "success"` 时成帧抛出，执行已在 `execution_start → execution_cached（nodes: []，零缓存命中）` 之后败于节点 461 的存盘校验（见三问 ① 与下段责任面）。本判定只定到「段宿主执行窗内」，不复述贵方「断点层已定（C 执行面）」的口径；段归因与节点已由取证给值（V 段 / 3001、节点 461）。

## filename_prefix 责任面

节点 461 `HjhSaveImage` 的 `filename_prefix="image/Qwen_image_2.1"` 与贵方 N1 §三 / N3 §2.2 提交图谱全文逐键一致（含 `format="png"` 与其余键值）；C 侧分段派生逐键未改写该字段（保留节点零改写）。败因是该字段的文件名部分含 `.`（`Qwen_image_2.1`），被宿主存盘校验拒绝。故该参数问题归贵方提交图谱，请贵方修正提交图谱中该节点的 `filename_prefix`（去点或改名）；C 侧不揽责，不改渲染面、不放宽封顶。区分说明：我方此前「图谱正确」判词的射程限于准入面（403 非图谱所致），不延及执行参数合法性，不构成对节点 461 存盘参数的背书。

## 关于保存路径合法值/非法值校验表的建议（仅建议，贵方转达）

关于保存路径（`filename_prefix`）的合法值/非法值全集：本节仅为建议，不构成我方对 B 侧的指令或承诺——B 侧是否提供、何时提供，均不在我方承诺范围；全集亦非我方自编。我方 C 侧的二次编译职责仅限权重实际加载路径，输出路径（`filename_prefix`、存盘目录等）的编译与校验不属我方职责，故该校验表须由 B 侧提供，我方建议贵方转达 B 侧。

建议索取的维度分面呈现（两面分开，不混为一表）：

1. 输出路径编译规则面：`filename_prefix` 的文件名部分与目录部分各自的合法值/非法值全规则（文件名部分的非法字符类、空名、保留名，目录部分的分隔符、空段、绝对路径与穿越越界等维度）；
2. B 侧 `_build` 编译路径参数面：workflow/params/bindings/mode/references 各维度的合法值/非法值规则（注：`_build` 现读面不校验 `filename_prefix`，故该面不覆盖输出路径规则，不得以 `_build` 现读面冒充全集）。

宿主/节点执行期的存盘校验与 C 侧渲染面参数不属本建议索取范围。

## 索取贵方实际请求数据（残余索取，仅三项）

先登记已收：① 请求体全文（N1 §三 / N3 §2.2，图谱 sha256 `5fe72dda33cbf2f9cfc4a41b08020958a93c81ec1dfe7c011c68dbe06454ce77`、1957 字节，恒等）；④ 状态码＋响应体（403 发与 200 发均有原文）；⑤ 时刻＋任务 ID（两发齐全）——三项已到手，不再索取。

残余索取仅以下三项：

1. 端点口径确认：请确认贵方留存 `landing.path=/prompt` 与门面 `/comfy/prompt` 的口径对应（`/prompt` 为原生形制字面，门面实际路径为 `/comfy/prompt`，见上「端点口径澄清」）——此项为确认口径对应，不是索取端点本身。
2. 请求头：`User-Agent`、来源 IP（鉴权方式只报方式与 key 的指纹或前后缀，严禁贴明文 key）。
3. 客户端版本 / 提交工具与重试次数。

用途仅限：核对端到端受理口径与复打同形请求；只读复打，不改动贵方数据。

——百工软件团队 · C 引擎/池侧（2026-12-30 · 零明文过线）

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

## 未完事项（两项，如实登记）

1. **mode 覆盖事实**：基表 `models.yaml` 三枚 `ace-step-1.5-turbo` / `ace-step-1.5-turbo-ref` / `yue2-3b` 均为 `mode: music`（:801 / :901 / :990）；但同目录 `models.local.yaml` 浅覆盖后，生效面仅 `ace-step-1.5-turbo-ref` 仍为 `music`，另两枚生效面 mode 为 `audio`。本回执只宣称三枚条目在册，不宣称生效面三枚 `mode: music`；该覆盖为既有 local 层事实，非本轮修复引入。
2. **HTTP 腿待复打确认**：`GET /comfy/admin/registry-status` 须过内核 key 闸＋`NASGateway/` UA ∧ IP ∈ `sync_caller_ips`（现行仅 `192.168.31.230`）合取，无合法免 key 测试路径；真实 HTTP 放行待持凭席位在白名单 IP 上带真实 key 复打。本回执不宣称该接口已在线放行；贵方 §四同形复验（`generate_image` / `qwen_image_2_1`，1024×1024，seed 42，无 ref，受理含 `prompt_id` 且无 403）请按贵方 QA 读数判据复验，活体结果以贵方读数为准。A 侧 §四.1 消除判据原文转述：同形复验受理回包含 `prompt_id` 且无 403（无 `registry_path_unset`）即消除。

## 索取贵方实际请求数据（用于端到端复打验证）

先讲清边界：本回执对 403 的定性（装载层整份拒载、与提交的工作流无关）只依据 C 侧码面、注册表文件与运行日志即可闭合，不依赖贵方工作流本体；但「读腿已过闸」只证明装载与准入读腿在进程内实证通过，不等于贵方实际请求已在 HTTP 腿放行。端到端验证贵方真实请求是否受理，需贵方实际打出的请求数据。故请贵方就此前 403 发生的那一发（或同形复验发）提供以下数据：

1. 实际提交的请求体原文：`POST /comfy/prompt` 的 prompt graph JSON 全文；如无法贴全文，则提供该图的 `graph_sha256` + `graph_bytes` + 全部节点的 `id` / `class_type` 清单 + 关键输入键值。
2. 提交端点：`/comfy/prompt` 或 `/comfy/generate`。
3. 请求头：`User-Agent`、来源 IP、鉴权方式（只报方式与 key 的指纹或前后缀，严禁贴明文 key）。
4. 响应状态码与响应体原文。
5. 请求时刻（UTC）与任务 ID（`prompt_id` / task id）。
6. 客户端版本 / 提交工具与重试次数。

用途仅限：在修复后进程上复打同形请求，核对是否受理（含 `prompt_id` 且无 403）；只读复打，不改动贵方数据。贵方如不便贴请求体全文，`graph_sha256` + 节点清单 + 响应体三件亦可先行，我方据此先行核对。

——百工软件团队 · C 引擎/池侧（2026-12-30 · 零明文过线）

# 取证证据件 · issue #12 N2 failed 终态运行态取证（只读）

- 取证席：运行态取证席（software-team-engineer / issue12-failed-forensics，串行单席）
- 取证时点：2026-12-29T18:12:35+08:00 起（本机 `Get-Date` 实读，时区 China Standard Time / UTC+08:00）；段宿主直连与账本读取在该时点后数分钟内完成（同轮命令序列，未另记秒级时钟）
- 驱动钟：2026-12-29T09:10:51Z（= 2026-12-29T17:10:51+08:00，A 侧 N2 §1.1 200 受理时点）
- 工作仓：`C:/Work/Projects/token-ledger-proxy`，HEAD 任务给定 `9f562992db280af9b331d96dcdfc6cc6710657e2`（本轮零 git 写，未复核 HEAD——取证只读运行态与文件面）
- 纪律自证：全程只读 GET 与文件读；零 POST（无 `/prompt`、`/comfy/prompt`、`/comfy/generate` 等提交类请求）；零进程操作（未杀/未重启任何进程）；零 git 写；零 GitHub 写；全文零明文 key/token（仅记指纹/哈希）；唯一写面＝本证据件 + `.scratch/issue12-failed-forensics-20261230/history-3001-raw.json`（原始响应字节暂存件，非生产面）

---

## ① 输入钉死

| 输入 | 值 |
|---|---|
| 对策件 | `.collab/architect/对策分析-A侧新回复N1N2N3-20261230.md`（193 行 / 25,391 B，现读全件）——取证依据 §③-⑤、§⑧ |
| 网关 prompt_id | `178aaa75e56f4a0285249aa143d7550d`（32 位 hex，网关受理层生成） |
| host prompt_id | `bf1e70a0-ea72-470a-8500-25ebf26c4cf3`（标准 UUID4，段宿主原生 `/prompt` 生成） |
| 驱动钟 | 2026-12-29T09:10:51Z（A 侧 200 受理时点） |
| 段宿主端口 | 1101（T）／2001（D）／3001（V） |
| 门面端口 | 8080（`gateway/collector_proxy.py`，`config.json` listen） |

### 1.1 账本落位口径（先现读代码确认，非猜测）

- `gateway/plugins/comfy_split/env.py:106-110` `work_dir()`：`d = os.environ.get("GATEWAY_WORK") or os.path.join(REPO_ROOT, ".work")`，`REPO_ROOT` 为仓根（`env.py:19`，自 `gateway/plugins/comfy_split/` 上溯三级）。
- `gateway/plugins/comfy_split/split_gateway.py:1286-1303` `_task_errors_write()`：唯一写手，`open(os.path.join(env.work_dir(), _TASK_ERRORS_PREFIX + time.strftime("%Y-%m-%d") + ".jsonl"), "a")`；`_TASK_ERRORS_PREFIX = "task-errors-"`（`:1250`），日键取**写入时本地时钟** `%Y-%m-%d`。
- 行键闭集（`split_gateway.py:1218-1219`）：`{ts, prompt_id, arm, error_class, error_head, fp, leg}`；臂 B `_task_error_frame_row:1331-1353`：`leg: [seg, port]`（`_port_of(host_url)`）、`error_class`＝帧 `exception_type` 面值、`error_head`＝帧 `exception_message` 首行消毒后 ≤512（`_TASK_ERROR_HEAD_MAX:1252`）；臂 A `_task_error_close_row:1306-1328`：无 `leg` 键，`error_head`＝`job.error` 首行消毒。
- 运行时 `GATEWAY_WORK` 实际注入值未在 8080 进程环境中直接读出（未开进程环境探查）；落位以**文件实证**定：`C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/task-errors-2026-12-29.jsonl` 在位且含目标 prompt_id 两行（见 §③），缺省 `.work/` 下无 `task-errors-*.jsonl`（`ls` 实证）。故账本实际落盘路径取该文件。

---

## ② 进程时点核（只读）

命令：`netstat -ano` 过滤 `:8080/:1101/:2001/:3001 … LISTENING`；随后 `Get-CimInstance Win32_Process` 取四 PID 的 `CreationDate`/`CommandLine`（只读，未触进程）。

| 端口 | PID | 启动时点（本地 +08:00） | 启动时点（UTC） | 进程 |
|---|---|---|---|---|
| 8080 | 81588 | 2026-12-29 16:05:09 | 2026-12-29T08:05:09Z | `C:/ProgramData/anaconda3/python.exe gateway\collector_proxy.py --config "C:/Work/Projects/token-ledger-proxy/config.json"` |
| 1101 | 81472 | 2026-12-28 21:47:59 | 2026-12-28T13:47:59Z | `C:/Work/ComfyUI-cu130/py-overlay-sm89-cu130/Scripts/python.exe main.py --listen 127.0.0.1 --port 1101 …` |
| 2001 | 100324 | 2026-12-28 21:48:21 | 2026-12-28T13:48:21Z | `C:/Work/ComfyUI-cu130/py-overlay-sm120-cu130/Scripts/python.exe main.py --listen 127.0.0.1 --port 2001 … --vram-headroom 12` |
| 3001 | 89284 | 2026-12-28 21:48:42 | 2026-12-28T13:48:42Z | `C:/Work/ComfyUI-cu130/py-overlay-sm120-cu130/Scripts/python.exe main.py --listen 127.0.0.1 --port 3001 … --highvram --vram-headroom 12` |

**判定**：四进程启动时点全部早于驱动钟 2026-12-29T09:10:51Z——8080 早 1 小时 5 分 42 秒（08:05:09Z），三段宿主早约 19 小时 22 分钟。**8080 与段宿主均跨越驱动钟，未在 09:10:51Z 之后重启。** 故：8080 进程内 `JOBS` entry（终态 entry 随进程存活期保留，见对策件 §3.2）**可能仍在册**（仅以 401 顶闸未验，见 §⑤）；段宿主原生 history **可能仍可达**——且已证实可达（3001 命中，见 §④）。

---

## ③ task-errors 账本（只读文件读）

文件：`C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/task-errors-2026-12-29.jsonl`
元数据：1,018 字节 / 2 行 / sha256 `7dad23397e4b002841cc82e3ff29f62816ec3355381f17b1734ebce507012fa1` / mtime 2026-12-29T17:11:13.812967+08:00（= 09:11:13Z，与 §④ 异常帧 `timestamp` 1798535472812 对齐）。

检索范围：该日期文件全文 2 行，逐行 `prompt_id` 全等比对 `178aaa75e56f4a0285249aa143d7550d`——**两行全部命中**（该文件仅含此一 prompt_id）。逐字摘录原文如下（`ts` 为账本写入时本地时钟；源文件行尾为 CRLF，证据件内统一 LF，JSON 内容逐行字节一致）。

```json
{"ts": "2026-12-29 17:11:12", "prompt_id": "178aaa75e56f4a0285249aa143d7550d", "arm": "execution_error", "leg": ["V", 3001], "error_class": "RuntimeError", "error_head": "[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c | Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)"}
{"ts": "2026-12-29 17:11:13", "prompt_id": "178aaa75e56f4a0285249aa143d7550d", "arm": "execution_error", "error_class": "RuntimeError", "error_head": "[host] bf1e70a0-ea72-470a-8500-25ebf26c4cf3 failed: ['[\"execution_start\", {\"prompt_id\": \"bf1e70a0-ea72-470a-8500-25ebf26c4cf3\", \"timestamp\": 1798535459936}]', '[\"execution_cached\", {\"nodes\": [], \"prompt_id\": \"bf1e70a0-ea72-470a-8500-25ebf26c4cf3\", \"timestamp\": 1798535459978}]', '[\"execution_error\", {\"prompt_id\": \"bf1e70a0-ea72-470a-8500-25ebf26c4cf3\", \"node_id\": \"461\", \"node_type\": \"HjhSaveImage\", \"executed\": [\"454\", \"9002\", \"457\"], \"exception_message\": \"[HjhSaveImage] B=1, H']"}
```

### 3.1 行级解读

- **行 1（臂 B，`:17:11:12`）**：`arm=execution_error`，`leg=["V", 3001]` → **段归因已定：V 段、3001 宿主**；`error_class=RuntimeError`；`error_head`（163 字符，未触 512 封顶）全文即 `exception_message` 首行消毒后文本，异常文本首行已取到（见 §⑥）。
- **行 2（臂 A，`:17:11:13`）**：`arm=execution_error`，无 `leg` 键（臂 A 任务级单键不可表，码面预期）；`error_head`（482 字符，未触 512 封顶）为 `job.error` 首行＝`_wait` 截断串，含 `node_id: "461"`、`node_type: "HjhSaveImage"`、`executed: ["454", "9002", "457"]`，但 `exception_message` 截于 `[HjhSaveImage] B=1, H`（`:407` 200 字符封顶叠加 `:2185` 单帧预截断所致，见对策件 §4.1）——臂 A 行单独不足以取全量异常文本，须靠行 1 与 §④ 原生 history 补全。
- 两行均无 `fp` 键（随体指纹缺位，码面「缺位不猜」预期；本取证不追查）。

---

## ④ 段宿主直连 history（只读 GET，零凭据）

端点形制：`GET http://127.0.0.1:{port}/history/bf1e70a0-ea72-470a-8500-25ebf26c4cf3`，逐台 1101 → 2001 → 3001（原生面无鉴权；仅 GET `/history/{pid}`，未发任何 POST，未碰 `/comfy/history` 门面面）。

| 端口 | HTTP 状态 | 响应体 | 结论 |
|---|---|---|---|
| 1101 | 200 | `{}`（2 字节） | 未命中（原生面未知 prompt_id 形制＝空对象） |
| 2001 | 200 | `{}`（2 字节） | 未命中 |
| **3001** | **200** | **5,791 字节，sha256 `46533cf12282d7f8f187e6cf6250157b80e490ee6e4b640f69f443cd7eaeb5f1`** | **命中** |

### 4.1 3001 原生 entry 结构化摘录

- entry 键：`prompt`、`outputs`、`status`、`meta`；`outputs={}`；`meta={}`。
- `status`：`status_str="error"`，`completed=false`，`messages` 共 3 帧（逐帧原文见 §4.2）。
- `prompt` 五元 list：
  - `[0]`：`0`
  - `[1]`：`bf1e70a0-ea72-470a-8500-25ebf26c4cf3`（与请求键一致）
  - `[2]`：图谱节点 4 枚（**非 N1 14 节点**——此为 V 段子图，非全图；节点清单逐枚见 §4.2）：
    - `454`：`VAELoader`，`vae_name=qwen_image_2.1_vae_bf16.safetensors`
    - `457`：`VAEDecode`，`samples=["9002", 0]`，`vae=["454", 0]`
    - `461`：`HjhSaveImage`，`images=["457", 0]`，`filename_prefix="image/Qwen_image_2.1"`，`format="png"`，`quality=1.0`，`need_hdr=false`，`keep_alpha=true`，`replace_white=false`，`hdr_mapping="linear"`，`suffix_quality=false`，`META=true`
    - `9002`：`LoadLatent`，`latent="facade_178aaa75e56f_ab_00001_.latent"`，`_meta.title="B: load latent cache"`
  - `[3]`：`{"client_id": "facade-bridge-V", "create_time": 1798535459933}`（= 2026-12-29T09:10:59.933Z；`client_id` 后缀 `-V` 与账本 `leg: ["V", 3001]` 互相印证）
  - `[4]`：`["461"]`（输出节点）
- `status.messages` 时序：`execution_start` 1798535459936（09:10:59.936Z）→ `execution_cached` 1798535459978（`nodes: []`，零缓存命中）→ `execution_error` 1798535472812（09:11:12.812Z）。
- `execution_error` 帧：`node_id="461"`，`node_type="HjhSaveImage"`，`executed=["454", "9002", "457"]`（三前驱节点已执行完成），`exception_type="RuntimeError"`，`current_outputs=["461", "454", "9002", "457"]`，`current_inputs` 含 12 键（含 `images` 张量转储与 `prompt` 全图字符串化）。

### 4.2 3001 原生 entry 全量 `status.messages` 逐帧原文 + prompt 五元（不截断、不改写）

原始响应字节逐字转存（同源暂存件 `.scratch/issue12-failed-forensics-20261230/history-3001-raw.json`，5,791 字节，sha256 同上）。以下为响应体全文原样（JSON 转义按原生字节保留）：

```json
{"bf1e70a0-ea72-470a-8500-25ebf26c4cf3": {"prompt": [0, "bf1e70a0-ea72-470a-8500-25ebf26c4cf3", {"454": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_2.1_vae_bf16.safetensors"}}, "457": {"class_type": "VAEDecode", "inputs": {"samples": ["9002", 0], "vae": ["454", 0]}}, "461": {"class_type": "HjhSaveImage", "inputs": {"images": ["457", 0], "filename_prefix": "image/Qwen_image_2.1", "format": "png", "quality": 1.0, "need_hdr": false, "keep_alpha": true, "replace_white": false, "hdr_mapping": "linear", "suffix_quality": false, "META": true}}, "9002": {"class_type": "LoadLatent", "inputs": {"latent": "facade_178aaa75e56f_ab_00001_.latent"}, "_meta": {"title": "B: load latent cache"}}}, {"client_id": "facade-bridge-V", "create_time": 1798535459933}, ["461"]], "outputs": {}, "status": {"status_str": "error", "completed": false, "messages": [["execution_start", {"prompt_id": "bf1e70a0-ea72-470a-8500-25ebf26c4cf3", "timestamp": 1798535459936}], ["execution_cached", {"nodes": [], "prompt_id": "bf1e70a0-ea72-470a-8500-25ebf26c4cf3", "timestamp": 1798535459978}], ["execution_error", {"prompt_id": "bf1e70a0-ea72-470a-8500-25ebf26c4cf3", "node_id": "461", "node_type": "HjhSaveImage", "executed": ["454", "9002", "457"], "exception_message": "[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c | Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)\n", "exception_type": "RuntimeError", "traceback": ["  File \"C:\\Work\\ComfyUI-cu130\\ComfyUI\\execution.py\", line 571, in execute\n    output_data, output_ui, has_subgraph, has_pending_tasks = await get_output_data(prompt_id, unique_id, obj, input_data_all, execution_block_cb=execution_block_cb, pre_execute_cb=pre_execute_cb, v3_data=v3_data)\n                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n", "  File \"C:\\Work\\ComfyUI-cu130\\ComfyUI\\execution.py\", line 354, in get_output_data\n    return_values = await _async_map_node_over_list(prompt_id, unique_id, obj, input_data_all, obj.FUNCTION, allow_interrupt=True, execution_block_cb=execution_block_cb, pre_execute_cb=pre_execute_cb, v3_data=v3_data)\n                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n", "  File \"C:\\Work\\ComfyUI-cu130\\ComfyUI\\execution.py\", line 328, in _async_map_node_over_list\n    await process_inputs(input_dict, i)\n", "  File \"C:\\Work\\ComfyUI-cu130\\ComfyUI\\execution.py\", line 316, in process_inputs\n    result = f(**inputs)\n", "  File \"C:\\Work\\ComfyUI-cu130\\ComfyUI\\custom_nodes\\ComfyUI_Hjh_nodes\\io_nodes.py\", line 1653, in save_image\n    raise RuntimeError(error_detail) from e\n"], "current_inputs": {"images": ["tensor([[[[0.9707, 0.9707, 0.9883, 1.0000],\n          [0.9824, 0.9980, 0.9805, 1.0000],\n          [0.9844, 0.9980, 0.9863, 1.0000],\n          ...,\n          [0.9902, 0.9863, 0.9883, 1.0000],\n          [1.0000, 0.9941, 0.9980, 1.0000],\n          [0.9980, 1.0000, 1.0000, 1.0000]],\n\n         [[0.9746, 0.9902, 1.0000, 1.0000],\n          [0.9883, 1.0000, 1.0000, 1.0000],\n          [0.9863, 0.9980, 1.0000, 1.0000],\n          ...,\n          [0.9863, 0.9883, 1.0000, 1.0000],\n          [0.9902, 0.9941, 1.0000, 1.0000],\n          [1.0000, 0.9980, 1.0000, 1.0000]],\n\n         [[0.9824, 0.9922, 0.9941, 1.0000],\n          [0.9941, 1.0000, 1.0000, 1.0000],\n          [0.9961, 0.9980, 0.9961, 1.0000],\n          ...,\n          [0.9941, 0.9941, 0.9922, 1.0000],\n          [0.9941, 1.0000, 0.9941, 1.0000],\n          [0.9961, 0.9980, 1.0000, 1.0000]],\n\n         ...,\n\n         [[0.9883, 0.9980, 0.9902, 1.0000],\n          [0.9863, 0.9980, 0.9941, 1.0000],\n          [0.9863, 0.9980, 0.9922, 1.0000],\n          ...,\n          [1.0000, 1.0000, 0.9961, 1.0000],\n          [0.9961, 1.0000, 0.9941, 1.0000],\n          [0.9980, 1.0000, 0.9980, 1.0000]],\n\n         [[0.9785, 0.9746, 0.9824, 1.0000],\n          [0.9902, 0.9980, 0.9980, 1.0000],\n          [0.9961, 0.9941, 1.0000, 1.0000],\n          ...,\n          [1.0000, 0.9980, 1.0000, 1.0000],\n          [1.0000, 1.0000, 1.0000, 1.0000],\n          [1.0000, 0.9902, 1.0000, 1.0000]],\n\n         [[1.0000, 0.9922, 0.9922, 1.0000],\n          [1.0000, 1.0000, 0.9980, 1.0000],\n          [0.9941, 0.9980, 1.0000, 1.0000],\n          ...,\n          [1.0000, 1.0000, 1.0000, 1.0000],\n          [1.0000, 1.0000, 1.0000, 1.0000],\n          [1.0000, 1.0000, 1.0000, 1.0000]]]])"], "filename_prefix": ["image/Qwen_image_2.1"], "format": ["png"], "quality": [1.0], "need_hdr": [false], "keep_alpha": [true], "replace_white": [false], "hdr_mapping": ["linear"], "suffix_quality": [false], "META": [true], "prompt": ["{'454': {'class_type': 'VAELoader', 'inputs': {'vae_name': 'qwen_image_2.1_vae_bf16.safetensors'}}, '457': {'class_type': 'VAEDecode', 'inputs': {'samples': ['9002', 0], 'vae': ['454', 0]}}, '461': {'class_type': 'HjhSaveImage', 'inputs': {'images': ['457', 0], 'filename_prefix': 'image/Qwen_image_2.1', 'format': 'png', 'quality': 1.0, 'need_hdr': False, 'keep_alpha': True, 'replace_white': False, 'hdr_mapping': 'linear', 'suffix_quality': False, 'META': True}}, '9002': {'class_type': 'LoadLatent', 'inputs': {'latent': 'facade_178aaa75e56f_ab_00001_.latent'}, '_meta': {'title': 'B: load latent cache'}, 'is_changed': ['fc1270f564085447d7448c714af5560680cf8438a9f39e0ae10d0889444f925d']}}"], "extra_pnginfo": [null]}, "current_outputs": ["461", "454", "9002", "457"], "timestamp": 1798535472812}]]}, "meta": {}}}
```

> 帧 3 `execution_error` 的 `exception_message` 全文（从上段 JSON 原生转义还原）：`[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c | Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)\n`。`traceback` 末帧：`File "C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI_Hjh_nodes/io_nodes.py", line 1653, in save_image` → `raise RuntimeError(error_detail) from e`。

---

## ⑤ 8080 门面 history 只读核（可选，低成本）

端点：`GET http://127.0.0.1:8080/comfy/history/178aaa75e56f4a0285249aa143d7550d`（零凭据，只读）。

结果：**HTTP 401**，响应体原文：`{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`。按派单纪律如实登记**未验**（门面顶闸先于路由，未猜 key、未反复探测）；是否仍在册 `JOBS` 未能以此面核实——但 §② 已证 8080 未重启、§④ 已取到全量帧，本项非承重。`close.error` 截断原文已在 N2/N3 帖内（与 §③ 行 2 `error_head` 同源形制），本取证以账本行 2 原文替代复核。

---

## ⑥ 结论：异常节点 / 异常文本 / 段归因

| 取证问 | 状态 | 取值 |
|---|---|---|
| 异常节点 | **已取到** | `node_id="461"`，`node_type="HjhSaveImage"`（3001 原生帧；账本行 2 同值） |
| 异常文本 | **已取到（全量）** | `exception_type="RuntimeError"`；`exception_message` 全文：`[HjhSaveImage] B=1, H=1024, W=1024, C=4, fmt=png, hash=6e412ad68deda44c \| Save failed: filename part of filename_prefix cannot contain '.' (reserved for extension)`（账本行 1 `error_head` 与 3001 原生帧逐字一致；账本行 2 截断版为其前 15 字符子串） |
| 段归因 | **已取到** | **V 段、3001 宿主**（账本行 1 `leg: ["V", 3001]`；3001 直连命中；`client_id="facade-bridge-V"` 三面互证） |
| 断点性质 | 已取到 | 节点 461 保存面：`filename_prefix="image/Qwen_image_2.1"` 的文件名部分含 `.`（`Qwen_image_2.1`），被 HjhSaveImage 存盘校验拒绝（`io_nodes.py:1653` 抛 `RuntimeError`）。非权重加载/非节点包缺失/非超时——前驱节点 454/9002/457 均已执行完成（`executed` 三枚齐全），败在 V 段末端存盘节点 |
| N2 三问①（全量 `status.messages`） | **可给值** | 3001 原生 entry 3 帧全量已落盘（§4.2）；门面 `GET /comfy/history/{pid}` 无 `messages` 字段的前提仍须订正（对策件 §4.2） |
| v6 起草三问①姿势 | **可给值，非只写受领姿势** | 异常节点与异常文本均已取到且双面（账本 + 原生 history）互证，起草席可给值；但须注明：取全量走段宿主直连原生面，门面 history 恒无 `messages` |

**未核清单**（如实登记，不以推测填补）：

1. 8080 进程内 `JOBS` entry 是否仍在册——401 顶闸未验（§⑤）；不影响本轮结论（§④ 已取全量帧）。
2. 段宿主 console 日志落位——未查（派单第 4 项前置「2、3 均未命中」不成立，账本与直连 history 双双命中，跳过；日志面非承重）。
3. `bf1e70a0-…` 之外的其他段腿（T/D）本发是否提交过——账本仅此一 prompt_id 两行、3001 图谱仅含 V 段 4 节点；其他段的 host prompt_id 与成败未在本轮核查范围（派单仅取证 `bf1e70a0-…`）。
4. 提交时点（09:10:51Z）`split_switch` 值——未核（对策件 §⑧-5 遗留）；本轮结论不依赖该值：V 段已实际分段执行（`leg` 与 `client_id` 双证）。
5. 8080 进程 `GATEWAY_WORK` 注入值——未直接读进程环境；账本落位以文件实证定（§1.1），不依赖注入值猜测。
6. `filename_prefix` 含 `.` 的来源（图谱生成侧如何给出 `image/Qwen_image_2.1`）——超出本取证射程，未查；本件只定异常节点/文本/段。

**纪律复核**：全程零 POST、零进程操作、零 git 写、零 GitHub 写；唯一写面为本证据件与 `.scratch` 原始字节暂存件；全文零明文 key/token（`fp` 键缺位如实登记，未以任何凭据面值替代）。

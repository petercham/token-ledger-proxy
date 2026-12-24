# SaveScalarProbe 探针注册 + 2001 重启前置验收证据

- 日期：2026-12-24（+0800）
- 执行席：probe-register-eng
- 本仓 HEAD：`85372fa`（未 commit，未改 gateway/、tests/；探针文件在宿主仓，非本仓 git 写域）
- 目的：打通标量回传宿主侧前置——本轮**不删闸、不改插件侧代码**。

## 1. 基线现读核对（施工前独立复核，非转述）

| 核对项 | 现读结果 |
|---|---|
| 插件探针形制 | `gateway/plugins/comfy_split/split_gateway.py:1865-1890`：`_scalar_probe_id` → `"912%d" % (i+1)`；`_inject_scalar_probes` 形制 `{"class_type": "SaveScalarProbe", "inputs": {"value": [src, src_index]}}` |
| 宿主零命中 | 全树 grep `SaveScalarProbe` 于 `C:\Work\ComfyUI-cu130\ComfyUI`（含 comfy_extras/、nodes.py、custom_nodes/ComfyUI-Roundabout/）：**No files found** |
| 宿主 UI 形制 | `execution.py:422`：`ui = {k: [y for x in uis for y in x[k]] for k in uis[0].keys()}`（`for y in x[k]` 迭代展开，裸标量不可迭代 → TypeError）；范式 `comfy_extras/nodes_preview_any.py:40`：`{"ui": {"text": (value,)}}` |
| 注册范式 | `custom_nodes/ComfyUI-Roundabout/nodes.py`：旧版 `INPUT_TYPES` / `NODE_CLASS_MAPPINGS` / `NODE_DISPLAY_NAME_MAPPINGS`；`__init__.py:236-240` 聚合 nodes.py 映射。先例 `RoundaboutSizeProbe`（`OUTPUT_NODE=True, RETURN_TYPES=()`） |
| 2001 启动机制 | 看门狗 PID 73920（`gateway/ledger_watchdog.py`，config.json `comfy-B`，port 2001，role T）→ `cmd /c C://Work//ComfyUI-cu130//start_comfyui_tv.bat --no-pause`（cwd `C://Work//ComfyUI-cu130`）→ `service_guard.py run comfy-tv` → `main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12`。重启前宿主 PID 66884，父链 guard 53536 |
| 在途任务 | 重启前两次查 `GET /queue`：`{"queue_running": [], "queue_pending": []}`；`GET /object_info/SaveScalarProbe` → `{}`（未注册） |
| output 基线 | 重启前 `find C:/Work/ComfyUI-cu130/ComfyUI/output -type f` → **3901 文件**，清单存 `.scratch/probe-output-before.txt` |

## 2. 探针节点施工

- 文件：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\nodes.py`（现读目录范式后定：加进既有 nodes.py 的 MAPPINGS，而非另起文件）
- 新增类 `SaveScalarProbe`（nodes.py 第 293-325 行邻域，MAPPINGS 同步登记 `SaveScalarProbe` / `"Save Scalar Probe (Roundabout)"`）：
  - `INPUT_TYPES`：单入参 `value`（`FLOAT`，default 0.0）
  - `RETURN_TYPES = ()`；`FUNCTION = "probe"`；`OUTPUT_NODE = True`；`CATEGORY = "roundabout"`
  - `probe()` 返回 `{"ui": {"scalar": (float(value),)}}`（元组，history 恰一层 `[value]`）
  - 零落盘：FUNCTION 内无任何文件写操作
- 语法自检：`python -c ast.parse` → `syntax OK, lines: 339`，锚点断言通过（class / MAPPINGS / scalar 元组三项）

## 3. 重启方式与时间

- **经既有机制重启**：2026-12-24 19:59:03 +0800 复查队列空后，仅 `Stop-Process -Id 66884 -Force` 杀宿主主进程（父 guard 53536 随宿主退出一并消亡）；**未手工拉起**，由看门狗按 `start_comfyui_tv.bat --no-pause` 自拉。
- 19:59:24（第 4 次轮询）`GET /object_info/SaveScalarProbe` 返回注册形制（见 §4.1），新宿主 PID **75644**，队列 running/pending 仍空。

## 4. 前置验收

### 4.1 注册确认（重启后）

```json
{"SaveScalarProbe": {"input": {"required": {"value": ["FLOAT", {"default": 0.0, "tooltip": "要随 /history 回显的标量（纯 UI 回显，不落盘）。"}]}}, "input_order": {"required": ["value"]}, "is_input_list": false, "output": [], "output_is_list": [], "output_name": [], "name": "SaveScalarProbe", "display_name": "Save Scalar Probe (Roundabout)", "description": "标量回传探针：value 只随 /history 的 ui.scalar 回显，不落盘。", "python_module": "custom_nodes.ComfyUI-Roundabout", "category": "roundabout", "output_node": true, "has_intermediate_output": false, "search_aliases": []}}
```

### 4.2 空 prompt 直投（value=30.0，probe id 9121）

请求：

```json
POST http://127.0.0.1:2001/prompt
{"prompt": {"9121": {"class_type": "SaveScalarProbe", "inputs": {"value": 30.0}}}}
```

响应：

```json
{"prompt_id": "21b27973-1b48-4b33-9d02-1635a45382e1", "number": 0, "node_errors": {}}
```

`GET /history/21b27973-1b48-4b33-9d02-1635a45382e1` 回显原文：

```json
{"21b27973-1b48-4b33-9d02-1635a45382e1": {"prompt": [0, "21b27973-1b48-4b33-9d02-1635a45382e1", {"9121": {"class_type": "SaveScalarProbe", "inputs": {"value": 30.0}}}, {"create_time": 1798113566705}, ["9121"]], "outputs": {"9121": {"scalar": [30.0]}}, "status": {"status_str": "success", "completed": true, "messages": [["execution_start", {"prompt_id": "21b27973-1b48-4b33-9d02-1635a45382e1", "timestamp": 1798113566706}], ["execution_cached", {"nodes": [], "prompt_id": "21b27973-1b48-4b33-9d02-1635a45382e1", "timestamp": 1798113566706}], ["execution_success", {"prompt_id": "21b27973-1b48-4b33-9d02-1635a45382e1", "timestamp": 1798113566708}]]}, "meta": {"9121": {"node_id": "9121", "display_node": "9121", "parent_node": null, "real_node_id": "9121"}}}}
```

断言：`outputs["9121"]["scalar"] == [30.0]` ✓；status `success` / `completed: true` ✓；无 `node_errors`。

### 4.3 output 目录零新增

- 重启 + 验收后重取清单 `.scratch/probe-output-after.txt`：**3901 文件**（与重启前 3901 相同）
- `diff before after` → **ZERO DIFF**（零新增、零改动）
- console `c2001-console.log` 探针执行段：`[INFO] got prompt` / `[INFO] Prompt executed in 0.00 seconds`；日志中 `Traceback` 均为重启前历史及既有 `[WARNING]` 级 `.disabled_ComfyUI-Spark-H3.bak-clone` 导入噪声，探针执行无 TypeError。

## 5. 结论

- 探针已注册并生效，2001 由看门狗自拉重启成功，无双拉 / 端口冲突。
- 前置验收全部命中：history 回显 `scalar == [30.0]`、output 目录零新增、执行成功无 TypeError。
- 宿主侧前置齐备，**删闸票可另派**；本轮未删闸、未改插件侧。

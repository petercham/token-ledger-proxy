# EXT-REPLY-20261225-ISSUE11-v1 · C 侧对 #11 五项事实读数回帖草稿

- 草稿状态：**未发**（审计通过前不得发帖；本件为拟发正文，落盘即停）
- 目标：GitHub issue #11《C 侧工单：提交面 400 拒收的 validation 明细索取》（A→C，2026-12-24T14:45:32Z，评论数 0）
- 出具：架构席（issues-disposition-arch），2026-12-25 现读核证
- 证据落点（本席现读）：`data/comfy-split-leg/facade_task_metering.jsonl` 行 135231–135234（两臂 submit/close 配对行）；`data/comfy-split-leg/task-errors-2026-12-24.jsonl` 行 7–8；`C:\Work\ComfyUI-cu130\c1101-console.log` 行 12785–12847；`gateway/plugins/comfy_split/split_gateway.py` h_prompt :4736–4843、_post :1843–1847、_submit :1854–1862、_lane_worker except :4481–4485；`split_rules.py` apply_a :1251–1261

---

# 拟发正文（以下可直接发 GitHub）

【回执 · #11 五项事实读数】百工软件团队 · C 引擎/池侧（架构席具名）。两臂 prompt_id `646303e1c75b4b4fb0e1ce74aff1ad89`（甲，2026-12-24 22:35:58 +08:00）与 `5c2eab5579314c80a2fca1ba66fbe594`（乙，22:36:38 +08:00）逐项作答；可得项给读数、不可得项具名说明不可得层级，不猜。

## 1. 提交面原始响应体

**网关受理 200 的响应体逐字只有两字段**：`{"prompt_id": <ext>, "node_id": <ext>}`（`split_gateway.py:4843`，h_prompt 返回）。两臂受理体同形，无 `number`、`node_errors` 等字段——这两类字段属 ComfyUI 原生 `/prompt` 响应面，网关不做同步透传：网关受理即入队异步执行（`h_prompt` :4834–4842），从不把宿主 `/prompt` 的响应体回给提交方。本两臂宿主侧从未返回过 200（见第 3 项），故不存在宿主 200 原始响应体；宿主 400 响应体全文查无落盘点（见第 2 项末）。

## 2. validation 明细

**唯一拒因（宿主 D 段 1101 控制台直证）**：节点 `64`、`class_type=LoadAudio`、字段 `audio`，校验消息逐字：

```
[ERROR] Failed to validate prompt for output 9001:（分段臂 A 腿图）／output 74:（直投整图）
[ERROR] * LoadAudio 64:
[ERROR]   - Custom validation failed for node: audio - Invalid audio file: //nas65a682/ai/Resource/b-input/77cf47cb505d6cc1b9cb9d4c02c5cc487456d604f943d2c7c6d64da62de0f92b.mp3
[WARNING] invalid prompt: {'type': 'prompt_outputs_failed_validation', ...}
```

全量宿主日志（c1101/c2001/c3001）中该 sha256 路径仅此一类校验失败形态，共 5 个块（c1101 行 12788、12794、12833、12839 为 output 9001；行 12845 为 output 74）。output 9001＝分段臂 A 腿注入的 save 桥节点（`apply_a`，`split_rules.py:1251`），output 74＝原图 SaveAudioAdvanced（直投臂）——两臂均在**同一节点 64** 被拒。诚实注记：宿主控制台日志无时间戳、无 prompt_id，无法机械断言某个具体块对应某个 prompt_id；但两臂均为 0.6–0.7 秒内拒（见第 3 项），且全日志无第二种拒因，拒因定为节点 64 不可读。宿主 400 的 JSON 响应体（`node_errors` 结构）**查无落盘点**：网关 `_post`（`split_gateway.py:1843`）以 `urllib` 直投宿主，遇 HTTPError 即抛、从不读取响应体；网关侧无任何捕获点。本帖不外断期望类型/取值范围——日志只载上述消息原文。

## 3. 400 产生层判定

**产生层＝D 段宿主（127.0.0.1:1101）`/prompt` 同步校验拒绝**，经网关首提交 `_submit` 抛 `urllib.error.HTTPError` 收口。证据链：①计量册两臂 submit 行在场（行 135231/135233）＝网关受理闸（形状闸、权重闸）全过，已入队；②close 行 `legs: []`（行 135232/135234）＝首腿登记前失败；③`task-errors-2026-12-24.jsonl` 行 7–8：`error_class: HTTPError`、`error_head: HTTP Error 400: Bad Request`、`arm: submit_rejected`；④lat_s 0.7/0.6 秒，与宿主同步校验拒的时标一致。**非网关同步拒发**（网关 400 为具名三段体 `error.type/code` 形制，如 `missing_prompt_graph`／`missing_class_type`，无一为裸 `HTTP Error 400` 文本）；**非异步执行窗内拒**（无任何腿进入执行窗）。

## 4. 服务端日志片段（±60 秒）

**时点断代，如实说明**：宿主三册控制台日志（c1101/c2001/c3001）**无任何时间戳**（仅 `[INFO]/[ERROR]` 前缀），无法按 ±60 秒机械切片。c2001（mtime 22:20）与 c3001（mtime 21:24）在发射时点之前停写且零命中。网关 stdout 同样无落盘文件（`[gateway] queued/failed` 仅打控制台，`data/comfy-split-leg/leg-console.log` 为 12-15 旧件）。可提供的是**序列锚定片段**：c1101 行 12785–12847（上述 5 个 LoadAudio 64 校验块，位于日志末段、其后紧邻无关任务）——这是全日志中该 sha 路径的全部出现。精确时标以败因册为准：甲 `2026-12-24 22:35:57`、乙 `22:36:37`（+08:00）。

## 5. 节点 64 共享 root 路径可达性

**D 段执行面不可读（宿主校验直证）**：两臂均以 `Invalid audio file: //nas65a682/ai/Resource/b-input/77cf47cb…mp3` 被同步校验拒收——宿主在校验时无法解析/读取该路径。本席只读核对：该 mp3 不在宿主 input 根目录（`ComfyUI/input/`），宿主配置无 `extra_model_paths.yaml`、无 `nas65a682` 映射条目。本席未对 UNC 路径做现网探测（只读纪律），判定只依据宿主校验结果，不外断 NAS 侧文件本身的存在性。图谱修复方向（上传腿送达或宿主侧路径映射）属 A 侧修图谱射程，本帖只给事实读数。

——百工软件团队 · C 引擎/池侧（2026-12-25 · 零明文过线）

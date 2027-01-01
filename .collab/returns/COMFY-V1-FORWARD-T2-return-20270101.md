# 部署验收回流件：TK-DEPLOY-COMFY-V1-FORWARD-20270101-1

- 日期：2027-01-01（本地）
- 执行席：comfy-v1-forward-t2（工程席）
- 结论：**V-1～V-5 全过**。票 1 已入链 `fe419d6` 的 `/comfy/v1/*` 转发腿换件到运行中的 8080 后，经 8080 真机实跑全部判据通过，产物 `YuE2_cover_00005.flac`（序号 5）。未改任何代码/测试/注册表/工作流/权重，未 git commit/push。key 仅在内存从本仓 `config.json` 的 `direct_key_files[0]` 取用，本回流件与全部探针件只记「带 key/无 key」与状态码，零 key 值落盘。

## 一、换件过程（单杀 8080 + 看门狗自拉 + 宿主零触）

### 1.1 杀前现读确认（2027-01-01 21:15 前）

- HEAD 在链：`fe419d6 feat(comfy): /comfy/v1/* 能力面转发腿（TK-FEAT-COMFY-V1-FORWARD-20270101-1）` 为当前 HEAD。
- 8080 在岗：`netstat -ano` 监听 PID **6936**（`gateway/collector_proxy.py --config config.json`，启动于 2026/12/31 08:38:25）；`GET http://127.0.0.1:8080/health` → **200**。
- 看门狗在岗：进程在场——`ledger_watchdog.py` PID 63724 与 110844 双进程在岗（43176 bind 探针现读未响应，以进程在场为准，方法如实登记）。
- 1101 在岗：`GET http://127.0.0.1:1101/health` → **200**；2001/3001 亦 LISTENING（PID 90648 / 71884），全程未触。

### 1.2 杀后恢复

- 21:15:36 仅杀 8080 监听 PID 6936（`Stop-Process -Id 6936 -Force`；段宿主 1101/2001/3001 一律不杀、不手拉，**未人工拉起**任何进程——无 `start-proxy.bat`/`start.bat` 手动启动、无 Popen 拉起）。
- 恢复轮询（间隔 5s，上限 3 分钟）：首个轮询 **21:15:56** 即 `GET /health` → **200**，带 key `GET /comfy/status` → **200**，恢复判据命中（恢复耗时 ≤20s）。新 8080 监听 PID **74364**（看门狗自拉）。
- 新代码生效确认：带 key `GET /comfy/v1/models` → **200**（旧代码恒 404 `route_not_registered`，见前票实证），转发腿已装载。

## 二、V-1～V-5 逐项结果

探针与结果件落 `.scratch/comfy-v1-forward-20270101/`（`phase1_recover_v1_v2.py`、`phase2_v3_v4.py`、`phase3_v5.py` 及 `recovery.json`/`v1.json`/`v2_request.json`/`v2_submit.json`/`v2_polls.json`/`v2_final.json`/`v3.json`/`v4.json`/`v5_probes.json`）。

### V-1 鉴权面 ✅

| 请求 | 状态码 | 关键响应要点 |
|---|---|---|
| 无 key `GET /comfy/v1/models` | **401** | `authentication_error`：missing or wrong API key |
| 带 key `GET /comfy/v1/models` | **200** | `data` 含 `yue2-cover`（共 45 枚 id） |
| 带 key `GET /comfy/v1/models/yue2-cover` | **200** | `id: yue2-cover` |

### V-2 异步提交 ✅

- 带 key `POST http://127.0.0.1:8080/comfy/v1/audio/music`，`background:"pending"`；参数：model `yue2-cover`；prompt 沿用 RUN4 中性欢快风格全文；lyrics 逐字沿用 RUN4（`.scratch/yue2-cover-run4/request.json` 现读：`[Verse]` 中文 8 行 + 两个 `[Chorus]` 各 4 句英文，段间空行）；`reference_audio` `"yue2_reference_song.flac"`；`max_duration` 360；`seed` **20270104**；`mode` `melody`；`response_format` `url`。
- 提交回包：**200**，`{id: c1db9fd47b714d80bc6a3f70a1604d65, object: image_generation.task, status: pending, created_at: 1798809356}`。
- 轮询 `GET /comfy/v1/audio/tasks/{id}`（经 8080，间隔 15s ≥10s）：21:16:11 `in_progress` → 21:16:26 **`completed`**（约 30s 完成，远低于 30 分钟上限）。
- 完成回包产物：`data[0].url = http://127.0.0.1:1101/view?filename=YuE2_cover_00005.flac&subfolder=audio&type=output`。

### V-3 history 逐字 ✅

- 全量 `GET http://127.0.0.1:1101/history` → **200**（351,162 字节）；按完成回包产物文件名 `YuE2_cover_00005.flac` 在 entries 序列化文本中定位 prompt_id 键：**9a7738bf-95bd-4750-9923-452a14eb1754**（未从任务回包取 prompt_id——回包无此字段）。
- 该 entry `prompt[2]` 渲染图节点 **25**（`class_type: YuE2GenerateMusic`）`inputs.lyrics` 与提交体 lyrics **逐字一致**（两侧长度均 539 字节）；节点 34 `seed: 20270104` 与提交一致；`status.status_str == "success"`（`completed: true`，execution_start 1798809356439 → execution_success 1798809375680）。

### V-4 产物字节 ✅

- **前置断言**：完成回包 `data[].url` 形制为 `/view?filename=...&subfolder=...&type=...`（非 `/v1/audio/files/{name}`）→ 通过，进入双取比对。
- 双取：`GET /comfy/view?filename=YuE2_cover_00005.flac&subfolder=audio&type=output`（带 key）→ **200**，9,916,761 字节；直连 `GET 1101/view?...`（同三参）→ **200**，9,916,761 字节。**sha256 恒等**：`b592f30b70ea069af466aba6aff4d0c8aca2e4bd195c11fa79005bd4b39c448e`。
- ffprobe（经 8080 取回件）：rc 0，可解码——codec `flac`，48000 Hz，双声道，时长 **89.88s**（> 0）。

### V-5 零扰回归 ✅（含一枚 HEAD 既存红格如实登记）

- 带 key `GET /comfy/status` → **200**；带 key `GET /comfy/queue` → **200**。
- 探活级空体请求（不触发真实生成）：`POST /comfy/generate`（带 key，空体 `{}`）→ **400** `shape_error`（`bad_generate_body`）；`POST /comfy/prompt`（带 key，空体 `{}`）→ **400** `shape_error`（`missing_prompt_graph`）。
- 自测册（解释器 `C:/ProgramData/anaconda3/python.exe`——系统 `python` 缺 aiohttp，改用 8080 在岗同款解释器）：

| 册 | 结果 |
|---|---|
| `tests/selftest_termdom_rename.py` | **235 passed, 0 failed** |
| `tests/selftest_comfy_split_parity.py` | **93 passed, 1 failed** —— 唯一红格 `P1 blob pin mmd_weights.yaml`（got 06aaf057/5d8edca4） |

- **parity 红格定性（显式区分）**：`mmd_weights.yaml` blob 钉为 HEAD 既存过期红（票 1 QA 已定谳），与本票转发腿无关；本票未修复、未计入转发腿缺陷。`git status` 确认本席零代码/测试/注册表改动。

## 三、产物信息

- 产物：`YuE2_cover_00005.flac`，序号 **00005**（RUN4 为 00004，顺延命中）。
- 落盘路径：`C:/Work/ComfyUI-cu130/ComfyUI/output/audio/YuE2_cover_00005.flac`（9,916,761 字节）。
- 双取校验件落 `.scratch/comfy-v1-forward-20270101/YuE2_cover_00005_via8080.flac` 与 `..._via1101.flac`（sha256 恒等）。

## 四、异常与处置

- 无判据异常。两处执行层备注如实登记：
  1. 杀 8080 时 Git Bash 内 `taskkill /PID` 被路径转义误拒，改用 PowerShell `Stop-Process` 完成单杀——仅杀 8080 PID 6936，纪律未变。
  2. 看门狗 43176 bind 探针现读未响应（`curl` rc 7），以 `ledger_watchdog.py` 进程在场（PID 63724/110844）作为看门狗在岗证据；看门狗实际自拉恢复 ≤20s 印证在岗。
  3. 系统 `python` 缺 aiohttp 致自测首跑 `ModuleNotFoundError`，改用 anaconda 解释器重跑全绿/红格如上——非代码问题。
- 段宿主 1101/2001/3001 全程零触；未改任何代码/测试/注册表/工作流/权重；未 git commit/push。

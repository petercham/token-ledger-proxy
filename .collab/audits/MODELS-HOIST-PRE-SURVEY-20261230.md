# 票 2 前置只读实读报告 — MODELS-HOIST 预查

- 票号：TK-STRUCT-MODELS-HOIST-20261230-1（拆票 v2.1 L142-197）
- 性质：只读实读（不停服务、不搬文件、不改配置、不提交）。本席 software-team-engineer，实读日期 2026-12-30。
- 方法：全部现读；config.json 只提取 guard_services / guard_entries 的 name/port/enabled/launch 键名与结构，未回显 launch 命令全文，未读任何凭据值（key_snapshot_token 等只报键存在性）；未读 `.keys/` 与 `data/` 凭据件；未碰 `plugins/` 与 `gateway/` 内核代码。config.json 为 GB18030 编码（ConvertFrom-Json 直读报错，已按 GB18030→UTF-8 转码后解析，内容未改动）。

## 1. 仓内基线

- HEAD：`89bd4dca1d1e612c0058365757f96635a73da963`
- `git status --porcelain`：共 333 行，均为未跟踪 `??` 文件/目录（含本次新建的报告件与派单件）。过滤 `gateway/models/` 与仓根 `models/`：**无任何条目** —— `gateway/models/` 干净；`models/` 目标目录当前不存在（`Test-Path` = False）。
- `gateway/models`：文件 **563** 个；顶层子目录 **41** 个（派单预估 70 个不符，现读为准 41）；总字节 **512108938830**（≈ 512.1 GB / 477.1 GiB）。
- 逐顶层子目录（名称|文件数|字节；字节=0 的为仅含占位/空目录）：
  - audio_encoders|1|0 · background_removal|3|444473596 · bert-base-uncased|5|440916448 · BiRefNet|1|444473596 · checkpoints|6|28144252923 · clip|1|0 · clip_vision|1|0 · clipseg|9|604734892 · controlnet|8|6291269124 · cosyvoice|20|9747517123 · detection|1|0 · diffusion_models|16|217852244595 · embeddings|290|1029916608 · facexlib|2|109497761 · frame_interpolation|1|0 · geometry_estimation|1|0 · gligen|1|0 · grounding-dino|5|1632057681 · hypernetworks|1|0 · image2text|20|17335894947 · insightface|11|768818926 · ipadapter|1|0 · latent_upscale_models|2|690592672 · loras|31|25892584994 · model_patches|1|0 · optical_flow|1|0 · photomaker|3|1799993138 · rembg|8|931655678 · rmbg|1|0 · sams|2|375042383 · style_models|1|0 · text_encoders|20|163847105407 · TTS|57|16176486959 · ultralytics|2|31072171 · unet|1|0 · upscale_models|3|66857836 · vae|17|17166269043 · vae_approx|3|9791388 · veda|2|275415648 · voices|1|0 · yolo|1|0
- 盘符：`gateway/models` 与仓根同在 C: 卷。C 盘 Free **64.45 GB** / Used 1842.1 GB。⚠ 剩余 64.45 GB ≪ 权重 512.1 GB —— **同卷搬迁若走复制后删源，中间峰值需约 512 GB 额外空间，当前盘不足；窗口内搬迁必须走同卷重命名（rename）而非复制**（或先扩容）。派单未点名此风险，此处明示。

## 2. 哈希盘点可行性

- 总字节 512108938830 > 50 GB 门槛 → 按派单不做全量盘点，改抽大文件实测 sha256 吞吐外推。`.scratch/MODELS-HOIST-before.sha256` **未落盘**（全量未做，理由为门槛规则 + 盘空间，见 §1）。
- 抽样文件：`gateway/models/diffusion_models/drama3_int8experts_bf16.safetensors`，38,696,411,408 字节。
- 实测：SHA256 `E2CB0BD0FEE81B7405F7D1567EB5149AC2D41075E37D87B91A354E88AFAF9F7B`；耗时 **32.777 s**；吞吐 **1125.91 MB/s（1.181 GB/s）**。
- 全量外推（按单文件吞吐线性外推，未含 563 文件的小文件开销）：约 **433.8 s ≈ 7.2 分钟**。实际全量含文件枚举/小文件调度开销应略高于此值，窗口预算建议按 10 分钟量级留余量（此为区间建议，非实测）。
- 结论：窗口内哈希盘点可行（单线程约 7–10 分钟量级）；搬前盘点应安排在停机前先做（不动服务），搬后复核在停机后做。

## 3. 宿主侧 junction 清单

- 宿主根现读确认：`C:\Work\ComfyUI-cu130`（含唯一 ComfyUI 安装 `ComfyUI\` 与三套 python overlay：`py-overlay-sm89-cu130`（1101）、`py-overlay-sm120-cu130`（2001/3001））。无 1001 进程在监听（见 §5）。
- 枚举方式：`Get-ChildItem` 逐项 `Attributes -band ReparsePoint` + `.Target`，只读未改。`ComfyUI\models\` 共 **14** 个顶层子目录，其中指向 `C:\Work\Projects\token-ledger-proxy\gateway\models\<名>` 的 **junction 8 个**，真实目录 6 个。
- junction 清单（宿主 models 相对路径 → 目标，全部 junction 类型、同一宿主安装被 1101/2001/3001 三宿主共用）：
  1. `BiRefNet` → `gateway\models\BiRefNet`
  2. `checkpoints` → `gateway\models\checkpoints`
  3. `diffusion_models` → `gateway\models\diffusion_models`
  4. `embeddings` → `gateway\models\embeddings`
  5. `loras` → `gateway\models\loras`
  6. `text_encoders` → `gateway\models\text_encoders`
  7. `TTS` → `gateway\models\TTS`
  8. `vae` → `gateway\models\vae`
- 真实目录（非 junction，6）：`.cache`、`configs`、`LLM`、`ultralytics`、`veda`、`yolo`。
- 统计：**junction 合计 8 个（单宿主安装共享，3 个进程共用同一份）**；每宿主进程视角均为 8。重指成本：窗口内重建 8 个 junction 即可覆盖三宿主，无逐宿主复制。
- 注意：41 个顶层子目录中仅 8 个经 junction 暴露；其余 33 个（含 `diffusion_models` 之外的大头 `text_encoders` 已在内；`controlnet`、`cosyvoice`、`image2text`、`unet` 等）不经 junction —— 它们只经 `extra_model_paths.yaml` 的 `gateway:` 段以 base_path 方式暴露（见 §4），搬迁后 yaml base_path 改动即覆盖，无需 junction。⚠ `unet` 在 yaml 中为 `diffusion_models` 的第二路径（多行值），搬迁后仍经同一 base_path 命中。

## 4. 宿主侧派生 yaml 清单

- 逐宿主现读定位：三宿主共用同一安装 `C:\Work\ComfyUI-cu130\ComfyUI\extra_model_paths.yaml`（唯一生产 yaml，1269 字节）。另有 `tests\execution\extra_model_paths.yaml`（73 字节，仅 testing 节，无 gateway 引用，与生产无关）。
- 该 yaml 结构：顶层仅一个键 `gateway:`（行 1），`base_path: C:/Work/Projects/token-ledger-proxy/gateway/models`（行 2），其后为 35 个子目录键行（`checkpoints`、`diffusion_models` 多行值含 `unet`、`text_encoders` 多行值含 `clip`、`loras`、`vae`、`clip_vision`、`controlnet`、`embeddings`、`upscale_models`、`latent_upscale_models`、`vae_approx`、`audio_encoders`、`background_removal`、`photomaker`、`hypernetworks`、`gligen`、`style_models`、`model_patches`、`optical_flow`、`geometry_estimation`、`frame_interpolation`、`detection`、`TTS`、`voices`、`veda`、`rmbg`、`ultralytics`、`yolo`、`ipadapter`、`sams`、`image2text`、`birefnet` 多行值、`ViT`、`dlib`、`FaceRestore`、`Rembg`）。
- `gateway:` 段现值：`base_path` 唯一指向 `gateway/models`；无 `is_default` 键（现读无此键）；段内键行总数约 36 行（含 base_path 与多行值续行）。引用 `gateway/models` 的行：**仅行 2 的 `base_path` 一行**（其余子目录键为相对名，经 base_path 解析）。统计：**宿主 yaml 件数 1**（三宿主共用），需改动面 = **1 个文件、1 行 `base_path`**（若窗口内仍保留 junction 8 个，则该行指向新 `models/` 根即可；`is_default` 不存在，无需增删）。
- 附带风险（只读发现，非本次改动）：`gateway:` 段 `birefnet`、`ViT`、`dlib`、`FaceRestore`、`Rembg` 含 `//NAS65A682/...` UNC 路径（与本地搬迁无关）；`extra_model_paths.yaml.example` 为模板，不被加载（不计入）。

## 5. 启动时长证据

- 监听端口现读：1101→PID 81472、2001→PID 100324、3001→PID 89284、8080→PID 105560。**1001 无监听、无进程**（comfy-1001 在 config 中 enabled=0，候岗未起）。
- 进程启动时刻（Win32_Process CreationDate，现读）：
  - 1101：PID 81472，父 PID 97096（同命令行 python，marker 子进程），启动 **2026-12-28 21:47:59**（sm89 overlay，`--port 1101`）。
  - 2001：PID 100324，父 PID 72352，启动 **2026-12-28 21:48:21**（sm120 overlay，`--port 2001`）。
  - 3001：PID 89284，父 PID 40756，启动 **2026-12-28 21:48:42**（sm120 overlay，`--port 3001 --highvram`）。
  - 8080 网关：PID 105560，父为 `cmd.exe /c start-proxy.bat --no-pause`（PID 79460），启动 **2026-12-30 17:01:51**（anaconda python，`gateway\collector_proxy.py --config config.json`）。
  - ⚠ 三宿主连续启动间隔：1101→2001 约 22 s、2001→3001 约 21 s —— 这是拉起节奏间隔，**不是**单宿主从进程启动到就绪的耗时，不能当启动时长用。
- 日志证据（只读）：控制台日志 `c1101-console.log` / `c2001-console.log` / `c3001-console.log`。三者均为**无时间戳前缀的纯 [INFO] 行**（全文件无 `startup time` 行、无 `HH:MM:SS` 前缀行；c3001 无 `[start]` 头行、c1101/c2001 的 `[start]` 头行也无时间戳）。日志中可定位每轮启动的 `[start] pid=...` 头行与最后的 `Starting server` / `To see the GUI go to: http://127.0.0.1:<port>` 就绪行，但**两端均无时钟戳，无法换算秒数**。日志文件 CreationTime 均为 2026-12-15（滚动追加，非本轮启动时刻），LastWriteTime 为各宿主最近一次活动时刻（1101：2026-12-30 18:12:31；2001：2026-12-30 06:20:22；3001：2026-12-30 17:03:18），与启动时刻无关。
- **启动时长结论：未测。** 本次只读未重启任何宿主，无可换算的“进程启动→就绪”秒数证据；日志无时间戳、进程间隔不等同启动耗时，**不编数**。窗口预算建议：按 config 中 guard_entries 的 `grace_s`（1101=600、2001=300、3001=300）与 `wait_timeout_s`（均为 600）留上限余量，实际探活以 `/system_stats` 200 响应为准逐段确认（探活耗时见下）。
- `/system_stats` 只读探活响应耗时（GET only，单次实测）：1101 **38.6 ms**（200，1217 字节）、2001 **25 ms**（200，1219 字节）、3001 **11.3 ms**（200，1250 字节）；8080 `/health` **8.6 ms**（200）。探活本身极快，窗口内逐段探活成本可忽略；成本在宿主进程冷启（未测）。

## 6. 启动脚本

- `config.json` `guard_services`（3 条，只报 name/port/enabled/launch 键名与结构）：
  1. `llm-basalt` / port 8787 / enabled=1 / launch 键名 `[cmd, cwd]`（argc=4）。
  2. `llm-strata` / port 8787 / enabled=0 / launch 键名 `[cmd, cwd]`（argc=4）。
  3. `comfy-1001` / port 1001 / enabled=0 / launch 键名 `[cmd, cwd]`（argc=4）。
- `backend_plugins[0]`（comfy-split-gateway）`guard_entries`（3 条）：
  1. `comfy-A` / port 1101 / enabled=1 / launch 键名 `[cmd, cwd]`（argc=4）。
  2. `comfy-B` / port 2001 / enabled=1 / launch 键名 `[cmd, cwd]`（argc=4）。
  3. `comfy-V6` / port 3001 / enabled=1 / launch 键名 `[cmd, cwd]`（argc=4）。
- 同文件 `proxy_launch` / `engine_launch` 键名均为 `[cmd, cwd]`。凭据相关键名存在性已核（`auth_key_files`、`direct_key_files`、`engine_metrics_key_file`、`key_snapshot_file`、`plugin_agg_key_file`、`key_snapshot_token` 均为存在），值未读取。
- 仓根脚本：`start.bat`（bootstrap + 拉起 `gateway\ledger_watchdog.py` 总控看护）、`start-proxy.bat`（8080 网关入口，注释明示看门狗亦经此脚本重拉，手动启动与看门狗启动同一脚本）、`start-daily-report.bat`、`start.sh`。
- 宿主启动脚本（`C:\Work\ComfyUI-cu130\`）：`start_comfyui.bat`→1101（sm89）、`start_comfyui_tv.bat`→2001（sm120）、`start_comfyui_vae.bat`→3001（sm120）、`start_comfyui_pro5000_dit.bat`→1001（sm120，未启用）。三脚本均经 `stdio_tee`/guard 包装写 `c<port>-console.log`。
- 停/起实际路径结论：8080 由看门狗（`ledger_watchdog.py`）经 `proxy_launch`/`start-proxy.bat` 拉起，手动亦走 `start-proxy.bat`；三宿主由看门狗经 `guard_entries.launch`（对应 `start_comfyui*.bat`）拉起，窗口内“停/起”应走看门狗停用/启用或直接杀进程后重跑对应 `start_comfyui*.bat`（本席未验证看门狗停用接口，未实操）。⚠ 看门狗重拉机制意味着：窗口内若只杀进程不先停用看门狗，`guard_entries` enabled=1 的三宿主可能被看门狗自动重拉，窗口工时需预留此协调动作。

## 未测项清单

1. **宿主冷启动时长（进程启动→`/system_stats` 就绪秒数）**：未测。日志无时间戳、未重启验证；窗口预算只能按 config `grace_s`/`wait_timeout_s` 上限留余量，实际以探活 200 为准。
2. **全量 sha256 清单**：未落盘（>50 GB 门槛规则 + 盘空间不足）。仅抽 1 个 38.7 GB 文件实测吞吐 1.181 GB/s，全量外推约 7.2 分钟（未含小文件开销）。
3. **1001 宿主**：未启动（enabled=0），junction/yaml 共用同一安装已确认，但 1001 自身启动时长与探活未测（无进程）。
4. **看门狗停用/重拉协调**：仅读脚本与 config 结构，未实操验证看门狗停用接口与重拉时序；窗口内“停/起”命令以主理人/看门狗席位现行口径为准。
5. **同卷 rename 搬迁实际耗时**：未测（只读纪律，512 GB rename 预期近乎瞬时但未验证；若改走复制则需 512 GB 峰值空间，当前 C 盘仅剩 64.45 GB，不可行）。
6. **junction 重建与 yaml 改动后的三宿主探活**：属窗口内执行项，本次只读未做。

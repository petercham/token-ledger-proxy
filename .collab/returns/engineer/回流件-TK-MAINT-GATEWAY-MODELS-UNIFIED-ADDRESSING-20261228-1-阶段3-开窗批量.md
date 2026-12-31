# 回流件：TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1 阶段 3（单窗批量 A+B+C）

- 席位：工程师席（gateway-addr-window-eng）
- 阶段：3（一次停机窗口：停机 → 搬迁 → 去重 → 目录处置 → yaml 切换 → 重启枚举验收）
- 日期：2026-12-28
- 回流类型：**完成**

## 一、窗口执行记录

### 1.1 停机前探活（开窗前）

- cu130：1101/2001/3001 均 HTTP 200；三宿主 `/queue` 均 `{"queue_running": [], "queue_pending": []}`（无在飞分段任务，embeddings 搬迁前置满足）。
- 8080 `/health` 200；看门狗双实例在岗（PID 70988、53292）；Basalt LLM 在岗（未动）。
- cu121 / SD-ComfyUI：全量 python 进程审计无对应进程；端口 8188/1001/10002/20002/40002 均 000（O-3 探活登记：无在岗进程）。

### 1.2 enabled 暂停 / 恢复登记（看门狗会拉起宿主）

- 暂停：`config.json` `backend_plugins[].guard_entries` 中 comfy-A（1101）、comfy-B（2001）、comfy-V6（3001）`enabled` 1→0，文本级仅改三行（diff 6 行 `^[<>]`，CRLF 保留，JSON 解析复验通过）。
- 恢复：窗口末三条 `enabled` 0→1，`diff` 与备份基线一致（`config back to baseline`）。

### 1.3 停机

- 仅杀 cu130 三宿主进程链（`main.py --listen 127.0.0.1 --port 1101/2001/3001` + `service_guard.py run comfy` + `stdio_tee.py` 链）。停机后 1101/2001/3001 探活 000，8080 `/health` 持续 200，看门狗未拉起宿主（enabled 暂停生效）。
- **异常登记**：首次 kill 误触 PID 31652（8080 网关进程），看门狗随即拉起新 proxy（PID 52796），8080 `/health` 全程未断（探活 200）。未杀 `ledger_watchdog.py`（70988/53292 全程在岗），未动 Basalt。

### 1.4 搬迁（先拷后删 + 网关侧 sha256 校验）

- 依据阶段 1 dry-run 清单（451 件：A 345 + B 32 + B-SD 74）逐文件拷贝，网关侧大小 + sha256 双校验通过后才删宿主源。分批执行（每批 40 件，安全网批量删除上限）；首批 49 件由初版脚本完成。
- 全量复核：451 件目标全部存在、sha256 与清单逐文件一致（`dst-missing 0 / dst-mismatch 0`）、宿主源零残留。
- 搬迁方式：`migrate_batch.py`（.scratch 临时工作物）读-写流拷贝，非 `Move-Item` 一步到位。

### 1.5 去重（修订 3 收窄口径：同一网关目标 + 同 sha256）

- 仅 1 组：`sams/sam_vit_b_01ec64.pth`（375,042,383 字节，sha256 `ec2df62732614e57411cdcf32a23ffdf28910380d03139ee0f4fcbe91eb8c912`）。保留件：cu130 源搬入 `gateway/models/sams/`；删除件：SD-ComfyUI 源（校验同哈希后删源，`EXISTING-OK`）。
- 25 组重复哈希（含 119 件 cond/facade 同 sha256 组）按不同文件名一律保留，未全局去重。

### 1.6 偏离登记（清单口径偏差，已纠正）

- 阶段 1 清单误把 SD-ComfyUI `models/configs/` 11 个采样 yaml 列入 B-SD 搬迁（票 §2.2 / 设计 §2.6(b) 明文排除保留）。搬迁后发现宿主 configs 空，立即将 11 件从网关 `gateway/models/configs/` 移回宿主原路径（先拷后删 + sha256 校验），宿主三处 configs 均为 11 文件；网关空 `configs/` 目录已删。**网关侧最终未含 configs**，与票面一致。

### 1.7 目录处置与 junction

- junction 闭集（10 条新增 + 5 条既有保留）：
  - cu130：`embeddings`、`TTS` → `gateway/models/<同名>`（既有 5 条 checkpoints/diffusion_models/loras/text_encoders/vae 保留）。
  - cu121：`cosyvoice` → `gateway/models/cosyvoice`。
  - SD-ComfyUI：`image2text`、`bert-base-uncased`、`clipseg`、`rembg`、`facexlib`、`insightface`、`grounding-dino` → `gateway/models/<同名>`。
  - 全部经 PowerShell `LinkType=Junction` + Target 审计确认；yaml-only 键（veda/rmbg/ultralytics/yolo/ipadapter/sams 等）未建 junction。
- 非 junction 子目录（搬空/仅占位/空）全部删除（cu130 30 + cu121 17 + SD-ComfyUI 23）；`configs/` 与 cu130 `models/.cache/` 保留。
- 注：重启后 cu130 `LLM`/`ultralytics`/`veda`/`yolo` 空目录被 ComfyUI 预置键逻辑重建（空目录，非实体文件），不违反 §三-2；登记为宿主运行时行为。

### 1.8 C 级补建

- `gateway/models/` 补建设计 §四 C 级 33 个子目录（键表目录 + 硬路径键类 + image2text/cosyvoice），每个建 1 个 0 字节占位 `put_<键>_here`。网关最终 40 子目录 + `extra_model_paths.yaml`。

### 1.9 yaml 切换

- 新建权威 `gateway/models/extra_model_paths.yaml`：单段 `gateway`，`base_path: .`、`is_default: true`；NAS 附加行（controlnet/clip_vision/upscale_models/sams）合并为单键多行。overlay python `yaml.safe_load` 自验无重复键、无解析错误。
- 三宿主 `extra_model_paths.yaml`（cu130/cu121 新建、SD-ComfyUI 覆盖现行 NAS yaml，现行件已备份至 `.scratch/.../backup/SD-ComfyUI-extra_model_paths.yaml.bak`）：单段 `gateway`、`base_path: C:/Work/Projects/token-ledger-proxy/gateway/models`、零 `is_default`、零 NAS、零宿主本地绝对路径。机械 diff：三宿主键表与权威文件网关相对部分逐字一致（`keys match: True`）。
- `.gitignore`：`:10` `gateway/models/` → `gateway/models/*`，紧随增 `!gateway/models/extra_model_paths.yaml`。验证：`git add --dry-run gateway/models/extra_model_paths.yaml` 可入仓；实体路径被忽略（`git check-ignore -q` exit 0）。**本票不提交**（git 写归主理人）。

### 1.10 重启与枚举验收

- enabled 恢复后看门狗拉起三宿主，探活 1101/2001/3001 均 200，8080 `/health` 200。
- 枚举取证（1101，2001/3001 同形）：
  - `GET /models/embeddings`：288 件（289 实体，枚举排占位）；三宿主一致。
  - `GET /models/veda`：含 `minimax_h3_t2va_veda_8nfe_600step_preview_fp8.safetensors`。
  - `GET /models/ultralytics`：含 `yoloe-26s-seg.pt`；`AILab_YoloV8.yolo_model` 枚举 1 项。
  - `GET /models/sams`：`sam_vit_b_01ec64.pth`；`SAMLoader.model_name` 枚举 1 项（去重后单份）。
  - `GET /models/TTS`：57 项（含 IndexTTS-2.5 树）；`IndexTTSEngineNode.model_path` 含 `local:IndexTTS-2.5`（硬锚 junction 可达）。
  - `GET /models/image2text`：20 项（internlm-xcomposer2-vl-7b 树）。
  - 宿主日志：三宿主各 33 条 `Adding extra search path`，含 `embeddings/TTS/voices/veda/rmbg/ultralytics/yolo/ipadapter/sams/image2text` 均指向 `C:\Work\Projects\token-ledger-proxy\gateway\models\<键>`。
- 宿主本地零实体核查（排除 junction reparse point 与 `configs/`/`.cache/` 豁免）：三宿主非 junction 文件数均为 0（weight 0 / zero-byte 0）。

## 二、未证项登记（票 §2.6 / 设计 §七）

- U-1（维持未证）：insightface 硬路径消费链阶段 1 已证（`utils.py:152`），收归后 junction 可达；调用链深层未核实，不阻塞搬迁，状态维持未证。
- U-2（已裁定关闭，修订 3）：IndexTTS-2.5 硬锚 `models/TTS/IndexTTS-2.5`，TTS junction 已建，枚举 `local:IndexTTS-2.5` 可见。`TTS/qwen3_tts/` 消费方未定位，登记未证（不阻塞）。
- U-3（已裁定关闭，修订 3）：cosyvoice 消费方 `ComfyUI_FL-CosyVoice3` 硬路径，junction 已建。
- U-4/U-5/U-6：定案关闭（embeddings junction / rembg 硬路径 junction / image2text 落点），本窗口按定案执行。
- `facexlib` / `image2text` 消费方：阶段 1 未定位，junction 形制对硬路径与键枚举均可达，不阻塞。

## 三、备份与回滚状态

- 备份（`.scratch/TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1/backup/`）：SD-ComfyUI 现行 yaml（1,959 字节）、config.json（12,000 字节）、.gitignore（807 字节）、dry-run 清单（116,869 字节）。
- 本窗口无验收失败，无回滚触发。窗口内 8080 全程 200（首次误杀自愈后无间断）。

## 四、落盘件

- 本回流件：`.collab/returns/engineer/回流件-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-阶段3-开窗批量.md`
- 搬迁脚本：`.scratch/TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1/migrate_batch.py`、`clean_dirs.py`（临时工作物，窗口后清理另行裁定）

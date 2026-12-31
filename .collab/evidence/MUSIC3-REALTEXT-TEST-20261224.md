# MUSIC3 真实文本测 — 两轮直投 1101（2026-12-24）

- 执行席：music47-realtext-test（真机测试席）
- 仓库：C:\Work\Projects\token-ledger-proxy；宿主：C:\Work\ComfyUI-cu130
- 模板：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\audio_minimax_music_3.json`（11 节点，内存构造 prompt，模板文件零写）
- 提交通道：直投 `http://127.0.0.1:1101/prompt`（passthrough，未走 8080 网关、无 key、未分段）
- 报告时间：2026-12-24 15:55:33（本地）
- 纪律：零代码改动、零进程操作、未 commit；临时件仅 `%USERPROFILE%\AppData\Local\Temp\`（驱动脚本 `music47_realtext_test.py`、记录 `music47_run_record.json`）

## 1. 测法（主理人已定，照此执行）

验证假设：「空 caption/lyrics → AR 早期 stop → DiT 零填充 → 25 秒后混乱」。

- 生成次数上限 **2 次**，两次输入**逐字相同**（仅 prompt_id 不同），串行：第一轮 history success 后才提交第二轮。
- 节点 13 `MiniMaxMusic3TextEncode` 入参改为：
  - `caption` = `upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`
  - `lyrics` = `City lights are calling out my name\nWe drive until the morning comes\nNo more waiting for the rain to fade\nWe got this feeling, we got this flame\nHold on tight, the night is ours\nChase the stars across the sky\nEvery heartbeat finds its way\nTonight we fly, tonight we fly`
  - `seed` = 0，`max_duration` = 120.0，`cfg_scale` = 1.7，`top_k` = 50
- 其余节点逐字取模板原件（含节点 9 seed 0/steps 30/cfg 1.7、节点 15 seconds 120.0、batch_size 1）。
- 前置：TCP 探 1101 + `GET /queue`，队列非空等至多 2 分钟排空，仍忙则停手；不可达则停手。
- 度量：prompt_id/提交与收尾时间/history status；AR 停步帧数（c1101-console.log `AR sampling` 段最终迭代数）；零填充占比 = 1 − latent_length(frames)/10335，`latent_length(frames) = max(1, int(frames * 44100 / 24000 * 960 / 512))`；产物名/字节数/时长；节点 13 与节点 9 实际入参面值；两次产物 md5 + 解码相关性。

## 2. 前置读数

- TCP 1101：OK
- `GET /queue`：status 200，`queue_running: 0`，`queue_pending: 0` — 直接放行。

## 3. 两轮原始读数

### 3.1 第 1 轮

- prompt_id：`6b194d89-5aa6-45f1-a65b-6387d44189f2`
- 提交时间：2026-12-24 15:53:23；收尾时间：2026-12-24 15:54:53（轮询 10s 间隔，history `execution_success` timestamp 1798098890707）
- history status：`status_str: success`，`completed: true`；`execution_cached: nodes=[]`（无缓存命中，实算）
- 宿主日志：`[INFO] Prompt executed in 87.43 seconds`（日志行 16197）
- **AR 停步帧数：1632**（日志行 16151，console 摘录原样）：

  ```
  AR sampling:  54%|█████▍    | 1632/3001 [00:27<00:23, 58.61it/s]
  ```

  前一行 1628/3001（行 16150）、后一行直接转入 `[INFO] Comfy model compiler graph breaks...`（行 16152）——即 AR 段在 1632 帧处终止，未跑满 3001。
- 零填充占比：latent_length(1632) = max(1, int(1632×44100/24000×960/512)) = **5622**；占比 = 1 − 5622/10335 = **45.6%**
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00027.flac`，**13,381,345 字节**，ffprobe 时长 **119.989116 s**（44100 Hz，双声道，flac，bit_rate 892170）
- md5：`2d8936d13407c1293ef268d102d0349e`

### 3.2 第 2 轮

- prompt_id：`cb6a0fea-e353-48a0-b984-6c2555210426`
- 提交时间：2026-12-24 15:54:53（第 1 轮 history success 后即提交）；收尾时间：2026-12-24 15:55:03
- history status：`status_str: success`，`completed: true`；`execution_cached: nodes=["6","7","8","13","10","15","9","12","43","35"]`——**全部计算节点缓存命中**，宿主日志 `[INFO] Prompt executed in 0.00 seconds`（行 16200）
- **AR 停步帧数：未重新执行**——第 2 轮无新的 `AR sampling` 段（日志 16197→16199 之间只有 `got prompt`，16200 即 0.00s 执行完毕）。日志中唯一的 AR 段即第 1 轮的 1632 帧段。
- 产物：history 回显同一文件 `audio/audio_minimax_music3_00027.flac`，**13,381,345 字节**，md5 `2d8936d13407c1293ef268d102d0349e`

### 3.3 提交图入参自证（两轮逐字相同）

节点 13（两轮一致）：

```json
{"clip": ["7", 0],
 "caption": "upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass",
 "lyrics": "City lights are calling out my name\nWe drive until the morning comes\nNo more waiting for the rain to fade\nWe got this feeling, we got this flame\nHold on tight, the night is ours\nChase the stars across the sky\nEvery heartbeat finds its way\nTonight we fly, tonight we fly",
 "seed": 0, "max_duration": 120.0, "cfg_scale": 1.7, "top_k": 50}
```

节点 9（两轮一致，模板原件）：`model ["6",0]`、`positive ["13",0]`、`negative ["10",0]`、`latent_image ["15",0]`、`seed` 0、`steps` 30、`cfg` 1.7、`sampler_name` euler、`scheduler` simple、`denoise` 1.0。节点 15：`seconds` 120.0、`batch_size` 1。

## 4. 两次产物对比

- **文件 md5：逐字节相同**（两轮同为 `2d8936d13407c1293ef268d102d0349e`，13,381,345 字节）。
- **相关性/相对差：未算**——第 2 轮为 ComfyUI 输出缓存命中（`execution_cached` 全节点 + 0.00s 执行），history 回显的即第 1 轮同一物理文件，md5 相同是缓存回显的必然结果，**不构成两次独立生成的确定性证据**。按测法「遇失败/不满足如实上报、不重试、不补生成」（次数上限 2 次已用完），未再发起第三次生成。
- 结论口径：确定性**未验证**（缺第二次独立计算样本）；同输入两次提交行为一致（缓存回显）但不是重算一致。

## 5. 与假设的吻合 / 不吻合判定

假设链：空文本 → AR 早期 stop → DiT 零填充 → 25 秒后混乱。空文本基线（主理人给定）：13:47 为 237 帧 / 零填充 92.1%；13:30 为 522 帧 / 82.6%。

- **填真实文本后 AR 停步帧数大幅延长：吻合**。本测唯一实算轮 1632 帧（45.6% 零填充），对比空文本基线 237 / 522 帧、92.1% / 82.6% 零填充——停步帧数 3.1×~6.9×，零填充占比下降约 37~47 个百分点。方向与假设一致：真实文本使 AR 停步显著更晚、零填充显著更少。
- **「更稳定」与「25 秒后混乱」：未直接度量**。本测未做听感评判（听感栏：**待用户判**），也未做逐秒能量/相关性分析；且第 2 轮缓存命中使「两次独立输出稳定性」无法评估。AR 1632 帧对应约 54.4% 的 120 秒上限（1632/3001），仍未跑满——是否仍有后段退化只能由听感判。
- **确定性：未验证**（见 §4）。按测法上限 2 次且已用完，不补生成。

## 6. 听感

**待用户判**（本席不自评听感）。产物路径：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00027.flac`（本测唯一独立计算产物，两轮 history 均回显此文件）。

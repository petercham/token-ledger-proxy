# SERIAL-TWO-HOST-COMPARE 双宿主串行生成对照（2026-12-25）

工程师席直投宿主实测：同一串行工作流在 2001（NVIDIA RTX PRO 5000 72GB Blackwell）与 1101（RTX 4090）各跑一次，输入一致，量化端到端发散。未走网关、未改代码/配置、未动 split_switch/cond_cache；每宿主仅提交 1 次。

## 1. 工作流来源与 seed/diff 证明

- 来源：留存图 `.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/serial_graph.json`，2,498 B，sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（与任务给定值一致）。
- 节点集完整（11 节点）：6 UNETLoader / 7 CLIPLoader / 8 VAELoader / 9 KSampler / 10 ConditioningZeroOut / 12 VAEDecodeAudio / 13 MiniMaxMusic3TextEncode / 15 EmptyMiniMaxMusic3LatentAudio / 35 SaveAudio / 42 VAEDecodeAudioTiled / 43 ComfySwitchNode（switch=false，走 12 非分块解码）。含 TE/KSampler/空 latent/VAEDecodeAudio/SaveAudio 完整链，无需回退模板。
- 其余入参与来源图逐字一致：caption=`upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`；lyrics 同源；max_duration=120.0；cfg_scale=1.7；top_k=50；KSampler steps=30、cfg=1.7、euler/simple、denoise=1.0；SaveAudio filename_prefix=`audio/audio_minimax_music3`（两宿主相同，靠快照区分）。
- 提交图（`.scratch/SERIAL-TWO-HOST-COMPARE-20261225/submit_graph_seed777.json`，2,502 B，sha256 `fef898aad15e63d13c6d74e4a11a9ebf357932b5b24d42daf2e18d60157807db`）递归 diff 仅两行：

  ```
  /prompt/9/inputs/seed    0 -> 777
  /prompt/13/inputs/seed   0 -> 777
  ```

- 两宿主提交文件 `submit_2001.json` 与 `submit_1101.json` 字节相同（各 1,800 B，sha256 均为 `500d2519585e7b4feb6736938e99290488642b799861039bcfedc838ba62b0e8`）；1101 history 内嵌图与提交图逐值相等（`embedded == submitted: True`）。

## 2. seed 777 未用证明（投前）

投前拉取两宿主 `/history`（留存 `history_*_before.json`）：

- 2001：9 条历史，无任何完整串行图（TE+KSampler+SaveAudio）；既有 TE-only seed 为 0/1234/20261225。
- 1101：4 条历史，仅 1 条完整串行图 `3cfac95b`，seed 13=0、9=0；其余为 TE-only（1234/20261225）或他类图。
- 故 seed 777 在两宿主的完整图提交中从未使用（TE-only 图的 seed 不算，缓存键含全图）。控制台日志中 `777` 仅出现于既往 AR tqdm 进度计数（2001 行 9272）与 1101 启动标记行，非 seed 记录。

## 3. 宿主在线与队列（投前）

- 2001：`cuda:0 NVIDIA RTX PRO 5000 72GB Blackwell`，vram_total 76,691,144,704；`/queue` running/pending 均空。
- 1101：`cuda:0 NVIDIA GeForce RTX 4090`，vram_total 25,756,696,576；`/queue` running/pending 均空。
- ComfyUI 0.44.2 / python 3.13.11 / torch 2.13.0+cu130，两宿主一致。

## 4. 执行与 fresh 判据

### 2001（先投）

- prompt_id：`8f26e1c2-8832-4601-b199-de9435955dd3`（number 10，HTTP 200，node_errors 空）。
- history 状态：success/completed=true；`execution_cached: {'nodes': []}`（无任何缓存命中，含 TE/KSampler/SaveAudio，远超判据）；execution_start→success 时间戳差 38.163 s。
- console 增量（自 1,205,337 字节起，13,368 B）：AR sampling 进度完整出现，末值 tqdm **848/3001**；KSampler 30/30（约 2.40 it/s，耗时约 12 s）；`Prompt executed in 38.17 seconds`（>5 s）。
- AR 停步换算：末值 848 − 2 = 846 帧，/25 = **33.84 s**。
- 产物：history 输出 `audio/audio_minimax_music3_00001.flac`，快照为 `audio_2001_seed777.flac`（3,710,211 B）。

### 1101

- prompt_id：`d99344ba-9fe2-44b1-b6b0-f4813e42a17d`（number 4，HTTP 200，node_errors 空）。
- history 状态：success/completed=true；`execution_cached: {'nodes': []}`（fresh）；execution_start→success 时间戳差 50.601 s。
- console 增量（自 1,900,818 字节起，20,631 B）：AR sampling 进度完整出现，末值 tqdm **1457/3001**；KSampler 30/30（约 1.36 it/s，耗时约 22 s）；`Prompt executed in 50.60 seconds`。
- AR 停步换算：末值 1457 − 2 = 1455 帧，/25 = **58.2 s**。
- 产物：history 输出 `audio/audio_minimax_music3_00002.flac`，快照为 `audio_1101_seed777.flac`（5,053,729 B）。

fresh 判定：两宿主均 fresh（cached 空集），各 1 次提交达标，未触发换 seed 重投。

## 5. 产物 ffprobe + sha256

| 宿主 | 文件 | 时长 | 采样率 | 声道 | 编码 | 字节数 | sha256 |
|---|---|---|---|---|---|---|---|
| 2001 | audio_2001_seed777.flac | 33.831474 s | 44100 Hz | 2 | flac s16 | 3,710,211 | `5ae389d437ae9992682b82109a6b7fe2c276ad6223eab27daa29b9231de4dcab` |
| 1101 | audio_1101_seed777.flac | 58.189206 s | 44100 Hz | 2 | flac s16 | 5,053,729 | `20f2c61b482a527cc1a97961df5f0baa8c77f689d4eec05eeba2a53cc1148bc0` |

时长差：1101 比 2001 长 24.357732 s（+72.0%），与 AR 停步帧差 609 帧（1455 vs 846）一致。

## 6. 波形对比

工具链：宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`（numpy 2.3.5）+ ffmpeg（`C:/Work/AI-Service/ffmpeg/bin/ffmpeg.exe`）解码为单声道 f32le@44100。脚本与结果：`.scratch/SERIAL-TWO-HOST-COMPARE-20261225/compare_waveforms.py` / `compare_result.json`。口径：1 秒窗口逐窗归一化互相关（Pearson）+ 相对差 `mean(|a-b|) / mean(|a|,|b|)`（与既有 13:47 调查一致）；时长不同按公共前缀 33.831 s 对齐，1101 尾段（33.831–58.189 s，24.358 s，RMS 0.140331、峰值 1.414170）单独报告。

- 整体（公共前缀）：相关系数 **0.003942**，相对差 **1.552272**。
- 全曲 RMS/峰值：2001 RMS 0.183664 / 峰值 1.294967；1101 RMS 0.137938 / 峰值 1.414170。
- 逐窗 1 秒（corr / rel_diff）：

| 窗 | corr | rel_diff | 窗 | corr | rel_diff | 窗 | corr | rel_diff | 窗 | corr | rel_diff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0–1s | 0.029532 | 1.497063 | 9–10s | 0.001313 | 1.620416 | 18–19s | 0.007616 | 1.487850 | 27–28s | 0.003124 | 1.461693 |
| 1–2s | −0.028333 | 1.549927 | 10–11s | −0.040222 | 1.566643 | 19–20s | −0.013324 | 1.538309 | 28–29s | −0.042733 | 1.624458 |
| 2–3s | −0.001191 | 1.650338 | 11–12s | −0.004268 | 1.712469 | 20–21s | 0.003987 | 1.798703 | 29–30s | 0.001692 | 1.530762 |
| 3–4s | −0.008533 | 1.561897 | 12–13s | −0.002842 | 1.464702 | 21–22s | 0.009564 | 1.511186 | 30–31s | −0.008811 | 1.572684 |
| 4–5s | 0.005048 | 1.651486 | 13–14s | 0.026501 | 1.569859 | 22–23s | 0.012327 | 1.561325 | 31–32s | −0.017984 | 1.624024 |
| 5–6s | −0.008872 | 1.539629 | 14–15s | −0.015649 | 1.548903 | 23–24s | 0.177328 | 1.388134 | 32–33s | 0.000073 | 1.550392 |
| 6–7s | 0.016989 | 1.447216 | 15–16s | −0.005168 | 1.543789 | 24–25s | −0.012019 | 1.658016 | 33–34s* | −0.000957 | 1.499869 |
| 7–8s | −0.112769 | 1.577226 | 16–17s | −0.001806 | 1.488214 | 25–26s | −0.004395 | 1.646983 | | | |
| 8–9s | 0.011049 | 1.494253 | 17–18s | 0.009814 | 1.458693 | 26–27s | 0.025934 | 1.561358 | | | |

\* 33–34 s 窗实际仅 0.831 s（公共前缀尾部）。

- 10 秒段聚合：0–10 s mean_corr −0.009577 / mean_rel 1.558945；10–20 s −0.003935 / 1.537943；20–30 s 0.017481 / 1.574262；30–34 s −0.006920 / 1.561742。

## 7. 结论

- 串行形态下，同一 seed（777）跨架构（sm_120 Blackwell vs sm_89）端到端发散是**彻底的**：AR 停步即分叉（846 帧/33.84 s vs 1455 帧/58.2 s，差 609 帧），DiT 采样在不同长度 latent 上继续漂移，公共前缀内波形**全程无相关**——整体相关 0.003942，逐 1 秒窗相关系数全部落在 ±0.18 以内（除 23–24 s 的 0.177 外均 |corr| < 0.12），相对差稳定在 1.39–1.81（≈1.55±0.1），不存在收敛段；两宿主产物在波形层面可视为两首不同的生成。
- 与 TE-only 对照（seed 20261225：停步帧 856 vs 1221、99.89% 不等）同向印证：分叉源头在 TE 的 AR 轨迹，串行形态下 DiT 无法把分叉收敛回去，时长差与波形无关性同时放大。
- 性能面（非本票主结论，仅记录）：2001 全程 38.17 s（KSampler 约 2.40 it/s），1101 全程 50.60 s（KSampler 约 1.36 it/s）；1101 尽管更慢仍生成更长音频，说明停步长度由采样轨迹决定而非宿主速度。

## 8. 留存清单（`.scratch/SERIAL-TWO-HOST-COMPARE-20261225/`）

`submit_graph_seed777.json`（两宿主共用提交图）、`submit_2001.json` / `submit_1101.json`、`prompt_resp_2001.json` / `prompt_resp_1101.json`、`history_2001_before.json` / `history_1101_before.json`、`history_2001_seed777.json` / `history_1101_seed777.json`、`console_2001_delta.bin` / `console_1101_delta.bin`、`audio_2001_seed777.flac` / `audio_1101_seed777.flac`、`ffprobe_2001.json` / `ffprobe_1101.json`、`compare_waveforms.py` / `compare_result.json`。

未改动任何代码、配置、split_switch/cond_cache；未重启宿主/网关；未走 8080；未提交分段图。

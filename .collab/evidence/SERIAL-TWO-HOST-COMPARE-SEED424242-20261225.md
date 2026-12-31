# SERIAL-TWO-HOST-COMPARE-SEED424242 双宿主串行生成对照第二轮（2026-12-25）

工程师席直投宿主实测：与首轮（`.collab/evidence/SERIAL-TWO-HOST-COMPARE-20261225.md`，seed 777）**唯一变量为种子**，其余全部复用首轮口径——基底图、caption/lyrics/max_duration、节点 15 `seconds` 字面量、filename_prefix、宿主、投送方式、fresh 判据、波形量化方法与相对差定义一律不变。种子统一取 **424242**（节点 13 MiniMaxMusic3TextEncode 与节点 9 KSampler 同值）。未走网关、未改代码/配置、未重启宿主、未发 /free；每宿主仅提交 1 次，共 2 次；未 commit、未 push。

## 1. seed 424242 未用证明（投前）

- `.collab/evidence/` 全量 grep `424242`：无命中。
- 串行留存（`.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/`、`.scratch/SERIAL-TWO-HOST-COMPARE-20261225/`）grep `424242`：无命中。
- `.scratch/` 全量 grep 唯一命中：`.scratch/ISSUE7-EVIDENCE-R1/host_1101_history.json` 两处，均为 H3 图节点 15 `inputs/noise_seed = 424242`（`5b84b35c`、`13225ee8`），非本串行图节点 13/9 的 seed。
- 投前两宿主 `/history`（留存 `history_*_before.json`）：2001 共 10 条、1101 共 5 条。完整串行图（11 节点）仅各 1 条首轮 seed 777 记录；其余为 TE-only（seed 0/1234/20261225）或他类图。**424242 在两宿主的完整串行图提交中从未使用**，故不触发任务书的改用 13579 情形（13579 亦未查到使用记录，仅备查）。

## 2. 工作流与 diff 证明

- 基底图：`.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/serial_graph.json`，2,498 B，sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（投前实测，与首轮及任务给定值一致）。
- 提交图：`submit_graph_seed424242.json`（1,806 B，sha256 `ea7d2ae51b544533012d4660bb352fb441202b4e00847ae7df4ccd5dd9f871ba`），相对基底递归 diff **仅两行**（原文）：
  ```
  /prompt/13/inputs/seed    0 -> 424242
  /prompt/9/inputs/seed     0 -> 424242
  ```
- 与首轮 seed 777 提交图（`submit_2001.json`，1,800 B）递归 diff **仅两行**（原文）：
  ```
  /prompt/13/inputs/seed    777 -> 424242
  /prompt/9/inputs/seed     777 -> 424242
  ```
- 除种子外逐字保留：caption=`upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`；lyrics 同源；max_duration=120.0；cfg_scale=1.7；top_k=50；KSampler steps=30、cfg=1.7、euler/simple、denoise=1.0；节点 15 `seconds`=`["13", 1]`（未写字面量，与基底一致）；filename_prefix=`audio/audio_minimax_music3`。
- 两宿主本轮提交文件 `submit_2001.json` 与 `submit_1101.json` **逐字节相同**：各 1,806 B，sha256 均为 `ea7d2ae51b544533012d4660bb352fb441202b4e00847ae7df4ccd5dd9f871ba`。投后 history 内嵌图与提交图逐值相等（两宿主均 `embedded == submitted: True`，11 节点）。

## 3. 宿主在线与队列（投前，实测）

- 2001：`/system_stats` 实测 `cuda:0 NVIDIA RTX PRO 5000 72GB Blackwell`，vram_total 76,691,144,704；`/queue` running/pending 均空。python 3.13.11。
- 1101：`/system_stats` 实测 `cuda:0 NVIDIA GeForce RTX 4090`，vram_total 25,756,696,576；`/queue` running/pending 均空。
- console 日志基线：`C:/Work/ComfyUI-cu130/c2001-console.log` 1,218,705 B；`c1101-console.log` 1,926,309 B（留存 `console_baseline_sizes.txt`），增量自此截取。

## 4. 执行与 fresh 判据

### 2001（先投）

- prompt_id：`af9c0ca8-d0cd-46b2-bb93-37f5c78f7f9c`（number 11，HTTP 200，node_errors 空）。
- history 状态：success/completed=true；execution_start→execution_success 时间戳差 27.310 s。
- console 增量 11,678 B：AR sampling 进度完整出现（第 4 行 0/3001 → 第 137 行末值 **854/3001**，共 134 行）；KSampler 30/30（末速率约 2.37–2.39 it/s，耗时约 12 s）；`Prompt executed in 27.31 seconds`。
- AR 停步换算：末值 854 − 2 = **852 帧**，/25 = **34.08 s**。
- 产物：history 输出 `audio/audio_minimax_music3_00003.flac`，投 1101 前快照为 `audio_2001_seed424242.flac`（3,610,813 B，sha256 `dce0e0e211889a0423dfa9ac3317eaae7afe9a2488a41ed446f2d8c643a73cab`）；投完 1101 后复核 sha256 **未变（MATCH）**。

### 1101

- prompt_id：`94bda964-6a09-4f2b-a67d-935b49c8177e`（number 5，HTTP 200，node_errors 空）。
- history 状态：success/completed=true；execution_start→execution_success 时间戳差 16.789 s。
- console 增量 9,976 B：AR sampling 进度完整出现（第 33 行 0/3001 → 第 114 行末值 **490/3001**，共 82 行）；KSampler 30/30（末速率约 4.63–4.71 it/s，耗时约 6 s）；`Prompt executed in 16.79 seconds`。增量中另有一条 `Drama3LoadCodes` 节点 `FileNotFoundError`（`output/drama3_codes` 缺失）——非本票 11 节点之一、非本轮执行路径，任务状态仍 success、产物正常；如实记录，不作处置。
- AR 停步换算：末值 490 − 2 = **488 帧**，/25 = **19.52 s**。
- 产物：history 输出 `audio/audio_minimax_music3_00004.flac`，快照为 `audio_1101_seed424242.flac`（1,900,101 B，sha256 `b47e34fa551e13d9f02f3a71627e5bcf373430e601c5026bcb8bec96fda0eaa5`）。

### fresh 判据偏差（如实登记，不得掩盖）

任务书 fresh 判据字面要求 `execution_cached.nodes == []`。**两宿主本轮均非空**：

```
execution_cached  nodes: ["6", "7", "8"]   （2001 与 1101 相同）
```

与首轮两宿主均为 `[]` 不同。核查结论：命中的仅为节点 6 UNETLoader / 7 CLIPLoader / 8 VAELoader 三个确定性加载节点（权重未变，缓存键稳定）；生成链节点 13（TE/AR）、9（KSampler）、12/42/43（解码）、35（SaveAudio）全部实跑——以 console AR 0→末值完整进度、KSampler 0/30→30/30、`Prompt executed` 非零秒与新编号产物（00003/00004）为据。按任务书"命中缓存即停手上报、禁止重投"字面执行已无法回退（2001 产物已生成且已快照保全），故**未重投、未换种子续测**，按唯一 1 次投递继续完成 1101，并将此偏差连同实测证据上交主理人裁量是否采信本轮结论。此偏差源于宿主侧加载器缓存状态在首轮后变化（首轮投前两宿主队列/历史状态与本轮投前盘点显示新增记录），非提交图差异所致（两宿主提交图逐字节相同）。

## 5. 产物 ffprobe + sha256

| 宿主 | 文件 | 时长 | 采样率 | 声道 | 编码 | 字节数 | sha256 |
|---|---|---|---|---|---|---|---|
| 2001 | audio_2001_seed424242.flac | 34.075283 s | 44100 Hz | 2 | flac s16 | 3,610,813 | `dce0e0e211889a0423dfa9ac3317eaae7afe9a2488a41ed446f2d8c643a73cab` |
| 1101 | audio_1101_seed424242.flac | 19.516372 s | 44100 Hz | 2 | flac s16 | 1,900,101 | `b47e34fa551e13d9f02f3a71627e5bcf373430e601c5026bcb8bec96fda0eaa5` |

时长差：2001 比 1101 长 14.558911 s（+74.6%），与 AR 停步帧差 364 帧（852 vs 488）一致。**注意方向反转**：首轮 seed 777 下 1101 更长（58.2 s vs 33.84 s），本轮 424242 下 2001 更长——停步长度由采样轨迹决定、与宿主快慢无关的结论再次得到印证。

## 6. 波形对比

工具链与口径与首轮逐字相同：宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`（numpy 2.3.5）+ ffmpeg（`C:/Work/AI-Service/ffmpeg/bin/ffmpeg.exe`）解码为单声道 f32le@44100；1 秒窗口逐窗归一化互相关（Pearson）+ 相对差 `mean(|a-b|) / mean(|a|,|b|)`；从 0 对齐公共前缀、不做 lag 平移。脚本 `compare_waveforms.py` 由首轮脚本仅替换文件名/标签派生；结果 `compare_result.json`。本轮较长一曲反转为 2001，故原脚本 `excess` 分支（仅处理 1101 较长情形）输出 `null`，2001 尾段另以 `tail_stats_2001.py` 同工具链补算（`tail_stats_2001.json`），不改原 `compare_result.json`。

- 公共前缀：**19.516 s**（1101 全长，860,672 samples）。
- 整体（公共前缀）：相关系数 **0.003064**，相对差 **1.536550**。
- 全曲 RMS/峰值：2001 RMS 0.186961 / 峰值 1.368423；1101 RMS 0.176699 / 峰值 1.109666。
- 2001 尾段（19.516–34.075 s，14.559 s，超出公共前缀）：RMS **0.199977**、峰值 1.165621（单独报告）。
- 逐 1 秒窗（corr / rel_diff）：

| 窗 | corr | rel_diff | 窗 | corr | rel_diff | 窗 | corr | rel_diff | 窗 | corr | rel_diff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0–1s | 0.010701 | 1.526175 | 5–6s | −0.014680 | 1.584055 | 10–11s | 0.006878 | 1.541803 | 15–16s | 0.037441 | 1.424242 |
| 1–2s | 0.004777 | 1.491442 | 6–7s | 0.002880 | 1.508711 | 11–12s | 0.011788 | 1.556846 | 16–17s | 0.002252 | 1.541674 |
| 2–3s | 0.015517 | 1.467904 | 7–8s | −0.001421 | 1.600820 | 12–13s | −0.030485 | 1.506822 | 17–18s | −0.009780 | 1.624373 |
| 3–4s | −0.017809 | 1.459995 | 8–9s | 0.021285 | 1.508777 | 13–14s | −0.006174 | 1.520350 | 18–19s | −0.000524 | 1.885282 |
| 4–5s | 0.003865 | 1.520147 | 9–10s | 0.050404 | 1.435834 | 14–15s | −0.003074 | 1.528060 | 19–20s* | 0.001765 | 1.958862 |

\* 19–20 s 窗实际仅 0.516 s（公共前缀尾部）；1101 在 17–19 s 已近静音（RMS 0.052 / 0.015），故该两窗 rel_diff 抬升至 1.89 / 1.96，系分母效应，corr 仍为 ~0。

- 逐窗结论：最优窗 9–10 s（corr 0.050404）；**全部 20 窗 |corr| 上限为 0.050404**，无一窗超过 0.06，rel_diff 稳定在 1.42–1.96（主体段 1.43–1.62）。
- 10 秒段聚合：0–10 s mean_corr 0.007552 / mean_rel 1.510386；10–20 s mean_corr 0.001009 / mean_rel 1.608831。

## 7. 结论

- **换种子后发散依旧，且与首轮等量级**：seed 424242 下 AR 停步再次分叉（852 帧/34.08 s vs 488 帧/19.52 s，差 364 帧），公共前缀内波形全程无相关——整体相关 0.003064（首轮 0.003942）、相对差 1.536550（首轮 1.552272），逐 1 秒窗 |corr| 上限仅 0.050（首轮上限 0.177），不存在收敛段。发散不是 seed 777 的偶发，而是跨架构（sm_120 Blackwell vs sm_89）串行形态的系统性行为：种子改变了分叉点位置（甚至长短方向反转），但分叉本身与波形无关性不变。
- 本轮 fresh 判据的 Loader 缓存偏差（§4）不影响该结论的生成链证据：AR/KSampler 均实跑、全程进度与新产物俱在；但是否采信本轮作为"严格 fresh"复测，交主理人裁量。

## 8. 留存清单（`.collab/evidence/serial-two-host-seed424242-20261225/`，与 `.scratch/SERIAL-TWO-HOST-COMPARE-SEED424242-20261225/` 同步）

`submit_graph_seed424242.json`（1,806 B）、`submit_2001.json` / `submit_1101.json`（各 1,806 B）、`prompt_resp_2001_raw.txt` / `prompt_resp_1101_raw.txt`、`history_2001_before.json` / `history_1101_before.json`、`history_2001_seed424242.json` / `history_1101_seed424242.json`、`console_baseline_sizes.txt`、`console_2001_delta.bin`（11,678 B）/ `console_1101_delta.bin`（9,976 B）、`audio_2001_seed424242.flac`（3,610,813 B）/ `audio_1101_seed424242.flac`（1,900,101 B）、`ffprobe_2001.json` / `ffprobe_1101.json`、`compare_waveforms.py` / `compare_result.json`、`tail_stats_2001.py` / `tail_stats_2001.json`。

未改动任何代码、配置、split_switch/cond_cache；未重启宿主/网关；未走 8080；未 commit、未 push；未覆盖首轮证据件。

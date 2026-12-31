# TE-SM-THREEWAY-COMPARE-20261226：三路同图对照实测（AR 型 TE 跨 sm 停步发散）

- 席位：工程师席（真机对照验证席）· 日期：2026-12-26
- 问题：AR 型 TE（MiniMaxMusic3TextEncode 节点 13）是否必须与消费它的 DiT 同 sm？
- 纪律：只跑测试、只写证据；零改代码/模板/配置，零重启、零杀进程、零 /free、零 git。
  提交上限 3 次（一路一笔、绝不重试），三臂全部用完，未重试。8080 key 仅进程内按指纹 `514c6a7e`
  从 `data/direct-keys.json` 解析放请求头，任何明文 key 未回显/写入/落盘；本报告只提指纹。

## 一、基底与种子（现读核对）

- 基底图 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`，
  sha256 = `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（与任务给定吻合）。
- 节点集核对：13 MiniMaxMusic3TextEncode（caption/lyrics 非空真实文本、max_duration 120.0、cfg_scale 1.7、
  top_k 50）、9 KSampler（steps 30、cfg 1.7、seed 同值）、15 EmptyMiniMaxMusic3LatentAudio
  （seconds 连线态 `["13", 1]`）、12 VAEDecodeAudio、35 SaveAudio，均与任务给定一致。
- 种子：`314159`。先 grep `.collab/evidence` 与 `.scratch` 全树确认未用过（零命中）；
  节点 13 与节点 9 一律同值 314159；其余参数三路逐字相同。
- 三臂图由基底图仅改两处 seed 生成，sha256 三者一致：
  `7770f036bcf7ab322e95d6ccfbf32f8f72a1655a4bcdc463c82d3566d20c6022`
  （留存：`.scratch/TE-SM-THREEWAY-COMPARE-20261226/graph_arm*.json`）。

## 二、前置门（全部通过）

| 门 | 读数 |
|---|---|
| nvidia-smi | GPU0 NVIDIA RTX PRO 5000 72GB Blackwell total 73415 MiB / used 48746 / free 23468 MiB；GPU1 RTX 4090 total 24564 / used 14180 / free 9959 MiB；compute apps：61892/75644/22464（ComfyUI python）、89372（basalt.exe） |
| 三宿主队列 | 2001 / 1101 / 3001 `GET /queue` 均 200，`queue_running` 与 `queue_pending` 全空 |
| 8080 /health | HTTP 200 `{"ok":true}` |
| split_switch | `gateway/plugins/comfy_split/plugin_declaration.json` 现值 `{"value": true}`（分段臂应行使） |
| 2001 探针 | `GET /object_info/SaveScalarProbe` HTTP 200 |
| system_stats sm 归属 | 2001：cuda:0 RTX PRO 5000 Blackwell；1101：cuda:0 RTX 4090；3001：cuda:0 RTX PRO 5000 Blackwell。`data/gateway_profile.json` 对照：GPU0 Pro5000 sm120、GPU1 RTX 4090 sm89 —— 与任务给定一致（2001/3001=sm_120，1101=sm_89） |

## 三、三臂逐笔事实表

| | 臂 1：全量 2001（sm120） | 臂 2：全量 1101（sm89） | 臂 3：分段 8080（预期 T=2001 / D=1101 / V=3001） |
|---|---|---|---|
| 提交方式 | 直投 `http://127.0.0.1:2001/prompt`（无 key） | 直投 `http://127.0.0.1:1101/prompt`（无 key） | 经 8080 门面 `/comfy/prompt`（指纹 `514c6a7e`） |
| prompt_id | `e32dcc4e-4225-46a2-81a7-18aff5ec65d2` | `99574d8e-b168-4a02-81af-ab18c0c0e956` | `e3d698ec045248f28e0876d499df32d9` |
| HTTP 受理 / lat_s | 200 / 0.024 s | 200 / 0.016 s | 200 / 0.017 s |
| history 终态 | success，completed=true | success，completed=true | **error，completed=true，outputs={}** |
| execution_cached | 仅 `["6","7","8"]`（加载器），关键节点 13/9/15/12 未命中 | 仅 `["6","7","8"]`，关键节点未命中 | 未下发任何腿，无宿主 history 条目 |
| legs | —（全量） | —（全量） | 未行使：`close.outcome=error`，`arm=submit_rejected`，`error="no alive auxiliary host declaring T within 120s"` |
| T 腿探针 9121 scalar | 无（全量图不含探针节点） | 无 | 未产出，无探针读回 |
| 产物 | `audio_minimax_music3_00005.flac`（2565283 B） | `audio_minimax_music3_00006.flac`（3253405 B） | 未产出 |
| ffprobe | flac，44100 Hz，2 声道，**duration 24.439002 s** | flac，44100 Hz，2 声道，**duration 31.149569 s** | — |
| AR tqdm 末值 → 实际帧数 → seconds | 613 → 611 帧 → **24.44 s** | 781 → 779 帧 → **31.16 s** | — |
| 宿主执行耗时 | 19.91 s | （history 时间戳差 ≈ 25.35 s） | — |

停步口径依据 `MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md` §1.2：日志末值 = 实际帧数 + 2，
seconds = 帧数 / 25。两臂均吻合：2001 611/25=24.44 vs ffprobe 24.439002（差 0.001 s）；
1101 779/25=31.16 vs ffprobe 31.149569（差 0.01 s，容器封装舍入量级）。T 腿日志锚点：
`C:\Work\ComfyUI-cu130\c2001-console.log`（臂 1 末值 613）、`C:\Work\ComfyUI-cu130\c1101-console.log`（臂 2 末值 781）。

## 四、波形对照（两笔全量，分段臂缺口见 §六）

度量脚本：`.scratch/TE-SM-THREEWAY-COMPARE-20261226/compare_waves.py`（ffmpeg 解码为 mono float32
44100 Hz 后在公共重叠段计算）；原始输出 `wave_compare.txt`。

| 对 | overlap | Pearson 互相关 | 相对 L2 差 | 首个超阈值发散点 |
|---|---|---|---|---|
| 臂 1（2001, sm120） vs 臂 2（1101, sm89） | 1077760 采样（24.439 s） | **0.00231212** | **1.287772** | 首个 `|a−b|>1e-3` 与 `>1%·max` 均在 **采样点 0（0.000000 s）** |

即两路波形自首采样起即完全发散，互相关≈0——不是尾部漂移或采样末端差异。

## 五、判定结论

1. **TE 段 AR 轨迹发散已坐实（两层证据分离）**：两臂输入逐字相同、种子同值 314159，唯一变量是
   TE+DiT 执行宿主（sm120 vs sm89）。停步帧 611 vs 779，差 **168 帧 / 6.72 s**——停步点由 TE 的
   AR 采样决定，与 DiT 采样无关，故时长差直接归因于 **TE 段 AR 轨迹在不同 sm 上发散**（与既有
   seed 0 对照 782 vs 1630 帧差 848 的定性一致，但本次差值缩小，说明发散幅度随种子而变、不可预测）。
2. **波形自采样 0 起发散**：互相关 0.0023、相对 L2 1.288。首采样即发散只能来自 conditioning
   （TE 输出）已不同——latent 长度不同（611 vs 779 帧）之外，TE 的 hidden 轨迹本身已分叉；
   DiT 采样漂移只会在 conditioning 相同的前提下产生渐进分叉，不能解释首采样发散与停步帧差。
   因此「TE 段 AR 轨迹发散」与「DiT 采样漂移」两层可区分：**本对照的时长差与首采样发散
   归 TE 段**；DiT 采样漂移在本对照中未被单独隔离（两臂 DiT 亦跨 sm，未做同 conditioning 跨 DiT
   对照），如实列为未证项。
3. **分段臂未产出（败因已锚定）**：臂 3 受理后 120 s 内网关未找到声明 T 的存活辅助宿主，
   `submit_rejected`，零腿下发、三宿主 history 无条目、`/facade/status` in_flight_total=0。
   按纪律不重试、不手工拼接冒充分段。分段臂缺口使「TE 与 DiT 跨 sm 分段（T 在 sm120、D 在 sm89）」
   的波形层面对照**未完成**；两笔全量对照已独立证明跨 sm 的 TE 停步发散，与分段臂缺口互不依赖。

## 六、未证项

1. 分段臂（T=2001 sm120 / D=1101 sm89 / V=3001）未产出：无 legs 读数、无 9121 探针 scalar、
   无 1101 D 图节点 15 的 seconds 字面量、无分段产物波形。须待 T 宿主存活申报链修复后另票复测。
2. DiT 采样漂移单独贡献未隔离（需同 conditioning、仅 DiT 跨 sm 的对照，本票未做）。
3. 分段臂网关 history 轮询（无鉴权 GET）产生的 rejects 记录属轮询脚本噪声，非提交失败证据；
   带鉴权复查见 `arm3_gw_status.json`。
4. 臂 1/2 宿主 history 仅保留节点 35 的 outputs（13/15/12 中间输出不落 history），seconds
   以 AR tqdm 末值（§三口径）为度量锚点，探针 scalar 未行使（全量图无探针节点）。

## 七、留存清单（`.scratch/TE-SM-THREEWAY-COMPARE-20261226/`）

- `graph_arm1_full_2001.json` / `graph_arm2_full_1101.json` / `graph_arm3_split_8080.json`（三臂图，sha256 一致）
- `submit_arm1_full_2001.json` / `submit_arm2_full_1101.json` / `submit_arm3_split_8080.json`（HTTP 受理 + 响应）
- `history_arm1_full_2001.json` / `history_arm2_full_1101.json`（宿主 history 原始快照）
- `arm3_gw_status.json`（带鉴权网关 history + facade/status，只读复查）
- `arm1_full_2001.flac`（2565283 B）/ `arm2_full_1101.flac`（3253405 B）（产物留存）
- `wave_compare.txt`（波形度量原始输出）+ `make_graphs.py` / `submit_arm.py` / `collect.py` / `compare_waves.py` / `gw_status_probe.py`（度量与提交脚本，无 key 明文）

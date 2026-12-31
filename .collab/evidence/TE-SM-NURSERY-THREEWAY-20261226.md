# TE-SM-NURSERY-THREEWAY-20261226：儿歌三臂同源对照实测（新文本、seed 271828 复跑）

- 席位：验证席（只读验证）· 日期：2026-12-26
- 纪律：只读验证、只跑测试、只写证据；零改代码/配置，零进程操作（无 taskkill、无 /free、未触碰看门狗与 Basalt）。
  每臂恰好一次提交、零重试。8080 key 仅进程内按指纹 `514c6a7e` 从 `data/direct-keys.json`
  解析放请求头，任何明文 key 未回显/写入/落盘；本报告只提指纹。
- 目的：用新儿歌文本与新 seed 271828，对上一轮（seed 314159，城市流行歌）三路对照结论做同源复跑——
  TE 跨 sm 停步发散是否复现、臂 3（分段 T=2001/D=1101/V=3001）与臂 1（全量 2001）相似度是否与上一轮同量级。

## 一、儿歌文本原文（逐字写入节点 13）

- caption：`gentle children's nursery song, soft music box and piano, cheerful female vocals, simple sing-along melody`
- lyrics（8 行，换行分隔，无多余空行）：
```
Little bunny hops today
Through the meadow, come what may
Dancing in the morning dew
Singing songs both old and new
Clap your hands and stomp your feet
Chase the sun along the street
Happy hearts and happy days
Sing our song in happy ways
```

## 二、基底、种子与参数

- 基底图：上一轮臂 3 基底 `.scratch/TE-SM-THREEWAY-COMPARE-20261226/graph_arm3_split_8080.json`
  （sha256 `7770f036bcf7ab322e95d6ccfbf32f8f72a1655a4bcdc463c82d3566d20c6022`）。
  仅改三处：节点 13 caption/lyrics → 上节儿歌文本；节点 13 与节点 9 seed → `271828`
  （上一轮为 314159，未复用）。
- 其余参数逐字不变：节点 13 `max_duration=120.0`、`cfg_scale=1.7`、`top_k=50`、clip
  `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（type=minimax）；
  节点 9 steps 30、cfg 1.7、euler / simple、denoise 1.0；节点 15 `batch_size` 1、
  `seconds` 连线 `["13", 1]`；节点 6 `minimax_music3_dit_fp16.safetensors`；
  节点 8 `minimax_music3_dav.safetensors`；节点 35 前缀 `audio/audio_minimax_music3`；
  节点 43 `switch=false`。
- 节点链路：13 MiniMaxMusic3TextEncode → 10 ConditioningZeroOut / 15
  EmptyMiniMaxMusic3LatentAudio（seconds 取 13 输出 1）→ 9 KSampler → 12 VAEDecodeAudio
  （43 开关 false 选 12）→ 35 SaveAudio。
- 三臂图（宿主路由字段排除在图外）sha256 终核一致：
  `3e23898fc6a0d4b2d033e4b3ee9cafff3097d0d7d6b66ffebdc7a8791562b70b`
  （`graph_arm1_full_2001.json` / `graph_arm2_full_1101.json` / `graph_arm3_split_8080.json`）。

## 三、前置门（全部通过）

| 门 | 现读 |
|---|---|
| 8080 | `/health` HTTP 200 `{"ok":true}`（`/system_stats`、`/queue` 返回 401 鉴权门，属在岗预期） |
| 1101 / 2001 / 3001 | `/system_stats` HTTP 200；`/queue` `queue_running` 与 `queue_pending` 全空 |
| cond_cache 现状（只读记录，未清盘） | `.work/comfy-split-leg/cache/cond_cache/index.json` `entries` = **4**（`aff76986…`、`7f902746…`、`2a89b753…` sm120 seconds 31.28、`de11ec83…` sm120 seconds 24.44）；本图 seed 271828 + 新文本预期未命中 |

## 四、三臂逐笔事实表

| | 臂 1：全量 2001（sm120） | 臂 2：全量 1101（sm89） | 臂 3：分段 8080（T=2001 / D=1101 / V=3001） |
|---|---|---|---|
| 提交方式 | 直投 `http://127.0.0.1:2001/prompt`（无 key） | 直投 `http://127.0.0.1:1101/prompt`（无 key） | 经 8080 门面 `/comfy/prompt`（指纹 `514c6a7e`） |
| HTTP 受理 / lat_s | 200 / 0.017 s | 200 / 0.016 s | 200 / 0.017 s |
| prompt_id | `b241419c-3b0a-4246-a036-196c4854eb81` | `8be836d1-8f04-4587-8190-f3aecf78de19` | `7a04272531534328b3d3e3efcf1da740` |
| history 终态 | success，completed=true | success，completed=true | 网关 success，completed=true，`close.outcome="done"` |
| execution_cached（关键节点 13/9/15/12） | 仅加载器 `["7"]`，关键节点未命中 | 仅加载器 `["6"]`，关键节点未命中 | T 腿 `["7","13","10"]`——**节点 13 命中执行缓存**（见 §五说明）；D 腿仅 `["6"]`；V 腿仅 `["8"]`；关键节点 9/15/12 均未命中 |
| 产物 | `audio_minimax_music3_00014.flac` | `audio_minimax_music3_00015.flac` | `audio_minimax_music3_00016.flac` |
| ffprobe（flac，44100 Hz，2 声道） | **duration 18.715283 s**，size 1928357 B | **duration 45.789751 s**，size 4293856 B | **duration 18.715283 s**，size 1927184 B |
| AR tqdm 末值 → 实际帧数 → seconds | 2001 日志末值 **470** → 468 帧 → 18.72 s | 1101 日志末值 **1147** → 1145 帧 → 45.80 s | T 腿执行缓存命中，未重跑 AR（探针 scalar 见 §五）；与臂 1 同值 18.72 |

停步口径：日志末值 = 实际帧数 + 2，seconds = 帧数 / 25（同上一轮）。
臂 1：468/25 = 18.72 vs ffprobe 18.715283（差 0.005 s）；臂 2：1145/25 = 45.80 vs
ffprobe 45.789751（差 0.010 s，容器封装舍入量级）——两臂均吻合。

## 五、臂 3 腿级定谳

| 判据 | 读数 |
|---|---|
| 腿级 pid | T 腿 2001：`a09f979d-883f-41d6-9936-d99a49e6d90b`；D 腿 1101：`62f83638-9588-43f5-b19f-637edda4fd14`；V 腿 3001：`653e9bcf-b874-4b0e-b300-c63e2126e2f6` |
| 腿间时序 | T start 1798282328933 → D start 1798282330586 → V start 1798282338206，与分段时序一致 |
| 2001 探针 9121 `scalar` | **`[18.72]`** |
| 1101 D 图节点 15 `seconds` 字面量 | **`18.72`**（history 图内联字面量，`execution_cached` 仅 `["6"]`） |
| 三方吻合 | 探针 scalar 18.72 = D 图 seconds 18.72 = 臂 1 AR 停步 468 帧 / 25 = 18.72 s；ffprobe 18.715283 s 与 18.72 差 0.005 s（容器舍入）——三方吻合 |
| cond_cache 提交后 | entries 4 → **5**，新增 `2e8a8bcd7ec273ca7764b16b`（sm120，scalars `15.seconds=18.72`）——写回已落 |
| T 腿缓存命中说明 | 臂 3 T 腿节点 13 命中 2001 执行缓存（88 ms 完成），因臂 1 同图刚在同宿主跑过、节点 13 输入（caption/lyrics/seed/clip）逐字相同。命中的是 TE 执行结果本身（探针 scalar 仍实读 18.72），非 cond_cache 命中；D 腿 DiT 实跑（9001 latent 输出，约 6.6 s）与 V 腿解码实跑。臂 1↔臂 3 波形对照因此是「同 TE 结果、DiT 跨 sm」的对照，与上一轮（T 腿实跑）口径在 DiT 隔离结论上等价，但 T 腿实跑性本轮未行使——如实登记 |

## 六、三路两两波形对照

度量脚本：`.scratch/TE-SM-NURSERY-THREEWAY-20261226/compare_waves.py`（ffmpeg 解码 mono
float32 44100 Hz，公共重叠段；Pearson 互相关、相对 L2 差、首个 `|a−b|>1e-3` 与 `>1%·max` 发散点）；
原始输出 `wave_compare_3way.txt`。采样量：臂 1 825344（18.715283 s）/ 臂 2 2019328
（45.789751 s）/ 臂 3 825344（18.715283 s）。

| 对 | overlap | Pearson 互相关 | 相对 L2 差 | 首个超阈值发散点 |
|---|---|---|---|---|
| 臂 1（全量 2001, sm120） vs 臂 2（全量 1101, sm89） | 825344 采样（18.715 s） | -0.00061351 | 1.269142 | `>1e-3` 采样点 0（0.000000 s）；`>1%·max` 采样点 53（0.001202 s） |
| 臂 1（全量 2001, sm120） vs 臂 3（分段 T=2001/D=1101/V=3001） | 825344 采样（18.715 s） | **0.99999667** | **0.002582** | `>1e-3` 采样点 20081（0.455351 s）；`>1%·max` 采样点 717534（16.270612 s） |
| 臂 2（全量 1101, sm89） vs 臂 3（分段 T=2001/D=1101/V=3001） | 825344 采样（18.715 s） | -0.00059499 | 1.625080 | `>1e-3` 采样点 0（0.000000 s）；`>1%·max` 采样点 25（0.000567 s） |

## 七、结论

1. **TE 跨 sm 停步发散复现**：新文本、新 seed 271828 下，臂 1（sm120）停步 468 帧 / 18.72 s，
   臂 2（sm89）停步 1145 帧 / 45.80 s——差 677 帧 / 27.08 s，比上一轮（168 帧 / 6.72 s）更大；
   两臂波形自采样 0 起发散（corr≈0，相对 L2 1.269）。输入逐字相同、唯一变量是宿主 sm，
   停步与首采样发散归 TE 段 AR 轨迹跨 sm 发散，与上一轮定性一致且幅度再次证明随种子不可预测。
2. **臂 3 与臂 1 相似度与上一轮同量级（更近）**：corr 0.99999667、相对 L2 0.002582，
   首个 `>1%·max` 发散点在 16.27 s——上一轮为 corr 0.99998315、相对 L2 0.005813、首发散 3.78 s。
   本轮残差更小（0.26% vs 0.58%），与 §五 T 腿命中执行缓存（TE 结果逐字复用）一致；
   DiT 跨 sm 的渐进漂移仍只产生千分之几量级残差，不改停步、不改时长。
3. **三方吻合闭环**：探针 scalar 18.72 = D 图 seconds 18.72 = 臂 1 AR 停步 18.72 s =
   臂 3 ffprobe 18.715283 s（差 0.005 s）；臂 3 与臂 1 时长逐字相同。
4. **未证项**：① 本轮 T 腿命中执行缓存，TE 实跑轨迹未在本轮重新行使（上一轮已实跑证过）；
   臂 1↔臂 3 残差来源未逐项归因（DiT 采样漂移 vs V 腿 3001 解码差异 vs 浮点累积）；
   ② 「同 DiT、TE 跨 sm」反向隔离仍未做（同上一轮未证项 1）；
   ③ 网关 history `close` 面不回显 legs 数组，legs 归属以三宿主腿级图现读定谳（§五）。

## 八、留存清单（`.scratch/TE-SM-NURSERY-THREEWAY-20261226/`）

- `graph_arm1_full_2001.json` / `graph_arm2_full_1101.json` / `graph_arm3_split_8080.json`（三臂图，sha256 一致 `3e23898f…62b70b`）
- `submit_arm1_full_2001.json` / `submit_arm2_full_1101.json` / `submit_arm3_split_8080.json`（HTTP 受理）
- `history_arm1_full_2001.json` / `history_arm2_full_1101.json`（宿主 history 快照）；
  `gateway_history_arm3.json` + `history_2001_arm3.json` / `history_1101_arm3.json` / `history_3001_arm3.json`（臂 3 网关与三腿宿主快照）
- `arm1_full_2001.flac`（1928357 B）/ `arm2_full_1101.flac`（4293856 B）/ `arm3_split_8080.flac`（1927184 B）
  ——宿主原始落点 `C:/Work/ComfyUI-cu130/ComfyUI/output/audio/audio_minimax_music3_00014/15/16.flac`
  与留存副本字节数逐一一致
- `wave_compare_3way.txt`（三对波形对照原始输出）
- `make_graphs.py` / `submit_arm.py` / `collect.py` / `compare_waves.py` / `verify_arm3.py`（脚本，无 key 明文）

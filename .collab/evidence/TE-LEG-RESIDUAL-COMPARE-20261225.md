# 证据报告：分段 TE 段（T 腿）双宿主重跑，单独比较 TE 段残差

- 报告日期：2026-12-25
- 执行席：te-leg-residual-compare（工程师席执行实例）
- 宿主：2001（T 段宿主）/ 1101（D/full 宿主），共用文件系统与同一输出根 `C:\Work\ComfyUI-cu130\ComfyUI\output\`（两宿主 `system_stats.argv` 均无 `--output-directory` 覆盖，默认输出根）
- 提交方式：直投宿主 `/prompt`，绕过 8080 网关，无鉴权、无 key
- 生成上限：2 次（2001 一次 → 1101 一次），已用完 2 次；无剩余投递
- 纪律遵守：零改代码、零改配置、零改模板、零重启/停拉进程、零发 `/free`、零使用 key。唯一写入：留存目录 `.scratch/TE-LEG-RESIDUAL-COMPARE-20261225/` 与本报告。

## 结论（先行）

同 seed 20261225 下，两宿主 TE 段残差**张量级不相同**：

- **正 conditioning（节点 13 直出，9102）**：shape 不同（2001 `(1, 856, 32768)` vs 1101 `(1, 1221, 32768)`）；公共前缀 856 帧逐元素比较完全不等（不等元素 28,018,032 / 28,049,408，max abs diff 156.0，mean abs diff 0.7236，首个不同位置 `(0, 0, 0)`：2001 = -0.44921875，1101 = -0.474609375；856 帧中逐帧完全相等的帧数 0 / 856）。即 TE 段的 AR 采样轨迹自首帧起即分叉。
- **负 conditioning（ConditioningZeroOut 后，9101）**：两份均为全零张量，公共前缀 856 帧逐元素相等（max/mean abs diff 0.0）——属 ConditioningZeroOut 抹零的平凡相等，不构成 TE 采样保真证据。
- **标量层互核一致**：2001 探针 seconds = 34.24，AR 末帧 858 → 实际帧 856 → 856/25 = 34.24 s；1101 探针 seconds = 48.84，AR 末帧 1223 → 实际帧 1221 → 1221/25 = 48.84 s。两宿主各自 AR 末帧与探针 seconds 完全互核，但**两宿主之间停步帧与 seconds 不同**（858 vs 1223；34.24 s vs 48.84 s）。
- **两次均为新鲜执行**：节点 13 与探针 9121 与 SaveConditioning 节点均不在 `execution_cached`（两轮 `execution_cached` 仅含节点 7 CLIPLoader，不在停手名单）。

## 依据工件

- 留存 T 腿图：`.scratch/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225/split_T_graph.json`（1,531 B，sha256 `4fbd1e553afd94f955f4bd399d9b645f22d15bac0d4e4fc17c13e5f5c8960f45`，本次 Bash 实测与任务记载一致）。
- 对比报告：`.collab/evidence/SERIAL-VS-SPLIT-GRAPH-COMPARE-20261225.md`（结论 (A)：图面与 conditioning 搬运均保真；节点 13 六项入参串行 vs T 图逐字相同）。

## 1. 图面核对

`split_T_graph.json` 节点清单（本次 Read 原文）：

| 节点 | class_type | 关键入参 |
|---|---|---|
| 7 | CLIPLoader | `clip_name=minimax_music3_text_encoder_pruned_int8_convrot.safetensors`，`type=minimax`，`device=default` |
| 13 | MiniMaxMusic3TextEncode | `clip=["7", 0]`；caption / lyrics 原文未改；`seed=0`（改前）；`max_duration=120.0`，`cfg_scale=1.7`，`top_k=50` |
| 10 | ConditioningZeroOut | `conditioning=["13", 0]` |
| 9101 | SaveConditioning | `conditioning=["10", 0]`；`filename_prefix=conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg` |
| 9102 | SaveConditioning | `conditioning=["13", 0]`；`filename_prefix=conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts` |
| 9121 | SaveScalarProbe | `inputs {"value": ["13", 1]}` |

## 2. seed 处理与 diff 证明

为取新鲜执行（seed 0 在两宿主均命中过执行缓存），**仅改节点 13 的 `seed`：0 → 20261225**，其余字节逐字不变。改后图：`.scratch/TE-LEG-RESIDUAL-COMPARE-20261225/te_leg_seed20261225.json`（1,538 B，sha256 `907aa0b108395ee398b3942a64b768268e217a53ede6fff45b23b4ba0d7b8a26`）。

`diff` 原图 vs 改后图（唯一一处变化）：

```
19c19
<    "seed": 0,
---
>    "seed": 20261225,
```

字节数差 +7，与 `0` → `20261225` 的字符差一致。改后图校验：JSON 可序列化、无悬空边（全部 link 目标节点均在图内）、节点 13 seed 确为 20261225。注：这是为取新鲜执行所做的唯一入参变化；跨宿主比较仍为同入参（两宿主均用 seed 20261225 的同一改后图）。

## 3. 前置门实测

投递前复核（任一不过停手）：

| 门 | 2001 | 1101 |
|---|---|---|
| `GET /object_info/SaveScalarProbe` | HTTP 200 | HTTP 200 |
| `GET /queue` running/pending | 均空 | 均空 |
| 改后图可序列化、无悬空边、seed=20261225 | 通过（同图共用） | 通过（同图共用） |

投 1101 前再次复核 1101：`object_info` HTTP 200，queue 均空。两宿主 `system_stats` 确认 ComfyUI 0.44.2。

日志基线（`wc -l`，投前）：`c2001-console.log` 9,307 行；`c1101-console.log` 13,772 行（投 1101 前复测 13,772 行）。输出根经 `system_stats.argv` 确认为默认 `C:\Work\ComfyUI-cu130\ComfyUI\output\`，`conditioning/` 子目录投前不存在，由 SaveConditioning 写入时创建。

## 4. 两次提交逐项读数

### 4.1 2001（第 1 次 / 共 2 次）

- 提交：`POST /prompt` 2001，返回 `{"prompt_id": "8f826393-875b-412c-af48-4b399088e562", "number": 7, "node_errors": {}}`（留存 `submit_2001.json`）。
- `GET /history/8f826393-875b-412c-af48-4b399088e562`：`status_str=success`，`completed=true`；messages：`execution_start` → `execution_cached {"nodes": ["7"]}` → `execution_success`。`outputs` 仅含 `{"9121": {"scalar": [34.24]}}`（SaveConditioning 节点无 history 输出记录，文件名以磁盘产物为准，见下）。
- 缓存判定：`execution_cached` 仅含节点 7（CLIPLoader），**不含节点 13 / 探针 9121 / SaveConditioning 节点** → 新鲜执行，不触发停手。
- 探针：`outputs["9121"]["scalar"]` = **34.24**。
- 日志 `c2001-console.log`：本轮增量段物理行 9308–9312（基线 9307 行后）。AR 进度行 9310（tqdm `\r` 刷新共 405 帧），**末帧 858/3001**，末值行 `AR sampling: 29%|██▊ | 858/3001 [00:51<02:07, 16.76it/s]`；`Prompt executed in 51.52 seconds`（行 9312）。
- 换算互核：实际帧 = 858 − 2 = **856**；时长 = 856 / 25 = **34.24 s**，与探针 34.24 完全一致。
- 产物（`output/conditioning/`，提交后立即复制快照到留存目录，命名 `conditioning_2001_<原文件名>`）：
  - `facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00001_.safetensors`（9102 正），56,099,050 B，sha256 `d0621e4320015d7b106cdede06d72551de400218f93bb985554bfa004b48fefd`
  - `facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg_00001_.safetensors`（9101 负），56,099,050 B，sha256 `240f3e5894c7e7e08c9097ea97f83de0dac17c0858b363770a6490803997193d`

### 4.2 1101（第 2 次 / 共 2 次）

- 提交：`POST /prompt` 1101，返回 `{"prompt_id": "6e4560ff-ec10-47ab-9b4e-d582c3e6f06d", "number": 2, "node_errors": {}}`（留存 `submit_1101.json`）。
- `GET /history/6e4560ff-ec10-47ab-9b4e-d582c3e6f06d`：`status_str=success`，`completed=true`；messages：`execution_start` → `execution_cached {"nodes": ["7"]}` → `execution_success`。`outputs` 仅含 `{"9121": {"scalar": [48.84]}}`。
- 缓存判定：`execution_cached` 仅含节点 7，**不含节点 13 / 探针 9121 / SaveConditioning 节点** → 新鲜执行，不触发停手。
- 探针：`outputs["9121"]["scalar"]` = **48.84**。
- 日志 `c1101-console.log`：本轮增量段物理行 13773–13777（基线 13,772 行后）。AR 进度行 13775（tqdm `\r` 刷新共 203 帧），**末帧 1223/3001**，末值行 `AR sampling: 1223/3001 [00:20<00:29, 59.28it/s]`；`Prompt executed in 21.17 seconds`（行 13777）。
- 换算互核：实际帧 = 1223 − 2 = **1221**；时长 = 1221 / 25 = **48.84 s**，与探针 48.84 完全一致。
- 产物（`output/conditioning/`，提交后立即复制快照，命名 `conditioning_1101_<原文件名>`；`_00002_` 后缀，`_00001_` 为 2001 产物未被覆盖）：
  - `facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00002_.safetensors`（9102 正），80,019,690 B，sha256 `07604e50e891bae99aae7c1b3df1a353e7f1bbe2135e775b617c4c659c1162e1`
  - `facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg_00002_.safetensors`（9101 负），80,019,690 B，sha256 `d6cdacded494f97d26a37c28524f2084765a64a47042548b01f81c0187bc6865`

## 5. 残差张量比较（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`，safetensors 加载）

### 5.1 文件与张量清单

| 文件 | 字节数 | sha256 | 张量键 |
|---|---|---|---|
| `conditioning_2001_..._ts_00001_.safetensors` | 56,099,050 | `d0621e43…48fefd` | `conditioning (1, 856, 32768) bfloat16`（28,049,408 元素）；`conditioning_scale (1, 1, 1) bfloat16` |
| `conditioning_2001_..._ts_neg_00001_.safetensors` | 56,099,050 | `240f3e58…7193d` | 同上（856 帧） |
| `conditioning_1101_..._ts_00002_.safetensors` | 80,019,690 | `07604e50…162e1` | `conditioning (1, 1221, 32768) bfloat16`（40,009,728 元素）；`conditioning_scale (1, 1, 1) bfloat16` |
| `conditioning_1101_..._ts_neg_00002_.safetensors` | 80,019,690 | `d6cdacde…6865` | 同上（1221 帧） |

两对张量键清单一致、dtype 均为 bfloat16；帧维不同（856 vs 1221）源于 AR 停步帧不同（858 vs 1223）。全张量逐元素比较不成立，故按公共前缀 856 帧逐元素比较。

### 5.2 正 conditioning（2001 `_00001_` vs 1101 `_00002_`）

- `conditioning`（公共前缀 `(1, 856, 32768)`）：**不完全相等**。
  - max abs diff = **156.0**；mean abs diff = **0.7236152291297913**。
  - 不等元素数 **28,018,032 / 28,049,408**（99.89%）。
  - 首个不同位置：`(帧 0, 通道 0)`：2001 值 **-0.44921875**，1101 值 **-0.474609375**。
  - 首个不同帧 0、末个不同帧 855（全部 856 帧均不同）；公共帧中逐帧完全相等的帧数 **0 / 856**。
  - 抽查帧级 diff：帧 0 max 0.453125 / mean 0.01421；帧 1 max 0.5 / mean 0.01492；帧 100 max 62.1875 / mean 0.71852；帧 855 max 28.625 / mean 0.70371（分叉自首帧起即存在，后段发散放大）。
- `conditioning_scale`：2001 = [1.0]，1101 = [1.0]，完全相等。

### 5.3 负 conditioning（2001 `_00001_` vs 1101 `_00002_`，ConditioningZeroOut 后）

- `conditioning`（公共前缀 `(1, 856, 32768)`）：**完全相等**，max abs diff = 0.0，mean abs diff = 0.0，不等元素 0 / 28,049,408。
- 核查：2001 负 conditioning 全量元素均为零（非零元素 0 / 28,049,408）；1101 负 conditioning 全量非零元素亦为 0。相等系 ConditioningZeroOut 抹零的平凡结果，不反映 TE 采样一致性。
- `conditioning_scale`：2001 = [0.0]，1101 = [0.0]，完全相等。

## 6. 结论与口径说明

1. **同 seed 20261225 下两宿主 TE 段残差张量级不相同**：正 conditioning 长度与逐元素内容均不同（停步帧 858 vs 1223，公共前缀 856 帧 99.89% 元素不等）。两宿主的 AR 采样轨迹在相同入参下并不收敛于同一停步点，TE 段输出跨宿主不可视为确定性复现。
2. 两次执行均为新鲜执行（`execution_cached` 仅含节点 7），AR 末帧换算（末值 − 2）与探针 seconds 在两宿主各自内部完全互核；**seconds 相等未被用作残差相等的代理**——本报告残差结论以张量逐元素比较为准。
3. 负 conditioning 的相等为 ConditioningZeroOut 结构性抹零所致，单独报告，不计入 TE 保真判定。
4. 本轮仅重跑 TE 段（T 腿图），未跑 DiT/VAE/KSampler，未走网关；生成上限 2 次已用完，无剩余投递。

## 7. 留存清单（`.scratch/TE-LEG-RESIDUAL-COMPARE-20261225/`）

| 文件 | 字节数 | sha256 |
|---|---|---|
| `te_leg_seed20261225.json` | 1,538 | `907aa0b108395ee398b3942a64b768268e217a53ede6fff45b23b4ba0d7b8a26` |
| `submit_2001.json` | 94 | `46a9f9dcfc3fb728ff2cf6fdaf71bd9762f1ff3800f3a4d68ad503b7be6af9b2` |
| `submit_1101.json` | 94 | `6ff5ac628685c5e50a17e3030b927e3aed737307232592829a31f2f3bbe7c073` |
| `history_2001_8f826393.json` | 1,971 | `2a76232cba1ac42b014ac771d754a81d883e52192fa04fba9e0aea89122ac85a` |
| `history_1101_6e4560ff.json` | 1,971 | `770c300d2bb695818aee7dcc668ce270ad3df6412b1b02288fcf60fa1ac0929e` |
| `conditioning_2001_facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00001_.safetensors` | 56,099,050 | `d0621e4320015d7b106cdede06d72551de400218f93bb985554bfa004b48fefd` |
| `conditioning_2001_facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg_00001_.safetensors` | 56,099,050 | `240f3e5894c7e7e08c9097ea97f83de0dac17c0858b363770a6490803997193d` |
| `conditioning_1101_facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00002_.safetensors` | 80,019,690 | `07604e50e891bae99aae7c1b3df1a353e7f1bbe2135e775b617c4c659c1162e1` |
| `conditioning_1101_facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg_00002_.safetensors` | 80,019,690 | `d6cdacded494f97d26a37c28524f2084765a64a47042548b01f81c0187bc6865` |

注：`history_*.json` 为 `GET /history/<prompt_id>` 原始回执（1971 B 各，含完整 prompt 回显）；`submit_*.json` 为 `POST /prompt` 返回体（94 B 各）。

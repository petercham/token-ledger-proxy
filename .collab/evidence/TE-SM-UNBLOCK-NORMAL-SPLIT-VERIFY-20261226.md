# TE-SM-UNBLOCK 正常分段验证证据件（2026-12-26）

验证席：normal-split-verify。HEAD f12fcf36b34fe4aa5f389cb1983750effb04e7a9（去拦代码已入链）。
8080 PID 92604 已加载。零进程操作、零代码/配置修改、零重试（两笔提交各一次 POST /comfy/prompt）。
明文 key 全程未打印、未落盘：仅记来源文件 `data/direct-keys.json`（平铺形制 `{"<raw key>": "<label>"}`
真源 gateway/keyauth.py:26-27，key 在键名）与指纹 `key_len=42`、`key_sha256[:12]=514c6a7ec37a`、
台账 fp `514c6a7e`。首次取键误取 `_usage` 文本值（len 234）致 HTTP 401，修正为取键名后重发——
**该 401 为鉴权前置，非提交受理失败，未计入两笔实测提交**。

## 一、前置只读核验

| 核验项 | 实测 |
|---|---|
| 提交图 sha256 | `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（与任务给定全等） |
| 提交图节点 | 6 UNETLoader / 7 CLIPLoader / 8 VAELoader / 9 KSampler / 10 ConditioningZeroOut / 12 VAEDecodeAudio / 13 MiniMaxMusic3TextEncode / 15 EmptyMiniMaxMusic3LatentAudio / 35 SaveAudio / 42 VAEDecodeAudioTiled / 43 ComfySwitchNode；seed 均 0 |
| 端口存活 | 8080 LISTENING PID 92604；1101 PID 22464 / 2001 PID 75644 / 3001 PID 61892 均 LISTENING；`/queue` 均 HTTP 200 且三宿主队列空；8080 `/system_stats` 无 key HTTP 401（鉴权正常） |
| cond_cache 索引 | `.work/comfy-split-leg/cache/cond_cache/index.json`（`__v__=1`，entries=17），含指纹 `2a89b75336ee5c5e6e48dbae`（保温件 neg/pos 均在盘） |

## 二、清盘（dry-run → apply）

注意：工具默认 `env.work_dir()` 解析 `.work/cache/cond_cache/`（缺位）。实索引在
`.work/comfy-split-leg/cache/cond_cache/`（网关进程 GATEWAY_WORK 指向处）。以
`GATEWAY_WORK=<仓根>/.work/comfy-split-leg` 环境变量对准真实索引执行（只用工具文档化
的 env 旋钮，未改任何代码）。

dry-run 原文（命中恰 1 条，EXIT=0）：
```
[condcache-purge] --fp 按指纹点删模式 fp=2a89b75336ee5c5e6e48dbae（不连带毒清单）
[condcache-purge] DRY-RUN 待删 fp=2a89b75336ee5c5e6e48dbae keys=[('negative', '...facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors'), ('positive', '...facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors')] ts=1798253128
[condcache-purge] dry-run 零删＝实删须显式旗标 --apply
```
apply 原文（EXIT=0）：
```
[condcache-purge] purged fp=2a89b75336ee5c5e6e48dbae（条目件具名点删＋index 摘行）
[condcache-purge] 实删复核：删除 1 条、复核 entries=16（减 1）
[condcache-purge] 实删完成：fp=['2a89b75336ee5c5e6e48dbae']
```
复核：entries 17→16、目标指纹缺位、neg/pos 保温件均不存在。只动 cond_cache，未动
ditout_cache / reflatent_cache。

## 三、第一笔提交（未命中侧）

- 受理：HTTP 200，prompt_id `1742b4aba58f481cbb2e3f8c80f4931b`（2026-12-26 12:31:01）。
- 终态：8080 history `status_str=success, completed=true`，`close.outcome=done`；
  outputs 节点 35 → `audio/audio_minimax_music3_00008.flac`。
- 腿序列（按宿主 history 时间戳顺序）：
  - **T 腿 → 2001**：子 prompt `2c4aafcd-49b5-4abe-a9b0-dd0066022e1b`，12:31:02 起、
    12:31:24 毕（12.475s），图含 7 CLIPLoader / 13 MiniMaxMusic3TextEncode /
    10 ConditioningZeroOut / 9101·9102 SaveConditioning（前缀 `facade_cfp_2a89b75336ee5c5e6e48dbae`）
    / 9121 SaveScalarProbe；outputs `{"9121": {"scalar": [31.28]}}`；
    `execution_cached` 仅 `['7']`（CLIPLoader），**13/10/9101/9102/9121 真实执行**——
    T 腿真实下发、非缓存命中。
  - **D 腿 → 1101**：子 prompt `76736250-9686-4e16-adf0-a19dbf5cf28e`，12:31:15 起、
    12:32:31 毕（55.76s），图含 UNETLoader/KSampler/EmptyMiniMaxMusic3LatentAudio/
    ConditioningLoader×2/SaveLatent；`execution_cached` 仅 `['6']`；outputs
    `facade_1742b4aba58f_ab_00001_.latent`（文件名前缀带上游 prompt_id，链路可证）。
  - **B 腿 → 3001**：子 prompt `5d0c4a9d-d6cc-42ae-bbb0-ef16f771d6d9`，12:32:13 起、
    12:32:13 毕（2.002s），图含 VAELoader/VAEDecodeAudio(+Tiled)/ComfySwitchNode/
    LoadLatent/SaveAudio；`execution_cached` 仅 `['8']`；outputs 同名
    `audio_minimax_music3_00008.flac`。
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00008.flac`
  7,360,947 字节；ffprobe `duration=65.190023`、`bit_rate=903321`（> 0 ✓）。
- 缓存状态（记录，不作失败判据）：cond_cache 仍 16 条、目标指纹缺位（T 腿执行后未回写
  索引——如实记录）；ditout_cache entries=64、目标指纹不在册；reflatent_cache 无
  index.json（形制缺位，如实记录）。
- 宿主 history 按上游 prompt_id 直查均 HTTP 200 空体 `{}`——分段腿用各自子 prompt_id，
  上述三腿按时间戳 + 图形制 + latent 文件名前缀归属。

## 四、第二笔提交（命中侧对照，不重清盘，同一提交图）

- 受理：HTTP 200，prompt_id `0b962a09e5044886ba81773f8e9c18e3`（2026-12-26 12:47:26）。
- 终态：8080 history `status_str=success, completed=true`，`close.outcome=done`；
  outputs 节点 35 → `audio/audio_minimax_music3_00009.flac`（ffprobe duration=65.190023，
  size=7,360,947，> 0 ✓）。
- 腿序列实测（与任务期望"cond_cache 命中、T 腿零提交、仅 D+B"**不符**，如实记录）：
  - **T 腿 → 2001 仍有提交**：子 prompt `6296e3d4-12f8-40bf-894b-3e3e163f6866`，
    12:47:26 起、12:47:26 毕（**4ms**），图与第一笔 T 腿同形制（7/13/10/9101/9102/9121，
    同指纹前缀 `facade_cfp_2a89b75336ee5c5e6e48dbae`），outputs 同 `scalar [31.28]`；
    但 `execution_cached` = `['7', '13', '10', '9101', '9102', '9121']`——**全部节点
    execution_cached 零算力**（ComfyUI 执行缓存全命中收敛，非 cond_cache 保温件复用；
    此时 cond_cache 目标指纹仍缺位、保温件在盘不存在）。
  - **D 腿 → 1101**：子 prompt `220ab5f4-e02f-4b5d-9519-a304b68931d0`，12:47:28 起、
    12:48:26 毕（56.97s）；`execution_cached` 空 `[]`；outputs
    `facade_0b962a09e504_ab_00001_.latent`（前缀带上游 prompt_id）。
  - **B 腿 → 3001**：子 prompt `c7519073-286c-43bd-9c76-f023916e27ad`，12:48:27 起、
    12:48:27 毕（2.21s）；`execution_cached` 仅 `['8']`；outputs 同名 00009.flac。
- 归因（证据面）：第二笔 T 腿未"零提交"，而是以全节点 execution_cached 形态提交到
  2001 并在 4ms 内收敛——与第一笔执行后 2001 宿主执行缓存留存一致。cond_cache
  两笔期间均未回写目标指纹（entries 恒 16）。命中侧期望的 cond_cache 命中路径未在
  本次实测中呈现；本票零改参数、零换图、零重试，按实测记录。

## 五、两笔对照表

| 面 | 第一笔 未命中侧 | 第二笔 命中侧对照 |
|---|---|---|
| prompt_id | 1742b4aba58f481cbb2e3f8c80f4931b | 0b962a09e5044886ba81773f8e9c18e3 |
| 受理 | HTTP 200 | HTTP 200 |
| 终态 | success / completed / close=done | success / completed / close=done |
| T 腿 → 2001 | 有，12.475s，cached 仅 [7]，真实执行 | 有，4ms，cached 全部 6 节点，零算力收敛 |
| D 腿 → 1101 | 有，55.76s，cached 仅 [6] | 有，56.97s，cached [] |
| B 腿 → 3001 | 有，2.002s，cached 仅 [8] | 有，2.21s，cached 仅 [8] |
| 产物 | audio_minimax_music3_00008.flac，65.190023s | audio_minimax_music3_00009.flac，65.190023s |
| cond_cache | 清盘后 16 条，执行后未回写 | 16 条，目标指纹缺位 |

## 六、observe 归因行

`_te_sm_observe`（split_gateway.py:3728）归因行经 stdout `print(..., flush=True)`
输出（前缀 `[gateway] te-sm-adapt observe ...`），8080 由看门狗 CREATE_NEW_CONSOLE
拉起、不落文件。落盘面（data/*.log、gate-events、requests 账本）grep `te-sm-adapt`
零命中。**落盘面缺位**：本轮无法读到归因行原文，不假报。`close.outcome=done`
与三腿真实下发属执行面证据，与 observe 观测面互不替代。

## 七、结论

- 未命中侧：**通过**——清盘后同图完整三腿齐发（T→2001 真实执行 12.475s、
  D→1101 55.76s、B→3001 2.002s），终态 done、产物 65.190023s、execution_cached
  仅 loader 节点，排除执行缓存假阳性。
- 命中侧对照：**与期望不符**——T 腿仍提交到 2001（全节点 execution_cached 零算力
  4ms 收敛），cond_cache 目标指纹两笔期间均未回写；D+B 腿正常、终态 done。
  按硬纪律如实记录，不换图/不重演/不补测。
- 未做任何进程操作、代码/配置修改；清盘仅动指纹 2a89b75336ee5c5e6e48dbae 一条。

原始取证件：`.scratch/TE-SM-UNBLOCK-NORMAL-SPLIT-VERIFY-20261226/`（history-miss.json、
history-hit.json、submit-miss.log、submit-hit.log、submit_and_poll.py）。

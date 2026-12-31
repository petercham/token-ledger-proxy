# MUSIC3 分段标量回传真机实跑验证（第 8 轮·cond_cache 命中侧消费 scalars）— 证据（2026-12-25）

- 执行席：music-verify8-hit-side（命中侧真机验证席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V）；网关 8080
- 入链依据：VERIFY7 证据 `MUSIC3-SPLIT-SCALAR-RETURN-VERIFY7-20261225.md`（8,963 B）——清盘 2a89 后未命中路 prompt_id `24ba9756338c4e6f9aa0b14844275675`，T 腿探针 `9121` 读回 `scalar: [31.28]`、1101 节点 15 `seconds: 31.28`、产物 `audio_minimax_music3_00032.flac` ffprobe 31.277279 s、index.json 2a89 重建带 `scalars: {"15.seconds": 31.28}`（ts=1798183435，entries=17）。
- 提交图：`.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`（sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`）；提交脚本形制沿 VERIFY7 `submit_once.py`，key 仅环境变量 / 请求头。
- 凭据：指纹 `514c6a7e`（label「机主」，sha256 前 8 位已现算核对）——明文仅运行时读入环境变量、只进请求头，**本证据零明文 key**。生成上限 1 次、零改代码、零改 config 业务键、零重启 / 停拉任何进程、零 push；未发 `/free` / `/interrupt`。

## 判定总览

**命中侧消费达成。** 唯一 1 次提交（prompt_id `8b33d66fc4864adcbf1204aed24c17cb`）走 cond_cache **命中侧**：计量册 close `outcome=done`、`legs=[["D", 1101], ["B", 3001]]`（**不含 T**，lat_s=4.0，submit→close 4 s，命中侧省 T 腿实证）；2001 /history 末条仍为 VERIFY7 的 `ee8fd33f…`（零新增提交）；1101 新末条节点 15 `seconds: 31.28` 字面量（与缓存 `scalars` 逐值一致，非探针新读——2001 未提交即无探针读回）；产物 `audio_minimax_music3_00033.flac` ffprobe 时长 `31.277279` s（与 31.28 差 0.003 s，容差 2 s 内）；index.json 2a89 `scalars` **零漂移**（仍 `{"15.seconds": 31.28}`）、ts 刷新 1798183435 → **1798183997**（= 本轮 submit ts，命中侧刷新形制）。VERIFY6 时命中侧因 scalars 缺位炸穿 `shape cache scalar miss @15.seconds`——本轮命中侧正常消费 `_scalars_to_rewrites` 改写 D 图，红点闭合。

## 1. 只读基线（提交前，15:32 左右）

| 项 | 现读 | 预期 / 判定 |
|---|---|---|
| `index.json` entries | 17 | 17 ✓ |
| `2a89b75336ee5c5e6e48dbae` | 在册，keys=[negative, positive]，bytes=102498772，sig=null，ts=**1798183435**，**scalars={"15.seconds": 31.28}** | 与 VERIFY7 §6 逐值一致 ✓ |
| 2001 /history 末条 | `ee8fd33f-60ba-4454-bf4a-1dc36563a398`（success/completed，count=4） | 仍为 VERIFY7 T 腿条目 ✓ |
| 1101 /history 末条 | `a9e28664-7a2f-481a-a11e-835f98e25bfc`（success/completed，count=3），节点 15 `seconds: 31.28` 字面量 | 与 VERIFY7 §5 ② 一致 ✓ |
| 3001 /history 末条 | `fadba2bb-4113-45f8-a7e2-7960d4e64d60`，产物 `audio_minimax_music3_00032.flac` | 与 VERIFY7 §5 ③ 一致 ✓ |
| GPU1 free | 18,921 MiB（total 24,564 / used 5,218）；GPU0 free 26,922 MiB | ≥ 16,384 ✓ |
| 三宿主 /queue | 2001 / 1101 / 3001 均 `{"queue_running": [], "queue_pending": []}` | 全空 ✓ |
| 2001 SaveScalarProbe | HTTP 200 | ✓ |
| 8080 /health | HTTP 200；PID **87764**（netstat 监听确认） | 与 VERIFY7 预期一致 ✓ |
| 提交图 sha256 | `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f` | 逐字节核对 ✓ |
| 计量册末行 | VERIFY7 close（ts=1798183450，legs T/D/B） | 无其他中间提交 ✓ |

基线全数与预期一致 → 进入前置门。

## 2. 前置门（提交前）

| 门 | 读数 |
|---|---|
| GPU1 free | 18,921 MiB ≥ 16,384 ✓ |
| 1101 / 2001 / 3001 /queue | 均空 ✓ |
| 2001 SaveScalarProbe | HTTP 200 ✓ |
| 8080 PID | 87764 ✓ |

四门全达标 → 执行唯一 1 次提交。

## 3. 提交（唯一 1 次）

- 提交时刻：2026-12-25 15:33:17（计量册 submit ts=1798183997）；prompt_id：**`8b33d66fc4864adcbf1204aed24c17cb`**
- 受理响应：HTTP 200 `{"prompt_id": "8b33d66fc4864adcbf1204aed24c17cb", "node_id": "8b33d66fc4864adcbf1204aed24c17cb"}`
- 提交脚本：`.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY8-20261225/submit_once.py`（VERIFY7 形制，key 仅进环境变量 / 请求头）。
- 计量册 `data/comfy-split-leg/facade_task_metering.jsonl`：
  ```
  {"ts": 1798183997, "leg": "submit", "prompt_id": "8b33d66fc4864adcbf1204aed24c17cb", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
  {"ts": 1798184001, "leg": "close", "prompt_id": "8b33d66fc4864adcbf1204aed24c17cb", "outcome": "done", "lat_s": 4.0, "legs": [["D", 1101], ["B", 3001]], "gpu_s_norm": 4.1}
  ```
  **legs 不含 T**（D/B 两腿形态），outcome=done，lat_s=4.0（对比未命中路 VERIFY7 lat_s=76.3，省去 T 腿 + 写缓存实证）✓

## 4. 三判据逐枚读数

### 判据 ① T 腿零提交：2001 /history 末条不变 —— ✓ 达成

- 提交后 2001 /history count=4，末条仍为 **`ee8fd33f-60ba-4454-bf4a-1dc36563a398`**（success/completed）——与基线逐字相同，**零新增提交**。2001 本轮未被提交，故无 `9121` 新探针读回，1101 节点 15 的 31.28 只能源自 cond_cache `scalars` 消费。

### 判据 ② 1101 新末条节点 15 `seconds: 31.28` 字面量 —— ✓ 达成

- 1101 /history 新末条 `64b7a6ea-2b40-4eee-9c49-b7d7b36a8eae`（success/completed，count 3→4）：节点 `15 EmptyMiniMaxMusic3LatentAudio inputs: {"batch_size": 1, "seconds": 31.28}` —— **字面量 31.28**，与 index.json 2a89 `scalars["15.seconds"]` 逐值一致。
- D 图含 `9111/9112 ConditioningLoader`（加载 2a89 缓存保温件）+ `9001 SaveLatent`，无 T 腿 SaveConditioning / 探针节点 —— 命中侧直接用缓存标量改写 D 图实证。

### 判据 ③ 产物 flac 落盘 + ffprobe 时长 —— ✓ 达成

- 3001 /history 新末条 `14483045-c74f-4e60-a864-fb24bb15396e`（success/completed，count 30→31）：节点 `35 SaveAudio` 落 `audio/audio_minimax_music3_00033.flac`。
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00033.flac`，3,369,772 字节；ffprobe `format.duration` = **31.277279 s**（与 scalar 31.28 差 0.003 s，容差 2 s 内）✓

## 5. 关键增量：index.json scalars 零漂移 + ts 刷新 —— ✓ 达成

- 提交后 index.json 现读：entries=17（不变），2a89 条目：
  ```json
  {
   "keys": {"negative": "…facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors",
            "positive": "…facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors"},
   "bytes": 102498772, "sig": null,
   "scalars": {"15.seconds": 31.28},
   "ts": 1798183997
  }
  ```
- `scalars` 与基线**逐值零漂移**；ts 由 1798183435（VERIFY7 写回值）刷新为 **1798183997**（= 本轮 submit ts）——命中侧 `cond_cache_scalars_lookup` 消费后刷新 ts 的形制坐实。未手改 index.json。

## 6. 硬约束自证

- 生成上限 1 次：全程仅 1 次 `/comfy/prompt` 提交（15:33:17）；计量册本轮 submit/close 各一行，三判据全绿，无补提。
- 零改代码、零改 config 业务键：仅运行提交脚本；宿主 1101/2001/3001 全程未触碰，未发 `/free` / `/interrupt`；8080 未停拉（PID 87764 全程在位）。
- 零明文 key：key 仅运行时按指纹 `514c6a7e` 从 `data/direct-keys.json` 读入环境变量进请求头，脚本与本证据只记指纹。
- 未 commit、未 push。

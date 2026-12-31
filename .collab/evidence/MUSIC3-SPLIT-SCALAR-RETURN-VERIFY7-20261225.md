# MUSIC3 分段标量回传真机实跑验证（第 7 轮·清盘后冷缓存未命中路）— 证据（2026-12-25）

- 执行席：music-verify7-purge-run（清盘 + 真机实跑席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V）；网关 8080
- 入链依据：`ba3fe8e`（TK-MAINT-CONDCACHE-PURGE-FP-20261225-1，`condcache_purge_tool.py --fp` 按指纹点删，独立验收通过）；豁免修复 `e4a61bf`（2026-12-25 13:30:11）已装载。
- 凭据：指纹 `514c6a7e`（label「机主」）——明文仅从 `data/direct-keys.json` 运行时按指纹读入环境变量、只进请求头，**本证据零明文 key**。生成上限 1 次、零改代码、零改 config 业务键、零重启宿主、零 push；8080 全程未触碰（看门狗重拉 PID 87764 只读确认）。

## 判定总览

**清盘 + 三锚点全部达成。** 唯一 1 次提交（prompt_id `24ba9756338c4e6f9aa0b14844275675`）走冷缓存未命中路：2001 T 腿 `9121 SaveScalarProbe` 读回 TE 实际 seconds `31.28`（≠ 120.0）、1101 D 图节点 15 `seconds` 改写为字面量 `31.28`、legs `[["T", 2001], ["D", 1101], ["B", 3001]]`，产物 `audio_minimax_music3_00032.flac` ffprobe 时长 `31.277279` s（与 31.28 换算差 0.003 s，容差 2 s 内）；关键增量：`cond_cache` index.json 重建 2a89 条目且带 `scalars` 子面 `{"15.seconds": 31.28}`（与探针读回逐值一致）。VERIFY6 的 `shape cache scalar miss @15.seconds` 红点已消除，未命中路写 scalars 路径真机坐实。

## 1. 只读基线（清盘前）

| 项 | 现读 |
|---|---|
| `index.json` entries | 18 |
| `2a89b75336ee5c5e6e48dbae` | 在册，keys=[negative, positive]，ts=1798177956（2026-12-25 13:52:36 命中刷新值），bytes=102498772，sig=null，**scalars 缺位** |
| 其余 17 条 | 全无 scalars（与 VERIFY6 / 调查报告 §1.1 基线一致） |
| 保温件 | `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors` 各 51,249,386 字节，mtime 2026-12-24 21:00:05 |
| GPU1 free | 23,657 MiB（total 24,564 / used 482） |
| 三宿主 /queue | 2001 / 1101 / 3001 均 `{"queue_running": [], "queue_pending": []}` |
| 2001 SaveScalarProbe | HTTP 200 |
| 8080 /health | 200 `{"ok":true}`；PID 87764，启动 2026-12-25 15:11:54（晚于入链 ba3fe8e 时点） |
| 提交图 | `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json` sha256 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f` ✓ |
| HEAD | `ba3fe8e` |

基线与停手回执一致，无异常 → 进入清盘。

## 2. 清盘（dry-run → --apply）

- dry-run：`GATEWAY_WORK=data/comfy-split-leg C:/Work/ComfyUI-cu130/python/python.exe gateway/plugins/comfy_split/condcache_purge_tool.py --fp 2a89b75336ee5c5e6e48dbae`（exit 0）
  - 清单：`--fp 按指纹点删模式 fp=2a89b75336ee5c5e6e48dbae（不连带毒清单）`；`DRY-RUN 待删 fp=2a89b75336ee5c5e6e48dbae keys=[('negative', '…facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors'), ('positive', '…facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors')] ts=1798177956`；`dry-run 零删＝实删须显式旗标 --apply`
  - index.json mtime 前后均为 1798177956.5719304（零变）✓
- --apply：同命令加 `--apply`（exit 0）：`purged fp=2a89b75336ee5c5e6e48dbae（条目件具名点删＋index 摘行）`；`实删复核：删除 1 条、复核 entries=17（减 1）`
- 删后复核：2a89 条目消失；两枚保温件不存在；entries=17；其余 17 条 ts/keys/bytes/sig 与清盘前快照（`.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY7-20261225/pre_purge_other17.json`）**零漂移**；index 合法 JSON（`__v__`=1）。清盘全程零 HTTP、零提交。

## 3. 前置门复核（清盘后、提交前）

| 门 | 读数 |
|---|---|
| GPU1 free | 23,657 MiB（total 24,564 / used 482）≥ 16,384 ✓ |
| 1101 / 2001 / 3001 /queue | 均空 ✓ |
| 2001 SaveScalarProbe | HTTP 200 ✓ |
| 8080 PID | 仍为 87764（启动 2026-12-25 15:11:54）✓ |

## 4. 提交（唯一 1 次）

- 提交时刻：2026-12-25 15:23:04 左右（计量册 submit ts=1798183374）；prompt_id：**`24ba9756338c4e6f9aa0b14844275675`**
- 受理响应：HTTP 200 `{"prompt_id": "24ba9756338c4e6f9aa0b14844275675", "node_id": "24ba9756338c4e6f9aa0b14844275675"}`
- 提交图：复用 VERIFY6 `submit_graph.json` 原图，sha256 逐字节核对 `1d7d4574…f0f`；提交脚本 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY7-20261225/submit_once.py`（VERIFY6 形制：key 仅进环境变量 / 请求头）。
- 计量册 `data/comfy-split-leg/facade_task_metering.jsonl` 行 135242-135243：
  ```
  135242: {"ts": 1798183374, "leg": "submit", "prompt_id": "24ba9756338c4e6f9aa0b14844275675", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
  135243: {"ts": 1798183450, "leg": "close", "prompt_id": "24ba9756338c4e6f9aa0b14844275675", "outcome": "done", "lat_s": 76.3, "legs": [["T", 2001], ["D", 1101], ["B", 3001]], "gpu_s_norm": 78.1}
  ```
- 注：8080 `/history` 与 `/history/{pid}` 本轮均返 404（网关 history 路由不在该形制），故三锚点取证改用三宿主 `/history` 最新条目（按插入序末条，create_time 与计量册 submit 时点吻合）+ 计量册 + index.json 现读；宿主侧三条 prompt_id 分别为 T `ee8fd33f…`、D `a9e28664…`、B `fadba2bb…`。

## 5. 三锚点逐项读数

### 锚点 ① 2001 T 腿提交 + 912<n> 探针读回 TE 实际 seconds —— ✓ 达成

- 2001 最新 history `ee8fd33f-60ba-4454-bf4a-1dc36563a398`（success / completed）：注入 `9121 SaveScalarProbe value: ["13", 1]`；`outputs: {"9121": {"scalar": [31.28]}}`。**31.28 ≠ 120.0** ✓
- T 图含 `9101/9102 SaveConditioning`（filename_prefix `…facade_cfp_2a89b75336ee5c5e6e48dbae_ts{,_neg}`），cond 面值与 cfp 一致。

### 锚点 ② 1101 D 图节点 15 seconds 改写为探针值 —— ✓ 达成

- 1101 最新 history `a9e28664-7a2f-481a-a11e-835f98e25bfc`（success / completed）：节点 `15 EmptyMiniMaxMusic3LatentAudio inputs: {"batch_size": 1, "seconds": 31.28}` —— **字面量 31.28**，与探针读回逐值一致（原图连线态 `["13", 1]` 已改写）。
- D 图经 `9111/9112 ConditioningLoader` 加载 `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors`；`9001 SaveLatent` 落 `facade_24ba9756338c_ab_00001_.latent`（filename 含本轮网关 prompt_id 前缀 `24ba9756338c`）。

### 锚点 ③ legs 含 T/D/B 三腿、产物 flac 落盘 + ffprobe 时长 —— ✓ 达成

- 计量册 close：`legs: [["T", 2001], ["D", 1101], ["B", 3001]]`，outcome=done，lat_s=76.3 ✓
- 3001 最新 history `fadba2bb-4113-45f8-a7e2-7960d4e64d60`（success / completed）：`9002 LoadLatent` 加载 D 腿 latent → `35 SaveAudio` 落 `audio/audio_minimax_music3_00032.flac`。
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00032.flac`，3,369,772 字节；ffprobe `format.duration` = **31.277279 s**（与 scalar 31.28 差 0.003 s，容差 2 s 内）✓

## 6. 关键增量：cond_cache scalars 子面写回 —— ✓ 达成

- 提交后 index.json 现读：entries=17、2a89 present=True。构成复核（对清盘前快照逐键比对）：快照其余 17 枚中 `c0114fb5d050f2d8abcd3b71` 已不在当前 index（该条目于本轮未命中路搬运 / 缓存维护中被淘汰，属运行时缓存自管面、非本席清盘删面——本席 --apply 删面仅 2a89，§2 复核已实证），其余 16 枚 ts/keys 零漂移；2a89 为本轮未命中路重建条目。
- 2a89 条目现读：
  ```json
  {
   "keys": {"negative": "…facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors",
            "positive": "…facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors"},
   "bytes": 102498772, "ts": 1798183435, "sig": null,
   "scalars": {"15.seconds": 31.28}
  }
  ```
- 保温件两枚已重建（各 51,249,386 字节）；`scalars["15.seconds"] = 31.28` 与锚点①探针读回 `9121 scalar [31.28]` **逐值一致** ✓。未命中路分叉② `cond_cache_store` 写 scalars 子面真机坐实，VERIFY6 命中侧炸穿路径已闭合（下一轮同图应走命中侧 `_scalars_to_rewrites` 消费子面，本轮未再提交验证）。

## 7. 硬约束自证

- 生成上限 1 次：全程仅 1 次 `/comfy/prompt` 提交（15:23）；三锚点全绿，无补提。
- 零改代码、零改 config 业务键：仅运行既有 `condcache_purge_tool.py --fp/--apply` 与提交脚本；宿主 1101/2001/3001 全程未触碰，未发 `/free` / `/interrupt`；8080 未停拉。
- 零明文 key：key 仅运行时按指纹 `514c6a7e` 从 `data/direct-keys.json` 读入环境变量进请求头；本证据与 `.scratch/` 临时件只记指纹。
- 清盘删面恰 2a89 一条：dry-run 清单 + --apply 复核 + 其余 17 条零漂移三重实证；未手改 index.json。
- 未 commit、未 push。

# MUSIC3 串行基线补跑 + VERIFY8 D 腿缓存回查（证据件）

- 日期：2026-12-25
- 席位：music-serial-baseline-verify（真机验证席，串行单席独占执行）
- 仓库：`C:\Work\Projects\token-ledger-proxy`；宿主：1101（D/full）、2001（T）、3001（V）；网关 8080
- 纪律：只跑测试、只写证据；零代码改动、零模板改动；不 commit、不 push；未杀/启/重启任何进程；未发 `/free`、`/interrupt`；开关仅本轮内 false→提交→true，收尾已恢复 true 并读回确认。

## 一、只读基线（提交前）

| 项 | 读数 |
|---|---|
| `plugin_declaration.json` `split_switch.value` | `true`（行 136-138） |
| 1101 `/queue` | running=0 pending=0 |
| 2001 `/queue` | running=0 pending=0 |
| 3001 `/queue` | running=0 pending=0 |
| `nvidia-smi` GPU1（RTX 4090） | used 336 MiB / free 23803 MiB / total 24564 MiB |
| 提交图 `…VERIFY6…/submit_graph.json` sha256 | `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（与派单给定一致） |
| `c1101-console.log` 增量锚 | 13547 行 / 1832259 字节 |
| 开关路由现读确认 | `POST /comfy/admin/split-switch`，body `{"value": bool}`（`split_gateway.py` `h_admin_switch` 行 7237-7295）；key 闸与提交面同闸 |

## 二、VERIFY8 D 腿缓存回查（只读结论）

计量册 `facade_task_metering.jsonl` 同 `wf_sig=276c925f3487d03e` 共 5 次 submit，全部 `kind_task: "split"`；串行（passthrough）此前零提交：

| ts | prompt_id(前 8) | kind_task | close lat_s | legs |
|---|---|---|---|---|
| 1798143093 | `cdcac1fe` | split | — | — |
| 1798174526 | `376ab25f` | split | — | — |
| 1798177956 | `1810d095` | split | 0.1 error | [] |
| 1798183374 | `24ba9756` | split | 76.3 | T/D/B |
| 1798183997 | `8b33d66f` | split | **4.0** | D/B |

VERIFY8（`8b33d66f`）：submit ts 1798183997（15:33:17），close lat_s **4.0**（D+B 两腿合计）。1101 console 末段（物理行，grep/awk 锚定；console 无时间戳，13239 `[start]` 为 VERIFY8 之后的宿主重启标记）：

```
13191 got prompt → AR sampling 0/3001 + 30/30 KSampler → 13225 Prompt executed in 58.30 seconds   （真重算）
13226 got prompt → 13227 Using RAM pressure cache. → 13228 Prompt executed in 0.02 seconds           （缓存命中）
13229 got prompt → 30/30 KSampler → 13236 Prompt executed in 12.38 seconds                           （真重算）
13237 got prompt → 13238 Prompt executed in 0.01 seconds                                              （缓存命中）
13239 [start] ComfyUI: marker 43174 claimed … pid=73556
```

全日志 `grep -c execution_cached` = 0（该标记在 console 层不出现，命中以 `Prompt executed in 0.0x seconds` + 无采样进度行判别）；1101 `/history` 已被 13239 的宿主重启清空（现读 `{}`），无法以 history 对号 VERIFY8。VERIFY8 D 腿若真重算，1101 段必 ≥12.38s（本日志实测 30 步 KSampler 段下限）；其总 lat_s 仅 4.0s，时窗内 1101 只有 0.02s / 0.01s 两枚命中行。13229 的 12.38s 真重算段位于 VERIFY7（close ts 1798183450）与 VERIFY8（submit ts 1798183997）之间，归属 VERIFY7 的 D 腿（VERIFY7 lat 76.3s 含 T 段）。

**结论：② VERIFY8 的 D 腿命中宿主执行缓存（D 腿未独立计算，产物由 B 腿从 D 腿 latent 新解码）。** 未为此重跑任何东西。

## 三、开关 false → 唯一 1 次串行提交 → 恢复 true

驱动：`.scratch/MUSIC3-SERIAL-BASELINE-VERIFY-20261225/run_switch_and_submit.py`——进程内按指纹 `sha256(raw)[:8] == 514c6a7e`（label「机主」）从 `data/direct-keys.json` 匹配，key 仅进子进程环境变量 `KEY_AT_RUNTIME` 与请求头，永不打印/落盘/入证据。提交脚本沿 VERIFY8 `submit_once.py` 形制。

执行输出（节选）：

```
KEY_MATCH fp=514c6a7e label=机主
=== SWITCH false ===  HTTP 200  {"ok": true, "value": false, "effective_by_s": 5}
=== SUBMIT (single) ===  HTTP 200  {"prompt_id": "43c0e195587f4b18afa908ae5c7c89bd", "node_id": "43c0e195587f4b18afa908ae5c7c89bd"}
SUBMIT_EXIT 0
=== RESTORE true ===  HTTP 200  {"ok": true, "value": true, "effective_by_s": 5}
```

前置门（队列空 / 图 sha256 匹配 / 开关 false 读回）提交前三核全过；提交后读回 `plugin_declaration.json` `split_switch.value` = `true`（行 231-232）。

## 四、收口取证

计量册新行：

```json
{"ts": 1798186112, "leg": "submit", "prompt_id": "43c0e195587f4b18afa908ae5c7c89bd", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "passthrough", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
{"ts": 1798186171, "leg": "close", "prompt_id": "43c0e195587f4b18afa908ae5c7c89bd", "outcome": "done", "lat_s": 59.1, "legs": [["full", 1101]], "gpu_s_norm": 60.5}
```

1101 `/history` 末条（宿主原生 prompt_id `3cfac95b-19e1-4d7d-97a4-08e7377689c6`）：

- `status: success / completed: True`（`execution_start` 1798186112909 → `execution_success` 1798186170415）
- `execution_cached` 消息 `nodes: []`（空缓存列表＝无节点命中，非命中标记）
- 回显图 11 节点；节点 15 `{"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"seconds": ["13", 1], "batch_size": 1}}`——连线态，串行下宿主原生解析连线
- 产物：`output/audio/audio_minimax_music3_00034.flac`（7,360,395 字节）

`c1101-console.log` 增量段（锚 13547 行 → 13590 行）：

```
13548 got prompt → VAE/TE 模型加载 → 13580 AR sampling 0/3001 → … → 13587 KSampler 0/30 … 30/30 [00:25
13590 Prompt executed in 57.51 seconds
```

增量段有真实 AR 采样与 30/30 KSampler 进度块、`Prompt executed in 57.51 seconds`（>10s）；无 `execution_cached` 行、无 0.0x s 命中行。**真重算成立，串行基线有效。**

ffprobe 产物：

```
codec_name=flac  sample_rate=44100  channels=2  duration=65.190023  size=7360395
```

时长口径说明：分段标量回传的 31.277279s 是 D 腿字面量秒数（节点 15 字面量 31.28）口径；串行整图节点 15 走 `["13", 1]` 连线，由节点 13 的 `max_duration 120.0` 派生时长。两口径不可直接等同，登记为口径差异，不以时长对齐翻案。

## 五、收尾状态

- 开关：`split_switch.value` = `true`（POST 读回确认 + 文件现读确认）
- 三宿主 `/queue` 全空；未杀/启/重启任何进程；未发 `/free`、`/interrupt`
- 生成次数：本轮唯一 1 次（prompt_id `43c0e195…`），无补提
- 零明文 key：证据、脚本输出、日志均未出现 key 明文（仅指纹 `514c6a7e` 与 label「机主」）
- 零代码/模板改动：`git diff` 仅 `plugin_declaration.json` 一文件——为开关 POST 路由 `json.dump(indent=2)` 重排版的纯格式噪声（144+/29-，语义值零变化，`split_switch.value` 仍 true）；未 commit、未 push。HEAD 仍 `ba3fe8e`。

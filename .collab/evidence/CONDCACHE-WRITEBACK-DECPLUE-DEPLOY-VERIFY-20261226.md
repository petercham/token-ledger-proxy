# 部署证据 · CONDCACHE-WRITEBACK-DECPLUE 换件 + 两笔真机判据

- 席位：部署席 condcache-writeback-decouple-deploy
- 日期：2026-12-26
- 验收基线：`.collab/audits/QA验收-TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-20261226.md`（通过可部署，必补 0）
- 纪律：仅单杀 8080；未杀看门狗/三宿主/Basalt；未发 `/free`；未 git stage/commit/push；明文 key 仅进程内按指纹 `514c6a7e` 解析，零落盘、零打印。

## 一、换件 PID / mtime 对照

| 项 | 基线（换件前） | 换件后 |
|---|---|---|
| 8080 现岗 PID | 94608（python，StartTime 2026-12-26 15:39:55） | 52796（python，StartTime 2026-12-26 16:30:07） |
| `split_gateway.py` mtime | 2026-12-26 16:20:24 | 同（未动代码） |
| 判定 | 现岗启动 15:39:55 < 代码 mtime 16:20:24 → 须换件 | 新 PID 启动 16:30:07 > mtime 16:20:24 → 已加载新件 |
| 换件动作 | `cmd //c "taskkill /PID 94608 /F"` 单杀 8080，看门狗拉起新 PID | 五端口（8080/1101/2001/3001/8787）监听恢复 |

宿主 / Basalt 基线与终态 PID 全程未变：

| 端口/进程 | PID | StartTime |
|---|---|---|
| 1101 | 22464 | 2026-12-25 15:56:27 |
| 2001 | 75644 | 2026-12-24 19:59:08 |
| 3001 | 61892 | 2026-12-22 23:59:47 |
| 8787（Basalt serve python） | 89048 | 2026-12-25 22:26:14 |
| basalt.exe | 9964 | 2026-12-25 22:26:13 |

## 二、提交图现算核

- `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json` sha256 现算：
  `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`，与在册逐字一致（两笔提交脚本内均先核、图有变动即停手）。
- 节点：13 MiniMaxMusic3TextEncode / 9 KSampler（seed 0）/ 35 SaveAudio。

## 三、清盘前置

- 索引基线：`.work/comfy-split-leg/cache/cond_cache/index.json` entries=16，mtime 2026-12-26 12:30:29，不含 `2a89b75336ee5c5e6e48dbae`。
- `GATEWAY_WORK=<仓根>/.work/comfy-split-leg python gateway/plugins/comfy_split/condcache_purge_tool.py --fp 2a89b75336ee5c5e6e48dbae`（dry-run）：`--fp 指纹不在 index＝零命中，零删面`，exit 2。
- 按派单：命中 0 条属预期，跳过 `--apply`。清盘后复核 entries 仍 16、mtime 不变。

## 四、第一笔（未命中路）

- 提交：2026-12-26 16:31:06，`POST /comfy/prompt`（鉴权头，key 仅进程内），status 200，prompt_id `1b241af3565b46debeb937059ed619de`，一次有效提交、零重试。
- 终态：计量账 `facade_task_metering.jsonl` close 行 `outcome: "done"`，lat_s 17.2，legs `[["T", 2001], ["D", 1101], ["B", 3001]]`（D 腿 1101 真实执行）；网关 `/comfy/history/{pid}`（鉴权）status `success` / completed true。
- B 腿产物：`C:/Work/ComfyUI-cu130/ComfyUI/output/audio/audio_minimax_music3_00011.flac`，ffprobe format duration `31.277279`（> 0）。
- 索引回写：提交后 entries 16 → 3，mtime 12:30:29 → 2026-12-26 16:31:08（晚于提交时刻 16:31:06）；`2a89` 条目原文：

```json
{"keys": {"negative": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\\cache\\cond_cache\\facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors", "positive": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\\cache\\cond_cache\\facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors"}, "bytes": 160039400, "ts": 1798273868, "sig": null, "scalars": {"15.seconds": 31.28}, "sm": "sm120"}
```

- 归因落盘行（`.work/comfy-split-leg/cache/cond_cache/writeback-attribution.log` 全量）：

```
[gateway] condcache writeback transport backfilled @negative facade_cfp_2a89b75336ee5c5e6e48dbae_ts_neg_00002_
[gateway] condcache writeback transport backfilled @positive facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00002_
```

## 五、第二笔（命中侧）

- 前提复核：索引 entries=3、含 `2a89`、mtime 16:31:08；三宿主队列 running/pending 全 0。
- 提交：2026-12-26 16:46:29，同一在册图，status 200，prompt_id `0a118f879b9d4701acd60fdc927d5995`，一次有效提交、零重试。
- 终态：计量账 close 行 `outcome: "done"`，lat_s 3.5，legs 仅 `[["D", 1101], ["B", 3001]]`（无 T 腿条目）；网关 history status `success` / completed true。
- T 腿零提交：宿主 2001 history 终态 16 条（与第二笔提交前同数），无 `0a118f879b9d4701acd60fdc927d5995` 条目。
- D 图节点 15 字面量：宿主 1101 history 本笔 D 腿条目 `04e61cec-e21a-4207-b9d0-0a7831f1d714`（execution_start 1798274789637，与提交时刻吻合），节点 15：
  `{"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"batch_size": 1, "seconds": 31.28}}`。
- B 腿产物：`audio_minimax_music3_00012.flac`（mtime 16:46:31），ffprobe format duration `31.277279`（> 0）。
- 索引终态：entries=3、mtime 2026-12-26 16:46:29，`2a89` 条目原文（ts 刷新为第二笔）：

```json
{"keys": {"negative": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\\cache\\cond_cache\\facade_cfp_2a89b75336ee5c5e6e48dbae_neg.safetensors", "positive": "C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\\cache\\cond_cache\\facade_cfp_2a89b75336ee5c5e6e48dbae_pos.safetensors"}, "bytes": 160039400, "ts": 1798274789, "sig": null, "scalars": {"15.seconds": 31.28}, "sm": "sm120"}
```

## 六、收尾核对

- `git status --porcelain`：已改文件集合仍为 3 个（`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`），部署未动工作树；零 git stage/commit/push。
- 五端口监听与宿主/Basalt PID 终态与基线一致（见 §一）。
- 临时工作物：本席脚本与落盘件居 `.scratch/CONDCACHE-WRITEBACK-DECPLUE-DEPLOY-20261226/`（仓根 `.scratch/<票号>/` 落位）。

## 七、结论

**部署换件成功，两笔真机判据全绿**：第一笔索引回写含 `scalars {"15.seconds": 31.28}` 与归因落盘行；第二笔 T 腿零提交、legs 仅 D/B、节点 15 字面量 31.28、产物 duration > 0。

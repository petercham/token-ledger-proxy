# MUSIC3 分段标量回传真机实跑（第四轮）— 停手登记（前置门未过，零提交）

- 执行席：music-split-verify4（真机实跑验证席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V；8080 网关）
- 目标：AB 两腿准入时序修复（`e8f6e5b`）装载后，验证 scalar_return 两阶段端到端三锚点（T 腿 `912<n>` 探针读标量 → D 腿节点 15 `seconds` 改写 → 产物 ffprobe ≈ 探针 scalar）。
- 纪律：只跑测试、只写证据；零代码/模板/配置改动、零进程重启、不 commit、不 push；生成上限 1 次；**本轮前置门未过，零提交。**

## 1. 前置门逐项读数（只读）

| # | 门 | 读数 | 判定 |
|---|---|---|---|
| 1 | GPU1（RTX 4090 / GPU-32e1a01e）free ≥ 16,384 MiB | nvidia-smi：`1, GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8, NVIDIA GeForce RTX 4090, 24564 MiB, 19090 MiB, 5049 MiB`（GPU0 free 35,592 MiB） | **✗ 不过**（5,049 < 16,384） |
| 1b | 三宿主队列空（GET /queue） | 1101 / 2001 / 3001 均 `{"queue_running": [], "queue_pending": []}` | ✓ |
| 2 | 2001 `/object_info/SaveScalarProbe` HTTP 200 | HTTP 200 | ✓ |
| 3 | 8080 `/health` 200；`plugin_declaration.json` split_switch 现值 true | `/health` → `{"ok":true}`；`gateway/plugins/comfy_split/plugin_declaration.json` → `split_switch = {"value": true}` | ✓ |
| 4 | 参数组复用（REALRUN3 §2 + REALTEXT-TEST 原文） | 已逐字读：真实 caption/lyrics（REALTEXT-TEST §1）；seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50；节点 9 seed 0/steps 30/cfg 1.7/euler/simple/denoise 1.0；模板空串字段内存改写、模板文件零写 | ✓（已备，未用） |
| 5 | 模板现读：节点 15 `seconds` 为连线态 `["13", 1]` | 模板 `audio_minimax_music_3.json` 节点 15：`{"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"seconds": ["13", 1], "batch_size": 1}}`；节点 13 入参为模板原件（caption/lyrics 空串、seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50） | ✓ |

## 2. 停手处置

- 任一前置门不过即停手报告——**GPU1 free 5,049 MiB 未达 16,384 MiB**，故 **未提交任何 prompt**（零次生成，未消耗 1 次上限；未取 key、未发任何 POST）。
- 仓库 HEAD 现读：`1db63ed`，含 `e8f6e5b`（AB 两腿准入时序）与 `85b47d3`（注册表同步）；工作树既有未提交改动（`plugin_declaration.json` M 等）非本席所动，本席零写除本证据件。
- 模板文件零写（仅读）；三宿主 / 网关零重启、零配置改动；无提交故无 prompt_id / lat_s / legs / outcome，无 T/D 腿 history 增量、无准入台账尾行、无产物、无 md5/ffprobe 读数。

## 3. 判据表（判据面未触达，全部未判定）

| 判据 | 结果 | 依据 |
|---|---|---|
| (a) T 腿 history 含 `912<n>` 探针 + `outputs["912<n>"]["scalar"][0]` 读数；2001 console 增量有无 `AR sampling` 停步帧数 | **未判定（未提交）** | 前置门 1 不过，未提交 |
| (b) D 腿 history 节点 15 `seconds` 为探针值改写（字面量 ≠ 120.0） | **未判定（未提交）** | 前置门 1 不过，未提交 |
| (c) B 段 admission 台账尾行 verdict admitted | **未判定（未提交）** | 前置门 1 不过，未提交 |
| (d) 产物 ffprobe 时长 ≈ 探针 scalar（容差 2s）；产物路径/字节数；md5 与 00029/00030 对比 | **未判定（未提交）** | 前置门 1 不过，未提交 |
| 异常面：无 ShapeHardFail / 无 passthrough 折叠 / 无两腿重跑；A/B 兜底（legs 含 `["A", 1101]` 且无 T/D 腿）记未验证 | **未判定（未提交）** | 前置门 1 不过，未提交 |

**总判定：未验证（前置门不过，零提交）。** `e8f6e5b` + `85b47d3` + `aa9edc7` 装载后 scalar_return 端到端三锚点仍无真机证据。GPU1 free 5,049 MiB 与 REALRUN3 B 段拒发时刻读数（5,049 MiB）一致——GPU1 当前被占用（used 19,090 MiB），提交将重蹈准入拒发。听感：无产物，待用户判。

## 4. 建议（供主理人处置，非本席动作）

1. 等 GPU1 free 回落 ≥ 16,384 MiB（占用者释放显存）后，重新派发本验证席——生成上限 1 次仍未消耗，可直接重跑。
2. 若占用者为本席不可见的常驻进程，主理人协调释放后再派发；本席不杀进程、不重启宿主。

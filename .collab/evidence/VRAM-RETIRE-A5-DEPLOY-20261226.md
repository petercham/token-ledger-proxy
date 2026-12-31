# VRAM 准入拒发腿退役 · 换件部署 + A-5 端到端补证（2026-12-26）

- 执行席：vram-retire-deploy-a5（部署执行席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；网关 8080（门面）/ 1101 D / 2001 T / 3001 V
- 入链依据：QA 验收件 `.collab/audits/QA验收-VRAM准入拒发腿退役-施工-20261226.md`（施工已验收通过）；A-5 判据＝施工票 §③-4（GPU1 free 低于旧地板 16384 MiB 仍命中为核心验收点）。
- 硬约束自证：仅单杀 8080 一次（看门狗自动拉起）；未杀看门狗、未杀 1101/2001/3001 宿主、未杀 basalt.exe（PID 89372）；唯一 1 次提交，命中失败后停手、零二次提交、零重演；未 commit、未 push；零明文 key 落盘（key 仅黑盒进程内按指纹 `514c6a7e` 从 `data/direct-keys.json` 解析进环境变量进请求头，本证据只记指纹；两次读 key 册结构请求被用户拒绝分享敏感内容，未查看/复述密钥值，改黑盒包装脚本取用）。

## 1. 现场基线（换件前）

| 项 | 现读 |
|---|---|
| git 脏面（节选，本票 6 件在列） | `gateway/plugins/comfy_split/split_gateway.py`、`gateway/plugins/comfy_split/gateway_safety_lines.yaml`、`gateway/plugins/comfy_split/safety_lines.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_pre_submit_calibration.py` 等 M；HEAD `fa7227b` |
| `split_gateway.py` mtime | `2026-12-26 07:06:13.107318600 +0800` |
| `gateway_safety_lines.yaml` mtime | `2026-12-26 07:06:13.101318600 +0800` |
| 8080 监听 PID | **66856**（python） |
| 旧 PID 66856 启动时间 | `2026/12/26 5:55:34`（早于 mtime 07:06:13 → 旧代码在跑，换件必要） |
| cond_cache index 2a89b75336ee5c5e6e48dbae（提交前） | entries=17，`scalars={"15.seconds": 31.28}`，ts=**1798183997**，bytes=102498772 |
| 计量册末行（提交前） | VERIFY8 close（ts=1798184001，legs=[["D",1101],["B",3001]]）后仅一条 passthrough close（ts=1798186171，legs=[["full",1101]]），无其他中间分段提交 |
| 2001 /history 计数（提交前） | 11，末条 `ee8fd33f-60ba-4454-bf4a-1dc36563a398` |

## 2. 单杀 8080 换件（看门狗自动拉起）

- 杀法：`cmd //c "taskkill /PID 66856 /F"`（Git Bash 斜杠转义，裸 taskkill 未用）→ `成功: 已终止 PID 为 66856 的进程。`
- 轮询端口：杀后约 3 s 即恢复 LISTENING，新 PID **83740**（python）。
- 新 PID 83740 启动时间：`2026/12/26 7:10:16`——**晚于** `split_gateway.py` mtime `07:06:13`（晚 4 分钟），证明加载退役后代码 ✓。
- 门狗日志 `data/ledger-service.log`：`[2026-12-26 07:10:17] ledger service started; listen=0.0.0.0:8080; ... pid=83740`（与旧 PID 66856 启动行 05:55:34 对照）。
- 看门狗未被触碰，拉起链自动完成。

## 3. 换件健康核查

| 端口 | LISTENING PID | 探针 |
|---|---|---|
| 8080 | 83740 | `/health` → HTTP 200 `{"ok":true}`；无鉴权 `/system_stats` → HTTP 401（门面鉴权在岗） |
| 1101 | 22464 | LISTENING ✓ |
| 2001 | 75644 | LISTENING ✓；`/system_stats` HTTP 200 |
| 3001 | 61892 | LISTENING ✓ |

五面存活（8080/1101/2001/3001 + 看门狗拉起链）✓。

## 4. A-5 前置：GPU1 free（条件窗行使判定）

- 提交前终核 `nvidia-smi --query-gpu=index,memory.free,memory.total --format=csv,noheader`：
  - `0, 25882 MiB, 73415 MiB`
  - `1, 9959 MiB, 24564 MiB`
- **GPU1 free = 9959 MiB < 旧地板 16384 MiB → 条件窗成立**（退役前旧地板本应拒发，本轮放行后实跑）。
- 三宿主 `/queue` 提交前终核：1101 / 2001 / 3001 均 `{"queue_running": [], "queue_pending": []}` ✓。
- 提交图 sha256 现算：`1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`（VERIFY6 与 VERIFY5 目录两份逐字节一致）✓。

## 5. 唯一 1 次真实提交

- 提交脚本：既有 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_once.py`（直通 key 走 `Authorization: Bearer` + `x-api-key` 双头，完整 key 直通路径，未走指纹路径）；黑盒包装 `.scratch/VRAM-RETIRE-A5-DEPLOY-20261226/run_once_blackbox.py` 进程内按指纹 `514c6a7e` 解析 key 进环境变量。
- 受理响应：HTTP 200 `{"prompt_id": "b8617da08c304062848ae690a1f4627e", "node_id": "b8617da08c304062848ae690a1f4627e"}`
- 计量册 `.work/comfy-split-leg/facade_task_metering.jsonl`：
  ```
  {"ts": 1798240282, "leg": "submit", "prompt_id": "b8617da08c304062848ae690a1f4627e", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
  {"ts": 1798240402, "leg": "close", "prompt_id": "b8617da08c304062848ae690a1f4627e", "outcome": "error", "lat_s": 120.3, "legs": [], "gpu_s_norm": 123.1}
  ```
  **outcome=error、legs=[]**（非 done）。

## 6. 命中核查逐项（对照 VERIFY8 先例形制）

| 判据 | 结果 | 读数 |
|---|---|---|
| 在册指纹 2a89b75336ee5c5e6e48dbae 命中 | ✗ 未达成 | 提交未落地任一宿主；index 2a89 `scalars` 零漂移（仍 `{"15.seconds": 31.28}`），ts 由 1798183997 → **1798240282**（= 本轮 submit ts，提交登记刷新形制，非命中消费） |
| 计量 legs=[["D",1101],["B",3001]] 不含 T | ✗ 未达成 | close `legs=[]`，outcome=error |
| 2001 /history 零新增 | ✓（但系未投送） | count 仍 11，末条仍 `ee8fd33f…` |
| 1101 节点 15 字面量 31.28 | ✗ 未达成 | 1101 count 仍 6，无新末条（未投送 D 图） |
| 产物 ffprobe 时长 ≈31.28 s | ✗ 无产物 | 3001 count 仍 31，无新产物；ffprobe 未行使 |
| scalars 零漂移 | ✓ | `{"15.seconds": 31.28}` 逐值不变 |
| 提交前 GPU1 free 落证据 | ✓ | 9959 MiB（§4） |
| 败因册 | 定谳 | `.work/comfy-split-leg/task-errors-2026-12-26.jsonl`：`{"ts": "2026-12-26 07:13:22", "prompt_id": "b8617da08c304062848ae690a1f4627e", "arm": "submit_rejected", "error_class": "RuntimeError", "error_head": "no alive auxiliary host declaring T within 120s"}`；close lat_s=120.3 与 120 s 等待窗口吻合。提交后 2001 `/system_stats` 现读 HTTP 200（宿主进程在岗；T 声明探测在提交窗口内未达成——归因属上游网关/宿主声明面，超出部署席处置授权） |

**命中失败 → 停手上报，零二次提交、零重演。**

## 7. 总判词

**换件成功（新 PID 83740 启动 07:10:16 晚于代码 mtime 07:06:13，四端口全存活）；A-5 条件窗已行使（GPU1 free 9959 MiB < 16384）但唯一提交命中失败（outcome=error，T 宿主声明 120 s 超时）——A-5 未全绿，停手挂账上报。** 换件本身无异常；失败点在提交窗口内 T 声明面，非 VRAM 准入腿（已退役）行为。须主理人另派处置（声明面归因/修复后另行补证），本席不再提交。

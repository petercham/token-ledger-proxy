# TE-SM-UNBLOCK A-5 部署证据：8080 单杀换件＋唯一一次命中复核

- 部署席：te-sm-unblock-deploy-a5（单杀 8080 换件＋A-5 端到端唯一一次真实提交命中复核）
- 日期：2026-12-26（全部时间为 +0800）
- 依据：QA 验收 `.collab/audits/QA验收-TE-SM-ADAPT去拦恢复正常分段-施工-20261226.md`（7,111 B，md5 `ef54e56bed309759913a921ad872661e`，总判词「通过可部署，必补 0」）＋修订 2 票（14,828 B，md5 `73383fabcf85a44f340e0966ccfc0bce`）——派发前现算 md5/字节数逐字一致。
- 纪律：零 git 写操作；提交恰 1 次；只杀 8080 一枚进程；看门狗/宿主（1101/2001/3001）/basalt.exe 零杀；零 `/free`、零 `/interrupt`。key 仅进程内按指纹 `514c6a7e` 从 `data/direct-keys.json` 解析放请求头，零明文落盘/回显/写入报告。

## 一、换件时序（判定：需杀）

| 项 | 读数 |
|---|---|
| 现岗 8080 PID | 83740（`python.exe gateway\collector_proxy.py`） |
| 现岗启动时间 | 2026-12-26 07:10:16 |
| 代码 mtime | `gateway/plugins/comfy_split/split_gateway.py` 2026-12-26 10:33:49（442,095 B） |
| 判定 | 现岗启动 07:10:16 **早于** 代码 mtime 10:33:49 → 已加载旧代码，**判定需杀** |
| 杀令 | 10:44:46 `cmd //c "taskkill /PID 83740 /F"` → `成功: 已终止 PID 为 83740 的进程。` exit 0 |
| 拉起 | 看门狗 `logs/ledger-watchdog.log`：`[10:44:48] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger` → `relaunch issued: pid=82212 cmd=[start-proxy.bat --no-pause]`；`data/ledger-service.log`：`[10:44:49] ledger service started; pid=92604` |
| health 轮询 | poll 1（10:44:46）= 000 → poll 2（10:44:51）= **200**（约 5 s 拉起，远低于 120 s 上限） |
| 新 PID 启动时间 | 92604：2026-12-26 10:44:48 **晚于** 代码 mtime 10:33:49 → 新代码已加载 |
| 五端口（换件后） | 8080→92604、1101→22464、2001→75644、3001→61892，全部 LISTENING；宿主 PID 换件前后逐字不变（零杀宿主坐实） |

## 二、A-5 前置门（全部通过）

| 门 | 读数 | 判 |
|---|---|---|
| `plugin_declaration.json` | `split_switch.value=true`；`cond_cache.value=true`（现读） | ✓ |
| 三宿主 `GET /queue` | 1101/2001/3001 均 `{"queue_running": [], "queue_pending": []}` | ✓ |
| 8080 `/health` | `{"ok":true}` HTTP 200 | ✓ |
| GPU1（无下限） | `nvidia-smi`：GPU1 RTX 4090 used=12292 MiB、**free=11847 MiB**、total=24564 MiB——低于旧地板 16384 MiB，仍命中即核心验收点 | 记录在册 |
| 提交图 sha256 | `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json` 现算 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f` 与预期一致 | ✓ |
| key | 进程内按指纹 `514c6a7e`（label「机主」）解析，`GRAPH_SHA256_OK` + `KEY_MATCH` 后提交；驱动 `.scratch/TE-SM-UNBLOCK-A5-DEPLOY-20261226/submit_once_a5.py` | ✓ |
| history 基线 | 1101 count=7 末条 `d99344ba…`；2001 count=12 末条 `ee8fd33f-60ba-4454-bf4a-1dc36563a398`；3001 count=31 末条 `fe0ac4c6…` | 记录在册 |
| cond_cache 2a89 基线 | `entries=17`；`2a89b75336ee5c5e6e48dbae`：bytes=102498772、**ts=1798240282**、sig=null、**scalars={"15.seconds": 31.28}** | 记录在册 |

## 三、唯一一次提交（恰 1 次，未重试）

- 提交面：经 8080 门面 `POST /comfy/prompt`（驱动输出仅 HTTP 状态＋响应体）。
- 响应：`HTTP 200`，`{"prompt_id": "0e26ed778f604bcc8806a0f0aa0c46d9", "node_id": "0e26ed778f604bcc8806a0f0aa0c46d9"}`。
- 计量册 `.work/comfy-split-leg/facade_task_metering.jsonl`：
  - submit：`ts=1798253128`、`kind_task=split`、`wf_sig=276c925f3487d03e`、`family=["minimax-music3"]`。
  - close（约 14 s 后轮询命中）：`ts=1798253142`、`outcome=done`、`lat_s=13.9`、`gpu_s_norm=14.2`、`legs=[["D", 1101], ["B", 3001]]`——**不含 T** ✓。

## 四、命中判据逐项

| 判据 | 结果 | 证据 |
|---|---|---|
| HTTP 200 受理 | ✓ | 上节响应 |
| `legs=[["D",1101],["B",3001]]` 不含 T | ✓ | 计量 close 行 |
| 2001 history 零新增 | ✓ | 提交后 count=12，末条仍 `ee8fd33f-60ba-4454-bf4a-1dc36563a398`（提交前逐字一致）；`c2001-console.log` mtime 08:38:50（提交前），零新执行 |
| 1101 节点 15 字面量 31.28 | ✓ | 1101 history 新末条 `b6c0868c-d225-4d46-95fb-29bb3eb40b8f`（success/completed）：prompt `15: {"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"batch_size": 1, "seconds": 31.28}}`——字面量 31.28；输出 `9001` latent `facade_0e26ed778f60_ab_00001_.latent`（前缀含本轮 prompt_id 前 12 位，关联坐实）；`Prompt executed in 11.47 seconds` |
| 产物 ffprobe ≈31.28 s | ✓ | 3001 history 新末条 `def5b748-17f2-4f9b-b7fe-1cb3db7d8333`（success/completed），产物 `C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00007.flac`（3,369,772 B）；ffprobe `duration=31.277279`（与 31.28 差 0.003 s） |
| cond_cache 2a89 scalars 零漂移 | ✓ | 提交后 `scalars={"15.seconds": 31.28}` 逐值不变、bytes/sig 不变、entries 仍 17；ts 1798240282 → **1798253128**（= 本轮 submit ts，命中侧刷新形制，与 VERIFY8 先例一致） |
| `te-sm-adapt observe` 归因行 | **行为级间接取证**（见下节） | 命中直证链：cond_cache 命中（2001 零新增）→ 1101 消费 scalars 字面量 31.28 → D/B 两腿一次跑完 close done；无重跑、无等待、无炸穿 |

## 五、observe 归因行落点说明（诚实登记）

`_te_sm_observe`（split_gateway.py:3728-3758）归因行经 `print(..., flush=True)` 落 8080 进程 stdout。看门狗 `launch_ledger` 在 Windows 下以 `CREATE_NEW_CONSOLE` 拉起子进程（`gateway/ledger_watchdog.py:1228-1241`，POSIX 才重定向至 `logs/collector-proxy.log`），故本轮归因行落在新控制台窗口、**未落任何文件**：现读 `logs/collector-proxy.log`（mtime 2026-12-06，零更新）、`logs/ledger-watchdog.log`、`data/ledger-service.log`（仅启动行）中 `te-sm-adapt` 计数均为 0。

因此本证据不虚构归因行原文，改以行为级间接取证证明观测未拦：(1) 命中侧直证——2001 零新增、1101 节点 15 消费缓存 scalars 字面量、计量 close `legs` 仅 D/B；(2) 单次跑完——1101 `Prompt executed in 11.47 seconds`、3001 两条执行 1.74/0.54 s、close `lat_s=13.9`，无 T 腿重跑、无二次提交；(3) 未炸穿——close `outcome=done`、产物 ffprobe 31.277279 s、2a89 scalars 零漂移。若仍重跑/等待/炸穿，上述任一读数即红——全部绿。归因行原文的落盘面缺位系既有看门狗 Windows 控制台形制所致，挂账留待主理人裁量是否另票改落文件。

## 六、收尾状态

- 五端口存活：8080→92604、1101→22464、2001→75644、3001→61892；`/health` 200。
- 零 git 写、零二次提交、零杀非 8080 进程、零 `/free`。
- 临时驱动：`.scratch/TE-SM-UNBLOCK-A5-DEPLOY-20261226/submit_once_a5.py`（仅指纹/状态打印，无明文 key）。

## 总判词

**换件成功（杀 8080 一枚、看门狗 5 s 拉起、新 PID 启动时间晚于代码 mtime）+ A-5 全绿（唯一一次提交命中：legs 仅 D/B、2001 零新增、节点 15 字面量 31.28、产物 31.277279 s、2a89 scalars 零漂移，GPU1 free 11847 MiB 低于旧地板仍命中）。** observe 归因行原文未落文件（控制台形制），以行为级间接取证替代并如实登记——不影响命中判据全绿。

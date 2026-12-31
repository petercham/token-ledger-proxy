# GPU1 显存占用构成调查（只读）

- 调查席：gpu1-occupant-invest（只读调查）
- 日期：2026-12-25
- 关联：music-split-verify4 前置门停手（GPU1 free 5,049 MiB < B 段准入地板 16,384 MiB）；证据件 `.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN4-20261225.md`
- 纪律：全程只读——未杀进程、未重启宿主、未 POST `/free` 或任何接口、未改任何代码/配置/日志；唯一写面为本报告。
- 已知定谳（不推翻）：宿主 `/free` 仅置旗标、dynamic VRAM 模型在旗标消费时不卸载；`system_stats` 的 `vram_free` 实测不随卸载移动、进程 WS 才回落；真正释放 VRAM 的杠杆是进程停或下次装载压力补卸。宿主 D=1101、T=2001、V=3001；basalt 引擎监听 8787。

## 一、GPU 定位与卡级显存（按 UUID）

| index | UUID | 型号 | total (MiB) | used (MiB) | free (MiB) |
|---|---|---|---|---|---|
| 0 | `GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7` | NVIDIA RTX PRO 5000 72GB Blackwell | 73,415 | 36,488→36,870（两次读数间 +382 MiB，basalt 活跃推理波动） | 35,344→35,446 |
| **1（本票 GPU1）** | `GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8` | NVIDIA GeForce RTX 4090 | **24,564** | **19,090** | **5,049** |

GPU1 与 REALRUN4 停手读数完全一致（used 19,090 / free 5,049，三次采样不变，说明 70700 显存驻留稳定、无在飞任务波动）。

## 二、PID → 命令行关键参数 → 监听端口 → 显存占用 → 角色判定

`nvidia-smi --query-compute-apps` 逐 PID 的 `used_memory` / `used_gpu_memory` 在本机一律返回 `[N/A]`；`nvidia-smi pmon -c 1 -s um` 的 fb/ccpm 列亦全 0。故逐 PID 显存分项**不可直接读出**，只以卡级 used 汇总 + 命令行/端口/WS 判定角色；GPU1 上只有一枚 compute app，卡级 used 19,090 MiB 可整额归属该 PID（仅余驱动/上下文等不可分项，见 §三）。

| PID | GPU（UUID） | 命令行关键参数（`Get-CimInstance Win32_Process`） | LISTENING 端口 | WS (MiB) | 启动时间 | 角色判定 |
|---|---|---|---|---|---|---|
| **70700** | **GPU1** `GPU-32e1a01e…` | `venv_cu130_sm89\Scripts\python.exe main.py --listen 127.0.0.1 --port 1101 --auto-launch --preview-method auto --cuda-malloc --use-ck-attention`（sm89 构建） | 127.0.0.1:**1101**（另有临时 65348） | 1,910.8 | 12/24 10:48:35 | **合法 D 段宿主（comfy-A）**：命令行端口与监听端口一致、在册 guard 条目 comfy-A（role=D，enabled=1，启动脚本 `start_comfyui.bat`），sm89 venv 与 4090 架构匹配。非重复、非孤儿。 |
| 61892 | GPU0 `GPU-885ea2f3…` | `venv_cu130_sm120\Scripts\python.exe main.py --listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12` | 127.0.0.1:**3001**（另有临时 56705） | 675.6 | 12/22 23:59:47 | **合法 V 段宿主（comfy-V6）**，在 GPU0（非 GPU1）。 |
| 75644 | GPU0 `GPU-885ea2f3…` | `venv_cu130_sm120\Scripts\python.exe main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12` | 127.0.0.1:**2001**（另有临时 49989） | 2,275.8 | 12/24 19:59:08 | **合法 T 段宿主（comfy-B）**，在 GPU0（非 GPU1）。 |
| 70936 | GPU0 `GPU-885ea2f3…` | `basalt.exe --serve --model …\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt --vram-reserve-mib 700 --ram-reserve-mib 2048 --max-context 262144 --kv int8 --max-running 8 --vision --gpu 0 --grammar on` | **无监听端口**（经父进程 17648 的 `serve.server` 代理暴露 8787） | 4,266.7 | 12/23 15:41:40 | **合法 LLM 引擎本体（basalt）**，`--gpu 0` 明确钉 GPU0，非 GPU1 占用。 |

补充核查：

- 三枚 python 的 `ParentProcessId`（46312 / 83692 / 76712）实为同命令行、同端口的另一 python 实例（父子链同源启动脚本所致），非异源孤儿父进程；各端口均有且仅有一枚监听进程，**无重复实例**。
- `Get-NetTCPConnection` 全表：1101/2001/3001 各一枚监听；8787 由 17648（`python -m serve.server --engine-bin …basalt.exe …glimmer-1.5-30b…`）监听；8080 由 59456（collector_proxy）监听。`--gpu 0` 的 basalt 自身不直接 listen，符合其 serve 架构。
- 四枚 PID 全部存在（未退出），pmon 显示 70936 在 GPU0 上 sm 91–94% / mem 41–55% 活跃推理，其余三枚 sm/mem 为 `-`（空闲常驻，未在算）。

## 三、GPU1 显存构成判定

- GPU1 唯一 compute app = **70700（D 段宿主 1101）**，卡级 used 19,090 MiB / total 24,564 MiB / free 5,049 MiB。
- 61892 / 75644 / 70936 三枚均在 **GPU0**，与 GPU1 显存账无关——任务书「四枚 PID」中只有一枚压在 GPU1。
- 70700 的 19,090 MiB 是 D 段宿主模型常驻（DiT 等权重 + CUDA context 等），非瞬时任务峰值：三次采样 used 恒定 19,090 MiB，WS 仅 1,910.8 MiB，说明显存驻留是模型权重而非进程内存。
- 逐 PID 显存分项无法读出（`[N/A]`），但 GPU1 单进程情形下卡级 used 可整额归属 70700（驱动保留的不可分项未单独量化，不影响「停 70700 → 释放约 19,090 MiB」量级判定）。

## 四、看门狗状态与重拉结论

- 看门狗在跑：PID 29784（`token-ledger-proxy\.venv\Scripts\python.exe gateway\ledger_watchdog.py`，父 74008）→ 子 PID 73920（`anaconda3\python.exe gateway\ledger_watchdog.py`，父 29784）；启动 12/23 18:43:30。单实例锁 127.0.0.1:43176。
- `config.json`（只读现读）：`watchdog_interval_s=5`、`watchdog_relaunch_cooldown_s=5`；`guard_engine=true`、`engine_backend=basalt`、`upstream=http://127.0.0.1:8787`。`watchdog_fail_alarm_n` 缺省（代码默认 5）。
- `guard_services` 在册条目：`llm-basalt`（8787，enabled=1，cooldown_s=30）、`llm-strata`（8787，enabled=0）、`comfy-1001`（1001，enabled=0）；插件 `comfy-split-gateway` 的 `guard_entries`：`comfy-A`（1101，role=D）、`comfy-B`（2001，role=T）、`comfy-V6`（3001，role=V），三者 enabled=1、cooldown_s=30。**1101、2001、3001、8787 全部在看门狗守护名册内。**
- 重拉路径（`ledger_watchdog.py` `guard_cycle`，行 983–1136）：每轮（间隔 `watchdog_interval_s`=5s）对每个 enabled 条目做原始 TCP `port_is_up` 探活；端口 down 且冷却（per-service `cooldown_s`=30s，优先于全局 5s）已过 → 经条目自带启动脚本 `launch_guarded` 重拉。`main()` 循环中 `apply_type_gate` 会给 comfyui 条目注入 `wait_for`=首个 enabled llm 端口（8787）并把 `stabilize_s` 抬到 ≥60s：8787 在岗时 comfy 条目重拉可直接走（dep 已满足、backdate 逻辑行 1031–1043）；**若 8787 同时 down，则 comfy 条目先等引擎恢复并稳态 ≥60s 才重拉**。
- 结论：**停 70700 后看门狗会在至多约 35s 内（5s 探活 + 30s 冷却）以 `start_comfyui.bat` 自动重拉 1101**（8787 在岗前提），除非先把 `comfy-A` 的 `enabled` 置 0（`guard_cycle` 行 1012 对 disabled 条目直接跳过）或停看门狗本身。停宿主窗口必须与看门狗禁用/改配同步，否则回收的显存会在数十秒内被重拉占回。`card_exclusion_block`（LLM×D 同卡互斥）不影响本场景：GPU1 上无 LLM 居民，重拉不受卡互斥阻拦。

## 五、回收可行性判定

### 5.1 无停机可回收：无

- GPU1 上**无重复实例、无孤儿进程**：三枚 python 全是合法在册宿主（D/T/V），且只有 D（70700）在 GPU1；basalt 70936 在 GPU0 且 `--gpu 0` 钉卡，与 GPU1 无关。
- 按既定定谳，宿主 `/free` 仅置旗标、dynamic VRAM 模型在旗标消费时不卸载，`system_stats` 的 `vram_free` 不随卸载移动——**不杀进程、无装载压力时，GPU1 free 不会从 5,049 MiB 抬升**。无任何「可单独处置的那一枚」。
- 目标缺口：16,384 − 5,049 = **11,335 MiB**。GPU1 上唯一可释放的显存块就是 70700 占用的 19,090 MiB。

### 5.2 需停机窗口：停 70700（D 段宿主 1101）一枚即可

- 对象：**仅 PID 70700（1101 / D 段）**。停后预期 GPU1 used 归零附近、free 恢复至约 **24,564 MiB**（总量），远超 16,384 MiB 地板（余量约 24,564 − 16,384 = 8,180 MiB）；即便留驱动/上下文不可分项，余量亦充足。
- 预期回收量：约 **19,090 MiB**（卡级 used 整额归属该进程）。
- T（2001）与 V（3001）在 GPU0，不影响 GPU1 准入，无需停；basalt（8787）在 GPU0，无需停。
- 看门狗风险（必读）：`comfy-A`（1101）在守护名册内，enabled=1、cooldown_s=30s。停 70700 后看门狗约 5–35s 内自动重拉并重新占满显存，窗口形同虚设。**规避（均须主理人另行授权执行，本调查不执行）**：停机窗口前先把 `comfy-A` 的 `enabled` 置 0（热读生效、无需重启看门狗），验证完成后再恢复 enabled；或停看门狗本身。窗口内 1101 不可用，D 段任务不可提交；B 段准入检查应以停机后的 nvidia-smi free 读数为准。
- 补充：若改用「装载压力补卸」杠杆（如先向 GPU1 宿主提交小任务再触发卸载），按定谳不保证 free 抬升，且会消耗生成上限——不建议作为回收手段。

## 六、一句话判定

**不能在不杀进程的前提下恢复到 ≥16,384 MiB free**：GPU1 上只有一枚合法 D 段宿主 70700 占着 19,090 MiB、无重复/孤儿可处置、`/free` 旗标不卸载；必须停机窗口停 70700 一枚（预期 free 回到约 24,564 MiB），且看门狗会在约 35s 内自动重拉 1101——停机前必须先把 `comfy-A` 置 `enabled: 0`（或停看门狗）才能保住窗口。

## 采样方法（复现）

1. `nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free --format=csv,noheader`（按 UUID 定位 GPU1，三次采样）。
2. `nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader`（逐 PID，显存字段 `[N/A]`）；`nvidia-smi pmon -c 1 -s um`（sm/mem 活跃度）。
3. `Get-CimInstance Win32_Process -Filter "ProcessId=<pid>"` ×4（命令行 / WS / 启动时间 / 父 PID）；`Get-NetTCPConnection -State Listen` 过滤四枚 PID 与关键端口。
4. 只读 `C:\Work\Projects\token-ledger-proxy\gateway\ledger_watchdog.py` 全文（`guard_cycle` 行 983–1136、`apply_type_gate` 行 1288–1317、循环行 1443–1587）与 `config.json` 的 watchdog / guard_services / guard_entries 段（grep 现读）。

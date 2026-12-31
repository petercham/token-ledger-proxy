# MUSIC3 分段标量回传真机实跑 — 证据（2026-12-24）

- 执行席：music-split-realrun（真机实跑测试席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`
- 目标：验证 MiniMax Music3 分段 scalar_return 两阶段真机生效（T 腿探针 `912<n>` 读回 TE 实际时长 `seconds` 后，D 腿空 latent `seconds` 被改写、不再吃写死 120.0）。
- 纪律：只跑测试、只写证据；零代码改动、零进程操作、零配置改动；唯一写域＝本证据文件。key 经请求头直达（未落盘）——证据内不回显 key 本身。
- 前置声明（主理人给定）：8080 网关 20:42 前已重启，应已加载判据票 f75e1a4 + 回传票 85372fa + 删闸 aa9edc7；宿主 1101/2001/3001 在岗。

## 1. 摸底（只读，现读）

### 1.1 复用参数（取自 `.collab/evidence/MUSIC3-REALTEXT-TEST-20261224.md` §1/§3.3）

| 节点 | 入参 |
|---|---|
| 13 `MiniMaxMusic3TextEncode` | caption=`upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`；lyrics=8 行（`City lights are calling out my name` … `Tonight we fly, tonight we fly`）；seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50；clip=`["7",0]` |
| 9 `KSampler` | model=`["6",0]`、positive=`["13",0]`、negative=`["10",0]`、latent_image=`["15",0]`、seed 0、steps 30、cfg 1.7、sampler euler、scheduler simple、denoise 1.0 |
| 15 `EmptyMiniMaxMusic3LatentAudio` | seconds 120.0、batch_size 1 |

上一轮基线：直投 1101 单轮实算 AR 停步 1632/3001 帧、产物 `audio_minimax_music3_00027.flac` 119.989116s。

### 1.2 路由 / 开关 / 机制（`gateway/plugins/comfy_split/split_gateway.py` 现读）

- 提交：`POST /comfy/prompt`（`h_prompt`，body `{"prompt": <graph>}`）；history：`GET /comfy/history/{pid}`（返回 entry 本体：`prompt`/`outputs`/`status`/`close`）。
- 开关写面：`POST /comfy/admin/split-switch`，body 闭集 `{"value": true|false}`，回 `{ok, value, effective_by_s: 5}`；真源 `gateway/plugins/comfy_split/plugin_declaration.json` 的 `split_switch.value`，**实跑前现读 = `true`**（分段态）；`cond_cache.value = true`。
- 标量回传机制：`split_rules.shape_cross_leg` 对空 latent 的 `shape_params ∪ {batch_size}` 判跨腿边 → 配方 `disposition=scalar_return`；`_inject_scalar_probes` 向 T 图注入 `SaveScalarProbe` 固定 id `912<n>`；`_read_probe_scalars` 读 T 腿 history `outputs["912<n>"]["scalar"][0]`；`_rewrite_scalar_edges` 改写 D 图边；读不到 raise `ShapeHardFail`（`shape_scalar_read_miss`，零 D 腿提交、零 passthrough）。

### 1.3 cond_cache 现读（实跑前）

`data/comfy-split-leg/cache/cond_cache/index.json`：28 条索引条目，**`scalars` 子面条目数 = 0**（全部为存量无标量条目）。命中侧若命中，依 `_scalars_to_rewrites` 判据必炸穿 `shape_scalar_read_miss`（不取证为命中侧标量）。

### 1.4 探活（实跑前）

8080 → 401（顶闸在岗）；1101/2001/3001 `/queue` → running 0、pending 0。日志基线偏移已记（c2001=1,078,608 B、c1101=1,700,862 B、c3001=928,457 B、task-errors=716 B、metering=16,242,377 B）。

## 2. 鉴权波折（只报事实）

1. 首枚 key：`POST /comfy/admin/split-switch` 与 `POST /comfy/prompt` 均 401。现读核实 `gateway/keyauth.py` `raw_key`：`Authorization` Bearer 与 `x-api-key` 双头剥前缀后以 `sha256(raw)[:8]` 指纹查 `config.auth_key_files`（`data/auth-keys.json`）比对；该 key 指纹不在册（auth-keys.json 9 枚 / gateway_keys.json 6 枚 / key-snapshot 8 枚 / config key_labels 4 枚俱无，`data/rejects-2026-12-24.jsonl` 有对应拒行）。归因＝key 未注册，非头形制。停手上报后，主理人转达第二枚 key。
2. 第二枚 key：`POST /comfy/admin/split-switch` → **200** `{"ok": true, "value": true, "effective_by_s": 5}`（分段态幂等确认）；`POST /comfy/prompt` → **200** `{"prompt_id": "794504fcf2df4b4e96d9a72b1f2c5ebd"}`，提交时刻 2026-12-24 20:59:14。

## 3. 本轮原始读数（prompt_id 794504fcf2df4b4e96d9a72b1f2c5ebd）

### 3.1 网关 history 终态（`GET /comfy/history/{pid}`，只读复查）

```json
"status": {"status_str": "error", "completed": true}
"close":  {"outcome": "error", "arm": "execution_error",
           "error": "VRAM admission rejected before B submit (ledger: facade_admission.jsonl, unlock_ref=waterline)"}
"outputs": {}
```

- 驱动轮询形制误判（按 `pid` 包裹查 `js[pid]`，网关返回 entry 本体）致驱动 1201.6s 超时后退出；终态以只读复查为准（复查于 21:19 后，状态已完成）。**驱动超时非任务超时，任务已收敛为 error。**
- 回显 `prompt`（原图）中节点 13/15/9 入参逐字与 §1.1 一致（提交图自证）。

### 3.2 admission 台账（`data/comfy-split-leg/facade_admission.jsonl` 尾行）

```
{"verdict": "admitted", "ts": 1798117155, "avail_gb": 33.98, "pad_gb": 2.0, "leg": "ram", "seg": "T"}
{"leg": "gauge", "ts": 1798117205, "seg": "T", "file": "minimax_music3_text_encoder_pruned_int8_convrot.safetensors", "attributed": false, "outcome": "absent"}
{"verdict": "admitted", "ts": 1798117205, "avail_gb": 32.2, "pad_gb": 2.0, "leg": "ram", "seg": "D"}
{"leg": "gauge", "ts": 1798117254, "seg": "D", "file": "minimax_music3_dit_fp16.safetensors", "attributed": false, "outcome": "absent"}
{"ts": 1798117254, "role": "B", "gpu_uuid": "GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8",
 "free_mib": 14353, "d_floor_mib": 16384, "resident_note": "", "verdict": "rejected", "unlock_ref": "waterline"}
```

（ts 换算：1798117154=20:59:14 提交、1798117254=21:00:54 拒发。）**归因：B 段（D 腿宿主 1101 所在 GPU-32e1a01e，RTX 4090）可用显存 14,353 MiB < 地板线 16,384 MiB → admission 水位拒发，T 腿提交前拦截（`before B submit`）。**

### 3.3 计量行（`data/comfy-split-leg/facade_task_metering.jsonl` 尾行）

```
{"ts": 1798117154, "leg": "submit", "prompt_id": "794504fcf2df4b4e96d9a72b1f2c5ebd",
 "wf_sig": "a000e196c34973b0", "family": ["minimax-music3"], "kind_task": "split",
 "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
{"ts": 1798117254, "leg": "close", "prompt_id": "794504fcf2df4b4e96d9a72b1f2c5ebd",
 "outcome": "error", "lat_s": 99.8, "legs": [["T", 2001], ["D", 1101]], "gpu_s_norm": 102.1}
```

- `kind_task: "split"` —— **判定态为分段模（非 passthrough 折叠）**；`legs` 含 T/2001 与 D/1101 两腿规划（收口 error 在提交前拒发阶段，`lat_s` 99.8s 为准入等待/拒发耗时，非执行耗时）。

### 3.4 宿主日志增量（基线偏移之后）

- `c2001-console.log`：增量 **0 字节**（无 `got prompt` / 无 `AR sampling` / 无 `912` / 无 `SaveScalarProbe`）——T 腿**零提交**。
- `c1101-console.log` / `c3001-console.log`：本轮无提交痕迹（D/V 腿零提交）；`task-errors-2026-12-24.jsonl` 无本 prompt_id 新行（拒因走 admission 台账 + history close，非 task-errors 臂）。
- 复查时三宿主队列均空；`nvidia-smi` 现读：GPU0（72GB Blackwell）used 43,492 MiB / util 95%（有他任务在跑）、GPU1（4090，B 段）used 488 MiB、free 23,651 MiB——**拒发时刻（21:00:54）的 free 14,353 MiB 系瞬时占用，复查时已回落**（拒发时段 GPU1 显存被他进程占用越过地板线）。本席不追查占用进程（只读纪律外延不扩）。

### 3.5 cond_cache 路径判定

本轮 **T 腿零提交**，未进入 cond_cache 命中/未命中任一分支；无缓存 scalars 消费、无探针注入。命中侧 `shape_scalar_read_miss` 情形本轮未触发（非"命中侧无标量炸穿"案型，而是更前置的准入拒发）。

## 4. 验收判据逐项

| 判据 | 结果 | 依据 |
|---|---|---|
| (a) 探针 `912<n>` scalar 被读到 | **✗ 未达成（未触达）** | T 腿零提交（c2001 增量 0 字节）；无探针注入、无 history outputs |
| (b) D 腿 seconds == 探针 scalar 且 ≠ 120.0 | **✗ 未达成（未触达）** | D 腿零提交；无改写后 seconds 可取证 |
| (c) 输出时长 ≈ scalar 换算（容差 2s） | **✗ 未达成（未触达）** | 无产物（outputs={}）；无 ffprobe 时长可测 |
| (d) 无 ShapeHardFail / 无 passthrough 折叠 / 无两腿重跑 | **部分 ✓** | 无 ShapeHardFail（未进 shape 链）；`kind_task=split`（非 passthrough 折叠）；零提交故无重跑。但收口 `outcome=error`（准入拒发），非成功收口 |

**总判定：本轮未验证 scalar_return 生效。** 阻塞点在准入层（B 段显存水位拒发），scalar 链路（探针注入 → 读标量 → D 腿改写）一环未被执行。按禁止 fallback 纪律：**不以串行基线替代、不报成功、不清缓存、不改册、不动进程、不重试**——异常具名炸穿如上。听感：无产物，**待用户判**（本席不下听感结论）。

## 5. 未覆盖面

1. scalar_return 三锚点（注入/读/改写）真机行为：**全部未覆盖**（需在 B 段显存水位满足时重跑）。
2. cond_cache 命中侧 scalars 持久化/消费：未覆盖（实跑前索引 scalars 子面为 0；本轮零提交）。
3. D 腿改写后 seconds 的取证通道（D 宿主 history / 网关日志）：未验证（本轮无 D 腿提交）。
4. 驱动轮询形制缺陷（`GET /comfy/history/{pid}` 返回 entry 本体而非 `{pid: entry}`）：本轮驱动因此超时退出，终态靠只读复查补齐——重跑前应修正轮询判据（查 `js.get("status")`）。

## 6. 复跑前置建议（供主理人处置，非本席动作）

- 重跑须在 GPU1（4090 / GPU-32e1a01e）空闲、free ≥ 16,384 MiB 地板线以上时进行（准入 `waterline` 拒因）；如他任务占用，须由主理人协调调度，本席不杀进程、不改 admission 配置。
- 建议先确认 cond_cache 命中口径：若期望未命中路探针实跑，需确认当前索引无本图 cfp 条目（本轮实跑前 28 条全无 scalars 子面，但 cfp 命中判据以网关日志为准）。

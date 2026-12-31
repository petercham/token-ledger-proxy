# MUSIC3 分段标量回传真机实跑（重跑）— 证据（2026-12-24）

- 执行席：music-split-realrun（真机实跑测试席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`
- 目标（同上一轮）：验证 MiniMax Music3 分段 scalar_return 两阶段真机生效（T 腿探针 `912<n>` 读回 TE 实际时长 `seconds` 后，D 腿空 latent `seconds` 被改写、不再吃写死 120.0）。
- 纪律：只跑测试、只写证据；零代码改动、零进程操作、零配置改动；唯一写域＝本证据文件。key 经请求头直达（未落盘）——证据内不回显 key 本身。
- 上一轮证据（未覆盖）：`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN-20261224.md`（准入水位拒发，scalar 链未触达）。

## 1. 前置与参数

- GPU 水位（重跑前现读）：GPU1（RTX 4090 / GPU-32e1a01e）free 23,651 MiB ≥ 地板 16,384 MiB；GPU0 free 28,486 MiB；三宿主队列全空。
- 参数同上一轮（取自 `.collab/evidence/MUSIC3-REALTEXT-TEST-20261224.md`）：节点 13 caption=`upbeat pop song, catchy chorus, female vocals, energetic drums and synth bass`、lyrics 8 行、seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50；节点 9 seed 0/steps 30/cfg 1.7/euler/simple/denoise 1.0；节点 15 seconds 120.0、batch_size 1。模板原件空串字段内存改写，模板文件零写。
- 驱动 v2 修正轮询判据（网关 `GET /comfy/history/{pid}` 返回 entry 本体，查 `js["status"]`）。
- cond_cache 现读（重跑前）：17 条索引条目，`scalars` 子面条目 0 条。

## 2. 两次实跑原始读数（同参数、连续提交）

### 2.1 第一次重跑：prompt_id `658092f3ac4841f1a83d57f674ac0975`（21:22:52 提交，60.1s 收口）

- `POST /comfy/admin/split-switch` → 200 `{ok, value: true}`；提交 → 200；网关 history `status_str=success`，`close={"outcome": "done"}`，outputs `35` → `audio_minimax_music3_00029.flac`。
- metering：submit `kind_task=split`；close `outcome=done, lat_s=52.6, legs=[["D",1101],["B",3001]]` —— **无 `["T",2001]` 腿行**。
- 三宿主日志增量（基线偏移之后）：c2001/c1101/c3001 **全部 0 字节**。
- ffprobe：`audio_minimax_music3_00029.flac` 13,115,801 B，duration **119.989116 s**，44100 Hz 双声道 flac，bit_rate 874,466。

### 2.2 第二次重跑：prompt_id `aaf544ab015a4f34991775dc6fb7a17b`（21:24:16 提交，10.0s 收口）

- 网关 history `status_str=success`，`close={"outcome": "done"}`，outputs `35` → `audio_minimax_music3_00030.flac`。
- metering：close `outcome=done, lat_s=3.9, legs=[["D",1101],["B",3001]]` —— 无 T 腿行；admission 仅 D/B 两腿准入行。
- 三宿主日志增量：c2001/c1101/c3001 **全部 0 字节**（D 腿 5ms 级收口＝`execution_cached` 命中）。
- ffprobe：`audio_minimax_music3_00030.flac` 13,115,801 B，duration **119.989116 s**，44100 Hz 双声道 flac，bit_rate 874,466（与 00029 **逐字节同尺寸同时长**——D 腿缓存命中回显同 latent，产物为 00029 的确定性回显，非独立计算）。

### 2.3 段宿主 history 取证（按上游段 prompt_id，只读）

| 段宿主 | 段 prompt_id | 时间（本地） | 图节点 | 关键读数 |
|---|---|---|---|---|
| 2001（T） | `ccd5d4ab-46db-4701-b31a-b203edce36d9` | 20:59:15.202 → 20:59:26.399 | 7、10、13、9101、9102 | 无 912 探针；outputs={}（SaveConditioning 零回显）；**落盘 cfp `2a89b75336ee5c5e6e48dbae` 的 pos/neg safetensors**（缓存根 mtime 1798117205.88/.90，与本段结束时刻一致） |
| 1101（D） | `1cfcb2bb-6425-4a37-a374-cc17dc4b5961`（对应 658092f3） | 21:22:52.580 → 21:23:39.854（47.3s） | 6、9、15、9001、9111、9112 | 节点 15：`{"seconds": 120.0, "batch_size": 1}`（**字面量 120.0，未改写**）；9111/9112 ConditioningLoader 读 `facade_cfp_2a89b75336ee5c5e6e48dbae_{neg,pos}.safetensors`；outputs `9001` → `facade_658092f3ac48_ab_00001_.latent` |
| 1101（D） | `13d6897a-e0aa-4d3c-9271-61e25a469fba`（对应 aaf544ab） | 21:24:17.168 → 21:24:17.173（5ms） | 同上 | `execution_cached: nodes=["6","15","9","9111","9112"]`（全节点缓存命中，零执行） |
| 3001（B/V） | `f155af5b-c2fc-4b5e-a14f-57a296cc3402` / `fe0ac4c6-d56f-486e-843e-b03d2319c484` | 21:23:41.079 → 21:23:43.889 / 21:24:17.673 → 21:24:19.497 | 8、12、35、42、43、9002 | LoadLatent 9002 读 D 腿 latent 缓存 → SaveAudio 出 00029 / 00030 |

- 2001 history 全量仅 2 条：`21b27973-1b48-4b33-9d02-1635a45382e1`（19:59:26，图仅 `9121: SaveScalarProbe {value: 30.0}`，outputs `{"9121": {"scalar": [30.0]}}` —— **探针类注册可用、回显形制符合 `_read_probe_scalars` 期望**，但该段是 19:59 的独立探针注册验收段，非本任务提交）与 `ccd5d4ab`（本任务 T 腿，**无探针注入**）。
- 网关 history 回显 `prompt` 为提交原始图（`history_entry` 只回 `self.graph_frozen`，段图不入包——取证须直查段宿主 history，代码现读 `split_gateway.py:362-379`）。

### 2.4 cond_cache 路径判定

- 第一次重跑：T 腿**实跑**（ccd5d4ab，11.2s 执行）落盘 cfp `2a89b75336ee5c5e6e48dbae` 的 pos/neg safetensors；D 腿 ConditioningLoader 读缓存根同名件。收口后 cond_cache 索引仍 **17 条、无 `scalars` 子面**（未命中路 store 未写 scalars 子面——与代码 `if _scalar_return and scalar_rewrites else None` 一致：配方非 scalar_return 时不写）。
- 第二次重跑：T 腿**零提交**（legs 无 T 行）＝cond_cache 命中（cfp 键集合 refs、复制成功）；D 腿全缓存命中。**命中侧 `shape_scalar_read_miss` 未触发**——因配方根本不是 scalar_return（见 §3），命中侧标量归一分支（`_scalars_to_rewrites`）未进入。两次实跑**均未走 T 腿探针读标量路径**。

## 3. 根因定谳：本模板配方判 `same_leg`，scalar_return 三锚点永不触发

代码现读链（逐环）：

1. 模板节点 15 `EmptyMiniMaxMusic3LatentAudio` 的 `seconds` 是**字面量 120.0**（非连线），`batch_size` 亦字面量 1；节点 13 `MiniMaxMusic3TextEncode` 的标量输出 1（`media_profile.TE_SCALAR_OUTPUTS` 登记，`seconds`）**全图无消费者**。
2. `split_rules.shape_cross_leg`（:338-351）：遍历 `shape_params ∪ {batch_size}`，`if not (isinstance(v, list) and len(v) >= 2): continue  # 字面量 / 缺位 → 同腿`；无连线 → `cross=[]`、`same=True`。
3. `derive`（:1121-1126）：`shape = {"medium": "audio", "disposition": "same_leg" if same_leg else "scalar_return", "edges": cross_edges}` → 本模板恒判 **`same_leg`**、edges 空集。
4. `run_split`（:3467-3468）：`_scalar_return = _shape.get("disposition") == "scalar_return"` → **False** → 探针注入（:3541）、读标量（:3579）、D 图改写（:3652）三锚点**全部跳过**，D 图节点 15 `seconds` 保持提交字面量 120.0。
5. `wiring_defect` 判据 C1（:355-370）：TE 标量输出全图无消费者 + 空 latent shape 参数为字面量 → **C1 丢弃型**命中（只入 `_diag` 内部诊断面，不改图、不上报——故网关 history 无此面可取证）。

**结论：scalar_return 机制代码本身未被本轮验证（未执行）；本模板接线缺口使配方恒落 same_leg。** 机制是否生效取决于把节点 15 `seconds` 改为连线 `["13", 1]`（TE 标量输出）后配方是否判 scalar_return 并注入探针——该改线属模板/上游工作流面（不在本席写域，本席未改模板）。

## 4. 验收判据逐项

| 判据 | 结果 | 依据 |
|---|---|---|
| (a) 探针 `912<n>` scalar 被读到 | **✗ 未达成（未触发）** | 两次实跑 T 段图均无 912 探针（ccd5d4ab 节点仅 7/10/13/9101/9102）；2001 唯一 9121 条为 19:59 独立探针注册验收段（scalar=[30.0]，证明探针类可用，非本任务） |
| (b) D 腿 seconds == 探针 scalar 且 ≠ 120.0 | **✗ 未达成** | D 腿 history 图节点 15 `seconds` 两次均为字面量 **120.0**；AR 未在 D 腿执行（AR 在 T 腿 TE 内，T 腿 c2001 日志增量 0 字节——本轮 T 腿 11.2s 执行的 AR 段未进 console 日志文件；上一轮直投 1101 测得 AR 停步 1632/3001 帧未跑满，120.0 系模板字面量上限而非 TE 实际时长回传） |
| (c) 输出时长 ≈ scalar 换算（容差 2s） | **✗ 未达成（未可判）** | 无探针 scalar 可换算；产物时长 119.989116s ≈ 字面量 120.0 上限（系 D 腿以 120.0 字面量生成的结果，与"scalar 换算"口径无关）；00030 为 D 腿全缓存命中回显（非独立计算） |
| (d) 无 ShapeHardFail / 无 passthrough 折叠 / 无两腿重跑 | **✓ 成立** | 两次收口均 `done`；`kind_task=split`（非 passthrough）；无 ShapeHardFail 行/异常；腿序 T→D→B 各一次（第二次 T 命中缓存零提交、D 全缓存命中，属缓存语义非重跑） |

**总判定：scalar_return 真机生效未验证（配方判 same_leg，机制未执行）；(a)–(c) 未达成、(d) 成立。** 按禁止 fallback 纪律：不以串行基线替代、不报成功、不改模板/代码/缓存。听感：产物 00029/00030（00030 为缓存回显），**待用户判**（本席不下听感结论）。

## 5. 未覆盖面 / 建议（供主理人处置，非本席动作）

1. **连线缺口**：节点 15 `seconds` 需连线 `["13", 1]`（TE 标量输出）后配方方判 scalar_return；连线改动属模板面（`workflows.local/audio_minimax_music_3.json`），需主理人/上游席位改定并重验。
2. scalar_return 三锚点（注入/读/改写）真机行为：仍全部未覆盖（需连线模板重跑）。
3. cond_cache 命中侧 scalars 持久化/消费：未覆盖（配方非 scalar_return 时 store 不写 scalars 子面；命中侧归一分支未进入）。
4. T 腿 AR 停步帧数本轮未取证（c2001 日志增量 0 字节——宿主 console 日志文件在 T 腿执行时未落行，段 history 无 AR 帧数面）；上一轮直投基线为 1632/3001 帧。

# MUSIC3 分段标量回传真机实跑（A 方案：模板 15 改连线）— 证据（2026-12-25）

- 执行席：music-split-realrun（真机实跑测试席）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`
- 目标：模板节点 15 `seconds` 改连线 `["13", 1]` 后，重验 scalar_return 三锚点（配方判 scalar_return → T 腿注入 `912<n>` 探针 → 读标量 → D 腿改写 `seconds`）。
- 纪律：唯一写域＝模板文件（+ `.bak` 备份）与本证据文件；零代码改动、零进程/配置改动、不 commit。key 经请求头直达（未落盘）——证据内不回显 key 本身。
- 前两轮证据（未覆盖）：`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN-20261224.md`（准入拒发）、`MUSIC3-SPLIT-SCALAR-RETURN-REALRUN2-20261224.md`（配方判 same_leg 根因定谳）。

## 1. 备份与改线

### 1.1 备份（先行）

- 原模板：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\audio_minimax_music_3.json`（2,315 B，mtime 2026-11-28 04:02）。
- 备份：同目录 `audio_minimax_music_3.json.bak-20261225`（2026-12-25 04:11 复制）。
- 逐字节核对：`cmp` → **IDENTICAL**；sha256 两文件均为 `7ebb9204ef75afdd30d15447fb0995df61d78700712a85fdf7e95be70a14420b`。

### 1.2 改线（仅此一处）

节点 15 `EmptyMiniMaxMusic3LatentAudio`：

```diff
   "15": {
     "class_type": "EmptyMiniMaxMusic3LatentAudio",
     "inputs": {
-      "seconds": 120.0,
+      "seconds": ["13", 1],
       "batch_size": 1
     }
   },
```

（`["13", 1]` = `MiniMaxMusic3TextEncode` 输出 1 的 seconds 标量；`batch_size` 保持 1。）

### 1.3 改后校验

- `json.load` 解析 OK；11 节点逐字与备份对比：**仅节点 `15` 有差异**，其余 10 节点零动。
- 全图 `["13", 1]` 消费者恰一处：`('15', 'seconds', ['13', 1])`。
- 改后节点 15：`{"class_type": "EmptyMiniMaxMusic3LatentAudio", "inputs": {"seconds": ["13", 1], "batch_size": 1}}`；节点 13 入参未动（caption/lyrics 空串模板原件、seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50）。

## 2. 前置门与实跑

- 前置门现读（提交前）：GPU1（RTX 4090 / GPU-32e1a01e）free **18,521 MiB ≥ 16,384 MiB** ✓；GPU0 free 35,880 MiB；三宿主队列全空。
- `POST /comfy/admin/split-switch` → 200 `{ok, value: true}`；提交 prompt_id **`cdcac1feaf3d40f580097344216d0109`**（2026-12-25 04:11:33），参数复用（真实 caption/lyrics、seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50、节点 9 seed 0/steps 30/cfg 1.7；模板空串字段内存改写）。
- 网关 history：`status_str=error`，`close={"outcome": "error", "arm": "execution_error", "error": "VRAM admission rejected before B submit (ledger: facade_admission.jsonl, unlock_ref=waterline)"}`，outputs={}。
- metering：submit `kind_task=split`、`wf_sig=276c925f3487d03e`（改线后指纹变化）；close `outcome=error, lat_s=56.3, legs=[["A", 1101]]` —— **仅 A 段（1101）腿行**，无 T/D/B 腿。

## 3. 原始读数：走的是 A/B 两腿兜底，非三段标量链

### 3.1 admission 台账尾行

```
{"verdict": "admitted", "ts": 1798143093, "avail_gb": 32.64, "pad_gb": 2.0, "leg": "ram", "seg": "A"}
{"leg": "gauge", "ts": 1798143149, "seg": "A", "file": "minimax_music3_dit_fp16.safetensors", "attributed": false, "outcome": "absent"}
{"leg": "gauge", "ts": 1798143149, "seg": "A", "file": "minimax_music3_text_encoder_pruned_int8_convrot.safetensors", "attributed": false, "outcome": "absent"}
{"ts": 1798143149, "role": "B", "gpu_uuid": "GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8",
 "free_mib": 5049, "d_floor_mib": 16384, "resident_note": "", "verdict": "rejected", "unlock_ref": "waterline"}
```

（ts 换算：1798143093=04:11:33 提交、1798143149=04:12:29 B 段准入拒发。**拒发时刻 GPU1 free 仅 5,049 MiB**——A 段在 1101 上先行执行并常驻 DiT+TE 权重（19,090 MiB），B 段准入地板线 16,384 MiB 无法满足 → 拒发。A 段与 B 段同卡（GPU1）串行执行时，B 段准入在 A 段卸载前判定 → 结构性撞水位。）

### 3.2 1101 段 history（段 prompt_id `83cf4624-ce03-4640-b56e-d04cdb27910c`，04:11:33.404 → 04:12:28.668，55.3s）

图节点：`6、7、9、10、13、15、9001` —— **A/B 两腿兜底图**（`apply_a` 形态：TE+采样器+空 latent+SaveLatent 9001），非三段 T 图：

- 节点 15：`{"seconds": ["13", 1], "batch_size": 1}` —— **连线已生效**（提交图节点 15 为连线态，非字面量）。
- 节点 13/9/10 入参与提交一致；outputs `9001` → `facade_cdcac1feaf3d_ab_00001_.latent`。
- 2001（T）history 尾条仍为 2026-12-24 22:20 的旧条目 —— **T 段零提交**；3001（V）尾条仍为 21:24 旧条目 —— **V 段零提交**；三宿主 console 日志增量全 0 字节（同前轮日志文件未落行现象）。

### 3.3 cond_cache

- 实跑后索引 **18 条**（前轮 17 条 + 1 条新条目，`scalars` 子面仍 0 条）——新条目由 A/B 两腿兜底的 T 段内 TE 执行落盘所致（cfp 判据以网关日志为准，本轮未取网关 console 日志——网关进程 stdout 不落文件，本席只读面无网关日志可查，具名登记为未覆盖面）。
- cond_cache 命中/未命中分支本轮**未进入**：任务在三段链路受理后走了两腿兜底（A/B），标量链未触达。

## 4. 验收判据逐项

| 判据 | 结果 | 依据 |
|---|---|---|
| (a) 配方判 scalar_return + T 腿注入 `912<n>` 探针、读回 scalar | **✗ 未达成（未触达）** | 任务走 A/B 两腿兜底，T 段零提交；无 912 探针注入、无 `outputs["912<n>"]["scalar"]` 可读。配方是否判 scalar_return 无直接证据面（网关无日志文件；wf_sig 已变 `276c925f3487d03e` 与改线相关，但配方判据只能由连线形态推断——`shape_cross_leg` 对 `["13",1]` 连线且源 ∈ cond 闭包应判跨腿边，**推断非实测**，如实登记） |
| (b) D 腿 history 图节点 15 seconds 被改写为探针值（≠ 120.0） | **✗ 未达成（未触达）** | D 段零提交；1101 A/B 图节点 15 保持连线 `["13", 1]`（连线态本身非改写字面量） |
| (c) 输出 flac 文件名 + ffprobe 时长 ≈ scalar 换算（容差 2s） | **✗ 未达成** | outputs={}，无产物；B 段准入拒发，任务未收口成功 |
| (d) 无 ShapeHardFail / 无 passthrough 折叠 / 无两腿重跑 | **✗ 不成立（两腿兜底已触发）** | `legs=[["A", 1101]]`＝`run_generic_ab` 两腿兜底已执行（A 段实跑 55.3s）；非 ShapeHardFail、非 passthrough（`kind_task=split`），但收口 error（准入拒发） |

**总判定：A 方案连线已生效（节点 15 `["13", 1]` 唯一消费者、其余节点零动），但 scalar_return 三锚点仍未验证——任务在准入层 B 段水位拒发前走了 A/B 两腿兜底。** 按任务纪律：准入再次拒发 → **立即停手、不重试**；改线保留（任务明示改线可留）；不回滚、不清缓存、不动进程/配置。听感：无产物，**待用户判**。

## 5. 未覆盖面 / 建议（供主理人处置，非本席动作）

1. **准入结构性撞水位**：A 段（DiT+TE 常驻 GPU1）执行后 B 段准入在卸载前判定 free 5,049 < 16,384 → 拒发。重验须在 GPU1 空闲且 A 段完成后显存回落时序可满足 B 段准入，或由主理人协调 admission 时序/同卡调度（本席不改 admission 配置、不杀进程）。
2. 配方判 scalar_return 的直接证据面：网关进程 stdout 未落文件，本席只读面无网关日志；重验时建议由主理人提供网关日志或段 history 取证路径。
3. 三锚点真机行为（探针注入/读标量/D 腿改写）与 cond_cache 命中侧 scalars 路径：仍全部未覆盖。
4. 模板改线已留（节点 15 连线态）；如需回滚，以 `.bak-20261225` 逐字节恢复（sha256 `7ebb9204…`）。

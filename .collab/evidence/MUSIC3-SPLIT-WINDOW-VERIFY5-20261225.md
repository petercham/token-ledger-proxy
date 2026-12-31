# MUSIC3 分段标量回传真机实跑验证（停机窗口第 5 轮）— 证据（2026-12-25）

- 执行席：music-split-window-verify5-run（真机实跑验证席，串行单席独占）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主：`C:\Work\ComfyUI-cu130`（1101 D/full、2001 T、3001 V）；网关 8080
- 凭据：指纹 `514c6a7e`（label「机主」，`data/auth-keys.json` 在册）——明文仅经主理人派单消息直达、只进请求头，**本证据零明文 key**。生成上限 1 次、只跑测试只写证据、未改代码/模板/配置（除步骤 6 守护恢复一处）、未重启任何进程、未 commit、未 push。
- 判定总览：**三锚点全部未达成（红点）——任务走 A/B 两腿兜底（`legs=[["A",1101],["B",3001]]`、`outcome=done`），T 段（2001）与 D 段（1101 采样段）零提交，标量回传链未触达。** 但与前四轮不同：本轮 B 段准入通过、产物成功产出（65.19s），失败形态收窄为「配方未判 scalar_return / 未走三段拆分」而非准入拒发。听感：待用户判。

## 1. 前置门（只读，提交前）

| 门 | 读数 | 结论 |
|---|---|---|
| GPU1（GPU-32e1a01e）free ≥ 16,384 MiB | 23,803 MiB（total 24,564 / used 336；提交前最后一采 12:55:24 同读 23,803） | ✓ |
| 三宿主 `/queue` 均空 | 1101 / 2001 / 3001 均 `{"queue_running": [], "queue_pending": []}` | ✓ |
| 2001 `GET /object_info/SaveScalarProbe` | HTTP 200，节点已注册（input required value FLOAT） | ✓ |
| 8080 `/health` | HTTP 200 `{"ok":true}` | ✓ |
| `plugin_declaration.json` split_switch | `"split_switch": {"value": true}`（gateway/plugins/comfy_split/plugin_declaration.json:136-138） | ✓ |
| `config.json` comfy-A `enabled: 0`（窗口仍开） | 顶层 `guard_entries[0]`（行 195-214）`enabled: 0` | ✓ |

- 凭据缺口与补发：首轮派单正文未见明文 key，本席发四字段求助包停手；主理人补发 key 后立即执行唯一提交（12:55:24 前置复采通过 → 提交）。

## 2. 提交（唯一 1 次）

- prompt_id：**`376ab25f3b6c46fe9386fabbcda3397c`**
- 受理响应：HTTP 200 `{"prompt_id": "376ab25f3b6c46fe9386fabbcda3397c", "node_id": "376ab25f3b6c46fe9386fabbcda3397c"}`（12:55:24 前后，经 8080 `POST /comfy/prompt`，请求体 `{"prompt": <图>}`）。
- 提交图：现行连线态模板 `workflows.local\audio_minimax_music_3.json`（节点 15 `seconds: ["13", 1]` 已在模板内）+ 节点 13 caption/lyrics 逐字取 `MUSIC3-REALTEXT-TEST-20261224.md`；seed 0 / max_duration 120.0 / cfg 1.7 / top_k 50；节点 9 seed 0 / steps 30 / cfg 1.7 / euler / simple / denoise 1.0。临时图落 `.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/submit_graph.json`（零 key）。
- 网关 history 轮询：`/comfy/history/<id>` 未带 key 时 HTTP 401（轮询 300s 全 401，未取到网关侧收口体）；改以计量册 + 三宿主 history 只读收口判定（见 §3-§4）。提交后未重提、未补提。

## 3. 收口事实（计量册 + 准入台账）

计量册 `data/comfy-split-leg/facade_task_metering.jsonl` 行 135238-135239：

```
135238: {"ts": 1798174526, "leg": "submit", "prompt_id": "376ab25f3b6c46fe9386fabbcda3397c", "wf_sig": "276c925f3487d03e", "family": ["minimax-music3"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 30, "batch": 1}
135239: {"ts": 1798174588, "leg": "close", "prompt_id": "376ab25f3b6c46fe9386fabbcda3397c", "outcome": "done", "lat_s": 62.5, "legs": [["A", 1101], ["B", 3001]], "gpu_s_norm": 64.0}
```

准入台账 `data/comfy-split-leg/facade_admission.jsonl` 尾行（本轮）：

```
{"verdict": "admitted", "ts": 1798174526, "avail_gb": 34.92, "pad_gb": 2.0, "leg": "ram", "seg": "A"}
{"leg": "gauge", "ts": 1798174585, "seg": "A", ... outcome: "absent"}（×2）
{"verdict": "admitted", "ts": 1798174587, "avail_gb": 33.63, "pad_gb": 2.0, "leg": "ram", "seg": "B"}
{"leg": "gauge", "ts": 1798174588, "seg": "B", "file": "minimax_music3_dav.safetensors", outcome: "absent"}
```

- B 段准入本轮**通过**（与 REALRUN3 的 `free_mib 5049 rejected` 不同）——A/B 两腿在 1101 先行算完并卸载后 B 段准入时水位满足；但 legs 仍为两腿兜底形态，无 T/D/B 三段腿。

## 4. 三锚点逐项读数

### 锚点 ① T 腿探针读回值 —— ✗ 红点（未触达）

- 2001（T）history 最新条目仍为 2026-12-24 14:20:12 UTC（`9bff6c0b…`），本轮窗口（1798174526-1798174588s）内**零提交**；全 history 唯一 `912*` 节点为旧条目 `21b27973…`（2026-12-24 11:59:26 UTC，`9121 SaveScalarProbe value 30.0`，`outputs.scalar [30.0]`）——非本轮。
- 无本轮 `912<n>` 注入、无探针读回值可读。

### 锚点 ② D 腿改写值 —— ✗ 红点（未触达）

- 1101（D）本轮两条 history：
  - `e49ddc32-8ce2-4bd5-99bf-982d07627b86`（start 1798174526698，status success）：节点 `6、7、9、10、13、15、9001`——**A/B 两腿兜底 A 图**（TE+采样器+空 latent+`SaveLatent 9001`，`filename_prefix: Latent\facade_376ab25f3b6c_ab`）。节点 15：`{"seconds": ["13", 1], "batch_size": 1}`——**连线态原样**，非探针值改写字面量（≠ 120.0 的改写未发生，连线本身非改写）。
  - `15307cb5-63aa-4841-9df9-b1fccd276b77`（start 1798174586216，status success）：`EmptyLatentImage 64×64` + `SaveLatent`（`latents/ab-pre-b-reclaim/`）——B 段前置回收占位图，非 D 段采样图。
- 无 D 腿（采样段）独立提交；无节点 15 seconds 被改写为探针值的证据。

### 锚点 ③ B 段准入 + legs + 收口 —— ⚠ 部分（准入通过但腿形态为两腿）

- B 段准入：**通过**（admission 尾行 `seg B verdict admitted`，见 §3）。
- metering legs：`[["A", 1101], ["B", 3001]]`——含 B/3001 ✓，但**无 T/2001 与 D/1101 两段**，close `outcome: done`（非 error）。
- B 段（3001）history `659f18eb-0641-43b5-952f-dfb78f035e6b`（start 1798174587438，success）：节点 `8、12、35、42、43、9002`（`LoadLatent facade_376ab25f3b6c_ab_00001_.latent`），outputs 节点 35 → `audio_minimax_music3_00031.flac`。

### 锚点 ④ 产物 ffprobe —— 产物存在，时长与 scalar 换算无从对号

- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\audio\audio_minimax_music3_00031.flac`，7,360,947 字节。
- ffprobe：codec flac、44100 Hz、双声道、**duration 65.190023 s**、bit_rate 903321。
- 无探针 scalar 值 → 无 scalar 换算基准，容差 2s 对号**不成立**（红点）。注：65.19s 与 REALTEXT 实算轮 AR 停步 1632 帧（约 54.4%）量级相符，但本轮无 AR 帧数取证面（宿主 console 日志未查），不作换算断言。

### 锚点 ⑤ cond_cache 索引摘录

- `data/comfy-split-leg/cache/cond_cache/index.json`：entries **18 条**（与 REALRUN3 后一致，无新增）；全部条目 `scalars` 缺位/为 null（`any scalars present: False`）——本轮未落 scalars 子面，与「T 段零提交」一致。

## 5. 失败处置与未覆盖面

- 按纪律：锚点缺失只记录、不重试提交、不改参数（已执行：唯一 1 次提交后零重提）。
- 失败形态定谳（本轮）：`kind_task=split`、`wf_sig=276c925f3487d03e`（连线态指纹），但执行走 `run_generic_ab` 两腿兜底（A/B legs + `facade_…_ab_00001_.latent` 命名 + `ab-pre-b-reclaim` 占位图三证）。配方是否判 scalar_return 仍无网关日志直接证据面（8080 history 未带 key 时 401；网关 stdout 不落文件），**推断非实测**——与 REALRUN3 同一未覆盖面。B 段准入时序问题本轮已不复现（准入通过），剩余阻塞面收窄为**配方/拆分判定未进入三段标量链**。
- 听感：未做判定（用户本人判）。产物路径见 §4 锚点 ④。

## 6. 守护恢复

- 实跑收口（done）后恢复：`config.json` 顶层 `guard_entries[0]`（comfy-A, port 1101）`enabled: 0 → 1`，行 214 定点改写（首轮脚本因顶层结构误判 `guard_entries` 中止未写入，复核后重写成功）。
- 写后复核：`grep` 行 214 `"enabled": 1`；`json.load` 校验通过；`guard_services` 与 `backend_plugins[0].guard_entries` 声明面零动（plugin guard_entries comfy-A/comfy-B/comfy-V6 均为 1，未改）。
- 恢复时间戳：**2026-12-25 13:01:07**（热读免重启看门狗）。改前备份：`.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/config.json.pre-restore.bak`。

## 7. 交付清单

- 证据件：本文件 `.collab/evidence/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225.md`。
- 临时件（零 key）：`.scratch/MUSIC3-SPLIT-WINDOW-VERIFY5-20261225/`（submit_graph.json、submit_once.py、evidence_probe.py、config.json.pre-restore.bak）。
- 零明文 key 自证：本证据与全部临时件未含 key 明文（key 仅经运行时环境变量 KEY_AT_RUNTIME 进请求头）。
- 未 commit、未 push；未改代码/模板；未重启任何进程；未发 `/free`/`/interrupt`；未提交任何宿主直连端口。

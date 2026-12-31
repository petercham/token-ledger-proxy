# MUSIC3 TE-only 解混淆实验验证（受阻回执：首发缓存命中，零新鲜执行）

- 日期：2026-12-25
- 席位：music3-te-only-deconfound（TE-only 解混淆实验验证席）
- 纪律：绕过 8080 网关直投宿主 `/prompt`；零 key；零改代码/配置/模板；零重启进程；生成上限 4 次（2001×2、1101×2）。首发即命中执行缓存、无新鲜 AR 段，按「任一轮异常停手、配额非目标」停手，剩余配额未消耗。
- 依据：定谳报告 `.collab/evidence/MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md`（停步口径：日志 tqdm 末值 = 实际帧数 + 2，帧数/25 = seconds）；对比报告 `.collab/evidence/MUSIC32-VS-34-COMPARE-20261225.md`；原图 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`。

## 一、预检（全过）

| # | 项 | 2001 | 1101 | 结论 |
|---|---|---|---|---|
| 1 | `GET /object_info/SaveScalarProbe` HTTP | 200 | 200 | 过 |
| 2 | `GET /queue` running/pending | 均 `[]` | 均 `[]` | 过 |
| 3 | 权重哈希唯一性 | 见下 | 见下 | 过 |
| 4 | `nvidia-smi` free 读数（只报读数） | GPU0 RTX PRO 5000 72GB：total 73415 / used 43988 / free **28226 MiB** | GPU1 RTX 4090：total 24564 / used 4260 / free **19879 MiB** | 读数已报；未做准入裁决 |

### 预检 3 细节（权重文件实体核验）

- 两宿主日志加载行载两条路径：`C:\Work\ComfyUI-cu130\ComfyUI\models\text_encoders\minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（1101 旧进程行 11088）与 `C:\Work\Projects\token-ledger-proxy\gateway\models\text_encoders\minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（两宿主多处）。
- 现读：`ComfyUI\models\text_encoders` 为 symlink → `/c/Work/Projects/token-ledger-proxy/gateway/models/text_encoders`（Dec 22 23:58，`models/` 下 checkpoints/diffusion_models/loras/vae 同型）；两路径为同一目录的两种表述，实体唯一。
- `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`：9,196,611,886 B（Nov 27 11:44），sha256 **`010b7416d2336a08c711bc22ee65849c9623069ddb7d89bec011a75699e52014`**。同目录无同名多版本。输入闭集的权重前提坐实。

## 二、图形制（以原图现读独立核对）

- 原图 sha256 现算 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`，与票面一致，来源未漂移。
- 节点 13（MiniMaxMusic3TextEncode）输入边祖先闭包递归核对：唯一输入边 `clip ← ["7", 0]`；节点 7（CLIPLoader）全字面量（clip_name/type/device）。**闭包 = {7, 13}**，无其他输入边源。
- TE-only 图 = 原图节点 7、13 逐字复制 + 探针节点 `9121`（SaveScalarProbe，`inputs {"value": ["13", 1]}`）；入参锁死：seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50、caption/lyrics 逐字一致。构建脚本与图落 `.scratch/MUSIC3-TE-ONLY-DECONFOUND-20261225/`（`build_graph.py`、`te_only_graph.json` 861 B）。
- 提交前自检：JSON 可序列化；除探针外所有连线源均在图中（无悬空边）——通过。

## 三、提交记录（仅 1 次，首发即停）

| # | 宿主 | prompt_id | 提交前日志锚点 | history 状态 | 探针 `outputs["9121"]` | AR 增量段 | Prompt executed |
|---|---|---|---|---|---|---|---|
| 1 | 2001 | `0c5ac3a8-0d71-4104-990f-18f463888717` | 行 9298 / 1,129,213 B | success，**`execution_cached` nodes `['7','13','9121']`**（execution_start 与 execution_success 相隔 4 ms） | `{"scalar": [31.28]}` | **无**（增量段 0 帧） | 0.01 s |

- 探针读回 31.28 与 2001 既往 T 腿（00032）同值——系缓存回显，非本次执行产出。增量段无 `AR sampling` 行，无可换算末值帧。
- 判定：首发命中执行缓存 → 零新鲜执行 → 实验前提（「同一输入在两宿主上新鲜执行」）未成立。按派单「任一轮 error 立即停手并如实报告，不得用剩余配额重试同一宿主」及配额非目标原则，**停手，未投 1101、未投第 2 次**。

## 四、缓存命中机制定谳（只读代码核查）

1. 宿主执行缓存键 = `CacheKeySetInputSignature.get_node_signature`（`comfy_execution/caching.py:102-128`）：class_type + IS_CHANGED 值 + 全入参签名（连线边以祖先序位、字面量按值），**不含 prompt_id/时间**；`MiniMaxMusic3TextEncode` 与 `SaveScalarProbe` 均无 `IS_CHANGED`/`fingerprint_inputs`/`NOT_IDEMPOTENT`（`nodes_minimax_music.py:10`、`custom_nodes/ComfyUI-Roundabout/nodes.py:293`）。
2. 2001 当前进程（行 9240 起）先跑 T 腿整图（含节点 13 签名），TE-only 子图签名与之兼容 → 全节点命中，`execution_cached` 回显旧输出。`POST /free`（`server.py:1294`）只清模型卸载/输出缓存，**不清执行结果缓存**。
3. 推论（代码级）：同一宿主进程内逐字相同的 TE-only 图第二次提交必然命中第一次的缓存——「同宿主两次」对照在不改图的条件下结构上不可执行；1101 当前进程（行 13540 起）仅跑过串行整图，其节点 13 签名键是否与 TE-only 子图键相同查不到（未试投，保配额），但即便 1101 第 1 次新鲜执行，同宿主第 2 次仍必命中缓存。
4. 因此本实验要成立，须先有宿主侧绕过/失效执行缓存的合规通道（改图参数会破坏入参锁定；重启进程被派单明禁；`/free` 无效）——本席无权自创通道，停手上报。

## 五、判读

- **未判读**：四次中仅 1 次提交且零新鲜执行，跨宿主/同宿主停步帧对比无数据。00032/00034 的 848 帧差仍按定谳报告 (b) 机制链归因执行环境，但「TE-only 双宿主直投」的实验性坐实未完成。
- 查不到项：① 1101 当前进程内 TE-only 子图签名是否命中串行整图缓存键（未试投）；② 宿主侧是否有未文档化的强制重算通道（源码中仅见 `--cache-none`/`--cache-classic` 启动开关，均需重启，不在本席授权内）；③ 2001 进程内缓存键的精确序位签名（未 dump 运行时）。

## 六、产出清单

- 本证据件：`.collab/evidence/MUSIC3-TE-ONLY-DECONFOUND-20261225.md`
- 实验工件（零改动宿主/仓内代码）：`.scratch/MUSIC3-TE-ONLY-DECONFOUND-20261225/{build_graph.py, te_only_graph.json, submit.py, r1-2001.json}`
- 明文 key：本轮未使用、未出现。

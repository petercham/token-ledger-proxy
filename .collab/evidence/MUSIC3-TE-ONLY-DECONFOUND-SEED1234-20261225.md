# MUSIC3 TE-only 解混淆实验验证（seed 1234 版）

- 日期：2026-12-25
- 席位：music3-te-only-deconfound（TE-only 解混淆实验验证席，续派）
- 纪律：绕过 8080 网关直投宿主 `/prompt`；零 key；零改代码/配置/模板/宿主启动参数；零重启进程；本轮新增提交上限 3 次（含上一轮缓存命中提交全任务共 4 次封顶）。任一轮 cache 命中即停手报告。只写本证据件（新文件）与 `.scratch` 工件。
- 前置：上一轮 `.collab/evidence/MUSIC3-TE-ONLY-DECONFOUND-20261225.md` 首发（seed 0）命中执行缓存停手；本轮按用户裁定 seed 改固定值 **1234**，Prompt 逐字不变，权重哈希上一轮已坐实（sha256 `010b7416…2014`）不再重算。
- 依据：定谳报告 `.collab/evidence/MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md`（停步口径：日志 tqdm 末值 = 实际帧数 + 2，帧数/25 = seconds）；原图 `.scratch/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY6-20261225/submit_graph.json`。

## 一、预检（快速，全过）

| # | 项 | 2001 | 1101 | 结论 |
|---|---|---|---|---|
| 1 | `GET /object_info/SaveScalarProbe` HTTP | 200 | 200 | 过 |
| 2 | `GET /queue` running/pending | 均 `[]` | 均 `[]` | 过 |

权重哈希：上一轮坐实 `010b7416d2336a08c711bc22ee65849c9623069ddb7d89bec011a75699e52014`（实体唯一），本轮不重算。两宿主提交前日志锚点：2001 行 9300 / 1,129,299 B；1101 行 13,615 / 1,857,547 B。

## 二、图形制

- 原图 sha256 现算 `1d7d457413d99b07e5174819b22fa81f0956aa346aa01531d1663e0f06e06f0f`，未漂移。
- 构建脚本 `build_graph_seed1234.py`：节点 13 祖先闭包递归核对仍为 {7}；节点 7、13 逐字复制，仅节点 13 `seed` 0→1234；脚本对除 seed 外全部入参逐项断言相等，caption/lyrics 逐行 `difflib` diff 为空；追加探针 `9121`（SaveScalarProbe，`inputs {"value": ["13", 1]}`）。图落 `.scratch/MUSIC3-TE-ONLY-DECONFOUND-SEED1234-20261225/te_only_graph_seed1234.json`（864 B）。
- 提交前自检：JSON 可序列化、无悬空边、seed 字段确为 1234——通过。fresh 判定口径：history 有 `execution_cached` 且 nodes 含 13/9121 或增量段无 AR 帧即 cache 命中；仅节点 7 命中（CLIPLoader，模型加载缓存）而 13/9121 新鲜执行计为 fresh。

### 基线图 → seed 1234 图 diff 证明（本派单硬约束 1 复核）

以基线工件 `.scratch/MUSIC3-TE-ONLY-DECONFOUND-20261225/te_only_graph.json`（896 B）为改前原文，`diff` 对比 seed 1234 图全文，唯一差异：

```
19c19
<    "seed": 0,
---
>    "seed": 1234,
```

caption、lyrics、max_duration、cfg_scale、top_k、节点 7 与探针 9121 逐字不动；未凭转述重写任何字段。权重唯一性与 sha256 未漂移（`010b7416…2014`，上一轮坐实，本轮不重算，派单前置门 2 沿用）；原图 sha256 本轮现算未漂移，闭包 {7, 13}、探针挂 `["13",1]` 本轮复核一致。

## 三、提交记录（实际 3 次，交错顺序 2001 → 1101 → 2001）

| 轮 | 宿主 | prompt_id | 提交前锚点（行/字节） | history | 探针 `outputs["9121"]["scalar"]` | AR 末值帧（行号） | 换算（末值−2 帧 → 秒） | Prompt executed | fresh/cache |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2001 | `097697c6-4c94-4620-8873-ae1ac0dc378d` | 9300 / 1,129,299 | success；`execution_cached` nodes `['7']` | `[54.08]` | **1354**（行 9303：`AR sampling: 45%\|████▌ \| 1354/3001 [01:31<01:50, 14.85it/s]`） | 1352 帧 → 1352/25 = **54.08 s**（与探针精确吻合） | 91.47 s（行 9305） | **fresh** |
| 2 | 1101 | `214f1b46-1a2a-4493-be9f-b2ec791fdaf4` | 13,615 / 1,857,547 | success；`execution_cached` nodes `['7']` | `[28.52]` | **715**（行 13,619：`AR sampling: 24%\|██▍ \| 715/3001 [00:12<00:39, 58.49it/s]`） | 713 帧 → 713/25 = **28.52 s**（与探针精确吻合） | 13.63 s（行 13,621） | **fresh** |
| 3 | 2001（第 2 次） | `283d7d4f-4b61-48db-86ff-69298087c8a2` | 9305 / 1,175,054 | success；`execution_cached` nodes `['7','13','9121']`（start→success 1 ms） | `[54.08]`（回显轮 1） | 无（增量段 0 帧） | — | 0.00 s（行 9307） | **cache 命中** |

- 轮 1/2 换算差：探针读回与「末值−2 帧 /25」**精确吻合**（容差 ≤0.02 s 内，实测差 0.00 s），停步口径再次坐实。
- 轮 3 按派单「仅当 1、2 均为 fresh 时再尝试 2001 第 2 次」执行；结果如上一轮定谳所预言：同宿主进程内逐字同图全节点命中缓存，无新鲜执行。如实记录并立即停手，未投 1101 重复轮。两宿主提交后 `/queue` 均空。

## 四、判读结论

- **跨宿主停步帧不同（fresh 数据）**：同一 TE-only 图、同一入参（seed 1234、caption/lyrics/max_duration 120.0/cfg_scale 1.7/top_k 50），2001 停 1354 末值帧（1352 实际帧 → 54.08 s），1101 停 715 末值帧（713 实际帧 → 28.52 s），相差 **639 帧**。输入差异假设排除——输入逐字相同、权重文件唯一、节点 13 入参锁定，停步发散归因执行环境坐实（与定谳报告 (b) 机制链一致：bf16 + int8 convrot 量化反量化 + SDPA 后端在 sm_120/sm_89 分裂 → logits 逐位不同 → top-k/multinomial 落点分叉）。
- **同宿主可复现性未测**：轮 3 命中执行缓存，无第二次新鲜执行；「同宿主两次是否可复现」仍查不到（上一轮已定谳：同进程逐字同图结构上必命中缓存，须宿主侧绕过/失效执行缓存的合规通道才能测，本席无权自创）。
- 与 00032/00034 的关系：seed 1234 下两宿主亦发散，说明发散不是 seed 0 特例；848 帧差（seed 0）与 639 帧差（seed 1234）方向同类、量级相近，均为两条独立随机轨迹的停步帧差。分段 vs 串行执行形态的残余疑虑已排除：本实验纯 TE-only、不接 DiT/VAE/KSampler，无分段形态变量。

## 五、查不到项

1. **同宿主新鲜执行可复现性**：轮 3 缓存命中；同进程内逐字同图第二次必命中（`CacheKeySetInputSignature` 键 = class_type + 全入参签名，无 IS_CHANGED/NOT_IDEMPOTENT；`POST /free` 不清执行结果缓存）。需宿主侧绕过通道（`--cache-none` 等须重启，本席无权）另案。
2. **发散首帧位置**：未 dump 两宿主 logits/hidden，无法定位两轨迹首次分叉帧（仅知停步帧差）。
3. **速度差根因**：2001 约 14.85 it/s vs 1101 约 58.49 it/s（4 倍差），与定谳报告 §3.3 同类，查不到（需运行时剖析）。

## 六、产出清单

- 本证据件：`.collab/evidence/MUSIC3-TE-ONLY-DECONFOUND-SEED1234-20261225.md`（新文件，未覆盖上一轮证据件）
- 实验工件：`.scratch/MUSIC3-TE-ONLY-DECONFOUND-SEED1234-20261225/{build_graph_seed1234.py, te_only_graph_seed1234.json, submit.py, s1234-r1-2001.json, s1234-r1-1101.json, s1234-r2-2001.json}`
- 明文 key：本轮未使用、未出现。

## 七、复派核对（同日二次派单，零新增提交）

- 本实验已于同日完成并回报（任务 #223）：实际提交 3 次，① 2001 fresh、② 1101 fresh、③ 2001 第 2 次 cache 命中停手。全任务提交上限（seed 0 一次 + seed 1234 三次 = 4 次）已用完。
- 本节仅补齐硬约束 1 的基线图 diff 证明（§二末）；未新增任何提交，未改图、未改代码/配置、未重启宿主。

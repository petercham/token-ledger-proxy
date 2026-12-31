# TE-SM-DRIFT-NATURE-DETERMINATION-20261226：TE 权重在 sm120 / sm89 上的漂移定谳

- 席位：架构席（只读定谳席）· 日期：2026-12-26
- 纪律：全程只读；零改代码、零改配置、零重启/杀进程、零提交生成任务、零发请求。权重 sha256 与 safetensors 头为只读计算；源码锚点为现读 file:line。唯一可写文件＝本报告与回流件。
- 宿主：2001 = NVIDIA RTX PRO 5000 72GB Blackwell（sm_120）；1101 = NVIDIA GeForce RTX 4090（sm_89）。ComfyUI 0.44.2、torch 2.13.0+cu130 两宿主同版。
- 停步口径（全篇统一）：AR tqdm 日志末值 = 实际帧数 + 2；seconds = 帧数 / 25（fps=25，`comfy/ldm/minimax_music/ar.py:22` `AUDIO_FRAMES_PER_SECOND`）。来源：`.collab/evidence/MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md` §1.2（代码推导＋实测校准）。

## §一 结论先行（三问判词）

1. **漂移是否严重？——严重。** 同图同 seed（输入逐字相同）下，TE 的 AR 停步帧在 sm120 与 sm89 之间差 168～848 帧（6.72～33.9 s），跨宿主波形自首采样起完全发散（Pearson 互相关 ≈0、相对 L2 1.27～1.63）；TE conditioning 公共前缀逐元素 99.89% 不等（max abs diff 156.0、mean 0.7236）。幅度随 seed/文本大幅变化且方向可反转（seed 777 时 1101 更长 +609 帧，seed 424242 时 2001 更长 +364 帧）——**不可预测**。
2. **权重问题还是引擎侧问题？——引擎侧，非权重。** 两宿主 TE 用的是**同一物理文件**：`models/text_encoders` 是指向 `gateway/models/text_encoders` 的符号链接，inode 相同、sha256 相同（`010b7416…52014`），无按 sm 拆分的权重变体；`__metadata__` 为 `{comfy_model: minimax_music3_text_encoder, format: pt}`，648 张量（BF16 167 / U8 161 / F32 160 / I8 160），含 `lm_head_pruned` 与 int8 convrot 量化尺度（`weight_scale`）。权重文件本体一致，漂移来自 bf16＋int8 反量化与 SDPA 后端按架构分化的**数值执行路径**。
3. **是否属于正常？——属于「推理引擎跨架构执行不可复现」这一类正常机制现象，不属于权重损坏、不属于分段缺陷。** 「可跑但不可复现」：两宿主各自跑通、各自内部 AR 末值与探针 seconds 互核一致，但跨架构逐位不等。单宿主内可复现性有旁证（同宿主执行缓存命中返回逐字相同结果、三臂分段臂与全量臂 TE 同源时波形 corr 0.99998～0.999996），但**「同宿主新鲜重跑两次逐位相同」未做受控复测**，如实登记未证（§五）。分段本身无缺陷：T 在 sm120、D 在 sm89 的分段臂与全量 2001 波形近同源（corr 0.99998315 / rel_l2 0.005813），证明分段搬运保真、漂移只在 TE 换架构时产生。

## §二 实测量化表

### 2.1 两轮三臂（music3）

| 轮次 / seed | 臂 1 全量 2001 (sm120) | 臂 2 全量 1101 (sm89) | 停步帧差 | 臂 1↔臂 2 波形 | 臂 1↔臂 3 分段 (T=2001/D=1101/V=3001) |
|---|---|---|---|---|---|
| seed 314159（城市流行歌） | 611 帧 / 24.44 s（ffprobe 24.439002） | 779 帧 / 31.15 s（31.149569） | **168 帧 / 6.72 s** | corr **0.00231212**，rel_l2 **1.287772**，首发散采样点 0 | corr **0.99998315**，rel_l2 **0.005813**，首个 >1%·max 发散点 3.78 s |
| seed 271828（儿歌） | 468 帧 / 18.72 s（18.715283） | 1145 帧 / 45.80 s（45.789751） | **677 帧 / 27.08 s** | corr **−0.00061351**，rel_l2 **1.269142**，首发散采样点 0（>1%·max 点 53） | corr **0.99999667**，rel_l2 **0.002582**，首个 >1%·max 发散点 16.27 s |

来源：`.collab/evidence/TE-SM-THREEWAY-COMPARE-20261226.md`、`…-ARM3-COMPLETE-20261226.md`、`TE-SM-NURSERY-THREEWAY-20261226.md`。臂 3 两轮均与臂 1 时长逐字相同（探针 scalar = D 图 seconds 字面量 = 臂 1 AR 停步换算值）。注：儿歌轮臂 3 T 腿命中 2001 执行缓存（TE 结果逐字复用），DiT 隔离结论与上一轮等价，T 腿实跑性该轮未行使——已在源件登记。

### 2.2 串行双宿主复测（同图同 seed，两宿主全量）

| seed | 2001 (sm120) | 1101 (sm89) | 帧差 / 方向 | 公共前缀波形 |
|---|---|---|---|---|
| 777 | 846 帧 / 33.84 s | 1455 帧 / 58.20 s | **609 帧，1101 更长** | corr **0.003942**，相对差 1.552272 |
| 424242 | 852 帧 / 34.08 s | 488 帧 / 19.52 s | **364 帧，2001 更长（方向反转）** | corr **0.003064**，相对差 1.536550 |

来源：`.collab/evidence/SERIAL-TWO-HOST-COMPARE-20261225.md`、`…-SEED424242-20261225.md`。

### 2.3 TE 段残差（TE-only 双宿主，seed 20261225，跳过 DiT/VAE）

- 正 conditioning：shape 不同（2001 `(1, 856, 32768)` vs 1101 `(1, 1221, 32768)`，bfloat16）；公共前缀 856 帧逐元素**不等 28,018,032 / 28,049,408（99.89%）**，**max abs diff 156.0**，mean abs diff 0.7236152291297913；首个不同位置 `(0, 0, 0)`（2001 −0.44921875 vs 1101 −0.474609375）；856 帧中逐帧完全相等的帧数 **0 / 856**；帧 0 max diff 0.453125 → 帧 100 max diff 62.1875（分叉自首帧起，后段放大）。
- 负 conditioning（ConditioningZeroOut 后）：两份全零、完全相等——平凡相等，不计入保真证据。
- 标量互核：2001 探针 34.24（末值 858−2=856 帧）与 1101 探针 48.84（末值 1223−2=1221 帧）各自内部一致；两宿主之间停步帧与 seconds 不同。

来源：`.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`。

### 2.4 生图 TE 对照（确定性前向，非 AR 采样）

flux2-klein-9b / Qwen3-VL 8B FP8：shape 完全一致 `(1, 512, 12288)` float32，`attention_mask` 完全相等；`conditioning` 逐元素 **99.9957% 不等**（6,291,186 / 6,291,456），首个不同位置 `(0, 0, 0)`，**max abs diff 0.854492**，mean 0.00157715，逐行完全相等 0 / 512。量级约为 music3 的 1/183（max）、1/459（mean）——跨架构前向漂移普遍存在，但 music3 的严重性来自 AR 采样的离散放大（§四），而非前向漂移本身。

来源：`.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`。

### 2.5 幅度是否随 seed/文本变化、是否可预测

- 变化：五组同图对照停步帧差 168 / 677 / 609 / 364 / 365 帧（seed 0 案 782 vs 1630 帧差 848；seed 20261225 案 856 vs 1221 帧差 365），波形 corr 全部 |corr| < 0.01。
- 方向反转：seed 777 时 1101 长 609 帧，seed 424242 时 2001 长 364 帧——**哪边更长不可预知**。
- 结论：发散幅度与方向均由首个分叉帧的离散抽样决定，**不可从 seed/文本/参数预测**；只能说「跨架构停步帧与波形不可复现」，不能给出误差带。

## §三 权重同源性核实

| 核查项 | 锚点 | 读数 |
|---|---|---|
| 物理落点 | `ls -la C:/Work/ComfyUI-cu130/ComfyUI/models/text_encoders`（符号链接） | `text_encoders -> /c/Work/Projects/token-ledger-proxy/gateway/models/text_encoders`（Dec 22 23:58 建立） |
| 唯一物理文件 | `stat` 两路径 inode | 两路径 **inode 相同** `26177172834123406`，link count 1，字节数同为 **9,196,611,886** |
| sha256 | 只读计算 | 两路径 **相同**：`010b7416d2336a08c711bc22ee65849c9623069ddb7d89bec011a75699e52014` |
| 两宿主加载行 | `grep minimax_music3_text_encoder c2001-console.log / c1101-console.log` | 两宿主均载 `gateway/models/text_encoders/minimax_music3_text_encoder_pruned_int8_convrot.safetensors`（`Model storage policy: fast_disk=True paths=[...]`） |
| 按 sm 拆分变体 | `find C:/Work/ComfyUI-cu130 -maxdepth 4 -name "*minimax_music3_text_encoder*"` | **零命中第二个副本**；无 sm120/sm89 变体文件 |
| `__metadata__` | 只读解析 safetensors 头（8 字节长度前缀 + JSON） | `{"comfy_model": "minimax_music3_text_encoder", "format": "pt"}` |
| 张量构成 | 只读解析头 dtype 统计 | 648 张量：BF16 167 / U8 161 / F32 160 / I8 160；含 `lm_head_pruned`（pruned 分支，stop_token=0）；量化尺度键 `*.weight_scale` 齐备 → int8 convrot 量化形制坐实 |

结论：**权重文件本体两宿主同一、未损坏（无第二副本可供比对、无变体）、无按 sm 分流**。权重问题（损坏/不一致/变体）排除。

## §四 引擎侧分化机制

### 4.1 TE 调用链与随机源（输入闭集）

- 节点 `MiniMaxMusic3TextEncode`：`comfy_extras/nodes_minimax_music.py:10`（类定义）、`:34-41` `execute` → `clip.tokenize(...)` → `encode_from_tokens_scheduled`；输出 `seconds = conditioning[0][0].shape[1] / AUDIO_FRAMES_PER_SECOND`（`:41`）。
- AR 生成：`comfy/ldm/minimax_music/ar.py:234` `generate()`；播种 `ar.py:262` `torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))`；`derive_seed`（`ar.py:25-32`）为 blake2b 纯函数（person=`minimax-ttm`），无全局状态。
- 抽样：`sample_topk`（`ar.py:35-42`）`torch.topk` 取阈值 → `masked_fill` → softmax → `torch.multinomial(probabilities, 1, generator=generator)`（`:42`）；`_sample_c0`（`ar.py:219-232`）pruned 分支 `stop_token = 0`（`:223`）。
- 停步：`ar.py:288` 循环 `decode_limit + 1` 次（`decode_limit = min(int(max_audio_frames), MAX_AUDIO_FRAMES)`，`:251`）；`:293` `if int(pending_code.item()) == stop_token: break`；`ar.py:240-243` `should_use_bf16(device)` → 两宿主 GPU major ≥ 8 → 均 bfloat16（`comfy/model_management.py:1977` `should_use_bf16`）。
- 唯一随机源是该 `torch.Generator`：`minimax_music/` 子树 grep `torch.(rand|randn|manual_seed)` / `np.random` / `random.` 仅命中 `ar.py:42` 与 `ar.py:262`（`MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md` §二）。**给定逐位相同的 logits，停步必然相同**——发散只能来自 logits 逐位不同。

### 4.2 kernel 分发与 SDPA 后端（按架构分化的数值路径）

- TE 主干每层 `small_input=True`（`llama.py:1025`）→ `attention_pytorch`；RVQ depth decoder 同样 `small_input=True`（`ar.py:71`）。
- `comfy/ldm/modules/attention.py:972-975` `optimized_attention_for_device(device, mask, small_input)`：small_input 且 pytorch_attention_enabled → `attention_pytorch`。
- `comfy/ops.py:66-75` 后端优先级声明：`[FLASH_ATTENTION, CUDNN_ATTENTION, EFFICIENT_ATTENTION, MATH]`；`comfy/ops.py:83-85` `scaled_dot_product_attention`：`q.nelement() < 1024 * 128` 走裸 `F.scaled_dot_product_attention`（后端由 torch 按设备能力自动选）；大输入走 `sdpa_kernel(SDPA_BACKEND_PRIORITY, set_priority=True)`（`:92`）。**优先级表本身不按 sm 写分支，但各后端的 kernel 可用性与累加顺序随架构（sm_120 / sm_89）而异**——同一输入逐位不同输出。
- 量化：`comfy/text_encoders/minimax_music.py:70-74` `dtype = torch.bfloat16`、`operations = comfy.ops.mixed_precision_ops(quant_config, dtype)`；`comfy/ops.py:1454` `mixed_precision_ops`、`comfy/ops.py:1494-1511` `forward_comfy_cast_weights` 经 `CastBiasWeightContext`（`comfy/ops.py:485`）按输入 dtype 反量化后 `torch.nn.functional.linear`。反量化 kernel 按设备能力分发，静态代码查不到逐位结果（运行时 dump 才能证；见 §五）。
- `minimax_music/` 子树 grep `arch|major|sm_|get_device_capabilit` **零命中**——TE 代码本身无按型号分 kernel 的分支；全部宿主敏感性来自通用层（ops / attention / model_prefetch）。两宿主启动日志：pytorch 2.13.0+cu130、ComfyUI 0.44.2 同版；解释器分别为 `venv_cu130_sm120` / `venv_cu130_sm89`（sm 构建）。

### 4.3 因果链：logits 漂移 → top-k 边界翻转 → AR 轨迹分叉

1. bf16（8 位尾数）＋ int8 convrot 反量化：两卡 kernel 分裂不同 → 每层 hidden 逐位漂移（量级 2⁻⁸ 量级）。
2. SDPA 后端 kernel 累加顺序不同 → hidden 进一步逐位漂移。
3. `_guided_c0`（`ar.py:179-184`）用 conditioned 分布的 top-k 第 50 名阈值掩码 guided 分布；第 50/51 名概率接近时，微小漂移翻转候选集；即便候选集不变，guided 概率逐位漂移改变 softmax 的 CDF 边界。
4. `torch.multinomial`（`ar.py:42`）用同一 generator 的均匀随机数 u 与 CDF 比较选 token：**同一 u、不同 CDF → 选中不同 token**。这是放大点：连续的微小概率差在 CDF 边界处被离散化为完全不同的 token。
5. 连锁：c0 一旦不同，7 层 RVQ depth 抽样（`ar.py:186-206`）连锁不同 → feedback embedding 与 KV cache 不同 → 后续所有 logits 不同；停步判定（`:293`）在分叉后独立演化。停步帧差不反映任何「漂移量」，只反映两条独立轨迹各自首次命中 stop_token 的帧号。
6. 实测印证：帧 0 已不同（`(0, 0, 0)`），帧级 max diff 从帧 0 的 0.453125 增至帧 100 的 62.1875——分叉自首帧、后段放大，与机制链一致。

## §五 判词与边界

### 5.1 三分判

| 类别 | 判词 | 依据 |
|---|---|---|
| ① 权重文件损坏/不一致 | **排除** | §三：同一物理文件、inode 与 sha256 相同、无 sm 变体；`__metadata__` 与量化形制正常 |
| ② 推理引擎跨架构执行不可复现 | **成立（主因）** | §四：输入闭集（tokens+seed+权重+执行环境）；bf16/SDPA/量化反量化按架构分化 → logits 逐位漂移 → top-k 边界翻转 → AR 分叉。生图 TE 对照证明前向漂移普遍存在，AR 采样把它放大为停步帧级发散 |
| ③ 分段缺陷 | **排除** | §二：T 在 sm120、D 在 sm89 的分段臂与全量 2001 波形 corr 0.99998315～0.99999667、rel_l2 0.002582～0.005813、停步帧逐字相同；分段搬运保真，漂移只在 TE 换架构时出现 |

### 5.2 「可跑但不可复现」与单宿主内可复现性

- 可跑：两宿主三轮三臂＋串行复测全部 success/completed=true；各自 AR 末值与探针 seconds 互核一致（§二）。
- 不可复现（跨架构）：同图同 seed 逐元素 99.89% 不等、停步帧差 168～848 帧、波形 corr ≈ 0。**同 seed 不保证同停步**。
- 单宿主内可复现性：旁证有——同宿主执行缓存命中返回逐字相同 TE 结果（儿歌轮臂 3 T 腿命中、scalar 18.72 与臂 1 一致）；TE 同源时分段与全量波形近同源。**未证**：「同宿主新鲜重跑两次（绕过执行缓存）逐位相同」未做受控复测；CUDA graph 捕获状态跨 prompt 残留的可能性未被代码排除（`MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md` §五建议的同宿主连投对照未执行）。

### 5.3 未证项（如实登记）

1. **反向隔离未做**：T 在 1101、D 在 2001 的分段（同 DiT、TE 跨 sm）未测。当前只隔离了「同 TE、DiT 跨 sm」（残差 ≤0.005813 rel_l2、不触停步）与「TE 跨 sm」（决定停步与首采样发散）。
2. **臂 1↔臂 3 残差未拆分**：rel_l2 0.002582～0.005813 的来源（DiT 跨 sm 采样漂移 vs V 腿 3001 解码差异 vs 浮点累积）未逐项归因，只给总残差。
3. **反量化 kernel 逐位结果未证**：`CastBiasWeightContext` 在两宿主上反量化后权重是否逐位相同，需运行时 dump，静态代码查不到。
4. **SDPA 后端实际命中未证**：两宿主实际选中的后端（flash/cudnn/efficient/math）与 flash_kv 布局命中状态未在日志中出现，静态代码查不到；只证优先级表与小输入直通路径。
5. **命令行参数原文未证**：两宿主日志未打印启动参数行，`--deterministic` / `--fast` / `--disable-cuda-graphs` 实际取值查不到（仅由日志缺失 deterministic 行推断未开）。
6. **同宿主新鲜重跑可复现性未证**：见 §5.2。

### 5.4 处置含义（定谳边界内）

- TE 跨 sm 不可复现是引擎数值机制的预期现象，不是权重故障、也不是分段搬运缺陷；分段策略上「TE 必须与消费它的 DiT 同 sm」在波形层已证伪（§二 臂 1↔臂 3），真正不可跨 sm 的是「期望 TE 输出逐位相同」这一前提。
- 若业务需要跨宿主可复现的 TE 输出，须走另票立项（如固定后端/确定性模式的实测验证），本定谳不下施工结论。

## 附：证据来源清单

- `.collab/evidence/TE-SM-THREEWAY-COMPARE-20261226.md`（seed 314159 三臂首轮，臂 3 当时拒发）
- `.collab/evidence/TE-SM-THREEWAY-COMPARE-ARM3-COMPLETE-20261226.md`（臂 3 补全，三路两两波形）
- `.collab/evidence/TE-SM-NURSERY-THREEWAY-20261226.md`（seed 271828 儿歌三臂复跑）
- `.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`（TE-only 双宿主残差，seed 20261225）
- `.collab/evidence/MUSIC3-TE-STOP-DETERMINISM-INVEST-20261225.md`（停步机制与输入来源定谳）
- `.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`（生图 TE 跨宿主对照）
- `.collab/evidence/SERIAL-TWO-HOST-COMPARE-20261225.md`（seed 777 串行双宿主）与 `…-SEED424242-20261225.md`（seed 424242 复测）
- 源码：`comfy_extras/nodes_minimax_music.py:10,34-41`；`comfy/ldm/minimax_music/ar.py:25-42,71,179-184,219-232,234,240-251,262,288-299`；`comfy/text_encoders/minimax_music.py:70-74`；`comfy/ops.py:66-92,485,1454,1494-1511`；`comfy/ldm/modules/attention.py:972-975`；`comfy/model_management.py:1977`

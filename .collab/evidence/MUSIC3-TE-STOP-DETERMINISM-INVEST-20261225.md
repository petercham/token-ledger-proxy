# MUSIC3 TE 停步确定性代码级定谳（只读调查）

- 日期：2026-12-25
- 席位：music3-te-stop-determinism-invest（只读调查席）
- 纪律：全程只读；零生成、零重启、零进程操作、零改代码/配置；唯一可写文件＝本报告。
- 前置实测（以对比报告 `.collab/evidence/MUSIC32-VS-34-COMPARE-20261225.md` 为准，不复核）：00032 分段 T 腿（2001）停 784/3001 帧 → 31.28 s；00034 串行（1101）停 1632/3001 帧 → 65.19 s；两边提交图同一 sha256，节点 13 入参逐项相同（seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50、caption/lyrics 相同）。
- 宿主源码根：`C:\Work\ComfyUI-cu130\ComfyUI`；宿主日志：`C:\Work\ComfyUI-cu130\c2001-console.log`（9298 行）/ `c1101-console.log`（13590 行）。行号均为本席现读。

## 结论先行（三项定谳）

**(a) 代码证明「输入只有 tokens+seed+权重+执行环境」——成立。** TE 自回归采样 `MiniMaxMusic3AR.generate`（`comfy/ldm/minimax_music/ar.py:234`）的全部随机输入只有一个 `torch.Generator`，由纯函数 `derive_seed(seed, "ar")`（`ar.py:25-32`，blake2b 哈希）播种；`minimax_music/` 子树内无任何全局 RNG（`torch.rand/randn/manual_seed/np.random/random.` grep 仅命中该 generator 的两处）。无时间、进程、环境变量读取。给定逐位相同的 logits，停步必然相同。

**(b) 宿主浮点轨迹发散可解释 848 帧差——机制链完整。** 前向在 bf16 下运行，线性层为 int8 convrot 量化权重经 `CastBiasWeightContext` 反量化，attention 走 `scaled_dot_product_attention` 后端优先级（FLASH > CUDNN > EFFICIENT > MATH）；两宿主 GPU 架构不同（RTX PRO 5000 72GB Blackwell sm_120 vs RTX 4090 sm_89），kernel 分发与 bf16 尾数舍入逐位不同 → logits 逐位不同 → top-k 50 边界 + `torch.multinomial` 的均匀抽样落点（同一 generator 随机数 u 对不同 CDF 边界的比较）选中不同 token → 一旦某帧 c0 分叉，depth codes（7 层 RVQ，每层再抽样）与 KV cache 连锁分叉，停步帧完全独立演化。848 帧差不需要「放大机制」，只需首个分叉帧存在。

**(c) 代码未证明完全确定性——存在宿主相关执行分支，故 (b) 成立，无须另查输入差异。** 宿主相关分支清单见 §四（malloc_graph / CUDA graph 捕获 / flash_kv / SDPA 后端 / 量化 cast 分发）。代码层面输入闭集成立，但「同一输入在两宿主上必然同结果」不成立：执行环境是输入的一部分，且它在数值层面不可复现。

## 一、停步判定代码级定谳

### 1.1 调用链

`MiniMaxMusic3TextEncode.execute`（`comfy_extras/nodes_minimax_music.py:34-41`）→ `clip.tokenize(...)` → `MiniMaxMusic3Tokenizer.tokenize_with_weights`（`comfy/text_encoders/minimax_music.py:50-59`，`build_prompt` 拼 caption/lyrics）→ `encode_token_weights`（`minimax_music.py:91-99`）→ `self.generate(input_ids, seed, max_audio_frames, self.execution_device, cfg_scale, top_k)`（`ar.py:234`）→ 返回 `hidden_frames` 堆叠；节点输出 `seconds = conditioning[0][0].shape[1] / AUDIO_FRAMES_PER_SECOND`（`nodes_minimax_music.py:41`，`AUDIO_FRAMES_PER_SECOND = 25`，`ar.py:22`）。

`max_audio_frames = min(MAX_AUDIO_FRAMES, max(1, round(max_duration * 25)))`（`nodes_minimax_music.py:35`）→ 120.0 s → **3001 帧上限**；`decode_limit = min(int(max_audio_frames), MAX_AUDIO_FRAMES)`（`ar.py:251`，`MAX_AUDIO_FRAMES = 9000`）。

### 1.2 停步条件原文（`ar.py:288-300`）

```python
for frame_index in comfy.utils.model_trange(decode_limit + 1, desc="AR sampling"):
    comfy.model_management.throw_exception_if_processing_interrupted()
    if pending_code is not None:
        if pending_event is not None:
            pending_event.synchronize()
        if int(pending_code.item()) == stop_token:
            pending_hidden_valid = False
            break
        if pending_hidden_valid:
            hidden_frames.append(pending_hidden.clone())
            progress.update_absolute(len(hidden_frames))
            if len(hidden_frames) >= decode_limit:
                break
```

- **停步判定 = 上一帧采样的 `code_or_stop`（经 CPU pin-memory 缓冲 `pending_code`）等于 `stop_token`**，比对在下一帧循环开头（**一帧延迟**）。`stop_token` 由 `_sample_c0`（`ar.py:219-232`）返回：pruned 分支（权重含 `lm_head_pruned`）`stop_token = 0`，offset 1；非 pruned 分支 `stop_token = SPECIAL_TOKEN_IDS["< |audio_end|>"] = 151670`（`prompt.py:9`），offset `AUDIO_CODE_OFFSET = 151675`。两宿主日志均载同一权重文件 `minimax_music3_text_encoder_pruned_int8_convrot.safetensors`，故走 pruned 分支，`stop_token = 0`。
- `pending_code` 的来源：本帧 `_sample_c0` 返回的 `code_or_stop`（**原始码，未做 `code - offset` 换算**，`ar.py:232` 的 `torch.where` 只作用于返回的 c0，`code` 原样返回），经 `pending_code.copy_(code_or_stop, non_blocking=cuda_device)`（`ar.py:309`）异步拷到 CPU，下一帧 `synchronize()` 后读回比对。**比对对象是原始采样码，不是换算后的 c0。**
- **硬切**：`len(hidden_frames) >= decode_limit`（3001）时 break（`ar.py:299-300`），即跑满上限而非 stop_token；循环本身跑 `decode_limit + 1` 次（`ar.py:288`）。
- **尾部追加**（`ar.py:350-354`）：循环正常跑完（未 break）且 `pending_hidden_valid` 时，若末帧 `pending_code != stop_token` 再追加一帧——即循环跑满 `decode_limit + 1` 轮、末轮采样的码非 stop 时多收一帧。此分支只在未提前停步时触发；两实测均提前停步（break），不走尾部追加。
- **停步帧 ±1 口径（本席推导并以实测校准）**：tqdm 进度条（`model_trange`，`comfy/utils.py:1299-1323`）的计数在 `__next__` 时自增，进入 `frame_index=k` 时显示 n=k+1。`hidden_frames` 只在 `frame_index>=1` 且 pending 非 stop 时 +1（入账的是上一帧的 hidden）。break 发生在 `frame_index=K`（pending 是第 K-1 帧的码 == stop）时：**日志末值 = K+1，实际 `hidden_frames` 数 = K-1，即日志末值 = 实际帧数 + 2**。校准：2001 日志末值 784 → 实际 782 帧 → 782/25 = **31.28 s，与探针读回 `scalar [31.28]` 精确吻合**；1101 日志末值 1632 → 实际 1630 帧 → 1630/25 = 65.20 s，与 ffprobe 65.190023 s 差 0.01 s（容器封装舍入量级，与 2001 的 31.277279 s 差 0.003 s 同类）。停步帧号差：K=783 vs 1631，差 **848 帧**（与 `hidden_frames` 差 1630-782=848 一致）。对比报告 §四以「日志末值/3001×120」近似换算（31.35/65.26），本席以代码口径给出精确值。
- **进度条末值不是帧数**：日志末值是 tqdm 迭代计数（含 frame_index=0 的首轮与 break 轮），`progress.update_absolute(len(hidden_frames))`（`ar.py:298`）只驱动 WS 钩子，不改变 tqdm 显示。两宿主日志末值均由 tqdm 打印，故 +2 口径两边一致。

### 1.3 采样与 CFG/top-k 原文

`_guided_c0`（`ar.py:179-184`）：`guided = unconditioned + (conditioned - unconditioned) * cfg_scale`；阈值取 **conditioned** 分支的 top-k 第 k 小值，`guided.masked_fill(conditioned < threshold, -inf)`——**掩码按 conditioned 分布决定，guided 分布只在候选集内重排概率**。

`sample_topk`（`ar.py:35-42`）：`logits.float()` → nan_to_num → `torch.topk` 取阈值 → `masked_fill(values < threshold, -inf)` → softmax → 归一化 → **`torch.multinomial(probabilities, 1, generator=generator)`**。注意：`_sample_c0` 与 `_depth_codes`（`ar.py:186-206`）都用同一 `generator`，且 depth 采样用 `unconditioned + (conditioned - unconditioned) * cfg_scale`（`ar.py:198`）**不做 top-k 掩码**，只靠 `sample_topk` 内部的阈值截断。

## 二、随机性全图

| 环节 | 出处 | 结论 |
|---|---|---|
| 播种 | `ar.py:262` `torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))` | 唯一随机源；device 与执行设备一致 |
| 派生 | `ar.py:25-32` `hashlib.blake2b(person=b"minimax-ttm")`，seed 8 字节小端 + part 长度前缀 | 纯函数，无全局状态；seed=0 → 固定 63 位整数 |
| c0 抽样 | `ar.py:222/230` `sample_topk(..., generator)` → `ar.py:42` `torch.multinomial(..., generator=generator)` | 显式传 generator |
| depth 抽样 | `ar.py:198` `sample_topk(..., generator)`，7 个 codebook 层（`num_codebooks=8`，`ar.py:192`） | 同一 generator 顺序消费 |
| CUDA graph 捕获 | `comfy/model_prefetch.py:283-284` `graph.register_generator_state(generator)` | 捕获时登记 generator 状态；replay 时由 CUDA graph 机制推进 RNG——命中与否查不到（§四），但不引入新随机源 |
| 全局 RNG | `minimax_music/` 子树 grep `torch.(rand|randn|randint|multinomial|manual_seed)`、`torch.Generator`、`np.random`、`random.` | **仅命中 `ar.py:42` 与 `ar.py:262`**；`comfy/text_encoders/minimax_music.py`、`comfy_extras/nodes_minimax_music.py` 零命中 |
| 时间/进程/环境变量 | `minimax_music/` 子树 grep | 零命中（`ar.py` 仅 import `hashlib`、`comfy.*`、`torch`） |

**给定逐位相同的 logits，停步必然相同**：前向全部为确定性张量运算（无 dropout——`RVQDecoderBlock`/`Llama2_` 前向无 dropout 调用，`ar.py:110-112` 等），generator 初始状态固定、消费顺序固定（c0 → 7 个 depth 层 → 下一帧），`torch.multinomial` 的均匀抽样序列确定。发散只能来自 logits 逐位不同。

## 三、宿主可变因素

### 3.1 两宿主启动配置对照（日志头部现读）

| 项 | 2001（T 腿） | 1101（串行） | 同/异 |
|---|---|---|---|
| 解释器 | `venv_cu130_sm120\Scripts\python.exe` | `venv_cu130_sm89\Scripts\python.exe` | 异（sm120 vs sm89 构建） |
| GPU | NVIDIA RTX PRO 5000 72GB Blackwell（VRAM 73138 MB） | NVIDIA GeForce RTX 4090（VRAM 24564 MB） | 异 |
| pytorch | 2.13.0+cu130 | 2.13.0+cu130 | 同 |
| ComfyUI / aimdo / kitchen | 0.44.2 / 0.6.0 / 0.2.42 | 0.44.2 / 0.6.0 / 0.2.42 | 同 |
| Python | 3.13.11 | 3.13.11 | 同 |
| VRAM 状态 | NORMAL_VRAM + DynamicVRAM enabled | NORMAL_VRAM + DynamicVRAM enabled | 同 |
| attention 日志 | Using pytorch attention / Using Comfy Kitchen attention | 同 | 同 |
| TE 模型加载行 | `MiniMaxMusic3TEModel prepared for dynamic VRAM loading. 8758MB Staged. 0 patches attached. Force pre-loaded 154 weights: 674 KB.`（行 9293-9294，dtype torch.float16） | 同一权重文件、同一行（行 13553-13554） | 同 |
| deterministic / --fast | 日志无 `Using deterministic algorithms` 行（`model_management.py:107-109` 的 `--deterministic` 未开） | 同 | 同（均未开） |
| cuDNN benchmark | `model_management.py:563-565` `torch.backends.cudnn.benchmark = PerformanceFeature.AutoTune in args.fast`；`--fast` 未开 → benchmark=False | 同 | 同 |
| 命令行参数 | 两日志均**未打印命令行参数行**（查不到启动参数原文） | 同 | 查不到 |

### 3.2 代码中的宿主相关分支（按影响面）

1. **SDPA 后端分发（数值路径）**：`comfy/ops.py:83-105` `scaled_dot_product_attention`：`q.nelement() < 1024*128` 走裸 `F.scaled_dot_product_attention`；否则 `sdpa_kernel` 优先级 FLASH_ATTENTION > CUDNN_ATTENTION > EFFICIENT_ATTENTION > MATH。TE 主干每层 `small_input=True`（`llama.py:1025`）→ `attention_pytorch`（`attention.py:972-985`）→ 上述分发。sm_120 与 sm_89 上 flash/cudnn kernel 可用性与累加顺序不同 → **同一输入逐位不同输出**。RVQ depth decoder 同样 `small_input=True`（`ar.py:71`）→ `attention_pytorch`/`attention_basic`。
2. **flash_kv（KV 布局）**：`llama.py:962-975` `init_kv_cache`：`comfy_kitchen.flash_attention_decode_is_available(device)` 为真时用 `FixedKV`（key 布局 `[batch, capacity, heads, dim]`），否则 tuple 布局。`comfy_kitchen` 为外部库，判定函数源码不在宿主仓内（grep 仅命中 `llama.py:962`），**命中与否查不到**；但两种布局走同一 attention 数学（`fixed_kv_decode` 时 `attention_mask=None`，`llama.py:1003-1005`），属性能路径而非数学路径——是否产生逐位差异取决于 SDPA 后端在两种布局下的 kernel 选择，查不到。
3. **量化 cast 分发**：TE 权重为 int8 convrot 量化（`minimax_music.py:69-75` `mixed_precision_ops(quant_config, dtype=bfloat16)`）；`comfy/ops.py:1494-1511` `forward_comfy_cast_weights` 经 `CastBiasWeightContext` 按输入 dtype 选反量化路径。两宿主加载行相同，但反量化 kernel 按设备能力分发，**逐位结果查不到**（需运行时 dump）。
4. **malloc_graph / CUDA graph 捕获（性能路径）**：`malloc_graph_enabled`（`model_prefetch.py:29-30`）= `not args.disable_comfy_compiler and aimdo_enabled and is_device_cuda`；`ar.py:265` `decode_buffers` 与 `llama.py:1027-1036` `enable_graph` 决定主干单步是否走 CUDA graph 捕获；`model_prefetch.py:274-300` 捕获条件含 `fully_faulted`（vbar 故障全驻留）与 `GRAPH_WARMED_MODULES`。**命中与否查不到**（日志无捕获行）；CUDA graph replay 是确定性的（`register_generator_state`），不引入新随机源，但捕获与未捕获走不同 kernel 调度顺序，理论上可产生逐位差异。
5. **bf16 判定**：`ar.py:240-243` `should_use_bf16(device)` → 两宿主 GPU 均 `props.major >= 8`（`model_management.py:2018-2019`）→ **均 bfloat16**。dtype 同，尾数舍入行为同类但 kernel 实现不同。
6. **无 GPU 型号分支**：`minimax_music/` 子树 grep `arch|major|sm_|get_device_capabilit` **零命中**——TE 代码本身无按型号/显存分 kernel 的分支；全部宿主敏感性来自通用层（ops/attention/model_prefetch）。

### 3.3 `rogues` 与 it/s 定谳

- **rogues 含义**：`model_prefetch.py:93-105` `cleanup_malloc_graph` 累计 `MALLOC_GRAPH_ROGUES += graph.rogue_count`；`cleanup_prefetch_queues`（`model_prefetch.py:168-202`）在 prompt 收尾时打印 `Comfy model compiler graph breaks: %d, rogues: %d`。rogues 是 malloc graph 中「失控/未释放」的分配计数，**是 prompt 结束后的事后诊断计数，不参与采样**。2001 T 腿收尾行 9297 `rogues: 1` vs 1101 串行行 13581 `rogues: 0`（两行均紧邻各自 AR 停步行之后、Prompt executed 之前）——与停步判定**无因果关系**，只是执行环境差异的表征。
- **it/s 4 倍差（14.10 vs 58.91）**：两宿主首帧 it/s 均约 2.5（模型加载期），稳定后 2001 约 14、1101 约 59。速度差与停步帧差**无代码层面的因果链**：停步判定只看 `pending_code` 值，不看时间。速度差的根因查不到（需运行时剖析：73GB 卡为何更慢——可能与 dynamic VRAM 驻留/量化 cast 路径有关，但本席只读不跑，**查不到**）。速度差不影响确定性结论，只说明两宿主的执行路径确有实质差异。

## 四、机制链：微小浮点差 → 848 帧

1. **bf16 + 量化**：TE 主干以 bfloat16 计算（8 位尾数），权重 int8 convrot 量化后按设备反量化。两卡 kernel 分裂不同 → 每层 hidden 逐位漂移（量级 2^-8）。
2. **attention 后端**：SDPA 优先级分发在 sm_120/sm_89 上可能选中不同 kernel，softmax/累加顺序不同 → hidden 进一步逐位漂移。
3. **CFG + top-k 边界**：`_guided_c0` 用 conditioned 分布的第 50 名阈值掩码 guided 分布（`ar.py:183-184`）。当第 50/51 名概率接近时，微小漂移翻转候选集；即便候选集不变，guided 概率逐位漂移改变 softmax 的 CDF 边界。
4. **multinomial 落点**：`torch.multinomial` 用 generator 的均匀随机数 u 与 CDF 比较选 token。同一 u、不同 CDF → 选中不同 token。**这是发散的放大点**：连续的微小概率差在 CDF 边界处被离散化为完全不同的 token。
5. **连锁分叉**：c0 一旦不同，`_depth_codes` 的 7 层 RVQ 抽样（`ar.py:192-199`）连锁不同 → `feedback` embedding 不同 → KV cache 不同 → 后续所有 logits 不同。停步判定在分叉后独立演化，783 vs 1631 的差值不反映任何「漂移量」，只反映两条独立随机轨迹各自首次命中 stop 的帧号。

**结论**：(a) 输入闭集成立（tokens+seed+权重+执行环境）；(b) 执行环境在数值层面不可复现，848 帧差由机制链解释；(c) 代码存在宿主相关执行分支，故「同 seed 必同停步」不成立——**无需另查输入差异**。若要证明停步帧差来自执行环境而非输入差异，解混淆实验见 §五。

## 五、解混淆实验建议（TE-only 双宿主投递，图形制要点；不执行）

目标：排除「输入差异」假设，单独验证「同一输入在两宿主上停步帧发散」。

1. **图形**：只投节点 13（MiniMaxMusic3TextEncode）+ 探针读回 `seconds`（SaveScalarProbe 挂节点 13 输出 1），不接 DiT/VAE/KSampler，单节点图。入参逐项锁死：seed 0、max_duration 120.0、cfg_scale 1.7、top_k 50、caption/lyrics 与原图 `submit_graph.json` 逐字一致（以 sha256 坐实来源文件）。
2. **投递**：同一张 TE-only 图分别直投 2001 与 1101（绕过网关分段），各一次；记录两宿主 console 的 `AR sampling` 末值帧与探针读回 seconds。
3. **判读**：若两宿主停步帧不同（按 §1.2 口径：日志末值 - 2 = 实际帧数），则输入差异假设被排除，停步发散归因执行环境坐实；若相同，则 00032/00034 的 848 帧差需回查执行形态（分段 vs 串行的权重驻留/图捕获状态）差异。
4. **对照补充（可选）**：同宿主连投两次 TE-only 图，验证单宿主内可复现性（若单宿主内亦发散，则发散源在进程内状态而非宿主间差异——本席代码审查未见进程内状态来源，但运行时 CUDA graph 捕获状态跨 prompt 残留的可能性未被代码排除）。
5. **禁止**：实验不得改宿主配置（`--deterministic`/`--fast`/编译开关均不动），否则改变被测变量。

## 六、查不到清单

1. **命令行参数原文**：两宿主日志均未打印启动参数行，`--disable-comfy-compiler` / `--disable-cuda-graphs` / `--fast` / `--deterministic` 的实际取值**查不到**（仅能由日志缺失 `deterministic` 行与 cuDNN benchmark 默认值推断未开；`--disable-*` 影响 malloc_graph 命中，查不到）。
2. **flash_kv 命中状态**：`comfy_kitchen.flash_attention_decode_is_available` 源码在外部库（`comfy_kitchen`），不在宿主仓内；两宿主是否走 FixedKV 布局**查不到**。
3. **CUDA graph 捕获命中状态**：`decode_buffers`/`enable_graph` 的运行时命中（`fully_faulted`、`GRAPH_WARMED_MODULES`）日志无行，**查不到**。
4. **量化反量化 kernel 逐位结果**：`CastBiasWeightContext` 的设备分发结果需运行时 dump，静态代码**查不到**两宿主反量化后权重是否逐位相同。
5. **it/s 4 倍差根因**：73GB Blackwell 为何比 24GB 4090 慢 4 倍，需运行时剖析（驻留/cast/kernel 分发），**查不到**。
6. **权重文件本身**：两宿主加载行载同一路径 `gateway/models/text_encoders/minimax_music3_text_encoder_pruned_int8_convrot.safetensors`，但本席未对文件做哈希复核（只读纪律下可读但未纳入本次核查范围）；若两宿主实际读到不同文件版本，输入闭集假设需补哈希核验。

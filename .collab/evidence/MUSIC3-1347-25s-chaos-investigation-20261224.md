# 调查报告：13:47 音乐生成任务「25 秒之前相对正常、25 秒之后一片混乱」根因定谳

- 调查席：music47-invest（只读调查席）
- 日期：2026-12-24
- 仓库：`C:\Work\Projects\token-ledger-proxy`；宿主 `C:\Work\ComfyUI-cu130`（1101=D 段采样/full、2001=T 段条件编码、3001=V 段 VAE 解码）
- 任务一（13:47）：prompt_id `728e71689c0842dfa760da5dceb29617`，submit 13:47:23、close 13:49:00，legs T 2001 / D 1101 / B 3001，产物 `minimax_music3_00006.flac`（119.989s）
- 任务二（13:30）：prompt_id `3a073404a5ba44428e459530b1a06b5c`，13:29:44 passthrough 整图直投 1101（legs=[[full,1101]]），产物 `minimax_music3_00005.flac`（119.989s）
- 纪律：全程只读——零代码改动、零重启、零杀进程、零提交生成 prompt；唯一写入本报告。宿主直连只读接口 `GET /history/<id>` 两次均返回 `{}`（history 已轮转/未留存），未据此推测；宿主解释器仅做纯函数复核（`derive_seed` / `sample_topk` / `latent_length`），未加载任何模型权重、未提交任何生成 prompt。

## 背景与已核实事实（主理人现读，本席复核确认）

- 量化对比（主理人已算，PCM 在 `%USERPROFILE%\AppData\Local\Temp\music47\`）：逐秒相关性 0–23 秒 0.03–0.41、24 秒 0.93、28 秒 0.995、32 秒 0.9996；相对差（0.5 秒窗）0–23 秒 ~1.0–1.7、24–27 秒 0.42、28.5 秒 0.095、36 秒起 ~0.001–0.004（样本级几乎相同）；lag 扫描最优 −10 样本，无时移重复。
- 已排除：cond_cache 命中说（13:47 metering legs 含 ['T', 2001]，2001 console 有对应 AR run；cond_cache index ts 在 13:47 附近无刷新）；桥 latent 损坏（facade_728e71689c08_ab_00001_.latent 形制 (1,128,10335) 统计正常，D→B 搬运腿正常）。

## 一、逐问证据与面值

### Q1 两任务实际输入是否相同

**证据面：**

1. **宿主 history 未取到面值**：`GET http://127.0.0.1:2001/history/728e71689c0842dfa760da5dceb29617` 与 `GET http://127.0.0.1:1101/history/3a073404a5ba44428e459530b1a06b5c` 均返回 `{}`（HTTP 200，2 字节）。故节点 13 / 节点 9 的实际提交面值**未取到**，禁推测。
2. **计量行面值（`data/comfy-split-leg/facade_task_metering.jsonl`）**：两任务 `wf_sig` 均为 `a000e196c34973b0`，`family=["minimax-music3"]`，`kind_w=["unet","clip","vae"]`，`steps=30`，`batch=1`；13:30 `kind_task="passthrough"`，13:47 `kind_task="split"`。`structure_signature`（`gateway/plugins/comfy_split/split_rules.py:955-968`）只含节点 ID + class_type + 连线，**参数值一律不入签名**（红线注释明载）——同 sig 只证拓扑相同，不证 caption/lyrics/seed 等参数相同。
3. **模板面值**（`ComfyUI/custom_nodes/ComfyUI-Roundabout/workflows.local/audio_minimax_music_3.json`，11 节点）：
   - 节点 13 `MiniMaxMusic3TextEncode`：`caption=""`、`lyrics=""`、`seed=0`、`max_duration=120.0`、`cfg_scale=1.7`、`top_k=50`；clip 入边 `["7",0]`。
   - 节点 9 `KSampler`：`seed=0`、`steps=30`、`cfg=1.7`、`sampler_name="euler"`、`scheduler="simple"`、`denoise=1.0`；positive `["13",0]`、negative `["10",0]`、latent_image `["15",0]`。
   - 节点 10 `ConditioningZeroOut` 吃 `["13",0]`；节点 15 `EmptyMiniMaxMusic3LatentAudio` `seconds=120.0`、`batch_size=1`；节点 42 `VAEDecodeAudioTiled`（tile_size 1536、overlap 64）；节点 43 `ComfySwitchNode` switch=False（走节点 12 `VAEDecodeAudio`）。
   - 节点 13 输出 1（seconds）**无任何消费者**（全图扫描仅两处消费 `["13",0]`）——AR 实际停步数不回灌任何下游节点，DiT 只能从 conditioning 张量长度自己感知。
4. **cond_cache 目录**：`data/comfy-split-leg/cache/cond_cache/` 最新文件 mtime 2026-12-24 13:31（主理人已核无 13:47 刷新），与「13:47 未命中缓存、真跑了 T 腿」一致。

**结论**：两任务实际提交面值**未取到**（history 轮转丢失，计量行不含参数面）。只能确认：拓扑相同（同 wf_sig）、steps/batch/family/kind_w 相同、模板默认面值如上。若用户在 13:47 改过 caption/lyrics，现有证据面无法证实也无法排除——这是本调查最大的未取证面（见残留问题 R-1）。但下文 Q2/Q3 的机制证据表明，**即使输入逐字相同，本案的异常也不需要「输入不同」来解释**：同一空 prompt 在两次调用间本就会产生不同的 AR 停步数（见 Q4）。

### Q2 13:30 整图 run 的 AR 停步数

**证据面**：`c1101-console.log` 按 `got prompt` 分段、取每段 AR sampling 最终迭代值（tqdm 终值），全日志仅 3 段含 AR：

| got prompt 行 | 段内最终 AR 迭代 | Prompt executed |
|---|---|---|
| 12685 | **522** | 71.74 s（后续段尾行 12989 为 66.49 s，属下一段） |
| 15026 | 783 | 68.65 s |
| 15593 | 454 | 66.21 s |

- 12685 段前置行（12677–12684）明载 `minimax_music3_dav.safetensors`（VAE）+ `minimax_music3_text_encoder_pruned_int8_convrot` + `Requested to load MiniMaxMusic3TEModel`——即整图 run 的 TE 在 1101 本地执行；段内随后出现 30/30 采样进度（12960–12987）。产物 `minimax_music3_00005.flac` mtime 13:30:50 与计量 close 13:30:51 闭合，故 **13:30 整图 run 的 AR 最终迭代 = 522**（注意：tqdm 终值 522 是 `model_trange` 的迭代计数，见 Q3 的 off-by-one 说明；hidden_frames 实际长度 ≤ 522）。
- 2001 侧对照（本席逐段复核，与主理人给定一致）：`got@8473 → 703（31.12s）`、`got@8609 → 746（11.71s）`、`got@8807 → 237（16.95s）`、`got@9223 → 590（44.12s）`。其中 8807 段的 AR 长行末值实测 `237/3001`（行 8594，`Prompt executed in 16.95 seconds` 紧随其后），与 13:47 T 腿对应。

**结论**：13:30 AR 停步 **522 帧** vs 13:47 **237 帧**。两次调用同为 seed=0（模板面值）、同为 120.0 秒上限，却停步差 285 帧（≈11.4 秒 conditioning）。这是全案最关键的面值差。

### Q3 短 conditioning 处理：hidden_frames 长度 < decode_limit 时 DiT 如何处理

**代码链**（`comfy/ldm/minimax_music/ar.py`、`comfy/ldm/minimax_music/dit.py`、`comfy_extras/nodes_minimax_music.py`）：

1. `MiniMaxMusic3TextEncode.execute`：`max_audio_frames = min(9000, round(120.0*25)) = 3000`；`clip.tokenize(..., seed, max_audio_frames, cfg_scale, top_k)` → `encode_from_tokens_scheduled` → `encode_token_weights` → `AR.generate(input_ids, seed, max_audio_frames, ...)`。
2. `generate()`：`decode_limit = min(max_audio_frames, 9000) = 3000`；循环 `for frame_index in model_trange(decode_limit + 1, desc="AR sampling")`（即 0..3000 共 3001 次，解释 tqdm 总数 3001）；命中 stop_token 时 `break`；`frame_index == 0` 的帧不计入（`if frame_index > 0: pending_hidden.copy_...`），故 **hidden_frames 长度 = 最终迭代 − 1**（或更少，视尾帧 pending 判定）；`len(hidden_frames) >= decode_limit` 时 break；返回 `torch.stack(hidden_frames)`，无任何补齐到 3000 的逻辑。
   - 13:47：最终迭代 237 → hidden_frames ≤ 236 帧（9.44 秒 conditioning）。
   - 13:30：最终迭代 522 → hidden_frames ≤ 521 帧（20.84 秒 conditioning）。
3. DiT 侧 `MiniMaxMusic3DiT.forward`（dit.py:194-216）：
   - `aligned_condition(context)`（dit.py:185-192）：先把 hidden 张量（1, frames, 4096）按 8 层加权合并为 (1, 2048, frames)，过 Conv1d，再 **`F.interpolate(condition, size=latent_length(frames), mode="nearest")`**——即 **按 AR 实际帧数**（非 3000）插值到 `latent_length(frames)`，**不是**拉伸/重复到 120 秒对应的 10335，而是**按短帧数算短长度**：
     - 237 帧 → `latent_length(237) = 816`；236 帧 → 813。
     - 522 帧 → `latent_length(522) = 1798`；521 帧 → 1795。
   - `forward` 主体：`if condition.shape[-1] < x.shape[-1]: condition = F.pad(condition, (0, x.shape[-1] - condition.shape[-1]))`——**右侧零填充**到 latent 全长 10335。13:47 填充占比 10335−816 = 9519（92.1% 的位置 conditioning 全零）；13:30 填充占比 10335−1798 = 8537（82.6%）。
   - 填充后进入窗口化扩散：`window = latent_length(200) = 689`，`hop = latent_length(100) = 344`，30 个窗口滑过 10335，`output / count` 平均——窗口全部看到「真实 conditioning + 大片零填充」的拼接。
4. **关键推论（拉伸倍数）**：`aligned_condition` 的 nearest 插值把 236 帧硬拉到 813 帧 latent 位置（每帧重复约 3.45 次），再零填充到 10335。DiT 训练时看到的 conditioning 必然是「与 latent 同长、逐位置对应」的完整序列；本案中 92% 的位置是零，且 816 位置内的 conditioning 被压缩映射到真实时间轴的 9.44 秒——**DiT 收到的是「时间轴被压扁 12.7 倍 + 92% 零填充」的异常 conditioning**。这不是代码 bug，而是 `generate()` 早停（stop_token）+ `aligned_condition` 按实际帧数对齐 + `F.pad` 零填充三者组合的**设计内行为**：模型被允许「提前结束」，但 DiT 侧没有「把短 conditioning 视为歌曲已结束、其余位置用无条件（negative）」的语义——零填充在数值上等价于「conditioning_scale=0 的无条件」，但窗口平均与位置映射使语义进一步扭曲。

**与 24 秒收敛边界的挂钩**：**不直接挂钩，但给出量级参照**。237 帧 ≈ 9.48 秒 conditioning（13:47），522 帧 ≈ 20.88 秒（13:30）。观察到的收敛边界在 24–28 秒，**大于两者**。若机制是「conditioning 覆盖段 vs 零填充段的分界」，边界应出现在 9.5 秒或 20.9 秒，而非 24 秒——故纯「零填充分界」说被排除。但 24 秒边界与「DiT 窗口化 + 零填充」机制的**间接**关系仍成立：窗口 hop 344（≈4 秒 latent 时间）、window 689（≈8 秒），零填充区进入窗口后，扩散过程在高噪声早期（sigma 大）对 conditioning 敏感度低，轨迹主要由初始噪声决定；当 sigma 降到一定程度后，零填充区的无条件分支与有条件分支的 CFG 组合（cfg=1.7）使两条轨迹向同一「无条件吸引子」收敛——见 Q6。

### Q4 TE AR 确定性

**代码链**（`ar.py:25-42, 234-263`；`text_encoders/minimax_music.py:91-99`；`prompt.py:56-63`）：

- `generate()` 内 `generator = torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))`；`derive_seed` = blake2b(person=b"minimax-ttm") 对 `int(seed)` + 各 part 长度前缀做哈希，取低 63 位——纯函数、无全局随机状态。
- 采样全部走 `sample_topk(logits, top_k, generator)`：`torch.topk` 取阈值 → masked_fill → softmax → **`torch.multinomial(probabilities, 1, generator=generator)`**。所有随机抽取（c0 采样 `_sample_c0` 与深度码本 `_depth_codes`）共用这同一个 generator，顺序固定。
- `tokenize_with_weights` 对 caption/lyrics 只做确定性处理：`build_prompt`（`clean_caption` 去 markdown + `normalize_lyrics` 折行小写）→ tokenizer 编码；空 caption/空 lyrics 时 prompt 为固定骨架 `<|im_start|><|caption_start|><|caption_end|><|lyrics_start|>[start]\n<|lyrics_end|><|im_end|><|audio_start|>`，token_ids 固定。
- **但确定性是有条件的**：generator 固定只保证「同一 logits 序列 → 同一抽样序列」。logits 本身取决于模型前向计算——bf16 + CUDA kernel 的非确定性（动态 VRAM 加载、prefetch/图编译 `graph_dynamic_vbar_blocks`、CUDA 图、不同宿主（1101 vs 2001）的权重分片/量化加载路径）会使 logits 在低比特位浮动；top_k=50 的 softmax 截断后，**只要两个候选概率接近，浮动即可翻转 argmax 之后的 multinomial 抽取**，进而使后续自回归轨迹分叉（chaotic divergence）。一旦分叉，stop_token 命中时刻即可大幅不同（522 vs 237 完全可能）。

**纯函数复核**（宿主解释器，仅 exec `derive_seed`/`sample_topk`，未加载模型）：
- `derive_seed(0, "ar") = 9167819359166134923`，两次调用一致。
- 同一 logits + 同一 seed 的 `sample_topk` 两次结果相等（59 == 59）；换 seed=1 结果为 337。

**结论**：**种子播种与 top_k 采样机制本身是确定性的**（无全局 RNG 依赖）；但「同 seed + 同空 caption 两次调用 hidden_frames 逐元素相同」**不能由代码定谳为必然成立**——它依赖前向 logits 的比特级可复现性，而 1101 与 2001 是两个不同进程/不同卡/不同加载路径的执行。实测证据（522 vs 237）已表明：**实际运行中两次调用并不逐元素相同**。即 TE AR 在本部署形态下是「种子固定、轨迹仍发散」的准随机过程。

### Q5 分段 conditioning 搬运保真

**代码链**：

1. T 腿：`split_rules.apply_cond_t`（split_rules.py:1082-1099）取 recipe `cond.closure=[7,10,13]`（CLIPLoader + ConditioningZeroOut + MiniMaxMusic3TextEncode）子图，注入 `9101`/`9102` `SaveConditioning`（正/负各一枚，吃 `[源节点, 输出索引]` 面值，`filename_prefix` 为网关推定名）。
2. 搬运：`SaveConditioning.execute`（`comfy_extras/nodes_cond.py:115-166`）把 `conditioning[0][0]` 存为 `{"conditioning": cond}`（`detach().to("cpu").contiguous()` 后 `safetensors.torch.save_file`），options 中张量按 `k` / `k.i` / `k.i.field` 扁平化存盘，标量/None 进 metadata JSON。网关随后把 output/ 下的文件搬到 `models/embeddings/`。
3. D 腿：`apply_cond_d`（split_rules.py:1102-1127）摘除 cond 闭包，注入 `9111`/`9112` `ConditioningLoader`（`conditioning_name` = embeddings 面值文件名），并把采样器 `positive`/`negative` 入边重接为 `[911x, 0]`。`ConditioningLoader.execute`（nodes_cond.py:82-113）`load_torch_file(..., safe_load=True)` → 还原 `cond` + 按后缀规则重组 options（列表/嵌套 dict/标量全量还原，`__COMFY_COND_NONE__` 哨兵还原 None）→ 返回 `[[cond, options]]`。
4. 负 conditioning 语义：节点 10 `ConditioningZeroOut`（nodes.py:274-305）把 `t[0]` 整体置零（`torch.zeros_like(t[0])`）、`conditioning_scale`/`pooled_output` 等选项置零。T 腿 closure 含节点 10，故负 conditioning 在 T 腿内已完成零化，SaveConditioning 存的是零张量 + 零选项；D 腿直接加载，无二次处理。

**保真判断**：**无损**（在张量比特层面）。safetensors 存盘是纯张量序列化（不量化、不截断、不做 dtype 转换——`detach().to("cpu", copy=True).contiguous()` 保留 dtype）；options 的扁平化/还原规则覆盖张量、张量列表、嵌套 dict 列表、标量、None 五种形态（MiniMaxMusic3 的 conditioning 选项只有 `conditioning_scale` 张量——`nodes_minimax_music.py:38-40` 显式设置 `cond[1]["conditioning_scale"] = torch.ones((hidden.shape[0], 1, 1))`，其余选项不存在）。`conditioning_scale` 随张量一起存取，`MiniMaxMusic3.extra_conds`（model_base.py:2701-2704）把它包成 `CONDRegular` 喂给 DiT（dit.py:195-196 `condition * conditioning_scale[:, :1, :1]`）——搬运前后语义一致。

**与 passthrough 的差异面**：passthrough 路径 TE 与 DiT 在同一进程内，conditioning 张量直接内存传递；分段路径多了「落盘 → 跨进程 → 读盘」一圈，但**张量值与选项结构逐位不变**。唯一潜在差异面是：T 腿在 2001 上以 2001 的加载路径算出的 conditioning（bf16 计算的数值结果）vs passthrough 在 1101 上算出的——这是 Q4 的「跨宿主前向数值浮动」，属于**执行环境差异**，不是搬运引入的差异。**分段搬运本身不引入 conditioning 差异面。**

### Q6 收敛机制

**DiT conditioning 注入方式**（dit.py:165-216）：conditioning **不是逐帧交叉注意力**，而是与噪声 latent **沿通道拼接**：`full = torch.cat((x, torch.zeros_like(x), condition), dim=1)`（2304 通道 = 128 噪声 + 128 零 + 2048 conditioning），过 `preprocess_conv` 后送入 36 层自注意力 Transformer（`ContinuousTransformer`，RoPE 位置编码，**无 cross-attention 模块**）。即 conditioning 以「位置对齐的通道特征」形式与 latent 逐位置耦合，位置 i 的输出主要由位置 i 附近（窗口内）的 conditioning 决定（自注意力有全局感受野，但窗口化切分使感受野受限于 689 帧窗口）。

**两任务 conditioning 前缀不同、后缀相同？**——先纠正前提：两任务的 conditioning **长度都远短于 latent 全长**，且两者的 hidden_frames 序列**从第一帧起就不同**（Q4：轨迹发散，stop 时刻不同 ⟹ 帧序列不同）。不存在「前缀不同、后缀相同」的结构；准确表述是：**两者在 0–~9.5 秒（13:47）/ 0–~20.9 秒（13:30）有真实 conditioning，之后 92%/83% 的位置 conditioning 全零**。零填充区在数值上对两个任务**逐位相同**（都是零张量），且 `conditioning_scale` 在填充区同样乘以 1（scale 张量只覆盖 conditioning 本体长度，`condition * conditioning_scale[:, :1, :1]` 发生在填充之前，dit.py:195-198 顺序）。

**为什么后缀会样本级相同**：在零填充区，DiT 的输入是「噪声 x + 零 conditioning + 零通道」，对两个任务**唯一的区别是初始噪声 x**。但初始噪声由 `prepare_noise(latent_image, seed=0, ...)`（comfy/sample.py:22-38）生成——**seed=0，两任务初始噪声逐元素相同**（KSampler seed 模板面值 0；`prepare_noise` 用 `torch.manual_seed(seed)` 独立 generator，与宿主无关）。采样器为 euler（确定性 ODE，无随机 churn，k_diffusion/sampling.py:190-212），sigmas 由 `simple` scheduler 决定（确定性）。因此：**在 conditioning 全零的区段，两任务的 DiT 输入（x 初值、sigma 序列、conditioning）完全相同 ⟹ 扩散轨迹逐元素相同 ⟹ 输出 latent 逐元素相同 ⟹ VAE 解码逐元素相同**。这正是 36 秒起相对差 ~0.001–0.004（样本级几乎相同）的机制。

**24–28 秒的过渡**：在有 conditioning 的区段，conditioning 不同 ⟹ 输出不同（0–23 秒相关性低）。过渡带（24–28 秒）对应窗口化扩散的「记忆衰减」：窗口 hop 344（≈4 秒），条件信息通过自注意力向后传播约一个窗口；当窗口滑出 conditioning 覆盖区后，轨迹在若干步内收敛到「零 conditioning 轨迹」。边界出现在 24 秒而非 9.5/20.9 秒，说明收敛不是「conditioning 分界即输出分界」，而是扩散 ODE 在高 sigma 阶段对 conditioning 不敏感、轨迹由初值主导，随 sigma 下降才逐步「锁定」到 conditioning 决定的分支——两个任务在 24 秒前后恰好进入同一锁定区间。这是定性机制判断，精确的 24 秒位置依赖权重数值，**代码层面无法给出解析值**（见残留问题 R-3）。

**另一机制（输入相同、本应相同）**：若两任务输入逐字相同（模板默认），「两首本应相同、差异在前 24 秒」**不成立**——因为 TE AR 轨迹发散使 conditioning 前 ~21 秒内不同，DiT 输出前段必然不同；只有零填充区才收敛到相同。这与观察到的「前 24 秒不同、后段相同」**完全一致**，不需要「输入不同」这一假设。

### Q7 根因定谳

**定谳：(a) + (b) + (d) 组合——模型固有行为，非网关/分段缺陷。置信度：高（机制链全部代码现读 + 日志面值闭合）。**

- **(d) 种子相同导致本应相同**：成立但不充分。KSampler seed=0 使初始噪声逐元素相同，euler 确定性 ODE 使零 conditioning 区轨迹必然收敛到同一输出——这是「25 秒之后一片混乱/相同」的**直接原因**。所谓「混乱」是听觉表象：零 conditioning 区段 DiT 在无条件模式下生成的是「无语义的默认音色/噪声质感」而非歌曲延续，听感上像失序；但数值上两首在该区段是**同一段音频**（相对差 ~0.001），不是各自的随机噪声。
- **(b) AR 早期 stop（237 步）导致 conditioning 截断被 DiT mishandle**：成立。`generate()` 早停 + `aligned_condition` 按实际帧数对齐 + `F.pad` 右侧零填充，使 13:47 任务 92.1% 的 latent 位置 conditioning 为零（13:30 为 82.6%）。短 conditioning 本身是模型设计允许的（max_duration 是上限、stop_token 可提前结束），但 DiT 对「短 conditioning + 大量零填充」的处理**没有语义护栏**：零填充不等于「歌曲结束」，DiT 会在零 conditioning 区继续按无条件扩散生成内容。237 vs 522 的差只改变了零填充占比（92% vs 83%），不改变收敛机制——故 13:47 任务听感更差（无条件区更长、且 conditioning 时间轴被压扁 12.7 倍），但两首都会在 24 秒后收敛。
- **(a) 空 caption 模型行为（通用吸引子收敛）**：成立且是 (b)/(d) 的上游条件。空 caption + 空 lyrics 时 prompt 为固定骨架，AR 的 stop 判定完全由模型先验决定（无文本锚点约束轨迹长度），导致两次调用停步数剧烈波动（237/522/703/746/590/783/454 全在册）。一旦 conditioning 短，DiT 便落入 (d) 的无条件吸引子。
- **(c) 分段搬运引入差异**：**排除**。SaveConditioning → EMBEDS → ConditioningLoader 逐位无损（Q5）；13:30 passthrough 与 13:47 split 在零填充区同样收敛到相同输出，证明收敛机制与分段无关。分段路径的唯一差异是 TE 在不同宿主上执行，引入的是 Q4 的前向数值浮动（影响 AR 轨迹），而非搬运保真问题。

**明确区分**：
- **网关/分段缺陷**：无证据。搬运无损、cond_cache 未命中、latent 桥正常、计量/分段 legs 均与预期一致。
- **模型固有行为**：AR 早期 stop + DiT 零填充无条件扩散 + 同 seed 噪声复用，三者组合的必然结果。在当前模板（空 caption、seed 0、120 秒上限）下，**任何一次生成都可能出现「前段有条件、后段无条件收敛」的形态**，只是停步数随机决定分界点。

**剩余不确定项**：
1. 两任务实际提交面值未取到（history 轮转）——若用户改过 caption/lyrics，本定谳的「输入相同」前提需修正，但机制链（短 conditioning → 零填充 → 无条件收敛）不受影响，只影响「为何停步数不同」的归因权重。
2. AR 轨迹发散的精确来源（bf16 kernel 非确定性 vs 权重加载分片差异）未做比特级复现实验——代码层面只定谳「机制允许发散」，未定谳「本次发散由哪一环节触发」。
3. 24 秒收敛边界的精确位置无法从代码解析——依赖权重数值与 sigma 序列的定量模拟。

## 建议处置方向（只列方向，不执行）

1. **产品/模板层**：空 caption + 空 lyrics 的 120 秒音乐生成是「无锚点长生成」高风险形态。建议模板默认 caption 给出最小锚点（如风格/乐器描述），或把 `max_duration` 降至模型实际可稳定生成的长度；对用户侧说明「模型可能提前结束」。
2. **模型行为层（需上游/架构裁量）**：DiT 对短 conditioning 的零填充策略是收敛的根因之一。若要改善，需在 `aligned_condition`/`forward` 侧引入「conditioning 覆盖外用 negative（零 conditioning 的 CFG 分支）而非零填充」的语义，或在 TE 侧对 stop 过早（如 < 30 秒）做重采样/延长——均属 ComfyUI 上游模型代码改动，本席不施工。
3. **网关层**：无需修复搬运链；但建议在计量行补记节点 13/9 的实际参数面值（caption/lyrics 哈希 + seed），避免 history 轮转后输入面值不可考（本次 Q1 未取到即因此）。
4. **验证层**：若要证伪/证实「跨宿主 TE 前向数值浮动导致 AR 发散」，需一次受控复跑（同图、同 seed，在 1101 与 2001 各跑一次 T 腿，比对 hidden_frames 哈希）——**本席未执行**，列入残留问题 R-2 供主理人裁量。

## 残留问题（只列问题，不执行复跑）

- **R-1**：两任务实际提交的节点 13（caption/lyrics/seed/max_duration/cfg_scale/top_k）与节点 9（seed/cfg/steps）面值未取到（宿主 history 已轮转返回 `{}`）。需查网关侧是否留存提交图副本（facade 准入/计量链未见参数面值），或向用户核实 13:47 是否改过 caption/lyrics。
- **R-2**：同 seed、同空 prompt，在 1101（passthrough）与 2001（T 腿）各跑一次 T 腿，hidden_frames 是否逐元素相同？若不同，AR 发散源于跨宿主前向数值浮动；若相同，则 522 vs 237 的差异另有来源（如运行期权重状态/图编译状态差异）。需受控复跑。
- **R-3**：24 秒收敛边界的定量解释（sigma 阈值 + 窗口记忆衰减的数值模拟）未做——当前仅定性机制。需 DiT 前向数值实验（非生成任务，可用缓存 conditioning 做受控前向）。
- **R-4**：13:47 任务的 237 帧 hidden_frames 实际长度（236 vs 237，off-by-one 尾帧判定）未从日志直接读到——tqdm 终值 237 是迭代计数，hidden_frames 长度需看 `seconds` 输出（模板中无消费者，故日志无此面值）。不影响定谳（813 vs 816 的 3 帧差不改变零填充占比结论）。

## 证据索引

- 模板：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\audio_minimax_music_3.json`
- TE 节点：`C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras\nodes_minimax_music.py`（execute 34-41）
- AR：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\ldm\minimax_music\ar.py`（derive_seed 25-32、sample_topk 35-42、generate 234-358）
- DiT：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\ldm\minimax_music\dit.py`（latent_length 16-17、aligned_condition 185-192、forward 194-216）
- TE 模型：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\text_encoders\minimax_music.py`（tokenize_with_weights 50-59、encode_token_weights 91-99）
- prompt 构建：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\ldm\minimax_music\prompt.py`（build_prompt 56-63）
- 模型基类：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\model_base.py`（MiniMaxMusic3 2694-2704）
- 搬运节点：`C:\Work\ComfyUI-cu130\ComfyUI\comfy_extras\nodes_cond.py`（ConditioningLoader 67-113、SaveConditioning 115-166）
- 零化：`C:\Work\ComfyUI-cu130\ComfyUI\nodes.py`（ConditioningZeroOut 274-305、common_ksampler 1581-1603）
- 采样：`C:\Work\ComfyUI-cu130\ComfyUI\comfy\sample.py`（prepare_noise 22-38）、`comfy/samplers.py`（sampling_function 609-627、CFGGuider 1188-1260）、`comfy/k_diffusion/sampling.py`（sample_euler 190-212）
- 分段手术：`C:\Work\Projects\token-ledger-proxy\gateway\plugins\comfy_split\split_rules.py`（structure_signature 955-968、apply_cond_t 1082-1099、apply_cond_d 1102-1127）
- 计量：`C:\Work\Projects\token-ledger-proxy\data\comfy-split-leg\facade_task_metering.jsonl`（两任务 submit/close 行）
- 日志：`C:\Work\ComfyUI-cu130\c1101-console.log`（got@12685 段 final_AR=522）、`C:\Work\ComfyUI-cu130\c2001-console.log`（got@8473→703、@8609→746、@8807→237、@9223→590）
- 产物：`C:\Work\ComfyUI-cu130\ComfyUI\output\music\minimax_music3_00005.flac`（13:30:50）、`minimax_music3_00006.flac`（13:49:00）
- 纯函数复核：宿主解释器 exec `derive_seed`/`sample_topk`（derive_seed(0,"ar")=9167819359166134923；同 seed 两次 sample_topk 相等）

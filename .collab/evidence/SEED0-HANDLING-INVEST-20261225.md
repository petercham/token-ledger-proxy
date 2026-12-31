# 只读调查证据件：ComfyUI 源码中 seed=0 的处理方式（MiniMaxMusic3 / KSampler）

- 调查席：seed0-handling-invest（只读）
- 日期：2026-12-25
- 源码根：`C:\Work\ComfyUI-cu130\ComfyUI`（现读；未改任何文件、未提交 prompt、未重启宿主、未发请求、未用任何 key）
- 结论速览：**(a) seed=0 全链字面固定、确定性播种**。决定性行：`comfy/ldm/minimax_music/ar.py:262`（`torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))`）+ `comfy/ldm/minimax_music/ar.py:25-32`（`derive_seed` 对 seed 无 0 特判、无条件哈希）；KSampler 侧 `comfy/sample.py:27`（`torch.manual_seed(seed)`，seed=0 同样直入局部 Generator）。
- 诚实边界：本件只定谳**执行层（Python 后端）**对 seed 字面量的处理。前端 `control_after_generate` 的 randomize/increment/decrement 行为——前端源码不在本仓（无 `web/` 目录，见 §④-3），查不到其实现细节；但该标志在后端仅序列化为 schema 元数据（`comfy_api/latest/_io.py:280,289`），执行层从不读取它，API 直投时提交的 seed 字面量原样进入上述播种点。

---

## ① 查到文件清单与路径

| 角色 | 实际路径 | 状态 |
|---|---|---|
| AR 采样 / derive_seed | `comfy/ldm/minimax_music/ar.py` | 查到（358 行） |
| TE 节点 | `comfy_extras/nodes_minimax_music.py` | 查到（77 行） |
| clip / tokenizer / TE 模型 | `comfy/text_encoders/minimax_music.py` | 查到（117 行） |
| CLIP tokenize / encode 委托层 | `comfy/sd.py` | 查到（`tokenize` :330、`encode_from_tokens_scheduled` :343、`encode_from_tokens` :406） |
| KSampler 节点 | `nodes.py`（`class KSampler` :1606、`common_ksampler` :1581） | 查到 |
| 噪声制备 | `comfy/sample.py`（`prepare_noise` :22） | 查到 |
| 采样器主干 | `comfy/samplers.py`（`KSAMPLER.sample` :983、`CFGGuider.inner_sample` :1220、`outer_sample` :1241、`sample` :1350） | 查到 |
| 采样器函数库 | `comfy/k_diffusion/sampling.py` | 查到（`BatchedBrownianTree` :94） |
| DiT 段（对照） | `comfy/ldm/minimax_music/dit.py` | 查到；**全文无 `seed` 字样**（Grep 零命中）——DiT 段无独立播种概念 |
| `control_after_generate` 枚举定义 | `comfy_api/latest/_io.py`（:80-84、:274-289） | 查到；仅 schema 元数据 |
| 前端源码（randomize/increment 行为） | 仓内无 `web/` 目录 | **查不到**（见 §④-3 说明） |

查无路径声明：任务书预设的 `comfy/ldm/minimax_music/ar.py`、`comfy_extras/nodes_minimax_music.py`、`comfy/samplers.py` 三路径均实测存在；其余文件经 Glob/Grep/`ls` 定位后实测存在。无臆测路径。

---

## ② TE 链 seed 流转（逐跳 file:line）

1. **节点入参声明**：`comfy_extras/nodes_minimax_music.py:22`
   ```python
   io.Int.Input("seed", default=0, min=0, max=0xffffffffffffffff, control_after_generate=True),
   ```
   仅声明 `default=0` 与前端标志；无任何 0 特判逻辑。
2. **节点透传**：`comfy_extras/nodes_minimax_music.py:34-37`
   ```python
   def execute(cls, clip, caption, lyrics, seed, max_duration, cfg_scale, top_k):
       ...
       tokens = clip.tokenize(caption, lyrics=lyrics, seed=seed, max_audio_frames=max_audio_frames, cfg_scale=cfg_scale, top_k=top_k)
       conditioning = clip.encode_from_tokens_scheduled(tokens)
   ```
   seed 原样以关键字参数传入 `clip.tokenize`。
3. **CLIP 委托层**：`comfy/sd.py:330-336` —— `tokenize` 仅合并 `tokenizer_options` 后转发 `self.tokenizer.tokenize_with_weights(text, return_word_ids, **kwargs)`，seed 经 `**kwargs` 原样下行；`comfy/sd.py:406-420` —— `encode_from_tokens` 调 `self.cond_stage_model.encode_token_weights(tokens)`，不触 seed。
4. **tokenize 落袋**：`comfy/text_encoders/minimax_music.py:50-59`
   ```python
   def tokenize_with_weights(self, text, return_word_ids=False, **kwargs):
       ...
       return {
           "minimax_music3": [[(token, 1.0) for token in token_ids]],
           "seed": int(kwargs.get("seed", 0)),          # :55 默认亦为 0；缺省与显式 0 同一值
           ...
   ```
   无 `if seed == 0` / `if not seed` / `seed or ...` 分支；seed=0 以整数 0 存入 token 字典。
5. **encode 取回**：`comfy/text_encoders/minimax_music.py:91-99`
   ```python
   def encode_token_weights(self, token_weight_pairs):
       ...
       seed = token_weight_pairs["seed"]               # :94
       ...
       hidden = self.generate(input_ids, seed, max_audio_frames, self.execution_device, cfg_scale, top_k)  # :98
   ```
   原样传给 `generate`。
6. **AR 哈希播种（决定性）**：`comfy/ldm/minimax_music/ar.py:25-32`
   ```python
   def derive_seed(seed, *parts):
       digest = hashlib.blake2b(digest_size=8, person=b"minimax-ttm")
       digest.update(int(seed).to_bytes(8, "little", signed=False))   # :27 seed=0 → 8 字节全零，照常喂入哈希
       for part in parts:
           value = str(part).encode("utf-8")
           digest.update(len(value).to_bytes(4, "little"))
           digest.update(value)
       return int.from_bytes(digest.digest(), "little") & ((1 << 63) - 1)
   ```
   全函数无 0 特判：`int(seed)` 对 0 无条件执行，seed=0 与任何非零 seed 走同一哈希路径（`person=b"minimax-ttm"`、parts 的长度前缀拼接均为常数逻辑）。
7. **局部 Generator 播种（决定性）**：`comfy/ldm/minimax_music/ar.py:262`
   ```python
   generator = torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))
   ```
   新建**局部** `torch.Generator`，以 `derive_seed(seed, "ar")` 播种；该 generator 随后唯一经 `sample_topk(..., generator)`（`ar.py:42` 的 `torch.multinomial(..., generator=generator)`）与 `_depth_codes` / `_sample_c0` 消费（`ar.py:198,222,230,304,321`）。**全仓 `ar.py` 无 `torch.manual_seed` / `random.seed` / `np.random.seed` / `os.urandom` / `time.time` 调用**（Grep 零命中），不触全局 RNG。

   ⇒ **TE 链：seed=0 是字面固定种子**。`derive_seed(0, "ar")` 为确定性常量（blake2b(person=`minimax-ttm`) 输入 `0x00`*8 + len("ar") 前缀 + `"ar"`），两次执行得到同一 Generator 初态。

---

## ③ KSampler 链 seed 流转

1. **节点入参声明**：`nodes.py:1612`
   ```python
   "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff, "control_after_generate": True, ...}),
   ```
   仅 schema 声明，无 0 特判。`KSampler.sample`（`nodes.py:1632-1633`）直接转发 `common_ksampler(model, seed, ...)`。
2. **common_ksampler**：`nodes.py:1581-1599`
   ```python
   noise = comfy.sample.prepare_noise(latent_image, seed, batch_inds)          # :1589
   samples = comfy.sample.sample(..., seed=seed)                               # :1597-1599
   ```
   seed 双路透传：噪声制备与采样器 `extra_args`，均原样。
3. **噪声制备（决定性）**：`comfy/sample.py:22-36`
   ```python
   def prepare_noise(latent_image, seed, noise_inds=None):
       generator = torch.manual_seed(seed)                                    # :27
       ...
       noises = prepare_noise_inner(latent_image, generator, noise_inds)      # :36
   ```
   `torch.manual_seed(seed)` 返回**局部** Generator（PyTorch 文档语义：`torch.manual_seed` 返回新 Generator 实例，不改全局状态），seed=0 直入、与非零 seed 同一调用，无任何 0 特判 / 随机重播种分支。`prepare_noise_inner`（`comfy/sample.py:9-20`）仅以该局部 generator 驱动 `torch.randn`。
4. **采样器主干**：`comfy/samplers.py:1350-1354`（模块级 `sample`）→ `CFGGuider.sample`（:1277）→ `outer_sample`（:1241）→ `inner_sample`（:1220），seed 仅被放进 `extra_args = {"model_options": ..., "seed": seed}`（:1230）向下透传。`KSAMPLER.sample`（:983-1007）中唯一播种点是 inpaint `random` 选项分支：
   ```python
   if self.inpaint_options.get("random", False):  # :987
       generator = torch.manual_seed(extra_args.get("seed", 41) + 1)          # :988
   ```
   该分支需 `inpaint_options["random"]` 为真（非常规 KSampler 路径），且其语义是 seed+1 偏移，**不区分 seed==0**；对常规 KSampler 调用不进入。
5. **k_diffusion SDE 树**：`comfy/k_diffusion/sampling.py:101-102`
   ```python
   if seed is None:
       seed = (torch.randint(0, 2 ** 63 - 1, ()).item(),)
   ```
   仅当 seed **缺省为 None** 时才以全局 RNG 现抽熵；seed=0（非 None）走 `else: seed = (seed,)`（:108-109）原样传入 BrownianTree entropy。KSampler 主链自始至终 seed 为入参整数（0 亦然），不触发此分支。
6. **全局 RNG 检查**：`comfy/sample.py` 全文唯一播种点为 :27 的局部 `torch.manual_seed`；`comfy/samplers.py` 全文唯一播种点为 :988 的局部 `torch.manual_seed`。两文件均无 `random.seed` / `np.random.seed` / `os.urandom` / `time.time` 播种点（Grep 已核）。`prepare_noise_inner` 内 `np.unique`（`comfy/sample.py:13`）仅做下标去重，不涉 RNG。

   ⇒ **KSampler 链：seed=0 亦为字面固定种子**。初始噪声由 `torch.manual_seed(0)` 的局部 Generator 确定性生成；seed 仅在缺省 None（与 seed=0 区分）时才有随机回退。

---

## ④ 全仓 0 特判扫描结果

扫描范围：`C:\Work\ComfyUI-cu130\ComfyUI` 全仓 `*.py`（Grep 正则 `seed\s*==\s*0|seed\s*!=\s*0|seed\s*==\s*-1|if not seed|seed or |noise_seed\s*==\s*0|seed is None`）；另查 `*.{js,ts,vue,html}` 同模式（仓内无此批文件，零命中）。

| 命中 | file:line | 判定 |
|---|---|---|
| `if seed is None:` | `comfy/k_diffusion/sampling.py:101` | **与 MiniMaxMusic3 / KSampler 执行链相关**，但特判的是 `None` 而非 0：seed=0（非 None）不触发随机回退。见 §③-5。 |
| `if seed is None:` | `comfy/ldm/modules/diffusionmodules/upscaling.py:45` | 无关：上采样扩散模块 `q_sample`，不属于 MiniMaxMusic3 TE 或 KSampler 主链；且同为 None 特判、非 0 特判。 |
| `tokens["seed"] if seed is None else seed` | `comfy/text_encoders/yue2.py:251` | 无关：Yue2 文本编码器，与 MiniMaxMusic3 无关；None 特判。 |
| `if seed != 0:` | `comfy_api_nodes/nodes_ideogram.py:412, 456` | 无关：Ideogram 云端 API 节点，仅控制是否把 seed 字段发往外部 API（seed=0 时省略字段、交由服务端默认），不属本仓执行层播种；与 MiniMaxMusic3 / KSampler 无关。 |
| `seed == 0` / `seed != 0` / `if not seed` / `seed or ` / `seed == -1` | 全仓 `*.py` | **零命中**（除上表 `!= 0` 两处 Ideogram 外）。 |
| `comfy/ldm/minimax_music/ar.py`、`comfy/text_encoders/minimax_music.py`、`comfy_extras/nodes_minimax_music.py`、`comfy/sample.py`、`comfy/samplers.py` | — | **零 0 特判命中**（含 `seed or`、`if not seed` 形式）。 |
| `control_after_generate` | 见 §④-3 | 后端仅 schema 元数据；前端实现查不到。 |

### ④-3 `control_after_generate`（randomize / increment / decrement）归属

- 枚举定义：`comfy_api/latest/_io.py:80-84` —— `ControlAfterGenerate`：`fixed / increment / decrement / randomize`。
- 后端唯一消费：`comfy_api/latest/_io.py:274-289`（`Int.Input.__init__` 存值 + `as_dict()` 序列化进节点 schema）；`nodes.py:1612`、`nodes_minimax_music.py:22` 仅以 `control_after_generate=True` 声明。
- 后端执行层（`nodes.py` 的 `KSampler.sample` / `common_ksampler`、`nodes_minimax_music.py` 的 `execute`、`comfy/sample.py`、`comfy/samplers.py`、`ar.py`）**从不读取** `control_after_generate`，无 `randomize` / `increment` / `decrement` 分支（`comfy/` 目录 Grep `randomize|increment|decrement` 仅命中无关词条：tokenizer 词表与 `model_patcher.py:282,289` 的内存计数 `decrement`）。
- 前端源码不在本仓（`ls` 确认无 `web/` 目录；前端为独立仓库 `Comfy-Org/frontend` 部署件，本仓查不到）。故 **前端点击「randomize」后是否改写 widget 值、改写后是否随 prompt 提交 —— 查不到**，不臆测。
- 可定谳的部分：**执行层收到什么 seed 字面量就按什么播种**；API 直投（`/prompt` 提交的 JSON）中 seed 为何值，执行层即以何值播种，无任何「seed=0 时改随机」的执行层改写。

---

## ⑤ 定谳结论

**(a) seed=0 全链字面固定、确定性播种。** 无任何执行层 call site 把 0 转随机（不满足 (b) 的触发条件）。

决定性代码行（逐链）：

1. TE 链：`comfy/ldm/minimax_music/ar.py:27` —— `digest.update(int(seed).to_bytes(8, "little", signed=False))`：seed=0 无条件以 8 字节全零喂入 `blake2b(person=b"minimax-ttm")`；`ar.py:262` —— `torch.Generator(device=device).manual_seed(derive_seed(seed, "ar"))`：局部 Generator 以确定性哈希值播种。`derive_seed(0, "ar")` 为常数。
2. KSampler 链：`comfy/sample.py:27` —— `generator = torch.manual_seed(seed)`：seed=0 直入局部 Generator 生成初始噪声；`comfy/samplers.py:988` 的 `seed + 1` 偏移仅限 inpaint `random` 选项分支、不区分 0；`comfy/k_diffusion/sampling.py:101` 的随机回退仅触发于 `seed is None`，不触发于 seed=0。

对用户质疑的回应（以源码现读为准）：此前口头称「seed 0 为字面固定种子（`derive_seed(0, "ar")` 哈希播种）」——**与源码一致**。TE 侧 seed=0 经 blake2b 哈希后确定性播种局部 Generator；KSampler 侧 seed=0 直接 `torch.manual_seed(0)`。两链均无 0 特判、无全局 RNG 播种。唯一保留项：前端 `control_after_generate` 的 randomize 行为不在本仓源码中（见 §④-3），若用户通过前端 UI 点选 randomize，widget 值在提交前被前端改写属前端行为范畴；执行层本身对 seed=0 不做任何随机化。

查不到的面：① 前端 randomize/increment/decrement 的实现与提交时机（前端源码不在本仓，无 `web/` 目录）；② 未核查 custom_nodes 插件内的 seed 处理（不在 MiniMaxMusic3 / KSampler 主链内；任务范围限定为上述必查面）。

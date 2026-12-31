# 设计：TE 段按 DiT 段 sm 号转换适配（TE-SM-ADAPT）

- 日期：2026-12-25
- 席位：架构席 te-sm-adapt-arch（只读调研＋设计/票体，零施工、零改代码、零投宿主）
- 触发裁定（用户原话）：「如果存在这种自回归问题，则必须要根据 DiT 段的 sm号进行转换适配」
- 施工票：`.collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt.md`（同批落）
- 证据件（已落盘，逐字引用、未重新实测）：
  - `.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`（12,891 B）：MiniMaxMusic3TextEncode，seed 20261225，2001（RTX PRO 5000 72GB Blackwell，sm_120）vs 1101（RTX 4090，sm_89）同入参 fresh 对照——正 conditioning 公共前缀 856 帧逐元素 99.89% 不等（28,018,032 / 28,049,408）、max abs diff 156.0、mean 0.7236、首个不同位置帧 0 通道 0、逐帧完全相等 0/856；停步帧 856 vs 1221 发散。机制：AR 自回归 `torch.multinomial` 离散抽样，bf16＋int8 convrot 量化按架构分发 kernel、SDPA 后端优先级逐位不同 → logits 漂移 → top-k 边界翻转 → c0 分叉后 RVQ depth＋KV cache 连锁分叉。
  - `.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`（10,494 B）：flux2-klein-9b turbo，Qwen3-VL 8B FP8——两宿主双 fresh，shape `(1,512,12288)` 全等、attention_mask 完全相等，正 conditioning 99.9957% 不等但 max 0.854492、mean 0.00157715，负 conditioning 同形。判定：确定性前向跨架构浮点末位漂移，非轨迹分叉，量级约 music3 的 1/183（max）/1/459（mean）。
- 落点引用纪律：全部文件:行号本轮现读核对（`gateway/plugins/comfy_split/` 与宿主 `C:/Work/ComfyUI-cu130/ComfyUI/`）。

## 〇、结论总览

1. 适配判据分界＝**闭集登记** `AR_TE_CLASSES`（五枚类名），判定在**配方推导侧**（`cond_split_info` / `derive`），不下放节点签名特征判定为常态路径（见 §一）。
2. 宿主 sm 号**已有登记源**：`data/comfy-split-leg/gateway_profile.json` 的 `gpus[].sm`（`sm120` / `sm89`），经 `hosts[].gpu_uuid` join；`_host_sm()`（`split_gateway.py:2253-2264`）已实现该取数链并在 DiT 腿 `rewrite_arch_suffix` 在岗。本设计**不新立 sm 来源**，只给 `_aux_pick` 加 sm 过滤参数；`system_stats` **无 sm 字段**，不作为 sm 源（见 §二）。
3. 宿主选择改动＝`_aux_pick("T", sm=...)` 单参扩展＋`_aux_candidates` sm 过滤，D 段宿主在 worker 取工时已定（`_lane_worker` `split_gateway.py:4568`、`_LANES` 按 profile D 行建线程），**现行顺序已满足「D 先定、T 后选」**，无需重排（见 §三）。
4. `cond_fingerprint` **不含宿主 sm 维度**（`split_rules.py:185-253` 纯图面内容指纹）→ 定谳 **必配套**，但配套方式＝**sm 维度只紧不松地并入 cond_cache 寻址**（命中侧 sm 不合判缺降级重跑 T 腿），不改 `cond_fingerprint` 纯函数本体（见 §四）。
5. 无同 sm 候选宿主＝**炸穿（hard_fail，零提交）**，对 AR_TE 配方；确定性 TE 无此闸。理由：安置问题在本案不是「慢/挤」而是「产出数值语义错误」，与 shape 数据管线炸穿律同性质（见 §五）。
6. 适配腿插在 **T 段 `_aux_pick` 之前**（cond_cache 命中判定之后、T 提交之前），复用 aux 池声明/存活/等待机制与准入闸；与 scalar_return 两阶段、shape_cross_leg、AB 回收腿**零冲突**（见 §六）。

## 一、适配判据分界：哪些 TE 必须按 D 段 sm 安置

### 1.1 判据口径（定谳：闭集登记为主，签名特征为备选告警）

- **主判据＝`AR_TE_CLASSES` 闭集**（新增常量，落 `gateway/plugins/comfy_split/split_rules.py`，`COND_INPUT_KEYS`（:111）邻域或 `cond_split_info`（:1007）之前）：闭包内任一节点 `class_type ∈ AR_TE_CLASSES` → 该配方 `cond` 标记 `ar_sm_pinned=True`（或配方 `_diag`/cond 字段新增 `ar_te: True`——施工时定字段名，本设计只定语义）。
- **不采节点签名特征判定为主路径**：理由——(a) 采样入口藏在 `clip.tokenize` / `clip.generate` 深层（见 §1.2 证据），节点图面签名（有 `seed`/`temperature`/`top_k` 入参）只能作启发式，`CLIPTextEncode`、`TextEncodeQwenImageEdit` 等确定性节点同样带 seed/温度类入参时会误伤；(b) 闭集登记与本仓既有判据族同形（`UNSAVABLE_OPTION_PRODUCERS` `split_rules.py:122-125`、`COND_WASH_BARRIER_CLASSES` :127、`COND_INPUT_KEYS` :111），且白名单语义「表外类推定干净＝上游新增采样节点同型再现时另票」的既有残留风险口径可直接承接（`split_rules.py:117-121` 白纸）。
- **备选签名特征（只入诊断面，不改判据）**：施工时可同步在 `derive` 的 `wiring_defect` 邻域或 `_diag` 记「闭包内有 `temperature`/`top_k`/`do_sample` 类入参但类名 ∉ 闭集」的告警行，供后续扩闭集用；**不参与安置过滤**。本设计不要求落该告警（可拆另票），只登记为残留风险观测口径。

### 1.2 在册 TE 类逐类标注（现读宿主 ComfyUI 0.44.2 源码＋Roundabout 在册模板）

扫描面：`C:/Work/ComfyUI-cu130/ComfyUI/comfy/text_encoders/`、`comfy_extras/nodes_*.py` 的采样调用（`torch.multinomial` / `torch.randn` / `torch.rand` 等）、Roundabout `workflows/`＋`workflows.local/` 模板 `class_type` 全集（Python 计数实测）。

| class_type | 标注 | 依据（现读落点） | 在册模板计数 |
|---|---|---|---|
| `MiniMaxMusic3TextEncode` | **AR/采样** | `comfy_extras/nodes_minimax_music.py:34-36` execute → `clip.tokenize(..., seed, cfg_scale, top_k)`；`comfy/text_encoders/minimax_music.py:98` → `comfy/ldm/minimax_music/ar.py:42` `torch.multinomial`（`sample_topk`），`ar.py:234` `generate` 循环；证据件 TE-LEG-RESIDUAL-COMPARE 坐实轨迹分叉 | 1 |
| `TextEncodeAceStepAudio1.5` | **AR/采样（条件触发）** | `comfy_extras/nodes_ace.py:31-62`，`generate_audio_codes=True`（默认）时 `comfy/text_encoders/ace15.py:76` `torch.multinomial` 生成 audio codes；`ace15.py:352-353` 闸门位。`generate_audio_codes=False` 时退化确定性前向——**本设计按类名一律钉 sm**（闸门位读取为可选优化，见 §1.3） | 4 |
| `YuE2GenerateABC` | **AR/采样** | `comfy_extras/nodes_yue2.py:36` `clip.generate(...)` → `comfy/text_encoders/yue2.py:184` `torch.multinomial`（temperature≠0 支）；`yue2.py:156-184` `_generate` 循环 | 1 |
| `YuE2GenerateMusic` | **AR/采样** | `comfy_extras/nodes_yue2.py:45-77` execute → `clip.tokenize(... seed, temperature, top_p, top_k ...)` → `clip.encode_from_tokens_scheduled`；`comfy/text_encoders/yue2.py` `_generate`/`_prefill` 同上 multinomial 支（ABC 模式先行生成）；温度 0 时 argmax 支仍经同一 AR 循环 | 1 |
| `TextGenerateV2`（含 `TextGenerate` 别名） | **AR/采样** | `comfy_extras/nodes_textgen.py:74` `clip.generate(do_sample=...)` → `comfy/text_encoders/llama.py:1194` `generate` / `:1337` `torch.multinomial`（`sample_token`）；`do_sample=False` 时 argmax 支。**在册模板 0 次**，但为 ComfyUI 核心节点、任意图可引入——闭集必须含（防未来图面引入） | 0 |
| `TextEncodeAceStepAudio`（AceStep 1.0） | 确定性前向 | `comfy_extras/nodes_ace.py:9-29` execute 仅 `clip.tokenize`＋`encode_from_tokens_scheduled`，无 seed/温度入参；`comfy/text_encoders/ace.py` T5 编码无采样调用 | 1 |
| `CLIPTextEncode` | 确定性前向 | 核心节点，`clip.encode_from_tokens_scheduled` 单向前向；flux2-klein-9b 案（IMAGE-TE-RESIDUAL-COMPARE）实测漂移量级 1/183～1/459，仅末位浮点级 | 21 |
| `TextEncodeQwenImageEdit` / `TextEncodeQwenImageEditPlus` / `TextEncodeQwenImage21` | 确定性前向 | `comfy_extras/nodes_qwen.py:10-60+` 仅 tokenize＋encode；Qwen3-VL `comfy/text_encoders/qwen3vl.py:130-136` 的 `generate` 方法存在但**编码路径 `tokenize_with_weights`（:162）不调用它**，只在 `TextGenerateV2` 经 `clip.generate` 时触发——节点级判据按类名区分成立 | 4 |
| `TextEncodeBooguEdit` | 确定性前向 | `comfy/text_encoders/boogu.py:29` `tokenize_with_weights` 仅模板化，无 generate/采样调用 | 2 |
| `PH3ImageConditioning` / `Drama3*` / `IndexTTS2_5Node` / `Qwen3TTSEngineNode` / `UnifiedVoiceDesignerNode` | 确定性前向（本轮未见采样调用） | 模板计数 1/2/1/2/2；本轮未在宿主源码定位到其 `torch.multinomial` 调用——**标注依据＝未见采样调用＋非 LLM 自回归编码语义**，残留风险登记：若后续源码复核发现采样，须扩闭集另票（与 §1.1 白名单残留口径同构） | 1/2/1/2/2 |
| `CLIPLoader` / `DualCLIPLoader` / `SelectCLIPDevice` | 装载/选择，非 TE 计算 | 闭包内出现不触发钉定（判据只看 TE 计算类名） | 49/4/7 |

### 1.3 闭集内容定谳

```python
AR_TE_CLASSES = frozenset({
    "MiniMaxMusic3TextEncode",
    "TextEncodeAceStepAudio1.5",
    "YuE2GenerateABC",
    "YuE2GenerateMusic",
    "TextGenerateV2",
    "TextGenerate",   # TextGenerateV2 的旧别名（nodes_textgen.py:107 class TextGenerate(TextGenerateV2)），图面可能以旧名出现
})
```

- `TextEncodeAceStepAudio1.5` 闸门位优化（`generate_audio_codes=False` 时不钉）**不纳入首票**：读取闸门位需在 `cond_split_info` 扫描闭包节点入参，属判据增量；首票按类名一律钉 sm，保守只紧不松，闸门位优化另票评估（性能收益 vs 判据复杂度）。
- 判定位置：`cond_split_info`（`split_rules.py:1007-1083`）返回的 `cond` dict 增字段 `ar_te: bool`（闭包任一节点命中闭集）。`derive`（:1106-1183）零改（cond 已透传）。`cond_stale`（:1086-1103）对拍须同步含 `ar_te` 字段，否则旧配方回放不自愈——施工须改 `cond_stale` 的比较（见票 §二）。
- H3 旧账三段腿（`_run_h3_three_leg` `split_gateway.py:3951-3967`）**不在本票射程**：H3 模板 TE 类为 `MiniMaxMusic3TextEncode`？——现读核对：H3 模板 `video_minimax_h3.json` 的 TE 链为 Qwen3-VL 系（`qwen3vl_32b_minimax_h3_*`）`CLIPTextEncode` 确定性前向（`gateway_profile.json:6` workflow_template 指向该文件；`_run_h3_three_leg` 用 `build_t` 专用构图，非通用 cond 桥）。故 H3 腿零触；若后续 H3 模板换 AR 类 TE，另票。

## 二、宿主 sm 号信息来源（定谳：已登记，不新立来源）

### 2.1 `system_stats` 无 sm 字段

- 网关现行唯一 `system_stats` 消费点 `_sysstat_gpu_snapshot`（`split_gateway.py:6820-6877`）只取 `devices[].name`、`vram_total`、`vram_free`（:6863-6873），无 sm 键；`_probe`（:2147-2152）只判存活。
- ComfyUI `/system_stats` `devices[]` 自报面在本仓在册读数中无 compute capability / sm 字段——**禁止猜测**：本设计不假设 `system_stats` 含 sm，也不把 `name` 串（含 "Blackwell" / "4090"）做型号→sm 映射（型号映射表即猜测面，且同型号不同批次/虚拟化场景不可靠）。

### 2.2 现行登记源已在岗

- `data/comfy-split-leg/gateway_profile.json:7-31`：`gpus[]` 两行带 `"sm": "sm120"`（RTX PRO 5000 72GB Blackwell，uuid `GPU-885ea...`）与 `"sm": "sm89"`（RTX 4090，uuid `GPU-32e1...`）；`hosts[]`（:37-106）各行带 `gpu_uuid` join 键（D→sm89，T/V→sm120）。
- 取数函数已实现：`_host_sm(host)`（`split_gateway.py:2253-2264`）——lane 宿主名 → `_HOSTS` 行 → `gpu_uuid` → `_PROF["gpus"]` 行取 `sm`；缺位任一环节返 `None`（缺位不猜律）。在岗消费点：DiT 腿 `rewrite_arch_suffix`（:2514 `run_generic_ab`、:3858 `run_generic_tsplit`、:4056 `_run_h3_three_leg`）。
- profile 热刷新：`_profile_refresh()`（:216-275）在 `_aux_pick` 循环内（:2239）、worker 取工点（:4601、:4664）均在岗——sm 读数走同一热档案面，零新探针、零新登记动作。

### 2.3 定谳

- **sm 来源＝`_PROF["gpus"]` 经 `gpu_uuid` join（`_host_sm` 既有链）**。施工只新增「按宿主行查 sm」的辅助（复用 `_host_sm` 的 join 逻辑或参数化为 `_host_sm_by_row(h)`），不新立映射表、不改 `system_stats` 解析、不改 profile 形制。
- **前置登记动作：无**。`probe_gateway.py` 本体不在本仓（`profile.py:13` 仅提及人工换代通道；`gateway/` 与 `tools/` 无该脚本文件），但 `gpus[].sm` 字段在现行档案已在岗且被 DiT 腿消费——sm 字段的**写入者**不在网关仓内（probe 期人工/脚本产物），本票不触该面。残留风险：换卡后若 profile 未重跑、`sm` 缺位 → 适配腿按 §三缺位口径处置（不钉死 → 见 §三.3），不炸。
- `sm` 面值形制：档案为 `sm120`/`sm89`（小写 `sm`＋数字），与 `rewrite_arch_suffix`（`split_rules.py:1260-1264`）的 `^sm\d{2,3}$` 形制一致——适配腿直接字符串全等比对，零归一化。

## 三、宿主选择机制改动落点

### 3.1 现行顺序已满足「D 先定、T 后选」——无需重排

- D 段宿主在 **连接/取工时刻**定：`worker()`（`split_gateway.py:4659-4690`）按 `_HOSTS` 中 `services` 含 `"D"` 的行建 `_LANES`，每 lane 一线程 `_lane_worker(lane)`（:4568）；`_lane_worker` 取工后 `run_split(job, lane)`（:4613）——`lane` 含 `host`（宿主名）与 `url`（:4672-4676）。
- `run_generic_tsplit`（:3632）内 `dit_url` 取自 `lane`（:3648），T 段 `_aux_pick("T")` 在 :3713——**T 选择发生在 lane 已定之后**。现行顺序正确，本票不重排任何腿序。

### 3.2 改动落点（四处，全部在 `split_gateway.py`）

1. **`_aux_candidates(seg, sm=None)`（:2226-2229）**：新增可选参 `sm`；非 None 时过滤 `h` 使其 sm 全等（经 §2.3 join 读宿主行 sm；宿主行 sm 缺位 → 该候选**不入**过滤集——缺位不猜，只紧不松）。
2. **`_aux_pick(seg, preferred=None, sm=None)`（:2232-2250）**：透传 `sm` 给 `_aux_candidates`；`preferred` 复用臂（:2240-2242）须追加 sm 全等校验（preferred 不合 sm → 不复用，落候选扫描）。等待/超时语义零改（`_AUX_WAIT_TIMEOUT_S` 现行 120 s 上限，:2208-2216）。
3. **`run_generic_tsplit` T 段调用点（:3711-3715）**：`if not cache_hit:` 内，`_aux_pick("T")` 改为 `_aux_pick("T", sm=<D 段宿主 sm>)`，**当且仅当** `recipe["cond"]["ar_te"]` 为真；D 段宿主 sm 经 `_host_sm((lane or {}).get("host"))` 取（与 :3858 DiT 腿同源调用）。`except RuntimeError` 兜底臂（:3714-3715，现走 `run_generic_ab`）**须改为炸穿**——见 §五定谳：AR 配方无同 sm 候选 → `raise`，不落两腿兜底。
4. **`_run_h3_three_leg`（:3967）与 `_ab_leg_b`（:2374、:4076）零改**：H3 腿 TE 为确定性前向（§1.3）；B/V 腿为解码侧，不属 TE 采样面，sm 钉定不延伸到 V。

### 3.3 sm 缺位口径（定谳）

- D 段宿主 sm 读数为 `None`（profile 缺行 / `gpu_uuid` 缺位 / `sm` 键缺位）→ **不钉死**：`_aux_pick("T")` 按现行无过滤语义选，记一行归因 `[gateway] te-sm-adapt skip: D host sm unknown (host=...)`。理由：缺位不猜律同族（`_host_sm` docstring :2255-2258 现行口径）；炸穿只针对「已知 D sm 且无同 sm 候选」的确定性安置失败，缺位是档案事实而非安置失败。
- T 候选宿主行 sm 缺位 → 过滤时排除（§3.2-1）；若全部候选缺位 → 候选集空 → 走等待超时 → 炸穿（与「无同 sm 候选」同出口，但归因行须区分 `no same-sm candidate` 与 `sm unknown on candidates`）。

## 四、cond_cache 维度缺口（定谳：必配套，但不改指纹纯函数）

### 4.1 缺口事实（现读）

- `cond_fingerprint(g, cond)`（`split_rules.py:185-253`）＝纯图面内容指纹：`V|` 面值行（节点入参面值）、`F|` 素材摘要行、`S|` 结构半面行，sha256 截 24 字符。**无宿主/sm/设备维度**——同图在 sm_120 与 sm_89 宿主产出数值不同的 conditioning（证据件 TE-LEG 坐实），但指纹相同。
- 命中侧（`run_generic_tsplit` :3669-3710）：`cond_cache_lookup(cfp)`（`split_gateway.py:3526-3550`）命中 → 复制缓存根保温件到 `EMBEDS` 当发件 → D 腿 `ConditioningLoader` 回填。**命中侧不校验产物宿主 sm** → sm_120 产出的 conditioning 可被回放到 sm_89 D 段，等于把错误架构的 AR 轨迹产物喂给 D 段。
- 写入侧（:3815-3836）：未命中路 T 腿执行后 `cond_cache_store(cfp, keep_map, total_b, scalars=...)`（:3828-3831），索引行形制 `{keys, bytes, ts, sig}`（:3610-3614）亦无 sm 维度。

### 4.2 定谳：必配套，配套方式＝sm 维度只紧不松并入寻址，不改 `cond_fingerprint` 本体

- **不改 `cond_fingerprint` 签名/算法**：理由——(a) 纯函数纪律（`split_rules.py:186-211` docstring 钉死「零 mutation、确定性重跑同值」）；(b) 指纹入参 `cond` 是配方推导侧纯图描述，宿主 sm 是运行时安置事实，混入指纹会把运行时状态耦合进配方签名面（`cond_stale` 对拍面）；(c) 既有在册索引条目（`data/comfy-split-leg/` 下）无需迁移。
- **配套落点（`split_gateway.py` cond_cache 读写两处）**：
  1. **写入侧**（:3828-3831 调用点）：`cond_cache_store` 新增可选参 `sm=None`；传入时索引行增 `"sm": <T 腿实际宿主 sm>`（取自 `_aux_pick` 返回行 join，缺位不写键）。`cond_cache_store` 本体（:3575-3617）增参与写行两处。
  2. **命中侧**（:3680-3681 调用点）：AR 配方（`cond.ar_te`）且 D 段宿主 sm 已知时，命中条目须校验索引行 `sm` 全等 D sm；不合（或条目无 `sm` 键＝存量条目）→ **判缺降级**（沿 :3701-3709 现行判缺形制：删已复制瞬时件、落未命中路重跑 T 腿），不炸穿。理由：存量条目 sm 未知，判缺重跑是只紧不松的唯一安全出口；炸穿只针对「已知无同 sm 候选」的提交前安置失败，命中侧降级重跑成本可控且语义正确。
  3. **非 AR 配方零触**：确定性 TE 的命中/写入路径字节零改（漂移量级 1/183，归因于末位浮点，D 段消费无轨迹语义——见 §一.2）。
- **毒清单零触**：`CONDCACHE_POISON_FP` 名单门（:3534-3536）在 lookup 锁外早退，先于 sm 校验——sm 校验不触毒清单语义。
- 若后续实测证明确定性 TE 的末位漂移也需 sm 钉定（超出本案证据量级），另票扩闭集/扩维度——本设计不预设。

## 五、无同 sm 候选宿主的处置（定谳：炸穿，零提交）

### 5.1 定性

- **炸穿（hard_fail，零提交）**：AR_TE 配方、D 段宿主 sm 已知、T 候选池过滤后无存活同 sm 宿主（等待上限 `_AUX_WAIT_TIMEOUT_S` 耗尽）→ `run_generic_tsplit` 不落 `run_generic_ab` 兜底、不落 `run_passthrough`，直接 `raise` → worker 既有 `except Exception`（`split_gateway.py:4618-4625`）→ `job.state = "error"` 硬失败出口，**T 腿与 D 腿均零提交**。
- **对照炸穿律边界**（`split_rules.py:268-269`、`split_gateway.py:2286-2293`）：现行炸穿律仅针对 shape 数据管线异常（`ShapeHardFail`）。本案安置问题定性不同于「宿主缺位/桥件缺失」的提交态兜底（`run_generic_tsplit` docstring :3638-3642 现行兜底族），理由有三：
  1. **语义错误 vs 效率损失**：T 宿主缺位兜底到两腿时 TE 在 D 宿主内执行，产出数值与 D 宿主同架构——语义安全（现行兜底合法）。跨 sm 安置 AR TE 时，T 腿产物是**另一架构的 AR 轨迹**（停步帧、逐元素内容发散，证据件 §5.2），喂给 D 段是错误架构产物——与 shape 管线「不可表达」同性质：**继续执行只会产出看似成功实则错轨的成片**。
  2. **诚实降级不可验证**：允许跨 sm 但归因标记的降级无法在网关侧验证「产物是否可接受」——AR 轨迹发散是离散跳变，无阈值判据（不等于确定性 TE 的末位漂移可容忍）。标记 ≠ 修复，等于把错误外包给消费者。
  3. **炸穿出口已在岗**：worker 的 `except Exception` 硬失败出口与 `ShapeHardFail` 冒泡路径同形，施工只改 :3714-3715 的 `except RuntimeError` 臂为条件分支（AR 配方 raise / 非 AR 现行兜底），零新出口。

### 5.2 归因面

- 炸穿 `raise RuntimeError("no same-sm auxiliary host declaring T within %ds (D sm=%s)" ...)`，文案入 `job.error`（worker :4620-4623 截 500 字符落行），归因行只含宿主名/sm 面值，零对外报文新增（边界约束④）。

## 六、与既有机制的关系

| 机制 | 落点 | 关系 |
|---|---|---|
| 驻留感知准入 / RAM 校准 | `_pre_submit_calibrate`（`split_gateway.py:1921`）在 T 腿提交前（:3746） | **零冲突、顺序不变**：sm 过滤发生在 `_aux_pick`（:3713），校准发生在 pick 之后（:3746）——过滤只收窄候选集，校准仍对选中宿主执行。 |
| scalar_return 两阶段 | 锚点①②③（:3729-3743、:3767-3775、:3841-3853） | **零冲突**：sm 过滤只影响 T 腿宿主选择；探针注入/读标量/改写链对宿主无关。AR 配方（如 music3）本就走 scalar_return（`shape.disposition == "scalar_return"`），两机制叠加：先按 D sm 选 T 宿主，再注入探针读 `seconds`。命中侧 sm 校验（§四.2-2）先于 `scalar_rewrites` 归一（:3682-3689）——判缺降级时 `_scalar_return` 锚点②在未命中路恒有读数，现有守卫 :3848-3852 覆盖。 |
| shape_cross_leg 判据 | `split_rules.py:287-`（derive :1151 调用） | **零冲突、独立维度**：shape 判跨腿边（图结构），sm 判 TE 采样架构（宿主安置）；两者在 `derive` 侧并行，`ar_te` 标记不影响 `shape` 字段。 |
| AB 回收腿 | `_ab_pre_b_reclaim`（:2335-）、`run_generic_ab`（:2437） | **零冲突**：AB 腿 TE 与 D 同宿主执行（无跨架构问题）；AR 配方炸穿时不落 AB 兜底（§五），AB 回收腿不触发。 |
| cond_cache 毒清单 | `CONDCACHE_POISON_FP`（:3534-3536） | **零触**：名单门先于 sm 校验（§四.2）。 |
| split_switch 语义 | 开关面（`cond_cache_switch_face` :3329 等） | **零触**：sm 过滤不挂任何开关——AR 配方 sm 钉定是正确性约束，非效率开关；开关关时 cond_cache 旁路（:3669），sm 过滤仍在未命中路 :3713 生效。 |
| 鉴权两腿 | keyauth / 直通腿 | **零触**：本设计不涉鉴权面。 |
| P5GATE / aux 闸 | `_aux_gate_mark`（:3764、:3780） | **零冲突**：pick 之后挂记，过滤只改 pick 结果集。 |
| `_host_sm` / `rewrite_arch_suffix` | :2253-2264、:2514/:3858/:4056 | **复用**：sm 取数链与 DiT 腿改写共用同一 join 面；适配腿不改 `rewrite_arch_suffix`。 |

### 6.1 适配腿插入顺序（定谳）

```
run_generic_tsplit
  ├─ cond_cache 分叉① 命中判定（:3669-3710）  [AR 配方加 sm 校验判缺，§四.2-2]
  ├─ if not cache_hit:
  │    └─ _aux_pick("T", sm=D_sm)  ← 适配腿在此（AR 配方才传 sm；无候选 → 炸穿）
  ├─ apply_cond_t / 探针注入 / _pre_submit_calibrate / T 提交（:3726-3786）  [零改]
  ├─ 桥搬运 / cond_cache 分叉② 写入（:3790-3836）  [AR 配方写 sm 维度，§四.2-1]
  └─ D 腿（:3838-3936）  [零改]
```

## 七、风险面

1. **闭集不全（白名单残留）**：上游新增 AR 采样 TE 类未入闭集 → 不钉 sm → 跨架构轨迹发散静默。缓解：§1.1 备选签名告警（可拆另票）；`Drama3*`/`IndexTTS2_5Node` 等「未见采样调用」标注的残留风险已登记（§1.2）。
2. **现行拓扑无同 sm T 宿主**：现行 `gateway_profile.json` 拓扑 D=1101（sm89）、T/V=2001（sm120）——**music3 AR 配方在现行拓扑下 D sm89 无同 sm T 候选 → 炸穿**。这是设计预期的正确行为（现行拓扑对 AR 配方本就不可用，证据件 TE-LEG 正是此拓扑实测），但施工验收须以「同 sm 安置实测」为前提：验收需 D 与 T 同 sm 的宿主组合（如 D 迁至 2001 侧或新增同卡 T 实例）——**验收拓扑前置动作列入票 §五部署硬门**，不并入施工票代码面。
3. **`sm` 字段写入者不在仓内**：换卡/重跑 probe 时 `gpus[].sm` 缺位 → §三.3 不钉死降级（现行语义保全），非炸穿——风险为静默回落旧行为，归因行可观测。
4. **cond_cache 存量条目无 sm 键**：命中侧判缺降级重跑（§四.2-2），首批 AR 配方命中率暂时归零，属只紧不松的预期代价。
5. **等待上限放大延迟**：无同 sm 候选时 T 段等待 120 s 才炸穿（`_AUX_WAIT_TIMEOUT_S` 现行值）。施工不改上限（改上限另票）；验收须确认 120 s 上限在无候选场景可接受，或主理人裁定 AR 配方缩短等待（本设计不预设）。
6. **`preferred` 复用臂 sm 校验遗漏**：`_aux_pick` 的 `preferred` 快路径（:2240-2242）若漏加 sm 校验，V 腿复用 T 宿主（:4076）时不涉 AR，但 T 腿未来若引入 preferred 调用会绕过滤——施工须在 preferred 臂加 sm 校验并写自测钉。
7. **H3 腿 TE 类假设**：§1.3 判定 H3 模板 TE 为确定性前向基于 `gateway_profile.json:6` 模板指向与 `build_t` 专用构图；若 H3 模板后续换 AR 类 TE，`_run_h3_three_leg` 的 `_aux_pick("T")`（:3967）不受本票保护——残留风险登记，换模板另票。

## 八、前置票

- **无前置票**：sm 登记源（`gpus[].sm`＋`_host_sm`）已在岗，`_aux_pick` 扩展与 `cond_cache` sm 维度均在网关仓内可施工。
- 验收拓扑前置（D/T 同 sm 宿主组合）属部署/验证席动作，列入施工票 §五部署硬门，不并入施工票代码面；若主理人判定需独立拓扑票，再拆。

## 九、落点清单（施工锚点汇总）

| 文件 | 行号 | 改动 |
|---|---|---|
| `gateway/plugins/comfy_split/split_rules.py` | :111 邻域 | 新增 `AR_TE_CLASSES` 常量 |
| `gateway/plugins/comfy_split/split_rules.py` | :1007-1083 | `cond_split_info` 返回 `cond` 增 `ar_te` 字段（闭包命中闭集） |
| `gateway/plugins/comfy_split/split_rules.py` | :1086-1103 | `cond_stale` 对拍含 `ar_te` |
| `gateway/plugins/comfy_split/split_gateway.py` | :2226-2250 | `_aux_candidates` / `_aux_pick` 加 `sm` 参（候选过滤＋preferred 校验） |
| `gateway/plugins/comfy_split/split_gateway.py` | :3711-3715 | T 段调用传 D sm（AR 配方）；无候选炸穿 |
| `gateway/plugins/comfy_split/split_gateway.py` | :3680-3681 | 命中侧 AR 配方 sm 校验判缺降级 |
| `gateway/plugins/comfy_split/split_gateway.py` | :3575-3617 | `cond_cache_store` 加 `sm` 参，写索引行 |
| `gateway/plugins/comfy_split/split_gateway.py` | :3828-3831 | 写入调用点传 T 宿主 sm（AR 配方） |
| `tests/` | — | 新增自测册（夹具：AR 配方 sm 过滤、preferred 校验、缺位不钉死、命中侧判缺、炸穿零提交）；既有册 parity/termdom 滚更 |

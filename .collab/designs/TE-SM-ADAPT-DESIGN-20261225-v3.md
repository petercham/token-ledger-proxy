# 设计 v3：TE 段按 DiT 段 sm 号转换适配（TE-SM-ADAPT）——产物携带 sm 声明＋DiT 消费入口比对关

- 日期：2026-12-25
- 席位：架构席 te-sm-adapt-arch（只读调研＋设计/票体，零施工、零改代码、零投宿主）
- v3 补订正：审计 C-1~C-6（审计报告 `.collab/audit/TE-SM-ADAPT-V2-AUDIT-20261225.md`，20,410 B，总判词「通过放行施工（附 6 枚建议补订正项，非阻塞）」）。本 v3 在 v2 基础上只改 C-1~C-6 六处，余字逐字承接 v2；v1/v2 原件零触。
- 承接：v1 `.collab/design/TE-SM-ADAPT-DESIGN-20261225.md`（27,198 B）与票 `.collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt.md`（9,170 B）**原件零触**；v2 另立文件，覆盖 v1 §三防护点定谳（安置预防单点）与 §四命中侧独立校验定谳。
- 订正裁定（用户原话，逐字）：
  1. 「也就是说 TE 输出的时候必须携带一个 sm 的声明元信息字段」
  2. 「输入 DiT 的时候根据这个元信息和消费它的 DiT 自身的 sm 元信息作比较来决定是否需要执行适配」
- 证据件（已落盘，逐字引用、未重新实测）：`.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`（music3 AR 跨宿主轨迹分叉）＋ `.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`（生图确定性 TE 末位漂移 1/183～1/459）。
- 落点引用纪律：全部文件:行号本轮现读核对（网关仓 `gateway/plugins/comfy_split/` 与宿主 `C:/Work/ComfyUI-cu130/ComfyUI/`）；载体可行性含本轮只读实测（解析既有产物头部＋模拟盖章，零写盘）。

## 〇、v2 形制总览

v1 的两条防线都是「网关内部账」：`_aux_pick` 按 D sm 过滤候选（安置预防）、cond_cache 索引行写 sm（命中侧校验）。**TE 产物本身不携带声明，DiT 消费入口没有比对关**——若安置过滤被绕过（`preferred` 复用臂、命中侧存量条目、未来新调用点），错误架构产物仍可静默进入 D 腿。

v2 按用户裁定改形制为**产物自带声明＋消费入口强制比对**：

1. TE 输出产物（safetensors）头部 `__metadata__` 携带 `te_sm` 声明字段，由**网关在 T→D 搬运环节盖章**（宿主节点无 sm 概念，见 §一.1）。
2. D 腿提交前，网关读产物声明 `te_sm` 与 D 宿主自身 sm（`_host_sm` 同源取数）全等比对：相等直通；不等 → 执行适配（AR_TE：同架构 T 宿主重跑 TE 腿，零 D 腿提交）；声明缺失对 AR_TE fail-closed（见 §二）。
3. 缓存命中路径并入同一比对关：比对关只读产物头部声明，索引行 `sm` 仅观测面（只写不读于比对关），比对关是唯一判定点（见 §三）。
4. §三（v1）宿主过滤**保留**为预防层（双层制），比对关为执行强制层（见 §四）。

保持不变（v1 定谳承接）：`AR_TE_CLASSES` 闭集（MiniMaxMusic3TextEncode、TextEncodeAceStepAudio1.5、YuE2GenerateABC、YuE2GenerateMusic、TextGenerateV2/TextGenerate），判定在 `cond_split_info`；`_host_sm` / `gpus[].sm` 为唯一 sm 来源；无同 sm 候选炸穿零提交；禁动面：scalar_return 闸、shape 判据、AB 回收腿、鉴权两腿、split_switch 语义、cond_cache 毒清单；`cond_fingerprint` 纯函数本体零改。

## 一、元信息载体（定谳：safetensors 头部 `__metadata__`，网关搬运环节盖章）

### 1.1 宿主 `SaveConditioning` 不写 sm——声明只能由网关盖章

现读宿主 `C:/Work/ComfyUI-cu130/ComfyUI/comfy_extras/nodes_cond.py:115-166`：

- `SaveConditioning.execute`（:133-166）经 `safetensors.torch.save_file`（:163-165）落盘，`metadata={"conditioning_options": json.dumps(values)}`——**只写 `conditioning_options` 一键**，无 sm 概念（宿主节点签名仅 `conditioning`＋`filename_prefix`，:126-128）。
- 宿主无 sm 取数面：`SaveConditioning` 不读 GPU 架构、不 join profile。**宿主侧改节点写 sm 不可行**（禁写宿主仓红线二＋节点无 sm 来源）。
- 消费侧 `ConditioningLoader.execute`（:82-112）经 `comfy.utils.load_torch_file(..., return_metadata=True)`（:83）读 `metadata`，只取 `conditioning_options`（:85），**其余 `__metadata__` 键被忽略**——故网关增键 `te_sm` 对 D 宿主消费零扰动（`ConditioningLoader` 不消费未知键，实读 :85-111）。
- 结论：声明由**网关在 T→D 搬运环节盖章**，宿主零改。盖章点＝`run_generic_tsplit` 搬运段 `shutil.copyfile(src, os.path.join(EMBEDS, emb))`（`split_gateway.py:3804-3805`）：`src`（宿主 `output/conditioning/*_00001_.safetensors` 推定名）→ `dst`（`EMBEDS` 当发件，D 腿 `ConditioningLoader` 按名回填，`apply_cond_d` `split_rules.py:1335-1355`）。

### 1.2 载体可行性：只读实测坐实（非假设）

本轮只读实测（解析既有产物 `output/conditioning/facade_cfp_2a89b75336ee5c5e6e48dbae_ts_00001_.safetensors`，56,099,050 B，零写盘）：

- 文件结构：前 8 字节小端 uint64 头长 `hlen=224`；头部 JSON 含 `__metadata__: {"conditioning_options": "{}"}`、`conditioning`（BF16 `[1, 856, 32768]`，`data_offsets: [0, 56098816]`）、`conditioning_scale`。
- 模拟盖章（内存内）：`hdr["__metadata__"]["te_sm"] = "sm120"`，`json.dumps(separators=(",", ":"))` 重序列化 → 新头长 233（+9 字节）；`data_offsets` **逐位不变**——safetensors `data_offsets` 是相对张量段起点（头部之后）的偏移，头长变化只平移张量段绝对位置，不触偏移语义；张量字节段（56,098,818 B）逐位复原（`roundtrip` 校验通过）。
- 盖章算法（施工定形）：读 8 字节头长 → 读头部 JSON → `__metadata__` 增/覆 `te_sm` 键（其余键键值逐字保留；序列化键序/空白可变，JSON 语义不变）→ 紧凑序列化重算头长 → 写回 8 字节头长＋新头部＋原张量段原样拷贝。`data_offsets` 与张量段逐位不变不受键序影响（`data_offsets` 相对张量段起点，与序列化键序/空白无关）。张量段**零重读、零重算**（流式拷贝），盖章失败（头长异常/JSON 解析失败/文件截断）→ 不盖章＋归因行（缺位不猜；AR 配方在比对关 fail-closed 处置，见 §二.3）。
- 读声明算法（比对关）：同结构读 8 字节头长＋头部 JSON → 取 `__metadata__.get("te_sm")`；任何异常 → 声明缺失（None）。

### 1.3 备选载体否决/采纳理由

| 备选 | 定谳 | 理由 |
|---|---|---|
| safetensors 头部 `__metadata__`（采纳） | 采纳 | 随产物文件本体携带（用户裁定「输出的时候必须携带」字面满足）；宿主 `ConditioningLoader` 忽略未知键零扰动；头部重写实测可行（§1.2）；与 `conditioning_options` 同族机制（宿主已用 `__metadata__` 传标量选项，`nodes_cond.py:163-165`）。 |
| sidecar 文件（`*.sm.json`） | 否决 | 产物与声明分离，搬运/缓存复制/收口清理（`cond_src`/`cond_dst` :3944-3948）任一环节漏带即声明丢失；D 宿主只按 `EMBEDS` 名回填 conditioning，sidecar 无消费点。 |
| 仅索引行（v1 §四形制） | 否决（降为观测面） | 索引行是网关缓存账，非产物本身；未命中路（`cfp=None` 时 tag 命名 :3723-3725）无索引行，产物照样进 D 腿——声明不随产物走即不满足裁定。v3 保留索引行 `sm` 仅作观测面（只写不读于比对关，§三），产物盖章为真源。 |
| 仅内存交接（job 字段） | 否决 | 命中侧 `cond_dst` 复制件与未命中路搬运件的交接点分散（:3694、:3805 两处）；缓存保温件跨请求存活，内存声明随 job 终结即失。 |

### 1.4 盖章范围

- **全部 cond 桥产物**（正/负两 ref，`sorted(refs)` 循环 :3790-3810 内每枚 `dst`）一律盖章——声明是产物属性，不按 `ar_te` 分流（确定性 TE 也盖，见 §二.2 比对关对确定性 TE 的处置）。
- 盖章值＝**T 腿实际执行宿主的 sm**（`_aux_pick` 返回行经 `gpu_uuid` join 读数，§二.1 同源），不是 D 段 sm——声明语义＝「此产物由哪个架构的 TE 产出」。T 宿主 sm 缺位 → 不盖章（缺位不猜），比对关按声明缺失处置。
- 盖章时机：`shutil.copyfile` 之后、收口清理之前（:3805 后，:3944 前）；盖章对象＝`EMBEDS` 当发件 `dst`（D 腿实际消费件）。缓存保温件（`CONDCACHE_ROOT` 副本，:3820）从已盖章的 `EMBEDS` 件复制 → 保温件自带声明，命中侧复制（:3694）后声明随件到达 `cond_dst`，比对关可直接读当发件头部（§三）。
- 盖章失败不炸穿：盖章是声明附加动作，失败 → 声明缺失 → AR 配方比对关 fail-closed（重跑/炸穿，§二.3），确定性 TE 直通（§二.2）。

## 二、DiT 消费入口比对关（定谳：D 腿 `_submit` 之前，声明 vs D 宿主 sm）

### 2.1 比对关落点与时序

`run_generic_tsplit` D 腿段：`apply_a`（:3839）→ `apply_cond_d`（:3840）→ scalar_return 锚点③（:3841-3855）→ `rewrite_arch_suffix`（:3858）→ `_gauge_pre` / `_pre_submit_calibrate`（:3870-3871）→ `_submit(dit_url, dg)`（:3875-3877）。

**比对关插在 `rewrite_arch_suffix`（:3858）之后、`_gauge_pre`（:3870）之前**——理由：(a) `apply_cond_d` 已定 `emb_names`（当发件文件名），`cond_dst` 清单已完整（命中/未命中两路汇合点）；(b) 比对关触发适配重跑时须在 D 段校准/提交之前，零 D 腿提交（校准的 `_free` 回收动作亦不触发）；(c) `rewrite_arch_suffix` 只改 D 图 class_type 后缀，与声明比对正交。

比对关输入：

- 声明侧：逐枚 `cond_dst` 当发件读 `__metadata__.te_sm`（§1.2 读算法）。任一枚缺失/读异常 → 声明缺失（§二.3）。
- D 宿主侧：`_host_sm((lane or {}).get("host"))`（:2253-2264，与 :3858 同源调用）。D sm 缺位 → 比对关不触发（缺位不猜，归因行 `[gateway] te-sm-adapt compare skip: D host sm unknown`），直通——与 v1 §三.3 缺位口径同构。
- 比对规则：**全部 ref 声明须全等 D sm**（正/负两枚任一不等 → 适配触发；负 conditioning 经 `ConditioningZeroOut` 抹零虽数值平凡相等，但声明语义仍按产物架构判定，不做特判）。

### 2.2 确定性 TE 处置（定谳：走比对关，比对不等直通零适配）

- **确定性 TE（非 `ar_te`）也盖章、也走比对关**（声明是产物属性，§1.4 不分流），但**比对不等 → 直通消费，不触发适配**。
- 理由：生图案实测漂移量级 max 0.85 / mean 0.0016，约 music3 的 1/183～1/459，属确定性前向跨架构浮点末位漂移（IMAGE-TE-RESIDUAL-COMPARE 结论）——无轨迹分叉、无停步帧发散，D 段消费无语义错误（证据件 §5.2 对照）。对确定性 TE 做 sm 钉定/重跑只增加延迟与炸穿面，无正确性收益（v1 §一.2 已定「确定性前向 TE 无需适配」）。
- 归因面：确定性 TE 比对不等 → 一行归因 `[gateway] te-sm-adapt compare drift: declared te_sm=<x> != D sm=<y> (deterministic TE, passthrough)`，不改变执行。比对关对确定性 TE 的唯一作用是观测（漂移归因入行），不做拦截。
- 反面校验：若未来实测证明某确定性 TE 类漂移量级跃升至轨迹级（shape 发散/停步帧不等），须扩 `AR_TE_CLASSES` 闭集另票——本设计不预设。

### 2.3 AR_TE 比对不等动作（定谳：适配＝同架构 T 宿主重跑 TE 腿，上限 1 次）

- **适配动作**：AR_TE 产物无数值变换路径——离散采样轨迹不可换算（证据件 TE-LEG §6 结论 1：停步帧与逐元素内容均发散，c0 分叉后 RVQ depth＋KV cache 连锁分叉）。适配唯一形态＝**在 D sm 同架构的 T 宿主上重跑 TE 腿**，产出新声明全等 D sm 的产物，再进 D 腿。
- **重跑时序**（零 D 腿提交）：比对关触发 → 清理当前 `cond_dst` 当发件（具名点删，沿 :3702-3709 判缺清理形制；`cond_src`（output 落盘件）沿现码不删——重跑段体预清理腿（:3751-3759）按推定名点删覆盖，清理后 `cond_src` 重置为空清单，与 `cond_dst` 同形制）→ 以 `sm=D sm` 调 `_aux_pick("T")`（§四 预防层同参）取同架构 T 宿主 → 重跑 T 腿提交/等待/搬运/盖章（复用未命中路 :3726-3810 段体）→ 回到比对关复读声明（应全等）→ 通过后进 `_gauge_pre` / D 腿。
- **重跑次数上限 1 次**：重跑后声明仍不等（仅可能 T 宿主 sm 读数与盖章值不一致的档案异常，或重跑时 D sm 读数漂移）→ 炸穿（`raise`，零 D 腿提交）。重跑时无同 sm 候选（`_aux_pick` 超时 `RuntimeError`）→ 炸穿（v1 §五定谳承接：已知 D sm 且无同 sm 候选，零提交，不落 `run_generic_ab` / `run_passthrough`）。
- **重跑与 scalar_return 的关系**：重跑走未命中路锚点①②（探针注入＋读标量，:3729-3775），`scalar_rewrites` 以重跑读数为准（覆盖命中侧旧值）；命中侧触发适配时先丢弃命中侧 `scalar_rewrites`（:3688-3689 归一结果作废），重跑后锚点③改写用新读数。`cache_hit` 置 False 后续流按未命中路。施工须在比对关适配分支显式重置 `cache_hit` / `scalar_rewrites` / `cond_dst` / `cond_src` / `emb_names`（与 :3709 判缺降级同形制）。
- **声明缺失（AR_TE）fail-closed**：比对关读声明缺失（存量未盖章产物、盖章失败、非网关搬运产物）→ **先重跑 1 次**（同 §二.3 重跑路径，`sm=D sm`），重跑后仍缺失 → 炸穿。理由：缺失≠不等——存量条目无声明是档案事实而非安置失败，先给一次重跑机会（重跑产物必然盖章）；重跑后仍缺失说明盖章链断裂（T 宿主 sm 缺位），继续消费即无声明消费，fail-closed 炸穿。确定性 TE 声明缺失 → 零触直通（§二.2）。

### 2.4 比对关与 §四 预防层的关系（定谳：双层制）

见 §四。

## 三、缓存命中路径并入比对关（定谳：比对关只读头部声明，索引行 sm 仅观测面）

- v1 §四的「命中侧索引行 sm 校验判缺降级」不落地（现码无该校验，实为 v1 设计定谳未施工），sm 校验统一并入比对关：命中侧 `cond_cache_lookup`（:3526-3550）命中后复制保温件到 `cond_dst`（:3694），比对关**只读 `cond_dst` 当发件头部 `te_sm`**（保温件自带声明，§1.4）。**索引行 `sm` 只写不读于比对关**：只作观测面（写索引行供事后对账/漂移观测），不参与比对判定；**头部声明缺失时一律按 §二.3 声明缺失处置（AR_TE 先重跑 1 次、仍缺失炸穿；确定性 TE 直通），不得用索引行 `sm` 充数放行**——索引行 `sm` 与头部声明冲突时无补位语义（头部为唯一真源，索引行仅观测）。
- **判缺降级形制保留，但重新定性**：命中侧键集不合（:3681）与复制半途中断（:3701-3709）仍判缺降级——这是搬运完整性判据，与 sm 比对正交。sm 不合不再单独判缺降级，而是进入比对关触发适配重跑（§二.3）——即「降级＝比对关触发重跑的特化」被否决，二者并存但分工：**搬运完整性判缺（降级重跑 T 腿，无 sm 约束）** vs **sm 比对不等（适配重跑 T 腿，带 `sm=D sm` 约束，上限 1 次）**。v1 §四.2-2 的「命中侧 sm 不合判缺降级」改判为「命中侧 sm 不合 → 比对关适配重跑」，理由：判缺降级重跑不带 sm 约束可能再次选到异架构 T 宿主（预防层过滤在命中侧不生效），适配重跑必须带约束。
- `cond_fingerprint` 纯函数本体零改（v1 定谳保持）；`cond_cache_store` 的 `sm` 参保留写入，且**与盖章同口径不分流**：索引行 `sm` 全部 ref（正/负）一律写、全部配方（`ar_te` 与确定性 TE）一律写，值与对应产物头部声明 `te_sm` 同源同值（同一 T 腿实际执行宿主 sm，§1.4 盖章值）——写入侧不按 `ar_te` 分流（分流理由：索引行 `sm` 为观测面，确定性 TE 的观测价值与 `ar_te` 相同；分流只会让确定性 TE 的索引行缺位、观测面不一致）。

## 四、§三 宿主过滤的去留（定谳：保留，双层制）

- **保留 `_aux_pick` sm 过滤（预防层）＋比对关（执行强制层）双层**。理由：
  1. 预防层降重跑率：未命中路 T 段 `_aux_pick("T", sm=D sm)`（v1 §三.2-3）让首次安置即同架构，比对关在正常拓扑下零触发（同 sm 直通实测线）。若只留比对关，首次安置按注册序取首个存活 T 宿主（现行拓扑 D=sm89、T=sm120），AR 配方每次必触发适配重跑——T 腿（music3 实测 21～52 s）翻倍延迟，且重跑路径的标量重读/缓存写入复杂度全部常态化。
  2. 强制层兜底预防层漏网：`preferred` 复用臂、命中侧存量条目、未来新 `_aux_pick` 调用点、profile 热刷新漂移——预防层是选择策略，比对关是消费入口的硬闸（用户裁定 2 的字面落点）。只留预防层等于把正确性押在「所有选择点都记得传 sm」上，比对关独立于选择点。
  3. 成本评估：双层新增成本仅比对关读头（每 ref 一次 8 字节＋头部 JSON 解析，微秒级）与盖章（头部重写＋张量段流式拷贝，56 MB 级文件约百毫秒级）；预防层零新增成本（`_aux_pick` 参扩展）。重跑代价（T 腿全量）只在预防层漏网时付出，远低于常态化重跑。
- v1 §三.2 四处落点与 §五炸穿定谳**保持**（`_aux_candidates`/`_aux_pick` sm 参、T 段调用点传 D sm、sm 缺位不钉死、AR 配方无同 sm 候选炸穿零提交）。

## 五、落点清单（v2 形制重算，全部现读核对）

| 文件 | 行号 | 改动 |
|---|---|---|
| `gateway/plugins/comfy_split/split_rules.py` | :111 邻域 | 新增 `AR_TE_CLASSES` 常量（v1 承接） |
| `gateway/plugins/comfy_split/split_rules.py` | :1007-1083 | `cond_split_info` 返回 `cond` 增 `ar_te` 字段（v1 承接） |
| `gateway/plugins/comfy_split/split_rules.py` | :1086-1103 | `cond_stale` 对拍含 `ar_te`（v1 承接） |
| `gateway/plugins/comfy_split/split_gateway.py` | :2226-2250 | `_aux_candidates` / `_aux_pick` 加 `sm` 参（v1 承接，预防层） |
| `gateway/plugins/comfy_split/split_gateway.py` | :3711-3715 | T 段调用传 D sm（仅 ar_te）；无候选炸穿（v1 承接） |
| `gateway/plugins/comfy_split/split_gateway.py` | :3575-3617 | `cond_cache_store` 加 `sm` 参，写索引行（v1 承接；只写不读于比对关，观测面） |
| `gateway/plugins/comfy_split/split_gateway.py` | :3828-3831 | 写入调用点传 T 宿主 sm（全部配方一律传，与盖章同口径不分流） |
| `gateway/plugins/comfy_split/split_gateway.py` | **新增**（:3805 后） | `_stamp_te_sm(dst, sm)`：头部 `__metadata__` 增 `te_sm` 键（§1.2 算法）；搬运循环每枚 `dst` 盖章（§1.4） |
| `gateway/plugins/comfy_split/split_gateway.py` | **新增** | `_read_te_sm(path)`：读头部 `__metadata__.te_sm`，异常 → None（§1.2 读算法） |
| `gateway/plugins/comfy_split/split_gateway.py` | **新增**（:3858 与 :3870 之间） | `_te_sm_compare_gate(...)` 比对关：读 `cond_dst` 声明 vs `_host_sm(D)`；确定性 TE 不等直通＋归因行；AR_TE 不等/缺失 → 适配重跑 1 次（§二.3），复读仍不等/缺失 → 炸穿 |
| `gateway/plugins/comfy_split/split_gateway.py` | :3680-3709 | 命中侧：v1 §四.2-2 命中侧独立 sm 校验定谳不落地，并入比对关（现码无该校验，零移除动作）；键集不合/复制中断判缺降级保留（搬运完整性） |
| `tests/` | — | 新增自测册 `tests/selftest_te_sm_adapt_v2.py`（§六 验收线）；既有册 parity/termdom/media_profile/scalar_return 滚更 |

## 六、验收线（v2 形制）

### 6.1 判据/载体验收（自测册 `tests/selftest_te_sm_adapt_v2.py`）

1. **盖章实测可读**：夹具 safetensors（小型合成张量）经 `_stamp_te_sm` 后 `_read_te_sm` 读回全等；张量字节段逐位不变（盖章前后张量段字节全等）；`__metadata__` 其余键（`conditioning_options`）键值逐字保留（序列化键序/空白可变，JSON 语义不变）；头长重算正确（8 字节小端）。
2. **读声明缺失**：未盖章文件 → None；头部截断/JSON 坏形 → None（不 raise）。
3. **比对关直通**：声明全等 D sm → 零重跑、零 `_submit` 追加（断言 T 腿提交次数 1）。
4. **比对不等触发适配重跑实测**：AR_TE 配方声明 ≠ D sm → 触发适配重跑（`sm=D sm` 的 `_aux_pick` 调用断言）→ 重跑产物声明全等 → D 腿提交；断言 D 腿提交前零提交（比对关在 `_submit` 之前）。
5. **炸穿实测**：适配重跑后声明仍不等/缺失 → `raise`，零 D 腿提交、零 `run_generic_ab`；无同 sm 候选 → `raise`（v1 §三.1-7 承接）。
6. **确定性 TE 处置**：非 ar_te 配方声明 ≠ D sm → 直通（零重跑）＋归因行；声明缺失 → 零触直通。
7. **AR_TE 声明缺失**：先重跑 1 次；重跑后仍缺失 → 炸穿。
8. **缓存命中并入比对关**：命中侧保温件声明 ≠ D sm → 比对关适配重跑（非独立判缺降级）；比对关只读头部声明（索引行 `sm` 全等头部缺失时不放行，仍按 §二.3 先重跑 1 次）；命中侧触发适配重跑且重跑成功后，索引行 `sm` 须覆写为重跑实际宿主 sm 且保温件头部声明全等（重跑失败炸穿时索引行零覆写）；索引行 `sm` 全部配方一律写（不分流）。
9. **预防层回归**：v1 §三.1 夹具 1-5（闭集命中、cond_stale 自愈、sm 过滤、preferred 校验、缺位不钉死）全量复跑零红。

### 6.2 既有册滚更

- `tests/selftest_comfy_split_parity.py`：`split_rules.py` / `split_gateway.py` PINNED 钉现算滚更（`git blob sha1` LF 归一）；P0 目录闭集随新增自测册按既有形制滚更。
- `tests/selftest_termdom_rename.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`：全量复跑零红。

### 6.3 真机验收（验证席另票，施工票不含投宿主）

- **声明字段在产物上实测可读**：同 sm 拓扑 music3 分段后，`EMBEDS` 当发件（或缓存保温件）头部 `__metadata__.te_sm` 与 T 宿主 sm 全等（只读解析取证）。
- **比对不等触发适配重跑实测**：现行拓扑（D=1101 sm89、T=2001 sm120）下 music3 分段 → 预防层无同 sm 候选炸穿（v1 §五承接）；或构造预防层漏网场景（命中侧存量异 sm 保温件）→ 比对关适配重跑取证（legs 含重跑 T 腿、D 腿提交在重跑之后）。
- **同 sm 直通零重跑实测**：D 与 T 同 sm 组合下 music3 分段 `legs` 含 `("T", <同 sm 宿主>)`、T 腿提交次数 1、D 腿提交在 T 腿之后、产物声明全等。

## 七、风险面

1. **盖章/读声明的 safetensors 变体**：实测基于宿主 `safetensors.torch.save_file` 产物（头长 224）；若未来宿主版本改写头部形制（键序/序列化分隔符），盖章算法只增 `__metadata__` 键、不依赖键序，读声明只取 `__metadata__.te_sm`——对序列化细节免疫。头部过大（`HeaderTooLarge` 阈值）时盖章失败 → 声明缺失处置（§二.3），不炸任务面之外。
2. **重跑路径与标量回传的耦合**：适配重跑须重置 `scalar_rewrites` / `cache_hit` / `cond_dst`（§二.3），漏重置则锚点③用命中侧旧标量改写 D 图——施工自测夹具 4/8 须断言重跑后锚点③读数来自重跑。
3. **双层等待叠加延迟**：预防层 `_aux_pick` 等待 120 s 上限与适配重跑 `_aux_pick` 再等 120 s 上限，极端无候选场景单任务最坏 240 s 才炸穿（v1 风险 5 承接）。施工不改上限（改上限另票）。
4. **闭集白名单残留**（v1 风险 1 承接）：上游新增 AR 采样 TE 类未入闭集 → 不走比对关拦截（确定性处置直通）。
5. **H3 腿零触**（v1 风险 7 承接）：`_run_h3_three_leg` 的 `_aux_pick("T")`（:3967）与 T 产物搬运（:4031）不在 v2 射程；H3 模板 TE 为确定性前向（Qwen3-VL 系），换 AR 类 TE 时另票。

## 八、前置票

- **无前置票**：载体（safetensors 头部 `__metadata__`）已实测可行，盖章/比对关均在网关仓内可施工；sm 登记源已在岗（v1 §八承接）。
- 验收拓扑前置（D/T 同 sm 宿主组合）属部署/验证席动作，列入票 v2 §五部署硬门，不并入施工票代码面。

## 九、与 v1 的差异清单

| 维度 | v1 | v2 |
|---|---|---|
| 防护点 | 安置预防（`_aux_pick` sm 过滤）＋命中侧独立索引校验 | 产物携带 `te_sm` 声明＋DiT 消费入口比对关（强制）＋安置预防（保留，降重跑率） |
| TE 产物 | 不携带声明 | safetensors 头部 `__metadata__.te_sm`，网关搬运环节盖章（宿主零改） |
| DiT 消费入口 | 无比对关（D 腿 `_submit` 前零检查） | 比对关插在 `rewrite_arch_suffix`（:3858）与 `_gauge_pre`（:3870）之间 |
| 比对不等动作 | （无） | AR_TE：同架构 T 宿主重跑 TE 腿，上限 1 次，零 D 腿提交；确定性 TE：直通＋归因行 |
| 声明缺失 | （无） | AR_TE：先重跑 1 次，仍缺失炸穿；确定性 TE：零触直通 |
| 缓存命中 sm 校验 | 独立判缺降级 | 并入比对关；比对关只读头部声明，索引行 `sm` 仅观测面（只写不读） |
| §三 宿主过滤 | 主防线 | 保留为预防层（双层制，§四 理由） |
| 盖章范围 | （无） | 全部 cond 桥产物（正/负）一律盖章，不按 ar_te 分流 |
| 验收线 | sm 过滤/炸穿夹具 | 声明实测可读、比对不等适配重跑、同 sm 直通零重跑 |

保持不变：`AR_TE_CLASSES` 闭集与判定位置、`_host_sm`/`gpus[].sm` 唯一来源、无同 sm 候选炸穿零提交、禁动面（scalar_return 闸、shape 判据、AB 回收腿、鉴权两腿、split_switch 语义、cond_cache 毒清单）、`cond_fingerprint` 纯函数零改。

## 十、v3 补订正差异清单（审计 C-1~C-6，v2 → v3 只改下列 6 处）

| 编号 | 位置 | v2 现行 | v3 订正 |
|---|---|---|---|
| C-1 | §三 末行；§五 :3575-3617 / :3828-3831 | 索引行 `sm` 写入是否分流未明示 | 明示：与盖章同口径全部 ref 一律写、全部配方一律写（不分流），值与头部声明 `te_sm` 同源同值 |
| C-2 | §1.2 盖章算法；§六.1-1 | 「其余键逐字保留」 | 改为「其余键键值逐字保留（序列化键序/空白可变，JSON 语义不变）」，并注明 `data_offsets` 与张量段逐位不变不受键序影响 |
| C-3 | §二.3 重跑时序 | `cond_src` 处置未明示 | 明示：重跑只删 `cond_dst` 当发件，`cond_src` 沿现码不删（预清理腿 :3751-3759 按推定名点删覆盖），清理后 `cond_src` 重置为空清单；重置枚举补 `cond_src` |
| C-4 | §六.1-8 | 命中侧适配重跑后索引行 `sm` 覆写未列断言 | 补断言：重跑成功后索引行 `sm` 覆写为重跑实际宿主 sm 且保温件头部声明全等；重跑失败炸穿时索引行零覆写 |
| C-5 | §〇-3、§1.3、§三、§五、§九 | 索引行 `sm` 为「次级读数来源 / 头部缺失时补位」 | 采审计席倾向：比对关只读头部声明，索引行 `sm` 仅观测面（只写不读于比对关）；头部缺失一律按 §二.3 先重跑 1 次，不得用索引行 `sm` 充数放行 |
| C-6 | §三 首行；§五 :3680-3709 | 「v1 独立 sm 校验退役」措辞 | 改为「v1 §四.2-2 命中侧独立 sm 校验定谳不落地，并入比对关（现码无该校验，零移除动作）」 |

除上表 6 处与文件头「v3 补订正」注记外，v3 余字逐字承接 v2。

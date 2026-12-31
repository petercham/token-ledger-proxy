# 设计：TE-SM-ADAPT 去拦恢复正常分段（TE-SM-ADAPT-UNBLOCK）

- 日期：2026-12-26
- 席位：架构席 te-sm-unblock-arch（纯设计＋施工票起草；零改代码、零提交请求、零重启/杀进程、零 git 操作）
- 前驱：TE-SM-ADAPT v3 设计 `.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md`（28,074 B，md5 `4b132494c3437df7bd91dd4ec139257e`，入链 `fa7227b`）＋ 票 `.collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt-v3.md`（原件零触）。
- 归因件：`.collab/evidence/A5-T-DECLARE-TIMEOUT-ATTRIBUTION-20261226.md`（18,984 B，md5 `31824537b42439bce160c54c807f635e`，本轮现读复算一致）。
- 三路证据：`.collab/evidence/TE-SM-THREEWAY-COMPARE-20261226.md`（三臂同图，seed 314159；臂 3 分段 `e3d698ec045248f28e0876d499df32d9` 零腿下发）。
- 落点纪律：全部文件:行号为 2026-12-26 现读核对（工作树 HEAD `fa7227b` + VRAM 退役脏面在岗；脏面对声明/比对/命中锚点 grep 0 命中，见归因 §3.3）。任务给定的行号锚点与现读全数对上，仅勘误一处（§一 注）。

## 〇、纲领：去拦定案（用户裁定，逐字）

1. 「是啊，我说的是应该做转换适配，没说不让跑啊」
2. 「就按以前的正常分段跑啊，根本不需要拦啊」
3. 补充裁定 09:54：**「做了适配跑的理论上和单卡执行结果更一致，没有适配也没说不可以跑啊」**

三句优先级相同，构成本设计全部去拦形制的纲领：

- **适配是产物/声明层面的事，拦是执行层面的事，二者分开处理。** 适配＝TE 产物携带 `te_sm` 声明、DiT 消费入口可观测比对（一致性改进、best-effort 加分项）；拦＝炸穿（`raise`）、拒发、等待 120 s、适配重跑、sm 钉定——**一律不得发生**。
- 适配做不到/没做（声明缺失、比对不等、盖章失败、任何 sm 观测面异常）**照样跑**：正常分段 T=2001 / D=1101 / V=3001 直接下发，命中侧直投、未命中侧按注册序取首个存活 T 宿主。**任何 sm 不等都不许炸穿、不许拒发、不许等待 120 s。**
- 「做了适配理论上与单卡执行更一致」＝加分项陈述，不是执行前置条件。凡把「适配」写成执行前置（重跑、钉定、等待、fail-closed）的表述，在本设计中一律改成观测/归因行。
- 验收只验「分段跑通＋命中直投＋产物」，不验「适配生效」。

**与 v3 的关系：v3 的「双层制」（预防层 sm 钉定＋比对关 fail-closed/适配重跑）整段退役；v3 的「产物携带声明」本身（盖章/读声明/索引行 sm 观测面）去留列裁定点 Q1（§三），不替用户拍板。** 去拦形制中不依赖该裁定点的部分（§二 T 安置恢复注册序、§二.2 比对关禁重跑/禁炸穿）按用户裁定直接定案。

## 一、现状链（现读复核，归因 §一 十环压缩）

| 环 | 锚点（现读） | 行为 |
|---|---|---|
| 派发 | `run_split` :2268 起（现读 2268；任务给 :35-39 系旧口径） | 配方带 `cond` → `run_generic_tsplit` |
| 指纹 | `run_generic_tsplit` :3822-3834 | `cond_cache_switch_face()` True → `cond_fingerprint(g, cond)` → `cond_cache_lookup(cfp)`；`_te_sm_rerun=True` 时跳过 lookup（:3833-3834） |
| 命中 | `cond_cache_lookup` :3549-3551 | keys 落盘件全 `isfile` → 命中、锁内刷新 `ent["ts"]`。2a89 条目本轮 ts=1798240282=submit ts，命中已实证 |
| 命中消费 | :3835-3854 | 键集与 `refs` 同集 → 复制保温件至 `EMBEDS` → `cache_hit=True`；`_scalar_return` 锚点③取缓存 `scalars={"15.seconds": 31.28}` 归一改写 |
| 初次安置跳过 | :3871 `if not cache_hit:` | 命中时跳过全部 `_aux_pick("T")`——VERIFY8 形制 legs=[["D",1101],["B",3001]]、lat_s=4.0 的来源 |
| **拦一：sm 钉定** | :3869-3884 | `_ar_te` → `_d_sm=_host_sm(lane.host)`（1101 → `gpu_uuid` join → **sm89**）→ `_aux_pick("T", sm="sm89")` |
| **拦一候选恒空** | `_aux_candidates` :2218-2226（现读 2218-2226，任务给 :2218-2226 ✓） | `_aux_declares(h,"T")`（:2198-2202，非 D 声明且含 "T"）∪ `_host_row_sm(h)==sm`。全档案唯一 T 声明行 2001（`services=["T"]`，现读档案确认），`gpu_uuid` join → sm120 ≠ sm89 → **候选集恒空**（静态档案决定，与时点无关） |
| **拦一炸穿** | `_aux_pick` :2229-2251（现读 2229-2251） | 每 0.5 s（`_LANE_PROBE_S`）`_profile_refresh()`＋候选扫描＋`_lane_alive`（TCP 0.35 s）全空 → `deadline=now+_AUX_WAIT_TIMEOUT_S`（`GATEWAY_AUX_WAIT_TIMEOUT_S` 缺省 120，:2187-2195）到期 → `raise RuntimeError("no alive auxiliary host declaring T within 120s")` |
| **拦一冒泡** | :3885-3891 | `_ar_te`/`_te_sm_rerun` 在位 → `raise`（不落 `run_generic_ab` 兜底）→ worker `except Exception` 硬失败 → `submit_rejected`、close `error, lat_s=120.3, legs=[]` |
| **拦二：比对关** | `_te_sm_compare_gate` :3732-3774；调用 :4064-4068 | D 腿 `_submit` 前读全部 `cond_dst` 头部 `__metadata__.te_sm`（`_read_te_sm` :3646）vs D sm。2a89 保温件写入于 fa7227b 装载前（VERIFY7 15:23），头部无 `te_sm` → `_te_sm_declared_ok` False → `ar_te=True`（闭包含 `MiniMaxMusic3TextEncode` ∈ `AR_TE_CLASSES`，`split_rules.py` :136-140）→ 删当发件、递归 `run_generic_tsplit(..., _te_sm_rerun=True)`（:3773） |
| **拦二跳命中** | :3833-3834 | 重跑跳过命中侧 lookup → `cache_hit=False` → 落入拦一（sm 钉定安置）→ 恒空 → 120 s 炸穿 |
| 盖章 | `_stamp_te_sm` :3672-3714；调用 :4003-4007 | 搬运循环每枚 `dst` 盖章，值＝T 实际执行宿主 sm（`_host_row_sm(aux)` :3894）；异常不 raise、只归因行 |
| 搬运缺位/复制失败 | :3978-3999 | `_te_sm_rerun`/`_ar_te` 在位 → `raise RuntimeError("te-sm-adapt T leg bridge missing/copy failed")`；非 ar_te → `run_generic_ab` 兜底 |
| T submit/wait RuntimeError | :3962-3969 | `_te_sm_rerun`/`_ar_te` 在位 → `raise`；非 ar_te → `run_generic_ab` 兜底 |

**勘误**：任务给定 `run_split` :35-39 与归因 §一 环 1 行号为旧口径，现读 `def run_split` 在 :2268；其余全部锚点（`_aux_candidates` :2218-2226、`_aux_pick` :2229-2251、`_aux_declares` :2198-2202、`_host_row_sm` :2205-2215、`_host_sm` :2254-2265、`_te_sm_compare_gate` :3732-3774、`_read_te_sm` :3646、`_stamp_te_sm` :3672、比对关调用 :4064-4068、重跑跳命中 :3822-3834、T 安置 :3869-3884、炸穿 :3885-3891、命中 `cond_cache_lookup` :3549-3551、初次安置跳过 :3871、搬运 :3973-4007、T 异常臂 :3962-3969）与现读逐一对上。`AR_TE_CLASSES` :136-140（闭集六枚，现读确认：MiniMaxMusic3TextEncode、TextEncodeAceStepAudio1.5、YuE2GenerateABC、YuE2GenerateMusic、TextGenerateV2、TextGenerate）；`cond_split_info` ar_te 判定 :1093-1101、`cond_stale` 对拍 :1121-1123；`cond_cache_store` sm 参 :3576 起、写索引行观测面 :3615-3621 邻域；`_aux_pick` 其余调用点 :2375（V）、:4177（H3 T，无 sm）、:4286（V preferred）——均无 sm 钉定，零触。

**拓扑事实（现读档案 `data/gateway_profile.json`，零改）**：hosts 数组顺序 D（1101，`services=["D"]`，gpu_uuid→RTX 4090 **sm89**）、T（2001，`services=["T"]`，gpu_uuid→RTX PRO 5000 **sm120**）、V（3001，`services=["V"]`，同 sm120 卡）。**注册序取首个存活 T 宿主即 2001——这正是去拦后 T 安置恢复的行为。**

## 二、去拦形制（定案，按用户裁定直接落）

### 2.1 T 安置恢复注册序——`_aux_pick("T", sm=...)` 钉定退役

- **落点 A（:3869-3884 T 安置段）**：删 `_ar_te`/`_rerun_sm`/`_d_sm` 计算与 `sm=_d_sm` 分支；`if not cache_hit:` 内统一 `aux = _aux_pick("T")`（无 `preferred`、无 `sm`），即恢复 fa7227b 之前、`_aux_pick` 的现行语义：注册序（`_HOSTS` 档案数组顺序）扫描首个 `_aux_declares(h,"T")` 且 `_lane_alive` 者。现行拓扑即 2001。
- **落点 B（:3885-3891 炸穿臂）**：`_ar_te`/`_te_sm_rerun` 条件分支整段退役；`except RuntimeError` 恢复统一兜底 `return run_generic_ab(job, recipe, lane)`（T 宿主无存活声明行＝三段表达对该宿主不可成立，与 fa7227b 前同形；注意：无存活 T 宿主的 `_aux_pick` 120 s 等待本身属既有 aux-wait 任务语义 J-23，不在本票射程——本票只退役 sm 过滤造成的「恒空」假死等，真实无宿主的等待/炸穿语义零触，见 §五）。
- **落点 C（:3962-3969、:3978-3999 T submit/wait 与搬运异常臂）**：`_te_sm_rerun`/`_ar_te` 的 `raise` 分支整段退役，统一恢复 `run_generic_ab` 两腿兜底（搬运缺位/复制失败同理）。理由：搬运/提交失败是桥表达性问题、非 sm 问题，fa7227b 前的兜底形制（「TE 重做在兜底图内，语义安全」）恢复即满足「不拦」纲领。
- **`_te_sm_rerun` 参数（:3777 定义、:3833-3834 命中跳过、:3870/3874/3888-3889/3967/3981/3996/4066 等全处）**：随比对关退役整段删除（见 §2.2）。函数签名恢复 `run_generic_tsplit(job, recipe, lane=None)`。`_TE_SM_RERUN_DONE` 哨兵（:3727）同删。
- **`_aux_candidates` / `_aux_pick` 的 `sm` 参（:2218-2251）与 `_host_row_sm`（:2205-2215）**：**保留函数签名与 sm 参本体，零改**。理由：去拦只要求「T 安置不再传 sm」，不要求删参——`sm=None` 现行语义即零过滤注册序扫描（现读 :2223-2224/:2236），保留 `sm` 参使 `_aux_pick` 的能力面不收窄、既有夹具 9g/9j 零改动；`_host_row_sm` 仍被 `_t_host_sm` 盖章值取数（:3894）与 `sm` 参过滤（:2226/:2242）消费。施工验收须 grep 证明：`split_gateway.py` 内 `_aux_pick(` 调用点全部零 `sm=` 实参（:2375/:3884/:4177/:4286 现读已零 sm，:3882 是唯一带 sm 调用点，落点 A 删后归零）。
- `_host_sm`（:2254-2265）零改：仍被 `rewrite_arch_suffix`（:4059）与 D 段 `apply` 链消费；本票不触。

### 2.2 比对关禁重跑、禁炸穿——改观测行或整段退役（裁定点 Q1 二选一，见 §三）

比对关现有三个执行动作全部退役：① ar_te 不等/缺失 → 适配重跑 1 次（:3758-3774）；② 重跑复读仍不等/缺失 → `raise`（:3758-3761）；③ 重跑无同 sm 候选 → 冒泡炸穿（:3743-3744 注释定谳）。**定案：比对关不得重跑、不得炸穿、不得等待、不得删当发件、不得影响 D 腿提交时序。** 落点 :4064-4068 调用点与 `_te_sm_compare_gate` 函数体二选一处理，取决于 Q1 裁定：

- **Q1-甲（保留纯观测面）**：`_te_sm_compare_gate` 改形为观测函数（建议改名 `_te_sm_observe`，施工席按本票 §三-甲 落）：读 `cond_dst` 声明 vs `_host_sm(lane.host)` 后**只落一行归因**，永不 `raise`、永不递归、永不删件。归因形制分三支（与现行归因行同族措辞）：全等 → `[gateway] te-sm-adapt observe: declared te_sm=<x> == D sm=<y> (ar_te=<bool>)`；不等 → `... observe drift: declared te_sm=<x> != D sm=<y> (ar_te=<bool>, passthrough)`（现行 :3752-3756 确定性 TE 漂移行扩为全部配方）；缺失/读异常 → `... observe missing: declared te_sm=None vs D sm=<y> (ar_te=<bool>, passthrough)`；D sm 缺位 → 现行 :3746-3749 `compare skip` 行保留（措辞可改 `observe skip`）。`_te_sm_declared_ok`（:3716-3724）保留为观测判据 helper（零执行副作用）。`allow_rerun` 参删除。调用点 :4064-4068 改为观测调用、哨兵判断 :4067-4068 删除。
- **Q1-乙（整段退役）**：`_te_sm_compare_gate`、`_te_sm_declared_ok`、`_TE_SM_RERUN_DONE` 三件整段删除，调用点 :4060-4068（含注释）整段删除；D 段从 `rewrite_arch_suffix`（:4059）直接续行 `_gauge_pre`（:4080）。`_read_te_sm`（:3646-3669）与 `_stamp_te_sm`（:3672-3714）去留与 Q1-乙 是否捆绑列 Q1 次级裁定（见 §三）——乙不必然捆绑退役盖章，盖章纯观测的利害单列。

**两种形制均须满足的硬约束（施工验收机械判点）**：`run_generic_tsplit` 内零 `run_generic_tsplit(` 递归调用；零 `_te_sm_rerun` 标识符；`_te_sm_compare_gate` 函数（若保留甲形）内零 `raise`、零 `run_generic_tsplit(`、零 `os.remove(`；D 腿 `_submit`（:4086）在 `rewrite_arch_suffix` 后直达，观测调用不得位于 `_gauge_pre` 之前阻塞路径（甲形观测调用为同步读头，微秒级，保留在 :4064 现位不影响时序；乙形直接删）。

### 2.3 命中侧恢复（定案）

- 命中侧（`cond_cache_lookup` 命中、键集合、复制完好）**直投**：`cache_hit=True` → 跳过 T 安置（:3871 现行）→ D 腿 `_submit` → B 腿，legs=[["D",1101],["B",3001]]、T 腿零提交。比对关（甲形观测/乙形删除）均不干预命中侧。
- **存量无盖章条目 `2a89b75336ee5c5e6e48dbae`（`scalars={"15.seconds": 31.28}`）在新形制下直投命中**：其无 `te_sm` 盖章不再触发任何处置（甲形只落一条 `observe missing` 归因行；乙形零触）。T 腿零提交，恢复 VERIFY8 形制（lat_s≈4.0 量级以真机 A-5 复跑复核，设计不预设数值）。`cond_cache_lookup` 命中刷新 `ent["ts"]`（:3549）与 `_scalar_return` 锚点③取缓存 scalars 归一（:3836-3843）行为零改。
- **不需要一次性清盘/重盖章**：清盘只会使命中侧退化为未命中路（T 腿实投 2001、lat_s 上升），与「命中直投」判据相悖；重盖章无执行收益（甲形观测读数非执行判据、乙形无读点）。**明确答案：零清盘、零重盖章、零索引行手术。** `condcache_purge_tool` 本票零调用。
- 命中侧判缺降级（键集不合 :3835、复制半途中断 :3855-3863）零改——属搬运完整性判据，与 sm 正交，fa7227b 前既有形制。

### 2.4 适配的剩余语义（定案：无数值转换路径，适配只剩声明观测）

**定案：没有任何数值转换路径；「根据 DiT 的 sm 做转换适配」在「不拦」前提下只剩下声明观测面。** 引证与论证：

1. **不可换算证据**：设计 v3 §2.3 已定谳——AR_TE 产物无数值变换路径，离散采样轨迹不可换算（证据件 TE-LEG-RESIDUAL-COMPARE §6 结论 1：停步帧与逐元素内容均发散，c0 分叉后 RVQ depth＋KV cache 连锁分叉）。三路对照进一步坐实：同 seed 314159、输入逐字相同，TE 在 sm120（2001）停步 611 帧 vs sm89（1101）停步 779 帧（差 168 帧 / 6.72 s），波形自采样点 0 发散（互相关 0.0023、相对 L2 1.288）——conditioning 本体已不同，任何事后数值变换都无法把 611 帧轨迹「换算」成 779 帧轨迹。
2. **唯一曾有的「适配」形态＝换宿主重跑**，而重跑以 sm 钉定＋炸穿为代价——与用户裁定「根本不需要拦」直接冲突。**重跑形制不恢复**（§2.2 定案）。
3. **剩余可执行含义（best-effort 一致性改进）**：盖章让产物携带产出宿主 sm；消费入口观测比对让「跨 sm 分段」在归因行留痕（谁产的、谁消费的、是否全等）。做到时（甲形观测在位、盖章在位）结果**理论上**与单卡更一致（声明与消费同源可对账）；做不到时（缺失/不等/盖章失败）照样跑——这正是用户补充裁定 09:54 的字面含义。**本票不新增任何非阻塞适配形制**：无事后变换、无事前预选（注册序即既有语义）、无新宿主实例（§五禁动面）。若未来要做真正的数值适配，须新证据（可换算性证明）另票立项，本设计不预设。

## 三、盖章与比对的去留：两案利害与裁定点（呈用户，不拍板）

**裁定点 Q1：`_stamp_te_sm` 盖章（产物 `__metadata__.te_sm`，:3672-3714、调用 :4003-4007）与比对关读声明（`_read_te_sm` :3646-3669）去留。** `AR_TE_CLASSES` 判定（`split_rules.py` :136-140 常量、:1093-1101 `cond_split_info` ar_te 字段、:1121-1123 `cond_stale` 对拍）是否随比对关退役联动，列 Q1 次级裁定点。

| 维度 | 甲：保留纯观测面（盖章＋观测比对） | 乙：整段退役（盖章＋比对＋`AR_TE_CLASSES` 判定） |
|---|---|---|
| 执行面 | 零影响：盖章失败不 raise（现行 :3706-3713 已是归因行形制）；观测调用只读头、只落行 | 零影响：代码面更小，少一处搬运后文件改写 |
| 可观测性 | 保留：产物头部 `te_sm`、索引行 `sm`（`cond_cache_store` :3576/:4028-4032 写入）、观测归因行三面可对账「跨 sm 分段」事实；未来要评估适配收益有基线数据 | 失去全部 sm 观测面：跨 sm 分段事实只剩 legs/宿主日志；三路对照的「发散归因」后续只能靠宿主日志拼 |
| 写域/钉面 | 保留 2 个函数＋1 处调用＋`cond_cache_store` sm 参：`split_gateway.py` 与 `split_rules.py` 双文件改动；parity 钉两文件现算滚更 | 退役面更大：`_stamp_te_sm`/`_read_te_sm`/`_te_sm_*` 全删、`cond_cache_store` sm 参去留（删参则索引行 sm 键停止写入，存量条目 sm 键保留读面零触）、`split_rules.py` `ar_te` 字段与 `cond_stale` 对拍整段退役（配方 `cond` 形制收窄、存量配方自愈行为变化） |
| 风险 | 盖章为文件改写（tmp＋`os.replace` 原子替换，现行 :3699-3705），异常已兜；读头为同步小文件 IO | 退役 `ar_te` 字段牵动配方固化/失效对拍（`cond_stale`），误伤面大于去拦本体 |
| 施工自测册 | 夹具 1、2、9a-9e、8a/8b/8e 保留（盖章/读声明/闭集/索引行 sm 观测面）；夹具 3-8、9f-9k 改形（§六） | 夹具 1、2、8a/8b/8e、9 全部退役；自测册主体重写为去拦夹具 |
| 与用户裁定关系 | 「做了适配理论上更一致」有落点：盖章在位、观测在位，适配＝best-effort 观测 | 「做了适配」无落点：适配面归零；用户三句裁定中「应该做转换适配」仅以「没说不让跑」侧重落实 |

**架构倾向（供裁定参考，非拍板）**：甲形。理由：去拦的全部执行性改动（§二.1-2.3）不依赖盖章/比对去留，甲形施工面最小（只改比对关执行动作与 T 安置分支），且保留观测面是用户「做了适配理论上更一致」一句的唯一代码落点；乙形退役 `ar_te` 牵动配方对拍面，风险/收益不成比例。**但本席不替用户定死**——若用户裁「适配面归零、代码面干净优先」，乙形同样可施工，§二.1、§2.2-乙、§2.3、§2.4 判据不变。

**裁定点清单（全部呈用户，审计席审设计后、施工席开工前拍板）**：

- **Q1**：盖章/读声明去留——甲（纯观测面）/乙（整段退役）。
- **Q1-a**（仅乙形触发）：`AR_TE_CLASSES` 判定（`ar_te` 字段＋`cond_stale` 对拍）是否随比对关退役联动删除；若保留 `ar_te` 字段但无消费点，字段成死面（不建议保留无消费字段）。
- **Q1-b**（仅乙形触发）：`cond_cache_store` 的 `sm` 参与索引行 `sm` 写入是否删除（删参则存量条目 sm 键不再覆写、只读不写；保留参则写入面仍在、比对关已无读点）。
- **Q2**：甲形观测归因行的措辞与落点——沿用现行 `te-sm-adapt compare …` 前缀改 `observe`，或新前缀；观测调用是否保留在 `rewrite_arch_suffix`（:4059）与 `_gauge_pre`（:4080）之间的现位（建议保留现位，零时序扰动）。
- **Q3**：`_aux_candidates`/`_aux_pick` 的 `sm` 参是否保留（本设计定案保留、§2.1 已论证；若用户要求能力面一并收窄，另列改形——但保留零成本、且 `sm=None` 语义即本票目标行为，倾向不改）。

其余去拦形制（T 安置注册序、不重跑、不炸穿、不等待、命中直投、零清盘）按用户裁定直接定案，不列裁定点。

## 四、禁动面与不变量

- **split_switch 语义**（`plugin_declaration.json` `split_switch.value` 门面）零改；`run_split` 分叉零改。
- **scalar_return 闸**：锚点①探针注入（:3907-3923）、②读标量（:3945-3953）、③改写（:4042-4054）零改；`ShapeHardFail` 炸穿语义（:3916-3920、:3959-3961、:4049-4053）零改——本票只动 sm 拦，不动 shape/scalar 执行面。
- **shape 判据**：`split_rules.py` `shape_cross_leg`/`wiring_defect`/`_shape` 消费面零改。
- **AB 回收腿**：`run_generic_ab`/`_ab_leg_b`/`_ab_pre_b_reclaim` 零改；本票恢复其为 T 安置/提交/搬运失败的统一兜底（调用点恢复，函数体零触）。
- **鉴权两腿**：keyauth 明文直通腿＋指纹闸零改。
- **`cond_fingerprint` 纯函数本体**（`split_rules.py`）零改；`cond_cache_lookup`/`cond_cache_scalars_lookup`/`cond_cache_store`（除 Q1-乙 触发的 `sm` 参外）零改。
- **每卡单实例 / 档案**：不得新增宿主实例；`data/gateway_profile.json` 零改（mtime/内容）；不得为 D 宿主补 sm89 的 T 声明行（归因席 §五-1 拓扑面建议在本裁定下**不采纳**——补行即改档案，违反「零改档案」，且钉定退役后拓扑面无执行必要）。
- **H3 腿**：`_run_h3_three_leg`（:4177 `_aux_pick("T")` 无 sm）零改；`_aux_pick("V")` :2375、:4286 零改。
- **看门狗与 8080 进程纪律**：本票为纯设计＋票，零重启/杀进程；施工后的换件只能单杀 8080、审计通过后才杀、杀进程与换件在同一自包含单元（部署票另行，见票 §五）。
- **宿主仓**（`C:/Work/ComfyUI-cu130/`，含 `SaveConditioning`）零改；`tests/` 之外零新增文件。

## 五、写域清单（施工票唯一写域，票 §二 同源）

- `gateway/plugins/comfy_split/split_gateway.py`：仅 §二.1-2.2 落点（T 安置段 :3865-3891、T 异常臂 :3962-3969、搬运异常臂 :3978-3999、比对关函数/调用 :3716-3774/:4060-4068、Q1 裁定后盖章/读声明面）。
- `gateway/plugins/comfy_split/split_rules.py`：**仅 Q1-乙 且 Q1-a 裁定删除 `ar_te` 时**（`AR_TE_CLASSES` :130-140、`cond_split_info` :1093-1101、`cond_stale` :1121-1123）；甲形下本文件零改。
- `tests/selftest_te_sm_adapt_v2.py`：改形（§六）。
- `tests/selftest_comfy_split_parity.py`：PINNED 钉现算滚更（只滚受影响钉：`split_gateway.py`，及 Q1-乙 时 `split_rules.py`）；`tests/selftest_termdom_rename.py` 全量复跑零红。
- 其余 `tests/` 册（`selftest_media_profile.py`、`selftest_scalar_return.py`、`selftest_pre_submit_calibration.py` 等）全量复跑零红、零改预期。

## 六、验收线

### 6.1 自测册改形（`tests/selftest_te_sm_adapt_v2.py` 现 31/31，改形后须同步改夹具）

**删改（拦形制夹具全部退役，断言转为去拦形制）**：

- 夹具 4（比对不等触发适配重跑，:373-398）、5（炸穿，:404-418）、7（声明缺失先重跑 1 次，:448-467）、8c/8d（命中侧适配重跑＋索引行 sm 覆写/炸穿分支，:508-675）：**整格退役**，替换为新夹具（见下）。
- 夹具 3（比对关直通，:353-367）：改形为「异 sm 亦直通」——`aux_sm="sm120"`（T 宿主 sm120）× `d_sm="sm89"`，断言 T 腿提交 1 次、D 腿提交、零重跑（`calls["aux_pick"]` 恰 1 次、且 `sm is None`）、零 `run_generic_ab`。这是本票的核心判据夹具。
- 夹具 6（确定性 TE，:424-442）：保留并扩断言——`sm` 参零传、T 腿恰 1 次（已是直通形制，补 `aux_pick` 零 sm 断言）。
- 夹具 9f-9k（`_aux_pick` sm 过滤/preferred 校验/无同 sm 候选炸穿，:738-758）：**退役 sm 参行为断言**（9f/9h/9i/9k），保留 9g（`sm=None` 零过滤）与 9j（preferred 复用）并改注为「去拦后唯一在用形制」；9a-9e（闭集/`ar_te`/`cond_stale`）仅 Q1-乙 时退役，甲形保留。

**新增夹具**：

- **N1 未命中异 sm 直投**：`ar_te` 配方、`aux_sm="sm120"`、`d_sm="sm89"`，断言 `_aux_pick` 恰 1 次且 `sm is None`；T/D/B 三腿顺序提交（T→D→B，`_ab_leg_b` 恰 1 次）；零 `raise`、零 `run_generic_ab`；搬运后盖章值 `sm120`（甲形）或盖章面已退役（乙形，断言函数不存在）。
- **N2 命中直投（无盖章条目）**：缓存命中、保温件无 `te_sm`（合成未盖章 safetensors），`ar_te` 配方、D sm89，断言 T 腿零提交（`calls["submit"]` 无 T 宿主）、D 腿提交、`lat` 形制由 legs 面断言（legs 无 ("T",…)）；甲形断言落 `observe missing` 归因行（捕获 stdout），乙形断言零观测调用。**此夹具即 2a89 直投的自测等价**。
- **N3 搬运/提交失败兜底恢复**：搬运缺位（桥文件缺位）或 T submit RuntimeError → 断言 `run_generic_ab` 恰 1 次（非 raise），无论 `ar_te` 与否。
- **N4 `sm=` 实参归零机械断言**：`inspect`/`grep` 等价——在自测内断言 `gw._aux_pick` 桩记录的全部调用 `sm is None`（覆盖 N1/N2/命中/未命中四路）；源级 grep 断言在 QA 席复跑（票 §三）。
- **N5 甲形观测零副作用**（仅甲形）：异 sm/缺失声明各一例，断言观测调用返回 None、零递归（`run_generic_tsplit` 桩计数 0）、零删件（`cond_dst` 文件仍在位）、D 腿提交不受影响。

### 6.2 parity / termdom 钉面

- `tests/selftest_comfy_split_parity.py`：`split_gateway.py` PINNED 钉按 `git blob sha1` LF 归一现算滚更（只滚受影响钉；`split_rules.py` 钉仅 Q1-乙 时滚）；P0 目录闭集无新增/删除册（自测册原地改形，不新建册）。
- `tests/selftest_termdom_rename.py` 全量复跑零红（术语钉面与本票无关，回归性确认）。

### 6.3 真机 A-5 复跑判据（验证席另票，本票不含投宿主）

- 前置门：GPU1（1101 所在卡）free **无下限**（VRAM 准入拒发腿已退役，A-5 原 16384 MiB 下限随退役票失效，以退役票口径为准）；三宿主队列全空；唯一 1 次提交；`split_switch` 在岗。
- 命中复核：2a89 条目命中（`cond_cache_lookup` ts 刷新可观测）；1101 节点 15 字面量 `seconds=31.28`（scalar_return 锚点③取缓存 scalars，零漂移）；T 腿零提交（2001 history 零新增、legs 无 ("T",…)）；产物 ffprobe duration ≈31.28 s（容差以 VERIFY8 同口径为准）；scalars 零漂移（索引行 `scalars={"15.seconds": 31.28}` 逐字未变）。
- 未命中复核（另起验证票或同票第二笔）：T 腿投 2001、D 腿投 1101、B 腿投 3001，legs=[["T",2001],["D",1101],["B",3001]] 顺序；零 120 s 等待（lat_s 不含 aux-wait 120 s 成分）；甲形时产物头部 `te_sm="sm120"` 可读（观测面验收，不作通过/失败判据）。

## 七、未证项

1. **跨 sm 分段产物一致性**：三路对照只证明全量两臂（TE+DiT 同宿主）发散，未做「T 在 sm120、D 在 sm89 分段」vs「全量 2001/1101」的波形对照（分段臂缺口）。本设计不承诺分段产物与单卡一致——用户裁定只说「做了适配理论上更一致」，且适配已降为观测面；一致性量级留待去拦恢复后的验证票实测。
2. **DiT 采样漂移的独立隔离**：三路对照两臂 DiT 亦跨 sm，未单独隔离 DiT 采样漂移（证据件 §五-2 明示）。本设计不依赖该隔离（去拦与 DiT 漂移无关）。
3. **`_aux_pick` 真实无宿主时的 120 s 等待**：本票退役的是 sm 过滤造成的恒空假死；真实「无存活 T 声明行」仍走既有 aux-wait 120 s 上限后 raise（J-23 任务语义），是否改形另票。
4. **甲形观测归因行的消费方**：观测行目前无下游消费（纯日志）；若要做跨 sm 分段的统计对账，须另立采集面，本票不立。
5. **Q1 裁定未定**：盖章/读声明去留待用户拍板（§三），施工票 §二 按 Q1 二选一展开，施工席开工前须以裁定结果为准。

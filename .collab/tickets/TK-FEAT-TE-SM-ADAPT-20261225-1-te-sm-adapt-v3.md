# 工单票 v3：TK-FEAT-TE-SM-ADAPT-20261225-1

- 票型：FEAT（TE 段按 DiT 段 sm 号转换适配——产物携带 sm 声明＋DiT 消费入口比对关）
- 日期：2026-12-25
- v3 补订正：审计 C-1~C-6（审计报告 `.collab/audit/TE-SM-ADAPT-V2-AUDIT-20261225.md`）。本 v3 在 v2 基础上只改 C-1（索引行 `sm` 不分流）、C-2（键值逐字保留措辞）、C-6（命中侧校验定谳不落地措辞）三处，余字逐字承接 v2；v1/v2 原件零触。C-3/C-4/C-5 仅设计件文字订正，票体 §二-5 / §3.1-8 承接表述已含重置枚举与命中并入比对关口径（见 §六 差异清单）。
- 设计件：`.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md`（架构席 te-sm-adapt-arch 出·候审计席审；v1/v2 原件零触）
- 根因定谳：`.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`（12,891 B·music3 AR 跨宿主轨迹分叉）＋ `.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`（10,494 B·生图确定性 TE 末位漂移对照）
- 订正裁定（用户原话）：「TE 输出的时候必须携带一个 sm 的声明元信息字段」＋「输入 DiT 的时候根据这个元信息和消费它的 DiT 自身的 sm 元信息作比较来决定是否需要执行适配」
- 执行席：工程师席（施工）→ QA 席独立验收 → 主理人入链。审计席先审设计 v2 再放行施工。

## 一、背景 / 定谳引用

music3 TE 段（`MiniMaxMusic3TextEncode`，AR 自回归 `torch.multinomial` 离散抽样）同 seed 20261225 在 sm_120（2001）与 sm_89（1101）宿主 fresh 对照，正 conditioning 公共前缀 99.89% 不等、停步帧 856 vs 1221 发散（证据件 TE-LEG-RESIDUAL-COMPARE §5.2）。生图确定性 TE（Qwen3-VL 8B FP8）跨宿主仅末位浮点漂移（max 0.85 / mean 0.0016，约 music3 的 1/183～1/459，证据件 IMAGE-TE-RESIDUAL-COMPARE 结论）。

v1 只做安置预防（`_aux_pick` 按 D sm 过滤）与命中侧索引校验，TE 产物本身不携带声明、DiT 消费入口无比对关。v2 改形制：产物 safetensors 头部 `__metadata__` 携带 `te_sm` 声明（网关搬运环节盖章，宿主 `SaveConditioning` `comfy_extras/nodes_cond.py:163-165` 只写 `conditioning_options`、无 sm 概念），D 腿提交前比对关读声明 vs D 宿主 sm。载体可行性已只读实测坐实（既有产物头长 224 → 盖章 233，`data_offsets` 逐位不变、张量段逐位复原）。宿主 sm 登记源已在岗：`data/comfy-split-leg/gateway_profile.json` `gpus[].sm` 经 `hosts[].gpu_uuid` join，`_host_sm()`（`split_gateway.py:2253-2264`）在岗。

## 二、施工落点（写域：`gateway/plugins/comfy_split/split_rules.py` + `gateway/plugins/comfy_split/split_gateway.py` + `tests/`）

1. **闭集常量**（`split_rules.py`，`COND_INPUT_KEYS` :111 邻域）：新增 `AR_TE_CLASSES`（MiniMaxMusic3TextEncode、TextEncodeAceStepAudio1.5、YuE2GenerateABC、YuE2GenerateMusic、TextGenerateV2、TextGenerate）。白名单语义（表外类推定干净＝上游新增采样节点同型再现时另票）。
2. **`cond_split_info`**（`split_rules.py:1007-1083`）：返回 `cond` dict 增字段 `ar_te: bool`（closure 内任一节点 `class_type ∈ AR_TE_CLASSES`）。`derive`（:1106-1183）零改。`cond_stale`（:1086-1103）对拍含 `ar_te`（缺位按 False，返 True 自愈）。
3. **预防层**：`_aux_candidates` / `_aux_pick`（`split_gateway.py:2226-2250`）加 `sm` 参（候选过滤＋preferred 复用校验，宿主行 sm 缺位排除）；`run_generic_tsplit` T 段调用点（:3711-3715）`ar_te` 配方传 `sm=_host_sm((lane or {}).get("host"))`，D sm None → 不传（不钉死）＋归因行；`except RuntimeError` 臂条件分支（`ar_te` raise 炸穿 / 非 `ar_te` 现行 `run_generic_ab` 兜底）。
4. **盖章/读声明**（新增函数，`split_gateway.py`）：
   - `_stamp_te_sm(dst, sm)`：读 8 字节小端头长 → 头部 JSON → `__metadata__` 增/覆 `te_sm` 键（其余键键值逐字保留；序列化键序/空白可变，JSON 语义不变；`data_offsets` 与张量段逐位不变不受键序影响）→ 紧凑序列化重算头长 → 写回头长＋新头部＋原张量段流式拷贝。异常 → 不盖章＋归因行（不 raise）。
   - `_read_te_sm(path)`：读头长＋头部 JSON → `__metadata__.get("te_sm")`；异常 → None。
   - 盖章点：搬运循环（:3790-3810）`shutil.copyfile`（:3805）之后每枚 `dst` 盖章，值＝T 腿实际执行宿主 sm（`_aux_pick` 返回行 join 读数，缺位不盖）。全部 ref（正/负）一律盖章，不按 `ar_te` 分流。
5. **比对关**（新增 `_te_sm_compare_gate`，插在 `rewrite_arch_suffix` :3858 与 `_gauge_pre` :3870 之间）：
   - 读全部 `cond_dst` 当发件声明；D sm 经 `_host_sm((lane or {}).get("host"))` 取，None → 不触发（归因行）直通。
   - 非 `ar_te`：声明全等 → 直通；不等/缺失 → 直通＋归因行（确定性 TE 零适配）。
   - `ar_te`：声明全等 → 直通；不等/缺失 → 适配重跑 1 次：清理 `cond_dst` 当发件 → `sm=D sm` 调 `_aux_pick("T")` → 复用未命中路 T 腿段体（`apply_cond_t`、探针注入、提交/等待/搬运/盖章）→ 重置 `cache_hit`/`scalar_rewrites`/`cond_dst`/`emb_names` → 回比对关复读。复读仍不等/缺失或重跑无同 sm 候选 → `raise`（零 D 腿提交，不落 `run_generic_ab` / `run_passthrough`）。
6. **cond_cache sm 维度**：`cond_cache_store`（:3575-3617）加可选参 `sm=None` 写索引行；写入调用点（:3828-3831）全部配方一律传 T 宿主 sm（与盖章同口径不分流，值与头部声明 `te_sm` 同源同值；索引行 `sm` 仅观测面，只写不读于比对关）。v1 §四.2-2 命中侧独立 sm 校验定谳不落地，并入比对关（现码无该校验，零移除动作；比对关只读头部声明，头部缺失按设计 §二.3 先重跑 1 次，不得用索引行 `sm` 充数放行）；键集不合（:3681）与复制中断（:3701-3709）判缺降级保留（搬运完整性判据）。
7. **零新面**：`_host_sm`（:2253-2264）、`rewrite_arch_suffix`（`split_rules.py:1252-1278`）、`cond_fingerprint`（:185-253）、`_pre_submit_calibrate`、scalar_return 锚点①②③、shape 判据、`_ab_pre_b_reclaim` 本体零改。

## 三、验收线

### 3.1 判据/载体验收（新增自测册 `tests/selftest_te_sm_adapt_v2.py`）

1. **盖章实测可读**：夹具 safetensors 经 `_stamp_te_sm` 后 `_read_te_sm` 读回全等；张量字节段逐位不变；`__metadata__` 其余键（`conditioning_options`）键值逐字保留（序列化键序/空白可变，JSON 语义不变）；头长重算正确（8 字节小端）。
2. **读声明缺失**：未盖章文件 → None；头部截断/JSON 坏形 → None（不 raise）。
3. **比对关直通**：声明全等 D sm → 零重跑、T 腿提交次数 1。
4. **比对不等触发适配重跑**：`ar_te` 配方声明 ≠ D sm → `sm=D sm` 的 `_aux_pick` 调用断言 → 重跑产物声明全等 → D 腿提交；断言 D 腿提交在比对关/重跑之后（零 D 腿提前提交）。
5. **炸穿**：适配重跑后声明仍不等/缺失 → `raise`，零 D 腿提交、零 `run_generic_ab`；无同 sm 候选 → `raise`。
6. **确定性 TE 处置**：非 `ar_te` 配方声明 ≠ D sm → 直通（零重跑）＋归因行；声明缺失 → 零触直通。
7. **AR_TE 声明缺失**：先重跑 1 次；重跑后仍缺失 → 炸穿。
8. **缓存命中并入比对关**：命中侧保温件声明 ≠ D sm → 比对关适配重跑（非独立判缺降级）；比对关只读头部声明（索引行 `sm` 全等头部缺失时不放行，仍按 §二.3 先重跑 1 次）；命中侧适配重跑成功后索引行 `sm` 须覆写为重跑实际宿主 sm 且保温件头部声明全等（重跑失败炸穿时索引行零覆写）；索引行 `sm` 全部配方一律写（不分流）。
9. **预防层回归**：闭集命中、cond_stale 自愈、sm 过滤、preferred 校验、缺位不钉死全量复跑零红。

### 3.2 既有册滚更

- `tests/selftest_comfy_split_parity.py`：`split_rules.py` / `split_gateway.py` PINNED 钉现算滚更（`git blob sha1` LF 归一）；P0 目录闭集随新增自测册滚更。
- `tests/selftest_termdom_rename.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`：全量复跑零红。

### 3.3 真机验收（验证席另票，施工票不含投宿主）

- **声明字段在产物上实测可读**：同 sm 拓扑 music3 分段后，`EMBEDS` 当发件（或缓存保温件）头部 `__metadata__.te_sm` 与 T 宿主 sm 全等（只读解析取证）。
- **比对不等触发适配重跑实测**：预防层漏网场景（命中侧存量异 sm 保温件）→ 比对关适配重跑取证（legs 含重跑 T 腿、D 腿提交在重跑之后）；现行拓扑（D=1101 sm89、T=2001 sm120）music3 分段 → 预防层无同 sm 候选炸穿（v1 §五承接）。
- **同 sm 直通零重跑实测**：D 与 T 同 sm 组合下 music3 分段 `legs` 含 `("T", <同 sm 宿主>)`、T 腿提交次数 1、产物声明全等。

## 四、不动面（禁触清单）

- `split_gateway.py`：`run_split` 分叉（:2267-2306）、`run_generic_ab` 兜底语义、`_ab_leg_b` / `_ab_pre_b_reclaim`、`_run_h3_three_leg` 全体（:3951-）、scalar_return 锚点①②③（:3729-3743、:3767-3775、:3841-3853）、`_host_sm`（:2253-2264）、`_pre_submit_calibrate`（:1921-）、cond_cache 毒清单 `CONDCACHE_POISON_FP`（:3534-3536）——零改。
- `split_rules.py`：`cond_fingerprint`（:185-253）本体、`rewrite_arch_suffix`（:1252-1278）、`shape_cross_leg`、`derive`（:1106-1183）、`UNSAVABLE_OPTION_PRODUCERS`——零改。
- split_switch 语义、鉴权两腿（keyauth / 直通腿）——零改。
- `data/comfy-split-leg/gateway_profile.json`——零改；宿主 ComfyUI 仓（`nodes_cond.py` 等）——零改。

## 五、部署硬门

- 修复触及 `split_rules.py` / `split_gateway.py`（插件静态 import，无热重载）→ **8080 须重启装载**。重启为独立部署票动作，须用户确认；本票不含重启执行与生成任务提交。
- 真机验收前置门（验证席另票）：同 sm 宿主组合可达（D 与 T 同 sm 的宿主行在 profile 在岗且存活）；现行拓扑下 AR 配方炸穿是预期行为，非缺陷。GPU1 free 读数口径沿 `vram_lines.d_floor_mib` 在册口径，现算读数，读数缺位 fail closed。
- 无前置票：载体已实测可行、sm 登记源已在岗，施工在网关仓内闭合（设计 v3 §八）。

## 六、交付物

- 施工回流件：落 `.collab/returns/engineer/`，含 §3.1 夹具 1-9 逐条读数、§3.2 各册复跑零红读数、parity 钉现算前后值。
- QA 独立验收签：§3.1-3.2 全量独立复跑；§3.3 真机验收由验证席另票出具。

## 七、v3 补订正差异清单（审计 C-1~C-6，v2 → v3）

| 编号 | 位置 | v2 现行 | v3 订正 |
|---|---|---|---|
| C-1 | §二-6 | 写入调用点「`ar_te` 配方传 T 宿主 sm」 | 全部配方一律传（与盖章同口径不分流） |
| C-2 | §二-4；§3.1-1 | 「其余键逐字保留」 | 「其余键键值逐字保留（序列化键序/空白可变，JSON 语义不变）」＋`data_offsets` 与张量段逐位不变不受键序影响 |
| C-3 | 设计 §二.3（票 §二-5 重置枚举已含） | `cond_src` 处置未明示 | 设计明示只删 `cond_dst`、`cond_src` 不删（预清理腿覆盖）并重置为空清单；票 §二-5 重置枚举已含 `cond_src`，承接 |
| C-4 | §3.1-8 | 索引行 `sm` 覆写未列断言 | 补断言：重跑成功后索引行 `sm` 覆写为重跑实际宿主 sm 且头部声明全等；失败炸穿零覆写 |
| C-5 | §二-6 | 索引行 `sm`「次级读数」 | 比对关只读头部声明，索引行 `sm` 仅观测面（只写不读）；头部缺失按 §二.3 先重跑 1 次，不得用索引行 `sm` 充数放行 |
| C-6 | §二-6 | 「命中侧 v1 独立 sm 校验退役」 | 「v1 §四.2-2 命中侧独立 sm 校验定谳不落地，并入比对关（现码无该校验，零移除动作）」 |

除上表 6 处与文件头「v3 补订正」注记外，v3 余字逐字承接 v2。

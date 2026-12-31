# 工单票：TK-FEAT-TE-SM-ADAPT-20261225-1

- 票型：FEAT（TE 段按 DiT 段 sm 号转换适配）
- 日期：2026-12-25
- 设计件：`.collab/design/TE-SM-ADAPT-DESIGN-20261225.md`（架构席 te-sm-adapt-arch 出·候审计席审）
- 根因定谳：`.collab/evidence/TE-LEG-RESIDUAL-COMPARE-20261225.md`（12,891 B·music3 AR 跨宿主轨迹分叉）＋ `.collab/evidence/IMAGE-TE-RESIDUAL-COMPARE-20261225.md`（10,494 B·生图确定性 TE 末位漂移对照）
- 执行席：工程师席（施工）→ QA 席独立验收 → 主理人入链。审计席先审设计件再放行施工。

## 一、背景 / 定谳引用

music3 TE 段（`MiniMaxMusic3TextEncode`，AR 自回归 `torch.multinomial` 离散抽样）同 seed 20261225 在 sm_120（2001）与 sm_89（1101）宿主 fresh 对照，正 conditioning 公共前缀 99.89% 不等、停步帧 856 vs 1221 发散（证据件 TE-LEG-RESIDUAL-COMPARE §5.2）。生图确定性 TE（Qwen3-VL 8B FP8）跨宿主仅末位浮点漂移（max 0.85 / mean 0.0016，量级约 music3 的 1/183～1/459，证据件 IMAGE-TE-RESIDUAL-COMPARE 结论）。用户裁定：存在自回归问题时，TE 段必须按 DiT 段 sm 号进行转换适配。

现行 `run_generic_tsplit`（`gateway/plugins/comfy_split/split_gateway.py:3632`）T 段 `_aux_pick("T")`（:3713）按注册序取首个存活声明 T 的 aux 宿主，**不看 D 段宿主 sm**；`cond_fingerprint`（`gateway/plugins/comfy_split/split_rules.py:185-253`）纯图面内容指纹无 sm 维度，命中侧回放不校验产物宿主 sm。宿主 sm 登记源已在岗：`data/comfy-split-leg/gateway_profile.json` `gpus[].sm`（sm120 / sm89）经 `hosts[].gpu_uuid` join，`_host_sm()`（`split_gateway.py:2253-2264`）已实现取数链并在 DiT 腿 `rewrite_arch_suffix` 在岗。本票按设计件 §一～§六 落地：闭集判据＋`_aux_pick` sm 过滤＋cond_cache sm 维度配套＋无同 sm 候选炸穿。

## 二、施工落点（写域：`gateway/plugins/comfy_split/split_rules.py` + `gateway/plugins/comfy_split/split_gateway.py` + `tests/`）

1. **闭集常量**（`split_rules.py`，`COND_INPUT_KEYS` :111 邻域）：新增
   ```python
   AR_TE_CLASSES = frozenset({
       "MiniMaxMusic3TextEncode", "TextEncodeAceStepAudio1.5",
       "YuE2GenerateABC", "YuE2GenerateMusic",
       "TextGenerateV2", "TextGenerate",
   })
   ```
   白名单语义（表外类推定干净＝上游新增采样节点同型再现时另票，`split_rules.py:117-121` 口径）。
2. **`cond_split_info`**（`split_rules.py:1007-1083`）：返回 `cond` dict 增字段 `ar_te: bool`——`closure` 内任一节点 `class_type ∈ AR_TE_CLASSES`。`derive`（:1106-1183）零改（cond 透传）。`cond_stale`（:1086-1103）对拍同步含 `ar_te`（旧配方 `ar_te` 缺位按 False 对拍，`cond_stale` 返 True 自愈）。
3. **`_aux_candidates` / `_aux_pick`**（`split_gateway.py:2226-2250`）：新增可选参 `sm=None`。
   - `_aux_candidates(seg, sm=None)`：`sm` 非 None 时只保留宿主行 sm 全等者（join 读数复用 `_host_sm` 的 `gpu_uuid`→`_PROF["gpus"]` 链，参数化为按行读 sm；宿主行 sm 缺位 → 排除）。
   - `_aux_pick(seg, preferred=None, sm=None)`：透传 `sm`；`preferred` 复用臂（:2240-2242）追加 sm 全等校验（不合 → 不复用，落候选扫描）。等待/超时语义零改。
4. **`run_generic_tsplit` T 段调用点**（:3711-3715）：`if not cache_hit:` 内，`ar_te` 配方传 `sm=_host_sm((lane or {}).get("host"))`；D sm 为 None → 不传 sm（不钉死）＋归因行 `[gateway] te-sm-adapt skip: D host sm unknown (host=...)`。`except RuntimeError` 臂改为条件分支：`ar_te` 配方 → `raise`（炸穿，零提交）；非 `ar_te` → 现行 `run_generic_ab` 兜底逐字保留。
5. **cond_cache sm 维度**：
   - `cond_cache_store`（:3575-3617）：新增可选参 `sm=None`；传入时索引行增 `"sm": sm` 键（缺位不写键）。
   - 命中侧（:3680-3681）：`ar_te` 配方且 D 段宿主 sm 已知时，命中条目索引行 `sm` 不全等 D sm（或条目无 `sm` 键）→ 判缺降级（沿 :3701-3709 现行判缺形制：删已复制瞬时件、落未命中路），不炸穿。非 `ar_te` 配方零触。
   - 写入调用点（:3828-3831）：`ar_te` 配方传 T 腿实际宿主 sm（`_aux_pick` 返回行 join 读数；缺位不传）。
6. **零新面**：`_host_sm`（:2253-2264）与 `rewrite_arch_suffix`（`split_rules.py:1252-1278`）本体零改；`_pre_submit_calibrate`、scalar_return 锚点①②③、shape_cross_leg、`_ab_pre_b_reclaim` 零改。

## 三、验收线

### 3.1 判据验收（新增自测册，落 `tests/selftest_te_sm_adapt.py`）

1. **闭集命中**：含 `MiniMaxMusic3TextEncode` / `TextEncodeAceStepAudio1.5` / `YuE2GenerateABC` / `YuE2GenerateMusic` / `TextGenerateV2` 的 cond 闭包 → `cond_split_info` 返回 `ar_te=True`；含 `CLIPTextEncode` / `TextEncodeQwenImage21` / `TextEncodeAceStepAudio` 的闭包 → `ar_te=False`。闭包内仅 `CLIPLoader` 出现 → `ar_te=False`。
2. **cond_stale 自愈**：旧配方 dict（`cond` 无 `ar_te` 键）对含 AR 类的图调用 `cond_stale` → True；`resolve_recipe` 复跑（`GATEWAY_WORK` setdefault 隔离、落 `.scratch/`、零仓内 `data/` 污染）→ 新配方 `cond.ar_te=True`。
3. **sm 过滤**：`_aux_candidates("T", sm="sm89")` 只返 sm89 声明 T 宿主行；`sm="sm120"` 只返 sm120 行；`sm=None` 返全集（现行语义）；宿主行 sm 缺位时 `sm` 非 None → 排除。
4. **preferred 校验**：`_aux_pick("T", preferred=<sm89 行>, sm="sm120")` 不复用 preferred，落候选扫描；`sm` 全等 → 复用（现行语义）。
5. **缺位不钉死**：D 宿主 sm 读数 None → `_aux_pick("T")` 无过滤调用（断言无 sm 参），归因行存在。
6. **命中侧判缺**：`ar_te` 配方＋索引条目 `sm` 不合 D sm（或无 `sm` 键）→ 判缺降级重跑 T 腿（断言 `cache_hit=False`、未命中路执行）；`sm` 全等 → 命中；非 `ar_te` 配方索引条目无 `sm` 键 → 命中（现行语义）。
7. **炸穿零提交**：`ar_te` 配方＋D sm 已知＋T 候选池无同 sm 存活宿主（等待上限耗尽，夹具缩短 `_AUX_WAIT_TIMEOUT_S`）→ `raise`，断言零 `_submit` 调用、零 `run_generic_ab` / `run_passthrough` 调用。非 `ar_te` 配方同场景 → 现行 `run_generic_ab` 兜底（回归钉）。

### 3.2 既有册滚更

- `tests/selftest_comfy_split_parity.py`：`split_rules.py` / `split_gateway.py` PINNED 钉现算滚更（`git blob sha1` LF 归一）；P0 目录闭集随新增自测册按既有形制滚更。
- `tests/selftest_termdom_rename.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`：全量复跑零红（`cond_split_info` 返回字段新增、`cond_stale` 对拍含 `ar_te` 不得破既有预期）。

### 3.3 真机验收（验证席另票，施工票不含投宿主）

- **同 sm 安置实测**：D 与 T 宿主同 sm 组合下，music3 分段 `legs` 含 `("T", <同 sm 宿主>)` 且 `job.state=done`；同图在该拓扑下 TE 段产物与 D 宿主直投 TE 段逐元素一致（fresh 对照，seed 固定）。
- **跨 sm 拒发实测**：现行拓扑（D=1101 sm89、T=2001 sm120）下 music3 分段 → `job.state=error`，归因含 `no same-sm auxiliary host`，T/D 腿零提交（宿主 `/queue` 与 console 日志零新增提交行）。

## 四、不动面（禁触清单）

- `split_gateway.py`：`run_split` 分叉（:2267-2306）、`run_generic_ab` 兜底语义、`_ab_leg_b` / `_ab_pre_b_reclaim`、`_run_h3_three_leg` 全体（:3951-）、scalar_return 锚点①②③（:3729-3743、:3767-3775、:3841-3853）、`_host_sm`（:2253-2264）、`_pre_submit_calibrate`（:1921-）、cond_cache 毒清单 `CONDCACHE_POISON_FP`（:3534-3536）——零改。
- `split_rules.py`：`cond_fingerprint`（:185-253）本体、`rewrite_arch_suffix`（:1252-1278）、`shape_cross_leg`、`derive`（:1106-1183）、`UNSAVABLE_OPTION_PRODUCERS`——零改。
- split_switch 语义、鉴权两腿（keyauth / 直通腿）——零改。
- `data/comfy-split-leg/gateway_profile.json`——零改（sm 登记源已在岗，本票不改档案）。

## 五、部署硬门

- 修复触及 `split_rules.py` / `split_gateway.py`（插件静态 import，无热重载）→ **8080 须重启装载**。重启为独立部署票动作，须用户确认；本票不含重启执行与生成任务提交。
- 真机验收前置门（验证席另票）：同 sm 宿主组合可达（D 与 T 同 sm 的宿主行在 profile 在岗且存活）；现行拓扑下 AR 配方炸穿是预期行为，非缺陷。GPU1 free 读数口径沿 `vram_lines.d_floor_mib` 在册口径，现算读数，读数缺位 fail closed。
- 无前置票：sm 登记源（`gpus[].sm`＋`_host_sm`）已在岗，施工在网关仓内闭合（设计件 §八）。

## 六、交付物

- 施工回流件：落 `.collab/returns/engineer/`，含 §3.1 夹具 1-7 逐条读数、§3.2 各册复跑零红读数、parity 钉现算前后值。
- QA 独立验收签：§3.1-3.2 全量独立复跑；§3.3 真机验收由验证席另票出具。

# 工单票：TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1

- 票型：FEAT（去拦恢复正常分段——退役 TE-SM-ADAPT 的 sm 钉定与比对关执行动作，T 安置恢复注册序、命中直投）
- 日期：2026-12-26（修订 2：闭复审必补 1 项计数订正＋落位用户裁定 Q1 甲 / Q2 ①现位保留）
- 设计件：`.collab/architect/设计-TE-SM-ADAPT去拦恢复正常分段-20261226-修订2.md`（修订 2 另立件；修订 1 设计 `.collab/architect/设计-TE-SM-ADAPT去拦恢复正常分段-20261226-修订1.md` 43,114 B md5 `765842368cc4a94965b6590030cdd524` 与修订 1 票（14,308 B md5 `2e51ce2b2fdcdc8ef59fc663009040ff`）零触；复审件 `.collab/audits/QA复审-TE-SM-ADAPT去拦恢复正常分段-修订1-20261226.md` 11,103 B md5 `8f96199e3462cca23ee0da7be2ba5fd1`「带条件通过（必补 1 项）」；**用户裁定已落位：Q1 甲（保留纯观测面，Q1-a/Q1-b 不触发）、Q2 ①现位保留**；复审席再复审通过后放行施工，本票不含重启执行与生成任务提交）
- 归因件：`.collab/evidence/A5-T-DECLARE-TIMEOUT-ATTRIBUTION-20261226.md`（18,984 B，md5 `31824537b42439bce160c54c807f635e`）
- 三路证据：`.collab/evidence/TE-SM-THREEWAY-COMPARE-20261226.md`（现读基线 md5 `e282896a5d02b43fca02b08d9ea046e0`，仅登记不复算）
- 前驱：TE-SM-ADAPT v3（设计 `.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md`、入链 `fa7227b`）——本票**只退役其执行动作**（钉定、重跑、炸穿）；产物声明面去留由 Q1 甲裁定（保留纯观测面）；前驱原件零触。
- 执行席：工程师席（施工）→ QA 席独立验收 → 主理人入链。部署（8080 换件）另行独立部署票，须审计通过＋用户确认后才杀进程。

## 一、背景 / 定谳引用

用户裁定（逐字，优先级相同）：

1. 「是啊，我说的是应该做转换适配，没说不让跑啊」
2. 「就按以前的正常分段跑啊，根本不需要拦啊」
3. 补充裁定 09:54：**「做了适配跑的理论上和单卡执行结果更一致，没有适配也没说不可以跑啊」**

纲领：**适配是 best-effort 的一致性改进，不是准入门。** 做了适配（产物带 `te_sm` 声明、消费入口可观测比对）时，结果理论上与单卡执行更一致——这是加分项，不是前提。**没有适配照样跑**：声明缺失、比对不等、盖章失败、任何 sm 观测面异常，一律不得触发重跑、不得等待、不得炸穿、不得拒发；正常分段（T=2001 / D=1101 / V=3001）直接下发。

现状链（现读复核，设计 §一）：`run_generic_tsplit`（`split_gateway.py`）在 `ar_te` 配方时按 D 宿主 sm 钉定 T 安置（:3869-3884 `_aux_pick("T", sm="sm89")`），唯一 T 宿主 2001 为 sm120 → 候选集恒空 → `_aux_pick`（:2229-2251）等 120 s 后 `raise`，`_ar_te` 臂（:3885-3891）不落 `run_generic_ab` 兜底。命中侧经比对关（`_te_sm_compare_gate` :3732-3774，调用 :4064-4068）对无盖章旧条目触发适配重跑、跳过命中侧（:3833-3834），同样进入钉定安置。A-5 补证唯一提交（prompt_id `b8617da08c304062848ae690a1f4627e`）与三路实测分段臂（`e3d698ec045248f28e0876d499df32d9`）同报 `no alive auxiliary host declaring T within 120s`、零腿下发。现行拓扑：D=1101（sm89）、T=2001（sm120）、V=3001（sm120），档案 `data/gateway_profile.json` 只读零改。

**适配剩余语义定案**：无数值转换路径（TE-LEG-RESIDUAL-COMPARE §6：离散采样轨迹不可换算；三路对照停步帧 611 vs 779、波形自采样点 0 发散），「根据 DiT 的 sm 做转换适配」在不拦前提下只剩声明观测面。本票不新增任何非阻塞适配形制。

## 二、施工落点（写域：`gateway/plugins/comfy_split/split_gateway.py` + `tests/`；**Q1 甲裁定：`split_rules.py` 零改，Q1-a/Q1-b 不触发**）

施工前以现读为准；下述行号为 2026-12-26 现读，施工席发现漂移以现读为准并在回流件勘误。

1. **T 安置恢复注册序**（`split_gateway.py` :3865-3891）：
   - 删 `_ar_te` / `_rerun_sm` / `_d_sm` 计算与 `sm=_d_sm` 分支；`if not cache_hit:` 内统一 `aux = _aux_pick("T")`（无 `preferred`、无 `sm`）——注册序取首个存活 T 宿主（现行拓扑＝2001）。
   - `except RuntimeError` 臂（:3885-3891）恢复统一 `return run_generic_ab(job, recipe, lane)`，删 `_ar_te`/`_te_sm_rerun` 条件 `raise`。
2. **T submit/wait 与搬运异常臂恢复兜底**（:3962-3969、:3978-3999）：删 `_te_sm_rerun`/`_ar_te` 的 `raise` 分支（含 :3982-3984、:3996-3998 的 `te-sm-adapt T leg bridge missing/copy failed` raise），统一 `return run_generic_ab(job, recipe, lane)`。
3. **比对关执行动作退役**（`_te_sm_compare_gate` :3732-3774、调用 :4060-4068）——**用户裁定 Q1 甲（2026-12-26），按 Q1-甲 施工；Q1-乙 不触发**：
   - **Q1-甲（纯观测面，已裁）**：函数改形为观测函数（建议改名 `_te_sm_observe`）：读 `cond_dst` 声明 vs `_host_sm(lane.host)` 后只落一行归因（全等 / 不等漂移 / 缺失 / D sm 缺位 skip），**永不 raise、永不递归、永不删件、零写执行状态**；`allow_rerun` 参删除；`_te_sm_declared_ok`（:3716-3724）保留为观测判据 helper；调用点 :4064-4068 改观测调用、哨兵判断 :4067-4068 删除。盖章 `_stamp_te_sm`（:3672-3714）与 `_read_te_sm`（:3646-3669）保留零改。**落点（用户裁定 Q2 ①现位保留，2026-12-26）**：观测调用保留在 `split_gateway.py` :4064-4068（`rewrite_arch_suffix` :4059 与 `_gauge_pre` :4080 之间，`_gauge_pre` :4080 之前），**零移位**；前缀措辞沿用现行 `te-sm-adapt` 形制（`compare` 前缀改 `observe`，设计修订 2 §2.2 四支形制）。现位可行依据（设计修订 2 §2.2-1 现读实证）：`_read_te_sm`（:3646-3669）只读 8 字节头长＋头部 JSON、不读张量段、异常全收 `return None`；阻塞链在下游 `_gauge_pre`→`_gauge_sample`（:1622-1633 系统采样）＋`_pre_submit_calibrate`（:1881- 物理内存实读）＋`_submit`（:4086）；观测调用返回值删除哨兵判断后不再被消费，新增全等支落行只把「不落行」改为一次 `print`，不改变执行状态。Q2 选项②/③ 不触发。
   - **Q1-乙（整段退役，不触发）**：`_te_sm_compare_gate`、`_te_sm_declared_ok`、`_TE_SM_RERUN_DONE`（:3727）整段删除，调用点 :4060-4068 整段删除——已随 Q1 甲裁定关闭，施工席不得按乙形删改。
4. **`_te_sm_rerun` 参数整段删除**：函数签名恢复 `run_generic_tsplit(job, recipe, lane=None)`；命中侧 lookup 条件（:3833-3834）恢复为 `if cfp:`；函数内全部 `_te_sm_rerun` 标识符（:3867-3890、:3967、:3981、:3996、:4066）随 1-3 删尽。验收 grep 断言：`split_gateway.py` 内零 `_te_sm_rerun`、零 `_te_sm_compare_gate` 递归调用（甲形时仅观测函数名在位）、零 `_aux_pick(` 带 `sm=` 实参。
5. **`_aux_candidates`（:2218-2226）/`_aux_pick`（:2229-2251）的 `sm` 参与 `_host_row_sm`（:2205-2215）**：保留签名与本体，零改（`sm=None` 零过滤注册序扫描即本票目标行为；`_host_row_sm` 仍供盖章值取数 :3894 与 `sm` 参过滤）。仅 Q3 裁定收窄时另改。
6. **`split_rules.py` 零改（Q1 甲已裁，Q1-a/Q1-b 不触发）**：`AR_TE_CLASSES`（:130-140）、`cond_split_info` ar_te 判定（:1093-1101）、`cond_stale` 对拍（:1121-1123）全部保留；`cond_cache_store` 的 `sm` 参（:3576 起）与索引行 `sm` 写入（:4028-4032）保留。**审计观察项 1 承接**：乙形删 `ar_te` 时的 `cond_stale` 对拍面收窄与存量配方自愈后果表述已随 Q1 甲裁定关闭，不施工、不验收。
7. **命中侧零手术**：`cond_cache_lookup`（:3549-3551 命中刷新 `ts`）、`_scalar_return` 锚点③取缓存 scalars（:3836-3843）、判缺降级（:3835、:3855-3863）零改；**零清盘、零重盖章、零索引行手术**，`condcache_purge_tool` 零调用。存量条目 `2a89b75336ee5c5e6e48dbae`（`scalars={"15.seconds": 31.28}`）在新形制下直投命中、T 腿零提交。

## 三、验收线

### 3.1 自测册改形（`tests/selftest_te_sm_adapt_v2.py` 现读 802 行、38,569 B）

**修订 2 锚点（全部现读实测，见设计修订 2 §6.1 上表；施工席按本表删改，不得凭旧票行号）**：夹具 3 `def f3_compare_passthrough` :353-367（注释 :351）；夹具 4 `def f4_mismatch_adapt_rerun` :373-398（注释 :371，断言 4a :385、4b :390）；夹具 5 `def f5_bang` :404-418（注释 :402，断言 5a :413）；夹具 6 `def f6_deterministic` :424-442（注释 :422，断言 6a :435）；夹具 7 `def f7_ar_missing` :448-467（注释 :446，断言 7a :459）；夹具 8 `def f8_cache_hit` :479-685（注释 :471；8a :502、8b :504、8c :545、8d :622/:667、8e :679）；夹具 9 `def f9_prevention` :692-761（注释 :689；9f :738、9g :742、9h :745、9i :748、9j :751、9k :755/:758）；辅助驱动 `_drive8d` :288-325、`_drive` :328-347、`_install_stubs` :189-285。

- 夹具 4（:373-398）、5（:404-418）、7（:448-467）、8c（:508-553）、8d（:554-675）整格退役；夹具 3（:353-367）改形为「异 sm 亦直通」（`aux_sm="sm120"` × `d_sm="sm89"`：T 腿提交 1 次、D 腿提交、`_aux_pick` 恰 1 次且 `sm is None`、零 `run_generic_ab`）；夹具 6（:424-442）补 `sm` 参零传断言；夹具 9f/9h/9i/9k（:738/:745/:748/:755）退役，9g（:742）/9j（:751）保留并改注；**Q1 甲裁定：9a-9e、1、2、8a/8b/8e 保留（不退役）**。
- **夹具 8 退役边界**：8c 删 :508-553（注释起至断言结束行 `)`），不得上探 :507（8b 断言续行）；8d 删 :554-675（`# ---- 8d` 注释起至炸穿分支断言结束行），不得上探 :553、不得下探 :676（8e 注释行）；保留段为垫点与 8a/8b（:479-507）＋ 8e（:676-681）＋ `finally`（:682-685），甲形下 8a/8b/8e 仍验 `cond_cache_store` 索引行 sm 观测面（`sm` 参与写入保留，Q1-b 不触发）。8c/8d 退役连带 `_drive8d`（:288-325）整删、`_install_stubs` 的 `fail_rerun`/`leak_first`/`rerun_aux_sm` 参收窄、`main()`（:764 起）删 4/5/7 调用行。
- **删改校验方法（修订 2 计数订正，2026-12-26 现读实测）**：删前基线口径 1 `grep -cE 'rec\("([0-9])[a-z]?'` 现读为 **41**（非 43；43 是宽口径 `grep -c 'rec('`，含 `def rec` :47 与装载 `rec` :777；`^\s*rec\(` 实测 42，含 :777、不含 `def rec`——三口径不得混用，删前/删后一律口径 1）；删后 `grep -n 'rec("8c'` 与 `grep -n 'rec("8d'` 应为 0，`grep -n 'rec("8[abe]'` 仍为 3，`grep -n '_te_sm_compare_gate'` 应为 0（删前 4 行：代码 :318/:531、注释 :509/:557，删后代码与注释行一并清零），`grep -n '_drive8d'` 应为 0；`python -m py_compile tests/selftest_te_sm_adapt_v2.py` 通过；删后口径 1 计数 = 41 − 退役 19（4＝3、5＝2、7＝2、9f/9h/9i 各 1、9k＝2、8c＝2、8d＝5）+ N1-N5 新增 rec 数，施工席回流件载实测数；全册跑绿后回流件载 `N checks, N green, 0 red` 与删改后口径 1 计数对拍（设计修订 2 §6.1 校验方法 1-4）。
- 新增夹具 N1（未命中异 sm 直投：T→2001/D→1101/B→3001 顺序、零 `raise`、零 `run_generic_ab`）、N2（命中直投无盖章条目：T 腿零提交、D 腿提交、甲形断言 `observe missing` 归因行）、N3（搬运缺位/T submit RuntimeError → `run_generic_ab` 恰 1 次，`ar_te` 与否同形）、N4（`sm=` 实参归零：桩记录全部 `_aux_pick` 调用 `sm is None`）、N5（甲形观测零副作用：零递归、零删件、零写执行状态、D 腿不受影响、观测调用现位 :4064-4068 零移位）。
- 全册跑绿（exit=0）；QA 席独立复跑 + 源级 grep 断言（零 `_te_sm_rerun`、零带 `sm=` 的 `_aux_pick(` 调用、观测函数内零 `raise`/零递归/零 `os.remove(`）。

### 3.2 既有册滚更

- `tests/selftest_comfy_split_parity.py`：`split_gateway.py` PINNED 钉 `git blob sha1` LF 归一现算滚更（只滚受影响钉；`split_rules.py` 零改故其钉零滚）；P0 目录闭集无新增/删除册。
- `tests/selftest_termdom_rename.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`、`tests/selftest_pre_submit_calibration.py`：全量复跑零红。

### 3.3 真机 A-5 复跑（验证席另票，施工票不含投宿主）

- 前置门：GPU1 free 无下限；三宿主队列全空；唯一 1 次提交。
- 命中判据：2a89 命中（`ts` 刷新可观测）；1101 节点 15 字面量 `seconds=31.28`；T 腿零提交（2001 history 零新增）；产物 ffprobe duration ≈31.28 s；scalars 零漂移。
- 未命中判据：legs=[["T",2001],["D",1101],["B",3001]] 顺序；lat_s 不含 120 s aux-wait 成分；甲形时产物头部 `te_sm="sm120"` 可读（观测面验收，不作通过/失败判据）。

## 四、禁动面（禁触清单）

- `split_gateway.py`：`run_split` 分叉、`run_generic_ab`/`_ab_leg_b`/`_ab_pre_b_reclaim` 函数体、`_run_h3_three_leg` 全体、scalar_return 锚点①②③（:3907-3923/:3945-3953/:4042-4054）、`_host_sm`（:2254-2265）、`_pre_submit_calibrate`、`cond_cache_lookup`/`cond_cache_scalars_lookup`（`sm` 参仅 Q1-b 触发时除外）、`cond_fingerprint`（`split_rules.py`）本体、`rewrite_arch_suffix`、shape 判据——零改。
- split_switch 语义、鉴权两腿（keyauth / 直通腿）、看门狗——零改。
- `data/gateway_profile.json` 零改；不得新增宿主实例、不得补 sm89 的 T 声明行；宿主 ComfyUI 仓零改。
- 临时工作物只落仓根 `.scratch/<票号>/`；零提交、零重启、零杀进程、零 `/free`（施工席）。

## 五、部署硬门

- 本票施工触及 `split_gateway.py`（插件静态 import，无热重载）→ 8080 须重启装载；重启为独立部署票动作：**审计通过后才杀进程、单杀 8080、杀进程与换件在同一自包含单元**，须用户确认；本票不含重启执行与生成任务提交。
- 施工席开工前置：**用户裁定已落位（2026-12-26）：Q1 甲、Q2 ①现位保留（Q1-a/Q1-b 不触发、Q3 保留）**；复审席再复审修订 2 设计＋票通过后方可开工。复审通过前施工席停手，不得按倾向自定。

## 六、回流要求

- 施工回流件落 `.collab/returns/engineer/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-eng-return.md`：改动文件清单＋行号、夹具改形对照（退役/改形/新增）、自测与既有册跑数、grep 断言读数、Q1 裁定落位方式；验收线只验「分段跑通＋命中直投＋产物」，不验「适配生效」。

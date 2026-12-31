# VRAM-RETIRE-A5 补证唯一提交失败归因（2026-12-26）

- 归因席：a5-t-declare-attribution（只读归因；零改文件仅本报告除外、零重启/杀进程、零提交请求、零 /prompt 探测）
- 仓根：`C:/Work/Projects/token-ledger-proxy`
- 被归因件：`.collab/evidence/VRAM-RETIRE-A5-DEPLOY-20261226.md`（6,816 B，md5 `6f3b6b1c67f6d0c9d549bddfca7a23b4`，现读复算一致）
- 败因册：`.work/comfy-split-leg/task-errors-2026-12-26.jsonl` 唯一行 `{"ts": "2026-12-26 07:13:22", "prompt_id": "b8617da08c304062848ae690a1f4627e", "arm": "submit_rejected", "error_class": "RuntimeError", "error_head": "no alive auxiliary host declaring T within 120s"}`；计量册 close `outcome=error, lat_s=120.3, legs=[]`（submit ts=1798240282＝07:11:22，close ts=1798240402＝07:13:22）。

## 〇、结论先行（一句话根因）

**根因＝TE-SM-ADAPT（fa7227b）预防层 sm 钉定与现行拓扑的结构性不相容，命中路径经比对关「无盖章旧缓存条目 → 适配重跑」被迫进入 sm 钉定 T 安置，而唯一 T 宿主 2001 为 sm120、D 宿主 1101 为 sm89——`_aux_candidates("T", sm="sm89")` 候选集恒空，120 s 等待后按设计炸穿。非 2001 声明面失效、非冷启动、非退役改动。**

定谳判据（四面并读）：① 2001 现读 TCP alive、`/system_stats`/`/queue`/`/history` 均 HTTP 200，进程 75644 自 2026-12-24 19:59:08 在岗（早于 8080 换件 07:10:16 约 11 h）；② `data/gateway_profile.json`（mtime 2026-12-24 10:29:49，未被退役 diff 触碰）hosts 声明面完备：T→2001 services=["T"]、gpu_uuid→sm120；D→1101 services=["D"]、gpu_uuid→sm89；③ 退役工作树 diff 对 `_aux_pick`/`_aux_candidates`/`_aux_declares`/`_te_sm*`/`_host_sm`/`cache_hit`/`cond_cache_lookup` 八个锚点 grep 命中 **0**（hunk 仅 `_calibrate_vram_or_reject`/`_pre_submit_calibrate`/RAM 分流/准入自检删除/`_lane_alive` 邻域注释两行）；④ 2a89 索引 `ts` 现读 **1798240282 ＝ 本轮 submit ts**（index.json mtime 07:11:22.564），证明 `cond_cache_lookup` 在本轮**实际命中**——故失败不在「命中未达成」而在命中后下游。

## 一、失败链逐环（代码锚点）

全部锚点现读自 `gateway/plugins/comfy_split/split_gateway.py`（行号为当前工作树）与 `split_rules.py`。

| 环 | 锚点 | 行为 |
|---|---|---|
| 1. 派发 | `run_split` :35-39 | 配方带 `cond` → `run_generic_tsplit` |
| 2. 指纹 | `run_generic_tsplit` :3822-3834 | `cond_cache_switch_face()` True（`plugin_declaration.json` `cond_cache.value=True`）→ `cond_fingerprint(g, cond)` 算 cfp → `cond_cache_lookup(cfp)` |
| 3. 命中 | `cond_cache_lookup` :3549-3551 | 2a89 条目 keys 两枚落盘件 `isfile` 全中 → **命中、锁内刷新 `ent["ts"]=int(time.time())` 并落盘**。现场 ts=1798240282 与 submit ts 逐值相等、index mtime 07:11:22.564＝submit 07:11:22——本环**已发生**，非 miss。 |
| 4. 命中消费 | `run_generic_tsplit` :3835-3854 | `hit` 键集 {negative,positive} 与 `refs`（KSampler 节点 9 的 `positive`/`negative`，`split_rules.COND_INPUT_KEYS` :111）同集 → 复制两枚保温件至 `EMBEDS` → `cache_hit=True`；`_scalar_return` 路径 `_scalars_to_rewrites(cond_cache_scalars_lookup(cfp), _shape_edges)`：索引 `scalars={"15.seconds": 31.28}` 与 shape 边 `15.seconds`（节点 15 `EmptyMiniMaxMusic3LatentAudio.inputs.seconds` 连线至节点 13 `MiniMaxMusic3TextEncode`，属 cond 闭包 → 跨腿边）对拍通过。**命中路径在代码上确实跳过 T 安置（:3871 `if not cache_hit:`）**——但只跳过「初次」安置。 |
| 5. 比对关 | :4064-4068 → `_te_sm_compare_gate` :3732-3774 | D 腿 `_submit` 前比对：`_te_sm_declared_ok(cond_dst, d_sm="sm89")` 逐枚读保温件头部 `__metadata__.te_sm`（`_read_te_sm` :3646）。**2a89 保温件是 2026-12-25 15:23（VERIFY7，8080 PID 87764 启动 15:11:54、HEAD ba3fe8e）写入的，fa7227b（18:40:05，盖章 `_stamp_te_sm` :3672 入码）尚未装载** → 保温件头部无 `te_sm` → `_read_te_sm` 返 None → `_te_sm_declared_ok` False。配方 `ar_te=True`（闭包含 `MiniMaxMusic3TextEncode` ∈ `AR_TE_CLASSES`，`split_rules.py` :136-140）→ `allow_rerun=True` → 删当发件、递归 `run_generic_tsplit(..., _te_sm_rerun=True)`（:3773）。 |
| 6. 重跑跳命中 | :3822-3834 | `_te_sm_rerun=True` → `hit = None`（:3833-3834 显式跳过命中侧 lookup）→ `cache_hit=False` → 落未命中路 T 安置。 |
| 7. sm 钉定 | :3869-3884 | `_ar_te=True` → `_d_sm = _host_sm(lane.host)`：lane 宿主 D（1101）→ `gpu_uuid` join `gpus` 行 → **`sm89`**（`_host_sm` :2254-2265）→ `aux = _aux_pick("T", sm="sm89")`。 |
| 8. 候选恒空 | `_aux_candidates` :2218-2226 | `_aux_declares(h,"T")`（:2198-2202：非 D 声明、含 "T"）∪ `_host_row_sm(h)=="sm89"`。全档案仅一枚 T 声明行 2001，其 sm=sm120 → **候选集恒空**（非瞬时：档案静态、2001 自 12-24 在岗、8080 换件不触档案）。 |
| 9. 120 s 炸穿 | `_aux_pick` :2237-2251 | 每 0.5 s（`_LANE_PROBE_S`）`_profile_refresh()` + 候选扫描 + `_lane_alive`（`_probe_tcp` 0.35 s TCP 在场性 :4612-4615/:5521-5531）全空 → `deadline = now + _AUX_WAIT_TIMEOUT_S`（`GATEWAY_AUX_WAIT_TIMEOUT_S` 缺省 120，:2187-2195）到期 → `raise RuntimeError("no alive auxiliary host declaring T within 120s")`。 |
| 10. 炸穿冒泡 | :3885-3891 | `_te_sm_rerun`/`_ar_te` 在位 → `raise`（不落 `run_generic_ab` 两腿兜底——TE-SM-ADAPT 设计定谳）→ worker 既有 `except Exception` 硬失败出口 → 败因册 `submit_rejected` / 计量 close `error, lat_s=120.3, legs=[]`。07:11:22 + 120 s ≈ 07:13:22，与败因册时刻吻合。 |

**「声明 T」探测的真实语义**：报错文案中的 "declaring" 指**档案 `services` 声明 + sm 过滤**（`_aux_declares` + `_host_row_sm`），不是对 2001 发 HTTP 声明查询。`_lane_alive` 只做 TCP connect 探活，不读任何宿主声明端点。2001 进程在岗与否在本轮均不影响候选集——候选集在扫描前即被 sm 过滤清空。

## 二、核心疑问回答：命中路径为何还要「声明 T」？

- **初次命中路径不探测 T**：`if not cache_hit:`（:3871）包住全部 `_aux_pick("T")` 调用，VERIFY8 命中时 `lat_s=4.0` 即此路径实证（证据 `.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY8-20261225.md`：legs=[["D",1101],["B",3001]]、2001 history 零新增）。
- **但命中路径在 D 腿前仍过比对关**（:4064，命中/未命中共用段体），而比对关对**无盖章旧条目**的处置不是直通，而是**适配重跑**——重跑以 `_te_sm_rerun=True` 复用未命中路，**跳过命中侧**（:3833-3834），于是重新进入 T 安置，且按 ar_te 钉 D 宿主 sm。声明探测在命中路径上**不是多余关口**（是比对关的既定处置），但在「D/T 不同 sm 拓扑 + 旧条目无盖章」组合下，它把本应 4 s 的命中发变成恒炸穿——这是 TE-SM-ADAPT v3 设计 §五/§148 已预见的炸穿臂（`.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md` :148「现行拓扑（D=1101 sm89、T=2001 sm120）下 music3 分段 → 预防层无同 sm 候选炸穿（v1 §五承接）」），本轮是该臂在**命中侧**首次实弹触发（VERIFY7/8 时 fa7227b 未装载，比对关/盖章/预防层均不存在）。

## 三、逐面取证

### 3.1 声明探测代码定位（归因面 1）
- 函数：`_aux_pick(seg, preferred=None, sm=None)` :2229-2251；`_aux_candidates(seg, sm=None)` :2218-2226；`_aux_declares(h, seg)` :2198-2202；`_host_row_sm(h)` :2205-2215；`_host_sm(host)` :2254-2265；`_lane_alive(url)` :4612-4615 → `_probe_tcp(url, timeout=0.35)` :5521-5531。
- 超时：`_aux_wait_timeout_s()` :2187-2192，`GATEWAY_AUX_WAIT_TIMEOUT_S` 缺省 120.0 s，模块级 `_AUX_WAIT_TIMEOUT_S` :2195；轮询 `_LANE_PROBE_S=0.5` :4609。
- 调用点：T 安置唯一生产调用在 `run_generic_tsplit` :3880/:3882/:3884（`if not cache_hit` 内）；另 :2375 `_aux_pick("V")`、:4177 `_run_h3_three_leg` 的 `_aux_pick("T")`（无 sm，H3 路）、:4286 `_aux_pick("V", preferred=aux)`。本轮走 :3882（`sm=_d_sm`）。
- 探测与 cond 缓存命中关系：命中时初次安置被跳过（:3871），但比对关（:4064）不区分命中/未命中；无盖章命中条目触发适配重跑后，命中侧被显式跳过（:3833-3834），重跑进入 sm 钉定安置——即「命中还要声明 T」的唯一通道。

### 3.2 2001 声明面现状（归因面 2）
- 只读 HTTP 探测（归因席现行，零提交）：`2001 /system_stats` HTTP 200、`2001 /queue` HTTP 200、`2001 /history` HTTP 200；TCP connect 2001/1101/3001 均 alive。
- 进程：2001 PID 75644，启动 2026-12-24 19:59:08（现读 `Get-Process`）；1101 PID 22464（12-25 15:56:27）；3001 PID 61892（12-22 23:59:47）；8080 PID 83740（12-26 07:10:16）。四端口 LISTENING 现读一致。
- 档案：`data/gateway_profile.json` mtime 2026-12-24 10:29:49、10,766 B，现读 hosts/gpus 声明面完备（§〇判据②）。网关读侧锚点：`env.PROFILE_PATH` 缺省 `data/gateway_profile.json`（`env.py` :24-25）→ `_profile_refresh()` :216-272（mtime/size 守卫热读，失败保留上次面）→ `_profile_apply` :178-186 载入 `_HOSTS`。**2001 声明面零缺失、零超时、零不含 T**——「not alive」纯属 sm 过滤后的候选空集表象，报错文案不区分「无声明行」与「有声明行但 sm 不符」。
- 排除：端点不存在 ✗（三端点均 200）；超时 ✗（TCP 探活 0.35 s 即通）；声明内容不含 T ✗（`services=["T"]`）；auxiliary 集合缺 2001 ✗（`_HOSTS` 含 T 行）；冷启动 ✗（2001 在岗 11 h）。

### 3.3 退役改动是否触及声明面（归因面 3）
- 工作树脏面 `git diff HEAD -- gateway/plugins/comfy_split/split_gateway.py`：475 行变更、10 个 hunk，全部落在 `_hot_lookup`、`_calibrate_vram_or_reject`、`_pre_submit_calibrate`、`_lane_alive` 邻域注释（两行删除）、`_samecard_gate_note` 注释、`_tier_last_good`/`_tier_door_lines`/`_want_ttl_s`/`_want_door_lines`、`_ram_admission_or_reject`、`_yield_reclaim` 等准入/门面面。grep `_aux_pick|_aux_candidates|_aux_declares|_te_sm|_host_sm|cache_hit|cond_cache_lookup` 在 diff 中命中 **0**。
- `safety_lines.py`（10 行）/`gateway_safety_lines.yaml`（13 行）仅摘 `d_floor_mib` 显存腿；`data/gateway_profile.json` 零 diff。
- **判据定谳：声明面函数体零改动。** 失败与 VRAM 准入拒发腿退役**不触及**。本轮 8080 换件加载的退役代码在提交路径上未改变任何声明/比对/命中行为；炸穿机制由 fa7227b（12-25 18:40:05 入链，HEAD `fa7227b`）引入，属换件前既有代码隐患——更准确地说，是 fa7227b 在**现行 D/T 不同 sm 拓扑 + 存量无盖章缓存条目**组合下的既定炸穿臂首次命中侧实弹触发，不是环境瞬时（候选集由静态档案决定，与时点无关）。

### 3.4 换件时序因素（归因面 4）
- 07:10:16 新 PID 83740 拉起（晚于代码 mtime 07:06:13，加载退役后代码 ✓）；07:11:22 提交（启动后约 66 s）；07:13:22 炸穿（提交后 120 s）。
- 冷启动窗口**排除**：声明发现走 `_profile_refresh()`（os.stat 守卫热读，失败保留上次面，:216-272），无注册/心跳/延迟注册机制；`_HOSTS` 在 import 时首读（:275-279）。2001/1101/3001 均非新拉起（§3.2）。启动日志 `data/ledger-service.log` 末行即 07:10:17 `ledger service started ... pid=83740`，无 profile degraded/rejected 行。120.3 s 的 lat_s 全部由 `_aux_pick` 等待窗解释，与冷启动无关。

### 3.5 VERIFY8 先例对照（归因面 5）
| 维度 | VERIFY8（12-25 15:33，成功） | A5（12-26 07:11，失败） |
|---|---|---|
| 8080 PID/启动 | 87764 / 15:11:54 | 83740 / 07:10:16 |
| HEAD | `ba3fe8e`（15:20:57） | `fa7227b`（18:40:05）为基线 + 退役脏面 |
| TE-SM-ADAPT（fa7227b） | **未入链**（18:40 后）→ 无盖章、无比对关、无 sm 钉定 | **在岗** → 比对关 + 适配重跑 + sm 钉定全在岗 |
| 2a89 条目 | VERIFY7 15:23 写入，ts 刷新 1798183435→1798183997（命中实证） | 同一无盖章条目，ts 刷新 1798183997→1798240282（命中实证，§3.1 环 3） |
| 路径 | 命中 → `cache_hit=True` → D/B 直投，lat_s=4.0 | 命中 → 比对关判无盖章 → 适配重跑 → sm89 钉定 → 候选恒空 → 120 s 炸穿 |
| 2001 状态 | 在岗（history count=4 零新增） | 在岗（history count=11 零新增） |

**差异唯一决定性变量＝fa7227b 装载**。VERIFY8 的「命中不投 T 腿」在 fa7227b 之前成立；fa7227b 后，命中侧旧条目（无 `te_sm` 盖章）经比对关改走适配重跑，而适配重跑的 T 安置在 D/T 不同 sm 拓扑下恒无候选。VERIFY7（未命中路）同理：若以 fa7227b 代码重跑未命中路，初次安置即 `_aux_pick("T", sm="sm89")` 恒炸穿——即现行拓扑下 music3 分段**无论命中与否**均不可执行（设计 §148 已定谳此炸穿臂，但当时验收拓扑前置「D/T 同 sm 宿主组合」未行使，见设计 :162）。

## 四、根因定谳

**代码缺陷（设计内既定炸穿臂 × 拓扑不相容 × 存量无盖章条目三重叠加），非配置缺失、非冷启动时序、非环境瞬时。** 具体定性：

1. **拓扑不相容（主因）**：现行档案 D=1101（4090，sm89）与 T=2001（PRO 5000，sm120）不同 sm；TE-SM-ADAPT 预防层对 ar_te 配方按 D 宿主 sm 钉定 T 安置（:3882），唯一 T 声明行 sm 不符 → 候选集恒空。设计 v3 §148 已预见此炸穿，但验收拓扑前置（D/T 同 sm 组合）从未行使，炸穿臂在生产拓扑上常态化。
2. **存量无盖章条目（触发因）**：2a89 保温件由 fa7227b 装载前写入，头部无 `te_sm`；比对关对 ar_te 无盖章处置为适配重跑（:3758-3773），重跑跳过命中侧（:3833-3834），把命中发推入主因 1 的恒炸穿路径。若条目带 sm120 盖章，比对关判不等（sm120≠sm89）同样走适配重跑——故**仅靠重写盖章不能救**，除非盖章值等于 D 的 sm89（但该条目实际由 2001 sm120 产出，盖章 sm120 才是真实值，比对关仍判不等）。
3. **命中侧无豁免（放大因）**：比对关对命中侧与未命中侧同形处置；设计 §二-5 未为「命中侧 scalars 已在册、TE 产物可复用」设豁免。VERIFY8 时无此关卡，命中侧 4 s 直投。

与退役票关系：**不触及**（§3.3 判据）。VRAM 准入腿退役（GPU1 free 9959 MiB < 旧地板 16384 的条件窗）在本轮提交路径上根本未被行使——任务在 T 安置阶段即炸穿，未走到 D 腿 `_pre_submit_calibrate` 的 VRAM/RAM 分流面。A-5 的核心验收点（低显存下命中）因 TE-SM-ADAPT 炸穿臂而未被验证，与退役改动本身无关。

## 五、修复建议（归因席只给建议，定案归架构席）

1. **拓扑面（首选，需架构裁）**：为 D 宿主（sm89）补一枚同 sm 的 T 声明宿主，或将 D lane 改指 sm120 宿主，使 ar_te 预防层有同 sm 候选。属部署/档案动作，非代码修复；补位前 music3 分段在现拓扑下按设计恒炸穿，不应重复提交验证。
2. **比对关命中侧豁免（需架构裁）**：评估命中侧（cond_cache 已命中且 scalars 在册）是否应跳过 te_sm 比对关——命中侧 TE 产物来自缓存而非当发 T 腿，D 消费入口比对的「当发声明」语义在命中侧不成立；若豁免，命中路径恢复 VERIFY8 形制（4 s 直投）。须先裁「命中侧缓存条目 sm 观测面（索引行 `sm`，当前 2a89 无此键）是否可作比对输入」——现行比对关只读头部声明（:3646-3670），索引行 sm 只写不读（设计 §二-6）。
3. **无盖章旧条目处置（需架构裁）**：评估对 fa7227b 前写入的存量条目是否一次性重盖章/重建（重跑 T 腿写入新条目）——但注意 §四-2：重盖章值只能是真实产出宿主 sm（sm120），比对关仍判不等；故单靠重盖章不能闭环，必须与 1 或 2 组合。
4. **报错文案区分（可选）**：`_aux_pick` 超时文案不区分「无声明行」与「有声明行但 sm 不符」，建议架构评估是否在超时归因行补候选过滤读数（声明行数 / sm 过滤后候选数），避免后续归因重复误判为宿主失活。
5. **禁自证式重跑**：在 1/2 任一裁决落地前，禁止以现拓扑重复 A-5 提交——候选集恒空，120 s 炸穿是确定性结果，非偶发。

## 六、补证重跑前置条件

**前置条件一句话：先由架构席裁定并落地 §五-1（同 sm T 宿主拓扑）或 §五-2（命中侧比对关豁免）之一，并以 fa7227b 后代码重新写入带 `te_sm` 盖章的 2a89 条目（或确认豁免路径下旧条目可直投），再按 A-5 原判据（GPU1 free < 16384 MiB、三宿主队列全空、唯一 1 次提交）重跑。**

在前置条件未闭合前，VRAM-RETIRE-A5 维持「换件成功、A-5 未全绿、挂账」状态；退役施工本身的 QA 验收（`.collab/audits/QA验收-VRAM准入拒发腿退役-施工-20261226.md`）不受本归因影响。

## 附：取证清单（只读）

- 现读代码：`split_gateway.py` :178-186/:216-279/:2187-2251/:2254-2265/:3527-3573/:3646-3724/:3732-3774/:3816-3891/:4064-4068/:4612-4615/:5521-5531；`split_rules.py` :111/:136-140/:1019-1044/:1160-1186/:197-223；`env.py` :24-25/:102-103。
- 现读配置：`data/gateway_profile.json`（hosts/gpus/comfy_root）、`gateway/plugins/comfy_split/plugin_declaration.json`（cond_cache.value=True、split_switch.value=True）。
- 现读运行态：`netstat` 四端口 LISTENING（8080=83740、1101=22464、2001=75644、3001=61892）；`Get-Process` 四 PID 启动时间；2001 `/system_stats`、`/queue`、`/history` HTTP 200（只读 GET，零 `/prompt`）；TCP connect 三宿主 alive。
- 现读账本：`.work/comfy-split-leg/cache/cond_cache/index.json`（2a89 ts=1798240282、keys 两枚落盘件 isfile=True、scalars={"15.seconds":31.28}、无 sm 键；index mtime 07:11:22.564）；`.work/comfy-split-leg/facade_task_metering.jsonl` 末两行（submit/close）；`.work/comfy-split-leg/task-errors-2026-12-26.jsonl` 唯一行；`data/ledger-service.log` 末行。
- 现读历史：`git log` fa7227b（2026-12-25 18:40:05）/ ba3fe8e（15:20:57）；`git diff HEAD` 退役脏面 10 hunk + 声明面锚点 grep 0 命中；`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-VERIFY8-20261225.md`、`.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md` :104/:148/:162。
- 零写入自证：归因席除本报告外未写任何文件；未重启/杀任何进程；未发任何提交请求（仅只读 GET 探测 2001 三端点）。

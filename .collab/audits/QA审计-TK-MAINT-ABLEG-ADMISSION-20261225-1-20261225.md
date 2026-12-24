# QA 审计：TK-MAINT-ABLEG-ADMISSION-20261225-1（AB 两腿准入时序）

- 审计席：QA 席（ableg-admission-qa）
- 审计日期：2026-12-25
- 仓库 HEAD（现读）：`aa9edc7`（`git rev-parse --short HEAD` 实测，与任务书一致；工作树存在未提交件，不影响本审计锚点现读）
- 审票对象：`.collab/tickets/TK-MAINT-ABLEG-ADMISSION-20261225-1-ab-leg-admission-sequence.md`（15,093 字节 / 102 行）
- 参照基线（全部独立现读，未转述架构席回执）：`.collab/architect/设计-AB两腿准入时序-20261225.md`（18,352 字节）、`.collab/evidence/AB-LEG-ADMISSION-SEQUENCE-20261225.md`、`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md`；`gateway/plugins/comfy_split/split_gateway.py` 现读行号；`tests/selftest_pre_submit_calibration.py`、`tests/selftest_bridgecid_gateface.py`、`tests/selftest_termdom_rename.py` 现读；`.scratch/TK-MAINT-HFREE-VURL-20261224-1/533v3-requests.json` 现读；宿主 `C:\Work\ComfyUI-cu130\ComfyUI\main.py`、`server.py`、`nodes.py`、`folder_paths.py` 现读。
- 审计性质：只审、不改票件、不施工、不 commit、不派发他人。未启动任何生成任务。

## 结论：带条件通过（Conditional Pass）

票面四项落点、旗标消费 (a) 处置与否决 (b) 的论证、八挂点计数、零 diff 钉与 §③-4 真机判据口径均与现码 / 设计件 / R3 证据对得上，**可施工**；但存在 **3 项中级问题 + 2 项低级问题**，须按「施工前订正清单」由架构席订正票面（或施工席按订正口径施工并在回执中逐项闭合）后方可宣告施工完成。问题面集中在：**既有测试册的波及面未被票面写域与验收格覆盖**（bridgecid 册 G-B1 臂① `len(cap)==2` 钉与 termdom 册假 `_wait`/`_submit` 桩形制），而非设计错误。

问题分级：**中 3 / 低 2**。无阻断级（票面无不可施工的硬伤）。

---

## 逐项核对结果

### 1. 落点行号与现码一致性 — 通过

| 锚点 | 票面 / 设计钉死 | 现读核对 |
|---|---|---|
| `run_generic_ab` 定义 | :2250 | 现读 :2250 ✓ |
| A 段 `_wait` | :2357 | 现读 :2357 `ah = _wait(dit_url, apid)` ✓ |
| 落点区间 | A 段 `finally` 闭合 :2367（`_seg_release(apid)`）与搬运段 `if bridge == "img":` :2368 之间 | 现读 :2367 `_seg_release(apid)`、:2368 `if bridge == "img":` ✓ 两行相邻，插入唯一 |
| 搬运段三条 `run_passthrough` 早退 | :2391 / :2396 / :2401 | 现读 :2391（face 缺位）、:2396（源缺位）、:2401（copy 失败）✓ |
| A 段 `_pre_submit_calibrate` | :2343 | 现读 :2343 ✓ |
| `_ab_leg_b` 签名与 B 校准 | `_ab_leg_b(job, recipe, b_path)` :2184、校准 :2193 | 现读 :2184 签名无 `dit_url`、:2193 `_pre_submit_calibrate("B", aux_url, bg)` ✓ |
| tsplit 共用入口 | `run_generic_tsplit` :3444、D `_wait` :3704、调 `_ab_leg_b` :3747 | 现读 :3444 / :3704 / :3747 均在 ✓ |
| h3 `_free(aux_url)` | :3842 | 现读 :3842 ✓ |
| `run_generic_tsplit` / `_run_h3_three_leg` / `run_passthrough` 起始 | :3444 / :3762 / :3934 | 现读三行均在 ✓ |

射程论证成立：`_ab_leg_b` 签名确实无 `dit_url`，且 tsplit :3747 共用该入口；把回收腿放进 `_ab_leg_b` 须扩参污染 tsplit。落 `run_generic_ab` 内 `dit_url`（:2263 `(lane or {}).get("url") or D_URL`）与 `lane` 均在作用域，签名零扩论证成立。

### 2. 空 prompt 消费腿形制 — 通过（含低问题 L-1）

- 取证件在册：`.scratch/TK-MAINT-HFREE-VURL-20261224-1/533v3-requests.json`（851 字节）现读在位。图体与票 §②-1 逐字一致：`EmptyLatentImage` 64×64 `batch_size: 1` → `SaveLatent`（`samples: ["1", 0]`），仅 `filename_prefix` 由取证件 `latents/hfree-evidence-533v3/` 换为网关自定 `latents/ab-pre-b-reclaim/`，属票面声明的网关自定前缀，差异有据。取证件 `console_tail_after` 读数 `Prompt executed in 0.09 seconds` 与票面「0.06–0.09s」口径相符；`ws_before` 1,222,041,600 → `ws_after` 689,917,952（回落 ≥ 1 GB），消费生效证据成立。
- 宿主语义现读：`server.py:1294-1314` `/free` 仅 `set_flag("unload_models"/"free_memory", …)` 置旗标、返 200；`main.py:435-447` 旗标消费在 prompt 完成分支（`flags = q.get_flags()` → `unload_all_models()`）——票面与设计件的旗标消费时序表述成立，空 prompt 消费腿是必要条件。
- `_submit` / `_wait` 签名现读：`_submit(base, graph, cid, front=False)` :1854；`_wait(base, pid, timeout=3600)` :1979，返 `h[pid]` 且终态判据 `status_str != "success"` 即 raise——票 §③-2 消费腿终态判据「`status_str == "success"`」与现码一致。`_free(base)` :2004–2008 异常吞并（`except Exception: pass`），票 §②-1「`_free` 异常吞并归因后仍进消费」对本体无包裹需求的表述成立。
- `_submit_cid(name, url)` :4548：名缺位走 `_URLS` 反查，仍缺位 raise「缺位不猜」。票 §②-1 步骤 3「cid 走既有 `_submit_cid`、缺位不猜」与现码一致；但见低问题 L-1。
- 消费腿不入 `job.legs` / `_seg_register` / gauge 两读：与代码结构自洽。`job.legs` 是 `_post_failure_unload`（:3978，`_LEG_RECOVERY` 投影）失败回收路由面，消费腿入册会污染失败回收；`_seg_register` 是桥订阅面；`_gauge_pre` / `_weight_gauge_register` 样本面向装载窗——消费图零模型装载，入 gauge 无标的。票面不变量钉法成立。
- SaveLatent 命名律现读：`nodes.py:546` `file = f"{filename}_{counter:05}_.latent"`；`folder_paths.py:556-557` `subfolder = dirname(prefix)`、`filename = basename(prefix)`；`folder_paths.py:569-574` 目录已存在时 counter 取已存同名族最大值 +1，首发 counter=1。票 §②-1 步骤 5 推定落盘名 `COMFY_OUT/latents/ab-pre-b-reclaim_00001_.latent` 与设计 §四.4 推定律一致，但见中问题 M-3（残留 counter 漂移）。

### 3. 旗标消费处置 (a) vs 否决 (b) — 通过

- (b) 否决论证成立：`_calibrate_vram_or_reject`（:1765）是八挂点共用显存腿，`min(free.items(), …)` 全机最小 free 对 `_d_floor_mib()`（:1777-1778）判据，豁免须穿过 `_pre_submit_calibrate` 签名改安全线口径；且 `/free` 已发 ≠ 已消费（旗标语义现读确认），豁免臂把「旗标挂起」当「已卸载」确为假绿源。设计 §四.1 / 票 §①-2 否决理由成立。
- (a) 消费失败处置成立：票 §②-1 失败处置（`try/except Exception` → 具名归因 print → 不 raise → 照常进搬运 → `_ab_leg_b`）与 `_post_failure_unload` :3985-3986「回收腿禁成第二失败源」同律；与 `_pre_submit_calibrate` :1799 标定腿「永不成为第二失败源」现制一致。回收腿失败时 B 段显存腿照常诚实拒发（`unlock_ref="waterline"`），回收腿不改变 B 段判据口径——炸穿律边界自洽。
- `_pre_submit_calibrate` 内部零改成立：现读 :1806 显存腿先行、:1810 `_free(host_url)`、:1818 注释「显存腿首检在岗，复检不重判」在位；票 §①-3 / §⑤ 零改声明与现码一致。
- G5 两臂拆分可施工：`tests/selftest_pre_submit_calibration.py` G5 格现读 :273-286，`rec("G5 vram reject: no /free action", not inj.free_calls)`（:285）系注入 `_cal(["V"], …)` 直调 `_pre_submit_calibrate` 的入口行为断言——臂 (i) 保留原意改名成立；臂 (ii) AB 衔接格需新写（注入面 `_Inject` :92-156 覆盖 `_free`/`_submit`/`_gpu_free_mib_by_uuid`/`avail_phys_gb`/`_PRE_SUBMIT_RECHECK_S`/`time.sleep`，但未 stub `_wait`、`run_generic_ab` 的图构/搬运面——新格须自建 `run_generic_ab` 驱动桩或直测 `_ab_pre_b_reclaim`，票 §②-2「现读定夺」授权成立）。
- G1 static 八挂点计数成立：现读 `_pre_submit_calibrate(` 调用点恰 8 处（:2193 / :2343 / :3558 / :3682 / :3789 / :3868 / :3900 / :3945），G1 格 :194-200 `len(calls) == 8` 钉死；新函数不新增 `_pre_submit_calibrate(` 调用，计数恒 8 不受影响。新增 `_free` / `_submit` 调用不进入该计数（计数谓词为 `_pre_submit_calibrate(` 前缀）。

### 4. 八挂点计数与零 diff 钉可机械验收 — 通过（含中问题 M-1）

- §③-3 零 diff 钉形制可机械验收：`git diff aa9edc7 -- …split_gateway.py | grep -E "^@@.*(run_generic_tsplit|_run_h3_three_leg|run_passthrough)"` 零命中是可执行的函数体零改判据；写域三处（调用行 + 新函数定义 + 消费图常量）边界清晰。
- 但票面写域与验收格**未覆盖既有册的波及面**：见中问题 M-1（bridgecid 册 G-B1 臂① `len(cap) == 2` 钉）与 M-2（termdom 册假 `_submit`/`_wait` 桩形制）。施工后若仅跑票 §③-1/2 列册，上述册将静默红而票面判绿——波及面须补入 §② 写域（tests 滚更面）与 §③ 验收格。

### 5. §③-4 真机重验判据可执行性 — 通过（含低问题 L-2）

- 前置门 GPU1 free ≥ 16,384 MiB 与 R3 §2 前置门读数（GPU1 free 18,521 MiB）同口径；R3 拒发时刻 GPU1 free 5,049 < 地板 16,384 与 admission 台账尾行对拍。判据 (a)–(d) 锚点（配方判 scalar_return / T 腿 `912<n>` 探针 / D 腿节点 15 `seconds` 改写 ≠ 120.0 / flac 时长容差 2s）与 R3 §4 判据表同源。
- 路由前提现读确认：`run_split` :2158-2170，`recipe.get("cond")` 才走 `run_generic_tsplit`，无 cond 走 `run_generic_ab`——R3 实跑走 AB 兜底（`legs=[["A", 1101]]`），本票只修 AB 兜底的真机判据与缺口对应；tsplit 主路的 D→B 同形缺口另案（票 §⑤ / 设计 §六.1）登记成立。
- 「台账无 `role:"B"` waterline 拒行、metering `legs` 含全腿」判据与 R3 §3.1 拒发行形制对应，可执行。施工席不启动生成任务、真机判据挂账候测试席的纪律与派单纪律一致。
- cond_cache scalars 命中侧炸穿口径：票 §③-4 (d)「无 ShapeHardFail」与 mediaprofile 删闸收口后现势（`_run_h3_three_leg` / tsplit 入口 ShapeHardFail 硬失败出口）对应；但见 L-2。

---

## 问题清单

### 中级问题（须施工前订正 / 施工回执逐项闭合）

**M-1（波及面遗漏）bridgecid 册 G-B1 臂① `len(cap) == 2` 钉将被回收腿击穿。**
现读 `tests/selftest_bridgecid_gateface.py:276-277`：`run_generic_ab` 提交臂①断言 `len(cap) == 2` 时才落 `("ab-D", cap[0][1], "D"), ("ab-T", cap[1][1], "T")`，否则整臂落 `("ab", None, None)` → G-B1a 判红。回收腿新增一发 `_submit(dit_url, …)` 后 cap 恒为 3（A 腿、消费腿、B 腿），该钉自动红。票 §② 写域 tests 面只列 `selftest_pre_submit_calibration.py` G5 滚更 + 新 AB 衔接格，§③-1 验收格只跑 pre_submit_calibration 册——bridgecid 册不在波及面清单。**订正要求**：票 §② tests 写域补 `selftest_bridgecid_gateface.py` G-B1 臂①滚更（cap 顺序 A→消费→B、消费腿 cid 亦为 `_submit_cid` 同值、`front` 默认 False 直证）；§③-1 验收格补跑 `python tests/selftest_bridgecid_gateface.py` 全绿。

**M-2（波及面遗漏）termdom 册假 `_submit`/`_wait` 桩对消费腿二节点图无分支。**
现读 `tests/selftest_termdom_rename.py:1234-1261` `_cc_install_stubs`：假 `_submit` 按 `_seg_of(graph)` 记账（仅 T/D 分支落盘），假 `_wait` 按 `pid.split("-")[1]` 解析段，消费腿提交后 `_wait` 会落入段解析假定（`pid-" + seg + "-" + cid` 形制）。若施工后该册跑 `run_generic_ab`（:2090 起多处），回收腿的 `_submit`/`_wait` 计数与段解析须核查。**订正要求**：票 §③-1 验收格补跑 `python tests/selftest_termdom_rename.py` 全绿（全量 4064 行册，属波及面复跑）；施工席回执须登记该册滚更结论（零改可跑 / 桩形制随滚），禁静默跳过。

**M-3（清理推定名 counter 漂移）best-effort 清理只删 `_00001_.latent`。**
现读 `folder_paths.py:569`：目录已存在同名族时 counter 取已存最大值 +1——若清理失败（`os.remove` 异常吞并）或回收腿并发 / 上一轮残留，下一轮落盘 counter 漂移为 `_00002_.latent` 等，票 §②-1 步骤 5 只删 `_00001_.latent` 将漏删残留件。票面以「瞬时件残留是缓存面噪音」定性可接受（非正确性问题），但 §③-2 存在性断言未钉清理行为。**订正要求**：票 §②-1 步骤 5 补一句「counter 漂移时漏删属可接受噪音、禁扫盘枚举补偿」并入设计 §四.4 定性；或改删以 `os.path.join(COMFY_OUT, "latents")` 目录逐名点验后删（禁扫盘枚举律冲突——**审计倾向前者订正声明**，保持禁扫盘律不变）。

### 低级问题（施工回执登记 / 票面尾段订正即可）

**L-1（`_submit_cid` 失败面未声明）消费腿 `_submit_cid` 缺位 raise 的归因路径。**
现读 `_submit_cid` :4548-4555：宿主名与 `_URLS` 反查双缺位时 raise RuntimeError，回收腿 `try/except` 吞并归因后不 raise、照常进 B 段——行为成立，但票 §②-1 步骤 3 只写「缺位不猜」，未声明「cid 缺位 → 消费腿整体跳过、归因行在场」这一结果。**订正要求**：票 §②-1 步骤 3 尾补「`_submit_cid` 双缺位 raise → 落入步骤 4 失败处置臂（具名归因、不 raise）」，与 AB 衔接格 ③ 吞并臂同口径。

**L-2（§③-4 判据表述精度）「全腿（A/B 或 T/D/B）」与射程不完全对齐。**
本票只修 `run_generic_ab`，真机若走 tsplit 主路（`recipe.cond` 在位），回收腿不触发，`legs` 含 T/D/B 属 tsplit 现势而非本票生效证据；判据 (a)–(d) 中 (a) T 腿探针 / (b) D 腿改写亦只在 tsplit 主路可达。**订正要求**：票 §③-4 尾补「判据分两情形：走 AB 兜底时以『无 `role:"B"` 拒行 + `legs` 含 `[["A",1101],["B",…]]`』为回收腿生效直证；走 tsplit 主路时 (a)–(d) 判据成立但不构成本票生效证据，须另以 AB 兜底实跑或自测格 ①②④ 闭合」——与设计 §六.1「tsplit 兜底路受益、主路缺口另案」口径对齐。

---

## 审计意见

票面落点、旗标消费定案、炸穿律边界与机械验收钉均成立，**可施工**。施工前须由架构席订正 M-1 / M-2 / M-3（波及面两册滚更入写域与验收格、清理 counter 漂移声明），L-1 / L-2 可随订正一并补入或在施工回执中逐项闭合登记。施工回执须按 §③-1/2/3/5 自证，§③-4 真机判据具名挂账候测试席——施工席不得以机械绿凑真机判据。

审计件落位：`.collab/audits/QA审计-TK-MAINT-ABLEG-ADMISSION-20261225-1-20261225.md`（本件）。未修改任何其他文件。

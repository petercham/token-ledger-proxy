# AB 两腿准入时序根因定谳（music3 分段实跑第三轮 prompt_id cdcac1fe）

- 调查席：ab-admission-invest（只读调查·零改动、零重启、零进程操作、零提交、零生成任务；唯一写面＝本报告）
- 仓根：`C:\Work\Projects\token-ledger-proxy`；现读 HEAD＝aa9edc7（删闸收口）
- 代码面：`gateway/plugins/comfy_split/split_gateway.py`（下称 sg.py）；行号一律现读为准
- 第三轮事实源：`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md`（下称 R3）

## 一、结论（时序事实 + 是否结构性缺口）

**(i) B 段准入判定时 A 段已收口（任务流序），但 A 段宿主（1101）权重未卸载。** `run_generic_ab`（sg.py:2250）内 A 段 `_wait` 返回（:2357）→ `_ab_save_face` 读脸＋桥文件搬运（:2372–2405）→ 末尾 `_ab_leg_b`（:2464）→ `_ab_leg_b` 内 `_pre_submit_calibrate("B", aux_url, bg)`（:2193）→ `_calibrate_vram_or_reject`（:1806）即拒发。R3 台账 ts 1798143093（04:11:33 提交）→ 1798143149（04:12:29 拒发）56s，与 A 段 1101 history 55.3s（04:11:33.404 → 04:12:28.668）对拍一致：A 段已执行完毕，B 段准入在 A 段**完成之后、卸载之前**判定——准确表述是「A 段完成、未回收」，不是「A 段未收口」。A 段收口后至 B 段准入之间，**没有任何 `_free`/`_gap_shrink_reclaim` 调用**（§二调用点全量核实）。

**(ii) 结构性缺口（双重）。** 显存腿与回收腿在 `_pre_submit_calibrate`（sg.py:1785）内顺序颠倒且复检不覆盖显存：
1. 显存腿 `_calibrate_vram_or_reject`（:1806）**先于** RAM 短缺分支的 `_free(host_url)`（:1810）执行，任一卡 free < `d_floor_mib` 即立即 `_admission_reject`＋raise（:1777–1782），**根本走不到回收**；
2. 即便 RAM 腿触发回收，复检段（:1811–1821）只重判 RAM 判定式，注释钉死「显存腿首检在岗，复检不重判」（:1818）——显存短缺没有复检机会。
而 `_free` 的目标是**段宿主**（B 段＝`_aux_pick("V")` 选出的 aux 宿主，:2188），不是 A 段 DiT 宿主（`dit_url` 1101）。故即便显存腿后移、走到回收，也只会给 aux 宿主发 `/free`，**碰不到占满 GPU1 的 A 段 DiT+TE 驻留权重**。这是结构性缺口，不是偶发时序竞态。

**(iii) 修复面建议（只建议不开票、不施工）：** 首选最小修复＝在 `run_generic_ab` 的 `_ab_leg_b` 调用**之前**（或 `_ab_leg_b` 内 B 段校准之前），对 A 段宿主 `dit_url` 先发 `_free` 并等待/复检显存——即「B 段准入前对 A 段宿主先 `/free` 并等待/复检」。次选（判据改用 A 段收口后 free）只是把现状显式化、不解决问题；「两腿同卡串行闸」治标且射程过宽。详见 §四（含 `/free` 旗标消费机制的硬约束：仅置旗标、须下次 prompt 消费——须评估是否需要空 prompt 消费腿或改判据口径，见 §四.2）。

## 二、执行顺序与调用点（行号表）

### 2.1 A/B 两腿兜底执行顺序（`run_generic_ab` → `_ab_leg_b`）

| 顺序 | 调用点 | 行号 | 说明 |
|---|---|---|---|
| 1 | `_pre_submit_calibrate("A", dit_url, ag)` | :2343 | A 段提交前校准（RAM＋显存） |
| 2 | `_submit(dit_url, ag, ...)` | :2349 | A 段提交至 DiT 宿主（1101） |
| 3 | `_wait(dit_url, apid)` | :2357 | **A 段执行收口**（history status success 返回） |
| 4 | `_hot_register` / `_weight_gauge_register` | :2362 / :2365 | 热态登记（不回收） |
| 5 | `_ab_save_face(ah, recipe.get("save_id"))` | :2372 | 桥文件 ui 面直读（命名源 #2） |
| 6 | `shutil.copyfile(srcp, os.path.join(COMFY_IN, fname))` | :2398 | 桥文件搬运至 input 根 |
| 7 | `_ab_leg_b(job, recipe, b_path)` | :2464 | **B 段入口** |
| 8 | `_aux_pick("V")` | :2188 | B 段选 aux 宿主（V 声明行首个存活） |
| 9 | `_pre_submit_calibrate("B", aux_url, bg)` | :2193 | **B 段提交前校准 → 显存腿拒发** |
| 10 | `_submit(aux_url, bg, ..., front=True)` | :2194 | B 段提交（拒发时未达） |

A 段收口（:2357）与 B 段准入（:2193）之间仅 `_ab_save_face`＋搬运（:2372–2405），**无任何回收调用**。

### 2.2 `_free` 调用点全量（grep `_free(`）

| 调用点 | 行号 | 语境 | 是否作用于 A 段宿主（dit_url） |
|---|---|---|---|
| `_pre_submit_calibrate` 内 RAM 短缺分支 | :1810 | 段内回收，目标＝`host_url`（段宿主） | B 段时目标是 aux_url，**不是** dit_url；且显存腿先行拒发时**永不到达** |
| h3 T 段后 pipe3 policy | :3842 | `_free(aux_url)` 注释「drop CLIP before the decode stage」 | h3 三段腿，非 A/B 兜底 |
| `_post_failure_unload` 失败回收 | :4009 | 任务 except 分支，`job.legs` 投影 `_LEG_RECOVERY`（D/full/V→free） | **任务已失败后**才发（:4445 调用点），B 段拒发是任务失败本身——回收发生在拒发之后，对本次任务无救济 |
| `_yield_reclaim` 闸拒让路 | :6095 | A/D 段 RAM 拒时让路 | 仅 RAM 拒（`_calibrate_reject` A/D 分支 :1758–1759）；显存拒走 `_calibrate_vram_or_reject` 直接 raise，**不经 `_calibrate_reject`、不让路** |

`_free` 本体（:2004–2008）：`_post(base, "/free", {"unload_models": True, "free_memory": True})`，异常吞并。

### 2.3 `_gap_shrink_reclaim` 调用点全量

仅一处：`_lane_worker` 成功尾（:4429）。其射程＝`job.legs` 中 seg=="T" 的 url 发 `/te-pinvalve/shrink`（:4092–4094），且成功语境禁 `/free`（:4062–4063 注释）。A/B 兜底的 A 段 seg 面值是 "A"（:2354 `job.legs.append(("A", dit_url))`），不在 "T" 投影内；且 B 段拒发时任务走 except（:4430），成功尾根本不执行。**与本案无关，零触。**

## 三、B 段准入判定与 /free 机会核查

### 3.1 拒发判据与取数口径（与 R3 台账尾行逐项对拍）

- 拒发行：`{"role": "B", "gpu_uuid": "GPU-32e1a01e-...", "free_mib": 5049, "d_floor_mib": 16384, "resident_note": "", "verdict": "rejected", "unlock_ref": "waterline"}`（R3 §3.1）。
- 来源：`_calibrate_vram_or_reject`（sg.py:1765）→ `_gpu_free_mib_by_uuid()`（:5920）`nvidia-smi --query-gpu=uuid,memory.free` 全卡现读 → `min(free.items(), key=lambda kv: kv[1])` 取**全机最小 free**（:1777）→ `< _d_floor_mib()`（:1778，单读点 `safety_lines.d_floor_mib()` :5917，yaml `vram_lines.d_floor_mib`）→ `_admission_reject`（:5952）落行（行体含 `d_floor_mib` 与 `unlock_ref="waterline"`）＋raise `VRAM admission rejected before %s submit`（:1781）。
- **口径要点**：判定是「全卡最小 free 对地板线」，不区分段宿主归属（:1766–1769 注释自认：宿主不携 uuid＝全机最小值保守向）。故 GPU1（1101/3001 同卡，R3 §3.1 前置门记 GPU1 free 18,521→拒发时 5,049）被 A 段驻留压低后，**任何段**的准入都被连带拒发——B 段 aux 宿主即便落在空闲卡上也救不了。
- R3 事实对拍：前置门 GPU1 free 18,521 ≥ 16,384 ✓（提交前）；A 段执行后 1101 常驻 DiT+TE 19,090 MiB（R3 §3.1）；拒发时 GPU1 free 5,049 < 16,384 → 拒发。数字链自洽。

### 3.2 「先段内 /free 再复检」机会：形式上有、实质上对显存腿不存在

`_pre_submit_calibrate`（:1785–1830）四步序：
1. ① `avail = safety_lines.avail_phys_gb()`（:1800）；
2. ② `_calibrate_vram_or_reject(seg)`（:1806）——**显存腿在此先行**，注释自认「RAM 拒时不复检：显存拒零 /free 动作（缺口不叠）」（:1806 行尾）；
3. ③ RAM 判定不足 → `_free(host_url)`（:1810）→ `time.sleep(_PRE_SUBMIT_RECHECK_S)`（60s，:1722）→ 复检 avail2 重判 RAM（:1812–1821）；
4. ④ 复检放行／诚实拒发（:1819–1830）。

核查结论：
- **显存短缺没有「先 /free 再复检」机会**：显存腿在回收之前且拒发即 raise（:1777–1782），:1810 的 `_free` 不可达。且注释 :1818 钉死复检只重判 RAM、显存腿不重判——即便显存腿后移至回收之后，复检段现形制也不复检显存。
- **回收目标错位**：:1810 的 `_free(host_url)` 对 B 段是 aux 宿主（`_ab_leg_b` :2193 传 `aux_url`），而占满 GPU1 的是 A 段宿主 `dit_url`（1101）。给 aux 宿主发 `/free` 释放不了 DiT+TE 驻留。
- 既有自测册 `tests/selftest_pre_submit_calibration.py` G5 格（:273–286）**钉死了现状行为**：`rec("G5 vram reject: no /free action", not inj.free_calls)`——显存拒发零 `/free` 是被测试锁定的预期，不是疏忽。任何修复改动此顺序都会先红此格。

### 3.3 1101 段常驻 19,090 MiB 构成

- R3 §3.2：1101 A 段 history 图节点 `6、7、9、10、13、15、9001`＝`apply_a` 形态（TE 节点 13 + 采样器 9 + 空 latent 15 + SaveLatent 9001），**TE 与 DiT 同宿主常驻**（A 段图内含 TextEncode＋采样链，权重均装载于 1101）。
- TE 模型面值引证：`MiniMaxMusic3TEModel prepared for dynamic VRAM loading. 8758MB Staged.`（`.collab/evidence/MEMLEAK-宿主内存未释放-调查-20261224.md` §1.3 行 31）——TE 单枚 8,758 MB；DiT 模型（`minimax_music3_dit_fp16.safetensors`）为另一枚常驻（R3 §3.1 台账 gauge 行 `attributed: false, outcome: absent`，未落标定）。19,090 MiB ≈ DiT＋TE 两枚权重合计，量级自洽（R3 §3.1）。
- 卸载机制引证（hfree 票已定谳，不重证）：宿主 `/free` **仅置旗标、须下次 prompt 完成才消费**（MEMLEAK 报告 §1.3；`ComfyUI/server.py:1294-1313` 置旗标、`main.py:435-447` 下次 prompt 消费；TK-MAINT-HFREE-VURL-20261224-1 票面 G-2）。故 A 段 `_wait` 返回后 1101 权重仍驻留是**宿主语义必然**，不是网关「忘了发 /free」——即使发了 `/free`，在 B 段提交（下一次 prompt）之前也不会即时回落 free。`_pre_submit_calibrate` 的 60s 复检间隔（:1722 注释）正源于此语义，但它只服务 RAM 腿。

## 四、修复面建议与影响面（只建议不开票、不施工）

### 4.1 候选排序

| 候选 | 判定 | 理由 |
|---|---|---|
| **A. B 段准入前对 A 段宿主先 `/free` 并等待/复检**（在 `run_generic_ab` 的 `_ab_leg_b` 调用前或 `_ab_leg_b` 内 B 校准前，对 `dit_url` 发 `_free`） | **首选（最小修复面）** | 直指缺口本体：回收目标从段宿主（aux）纠正为驻留宿主（dit_url）。触碰面小（`run_generic_ab` 一处或 `_ab_leg_b` 一处＋显存腿复检补判），不改判据口径、不改全机最小 free 语义。**但须同时解决旗标消费问题**（§4.2），否则 `/free` 发了也不回落，复检仍拒。 |
| B. 准入判据改用「A 段收口后 free」 | 不采纳（治标） | 只是把「判定时点」后移，不解决驻留不卸载；且 free 读数时点后移后仍低于地板线，拒发照旧。等于给缺口改名。 |
| C. 两腿同卡串行闸 | 不采纳（射程过宽） | 串行闸已天然成立（`run_generic_ab` 内 `_wait` 后才 `_ab_leg_b`，:2357→:2464）；缺口不在并发，而在「串行但不回收」。加闸不解驻留，且会波及所有同卡任务形态。 |

### 4.2 候选 A 的硬约束：`/free` 旗标消费

`/free` 仅置旗标、须下次 prompt 消费（§3.3 引证）。B 段准入复检若只 sleep 60s 不发 prompt，旗标不消费、free 不回落。候选 A 落地时二选一（须开票时裁）：
- **A-1 消费腿**：对 dit_url 发一枚空 prompt 消费旗标后再复检显存（hfree 票 §1.3/§1.6-2 已验证的消费形制）；代价＝一枚空 prompt 的执行税＋宿主消费时序不确定性；
- **A-2 判据豁免臂**：A/B 两腿同任务内、A 段已收口且 B 段图不复用 DiT 权重时，对「前段已收口宿主」放宽显存腿（改判据口径，须同步改 `_calibrate_vram_or_reject` 的全卡最小 free 语义与台账行制，波及面最大）。

若开票，建议 A-1 为主（判据零改），A-2 仅作备选并须主理人裁决（判据口径是安全线面，改动须走裁决链）。

### 4.3 影响面（候选 A）

- **触碰函数**：`run_generic_ab`（:2464 邻域，新增 dit_url 回收腿）或 `_ab_leg_b`（:2193 之前）；若复检补判显存，触 `_pre_submit_calibrate`（:1806–1821 显存腿位置/复检段）或新增 B 段专属回收复检腿。
- **既有自测册可能红**：
  - `tests/selftest_pre_submit_calibration.py` G5 格 :285「vram reject: no /free action」——若显存腿改「先 /free 再复检」，此格必红，须随修复滚更（钉新行为：显存拒前恰一发 /free＋复检）；G1/G2/G3/G4 若触 `_pre_submit_calibrate` 顺序须逐格核。
  - G1 static 格 :197–209（八挂点计数）——新增挂点/回收腿若用 `_pre_submit_calibrate(` 形制调用会改变计数，须核。
  - 其他引用 `_free`/`_calibrate_vram_or_reject` 的册：建议开票时 grep `selftest_*.py` 全量 `_calibrate_vram_or_reject` / `_pre_submit_calibrate` 引用后逐册复跑（本调查未全量跑测，只读纪律不跑）。
- **零触面**：判据口径（`_d_floor_mib` / 全卡最小 free）、台账行制（`_admission_reject`）、`_gap_shrink_reclaim`、h3/tsplit 三段腿的 `_pre_submit_calibrate` 挂点（若回收腿只落在 `run_generic_ab` 邻域）。
- **未决面**：B 段 aux 宿主与 A 段宿主是否同卡无 profile 档案直证（运行期 `gateway_profile.json` 未在仓内静态面找到；R3 §3.1 前置门记 GPU1 free 18,521 与拒发 GPU-32e1a01e uuid 一致，实测上同卡）。修复设计须以「回收目标＝A 段宿主」为不变量，不依赖同卡假设。

---

*本报告只读调查产物；未改任何代码/配置/进程；建议仅供主理人开票裁量。*

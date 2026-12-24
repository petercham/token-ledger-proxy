# 施工票：AB 两腿准入时序——A 段收口后对 dit_url 先回收＋空 prompt 消费（维护）

状态：**draft**（开票轮＝只写票面＋设计件；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-ABLEG-ADMISSION-20261225-1`
- 票型：维护（准入时序结构性缺口修复·单点回收腿新增）
- 起草席位／修票权席位：架构席 `ableg-admission-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`aa9edc7`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-25）
- 设计件：`.collab/architect/设计-AB两腿准入时序-20261225.md`（落点 §三、旗标消费 (a) §四、入口零改 §五、射程 §六——本票规格以设计件为真源，施工席按票施工，设计件与票面冲突时停手上报，禁现场裁量）
- 事实源：`.collab/evidence/AB-LEG-ADMISSION-SEQUENCE-20261225.md`（§一–§四）；`.collab/evidence/MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md`（prompt_id `cdcac1fe`·拒发时刻 GPU1 free 5,049 < 地板 16,384·`legs=[["A", 1101]]`）；`.collab/tickets/TK-MAINT-HFREE-VURL-20261224-1-hfree-vurl-broadcast.md` §①-3/§③-3＋`.collab/returns/engineer/RTN-TK-MAINT-HFREE-VURL-20261224-1-v2.md` §二（空 prompt 消费形制已取证）
- 前置票：无（与 `TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1` 零文件交集——该票的校准入口本体本票零触；与 `TK-MAINT-HFREE-VURL-20261224-1` 零代码交集——本票复用其消费形制取证结论，不改其代码）
- 候裁点：**零枚**（落点、旗标消费 (a) vs (b)、入口顺序三项均已由架构席在设计件定案）
- 候处置完成条件：无。
- 止痛归因声明：本票修的是「A 段收口后、B 段准入前无回收」时序缺口，不是显存地板线或判据口径问题——判据口径（`_d_floor_mib`／全卡最小 free）零改；验收以「B 段准入前 `dit_url` 已完成 `/free`＋消费」为通过线，禁以「拒发行消失」单独判绿（须 §③-2 存在性断言同在）。
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝`run_generic_ab`（sg.py:2250）内 A 段 `_wait`（:2357）返回后、搬运段 `if bridge == "img":`（:2368）之前新增 `_ab_pre_b_reclaim(dit_url, lane)` 调用；新函数对 `dit_url` 发 `_free` 后提交二节点空 prompt 并 `_wait` 至终态。
  - ② 状态持有问＝零新状态面：回收腿纯执行序（`_free`＋`_submit`＋`_wait`），不登记 `job.legs`、不入 `_seg_register`、不入 gauge 两读；消费产物清理走推定落盘名 best-effort 删除。
  - ③ 失效归属问＝回收腿失败（消费 `_submit` 拒／`_wait` 超时／history 失败）吞并＋具名归因行，照常进搬运 → `_ab_leg_b` → B 段校准；显存未回落时 B 段显存腿照常诚实拒发。回收腿永不成为第二失败源。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/split_gateway.py` 一处调用＋一新函数）＋测试域（`tests/` 滚更＋新格）；零 docs 域、零宿主源码域、零配置域。
- 威胁实例背书＝R3 实证（`MUSIC3-SPLIT-SCALAR-RETURN-REALRUN3-20261225.md` §2–§3）：A 段 55.3s 执行完毕后，B 段准入在 A 段卸载前判定 GPU1 free 5,049 < 16,384 → `unlock_ref="waterline"` 拒发，任务 `legs=[["A", 1101]]` 止于 A 腿。调查报告 §三定谳为双重结构性缺口（显存腿先于回收＋复检不覆盖显存＋回收目标错位），非偶发竞态。
- 产品闸状态＝主理人派单在场（2026-12-25 架构席任务）；零对外报文新增（`/free`、`/prompt`、`/history` 宿主现成面，消费腿不入 history/legs 对外面）。
- 产品符合性确认＝验收格全机械可判（§③-1/2/3 夹具断言＋§③-4 真机读数三件）。
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）。
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指调查报告在册 FACT＋R3 证据＋现码现读）＝槽行义务不适用＝如实申报。
- 回执收口并笔：回执收口并笔。
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件。

## ① 目标（需求面值全誊·裁定在册）

在 AB 两腿兜底执行链中补上 A 段收口后、B 段准入前对 A 段宿主 `dit_url` 的回收腿，消除 B 段准入撞 A 段驻留显存水位线：

1. **落点**：`run_generic_ab` 内 A 段 `_wait`（:2357）返回后、桥族搬运（:2368）之前，对 `dit_url` 发 `_free`（复用 `_free` :2004 本体）并等待/复检显存回落（消费腿形制见 §②-1）——即「B 段准入前对 A 段宿主先 `/free` 并等待/复检」。
2. **旗标消费处置（a）**：`/free` 仅置旗标须下次 prompt 消费（宿主 `server.py:1294-1313` 置旗标、`main.py:435-447` 下次 prompt 完成才 `unload_all_models()`）——回收腿在 `_free` 之后立即向 `dit_url` 提交二节点空 prompt（`EmptyLatentImage` 64×64 → `SaveLatent`，零模型装载·形制逐字沿 hfree 票 §③-3 取证件）并 `_wait` 至 history 终态；**否决 (b) 判据豁免臂**（改安全线判据口径＋把「旗标挂起」当「已卸载」＝假绿源·设计 §四.1）。
3. **显存腿与回收腿顺序不动**：`_pre_submit_calibrate`（:1785）内部四步序零改——显存腿仍首检、复检仍只重判 RAM（:1818 注释保留）；AB 衔接的显存问题由回收腿前置（调用序）解决，不在共用入口重排（设计 §五）。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### 写域（租约体例声明）

- `gateway/plugins/comfy_split/split_gateway.py`：① `run_generic_ab` 内新增一处 `_ab_pre_b_reclaim(dit_url, lane)` 调用（锚：A 段 `finally` 块 `_seg_release(apid)` 闭合后、搬运段首行 `if bridge == "img":` 之前·现读 :2367 与 :2368 之间）；② 新函数 `_ab_pre_b_reclaim(dit_url, lane)` 定义落邻近 AB 段函数区（`_ab_leg_b` :2184 邻域·施工席现读定夺）；③ 消费图常量（若采常量形制，落同邻域）。**仅此三处**。
- `tests/`（共写走 C1）：`tests/selftest_pre_submit_calibration.py` G5 两臂拆分滚更（§③-1）；新增 AB 衔接格——新册 `tests/selftest_ab_pre_b_reclaim.py` 或并入既有册（施工席现读 `tests/` 夹具形制定夺，禁新造夹具族）。
- `.collab/tickets/`（本票票面）、`.scratch/TK-MAINT-ABLEG-ADMISSION-20261225-1/`（真机取证件落位·若施工席自跑真机重验）。

**禁动面（零触碰清单·验收 §③-3 对拍面）**：`_pre_submit_calibrate`（:1785–1830）本体、`_calibrate_vram_or_reject`（:1765）、`_calibrate_ram_ok`/`_calibrate_reject`/`_calibrate_ram_ledger`、`_free`（:2004–2008）、`_submit`（:1854）/`_wait`（:1979）/`_post`/`_get`、`_ab_leg_b`（:2184–2205）本体、八挂点行（G1 static 计数恒 8）、`run_generic_tsplit`（:3444–3759）、`_run_h3_three_leg`（:3762 起）、`run_passthrough`（:3934 起）、`_gap_shrink_reclaim`、`split_rules.py`、`safety_lines`、yaml 配置、`docs/`。

### 2-1 回收腿 `_ab_pre_b_reclaim(dit_url, lane)`（新函数）

- 步骤序（机械·零裁量）：
  1. `_free(dit_url)`——复用 `_free` 本体（:2004–2008·异常吞并归因后仍进消费）。
  2. 构造消费图（逐字钉死·禁施工席自创）：
     ```json
     {"1": {"class_type": "EmptyLatentImage", "inputs": {"width": 64, "height": 64, "batch_size": 1}},
      "2": {"class_type": "SaveLatent", "inputs": {"samples": ["1", 0], "filename_prefix": "latents/ab-pre-b-reclaim/"}}}
     ```
  3. `reclaim_pid = _submit(dit_url, 消费图, _submit_cid((lane or {}).get("host"), dit_url))`——cid 走既有 `_submit_cid`（:4548·缺位不猜），`front` 取默认 `False`。
  4. `_wait(dit_url, reclaim_pid, timeout=120)`——空 prompt 实测 0.06–0.09s；120s 上限给宿主排队/冷启抖动留余。
  5. 消费成功后 best-effort 清理推定落盘名 `os.path.join(COMFY_OUT, "latents", "ab-pre-b-reclaim_00001_.latent")`（`SaveLatent` 命名律·推定名由构造成立；`os.remove` 异常吞并；禁扫盘枚举）。
- **不变量（须在函数内注释钉死）**：不入 `job.legs`、不入 `_seg_register`、不入 gauge 两读（`_gauge_pre`/`_weight_gauge_register`）；不改 `job.phase`。
- **失败处置**：步骤 3/4 任一异常 → `try/except Exception` 捕获 → `print("[gateway] ab pre-B reclaim consume failed @%s: %s", dit_url, exc, flush=True)` 具名归因 → **不 raise**，照常返回。回收腿永不成为第二失败源；B 段校准判据不因回收腿成败改变。
- 调用点位置（`run_generic_ab`）：A 段 `try/finally`（:2356–2367）之后、搬运段 `if bridge == "img":`（:2368）之前。搬运早退分支（face 缺位/源缺位/copy 失败 → `run_passthrough`·:2391/:2396/:2401）时回收腿已发——定案可接受（`/free`＋空 prompt 无害，full 腿提交时 `dit_url` 更空闲），禁为早退重排顺序。

### 2-2 自测规格（G5 两臂拆分＋AB 衔接格）

- **G5 两臂拆分**（`tests/selftest_pre_submit_calibration.py`·现 :285「vram reject: no /free action」拆为）：
  - 臂 (i) 入口行为零改：`_pre_submit_calibrate` 直调显存拒发（gpu free < d_floor）时 `free_calls` 仍为空（断言保留原意，改名 `G5 vram reject: no /free action in calibrate entry`）；
  - 臂 (ii) AB 衔接新口径：`run_generic_ab` A 段收口后至 `_ab_leg_b` 调用前，`dit_url` 上 `/free` 恰一发且消费腿 `_submit` 恰一发（mock `_free`/`_submit`/`_wait` 计数·见新格）。
  - 施工席禁把 G5 原断言整体改成「vram reject 后有 /free」——入口行为被说错即判红。
- **AB 衔接格**（新册或并入既有册·夹具形制沿 `selftest_pre_submit_calibration.py` 的 `_Inject` 注入面现读定夺）：
  - ① A 段收口 → 搬运段之前，`_free(dit_url)` 恰一发（目标＝`dit_url`，非 aux_url）；
  - ② 消费腿 `_submit` 恰一发，图体逐字对拍 §②-1（二节点·`EmptyLatentImage` 64×64→`SaveLatent`·前缀 `latents/ab-pre-b-reclaim/`）；
  - ③ 消费 `_wait` 失败时回收腿不 raise（搬运/ `_ab_leg_b` 照常进入·异常吞并＋归因行在场）；
  - ④ 消费腿不入 `job.legs`（`legs` 仅含 `[("A", dit_url)]` 至 `_ab_leg_b` 调用前）、不入 `_seg_register`；
  - ⑤ 搬运早退（face 缺位）时回收腿仍已发（§②-1 定案行为直证）。

## ③ 验收标准（机械可判·QA 独立复跑）

1. **G5 格滚更**：`python tests/selftest_pre_submit_calibration.py` 全绿；G5 臂 (i) 断言在场且为入口直调零 `/free` 断言，臂 (ii) AB 衔接断言在场；G1 static 八挂点计数恒 8（`len(calls) == 8`）。
2. **A 段收口 → B 段准入间 `/free` 调用存在性断言**：AB 衔接格 ①②④ 全绿（`_free` 目标恰 `dit_url`、消费 `_submit` 恰一发、消费腿不入 `legs`）；消费腿终态判据＝`_wait` 至 history `status_str == "success"`（超时/失败走 §②-1 吞并臂，格 ③ 直证）。
3. **零 diff 钉**：`git diff aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py` 行面只含 §② 写域三处（`run_generic_ab` 一处调用行＋新函数定义＋消费图常量）；`_pre_submit_calibrate`/`_calibrate_vram_or_reject`/`_ab_leg_b`/`run_generic_tsplit`/`_run_h3_three_leg`/`run_passthrough` 零 diff；`split_rules.py`/yaml 零 diff。**tsplit/full 零 diff 钉**：`git diff aa9edc7 -- gateway/plugins/comfy_split/split_gateway.py | grep -E "^@@.*(run_generic_tsplit|_run_h3_three_leg|run_passthrough)"` 零命中（函数体行面零改）。
4. **真机重验判据（改线模板 `seconds=["13",1]` 下 music3 分段实跑·(a)–(d) 全绿）**：前置门 GPU1 free ≥ 16,384 MiB；实跑后 (a) 配方判 scalar_return＋T 腿注入 `912<n>` 探针、读回 scalar；(b) D 腿 history 图节点 15 `seconds` 被改写为探针值（≠ 120.0）；(c) 输出 flac 文件名＋ffprobe 时长 ≈ scalar 换算（容差 2s）；(d) 无 ShapeHardFail／无 passthrough 折叠／无两腿重跑；**且**台账无 `role:"B"` waterline 拒行、metering `legs` 含全腿（A/B 或 T/D/B）。真机取证件落 `.scratch/TK-MAINT-ABLEG-ADMISSION-20261225-1/`（admission 台账尾行＋history 段 prompt_id＋metering close 行）。**施工席不启动生成任务**——真机重验由主理人另派测试席执行；施工席回执以「自测全绿＋零 diff 钉」自证，真机判据在回执中具名挂账候测试席。
5. **炸穿律边界**：消费失败臂（格 ③）不 raise、不降格 passthrough（`run_passthrough` 调用计数零增）；显存仍不足时 B 段 `_pre_submit_calibrate` 照常落 `unlock_ref="waterline"` 拒行（自测夹具复跑 §②-1 失败臂＋gpu free 注入低于地板直证）。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- **启用条件**：装载基线确认（HEAD 含本票施工 commit）后随网关正常重启生效——本票无开关面（回收腿是准入时序纠正，非可调策略），灰度＝先在 GPU1 空闲窗口（无作业在飞）跑一轮 music3 分段实跑（§③-4），确认无 `role:"B"` 拒行＋全腿收口后再宣告完成。
- **回滚判据**：真机重验出现「回收腿已发但 B 段仍 waterline 拒发且 GPU1 free 回落 ≥ 地板」→ 判回收腿未生效（消费未消费旗标或目标错位），立即回滚一处调用行＋新函数（`git revert` 形制·主理人排程）；出现「A 段收口后任务超时/炸穿」→ 立即回滚（回收腿失败臂吞并语义回归核查）。
- **通过判据**：§③-1/2/3/5 全绿＋§③-4 真机 (a)–(d) 全绿＋取证件在册。

## ⑤ 边界（不做清单）

- 不改 `_pre_submit_calibrate` 内部顺序、不给显存腿加复检、不改 `_d_floor_mib`/全卡最小 free 判据口径、不给 `_calibrate_vram_or_reject` 加豁免臂（(b) 已否决·设计 §四.1）。
- 不改 `_free` 本体、不改 `_submit`/`_wait` 本体、不改 `_ab_leg_b` 本体。
- **不修 tsplit D→B 同形缺口**（`run_generic_tsplit` :3747 调 `_ab_leg_b` 前无回收）——登记射程外另案候票（D 段搬运段结构不同·落点需独立定案）；本票 tsplit/full 零 diff 钉见 §③-3。h3 三段零触（T→D 已有 `_free(aux_url)` :3842·D→V 另案评估）。
- 不改 `legs` 面语义、不改 `_post_failure_unload` 失败回收、不改 `_gap_shrink_reclaim` 成功尾。
- 不动 `docs/`、宿主源码、启动脚本、yaml 配置。

## 回执落位

- 施工回执：`.collab/returns/engineer/`（RTN 件·四字段）；QA 独立验收签：`.collab/audits/`。
- 真机取证件：`.scratch/TK-MAINT-ABLEG-ADMISSION-20261225-1/`（admission 台账尾行＋history 段 prompt_id＋metering close 行·由测试席落）。

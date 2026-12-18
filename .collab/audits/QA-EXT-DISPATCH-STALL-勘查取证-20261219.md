# QA-EXT-DISPATCH-STALL-勘查取证-20261219 · C 侧「受理后车道派度段无声消失」工单只读勘查取证报告

**席位**：QA 勘查席（qa-ext-stall-b·换窗续做窗——前窗 qa-ext-stall 中断零产出，残件仅空目录 `.scratch/EXT-DISPATCH-STALL-20261219/`，本窗按派工复用；本席位未发现第二并发实例）
**时点**：2026-12-19（本机钟＝UTC+8）现窗勘查
**输入件**：`.collab/inbox/EXT-2026-12-19-C-A-DISPATCH-STALL-TICKET-v1.md`（sha256 现算前8 `cf75b6a4`＝与派工面值恒等 ✓）
**射程**：C 侧（AI-Space002）只读取证——零改码零改配置零重启零 commit 零 push；写面＝本报告＋`.scratch/EXT-DISPATCH-STALL-20261219/` 读数件（gitignored）；**零 GPU 零活体开火**（全程未发一条活体请求，读数全部盘上现读）。
**分层纪律**：每靶分「我方可见面（盘上现读＋file:行指针）」与「不可外断（不代定性）」两层；不代 A 侧定性亦不自定性。
**时区锚**：A 侧 UTC 与我方本机钟差 +8h——案件受理 UTC 2026-12-18T18:41:03Z＝我方本机钟 2026-12-19 02:41:03；簿行核验锚：requests 账 ts 为本地钟字符串、metering/admission 账 ts 为 epoch 秒（`1797619263`＝本地 02:41:03＝UTC 18:41:03 ✓）。

---

## 靶 r1・到达行（我方门面账在册）

**我方可见面**：
- 门面请求账 `data/requests-2026-12-19.jsonl:8134`＝**POST /comfy/prompt 200@0ms**・fp `2818a2b4`・ip 192.168.31.230・seq 202373・ts `2026-12-19 02:41:03`（本机）＝UTC 18:41:03Z 同秒——与 A 侧受理行（HTTP 200@0.05s）时秒级咬合（0.05s vs gen_ms 0 为记账量级差，不构成矛盾）；
- 窗唯一性＝02:30–02:59 全窗 POST 恰此一枚（log `r1_arrival.txt`）＝到达行↔作业关联为同秒唯一强关联；
- **task_id 命名空间分歧如实登记**：`t-3c8cdae347cbfc4f`／`t-e3ae1c10919a4e6d` 于我方全部账册（requests・gate-events・rejects・facade_task_metering・logs/）**零命中**（grep exit 1）＝A 侧公网/内网双 id 均为 A 侧自命名空间，我方簿键＝`prompt_ext`（见 r2）；id 映射面我方不在册。
- 窗内 A 侧查询流量：GET /comfy/queue 399・/comfy/status 188・/comfy/history 55・system_stats/object_info 各 2（全 200・fp 2818a2b4）＝与 A 侧 20 连拍叙述同向。

**判定行**：到达/受理行在我方门面账**在册**且与 A 侧一致。

---

## 靶 r2・记账配对（close 行存在・秒级・error 臂——与 A 侧「预期无 close」预期不符）

**我方可见面**（`data/comfy-split-leg/facade_task_metering.jsonl`，逐字全给）：
- submit `:78368`：`{"ts": 1797619263, "leg": "submit", "prompt_id": "24c60a566f03425bafcd895731ebc481", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}`
- close `:78369`：`{"ts": 1797619265, "leg": "close", "prompt_id": "24c60a566f03425bafcd895731ebc481", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}`

**读数展开（机制指针，不裁成因）**：
- 我方簿上该作业**非「无声消失」**：受理→入队→车道派度→收口全链在册，收口距受理 **+2.0s**；
- `kind_task=passthrough`＝整图路（A 走 /comfy/prompt 非 /comfy/generate 注册名路——submit 行无 reg_name/family 键佐证）；passthrough 判定腿＝split_rules.py:1171-1184（无执行采样器/切点不可表达→passthrough 中性兜底）；
- `legs=[["full",1101]]`＝已向 1101 宿主提交成功（legs 登记点在 `_submit` 成功返回后＝run_passthrough comfy_gateway.py:3486-3487）——**「派度前消失」两支微候选（dispatcher 静默丢弃／内部守卫逐出）与我方簿不符**：本案派度已发生；
- 败点在派度后：`run_passthrough`（:3478-3493）内 `_wait`（:1508-1530）读到宿主 history 条目 `status_str != "success"`→raise（:1524-1527），或 `h.get("outputs")` 读面异常——两臂都落 `_lane_worker` except（:3777-3790）→`job.state="error"`→收口行；lat 2.0s 与 `_wait` 1.5s 首轮询节奏相容；
- **错误细节文案观测缺口如实认盘**：具名错误文案只落二处——①网关 stdout print `job %s failed in %s: %s`（:3780-3781），而网关 stdout 无盘上在册册（`logs/engine-child.log` mtime 止 11-24；start-proxy.bat 前台窗无重定向）；②WS 事件 `execution_error`（:3788-3790）——而 A 侧全日 `/comfy/ws` 连接账 **0 行**（requests-2026-12-19.jsonl 计数＝0）＝事件推送面当日未被 A 使用。

**判定行**：submit/close **配对在位**，无孤儿 submit、无异常 close 形态之外的行；A 侧「预期无 close」之预期与我方账不符——我方秒级 error 收口先于 A 侧 SILENT900 收敛 **≈901.7s**。

---

## 靶 r3・丢弃/逐出（零行＋零表达面）

**我方可见面**：
- **码面零丢弃臂**：`QUEUE` 消费点唯一＝`_lane_worker` popleft（comfy_gateway.py:3752）；`QUEUE.clear`／`QUEUE.remove`／`JOBS` 清除面全文件 grep **零命中**（exit 1）；`h_interrupt`（:4189-4201）只透传宿主 /interrupt 不触队列＝「出队静默丢弃／守卫逐出」两形制在我方码面无对应表达面；
- **看护册窗内行**：`logs/ledger-watchdog.log:19829/19830`＝02:42:22／02:52:22 `heartbeat ok: probe 8080 up, guards=4` 两行——无逐出/重启事件；8080 现读进程 pid 45900 起跑 12-18 20:38:19＝**案件窗内网关进程未重启**（窗前后同一进程）；
- guard-* 各册 mtime 全部早于案件窗（guard-facade.log＝11-23・guard-gate-comfy-split.log＝12-06・guard-comfy-A/B/V＝11-2x/30・watchdog-console.log＝11-23）＝窗内零写入；
- 台账面窗内（02:30–03:00）：`facade_admission.jsonl` 零行；`comfy-admin-audit.jsonl` 全册仅 4 行（全 12-17 split_switch 两对）；`facade_profile_events.jsonl` 18 行中窗邻仅 `:18`＝ts 1797621185（03:13:05）`plugin_declaration_drift`（野键 ditout_cache 申报形状拒）＝与本案 job 无关、非丢弃事件；
- 实例侧 console 册（c1101/c2001/c3001-console.log）对 prompt_id `24c60a56…` **零命中**，且三册 mtime 全部止 12-15＝12-18/19 实例 console 无在册册（沿前案同型观测缺口）。

**判定行**：18:41–18:56Z 窗口我方无任何针对该 job/prompt 的丢弃、逐出、拒码行——且码面不存在可产生此类行的臂。

---

## 靶 §三・prompt 键线索（我方消费面 prompt 键已声明＋缺键防御＝静默缺注入）

**我方可见面**：
- 我方消费侧 registry 路径真源＝申报件 `gateway/plugins/comfy_split/plugin_declaration.json:138` `registry_paths.instances[].models`＝`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`（码面零路径字面＝registry_face 读腿消费申报面值）；
- `qwen3-tts-voice-design` 条目（models.yaml:736-796）：`mode: audio`、`aliases` 含 `qwen3_tts_voice_design`（A 请求别名在册 ✓）、**bindings 段显式声明 `prompt: 6.inputs.reference_text`**（:787）＋`voice_instruction`/`seed`/`voice`/`filename_prefix` 同段在位＝「prompt 键未声明」缺口在**我方消费面不成立**（A 侧盘点若读 `models.local.yaml`＝该文件 tts 条目零命中（grep exit 1），系实例侧 RoundAbout 覆写面非我方消费面，归因留白）；
- 模板实体＝`workflows/audio_qwen3_tts_voice_design.json`（注：不在 `workflows.local/`＝resolve_workflow_path 回退 workflows/ 命中，registry_face.py:369）；node `6`＝`UnifiedVoiceDesignerNode`、inputs 含 `reference_text` ✓＝set_path 严格末跳可命中；
- 装载腿 code 指针＝h_generate 渲染段 comfy_gateway.py:833-836（`template_for`→`normalize_bindings`→`build_graph`）→`_intake_submit`（调用点 :852、定义 :855 起）；
- **缺键防御现读**：`build_graph`（registry_face.py:531-544）注入＝逐键 `set_path`，`set_path`（:332-357）严格校验末跳必命中已存在键、**失败静默 return False＝无具名拒码、无兜底值**＝缺键/路径不合＝静默缺注入面在册（渲染守卫仅 `assert_no_ref_placeholder` :558-579＝参考图占位字面族，文本键不在其射程）；
- **路径不相交注记**：本案作业走 /comfy/prompt 整图路（r2 submit 行 `kind_task=passthrough` 无 reg_name）＝bindings/params 组装段不在本案代码路径上＝§三线索与本案形态**路径不相交**（如实指出，不代 A 侧结案）。

---

## 靶 §五・queued 滞后分歧（三组全部我方簿秒级配对收口＋逐任务 queued 表达面在我方不存在）

**三组配对读数**（log `five_lag_pairs.txt`）：

| 例 | A 受理锚(UTC) | 我方 submit/close 行 | 我方 close 读数 | A 簿收敛(UTC) | A 末拍 queued(UTC) |
|---|---|---|---|---|---|
| tts 本体 | 18:41:03 | :78368 / :78369 | error@2.0s legs[[full,1101]] | 18:56:06（+903.7s） | 18:52:00 |
| ace_step_ref2music | 19:16:24 | :78370 / :78371（prompt_id `8314fd8918c8494fb405c03a3d07dff4`） | error@6.7s legs[[T,2001]] | 19:32:06（+942.9s） | 19:35:18 |
| minimax_h3_i2v→fl2va | 19:36:34 | :80410 / :80411（prompt_id `cc543a3569a042a88fc53e48cde4ddab`） | error@0.3s **legs=[]** | 19:52:06（+932.9s） | 19:53:11 |

- 第三例 `legs=[]`＝提交前败臂＝`_submit` 宿主回包无 prompt_id→`RuntimeError("submit rejected @…")`（:1501-1504）＝实例口拒收整图（拒文文案同样只在 stdout＝不在册）；到达行旁证 `requests-2026-12-19.jsonl:12731`（POST /comfy/prompt 200@0ms 03:36:34）＋前置 upload `:12728`。

**查询面终态判定源（机制指针）**：
- 我方终态权威源＝**门面内存 Job.state 翻转（done/error）**——`_lane_worker` 收口注释白纸「门面 state 翻转＝完成唯一权威源，不采 /queue/history 轮询反推」（:3792-3795）；既非「队列空即终态」亦非「产物落盘才终态」；宿主侧 `_wait` 终判＝实例 history 条目 `status_str=="success"`（:1522-1528）；
- 查询面三腿：`h_history`（:4105-4111）state 翻到 done/error 后**即时**出终态条目（JOBS 进程寿命内不清、无 TTL）；`h_queue`（:4114-4119）只列 running/pending；`h_gateway_status`（:5907 起）segments 逐段 in_flight 聚合（`_running_jobs_by_port` :5864 按 job.legs 归因）——**三腿均无「逐任务 status=queued／progress=0」字段**：`"queued"` 字面在我方码内＝内部 state 初值（:283）＋聚合计数键（:4545/:4600）；`progress` 值仅 WS progress 事件（:3946-3949）。A 所读逐任务 queued∧progress=0 形状**非我方出包形状**＝A 侧自派生表示；
- 「我方已 close 而查询面仍 queued」滞后机制在我方侧的存在性判定＝**不存在主动滞后机制**；但我方面有一条**可致 A 派生滞后的真实机制线索**：`h_history` 对**非我方 prompt_ext 的 id** 查询回 **空 dict `{}`**（`done.get(pid, {})` :4110＝无具名「未知 id」表达臂）——若 A 以自侧 `t-…`/`a_task_id` 或映射失败 id 轮询 /comfy/history，我方回空面、A 侧「查无＝仍 queued」的派生即可复现三组「收敛前恒 queued」观测；若 A 以我方 prompt_id 查询，则 error@秒级即可读到终态。**哪条腿实际发生＝不可从门路账直证**（门路账 route 行不含 pid 查询参数＝观测缺口如实认盘，见缺口节）；A 侧收敛时点全部＝受理＋900~960s 带＝A 簿 SILENT900 定时器带，与我方三组秒级 close 无时序耦合——**成因面归 A 侧消费/派生面，本席不裁**。

---

## 靶 §四・回授两条例收

1. **F-05 NAS 锚行＝登记待对账**：A 侧供呈物理锚 run_time=926.344s・13:47:30Z；我方受理锚 `requests-2026-12-18.jsonl:95448`（POST 200@219ms・21:32:07 本机＝13:32:07Z）＋close `facade_task_metering.jsonl:77251`（error@0.0s legs=[]）。算术核对：13:32:07＋926.344s≈13:47:33 ≈ A 锚 13:47:30Z ✓（补件与 A 侧叙述自洽）。前案「我方 0.0s 收口 vs A 926s 执行叙述」账不成对判词维持（我方无支撑账亦无反证账）——本条＝两侧时序分歧补件**在册待对账**，不并案不销账。
2. **t2v minimax_h3 族史 ≈900s 三笔同形＝我方簿零命中**：我方 metering 全史（96761 行）`close ∧ lat_s≥300` 仅一枚（`:16541` 12-17 04:19:29・error・lat 356.3s・legs=[]・prompt `97b8209e…`）≠≈900s 带；minimax-h3 族 submit/close 配对 12-16 起 26 对＝done 最长 185.8s、error 全部 lat 0.0–0.5s（log `four_history_face.txt`）＝**我方簿不存在 ≈900s 带收口行**——A 侧三笔「≈900s 静默超时收敛」形态在我方簿对应面全部为秒级 error close（0.2–6.7s）＝该收敛带为 A 侧自愈计时独有带（跨证读数，不代定性）。

---

## 判定行（本件可外断结论）

1. **r1 到达在册**：POST /comfy/prompt 200 同秒行在我方门面账（requests-2026-12-19.jsonl:8134）；A 双 task_id 非我方簿键（映射面不在册）。
2. **r2 有派度行、有 close 行**：submit/close 配对（:78368/69）＝受理+2s error 收口、legs 载明 full@1101 已提交宿主＝「派度前无声消失」两支微候选在我方簿均不相符；我方观测＝到达在册→派度在册→收口 error 在册，三段全部在册。
3. **r3 无丢弃/逐出行**：窗内 guard/看护/台账零针对行＋码面零丢弃臂（消费点唯一 popleft、无 clear/remove/purge）。
4. **§三**：我方消费 registry `prompt` 键已声明（models.yaml:787 bindings→6.inputs.reference_text）＋模板 node6 该输入在场；缺键防御＝set_path 严格末跳失败静默 return False（无具名拒无兜底）；且本案走整图路＝与 bindings 路径不相交。
5. **§五**：三组全部我方簿 submit/close 秒级配对（error@0.3–6.7s）；逐任务 queued/progress 形状非我方出包形状；我方无 close 后仍报 queued 的机制面；`h_history` 对未知 id 回空 dict 的机制指针已给出；A 侧 SILENT900 收敛带与我方 close 无时序耦合。
6. **§四**：F-05 补件登记待对账（算术自洽 ✓）；≈900s 同形三笔我方簿零命中（全史 lat≥300 仅一枚 356.3s）。

## 我方观测面缺口（如实认盘）

1. **网关 stdout 无盘上在册册**——`job … failed in full@A: <具名错误>` print（:3780）与 `submit rejected @…` raise 文案均不可回读（engine-child.log 止 11-24、start-proxy.bat 无重定向）＝本案与 §五 三例的**实例侧拒绝/执行错误细节均不可取证**；
2. **实例 console 册断代**——c1101/c2001/c3001 mtime 止 12-15＝案件窗实例侧执行细节无在册面（沿前案同型缺口）；
3. **门路账不含 pid/查询参数**——A 侧轮询以哪套 id 命中 /comfy/history 不可直证＝§五 成因两分支（查无 id 空面派生 vs 消费面不消费终态）无法在我方侧劈开；
4. **WS 事件面使用证据仅有连接计数**（当日 0 行）——事件若曾送达无独立投递台账。

## 纪律回执

- 只读纪律：零改文件零改配置零重启零 commit 零 push；零 GPU 零活体开火（无任何出网/出端口请求）。
- 写面＝本报告＋`.scratch/EXT-DISPATCH-STALL-20261219/`（r1_arrival.txt・r2_metering_pair.txt・r3_guard_face.txt・three_prompt_key.txt・five_lag_pairs.txt・four_history_face.txt）＝.scratch 观测域沿 env 落位律，清理归收口窗。
- 凭据纪律：全文零 key/token 明文（键以 label 面值＋fp 前8 形过线）。
- claim 登记表投递前对账：全仓无 claim 登记表装载实例＝本件不引用登记表内主张＝槽行不适用＝如实申报非静默跳过（沿 SWITCHCTRL:7／前案勘查取证:112 口径）。
- 禁检索自救：全部依据＝派工指定物理件＋本仓/申报路径在册件现读，零外部检索。
- 判词归签字席：本件＝勘查取证（读数＋指针＋分层），非验收签；对 A 侧回执的对外定性归主理人合稿面。

*版本账：v1.0（2026-12-19・qa-ext-stall-b 换窗单件落盘）——前窗残件空目录复用如实注记于席位行。*

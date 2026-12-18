# TK-DEF-VISQUERY-20261219-1 · 缺陷票 draft：查询面终态可见性缺口（败臂任务查询面无具名终态行＋未知 id 空面与在途不可分辨）

状态：**draft**（开票轮＝只写票面＝零改码零租约零账本零 push；开票笔 commit 与 drafting 账本登记随主理冻＝本席未做；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-DEF-VISQUERY-20261219-1`
- 票型：缺陷（可见性面修复票·单刀候形制随 J-1）
- 缺陷账：VISQUERY（DEF-LIVE 型在册账外新笔＝落账与定级追认归主理收口登记）
- 定级：**P2（建议·中）**——建议值与论据见 §定级候裁；§18⑩ 定级确认归决策者＝本席只出建议值
- 起草席位／修票权席位：架构席（arch-defvisquery·开票实例·零施工）
- 开端读数：ANCHOR＝`bafd29a`（起草轮实跑 `git rev-parse --short HEAD`＝EXT 回单入册笔在岗）
- 缺陷画像真源＝**勘查取证件在册**：`.collab/audits/QA-EXT-DISPATCH-STALL-勘查取证-20261219.md`（自哈希在册笔 c9d75f9f＝靶 r2/§五/观测缺口节＝本案三组实证与机制指针全在该件）；本票所有码面行号＝**起草轮现读**（非转抄、非记忆）
- 前置票：无施工前置；串行闸见 §状态机与串行闸注
- 候裁点：**三枚**（J-1 修复形态甲/乙／J-2 未知 id 具名拒面是否触对外契约扩面／J-3 定级档位）＝见 §候裁单列·呈裁不自拍
- 止痛归因声明：**不适用**——本票＝查询面表达力缺口补面，零新增重试/兜底/自愈臂；败臂本体（`_submit`/`_wait`/`_lane_worker`）不在本票写域
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝查询面三腿（`h_history` comfy_gateway.py:4105-4111／`h_queue` :4114-4119／`h_gateway_status` :5907 起）＋`Job.history_entry` :314-323＝全在网关进程内出包腿，无平台外 harness，零出网零出端口；
  ② 状态持有问＝**两案分叉随 J-1**：乙案（本席建议）＝现读既有 `JOBS` 内存体扩出包字段＝零新增状态镜像＝单一真相源不动；甲案＝新增内存有界环形败臂册＝**新增派生镜像**＝须与 `JOBS`/metering 册三方对账（本席据此不建议，理由见 J-1）；
  ③ 失效归属问＝全部 producer 自产可自修：出包形制错归本仓工程师修（夹具可回读可修）；A 侧消费/派生面（SILENT900 定时器带）＝**不在本票射程＝不承诺 A 侧行为**（§④ 话术红线白纸）
- 三域归属：仓机制层（查询面表达力）＋对外契约面联动候裁（J-2）
- 威胁实例背书：不适用
- 产品闸状态：不适用新裁（零产品语义新增＝补的是已在册终态事实的可辨识度；对外是否扩契约面＝J-2 候裁呈用户/主理）
- 产品符合性确认：票内验收格全机械可判（G-V1/G-V2/G-V4）；关键例子＝三组在册实证 prompt_id 在查询面出**具名**终态行（含 outcome＝error 与可辨识败因臂名）
- 前端三闸输入声明＝不适用（零前端面；`/monitor` 插件卡 fetch-frame 通用腿只渲标量＝本票若加键须渲得出＝G-V8b 加键形状可渲性抽查随裁 J-1）
- 灰度判据：**具名声明＝不适用**。理由＝本仓无流量切分/百分比灰度机制；本票语义（查询面出包形制）上线即全量生效＝不存在「灰度期内新旧形制并存」载体；开关化仅在 J-2 采「未知 id 具名臂」行为变更时随裁可加一枚附挂节（写域扩两枚＝候裁不预置）。观测面＝查询面读数形制两态（新旧出包字段）＝随换码上线一次换代
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指本仓现码现读＋在册勘查取证件＋API-DOC v5 在册对外契约件）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT）

## ① 目标（缺陷面值全誊·现读核正＋归因）

**主缺＝终态可见性缺口（查询面对「败臂任务」无具名终态表达）。**

现读核正（本票先钉事实面，防票面把话说歪）：

1. **失败确实在台账面在册**：`_metering_close_row`（comfy_gateway.py:1226-1249）在 `_lane_worker` 收口位（:3791-3795）落 `close` 行含 `outcome`/`lat_s`/`legs`——三组实证全在 `data/comfy-split-leg/facade_task_metering.jsonl`：tts `24c60a566f03425bafcd895731ebc481` error@2.0s legs[[full,1101]]（:78368/69）／ace_step_ref2music `8314fd8918c8494fb405c03a3d07dff4` error@6.7s legs[[T,2001]]（:78370/71）／minimax_h3 fl2va `cc543a3569a042a88fc53e48cde4ddab` error@0.3s **legs[]**（:80410/11）。
2. **但查询面三腿无可辨识终态行**（这是缺口本体，措辞按现读钉）：
   - `h_history`（:4105-4111）：`done` 集＝`state in ("done","error")`＝**error 条目本身会出**，然而条目由 `Job.history_entry()`（:314-323）生成，形制只有 `prompt`/`outputs`/`status{status_str, completed}` 三键——**`job.error`（:3779 `str(exc)[:500]`）与败臂身份零入包**（V-d 消费面闭包沿册＝job 内部面从不入 WS/history/queue 报文）；读侧只见 `status_str=="error"`、无败因、无 outcome 词汇、无臂名；
   - `h_queue`（:4114-4119）：只列 `state=="running"` 与 `QUEUE` 待跑＝已 close 任务**零表达**；
   - `h_gateway_status`（:5907 起）：segments 逐段 `in_flight` 聚合（`_running_jobs_by_port` :5864 按 `job.legs` 归因）＝**无逐任务终态行**；提交前败臂 legs[] 空＝连归因面都不出现；
   - 结论：查询面**没有任何一处能把「这个 pid 已以 error 收口、败在哪条臂」说出来**——metering 有、查询面无。
3. **两条败臂本体（现读核对行号）**：
   - 提交前败臂＝`_submit`（:1497-1505）宿主回包无 `prompt_id` → `RuntimeError("submit rejected @%s: %s")`（:1502-1504）——第三例 `legs=[]` 即此臂（勘查取证 §五旁注同判）；
   - 执行错臂＝`_wait`（:1508-1530）读到宿主 history 条目 `status_str != "success"` → `RuntimeError("%s %s failed: %s")`（:1522-1527）；
   - 两臂文案目前**只落两处**＝网关 stdout print（:3780-3781，盘上无在册册＝观测缺口在册）＋WS `execution_error` 帧（:3788-3790，A 侧当日 `/comfy/ws` 连接账 0 行）。
4. **外延臂＝未知 id 查询具名缺位**：`h_history` 对不在 `JOBS` 的 id 走 `done.get(pid, {})`（:4110）＝回**空 dict**、无具名「未知 id」表达臂；对外契约件 API-DOC v5（`.collab/outbox/EXT-2026-12-19-C-A-CGW-API-DOC-v5.md` §2.3 line 147-148）白纸承认「未知 pid／已易失 pid 同样返回 `{}`，与执行窗内读数不可分辨」。
5. **外延实证（本案外部证据形态·只指不代定性）**：A 侧簿键为自侧 `t-…`/`a_task_id`（我方簿键＝`prompt_ext`＝勘查取证 r1 判定行在册），三组「收敛前恒 queued→SILENT900 收敛」＝受理＋900~960s 带；我方三组全部秒级 error close（0.3–6.7s）＝**A 侧派生面与我方在册簿不成对**。本票只补「我方能说清楚」这一面，A 侧消费/派生成因不在本票射程（勘查取证判定行⑤＋§五末句同判）。

**修复后语义（不预设形态·随 J-1）**：败臂任务在查询面出**可辨识具名终态行**（具名 error 形态含 prompt_id/outcome/臂名族），未知 id 查询与「执行窗内空面」**可分辨**；台账面（metering）与 WS 面**零改**（已在册＝零双源）。

**判据要求（G 系草拟·详见 §③）**：败臂任务查询面具可辨识终态行；未知 id 具名拒/具名空态与空 dict 可辨；零 GPU 零活体（账簿/夹具面）；禁动面＝三载体九腿＋H3 三腿哈希钉；parity 滚钉随修口径；话术红线（不承诺 A 侧行为）。

## ② 规格（声明闭集＝本票唯一可写面·形制候 J-1 落定）

1. `gateway/plugins/comfy_split/comfy_gateway.py`（唯一码面·blob 现钉 `adf1c61f8c132da0453176fbd81047208d182c3e`＝ANCHOR 现算）
   - 写面**仅限查询面出包腿**：`h_history`（:4105-4111）、`h_queue`（:4114-4119，若 J-1 采具名臂则此腿只加键）、`h_gateway_status`（:5907 起，若需败臂在场读数只加顶层具名标量键＝沿 INTK-0115「只加键不改既有键」超集律形制）、`Job.history_entry()`（:314-323）或等价的具名终态行组装纯函数；
   - **新增具名臂名册（具名闭集·票面钉名钉形制·施工可加注释不可改语义）**：败臂身份三面值闭集 `submit_rejected`（`_submit` 无 prompt_id 臂）／`execution_error`（`_wait` 非 success 臂）／`wait_timeout`（`_wait` 总预算耗尽臂）＝臂名来源＝`_lane_worker` except 现成 `job.phase`＋异常具名族判定，**禁读异常文本做语义分支**（沿 `_post_failure_unload` 禁读异常文本律）；实现落点＝`_lane_worker` except 分支给 job 附一枚具名臂标（内部字段）＋查询面出包腿读取＝**本体两条败臂 raise 零改**；
   - **零外露律（硬约束）**：新字段只落我方具名臂名＋截断摘要（可截），**宿主 url/vport/端口字面零入包**（沿 EXPVIZ「零 vport 身份」律＋契约 §二硬律码面零端口字面）；key/fp 身份对零新增（V-d 闭包沿册）；
   - 本体零改白纸＝`_submit`/`_wait`/`_free`/`_probe`/`run_passthrough`/`run_generic_ab`/`run_generic_tsplit`/`_lane_worker` 收口与计量挂点/`_metering_submit_row`/`_metering_close_row`/`h_prompt`/`h_generate`/`h_interrupt`/`_deliver`/WS 事件族；
2. `tests/selftest_termdom_rename.py`（查询面验证臂在册家·blob 现钉 `cc5d7fd4cadefadc0d8da414a7fbeff5efb84343`＝ANCHOR 现算）
   - V 系新臂只增不减（格名实施定名·语义格钉死）：
     - V-a 提交前败臂格＝夹具造 `_submit` 无 prompt_id → job.state=error＋legs[]→查询面读数含具名终态行（臂名 `submit_rejected` 字面点名）；
     - V-b 执行错臂格＝夹具造 `_wait` 非 success→臂名 `execution_error` 点名；
     - V-c 等待超时臂格＝夹具造 `_wait` 预算耗尽→臂名 `wait_timeout` 点名（三臂各一枚＝闭集自钉）；
     - V-d 未知 id 格＝`/comfy/history/{pid}` 未知 id 读数与「在途/执行窗内」读数**可分辨**（两臂读数各一点名＝按 J-2 落定形制装钉，两案各钉一版）；
     - V-e 超集律格＝entry 既有三键（prompt/outputs/status）与 `h_queue` 两键、`h_gateway_status` 既有键**逐字段零变**＝只加键直证；
     - V-f 零 vport 身份格＝新字段文本 grep 宿主 url/端口数字字面零命中；
   - 既有臂（T 系／F／K／R／G-K／G-L／G-D 系全格）零回改。
3. `tests/selftest_comfy_split_parity.py`（blob 现钉 `329704046144e7654304800c5d3d1cee89de2c5c`）
   - P1 载荷钉 `comfy_gateway.py` 随修口径滚更（开工轮现值现算沿「先落者为准后滚者为准」）＋册头随登注释一行；P0 目录闭集零变（零新文件＝P0 计数 16 不变）。
4. `.collab/returns/engineer/`（施工回执落位）＋夹具读数件 `.scratch/TK-DEF-VISQUERY-20261219-1/`。
5. （候 J-2 乙案随裁扩面＝若「未知 id 具名臂」采开关化则 `plugin_declaration.py`/`plugin_declaration.json` 各加一枚附挂节＝写域扩两枚＝**不预置、不入本票缺省写域**。）

**禁动面（零触碰清单）**：`gateway/plugins/comfy_split/split_rules.py`（blob 恒等 `6a297574747fe874b9dd64e0a075d6b27cd87608` 入验收 G-V7）；`gateway/plugins/comfy_split/registry_face.py`（**set_path 缺键静默防御面＝另案候排＝不入本票＝白纸申明见 §④**）；`plugin_declaration.py`/`plugin_declaration.json`（缺省态零动）；`split_graphs.py`/`cond_split.py`；三载体全部既有臂（载体一 `_condcache_*`/`cond_cache_*`、载体二 `_reflatent_*`/`reflatent_cache_*`、载体三 `_ditout_*`/`ditout_cache_*`＝九腿形制各立＝哈希恒等反验 G-V4）；`_run_h3_three_leg`（哈希钉 `ab56ef68` 沿册）＋H3_MARKER 快速通道＋`_ab_bridge_paths`（哈希钉 `1099936c` 沿册）；passthrough 判定闸；计量两腿；`gateway_weights.yaml`/`gateway_tiers.yaml`/`gateway_safety_lines.yaml`；配方缓存盘 `split_recipes/**` 零手工触；B 快照图零触（RoundAbout `workflows*.json`/`workflows.local/**` 真源只读白纸沿册）；`models.local.yaml`/真表 `models.yaml` 零触；实例进程零触（零重启零 /free 零申报改动）；ComfyUI 核心与上游插件仓零写（history `status_str`/`messages` 形制只作判据参照＝语义复刻非回填）；`data/**`（含 metering 册＝只读引用零写）；`monitor/**`；`gateway/collector_proxy.py`；`gateway/keyauth.py`；`config.json`；`docs/**`；链上史件零回改、账本零手写。

## ③ 验收标准（全部机械可判·QA 独立跑·零 GPU 零活体）

- **G-V1 败臂具名终态行格（主判点）**：`tests/selftest_termdom_rename.py` 整册 exit 0＝V-a/V-b/V-c 三臂夹具格全绿＝每臂查询面读数含**具名**字段（臂名字面值点名断言）＋prompt_id 键在位＋outcome/终态词汇在位；`h_queue`／`h_gateway_status` 按 J-1 落定形制各一点名读数断言。
- **G-V2 未知 id 可分辨格**：V-d 绿＝未知 id 读数 ≠ 执行窗内空面读数（两读数逐字段可辨）；未知 id 面按 J-2 落定形制断言（具名拒码在位或具名空态键在位，二选一随裁）。
- **G-V3 零 GPU 零活体格**：本票全部新格＝进程内 import 直调＋内存夹具（沿 selftest 先例＝零端口零线程零实例进程）；新格代码面 grep `urllib`/`OPENER`/`aiohttp.ClientSession` 调用形＝**0 命中**；夹具全程零 key 明文；验收窗禁开活体格（若主理另开活体窗＝另行登记不入本票必判格，沿 CONDENSEG G-C5 句式）。
- **G-V4 禁动哈希恒等格**：文本哈希恒等点名钉（termdom T-9f src 读腿形制＝ANCHOR 起草轮现算值入册）＝三载体九腿各立（`_condcache_*`/`cond_cache_*`／`_reflatent_*`/`reflatent_cache_*`／`_ditout_*`/`ditout_cache_*`）＋`_run_h3_three_leg=ab56ef68`＋`_ab_bridge_paths=1099936c`＋`_submit`/`_wait`/`_metering_close_row`/`_metering_submit_row`/`_lane_worker` 函数体哈希恒等（＝败臂本体与计量腿零改直证）。
- **G-V5 在册三组实证账簿面重放格**：以 metering 在册三行（`24c60a56…`/`8314fd89…`/`cc543a35…`）为输入构造等价 Job 夹具→查询面读数点名三枚具名终态在场（两枚含 legs 换算读数、一枚 legs[] 空态具名在场）＝**账簿/夹具面重放**（不重采活体）；读数件随回执落 `.scratch/TK-DEF-VISQUERY-20261219-1/`。
- **G-V6 零触碰与随滚格**：`git rev-parse HEAD:gateway/plugins/comfy_split/comfy_gateway.py` ≠ ANCHOR 值（本票笔在场）＋`split_rules.py`/`plugin_declaration.*`/`registry_face.py` blob ≡ ANCHOR 现值；`git diff --name-only <本票ANCHOR>..HEAD` ⊆ §② 写域；parity 整册绿（P1 comfy_gateway 钉滚更＋P0 计数 16 不变）；现册点名 selftest 族（proxy／registry_consume／consume_legs／switchctrl／termdom／parity／gateway_status／watch_guard_contract）**不新增红**。
- **G-V7 超集律与零身份外露格**：V-e＋V-f 绿＝既有出包键零变（只加键＝契约加键沿超集律零滚版沿 INTK-0115 先例）＋新字段零 vport/宿主身份。
- **G-V8 话术红线格**：本票链上工件（代码注释/回执/登记件）grep「A 侧已修」「A 侧必然」「SILENT900 已解」＝**0 命中**；「不承诺 A 侧行为／只承诺查询面可辨识」口径行在位直证（文本腿字面点名）。

## 候裁单列（三枚·呈裁不自拍·归主理呈用户/前排裁）

### J-1 修复形态（本席建议＝乙案）

- **甲案＝查询面增「近期败臂薄册」**（内存有界环形＋具名字段）：
  - 成本＝新增环形册＋写腿（收口位挂点）＋读腿（新查询面或既有腿加键）＋上界回收腿＝三件新体；
  - 语义面＝**新增派生镜像**＝与 `JOBS`（进程寿命内不清、无 TTL）与 metering 册三源并存＝三问②「状态持有」须答镜像＝双源对账风险在册；
  - 现读反证＝本案三组败臂任务**本就全部在 `JOBS` 内**（同进程、`JOBS` 无清除面＝全文件 grep 仅 `JOBS[ext]=` 两处写入、零 pop/clear/del）＝环形册所解决的「查不到」问题不存在；其真正解决的是 `JOBS`/history 全量面**无界增长**——该面系既有观察项、非本票缺陷本体＝宜另登观察薄票（YAGNI）；
- **乙案（本席建议）＝h_history/`history_entry` 对已 close 任务出具名终态行**（现读 `JOBS` 直扩出包字段＝零新镜像＝单一真相源不动）：
  - 成本＝单件（comfy_gateway.py）出包腿扩字段＋臂名标一处＝最小刀；
  - 语义面＝对外 entry **加键**（超集律、零滚版沿 INTK-0115 先例）＋臂名具名闭集三枚＝契约面小改（API-DOC 随滚另笔＝J-2 联动）；
  - 缺口覆盖度＝本案三组全覆盖（都在 `JOBS`）；重启后易失 pid 的具名面＝依赖 metering 册回读＝**不在本票**（登记为观察项：易失 pid 具名 stub 需账簿回读腿＝成本另算）；
- 随裁面＝G-V1 断言形制与 §②-1 写面范围。

### J-2 未知 id 具名拒面（触对外契约面＝契约扩面票联动候裁）

- 现契约白纸＝API-DOC v5 §2.3（自哈希 `69ec5471…` 在册）＝「未知 pid／已易失 pid 返回 `{}` 与执行窗内读数不可分辨」＝**要改对外语义**；
- 具名拒先例在册＝v5 G3 五枚具名拒码（400 `bad_generate_body`／403 `registry_path_unset`／403 `not_in_registry`／403 `references_unsupplied`／500 `generate_render_failed`＝只落 generate 路新面、旧面零变）＝本枚属**查询面旧面语义变更**＝比 G3 先例更重（旧面在用语义改）；
- 机械安全注（本席现读支撑）＝`JOBS[ext]` 写入在 `QUEUE.append` **之前**（:4094；generate 路 :908）＝任何真受理 pid 自受理起即在册＝「未知 id」不可能是「尚未登记的真任务」＝具名化不误伤在途任务＝这是本臂可安全具名化的现读依据；
- 风险如实呈＝A 侧现姿势＝「轮询须持续到非空」（v5 §2.3/§3.1）＝若 A 以自侧 id 轮询（本案 r1 判定行＝A 簿键非我方簿键），具名拒会把「静默到超时」变「即刻可见」＝**收益面**；但若 A 有「空 dict＝继续等」硬分支逻辑，具名拒可能触发其新分支＝**A 侧消费面行为＝本票不承诺不预测**（话术红线）；
- 三案候裁＝甲（本席建议·最小语义）＝**具名空态**（200＋`{}` 内具名键或独立具名小对象＝不破「非空即终态」判空姿势的最小改动需随裁）；乙＝具名拒码（404/400 族新码＝触 v5 契约扩面票联动＝另笔 API-DOC 随滚）；丙＝本票只做败臂具名行、未知 id 面另票；
- 随裁面＝G-V2 断言形制＋是否另开契约修订票（API-DOC v6）。

### J-3 定级档位（本席建议 P2·随决策者裁）

- 论据＝①零 GPU 损耗、零资源白烧（对比 DEF-CONDENSEG P1 定级账＝图族级必红＋每发白烧昂贵 TE 段）；②失败本体与台账收口**已在册且秒级**（缺陷不在「失败」在「说不出」）；③但影响面＝外部可见面（A 侧联调消费面）＋排障时长（三组实证 900s 假静默带×3 案＋stdout 不在册致实例侧败因不可取证）＝非纯内部观感；④修复面单件最小刀＝可修性高；
- 建议＝**P2（中）**；若主理采「外部可见面缺陷一律 P1」口径则随裁（DEF-CONDENSEG/REFWIRE 定级账在册可参照）＝定级确认归决策者（§18⑩）。

## ④ 边界约束

- **话术红线（硬）**：本票只承诺「我方查询面对败臂可辨识」＝**不承诺 A 侧行为**；禁写「A 侧 900s 静默已修」「SILENT900 消解」「A 侧不再超时」；收口话术真源口径＝「我方查询面终态可辨识面补齐，A 侧消费/派生面成对性另账」；
- **A 侧簿键映射不在本票**：r1 判定行在册（`t-…`/`a_task_id` 非我方簿键＝映射面不在册）＝id 映射/具名别名面属独立候办（若主理欲追另票，不并本票）；
- **set_path 缺键静默防御面＝另案候排＝不入本票＝白纸申明**：勘查取证 §三在册（registry_face.py:332-357 末跳失败静默 return False＝无具名拒无兜底）＝该腿＝注册名装载路、与本案整图路（kind_task=passthrough）路径不相交（同件判定行④）＝本票 `registry_face.py` 入 deny＝零触碰；
- **观测缺口三条不在本票销账**（沿勘查取证「观测面缺口」节）：网关 stdout 无盘上在册册（具名错误文案不可回读）、实例 console 册断代、门路账不含 pid 查询参数——本票补的是**查询面表达力**，不补 stdout/console；若主理欲补 stdout 在册册＝另票（日志面＝另一写域）；
- **`JOBS` 无界增长观察项如实登记**（进程寿命内不清、无 TTL＝history 全量面随进程寿命增长）＝非本票本体＝宜另登观察薄票（若 J-1 采甲案则并入该形态一并裁）；
- **重启易失 pid 具名 stub＝本票不做**（需 metering 账簿回读腿＝成本另算）＝登记为观察项；
- 同源引用纪律：缺陷定性真源＝勘查取证件（c9d75f9f）＋本仓现码现读（行号锚随段）；对外契约现状真源＝API-DOC v5（只指不复写不回填）；A 侧叙述＝只引在册回单件（`.collab/outbox/EXT-2026-12-19-C-A-DISPATCH-STALL-REPLY-v1`）＝不代 A 侧结案；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔VISQUERY〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；API-DOC 若随滚＝契约修订另笔另票（J-2 随裁）；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/comfy_gateway.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`、`.scratch/TK-DEF-VISQUERY-20261219-1/**`
- path_globs（architect 臂）：**无**（本票零对表读数勘正件＝零 W-1 面；API-DOC 随滚＝契约修订另笔另票不入本票）
- deny_globs：`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/split_rules.py`、`gateway/plugins/comfy_split/split_graphs.py`、`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/plugin_declaration.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway_weights.yaml`、`gateway_tiers.yaml`、`gateway_safety_lines.yaml`、`data/**`、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、`docs/**`、`.work/split_recipes/**`、RoundAbout 仓全路径（`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/**`＝仓外白纸）、ComfyUI 核心其余路径（真源只读）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- 在途对位（起草轮任务面板＋账本现读）：无在途 engineer 施工票（DITOUT/CACHEON 全完结＝`comfy_gateway.py` 无他票写权在场）；`TK-UNIGW-MMDINT-20261214-1`＝节点4 验收在途＝零写权交集；
- 放行前核对义务（沿现册登记律）：开工窗若再现 `comfy_gateway.py` 同件票＝天然互斥＝核对在途票收口笔在场＋parity P1 钉现值现算沿「先落者为准后滚者为准」；
- 与 J-2 契约修订票若另开＝两票串行（API-DOC 随滚须在码面收口之后）＝排程归主理。

## claim 登记表引用申报

- 本票零引用 claim 登记表实例件（全仓无该表装载实例）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT 先例句式＋勘查取证件:113 口径）。

## 放行登记（票面尾段 append）

（待放行笔）

（缺陷票 draft·完·候票前复核转正＋租约签注候主理排程·三候裁点 J-1/J-2/J-3 呈裁未自拍·开票笔 commit 与 drafting 账本登记随主理冻＝本席未做）

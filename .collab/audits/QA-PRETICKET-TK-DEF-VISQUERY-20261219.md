# QA-PRETICKET-TK-DEF-VISQUERY-20261219 · 票前复核判词（TK-DEF-VISQUERY-20261219-1 rev-1 转正面·查询面终态可见性缺口缺陷票·只审票面）

- 复核席位：QA 席票前复核窗（qa-visquery-pre＝只读代码/票面/账簿＋本件唯一治理写入＋读数件落 `.scratch/QA-VISQUERY-PREV/`＝零改码零改票面零动租约零动账本＝不 commit 不 push）
- 复核对象：`.collab/tickets/drafts/TK-DEF-VISQUERY-20261219-1-visquery-draft.md`（rev-1 转正面＝现算 sha256 前8 `bd4096d9` 与主理转正笔面值恒等·164 行；开票原面 `2864bed8` 沿 8dcef0b 笔在册可追）
- 形制先例＝`.collab/audits/QA-PRETICKET-TK-FEAT-DITOUT-20261219.md`（自哈希现算 `cf01232e…` 恒等＝绿/黄/红判定＋O 系观察格制）
- 复核窗时序＝两窗制（沿主理指令）：开窗时票面自哈希现算＝`2864bed8`（＝开票面值三裁未落）→先做 1/2/3/5 格；收主理「三裁已落」信号（转正笔 `f68c73c`）→现读 `bd4096d9` 新面补 4/6 格→全格落本件
- 复核时点读数＝`git rev-parse --short HEAD` 现跑＝`f68c73c`（转正笔在岗）；票面 ANCHOR＝`bafd29a` 在场✓；`git diff --name-only bafd29a..HEAD`＝恰一枚＝本票 draft（开票笔＋转正笔均只动票面＝代码/测试 blob ANCHOR..HEAD **零漂**＝A-1 直证）；工作树 tracked 零脏（`git status --short` 现跑＝仅未跟踪 `nul` 一枚＝非本窗产物＝如实登）
- 前置件现读在场＝缺陷画像真源 `.collab/audits/QA-EXT-DISPATCH-STALL-勘查取证-20261219.md`（自哈希在册笔 c9d75f9f＝r1 簿键判定行/§五滞后机制判定行/观测缺口节全现读在场）✓；对外契约件 `.collab/outbox/EXT-2026-12-19-C-A-CGW-API-DOC-v5.md`（票面钉自哈希 `69ec5471…`＝本席按「全文去自哈希行」约定复算＝`69ec54714a…` **恒等**✓＝§2.3 line147-148「未知 pid／已易失 pid 同样返回 `{}` 与执行窗内读数不可分辨」白纸现读在场）✓
- 租约在场＝`.collab/ledger/leases.jsonl` 现读 grep VISQUERY＝**零命中**＝本票租约未实例化（＝票前复核在签注之前的正常对位＝非红）；末行仍为 DITOUT f00060e3
- claim 投递前对账义务申报＝本复核件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋在册取证件只读复算）＝槽行义务不适用＝如实申报沿先例句式（REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT）
- 本席读数码片落 `.scratch/QA-VISQUERY-PREV/visquery-prev-replay.json`（函数体哈希全册＋blob 对拍＋自哈希复算＝gitignore 域沿前例）

---

## 甲·缺陷真实性现读反验（格1·起草席读数零采信·全条独立重算）

**A-1 三败臂行号锚逐条独立重算（全部现读命中）**

| 票面锚 | 现读实码 | 判定 |
|---|---|---|
| `_submit` 无 prompt_id raise＝:1502-1504 | :1502 `if "prompt_id" not in r:` → :1503-1504 `RuntimeError("submit rejected @%s: %s")` | ✓ |
| `_wait` 非 success raise＝:1522-1527 | :1524 `st.get("status_str") != "success"` → :1527 `RuntimeError("%s %s failed: %s")`；:1530 预算耗尽 `RuntimeError("timeout waiting %s %s")` | ✓ |
| `h_history` 未知 id `done.get(pid,{})`＝:4110 | :4110 逐字在场（:4107-4108 done 集＝`state in ("done","error")`） | ✓ |

**A-2 `Job.history_entry()` 形制核验（:314-323 现读）**＝出包仅三键 `prompt`/`outputs`/`status{status_str, completed}`——`outcome` **键**零出现、败因/臂名零入包；票面措辞「无 outcome 词汇、无臂名」与实码吻合（`status_str` 值域含 `"error"` 字符串＝票面「error 条目本身会出」的核正句与实码同判＝票没把话说歪）✓；`job.error` 赋值＝:3779 `str(exc)[:500]` 现读在场；其消费面＝:3781 stdout print＋:3790 WS `execution_error` 帧＝**零入 history 出包**＝票面「两臂文案只落两处」直证✓

**A-3 `h_queue`/`h_gateway_status` 对已 close 零表达（现读）**＝`h_queue` :4115 只列 `state=="running"`＋QUEUE 待跑✓；`h_gateway_status` :5907 起＝segments 逐段 `in_flight` 聚合＋顶层三标量键＋ports 白名单臂——**无逐任务终态行**✓；归因腿 `_running_jobs_by_port` :5864-5887 按 `job.legs` 计且 :5879 `if state != "running": continue`＝已 close 连归因面都不出现（legs[] 空更甚）✓

**A-4 「JOBS 写入先于 QUEUE.append」＋无清除面（J-2 具名化不误伤在途的支撑面独立重算）**＝:4093-4096（h_prompt 路）与 :905-910（h_generate 路）两路均 `JOBS[ext]=job` 在 `QUEUE.append` **之前**✓；全文件 grep `JOBS`＝仅 `JOBS = {}` :326＋两处 `JOBS[ext] = job`（:908/:4094）＝**零 pop/clear/del**（`SEG_JOBS.pop` 是另一册）✓＝票面「败臂任务本就全在册＝甲案『查不到』不存在」现读反证成立✓

**A-5 metering 三组实证锚现读在场（:78368/69／:78370/71／:80410/11 逐行点验）**＝tts `24c60a56…` submit↔close `outcome:"error"` `lat_s:2.0` `legs[["full",1101]]`；ace_step `8314fd89…` error@6.7s `legs[["T",2001]]`；minimax_h3 fl2va `cc543a35…` error@0.3s `legs:[]`——三组与票面 §①-1 逐字段吻合✓（册 96761 行在场＝G-V5 账簿面重放输入在场）

**格1 判定＝绿**（三败臂本体＋查询面缺面＋在册台账三条全独立重算吻合；票面核正句与实码零歪）。

## 乙·判据可验收性（格2·G-V1~V8 逐格＋两枚自洽缺陷点名）

逐格性质（本窗现读）：G-V1 机械可判（落裁后＝h_history 具名 stub 点名＋h_queue/h_gateway_status 读数对 ANCHOR 等价＝夹具格可跑）／G-V2 机械可判（两读数逐字段可辨＝V-d 进程内可达）／G-V3 机械可判（grep 判据先跑＝termdom 现册 `urllib`/`OPENER`/`aiohttp.ClientSession` **0 命中**＝判据可跑直证；进程内调查询面先例在册＝`start_runtime`+`handle_request` :6446/:6577＋T1a `GET /comfy/queue` 键闭集钉先例＝V-e「h_queue 两键零变」夹具形制可达✓）／G-V4 机械可判（见下缺陷①）／G-V5 机械可判（三锚现读在场＋Job 夹具可构）／G-V6 机械可判（blob/diff/点名八册＝八册基线本窗全现跑＝proxy 94/94＋registry_consume 46/0＋consume_legs 17/17＋switchctrl 23/0＋termdom 198/0＋parity 55/0＋gateway_status 18/18＋watch_guard_contract 22/0＝「不新增红」基线全绿在岗；解释器口径＝anaconda3 基座沿 termdom 册头）／G-V7 机械可判／G-V8 机械可判（文本腿 grep）。

**缺陷①（必呈）G-V4 `_lane_worker` 哈希钉与 §②-1 臂名标挂点直接冲突**：§②-1 白纸「实现落点＝`_lane_worker` except 分支给 job 附一枚具名臂标」＝该分支居 `_lane_worker` 函数体内；G-V4 却点名钉「`_lane_worker` 函数体哈希恒等（＝败臂本体与计量腿零改直证）」＝乙案按票面规格施工后 `_lane_worker` 全体哈希必变＝G-V4 该枚**必红**＝两字段面互斥。本席现算 `_lane_worker` 函数体 sha256 前8＝`19ffb017`（termdom `_body` 形制＝读数件）可作 ANCHOR 钉值备用。修复方向呈参不代拍＝(a) G-V4 `_lane_worker` 钉面收窄为「收口与计量挂点区段哈希恒等」（§②-1 本体零改白纸原文本就是「`_lane_worker` **收口与计量挂点**」＝钉面措辞随白纸对位）＋except 分支臂名标为写域内唯一改动点点名豁免；或 (b) 臂名标组装抽独立具名函数（本体入 G-V4 新钉）＋`_lane_worker` except 行改动入写域声明。

**缺陷②（必呈）三臂闭集的执行错/超时两臂区分无机械腿**：三 raise 臂全为 `RuntimeError`（:1503/:1527/:1530 现读）＝「异常具名族判定」零区分面；票面同时白纸「禁读异常文本做语义分支」＋「本体两条败臂 raise 零改」＋G-V4 钉 `_wait`/`_submit` 函数体恒等＝`execution_error` vs `wait_timeout` 在禁读文本＋raise 零改＋本体零改三条件下**无落点**（`submit_rejected` 可由 legs[] 空＋phase 词汇派生＝唯一可派生臂）。V-b/V-c 夹具格按现规格施工不可两臂点名＝验收格不可达。修复方向呈参不代拍＝(a) 三 raise 点改具名异常子类（须随滚「raise 零改」白纸＝修票面）；(b) `_wait` 超时臂 raise 前置 job 具名旗标（须随滚 `_wait` 本体零改白纸与 G-V4 钉面）；(c) 闭集降为两臂（`wait_timeout` 并 `execution_error`＝随滚 §②-1 闭集三枚白纸）。三案皆触票面白纸＝归架构席/主理修票另笔。

**格2 判定＝黄**（八格性质全可判＋G-V5/G-V3 载体在场可跑，但 G-V4×§②-1 互斥与三臂闭集无机械腿两枚＝票面需修票另笔方可开工不撞必红格）。

## 丙·禁动面完备（格3·哈希钉独立重算＋deny 面核验）

- 三载体腿族家底现读＝`_condcache_*`/`cond_cache_*`／`_reflatent_*`/`reflatent_*`／`_ditout_*`/`ditout_*` 三族全量 grep＝**30 枚具名腿在册**（读数件 function_body 全册现算九腿族逐枚入册：载体一 cond 族八枚值与 DITOUT 窗 A-2 在册钉逐枚恒等零漂＝跨窗自洽✓）；
- 在册两钉独立重算＝`_ab_bridge_paths`＝`1099936c…` **MATCH**＋`_run_h3_three_leg`＝`ab56ef68…` **MATCH**（termdom t16 `_body` 形制现算）✓；
- 两败臂本体＋计量两腿 ANCHOR 现算值入读数件（`_submit 1745c147`／`_wait 73707024`／`_metering_close_row b840c89b`／`_metering_submit_row 4144bf13`）＝G-V4「ANCHOR 起草轮现算值入册」载体本窗已备（开工轮现值现算沿「先落者为准」沿册）；
- deny_globs 核验＝含 `registry_face.py` ✓（§④ set_path 缺键静默防御面另案白纸行在票面 line122＝registry_face.py:332-357 现读在场＝末跳失败静默 return False 与票面描述吻合）＋split_rules/split_graphs/cond_split/plugin_declaration 两枚/data/**/monitor/gateway 两件/config.json/docs//配方盘/RoundAbout 仓外白纸全列✓；`split_rules.py` blob ANCHOR 现算＝`6a297574747fe874…` 与票面钉恒等✓；
- 微差观察（非红）＝票面禁动面「H3_MARKER 快速通道」字面码内**零命中**＝实码名＝`SPLIT_MARKERS`（:274 别名位）＋`split_rules.h3_markers_in`（:1708 调用位）＝语义所指唯一（H3 结构签名快速通道）＝命名漂移观察 O-1。

**格3 判定＝绿**（九腿族＋H3 两钉＋本体/计量四腿＋deny 面全完备；O-1 命名漂移不碍语义唯一指涉）。

## 丁·话术红线（格5·票面 grep＋口径行在场）

- 三禁词现读 grep 票面＝「A 侧已修」「A 侧必然」「SILENT900 已解」＝**0 命中**（唯一相邻行＝G-V8 判据定义行自引禁词语境＝合规）；
- 「不承诺 A 侧」口径行现读 **4 处**在位（三问③/§①-5/J-2 风险行/§④红线行）；§④ 收口话术真源口径行白纸在位（「我方查询面终态可辨识面补齐，A 侧消费/派生面成对性另账」）✓；
- §①-5「只指不代定性」＋同源引用纪律「A 侧叙述＝只引在册回单件＝不代 A 侧结案」两行在位✓。

**格5 判定＝绿**。

## 戊·契约面自洽（格4·rev-1 现读·J-2 甲案落裁面）

- **旧面语义变更如实呈＝在位**：J-2 节「本枚属查询面旧面语义变更＝比 G3 先例更重」行保留（line107）＋风险如实呈行保留（line109＝「A 以自侧 id 轮询＝即刻可见收益面／A 若有『空 dict＝继续等』硬分支＝可能触发其新分支＝本票不承诺不预测」）＝风险面零遮蔽✓；机械安全注（JOBS 先写后 append＝具名化不误伤真任务）本席 A-4 独立重算成立✓；
- **API-DOC 联动口径白纸＝在位**：落裁登记 line104「不动 API-DOC 契约扩面（HTTP 状态码面零变＝仍 200＋…超集律覆盖＝零 v6 联动）」＋G-V2 落裁标记「HTTP 状态码面零变＝API-DOC 契约扩面不触发」＋§②-5 扩面作废注记＋§状态机注 v6 串行条件枝关闭＋§④「对外契约现状真源＝API-DOC v5（只指不复写不回填）」＝「本票不动契约文档」口径白纸闭合✓；
- **缺＝文档现势漂移无转登行**（观察 O-2）：甲案落地后 h_history 未知 id 面不再是 `{}`＝v5 §2.3 line148「未知 pid／已易失 pid 同样返回 `{}`…不可分辨」的**白纸描述**将与实现漂移——超集律覆盖的是「出包加键不触滚版」，不覆盖「文档已白纸声明的不可分辨性被改」＝票面无「§2.3 文面随收口转登/另笔勘注」义务行＝建议收口登记随带一条 v5 文面滚动义务（沿 DITOUT O-2 §2.4 转登先例）；不阻断＝观察；
- 甲案子形制（`{}` 内具名键 vs 独立具名小对象）＝原候裁句「不破『非空即终态』判空姿势的最小改动需随裁」＝落裁未点名子形制＝两子形制 V-d 判据均可判（未知 id 读数≠执行窗读数）＝开工轮若触歧义经主理呈一笔即可＝观察 O-3。

**格4 判定＝绿**（带观察 O-2/O-3）。

## 己·三裁落字到位核验（格6·rev-1 逐处在场性）

| 裁点 | 落字处（现读点名） | 判定 |
|---|---|---|
| J-1 乙案 | 票头票型行落裁标记＋三问②落裁＋§①修复后语义落裁＋§②-1 写面缺省收敛＋§③G-V1 收紧＋J-1 节落裁登记（line90＝乙案裁死＋现读反证采信）＋**JOBS 无界增长移 §④ 边界白纸定判行**（line124 落裁注＝观察另登不入本票）＋甲案废案注记保留 | ✓ |
| J-2 甲案 | J-2 节落裁登记（line104＝甲案裁死＋**乙案/丙案作废注记点名**）＋§②-2 V-d 只钉甲案一版＋§②-5 扩面作废注记＋§③G-V2 收紧＋§状态机条件枝关闭＋租约段核注行（path_globs 对等不变＝收紧落单文件内部） | ✓ |
| J-3 P2 | 票头定级字段滚「P2（中）·已落裁确认」（line10）＋J-3 节落字行（line116＝§18⑩ 决策者确认在岗）＋rev-1 批文登记三裁照登（line158-160） | ✓ |

rev-1 滚面对位清单（line161）八处与票面逐处现读咬合＝append-only 纪律兑现（开票原文保留供追溯逐处在场）✓。

**格6 判定＝绿**。

## 庚·观察项（不阻断放行）

- **O-1（H3 快速通道命名漂移）**：票面禁动面「H3_MARKER 快速通道」字面码内零命中＝实码 `SPLIT_MARKERS` :274＋`h3_markers_in` :1708＝语义唯一指涉无歧义＝开工轮 G-V4 施工按实码名对钉即可＝不改票面不碍判；
- **O-2（API-DOC v5 §2.3 文面漂移转登缺行）**：甲案落地后「未知 pid＝`{}`＝不可分辨」白纸描述与实现漂移＝票面无随收口转登义务行＝建议主理收口登记随带 v5 §2.3 文面勘注/滚动义务一笔（沿 DITOUT O-2 先例）；
- **O-3（J-2 甲案子形制未点名）**：具名键居 `{}` 内 vs 独立具名小对象＝落裁未细分＝两形制 G-V2 均可判＝开工轮歧义经主理呈裁一笔即可；
- **O-4（G-V4 九腿＋本体五枚钉值未入票面）**：票面仅具名钉值 `ab56ef68`/`1099936c`＋split_rules blob＝九腿族与 `_submit`/`_wait`/计量两腿/`_lane_worker` 钉值＝「ANCHOR 起草轮现算值入册」＝本窗读数件已备全册现算值（含载体一八枚与在册钉跨窗恒等直证）＝开工轮现值现算沿「先落者为准后滚者为准」沿册；
- **O-5（工作树未跟踪 `nul` 一枚）**：`git status --short` 现跑＝`?? nul`＝非本窗产物（本席零写工作码面）＝疑为历史误建空文件＝如实登记归主理处置（.gitignore 域外未跟踪＝不入 diff 面＝不碍判）。

## 辛·总判

**判定＝可放行·带修票必办两枚**（绿 **5**·黄 **1**·红 **0**·观察 **5**）。

六格＝格1 缺陷真实性**绿**（三败臂＋查询面缺面＋JOBS 无清除面＋三组实证锚全独立重算吻合）／格2 判据可验收性**黄**（八格性质全可判、G-V3/G-V5 载体在场可跑、八册基线全绿，但 G-V4 `_lane_worker` 哈希钉×§②-1 臂名标挂点互斥＋三臂闭集 `execution_error`/`wait_timeout` 无机械区分腿＝两枚均为票面白纸互斥＝**开工前须修票另笔**（修复方向三案已呈＝归架构席/主理），否则施工后 G-V4/V-c 必撞红）／格3 禁动面**绿**／格4 契约面**绿**／格5 话术红线**绿**／格6 三裁落字**绿**。

须补项＝两枚（乙·缺陷①②＝修票另笔＝票前复核判词不代拍修复方案）；观察五枚随放行笔。

## 壬·席位申报与白纸申明

- 判词归签字席＝本件＝票前复核结论面（可放行＋修票必办清单＋观察）＝节点1~3 三签、租约签注实例化、节点4 验收、收口归各签字席/独立窗＝本席不自写自判；缺陷定级 P2 已由 §18⑩ 决策者确认在岗＝本席不出定级判词（定级复核另格另窗沿册）；
- 写域＝`.collab/audits/`（本件一枚）＋`.scratch/QA-VISQUERY-PREV/`（读数一件）；票面/代码域/租约账本/`docs/`/`.archive/`/配方盘/RoundAbout 真源/metering 册零写触（账簿面重放＝只读 sed/grep）；**不 commit 不 push**（随主理收口笔入链·沿主理指令）；
- 全部直证＝本席现读现跑（甲/丙/戊/己各节），未采信账本外状态源与起草席回执读数；两窗时序沿主理信号（开窗 1/2/3/5＋收「三裁已落」信号补 4/6）；同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；
- 检索申报＝本窗检索仅＝锚点定位（grep 行锚/名册）＋受控查证工序步（制度⑧豁免面＝节点 2/3 声明式查证）＝无自选取证；
- claim 投递前对账义务＝本件零引用 claim 登记表实例件＝槽行义务不适用＝如实申报沿先例句式；
- 哈希链输入随登：draft 原面 `2864bed8`｜rev-1 面 `bd4096d9`｜ANCHOR `bafd29a`｜开票笔 `8dcef0b`｜转正笔 `f68c73c`（＝复核时点 HEAD）｜勘查取证件 `c9d75f9f`｜API-DOC v5 自哈希 `69ec5471`（去自哈希行复算恒等）｜先例判词 `cf01232e`｜在册钉 `ab56ef68`/`1099936c` 现算 MATCH＝链闭合归主理收口笔。

（QA-PRETICKET-TK-DEF-VISQUERY-20261219 · TK-DEF-VISQUERY-20261219-1 · 完）

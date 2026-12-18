# 节点4 独立验收判词 · TK-DEF-VISQUERY-20261219-1（查询面终态可见性缺口＝h_history 具名终态 stub＋未知 id 具名空态·乙案＋甲案＋rev-2 两修裁）

- 席位＝QA 验收席 qa-visquery-n4（独立窗·fresh eyes＝工程席已完工但本席不抄其回执自判＝逐格独立复跑／独立重算／独立探针；本席票前复核判词 `1e2cbbc7` 出过＝沿先例允许，验收独立复跑不采信回执）
- 验收对象＝施工笔 `f96f7a2`（开工锚 `6e26eae`＝产品范围签笔在岗；票面 rev-2 sha8 `d67aa5a8`＝判据真源；租约 `6b25e6da` 三 glob 在册）
- 判据真源＝票面 §③ G-V1~G-V8＋三裁两修裁（J-1 乙案／J-2 甲案／J-3 P2＋修票① b 案／修票② c 案）＋§② 写面三处收紧＋§④ 边界白纸
- 测试解释器＝`C:/ProgramData/anaconda3/python.exe`（3.11.5）＋`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11）双解释器对值复跑
- QA 读数件留档＝`.scratch/QA-VISQUERY-N4/`（`qa_gv4_hashes.py`＋`qa_gv4_readings.json`＝G-V4 钉族双形制独立重算三锚交叉；`qa_vq_probe.py`＋`qa_vq_probe_readings.json`＋logs＝G-V1/V2/V5/V7 独立探针真装载腿×2 解释器；`logs/`＝八册×2 解释器 log＋旧册跑新码 log；`diff_added_lines.txt`＝G-V3 diff 新增行 grep 面）
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔归各签字席；本席零 git add／零 commit／零 push（走账归主理）；写域＝`.collab/audits/` 一枚＋`.scratch/QA-VISQUERY-N4/`（gitignored）；账本/票面/代码/docs/data 零触
- 投递前对账槽行＝本票链上无 claim-commitment-governance claim 登记表实例件（票面白纸＝本票零引用该表＝槽行义务不适用）＝按席位义务如实登记随件不静默投递（沿 REFWIRE/REGCONSUME/CONDENSEG/CONDCACHE/REFLATENT/DITOUT 先例句式）

## 〇、输入面核对（前置）

- 载荷三处代码面现读对位票面 rev-2 落裁＝①`Job.history_entry()` 已 close 任务加 `close` 一键（outcome/arm/error）②读侧具名纯函数 `_named_close_stub`（只读 legs/state/error 三既有属性＝闭集两枚 legs 单字段派生律）③`h_history` 未知 id 具名空态 `unknown_prompt_id`（HTTP 仍 200）＝三处全在＝乙案＋甲案＋修票①②落点对位 ✓
- 工作区＝HEAD `f96f7a2` tracked 零脏；四件工作树 `git hash-object`＝链上 blob 4/4 恒等（零漂直证）；blob 现算＝comfy_gateway `c8409144…`／termdom `e0695a22…`／parity `4e792188…`＝与回执申报恒等 ✓
- 租约 `6b25e6da…` 账本现读在册（leases.jsonl 恰一枚＝engineer 臂三 glob＝comfy_gateway.py／tests/**／.collab/returns/engineer/）；租约哈希＝状态机签发形制＝本席四型常见 JSON 编码现算均不匹配该值＝哈希重算面不可复现＝如实登（本格判定按 glob 面⊆判＝见格十二）

## 一、十二格逐格读数表（全部本席独立复跑／独立重算／独立探针）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **1 八册双解释器现跑** | termdom 221/0（198 基线零回改＋V 系 23 枚）＋其余七册与票前值恒等 | 本席现跑双解释器同值＝termdom **221/0 exit0 ×2**（V 系点名臂 23 枚全绿＝V-a/V-a2/V-a3/V-b/V-c/V-d/V-e1~e5/V-f/G-V5×2/G-V4×2/G-V4-b/VA-1/G-V3×2/G-V8×3＝221−198＝23 恒等）／parity **55/0 ×2**＋P0 closed-set 恰 16 枚 PASS 在场／switchctrl **23/0 ×2**／proxy **94/94 ×2**（心跳两跑零红在场＝sse heartbeat/gate-events 两枚 PASS 现读）／registry_consume **46/0 ×2**／consume_legs **17/17 ×2**／watch_guard **22/0 ×2**／gateway_status anaconda **18/18 exit0**＋cu130 首跑 18 PASS 0 FAIL 但 exit1（安全删除闸 `[SAFE_DELETE_BULK_CONFIRM_REQUIRED]` 拦该册 scratch 清理致汇总行未出＝环境层拦截非码面红＝沿先例重跑一次＝**18/18 exit0** 绿＝见观察 O-1）＝八册与票前基线（1e2cbbc7 窗值）恒等＝零新增红 | **PASS** |
| **2 G-V1 主判点独立探针** | 自写夹具真装载腿（零 monkeypatch 开关）构造已 close error 任务＝h_history 点名可得具名终态行＋legs 派生律两型直证＋既有出包键零变超集律 | 本席独立探针（`qa_vq_probe.py`＝start_runtime 装载面拉起＋handle_request 真腿＋Job 夹具本席自写＝两解释器 **16/16 绿**）＝QV1-a legs 空型 close 键在位 outcome=error arm=**submit_rejected**＋prompt_id 键在位；QV1-b legs 非空型 arm=**execution_error**（派生律两型直证）；QV1-c **派生律单字段翻转直证**＝同一 job 只翻 legs 一枚字段＝臂名 submit_rejected↔execution_error 翻转（legs 单字段派生律的构造直证＝票面 rev-2 派生律语义零超发）；QV1-f done 态 stub 恰 `{outcome:done}` 一键（arm/error 不出现＝不猜）；QV1-g 未 close 态 entry 三键既有形制（close 键缺位）；QV1-h error 摘要卫生腿＝`://` 记号整枚换 `[host]`＋截断≤200；QV1-e done 全量面含败臂 pid 具名终态行（点名可得） | **PASS** |
| **3 G-V2 未知 id 具名空态** | unknown_prompt_id 键在位＋HTTP 200＋三态可辨（未知具名／在途裸空 dict／已 close stub） | 探针 QV2-a＝未知 id 回 **200＋`{"unknown_prompt_id": pid}`**（面值回显）；QV2-b 三态可辨＝未知具名空态 ≠ running 在途裸空 dict（`{}`）≠ 已 close entry（逐字段可辨）；QV2-c 全量面零污染（未知 id 不入 done 集）；HTTP 状态码面零变＝甲案零契约扩面兑现（API-DOC v5 §2.3 加键超集律覆盖＝零 v6 联动直证） | **PASS** |
| **4 G-V4 禁动哈希独立重算** | 钉族逐枚 ast 现算对拍＋`_named_close_stub` 新钉对申报 b5f7f800＋VA-1 四枚 async 钉在场 | 本席双形制独立重算三锚交叉（`qa_gv4_hashes.py`＝选段形制〔termdom `_body`/`_vq_abody` 同律〕＋ast `get_source_segment` 独立形制）＝**选段形制 14/14 对申报恒等**＝`_lane_worker 19ffb017`（整函数钉升格兑现）／`_submit 1745c147`／`_wait 73707024`／`_metering_close_row b840c89b`／`_metering_submit_row 4144bf13`／`_run_h3_three_leg ab56ef68`／`_ab_bridge_paths 1099936c`／h_queue `541c1e9f`／h_gateway_status `3b8b7a48`／新钉 `_named_close_stub` **b5f7f800**＝申报值恒等（ANCHOR `bafd29a`＋开工锚 `6e26eae` 处不存在现算直证＝诚实申报成立）／VA-1 四枚在场恒等＝h_prompt `4672c143`／`_registry_h_generate 0c3f59fe`（h_generate 实码具名＝现读 :796 在岗＝命名漂移如实对钉沿册）／h_interrupt `13768910`／`_deliver 9f0526e7`；**ast 形制三锚（bafd29a/6e26eae/f96f7a2）13 枚既有函数全恒等**＝本体零改的第二形制直证（形制间哈希值差＝尾注边界差＝非本体差＝观察 O-4）；`h_history` 本体随写面滚现算＝`afffbbfe`（两锚）→`3005120f`（HEAD）＝不入恒等钉如实申报兑现 | **PASS** |
| **5 G-V5 账簿面在册三组重放** | metering :78368/69・:78370/71・:80410/11 三组＝不重采活体 | 本席现读账簿真源（`facade_task_metering.jsonl` 96761 行只读）＝三枚 close 行在场恒等＝tts `24c60a56` error legs[[full,1101]]／ace_step `8314fd89` error legs[[T,2001]]／minimax_h3 `cc543a35` error legs[]（探针 QV5-a）；三组→等价 Job 夹具→stub 直调＋h_history 真腿**六读全对**＝两枚 legs 非空→execution_error／一枚 legs 空→submit_rejected（QV5-b per=[T,T,T,T,T,T]）＝零活体重采；本窗跑后账簿行数 96761 恒等＋tracked 零脏＝data/** 零写直证 | **PASS** |
| **6 G-V3 零 GPU 零活体** | diff 新增行 grep urllib/OPENER/ClientSession 零命中＋本窗零活体开火 | 本席现算：`git show f96f7a2` 新增行 490 行＝三 token 命中 5 处**全部**＝tests 册内 grep 判据自身 token 字面（测试的扫描行与注释＝自指非调用形）；**comfy_gateway.py 新增行三 token 零命中**；调用形扫描（`urllib.`/`urllib(`/`OPENER(`/`ClientSession(`）全 diff **0 命中**；本席探针＋八册跑全程 GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 指系统 temp＝零仓内落盘零实例进程零 key 明文（夹具 key＝具名 fixture 字面走 `_keyauth.fp_of`） | **PASS** |
| **7 G-V6 现册零新增红＋parity 滚钉对** | 现册族不新增红＋P1 钉 adf1c61f→c8409144 带旧→新注 | 现册族＝格1 八册全绿（零新增红）；parity 册内 P1 钉现值＝`c8409144…` 现算恒等＋册内旧→新注行在册（`adf1c61f…→c8409144…` 随登＋册头 rev-VISQUERY 随登一行＝票 §②-3 要求兑现）；**零回改最强直证**＝本席取开工锚 `6e26eae` 票前旧册（198 枚 termdom）跑新码＝**198 passed 0 failed exit 0**（＝既有臂逐枚零回改＝连过渡钉预期红都无＝比 DITOUT 先例更强＝本票载荷纯加键故旧册天然全绿）；blob 滚值在场＝`git rev-parse HEAD:…` `c8409144` ≠ ANCHOR `adf1c61f` ✓ | **PASS** |
| **8 G-V7 超集律＋零 vport 身份外露** | V-e 族键在位钉＋新字段零宿主身份 | V-e 五格在册绿＋本席运行时独立直证＝entry 键集恰 `{prompt,outputs,status,close}`＋status 内层恰 `{status_str,completed}`（QV1-d）／h_queue 恰两键（QV6-a）／h_gateway_status 顶层六键集零新键（QV6-b＝`{in_flight_total,instances_total,instances_up,last_good,registry,segments}`＝与 V-e5 夹具面钉值恒等）／已 close 任务在 h_queue 零表达（QV6-c＝既有形制零变）；零身份外露＝V-f 在册绿＋本席 QV1-h＝stub error 文本零 `://`/`127.0.0.1`/端口字面＋len≤200 | **PASS** |
| **9 G-V8 话术三禁词** | grep「A 侧已修」「A 侧必然」「SILENT900 已解」零正面命中 | 本席独立 grep＝comfy_gateway.py **0 命中**／完工回执 **0 命中**／termdom 册内 4 处命中全部＝禁语定义自指（红线扫描行的 ban 元组＋注释引用＝沿 DITOUT 先例不构成违例）；票面 1 处＝§③ G-V8 判据定义句自指（同上）；「**不承诺 A 侧行为**」口径行在位＝comfy_gateway `_named_close_stub` docstring 一枚＋回执一枚＝代码面文本腿点名绿（G-V8-b 在册读数绿）；臂名闭集两枚面值在位＋`"wait_timeout"` 字面零回归（G-V8-c 在册读数绿） | **PASS** |
| **10 跨票共存 f96f7a2^ 对拍** | 四枚＝CACHEON/DITOUT 收口值恒等链 | 本席现算 `f96f7a2^` 五枚＝split_rules **6a297574**／termdom **cc5d7fd4**／parity **32970404**／plugin_declaration.py **686cfd18**／plugin_declaration.json **98a243f6**＝与 DITOUT 节点4 判词 §〇 收口新值逐字恒等＋票面 blob 现钉恒等＝共存起点零互碰 ✓；registry_face `af8931ba` 在册零动（另案候排白纸）✓ | **PASS** |
| **11 工程席如实登记核** | 逐项与 git 历史/文件态对验 | 回执如实登记**九项**（分工单称七项＝以回执现面九项逐核＝差异见观察 O-5）＝①新钉自钉申报＝ANCHOR/开工锚不存在现算直证 ✓ ②VA-1 async-aware 形制随登＝`_vq_abody` 在册＋`_registry_h_generate` 实码具名现读 :796 在岗 ✓ ③V-e5 键集开工窗现算入册＝本席运行时六键恒等 ✓ ④h_history 随写面滚 `afffbbfe→3005120f`＝本席三锚现算恒等＋未入恒等钉 ✓ ⑤error 卫生腿口径＝探针 QV1-h 兑现 ✓ ⑥metering 只读零写＝行数 96761 前后恒等＋tracked 零脏 ✓ ⑦termdom 只增不减 221＝198＋23＝旧册跑新码 198/0 直证 ✓ ⑧MANIFEST/账本/票面/docs/config.json 零触＝diff 四文件对位零触 ✓＋nul 游离件零触（仓根 0 字节文件仍在＝DITOUT O-4 在册）✓＋「push 未做（沿主理冻）」＝**链面张力**：reflog `origin/main` 07:45:35「update by push」滚至 f96f7a2＝完工笔（07:44:34）后约 61 秒＝当日各笔均有紧随 push 模式（bafd29a 笔后 5 秒）＝疑主理走账例行、归因不可链上定＝观察 O-2 不判红 ✓ ⑨done 全量面随 stub 透出＝单一真相源＝QV1-e 兑现 ✓ | **PASS** |
| **12 写域复验** | diff ⊆ 租约 6b25e6da 三 glob＋deny 十六项零 diff | `git diff --name-only 6e26eae..f96f7a2`＝恰四枚＝comfy_gateway.py／termdom／parity／回执一枚＝⊆ 租约三 glob（comfy_gateway.py／tests/**／.collab/returns/engineer/）零扩目 ✓；deny 十六项具名 diff（registry_face/split_rules/split_graphs/cond_split/plugin_declaration×2/三 yaml/data/monitor/collector_proxy/keyauth/config.json/docs/.work/split_recipes）＝**零输出** ✓；工作树＝链上 4/4 恒等 ✓ | **PASS** |

## 二、重点审查面结论（不只看绿）

1. **派生律＝单字段构造直证闭环**：本席 QV1-c 以同一 job 只翻 `legs` 一枚字段使臂名翻转＝「legs 空⇔submit_rejected／非空⇔execution_error」的机制本体直证（非夹具枚举巧合）；`_named_close_stub` 只读 legs/state/error 三属性＋error 摘要走确定性记号剔除＝禁读异常对象律零触（代码读核＋行为面双证）；`_lane_worker` 整函数一行不触＝19ffb017 跨窗恒等＋ast 形制双证。
2. **语义域不超发对位**：done 态 stub 只 outcome 一键（arm/error 不出现）＝收口族如实；未 close＝close 键缺位不猜；`wait_timeout` 字面零回归＝闭集两枚裁死兑现；票面修票②三则（非逐腿归因/legs 空族含 `_aux_pick` 同归不假称可分/三组实证无一属超时臂）＝代码面与探针面均无超发表述。
3. **超集律字节级**：旧册 198 枚跑新码全绿＝既有行为面逐格零变的最强直证；h_queue/h_gateway_status 哈希恒等＋运行时键集恒等双证＝「具名终态全由 h_history 出」落点兑现；HTTP 200 零变＝甲案零契约扩面。
4. **甲案不误伤在途**：`JOBS[ext]` 写入先于 `QUEUE.append` 机械安全注沿册（票面现读在册）；本席在途 running 态点名回裸空 dict（既有形制零变）＝具名化只落「不在 JOBS」臂＝在途零扰动直证。
5. **账簿面重放非活体**：三组输入＝账簿真源现读面值（非转抄回执）；本窗全程 GATEWAY_WORK 指 temp＝data/** 零写＋96761 行恒等。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否随收口处置）

- **O-1（gateway_status cu130 首跑 exit1＝安全删除闸拦截）**：首跑 18 PASS 0 FAIL 但汇总行未出＋exit1＝该册清理腿触仓全局 `[SAFE_DELETE_BULK_CONFIRM_REQUIRED]`（54>50 阈值拦 `.scratch/OPS-1123-GWSTATUS` 批删）＝环境层拦截非码面回归＝沿先例重跑一次＝18/18 exit0 绿＝如实登记不判红；本席另：本窗一次 `.scratch/OPS-1123-GWSTATUS` 删除请求被权限闸拒＝本席未重试未绕道＝该目录留场候清洁窗；
- **O-2（push 面链上张力）**：回执如实登记「push 未做（沿主理冻）」＝本席现读 reflog `origin/main` 于 07:45:35「update by push」滚至 f96f7a2（完工笔后 61 秒）＝当日全链各笔均有紧随 push 模式（最早笔后 5 秒）＝形态符合主理逐笔走账 push、归因不可链上定＝登记供主理核对（若为工程席自 push 则触「push 归主理冻」白纸＝需主理裁；若为主理 push 则零违例）；
- **O-3（仓根 `nul` 游离件持续在场）**：0 字节未跟踪（12-19 03:43 出生）＝DITOUT 节点4 O-4 在册候清洁窗＝本票零触＝沿登不擅删；
- **O-4（钉形制双值差说明＋Grep 自指 token 说明）**：`_named_close_stub` 选段形制 `b5f7f800` 与 ast 形制 `f33e28a8` 不同＝两形制尾注/装饰器边界差＝非本体差＝入册钉用选段形制（票面 O-4 句式授权口径）＝防后续引用者混形制；diff 新增行三 token 五处命中全为 tests 册 grep 判据自指 token（非调用形）＝已按调用形扫描复核零命中；
- **O-5（分工单「七项核」vs 回执九项）**：分工单第十二批语称如实登记七项＝回执现面九项＝本席按回执现面逐九核销＝登记口径差非缺陷＝归主理收口笔对表；
- **O-6（租约哈希不可复算）**：`6b25e6da` 以四型常见 JSON 编码现算均不匹配＝状态机签发形制＝非人工可复算面值（票面「由状态机签发非人工填写」白纸沿册）＝本格按 glob 面判定＝不构成违例＝登记防后续误判「哈希对不上」。

## 四、缺陷开出

**0 枚**（红 0／黄 0）。观察六枚均观察级（零验收格红＋零任务面风险＋三枚沿已登记口径），是否并薄票随收口归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论与 QA 审计签判定

**节点4 独立验收＝通过**。十二格全绿＝缺陷 0；逐格读数＝本席独立复跑／独立重算／独立探针（不采信回执自判）。主判点 G-V1 读数一行＝**真装载腿 h_history 点名已 close error 任务出 `close={outcome,arm,error}` 具名终态行＋legs 单字段翻转臂名随之翻转（派生律构造直证）＋entry 键集恰四键超集**（探针 16/16 双解释器）。旧册 198 枚跑新码 198/0＝零回改最强直证。

**QA 审计签判定行**＝TK-DEF-VISQUERY-20261219-1 节点4 验收结论＝**可签（通过·无条件）**；后续＝节点5 签字集／节点6 full-rollout 另笔归各签字席＝本席不自写自判之外零越权；换码上线＝四段部署流程沿册＝独立票闸；本判词链入归主理收口笔。

（判词完·qa-visquery-n4·2026-12-19）

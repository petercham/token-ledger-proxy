# RTN-TK-OPS-WSEQUIV-20261220-1-v1 · 完工回流件（回流四型＝完成）

- 票＝TK-OPS-WSEQUIV-20261220-1（WS 透传等价律落地·投影面整机退场·桥退化为 pid 重映射转发器）
- 席位＝工程师（eng-wsequiv）·租约写域＝`gateway/**` `tests/**` `.collab/inbox/engineer/**` `.collab/returns/engineer/**`（hash 1b1f475c 对表在场）
- 律源＝作者裁 2026-12-20 18:46（WSEQUIV 等价律）·裁定件＝`.collab/architect/ADR-WSEQUIV-WS透传等价律裁定-20261220.md`（blob b9840f5b）＝本回执全部主张逐条对位该件与票面＝零新增主张面（claim 面真源＝ADR 在册＝沿 EXTENUM/VIEWSTAT 先例形制不开新登记面）
- 解释器基座＝C:/ProgramData/Anaconda3/python.exe（py3.11.5）
- 回执形制＝先验红 → 五写段 diff 摘要＋blob 链 → 随修钉清单 → 各册读数 → 遗留与观察
- 零 commit／零走账／票面四字段零触（本席无票体修权＝如实）。

## 〇、开工对表＋先验红

- 开工基线现读：comfy_gateway.py git blob sha1（LF 单态）＝`397151ef1d6528466aa23b9888b0ab26a27ff862`＝parity P1 起点钉恒等在场直证＝票面钉起点面值恒等。
- 新册 `tests/selftest_wsequiv_passthru.py`（26 格 W-1..W-7）对未施工码（397151ef）直跑＝**12 passed / 14 failed**，红读数全册落 `.scratch/TK-OPS-WSEQUIV-20261220-1/prior-red-run.txt`（载荷笔后又以回退码面复跑一次本册收＝读数恒等 12/14＝两窗恒等直证）。
  - 设计内先验红十四枚（族＝投影/钳制/剥离/丢弃/passthrough 失明/error 键缺位）＝W-1a（图事件面帧被全丢）＋W-1b（未知帧型被丢）＋W-2a（回退序列被钳制丢弃）＋W-2b（node 键被剥离）＋W-2c（合成 `{"max": 1}` 形回面）＋W-4a/W-4b（passthrough 零登记＝桥面失明）＋W-5a/W-5b（合成 error 缺 `exception_type` 具名键）＋W-7 四枚（`_job_bands`／`seg_bands`／`progress_last`／`"max": 1` 字面在场）＋W-7-e（桥节带计算残迹 `wT`/`bands`）。
  - 两窗恒绿十二枚＝W-1c（抑制面沿册＝现码非 progress 全丢天然覆盖）／W-1d（TASKERR 臂B 入册腿＝翻案后幸存族起点）／W-3（不在册零前转现制在场）／W-4c/W-4d（对称释放夹具＝新码下承继有效）／W-5c（宿主内部键缺位现制已净）／W-5d（合成 start 键面 D2 形制）／W-5e（文案 verbatim）／W-6 三枚（定向三臂现制在场）／W-7-f（邻面 H3_SAVE_VIDEO_NODE 不误伤）＝既有净面直证＝如实登记非翻案对象。
  - 夹具侧自纠一枚（诚实申报）＝W-2c 初版判据用 JSON 串 `"max": 1` 前缀匹配＝误命中 `"max": 10` 原生形（施工窗内暴露 synth=3 假红）＝开工窗内收紧为数值判据（`data.max == 1`＝旧合成形指纹；本夹具原生 max 全 10）＝判据收紧非放宽＝先验红读数不受影响（两窗均红）。

## 一、五写段 diff 摘要（comfy_gateway.py 单刀＝同一律四面不合拆）

blob 链＝`397151ef…`（开工/钉起点）→ `09da44096e3ce86ec1226cdfefa10e3a3c436b91`（载荷后 LF 单态 git hash-object 现算）。diff 全档＝`.scratch/TK-OPS-WSEQUIV-20261220-1/payload-diff.patch`。

1. **写段① `_bridge_event` 重写＝转发器**（ADR §一 定态形制逐字）：SEG_JOBS 查键（不在册 pid 零前转＝任务路由＝职责本体）→段级 `execution_error` 先入败因册（TASKERR 臂B＝先入册后抑制＝臂形制零改幸存）→抑制闭集五枚（新增具名锚 `_BRIDGE_SUPPRESS_TYPES = ("status", "execution_start", "execution_success")` 三元组＋`executing(node=null)`＋段级 error 独立判定）→`data` 内 `prompt_id` 单键换值（`dict(evt)`/`dict(data)` 浅拷贝换值＝其余键面值 verbatim 逐字节＝node 键保留、progress 逐段原生 value/max 直透、零投影零钳制零白名单丢弃）→`_send_ws(out, _conn_targets(job))` 定向转发。集外帧（含未知新帧型）默认前转＝未来兼容臂。旧投影臂（超白名单丢帧/pid 换值重建/`{"value":g,"max":1}` 合成/回退丢弃/非 progress 全丢）全退场＝不留双形不注释保留。
2. **写段② E1＋E2 退场**＝`_job_bands` 整机删除不留双形（k_table 档位→T/D/V 权重带发明值源）＋`Job.seg_bands`/`Job.progress_last` 两属性删除（带缓存＋单调钳制水印）＝退场处字面不复引（W-7 文本族机判在册＝注释面只述语义不载字面＝extenum F2 同族纪律沿册）。
3. **写段③ `run_passthrough` 补登记对称臂**＝`_seg_register(fpid, job, "full")` 于 `_submit` 成功后＋`try/finally: _seg_release(fpid)` 包裹 `_wait`/收包/登记腿（except 臂释放夹具 W-4d 直证）；自然键闭集扩 `"full"` 一枚＝与 `_LEG_RECOVERY` full 行同词汇；SEG_JOBS 节头随体注滚正（`(job, "T"|"D"|"V"|"full")`）。既有 `job.outputs = h.get("outputs", {})` 整包腿逐字节零变（extenum F3b 恒绿直证）。
4. **写段④ `_lane_worker` 合成 error 补一键**＝键面 `{prompt_id, exception_message}` 补原生键 `exception_type`＝面值 `gateway_lane_execution_error`；宿主内部键（node_id/node_type/exception_stack_trace/audit_type）缺位不猜（W-5c 零在场格）；合成 start/success 两帧构造零改（W-5d D2 timestamp 键律沿册）。
5. **写段⑤ 律文注释面五处滚正**＝①文件头 `/ws` 面值行（帧族全集）②Job 属性随体注（E2 退场注）③k_table 注记（E5＝零代码消费者态如实登记＝档案字段本体＋profile.py 观察打印零触＝声明面不随退）④桥节头（J-18「synthesized progress」律面滚为 WSEQUIV 转发器律面＋抑制闭集/自生三帧/未来兼容臂白纸）⑤`_bridge_event` docstring（native-sample 随体注滚正＝律源注「作者裁 12-20 18:46」入册）。
6. 幸存零改直证：TASKERR 臂B（selftest_taskerr F-10a leg=[D,1101] 行在册复跑绿）；`h_ws`/`_conn_targets`/`_deliver`/`_send_ws` 定向语义本体零触（diff 面无本四函数 hunk）；`_BRIDGE_SUB_NS` 命名空间零外泄沿册（新册全部收桩帧面零 `facade-bridge` 字面出现＝夹具未断言＝登记沿册观察）；lane 合成 start/success 两腿零改。

## 二、随修钉清单（现值现算滚值随登＝一次改判一钉零二次滚）

- **parity P1** comfy_gateway `397151ef`→`09da44096e3ce86ec1226cdfefa10e3a3c436b91`（LF 单态＝git hash-object 口径＝rev-WSEQUIV 注随登票面五写段形制）。
- **termdom G-V4** `_lane_worker` 函数体钉 `e9e54acd…`→`f2293d57772b44196500ab9f99b350680d6dacb48eb6ad4a78732431b542d882`（载荷④合成 error 补一键＝票面白纸点名合法改码）。
- **termdom VA-1** `_deliver` async-aware 选段钉 `9f0526e7…`→`45c9de588477e81920ae461fe282896ed088eab20019b8c7514411cf3a628752`（诚实申报＝该选段形制含 def 后至下一顶格非注释行＝紧随 `_deliver` 的 lane pool 节头注释块在选段内＝该注释块随载荷⑤E5 k_table 注记滚正＝合法改码随登；`_deliver` 本体行制 diff 面零改直证＝git diff 本函数无行改动 hunk）。
- **extenum F3a** `run_passthrough` 函数体钉 `e794ec52…`→`0bc506657032bcb02bcffc32d3dfc477aa2cc7e100f9ead2925197191ea51892`（载荷③票面白纸点名写面＝补登记对称臂；整包出包腿零变＝F3b 源码在位格恒绿）。
- **零触恒等直证（复跑全绿）**：G-V4 其余八枚（`_submit` 1745c147／`_wait` 73707024／计量两腿 4144bf13·b840c89b／`_run_h3_three_leg` 911208213e7e／`_ab_bridge_paths` 1099936c／`h_queue` 541c1e9f／`h_gateway_status` a560343c／新钉 `_named_close_stub` b5f7f800）＋VA-1 其余三枚（`h_prompt` 4672c143／`_registry_h_generate` 0c3f59fe／`h_interrupt` 13768910）＋extenum F8a `_ab_save_face` c62ce39e。
- 涉 WS 桥面/Job 属性其他钉 grep 现读（`seg_bands`/`progress_last`/`_job_bands`/`_bridge_event`/`_lane_worker`）：tests/ 现面除上述四钉外无函数体哈希钉锁投影行为＝诚实申报沿票 §三「翻案诚实申报」＝V-d 红态钉族现读不可指认＝翻案对象＝律文面＋API-DOC 对外面两族（E7 API-DOC §3.2 承诺行滚正＝随装载窗对外知会另笔＝不入本票码面＝沿册）。

## 三、复跑读数（新册＋邻面全绿）

| 册 | 读数 |
|---|---|
| selftest_wsequiv_passthru（新册） | **26 passed, 0 failed** |
| selftest_comfy_split_parity | 55 passed, 0 failed（P1 钉滚新值 09da4409 在场） |
| selftest_termdom_rename（全册） | 230 passed, 0 failed（G-V4/VA-1 滚值随登在场） |
| selftest_taskerr | 18 passed, 0 failed（**臂B 幸存直证**＝F-10a 两臂活体行在册＝execution_error 入册路逐字保留） |
| selftest_extenum_passthru | 32 passed, 0 failed（F3a 滚值＋F8a 恒等） |
| selftest_viewstat_passthru | 11 passed, 0 failed |
| selftest_p5gate_samecard | 25 passed, 0 failed |
| selftest_registry_consume | 52 passed, 0 failed |
| selftest_switchctrl | 23 passed, 0 failed |
| selftest_consume_legs | 17 green, 0 red |
| selftest_gate_registry | 8 green, 0 red |
| selftest_qryledger | 15/15 PASS |
| selftest_facade_route_arm | 12 passed, 0 failed |

## 四、遗留与观察

1. **装载候合窗**：本票载荷零 commit 落工作树（沿 VIEWSTAT/EXTENUM 候载形制）＝与 VIEWSTAT（ed2ec80 已入链）＋EXTENUM（54ac382 已入链）两腿同文件换码窗合装直证＝一次重启清候载；装载前置三查纪律沿册（MANIFEST 2.79 事故注记语境）。G5 现网等价直证格（真任务 WS 全帧族录流对拍）＝装载窗补直证＝本册不设（ADR §五时序建议在册）。
2. **E7 对外面随滚**＝API-DOC v5 §3.2「progress（带重投影钳位，零节点键）」承诺行滚正＋A 侧装载预告（帧族全集回面＋progress 语义换义＝A 侧适配义务转侧）＝主理人对外知会另笔（ADR §六硬前置＝预告先于合窗装载）＝不入本票码面。
3. **观察登记**：`_conn_targets` 对上游帧的定向语义现制＝带 clientId 任务只投该 client＋缺位连接全广播回落＝等价律下逐段原生帧（含 node 键/9001 注入族面）随定向面前转＝段内部不再对上游遮＝作者裁定背书（ADR §五 安全边界登记）＝本席无额外动作；桥订阅断连窗帧缺失＝与原生断连语义同族（ADR §七观察沿册）。
4. **夹具观察**：新册 W-1 序列含两枚 status 帧（无 pid 一枚＝注册过滤门拦＋携在册 pid 一枚＝抑制闭集分支自身在场直证）＝两拦路分别现形＝如实注记在册。
5. 本票无开关随码（等价律＝正确性律非特性＝ADR §五沿册兑现直证＝工作树 diff 无新增申报键）。

——工程师席 eng-wsequiv 2026-12-20（完工回流·零 commit 零走账·blob 链 397151ef→09da4409 随 git 链）

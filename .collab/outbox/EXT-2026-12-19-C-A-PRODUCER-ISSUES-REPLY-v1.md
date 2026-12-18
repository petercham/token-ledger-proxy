# EXT-2026-12-19-C-A-PRODUCER-ISSUES-REPLY-v1 · 致 A 网关域窗 · C-SIDE-PRODUCER-ISSUES 工单 C 侧回单（草案态·候主理核定投递）

**来件**＝EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1（正式版 v1.2·投递态·sha256 前8 `978b53b91dfc6345`＝本窗现算恒等）。
**取证底座**＝`.collab/audits/QA-EXT-PRODUCER-ISSUES-勘查取证-20261219.md`（sha256 前8 `79a0d69ff81c02ec`＝本窗现算恒等·QA 席现窗只读勘查·四靶读数＋file:行指针全在册）——**本回单全部读数引自该勘查件，未另起重跑**（主理窗指定引用纪律）。
**体例**＝沿本通道往返对先例（EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1 → rev-1..3 制）：主张必附证据指针（file:行／勘查靶号）／归因不代对方定性／回执具名。
**状态**＝v1 定稿草案态・投递动作归主理窗；本件只落 outbox 一枚，零 git 写。

**领办域**＝四案 Q 系逐项答复＋落点归属表＋现值申报；**不领办**＝A 侧 place 链自查（A 域）、A 侧采回腿动作面（A 域）、运维排期承诺（窗主理＋运维窗）。

---

## 结论先行（逐案一行）

- **案零**：三窗具名拒 firing 于我方 8080 门面五册账 **零 POST 到达**（窗内仅 A 侧 GET 轮询全 200）；所述 `no_capacity@20.0x s` 拒形在我方码面**不可表达**（无容量类拒码／无 20s 窗拒臂／受理腿无条件入队）；`queue_timeout_s` 与 `max_inflight=1` 均非我方消费参数——Q-1／Q-2 现值照回。
- **案一**：「我方可见面零产物」**不成立**——音频族主账 22 对 submit/close 配对（12 done／10 error）、盘上具名字节产物在场（至 12-17 18:01:50）；落点＝实例 output 根单面。
- **案二**：逐族落点归属表面值随本单给全；「无人写盘」无需认领；对象存储腿＝无，P5「写桶／撤签」概念不在我方体系。
- **案三**：503 原话「ops execution arm unwired…」三处代码面零命中＋我方 503 拒臂不存在（我方门缺位臂＝502）＋三日 503 账计数 0＝**该文案非我方码面所出**；请 A 侧先定位抛出者，再回谈接线主体与排期。

## 纪律行（前置申明）

1. 本回单起草＝纯文书：零代码改动、零 NAS 触、零 plink、零改配置零重启；勘查只读纪律归勘查件「纪律回执」节。
2. 凭据纪律＝全文零 token／key／口令明文；键以 fp 前8 形过线（`2818a2b4`＝A 键／`31acd3ee`＝本机侧他键）；人名与指纹值不展开。
3. **禁检索自救申明**＝全部依据＝派工指定物理件（工单原件＋勘查件）＋本仓现读，零外部检索。
4. **投递前对账义务申报**＝claim 登记表：全仓无装载实例（勘查件纪律回执 find 零命中，沿 SWITCHCTRL:7／KEYPULL:101 先例口径）＝本文未引用登记表内主张＝槽行义务无触发对象＝如实登载此句，非静默跳过。
5. **同席并发守则**＝本席 fresh 单实例，未发现第二并发实例。
6. **定性克制申明**＝凡「未到达我方门面／非我方码面所出」类判断均为读数直证面；「拒文出生地最终判定」「503 抛出者身份」「F-05 926s 叙述真伪」三处终判一律留 A 侧自查／复线窗确认，本回单不代裁。

---

## 案零节・Q-1／Q-2 现值申报＋勘查靶 (a)(b)(c) 逐窗对账（回复次序沿工单建议随首批先行）

### Q-1〔并发度现值申报〕

comfy 执行槽现值面值申报（源＝勘查靶二）：

- **配置键面**：`config.json` → `backend_plugins[0].guard_entries`＝comfy-A **1101 enabled=1 role D**／comfy-B **2001 enabled=1 role T**／comfy-V6 **3001 enabled=1 role V**（三段流水各一实例在岗）；`guard_services`＝comfy-1001 **enabled=0**（DiT 候岗・换值即可上岗）；档位准入位在册＝`gateway/plugins/comfy_split/gateway_tiers.yaml:21-39`。
- **活体佐证**（netstat 现读・勘查存证 `netstat_ports.txt`）：8080 LISTENING（pid 45900・起跑 12-18 20:38:19）／1101（pid 60096・起跑 12-15）／2001・3001（pid 46504／61160・起跑 12-18 10:56:22）各 LISTENING；1001 不监听＝候岗态。8188 不监听≠缺实例＝虚拟门牌不判（runtime 形制 `_door_patrol` 不起，comfy_gateway.py:4092 `_runtime_capability_rows` 头注白纸・a9a5a15 勘正在册）。
- **执行槽语义如实申报**：我方门面＝单队列多车道（QUEUE comfy_gateway.py:327・车道 worker 每道 busy 单发 :3301/:3338），车道数＝在册实例数＝**在岗 3＋候岗 1＝非「并发度＝1 全局单槽」形制**。`/comfy/status` 行 `max_concurrency:1`＝静态上限声明非读数（:4080 注 verbatim「21:17 static ceiling, not a reading」）；available/current_tasks 读数为实例 /queue 现读缓存（:4297）——A 侧候选面观察 in_flight=0／available=1 与我方三窗队列真空（窗内零 submit＝真闲）**互相咬合**（勘查判定行 4）。

### Q-2〔可否扩容一句回执〕

**可**——在岗三槽（1101 D／2001 T／3001 V）＋1001 候岗换值即上＋分段档位形制本身多槽准入位在册；排期归运维窗＝本回单不承诺日期面值，排期申报权归窗主理。

### 勘查靶 (a)〔facade /prompt 入口在途计数现值与结算口径〕

我方入口**无在途计数、无拒臂**：受理腿 `h_prompt`（comfy_gateway.py:3537）＝shape 闸＋weights 在册闸后**无条件入队**（QUEUE.append :3637-3638＝唯一入队点，前置仅在册校验）；门面具名拒码枚举面＝401 鉴权族／400 shape_error 族／403 准入族／500 render 失败族／502 door_upstream_unreachable＝**码册内无任何容量类拒码、无 20s 窗拒臂**（勘查靶一 (d)）。另注：8080 内核 `max_inflight=6` 属 LLM chat 转发闸（collector_proxy.py:2424 `gate.acquire` 仅挂 chat relay 入口），/comfy/* 走 handler 进程内门（plugin_declaration.json `gate_kind:"handler"`・collector_proxy.py:1982 `_gate_dispatch`）不过该闸＝A 侧候选行 `overrides.max_inflight=1` 非我方配置消费面值（勘查靶二）。

### 勘查靶 (b)〔queue_timeout_s 由谁消费・机制归属一句〕

**非我方**。`queue_timeout_s` 于 C 仓 `git grep` 零命中（exit 1＝三枚命中全在该工单 md 自身）＋独立门面仓 `C:/Work/Projects/comfy-split-gateway` 零命中＋ComfyUI 实例树零命中＝**该参数不在我方码面被消费**（勘查靶二）。工单案零自述「拒窗时窗随 queue_timeout_s=20 热读联动」——该联动在我方不可表达（我方受理腿无超时拒臂），消费点在我方域之外（落点终判属 A 侧 place 链自查射程，本回单不裁）。

### 勘查靶 (c)〔三窗内我方日志对应请求的到达/拒绝记录有无〕

按 A 侧给定三 UTC 锚逐窗对账＝**三窗全部零到达＋零拒存**（勘查靶一 (a)）：

| 窗（UTC） | 我方 8080 请求账行数 | POST 生成类到达 | 拒存记录 | 到达面读数 |
|---|---|---|---|---|
| W1 12-18 13:33:11–13:36:11Z | 146 | **0** | 0 | 仅 A 侧（ip 192.168.31.230）GET /comfy/queue・/comfy/status・/comfy/history 全 200（窗首行 requests-2026-12-18.jsonl:95501） |
| W2 12-18 16:52:05–16:55:29Z | 188 | **0** | 0 | 同上三路全 200（窗首行 requests-2026-12-19.jsonl:2226） |
| W3 12-18 17:00:35–17:00:55Z（现势金丝雀窗） | 16 | **0** | 0 | 同上（窗首行 requests-2026-12-19.jsonl:2647） |

门面另四册窗内业务行亦零：`facade_task_metering.jsonl`（77,891 行）submit/close/reject 零命中・`facade_admission.jsonl`（345 行）零行・`comfy-admin-audit.jsonl`（4 行）零行・`facade_profile_events.jsonl`（17 行）零行；`logs/` 各 guard/watchdog 册 mtime 全部早于窗时＝窗内零写入。

### 核心反证（读数直证）＋两支等权候选的我方侧读数

A 侧具名 `no_capacity@20.0x s` 拒 firing 在我方门面五册账**无到达记录**＝所述拒形未在我方门面发生。叠加靶 (a)(b) 白纸，工单两支等权候选在我方侧的落点读数：**①「C facade 内部自 declared 零容量」——我方码面无容量拒码、无 20s 窗拒臂、受理腿无条件入队＝该拒形在门面不可表达；②「跨层参数消费分歧」——`queue_timeout_s` 于我方码面根本不消费＝分歧无从发生在我方侧（分歧只可能生于该参数的消费面）**。两支的「我方门面参与拒文生成」前提均不成立。**定性边界**：「未到达我方门面」为读数直证；「拒文出生地」终判留 A 侧自查确认——工单块 C 自述「拒文 'comfy' 字面与 place_api.py:297 抛点族逐字吻合・包装前缀住 A 仓 mcp_face.py:425 透传形制」指涉在 A 域，我方请 A 侧自查 place 链抛点上游，本回单不裁。窗内我方仅见 A 池面 GET 轮询全 200＝与 A 侧「池面开着」读数互相咬合（勘查靶一 (c)）。

### F-05 分歧空缺（两侧账本对不上本身＝要项・如实登记不代判）

F-05 本体（A 侧 created_at=1797600724＝13:32:04Z）在我方到达在册、收口即 error：

- 8080 到达＝POST /comfy/prompt **200@219ms**（requests-2026-12-18.jsonl:95448・ip 192.168.31.230・fp `2818a2b4`・seq 187935・ts 21:32:07 本机＝13:32:07Z・与 A 侧 created_at 差 3s＝落账序差量级）；
- 准入放行＝RAM（facade_admission.jsonl:345・`verdict:"admitted"`・pad 2.0／avail 5.5・leg ram・seg A）；
- 主账配对行＝submit（prompt_id `88cb1011afc040bfaa0f0454c27fb4d0`・key「A侧联调-1215」・family [minimax-h3]・wf_sig b88ebb109b342a39）＋ **close outcome=error・lat_s=0.0・legs=[]**（facade_task_metering.jsonl:77250/77251）＝同秒收口・零腿入道（提交前败语义）。

我方 close 行与 A 侧「queued → run 926.344s → failed」叙述**时序不成对**。我方实例侧佐证面缺口如实认盘：`88cb1011…` 于 ComfyUI-cu130 全 console 日志零命中（c1101-console.log mtime 止 12-15 13:57＝12-18 窗实例 console 无在册册）；实例 `user/comfyui.db` 只读查无 workflow/history 表＝**我方观测面缺口登记＋补装候排**（console 册补装属运维窗动作）。此分歧＝我方对 A 926s 叙述既无支撑账亦无反证账，如实登空缺，列复线窗要项（勘查靶一 (b)・判定行 5）。

随登邻域异常（不入三窗账）：12-19 01:02:57 本机（17:02:57Z＝W3 窗后 2 分钟）起 invalid_key 拒小暴（requests-2026-12-19.jsonl:2757 起 401・fp `31acd3ee`＝本机侧他键非 A 键・ip 127.0.0.1；镜像行 facade_task_metering.jsonl:77252 起 reject_key 段）＝归因留白（勘查靶一 (d)）。

---

## 案一节・音频族产物达成率（Q1/Q2/Q3 对位）

### Q1〔写出路径核对〕

落点**单面**（勘查靶四）：三实例共用 output 根 `C:/Work/ComfyUI-cu130/ComfyUI/output/`（三实例启动脚本 `--output`/base_path 零覆写现读），subfolder 分目录（video/ audio/ image/ latent/ conditioning/ 等）。产物寻址＝实例 history 条目 outputs 直读（comfy_gateway.py `_pick_output`:1564／`_ab_face`:1724／`_ab_save_face`:1801＝native FileLocator filename/subfolder/type:"output"・禁盘扫兜底白纸在册）。字节取回腿＝`GET /comfy/view` 原 query 透传（comfy_gateway.py:3664-3666・B_URL :135 缺省 http://127.0.0.1:2001）＝**A 侧采 arts 需经此腿取字节**。对象存储腿＝**无**（presign/bucket/s3/NoSuchKey 我方码面零命中）。「结算完成而盘上零写入」分支＝我方在册账面未见该分支——done 结算与盘上字节互证（见 Q3）。

### Q2〔磁盘配额与满员核对〕

C: 1.9T・已用 **97%**・可用 59G（df 现读）＝未满但偏紧，如实登；窗史无写失败具名册面＝「写失败致产物消失」案型**不排除亦不坐实**（不可外断・勘查靶四）。

### Q3〔产物在哪一步丢的・三分定性〕

前两步排除性结论给出＝**对具名格「零产物」不成立**（三分择一答复＝「已产出・写至我方实例 output 根」）：

- 主账音频族 submit/close 配对＝**22 对**（12-16 15:54 至 12-18 09:43 本机钟・勘查存证 `audio_family_pairs.txt`）：minimax-music3 **8 对全 done**（lat 3.1–218.2s・legs A/B 或 T/D/B）、yue2 3 对 done、ace-step 1 done＋**10 error**（我方账上 error 收口行在场＝与 A 侧「型A・引擎 error 关账伴快结」现象面咬合）；
- 盘上具名产物直证（`output/audio/` 最新七枚）：`ComfyUI_00016.mp3` **7,624,076B**（12-17 18:01:50）／`YuE2_00009.flac` **14,383,033B**（17:20:27）／`audio_minimax_music3_00014.flac` **12,499,529B**（17:18:09）等＝与 done 结算行互证；
- 配方与权重在册：models.local.yaml `ace-step-1.5-turbo`:291／`ace-step-1.5-ref2music`:544／`minimax-music-3`:481／yue2 :390／indextts 条目在场；`gateway_weights.yaml` ace-step 5 枚／minimax-music3 4 枚／yue2 2 枚。

若 A 侧采回侧仍读 arts=[]＝断点在**采回腿**（A 侧是否经 /comfy/view 取字节＝A 侧动作面；我方无 arts 概念＝不代定性）或 **12-17 18:01 后另案**（我方盘直证范围止于该时点；12-18 当日结算绿行与盘产物逐对关系不在勘查读数范围，如需对账另窗复跑候排）。节点级引擎内部归因按惯例标**不可外断**。

**A 侧可复核锚（文件名级）**＝上列三枚具名 mp3/flac 字节读数＋勘查存证 `audio_family_pairs.txt`（22 对全表）——A 侧可于复线窗对盘直核或经 /comfy/view 取字节复核。

---

## 案二节・产物采回链落点归属表（Q1 逐族一行＋Q2 认领答复＋预立案申明）

### Q1〔产物落点归属表・面值级〕

| 族×臂 | 实际写出到哪 | 写手与寻址 | 失败/超时路径 | 对象存储腿 |
|---|---|---|---|---|
| video×t2 臂 | 实例 output 根 `…/ComfyUI/output/`（video/ subfolder） | 实例 Save 族原生节点写盘＋history outputs FileLocator 直读（_pick_output:1564） | close error＋legs 空＝零写；正式产物不撤写（仅当发瞬时桥接件删・facade_* :1883/:1976/:2029） | 无 |
| video×ref2 三臂（首帧/单参考/引导） | 同上 | 同上 | 同上 | 无 |
| ace_step music 族（及 minimax-music3／yue2／indextts） | 同上（audio/ subfolder） | 同上 | 同上 | 无 |

时序申明：写盘发生在实例执行段内（执行侧原生节点），我方账上 done 结算格与盘上产物互证在场（案一 Q3）——「结算绿而盘上零写」观测未在册。P5 历史问句（「何时写桶・失败是否撤签」）＝**不适用**——我方落点体系无对象存储腿，该概念于我方码面零命中＝「何时写桶／失败撤签」我方无该物，照实回执。

### Q2〔「无人写盘」认领〕

**无需认领**——各族产物写手＝实例原生 Save 族节点（非「无写手」形制），我方网关侧产物寻址实现在册（_pick_output／_ab_face／_ab_save_face 三点直读），「completed 而无人写盘」分支我方账面无在册。

### 预立案申明对位

本席尊重工单预立案纪律＝不预判 arts=[] 是否受旧挂死污染；候 A 侧复线窗重射后两侧对新数据对账。落点归属表面值已随本单先行回落（工单 §五条 1「案二宜先行回落点归属表面值再谈时序」＝已满足）。

---

## 案三节・utility seedvr2_video_upscale ops 503（文案归属白纸＋接线问句回置）

1. **503 原话文案四重白纸**（勘查靶三）：`unwired`／`ops execution arm`／`disposition pending`／`route registered; execution-leg` 于 C 仓 tracked 面、独立门面仓 `C:/Work/Projects/comfy-split-gateway`、ComfyUI 实例树三处**全部零命中**（唯一 `unwired` 命中＝`ComfyUI/custom_nodes/TTS-Audio-Suite/data/dictionaries/moby_words.txt` 英文词表文件，非代码文案，排除）；我方 503 拒臂**不存在**——我方门缺位臂＝**502 `door_handler_missing`**（collector_proxy.py:1999），非 503；12-17／12-18／12-19 三日请求账全路由 `"status": 503` 计数＝**0**（存证 `grep_evidence.txt`／`post_ledger.txt`）。
2. **判定（可外断部分）**：该 503 原话文案与「路由在册」断言均**非我方码面所出**（三仓代码面＋门面路由册＋三日 503 账四重白纸）。**不可外断**：实际抛出者身份留白——工单块 C 自述「住 A 仓 mcp_face.py:425 透传形制・place_api.py:297 抛点族逐字吻合」指涉在 A 域，本席不裁。**程序主张：请 A 侧先定位该 503 抛出者（其 place/facade 链上游），再回谈「ops execution-leg 接线主体＋排期」问句本身**——若抛出者在 A→C 中间层，接线主体归属问句需先重定位。
3. **「候专票」对账**：ops 执行腿专票候名于我方 `.collab/tickets`・`decisions`・`MANIFEST`・`CHANGELOG` **零命中**＝「disposition pending dedicated ticket」之在册候票对象在我方账本不存在（勘查靶三）。
4. **REFPRUNE 候名厘清**：`TK-FEAT-REFPRUNE-*`＝参考图族剪枝臂正刀候名（收口登记-TK-DEFECT-REFWIRE:44「host pipeline 接线＋upload/image 四目对表」）＝与「ops 承载腿接线」**两事两票，不混账**。
5. **我方对 seedvr2_video_upscale 能力本身立场＝在册可开火**：注册面值＝models.yaml :105 `utility-seedvr2-upscale-video`（mode video・video-to-video・workflow `video_seedvr2_upscale.json` 在位・别名 :126-127，现读在册我方件 EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1 rev-2 R2-②表 L110）＋utility 同族 U-01/02/03 三枚真产物字节级恒等绿（沿工单自引全能力矩阵 §一 Utility 表 L91-L93 先例）。若 ops 腿需我方侧承接：请 A 侧给该调用链的**到达证据**——我方三日请求账 503＝0 已在册；U-05 探针 firing（A 侧 `out_rest_firings.jsonl:25-29`・503@2ms）是否到达我方门面候 A 侧给 UTC 锚，我方按锚于三日账复核（沿案零靶 (c) 对窗形制）。

---

## §五・回执三要求逐条对位

1. **逐案排期**：案零＝现值申报（Q-1／Q-2／靶 a・b・c）已全部随首批本单回＝零遗留；案一／案二＝落点归属表面值已随本单回，结算面／采回面复测候 **A 侧复线窗重射**后两侧对新数据对账（我方侧无落点面阻塞排期）；案三＝候 **A 侧抛出者定位**，其后再谈接线主体与排期。我方不单方承诺日期；排期申报权归窗主理（运维项）与 A 侧重射窗（对账项）。
2. **归因主体署名**：见文末署名块（具名主体＋角色＋时点随件）。
3. **数据接口**：指定文件通道＝本仓 `.collab/outbox/`（C→A）↔ `.collab/inbox/`（A→C）既有 EXT 往返文件通道（本回单形制即标准）。支撑数据＝勘查存证十二枚（`.scratch/EXT-PRODUCER-20261219/`：`windows_arrival_summary`・`requests_W1/W2/W3`・`metering_W1`・`metering_W2W3`・`f05_pair_and_admission`・`grep_evidence`・`post_ledger`・`netstat_ports`・`status_face_and_doors`・`audio_family_pairs`），可随件摘录；传输纪律＝凭据零明文过线（键 fp 前8 形）。

## 署名・归因主体（具名随件）

- **归因主体（本回单对外归因）**＝百工 C 域窗主理人（本回单对外定谳效力与投递权归主理窗）；
- **取证**＝QA 席 沈得严（qa-ext-producer・fresh 单实例・勘查件 sha `79a0d69f`・2026-12-19 现窗只读勘查）；
- **起草**＝架构席（arch-extreply・fresh 单实例・2026-12-19 01:5x HKT）。

*版本账（append-only）：v1.0（2026-12-19 01:5x）起草席初案落盘——草案态・候主理核定投递；全部读数引自勘查件 79a0d69f 与工单原件 978b53b9 现读，零另起重跑；工单 §四块 B 第 2 段「926.344s 失败锚」在我方侧无支撑／反证账已如实登空缺。凭据红线自查＝零明文过线；临时工作物＝无（纯文书・勘查存证归 QA 件）。*

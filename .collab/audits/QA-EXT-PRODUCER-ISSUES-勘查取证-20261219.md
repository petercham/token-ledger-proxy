# QA-EXT-PRODUCER-ISSUES-勘查取证-20261219 · C 侧四案产能工单只读勘查取证报告

**席位**：QA 席（qa-ext-producer·fresh 单实例·未发现第二并发实例）
**时点**：2026-12-19（本机钟）现窗勘查
**输入件**：`.collab/inbox/EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1.md`（sha256 现算 `978b53b91dfc6345…`＝前8 与工单头 978b53b9 恒等）
**射程**：C 侧（AI-Space002＝192.168.31.148）只读取证——零改码零改配置零重启；本报告＋`.scratch/EXT-PRODUCER-20261219/` 现跑 log 为唯二工作物；不 commit 不 push。
**分层纪律**：每节分「我方可见面（盘上现读＋file:行指针）」与「不可外断（不代定性）」两层；成因候选一律留白。

---

## 靶一・案零三窗＝矛盾形态我方侧直证

### (a) 三窗到达面（我方可见面）

门面请求账（8080 内核代理·`src:"proxy"` kind:"gate" 行制）＝`data/requests-2026-12-18.jsonl`／`data/requests-2026-12-19.jsonl`：

| 窗（UTC→本机钟） | 行数 | POST 到达 | 非 200（门路由） | 到达路由面 |
|---|---|---|---|---|
| W1 13:33:11–13:36:11Z（21:33:11–21:36:11） | 146 | **0** | 0 | GET /comfy/queue・/comfy/status・/comfy/history 全 200（窗首行 requests-2026-12-18.jsonl:95501） |
| W2 16:52:05–16:55:29Z（00:52:05–00:55:29） | 188 | **0** | 0 | 同上三路全 200（窗首行 requests-2026-12-19.jsonl:2226） |
| W3 17:00:35–17:00:55Z（01:00:35–01:00:55） | 16 | **0** | 0 | 同上三路全 200（窗首行 requests-2026-12-19.jsonl:2647） |

三窗到达者全部为 GET 只读轮询（源 ip 192.168.31.230＝A 网关侧），**A 所称具名拒 firing（POST 生成请求）在 8080 门面账内零到达记录**。

门面任务主账＋另三册（epoch ts 行制）：
- `data/comfy-split-leg/facade_task_metering.jsonl`（77891 行·首行 1797264557＝12-14 16:09:17Z·末行 1797613702＝12-18 17:08:22Z）：三窗内 submit/close/reject 业务行 **零**（精确扫描零命中＝log `windows_arrival_summary.txt` 同源扫描）；
- `data/comfy-split-leg/facade_admission.jsonl`（345 行）：三窗内零行（末行 345＝1797600727＝F-05 见下）；
- `data/comfy-split-leg/comfy-admin-audit.jsonl`（4 行·全为 12-17 split_switch 两对切换）：三窗零行；
- `data/comfy-split-leg/facade_profile_events.jsonl`（17 行）：三窗零行；
- `logs/` 各 guard/watchdog 册 mtime 全部早于窗时（guard-facade.log＝11-23・guard-gate-comfy-split.log＝12-06・watchdog-console.log＝11-23・collector-proxy.log＝12-06）＝窗内零写入。

### (b) 到达者受理判定

三窗内无生成类到达＝无受理判定发生。唯一窗邻到达＝**F-05 本体**（A 侧 created_at=1797600724＝13:32:04Z）：

- 8080 到达：`requests-2026-12-18.jsonl:95448`＝POST /comfy/prompt **200**@219ms・ip 192.168.31.230・fp 2818a2b4・seq 187935（ts 21:32:07 本机＝1797600727＝13:32:07Z·与 A 侧 created_at 差 3s＝到达落账序差量级）；
- 准入账：`facade_admission.jsonl:345`＝`{"verdict":"admitted","pad_gb":2.0,"ts":1797600727,"avail_gb":5.5,"leg":"ram","seg":"A"}`＝RAM 准入放行；
- 任务账配对行：`facade_task_metering.jsonl:77250/77251`＝submit（prompt_id `88cb1011afc040bfaa0f0454c27fb4d0`・key「A侧联调-1215」・family [minimax-h3]・kind_task split・wf_sig b88ebb109b342a39）＋ close（**outcome=error・lat_s=0.0・legs=[]**）。

**分歧点如实登记（不代定性）**：我方 close 行＝同秒收口・零腿执行（legs 空＝提交前败＝执行未入车道），与 A 侧「queued→run 926.344s→failed」叙述时序不成对。实例侧佐证面缺口：`88cb1011…` 于 `C:/Work/ComfyUI-cu130` 全 console 日志零命中（c1101-console.log mtime 止 12-15 13:57＝12-18 实例 console 无在册册）；实例 `user/comfyui.db`（只读查）无 workflow/history 表（仅 asset 族表）＝实例侧执行细节我方无在册可读面。此分歧＝A 侧 926s 叙述在我方无支撑账亦无反证账，如实登空缺。

### (c) 零到达＝强反证直录

三窗（含现势金丝雀窗 W3）我方 8080 门面账 **零 POST 到达＋零拒存记录**＝A 所称 no_capacity@20.0x s 拒文未在我方门面发生＝**拒文出生地不在我方**之到达面强反证（窗内我方仅见 A 的池面 GET 轮询全 200＝与 A 侧「池面开着」读数互相咬合）。

### (d) 拒码族代码路径现读

- `no_capacity`：C 仓 `git grep` **零命中**（exit 1）；门面插件目录／collector_proxy／bootstrap／tests 全表面零命中；独立仓 `C:/Work/Projects/comfy-split-gateway` 零命中；ComfyUI 实例树（*.py）零命中——三面白纸（log `grep_evidence.txt`）。
- 我方门面具名拒码枚举面（现读 `gateway/plugins/comfy_split/comfy_gateway.py`）＝401 鉴权族／400 shape_error 族（missing_class_type・bad_generate_body・missing_multipart_body）／403 准入族（weights_not_registered・weights_manifest_missing・registry_path_unset・not_in_registry・references_unsupplied）／500（generate_render_failed 等）／502（door_upstream_unreachable）＝**码册内无任何容量类拒码、无 20s 窗拒臂**；受理腿 `h_prompt`（comfy_gateway.py:3537）＝shape 闸＋weights 在册闸后**无条件入队**（QUEUE.append :3637-3638＝唯一入队点前置仅在册校验）＝容量满拒在 C 门面不可表达。
- 8080 内核 `max_inflight=6`（config.json 顶层）属 LLM chat 转发闸（collector_proxy.py:2424 `gate.acquire` 仅挂 chat relay 入口），/comfy/* 走 handler 进程内门（plugin_declaration.json `gate_kind:"handler"`・:1982 `_gate_dispatch`）**不过该闸**＝A 侧候选行 `overrides.max_inflight=1`／`queue_timeout_s=20` 均非我方配置消费面值（见靶二）。
- 三窗邻域异常如实随登：12-19 01:02:57 本机（17:02:57Z）起出现 invalid_key 拒暴（requests-2026-12-19.jsonl:2757 起 GET /comfy/status・/comfy/ports 401・fp 31acd3ee・ip 127.0.0.1；镜像行 facade_task_metering.jsonl:77252 起 reject_key 段）——**在 W3 窗之后 2 分钟起**，不入三窗账；fp 31acd3ee＝本机侧他键非 A 键（A 键 fp 2818a2b4），归因留白。

---

## 靶二・Q-1/Q-2 现值申报＋queue_timeout_s 消费方

**comfy 执行槽/实例现值（面值申报）**：
- `gateway/plugins/comfy_split/gateway_tiers.yaml:21-39`（gen-image）：1101（vport 1101・D 门牌）／2001（vport null＝AUXILIARY 无门＝沿 08:0x 用户裁）／1001（vport 1001・DiT 门牌・在册准入）；
- `config.json` → `backend_plugins[0].guard_entries`：comfy-A **1101 enabled=1 role D**／comfy-B **2001 enabled=1 role T**／comfy-V6 **3001 enabled=1 role V**；`guard_services`：comfy-1001 **enabled=0**（DiT 待岗）；
- netstat 现读佐证（log `netstat_ports.txt`）：**8080 LISTENING（pid 45900・起跑 12-18 20:38:19）**／1101（pid 60096・起跑 12-15）／2001・3001（pid 46504/61160・起跑 12-18 10:56:22）各 LISTENING；1001・8188・20010 不监听——8188 不监听＝runtime 形制 `_door_patrol` 不起（comfy_gateway.py:4092 起 `_runtime_capability_rows` 头注白纸＝a9a5a15 勘正沿案＝8188 虚拟门牌不判），非缺实例；
- 执行槽语义如实申报：C 门面受理＝单队列多车道（QUEUE :327・车道 worker 每道 busy 单发 :3301/:3338），车道面＝在册实例数（现值 D=1101・T=2001・V=3001）＝**非「并发度＝1 全局单槽」形制**；`/comfy/status` 行 `max_concurrency:1`＝静态上限声明非读数（comfy_gateway.py:4080 注 verbatim「21:17 static ceiling, not a reading」），available/current_tasks 读数为实例 /queue 现读缓存（:4297）＝A 读到的 in_flight=0/available=1 与窗内我方队列真空状态咬合（窗内零 submit＝真闲）。

**queue_timeout_s 消费方**：C 仓 `git grep queue_timeout_s` 零命中（exit 1＝三枚命中全在该工单 md 自身）＋独立仓零命中＋实例树零命中＝**该参数不在我方码面被消费＝A 侧 place 链消费**（我方受理腿无超时拒臂＝20s 窗拒时联动在 C 侧不可表达）。

**扩容一问（Q-2 面值）**：可扩容＝在岗实例面已三实例（1101/2001/3001）＋1001 待岗 enabled=0（换值即可上岗）＋档位表准入位在册；排期归运维窗＝本席不代排。

---

## 靶三・案三 ops unwired 503

- 字样勘查（log `grep_evidence.txt`）：`unwired`／`ops execution arm`／`disposition pending`／`route registered; execution-leg` 于 C 仓 tracked 面、独立门面仓 `C:/Work/Projects/comfy-split-gateway`、ComfyUI 实例树三处 **全部零命中**（唯一 `unwired` 命中＝`ComfyUI/custom_nodes/TTS-Audio-Suite/data/dictionaries/moby_words.txt` 英文词表文件，非代码文案，排除）；
- 8080 请求账三册（12-17/12-18/12-19）`"status": 503` 计数 **＝0**（全日全路由）；我方 handler 门缺位臂＝502 `door_handler_missing`（collector_proxy.py:1999），非 503；
- **REFPRUNE 候名在册状态厘清**：`TK-FEAT-REFPRUNE-*`＝**参考图族剪枝臂正刀**候名（收口登记-TK-DEFECT-REFWIRE:44「host pipeline 接线＋upload/image 四目对表」）＝与「ops 承载腿接线」两事两票，不混账；ops 执行腿专票候名于我方票册/决策面（.collab/tickets・decisions・MANIFEST・CHANGELOG）**零命中**＝「disposition pending dedicated ticket」之「候专票」在册对象在我方账本不存在；
- **判定行（可外断部分）**：该 503 原话文案与「路由在册」断言均**非我方码面所出**（三仓代码面＋门面路由册＋三日 503 账四重白纸）。**不可外断**：实际抛出者身份留白（工单 §四块 C 自述「拒文 'comfy' 字面与 place_api.py:297 抛点族逐字吻合・前缀住 A 仓 mcp_face.py:425 透传形制」＝指向归 A 侧判读，本席不裁）。

---

## 靶四・案一/案二 产物落点归属素材表（面值级）

### 族→写落点/回传归属表（我方可见面）

| 面 | 面值 |
|---|---|
| 成功任务产物寻址 | 实例 history 条目 outputs 直读（comfy_gateway.py `_pick_output` :1564／`_ab_face` :1724／`_ab_save_face` :1801＝native FileLocator filename/subfolder/type:"output"）＝**禁盘扫兜底白纸在册** |
| 产物字节取回腿 | `GET /comfy/view` 原 query 透传至 B 宿主 `/view`（comfy_gateway.py:3664-3666・B_URL＝:135 缺省 http://127.0.0.1:2001 现值）＝A 侧采 arts 需经此腿取字节 |
| 实际写盘面 | **全部族＝实例自身 output 根** `C:/Work/ComfyUI-cu130/ComfyUI/output/`（三实例启动脚本 `--output`/base_path 零覆写现读＝三实例共用同一 output 根，subfolder 分目录：video/ audio/ image/ latent/ conditioning/ 等） |
| 对象存储腿 | **无**＝presign/bucket/s3/NoSuchKey 于我方码面零命中＝A 侧 P5「签发 URI 403/NoSuchKey」概念不在我方落点体系（何时写桶/失败撤签＝我方无该物） |
| 失败路径撤写语义 | close error＋legs 空＝零写；A 路异常/兜底清理腿只删当发瞬时桥接件（facade_* 推定名 :1883/:1976/:2029），正式产物不撤写 |
| 磁盘配额/满员核对（案一 Q2） | C: 1.9T・已用 **97%**・可用 59G（df 现读）＝未满但偏紧如实登；窗史无写失败具名册面＝「写失败致产物消失」案型不排除亦不坐实（不可外断） |

### 音频族在册配方＋我方可见执行记录（案一素材）

- 在册条目（实例侧 RoundAbout 真表现读）：`models.local.yaml`＝ace-step-1.5-turbo :291（audio_ace_step_music.json）・ace-step-1.5-ref2music :544・minimax-music-3 :481（audio_minimax_music_3.json）・yue2 族（audio_yue2_text2music.json :390）・indextts 条目在场；C 侧权重族册 `gateway_weights.yaml`＝ace-step 5 枚／minimax-music3 4 枚／yue2 2 枚在场；
- 我方门面主账音频族 submit/close 配对＝**22 对**（12-16 15:54 至 12-18 09:43 本机钟・log `audio_family_pairs.txt`）：minimax-music3 **8 对全 done**（lat 3.1–218.2s・legs A/B 或 T/D/B）、yue2 3 对 done、ace-step 1 done＋10 error；
- 音频产物盘上在场直证：`ComfyUI/output/audio/` 最新七枚＝ComfyUI_00016.mp3（7,624,076B・12-17 18:01:50）／YuE2_00009.flac（14,383,033B・17:20:27）／audio_minimax_music3_00014.flac（12,499,529B・17:18:09）等＝与我方 done 结算行互证；
- **音频族零产物＝我方不可见面**：我方可见面＝有执行记录、有 done 结算、有盘上字节产物；「arts=[] 采回断」断点在采回腿（A 侧是否经 /comfy/view 取字节＝A 侧动作面），我方无 arts 概念＝不代定性（案二 Q1 归属表素材以上表充当）。

---

## 判定行（本件可外断结论）

1. **拒文出生地在我方/不在我方＝不在我方**。三强反证：①三窗 8080 门面账零 POST 到达＋零拒存＋窗内另三册零行（含现势金丝雀窗）；②`no_capacity`／`queue_timeout_s`／20s 窗拒臂于 C 仓＋门面独立仓＋实例树代码面零命中；③我方受理腿无条件入队、无容量拒臂＝所述拒形在我方不可表达。
2. 案三 503「ops execution arm unwired…」文案非我方码面所出；ops 执行腿「候专票」在册对象我方账本零命中；REFPRUNE 候名＝参考图族正刀两事不混。
3. 案一/案二我方可见面＝音频族有在册配方、有执行与 done 结算、有盘上产物字节；产物落点＝实例 output 根单面、无对象存储腿；arts 采回需经 /comfy/view 腿（归属表素材已出）。
4. 案零现值＝comfy 实例三在岗（1101 D・2001 T・3001 V）＋1001 待岗（enabled=0 换值可上）；A 侧候选行 max_inflight=1／queue_timeout_s=20 非我方消费参数；我方 status 面 available=1/max_concurrency=1 读数与窗内队列真空互相咬合。
5. F-05 影子分歧如实登记：我方 close＝error@0.0s legs 空 vs A 侧 run 926.344s 叙述——两侧账不成对，实例侧 console 缺册（mtime 止 12-15），不判成因，候具名复线窗。

## 纪律回执

- 只读纪律：零改文件零改配置零重启；写面＝本报告＋`.scratch/EXT-PRODUCER-20261219/`（metering_W1.txt・metering_W2W3.txt・requests_W1/W2/W3.txt・grep_evidence.txt・f05_pair_and_admission.txt・netstat_ports.txt・post_ledger.txt・windows_arrival_summary.txt・status_face_and_doors.txt・audio_family_pairs.txt）＝.scratch 观测域沿 env 落位律，清理归收口窗。
- 凭据纪律：全文零 key/token 明文（键以 fp 前8 形过线）。
- claim 登记表投递前对账：全仓无 claim 登记表装载实例（find *claim* 零命中＝沿 SWITCHCTRL:7／KEYPULL:101 先例口径）＝本件不引用登记表内主张＝槽行不适用＝如实申报非静默跳过。
- 禁检索自救：全部依据＝派工指定物理件＋本仓现读，零外部检索。
- 判词归签字席：本件＝勘查取证（读数＋指针＋分层），非验收签；对 A 侧回执的对外定性归主理人合稿面。

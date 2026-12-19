# QA-EXT-HOSTROOTCAUSE-勘查取证-20261219 · C 侧对 EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET-v1 三案只读勘查取证

**性质**＝勘查取证件（只读勘查产出·非对外回执正本——对外回单权在主理人窗，本件为其取证输入）。
**依据工单**＝`.collab/inbox/EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET-v1.md`（自哈希前8 `8e2076ae`·本席落件前现读核验在册）。
**勘查席位**＝qa-ext-hrc（C 侧审计席·fresh 单实例·未发现第二并发实例）。
**时点**＝2026-12-19 UTC 02:28（本机现读 `date -u`＝`2026-12-19 02:28:47 UTC`＝HKT 10:28）。
**纪律自证**＝全程只读（Read/Glob/Grep/ls/stat/进程只读枚举），零写入面外的写、零 git 操作、零重启、零杀拉；凭据零明文（本文全部键值＝fp 前8 形：`2818a2b4`／`83c073dc`；prompt_id／task_id／seq＝簿面寻址键非凭据照登）。
**投递前对账槽行**＝本件未引用 claim 登记表装载实例条目＝槽行义务无触发对象（不适用申明·沿 SEATLIVE/CACHEON 先例口径，非静默跳过）。

**主靶件现读**＝`data/comfy-split-leg/facade_task_metering.jsonl`（现读 mtime＝2026-12-19 10:13 HKT·行数 97337·行制＝每行一 JSON，`leg`∈{submit,close,reject_key}；ts＝epoch 秒）。下文 file:行 皆指该件（另指明者除外）；epoch→UTC 换算全部本席现算随行。

---

## 案一・console 册补装现势（三引擎册＋网关侧 stdout 盘上回读性）

### ① 三引擎 console 册现读 mtime＝**仍止 12-15＝断代现势未变**

册路径现读定位（bat 装载腿现读在册）：
- `C:\Work\ComfyUI-cu130\start_comfyui.bat:129` ＝ `set "CGW_CONSOLE_LOG=C:\Work\ComfyUI-cu130\c1101-console.log"`（launch 前挂 TEE＝:131）
- `start_comfyui_tv.bat:99` ＝ `…c2001-console.log`（前挂 :105）
- `start_comfyui_vae.bat:62` ＝ `…c3001-console.log`（前挂 :66）
- 三 bat 各 :58/:58/:18 ＝ `set "TEE=C:/Work/Projects/token-ledger-proxy/gateway/stdio_tee.py"`＝**SEATLIVE 装载腿已随 bat 落装在场**（与 SEATLIVE 完工回执 `4d693f3d…`/`ad5909e8…`/`b68d0e53…` 三 post 钉对位）。

册本体 stat 现读（`ls --time-style=full-iso` 逐字）：

| 册 | mtime（HKT） | 字节 | 判定 |
|---|---|---|---|
| `C:\Work\ComfyUI-cu130\c1101-console.log` | `2026-12-15 13:57:44.093755100 +0800` | 969939 | 仍止 12-15＝断代未滚新 |
| `C:\Work\ComfyUI-cu130\c2001-console.log` | `2026-12-15 06:49:23.529981300 +0800` | 854148 | 同上 |
| `C:\Work\ComfyUI-cu130\c3001-console.log` | `2026-12-15 02:33:34.729775100 +0800` | 804109 | 同上 |

与 SEATLIVE 回执 G-S0 对拍值逐枚恒等（c1101 `12-15 13:57:44`／c2001 `06:49:23`／c3001 `02:33:34`）＝补装后三册本体零触、未滚新。

**断代原因面值（现读直证）**＝进程启动时刻全部早于 SEATLIVE bat 落装（Win32_Process 只读枚举 CommandLine＋CreationDate）：
- 1101 宿主现进程＝`venv_cu130_sm89 … main.py --port 1101` pid 43788/60096・CreationDate `2026-12-15 14:06:11/14:06:12` HKT；
- 2001 宿主＝pid 44724/46504・`2026-12-18 10:56:22`；3001 宿主＝pid 28000/61160・同 `2026-12-18 10:56:22`；
- 三者命令行均**无 stdio_tee 前挂段**＝现进程全部系 SEATLIVE 落装（12-19）之前所拉＝旧态无 tee 腿＝**册断代与「生效随自然重拉」预期完全一致**（SEATLIVE 回执 G-S2 在册口径兑现）。

**W1–W4 窗覆盖性**＝三册末拍全部止于 12-15，对 W1（12-18 UTC 19:16–20:58）／W2（12-19 UTC 18:41–19:52 按工单面值注：工单表该窗与 metering 对位见案二注记）／W3（≈01:50–02:06）／W4 晨窗（02:13:06–02:13:50）**零覆盖**。

### ② 网关侧 stdout＝**无可回读盘上册**（W1–W4 全窗无盘上在册册）

- `comfy_gateway.py:3817-3818` 现读在册＝`print("[gateway] job %s failed in %s: %s" % (job.pid, job.phase, job.error), flush=True)`＝具名败因文案唯一落点＝**stdout**。
- 该插件宿主＝8080 反代进程（`config.json` 现读 `backend_plugins` 装载 comfy-split-gateway＝插件进程内挂＝无独立进程无独立册）。
- 8080 现进程＝pid 45900・`"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config …`・CreationDate `2026-12-18 20:38:19` HKT（＝12-18 UTC 12:38:19＝W1 前已在岗、W1–W4 全窗在岗）。其装载路＝watchdog `proxy_launch`（`config.json` 现读＝`cmd.exe /c start-proxy.bat --no-pause`）＋`ledger_watchdog.py:921-923` 现读＝Windows 臂 `CREATE_NEW_CONSOLE`＝**窗面即日志面、std 不落盘**（`:911-915` 注记原文在册：new console 组合重定向 std 会致 cmd 死＝窗面不落盘为设计态）。
- `start-proxy.bat` 全文现读＝**无 TEE 段**（SEATLIVE 写域＝三引擎 bat＝网关 bat 不在其列）。
- `logs/collector-proxy.log`＝mtime `2026-12-06 06:59:39`＝POSIX 臂遗册、Windows 臂零写（`logf.close()` 注记 :932）；`data/ledger-service.log` 末三行＝仅启动行（`[2026-12-18 20:38:20] ledger service started … pid=45900`）零 job 文案。
- 全盘败因文案回读检索＝`grep "[gateway] job"` over `logs/ data/`＝**零命中**（`logs/guard-comfy-leg.log` 命中的 `failed in` 系 aiohttp BadHttpMethod 栈＝非 gateway job 文案且 mtime 止 12-15）。

**案一结论行**＝三册断代现势未变（补装随 bat 落装在场、生效候自然重拉＝如实登载）；网关 stdout 对 W1–W4 无可回读盘上册＝具名败因文案两侧观测面外＝**不可考原因面值＝「console 断代＋网关 stdio 无盘上在册册」双因**。

---

## 案二・停滞族七枚＋晨窗三枚 metering 配对行逐枚取证＋败因可考性

### 甲・#1–#3 已知配对行复核＝**三枚在册、行号与工单表逐枚恒等**

| # | 锚 | file:行（现读） | 逐字读数（JSON 行 verbatim） |
|---|---|---|---|
| 1 | prompt_ext `24c60a56…` | `:78368` | `{"ts": 1797619263, "leg": "submit", "prompt_id": "24c60a566f03425bafcd895731ebc481", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}` |
| | | `:78369` | `{"ts": 1797619265, "leg": "close", "prompt_id": "24c60a566f03425bafcd895731ebc481", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}` |
| 2 | prompt_ext `8314fd89…` | `:78370` | `{"ts": 1797621384, "leg": "submit", "prompt_id": "8314fd8918c8494fb405c03a3d07dff4", "wf_sig": "066758caf10b02d1", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["ace-step"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 8, "batch": 1}` |
| | | `:78371` | `{"ts": 1797621391, "leg": "close", "prompt_id": "8314fd8918c8494fb405c03a3d07dff4", "outcome": "error", "lat_s": 6.7, "legs": [["T", 2001]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 6.9}` |
| 3 | prompt_ext `cc543a35…` | `:80410` | `{"ts": 1797622594, "leg": "submit", "prompt_id": "cc543a3569a042a88fc53e48cde4ddab", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}` |
| | | `:80411` | `{"ts": 1797622595, "leg": "close", "prompt_id": "cc543a3569a042a88fc53e48cde4ddab", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}` |

epoch 换算：`1797619263`＝2026-12-18 18:41:03 UTC／`1797621384`＝19:16:24／`1797622594`＝19:36:34＝与工单受理锚三枚逐一对位。行号 :78368/:78369・:78370/:78371・:80410/:80411 与工单 §二表**逐枚恒等**。

**败因可考性（#1–#3）**：
- **#1**（legs=[[full,1101]]・error@2.0s）＝`arm=execution_error` 族（`comfy_gateway.py:353` 派生律现读＝legs 非空 ⇔ execution_error）＝进过 1101 执行窗后败。宿主为何败＝文案仅 stdout＝**不可考**（原因面值见案一②）。分类级：执行窗内败族・细分**不可外断**（宿主 1101 内部面＋文案断代）。
- **#2**（legs=[[T,2001]]・error@6.7s）＝同 execution_error 族、进过 2001 执行窗。同上：分类级＝执行窗内败族・细分**不可外断**。
- **#3**（legs=[]・error@0.3s）＝`submit_rejected` 族＝提交前败臂（工单表「实例口拒收整图 :1501-1504」注记与派生律自洽）。分类级＝**提交前拒收族（输入校验败向·可排除宿主执行段）**＝该枚为七枚中唯一具先例直证者（前案已给秒级读数）。

### 乙・#4–#7 四枚配对行检索＝**四枚全命中**（受理锚＋family＋时序三键对位）

检索法＝ts 窗 ±120s＋解析名映射到簿面 `family`/`kind_w` 键（簿面无解析名直键＝如实注）。四枚 submit/close 配对行：

| # | 工单锚（UTC） | file:行 | submit ts→UTC | 逐字 submit 行 | 逐字 close 行 |
|---|---|---|---|---|---|
| 4 | minimax_h3_ref2va ≈12-18 19:53:17 | `:82380`/`:82381` | 1797623596＝**19:53:16** | `{"ts": 1797623596, "leg": "submit", "prompt_id": "300a89cb281e4cf4ae370195490921ec", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}` | `{"ts": 1797623596, "leg": "close", "prompt_id": "300a89cb281e4cf4ae370195490921ec", "outcome": "error", "lat_s": 0.4, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.4}` |
| 5 | minimax_h3_ref2va_guide ≈20:09:06 | `:84252`/`:84253` | 1797624547＝**20:09:07** | `{"ts": 1797624547, "leg": "submit", "prompt_id": "dd08d43fc5bf4f919f7cde3c01973fd5", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}` | `{"ts": 1797624547, "leg": "close", "prompt_id": "dd08d43fc5bf4f919f7cde3c01973fd5", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}` |
| 6 | minimax_h3_ref2va_guide ≈20:25:15 | `:86152`/`:86153` | 1797625515＝**20:25:15** | `{"ts": 1797625515, "leg": "submit", "prompt_id": "2301f6234f0f4a1aa2c6799db6aa00bc", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}` | `{"ts": 1797625515, "leg": "close", "prompt_id": "2301f6234f0f4a1aa2c6799db6aa00bc", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}` |
| 7 | ace_step_1_m2m_editing 20:41:23 | `:88052`/`:88053` | 1797626482＝**20:41:22** | `{"ts": 1797626482, "leg": "submit", "prompt_id": "74d5847a6bed46a59c1c2641cc34851b", "wf_sig": "a666ab717e5fac55", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["ace-step"], "kind_task": "split", "kind_w": ["checkpoint"], "steps": 50}` | `{"ts": 1797626482, "leg": "close", "prompt_id": "74d5847a6bed46a59c1c2641cc34851b", "outcome": "error", "lat_s": 0.0, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.0}` |

**映射强度如实注**：四枚 ts 与工单锚逐枚差 ≤1s、时序次序与 #4→#7 严格同序；#7 `family=["ace-step"]` 与谱系直配；#4–#6 簿面仅至 `family=["minimax-h3"]`＋`wf_sig`（三枚 `d45431b5d3523844` 与 #3 同图钉），**簿面无法外断 fl2va/ref2va/ref2va_guide 三别名逐枚互异**＝别名级映射＝时序＋窗＋family 三键推定、非簿面直键（A 侧 (c) 辅助法自洽）。

**旁证一行**：`facade_admission.jsonl:359-362`（同四 ts 逐枚）＝四枚 RAM 闸全部 `verdict=admitted`（avail_gb 6.9–7.86）＝**可排除「资源不足准入拒」分类**。

**#4–#7 逐枚判定（同形）**：四枚全部 submit/close 同秒配对、outcome=error、lat_s ∈ {0.4, 0.3, 0.3, 0.0}、legs=[]＝`submit_rejected` 提交前败族（与 #3 同形＝与三组直证例同谱）。宿主侧终局＝**零宿主腿**（未进任何执行窗）。分类级＝**提交前拒收族（输入校验败向）**；细分败因文案＝**不可考**（原因面值＝控制台文案仅落网关 stdout 无盘上册＋console 三册断代，见案一）。

### 丙・晨窗三枚（#8–#10・RETEST-STALL-B1 对应）检索＝**三枚全命中**

| # | 工单锚（UTC）＋engine_pid 前8 | file:行 | submit ts→UTC | prompt_id（＝A 表 engine_pid 直配） | close 面值 |
|---|---|---|---|---|---|
| 8 | fl2va 02:13:06・`8ecb55ee…` | `:97332`/`:97333` | 1797646385＝**02:13:05** | `8ecb55ee1ed24de0847a74663e096b62` | error・lat_s=0.3・legs=[]・fp `2818a2b4` |
| 9 | ref2va 02:13:23・`11e0f91f…` | `:97334`/`:97335` | 1797646402＝**02:13:22** | `11e0f91fc14d433ab8f68a002173be20` | error・lat_s=0.4・legs=[] |
| 10 | ref2va_guide 02:13:38・`980efc85…` | `:97336`/`:97337` | 1797646417＝**02:13:37** | `980efc85ac64460a9edf3483949ab61d` | error・lat_s=0.3・legs=[] |

逐字 submit/close JSON 行（三对六行 verbatim）：

```
:97332 {"ts": 1797646385, "leg": "submit", "prompt_id": "8ecb55ee1ed24de0847a74663e096b62", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:97333 {"ts": 1797646385, "leg": "close", "prompt_id": "8ecb55ee1ed24de0847a74663e096b62", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}
:97334 {"ts": 1797646402, "leg": "submit", "prompt_id": "11e0f91fc14d433ab8f68a002173be20", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:97335 {"ts": 1797646402, "leg": "close", "prompt_id": "11e0f91fc14d433ab8f68a002173be20", "outcome": "error", "lat_s": 0.4, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.4}
:97336 {"ts": 1797646417, "leg": "submit", "prompt_id": "980efc85ac64460a9edf3483949ab61d", "wf_sig": "d45431b5d3523844", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["minimax-h3"], "kind_task": "split", "kind_w": ["vae", "unet", "clip", "lora"]}
:97337 {"ts": 1797646417, "leg": "close", "prompt_id": "980efc85ac64460a9edf3483949ab61d", "outcome": "error", "lat_s": 0.3, "legs": [], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 0.3}
```

**映射强度**＝此三枚为全部案中最强：A 表 `engine_pid` 前8 与簿面 prompt_id 前8 **逐枚直配**（`8ecb55ee`/`11e0f91f`/`980efc85`）＋ts 差 ≤1s＋同序。旁证＝`facade_admission.jsonl:363-365` 三枚 admitted（avail_gb 8.35–8.41）＝排除准入拒。

**#8–#10 判定**＝三枚与 #4–#7 **完全同形**＝submit_rejected 提交前败族・零宿主腿・秒级收口；分类级＝提交前拒收族（输入校验败向）；细分文案不可考（同案一双因面值）。**注**：A 表「run_time_s 9.671/1.088/7.711」系 A 簿面收口时差，与 C 簿 lat_s 0.3/0.4/0.3 并存不矛盾＝收口面口径差、只登观察值不下结论。

### 丁・W3 金丝雀（t-2e4d6bbb09e1ad32・fp8 `83c073dc`）附勘

- metering 全簿 `grep 83c073dc`＝**零命中**＝如实注：簿面 `fp` 键＝请求键指纹（本案窗全部＝`2818a2b4`），非模型 fp8＝`83c073dc` 不落 metering 行制＝不构成否证。
- W3 窗（01:50–02:06 UTC）内 tts passthrough 谱系配对行现读**仅一对**：`:97328`/`:97329`（`bbc868b3dbe5498f84fd6d85491126c6`・ts 1797645232＝01:53:52 UTC・error@1.8s・legs=[[full,1101]]）＝**候选但不可确证**＝task_id↔prompt_id 映射链不在 C 簿面＝该枚身份**不可外断**；其败因同样仅落 stdout＝不可考。

### 戊・配对完整性附勘（非工单要求·勘查顺手直证）

全簿 submit=165/close=154＝**11 枚 submit-without-close**（全部 ts ≤ 12-17 09:36 UTC 历史段・清单行号 :22/:15196/:15584/:15667/:16269/:17830/:17835/:17836/:17841/:17872/:18065）、close-without-submit=0。**本案窗（12-18 18:41 起）至簿末 `:97337`（02:13:37 UTC）配对全齐＝该段无孤儿行**＝「受理后无声消失」在簿面零复现的又一旁证（只登读数）。

---

## 案三・r7 四枚配对行可外发型读数表（同源汇总・形制 (a)+(b) 双给）

按工单 §三形制 (b) 六键面值表（全部直取上文乙节逐字行，无转写损耗）：

| # | ts(submit) | ts(UTC) | prompt_id | outcome | lat_s | legs | kind_task/family | file:行 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1797623596 | 2026-12-18 19:53:16 | `300a89cb281e4cf4ae370195490921ec` | error | 0.4 | [] | split/minimax-h3 | `facade_task_metering.jsonl:82380/:82381` |
| 5 | 1797624547 | 2026-12-18 20:09:07 | `dd08d43fc5bf4f919f7cde3c01973fd5` | error | 0.3 | [] | split/minimax-h3 | `:84252/:84253` |
| 6 | 1797625515 | 2026-12-18 20:25:15 | `2301f6234f0f4a1aa2c6799db6aa00bc` | error | 0.3 | [] | split/minimax-h3 | `:86152/:86153` |
| 7 | 1797626482 | 2026-12-18 20:41:22 | `74d5847a6bed46a59c1c2641cc34851b` | error | 0.0 | [] | split/ace-step | `:88052/:88053` |

（形制 (a) 逐字 JSON 行已在案二乙节逐枚 verbatim 在册，可直接随回单摘录。）

**同形判定面值**＝四枚与已直证三组中的 #3（`cc543a35…` legs=[] 提交前败）同形＝**与 tts 组（#1・legs 非空）异形**＝即 rev1 §三候裁区 (i)「同形推广与否」的簿面答案：r7 四枚同谱于「秒级 error close・submit_rejected」，非 done 非长 lat。

---

## 勘查结论汇总（分类级・私盲如实）

1. **案一**：三 console 册 mtime 仍止 12-15（逐值见上）＝断代现势未变＝SEATLIVE 装载腿在 bat 在场、现进程全部旧态无 tee 腿（进程 CreationDate 逐枚直证）；网关 8080 stdout 窗面制无盘上册＝W1–W4 窗具名败因文案**两侧皆不可回读**。
2. **案二**：#1–#3 复核在册（行号恒等）；#4–#7 四枚配对行**全部命中**＝同形 submit_rejected；#8–#10 三枚**全部命中**且 engine_pid↔prompt_id 直配＝同形 submit_rejected。分类级面值：**#3/#4/#5/#6/#7/#8/#9/#10＝提交前拒收族（输入校验败向・可排除宿主执行段与 RAM 准入拒）；#1/#2＝执行窗内败族・节点级归因不可外断**；全部细分具名文案＝不可考（原因面值＝console 断代＋网关 stdio 无盘上在册册）。
3. **案三**：四枚六键表已给（上表）＝A 侧残留 (i) 的对账窗材料备齐。

## 差异如实注记（勘查顺手直证·不代对方定性）

工单 §二表 #1 与 §一 W2 窗受理锚面值「**2026-12-19** 18:41:03」与配对行 `:78368` epoch 现算「**2026-12-18** 18:41:03 UTC」存在**一日面值差**（时刻面 18:41:03 逐位恒等）。本席只登两面值并存＝不推断哪侧笔误＝随回执如实随行供 A 侧自查（锚纪律：时刻＋fp＋prompt_ext 三键自洽命中＝检索结论不受此差影响）。

## 席位纪律与如实登记项

- 禁检索自救申明＝本件全部读数取自派工指定物理件＋当窗现读（bat 装载腿／进程表只读枚举／簿册直读），零外网检索；受控查证＝无（未触节点 2/3 豁免工序）。
- 本件为取证输入非判词正本＝对外回执与投递权在主理人窗（判词归签字席沿册）。
- `C:\Work\ComfyUI-cu130\` 三册与三 bat＝仓外只读 stat/现读＝零写入。
- 临时工作物＝无（除本取证件本身）。
- 进程枚举读数中 pid 为簿面对账便览非凭据。

**署名・归因主体**＝百工软件团队 C 侧 QA 席 qa-ext-hrc（fresh 单实例）・落件时点 2026-12-19 UTC 02:28–02:35（HKT 10:28–10:35）。

*版本账：v1.0（2026-12-19）初版落盘＝三案取证齐备（console 断代现势直证＋十枚配对行 file:行逐字＋六键表＋配对完整性旁证）；凭据红线自查＝零明文过线（fp 前8 形两枚在册：`2818a2b4`/`83c073dc`）。*

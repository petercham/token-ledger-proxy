# QA-EXT-FOLLOWUP-勘查取证-20261219 · C 侧对 A 侧 HOSTROOTCAUSE 追问单三问只读勘查取证

**性质**＝勘查取证件（只读勘查产出·非对外回执正本——对外回单权在主理人窗，本件为其取证输入）。
**依据追问单**＝`.collab/inbox/EXT-2026-12-19-A-C-HOSTROOTCAUSE-FOLLOWUP-v1.md`（本席落件前现读核验：字节 8314・sha256 现算前8 `3327afac`＝与派工面值恒等 ✓）。
**勘查席位**＝qa-ext-fup（C 侧审计席·fresh 单实例·未发现第二并发实例）。
**时点**＝本窗现读锚：`date -u`＝`2026-12-19 03:17:29 UTC`／`03:18:23`／`03:19:08`（HKT 11:17–11:19）。
**纪律自证**＝全程只读（Read/Glob/Grep/ls/stat/netstat 只读枚举/HTTP GET 只读——含宿主 `/history` 三腿只读 GET 与网关 8080 只读 GET），零写入面外的写、零 git、零重启、零杀拉。
**凭据纪律**＝零 token/key/口令明文；本窗鉴权 GET 所用 key 从在册夹具文件现读（`.scratch/BREGSYNC-1217/smoke-key.txt`），其 fp 前8＝`f6d9412f`、册面 label＝`BREGSYNC-1217联调窗`（键名属簿面寻址非凭据照登，token 值零入文）；其余键值一律 fp 前8 形。
**投递前对账槽行**＝本件未引用 claim 登记表装载实例条目＝槽行义务无触发对象（不适用申明·非静默跳过，沿前案勘查取证口径）。
**禁检索自救申明**＝全部读数取自派工指定物理件＋当窗现读＋在册申报路径件，零外网检索；受控查证＝网关 API-DOC v5 路由/鉴权形制现读（`.collab/outbox/EXT-2026-12-19-C-A-CGW-API-DOC-v5.md` §1–§2＝节点 2/3 声明式查证豁免工序）。

**主靶册现读面**：
- `data/comfy-split-leg/facade_task_metering.jsonl`＝现读行数 **97339**・mtime `2026-12-19T02:46:27Z`（＝较前案取证窗 97337 行新增两行，见附勘丙）；
- `data/requests-2026-12-19.jsonl`＝现读行数 49850（ts＝本机钟字符串＝UTC+8）；
- 网关 8080 现进程 pid 45900・起跑 `2026-12-18 20:38:19` HKT（netstat LISTENING 现读在册）；内核自述版本＝`GET /capabilities` 免 key 现读＝**`rev17z`**；
- 三腿宿主现读在听：1101＝pid 60096・2001＝pid 46504・3001＝pid 61160（`127.0.0.1` 回环）。

---

## Q1・`337a50a8` 配对行〔答复＝**有配对行**〕

### ① 全簿检索

`grep 337a50a8` over `facade_task_metering.jsonl` 全簿＝**恰两枚命中＝submit/close 配对行在位**（file:行逐字）：

```
:97330 {"ts": 1797645637, "leg": "submit", "prompt_id": "337a50a86033475bae049e0519c8b766", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}
:97331 {"ts": 1797645639, "leg": "close", "prompt_id": "337a50a86033475bae049e0519c8b766", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}
```

六键面值表（循前案 §三 (b) 形制）：

| 键 | submit `:97330` | close `:97331` |
|---|---|---|
| ts | 1797645637＝2026-12-19T02:00:37Z | 1797645639＝2026-12-19T02:00:39Z |
| prompt_id | `337a50a86033475bae049e0519c8b766` | 同 |
| outcome | — | error |
| lat_s | — | 2.0 |
| legs | — | [["full", 1101]] |
| kind_task | passthrough | —（旁键：wf_sig `6257126408e46007`・key 面值 `A侧联调-1215`・fp `2818a2b4`） |

### ② 金丝雀 epoch ±10s 窗全簿检索（任何 leg）

窗＝`1797645626–1797645646`（A 侧称金丝雀 created_at epoch `1797645636`＝2026-12-19T02:00:36Z ±10s）逐行解析现扫＝**窗内恰此两行**（上表 `:97330`/`:97331`，零窗内他行）。我方 submit ts 与 A 侧 created_at Δ＝**+1s**。

### ③ 网关 h_history 存否＋附赠 error 摘要（Q1「若尚存可附」＝可得）

- 网关 8080 `GET /comfy/history`（带 key・只读）现读＝**16 枚 entry 在册**，`337a50a8…` **在列**；单取 `GET /comfy/history/337a50a8…` → 200・entry 在场・`status={"status_str":"error","completed":true}`、`outputs={}`。16 枚清单（簿面寻址键照登）：`11e0f91f…`／`2301f623…`／`24c60a56…`／`300a89cb…`／`337a50a8…`／`5845cd5f…`／`5d341d66…`／`74d5847a…`／`8314fd89…`／`88cb1011…`／`8ecb55ee…`／`980efc85…`／`b1e22617…`／`bbc868b3…`／`cc543a35…`／`dd08d43f…`（＝恰为 12-18 20:38 网关重启后全部 done/error 作业集）。
- **宿主 1101 `/history` 附赠直证**（只读 GET・116 枚 entry 全册现扫）：该作业宿主条目**在位**＝host prompt_id `5376721f-e320-47fc-b00c-e094488874a1`，与我方簿关联键＝`prompt[3].client_id`＝`"facade-337a50a86033"`（网关 `_submit` 附挂 `client_id="facade-"+pid[:12]`＝comfy_gateway.py:3523 现读在册）、`create_time=1797645638310`（落我方 submit/close ts 之间）、`status_str="error"`，`execution_error` 条目逐字（脱敏形＝零凭据 token；路径段照原文）：
  - `exception_type`＝`RuntimeError`
  - `exception_message`＝`Shared Runtime is missing or needs repair. Enable 'Install shared runtime automatically' in ComfyUI Settings > TTS Audio Suite > Runtime installation, then repair/reinstall TTS Audio Suite through Manager. Restart if Manager requests it. Running a workflow or restarting alone does not install dependencies. Runtime folder: C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\TTS-Audio-Suite\runtimes\shared_legacy_t4`
  - `node_id`＝`6`
- 图谱系旁证（只登读数）：h_history entry 内 graph 回显 node `2`＝`model_variant: "Voice Design - 1.7B VoiceDesign"`（qwen3-tts VoiceDesign 图）＝与 `bbc868b3` entry 同形制图、与 A 侧金丝雀申报 model `qwen3_tts_voice_design` 同谱。

**Q1 判定行**＝配对行**有**（`:97330/:97331`）；金丝雀宿主出身面（A 簿 `t-…` ↔ 我方 prompt_id 映射）终判权在回单面，本席只供配对＋宿主条目＋败因文案三型读数。

## Q2・`t-df9062df ↔ :97328/:97329` 候选确认〔答复＝**我方簿配对结构成立在场；归属映射链不在 C 簿面**〕

### ① 我方簿配对行在场恒等复核（逐字）

```
:97328 {"ts": 1797645232, "leg": "submit", "prompt_id": "bbc868b3dbe5498f84fd6d85491126c6", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}
:97329 {"ts": 1797645234, "leg": "close", "prompt_id": "bbc868b3dbe5498f84fd6d85491126c6", "outcome": "error", "lat_s": 1.8, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 1.8}
```

行号/行值与前案取证件（`d9744eac` 件案二丁节）**逐字节恒等**＝配对未被后窗扰动。

### ② 两面值咬合对位表（只登两面值・不下归属终判）

| 对位面 | C 簿面值（现读） | A 侧面值（追问单 §一逐字） | 咬合 |
|---|---|---|---|
| 受理/提交时刻 | submit ts `1797645232`＝01:53:52Z | admitted_at `1797645231`＝01:53:51Z | Δ＝**+1s** |
| 收口时长 | lat_s `1.8`（close ts 1797645234） | run_time_s `2.009` failed | Δ≈**0.2s** |
| 落腿 | legs `[[full,1101]]` | （A 簿面未列该键） | C 侧单面在册 |
| 簿键 | prompt_id `bbc868b3dbe5…` | task_id `t-df9062df3a264344`＋engine_pid 推导 `bbc868b3…` | A 簿自命名空间↔我方簿键（映射链沿前案判定不在 C 簿面） |
| 键/身份 | fp `2818a2b4`・key `A侧联调-1215` | （§二另涉 `wbmkt-market-listing` fp `83c073dc`） | 两面值并列照登・不并线 |

### ③ 宿主旁证面（勘查顺手直证・只登读数）

宿主 1101 `/history` 现扫＝该作业宿主条目在位＝host prompt_id `ef300e4a-6f98-4f87-9e86-5177227624de`・`client_id="facade-bbc868b3dbe5"`・`create_time=1797645232919`（落我方 submit ts 1797645232 与 close ts 1797645234 之间）・`status_str="error"`・`execution_error` 文案与 Q1③ 逐字同款（`RuntimeError`／`Shared Runtime is missing or needs repair…`／node `6`）＝该配对行「legs=[[full,1101]]＝进过 1101 执行窗」在宿主面直证成立。

**Q2 判定行**＝`:97328/:97329` 作为 prompt_id `bbc868b3…` 的 submit/close 配对**在我方簿成立在场**（恒等未动）；两面值 Δ≈1s/0.2s 咬合在册；「该配对即 t-df9062df」的 task_id↔prompt_id 归属终判＝A 簿映射链动作域＝归回单，本席不代判。我方推理误读面＝未在我方侧发现（A 侧 engine_pid→prompt_id 键值与其申报面值自洽）。

## Q3・`bbc868b3` 受理窗接入侧观察〔答复＝**接入观察部分在册：源 ip＋key fp 在册；源端口不在册**〕

到达行册现读定位＝`data/requests-2026-12-19.jsonl`（Glob 定位＋现读 49850 行；ts 字段＝本机钟面 UTC+8 字符串）。窗＝epoch 1797645231–1797645233 ≡ 本机钟 `2026-12-19 09:53:51–53`：

```
:45930 {"ts": "2026-12-19 09:53:51", "src": "proxy", "method": "GET", "route": "/comfy/queue", "fp": "2818a2b4", "ip": "192.168.31.230", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 0, "kind": "gate", "seq": 240169}
:45931 {"ts": "2026-12-19 09:53:52", "src": "proxy", "method": "POST", "route": "/comfy/prompt", "fp": "2818a2b4", "ip": "192.168.31.230", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 0, "kind": "gate", "seq": 240170}
```

（窗内恰此两行＝POST 恰一枚・`09:53:53` 拍零行；邻拍 `:45932+` 起 09:53:54 落窗外。）

**字段盘点（接入侧在册面＝行制实测）**：册内字段闭集＝`ts/src/method/route/fp/ip/plugin_id/gate_kind/status/gen_ms/kind/seq`——
- **源 ip＝在册**＝`192.168.31.230`（与前案 r1 到达行同值）；
- **key 归属标注＝在册（fp 形）**＝`2818a2b4`（＝册面 label `A侧联调-1215`，从 `data/auth-keys.json`＋`data/comfy-split-leg/gateway_keys.json` fp 册现读反查）；
- **源端口＝不在册**＝该册无端口字段＝端口面属我方观测面外＝如实直注。

**Q3 判定行**＝接入侧观察**部分在册**：源 ip＋key fp 两键逐字已给；「源 ip/端口/key 凡在册者」中端口一项不在册＝按追问单口径直注不可得（否定面值同为有效回执）。

## §三・#8–#10 三枚 exception_message 现值〔答复＝**三枚该键缺位（面值成对给因）**〕

### ① 应查腿判定（按派工口径现读）

三枚 submit 行（前案取证件 :97332–:97337 在册・本窗复核恒等）全部 `legs=[]`・`kind_task=split`・`family=["minimax-h3"]`・`wf_sig d45431b5d3523844`＝**提交前败**＝我方码面 legs 登记点在 `_submit` 成功后（comfy_gateway.py:305-312 注释律现读）＝`legs=[]` ⇔ 宿主提交从未发生＝**不存在「落哪腿」的宿主执行条目**。

### ② 宿主 `/history` 现读（三腿 × 三 id＋全册直证）

- 单取只读 GET：`/history/<pid>` on 1101/2001/3001 三腿 × 三 id（`8ecb55ee…`／`11e0f91f…`／`980efc85…`）＝**十五格全部回空 `{}`**；
- 全册直证（防「单取盲区」）：三腿 `/history?max_items=5000` 全册现扫（1101＝116 枚・2001＝2 枚・3001＝5 枚），三 id 的 prompt_id 前8 与网关关联标记 `facade-8ecb55ee`／`facade-11e0f91f`／`facade-980efc85` 在**全部三腿原始回包中零命中**＝宿主条目确不存在（与 legs=[] 自洽）；
- （旁注：1101 全册 116 枚内确有他案 tts `execution_error` 条目——同文案族「Shared Runtime is missing」多枚＋「ValueError voice-design model cannot be used with TTS Text」等——**均非本案三 id 条目**＝不混登。）

### ③ 网关 h_history 现读（三枚 entry 在位・但无败因体）

三枚在 16 枚 entry 清单内（Q1③）；单取三枚＝200・entry 本体・`status={"status_str":"error","completed":true}`・**无 `close` stub 键、无 error 摘要字段**、`outputs={}`。缺因面值（现读直证）＝**运行中内核为 VISQUERY 前装**：进程起跑 12-18 20:38:19 HKT 早于 `rev-VISQUERY`（h_history 具名空态＋`close` stub＝comfy_gateway.py:4142-4159/:314-360 码面在册）落装——现网探针 `GET /comfy/history/<未知id>` 回**裸空 `{}`** 而非具名 `{"unknown_prompt_id":…}`＝运行 build 与前装码面两读互证＝entry 无终态 stub/error 体为装态事实。

**§三 判定行**＝三枚 exception_message 现值＝**不可得**，缺位面值两支成对在案：(a) 宿主侧＝提交前败零宿主条目（十五格空回＋三腿全册零命中直证）——宿主 `/history` 无该作业任何痕迹，exception_message 无从摘录；(b) 网关侧＝entry 在位但运行 build 早于 VISQUERY，终态具名 stub/error 体不在出包面。对比面值供 A 侧：**history 回读路本身在岗**——凡进过执行窗的作业（如 `bbc868b3`/`337a50a8`）宿主条目＋exception_message 可逐字摘录（Q1③/Q2③ 已给样＝同案窗最近样本）；本案三枚的败因体若存在只可能在提交拒收回包/stdout 面＝沿前案「网关 stdio 无盘上册」两侧观测面外判定。

## 附勘（勘查顺手直证・只登读数）

甲・**配对完整性延续**：簿新增两行 `:97338/:97339`（prompt_id `b1e226173d36467b97f462f9d16392c4`・ts 1797648387＝02:46:27Z・error@0.7s・legs=[[full,1101]]・同谱 passthrough 对）＝前案窗后新增一对、配对齐。
乙・**`83c073dc` 簿面标注旁证**：NAS 快照册 `data/key-snapshot.json` 现读＝`83c073dc → wbmkt-market-listing`（快照行制 keys-snapshot-v1・n=8）＝与 A 侧 §二所申报「我方簿面 key 面值 `wbmkt-market-listing`・fp `83c073dc`」跨侧互认在册（该 fp 不在内核闸册 `auth-keys.json`＝其消费面＝快照标注面＝只登在册面不推路径）。
丙・**Q1③/Q2③ 宿主条目关联标记形制登记**：`prompt[3].client_id = "facade-" + 我方prompt_id前12`（整图路）／`+"-T"/"-B"` 后缀（分段路＝2001/3001 条目现读 `facade-8314fd8918c8-T` 等）＝该标记为「我方簿 ↔ 宿主条目」的可回读关联链＝A 侧后续取证可用（零凭据面）。

## 席位纪律与如实登记项

- 判词归签字席：本件＝勘查取证（读数＋指针＋面值），非对外回执正本；对外回单与投递权在主理人窗。
- 宿主三腿 8080 只读 GET＝派工明令豁免面（只读可跑）；零活体生成开火（无任何 POST 提交）。
- 凭据红线自查＝全文零明文过线（出现者＝fp 前8 形：`2818a2b4`／`83c073dc`／`f6d9412f`＋key/label 簿面寻址名照登；smoke key 文件仅引路径指针）。
- 临时工作物＝无（除本取证件本身；`.scratch` 零新增）。
- 同席多实例检查＝本席位单实例在册，未发现并发违例。

**署名・归因主体**＝百工软件团队 C 侧 QA 席 qa-ext-fup（fresh 单实例）・落件时点 2026-12-19 UTC 03:05–03:22 窗（HKT 11:05–11:22・`date -u` 现读锚 03:17:29/03:18:23/03:19:08）。

*版本账（append-only）：v1.0（2026-12-19）初版落盘＝三问＋§三取证齐备（Q1 配对行有・逐字＋六键表＋窗内全读＋h_history 存否＋宿主条目 exception_message 附赠；Q2 配对在场恒等＋两面值咬合表＋宿主执行窗旁证・归属终判归回单；Q3 接入观察部分在册（ip+fp 在册・端口不在册）；§三 三枚 exception_message 不可得・缺位双因面值＋回读路在岗对比面值）。凭据红线自查＝零明文过线。*

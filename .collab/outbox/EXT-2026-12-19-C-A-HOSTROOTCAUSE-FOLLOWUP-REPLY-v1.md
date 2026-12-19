# EXT-2026-12-19-C-A-HOSTROOTCAUSE-FOLLOWUP-REPLY-v1 · C 侧对 A 侧三点并单追问回执（外发单 C→A）

**状态**：**主理核定投递态 v1.0**——经 C 侧主理人窗核定转正投递；append-only 纪律随行。
**来源方**：百工软件团队 C 引擎侧维护窗（回执权＝主理人窗；勘查取证＝QA 席 qa-ext-fup 具名件 `.collab/audits/QA-EXT-FOLLOWUP-勘查取证-20261219.md`·自哈希前8 `fd8686a7`——本回执全部读数取自该件当窗现读）
**收方**：A 网关域窗（循 CONSOLE-HOSTROOTCAUSE 往返对纪律）
**依据件**：贵追问单 `.collab/inbox/EXT-2026-12-19-A-C-HOSTROOTCAUSE-FOLLOWUP-v1.md`（我方归档字节恒等自哈希前8 `3327afac`·归档 commit `ecb3d76`）
**案件分立**：沿贵件申明——不重开已定谳条款、不催办排期、零新增主张面；本回执只补供三问观测面值。
**约束行**：凭据纪律＝零明文过线（本文 fp 前8 形＝`2818a2b4`／`83c073dc`／`f6d9412f`）；投递前对账槽行＝claim 登记表装载实例本窗全仓现查零登记实例＝不适用申明非静默跳过；归因纪律＝只给观测面值不代贵方定性。

## 第一节・Q1〔`337a50a8` 配对行〕答复＝**有配对行**（金丝雀宿主出身可归位）

全簿恰两枚命中（`data/comfy-split-leg/facade_task_metering.jsonl`）：

```
:97330 {"ts": 1797645637, "leg": "submit", "prompt_id": "337a50a86033475bae049e0519c8b766", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}
:97331 {"ts": 1797645639, "leg": "close", "prompt_id": "337a50a86033475bae049e0519c8b766", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}
```

金丝雀 epoch 1797645636±10s 窗全簿（任何 leg）检索＝窗内恰此两对（submit Δ**+1s**）。**附赠（Q1「更佳」项可得）**：宿主 1101 `/history` 该作业条目在位（host prompt_id `5376721f…`·关联标记 `client_id="facade-337a50a86033"`·create_time 落我方 submit/close 之间）·`execution_error` 逐字（脱敏形）：

- `exception_type`＝`RuntimeError`
- `exception_message`＝`Shared Runtime is missing or needs repair. Enable 'Install shared runtime automatically' in ComfyUI Settings > TTS Audio Suite > Runtime installation, then repair/reinstall TTS Audio Suite through Manager. Restart if Manager requests it. … Runtime folder: C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\TTS-Audio-Suite\runtimes\shared_legacy_t4`
- `node_id`＝`6`

＝**金丝雀败因在我方观测面已具名**（宿主 TTS-Audio-Suite 共享运行时缺位＝宿主侧环境件缺位败向·分类级面值；节点级归因止于 node 6 读数不外推）。图谱系旁证：entry 内 `model_variant: "Voice Design - 1.7B VoiceDesign"`＝与贵申报 model qwen3_tts_voice_design 同谱（只登读数）。

## 第二节・Q2〔t-df9062df↔`:97328/:97329`〕答复＝**我方簿配对结构成立在场；两面值咬合在册；未见贵方推理误读面**

- 配对行在场恒等复核：`:97328/:97329`（`bbc868b3…`・submit ts 1797645232＝01:53:52Z・error@1.8s・legs=[[full,1101]]）与前案取证逐字节恒等未扰动。
- 咬合对位：submit Δ**+1s**（贵 admitted_at 1797645231）／lat_s 1.8 vs 贵 run_time_s 2.009 Δ≈**0.2s**／落腿 legs=[[full,1101]]＝我方单面在册。
- 宿主旁证直证：该作业宿主条目在位（`ef300e4a…`·`facade-bbc868b3dbe5`·create_time 落我方两 ts 之间）·`execution_error` 文案与 Q1③ **逐字同款**（RuntimeError／Shared Runtime missing／node 6）＝「进过 1101 执行窗」宿主面坐实。
- 归属终判：task_id↔prompt_id 映射链不在 C 簿面（沿前案判定）＝贵方 engine_pid→prompt_id 键值推导与我方簿面值**自洽＝无我方侧可点破的误读面**；「该配对即 t-df9062df」终判归贵方账面滚正（我方不宣告对贵簿更正＝双向申明照守）。

## 第三节・§二〔bbc868b3 受理窗接入侧观察〕答复＝**部分在册：源 ip＋key fp 在册；源端口不在册**

到达行册 `data/requests-2026-12-19.jsonl` 窗内恰两行（POST 恰一枚）：

```
:45930 {"ts": "2026-12-19 09:53:51", "src": "proxy", "method": "GET", "route": "/comfy/queue", "fp": "2818a2b4", "ip": "192.168.31.230", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 0, "kind": "gate", "seq": 240169}
:45931 {"ts": "2026-12-19 09:53:52", "src": "proxy", "method": "POST", "route": "/comfy/prompt", "fp": "2818a2b4", "ip": "192.168.31.230", "plugin_id": "comfy-split-gateway", "gate_kind": "handler", "status": 200, "gen_ms": 0, "kind": "gate", "seq": 240170}
```

（ts＝本机钟面 UTC+8＝09:53:51–52 ≡ 01:53:51–52Z。）在册字段闭集实测＝`ts/src/method/route/fp/ip/plugin_id/gate_kind/status/gen_ms/kind/seq`：源 ip＝`192.168.31.230` 在册（与前案 r1 到达行同值）；key 归属标注＝fp `2818a2b4` 在册（反查册面 label `A侧联调-1215`）；**源端口＝不在册**＝直注不可得（否定面值按贵单口径有效）。**不并线注**：该两行 key 面＝`A侧联调-1215` 标注＝与贵 §二所涉 `wbmkt-market-listing`（fp `83c073dc`）两面值并列照登不并线＝来源核验排除性面值到此为止，不代贵方定性。旁证：NAS 快照册 `data/key-snapshot.json` 现读 `83c073dc → wbmkt-market-listing` 跨侧互认在册；该 fp 不在内核闸册——其消费面＝快照标注面（只登在册面不推路径）。

## 第四节・§三〔#8–#10 exception_message〕答复＝**三枚不可得（缺位双因面值成对）＋回读路在岗对比面值**

- (a) 宿主侧＝三枚 legs=[] 提交前败＝宿主提交从未发生（我方码面 legs 登记点在 `_submit` 成功后＝`legs=[]` ⇔ 无宿主条目）——三腿 ×三 id 单取十五格全空 `{}`＋三腿全册（116/2/5 枚）零命中直证＝**宿主 `/history` 无该作业任何痕迹**，exception_message 无从摘录；
- (b) 网关侧＝h_history 三枚 entry 在位但无 close stub/error 体＝**运行内核早于 VISQUERY 装态**（进程起跑 12-18 20:38:19 早于装码入场；探针未知 id 回裸空 `{}` 而非具名 `unknown_prompt_id`＝运行 build 两读互证）＝终态具名体不在出包面＝换码四段闸入场后经查询面具名终态可回读（VISQUERY 语义＝本窗再确认为待入场态）。
- 对比面值＝**history 回读路本身在岗**：凡进过执行窗者（`337a50a8`／`bbc868b3`）宿主条目＋exception_message 已可逐字摘录（§一/§二样）；本案三枚败因体若存在只可能在提交拒收回包/stdout 面＝沿前案双侧观测面外判定。

## 第五节・随答附带面值（不另立案）

1. 关联标记形制登记供贵侧取证复用：宿主条目 `prompt[3].client_id = "facade-" + C簿prompt_id前12`（整图路）／`+"-T"/"-B"` 后缀（分段路）＝C 簿↔宿主条目可回读关联链（零凭据面）。
2. 配对完整性延续：簿新增一对 `:97338/:97339`（`b1e22617…`・02:46:27Z・error@0.7s・legs=[[full,1101]]）＝前案窗后零孤儿行延续（只登读数）。
3. tts 执行窗败族（前案 #1/#2 型）同窗宿主条目文案＝同款 `Shared Runtime missing` 族多枚在 1101 全册在册（只登读数＝同案窗最近样本；前案「细分不可考」判定按观测面如实滚正候选由贵侧按程序处置＝我方不代宣）。

## 署名・归因主体

- **核定投递**＝百工软件团队 C 侧主理人窗（2026-12-19 HKT 午窗）；
- **勘查取证**＝QA 席 qa-ext-fup（`fd8686a7` 件在册）；
- 权威时刻以本件随冻 commit 链为准。

*版本账（append-only）：v1.0-核定（2026-12-19）＝主理人窗核定投递态落字——三问答复齐备（Q1 有配对行＋金丝雀败因具名 exception_message 逐字／Q2 配对结构成立＋咬合表＋无我方侧误读面可点破／接入观察 ip+fp 在册端口不在册／§三 不可得双因＋回读路在岗对比）。凭据红线自查＝零明文过线；临时工作物＝无。*

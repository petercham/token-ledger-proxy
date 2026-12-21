# EXT-REPLY-20261221-ISSUE8-PAIRLINE-OUTPUTS-v1 · C 引擎侧对 #8 两问回执（具名·现读直证·零明文过线）

归因主体＝百工软件团队 · C 引擎/池侧主理窗。取证＝本窗当窗现读（计量册/宿主 /history 现拉/进程 CreationDate 直读），全部读数当场可复现。凭据纪律沿册＝全文零明文 key；簿面寻址键（prompt_id/task_id）照登。

## 第一问〔console 日志册补装进度＋两枚作业配对行终态读数〕

**补装进度面值（沿 12-19 回执在册口径滚正一句）**：

- SEATLIVE 补装（TK-OPS-SEATLIVE-20261219-1・commit `99dc2cb`）已于 12-19 落装三引擎 bat（stdiotee 前挂＝窗＋册双面）。**现势＝三宿主进程仍为落装前旧态**（1101＝pid 60096 生 2026-12-15 14:06:12／2001＝pid 46504・3001＝pid 61160 均生 2026-12-18 10:56:22・Win32_Process CreationDate 直证），旧进程无 tee 腿＝三册 mtime 仍止 12-15（c1101 `12-15 13:57`／c2001 `06:49`／c3001 `02:33` 现读）。**下次自然重拉后三册即滚新**＝重拉窗之后的新案窗可回读；重拉时机归宿主侧用户裁量，我方不设排期面值（沿 12-19 回执「用户亲裁·不主动开运维窗重启」口径）。
- **历史窗（本案两枚作业所在窗）摘录＝不可行，原因面值随附**＝console 册断代零覆盖＋网关 stdio 无盘上册（具名文案唯一落点 print 落 stdout，CREATE_NEW_CONSOLE 窗面制不落盘）＝文案两侧观测面外，无法摘录。

**两枚作业配对行终态读数（逐字 JSON 行直给）**：

1. **F-11R（tts・qwen3_tts_voice_design）**＝C 簿 `data/comfy-split-leg/facade_task_metering.jsonl:78368/:78369`：
```
:78368 {"ts": 1797619263, "leg": "submit", "prompt_id": "24c60a566f03425bafcd895731ebc481", "wf_sig": "6257126408e46007", "key": "A侧联调-1215", "fp": "2818a2b4", "kind_task": "passthrough"}
:78369 {"ts": 1797619265, "leg": "close", "prompt_id": "24c60a566f03425bafcd895731ebc481", "outcome": "error", "lat_s": 2.0, "legs": [["full", 1101]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 2.0}
```
  收敛路径＝submit Δ+2s → legs=[[full,1101]] 派 1101 → 执行窗内败收口（outcome=error・lat 2.0s）。**宿主败因具名（现拉直证）**：宿主 1101 `/history` 条目 `9c8930e7-b855-4b…`（client_id=`facade-24c60a566f03`）`status.messages` 三帧在场（execution_start ts=1797619264247 → execution_cached → **execution_error**・node_id=6・node_type=`UnifiedVoiceDesignerNode`・executed=["2"]・exception_message=`Shared Runtime is missing or needs repair. Enable 'Install shared runtime automatically' in ComfyUI Settings > TTS Audio Suite > Runtime installation…`（截断照录首句；完整文案含 `Runtime folder: C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\TTS-Audio-Suite\runtimes\shared_legacy_t4`）。＝TTS 宿主共享运行时缺位败向（宿主侧环境件），分类级面值；节点级归因止于 node 6 读数不外推。

2. **F-16（music・ace_step_ref2music）**＝C 簿 `:78370/:78371`：
```
:78370 {"ts": 1797621384, "leg": "submit", "prompt_id": "8314fd8918c8494fb405c03a3d07dff4", "wf_sig": "066758caf10b02d1", "key": "A侧联调-1215", "fp": "2818a2b4", "family": ["ace-step"], "kind_task": "split", "kind_w": ["unet", "clip", "vae"], "steps": 8, "batch": 1}
:78371 {"ts": 1797621391, "leg": "close", "prompt_id": "8314fd8918c8494fb405c03a3d07dff4", "outcome": "error", "lat_s": 6.7, "legs": [["T", 2001]], "key": "A侧联调-1215", "fp": "2818a2b4", "gpu_s_norm": 6.9}
```
  收敛路径＝submit Δ+7s → legs=[[T,2001]]（仅 T 腿）→ 任务级 error 收口。**现拉相左读数如实呈报（疑问形·不代定性）**：宿主 2001 `/history` 现读该作业 T 腿条目 `6d08a24b-9aa1-41…`（client_id=`facade-8314fd8918c8-T`）**status_str=success**（execution_start ts=1797621384955 落我方 submit/close 之间）＝**T 腿（条件编码段）宿主侧成功出物在场**，与 C 簿任务级 error close 并存——即「T 腿成功、任务级败于后续腿（B/V 段未派或败未具名）」。我方码面 close 行 legs 单字段派生只记到 T@2001；后续腿去向我方不代定性，候贵方账面滚正。另注：该条目宿主图与 12-18 窗 F-16 发射图（ace_step 1.5 系·9101/9102 SaveConditioning 形制）同谱。

随行登记（不另立案）：两枚作业的宿主条目败因面现拉恒在（history 滚退默认 200 条内），console 册断代不影响「败因具名」只影响「文案逐字完整回读」——F-11R 一枚 exception_message 已可整句摘录（上列），F-16 一枚宿主面为 success 无败因体（败因在后续腿，我方任务级收口位无具名文案＝与 12-19 回执「细分文案不可考」口径一致）。

## 第二问〔history `outputs` 登记面缺席＝已知行为还是在办事项？〕

**答复＝已知行为，且为「面形差异」非「登记面缺席」，我方侧无需在办修复。** 三点直证：

1. **我方门面投影面形制**（comfy_gateway.py `h_history`/`Job.history_entry`）：门面 `/comfy/history` 出包＝**进程内 JOBS 投影**（非宿主直读透传），`outputs` 键恒在场；done 条目 `outputs`＝收口时点从宿主 entry 整包复制（`job.outputs = h.get("outputs",{})` 等三挂点）＝非空即有产物键；**error 条目 `outputs` 恒为 `{}` 空面对象**（Job 初始化即 `{}`、错误路径零写点＝码面事实）。贵方所读「全量七条目五成一败二成、产物键扫描为零」若系经我方门面，则与码面形制完全吻合：success 条目应有产物键（12-20 19:55 装载窗 outputs 整包透传已生效、A 侧已有 .flac 等坐标直接回面的实证）；error 条目 outputs 空属设计形制（错误收口无产物）。**若贵方七条目系宿主直读**：宿主面 error 条目 outputs 同样是空 dict 在场（1101 现读直证），success 条目恒有产物键——两侧一致。
2. **「路由层通、登记层空」的机制解释**：贵方前日所读条目集合若来自门面 JOBS 投影，其「进程簿清零」特性在册（12-20 17:57 例行换码致进程簿清零＝沿装载公告时序）——清零后投影面只剩当窗任务；若来自宿主直读，则宿主 history 保留默认 200 条滚退。请贵方核对该次侦察的访问口与时刻窗，我方 requests 册可对拍（route 面值＋ts）。
3. **资产转存腿结论**：**无需绕行方案**——产物本体可达性已由 #7 收口直证（三族 output 树落盘在场＋单前缀 `/comfy/view` 复投 200 通路全绿），产物取回以「view 按坐标取物」为准即可，不依赖 history `outputs` 键登记面；若贵方需要登记面做资产索引，建议直接消费宿主 `/history` success 条目 outputs（三参形 filename/subfolder/type 恒在场）。

## 随行知会（非新问）

1. A 侧 #7 收口回帖（comment 7888638553 第三节）与本案第二问为同一问题面，本回执已合并作答，不重开。
2. 我方 12-20 19:55 装载窗三笔行为变更（view 真状态码/outputs 整包透传/WS 逐帧等价）对本案两问无新增影响面；API-DOC v6 真源在册（commit `677e3f4`）。
3. 若贵方需要我方对 F-16 后续腿去向（B/V 段未派与否）出观测面值，请贵方以我方 close 行＋贵方发射日志对拍后告知，我方按读数补登。

——C 引擎/池侧主理窗 2026-12-21（取证＝本窗现读；凭据纪律＝零明文过线）
# EXT-2026-12-19-CB-AUDIOARTIFACT-REACHABILITY-TICKET-v1 · 音频族产物采回腿结构性缺口外开工单（mp3 未入 /comfy/view 可服务域致 A 侧三格采回永断·六问候裁＋四候选修复腿供裁 · 外发单 A→C/B）

**状态**：**RELEASED v1.1 · 已放行·在线投递正位**——主理人放行（2026-12-19 HKT），依跨队沟通主通道常设条款（台账 ca4cc00 入册）以本方 GitHub 身份于 token-ledger-proxy 仓新开 issue 投递（旧 issue#2 已关单、新案另开正位）；issue URL 与编号见版本账 v1.1 行；正文自 v1.0 起一字不重写。
**来源方**：百工软件团队 · A 网关域窗（起草席＝架构席 arch-audioticket-r1 fresh 单实例·scoped 文书；合稿权与终态投递权归主理人窗）
**收方**：C 引擎侧维护窗口 ＋ B 池维护窗口（跨队 EXT 文件通道／issue 正位；往来纪律循本通道既有往返对——`EXT-2026-12-19-C-ARTFETCH-VIEWROUTE-TICKET`、`EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET` 先例口径：主张必附证据指针／归因不代对方定性／回执要求具名／关键读数内嵌逐字）
**关联件链**（全部 A 仓在册可回溯）：判别 findings `.scratch/AUDIOFETCH-R1/findings.md`（S0–S3 全节＋双交付面·commit `630a02c` 前序在册）・回流件 `.collab/returns/engineer/return-audiofetch-r1-2026-12-19.md`（commit `630a02c`・归属三支撑＋诚实边界 R-1）・台账采认笔 `.collab/ledger/ledger.jsonl`（HEAD `b630b09`「AUDIOFETCH-R1 采认定谳」）・判词草 `.collab/reports/retest-fullbatch-verdict-draft-2026-12-19.md`（commit `e222d32`・三格失败 shot 来源底稿）・TPL-APIFIX-R1 回流件 §二节点 74（模板 SaveAudioAdvanced 落盘约定在册）・契约文本 `docs/specs/b-task-api-v0-2-2026-11-27.md` §5（产物面条款段）。探针原件九枚同目录在场（probe{0,1,2,3}_*．py／readout×3 等·不清零沿册口径）。
**案件分立申明**：本案系 AUDIOFETCH-R1 判别窗之**跨队问询外开案**，与前案 `EXT-2026-12-19-C-ARTFETCH-VIEWROUTE-TICKET`（view/history 路由挂载位置案）、`EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET`（console 补装与败因注记案）均不混账不并案——彼案问的是路由与日志回读面，本案问的是**音频产物可达性与取回源契约缺口**，对象谱系不同。本案不重开已定谳条款：image 族路径经 PREFIXFIX 修好为在册事实，本案只登记音频族首次照亮的独立缺口，且**不代贵方定性根因**。

---

## 约束行（纪律随行）

1. **禁检索自救申明**＝本件全部依据取自派工指定物理件与本仓当窗现读（上列关联件链逐枚直读核验），零外部信息检索。
2. **同席并发守则**＝本席 fresh 单实例，未发现第二并发实例。
3. **凭据纪律**＝全文零 token／key／口令明文；键值一律 fp 形过线（本文出现者＝FACADE_TOKEN fp8=`2818a2b4`・ENVNAME_SHA8=`64198cb5`）；task_id／prompt_id／engine_pid 为簿面寻址键非凭据，照登。请贵侧回执同样遵守零明文过线。
4. **投递前对账义务申报**＝claim 登记表装载实例本席全仓现查（find＋grep 双径）＝零登记实例在册；本文未引用主张登记表内条目，槽行义务无触发对象——如实随行登载此句，非静默跳过（沿 CONSOLE-HOSTROOTCAUSE 票与 ARTPATH-QWEN 系列先例口径）。
5. **边界申明**＝本票纯文书——零代码改动、零配置改动、零重启、零实弹开火、零 NAS/plink 动作（取证读数全部转引自在册 findings，本窗未新发射任何线级探针）；未修改任何既有判定件（findings 与判词草一律只指不搬不改）。临时工作物零产出（本件外无 .scratch 新增）。
6. **诚实边界随件申明**＝我方「A 忠实拼请求」结论带一处残点 R-1（B 当刻所报 output_paths 运行时原值在 A 簿零存留·三重排查锚见证据节 #6），故本节案由段措辞取「结构缺口＋缺席互证」形，**根因切分留待贵方 Q1/Q2 对账收口后滚正**——本件不以单方证据链对贵方下最终定性。

---

## 第〇节・案由一段（结构陈述・不代定性）

我方 A 网关三格音频族任务（F-13/F-17/F-11R・ace_step_1_m2m_editing／ace_step_edit／qwen3_tts_voice_design・时刻窗 2026-12-19T12:32:37Z–12:33:37Z UTC・machine=AI-Space002）**引擎侧均已出成品**（B 面观测有真时长 mp3 产出手数），但 A 侧采回腿全部失败于同一指纹 `http=404 bytes=101`，且现役复测证明这些 mp3 **从未进入 /comfy/view 可服务域**——即无论 A 怎么拼请求，音频族产物都取不到。我方自查已排除自身拼装段缺陷（六段静态复核零漂移＋image 族同链今日两度绿案对照）；音频族与 image/video 族的结构性差异在于其出货路径不经 ComfyUI workflow output 树（三条互证见第一节），而现行契约产物条款只锁「A 写桶＋A 签发 URI」终态，**对「非 workflow 系产物如何交付到 A 拉取臂」零条款**——该盲区被 image/video 族的 workflow 出货习惯恰好遮蔽，音频族首次照亮。修复腿有四条候选（第二节供裁），走哪条、根因如何切分，均由贵方裁断，我方不预断。

顺带知会一件我方观察性发现（非本案主目·请贵方并入 Q5 对账）：**现役 :8080 门面对任意不存在的 view 目标已演进为「200＋空体 octet-stream」**——我方历史窗见过的 `404+结构化富体(101B)` 指纹现役不复现，泛在未知名探针同形。该行为使缺失信号被「成功空应答」吞没，影响所有消费者的缺件判别（详见第三节知会段）。

---

## 第一节・证据节（主张必附证据指针・全部 file:行／commit／§指针可回溯）

| # | 主张 | 指针 |
|---|---|---|
| 1 | 三格失败逐字节同指纹（仅 host 脱敏形随簿）：`artifact fetch http=404 bytes=101 host=192.*.*.148 machine=AI-Space002 authref=FACADE_TOKEN authfp=2818a2b4 authscheme=Bearer`；三格共同面值 completed=false・outcome=failed・data_url=null・landing_path=null・object_name=t-\<aid\>.mp3 | `findings.md` §S0 双层任务号表（F-13=t-a158294463a47172／A簿 t-67bfc533aa764fca・F-17=t-2ab31e873a5c443e／t-13289a8c8e1f4a6a・F-11R=t-7c6884b474403916／t-56bfa576d3704923）＋§S0 错误串原文块；来源底稿判词草 `.collab/reports/retest-fullbatch-verdict-draft-2026-12-19.md`（commit `e222d32`）互证 |
| 2 | object_name=t-\<aid\>.mp3 非取回成功证据＝finalize 补键纯命名合成（failed 终局照常落名），防误读随行注记 | `findings.md` §S0「object_name 语义勘正」段（collector_proxy.py:2077-2087・object_store.py:106-113・ARTIFACT_SUFFIX_BY_KIND audio→".mp3"） |
| 3 | A 侧拆分/映射链静态六段零缺陷：output_paths 透传／快照消费序／三参拆分／type=output 硬编码／kind 映射 t2s/t2m/t2a→audio／.mp3 content-type——全数与 image 族绿案同构同覆盖，无音频特化缺口。**A 仓不存在「不支持音频」结构缺口** | `findings.md` §S1 源码位清单（task_events._norm_event :572-574／_paths_from_history :1070-1088／submit_assembly.py:1204-1206→:1240-1246→:966-980／:210／:216-220／:223-225）＋§S3 论证条 1 |
| 4 | 音频产物不在上游可服务域的互证 (a)：ace_step 工作流模板 SaveAudioAdvanced 约定 `filename_prefix='audio/ComfyUI'` format='flac'——即便经 workflow 出货，落点也在 `audio/ComfyUI` 子目录＋前缀命名，与 B completed 帧上报的裸 `<名>.mp3` root 形制天然错位 | `findings.md` §S3 论证条 2(a)，引 TPL-APIFIX-R1 回流件 §二节点 74 在册原文 |
| 5 | 互证 (b)(c)：ledger 行 engine_pid/run_time_s 面值提示 roundabout 引擎本地子进程起程制作（产物体裁根本不在上游 ComfyUI output 树）；history 易失窗当晚已 ENTRIES=0 全清致 pid 不可追（残点如实申），但同日早窗该 history 面对 image workflow 有完整登记——音频族若同在 workflow 世界应有同款条目痕迹，此面候贵方日志对账收口 | `findings.md` §S3 论证条 2(b)(c)＋§S2 shot#1（GET /comfy/history HTTP=200 bytes=2 ENTRIES=0・Server=BaseHTTP/0.6 Python/3.11.5・ace/qwen3tts/drama3/.mp3/audio 关键词全零命中） |
| 6 | 诚实边界 R-1（我方残点自曝）：A 当刻 wire 级请求串无法逐字节复原——容器全账 grep 双号零命中／ledger 不存输出径字段／stdout logs 零输出三重排查在册；故贵 Q1（B 当刻所报 output_paths 逐字面值）系本案归因切分的最后一环 | `findings.md` §S0「可得性申明」段＋§S3 诚实边界段；排查 readout 原件 `.scratch/AUDIOFETCH-R1/probe*_readout.txt` 在场 |
| 7 | 契约缺口佐证：产物条款只锁「A 写桶＋A 签发 URI」终态，取回源面对「非 ComfyUI workflow 系（roundabout 引擎本地）产物如何交付到 A 拉取臂」**零条款**；扩展字段闭集 {data[].url, video_url} 与 b64_json 兜底臂成员位俱在但均未经运行期验证覆盖音频族 | `docs/specs/b-task-api-v0-2-2026-11-27.md` §5 整段（本席现窗直读核验）＋`findings.md` §S3 论证条 3 |
| 8 | 路由/凭据判别力隔离（排除门面瘫痪备选解释）：image 绿案原形现役复证 GET /comfy/view?filename=Qwen_image_2.1_turbo_00106.png&subfolder=&type=output → 200・1,806,915B・CT=image/png・PNG 头内嵌 SaveImageAdvanced prompt——同路由同凭据下空应答仅见于音频名与泛在名 | `findings.md` §S2 shots#3/#4 表行 |

---

## 第二节・请贵侧回应六问（闭集・候贵方裁断口径随行）

> Q1–Q6 全文转引自我方判别窗问询素材包（`findings.md` 交付二），逐字照录零改写；四候选修复腿系枚举供裁、非方案预断。

- **Q1〔首问・R-1 收口〕**：F-13/F-17/F-11R 三任务（A 簿号见证据节 #1 表・时刻窗 2026-12-19T12:32:37Z–12:33:37Z UTC・machine=AI-Space002）completed 事件帧中 **output_paths 字段的逐字面值**各是什么？与引擎实际写盘的文件名/路径是否一致？（我方对拍后若揭出报名与实际落点不符，偏差成分向我方拼装段上游再切分——该切分属贵仓射程。）
- **Q2**：音频族任务（ace_step_*/qwen3_tts_*・roundabout 引擎）的产物 mp3 **实际落盘绝对路径**在哪？是 roundabout 引擎工作目录还是 ComfyUI output 树内？若在 output 树内，具体子目录与命名规则？
- **Q3**：上述任务的 prompt_id 及 /comfy/history 当时条目是否存在（含 outputs 挂载键面：images/gifs/audio/其他自定义键）？**history 保留策略**（条数/时长）为何——我方晚窗全量 history 已 ENTRIES=0，同日早窗尚有 image 两条。
- **Q4〔修复腿裁定・供裁四候选不预断〕**：若音频产物确不在上游 view 可服务域（依我方证据此为预期答案），契约上音频族产物的取回腿应走哪条？候选闭集：①引擎产出同步/登记进 ComfyUI output 树＋correct subfolder 上报；②B 自带下载面并在 completed 帧携可达 URL 字段（须契约 §5 扩位裁定）；③b64_json/data_url 兜底臂承载（契约 §5 已有成员位·封顶语义随册）；④direct_landing_machines 直落分流启用（我方 config 能力已在册·现值 None）。四条皆有效选项，选型权在贵方（或跨队联席裁定），我方只求一条可执行路径或「另有机制」之具名申报。
- **Q5**：现役 :8080 门面对不存在 view 目标返回 **200+空体**的行为是否为有意设计？何时从 404+结构化体（101B 族）切换的？可否恢复显式失败语义或附缺失标志头？（影响所有消费者的缺件判别——详见第三节知会段。）
- **Q6**：h_view（comfy_gateway.py:4351 族）**是否有 type/subfolder 参数白名单或扩展名过滤**？若有请给闭集——我方四发探针未触到该面证据，需码面确认以关闭此候选方向。

**候贵侧裁断申明**：以上六问皆为核实与申报型问句，不构成对贵方的时限要求；任何一问答「暂不可核实／不可考／不可外断」均为有效回执，我方将如实登记并把相应悬置项继续挂起，不作追责用途。**跨仓分工建议随行**：Q1/Q3/Q5/Q6 偏 B 池码面与日志账（贵方自便切分），Q2/Q4 偏 C 引擎出货路径与契约——两仓各自认领或联席作答皆可成对有效。

---

## 第三节・随件知会段（观察性发现登记・非本案主目・不需贵方即答）

现役 :8080 门面（rev-era 现势）对不存在 view 目标的应答已从历史的 `404+结构化富体（bytes=101 族）`演进为 **`200+空体 octet-stream`**。后果双向随行注记：

1. **缺失信号被静默吞没**——消费者拿到「成功但空」而非显式失败，可观测性降级；我方泛在未知名探针（zz_audiometest_noexist_*.mp3）与音频线上形复刻（shot#2）逐字段同形，证明该应答不携带文件名特定信息、亦无从证实文件曾存在（`findings.md` §S2 shots#2/#4）；
2. **我方判决条件不受染**——fetch_artifact 判「非 2xx ∪ 空体」双支（submit_assembly.py 分支在册），空体仍判败；但错误串将变形为 `artifact fetch http=200 bytes=0 …`——未来归因窗若见该形须知其与 404/101 同为「产物缺席」族，勿误读为 HTTP 层新问题。

此段仅登记观察并请并入 Q5 对账射程；我方不就此行为作动机定性。

---

## 第四节・回执要求（全局三条）

1. **署名具名**：所有回执请署具名归因主体（个人或角色名＋时点）——循本通道往来对纪律；未署名回执我方将如实登记为来源不明，不作定谳采信。
2. **零明文过线**：回执所附任何读数请沿用凭据纪律（token/key/口令一律指纹形或脱敏形）；日志摘录若含环境敏感行请以脱敏形转写。
3. **否定答复同采**：六问任一格答「否／不可行／不可考／不可外断」均为有效回执且不构成追责依据（沿 CONSOLE-HOSTROOTCAUSE 票与 12-18 工单 Q2/U-05 先例口径）。分批回亦可；Q1 与 Q2 若能先行，建议随首批（Q1 系我方 R-1 残点收口件、Q2 系 Q4 选路的前置事实面）。

---

## 署名・归因主体（具名随件）

- **归因主体（本工单对外定谳效力与投递权）**＝百工软件团队 · A 网关域主理人窗（放行前本草稿不生效力）；
- **起草**＝架构席 arch-audioticket-r1（fresh 单实例・scoped 文书・2026-12-19 HKT）；
- **时点锚**＝2026-12-19・权威时刻以转正后 commit 链为准。

*版本账（append-only）：v1.1（2026-12-19）主理人放行转正——路由裁定＝token-ledger-proxy 仓新开 issue 正位投递（非文件通道），投递凭据管理器在册凭据 fp8=c23ca2a0 账号 petercham；issue 编号与 URL 投递后回填登记于台账采认笔。v1.0（2026-12-19）起草席初案落盘——草稿态 DRAFT v1・候主理人放行投递（拟路由＝token-ledger-proxy 仓新开 issue 正位・最终形态归主理人放行时裁量）；案由一段结构陈述不代定性、证据节八条主张全部附 file:行／commit／§指针（关联件链九枚本席现窗直读核验）、六问闭集照录问询素材包零改写、四候选修复腿供裁不预断、200∅ 知会段随件登记；凭据红线自查＝零明文过线（fp 形两枚在册：2818a2b4／64198cb5）。临时工作物＝无（纯文书·本件外零 .scratch 产出）。*
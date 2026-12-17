# TK-FEAT-PROVISION-20261217-1 · 配供薄票：网关注册表四权重条目代拟（P1 阻断解供·候用户终审闸在前）

状态：**draft**（架构席开票·用户裁 P-8 授权笔在册＝条目内容本团队代拟＋用户终审后随热改窗注入·批准笔前实例侧真面零写入＝本票窗只落 draft 桶＋.scratch 取证族）

## 票头（登记区）

- 票 ID：`TK-FEAT-PROVISION-20261217-1`
- 票型：功能配供薄票（FEAT·条目内容代拟型＝注册表条目内容面归维护方域＝本票产物＝代拟稿＋候终审）
- 起草席位／修票权席位：架构席（fresh 窗开票实例·本票窗零施工）
- 开端读数：ANCHOR＝`be3492a`（起草轮实跑 `git rev-parse --short HEAD`·18:45:31 时点）
- 起票依据＝用户裁 P-8 授权笔（`.collab/decisions/HR-20261217-AUXWIN-ROUTE.md` ① 目＝「维护方自配供 vs 授权本团队开薄票代拟配供条目」择后者·条目内容须维护方口径背书＝终审闸）；实射坐实＝今日日志 `.workbuddy/memory/2026-12-17.md` 尾部 18:0x 节（audio_ace_step_music 原样直投 32s success／video_minimax_h3_t2v 引用归一后 75s success＝P1 阻断根因坐实＝C 网关 registry 配供缺席非工作流不可跑）；工单真源＝EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1 §一 P1＋§二批次①（四权重＝fl2va_pruned_int8／ref2va_pruned_int8／yoloe-26s-seg.pt／ace_step_v1_3.5b）。
- 前置票：母面＝`TK-UNIGW-REGCONSUME-20261217-1`（released·其读腿/闸面即在码面＝本票消费其语义）；同域在途＝`TK-DEFECT-REFWIRE-20261217-1`（正式·放行落定未收口＝p-r2v 条目验收锚两态分段依其状态）。
- 候裁点：**四枚**（J-1 至 J-4·见 §五·均呈裁不自拍）。
- 候处置完成条件：人类闸＝用户终审条目内容→批准笔→注入窗（见 §六 独立段）。
- 止痛归因声明：不适用（本票＝配供缺口补目，非损耗口径命名）。
- 放行登记落位：票面尾段 append（放行归主理人段·本起草席零字段）。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝实例侧注册表文件（models.local.yaml ∪ workflows.local/）经网关读腿装载＋查询面回显＋在册模准入闸判定＝网关进程内消费，无平台外 harness；
  ② 状态持有问＝条目语义全在实例侧注册表文件＝我方零状态镜像沿母票三问②（守卫缓存非镜像）；
  ③ 失效归属问＝条目内容质量（bindings 落点错／描述不实／权重名错）归注册表维护方＝「取到就能用、取不到就拒放」口径＝本票产物候终审即该归层的最直接兑现（用户/维护方终审＝口径里的维护方背书在场）；我方侧只保装载形状闸＋渲染腿具名拒在岗（母票已在码面）。
- 三域归属：包静态层（条目内容＝注册表面数据·非平台层非仓机制层——机制腿＝母票已落仓机制层零动）。
- 威胁实例背书：不适用（非威胁前提立项＝配供缺席已由 18:0x 直证坐实＝实发实例在册非推演）。
- 产品闸状态：豁免直送通道沿 P-8 用户授权笔在册（决策者点名处置＝候裁 P-8 授权笔即产品面判定在场）；产品面变化＝对外可提交名＋四（能力词汇零新增＝text-to-video／reference-to-video／audio-to-audio／image-to-image 全沿在册闭集）。
- 产品符合性确认（票内可测验收条款·槽行五）：关键例子＝
  · GIVEN 注入完成 WHEN 在册模下直投 A 侧归一 t2v 快照 THEN 不再 403 `not_in_registry`（进入受理/执行段）；
  · GIVEN 注入完成 WHEN `POST /comfy/generate` body model=`minimax-h3-p-t2v`（或别名 `h3-p-t2v`）THEN 200 `{prompt_id, node_id}`；
  · GIVEN 注入完成 WHEN 查询面 `/comfy/ports` THEN `registry` 键回显含四新名行（行数 108→120）；
  · GIVEN 注入完成 WHEN model=`minimax-h3-p-r2v` 带参考图语义 THEN 两态（REFWIRE 收口前＝具名拒 `references_unsupplied`／收口后＝200 受理）＝见 G-5。
  真源＝产品席对 REFWIRE 已签口径（`.collab/product/2026-12-17-REFWIRE-产品签-v1.md`）＝「参考图族已支持」在册仍禁语。
- 临时口径登记行＝不适用（票面无临时口径／暂按／权宜类措辞）。
- 到期处置申明＝不适用（无登记行）。
- 回执收口并笔申明＝执行类票候裁零枚自注不适用（本票＝开票窗＋候用户裁四枚在场＝非零枚）；放行归主理人段。
- 收口面粒度自证＝不适用（本票非收口登记族面）。
- 投递前对账槽行＝本票不引用 claim 登记表内主张（主张面全指本仓盘上件＝P-8 判定件＋日志＋QA 判词）＝槽行义务不适用＝如实申报沿前票同判在册。

## 〇、分档判据读数（机械入档）

- 声明闭集文件数＝注入臂写集具名枚数 5（现数：实例侧 models.local.yaml ×1＋workflows.local/ 新模板 ×4）＋本窗写集 1（本票面 draft 落桶）；5 ≤5＝标准档阈值内。
- 入线四词命中读数＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 行为扩张面三触发词命中读数＝「装载语义变化」命中（注册面装载条目集扩容＝新增条目装载）→强制标准档以上；「休眠能力激活」部分命中（在册模准入闸对四权重名的拒放→放行翻转）；判定对象＝本改动生效面（注册面变化非叙述面字面）。
- 入档结论＝**标准档**（≤5 文件＋扩张面命中下限标准档并存取更严＝标准档）＋错判即红条款未触发申明。
- 同尺件攒批枚数账一行＝不适用（单票无攒批）。

## 一、获批登记

- 指令原话逐字：⟦我建议：ComfyUI 插件直接消费 RoundAbout 的注册表，不转存不转义。⟧（`.collab/inbox/HU-20261217-2.md`·00:49）——本票＝该口径的配供侧兑现：补条目仍走不转存不转义（条目落实例侧注册表面＝我方码面零吸收零转存）。
- 裁定与计划依据：`.collab/decisions/HR-20261217-AUXWIN-ROUTE.md` ① 目处置行现读＝「呈用户裁 P-8：维护方自配供 vs 授权本团队开薄票代拟配供条目」＝主理派遣笔在册（用户裁 P-8 授权＝条目内容本团队代拟＋用户终审后随热改窗注入）；工单批次①闭环判据现读＝EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1 §二批次①（「C 面登记回执后，我方复打六格，期望读数＝提交不再 403、进入受理/执行段」）。
- 写集路径清单（注入臂＝批准笔后另窗执行·本窗零写入）：
  W1 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.local.yaml`（段末追加四条目·现算 sha 前 12＝431f194338b1 对钉）
  W2 同目录 `workflows.local/video_minimax_h3_p_t2v.json`（新文件）
  W3 同目录 `workflows.local/video_minimax_h3_p_r2v.json`（新文件）
  W4 同目录 `workflows.local/audio_ace_step_1_m2m_edit.json`（新文件）
  W5 同目录 `workflows.local/utility_yoloe26_segment.json`（新文件）
  W6 `.collab/returns/`（回执件）
  W7（候裁 J-3）本仓随滚 selftest 册＝`tests/selftest_registry_consume.py` 或新册候裁点名
- 段界：本窗职权边界＝开票＋代拟稿＋离线复算取证（.scratch 取证族）＝实例侧真面零写入＝注入臂动作全部在 §六 人类闸之后另窗；条目内容最终归层＝注册表维护方域（终审笔＝背书在场）。

## 二、当轮取证读数（现跑·禁抄旧数）

警示行：本节全部读数＝当轮现跑，下游验收读数各自当轮现跑，本表只作起草态基线对照。

影响面分析必答栏：
- 装载面变化＝models.local.yaml 顶层 `models` 段＋4 条目＝读腿守卫拍（mtime_ns,size）换代→下一读拍装载 36→40 条目；注册面权重集（宽口径提枚）49→52 枚（四枚缺席名全 IN＋device_weights 覆盖拍使 hybrid 非 convrot 名退面 −1＝账目 49＋4−1＝52 自洽）；查询面 registry 键行制 3 实例×36＝108 行→3×40＝120 行；在册模准入闸判定源随之扩容＝四权重名从拒面入放行面。
- 用户会话面变化＝A 侧六格复打（G06/G07 r2/G08/G09/U23/G16）从 403 `not_in_registry` 变进入受理/执行段（批次①闭环判据兑现面）；语义提交路新增四个可提交名＋其别名组；其余会话面零变化。
- 反例枚举＝本改动明确不影响：①在册 36 条目现有名/别名/绑定行为（同名字段零覆写＝追加式；minimax-h3 同名浅合并臂不触发＝四新名全新增名）——判据＝注入前后跑同一 alias_index 对拍在册 36 名逐一恒等（G-6）；②族册 `gateway_weights.yaml` 零触（观察拍源＝非判定源＝母票刀二降格语义在册）；③三台 comfy 实例进程与真表 models.yaml 零触（红线）。

表头固定四行名：

    | 项 | 命令 | 实测读数（当轮现跑） |
    |---|---|---|
    | 时点 | date -Iseconds | 2026-12-17T18:45:31+08:00 |
    | HEAD | git rev-parse --short HEAD | be3492a（与派工预期＝当日链顶·无冲突申明） |
    | index.lock | ls .git/index.lock | NO_INDEX_LOCK |
    | 脏面 | git status --porcelain | tracked 脏面 0 枚；?? 当轮 3 枚照登＝HR-20261217-AUXWIN-ROUTE＋evidence/REGCONSUME-1217＋OPS-1217-EVTCLEAN-1（他案活体群零带入） |

本票特有靶面读数行族（命令→输出成对·取证脚本与输出全文落 `.scratch/TK-FEAT-PROVISION-20261217-1/face-compute-readings.md`）：

    注册面现值复算（读腿形制等价脚本·temp 副本零触真面）
    → models.yaml 条目 12／local 25／合并面 36（同名重叠＝minimax-h3 一枚）＝与 REFWIRE 票「合并面 36」互证
    → 权重面（宽口径并集）49 枚；四枚涉权名现读＝四枚全 MISS（逐格 missing 集合六格每格恰缺一枚＝见取证件 §二）
    权重实体四枚在场坐实（ls -la 现读）
    → diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors 20,970,379,616 B
    → diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors 20,970,379,616 B
    → checkpoints/ace_step_v1_3.5b.safetensors 7,699,743,341 B
    → ultralytics/yoloe-26s-seg.pt 31,072,171 B
    （sha256 未算＝两枚 20.97GB 全量哈希成本不成比例＝以字节数＋目录＋loader 枚举三证代位＝如实登记）
    1101 在岗节点面对账（缓存件 `.scratch/B-Y1-FIXTURE/object_info_1101.json`·缓存时点 2026-12-15 07:06·1826 类·注明：非今日现跑＝两日龄缓存＝节点缺席结论与今日日志 18:0x ④ 目现读互证）
    → CheckpointLoaderSimple.ckpt_name（5 枚）含 ace_step_v1_3.5b ✓；UNETLoader.unet_name（15 枚）含两枚 pruned_int8 ✓；CLIPLoader.clip_name（19 枚）含 nvfp4_awq ✓
    → YOLOE26LoadModel／YOLOE26PromptSegment＝零枚（ABSENT）＝yoloe 条目入册不解执行段缺节点（风险段随宣）
    ace_step_v1_3.5b 定性结论（现读四路·禁猜条款兑现）＝**独立条目·非 ace-step-1.5 族另一 checkpoint 名**
    ①装载节点不同＝1.0 走 CheckpointLoaderSimple（ckpt 一体包）／1.5 族走 UNETLoader（acestep_v1.5_turbo 4.79GB）＋独立 text_encoders（qwen_0.6b/4b_ace15）＋独立 vae（ace_1.5_vae）；
    ②条件节点不同＝TextEncodeAceStepAudio（4 入参）vs TextEncodeAceStepAudio1.5（15 入参）（comfy_extras/nodes_ace.py:58-63 现读）；
    ③conditioning 出参不同＝audio_codes 仅 1.5 族出参（comfy/text_encoders/ace15.py:354 现读＝out["audio_codes"]＝[list]）；1.0 族 options 仅 lyrics_strength；
    ④权重目录两代并存＝checkpoints/ 与 diffusion_models/ 同盘不同族名。
    → 配供面＝追加独立 1.0 族条目＝不改 ace-step-1.5 三条目一字。
    OBS-TSPLIT-1 案型适用性勘正（现读）＝该案型炸因＝SaveConditioning 值型拒 list（nodes_cond.py:158-161 raise）触发值 audio_codes＝仅 1.5 族 TE 产生＝**对在册 ace-step-1.5 三条目（turbo/ref2music/edit）有效延续、对本次新增 ace 1.0 条目不成立**（1.0 options 仅 lyrics_strength float＝可存盘）＝主理派遣口径「新音频条目入配供后此案型必现」按现读勘正为「1.5 族必现／1.0 族不适用」＝票面风险段按勘正宣。
    注入臂离线自检（temp 副本＝读腿真件形制＝零触实例侧）＝装载 why None（形状闸过）；合并面 40；权重面 52＝四枚全 IN；四条目全 bind 路径 get_path 全 HIT（24 条路径逐条）；capabilities/aliases 回读原样。

## 三、声明闭集（写集＋禁动面）

写集逐项规格（注入臂＝§六 人类闸之后另窗执行）：

- W1 `models.local.yaml`：仅在文件末追加四条目（全文＝本票 §附录甲逐字＝终审笔若改条目名/字段以终审后版本为准），现有 25 条目区段字节零扰动（`git -C` 对 Roundabout 仓外＝非本仓链面＝以注入前备份件 `.bak-PROVISION-20261217` 对拍＝同目录先例 `models.local.yaml.bak-TK-PORT-1` 形制）。
- W2–W5 `workflows.local/` 四枚新模板：内容＝A 侧 CSIDE 快照（附件内逐枚 sha 在册）经**两处登记过的改动**入册＝①引用类型归一（链路源整数键→字符串键＝18:0x 试射同款零语义改动）②剔 UI 残留 `upload` 键（LoadImage/LoadAudio api 形无该入参）；除此之外字节级不改 A 侧快照载荷（权重枚名逐枚不触＝配供面以 A 侧枚名为准＝不替 A 侧换 hybrid）。归一模板代拟稿现落 `.scratch/TK-FEAT-PROVISION-20261217-1/templates/`（sha256：p_t2v df3f9e7c458b2fb2…／p_r2v dec77271236ec6dc…／ace m2m 9ad2689e266bb76b…／yoloe 6c9b50387758b669…）。
- W6 `.collab/returns/` 回执件一枚。
- W7 随滚 selftest 册＝候裁 J-3（若采纳＝夹具钉四条目注册面回显＋权重面 52 面值；`tests/selftest_registry_consume.py` 现册 R 系对夹具注册表非真册＝真册面值不钉防漂移＝钉臂设计归执行窗按 J-3 裁定落）。

禁动面五行族（预置固定）：

- 链上史件零回改；账本零手写；FUXI 零碰；?? 他案群照登零带入；.gitignore 零触。

本票特有禁动面逐项写死：

- `models.yaml` 真表零触（只读红线＝现算 sha 前 12＝36c388ead9ad 对钉＝与 qa5 探针值恒等自证形制沿 REFWIRE 先例）；
- `device_weights.yaml` 零触（本票条目不依赖覆盖臂＝A 侧枚名直配）；
- Roundabout 仓 `gateway/**`、`models.yaml.bak-*`、config 面零触；
- 本仓 `gateway/**` 码面全部零触（本票＝纯配供数据面＝不新增一行业务码＝读腿/闸面/查询面语义零动＝母票形制真源零改）；
- 服务进程零触＝8080／8787／三 comfy 实例（1101／1001／2001）不碰（注入＝纯文件写＝热改语义 ≤5s 自生效零重启＝正是禁重启的兑现形制）；
- `data/**`、`config.json`、docs 面、`.collab/audits/`、`.archive/` 零触；零 key 面；本窗对 W1–W5 零写入（只代拟稿进票面与 .scratch）。

## 四、验收判据（G/V 系·全机械可判·用例唯一产出处）

V 系骨架（注入臂窗执行·命令与期望由槽填）：

- V0 开工读数＝注入窗当轮现跑 HEAD＋链序＋锁态＋脏面照登（禁扩集口径沿先例）。
- V1 靶面钉值零漂移＝开工对钉＝models.yaml sha 前 12 `36c388ead9ad`＋models.local.yaml 注入前 sha 前 12 `431f194338b1`＋四权重实体字节数四枚（20,970,379,616／20,970,379,616／7,699,743,341／31,072,171）＋split_switch 现值 false（在册模）；复跑对拍＝漂移即停手回报。
- V2 施工动作＝备份笔→W1 追加笔→W2–W5 落件（逐枚命令 verbatim＋断言：追加区段起行锚＝末条目 `flux3-klein` 段之后；四条目与 §附录甲逐字节对等）。
- V3 落盘坐实＝面单核验＝注入动作面单恰 5 枚（W1–W5）逐枚归因（Roundabout 仓非本仓链面＝以文件级 diff＋备份件对拍代 git numstat＝如实登记）。
- V4 自靶 exit 0＝注入后本仓缺省 selftest 全套（registry_consume／parity／switchctrl／termdom 现册）现跑 exit 0＝**配供数据面改动不应翻任何机制钉**（翻红＝配供内容与机制面意外耦合＝即停手）。
- V5 面单互证＝声明闭集 vs 实测面单对等（零越档）＋缺省扫描对施工前基线只平或降。
- V6 升档停手闸＝入线四词臂不适用申明沿 §〇（本仓无词表放行登记在册）；改以 V4 全套 exit 0 为等价停手闸＝任一红＝停手呈主理。

G 系配供专属验收锚（活体面·注入后 ≤5s 生效零重启＝沿 REGCONSUME 热改 AC 语义·R1b/R1c 夹具先例同制）：

- G-1 注册面回显行数：`GET /comfy/ports` 与 `GET /comfy/status` 的 `registry` 键行数 108→**120**（3 实例×40 条目·同读腿单源＝两接口行数互等沿 R5d 先例）＋四新名各出一行（mode/capabilities/aliases 逐字节原样）。
- G-2 新名提交 200／别名形态：在册模下 `POST /comfy/generate` body `{"model":"minimax-h3-p-t2v","params":{"prompt":"…"}}` → 200 `{prompt_id, node_id}`；别名 `h3-p-t2v` 同 200；四条目各一例语义提交（p-r2v 见 G-5 两态；yoloe26-seg／ace-step-1.0-m2m-edit 语义提交 200 受理＝受理段判定不判产物）。
- G-3 直投路 403 翻转＝A 侧归一六格快照直投 `POST /prompt`：四枚权重名不再入 missing＝403 `not_in_registry` 消失（进入受理/执行段＝批次①闭环判据逐格可判；yoloe 格后续必现 class_type 缺节点执行拒＝受理段锚与执行段锚分立如实宣）。
- G-4 热改生效窗与回滚臂＝注入后查询面回显随动 ≤5s 零重启（守卫拍 mtime 形制）；撤注入（恢复 `.bak-PROVISION-20261217`＋删 W2–W5）→回显回落 108 行＋四名复现 403＝回滚锚可逆直证。
- G-5 REFWIRE 两态锚（p-r2v 条目语义路）＝**收口前态**（本票开窗口实际态）：`model=minimax-h3-p-r2v` 带参考图供给提交＝若 REFWMIN 最小刀已随放行落地＝403 `references_unsupplied` 具名拒＋零计量提交行；＝若未落地＝现缺陷态占位直递（登记不判绿）；**收口后态**（REFWIRE 正刀 REFPRUNE 收口笔后复跑）＝带参考图 200 受理＋`ref_images.ref_image_0/1` 注入命中 137/139 节点。**验收窗跑在哪一态以 REFWIRE 票放行登记现面为准＝两锚都留、按态取判＝禁把收口前态误判为本票红。**
- G-6 在册面零回归＝注入前后 alias_index 对拍：在册 36 名＋其别名组解析目标逐一恒等（夹具脚本离线可判）；在册 36 条目查询键 61/121 缺陷量化值只增不减（新增条目携键入面）。
- G-7 权重面复算锚＝注入前后跑同一离线复算脚本（取证件 §一 形制）＝四枚缺席名 MISS→IN＋面 49→52；脚本落 `.scratch/TK-FEAT-PROVISION-20261217-1/` 即产即清或入隔离区随完工回报。

## 五、候裁单列

预置固定行：批次编排类不上楼＝不自列候裁。

- **J-1 条目注册名与措辞终审**：四枚注册名（minimax-h3-p-t2v／minimax-h3-p-r2v／ace-step-1.0-m2m-edit／yoloe26-seg）＋别名组＋描述文案＝条目内容面归维护方域＝本代拟名系按现册命名律（h3c-* 官方核心形律／ace-step-1.5-* 族律／utility-* 律）就近取形。甲案＝照纳；乙案＝维护方/用户改笔（票面 §附录甲为誊写源）。建议采纳值＝甲案照纳（改动会连带 A 侧复打名对齐成本）。
- **J-2 yoloe 条目供不供**：甲案＝供（本票四枚全供＝注册面 403 解除＝执行段缺节点另随环境面工单＝G-3 两锚分立在册）；乙案＝不供（随 EXT-2026-12-17-U05YOLOEWEIGHTS Q-2 并案＝明示永不供＝A 侧缩 U23 条目申名＝批次①注记路径）。建议采纳值＝甲案（供条目不阻环境面补节点＝两线解耦；不供则须明示回执 A 侧＝批次①「或明示哪些永不供」同权路径）。
- **J-3 随滚守卫册形制**：甲案＝新钉入 `tests/selftest_registry_consume.py` 夹具臂（夹具注册表加四条目镜像＝非真册面值＝防真册漂移入钉）；乙案＝不随册（配供面改动＝V4 全套 exit 0 已兜＝机制钉零耦合＝再钉夹具属冗余）。建议采纳值＝乙案（YAGNI＝V4＋G-7 已覆盖＝真册内容不属机制守卫射程）；随裁＝W7 写目删留。
- **J-4 workflows.local 四枚新模板落位确认**：W2–W5 落 Roundabout 仓 `workflows.local/`＝该目录文件形制与 git 跟踪态归维护方（现读该目录 git status 干净＝新增四枚候其处置＝是否随其仓提交归维护方）；我方注入臂只承诺文件落位＋备份对拍＝不为其仓做提交动作（其仓零 git 写沿红线）。甲案＝落该目录（读腿 resolve 优先面＝唯一可寻址落位）；乙案＝用户另定落位（则须改条目 workflow 字段＝终审笔随改）。建议采纳值＝甲案（读腿路径语义所迫＝无第二落位）。

## 六、人类闸（独立段·禁自动注入）

本票与既往票最大形制差＝**条目内容归维护方域＝注入动作前置一道用户终审闸**（P-8 授权笔语义＝代拟＋终审＋注入窗三段分立）：

1. **用户终审条目内容**＝§附录甲（四条目 yaml 全形制）＋四枚模板代拟稿（sha 四枚已登 §三）＝用户逐条目过目（注册名／bindings 落点／描述文案／显存注记／reference_audio 口径分立）；可改笔＝终审笔即维护方背书在场（J-1/J-2 呈裁同窗落值）。
2. **批准笔**＝主理登记于本票放行段（用户批准时点＋逐字或改笔版本指向）＝批准笔前＝W1–W5 零写入（本窗及一切中间窗）。
3. **注入窗**＝随热改窗（注册表 mtime 守卫 ≤5s 自生效＝无需重启＝服务进程零触红线不松动）＝注入窗席位＝主理另派（本开票席零施工沿票头申明）＝注入窗内执行 V/G 系全套＋回执 W6。

诚实申报＝**若用户终审不落批准笔＝本票产物永久停留 draft＝P1 六格维持 403 现状＝批次①闭环不可达**（工单侧「或明示永不供」路径仍开放＝归用户择）。

## 七、风险段（案型随宣）

- **OBS-TSPLIT-1 案型随宣＋勘正**（真源＝`.collab/audits/收口登记-TK-UNIGW-REGCONSUME-20261217.md` §五白纸·只指不搬）：ace-step 族三段拆 T 腿必炸＝TextEncodeAceStepAudio1.5 conditioning options 带 audio_codes（list）→SaveConditioning 拒存＝T 腿执行红＋网关两腿兜底。派遣口径「新音频条目入配供后此案型必现」经现读**勘正**：audio_codes 仅 1.5 族 TE 出参（ace15.py:354）＝案型对在册 1.5 三条目延续有效；本次新增 ace 1.0 条目（TextEncodeAceStepAudio·options 仅 lyrics_strength float）＝**不属该案型**＝配供不增该案型实例。另：新 ace 条目语义路是否走三段拆腿＝split_rules.classify 现腿决定（音频族现势两腿兜底在册）＝无论走哪路，cond 存盘臂对 1.0 条目无害。
- **REFWIRE 前后两态**：p-r2v 条目携 `references` 字段族（第十一入闸字段·REFWIRE 票在册语义）＝收口前语义路具名拒（最小刀落地后）或占位直递缺陷态（未落地时）＝G-5 两态锚防误判；正刀 REFPRUNE 收口后 p-r2v 才是完整可用态。诚实宣＝配供条目先行不抢 REFWIRE 写域（不同文件＝条目面 vs 我方码面）。
- **int8/nvfp4 显存注记**：p-t2v／p-r2v 权重驻留合计≈fl2va 或 ref2va 20.97GB＋nvfp4_awq clip 15.69GB＋video_vae int8 2.81GB＋audio_vae fp32 0.61GB＋turbo lora 1.96GB ≈ **42GB 权重驻留**＞24GB（1101 卡）＝内核 offload 换入换出必现＝18:0x 直证 75s success 已含该代价；本模板零 MiniMaxChunkFeedForward/Spark 注意力节点＝**无 chunks 旋钮可调**＝低显存优化面不在本配供射程（如需＝另票换注意力形制）。device_weights.yaml 不随本票扩（A 侧枚名直配＝覆盖臂零依赖）。
- **yoloe 条目半供风险**：条目入面只解 403＝执行段 YOLOE26* 类缺席必现节点拒（A 侧复打 U23 时执行段红＝已随宣 G-3 锚分立＋J-2 呈裁＋环境面工单在途）＝防「配供完成＝U23 绿」误读。
- **A 侧快照自身两瑕疵随行**（日志 18:0x 节在册）：整数键序列化瑕疵（W2–W4 已以归一腿消化＝归一两处改动已登记 §三 W2–W5 行）＋输入文件依赖未随件（seedvr2_test.png／`__REF_N__` 占位＝A 侧重发候窗＝G-3 直投锚复打时须 A 侧随件到位＝跨侧前置如实宣）。
- **观察项随登**：1101 object_info 缓存两日龄＝若执行窗发现节点面漂移（安装 yoloe 节点等）＝G 系读数复跑现跑为准＝本表只作起草态基线（警示行语义）。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- 注入臂 path_globs：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.local.yaml`、同目录 `workflows.local/video_minimax_h3_p_t2v.json`／`video_minimax_h3_p_r2v.json`／`audio_ace_step_1_m2m_edit.json`／`utility_yoloe26_segment.json`、本仓 `.collab/returns/**`
- 本窗 path_globs：`.collab/tickets/drafts/TK-FEAT-PROVISION-20261217-1*.md`、`.scratch/TK-FEAT-PROVISION-20261217-1/**`
- deny_globs（两窗共用）：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml`、`device_weights.yaml`、`gateway/**`（Roundabout 仓码面）、本仓 `gateway/**`、`monitor/**`、`docs/**`、`data/**`、`config.json`、`.collab/audits/**`、`.archive/**`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 六之一、链衔接纪律（预置固定·不重写）

- 开工现跑 HEAD＋链序照登；单 pathspec add 紧邻 commit＋FX_COMMIT_DECLARE 挂 commit 命令侧＝仓根相对路径；卷入防线＝post-commit 比对真实树当场报；commit 前先跑自靶 exit 0。
- message 用 -F 文件承载＝message 文件落仓根 `.scratch/` 取证族·即产即清或入隔离区；落链硬口径＝-F 承载＋commit 输出重定向落盘＋后台执行；commit 类命令 timeout 600000。
- 体例＝裸文＋全角斜杠·零 at；尾标闭集照段别取用（本票开票笔尾标 -TICKET）；族名随 message 内嵌。
- 禁 add -A／禁 amend／禁 --no-verify；message 以 collab: 起头。
- 撞锁两态口径＝lock 在飞等待自然消退、实证陈旧按先例删锁留证；他案脏面照登零带入。
- 临时工作物落仓根 `.scratch/TK-FEAT-PROVISION-20261217-1/`；取证族段末统一删 ls 坐实随完工回报。
- 本窗提交＝票面＋取证件（本仓链面）＝Roundabout 仓零 git 写（其仓文件面候注入窗＋维护方处置＝J-4）。

## 附录甲＝四枚条目代拟稿（yaml 全形制·终审誊写源·与 `.scratch/TK-FEAT-PROVISION-20261217-1/entries-draft.yaml` 逐字节对等）

（以下 yaml 为待注入正文·插入位置＝models.local.yaml `models:` 段末追加·顶层键零动）

```yaml
  minimax-h3-p-t2v:
    workflow: video_minimax_h3_p_t2v.json
    description: MiniMax H3 官方核心形·文生视频（FL2VA 单模态剪枝底模版＝A 侧 CSIDE 快照同源装载形·引用类型归一后入册）。底模 minimax_h3_fl2va_pruned_int8_convrot（diffusion_models／20.97GB·int8 convrot·FL2VA 剪枝版＝比 hybrid 版少参考支路）；文本编码 qwen3vl_32b_nvfp4_awq 15.69GB；视频 vae int8 2.81GB＋音频 vae fp32 0.61GB；Turbo 8 步 LoRA v1.0 1.96GB（turbo_lora=0 关＝回 20 步）。显存口径：本模板零第三方注意力/分块节点（无 MiniMaxChunkFeedForward＝无 chunks 旋钮）＝低显存只能靠内核 offload；24GB 单卡 864×480/5s 实测 75s success（18:0x 直证）。三段拆腿不适用（无 ChunkFeedForward 落点）。产物 mp4（含音轨）
    mode: video
    capabilities:
    - text-to-video
    output_node: '92'
    timeout: 1800
    params:
      seed:
        type: int
        min: 0
        max: 18446744073709551615
        default: 0
        bind: 10269.inputs.noise_seed
        description: 随机种子
      turbo_lora:
        type: float
        min: 0.0
        max: 1.0
        default: 1.0
        bind: 10274.inputs.strength_model
        description: Turbo 蒸馏 LoRA 强度（0=关走 20 步全功能；1.0=8 步蒸馏）
    bindings:
      prompt: 10271.inputs.prompt
      filename_prefix: 92.inputs.filename_prefix
    aliases:
    - h3-fl2va-pruned-t2v
    - h3-p-t2v
  minimax-h3-p-r2v:
    workflow: video_minimax_h3_p_r2v.json
    description: MiniMax H3 官方核心形·参考图生视频（Ref2VA 单模态剪枝底模版＝A 侧 CSIDE 快照同源装载形·引用类型归一后入册；与在册 h3c-r2v 唯一差＝UNET 枚名 hybrid→ref2va_pruned_int8_convrot）。底模 minimax_h3_ref2va_pruned_int8_convrot（diffusion_models／20.97GB·int8 convrot·Ref2VA 剪枝版＝官方命名律 *_ref2va_*＝参考槽 6 图/3 视频/3 音频，本模板实接 2 图槽）；文本编码 qwen3vl_32b_nvfp4_awq 15.69GB；vae int8 2.81GB＋fp32 0.61GB；ref2v Turbo 4 步 LoRA v0.1 1.96GB。显存口径同 p-t2v（零注意力/分块节点）。⚠ 参考图族语义路受 REFWIRE（TK-DEFECT-REFWIRE-20261217-1·在途）约束＝该票收口前带 references 槽条目经语义路提交＝403 references_unsupplied 具名拒（直投路按名提枚不受此约束）。产物 mp4
    mode: video
    capabilities:
    - reference-to-video
    output_node: '92'
    timeout: 1800
    params:
      seed:
        type: int
        min: 0
        max: 18446744073709551615
        default: 0
        bind: 129.inputs.noise_seed
        description: 随机种子
      turbo_lora:
        type: float
        min: 0.0
        max: 1.0
        default: 1.0
        bind: 145.inputs.strength_model
        description: Turbo 蒸馏 LoRA 强度（0=关＝20 步；1.0=4 步蒸馏）
    bindings:
      prompt: 138.inputs.value
      filename_prefix: 92.inputs.filename_prefix
    aliases:
    - h3-ref2va-pruned-r2v
    - h3-p-r2v
    references:
      aggregator: '136'
      images:
      - '137'
      - '139'
      image_keys:
      - ref_images.ref_image_0
      - ref_images.ref_image_1
  ace-step-1.0-m2m-edit:
    workflow: audio_ace_step_1_m2m_edit.json
    description: ACE-Step 1.0（3.5B all-in-one checkpoint）audio-to-audio 重绘（给定音频按 denoise 强度重采样＝m2m editing·A 侧 CSIDE 快照 api 形归一后入册）。权重 ace_step_v1_3.5b.safetensors（checkpoints／7.70GB·ckpt 一体包＝unet＋clip＋vae 三件同包·走 CheckpointLoaderSimple）。与 ace-step-1.5 族（acestep_v1.5_turbo＋qwen_0.6b/4b_ace15＋ace_1.5_vae·UNETLoader 分件装载）＝两代独立条目非同族别名＝现读四路坐实见票面 §二。条件腿 TextEncodeAceStepAudio（1.0 代＝入参仅 clip/tags/lyrics/lyrics_strength·无 bpm/duration/generate_audio_codes）。产物 flac（SaveAudioAdvanced）。显存口径＝ckpt 7.70GB 单包＋采样峰值，24GB 单卡宽裕；1.0 代无 1.5 代 LLM audio_codes 腿＝无 Qwen3-0.6B 常驻。⚠ 本条目 conditioning options 仅 lyrics_strength（float＝可存盘）＝不属 OBS-TSPLIT-1 案型（audio_codes 仅 1.5 族出参＝ace15.py:354 现读）
    mode: audio
    capabilities:
    - audio-to-audio
    output_node: '74'
    timeout: 1800
    params:
      lyrics:
        type: str
        default: ''
        bind: 14.inputs.lyrics
        description: 目标歌词（编辑腿建议同曲结构）
      lyrics_strength:
        type: float
        min: 0.0
        max: 10.0
        default: 0.99
        bind: 14.inputs.lyrics_strength
        description: 歌词跟随强度
      denoise:
        type: float
        min: 0.05
        max: 1.0
        default: 0.3
        bind: 52.inputs.denoise
        description: 重绘强度（越低越贴源）
      steps:
        type: int
        min: 4
        max: 100
        default: 50
        bind: 52.inputs.steps
        description: 采样步数（1.0 代出厂 50 步）
      cfg:
        type: float
        min: 1.0
        max: 20.0
        default: 5.0
        bind: 52.inputs.cfg
        description: 引导强度
      seed:
        type: int
        min: 0
        max: 9007199254740991
        default: 0
        bind: 52.inputs.seed
        description: 随机种子
      reference_audio:
        type: str
        bind: 64.inputs.audio
        description: 源音频（input 目录内文件名＝编辑腿必填；与 ace-step-1.5-edit 的 audio_file 绝对路径口径不同＝如实分立不猜统一）
    bindings:
      prompt: 14.inputs.tags
      filename_prefix: 74.inputs.filename_prefix
    aliases:
    - ace-step-1.0-edit
    - ace10-m2m-edit
    - ace_step_m2m
  yoloe26-seg:
    workflow: utility_yoloe26_segment.json
    description: YOLOE-26s 开放词汇分割（提示词→掩码＋可视化·A 侧 CSIDE 快照 api 形入册）。权重 yoloe-26s-seg.pt（ultralytics／0.031GB·.pt 形＝不走 ComfyUI safetensors 模型枚举 COMBO 面）。⚠ 执行前置＝YOLOE26LoadModel／YOLOE26PromptSegment 两枚自定义节点 1101 缺席（object_info 缓存现读零枚）＝本条目只解注册面 403 not_in_registry 配供缺席，不解执行段缺节点拒＝缺节点面已挂环境资产面候窗（HR-20261217-AUXWIN-ROUTE ④ 目＋U-05 yoloe 权重工单在途）
    mode: image
    capabilities:
    - image-to-image
    output_node: '4'
    timeout: 300
    params:
      conf:
        type: float
        min: 0.0
        max: 1.0
        default: 0.1
        bind: 3.inputs.conf
        description: 置信度阈
      iou:
        type: float
        min: 0.0
        max: 1.0
        default: 0.7
        bind: 3.inputs.iou
        description: NMS IoU 阈
      prompt:
        type: str
        default: person
        bind: 3.inputs.prompt
        description: 开放词汇提示（英文单词效果最佳）
    bindings:
      image: 1.inputs.image
    aliases:
    - yoloe26
    - yoloe-seg
    - utility_yoloe26_segment
```

（模板四枚正文＝A 侧快照归一形制＝落件即 §三 W2–W5 行 sha 对钉＝票外附录件＝`.scratch/TK-FEAT-PROVISION-20261217-1/templates/`＝终审窗可全取）

## 放行登记（票面尾段 append）

（待用户终审笔→批准笔→注入窗三段登记·禁自动注入）

（配供薄票 draft·完·候票前复核转正＋租约签注候主理排程＋人类闸候用户）

候废申明（2026-12-17 19:4x·arch4 append 一笔·票面零改动）＝本票归因前提「C 网关配供缺席」经用户纠正作废（真源＝`.collab/decisions/HR-20261217-AUXWIN-ROUTE.md` rev-2 边界律＝A、C 工作流真源来自 B 注册表，真源外名册无需保证可运行）＝本票＝**候废案**：状态保持 draft·未注入·未放行·租约未签注·人类闸未启＝P-8 授权笔候用户裁撤回或改裁；随该前提的 CSIDE-ISSUES 回单口径已另行落件（`.collab/outbox/EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1.md` 草案态候主理核定投递）；本票全文保留作审计轨迹。

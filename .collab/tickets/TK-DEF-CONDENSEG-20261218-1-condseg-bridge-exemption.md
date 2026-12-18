# TK-DEF-CONDENSEG-20261218-1 · 缺陷修复票：cond 外拆桥对不可存盘 conditioning 无形态适用性判定（ACE1.5 族三段拆必红）

状态：**released**（放行登记 2026-12-18 主理笔见票尾 append；搬桶 drafts/→tickets/ 随收口笔＝REFWIRE 收口 8cbb6e8 落 HEAD 即开工窗开；租约 engineer 臂已登 leases.jsonl hash `8ddc9c05…`＝path_globs 三目（tests/** 桶行沿 REGCONSUME 0a30e565 先例实例化＝票面两 tests 件居桶内）；定级 P1 建议值＝定级确认签收候决策者（§18⑩）＝进入 4 执行迁移随裁落）

## 票头（登记区）

- 票 ID：`TK-DEF-CONDENSEG-20261218-1`
- 票型：缺陷（修复票·单刀）
- 缺陷账：CONDENSEG（DEF-LIVE 型在册账外新笔＝落账与定级追认归主理收口登记）
- 定级：**P1（建议·高）**——在册图族级必红＋已证成一发任务级总失败（463c2038 案型）＋每发脏格白烧一次昂贵 TE 重做；§18⑩ 定级确认归决策者＝本席只出建议值
- 起草席位／修票权席位：架构席（本席＝开票实例·零施工）
- 开端读数：ANCHOR＝`b0286e8`（起草轮实跑 `git rev-parse --short HEAD`）
- 修复口径真源＝**用户 L0 已裁**（2026-12-18 主理转达）：「不可拆的就不拆，跟着主生成段即可」＝cond 桥增形态适用性判定：conditioning 带不可存盘选项（audio_codes 类）⇒ 该 recipe cond 面不落（None）⇒ 调用方落两腿现状路（TE 子树随主生成段执行），沿 `apply_cond_t` 既有「recipe 无 cond 面／闭包缺位＝None＝调用方落两腿现状腿（缺位不猜）」语义承接，零新语义面。本票照此写，不另创方案。
- 起票依据＝主理机取面值（本席已复核·复核补注见 §复核注）＋取证件：`.scratch/h2001-probe.json`（实例 2001 原生 history）／`.scratch/BREGSYNC-1217/facade-history-probe.json`（门面 28 枚原图快照）／本席起草轮只读重放基线 `.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-baseline.json`
- 前置票：无施工前置（母票 `TK-UNIGW-TSPLIT-20261216-1` closed＝其载荷即在码面）；串行闸见 §租约段与 §状态机与串行闸注
- 候裁点：**无**——判定落点（derive 侧 vs apply_cond_t 前置）系开票席职权（主理已授权自定），本席落值＝derive 侧（理由见裁定一）；修复语义本体＝用户 L0 已裁＝无候裁面
- 止痛归因声明：不适用（本票＝判定缺位补判，非兜底止痛；兜底臂已在码且非本票载荷）
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关插件进程内配方编译腿（cond_split_info 纯函数面）＝仓内进程执行，无平台外 harness；
  ② 状态持有问＝判定＝图结构＋widget 面值纯函数，我方零新增状态镜像沿册（配方缓存 cond 面沿册＝既有载体非镜像扩面）；
  ③ 失效归属问＝producer 闭集判定错归本仓工程师修（夹具可回读可修）；上游节点新增不可存盘选项＝上游语义事实＝同型红再现时另票（残留风险如实登记见 §边界）
- 三域归属：仓机制层。
- 威胁实例背书：不适用。
- 产品闸状态：不适用新裁（零产品语义新增＝裁的是「不可拆的不拆」＝能力面向 fail-safe 收口＝用户 L0 裁决在册即产品闸已过）。
- 产品符合性确认：票内验收格全机械可判；关键例子＝ACE1.5（generate_audio_codes 真值位）在册图 → cond 面不落 → 两腿现状路出片（T 宿主零触零白烧）。
- 前端三闸输入声明＝不适用（零前端面；查询面零扩键）。
- 灰度判据：**具名声明＝不适用**。理由＝本仓无流量切分/百分比灰度机制＝本票语义（cond 面判定）上线即全量生效（沿四段部署流程＝换码上线独立票闸在册）＝不存在「灰度期内新旧判定并存」面；观测面＝cond 面在缺位两态各自既有 legs 形制（[T,D,B]／[A,B]）＝灰度语义无载体。

## ① 目标（缺陷面值全誊＋归因）

**缺陷：** 三段拆门面 cond 外拆桥（`gateway/plugins/comfy_split/split_rules.py` `COND_BRIDGE = {"save":"SaveConditioning","load":"ConditioningLoader",...}`，TK-UNIGW-TSPLIT-20261216-1 三段腿通用化）对 conditioning 的**可存盘形态无条件缺失判定**：`apply_cond_t()` 给 T 腿无条件注入 SaveConditioning（节点号律 `"910%d" % (i+1)`＝按 `sorted(refs)` 负先正后：9101＝negative、9102＝positive）。

**核心可存形态闭集（ComfyUI `comfy_extras/nodes_cond.py:133-161` 现读）：** conditioning 选项四形态可存——张量／张量（list/tuple）全张量／list-of-dict（值须张量·标量·None）／标量（bool,int,float,str）；其余＝`ValueError: Conditioning option '<k>' (<type>) can't be saved.`。

**触发族：** ACE1.5 族 TE（`TextEncodeAceStepAudio1.5`）在 `generate_audio_codes` 真值位产出选项 `audio_codes`＝**list-of-list[int]**（`comfy/text_encoders/ace15.py:352-356` `out["audio_codes"] = [audio_codes]`，`ace15.py:157` `.tolist()` 直证）＝四闭集全不入 ⇒ SaveConditioning 必 ValueError。该族在册图（底图 `audio_ace_step_edit`，DualCLIPLoader qwen_0.6b_ace15＋qwen_4b_ace15）走三段拆 T 腿时必红。

**直证（主理机取＋本席现读复算）：**
- 实例 2001 原生 history：T 腿 prompt `227cd55f-9edf-49df-8100-c3f4ba909ede` 与 `48440372-ba02-4f2d-a09a-a8f9aa50ca26`＝status error，execution_error 节点 **9102 SaveConditioning ValueError "Conditioning option 'audio_codes' (list) can't be saved."**＝注入节点号律 9101/9102 段位逐号吻合（9102＝positive 臂＝脏 arm 自洽：positive 源＝94 TextEncodeAceStepAudio1.5 直达，negative 源＝47 ConditioningZeroOut 洗干净）；`client_id` 面值 `facade-081f1408da76-T`／`facade-463c20389dd4-T` 指回门面任务。取证 `.scratch/h2001-probe.json`。
- 门面任务册：`463c20389dd44e0bb4eae39701facb39`（主理面值 outs=107·本席复核注 N-2）outcome=error legs=[]（计量 close 行现读 ts=1797499457 lat_s=214.8）；取证 `.scratch/BREGSYNC-1217/facade-history-probe.json`＋计量册 `data/comfy-split-leg/facade_task_metering.jsonl`。
- 反例同册＝更早 6 发 success（ts 首枚 88931d14…尾枚 5c8aee92）＝conditioning 恰干净不落 ValueError 的格（细格见复核注 N-4）。

**现损面：** ACE1.5 脏格三段拆**恒不可成立**（T 腿必红）＝每发白烧一次 TE 重做（audio_codes LLM 生成＝昂贵段）＋T 红后 except RuntimeError 落两腿兜底虽在册，兜底腿在 463c2038 案未竟全功（close 行 legs=[] outcome=error＝兜底腿落拒归因不入本票必判格·候主理/验收窗归因·主因＝T 必红先行）。对照在位：同册 081f1408da76＝同族 T 红→两腿兜底 success（兜底臂可成立直证＝修复后该路从「先红再兜」变「直落两腿」）。

**修复后语义：** cond 面在 ACE1.5 脏格不落＝该配方走两腿现状路（TE 随主生成段 A 腿执行＝两腿路对 ACE 族可表达既有直证：实例 1101 原生 history `4e46f340`/`1ef335d6`＝ACE1.5 图 A 腿 SaveLatent success）；H3／music3／qwen／seedvr2 等现 cond 面在位族判定零扰动。

## 裁定段（开票席落值·一枚）

### 裁定一＝判定落点＝derive 侧（cond_split_info 第四族判据），非 apply_cond_t 前置

理由三条：
1. **语义承接零新面**＝用户裁口径白纸「recipe cond 面不落（None）＝调用方落两腿现状路」——cond_split_info 返回 None 即 recipe `cond: null`，`run_split` 分派（`if recipe.get("cond")`）／`apply_cond_t`／`cond_replayable` 三处既有 None 语义自动承接，网关侧零改动（comfy_gateway.py blob 恒等入验收格）；
2. **失效腿自洽**＝判定若只落 apply_cond_t 前置，`cond_stale` 对拍仍见旧配方 cond 非 None＝每次提交 stale→derive→覆写→又见「cond 在位」→永久抖动；判定入 cond_split_info＝derive 腿与 cond_stale 对拍腿**同一函数同一语义**＝缓存脏配方经既有失效腿自动替换（`resolve_recipe` 命中路前置失效腿：`bool(cur)!=bool(rc)`→derive→store 同 sig `os.replace` 原子覆写＝TSPLIT seedvr2 r2「cond_stale 自愈」先例逐字）；
3. **缓存零手工工序**＝RECIPE_VERSION 零滚、零清盘工序、零第二清理面（毒配方不落删＝自然替换沿 TK-F-20261128-7 §一.3 定形在册）。

**判定函数规格（票面钉名钉形制·施工可加注释不可改语义）：**

新增具名纯函数 `cond_unsavable_options(g, refs)`（落 split_rules.py·居 cond_split_info 不可表达判据段＝缺位不猜律既有三族后追加**第四族**＝refs/closure 成形后、return 前调用，命中＝cond_split_info 返回 None）：

- 常量册①`UNSAVABLE_OPTION_PRODUCERS = {"TextEncodeAceStepAudio1.5": ("audio_codes", "generate_audio_codes")}`＝类名 →（不可存选项名，widget 闸门键）；闸门 widget 面值读取＝该节点 `inputs` 面值，**缺位按上游 INPUT 默认真值位处理**（nodes_ace.py `generate_audio_codes` default=True）＝缺位＝命中＝只紧不松；
- 常量册②`COND_WASH_BARRIER_CLASSES = frozenset({"ConditioningZeroOut"})`＝核心 nodes.py zero_out 清选项语义镜像（现读锚 :274-282）＝扫描到此即截断不再上溯（该臂 conditioning 干净）；
- 扫描面＝各 ref 源自身＋沿入边上溯祖先（每 ref 独立），命中 producer 类且闸门 widget 真值位＝返回 True；unknown 类＝推定干净＝白名单语义钉格（保守面＝未知不拆判据不扩＝残留风险登记见 §边界）。
- 上游不可存盘选项经传播类节点（如 ReferenceTimbreAudio 透传 conditioning）＝沿入边上溯自然捕获＝不需传播类册。

## 复核注（主理钉值全誊在场·本席复核补充·不推翻主因链）

- **N-1（修正）**：主理面值括注「9101=positive、9102=negative」系正反互换——现行律按 `sorted(refs)`＝negative 先占 **9101**、positive 后占 **9102**（直证：探针文件 9101 `_meta.title`＝"T: save negative cond"、9102＝"T: save positive cond"；且错误恰落 9102＝positive 脏臂＝与脏源在 positive 自洽）。号段吻合结论不变，正反面值按现读登记。
- **N-2（登记差）**：主理面值「outs=107」在在场取证文件未复核出（门面 history 件该 entry `outputs` 读数＝0 键；计量册该笔无 outs 字段）。error/legs=[] 状态面直证在场＝该数字面按在场读数登记，如主理另有读数载体请随放行笔指路。
- **N-3（载体面值）**：主理面值 extra_data `["9101","9102"]`——本席现读 execution_error payload 无 extra_data 字段（在场键＝prompt_id/node_id/node_type/executed/exception_message/exception_type/traceback/current_inputs/current_outputs/timestamp）；「注入节点号律吻合」结论由 node_id＝9102 与号段位直证成立。
- **N-4（反例细格）**：6 枚 success 反例＝四枚 CLIPTextEncode+ConditioningZeroOut 格＋一枚 MiniMaxMusic3TextEncode+ZeroOut 格（5c8aee92）＋一枚 ACE1.5 但 widget `generate_audio_codes=False` 自然干净格（88931d14·positive 经 ReferenceTimbreAudio）。＝干净路径两型：ZeroOut 洗／widget 闸门 False——判定函数须同认两型（本票规格已覆）。
- **N-5（补充直证）**：门面 081f1408da76＝T 腿红（227cd55f 即其 T 笔）→门面 success＝两腿兜底臂成立直证；ACE 族两腿 A 腿 success 锚＝1101 原生 history `4e46f340`。

## ② 规格（声明闭集＝本票唯一可写面）

1. `gateway/plugins/comfy_split/split_rules.py`（唯一码面·blob 现钉 `762e5fb63bf554df207c0c7c3b14a8c227bb917c`）
   - 新增两常量册＋具名纯函数 `cond_unsavable_options`（裁定一规格）；
   - `cond_split_info` 判据段追加第四族调用（返回值形制不变＝None 或同构 dict）；
   - **`apply_cond_t`／`apply_cond_d`／`cond_replayable`／`cond_stale`／`derive`／`resolve_recipe` 本体零改**（语义经 cond_split_info 单点承接；derive 内 `cond = cond_split_info(g, s)` 调用位唯一＝自动承接）；
   - RECIPE_VERSION **零滚**（＝缓存失效腿演出自愈＝零版本换代零清盘）。
2. `tests/selftest_termdom_rename.py`（cond_split 验证臂在册家·现 56 枚 rec）
   - T12 系新臂只增不减（格名实施定名·语义格钉死）：
     - T12a 脏格＝ACE1.5 fixture（widget True 或缺位）→ cond_split_info=None→derive cond None→`apply_cond_t`=None→`cond_replayable` 恒真（无 cond 面＝两腿现状保全语义）；
     - T12b widget False＝cond 面在位不变（拆能力零损失）；
     - T12c 脏 producer 与 ref 源之间有 ConditioningZeroOut 屏障＝cond 面在位；
     - T12d unknown TE（fixture 类名不在 producer 闭集）＝cond 面在位（白名单保守面自钉）；
     - T12e cond_stale 对拍自洽：dirty 旧配方（cond 非 None）×新判定现形（None）＝stale True；clean 配方＝stale False（防永久抖动钉）；
   - T11a-f 七枚既有臂零回改（H3 路零回归＝G-C1e）。
3. `tests/selftest_comfy_split_parity.py`
   - P1 载荷钉 `split_rules.py` 随修口径滚更（现钉＝ANCHOR 现值＝开工轮现算沿 HU 裁甲先例）；P0 目录闭集零变（零新文件）；册头随登注释一行。
4. `.collab/returns/engineer/`（施工回执落位）。

**禁动面（零触碰清单）**：`gateway/plugins/comfy_split/comfy_gateway.py`（blob 恒等 `97b01b3b9eda8524f50181778254341b06929287` 入验收 G-C4）；`registry_face.py`；h3 三段腿（`_run_h3_three_leg`＋H3_MARKER 快速通道）；passthrough 判定闸；`plugin_declaration.json`／`plugin_declaration.py`；`gateway_weights.yaml`；**配方缓存盘 `data/comfy-split-leg/split_recipes/**` 零手工触**（失效覆写＝码路演出非本票工序）；**B 快照图零触**（RoundAbout `workflows*.json`／`workflows.local/**` 真源只读白纸沿册）；**`models.local.yaml`／真表零触**；**实例进程零触**（零重启零 /free 零申报改动）；ComfyUI 核心（`nodes_cond.py`/`ace15.py` 等）与上游插件仓零写（可存闭集与 audio_codes 形制只作判据参照＝语义面复刻非回填）；`data/**` 其余；`monitor/**`；`gateway/collector_proxy.py`；`keyauth.py`；`config.json`；`docs/**`。

## ③ 验收标准（全部机械可判·QA 独立跑）

- **G-C1 判定函数夹具格**：selftest_termdom_rename.py 整册绿（exit 0）＝既有 56 枚零回改＋T12a-e 新臂全绿；其中 **T11a-f H3 系七枚逐名在场读数绿**（＝「现有 cond_split 验证臂 H3 路零回归」）。
- **G-C2 在册快照离线重放格**：以 `.scratch/BREGSYNC-1217/facade-history-probe.json` **28 枚原图 prompt 面**只读重放（derive/cond_split_info 纯函数面，零落盘缓存——落盘读数件居 `.scratch/TK-DEF-CONDENSEG-20261218-1/` 随回执）：修复后读数表＝现 cond 面 7 枚中**恰 2 枚翻 None**（钉值＝sig `a04f072f6f3585d3`／`eb9af02421d3d180`＝两枚 error 直证图）；**其余 26 枚零新增红零扰动**（cond 读数前后逐字节一致＝主理面值「26 枚离线重放零新增红」对位钉死：28 快照去 2 枚 error 直证＝26）。起草轮基线已在场＝`.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-baseline.json`（判定函数原型预演＝flip 预测恰此两枚）。
- **G-C3 缓存配方自愈格（离线复算·零写盘）**：对 23 枚在册配方——两枚脏 sig `cond_stale(原图,旧配方)`＝True（新判定下）；`derive` 新产出 cond＝None；五枚 clean cond 配方（`6a8442fecee7e778`×4 图共享 sig／`a000e196c34973b0`／`066758caf10b02d1`／`2d6173012748b362`／`b59ff6693f1b058c`）stale＝False 且 cond 面**逐字节不变**——其中 `b59ff6693f1b058c`（H3 族在册拆法·字符串节点 ID 面）＝**「H3 族 recipe＝cond 面在位不变」点名钉**。
- **G-C4 零触碰与随滚格**：`git rev-parse HEAD:gateway/plugins/comfy_split/comfy_gateway.py` ≡ `97b01b3b9eda8524f50181778254341b06929287`（码面只 split_rules 动直证）；`git diff --name-only <本票ANCHOR>..HEAD` ⊆ §② 四件；parity 整册绿（P1 split_rules 钉滚更＋P0 计数不变）；现册点名 selftest 族（proxy／registry_consume／consume_legs／switchctrl／termdom／parity／watch_guard_contract）**不新增红**（沿历票随点名口径）。
- **G-C5 两腿路可表达引用格（引用不重采）**：ACE 族两腿 A 腿 success 锚在册＝1101 原生 history `4e46f340`／`1ef335d6`（ACE1.5＋ZeroOut＋SaveLatent success）＝「落两腿现状腿＝可出」直引；本票验收**不重采 GPU 活体格**（零 key 零活体红线沿 REGCONSUME/REFWIRE 窗宣）；若主理另开活体窗（463c 原图复投→legs 呈 [[A,1101],[B,3001]] 无 T／outcome 正常）＝另行登记不入本票必判格。

## ④ 边界约束

- **残留风险如实登记（只紧不松的反面）**：producer 闭集＝白名单最小刀——上游未来新增不可存盘选项节点＝同型红再现＝候观另票（白名单语义由 T12d 钉格自证＝未知类推定干净系有意选择非疏漏）；
- 本票**不承诺** ACE1.5 族三段拆可用＝只承诺该族脏格直落两腿＝收口话术禁写「ACE 三段已通」；
- 463c2038 兜底腿未竟全功之归因（close 行 legs=[]＝兜底腿落拒候选：RAM/受理腿）＝不在本票必判格＝主因链（T 必红先行）已闭，若主理欲追兜底腿归因另开（不并本票）；
- 同源引用纪律：缺陷定性真源＝主理面值＋在场探针件；可存闭集/选项形制真源＝ComfyUI 核心现读（只指不复写不回填）；两腿可表达真源＝1101 原生 history 锚；本票只指；
- 回执落 `.collab/returns/engineer/`；完工 commit 前缀〔CONDENSEG〕；MANIFEST 版本针随滚；换码上线＝四段部署流程沿册＝部署动作独立票闸；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/split_rules.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`
- path_globs（architect 臂）：**无**（本票零对表读数勘正件＝零 W-1 面）
- deny_globs：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/registry_face.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`gateway/plugins/comfy_split/gateway_weights.yaml`、`data/**`、`monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、`docs/**`、RoundAbout 上游仓全路径（仓外白纸＝write-guard 射程外靠票面白纸＋G-C4 diff 面后检）
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 状态机与串行闸注

- **在途对位（现册 leases.jsonl 现读）**：
  ① `TK-DEFECT-REFWIRE-20261217-1`＝节点4 验收在途（task #79 系），engineer 臂六目＝registry_face.py／comfy_gateway.py／selftest_registry_consume.py／selftest_consume_legs.py／**selftest_comfy_split_parity.py**／returns-engineer——与本票写域交集＝**parity 册一枚**（P1 钉对 P1 钉）；
  ② `INTK-0115`＝直修在途（task #98），engineer 臂含 **tests/\*\***——覆盖本票两枚 tests 件。
- **放行前核对义务（沿现册登记律）**：本票放行须核 ①REFWIRE 收口笔（其 parity P1 滚更笔）已落 HEAD——本票 P1 split_rules 钉随开工轮现值现算＝先落者为准后滚者为准＝两票不同窗零互斥；②INTK-0115 tests/** 臂关闭（其回执＋节点签在场）——两核对任一未满足＝本票不入开工窗＝串行闸排程归主理。
- 与任何后续在途 comfy_gateway.py 票天然零互斥（本票该件零写＝blob 恒等格反验＝若验收见 blob 漂移＝非本票笔＝如实呈）。

## claim 登记表引用申报

- 本票零引用 claim 登记表实例件（主张出处＝仓内现码现读〔split_rules.py `762e5fb6…`／comfy_gateway.py `97b01b3b…` 起草轮实算〕＋在场探针件三枚＋计量册现读＋ComfyUI 核心现读＋起草轮离线重放基线件）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME 先例句式）。

## 放行登记（票面尾段 append）

（待放行笔）

（缺陷修复票 draft·完·待票前复核转正＋租约签注候主理排程·串行闸两核对见状态机注）

---
## 放行登记（主理笔 2026-12-18 11:4x）
- 判定＝**放行**（QA-PREREVIEW-CONDENSEG-CONDCACHE-20261218 票前复核＝可放行，面值钉值全部现读复算吻合）。
- 次序落字＝本票先于 TK-FEAT-CONDCACHE-20261218-1 施工（G-K4/G-K5 基线依赖）。
- 随附补项钉值：
  - S-1 状态机注补句＝「CONDCACHE 票对位：串行义务现由 CONDCACHE 核对③单侧承担，效力无洞」。
  - S-2 G-C3 枚数口径钉＝「在册配方枚数按开工窗现算（起草轮 23→现盘 24，新笔 a666ab717e5fac55 观测演出属正常派生），五 clean＋两脏 sig（a04f072f6f3585d3／eb9af02421d3d180）点名不漂」。
  - S-3 T11 逐名清单钉＝T11a／T11b／T11b2／T11b3／T11c／T11d／T11e／T11f（八 rec 名＝七枚计数之拆名形制），验收点名以逐名为准。
- 租约签注＝engineer 臂按票面写域闭集四件实例化（split_rules.py＋selftest_termdom_rename.py＋selftest_comfy_split_parity.py＋returns-engineer）。

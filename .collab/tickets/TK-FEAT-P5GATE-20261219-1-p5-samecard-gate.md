# TK-FEAT-P5GATE-20261219-1 — Pro5000 同卡对门面互斥闸（候选票·功能票·标准档·draft）

## 票头（登记区）

- 票 ID：`TK-FEAT-P5GATE-20261219-1`
- 票名：Pro5000 同卡对门面互斥闸——门面派发侧对「同 `gpu_uuid` 实例对跨 lane 并发起 DiT 段与非 DiT 段」现形制零闸＝本票补一枚薄闸；互斥语义闭集＝同卡上 DiT 段工作与非 DiT 段工作（含在册常驻 LLM）不得并行（T↔V 同卡并行＝拆段流水设计面＝不在闸射程）
- 票型：**功能票（门机制薄刀）**；档位实裁＝**标准档**（§档位实裁栏四判据读数）＝非微档＝判定链全走（票前复核＋候裁呈拍＋转正）
- 缘起（白纸候名现读在册）：`收口登记-TK-FEAT-CONDCACHE-20261218.md` :62「Pro5000 同卡对门面互斥闸候选票」＋`收口登记-TK-FEAT-REFLATENT-20261218.md` :65 同名列册；上位设计先行件＝`TK-UNIGW-VRAMDOM-20261214-1-vram-exclusive-domain.md`（态＝draft·`.collab/ledger/states.json` 现读 29 键零 VRAMDOM 键＝三刀施工未启）＝本票与该先行件关系＝候裁 J-1 单列不预设。
- 开端读数（起草席当轮实跑）：ANCHOR＝`86383c8`（`git rev-parse --short HEAD`＝REFPARSE 收口笔）；`git status --porcelain`＝`?? nul`（仓根杂物＝清洁窗候办沿册＝不入写域）；时点＝`2026-12-19T12:47+08:00`。现网在场（只读现跑）：`netstat`＝1101/2001/3001/8787 LISTENING（pid 60096/46504/61160/53688）＋**1001 未起**；`nvidia-smi`＝Pro5000（GPU-885ea2f3-310c-da44-3ac1-a9ee5f4302e7）used 62809/free 9405、4090（GPU-32e1a01e-0bf0-63f6-6b92-8bbf16b32da8）used 5708/free 18431 MB。
- 起草席位／修票权席位：架构席（draft 落 `.collab/tickets/drafts/` 沿本仓 drafts 先例＝与派工文书「`.collab/drafts/`」路径差异＝起草席如实注＝DITOUTON 票头落位说明案型沿）
- 修订记录：**v1**（初稿；放行前零施工）
- countersign 呈报值＝现算 sha256(`TK-FEAT-P5GATE-20261219-1`)[:16]＝**9ab1528ae13df06d**；族体 sha256(`TK-FEAT-P5GATE`)[:16]＝**2a26fba696029d3c**
- 编号五路自查（当轮现跑）＝`.collab/tickets/`／`.collab/tickets/drafts/`＋`.collab/drafts/`／`DECISIONS.md`＋`MANIFEST.md`＋`CHANGELOG.md`＋`docs/`／`git log --all --grep`／`.collab/ledger/states.json`＝**P5GATE 五路零命中＝票号可用**（读数行随票尾注）。
- 投递前对账槽行＝不适用申明：本票面零引用 claim 登记表实例件内主张＝如实申报（沿 CACHEON／SENTCHECK 先例形制）。

## 档位实裁栏（微档三判据＋四判据现裁）

- 声明闭集文件数（方案甲＝自成薄闸·§②）＝`comfy_gateway.py`＋`plugin_declaration.json`＋`plugin_declaration.py`（开关形制随 J-4）＋tests 两册＋回执一枚＝**≤5 枚数判据在场**；
- 然**行为扩张面必答**：本票载荷＝派发准入语义新增（现码零该族判定＝§缺口直证）＝非开关换值／非夹具型维护＝装载面消费臂增加＝**不入微档**；
- 入档结论＝**标准档**（四判据：非单点换值／有新增判定语义／判定链全走／回退面独立声明）；错判即红条款未触发申明；攒批枚数账＝不适用（单票）。

## 通道判定登记

直修档不适用逐条核：①无被戳破的失败主张＝现形制按已在册设计在场（2001 _aux_declares_ D 排除＝`comfy_gateway.py` :1682-1686；水位半摘行退役＝:5502-5504）＝非缺陷现形；②有新增功能面（互斥闸本体）；③需守卫册扩格；④属机制建设非灰度动作。四枚贴合方向＝**功能票走开发通道**（准入四判据＝无对外 API 变更／无数据迁移／单域文件集／可逆回滚＝逐条自证随 §①④）。

## 事实面（当轮逐项现读·禁抄旧数）

**同卡对在场形制（声明面＋档案面两册现读）**：
1. `gateway/plugins/comfy_split/gateway_tiers.yaml` :22/:33/:39＝gen-image 实例三枚＝1101（gpu GPU-32e1a01e＝4090）／2001（gpu GPU-885ea2f3＝Pro5000，:23-32 白纸注释＝与 Basalt 共卡只用闲置 VRAM／DiT 段禁投／vport null）／1001（gpu 同 GPU-885ea2f3＝**同卡对第二枚**，:34-38 DiT 带门 vport 1001）；判卡消费面全走 uuid＝档案 `gpus[]` uuid 行（`data/comfy-split-leg/gateway_profile.json` :11/:23）＋`_gpu_free_mib_by_uuid`（`comfy_gateway.py` :5308）＋`_report_gpu` uuid join（:4494-4496）＋`_admission_reject` 落账 `gpu_uuid` 键（:5340-5344）＝**码面零槽位号身份判据消费**（直证）；派工文书转述「12-15 事故在册」＝起草席于 `DECISIONS.md` 定位到 12-15 事故族 `DEC-INC-2026-12-15-DEATH2` :909 与 :919「1001（Pro5000 DiT）未起＝Pro5000 显存水位（此条仍属水位，非接线）」行，**「判卡一律 UUID」独立白纸行未现读命中＝如实登记＝本票以码面 uuid 单源事实面为据**。
2. 活体档案 `data/comfy-split-leg/gateway_profile.json`（gitignore :5 `data/` 在册＝只读取证面）：hosts 三行 A(:39-45，D，uuid 32e1a01e)／B(:61-67，T，uuid 885ea2f3)／V6(:85-91，V，uuid 885ea2f3)＝**现网 Pro5000 上 B+V6 两枚在册**；`layouts.surge` :113-124 附挂 C 行（1001，services [D,T,V]，uuid 885ea2f3）＝surge 态第三枚同卡行；`surge_gate` :135-137（gpu_name_hint「PRO 5000」／vram_free_above_gb 50.0）。
3. `config.json` 现读：`guard_services`＝llm-basalt :50-55（8787 enabled=1＝常驻在岗现跑 pid 53688）／llm-strata :70-75（8787 enabled=0）／comfy-1001 :90-96（role dit **enabled=0**＝看护册内 DiT 未在岗）；插件申报 `guard_entries`＝comfy-A(:170-192，1101 D en=1)／comfy-B(:193-216，2001 T en=1)／comfy-V6(:217-241，3001 V en=1)。

**缺口直证（同卡对跨 lane 并发零闸·正反面）**：
- 提交面入队＝全机单 FIFO（`comfy_gateway.py` :364 `QUEUE=deque()`；入队点 :947/:4133）；:4123-4126 白纸注释「no selection face here…DiT destination fixed by the port」＝端口即路由律＝提交面零选路亦零卡维度判定；
- lane 池＝存活 D 宿主镜像各起一腿（`worker()` :3836-3872：:3851-3852 只按 `services` 含 D 过滤＋存活探活，**无 gpu_uuid 维度约束**＝A 与 surge C 同为 D 时两 lane 并行零互斥）；lane 内＝单线程 FIFO 并发 1（`_lane_worker` :3773-3796；:21 注释「One job at a time (serial lane)」＝**每 lane 串行＝跨 lane 同卡并发零闸**的反面证据本体）；
- aux 派发腿＝`_aux_pick` :1695-1713（候选过滤=`_aux_declares` :1682-1686 services 面＋`_lane_alive` :3767 TCP 存活）＝**无 gpu 维度**；`_host_sm` :1716-1727 用 uuid 只取 sm 架构键＝非冲突判定；
- 门准入面＝`_tier_door_lines` :5486-5544：水位半只落台账旁报不摘行（:5502-5504 S1 d 白纸）＝1001 门不因同卡 2001/3001 占用而摘；`_resident_note` :5329-5338＝常驻租户扣账**记 0 只注归因**（:5294-5299 白纸「观察权威未定＝永不猜值」）；
- 条件门存量＝`profile.py` `surge_ok` :145-161＝只闸 surge 布局资格（Pro5000 free>50GB 现读态 9405MB＝当前不满足＝C 行不可入＝**现网现窗天然无 1001 在场＝闸射程现窗窄**）；
- 安全册存量＝`gateway_safety_lines.yaml` :109-116 `d_floor_mib` 16384（门准入下限＝经 `_d_floor_mib` :5301 单读取点）＋:117-124 `danger_waterline_mib` 71367（73415−2048＝Pro5000 危险水位登记行）＝后者码面消费腿现跑零命中（grep `danger_waterline|71367` 于 gateway/tests 全 py＝零）＝观察登记面值非互斥闸；
- 看护侧存量＝`ledger_watchdog.py` `apply_type_gate` :981-1010＝**族级**次序（comfyui 等首个 enabled llm 稳 60s；无 enabled llm＝闸弃权「night window frees the GPU for a DiT instance」:990-991）＝**无 pairwise 同卡互斥**＝与 VRAMDOM 守界段设计（先行件 §五 :115-124 两判定一落账）之间的在岗空档。

**上位设计先行件关系面（现读）**：VRAMDOM 票 §四 :96-113（`vram_domain` 申报附挂节＝`exclusive_with`/`need_gb`/`avail_ref` 引用制）／§五 :115-124（看护侧守界段＝互斥判定＋准入量判定＋落账零动作）／§六 :126-140（信箱 `vram-takeover-requests` JSONL 六字段）／§七 :142-147（三刀＝申报扩键／守界消费腿／信箱消费腿＝另票另租约未开）；候裁四枚已直裁全采甲（`DECISIONS.md` :708-715＝J-2 甲复用 `guard_entries` name 同词表／J-3 甲守界落位＝watchdog 内嵌段）；用户裁定三句＋执行边界白纸＝:681-689（:683 机制内置看护侧／策略申报化／指令走文件中继；:686 例＝1001 DiT 与 Basalt 8787 互斥场景；:688 网关/看护只判冲突与中继指令＝不执行启停；决策者专属律本体 :160-164）。

## ①写域（租约候实例化·方案甲面 glob）

```
gateway/plugins/comfy_split/comfy_gateway.py
gateway/plugins/comfy_split/plugin_declaration.json
gateway/plugins/comfy_split/plugin_declaration.py
tests/**
.collab/returns/engineer/
```

- 写域随候裁 J-1/J-4 定稿滚更＝若 J-1 采乙（消费 VRAMDOM 申报面）＝本票写域改沿 VRAMDOM 刀一两册三处一体（契约＋`plugin_registry`＋守卫册）＝票面随修承载；
- 禁动面逐项写死＝`docs/**` 零入（两契约扩键三处一体归 VRAMDOM 刀一或本票随 J-1 落裁后另腿）；`gateway/` 内核族（`collector_proxy.py`／`ledger_watchdog.py`／`gate_registry.py`／`plugin_registry.py` 等）零入（看护侧落位若 J-2 裁归看护＝另票另租约）；`config.json` 及其 example 零入（看护册面）；`gateway/plugins/comfy_split/gateway_tiers.yaml`／`gateway_safety_lines.yaml`／`data/**` 零入（声明册＝只读取证面）；`.archive/**`／`CHANGELOG.md`／`MANIFEST.md`／`.collab/**` 除 `returns/engineer/` 外零入（登记面沿册另腿）；链上史件零回改；账本零手写。

## ②施工判据（方案甲骨架·放行前不施工·候裁落裁后滚票面转正）

1. **互斥判定腿**＝同卡对现算：lane 宿主 → `gpu_uuid`（复用 `_report_gpu` :4494 join 先例＝零新查表）；同 uuid 活跃实例集＝`_LANES` busy 旗标＋`_lane_alive` :3767（零新探针臂）；判定语义闭集＝**同 uuid 上「D 段工作 × 非 D 段工作（T/V/AUX）」互斥**；T×V 同卡并行＝拆段流水设计面（:1656-1660 one-aux 律在册）＝不在闸射程；uuid 缺位／宿主行缺位＝判定零动作＝现势逐字节对等（缺位不猜律族沿 :1720-1721）。
2. **落点（方案甲缺省呈案＝lane 取工前段）**＝`_lane_worker` :3787 `popleft` 前置判定＝冲突在场＝本拍不取（不 pop＝队头零扰动）沿 `_LANE_PROBE_S` 节律静默顺延（M-3 无周期裸 print 沿 :1662-1663 先例）；落点候裁 J-2（派发侧 vs 门准入侧 vs 看护侧沿先行件）。
3. **动作面闭集＝顺延＋归因一行（transition 一行制沿 OBSFIX 归因不刷屏族）＝永不启停任何引擎／实例**（:688／:160-164 决策者专属律封堵＝G-4 机械核验臂）。
4. **开关形制（随 J-4）**＝若采申报开关面＝`plugin_declaration.json` 附挂节（沿 `cond_cache` :115-132 四节同制＝value 缺省 false 出厂）＋`plugin_declaration.py` `check_shape` :123 形状闸随扩＋mtime 守卫热读 ≤5s（沿 `ditout_switch_face` :2506 形制）；若采无开关随码面＝回退面走 §④ 回退臂。

### 完工判据（机械面·G 系草拟·候裁落裁后定版）

- **G-0 存量三册绿**：termdom／parity（P0 计数恰 **16** 不变·计数只增不减）／switchctrl **23/0**＝两解释器恒等（anaconda 3.11.5＋comfyui 3.13.11）；
- **G-1 同卡对判定直证格**：夹具垫两 lane 同 uuid＝一方 busy 时另一方取 D 段工作→顺延不归因刷屏；uuid 不同→零触字节对等；
- **G-2 跨卡现路零扰动**：现网形制（A@4090＋B/V6@Pro5000）夹具回放＝提交/取工/收口行字节级对等；
- **G-3 T×V 同卡并行零扰动**＝拆段流水设计面复现（B/V6 同 uuid 并行取工＝不在闸射程直证）；
- **G-4 零执行纯度**＝新码段 grep 启停族（taskkill／launch／start_／Popen 拉起）零命中＋回执零重启动作（决策者专属律机械核验）；
- **G-5 缺位保全**＝uuid 缺位／宿主行缺位／开关缺省出厂态＝逐字节回现路（承诺态格）；
- **G-6 落账一行制**＝冲突归因 transition 口径＝状态变更才打一行（差分先例沿 gate 开闭族）；
- **G-7 换码窗注**＝本票若含代码载荷＝**换码窗冻结主干第七笔候补入册**（`收口登记-TK-OPS-REFPARSE-CONDCACHE-1-20261219.md` :33 六笔在册＝CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE）＝随注观察面＝禁现效外推。

## ③生效面界定

- 代码载荷生效窗＝换码窗（下次门面自然重拉＝四段部署独立票闸归主理＝本票零触该窗）＝**落盘≠现效**白纸；
- 现窗射程窄直证＝现网 1001 未起（netstat 现跑）＋surge 资格现窗不满足（free 9405MB＜50GB 线）＝闸装载后现窗可达面窄＝按在场态在场、不硬造触发；
- 同卡并发现态在场直证＝8787（Basalt）＋2001＋3001 三活体同 uuid 现跑（used 62809MB）＝非推演级＝与先行件「推演级无实发钉」口径差一格如实呈；
- 开关面（若 J-4 采开关）＝mtime 热读 ≤5s 生效沿 §②-4＝换值不需重启。

## ④灰度／回退判据（票内声明字段·不现场裁量）

- 开关面甲案＝出厂 false＝装载零行为差＝开闸＝value→true 另笔（沿 CACHEON/DITOUTON 开闸案型）；回退＝换值回 false 即字节级回承诺态；
- 无开关乙案＝回退＝载荷回退另笔（git revert 承诺态）＝灰度手段归主理排程段自决不呈拍沿册；
- 两案共同＝回退不需重启（热读面）或随下次自然重拉＝不承诺现效时点。

## ⑤排程与候裁清单（起草席不自拍）

- 排程＝候排（不堵在途链）；冻结主干六笔在册＝本票入场与否归主理排程段（批次编排类不上楼＝不入候裁＝以本行承载）；
- **J-1 与 VRAMDOM 三刀关系（三择）**＝甲＝本票自成门面薄闸（§②＝不经先行件三刀＝现算 uuid 零新申报键＝最快闭合派发面空档；弊＝与先行件 §五 看护守界段**双判定面漂移风险**＝且先行件 J-3 已直裁「守界落位＝看护内嵌段」＝门面闸与看护闸语义并存需分账白纸）／乙＝本票消费 VRAMDOM 申报面＝前置＝刀一申报扩键先开（三处一体＝重＝链长）／丙＝拆两票（刀一先行＋门面消费腿＝排程关联照登沿先行件 §五 :124 接线前置白纸形制）＝利弊两路已现读列全归候裁；
- **J-2 互斥判定落点（三择）**＝甲＝lane 取工前段（§②-2＝离冲突最近＝零队头扰动）／乙＝门准入侧 `_tier_door_lines`（水位半已退役摘行＝改回摘行触 S1 d 在册语义翻案＝成本呈明）／丙＝看护侧守界段（＝先行件 J-3 已直裁方向＝本票退化为落账消费＋门面只读＝与「门面互斥闸」候名题面偏移如实呈）；
- **J-3 判据源（两择）**＝甲＝gpu_uuid 现算（档案 hosts 行 uuid 在场直证＝零新申报键＝零三处一体）／乙＝申报 `exclusive_with`（先行件 §四 形制＝J-2 甲词表已直裁 guard_entries name 同词表＝复用面在先行件刀一＝本票若采乙即并入 J-1 乙/丙）；
- **J-4 开关形制（两择）**＝甲＝申报附挂节开关（G 系随格＝灰度回退皆薄）／乙＝无开关随码（少两册写域＝回退走 revert＝灰度面窄如实呈）；
- **J-5 闸动作语义（三择）**＝甲＝取工顺延（不 pop 不拒）／乙＝提交面拒收（触对外报文面＝准入四判据之「无 API 变更」翻面＝成本呈明）／丙＝只落账不拦（＝观察臂先行＝收益候裁＝与「互斥闸」题面偏移如实呈）；
- 预置固定行＝批次编排类不上楼＝不自列候裁；候处置类登记＝无此类登记＝写无。

## 票尾注（登记义务随票）

- 编号五路自查读数（当轮现跑）＝`grep -rn P5GATE .collab/tickets/ .collab/tickets/drafts/ DECISIONS.md MANIFEST.md CHANGELOG.md docs/` ＝零命中；`git log --all --grep=P5GATE` ＝零命中；`states.json` 键面零 P5GATE＝**票号可用**；
- countersign 复算＝9ab1528ae13df06d（含顺位后缀）／2a26fba696029d3c（族体）＝现算值与票头呈报值字面等；
- 预检读数行｜`tests/acceptance/sentcheck.py --target .collab/tickets/drafts/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md`｜exit=0｜域=路二｜BLOCK=0 NOTE=8｜用词面命中=2（台账／条款＝两枚均系仓内既有口径逐字引文：「落台账旁报」引 `comfy_gateway.py` :5502-5504 注释原文、「错判即红条款」沿 DITOUTON 票模板固定语＝词表过渡档 NOTE 不阻断＝用词面命中随回执随登）｜射程面在场=否（白名单空集退单侧＝判定权属决策者则）｜查重面(号段级重复=0·关键词级复现=0)＝落笔窗现跑 2026-12-19T12:55；
- 租约＝本票 draft 落盘笔零代码写域＝租约申请不适用（架构席 drafts 写域居席位卡写域行沿 OBSFIX／NEEDLE 先例）；施工租约呈形＝随 J-1/J-4 落裁后 §① glob 定稿另签；
- 起草席零 git 写零账本零状态机＝draft 落盘即止；开票笔／转正搬桶／MANIFEST 随滚＝归主理走账另腿。

（功能票·标准档 draft v1·完·候票前复核＋候裁呈拍）

## 落裁段（rev-1·append·候裁呈拍落裁滚票面笔·2026-12-19·正文与历史行零回改）

- 落裁效力出处＝`.collab/decisions/DECISIONS.md` 笔 **`DEC-HOST-2026-12-19-P5GATE-ADJ`**（:962 起在册＝2026-12-19 主理呈拍＝AskUserQuestion 落账形制＝四枚全采甲＋J-3 承解落字）＝本段＝修票权席（起草席＝架构席）落裁滚票面笔＝**非节点5 签注**＝转正搬桶＋租约签注归主理链后续笔沿册；滚面＝本票面一枚＝零开票笔零账本登记零改码零 git 写（沿票头 :104 三零行）。
- **J-1 落裁＝甲（裁死）**＝本票自成门面薄闸＝§② 方案甲骨架转正为唯一施工骨架（见下「定稿口径汇总」行）＝不经先行件 VRAMDOM 三刀＝现算 `gpu_uuid` 零新申报键；**与先行件 §五 看护守界段将来并存之分账白纸**＝门面闸判定语义闭集由 §②-1 承载（＝派发侧「同 uuid 上 D 段工作 × 非 D 段工作」互斥＝只顺延零启停），看护守界段＝族级次序＋准入量＋落账零动作（先行件 §五 :115-124 三件语义）＝两判定面语义各异、各账各表、并存非同一判定双写＝漂移风险以本行分账承束；先行件 `TK-UNIGW-VRAMDOM-20261214-1-vram-exclusive-domain.md` **draft 态不撤不动**（其票面与其三枚直裁在册零触＝其刀一契约扩键不随本票开）。
- **J-2 落裁＝甲（裁死）**＝互斥判定落点＝**lane 取工前段**＝`_lane_worker` :3787 `popleft` 前置判定＝冲突在场本拍不取（不 pop＝队头零扰动）＝沿 `_LANE_PROBE_S` 节律静默顺延（M-3 无周期裸 print 沿 :1662-1663 先例）；乙案（门准入侧 `_tier_door_lines` 改回摘行＝触 S1 d 在册语义翻案）／丙案（看护侧守界段＝与「门面互斥闸」题面偏移）两案**作废注记**（呈裁原文保留供追溯）。
- **J-4 落裁＝甲（裁死）**＝开关形制＝**申报附挂节开关·出厂 false**＝`plugin_declaration.json` 附挂节（沿 `cond_cache` :115-132 四节同制）＝**value 缺省 false 出厂**＝装载零行为差＝开闸＝value→true 另笔（沿 CACHEON／DITOUTON 开闸案型）＋`plugin_declaration.py` `check_shape` :123 形状闸随扩＋mtime 守卫热读 ≤5s（沿 `ditout_switch_face` :2506 形制）；乙案（无开关随码）**作废注记**＝§④ 回退臂乙枝（git revert 回退）随裁关闭＝§④ 甲案面在岗为唯一回退口径（出厂 false＝回退＝换值回 false 字节级回承诺态＝热读不需重启＝不承诺现效时点）。
- **J-5 落裁＝甲（裁死）**＝闸动作语义＝**取工顺延**＝不 pop 不拒收＝归因一行（transition 一行制沿 OBSFIX 归因不刷屏族＝G-6）＋**永不启停任何引擎／实例**（:688／:160-164 决策者专属律封堵＝G-4 机械核验臂）；乙案（提交面拒收＝触对外报文面＝准入四判据「无 API 变更」翻面）／丙案（只落账不拦＝观察臂先行）两案**作废注记**。
- **J-3 承解登记级随注（非独立落裁笔＝随 J-1 甲逻辑落字）**＝判据源＝**`gpu_uuid` 现算**（票 §J-3 白纸「采乙即并入 J-1 乙/丙」＝J-1 既裁甲＝乙路消解＝**非漏裁**＝登记级随注）＝零新申报键＝零三处一体＝§②-1 判定腿 uuid 来源即档案 hosts 行 uuid（`_report_gpu` :4494 join 先例复用＝零新查表）；乙案（申报 `exclusive_with`）随 J-1 甲一并消解注记。
- **落裁后定稿口径汇总＝§② 方案甲转正为唯一施工骨架**＝§②-1 互斥判定腿／§②-2 落点（lane 取工前段）／§②-3 动作面闭集（顺延＋归因一行＋永不启停）／§②-4 开关形制（申报附挂节·出厂 false）四节全文在岗即骨架本体＝**零回改零重写**（原文即定稿）；§完工判据 G 系（G-0～G-7）随之**定版**＝「候裁落裁后定版」前缀随本笔效力生效＝G-7 换码窗注在岗＝本票含代码载荷＝冻结主干**第七笔候补入册**随注（六笔在册沿册）＝禁现效外推。
- **写域定稿确认（§① glob 按方案甲定稿在岗）**＝五枚＝`gateway/plugins/comfy_split/comfy_gateway.py`＋`gateway/plugins/comfy_split/plugin_declaration.json`＋`gateway/plugins/comfy_split/plugin_declaration.py`＋`tests/**`＋`.collab/returns/engineer/`＝**§① 随修条款「若 J-1 采乙＝本票写域改沿 VRAMDOM 刀一两册三处一体」随 J-1 甲落裁作废申明一行**（该条件枝关闭＝§① glob 不再随裁滚更＝本五枚即签注候实例化面）；禁动面各行零触（内核族／`config.json` 及 example／两声明册／`data/**`／`docs/**`／登记面＝恒等）；施工租约呈形随本笔转正后归主理链经 B2 `lease-issuer.py` 实例化（架构席签注唯一生产权沿册）。
- **§⑤ 候裁清单落裁时点与笔指向随注**＝五枚候裁（J-1／J-2／J-3／J-4／J-5）落裁时点＝**2026-12-19**＝DECISIONS 笔指向＝**`DEC-HOST-2026-12-19-P5GATE-ADJ`**（`.collab/decisions/DECISIONS.md` :962-967）＝§⑤ 呈裁原文与利弊两路列保留供追溯＝各枚落字以本段为准＝排程要素归主理段自决（批次编排不上楼＝沿 §⑤ 预置固定行）＝入场候票前复核绿后转正（DECISIONS 同笔在册）。
- **票头修订记录随注（append-only 说明行形制·沿 OBSFIX rev 段先例＝不回改原行、新行说明）**＝票头 :11「修订记录：**v1**（初稿；放行前零施工）」**原行零回改**＝修订记录现势由本行承载＝**v1 → rev-1**（rev-1＝本落裁段＝四枚落裁＋一枚承解＋定稿汇总＋写域定稿＋候裁清单随注＝正文与历史行零回改）。
- 席位纪律回执＝本笔＝架构席票面文档写域一枚（`.collab/tickets/drafts/`＝席位卡写域行沿 OBSFIX／NEEDLE 先例）＝零改码、零 git 写（零 add／零 commit）、零账本、零状态机；检索申报＝本窗检索仅＝DECISIONS 落裁笔定位＋OBSFIX／VISQUERY 先例票面对表＝锚点定位级＝无自选取证；claim 投递前对账义务＝本笔零引用 claim 登记表实例件＝槽行义务不适用（沿票头 :14 申明）；同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；临时工作物＝本窗零产出＝`.scratch/` 零落位。
- 预检读数行（rev-1 改毕当轮现跑 2026-12-19T13:47）｜`python tests/acceptance/sentcheck.py --target .collab/tickets/drafts/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md`｜exit=0｜域=路二｜BLOCK=0 NOTE=8（与 v1 窗八枚同集合＝词表过渡档两枚＝台账／条款沿仓内既有口径逐字引文＝射程／未裁／上位指针／三形制六枚＝非票体形制件沿 v1 同判）｜用词面命中=2（台账／条款＝两枚均系仓内既有口径逐字引文沿 v1 随登口径）｜射程面在场=否（白名单空集退单侧＝判定权属决策者则）｜查重面(号段级重复=0·关键词级复现=0)＝落笔窗现跑＝**rev-1 面零新增 BLOCK／零新增 NOTE 词面＝预检绿**；
- 改毕自哈希（当轮现跑 `git hash-object`）＝新值随 SendMessage 报主理（票面现总行数随报）。

（rev-1 落裁笔完·四枚落裁＋J-3 承解在岗＝J-1 甲／J-2 甲／J-4 甲／J-5 甲／J-3 承解＝§② 方案甲＝唯一施工骨架·票面候票前复核绿后转正搬桶＋租约签注归主理链·开票笔与账本登记归主理走账另腿）

## 随修段（rev-2·append·票前复核两枚黄必办落字＋观察四枚处置登记·2026-12-19·正文与历史行零回改）

- 修票性质＝**架构席修票权落笔**（票前复核判词件 `.collab/audits/票前复核-TK-FEAT-P5GATE-20261219-1.md` 自哈希前 8 **`f2275858`** 在册＝红 0 黄 2 绿放行＝两枚黄＝转正前票面随修必带＋观察四枚不阻断）；随修落字**全部居本段**＝票头 :6／§②-1 :59／G-1 :67 等原位行零回改（前 106 行 v1 面重建哈希 `82e11d38…` 恒等＝判词 G-4 append-only 机械直证在岗＝本段落字不改其值）＝**效力以本段口径为准**（沿落裁段 :119「append-only 说明行形制」先例＝OBSFIX／VISQUERY rev-2 同制）。滚面＝本票面一枚＝**零开票笔零账本登记零改码零 commit 零 push**（三零行沿票头 :104／落裁段 :110）。

### Y1（互斥语义闭集两节差「在册常驻 LLM」一枚词）＝裁「分账口径」落字（判词推荐枝 a）

- **随修落字**＝常驻 LLM 面＝**本闸非触发放侧**——在岗常驻 LLM（Basalt 8787）对派发侧顺延闸＝放行侧永真：网关码面对 8787 活跃度**零在岗信号腿**（`guard_services` 居看护册＝本票禁动面＝无信号源可判＝判词 Y1 直证在册）；**LLM 对位互斥归看护守界侧**（先行件 §五 :115-124 三件语义＝族级次序＋准入量＋落账零动作）＋**信箱族**（先行件 §六 :126-140 `vram-takeover-requests` JSONL）＝分账沿落裁段 :111「两判定面语义各异、各账各表」白纸；
- 票头 :6（闭集写「含在册常驻 LLM」）与 §②-1 :59（判定语义写「T/V/AUX」）两节差词＝**以本随修段口径为准**＝本闸施工射程全貌＝§②-1 :59 枚（同 uuid 上「D 段工作 × 非 D 段工作（T/V/AUX）」互斥）；票头 :6「含在册常驻 LLM」读作**上位语义画像**（互斥全域含 LLM＝其 LLM 腿落看护守界侧＋信箱族＝不落本闸）＝两节原文零回改；
- 判词枝 b（LLM 活跃度纳入顺延触发）**不采**＝网关侧无信号源＋看护册写域外＝成本与写域双超（判词同判＝沿册不另呈）。

### Y2（§②-1 活跃信号源枚举对「非 D 段工作」不闭合）＝主理落裁择路＝采判词建议前半「aux 归属腿挂记」落字

- **§②-1 随修口径 append 一行（效力居本段＝:59 原位行零回改）**＝§②-1「同 uuid 活跃实例集」信号源枚举补＝**现行 lane 工作的 aux 归属腿挂记**＝`_aux_pick` 选中结果逐件挂记（aux 宿主行归属标记＝提交/取工路径上落记、收口/释放臂卸记）＋活跃信号源纳入该挂记（取工前段判定时＝本 lane 宿主 uuid × 挂记在册 aux 活跃腿 uuid 比对＝同 uuid 冲突＝本拍不取）；落点全在 `comfy_gateway.py` 写域内既有面＝**不破两零**（零新探针臂＝挂记纯记号零 `_probe_tcp` 新增；零 gpu 查表外扩＝uuid 来源沿 `_host_sm` :1716-1727 档案 hosts 行 join 先例）；判词退案（限定射程＋aux 顺延臂另薄票）**不采**＝主理择路已定前半＝本席不自拍第二解；
- **G-1 验收格补一句（效力居本段＝:67 原位行零回改）**＝G-1 断言面增补＝「**aux 挂记在场＝闸对 aux 活跃可触发直证**」＝夹具垫现行声明形制（aux 活跃挂记在 uuid X＋取工 lane 宿主 uuid X→顺延不归因刷屏）＝与既有「两 lane 同 uuid」合成形制格并列＝信号源对非 D 段工作闭合直证；
- **本席现读结论（Y2 堵点核查＝派工令回报面）＝可薄解、堵点无**：①网关可见非 D 段工作**全部经 `_aux_pick`**（def :1695＝调用点现读恰四枚 :1799/:3138/:3370/:3474＝全居 lane 线程内 `run_split` 族执行窗＝aux 段工作＝lane 工作的腿＝无游离 aux 工作形制）；②挂记写点＝`_aux_pick` 返回后／`_submit` 提交点邻域＝**先例形制在册**（`job.legs.append(("B", aux_url))` :1805 腿登记已携 aux url＋`finally: _seg_release(bpid)` :1811-1812 释放臂＝挂记＝同点位归属标记＋对称卸记＝纯 dict 记号）；③读点＝§②-2 :3787 `popleft` 前置判定邻域（J-2 甲落点本体）；④`_LANES` lane dict 结构（:3863-3864＝dispatcher-owned churn）零触、`worker()` :3851-3852 过滤臂零触、`QUEUE` 队头零扰动＝**不动队头结构、不跨写域、不破两零**＝随修口径与码面形制兼容直证。

### 观察四枚处置（随修段内逐枚登记级落字）

- **O1＝引用精度勘注落字**＝票头 :13／票尾 :100 五路自查命令写仓根 `DECISIONS.md`＝该路径文件不存在（真身＝`.collab/decisions/DECISIONS.md`＝git 史仓根从未有该件＝判词 O1 直证）＝起草窗该路读数＝未扫描面如实登；**票号可用结论不变**（判词真路复跑＝tickets/drafts 恰一枚＋DECISIONS 恰落裁笔＝零重复占号＝沿 VRAMDOM O1 案型）；后链引用该路命令以真路为准＝原位行零回改；
- **O2＝勘正注记一行**＝票头 :8 先行件 VRAMDOM「态＝draft」＝实际该票 12-14 已转正搬桶（笔 `69d3924`＝正式桶 `.collab/tickets/` 现读在岗）；「不撤不动」意图、三刀施工未启、`states.json` 零 VRAMDOM 键三判定**全仍成立**＝落裁段 :111「draft 态不撤不动」读作**意图面**（其票面与其三枚直裁在册零触＝其刀一契约扩键不随本票开）＝态措辞以本注为准；
- **O3＝登记级随注不滚**＝`gateway_profile.json` gpus uuid 行票面 :29 引 :11/:23＝现跑 :10/:22；M-3 注释票面 :60 引 :1662-1663＝现读 :1661-1663＝两枚 ±1 行号漂移＝引用精度级＝不损任何判定＝本票引用锚效力＝名＋白纸原文（行号随窗浮动＝施工窗以现读定位沿册）；
- **O4＝随登一行**＝DECISIONS 落裁笔 `DEC-HOST-2026-12-19-P5GATE-ADJ` disk 在册未上链（`git status`＝` M .collab/decisions/DECISIONS.md`＋票面 `??`＝`git log --all --grep=P5GATE` 链面零命中）＝与三零纪律（零 git 写）一致＝链面零命中非缺笔＝**归主理转正笔带链随滚**（沿册另腿＝本席零碰）。

### 修订记录随注＋落裁/写域零触申明

- 修订记录现势＝**rev-1 → rev-2**（rev-2＝本随修段＝两枚黄必办落字＋观察四枚处置登记＝沿 OBSFIX／VISQUERY rev-2 先例 append-only＝票头 :11 v1 原行与落裁段 :119 随注行零回改）；
- 落裁五枚（J-1 甲／J-2 甲／J-3 承解／J-4 甲／J-5 甲）零触零改＝§② 方案甲骨架＋§① 写域五枚 glob 恒等（**Y2 挂记＝写域内既有文件内部新码段＝glob 文件面零变**＝落裁段 :117 写域定稿行效力不变）；G 系 G-0～G-7 编号不重排＝G-1 补句效力居本段；§④ 灰度回退判据零触（挂记不落开关面＝开关仍 J-4 甲出厂 false）；
- 席位纪律回执＝本笔＝架构席票面文档写域一枚（`.collab/tickets/drafts/`＝席位卡写域行沿 OBSFIX／NEEDLE 先例）＝零改码、零 git 写（零 add／零 commit）、零账本、零状态机；检索申报＝本窗检索仅＝Y2 码面邻域现读（lane 族 :3760-3872＋aux 族 :1640-1749＋提交点邻域 :1785-1824/:3120-3154）＋VISQUERY rev-2 先例票面对表＝锚点定位级＝无自选取证；claim 投递前对账义务＝本笔零引用 claim 登记表实例件＝槽行义务不适用（沿票头 :14 申明）；同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；临时工作物＝本窗零产出＝`.scratch/` 零落位；
- 预检读数行（rev-2 改毕当轮现跑 2026-12-19T14:01:43+08:00）｜`python tests/acceptance/sentcheck.py --target .collab/tickets/drafts/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md`｜exit=0｜域=路二｜BLOCK=0 NOTE=9｜用词面命中=3（判词／台账／条款＝三枚均系词表过渡档逐字引文：「判词」＝本段引票前复核判词件名、「台账／条款」沿 v1 窗既有口径＝词表过渡档不阻断）｜射程面在场=否（白名单空集退单侧＝判定权属决策者则）｜查重面(号段级重复=0·关键词级复现=0)＝落笔窗现跑＝**rev-2 面零新增 BLOCK＝NOTE 8→9 增枚恰＝「判词」一枚（随修段引判词件名所致＝过渡档＝非票体形制件沿同判）＝预检绿**；
- append-only 改毕自证（当轮现跑）＝前 124 行（rev-1 面全量）重建现算 `git hash-object --stdin`＝`5068117115c6c5f112c3cb06ed8987541ec5561a`＝派工令钉值／判词 G-4 值**字面等**＝随修段纯 append 机械直证；改毕新自哈希（`git hash-object` 现算）＋票面现总行数＝新值随 SendMessage 报主理（票面不入自哈希＝沿 rev-1 :122 同制）。

（rev-2 随修笔完·两枚黄落字＝Y1 分账口径／Y2 aux 挂记口径（主理择路前半＝本席现读＝可薄解堵点无）＋观察 O1~O4 处置登记在岗＝落裁五枚与写域五枚零触＝票面候转正搬桶＋租约签注归主理链·开票笔与账本登记归主理走账另腿）

# QA 票前复核判词回执 · TK-FEAT-P5GATE-20261219-1（Pro5000 同卡对门面互斥闸·功能票·标准档·rev-1）

- 复核席＝QA 票前复核窗（沈得严席位·qa-p5gate-prereview）·当轮现读现跑（HEAD＝`86383c8`＝票面开端读数 ANCHOR 现势恒等＝REFPARSE 收口笔零漂移）
- 复核对象＝`.collab/tickets/drafts/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md`（124 行·`git hash-object` 现算＝`5068117115c6c5f112c3cb06ed8987541ec5561a`＝派工令钉值字面等 ✓）
- 落裁效力对照＝`.collab/decisions/DECISIONS.md` `DEC-HOST-2026-12-19-P5GATE-ADJ`（:962-967 现读在册＝四枚全采甲＋J-3 承解）；落裁性质注记现读＝`.collab/ledger/ledger.jsonl` :284（用户四枚采甲＝按主理建议推进授权性质＝非逐项知情实裁）＝本窗复核面未因此放宽任何判据＝照常严核
- 纪律自报＝全程只读＋只读现跑；唯一落盘物＝本件（`.collab/audits/`＝席位写域行）；零 git 写（零 add／零 commit）、零账本、零状态机、零改票面与任何施工面；不 push。

## 总结论

**红 0 · 黄 2 · 绿放行（两枚黄＝转正前票面随修必带）＋观察 4 枚（不阻断）**

- 红计数＝0
- 黄计数＝2（Y1／Y2＝逐枚修法建议见下）
- 绿计数＝16（G-1…G-16）
- 观察计数＝4（O1…O4）

## 黄（放行·转正前票面随修必带）

- **Y1 互斥语义闭集两节差「常驻 LLM」一枚词**＝票头 :6 语义闭集写「同卡上 DiT 段工作与非 DiT 段工作（**含在册常驻 LLM**）不得并行」，而 §②-1（:59）施工骨架判定语义闭集写「同 uuid 上『D 段工作 × 非 D 段工作（**T/V/AUX**）』互斥」＝LLM 不属 T/V/AUX 段＝两枚闭集差一枚；且网关码面对 Basalt（8787）活跃度**零在岗信号腿**（`guard_services` 居看护册＝本票禁动面＝票 §③-3 自己直证 8787＋2001＋3001 同 uuid 三活体现跑，闸却读不到 8787）＝按现票面施工则「含在册常驻 LLM」落空。**随修建议（推荐枝 a）**：票头随注一行＝「常驻 LLM 面＝本闸非触发放侧（在岗常驻＝放行侧永真）＝LLM 对位互斥归看护守界侧先行件 §五＋信箱族＝分账沿落裁段 :111」；枝 b（把 LLM 活跃度纳入顺延触发）＝网关侧无信号源＋看护册写域外＝成本高不推荐。
- **Y2 §②-1 活跃信号源枚举对「非 D 段工作」不闭合**＝§②-1 判据源枚举＝「同 uuid 活跃实例集＝`_LANES` busy 旗标＋`_lane_alive` :3767（零新探针臂）」——现码直证：`_LANES` 只收 D 宿主腿（`worker()` :3852 按 services 含 D 过滤＝B/V6 等非 D 实例**永不入 `_LANES`**）；aux 段工作挂在 lane 工作流内部（:1655-1660 白纸「aux instance's own /prompt queue＝段队列」），**逐件 aux 归属腿码面不存在**（grep `job.aux|aux_name|\.aux =` 全 py＝零命中）＝按枚举原文只能机械判「lane 宿主间同卡互斥」（＝G-1 夹具两 lane 同 uuid＝合成形制），现网声明形制（A@4090＋1001@Pro5000）**零同卡双 D lane＝该闸对真实同卡对永不触发**＝与票缘起「补派发面空档」目标脱节。**随修建议**：§②-1 随修一行定死非 D 段活跃信号源＝「现行 lane 工作的 aux 归属腿（`_aux_pick` 选中结果逐件挂记＝`comfy_gateway.py` 写域内既有面读＝不破两零＝零新探针臂／零新查表）」或退一步显式限定「本闸射程＝同 uuid 跨 lane 宿主互斥＋aux 活跃顺延臂另薄票随注」＝二者择一随修落字＝判据源即闭。

## 绿（逐枚·当轮现读／现跑对钉）

- **G-1 票面完整性十节全在场**＝票头登记区／档位实裁栏／通道判定／事实面／①写域／②施工判据＋完工判据 G 系／③生效面／④灰度回退／⑤排程候裁／票尾注＋落裁段（rev-1）＝逐节现读在场；124 行＋hash 对钉 ✓。
- **G-2 countersign 两值独立复算同码**＝sha256("TK-FEAT-P5GATE-20261219-1")[:16]＝`9ab1528ae13df06d` ✓／sha256("TK-FEAT-P5GATE")[:16]＝`2a26fba696029d3c` ✓＝与票头 :12 呈报值字面等。
- **G-3 编号五路＋链面＋账本/states 复跑＝命中面＝预期四族＝无票面外重复占号**＝tickets/drafts＝恰本枚；DECISIONS＝落裁笔一枚（:962-967）；MANIFEST／CHANGELOG／docs＝零；`git log --all --grep=P5GATE`＝零（链面零＝见 O4）；`ledger.jsonl`＝开票笔 :282＋state-transition 派发 :283＋落裁性质注记 :284；`states.json`＝键 `TK-FEAT-P5GATE-20261219-1`（state=1·功能）＝恰＝起草票面＋DECISIONS 落裁笔＋账本走账＋states 键四族＝零重复占号 ✓。
- **G-4 修订记录 append-only 机械直证**＝票头 :11 原 v1 行零回改；**前 106 行重建现算＝`82e11d3892d58f99e65a4126b212640c4e47f366`＝DECISIONS :964 登载 draft 值 `82e11d38` 命中**＝v1 面（含 :106 完结行）逐字节在岗＝rev-1 段纯 append ✓；落裁段 :119 修订记录随注行形制沿 OBSFIX 先例 ✓。
- **G-5 同卡对声明面值行号级全中**＝`gateway_tiers.yaml` :22（1101→GPU-32e1a01e）／:33（2001→GPU-885ea2f3·vport null）／:39（1001→GPU-885ea2f3＝同卡对第二枚·vport 1001）逐枚面值＋行号等值 ✓；:23-32 白纸注释（共卡只用闲置 VRAM／DiT 禁投／vport null）现读在位 ✓。
- **G-6 缺口直证行号批核全中**＝`comfy_gateway.py` :364 `QUEUE=deque()` ✓；入队点 :947／:4133 ✓；:4121-4126 「no selection face here…fixed by the port」白纸 ✓；`worker()` :3836 def＋:3852 `if "D" not in (h.get("services") or [])` 无 gpu 维度 ✓；`_lane_worker` :3773 def＋:3787-3789 QLOCK/popleft（＝§②-2 落点锚）＋:21「One job at a time (serial lane)」✓；`_lane_alive` :3767 ✓；`_aux_declares` :1682-1686（D 排除臂白纸）✓；`_aux_pick` :1695-1713 无 gpu 维度 ✓；`_host_sm` :1716-1727（uuid 只取 sm 键）✓；one-aux 律 :1656-1660 ✓。
- **G-7 门准入／常驻／准入落账六枚行号全中**＝`_tier_door_lines` :5486 def＋S1 d 白纸 :5502-5504「水位半不再摘行」✓；`_resident_note` :5329-5338＋扣账记 0 不猜值白纸 :5294-5299 ✓；`_d_floor_mib` :5301 单读取点 ✓；`_gpu_free_mib_by_uuid` :5308 ✓；`_report_gpu` :4494-4496 uuid join 先例 ✓；`_admission_reject` :5340-5344 `gpu_uuid` 键落账 ✓。
- **G-8 条件门＋安全册存量直证**＝`profile.py` `surge_ok` :145 def（:145-161 区间核）＝只闸 surge 资格 ✓；`gateway_safety_lines.yaml` :109 `d_floor_mib` value 16384 ✓／:117 `danger_waterline_mib` value 71367（73415−2048 算术注在册）✓；`danger_waterline|71367` 于 gateway/tests 全 py 现跑 grep＝**零命中**＝票面「消费腿零命中＝观察登记面值」直证复现 ✓。
- **G-9 看护侧存量直证**＝`ledger_watchdog.py` `apply_type_gate` :981 def（:981-1010）＝族级次序（comfyui 等首个 enabled llm 稳 60s）＋无 enabled llm 弃权「night window frees the GPU for a DiT instance」:990 现读命中＝**无 pairwise 同卡互斥**＝票面「在岗空档」结论成立 ✓。
- **G-10 DECISIONS 行锚四组引用忠实＋落裁笔在场**＝:909 `DEC-INC-2026-12-15-DEATH2` 节题＋:919「1001（Pro5000 DiT）未起＝Pro5000 显存水位（此条仍属水位，非接线）」逐字 ✓；:160-164 决策者专属律本体 ✓；:681-689 VRAMDOM-DIR（:683 机制内置看护侧·策略申报化·文件中继／:686 例＝1001 DiT 与 Basalt 8787 互斥／:688 网关看护只判冲突与中继不执行启停）逐行 ✓；:708-715 VRAMDOM-ADJ 四枚直裁甲（J-2 甲 guard_entries name 同词表／J-3 甲 watchdog 内嵌段）✓；「判卡一律 UUID」独立白纸行未现读命中＝票面如实登记口径复核成立（本窗同样未命中）✓。
- **G-11 开端读数现跑字节级恒等＝未过期**＝netstat＝1101/2001/3001/8787 LISTENING＋pid 60096/46504/61160/53688 四枚 pid 值全等＋**1001 未起** ✓；nvidia-smi＝Pro5000（GPU-885ea2f3）used 62809/free 9405＋4090（GPU-32e1a01e）used 5708/free 18431 六值全等 ✓；surge 现窗资格不满足（9405MB＜50GB 线）随票面现窗射程窄口径在岗 ✓。
- **G-12 写域五枚与落裁段定稿行一致＋禁动面零咬合＋形状闸锚在场**＝§① glob 五枚＝`comfy_gateway.py`／`plugin_declaration.json`／`plugin_declaration.py`／`tests/**`／`.collab/returns/engineer/`＝落裁段 :117 定稿五枚逐枚字面等 ✓；禁动面逐项与写域零咬合（`gateway_tiers.yaml`／`gateway_safety_lines.yaml`＝声明册禁动 ≠ 写域 `plugin_declaration.json`＝插件申报册两不相干 ✓；`tests/**` 写域与禁动面无「tests 零触」类冲突句式 ✓；config.json 及 example／内核族／data/**／docs/**／登记面零入 ✓）；`plugin_declaration.py` `check_shape` **恰 def 行 :123** 在场 ✓；申报附挂节先例 `cond_cache` 恰 :115 起四节同制（cap 成对）✓；`ditout_switch_face` 恰 :2506 def ✓。
- **G-13 G-0 存量三册两解释器现跑恒等全绿**＝anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5＝票面面值实测）＋`C:/Work/ComfyUI-cu130/python/python.exe`（**3.13.11**＝票面面值实测）双跑：termdom **225 passed 0 failed**（派工令现值 225 等）／parity **55 passed 0 failed**＋「P0 closed-set exact (stage=4, **expect 16 files**)」PASS（P0 恰 16 ✓·计数只增不减）／switchctrl **23 passed 0 failed**（23/0 ✓）＝两解释器读数恒等；P1 钉现值＝`plugin_declaration.json da5f2bab…`＋`split_rules 2235a0ee…`＝parity 册钉值现值现算恒等＝**票面零引用 P1 旧钉值（grep 零命中）＝无需滚注** ✓。
- **G-14 G-1～G-7 每格可机械判读＋G-7 指向件在场**＝G-1 夹具两 lane 同 uuid 顺延／G-2 字节级对等／G-3 T×V 并行零扰动／G-4 grep 启停族（taskkill／launch／start_／Popen）零命中＋回执零重启／G-5 缺位态逐字节回现路／G-6 transition 差分一行＝全机械可判（语义面随 Y1/Y2 随修后判据源闭合）；G-7 冻结主干六笔指向件＝`收口登记-TK-OPS-REFPARSE-CONDCACHE-1-20261219.md` :33 现读「六笔在册 CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE」枚枚点名与票面等 ✓＝第七笔候补入册随注合规。
- **G-15 落裁段与正文零矛盾＋先行件分账白纸足够**＝四枚甲逐枚与 §② 甲骨架对位（J-1 甲＝§② 骨架转正／J-2 甲＝§②-2 :3787 popleft 前置／J-4 甲＝§②-4 附挂节出厂 false／J-5 甲＝§②-3 顺延＋归因一行＋永不启停）零矛盾 ✓；J-3 承解＝uuid 现算随 J-1 甲逻辑消解＝票 §⑤-3「采乙即并入 J-1 乙/丙」白纸在册＝非漏裁判定成立 ✓；「§① J-1 乙案随修条款作废申明」（落裁段 :117）与 §① :54 条件枝并存＝append-only 不判红＝如实注记 ✓；先行件关系：门面闸（派发侧顺延·T/V/AUX 对）vs 看护守界段（申报 exclusive_with 判定＋准入量＋落账零动作·可含 LLM 对）＝语义对集合基本不相交＋产物形制各异＝落裁段 :111 分账白纸**足够**＝不判红（先行件 §五 :115-124 现读三件语义对位）。
- **G-16 sentcheck 窗内重跑与落裁段 :121 登载值对拍全等**＝`python tests/acceptance/sentcheck.py --target <票面>` 现跑＝exit=0｜域=路二｜**BLOCK=0 NOTE=8**｜用词面命中=2（台账／条款＝两枚词表过渡档＝「落台账旁报」系 :5502-5504 注释逐字引文复现）｜射程面在场=否（白名单在册 0＝空集退单侧）｜查重面（号段级=0·关键词级=0）＝八枚 NOTE 同集合＝rev-1 预检绿 ✓。

## 观察（不阻断·随票链处置）

- **O1 五路自查 grep 路径字面不精确**＝票头 :13／票尾 :100 五路命令写 `DECISIONS.md`（仓根）＝该路径文件不存在（真身＝`.collab/decisions/DECISIONS.md`＝git 史上仓根从未有该件）＝起草窗该路读数实际未经扫描；本窗以真路复跑＝P5GATE 命中仅落裁笔＝票号可用结论不变（引用精度勘正＝沿 VRAMDOM O1 案型）。
- **O2 先行件态措辞漂移**＝票面 :8 写 VRAMDOM「态＝draft」＝实际该票 12-14 已转正（搬桶笔 `69d3924`＝正式桶 `.collab/tickets/` 现读在岗）；「不撤不动」意图、「三刀施工未启」、states.json 零 VRAMDOM 键（现 30 键＝起草窗 29＋P5GATE 新增自洽）三判定全仍成立＝措辞精度观察级。
- **O3 行号 ±1 漂移两枚**＝profile.json gpus uuid 行票面引 :11/:23＝现跑 :10/:22；M-3 注释票面引 :1662-1663＝现读 :1661-1663＝引用精度＝不损任何判定。
- **O4 DECISIONS 落裁笔 disk 在册未上链**＝`git status`＝` M .collab/decisions/DECISIONS.md`＋票面 `??`＝链面 P5GATE 零命中＝与票面三零声明及落裁段「零 git 写」纪律一致＝登记面随滚笔归主理走账另腿＝追溯随登。

## 基线旁证现跑（当轮）

- 工作区脏面＝` M .collab/decisions/DECISIONS.md`（落裁笔待滚）＋`?? 票面`＋`?? nul`（仓根杂物＝清洁窗候办沿册＝与票头 :9 开端读数一致）。
- states.json P5GATE 键现值＝`{state:1, ticket_type:"功能"}`＝ticket_established 态＝与「候复核绿后转正」流程位相符。

## 席位申报

- 本席全程只读复核＋只读现跑（netstat／nvidia-smi／三册双解释器／sentcheck／grep 族全部本窗现跑现算＝不采信任何回执读数）；唯一落盘物＝本判词件。
- 判词归签字席＝本件为票前复核输入件（节点2 闸）＝转正搬桶＋租约签注＋登记滚笔归主理链；两枚黄＝转正前票面随修必带＝随修落字核对归转正窗。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 :14 同口径）。
- 判词件落位＝`.collab/audits/`（派工令指定）；不 commit＝随回执入仓由转正笔带（沿 VRAMDOM／OBSFIX 先例）。

## 复核窗现跑证据清单（命令＋读数）

1. `git hash-object <票面>`＝`5068117115c6c5f112c3cb06ed8987541ec5561a`／`wc -l`＝124 ✓
2. `git rev-parse --short HEAD`＝`86383c8`（＝票面 ANCHOR 恒等）；`git status --porcelain`＝见基线旁证
3. `python -c sha256[:16]`＝`9ab1528ae13df06d`／`2a26fba696029d3c` ✓
4. 五路 grep P5GATE（真路版）＝tickets/drafts 恰一枚＋DECISIONS :962-967＋ledger.jsonl :282-284＋states.json :118；`git log --all --grep=P5GATE`＝零
5. `head -106 <票面> | git hash-object --stdin`＝`82e11d38…`＝DECISIONS :964 draft 值命中（append-only 直证）
6. `netstat -ano`＝1101/2001/3001/8787 LISTENING pid 60096/46504/61160/53688·1001 缺席 ✓；`nvidia-smi --query-gpu=uuid,name,memory.used,memory.free`＝885ea2f3 62809/9405·32e1a01e 5708/18431 ✓
7. 三册双解释器：anaconda 3.11.5 → termdom 225/0·parity 55/0（P0 expect 16 PASS）·switchctrl 23/0；ComfyUI-cu130 3.13.11 → 225/0·55/0·23/0＝恒等
8. `git hash-object plugin_declaration.json split_rules.py`＝`da5f2bab…`／`2235a0ee…`＝parity 钉现值恒等
9. `python tests/acceptance/sentcheck.py --target <票面>`＝exit 0·BLOCK 0·NOTE 8·域=路二·命中 2·射程=否·查重 0/0
10. 行号级抽点＝tiers :22/:33/:39·gateway :364/:947/:3852/:3773/:3787/:3767/:1682/:1695/:1716/:5301/:5308/:5329/:5340/:5486/:4494/:2506/:21/:1656/:5502·profile.py :145·safety :109/:117·watchdog :981/:990·DECISIONS :160/:681/:708/:909/:919/:962·收口登记 REFPARSE :33·config.json :50/:70/:90/:170/:197/:222·profile.json :39/:61/:85/:113/:135 全部现读命中

（票前复核判词完·红0黄2绿放行随修两枚＋观察4·判词件自哈希见回执）

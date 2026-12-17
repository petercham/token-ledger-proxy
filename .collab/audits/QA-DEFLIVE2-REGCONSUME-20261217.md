# QA 追加复核判词 · DEF-LIVE-2（REGCONSUME 活体整图冒烟未证成案型）· 2026-12-17

- 席位＝QA 新鲜实例（qa5）·追加复核窗单实例——被复核面＝主理验收窗呈报的 DEF-LIVE-2（`.collab/audits/主理验收窗-REGCONSUME活体-20261217.md`）；节点4 判词本体（qa4 所写 `.collab/audits/QA-NODE4-TK-UNIGW-REGCONSUME.md`）不在本窗自评面
- 红线遵守＝零 GPU key、零活体整图执行、零 8099/8080 触面；全部离线证据（文件＋代码现读＋离线册复跑＋temp 夹具探针）
- 开窗锚＝HEAD `5fec5e6`（主理验收窗记录笔）·工作树 tracked 零脏（`git status --porcelain` 现跑空）
- claim 登记表引用申报＝本判词零引用 claim 登记表实例件（全部主张挂仓内现码现读＋账本现读＋探针读数）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册

## 一、案情摘录（账本现读复算）

四发语义路 `POST /comfy/generate`（reg_name=`qwen-image-2.1`，key=REGCONSUME活窗-1217/fp=70a5b9a0）：

```
686c7e97c2e4… submit wf_sig=2e5028f8233ead2a → close outcome=error lat=1.0 legs=[]
f290a58bcb56… 同构 → error 0.6 legs=[]
3fbcfbbdec65… 同构 → error 0.5 legs=[]
3d3cd0c4e9db… 同构 → error 0.3 legs=[]
```
（`data/comfy-split-leg/facade_task_metering.jsonl` 现读四对行复算在位＝与主理窗记录逐字段恒等。）

旁账两枚本席新挖（主理窗未列）：
1. `data/comfy-split-leg/facade_admission.jsonl` 现读＝四发 ts（1797486531/1797486544/1797493512/1797493693）各带一行 `{verdict:"admitted", leg:"ram", seg:"A"}`＝**四发全部走到了 A 腿提交点、RAM 起跑垫闸放行**——执行腿不是「入栈即抛」，是推进到 `_submit(dit_url,…)` 才败；
2. `data/comfy-split-leg/split_recipes/2e5028f8233ead2a.json` 存在（fs mtime＝12-17 13:48＝验收窗内）＝该 wf_sig 配方在窗内 derive→固化发生＝run_split 走的是 run_generic_ab 通用两腿路（非 h3 别名腿）。

## 二、三候选臂逐一验证（全部现读＋探针复跑·不采信任何回执自述）

### 臂① 渲染腿输入供给缺口＝坐实（因果链四环闭合）

**锚1（条目面）**：真表 `models.yaml` 只读现读＝`qwen-image-2.1` 条目带 `references` 段（aggregator=474·images=L1..L6·image_keys=images.image_1..6），`bindings` 十字段映射（prompt/seed/steps/…）**零 `images.image_*` 映射**；模板 `image_qwen_image_2_1.json` L1-L6＝LoadImage 占位值 `__REF_1__.png`…`__REF_6__.png`。

**锚2（我方渲染腿行为面）**：`registry_face.py` :61-71 `_FIELD_TYPES` 十字段闭集**不含 `references`**（条目28 面值闭集沿票 §②-1 白纸＝references 系真表第十一字段＝不在装载闸消费面，集外键不拒只透传存目＝:57-60 注释白纸）；:527-540 `build_graph`＝effective 只随 bindings 落路径，bindings 无该键→`bindings.get(key,[])` 空循环→**六键全供仍零注入**（＝主理窗「六键全供仍同错」读数机理）。`comfy_gateway.py` 全件 grep `references|__REF|prune`＝**0 命中**＝网关语义路对参考图字段零消费：既不供给、也不剪枝。

**锚3（实例侧拒因面）**：ComfyUI `nodes.py` :1817-1821 `LoadImage.VALIDATE_INPUTS`＝`exists_annotated_filepath` 不命中即返 `"Invalid image file"`；input 目录现读 `__REF*` 文件数＝**0**＝占位值必被提交口节点校验拒＝`/prompt` 回 node_errors 无 prompt_id。

**锚4（我方收口语义面）**：`_submit` :1459-1462＝响应无 `prompt_id` 即 `raise RuntimeError("submit rejected @…")`——**该抛＝在册具名行为非异常态**；抛出点在 `job.legs.append`（:1801）**之前**＝legs=[] 天然成立；`_lane_worker` :2433-2446 except＝state=error＋`_post_failure_unload`（legs 空＝零动作 :2182-2183）＋收口行落账＝四发读数（error/0.3–1.0s/legs=[]/实例 history 无痕）逐维吻合——history 无痕＝实例从未受理该 prompt＝**拒在提交口校验，未及执行**。

**探针钉死（本席现跑 `.scratch/rc-repro-qa5/probe_deflive2.py`＝10/10 全绿）**：真申报件 temp 逐字节副本＋真表只读（读前后 sha256 `36c388ea…` 恒等自证）下，经现码读腿渲染 `qwen-image-2.1`＝带 L1-L6 六枚 `__REF_N__.png` 占位腿的整图，**其 `split_rules.structure_signature` 现算＝`2e5028f8233ead2a`＝活体四发提交行 wf_sig 逐字恒等**＝四发提交的图＝未剪枝占位模板＝因果链闭环（A2 臂）。params 供 `images.image_1..6` 六键＝占位零变（A5 臂＝复现主理窗读数）。

**前置老账旁证（本席新挖）**：同 wf_sig 提交行在 **12-15 已有先例**（e3e7d17e5cf0…，key=A侧联调-1215，ts=1797335271）＝同构 error 0.2s legs=[]＋同 ts ram admitted 行＝**占位模板整图提交失败案型先于本票语义路存在**（A 侧联调窗经整图路提交同构图同败）＝失败源＝模板占位腿本身，非本票新代码路径引入的回归。

### 臂② 执行段抛错致 legs=[]＝排除（独立缺陷不成立）

四发全部通过判定（kind_task=split）、闸（无拒发行）、入栈、车道派工、RAM 起跑垫（admission admitted 行）、配方 derive/固化（recipe 文件在位）——推进到 A 腿 `_submit` 才败。抛出＝`_submit` 对「实例提交口具名拒」的**在册 fail-fast 语义**（:1460-1462 白纸＋selftest 在册形制），不是无主野抛；收口链（except→error→回收零动作→收口行）逐环按设计运转。「执行段代码缺陷」作为独立归因不成立——抛点是症状，病灶＝臂①。

（如实申报一截：网关门面 stdout 无重定向＝`job.error` 文本与 print 行不可回读＝本窗以收敛证据闭合因果链＝不以活体堆栈直证＝该观测盲区已在册〔主理窗 OBS 顺收＋12-16 呈拍面同族〕，其影响＝定性置信度由「堆栈直证」降为「四环收敛＋机判可复现」，不阻定性。）

### 臂③ 条目选型/参数不合归上游（验收窗操作面失误）＝排除（主因面）＋归因限定成立

选型不可避量化（本席现跑）：合并面（models.yaml∪models.local.yaml）36 条目中 **20 枚带 references.images**；查询键（注册名∪别名）**121 枚中 61 枚**解析落参考图族条目＝语义路对**半数可寻址名**结构性不可用＝不是「挑错一条」能解释的面。且该条目**对宿主完全可用**——RoundAbout 自家 pipeline.py :968-972 在提交前跑 `_wire_references`＋`_prune_unused_references`（:1052/:1157）先接线后剪枝＝注册条目内容质量无恙＝票三问③「注册表内容质量归注册表维护方」条款**不豁免我方消费面**：三问③原文口径＝「取到就能用、取不到就拒放」＝本案＝取到了、我方渲染腿缺供给/剪枝腿、**既没用上也没拒放**（把带占位腿的图直递实例）＝恰违该口径后半段。验收窗选 qwen-image-2.1 做 t2i 冒烟＝语义合理（该条目 capabilities 含 text-to-image＋不带参考图即纯文生＝条目 description 白纸）＝非操作面失误。

## 三、定性结论＋定级

**定性＝真缺陷（本票实施面）**：语义提交路渲染腿对参考图族 workflow 缺「参考图输入供给腿＋未用槽剪枝腿」，致占位 LoadImage 腿直递实例提交口被节点校验拒＝语义路对注册面半数查询键（61/121）确定性不可用。非设计内（票与裁决面无任何「参考图族不消费 references 字段」白纸）；非操作面失误；非证据不足（因果链四环收敛＋离线可复现）。

**定级建议＝P2（候裁·§18⑩ 定级确认归决策者）**：新功能路覆盖性缺口——新路上线即半数入口不可用，够 P1 讨论线；不入 P0/P1 建议书面的理由＝零实发生产伤害（新名目路尚无消费者流量）、主验收锚可换条目另证、临时规避面存在（选非参考图族条目）。沿 DEF-LIVE-1 先例措辞纪律＝如留缺陷账标「定性＝真缺陷·处置＝修复薄票」，不归「设计内·勘正」。

## 四、对 REGCONSUME 收口的影响判据

**判据＝可带条件收口（收口不必挂起）**：

- 不挂起理由＝实施面八枚零回归（本窗复跑 registry_consume 30/0、parity 55/0、consume_legs 17/17、termdom 67/0 全绿＝与 qa4 读数恒等）；闸面活体两锚已证成在册；DEF-LIVE-2 病灶＝**覆盖缺口非行为回归**——既有整图路（h_prompt//comfy/prompt）对本缺陷零暴露面（其消费者自带图＝不经我方渲染腿），12-15 同构先例反证缺陷源在模板占位本身；
- 附带条件三件＝①AC-1 活体锚（同名同 seed sha 对）与「整图提交活体冒烟」锚须以**非参考图族注册名**（合并面 16 枚零参考图族条目之一）补采证成后方可落收口登记；②DEF-LIVE-2 落缺陷账另开修复薄票（边界见下节）随收口笔挂链；③stdout 重定向观测缺口沿在册观察不随本票入账。

## 五、修复票边界建议（只给判据·不开发票）

1. **最小刀（fail-closed 拒放）**：装载/渲染腿补 `references` 字段族消费——语义路受理面对带 `references.images` 且无输入供给面的条目＝具名拒（形制沿 `not_in_registry` 具名律·名候裁）＝先堵「既不用也不拒」；写域＝`registry_face.py`/`comfy_gateway.py`＋tests 随钉；
2. **正刀（形制沿宿主）**：未用参考槽剪枝臂（host `_prune_unused_references` 语义级 parity＝删 L* loader＋聚合器对应键＋binding 落点节点保护）＝qwen/h3 族纯 t2i 路语义路可用；如需真参考图输入＝接 UPLOADR 在册 `/comfy/upload/image` 路＋写 loader widget＝宿主 pipeline 同款两刀序（先接线后剪枝）；字段族闭集扩 `references` 入 `_FIELD_TYPES` 形状闸＝W-1 对表读数件随勘正补目（该件已补落 `.collab/architect/registry-consume-对表读数-20261217.md`＝其「集外字段」面须随修复票点名 references 处置）；
3. **守卫钉**：渲染整图零占位字面钉（提交面禁 `__REF*` 类占位值外发＝静态＋进程内两臂）；非参考图族在册名活体冒烟入守卫册采证锚；
4. **禁动沿册**：family 段别词汇/计量行制/SWITCHCTRL 语义/`h_prompt` 本体字节/族册/`config.json`/RoundAbout 上游仓零触（只读律不破）。

## 六、席位申报与哈希链

- 写域＝`.collab/audits/`（本件）＋`.scratch/rc-repro-qa5/`（探针件·gitignore 区）；代码域/`docs/`/账本/票面/RoundAbout 真源零触；git 零操作（连 commit 记账都不做·沿本票主理指令「git 不做任何操作」——如实申报＝与前窗 commit 记账惯例差异系本窗指令面约束非席位自改）；
- 同席多并发＝本窗 DEF-LIVE-2 追加复核单实例（qa4 节点4 窗已闭不重叠）；本席不自评 qa4 判词本体＝不自写自判边界沿册；
- 判词效力＝追加复核结论输入件；DEF-LIVE-2 终裁与定级确认（§18⑩）归签字席/决策者；收口条件落笔归主理登记笔。

哈希链（本席现读实算）：
- 主理验收窗件 sha256＝`d5ccf64e3a49fcd3b0396da0ed46b4fd16431aa88157fdab444ff74b75263595`
- 票面件 sha256＝`280af4b098b0e035a9a4934ea2d3737a91a798fc8163d9e3e545e0475372da2a`（≠qa4 窗现值 7fad1f6b…＝票面尾段勘正注记笔〔架构席改笔权笔 f687e68 链上〕致文件现值滚更＝如实登记＝非违例）
- qa4 节点4 判词件 sha256＝`1bc0b28d8bb00adc8f3ed5e4084f135aae4b8dd0d51fa9097f2e156b9a6d2732`
- 被验码现值 sha256＝`registry_face.py fe0e75f0…`／`comfy_gateway.py 103a8d92…`（两码自载荷笔 `89f07bb` 后零差分＝`git log -1 --` 现读＝该笔仍为两码最后触笔）
- 探针件 `.scratch/rc-repro-qa5/probe_deflive2.py` sha256＝`522eaf457f608e708231c03d7c66bb40c9c2dbe4f0b87a3e1cb9377539468256`
- 本窗复跑读数＝registry_consume 30/0·parity 55/0·consume_legs 17/17·termdom 67/0·探针 10/10

（QA 追加复核判词 · DEF-LIVE-2 · 完）

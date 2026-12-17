# TK-DEFECT-REFWIRE-20261217-1 · 缺陷修复薄票：语义提交路参考图字段族消费缺口（DEF-LIVE-2）

状态：**正式**（放行落定 2026-12-17 17:3x·D-20261217-RATIFY ①＝DEF-LIVE-2 定级 P2 用户追认转正＝放行入排；租约两臂已登 leases.jsonl＝engineer 臂六目＋architect 勘正臂一枚；搬桶 drafts/→tickets/ 随放行笔）

## 票头（登记区）

- 票 ID：`TK-DEFECT-REFWIRE-20261217-1`
- 票型：缺陷（修复薄票）
- 缺陷账：DEF-LIVE-2（落账笔归主理收口登记·本票随收口笔挂链＝qa5 附带条件②在册）
- 定级：P2（定级出处＝QA 追加复核判词建议（§三 P2 候裁）＋主理采信沿 DEF-LIVE-1
  P2 先例；§18⑩ 定级确认归决策者＝**终裁落定 2026-12-17 用户追认 P2**（D-20261217-RATIFY ①））
- 起草席位／修票权席位：架构席（本席＝fresh 窗开票实例·零施工）
- 开端读数：ANCHOR＝`4ff2c78`（起草轮实跑 `git rev-parse --short HEAD`）
- 起票依据＝QA 追加复核判词件 `.collab/audits/QA-DEFLIVE2-REGCONSUME-20261217.md`
  （定性＝真缺陷·本票实施面；因果链四环＋探针 10/10＋量化 61/121 查询键结构性不可用）；
  母票＝`TK-UNIGW-REGCONSUME-20261217-1`（released）；补窗销账件＝
  `.collab/audits/主理验收窗-REGCONSUME补窗-20261217.md`。
- 前置票：无施工前置（母票已 released＝其载荷即在码面）；同文件写域串行闸＝
  与任何在途 comfy_gateway.py 票对位沿主理排程。
- 候裁点：**无**——三枚技术裁定已由本开票席收敛落值（§裁定段）：拒码名／
  拆票裁定／守卫钉形制＝均系已裁方向（qa5 边界判据）下技术判断类席位收敛。
- 候处置完成条件：无。
- 止痛归因声明：不适用（本票＝覆盖缺口 fail-closed＋守卫钉，非止痛）。
- 放行登记落位：票面尾段 append。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关插件进程内（读腿装载面形状闸＋`/comfy/generate` 受理腿拒放臂＋
    渲染后守卫臂）＝仓内进程执行，无平台外 harness；
  ② 状态持有问＝references 字段语义全在实例侧注册表文件＝我方零状态镜像沿册
    （守卫缓存非镜像＝母票三问②语义零扩）；
  ③ 失效归属问＝拒放臂判错归本仓工程师修（具名拒可回读可修）；条目 references
    内容质量归注册表维护方＝三问③「取到就能用、取不到就拒放」＝**本票即该在册
    口径的兑现刀**（qa5 判词：取到了、我方既不供给也不剪枝也没拒放＝恰违口径后半段）。
- 三域归属：仓机制层。
- 威胁实例背书：不适用。
- 产品闸状态：不适用新裁（零产品语义新增＝母票 PRDDOC 条目36 已在册口径
  「取到就能用、取不到就拒放」的实施面补漏；修复后语义收窄＝fail-closed 收敛
  非新能力面＝无产品新闸可过）。
- 产品符合性确认：票内可测验收③格全机械可判；关键例子＝qwen-image-2.1 带
  references.images 无供给面 → 403 `references_unsupplied` 具名拒（不再占位图
  直递实例）。
- 前端三闸输入声明＝不适用（零前端面；查询面零扩键）。
- 灰度判据：**具名声明＝不适用**。理由＝本仓无流量切分/百分比灰度机制＝本票
  语义为 fail-closed 拒放臂，上线即全量生效（沿四段部署流程＝换码上线独立票闸
  在册）＝不存在「灰度期内新旧语义并存」面；观测面＝拒行落既有拒因回读形制
  （stdout print＋403 回包）＝灰度语义无载体。

## 裁定段（三枚·开票席落值）

### 裁定一＝拒码名 `references_unsupplied`（403·admission_error 族）

理由三条：
1. **形制沿册**＝qa5 边界判据①白纸「具名拒·形制沿 `not_in_registry` 具名律」＝
   同落 `/comfy/generate` 现码三门族之 403 admission_error 族（`registry_path_unset`／
   `not_in_registry` 同族同位＝受理前拒、不落计量提交行外的第三态）；
2. **零翻译律兼容**＝词素 `references` ＝真表字段名原样复用（AC-4 零翻译硬闸＝
   不造 `ref`/`reference_images` 第二词汇；`unsupplied` 指**请求侧供给缺口**非
   条目非法＝条目本身无罪（qa5 臂③：注册内容无恙）＝归因词汇诚实）；
3. **正刀留缝**＝正刀（供给面）到场后该码收窄为「带参考槽且该槽未供图」臂
   （host `_slot_values` 未供＝None 语义的提交前拒面）＝同一码从「路整体无供给面」
   平滑收窄到「本次请求未供」＝消费者侧规避面（换非参考族条目）从码名即可读。

落点＝`_registry_h_generate` 受理腿：注册名命中后、渲染前检查条目
`references` 段任一媒体族（images/videos/audios）在场非空 → 403
`{"type":"admission_error","code":"references_unsupplied"}`（最小刀阶段＝本路
零供给面＝带参考槽无条件拒；正刀另票见裁定二）。

### 裁定二＝拆票裁定：**拆**——本薄票只装最小刀＋守卫钉＋随滚，正刀另票

- **本票射程（最小刀先行）**：①`references` 字段族入 `_FIELD_TYPES` 形状闸；
  ②受理腿带参考槽无供给面＝`references_unsupplied` 具名拒（堵「既不用也不拒」）；
  ③渲染整图零占位字面守卫钉两臂；④W-1 对表读数件随勘正补 references 处置目；
  ⑤parity/consume_legs/registry_consume 随滚随钉。
- **正刀另票**（建议候名 `TK-FEAT-REFPRUNE-*`）＝未用参考槽剪枝臂（host
  `gateway/pipeline.py` `_wire_references`＋`_prune_unused_references` 语义级
  parity：删 L* loader＋聚合器对应输入键＋binding 落点节点保护＋链式 slots 拓扑）
  ＋真参考图输入接已在册 `POST /comfy/upload/image` 路（载荷沿
  `TK-UNIGW-UPLOADR-20261216-1`）。
- **拆的理由**：(a) 薄票原则＝最小刀先行——拒放刀离线全可判、当天可收；正刀含
  图结构改写（删节点/接线）＋真参考图上传活体链，验收需 GPU 活体格，两型验收
  节奏不同相混即违薄票；(b) 正刀语义面宽＝五型 references 形制现读在案
  （images+slots 链式／aggregator+image_keys 聚合／frame_params 帧参／videos+audios
  多媒体族）＝parity 体量超薄票载重；(c) 拒放刀在岗后「不用也不拒」敞口即闭，
  正刀不阻收口＝qa5 附带条件②只要求修复薄票挂链，未要求正刀同窗；(d) 同文件
  写域（registry_face.py/comfy_gateway.py）＝两票天然串行闸，无竞写面。

### 裁定三＝守卫钉两臂形制

- **静态臂（测试钉）**＝`tests/selftest_registry_consume.py` 新臂：夹具注册面
  （真表 temp 逐字节副本沿 qa5 探针形制）渲染非参考图族条目整图 → JSON 序列化
  面 grep `__REF` 字面 **0 命中**；参考图族条目＝渲染腿不可达（拒放臂先拦）＝
  两臂合宣「提交面无占位值」。
- **进程内臂（防御纵深钉）**＝渲染后、进受理链前，渲染图序列化面含 `__REF`
  前缀字符串字面 → 抛 ValueError 落既有 `except` 臂＝500
  `generate_render_failed` 具名回包＝**不新增第三码**（YAGNI＝守卫＝渲染失败臂
  的内衬，非新拒因）；守卫函数居 `registry_face.py`（读腿件＝单一渲染语义面）。
  该臂在拒放刀之后＝现真表路径下理论不可达＝纯纵深（qa5 钉「禁现场裁量」反面
  ＝禁无守卫裸递）。

## ① 目标

语义提交路（`POST /comfy/generate`）对注册面参考图族条目的行为从「占位图直递
实例被提交口拒（error/legs=[]/history 无痕）」改为「受理面具名拒
`references_unsupplied`」＝fail-closed 兑现「取不到就拒放」在册口径；`references`
字段入形状闸＝装载面坏形可归因；渲染整图提交面零 `__REF*` 占位字面（两臂守卫）；
既有非参考图族可用面（补窗 h3c-t2i 锚）零回归。

## ② 规格（声明闭集＝本票唯一可写面）

1. `gateway/plugins/comfy_split/registry_face.py`
   - `_FIELD_TYPES` 十字段闭集扩 `references: dict`＝真表第十一字段入闸
     （集内＝在场非 dict 坏形具名拒＋last-good 臂照走；references 内部形状
     不校验＝内容质量归注册表维护方沿册＝只闸顶层类型）；
   - 新增守卫函数（纯件）＝序列化面占位字面检测（`__REF` 前缀字符串值命中＝
     ValueError 具名归因）；
   - `build_graph` 本体零改（注入语义零动＝AC-1 同图一致真源）。
2. `gateway/plugins/comfy_split/comfy_gateway.py`
   - `_registry_h_generate`：注册名命中后新增拒放臂（references 任一媒体族
     在场非空 → 403 `references_unsupplied`＝裁定一落点）＋渲染后守卫调用
     （命中落既有 500 `generate_render_failed` 臂）；
   - 拒臂位置＝渲染前＝拒不落计量提交行（沿现 403 族形制＝`not_in_registry`
     同款零行）；
   - **`h_prompt` 本体字节零动**（母票禁动面沿宣＝AC-5 零回归真源）；
     `_intake_submit` 共用段零改（守卫不置共用段＝h_prompt 消费者自带图面
     零波及）。
3. `tests/selftest_registry_consume.py`
   - R7 形状闸臂：references 非 dict → 装载面具名拒＋last-good 保旧；references
     dict 形制五型（现读真表：images+slots／aggregator+image_keys／
     aggregator+frame_params／aggregator+videos+audios／bare images）装载放行
     （顶层入闸＝族内不筛）；
   - R8 拒放臂：带 references 条目经 `/comfy/generate` → 403 code=
     `references_unsupplied`（夹具注册面＝temp 副本沿 qa5 探针形制；真表只读
     sha 恒等自证）；
   - R9 守卫两臂：进程内＝含 `__REF*` 字面图入守卫函数＝ValueError；五形夹具
     （带/不带字面、键名含 __REF 不算命中＝只检字符串**值**）；静态＝非参考族
     条目渲染整图序列化面 grep `__REF` 0 命中。
4. `tests/selftest_consume_legs.py`／`tests/selftest_comfy_split_parity.py`
   - 随滚只增不减：C8 载荷钉对位滚（两枚在途 blob＝registry_face.py
     `fe0e75f0…`／comfy_gateway.py `103a8d92…` 现值＝开工轮现算随码沿 HU 裁甲
     「随修口径滚更」现例）；consume_legs 既有零回归钉零回改。
5. `.collab/architect/registry-consume-对表读数-20261217.md`（**架构臂随票勘正件**）
   - 施工窗内由架构席（签注臂持有者）append「补宣⑤ references 字段族处置目」＝
     其「集外字段」面点名 references 处置＝从「集外不拒只透传存目」滚为「入闸
     ＋受理面拒放」＝勘正文预拟于票尾附录（终写＝机械誊写）；engineering 席
     对该文件零写权（租约两臂分立沿 REGCONSUME a9d32967 先例）。

**禁动面（零触碰清单）**：`h_prompt` 本体字节；`_intake_submit` 共用段；
`split_rules.py`/`split_recipes`（P-3 哈希键零动）；`plugin_declaration.json`
（本票零申报键）；`gateway_weights.yaml`；`monitor/**`；内核本体；keyauth；
`config.json`；`docs/**`；`data/**`；**RoundAbout 上游仓任何文件**（真源只读
零写白纸＝host pipeline 语义只作 parity 参照现读，零回填零反写）；family 段别
词汇／计量行制／SWITCHCTRL 语义零动（qa5 边界④沿册）。

## ③ 验收标准（全部机械可判·QA 独立跑）

- **G-W1 具名拒格**：夹具注册面带 `references.images` 条目（含 qwen 型
  aggregator+image_keys 型）无供给面 → `POST /comfy/generate` 回
  **403＋code=`references_unsupplied`＋type=admission_error**；同查询面对
  非参考族条目零误拒（h3c-t2i 型条目照常入受理链＝误拒＝红）；拒行不落计量
  提交行（沿 403 族形制）。
- **G-W2 活体冒烟锚引用格（引用不重采）**：非参考图族语义路活体冒烟锚已在册＝
  `.collab/audits/主理验收窗-REGCONSUME补窗-20261217.md` prompt_ext `10b3e59a…`
  outcome=done legs=[[A,1101],[B,3001]]＝该锚作「可用面零回归」参照直引；
  本票验收窗**不重采 GPU 活体格**（零 key 零活体红线沿 qa5 窗宣）；若主理另开
  活体窗采「qwen 型条目拒放直证」＝另行登记不入本票必判格。
- **G-W3 守卫钉两臂绿**：R9 进程内臂＋静态臂全绿；＋离线复算格＝qa5 探针同构
  （真表只读渲染 qwen-image-2.1）＝新码下该条目**不再产出** wf_sig
  `2e5028f8233ead2a` 形态占位整图（渲染腿被拒臂先拦＝探针臂改判＝拒放读数）。
- **G-W4 随滚只增不减格**：`selftest_registry_consume.py` 全绿（≥30 枚＋R7/R8/R9
  新臂＝只增）；`selftest_comfy_split_parity.py` 全绿（载荷钉随码现值现算滚更
  沿 HU 裁甲）；`selftest_consume_legs.py` ≥17/17；`selftest_termdom_rename.py`
  路由册钉计数**不变**（本票零新路由）；五册点名不新增红。
- **G-W5 零回归格**：`git diff` 对 `comfy_gateway.py`＝`h_prompt` 函数体与
  `_intake_submit` 段零行差分（QA 现读对位）；AC-3 零镜像／AC-4 零翻译两硬闸
  现跑复绿（`references` 入闸＝类型闸非翻译层＝grep 口径零触）。
- **G-W6 勘正件在位格**：对表读数件补宣⑤ append 在位＝与票尾附录预拟文哈希
  对等（机械誊写核验）。

## ④ 边界约束

- 母票禁动面沿宣：`h_prompt` 字节零动／族册／split_rules／申报件／
  **RoundAbout 真源只读零写白纸**（host `_wire_references`/`_prune_unused_references`
  语义仅作正刀 parity 参照＝本票零实现＝「沿宿主形制」≠「抄写上游」）；
- 正刀（剪枝臂＋upload 路接参考图）＝另票（裁定二）＝本票**不承诺**参考图族
  条目可用＝只承诺 fail-closed 具名拒；收口话术禁写「参考图族已支持」；
- 首误观察沿册不入本票射程：真表 `qwen-image-2.1` 条目 description 与
  bindings 零映射之内容面归注册表维护方（三问③）＝本票零条目写；
- 别名冲突消解（对表读数补宣①）／stdout 重定向观测缺口（条件③）＝各自在册
  另案零触；
- 同源引用纪律：定性/判据真源＝qa5 判词件；补窗锚真源＝补窗件；本票只指不复写；
- 回执落 `.collab/returns/`；完工 commit 前缀〔REFWIRE〕；MANIFEST 版本针随滚；
  换码上线＝四段部署流程沿册＝部署动作独立票闸；push 冻结沿主理。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs（engineer 臂）：`gateway/plugins/comfy_split/registry_face.py`、
  `gateway/plugins/comfy_split/comfy_gateway.py`、
  `tests/selftest_registry_consume.py`、`tests/selftest_consume_legs.py`、
  `tests/selftest_comfy_split_parity.py`、`.collab/returns/engineer/`
- path_globs（architect 臂·随票勘正）：
  `.collab/architect/registry-consume-对表读数-20261217.md`
  （沿 REGCONSUME architect 臂 a9d32967 先例单独一笔·HU 形制候主理裁）
- deny_globs：`gateway/plugins/comfy_split/split_rules.py`、
  `gateway/plugins/comfy_split/plugin_declaration.json`、
  `gateway/plugins/comfy_split/gateway_weights.yaml`、`data/comfy-split-leg/**`、
  `monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、
  `docs/**`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## claim 登记表引用申报

- 本票零引用 claim 登记表实例件（主张出处＝仓内现码现读〔registry_face.py
  `fe0e75f0…`／comfy_gateway.py `103a8d92…` 起草轮实算〕＋账本现读＋qa5 判词件
  sha `098603e9…`＋补窗件 sha `54de0f5f…`＋真表只读现算〔合并面 36 条目／参考图族
  20 枚／查询键 121／models.yaml sha `36c388ea…` 与 qa5 探针值恒等自证〕）＝
  投递前对账槽行义务不适用＝如实申报沿前票同判在册。

## 附录＝勘正预拟文（架构臂誊写源·G-W6 哈希对对象）

> **补宣⑤ references 字段族处置目（TK-DEFECT-REFWIRE-20261217-1 随票勘正）**：
> §二-b 所宣「references 校验族未消费＝我方只渲染图进既有三段链零语义扩面」面
> 现滚更＝DEF-LIVE-2 定性后 `references` 从「集外字段只透传存目」改判为
> **第十一入闸字段**（`_FIELD_TYPES` 顶层 dict 闸）＋受理面带参考槽无供给面
> 具名拒 `references_unsupplied`（403 族）＋渲染后 `__REF` 占位守卫臂。
> 处置真值＝fail-closed；剪枝/接线臂＝正刀另票在册。原「b 臂 ✓」判语对
> references 子面作废，对其余编排臂（apply_route/resolve/style_presets）维持。

## 放行登记（票面尾段 append）

（待放行笔）

（缺陷修复薄票 draft·完·待票前复核转正＋租约签注候主理排程）

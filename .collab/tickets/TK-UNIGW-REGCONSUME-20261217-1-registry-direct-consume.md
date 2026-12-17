# TK-UNIGW-REGCONSUME-20261217-1 · 注册表直消费票（语义提交路＋读腿＋词汇贯通＋在册模闸源归一）

状态：released（主理放行 2026-12-17＝串行闸序 SWITCHCTRL→REGCONSUME·放行依据＝
主理本轮确认 SWITCHCTRL 收口在即＋串行闸序；draft→转正搬桶 tickets/；
租约经架构签注由 B2 lease-issuer 实例化＝两笔入账见 leases.jsonl（engineer 臂四目
hash 0a30e565…＋architect 臂对表读数件一枚 hash a9d32967…＝票内租约段实例化＝tests 三枚
以 tests/** 目实例化沿 SWITCHCTRL db1944a4 先例＝射程内只写声明闭集三枚＝施工窗自约）；
开工前置＝SWITCHCTRL 收口笔在册（串行闸机械序））

## 票头（登记区）

- 票 ID：`TK-UNIGW-REGCONSUME-20261217-1`
- 票型：开发
- 起草席位／修票权席位：架构席
- 开端读数：ANCHOR＝`f2f0768`（起草轮实跑）
- 前置票：`TK-UNIGW-SWITCHCTRL-20261217-1`（开关在岗＝刀二在册模闸语义的前提；
  同文件写域串行闸）
- 候裁点：**无**——三枚技术候裁点已由架构席位收敛落值（会签件
  `.collab/architect/会签意见-注册表直消费-20261217.md`）：P-1＝甲案·`/comfy/*`
  域内新路由；P-2＝甲案·秒级（≤5s）；P-3＝现段不升维·纯图哈希键维持——均系已裁
  方向下技术判断类席位收敛＝不列候决策者（四分自检：②有席位收敛可就地闭）。
- 候处置完成条件：无。
- 止痛归因声明：不适用。
- 回执收口并笔：不适用（起草席无放行登记字段）。
- 放行登记落位：票面尾段 append。
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关插件进程内读腿件（`registry_face.py`）文件直读执行＝仓内进程，
  无平台外 harness、不依赖实例 HTTP 面在线；
  ② 状态持有问＝仓内只持守卫缓存（(mtime_ns,size)+last-good）＝跨会话真状态全在
  实例侧注册表文件＝我方零状态镜像＝不转存硬闸的状态面兑现；
  ③ 失效归属问＝读不到/坏形由本仓工程师修（具名拒＋last-good＋`registry_path_unset`
  归因臂＝失效可修面在我方；注册表内容质量归注册表维护方＝条目36 白纸 7.4 沿册
  「取到就能用、取不到就拒放」）。
- 三域归属：仓机制层。
- 威胁实例背书：不适用（非威胁前提立项）。
- 产品闸状态：已过产品闸＝规格件＝PRDDOC v0.2 增补段第七节（条目28–32＋AC-1~6）
  ＋7.5 在册模语义（条目33）；产品席半程件＋HR-20261217-REGISTRY-CONSUME 裁文
  ＝批次级判定件一票多指合法。
- 产品符合性确认：票内可测验收③节（AC-1~6 具名引用＋机械读数）；关键例子＝
  AC-2「注册表热改（增名/改名/摘名）→网关零重启零换码→新名可生成/旧名拒放/
  查询面回显更新，全链秒级」。
- 前端三闸输入声明＝不适用（本票零前端面；查询面扩键属 JSON 数据面）。

## 票体四字段（自包含）

### ① 目标

生成域第二条提交路上线：`POST /comfy/generate`（注册名＋语义参数）经文件直读腿
取实例侧 RoundAbout 注册表（models.yaml ∪ models.local.yaml）渲染整图，进既有
T/D/V 三段拆分判定与执行链；capabilities/aliases 词汇在查询面/拒放回执/计量行
原样透传；注册表热改 ≤5s 零重启感知；在册模（split_switch=False）下能力准入闸源
归一＝改读注册表（`not_in_registry` 具名拒），族册能力真源身份退役（文件本体
退役另薄票）。既有整图路（`/comfy/prompt`）逐字零回归。

### ② 规格

**工序步（节点2/3 声明式查证·制度⑧豁免面·依据回执件落 .collab/architect/ 治理族）**：

- W-1 对表查证＝本机器注册表文件实形（models.yaml/models.local.yaml 落位路径＋
  字段族现读）＋RoundAbout 仓 loader 合并语义（基∪local 同名覆盖序）一次对表，
  读数落 `registry-consume-对表读数-20261217.md` 随码新钉锁语义；AC-1 同图一致为
  语义级兜底。

**声明闭集＝本票唯一可写面（六枚）**：

1. `gateway/plugins/comfy_split/registry_face.py`（新·单一读腿件）
   - 装载器＝(mtime_ns,size) 守卫＋GIL 原子换绑（`_WEIGHTS_CACHE` 先例逐字形制）；
     热改下一读拍生效＝P-2 秒级机制面；
   - 路径来源＝plugin_declaration.json 申报段新增键（每受管实例一枚注册表路径值）
     ——**码面零路径字面**（沿零端口字面硬律扩展具名）；缺位＝具名拒
     `registry_path_unset`，禁猜路径；
   - 字段族闭集形状闸（workflow/mode/capabilities/aliases/bindings/defaults/params/
     vram_adaptive/route/timeout/output_node＝条目28 面值）：坏形具名拒＋last-good
     保上一份合法面（profile 坏读臂先例）；
   - **合并语义＝W-1 对表值照登**；本件＝注册数据唯一消费入口，其余文件只经本件
     读面取注册语义（单一读腿＝NAS 换载体时只动此一枚件）。
2. `gateway/plugins/comfy_split/comfy_gateway.py`
   - 渲染腿 `h_generate`：注册名查读腿（含 aliases 解析＝原样词汇）→ 取 workflow
     图＋bindings＋defaults＋params → 语义参数→节点路径绑定渲染整图 → 进既有
     提交链（拆分判定/执行/计量全复用）；册外名拒放具名 `not_in_registry`；
     权重文件准入照过（现腿语义＝注册名在册≠权重放行，拒因沿用现具名拒词汇）；
   - 路由注册 `app.router.add_post("/comfy/generate", h_generate)`（P-1 甲案·
     `/comfy` 门前缀内＝申报 route_prefixes 零扩；`h_prompt` 零触）；
   - 词汇贯通：`/comfy/ports`·`/comfy/status` capability 回显增注册名/能力键＝
     capabilities/aliases 逐字节原样（不转义硬闸）；查询面形制并入现链＝禁另立
     第二套在册回显（产品席联动①点名：本票＝查询面形制真源持有者）；
   - 计量行：注册名提交任务可回显注册名维度（family 段别词汇 T/D/V/A/B/full 零改
     ＝两维分立互不翻译＝条目30）；
   - **刀二（在册模闸源归一）**：split_switch=False 时提交面能力准入闸改读读腿
     （册外权重/册外工作流＝具名拒 `not_in_registry`）；族册 `_weights_gate` 现腿
     在在册模下降格为文件准入观察面（能力真源退役＝HR-SPLITSWITCH 迁移路径在册）；
     直通模（True）全闸旁路＝SWITCHCTRL 票语义零动。
3. `gateway/plugins/comfy_split/plugin_declaration.json`
   - 申报段新增注册表路径键（实例→文件路径映射值）；其余段零动。
4. `tests/selftest_registry_consume.py`（新套）
   - R1 守卫读热改（增名/改名/摘名→下一读拍回显变＋last-good 坏形臂）；
     R2 渲染腿语义绑定（bindings→节点路径·defaults 缺省填·夹具图）；
     R3 aliases 原样解析＋词汇逐字节透传（不转义钉）；R4 册外名拒放具名；
     R5 `registry_path_unset` 具名拒；R6 合并语义钉（W-1 对表值随码锁）。
5. `tests/selftest_termdom_rename.py`
   - 路由册静态闭集钉随滚（在册 14→15 枚含 POST /comfy/generate）。
6. `tests/selftest_consume_legs.py`
   - AC-5 整图路零回归钉：`h_prompt` 现行为对表现势读数逐字恒等（反转变体零＝
     只增钉不回改）。

**禁动面（零触碰清单）**：`gateway_weights.yaml` 文件本体（退役另薄票）；
`split_rules.py`/`split_recipes`（P-3 现段哈希键零动）；RoundAbout 上游仓任何文件
（只读零写＝我方只读不写白纸）；`monitor/` 整面；内核本体；keyauth 复用零差分；
`/comfy/prompt` 现腿字节零动；A 契约面零触碰（转正前 A 侧文档不外发＝产品席§四③
清单只列不发）；push 冻结沿主理。

### ③ 验收标准（全部机械可判）

- `python tests/selftest_registry_consume.py` 退出 0 全绿；
- `python tests/selftest_termdom_rename.py` 全绿且路由册钉计数＝15；
- **AC-3 零镜像硬闸**：`git grep -l -E '"?(workflow_template|node_id_path|bindings)"?' -- '*.yaml' '*.json' ':!gateway/plugins/comfy_split/plugin_declaration.json'` 对注册数据字段零命中（我方册面不存在注册数据副本；grep 口径随码细化具名入回执）；
- **AC-4 零翻译硬闸**：`git grep -c 'alias_map\|capability_map\|synonym' gateway/` ＝0
  ＋R3 逐字节透传钉绿；
- **AC-1 同图一致（活体）**：同一注册名经 `/comfy/generate` 与向实例侧同名提交，
  同 seed 产物逐字节/视觉对等（回执附 sha 对）；
- **AC-2 热改零重启（活体）**：注册表增名→≤5s 新名可提交；摘名→旧名拒放
  `not_in_registry`；查询面回显随之更新；全程 8080 pid 零变（沿 HOTWIRE ≤5s
  读数形制）；
- **AC-5 零回归**：六册基线只增不减（parity 51/0、consume_legs 16/16、termdom 现
  随滚值、monitor 92/92、obs 26/26、registry 53/53）＋R6 前置＝既有整图提交活体
  冒烟一轮零变；
- **AC-6 两闸分立（现段口径）**：文件准入判定与注册名可生成判定各读各源直证
  （族册路径 grep ＋读腿路径 grep 互不包含对方数据）；措辞时态注记随产品转正批版
  （会签件 §D 澄清项在册）；
- **AC-8 在册模闸语义（活体）**：在册模提交册外权重图→拒放 `not_in_registry`；
  在册项三段路由行为与现势等价。

### ④ 边界约束

- 前置：SWITCHCTRL 票收口后方可开工（串行闸机械序）；
- **族册 gateway_weights.yaml 退役路径（边界白纸）**：在册模下准入闸改读注册表＝
  能力真源迁移；族册**不吸收注册数据**（不转存硬闸）＝族册文件本体不入本票射程、
  观察一拍后 OPS 薄票退役；直通模下族册不生效（HR-SPLITSWITCH 在册）；
- P-3 边界：配方册维持纯图哈希键；注册名维度不增挂；若观察面出现热改→哈希漂→
  配方失联实发证据，升维另票重裁（丙案彼时一并重议）；升维若需携带注册字段进
  我方册＝触不转存硬边＝须回流产品票重裁（产品席联动②硬边沿册）；
- NAS 后半段跨机换载体（HTTP）＝另票（读腿已抽象＝只动一枚件）；
- 同源引用纪律：AC/条目编号真源＝PRDDOC v0.2 增补段；三枚收敛值真源＝会签件；
  本票只指不复写；
- 回执落 `.collab/returns/`；完工 commit 前缀〔REGCONSUME〕；文档随滚（APIDOC
  路由闭集随滚＋注册名提交节＝转正批版后投递归主理人闸）＋MANIFEST 版本针；
- 换码上线＝四段部署流程沿册＝部署动作独立票闸。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`gateway/plugins/comfy_split/registry_face.py`、
  `gateway/plugins/comfy_split/comfy_gateway.py`、
  `gateway/plugins/comfy_split/plugin_declaration.json`、
  `tests/selftest_registry_consume.py`、`tests/selftest_termdom_rename.py`、
  `tests/selftest_consume_legs.py`、`.collab/architect/registry-consume-对表读数-20261217.md`
- deny_globs：`gateway/plugins/comfy_split/gateway_weights.yaml`、
  `gateway/plugins/comfy_split/split_rules.py`、`data/comfy-split-leg/**`、
  `monitor/**`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`config.json`、
  `docs/**`
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 放行登记（票面尾段 append）

（待放行笔）

## 勘正注记（票面尾段 append·开票席改笔权笔·不改前文）

- §②-5／验收③「路由册静态闭集钉随滚（在册 14→15 枚）」「计数＝15」面值＝**起笔时点差**：
  票 draft 起笔窗（`6490980`）现读路由册基线 14 枚成立；开工窗（SWITCHCTRL 收口笔后）
  基线已随 SWITCHCTRL 写面路由入场滚至 16 枚，本票随滚现算＝**16→17**（termdom 回执/QA
  判词独立复跑 67/0·路由册钉 17 在册）。验收判据实质＝**相对式＋1 成立**（只增一枚
  `POST /comfy/generate`＝设计内语义零变）＝面值差以本时态注记消解，不改前文；
  归因与口径沿产品席观察①点名＋HU-SWITCHCTRL-1 现读数随滚如实登记先例（改笔权＝起草席，
  本笔＝架构席〔REGCONSUME-补账〕落字·2026-12-17）。

# 签认件 · TK-DEF-BRIDGECID-20261220-1 · 产品席两签（节点1 产品交付签＋节点3 产品范围签）· 2026-12-20

- 席位：产品席（software-team-product，ticket-scoped·单席串行窗）
- 对象：票面 `.collab/tickets/TK-DEF-BRIDGECID-20261220-1-bridge-cid-blindness.md`（现读 blob `ed9c981645b2…`＝ZHICAI10 登记「票 blob ed9c9816」对等直证＝票面自开票起零改写）
- 性质：节点1→2 产品交付签＋节点3 产品范围签＝零走账零 commit 零代码零改票面（本窗只读＋出本判词件＝写域唯一产出）
- claim 登记表引用：未引用＝投递前对账槽行义务不适用（申报行，沿 ZOMBIECLEAN 两签同口径）
- 账本在册直证：`states.json` 匹配件 `BRIDGECID-20261220-1` 在册（ZHICAI10 开票入场笔已建账）＝本签非账外状态引用

## 现读核证要点（两签共用底账·全部轻量只读）

1. **票面码面钉现值对等**：`git hash-object` 实算＝comfy_gateway.py `09da44096e3ce86e…`＋collector_proxy.py `2a6b55e5742ec864…`＝票头「现读起点码面钉」逐字对等；HEAD 现点 `7395346`，ANCHOR `2baa17c` 为其祖先且 `2baa17c..HEAD` 区间 gateway/ tests/ 零提交＝起草轮钉至本签窗零滚＝签认新鲜度成立。
2. **票源三链可溯**：①作者律文原话＝TK-OPS-WSEQUIV-20261220-1 §一在册（2026-12-20 18:46 定版「有任何一点儿交互消息上的不同就是不合格」）；②主理现网直证＝DECISIONS.md DEC-HOST-2026-12-20-ZHICAI9（三跑读数＋A/B 单变量成因实验）／ZHICAI10（开票入场登记）／ZHICAI11（派席违纪＝与本票实体无关的处置笔）三节现读在册；③证据六件＝commit `2baa17c` 实查 stat 面含读数 md＋wsframes jsonl＋verdict json＋handshake txt＋DECISIONS＋MANIFEST（录流器 `.scratch/G5REC_WS.py` 现读在场＝.gitignore:13 `.scratch/` 下现成可复跑件，与票注「复用现成件零改零新落」一致）；裁定件 ADR-WSEQUIV 居 `.collab/architect/` 在场。
3. **缺陷面值码面直证**：`_BRIDGE_SUB_NS = "facade-bridge-"` :4228 在场；`_bridge_conn` 订阅腿 :4289 `params={"clientId": _BRIDGE_SUB_NS + name}` 现读对位；`"facade-" +` 拼接字面族 gateway/ 恰 8 命中（:1923/:2144/:3290/:3403/:3506/:3585/:3616/:3658）＝两族名册构造性永不同值＝票面①缺陷陈述属实；`_bridge_cid` 全仓零命中＝未施工白纸＝签认对象＝修复前状态。
4. **裁决链无候裁面**：等价律本体＝作者 L0 已裁；修复方向＝架构席开票席落值（裁定一＝桥名唯一提交 cid·`_bridge_cid` 双端同一具名函数单源共读＝构造性同值），主理已授权自裁（票头候裁点白纸）＝产品席不裁方向、只签需求面与范围面＝权属各居其位。
5. **G5 红态读数对等**：verdict json 现读＝`all_green: false`，C6/C7 `false`，frame_type_counts 仅 status×1＋合成 start/success 各 1＋EOF＝「零段图事件帧」＝缺陷现网级坐实＝与票面①现损面陈述一致。
6. **夹具盲区陈述对等**：`selftest_wsequiv_passthru.py` 现读 `_bridge_event(` 直接喂帧 3 处＝订阅腿 cid 面不在其射程＝票面①「夹具盲区」属实＝载荷③补格必要性成立。

## 签一 · 节点1 产品交付签（票面需求面／票源可溯）——**同意**

- **需求面成立**：本票需求＝恢复作者已定版等价律的现网兑现（拆分任务上游 WS 只剩会话边界帧＝75s 级任务零进度零节点可见性＝H3 i2v 等在册拆分族每一发受害）。作者律文即需求本体＝L0 在册＝零产品语义新增自述**属实**：载荷只恢复本应在场的原生帧（executing/progress/executed/execution_cached＝ComfyUI 原生帧型，ADR 等价律帧族在册），零新对外词汇、零新对外报文型、零新开关。
- **产品闸判据**：律文在册即产品闸已过＝票头「产品闸状态＝不适用新裁」自述**属实**（WSEQUIV §一＋ADR-WSEQUIV 双件在册＝闸的满足凭据非本席新裁）。
- **前端三闸输入声明不适用自述属实**：零前端面（网关内部 cid 构造＋内核门 101 响应补一头）；查询面零扩键（零新路由零新字段——parity/consume_legs 钉面现读未见扩目）；WS 帧面零扩键（前转帧＝宿主原生帧逐字节保留沿 ADR 律面）。
- **灰度具名声明不适用自述属实**：全仓现读无流量切分/百分比灰度机制（switch_proxy ＝布尔开关控制面非百分比灰度）；cid 语义上线即全量生效＝换码上线独立票闸（L2 用户专属）在册＝不存在新旧订阅形制并存窗；唯一现网判据＝G-G5 复跑格。
- **验收机械可判性**：G-B1..4 全为桩捕获/文本级 grep/哈希恒等机判，G-G5 为 verdict 键面值判（C6/C7/C8 绿＋frame_type_counts 逐型 ≥1＋all_green=true）——无一格依赖目测裁量。
- **判词**：票面需求面自包含、票源三链（作者律文＋主理直证＋证据入链）全可溯、三不适用声明现读核属实——**产品交付签＝同意**。

## 签二 · 节点3 产品范围签（载荷两刀＋夹具 G-B1..4＋G-G5＝范围无外溢）——**同意**

- **刀一（comfy_gateway.py cid 对齐单刀）范围合格**：`_bridge_cid` 具名纯函数＋八提交点实参换形制＋注释面滚正＝全居仓机制层；桥身份零外泄律沿册不破（ADR §:46 直读＝`facade-bridge-<host>` 永不入上游帧/回包；`_conn_targets` 现读 :3860-3873 只消费 `job.client_id`＋`WS_CLIENTS` 注册面＝段 cid 从不入该面＝票面理由 3 码面直证属实）；`_BRIDGE_SUB_NS` 面值零改；抑制闭集/TASKERR 双臂/`_deliver`/`h_ws`/合成三帧两腿零触入 G-B4 哈希验收格＝禁动面有格可验。
- **刀二（collector_proxy.py 一行）范围合格**：现读 :2447-2449 确只发 `Upgrade`＋`Sec-WebSocket-Accept` 两头＝补 `Connection: Upgrade`＝RFC6455 §4.1 手响应闭集补全＝超集语义（浏览器/裸 socket 零扰动＝录流器自身即宽松客户端现网直证在册）＝互操作修复非对外语义新增。
- **夹具 G-B1..4 范围合格**：全落 tests/；G-B1 同值律机判＝直咬本缺陷根面（订阅 cid 盲区补合）；G-B2 旧形制退场文本级机判沿 extenum F2/wsequiv W-7 同族先例；G-B3 名缺位具名拒＝缺位不猜＝与产品纪律「面值不猜」同构；G-B4 零触恒等＝禁动面守卫。
- **G-G5 现网复跑格范围合格**：录流器现成件复用零新落＋凭据工序沿 KEYSEED 脚本化（双册种→burn→401 复验→裸 key 零残留＝G5REC §一 闭环形制在册）＋读数落 `.collab/evidence/`＝现网级唯一判据与夹具双咬合＝无外溢。
- **随修钉三枚（parity P1／termdom G-V4／consume_legs）**：沿册随修口径＝钉值滚现值非加格非弱化＝台账形制非范围扩张。
- **租约写域闭集**：`gateway/** tests/** .collab/evidence/** .scratch/<票号>/** returns/engineer/**`＝docs 产品三件套／plugin 契约面／monitor·reporting 面／data 运行面零触＝产品交付面出射程零伤。
- **范围外溢扫描**：载荷无一是向外契约滚更、无一向对外新键、无一向开关面（无开关随码＝正确性律沿 WSEQUIV 先例）；登记级观察损失＝宿主 history `client_id` 取证指回字面退场＝取证腿由 prompt_id 三源承接＝产品面（任务进度可见性）为净修复净增强非受损——**产品范围签＝同意**。

## 非阻塞观察三则（登记级·不触签效·供走账席/施工席参考）

1. **V 腿行号锚偏移两行**：票面裁定一/刀一列 :3618，现读 V 腿 `_submit(… "facade-" + tag + "-V" …)` 实在 :3616＝枚数八处核属实（grep 恰 8 命中含 :3658），named anchor 唯一可指认＝无碍判定；刀一.2「拼接八处＋passthrough 一处」枚举口径可读作 8+1，退场面闭集以现读 grep 恰 8 命中为准（passthrough :3658 计入内）＝施工侧逐点以现读为位即可。
2. **证据两件套 C8 表述不一**：G5REC 读数 md §二跑3 记「C8 红（零帧＝无从判）」，verdict json 现读 C8＝`true`（零 progress 帧下 vacuous 绿）＝判读叙述与 json 键面值不一致＝不影响缺陷坐实（C6/C7 两件套同红）；G-G5 复跑格已含「progress 原生面帧数 >0」硬约束＝vacuous 漏洞已闭＝登记级。
3. **定级射程外注**：票面 P1 为架构席建议值＝按 D-20261218-GRADING，缺陷定级确认归 QA 双复核链＝非产品席签射程＝本签不涉定级表态。

## 签字表态

- **产品交付签＝同意**（节点1→2 离开依据：需求面＝作者 L0 律文在册的违律修复·票源三链全可溯·三不适用声明现读核属实·验收全机械可判）
- **产品范围签＝同意**（节点3 离开依据：载荷＝两刀＋夹具 G-B1..4＋G-G5 复跑格＋随修三钉＝闭集无外溢·零对外契约/词汇/开关新增·租约写域不触产品面）

签字名原文供走账席引用：`产品交付签`／`产品范围签`。

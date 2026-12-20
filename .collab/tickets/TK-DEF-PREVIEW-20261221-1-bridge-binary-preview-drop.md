# TK-DEF-PREVIEW-20261221-1 · 缺陷修复票：WS 桥订阅腿静默丢弃二进制帧＝preview 族对上游天然失明（直投 14 枚 vs 分段 0 枚＝违 WS 透传等价律·现网级残面）

状态：**draft**（票体四字段＝架构席专笔＝本件起草未建账；建账与桶搬移 drafts/→tickets/ 归主理 state-transition 笔；租约见 §租约建议）

## 票头（登记区）

- 票 ID：`TK-DEF-PREVIEW-20261221-1`
- 票型：缺陷（修复票·网关桥订阅腿二进制帧透传单刀）
- 缺陷账：PREVIEW-BRIDGE（DEF-LIVE 型在册账外新笔＝沿册候裁项 R-2 转票；落账与定级追认归主理收口登记）
- 定级：**P2（建议·中）**——等价律违律续存面（正确性律＝违律定级基座高），但现网伤害面仅 preview 视觉族缺（任务生命周期 JSON 帧族装载后已全到达＝G5REC C1..C9 全绿在册）＋无脏资源＋对照 BRIDGECID P1（全任务事件面零到达）＝同律残面降一档；§18⑩ 定级确认归决策者＝本席只出建议值
- 起草席位／修票权席位：架构席（本席＝开票实例·零施工）
- 开端读数：ANCHOR＝`9455ff9`（起草轮实跑 `git rev-parse --short HEAD`）
- 现读起点码面钉＝comfy_gateway.py blob `a0869f739a4c3bf25cb1aa654c34cf1099d39995`（起草轮 `git hash-object` 实跑＝装载窗 f855b55 码面＝parity P1 现值）
- 票源＝**作者律文**（WS 透传等价律定版原话 2026-12-20 18:46，TK-OPS-WSEQUIV-20261220-1 §一在册：「上游消费分段插件的 WS 和消费不分段工作流投 ComfyUI 直接得到的 WS 有任何一点儿交互消息上的不同，就是不合格」）＋**QA 两样本对拍直证**（G5-TWOSAMPLE §二/§三-4＝preview opcode 2 直投 14 枚 vs 分段 0 枚；G5REC-装载后 §五「沿册未闭」R-2 沿登）
- 起票依据＝证据已在册：`.collab/evidence/G5-TWOSAMPLE-两样本逐行对拍账-20261220.md`（逐型缺额账＝preview 族 −14）＋`G5BASE-direct-frames-20261220.jsonl` 三件（直投基线含二进制帧）＋`G5REC-wsframes-20261220.jsonl`／`G5REC-verdict-20261221-postload.json`（分段面 preview=0）；裁定件＝`.collab/architect/裁决-PREVIEW-二进制帧差异线-20261221.md`（本票直装其 §一覆盖裁定/§二方向落值/§三定级）
- 前置票：无施工前置（BRIDGECID 已完结 94ce7498＝cid 刀不触订阅腿二进制臂＝本缺陷为等价律正法后裸现的第二缺面，非其回归）；串行闸见 §租约建议
- 候裁点：**无**——修复方向落点系开票席职权（BRIDGECID 先例＝主理已授权自裁沿册），本席落值＝裁定一（方向①）；等价律覆盖二进制族＝律文本体（作者 L0）射程＝无候裁面（裁决件 §一）
- 止痛归因声明：**不适用**＝本票＝成因直修（桥腿透传＝恢复二进制帧在场本体），非兜底止痛；无合成回场面（裁决件 §二＝二进制零改写零转码＝合成族禁回场沿 BRIDGECID 证伪③同判）
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关插件进程内桥订阅腿（`_bridge_conn` :4315-4335 入帧循环）＋广播池孪生发面（新 `_send_ws_bytes`）＝仓内进程执行，无平台外 harness；
  ② 状态持有问＝我方新增状态＝**桥连接级局部窗变量 `cur_pid`**（非全局表非缓存＝连接生命周期内帧序构造性置位/清除＝TCP/WS 同连接有序＝宿主单实例队列串行语义承接）；
  ③ 失效归属问＝ComfyUI 宿主「执行中向提交同值连接发 preview 二进制帧」＝宿主语义事实（直投基线 14 枚在场＝G5-TWOSAMPLE 直证；cid 对齐后桥订阅连接＝提交同值连接＝BRIDGECID 完结后该前提已现网直证）＝上游若停发 preview＝本差异线前提失效＝证伪条件①即另案；网关侧丢弃臂（:4322-4323 `!= TEXT → continue`）错归本仓工程师修（夹具新格可回读可修）
- 三域归属：仓机制层。
- 威胁实例背书＝不适用（无安全面；跨任务 preview 不串播＝窗相关路由防的正是这面）。
- 产品闸状态：不适用新裁（零产品语义新增＝修的是作者已定版律的现网违律面＝律文在册即产品闸已过；裁决件 §一-3＝豁免收窄权在作者不在本席）。
- 产品符合性确认：验收格全机械可判；关键例子＝H3 i2v 拆分链真任务 G5 复跑＝opcode 2 帧分段面在场（C10）＋C1..C9 恒绿＋all_green=true。
- 前端三闸输入声明＝不适用（零前端面＝仓内 grep 现读无 preview 消费腿；查询面零扩键；WS 帧面零扩键——只恢复本应在场的原生二进制帧）。
- 灰度判据：**具名声明＝不适用**。理由＝本仓无流量切分/百分比灰度机制＝桥腿透传语义上线即全量生效（沿四段部署流程＝换码上线独立票闸在册）；观测面＝G5 复跑格（G-G5 扩格）为装载后唯一现网判据。

## ① 目标（缺陷面值全誊＋归因）

**缺陷：** 网关→宿主 WS 桥订阅腿 `gateway/plugins/comfy_split/comfy_gateway.py` `_bridge_conn`（:4315-4335）入帧循环 :4322-4323 `if msg.type != aiohttp.WSMsgType.TEXT: continue`＝宿主发的二进制帧（preview JPEG·opcode 2）被**无条件静默丢弃**＝对上游天然失明。cid 对齐刀（BRIDGECID）只修 JSON 帧族到达面，不触此臂。

**直投侧事实（G5-TWOSAMPLE 逐行对拍账在册）：** 同一 H3 i2v 整图直投 comfy-V6＝WS 流含 `__binary_preview__`（opcode 2 JPEG）**14 枚**；同图经网关分段＝preview **0 枚**＝逐型缺额账第二族（−14）。

**现损面：** 装载后（G5REC 2026-12-21）JSON 任务事件帧族全到达（127 帧·C1..C9 全绿）＝preview 二进制族为**唯一残存差异线**＝违等价律现网级残面（裁决件 §一：preview 帧＝直投样本 WS 同连接上的交互消息＝律文字面射程覆盖）。

**归因分解前置（开工轮第一读腿＝裁决件 §一-4 悬点入票）：** 「分段面 preview＝0」有两可并存因：(A) 桥腿丢弃（码面现读坐实＝:4322-4323 无条件臂＝缺陷本体独立成立）；(B) 拆分方案剥 preview 节点（安置面未现读确认）。开工轮现读＝现算拆分产物节点集 vs 直投图节点集对拍（只读）：preview 节点族在拆分图在场＝(A) 成立走本票载荷；不在场＝**证伪条件①命中＝停手回流架构席**（拆分保真面另案＝非本票射程）。

**夹具盲区（如实）：** `tests/selftest_wsequiv_passthru.py` W 族向 `_bridge_event` 直接喂 JSON 帧＝跳过订阅腿 msg.type 面＝「二进制帧前转」不在其射程＝W 族全绿与 preview 残面不矛盾＝本票必补订阅腿二进制咬合格（载荷⑤）。

## 裁定段（开票席落值·一枚）

### 裁定一＝修复方向＝方向①「桥订阅腿透传二进制帧·同腿执行窗相关路由·零改写直传」

- **规格：**
  1. `_bridge_conn` 入帧循环维护**连接级局部窗变量** `cur_pid`：JSON 帧 `type == "execution_start"` 且 `data.prompt_id` 在册可查（`SEG_JOBS`）→置位该段 pid；`type == "executing"` 且 `data.node is None`（会话收哨）→清除。置位/清除仅经该腿帧序构造性给出＝零全局表零缓存。
  2. `msg.type == aiohttp.WSMsgType.BINARY` 分支：`cur_pid` 非空 → `SEG_JOBS.get(cur_pid)` → `job` 在场 → `_send_ws_bytes(msg.data, _conn_targets(job))` 原字节前转（零封装修改零转码＝「唯一允许变换＝pid 重映射」律面对无键二进制族＝恒等变换）。`cur_pid` 空或不在册＝零前转（「不在册 pid 零前转」路由语义沿册＝非泄漏）。
  3. 新增具名 `_send_ws_bytes(payload, conns)`＝`_send_ws`（:3855）字节孪生＝同池 `WS_CLIENTS` 同摘除臂（`await ws.send_bytes(payload)`＋except 摘除）＝**一池两发面（JSON/bytes）＝池不 fork**（复用清单「禁第二广播器」滚正注记随刀）。
- **窗相关路由合法性（多任务并发窗歧义消解）：** 宿主单实例队列串行（一次一 prompt＝本仓 lane 并发模型与 T/V 排队语义同源在册）＋同腿帧序界（WS 同连接有序）→preview 帧必落该 prompt 执行窗内＝归属由帧序构造性给出，非时间窗启发非猜测。窗间带（收哨后至下一开跑前）若出现二进制帧＝零前转（保守侧＝宁缺勿串播）＝登记级残留（§④）。
- **旧丢弃臂退场不留双形不留开关：** `!= TEXT → continue` 改为 TEXT/BINARY 双分支（else 族＝close/closing 等仍断循环沿 aiohttp 语义）；等价律＝正确性律＝无开关随码沿 WSEQUIV/BRIDGECID 先例。
- 理由四条：
  1. **J-17 甲零触**＝零新连接＝复用每宿主恰一条常连（裁决件 §二）；
  2. **桥身份零外泄律零触**＝二进制字节面无身份字段可泄；路由居网关内（`_conn_targets` 只消费上游提交路 `job.client_id`）；窗相关路由防跨任务 preview 串播＝外泄面反而收窄；
  3. **上游连接面已承二进制**＝门桥 `_door_ws_bridge` :6176-6179 TEXT/BINARY 双分支透传先例＋内核 shim `_read_loop` :6861（opcode 0x1/0x2 入队）＋`send_bytes` :6884＝现网唯一缺口＝广播池无字节发面＝孪生补齐即闭环；
  4. **方向②（上游二进制旁路通道）否**＝每任务另腿连接违 J-17 甲＋第二通道机制＋订阅晚于提交首帧窗竞态（BRIDGECID 裁定一.4 否按段 cid 同判据沿册）；**方向③（登记级豁免）否**＝律文边界收窄权在作者 L0 不在本席（裁决件 §一-3）＝仓内前端零 preview 消费腿（grep 直证）与 A 侧消费面未知均不构成豁免理由、只构成知会内容。
- **如实登记观察级影响（登记级非阻断）：** preview JPEG 十 KB 量级·14 枚/任务＝转发增量流量可忽略；A 侧（#6 线程）若消费 preview＝装载窗对外知会另笔（§随装载另笔）。

## ② 载荷

### 刀一（comfy_gateway.py·桥腿二进制透传单刀不合拆＝窗置位＋BINARY 分支＋孪生发面＝同一律三面，拆窗＝半桥腿携丢弃臂过夜）

1. `_bridge_conn`（:4315-4335）入帧循环改写＝TEXT/BINARY 双分支＋`cur_pid` 窗变量（§裁定一规格 1/2）；BINARY 分支零改写直传。
2. `_send_ws_bytes(payload, conns)` 具名孪生新增（:3855 `_send_ws` 邻域＝§裁定一规格 3）；`_send_ws` 本体零触。
3. 律文注释面随刀滚正＝文件头 :23 帧族面值行补二进制 preview 一枚＋`_bridge_conn` 律注（「作者裁 12-20 18:46 等价律＋G5-TWOSAMPLE preview 差异线裁决」）＋`_send_ws` 复用清单注记滚正（一池两发面）。
4. `_bridge_event`／抑制闭集五枚／TASKERR 臂A臂B／`_conn_targets`／`_deliver`／`h_ws`／`_door_ws_bridge`／合成三帧两腿＝**零触**（哈希恒等入验收格 G-P4）。

### 随修钉

5. parity P1 `comfy_gateway.py` 钉 `a0869f73…`→载荷后现值滚（沿册随修口径＝P0 目录闭集零变＝判定结构零变＝非加格非弱化）。
6. termdom 系函数体钉族：开工轮现读现算申报——若 `_bridge_conn` 在钉＝合法改码随修滚；`_lane_worker`/`_submit`/`_wait`/`h_interrupt`/`_deliver` 等未触钉零触恒等直证。

### 夹具（tests/·补订阅腿二进制盲区＝本票必判格）

7. 新格册（并入 `selftest_wsequiv_passthru.py` 扩 P 族或另册，工程师落点自定·票面钉名）：
   - **G-P1 窗相关透传机判**＝进程内 `_bridge_conn` 夹具（`app["sess"].ws_connect` 桩喂合成消息序列：execution_start(在册段 pid)→executing(node)→BINARY×N→progress→executing(node=null)→BINARY×M）＝上游收桩捕获＝窗内 BINARY 逐枚**逐字节恒等**前转＋窗外（收哨后）M 枚零前转＋定向面＝`_conn_targets(job)` 对位；
   - **G-P2 不在册零前转**＝cur_pid 置位腿查键失败（SEG_JOBS 不在册）／cur_pid 未置位＝BINARY 零前转（如实登记：G-P2 对未施工码亦绿＝非先验红族＝防回归格）；
   - **G-P3 丢弃臂退场文本级机判**（沿 extenum F2/wsequiv W-7/BRIDGECID G-B2 同族）＝`_bridge_conn` 函数体恰零命中 `!= aiohttp.WSMsgType.TEXT` 字面＋`WSMsgType.BINARY` 分支在场恰一处；
   - **G-P4 零触恒等**＝`_bridge_event`/`_send_ws`/`_conn_targets`/`_deliver`/`h_ws`/`_door_ws_bridge` 整函数哈希＝起点码面现值（开工轮现算自钉沿 O-4 句式诚实申报）。
   - 先验红在册＝开工轮对未施工码（a0869f73）直跑新格，红读数落 `.scratch/TK-DEF-PREVIEW-20261221-1/`（G-P1/G-P3 设计内先验红＝现码丢弃臂在场；G-P2/G-P4 如实登记非先验红族）。
8. 邻册复跑全绿＝wsequiv W-1..W-7＋B 族（喂帧面＝盲区已知＝复跑防回归非修复判据）＋taskerr＋termdom＋extenum＋parity＋consume_legs。

### G5 现网复跑格（复跑判据必须含「preview 帧现网在场」＝现网级唯一判据）

9. **G-G5 扩格**＝装载后录流器 `.scratch/G5REC_WS.py` 复跑 H3 i2v 拆分链真任务（凭据工序沿 KEYSEED 脚本化：label 双册种→跑→burn→复验 401→裸 key 零残留）＝verdict 判据：C1-C9 沿绿 **＋ 新格 C10＝录流面 opcode 2 帧计数 ≥1**（录流器已记 opcode∈{1,2} 入帧＝帧件现读可判；`.scratch/G5REC_WS.py` 现成可复跑＝若统计腿需补 opcode 计数字段属取证窗件随修不入生产码）＋all_green=true＝读数入 `.collab/evidence/` 落件。夹具 G-P1 与现网 G-G5 双咬合＝订阅腿二进制面不再盲区。
   - C10 前提钉＝开工轮归因分解读腿（§①）确认 preview 节点族在拆分图在场；不在场＝证伪①触发＝C10 不落绿不落红＝票停。
   - 诚实限制登记（裁决件 §四）＝preview 内容随采样步态不可复现＝C10 判**在场性**（计数＋字节面合法 JPEG），非与直投基线逐字节相等。

## ③ 证伪条件（任一命中＝停手回流架构席，不带病施工/带病收尾）

- ①拆分保真前提翻：开工轮归因分解读腿（拆分产物节点集 vs 直投图节点集现读对拍）显示 preview 节点族**不在拆分图**＝分段面 0 枚第一因＝拆分剥节点＝本票桥腿修不出在场帧＝另案（呈停手件候裁＝裁决件 §一-4）。
- ②宿主发帧前提翻：G-G5 复跑＋直连宿主探针（桥 cid 同值连接直读宿主 /ws）显示宿主对分段任务**不发**二进制 preview（节点在图仍零发）＝「执行中向提交同值连接发 preview」前提对分段图失效＝成因定性动摇＝停手候裁。
- ③窗歧义实测命中：现读/G-G5 读数出现窗间带二进制帧或跨任务串播迹象（窗变量归属与帧序对位不符）＝宿主实例内并发前提动摇＝停手候裁（裁决件 §二多任务窗评估触发面）。
- ④合成回场禁：任何以 JSON 封装/转码/补造二进制帧的形制在场＝违「零改写直传」＝验收即红（BRIDGECID 证伪③同族）。

## ④ 边界与残留风险（如实登记）

- 窗间带（收哨后至下一 prompt 开跑前）落二进制帧＝零前转＝保守侧宁缺勿串播（登记级；G-P1 已钉该臂）。
- 宿主热换（profile 热读）窗＝supervisor 重连＝窗变量随连接重建＝重连窗 preview 缺失＝与原生断连丢帧同族（ADR-WSEQUIV §七观察沿册＝等价事实非缺陷）。
- passthrough full 腿（WSEQUIV §一-5 补登记）＝同一查键腿自动覆盖＝窗置位依赖执行段 execution_start 帧在场＝passthrough 任务原生 start 帧在场（桥订阅 cid 对齐后直证 G5REC）＝登记级对位。
- 上游不带 clientId 连接＝`_conn_targets` 广播回落臂＝二进制同臂承接＝定向语义零分叉（G-P1 定向面对位）。
- 前端/前端面＝仓内零 preview 消费腿（grep 直证）＝A 侧消费面未知＝知会随装载窗另笔。
- 随装载另笔（不入本票码面）＝对外知会随装载窗（A 侧 #6 线程语境）＝WS 面新增二进制 preview 帧在场＝消费方若按「全 TEXT」硬解需适配＝预告先行律沿册（API-DOC §3.3 :364 换码提前通知律）；API-DOC §3.2 帧族行补二进制一枚＝APIDOC 随滚先例另笔。

## 纪律与回流

归因分解读腿→先验红在册→载荷→随修→复跑全册→G-G5 扩格现网复跑→回流 `.collab/returns/engineer/RTN-TK-DEF-PREVIEW-20261221-1-v1.md`。零 commit／零走账／票面四字段零触（本席）。无开关随码（等价律＝正确性律）。解释器基座＝C:/ProgramData/Anaconda3/python.exe。

## 租约建议（供主理 B2 实例化·签注权＝架构席另笔 countersign 后落）

```json
{"lease_id": "lease-TK-DEF-PREVIEW-20261221-1",
 "ticket": "TK-DEF-PREVIEW-20261221-1",
 "holder": "engineer",
 "path_globs": ["gateway/**", "tests/**", ".collab/evidence/**", ".scratch/TK-DEF-PREVIEW-20261221-1/**", ".collab/returns/engineer/**"],
 "countersign": "architect:6b847e95bed9fd10",
 "countersign_note": "呈报值＝现算 sha256(\"TK-DEF-PREVIEW-20261221-1\")[:16]＝6b847e95bed9fd10（沿 BRIDGECID 9d814c6f 先例口径）＝主理位核验照例",
 "note": "写域 glob 沿 gateway/** tests/** 先例形制；.collab/evidence/** 为 G-G5 扩格读数落件＋.scratch 具名先验红窗（dev-discipline 落位）；G5REC_WS.py 复用现成件＝若补 opcode 计数统计腿属取证窗件随修（不入生产码）＝该笔零写生产域"}
```

- 串行闸注：单工程师单刀（comfy_gateway.py 单件＋tests）；归因分解读腿与开工轮现读同轮完成＝零独立窗口；与在途他票现读无写域交集＝可并行（QA 只读面不占租约）。

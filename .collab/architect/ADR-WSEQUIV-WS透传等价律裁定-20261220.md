# ADR-WSEQUIV · WS 透传等价律裁定（J-18 甲投影面翻案退场）

- 律源＝用户（作者）裁定 2026-12-20 18:46（原话要义）：「ComfyUI 分段插件就是要聚合内部分段后的 WS 为对上游的统一 WS，上游的体验和直接接入 ComfyUI 的 WS 完全一致，一切额外的动作都是画蛇添足的多余动作！……只要上游消费分段插件的 WS 和消费不分段工作流投 ComfyUI 直接得到的 WS 有任何一点儿交互消息上的不同，就是不合格。然后才是分段插件需要负责按 task_id 或指纹做任务路由、分段任务聚合等任务管理职责。」＝**WS 透传等价律**定版。
- **翻案入册（白纸·不留双形）**：本裁定推翻 **J-18 甲裁定**（2026-11-25「零 node 键／带重投影／段明细丢弃」投影面＝当时用户认可过，现作者明确翻案）。J-18 甲及其全部衍生形制（带投影、单调钳制、node 键剥离、超白名单键帧丢弃、合成 progress）**自载荷笔起退场，不留双形、不留开关**。现行码面律文锚点＝`_bridge_event` docstring（comfy_gateway.py :4243-4251「this IS the interception face V-d's red state exercises」）＋:4277-4280 native-sample-law 随体注＝两处随刀滚正为 WSEQUIV 律面。
- 出品＝架构席 2026-12-20（裁定件＝裁定正文＋退场清单＋验收钉形制建议＋施工刀拆法与合窗时序建议；零代码、零走账）。
- 取证方式＝现读在册（禁凭记忆）：插件 `gateway/plugins/comfy_split/comfy_gateway.py`（工作树态＝EXTENUM 载荷未入链，哈希 `397151ef…`）——上行连接腿 `h_ws`（:5022-5035＝WS_CLIENTS 注册＋开局 status 帧）与内核形制对位腿 `_runtime_ws_session`（:6892-6909）；拦截面本尊 `_bridge_event`（:4242-4302）＋带投影源 `_job_bands`（:4200-4239）＋钳制水印位 `Job.seg_bands/progress_last`（:310-311）；常连订阅腿 `_bridge_conn`（:4305-4325＝clientId=_BRIDGE_SUB_NS+name）＋`_bridge_supervisor`（:4328-4348）＋命名空间锚 `_BRIDGE_SUB_NS`（:4196）；广播腿族 `_send_ws`（:3834-3841）＋`_conn_targets`（:3844-3857＝WS-BROADCAST-FALLBACK/WS-TARGETED-PUSH 两具名锚）＋`_deliver`（:3860-3864）；任务路由自然键 `SEG_JOBS`（:381）＋登记/释放臂 `_seg_register/_seg_release`（:1761-1766）＋七调用点（:1916/:2140/:3283/:3408/:3499/:3578/:3609＝T/D/V/B 腿）；任务级合成三帧（`_lane_worker` :4093 execution_start／:4105 execution_success／:4126 execution_error＝D2 timestamp 键律 :4095-4098/:4107）；TASKERR 臂B（:4253-4270＝execution_error 顺带入败因册＝零对外语义）；passthrough 提交腿 `run_passthrough`（:3638-3653＝fpid 提交 :3646 **零 SEG_JOBS 登记**＝现形制 passthrough 任务桥面失明）；k_table 唯一消费者注记（:3881-3882）。测试面现读：`tests/selftest_taskerr.py`（臂B 活体直证 :238-264＝喂 `_bridge_event` 真 execution_error 帧入册＝翻案后**幸存**腿）；`tests/selftest_comfy_split_parity.py` P1 钉 comfy_gateway=`397151ef…`（:472）；`tests/selftest_termdom_rename.py` G-V4 函数体钉族（:3631-3660＝`_lane_worker` `e9e54acd…` 在钉）＋VA-1 `_deliver` async-aware 钉（:3689-3690）；`tests/spike_ws_bridge.py`（W3 帧编解码闸先例＝新钉夹具可用形制真源）。对外承诺面现读：`EXT-2026-12-19-C-A-CGW-API-DOC-v5.md` §3.2（:345-357＝「progress（带重投影钳位，零节点键）」白纸承诺在位＝翻案后该节滚正）。原生帧册＝在册知识＋本仓律文沿册（native 六件族 :4180-4182；帧族全集 status/execution_start/executing/progress/executed/execution_cached/execution_interrupted/execution_error/execution_success；9001 注入桥的 progress 同属原生形）。**本地无 ComfyUI 源码树**（c:/Work/Projects 现读无 execution.py）＝帧册按在册知识＋API-DOC v5 白纸行制取证，未自行检索外部补上下文（席位纪律）。

## 一、裁定结论：WS 透传等价律（定态）

**桥面对上游＝「按 SEG_JOBS 自然键过滤＋逐帧 pid 重映射＋零其他改写」的转发器。上游消费分段插件 WS 与消费不分段工作流直投 ComfyUI 的 WS，在交互消息面逐帧等价；一切合成、投影、钳制、剥离、白名单丢弃全部退场。**

### 1. 等价判据（机读定义）

对上游连接（h_ws/runtime ws shim 出站帧流）与「同一图不分段直投单 ComfyUI」的出站帧流，判等价：

1. **帧类型全集在场**：上游任务生命周期内，原生帧族 {status(连接开局)、execution_start、executing、progress、executed、execution_cached、execution_error、execution_interrupted、execution_success} 中原生在该任务形态下会出的**图事件面**帧型全部在场（零合成补造、零白名单截断）。
2. **帧体原生形制保留**：转发帧的 `data` 键面/值面逐字节＝宿主原值——**node 键保留**（多段 node 图＝组合图节点全集＝与整体跑一致的构成性事实；段注入桥号 9001 族帧亦不滤＝§五 安全边界裁定）；progress＝**逐段原生 value/max 直透**（带投影/单调钳制退场＝上游自行按 node 面理解＝网关不再合成不再钳制）。
3. **唯一允许变换＝prompt_id 重映射**（段 pid→上游提交的网关 pid＝`SEG_JOBS` 自然键换算＝作者裁定「按 task_id/指纹做任务路由、分段任务聚合」的任务管理职责本体）。除此之外的任何改写（换值、换键、造键、丢键、钳值、改名）＝违律。
4. **会话边界归一＝任务聚合计入职责**：执行「开始/结束」是宿主会话边界帧，分段跑会在每段宿主各发一对——按「上游作业＝一次执行」的组合图原生观感，`execution_start`/`execution_success` **归一为网关合成恰各一枚**（现 `_lane_worker` :4093/:4105 两腿＝本律唯一允许的网关自生对位帧，形制沿 D2 原生样本律）；桥面对段级 `execution_start`/`execution_success` 抑制转发（否则一枚上游 pid 收到三对＝与原生一枚任何一点儿不同＝不合格面）。同理桥面抑制 `status`（宿主队列事实多播＝非图事件）与 `executing(node=null)`（会话收哨）。**闭集判据：桥面抑制集＝{status, execution_start, execution_success, executing(node=null), execution_error(见 §三)}，集外帧一律转发（未知新帧型默认前转＝等价律未来兼容臂）。**
5. **SEG_JOBS 注册面补齐（推论裁定）**：`run_passthrough`（:3646）现零登记＝passthrough 任务的 progress/executing 等原生帧现制失明＝与「直投同图」不等价——passthrough 腿必须补登记 `_seg_register(fpid, job, "full")`（自然键闭集扩一枚面值 full＝与 `_LEG_RECOVERY` :3670 full 行同词汇）。等价律射程＝全任务族（split/passthrough 两形一致）。

### 2. 旧投影面退场清单（逐条面值）

| # | 退场物 | 现读锚点 | 处置 |
|---|---|---|---|
| E1 | `_job_bands` 带投影源（k_table 档位→T/D/V 权重带） | :4200-4239 | 整机删除不留双形 |
| E2 | `Job.seg_bands`/`Job.progress_last`（带缓存＋单调钳制水印） | :310-311 | 属性删除 |
| E3 | `_bridge_event` 投影臂：超白名单键帧整丢（:4276-4280）、pid 换网关 pid＋node 剥离＋`{"value":g,"max":1}` 合成帧（:4288-4302）、回退丢弃（:4296-4297）、非 progress 帧全丢（:4271-4272） | :4271-4302 | 全退＝`_bridge_event` 退化为「SEG_JOBS 查键→抑制闭集→data 内 prompt_id 单键换值→_send_ws 定向转发」转发器 |
| E4 | J-18 律文注释面（docstring 投影律自述＋native-sample 随体注） | :4243-4251、:4277-4279 | 滚正为 WSEQUIV 律面（律源注＝作者裁 12-20 18:46） |
| E5 | k_table 唯一消费者退场后的注记 | :3881-3882 | 注释滚正＝k_table 消费面零消费者态如实登记（档案字段本体＋profile.py 观察打印零触＝声明面不随退） |
| E6 | 文件头 `/ws` 面值行 | :19 | 滚正（帧族全集） |
| E7 | API-DOC v5 §3.2「progress（带重投影钳位，零节点键）」承诺行 | outbox v5 :354 | 对外面随刀滚正（见 §七） |
| 幸存 | TASKERR 臂B execution_error 顺带入册腿 | :4253-4270 | **保留**＝先于转发闭集判定入册（臂形制零改＝零对外语义扰动）；`selftest_taskerr.py` 臂B 夹具（:238-264）随转发器新形制复跑恒绿＝登记为幸存直证 |

### 3. 网关自生帧处置（无原生对应物的边界案）——裁：保留合成＋形制贴原生＋具名 code

判据：**「不得悬死」优先于「零自生」**——上游不得因网关域失败而无终态帧；但自生帧必须贴原生形制且具名可辨。三案逐一：

1. **lane 合成 execution_error**（:4126＝含 aux-wait 超时 `RuntimeError` :1842-1845 与执行窗异常两路汇入）＝**保留**。形制滚正＝现 `{prompt_id, exception_message}` 键面补原生键 `exception_type`＝具名闭集 code（建议面值 `gateway_lane_execution_error`；细分归因走 task-errors 败因册臂A 不占帧面）。原生内部键（node_id/node_type/exception_stack_trace/audit_type）**缺位不猜**＝合成侧无宿主节点败＝缺位即诚实形（登记：自生帧＝原生键面减宿主内部键，缺位键恰是「无宿主节点失败」的事实面）。
2. **桥面段级 execution_error**＝**抑制转发**（TASKERR 臂B 入册腿不变）。理由：段败→`_wait` raise→lane except→任务级合成恰一枚；若桥面同帧前转＝同任务两枚 error＋时序竞态（转发与合成赛跑）＝违「恰一次终态」。原生非分段对一次失败也恰出一枚＝抑制后仍等价。
3. **门面级失败**（HTTP 面拒绝＝shape 闸/闸拒/提交拒）＝**零 WS 帧沿现制**＝原生对 prompt 校验失败同样只回 HTTP 400 不广播 WS error＝现形制已等价（登记为等价格非退场项）。`submit_rejected` 臂（败因册/查询面 stub）零扰动。

### 4. clientId/定向语义＝与原生一致，保留零触

- 上游带 clientId 注册（`h_ws` :5027＝内核形制 `_runtime_ws_session` :6899 对位腿）→`_conn_targets`（:3844-3857）按提交路 `client_id` 对齐定向投＋不带 clientId 连接回落全广播＝与原生「提交带 client_id 则事件只投该 client 连接」语义同族＝**保留零触**（两具名锚 --WS-TARGETED-PUSH--/--WS-BROADCAST-FALLBACK-- 沿册）。
- 桥订阅命名空间 `_BRIDGE_SUB_NS = "facade-bridge-<host>"`（:4196/:4309）＝网关→宿主的内部订阅身份，**零外泄律沿册**：该 clientId 永不入任何上游帧/回包（联邦 §二.8 session-ownership 律沿）；上游侧定向判据只用提交路 client_id，桥身份不参与 `_conn_targets` 匹配（现制已如此＝登记为等价保全项）。

### 5. 安全边界变化登记（翻案的直接后果）

- **段内部不再对上游遮**：9001 注入族节点、段图结构（executing/executed 逐节点面、progress 的 node 键）、宿主 pid 换算事实经帧面自然外露＝**作者裁定背书**（「一切额外的动作都是画蛇添足」＋「上游＝受信消费方」语义由 18:46 裁定承担）。J-18「外泄面＝丢弃」安全叙事随翻案退场。
- **EXPVIZ 端口零外露律零波及**：vport/宿主端口/实例身份外露面＝`/gateway/status`、`/comfy/status` 状态面＝与 WS 帧面两回事；本裁定零触暴露面闭集（expose 白名单、ports[] 行制、零端口字面律全部沿册）。
- 既有「key/fp 身份对零入报文」律（:298-318 V-d 消费面闭包）零触＝那是对**网关身份字段**的外露闸，非对宿主帧内容的外露闸，两闸不混。

## 二、逐项裁据补注

1. **合成三帧与转发的分界＝「任务＝一次执行」**：原生直投一图＝一次执行＝start/success/error 各恰一枚、interrupted 按中断事实出。分段后每段宿主是独立 session，会话边界帧天然多发＝不归一即「多出来」＝同样违等价律。归一（start/success 合成＋段级抑制）与透传（图事件面零改写）共同构成「对上游＝一次执行」的唯一形；作者第二句「分段插件负责任务路由、分段任务聚合」即此归一的授权源。
2. **progress 不再合成的独立理由**：分段改变了步数在不同宿主的分布，网关无从按组合图语义重排全局进度（k_table 权重带＝发明值＝档案数据流入也是猜）；原生 progress 本就带 node 键、上游按 node 面理解是原生消费姿势——直透即等价，合成即「任何一点儿不同」。
3. **`_lane_worker` 合成 start/success 两腿的哈希钉处境**：本裁定对 :4093/:4105 两帧构造**零改**（D2 timestamp 键律沿册）；唯 :4126 error 合成腿补 `exception_type` 一键＝`_lane_worker` 函数体合法改码＝termdom G-V4 `_lane_worker` 钉 `e9e54acd…`→载荷后现值现算滚值随登（随修口径沿 TASKERR/P5GATE 先例＝一次改判一钉零二次滚）。

## 三、测试翻案工程

### 1. 现钉退场/滚正清单（诚实申报现读读数）

- 现读坐实：**tests/ 现面无任何一枚行为钉把「带投影/钳制/段明细丢弃」锁为正确行为**——该形制的「红态」只在两处账面在场：①`_bridge_event` docstring 自称「the interception face V-d's red state exercises」（E4 随刀退）；②API-DOC v5 §3.2 :354 对外承诺行（E7 滚正）。主理交接所指「V-d 红态钉族」现读已不可指认＝如实登记翻案对象＝**律文面＋对外文档面两族**，非测试行为钉族（禁凭记忆虚构退场清单）。
- 滚正面（非退场＝随载荷合法改码）：parity P1 `397151ef…`→现值滚；termdom G-V4 `_lane_worker` `e9e54acd…`→滚（§二-3）；VA-1 `_deliver` 钉零触恒等（转发器不触 `_deliver` 本体）。
- 幸存面：selftest_taskerr 臂B（F-10b 等格）＝`_bridge_event` 新形制下 execution_error 入册路逐字保留→夹具复跑恒绿直证。

### 2. 新等价钉形制（建议＝新钉册 tests/selftest_wsequiv_passthru.py）

夹具形制＝**原生帧序列逐型回放→上游腿收包 vs 期望＝原生帧 pid 重映射后逐字节恒等**（进程内 import 直调 `_bridge_event`＋_send_ws 收桩＝零端口零实例沿 VISQUERY 进程内夹具先例；帧编解码对位面沿 spike_ws_bridge W3 先例）：

- **W-1 帧型全集回放**：合成原生流（status/execution_start/executing(node)/progress×N/executed/execution_cached/execution_interrupted/execution_success/execution_error＋一帧未知新型）喂 SEG_JOBS 在册段 pid→上游腿收包＝图事件面逐帧 **除 prompt_id 单键外逐字节恒等**＋未知帧型在场（默认前转臂直证）；抑制集五面值零命中。
- **W-2 progress 直透零钳**：回退序列 5/10→3/10→8/10 全通过＋node/value/max 逐字恒等＋`{"max": 1}` 合成形零出现。
- **W-3 自然键路由**：SEG_JOBS 不在册 pid 的帧零前转（任务路由＝职责本体＝非泄漏）。
- **W-4 passthrough 补登记直证**：run_passthrough 夹具（_submit/_wait 桩）→full 腿在册→该 pid 帧前转在场。
- **W-5 合成 error 形制**：帧键面＝{prompt_id, exception_message, exception_type}＋exception_type 具名闭集命中＋宿主内部键（node_id/stack/audit）零在场。
- **W-6 定向语义回归**：_conn_targets 三臂（带 clientId 对齐定向／缺位连接全广播回落／他 job 定向隔离）现形制在场钉。
- **W-7 文本级机判钉**（沿 EXTENUM F2「字面零命中」同族）：生产码面恰零命中＝`_job_bands` 名、`seg_bands`、`progress_last`、`"max": 1`（合成 progress 字面）、`"weight"` 带计算残迹。

## 四、兼容与消费面影响

| 消费面 | 现行为 | 裁定后 | 性质 |
|---|---|---|---|
| A 侧 /comfy/ws 帧族 | 四型子集（start/progress 带投影/success/error） | 全集超集：executing/executed/execution_cached/execution_interrupted 回面＋progress 原生形（node 键＋逐段 value/max） | **行为换代非加键**＝帧族内容与 progress 语义变＝对外知会必发（§六-4），契约号不滚（帧类型名沿原生律零自造＝API-DOC §3.2 节内重写随刀） |
| A 侧进度语义 | 全局带投影 [0,1] 单调 | 逐段 value/max＋node 键（多次起算＝上游按 node 面自解） | A 侧义务面转「按 node 面理解」＝知会帖必列项（A 侧可能已在适配带投影语义＝预告硬前置） |
| 内核 shim/runtime 形制 | h_ws 语义对位腿＋桥 supervisor 随 runtime 起（:6748 注） | 转发器两形制同源共用＝零第二实现 | 兼容 |
| 状态面（EXPVIZ/GWFACADE/ports[]） | expose 白名单＋零端口字面 | 零触 | 兼容 |
| 败因册（task-errors 两臂） | 臂A/臂B | 零触（幸存） | 兼容 |

## 五、施工刀拆法建议（票号族 TK-OPS-WSEQUIV-20261220-1）

- **单刀不合拆**：转发器改写＋合成帧补键＋passthrough 补登记＋Job 属性删除＝同一律四面，拆窗＝半网关携投影残留过夜（违「不留双形」）。档＝小-中档（改写集中在 :4200-4302 族＋两处小插桩＋新钉册＋两枚随滚钉）。
- 写域（comfy_gateway.py 单件）：①`_bridge_event` 重写为转发器（抑制闭集五枚＋pid 单键换值＋TASKERR 臂B 先判保留）；②`_job_bands` 删除＋Job 两属性删除；③`run_passthrough` 补 `_seg_register(fpid, job, "full")`/finally 释放对称臂；④:4126 合成 error 补 exception_type；⑤律文注释面五处滚正（:19/:310-311 随体/:3881-3882/:4176-4195 节头/:4242 系）。
- tests：新钉册 selftest_wsequiv_passthru（W 系）＋parity P1/termdom G-V4 随滚。
- 无开关随码（等价律＝正确性律非可选特性，沿 EXTENUM §三-4 判据）。

### 合窗装载时序（与候载两腿同文件）

- 现读工作树：EXTENUM 载荷**未入链**（git status＝comfy_gateway/parity/termdom 三 M＋新钉册未跟踪＝基线 P1 钉 397151ef 已随 EXTENUM 载荷预登于 parity :472）。**串行前置＝EXTENUM 先收口入链**，WSEQUIV 刀以入链后现值为钉起点（同文件两票并行＝违写权闭集）。
- 候载腿清点：VIEWSTAT（ed2ec80 已入链·登记「装载候合窗」）＋EXTENUM（待收口入链·待装载）＋WSEQUIV（待开票-施工-装载）＝**三腿同文件＝一个换码窗合装直证**＝一次重启清三笔候载；装载前置三查纪律沿册（MANIFEST 2.79 事故注记＝TK-OPS-SAFELOAD 语境）。
- 时序建议：EXTENUM 收口入链→WSEQUIV 开票（本 ADR 为开票依据）→票前复核→施工→节点4→合窗装载（三腿一次换码）→G5 现网等价直证格（真任务 WS 全帧族录流对拍）。

## 六、对外知会（硬前置＝预告先行）

1. **知会对象＝A 侧（#6 线程语境）**：上游 WS 体验变化＝帧族全集回面＋progress 语义换义（带投影单调→逐段原生带 node）。A 侧可能已在适配「全局 [0,1] 单调进度」语义＝**装载预告必发且先于合窗装载**（outbox EXT-2026-12-2x-C-A-NOTICE-WSEQUIV-v1：变化清单＋适配义务转侧注记＋预告↔装载最小间隔沿换码提前通知律 API-DOC v5 §3.3 :364）。
2. **API-DOC 随刀滚正**：§3.2 事件族节重写（:352-356 四行→全集帧族＋progress 原生形＋抑制集白纸＝「与原生直投等价」白纸承诺）＝APIDOC 随滚先例沿册（v5 现读零内部端口面值律零触）。
3. **J-18 旧承诺回收项登记**：2026-11-25 以来对外「零节点键/带投影」口径＝本知会帖白纸勘正「旧口径废止＝翻案源自作者」，不叙内部裁量史。

## 七、边界与非射程

- 射程＝comfy_split 插件 WS 桥面（上行连接腿/广播腿零触＝现制已等价）＋合成三帧形制＋SEG_JOBS 注册面＋测试/文档面翻案随滚。
- 非射程＝内核 collector_proxy 域零涉；HTTP 门面族（/comfy/* 路由、history/queue/view）零涉；状态暴露面（EXPVIZ/GWFACADE）零涉；排队闸/看护链零涉；A 侧消费适配策略（A 侧义务面）。
- 观察登记：若 A 侧消费面存在「progress 单调」「帧型四枚」硬编假设，其暴露＝知会帖回收项＝本裁定不预判；桥订阅常连在等价律下成为上游帧的内容源，其断连重连窗（M-2 节流沿册）内的帧缺失＝与原生断连语义同族（WS 断连丢帧＝原生无补发），登记为等价事实非缺陷。

——架构席 2026-12-20（裁定件·零代码零走账·J-18 甲翻案白纸入册·本件哈希随 git 链）

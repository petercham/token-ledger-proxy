# TK-DEF-BRIDGECID-20261220-1 · 缺陷修复票：WS 桥订阅 cid 与段提交 cid 永不同值＝桥面对段执行帧天然失明（拆分任务上游 WS 只剩会话边界帧＝违 WS 透传等价律·现网级）

状态：**draft**（票体四字段＝架构席专笔＝本件起草未建账；建账与桶搬移 drafts/→tickets/ 归主理 state-transition 笔；租约见 §租约建议）

## 票头（登记区）

- 票 ID：`TK-DEF-BRIDGECID-20261220-1`
- 票型：缺陷（修复票·两刀：网关 cid 对齐刀＋内核门握手头互操作刀）
- 缺陷账：BRIDGECID（DEF-LIVE 型在册账外新笔＝落账与定级追认归主理收口登记）
- 定级：**P1（建议·高）**——现网级违律（等价律为作者刚定版之正确性律）＋在册拆分族（H3 i2v 等）每一发任务级中间事件流全缺（75s 级任务上游零进度零节点可见性）＋无脏资源（任务本体成功收口）；§18⑩ 定级确认归决策者＝本席只出建议值
- 起草席位／修票权席位：架构席（本席＝开票实例·零施工）
- 开端读数：ANCHOR＝`2baa17c`（起草轮实跑 `git rev-parse --short HEAD`）
- 现读起点码面钉＝comfy_gateway.py blob `09da44096e3ce86e…`（parity P1 现值＝WSEQUIV 入链后现面）；collector_proxy.py blob `2a6b55e5742ec864…`（consume_legs 册现钉）
- 票源＝**作者律文**（WS 透传等价律定版原话 2026-12-20 18:46，TK-OPS-WSEQUIV-20261220-1 §一在册：「上游消费分段插件的 WS 和消费不分段工作流投 ComfyUI 直接得到的 WS 有任何一点儿交互消息上的不同，就是不合格」）＋**主理现网直证**（DEC-HOST-2026-12-20-ZHICAI9，见下）
- 起票依据＝证据六件已入链（commit `2baa17c`）：`.collab/evidence/G5REC-现网直证读数-20261220.md`（读数全量）＋`G5REC-wsframes-20261220.jsonl`＋`G5REC-verdict-20261220.json`（all_green=false＝C6/C7 红）＋`G5REC-ws-handshake-20261220.txt`＋录流器 `.scratch/G5REC_WS.py`（现成可复跑）；裁定件＝`.collab/architect/ADR-WSEQUIV-WS透传等价律裁定-20261220.md`（blob b9840f5b·da5b952 入链）
- 前置票：无施工前置（WSEQUIV 已完结入链 da5b952＝本缺陷为该票正法后裸现之底层失明，非其回归）；串行闸见 §租约建议
- 候裁点：**无**——修复方向落点系开票席职权（主理已授权自裁），本席落值＝裁定一（方向①变体）；等价律本体＝作者 L0 已裁＝无候裁面
- 止痛归因声明：**不适用**＝本票＝成因直修（cid 对齐＝恢复桥面视觉本体），非兜底止痛；J-18 旧合成 progress 带＝曾经的遮蔽物＝已退场白纸且**不得回场**（回场＝违等价律＝证伪条件③焊死）
- 三问可答字段（机制类·三答必填）：
  ① 执行点问＝网关插件进程内提交腿（`_submit` cid 实参）＋桥订阅腿（`_bridge_conn` clientId 实参）＝仓内进程执行，无平台外 harness；
  ② 状态持有问＝我方零新增状态＝对齐＝**同一具名函数双端共读**（构造性同值＝非镜像非缓存）；
  ③ 失效归属问＝ComfyUI 宿主「只向提交 client_id 同值连接发执行帧」＝宿主语义事实（A/B 单变量实验直证在册）＝上游若改为全广播＝本缺陷前提失效＝证伪条件①即另案；网关侧 cid 形制错归本仓工程师修（夹具新格可回读可修）
- 三域归属：仓机制层。
- 威胁实例背书＝不适用（无安全面）。
- 产品闸状态：不适用新裁（零产品语义新增＝修的是作者已定版律的现网违律面＝律文在册即产品闸已过）。
- 产品符合性确认：验收格全机械可判；关键例子＝H3 i2v 拆分链真任务 G5 复跑＝段图事件帧现网到达＋C6/C7/C8 绿＋all_green=true。
- 前端三闸输入声明＝不适用（零前端面；查询面零扩键；WS 帧面零扩键——只恢复本应在场的原生帧）。
- 灰度判据：**具名声明＝不适用**。理由＝本仓无流量切分/百分比灰度机制＝本票语义（cid 对齐）上线即全量生效（沿四段部署流程＝换码上线独立票闸在册）＝不存在「灰度期内新旧订阅形制并存」面；观测面＝G5 复跑格（G-G5）为装载后唯一现网判据。

## ① 目标（缺陷面值全誊＋归因）

**缺陷：** 网关→宿主 WS 桥订阅用 cid `facade-bridge-<host>`（`gateway/plugins/comfy_split/comfy_gateway.py` :4228 `_BRIDGE_SUB_NS`＋:4289 `_bridge_conn` 订阅腿 `params={"clientId": _BRIDGE_SUB_NS + name}`），而段提交用 cid `facade-<tag>-<lane>`（:1923 B 腿／:2144 A 腿／:3290·:3506 T 腿／:3403·:3585 D 腿／:3618 V 腿／:3658 passthrough `facade-<pid[:12]>`）。两族名册**构造性永不同值**。

**宿主侧事实（A/B 单变量实验直证·决定性·读数在册 G5REC §三）：** 同一 ComfyUI 宿主（127.0.0.1:1101）开两枚 WS 订阅——cidA=`facade-bridge-A-probe5`（桥订阅形制）vs cidB=`facade-probe-SEG5`（＝提交 client_id 同值），同一小图提交（LoadImage→SaveAnimatedWEBP·pid 5a784a9d…）→**cidB 收全帧族 15 枚／cidA 只收 status×4 零执行帧**＝宿主只向「提交 client_id 同值」的连接发任务执行帧。

**现损面（G5 跑3·H3 i2v 拆分链成功任务 pid d9ac8537…）：** 上游 WS 全程只收到 `status`×1＋合成 `execution_start`×1＋合成 `execution_success`×1＝**零段图事件帧**（executing/progress/executed/execution_cached 全缺）＝verdict C6（executing 带 node）/C7（progress 原生面）红＝违等价律现网级。对照：败因路绿（跑1＝合成 execution_error 恰一枚 `gateway_lane_execution_error`＋段级 error 抑制臂B 入册 task-errors-2026-12-20.jsonl 22:08:19 行）。

**历史遮蔽（如实）：** J-18 旧制网关合成 progress 带曾替桥面「造」出中间事件＝遮蔽此失明；WSEQUIV 退场合成正法后失明裸现＝本缺陷自 da5b952 装载起在现网存在（装载注记「候真任务窗补录」由主理自跑兑现＝G5 存在理由）。

**夹具盲区（如实）：** `tests/selftest_wsequiv_passthru.py` W 族向 `_bridge_event` 直接喂帧＝跳过订阅 cid 面＝「订阅腿 cid 匹配」不在其射程＝26/0 全绿与现网红不矛盾＝本票必补订阅 cid 面咬合格（载荷③）。

## 裁定段（开票席落值·一枚）

### 裁定一＝修复方向＝方向①变体「每宿主桥名为唯一提交 cid·双端同一具名函数单源共读」

- **规格：** 新增具名纯函数 `_bridge_cid(name) = _BRIDGE_SUB_NS + name`（`_BRIDGE_SUB_NS` 面值 `facade-bridge-` 零改）；`_bridge_conn` 订阅腿改读 `_bridge_cid(name)`；**全部八处段/passthrough 提交点**（:1923/:2144/:3290/:3403/:3506/:3585/:3618/:3658）的 `_submit` cid 实参改为该**提交目标宿主**的 `_bridge_cid(<host name>)`＝宿主名取值现成：DiT 腿 `(lane or {}).get("host")`／aux 腿 `aux.get("name")`／passthrough `"A"`（A_URL 对位名）；名缺位＝`_URLS` 反查 url→name 兜底腿＝仍缺位＝提交具名拒（缺位不猜＝禁猜 cid）。
- **同值律＝构造性单源**（双端同一函数＝机判可钉＝载荷③夹具直证），非约定非镜像。
- **旧段 cid 形制 `facade-<tag>-<lane>` 整机退场不留双形不留开关**（等价律＝正确性律＝无开关随码沿 WSEQUIV 先例）。
- 理由四条：
  1. **联邦 §二.8 会话所有权律零冲抵＝滚正而非违例**：旧律文注释（:4218-4219「桥订阅名册与段提交名册刻意不相交」）的立法动机＝防身份混淆；对齐后每宿主恰一枚网关注册身份（J-17 甲常连恰一条＝所有权更干净）＝注释面随载荷滚正为「每宿主唯一桥会话＝网关对该宿主之唯一订阅身份＝提交与订阅同值构造性」；G5REC §五「会话所有权律随裁滚正」即此笔；
  2. **SEG_JOBS 自然键零扰**：自然键＝prompt_id（非 cid）＝`_seg_register/_seg_release/_bridge_event` 查键腿零触；
  3. **上游定向零扰**：`_conn_targets` 只消费上游提交路 `job.client_id`（A 侧 clientId）＋`WS_CLIENTS` 注册面——段 cid 从不入该面（现读直证 :3870 只用 job.client_id）＝桥身份零外泄律（ADR-WSEQUIV :46）沿册不破：`facade-bridge-<host>` 仍只在网关↔宿主连接上出现，永不入上游帧/回包；
  4. **方向②（按段 cid 另腿订阅）否**＝连接数随并发任务膨胀＝违 J-17 甲「每宿主恰一条常连」＝且订阅生命周期与段提交竞态（订阅晚于提交＝首帧窗丢失）＝另腿形制治标不治本。
- **如实登记观察级损失（登记级非阻断）：** 宿主 history `client_id` 字段的 `facade-<tag>-<lane>` 取证指回面退场（CONDENSEG 先例曾用其指回门面任务）＝取证腿改由 prompt_id（SEG_JOBS/计量册/task-errors leg 行三源在册）承接＝票内不造第二指回面。

## ② 载荷

### 刀一（comfy_gateway.py·cid 对齐单刀不合拆＝同一律两面，拆窗＝提交面与订阅面不同值过夜＝失明续存）

1. `_bridge_cid(name)` 具名纯函数新增（:4228 `_BRIDGE_SUB_NS` 邻域）；`_bridge_conn` :4289 订阅腿改读该函数（面值等价现值不变＝同函数单源）。
2. 八处提交点 cid 实参换形制（§裁定一规格）＝`facade-<tag>-<lane>` 字面构造腿全退场（`"facade-" + tag + …` 拼接八处＋passthrough :3658 一处＝逐点宿主名对位）。
3. 桥节律文注释面滚正（:4200-4227 节头＋:4218-4219 §二.8 行＝新律文见裁定一.1；律源注「作者裁 12-20 18:46 等价律＋G5REC A/B 直证 12-20」）。
4. `_bridge_event`／抑制闭集五枚／TASKERR 臂A臂B／`_conn_targets`／`h_ws`／合成三帧两腿＝**零触**（哈希恒等入验收格 G-B4）。

### 刀二（collector_proxy.py·内核门 101 握手头互操作·一行）

5. 内核门 101 响应（:2447-2449 现发 `Upgrade: websocket`＋`Sec-WebSocket-Accept`）补 `self.send_header("Connection", "Upgrade")`＝RFC6455 §4.1 手响应闭集三头补全＝aiohttp 族严格客户端（3.8.5 `Invalid connection header`）可接 `/comfy/ws`；浏览器/裸 socket 现行为零扰动（多一头＝超集）。

### 随修钉

6. parity P1 `comfy_gateway.py` 钉 `09da4409…`→载荷后现值滚（沿册随修口径＝P0 目录闭集零变＝判定结构零变＝非加格非弱化）。
7. termdom G-V4 随修：`_run_h3_three_leg` 钉 `911208213e7e…`→现值滚（T/D/V 提交 cid 在其体内＝本票白纸点名写面）；`_submit`/`_wait`/`h_interrupt`/`_deliver` 等其余钉零触恒等直证。
8. consume_legs 册 `gateway/collector_proxy.py` 钉 `2a6b55e574…`（3375B）→现值滚（刀二一行＝票面白纸点名写面）。

### 夹具（tests/·补订阅 cid 面盲区＝本票必判格）

9. 新格册（并入 `selftest_wsequiv_passthru.py` 扩 B 族或另册，工程师落点自定·票面钉名）：
   - **G-B1 同值律机判**＝八处提交点 `_submit` cid 实参捕获（桩）× 对应宿主 `_bridge_conn` 订阅 `clientId` 捕获（`aiohttp` 桩或 `_bridge_cid` 直读双写）＝逐宿主逐点恒等＋＝`_bridge_cid` 输出；
   - **G-B2 旧形制退场文本级机判**（沿 extenum F2/wsequiv W-7 同族）＝gateway/** 生产码面恰零命中 `"facade-" +` 拼接字面族；`facade-bridge-` 命名空间仍在场恰一处定义；
   - **G-B3 名缺位具名拒**＝宿主名＋`_URLS` 反查双缺位＝提交具名 RuntimeError（缺位不猜）；
   - **G-B4 零触恒等**＝`_bridge_event`/`_conn_targets`/`_deliver`/`h_ws` 整函数哈希＝WSEQUIV 入链现值（开工轮现算自钉沿 O-4 句式诚实申报）。
   - 先验红在册＝开工轮对未施工码（09da4409/2a6b55e5）直跑新格，红读数落 `.scratch/TK-DEF-BRIDGECID-20261220-1/`（G-B1/G-B2 设计内先验红＝现码不同值＋旧字面在场；G-B3/G-B4 如实登记非先验红族）。
10. 邻册复跑全绿＝wsequiv W-1..W-7（喂帧面＝盲区已知＝复跑防回归非修复判据）＋taskerr＋termdom＋extenum＋parity＋consume_legs。

### G5 现网复跑格（复跑判据必须含「段图事件帧现网到达」＝现网级唯一判据）

11. **G-G5**＝装载后录流器 `.scratch/G5REC_WS.py` 复跑 H3 i2v 拆分链真任务（凭据工序沿 KEYSEED 脚本化：label 双册种→跑→burn→复验 401→裸 key 零残留）＝verdict 判据：C1-C5/C9 沿绿 **＋ C6（executing 带 node 前转在场）绿＋C7（progress 原生面帧数 >0）绿＋C8 绿＋`frame_type_counts` 含 executing/progress/executed 至少各 ≥1＋all_green=true**＝读数入 `.collab/evidence/` 落件。夹具 G-B1 与现网 G-G5 双咬合＝订阅 cid 面不再盲区。

## ③ 证伪条件（任一命中＝停手回流架构席，不带病施工/带病收尾）

- ①宿主行为前提翻：复跑 A/B 对拍（同宿主 cidA 桥名/cidB 提交同值并存）显示桥名连接亦收执行帧＝「只向提交同值发帧」前提失效＝成因定性作废＝本票作废另案（上游版本变化触发面如实登记）。
- ②段 cid 读回消费腿现读实指：若工程师现读发现 `facade-<tag>-<lane>` 被任何在役消费腿回读为判据（开工轮现读现算申报＝架构起草轮现读＝无），裁定一前提动摇＝呈停手件候裁（本席预裁：届时裁取证面补形非换方向）。
- ③合成回场禁：任何以合成帧补中间事件的形制在场＝违等价律＝验收即红。

## ④ 边界与残留风险（如实登记）

- 宿主热换（profile 热读）窗：提交目标宿主未在册 `_URLS`＝订阅未起＝桥视觉有界缺口（supervisor ≤1s 节奏＋G5 复跑不撞＝登记级不扩闸）。
- 同宿主多任务共享桥 cid＝宿主向同一连接发多任务流＝`_bridge_event` 按 SEG_JOBS prompt_id 逐帧路由＝现制承接（非新面）。
- `/interrupt` 无 payload 广播＝无 cid 消费＝零触（现读 :4541-4553 直证）。
- 宿主 history 取证字面损失＝登记级（§裁定一末注）。

## 纪律与回流

先验红在册→载荷→随修→复跑全册→G-G5 现网复跑→回流 `.collab/returns/engineer/RTN-TK-DEF-BRIDGECID-20261220-1-v1.md`。零 commit／零走账／票面四字段零触（本席）。无开关随码（等价律＝正确性律）。解释器基座＝C:/ProgramData/Anaconda3/python.exe。

## 租约建议（供主理 B2 实例化·签注权＝架构席另笔 countersign 后落）

```json
{"lease_id": "lease-TK-DEF-BRIDGECID-20261220-1",
 "ticket": "TK-DEF-BRIDGECID-20261220-1",
 "holder": "engineer",
 "path_globs": ["gateway/**", "tests/**", ".collab/evidence/**", ".scratch/TK-DEF-BRIDGECID-20261220-1/**", ".collab/returns/engineer/**"],
 "countersign": "architect:9d814c6f1361314b",
 "countersign_note": "呈报值＝现算 sha256(\"TK-DEF-BRIDGECID-20261220-1\")[:16]＝9d814c6f1361314b（沿 TASKERR 446e2e6a 先例口径）＝主理位核验照例",
 "note": "写域 glob 沿 gateway/** tests/** 先例形制；.collab/evidence/** 为 G-G5 读数落件＋.scratch 具名先验红窗（临时工作物落位纪律 dev-discipline）；G5REC_WS.py 复用现成件零改零新落"}
```

- 串行闸注：刀一＋刀二同窗单工程师（collector_proxy 与 comfy_gateway 互不依赖＝同窗内两笔可分提交序自定）；与 MMDINT 节点4（#79 在途）无写域交集冲突判定＝QA 只读面不占租约＝可并行。

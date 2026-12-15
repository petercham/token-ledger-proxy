# ADR-EXPVIZ · /comfy/status vport 暴露面设计裁定

- 票源＝TK-UNIGW-EXPVIZ-20261216-1（缺陷定性在册：查询面回列 T/V 内部承载口 vport 身份与在听状态＝暴露面超出契约需要）
- 出品＝架构席 2026-12-16（裁定件供主理誊录 ADR 本体入 docs/adr；本件＝裁定正文＋新形制面值＋影响面清单＋施工刀拆法建议）
- 取证方式＝四面对读现读在册（禁凭记忆）：查询面构造腿 `gateway/plugins/comfy_split/comfy_gateway.py` h_gateway_status 段；申报面本体 `gateway/plugins/comfy_split/plugin_declaration.json` 全节＋插件自校验器 `plugin_declaration.py` 闭集面；内核注册校验器 `gateway/plugin_registry.py`；运行 `config.json` `backend_plugins` 段现值；契约书 `docs/backend-plugin-contract.md` 全文；APIDOC v3（.collab/outbox/EXT-2026-12-16-C-A-CGW-API-DOC-v3.md）§2.9；监视页取数腿 `monitor/monitor.js` fetch-frame 段；守卫册受影响钉（`tests/selftest_termdom_rename.py` T3 族／`tests/selftest_comfy_split_parity.py` 钉表）。

## 一、裁定结论

**采甲案**：暴露面收口权归插件申报面（新增白纸附挂节 `status_exposure`），C 本体只消费申报、零持端口名册。缺省态＝**零实例身份外露**（比票面建议的「缺省只暴露 role==D」更严一档，裁据见 §三-4）。

查询面新形制＝**角色聚合行制**：`/comfy/status` 回包以 `segments[]`（逐段别一行，零 vport 身份）作答「主生成段数量与占用」两问；`ports[]` 与顶层 `in_flight`（逐 vport 键map）两键退场；`ports[]` 名分保留给「已申报外露实例」身份行（缺位即不出现）。全套新形制面值见 §四。

**不采乙案**（C 本体运行件层「插件内部端口可暴露配置」），一条在册硬律即否决，见 §三-1。

## 二、现读取证台账（裁定所据事实面）

1. 查询面构造（comfy_gateway.py :3993-4041 `h_gateway_status`）：回包行键逐枚现读＝`ports[]`（每受管实例一行：`vport`/`open`/`upstream_up`/`role`）＋顶层 `in_flight`（键＝vport 字符串）＋顶层 `role`（网关自报）＋`last_good`（档位表直读可缺位）。`role` 行键值源＝`_decl_roles_by_port()`（:3953）＝申报面 `guard_entries[].role` 按 port 对表直读；`in_flight` 值源＝`_running_jobs_by_port()`（:3967）＝job.legs 提交点登记表按宿主端口计数＝逐 vport 在岗归因。受管集＝`_managed_hosts()`（:3945）＝profile hosts 带 watch 段者＝三枚 1101/2001/3001 现读全列——与 A 侧取证回包一致。
2. 申报面本体（plugin_declaration.json）：`guard_entries` 三枚各携 `port`/`role`（1101=D :83／2001=T :103／3001=V :123）——**端口名册与段别已在申报面在册**，查询面只是消费方。顶层闭集白名单（plugin_declaration.py :30-36）＝契约八字段＋白纸附挂节四枚（`contract`/`strategy_refs`/`face_values`/`launch_flags_mirror`）＝附挂节族＝插件自持形制先例在册。
3. 内核消费面（plugin_registry.py）：`validate_plugin_declaration`（:102）顶层只查必备八字段形状＋business_gate 五键闭集（:137 `set(gate) - BG_KEYS_CLOSED`），**顶层零野键闸不在内核面在岗**（插件自校验器 :98 顶层野键闸＝两侧闸势不对称现读在册）＝申报件顶层新增白纸附挂节＝内核装载链天然兼容＝零契约滚更义务（契约 §五 :86 白纸「申报附挂节节值＝内核零消费」沿册）。
4. 运行 config.json `backend_plugins` 段现值＝申报件内核镜像（含 `guard_entries` 三枚全端口），现读与申报本体存在 attestation 面值漂移（镜像 `source_face`＝`/facade/status`、`/ports` 旧面值；申报本体＝`/comfy/status`／`/comfy/ports` 新面值）——本裁定不扩面清算该漂移，只点名入影响面清单候随滚。
5. 在册硬律（否决乙案的裁据本体）＝契约书 §二「门 target 派生三级链」白纸：「内核只『读键解键』＝**零 MMD 端口名册零端口字面入码面**（守卫钉＝写面 grep 数字字面零命中）」。
6. 热更语义现读：内核侧 `plugin_registry` 注册面＝config 键每轮热读（:245 白纸）；插件侧申报装载器 `load_declaration` 自带 (mtime,size) 缓存＋「热改申报件随下一次读面生效」设计（comfy_gateway.py :113 注），但 `_declaration_refresh()` 现只在启动段挂两枚（:4298 runtime 形制／:4497 main 形制）＝**申报热改现势须重启生效**——甲案热更平价需补一枚读面挂点（施工刀射程，见 §五）。
7. A 侧契约现面值（APIDOC v3 §2.9 :173-202）：数量判定＝按 `role=="D"` 筛 `ports[]` 行数；占用＝`in_flight["1101"]`；§一 :13 白纸「生成域上游三实例账（虚拟端口，对外可见于 GET /comfy/status）＝1101/2001/3001」＝三 vport 身份已在对外文档在册——本裁定后该行随 APIDOC 下一版滚写。

## 三、逐项裁据

### 1. 单一申报真源纪律（甲胜，乙触硬律）

端口名册＋段别的唯一真源已在申报面 `guard_entries`（现读事实二）。暴露与否是该实例对该查询面的属性，与名册同属一处＝同一真源的自然扩面（甲）。乙案把「哪些插件内部端口可暴露」落 C 本体运行件层＝内核/本体侧第二端口名册＝**直接触契约 §二 在册白纸「零 MMD 端口名册零端口字面入码面」**——该律不是风格偏好而是带守卫钉（写面 grep 数字字面零命中）的机制纪律，乙案无论落 config 键还是落码面常量都要为它开端口字面豁免＝拆钉。一条硬律即否决，乙案不进合案讨论（合案的两半各自成立与否不因组合改变，乙半仍违律）。

### 2. 热更语义（甲平价可达，乙无净优势）

乙案的固有优势＝config 键热读律现势在岗（改配置即生效、插件零感知）。甲案现势＝申报热改须重启（事实 6），**平价补法在册且廉价**：`profile_refresh_middleware` 先例形制（每 HTTP 面_entry 一次 os.stat 守卫调用，命中零解析＝:2398 注现读）＝把 `_declaration_refresh()` 挂进同一守卫族（或读面前一枚）＝热改申报随下一次读面生效＝装载器 (mtime,size) 缓存设计本即为此备（:113 白纸）。补后甲案热更语义＝改申报件即生效＝与乙案 config 热读语义等价；且申报件本来就在「改后即生效」运维通道上（launch 面值/watch 节拍等敏感字段都已居申报面），暴露开关入同一通道＝运维心智零新增。

### 3. A 侧契约稳定性（两案同价，非区分项）

无论甲乙，回包形制必变（缺陷本体就在回包里）＝APIDOC v3 §2.9 必滚 v4 一次。甲乙对 A 侧迁移成本零差别；差别只在文档面：甲案滚 APIDOC 一处；乙案另需为「插件内部端口可暴露配置」在契约书/运维册开新键释义面＋拆 grep 守卫钉注记＝文档扩面更大。

### 4. 最小暴露原则默认值（采「缺省零身份外露」，严一档于票面建议）

票面建议缺省＝只暴露 role==D 承载口。不采，两裁据：
- 「缺省暴露 role==D」＝构造腿内出现段别词面值 `"D"` 判定＝**插件侧域词表入码面**——违本仓在册先例纪律（T3 报文面值名分归申报件 face_values、切缝④零域字段硬编码、K-6 内核禁持词表三族同向）。缺省规则一旦按角色值分岔＝码面持角色语义＝申报真源纪律的反向漏点。
- A 侧两问（数量／占用）经角色聚合行制**不需要任何 vport 身份**即可机答（§四样例直证）——身份外露对正当需要零贡献，故缺省态取最严＝零实例身份外露（`status_exposure` 缺位＝`ports[]` 键整键不出现）。运维调试等临时外露需求走显式申报（`expose` 白名单按 guard entry `name` 列举＝name 是契约在册账键「外部拉方账键禁漂」K-1③，按名不按端口＝白名单本体零端口字面）＝显式·可审计·零码面语义。

### 5. 查询面字段级新形制可行性（票面问「数量/占用是否可只经 role 行键不露 vport 身份本身」＝可）

取值腿零重写：段别（`_decl_roles_by_port`）与在岗归因（`_running_jobs_by_port`）两腿现读在册、键面已是端口内部键——改的只是**出包聚合层**：按 `role` 聚合、端口键聚合后即弃（内部映射不出包）。每请求实时计算律（:4003 注）沿册不变。缺位不猜律沿册：段别缺位的实例聚不入任何段行、在途读数不猜归属（该段行 `in_flight` 只计已归因者），如实缺位不造第三态。

## 四、裁定后 `/comfy/status` 回包形制（生产级面值）

### 4.1 回包 schema（字段级）

| 键 | 类型 | 语义 |
|---|---|---|
| `segments` | 数组，每申报段别一行 | 生成域段活数据行（角色聚合行制） |
| `segments[].role` | str | 段别（申报面 `guard_entries[].role` 面值域，当前账：`D`＝主生成段／`T`／`V`） |
| `segments[].instances` | int | 该段受管实例数 |
| `segments[].instances_up` | int | 该段 TCP 现测可达实例数（每请求现测，非缓存） |
| `segments[].all_open` | bool | 该段服务门全开态（段内全部实例门开放＝AND；段无实例时该键不出现） |
| `segments[].in_flight` | int | 该段在途作业数（提交点归因合计，非总量复制；无在途＝0） |
| `ports` | 数组，仅申报外露实例一行 | **可选键**：仅当申报件 `status_exposure.expose` 非空时出现；缺位＝整键不出现（不出现 ≠ 无实例） |
| `ports[].name` | str | 外露实例账键（申报面 `guard_entries[].name` 面值） |
| `ports[].vport` | int | 外露实例虚拟端口 |
| `ports[].open` | bool | 服务门开放态 |
| `ports[].upstream_up` | bool | TCP 可达性（每请求现测） |
| `ports[].in_flight` | int | 该实例在途作业数（提交点归因） |
| `role`（顶层） | str | 网关自报角色（与 `segments[].role` 两键不同源，勿混）；数据源缺失时该键不出现 |
| `last_good` | str | 最近一次可用档位标识；数据源不可用时该键不出现 |

- 退役键（随本裁定退场，不留过渡双形）：`ports[].vport` 全量行制（旧义＝逐受管实例恒列）与顶层 `in_flight` 逐 vport 键 map。`ports` 名分语义换代＝「受管全集」→「申报外露子集」。
- `queued` 沿册不出现（本面无排队语义）。
- 回包每请求实时计算，非缓存复用。

### 4.2 样例（缺省态＝零身份外露，当前账面值）

```json
{
  "segments": [
    {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}
  ],
  "role": "local-split",
  "last_good": "gen-image"
}
```

### 4.3 样例（申报外露臂＝`status_exposure.expose = ["comfy-A"]` 时）

```json
{
  "segments": [
    {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
    {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}
  ],
  "ports": [
    {"name": "comfy-A", "vport": 1101, "open": true, "upstream_up": true, "in_flight": 0}
  ],
  "role": "local-split",
  "last_good": "gen-image"
}
```

### 4.4 A 侧两问机答判据（APIDOC 下一版随滚面值）

- **主生成段实例数量** ＝ `segments` 中 `role == "D"` 行的 `instances` 之和（当前恒等＝1）。
- **主生成段占用** ＝ `segments` 中 `role == "D"` 行的 `in_flight` 之和。
- 断言判据（验收直证）：缺省态回包全文（JSON 文本级）**零出现** `2001`／`3001` 两枚 vport 身份字面；`1101` 零出现于缺省态。

### 4.5 申报面新形制面值（附挂节）

`plugin_declaration.json` 顶层新增白纸附挂节（插件自持装载面消费＝内核零消费＝不入契约闭集＝零契约滚更义务，沿 `face_values` 先例）：

```jsonc
"status_exposure": {
  // 可选节；缺位＝缺省态＝零实例身份外露（`ports` 键不出现）
  "expose": ["comfy-A"]   // 字符串数组＝外露实例账键白名单（值域＝guard_entries[].name）；
                          // 空数组＝显式缺省态；按名不按端口＝白名单零端口字面
}
```

装载器自校验器（plugin_declaration.py）随滚：`DECLARATION_ATTACHMENTS` 扩名分一枚＋形状闸＝节在场应对象、`expose` 在场应字符串数组（携则非空元素）、数组元素应命中 `guard_entries[].name` 集（不命中＝该元素降格不采＋print-once 归因＝沿装载器 fail-open 族，不整件拒）。

## 五、影响面清单

| # | 面 | 点位 | 动作 |
|---|---|---|---|
| 1 | 插件查询面构造 | `comfy_gateway.py` h_gateway_status（:3993-4041） | 出包聚合层换代角色行制；`_decl_roles_by_port`／`_running_jobs_by_port`／`_managed_hosts`／`_probe_tcp` 取值腿零重写；新增申报外露白名单回读腿（`_DECL` 直读＝缺位不猜）；`/facade/status` 别名腿同 handler 随滚（同窗同形制） |
| 2 | 插件申报面本体 | `plugin_declaration.json` | 新增 `status_exposure` 节（现网落值建议＝`expose: []` 或不携节＝缺省态；调试需要时再滚 `["comfy-A"]`） |
| 3 | 插件自校验器 | `plugin_declaration.py`（TOP_CLOSED_SET :36／GUARD 面 :38／check_shape） | 附挂节名分入白名单＋形状闸＋name 命中校验（降格臂） |
| 4 | 申报热更挂点 | `comfy_gateway.py` :4298/:4497 启动段之外 | 补一枚读面守卫挂点（`profile_refresh_middleware` 先例形制＝os.stat 守卫零解析）＝热改申报随下一次读面生效 |
| 5 | 内核镜像 config.json `backend_plugins` 段 | 现读漂移在册（`source_face` 旧面值族） | 随滚镜像＝镜像与本体 attestation 面值并轨（顺带清算非本票新增面，入施工票随滚项点名）；`status_exposure` 节镜像在场与否＝随镜像全节复制律自然走（内核零消费＝在场零语义） |
| 6 | 契约书 `docs/backend-plugin-contract.md` | §三 JQ4（:73「vport 行键射程未消歧前任何改名须另票」） | 消费笔：本票＝该另票＝射程闭合登记（append 节沿 §七/§八 先例形制）；契约本体零扩键零版本滚（附挂节不入闭集） |
| 7 | APIDOC 下一版（v4） | §一 :13（三 vport 对外可见声明）＋§2.9 全节＋§2.10 :218 指路段 | §2.9 按 §四 面值重写；§一 :13 滚写为「生成域上游三实例段账按段别对外可见（D/T/V），vport 身份缺省不外露」；:13/200 旧读法（`in_flight["1101"]`）退役声明 |
| 8 | A 侧知会 | 知会件另出（随施工票） | 要点：两问新读法（§4.4）；`in_flight` 顶层 map 与逐实例 `ports[]` 退场＝A 解析器必改一处；过渡别名腿 `/facade/status` 同窗同形制（勿依旧形制缓存）；T/V（及缺省态 D）vport 身份零出现＝A 侧若有硬编码 2001/3001 读数腿须同步退场 |
| 9 | 守卫册受影响钉 | `tests/selftest_termdom_rename.py` T3a-T3e（现钉＝三 fixture vports 恒列＋in_flight 逐 vport 三键＝**随裁必红**＝先验红在册）；`tests/selftest_comfy_split_parity.py` 钉表（`plugin_declaration.json`/`plugin_declaration.py` 两枚 blob 钉随滚重钉）；`tests/selftest_meter_exit.py` G6／`selftest_proxy.py` :1246（读内核 `/gateway/status` 非本面＝零触直证）；`monitor/monitor.js` fetch-frame 腿（通用标量/数组渲染零段名分支＝新形制天然兼容直证） | T3 族换钉新形制断言（含 §4.4 零出现机判臂）；parity 两枚重钉；其余零触直证入回执 |
| 10 | 内核面 | `plugin_registry.py` | **零触碰**（顶层零野键闸不在内核在岗＝事实 3；内核零消费附挂节＝沿契约 §五 :86） |

## 六、施工刀拆法建议（另票）

建议一票两刀＋随滚随滚项，票号族建议 `TK-UNIGW-EXPVIZ-20261216-2`：

- **刀一（落码＋随码钉）**：影响面 #1-#5（查询面构造换代＋申报节＋自校验器＋热更挂点＋镜像随滚）＋#9 换钉（先验红：T3 族先改钉验红随码转绿，沿 G4PRIORRED 先例形制）＋parity 重钉。验收格建议：新形制 schema 逐键在场钉／缺省态 `ports` 整键不出现钉／expose 臂 `ports[]` 恰含白名单行钉／T3 族换钉臂（段行数＝段别基数、in_flight 逐段在岗恒等、queued 缺位如实沿册）。
- **刀二（契约随滚＋A 知会）**：#6 契约书 §三 JQ4 消费笔 append 节＋#7 APIDOC v4 重写＋#8 A 侧知会件（outbox 交接）。
- **A 侧复探断言（验收判据·另侧回执）**：持 key 复探 `/comfy/status`＝回包 JSON 文本级零出现 `2001`/`3001`（及缺省态 `1101`）＋两问按 §4.4 读法机答对等（数量恒等 1／占用读数与在岗直证对等）。该断言落 A 侧回执件＝C 侧不等 A 完工、两侧各自收口。
- 时序：刀一先行（暴露面当天收口＝缺陷修复不候文档面）；刀二随滚同窗内闭环；A 侧切改窗与 `/facade/status` 别名腿退场窗解耦（别名腿退场沿 TERMDOM 现册另笔）。

## 七、裁定边界与如实登记

- 本裁定射程＝`/comfy/status`（及同 handler 别名腿 `/facade/status`）回包暴露面。内核面 `/gateway/status` 行制（`selftest_gateway_status.py` GS-2 键集含 `vport`）＝LLM/内核域门面，不在本缺陷射程（A 侧取证面＝/comfy/status 直证）＝零触；若后续认定内核面同样超露＝另票。
- `in_flight` 逐段 queued 补喂腿（TERMDOM 刀一登记在册「补喂腿属 runtime 扩面＝另票候裁」）在本新形制下仍缺位如实＝本裁定零预。
- 镜像/本体 attestation 漂移（事实 4）＝顺带清算入刀一随滚项，不另立票；清算口径＝镜像逐节复制本体，不新立校验钉。
- 本件＝裁定件＋新形制面值供誊录；ADR 终写归主理通道（docs/adr），本席不改 docs、不改码、不 commit。

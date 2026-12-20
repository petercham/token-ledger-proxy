# ADR-GWFACADE · /gateway/status 门面状态面聚合化设计裁定

- 票源＝用户（作者）裁定 2026-12-20：「/gateway/status 就应该是网关唯一对外状态面，且应包含本网关正在提供服务的内部各端口（各域）的状态」＝门面状态面聚合化
- 出品＝架构席 2026-12-20（裁定件供主理誊录 ADR 本体入 docs/adr；本件＝裁定正文＋新形制面值＋影响面清单＋施工刀拆法建议；零代码、零走账）
- 取证方式＝现读在册（禁凭记忆）：内核门面构造腿 `gateway/collector_proxy.py` `_gateway_status_payload`（:1126-1186）＋`_gateway_identity`（:1110-1123）＋key 闸两闭集 `_AUTH_ALLOW`（:1194-1196）/`_PROBE_ALLOW_ROUTES`（:1205）＋门面路由臂（:2655-2657）；插件查询面 `gateway/plugins/comfy_split/comfy_gateway.py` `h_gateway_status`（:6318-6436）＋路由册（:6643-6678＝/comfy/status 主面＋/facade/status 过渡别名）＋runtime 形制出口 `start_runtime`/`handle_request`（:6685-6996）；装载分发面 `gateway/plugin_bootstrap.py`（:186-191＝三门键 alive/handler/loop 随册挂门表）；申报面 `gateway/plugins/comfy_split/plugin_declaration.json`（observability 两节 source_face＝/comfy/ports、/comfy/status；status_exposure.expose＝三枚全列现值）；契约书 `docs/backend-plugin-contract.md`（§二 :63「unified-status/v0 壳＝A 契约面零触碰沿册」、§三 JQ4 射程定态 :73-74、§四观察窗 :78-81、§五变更纪律）；守卫册 `tests/selftest_gateway_status.py` GS-1/GS-2 钉（:73-121）；ADR-EXPVIZ-vport暴露面裁定-20261216（甲案立意＋§四.5 白名单外露臂＋§七「内核面同样超露＝另票」预埋）。

## 一、裁定结论

**门面聚合归内核，域内容归各域申报面，内核零第二本账。**

1. **单一对外状态面定态**：`GET /gateway/status`＝本网关唯一对外状态面；回包按「正在提供服务的域」逐域嵌段，每域内容＝该域申报在册只读状态面的**进程内原样透传**（内核零解释、零重写、零端口名册）。
2. **envelope 换代**：`unified-status/v0` → **`unified-status/v1`**。顶层 `domain:"llm"` 单值键与顶层 `ports[]` 单行制退场（不留过渡双形，沿 EXPVIZ「退场不留双形」先例），换代 `domains[]` 数组（逐在岗域一行）。公共键 `schema`/`machine_id`/`generated_at` 三枚派生腿零动。
3. **取数腿复用既有进程内分发**：插件域段＝经 `gate_registry` 门表 handler 三门键（`handle_request`，S-1 形状）进程内 GET 该插件申报 observability 各节 `source_face`，回包按 `section_id` 对键原样嵌入＝契约 §一「内核永不 import 插件代码」律不破、零新传输路、零新申报键。
4. **key 闸随聚合升级（甲案）**：`/gateway/status` 退出 `_AUTH_ALLOW` 免 key 闭集，入 `_PROBE_ALLOW_ROUTES` 探针 IP 白名单闭集（GET-only、config `probe_allow_ips` 热读、fail-closed＝DEC-HOST-20261209 先例形制）。丙案（内容升级而免 key 现状不动）否决，裁据见 §三-4。
5. **插件侧零改动**：EXPVIZ 甲案形制（segments[] 角色聚合＋`status_exposure.expose` 申报外露臂）＝聚合源面原样在岗；`/comfy/status` 门面退场**不裁**——它仍是门内只读数据路（monitor fetch-frame＋内核聚合取数双消费者），对外唯一性由「外部拉方只应拉 /gateway/status」知会落定，非路由退场。

## 二、现读取证台账（裁定所据事实面）

1. 内核门面现态（collector_proxy.py :1126-1186）：`unified-status/v0` 五键封套；`domain:"llm"` 码面写死＝**内核自身域字面**（非他域名册）；`ports[]`＝单 LLM 行八键（`vport`/`engine`/`gpu_bind`/`vram_gb`/`available`/`current_tasks`/`engine_live`＋在场才写的 `engine_port`＝TK-OPS-GWENGP-20261220-1 对表身份键）；取数腿＝gate 快照＋TTL-cached `/metrics` 探针（rev17l：每请求 ≤2s 预算 best-effort、零启动配置解析）。路由臂 :2655-2657。
2. 插件查询面现态（comfy_gateway.py :6318-6436）：EXPVIZ 甲案已上线＝`segments[]` 逐申报段一行（零 vport 身份）＋`instances_total`/`instances_up`/`in_flight_total` 三标量（INTK-0115）＋`ports[]` 申报外露臂（`status_exposure.expose` 白名单按 name 不按端口）＋`role`/`last_good`/`registry` 可缺位键；注册面 `/comfy/status`＋`/facade/status` 别名同在 8080 aiohttp app（:6661-6662）＝**闸先于路由**（auth_key_middleware 全矩阵 :6622-6625）。
3. runtime 形制在岗直证：`plugin_bootstrap.py` :186-191＝handler 装载臂随册挂 `alive`/`handler`/`loop` 三门键入 `gate_registry` 门表；`comfy_gateway.py` :6685-6699白纸「门开态＝注册表内健康标志＝零新监听套接字」＝**内核门表已是「正在提供服务的域」权威名册**——聚合枚举源零新建。
4. 申报面现值：observability 两节携 `source_face`（`status-capability`→`/comfy/ports`、`status-unified`→`/comfy/status`＝rev-OBSFACE fetch-frame 契约在册键＝内核只读键解键零解释＝契约 §四 :81）；`status_exposure.expose`＝["comfy-A","comfy-B","comfy-V6"] 三枚全列＝**当前申报态＝身份行在场**。
5. key 闸现态：`_AUTH_ALLOW` 码钉闭集含 `/gateway/status`（免 key）；`_PROBE_ALLOW_ROUTES`＝IP 白名单＋GET-only＋fail-closed 先例闭集（含 `/v1/status` 等四枚）；OPS-1208 白纸＝网关是仅存可认证处、default-deny 全域。
6. 在册关联律：契约 §三 :73 JQ4 射程定态（①内核 v0 壳 ports[].vport＝LLM 域门面名分保留②生成域新形制定态）；ADR-EXPVIZ §七预埋「若后续认定内核面同样超露＝另票」；契约 §四 :78「内核提供＝unified-status/v0 容器壳」＋:80 envelope 公共键并轨走容器层；契约 §二 :64「零 MMD 端口名册零端口字面入码面」守卫钉。
7. 守卫钉现态：GS-1 钉封套键集**恰等** {schema, machine_id, domain, generated_at, ports}（set 等式＝加键即红）；GS-2 钉行八键闭集＋speed_bias 缺位钉；GS-3/GS-4 machine_id/available 派生腿钉（`_gateway_identity` 独立读 cfg＝envelope 换代零触＝metering 出口 G6 对称律候核直证）。

## 三、逐项裁据

### 1. 聚合归内核、内容归域＝单一真源律的门面推论

「正在提供服务的内部各端口（各域）」的权威名册＝`gate_registry` 门表（事实 3）；各域状态的权威源＝各域申报面与其查询面构造腿（EXPVIZ 已定态）。内核若自建各域读数＝第二本账＝违「内核零端口名册零域语义」在册硬律；插件若直接向门面写＝违契约 §四「不得反向成控制通道」＋申报流向单向律（契约 §一 :56）。唯一不破律形＝**内核按门表枚举＋按申报 source_face 进程内取数＋原样嵌入**。

### 2. 取数腿零新建＝handler 三门键现路复用

runtime 形制（B-UNIGW-8188-HANDLER）已把插件 aiohttp app 折进内核进程内＝`handle_request`＝现成 S-1 进程内分发路（门转发同源）。聚合腿＝同一 legs 的一次内部 GET＝零新环、零新监听、零 IPC。每域超时预算沿 rev17l 先例（≤2s best-effort）；fail-soft 逐域独立＝某域取数败不殃及它域段与 LLM 段（缺位不猜＝败域段携具名 `error` 键、payload 键缺位，不造第三态读数）。

### 3. envelope 必滚 v1＝语义换代非超集

v0 顶层 `domain:"llm"` 是「本封套描述 llm 域」语义；聚合化后该键名分变（网关级封套无单一域值）＝同名异实＝按契约 §三 :13 命名纪律与 §五 变更纪律必滚版三处一体（契约文档＋校验/守卫＋本册），不适用超集律（加键先例仅＝键值语义零变）。GS-1 键集恰等钉先验红在册。**不留过渡双形**：EXPVIZ 同族先例（旧读法退场随 APIDOC 滚）＋NAS 侧解析器一处改＝双形反增消费歧义。`machine_id`/`generated_at`（epoch 秒）派生腿逐字零动；`_gateway_identity` 对称对（TK-METEREXIT-SYM）零触。

### 4. key 闸三案：采甲（退 _AUTH_ALLOW、入 _PROBE_ALLOW_ROUTES），丙否决

聚合化＝门面内容升格（LLM 单行 → 全域状态），且现申报态 expose 三枚全列＝vport 身份行将随嵌段出现在**免 key 面**上＝暴露面超出契约需要＝EXPVIZ 票同款缺陷类在门面复现（丙案＝现状免 key＋内容升级＝否决，一条最小暴露律即否）。甲案＝既有 `_PROBE_ALLOW_ROUTES` 闭集先例形制（IP 白名单＋GET-only＋fail-closed＋config 热读）＝NAS 探针拉取零 key 语义平价迁移（NAS 落 `probe_allow_ips` 现册或随滚补列）；`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 两闭集均码钉＝改册随施工刀落字（本票零代码＝只裁面值）。乙案（全 key 化）合法但 NAS 侧加 key 改造成本>甲案且无净增益，不采。

### 5. EXPVIZ 甲案不推翻、被继承

本裁定是 ADR-EXPVIZ §七预埋另票位的**反向触发**（内核面非「超露」而是「欠聚合」）。插件面形制零动＝`segments[]`＋`expose` 臂照旧；外露子集仍由申报 `status_exposure` 唯一决定＝**申报面同时管「出不出」与「嵌不嵌」**——内核只透传申报面回包，不为聚合立第二开关＝运维心智零新增。

## 四、裁定后 `/gateway/status` 回包形制（生产级面值）

### 4.1 回包 schema（字段级）

| 键 | 类型 | 语义 |
|---|---|---|
| `schema` | str | 面值滚 `"unified-status/v1"` |
| `machine_id` | str | 派生腿零动（declared 优先→hostname 回退，GS-3 沿册） |
| `generated_at` | int | epoch 秒（TK-UNIGW-TERMDOM 裁定四沿册） |
| `domains` | 数组，逐**在岗域**一行 | 在岗集＝gate_registry 门表现读（llm＝内核自身域恒列；插件域＝门表在册且 `alive` 真者） |
| `domains[].domain` | str | 该域申报面值：llm 域＝现势面值 `"llm"`；插件域＝其申报 `face_values.domain_value` 面值（当前账 `"comfy"`）＝内核零词表直读 |
| `domains[].sections` | 对象 | 键＝section_id 面值（llm 域＝内核自具名一枚 `"kernel/llm-status"`；插件域＝申报 observability[].section_id 面值逐节）＝内核零筛选零解释 |
| `sections[<id>]` | 对象 | 该面实时回包**原样嵌入**：`kernel/llm-status`＝`{"ports":[<v0 行八键原样>]}`；插件节＝其 `source_face` 进程内 GET 回包逐字节透传（EXPVIZ 形制 `segments`/标量三键/`ports` 申报臂/`role`/`last_good`/`registry` 全随申报态自然在场缺位） |
| 败域臂 | 对象 | 该域取数败＝`sections` 缺位＋`error` 具名键（域级一行：`gate_unregistered`/`handler_timeout`/`payload_invalid`）＝缺位不猜不造读数 |

- 退役键（不留双形）：顶层 `domain` 单值键、顶层 `ports[]` 单行制（其行体随迁 `sections["kernel/llm-status"].ports[]`＝行八键闭集零动＝GS-2 换址重钉）。
- 每请求实时计算律沿册；queued 语义只在 llm 行内沿册。

### 4.2 样例（当前账面值，申报 expose 三枚全列态）

```json
{
  "schema": "unified-status/v1",
  "machine_id": "…",
  "generated_at": 1766217600,
  "domains": [
    {"domain": "llm",
     "sections": {"kernel/llm-status": {
       "ports": [{"vport": 8080, "engine": "…", "gpu_bind": null, "vram_gb": null,
                  "available": 1, "current_tasks": {"in_flight": 0, "queued": 0},
                  "engine_live": {"capacity": 1, "active": 0, "queue": 0},
                  "engine_port": 8000}]}}},
    {"domain": "comfy",
     "sections": {
       "status-capability": { "…": "/comfy/ports 回包原样" },
       "status-unified": {"segments": [
           {"role": "D", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
           {"role": "T", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0},
           {"role": "V", "instances": 1, "instances_up": 1, "all_open": true, "in_flight": 0}],
         "instances_total": 3, "instances_up": 3, "in_flight_total": 0,
         "ports": [{"name": "comfy-A", "vport": 1101, "role": "D", "engine": "comfyui",
                    "open": true, "upstream_up": true, "in_flight": 0}, "…"],
         "registry": ["…"]}}}
  ]
}
```

### 4.3 外部消费语义（APIDOC 随滚面值）

- 网关级两问（按域）＝`domains[]` 中对应 `domain` 行内读；生成域两问读法不变＝该域 `status-unified.sections` 透传体内 `role=="D"` 行 `instances`/`in_flight` 之和（契约 §三 :74 定态零动）。
- 断言判据（验收直证）：申报 `expose: []`/缺节态下，门面全文 JSON 文本级零出现 `1101`/`2001`/`3001` 三枚 vport 身份字面（llm 域自身 `vport` 行键豁免＝其名分 JQ4 在册）。
- v0 旧读法（顶层 `domain`/顶层 `ports[]`）退场声明随 APIDOC 滚写。

### 4.4 key 闸面值

- `_AUTH_ALLOW`：删 `/gateway/status` 一枚（闭集其余零动）。
- `_PROBE_ALLOW_ROUTES`：增 `/gateway/status` 一枚（GET-only/IP 白名单/fail-closed 全臂零新建；非白名单源拉门面＝落 key 闸＝401 具形沿册）。

## 五、影响面清单

| # | 面 | 点位 | 动作 |
|---|---|---|---|
| 1 | 内核门面构造 | `collector_proxy.py` `_gateway_status_payload`（:1126-1186）＋路由臂（:2655） | v1 envelope 换代＋聚合腿（门表枚举→申报 source_face 进程内 GET→原样嵌段→逐域 fail-soft）；`_gateway_identity` 零触；llm 行构造腿零重写只换址 |
| 2 | key 闸两闭集 | `collector_proxy.py` :1194/:1205 | 按 §4.4 改册（码钉纪律＝配置改不动＝reload-proof 语义沿册） |
| 3 | 插件面 | `comfy_gateway.py`/`plugin_declaration.json`/`plugin_declaration.py` | **零触碰**（EXPVIZ 形制＝聚合源面在岗直证；`/comfy/status` 增内核消费者＝同 handler 零感知） |
| 4 | 守卫册 | `selftest_gateway_status.py` GS-1/GS-2（先验红换钉 v1 键集＋行换址）；`selftest_proxy.py` :1246／`selftest_consume_legs.py`（读门面处随滚）；`selftest_meter_exit.py` G6＝identity 对称对只读 cfg 派生＝零触直证入回执 | 换钉＋先验红形制（G4PRIORRED 先例） |
| 5 | 监视页 | `monitor/monitor.js` | fetch-frame 数据腿走 `source_face` 不经门面＝零触候核直证；台账卡若存 `/gateway/status` 取数腿随滚核对 |
| 6 | 契约书 | `docs/backend-plugin-contract.md` §二 :63／§四 :78 | 消费笔 append：`unified-status/v0 壳`面值滚 v1 名分＋§四 增「内核聚合腿＝按申报 source_face 进程内只读取数」一行；契约本体 backend-plugin 版本零滚（无新申报键） |
| 7 | APIDOC＋NAS 知会 | 下一版 | v1 面值重写＋§4.3 读法＋key/探针 IP 迁移知会（一处改） |
| 8 | 文档面 | `config.json.example`／`MANIFEST.md`／`CHANGELOG.md` | 随滚（门面描述面值＋probe_allow_ips 注记） |
| 9 | `/facade/status` 别名腿 | 路由册 :6662 | 不随本票退场（消费窗另笔在册）；APIDOC 知会点名「对外只拉 /gateway/status」＝别名加速退场候 A 切改窗 |

## 六、施工刀拆法建议（另票）

一票两刀，票号族建议 `TK-UNIGW-GWFACADE-20261220-1`：

- **刀一（落码＋随码钉）**：#1-#5（聚合腿＋envelope＋key 册＋换钉＋监视页核对回执）。验收格建议：v1 键集恰等钉／llm 行八键换址恒等钉／comfy 段逐字节透传钉（与 `/comfy/status` 同窗对拉）／败域具名 error 臂钉（拔门探针）／§4.3 零出现机判臂（expose 缺位 fixture）／key 闸矩阵钉（白名单内外两跑）。
- **刀二（契约随滚＋对外知会）**：#6-#9。
- 时序：刀一先行（门面换代当天收口＝key 册同刀落＝免 key 超露零过夜窗）；刀二随滚同窗闭环。

## 七、裁定边界与如实登记

- 本裁定射程＝内核门面 `/gateway/status` 聚合化＋key 册两枚；插件查询面形制、申报 `status_exposure` 现值（三枚全列）、`/comfy/status` 门内注册态＝零裁零动。
- 「唯一对外状态面」落定方式＝对外契约知会＋APIDOC 收口（非路由层强制退场）＝`/comfy/*` 业务路与门内只读路照旧在岗——若日后要路由级唯一化＝另票。
- llm 域自身 `ports[].vport` 行键名分沿 JQ4 射程定态零动；本票只补「换址」不补「改名」。
- queued 逐段补喂腿、attestation 镜像漂移＝EXPVIZ 现册另案，本票零预。
- 本件＝裁定件＋新形制面值供誊录；ADR 终写归主理通道（docs/adr），本席不改 docs、不改码、不 commit、零走账。

---

# 增补裁定（口径一·expose 入口段收敛 ＋ 口径二·逐实例 GPU 完整信息）

- 出品＝架构席 2026-12-20（续前件 TK-UNIGW-GWFACADE-20261220-1，拆票位未动工＝零残留；本增补修订原 §四.3／§五影响面／§六刀一验收格相应位，零代码零走账）
- 触发＝用户（作者）两条口径修正/增项（主理转述）：口径一「2001 和 3001 都不暴露所以不应该体现在 8080/gateway/status 里，这里只有给上游消费的 LLM、MMD 各分类的实际运行的端口号及其身份标识」＝对外面只列上游消费入口段；口径二「实际本终端在什么显卡（包括显存容量）上跑着什么实例的完整信息都应该有」＝状态面补逐实例 GPU 完整信息
- 增补取证方式＝现读在册（禁凭记忆）＋受控查证工序步（制度⑧·节点 2 声明式查证：探针腿读三宿主 `/system_stats` 与 LLM `:8787/metrics` 回包形制，依据回执居本件，票内执行期不检索）

## 八、口径一裁定：`status_exposure.expose` 收敛为上游消费入口段

### 8.1 现读取证台账（收敛所据事实面）

1. 申报现值：`plugin_declaration.json:110` `status_exposure.expose`＝`["comfy-A","comfy-B","comfy-V6"]` 三枚全列＝**TK-OPS-EXPWIDE-20261220-1 当轮开满**（MANIFEST:1015／parity 随修注 :267-272 在册＝当日用户 L2「A 侧实例身份对表」裁定落地＝主理对作者「主生成段实例」原话的过度扩装）。
2. 消费腿形制（comfy_gateway.py `_decl_expose_names` :6301-6315）：读 `_DECL.status_exposure.expose`＝**按名不按端口**白名单（本腿零端口字面）；`h_gateway_status` :6384-6415 外露臂＝白名单在场非空 → `ports[]` 恰含命中行（七键 name/vport/role/engine/open/upstream_up/in_flight），未命中 name 天然零行。**expose 一处＝同时管 `/comfy/status` ports[] 臂 ＋（未来）门面嵌段**（门面按 `source_face` 进程内透传 `/comfy/status` 回包＝一处收敛两面同效＝内核零第二开关，沿 §三-5 在册）。
3. monitor 消费腿判定（收敛是否伤 monitor）：`monitor.js` 插件卡走 **fetch-frame 通用腿**（`fillFrameCard` :681-730），对 `/comfy/status` 回包按 `Object.keys(box)` 拆标量/纯数值数组通用渲染——**`ports[]`＝对象数组＝非纯数值数组→不入 arrays→不渲**（:695-696 `val.every(x=>typeof x==="number")` 假）。主数值位取标量三键（`instances_total`/`instances_up`/`in_flight_total`＝INTK-0115 与 expose 臂**解耦**）。**裁定：expose 收敛后 ports[] 臂只余 D 行——零伤 monitor**（monitor 从不渲 ports[]，标量三键独立于 expose 臂在场）。
4. 门内路不受收敛实质影响：`/comfy/status` 仍是 monitor fetch-frame＋内核聚合取数双消费者（§一-5），收敛只减 ports[] 身份行数，不动 segments[]/标量/registry 臂。

### 8.2 收敛落点与面值

- **收敛面值**：`expose`＝`["comfy-A"]`（＝MMD 域唯一上游消费入口＝主生成段 role=="D"＝comfy-A/1101）。comfy-B(2001/T)、comfy-V6(3001/V)＝流水线内部工序非上游入口→退入白名单外。
- **只改申报 JSON 值，消费码腿零触**：`_decl_expose_names`/外露臂是通用按名腿，喂什么名单出什么行＝**插件码面零触碰**（本口径只改 `plugin_declaration.json` 一枚数组值）。

### 8.3 segments[] 臂边界（保守不扩刀）

口径一「T/V 段零入对外面」的字面射程＝**身份承载臂 ports[]**（携 vport 字面 2001/3001 者）。`segments[]`（h_gateway_status :6364-6373）＝按申报 `guard_entries[].role` 逐段一行、**携 role 标签＋计数、零 vport 字面零 name**（EXPVIZ 甲案立意＝端口匿名角色聚合）。收敛 expose 后 `segments[]` 仍列 D/T/V 三行计数——**不含 2001/3001 字面**＝与口径一「2001/3001 不暴露」字面一致（不暴露＝不出端口号，非不出「有个 T 段」计数事实）。**裁定：segments[] 零动**（若要连 T/V 角色计数行也退＝另议，属聚合语义换代非暴露面收敛，本增补不扩刀；如实登记为开放项 §10-甲）。

### 8.4 §4.3 零出现机判臂随口径更新

原 §4.3（`expose: []`/缺节态 → 1101/2001/3001 三枚全零）滚为两子臂：

- **臂 A（expose 缺位/`[]` 态）**：门面全文 JSON 文本级 `1101`/`2001`/`3001` 三枚零出现（沿原册不变）。
- **臂 B（expose 收敛态 `["comfy-A"]`＝当轮生产态）**：门面全文 `1101` **应在**（comfy-A ports[] 行 vport ＋ `/comfy/ports` dit_ports D 行＝两处透传同源），`2001`/`3001` **应零出现**。
- llm 域自身 `ports[].vport`（8080）豁免沿 JQ4 在册（§4.3 原句零动）。
- 机判臂落点：`/comfy/ports` dit_ports 天然只列 D 段活实例（`_runtime_capability_rows` :4986 role!="D" continue ＋ `_door_capability_rows` DiT-only），T/V 端口在 dit_ports 面天然零出——臂 B 的 2001/3001 零出现由 (a) expose 收敛 ports[] 臂 ＋ (b) capability 行 D 过滤 双保证合拢。

### 8.5 并入 GWFACADE 票射程（并刀一·一票收齐）

- **裁定：口径一并入 TK-UNIGW-GWFACADE-20261220-1 刀一**（采主理倾向）。原 §五-#3「插件面零触碰」改射程为「`plugin_declaration.json` `status_exposure.expose` 换值（三枚→`["comfy-A"]`）＋comfy_gateway 码面仍零触」。
- 并刀据：①expose 语义收敛与门面聚合属同一「对外可见面」原子变更，拆两票则门面嵌段与门内路出现两收敛窗（过渡态 ports[] 三行入门面＝违背口径一意图过夜）；②守卫钉无论如何需重钉（见 §九），同轮换钉＝零中间红态；③EXPWIDE-20261220 当日开满决定被作者新口径**正当随滚更替**（申报面换值＝合法随滚非缺陷，MANIFEST:1015 开满登记随滚作废注记随笔）。

## 九、口径二裁定：逐实例 GPU 完整信息（卡型号＋显存容量＋该实例在哪卡）

### 9.1 现读取证台账（值源裁定所据）

1. LLM 行现态（collector_proxy.py :1162-1174）：`gpu_bind`/`vram_gb`＝config `machine_profile` 申报值（`config.json` 现值＝`null`＝**缺位**）＝无型号无实测量。两键语义＝**config 声明身份绑**（哪张卡＋声明上限），非实测读数。
2. **rev17l 在册律**（:1146-1147 白纸）：容量类读数 **engine-reported 优先、never 启动配置解析**。GPU 信息（型号/容量）属容量类读数→按同律裁＝取引擎自报面，非 config 解析。
3. LLM 引擎自报 GPU 面（受控查证直证 `:8787/metrics`）：`hardware_static.gpus[]`＝`[{index,name:"NVIDIA RTX PRO 5000 72GB Blackwell",bus:"0000:01:00.0"}]`（型号自报＝干净名）；`hardware.gpus[]`＝`[{index,util,mem_used,mem_total,...}]`（`mem_total`＝显存容量字节自报；**无 free 字段**＝仅 used/total）。现 `_engine_live_snapshot`→`_live_lineage` :841-870 只解析 `live.slots`，**hardware 面现零消费**＝需扩读同 body（零新增 GET）。
4. ComfyUI 侧自报 GPU 面（受控查证直证三宿主 `/system_stats`）：`devices[]`＝`[{name:"cuda:0 <型号> : cudaMallocAsync", type, index, vram_total, vram_free, torch_vram_total, torch_vram_free}]`——**逐宿主自报「本实例跑在哪卡＋容量＋空闲」**。三宿主实测：comfy-A(1101)→RTX 4090（vram_total≈24GiB）；comfy-B(2001)/comfy-V6(3001)→RTX PRO 5000 72GB Blackwell。路由在册＝`h_system_stats`（comfy_gateway.py :4577-4581＝**只代理 A_URL**）＋`_probe`（:1736-1741 现读 `/system_stats` 作存活探针＝standalone patrol 腿）。**现 /comfy/status ports[] 行零 gpu 信息**（h_gateway_status :6403-6414）。

### 9.2 值源裁定（沿 rev17l engine-reported 优先）

- **逐实例 GPU 权威源＝各实例自身引擎面自报**（LLM←`:8787/metrics` hardware 段；ComfyUI←该宿主 `/system_stats` devices[]）＝「该实例在哪卡」由实例自陈＝**零跨域 join、零第二本账**。
- **拒新申报键**：guard_entries 无 gpu_uuid 字段、hosts 档案 profile.json **不在盘**（`os.path.exists` 直证 False）＝申报→卡 uuid join 无据＝脆弱。**裁＝不新增 guard_entries gpu 注记作回退值源**（rev17l「never 配置解析」＋防 config 成 de-facto 源＝防第二本账）。引擎自报面缺位→gpu 键缺位（缺位不猜），不用 config 填第三态。
- **既有 `gpu_bind`/`vram_gb` 语义零动**（＝config 声明身份绑沿 GS-2 钉），与新增 `gpu`（＝实测自报）**语义分立并存**＝不合并、不覆写。

### 9.3 字段级面值（`gpu` 对象·公共形制）

两域各挂一处，形制对称、逐键缺位不猜：

| 键 | 类型 | 语义／值源 | LLM 行 | ComfyUI D 行 |
|---|---|---|---|---|
| `gpu.name` | str | 卡型号＝**引擎自报字符串原样**（零解析零裁剪律沿 rev17l，ComfyUI 侧含 `cuda:N … : <alloc>` 包裹＝原样不裁＝版本免疫） | `hardware_static.gpus[0].name` | `devices[0].name` |
| `gpu.vram_total_gb` | num | 显存容量＝`round(字节/2**30, 1)`（GiB·1 位小数·消歧公式白纸） | `hardware.gpus[0].mem_total` | `devices[0].vram_total` |
| `gpu.vram_free_gb` | num／缺位 | 空闲显存＝`round(free字节/2**30, 1)`＝**该源无 free 读数则键缺位** | **缺位**（basalt 无 free 字段） | `devices[0].vram_free` |

- **逐实例挂载点**：`gpu` 挂 llm 行 `sections["kernel/llm-status"].ports[]` 行体 ＋ comfy 域 `sections["status-unified"].ports[]` 行体（门面按 source_face 透传＝内核只搬不加）。llm 行加 `gpu`＝行键集滚（GS-2 换址重钉随 GWFACADE）。
- **多设备宿主**：devices[] 长度 >1（少见＝本拆段每实例钉单卡）→取 `index==0` 主设备入 gpu 对象；devices[] 空/坏形→gpu 键缺位（缺位不猜）。整卡多设备清单＝另案（§10-丙）。
- 「该卡上跑着什么实例」＝消费方按各 `gpu.name` 分组既有行（LLM→PRO 5000、comfy-A→4090）＝每行自陈所在卡＝零新建反向名册。**跨域全机卡普查**（含内部 T/V 占卡）与口径一「T/V 零入对外面」冲突＝**不裁入对外面**（全机占卡拓扑属门内运维面＝env_profile 档案＋P5GATE 在册）＝登记开放项 §10-乙。

### 9.4 探测预算／缓存／每请求实时律边界（请裁落点）

- **每请求实时律适用范围**：适用于门面 envelope/聚合计算层（每请求重算 generated_at/域枚举/透传），**不禁止**底层探针读数缓存——现证＝llm `engine_live` 即 TTL 缓存（`_ENGINE_LIVE_TTL_S`＝2.0s :778）而门面仍每请求实时。故 gpu 读数走缓存不破律。
- **LLM gpu＝零新增 GET**：复用 `_engine_live_snapshot` 已在取的同一 `/metrics` body（`_engine_fetch` 单次），扩解析 hardware 段→独立小缓存 `_engine_gpu_cache`（同 TTL 2.0s·沿 GIL 原子重绑无锁纪律 :780-781）＝一次 fetch 喂 live＋gpu 两快照。engine 死/无 key→live 快照 None→gpu 缺位（引擎下＝无卡读数＝如实）。
- **ComfyUI gpu＝新增 TTL 缓存探针腿**（模块级 per-host `/system_stats` 快照 map·TTL 沿 engine_live 先例 2.0s·fail-soft：宿主超时/死→该行 gpu 缺位）；**与现 per-request TCP 存活探针分立**（TCP 廉价不缓存＝沿 EXPVIZ 现腿；`/system_stats` 较重→缓存）。预算：expose 收敛态下每请求最坏 1 次 `/system_stats`（仅 comfy-A），TTL 窗内零触＝不重（原「打三宿主」顾虑随口径一收敛自然消解＝只剩入口 D 宿主）。
- 缓存落位＝comfy_gateway 域内（内容归域），门面透传＝内核零读探针。

## 十、增补影响面增量（叠加 §五）

| # | 面 | 点位 | 动作（增量） |
|---|---|---|---|
| 3′ | 申报面 | `plugin_declaration.json:110` | **射程解锁**：`status_exposure.expose` 三枚→`["comfy-A"]`（口径一）；guard_entries **零新键**（口径二 §9.2 拒回退键） |
| 3″ | 插件查询面 | `comfy_gateway.py` `h_gateway_status` ports[] 行构造（:6403-6414）＋新 per-host `/system_stats` TTL 缓存腿 | D 行加 `gpu` 对象（§9.3）；缓存沿 engine_live 形制；expose 消费码腿零触（只喂新名单） |
| 1′ | 内核门面 | `collector_proxy.py` `_engine_live_snapshot`（:919-984）＋llm 行构造（:1162-1174） | 同 `/metrics` body 扩解析 hardware 段→`_engine_gpu_cache`；llm 行加 `gpu`（gs-2 换址重钉随本票）；`machine_profile.gpu_bind/vram_gb` 零动 |
| 4′ | 守卫册 | `selftest_comfy_split_parity.py:273`／`selftest_qryledger.py:336`（plugin_declaration.json 哈希钉 a7159f80）＋`selftest_termdom_rename.py:382`（T3l 真件装载三枚全名/三行） | expose 换值→哈希滚新值；T3l 滚钉 `["comfy-A"]` 单行七键（先验红在册）；T3j/T3k 夹具自造 expose 覆盖＝**零触**（不随真件换值）；GWFACADE §4.3 臂 A＋臂 B 新机判钉 |
| — | GS-2 | `selftest_gateway_status.py` | llm 行键集加 `gpu`＝换址重钉滚九键闭集（§二-7 先验红随 GWFACADE 刀一） |

## 十一、刀一验收格增量（§六 §F 增项）

并刀一验收格在原建议（§六-刀一）上增：

- **§F-GW1**：expose 收敛真件装载钉——`/comfy/status` ports[] 恰 1 行（comfy-A/1101/D/engine/…＋`gpu` 对象＝RTX 4090/24.0/…）；T3l 滚钉形制。
- **§F-GW2**：`§4.3 臂 B` 门面全文 1101 在、2001/3001 零出现（机判文本级）；臂 A（缺位态）三枚全零沿册。
- **§F-GW3**：llm 行 `gpu` 钉——engine-live fixture 携 hardware 段→name/total 出值、free 缺位；engine 死 fixture→gpu 整键缺位（缺位不猜）。
- **§F-GW4**：ComfyUI D 行 `gpu` 钉——per-host `/system_stats` fixture devices[]→三键出值；宿主超时 fixture→gpu 缺位行照出；缓存 TTL 窗内二次请求零重探（打桩计数钉）。
- **§F-GW5**：monitor 零伤回归——`/comfy/status` ports[] 收敛为单行＋加 gpu 对象下，fetch-frame 卡主数值位仍取标量三键（ports[] 对象数组不渲）＝卡读数不变（前端镜像钉）。

## 十二、增补边界与如实登记

- **甲（开放）**：口径一若要连 `segments[]` T/V 角色计数行也退对外面＝聚合语义换代（非暴露面收敛），本增补保守零动，待作者确认可否以「ports[] 身份臂收敛」满足其意。
  - **甲收口注（2026-12-20 架构席随笔登记·沿 ZHICAI4 直裁二＝沿已裁语义收口非新裁点）**＝**采「ports[] 身份臂收敛」满足口径一＝T/V 计数行留、不退场，本开放项就此收口**；定态口径一行＋判由＋API-DOC v6 §2.9 随滚注草案＋退场预案（备案不启用）见 `.collab/architect/裁面-GWFACADE-十二甲-20261220.md`。
- **乙（冲突登记）**：口径二「该卡跑着什么实例的完整信息」× 口径一「T/V 零入对外面」＝对外面只呈现入口实例的所在卡（LLM→PRO 5000、comfy-A→4090），全机含内部 T/V 的占卡普查不裁入对外面（归门内运维面）。若作者要对外全机卡普查＝两口径冲突需另行裁定。
- **丙（另案）**：多设备宿主整卡 devices[] 清单、`gpu.name` 引擎包裹串（`cuda:N … : <alloc>`）的清洁型号名归一化（版本 churn 风险）＝均另案，本增补取原样自报串＋index-0 主设备。
- **口径二 LLM free 缺位**：basalt hardware 无 free 字段（仅 used/total）＝`gpu.vram_free_gb` 缺位；若要 free＝需对自报 used/total 作减法（算术推导）＝沿零猜律本增补不采，登记可裁另项。
- 本增补射程＝口径一 expose 收敛值＋§4.3 臂更新＋口径二逐实例 gpu 对象＋缓存/值源裁定＋影响面/验收格增量；ADR 终写归主理通道（docs/adr），本席不改 docs、不改码、不 commit、零走账。受控查证探针读数（三宿主 /system_stats＋:8787/metrics 形制）依据登记于此＝票内执行期不重取。

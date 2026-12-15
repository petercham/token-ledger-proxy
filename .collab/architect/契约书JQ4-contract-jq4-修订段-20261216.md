# 契约书 JQ4 消费笔 · 修订段落件（2026-12-16）

- 用途＝`docs/backend-plugin-contract.md` 随滚最小段落（before→after 逐段对照），供主理按「docs/转正代写」通道誊入本体；架构席零触 docs/（写域现读）。
- 改动性质＝JQ4 另票射程闭合登记（契约 §三 :73「vport 行键射程未消歧前任何改名须另票」＝本笔＝该另票消费面）＋申报面附挂节 `status_exposure` 名分入契约消费面白纸＋查询面面值滚角色聚合行制。**契约版本零滚**（`backend-plugin/v3` 维持＝附挂节不入 business_gate 闭集不入注册最小集＝内核零消费沿 §五 :86 白纸先例＝向后兼容零义务）。
- 体例＝append 节沿 §七/§八 先例；§一/§二/§五 现行面值零动。

## 段一：§三 JQ4 行滚写（消费笔＝射程闭合登记）

**before（现文·:73）**

```
- JQ4 `vport` 行键射程未消歧前**任何改名须另票**（修正三在册）。
```

**after（滚文）**

```
- JQ4 `vport` 行键射程消歧闭环（rev-EXPVIZ 消费笔 2026-12-16·另票已立已上线）＝射程定态：①**内核 unified-status/v0 壳 `ports[].vport` 行键**（LLM 域门面）＝名分保留、形制零动（本笔零触零滚）；②**生成域查询面 `/comfy/status` 回包**＝逐实例 `ports[]` 全量行制与顶层逐 vport `in_flight` map 退场，换代角色聚合行制 `segments[]`（每段别一行：`role`/`instances`/`instances_up`/`all_open`/`in_flight`＝每请求实时计算）；`ports` 名分保留给「已申报外露实例」身份行（缺位＝整键不出现）。vport 身份值域缺省不进生成域对外回包（最小暴露）＝插件侧构造腿零端口字面/零段别词入码（契约 §二「零端口名册」硬律镜像延伸到出包面）。禁改名律沿册不变。
```

## 段二：§五 append 一句（申报附挂节名分入消费面白纸）

**追加位置**＝§五 :86「申报附挂节 `contract` 键值＝内核零消费」条目之后，同族并列一行：

**after（新增行）**

```
- **申报附挂节 `status_exposure`（rev-EXPVIZ 2026-12-16）＝内核零消费**（plugin_registry 面零读直证＝沿 `contract`/`face_values` 白纸附挂节先例）＝插件自持装载面消费：节可选、形状＝对象携可选 `expose`（字符串数组＝外露实例账键白名单，值域＝`guard_entries[].name`＝按名不按端口＝白名单零端口字面）；缺位／空数组＝缺省态＝零实例身份外露；插件自校验器形状闸＋name 命中校验（未命中＝该元素降格不采＋归因 print-once＝fail-open 族不整件拒）。该节不入注册最小集、不入 business_gate 闭集＝零契约版本滚更义务（v3 维持）。
```

## 段三：§三 消费语义一句（查询面面值滚对位）

**追加位置**＝段一滚文之后，同段并列一行：

**after（新增行）**

```
- 生成域查询面消费语义定态：对外两问（主生成段数量／占用）机答判据＝`segments[]` 中 `role=="D"` 行 `instances`／`in_flight` 之和；逐实例身份外露＝申报侧显式动作（上节 `status_exposure`），闸仍两层（内核 key 闸＋门闸）零变；A 契约面值随对外接口文档下一版随滚（旧读法 `in_flight["<vport>"]` 与逐实例 `ports[]` 筛选退场）。
```

## 段四：append 节登记（沿 §七/§八 先例·新增末节）

```
## 九、rev-EXPVIZ 落笔登记（2026-12-16·append 节·TK-UNIGW-EXPVIZ-20261216-2/3）

> **JQ4 消费笔＝vport 行键射程消歧闭环＋申报附挂节 `status_exposure` 名分白纸**＝ADR-EXPVIZ-vport暴露面裁定（采甲案＝暴露面收口权归插件申报面·缺省零实例身份外露·segments[] 角色聚合行制·双形不留）落形兑现。刀一（查询面构造换代＋申报节＋自校验器形状闸/降格臂＋热更守卫挂点＋镜像随滚）已上线；本笔＝刀二文档面（契约消费笔＋对外接口文档 v4＋对侧回执）。**契约版本零滚**＝附挂节不入闭集不入最小集＝内核装载链天然兼容（内核顶层零野键闸不在岗现读在册＝插件自校验器两侧闸势不对称沿册＝该节内核零消费）。§八 为 v1→v2 历史登记节原文零改（append 节制沿先例）。

**形状闸规格（插件自校验器收口＝非内核三处一体＝本笔不触 plugin_registry）**：

| 键 | 必填性 | 类型/形状 | 缺省与回退 | 坏形处置 |
|---|---|---|---|---|
| `status_exposure` | 可选 | 对象（携可选 `expose`） | 缺位＝缺省态＝零实例身份外露（`ports` 键整键不出现） | 节非对象＝形状闸报错（装载器 fail-open 族归因） |
| `status_exposure.expose` | 可选 | 字符串数组（携则非空元素）；值域＝`guard_entries[].name` | 缺位/空数组＝缺省态 | 非字符串数组＝形状闸报错；未命中 name 元素＝降格不采＋print-once 归因（不整件拒） |

**验收格对照（守卫册加项具名·已随刀一落码随钉）**＝T3a 段行数＝申报段别基数（D/T/V 三行）／T3b 段行五键形状（instances/instances_up/in_flight int＋all_open bool）／T3c 两问机答对等（role=="D" instances 之和恒等）／T3d 双形不留（顶层 in_flight map 退场＋缺省态 ports 整键不出现）／T3e 空窗逐段 in_flight 恒等 0／T3f queued 缺位如实沿册／T3g 缺省态回包文本级零 vport 身份（全 vport 字面零出现）／T3h 校验器形状闸收 status_exposure 附挂节／T3i 降格臂＝未命中 name 归因不整拒／T3j expose 臂 ports[] 恰含白名单命中行（五键）／T3k expose 臂 segments 面照在＋降格 name 零行。

**现势对等硬钉**＝现网申报本体零 `status_exposure` 节＝缺省态＝查询面回包零实例身份外露＝G4 格（现网对等不破＋守卫全册 exit 0＋内核 plugin_registry 零触碰直证）。

**JQ4 射程闭合确认**＝①内核 unified-status/v0 壳（`/gateway/status`）`ports[].vport` 行键＝LLM/内核域门面零触在册；②生成域查询面＝新形制定态；两域分立＝「任何改名须另票」律对两域继续有效。
```

## 改动前后 grep 读数登记（现态面）

| 判据 | 改动前（现态读数） | 改动后（应然读数） |
|---|---|---|
| 申报面 route_prefixes `/v1` 打头残留 | `plugin_declaration.json` `"business_gate.route_prefixes"` ＝ `["/comfy", "/facade/status"]`＝`/v1` 打头零残留（grep `"/v1` 计 0） | 零残留维持（本笔零触申报面） |
| facade 字面（契约本体） | `docs/backend-plugin-contract.md` grep `facade` 计 **0** | 零新增维持（本笔新增段落零 facade 字面） |
| facade 字面（申报本体） | `plugin_declaration.json` grep `facade` 计 6（route_prefixes 过渡别名枚＋method_scope 注文＋face_values `facade_kind` 键名沿册） | 零新增（随 TERMDOM 现册另笔退场＝本笔零预） |
| 契约版本面值 | `backend-plugin/v3`（申报 `contract` 字段＝v3 对等） | v3 维持零滚（附挂节不入闭集） |
| 契约 JQ4 行 | :73 单行未消歧态 | 段一滚文＋段三消费语义行＋§九 append 节 |
| `status_exposure` 名分（契约本体） | grep 计 0 | 段二一行＋§九规格表两行 |
| `status_exposure` 名分（申报本体现网） | grep 计 0（节缺位＝缺省态在岗） | 维持缺位＝缺省态（外露需求提出时再滚值＝运维通道动作非文档面） |

（本件＝修订段落件·供转正代写逐段誊入；誊入顺序＝段一→段二→段三→段四 append 节；正文零票内指针归转正笔处理沿先例）

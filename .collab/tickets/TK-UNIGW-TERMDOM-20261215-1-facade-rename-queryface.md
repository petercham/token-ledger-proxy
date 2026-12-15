# TK-UNIGW-TERMDOM-20261215-1 — 缺陷票：C 服务（8080）对外接口面命名域整改（facade 清算→/comfy/* 命名域·用户直裁改稿版）＋生成域查询面缺口四臂（门前缀/遮位/日期形制/在册不可达族）

- 席位＝架构席（arch-termdom·开票·缺陷票·fresh 独立窗全部现读现证）· 2026-12-15 · Status＝**active**（lease-issuer 脚本两笔已落册：笔一 hash 2dbd2073…（gateway/＋tests/**）／笔二 hash 1421820…（.collab/returns/engineer/）／countersign architect:a5e5d03b900f39b5·交集闸经 --allow-overlap 显式签注放行（冲突对＝MMDINT/LEGFAC 纸面已闭登记债＋CTKEYS draft 无窗·理由随笔入账））
- countersign 族体＝`architect:a5e5d03b900f39b5`（sha256("TK-UNIGW-TERMDOM-20261215-1")[:16] 现算）；含顺位后缀现算笔一＝`architect:70a09994b93d2e6c`（+"-1"）／笔二＝`architect:d68399910f94f9aa`（+"-2"）＝公式沿 WDGRACE/LEGFAC 先例＝**改票短票号不变＝三值沿册**（R2 轮现算复验恒等在改票轮）
- 起票依据＝①用户直令（例外通道·白纸在案）「facade 出现在接口肯定不行，赶紧修正换术语」；②**用户命名域三裁 D-20261215-ROUTEDOM（DECISIONS.md :944-947·commit `250e011` 白纸）＝本稿改判依据**；③A 侧实探报告（INTK 面候定性）；④主理现读登记（参考不作判据）＋开票轮/改票轮现读现跑（夹具＝`.scratch/ARCG-TERMDOM-1215/probe-transcript.txt` ＋改票轮 `probe-transcript-r2.txt`／`probe-keystyle-r2.txt`）
- ANCHOR＝HEAD `250e01142e2074307beb0417437103a7a55d6156`（改票轮现读直证·8080＝pid 30428 在岗）
- 射程＝四缺陷臂核证＋四裁定白纸（命名域更名/查询面落点/INTK 归因/epoch 面值）＋LLM 单活呈裁；载荷面＝插件自持域两枚＋内核一臂＋tests；**本票只开票零施工零改码零 config 写**；对 8080 只读探针（key 经 `.scratch/A-CGW-KEY-20261215.txt` 现读·零明文入件）；插件腿仓只读冻结零触
- 顺位自查＝tickets/drafts/DECISIONS/MANIFEST/outbox/docs 六路 grep `TERMDOM` 开票轮零命中（改票轮＝短票号沿册零新顺位）

## 变更史（append-only·改票轮白纸）

- **R1（开票轮）**＝原裁术语替代词族＝`gen`（路由 `/gen/*` 案）。
- **R2（改票轮·本稿）**＝用户 D-20261215-ROUTEDOM 三条直裁入册（commit `250e011`）：①「/facade/status 我建议简化处理，所有这样的接口先都改成 /comfy/*」＝**`gen` 词族案被归属方直裁翻案**（用户点名直裁优先＝翻案依据白纸该裁＋该 commit）；②「/v1/* 统一留给 LLM 类使用，且 LLM 类后端同时只能有一个存活，禁止多个同时并存」＝/v1/*＝LLM 域专属命名空间＋LLM 后端单活约束（落点裁＝本票裁定六）；③「所有 ComfyUI 分段插件的接口都统一通过 /comfy/* 暴露。其本质是 {插件名/插件别名}/* 的统一规范入列接口」＝闸面按 {插件别名}/* 统一入列规范设计（comfy＝本插件别名·未来插件各占各前缀）。排程裁定（同件白纸）＝路由更名＋规范化先行（上线即 A 恢复联调），码内术语迁移并行另刀互不耽误＝本票切刀一/刀二两段（裁定五）。
- 改票合法性＝Status=draft 期票体归架构席（主理派发词白纸）；原裁「不分流 /v1/capabilities」与裁定②同向（/v1/* 划归 LLM 域）＝承接不翻。
- 改票轮增量探针直证（R2 现跑）＝`/comfy/status` → **404 上游形制**（更名前零注册＝新名现态不可达如实）；`/comfy/ports` → 404 同形制；`/facade/status`（x-api-key/bearer 两式）→ 200 活数据三 vport；`/facade/stop` → 404。新观察登记＝**两层闸凭据形制差**：内核一层认 Basic，插件二层门 fp 律＝sha256(raw)[:8]（`keyauth.key_fp_from_headers` :130-145），Basic 包裹喂插件门＝fp 落 invalid_key 401——A 侧按 API-DOC `x-api-key` 口径正确＝勘正归指令单 R2（V-6）。

## 一、现场读数（开票轮现读现跑·全部具名·改票轮复核零变面沿用）

### 臂D-1＝门前缀白名单与插件路由册不同步（在册不可达族·缺陷成立）

1. **白名单现值两处同源**＝主仓申报件 `gateway/plugins/comfy_split/plugin_declaration.json` :7（blob `c6b23e54a5a5cd672646271585998e7f03526c9b`·parity PINNED :72 在册）＝config.json 运行副本 :125-136 镜像＝11 枚：`/prompt /history /queue /view /object_info /system_stats /free /interrupt /ws /facade/status /ports`。
2. **插件路由册现读**＝`comfy_gateway.py` `_build_app` :5032-5060 另注册：`/facade_status`(h_status :5041)、`/facade/report`(:5043)、`POST /facade/stop`(:5048)、`POST /facade/switch`(:5049)、`/watchlist`(:5057)、`/v1/ports`(:5055)、`/health`(h_ports :5056)、`/capabilities`+`/v1/capabilities`(:5058-5059)、`/gateway/status`(h_unified_status :5042)、`/facade/metering`（env 闸默认退场·`_register_meter_exit_route` :2655-2657）——**十路经 8080 全部不可达门面本体**。
3. **前缀匹配语义现读**＝`gate_registry.door_hit` :602-616＝`path == p or path.startswith(p.rstrip("/") + "/")`＝白名单枚 `/facade/status` 只匹配自身＋其子路径，**不匹配** `/facade/report` `/facade/stop` `/facade/switch` `/facade_status`（主理问「带 /facade/ 前缀的按前缀匹配是否可达」＝**答＝不可达**，现跑直证四枚全 404）。**该语义同时是裁定一 {alias}/* 单前缀入列构造的机械基础**：枚 `/comfy` 即覆盖全部 `/comfy/*` 子路径。
4. **404 归因勘正（对 A 侧口径重要）**＝现跑 404 回包 `Server: BaseHTTP/0.6 Python/3.13.14`＝**LLM 上游 basalt 作答**（内核自身＝Python/3.11.5 形制 Server 头两形制分叉直证），即门前缀未命中落 `do_GET` 透传腿（:2717 起）由上游答 `{"error": {"message": "not found"}}`——非「内核 404」而是「上游透传 404」；API-DOC v2 §4.0 已白纸该归因（:125），主理派发词「内核 404 形制」需按此勘正（勘正归指令单）。

### 臂D-2＝内核本地先答面遮位（whitelist 补枚＝死Letter·缺陷成立且为设计级发现）

现读 `do_GET` 应答次序（:2577-2716）＝`/capabilities`+`/v1/capabilities` 内核本地作答（:2580·rev17z LLM 面）→ `/gateway/status` 内核本地作答（:2596·domain:"llm"）→ monitor 本地面（含 `/health` `{"ok":true}`·monitor_ext.py :537）→ auth 闸 → ledger 三面 → **`_gate_query` 门问讯居最后（:2706）**。推论与直证：

1. 插件 `h_capabilities`（生成域能力面·:3089）与 `h_unified_status`（生成域 unified-status·:2713）**在整合态任何白名单形制下均不可达**＝内核先答遮位＝补 `/v1/capabilities` `/capabilities` `/gateway/status` `/health` 入 route_prefixes＝**死 Letter**（门问讯永轮不到）。
2. 现跑直证：`GET /v1/capabilities`＝200 LLM 面 rev17z（`kind:"llm-ledger-proxy"`）；`GET /v1/ports`＝404 上游形制；`GET /health`＝200 `{"ok":true}` 内核形制（非插件 h_ports）。
3. **关联冲突呈报（C2 侧·R2 更新处置口径）**＝插件腿仓（只读冻结）DECLCAP 草稿票五枚追加（`/v1/capabilities /capabilities /v1/ports /ports /health`）＝按本臂 D-2 证 3+1 枚死 Letter；**R2 更新＝用户裁定②已将 /v1/* 划归 LLM 域专属＝该五枚中 /v1/两枚违命名域独占、余三枚遮位死 Letter、仅 /ports 有意义且主仓 OBSFACE 已先行覆盖＝该草稿票面值在新命名域下全数作废＝建议主理按该票自挂证伪条款直接闭案（连复议都不必）**。

### 臂D-3＝生成域查询面实质缺口（回答用户核心问题的核证面）

用户核心问题＝**ComfyUI 分段插件主生成段（DiT 段）实例数量和占用状态，A 侧（NAS）如何查询**。现网逐路核证：

1. **`/facade/status`＝现网唯一活路**（带 key·两层闸内）：回包现跑＝`ports[]` 逐实例 `{vport, open, upstream_up}`（现值 1101/2001/3001 全开全活）＋`in_flight` 逐 vport＋`role:"local-split"`＋`last_good:"gen-image"`。行源＝`h_facade_status` :4977-5016＝`_managed_hosts()`＋逐行 `_probe_tcp` 现测＋门表命中取 open。**缺口两处白纸**＝①回包**无逐行段别键**（D/T/V 归属现值只在申报面 guard_entries `role: D/T/V` :83/:103/:123＝A 侧无法从回包判定哪行是主生成段）；②`in_flight` 逐 vport 值＝`_inflight_total()` 整机自账总量**复制填充**（:4989-5000·JOBS 无门归因＝J-3 甲在册）＝**非逐实例在岗数**＝不满足「占用」判据的逐实例面。
2. **`/ports`＝在册可达但行源恒空**＝现跑 `dit_ports: []` `routable: false`；根因＝runtime 形制 `_door_patrol` 不随起（:5077 头注白纸）＝`_DOORS` 空册＝**该面在整合态退化＝不构成充分面**。
3. **插件生成域形制 `/v1/capabilities`／`/gateway/status`＝D-2 遮位不可达**；`/watchlist` 在册不可达（看护交接面＝对内）。
4. 逐实例归因数据**存在但只在账本面**＝`facade_task_metering.jsonl` 收口行 `legs=[["full",1101]]` 具名 vport（LEGFAC §一-1 在册）＝接口面归因腿有合法取数参照。

### 臂D-4＝`/gateway/status` `generated_at` 日期形制缺陷（对外面值受污染·缺陷成立）

1. 现跑直证＝`GET /gateway/status` → `"generated_at": "2026-12-15 21:38:20"`（R2 复跑再证·月 93 日 94＝非法历）。
2. 码源＝内核 `_gateway_status_payload` :1169＝`datetime.now().strftime(...)`。
3. 归因＝**装载态解释器 stdlib 显示层污染**（GPY 解释器 `datetime.now()`/`time.strftime` 同出 93-94，`time.localtime()` 出真值＝epoch→格式化层被 era 补丁污染、历元真值无恙）＝环境层异常沿 **OPS-1216-GWNOISE-1** 在册——**根因归环境层＝本票零裁**；
4. **本票裁面＝对外契约面暴露**：插件面先例＝`generated_at: int(time.time())`（:2721/:2814 epoch 秒）＝两域面形制本可并轨免疫（裁定四）。

## 二、裁定（架构席现读码后裁定·白纸入票·R2 按用户三裁改稿）

### 裁定一＝命名域整改：`facade` 全数退出对外接口面；命名空间＝**`/comfy/*`（comfy＝本插件别名）**；闸面入列规范＝**{插件别名}/* 单前缀**；过渡制＝**新名在岗＋旧名别名限期并存**

1. **翻案登记**＝R1 `gen` 词族案被用户 D-20261215-ROUTEDOM 裁定①直裁翻案（归属方直裁优先·白纸依据＝DECISIONS.md D-20261215-ROUTEDOM＋commit `250e011`）；1215 裁面件判词 b 自挂翻案条件②「用户本人点名要改」已触发沿 R1 白纸＝非推翻在册判例。
2. **{alias}/* 统一入列规范落形（用户裁定③落码口径·架构席现读裁终形）**：
   - **申报面（闸入列）＝单枚别名前缀**：`business_gate.route_prefixes` 现 11 枚逐路枚举 → 滚为 **`["/comfy"]`**（＋过渡窗内显式补一枚别名旧路 `"/facade/status"`＝过渡收口随退）＝`door_hit` 前缀语义 :615-616 机械覆盖全部 `/comfy/*`＝「{插件名/插件别名}/* 的统一规范入列」兑现＝未来插件各占各前缀（如 `/comfy-a`）各申报各的单枚；
   - **default-deny 保证面迁移＝从门层迁到注册层（构造性收紧）**：单前缀入列后，插件路由册「注册即入列」——故**控制面三枚 `/facade/report` `/facade/stop` `/facade/switch` 随刀退场不更名在岗**（整合态零消费者直证＝8080 未列白＋8189 已退＝死注册；在岗即违 default-deny 不放宽沿 LEGFAC 不做清单口径）＝退场后 `POST /comfy/stop` 落插件 runtime 404 具名形制（`route_not_registered`·LEGFAC cca53ce 兜底臂在岗）；
   - **插件路由册更名终形（刀一载荷）**＝在册 11 路逐一挂别名前缀：`/comfy/prompt /comfy/history /comfy/history/{pid} /comfy/queue /comfy/view /comfy/object_info /comfy/system_stats /comfy/free /comfy/interrupt /comfy/ws /comfy/status /comfy/ports`（**`/facade/status` 后继主面＝`/comfy/status`**·h_facade_status 语义腿零重写；`/ports` 系并入＝`/comfy/ports`）；别名过渡腿＝`/facade/status` 同 handler 别名保留注册（窗内回包字节对等）；`/facade/metering → /comfy/metering`（env 闸 `GATEWAY_METER_EXIT` 默认退场语义零变＝开闸即按规范自然在册＝KEYWL 终裁⑥ key 闸内拉取腿口径沿册）；
   - **插件面 /v1/* 两枚违命名域独占退场（用户裁定①②联动）**＝`/v1/ports` `/v1/capabilities` 插件注册退场（本已遮位死 Letter＝退场零消费者触面）；`/capabilities` `/health` `/gateway/status` `/facade_status` `/watchlist` 等遮位/对内死注册＝**刀二清算**（退场前逐枚现读消费面证零＝见裁定五）；
   - **门辨腿随滚（构造点白纸归工程席）**＝插件内部门路由中间件 `door_routing_middleware` :4471-4489 现按裸路径匹配（`path == "/ws"`＋`_door_path_hit` :4407 对 `_DOOR_NATIVE` :4391 集合）＝更名后路径带 `/comfy` 前缀＝该两腿须按去别名前缀后的路径面匹配（最小改＝中间件单点剥前缀一次），语义零变＝此臂是刀一必改臂、漏改＝门转发腿全断＝G-1 附格钉。
3. **命名域独占登记**＝`/v1/*`＝LLM 域专属命名空间（`/v1/chat/completions` `/v1/messages` `/v1/models` 内核 LLM 面沿册）＝本票及后续插件面申报 route_prefixes **禁入 /v1 前缀**；内核本地先答面 `/capabilities` `/gateway/status` `/health` 不在 /v1 域下＝不受独占令波及＝维持现状。
4. **A 侧过渡口径（契约变更知会）**＝A 已按 `/facade/status` 在用＝别名并存过渡窗：旧路由保留注册＋回包零变＋旧前缀枚在白皮书；切改窗＝A 确认改读 `/comfy/status` 后另笔退役刀退场别名与旧枚；知会件＝主理按本裁定出 outbox EXT 知会（址/名/窗三要素沿 API-DOC v2 §7 通道）。
5. **中文措辞勘正**＝对外文档「门面」→「分段网关插件」（刀无关即刻）；「facade 契约」史称只在史面保留＝append-only 史面不动沿裁面件白纸。

### 裁定二＝生成域实例数＋占用查询面落点＝**`/comfy/status`（现 `/facade/status` 更名后继）为主面＋两语义补键**；不补遮位枚、不分流 `/capabilities`、不并入 `/gateway/status`

1. **判据复述**＝A 侧拿到「主生成段实例数 × 在岗/在途/排队」的最小充分面。
2. **落形（约束给死·细节工程席现读定）**：主面＝更名后的 `GET /comfy/status`（带 key·8080）＝现 `h_facade_status` 载荷两补键：**①行键 `role`**（D/T/V 段别＝值源申报 guard_entries role :83/:103/:123 现读对位；A 侧据 `role:"D"` 筛主生成段行数即实例数）；**②逐 vport 在岗归因**＝`in_flight` 行值改逐实例口径＝取数参照＝metering legs 具名 vport＋车道派工段归属现码面；**归属腿若现码无在途快照可取＝如实保持自账总量＋白纸键名（如 `in_flight_total` 行制）禁造第三态**（缺位不猜律沿册）＝落形由工程席现读车道面定、G 格按两种落形各自给断言；`queued` 逐 vport＝runtime 无喂＝**缺位如实**（补喂腿属 runtime 扩面＝另票候裁·本票零预）。
3. **不采案白纸**＝①补遮位四枚入白名单＝死 Letter（D-2 直证）；②`/v1/capabilities` 域分流＝触内核先答构造＝无最小充分收益不冒此险（**且用户裁定②后该分流方向本身违 /v1 域独占＝双重不采**）；③`/gateway/status` 增 gen 域条目＝跨域读依赖违 §5 分列口径＝YAGNI。
4. **收益面**＝A 侧对接只需一次 `GET /comfy/status` 即得「D 段实例数＋逐实例开关/存活＋占用」＝最小充分；`/comfy/ports` 维持在册可达＋回包恒空如实登记（API-DOC 勘正＝A 侧解析器不得据 `dit_ports:[]` 判无实例）。

### 裁定三＝INTK 归因定性＝**我方（C 核侧）契约兑现缺口成立**；销账**不闭于本票**

1. A 报告两观察（/v1/ports 404＝上游形制／/v1/capabilities 回 LLM 面）＝复跑逐字对上＝观察红、归因白＝整合态真值＝D-1/D-2 双因＝兑现缺口在 C 核侧成立，非 A 侧实现问题。
2. 销账三要件（沿 LEGFAC R-1/R-2 先例）＝**刀一**（更名＋规范化＋补键）上线（G 格全绿）→ A 侧知会件送达 → A 复跑断言（`GET /comfy/status` 带 key＝200＋role 行键在位＋实例数面值对申报面恒等）回执对账＝三件齐后方可闭 INTK；本票 Status 收口≠INTK 收口。
3. **DECLCAP 处置（R2 口径）**＝按 D-2 呈报＋命名域作废双重依据＝建议主理直接闭该草稿票（见臂D-2-3）。

### 裁定四＝`generated_at`＝对外面值换 **epoch 秒**免疫显示层污染；环境层根因另案

1. 载荷臂＝内核 :1169 换 `int(time.time())`（插件面先例并轨）；过渡窗双键案＝候 A 回话择一＝两案皆合法、契约滚版知会随票。
2. 环境层根因（GPY 系 stdlib era 补丁）＝OPS-1216 沿册另案不入本票射程。
3. 勘正知会＝A 侧解析容错口径随指令单＋知会件白纸。

### 裁定五＝票切两刀（用户排程裁定落刀口·架构席裁切分细则）

- **刀一＝路由更名＋规范化＋查询面补键＝联调上游**（上线即 A 恢复联调）＝载荷：插件路由册 11 路更名 `/comfy/*`＋控制面三枚退场＋`/facade/status` 别名过渡腿＋申报 `route_prefixes=["/comfy"]`（＋过渡别名枚）＋observability `source_face` 五处面值随滚（:18/:24/:30/:36/:43＝自渲染 fetch-frame 腿运行期按面值取路＝刀内必随滚否则渲染断）＋门辨腿剥前缀臂＋补键两枚（裁定二）＋epoch 臂（裁定四·:1169 一臂）＋tests 行为钉＋parity 随钉重编译；**验收格含 A 复跑断言口径（G-1）**＝G 格全绿即 A 联调恢复窗口开。
- **刀二＝码内/台账面术语迁移＝并行另笔＝裁落本票顺位二（不另票）**，理由白纸＝两刀同文件面（comfy_gateway.py 内 `facade` 字样现 175 枚）、拆另票＝两票先后写同两枚文件＝租约 overlap 徒增；同票顺位二＝同租约独立 commit 序列、刀一先行上线不受阻塞、A 联调零依赖刀二＝满足「并行、互不耽误」＝载荷：`plugin_id comfy-split-facade → comfy-split-gateway`（与插件腿仓同名＝一致性收益）＋`face_values.facade_kind "comfyui-split-facade" → "comfyui-split"`（出能力面回包 `gateway.kind`＝对外面值）＋门键身份（gate_key 挂 plugin_id）随滚＋monitor 徽标随滚＋`facade_keys.json` 台账族更名（`gen_keys` 旧案作废随新术语口径＝迁移腿＋example＋sha 反证链换代）＋history 回显内部提交标签 `"facade"` 随滚＋遮位/对内死注册清算（`/facade_status` `/health` `/capabilities` `/gateway/status` `/watchlist` 插件臂＝逐枚现读消费面证零后退场）＋`[facade]` print 前缀族内码名清算；**旧 plugin_id 计量行史值不回改**（append-only 史面沿册）。
- 两刀之间＝申报/镜像/config 三钉一体律与 parity P1 随钉各自独立滚（沿 MMDINT P4 先例形制）；刀二触 gate_key 身份＝G 格须含计量行 `plugin_id` 面值对等新钉。

### 裁定六＝LLM 后端单活约束（用户裁定②后半）＝现册合规不立红＋机械腿另票

1. **现册呈裁口径（本票白纸）**＝config.json `guard_services` 现读＝`llm-basalt`（enabled=1·role:main）＋`llm-strata`（**enabled=0**·role:standby）＝enabled llm 族恰一枚＝**现册满足单活**（standby 备位合法＝禁令对象＝同族 enabled>1 并存）＝不立缺陷红、现册零改。
2. **机械腿另票**＝单活约束的构造保证（watchdog `read_guard_services` :428 装载闸＝llm 族 enabled 计数 >1 拒起一行归因＋fixture 行为钉）＝另立薄票 **TK-UNIGW-LLMSOLO-20261215-1**（draft 已落 `.collab/drafts/`＝countersign＝`architect:af06cafc9d10a7e0` 现算）＝本票射程外零并刀、排程归主理。

## 三、验收格（G 格·归 QA fresh 窗·R2 按新命名重写）

- **G-1（刀一更名主格＋A 联调断言口径）**＝带 key `GET /comfy/status` → 200＋`role` 行键在位（1101=D/2001=T/3001=V 对申报面逐行恒等）＋ports 三行 `open/upstream_up` 活数据＋`in_flight` 按落形断言（逐实例＝在岗 0 恒等空窗；总量形＝键名具名＋值＝自账）；过渡窗内旧别名 `GET /facade/status` 同字节对等；**门辨附格**＝带 key `GET /comfy/view/anything` → 404 `route_not_registered` 具名（门转发腿随新前缀在岗直证）＋`GET /comfy/ports` → 200 `dit_ports:[]` 退化如实形制。
- **G-2（遮位零波及＋退场格）**＝`/capabilities` `/v1/capabilities` `/gateway/status`（domain:"llm"）`/health`（`{"ok":true}`）＝内核先答零扰动逐字节对拍；刀一后 `POST /comfy/stop|switch|GET /comfy/report`＝404 具名（控制面退场＝注册层 default-deny 直证）；`/facade/stop` 旧径＝404 上游透传形制现值不变；刀二后遮位死注册清算＝`/facade_status` 等逐枚 404 现值不变。
- **G-3（epoch 面值格）**＝`GET /gateway/status` → `generated_at` 按落形＝epoch 数值对 `time.time()` 窗内恒等（或双键并存）＋A 知会件在册。
- **G-4（滚码窗＋基座回归）**＝三段序律白纸（旧看护先停→8080 停→新看护拉起自拉 8080·沿 12-15 换代窗执行主体对账形制）＋新码生效以日志/回包字符串证据为准；基座＝parity 册 PINNED 滚新值后全绿＋proxy 94/94＋gate_registry/plugin_registry/consume_legs/facade_route_arm 邻册零波及＋刀二另加＝plugin_id 新面值计量行对钉＋keys 台账迁移后闸恢复直证（补册即恢复语义腿）。

## 四、写面硬约束（白纸入票）

1. **插件自持域现态钉（现读）**＝`gateway/plugins/comfy_split/comfy_gateway.py` blob **`8a92c134ea7817c7456cfc3460885836af6330d0`**／5513 行·parity PINNED :88 现钉＝该值（M-E）＝载荷后新 blob 现值现算随修滚＋随修注（沿 LEGFAC/OBSFIX/CONSUME 先例）；两刀各滚一次各随修注。
2. 申报件现态钉＝`plugin_declaration.json` blob `c6b23e54…`（parity :72＝M-D）＝刀一滚 route_prefixes＋source_face 五处＋method_scope 措辞；刀二滚 plugin_id＋face_values → parity P1 随钉重编译沿 b0e2879 先例。
3. **config 面改动归主理笔（租约外）**＝`config.json`（gitignored 运行副本）＝backend_plugins 镜像 route_prefixes 随滚＋（刀二）key 册文件名随滚＝本席零写·主理按票滚。
4. 三段序律滚码约束＝载荷触 8080 装载态文件＝重启窗三段序律＋持锁者先查规程沿 WDGRACE 票在册四条；插件腿仓 `C:\Work\Projects\comfy-split-gateway` **只读冻结零触**。
5. 写面闭集（两刀共用·沿原票零变）＝`gateway/plugins/comfy_split/comfy_gateway.py`＋`gateway/plugins/comfy_split/plugin_declaration.json`＋`gateway/collector_proxy.py`（仅 :1169 一臂）＋`tests/**`（C1 共写）＋`gateway/plugins/comfy_split/facade_keys.example.json`（刀二更名随动）；`gate_registry.py`／`plugin_bootstrap.py`／`monitor_ext.py`／docs **零触**（遮位次序零动＝裁定二②③不采案的构造保证）。

## 五、租约签注面值（countersign＝架构席唯一生产权履行·台账落笔归主理 lease-issuer）

- 签注族体＝`architect:a5e5d03b900f39b5`；笔一＝`architect:70a09994b93d2e6c`（+"-1"）／笔二＝`architect:d68399910f94f9aa`（+"-2"）＝**改票短票号不变＝三值沿册**（R2 现算复验恒等在册）。
- 笔一 path_globs＝`gateway/plugins/comfy_split/comfy_gateway.py`＋`gateway/plugins/comfy_split/plugin_declaration.json`＋`gateway/collector_proxy.py`＋`tests/**`（C1 共写沿全链先例形制）；笔二 path_globs＝`.collab/returns/engineer/`（回执落盘面沿 MMDINT/GATEACCT 笔二形制）。
- overlap 豁免理由串＝交集对象＝LEGFAC/GATEACCT/OBSFACE/MMDINT 诸租约笔＝**均已闭窗残留非在途写者**（LEGFAC 收口笔 6ba7f73 直证在册）＝OPS-1214-NEEDLE overlap_waiver 先例形制沿册。

## 六、不做清单（YAGNI＋射程外·R2 版）

- 内核先答次序零动；遮位四枚白名单补枚零做（死 Letter）；`/v1/*` 任何插件面新入列零做（命名域独占·用户裁定②）；`queued` 逐 vport 补喂腿另票候裁；history 跨换代持久面＝LEGFAC 挂账在册零并刀；GPY era 补丁根因＝OPS-1216 另案；控制面对外放宽零做（退场＝不收窄成对内放行）；LLM 单活机械腿＝另票（LLMSOLO）零并刀；{alias} 入契约字段化（declaration 加 alias 键）零做＝现以 route_prefixes 字面单枚承载＝契约扩键候多插件第二家入场另票（CT 系先例通道）；插件仓零写；A 侧实现零解析。

## claim 登记表引用申报

- 本票零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑探针＋在册件）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册。

## 附件指针

- 文档修订指令单（R2 版·覆盖旧单）＝`.collab/architect/指令单-APIDOCv2-术语与面值勘正-20261215-R2.md`（按 D-20261215-ROUTEDOM 新命名重出＝术语替换表＋受影响行清单＋面值勘正口径＝主理按令修订 API-DOC v2＝本席不直接改该文档）；旧单 `.collab/architect/指令单-APIDOCv2-术语与面值勘正-20261215.md` 作废标注见 R2 单头。
- 另票草稿＝`.collab/drafts/TK-UNIGW-LLMSOLO-20261215-1-llm-single-active.md`（裁定六机械腿）。
- 探针夹具＝`.scratch/ARCG-TERMDOM-1215/probe-transcript.txt`（R1 九路）＋`probe-transcript-r2.txt`＋`probe-keystyle-r2.txt`（改票轮·零凭据明文）。

（改票完·Status=draft·R2 版·租约候 lease-issuer 实例化·工程排程候主理·A 知会与 DECLCAP 闭案两动归主理）

## 八、刀一施工完工笔（工程席 2026-12-15·append-only·正文不回改）

- 载荷 commit＝`cff7c69`（main·9 文件 +673/−45）＝写集零越界直证。
- 落形＝11 路挂 /comfy 前缀（h_* 零重写）＋/facade/status 别名腿回包对等钉＋控制面三枚退场（404 route_not_registered 四路钉）＋/comfy/metering env 闸语义零变＋门辨腿单点剥前缀臂＋ws 升级判定随滚＋申报 route_prefixes=["/comfy","/facade/status"]＋source_face 五处随滚＋epoch 臂（内核 :1169 单键换值案）。
- 补键落形＝①role 行键（1101=D/2001=T/3001=V 申报对表）；②逐 vport 在岗＝案一（job.legs 提交点登记表按端口计数·票臂D-3-4 同源）＝案二总量行制不采＝queued 缺位如实另票候裁。
- parity 滚钉＝comfy_gateway 8a92c134→39d4fc86/5611＋declaration c6b23e54→ce710f5f＋consume_legs C8 collector_proxy→4a90f178/2994＋gateway_status GS-1 epoch 随滚。
- tests＝新钉册 selftest_termdom_rename 31/31＋邻册全绿（parity51/proxy94/watchdog70/gate8/registry53/consume12/route_arm12/gw_status18/meter6/obs26/monitor92）＝本跑零时序红。
- 进程面＝8080/看护零触＝G-1/G-2/G-3 现网对读候 QA 验收窗＋主理滚码窗；config 运行件滚归主理笔。回执件＝.collab/returns/engineer/TK-UNIGW-TERMDOM1-刀一施工回执-v1.md。

## 九、刀一节点4 验收收口笔（主理 2026-12-15·append-only·正文不回改）

- 刀一段 G-1/G-2/G-3/G-4 ＝四格全 PASS（判词件 `.collab/audits/QA-NODE4-TK-UNIGW-TERMDOM.md` 应为 QA-NODE4-TK-UNIGW-TERMDOM.md，sha 前8 628725ea）。
- 别名对等定性＝可解释对等成立（同窗双对＋跨窗对抗＋x-api-key/Bearer 交叉四路恒等）；主理原"非字节恒等"读数归因＝采样窗/凭据形制不一致＝勘正入账不判红。
- 滚码窗对账＝22:28:06 看护自查重拉（看护 12752 未动＝滚码形态·三段序律合规）。
- 刀一段上线＝A 复跑断言口径就绪＝A 知会件＋APIDOC v2.1 随派发；INTK 销账三要件走到第二件（刀一上线✓→知会→A 复跑回执）。
- 票 Status 保持 **active**＝顺位二刀二（码内术语迁移）未施工＝不并案收口。

## 十、刀二完工＋主理随滚笔（2026-12-15·append-only）

- 刀二载荷 commit＝`fa4b63a`（11 文件 +414/−1234）＝plugin_id→comfy-split-gateway＋facade_kind→comfyui-split＋key 台账族更名（keys_path 单点滚 gateway_keys.json＋两册并存过渡＋sha 恒等 f032e5d 反证链）＋遮位死注册七枚清算（路由册闭集 20→13）＋print 前缀族 [facade]→[gateway]＋提交标签随滚；parity 六枚滚钉（comfy_gateway 5a8a2176/4550＋declaration b72d33e4＋keyauth/plugin_declaration.py/safety_lines/example 随滚）。
- 剩余 facade 字样 58 枚定性（工程现读归类）＝全部沿册面（运行数据名目 25／cid 与桥产物名 20／键名沿册 2／契约史称 4／史笔注释 6／过渡别名注册行 1＝裁定一④在册）＝零未清对外接口面。
- 主理随滚笔＝config.json 镜像三键（plugin_id/facade_kind/method_scope）滚申报面值对齐（备份 .pre-termdom-c2-20261215）；config 键面核实无 key 台账文件名键＝单源在插件 keyauth（票 §四-3 config 面落空如实）。
- 旧册退役笔（data/comfy-split-leg/facade_keys.json）＝候滚码窗后新码在岗＋闸恢复直证再退＝本窗不删（过渡窗禁删＝刀一码 fail-closed）。

## 十一、刀二节点4 验收收口笔（主理 2026-12-16·append-only）

- 刀二段 K-1/K-2/K-3/K-4 ＝四格全 PASS（判词件 `.collab/audits/QA-NODE4-C2-TK-UNIGW-TERMDOM.md` sha 前8 fc99815f）＝刀一＋刀二载荷全链验收毕。
- 滚码窗三对账＝00:48:24 看护自查重拉（看护未动）＋新码 42192 父链坐实＋旧册退役后闸 200 直证（新册单源）。
- 票 Status 保持 **active**＝候 INTK 销账要件三（A 复跑断言回执）＋过渡别名 `/facade/status` 退场刀（A 切改确认另笔）＝两件齐另笔收票。
- 随登挂账＝meter_exit 册收尾 rmtree 触工具删除闸＝GREEN 行未打＝跨窗夹具残留候收口窗清理；queued 逐 vport 缺位另票候裁（裁定二在册）。

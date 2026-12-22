# TK-MON-PLUGCARD-SYMCARDS-20261223-1 — 监控页两卡数据对称设计施工（卡面三段规格落地·维护·功能变更票·施工票通道）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MON-PLUGCARD-SYMCARDS-20261223-1`
- 票名：监控页两卡数据对称设计施工——卡1 `status-llm`／卡2 `status-mmd` 各三段（后端名／端口号+承载对象／并发数）按用户裁定面值落卡面＝声明面扩键（backend/label/value_kind）＋出包腿逐对象端口键＋渲染腿行内最小扩臂＋四测试册滚更
- 票型：**维护·功能变更**（施工票通道）——声明面两卡扩键改造＋comfy_gateway payload 段增键＋monitor.js 副行臂行内扩＋config.json 同拍；后端响应形制零触（除 payload 增键超集）
- 档位判定：**微档（闭集 9 文件）**——见档位实裁栏
- ANCHOR＝`b324522`（起草轮实跑 `git rev-parse --short HEAD`）
- 前置票＝TK-MON-PLUGCARD-20261222-1（已入链）→ TK-MON-PLUGCARD-PORTWORD-20261223-1（**票件未落盘在册**·施工面在工作区未提交·回流件 `.collab/returns/engineer/RTN-MON-PLUGCARD-PORTWORD-20261223-v1.md` 在册）＝本票基于其现势**改造而非推倒**（留用改造清单见 §②-0）
- 起草席位／修票权席位：架构席（symcards-arch·本票唯一在席串行；修票权归架构席）
- 修订记录：**v1**（初稿）
- countersign 呈报值＝现算 sha256(`TK-MON-PLUGCARD-SYMCARDS-20261223-1`)[:16]＝**待 B2 实例化现算填注**；族体 sha256(`TK-MON-PLUGCARD`)[:16]＝**待 B2 实例化现算填注**（租约段签注唯一生产权＝lease-issuer.py，本席不预填）
- 编号五路自查（起草轮当跑·设计稿 §九 直证）＝tickets/drafts 0／`.collab/` 全族 grep 0／`git grep` 0／`git log --all --grep` 0／states.json 与账本零键＝**全 0＝票号可用**
- 候裁点：**6 枚**（C-1…C-6·列册 §⑥·呈裁不自拍）
- 候处置完成条件：候裁点 C-1/C-2/C-5 裁毕方可开工（C-1 键路线／C-2 缺口案／C-5 标签形制＝施工面值前提）；C-3/C-4/C-6 可施工窗内随批
- 止痛归因声明：不适用（设计施工票非缺陷兜底）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**判定腿零新造**＝渲染取值复用 declaredValue 同族直读腿（label/value_kind 行内扩臂）＋出包腿逐对象端口键值源＝per_host vport 既有对表（_decl_roles_by_port 现成零新探测）；
  - ② 状态持有问＝**零新盘上状态面**＝全部新键为出包 payload 当拍现算键＋申报件静态声明键＝零新账零新缓存＝禁第二本账（沿册）；
  - ③ 失效归属问＝缺位不猜律恒等沿用（键缺位如实标缺·禁编造禁降级嗅探）；本票新增面失效路径＝出包腿角色对表缺位→该键缺位不猜＝零新故障面；prefill_running 实数腿**本票不施工**（触卡1 数据面源禁动面＝另票·§③-4）＝如实登。
- 三域归属：声明面（plugin_declaration.json/py 扩键）＋出包面（comfy_gateway payload 增键）＋渲染面（monitor.js 行内扩臂）；**零内核域新增**（plugin_registry/observability_container/collector_proxy 零触＝A6 直证）
- 威胁实例背书＝用户裁定原话（票源锚·§① 照录）＋设计稿 `.collab/architect/设计-两卡对称-20261223.md` §〇 现读复核七条直证
- 产品闸状态＝用户 L0 直拍面值即产品闸在场（「两卡数据对称设计」三段规格原话）；零对外报文新增＝零对外词汇新增（payload 增键＝监控面内部键）
- 产品符合性确认＝验收格全机械可判（§④ A1-A10）；关键例子＝见 §④
- 灰度判据＝见 §⑤（票内声明字段·机械比对·不得现场裁量·沿 KEYGATE/PLUGCARD 先例）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指用户裁定原话＋设计稿在册复核＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿 PLUGCARD/PORTWORD/MMDMODELS 先例句式

## ① 目标（需求面值全誊·用户裁定原话照誊）

**「你懂不懂两张卡片数据对称设计？LLM：1、后端：Basalt 2、端口号+承载对象：8787 - prefill + decode 3、并发数：prefill n/1 decode n/10 MMD：1、后端：ComfyUI 分段插件 2、端口号+承载对象：1101 - DiT，2001 - TE，3001 - VAE 3、并发数：DiT n/1，TE n/1，VAE n/1」**（2026-12-23 00:36·方向权威源·勿改方向）

语义注（主理人转注在册）：「n/1」＝实例级串行上限 1（MMD 每实例串行·用户 2026-12-22 19:17 四裁③）；「n/10」＝LLM 闸 limit 10（config max_inflight 现值·用户 2026-12-21 裁放宽至 10）。

具体＝监控页两枚插件卡按**每卡三段同构**落定内容：

- **段① 后端名**＝卡1 `Basalt`／卡2 `ComfyUI 分段插件`（申报面新键 `backend` 静态声明如实标）；
- **段② 端口号+承载对象**＝卡1 单端口 8787 双对象标签 `prefill + decode`／卡2 三端口 1101-DiT、2001-TE、3001-VAE（逐对象端口键＋行级 `label` 标签）；
- **段③ 并发数（n/上限·逐对象）**＝卡1 prefill n/1＋decode n/10／卡2 DiT n/1＋TE n/1＋VAE n/1（上限＝静态声明面值行；n＝实时读数行·行级 `value_kind` 声明）；prefill n 现势无源＝丙案诚实降格（候裁 C-2·本票键在面值缺如实标缺）。

本票＝**只施工不扩面**：零内核改动、零 collector_proxy/monitor_ext 改动、零新路由、零新夹具册、零契约滚更义务（observability 段扩键经容器透传腿零内核触）。

## ② 规格（施工权威＝设计稿 §二 面值照录）

### ②-0 PORTWORD 现势留用改造清单（基于工作区未提交面·改造非推倒）

| 现势键/臂 | 处置 | 理由 |
|---|---|---|
| 卡2 value_key=`inflight`（别名键·与卡1 词汇统一） | **留用** | 对称面主数值词汇统一已达成·零触 |
| 出包腿 `inflight` 别名键（与 in_flight_total 同值） | **留用** | 卡2 主数值位取数腿·零触 |
| 出包腿 `port_display` 字符串键（"1101/2001/3001"） | **留用**（候裁 C-4） | 超集律零破坏；段②改逐对象键后 port_display 仍为聚合面值键 |
| monitor.js 字符串直读扩臂（:891-893） | **留用** | 段②端口行字符串面值直读仍依赖此臂 |
| 卡1 status-llm 段 port/inflight/limit 三行（box gate 臂） | **改造**（扩 label＋插 prefill 两行） | 段②③对称落卡 |
| 卡2 sub_rows port_display/inflight/max_concurrency 三行 | **改造**（换九行逐对象形） | 段②③对称落卡 |
| 四测试册滚更面（parity/monitor/registry/termdom） | **续滚** | 随本票新面值再滚 |

### ②-1 声明面扩键闭集（W1/W2·插件侧辅钉单点）

`plugin_declaration.py` check_shape observability 段键闭集（:208-213）扩三枚可选键（缺省则不携键·携则形状闸）：

- **`backend`**（段级）＝非空字符串＝后端名面值（段①）；
- **行级 `label`**（sub_rows[i]）＝非空字符串＝对象标签面值（段②③对象名·零解释直出词汇）；可与任意取数臂共存（行内修饰键）；
- **行级 `value_kind`**（sub_rows[i]）＝非空字符串＝取数语义声明·闭集二值 `live`／`estimate`；**与 `value` 臂互斥**（行携两臂＝形制歧义＝形状闸拒）；行臂计数随滚为四臂（value/box/sub_port_key/value_kind）至多携一取数臂。

既有臂（value 静态声明／box 点路径／sub_port_key 跨面旁路）形状闸零触＝向后兼容超集。

### ②-2 卡1 status-llm 声明面值（W1·逐键）

```json
{
  "section_id": "status-llm",
  "source": "内存实时读数",
  "render_hint": "fetch-frame",
  "source_face": "/ext.json",
  "value_key": "inflight",
  "value_unit": "count",
  "backend": "Basalt",
  "sub_rows": [
    {"key": "port", "box": "gate", "label": "prefill + decode"},
    {"key": "prefill_running", "value_kind": "estimate", "label": "prefill"},
    {"key": "prefill_limit", "value": 1},
    {"key": "inflight", "box": "gate", "label": "decode"},
    {"key": "limit", "box": "gate", "label": "decode"}
  ]
}
```

- 键序钉＝副行恰五行如上阵序；
- `prefill_running` 行＝读数键·本票**键在面值缺**（出包腿属卡1 数据面源禁动面·§③-4）＝渲染如实标缺（缺位不猜律）；
- `prefill_limit` 行＝静态声明面值 1（用户裁定 n/1 上限·value 臂恒标非读数）；
- `limit` 行＝读数键（box gate·面值现势 10·与 config max_inflight 同值·候裁 C-6）；
- port 行 label 面值＝用户原话照录 `prefill + decode`（候裁 C-5）。

### ②-3 卡2 status-mmd 声明面值（W1·逐键）

```json
{
  "section_id": "status-mmd",
  "source": "内存实时读数",
  "render_hint": "fetch-frame",
  "source_face": "/comfy/status",
  "value_key": "inflight",
  "value_unit": "count",
  "backend": "ComfyUI 分段插件",
  "sub_rows": [
    {"key": "dit_port", "label": "DiT"},
    {"key": "te_port", "label": "TE"},
    {"key": "vae_port", "label": "VAE"},
    {"key": "dit_flight", "label": "DiT"},
    {"key": "te_flight", "label": "TE"},
    {"key": "vae_flight", "label": "VAE"},
    {"key": "dit_limit", "value": 1},
    {"key": "te_limit", "value": 1},
    {"key": "vae_limit", "value": 1}
  ]
}
```

- 键序钉＝副行恰九行如上阵序（段②三行→段③六行）；
- 三端口行键面值＝出包腿新键（§②-4）·字符串面值直读臂（PORTWORD 扩臂）渲出；
- 三 flight 行键面值＝出包腿新键（§②-4）·数字直读；
- 三 limit 行＝静态声明面值 1（用户裁定 n/1·value 臂恒标非读数）。

### ②-4 出包腿逐对象键（W3·comfy_gateway.py h_gateway_status payload 段·唯一写面）

payload 段（:6429 邻域·PORTWORD 施工面邻域）增键：

- **`dit_port`/`te_port`/`vae_port`**＝字符串键·面值＝per_host vport 按角色对表直出（值源＝`_decl_roles_by_port()` 既有对表 1101=D/2001=T/3001=V·**角色码→键名映射 D→dit/T→te/V→vae 入插件码面**＝候裁 C-3·K-6 内核零解释律不侵＝插件自持面）；**角色缺位＝该键缺位不猜**（缺位不猜律沿制·零第三态）；空册＝三键全缺位不猜；
- **`dit_flight`/`te_flight`/`vae_flight`**＝数字键·面值＝per_host flight 按角色对表直出（`running_by_port` 现成零新探测）；同缺位律；
- **归因注记**＝每键一行注释（票名＋段②③对称落卡语义·沿 PORTWORD 注释义务）；
- **禁动面自证义务**＝diff 全在 payload 字面量段内；per_host 聚合腿/segments/roles 腿/探针腿/expose 外露臂/registry 腿/last_good 腿/handler/准入腿/key 闸字节零触；in_flight_total/inflight/port_display 原键零触；码面零端口数字字面入码（vport 全现算）。

### ②-5 渲染腿行内最小扩臂（W4·monitor.js 副行臂·复用不新臂）

副行三元组键序臂行内两枚最小扩（零新腿·零新分支族）：

1. **label 直出**＝行携 label（非空字符串）＝标签面值随键行直出（形制细则归工程师席·约束＝申报面词汇零解释直出）；label 不改变既有取值分支；
2. **value_kind 取值分支**＝行携 value_kind（live/estimate）＝按 `declaredValue(box, key)` 同族直读数值（与无 value_kind 行数字臂同取值律＝缺位不猜同族）；value_kind 面值本身不入渲染（语义族声明＝声明语义册词汇）；estimate 与 live 渲染行为现段一致（差异只在声明语义册登记＝未来甲案落地换源渲染零改）；
3. **禁动面**＝portByp 旁路腿/pluginMainValue 主数值腿/declaredValue 本体/fetchPortByp/零声明现势序＝逐字零触；既有取值分支（sub_port_key/字符串直读/box/顶层/静态 value）零触＝纯超集扩（沿 PORTWORD 扩臂先例）。

### ②-6 config.json 同拍（W5）

config.json backend_plugins[0].observability 两段与 W1 申报件**逐字同拍**（沿 PLUGCARD/PORTWORD 先例·W5 双钉同拍钉守卫）；config.json 系 gitignored 运行面件不随 git 提交（在册先例）。

## ③ 施工约束与如实申报

1. **改造非推倒**＝PORTWORD 现势七文件面（+146/-54）全部在其邻域续改；留用/改造清单＝§②-0；
2. **prefill n 实数腿不施工**＝`prefill_running` 出包腿属 collector_proxy/monitor_ext 卡1 数据面源链（禁动面）＝本票零触＝prefill n 行键在面值缺如实标缺＝实数上卡另票处置（候裁 C-2 连带·设计稿 §三-补）；
3. **丙案降格语义登记**＝prefill 行上限 1 为用户裁定面值（n/1）；n 读数源现势无独立计数（设计稿 §〇-3 直证）＝本票不造数不推算不嗅探＝如实标缺；
4. **随修口径沿册**＝四测试册滚更属合法改码非弱化（归因注记随登）；波及面复跑（observability_container/gateway_status/consume_legs 等涉 observability 面册）零红义务；
5. **零 commit 零 push**＝归主理收口（派单口径「只设计与开票不施工」已在开票轮兑现；施工轮归工程师席）。

## ④ 验收判据（机械可判·设计稿 §六 照录）

| # | 判据 | 判法 |
|---|---|---|
| A1 | 声明面键在场直证 | 申报件两段 backend 键面值恰 `Basalt`/`ComfyUI 分段插件`；sub_rows 恰 5 行（卡1）/9 行（卡2）如 §②-2/②-3 序；label 面值恰用户原话；上限行 value 面值恰 1/10/1/1/1 |
| A2 | config 同拍直证 | config.json 两段与申报件逐字节对等（W5 双钉 PASS） |
| A3 | 三段渲染直证（自证环） | monitor 自证环夹具：卡1 副行五行渲出（port 行带 `prefill + decode` 标签·prefill_running 缺位臂标缺·limit 行 10 直出）；卡2 副行九行渲出（dit_port 行 1101 带 DiT 标签·键序逐字对等申报件） |
| A4 | 数据面键在场直证（卡2 出包腿） | in-process 环（零端口绑定·零现网进程触）/comfy/status payload：dit_port/te_port/vae_port＋dit_flight/te_flight/vae_flight 六键在场＝面值 1101/2001/3001 与 flight 读数（三受管宿主在册臂）；空册臂＝六键缺位不猜 |
| A5 | 形状闸正负臂 | check_shape：带 backend/label/value_kind 正形 PASS；value_kind 与 value 同行＝拒；label 非字符串＝拒；value_kind 出 {live,estimate} 闭集＝拒 |
| A6 | 内核零触直证 | plugin_registry.py/observability_container.py/collector_proxy.py/monitor_ext.py git diff 零行；容器 T2 KEYISH_ALLOWED 零滚（新键经透传腿） |
| A7 | 测试册滚更全绿 | W6-W9 四册全绿＋波及面复跑零红（observability_container/gateway_status/consume_legs 等） |
| A8 | 语法闸 | `node --check monitor/monitor.js` 绿 |
| A9 | 缺位不猜律 | 键缺位臂夹具：卡2 端口/flight 行与主数值位如实标缺＝禁编造禁降级嗅探 |
| A10 | 禁动面自证 | git diff 写面恰落 W1-W9 闭集；§⑤ 禁动面清单文件零行变动逐条直证 |

## ⑤ 边界约束（写域闭集＋禁动面）

**写域闭集（9 文件）**＝W1 plugin_declaration.json（observability 两段）／W2 plugin_declaration.py（check_shape 段键闭集扩三枚＋互斥律随滚）／W3 comfy_gateway.py（**仅** h_gateway_status payload 段增六键＋归因注记）／W4 monitor/monitor.js（副行臂行内两枚最小扩）／W5 config.json（同拍·gitignored）／W6 selftest_monitor.py／W7 selftest_plugin_registry.py／W8 selftest_comfy_split_parity.py（双钉滚更）／W9 selftest_termdom_rename.py（波及滚更）。

**禁动面（零触）**＝

- comfy_gateway.py 聚合腿除 payload 外全段（per_host/segments/roles/探针/expose/registry/last_good/handler/准入/key 闸）＋in_flight_total/inflight/port_display 原键；
- **卡1 数据面源链**＝collector_proxy.py 全件＋monitor_ext.py 全件（gate 段白名单/顶层 inflight/_push_gate/_engine_live_snapshot）；
- 内核面＝gateway/plugin_registry.py／gateway/observability_container.py＝零触；
- monitor.js 主数值腿/declaredValue 本体/fetchPortByp/PLUGIN_META；
- 申报件余节全段（business_gate/metering/guard_entries/face_values/registry_paths/附挂节）＋guard_entries role 值（D/T/V）；
- docs/ 三件套／仓外件／现网进程（8787/1101/2001/3001/8080 零杀零启零重启·全程零端口绑定）／他票票体／账本。

**灰度判据**（票内声明字段·机械比对·不得现场裁量·沿 KEYGATE/PLUGCARD 先例）＝载体无流量开关＝换码装载时点本身（四段部署＋人类闸 L2 用户专属）：

- GR-1 渲染向＝两卡副行行数与键序与申报件恒等（A3 直证）＝卡1 既有 port/inflight/limit 三键面值零变化（8787/n/10 现势面值保留于新键序内）；
- GR-2 出包向＝/comfy/status 既有键集面值零变化＝只增六键＝超集律；inflight==in_flight_total 同值断言在册；
- GR-3 内核向＝内核与卡1 数据面源链零触＝/ext.json 既有消费方零破坏；
- GR-4 重启窗归用户排＝生产动作（票面白纸：本票零现网动作）；
- 机械判据面＝既有夹具随册滚更＋新增格（A3/A4/A5 系）＝零新夹具册。

## ⑥ 候裁点列册（呈裁不自拍·设计稿 §八 照录）

| # | 候裁点 | 架构席建议 | 呈裁对象 |
|---|---|---|---|
| C-1 | 键词汇路线＝乙案（sub_rows 扩 label/value_kind＋段级 backend）vs 甲案（新段级平行键 backend_name/objects/concurrency） | **乙**（内核零触＋副行单轨延续＋PORTWORD 面留用） | 主理人 L2 |
| C-2 | 数据面缺口案（prefill n 无源）＝丙（诚实降格·标签注总运行·键在面值缺）vs 甲（引擎扩面另议·仓外）vs 乙（running−active 差分推算） | **丙**；甲案另立需求申报；乙案不取（推算语义失真风险）；prefill_running 实数上卡触卡1 数据面源禁动面＝另票 | 主理人/用户 |
| C-3 | 卡2 角色对表映射 D/T/V→dit/te/vae 键名入插件码面＝K-6 内核零解释律不侵确认 | 确认（插件自持面·映射纯机械） | 主理人 L2 |
| C-4 | port_display 旧键去留 | **留用**（超集律零破坏） | 主理人 L2 |
| C-5 | 卡1 段② label 形制＝单行 `prefill + decode`（用户原话照录）vs 拆两行各带标签 | **单行照录**（拆行则段②行数与段③对象数对称破坏） | 主理人/用户 |
| C-6 | 卡1 段③ decode 上限行＝`limit` 读数键（box gate·现势 10·真源在闸声明）vs 静态 value 10 | **limit 读数键**（静态 10 会与 config max_inflight 漂移） | 主理人 L2 |

## ⑦ 档位实裁

微档＝闭集 9 文件（设计稿 §五-1 W1-W9）；零新文件（P0 目录闭集零变）；零内核触；零契约滚更义务（observability 段扩键经容器透传腿＝plugin_registry 段键零野键闸零触直证）；零现网动作。

## ⑧ 施工席位指令（工程师席）

1. 开工前置＝候裁点 C-1/C-2/C-5 裁毕（面值前提）＋工作区 PORTWORD 现势面确认（git diff 七文件 +146/-54 在场）；
2. 施工序＝W2（辅钉先行）→W1（申报件）→W5（config 同拍）→W3（出包腿）→W4（渲染腿）→W6-W9（测试册滚更）；
3. 每文件改动自证禁动面（git diff 逐件核对 §⑤ 清单）；
4. 验收全格 A1-A10 复跑＋回流件落 `.collab/returns/engineer/`；
5. 纪律＝临时工作物只落 `.scratch/TK-MON-PLUGCARD-SYMCARDS-20261223-1/`；零 commit 归主理；现网进程零触。

## ⑨ 投递前对账

本票引用主张面＝①用户裁定原话（§① 照录·方向权威源）②设计稿在册复核与设计裁定（`.collab/architect/设计-两卡对称-20261223.md`）③本仓现码现读（行号锚全部在册）④起草轮实跑读数。**零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张**＝投递前对账槽行义务不适用＝沿 PLUGCARD/PORTWORD/MMDMODELS 先例句式直登。
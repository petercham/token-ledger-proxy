# 完工回传（回流四型＝完成）TK-MON-PLUGCARD-PORTWORD-20261223-1（监控页两卡两处治理·v1）

- 席位＝plugcard-fix-eng（工程师席·本票唯一新鲜实例）·回流时戳＝2026-12-23（本轮施工笔）
- 派单口径＝主理人两问裁定（2026-12-23 00:20-00:21·方向权威源）：①MMD 卡 port 键改显实例端口（1101/2001/3001）不显网关 8080 ②两卡主数值显示词汇统一＝出包腿加 inflight 别名键＋卡2 声明 value_key 改 inflight
- 起笔现读＝HEAD `b324522`；工作区跟踪面零脏（起笔 git status 直证＝仅仓外 .collab 未跟踪件他席产物零触）
- 现读复核＝主理人诊断全部复核属实：卡1 status-llm source_face=/ext.json value_key=inflight 副行 port 8787（gate 臂）；卡2 status-mmd source_face=/comfy/status value_key=in_flight_total 副行 port 经 /v1/capabilities gateway.listen=8080（网关门面端口）＝与派单背景一致；payload 段 :6424-6429 现读吻合
- claim 登记表零引用＝投递前对账槽行不适用（本回执工件零引用 claim 登记表实例件内主张＝沿 PLUGCARD/PLUGSEM 先例句式）
- 零 commit／零 push／零入链＝归主理收口（派单明载「不 commit」）

## 一、施工范围与改动清单（七文件）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`（:6429 邻域 payload 段·票面白纸点名写面）

payload 增两枚顶层键（超集律只加键＝既有键逐字节零触）：

- **`"inflight"` 别名键**＝`sum(e["flight"] for e in per_host)` 与 in_flight_total 同值同式（注释一行归因＝TK-MON-PLUGCARD 卡2 主数值词汇统一·别名键超集律）；
- **`"port_display"` 字符串键**＝`"/".join(str(e["vport"]) for e in sorted(per_host, key=...))`＝实例端口升序定序字符串面值（活体直证 "1101/2001/3001"）；枚举源＝per_host vport（_managed_hosts 现成零新探测）；**空册＝键缺位不猜**（`or None` ＋ pop 两行＝受管实例零在册时键不出现＝声明面 port 行如实标缺＝缺位不猜律）；
- 归因注释两段随键在册（票面「注释一行归因」义务）；
- **禁动面自证**：diff 恰 ＋15/-1 全在 payload 字面量段内（git diff 直证）；per_host 聚合腿/segments 段/roles 腿/探针腿/expose 外露臂/registry 腿/last_good 腿/handler 分派/准入腿/key 闸字节零触；in_flight_total 原键逐字节保留；码面零端口数字字面入码（vport 全部现算）。

### 2. `gateway/plugins/comfy_split/plugin_declaration.json`（卡2 status-mmd 段四处换值）

- `value_key`: `in_flight_total` → `inflight`（与卡1 同词汇）；
- sub_rows 三行换值：`{"key": "port", "sub_port_key": "gateway.listen"}` → `{"key": "port_display"}`；`{"key": "in_flight_total"}` → `{"key": "inflight"}`；max_concurrency 行零触；
- `sub_port_byp` 键随旁路臂退场摘除（port 位不再跨面取数＝该键失去承载对象＝携则死键）；
- 卡1 status-llm 段/business_gate/metering/guard_entries 全余节字节级零触（diff 直证恰 7 行变动全在 status-mmd 段）。

### 3. `config.json`（同拍义务·沿 PLUGCARD 先例）

observability/plugin_sections status-mmd 段与申报件逐字同步（value_key＋sub_rows＋sub_port_byp 摘除）；W5 双钉同拍钉 PASS 直证零漂移。注：config.json 系 gitignored 运行面件＝不随 git 提交（沿先例在册）。

### 4. `monitor/monitor.js`（渲染腿最小扩臂＝一处）

副行三元组键序臂增**字符串面值直读臂**（rev-MON-PLUGCARD-PORTWORD 注记在册）：

- 无 box 臂行（row.box 缺位）且同源面顶层键值为非空字符串 → `{kind:"str"}` 直渲面值（申报面词汇零解释＝内核零解释律沿制）；
- 渲染色 `kind === "str"` 并入 num/bool 同臂（esc 转义沿制）；
- **禁动面如实申报**：派单案乙预期「渲染腿零改动」，现读后发现副行臂渲染色只认 num/bool（字符串面值会落 else 臂标「缺」）＝纯声明面改键无法渲出字符串面值＝渲染腿须最小扩臂一枚（上记两行逻辑＋一行渲染色）。扩臂语义＝超集（既有 num/bool/sub_port_key/box/value 四臂逐字零触＝仅新增第五分支）＝零既有卡行为变化（G-C1/G-C5 卡1 三行钉全绿直证）。

### 5-7. 测试册滚更三枚＋随修钉两枚

- **`tests/selftest_monitor.py`**：PLUGCARD G-C 系夹具随现势申报形制滚更（card-mmd 两卡 value_key/port_display/inflight 键序）；G-C2/G-C3/G-C4 判据换值（副行键序钉 port_display/inflight/max_concurrency；端口位钉＝1101/2001/3001 面值在场＋8080 零出现；缺位钉改键缺位臂 face-u＝port_display/inflight 全缺＝端口位与主数值位如实标缺禁编造禁降级）；PLUGSEM G-P 系夹具（frame-f in_flight_total 词汇）零触＝其判定面对象系渲染器通用行为非本票申报面值。
- **`tests/selftest_plugin_registry.py`**：W1 夹具 status-mmd 形制随现势申报滚更（直读臂替旁路臂）；W2/W3/W4 负臂面（sub_port_key/sub_port_byp 形状闸）夹具独立零触＝形状闸臂本身仍在册守卫。
- **`tests/selftest_comfy_split_parity.py`**：双钉滚更（git blob sha1 口径现值现算）：plugin_declaration.json `c69f3899…→c41c66dd…`；comfy_gateway.py `3b0f21e2…→b37825fc…`（raw CRLF 态；两枚随修归因注记随登＝随修口径沿册）。
- **`tests/selftest_termdom_rename.py`**（派单未点名·现读核出波及两枚如实滚更）：
  - **V-e5 键集恰等钉**：/comfy/status 键集随两新键滚（inflight＋port_display 入集＋inflight==in_flight_total 同值断言＋port_display=="1101/2001/3001" 面值断言＝既有六键断言逐字保留）；
  - **T3g 零 vport 身份钉**：用户裁「MMD 卡显实例端口」＝受管实例端口自本票起属申报外露面值（port_display 键）＝判据面对象换代收窄为「port_display 申报外露键之外零 vport 字面＋零宿主 url 身份（127.0.0.1/http 字面仍全零命中）」＝合法改码非弱化；
  - **G-V4 h_gateway_status 函数体哈希钉**：随修口径沿册滚值 `a560343cda2c→238f756b765b`（本票白纸点名写面＝其余七枚零触恒等）。

## 二、择案申报（案乙＋现读修正）

**择案乙**（出包腿 port_display 字符串键直出＋声明面 port 行改 key=port_display 直读），理由：

1. 主理人建议同向：出包腿一行字符串键＝最简；
2. 案甲（数组 instance_ports）需渲染腿扩数组渲臂且副行行渲「n=3」语义失真（declaredValue len 臂）＝字符串面值 "1101/2001/3001" 直渲语义如实；
3. **现读修正一处**：案乙「渲染腿零改动」预期不成立——副行臂渲染色只认 num/bool，字符串面值必落「缺」臂＝渲染腿须扩一枚字符串直读分支（见 §一-4）。此为案乙射程内的最小必要改动（两行逻辑＋一行渲染色），非案甲。

## 三、测试读数（逐册全绿·如实列册）

| 册 | 读数 | 说明 |
|---|---|---|
| tests/selftest_monitor.py | **106/106 PASS** | G-C 系五格全绿（含换值后 G-C2/G-C3/G-C4） |
| tests/selftest_plugin_registry.py | **71/71 PASS** | W1 滚新形制 PASS＋W5 双钉同拍 PASS |
| tests/selftest_comfy_split_parity.py | **59/59 PASS** | 双钉滚更后 P1 全绿（cu130 python 复跑同绿） |
| tests/selftest_termdom_rename.py | **233/233 PASS** | cu130 python（V 系/runtime 格依赖 aiohttp）；基线（stash 后）233/0 对拍＝零预存红 |
| tests/selftest_proxy.py | 100/101 PASS | 唯一红枚 keydist ③-7（MANIFEST.md BOM+CRLF 编码守卫）＝**基线同款红**（stash 后复跑同红同枚）＝与本票零涉（本票零触 keyauth/proxy/MANIFEST 面）＝如实申报非本票引入 |
| tests/selftest_gateway_status.py | **35/35 PASS** | 现读核出波及面（夹具档字节透传钉）复跑全绿 |
| tests/selftest_observability_container.py | **28/28 PASS** | 容器透传腿复跑全绿 |
| node --check monitor/monitor.js | **SYNTAX_OK** | 语法闸绿 |

活体直证（免真机·start_runtime in-process 环内直取 /comfy/status·零端口零现网进程触）：

- 键集＝`in_flight_total, inflight, instances_total, instances_up, last_good, port_display, ports, registry, segments`（两新键在场＋既有键全数在册）；
- `inflight: 0 == in_flight_total: 0`（同值直证）；
- `port_display: "1101/2001/3001"`（三宿主端口面值直证·活体 profile data/comfy-split-leg 三枚带 watch 宿主 1101/2001/3001 对表吻合）。

## 四、禁动面自证

- comfy_gateway.py：除 :6429 邻域 payload 增键（＋归因注记两行）外零触（git diff 直证恰 ＋15/-1 一段）；聚合腿/handler/准入腿/key 闸零触；in_flight_total 原键零触；
- monitor.js：除副行臂字符串直读分支（第五分支超集扩臂）＋渲染色并 kind 外零触；PLUGIN_META/declaredValue/pluginMainValue/fetchPortByp/主数值腿零触；
- 卡1 status-llm 声明零触（plugin_declaration.json/config.json diff 直证全在 status-mmd 段）；
- gateway/collector_proxy.py 零触；仓外件零触；docs/ 零触；他票票体零触；
- 现网进程（1101/2001/3001/8080）零杀零启零重启（全程零端口绑定：活体直证走 in-process 无 TCPSite 环）；
- 未 commit 未 push（归主理裁）。

## 五、如实申报事项

1. **派单射程外随修一册**：tests/selftest_termdom_rename.py 不在派单点名册（selftest_monitor/plugin_registry/parity/proxy），但现读核出其 V-e5（键集恰等）/T3g（零 vport 文本）/G-V4（函数体哈希）三钉受本票改动波及（V-e5/T3g 必红、G-V4 哈希漂）＝按随修口径沿册滚更三钉（归因注记随登）＝不滚则该册 2 红一哈希漂。
2. **案乙渲染腿修正**：见 §二-3（渲染腿两行扩臂非零改动）。
3. **selftest_proxy.py 一红预存**：keydist ③-7 MANIFEST.md 编码守卫红＝基线同款（stash 对拍直证）＝非本票引入＝未修（射程外）。
4. sub_port_byp 键摘除：卡2 port 行不再跨面取数后该键死键＝摘除（形状闸 sub_port_byp 形状臂零触仍在册守卫未来携带者）。

## 六、投递前对账

claim 登记表（claim-commitment-governance templates/claim-register.md）零引用＝投递前对账槽行不适用（沿 PLUGCARD/PLUGSEM/MMDMODELS 先例句式直登）。
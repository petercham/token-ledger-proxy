# 完工回传（回流四型＝完成）TK-MON-PLUGCARD-SYMCARDS-20261223-1（监控页两卡数据对称设计·卡面三段规格落地·v1）

- 席位＝plugcard-fix-eng（工程师席·本票唯一新鲜实例）·回流时戳＝2026-12-23（本轮施工笔）
- 票面真源＝`.collab/tickets/TK-MON-PLUGCARD-SYMCARDS-20261223-1-symmetrical-cards.md`（218 行·架构席 symcards-arch 起草件）＋设计稿 `.collab/architect/设计-两卡对称-20261223.md`（285 行）＝两件全文两读在册；票体四字段零改✓＝本席零触票面
- 派单口径＝主理人六枚候裁点全裁（2026-12-23 00:45·L2）：C-1＝乙案／C-2＝丙案／C-3＝确认／C-4＝port_display 留用／C-5＝单行照录／C-6＝limit 读数键＝全数照此施工
- 起笔现读＝HEAD `b324522`（ANCHOR 对表吻合）；工作区 PORTWORD 现势面七文件 +146/-54 在场确认（开工前置§⑧-1 兑现）＝改造基座留用非推倒（§②-0 清单逐条兑现）
- claim 登记表零引用＝投递前对账槽行不适用（本回执工件零引用 claim 登记表实例件内主张＝沿 PORTWORD/PLUGCARD 先例句式）
- 零 commit／零 push／零入链＝归主理收口（派单明载「不 commit」）

## 一、施工范围与改动清单（W1-W9 闭集 8 tracked 文件＋config.json gitignored）

### W2 `gateway/plugins/comfy_split/plugin_declaration.py`（辅钉先行·施工序首刀）

- 段键闭集扩一枚段级静态键 `backend`（sec_keys 白名单＋形状臂＝缺省则不携键携则非空字符串·归因注记在册）；
- 行级两枚扩键形状臂：`label`（非空字符串·修饰键任意臂共存）＋`value_kind`（二值闭集 live/estimate·面值本身不入渲染）；
- 互斥律随滚：取数臂计数三臂→四臂（value/box/sub_port_key/value_kind 至多携一）＝value_kind 与 value 同行即拒；
- 既有臂（value/box/sub_port_key）形状判据零触＝向后兼容超集。

### W1 `gateway/plugins/comfy_split/plugin_declaration.json`（observability 两段）

- 卡1 status-llm：增 `"backend": "Basalt"`；sub_rows 三行→五行（port 行 label "prefill + decode"＝C-5 用户原话照录／prefill_running value_kind estimate 行＝丙案键在面值缺／prefill_limit value 1 静态／inflight label decode／limit label decode＝C-6 读数键真源闸声明）；
- 卡2 status-mmd：增 `"backend": "ComfyUI 分段插件"`；sub_rows 三行→九行（dit/te/vae_port 三行带 DiT/TE/VAE label＋dit/te/vae_flight 三行带同 label＋dit/te/vae_limit 三行静态 value 1）；
- 两卡 value_key=inflight／value_unit=count／source_face 零触（PORTWORD 留用）；business_gate/metering/guard_entries 全余节字节级零触（diff 直证）。

### W5 `config.json`（同拍·gitignored 运行面件不随 git）

observability 两段与 W1 逐字同拍（W5 双钉同拍钉 PASS 直证零漂移）。

### W3 `gateway/plugins/comfy_split/comfy_gateway.py`（仅 h_gateway_status payload 段邻域）

- payload 段 PORTWORD 施工面之后增逐对象六键：`dit_port`/`te_port`/`vae_port`（字符串·per_host vport 按角色对表直出）＋`dit_flight`/`te_flight`/`vae_flight`（数字·running_by_port 现成）；
- 角色码→键名映射 `{"D": "dit", "T": "te", "V": "vae"}` 入插件码面（C-3 裁＝插件自持面·K-6 内核零解释律不侵）；**码面零端口数字字面**（vport 全现算·映射表零数字）；
- 角色缺位＝该键缺位不猜零第三态；空册＝六键全缺位；
- 归因注记一段在册（票名＋段②③对称落卡语义＋用户裁定原话引用）；
- PORTWORD 留用键零触：in_flight_total/inflight/port_display 原键逐字节保留（C-4 裁留用）。

### W4 `monitor/monitor.js`（副行臂行内两枚最小扩·复用不新臂）

- **label 直出**：行携非空 label＝标签面值前置直出（形制「label 键 值」）＝lbl 前缀注入静态 value 臂与 got 渲染色两出口（纯渲染色修饰·零取值分支改动）；
- **value_kind 取值分支**：行携 value_kind 走既有 declaredValue 直读臂（与无 value_kind 行同取值律零分叉＝estimate 与 live 渲染行为现段一致·面值本身不入渲染）——现势分支链天然覆盖（value_kind 行无 box 无 sub_port_key＝落顶层直读臂）＝**零新增分支代码**＝注释登记在册；
- 禁动面：portByp 旁路腿/pluginMainValue/declaredValue 本体/fetchPortByp/PLUGIN_META/既有取值分支＝逐字零触（diff 直证仅 lbl 两行注入＋渲染色注释与归因注记）。

### W6-W9 测试册滚更四枚

- **W6 selftest_monitor.py**：PLUGCARD 自证环夹具两卡 SECTIONS 随申报件滚更（卡1 五行／卡2 九行＋/face-q 增逐对象六键面值／/face-u 缺位臂）；G-C1..G-C5 判据换值（G-C1＝卡1 五行 label 直出＋prefill_running 缺位＋上限 1/10 钉；G-C2＝卡2 九行键序逐字钉；G-C3＝三端口行 1101/2001/3001 带标签＋8080 零出现；G-C4＝六读数行标缺＋三静态行恒标＋主数值 en-dash；G-C5＝box 臂带 label 仍闭合）＝A3/A9 判据面。
- **W7 selftest_plugin_registry.py**：W1 夹具两卡随申报形制滚更（五行/九行＋backend）；新增 W6 系正负臂六格（正形零目标键报错格＋label 非字符串/value_kind 出闭集/value_kind+value 两臂/backend 空串四负臂）＝A5 判据面。注：正形格判法沿 W2-W4 同势纪律（good_decl 夹具 guard 5 键形制天然不合 16 键闭集＝查目标键报错在场而非全等空表）。
- **W8 selftest_comfy_split_parity.py**：三钉滚更（git blob sha1 现值现算·raw CRLF 态）：plugin_declaration.json `c41c66dd…→8609024c…`；plugin_declaration.py `cf692226…→ea5f3adf…`；comfy_gateway.py `b37825fc…→c75bbed1…`＝三枚随修归因注记随登。
- **W9 selftest_termdom_rename.py**：三钉随修：V-e5 键集恰等钉滚八新键（PORTWORD 两枚＋SYMCARDS 逐对象六键＋逐对象面值断言三端口 1101/2001/3001＋三 flight 零）；T3g 零 vport 身份钉外露键摘除集滚四枚（port_display＋dit/te/vae_port＝同族申报外露面值）；G-V4 h_gateway_status 函数体哈希钉滚值 `238f756b…→360993d2…`。

## 二、验收判据 A1-A10 逐条读数

| # | 判据 | 读数 | 判定 |
|---|---|---|---|
| A1 | 声明面键在场直证 | python 直证：卡1 backend="Basalt"／卡2 backend="ComfyUI 分段插件"；sub_rows 恰 5 行（port/prefill_running/prefill_limit/inflight/limit）/9 行（dit_port/te_port/vae_port/dit_flight/te_flight/vae_flight/dit_limit/te_limit/vae_limit）如 §②-2/②-3 序；label 面值恰用户原话（"prefill + decode"/DiT/TE/VAE）；上限行 value 恰 1/1/1（卡2 三行）＋卡1 prefill_limit 1、decode 上限走 limit 读数键（C-6＝无静态 10） | **绿** |
| A2 | config 同拍直证 | `config.observability == decl.observability` python 直证 True＋W5 双钉 PASS | **绿** |
| A3 | 三段渲染直证（自证环） | monitor 自证环 G-C1：卡1 副行五行渲出（port 行 "prefill + decode port 8787" 标签前置／prefill_running 缺位臂标缺／prefill_limit 1 直出／decode inflight 3／decode limit 10）；G-C2：卡2 副行九行渲出（"DiT dit_port 1101" 等九行键序逐字对等申报件） | **绿**（106/106 全册） |
| A4 | 数据面键在场直证（卡2 出包腿） | in-process 环（start_runtime 零 TCPSite 零端口绑定零现网进程触）/comfy/status：dit_port="1101" te_port="2001" vae_port="3001"＋dit_flight/te_flight/vae_flight=0 六键在场（三受管宿主在册臂）；空册臂＝角色缺位 continue＋空册零迭代＝六键缺位不猜（码面直证） | **绿** |
| A5 | 形状闸正负臂 | W6 六格全绿：正形（backend+label+value_kind 齐携）零目标键报错；四负臂全拒（label 非字符串/value_kind 出闭集 realtime/value_kind+value 同行互斥/backend 空串） | **绿**（77/77 全册） |
| A6 | 内核零触直证 | `git diff gateway/plugin_registry.py gateway/observability_container.py gateway/collector_proxy.py monitor/monitor_ext.py docs/`＝**0 行**（字节级零触直证）；容器 T2 KEYISH_ALLOWED 零滚（backend/label/value_kind 经业务字段透传腿不入元数据族＝observability_container 零触天然成立） | **绿** |
| A7 | 测试册滚更全绿 | 四册：monitor **106/106**／registry **77/77**／parity **59/59**／termdom **233/233**（cu130 python）；波及面复跑：gateway_status **35/35**／observability_container **28/28** 全绿；consume_legs 16/18（两红 C8 collector_proxy blob/行数钉＝**stash 基线对拍同款红**＝HEAD 预存非本票引入＝本票 collector_proxy.py 零触直证见 A6） | **绿**（本票射程内零红） |
| A8 | 语法闸 | `node --check monitor/monitor.js`＝**NODE_OK** | **绿** |
| A9 | 缺位不猜律 | G-C4：/face-u 缺位臂（逐对象六键/inflight 全缺）＝六读数行如实标缺＋三静态 limit 行恒标不受染＋主数值位 en-dash＋1101/8080/8787 字面零出现＝禁编造禁降级嗅探 | **绿** |
| A10 | 禁动面自证 | git diff 写面＝恰 8 tracked 文件全落 W1-W9 闭集（comfy_gateway/plugin_declaration.json/plugin_declaration.py/monitor.js/四测试册）＋config.json（gitignored）；禁动面清单逐件零行：monitor_ext.py/plugin_registry.py/observability_container.py/collector_proxy.py/docs/ 全零；comfy_gateway diff 全在 payload 段（聚合腿/segments/roles/探针/expose/registry/last_good/handler/准入/key 闸零触）；卡1 数据面源链（collector_proxy _push_gate/_engine_live_snapshot）零触；guard_entries role 值 D/T/V 零触；现网进程零触（全程零端口绑定） | **绿** |

## 三、六裁登记行（主理人 2026-12-23 00:45 裁定·施工兑现自证）

- **C-1＝乙案**：sub_rows 扩 label/value_kind 两行级键＋backend 段级静态键＝W2 闭集扩三枚实现；内核零触兑现（A6 零行直证）；
- **C-2＝丙案**：prefill 实数无源如实标缺＝prefill_running 行 value_kind=estimate 键在面值缺（G-C1 缺位臂直证）；「总运行」标签注语义登本回执（声明语义册登记面＝prefill_running 面值语义族＝estimate 降格声明·未来甲案落地换源渲染零改）；prefill 实数上卡另票归引擎侧需求账（主理人记）＝本票零触卡1 数据面源链；
- **C-3＝确认**：D/T/V→dit/te/vae 卡面新键映射落插件码面（comfy_gateway `_role_key_map`）；guard 域 role 值 D/T/V 零触；码面零端口数字字面沿契约（映射表与键名全零数字·vport 现算）；
- **C-4＝留用**：port_display 旧键留用（超集律）＝出包腿原键零触＋卡2 段②改逐对象键后 port_display 仍为聚合面值键（V-e5/T3g 断言在册）；
- **C-5＝单行照录**：卡1 段② label 单行 "prefill + decode"（用户原话忠实照录·A1 面值直证）；
- **C-6＝limit 读数键**：卡1 decode 上限行＝limit box gate 读数键（真源闸声明防 config 漂移·禁静态 value 10 兑现＝申报件无静态 10 面值·A1 直证）。

## 四、禁动面自证（§⑤ 清单逐条）

- comfy_gateway.py 聚合腿除 payload 外全段零触（git diff 单段直证）；in_flight_total/inflight/port_display 原键零触；
- 卡1 数据面源链 collector_proxy.py/monitor_ext.py 全件零触（git diff 0 行直证）；
- 内核面 plugin_registry.py/observability_container.py 零触（git diff 0 行直证）；
- monitor.js 主数值腿/declaredValue 本体/fetchPortByp/PLUGIN_META 零触（diff 仅副行臂 lbl 注入两行＋注记）；
- 申报件余节全段零触（business_gate/metering/guard_entries）＋guard_entries role 值零触；
- docs/ 零触；仓外件零触；现网进程（8787/1101/2001/3001/8080）零杀零启零重启（全程零端口绑定·活体直证走 in-process 无 TCPSite 环）；他票票体零触；账本零触；
- 未 commit 未 push（归主理裁）。

## 五、如实申报事项

1. **consume_legs C8 两红预存**：波及面复跑 consume_legs 16/18＝C8 零回改钉（collector_proxy.py blob 6a810eeb vs want adc0e244＋行数 3338 vs 3317）＝**stash 基线对拍同款红**（HEAD b324522 干净态复跑同红同枚）＝预存非本票引入（本票 collector_proxy.py 零触 A6 直证）＝未修（射程外·钉值老化归他票）。
2. **W6 正形格判法**：good_decl 测试夹具 guard_entries 5 键形制天然不合 check_shape 16 键闭集（W2-W4 负臂只查 bool(perr) 未染此面）＝正形格改「目标键报错在场」判法（errors 面含 label/value_kind/backend/野键报错即红）＝与 W2-W4 同势纪律＝非弱化（目标键判面精确）。
3. **value_kind 零新增分支**：现势分支链（顶层直读臂）天然覆盖 value_kind 行取值＝零新增分支代码＝注释登记（票面 §②-5-2「按 declaredValue 同族直读」兑现）。
4. **PORTWORD 回流件方向作废登记**：前票回流件 `.collab/returns/engineer/RTN-MON-PLUGCARD-PORTWORD-20261223-v1.md` 所述案乙方向已被本票取代；其载荷按 §②-0 清单全部留用改造（port_display/inflight 键与字符串扩臂留用·卡2 sub_rows 三行换九行·卡1 三行换五行）＝零回滚零删除。

## 六、投递前对账

claim 登记表（claim-commitment-governance templates/claim-register.md）零引用＝投递前对账槽行不适用（沿 PORTWORD/PLUGCARD/MMDMODELS 先例句式直登）。
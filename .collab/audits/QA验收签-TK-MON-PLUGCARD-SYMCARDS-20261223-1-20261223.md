# QA 验收签——TK-MON-PLUGCARD-SYMCARDS-20261223-1（监控页两卡数据对称设计·卡面三段规格落地）

- 席位＝symcards-qa（QA 审计席·新鲜实例·未参与本票实现）·验收时戳＝2026-12-23
- 验收起笔现读＝HEAD `b324522`（与票面 ANCHOR 对表吻合）；工作区未提交载荷 8 tracked 文件（+428/-104）＋config.json（gitignored·`.gitignore:4` 直证）同拍在场
- 验收对象＝票面 `.collab/tickets/TK-MON-PLUGCARD-SYMCARDS-20261223-1-symmetrical-cards.md`（218 行全文两读·§③ A1-A10＝判据权威源）＋设计稿 `.collab/architect/设计-两卡对称-20261223.md`（285 行全文读）＋回流件 `.collab/returns/engineer/RTN-TK-MON-PLUGCARD-SYMCARDS-20261223-1-v1.md`（93 行全文读）
- 验收方式＝**独立复跑**（工程师席自报读数零照单全收·全部读数本席现跑现算）＋只读直证；临时工作物落 `.scratch/TK-MON-PLUGCARD-SYMCARDS-20261223-1/qa_inprocess_a4.py`（in-process 夹具·零端口绑定）
- 纪律＝除本签外零文件改动零 commit；现网进程（8787/1101/2001/3001/8080）零杀零启零重启全程零端口绑定
- 用户裁定面值权威源（三段式照录）＝「LLM：1、后端：Basalt 2、端口号+承载对象：8787 - prefill + decode 3、并发数：prefill n/1 decode n/10；MMD：1、后端：ComfyUI 分段插件 2、端口号+承载对象：1101 - DiT，2001 - TE，3001 - VAE 3、并发数：DiT n/1，TE n/1，VAE n/1」

## 一、A1-A10 逐条判定（本席独立读数）

| # | 判据 | 本席独立复跑读数 | 判定 |
|---|---|---|---|
| A1 | 声明面键在场直证 | python 现读 plugin_declaration.json 机械断言全过：卡1 `backend="Basalt"`／卡2 `backend="ComfyUI 分段插件"`；sub_rows 恰 5 行（port/prefill_running/prefill_limit/inflight/limit）／9 行（dit_port/te_port/vae_port/dit_flight/te_flight/vae_flight/dit_limit/te_limit/vae_limit）逐键序断言＝票面 §②-2/②-3 恒等；port 行 label="prefill + decode"（C-5 照录）／prefill_running value_kind=estimate label=prefill／prefill_limit value=1／inflight/limit label=decode；卡2 三端口三 flight 带 DiT/TE/VAE label＋三 limit value=1；observability 段内 `"value": 10` 静态面值正则零命中（C-6 禁静态 10 直证）；guard_entries role 值 D/T/V diff 零行 | **通过** |
| A2 | config 同拍直证 | `config.backend_plugins[0].observability == decl.observability` python 现算 **True**；parity W5 双钉 PASS（见 A7）；config.json gitignored 直证 | **通过** |
| A3 | 三段渲染直证（自证环） | selftest_monitor G-C1..G-C5 独立复跑全绿（106/106 全册）：G-C1＝卡1 副行恰 5 行（"prefill + decode port 8787"标签前置／prefill_running 缺位臂标缺／prefill_limit 1 直出／decode inflight 3／decode limit 10）；G-C2＝卡2 恰 9 行（"DiT dit_port 1101"等九行键序逐字对等申报件·三静态 1 恒标）；G-C5＝box 臂带 label 闭合。断言本体本席现读核对（:2370-2445）＝非空判非弱化 | **通过** |
| A4 | 数据面键在场直证（in-process） | 本席自建 in-process 夹具（`.scratch/…/qa_inprocess_a4.py`·import 直调 h_gateway_status·探针/外露 gpu 腿桩化零 TCP 零端口绑定）：**三受管宿主臂＝dit_port="1101" te_port="2001" vae_port="3001"（字符串）＋dit_flight/te_flight/vae_flight=0（数字）六键在场断言全过；空册臂＝六键全 ABSENT 断言过（缺位不猜零第三态）**；PORTWORD 留用键零破坏（port_display="1101/2001/3001"＋inflight==in_flight_total 断言过） | **通过** |
| A5 | 形状闸正负臂 | plugin_declaration.py diff 现读：段键闭集扩 backend（携则非空字符串臂）＋行级 label 臂（非空字符串）＋value_kind 臂（isinstance str＋闭集 live/estimate）＋取数臂计数三臂→四臂（value_kind 与 value 同行即拒）；W6 系六格（一正四负＋汇总）独立复跑全绿（77/77 全册）；正形格「目标键报错在场」判法本席核＝与 W2-W4 同势（good_decl 夹具 guard 形制天然不合 16 键闭集）＝非弱化 | **通过** |
| A6 | 内核零触直证 | `git diff gateway/plugin_registry.py gateway/observability_container.py gateway/collector_proxy.py monitor/monitor_ext.py docs/` ＝ **0 行**（本席实跑）；容器 SECTION_META_KEYS 现读零滚（backend/label/value_kind 非元数据族＝经业务字段透传腿 :137-139 天然成立）；monitor.js 删除行仅 4 行全在副行臂（lbl 注入＋str 渲染色扩）＝declaredValue/pluginMainValue/fetchPortByp/PLUGIN_META 本体零触 | **通过** |
| A7 | 测试册滚更全绿 | 本席独立复跑（cu130 python）：monitor **106/106**／registry **77/77**／parity **59/59**／termdom **233/233** 四册全绿；波及面 gateway_status **35/35**／observability_container **28/28** 全绿；consume_legs **16/18**（两红 C8 collector_proxy.py blob 6a810eeb vs want adc0e244＋行数 3338 vs 3317）——本席基线对照直证：collector_proxy.py 工作区与 HEAD 零 diff（git diff --stat 空）且 HEAD 态内容同为红（want adc0e244/3317 系陈旧预存钉值）＝**预存红非本票引入成立**；钉值老化归他票如实登记不掩盖 | **通过**（本票射程内零红） |
| A8 | 语法闸 | `node --check monitor/monitor.js`＝**NODE_OK**（本席实跑） | **通过** |
| A9 | 缺位不猜律 | G-C4 独立复跑绿：/face-u 缺位臂（逐对象六键/inflight 全缺）＝六读数行全带「缺」＋三静态 limit 行恒标不受染＋主数值位 en-dash(\u2013)＋1101/8080/8787 字面零编造（断言现读 :2422-2434）；空册臂六键缺位由 A4 本席夹具直证；码面零端口数字字面＝diff 新增行数字命中仅 2 行注释（归因注记） | **通过** |
| A10 | 写域闭集＋禁动面自证 | `git status --short`＝改动面恰 8 tracked 文件全落 W1-W9 闭集（comfy_gateway/plugin_declaration.json/plugin_declaration.py/monitor.js/四测试册）＋config.json（gitignored）；untracked 全为 .collab 文书（他票/本票票件回流件/设计稿）零代码面越界；comfy_gateway diff 全在 h_gateway_status payload 段（:6426 邻域）＝聚合腿/segments/roles/探针/expose/registry/last_good/handler/准入/key 闸零触；卡1 数据面源链（collector_proxy/monitor_ext）零行；申报件余节（business_gate/metering/guard_entries）零行；guard role 值 D/T/V 零触 | **通过** |

## 二、六裁兑现逐枚核验（主理人 2026-12-23 00:45 裁定）

| 裁 | 面值 | 兑现直证（本席现读） | 判定 |
|---|---|---|---|
| C-1 | 乙案（sub_rows 扩 label/value_kind＋backend 段级键·内核零触） | W2 三枚扩键闭集实现；内核三件 diff 0 行（A6）；容器元数据闭集零滚 | 兑现 |
| C-2 | 丙案（prefill 实数无源如实标缺·标签注「总运行」） | prefill_running value_kind=estimate 键在面值缺（A1 键形＋G-C1 缺位臂）；卡1 数据面源链零触（A6）；「总运行」降格语义登回流件 §三在册 | 兑现 |
| C-3 | D/T/V→dit/te/vae 入插件码面·guard 域零触·码面零端口字面 | comfy_gateway `_role_key_map={"D":"dit","T":"te","V":"vae"}` 现读在册；guard role diff 0 行；diff 新增代码行零端口数字字面（仅注释 2 行含用户原话引用） | 兑现 |
| C-4 | port_display 留用 | 出包腿原键零触（A4 夹具断言 port_display 面值在场）；V-e5/T3g 断言在册 | 兑现 |
| C-5 | 卡1 段② label 单行照录「prefill + decode」 | 申报件 label 面值逐字断言＝用户原话照录（A1） | 兑现 |
| C-6 | decode 上限 limit 读数键·禁静态 10 | limit 行 box gate 读数键（A1）；observability 段 `"value": 10` 正则零命中；渲染 10 面值经 G-C1/G-C5 直读闸声明现势 | 兑现 |

## 三、用户三段式面值忠实度（两卡同构）

- **段① 后端名**：卡1 "Basalt"／卡2 "ComfyUI 分段插件"＝申报件 backend 键面值逐字＝用户原话；
- **段② 端口号+承载对象**：卡1 单端口行 label "prefill + decode"（8787 面值经 box gate 读数保留）；卡2 三端口行 dit/te/vae_port 面值 1101/2001/3001 各带 DiT/TE/VAE 标签（A3/A4 双证）＝端口+对象对称落卡；
- **段③ 并发数 n/上限**：卡1 prefill n（estimate 臂如实标缺·丙案）/1（静态）＋decode n（inflight 读数）/10（limit 读数键）；卡2 DiT/TE/VAE 各 n（flight 读数）/1（静态×3）＝上限三段两卡同构成立（A1/A3 键序钉＋G-C1/G-C2 渲染色钉）；
- 语义注对表：n/1＝实例级串行上限 1（用户 2026-12-22 四裁③）／n/10＝闸 limit 10（用户 2026-12-21 裁）＝面值忠实无漂移。

## 四、如实登记事项（非红·不影响通过判定）

1. **consume_legs C8 两红预存**：钉值 adc0e244/3317 与 HEAD 现值 8c7e0e0d/3338 老化不符＝collector_proxy.py 本票零触直证（A6/A10）＝预存非本票引入＝未修（射程外·钉值老化归他票处置）；
2. **W6 正形格判法**：「目标键报错在场」判法经本席审＝与 W2-W4 同势非弱化（回流件 §五-2 如实申报兑现）；
3. **value_kind 零新增分支**：现势顶层直读臂天然覆盖＝零新增分支代码＝注释登记在册（票面 §②-5-2 兑现）＝非弱化；
4. **回流件 parity 钉报「raw CRLF 态」**：本席双态复算核实＝json/cg 两枚 raw(CRLF) 态命中钉值、pdecl raw 态即命中＝钉值真源核对无误；
5. 未 commit 未 push＝归主理收口（派单明载）。

## 五、总体结论

**通过**。A1-A10 十条判据本席独立复跑全绿；六裁逐枚兑现；用户三段式面值两卡同构忠实；写域恰落闭集；禁动面零触；预存红两枚如实归因非本票引入。验收签归本席（QA 审计席）出具；后续放行/入链归主理人裁量（人类闸 L2 沿册）。

## 六、投递前对账

本签引用主张面＝①用户裁定原话（票面 §① 照录·面值权威源）②票面/设计稿/回流件三件现读③本席验收轮实跑读数（四册＋波及面两册＋in-process 夹具＋git diff 直证·全部本席现算）④工程师席回流件自报读数仅作对照参照。**零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张**＝投递前对账槽行义务不适用＝沿 PORTWORD/PLUGCARD/MMDMODELS/SYMCARDS 票件先例句式直登。

---

签名：QA 审计席 symcards-qa（新鲜实例·独立验收）
时戳：2026-12-23
结论：**A1-A10 全绿·六裁全兑现·总体通过**
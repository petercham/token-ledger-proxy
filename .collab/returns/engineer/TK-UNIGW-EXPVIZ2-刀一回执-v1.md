# TK-UNIGW-EXPVIZ-20261216-2 刀一施工回执 v1

- 席位＝工程席（software-team-engineer·一票一新鲜实例）· 租约＝engineer·`gateway/**`＋`tests/**`·hash `192752f2`（另笔 `.collab/returns/engineer/` 回执落位沿册）
- 回流型＝**完成**（四型之完成）
- ANCHOR＝HEAD `dbb9292`（主理收账·EXPVIZ 裁定入册＋刀一开票租约）起跑 · 载荷 commit＝本回执随笔（主理收账滚码窗另择）
- 裁定真源＝`.collab/architect/ADR-EXPVIZ-vport暴露面裁定-20261216.md` 现读在册（§四 schema/§四.5 附挂节形制逐字照裁；与派发票提示零冲突）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码现读＋现跑读数）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册

## 一、改动点位清单（文件×函数×性质）

### 1. `gateway/plugins/comfy_split/comfy_gateway.py`

| 函数/位置 | 性质 | 内容 |
|---|---|---|
| `h_gateway_status`（出包聚合层） | **换代重写** | 回包改 `segments[]` 角色聚合行制＝逐段一行 `{role, instances, instances_up, all_open, in_flight}`（段无实例时 `all_open` 键不出现＝§四.1）；顶层 `in_flight` 逐 vport 键 map 与逐受管实例 `ports[]` 全量行制**退场不留双形**；`ports` 名分换代＝「申报外露子集」（白名单在场非空才出键＝缺位整键不出现）；顶层 `role`/`last_good` 两腿零动（缺位不猜沿册）；每请求实时计算律沿册＝零缓存复用；取值四腿（`_decl_roles_by_port`/`_running_jobs_by_port`/`_managed_hosts`/`_probe_tcp`）**零重写**＝端口键聚合后即弃不出包 |
| `_decl_expose_names`（新增腿） | **新增** | 申报外露白名单回读＝`_DECL.status_exposure.expose` 直读（guard entry `name` 账键白名单＝按名不按端口＝**零端口字面入码**）；节缺位/expose 缺位/空数组/非字符串元素剔空＝None＝缺省态零实例身份外露（缺位不猜不造第三态） |
| expose 臂行构造（`h_gateway_status` 内） | **新增** | name→申报 `guard_entries[].port`→受管行对表＝`ports[]` 恰含白名单命中行（五键 `name/vport/open/upstream_up/in_flight`＝§四.3）；对不上的 name 天然零行＝降格臂语义 |
| `profile_refresh_middleware` | **补挂点一枚** | ADR §五-4 热更挂点＝每 HTTP 面_entry 追加 `_declaration_refresh()` 一枚（装载器自带 (mtime,size) 缓存＝命中一次 os.stat 零解析＝先例形制同源）＝热改申报 `status_exposure` 随下一次读面生效＝与 config 热读语义平价 |

### 2. `gateway/plugins/comfy_split/plugin_declaration.py`

| 位置 | 性质 | 内容 |
|---|---|---|
| `DECLARATION_ATTACHMENTS` | **扩名分一枚** | 白纸附挂节四枚→五枚（＋`status_exposure`）＝顶层闭集白名单随扩＝§四.5 逐字照裁；沿 face_values 先例＝不入契约闭集＝零契约滚更义务 |
| `check_shape` | **形状闸随滚** | 节在场应对象、`expose` 在场应字符串数组（携则非空元素）；节缺位＝缺省态合法 |
| `check_exposure_face`（新增） | **新增降格臂** | `expose` 元素应命中 `guard_entries[].name` 集＝不命中该元素降格不采＋归因（fail-open 族＝只归因不整拒）；归因随 `load_declaration` 归因面走 print-once＋事件账（禁第二本账沿册） |
| `load_declaration` | **一行接线** | 装载绿后追加 `check_exposure_face(raw)` 漂移并入（与六键对表漂移同路） |

### 3. `tests/selftest_termdom_rename.py`

T3 族换钉＋外露臂新钉（换钉对照见 §三）；申报外露臂夹具＝tests 内自造真件副本（TMP 落位＝零触申报本体零触腿仓）。

### 4. `tests/selftest_comfy_split_parity.py`

P1 随钉重编译两枚（沿 b0e2879 先例口径＝载荷后现值现算滚更）：`plugin_declaration.py` `24dd9eef…→5fe39064…`／`comfy_gateway.py` `5a8a2176…→f031d82b…`（LF 双态恒等现算直证）。

## 二、自测前后读数（先验红→换钉后绿过程在册·G4PRIORRED 先例形制）

解释器口径＝`C:/ProgramData/anaconda3/python.exe`（3.11.5·aiohttp 在岗＝start-proxy.bat 缺省序真主沿 OPS-1215-BATPY-1；基座 python 3.13.14 无 aiohttp＝in-process 册必用 anaconda 口径）。

| 阶段 | 册 | 读数 |
|---|---|---|
| 改码前基线 | termdom | 49 passed, 0 failed（旧钉在场） |
| 改码前基线 | parity | 51 passed, 0 failed |
| **换钉后·落码前（先验红）** | termdom | **45 passed, 6 failed**＝T3a/T3b/T3c/T3d/T3e/T3g 六格红（segments 缺位＝rows=[]／`ports`＋`in_flight` 旧形制在场＝双形不留红／回包文本级 vport 字面在场＝T3g 红＝缺陷本体直证） |
| 落码＋校验器随滚＋挂点后 | termdom | **55 passed, 0 failed**（T3a-T3g 换钉臂全绿＋T3h-T3k 新臂全绿） |
| 随钉重编译后 | parity | 51 passed, 0 failed（两枚重钉咬合直证） |
| 邻面回归 | consume_legs | 12/12 绿 |
| 邻面回归 | plugin_registry | 53 passed, 0 failed |
| 邻面回归 | gateway_status | 18/18 PASS |
| 邻面回归 | watch_guard_contract | 22 passed, 0 failed |
| 邻面回归 | bzone_hooks | 7/7 绿 |
| 邻面回归 | monitor | 92/92 PASS（fetch-frame 通用渲染零段名分支＝新形制天然兼容直证） |
| 邻面回归 | facade_route_arm | 12 passed, 0 failed |
| 零触直证 | meter_exit | G1-G6 全绿（`status["ports"][0].vport` 读值＝内核 `_gateway_status_payload` 非本面＝ADR §五-9 零触直证在册） |
| 零触直证 | proxy | 94/94 PASS（:1246 读内核 `/gateway/status`＝非本面） |

新格关键读数：
- T3g 缺省态回包 JSON 文本级 `2001`/`3001` 零出现＋缺省态 `1101` 零出现（§4.4 断言判据直证）；
- T3c A 侧两问机答＝`role=="D"` 行 `instances` 之和＝1（占用臂＝同形制 `in_flight` 之和＝T3e 逐段在岗恒等全 0 空窗臂）；
- T3d 双形不留＝顶层 `in_flight` 整键退场＋缺省态 `ports` 整键不出现；
- T2b 别名腿 `/facade/status` 同 handler 回包恒等（同窗同形制＝§五-1 随滚直证）。

写面 grep 守卫钉核验＝`git diff` 新增行 `1101|2001|3001` 零命中（契约 §二「零端口字面入码面」硬律保持＝tests 夹具面 vport 字面属守卫钉对象面沿例外）。

## 三、换钉对照（旧钉→新钉）

| 旧钉（TERMDOM 刀一·随裁必红＝先验红在册） | 新钉（EXPVIZ 裁定形制） |
|---|---|
| T3a `ports[]` 三 fixture vports 恒列（{1101,2001,3001}） | T3a `segments[]` 行数＝申报段别基数＝D/T/V 三行 |
| T3b 逐行 `role` 行键对申报面（1101=D/2001=T/3001=V） | T3b 逐段行键形制（instances/instances_up/in_flight int＋all_open bool） |
| T3c `in_flight` 逐 vport 三键在场 | T3c A 侧 Q1 机答＝role==D 行 instances 之和==1 |
| T3d 逐 vport 在岗全 0（len==3） | T3d 双形不留＝顶层 in_flight 退场＋缺省态 ports 整键不出现 |
| T3e queued 逐 vport 缺位如实 | T3e 逐段在岗恒等全 0／T3f queued 缺位如实沿册（对象面换段行） |
| （无） | **T3g 新增可机断言**＝回包 JSON 文本级零出现 2001/3001（缺省态含 1101） |
| （无） | T3h 校验器形状闸收 status_exposure／T3i 降格臂归因／T3j expose 臂 ports[] 恰含白名单行＋五键／T3k expose 臂 segments 照在＋降格 name 零行 |

## 四、零触碰与边界申报

- **内核面零触碰**＝`git diff --stat` 四文件＝`gateway/plugin_registry.py` 及内核面任何文件零改动直证（附挂节消费只在插件自校验器＋查询面腿＝ADR §五-10）。
- **申报本体零改动**＝`plugin_declaration.json` blob `b72d33e4…` 不动（现网缺省态＝不携节＝零实例身份外露）；附挂节样例＝tests 内自造夹具（TMP 落位）＝腿仓 `C:/Work/Projects/comfy-split-gateway` 零触。
- **config.json 镜像段 `source_face` attestation 漂移随滚＝主理随滚笔**（票 §刀一要件 3＝仓根运行件＝租约外零触＝如实呈报待主理）。
- 滚码窗零触＝本回执不 commit 不 push、8080 零重启（主理择机·看护在岗三段序律）。
- 刀二候另笔零预＝契约书 JQ4 消费笔／APIDOC v4／A 侧知会件＝刀一上线验收后另排（票面白纸）。
- `/facade/status` 别名腿保留注册（同 handler 同形制随滚＝T2b 字节对等钉＝退场另笔沿 TERMDOM 现册）。
- queued 补喂腿缺位如实零预（ADR §七沿册）。

## 五、.scratch 清理确认

`.scratch/TK-EXPVIZ2-1216/` 已建已清空退场（临时工作物零落盘＝夹具全走系统 temp＝`ls .scratch` 零该目录直证）。

## 六、回执哈希链

- 基线＝HEAD `dbb9292`；载荷文件四枚现值 blob＝`comfy_gateway.py` `f031d82b0914102a605bcc62391bd445002160ea`／`plugin_declaration.py` `5fe39064d3011d6902a5f82ea151b0868675d3be`／`selftest_termdom_rename.py`／`selftest_comfy_split_parity.py`（提交后以 git 提交链为全量对账真相源沿日终对账制）。

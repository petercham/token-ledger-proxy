# TK-UNIGW-EXPVIZ-20261216-1 · 裁定回执 v1（架构席）

- 任务＝/comfy/status vport 暴露面缺陷设计裁定（票面＝.collab/tickets/TK-UNIGW-EXPVIZ-20261216-1-status-vport-exposure.md）
- 产出＝一枚裁定件：`.collab/architect/ADR-EXPVIZ-vport暴露面裁定-20261216.md`（含裁定正文／现读取证台账／逐项裁据／新形制生产级面值／影响面清单／施工刀拆法建议）
- 纪律核盘＝只出裁定件＋本回执两枚；零改码、零改 docs、零 commit、零 push。

## 裁定结论一句话

**采甲案**（暴露面收口权归插件申报面·新增白纸附挂节 `status_exposure`·缺省零身份外露·查询面换代角色聚合行制 `segments[]`），**不采乙案**（C 本体运行件层端口暴露配置＝触契约 §二 在册硬律「零 MMD 端口名册零端口字面入码面」＝一条即否决）。

## 现读取证面清单（禁凭记忆·四面对读在册）

| 面 | 文件 | 关键读数 |
|---|---|---|
| 查询面构造 | comfy_gateway.py :3993-4041（h_gateway_status）＋:3945/:3953/:3967 三取值腿 | 回包行键逐枚＝`ports[]`（vport/open/upstream_up/role）＋顶层 `in_flight`（逐 vport）＋顶层 `role`＋`last_good`；受管集＝profile hosts 带 watch 段＝三枚恒列 |
| 申报面本体 | plugin_declaration.json 全节＋plugin_declaration.py :30-41/:88-193 | 端口名册＋role 已在申报面在册（1101=D/2001=T/3001=V）；顶层闭集白名单＝契约八字段＋白纸附挂节四枚＝附挂节先例在册 |
| 内核消费面 | plugin_registry.py :102-199 | 内核校验器顶层零野键闸（野键闸只在插件自校验器在岗）＝申报件加白纸附挂节＝内核装载链天然兼容＝零契约滚更义务（契约 §五 :86 沿册） |
| 运行 config.json | `backend_plugins` 段现值 | 镜像在册；attestation 漂移顺带发现＝镜像 `source_face` 旧面值族（/facade/status、/ports）vs 本体新面值（/comfy/*）＝入影响面随滚项 |
| 契约书 | docs/backend-plugin-contract.md 全文 | §二「零 MMD 端口名册零端口字面入码面（守卫钉＝写面 grep 数字字面零命中）」＝乙案否决裁据；§三 JQ4（:73）「vport 行键射程未消歧前任何改名须另票」＝本票即该另票＝消费笔随滚 |
| APIDOC v3 | EXT-2026-12-16-C-A-CGW-API-DOC-v3.md §2.9/:13/:200/:218 | 现面值＝`role=="D"` 筛行数＋`in_flight["1101"]`＋三 vport 对外声明在册＝v4 随滚点位清单 |
| 监视页取数腿 | monitor/monitor.js :669-752 | fetch-frame 腿零段名/零域字段分支＝通用标量/数组渲染＝新形制天然兼容（前端零触直证） |
| 守卫册钉 | tests/selftest_termdom_rename.py T3a-T3e／selftest_comfy_split_parity.py 钉表／selftest_meter_exit.py G6／selftest_proxy.py :1246 | T3 族现钉＝三 fixture vports 恒列＋逐 vport 三键＝随裁必红＝先验红在册换钉；parity 两枚 blob 钉随滚重钉；后两枚读内核面非本面＝零触直证 |

## 五裁据落点摘要（详论在裁定件 §三）

1. **单一申报真源纪律**＝端口名册＋段别唯一真源已在申报面；甲＝同一真源自然扩面；乙＝第二端口名册＝拆带守卫钉的机制纪律＝否决。
2. **热更语义**＝甲案现势须重启（装载挂点仅启动段两枚），补法在册廉价（profile_refresh_middleware os.stat 守卫先例形制补一枚读面挂点）＝补后与乙案 config 热读平价。
3. **A 侧契约稳定性**＝两案同价（回包必变＝APIDOC 必滚一次）；乙案另需契约/运维册开新键面＝文档扩面更大。
4. **最小暴露默认值**＝采「缺省零身份外露」（严一档于票面建议「缺省暴露 role==D」）＝后者须码面持 `"D"` 段别词表判定＝违 T3 申报真源／切缝④／K-6 三族同向纪律；外露走显式申报白名单（按 name 不按端口＝白名单零端口字面）。
5. **新形制可行性**＝票面问「数量/占用可否只经 role 行键不露 vport 身份」＝可：两取值腿零重写、只改出包聚合层按 role 聚合后即弃端口键；A 侧两问机答判据＋「2001/3001 零出现」可机断言均在裁定件 §4.4 面值在册。

## 新形制速览（全面值见裁定件 §四）

- 缺省态回包＝`segments[]`（role/instances/instances_up/all_open/in_flight 逐段一行）＋顶层 `role`/`last_good`；`ports` 整键不出现。
- 顶层 `in_flight` 逐 vport map 与逐实例 `ports[]` 退场（不留过渡双形）；`queued` 沿册不出现。
- A 侧新读法＝数量＝role==D 段行 `instances` 之和；占用＝role==D 段行 `in_flight` 之和。

## 施工刀拆法建议（裁定件 §六·另票 TK-UNIGW-EXPVIZ-20261216-2 建议号）

- 刀一＝落码＋随码钉（查询面构造换代／申报节＋自校验器闸／热更挂点／config 镜像随滚并顺带清算 attestation 漂移／T3 先验红换钉＋parity 重钉）。
- 刀二＝契约随滚（§三 JQ4 消费笔 append 节）＋APIDOC v4 重写＋A 侧知会件。
- 验收＝A 侧复探断言「回包 JSON 文本级零出现 2001/3001（缺省态含 1101）＋两问新读法对等」落 A 侧回执；两侧各自收口不互候。

## 边界与如实登记

- 射程只覆盖 `/comfy/status`（及同 handler 别名腿 `/facade/status`）；内核面 `/gateway/status` 行制（GS-2 含 vport）＝另一门面零触，若认定同超露＝另票。
- 逐段 `queued` 补喂腿沿 TERMDOM 在册候裁＝本裁定零预。
- 附挂节 `status_exposure` 不入契约闭集＝契约版本零滚（v3 不动）；ADR 终写归主理通道（本席只出裁定件供誊录）。

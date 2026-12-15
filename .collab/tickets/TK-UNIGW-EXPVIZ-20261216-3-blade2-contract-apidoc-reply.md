# TK-UNIGW-EXPVIZ-20261216-3 · 刀二：契约消费笔＋APIDOC v4＋A 回执件

- Status: active
- 开票: 主理记账 2026-12-16 06:5x（A 侧工单 EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1 消费触发）
- 前置: EXPVIZ 裁定件（采甲案）＋刀一已上线（commit fbbb8f7·滚码窗 3d97cf0·活体 61184）

## 缘起（同步债定性·C 侧程序债在册）
- A 侧驻窗三轮探得 /comfy/status 已换 segments[] 聚合形制（无 ports[]/machine_id/逐 vport in_flight map）＝刀一上线面值，非故障＝EXPVIZ 裁决定态。
- 断链程序归因＝我方刀一先行上线而刀二（契约书随滚＋APIDOC v4＋A 知会件）未同窗出齐，A 仍按 v3 §2.9 旧面值消费＝我方文档同步滞后于代码。A 侧行为链全程正常。

## 要件
1. **回执件**（候裁两要素给值）落 .collab/drafts/EXPVIZ3/回执段-v1.md（架构席产段）→ 主理转正入 .collab/outbox/EXT-2026-12-16-A-CGW-COMFYSTATUS-RESTORE-REPLY-v1.md：
   - R-1 给值＝有改动（查询面收口＝vport 暴露面缺陷修复·用户定性白纸在册）／已生效（滚码完成·当前运行码＝commit fbbb8f7 载荷）/生效时间 2026-12-16 05:5x。
   - R-2 给值＝segments[] 为定态不恢复旧格式；附新版 schema 完整样例（生产级形制）＋expose 白名单臂说明（插件申报面 status_exposure 节可按名分启用 D 承载口身份外露＝A 若候选登记确需 machine_id+vport+role 三元组，C 侧可经申报臂定向恢复该子集暴露＝A 侧自行评估走哪条）。
   - 体例沿 D-20261216-DOCPROD（零过程语零内部指针·票号不入正文）＋他域工单规范卷回执口径。
2. **APIDOC v4**＝v3 基础上 §2.9（status 面）换面 segments[] 形制＋expose 臂节；落 .collab/drafts/EXPVIZ3/API-DOC-v4-段.md（架构席产稿）→ 主理转正入 .collab/outbox/EXT-2026-12-16-A-CGW-API-DOC-v4.md（取代 v3＝取代关系归主理登记笔）。
3. **契约书 JQ4 消费笔**＝docs/backend-plugin-contract.md 查询面/申报面节随滚 status_exposure 附挂节名分与消费语义（最小改动）。域合规形制＝架构席写域不含 docs/（表2-1 现读），架构席出修订段落件落 .collab/architect/，主理按 host「docs/转正代写」通道誊入本体（TERMDOC 窗架构席直写 docs＝租约外先例不收敛）。
4. 三 vport 后端在听态经 instances_up 语义保留＝回执内对 A 说明「候选可登性」判据新读法（instances/instances_up/all_open）。

## 验收（节点4 另窗）
- 回执两要素给值齐＋schema 样例与活体回包对位（无 key 面沿守卫钉＋带 key 面＝A 侧持 key 复验）；
- APIDOC v4 噪声自审零命中（DOCPROD 判据）＋facade 零出现（过渡别名除外）；
- 契约书改动与裁定件面值对位。

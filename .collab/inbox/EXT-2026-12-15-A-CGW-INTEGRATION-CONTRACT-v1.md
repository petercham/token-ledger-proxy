# 转交工单 · 产品 C（终端统一网关）· 整合上线后 A↔C 对接契约确认 · 2026-12-15

> 出具＝百工软件团队主理人（蒸馏底稿·主理人誊录权）｜成稿＝架构席（照本仓 board 跨侧工单先例形制核稿归整）｜呈决策者阅后发件
> 依据令＝INTK-0556（8188 退役）＋INTK-0557（决策者 2026-12-15 13:01 原话，逐字：「以后就不存在独立的 ComfyUI 分段网关了，只有一个唯一的 C 网关 8080」·D:/Projects/RoundAbout-MCP/sources/human-instruction-2026-12-15-c-gateway-8080-single.md·sha256 e88ee437）
> 底稿指针＝.collab/board/c-gateway-integration-ticket-draft-2026-12-15.md（本件照誊核稿，零语义新增）

## 一、问题定性（设计层，不是实现细节）

决策者 13:00/13:01 两令＝C 侧整合终态定死：**独立 ComfyUI 分段网关形态作废，C 侧唯一对外口＝8080**。002 侧完工整合中，完工后 A 侧将启动 NASDEPLOY 票后半段（J-d 真出片＋结果回收验证）。

**A 侧对接契约缺口（本工单存在的理由）**：A 在册契约件＝facade 契约 v0.2（docs/specs/facade-contract-v0-2026-11-16.md）＋B 任务 API v0.2（docs/specs/b-task-api-v0-2-2026-11-27.md），形制全部挂在"独立分段网关＋虚拟端口＋facade 独立 token"旧形态上。C 整合后对外契约面（端点集/鉴权/任务语义/回执语义/计量直报）真值在 C 侧整合实装，A 侧零在册——**该缺口非 A 侧可自行填补面，须 C 侧供值或两侧共订滚版**。

## 二、要你做的（A 消费面五面·问句照底稿誊录）

A＝安全门（key 校验、记账、限流、路由）；生成域任务流转现状形制（旧契约在册面，供 C 侧对照整合实装差异；下表"旧在册面值"列仅作对照指针，非新契约承诺）：

1. **任务提交**：旧面＝`POST /prompt`（请求 {"prompt": <workflow JSON>}，成功回 prompt_id）；A 生成域适配器代发，提交方＝A 单点。问：C 网关 8080 上提交端点与报文形制是否沿此语义？
2. **状态/进度查询**：旧面＝WS 事件帧（execution_start/progress/executed/execution_success/execution_error 等）＋/history 取回。问：C 整合后状态面与产物取回端点形制？history 易失面口径（A 侧任务↔产物登记归 A 持久真源，C 侧易失面存活期内取数）。
3. **鉴权形制**：旧面＝facade 面独立 Bearer token（FACADE_TOKEN env 名载体，值不入册）＋虚拟端口透传引擎原生语义（成员 key 环在 A 校验）。问：C 网关 8080 统一口上生成域提交的鉴权是哪一种？token 供给通道（沿用现有 env 名载体形制即可，值人递）。
4. **错误回传语义**：常设条款（INTK-0302/0303）＝「有问题的图能返回异常即到位」＋A 编译段禁静默兜底＝坏图异常沿链炸穿具名回传。问：C 侧对坏图（node_errors/validate 拒绝）的回传形制承诺？
5. **计量直报环**：常设条款＝计量真源在终端侧，C 持一手账（token 实耗/算力消耗）给 A 消费（facade_client 直报消费环＋direct_report_source 标记；A 只消费不改写不代记）。问：C 整合后直报环端点/报文形制？

## 三、候 C 侧供值的开放项（七项·工单核心问句）

| # | 开放项（问句） | A 侧旧在册面值（对照指针） |
|---|---|---|
| 1 | C 网关 8080 上生成域提交端点路径＋报文？ | POST /prompt（虚拟端口透传形制）·docs/specs/facade-contract-v0-2026-11-16.md §3 |
| 2 | 任务状态/产物取回端点集？ | WS 帧＋/history/{pid}·docs/specs/facade-contract-v0-2026-11-16.md §3/§10 |
| 3 | 鉴权形制与 token 供给通道？ | FACADE_TOKEN Bearer（facade 面）·docs/specs/facade-contract-v0-2026-11-16.md §4/§5 |
| 4 | 坏图异常回传语义？ | node_errors＋非200（沿 ComfyUI 原生）·docs/specs/facade-contract-v0-2026-11-16.md §3 |
| 5 | 计量直报环端点/报文？ | facade_client 直报环·docs/specs/facade-contract-v0-2026-11-16.md §4 |
| 6 | host 实值确认（002 完工后 A 可达址）？ | 候选行 192.168.31.148（声明面滚值候此确认·非承诺，实值候 C 侧确认） |
| 7 | facade 契约 v0.2／b-task-api v0.2 两枚的滚版责任与通道（A 侧改稿 or 两侧共订）？ | ——（docs/specs/facade-contract-v0-2026-11-16.md＋docs/specs/b-task-api-v0-2-2026-11-27.md 现挂旧形态） |

**回执要求**：C 侧对七开放项**逐项给值或指路**（给值＝新契约面值随值供真源指针；指路＝指至 C 侧在册件节名，A 侧据此自取）。开放项只列问句，不摆候选选项（候裁候选形例禁例沿册）。

## 四、时限与触发关系

- C 侧整合完工知会（决策者通知）＝NASDEPLOY 后半段触发器；
- **本工单应在 C 完工前送达**＝C 侧可按 A 消费面核对整合实装，避免完工后返工对接面；
- 完工后 A 即启动 NASDEPLOY 后半段 J-d 验证（真出片＋结果回收），**对接值（§三开放项 1–5）为后半段阻塞面**；
- 后半段计划件＝D:/Projects/RoundAbout-MCP/.collab/drafts/2026-12-15-NASDEPLOY-后半段计划-v1.md（v1.3·C 目的地已定 8080 唯一口）。

## 五、发件通道与纪律申报

- 发件通道候决策者定（人递/issue 通道）＝本件只成稿；
- 零自造端点面值：A 侧旧在册面值只作对照指针（文件路径＋节名），不写成新契约承诺；
- 决策者令原话只誊录引用（INTK-0556＋INTK-0557 原文见头注），零改写语义；
- 成稿（契约滚版方案）归架构席核稿归整；成稿对底稿差异仅体例归整与指针补全，零语义新增；
- 投递前对账申明：find claim-register 现跑零命中（本仓无该登记表实例件）＝零引用该表主张＝槽行义务未触发，沿 D-38。
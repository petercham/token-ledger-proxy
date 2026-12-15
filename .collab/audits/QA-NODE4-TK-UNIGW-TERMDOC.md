# QA-NODE4-TK-UNIGW-TERMDOC · 节点4 盲审窗判词

- 票面＝`.collab/tickets/TK-UNIGW-TERMDOC-20261216-1-docs-terminology.md`（勘正笔后回 active 态票面）
- 判席＝QA 席（software-team-qa）·盲审窗·2026-12-16
- 盲审口径在册：本窗未读 `.collab/returns/architect/TK-UNIGW-TERMDOC-回执-v1.md` 与 commit 消息内主理复核读数；判定只从票面四判据＋盘上四本现态＋代码/申报/裁决面现读独立推导。
- 直证基准面＝git 现态（HEAD＝a403d6b）＋工作区现读。

## 总判

**四判据全 PASS＋改动范围纪律 PASS＝盲审全绿。按票面勘正笔「全 PASS→按判词重闭」。**

---

## K-1 四本现态面 grep facade 零命中 → **PASS**

直证：`grep -n -i facade` 对四本（docs/unigw-architecture.md、docs/backend-plugin-contract.md、docs/watch-guard-contract.md、README.md）＝命中总数 **1**。

逐处归位登记（裁量归本席）：

| 命中处 | 内容摘要 | 归位判定 |
|---|---|---|
| `docs/unigw-architecture.md:12` | §〇「退役术语登记」条目：facade 及其旧面值族具名＋`GET /facade/status` 现为 `GET /comfy/status` 兼容别名（在岗·将退役） | **合法**＝架构书退役术语登记节具名处，票面白纸除外项 |

- 契约书/看护书/README：零命中。看护书 `role` 枚举行原 `facade` 字段值已滚为 `main/standby/dit/T/D/V/…`（diff 直证：单行滚）。
- CHANGELOG/MANIFEST 史面 facade 字样＝历史节按裁面零触（见范围纪律），不算违例沿票面白纸。

## K-2 契约书示例区 route_prefixes 零 /v1 打头残留＋示例面值与运行申报面对等 → **PASS**

直证①（示例区）：契约书 `route_prefixes` 在场行＝23/24/60/61/116，示例值行 24＝`["/comfy/...", "..."]`（diff 直证：原 `["/v1/...", "..."]` 滚入）。契约书全 `/v1` 命中＝行 13（版本号形制族 `域/vN` 字面）、行 61（命名域入列律条文＝「/v1/* 命名空间＝LLM 域专属」规范性表述）、行 85（契约版本 `backend-plugin/v3` 及沿革）＝**示例区零 /v1 打头 route_prefixes 残留**，余命中全属版本号族/条文族。

直证②（对等性）：根 `config.json` 运行申报面现读＝
- `plugin_id = "comfy-split-gateway"`（对位契约 §一「具名小写连字符」形制）✓
- `business_gate.route_prefixes = ["/comfy", "/facade/status"]`＝主前缀 `/comfy` 与契约示例 `/comfy/...` 形制对等；次位 `/facade/status`＝过渡别名，其身份已在架构书 §〇 退役登记节具名登记（在岗·将退役），文档面状态与运行面状态一致（申报面 method_scope 注记自述「A 切改窗后另笔退役刀随退」）＝不构成文档-申报互斥；
- §四 `source_face` 示例滚 `/comfy/status` 与代码路由现态对位：`gateway/plugins/comfy_split/comfy_gateway.py:4083-4084`＝`/comfy/status` 主面＋`/facade/status` 别名腿同 handler ✓。

登记观察（不构成缺陷）：运行申报面 observability 段 `source_face` 现值仍多枚指 `/facade/status`（过渡别名在岗期），与架构书「在岗·将退役」定性自洽；别名退役刀属运行面后续通道，不入本票射程。

## K-3 架构书 §〇 术语节面值与三裁白纸及代码现态对位 → **PASS**

三裁白纸现读＝`.collab/decisions/DECISIONS.md` D-20261215-ROUTEDOM（2026-12-15 21:28）三条逐一：

| 三裁白纸 | §〇 面值 | 代码/申报现态 | 对位 |
|---|---|---|---|
| ①facade 族接口全改 `/comfy/*` | 退役术语登记条＝现态面禁用仅许史面＋`/facade/status`→`/comfy/status` 兼容别名 | comfy_gateway.py 路由两腿并存（4083/4084）＝过渡窗自洽 | ✓ |
| ②`/v1/*`＝LLM 域专属＋LLM 后端单活律 | 「`/v1/*`＝LLM 域专属命名空间，且 LLM 类后端同时只允许一个存活实例（后端单活律）」 | 契约书 §二新增命名域入列律同文对位 | ✓ |
| ③ComfyUI 分段插件统一 `/comfy/*`＝`{插件别名}/*` 入列规范 | 「入列规范＝`{插件别名}/*`，每插件占自己的前缀、互不越界」 | 运行申报 `route_prefixes` 含 `/comfy` 单前缀 | ✓ |

核心名词四枚对位：
- **T/D/V**：`config.json` `guard_entries[].role`＝`D`/`T`/`V` 现值直证；看护书 role 枚举 `main/standby/dit/T/D/V/…` 同面；「语义在字段不从名字解析」与 `ledger_watchdog.py:414`（role 取字段值）不互斥 ✓
- **vport**：`collector_proxy.py:1120-1153`（vport＝listen 端口派生＝网关承载口身份键）、`gate_registry.py:75-94`（doors 段 vport+bind 形制＋「vport 与回环实例口可重合」白纸）＝与定义「虚拟口身份端口…与后端真实回环监听口分立」逐点对位 ✓
- **in_flight**：`collector_proxy.py:1144/1158`（`current_tasks.in_flight`）、闸决策行 `inflight_at_decision`（678/691，临界区内取值白纸 :639）＝与定义「临界区内核实的已转发未收口计数」「闸决策行读数即此量」对位 ✓
- **门/闸两义**：门＝`business_gate`/`route_prefixes`＋default-deny 门禁（gate_registry 族在岗）；闸＝数据面排队闸（`max_inflight` GATE_DEFAULTS :285＋`gate-events` 事件册 Recorder :2916）＋流程面真闸（SOP 治理面，代码零互斥） ✓

零互斥处：本判据检索范围内无 §〇 定义与码面冲突点。

## K-4 体例沿 D-20261216-DOCPROD → **PASS**（附登记观察）

白纸现读＝DECISIONS.md:950 D-20261216-DOCPROD「零过程语·零内部指针（票号/commit/行号/取证过程）」＋README 改动限第八节限定语一处。

逐本改动段直查：
- 架构书 §〇 新增 10 行：零票号、零 commit、零席位术语、零取证过程词；「在岗·将退役」＝状态面值非过程语 ✓
- 契约书改动行（24/34/61）：新入文字零过程语零指针；行 61 条文体干净 ✓
- 看护书改动行（role 枚举行）：干净 ✓
- README：改动＝行 258 单行（`git diff --numstat`＝1 增 1 删），落位第八节「日常运维」（§八 起 244 行／§九 起 268 行），改动内容＝排队闸句加限定语「LLM 域内（`/v1/*` 命名空间限 LLM 域）」＝**仅第八节限定语一处，产品叙事整体零触** ✓

登记观察（不构成判红）：契约书改动行 34 及所在示例块带存量 `rev-*` 修订标记与 `plugin_declaration.py :92` 类行号指针＝前轮存量体例债，非本票改动引入（diff 直证本票该行只滚示例面值）；本票要件白纸＝契约书「冲突级示例刀」非整节刷新，存量体例债候 ARCHREFRESH 通道（票面收口笔/勘正笔已候此面在册）。

## 改动范围纪律 → **PASS**

- 施工笔 21fb369 stat＝四本＋回执件（`.collab/returns/` 治理面合法产出），**CHANGELOG.md/MANIFEST.md 零触**（要件 5 兑现）。
- 区间 dfe0287..HEAD 全量 stat＝四本＋回执＋票面勘正笔＋新票 EXPVIZ（后两枚＝主理记账面，非施工面）＝四本以外代码/台账零改动 ✓
- 工作区现态＝仅 `.playwright-cli/` 未跟踪残留（非本票工件，登记不判）。

## 缺陷单

无（四判据零红）。

## 结论

K-1 PASS／K-2 PASS／K-3 PASS／K-4 PASS＋范围纪律 PASS＝盲审全绿，按票面勘正笔程序「全 PASS→按判词重闭」。候补面（非本票缺陷）：契约书存量 rev-*/行号体例债＋运行面 `/facade/status` 别名退役刀＋README ComfyUI 能力补载＝均候各自通道（ARCHREFRESH/A 切改窗/需求书转正）。

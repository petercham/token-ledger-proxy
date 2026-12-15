# TK-UNIGW-TERMDOC-20261216-1 · 完工回执 v1（架构席）

- 票面＝.collab/tickets/TK-UNIGW-TERMDOC-20261216-1-docs-terminology.md
- 施工窗＝接续窗（前席断链零改动落盘经主理核盘确认，本窗从头执行）
- 改动范围核盘＝git status 仅四本 M（README.md / docs/backend-plugin-contract.md / docs/unigw-architecture.md / docs/watch-guard-contract.md），CHANGELOG.md／MANIFEST.md 零触，其余文件零触。未 commit 未 push。

## 逐刀改动清单（文件×节×性质）

| 刀 | 文件 | 节/位置 | 性质 | 内容 |
|---|---|---|---|---|
| 1 | docs/unigw-architecture.md | 新增 §〇「术语与命名域（本仓术语真源）」（置于 §一 之前） | 增设 | 命名域两条（`/comfy/*`＝生成域·`{插件别名}/*` 统一入列规范；`/v1/*`＝LLM 域专属＋后端单活律）／退役术语登记（facade 及旧面值族＝现态面禁用仅许历史面；`GET /facade/status` 具名一次注明兼容别名·在岗·将退役）／核心名词四条（T/D/V 角色、vport、in_flight、门/闸两层语义） |
| 2 | docs/backend-plugin-contract.md | §一 申报示例 `route_prefixes` 行（L24） | 面值滚 | `["/v1/...", "..."]` → `["/comfy/...", "..."]`（注释对齐列位不变） |
| 2 | docs/backend-plugin-contract.md | §四 observability 段 `source_face` 示例（L34） | 面值滚 | `"/facade/status"` → `"/comfy/status"` |
| 2 | docs/backend-plugin-contract.md | §二 接口①首段后（L61） | 补律一句 | 命名域入列律＝生成类插件 route_prefixes 按 `{插件别名}/*` 入列生成命名空间；`/v1/*`＝LLM 域专属＋LLM 后端单活；生成类申报不得占用 |
| 3 | docs/watch-guard-contract.md | §字段表 `role` 行（L34） | 微改·面值滚 | 枚举示例 `main/standby/facade/dit/…` → `main/standby/dit/T/D/V/…`（facade 为现态面字段枚举值违退役裁面；T/D/V 与现册 role 运行面值对位） |
| 4 | README.md | 第八节 排队闸段（L258） | 加限定语 | 「只有对话请求」→「只有 LLM 域内（`/v1/*` 命名空间限 LLM 域）的对话请求」；其余排队闸枚举与产品叙事零动 |
| 5 | CHANGELOG.md / MANIFEST.md | — | 零触 | 按裁面「史节不改」 |

## grep 前后读数（四本现态面）

### facade
| 文件 | 改前命中 | 改后命中 | 改后命中位置性质 |
|---|---|---|---|
| docs/unigw-architecture.md | 0 | 1 | §〇 退役术语登记节具名处（定义性出现＝允许） |
| docs/backend-plugin-contract.md | 1（L34 source_face 示例） | 0 | — |
| docs/watch-guard-contract.md | 1（L34 role 枚举） | 0 | — |
| README.md | 0 | 0 | — |

### 契约示例区 route_prefixes 以 /v1/... 打头
- 改前＝1（contract L24）；改后＝0（四本＋README 全域 `route_prefixes.*"/v1` 零命中）。
- 契约内其余 `/v1` 字样＝版本号族 `backend-plugin/v1` 与 `v0/v1/v2` 滚更描述（非路由面值，不在刀域）。

## 面值对位核盘（验收②③依据·现读）

- 运行申报面（config.json 运行件现读）＝`plugin_id=comfy-split-gateway`、`route_prefixes=["/comfy","/facade/status"]`、`gate_kind=handler`——契约示例 `/comfy/...` 与主面值对等；`/facade/status` 运行残留＝兼容别名腿（代码真源＝插件路由注册主面 `/comfy/status`＋别名腿同 handler），架构书退役登记节已具名候退场。
- `/comfy/status`＝插件路由注册主面（代码路由表直证）；契约 source_face 示例对位 ✓。
- T/D/V＝config `guard_entries` role 运行面值（comfy-A=D／comfy-B=T／comfy-V6=V）在岗；`vport`／`in_flight`＝内核与插件码面真名在岗 ✓。
- LLM 后端单活律：现册 guard_services 含两 LLM 条目（main/standby 形制），落码 enforcement 不在本票射程（票面未收）＝挂 §〇 律文在册候后续通道。

## 候 ARCHREFRESH 残面清单（本票不收·如实登记）

1. 架构书 §六「施工路线」整节＝纯路线面（分刀×票链×收口登记指针），票面明定不收，另候排。
2. 架构书底账真源引用行/记账扩面行含历史刷新笔面值（blob 钉、行数、rev 序）——属刷新笔史面非术语面，候 ARCHREFRESH。
3. 「路由册 20→13」计数面值＝架构书现态面 grep 未寻得该字面落点（无「路由册」字面），＝无滚动对象或落点在史节，候 ARCHREFRESH 现场核。
4. README ComfyUI 能力补载＝候需求书转正后另刀（票面白纸）。

## 体例自查

- 新增/改动文本零过程语零内部指针（无票号、无 commit、无行号引用）；退役登记节具名 facade＝定义性出现（票面允许）。
- 敏感闸说明：四本及 DECISIONS.md 多次读取遭敏感检测拦回显＝按纪律换 grep/python 检索通道取面值，未重试绕过；写操作经 Edit 工具落盘并以 grep 核盘证实（改后读数如上）。

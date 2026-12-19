# TK-OPS-QRYLEDGER-20261219-1 — 查询族路由记账降档（打标过滤案·同账打标可对账筛除）（维护票·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-QRYLEDGER-20261219-1`
- 票名：查询族路由记账降档——内核记账腿 `_gate_account` 对查询族具名名册命中行打 `qf:1` 标记键（kind 行制零动）＋日报消费面单列计数随修＋候裁点两枚呈主理
- 票型：**维护票（施工票通道）**——记账行制加一枚正交标记键＋消费面最小随修；零新增对外 API 面、零对外报文字节面、非缺陷修复（数据卫生降档＝可对账筛除，不另册不截记）
- 档位判定：**微档（≤5 文件闭集）**——详见「档位实裁栏」
- ANCHOR＝`169619b`（`git rev-parse --short HEAD` 当轮现算）；`git status --porcelain`＝**空＝清洁窗**（当轮现跑）
- 起草席位／修票权席位：架构席（维护票→架构席修·修票权＝票类作者权沿册）
- 修订记录：**v1**（初稿；本票放行前零施工；票面 append-only）
- countersign 呈报值＝现算 sha256(`TK-OPS-QRYLEDGER-20261219-1`)[:16]＝**41cf25d42c8e8b7d**；族体 sha256(`TK-OPS-QRYLEDGER`)[:16]＝**898ad396243bc0cc**
- 编号五路自查（当轮现跑）＝`.collab/tickets/`＋`.collab/tickets/drafts/`／`.collab/` 全族 grep QRYLEDGER／`git grep QRYLEDGER`（链面）／`git log --all --grep=TK-OPS-QRYLEDGER`／`.collab/ledger/states.json` 键面／`MANIFEST.md`＋`CHANGELOG.md`／`docs/`＝**七路 grep 计数全部＝0＝票号可用**（读数行：tickets 0／drafts 0／git grep 0／git log 0／states.json 0／MANIFEST 0／CHANGELOG 0）。
- 投递前对账槽行＝不适用申明：本票面零引用 claim 登记表实例件内主张＝如实申报（沿 CACHEON／SENTCHECK／P5GATE／SETPATH／SAMEGATE-ON 先例形制）。
- 落位说明：主理指令＝`.collab/drafts/` 落盘＝沿本仓 drafts 先例；票面转正随票链滚 `.collab/tickets/`。

## 需求面值照誊（用户白纸·缘起在册）

1. **用户原话**（2026-12-19 七连问第 4 条）：「现在台账记录有问题，记录了很多根本不属于账单的接口请求记录！而且这些接口请求完全看不出来源，感觉就像是在探活的」。
2. **缘起确认**＝A 侧集成层 ≈1Hz 状态轮询（`/comfy/queue`·`/comfy/status`·`/comfy/ports` 等）当日淹真实账单事件：当日 requests 册现读（起草轮）＝查询族 ≈70,7xx 行 vs 业务族 ~31 行（prompt 22＋upload 9）；LLM 账单行 4,356 枚独立另族（见事实面②）。
3. **主理已对外承诺**＝「查询族记账降档」＋A 侧无需降频改轮询（已投递 issue #2 comment 7866218726 第四件口径）＝**A 侧零改动白纸**＝本票全部动作落 B 侧记账面与消费面。
4. **落裁面（主理采丙案＝打标过滤）**＝同账打标可对账筛除，**不另册不截记**；标记字段形制＝架构席现读行制后定（本票裁定＝`qf:1` 正交标记键，见裁定段①）；查询族路由名册＝具名单列可审计（见裁定段②）；下游消费面最小随修射程＝架构席现读后定（见事实面④＋裁定段③）。

## 档位实裁栏（微档判据现裁）

1. **声明闭集文件数＝4**（`gateway/collector_proxy.py` 记账腿打标＋`reporting/daily_report.py` 消费面单列计数随修＋`tests/selftest_qryledger.py` 新钉册一枚＋候裁 J-2 过关时 `gateway/switch_proxy.py` 静默窗判定腿随修＝不含票本体与工程师回执）——≤5 微档阈值命中（沿 SETPATH-DEF／SENTCHECK 微档案型）；
2. **零契约面／零状态机面／对外报文零变化**：`plugin_declaration.json` 零触＝parity P1 申报钉零滚；`gateway/plugins/comfy_split/**` 零触＝门面路由册零改（名册落内核记账侧＝见裁定段②）；对外 API 面（`/ledger-recent` payload 键面／capabilities／报文）零触＝`qf` 只入**台账数据面**不入任何响应体；`.collab/ledger/`／状态机零触；
3. **非行为扩张申明**：打标腿＝记账行加一枚常量键（查询族命中＝`qf:1`，其余行零加＝行键差集恰一）；`kind:"gate"` 判别键字节零动＝日报 `req`/`events` 分面构造性不破（事实面④现读直证）；回退＝换码回承诺态＝qf 键停发＝历史行不回改（append-only 史面沿册）＝零数据迁移。
   入档结论＝**微档**；错判即红条款未触发申明；攒批枚数账＝不适用（单票）。

## 通道判定登记

直修档不适用逐条核：①用户主张「记录了很多根本不属于账单的接口请求记录」＝现状记账行为按设计在场（GATEACCT kind 行制已验收）＝非被戳破缺陷＝非缺陷票；②零新增对外功能面；③需守卫册随修（新钉 selftest＋日报随修格）；④属数据卫生降档动作。四枚贴合方向＝**维护票走施工票通道**。未达判据转流程变更票重审（架构基线 §17 维护票词条口径）。

**轻量维护准入四判据逐条自证**：
1. 无 API 变更＝`/ledger-recent`／`/ledger-rejects`／ext.json／日报对外读取面响应体键面零动＝`qf` 只落 requests 册数据行；`daily_report.py` 改＝报告 markdown 体一行（`并发/事件` 行加括注）＝非 API；
2. 无数据迁移＝历史行豁免零回改（append-only＝打标只对落码后新行生效）；禁第二本账＝QA-GA-1 口径（零新 jsonl＝标记入现成账现行）；
3. 单域文件集＝内核记账腿＋日报消费腿＋（候裁）换码切换判定腿＝三腿全为 requests 册「写一次·读多处」同族面＋测试册＝记账-消费单域闭合；
4. 可逆回滚＝回退＝collector_proxy 打标腿换码回承诺态（LF 态 blob sha 回 ANCHOR `169619b` 现值）＝qf 键停发＝消费面随修格对无 qf 数据天然兼容（过滤谓词 `r.get("qf")` 缺位＝假）＝回退零连锁。

（灰度判据读取＝票内声明字段＝§④本体，不现场裁量；decision-pack 装配核对面沿册。）

## 事实面（当轮逐项现读·禁抄旧数·行号级）

**① 记账腿行制现读**＝`gateway/collector_proxy.py:1889-1935` `_gate_account()`（TK-UNIGW-GATEACCT-20261215-1 单点写包装）：门命中收口经 `self.recorder.write({...})` 写一行，行键现读＝**12 键闭集** `ts,src,method,route,fp,ip,plugin_id,gate_kind,status,gen_ms,kind("gate"),seq`（首行直证：`data/requests-2026-12-19.jsonl` 首行＝`{"ts":"2026-12-19 00:00:00","src":"proxy","method":"GET","route":"/comfy/queue","fp":"2818a2b4","ip":"192.168.31.230","plugin_id":"comfy-split-gateway","gate_kind":"handler","status":200,"gen_ms":16,"kind":"gate","seq":194240}`）。`route`＝path 原值不含 query（票面注释 :1895 具名）。LLM 账单行另族行制（无 route/kind＝`ts,src,model,key,fp,ip,prompt,cached,gen,gen_ms,new_prompt,decode_tok_s,seq`＝写腿 :2574 `self.recorder.write(rec)`）。写腿共写点现读＝`recorder.write` 两处（:1923 门账/:2574 LLM 账）＋`reject_rec.write`（401 另册 rejects）＋`gate_rec.write`（闸事件另册 gate-events）＝requests 册唯一写出口＝Recorder（:587-606＝seq 补号腿在 write 内注入）。

**② 当日路由族分布现值**（起草轮现算 `data/requests-2026-12-19.jsonl`＝75,152 行 wc 值；解析计数与行数差数枚＝畸形行跳过不 500 沿 `_ledger_page` 现制语义如实登）：

| route | 行数 | kind 面 |
|---|---|---|
| /comfy/queue | 30,002 | gate |
| /comfy/status | 25,093 | gate |
| /comfy/ports | 11,001 | gate |
| /comfy/history | 4,417 | gate |
| /comfy/system_stats | 124 | gate |
| /comfy/object_info | 124 | gate |
| /comfy/prompt | 22 | gate |
| /comfy/upload/image | 9 | gate |
| /comfy/history/{pid}（五枚具名＋deadbeef 夹具一枚） | 11 | gate |
| /comfy/view | 1 | gate |
| （无 route 键＝LLM 账单行） | 4,356 | — |

查询族小计 ≈70,761＝当日 requests 册绝对多数；业务族（comfy 面）＝prompt 22＋upload 9＝31 行。如实注：主理面值（queue 29,054／status 24,646／history 4,279／prompt 21／upload 9）＝开票窗早前时点值＝账册持续增长＝**本票现值现钉以本表为准**；LLM 行 4,356 独立于「业务族 ~30」口径（用户痛点＝comfy 查询族淹 comfy 业务族＋台账视图面）。

**③ 门面路由注册面现读**＝`gateway/plugins/comfy_split/comfy_gateway.py:6425-6489` `_build_app()` 路由册：GET 查询面＝`/comfy/history`·`/comfy/history/{pid}`·`/comfy/queue`·`/comfy/view`·`/comfy/object_info`·`/comfy/system_stats`·`/comfy/status`·`/facade/status`（过渡别名·同 handler）·`/comfy/ports`·`/comfy/ws`；POST 提交/控制面＝`/comfy/prompt`·`/comfy/generate`·`/comfy/upload/image`·`/comfy/free`·`/comfy/interrupt`·`/comfy/admin/split-switch`·`/comfy/admin`·metering（env 闸）。申报件 `plugin_declaration.json:7` `route_prefixes=["/comfy","/facade/status"]`＝门按前缀剥＝记账 route 落内核 `_gate_account` 调用侧（内核持有 route 原值＝名册可落内核侧零插件触）。`/comfy/ws`＝101 upgrade 臂零记（:1920 白纸现制）＝不入名册亦无行可打。

**④ 消费面现读口径结论（一行）**：`reporting/daily_report.py:141-142` 与 `reporting/html_report.py:60` **已按 kind 键把 gate 行分入 events 面**（`req=[r for r in rows if not r.get("kind")]`）＝**日报/token 统计的 req 账单面现值零污染**（12-18 日报直证：`请求数 3,024`＝LLM 面＋`并发/事件 | gate 98,728 次`＝查询族量在 events 行聚合不可分辨）；污染痛点实际落三处＝(a) WebUI 台账视图腿 `GET /ledger-recent`（`_ledger_page` :1283-1417＝现制只滤 `auth_reject` 不滤 gate 行＝6.9 万查询行翻页淹 30 行业务行＝用户「看不出来源」直感处）；(b) 日报 events 聚合行 gate 量不可分查询/业务；(c) `gateway/switch_proxy.py:176-210` `ledger_recent()` 静默窗判定腿＝取尾段最新非 reject 行 ts＝查询族 1Hz 写入恒判 BUSY（与 DEC-HOST-20261209-PROBE-IP-ALLOW 当年 auth_reject 淹静默窗同形病灶＝该腿已有「拒行≠完成请求」先例注释）。`monitor/monitor.js` 台账视图＝`/ledger-recent` 消费腿＝同 (a) 面；monitor gate 卡＝/ext.json gate 段＝另一数据源零触。

**⑤ 记账面边界如实登（本票零触腿白纸）**：前置门透传落穿行**零记账**（今日 A 侧裸 `/view` 404 探针零行直证＝票面缘起所载）＋401 拒行走 rejects 另册＋/ws 101 零记＋`/ledger-recent` 等内核自答面零记＝本票打标腿只及 `_gate_account` 已产行＝上述零记面**零触零扩**。

## 裁定段（架构席裁·候裁点另列）

**① 打标形制＝行键闭集扩一枚正交标记键 `qf`（值恒 `1`·仅查询族命中行携带）**——选型理由（对丙案「同账打标可对账筛除」兑现）：
- **不选 kind 扩值**（如 `kind:"gate_qf"`）＝kind 是既有分面判别键，消费面谓词 `not r.get("kind")`／`r.get("kind")`＋events 聚合按 kind 计次（daily_report :200-204）＝kind 扩值改既有分面语义＝波及面大于打标本身；
- `qf` 正交键＝非查询族行**零加键**（行键差集恰一）＝老消费者逐字节兼容；对账口径一行可判＝**账单面＝requests 册中 `qf` 键缺位行**；查询族量＝`qf==1` 行；
- 可回退＝换码回承诺态即停发；历史行豁免＝不回改不打标（append-only 史面沿册＝U6 同律）；
- 落点＝`_gate_account` 收口 `recorder.write` 载荷字典内单点条件加键（单点记账律 :1892 沿用＝禁两腿各写）；名册匹配谓词＝route 精确命中 ∪ `"/comfy/history/"` 前缀命中（`{pid}` 段＝path 原值机械判）。
- **开关形制判定（J-2 前置说明）**：不采附挂节开关、无开关随码——打标＝记账行加常量键＝零判定语义分支（非互斥闸案型），回退通道＝换码回滚沿册；沿 SETPATH-DEF 归因腿无开关先例＝开开关反增申报面与形状闸波及＝YAGNI。

**② 查询族路由名册（具名单列·可审计·改册走另票）**——名册＝内核侧模块级具名冻结集（落 `collector_proxy.py` 记账腿近旁＝现读消费面同源可见）：

```
/comfy/queue
/comfy/status
/comfy/ports
/comfy/history          （精确）
/comfy/history/         （前缀腿＝覆盖 /comfy/history/{pid}）
/comfy/view
/comfy/object_info
/comfy/system_stats
/facade/status          （过渡别名＝与 /comfy/status 同 handler 同族；A 切改窗退役刀退场时随另票清算）
```

业务族对照（**零打标**）＝`/comfy/prompt`·`/comfy/generate`·`/comfy/upload/image`·`/comfy/free`·`/comfy/interrupt`·`/comfy/admin`·`/comfy/admin/split-switch`·metering·LLM 面（无 route 行制）。名册外新路由默认不标＝打标射程只随名册显式扩张。

**③ 消费面最小随修射程（现读④结论驱动）**：
- 随修-1（在册）＝`reporting/daily_report.py` events 聚合行加单列计数：`并发/事件 | gate N 次（其中查询族 qf M 次）`＝`M=count(e.get("qf") for e in events)` 一行腿＝账单 req 面零触；
- 随修-2（候裁 J-2）＝`gateway/switch_proxy.py ledger_recent()` 尾扫腿加 qf 跳过（谓词 `not row.get("auth_reject") and not row.get("qf")`＝沿该腿 auth_reject 跳过先例逐字对位＝静默窗判定不再被 A 侧合规轮询恒钉 BUSY）；
- **WebUI `/ledger-recent` 视图面＝零随修**（如实定夺申明：审计面保持全量＝qf 行仍可见可翻页＝「可对账筛除」的筛＝数据面标记＋下游谓词，不在视图层做默认隐藏＝视图默认态零变＝若主理要默认隐藏臂另笔另票）；html_report.py 零触（req 分面现制已隔离 gate 行）。

**④ 灰度判据（票内声明字段·具名）**：
- 装载形制＝**无开关随码·换码装载候现效**——记账腿在 `collector_proxy.py` 内核码面＝本票落盘＋施工随码＝**现网不重启＝现效候换码窗**（沿册＝换码名册滚更随登：载荷笔入在场名册＝下次换码装载生效）；
- 判据 Q-1＝换码装载后新产查询族行（名册命中）抽检 100% 携 `"qf":1`；判据 Q-2＝新产业务族/LLM/拒行/闸事件行 `qf` 键零出现；判据 Q-3＝requests 日册文件名集与 Recorder 写出口零增（禁第二本账 QA-GA-1）；判据 Q-4＝日报 `请求数` 行对换码前后同窗对拍零差（req 面构造性不破直证）。

## F 系验收格（机械可判·新钉册 `tests/selftest_qryledger.py`）

- **F-1 标记行字段断言**：夹具喂门账腿（沿 GATEACCT 夹具形制）GET `/comfy/queue` → 行含 `qf==1`＋行键闭集＝12 键现值 ∪ `{qf}` 恰一差＋`kind=="gate"` 字节不变；
- **F-2 查询族名册命中打标全中**：名册九枚逐枚喂（含 `/comfy/history/{pid}` 前缀腿与 `/facade/status`）→ 全中 `qf:1`；
- **F-3 业务族零误标**：`/comfy/prompt`·`/comfy/generate`·`/comfy/upload/image`·`/comfy/free`·`/comfy/interrupt`·`/comfy/admin/split-switch`＋名册外任意具名 route 喂 → `qf` 键零出现；LLM 行制（无 route）夹具 → 零出现；
- **F-4 日报消费差分**：合成账（gate qf 行＋gate 非 qf 行＋LLM 行）喂 `daily_report.build_report` → `请求数`＝LLM 行数（过滤前后账单数对拍＝kind 分面零差）＋events 行含查询族计数＝qf 行数；
- **F-5 现成账一行制不破**：日册内 qf 行与 gate 行同册同 Recorder 出口＋无新 jsonl 文件名产生（QA-GA-1 禁第二本账口径断言）＋历史行（无 qf）读取路径零异常（谓词缺位＝假）；
- **F-6 守卫邻面回归**：selftest_proxy（记账/GATEACCT 现格）＋selftest_daily_report＋selftest_watch_guard_contract＋switch_proxy 相关现格全绿；parity P1 申报钉零滚自证（`plugin_declaration.json` blob sha 对 `447421e461b93578e62c7bc5cd175762f70e8edb` 不动＝P0 名册现读直证不含 collector_proxy＝:57 「零命中内核名册」条款）。

## G 系硬门

- **G-0 零现网重启**：记账腿改动＝换码装载候现效沿册＝本票只落盘不现效；现网在位进程零触（装载时点由换码窗裁定＝部署动作硬门沿册＝装配·覆盖缓存独立票另出）；
- **G-1 写域外零触**：`gateway/plugins/comfy_split/**`（门面路由册＋申报件）／`config.json`／`data/**`（历史账册零回改零新册）／`monitor/**`／`reporting/html_report.py` 零动；
- **G-2 换码名册滚更随登**：载荷笔入门面在场名册（下次换码装载即效）＝施工回执随登装载等待态一行；
- **G-3 禁第二本账**：qf 打标零新文件零另册（不另册白纸＝丙案兑现）。

## 租约段（bespoke·呈架构签注实例化）

- 写域（点名闭集）：`gateway/collector_proxy.py`（记账腿打标＋名册冻结集）／`reporting/daily_report.py`（events 行单列计数随修）／`tests/selftest_qryledger.py`（新钉）／〔J-2 过关时〕`gateway/switch_proxy.py`（静默窗 qf 跳过腿）＋tests 随修邻格（`tests/` 共写走 C1）；
- deny（点名）：`gateway/plugins/comfy_split/**`／`config.json`／`data/**`／`monitor/**`／`reporting/html_report.py`／`reporting/start-daily-report.bat`／`.collab/ledger/**`（状态变更经脚本沿册）／`.archive/**`／`docs/**`；
- 租约段经架构签注由 B2 实例化（租约签注唯一生产权＝G2 面沿册）；
- 灰度判据＝票内 §裁定段④ Q-1..Q-4 声明字段（decision-pack 无声明拒出＝G4 面沿册）。

## 候裁点（单列呈裁·起草席不自拍）

- **J-1（history 归族）**＝`/comfy/history` 双面性：A 侧 4,417 行既当状态轮询又可能作账单辅助（结果取回腿）；`/comfy/history/{pid}` 当日 11 行（pid 具名取回＝账单辅助候选）。起草席建议（仅供参考）＝**按现状归查询族**（前缀腿并入 {pid}；行数微不可对账；终态可见性已由 VISQUERY 补 `/comfy/status` 面）——若主理裁 {pid} 腿归业务族＝名册前缀腿收窄一行＝F-2/F-3 夹具随裁滚；
- **J-2（switch_proxy 静默窗随修是否在射程）**＝`ledger_recent()` 恒 BUSY 病灶属实（现读④(c)）＝但该腿属换码切换判定面＝主理裁是否纳入本票随修-2 或另笔另票；纳入＝写域加一枚（闭集仍 ≤5＝档位不变）。

## 完工回报面（起草席本轮）

票面路径＝`.collab/drafts/TK-OPS-QRYLEDGER-20261219-1-draft-v1.md`；档位＝维护票微档（施工票通道）；候裁点＝2（J-1 history 归族／J-2 switch_proxy 随修射程）；消费面消费口径结论一行＝daily_report／html_report 已按 kind 把 gate 行隔离出 token 账单面（req 面现值零污染），淹没问题实际在 `/ledger-recent` 台账视图（审计面保持全量零随修）＋日报 events 聚合行（单列计数随修）＋switch_proxy 静默窗判定腿（候裁 J-2）。

## 主理落裁段（J-1/J-2 双双落裁·L1 自决知情随登·append-only）

- **J-1 裁＝采起草席建议**＝`/comfy/history` 与 `/comfy/history/{pid}` 前缀腿**皆归查询族**＝名册九枚现形制零收窄；理由＝{pid} 腿当日仅 11 行微不可对账＋终态可见性 VISQUERY 已补＝账单辅助假设无账面支撑（今日 11 行 vs 业务族 31 行同量级＝即便归业务族对账结论不变）＝F-2/F-3 夹具按现名册落。
- **J-2 裁＝纳入射程**＝随修-2（`switch_proxy.ledger_recent()` qf 跳过腿）**入本票写域**＝理由＝该腿恒 BUSY 病灶与当年 auth_reject 淹静默窗同形＝同域同族＝另票碎片化违 YAGNI＝闭集四枚仍 ≤5 档位不变；F 系随修格随登（该腿谓词逐字对位 auth_reject 先例）。
- 落裁后写域闭集定版＝`gateway/collector_proxy.py`＋`reporting/daily_report.py`＋`gateway/switch_proxy.py`＋`tests/selftest_qryledger.py`（＋tests 邻格随修走 C1 沿宣）。

（主理落裁·完＝票面定版候转正）

# OPS-1208-LEDGERALL — WebUI「全部」读数源改网关台账＋分页（维护票）

- 票型：维护票（载体＝施工票通道；无对外 API 变更——新增只读端点属监控面扩展）
- 依据：DEC-HOST-20261208-LEDGERALL（在册）＋ .scratch/intake-20261208-ledgerall.txt（INTK-0082 原件）
- 前置裁：DEC-HOST-20261208-NAS-CONTRACT-FROZEN（NAS/引擎契约零触碰）；DEC-HOST-20261208-DEPLOY-QA-GATE（换窗前 QA 验收，归主理排，不在本票写域）

## ① 案情与根因（主理已定位，工程席现读复核）
- monitor/monitor.js:733-776 renderRequests：数据源只有引擎 /metrics 的 `requests`（环形缓冲容量 12，实测无 `requests_kept` 字段→kept=12）；「全部（12）」展开＝空操作。
- 网关台账 `data/requests-YYYY-MM-DD.jsonl` 已有全量（今日 3000+ 行），字段含 time/key（人名标签）/fp/prompt/gen/route/error/fit/auth_reject 等；WebUI 从未消费。

## ② 施工规格
- S-1 网关新增只读端点 `GET /ledger-recent?limit=N&before=<ts或行锚>`（路径名可微调，须含 "ledger"）：读**当日**台账 JSONL 尾部，倒序返回 ≤N 条 JSON（含总数）；N 上限＝500（缺省 100）；实现须尾部有界读取（`seek` 到文件尾回溯读块），**禁止整文件读入内存**。
- S-2 鉴权：该路径不入白名单＝自动走 default-deny 需 key（确认现有闸分流天然覆盖新路径，勿加例外）。
- S-3 前端「全部」按钮语义改＝切读数源：默认视图＝引擎 12 条（现态零变化）；点「全部」＝调 /ledger-recent 拉第一页渲染，行字段映射到现表列（无值的列显示 –，可加 key/人名与 route 列）；按钮文案改「台账（第 1 页 · 共 M 条）」形态，滚动到底或再点＝加载下一页（游标＝before）；页大小缺省 100。
- S-4 台账拒绝行（auth_reject）与 401 行在台账视图中标注但不隐藏。
- S-5 版本位 GATEWAY_VERSION rev17q→rev17r；CHANGELOG/MANIFEST 同步。

## ③ 验收（机械）
- ③-1 新端点免 key＝401 字节对等；带 key＝200；limit>500 钳到 500。
- ③-2 分页正确性：构造含 N 条当日台账，页 1/页 2 内容不重叠、不丢条、倒序单调。
- ③-3 有界读取锁：超大台账文件（数 MB）下端点响应时间正常（测试构造验证不整读）。
- ③-4 引擎 /metrics 视图与默认「只看最近」行为零变化（现锁不恶化）。
- ③-5 主套 selftest_proxy 全绿（新锁只增不减）；gateway_status 不新增恶化（基线 15/18）。
- ③-6 真机 WebUI 目检件：展开「全部」可见 >12 条台账行且带人名标签（截图落 .collab/evidence/）。

## 租约
path_globs＝gateway/collector_proxy.py、monitor/**、tests/**、CHANGELOG.md、MANIFEST.md。此外面禁写。

完工＝机械验收③-1..5 全中＋③-6 取证＋commit（不 push）＋回执主理。换窗（重启 8080）归主理且在 QA 闸后。

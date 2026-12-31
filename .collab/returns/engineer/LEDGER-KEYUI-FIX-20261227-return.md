# LEDGER-KEYUI-FIX 回流件（完成）

结论：双旗标修复已完成——台账/拒绝 401 的输入行不再被引擎节拍（fetchMetrics 成功分支）盖回 hidden；保存 key 后按当前视图自动重拉。写域仅 `monitor/monitor.js`，未提交、未动 HTML/后端、未做进程操作。本件不含任何明文 key。

## 施工内容（5 处改动，git diff 逐行见下）

1. 新增 `let ledgerNeedKey = false;`（原 :100 后），与 `metricsNeedKey` 并列，显隐归属双旗标。
2. `keyInput.onchange`（原 :119-122）：`saveKey()` 后复位两旗标，再 `keyUi(true, ...)` 保持原文案，随后按当前视图自动重拉——`reqShowAll && rejView` → `fetchRejectsPage(null)`；`reqShowAll` → `fetchLedgerPage(null)`；否则 `fetchMetrics()`。视图状态变量现读核对：`reqShowAll` 声明于 :1035、`rejView` 于 :1041，均在同一 IIFE 内，回调触发时已初始化。重拉挂在 `onchange`（失焦/回车提交点）而非 `oninput` 逐键触发，避免节流/竞态；`ledgerLoading` 守卫对台账/拒绝页亦在。
3. `fetchRejectsPage` 401 分支（原 :1187）：`metricsNeedKey = true` → `ledgerNeedKey = true`。
4. `fetchLedgerPage` 401 分支（原 :1222）：`metricsNeedKey = true` → `ledgerNeedKey = true`。
5. `fetchMetrics` 成功分支（原 :1364-1365）：只清 `metricsNeedKey`，显隐改双旗标重算 `keyUi(metricsNeedKey || ledgerNeedKey, ledgerNeedKey ? "网关需要 API key（与引擎同一把）" : "")`——台账旗标为真时不只不隐藏，还保留原 401 文案。`fetchMetrics` 401 分支（:1366-1367）仍只置 `metricsNeedKey`。

零行为面白纸核对：`keyUi` 函数体未动（diff 中仅新增旗标声明在其上方）；`monitor.html` 未动；`localStorage["strata.apikey"]` JSON 读写未动；401 文案三处原文未动；`metricsNeedKey` 状态行文案逻辑（:1483）未动（现语义收窄为仅引擎 401 时提示，原台账 401 误置 metricsNeedKey 的副作用一并消除）。

## 自验证据

### ① 语法检查
```
$ node --check monitor/monitor.js && echo "NODE_CHECK_OK"
NODE_CHECK_OK
```

### ② 双旗标重算在位，fetchMetrics 成功分支不再无条件隐藏
`grep -n "keyUi(\|metricsNeedKey\|ledgerNeedKey"` 全文件（节选关键行）：
```
101:  let ledgerNeedKey = false;   // 台账/拒绝 401 专属旗标：引擎节拍（fetchMetrics 成功）不得清它
123:      metricsNeedKey = false;
124:      ledgerNeedKey = false;
1194:        ... ledgerNeedKey = true; keyUi(true, "网关需要 API key（与引擎同一把）");
1229:        ... ledgerNeedKey = true; keyUi(true, "网关需要 API key（与引擎同一把）");
1366:        metricsNeedKey = true;
1367:        keyUi(true, apiKey ? "key 不被引擎接受（401/403），请核对" : "引擎需要 API key 才能读 /metrics");
1371:      metricsNeedKey = false;
1372:      keyUi(metricsNeedKey || ledgerNeedKey, ledgerNeedKey ? "网关需要 API key（与引擎同一把）" : "");
1483:      else if (metricsNeedKey) { ... }
```
原 `keyUi(false, "")`（旧 :1365）全文件已无命中；`keyUi(` 全部调用点逐一核对：:125（保存）、:1194、:1229（台账/拒绝 401）、:1367（metrics 401）、:1372（成功分支双旗标重算）——无遗漏的无条件隐藏点。

### ③ saveKey 后按当前视图重拉在位
```
127:      if (reqShowAll) { if (rejView) fetchRejectsPage(null); else fetchLedgerPage(null); }
128:      else fetchMetrics();
```

### ④ 写域仅 monitor/monitor.js
```
$ git diff --stat
 monitor/monitor.js | 13 ++++++++++---
 1 file changed, 10 insertions(+), 3 deletions(-)
$ git status --short（跟踪文件改动仅） M monitor/monitor.js
```
`git status` 中其余均为其他席位未跟踪件（.collab/*、eval/），非本票写入；本票未做任何提交。

### ⑤ 逻辑推演表
| 场景 | 旗标变化 | 输入行结果 |
|---|---|---|
| 台账 401 | ledgerNeedKey=true，keyUi(true) | 显（原台账文案） |
| 随后引擎节拍 fetchMetrics 成功 | metricsNeedKey=false（清），ledgerNeedKey 保持 true → keyUi(true, 台账文案) | **仍显**（旧缺陷：被 keyUi(false) 盖回） |
| 保存 key（台账视图） | 两旗标复位，keyUi(true, 已保存)，重拉 fetchLedgerPage(null) | 显待重拉；成功后两旗标皆假，下拍 keyUi(false) → 隐 |
| 保存 key（拒绝视图） | 同上，重拉 fetchRejectsPage(null) | 同上 |
| 保存 key（默认引擎视图） | 同上，重拉 fetchMetrics() | 同上 |
| metrics 401 | metricsNeedKey=true，keyUi(true, 引擎文案) | 显 |
| 两旗标皆清 + fetchMetrics 成功 | keyUi(false, "") | 隐（无任何需 key 时仍隐藏，基线不变） |

## 边界声明
- 未改 `monitor.html`、未改网关/后端任何文件、未做进程操作、未提交。
- 未对运行态做浏览器实测（本票禁进程操作）；验收依赖静态核查与逻辑推演，QA 席可按调查件时序在浏览器复现验证。
- `metricsNeedKey` 收窄为引擎专属后，台账 401 不再触发状态行"引擎指标需要 API key"提示——属旗标归属纠正的必然伴随，非文案改动。

施工席：ledger-keyui-fix（工程师席）
日期：2026-12-27

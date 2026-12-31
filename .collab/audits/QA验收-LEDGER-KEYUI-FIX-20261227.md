# QA 独立验收：LEDGER-KEYUI-FIX（双旗标修复）

结论首行：**通过可部署**

验收席：ledger-keyui-verify（QA 席）
日期：2026-12-27
被验施工：`monitor/monitor.js` 双旗标修复
施工回流件：`.collab/returns/engineer/LEDGER-KEYUI-FIX-20261227-return.md`
调查定谳件：`.collab/evidence/LEDGER-KEYUI-MISSING-INVEST-20261227.md`
验收方法：零改代码、零进程操作、零提交。全部判据以现读 diff / grep / 独立 `node --check` / 纸面时序走查为准；未做浏览器实测（本票禁进程操作，验收范围为静态核查＋时序推演）。本件不含任何明文 key。

## 一、写域与 diff 逐 hunk 核对（判据 1）

`git diff --stat` 现读：

```
 monitor/monitor.js | 13 ++++++++++---
 1 file changed, 10 insertions(+), 3 deletions(-)
```

`git status --short` 跟踪文件改动仅 `M monitor/monitor.js`；其余均为其他席位未跟踪件，非本票写入。写域单一，符合施工回流件声明。

`git diff monitor/monitor.js` 全文 5 个 hunk 逐一核对：

| hunk | 内容 | 核对结论 |
|---|---|---|
| @@ -98（:101 新增） | `let ledgerNeedKey = false;` 紧随 `metricsNeedKey` 声明 | 仅新增声明，无其他面触动 ✓ |
| @@ -118（:120-129 onchange） | `saveKey()` 后复位两旗标 → `keyUi(true, 原文案)` → 按视图重拉 | 增补行，`keyUi(true, ...)` 语句本体、保存文案原文未动 ✓ |
| @@ -1184（:1194 fetchRejectsPage 401） | `metricsNeedKey = true` → `ledgerNeedKey = true`；`ledgerErr` 与 `keyUi(true, "网关需要 API key（与引擎同一把）")` 原文未动 | 仅旗标归属改动 ✓ |
| @@ -1219（:1229 fetchLedgerPage 401） | 同上归属改动 | 仅旗标归属改动 ✓ |
| @@ -1362（:1371-1372 fetchMetrics 成功分支） | `metricsNeedKey = false` 保留；`keyUi(false, "")` → `keyUi(metricsNeedKey \|\| ledgerNeedKey, ledgerNeedKey ? "网关需要 API key（与引擎同一把）" : "")` | 无条件隐藏消除，双旗标重算 ✓ |

零行为面白纸核对（现读确认）：

- `keyUi` 函数体（现 :102-112）diff 未触及，与调查件引用的 :101-111 函数体逐行一致（仅 `hidden` 切换、未聚焦时回填 `apiKey`、写 note 文案）。
- `monitor.html` 未在 diff 内（DOM 未动）。
- JSON 存取形制未动：:99 读取 `JSON.parse(v)`、:117 写入 `JSON.stringify(apiKey)`，读写成对。
- 401 文案三处原文未动：:1194、:1229、:1367 均保留原字符串（fetchMetrics 401 分支 :1366-1367 本身不在 diff 内）。
- :1483 状态行文案判定 `else if (metricsNeedKey)` 未在 diff 内（见第六节）。

## 二、keyUi 调用点与旗标引用全量核对（判据 2）

独立 `grep -n "keyUi(\|metricsNeedKey\|ledgerNeedKey"` 全文件命中，`keyUi(` 调用点共 **5 处**，与施工回流件及调查件基线对齐：

| 现行号 | 位置 | 归属核对 |
|---|---|---|
| :125 | `keyInput.onchange` | 保存时 `keyUi(true, ...)`（既有行为保留）✓ |
| :1194 | `fetchRejectsPage` 401/403 | 只置 `ledgerNeedKey = true`（不再置 metrics）✓ |
| :1229 | `fetchLedgerPage` 401/403 | 只置 `ledgerNeedKey = true` ✓ |
| :1367 | `fetchMetrics` 401/403 | 只置 `metricsNeedKey = true`（既有）✓ |
| :1372 | `fetchMetrics` 成功分支 | 双旗标重算 `keyUi(metricsNeedKey \|\| ledgerNeedKey, ...)` ✓ |

残留扫描：`grep -n 'keyUi(false'` 全文件**无命中**——原无条件隐藏点已消除，无任何 `keyUi(false, ...)` 残留（连重算式内部也不含字面 `keyUi(false`，显隐完全由双旗标求值决定）。

旗标写入点全量：`ledgerNeedKey` 仅在 :101 声明、:124 复位、:1194/:1229 置真——无其他写入；`metricsNeedKey` 仅在 :100 声明、:123 复位、:1366 置真、:1371 清除——无其他写入。台账/拒绝 401 只写台账旗标、引擎 401 只写引擎旗标，归属闭合。

## 三、保存重拉三路分流核对（判据 3）

现读定义：

- `reqShowAll`（:1042）：`let reqShowAll = false; // false = engine view, true = ledger view`；`enterLedgerView`（:1250）置 `true` 并置 `rejView = false`；`exitLedgerView`（:1257）置 `false`。语义：是否处于台账类视图（台账＋拒绝）。
- `rejView`（:1048）：`let rejView = false, ... // INTK-0001: /ledger-rejects view`；`enterRejectView`（:1213）置 `true`；`enterLedgerView`/`exitLedgerView` 置 `false`。语义：当前台账类视图是否为拒绝面。

`onchange` 分流（:127-128）：

```js
if (reqShowAll) { if (rejView) fetchRejectsPage(null); else fetchLedgerPage(null); }
else fetchMetrics();
```

- 台账类视图且拒绝面 → `fetchRejectsPage(null)` ✓
- 台账类视图且台账面（`rejView === false`）→ `fetchLedgerPage(null)` ✓
- 默认引擎视图（`reqShowAll === false`）→ `fetchMetrics()` ✓

三路无颠倒。既有按钮/翻页分流（:1270、:1295）同款 `rejView` 判定佐证语义一致。

挂点核对：重拉挂在 `keyInput.onchange`（:120），逐键保存仍在 `oninput = saveKey`（:119）——重拉不在逐键触发，避免节流/竞态。`fetchRejectsPage` / `fetchLedgerPage` 首行均有 `ledgerLoading` 守卫（:1184、:1219），重拉与在飞请求互斥。

参数兼容：`fetchRejectsPage(before)` / `fetchLedgerPage(before)` 签名均为单参游标，`before == null` 时拼纯 `?limit=`（:1191、:1226）——传 `null` 即第一页，`enterLedgerView`（:1254）/`enterRejectView`（:1216）既有调用同为 `null`；`fetchMetrics()` 无参既有调用同形。复位顺序：`saveKey()` → 两旗标复位（:123-124）→ `keyUi(true, ...)` → 重拉；复位在重拉之前，401 重置仍可重新置位，无覆盖回写风险。

注：注释行 :126 标注声明行号 `:1035/:1041`，现行实际为 :1042/:1048（差 7 行，系既有代码行号漂移），注释仅为指针、运行时不引用该行号，不构成缺陷；回调触发时 `let` 变量已执行初始化（脚本顶层顺序执行，监听为事件回调），无 TDZ 风险。

## 四、语法检查（判据 4）

独立复跑：

```
$ node --check monitor/monitor.js && echo NODE_CHECK_OK
NODE_CHECK_OK
```

node 可用（v24.14.0），语法通过。

## 五、时序推演复核（判据 5，纸面走查）

逐条以现读代码走查：

① 台账 401 → 引擎节拍成功：`fetchLedgerPage` 401 置 `ledgerNeedKey = true` 并 `keyUi(true, 台账文案)` → 行显；随后 `tick` 触发 `fetchMetrics` 成功 → :1371 只清 `metricsNeedKey` → :1372 重算 `keyUi(false || true, 台账文案)` → 行**仍显**，且文案保留台账 401 文案。旧缺陷（`keyUi(false, "")` 盖回）已消除。✓

② 保存 key（台账视图）→ 复位 → 重拉 → 成功后行隐：`onchange` 复位两旗标 → `keyUi(true, "已保存…")` → `fetchLedgerPage(null)`；若新 key 被网关接受（非 401），`fetchLedgerPage` 不写任何旗标（成功路径无 `keyUi` 调用）；下一引擎节拍 `fetchMetrics` 成功 → 双旗标皆假 → `keyUi(false, "")` → 行隐。中间态：台账拉取成功但引擎节拍未至时行仍显（`keyUi(true)` 自保存起），属保守可见、无误隐；若重拉仍 401 则 :1229 重新置 `ledgerNeedKey` 并唤起行。✓

③ metrics 401 → 行显：:1366 置 `metricsNeedKey = true`，:1367 `keyUi(true, 引擎文案)`，行显；此后 fetchMetrics 成功才清（:1371）并按双旗标重算。✓

④ 两旗标皆清 → 行隐：`fetchMetrics` 成功时 `metricsNeedKey = false` 且 `ledgerNeedKey === false` → `keyUi(false, "")`。基线行为不变（无任何需 key 时仍隐藏）。✓

补充走查（拒绝视图 401 → 引擎节拍）：同 ①，`fetchRejectsPage` 置 `ledgerNeedKey`，引擎节拍重算保显。✓

## 六、伴随影响核对：状态行文案归属（判据 6）

现读 :1483：`else if (metricsNeedKey) { st.textContent = "引擎指标需要 API key（顶部输入框填入即可）；硬件卡正常"; ... }`。该行不在 diff 内，判定仍只看 `metricsNeedKey`。修复前台账/拒绝 401 误置 `metricsNeedKey`，会连带点亮这条"引擎指标需要 API key"状态行；修复后台账 401 只置 `ledgerNeedKey`，状态行不再误报——系旗标归属纠正的必然伴随，文案字符串与判定结构均未改。核对通过。

## 七、部署前残留项

无必补项。以下为非阻断观察（不影响部署）：

- 注释 :126 的声明行号指针（`:1035/:1041`）与现行 `:1042/:1048` 差 7 行，建议后续顺手订正指针，不构成验收红线。
- 浏览器实测未执行（本票禁进程操作）；验收结论基于静态核查与时序推演。部署后建议主理人在浏览器复现一次"probe 白名单 IP 点显示全部 → 行显不被节拍盖回 → 填 key → 自动重拉"闭环，作为部署后人工哨兵（非验收前置）。

## 结论

**通过可部署。** 写域单一、5 处 `keyUi(` 调用点归属正确、无 `keyUi(false` 残留、保存重拉三路分流无颠倒且挂 onchange、独立 `node --check` 通过、四条时序推演与状态行归属核对全部成立；施工回流件自述与现读证据逐条吻合，未发现回流件失实处。

验收席：ledger-keyui-verify（QA 席）
日期：2026-12-27

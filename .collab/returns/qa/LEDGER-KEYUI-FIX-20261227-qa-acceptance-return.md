# QA 验收回流件：LEDGER-KEYUI-FIX

结论：**通过可部署**

验收席：ledger-keyui-verify（QA 席）
日期：2026-12-27
被验施工：`monitor/monitor.js` 双旗标修复
施工回流件：`.collab/returns/engineer/LEDGER-KEYUI-FIX-20261227-return.md`
调查定谳件：`.collab/evidence/LEDGER-KEYUI-MISSING-INVEST-20261227.md`
验收件：`.collab/audits/QA验收-LEDGER-KEYUI-FIX-20261227.md`
验收方法：零改代码、零进程操作、零提交。全部判据以现读 diff / grep / 独立 `node --check` / 纸面时序走查为准，未做浏览器实测（本票禁进程操作）。本件不含任何明文 key。

## 判据核对结果（逐条）

1. 写域与 diff 逐 hunk：`git diff --stat` 仅 `monitor/monitor.js`（1 file changed, 10 insertions(+), 3 deletions(-)）；5 个 hunk 全部为旗标声明 / onchange 增补 / 两处 401 归属改动 / fetchMetrics 成功分支双旗标重算。`keyUi` 函数体、HTML DOM、`strata.apikey` JSON 存取形制、401 文案三处原文、:1483 状态行判定均未在 diff 内。✓
2. 调用点与旗标归属：`keyUi(` 全文件 5 处（:125、:1194、:1229、:1367、:1372）；台账/拒绝 401 只置 `ledgerNeedKey`，引擎 401 只置 `metricsNeedKey`；`grep 'keyUi(false'` **无命中**，无条件隐藏已消除；保存分支复位顺序为 `saveKey()` → 两旗标复位 → `keyUi(true, ...)` → 重拉。✓
3. 保存重拉三路分流：现读 `reqShowAll`（:1042，false=engine view / true=ledger view）与 `rejView`（:1048，/ledger-rejects 面）真实定义；分流 `reqShowAll && rejView → fetchRejectsPage(null)`、`reqShowAll → fetchLedgerPage(null)`、默认 → `fetchMetrics()`，无颠倒；挂在 `onchange`（:120）非 `oninput`（:119 仅 saveKey）；重拉参数与原签名兼容（`before == null` 即第一页，与既有 enter*View 调用同形；台账/拒绝另有 `ledgerLoading` 守卫）。✓
4. 语法：独立复跑 `node --check monitor/monitor.js` → `NODE_CHECK_OK`（node v24.14.0 可用）。✓
5. 时序推演四场景逐条成立：① 台账 401 后引擎节拍成功 → 只清 metricsNeedKey、双旗标重算 → 行仍显且保留台账文案；② 保存 key → 复位 → 按视图重拉 → 成功后双旗标皆清 → 行隐；③ metrics 401 → 行显；④ 两旗标皆清 → 行隐。✓
6. 伴随影响：:1483 状态行判定仍只看 `metricsNeedKey` 且不在 diff 内；台账 401 不再误触发"引擎指标需要 API key"提示，属旗标归属纠正，非文案逻辑改动。✓

## 非阻断观察（不影响部署）

- 注释 :126 声明行号指针 `:1035/:1041` 与现行 `:1042/:1048` 差 7 行（行号漂移），运行时无影响，建议后续顺手订正。
- 浏览器实测未执行（禁进程操作）；部署后建议主理人复现一次"点显示全部 → 行显不被节拍盖回 → 填 key → 自动重拉"闭环作为部署后人工哨兵（非验收前置）。

## 结论

**通过可部署。** 施工回流件自述与现读证据逐条吻合，未发现失实处；无必补清单。

验收席：ledger-keyui-verify（QA 席）
日期：2026-12-27

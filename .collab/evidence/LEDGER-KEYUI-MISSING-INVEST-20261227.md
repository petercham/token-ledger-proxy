# LEDGER-KEYUI-MISSING 调查证据件（只读）

调查席：ledger-keyui-invest（工程师席·只读调查）
日期：2026-12-27
纪律：全程只读，零改代码、零进程操作、零提交。本件只描述根因与修复面，不施工。
本件不含任何明文 key；引用 key 相关常量只写键名与行号。

## 结论首行

**浏览器为何没有填 key 流程：控件与 `keyUi` 逻辑都在、也不抛错，但 `/metrics` 成功分支每 2.5 秒节拍（probe 白名单 IP 免 key 通过）会把 key 输入行 `hidden` 回去，台账 401 唤起的输入行在用户能看清/填入之前即被下一个引擎节拍盖掉——根因属 (c)：控件存在且可触发，但被其他逻辑立即隐藏/覆盖。**

## 一、`keyUi` 完整函数体（monitor/monitor.js:101-111）

```js
function keyUi(show, note) {
  const row = $("apikey-row");          // $ = document.getElementById（:38）
  if (!row) return;                     // 行存在（见三），此守卫不触发
  row.hidden = !show;
  if (show) {
    const inp = $("api-key");
    if (inp && document.activeElement !== inp) inp.value = apiKey;
    const n = $("apikey-note");
    if (n) n.textContent = note || "";
  }
}
```

- 渲染/显示：仅切换 `#apikey-row` 的 `hidden` 属性；`show` 时把内存 `apiKey` 同步回输入框（未聚焦时）并写 `#apikey-note` 文案。不重建 DOM、不操作 CSS class。
- 无保存按钮、无清空按钮：自动保存。`keyInput.oninput = saveKey`（:118），`onchange` 时 `saveKey()` 后 `keyUi(true, ...)`（:119-122）。输入框 placeholder（monitor.html:31）即写明"填入引擎访问 key 后自动保存"。
- 保存格式：`localStorage.setItem("strata.apikey", JSON.stringify(apiKey))`（:116），与初始化读取 `JSON.parse(v)`（:99）**一致**（均为 JSON 存取）。`saveKey` 还做 `keyInput.value.trim()`（:115）。

## 二、`keyUi` 全部调用点（grep 全文件，5 处）

| 行号 | 位置 | 条件 |
|---|---|---|
| :121 | `keyInput.onchange` | 用户改完输入框失焦/回车 |
| :1187 | `fetchRejectsPage` | `r.status === 401 \|\| 403` |
| :1222 | `fetchLedgerPage` | `r.status === 401 \|\| 403` |
| :1360 | `fetchMetrics` | `r.status === 401 \|\| 403` |
| :1365 | `fetchMetrics` | **成功**（`r.ok` 之后）`keyUi(false, "")`，同时 `metricsNeedKey = false`（:1364） |

- 初始页面加载**未**调用 `keyUi`：脚本初始化只读 localStorage（:98-99）、绑定 input 监听（:112-123）、挂 `tick`（:1494-1495）。行初始 `hidden` 保持（monitor.html:28），首拍若 `/metrics` 成功 → :1365 `keyUi(false)` 仍 hidden。
- 页面加载、视图切换、其他 fetch 失败（fetchExt/fetchSlots/fetchRejectsPage 的 catch）均**不**调 `keyUi`；`fetchSlots` 连 401 分支都没有（:1342 `if (!r.ok) return null;`）。
- 唯一唤起入口是"点「显示全部」→ enterLedgerView → fetchLedgerPage 401"（:1259、:1242-1248、:1222）或 `/metrics` 401（:1360）。

## 三、monitor.html 全文核查（114 行已全读）

控件**存在**：

- `monitor.html:28` `<div class="st-card" id="apikey-row" hidden>`——初始带 `hidden` 属性，无 CSS `display:none`。
- `:29` `<label class="card-title" for="api-key">`、`:30` `#apikey-row-inner`、`:31` `<input class="st-input" id="api-key" type="password" autocomplete="off" placeholder="填入引擎访问 key 后自动保存">`、`:32` `<span class="muted small" id="apikey-note">`。
- 无保存/清空按钮元素（与 JS 无按钮绑定一致，自动保存形制）。
- `:26-27` 注释称引擎访问 `/metrics` 需要 Bearer key、官方页把 key 存 `localStorage["strata.apikey"]`。

缺失元素清单：**无**。`keyUi` 期望的 `#apikey-row` / `#api-key` / `#apikey-note` 三元素全部在 HTML 中，`keyUi` 不会 `!row` 空转、不会抛错。

## 四、根因钉死：(c) 存在且可触发，但被其他逻辑立即隐藏/覆盖

排除 (a)：控件与函数体完好（见一、三）。排除 (b)：触发分支可达（台账 401 确实调 `keyUi(true)`，:1222/:1187），但唤起后被覆盖。

覆盖链逐行证据：

1. 网关侧：`/metrics` ∈ `_PROBE_ALLOW_ROUTES`（gateway/collector_proxy.py:1517-1518），do_GET 闸（:3012-3015）对白名单 IP（config `probe_allow_ips`，见 :1505-1518 注释）免 key 放行；`/ledger-recent`、`/ledger-rejects` 不在 `_AUTH_ALLOW`（:1501-1503）也不在 `_PROBE_ALLOW_ROUTES`，故白名单 IP 读台账仍 401（:3048-3065，闸后放置）。
2. 浏览器侧节拍：`tick`（monitor.js:1408）每 `TICK_EXT_MS = 1000`ms 一拍，`engineDue`（≥`TICK_ENGINE_MS = 2500`ms，:1416、:28）时并发拉 `fetchMetrics`（:1419）。
3. `fetchMetrics` 成功即 `metricsNeedKey = false; keyUi(false, "")`（:1364-1365）——**无条件隐藏行**，不区分行是被台账 401 刚唤起的。
4. 时序：用户点「显示全部」→ `fetchLedgerPage` 401 → `keyUi(true)`（:1222）行显现；最迟下一个引擎节拍（≤2.5s）`fetchMetrics` 成功（probe IP 免 key）→ 行被 `hidden`。用户在 2.5 秒窗口内须看到行并填入 key，实际体感即"没有填 key 的流程"。
5. 反证：若浏览者 IP **不在** `probe_allow_ips`，`/metrics` 401 → `keyUi(true)`（:1360）且无成功分支覆盖，行会稳定显示——故障只在 probe 白名单 IP 上复现，与"台账空白但引擎卡正常"现象吻合（`metricsNeedKey` 也随 :1364 被复位，状态行 :1476 的"顶部输入框填入即可"提示同样被盖）。

附：`fetchRejectsPage` 401 分支（:1187）同样被此机制覆盖（进入拒绝视图 → 401 唤起 → 下一引擎节拍隐藏）。

## 五、附带核查：保存后是否自动重拉台账？`metricsNeedKey` 联动

- **保存后不自动重拉**：`oninput = saveKey`（:118）只写内存 + localStorage；`onchange`（:119-122）只再存一次并 `keyUi(true, ...)`。二者均**不**调用 `fetchLedgerPage` / `fetchRejectsPage` / `fetchMetrics`。用户填完 key 后必须手动再点「显示全部」/「加载下一页」才会重新请求。
- `metricsNeedKey`：仅在三处写——台账/拒绝 401 设 `true`（:1187、:1222）、`/metrics` 401 设 `true`（:1359）、`/metrics` 成功设 `false`（:1364）。它**不**联动台账视图：`enterLedgerView`/`exitLedgerView`（:1242-1257）不读写此旗标；旗标只影响状态行文案（:1476）。保存 key 时也不复位旗标，靠下个引擎节拍的 `fetchMetrics` 成功来复位——这同时就是覆盖 key 行的同一动作。

## 六、修复面最小清单（只描述，不施工）

1. `fetchMetrics` 成功分支（:1364-1365）不再无条件 `keyUi(false)`：仅当台账/拒绝未处于需 key 状态时隐藏，或改为以"是否持有 key"为准（`apiKey` 非空才隐藏），避免 probe IP 下每拍覆盖。
2. key 输入保存后（`oninput`/`onchange`，:118-122）自动重拉当前视图（`reqShowAll ? (rejView ? fetchRejectsPage : fetchLedgerPage) : fetchMetrics`），消除"填了 key 还要手动再点一次"。
3. 备选（更小）：`fetchMetrics` 401/成功分支的 `keyUi` 只在 `apiKey` 状态变化时操作，台账 401 唤起的行不被引擎成功分支触碰；并让 `fetchLedgerPage` 401 分支置位一个独立旗标（如 `ledgerNeedKey`），由其独占行显隐。
4. 不改动面：`keyUi` 函数体本身、HTML 控件、`strata.apikey` JSON 存取形制（读写已一致）均无需修。

## 证据来源（全部现读）

- `monitor/monitor.html` 全文 1-114 行
- `monitor/monitor.js`：:27-29（节拍常量）、:38（`$`）、:97-123（keyUi 与监听）、:1176-1248（fetchRejectsPage/fetchLedgerPage/视图切换）、:1348-1368（fetchMetrics）、:1408-1495（tick/启动）
- `gateway/collector_proxy.py`：:1501-1518（`_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`）、:3012-3015（do_GET 闸）、:3048-3065（台账路由闸后放置）

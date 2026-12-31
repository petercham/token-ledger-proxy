# 回流件：LEDGER-KEYUI-MISSING 调查（只读）

回流类型：**异常**（调查结论：根因钉死 (c)，非 (a)/(b)；未施工）
票/事项：webui 台账空白的浏览器侧 key 入口缺位只读调查
调查席：ledger-keyui-invest（工程师席·只读实例）
日期：2026-12-27
证据件：`.collab/evidence/LEDGER-KEYUI-MISSING-INVEST-20261227.md`
纪律执行：全程只读——零改文件、零进程操作、零提交；本件与证据件均不含任何明文 key，仅写键名 `strata.apikey` 与行号。

## 结论首行

**浏览器为何没有填 key 流程：key 输入行与 `keyUi` 逻辑都完好（HTML :28-33、JS :101-111，读写均为 JSON、无按钮自动保存），但 `fetchMetrics` 成功分支（monitor.js:1364-1365）每 2.5 秒引擎节拍无条件 `keyUi(false)`；在 probe 白名单 IP（`_PROBE_ALLOW_ROUTES` 免 key 通过 `/metrics`，gateway/collector_proxy.py:1517-1518、:3012-3015）下，台账 401 唤起的输入行（:1222）最迟 2.5 秒即被盖回 hidden——根因 (c)：控件存在且可触发，但被其他逻辑立即隐藏/覆盖。**

## 逐项回执

1. `keyUi` 函数体（:101-111）：仅切 `#apikey-row` 的 `hidden`；`show` 时未聚焦同步 `inp.value = apiKey`、写 `#apikey-note`。无保存/清空按钮（自动保存）；`oninput=saveKey`（:118）写 `localStorage["strata.apikey"] = JSON.stringify(apiKey)`（:116），与读取 `JSON.parse`（:99）一致。
2. 全部调用点（5 处）：:121（onchange）、:1187（拒绝 401）、:1222（台账 401）、:1360（/metrics 401）、:1365（/metrics 成功隐藏）。初始加载未调用；视图切换、其他 fetch 失败不调用。
3. monitor.html 全文（1-114）：控件存在（#apikey-row hidden / #api-key / #apikey-note），缺失元素清单为空；初始仅 `hidden` 属性。
4. 根因钉死 (c)：证据链＝台账 401 唤起（:1222）→ ≤2.5s 内 `fetchMetrics` 成功（probe IP 免 key）→ `keyUi(false)`（:1365）覆盖。非白名单 IP 上行会稳定显示，故障仅在 probe IP 复现，与现象吻合。
5. 附带核查：保存后**不**自动重拉台账/拒绝/metrics（:118-122 只存不拉）；`metricsNeedKey` 只影响状态行文案（:1476），不联动台账视图，也不由保存动作复位。

## 修复面最小清单（只描述，不施工）

1. `fetchMetrics` 成功分支不再无条件 `keyUi(false)`（仅在台账/拒绝未需 key 或持有 key 时隐藏）。
2. 保存 key 后自动重拉当前视图（台账/拒绝/metrics）。
3. 备选：台账 401 唤起独立旗标独占行显隐，引擎分支不触碰。
4. 无需修：`keyUi` 函数体、HTML 控件、`strata.apikey` JSON 形制。

## 未决/风险

- 本调查未实机浏览器复现（只读纪律零进程操作）；根因基于现读代码的确定性时序链。若主理人要求真机取证，建议另派一票用 probe 白名单 IP 浏览器打开 /monitor 点「显示全部」截取行闪现/消失。
- `fetchSlots` 401 无 `keyUi` 分支（:1342 直接 return null）——非本案根因，仅备注。

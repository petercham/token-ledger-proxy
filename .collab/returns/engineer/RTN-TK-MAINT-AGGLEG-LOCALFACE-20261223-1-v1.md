# RTN-TK-MAINT-AGGLEG-LOCALFACE-20261223-1-v1（完工回流·完成型）

- 票：TK-MAINT-AGGLEG-LOCALFACE-20261223-1（`gateway/collector_proxy.py` 聚合腿 `_aggregate_plugin_domains` 两缺陷修复）
- 工程师席：aggleg-eng（本票新鲜实例）
- 工作目录：`C:/Work/Projects/token-ledger-proxy`。未 commit（主理人收口后入链）。

## 一、两刀改动（同文件 `gateway/collector_proxy.py`，仅此一码文件）

### 刀一：聚合腿 req 补 `client_ip`（修 `ip=-`）

- `:1325` 签名：`_aggregate_plugin_domains(cfg, cfg_path, client_ip_val=None)`（原 `:1325`）。
- `:1377-1380`（节循环 else 分支）：req 构造增 `"client_ip": client_ip_val or "-"`
  ——缺位直调/夹具写 `"-"` 禁猜，与 `comfy_gateway.py:7168` 的 `req.get("client_ip") or "-"`
  兜底同律，双保险。只加键，零行为差（`_gate_dispatch` `:2345-2347` 先例已证）。
- `:1471-1477`（`_gateway_status_payload`，gpu 腿后）：`try: _agg_client_ip = client_ip(handler)`
  `except Exception: _agg_client_ip = "-"` ——生产 handler 恒带 `client_address`；
  缺属性的直调夹具 fail-soft 兜 `-` 禁猜（**自验补强**：初版直调 `client_ip(handler)`
  致 `selftest_termdom_rename` T7a 子进程夹具 AttributeError 红——本票引入回归，已
  以本兜底臂修复、零触 termdom 册；复跑 233/233 绿）。
- `:1488-1489`（原 `:1458` 调用点）：传 `client_ip_val=_agg_client_ip`。

### 刀二：本地路由 source_face 走内核本地直答（修死探针）

- `:1360-1380`（原 `:1355-1358` 节循环内）：先查既有导入 `_monitor_ext`（`:78`
  `import monitor_ext as _monitor_ext`，唯一导入腿零新起）的 `answer(face)`：
  - 非 None（内核本地路由如 `/ext.json`）：构造
    `{"kind": "fixed", "status": 200, "headers": {"Content-Type": ctype}, "body": body}`
    喂既有 `if resp is None / kind / status / json.loads` 校验链（`:1381` 起零分叉）。
  - None（插件面如 `/fx/status`）：走原 `_agg_call_handler` 路径零触。
  - `answer()` 抛异常：`err = "payload_invalid"` + `break`（沿现有逐节 fail-soft
    收口形制，永不 raise、永不殃及它域；`_monitor_ext is None` 亦落 handler 路径）。
- docstring 增 rev-AGGLEG 两刀注（`:1336-1343`）。

## 二、测试改动

- `tests/selftest_gateway_status.py`：
  - `stub()`（`:63-66`）补 `client_address = ("192.168.31.230", 12345)`（F-3 client_ip 断言面）。
  - F-3 增断言（`:309-311`）：`reqs[0].get("client_ip") == "192.168.31.230"`。
  - 新增 F-3L 钉（`:317-344`）：`source_face: "/health"` 申报夹具——聚合结果该节嵌入
    `{"ok": True}` 且 fake handler 调用计数为 0（fake handler 计数＋回 404 死探针形，
    证实未被探）；`/fx/status` 仍走 handler 由 F-3 现钉覆盖零改。
- `tests/selftest_consume_legs.py` C8 `ZERO_TOUCH`：`collector_proxy.py` 钉随修滚更
  （合法改码，非弱化，blob＋行数恒等校验本体零触，其余四枚钉零触）。

## 三、C8 钉滚更前后值

- 前：`("gateway/collector_proxy.py", "9f6ce2381c346a3372af8c1432d72c82e036664c", 3343)`
- 中间态（初版两刀、未加 try 兜底）：`37775b9b7f0ba12f58f617bfa7a3330b2c46cfbb / 3370`（已被 T7a 兜底臂取代，不入册）
- **后：`("gateway/collector_proxy.py", "3c08ee7b592edd51a134caf49ace1cc8608be27f", 3377)`**
  ——`git hash-object` ＋二进制行计数口径现算（与文件内注释同口径）。

## 四、验收（自验，仓库既有解释器 `C:/ProgramData/anaconda3/python.exe`）

- 语法自检：`python -m py_compile gateway/collector_proxy.py` —— OK（文件无 BOM，utf-8 直读）。
- `tests/selftest_gateway_status.py` —— **37/37 PASS**（exit 0）
- `tests/selftest_consume_legs.py` —— **17 checks, 17 green, 0 red**（exit 0）
- `tests/selftest_comfy_split_parity.py` —— **59 passed, 0 failed**（exit 0）
- `tests/selftest_facade_route_arm.py` —— **16 passed, 0 failed**（exit 0）
- `tests/selftest_termdom_rename.py` —— **233 passed, 0 failed**（exit 0；初版两刀时 T7a 1 红，已由刀一调用点 try 兜底臂修复，复跑全绿）
- `tests/selftest_monitor.py` —— **106/106 PASS**（exit 0）

预存红：无——六册全绿（T7a 初红系本票引入并已修，零掩盖）。

## 五、未触面清单（零触）

- `gateway/plugins/comfy_split/plugin_declaration.json`（申报件，SYMCARDS 合法钉）——零触
- `monitor/monitor_ext.py`——零触（仅复用既有 `_monitor_ext` 导入）
- `gateway/plugins/comfy_split/comfy_gateway.py`——零触
- `config.json`（运行面 gitignored）——零触
- `gateway/gate_registry.py`、`gateway/plugin_registry.py`、`gateway/hook_registry.py`、
  `gateway/observability_container.py`（C8 其余四枚钉）——零触
- `tests/selftest_termdom_rename.py` 等其余验收册——零触（仅 `selftest_gateway_status.py` /
  `selftest_consume_legs.py` 两册随修）

`git diff --stat`：3 文件（`gateway/collector_proxy.py` +48/−6、`tests/selftest_gateway_status.py` +37/−1、`tests/selftest_consume_legs.py` +11/−1）。

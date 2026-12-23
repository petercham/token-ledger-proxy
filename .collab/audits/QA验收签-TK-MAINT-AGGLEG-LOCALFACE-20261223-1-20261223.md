# QA验收签 — TK-MAINT-AGGLEG-LOCALFACE-20261223-1

- 被验票：TK-MAINT-AGGLEG-LOCALFACE-20261223-1（`gateway/collector_proxy.py` 聚合腿 `_aggregate_plugin_domains` 两缺陷：`ip=-` ＋ `GET /ext.json` 死探针）
- 回执：`.collab/returns/engineer/RTN-TK-MAINT-AGGLEG-LOCALFACE-20261223-1-v1.md`（已读；以下结论全部由本席独立复跑/现算得出，未采信自验读数）
- QA 席：aggleg-qa（独立复验，不自写自判；判词按签字矩阵归签字席，本签为验收输入件）
- 工作目录：`C:/Work/Projects/token-ledger-proxy`。本席未 commit、未改任何代码。
- 复验时间：2026-12-23（本会话）
- 结论：**可入链**

## A1 改动面 — PASS

- `git status --short`：tracked 修改恰三文件：`gateway/collector_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_consume_legs.py`；其余 `??` 未跟踪件为历史遗留（eval/、.collab/* 等），本票回执 `RTN-TK-MAINT-AGGLEG-LOCALFACE-20261223-1-v1.md` 为未跟踪件，与派单一致。
- `git diff --name-only` grep `plugin_declaration|monitor_ext|comfy_gateway|config.json`：**零命中**——申报件、`monitor/monitor_ext.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`config.json` 零触确认。
- `git diff --numstat`：`collector_proxy.py 41/7`、`selftest_consume_legs.py 10/1`、`selftest_gateway_status.py 36/1`。
  - 附注（非阻断）：回执 §五把 `git diff --stat` 的**合计行数**误标为纯增行（写「+48/−6、+37/−1、+11/−1」）；实为增+删合计（41+7=48、36+1=37、10+1=11）。文件集与内容无误，仅回执数字口径瑕疵，建议主理人入链时顺手勘误，不构成阻断。

## A2 刀一透传链 — PASS

逐行核改后 `collector_proxy.py`：

- 签名 `:1325` `_aggregate_plugin_domains(cfg, cfg_path, client_ip_val=None)`——缺位默认 None，`or "-"` 兜底形制与票面一致。
- req 构造 `:1381-1384`：`"client_ip": client_ip_val or "-"`，位于 `else`（未命中本地直答）分支，与 `method/path/headers/body` 同 dict。
- 调用点 `_gateway_status_payload` `:1474-1477`：`try: _agg_client_ip = client_ip(handler)` / `except Exception: _agg_client_ip = "-"`；`:1491-1492` 传 `client_ip_val=_agg_client_ip`。
- `client_ip()` 本体 `:304-308`：`handler.client_address` 缺属性时 `handler.client_address or ("", 0)` 的 `or` 亦不能防 AttributeError——**异常确由调用点 try/except 承接**，兜底真实有效（见 A6）。
- 三段链（参数→调用点→req）完整，无断点。

## A3 刀二本地直答 — PASS

逐行核 `:1362-1400` 节循环：

- 先查本地：`:1369-1375` `local = None`；`if _monitor_ext is not None: local = _monitor_ext.answer(face)`，`except Exception → err = "payload_invalid"` + `break`——异常 fail-soft、不 raise、逐节收口，符合票面。
- 命中：`:1376-1379` 构造 `{"kind": "fixed", "status": 200, "headers": {"Content-Type": lctype}, "body": lb}`，直接落入 `:1385` 起既有校验链（`resp is None` / kind+status / `json.loads` / dict 判）——**与 handler 路径共用同一校验块，无分叉**。
- 未命中（None）：`:1380-1384` 走原 `_agg_call_handler`，仅增 `client_ip` 键。
- `_monitor_ext` 导入腿唯一：`:77-80` `try: import monitor_ext as _monitor_ext / except: _monitor_ext = None`，全文无第二导入腿（grep 确认）。
- `monitor_ext.answer()` 形制核读（`monitor/monitor_ext.py:530-553`）：`/ext.json` 返 `(json.dumps(SAMPLER.snapshot()).encode(), "application/json; charset=utf-8")`、`/health` 返 `b'{"ok":true}'`、其余 `return None`——命中/未命中二态与聚合腿消费形制吻合；`/ext.json` 返回 dict JSON，喂既有校验链可嵌入。
- docstring rev-AGGLEG 注 `:1339-1344` 在位。

## A4 六册复跑 — PASS（exit 0，计数与回执一致）

解释器：`C:/ProgramData/anaconda3/python.exe`，本席亲自运行：

| 册 | exit | 结果 |
|---|---|---|
| `tests/selftest_gateway_status.py` | 0 | **37/37 PASS** |
| `tests/selftest_consume_legs.py` | 0 | **17 checks, 17 green, 0 red** |
| `tests/selftest_comfy_split_parity.py` | 0 | **59 passed, 0 failed** |
| `tests/selftest_facade_route_arm.py` | 0 | **16 passed, 0 failed** |
| `tests/selftest_termdom_rename.py` | 0 | **233 passed, 0 failed** |
| `tests/selftest_monitor.py` | 0 | **106/106 PASS** |

六册全绿，计数与回执 §四逐册一致（自验读数独立复现）。

## A5 C8 钉现算 — PASS

- `git hash-object gateway/collector_proxy.py` → `3c08ee7b592edd51a134caf49ace1cc8608be27f`
- `python -c` 二进制读 bytes 数 `\n` → **3377**
- `tests/selftest_consume_legs.py:176` 现值：`("gateway/collector_proxy.py", "3c08ee7b592edd51a134caf49ace1cc8608be27f", 3377)`——**现算与册内钉逐字一致**（非抄回执；前值 `9f6ce238…/3343` 已被滚更取代）。consume_legs C8 钉本身在 A4 复跑中 PASS。

## A6 钉判别力与边界 — PASS（手工核读，未做 stash 基线对照）

- **F-3 client_ip 断言读真实 req**：`tests/selftest_gateway_status.py:297-315`——fake handler `_fx_ok(req)` 把收到的 `req` append 进 `_reqs`；断言 `len(_reqs) == 1 and _reqs[0].get("client_ip") == "192.168.31.230"` 读的是 handler 实际收到的 req，`stub()`（`:63-66`）已补 `client_address=("192.168.31.230", 12345)`。非空转。
- **F-3L 本地直答钉读真实调用计数**：`:334-350`——`_local_probe` 计数 `_local_calls[0] += 1` 并返 404 死探针形；断言三合一：段嵌入 `{"ok": True}`（即 `monitor_ext.answer("/health")` 的 `b'{"ok":true}'` 解析结果）且 `"error" not in _lrow` 且 `_local_calls[0] == 0`。若本地直答腿失效、误探 handler，计数判红且 404 致段缺位亦判红——钉有判别力。
- **无 `client_address` 夹具边界**：`_gateway_status_payload` `:1474-1477` 的 try/except 在 `client_ip(handler)` 抛 AttributeError 时兜 `"-"`，payload 面不崩；`client_ip()` 本体 `:307` 的 `or` 兜不住缺属性，但调用点 try 承接完整。termdom 册 233/233 全绿（含 T7a 子进程夹具先例面）佐证无回归。
- **未做 stash 基线对照**：派单允许此降级。原因：工作区存在大量未跟踪件（eval/、.collab/ 等），`git stash`（含未跟踪）风险高于收益；且 F-3/F-3L 断言本体已逐行核读为读真实 req/真实计数（判别力自明），A4 六册全绿与 A2/A3 代码核读已构成充分证据。**此降级已如实登记，不掩盖。**

## 阻断项

无。结论 **可入链**。

## 备注（非阻断）

1. 回执 §五 `git diff --stat` 数字口径误标（合计行数写成纯增行），建议入链时勘误（见 A1 附注）。
2. 本签为 QA 验收输入件；入链/签字按表 2-3 签字矩阵归对应签字席出，本席不自判终签。

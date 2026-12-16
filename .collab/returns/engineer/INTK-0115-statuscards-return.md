# INTK-0115 观测卡直修·续程收口 完工回传（回流型＝完成）

- 席位：engineer2 ｜ 回流时间：2026-12-17 01:15（本地）
- commit：`980d71b`（main，已 push 至 origin/main，前笔 a5078ec）
- 性质：续程收口——上一程代码已落盘未 commit，本程自查现场一致后只做余程（钉随滚→守卫→换码重启→commit/push→回执→清理）。

## ① 现场自查（续程起点）

`git status`/`git diff` 与派单描述逐节吻合：
- `plugin_declaration.json`：observability 段 7→2（删 status-ports/status-hosts/lanes-diag/report-tenants/ws-events 五节，留 status-capability＋status-unified）
- `comfy_gateway.py`：`_runtime_capability_rows` 新臂（runtime 形制 `_DOORS` 空时现读受管 D 段实例：活线门沿 21:14＝不活零外现痕；available/current_tasks 两键成对缺位＝R-002-2 镜像律；行键闭集沿 `_door_capability_rows`；超时沿 `_QUEUE_READ_TIMEOUT_S` 零新常量）＋`h_ports` 分流臂（`_DOORS` 非空 standalone 形制逐字零变）＋`h_gateway_status` 顶层三枚聚合标量键 `instances_total`/`instances_up`/`in_flight_total`（值从既有 per_host 现算＝只加键＝契约加键超集律零滚版）
- 判定＝勿重写代码，按派单只走余程。

## ② 两枚 blob 钉随滚（parity 册）

| 文件 | 旧钉（册内现读） | 新钉（git hash-object 现值） |
|---|---|---|
| plugin_declaration.json | eccbfcfcf468c3bba21ecc5c8427fb9db806c339 | d03cb52bfa1ca08bed80a7339fd6fd64a4db34ce |
| comfy_gateway.py | 761b37f6978de56566efa16f6f09fcf712b55625 | bfd3ba9271ae3cd1ae706a9f29d981a54eccb34a |

append 注均具名 INTK-0115（随滚口径沿 OBSFIX/CONSUME/LEGFAC/EXPWLIST/UPLOADR 先例＝载荷后现值现算滚更＝合法改码非弱化）。

如实呈报一枚：派单所书 comfy_gateway.py 旧钉 `a026f1adc56cdead13819d1f0c98f94bd97ade53` 仓内无此对象（`git cat-file -t` 直证 no such object，全仓 grep 零命中）；册内在册旧值＝`761b37f6…`（＝HEAD blob，与 diff index 行 `index 761b37f..bfd3ba9` 互证）。随滚以现读册内旧值为准，非弱化（新钉即现值，P1 格 PASS 直证）。

他册撞红随滚一枚：`selftest_termdom_rename.py` T8b（observability source_face 七面值数组钉）——对象面（五节）退场＝换代律随滚为现值两枚 `["/comfy/ports","/comfy/status"]`，append 注具名沿 T7c 面退场钉先例。撞红定位过程如实记：首滚误写两枚 /comfy/status（status-capability 的 source_face 实为 /comfy/ports），复跑即红、现读 declaration 后滚正，终态 67/0。

## ③ 守卫读数（六册零红·interpreter C:/ProgramData/anaconda3/python.exe）

| 册 | 读数 |
|---|---|
| selftest_comfy_split_parity | 51 passed / 0 failed（两枚新钉 PASS 单列直证） |
| selftest_consume_legs | 16 green / 0 red |
| selftest_monitor | 92/92 PASS |
| selftest_observability_container | 26 passed / 0 failed |
| selftest_plugin_registry | 53 passed / 0 failed |
| selftest_termdom_rename | 67 passed / 0 failed（T8b 随滚后复绿） |

## ④ 边界申报·直修专项两行

1. 本笔为观测卡直修＝无独立设计票面：`_runtime_capability_rows` 行形制/活线门/两键成对缺位律全部沿既有 `_door_capability_rows` 闭集口径与在册律（21:14/21:17/R-002-2），零新契约面、零新常量、零滚版（三标量键＝契约加键沿超集律）；standalone 形制（`_DOORS` 非空）行为逐字零变＝既有 P 钉不红（parity 51/0 直证）。
2. 状态面审计呈拍②「补 upstream 实读」方向本笔只兑现 /comfy/ports 侧一腿；①/comfy/status 侧与③LLM available 双口径不在本笔射程＝候裁（docstring 白纸在册）。

## ⑤ 换码重启（中断窗登记）

- 前置：三实例 1101/2001/3001 `GET /queue` 现读均 `queue_running:[] / queue_pending:[]`＝零在途。
- 旧进程：collector_proxy pid 12348（anaconda3 python，2026-12-16 20:46:07 起）→ Stop-Process。
- 中断窗：**2026-12-17 01:09:35 → 01:09:57**（≈22s）；watchdog（ledger_watchdog pid 12956/12752 在岗）于 01:09:39 补起新 pid **43004**。
- 新进程确认：pid 43004 在场；8080 `GET /health`＝**200**；8080 `GET /gateway/status`＝**200**（unified-status/v0 正常出包，llm 域 legs 正常）。
- /comfy/status、/comfy/ports 无 key 401＝keyauth 既有门语义（非本笔回归项，插件面由 parity/termdom 册进程内直证覆盖）。

## ⑥ 变更面闭清单

- gateway/plugins/comfy_split/plugin_declaration.json（observability 7→2）
- gateway/plugins/comfy_split/comfy_gateway.py（三臂：_runtime_capability_rows／h_ports 分流／h_gateway_status 三标量键）
- tests/selftest_comfy_split_parity.py（两枚钉随滚＋append 注）
- tests/selftest_termdom_rename.py（T8b 换代律随滚＋append 注）
- 本回执件

零触碰面直证：`monitor/`、`config.json`、`data/**` 全程零写（git show --stat 980d71b＝四文件；untracked 他席件零 add）。

## ⑦ 临时文件清理

本程无自造临时件（守卫册自带 fixture 用后即清沿册）；`git status` 终态＝本票四件已 commit，残留 untracked 均为他席件（product/inbox/decisions 族）零触。

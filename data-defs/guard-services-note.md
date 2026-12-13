# guard_services 样例注记（随包分发面·config.json.example `guard_services` 段）

- 票＝`TK-UNIGW-WATCH-20261213-1`（S-2 配套注记·候裁②主理已裁独立件立位）。
- 本注记只教形制：**字段闭集只指不搬**——条目字段的机器真源＝`gateway/ledger_watchdog.py::_validate_guard_item`（现读函数体 :271-341），描述面真源＝`docs/watch-guard-contract.md` §2（转正落位面；本件不复制字段正文＝防三源漂移）。

## 条目字段闭集（只指不搬）

`config.json` 的 `guard_services` 列表元素＝看护花名册条目。必填三件＝`name` / `port` / `launch{cmd[],cwd}`；其余（`grace_s` `cooldown_s` `wait_for` `stabilize_s` `wait_timeout_s` `dep_timeout_action` `family` `watch_url` `enabled` `use` `role` `model`）皆有缺省。缺件/坏件＝该条被跳过、不炸看护环。逐字段缺省与限界值一律照契约 §2 与码面对读，本件不复写。

## enabled 缺省语义

- 码面现制：`enabled` 键**缺席＝开**（缺省 1）；`0`/`false`/`"0"`/`"false"`/`"off"`＝关（计划内停机，看护不拉不守；热读每拍重读，改回即恢复，无需重启）。
- 首装语义注一行：样例段全条目**显式 `enabled: 0`**——bootstrap 首装从本 example 生成 config.json 时＝不继承任何隐性受守条目（消「缺省开」语义在首装机上静默拉起未知服务的风险）。装机后逐条目显式置 1 属运维窗笔，权属用户口令。

## 样例路径占位说明

- 本 example 属随包分发面：**禁带单机绝对路径**。样例中 `<LLM安装目录>` / `<ComfyUI安装目录>` / `<C2仓根>` 为尖括号占位，替换为本机真实绝对路径后方可用；`launch.cmd` 具名脚本元素须为绝对路径形制（盘符或 UNC 头）＝契约 §2 三条件之「可拉」。
- `gate-comfy-split` 枚＝C2 门面门受守形制样例（`<C2仓根>\start_comfy_gateway.bat`＝该服务自己的启动脚本，bat 文件名具名沿册）；受守形制语义见契约 §9。

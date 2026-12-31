# 回流件：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 代码侧验收 + 搬迁脚本 dry-run

- 回流席：工程师席 `data-semantic-split-eng-3`（唯一新鲜实例·串行独占）
- 票：`TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1`（票件 md5 `97b24a28ea1020a9209ff7e8815f5ebf` 已读；设计件 38,066 B gauges 订正版已读；QA 复核 B-1..B-5 全 PASS 已读；架构订正回流件已读）
- 本派发性质：**零进程操作、零搬迁、零 commit**。未停/启 8080/8787/1101/2001/3001/看门狗，未执行 `--apply`，未 commit/push。落盘回流件为唯一交付通道。
- 解释器口径：parity/watchdog/condcache 用仓外既有 Python 3.13.14（`/c/Users/AI-Space002/.workbuddy/binaries/python/versions/3.13.12/python`）；termdom 与读回核用宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe -B`（仓库既有口径——`.venv` 无 `aiohttp`，termdom import split_gateway 必需；宿主解释器 aiohttp 在位）。四册均以 `env -u GATEWAY_WORK -u GATEWAY_PROFILE` 清除注入后运行，避免读注入值。

## 一、代码侧验收（票 §③-A6 四册）

| 册 | 结果 | 读数 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` | PASS | `RESULT: 78 passed, 0 failed`（exit 0） |
| `tests/selftest_watchdog.py` | PASS | `RESULT: 95 passed, 0 failed`（exit 0） |
| `tests/selftest_condcache_purge_tool.py` | PASS | `RESULT: 6 passed, 0 failed`（exit 0） |
| `tests/selftest_termdom_rename.py` | **232 passed, 1 failed**（exit 1） | 唯一红：`G-V5-b metering 在册三行 prompt_id 只读点名在场 :: present=[]` |

**预期红区分依据（termdom 唯一红）**：该红正是票 §②/架构订正回流件 §二预判的「搬迁前预期红」——钉已滚更至 `.work/comfy-split-leg/facade_task_metering.jsonl`，而账仍在旧位 `data/comfy-split-leg/`（实测 16,247,556 B，`.work/` 下缺位）。以 `git stash` 基线 HEAD 对照法确认：stash 全部 8 文件脏面后跑 HEAD 版 termdom 得 `233 passed, 0 failed`（基线钉仍指旧路径、文件在旧位，故全绿）；`git stash pop` 恢复后脏面 8 文件完好。故工作树与基线的差分红恰为「钉改指 .work、文件未搬」这一中间态，属搬迁前预期，非真实代码失败。搬迁后此格应自愈。**未擅自扩大写域、未改任何代码修复**（8 文件 diff 已逐项核与订正票一致：env.py `REPO_ROOT` 两级上溯、plugin_declaration RUNTIME_ENV 两值、watchdog env 优先＋config 锚定缺省、split_gateway `_gauges_path()` :1534 改指 `env.REPO_ROOT/data/facade_weight_gauges.json`＋:1509/:1512-1514 注释订正、`.gitignore` 补 `.work/`、parity 三钉滚更、termdom metering 钉、watchdog 夹具）。`plugin_declaration.json` 不在脏面，未动。

## 二、缺省读回核（票 §③-A3 形制·清除 env 的子进程）

- `env` 导入（清 `GATEWAY_WORK`/`GATEWAY_PROFILE`）：`REPO_ROOT = c:\Work\Projects\token-ledger-proxy`、`PROFILE_PATH = c:\Work\Projects\token-ledger-proxy\data\gateway_profile.json`、`work_dir() = c:\Work\Projects\token-ledger-proxy\.work`——三断言全中（非 `gateway/plugins/.work`、非 `gateway/plugins/gateway_profile.json`）。
- `split_gateway._gauges_path()`（补 `COMFY_ROOT` 供 cond_split import，其余注入清零）：`c:\Work\Projects\token-ledger-proxy\data\facade_weight_gauges.json`——读回中；缺位时 `_gauges_load() = {}` 无异常（零减项放行自证）。

## 三、搬迁脚本编写与 dry-run

- 脚本：`.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/migrate_data_semantic_split.py`（禁 `tools/`，已落位）。`--dry-run` 默认（零写盘）/ `--apply`（实写·本派发未执行）两形制；前置硬门：源树存在非空、目标仅允许误置单文件形态（具名登记 `.work/comfy-split-leg/facade_profile_events.jsonl` 现 1,599 B append-only 事件账，禁删禁覆盖，合并移动时与源同名文件 append 汇合）、reflatent 非空无 index 停手、profile 禁两处副本、gauges 现存态核；三缓存 index 有则改写 `entries[*].keys` 前缀、无则跳过；移动后重建源空目录（A-1 判据：存在且文件数＝0）；移动后残留检查。
- **dry-run 完整输出留存**：`.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/dry-run-output.txt`（201 行，exit 0，跑后复核源 171 / 目标 1 不变、`data/gateway_profile.json` 仍缺位＝零写盘坐实）。关键读数：源 171 文件 / 总字节数 665,080,044；`cond_cache` index entries=17、keys 将改写=34；`ditout_cache` entries=64、keys 将改写=64；`reflatent_cache` 无 index 且 0 文件（空断言在位，跳过）；gauges 现存缺位（`data/comfy-split-leg/`、`data/` 顶层、`.work/` 三处均无），零动作具名登记；`gateway_profile.json` 计划单移至 `data/`（源 10,766 B）。
- 脚本自检中发现并修复两处真实缺陷（均为 dry-run 暴露的命中恒 0 问题，未触生产面）：① index keys 存正斜杠而脚本 `os.path.join` 拼反斜杠 → 改分隔符归一比较；② index 存大写盘符 `C:`、常量为小写 `c:` → 改盘符大小写不敏感比较并保留原盘符。修复后以临时目录镜像单测验证 `rewrite_index_in_place`（命中 2 条、非旧根条原样保留、元字段 `__v__`/`bytes`/`ts` 保持、`.bak-orig` 留存）。本派发期间零代码修复（8 个脏文件未改一字），脚本缺陷修复仅限本派发自写脚本。

## 四、明确声明

- **零进程操作**：未停/启/重启任何端口或看门狗，未发请求。
- **零搬迁**：仅跑 `--dry-run`；`data/comfy-split-leg/` 仍 171 文件、`data/gateway_profile.json` 缺位、`.work/comfy-split-leg/` 仍仅 1 文件、gauges 缺位——与派单现状逐项复核一致。
- **零 commit**：未提交任何文件；`git stash` 仅作基线对照并已 `pop` 恢复，脏面 8 文件完好。
- 挂账（未做、待停机窗口经主理人排程）：`--apply` 执行、重启 8080/看门狗、A-1..A-5/A-7 验收（cond 命中复核限一次提交）、termdom G-V5-b 搬迁后复跑转绿。

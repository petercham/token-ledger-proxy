# 窗口闪烁与 1101 报错归因只读调查证据报告

- 调查席：flicker-invest（只读调查席，零写域、零进程操作、零提交；唯一写入本报告）
- 调查时点：2026-12-24 20:42 之后（主理人只读核实基线）；日志检索截止至文件 mtime 20:45:56
- 仓根：`C:\Work\Projects\token-ledger-proxy`；宿主目录：`C:\Work\ComfyUI-cu130\`

## §一 结论（两问各一句）

1. **窗口闪烁机制：定谳。** 看门狗每次重拉都以 `CREATE_NEW_CONSOLE` 新建一个 cmd 窗口跑启动 bat（`gateway/ledger_watchdog.py:726`，`proxy_launch`/engine 亦同形），且三个 bat 在 GPU UUID 检查失败、单实例守卫命中（端口被占/标记持有）两类分支上均 `exit /b` 退出——看门狗以 `--no-pause` 调用，故窗口**一闪即灭**；但 12/24 20:00–20:42 窗口内**无任何 1101/2001/3001 重拉证据**（watchdog 日志 20:xx 共 7 行、仅 1 次 8080 拉起），故该时段"窗口反复弹出关闭"**无证据归因于看门狗反复拉 1101/2001/3001**。
2. **1101 报错归因：未定谳（未定位）。** 已检索的 12/24 日志中**没有可归因的 1101 报错段落**：c1101-console.log 最后写盘 19:12:37、20:00–20:42 无新增写盘；网关 `task-errors-2026-12-24.jsonl` 全天仅 4 条 HTTP 400 `submit_rejected`（最新 19:12:37），无 selftest/fake 标识，亦无 client_id 绑定；c1101 尾段可见的 20 条 `[ERROR]` 均为提示词校验失败（缺输入文件/节点校验），属执行期校验拒收、非 traceback。用户所指的具体 1101 报错文本未在所检索日志中找到对应段落，不作归因编造。

## §二 窗口闪烁证据

### 2.1 看门狗拉起路径（`gateway/ledger_watchdog.py`）

- `launch_guarded()`（guard_services 统一拉起腿）：Windows 窗口化分支 `popen_kwargs["creationflags"] = _CREATE_NEW_CONSOLE | _CREATE_NEW_PROCESS_GROUP`（行 726–727），`_CREATE_NEW_CONSOLE = 0x00000010`（行 130）。注释行 122–129 载明 2026-12-06 裁定：改为 CREATE_NEW_CONSOLE 使 bat 的 `title` 生效，窗口即日志面（标准句柄不重定向）。
- `launch_ledger()`（8080 代理，行 1229）与 `launch_engine()`（行 1258）同形：`_CREATE_NEW_CONSOLE | _CREATE_NEW_PROCESS_GROUP`。
- 窗口化仅为默认：`windowless` 条目走 `CREATE_NO_WINDOW`（行 713–717，facade/虚拟端口腿，无 bat）。config 现态：`guard_services` 顶层仅 llm-basalt（启用）/llm-strata（禁用）/comfy-1001（禁用）；插件 `guard_entries` 三条均为窗口化：comfy-A:1101 → `start_comfyui.bat --no-pause`、comfy-B:2001 → `start_comfyui_tv.bat --no-pause`、comfy-V6:3001 → `start_comfyui_vae.bat --no-pause`（`config.json` 现读）。
- 触发条件：`guard_cycle()` 仅当端口探针拒连、子进程已死、冷却期过（`cooldown_s`，三条均为 30）才拉起（行 1081–1118）；子进程存活但端口未开时记 `still closed but our child ... is alive (loading); skip relaunch`（行 1081–1086）。健康巡检不拉起。

### 2.2 bat 的"一闪即灭"分支

`start_comfyui.bat`（1101，136 行）——三条退出即灭分支，均以 `--no-pause` 跳过 `pause`：

| 分支 | 行号 | 触发 | `--no-pause` 下行为 |
|---|---|---|---|
| GPU UUID 检查失败（未找到 RTX 4090） | 39–44 | `if not defined GPU4090` | 行 41 `exit /b 1`，窗口立即关闭 |
| 单实例守卫命中（标记 43174 持有 / 端口 1101 忙） | 63–69 | `service_guard.py check comfy` 返回 errorlevel 1 | 行 66 `exit /b 0`，窗口立即关闭 |
| 服务器进程退出/崩溃后 | 133–135 | main.py 链退出 | 行 134 `exit /b %errorlevel%`，窗口立即关闭 |

- `start_comfyui_tv.bat`（2001，112 行）：GPU5000 未定义 → 行 44 `exit /b 1`；单实例守卫命中 → 行 62 `exit /b 0`；末尾行 110 `exit /b %PRC%`。
- `start_comfyui_vae.bat`（3001，71 行）：单实例守卫命中 → 行 35 `exit /b 0`；末尾行 70 `exit /b %PRC%`（其 GPU5000 未定义时有硬编码兜底，行 26，不退出）。

即：任何一次"端口仍被占/标记未释放/GPU 枚举失败"的重拉尝试都会闪现一个标题窗口后立即关闭；但这需要看门狗先发起拉起（见 2.3）。

### 2.3 日志时段检索：12/24 20:00–20:42 无重复拉起证据

- **`logs/ledger-watchdog.log`**（21,030 行，mtime 20:43:44）：日期锚定 `[2026-12-24 20:` 的行仅 **7 行**，其中 relaunch/DOWN 相关仅 2 行：
  ```
  [2026-12-24 20:37:35] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger
  [2026-12-24 20:37:36] relaunch issued: pid=84776 cmd=['...start-proxy.bat', '--no-pause']
  ```
  其余 5 行均为 `heartbeat ok`。全天 `relaunch issued` 仅 4 次：10:48:32 comfy-A（pid 70488）、10:48:38 comfy-B（pid 70160）、19:59:07 comfy-B（pid 82024，探针注册重启）、20:37:36 8080 代理（pid 84776）。`comfy-A`/`start_comfyui.bat` 在 12/24 仅出现于 10:48:32–10:48:38 三行。无 GUARD ALARM / card exclusion / relaunch failed 行。
- **c1101-console.log**（17,844 行，mtime **19:12:37**）：20:00–20:42 期间**零新增写盘**。最后一次 `[start]` 标记认领 L15215–15216（pid=76712），最后一次 `[INFO] Starting server` 在 L15516，之后 2,329 行含 19 次 `got prompt`（最后 L17839），无第二次 `Starting server`。该文件不含 ISO 时间戳，时段界定以 mtime + 末段结构为准。
- **c2001-console.log**（9,906 行，mtime 19:59:26）：最后一次 `Starting server` 在 L9900（文件末段，紧随 19:59:07 的 comfy-B 重拉），20:00–20:42 无新增写盘。
- **c3001-console.log**（8,354 行，mtime 17:23:49）：最后一次 `Starting server` 在 L8192，20:00–20:42 无新增写盘。
- **自测残留看门狗**：PID 51872 现已不存在（`Get-Process -Id 51872` 无返回）；全进程命令行检索 `wd-selftest` 无任何存活进程（仅命中本次调查的 PowerShell 自身命令行）；`ledger-watchdog.log` 中 `wd-selftest` 出现 0 次（`51872` 仅 1 次历史提及）。三份 console 日志 `selftest`/`wd-selftest`/`51872`/`fake` 命中均为 0。

**小结：当前时段（20:00–20:42）无重复拉起证据。** 唯一一次拉起是 20:37:35 的 8080 代理（start-proxy.bat 新窗口），随后 `data/ledger-service.log` 20:37:37 记录 `ledger service started ... pid=88112`，属单次正常恢复、非反复拉起。20:00–20:42 `data/requests-2026-12-24.jsonl` 共 2,241 行，仅 1 条非 200（20:35:14 一条 LLM 400），与 1101/ComfyUI 无关。

## §三 1101 报错证据

### 3.1 检索面与关键词

已检索：`C:\Work\ComfyUI-cu130\c1101-console.log`（全量 17,844 行）、`c2001-console.log`、`c3001-console.log`、`logs/ledger-watchdog.log`（12/24 全部行）、`data/comfy-split-leg/task-errors-2026-12-24.jsonl`（全量 4 行）、`data/gate-events-2026-12-24.jsonl`（11,273 行）、`data/requests-2026-12-24.jsonl`（20:00–20:42 段）。关键词：`Traceback`、`[ERROR]`、`selftest`、`wd-selftest`、`fake`、`51872`、`1101`+`error`/`fail`。

### 3.2 实际命中的 1101 段落（均不满足"可归因报错"判据）

**(a) 网关 task-errors 全天 4 条，均为 HTTP 400 提交拒收，无测试标识、无 client_id：**

```
{"ts": "2026-12-24 10:35:16", "prompt_id": "dae8dc0431c24bf6a89f4fff44c15b83", "arm": "submit_rejected", "error_class": "HTTPError", "error_head": "HTTP Error 400: Bad Request"}
{"ts": "2026-12-24 13:14:27", "prompt_id": "4a27b70ce8d24ae086b91e8ae6e434f4", "arm": "submit_rejected", "error_class": "HTTPError", "error_head": "HTTP Error 400: Bad Request"}
{"ts": "2026-12-24 19:09:13", "prompt_id": "89e020161e294c95be4db63c1c878ee1", "arm": "submit_rejected", "error_class": "HTTPError", "error_head": "HTTP Error 400: Bad Request"}
{"ts": "2026-12-24 19:12:37", "prompt_id": "d7b173f0f4e844f9bf87909287613fe0", "arm": "submit_rejected", "error_class": "HTTPError", "error_head": "HTTP Error 400: Bad Request"}
```

归因依据缺失：无 `selftest`/`fake` 字样（不满足 (a) 自测类），但也无 client_id/来源字段（不满足 (b) A 侧真实流量判据）；且最新一条 19:12:37 与 c1101 末次写盘同刻，20:00–20:42 无新增记录。

**(b) c1101 末次启动段（L15516 起，19:12 左右）20 条 `[ERROR]`、0 个 Traceback，均为提示词校验拒收：**

```
L15525: [ERROR] Failed to validate prompt for output 92:
L15526: [ERROR] * LoadImage 137:
L15527: [ERROR]   - Custom validation failed for node: image - Invalid image file: //nas65a682/ai/Resource/b-input/2a08cb9313676076852b91fc3c114c85a812bd0c41c493e55d0ef45b6a37e3ba.png
L15529: [WARNING] invalid prompt: {'type': 'prompt_outputs_failed_validation', ...}
L17697: [ERROR] Failed to validate prompt for output 201:
L17701: [ERROR]   - Required input is missing: images
L17840: [ERROR] Failed to validate prompt for output 74:
L17841: [ERROR] * LoadAudio 64:
L17842: [ERROR]   - Custom validation failed for node: audio - Invalid audio file: audio_ace_step_1_m2m_editing_input_audio.mp3
L17844: [WARNING] invalid prompt: {'type': 'prompt_outputs_failed_validation', ...}
```

全文件 Traceback 共 167 个（多为节点加载/Impact-Pack onprompt 警告级），但最后一次 Traceback 在 L15255（末次重启**之前**的旧段），末次启动段无 Traceback。`gate-events-2026-12-24.jsonl` 中 `1101` 与 `error`/`fail` 同现的记录为 0 条。

### 3.3 归因定谳

**未定位。** 在上述检索面内找不到与"用户所指 1101 报错"对应的、带可归因标记（selftest/fake 标识或 client_id+prompt_id）的段落；不能区分 (a) 自测造成与 (b) A 侧真实流量造成。需要用户提供报错原文（或发生时段/截图文字）后方可二次定位；本报告不编造归因。

## §四 未覆盖面

1. **无 ISO 时间戳的 console 日志**：c1101/c2001/c3001 日志不含日期行，20:00–20:42 的"无拉起"结论依赖 mtime（19:12:37/19:59:26/17:23:49）+ 末段 `Starting server` 唯一性 + watchdog 日志日期锚定三方互证；若 bat 在 20:00 后被人工（非看门狗）双击且子进程秒退，console 日志可能不留痕（但看门狗日志亦无对应行，且人工双击不属看门狗拉起）。
2. **用户报错原文未提供**：§三未定谳的根因是缺乏目标文本；若报错来自窗口标题/控制台闪现画面而非落盘日志（如 GPU UUID 失败分支只 `echo` 后退出、仅在窗口内可见），则日志面天然无记录——该分支的窗口闪现只能靠现场复现或窗口截图佐证。
3. **未核实 `start-proxy.bat` 的内部闪退分支**（20:37:35 唯一一次 8080 拉起是否伴随闪窗）；该 bat 不在本次任务点名范围内。
4. **未做进程级现读复核**（主理人 20:42 已核：1101 真身 70700 自 10:48:35、2001 真身 75644 自 19:59:08、3001 真身 61892 自 12/22 23:59:47、看门狗 29784+73920 自 12/23 18:43:30；本席只读复核了 PID 51872 不存在与 wd-selftest 无存活进程，未重读其余 PID 以免与主理人基线重复）。
5. `data/requests-2026-12-24.jsonl` 的 1101 侧 `status` 字段检索按 `1101` 字面命中仅 1 条（20:06:41，prompt 字段为 110140，实为 LLM 令牌数误命中）；网关对 ComfyUI 的提交面主要落 `task-errors` 与 `facade_task_metering.jsonl`（后者未逐行检索，仅核 mtime 19:12:37 与文件大小）。

## 附：检索命令留痕（只读）

- `Grep CREATE_NEW_CONSOLE|Popen|relaunch` 于 `gateway/ledger_watchdog.py`；`Read start_comfyui.bat`（全 136 行）；`grep exit /b|pause|errorlevel` 于 tv/vae bat。
- Python 只读脚本：日期锚定扫描 `logs/ledger-watchdog.log`（`[2026-12-24 20:` / `[2026-12-24`）、三份 console 日志的 `Starting server`/`[start]`/`Traceback`/`[ERROR]`/selftest 统计、mtime 统计；`config.json` 现读 `guard_services` + 插件 `guard_entries`。
- 只读核进程：`Get-Process -Id 51872`（无返回）、`Get-CimInstance Win32_Process` 命令行检索 `wd-selftest`（无存活进程）。

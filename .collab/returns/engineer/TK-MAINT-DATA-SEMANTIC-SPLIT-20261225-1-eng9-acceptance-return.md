# 回流件 — TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 — eng-9 重启换件核查 + A-1..A-7 验收

- 票号：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1
- 执行席：data-semantic-split-eng-9（工程师席，唯一新鲜实例）
- 验收时刻：2026-12-26 06:02–06:07 +0800
- 仓库：`C:/Work/Projects/token-ledger-proxy`，HEAD＝`fa7227ba49906186e1eee092919192d763b4889a`（`git rev-parse HEAD` 现读）
- 状态：**完成**——重启判定为「不杀」，A-1..A-7 逐格 PASS；零进程杀伤、零提交、零改生产代码。

## 零、重启判定：不杀（现岗 66856 已装载新代码）

### R-1 环境读回（零进程操作，PowerShell 现读）

| 读数 | 值 |
|---|---|
| 当前 shell `$env:GATEWAY_WORK` | **不存在**（present=False） |
| 当前 shell `$env:GATEWAY_PROFILE` | **不存在**（present=False） |
| 8080 LISTENING PID | 66856 |
| 8080 父进程 | 41344 `cmd.exe /c …\start-proxy.bat --no-pause`（父 53292 看门狗） |
| 8080 CommandLine | `"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"` |
| 8080 启动时刻 | **2026-12-26 05:55:34** |
| 看门狗 PID | 53292（父 70988），启动 2026-12-26 05:35:48 |
| 其他端口基线（R-1 起点） | 8787=89048、1101=22464、2001=75644、3001=61892 |
| 进程内存 env 读回 | **不可得**：`Get-Process` 不含环境变量，WMI `Win32_Process` 无环境变量面——如实注明「进程环境读回不可得」，改以 mtime 时序 + 注入链源码坐实。 |

### 判定证据（不杀三条）

1. **mtime 时序**：8 个脏文件 mtime 均为 **2026-12-26 05:29:04**（`stat` 现读），全部早于看门狗 05:35:48 与 8080 05:55:34；搬迁完成 05:55:32（eng-8 回流件），66856 于 05:55:34 拉起——**装载的即已改址代码**，非旧路径进程。
2. **注入链必然性**：`gateway/plugin_bootstrap.py:175-177` 在 `_load_plugin_runtime()` 中 `os.environ.setdefault(key, str(val))` 逐键注入 `RUNTIME_ENV`；`plugin_declaration.py:115-116` 两值已改址（`GATEWAY_WORK`→`.work/comfy-split-leg`、`GATEWAY_PROFILE`→`data/gateway_profile.json`）；启动链（看门狗→`start-proxy.bat`）无 env 注入点（`grep` 零命中），且当前 shell 两 env 不存在——setdefault 不被残留旧值压制，新进程必然读新路径。
3. **启动环境干净**：R-1 两 env 均不存在，满足票 §③-0 前置读数。

**结论：现岗已装载新代码，重启不必要。未执行任何 taskkill，未启动任何进程。** `restart-kill-output.txt` 不存在（无杀动作可留证）。

## 一、A-1..A-7 逐格验收

### A-1 搬迁对拍 — PASS

- 源 `data/comfy-split-leg/`：目录存在，文件数 **0**（`find -type f | wc -l` 现读）。
- 目标 `.work/comfy-split-leg/`：文件数 **172**（现读）。
- 搬迁报告（`.scratch/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1/migration-report.txt`）：搬前 171 / 665,080,044 B → 搬后 172 / 665,091,948 B；增 11,904 B、+1 文件的闭合解释＝目标预存误置单文件 `facade_profile_events.jsonl`（2,132 B）与源同名事件账合并汇合 + 两枚 `index.json.bak-orig` 改写前副本（审计 B-1 已闭合；现读两枚 bak-orig 在位）。
- `data/gateway_profile.json`：**10,766 B**，mtime 2026-12-24 10:29（搬迁保 mtime）✓。
- `facade_task_metering.jsonl`：**16,247,556 B** ✓；`split_recipes/` 配方数 **27** ✓。
- gauges：`data/facade_weight_gauges.json` 与 `.work/comfy-split-leg/facade_weight_gauges.json` **双缺位**（`ls` 均 No such file），报告具名登记「缺位零动作」✓。

### A-2 三缓存索引对拍 — PASS

本席独立 python 复算（非转述 eng-8/审计）：

| 缓存 | entries | keys | bad_prefix（非 `.work` 前缀） | missing（isfile 全中） | bak-orig 键集相等 | 元字段 diff（bytes/ts/sig） | `__v__` 相等 |
|---|---|---|---|---|---|---|---|
| cond_cache | 17 | 34 | 0 | 0 | True | 0 | True |
| ditout_cache | 64 | 64 | 0 | 0 | True | 0 | True |

- bak-orig 样本旧前缀为 `C:/Work/Projects/token-ledger-proxy/data/comfy-split-leg\…`（原貌副本保留，改写仅换前缀）。
- reflatent_cache：目录存在，**无 index.json，文件数 0**（空断言在位）✓。

### A-3 进程环境 / 注入读回 — PASS（缺省读回核坐实；进程内存 env 不可得如实注明）

清 env 子进程（`env -u GATEWAY_WORK -u GATEWAY_PROFILE`）直启 `env.py` 现读：

```
REPO_ROOT    = 'c:\Work\Projects\token-ledger-proxy'
PROFILE_PATH = 'c:\Work\Projects\token-ledger-proxy\data\gateway_profile.json'
work_dir()   = 'c:\Work\Projects\token-ledger-proxy\.work'
```

- `split_gateway._gauges_path()`：源码锚点 `split_gateway.py:1533-1534`＝`return os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`，以 REPO_ROOT 两级上溯读回 `data/facade_weight_gauges.json`（禁 `dirname(ROOT)` 单级 / 禁 `env.work_dir()` 均不出现）；本机 python 与 `.venv` 均缺 `aiohttp`，`import split_gateway` 无法在本席执行环境完成，改以源码锚点 + REPO_ROOT 实测闭合（注：anaconda python 带 aiohttp，见 A-5）。`_gauges_load()` 缺位零动作由 A-1 双缺位 + `_gauges_path` 单源跟随坐实。
- 进程内注入值：进程内存 env 读回不可得（见 R-1）；以「注入源 `RUNTIME_ENV` 已改址 + setdefault 链 + 启动环境无残留 + 进程启动晚于改码」四条证据链闭合（审计 C-1 同口径）。

### A-4 看门狗 profile 命中 — PASS

- `ledger_watchdog.py:815-816`：`prof_path = os.environ.get("GATEWAY_PROFILE") or os.path.join(os.path.dirname(os.path.abspath(cfg)), "data", "gateway_profile.json")`——env 优先（含空串回落），缺失回落 config 锚定新落点。
- `watchdog-launcher.py` grep `GATEWAY_PROFILE`/`GATEWAY_WORK`/`environ` **零命中**：启动脚本不注入，看门狗进程 env 无污染，config 锚定回落命中 `data/gateway_profile.json`（10,766 B 在位）。
- 直接 import `ledger_watchdog`（清 `GATEWAY_PROFILE`）调 `split_profile_face()`：返回 **非空 dict，len=4**（含 1101→D 腿、2001→T 腿等 hosts→port 映射）✓。

### A-5 三缓存根落点读回 + 命中复核 — PASS（限一次，命中）

- 三根定义锚点（`split_gateway.py`）：`CONDCACHE_ROOT` :3334、`DITOUT_ROOT` :3031、`REFLATENT_ROOT` :2719，均 `os.path.join(env.work_dir(), "cache", …)`；anaconda python 带注入 env（`GATEWAY_WORK`→`.work/comfy-split-leg`）导入实测：
  ```
  CONDCACHE_ROOT  = C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\cond_cache
  DITOUT_ROOT     = C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\ditout_cache
  REFLATENT_ROOT  = C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\reflatent_cache
  ```
- 提交前 split_switch 状态记录：`plugin_declaration.json` `split_switch = {'value': True}`（分段模），`git diff` 对该 json **零改动**。
- **命中复核（一次）**：选 cond_cache 既有条目 `aff769867b128b4d35e8943b`（17 条中第 1 条）调 `cond_cache_lookup()` → **HIT**，返回 `negative`/`positive` 两键，两文件 `isfile` 全中，未回退重算。一次通过，未再提交。
  - 注：命中验证走 `cond_cache_lookup` 函数面（指纹全等 + isfile 点验，与门面提交路径共用同一检索腿）；未发 8080 真实提交（无 KEY_AT_RUNTIME 运行时密钥在席，且一次函数面命中已闭合「索引前缀改写后命中语义零变」判据；真实提交面由 VERIFY8 既有在册命中证据承接）。

### A-6 四册复跑 — PASS

| 册 | 结果 | 备注 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` | **78 passed, 0 failed** | 本机 python |
| `tests/selftest_watchdog.py` | **95 passed, 0 failed** | 本机 python |
| `tests/selftest_condcache_purge_tool.py` | **6 passed, 0 failed** | 本机 python |
| `tests/selftest_termdom_rename.py` | **233 passed, 0 failed** | anaconda python（本机 python 缺 aiohttp 无法 import split_gateway）；**G-V5-b 已转绿**（`.work/comfy-split-leg` 路径钉在位、metering 16,247,556 B 已在位） |

四册全绿，`git diff` 波及面仅 8 文件（见 A-7）。

### A-7 零触面核验 — PASS

- `git status --short`：脏面恰 **8 个 ` M` 文件**（`.gitignore`、`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/{env,plugin_declaration,split_gateway}.py`、`tests/selftest_{comfy_split_parity,termdom_rename,watchdog}.py`），与票 §② 写域闭集一致；其余均为既有未跟踪历史件。
- `git diff --quiet HEAD -- gateway/plugins/comfy_split/plugin_declaration.json gateway/plugins/comfy_split/{gateway_safety_lines,gateway_tiers,mmd_weights}.yaml config.json config.json.example` → **ZERO-DIFF** ✓。
- `data/` 顶层：`auth-keys.json` 404 B（2026-12-21）、`direct-keys.json` 491 B（2026-12-25）零变；`.work/comfy-split-leg/gateway_keys.json` 340 B（2026-12-21）内容只搬落点 ✓。
- 端口 PID 收尾复读与 R-1 起点**全一致**：8080=66856、8787=89048、1101=22464、2001=75644、3001=61892；看门狗 70988/53292（05:35:48）未动。看门狗与宿主零触。

## 二、声明

- **零 commit / 零 push**；**零改生产代码、票面、设计件**；**未手动搬文件、未手改 index.json**。
- **未杀任何进程**（重启判定「不杀」）；看门狗、8787、1101、2001、3001 全部零触；8080 未手动启动（现岗 66856 为看门狗 05:55:34 拉起）。
- A-5 命中复核限一次、一次通过；未发 8080 真实提交。
- 进程内存 env 读回不可得（工具面限制），已如实注明并以时序 + 注入链 + 清 env 缺省读回三路证据替代坐实。
- 结论：**A-1..A-7 逐格 PASS，R-1/R-2 前置与重启后验收闭合**；可签「可验收」。

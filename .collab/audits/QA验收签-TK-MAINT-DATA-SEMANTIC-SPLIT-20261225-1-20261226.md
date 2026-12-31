# QA 验收签：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1（独立复核 eng-9 验收回流件）

- 验收席：`data-semantic-split-eng-verify`（QA 独立验收席，未参与本票施工、未参与 eng-8 搬迁与 eng-9 验收）
- 验收日期：2026-12-26
- 仓库：`C:/Work/Projects/token-ledger-proxy`，HEAD＝`fa7227ba49906186e1eee092919192d763b4889a`（`git rev-parse HEAD` 现读，与派单一致）
- 验收性质：只读验收 + 独立复跑。零杀进程、零重启、零启停现网进程、零改任何文件（除本验收签落盘）、零 commit。验收期间 8080 PID 66856 / 看门狗 53292 / 五端口 PID 全程未触。

## 审件验盘（字节数 + md5 先验）

| 件 | 字节数 | md5 | 读数 |
|---|---|---|---|
| 票 `.collab/tickets/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md` | 23,853 | `97b24a28ea1020a9209ff7e8815f5ebf` | 与审计件自验盘 md5 一致 ✓ |
| 审计件 `.collab/audits/QA审计-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-施工后-20261226.md` | 15,178 | `5f91d9d566185a5d2d48d5da47b4f458` | 派单称 15,178 B ✓ |
| 搬迁回流件 eng-8 | 3,072 | `696f9c0b362a6f5fc6df946daad5bb81` | 派单称 3,072 B ✓ |
| 验收回流件 eng-9 | 9,903 | `e84fd9366840b7891736d0977662c856` | 派单称 9,903 B ✓ |

四件全文已读。判据权威源＝票 §③ A-1..A-7。以下全部结论为本席独立现读 / 现跑（`Get-CimInstance` 只读查进程、`stat`/`find`/`python` 复算、子进程清 env 直启、四册独立复跑、函数面限一次命中复跑），不转述 eng-8/eng-9/审计回执当证据；回流件读数仅作对拍对象。

## 零、重启判定「不杀」复核 — 通过

- **PID / 时序现读**（`Get-CimInstance Win32_Process`）：8080 LISTENING PID 66856，父 41344（`cmd.exe /c …\start-proxy.bat --no-pause`，父 53292 看门狗），CreationDate 2026-12-26 05:55:34；命令行 `"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"`。看门狗 PID 53292（父 70988），启动 05:35:48。五端口现读：1101=22464、2001=75644、3001=61892、8080=66856、8787=89048，与 eng-9 R-1 起点一致。
- **8 个脏文件 mtime 现读**：`stat` 全部为 2026-12-26 05:29:04（`.gitignore`、`ledger_watchdog.py`、`env.py`、`plugin_declaration.py`、`split_gateway.py`、三枚 tests），全部早于看门狗 05:35:48 与 8080 05:55:34；搬迁完成 05:55:32（apply-output.txt 现读），66856 于 05:55:34 拉起——装载的即已改址代码。时序自洽。
- **注入链源码复核**：`plugin_bootstrap.py:175-177` 在 `_load_plugin_runtime()` 中 `for key, val in (_plugin_decl_face.RUNTIME_ENV or {}).items(): os.environ.setdefault(key, str(val))`，注入先行于插件运行时 import；`plugin_declaration.py:115-116` 现读 `GATEWAY_WORK`→`C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg`、`GATEWAY_PROFILE`→`C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json`。`start-proxy.bat` 与 `gateway/watchdog-launcher.py` grep `GATEWAY`/`environ` 零命中（grep rc=1），启动链无 env 注入点。
- **当前 shell env 读回**：`$env:GATEWAY_WORK` / `$env:GATEWAY_PROFILE` 均 present=False。**进程内存 env 读回不可得**（`Get-Process` / WMI 无环境变量面，eng-9 已如实注明）——本席同口径认定：以「mtime 时序 + 注入链必然性 + 启动环境干净」三条证据坐实「不杀」，不以 `RUNTIME_ENV` 字面单独判绿。证据充分，**该格通过**。

## 一、逐格判定

### A-1 搬迁对拍 — 通过

本席独立复算：

- 源 `data/comfy-split-leg/` 目录存在，`find -type f | wc -l`＝**0** ✓
- 目标 `.work/comfy-split-leg/` 文件数 **172** ✓
- `data/gateway_profile.json` 10,766 B，mtime 2026-12-24 10:29（保 mtime）✓；内容指纹字段现读 `fingerprint = 268f753a19098016bc4bd18a`，与票禁动面在册一致
- `facade_task_metering.jsonl` 16,247,556 B ✓；`split_recipes/` 配方数 **27** ✓
- gauges：`data/facade_weight_gauges.json` 与 `.work/comfy-split-leg/facade_weight_gauges.json` 双缺位 ✓；migration-report.txt 现读具名登记「gauges 处置：缺位零动作具名登记」✓
- 总字节偏差闭合：报告搬前 171 / 665,080,044 → 搬后 172 / 665,091,948（+11,904 B）；apply-output.txt 现读具名登记目标预存误置单文件 `facade_profile_events.jsonl`（2,132 B）合并汇合 + 两枚 `index.json.bak-orig` 改写前副本（现读 cond 6,479 B + ditout 14,322 B = 20,801 B，剔除 2 枚 bak-orig 与事件账合并 1 为 170 = 源 171 − 合并 1）。本席现读总字节 665,092,558 比报告快照多 610 B，定位为报告快照后运行期 append（`facade_profile_events.jsonl` 现 56,412 B、mtime 05:55:34.6 晚于报告时刻），非搬迁偏差。**计数与字节差有闭合解释，该格通过。**

### A-2 索引改写对拍 — 通过

本席独立 python 复算：

| 缓存 | entries | keys | bad_prefix（非 `.work` 前缀） | missing（isfile 未中） | bak-orig 键集相等 | `__v__` 相等 |
|---|---|---|---|---|---|---|
| cond_cache | 17 | 34 | 0 | 0 | True | True |
| ditout_cache | 64 | 64 | 0 | 0 | True | True |
| reflatent_cache | 无 index | 0 | — | — | — | 目录存在，文件数 0（空断言在位） |

非 `keys` 字段逐条对拍：ditout **0 差异**；cond 仅 1 处差异——`aff769867b128b4d35e8943b` 的 `ts`（bak 1797928164 → 现 1798236248）。该 `ts` 差异系**命中刷新所致而非改写篡改**：`cond_cache_lookup` 源码（:3549-3553）明载「命中同时刷新 ts（最后使用＝LRU 依据）」，且 cond `index.json` 现 mtime 06:05 晚于 bak-orig 05:55:32（本席限一次命中复跑与 eng-9 命中复跑均触发刷新）。`bytes`/`sig` 全等。**改写仅换前缀，元字段除运行期命中刷新外逐条相等，该格通过。**

### A-3 缺省读回核 — 通过

清 `GATEWAY_WORK`/`GATEWAY_PROFILE` 子进程独立断言：

```
env -u GATEWAY_WORK -u GATEWAY_PROFILE python gateway/plugins/comfy_split/env.py
  work_dir        : C:\Work\Projects\token-ledger-proxy\.work
env -u GATEWAY_WORK -u GATEWAY_PROFILE python -c (import env)
  REPO_ROOT= C:\Work\Projects\token-ledger-proxy
  PROFILE_PATH= C:\Work\Projects\token-ledger-proxy\data\gateway_profile.json
  work_dir()= C:\Work\Projects\token-ledger-proxy\.work
```

三落点均指仓根（`REPO_ROOT = os.path.dirname(os.path.dirname(ROOT))` 两级上溯生效），非 `gateway/plugins/.work` 或 `gateway/plugins/gateway_profile.json`。`_gauges_path()` 源码锚点复核：`split_gateway.py:1533-1534`＝`return os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`；且本席以 anaconda python 实际导入直调读回 `C:\Work\Projects\token-ledger-proxy\data\facade_weight_gauges.json`，`_gauges_load()` 返回 `{}` 无异常（缺位零减项放行自证）。进程内注入值仍以注入链必然性坐实（进程内存 env 不可得，如实注明）。**该格通过。**

### A-4 看门狗读 profile 命中 — 通过

本席清 `GATEWAY_PROFILE` 直调 `ledger_watchdog.split_profile_face('config.json')`：返回非空 dict，**len=4**（1101→D、2001→T、3001→V、1001→D/T/V，含 hosts→port 映射）。源码锚点复核：`ledger_watchdog.py:815-816` `prof_path = os.environ.get("GATEWAY_PROFILE") or os.path.join(os.path.dirname(os.path.abspath(cfg)), "data", "gateway_profile.json")`——env 优先含空串回落、config 锚定新落点。watchdog-launcher grep 零命中，env 优先分支不被看门狗进程环境污染。**该格通过。**

### A-5 三缓存根落点读回 + 命中复核 — **部分通过（函数面命中复核通过；字面「一次请求」端到端真机提交面缺口挂账）**

本席以 anaconda python（带 `GATEWAY_WORK`/`GATEWAY_PROFILE` 注入）实际导入直调：

```
env.work_dir()= C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg
CONDCACHE_ROOT= C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\cond_cache
DITOUT_ROOT=    C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\ditout_cache
REFLATENT_ROOT= C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg\cache\reflatent_cache
_gauges_path()= C:\Work\Projects\token-ledger-proxy\data\facade_weight_gauges.json
cond_cache_lookup('aff769867b128b4d35e8943b') → HIT（negative/positive 两键，isfile 全中）
```

三根落点与函数面命中（限一次）均坐实，索引前缀改写后命中语义零变由函数面独立复跑证明。**定性：**票 §③-A5 字面要求「搬迁前已在册指纹的一次请求在搬迁后命中（限一次提交）」，eng-9 与本席均未发 8080 真实提交（无运行时密钥在席），命中证据均为 `cond_cache_lookup` 函数面（指纹全等 + isfile 点验，与门面提交路径共用同一检索腿）。函数面证据闭合了「索引改写后命中语义零变」，但未闭合「经 8080 门面一次真实提交命中」的端到端字面面。**故本格判「部分通过 + 挂账」，不得粉饰为端到端真机通过**：挂账缺口＝经 8080 门面的一次真实提交命中复核，须主理人排程（配运行时密钥）在场后补证；补证前禁以 miss 后重演判绿。本格缺口不影响 A-1..A-4/A-6/A-7 的独立结论，但按票 §④「A-1..A-7 全绿为唯一放行判据」，A-5 未全绿故总判词取「带条件通过」。

### A-6 四册独立复跑 — 通过

本席独立复跑（非转述 eng-9）：

| 册 | python | 结果 |
|---|---|---|
| `tests/selftest_comfy_split_parity.py` | 本机 python | **78 passed, 0 failed** |
| `tests/selftest_watchdog.py` | 本机 python | **95 passed, 0 failed** |
| `tests/selftest_condcache_purge_tool.py` | 本机 python | **6 passed, 0 failed** |
| `tests/selftest_termdom_rename.py` | anaconda python（本机 python 缺 aiohttp） | **233 passed, 0 failed** |

四册全绿；termdom G-V5-b 已转绿（`.work/comfy-split-leg` 路径钉在位），与审计 R-2 前置预期一致。**该格通过。**

### A-7 零触面核验 — 通过

本席独立复核：

- `git status --short` 的 ` M` 面恰 **8 个文件**：`.gitignore`、`gateway/ledger_watchdog.py`、`gateway/plugins/comfy_split/{env,plugin_declaration,split_gateway}.py`、`tests/selftest_{comfy_split_parity,termdom_rename,watchdog}.py`，与票 §② 写域闭集一致（其余为既有未跟踪历史件）
- `git diff --quiet HEAD -- plugin_declaration.json + 三 yaml（gateway_safety_lines / gateway_tiers / mmd_weights）+ config.json + config.json.example` → **ZERO-DIFF** ✓
- `git diff --stat HEAD` 仅 8 文件（52 insertions, 18 deletions）；`split_gateway.py` diff 仅 3 块（注释 2 行换 3 行、函数 1 行换 1 行），函数外逻辑零改
- `data/` 顶层：`auth-keys.json` 404 B（2026-12-21）、`direct-keys.json` 491 B（2026-12-25）零变；`.work/comfy-split-leg/gateway_keys.json` 340 B（2026-12-21）内容只搬落点；`data/gateway_profile.json` 指纹 `268f753a…` 零变
- 五端口 PID 与 eng-9 R-1 起点全一致（8080=66856、8787=89048、1101=22464、2001=75644、3001=61892），看门狗 70988/53292（05:35:48）未动

**该格通过。**

## 总判词：带条件通过（列必补）

- 逐格：重启判定「不杀」通过；A-1 通过、A-2 通过、A-3 通过、A-4 通过、**A-5 部分通过（挂账）**、A-6 通过、A-7 通过。
- **必补 1 项**：A-5 端到端字面缺口——经 8080 门面的一次真实提交命中复核（搬迁前已在册指纹、限一次提交）。本席无运行时密钥在席未执行；须主理人排程（配 `KEY_AT_RUNTIME` 运行时密钥）在场后补证。补证通过前，A-5 不得记端到端真机通过；未补证前禁入链签「可验收」。
- 观察项（不阻塞，沿审计 O-1..O-5）：O-1 缺省读回核本席已独立复跑坐实（审计观察项闭合）；O-2 票 §② `:1512-1514` 行号引错（HEAD 实际残留域表述只在 :1509-1510，施工已订正，属票面瑕疵建议勘正）；O-3 parity 三钉哈希本席未单独复算（parity 册 78/0 自证口径）；O-4 两枚 `index.json.bak-orig` 副本随搬迁落入 `.work/` 运行面，下一维护窗口清理；O-5 `facade_profile_events.jsonl` 运行期 append 偏差已定位闭合。
- 条件说明：本判词针对「代码 diff + 搬迁落盘 + 重启后运行期读回」独立复核状态；A-5 端到端补证后由验收席复签 A-5 闭合，方可升级为「通过：可入链」。本席未做任何杀进程 / 重启 / 搬迁 / 提交动作，零 commit。

## 验收自证

- 本验收签落 `.collab/audits/QA验收签-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261226.md`（唯一落盘；除本件外零改动）。
- 验收期间现网进程零触：8080 PID 66856 / 看门狗 53292 / 五端口 PID 前后一致。

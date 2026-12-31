# QA 施工后审计：TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1（代码 diff + 搬迁落盘）

- 审计席：`data-semantic-split-audit-2`（QA 席·独立审计，未参与本票施工）
- 审计日期：2026-12-26
- 仓库：`C:/Work/Projects/token-ledger-proxy`，HEAD＝`fa7227b`（`git rev-parse HEAD`＝`fa7227ba49906186e1eee092919192d763b4889a` 现读）
- 审计性质：只读审计。零杀进程、零重启、零 apply、零搬文件、零改代码、零 commit。现岗 8080 PID 66856（看门狗拉起）全程未触。
- 审件验盘：票 `TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-data-runtime-to-work.md` md5 `97b24a28ea1020a9209ff7e8815f5ebf` ✓ 与派单一致；设计件 `设计-data语义分家-20261225.md` 38,066 B ✓；回流件 eng-8 3,072 B ✓（killed-port-down / apply rc=0）；回流件 eng-3 6,131 B ✓（parity 78/0、watchdog 95/0、condcache 6/0、termdom 232/1 预期红）。四件全文已读。
- 证据口径：以下全部结论为本席独立现读（`git diff` / `find` / `python` 复算 / `Get-CimInstance` 只读查进程），不转述回执当证据；回流件读数仅作对拍对象。

## A. 代码 diff 审计（`git diff` 8 文件逐处对票 §②）

### A-1 `.gitignore` — PASS
仅在 `data/`（:5）后增 3 行：注释两行 + `.work/` 一行；`data/` 行零改。符合票 §②「`data/`（:5）后增一行 `.work/`（注释说明运行态域·禁改 `data/` 行）」。

### A-2 `gateway/plugins/comfy_split/env.py` — PASS
- 新增 `REPO_ROOT = os.path.dirname(os.path.dirname(ROOT))`（工作树 :19），置于 `HERE`/`ROOT`（:17-18）定义之后；`HERE`/`ROOT` 旧定义与注释零改。`dirname(dirname(ROOT))`＝两级上溯：`ROOT`=gateway/plugins/，`dirname(ROOT)`=gateway/，再一级=仓根——与派单期望「`HERE`=gateway/plugins/comfy_split/、`ROOT`=gateway/plugins/、dirname 两级=仓根」一致。
- `PROFILE_PATH` 缺省改 `os.path.join(REPO_ROOT, "data", "gateway_profile.json")`（:25）；`GATEWAY_PROFILE` env 优先形制保留。
- `work_dir()` :108 缺省改 `os.path.join(REPO_ROOT, ".work")`；函数体其余（`os.makedirs`、返回）零改；`bin_dir()`、`TIERS_PATH`/`SAFETY_LINES_PATH`/`WEIGHTS_PATH` 零改。
- 注释订正了 HEAD 旧误注（`HERE`/`ROOT` 注释「仓根 gateway/」「仓根」实义不符）；新注释如实标注两级上溯与单级错位判红。
- 缺省读回核：eng-3 回流件 §二（清 env 子进程实测 `REPO_ROOT`=仓根、`PROFILE_PATH`=仓根/data/gateway_profile.json、`work_dir()`=仓根/.work）与本席对码核一致；本席未重跑（只读审计以回流件+现读代码交叉佐证，未自跑复现；列为观察项 O-1）。

### A-3 `gateway/plugins/comfy_split/plugin_declaration.py` — PASS
- `RUNTIME_ENV` 仅两值改址：`GATEWAY_WORK`→`C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg`（保留 `comfy-split-leg` 子段名）；`GATEWAY_PROFILE`→`C:/Work/Projects/token-ledger-proxy/data/gateway_profile.json`（保留原多行字符串字面拼接形制）。`COMFY_ROOT`、`PYTHONUNBUFFERED` 零改；只换值不删键。
- 段头注释 :106-110 增迁址登记两行（原注释零改写）。符合票 §②。

### A-4 `gateway/ledger_watchdog.py` — PASS
- `split_profile_face`（:815-816）：`prof_path = os.environ.get("GATEWAY_PROFILE") or os.path.join(os.path.dirname(os.path.abspath(cfg)), "data", "gateway_profile.json")`——env 优先（含空串回落，因 `or` 覆盖 `""`），缺失回落 config 锚定 `data/gateway_profile.json`。注释 :799 订正为 `Reads data/gateway_profile.json`；mtime 守卫缓存（`_SPLIT_PROFILE_CACHE`）与 fail-open 空表零改；零 gateway import 律不变（diff 内无 import 增删）。
- 注意：本席以 `grep` 验 `gateway/` 内 `GATEWAY_PROFILE`/`GATEWAY_WORK` 出现面仅 env.py / plugin_declaration.py / ledger_watchdog.py 三处（另 split_gateway 未入 grep glob），无第三写面。

### A-5 `gateway/plugins/comfy_split/split_gateway.py` — PASS（注释订正范围勘正）
- `_gauges_path()`（工作树 :1534）：`return os.path.join(env.REPO_ROOT, "data", "facade_weight_gauges.json")`，仅此一处行为改动。禁自算 `__file__` 上溯、禁 `dirname(ROOT)` 单级、禁经 `env.work_dir()`——均未出现，符合票 §② 与设计 §3.5。
- 注释订正：票面引 `:1509` 与 `:1512-1514`。HEAD 现读：残留 `env.work_dir() 面＝.work/` 域表述实际只在 :1509-1510 两行（`# \`facade_weight_gauges.json\`（env.work_dir() 面＝.work/ gitignore 域＝不入` 续行 `# git 真源·QA 点名在册）`）；:1512-1514 段头为「落位律＝不入两 yaml…」无域表述，票引 :1512-1514 为行号勘误（订正轮已修设计 §1.1/§1.4 的行号，但票 §② 引用的 :1512-1514 仍残留错行号——属票面行号瑕疵，非施工漂移）。施工已把唯一残留域表述（:1509-1510）订正为 `data/ 本机专属支持数据＝data/ 整体 gitignore 域＝不入 git 真源·QA 点名在册·票号`，grep 现读全文件 `facade_weight_gauges` 仅剩 :1509 注释与 :1534 代码两处，无 `env.work_dir()` 面残留。`_gauges_load`/`_gauges_shape_ok`/`_gauges_footprint_for`/`_weight_gauge_register`/`_gauge_sample` 函数体零改（diff 仅 3 块：注释 2 行换 3 行、函数 1 行换 1 行）。
- 观察项 O-2：票 §② :1512-1514 引行与 HEAD 实况不符，建议主理人顺手勘正票面行号（不阻塞）。

### A-6 三枚 tests 滚更 — PASS（parity 钉值本席未复算哈希）
- `tests/selftest_comfy_split_parity.py`：仅三枚钉值滚更——`env.py` 86f35020→3080beac、`plugin_declaration.py` ff80bb00→dbc5eedd、`split_gateway.py` adf7c8ff→1ad61b39，均附随修注释说明本票合法改码与 CRLF→LF 归一现算口径；无其他钉值/逻辑改动。**本席未独立复算三钉哈希**（eng-3 parity 78/0 实测在册，钉值以 parity 册自证口径为准）；列观察项 O-3：哈希复算属自测册内置判据，审计以 diff 范围（仅钉值+注释）与 eng-3 78/0 对拍收口。
- `tests/selftest_termdom_rename.py`：仅两处——G-V5-b `meter` 路径 `data/comfy-split-leg`→`.work/comfy-split-leg`（断言语义零变）；`_metering_close_row` 钉 b840c89b→6e474336（注释注明 :1509 gauges 注释订正入尾随 `#` 注释段、函数体零改的随修滚值）。符合票 §②「仅 G-V5-b 段」+ 注释订正的连带钉滚（与票 §③-A6 全绿判据配套）。
- `tests/selftest_watchdog.py`：仅夹具段 `prof_dir` `tmp/data/comfy-split-leg`→`tmp/data`（`prof_path` 直指 `tmp/data/gateway_profile.json`），注释同步订正；断言零变。
- `tests/selftest_condcache_purge_tool.py` 未在脏面（票 §③-A6 要求全绿但零滚更，符合 §3.4「TMP 树零改」）。

**A 节小结：8 文件 diff 全部落在票 §② 写域闭集内，无越界改动；注释与代码一致；唯一瑕疵为票面 :1512-1514 行号引错（O-2）。**

## B. 落盘结果审计（只读复核）

| 判据 | 本席现读 | 结论 |
|---|---|---|
| 源 `data/comfy-split-leg/` 存在且文件数＝0 | 目录存在（drwxr-xr-x），`find -type f \| wc -l`＝0 | PASS |
| `.work/comfy-split-leg/` 文件数＝172 | `find -type f \| wc -l`＝172 | PASS |
| `data/gateway_profile.json` 存在且 10,766 B | 存在，10,766 B（mtime 2026-12-24 10:29，搬迁保 mtime） | PASS |
| `data/facade_weight_gauges.json` 缺位（预期） | 三处（data/ 顶层、.work/comfy-split-leg/、源空壳）均 No such file | PASS（缺位零动作） |
| `cache/{cond_cache,ditout_cache}/index.json` entries 17/64 | 本席 python 复算：cond 17 entries / 34 keys；ditout 64 / 64 | PASS |
| `entries[*].keys` 全部前缀 `.work/comfy-split-leg` 且 isfile 全中 | 本席复算：两册 bad_prefix＝0、missing＝0（共 98 keys） | PASS |
| `reflatent_cache` 无 index、空目录 | 目录存在，文件数 0，无 index.json | PASS（空断言在位） |
| split_recipes 配方数 27、metering 16,247,556 B | 本席复算：27、16,247,556 | PASS |
| `.bak-orig` 前后对拍（entries 键集、bytes/ts/sig/__v__） | 本席复算：键集相等、元字段 diff 0、`__v__` 相等；旧 keys 样本仍指 data/comfy-split-leg（原貌副本保留） | PASS |
| scratch `migration-report.txt` / `apply-output.txt` 与 eng-8 回流件一致 | migration-report：搬前 171/665,080,044 → 搬后 172/665,091,948；entries 17/64、改写 34/64、配方 27、metering 16,247,556、profile 10,766、gauges 缺位零动作、源空壳存在文件数 0；apply-output rc=0 路径与 preflight 误置单文件登记一致 | PASS |
| `git status` 脏面 8 个 M 文件 | `git status --porcelain`：恰 8 个 ` M`，与派单 8 文件清单一致（其余为既有未跟踪历史件，非本票生产面改动） | PASS |
| `plugin_declaration.json` 未动 | `git diff --stat HEAD -- gateway/plugins/comfy_split/plugin_declaration.json` 空 | PASS |

### B-1 172 计数与总字节数偏差说明（已闭合，非必补）
搬后总字节 665,091,948 较搬前 665,080,044 增 11,904 B；文件数 171→172。根因双条、均在 eng-8/apply 日志自证：①目标预存误置单文件 `facade_profile_events.jsonl`（apply preflight 登记 2,132 B，合并移动时与源同名文件汇合——本席现读目标该文件 56,412 B，系源行追加汇合后的累计值，非新增文件面）；②两枚 `index.json.bak-orig` 改写前副本（本席计数：含 bak-orig 共 172，剔除 2 枚 bak-orig 为 170 = 源 171 减事件账合并 1）。事件账合并属 append-only 账的既定形制（脚本 preflight 具名登记、apply 日志 `[apply] 合并事件账`），非多计。**审计认定计数与字节差有闭合解释，无必补。**

### B-2 观察项 O-4：`index.json.bak-orig` 两枚副本随搬迁落入 `.work/` 运行面
脚本留存改写前 index 副本（票 §② 脚本职责未明示禁留；eng-3 dry-run 口径「`.bak-orig` 留存」在册）。属运行态域、可随 .work 清理，不影响命中判据（读侧只读 `index.json`）。建议下一维护窗口清理时一并处理，列观察项，不阻塞。

### B-3 观察项 O-5：`facade_profile_events.jsonl` 合并形态
目标文件现 56,412 B，源原 53,478 B + 目标原 2,132 B ＝ 55,610 B，与现读差 802 B——系搬迁后 05:55:34 看门狗拉起的现岗 66856 运行期继续 append 所致（05:55:32 index 改写后、05:55:34 进程启动）。时序自洽，非搬迁缺陷。列观察项说明，不阻塞。

## C. 重启换件前置核查（只读）

### C-1 现岗 8080 PID 66856 启动参数与代码装载关系
- `Get-CimInstance` 现读：PID 66856，父进程 41344（`cmd.exe /c …\start-proxy.bat --no-pause`），启动时刻 2026-12-26 05:55:34，命令行 `"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"`。与派单 `gateway\collector_proxy.py --config …config.json` 一致。
- 8 个脏代码文件 mtime 均为 2026-12-26 05:29:04，早于看门狗 05:35:48 与 8080 05:55:34——**现岗 66856 装载的即已改址代码**（非「旧路径进程」误判：派单称「旧路径进程」指数据落点仍为旧位时期的进程，但代码面已为新代码；文件搬迁 05:55:32 完成后 2 秒即被拉起，恰好读到新注入值与新落点）。
- 注入链：`plugin_bootstrap.py:175-177` 在 `_load_plugin_runtime()` 中 `import plugins.comfy_split.plugin_declaration` 读 `RUNTIME_ENV`，逐键 `os.environ.setdefault(key, str(val))`，再 import 插件运行时（env 层 import 时冷读，注入先行）。`RUNTIME_ENV` 两值已改址（A-3），故**新进程必然注入新路径**，前提是启动环境无残留旧 `GATEWAY_WORK`/`GATEWAY_PROFILE`（setdefault 不覆已在场值）。证据：`start-proxy.bat` 全文 grep 无 `GATEWAY_WORK`/`GATEWAY_PROFILE`/`setx`（仅 `TOKEN_LEDGER_PYTHON` 选择器），看门狗父进程链（53292→41344→66856）无注入点；`gateway/` 内两 env 名仅三处出现面（A-4）。残留 env 唯一可能源为操作者交互 shell——重启时须按票 §③-0 前置读数 `echo %GATEWAY_WORK%` 读回空再拉起。**结论：注入常量已改址 → 重启后新进程必然读到新路径（条件＝启动环境无残留旧 env，本席无法读进程 env 内存验证，须由重启执行席按 §③-0 现读坐实，列为重启前置必查项 R-1）。**

### C-2 看门狗 `split_profile_face` env 优先分支是否受看门狗进程环境影响
- 看门狗进程：PID 53292（父 70988，`.venv\Scripts\python.exe gateway\ledger_watchdog.py`），启动 2026-12-26 05:35:48。`gateway/watchdog-launcher.py` grep `GATEWAY_PROFILE`/`GATEWAY_WORK`/`environ` 零命中——看门狗启动脚本不注入 `GATEWAY_PROFILE`。
- 故看门狗内 `split_profile_face` 的 `os.environ.get("GATEWAY_PROFILE")` 在现岗环境下为 None（唯一注入面 `plugin_bootstrap` 只在 collector_proxy 进程内执行，看门狗进程不加载插件），回落 `os.path.join(dirname(cfg), "data", "gateway_profile.json")`＝`C:\Work\Projects\token-ledger-proxy\data\gateway_profile.json`——新落点命中（该文件已在位 10,766 B）。**结论：env 优先分支不会被看门狗进程环境污染；config 锚定回落命中新路径。** 看门狗重启后 A-4 非空表硬门可由回落满足，不依赖启动脚本。

### C-3 仍待重启验收的格
A-3 进程环境读回、A-4 看门狗非空表、A-5 三缓存根读回＋cond 命中复核（限一次提交）、A-6 termdom G-V5-b 转绿（搬迁后应自愈，本席未复跑，列 R-2）、A-7 零触面核验。代码与落盘已就绪，重启换件无硬伤。

## 总判词：带条件通过（审计通过前禁重启）

代码 diff 与搬迁落盘逐项核实通过，无硬伤。**必补 0 项**；观察项 5 项（O-1 缺省读回核未自跑复现、O-2 票面 :1512-1514 行号勘误、O-3 parity 三钉哈希未独立复算、O-4 bak-orig 副本清理、O-5 事件账 append 偏差说明）——观察项均不阻塞换件，属后续维护窗口事项。

**重启前置必查（执行席，非本席必补）**：
- R-1：拉起 8080 前现读 `echo %GATEWAY_WORK%` 与 `echo %GATEWAY_PROFILE%` 均为空/不存在（setdefault 不覆已在场值，残留旧 env 会压制新注入）；启动环境干净后按 `start-proxy.bat` 拉起，进程启动时间晚于搬迁时刻（现岗 66856 已满足时序，但重启换件仍须复核）。
- R-2：重启后 A-3 进程环境读回、A-4 看门狗非空表、A-5 三缓存根＋cond 命中复核（限一次提交）、A-6 四册复跑（termdom G-V5-b 转绿）一并通过，方可签「可验收 A-1..A-7」。

注：本审计结论针对「代码 diff + 搬迁落盘结果」施工后状态；A-3/A-4/A-5/A-6 的运行期读回属重启验收阶段，须由验收席在重启后独立复跑出具，不得以本件判词替代。审计通过前 8080 重启换件动作仍禁（派单纪律）；本件落盘即审计通过，R-1/R-2 为重启执行席的前置核查义务。

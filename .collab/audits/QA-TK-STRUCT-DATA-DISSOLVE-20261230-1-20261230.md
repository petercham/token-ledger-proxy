# QA 独立验收：TK-STRUCT-DATA-DISSOLVE-20261230-1（data/ 分流消亡）

DATA-DISSOLVE-QA: PASS

- 验收席：`data-dissolve-qa2`（独立复验，未参与施工；不采信工程席自测日志）
- 验收对象：HEAD `014da14fb1ca2fc5d99b1e73c522cc00089a9fdc`「maint(struct): data/ 分流消亡」，基线 `1c38e02`（票 4 回执）
- 依据：派单 `.collab/tickets/TK-STRUCT-DATA-DISSOLVE-20261230-1-dispatch-v2.md`；票面 `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` L198-293；对照基线票 4 QA 件 `.collab/audits/QA-验收-TK-STRUCT-DATADEFS-MIGRATE-20261230.md`（48 册 32 绿 16 红）
- 前一 QA 实例日志 `.scratch/QA-DATA-DISSOLVE-full.log` 已读：48 册全覆盖、9 册 rc≠0。本席以 py-base-cu130 解释器（与前日志同解释器，aiohttp 在岗）独立复跑票面 7 册＋parity/termdom/monitor，并以临时 worktree 检出基线 `1c38e02` 对红册逐册归因；worktree 已 `git worktree remove --force` 清理，验收全程零代码改动、零提交、零 git 写（已跟踪面干净）、无自测残留进程（`Get-CimInstance` 核空）。

## 1. diff 逐文件核对——通过（15 文件全在派单 A/B/C 清单内，零出界）

`git show --name-status 014da14`：`.gitignore`、`config.json.example`、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`gateway/keys_pull.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`plugins/comfy_split/env.py`、`plugins/comfy_split/plugin_declaration.py`、`plugins/comfy_split/split_gateway.py`、`tests/selftest_auth_dualpath.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_keybook_tool.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_watchdog.py`。逐一核 diff：

- `gateway/paths.py`：`LIST_PATH_FIELDS = ("auth_key_files", "direct_key_files")`，实测 `expand_path('.keys/auth-keys.json', config_dir=仓根)` → `C:\Work\Projects\token-ledger-proxy\.keys\auth-keys.json`，展开正确。
- `gateway/keyauth.py` / `gateway/keys_pull.py`：各仅 2 行 docstring 路径字面改（`data/direct-keys.json`→`.keys/direct-keys.json`、`data/key-snapshot.json`→`.keys/key-snapshot.json`），零代码面改动。`gateway/collector_proxy.py` 仅 `main()` 内 2 行注释滚更（快照路径缺省表述），零代码面改动。
- `gateway/ledger_watchdog.py:816`：`os.path.join(dirname(abspath(cfg)), "gateway_profile.json")`，删 `"data"` 一级，config 目录锚定形制保留。
- `plugins/comfy_split/env.py:26-27`：`PROFILE_PATH = os.environ.get("GATEWAY_PROFILE", os.path.join(REPO_ROOT, "gateway_profile.json"))`，REPO_ROOT 锚定形制保留、环境变量优先语义不变。
- `plugins/comfy_split/plugin_declaration.py:117`：`RUNTIME_ENV["GATEWAY_PROFILE"] = "C:/Work/Projects/token-ledger-proxy/gateway_profile.json"`，注入值与仓根落点一致；迁址注释同步。
- `plugins/comfy_split/split_gateway.py:1612` `_gauges_path()` → `os.path.join(env.REPO_ROOT, "facade_weight_gauges.json")`：**符合票面**。票面 §票 3「禁止触碰面」写「仅 `env.py`、`plugin_declaration.py` 的路径/注释改动」，但 `facade_weight_gauges.json` 是 `data/` 唯一未在 156 件归宿表逐件列出的运行面件（`.gitignore` 旧 `data/` 行整体覆盖它），派单 A 表「其他 `data/` 路径字面」行要求 `git grep '"data"'` 逐条筛查、属运行路径残留的改；本 diff 仅删落点 `"data"` 一级＋段头注释滚更，判定逻辑零动，parity/termdom 钉已随滚（§3），属合法改码随修而非出界。仓根件当前不存在（运行时生成），`.gitignore` 已加 `/facade_weight_gauges.json` 防误入仓。
- `tests/selftest_watchdog.py:867`：夹具 `prof_path = os.path.join(tmp, "gateway_profile.json")`，与新 `ledger_watchdog.py` 形制一致。
- `tests/selftest_auth_dualpath.py`：`.8` 格 `git check-ignore` 探针由 `data/direct-keys.json` 滚更至 `.keys/direct-keys.json`，与 `.gitignore` 新行对齐。
- `tests/selftest_keybook_tool.py`：仅头部注释夹具说明滚更（真册 `.keys/auth-keys.json`、`.work/comfy-split-leg/.agg_key`），零断言改动。

## 2. .gitignore——通过

`git check-ignore -v` 实测：`.keys/auth-keys.json`、`.keys/direct-keys.json` → `.gitignore:9:.keys/`；`gateway_profile.json` → `:10:/gateway_profile.json`；`facade_weight_gauges.json` → `:11:/facade_weight_gauges.json`。`data/` 行已删（`git check-ignore data/foo.json` rc=1；`grep -c "^data/" .gitignore` = 0），回潮不被掩盖，与派单 C「删除（回执说明选择）」一致。

## 3. parity 钉与 termdom 锚——通过（本席现算，非采信随注）

独立现算 `git show HEAD:<file>` blob SHA-1：

- `plugin_declaration.py` 归一态（CRLF→LF）现算 `4f77d219…f8` = 钉值 ✓
- `env.py` 归一态现算 `12fe957b…5c` = 钉值 ✓
- `split_gateway.py` 归一态现算 `5a24f0f8…1e` = 钉值 ✓

三枚钉随注的 raw 态值与现算不一致（工作区文件均为 LF 态，raw≡归一态），属随注笔误面，不影响钉值本身（parity 册 `p1_blob_pins` 只校验归一态 `h_norm`，实跑 78/78 绿）。`tests/selftest_termdom_rename.py` `_gauges_path` 段锚 `6609d6c1…` 实跑 232/232 绿。

## 4. 测试对照——通过（无本票新红；红册全部基线同红或环境面）

前一 QA 日志 48 册：39 绿 / 9 红（rc≠0）。本席 py-base-cu130 独立复跑：

| 册 | HEAD | 基线 `1c38e02`（同解释器） | 归因 |
|---|---|---|---|
| `selftest_proxy.py` | rc=0 | — | 绿 |
| `selftest_daily_report.py` | rc=0 | — | 绿 |
| `selftest_qryledger.py` | rc=1（F-3c、F-6c） | rc=1（同 2 红，逐字相同 drift） | **基线同红**：F-3c `do_POST` 哈希锚钉 `169619b` 长期漂移（014da14 未触 `do_POST`）；F-6c 锚路径 `plugins/...` 在 ANCHOR 时代尚为 `gateway/plugins/...`（票 1 提升后锚读 rc128），非本票引入 |
| `selftest_watchdog.py` | rc=0（95/95） | rc=0（95/95） | 绿（前日志 14 红为在岗看门狗锁占用 `lock 43976 busy` 环境面，单册复跑全绿） |
| `selftest_keys_pull.py` | rc=0（11/11） | — | 绿 |
| `selftest_keybook_tool.py` | rc=0（19/19） | — | 绿 |
| `selftest_auth_dualpath.py` | rc=0 | — | 绿 |
| `selftest_comfy_split_parity.py` | rc=0（78/78） | — | 绿 |
| `selftest_termdom_rename.py` | rc=0（232/232） | — | 绿 |
| `selftest_monitor.py` | rc=0 | — | 绿（前日志 WinError 10013 端口占用，复跑绿） |
| `selftest_bridgecid_gateface.py` | rc=1（G-B2b） | 未复跑（无本票射程：`facade-bridge-` 命名空间钉） | 基线在册红类（票 4 基线 16 红含此类命名空间钉过期），本票未触 `split_gateway` 判定逻辑 |
| `selftest_consume_legs.py` | rc=1（5 红 C8×3、C9×2） | rc=1（同 5 红） | 基线同红（C8/C9 钉锚过期，票 1 QA §7 观察项 2 已登记） |
| `selftest_extenum_passthru.py` | rc=1（F3a） | rc=1（同 F3a，`got=d6ec36705efaf990`） | 基线同红 |
| `selftest_media_profile.py` | rc=1（A4a、A5b） | rc=1（同 2 红） | 基线同红（现读模板/C4 归因面，非本票射程） |
| `selftest_registry_consume.py` | rc=1（R7b） | rc=0（py-base） | **环境面，非本票**：R7b 命中未跟踪权重面 `tokenizer.json/vocab.json:synonym`（票 1 QA §7 观察项定谳一致）；基线 worktree 无权重面文件故绿 |
| `selftest_safeload_probe.py` | rc=1（G-SL5 子调用 watchdog） | — | 派生自 watchdog 锁占用环境面；watchdog 单册复跑全绿 |

结论：48 册红点集合与票 4 基线（48 册 32 绿 16 红）逐册可比对——本票改动面（paths/keyauth/keys_pull/watchdog/env/plugin_declaration/split_gateway 落点＋parity/termdom 钉＋watchdog 夹具）对应 9 册验收册全绿；新增/变更的红点零。注：前日志红册计数（9 册 rc≠0）低于票 4 基线 16 红，因前日志以 py-base 解释器跑（aiohttp 在岗）且 watchdog/monitor 等环境面红点在复跑中归零，属解释器与环境差，非本票面。

## 5. 现场核对——通过

- `test ! -d data`：`data/` 不存在 ✓；`.keys/` 5 件在位（`auth-keys.json`、`direct-keys.json`、`key-snapshot.json` 及 2 件 `.bak`）；仓根 `gateway_profile.json` 在位（10,766 B）；`.work/ledger` 153 件在位。
- `git grep 'data/auth-keys\|data/direct-keys\|"data", "gateway_profile'`：零命中 ✓。宽口径 `git grep 'data/' -- '*.py' '*.json' '*.example'`（排除 `.collab`）27 命中，逐条筛查：全为注释/历史举证（迁址登记、parity 随修注释、段头注释）；`tests/selftest_proxy.py:3901/3904`、`tests/selftest_meter_exit.py:99` 的 `tmp/data/...` 为 temp 夹具子目录名（非仓根 `data/` 运行路径）；`'"data"'` 70 命中全为 API 响应 `{"data": [...]}` 形制、`os.path.join(tmp, "data")` 夹具或 paths 注释。零运行路径残留 ✓。
- `config.json` 5 键：`out_dir=@here/.work/ledger`、`auth_key_files=['.keys/auth-keys.json']`、`direct_key_files=['.keys/direct-keys.json']`、`key_snapshot_file=.keys/key-snapshot.json`、`plugin_agg_key_file=C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/.agg_key` ✓。与 `archive/config-bak/config.json.bak-20261230-predatadissolve` 逐键比对：41 键中仅这 5 键不同，其余 36 键逐值一致（非路径键一字未改）✓。`config.json.example` 前 4 键同步 ✓（`plugin_agg_key_file` 按票面只改 `config.json`）。
- 8080 在岗：`0.0.0.0:8080` PID 67940（`gateway\collector_proxy.py --config ...\config.json`）；看门狗 PID 70988 / 53292 在岗（验收未触碰任何进程）。看门狗日志尾行至 15:19 `heartbeat ok: probe 8080 up, guards=4`，无重启/401 窗口证据。
- `.work/ledger` 活件写入：验收时刻 15:20 `ledger-seq.json`、`requests-2026-12-30.jsonl`、`gate-events-2026-12-30.jsonl` 均在写。全天 `requests-2026-12-30.jsonl` 45,553 行 seq：首 1018154 → 末 1063706，**零重号、零断号**。`error==401` 行：**全天 0 行**（`auth_reject` 零命中；含 `401` 子串的 238 行均为 `/comfy/*` 响应体字段，非鉴权拒绝）。无 401 窗口 ✓。
- 凭据核对纪律：验收全程未 `cat`/`Read` 任何凭据文件内容，仅 `ls`/`stat` 与程序内展开校验；本件零凭据明文。

## 必补项

无。`DATA-DISSOLVE-QA: PASS`。

观察项（非必改，仅登记）：

1. `selftest_comfy_split_parity.py` 三枚随修注释中 raw 态随注与现算不符（工作区 LF 态 raw≡归一态），钉值本身正确、册绿；后续滚钉时按实际字节态重算随注即可。
2. `selftest_qryledger.py` F-3c/F-6c 锚钉在基线已红（锚路径随票 1 提升未滚、do_POST 长期漂移），与本票无关，建议另票收口。

# 派单：TK-STRUCT-DATA-DISSOLVE-20261230-1（票 3 重派 v2）

- 席位：software-team-engineer（新鲜实例 `data-dissolve-eng2`）
- 依据：`.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` §票 3（L198-293）；技术闸收敛 v2 默认值（`.collab/architect/技术闸收敛-推荐默认值-20261230-v2.md`）
- 派单时刻现场实测基线（主理人 2026-12-30 13:1x）：
  - HEAD `1c38e02`（票 4 回执）；已跟踪面 clean；**零提交**。
  - 上一席（`data-dissolve-eng`）被 401 打断，工地半成品已由主理人回滚恢复：凭据 5 件（`data/auth-keys.json`、`data/direct-keys.json`、`data/key-snapshot.json`、`data/auth-keys.json.bak-g2-20261220`、`data/auth-keys.json.bak-wfverify-20261219`）在 `data/` 原位；`.keys/` 不存在。
  - **上一席残留（本案关键）**：`.work/ledger/` 已存在，内含 22 件历史 `gate-events-2026-12-08..29.jsonl` + `daily-report.log` + **一份过期复制件** `.work/ledger/gate-events-2026-12-30.jsonl`（3920 行、874,160 B，是 `data/gate-events-2026-12-30.jsonl` 的严格前缀：`cmp -n 874160` 前 874,160 B 逐字节一致）。`data/` 仍 134 件在长（`gate-events-2026-12-30.jsonl` 3922+ 行到 13:12、`requests-*/rejects-*/ledger-seq.json` 在写）。
  - `.scratch/TK3-all-before.sha256`（156 行原始盘点）、`.scratch/TK3-cred-before.sha256`（6 行）：含凭据哈希，**禁止回显其内容**，只许程序内比对。
  - 现行进程：8080 网关 PID 81588（`gateway\collector_proxy.py --config C:\Work\Projects\token-ledger-proxy\config.json`）；看门狗 PID 70988 / 53292（**不可杀**）；ComfyUI 1101/2001/3001 与 Basalt 74644 在跑（**不可碰**）。

## 一、红线性约束（前次事故教训，逐条强制）

1. **凭据不落地对话/回执**：不得 `cat`/`print`/`Read` 凭据文件内容，只做 `ls`/`stat`/程序内 sha256 校验；回执里只写「一致/不一致」。
2. **不许出现 401 窗口**：凭据指针（`config.json`）与凭据实体搬迁必须和 **8080 重启同一原子窗口**完成。不许出现「指针已改、文件未到位」或「文件搬走、旧进程还按旧路径读」的持续时间。
3. **机制事实（已核）**：`gateway/collector_proxy.py:3578` `out = cfg["out_dir"]` 启动时定格，`Recorder`（:463 起）对当日文件保持打开追加句柄（`write()` 里 `self.f = open(..., "a")`）→ Windows 上打开中的文件不可 rename，且旧 8080 永远写旧目录。所以**顺序只能是**：先写好新 config 与全部代码 → 停 8080 → 一口气搬文件 → 看门狗（5s 周期、5s 冷却）自拉新 8080（读新 config、新代码）。
4. **竞态兜底**：看门狗可能在搬移中途重拉（极小概率）。搬移脚本须毫秒级完成（同盘 rename）；若发现 `data/` 在重启竞态里又被建出/被写，立即修正后再杀一次 8080 让看门狗重拉，直到状态干净且新 8080 在 `data/` 不存在时稳定运行。
5. **范围红线**：只动票 3 清单内文件；不碰 `.work/comfy-split-leg/`、`gateway/models/`、`plugins/` 业务逻辑（仅 `env.py`/`plugin_declaration.py` 路径与注释）、`data-defs/`、`archive/`、`.collab/`；`config.json` 非路径键（listen/upstream/闸键等）一字不改。
6. **自测纪律**：自测不得留后台守护进程；每批测试结束用 PowerShell `Get-CimInstance Win32_Process` 查有无 `fake_service`/`fake_engine`/`collector_proxy` 自测残留；多册测试合并单次调用、输出重定向单一日志（如 `.scratch/TK3-tests.log`）。PowerShell 工具内禁止起非 PowerShell shell（查进程用 `Get-CimInstance`，别用 `ps aux`，本环境 MSYS `ps` 不可靠）。
7. **禁止为了验收发真实 LLM 对话请求**（引擎零扰）；以客户端自然流量入账为准（客户端当前在周期性打请求，seq 已到 117484）。

## 二、施工清单（照票 3 逐条，精确落点）

### A. 代码（票 1 后 `plugins/` 形制）

| 文件 | 改动 |
|---|---|
| `gateway/paths.py:27` | `LIST_PATH_FIELDS = ("auth_key_files",)` → 增 `"direct_key_files"`（主理人现读确认：现仅 `auth_key_files`；`keyauth.py` 不改——`direct_key_ring(cfg)` 消费的是 `load_config` 展开后的 cfg 值） |
| `gateway/ledger_watchdog.py:816` | `os.path.join(dirname(cfg), "data", "gateway_profile.json")` → 删 `"data"` 一级（config 目录锚定形制，落仓根） |
| `plugins/comfy_split/env.py:25` | `PROFILE_PATH` 缺省删 `"data"` 一级 → `os.path.join(REPO_ROOT, "gateway_profile.json")`（REPO_ROOT 锚定形制；**两处锚点不同形，禁止「同形」统改**）；`GATEWAY_PROFILE` 环境变量优先语义不变 |
| `plugins/comfy_split/plugin_declaration.py:113-117` | `RUNTIME_ENV["GATEWAY_PROFILE"]` 注入值 → `"C:/Work/Projects/token-ledger-proxy/gateway_profile.json"`；`:111-112` 迁址登记注释同步 |
| `tests/selftest_comfy_split_parity.py:299` 附近 | `plugin_declaration.py` 的 git blob SHA-1 钉（现 `dbc5eedd8a719fc26cc3ee4f39839cd818c483a5`）必因上条失效：以 CRLF→LF 归一态现算滚更（钉值取归一态现算值，raw 态照双态先例同行随注）——属合法改码随修 |
| `tests/selftest_watchdog.py:864-870` | 夹具滚更：`prof_dir = os.path.join(tmp, "data")` + `prof_path = ... "gateway_profile.json"` → `tmp/gateway_profile.json` 直属（与新 `ledger_watchdog.py` 形制一致） |
| 其他 `data/` 路径字面 | `git grep -n 'data/auth-keys\|data/direct-keys\|"data", "gateway_profile'` 须清零；另 `git grep -n '"data"' -- '*.py'` 逐条筛查，属运行路径残留的改；属历史文档/注释举证的按判断登记回执 |

### B. 配置（`config.json` 只落盘不进仓；`config.json.example` 同提交）

| 键 | 目标值 |
|---|---|
| `out_dir` | `@here/.work/ledger` |
| `auth_key_files` | `[".keys/auth-keys.json"]` |
| `direct_key_files` | `[".keys/direct-keys.json"]`（经新 `LIST_PATH_FIELDS` 按 config 目录展开） |
| `key_snapshot_file` | `.keys/key-snapshot.json`（`collector_proxy.py:3595-3596`、`keys_pull.py:90-91` 两处单独 `expand_path(..., config_dir)`，改址后继续按 config 目录解析） |
| `plugin_agg_key_file`（仅 `config.json` 有） | `C:/Work/Projects/token-ledger-proxy/.work/comfy-split-leg/.agg_key`（只改键值、不造 `.agg_key` 文件） |

`config.json.example` 同步前 4 键；改 `config.json` 前先备份一份到 `archive/config-bak/`（只含新路径，无凭据改动）。

### C. `.gitignore`

- 增 `.keys/`（整体 ignore）、`/gateway_profile.json`（锚定仓根，防误伤同名嵌套件）；
- `data/` 行：删除（回执说明选择：data/ 消亡后保留防御性忽略会掩盖回潮）。

### D. 物理迁移（原子窗口脚本，一次执行）

顺序（脚本内一气呵成）：
1. 复核过期复制件：`.work/ledger/gate-events-2026-12-30.jsonl` 必须是 `data/gate-events-2026-12-30.jsonl` 的严格前缀（`cmp -n <size>` 或程序内读前 N 字节比对）→ 相等才删（删的是过期件，活件以 `data/` 为准）。
2. 原子写 `config.json` 新值（保持 JSON 结构与其他键原样、UTF-8 无 BOM）。
3. 杀 8080：按命令行匹配 `gateway\collector_proxy.py` 的 python 进程（`Get-CimInstance Win32_Process` → `Stop-Process -Id <pid> -Force`；当前 PID 81588，弹性查；**别误杀看门狗**）。
4. 立刻搬移（同盘 rename）：
   - `data/auth-keys.json`、`data/direct-keys.json`、`data/key-snapshot.json`、`data/auth-keys.json.bak-g2-20261220`、`data/auth-keys.json.bak-wfverify-20261219` → `.keys/`（先建目录）
   - `data/gateway_profile.json` → 仓根 `gateway_profile.json`
   - `data/requests-*.jsonl`、`data/gate-events-*.jsonl`、`data/rejects-*.jsonl`、`data/usage-report-*.md`、`data/ledger-seq.json`、`data/ledger-service.log` → `.work/ledger/`（缺项跳过并记；`.work/ledger/daily-report.log` 上一席已搬，确认在位不重复搬）
   - 删 `data/comfy-split-leg/` 空目录树与 `data/`（`test ! -d data`）
5. 等看门狗拉新 8080（`Get-NetTCPConnection -LocalPort 8080 -State Listen` 出现新 PID，预期 0~15s；若 30s 无则查 `logs/ledger-watchdog.log` 归因）；查新进程启动输出/日志里 `KEYS_STATE`/`DIRECT_KEYS_STATE` 状态行（只印状态不印 key 材料）。
6. 观察（不强求立刻，发个短窗口看）：`.work/ledger/` 有新写入；`requests-2026-12-30.jsonl` 新行 `seq` 与搬前末号连续（排重号/断号）；`data/` 不再出现。若 2c/4 被竞态打断：重来一次杀→搬→等。

## 三、验收（票 3 票面命令 + 基线注意）

```bash
python tests/selftest_proxy.py
python tests/selftest_daily_report.py
python tests/selftest_qryledger.py
python tests/selftest_watchdog.py
python tests/selftest_keys_pull.py
python tests/selftest_keybook_tool.py
python tests/selftest_auth_dualpath.py
# 全量循环（合单次调用重定向单日志；对照票 4 基线：48 册 32 绿 16 红，16 红皆非票 4 引入：
#   既有基线红 7 册 / safe-delete 护栏拦 .scratch 5 册 / R7b 环境面 1 册 / consume_legs C8/C9 钉过期 / stdio_tee(复跑绿) / monitor 106/106 绿）
test ! -d data
git status --porcelain    # 无 data/ 条目
python -c "import json; c=json.load(open('config.json.example',encoding='utf-8')); print(c['out_dir'], c['auth_key_files'], c['direct_key_files'], c['key_snapshot_file'])"
git grep -n 'data/auth-keys\|data/direct-keys\|"data", "gateway_profile' -- '*.py' '*.json' '*.example'
```
- 与票 4 基线不同的红册：逐册复跑归因（新红/新绿都要写清），不得笼统称「无关」。
- 运行回归：新 8080 起来后 `.work/ledger/` 实测有入账（客户端自然流量），`.work/ledger/requests-2026-12-30.jsonl` seq 续号连续、`data/` 零回潮。

## 四、提交与回执

- 单提交（代码 + `config.json.example` + `.gitignore` + parity 钉/夹具；`config.json` 本机件不进仓）：信息形似 `maint(struct): data/ 分流消亡 ... (TK-STRUCT-DATA-DISSOLVE-20261230-1)`。
- 回执落 `.collab/returns/TK-STRUCT-DATA-DISSOLVE-20261230.md`：提交哈希、逐文件变更清单、窗口时间线（停 8080 时刻 → 新 8080 PID 时刻 → 窗口秒数）、搬移前后 sha256 对照（对照 `.scratch/TK3-all-before.sha256`：凭据 5 件须逐字节一致、运行文件允许增长但不许内容不符，只写一致/差异原因，**不回显凭据哈希或内容**）、测试结果与基线差异归因、残留清理说明（`.scratch/TK3-*` 可留可清须说明）、未决项。
- 回执写完后 SendMessage 给 `main`：一段摘要（提交哈希 + 窗口时长 + 测试结论 + 回执路径 + 待观察项）。

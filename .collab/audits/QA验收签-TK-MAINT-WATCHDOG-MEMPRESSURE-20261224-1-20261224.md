# QA 验收签：TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1 看门狗内存压力兜底告警腿

- 验收席：QA `watchdog-qa`（新鲜实例，未参与本票实现）
- 被验回流件：`.collab/returns/engineer/RTN-TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1-v1.md`
- 基线 HEAD：`888bf45`（施工后未提交，工作区 diff 验收）
- 验收方式：四册独立复跑 + 静态 grep 直证 + 真 config/yaml 直读 + 最小注入行为直证；只读验收，未改任何被验文件，未 commit，未启停现网进程。
- **总判定：通过（九项验收格全绿，零红项）**

## 一、独立复跑读数（exit 均 0）

| 册 | 工程师自报 | QA 独立复跑 |
|---|---|---|
| `tests/selftest_watchdog_mem_pressure.py`（新增） | 34/0 | **34 passed, 0 failed**（exit 0） |
| `tests/selftest_watchdog.py` | 95/0 | **95 passed, 0 failed**（exit 0） |
| `tests/selftest_watchdog_heartbeat.py` | 12/0 | **12 passed, 0 failed**（exit 0） |
| `tests/selftest_watch_guard_contract.py` | 22/0 | **22 passed, 0 failed**（exit 0） |

## 二、逐项判定（票 §③ 验收格）

### ① 开关关态恒等 —— 通过

- 真 `config.json` 直读 `read_mem_pressure_settings` 返回 `(False, 5.0, 3.0, 60.0)`（缺省 false）；`mem_pressure_probe` 首行 `if not enabled ...: return`。
- `git diff -U0 gateway/ledger_watchdog.py` 删除行仅 3 行：1 行改名注释（`comfy_gateway`→`split_gateway`，属改名票既有未暂存面，非本票）+ `guard_cycle` 签名补 `mem_settings` 缺省臂 + `main()` 调用位补参；端口 DOWN 重拉腿本体字节零触，唯一插入点在端口 UP 分支 `st["fails"]=0` 之后一行 `mem_pressure_probe(...)`。

### ② 安全垫单源直证 —— 通过

- `grep -n "2048\|2\.0" gateway/ledger_watchdog.py` 零命中（exit 1）。
- 独立直读 `safety_pad_gb()` = **2.0**（2048 MiB ÷ 1024.0），路径回退至 `gateway/plugins/comfy_split/gateway_safety_lines.yaml`；`ram_floor.safe_mb.value: 2048`（yaml 行 28-29）实盘在册。
- config.json `grep -c mem_pressure` = 0，无任何内存阈值键。
- 双候选漂移复核：缺省 `gateway/gateway_safety_lines.yaml` 实盘不存在（`ls` 确认），活单在插件目录；实现 `GATEWAY_SAFETY_LINES` env 优先 → `gateway/` → `plugins/comfy_split/` 双候选，env 值逐字直返，无猜值回退（末位回退仅返回首候选路径供 stat 失败 → `None` 停用）。漂移登记成立，非红项。

### ③ 判据计数 —— 通过

- 新册夹具 ② 绿 + QA 最小独立注入：`avail=1.0 < pad=2.0` 前 2 拍零动作，第 3 拍落第一级告警 `GUARD MEM-PRESSURE: t:1999 avail=1.00GB pad=2.00GB ws=-`。

### ④ 探针全盲 fail-open —— 通过

- QA 独立注入 `system_avail_gb() → None`：零动作、无 streak 计数，落一行 `probe blind (avail read failed) - no action (fail-open)`；`safety_pad_gb() → None`：落 `safety pad unreadable ... mem patrol disabled (fail-open)` 并返回。新册夹具 ③/④ 绿。

### ⑤ 兜底动作序列 —— 通过（零重启零杀直证）

- 静态直证：`mem_pressure_action`（行 1308 起）函数体仅 `urllib.request` POST `/free`，`grep` 无 `Popen`/`launch_guarded`/`taskkill`/`subprocess`；全文件进程动作面仅原有 `launch_guarded`（行 755）与三处原 `subprocess.Popen`，内存腿零命中。
- QA 独立注入档位 `restart` 连续 3 拍：告警 → 一次 /free POST 尝试（连接拒绝被吞并归因行）→ `mem_stage=2` 待复检；复检窗内不重复触发。字段解析面保留 `restart` 值，执行腿与 `free` 恒等封顶（新册夹具 ⑤ 绿）。

### ⑥ 字段回落 —— 通过

- 真 `read_guard_roster('config.json')` 六条目（8787×2 llm、1001/1101/2001/3001 comfyui）内存字段全部 `mem_pressure_enabled=None`、`mem_pressure_action='alarm'`，3001 缺省 `alarm` 直证；新册夹具 ⑥ 绿。

### ⑦ 真实 config/yaml 解析 —— 通过

- 与回流件真 config 直证逐值一致：六条目全缺省、settings `(False, 5.0, 3.0, 60.0)`、pad `2.0`。

### ⑧ 禁动面对拍 —— 通过（两笔区分）

- `git diff --stat -- config.json gateway/split_gateway.py gateway/plugins/comfy_split/` 输出 0 行（config.json 为 gitignored 现网件，另以 grep/直读核零触）。
- 工作区另有 `gateway/collector_proxy.py`、`gateway/plugin_bootstrap.py` 两文件各 2 处注释/导入改动：独立核实为 `comfy_gateway`→`split_gateway` 改名票（TK-MAINT-COMFY-GATEWAY-RENAME-20261224-1）既有未暂存面，与本票巡检腿正交，不计入本票施工面。

### ⑨ 候裁门 —— 通过

- 阈值唯一来源 `ram_floor.safe_mb`；动作分级告警 → /free → 复检升级告警封顶、零重启；只巡 `family == "comfyui"`；连续拍 3 / 复检 60s / 采样下限 5s 均按工程选项登记（非裁定值冒充），与票尾 append 及 §②-2.1 一致。

## 三、红项与整改要求

**零红项，无整改要求。** 建议（非阻塞）：灰度第一步启用（`watchdog_mem_pressure_enabled: true`）须主理人再裁后另行入链，不在本票验收范围。

## 四、投递前对账槽行

本验收签未引用 claim 登记表内主张（全部判据以票面 §③ 与独立复跑读数为据）＝槽行义务不适用，如实申报。

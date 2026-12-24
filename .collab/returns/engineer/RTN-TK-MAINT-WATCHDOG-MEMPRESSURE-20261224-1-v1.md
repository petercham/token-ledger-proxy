# 回流件：TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1 看门狗内存压力兜底告警腿

- 票 ID：`TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1`
- 回流类型：**完成**（四型之一）
- 席位：工程师席 `watchdog-eng`（本票唯一新鲜实例）
- 基线 HEAD：`888bf45`（施工后未提交，提交由主理人另行入链）
- 施工面：仅 `gateway/ledger_watchdog.py`（在既有改名注释未暂存改动之上施工）、
  `tests/selftest_watchdog_mem_pressure.py`（新增）、`tests/selftest_watchdog.py`、
  `tests/selftest_watch_guard_contract.py`（滚更）；`config.json` 未改（gitignored
  现网件，开关缺省 false 即出厂零行为变化，启用属灰度第一步须主理人再裁）
- 零触直证：`git status --short gateway/ tests/` 仅上列五文件；`gateway/plugins/comfy_split/*`
  （含 `safety_lines.py` / `gateway_safety_lines.yaml`）、`split_gateway.py`、`h_free` /
  `h_interrupt`、现网进程零触。

## 改动面（行号为施工后现读）

`gateway/ledger_watchdog.py`：

1. `import ctypes`（顶层，行 87）——原生内存探针用。
2. `read_mem_pressure_settings`（行 274 起）：顶层热读
   `watchdog_mem_pressure_enabled`（缺省 false）、`sample_s`（缺省＝interval，
   下限 5s）、`consecutive_n`（缺省 3）、`recheck_s`（缺省 60），沿
   `_bounded` / `_bounded_range` 漏斗；config 内无任何内存阈值键。
3. `_validate_guard_item` 扩两附挂键：`mem_pressure_enabled`（缺位 None＝继承顶层，
   0/1 形制回落）、`mem_pressure_action`（`alarm`/`free`/`restart`，缺省/非法回落
   `alarm`）；破值只丢内存腿，条目本身保留。
4. `safety_pad_gb`（行 856 起）＋`_safety_lines_path`：`GATEWAY_SAFETY_LINES`
   env 优先→`gateway/gateway_safety_lines.yaml`→
   `gateway/plugins/comfy_split/gateway_safety_lines.yaml` 双候选；窄解析仅认
   `ram_floor:` 段内 `safe_mb:` 的 `value:` 整数行（容忍行尾注释），
   `/1024.0` 换 GiB；缺位/非法/≤0 → `None`；`(mtime_ns, size)` 守卫缓存。
5. `system_avail_gb`（`GlobalMemoryStatusEx`，`ullAvailPhys / 2**30`）、
   `proc_working_set_gb`（`OpenProcess` + `K32GetProcessMemoryInfo`，
   `WorkingSetSize / 2**30`）：失败全返回 `None`，纯读零打印。
6. `mem_pressure_probe` / `mem_pressure_action`（行 1198 起）：仅 `family ==
   "comfyui"` 且开关开；`st["mem_last_sample"]` 采样节流；`pad is None` 巡检腿
   停用、`avail is None` 盲拍零动作，各 `_due` 120s 节流归因；连续 N 拍超阈
   → 第一级告警 `GUARD MEM-PRESSURE: <name>:<port> avail=<x>GB pad=<y>GB
   ws=<z or ->`；档位 `free`/`restart` → 一次系统级 /free POST
   `{"unload_models": true, "free_memory": true}`（异常吞并归因），置
   `st["mem_stage"]=2`、`st["mem_action_at"]=now`；复检（recheck_s 后）不超阈
   → `_mem_reset` 清零；仍超阈且连续计数重新满 → 升级告警
   `GUARD MEM-PRESSURE ESCALATED` 封顶，`mem_stage=3`。**执行腿无任何重启 /
   杀进程调用**：`mem_pressure_action` 与 `mem_pressure_probe` 函数体无
   `Popen` / `launch_guarded` / `taskkill`（自测静态钉直证）。
7. `guard_cycle`：签名扩 `mem_settings` 缺省臂；端口 UP 分支（原 `:1021-1024`
   现读漂移后同位）在 `st["fails"]=0` 后调一次 `mem_pressure_probe`，端口
   DOWN 重拉腿字节零触；`main()` 调用位补 `read_mem_pressure_settings` 热读。

## 测试读数（本轮实跑）

| 册 | 读数 |
|---|---|
| `tests/selftest_watchdog_mem_pressure.py`（新增，34 格） | 34 passed, 0 failed |
| `tests/selftest_watchdog.py`（既有） | 95 passed, 0 failed |
| `tests/selftest_watchdog_heartbeat.py` | 12 passed, 0 failed |
| `tests/selftest_watch_guard_contract.py` | 22 passed, 0 failed |

新册夹具覆盖票 §②-3 全部六类：① 关态/llm 家族/条目级关闭零新日志零状态；
② 1 拍零动作、抖动清零、连续 N 拍恰一档告警；③ `avail=None` 零动作至多
一条归因；④ 真 yaml 读数 2.0 GiB（2048 MiB）、缺位/非整数/非正 → `None`、
pad 缺位巡检停用；⑤ alarm 档零 HTTP、free 档 POST URL+payload 全等、复检
恢复清零、复检超阈只升级告警、restart 与 free 恒等、POST 异常吞并；
⑥ 字段缺省/非法回落、3001 缺省 `alarm`、条目覆盖；⑦ settings 热读/5s
下限/坏 config 回落；静态钉：无 `2048`/`2.0` 字面量、无 psutil/yaml 导入、
动作面零进程调用。

真 config 直证：`read_guard_roster('config.json')` 六条目内存字段全部
`mem_pressure_enabled=None`、`mem_pressure_action='alarm'`；
`read_mem_pressure_settings` 返回 `(False, 5.0, 3.0, 60.0)`；
`safety_pad_gb()` 真读 `2.0`。

## 漂移登记

1. **yaml 默认路径**：票 §②-1 写缺省 `gateway/gateway_safety_lines.yaml`，
   实盘该文件不存在，活单在 `gateway/plugins/comfy_split/`（`env.py:29` 的
   HERE 是插件目录）。处置：env 优先不变，缺省改双候选（先 `gateway/` 后
   插件目录）；票面默认路径照引未改。验收夹具按现盘双候选验证。
2. **`_due` 首发语义**：`_due` 以 `holder.get(slot, 0.0)` 为基线，时钟起点
   <120 时首发不触发；探针/安全垫/升级三归因行与第一级告警补"首发即落"
   标记（`mem_*_logged` / stage 0 首发），节流档仍为 120s。行为与票
   "至多一条/120s" 判据一致（首发后 120s 内不再落）。
3. **哈希钉滚正**（合法随动，注释已记）：`_validate_guard_item`
   `a6de72aa→5a5579aa`（扩目）、`main` `b7d2f8c4→bc1af4f7`（调用位补参）；
   契约册闭集 17→19 键、导入节点 18→20（stdlib `ctypes` + 函数级
   `urllib`）。
4. **施工期自纠**（非漂移，记备查）：窄解析初版未容忍 `ram_floor:` 行尾
   注释致真 yaml 读 `None`，已修；`/free` 广播初版误用 `opener.Request`
   （应为 `urllib.request.Request`），已修；两处均在自测复跑中钉死。

## 未做 / 边界

- 未写 `config.json` 巡检开关键：灰度第一步（只开 `alarm` 档观察）须主理人
  再裁，缺省关闭状态下本腿不运行、守卫行为与改前恒等。
- WS 上限判据未设（无裁定值来源），WS 仅作告警行读数与复检回落证据。
- `restart` 档只解析不执行（in-flight 判据不可得，§〇 降格封顶）。
- 未 commit、未触现网进程；QA 席独立验收后由主理人提交入链。

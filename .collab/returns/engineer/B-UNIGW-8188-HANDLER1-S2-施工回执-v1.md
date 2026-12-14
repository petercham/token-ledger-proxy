# B-UNIGW-8188-HANDLER-20261215 S-2 施工回执 v1

- 席位＝工程席 engineer-2｜票＝`.collab/tickets/B-UNIGW-8188-HANDLER-20261215.md`（§二 S-2 ＋ §三 G-B2..G-B6）
- 序＝主理批复 2026-12-15：A→B→C→D（备份先行）→E（selftest 全绿后现场按 PID 撤）→G-B 逐格——照序执行，无跳段
- 提交＝**67f1950**（S-2 主载荷·11 files +713/−61）＋ **7ab29bb**（E 段现场咬现随修·同票载荷）
- 接续＝前序 56f9584（S-3 spike 重写＋S-1 门 handler 形状）之上续做

---

## 一、【A】契约 v2 三钉一体（在场直读·回执落笔前现读）

- `docs/backend-plugin-contract.md:82`：契约版本＝**backend-plugin/v2**（rev-BHANDLER 滚更段在 :4＝gate_kind 第五可选键＋handler 申报件删 gate_serve 键＋§五版本行 v1→v2）
- `gateway/plugin_registry.py:65`：`CONTRACT_FACE = "backend-plugin/v2"`
- `gateway/plugins/comfy_split/plugin_declaration.py:28`：`CONTRACT_ID = "backend-plugin/v2"`
- 三钉等值机检＝C-1 格在 `tests/selftest_plugin_registry.py`（G-C1＝OPS-1215-CONTRACTID-RETRO 整改腿随本票并入）＝45/45 绿
- 插件申报件 `plugin_declaration.json`：`gate_kind: "handler"`、`gate_serve` 键已删、`gate_target` 保留（虚拟口身份不变）

## 二、【B】装载腿（plugin_bootstrap.py）

- handler 臂：申报 gate_kind=handler → import runtime 模块（RUNTIME_ENV/RUNTIME_ARGS 插件自持＝批复选型 1＝bootstrap 只 setdefault＋直递＝内核零插件路径字面）→ `start_runtime()` → 注册 kind/alive/handler/loop 四门键
- 退腿：`stop_runtime()` 挂退避腿
- 现场咬现两缺陷（E 段发现·7ab29bb 修）：
  1. bridge supervisor：`run_coroutine_threadsafe` 只收协程，预建 Task 报 `TypeError: A coroutine object is required` → 改 `_spawn_bridge()` 包装协程在 loop 内 `ensure_future`
  2. 带体 POST 臂 502（`runtime_handler_failed`）：aiohttp 3.8.5 `StreamReader` 构造传 None 协议触发 `'_reading_paused'` AttributeError → 改 `_PayloadProtocolStub`（`_reading_paused=False`＋pause/resume 空桩）喂 body

## 三、【C】runtime 形状（comfy_gateway.py）

- `main()` 拆为 `_build_app` ＋ `start_runtime`/`stop_runtime`（site 形＝无 TCPSite、零监听；`main()` 保留但不启用）
- 5129 行语义腿零触（T/D/V 链、键环、facade 逻辑逐行未动——parity 51/51 佐证）
- 装载后回执在场直读（scratch 8081 实例 banner·同码同面）：
  - `[facade] runtime in-process: no TCPSite, zero listener`
  - `[plugin-bootstrap] plugin runtime loaded in-process (kind=handler door face armed, standalone process form retired)`

## 四、【D】花名册/watchdog（备份先行已做）

- 备份＝`archive/config-bak/config.json.pre-bplan-s2-20261215`
- `config.json`：删 comfy-leg 看护条目（旧 guard_services＝llm-basalt/llm-strata/comfy-1001/**comfy-leg 8189** → 新五条无 comfy-leg）；`backend_plugins[0]` 契约 v2＋gate_kind handler＋无 gate_serve
- `proxy_launch` 钉 anaconda（批复选型 2b）：cmd＝`C:\ProgramData\anaconda3\python.exe gateway\collector_proxy.py --config ...\config.json`，cwd＝仓根；`ledger_watchdog.read_proxy_launch()` 在场直读打印新 cmd/cwd 通过
- D-2 一行（`gateway/ledger_watchdog.py:1018`·租约内文件）：lock-busy 路径具名形 `duplicate launch rejected (lock {port} busy): another watchdog already runs, nothing to do pid=...`
  - 在场实测（对现持锁 43176 起第二个实例）：stdout＋logs/ledger-watchdog.log 双落在场、rc=0
- **白纸偏差①**：追票 OPS-1215-WDDEDUP ③ D-2 实际指向 `gateway/watchdog-launcher.py` 的 `already_running()`（租约外·0127407 笔已 print-only 化）；本席按租约只滚了 `ledger_watchdog.py` 锁busy行，launcher 面零触——两面对位请主理裁定是否另笔
- **白纸偏差②**：`config.json` 系 gitignored 运行件＝不进 67f1950 提交面（改动只落盘＋备份在 archive 可溯）

## 五、【E】现场滚码序列（全 selftest 绿后执行·按 PID 撤·未组杀）

1. 基线先取：8189 旧腿九面读数＋aiohttp ws 基线落 `baseline-8189.txt`
2. 按 PID 撤：55916（8189 腿）✓、52064（游丝 8188）✓、**38640 停手时报"找不到进程"＝此前已自行退出**（先撤 55916/52064 之间消亡＝如实登记）
3. 常驻看护（体内 54780）按新钉 proxy_launch 拉起 **58800**（新码首启）
4. 现场咬现带体 502 两缺陷 → 修复落 **7ab29bb** → 按 PID 撤 58800 → 看护再拉起 **23760＝现生产 8080**（新码＋钉直启）
5. 8189/8188 撤后零监听（netstat 复核在场）
- 未发生"静默重启掩盖"：每次 breakage 先 repro 定位（in-process 复现→修复→再换进程）再撤再拉

## 六、G-B1..G-B6 逐格读数

**G-B1 端口面/门表**：netstat＝8080 单监听（pid 23760 anaconda 直启·cmdline 在场直读＝钉形逐字对得上）；8189/8188/8081 零监听。门表（scratch 8081 同码实例 banner 直读）：
- `[gate-registry] gate 'comfy-split-facade' registered: kind=handler prefixes=[/prompt /history /queue /view /object_info /system_stats /free /interrupt /ws] (closed until the alive probe says otherwise)`
- `opened (the in-process runtime answered the alive probe)`
- banner 门列：`| gate comfy-split-facade [/prompt,/history,/queue,/view…]`
- **白纸**：43176/43177 锁面 bind-without-listen＝netstat 不可见（占用性由 D-2 实测 bind 被拒＋看护心跳在场反证；Windows 保留段 43178/43179 无 LISTENING 也拒 bind＝scratch 实例改用 43198/43199）

**G-B2 九前缀对基线等长**（8189 基线 vs 8080 handler 臂·全等）：

| 面 | 8189 基线 | 8080 现场 |
|---|---|---|
| GET /history | 200 json len2 `{}` | 200 json len2 |
| GET /queue | 200 json len42 | 200 json len42 |
| GET /view?nope | 200 octet-stream len0 | 200 octet-stream len0 |
| GET /object_info | 200 json len3960077 | 200 json len3960077 |
| GET /system_stats | 200 json len1200 | 200 json len1200 |
| POST /prompt（ghost 图） | 200 len96 prompt_id+node_id | 200 len96（pid 27ad9098…） |
| POST /free /interrupt | 200 len2 | 200 len2 |
| GET /history/{pid} | 200 json len192 | 200 json len192 |
| 同路径 Accept: text/event-stream | 200 json len192（同形） | 200 json len192（同形） |

- 401 形状臂：无键打封闭前缀＝内核 `_AUTH_401_BODY` len82 先行（内核 401 闸在门派发之前＝边界白纸）
- 边界臂：控制面路径（/facade_status /ports /watchlist）不在封闭集＝不进门
- **白纸**：/view 缺文件 Content-Type 双侧同为 octet-stream＝默认值一致非构造

**G-B3 ws 升级链**（最终绿·raw-socket 客户端）：
- `HTTP/1.1 101 Switching Protocols`＋`Sec-WebSocket-Accept match: True`
- 首帧 op 0x1 type=status `{'exec_info': {'queue_remaining': 0}}`；ping 回 0xa len1；close 回 0x8 code **1000**
- 对位 8189 基线（aiohttp 客户端）：101、首帧 type status、close code 1000＝同构
- **白纸③（内核 101 字面）**：aiohttp 3.8.5 客户端严格多值 Connection 检查拒内核 101（`WSServerHandshakeError: 101 message='Invalid connection header'`）＝内核 S-1 字面（主理已批形）非本票修项；浏览器/常规客户端面兼容归后续验票
- **白纸④（误报自纠）**：中途"帧永不到"系本席探针帧阅读器忽略握手余量字节＝bisect（scratch 8081＋四格矩阵）定位为探针缺陷非产品缺陷；改缓冲感知后全绿；排障期临时 debug print 已从租约文件全清（comfy_gateway.py 终 blob `9506cf0a…` 零残留）

**G-B4 SSE 面**：present-read 白纸＝**两侧均无 SSE 路由**（8189 与 8080 grep 零 SSE 路由；Accept: text/event-stream 臂双侧同为 200/json/192 同形）＝票面 SSE 格以"两侧同缺、行为一致"结案

**G-B5 具名五测＋全量**：
- gate_registry 8/8｜plugin_registry 45/45（含 C-1 三钉机检）｜watch_guard 22/22｜consume_legs 12/12｜comfy_split_parity 51/51
- 全量终跑：selftest_proxy **94/94**、selftest_watchdog **63/63**（D-2 子串在场）；日志在 `.scratch/B-UNIGW-8188-HANDLER-20261215/selftest-{proxy,watchdog}-final.log`
- **白纸⑤（timing flake）**：E 段前中一次 proxy selftest 87/94（7 枚门臂现场负载下超时）；复跑该七臂全 PASS、终跑 94/94＝时序抖动非语义红，如实登记
- 随修注滚钉：consume_legs/llm_probe C7/C8/T4 镜像白名单滚三枚（＋comfy_split 两枚 import 面）；parity PINNED blob 三枚滚至 `git hash-object` 真值（612295a6/14df6515/9506cf0a·随修注合法改码非弱化）

**G-B6 闭态/单点看护**：
- 闭态臂 in-process 实证：巡检翻转一行 `closed (upstream down (patrol probe))`＋`door_hit → None`＝落穿 config upstream（批复口径"不造 502"＝闭态非 502＝LLM 面 4xx/404 形状；502 只在门在册 handler 键缺位格）
- **白纸⑥（措辞）**：gate_registry `_gate_close` 对 kind=handler 门的关闭归因行仍打 tcp 面措辞 "upstream down (patrol probe)"＝S-1 遗留措辞注记，本票未改码
- 花名册无 comfy-leg：看护心跳现读 `guards=5`（05:40:25 热重载行 roster 六条无 comfy-leg）
- runtime 随内核重启＝实证两次：撤 58800 → 看护按钉拉起 23760（新码自动跟随）

## 七、测试键双账本 burn-after（批复 DECISIONS:877）

- 自造 raw 键 fp `c23ae479` 种入内核 `data/auth-keys.json`＋facade `data/comfy-split-leg/facade_keys.json`（双侧热读 mtime+size 守护＝8080 在场无需重启即认键）
- 用毕从备份还原：`archive/config-bak/auth-keys.json.pre-s2probe-20261215` / `facade_keys.json.pre-s2probe-20261215`
- 还原后投递前现读 sha256：auth-keys `723194b78814276f50a3dc687722c9c1a560628206b08e37de3ccf93ee501b0e`；facade_keys `d48ff5c1d615f49a513ffc3bdb1469afd24a0064acf91bac2ff49a635cb0a226`
- probekey.txt 已删（burn-after）；ghost prompt 副作用核查：closed `outcome: error`、计量行在场、queue 空＝引擎未卡

## 八、白纸偏差清单（汇总）

1. 首次提交 ce9911d 消息首字符 `@`（PowerShell 引号笔误）→ `--amend` **仅改消息**载荷逐字节不变 → 终态 67f1950；amend 系消息面非码面，commit-audit 拦的是载荷改写——如实登记此操作
2. config.json gitignored＝D 改动不在提交面（备份＋现读在案）
3. aiohttp 客户端严格拒内核 101（G-B3 白纸③）
4. 探针帧阅读器误报（G-B3 白纸④）
5. proxy selftest 87/94 一次时序抖动（G-B5 白纸⑤）
6. 38640 撤前已自行消亡
7. D-2 追票射程 vs 租约落点对位偏差（§四白纸①）
8. gate 关闭归因行 tcp 措辞用于 handler 门（G-B6 白纸⑥）
9. serve 行为过渡文案 banner `no TCPSite, zero listener`（S-2 期望态非缺陷）
10. obs-container `render_hint ... dropped` 七行＝观察面既有噪声（前序在册·本票未触）
11. Windows 保留端口段 43178/43179 拒 bind（无 LISTENING 也拒）＝scratch 换 43198/43199
12. venv 重定向桩：52948（`.venv\Scripts\python.exe` 桩）→54780（anaconda 体）＝**单一看护体**非双开；`sys.executable` 打桩路径系 `__PYVENV_LAUNCHER__` 行为

## 九、现场终态（回执落笔前现读）

- 监听面：8080 LISTENING pid **23760**（cmdline＝`C:\ProgramData\anaconda3\python.exe gateway\collector_proxy.py --config C:\Work\Projects\token-ledger-proxy\config.json`＝钉形逐字一致）；8189/8188/8081 **零监听**
- 上游面：1101（53500）/2001（53564）/3001（55304）/8787（42560）在场
- 看护树：52948（桩）→ **54780＝唯一看护体**（持锁 43176 bind-without-listen）→ 23760（其拉起）；心跳 `guards=5` cycle 在场
- 工作树：git status 无未提交代码改动（未跟踪项＝回执/前序回执件/archive 备份＝不在提交射程）
- `.scratch/B-UNIGW-8188-HANDLER-20261215/` 证据与复现脚本留存（gitignored·probekey 已删）＝烧后件请主理定清退票

## 十、投递前对账（缺槽行例外登记）

- 本回执投递前现读：项目内无 claim 登记表实例件（`.collab/**` glob `*claim*` 零命中＝本票链上未立该件）＝「投递前对账」槽行缺位＝按义务面如实登记缺槽行例外清单随件＝非静默投递；回执内全部主张以在场直读/日志/netstat/哈希四类一手读数支撑，逐条可对可驳

—— 工程席 engineer-2·回执 v1·2026-12-15

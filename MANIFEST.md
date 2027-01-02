# 清单与来源登记

发行版本：`token-ledger-proxy` 2026-11-09（2026-11-21 起更名：仓名/包名 `strata-ledger-proxy`→`token-ledger-proxy`，见 2.27 节；本次修订 2026-11-22 · rev17：看门狗引擎看护（guard_engine 四键＋engine_launch＋grace；一快捷方式拉起全套；见 2.28 节）；rev16：双后端支持（Basalt `models[].parallel` 闸解析＋监视页 `/slots` 逐槽状态＋进度条速度表退路；见 2.26 节）；rev13：日报补排队闸拦截三指标（见 2.24 节）；rev12：排队闸拦截事件独立日志（`gate-events-YYYY-MM-DD.jsonl` 决策证据流：admitted/queued/released 三形态＋临界区在飞读数＋与记账账本严格分离；见 2.23 节）；rev11a：排队闸跟随形态回流（读数源＝`strata_config` 启动配置文件定死 `parallel` 值＋mtime 守卫缓存；rev11 运行时轮询系定向拆除）；rev11：排队闸跟随引擎实际并发（`gate_follow` 开关＋后台 `/v1/status` 读数缓存＋回退链——读源已被 rev11a 回流替换）；rev10a：排队闸 v3 维护小批（入队观测即时可见＋死字段注释＋票面勘误登记）；rev10：网关侧排队闸 v3（对话请求 FIFO 准入＋SSE 等待心跳）；另含 rev9 CPU 卡型号、rev8 后补的 `config-examples/` 样例、README 踩坑登记、真机截屏配图与省钱计算器口径＋价表随包；git 仓形态，无 ZIP）
用途：给另一台机器（代号 5090）替换旧的「旁路边读引擎日志」账本链的**独立工具包**。
运行要求：本机 Python 3.13 实测通过；3.8 未实测，静态检查未见 3.9+ 专有语法（内置泛型下标 `list[...]`、`X | Y` 联合类型、match 语句等均未使用）。主链仅标准库；`psutil` 与 `nvidia-smi` 为监控增强，缺失时自动降级。目标机若用更旧版本，请先跑 `bootstrap.py --selftest` 验证。

---

## 一、文件清单

本发行版共 **35 个文件**（根目录 24 个 + `service-examples/` 3 个 + `legacy/` 3 个 + `config-examples/` 2 个 + `docs/` 3 个；下表把服务示例与兼容件各归并成一行通配登记）。逐项来源见下表，仓内条目以当次实际提交为准，不在此写死随版本变化的计数。

| 文件 | 作用 | 来源 |
|---|---|---|
| `config.json.example` | 配置模板（样例），不含任何本机绝对路径或真人姓名；`--init` 的生成源（2026-12-07 更名自 config.template.json，防 `.json` 后缀误读成现行配置） | 本包新写 |
| `bootstrap.py` | 生成配置 / 只读自检 / 跑回归自测 | 本包新写 |
| `requirements.txt` | 运行依赖真相源（唯一一条＝psutil 监控增强，fail-soft 语义与服务实际解释器对齐纪律写在文件头注释；主链零依赖不受影响）——2026-12-10「环境跟仓走」配套入仓 | 本包新写 |
| `paths.py` | 跨平台路径解析（`@here` / `@pkg` / `~` / 相对 / 绝对） | 本包新写 |
| `README.md` | 安装、验收、迁移、回滚、边界 | 本包新写 |
| `INSTALL.md`（原 `SKILL.md`，rev17j 改名+摘 frontmatter） | 仓根部署工序入口（模式判定、自检、拍板项、工序、验收、投递），人类与宿主 Agent 通用；非平台 skill 包 | 本包新写 |
| `CHANGELOG.md` | 版本改动登记（人读摘要，明细仍以本文件为准） | 本包新写 |
| `MANIFEST.md` | 本文件 | 本包新写 |
| `collector_proxy.py` | 反代 + 按 key 记账 + 硬件监控合并（日报线程已于 2026-12-14 rev17x 退役＝独立常驻进程，见 2.53 节） | 实例版副本 + 路径补丁 |
| `monitor_ext.py` | 硬件采样（GPU 含 UUID、显存/编解码利用率与每卡 PCIe 链路实测 18 列）、自带 `/monitor` `/monitor.js` `/monitor.css` `/monitor-sprite.svg` `/ext.json` `/health` 路由；**不再向任何页面注入脚本** | 实例版副本 + 2026-11-16 重构（见 2.8 / 2.9 / 2.10 节） |
| `monitor.html` | 自持监控页骨架：官方 Strata 监视页的完整复刻 + 本包硬件卡「融合视图」（状态卡 / 融合卡网格 / Context fill / Recent requests / Conversation cache），页脚自报账本工具自持页面 | 本包新写（2026-11-16，三稿重写为融合视图，见 2.9 节） |
| `monitor.js` | 监控页逻辑：每秒并发 fetch `/ext.json` + `/metrics` 双源独立容错；GPU 卡片与波形历史按 UUID 绑定、槽位号仅展示；引擎 key 读写官方同键 `localStorage["strata.apikey"]` | 本包新写（2026-11-16，三稿重写，见 2.9 节） |
| `monitor.css` | 页面样式：官方 st-* 设计令牌与组件类逐条移植为包内自有文件（深浅色两套），零运行时依赖官方 CSS | 本包新写（2026-11-16 三稿，见 2.9 节） |
| `monitor-sprite.svg` | 页面图标精灵：12 个 symbol 几何逐字拷自官方 sprite 以保视觉一致；由反代在 `/monitor-sprite.svg` 提供，本包从不加载官方 sprite | 本包新写（拷自官方素材，2026-11-16 三稿） |
| `ext.js` | 旧注入式监控脚本，仅为「官方页面尚未恢复原状」的过渡兼容保留；新部署不需要。**注意**：过渡期内它仍按 nvidia-smi 槽位号分桶历史，仍可能串卡——不修复串卡，只兜过渡显示 | 实例版副本 + 2026-11-16 跨源 API 解析（见 2.8 节），退役中 |
| `daily_report.py` | 按天日报 | 母本副本 + 路径补丁 |
| `html_report.py` | 交互式网页报表 | 母本副本 + 路径补丁 |
| `ledger_watchdog.py` | 5 秒巡检、配置热更新、立即补岗、脱离会话拉起服务 | 本机运维脚本副本 + 补丁 |
| `switch_proxy.py` | 唯一切换入口，有会话硬拒绝 | 本机运维脚本副本 + 补丁 |
| `selftest_proxy.py` | 回归自测（假上游 + 临时端口），用例数见 2.4 节 | 本机自测副本 + 补丁 |
| `selftest_watchdog.py` | 临时端口回归用例，用例数按当次实际输出报出 | 本机自测副本，未改 |
| `selftest_monitor.py` | 监控页回归用例（18 列解析 / UUID 身份 / PCIe 链路与零告警纪律 / lead 单线 PCIe 卡 / disks-net innerHTML / mx-sw 10×3 / disk rev6 与 net rev6b 卡形态 / CPU 图例与配色 / 小字基线骨架 / node 冒烟 / 路由与融合页静态资产断言），用例数按当次实际输出报出 | 本包新写（2026-11-16，三稿扩充 + 四稿扩充 + 五稿对齐 + 六稿卡重构/图例/骨架对齐，见 2.9 / 2.10 / 2.11 节） |
| `monitor.js` renderRejects 来源 IP 展示锁（INTK-0008 直修·2026-12-11）| 静态锁一枚＝js 全文针含拒绝行 ip muted 渲染串＋行结构针（colspan=9 恒五∧`const ip = r.ip` 计数 1∧四处 IDS 闭集零触）；渲染级取证＝QA node DOM smoke 实渲染读数在册（判词 QA-ACCEPT-20261211-REJIP） | 本包追加（直修随锁·纯断言） || `selftest_daily_report.py` | 日报闸统计节回归用例（fixture 驱动：A/B/C1/C2 四态 + 跨日标注 + 回填口径 + 幂等 + `--day` force + 隐私 scan + 节位 + 既有四节序不变），用例数按当次实际输出报出 | 本包新写（2026-11-19 rev13，见 2.24 节） |
| `launch/start.bat` | Windows 启动（GBK + CRLF） | 本包新写 |
| `launch/start-daily-report.bat` | Windows 日报调度常驻进程人肉入口（GBK + CRLF，`python reporting/daily_report.py --config <仓根>/config.json --loop`，零新 config 键） | 本包新写（2026-12-14 rev17x，见 2.53 节） |
| `launch/start.sh` | Linux / macOS 启动（LF） | 本包新写 |
| `service-examples/*` | 登录自启 / systemd / launchd 示例 | 本包新写 |
| `config-examples/windows-5090-single-gpu.json` | Windows 单卡终端在岗配置样例（IPv6 双栈门面 + 引擎退环回 + lock 避让改值示范） | 000 在岗实机抄录，去 `key_labels`，2026-11-17 |
| `config-examples/ubuntu-pro5000-4090-dual-gpu.json` | Linux 双卡工作站装配参考样例（双卡零配置示范，comment 内嵌降级与 systemd 口径） | 按模板缺省口径组装（非实机抄录），2026-11-17 |
| `docs/assets/monitor-hardware.png` | README 配图：`/monitor` 硬件区真机在岗实拍（浅色主题） | Edge headless 实拍 + 按内容边界裁切，2026-11-17（见 2.15 节） |
| `docs/assets/monitor-ledger.png` | README 配图：`/monitor` 账本区真机在岗实拍（最近请求含合计行、对话缓存） | 同上 |
| `api-price-table.csv` | 省钱计算器价表数据（22 款模型公开 API 牌价，含出处与峰谷/分档备注，2026-11-05 逐家官方页核验）——`html_report.py` 注释一直引用它，rev8 前未随包，本轮补入销掉悬空指针 | 母本副本（与 000 在岗 `usage/api-price-table.csv` cmp 一致），2026-11-17 |
| `docs/assets/savings-calculator.png` | README 配图：网页报表「省钱计算器」近 30天真机账本折算实拍 | Edge headless 实拍 + 裁切，2026-11-17（见 2.17 节） |
| `legacy/collector_log.py` | 旧读日志采集器（可选兼容件） | 母本副本，未改 |
| `legacy/scheduler.py` | 旧定时排程（可选兼容件） | 母本副本，未改 |
| `legacy/README.md` | 兼容件说明 | 本包新写 |

---

## 二、改动登记

下表按「相对源文件做了什么」逐项列出，不设总数（每次交付以本表实际行数为准）。所有改动均限定在路径/端口解析、可选功能降级、断连保护、归因修正与文档同步，**流式逐块转发、响应头透传、按 key 记账、`ts` 取请求开始时刻、32 MiB 记账副本上限、排队数 128、看门狗「只在端口关闭时拉起自己的子进程」、切换时「有会话硬拒绝且 `--force` 不覆盖」这些契约一律未改**。

### 2.1 移植补丁（首版相对源文件）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | `load_config()` 改走 `paths.load_config()` | `out_dir` / `web_root` 支持相对路径与占位符，配置不再写死盘符 |
| `daily_report.py` | 同上 | 单独命令行跑日报时也能解析相对路径 |
| `html_report.py` | `--config` 分支改走 `paths.load_config()`；`config.json` 位置改用配置里的真实路径 | 配置不在 `out_dir` 时也能读到人名映射 |
| `monitor_ext.py` | 去掉原文件里写死的 Windows 部署根默认值；`web_root` 为空或目录不存在时跳过页面注入，采样器照常工作 | 目标机没有该目录，页面注入必须可跳过 |
| `ledger_watchdog.py` | 默认服务脚本从「用户主目录下 WorkBuddy 技能目录」改成**本包同目录**；环境变量/配置覆盖改用 `paths.expand_path` | 目标机可能没装 WorkBuddy，包必须自包含 |
| `switch_proxy.py` | 判忙时按配置的 `out_dir` 找账本文件，不再固定在脚本旁边 | 数据目录搬走后会话检查不能失效 |
| `selftest_proxy.py` | `PROXY_SCRIPT` 从写死的绝对路径改成 `__file__` 同目录 | 自测在任何机器上都能跑 |
| `selftest_watchdog.py` | 无需改动，已是按 `__file__` 推导 | — |

### 2.2 模块动态加载兜底（首版后补）

`selftest_watchdog.py` 等用 `importlib` 从文件路径加载模块时，包目录不一定在 `sys.path`，直接 `from paths import ...` 会抛 `ModuleNotFoundError: paths`。以下模块在导入 `paths` 前各加一行 `sys.path.insert(0, HERE)`：

| 文件 | 行 | 说明 |
|---|---|---|
| `daily_report.py` | 19 | 供反代进程内日报线程以 import 方式加载 |
| `html_report.py` | 25 | 同上 |
| `ledger_watchdog.py` | 67 | 供自测以 `importlib` 加载 |
| `switch_proxy.py` | 45 | 同上 |
| `bootstrap.py` | 26（本轮补，见 2.6 节） | 清掉 P3-2：宿主用 `importlib` 从文件路径加载本文件时也能找到 `paths` |

注：`collector_proxy.py:66`、`legacy/scheduler.py:52` 也有 `sys.path.insert`，但那是**源文件自带的**、用于导入同目录监控/日报模块，**非本包新增**，不在本表登记范围内。

### 2.3 交付前修复（2026-11-09 轮）

| 文件 | 改动 | 对应项 |
|---|---|---|
| `paths.py` | `expand_path()` 收尾处：非绝对路径且无盘符时先 `os.path.join(base, s)`，纯相对路径改为相对**配置文件所在目录**解析，不再随 cwd 漂移 | 必修 1 |
| `paths.py` | 新增 `ports_from_config()`：从 config 读 `listen`（`rpartition(":")`，兼容 `[::]:端口`）与 `watchdog_lock_port`，坏配置安全回退 | 必修 2 |
| `ledger_watchdog.py` | `--port` / `--lock-port` 默认改 `None`；`main()` 在日志与 `port_is_up()` 之前用 `ports_from_config()` 补齐，显式 CLI 值优先（自测传参不受影响） | 必修 2 |
| `switch_proxy.py` | `main()` 用 `global` 从 config 重绑 `PROXY_PORT` / `WATCHDOG_LOCK_PORT`；`port_up()` 默认值改为**调用时**解析，避免函数定义时固化 8080 | 必修 2 |
| `config.template.json` | 新增 `watchdog_lock_port`；`comment` 说明端口自动跟随、两锁端口须不同、相对路径语义 | 必修 2 |
| `README.md` | 第三步表格补 `watchdog_lock_port` 与「只改 listen 一处」说明；第 11 行改为不依赖外部升级说明文档的自包含说明；补物理硬盘清单的平台差异 | 必修 2 / 3 |
| `MANIFEST.md` | 本节重写、运行要求改为如实口径 | 必修 3 |
| `monitor_ext.py` | `_smi_exe()` 去掉最后一个盘符字面量：`SystemRoot` 为空直接返回 `nvidia-smi`，行为不变 | 必修 4 |
| `collector_proxy.py` | 单实例锁默认值改为 `43177`，与模板一致（原默认值与模板不符） | 必修 4 |
| `collector_proxy.py` | `do_GET` 上游异常分支加 `responded` 保护：已发出响应头时只 `close_connection`，不再追加第二个 502 | 可选（低风险） |
| `README.md` | `key_labels` 示例换成虚构指纹 `01234567` / `abcdef01`，注明须用 `--fp` 实算；全包 4 个真实指纹与 4 个真人姓名 0 命中 | 必修 A |
| `README.md` | 第四节标题与条目如实化：网页报表标注「需手动生成/刷新」，验收清单第 6 条拆成日报 / 网页报表两条独立命令，§八表格增一行网页报表命令 | 必修 B |
| `html_report.py` | 页脚「每天 0 点日报链自动刷新」改为「由 html_report.py 生成 · 手动重跑可刷新」 | 必修 B |
| `README.md` | 启动表「长期运行建议」改为「**生产必须**装 service-examples 自启件」，`start.sh` / `start.bat` 标注仅交互式试跑；第九节新增第 7 条会话消失边界；第五节新增第 8 条关终端后自检 | 必修 C |
| `start.sh` | 顶部注释与 echo 提示加醒目告示：前台 `exec`，关终端 / SSH 断开服务即消失，生产必须装自启件 | 必修 C |
| `ledger_watchdog.py` | `launch_ledger()` 的 `subprocess.Popen`：POSIX 分支加 `start_new_session=True` 让子进程脱离终端会话、不受 SIGHUP 连带；Windows 仍只传 creationflags | 必修 C |
| `switch_proxy.py` | `report()` / `do_switch()` / argparse 里的端口提示由写死 `8080` 改为按 `PROXY_PORT` 动态显示 | 交付前一致性（额外） |
| `MANIFEST.md` | 第三节去掉「8 处」写死计数；第五节扫描断言改为「所有 .py 代码零硬编码；文档以占位方式描述来源」 | 必修 D |

### 2.4 按 key 归因修复（2026-11-11 轮）

| 文件 | 改动 | 对应项 |
|---|---|---|
| `collector_proxy.py` | 新增 `key_identity(headers, cfg)` 返回 `(tag, fp)`：先 `raw.strip()`，再用 `raw[:7].lower() == "bearer "` 剥前缀，使 `Bearer` / `bearer` / `BEARER` 按 RFC 7235 大小写不敏感地归一；`key_tag()` 保留为向后兼容 wrapper | A（真 bug） |
| `collector_proxy.py` | 账本 `rec` 构造改为一次 `tag, fp = key_identity(...)`，不重复算 hash；新增 `fp` 字段（8 位小写 hex 或 `none`），原始指纹永久留存，便于事后拆分 / 追查撞码 | A |
| `selftest_proxy.py` | 新增归因用例：`Bearer` / `bearer` 同 `key`+`fp`、混合大小写 `BEARER` 同 `key`+`fp`、`x-api-key` 的 chat 请求记录合法 `fp`、全量账本行 `fp` 格式校验（含无 key 的 `none` 行）；用例数按当次实际输出报出，不写死 | B |
| `bootstrap.py` | 新增 `import re`；`do_check()` 在 `web_root` 之后新增**纯读取**的 `key_labels` 校验：键须 8 位小写 hex（大写判不合格并提示改小写）、值须非空字符串、两指纹映射同一姓名仅 warn、缺失/空 `{}` warn | C |
| `bootstrap.py` | 清掉审计残留 R-3：`lock_port` 与 `watchdog_lock_port` 相同 → `fails.append` | C |
| `README.md` | 第三节补三个坑（`--fp` 算裸 key 别带 `Bearer `、空 `key_labels` 显示 8 位码看似撞车、同姓名合并不可从历史拆开）；第四节字段清单加入 `fp` 并说明不影响出报表；第五节第 3 条验收补 `fp`；第九节新增第 8 条「32 位空间可能撞码、保留 `fp` 便于发现、不做自动碰撞检测」 | D |
| `daily_report.py` / `html_report.py` | **已核查、未改**：两者均按 `r.get("key")` 分组，代码里没有对账本字段做白名单或严格集合断言（`CANON_INT` 只是 `rec.setdefault` 的整型字段），新增 `fp` 不影响出日报 / 网页报表 | A（核查） |
| `MANIFEST.md` | 本文件新增 2.4 节；第一节 `selftest_proxy.py` 用例数不再写死；第五节补「按实际用例数报出」口径 | E |

**回归自测用例数口径**：两套均以 `RESULTS` / `PASS`/`FAIL` 实际计数输出，文档**不写死具体用例数**；每轮增减用例以当次输出为准。交付包内 `selftest_watchdog.py` 与生产 `usage/selftest_watchdog.py` 各按自身当次输出分别报出（生产版另含端口解析与 `--lock-wait` 接管用例，两者数量可以不同）。

### 2.5 文档层重构（docs-r2，2026-11-12）

| 文件 | 改动 | 说明 |
|---|---|---|
| `SKILL.md` | 新增：宿主 Agent 部署工序入口（frontmatter `name: strata-ledger-deploy`；含触发条件、模式判定表、三条前置自检、必问人类拍板项、编号工序、验收判据、运维与故障、边界与债、每日投递工序） | 内容全部取自本包既有事实（README / MANIFEST / legacy README），未发明新能力 |
| `CHANGELOG.md` | 新增：倒序登记 v1（2026-11-09）、rev（2026-11-11）、docs-r2（2026-11-12）三轮 | 人读摘要，逐项明细仍以本文件第二节为准 |
| `README.md` | 仅在顶部引言后插入「Agent 部署入口」短小节（3 行），其余内容一字未动 | 指引宿主 Agent 直接按 `SKILL.md` 执行 |
| `MANIFEST.md` | 第一节登记两个新文件；本小节；「发行版本」行修订日期更新为 2026-11-12 | — |

**本次为纯文档层改动，未改任何 `.py` / `.bat` / `.sh` / 配置模板**：所有运行件（`collector_proxy.py`、`daily_report.py`、`ledger_watchdog.py`、`switch_proxy.py`、`bootstrap.py`、`paths.py`、`monitor_ext.py`、`ext.js`、`html_report.py`、`selftest_*.py`、`legacy/*`、`service-examples/*`、`config.template.json`、`start.bat`、`start.sh`）本轮零改动，上文登记的契约不变量（流式逐块转发、响应头透传、按 key 记账、`ts` 取请求开始时刻、32 MiB 记账副本上限、排队数 128、看门狗「只在端口关闭时拉起自己的子进程」、切换「有会话硬拒绝且 `--force` 不覆盖」）全部未动。

**生产母本同步（只改文件，绝不重启）**：用户主目录下 WorkBuddy 技能目录里的 `collector_proxy.py` 已按 A 的两处改动同步；生产数据目录里的 `selftest_proxy.py` 与本包版同构（唯一差异是 `PROXY_SCRIPT` 写死为生产脚本绝对路径），已同步加等价用例并在临时端口跑通。11-11 轮当时 **磁盘代码已更新 ≠ 进程已生效**，已注明 8080 常驻进程仍加载修改前的模块、需等无会话窗口按纪律走 `switch_proxy.py`。此后主理人已于 **2026-11-12 20:19** 完成切换，**11-11 归因修复版在生产 8080 上实证生效**；本轮（见 2.6 节）又把看门狗磁盘代码两边对齐，但**看门狗进程仍待主理人在无会话窗口自行交接**。本轮全程未启动、未停止、未重启、未连接、未占用任何生产服务端口。

### 2.6 看门狗对齐 / 自启接管 / 重打包（2026-11-12 轮）

本轮把「交付包 / 生产看门狗 / 开机自启」三条线一次对齐并重新打包。生产改动**只改磁盘文件，未重启任何进程**。

| 文件 | 改动 | 对应项 |
|---|---|---|
| 生产 `usage/ledger_watchdog.py` | 新增**自包含** `ports_from_config(path, default_port=8080, default_lock_port=43176)`，语义与包内 `paths.py` 的 `ports_from_config()` 一致，但**不 `import paths`**（`usage/` 目录没有该文件，须保持单文件自包含） | A |
| 生产 `usage/ledger_watchdog.py` | `parse_args()` 的 `--port` / `--lock-port` 默认改 `None`，help 写明默认跟随 `config.json`；`main()` 在 `args.config` 规范化之后、任何日志与 `port_is_up()` 之前用 `ports_from_config()` 补齐，显式 CLI 参数始终优先 | A |
| 生产 `usage/ledger_watchdog.py` | `launch_ledger()` 的 `subprocess.Popen` 改 `popen_kwargs` 字典：Windows 分支保留 `creationflags`，POSIX 分支加 `start_new_session=True` | A |
| 生产 `usage/ledger_watchdog.py` | **未改**：`resolve_collector()` 默认路径仍落到用户主目录下 WorkBuddy 技能目录；`--lock-wait` 候补接管锁循环一字未动 | A（保持） |
| 生产 `usage/selftest_watchdog.py` | 新增端口解析与接管用例：`ports_from_config()` 六种配置形状（正常 / `[::]:端口` / 坏 JSON / 端口非数字 / 缺 `watchdog_lock_port` / 非 dict）与进程级「config `listen` 跟随」「显式 `--port`/`--lock-port` 优先」「`--lock-wait` 候补接管」；原有回归用例逐字保留，用例数按当次实际输出报出 | B |
| 启动夹 `Strata ledger watchdog.vbs` | `sh.Run` 命令行末尾给 `ledger_watchdog.py` 追加 `--lock-wait 86400`，登录副本改为热备候补、旧看门狗退出后零缝隙接管；英文注释写清原因，纯 ASCII + CRLF；`python.exe` 与脚本路径未改 | C |
| `service-examples/Strata ledger watchdog.vbs` | 同步 `--lock-wait 86400` 写法与英文注释；清掉 P3-5：中文注释改纯 ASCII、UTF-8/LF 改 ASCII/CRLF（GBK 友好），可执行语句全 ASCII | C |
| `bootstrap.py` | 顶部 `HERE` 定义后加 `sys.path.insert(0, HERE)` 兜底，清掉 P3-2（`importlib` 从文件路径加载时 `ModuleNotFoundError: paths`） | D |
| `README.md` | 第三节补第 4 个坑（畸形 `Authorization: Bearer ` 记成陌生 8 位指纹而非 `none`，有意为之，便于发现配错客户端）；第九节第 3 条同步边界；第二节补 VBS `--lock-wait` 候补接管说明 | D |
| `MANIFEST.md` | 本文件：第一节文件总数口径改 24 且不写死、清掉写死用例数（P3-4）、2.2 节补登记 `bootstrap.py`、修正 2.5 节「生产 8080 仍跑旧代码」过时断言、新增本小节 | D |
| `CHANGELOG.md` | 新增 2026-11-12 记录，写明本轮改动与生产进程状态 | D |
| `strata-ledger-proxy-2026-11-12.zip` | 重打包为 **24 文件**版，保留 11-09 / 11-11 两个旧 ZIP | D |

**生产进程状态（如实）**：生产 `8080` 已于 2026-11-12 20:19 切换到 11-11 归因修复版并实证生效（由主理人完成，本席未参与）；本轮**看门狗磁盘代码已对齐但进程未重启、未交接**，待主理人在无会话窗口自行完成。本轮全程未启动 / 停止 / 重启 / 连接 / 占用 `8080` / `8787` / `20003`。

**P3-6 处理**：`selftest_watchdog.py` 仍用固定临时端口（`19080` / `43976` 及本轮新增的 `19xxx` / `43xxx` 高位端口），未改成绑定端口 0 取空闲端口。评估：临时端口均取自高位段、且每次运行在全新临时目录，端口冲突概率低，**保留为已知低风险**，本轮不改动，避免牵动原有 16 个已验证用例。

---

### 2.7 终版修正（2026-11-12 晚 · Windows 自启示例静默失败）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `service-examples/Strata ledger watchdog.vbs` | 注释改为「VBS 留在包目录、启动夹只放快捷方式」；可执行语句不再经额外的命令处理器中转，用 `Chr(34)` 拼引号，并支持 `STRATA_PYTHON` 环境变量覆盖解释器（回退 `python`） | 原注释让人把 VBS 复制进启动夹，而脚本按自身目录找 `ledger_watchdog.py`；复制后目录变成启动夹、主程序找不到且静默失败。快捷方式不改变脚本的真实路径 |
| `README.md` | 第二节平台表格、启动逻辑段、第九节第 7 条同步改成「启动夹放快捷方式」，补原因与 `STRATA_PYTHON` 用法 | 文档不能继续把人往坑里带 |
| `SKILL.md` | 第 6 步 Windows 行与紧随的说明同步 | 宿主 Agent 按 SKILL 执行，口径必须一致 |
| `CHANGELOG.md` / 本文件 | 新增本轮人读摘要与本节 | 改动可追溯 |

不变项：包内所有 `.py`、`config.template.json`、`start.bat`、`start.sh` 一字未改；`--lock-wait 86400` 候补接管参数保留；VBS 仍为纯 ASCII + CRLF、引号成对；本轮未启动 / 停止 / 重启 / 连接 / 占用任何生产服务端口。

---

### 2.8 监控页重构：自持独立页，按 UUID 绑卡（2026-11-16 轮）

重构动机（生产实证缺陷）：官方页注入混合体把 Pro5000 的负载波形画到 4090 卡片上。根因在旧 `ext.js`：波形历史按 nvidia-smi 的 `index` 存、卡片标签按卡名重建，而本机槽位序会漂（历史事故：gpu:0 错落 4090 时 decode 210→13.7 tok/s；开机计划任务还会 disable→enable 4090）。本机铁律：判卡一律 UUID/卡名，槽位号不作身份判据。用户已拍板**彻底弃用官方 webui 集成**。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor_ext.py` | `GPU_QUERY` 10 列 → 14 列（新增 `uuid,utilization.memory,utilization.encoder,utilization.decoder`；**11-16 二稿更正**：首稿写的 `encoder.utilization/decoder.utilization` 在 621.24 驱动下让整条 nvidia-smi 查询 rc=2 失败、所有显卡消失，已换成驱动实证可用的名字）；解析改 `parse_gpu_csv()`：csv 模块 + `skipinitialspace`（卡名含逗号不串列）、不足 14 列整行丢弃（旧驱动不得错位填值）、缺 UUID 退卡名身份（绝不退 index）；每行 JSON 新增 `uuid/mem_util/enc_util/dec_util` | 身份必须稳定；旧口径把波形画到别的卡上 |
| `monitor_ext.py` | **删除 `attach()` / `pages()` / `Watcher` / `_write()` / `MARK` / `SCRIPT` / `ELEMENT` / `PAGE_GLOBS` 整套注入机制**；`start()` 不再起 Watcher；`web_root` 配置字段弃用（留着不报错） | 本工具不再写任何它不拥有的页面 |
| `monitor_ext.py` | `answer()` 新增 `/monitor`（回 `monitor.html`）与 `/monitor.js`（回 `monitor.js`）两个自持路由；`/ext.js` 保留为退役过渡 shim；`/ext.json`、`/health`、`/` 不认领等语义不变 | 页面结构与数据接口分离，页面归本包所有 |
| `monitor.html` / `monitor.js` | 新增自包含页面与脚本：卡片排布 Speed→GPU→RAM→Disk→Net 风格（大数字+副行+180 点 1s sparkline），100% 自写、零第三方、内联 CSS、深浅色跟随 `prefers-color-scheme`；GPU 卡片与波形历史一律按 `uuid` 绑定（DOM id 由 uuid 哈希），uuid 消失时卡片与历史一并移除；GPU 主数字=SM util，副行含显存 used/total、显存/编码/解码利用率、温度、功率/限、SM 时钟、驱动模式，标题显示卡名+驱动模式+`#index`（标注仅展示） | 修根因：槽位号不可作身份 |
| `collector_proxy.py` | 仅 docstring 与一行启动提示改口径（监控页在 `/monitor`）；代码接线未动（`_monitor_ext.answer()` / `start()` 签名不变） | 最小改动 |
| `ext.js` | 数据源解析改为按 `document.currentScript` 的 src 推断 origin（跨源加载时也能读到反代的 `/ext.json`，反代对 `/ext.json` 发 `Access-Control-Allow-Origin: *`；同源加载行为不变，仍是 `""`） | 官方控制台页在 :8787、`/ext.json` 在反代端口，过渡期跨源取数必须可用 |
| `selftest_monitor.py` | 新增 21 个用例（本轮实测 21/21 PASS）：14 列解析、N/A→None、短行丢弃、带引号逗号卡名、缺 UUID 退卡名、**index 0/1 互换而 UUID 稳定→身份不串卡**、注入机制确认已删、`/monitor` `/monitor.js` 内容与路由、`/` 不认领、临时端口 19091 最小服务 HTTP 级断言 | 防回归 |
| `bootstrap.py` | `REQUIRED` 加 `monitor.html` `monitor.js` `selftest_monitor.py`（13 项）；`--check` 的 `web_root` 提示改为「已弃用，监控页自带 /monitor」；`--selftest` 跑三套 | 口径一致 |
| `config.template.json` | `comment` 重写：web_root 弃用说明 + 监控页地址 + 按卡身份绑定说明 | 模板不把人往坑里带 |
| `README.md` | 第二节配置表 `web_root` 行移除并注明弃用；第五节第 5 条改为打开 `/monitor`；第六节整节重写（自持页 + UUID 绑定 + 6.1 从旧注入式升级的一次性操作：重启一次走 `switch_proxy.py`、给 `index.html.orig` 恢复命令（不执行）、旧 `ext.js` 退役路径）；自测口径改三套 | 部署说明必须如实 |
| `SKILL.md` | 第 3 步 `web_root` 口径、验收第 5 条 `/monitor`、`--selftest` 三套口径同步 | Agent 工序与人类文档一致 |

**11-16 二稿补修（工程复核后，同一轮登记）**：①`monitor_ext.py` `GPU_QUERY` 编解码字段名改驱动实证名（见上表，真 bug）；②`selftest_monitor.py` 对字段名断言收紧（断言含 `utilization.encoder/utilization.decoder` 且不含旧名）；③`CHANGELOG.md` 更正 11-12 段不存在的 `archive/` 回滚件说法；④`README.md` 第八节 / `SKILL.md` 运维段 / 本节补**看门狗划界**：本包 `ledger_watchdog.py` 只守护本包记账反代（`listen` 端口），Strata 官方引擎壳（`terminal/serve/server.py`）自带引擎进程看护，与本包看门狗无关、不碰不依赖；⑤`bootstrap.py` docstring 与用法行「两套」改「三套」、本节第五节「两套回归」改三套；⑥`README.md` 6.1 第 3 条补「旧注入页过渡期仍按槽位分桶、仍可能串卡」提示，第六节补 `/monitor` 自身故障退回路径（退旧 ZIP 整包；shim 不兜 /monitor 故障）。

**契约不变量未动**：流式逐块转发、响应头透传、按 key 记账、`ts` 取请求开始时刻、32 MiB 副本上限、排队 128、看门狗「只在端口关闭时拉起自己的子进程」、切换「有会话硬拒绝且 `--force` 不覆盖」。`/ext.json` 只增字段（`uuid/mem_util/enc_util/dec_util/gpu_query_fields`），向后兼容：旧 `ext.js` 过渡期照常渲染。

**生产侧待办（本轮不执行，README 6.1 已给命令）**：生产 `terminal/serve/web/index.html` 里已注入的 `<script src="/ext.js">` 与 `<!-- monitor-ext -->` 需从同目录 `index.html.orig` 恢复；8080 记账反代需按切换纪律（先 `switch_proxy.py --check` 无人在线）重启一次才吃到新代码。本轮未启动 / 停止 / 重启 / 连接 / 占用任何生产服务端口。

---

### 2.9 监视页三稿：官方监视页完整复刻 + 硬件卡融合视图（2026-11-16 三稿）

升级动机（用户拍板终极形态）：把二稿的「简单自持卡片页」重写为「官方 Strata 监视页的完整复刻 + 本包硬件卡」融合视图——视觉与之前寄宿在官方页的形态一致，但页面、CSS、图标、数据请求、渲染全部是本包自有文件，零注入、零依赖官方页 DOM / CSS / sprite。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor.css` | **新增**：官方 `tokens.css` 全套 `--st-*` 设计令牌（light/dark 两套，accent 等同值）、`components.css` 组件类子集（st-card / st-metric__* / st-progress / st-gauge / st-table / st-badge / st-btn / st-input）、`app.css` 监视布局段，逐条移植为包内自有文件；字体退系统栈（官方 Outfit woff2 不拷） | 视觉一致但运行时零依赖官方 CSS 文件 |
| `monitor-sprite.svg` | **新增**：从官方 sprite.svg 逐字提取页面用到的 12 个 symbol（gauge/gpu/layers/thermometer/bolt/link/cpu/disk/memory/experts/sun/moon）；文件头注释自报出处 | 图标几何一致但本包从不加载官方 sprite |
| `monitor.html` | 重写为融合视图骨架：`mx-header`（含 `#mx-status` 断源指示 + 主题按钮，主题读写官方同键 `strata.theme`）；模型状态卡（6 中文徽章 + 进度条）；`#metrics` 融合卡网格；Context fill 卡（环形仪表 dasharray/rotate 同官方 + Experts in VRAM / System RAM / GPU temperature 三条进度）；Recent requests 表 9 列（中文表头）+ totals；Conversation cache 卡；`#apikey-row` 小输入框（401/缺 key 时出现）；页脚自报「本页为 Strata 账本工具自持页面…不加载其他网站资源」 | 页面结构照官方监视页复刻，内容归本包所有 |
| `monitor.js` | 重写：每秒 `Promise.all` 并发 fetch `/ext.json`（本包硬件采样）与 `/metrics`（反代原样转发引擎 8787），两源独立容错、任一失败只影响自己半边渲染；渲染函数对照官方 app.js 口径：renderState（徽章点亮条件同官方）、renderSpeed（tok_s 主曲线 + prefill 副曲线，波形优先引擎 `history` 数组、无则本地 180 点缓冲）、renderCpu（`/metrics` 有 `hardware.cpu` 才画）、renderGpus（每卡按 **uuid** 绑卡与历史、index 仅展示、含显存/显存利用率/编码/解码/温度/功率/SM 时钟——不含官方单卡 load/VRAM 重复卡）、renderRam（`/ext.json` 含 swap）、renderDisks/renderNet（每物理盘、每已连接网卡 + 合计行）、renderCtx（ctx 环表 + 三条进度，双源混用）、renderRequests（9 列 + badge 映射 + hit_rate/PCIe/prefill 速率 + totals + 「全部」开关走 `/metrics?requests=all`）、renderConvCache；引擎 key 读写官方同键 `localStorage["strata.apikey"]`（JSON 字符串口径同官方 app.js），401/403 触发页面输入框存回同键；每张网格卡带 `data-mx-section`，`pruneSection()` 只清本区卡防跨区误删 | 融合数据来自两个源且必须互不拖垮；GPU 身份 UUID 契约不得回归 |
| `monitor_ext.py` | **唯一 py 改动**：`answer()` 增两条静态路由 `/monitor.css`（text/css）与 `/monitor-sprite.svg`（image/svg+xml），均走既有 `_read_asset()`（每请求现读磁盘，改静态资产不需重启 8080；此 py 改动上线需按切换纪律重启窗口，时机主理人定）。采样器 / 14 列 GPU_QUERY / `parse_gpu_csv()` / `start()` 签名一行未动 | 路由是唯一必须过 py 的部分；契约不变量全部保留 |
| `selftest_monitor.py` | 第 7 段断言改为融合页元素（`id="metrics"` / state-badges / ctx-fill / req-body / cc-card / `/monitor.css` / `/monitor-sprite.svg` 引用、页面不含 `web/sprite.svg` / `app.css` / `components.css`、js 含 `strata.apikey` 与 `/metrics`、css 含 `--st-accent`、sprite 含 8 个被引用 symbol）；HTTP 段新增 `/monitor.css`（text/css）与 `/monitor-sprite.svg`（svg content-type + 非空 body）用例；docstring 同步。用例数按当次实际输出报出 | 静态资产与「零官方依赖」是可自动化的断言 |
| `bootstrap.py` | `REQUIRED` 加 `monitor.css`、`monitor-sprite.svg`（13 → 15 项）：静态资产齐全断言落在装机自检 | 缺文件在 `--check` 就能看到而不是页面 404 |

**未动清单（三稿）**：GPU 采样线程、14 列契约与字段名、`parse_gpu_csv()`、`/ext.json` 结构、`collector_proxy.py`（反代本来就把 `/metrics` 原样转发引擎）、看门狗、切换纪律、记账主链、`ext.js` shim。官方 `terminal/serve/web/` 下任何文件未写。ZIP 未重打（打包由主理人统一做）。

**生产上线提醒（本包不代做）**：`monitor_ext.py` 的两条新路由需 8080 按切换纪律（先 `switch_proxy.py --check` 无人在线）重启一次才生效；`monitor.html/css/js/sprite` 四个静态资产本身是每请求现读磁盘，路由生效后替换即时可见、无需再重启。

---

### 2.10 监视页四稿：每卡 PCIe 链路字段 + 每卡多色实时线路波形（2026-11-16 四稿）

动机（用户指令，同日口径修订覆盖首版告警设计）：融合页此前只有一张来自引擎 `/metrics` 的 "PCIe" 卡，只描述引擎所用那张卡（Pro5000）；4090 实际 Gen4 ×8 在页面完全看不到。**用户修订口径**：本机 ×8 就是稳态正常值（7950X 平台双卡各 8 lane），Gen/宽度只作**中性信息展示，不做任何退化告警/红标**；展示形态 = 一张 PCIe 卡、每 GPU 一条彩色实时线路波形、图例标注卡名 + 链路规格 + 当前吞吐。首版实现过的退化徽章机制已全部移除，selftest 断言其不再出现。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor_ext.py` | `GPU_QUERY` 追加 4 列 `pcie.link.gen.current,pcie.link.width.current,pcie.link.gen.max,pcie.link.width.max`（14→18）；`GPU_FIELDS` 14→18；`parse_gpu_csv()` 新增 key `pcie_gen/pcie_width/pcie_gen_max/pcie_width_max`（`_num()` 容错 N/A；「不足 `GPU_FIELDS` 列整行丢弃」规则保留——旧 14 列形态同样被丢弃）。**每卡吞吐**：621.24 驱动无 `pcie.throughput.tx/rx` 查询字段（真机 rc=2 实证），改用 `nvidia-smi dmon -s t -c 2` 读 rxpci/txpci MB/s（取最后一行=完整 1s 窗样本），新增 `parse_dmon_txrx()` + `gpu_txrx_sample()`；采样线程 GPU tick 上**同 tick 按枚举序**与 uuid 配对写入每卡 `pcie_rx_mb/pcie_tx_mb`（跨 tick 身份一律 uuid 的契约不变）；`/ext.json` 顶层新增 `pcie_txrx_supported`（dmon 不可用时页面显示「不支持」） | dmon 单次 ~1.4s 在采样线程内跑，不阻塞反代与 /ext.json；引擎 `/metrics` 的 gpu_pcie_rx_mb 只描述引擎所用那张卡，不能当通用每卡数据源 |
| `monitor.js` | 顶部 PCIe 卡升级为「PCIe 线路」多序列图：`drawMultiSpark()` 每 GPU 一条固定色板线（6 色板，深浅色主题都可读），`hist.pcie[uuid]` 按 uuid 绑历史（卡消失清历史，与 GPU 卡同契约）；图例每卡一行 `卡名 · Gen5 ×8 · 360 MB/s`（纯文字，无 warn/danger tone）；引擎 `/metrics` rx 作「引擎侧实测」一条并入同图。GPU 卡副行加**中性** `PCIe Gen5 ×8` 文字段。首版的退化徽章机制（`badgeSlot`/`mx-badge--danger`/degraded 判据）**已全部移除** | 用户口径：×8 稳态正常、空闲降代 Gen1 也正常，不告警 |
| `monitor.css` | 新增 `.mx-legend`/`.mx-legend__row`（中性图例行，10×3px 色块与波形同色）；首版 `.mx-bdg`/`.mx-badge--danger` 已删除 | 样式表零告警元素 |
| `selftest_monitor.py` | 假 CSV 全部改 18 列（4090 行是空闲 Gen1 样本，按中性数据断言）；新用例：4 个 PCIe key 解析、链路字段中性断言、`GPU_QUERY` 含 4 条 pcie 查询且 `GPU_FIELDS==18`、**旧 14 列形态整行丢弃**、`parse_dmon_txrx()`（末行样本覆盖/垃圾行跳过/空输出）、js 含多序列渲染（`drawMultiSpark`/`SERIES_COLORS`/`mx-legend__row`/`pcie_rx_mb`）且**零告警残留**（`mx-badge--danger`/`degraded`/`badgeSlot` 必须缺席） | 防回归 + 防告警设计复活 |

**真机实证（621.24 驱动，只读）**：链路查询 rc=0——Pro5000 当前 Gen5 ×8 / max Gen5 ×16，4090 当前 Gen1 ×8（空闲降代）/ max Gen4 ×16，代码不写死代际；`pcie.throughput.tx/rx` 查询字段不存在（rc=2）→ 走 dmon 兜底；`dmon -s t` 可用：两卡 rxpci/txpci 有值（空载 Pro5000 rx≈0-19/tx≈3-303 MB/s、4090 全 0），采样线程集成后同 tick 配对实证写入成功。

**显示规则基线（主理人在生产副本热修，包内已同版，selftest 锁死不回归）**：GPU 卡标题只留卡名 + `#槽位`（无模式徽章）；大数字 = `util%` 后接模式徽章（`height:20px`，不再写 "% SM"、模式不挤标题）；卡图标统一走 `cardHtml opts.icon`，label 不带图标（修双图标偏右）。2026-11-16 晚实证：生产 `~\.workbuddy\skills\token-ledger\scripts\` 与包内 monitor.js/css/html/sprite/monitor_ext/collector_proxy/ext.js/paths.py **逐字节一致**——该目录即 8080 生产加载目录（热读），两边无版本落差；基线三条已写成 selftest 断言防下次改动覆盖回去。

**契约不变量未动**：UUID 身份、`/ext.json` 只增字段（`pcie_*` 链路四个 + 每卡 `pcie_rx_mb/pcie_tx_mb` + 顶层 `pcie_txrx_supported`，旧消费者向后兼容）、路由、记账主链。四稿含 `monitor_ext.py` 改动，上线需要 8080 按切换纪律重启一次窗口。

---

### 2.11 监视页五稿收口：PCIe 卡单卡化对齐 selftest + 重打 ZIP（2026-11-16 五稿）

背景：四稿上线后主理人在生产副本连续热修前端（已落母本与生产两边、字节级一致），最终形态与四稿描述有差：PCIe 卡从「每 GPU 一条线 + 独立图例区」简化为**单卡单线**——大数字 = 本轮 `pcie_rx_mb` 最大那张卡的即时 MB/s，小字固定两行（第一行固定文案「当前最高读速」，第二行 = `mx-sw` 短线图例 + 显卡名），独立图例区删除（`cardHtml` 不再传 `legend:true`、`mx-legend` 容器 `innerHTML` 置空）；磁盘/网卡卡小字改走 `innerHTML`（小字内嵌 `mx-sw` 短线图例 HTML）；`mx-sw` 为 10×3 短线。零告警纪律与显示基线不变。本轮**只改 `selftest_monitor.py` 断言与文档/打包**，功能代码一字未动。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `selftest_monitor.py` | 作废「js 含 `mx-legend__row`（每卡图例行）」断言；对 PCIe 卡的断言改为五稿终态：lead 选择关键串（`if (!lead \|\| rx > (lead.pcie_rx_mb \|\| 0)) lead = g;`）、小字第一行固定文案「当前最高读速」、第二行 `sub.innerHTML = \`当前最高读速<br>${sw(leadColor)}…`；**新增**独立图例区缺席断言（js 不含 `mx-legend__row`、不传 `legend: true`、`-lg` 容器置空）；**新增** disks/net 小字走 `innerHTML` 断言；**新增** `.mx-sw` 10×3 短线断言；「告警缺席」断言保留并**加强**（js/css 同时断言 `mx-bdg`/`mx-badge--danger`/`degraded`/`badgeSlot` 全缺席）；「显示基线」断言原样保留。docstring 同步。当次 39/39 全绿 | 断言必须锁住前端终态而不是四稿旧形态；两组防回归纪律只增不减 |
| `README.md` | 第六节 PCIe 线路卡条目改为五稿终态描述（单卡单线 + 两行小字 + 图例区取消 + 磁盘/网卡短线图例），删除「图例逐行标注卡名/链路规格/引擎侧实测对照」的旧描述 | 文档与页面终态一致 |
| `MANIFEST.md` | 本节新增；头部修订口径更新 | 登记 |
| `CHANGELOG.md` | 新增五稿收口条目 | 登记 |

**母本↔生产实证（本轮）**：`monitor.html` / `monitor.js` / `monitor.css` / `monitor-sprite.svg` / `monitor_ext.py` / `collector_proxy.py` / `ext.js` / `paths.py` / `daily_report.py` / `html_report.py` 逐一 `cmp` 字节级一致（生产目录 `~\.workbuddy\skills\token-ledger\scripts\` 缺 `ledger_watchdog.py`/`selftest_*` 等属部署子集，不算分叉——生产侧另有本机运维版看门狗）。

**追加（磁盘/网卡大数字排版热修锁断言 + 再重打）**：主理人又一处前端热修（已落生产+母本、字节级一致）——磁盘/网卡卡大数字只留数值大号，单位 MB/s 与 `sw(RW_DOWN)` 读/下行标记全部收进 `<small>` 小字档。`selftest_monitor.py` 对应新增一条「disk/net 大数字的 读/下行 标记必须在 `</small>` 内」的精确形态断言（含反例守卫：标记不得回到大数字档），当次 **40/40** 全绿。ZIP 再次覆盖重打，仍 **29 文件**口径。

**追加（前端热修事故 + 三项形态锁断言 + 再重打）**：主理人再一批前端热修（monitor.js + monitor.css，已落生产+母本、cmp 字节级一致），其中含一起**线上事故**：上一版热修引用了未定义常量 `SPEED_DECODE`/`SPEED_PREFILL`，页面 JS 抛 ReferenceError，**所有读数全部消失**（用户线上实锤）。修复为 CSS 类方案：js 顶部 `swc(cls)` 助手 + 速度卡小字图例 `swc("mx-sw--decode")`/`swc("mx-sw--prefill")`；css 新增 `.mx-sw--decode{background:var(--st-accent)}` / `.mx-sw--prefill{background:color-mix(in srgb,var(--st-accent) 65%,black)}`（与波形两线同色随主题）。本轮 `selftest_monitor.py` 新增四组锁定：①**事故回归**——js 中 `SPEED_DECODE`/`SPEED_PREFILL` 标识符永不允许出现 + swc 定义与两个 CSS 类必须在位；②速度卡图例形态（subD/subP innerHTML 以 swc decode/prefill 开头）；③磁盘/网卡大数字 **`&nbsp;` 形态**更新（作废上一轮普通空格逐字节断言，反例守卫保留）；④CPU 单插槽路径原形态锁死 + 多插槽分支（`hw.cpu_sockets` >1 → speed 版式 + `hist.cpuSock` 分桶）存在性断言。**另新增 node 冒烟守卫**（内联在 selftest，运行时生成临时 harness，不增包内文件数）：以最小 DOM stub 真跑 monitor.js IIFE + tick 渲染链（/metrics 先 401 后 200 含多插槽 CPU 数据），任何 ReferenceError/TypeError/未处理 rejection 即红——`node --check` 抓不到未定义标识符，只有真跑能抓（正是本次事故的类）。无 node 的机器该守卫记跳过不记失败。当次 **45/45** 全绿；ZIP 再覆盖重打，仍 **29 文件**口径。

**追加（磁盘/网卡卡重构 + CPU 卡图例 + 小字基线对齐，断言对表 + 再重打）**：主理人同批四路前端热修（monitor.js + monitor.css，均已落生产+母本、cmp 字节级一致）：①**磁盘卡重构**——标题 `#编号 盘符 型号 · 容量`（`const head = [\`#${d.number + 1}\`]`，内部 0 基、显示从 #1 起），大数字 = 数值 + `<small>` 单位 + 总线规格徽章（`d.bus` 去 `Disk N · ` 前缀），读/写移入小字两行（绿/橙短线）；②**网卡卡**——无线标题「无线网卡」且**不出徽章**、有线标题 = 适配器真名 + 「有线」徽章（中途方案 `NET_KIND_LABEL`/WLAN 徽章已废，断言反向锁死其永不复活），下/上行小字两行；③**CPU 卡图例**——多插槽小字左右 `swc("mx-sw--cpu1"/"mx-sw--cpu2")` + `subOf()`，单插槽小字 `swc("mx-sw--cpu1")` + 核/线程或「整机」兜底（旧 `setSub(id + "-s", st.threads…)` 作废），css 新增 `.mx-sw--cpu1/--cpu2`（info 主题变量），`.st-metric__spark .speed-prefill` 由写死 accent 改 `currentColor 65%` 使右线恒与所在卡主线同色加深；④**小字基线对齐骨架**——`cardHtml` 标题文本包 `<span class="mx-label-t">`（恒一行+省略号），css `.st-metric__value` 加 `min-height:var(--st-fs-stat);white-space:nowrap`（大数字行定高，徽章不撑行）；⑤**GPU 卡序号前置（rev7c）**——标题 = `<span class="muted" title="槽位号会漂，仅供对照，不作为身份">#index+1</span> 卡名`（与磁盘同款、从 1 起），旧 0 基 `${esc(g.index)}` 形态转反例守卫。追加 CSS 微调（rev7b，用户定位小字被压低的真凶=大数字后 `.st-badge` 行内块按基线对齐撑高行框）：中途做过 `.st-metric__value` 加 `inline-flex` 的方案，因间距副作用**已撤销**——终态只新增 `.st-metric__value .st-badge{vertical-align:middle}`，`.st-metric__value` 规则行保持原串+`min-height`+`white-space:nowrap`。断言对表：作废旧「&nbsp; 大数字」两条与 `NET_KIND_LABEL`/`cardHtml … esc(a.name)`/单插槽 `setSub` 旧锁，新锁 disk rev6（`#${d.number + 1}`、spec 徽章、&nbsp; 反例守卫）、net rev6b（无线标题/有线徽章串逐字节、`NET_KIND_LABEL`+`WLAN` 缺席守卫）、cpu 图例（三形态串 + `setSub` 旧行缺席守卫）、图例配色三条 CSS、骨架两条（label 包装行 + `mx-label-t`/`min-height` CSS + `.st-metric__value .st-badge{vertical-align:middle}` 在位与 `display:inline-flex;align-items:center;gap:0` 反例守卫）、gpu 标题 rev7c（muted `#${esc(g.index + 1)}` 前置整串逐字节 + 旧 0 基 `${esc(g.index)}` 缺席守卫）。node 冒烟 stub 的 disks 行含 `number/model/bus/drives/size`、net 行含 `name/kind/down_mb/up_mb`，两卡渲染真跑不抛。当次 **50/50** 全绿；ZIP 再覆盖重打，仍 **29 文件**口径。另：CHANGELOG 顶部补写 **monitor-rev6** 条目收拢本批叙事（含 ReferenceError 事故）。

**重打包**：`strata-ledger-proxy-2026-11-16.zip` 覆盖旧 27 文件版，按包内实际全量重打（根 23 + `service-examples/` 3 + `legacy/` 3 = **29 文件**，`__pycache__` 不入包），打包后以 `zipfile.namelist()` 核对数量。未启动 / 停止 / 重启任何生产进程；8080 未动。

---

### 2.12 rev8 后补：`config-examples/` 样例 + README 真机实测登记（2026-11-17 · 纯文档/样例，功能代码零改动）

背景：两台机器（000 · Windows 5090 单卡、002 · Linux PRO 5000 + 4090 双卡）跑过之后，皮总问「这两台的样例/经验能不能进仓」。判定＝**硬件型号不是本包配置项**（监控按 UUID 动态逐卡发现，配置里没有也无需有机型字段），所以机型不进 `config.json`；可进仓的是两样：①结构示范（脱敏实例配置），②与本包功能相关的实测结论（免得下一台机器重踩）。真实拓扑、真实 IPv6、key 指纹、成员姓名一律不进。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `config-examples/windows-5090-single-gpu.json`（新增） | 000 在岗 `config.json` 实机抄录，仅 `key_labels` 清空；comment 改写为示范口径（IPv6 双栈门面、引擎退环回、lock 避让改值） | 在岗跑通的形态比模板抽象描述更有说服力；直接示范 rev8 双栈写法 |
| `config-examples/ubuntu-pro5000-4090-dual-gpu.json`（新增） | 按模板缺省口径组装的 Linux 双卡装配参考（**非实机抄录**，comment 内如实注明）；示范双卡零配置、缺依赖降级、systemd 口径 | 双卡异构组合最容易让人以为要配显卡——样例的 comment 就是把这层口径随身带上 |
| `README.md` | 第二节第 3 步末尾加「两份真机形态样例」导读表；**新增第十一节「真机实测登记」**（6 条：双栈类属性修与换脑定式 / Win11 注册表 `~MHz` 废源与 PDH 正确源 / 消费卡 ASPM Gen1↔Gen5 链路本态 / 双卡 UUID 自动发现与 `ext.js` 串卡退役 / 缺依赖降级与「装进服务实际用的解释器」/ 登录环境无交互 PATH→自启件绝对解释器路径）。章节编号追加在末尾，既有「第 N 节第 M 条」交叉引用不受影响 | 实测结论不登记，下一台机器就会重踩；登记限定在与本包功能相关的范围 |
| `MANIFEST.md` | 修订口径更新；第一节文件数 29→**31**（新增 `config-examples/` 2 个）并补两行通配登记；本节新增 | 登记 |
| `CHANGELOG.md` | 新增 rev8 后补条目 | 登记 |

**脱敏实证**：两份样例全包扫描——真实 IPv6 地址 0 命中（000 在岗文件里的 `listen` 是 `:::8080` 通配写法，本就不含地址字面量）、真实指纹与真人姓名 0 命中、机器代号（000/002）不出现在样例正文（只按「Windows 单卡终端 / Linux 双卡工作站」中性描述），git 提交信息同口径。

---

### 2.13 第十一节改版：结论式 → 症状式踩坑登记（2026-11-17 · 纯文档，功能代码零改动）

背景：皮总问「两台终端踩过的坑是否也该入仓做经验参考」。判定＝该沉淀，但不进 `config-examples/`——那里是实体样例位（可直接拷改的配置件），坑是知识不是配置，混入会稀释目录语义；正确容器就是第十一节。改版方向：排障的人先看到症状、不知道要找什么，所以六条结论式全部改写为「**症状 → 根因 → 对策**」三段式，节名同步改「真机踩坑登记」。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `README.md` | 第十一节整节改写：原 6 条转三段式；**新增 4 条**——②「gaierror 11001 无限重拉」独立成条（002 首版在跑的人升级指引）；③「引擎区红≠本工具坏」（`/metrics` 浏览器直连引擎、与反代两条独立链路、先分半页再查引擎）；⑨「端口口径全网统一：门面 8080 / 引擎环回 8787，漂移一处全网记例外」；⑩「listen+防火墙+看门狗三件套同轮改，防『端口通但没人守』」。共 10 条 | 结论式对人不可检索，症状式可对照；后 4 条全是实机交过学费的，不登记下一台照踩 |
| `MANIFEST.md` | 本节新增；2.12 历史条目保留当时口径不回改 | 登记 |
| `CHANGELOG.md` | 新增改版条目 | 登记 |

**不入仓边界（同轮裁定，如实登记）**：宿主平台行为（automation 模型绑定、工具假报成功）、本机网络形态（push 走代理回退 HTTP/1.1）、执行沙箱限制（计划任务黑名单）、另一条产品线的档案（生成网关的 speed_bias 与池拓扑）——均与本包无关，写入会误导部署方，一律不入。

---

### 2.14 README 开头重写：价值主张开场，实操保持专业口径（2026-11-17 · 纯文档，功能代码零改动）

背景：皮总问「README 有没有把优势用吸引 git 用户的表达呈现，实操部分才走技术专业口径」。自查结论＝没有：开头是平铺功能罗列；最强卖点（逐块流式、首字节 0.01 秒）藏在引用块里且指向外部访客不存在的内部路径；可信度信号（零依赖、5 秒自愈、带会话拒切换、边界不粉饰）没被当卖点用。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `README.md` | 标题区重写为价值主张开场：问题式定位（谁在用/用了多少/扛不扛得住）＋五条卖点（归人且官方数字、长生成不掐线〔含整包缓冲坑的实机 A/B 实证口径〕、开箱监控页、自愈与拒切换、零依赖）＋「代价也先说清楚」段（引流第九节）＋「三分钟上手」命令块。第一节主语从内部旧链改为「自己写个脚本读引擎日志」的通用做法，表格保留、补一句话交换口径。**顺带清掉过程口径泄漏**：开头引用块里指向 `skill-token-ledger/scripts/...` 的内部路径提醒删除（该分叉事实仍如实登记于 MANIFEST 第三节与 SKILL.md 对应节，仓内访客向说明挪到卖点条的通用表述）。macOS 措辞如实化：「实测跑通」改「Windows/Linux 在岗实机；macOS 同套启动件＋平台模拟验证」——macOS 无实机，不能混称实测 | 对 git 访客，前 20 行决定去留；卖点要前置、要给人话利益而不是机制描述。同时公开仓不该出现只有我们自己可达的内部路径 |
| `MANIFEST.md` | 本节新增；头部修订口径更新 | 登记 |
| `CHANGELOG.md` | 新增条目 | 登记 |

**分叉登记不受影响**：母本 `resp.read()` 整包缓冲的事实仍在 MANIFEST 第三节（对照表处）与 SKILL.md「与旧 skill-token-ledger 的关系」节，两处未动。

---

### 2.15 README 配真机在岗截屏两张（2026-11-17 · 纯文档，功能代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `docs/assets/monitor-hardware.png`（新增） | 真实在岗机器 `/monitor` 截屏上半区（模型状态 + 速度/GPU/PCIe/CPU + 内存/两盘/网卡 + 网卡合计），Edge headless 实拍后按内容边界裁切 | 皮总提议配图说明好处；用真机在岗实拍而非示意图，与「不卖幻觉」口径一致 |
| `docs/assets/monitor-ledger.png`（新增） | 同页下半区（上下文占用 / 最近请求表含合计行 / 对话缓存） | 账本区是「谁在用、用了多少」主张的直接证据 |
| `README.md` | 卖点区后插入两张图＋两句图注（真机实拍口径、深浅主题与 UUID 绑卡口径）；账本图配一句「82% 输入 token 复用 ↔ 解码稳 110+ tok/s」的解读 | 图要带读法，不然访客不知道看什么 |

**脱敏实证（截图前目检＋入仓前复检）**：两图无 8 位指纹（该机无 key 模式，请求表本就无身份列）、无姓名、无 key、无 IPv6/内网地址；画面内出现的均为硬件型号与运行时读数（盘型号、5090、温度、tok/s）。截图为浅色主题（README 静态图无主题跟随，图注注明）。原始全页截图留存于本机 `D:\Strata\.workbuddy\shots\`，不入库。

---

### 2.16 rev9：CPU 卡标题带型号（2026-11-17 · 功能改动 · 三套全绿）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor_ext.py` | 新增模块函数 `cpu_name()`（注册表 `ProcessorNameString` / `/proc/cpuinfo` model name，纯标准库）；`Sampler` 新增 `_cpu_name` 一次读取缓存；`_sample()` 在 `cpu_mhz` 块**之外**（两平台通用）出 `out["cpu_name"]`；失败/空 → 字段缺席 | 皮总要求 CPU 卡标题带型号；与任务管理器显示同源；缺 psutil 时整组扩展数据降级属既有边界 |
| `monitor.js` | `renderCpu` 顶部构 `cpuLabel`（`CPU · esc(cpu_name)`，无字段保持 `CPU`）+ `setCpuTitle`（查 `.mx-label-t` 幂等刷新）；两分支 `ensure(...)` 外包 `setCpuTitle(...)` | ensure 只在首建写标题，ext.json 晚到需补写；esc 走转义链（型号名可含任意字符） |
| `selftest_monitor.py` | 冒烟 stub ext 喂 `cpu_name: "Smoke CPU Model <x>"` + `cpu_mhz`；新增两条断言（标题两分支逐字节＋幂等刷新在位＋裸标题 `cardHtml(id, "cpu", "CPU",` 永不复活反例守卫；采样端四源锁）；当次 **52/52** | 锁终态＋防旧形态回魂 |

**在岗换脑实况（如实登记）**：三文件已同步在岗位（cmp 字节级一致）；第一轮 `switch_proxy.py` 读到 2 条 ESTABLISHED idle 连接 → 硬拒绝未 force。第二轮（17:41，操作会话处工具段、无在飞生成的安全窗）`--force` 切换成功：1.52 秒回岗、新 pid 38164、`/health` 200；`/ext.json` 出 `cpu_name: "AMD Ryzen 9 7950X 16-Core Processor"` + `cpu_mhz` 正常。前端实拍复核：CPU 卡标题 `CPU · AMD Ryzen 9 7950X 16-Core Processor`，一行不撑。README 硬件区截图同步刷新（commit 8ccba89）。

---

### 2.17 rev8 后补五：省钱口径入 README + 价表 csv 补入仓（2026-11-17 · 纯文档/数据，功能代码零改动）

背景：皮总指出本地算力用户最核心的一句话＝「想知道自己用了多少、相比接入 API 省了多少钱」，且本机网页报表早已内置省钱计算器。自查：该功能在 README 卖点区**完全没提**（藏在 html_report 实现里）；且 `html_report.py` 注释「见 api-price-table.csv」是**悬空指针**——csv 从未随包，002 拉到的是指向空气的引用。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `api-price-table.csv`（新增） | 价表随包（22 款模型公开牌价，含各家出处、峰谷/分档备注；与 000 在岗 csv cmp 字节一致） | 销掉悬空指针；计算器数字的出处必须可查 |
| `docs/assets/savings-calculator.png`（新增） | 网页报表近 30 天折算实拍：GPT-6 Astra $5,600（≈¥39,300）～最便宜可比 $29（≈¥205）；账本两行口径与 KPI 在图上不含身份列 | 省钱是本地算力叙事的核心卖点，图比文字有力；实拍不示意 |
| `README.md` | 卖点区新增「想知道省了多少钱，一键算」条目（排第二条，紧跟账按人算）；第四节命令块后加计算器导读段＋配图 | 用户最关心的事不能在 README 里缺席 |

**脱敏实证**：csv 全部为公开牌价与厂商官方页出处，0 处内部数据；截图裁切区为价格折算表＋通用 KPI 条（请求数/解码 tok/s/tokens 总量），无人名、无指纹、无 key、无 IP。截图生成于临时合并盒（`calcbox`，35 天旧链+新链账本合并出表），在岗 `data/` 未动。

### 2.18 rev8 后补六：README 边界条改写＋看护声明补核对出处（2026-11-17 · 纯文档）

背景：皮总两点质疑。①「官方壳自带引擎看护」是否属实、有没有和上游核对过——此前确实未核对过，本轮补核：本机 `D:/Strata` 即上游仓（github.com/Niko1221/Strata），HEAD 钉 tag `v0.2.6`，用 `git show HEAD:serve/server.py` 读 pristine blob（工作区 1700+ 行本地改动均未提交，不构成干扰）。官方 blob 实有 `restart(tries=3)`、`RESTART_RETRY_S=15.0`、`ENGINE_SILENCE_S=300.0`（#481）、#1317 quick watchdog 注释、官方跟踪的 `test_fatal_recovery.py`/`test_restart_waiters.py`/`serve/lifeline.py`。声明属实，README 该句补上出处口径。如实窄口径：origin/main 领先基线数百 commit，GitHub 通路当时 502 未核——README 所述针对包所依赖的发布基线，成立。
②「非流式长请求仍会静默」列为本包边界不当——本包定位＝对体验零改变、只加细粒度记账；长生成期连接无字节是**非流式协议本性**，不接反代同样存在，不应进本包代价清单。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `README.md` 第九节第 2 条 | 改写为「不改变任何使用体验＋协议物理现象不归本工具背」口径；≥600 秒读超时建议保留但定性为对所有链路成立的环境建议 | 边界清单只登记本工具引入的代价，不替协议本性背锅 |
| `README.md` 第八节看护划界段 | 补「已对上游核对属实」＋pristine v0.2.6 的具体符号名与 issue 号 | 声明可核、出处随身 |

功能代码零改动。

### 2.19 rev10：排队闸 v3——网关侧对话请求 FIFO 准入闸＋SSE 等待心跳（2026-11-17 · 功能改动 · 三套全绿）

背景（决策输入件 `gate-v3-design-2026-11-17`，票 `2026-11-17-ledger-gate-v3`）：Strata 引擎并行模式准入环节无闸、无 FIFO 序，多请求并发时会话降成龟速（实测双满每行 ~32 tok/s vs 独行 ~110）。缺口在网关补：反代是唯一能看见全部入栈请求的中立层，不给引擎源码再背调度器补丁。**红线三条**：不引入任何拒绝态（429 重试风暴事故实证在先）；闸只推迟新入口、绝不触碰在飞请求；缺省 `max_inflight=0`＝行为与 `9bfcf0d` 字节级一致。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | 模块级 `GATE_DEFAULTS=(0,10.0,600.0)`；新增 `Gate` 类（`threading.Condition`＋FIFO `deque`＋计数；`acquire` 快路直取/排队路只有队首可取位/等满 `gate_wait_s` **超时强放照样转发**；`release` 把空位**直接移交队首**防新到者截胡；`snapshot` 五键）；`_gate_params(cfg_path)` 每对话请求重读一次 config（改阈值不重启，坏值按缺省）；`main()` 挂 `Handler.gate`/`Handler.cfg_path`；`do_POST` 对话分支在 body 定型后、`urlopen` 前挂闸（`responded`/`truncated` 初始化纯位置前移），整段转发包进 `try/finally`——`finally` 是槽位归还唯一出口；新增 `_start_gate_chunked`（心跳承诺：替排队中的 SSE 请求先发响应头，形状同 `_start_chunked`）与 `_write_gate_hb`（`: ping` SSE 注释帧走 `_pump` 同款 chunk 帧格式，写失败只 `close_connection`）；转发段 `gate_headers_sent` 三态适配（头已上线→不再发头直接 `_pump` 接引擎真实流；客户端称 stream 而上游回非 stream→定长体重新分帧泵进已开 chunk 流）；异常路径零改动（`responded` 语义天然覆盖「心跳后上游 HTTP 错误→不写第二响应」）；账本新增 `queue_wait_ms`（等待过才写，未等待字段缺席）；`_push_gate` 观测推送三调用点（acquire 返回后/release 后/心跳计数后），monitor_ext 无通道即静默 | 排队不拒绝＝最坏情况回到现状；一次响应原则（RELAY CONTRACT §4）是心跳设计的第一约束 |
| `monitor_ext.py` | 新增 `push_gate(state)`/`get_gate()` 注入通道（`_GATE_LOCK` 保护，push 附 `_at` 时刻，任何异常吞掉）；`Sampler._sample()` 在 push 新鲜（≤30s）时出 `out["gate"]`（五键 `inflight/queued/limit/waited_total/beat_total`）；闸从未启用＝`gate` 字段整体缺席（现有前端与 selftest 天然兼容）；`start()`/`answer()`/路由表/`SAMPLER` 零改动 | 观测走既有注入通道，绝不影响记账 |
| `monitor.js` | 新增 `renderGate(ext)`（`data-mx-section="gate"` 独立区，享受 ensure/pruneSection 分区纪律）：`queued==0`（含字段缺席）→ 不渲染＋清旧卡——防与引擎原生 queued 语义混淆；`queued>0` → 「等待中」卡，小字「网关等待 · 在飞 N/max」；`tick()` 两挂点（ext 在→`renderGate`；ext 断→本区 prune）；不新增波形历史桶，`renderState`（引擎原生 queued 文案）零改动 | 两语义分卡分文案，互不混淆 |
| `config.template.json` | `force_include_usage` 后新增 `"max_inflight": 0, "queue_beat_s": 10, "gate_wait_s": 600`（缺省全关）；comment 追加排队闸口径段（含义／改值即效／永不经闸路径清单） | 缺省零回归从模板起 |
| `selftest_proxy.py` | 二阶段：原 15 组断言（**逐字零改动**）跑完＝缺省零回归面；读 `/ext.json` 无 `gate` 键；随后同 cfg_path 重写 config（`max_inflight=1, queue_beat_s=0.4, gate_wait_s=1.0`）重启 proxy 跑 9 组 `gate:` 断言——判据②第二请求拿上游真实响应、判据③SSE 心跳先于真实流（`data:` 帧完整＋`[DONE]`＋单一状态行）、判据④等满照样转发、判据⑤FIFO 到达序、判据⑥故障注入 inflight 归零（500/ssebreak/客户端断 三读数 [0,0,0]）、判据⑦非对话路径开闸满位与关闸两组读数均不变、判据⑧`queue_wait_ms` 等待行在场/未等待行缺席、gate 段五键形状。stub 新增 `hold` case（`HOLD_GATE` 事件逐个放行）。当次 31/31 | 判据全部机械化 |
| `selftest_monitor.py` | H-1 态甲（主理人裁定纳入闭集）：新增独立 node 行为冒烟——ext stub 喂 `gate` 段三态（字段缺席→无卡；`queued=2`→卡出现且文案含「网关等待」；回到 0→卡被 prune）；既有 52 组断言逐字零改动。当次 54/54 | queued=0 不渲染的**行为**保证不能只靠静态 grep |
| `README.md` | 第八节补排队闸使用口径段；第九节新增第 9、10 条边界（心跳承诺后上游 HTTP 错误降为流内/流断形态，账本 `error` 如实登记；非流式排队全程静默） | 边界不许粉饰 |

**契约不变量核验**：`_pump` 帧语义、`_start_chunked`/`_send_fixed`/`_pass_post`/`do_GET`/`_read_body`/`_forward_headers`/`_clean_headers` 本体零改动；账本既有字段语义与写入条件零改动（新增字段仅 `queue_wait_ms`）；RELAY CONTRACT §1–4 未回归（`grep -cE '(429|409)' collector_proxy.py` ＝ 0）。`ledger_watchdog.py`/`switch_proxy.py`/引擎侧/在岗位零触碰。三套回归当次：proxy 22→31、monitor 52→54、watchdog 16 不变。

**文件数不变**（本轮无新增/删除文件，仍 35 个）；`selftest_monitor.py` 描述行按 2.19 口径理解为含 gate 行为冒烟。**在岗同步属票后置动作**（安全窗口由主理人另排；本机在岗首值 `max_inflight: 1` 属换脑窗口口径，不在本票执行）。

### 2.20 rev10a：排队闸 v3 维护小批——入队观测即时可见＋死字段注释＋票面勘误登记（2026-11-17 · 观测时效修复 · 三套全绿）

背景（票 `2026-11-17-ledger-gate-v3-rev10a`，决策输入件＝QA 对 rev10 双重审计三项建议）：QA C3 探针实测 `queued_seen_in_ext=0`——请求入队后、首个 `queue_beat_s` 心跳前，`/ext.json` 的 `gate.queued` 滞后至多一个心跳周期才可见；另 rev10 票 ②-3 S-5 伪码与 S-8 声明自相矛盾需登记（零代码·仓外勘误件）；`Gate.queued` 死计数需就近注释。**红线三条沿 rev10**：无拒绝态；不触在飞；缺省 `max_inflight=0` 行为不变。闸语义零变化，纯观测时效修复。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | E-2：`Gate.acquire` 入列与等待内环拆两段临界区——入列段（快路判断＋入列＋局部标志 `enqueued_now`）退出锁后、首次 `_cond.wait` 前**锁外** `_push_gate` 恰一次（与 `on_beat` 同纪律），等待内环重新进锁；快路不入列不 push、每次 acquire 至多一次入队 push、既有三处 push 调用点内容零改动、`_last_limit` 时序依赖不变（`do_POST` acquire 前已 `_gate_params`）。E-3：`Gate.__init__` `self.queued = 0` 行就近注释（display truth via `_waiters, do not read this field`；`snapshot` 的 `queued` 键用 `len(self._waiters)` 实时值），语义零改动 | 入队瞬间即推＝消除观测滞后至多 `queue_beat_s` 的损失（QA C3 根因）；持锁不得做 monitor 侧推送 |
| `selftest_proxy.py` | T-2 新增 gate 组断言 `gate:queued visible in ext before first beat`：每请求重读 config 调 `queue_beat_s=10.0`/`gate_wait_s=8.0` 不重启→hold 占满唯一槽→第二请求入队→3s 轮询 `/ext.json` 见 `queued>=1` 记 `t_seen`→断言 `t_seen < 10.0`（修复前判红＝首 push 点在 10s 心跳；修复后典型读数 ≈1–2s）→`HOLD_GATE.set()` 收尾→cfg 恢复 gate 阶段值。既有 15＋9 组断言逐字零改动。当次 32/32 | 判别力对修复前判红成立（QA boxA 实跑坐实），观测时效修复须有机械守卫 |
| （仓外）`rev10-gate-v3-erratum.md` | E-1 勘误登记件落治理族 `D:\Strata\.workbuddy\collab\tickets\`：登记 rev10 票 ②-3 S-5 伪码（`_gate_beat` 未置 `responded = True`）与 S-8 声明矛盾；实现事实（81783d5 已置位）＝必要纠正；rev10 票本体 append-only 不回改 | 照票复建者须以登记件为准，勿照 S-5 字面省略 `responded = True`（否则违 RELAY CONTRACT §4 第二状态行） |

**验收读数（票③七条）**：闭集 diff 外零文件；proxy **32/32**（31＋新 1）、monitor **54/54**、watchdog **16** 不变；`grep -c '^PASS  gate:'`＝10；`_push_gate` 实得 5 行＝def 1＋调用 4（新调用在 acquire 两段临界区之间·锁外）；死字段注释 grep 命中同行；红线机检 `grep -cE '(429|409)' collector_proxy.py` ＝ 0；勘误件在场含双锚点。

### 2.21 rev11：排队闸跟随引擎实际并发——闸阈值从网关自填值改为上游引擎运行时读数（2026-11-17 · 功能改动 · 三套全绿）

背景（票 `2026-11-17-ledger-gate-follow`，决策输入＝人类 21:08 裁定「网关不需要自己创造，就看 Strata 实际的启动配置就好了」〔INTK-0001〕＋20:56「按 2slot 守住关卡」裁定＋人类 21:18 补令「主要是测试第3路不会被误杀，一定有心跳机制通讯保活」）：rev10 的闸上限 `max_inflight` 是人在网关侧另填的数，与引擎运行时实际并发（显存 `fit_parallel` 降级、引擎自调 `batch_slots` 都会改它）存在两处填数漂移风险。本轮加开关 `gate_follow`（缺省 false＝与 `e791a75` 行为一致）：置 true 后闸的有效 limit 取引擎 `/v1/status` → `concurrency.serving` 运行时读数（后台 daemon 线程周期 GET、缓存于模块级单写元组，对话热路径只解引用缓存——零新增上游同步调用、零新增锁）。读数不可得按回退链：最后成功值（无限期）→ 静态 `max_inflight` 兜底 → 0 关闸；无「临时全通」档。**红线五条沿 rev10 加读数 GET 旁路**：无拒绝态；不触在飞（跟随下调不回收）；缺省零回归；热路径零新增打点/零新增锁；读数 GET 不经闸不进账本。**验收重心＝防误杀族**：满队列第 3 路流式请求经 `: ping` 心跳保活端到端拿到上游真实响应、全程不断连不误杀。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | F-1 `FOLLOW_DEFAULTS=(False,5.0)`；F-2 模块级 `_engine_reading=None` 单写元组缓存（唯一写者＝gate-follow 线程；整体重绑 GIL 原子；读侧无锁）；F-3 `_engine_status_fetch(cfg)`：`GET {upstream}/v1/status` 超时 5.0s，成功判据＝200＋JSON＋`concurrency.serving` 存在且 `int>=1`，任一不满足返回 None 不抛异常（鉴权与 `do_GET` 同口径）；F-4 `_follow_loop(cfg_path)` daemon 线程（挂 `main()` `reporter.start()` 后）：每轮 try 外先绑 `poll_s` 缺省值（D2 修·QA 探针B：首轮 config 异常不 NameError 线程死）＋函数体首行 `global _engine_reading`（D1 修·QA 探针A：缺 global 写被判局部→先读后写异常被自身 except 吞→跟随静默失效）＋poll_s 坏值钳缺省/下限钳 0.5s＋follow 假时零上游请求仅重读 config（改开关不重启）＋值变化记 `ledger-service.log` 一行＋读数失败缓存不动（回退链第一级）＋异常吞掉线程永不死；F-5 `_gate_params` limit 决定处：读得的 int 改名 `static_limit`，follow 真时 `limit = r[0] if r is not None else static_limit`，假走原路径；`_last_limit = limit` 照旧＝监视页 limit 动态化的全部所需（R-5 零改动链路）；F-6 acquire 内 limit＝进闸时刻快照（登记，代码不变）；F-7 回退链汇总 | 引擎改并发闸自动跟随，人不用两处填数；缓存单写读侧无锁＝热路径零新增锁（红线四）；回退无全通档＝不违 20:56 裁定 |
| `config.template.json` | `gate_wait_s` 后新增 `"gate_follow": false, "gate_follow_poll_s": 5`；comment 追加跟随口径段（含兜底建议与缺省行为说明） | 缺省零回归从模板起 |
| `selftest_proxy.py` | T-0 stub `do_GET` 新增 `/v1/status` 分支（`STATUS_MODE` good/broken＋`STATUS_SERVING`＋带锁 `GET_STATUS_HITS` 计数；既有 GET case 零改动）；T-2 跟随 5 断言（`gate:follow off by default never polls status` 缺省态 hits=0／`gate:follow boot fallback to static max_inflight` 读数不可得回退用静态 1 不用假引擎值 2／`gate:follow limit tracks engine serving` ext `gate.limit` 1→2 跟随引擎值（监视页动态化行为证）／`gate:follow last-good on status loss` 读数丢失后 ext limit 仍＝最后成功值 2 非静态 1／`gate:follow poll bypasses gate and records nothing` 闸满窗口内 hits 增长而账本行数增量 0）；T-4 防误杀 4 断言（v4 钉态：共用 cfg `gate_follow:false` 固定数值闸态＋stub 显式 good＋组首清 hits 基线——族验排队＋心跳闸本体语义，与 limit 来源正交）：`gate:3rd stream survives full queue with heartbeats`（第 3 路流式排队收 ≥2 帧带时间戳 `: ping`、首帧 ≤0.8s、单一状态行不断连、空位后收全 8 帧 SSE 真实响应、账本行 `queue_wait_ms>=400` 无 error）／`gate:in-flight pair rate unaffected by queued 3rd`（在飞两路各自完整收尾且耗时 ≤ 基线+1.0s）／`gate:queued drop after heartbeat releases slot clean`（排队中心跳期客户端强断：不 crash、在飞不受染、终态 inflight=0 queued=0 无幽灵占位、账本行如实在场）／`gate:3rd non-stream waits out gate_wait_s and forwards`（非流式静默排队等满照样 200 转发真实响应体不拒）；调参断言全部自恢复 cfg。既有 32 断言（22 基础＋10 gate 组）名称表达式 stub 行为逐字零改动。当次 41/41 | 八组红面逐条对应五红线与补令子项；防误杀族＝验收重心（人类 21:18 补令）；引用归组三条（heartbeat before slot / expiry forwards / no slot leak）零改动计入族 |
| `README.md` | 第八节补「闸跟随引擎并发」用法口径（两键含义＋在岗建议 `gate_follow:true` 保留人类已裁值兜底＋改键即效）；第九节新增第 11、12、13 条边界（轮询时延＋进闸快照／下调瞬间在飞可超新 limit 不回收／回退次序含 fit_parallel 降级衔接句「跟随运行时值是 21:08 口径正常结果，非违 20:56」） | 边界不许粉饰；防后续读者误判跟随违背并发裁定 |
| `MANIFEST.md` / `CHANGELOG.md` | 本节＋rev11 条目 | 登记 |

**契约不变量核验**：`Gate` 类本体（`acquire`/`release`/`snapshot`/等待环/心跳路径）零改动——`git diff e791a75 -- collector_proxy.py | grep -cE '^[+-].*(def acquire|def release|def snapshot|self\._waiters|self\._cond|_gate_beat|_start_gate_chunked|_write_gate_hb)'` ＝ 0；`monitor_ext.py`/`monitor.js`/`monitor.html`/`monitor.css`/`selftest_monitor.py`/`ledger_watchdog.py`/`switch_proxy.py`/`selftest_watchdog.py` 零触碰；账本字段面零新增字段；`_pump`/`_start_chunked`/`do_GET` 转发本体/`_pass_post`/RELAY CONTRACT §1–4 零改动。热路径锁计数逐值不变：`threading.(Lock|RLock|Semaphore)`=1、`threading.Condition()`=1；`urlopen` 3→4（新点＝`_engine_status_fetch` 体内唯一新增）；红线一机检 `grep -cE '(429|409)'`＝0。三套回归当次：proxy 32→**41**、monitor **54/54**、watchdog **16 passed 0 failed**。**文件数不变**（无新增/删除文件）。**在岗动作属票后置**（`config.json` 加 `gate_follow:true` ＋换脑窗口由主理人另排，不在本票验收面）。

### 2.22 rev11a：排队闸跟随形态回流——读数源从引擎运行时轮询改为启动配置文件定死值（2026-11-18 · 口径变更回流 · 三套全绿）

背景（票 `2026-11-17-ledger-gate-follow-rev11a`，效力来源＝人类 23:13 裁定 INTK-0003 逐字「引擎侧自己往下压和网关有什么关系？网关只负责卡住上限，引擎自己爱干什么干什么！」＋00:31 续话 INTK-0004「难道这个数字启动之后还会变吗？只要 Strata 启动一次没有死掉就不用重读啊！」）：rev11 的 R-2 读源（后台线程轮询 `/v1/status` 读运行时 `concurrency.serving`）被 23:13 裁定替换——那是引擎内部降级事务，越出网关「卡上限」职权。本票续工改造 db87ddd 现头（非回退重开）：跟随的有效 limit＝`strata_config` 所指 Strata 启动配置文件顶层 `"parallel"` 定死值；每请求仅一次 `os.stat`，`(st_mtime_ns, st_size)` 守卫命中用缓存（零 open 零解析），变了才重读——改文件保存即效、无需重启（00:31 口径：数字启动一次定死不重读；守卫≠被禁的引擎运行时读数缓存）。失败态两态同一条＝缓存作废＋当请求退 `max_inflight` 静态兜底（不沿旧值、不缓存坏值）。回退链收缩两级。**红线五条**：无拒绝态；不触在飞；缺省零回归（基数锚 db87ddd，除 X-4 明列作废三条外全部原样通过）；热路径零新增上游调用零新增锁（跟随态亦零上游 GET，每请求一次 os.stat ~4µs）；裁定落实＝轮询系六项 grep 归零（`_follow_loop`/`_engine_status_fetch`/`_engine_reading`/`gate_follow_poll_s`/`global _engine_reading`/main() 挂点）。**验收重心不变＝防误杀族③-13~17/T-4 四断言零改动**（limit 来源与等待环正交）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | X-1 拆净 `_engine_status_fetch`/`_follow_loop`/`_engine_reading` 声明注释/main() `gate-follow` 线程挂点；X-2 `FOLLOW_DEFAULTS` 整删（缺省 False 由 `c.get("gate_follow") is True` 承载，poll 键消费体已拆＝留之即死码）；X-3 `_gate_params` follow 分支重写＝两级回退（文件读数→静态兜底），last-good 档作废；A-1 `_strata_parallel_parse(path)` 纯解析 helper（int≥1 取原值不钳制＝钳制归引擎 A-4；False/None/缺席/bool/非 int/负→1＝引擎单发语义 `server.py:3594-3602` 实证；一切读失败 None 不抛）；A-2 `_strata_parallel_limit(c)`＋模块级 `_strata_parallel_cache=(path,(mtime_ns,size),limit)`——函数体首行 `global _strata_parallel_cache`（B-1 修·rev11 D1 同族坑第二次·教训注释就近登记）、`os.stat` 抓 `except Exception`（NUL 路径抛 ValueError 非 OSError 族·QA 探针实证）、守卫命中零 open 零 parse、stat/解析失败＝缓存作废退静态、无锁纪律＝单名整体重绑元组（GIL 原子）并发 miss 重复解析幂等；A-3 注释＝`max_inflight` 仅两用途（follow 假固定值＋follow 真读失败兜底，在岗两值同填人类已裁数 2）；顶部 `from paths import expand_path`（paths 本就是硬依赖） | 网关只卡启动配置上限（23:13 字面执行）；mtime 守卫贴 00:31「不重读」且消掉纯启动一次形态的换脑滞后窗口（票裁 A-2 三条理由在册）；无文件 last-good＝事故退兜底比沿旧值可解释 |
| `config.template.json` | 删 `"gate_follow_poll_s": 5`；`gate_follow` 后新增 `"strata_config": ""`；comment 跟随段整改写（含「rev11 运行时轮询读法已废」如实登记＋mtime 守卫口径＋兜底建议） | 缺省零回归从模板起；不留死键 |
| `selftest_proxy.py` | X-4 作废三断言逐名删除登记（`gate:follow limit tracks engine serving`/`gate:follow last-good on status loss`/`gate:follow poll bypasses gate and records nothing`——对象＝R-2 作废面，非断言质量缺陷）；X-5 stub `/v1/status` 分支降形＝只计数＋回固定值（保留理由＝③-4 判据证据面·票裁 A-5），`STATUS_MODE`/`STATUS_SERVING` 声明与非 T-4 消费删除，**T-4 组头钉态行保留原样**（②-2 禁动面·v3 C-1 写死；删声明后成无害死写）；K-1 `gate:follow boot fallback to static max_inflight` 改体留名（`strata_config` 指不存在路径替代 STATUS_MODE 机制，主张不变）；A-4 新断言 `gate:follow limit from strata_config parallel`（文件 1 vs 静态 2 判别＋改写文件 mtime 守卫失效 ext limit 1→2＋第四请求守卫命中恒 2）＋`gate:follow file failure falls back to static`（缺文件退静态 1＋运行中改指坏 JSON 读数仍 1＝坏值不入缓存）；A-5 `gate:follow on still never polls upstream`（跟随组全程 stub hits=0）；T-4 防误杀组零改动 | 新三断言承接作废面行为验证；③-4 判据机械承载；防误杀族＝验收重心零降级 |
| `README.md` | §八 跟随段改写＝文件读形态口径（「不跟、不问」字面＋缓存≠「不缓存」禁语的区分句就近写明）；§九 11/12/13 改写（11＝mtime 守卫即时性＋进闸快照不变；12＝沿原文含文件改小；13＝两级回退＋「引擎往下压网关不跟＝设计语义非缺陷」换写句＋中途不可读事故退兜底补句） | 边界不许粉饰；防「不缓存」禁语误读自相矛盾 |
| `MANIFEST.md` / `CHANGELOG.md` | 本节＋rev11a 条目（根因段如实登记 R-2 被 23:13 裁定替换·INTK-0003 指针逐字引用，不粉饰不静默覆盖） | 登记 |

**验收读数（票③逐条）**：闭集 diff 外零文件；proxy **41/41**（41−3＋3）连续三跑稳定、monitor **54/54**、watchdog **16 passed 0 failed**；`grep -c '^PASS  gate:'`＝**19**（10＋防误杀 4＋保留跟随 2＋新增 3）；作废三名输出归零；`urlopen`＝**3**（回 e791a75 基线）、`v1/status`＝0、`threading.Thread`＝**1**（回基线）、`global _engine_reading`＝0、六名复合 grep＝0、`gate_follow_poll_s`（代码）＝0；锁计数逐值不变 Lock=1/Condition=1；缓存面落位 `_strata_parallel_cache`≥1/`_strata_parallel_limit`≥2/`st_mtime_ns`≥1/`global _strata_parallel_cache`≥1/float `st_mtime` 禁语＝0；新断言两枚 PASS＋boot fallback 仍 PASS（改体留名）；防误杀族四名 PASS＋族面 diff 零行；Gate 本体零改动；红线一机检 `(429|409)`＝0；模板落位 OK；README `gate_follow_poll_s`/`fit_parallel`/`最后一次成功读数` 三枚归零＋「不跟、不问」≥1＋CHANGELOG `23:13`/`INTK-0003` ≥1 各。**文件数不变**。**在岗动作属票后置**（删 `gate_follow_poll_s`＋加 `"strata_config": "D:/Strata/strata-unsloth-ud-iq4_xs.json"`＋换脑窗口主理人另排，不在本票验收面）。

### 2.23 rev12：排队闸拦截事件独立日志——每个入栈请求留「核实在飞＋放行决策」证据（2026-11-18 · 功能新增 · 三套全绿）

背景（票 `2026-11-18-ledger-gate-log`，效力来源＝人类 08:02 逐字 INTK-0005「如果真实出现了拦截，我希望你能够做成独立的日志」＋08:04 补令（续 INTK-0005）「让我能够确定，你对每次入栈请求都做到了核实在飞进程并决策是否放行，不要和记账日志放在一起」）：拦截可见性此前全押观测快照面（ext.json push＋总账 `queue_wait_ms` 字段），事件流面缺席——快照答不了「拦了几次、拦了谁、等了多久、有没有被强发」，也证不了「每次入栈都核实过在飞并做过决策」。本票只加观测输出，闸语义零变化。

**事件行字段闭集（写死·禁增禁减·禁记请求体内容）**——文件 `data/gate-events-YYYY-MM-DD.jsonl`，Recorder 按天分文件同总账机制：
- `admitted` 行＝`{ts, event:"admitted", route, model, key, fp, limit, stream, inflight_at_decision}`（快路直放；`inflight_at_decision` < limit＝「核实到有空位才直放」）；
- `queued` 行＝`{ts, event:"queued", seq, route, model, key, fp, limit, stream, inflight_at_decision}`（进闸瞬间；读数 ≥ limit）；
- `released` 行＝`{ts, event:"released", seq, route, model, key, fp, limit, stream, waited_ms, heartbeats, forced}`（放行/强发时刻；`seq`＝queued/released 互查键；`heartbeats`＝实发帧数口径；`forced`＝等满 `gate_wait_s` 强发可辨识）。
`key`/`fp` 与总账同款口径（密钥标签/指纹，非请求内容）。`event/seq/inflight_at_decision/heartbeats/forced` 禁入 `requests-*.jsonl` 键面（红线六·补令字面）；总账 `queue_wait_ms` 保留不动、双写互证、事件日志＝拦截/决策查证权威源（票裁 A-4）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | G-0 `Recorder.__init__` 加 `prefix="requests"` 默认参＋`self.prefix`＋文件名 f-string 参数化（默认值使既有 `Recorder(out)` 调用逐字节同形）；G-1 `Gate.acquire` 尾参 `on_event=None`（返回类型仍 `-> int`）＋局部量 `forced/beats/enq_at/fast_admit/adm_at`＋**锁内决策读点**（快路 `adm_at = self.inflight` 在 `inflight += 1` 前；入队 `enq_at = self.inflight` 同锁内）＋快路出锁发 admitted 后 `return 0`（②-2 唯一允许语义触碰：返回值/条件/零等待不变）＋入队 off-lock queued 挂点（rev10a push 同刻同纪律）＋expired 分支 `forced = True`＋`on_beat()` 成功返回后 `beats += 1`（实发口径）＋返回前 off-lock released 挂点；三挂点全 `except Exception: pass`；G-2 `Handler.gate_rec` 类属性＋`tag, fp = key_identity(...)` 上提复用（try 块内原调用删除，同请求值逐位相同）＋`_gate_event` 闭包装配闭集字段；G-3 main() `Handler.gate_rec = Recorder(out, "gate-events")`（构造不建文件＝闸关零文件零新字节） | 08:04「核实在飞」落点＝读数与判定同一临界区，禁出锁补读污染；off-lock 纪律沿 rev10a；冻结 token 面 `-w` 口径 ±行＝0 |
| `selftest_proxy.py` | K-0 新标记键三枚 `KEY_GE1/KEY_GE2/KEY_GE3`（＋FP＋cfg2 三行 label；禁复用 KEY_FAST/KEY_WAIT/KEY_3RD——QA 票前审 D-1 断言 23 撞计数案）；H-0 `gate_events(tmp)` helper＋`GEV_FIELDS`/`GEV_SEP_KEYS` 闭集常量＋`import glob`；G-C `gate:gate-events no file with gate off`（T-1 全程闸关零文件＋总账在场对照）；G-A `gate:gate-events queued line visible while still queued`（排队中 queued 行已在盘＝进闸即写行为证＋读数 1/1＋route 去 query 值＋总账 scan 无决策键＋released seq 吻合/forced False/heartbeats≥1/waited≥400；收尾 cfg 自恢复）；G-B `gate:gate-events forced line on gate_wait_s expiry`（非流式强发 forced True/waited≥900/heartbeats=0/stream False/行序 queued<released）；G-D `gate:gate-events admitted line carries decision reading`（专用 KEY_GE3 直放留痕 0/1＋无 queued/released＋闭集＋总账 scan）；既有 41 断言零改动零作废；T-4 防误杀族零改动 | 验收重心族③-13＝每次入栈决策可查证；键专用防计数污染 |
| `README.md` | §八 新增「排队闸拦截事件独立日志（rev12）」段（三形态＋决策证据口径＋分离红线＋双写互证＋**不记请求体内容**隐私口径＋heartbeats 实发 vs beat_total 应发不混读＋缺省零回归＋写失败沿总账纪律）；§九 新增第 14 条（写失败丢行不毁流不进账本＋无 fd 自愈不粉饰） | 边界不许粉饰；隐私闭集口径登记 |
| `MANIFEST.md` / `CHANGELOG.md` | 本节（含事件行三形态字段闭集全表）＋rev12 条目（发行头 rev12 行） | 登记；08:02/08:04/INTK-0005 指针入 CHANGELOG |

**验收读数（票③逐条）**：闭集 diff 外零文件＝0；proxy **45/45** 两跑稳定（41＋新 4 只增不减）、monitor **54/54**、watchdog **16 passed 0 failed**（两套测试文件 diff 零触碰）；`grep -c '^PASS  gate:'`＝**23**（基线 19＋新 4）；防误杀族四名 PASS＋族面 diff 零行＝0；既有 gate 断言删除行＝0；`urlopen`＝3/`threading.Thread`＝1/Lock＝1/Condition＝1 逐值不变；`(429|409)`＝0；冻结 token（`-w` 口径·v3 扩 `self.inflight <`/`self._seq +=` 两枚）±行＝**0**＋`on_event=None) -> int`＝1；`queue_wait_ms`＝1＋diff ±行＝0＋diff `rec[` 加行＝0；落位 `gate-events`≥1/`gate_rec`≥3/`inflight_at_decision|adm_at|enq_at`≥6；README `不记请求体内容`/`gate-events-`/`核实在飞`、CHANGELOG `08:02`/`INTK-0005`/`08:04`、MANIFEST `rev12` 各≥1。**无新配置键·模板零触碰·文件数不变**。**在岗换脑属票后置**（主理人另排安全窗口；监视页/日报消费 gate-events＝另票）。

### 2.24 rev13：日报补排队闸拦截三指标——`## 排队闸拦截统计` 节四态口径（2026-11-19 · 功能新增 · 四套全绿）

背景（票 `2026-11-19-ledger-gate-daily-stats`，效力来源＝人类 00:19 逐字 INTK-0007「网关日报需要补充报告当前拦截入栈次数，拦截请求的最长等待时间和平均等待时间」）：rev12 事件日志已落但日报未消费（rev12 票④明示「日报消费 gate-events＝另票后置」，本票即该后置票）。日报新增 `## 排队闸拦截统计` 节（落位＝「覆盖窗口」后、「按小时分布」前），三指标＝拦截入栈次数（当日 `gate-events` `queued` 行数）、最长等待／平均等待（当日 `released` 行 `waited_ms` max/mean，ms 取整＋秒一位小数）；四态状态机两态禁混淆：A 有当日事件文件（三指标＋补充观察列 released/forced/heartbeats＋跨日口径标注「N 项等待自前日跨入」）／B 无文件但总账有 `queue_wait_ms` 行→**回填口径**（在岗 11-18 及以前换脑前不产事件文件，逐事件数据不可恢复——同源字段回填＋显式降级标注，非编造）／C1 config 静态关闸→「闸未启用」文案不出数字／C2 开闸（含 gate_follow）无事件→0／—＋「按生成时刻 config 判定、回填历史日时该判定可能失真」诚实标注。`daily_report.py` 纯插入（diff 删除行＝0），`build_report` 签名不变、幂等/skip/`--day`/`--all`/`--reported` 机制零触碰。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `daily_report.py` | G-0 新 helper 两枚（`pct()` 尾后、`build_report` 前）：`load_gate_day(out_dir, day)` 按日读 `gate-events-<day>.jsonl`（Recorder 按 ts 路由＝无需跨文件扫描）＋`gate_section(out_dir, day, req, cfg)` 四态统计（只出聚合量·隐私红线四；缺数据标注缺口不外推·红线五）；G-1 挂点两行（覆盖窗口节尾 `out.append("")` 后）：`out.extend(gate_section(cfg["out_dir"], day, req, cfg))` ＋ `out.append("")`——全部纯插入，既有行零修改零删除 | 三指标＝00:19 已裁口径直译；B 态回填＝A-3（禁编造≠禁回填：同源字段证据＋显式标注）；两态判别证据链＝A-2（文件→总账佐证→config 现值三级） |
| `selftest_daily_report.py` | **新文件**：fixture 驱动回归套（纯标准库、无网络、不起服务、每态临时盒用完即弃），15 断言全 `report:` 前缀——节位／A 态四读数＋跨日计数＋补充列／B 态回填标注＋三指标／C1 文案／C2 零值文案／C1-C2 互斥双向 scan／隐私 scan／幂等 True→False／`--day` force 重写／既有四节序不变（红线一行为证） | 四态＋跨日＋回填＋幂等＋隐私＋节位机械可验收（②-4 N≥14）；独立成文件不入 proxy 套＝A-6（45 断言冻结面不碰） |
| `bootstrap.py` | `REQUIRED` 加 `selftest_daily_report.py`（一行，其余零改） | 新测试套入必需文件清单 |
| `README.md` / `MANIFEST.md` / `CHANGELOG.md` | 日报条目补闸统计节口径一句／本节＋文件清单新行／rev13 节（含 00:19 需求字面＋四态口径＋「在岗 11-18 及以前逐请求闸数据不可恢复→回填口径」登记） | 登记 |

**上线不依赖换脑**（路由件⑧）：A/C1/C2 及 B（fixture 总账）验收全在测试环境；生产闸数据产出依赖换脑自动任务（票外观察面）。网页报表 `html_report.py` 消费 gate-events、监视页闸统计＝仍另票后置。

### 2.25 rev15：监视页排队显示改版——独立「等待中」卡撤销并入状态卡＋汇总行日期口径（2026-11-19 · 人类直令 · 四套全绿）

背景（票 `2026-11-19-ledger-monitor-date`＋人类 13:45 直令与 INTK-0010）：「等待中」独立卡信息量过低——排队信息并入顶部模型状态卡，区分网关队列/引擎队列、有排队时标签带数字；汇总行「自 周二00:21」跨周歧义→至少实际年月日期（写死可锁格式 `YYYY-MM-DD HH:MM`，票 A-1 弃 `toLocaleString`）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor.js` | `renderState(m, gate)` 增 gate 参：排队徽标任一队列 >0 亮＋带总数（`排队 N`）；标签行三文案「网关队列 N 个在等闸」／「引擎队列 N 个在排队」／「排队 N（网关 a · 引擎 b）」；rev10 `renderGate` 撤销换 `pruneStaleGateCard()`（每 tick 清 `card-gate` 缓存残留）；汇总行 `sinceStr` 格式化 `{weekday,hour,minute}`→`{year,month,day,hour,minute}` | 两队列语义分置（`/ext.json gate.queued` vs `/metrics live.queued`）不混读；旧在岗页缓存防残留 |
| `selftest_monitor.py` | 7c 段 gate smoke 断言改版：独立卡三态永不出卡＋状态卡标签承载「网关队列」字样＋归零回退 idle（断言数不变 54） | 行为守卫随改版反转 |
| `README.md` / `MANIFEST.md` / `CHANGELOG.md` | 闸段监视页口径一句改写／本节／rev15 节 | 登记 |

生效＝同步在岗即生效（`_read_asset` 每请求现读盘），不依赖换脑。

### 2.26 rev16：双后端支持——Basalt 启动配置闸解析＋监视页逐槽状态＋进度条速度表退路（2026-11-19 改动 · 2026-11-21 合仓转正 · 四套全绿）

背景：在岗引擎新增 Basalt（basalt_config.json 形态）后，rev11a 的 `gate_follow` 只认 Strata 顶层 `parallel`，Basalt 形态会被判为「读失败」退静态兜底；监视页对 basalt `/slots`（带 `state` 逐槽）与 `live.max_tokens=None` 两态无呈现口径。

**形态警示（如实登记）**：本 rev 四文件改动直接发生在运行时部署面而非本地仓＝「部署面裸改」窗口实例；2026-11-21 会话对拍发现，按「仓为基底＋仅四较新文件覆盖」合回（禁单向覆盖——部署面当时还缺 9 个仓跟踪文件），备份 `strata-ledger-proxy-BACKUP-20261121`，commit `542eb74`。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | `_strata_parallel_parse` 双形态：顶层 int `parallel`（Strata，语义沿 rev11a）；无顶层键而有 `models[]` 列表（Basalt）→取各条目有效 parallel 的 **max**，无效条目贡献 1；两形态皆无＝None＝失败态退静态，绝不猜 | Basalt 单显存一轮一脑，在岗条目文件不可判→闸只卡上限（INTK-0003 裁定口径延伸）；失败态语义与 rev11a 一致 |
| `monitor.js` | `renderState` 增 slots 参＋闸态固定行（`state-gate`）：最大并发＋逐槽「读取 n · 生成 n」（basalt）／「运行 n」（Strata `is_processing`）／live 聚合退路＋闸排队＋引擎排队；`fetchSlots()` 2.5s abort；进度条两口径（`max_tokens` 完成度／速度表基线 227 tok/s＝本机 basalt 满载实测 226.9） | 人类 2026-11-19 口径＝闸态一行常驻；两引擎 `/slots` 同路径不同形状，取数与形状解析分离；basalt 不报 max_tokens 时进度语义不谎报 |
| `monitor.html` | `state-gate` 锚点行 | 闸态固定行落位 |
| `selftest_monitor.py` | 闸行三态断言（无 slots／basalt 逐槽／Strata 聚合）54→**57/57** | 三退路各有守卫 |

selftest 2026-11-21 转正复跑：monitor 57/57、proxy 45/45、watchdog 16 passed 0 failed、daily_report 15/15。`gate_follow` 缺省 false 行为不变＝缺省零回归沿例。

### 2.27 仓名/包名更名：strata-ledger-proxy → token-ledger-proxy（2026-11-21 · 决策者拍板 · 四套全绿复跑）

背景：命名评估中「搜索发现性」为最弱一层（旧名无 llm/token/usage 任一搜索词）；决策者 2026-11-21 拍板彻底更名（曾议「保留 strata 蹭主仓热度」口径作废）。

| 改动面 | 内容 | 兼容处理 |
|---|---|---|
| GitHub 远程仓 | `petercham/strata-ledger-proxy` → `petercham/token-ledger-proxy`（API PATCH 2026-11-21） | GitHub 自动重定向旧 clone 链接，老用户不断 |
| 服务示例三件改名 | `strata-ledger.service`→`token-ledger.service`；`com.strata.ledger.plist`→`com.token.ledger.plist`（Label 同步 `com.token.ledger`）；`Strata ledger watchdog.vbs`→`Token ledger watchdog.vbs` | **已装旧自启件的老机器不用动**——旧文件名在旧安装里已复制/挂快捷方式，路径引用自身；仅新装用新名 |
| VBS 解释器变量 | `STRATA_PYTHON` → `TOKEN_LEDGER_PYTHON` | 代码级兼容：旧名 `STRATA_PYTHON` 保留为退路，两旧新机器行为不变 |
| `config.template.json` / `config-examples/*` | `"name"` 改 `token-ledger-proxy` | 在岗 `config.json` 属机器本地文件不随仓改；`name` 键仅展示用途，新旧混用无行为差 |
| `README.md` / `SKILL.md` | clone 地址、cd 目录、自启件文件名、标题区（新标题「Token 账本反代工具（Strata / Basalt 兼容）」——Strata 关键词保留在标题括号内，蹭热与通用化兼顾）；SKILL frontmatter `name: token-ledger-deploy` | 宿主 Agent 按新名加载；旧会话缓存旧名不报错 |
| `ledger_watchdog.py` argparse 描述 / `monitor-sprite.svg` 注释 / `start.bat` 窗口标题 | 旧名→新名（start.bat 保持 GBK+CRLF，仅字节级替换 ASCII 串） | 纯展示文案，零契约触碰 |
| `tickets/` 三张历史票 | **不改**——append-only 证据件，其中 `D:\Projects\strata-ledger-proxy` 路径字样为当时事实 | 历史如实性优先 |
| CHANGELOG/MANIFEST 历史节旧名 | **不改**——历史登记当时事实；仅发行版本表头加更名说明 | 同上 |

功能代码零触碰（除 argparse 描述行与注释）；更名后四套自测复跑全绿（见 2.26 复跑读数口径）。

### 2.28 rev17：看门狗引擎看护——一快捷方式拉起全套（2026-11-22 · 功能新增 · 四套全绿）

背景（人类直令）：看门狗同时看守反代与其后端引擎；当前后端（Strata/Basalt）直接在看门狗配置里声明；Windows 启动目录只留一个看门狗入口即可拉起全套。此前引擎自启挂在独立登录自启链（Strata autostart.bat），与看门狗双入口并存。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `ledger_watchdog.py` | 新增 `read_engine_settings()`（每轮热读：`guard_engine`/`engine_backend`/`engine_launch{cmd,cwd}`/`engine_grace_s`）＋`launch_engine()`（detached 子进程，同反代纪律）＋主循环引擎看护段（独立 try，异常不拖垮反代循环）；upstream 尾端口解析（含 IPv6 括号形制）；启动日志 guard ON/off 两态明示 | 缺省 `guard_engine=false`＝与 rev16 逐字节一致＝缺省零回归沿例；cmd 非法当轮静默关闸＝坏配置不崩循环；grace（缺省 120s）＝模型加载期端口本就关，防重复拉爆显存 |
| `config.template.json` | 四键入模板＋comment 登记（含划界：Strata 官方壳自带 restart，用 Strata 保持 false 勿双看护） | 配置即口径真源 |
| `selftest_watchdog.py` | 16→**31**：看护单测 8＋集成 7（热开闸/拉起/宽限抑制计数=1/宽限后补拉计数=2/反代存活/缺省日志态/日志标注） | 行为面全覆盖 |

划界：引擎带外启动＝看门狗不认领进程所有权、仍按端口探测；Basalt 的 serve 壳自带"壳内引擎"restart，壳进程本身无人看＝Basalt 开 guard；Strata 官方壳自带引擎看护＝保持 guard 关。在岗部署＝config.json 加四键（basalt 形制 cmd 抄 `basalt/run-basalt.bat`）＋启动目录收敛为单入口（旧两条自启链件移出留档，旧 usage 采集链随 autostart 退役——账本已由本包接管）。

selftest：watchdog 31/0、proxy 45/45、monitor 57/57、daily_report 15/15（2026-11-22 本机复跑）。

### 2.29 rev17a：引擎看护首查修复 `last_engine_launch` 0.0→None（2026-11-22 · 缺陷修复）

`ledger_watchdog.py` 看护循环：宽限判定 `now - last_engine_launch < grace` 在进程从未拉过引擎时误吞首查——Windows 快开机时 `time.monotonic()` 起点值小（实测开机后仅 ~85s < grace 120s），看门狗上岗后近两分钟不拉引擎。修＝初值 `None` 显式表达"从未拉过"，首查立即放行；仅约束本进程自拉后的窗口。触发场景＝重启实机验证（01:32 开机→01:33:53 反代补岗→01:34:26 引擎补岗→90s 后就绪；断连窗口≈开机至看门狗上岗 1.5 分钟＝用户报"本地后端连不上"的直接归因）。既有集成断言（宽限内抑制/宽限后补拉）不回归＝watchdog 31/0。单文件改动，配置面/探测面/反代面零触碰。

### 2.30 registry 契约 v2：layer 行族＋三标量槽位＋两条 map 迁移（2026-11-23 · OPS-1123-LOADSWEEP-T1 · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `benchmark-registry.json` | 顶层追加 `schema_version: 2`＋`contract_note`（layer 行族语义自述：anchor＝官方社区口径行 / map＝容量扫描行携扫描序列＋三导出标量 / calibration＝专家覆盖线快照）；两条既有记录尾部追加 `layer`/`template_id`/`model_pack`/`engine_version`/`scalars`/`scalars_note` 六键，迁移为 map 行；三标量槽位（`saturation_knee`/`steady_tok_s_per_lane_at_knee`/`prefill_tok_s`）全 null＋缺测实注；全部旧键旧值字节冻结（append-only，无 BOM＋CRLF 字节形态保持） | 母票 OPS-1123-LOADSWEEP T1＝registry 立为汇聚点契约；标量数值无实测来源不得凭空填写；`/capabilities` 对 registry 整包透传（`collector_proxy.py` 零改动、`GATEWAY_VERSION` 不动） |
| `tests/selftest_registry.py`（新增） | R-1 可解析／R-2 顶层契约在场／R-3 逐行 schema（layer 枚举＋scalars 恰三槽闭集＋null 须有注）／R-4 旧两条逐键常量锁＋map 迁移锁／R-5 import 直调 `_capabilities_payload` 桩 handler（upstream 指必然不可达端口）锁响应结构＋透传；6/6 | 契约变更须有机械回归锁；不起服务、不触在岗 8080/8787、零引擎流量 |

划界：anchor/calibration 行不在本票立行（候官方口径行入池＝T4 侧、覆盖线快照＝OPS-1123-TUNEADVISOR T0 产出）；`/capabilities` 不加 layer 过滤参数（候裁 H-2 按缺省采纳＝T1 零加）；`schema_version` 取值＝整数 2（候裁 H-1 按票面缺省采纳）。

### 2.31 rev17k：`GET /gateway/status` 统一状态面 unified-status/v0（2026-11-23 · OPS-1123-GWSTATUS · 功能新增 · 四套全绿）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `collector_proxy.py` | 描述更新：反代＋记账＋日报＋监控之外，新增只读路由 `GET /gateway/status`（unified-status/v0）。新增模块级函数 `_gateway_status_payload`（置于 `_capabilities_payload` 后、`key_identity` 前）＝envelope 五字段（`schema`/`machine_id`/`domain`/`generated_at`/`ports`）＋ports 行契约（`vport`/`engine`/`gpu_bind`/`vram_gb`/`available`/`current_tasks{in_flight,queued}`）；`do_GET` 在 `/capabilities` 分支后插新分支（形制逐字沿 capabilities＝JSON 200＋no-store＋CORS＋异常降级体，只匹配精确路径，永不转发 upstream、零账本行）；`GATEWAY_VERSION` rev17i→rev17k。合成口径：`available = serving − Gate.inflight`（serving＝闸 limit 或引擎启动配置槽位，皆不可得→null；不钳位，超跑如实为负）；gate 读数只经 `Gate.snapshot(limit)` 持锁读面；`machine_id`＝config 可选键，空/缺退 `socket.gethostname()`；`gpu_bind`/`vram_gb`＝config 可选键 `machine_profile` 申报，键/子键缺位→null（不推断）；speed_bias 无档案＝整字段缺席（v1 一律缺席，代码零 registry 读）。`Gate` 类零改动；既有路由零改 | NAS 算力池调度侧一发请求读到本机 LLM 网关身份/容量/在务读数（契约 v0.2 §10·issue petercham/token-ledger-proxy#1 实装项）；新键全可选＝现网 config 零改可跑；零 upstream 流量、零鉴权沿 /health 先例 |
| `tests/selftest_gateway_status.py`（新增） | import 直调桩套（不起服务、零端口、零账本、零 registry、零 config.json；临时件落 `.scratch/OPS-1123-GWSTATUS/` 套尾清零）：GS-1 envelope 五字段闭集锁／GS-2 ports 行闭集锁＋speed_bias 键缺席锁／GS-3 machine_id 来源锁（申报值与空/缺席退 hostname 两段）／GS-4 available 合成式锁（limit−inflight、超跑负值不钳位、live waiter 计 queued、serving 退引擎槽位、两源皆缺→null）／GS-5 machine_profile＋engine_backend 申报形态＋半截申报 null 形态；18/18 | envelope/行闭集/合成式/来源态的逐条机械回归锁，桩法沿 LOADSWEEP-T1 A-6 先例（import 安全性实证：main() 卫底下、模块级零副作用） |
| `tests/selftest_proxy.py` | 新增一条在岗用例 `T-GS:route /gateway/status live shape`（挂 stage-one GET 断言组后·真起 throwaway 服务态断 200＋Content-Type json＋五字段在场＋`ports[0].vport`==PX_PORT＋speed_bias 键缺席）；除此零改动，套数 45→46 | 路由挂点必须过真服务（比纯桩进一步＝do_GET 分支插入点在位且既有 /health、/v1/models 回归自证同段照跑） |

回归读数（开工基线 3b11be3 上复跑）：proxy **46/46**、watchdog **RESULT: 31 passed, 0 failed**、monitor **57/57**、daily_report **15/15**、辅套 registry **6/6**（全退出码 0）。禁动面：`config.json`/`config.template.json`/`benchmark-registry.json`/`monitor*`/看门狗/日报/母件票——diff 面＝票面②-1 闭集六文件。候裁四点对齐放行件：H-1＝A-4、H-2＝A-5（在场但 null）、H-3＝A-6（v1 一律缺席）、H-4＝bump 采纳·目标值 rev17k（rev17j 已被 DOCSRENAME 拍占用）。

### 2.32 OPS-1123-ROOTLAYOUT-T1：仓根分层迁移——白名单九件＋五区下沉＋引用链随动（2026-11-23 · 纯迁移零功能 diff · 六套套数不变）

仓根收敛白名单九件（H-8 裁①）；19 行映射表照录（17 条 git mv＋2 新建）：

| # | 旧路径 | 新路径 | 方式 |
|---|---|---|---|
| 1 | paths.py | gateway/paths.py | git mv |
| 2 | collector_proxy.py | gateway/collector_proxy.py | git mv |
| 3 | ledger_watchdog.py | gateway/ledger_watchdog.py | git mv |
| 4 | switch_proxy.py | gateway/switch_proxy.py | git mv |
| 5 | watchdog-launcher.py | gateway/watchdog-launcher.py | git mv |
| 6 | watchdog-console.bat | gateway/watchdog-console.bat | git mv |
| 7 | monitor_ext.py | monitor/monitor_ext.py | git mv |
| 8 | ext.js | monitor/ext.js | git mv |
| 9 | monitor.js | monitor/monitor.js | git mv |
| 10 | monitor.html | monitor/monitor.html | git mv |
| 11 | monitor.css | monitor/monitor.css | git mv |
| 12 | monitor-sprite.svg | monitor/monitor-sprite.svg | git mv |
| 13 | html_report.py | reporting/html_report.py | git mv |
| 14 | daily_report.py | reporting/daily_report.py | git mv |
| 15 | api-price-table.csv | data-defs/api-price-table.csv | git mv（内容零动） |
| 16 | benchmark-registry.json | data-defs/benchmark-registry.json | git mv（内容零动） |
| 17 | legacy/README.md | docs/README.md | git mv |
| 18 | （新建） | docs/STRUCTURE.md | 新建（S-12） |
| 19 | （新建） | .workbuddy/swb-anchor | 新建（gitignore 域，S-13） |

随动文件行数清单（只改定位/引用行，断言语义零改）：`gateway/paths.py` 2 行（PKG_DIR 上溯＋docstring 补注）；`gateway/ledger_watchdog.py` 锚段 6 行（HERE/PKG_ROOT/CONFIG/LOG 锚改包根，A-1）；`gateway/switch_proxy.py` 锚段 5 行＋fallback `out` 2 行（A-1 同锚）；`gateway/collector_proxy.py` 引导段 3→6 行＋registry 两坐标 2 处＋调度线程 `scripts_dir` 1 行＋注释 1 行（GATEWAY_VERSION 零动）；`monitor/monitor_ext.py` 0 行（S-6 裁零改）；`reporting/daily_report.py` 1 行；`reporting/html_report.py` 1 行＋注释文案 3 处补 `data-defs/`；`bootstrap.py` REQUIRED 16 项补前缀＋sys.path 补 1 行＋--selftest 三套补 `tests/` 前缀（S-16/A-6）；`start.bat` :8／`start.sh` :13／`start-proxy.bat` :10（H-8 裁①留根）各 1 行；`gateway/watchdog-console.bat` 两处补 `\gateway`（GBK 字节面）；`gateway/watchdog-launcher.py` :24 一行（BOM+CRLF 保持）；`service-examples/` 三件各 1-2 行；`config.template.json` :25 comment 串两处；`README.md` 九处／`INSTALL.md` 五处命令前缀随动；`tests/selftest_proxy.py` 1／`selftest_watchdog.py` 1／`selftest_monitor.py` 7／`selftest_daily_report.py` 1／`selftest_registry.py` 2（:29＋:161，放行件勘误口径）／`selftest_gateway_status.py` 1。

回归读数：六套套数锁＝proxy **46/46**、watchdog **RESULT: 31 passed, 0 failed**、monitor **57/57**、daily_report **15/15**、registry **6/6**、gateway_status **18/18**（迁移后不变＝断言零改机检）。`GATEWAY_VERSION` 零 bump。禁动面：两域 `config.json`、`benchmark-registry.json`/`api-price-table.csv` 内容、前端五件字节、在岗 8080/8787、启动夹实装 VBS、`D:\Strata-toolkit\**`。部署面同构迁移＋换载＝人工闸②（H-1/H-2）另呈。

### 2.33 OPS-1206-MONFE：监视页取数节奏与如实性包（2026-12-06 · 维护票 · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.js` | 取数分频（S-2：TICK_EXT_MS=1000 主循环节拍＋TICK_ENGINE_MS=2500 对 /metrics 与 /slots 时戳门控复用缓存，旧 TICK_MS 不保留）；可见性降频（S-1：TICK_HIDDEN_MS=10000 隐藏空拍不发 fetch，visibilitychange 回可见即时缩回全速）；状态行秒差（S-3：` · 硬件 Xs`／` · 闸 Ys`，gate 缺席不显闸秒差；lim「—」拆「未开启」vs「观测过期」两文案，capabilities 拿不到退观测过期）；反代版本（S-4：一次性拉 /v1/capabilities 取 gateway.version，失败整段省略不重试）；闸会话差分曲线（S-5：card-gate-curve 走 gate 区 prune 路径·豁免自身，口径＝本页会话，文案禁写「本日」，delta<0 进程重启重建） | P-1/P-4/P-5/P-9/P-6（产品件最小改法组） |
| `monitor/monitor_ext.py` | 仅两行（A-7）：gate 新鲜分支追加 out["gate_at"] = g.get("_at")（顶层可选键，随 gate 段同生死）；snapshot 竞态修＝发布时 out["gpus"] = [dict(g) for g in self._gpus] 逐行拷贝，后拍 setdefault 只写私有对象（S-6·P-8） | 闸秒差数据面＋兑现「HTTP handler 只读缓存快照」设计声明 |
| `tests/selftest_monitor.py` | 57→67：S-7 七项（cadence-visibilitychange gated／cadence-engine sources downshifted／freshness: status line carries source ages／gateway version from one-shot capabilities／gate diff curve (session scope)／ext.json optional key gate_at only（经 push_gate→_sample()→/ext.json 真实路径·QA Y-1）／P-8 published snapshot rows isolated）＋静态锁一项＋三模式 harness 在场一项＋gate 缺席不含 gate_at 辅断言一项（S-7 第六名第三判据独立成 rec）；两既有冒烟桩补 visibilityState:"visible" 缺省与虚拟时钟（防门控/分频误伤既有覆盖面） | 判据主体·机械可验收（票 ③-2） |

契约面：/ext.json 必选键语义与形态零改，只新增顶层可选键 gate_at；gateway/ 全域与 monitor/ext.js、monitor.html、monitor.css diff＝0；GATEWAY_VERSION 不 bump。回归读数：monitor 67/67、proxy 46/46、gateway_status 18/18、registry 6/6、daily_report 15/15、watchdog 35 passed, 0 failed。

### 2.34 OPS-1206-GPUDEDUP：监视页显卡行显存量文案去重（2026-12-06 · 维护票·微档 · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.js` | 仅 :489 单行：显存量模板尾删「 显存」（一空格＋两汉字），`...toFixed(0)} GB 显存` → `...toFixed(0)} GB`；同文件「显存利用率」「编码」「解码」等其余 parts 段零触碰 | 人类输入 INTK-0036：副行「X / Y GB 显存 · 显存利用率 Z%」连排重复，对齐用户样张「61.5 / 72 GB · 显存利用率 64% · …」 |

契约面：/ext.json 键面与形态零改（`monitor/monitor_ext.py` diff＝0）；`gateway/**`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css` diff＝0；`tests/selftest_monitor.py` 零文案断言锁该串，零改动（diff＝0）；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 67/67、proxy 46/46、gateway_status 18/18、registry 6/6、daily_report 15/15。

### 2.35 OPS-1206-GPUSPLIT：监视页显卡卡显存读数迁主数据行右列（2026-12-06 · 维护票·微档 · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.js` | cardHtml 骨架（S-1）：双列条件参数化 `twoCol = o.speed \|\| o.splitValue`，右列 `-ps` 标签缺省经 `esc(o.splitLabel \|\| "")` 承载（`o.speed` 卡片默认文案「解码/预填充」经条件式逐字保留、`-sp2` 波形组条件仍仅 `o.speed`＝不产空组＝A-1 机制裁 (b)）；renderGpus（S-2）：ensure opts 增 `splitValue: true, splitLabel: "显存"` 两键＋`-v` 写入块后新增 `-pv` 写入单行（条件＋模板＋缺数降级 `\u2013` 三元合并单行＝A-4 计数纪律）＋删 parts 显存段两行（`X / Y GB` 离副行，首段变「显存利用率」）；左列 util%＋模式徽章、`-s`、`drawSpark`（波形 util 语义）、parts 其余段零触碰 | 人类输入 INTK-0045＋规格件 PRD-20261206-GPU-CARD-LAYOUT 案二（双列）：显存实时大数字＋单位小字右对齐，「和速度卡片的结构相似」 |
| `tests/selftest_monitor.py` | 67→72：静态锁三枚（`gpu split-value skeleton (splitValue opts, no sp2)`／`gpu old mem segment in parts gone`／`gpu mem value rides pv slot`——grep -c 行计数语义沿票 A-4）＋node 行为锁两枚（`gpu card mem value rides main row (right-aligned)`：桩 mem_used_mib:100/mem_total_mib:24576 → `-pv` 含「0.1」「/ 24 GB」、`-v` 含 util＋MCDM、`-s` 不含显存段；缺数降级辅锁：mem_used_mib 缺席 → `-pv`＝`\u2013`）；既有断言零改动 | 判据主体·机械可验收（票 ③-2/③-3） |

契约面：/ext.json 键面与形态零改（`monitor/monitor_ext.py` diff＝0）；`gateway/**`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css` diff＝0（零新建 CSS 类，`.speed-values`/`.speed-prefill`/`.st-metric__value` 全复用）；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 72/72、proxy 46/46、gateway_status 18/18、registry 6/6、daily_report 15/15。

### 2.36 OPS-1206-GPUOVERFLOW：监视页显卡卡右列溢出修复（2026-12-06 · 维护票·微档 · 纯 css · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.css` | 追加三条显卡卡专属规则（插入位＝共享 clamp 规则 :177 之后）：`.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}`（两列间距 12px→8px）／`.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}`（右列大数字阶梯 20-32px→18-22px）／`.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}`（单位 14px→12px＋margin 4px→2px）；既有规则零改写（:119 nowrap 锚、:122 共享 small、:172 grid minmax 280、:174-176 共享 flex、:177 共享 clamp 逐字未动）；不引入新类名、不引入 `white-space:normal`/折行/省略号/裁剪 | 人类输入 INTK-0057：显卡卡改版（GPUSPLIT 上线后）右列「60.8」＋「 / 72 GB」整体超出卡片格子边界；根因＝:177 字号刻度是视口 vw 非卡宽，1920px 屏恒满档 32px，最窄卡内容宽 240px 装不下（票 ②-0 取证）。作用域＝属性选择器 `[data-mx-section="gpu"]`（骨架既有钩子，速度/CPU 等卡取值非 gpu＝结构上零命中）；数值系宽度预算算式（票 A-3，E-估算级） |
| `tests/selftest_monitor.py` | 72→73：新增 css 规则锁一枚 `gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)`——对 `/monitor.css` 响应体三条规则 verbatim bytes 断言＋`data-mx-section="gpu"]` 计数＝3；既有断言零改动（GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁、对齐锚锁全部保持） | 判据主体·机械可验收（票 ③-3/③-4） |

契约面：`monitor/monitor.js` 整件 diff＝0（js 零触碰硬门＝③-2，GPUSPLIT 全部锁面天然保持）；`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg` diff＝0；/ext.json、/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 键面与形态零变；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 73/73、proxy 46/46、gateway_status 18/18、registry 6/6、daily_report 15/15。已知边界（票 ④ 如实登记）：四位读数域内预算成立；五位读数（总显存 ≥100 GB）贴边风险命中即另票。

### 2.37 OPS-1206-PORTPREFLIGHT：selftest_proxy 测试端口占用预检＋孤儿自清（2026-12-06 · 维护票·微档 · 纯 tests · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `tests/selftest_proxy.py` | S-1 预检＋自清：新增 `port_free(port)`（connect 探针 timeout 0.3s）／`occupant_report(port)`（netstat 取 LISTENING PID＋wmic/Get-CimInstance 取命令行，失败 print 兜底不抛穿，输出含标记 `PORT PREFLIGHT FAIL`＋端口＋PID）／`CHILD_PROCS` 登记表＋`kill_tree(p)`（Windows `taskkill /T /F` 树级，POSIX terminate/kill），两处 Popen 后各一行 `CHILD_PROCS.append(proc)`，main() 序段 `global` 与 `tempfile.mkdtemp` 之间插 UP_PORT/PX_PORT 逐枚预检（占用→报料→`return 2`＝tempdir 未建子进程未起）；finally 现读三件套保留＋追加登记表全量 `kill_tree`；`--reap-orphans` 旗标（默认关）＝`reap_selftest_orphans` 只杀命令行含 `selftest_proxy.py`／`proxy-selftest-` 特征且 PID≠自身者。S-3 新锁两枚：`__main__` 前置闸门 `_preflight_selfcheck()`（本进程 bind 18080 假占→子进程 `--no-preflight-gate` 跑 main 必被预检拦→退出码 2＋stdout 含标记与端口号＋耗时 <15s→关桩断言 `port_free` 转真；rec 框架外＝退出码级不入 RESULT 账）＋主套 rec `preflight: port_free + CHILD_PROCS bookkeeping locked`（本件源码四needle 计数锁：def port_free=1／CHILD_PROCS.append(proc)=2／taskkill≥1／标记≥1）。既有用例体 :536-1564 语义零改动，46→47；无新依赖（stdlib only）、无新端口字面量（只复用 PX_PORT/UP_PORT） | 人类输入 INTK-0065：崩溃轮孤儿 LISTEN 测试端口→后续轮被孤儿答→账本写另一 temp＝确定性误红（QA-ACCEPT-20261206-GPUOVERFLOW §四-2 现场取证在册）。预检＝connect 探针统一判两通道劫持（票 A-1）；预检位 mkdtemp 前＋退出码 2 区分环境红（A-2）；默认只报不杀＋定向自清显式旗标（A-3）；假占用闸门＝拦截与恢复双面同轮可测（A-4）；登记表＋树级终止封 restart 覆盖缺口（A-5） |

契约面：`gateway/**`、`monitor/**`、其余四测试套、config 两件 diff＝0；/ext.json、/gateway/status、/health、/v1/* 键面零触；生产端口 8080/8787 零触碰不变；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：proxy ≥47/47（＋闸门＋假占用独立复跑拦截成立）、monitor 73/73、gateway_status 18/18、registry 6/6、daily_report 15/15；跑毕 netstat 18080/18787 LISTENING 计数＝0。已知边界（票 A-5 如实申明）：父体被外部击杀时 finally 不跑的孤儿＝由下一轮预检拦截＋`--reap-orphans` 定向自清兜恢复面，不由 finally 自身兜。

### 2.38 INTK-0075 直修：监视页显卡卡右列溢出二次修复（2026-12-06 · 直修·不出票·不走签字链 · 纯 css · 不占 rev 号 · 网关代码零改动）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.css` | 追加注释块＋两条显卡卡专属规则（插入位＝GPUOVERFLOW 三条 :184 之后）：`.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}`（右列不可压缩固宽）／`.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}`（右列值 4px 贴边呼吸量）；前票三条 :182-184 保留不覆盖（A-4 覆盖记裁义务兑现）；既有规则零改写（:119 nowrap 锚、:122 共享 small、:172 grid minmax 280、:174-176 共享 flex、:177 共享 clamp 逐字未动）；不引入新类名、不引入 `white-space:normal`/折行/省略号/裁剪 | 人类输入 INTK-0075（前票修不彻底二次回流）：「60.8 / 72 G…」「0.5 / 24 GE…」单位段仍被卡片右缘裁切（用户原话「你管这个叫修好了？不自己截屏检查一下的吗？」）。根因真机几何坐实（`.collab/evidence/20261206-gpufit-dom-geometry.json`）＝flex `min-width:0` 把右列压至 46px＜nowrap 内容固宽 93px，`<small>` 伸到 x=332..376 超卡框右缘 350 约 26px；非字号（前票阶梯真机确认生效）。机制裁＝flex 覆盖（A-1，grid 化共享规则违「:174-176 零改写」禁动面波及邻卡）；呼吸量＝padding 构造恒等式（A-2，`small.right ≤ 内容区右缘−4` 与内容宽/视口档位无关）；预算换真数（A-3，前票 E-估算已被真机证伪） |
| `tests/selftest_monitor.py` | 73→74：新增 css 规则锁一枚 `gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)`——对 `/monitor.css` 响应体两条规则 verbatim bytes 断言＋`data-mx-section="gpu"]` 计数＝5；既有断言同步一枚＝GPUOVERFLOW rec 计数锁 `==3`→`==5`（A-5 沿例：计数锁随同族规则追加同步改数），该 rec 其余断言与详情串零改动；其余既有断言零改动（GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁、对齐锚锁全部保持） | 判据主体·机械可验收（票 ③-3/③-4） |

契约面：`monitor/monitor.js` 整件 diff＝0（js 零触碰硬门＝③-2；判定必须动 js 结构才修得好＝停工回报主理，不自行扩面）；`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg` diff＝0；/ext.json、/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 键面与形态零变；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 74/74、proxy 47/47、gateway_status 18/18、registry 6/6、daily_report 15/15。真机取证（③-9 必交物·PRD A-1 直采）：1400x900 与 1920x1080 两视口全页截图＋逐卡 `getBoundingClientRect` 几何 JSON 落 `.collab/evidence/`（前缀 `20261206-gpufit-fixed-`），判据＝每张显卡卡 `small` 右缘 ≤ 内容区右缘−4px。已知边界（票 ④ 如实登记）：最窄格（内容区 240）左列可用 135px 预算内余量收窄；五位总显存读数（≥100 GB）或超长徽章贴边风险命中即另票。

### 2.39 INTK-0075/0076 追加直修·五更收口：显卡卡右列字号对齐＋明细小字通栏不分列＋徽章回大字行原位＋单位 small 跨卡统一＋徽章字号复原（2026-12-06 · 直修·不出票·不走签字链 · js＋css · 不占 rev 号 · 网关代码零改动）

演变如实登记（四阶段三裁定）：一更（b291eee/cacea21）＝「splitLabel 置空空挂 -ps＋徽章挪挂 -ps」被用户二更裁定作废（「为什么要保留骨架槽位？……底部小字部分根本就不应该分成左右两端，只有大字部分参考速度卡片！」）；二更（ea30b07/6dbb3f3）＝「splitSub:false 通栏＋徽章挪挂通栏明细尾部」被用户三更纠正令作废（「MCDM 和 WDDM 为什么又给放下面去了？！……我的需求从始至终没让动一点点小字区域的版式！」＝徽章进小字行＝通栏变相双栏）；三更（ef47fb2/1ffe08e）＝徽章回大字行内联原位＋gpu 作用域徽章收字一条；四更＝用户裁定「大字区域内的单位小字字号每张卡片没有统一！」＝删 GPUOVERFLOW 残留的 gpu 作用域 small 12px/2px 缩单位覆盖，显卡卡单位回归共享 14px/4px；五更（本表追加）＝用户裁定「MCDM 和 WDDM 的字号和之前也不一样了吧」＝三更徽章收字规则的 font-size/gap 覆盖（文字尺寸面）删除复原共享 12px/6px，只保留 padding:0 6px 收窄枝（授权枝①），宽度账四更后重算入档。五阶段读数和对照在册 `.collab/evidence/20261206-gpulabel-fixed-geometry.json`（pre/一更）、`20261206-gpulabel-fixed2-geometry.json`（二更）、`20261206-gpulabel-fixed3-geometry.json`（三更收口）、`20261206-gpulabel-fixed4-geometry.json`（四更收口·全卡型 small 对拍表＋统一前后宽度账）、`20261206-gpulabel-fixed5-geometry.json`（五更收口·全卡型徽章 fontSize 对拍表＋五更宽度账）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.css` | ① 删除 GPUOVERFLOW 的 font-size 钳制规则一条 `.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}`（右列回归 :177 共享 `clamp(20px,2.2vw,var(--st-fs-stat))` 大数字阶梯）；同族另两条真数有效规则保留（`.speed-values{gap:var(--st-s-2)}` 缩列间距＋`small{font-size:var(--st-fs-xs);margin-left:2px}` 缩单位）；GPUFIT 两条（`flex:0 0 auto`＋`padding-right` 4px 呼吸）保留；注释块改写注明 22px 上限系估算级预算已被真机证伪。② 三更追加一条 gpu 作用域徽章收字规则 `.metric-card[data-mx-section="gpu"] .speed-values .st-metric__value .st-badge{padding:0 6px;font-size:10px;gap:3px}`（徽章自身 padding 10→6／字号 12→10／点距 gap 6→3，位置与存在性零动；其余卡徽章零影响）；二更曾加的 `.st-metric__sub .st-badge{vertical-align:middle}` 删除（徽章不进小字行）；gpu 属性选择器族规则计数终态＝5 | 用户验收原话「显存实际占用数据的字号都不对」＝22px 钳制（源于 GPUOVERFLOW 票 A-3 估算级预算）与左列大数字档不齐；三更宽度冲突（徽章原尺寸回大数字行＝1920 实测 need 264＞内容区 256.7）按用户返工口径在**小字区之外**解决＝候选实测选型：a 收字 246≤256.7（余 10.7）选定／a+b gap 8→6 仅再省 2px（不动已锁 gap 值）弃／c 降右列字号违刚裁字号对齐、d 左值换行形态跳变＝慎用档未触／`.metrics` grid 全局列宽＝禁动零触 |
| `monitor/monitor.js` | ① cardHtml 骨架新增 `splitSub:false` 分支（opts 参数面扩展，缺省 undefined＝既有全部调用方语义零变）：`twoCol && o.splitSub === false` 时两列内不产出 `-s`/`-ps` 两个 sub 元素、`-s` 改为 `.speed-values` 之后的卡级通栏 `<span class="st-metric__sub" id="${id}-s"></span>`；速度卡（`speed:true`）两列各挂「解码／预填充」小字路径逐字零触碰。② 显卡卡 opts：`splitLabel:"显存"` 参数整体删除（该标签对显卡卡不存在），改 `{ icon: "gpu", splitValue: true, splitSub: false }`。③ renderGpus 写入面（三更终态）：左列 `v.innerHTML` ＝`fmt(g.util)<small>%</small>` ＋模式徽章内联拼接（**原始 GPUSPLIT 形制恢复**「94% ● MCDM」）；明细行 `setSub(id+"-s", parts.join(" · "))` 纯 textContent（二更 `s.innerHTML`＋徽章写法回退）；`-pv` 显存值行 verbatim 零动（GPUSPLIT 锁面保持）。 | 二更裁定「底部小字部分根本就不应该分成左右两端，只有大字部分参考速度卡片」＋「为什么要保留骨架槽位？」＝结构级：大字行两列（-v/-pv），明细小字卡级通栏，右列下方无任何标签/占位。三更纠正令「MCDM 和 WDDM 为什么又给放下面去了？！……我的需求从始至终没让动一点点小字区域的版式！」＝徽章进小字行＝通栏变相双栏＝违已裁边界→徽章回大字行内联原位；小字区版式（二更通栏结构）零动。宽度真数账见 css 行与取证 JSON width_conflict_resolution 节 |
| `tests/selftest_monitor.py` | 74→75（三更锁形）：新锁一枚 `gpu directfix (INTK-0075, user rulings 2026-12-06-2/-3): full-width detail sub (splitSub:false, no -ps slot, no badge in sub) + mode badge inline in big-number row + gpu-scoped badge shrink + shared 2.2vw ladder unlocked`（通栏 `-s` 模板＋`-v` 徽章拼接 verbatim＋`s.innerHTML = esc(parts.join` 不在场反锁＋`setSub(id + "-s", parts.join` 计数＝2（gpu＋ram）＋css :177 共享 clamp／徽章收字规则 verbatim＋`.st-metric__sub .st-badge` 不在场反锁）；GPUOVERFLOW/GPUFIT 两 rec 计数锁沿例 5→4→5（删钳制一枚＋三更收字一枚）；GPUSPLIT skeleton rec 沿例改 `splitValue: true, splitSub: false` verbatim＋`o.splitSub === false`；node `_GPUSPLIT_SMOKE` 行为锁沿例改判＝`-ps` 元素**不存在**＋`-v` 含 MCDM＋`-s`（textContent）含明细不含 MCDM；其余既有断言零改动。四更沿例＝GPUOVERFLOW rec 的 small 覆盖字面断言反转为「不在场」断言＋两 rec 计数锁 5→4（净数 75 不变）；五更沿例＝三更锁内 `_badge_shrink` verbatim 改 padding-only＋新增五更反锁（`font-size:10px;gap:3px` 与 `{padding:0 6px;font-size` 字面不在场＝字号/点距覆盖不得回归）（净数 75 不变） | 判据主体·机械可验收（直修取证义务·沿例改锁注明两更裁定依据） |
| （五更追加）`monitor/monitor.css` | 三更徽章收字规则改写＝`.metric-card[data-mx-section="gpu"] .speed-values .st-metric__value .st-badge{padding:0 6px;font-size:10px;gap:3px}` → `{padding:0 6px}`＝font-size:10px 与 gap:3px 两个文字尺寸覆盖删除（字号/点距回归共享 12px/6px），只保留 padding 收窄（不动文字尺寸＝用户授权枝①）；gpu 族规则计数保持 4；js diff＝0 | 用户五更原话「MCDM 和 WDDM 的字号和之前也不一样了吧」＝三更收字枝的字号面侵入未授权面（改前态＝gpu 徽章 10px vs disk NVME SSD 徽章共享 12px 跨卡不一＝用户戳破点）。宽度账四更后重算（fixed5 JSON width_budget_measured 节）：徽章全参数复原（padding 10）need 255 余仅 1.7px 弃；枝① padding 收窄实测 pad8 244/pad6 240（余 16.7）选定；枝② gap 8→6（单用 235）/枝③合用未触；small、字号、通栏区、徽章落位零触。判据对拍表＝全卡型徽章 computed fontSize 两视口 12px ×3 唯一（gpu MCDM/WDDM＋disk NVME SSD；padding 差异＝授权枝①结果文字零差）＋small 14px ×9 保持＋三更判据全保持 |
| （四更追加）`monitor/monitor.css` | 删除 GPUOVERFLOW 残留的 gpu 作用域单位缩字覆盖一条 `.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}`＝显卡卡大字区单位（「 / N GB」）回归共享 `.st-metric__value small`（`var(--st-fs-md)` 14px＋margin-left 4px，字号与 margin 均以共享为准）；gpu 族规则计数终态＝4；js 零触碰（四更 diff＝0） | 用户四更原话「大字区域内的单位小字字号每张卡片没有统一！看起来你把速度卡、显卡卡的相关小字都缩小了？！」＝现状取证（fixed4 JSON pre_fix_survey 节）坐实＝仅显卡卡 `-pv` 单位 12px/2px vs 全其余（含显卡卡自身 `-v`）14px/4px；git 历史核查＝共享规则自 rev8 逐字未动＝速度卡未被实际改动。防溢真数账（fixed4 JSON width_budget_measured 节）＝统一后 1920 四卡行 need 237/218 ≤ 256.7（右列 pvScrollW 117→127、余 19.7px）零溢出＝区域外解枝（徽章再收/gap）未触；small 差异化、小字通栏区、徽章落位零触 |

契约面：`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg` diff＝0；/ext.json、/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 键面与形态零变；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 75/75、proxy 47/47、gateway_status 18/18、registry 6/6、daily_report 15/15。真机取证（三更收口）：两视口全页截图＋逐卡 fontSize/几何 JSON 落 `.collab/evidence/`（前缀 `20261206-gpulabel-fixed3-`），判据读数＝1400x900 左右字号 30.8px/30.8px、1920x1080 左右 32px/32px、`-ps` 元素不存在（两卡两视口）、通栏明细宽 284.0/256.7==内容区全宽且其下唯一小字元素、徽章内联大字行（badgeInValueRow=true＋y 区间与大数字行重叠×4）且小字行无徽章（subHasBadge=false×4）、`small.right ≤ 内容区右缘−4`（edgeMargin=4 恒等）、逐卡 offW==scrollW 零溢出、换脑生效＝GET /monitor.js /monitor.css 与本地文件 diff=0、截图目检徽章不重叠右值无破版。已知边界（如实登记）：徽章收字后 1920 余量 10.7px＝超长模式名（四字以上）徽章固宽回涨命中溢出即另票；最窄格（280px 格内容区 240）左列含徽章 scrollW 预算收窄，命中即另票。

### 2.40 INTK-0078 直修：PCIe 卡波形全插槽线条常驻（2026-12-06 · 直修·不出票·不走签字链 · js 渲染段 · 不占 rev 号 · 网关代码零改动）

用户原话（2026-12-06 20:4x）「PCIe 卡应该同时把所有插槽的线条一起画出来，而不是读数显示谁才显示谁」；intake 原件 `.scratch/intake-20261206-pcie-allslots.txt`。语义坐实（现场读码）＝历史桶 `hist.pcie[uid]` 虽每卡分桶，图面 `series = leadUid ? [{lead}] : []` 只画本轮 `pcie_rx_mb` 最大的一条＋每 tick `ln.setAttribute("stroke", leadColor)` 单线换色＝用户所见机制的确切来源。「所有插槽」判定＝页内实际可画集合（全部在页 GPU 卡，每卡一条 rxpci 线）＝与数据面能力（monitor_ext.py 每卡 pcie_rx_mb/pcie_tx_mb＋pcie_txrx_supported 门）无出入＝不触发停工条款、零扩采集面。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor.js` | `renderPcie` 渲染段三处：① `series` 由 lead-only 改为 `gpus.map((g, i) => ({ uid, color: SERIES_COLORS[i % SERIES_COLORS.length], values: hist.pcie[uid] || [] }))`＝每张在页 GPU 一条线、颜色按枚举序固定；② 删除 `leadUid` 局部与每 tick 单线 `setAttribute("stroke", leadColor)` 重绘；③ 注释改写注明 INTK-0078。`built = mline 数 === series 数` 判据保持＝卡数变化自动重建线条；缺数沿例 `push(v==null→0)` 补零＝空闲卡平线常驻不消失；`drawMultiSpark`/`sparkPaths`/`push`/`SERIES_COLORS` 零触碰；大数字（lead 即时 MB/s＋`GenN ×N`）与小字两行（「当前最高读速」＋leadColor 色块＋卡名）零动（读数语义未裁）；历史分桶/prune 零动 | 用户裁定＝图区不随读数有无动态增删线条；改色式与领先色块同式（枚举序取色）保证小字色块与其线一致 |
| `tests/selftest_monitor.py` | 75→76：原 rev5 rec 标题「lead-line only」字样去除（其读数/文案断言零动）；新增 INTK-0078 rec＝`const series = gpus.map((g, i) => {` ＋ `color: SERIES_COLORS[i % SERIES_COLORS.length], values: hist.pcie[uid] || []` verbatim 在场＋`const series = leadUid` 与 `ln.setAttribute("stroke", leadColor)` 双不在场反锁（lead-only 图面与单线换色重绘不得回归）；docstring 头注同步；其余既有断言零改动 | 判据主体·机械可验收（沿例改锁注明 INTK-0078 依据） |

契约面：`monitor/monitor_ext.py`、`gateway/**`、`monitor/monitor.html`、`monitor/monitor.css` diff＝0；/ext.json 键面零变（每卡 pcie_rx_mb/pcie_tx_mb/pcie_txrx_supported 既有）；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 76/76、proxy 47/47、gateway_status 18/18、registry 6/6、watchdog 35/35。真机取证（两视口截图＋eval JSON 落 `.collab/evidence/`，前缀 `20261206-pcie-allslots-`）＝1400x900 与 1920x1080：`.metric-card#card-pcie` 图区 `.mline` 计数 == GPU 卡数 == 2 恒等；两线 stroke=#10b981/#f59e0b、d 长 307/310（1400）与 606/608（1920）均非空＝近空闲的 4090 线常驻不消失；换脑生效＝GET /monitor.js 与磁盘 diff=0。已知边界（如实登记）：`supported===false`（dmon -s t 无输出）时 series 仍按 gpus 画线（数值全 0＝平线族），与该机器采样不支持场景形态一致。

### 2.41 INTK-0079 直修：GPU/PCIe 波形历史下沉后端环形缓冲（2026-12-07 · 直修·不出票·不走签字链 · py＋js · 不占 rev 号 · 网关代码零改动）

用户原话（2026-12-07 04:2x）「显卡卡片上的利用率线形图明显没有对应上显卡实际工作的周期，什么问题？」；intake 原件 `.scratch/intake-20261207-gpuutil.txt`。三根因现读复核坐实（主理取证钉死＋工程席对码确认）：R-a＝GPU 卡波形吃前端本地每 ext 拍 push（monitor.js hist.gpus）而速度卡吃引擎侧 history＝时间轴不同族；R-b＝后端 GPU 采样 GPU_INTERVAL=2.0s、前端 1s 每拍无条件 push＝每读数重复入缓冲两次（主理连采 20 拍见每读数重复 4 次＝0.7s 间隔下同族放大）；R-c＝TICK_HIDDEN_MS 隐藏空拍不 push＝标签页隐藏期波形从时间轴上压缩消失，后端 SAMPLER 却持续跑。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `monitor/monitor_ext.py` | Sampler 新增 `_gpu_hist`/`_pcie_hist`（按 uuid 键 `deque(maxlen=GPU_HIST_LEN=180)`；新常量 `GPU_HIST_LEN=180`＋`from collections import deque`）；append 唯一点＝GPU 拍分支内（每读数一次，`util`/`pcie_rx_mb` 缺采补 0＝平线语义与前端沿例一致；键口径＝uuid 缺退 `name:` 绝不用会漂 index＝与前端 uid 同契约；消失卡历史随拍清退）；`_sample()` 发布三新键 `out["gpu_hist"]`/`out["pcie_hist"]`（dict 推导＝每次快照新 list，deque 本体不外泄＝S-6/P-8 逐行拷贝纪律同款）＋`out["gpu_hist_step"] = GPU_INTERVAL`（浮点秒＝相邻样本距）。现有采样字段语义零动 | 根修＝历史与读数同节拍同族（R-b 消重）＋跨页面共享、隐藏不断档（R-c）＋与速度卡吃引擎 history 同族（R-a）；180×2s=6min 窗与前端 HISTORY=180 对齐 |
| `monitor/monitor.js` | `renderGpus`：`const bh = (data.gpu_hist || {})[uid];` → `drawSpark(..., Array.isArray(bh) && bh.length ? bh : push(hist.gpus[uid] …, g.util), 100)`（后端有则直画、不再每拍 push）；`renderPcie`：`const bh = (ext && ext.pcie_hist) || null; if (!bh) { …本地分桶 push 仅在回退枝… }`＋series `values: bh && Array.isArray(bh[uid]) ? bh[uid] : (hist.pcie[uid] || [])`；hist 声明处注释改「gpus/pcie 两桶降级为仅回退面」。速度/CPU/RAM/硬盘/网卡波形与 push/drawSpark/drawMultiSpark/SERIES_COLORS 零触碰；版式/徽章/small/通栏/常驻线语义零动（只换数据源） | 后端新后端优先＝修根；旧后端（无三键）走 `!bh`/`bh.length` 回退枝＝发布顺序解耦（在岗旧进程不重启页面仍出波形）；INTK-0078 常驻线语义保持 |
| `tests/selftest_monitor.py` | 76→79：静态锁一枚 `GPU/PCIe waveform history lives in the backend ring buffers (INTK-0079)`＝js 数据源两分支 verbatim（`(data.gpu_hist || {})[uid]`／`(ext && ext.pcie_hist) || null`／`if (!bh) {`）＋旧无门每拍 push 路径不在场反锁（`drawSpark($(id + "-sp"), push(hist.gpus[uid]` 不在场＋`push(hist.pcie[uid]` 计数=1 只存回退枝）＋py 源体 verbatim（`GPU_HIST_LEN = 180`／两缓冲初始化／三发布键行／GPU 拍唯一 append 元组行）；`main()` 头部新增 `PY_SRC` 读 monitor_ext.py bytes（沿例 open 读法）；INTK-0078 rec values 断言沿例改 `hv` 两行 verbatim；行为锁两枚（第九段，真 `_sample()` 走 GPU 拍分支＝不触真 nvidia-smi 的桩替换）＝2 GPU 拍→len 1→2＋step=2.0＋发布拷贝不随后续拍漂移＋消失 uuid 历史清退 | 判据主体·机械可验收（直修取证义务·沿例改锁注明 INTK-0079 依据） |

契约面：/ext.json 仅新增三**可选**键（gpu_hist/pcie_hist/gpu_hist_step；旧消费面零影响，前端对旧后端走回退枝）；`gateway/**`、`monitor/monitor.html`、`monitor/monitor.css`、`monitor/ext.js` diff＝0；`GATEWAY_VERSION` 不 bump（rev17k 不动）。回归读数：monitor 79/79、proxy 47/47、gateway_status 18/18、registry 6/6、watchdog 35/35、daily_report 15/15。真机取证（`.collab/evidence/20261207-gpuhist-{1400.png,1920.png,geometry.json}`）＝临时 19099 真采样实例（miniconda python＋真 nvidia-smi，不触在岗 8080/8787）：ext.json 连采 6 拍（2.2s）gpu_hist 两 uuid 长度 5→6→7→8→9→10 逐拍 +1＝无重复 push 失真（对比改前每读数 ×2/×4 在册）；浏览器波形 `.line` d 长 415→514/12s＝按 2s 节拍增长；两视口＝GPU 波形 d 254/274（1400）与 462/500（1920）、PCIe .mline=2 恒等、版式判据与 fixed5 同口径全绿（32px/32px、psSlotExists=false、通栏全宽 256.66、badgeInValueRow=true、subHasBadge=false、徽章 12px、small 14px×9）。已知边界（如实登记·非本案引入）：1920 卡 gpu-14zvcij 左列 div offW=122＜scrollW=131＝util 两位数 94%＋MCDM 徽章形态命中五更已登记「超长徽章/读数预算收窄命中即另票」条款（fixed5 当时 util 单位数 leftOffW==leftScrollW==112）；本案零触该面，交主理裁定另案。在岗 8080 进程仍跑旧 monitor_ext.py＝前端对旧后端走回退枝兼容在册；重启在岗进程＝部署动作归主理。

### 2.42 OPS-1208-GWABSORB：网关吸收 Basalt 契约补丁 A/B/C/D——fit 单发重放＋Anthropic 文案合成＋三形态形状选择＋台账 fit 字段（2026-12-08 · 维护票·微档·rev bump rev17m→rev17n · 四套不恶化）

背景＝用户裁定（DEC-HOST-20261208-GWABSORB）：Basalt fork 完全还原上游 v0.7.1，serve 层六条契约补丁移交本网关吸收，过渡为「只维护网关↔引擎契约、各自独立维护各自领域」；交接件原件 `.collab/evidence/gateway-absorb-contract-patches-20261208.md`。硬裁在册（DEC-HOST-20261208-NAS-CONTRACT-FROZEN）＝⟦确定当前修改，一定不要触碰和 NAS 的契约面⟧＝三形态合成/重放/透传结果与 fork 现态**字节对等（字段闭集相等，不多不少）**。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① `import re`＋模块级吸收函数组（`usage_from_sse` 之后）：`_CTX_SLACK = 8`（跨仓钉死常量＝basalt v0.7.1 serve/prompt.py）＋`_ROOM_RE`/`_FIT_RE`（v0.7.1 两句钉死句法锚）＋`_overflow_plan`（json 取 error.message→锚定解析：`("fit",n,m,c,room)`＝fit 句且 room≥1 且该形态有可改 int max 字段且现值>room／`("synth",n,m_or_None,c)`＝room 句或不可修 fit＝只文案／None＝锚 miss＝fail-open 透传）＋`_anthropic_overflow`（fork `anthropic_text` 逐字复刻＝关键词句＋`"; "`＋原句拼接）＋`_fit_rewrite`（chat 取 `max_completion_tokens` 否则 `max_tokens`／messages 取 `max_tokens`／responses 取 `max_output_tokens`）。② do_POST：`_absorb = bool(cfg.get("absorb_engine_contract"))` 每请求读一次（kind 判定后）；urlopen 打开改带一次性重放的包装（首 400→plan＝fit→按引擎回传 `at most {R} here` 改 max 字段→单发重放→rec 加 `fit` 字段→stdout 一行贴合日志；非 fit＝raise 落外层）；外层 except HTTPError 透传前加合成终态枝（仅 kind＝anthropic：锚命中→只改 `error.message` 不增键→`rec["synth"]=True`；chat/responses/锚 miss＝现样透传）。③ `_pass_post`：responses 400 fit 单发重发枝（insert-only＝原节奏行零删除；成功走既有 relay 路径＝仍无台账行沿语义；二次 400 终态透传）。④ `GATEWAY_VERSION` rev17m→rev17n（rev17m 字样计数＝0） | A-1 机制裁＝400 重写重发非转发前预检（网关无 tokenizer；重放值取引擎回传＝零自算零漂移）；A-2 锚 miss＝fail-open；A-3 合成合同对象＝fork 现态字节对等（非理论 Anthropic 壳）；A-4 正则枝＝钉死句法确定性锚定解析（非启发式）；A-5 flag 缺省 false＝「一次只动一边」机制化（patch 引擎×flag 开＝锚不中天然不双合成）；A-7 重放复用同 headers/up/timeout（CL 由 urlopen 依新 body 重发＋_HOP_HEADERS 剥陈旧 CL）；已知边界五枚在册票④（gate 心跳叠合面不合成不重放＝沿现 close_connection／responses 重放无台账行／CTX_SLACK 跨仓钉死命中漂移即回流／其余路径不吸收／fit 后引擎独立 400 终态透传） |
| `tests/selftest_proxy.py` | 45→53：假上游新增钉源枝（`fit200`/`fit2x`/`roomsynth`/`chatsynth`/`respnative`/`respfit200`/`garbage`/`badjson`/`c2chat`/`c2msg`/`c2resp`/`patchchat`/`patchmsg`/`patchresp`＝v0.7.1 原生 400 体＋fork 现态 wrapper 形状）＋新锁八枚（名单挂 INTK-0080）＝A 重放 200＋台账 fit 字段读回／A 单发防环（命中计数＝2＋二次 400 字节等透传）／B messages 合成（关键词＋原句＋wrapper 键集 {type,message}）／C chat 与 responses 字节等透传＋responses fit 重放无台账行／**C2 三形态 error 字段闭集 set 相等硬闸**（chat {type,message}／messages {type,message}／responses {message,type,param,code}＝不多不少＝用户硬裁机械面）／A-2 垃圾与无锚 400 fail-open／A-5 flag 关态三形态含 patch 句式一律字节等透传＋静态锁一枚（五锚 verbatim＋`_CTX_SLACK = 8`＋rev17n＋模板键 false）；flag 开态经临时 cfg＋重启沿例（既有 45 枚逐名零改动零重排；OPS-1206 静态针锁保持＝新子进程登记走 extend 形） | 判据主体·机械可验收（票 ③-3/③-8/③-9＝假上游钉源证体与真引擎换窗同断言面；C2＝更正令增锁） |
| `config.template.json` | `force_include_usage` 行后追加 `"absorb_engine_contract": false,`＋comment 键补该键说明（缺省 false＝纯透传零行为变；置 true 属换窗同批部署动作） | S-5·缺省 off 闸＝代码先部署行为不生效 |
| `CHANGELOG.md` | rev17n 登记节（保持既有 BOM） | S-6 同拍登记 |

契约面＝**NAS↔网关面零变化（用户硬裁冻结）**：/v1/chat/completions、/v1/messages、/v1/responses 成功路径字节节奏零改；错误路径三形态一律 fork 现态字节对等（messages 仅 message 字段合成／chat 纯透传不注水 code/param／responses 原生形状零动）；/health、/gateway/status、/capabilities、/ports、/slots、/metrics、/monitor*、ext.json 零触；台账既有字段语义零动（`fit`/`synth` 为新增可选字段，NAS 不消费台账）。E/F 两案＝源码实证零施工换窗验证条款（E v0.7.1 原生单模型容忍；F 网关零消费 STATS，rev17l 起读数走 /metrics）。撤销顺序 F→E→D→A+B+C、一次只动一边。回归读数（施工席当轮实跑）：proxy 53/53、monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18（在岗红 {GS-2,GS-4,GS-5}＝rev17m engine_live 既成漂移沿开端读数不恶化，修复归 H-3 另案）。部署＝在岗 8080 换 rev17n 须主理候窗重启（flag 关态重启零行为风险）；置 true 与引擎补丁撤除同批＝换窗程序归主理。

### 2.43 OPS-1208-GWKEYAUTH：网关补装 key 鉴权闸 default-deny（2026-12-08 · 安全缺陷修复票·紧急·微档 · rev bump rev17n→rev17o · 四套不恶化）

审计坐实（INTK-0081·用户 intake 原件 `.scratch/intake-20261208-gwkeyauth.txt`）＝引擎多 key 补丁撤除（GWABSORB 换窗方向）后整条链路零鉴权、网关听 `0.0.0.0:8080`＝局域网任何机器免 key 可用；实测坐实＝网关免 key chat 200＋免 key GET /metrics＝200（运行读数裸奔＝H-1 归因）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① `import hmac`＋提 key 单点化：新增 `_raw_key(headers)`（Authorization／x-api-key＋`bearer ` 前缀大小写不敏感 strip），`key_identity` 改吃该单点＝账本指纹与鉴权同一提取口径。② 模块级鉴权组：`_AUTH_401_BODY`（**verbatim bytes 常量**＝引擎 0.7.1 `serve/handler.py` :459 形态字节对等＝NAS 报错解析不改）＋`_AUTH_ALLOW` 白名单十径**代码硬钉**（不入 config＝配置错不得开洞 A-8）＋`_key_ring(cfg)`（`auth_key_files` 并集 mtime 热读＝`_gate_params` per-request 先例零线程；解析规则＝逐行 strip／跳空行与 `#`／冒号右取 token；全不可读→None＝fail-closed A-3；状态变化 stdout 一行零键明文）＋`_auth_ok`（仅 `hmac.compare_digest` 禁 `==`＝③-4 反锁；空键/无键/键面失能＝拒）。③ 两处前置闸：do_POST 顶部闸（`_read_body` 后、路由分流前＝`_pass_post` 唯一调用点在分流线上＝顶闸覆盖全部 POST 枝 A-1；gate acquire 之前＝不占槽）＋do_GET 落透传面闸（本地路由应答全部 return 之后＝本地面白名单化＋`_AUTH_ALLOW` 双保险；非 /v1 前缀条件＝default-deny H-1）。两闸同款判定：401 台账行（error=401＋auth_reject＋fp＋ip＋route＝A-7 审计链）＋stdout 计数行＋`_send_fixed`（既有精确 CL 通道）。④ `GATEWAY_VERSION` rev17n→rev17o | H-1 主理裁（verbatim 票头）＝反向白名单闭掉敞口不留另票；A-2 提 key 复用 key_identity 口径（两提取口径＝两身份风险先例）；闸在 urlopen 之前＝401 零上游流量（default-deny 锁断言上游命中零）；与 absorb flag 零耦合（A-4）；无开关（A-5＝用户⟦必须马上补⟧语义，安全闸不设关） |
| `tests/selftest_proxy.py` | 53→62：harness cfg 注入 `auth_key_files`→tmp 键文件（**11 枚 marker/字面键闭集**＝H-2 主案·施工首步硬前置＝既有锁成片红的吸收面）＋新锁九枚（挂 INTK-0081）＝static（compare_digest／`==` 反锁／两常量 verbatim／rev17o／模板键）／gate untouched（gate ON 态无 key POST＝gate-events 增量 0＋槽位读数零）／热读（改写键文件不重启＝新键 200 旧键 401）／错键（401 字节等引擎常量＋台账 auth_reject 行读回）／无 key（chat＋responses 两径 401 字节等＝顶闸覆盖 _pass_post 枝）／双 header（Bearer＋x-api-key 各 200 且上游收到原 header 形状）／白名单六径无 key 200（余四径由 `_AUTH_ALLOW` verbatim 静态锁兜）／default-deny（keyless GET /metrics＋POST /unload＝401 字节等＋上游 GET/POST 命中增量零）／A-3（删键文件＝全部非白名单 401 fail-closed，/health /gateway/status 仍 200；补回文件热恢复 200）；既有 53 枚＝断言逻辑零改动，调用参数面补 marker key＝票枚举两枚（:876 上游 401 POST／:948 上游 401 GET＝补后恢复真上游 401 判别非空转）＋post() helper 默认 key（extra 显式 header 时不注入＝:848「无空 Authorization」锁与 x-api-key 锁形状保持）＋raw_chunked/raw_sse/判据⑦ 两枚 GET＋GWABSORB 组无 key 调用点（施工现撞＝逐枚归因在回执）＋假上游 GET 计数面（default-deny 零转发断言面） | 判据主体·机械可验收（票 ③-3/③-4/③-8）；H-2 预裁体＝harness 注入＋补 key 改参不改断言＋逐枚归因照登 |
| `config.template.json` | 新键 `"auth_key_files": ["C:/Work/LLM/Basalt/team-keys.txt", "C:/Work/LLM/Basalt/api-key.txt"]`（缺省＝在岗实况两路径）＋comment 键补鉴权闸语义节（白名单十径／default-deny／解析规则／fail-closed／热读免重启／401 字节对等／白名单代码硬钉） | S-4·键文件路径可配（运维面）＝A-8；放行集不可配 |
| `CHANGELOG.md` | rev17o 登记节（保持既有 BOM） | S-5 同拍登记 |

契约面＝带 key 请求零变化（成功/错误路径字节零动＝闸只判无 key/错 key）；401 报文＝引擎 0.7.1 形态 verbatim（NAS 解析不改＝硬裁沿例）；无 key/错 key 由 200（洞）变 401＝本票目标（安全修复非契约漂移＝准入自查第 1 条）；台账新增仅 `auth_reject` 可选字段（NAS 不消费）；/health、/gateway/status、/capabilities、/monitor* 监控面白名单放行零断供。E 面纪律＝对 `C:\Work\LLM\Basalt\**` 只读零写。回归读数（施工席当轮实跑）：proxy 62/62、monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18（在岗红 {GS-2,GS-4,GS-5} 沿开端不恶化＝H-3 另案）。已知边界五枚在册票④（浏览器直访控制台 / 需 key＝敞口闭合的定义性代价／键文件缺＝fail-closed 全拒＝补文件热恢复／compare_digest O(键数) 键量 <10／keys-arg.py 口径按 intake 转述＝不符即回流／监控页走白名单零影响）。部署＝在岗 8080 换 rev17o 须主理候窗重启（无 flag＝部署即生效）；换脑后主理真 NAS 会话冒烟＋局域网第二机无 key 401 实测＝③-10 人类核验面。

### 2.44 OPS-1208-GWKEYAUTH P0：鉴权闸非 ASCII 键崩溃修（2026-12-08 · 线上断服·P0 直修·rev bump rev17o→rev17p · 四套不恶化）

rev17o 上在岗后**任何带 key 请求一律断连**（`RemoteDisconnected`，白名单径正常）。根因＝①真实 `team-keys.txt` 第 1 行 `Strata 团队密钥（4 把 …）2026-11-04` 无冒号→S-1「整行为候选 key」把中文表头收进键环；②`hmac.compare_digest` 吃 str 且任一侧含非 ASCII 即抛 `TypeError`，异常穿透到连接层＝socket 直关（客户端无响应，比 401 更糟）。盲区成因＝harness tmp 键文件为纯 ASCII 闭集，未镜像真实键文件形态＝62 锁未抓到。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① `_auth_ok` 拆两层：外层 fail-closed 总闸（`try/except Exception`→False）＋`_auth_ok_decide` 判定体；比对改**字节面** `raw.encode("utf-8","surrogateescape")` vs `k.encode("utf-8","surrogateescape")` 后 `hmac.compare_digest`。② `_key_ring` 解析补一条：`if not line.isascii(): continue`（表头/注释性中文行非 key）。③ `key_identity`（401 落账路径二次调用）加 try/except→("none","none")＋fp 编码同口径。④ `GATEWAY_VERSION` rev17o→rev17p | 三件缺一不可＝比对字节面消 TypeError 源；解析过滤把中文表头挡在键环外（S-1 规则补条）；fail-closed 总闸保证**任何**鉴权期异常都归 401 字节常量体，绝不穿透到连接层（连接关闭＝客户端无响应） |
| `tests/selftest_proxy.py` | 62→65：新锁三枚＝P0-fix static（每条 `hmac.compare_digest` 调用点同行/邻行须有 `encode("utf-8"`）／P0-fix 非 ASCII 表头键环（夹具显式写一行中文表头镜像真实文件形态→合法 key 200、错 key 401 字节等）／P0-fix 鉴权异常→401 永不丢连接（黑盒：`auth_key_files` 置非路径对象使键环查询抛 TypeError，断言干净 401 字节体＋白名单 /health 200，探测 helper 显式把 `RemoteDisconnected` 记作 `DROPPED` 侧）；既有 static 锁版本针 rev17p 化（rev17o/rev17n 计数均 0） | 本次盲区的机械兑现：夹具未镜像真实键文件形态＝锁全绿的假象，必须用真实形态当夹具 |
| `CHANGELOG.md` | rev17p 登记节（保持既有 BOM） | 同拍登记 |

契约面＝带 key 请求成功/错误路径字节零动（本次只改比较的表示形式与解析过滤，不改任何响应体）；401 报文仍引擎 0.7.1 verbatim；`auth_key_files` 解析对纯 ASCII 键文件行为逐字不变。回归读数（施工席当轮实跑）：proxy **65/65**、monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18（红集 {GS-2,GS-4,GS-5} 不变＝零恶化）；③-8 禁动机检 0；编码守卫五件全 CRLF（CHANGELOG BOM 保持）。已知边界（如实登记）＝①非 ASCII 键**不能**用作合法 key（解析侧一律跳过＝真实键文件语义下键值必为 ASCII，若将来需要非 ASCII 键＝另票改规则）；②fail-closed 总闸会把编程错误也表现为 401，故错误类名进 stdout 一行（零键明文）供运维定位。部署＝在岗 8080 换 rev17p 须主理重启（无 flag）；恢复判据＝带 key 请求 200、错 key 401 字节等、无 key 非白名单 401。

### 2.45 OPS-1208-GWKEYAUTH P0 追补：键册结构化 JSON（2026-12-08 · DEC-HOST-20261208-KEYS-AS-DATA · rev bump rev17p→rev17q · 四套不恶化）

用户裁定＝「团队成员名字只是 key 的配套附加字段……应该使用 json 或者 yaml 实现真正的数据入库」。P0 根因重定性＝行式 txt 承载不了「key＋人名」结构数据（无 schema、表头/注释/键值三态混写必出脏行），非「中文行」表层。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① 新增 `_load_keybook(path)`：解析键册 JSON `{"keys": [{"key": "sk-…", "label": "人名"}, …]}`，key 须非空 ASCII str、label 选填自由文本；坏 JSON／形制错／不可读 → None（该册不贡献任何键）；脏条目逐条跳过不抛。② `_key_ring` 改按册并集，返回 `{"keys": set, "labels": {fp: label}}`（mtime 热读与 fail-closed 语义不变，状态行仍 stdout 一行零键明文）。③ `key_identity` 标签优先级＝键册 label → config `key_labels` → fp（人名随键走＝数据入库落点）。④ 旧行式解析规则（strip／跳注释／冒号右取）整体删除＝不留双格式。⑤ P0 两条纵深防御保留：字节面比对＋`_auth_ok` fail-closed 总闸／`key_identity` 异常安全 | 结构化数据必须有形制：JSON 给 schema，脏行变成可判定数据（跳过／整册拒）而非解析歧义；label 与 key 同源存储，不再靠指纹旁表手工对齐 |
| `tests/selftest_proxy.py` | 65→68：`write_keybook()` 夹具助手；closure 键册 JSON 化（11 枚 fake key＋label）；新锁四枚＝中文 label 合法册（200／401 字节等）／台账 label 取自键册（压过 config key_labels）／坏形制册不贡献＋旧 txt 形制＝读不到（fail-closed）／脏条目跳过且余键可用（非 ASCII 凭据 401 不断连）；static 锁补两针＝旧 txt token 规则计数 0＋`_load_keybook` 在场 1；`auth_probe` 支持非 ASCII 凭据按 UTF-8 字节上线上报（latin-1 限制绕行） | 盲区的机械兑现：夹具必须说数据形制本身（坏册／脏行／非 ASCII 凭据），不能只测幸福路径 |
| `config.template.json` | `auth_key_files` 缺省改 `["data/auth-keys.json"]`；`comment` 键内鉴权闸段改述 JSON 形制／逐册 fail-closed／label 优先级／落位建议 `data/auth-keys.json`／旧 txt 不再解析 | 模板即运维面真源：配置字段语义必须与实现同拍，否则运维照旧填 txt 即全拒 |
| `CHANGELOG.md` | keys-as-data 登记节（保持既有 BOM） | 同拍登记 |

契约面＝带 key 请求成功/错误路径字节零动（只改键册来源与 label 来源）；401 报文仍引擎 0.7.1 verbatim；`auth_key_files` 结构变化属配置面（旧 txt 值一律 fail-closed＝安全侧失能，不静默开洞）。回归读数（施工席当轮实跑）：proxy **68/68**、monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18（红集 {GS-2,GS-4,GS-5} 不变）；③-8 禁动机检 0；反锁 grep 0；编码守卫五件全 CRLF（CHANGELOG BOM 保持）。运维边界（如实登记）＝①换 rev17q 前必须先落 JSON 键册（旧 txt 读不到＝全拒）；②非 ASCII key 不能作合法凭据（键是 ASCII 不透明串，label 才承载人名）；③键册含敏感值，不得入仓（`data/` 建议 gitignore）。

### 2.46 OPS-1208-LEDGERALL：WebUI「全部」读数源改网关台账＋分页（2026-12-08 · 维护票·微档 · rev bump rev17q→rev17r · 四套不恶化）

WebUI「最近请求」「全部」此前＝引擎环形缓冲（12 条）空操作展开；按用户裁定改读网关自己的台账（当日 JSONL 全量）＋分页。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① `_ledger_page(out_dir, limit, before)`：当日 `requests-<day>.jsonl` 尾部**倒序有界分页**——seek 回溯 64 KiB 分块、行按字节偏移定位（游标＝页尾偏移，`next_before` 为空＝无更老页）；limit 缺省 100 钳 500；形制错 limit/before＝400；文件缺＝200 空页；坏行跳过不 500；total＝64 KiB 前向分块行计数（内存有界）。② `_ledger_recent_payload` 解析 query。③ do_GET 新增 `GET /ledger-recent` 本地应答，**放在鉴权闸之后**＝不在 `_AUTH_ALLOW` 白名单、default-deny 按位置覆盖（S-2 零例外）。④ `GATEWAY_VERSION` rev17q→rev17r | 台账日均数千行且只增＝整文件读入不可接受（③-3）；字节偏移游标＝分页数学上与时间戳无关（同秒乱序行也不重不丢）；端点放闸后＝新路径默认受闸＝安全面零新增代码 |
| `monitor/monitor.js` | `renderRequests` 分两源一面：引擎视图 `slice(0, 12)` verbatim（默认视图零变化＝③-4）；`reqShowAll`＝台账模式（fetchLedgerPage/renderRequestsLedger/enter/exit）：字段映射进现 9 列（ts＋key 人名＋route 进时间列；prompt/cached/gen/decode_tok_s/gen_ms 对齐；无值列 –；fit 小徽章）；auth_reject/401＝「拒」红徽章标注不隐藏（S-4）；`req-more` 按钮＝下一页（文案「台账（第 N 页 · 共 M 条）」）＋滚动到底自动加载；`fetchMetrics` 删除 `?requests=all` 分支（不留双路） | 「全部」语义从「展开环形缓冲」改为「换读数源」＝用户裁定原文；列面不动＝表版式契约零变 |
| `monitor/monitor.html` | 卡头按钮组新增 `#req-more`（隐藏态）包进 `.req-head-btns` | 下一页载体 |
| `monitor/monitor.css` | `.req-head-btns{display:flex;gap}` 一条 | 按钮组排布 |
| `tests/selftest_proxy.py` | 68→72：四枚 LEDGERALL 锁（③-1 免 key 401 字节对等＋带 key 200＋limit 钳 500／③-1b 钳制／③-2 三页不重叠不丢条倒序单调／③-3 3.8 MB 台账 0.008s 有界读取）；INTK-0081 static 版本针 rev17q 字面→`GATEWAY_VERSION = "rev17` family（两针构造性互斥＝沿 INTK-0080 先例·归因在册） | 判据主体·机械可验收；版本针互斥＝既有先例复用 |
| `tests/selftest_monitor.py` | 79→80：静态锁一枚（引擎 slice(0,12) verbatim／`?requests=all` 不在场／`/ledger-recent?limit=` 取数在场／`&before=` 游标在场／`r.auth_reject || r.error === 401` 徽章在场）；node smoke 桩 IDS 四枚同步 `req-more`（keep-in-sync 注释义务） | 前端两源一面的机械钉；桩 IDS 失同步＝smoke 静默假绿 |
| `CHANGELOG.md` / `MANIFEST.md` | 本节＋rev17r 节 | 同拍登记 |

契约面＝`/metrics` 转发零动（引擎消费面不变）；新端点只读、不入白名单（default-deny 覆盖）；台账 JSONL 格式零变（total＝物理行数含审计行＝如实登记）。回归读数（施工席当轮实跑）：proxy **72/72**、monitor **80/80**、registry 6/6、daily_report 15/15、gateway_status 15/18（红集 {GS-2,GS-4,GS-5} 不变）。③-6 真机目检＝throwaway 19099 实例＋当日真台账副本 3,440 行＋假引擎 12 条：默认 12 条视图→「全部」DOM 100 行（含「机主」人名行、「拒」徽章行）→下一页 DOM 200 行→「只看最近」复原 12 条；证件 `.collab/evidence/20261208-ledgerall-{engine12,ledger100,paged200}.png`。已知边界＝①台账视图列映射按网关台账既有字段，预填充 t/s 与命中率两列台账侧无源＝恒显 –（如需＝另票补采集）；②total 含鉴权审计行（auth_reject）＝读数如实；③「全部」视图数据 6s 超时一次不重试（下拍按钮可再点）；④当日文件跨零点＝下一次翻页自然切新日文件（读数源按请求时刻取当日文件）。部署＝在岗 8080 换 rev17r 归主理（QA 闸后候窗）。

### 2.47 INTK-0001 直修：鉴权拒绝分账＋计数分离（2026-12-10 · 直修·不出票·不走签字链（DF-INTK-20261210-LEDGERSPLIT）· py＋js＋html · rev bump rev17r→rev17s · 五套对开工快照不恶化）

用户戳破台账「全部」视图混入 `none /favicon.ico` 鉴权拒行（模型列 none＋token 全 –）＝拒行与用量行同本 `requests-<day>.jsonl` 污染用量台账。决策者裁定选项①「分账＋计数分离」：审计义务不减，只改落盘去处与展示面。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① 写面＝两处 rec401（POST 顶闸＋GET 兜底闸）改经 `Handler.reject_rec = Recorder(out, "rejects")` 落 `rejects-<day>.jsonl`（沿 gate-events 第二 Recorder 先例＝零新机制），字段集新增 `method`（GET/POST 可分辨），既有字段零删减，stdout `auth reject` 计数行保留。② 读面＝`_ledger_page` rows 跳过 `auth_reject: true` 行（含当日 switch 前写入 requests 文件的存量拒行＝读取侧按行 marker 过滤，不回填不改写历史）；total 由物理 `\n` 计数改按行过滤计数（64 KiB 前向分块＝内存有界纪律不变）；字节游标/分页语义零变化。③ 计数面＝`/ledger-recent` 响应新增 `auth_rejects`＝rejects 文件行数＋requests 日文件存量拒行数（今日全量真值）。④ 查看面＝新只读端点 `GET /ledger-rejects`（同款有界游标分页读 rejects 日文件；不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`＝default-deny 按分流位置覆盖＝免 key 401 字节对等沿 LEDGERALL S-2 形制）。⑤ `GATEWAY_VERSION` rev17r→rev17s | 分账＝污染本体①②③三处各自对症；存量旧日行为不回填＝历史文件不回改的既有登记边界；新端点闸后放置＝安全面零新增代码先例复用 |
| `monitor/monitor.js` | 台账视图顶部计数按钮（`#req-rej`＝「今日鉴权拒绝 N 条」，N 取 `/ledger-recent` 的 `auth_rejects`）；拒绝查看面复用现表壳（`fetchRejectsPage`/`renderRejects`/`enterRejectView`＋`req-rej` 切换＋下一页/滚动加载双态）；行面＝ts＋key/fp＋route＋**method** 进时间列＋「拒」红徽章；默认引擎视图与既有分页零动 | 计数与查看＝裁定面；表列结构与分页机制＝不可动项钉死 |
| `monitor/monitor.html` | 卡头按钮组新增 `#req-rej`（隐藏态，复用 st-btn 类＝css diff＝0） | 计数/切换载体 |
| `tests/selftest_proxy.py` | 75→78：三枚新锁（V2 审计不少账锁＝GET＋POST 各一拒→rejects 恰两行含 method GET/POST＋requests 零增长／V3＋V4 读面锁＝存量拒行滤出 rows/total＋auth_rejects 求和对账／V4 查看锁＝/ledger-rejects 带 key 200 免 key 401 字节对等）；既有同步＝LEDGERALL ③-1 total 251→250＋③-1b count 251→250（分账后 probe 拒行不再入 requests 日文件＝直修单 V2 钉死读数同步）；INTK-0081 A wrong-key 锁读数源改 rejects 文件（`find_rej_row`＝断言面零改） | 判据主体·机械可验收；审计不少账＝S-2 设计内义务的分账后兑现形制 |
| `tests/selftest_monitor.py` | 既有锁面零触碰（徽章行断言天然绿＝拒行退出台账视图）；node smoke 桩 IDS 四组同步 `req-rej`（keep-in-sync 注释义务） | 桩 IDS 失同步＝smoke 静默假绿（2.46 同款登记） |
| `CHANGELOG.md` / `MANIFEST.md` | 本节 | 同拍登记 |

契约面＝NAS/引擎契约零触碰；`/ledger-recent` 与 `/ledger-rejects`＝内部监控面扩展（沿 OPS-1208-LEDGERALL 票头口径），消费方 monitor.js 同变更集自同步。回归读数（施工席当轮实跑·对开工快照）：proxy **78/78**、registry 6/6、daily_report 15/15、monitor **78/80**（红集 {gate_at 两枚}＝§六 遗留项登记）、gateway_status **15/18**（红集 {GS-2,GS-4,GS-5}＝§六 遗留项登记）＝对开工快照零增长。V6 真机取证＝throwaway 19099 实例（非在岗 8080）＋Edge headless：台账视图截图 DOM 40 行零拒徽章＋按钮「今日鉴权拒绝 10 条」＝rejects 文件 8 行＋存量 2 行对账成立；拒绝查看面截图＝行内 GET/POST 可辨（`/favicon.ico GET`、`chat/completions POST`）；证件 `.collab/evidence/20261210-ledgersplit-{ledger,rejects}-1400.png`＋`20261210-ledgersplit-readings.json`。已知边界＝①历史日文件不回改不回填（存量拒行只经读取侧过滤＋计数计入）；②拒绝查看面只服务当日 rejects 文件；③daily_report 失败计数依数据源自动生效（分账后新日报告天然不含拒行＝要纳入另票）；④当日文件跨零点＝下拍翻页自然切新日。部署＝在岗 8080 换 rev17s 归主理候窗。

### 2.48 OPS-1211-KEYSYM：本仓 key 族提取 gateway/keyauth.py＋册形制一步切 fp 册（2026-12-11 · 维护票·微档·DEC-HOST-20261211-KEY-SYMMETRY · rev bump rev17s→rev17t · 五套对开工快照不恶化）

裁定件裁死统一方向（两终端网关＝各自仓内同名 key 模块、同函数族、同册形制、同 fail-closed、同归因；NAS 算力池网关＝第三消费者）。本面＝裸 key JSON 册＋key 族内嵌 collector_proxy；本票＝本面侧对称补齐第一张。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/keyauth.py`（新建） | key 族搬家件＝raw_key／key_identity／key_tag／load_keybook（fp 册版）／key_ring（键环改 {{fp: label}}）／auth_ok／auth_ok_decide（sha256(raw 字节)[:8] ∈ 环键集）／KEYS_CACHE＋KEYS_STATE／fp_of＋fp_tool_leg＋`__main__` 直跑入口（迁移工序 ① `python gateway/keyauth.py --fp <裸key>`）。件头＝真源出处（collector_proxy.py＋ANCHOR 0561495／blob 1de1db2e）＋搬家零变制＋改名七对白名单＋策略面不点名闭集＋零变哨指向。三律 verbatim 随迁＝surrogateescape 字节面 encode（两针）、auth_ok 总 catch＋return False、key_identity 总 catch＋("none","none") 降级腿。时序语义变更登记在册（恒时逐枚比对退场→定长摘要查集＝不劣于现态，票 ② 写死口径）。docstring 刻意不复写策略面符号名＝④-3 grep 反锁面自洽 | 结构对称＝同名模块同函数族（裁定件②）；本面两律只随迁不简化＝对称方向向上对齐（票 ③ 硬约束）；裸 key 不落盘＝安全面向上（锚＝NAS 快照 payload 形制） |
| `gateway/collector_proxy.py` | ① 删三段 key 族（原 :670-716／:737-808／:830-856）；② paths import 块后插 `import keyauth as _keyauth`＋别名绑定七行（facade :2292-2303 先例＝调用点零改名，do_GET/do_POST 闸口与台账接线零触）；③ main `--fp` 腿两行改调 `_keyauth.fp_tool_leg(sys.argv)`；④ 死 import 清理（hmac 随族迁出、hashlib 本体零使用者＝py_compile＋全套回归直证）；⑤ `GATEWAY_VERSION` rev17s→rev17t | 别名腿＝搬家零改调用点先例复用；策略面（401 字节体／白名单／探活白名单／拒行读面助手／台账分页／两处闸口接线）留本体＝与门面口径对称 |
| `tests/selftest_proxy.py` | 78→**81** 只增不减：三枚新锁（`keyauth four-state auth probe`＝fp 册四态行为锁＋脏册负锁／`keyauth module: law-verbatim + policy-face-absent`＝律 verbatim 针＋策略面六符号反锁＋别名腿 ≥6＋compare_digest 调用两件成对 0＋版本锁 rev17s=0／rev17t=1／`KEYSYM encoding guard`＝四件编码守卫）。夹具面适配逐枚归因（断言逻辑零改）＝write_keybook 改 fp 册写入器＋fp_of_key 夹具律；wrong-shape 锁构造随动（顶层映射只含脏行＝环面空＝同 fail-closed 语义）；dirty-row 锁构造随动（五型脏行＝裸 key 行/大写 hex/短串/空 label/非 hex）；INTK-0081 静态锁 digest 针 1→0＋keybook 针钉别名行；P0-fix 静态锁空集真空真（字节面律改由 keyauth 逐针锁钉）＝逐枚在册回执 | 主套只增不减（④-2）；夹具＝测试面非断言面（H-2 先例）；形制迁移的锁面随动逐枚归因＝审计链完整 |
| `config.json.example` | `auth_key_files` comment 释义随动＝fp 册形制说明（行键＝--fp 算出的 8 位指纹、行值＝人名、"_usage" 载体行不进闸面、脏行跳过语义、旧行式 txt 与裸 key JSON 双退役＝不留双格式、册未换 default-deny 只错关）（候裁一枚＝主理放行判入租约） | 新册落地后旧释义过时＝example 与真源同拍 |
| `CHANGELOG.md` / `MANIFEST.md` | 本节＋同笔 | 同笔登记 |

契约面＝NAS/引擎契约零触碰（_AUTH_401_BODY 字节对等／三形态对话路径行为零变＝DEC-HOST-20261208-NAS-CONTRACT-FROZEN）；`auth_key_files` 键居 config.json（不入 git＝机况数据迁移非仓内契约漂移）。行为变化面＝册形制＋闸判定改哈希查集（时序变更登记见上＝同 key 同进同出不变）。回归读数（施工席当轮实跑·对开工快照）：proxy **81/81**、registry 6/6、daily_report 15/15、monitor **78/80**（红集 {{gate_at 两枚}}＝§六 遗留登记）、gateway_status **15/18**（红集 {{GS-2,GS-4,GS-5}}＝§六 遗留登记）＝对开工快照零增长。四态探针（throwaway 端口·非在岗）＝无 key 401 字节对等／Bearer 200／x-api-key 200 echo 直证／错 key 401 字节对等／脏裸 key 册 fail-closed。已知边界＝①在岗运行树 data/auth-keys.json 换算＋换窗重启＋在岗探针复跑＝主理换窗口令窗（册未换＝default-deny 兜住）；②门面侧两律差额（surrogateescape／总 catch）＝知会件 EXT-20261211-KEYSYM-FACADE-NOTICE 转递，落点归其面；③台账 fp 列与历史行零重算（fp 律不变＝三端可互算互认）；④工具腿 encode 面沿两侧同款现状＝裸 encode（票 ③ 登记非必修）。部署＝在岗 8080 换 rev17t＋fp 册换算同窗归主理候口令。

### 2.49 OPS-1211-KEYPULL：NAS key 快照接收腿＝定时 pull 供给侧→只喂间接接入面标签归因（2026-12-11 · 维护票·微档·rev bump rev17t→rev17u · 五套对开工快照零增长）

供给侧就绪知会（INTK-IN-20261211-KEYDIST-SUPPLY）解锁的接收腿。票面真源 `.collab/tickets/drafts/OPS-1211-KEYPULL.md`（v2＝决策者裁定「自持 key＝直接接入、NAS 网关＝间接接入，两套接入署名不混」复位后口径＝接入面隔离归因，非标签权威优先链）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | ① `GATEWAY_VERSION` rev17t→rev17u（PD-2 主理已裁）；② 新拉取面（网络/调度＝策略面留本体，与「策略面不入 keyauth」对称）：`_keydist_snapshot_fetch`（GET＋`X-Subscribe-Token` 头＝timeout 10s；成功＝顶层 mapping 逐行过滤（脏行跳过／`"_usage"` 载体行原样保留 S-4）＋**原子写**（tmp＋os.replace）；失败闭集（非200/HTTPError/OSError·timeout/JSON 坏/顶层非映射）＝旧册字节不动＋一行 stdout（仅类型名/状态码＝零 token 回显））＋`_keydist_snapshot_loop`（daemon 线程总 catch＝不杀进程不碰鉴权）＋`_keydist_dest_shadowed`（路径单用途负锁的拉取侧）＋main 接线（`key_snapshot_file` 随 config 目录一次性展开；`key_snapshot_url` 空＝线程根本不启动）；③ 三调用点 `key_identity(self.headers, cfg, client_ip(self))`＝chat 主链/401 POST/401 GET（ip＝归因输入非闸输入） | 出站拉取腿＝新契约面（非入站）；缺省全停用＝行为现势逐字节对等；供给侧任何故障形态对在岗鉴权零影响 |
| `gateway/keyauth.py` | ① `key_identity(headers, cfg, ip=None)` 增缺省参（None＝恒 direct＝向后兼容＝安全侧缺省）＋间接面分流腿（indirect＝快照 label→不在册取 `NASGW` 不回落 fp；direct 侧现势链 :73-77 段原样零变＝快照层零在场）；② 新 `face_of(ua, ip, cfg)`（UA 前缀 `NASGateway/` ∧ IP ∈ `key_snapshot_source_ips` 合取＝归因策略面·任何意外回 direct）；③ 新 `snapshot_labels(cfg)`（纯读零网络＝mtime+size 守卫缓存沿 KEYS_CACHE 先例＋行过滤复用 load_keybook＋**路径单用途负锁**＝快照路径 ∈ auth_key_files 即拒读一次性状态行＝机械封堵一本两用误接线）；④ `auth_ok`／`auth_ok_decide`／`key_ring` **函数体零改**（③-4 AST 零差分反锁在 selftest 内对 1cc01e2 逐枚 ast.dump 相等） | 署名按接入面隔离＝两本各归各面互不穿透（决策者裁定）；合取判定防 NAS 网关同机直接接入流量被误标＝单 IP 判必混面；闸权与面判定完全解耦（401 字节对等扩至间接探针） |
| `tests/selftest_proxy.py` | 81→**93** 只增不减＝新 rec 族 `keydist snapshot pull: face-isolated attribution + ring isolation`（夹具＝throwaway ThreadingHTTPServer 供快照 H-2 先例）：3a 拉取六态（GOOD 落盘＋夹具实测 `X-Subscribe-Token` 头＋脏行过滤＋`_usage` 原样／五失败态旧册字节不动＋状态行零 token）／3b' 调用面（face_of 六形＋direct 快照零在场＋indirect 快照 label／NASGW）／**3b'-W 接线在场锁**＝完整 HTTP 腿打闸→台账回读 tag（间接面取快照 label、同键无前缀取本地册 label＝防调用点漏传 ip 静默失效）／3c 扩两枚（快照 label 键 401 字节对等＋UA 前缀在册键探针＝闸权与面判定解耦）／3d 路径单用途反锁（读拒＋拉拒＋ring 函数零快照引用针）／3e 停用态（供给侧零命中＋overlay 缺席→tag＝fp＝现势对等）／3f token 哨兵零命中（全部捕获输出＋tmp 全盘落文件＝declared carrier config.json 除外）／③-4 AST 零差分（git show 只读取 ANCHOR）／静态针（三调用点带 client_ip＋旧形零枚＋线程名/状态行/原子写/头注入在场＋读面不入策略件＋新增硬编码 IPv4 对 ANCHOR 差分＝0）／③-7 六件编码守卫／③-8 版本针 rev17t=0/rev17u=1/family=1。既有 KEYSYM 静态锁版本针随 bump 改钉 rev17u（沿 INTK-0080/0081 family-needle 先例＝自票字面针与 bump 构造性互斥＝归因入回执） | 主套只增不减④-2；缺省 None＝direct 的静默失效方向由 3b'-W 显式锁可见 |
| `config.json.example` | 五键族入模板（`key_snapshot_url`/`key_snapshot_file`/`key_snapshot_token`/`key_snapshot_pull_interval_s`/`key_snapshot_source_ips` 缺省全停用）＋comment 释义随动（候裁-3/4 主理已裁改入租约） | example 与真源同拍（沿 KEYSYM 候裁先例）；真实 token 只入运行 config.json 不入 git |
| `CHANGELOG.md` / `MANIFEST.md` | 本节＋同笔 | 同笔登记 |

契约面＝NAS/引擎契约零触碰（`_AUTH_401_BODY` 字节对等扩至间接面探针＝快照 label/面判定均不授予不撤销闸权）；台账表列结构/分页机制/rejects 分账零触（indirect 署名走既有 key 列）。行为变化面＝新 config 键族（缺省全停用）＋归因可见面（仅间接接入面署名）。回归读数（施工席当轮实跑·对开工快照）：proxy 主套新锁族全绿（93 枚面；早期两枚并发计时锁 `client disconnect still records full usage`／`5 concurrent streams stay parallel` 本窗机器 flaky＝ANCHOR 1cc01e2 副本对照跑取证随回执具名）；monitor **78/80**（红集 {{gate_at 两枚}}＝§六 遗留）、gateway_status **15/18**（红集 {{GS-2,GS-4,GS-5}}＝§六 遗留）、registry 6/6、daily_report 15/15＝对开工快照零增长。已知边界＝①在岗启用＝主理机况工序（config.json 写五键＋token 人递注入＋换窗）；②UA 打标（PD-3）＝A 侧转发腿增量动作经主理呈对侧拍＝打标未就位前全部流量归 direct＝现势对等＝无顺序依赖；③LAN 无 TLS＝源 IP/UA 可伪造＝归因面固有敞口在册（闸权不受其影响＝最坏＝署名挪进对端册＝本面册不被污染）；④快照册 `_usage` 行收件面同样不解析不消费（供给侧语义自决）。部署＝在岗 8080 换 rev17u 归主理候口令；供给侧真网联调＝本票＋OPS-1211-SWITCH-WINDOW Runbook 两件齐后呈窗口令。

### 2.50 OPS-1212-CONTITLE：看门狗 bat 拉起路由真跑化＝launch_ledger 消费 proxy_launch["cwd"]（2026-12-11 · 直修·不出票（DF-20261211-CONTITLE）· 看门狗行为面 · GATEWAY_VERSION 零 bump · 五套对开工快照零增长）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/ledger_watchdog.py` | `launch_ledger` popen cwd：硬编码 `HERE` → `via_script["cwd"] if via_script else HERE`（launch_guarded 同形制先例）＋函数头 `via_script = None` 初始化 | 键内相对路径 bat 此前按 gateway/ 解析＝cmd rc=1 快退＝relaunch 死循环＝bat 路由自 rev17c 起纸面功能；缺省直起路由字节对等零变（回退安全面五态锁） |
| `tests/selftest_watchdog.py` | 35→**44**＝回退安全锁 6 rec（无键/非 dict/非 list/空 cmd/空 token→直起对等）＋真机实拉起机锁 3 rec（nt 分支：throwaway 19120/锁 43980 配相对路径 bat 生产形制→真 bat 实拉起端口起监听＋GetConsoleTitleW 标题回读逐字断言＋relaunch 日志在场；夹具自清＋POSIX skip 行） | 本缺陷根＝该腿从未真机验证＝验收锁禁再纸面 |

行为变化面＝看门狗重启路由（proxy_launch 键在场时从纸面转真跑）；对外契约面零触碰；bat 本体零改（GBK+CRLF+title 行合规在案）。生产在岗验证＝换窗后主理机况工序（V-4）。CHANGELOG/MANIFEST 两笔＝主理代记（工程席读面被敏感值闸拦＝裁决③改派）。


### 2.51 DEF-QA-20261211-CWDEMPTY（P2）：launch_ledger popen cwd 空串态落 HERE（2026-12-11 · QA 伴生缺陷票·守卫 or 修· GATEWAY_VERSION 零 bump · 五套对开工快照零增长）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/ledger_watchdog.py` | :698 `"cwd": via_script["cwd"] if via_script else HERE` → `(via_script["cwd"] if via_script else HERE) or HERE` | QA 对照臂实证＝合法 dict 缺 cwd 键／cwd="" 态 read_proxy_launch 返回 cwd=""→Popen(cwd="") 抛 WinError 123＝绝对 bat 无 cwd 键修前可用修后败北回归；守卫 or＝None→HERE 字节对等（缺省直起路由零变）∧""→HERE（缺陷修）；票面字面 `via_script["cwd"] or HERE` 不可实施（None 态 TypeError＝与 §四 字节对等边界互斥）＝偏差呈报→QA 小验收裁定在册 |
| `tests/selftest_watchdog.py` | 44→**48**＝cap_launch shim 直证锁两枚（缺 cwd 键／cwd="" →popen cwd kw＝HERE）＋真机回归锁（nt 分支 throwaway 19122/锁 43982 绝对 bat 无 cwd 键→--cycles 实跑 port_up True＋端口/锁 free 断言＋夹具自清＋POSIX skip 行） | 禁再纸面＝回归 E 臂形制真机坐实；直证锁钉 or 语义三态 |

读数＝watchdog 48/48／proxy 93/93 不恶化／四邻沿册零增长；commit b9493a0；登记笔＝主理代记（裁决③成例）。


### 2.52 OPS-1213-WLRETIRE 拍一：前置兼容件＝Basic 取头改写腿＋401 凭据窗提示头＋switch_proxy /health 持 key 腿（2026-12-13 · 维护票·normal 档·GATEWAY_VERSION 零 bump rev17v 不动·白名单四词号零触）

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | 策略面新函数 `_basic_key_view(headers)`（Basic→base64→user:pass 拆→key 取 pass 空取 user→`x-api-key` 视图；解码失败/非 UTF-8/双空＝诚实回落原 headers）；POST 顶闸/GET 兜底闸/chat hoist 三处取头入参改喂视图（闸结构与白名单合取项零动）；GET/POST 两处 401 补 `WWW-Authenticate: Basic realm="gateway"` 头（两面恒加＝零路径判别；`_AUTH_401_BODY` 字节零动） | 浏览器原生凭据窗＝monitor 侧持 key 唯一零改码枝（同源自动重放＝monitor.js/ext.js 零触）；decode 面居本体不入 keyauth＝零第二 auth 源（C2 R2-1 解耦＋R2-3⑤ 改取头不改身份） |
| `gateway/switch_proxy.py` | `health()` 补 `Authorization: Bearer <key>`，key 载体＝环境变量 `TOKEN_LEDGER_GATEWAY_KEY`（H-1 主理裁候选①）；无该环境变量＝不带 key 照发＝腿诚实走既有错误面语义（禁静默当 PASS） | 换窗安静判据走 /health＝白名单退役后该腿必持 key；裸 key 只落环境变量＝不入 config/任何可同步文件＝泄漏面最小；看门狗探活＝裸 TCP＝天然零触（watchdog 两件 diff＝0） |
| `tests/selftest_proxy.py` | 新 rec `WLRETIRE basic face: prompt header + decode leg + no second source`（白名单在场态可判子集＝401 头两脸＋Basic 进闸/错 key 401/解码失败回落/user 腿＋静态反锁 decode 面单源与 keyauth 零 Basic 字样）；KEYPULL 静态 callsites 针随形改钉（family-needle 先例归因）；93→**94** 只增不减 | 票 rec 锁定名在册；「GET /monitor 无 key＝401」属拍三态判据本次不落＝归因登记 |

清零刀（S-1＝白名单四件套）零字面落盘＝受 S-5 时序硬门（E-①A 回执＋E-②订阅腿首下发候）；本笔＝盘上「白名单在场＋兼容腿就位」中间态＝任何自动重拉无害。真机两场景取证属换码窗后工序；在岗 8080/8787 零触。INSTALL.md `TOKEN_LEDGER_GATEWAY_KEY` 释义行＝租约外候主理补。


### 2.53 TK-UNIGW-DAYPROC-20261214-1：B5 日报进程化＝日报调度族自 collector_proxy 整族退役＋`--loop` 常驻入口＋start-daily-report.bat 入册（2026-12-14 · 重构薄票·工程席 · rev bump rev17w→rev17x · 仓根受版本文件 10→11）

背景（挂账真源）：DEC-HOST-20261213-CONTRACT-FINAL :387「B5 日报进程化另立候裁」＋设计书 §二-5「B5 日报调度＝现在就已可拆（最易刀位）」；主理终裁 DEC-HOST-20261214-DAYPROC-ADJ＝三候裁全甲（S-1 整族退役／S-2 本件加 --loop／S-3 环体拆可注入函数＋四语义格）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/collector_proxy.py` | 日报调度族整族摘除＝`_fire_daily`＋`_report_scheduler_loop`＋main 线程挂载腿＋stdout「daily report scheduler merged…」行＋ledger-service.log 启动行内「daily report merged into this process (daemon thread)」文案＋docstring 说明段＋reporting sys.path 插入腿＋`import traceback`（唯一消费者随族走）；版本针 rev17w→rev17x；`_append_line` 通用腿不摘（主链 ledger-service.log 另用） | B5 出内核＝日报语义零在场（grep 收口零命中）；启动行文案改诚实不误导 |
| `reporting/daily_report.py` | 纯增段（67 行零删除）＝`--loop` 旗名＋`report_loop()` 可注入环体（now_fn/sleep_fn/fire_fn）＋`_fire()`（日志行制字节兼容旧调度器）＋`import time/traceback` | 入口与消费者一本（S-2 甲）；旧 `daily-report.log` 消费者不断 |
| `start-daily-report.bat`（新建） | 仓根人肉入口＝锚路径自解析＋.venv→TOKEN_LEDGER_PYTHON→python 三级退路＋`--loop`；GBK+CRLF 沿 start-proxy.bat 形制 | 一脚本一定义一服务沿例；零新 config 键（载体律 Q5 甲） |
| `tests/selftest_daily_report.py` | 追加五格＝L-boot／L-newday／L-notyet／L-error（四语义格）＋L-logline（旧日志行制字节兼容正则钉）；现 15 格零改＝15→20 | S-3 甲＝免子进程时钟依赖·确定性；「日报语义零改」守卫镜像 |
| `tests/selftest_proxy.py` | 版本针六处 rev17w→rev17x 随 bump 改钉＋rec 名随动（族针随册先例白纸） | 摘调度线程＝网关可见行为变（stdout 行变）＝bump 义务落（主理终裁 S-2 点名） |

不变项：`reporting/html_report.py` 整件 diff 空；`daily_report.py` 的 `build_report`/`gate_section`/`load_day`/`do_day`/`run_daily` 函数体零改（纯增段直证）；`config.json`/`config.json.example` 零新键 diff 空；A 契约面零触碰；仓根受版本文件 10→11（本件入册＝连带义务①）。

### 2.54 TK-UNIGW-LLMPROBE-20261214-1：B2 引擎观察面拆腿＝LLM 探针插件本体首件（2026-12-14 · 开发票·插件 N 件家族第一枚本体·工程席 · GATEWAY_VERSION 零 bump rev17x 不动 · 仓根受版本文件 11 恒等）

背景（真源）：设计书 §四-2「B2 引擎观察面＝可拆（探针插件）：三型解析＝LLM 专属＝插件体」＋backend-plugin/v0 契约转正＋HOOK 票挂点位④ `engine_live_provider` 已在岗＝本票＝「挂点在位」到「语义在体」实装笔。主理终裁 DEC-HOST-20261214-LLMPROBE-ADJ＝三候裁全甲（P-1 双轨保留／P-2 ①静态装载腿／P-3 ①子包落位）。SEATVOID 链在册（DEC-HOST-20261214-SEATVOID／LEASE-REISSUE＝原起草/签注席作废→有效架构席重认核 fbfd0b0＋租约重签现势笔；偏差级注记「施工先于有效签注」如实入案）。

| 文件 | 改动 | 为什么 |
|---|---|---|
| `gateway/plugins/__init__.py`（新建） | 子包定义 13 行（新目录声明义务＝票面 STRUCTURE §六 已履行） | P-3 甲＝仓根 11 恒等·内核族目录不触仓根白名单 |
| `gateway/plugins/llm_probe.py`（新建·265 行） | 引擎观察族逐字节随迁＝`_prom_gauge`/`_engine_key`/`_engine_fetch`/`_pos`/`_live_lineage`/`_live_prom`/`_live_llamacpp`/`_LIVE_PROM_NAMES`＋provider 入口 `provide_engine_live(c)`（config dict→`{capacity,active,queued}` 或 None）；`expand_path`→私有 `_expand_path` 受控改名一枚（stdlib 闭集下语义随迁腿＝白纸册头）；docstring 口径族随迁（只吃自报·永不吃启动配置·永不猜＋ProxyHandler({})＋2s 预算＋任何失败→None） | S-1＝插件体＝import 面⊆{json,os,urllib} 零内核模块零 hook_registry；TTL 缓存零读写＝缓存归内核（HOOK 既裁）；对引擎只 GET 零写面（契约 §四 只读不反向） |
| `gateway/plugin_bootstrap.py`（新建·60 行） | `bootstrap_hooks()`＝静态显式 import `plugins.llm_probe`＋`register_hook("engine_live_provider", …, source="plugin:llm-probe")`；fail-soft＝装载失败一行归因零注册永不 raise；零 importlib/零 __import__/零名册查表 | S-2＝装载腿＝内核族装载面（红线射程＝主链内核件永不动态探插件＝P-2 ①甲白纸）；ast 双扫负锁在册 |
| `gateway/collector_proxy.py` | **insert-only 恰 11 行**＝import 段装载腿 import 7 行（新 :104-110）＋main 挂载段一问讯行 4 行（新 :2505-2508）＝2551→2562；adapters 回落腿 :622-828 全保留；挂点位字节不动（hunk 零覆盖）；版本针零触 | P-1 甲＝双轨保留＝插件缺位/异常现势逐字节回退；difflib tags={equal,insert} 强形制直证 |
| `tests/selftest_llm_probe.py`（新建·455 行） | 六格＝T1 十臂双 fixture 逐字节对等钉（lineage dict/list＋prom＋llamacpp＋未知嗅探臂＝插件 vs 内核 adapters）／T2 TTL 不绕钉／T3 fail-soft 钉／T4 红线 ast 钉／T5 口径字面钉／T6 注册归因＋零装载态钉 | 插件本体守卫真源；QA 独立复核＝ast.dump 6/7 直接 EQUAL＋改名归一后全等 |

不变项：`gateway/hook_registry.py`/`plugin_registry.py` 整件 diff 空；GS-2 engine_live 行键集零反转＝NAS B 区字节契约在场直证；`config.json`/`config.json.example` 零改（缺省零注册态＝backend_plugins 键施工收口时点零在场·备份 .archive/config-bak/config.json.pre-p5reg 直证）；A 契约面零触碰；仓根受版本文件 11 恒等。灰度＝in-process 装载链装载前后 engine_live 读数 json 逐字节等值直证；装载腿随下次换码重启起效（与 rev17x 换码窗同窗）。


### 2.55 TK-UNIGW-GATE-20261214-1：路由门禁＝门机制族吸收（K-7 抽取枝·内核五件②落件）＝gate_registry 五段骨架容器新建＋collector_proxy 问讯/转发腿插段（2026-12-14 · 开发票·内核五件收官·工程席 · GATEWAY_VERSION bump rev17x→rev17y · 仓根受版本文件 11 恒等）

- 新建 `gateway/gate_registry.py`（567 行·blob 现钉见施工笔）＝五段骨架＝门注册（register_gate/unregister_gate/doors_of_profile＝G-1 甲两参·GATE_KEY_RE 沿 PLUGIN_ID_RE 同族·数值槽全注入）／开闭差分 ensure_gates 一条路（开新·撤亡·换线＋死亡派发）／探活 _probe_tcp（raw TCP 层在场性＝与 C2 供体段 ast 恒等）／TTL _GATE_READS＋monotonic 时效戳（G-3 甲·is-None 判缺）／门亡账亡三挂点内联原子＋挂腿注册面 register_leg/clear_legs（四空册缺省＝机制段自足＝禁预埋值面＝G-2 甲）＋patrol_once 一拍（零新环零新线程律随迁＝常驻权归消费侧）＋词表纯度＋import ⊆ stdlib。
- `gateway/collector_proxy.py` insert-only 四插＋一枚版本针 replace＝_gate_query 问讯腿（fail-soft 滚用 _hook_query 形制）＋_gate_relay 命中腿（target 透传＝上游失联恰一 502 door_upstream_unreachable）＋两问讯点位（POST 顶闸后分流前／GET 兜底闸后 relay 前＝闸后＝default-deny 不破）＋free_obs_dispatch 派发位；rev17x→rev17y。
- 新建 `tests/selftest_gate_registry.py`（614 行·T1-T8 八格免真机 in-process＝8/8 两环境）＋`data-defs/gate-mechanism-note.md` 机制面注记。
- 供物体＝C2 P6 拆刀 EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1（19 枚闭集六格＝inbox 归档）；跨域直呼三枚处置＝want 参入口/doors_of_profile 对位/消费侧挂点重挂；ws fail-soft＝桥体不搬＝升级请求落穿现路径（宿主前置具名）。
- 不变项＝Gate 排队闸族/keyauth 族/_AUTH_ALLOW 族/401 报文/ledger/monitor/status 面/plugin_registry/hook_registry 全字节零动（G7＝0 直证）；缺省零注册＝现势逐字节对等＝A 侧零换窗。
- 后继＝门转发腿生效窗＝C2 插件门注册在岗（载体①接线＝消费腿接线票下一刀）。

### 2.56 TK-UNIGW-CONSUME-20261214-1：申报消费腿接线＝插件申报面→内核消费面（comfy-split-facade 首件消费＝GATE 门转发腿生效线接通）（2026-12-14 · 开发票·插件 N 件家族消费侧首件·工程席 · GATEWAY_VERSION 零 bump（1b 落裁＝bump 挂 OPS-1214-NEEDLE 另笔）· 仓根受版本文件 11 恒等）

- `gateway/plugin_bootstrap.py` 扩段（60→209 行·G-C1 甲）＝申报→门实体接线腿：有效申报（load_declarations 公开 API）→register_gate（门键＝plugin_id 直用·route_prefixes 面值直传零筛补·target＝内核 config upstream 面值＝G-C2 甲-1·数值槽缺省）＋节拍启动段（≥1 门才起单 daemon 线程 "gate-registry-patrol" 跑 door_patrol 环＝一 task 一机制零新环＝_PATROL_LOCK 幂等单起）＋fail-soft（申报缺位/校验红/装载失败→一行归因→零门注册不起拍＝现势逐字节对等＝G-C3 甲）。
- 新建 `tests/selftest_consume_legs.py`（8 格两环境）；随修 `tests/selftest_llm_probe.py` T4 负锁滚更（闭集 {hook_registry,plugin_registry,gate_registry}＝DEC-HOST-2026-12-14-CONSUME-BUMPADJ 落裁2 授权）。
- collector_proxy/gate_registry 全字节零动（GATE 产物只消费 API＝五件 blob 恒等直证）；watch_url 零消费/guard_entries 零接防混直证；生效窗＝换码窗后。

### 2.57 OPS-1214-NEEDLE：版本针滚更 rev17y→rev17z（CONSUME 落裁1b 挂账兑现＝维护票薄票·运维识别面）＝collector_proxy :162 单行 replace＋selftest_proxy 两 rec 随钉（2026-12-14 · 维护挂账兑现·工程席 · GATEWAY_VERSION bump rev17y→rev17z＝rev17z 一次带 CONSUME＋OBSFIX 两载荷＝换码窗只开一次 · 仓根受版本文件 12 恒等（开票轮 11＝NEEDLE 窗历史面差随登））

- `gateway/collector_proxy.py` :162 一行 replace＝GATEWAY_VERSION rev17y -> rev17z＋行尾注释沿 GATE 先例句式追加（CONSUME 族针随册 rev17y->rev17z＝消费腿接线载荷入针＝1b 落裁挂账兑现）＝numstat 1/1 单行性（V3）＝除该行外全字节零动＝:939 读取腿零触。
- `tests/selftest_proxy.py` 两 rec 随钉＝④-8 keyauth law-verbatim 族（rev17y 退场计数 0／rev17z 计数 1＋:2672 注释链追加一行）＋③-8 keydist 族（rev17y=0／rev17z=1／fam=1＋描述行沿 needle follows the bump 先例句式追加随登句）＝断言结构零变＝随钉非加格＝总格数 94 恒等。
- 排程与载荷＝本票合并晚于 TK-UNIGW-OBSFIX-20261214-1 施工笔（V0 宽窗 N=12 主判据开工现跑命中在册）＝rev17z 生效＝用户重启 8080 换码窗时点＝门转发腿＋消费腿＋归因去重三载荷同窗对读（ops 面白纸非本票施工面）。
- 零功能行为变化＝版本针仅 /capabilities 自报字符串滚更（落裁1 原文在册＝运维识别面非功能面）＝禁动面 gate_registry／plugin_bootstrap／plugin_registry／observability_container／keyauth 族／monitor／config／data／docs 全枚举 diff 空（V4）。

## 三、如实登记：代码分叉

这套脚本与 5090 工具包里的 `skill-token-ledger/scripts/collector_proxy.py`（母本，260 行）**不是同一份文件**：

- 母本是原型：按 key 归因的能力已有，但转发是 `resp.read()` 整包缓冲，且没有看门狗、日报合并、硬件监控、切换保护、回归自测。
- 本包基于本机实例版（641 行），已修整包缓冲并补齐上述能力，又额外打了 2.1 节登记的那些移植补丁（数量以该表实际行数为准，不写死）。

⇒ **以后改功能要两边对照同步**，不存在单点收口。本包是独立发行版，改它不会自动影响另一台机器上的生产脚本，反之亦然。2026-11-11 轮的归因修复已按此原则两边同步改磁盘，当时两边进程都未重启；此后生产 8080 已于 2026-11-12 20:19 切换到 11-11 修复版并实证生效。2026-11-12 轮又按此原则把看门狗的「端口跟随 config / POSIX 脱离会话」行为两边对齐（生产看门狗进程待主理人交接，见 2.6 节）。

带过来的 5090 母本能力（`force_include_usage`、非 2xx 落账、`--fp` 算指纹、按 key 映射）都保留了，没有丢。

---

## 四、明确没有带过来的东西

| 5090 旧链有 | 本包情况 | 影响 |
|---|---|---|
| 完全不进业务链路 | 做不到，反代天然在中间 | 故障面更大，靠守护进程 + 切换纪律兜住 |
| 断点续读（offset）、断线回放 | 不需要，代理直接截获响应，没有日志可追 | 无 |
| 开机补跑昨天日报 | 改为「服务启动先查一次」，效果等价 | 无 |
| `prefill_tok_s` 字段、并发事件行 | 本链不产生 | 旧数据在网页报表里少一列，日报不受影响 |

---

## 五、交付前验证（由 QA 独立复核）

- 包内全部 `.py` 语法编译通过。
- 在**全新临时目录**复制整包、生成配置、用临时端口跑 `selftest_proxy.py`、`selftest_watchdog.py` 与 `selftest_monitor.py`；三套回归按**实际用例数**报出，不写死历史数字。
- 生产 `usage/selftest_watchdog.py` 单独跑通并按当次实际用例数报出；单独实测生产看门狗新增的自包含 `ports_from_config()`（正常配置 / `[::]:端口` / 坏 JSON / 端口非数字 / 缺 `watchdog_lock_port`）与显式 `--port` / `--lock-port` 优先语义。
- 两个启动夹 VBS 可执行语句与注释全 ASCII、CRLF 换行，命令行含 `--lock-wait 86400`；可由 VBScript 解析（静态检查，不真执行）。
- 2026-11-12 ZIP 为 24 文件，只含 `config.template.json` 不含 `config.json`，`start.sh` 包内权限 0755，`start.bat` 保持 GBK + CRLF；全包（源 24 + 包内 24）真实指纹与真人姓名 0 命中。
- `bootstrap.py --check` 用临时端口配置跑通；坏配置（大写 hex 键、空姓名、同姓名合并、`lock_port == watchdog_lock_port`、空 `key_labels`）确实能报出对应的 fail / warn。
- 全包扫描：所有 `.py` 代码零硬编码（无盘符、无用户名、无 Python 版本路径）；文档以占位方式描述来源，不含真实 key 指纹与真人姓名。
- 伪装 `sys.platform` 为 `linux` / `darwin` 跑路径与端口分支，不崩；缺 `lsof` 时安全降级。
- 确认全程未连接、未占用、未重启生产端口；8080 监听 PID 在交付前后保持一致。

### 2.58 TK-UNIGW-OBSFIX-20261214-1：观察容器归因去重＝_attribute 兑现自声明 transition 契约（刷屏封堵）（2026-12-14 · 缺陷票·微档·工程席 · 零 bump（版本针归 OPS-1214-NEEDLE＝rev17z 同窗带上）· 仓根受版本文件 12 恒等）

- gateway/observability_container.py（110→129 行）＝J-1 采甲落码：模块级记忆面 _ATTR_SEEN＋去重闸门 _flush_attributions＝当拍归因签名集整体替换记忆（首见一行／同款复拍零打／消失自动摘除／再犯重新可打＝transition 零老化）；三处归因先攒后发（段循环收集→循环尾统一发→异常路径单点）；plugin_sections 返回值与遍历顺序零变＝零行为面变化。
- tests/selftest_observability_container.py＝reset_state 清记忆随钉＋T7 去重回归加项（四拍 1/0/0/1 行全文恒等）＝21→22 格。
- 随修枚 684e99a＝CONSUME 守卫册 C8 observability 两钉滚载荷后现值（脱针归因＝本票载荷＝因果归位制落裁(a)）；节点4 独立验收红0黄0备注4（独立夹具 17 项全绿＝两族混排逐签名独立去重＋异常注入臂）。
- 教训入册＝载荷票 G5 邻面名册必含一切钉该载荷 blob 的守卫册（consume_legs C8 五钉面）＝本票开票名册缺它＝Y1 同案型二度登记级。

### 2.59 TK-DEFECT-REFWIRE-20261217-1：语义提交路参考图字段族消费缺口（DEF-LIVE-2）＝REFWIRE 最小刀三件＋守卫两臂（2026-12-17 · 缺陷票·工程席 · 零 bump（版本针沿插件时代册不动）· 仓根受版本文件恒等）

- registry_face.py：`_FIELD_TYPES` 十字段闭集扩 `references: dict`（真表第十一字段入闸＝只闸顶层类型＝族内不筛）＋守卫纯件 `assert_no_ref_placeholder`（序列化面 `__REF` 前缀检测＝ValueError 具名归因＝build_graph 本体零改）。blob 7b63c6e2→af8931ba。
- comfy_gateway.py：`_references_unsupplied` 判定纯件＋受理腿注册名命中后渲染前 403 `references_unsupplied` 拒放臂（403 准入族同族同位＝不落计量提交行）＋渲染后守卫调用落既有 500 `generate_render_failed` 臂＝零新码；h_prompt 本体与 _intake_submit 共用段字节零动（C9 段哈希 315d406a/108 恒等直证）。blob 97b01b3b→e33b9e07。
- 随码臂 R8 形状闸（七变体细粒度现值枚举＋非 dict 三臂 last-good）／R9 拒放臂（qwen 型＋任一媒体族规则＋零误拒＋零计量行）／R10 守卫五形＋顺序钉＋静态 grep 零占位／R11 探针同构受理腿复算改判＝真表只读 sha 恒等自证（R7 撞名顺延命名在册）。
- parity P1 两枚载荷钉现值现算滚更（97b01b3b→e33b9e07／7b63c6e2→af8931ba）＝consume_legs C8 零触零回改；六册完工轮全绿＝registry_consume 46/0（只增）＋parity 55/0＋consume_legs 17/17＋monitor 92/92＋plugin_registry 53/0＋termdom 67/0。
- 主理换码窗活体面值（pid 39540）：qwen-image-2.1 带槽条目 403 references_unsupplied 字面到位／minimax_h3_i2v 覆盖层零槽 200 属设计内／t2v done 零回归；拒面现值扩 94/124 入缺陷账量化节（去重口径 42 条目/24 带槽/去重 127 键 77 拒 gap=0）。
- 节点链：节点4 独立验收绿0黄0（G-W1~W6 逐格复跑）→补宣⑤对表读数件 append（G-W6 哈希 38ee6b02→f8080eeb9179）→节点5 产品无条件签＋release-qa 签＋集成验收结论→节点6 full-rollout 无保留签→完结（状态机 4→5→6→完结＝签字集沿 REGCONSUME 先例）。审计四枚＋产品签＋收口登记落 .collab/audits/＋.collab/product/。
- 文档随滚归主理文档闸＝`references_unsupplied` 入契约 403 族闭集＋APIDOC 拒码随滚（docs/backend-plugin-contract.md :160「修复在开轨」句随滚改宣）。

### 2.60 TK-DEF-CONDENSEG-20261218-1：cond 外拆桥不可存盘 conditioning 形态适用性判定＝ACE1.5 族三段拆必红修复（2026-12-18 · 缺陷票·P1（QA 双复核即生效＝D-20261218-GRADING 新例首案）· 工程席 · 零 bump 沿插件时代册 · 换码上线独立票闸在册未换码）

- split_rules.py 单刀三处 hunk（blob 762e5fb6→7adcb7c9＝parity P1 现钉）：UNSAVABLE_OPTION_PRODUCERS／COND_WASH_BARRIER_CLASSES 两常量册＋具名纯函数 cond_unsavable_options（ref 源＋入边上溯扫 producer 闭集＝widget 真值位/缺位/连线三态只紧不松＝ZeroOut 洗涤屏障截断＝unknown 推定干净白名单保守面）＋cond_split_info 判据段第四族调用（命中＝cond 面不落 None＝两腿现状路＝用户 L0 裁「不可拆的不拆跟主生成段」语义承接零新语义面）＝apply_cond_t/d、cond_replayable、cond_stale、derive、resolve_recipe 本体零改（六函数 AST 恒等三窗交叉直证）＋RECIPE_VERSION=2 零滚（缓存自愈走既有失效腿）。
- termdom 册 T12a-e（六 rec 只增不减）＝73/0 全绿＋T11 八枚逐名零回改；六册邻面全绿恒等；28 枚快照离线重放＝cond 7→5 恰两枚翻 None（sig a04f072f6f3585d3／eb9af02421d3d180＝两枚 error 直证图）26 枚逐字节零扰动；配方盘 24 枚离线复算＝两脏 stale 自愈＋五 clean（含 H3 族点名钉 b59ff6693f1b058c）逐字节不变。
- 节点链全走账：施工 533151a→节点4 独立验收五格全绿 c032236→节点1~3 追签六枚 3567d96＋产品范围签/节点5 签 2c4ce5c→节点5 release-qa 零漂移＋集成验收共存零互斥＋节点6 full-rollout 无保留（生效面如实界定＝码面就绪待部署）→完结；收口登记九节落 .collab/audits/收口登记-TK-DEF-CONDENSEG-20261218.md。
- 定级新例首案＝P1 由 QA 双复核判词（1c3c285b／b67f8614 同值）即生效＝D-20261218-GRADING（用户裁定＝定级归审计席职责不逐件呈拍）。
- 换码窗＝主理按四段部署流程自主排窗（换码后应采直证＝463c 复投 legs=[[A,1101],[B,3001]] 无 T 随窗登记）；本笔落 HEAD＝CONDCACHE 载体一开工窗开。

### 2.61 TK-FEAT-CONDCACHE-20261218-1：跨会话输入 hash 缓存命中机制＝载体一 cond_cache（TE 段跨请求保温·内核后端无关＋ComfyUI 适配层）（2026-12-18 · 功能票·零定级格（功能票＝D-20261218-GRADING 不适用）· 工程席 · 零 bump 沿插件时代册 · 换码上线独立票闸在册未换码 · 开关出厂 false＝零流量）

- 内核规格件＝data-defs/cond-cache-kernel-spec.md（architect 内容稿照录＝内容真源两臂分立形制首案；sha 1ef69299→76efb63b＝AC-1 安全垫口径勘正随滚笔 3b07b79＝落位件字节恒等；Part A 内核节 G-K8① 六字面 grep 全 0＋「任何三段式后端可实现」三处在位）。
- 载荷笔 f912c12（锚 2ec6c16）＝split_rules 指纹纯函数 cond_fingerprint（canonical V/F/S 行制·sha256[:24]·五型 None 出口只紧不松＝既有六函数本体零改·配方零新增字段）＋comfy_gateway 开关装载腿/水位 cap 腿/disk_free 腿/索引 lookup-store 腿/回收四腿（缺位点删→TTL→条目数/Σbytes LRU→水位）＋tsplit 三叉（T 前查索引＝命中跳 T 段零提交／搬运段缓存命名+store 前置水位拒存降级／收口清理腿缓存根保温不清）＋declaration 两附挂节（cond_cache value:false／cond_cache_cap value:0）＋termdom 册 F/K/R/静态四臂只增不减＋parity P1 四钉滚更（P0 恰 16 不变）。
- blob 滚值四对＝split_rules 7adcb7c9→fb2a150d／comfy_gateway e33b9e07→d4536c4d／plugin_declaration.py e5184650→23a97c6a／plugin_declaration.json 册钉 a4690f0e→0d2000b7（INTK-0115 漂移沿「先落者为准后滚者为准」律现算随修注在册）。
- 节点链全走账＝1→2→3→4（签字八枚）→4→5（return-type 完成）→5→6→完结＝G-K1~K10 十格全绿·缺陷 0（QA 节点4 独立复跑不采信回执＝K-a3 二投 T 计数 1→0 机械兑现需求面值／G-K5 锚码两跑 28 枚四字段 mismatch 0／G-K6 禁动三枚哈希恒等／G-K9 拒存日志行＋任务 success 并存／G-K10③ i2v/r2v/mref encode 内化 wrapper 直证）；节点5 四签＋节点6 full-rollout 无保留（生效面如实界定＝码面就绪待部署＋三态分明）。
- 纪律案型三枚入收口登记§六＝QA 首窗早退补救（fresh 重开验收窗成功）／向已收线席投令不唤醒（改派单实例）／租约补录 52fcc2f8（S-5 白纸＋--allow-overlap 照登＝收口登记文件名尾段 `-1` 漂未咬合＝lease-issuer 两源判定口径登记候勘正）。
- 观察项四枚转登（O-1 docstring 微差／O-2 upload 键假阴＝降级安全候具名键族薄票可并载体二／O-3 ROOT 空目录／O-4 gk10 口径注记）；解锁＝载体二实装票 TK-FEAT-REFLATENT-*（票面规格已入册候排）；灰度开闸＝cond_cache.value→true 另笔人工动作候排；换码窗＝与 CONDENSEG 同窗＝下次门面启动两载荷同生效。

### 2.62 TK-FEAT-REFLATENT-20261218-1：跨会话输入 hash 缓存命中机制＝载体二 reflatent_cache（参考素材 VAE-encode latent 跨请求保温·内核腿复用载体一＋分立九腿实例）（2026-12-18 · 功能票·零定级格 · 工程席 · 零 bump 沿插件时代册 · 换码上线独立票闸在册未换码 · 开关出厂 false＝零流量）

- 主理前排裁三枚＝J-1 采甲（mp4 fv 行 importlib 惰性 PIL＝P2 import 闭包零扩目·解码失败→fp None 只紧不松）／排程开／H3 桥面外＝outbox 交接件 EXT-2026-12-18-H3LATENTBRIDGE-REQ-v1（a7d7ea3f＝投递归用户/对面会话取用）。
- 载荷笔 1447a7d（锚 fdde8de）＝split_rules 四册＋latent_segment_info／latent_fingerprint／_reflatent_fv_line＋comfy_gateway reflatent 九腿分立实例（三锁独立·两缓存根零共）＋run_generic_ab 三叉（命中摘 encode 子树＋9012 重接／未命中 9011 叠注＋推定名预清理／收口具名重命名→store）＋declaration 两附挂节＋termdom +704/−0 只增＋parity P1 四钉滚更（P0 恰 16）。
- blob 滚值四对＝split_rules fb2a150d→ca941e8b／comfy_gateway d4536c4d→f7b03ea4／plugin_declaration.py 23a97c6a→34716728／plugin_declaration.json 0d2000b7→b720d86c；注入号闭集 9001/9002/9003/9011/9012 与 cond 910%d 零碰撞反验；G-L6 十五枚哈希钉 15/15 三方恒等＝载体一两臂零扰动。
- 节点链全走账（seq 190~197·末针 e145af5f）＝1→2→3→4（签字八枚）→4→5（完成）→5→6→完结＝G-L1~L9＋RG-1 全绿·缺陷 0（G-L2 独立探针二投 encode 零在场＋9012 字面重接＝需求面值机械兑现／G-L5 28 枚五字段 mismatch 0＋四桶 4/2/4/20／G-L4 载体一 37 枚点名绿＋旧册 109 跑新码／G-L7 缺省三方恒等字节级不变／G-L8 具名键族 O-2 载体二面闭合／G-L9 拒存并存＋禁扫盘反验）；节点5 四签（产品 70d68002／release-qa 4828c7d3／集成验收 0c6d2986／引用继承缺位如实）＋节点6 full-rollout 无保留 b054c1a1（生效面界定＝码面就绪待部署）。
- 话术红线三节点独立复核＝三词正面表述 0 命中；兑现面窄化口径如实＝SeedVR2 图片面即时可命中一枚＋H3 核心场景零命中＝前置闸＝禁「省重编 VAE」泛化。
- 观察项四枚转登（gk10 口径沿 O-4／REFLATENT_ROOT 空目录沿 O-3／_wait 失败路推定名律／cap=0 全清面沿册）；纪律案型＝eng 首窗收线未完结→续令完工（落盘工作物律）＋push reset 单发重试沿册。
- 换码窗＝下次门面启动＝CONDENSEG＋CONDCACHE＋REFLATENT 三载荷同窗生效；灰度开闸＝reflatent_cache.value→true 另笔候排；H3 收益闸＝实例侧桥前置（outbox 在册候对面表态）。

### 2.63 TK-OPS-CACHEON-20261219-1：两载体缓存开闸＝declaration 两枚 value→true 换值随滚（维护票·微档减签档·承接两收口白纸「开闸另笔候排」）（2026-12-19 · 零 bump 沿插件时代册 · mtime 热读＝换值落盘即入现路＝非换码票）

- 微档三判据＝文件数 3≤5 沿 OPS-1211 先例＋准入四判据（零 API／零迁移／单域／可逆）逐条自证入票面；draft 5e04a7c5（ANCHOR a9a5a15）＝架构席戳破主理指令 docs/drafts/ 落位违例改定 .collab/tickets/drafts/＝席位守则正例入册。
- 载荷一笔 159fc24（amend 随正）＝declaration 两枚 false→true（LF 钉 b720d86c→8f2a7347＝预测命中·cap 零动）＋termdom 六格改判开闸态读数＋新增 flip-back 回切自证两枚（146→148 只增不减·格名保持·G-L4 点名零回改）＋parity P1 滚钉旧→新对注。
- 链账＝establish fbad09cd→1→2（微档入界自证 1b341c9b）→3（d8dae929）→4（f4d777f6·租约 1107c23e 显式互斥签注沿 b31131a4 先例三度触发两源漂案型）→5（完成 aa19f8aa）→6（b13d1cc9）→完结（cf7bef03）＝QA full-rollout 无保留 8301ff9b。
- 验收读数＝termdom 148/0 双解释器＋parity 55/0 P0 恰 16＋switchctrl 23/0＋守卫族四册恒等零新增红＋回退构造性验证 git show 0fd61dd hash-object 恰 b720d86c＝字节级回退判据成立＋话术三词双 exit 1＋开闸在场直证 K-c1/GL-c1 真装载腿 True。
- 生效面＝码面零改动＋申报面已入现路（8080 pid45900 在岗消费臂）；收益面＝SeedVR2 图片族＋非 H3 族重复素材口径不外推；H3 收益闸＝实例侧桥候对面表态沿册；首周命中/拒存观察臂另腿＋应采直证清单兼采在册。
- 案型入账＝工程席 Git Bash 误用 PS here-string→message 游离 @＝回执自报＋主理未 push 前 amend 随正＝纪律正例；raw CRLF 预测未命中（e609d873≠d2148463）＝LF 态钉口径零影响。

### 2.64 TK-FEAT-DITOUT-20261219-1：跨会话输入 hash 缓存命中机制＝载体三 ditout_cache（D→V 桥面扣押 DiT 段产出 latent 跨请求保温·完全抽象＝不认权重不认工作流·用户亲笔设计四轮收口）（2026-12-19 · 功能票·零定级格 · 工程席 · 零 bump 沿插件时代册 · 换码上线独立票闸在册未换码 · 开关出厂 false/0＝零流量＝开闸另笔沿 CACHEON）

- 口径收口四则＝完全抽象（key＝段输入链 hash＋DiT 段 canonical 结构 hash＋seed 全链含 seed）／权重名天然在工作流 canonical 内／同名换血零设防（用户裁）／剔 seed 面永不做（12-18 语义拒绝白纸不触犯）。
- 候裁甲案裁死＝J-1 declaration 出厂 false/0＋J-2 闭集 bridge=="img" 闸（av 面不触）。
- 载荷一笔 74d17f1（7 files +1566/-6）＝split_rules ditout_fingerprint 纯函数五族行＋gateway 九腿分立实例（_DITOUT_LOCK/原子写/四界回收/前置拒存/facade_dfp_）＋ab/tsplit 各两分叉（命中 A/D 整段零提交＋搬运段扣押腿零新注入号）＋declaration 两节＋termdom 148→198（G-D6 零触 40 枚 _body3 恒等）＋parity P1 四钉滚更。
- blob 四对＝ca941e8b→6a297574／f7b03ea4→adf1c61f／34716728→686cfd18／8f2a7347→98a243f6（LF 态）。
- 链账＝establish a65a4d8d→1→2 137ffb58→3 6bfafe1c→4 fd9d336d→5 0771e1d3（回流＝完成）→6 b50844af→完结 4df35a73＝租约 f00060e3 零冲突零豁免；机械闸两度活体直证（seq218 QA审计签缺席拒＝节点4 先行律；seq220 签名面值案型）。
- 验收三窗＝节点4 b3a984da 十二格全绿红0黄0观察4（G-D2 主判点 legs==[B]＋桩归零＋保温件名 9002 字面等）／节点5 d130eab8 两枚合一（七册双解释器恒等＋三载体三根三锁三前缀互零碰＋ditout 不落仓）／节点6 3da30eb4 无保留（出厂灰度零流量白纸）。
- 产品签链＝ad49439c＋0e0aee32＋节点5 b58feabe 无条件＝三载体体系收口（cond/reflatent/ditout 三载体桥面即候 17 枚 img 面）。
- O-1 parity 册头过渡值文案随收口笔滚正（795897de→a300e05f 作废注）；O-2 环境差/O-3 沿口径/O-4 nul 清洁窗；§2.4 规格件载体三注记滚动修票义务转登规格件维护窗。
- 纪律案型入册＝席位并发冲突自查拦下（主理误判中断开双实例＝n4b 守则停手上报＝C 案裁退＝零产出收线）＋走账签名面值须照 SIGNSETS 逐字。

### 2.65 TK-DEF-VISQUERY-20261219-1：查询面终态可见性缺口＝败臂具名终态行＋未知 id 具名空态（缺陷票·P2·EXT-DISPATCH-STALL 认盘兑现）（2026-12-19 · 缺陷票·定级 P2（§18⑩ 用户三裁 J-3 确认）· 工程席 · 零 bump 沿插件时代册 · 零开关零闸位＝换码入场日新语义即全量 · 换码上线独立票闸在册未换码）

- 认盘兑现链三环＝A 工单 cf75b6a4→勘查 c9d75f9f→回单 970de755 §四①→本票承接＝「败臂 close 在册而查询面无具名终态行＋未知 id 空 dict 无具名臂」缺陷闭合。
- 三裁两修裁＝J-1 乙案（已 close 出具名终态 close 键 outcome/arm/error 超集律）／J-2 甲案（unknown_prompt_id 具名空态＝HTTP 仍 200 零 v6）／J-3 P2；修票① b 案（读侧纯函数 _named_close_stub＝_lane_worker 整钉 19ffb017 一行不触）／修票② c 案（闭集两枚＝legs 单字段派生律＝禁读异常文本零触）。
- 载荷一笔 f96f7a2＝termdom 198→221（V 系 23 枚＋钉族 14 枚含 async-aware 四枚）＋parity P1 滚钉（comfy_gateway adf1c61f→c8409144／termdom→e0695a22／parity→4e792188）。
- 链账＝establish bd2bf8a0→2 065403e5→3 b89fe43f→4 4594c6e8→5 ad57623c→6 bb06e3dc→完结 d7970be7＝P2 severity-confirmed 三笔随挂＝全链首呈即过零拒笔；租约 6b25e6da（DITOUT 收口行补登解锁＝两源判定三度直证）。
- 验收三窗＝节点4 b06a169d 十二格全绿缺陷0（G-V1 真装载腿探针 16/16×2＋旧册 198/0 零回改）／节点5 a37db4c0 两枚／节点6 5f54c3f9 无保留；八册双解释器恒等（221/0·55/0·23/0·94/94·46/0·17/17·22/0·18/18）。
- 生效面白纸＝8080（pid45900 生 12-18 20:38）现载旧码＝新语义未生效不外推；入场后三组在册 pid 具名终态现网点名＝归换码窗观察臂；换码一次三笔同入场（CACHEON/DITOUT/VISQUERY）观察臂同窗可采。
- 随登义务＝API-DOC v5 §2.3 文面勘注转登归文档刷新窗（v6 勘注＝不改 v5 本体）；set_path 防御另案／JOBS 无界增长观察另登。

### 2.66 TK-OPS-SEATLIVE-20261219-1：实例 console 册补装＝三引擎 bat 装载 stdio tee 腿（维护票·微档·EXT-DISPATCH-STALL 观测缺口②承接＝A 侧 1101 败因终判复线前提）（2026-12-19 · 零 bump 沿插件时代册 · 安装即全量对新生效进程＝册滚新随下次自然重拉·用户亲裁 · 禁重启硬门两面直证）

- 断代翻案＝console 册断代非事故＝D-20261215-WINCONSOLE「已知代价」兑现面（bat 摘重定向系用户 12-15 直令＝三册 mtime 停摘尾前旧进程位＝字节实锤）＝避免误修正例。
- 三裁＝J-1 册名沿旧名续写／J-2 生效窗用户亲裁「随自然重拉」（不主动开运维窗）／J-3 纯回加重定向不采（回撤直令＝废案备查）。
- 载荷一笔 27bbf23＝gateway/stdio_tee.py（窗＋册双面 UTF-8＝argv 闭集零注入＝stdlib 两 import 零耦合）＋selftest_stdio_tee T1~T7＋仓外三 bat 恰两插（例外通道四道程序沿 WINCONSOLE 先例＝备份三枚入册 archive/config-bak/*.pre-SEATLIVE）。
- sha1 六值＝6073c262→4d693f3d／c13121e1→ad5909e8／bbcac421→b68d0e53＝pre 钉备份恒等＝回退构造性可复现零重启依赖。
- 链账＝establish 238a7368→2 6e30d132→3 427726ad→4 e687e4a4→5 41293bdd→6 7860dac2→完结 e617151f＝微档三签链；租约 56b45811 零冲突。
- 验收＝节点4 6739f03b 八格全 PASS 缺陷0（四 pid 恒等禁重启直证＋amend 链 tree 对拍零代码差异合规核认）／节点6 de42c965 无保留（生效面两态分明现载旧态不外推）。
- 收口后观察臂＝三册 mtime 滚新随下次自然重拉采＝换码窗一次入场四观察臂（缓存首周／ditout 命中／VISQUERY 具名终态／console 册滚新）；A 侧复线只对新发白纸。
- 案型随登＝工程席 here-string 案型二度（amend 链核认合规＝下票任务单前置重申 Git Bash 正文规矩）。
### 2.67 TK-OPS-DITOUTON-20261219-1：载体三 ditout_cache 开闸＝declaration 换值随滚（2026-12-19 · 维护票·微档 · 开闸对现网零现效＝换码后新码读现值即就位 · 禁重启硬门过关）
- 开闸＝declaration ditout_cache.value false→true 恰一行（cap 节零动＝cap=0 自动派生态随票核坐实＝ditout_effective_cap 派生 max(0,min(盘可用−4GiB,8GiB))＋64 枚条目界独立常量＝不预调不呈拍）。
- LF blob 98a243f6→da5f2bab＝票面构造性预测恰中（raw CRLF 030893a8 双态并收）＝链上/工作树/parity P1 三方恒等两窗独立现算。
- termdom 198→223＝GD-c0/c1/c2 三格改判开闸态（格名不改）＋flip-back 两枚（GD-c2 ab-path＋GD5 tsplit-path＝点名臂 48→49）＋t14/t18 单点回切隔离＝只增不减律 rec 级隔离坐实。
- 链账＝establish 6dd50c1c→2 2d5ae55d→3 2a6a5e8a→4 b5b5fefd→5 ecf6c18e→6 c17ef7f4→完结 77fdb327＝微档三签链；租约 54dfcf18 零冲突（会签 architect:3ca5a4d0）。
- 验收＝节点4 51b63186 十二格全 PASS 红0黄0（两解释器恒等 223/0・55/0 P0恰16・23/0＋pid 四值恒等禁重启过关）／节点6 b57afa13 无保留（回退构造性模拟回 98a243f6 直证）。
- 生效面＝开闸对现网零现效两窗直证（pid 45900 装载早于 74d17f1＋grep 32665b8 零命中）＝开闸与换码序无关两立兑现＝换码窗累积五笔冻结主干（CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON）一次入场。
- 案型随登＝工程席 UI 中断续建承接沿 VISQUERY 形制（eng-ditouton 半制成件＝declaration 完工件＋termdom 部分件→eng-ditouton-b 补齐 GD5 flip-back＋P1 滚钉＝回执承接明细如实登载）；establish/1→2 两 reject 形制案型入收口登记 §一。
### 2.68 TK-OPS-SENTCHECK-20261218-1：呈拍前置预检闸 sentcheck.py 补装＝形制债清偿（2026-12-19 · 维护票·微档 · 直跑面生效＝run-gates 挂载臂候包侧路由表规范件在场复验＝禁「机械全覆盖」话术 · EFFECTIVE 2026-12-19 存量豁免沿 T1）
- 载荷一笔 4d22fdd＝闸体 sentcheck.py 765 行（五臂×两路入域档位＝路一 BLOCK 集 B/C号段/D/E＋A/C关键词级 NOTE 过渡＋路二 NOTE-only＋两路取更严）＋三运行态（缺省扫描/--target/--selftest 38 格）＋lexicon 数据件（四词闭集判词/台账/条款/裁决＝上游点标节两径不可现读改采直证＋白名单空集白纸行）。
- 链账＝establish 7daacf21→2 879d65d0→3 d83dae9e→4 b696e297→5 5039504d→6 7f8b1970→完结 fbceb665＝微档三签链；租约 437247de 零冲突；用户两裁＝J-1 四词基准＋J-2 空集（AskUserQuestion 落账）。
- 验收＝节点4 76023c32 九格全 PASS 红0黄0（selftest 38/38×两解释器恒等＋缺省扫描 20 全豁免 BLOCK=0＋G-S4 三夹具 QA 独立自造正反格）／节点6 a0a85cb6 无保留（档位自限无隐藏升档腿＋回退即净）。
- 案型随登＝施工三席接力（席一零落盘→席二 lexicon 完工件→席三闸体收尾＝完工件字节级承接链上恒等）＝今日最长接力票；宿主删除保护 50/turn 拦夹具清理＝分窗分笔 ≤31 形制入册；run-gates 需路由表规范件（60-gates.md 两径）＝包侧前置缺件面值如实登载不硬造。
- 义务面滚正＝自本收口起呈拍族面投递前携预检读数行入链＝「闸件缺装不适用申明」形制债清偿；docs STRUCTURE 誊录＋词表对勘归收口窗 docs 腿候办。
### 2.69 TK-OPS-REFPARSE-CONDCACHE-1：载体一具名键族改判＝真实 API upload 形制假阴闭合＋出口②并案（2026-12-19 · 维护票·微档 · 票型现裁＝按设计在场非缺陷 · 码面生效候换码窗第六笔禁现效外推）
- 载荷一笔 b9c49d9＝split_rules 具名键族改判（J-1 乙案＝复用 CONDCACHE_FILE_REF_CLASSES 现值作键名指针＝定义行零动零死名册）＋出口②新落点臂（用户裁 J-2 并案＝DOC-CONDCACHE-1 并入＝申报-实现自洽化）＋cond_fingerprint 钉 d4d4b9cb→d7be1615（G-L6/G-D6 双点名旧→新对注）＋termdom 223→225（GL-d2 翻正＋GL-d3/d4 新建）＋parity P1 6a297574→2235a0ee。
- 链账＝establish d85202a1→2 5b7e37be→3 861d95b8→4 91695c95→5 7fd8052d→6 bba94878→完结 72b0b143＝微档三签链；租约 5d54fa14 零冲突；用户两裁＝J-1 乙案＋J-2 并案（AskUserQuestion 落账）。
- 验收＝节点4 c49c2ff2 九格全 PASS 红0黄0（QA 独立探针差分直证＝upload 形旧 None→新 70d73e9c＝O-2 闭合／具名键非 str 旧有值→新 None＝O-1 闭合＋G-R2 28 枚重放四桶 5/18/4/1 恒等＋eb9af024 漂移枚 mtime 早于 CONDENSEG 收口＝非本票引入升格）／节点6 ddf52a0d 无保留（回退现算可取可算＋pid StartTime 三窗恒等＝两侧现网字节级不变）。
- 案型闭合＝O-2（CONDCACHE :53 候名）＋DOC-CONDCACHE-1（O-1 出口②申报未实现 :196 无落臂坐实）双销名＝本登记 §四落字；现网在场态勘正＝载体一/二已在活体（8080 起跑晚于入场笔）＝改判属码面＝换码窗冻结主干第六笔（CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE）。
- 义务面随登＝本票链全程携 sentcheck 预检读数行（exit 0/BLOCK 0/NOTE 9）＝2.68 滚正义务兑现直证；data-defs §9.2 语义注候修＝另笔路由入候办。

### 2.70 TK-FEAT-P5GATE-20261219-1：Pro5000 同卡对门面互斥闸＝派发侧取工前顺延闸实装（2026-12-19 · 功能票·标准档 · 码面生效候换码窗第七笔禁现效外推）
- 载荷三件 86b0a04＝comfy_gateway c8409144→c541d2da（五具名新码段＋_lane_worker popleft 前置判定＝不pop顺延队头零扰动＋aux 对称挂卸记四点）＋declaration 附挂节 samecard_gate 出厂false（da5f2bab→447421e4）＋check_shape 随扩（686cfd18→58c4029a）＝新册 selftest_p5gate_samecard 24格＋termdom/parity 钉族随修滚值（_lane_worker 7476f929）＝split_rules 2235a0ee 零滚。
- 走账＝establish 46040c89→2 ba466bfa→3 cae09f1b→4 86b43f9b→5 7b9b47f8→6 af0460ff→完结 80a042fe＝租约 410953a1（countersign architect:a98c620d）＝候裁四甲一承解（落裁性质注记＝按建议推进授权案型入册＝呈拍失守自纠 DECISIONS CLOSE-ADJ）。
- 验收＝节点4 fbb3f152 红0黄0缺陷0（QA自写band_runner三带×13 BAND_DIFF=PASS＋OFF带=ANCHOR全等逐字节现路＋pid四值StartTime多窗恒等禁重启过关）＝节点6 full-rollout 45d35fee 无保留签（出厂关闸态按声明判据口径沿DITOUT案型）。
- 换码窗冻结名册滚更承值＝七笔在册（六笔＋P5GATE载荷86b0a04）＝观察臂随登（defer读数归换码窗＋drift野键fail-open登记级）＝候名P5GATE-O1（热翻残留挂记卸记无条件化薄修）入候办＝清洁窗扩目pid13916＋.scratch两留档。
### 2.71 TK-OPS-SETPATH-DEF-20261219-1：registry 注入缺键具名归因＝build_graph 消费侧归因腿补齐（2026-12-19 · 维护票·微档 · 无开关随码 · 生效候换码窗第八笔）
- 载荷 6dd1efb＝registry_face af8931ba→9ec63256（消费侧具名归因行＝host registry.py:917-918 对位腿补齐＝W-1 照登兑现＋_INJECT_REJECT_STAMP (path,key) print-once）＋registry_consume 46→52 R2h 六格＋parity P1 滚钉＝set_path/get_path 本体零改（QA 段哈希恒等 ab03d0560ff4＋diff 恰三 hunk 全落注入循环邻域）。
- 走账＝establish 7caf7161→2 3e81d394→3 1304f214→4 2ee1d10b→5 6f7e2287→6 38104923→完结 9a9b4b1b＝租约 a7606606（countersign architect:f951ef02）＝微档三签链＋两直通。
- 验收＝节点4 2c99369b 红0黄0（QA自写夹具缺键两型恰两行具名归因＋G-5 键控粒度直证＋pid四值三窗恒等禁重启过关）＝节点6 full-rollout 62668f4b 无保留签＝回退 revert af8931ba 可取可算直证。
- 换码窗冻结名册滚更承值＝八笔在册（七笔＋SETPATHDEF载荷6dd1efb）＝缘起对账＝EXT-DISPATCH-STALL A侧认盘候排＋VISQUERY另案白纸＝归因回读随SEATLIVE console册重拉观察随登。### 2.72 TK-OPS-P5GATE-O1-20261219-1：aux 卸记无条件化＝O-1 销案薄修（2026-12-19 · 维护票·微档 · 无开关随码 · 生效候换码窗第九笔）

- 载荷：comfy_gateway.py c541d2da→b8b8f753（_aux_gate_release 开关守卫两行摘除＝卸记无条件化＋docstring随修登）；p5gate册 52db71bc→6bab9e63（P-8a热翻窗卸记直证24→25＝先验红在册）；parity册 2aae3fa2→19c2d13e（P1滚钉）；段哈希四锚零改逐枚HIT＝mark/switch/conflict/note 本体字节零动。
- 走账：establish 1f8e55c3→2 bc04b734→3 0bee81e4→4 3bc95be0→5 f8556c58→6 866c5e8f→完结 a5563d55；租约 79225a28（countersign architect:7a1b4e3e）；微档三签链沿 SETPATHDEF 案型。
- 验收：节点4 f43a4071 红0黄0观察1（先验红QA独立复现＝自搭改前码包副本24/1红格恰P-8a）；节点6 full-rollout bbba2f98 无保留签；回退 revert c541d2da 可取可算直证。
- 换码冻结名册滚更承值＝九笔在册（第八笔SETPATHDEF 6dd1efb＋第九笔P5GATE-O1 ec49dd2）；缘起＝P5GATE节点4 O-1候名当窗销案。
### 2.73 TK-OPS-SAMEGATE-ON-20261219-1：samecard_gate 开闸＝现效面热读换值（2026-12-19 · 维护票·微档 · 现效非候换码）

- 载荷：plugin_declaration.json 447421e4→d3ef951c（:134 value false→true 恰一行＝开闸唯一行为面）；p5gate册 6bab9e63→da72509c（P-S6改判真件true·L2裁定注）；parity册 19c2d13e→9ba66a4c（P1滚钉）。零码载荷＝不入换码冻结名册（名册沿九笔不动）。
- 走账：establish f8d56371→2 82f4a771→3 62a6b5fb→4 1cd547f5→5 3aca9972（判词补登追签＝程序偏差债注）→6 5a19a898→完结 a92d4d87；租约 3258bea4（countersign architect:1543604d）。
- 验收：节点4 80a400af 红0黄0（QA真件驱动夹具独立复现12/0＝defer判定→现成账一行→恢复臂）；节点6 2cbb9e31 无保留（回退现效5/0＝生效链时间序闭合）；现效＝mtime热读17:04:14起＝回退对等现效；defer观察臂现窗零读数属预期（Pro5000无D段宿主）。
- 裁定入账＝DECISIONS SAMEGATE-ADJ（开闸L2直拍＋LLM×D段安置级共存禁三字段＋语义纠偏两枚）＝另票候排。

### 2.74 TK-FEAT-LLMCOCAP-20261219-1：LLM×D 段宿主同卡互斥＝看护侧拉起腿硬禁闸实装（2026-12-19 · 功能票·标准链 · 随码无开关 J-1甲 · 生效候换码窗第十笔）
- watchdog f1c67ed4→fa045df3（纯插入233行＝LLM_PROCESS_FAMILIES＋split_profile_face＋llm_resident_on＋card_exclusion_block＋guard_cycle拉起块前置拍rev-2补钉family llm直跳＝120s节流归因落现成LOG_PATH）＋selftest_watchdog 2ee67ed0→0f44fca2（F系25格＋C-1真身三态格）＝先验红70P/25F→转绿95P/0F＋F-3点名臂16/16恒等＝节点4判词通过零退回＝链次66136656→96d8da64→b7f7ab27→383444db→f78a14af→6c527ee0→33cb026d＝租约91e15469（countersign architect:0da6d432）＝冻结名册滚更十笔在册候装载＝现网未装载直证（七枚pid早于载荷笔）＝只落盘不现效＝换码归四段部署L2专属另腿＝残余三枚登记级（反向腿／名单外／已在场不处置）。

### 2.75 TK-OPS-QRYLEDGER-20261219-1：查询族路由记账降档＝打标过滤案实装（2026-12-19 · 维护票·微档 · 无开关随码 · 生效候换码窗第十一笔）
- collector_proxy 4a90f178→102085a9（_gate_account打标qf:1单点＋_qry_roster_hit新腿＋名册九枚具名冻结集＝非命中行零加键差集恰{qf}＋kind零动）＋daily_report 16834087→293a0075（events单列计数两态直证）＋switch_proxy 75787a39→fa0cb31c（J-2静默窗qf跳过谓词对位）＋selftest_qryledger新钉819b70ec＝先验红6/15→转绿15/15双解释器＋邻面十三册全绿＝对账口径定版＝账单面＝qf缺位行＝WebUI审计面保持全量零随修直证＝链次34bbbcf1→8f67d8d2→b179c235→fcd41b4a→05ed7dd0→25545148→798318aa＝租约ac451918（countersign architect:d4b02bf3）＝冻结名册滚更十一笔在册＝未装载双证＝A侧零改动白纸＝装载后另笔知会对账口径。

### 2.76 TK-OPS-TASKERR-20261220-1：task-errors 败因簿册＝收口↔败因断环补接＋monitor 台账面 qf 显示腿（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候换码窗第十二笔）
- 缘起＝用户「四类日志是否分开记录」问询→双席意见书（架构席五裁＝按类型四分否决／qf 不拆册／补册成立＝独立册＋pid 自然键／保留策略声明面值入形制／内核侧不加错误册＋QA 席对账链四环断两环判定＋T-4/T-6 两条不签红线）。
- comfy_gateway b8b8f753→65aa0224（写手族 `_task_errors_write` 日分片 task-errors-<day>.jsonl＝形制逐字沿 _task_metering_write＝锁＋append a＋fail-open＋返回 rec＋消毒纯函数 `_task_error_sanitize`（://→[host]＋sk-/敏感键名九枚→[redacted]＋禁裸换行＋≤512 尾标 [truncated]）＋臂A `_task_error_close_row`（lane except 收口位）＋臂B `_task_error_frame_row`（WS execution_error 帧臂）＝行键闭集{ts,prompt_id,arm,error_class,error_head,fp,leg}＋arm 沿既有闭集不自造＋互斥闭集＝not_in_registry 类拒因留 profile_events 不入本册）＋selftest_taskerr 新钉 6459384c（605行）＝先验红2/15→转绿18/0＋邻面十册全绿＋F-4/F-6 红线实体 fixture 非空转＝QA 判词通过（节点4独立复验八项全绿）＝随修钉滚更 parity P1 b8b8f753→65aa0224（55/0）＋termdom G-V4 _lane_worker 7476f929→e9e54acd（225/0）＝链次39f70d70→e8685fc4→8c405559→fbd3193e→a9a39820→f985c7b6→786e0184＝租约729dccc3（countersign architect:87a14527）＝只落盘不现效＝臂B 端到端候换码窗装载即效。
- 随笔显示腿 dd627a2（monitor qf 行默认隐＋「含查询族」切回按钮＋徽标 status 字段错位修复＝401→拒/4xx→错误）＝QRYLEDGER 定版口径显示面兑现＝静态件逐请求盘读＝刷新即效零换码窗。
- 观察项四条沿册：消毒律覆盖边界（连写 token= 非 sk- 族＝候卫生薄票）／console print 带原文＝裁定段⑥白纸边界／meter_exit 清理腿旧案型／门面三册无日分片既存债（零迁移沿史面零迁律）。

### 2.77 TK-OPS-EXPWIDE-20261220-1：/comfy/status 外露臂开满＋ports[] 行补 engine 后端键（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候换码窗第十三笔；申报面热读臂即效）
- 缘起＝用户 L2 裁定「端口语义三分」（门面口＝连接目标／label＝路由类型判据／内部口＝对表身份键非连接入口）＝A 侧实例身份对表诉求兑现腿＝对外承诺 EXT-REPLY-20261220-PORTSEM-IDENTITY-v1（#6 帖 7880369555）§三-1 在册。
- plugin_declaration.json d3ef951c→a7159f80（norm＝raw CRLF 69e92ee0 随注＝:110 恰一行 expose 开满 ["comfy-A","comfy-B","comfy-V6"]＝按名不按端口律零触）＋comfy_gateway.py 65aa0224→e22e590f（h_gateway_status 外露臂 +8 行＝name_model 并行字典＋row["engine"]=guard_entries[].model 直读（缺位＝键缺位不猜）＋三行语义注记＝零其余腿动＝码面零端口字面守卫钉 HEAD==WORK 零漂移）。
- 随修钉＝termdom T3j 六键→七键恰集＋engine 对表＋新格 T3l（真件装载恰三行七键逐行对表）＋T3m（engine 缺位夹具键缺位）＋G-V4 h_gateway_status 3b8b7a48→b7fd4099＝termdom 227/0；parity P1 两枚滚钉 55/0；qryledger F-6c work 面期望滚 a7159f80（ANCHOR 历史臂零动）15/15＝先验红两形制在册（甲 224/1・乙 224/3）。
- QA 独立验收通过六测项全绿（F-1..F-6 现跑现读＋滚钉三值逐字节对表命中）＝判词 .collab/audits/完工判词-TK-OPS-EXPWIDE-20261220-1.md＝链微档走账至完结 bcde1bd2＝租约 0fba1f70（countersign architect:c860324d＝TASKERR 已完结租约显式互斥签注放行）。
- 观察项：APIDOC 随滚＝誊录债候排另笔；engine 键＝**已装载现效**（13:10 换码窗＝用户手动重启看门狗后重拉新门面 pid 62872＝/comfy/status ports[] 恰三行七键含 engine 直证＝凭据工序两册种摘 401 自证；装载窗自杀未遂事故登记＝memory 12-20＝断码窗 12 分钟根因＝带病看护体上裸窗＝开工前置三查纪律入册）。

### 2.78 TK-OPS-GWENGP-20261220-1：/gateway/status LLM 行补 engine_port 对表键（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候换码窗第十四笔）
- 缘起＝端口语义三分裁定（同 2.77）LLM 域兑现腿＝对外承诺 EXT-REPLY-20261220-PORTSEM-IDENTITY-v1（#6 帖 7880369555）§三-2 在册（label engine:"basalt" 零动＋引擎在岗口对表键）。
- collector_proxy.py 102085a9→500930b7（_gateway_status_payload 恰 +12 行＝engine_port 派生腿 rpartition 沿 :1139 先例（upstream 缺位/坏形＝键缺位不猜）＋条件写入＋白纸语义注 :1152-1153「对表身份读数非连接入口＝A 侧连接目标只有门面 listen 口」＝envelope/既有键/guard_services 零动＝超集律）。
- 随修＝gateway_status F-1 三态新格＋F-2 八键恰集新格（GS-2/GS-5 缺位夹具七键零触如实）＝22/22；consume_legs C8 哈希钉滚 500930b7/3050＝17/17；meter_exit/proxy 两枚红＝HEAD 基线同态复现＝环境层旧案坐实（safe-delete 闸＋MANIFEST LF 态）非本票产物。
- QA 独立验收通过零退回（先验红独立复现 20/22＋三 blob 逐字节对表＋stash 双窗既存债归因直证）＝判词 .collab/audits/完工判词-TK-OPS-GWENGP-20261220-1.md＝走账链完结 755ead40＝租约 437159c2（countersign architect:8e68e24d）。
- QA 瑕疵三条不阻断：①回执申报 .scratch 九枚件现场不存在＝主理 .scratch 清理早于 QA 取证（收口时序债＝登记入册）；②consume_legs C4 首跑一红后全绿＝时序 flake 候观察；③两册清理腿 safe-delete＝环境层沿册。
- 装载注记＝**已装载现效**（同 2.77 换码窗＝新门面 pid 62872＝/gateway/status 八键含 engine_port:8787 免 key 直证）＝装载窗自杀未遂事故同笔登记（memory 12-20＝看护链开工前置三查纪律＝TK-OPS-SAFELOAD 候裁）。

### 2.79 TK-UNIGW-GWFACADE-20261220-1：/gateway/status 门面状态面聚合化 v1（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候换码窗第十五笔）
- 缘起＝用户三连裁定（13:33 唯一对外面＋含各端口状态／15:23 expose 收敛只留上游消费入口＋逐实例 GPU 完整信息／17:43 两类后端语义定版＝网关只认 llm/mmd 各自框架·模型·并发容量·在途占用＝插件充当 MMD 后端角色自报＝1101/2001/3001/1001 与多实例整合＝插件内部数据面零入网关层＝全机占卡普查裁否＝边界混淆）。裁定件＝ADR-GWFACADE（§一-§七＋增补 §八-§十二）。
- 载荷三块＝①collector_proxy.py 500930b7→2a6b55e5（+351/−26）：envelope 滚 `unified-status/v1`＝顶层 domain/ports[] 退场不留双形换代 domains[]（逐在岗域嵌段＝按 gate_registry 门表枚举＋按申报 observability source_face 进程内 handle_request 透传＝内核零第二本账零生成域词表零端口字面）＋逐域 fail-soft（error 三值闭集 gate_unregistered/handler_timeout/payload_invalid）＋key 闸同刀（/gateway/status 退 _AUTH_ALLOW 入 _PROBE_ALLOW_ROUTES＝GET-only/IP 白名单/fail-closed＝免 key 超露零过夜窗）＋llm 行 gpu 腿（复用 _engine_live_snapshot /metrics body 扩解析 hardware 段零新增 GET＋2.0s TTL）；②plugin_declaration.json :110 expose ["comfy-A","comfy-B","comfy-V6"]→["comfy-A"] 恰一行（norm 恰回 SAMEGATE-ON 历史值 63f9c02＝**2.77 EXPWIDE 开满登记随滚作废**＝主理对「主生成段实例」原话过度扩装勘正）；③comfy_gateway.py e22e590f→2ee272ef（+89/−0）：per-host /system_stats TTL 2.0s 无锁缓存＋comfy 外露行挂 gpu 对象（name/vram_total_gb round(bytes/2^30,1)/vram_free_gb 源缺键缺位）。
- 随修钉八册＋新格＝gateway_status 35/35（GS-1 v1 四键恰等／GS-2 九键换址恒等／F-4 三态夹具／GW2 臂A臂B vport 零出现机判／GW3 gpu 三臂／F-6 key 闸矩阵＋placement 钉）／termdom 230/0（T3l 收敛单行＋G-V4→a560343c）／parity 55/0／qryledger 15/15／consume_legs 17/17（C8 滚钉）／meter_exit G6 换址／proxy 97/98（唯红③-7＝MANIFEST LF 环境层旧案 stash 双窗坐实）／GW4 TTL 零重探打桩＋GW5 monitor 零伤；邻跑 taskerr/p5gate/registry_consume/switchctrl/llm_probe/facade_route_arm 全绿。
- QA 独立验收通过零退回（判词 .collab/audits/完工判词-TK-UNIGW-GWFACADE-20261220-1.md＝十一判据全绿含边界硬判＝gpu 挂键位恰两枚零普查第三点位＋聚合腿端口字面零命中＋dit_ports D 过滤臂在位；三 blob 独立现算恒等；两枚非绿 stash 双窗既存债坐实）＝走账链完结 c0d944a9＝租约 a15c23b6（countersign architect:7281c497 互斥签注照登）。
- 遗留＝APIDOC v1 面值重写＝刀二随滚另笔；§十二 甲/乙开放项＝乙已裁否入 memory、甲（T/V 计数行退场）沿册候裁。
- 装载注记＝**已装载现效**（第十七笔＝开工前三查过＝锁口/心跳/门面在位直证→停 62872→看门狗 17:57:30 自愈重拉 pid 64456 一拉即起＝绳健窗净）
- 同窗观察债登记＝用户 18:10 质疑「取回逻辑是否多处不一致」→现读坐实枚举分叉族：①V 段收腿硬编 .mp4（单链设计内）②注册收集臂 :1927 七枚扩展名闭集缺 .flac＝ACE 实产 flac 永不被枚举入 outputs 坐标＝类型特判违「产物体同套逻辑」律＝立 ADR 候裁（EXTENUM 族→2.81 落地）。＋配供键落定（plugin_agg_key_file 绝对路径指认运维供件＝fp 86bb2283 种插件册＝命中携行＝诚实取数腿在岗）＋生产现读直证＝v1 四键封套＋llm 行九键（engine:basalt/engine_port:8787/gpu:PRO 5000 72GB 自报）＋comfy 域两节（status-unified ports[] 恰一行 comfy-A/1101/D/gpu:RTX 现测含 free）＋文本级机判 1101 在/2001、3001 零出现＋免 key 非白名单源 401 具形直证（本机回环＝闸收＝白名单外 fail-closed）＋NAS 侧白名单 IP 平价＝册面值在册候其首拉对表＋探针凭据阅后即焚 401 自证。NAS 知会帖已投＝#6 `7884608327`（v1 样例＋四处改点＋过渡窗问询）。

### 2.80 TK-OPS-VIEWSTAT-20261220-1：/comfy/view h_view 补 status verbatim 透传（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候合窗换码第十八笔）
- 缘起＝A 侧 #3 线程 Q5 白纸承诺兑现（回执在册「一行级微改候开票」曾被戳破漏排→即立票）＋现读坐实回归缺陷＝h_view 建 `web.Response(body, content_type)` 未带 `status=r.status`＝上游 404/403 被伪装 200 空体出门（迁移期回归＝h_upload :4567 同款姿势在册对照）。
- 载荷＝comfy_gateway.py 2ee272ef→487334dc（+6/−1）＝恰补 `status=r.status` 一枚＋rev 注五行＝行为面一行级；content_type 回退 "image/png" 腿沿现码零触（伪装面收窄未绝＝候二次清算另票观察③沿册）。
- 新钉册＝`tests/selftest_extenum…` 不误伤，本票新册 `tests/selftest_viewstat_passthru.py`（11 格三态夹具＝200+body／404+0B／403+富体逐字节恒等）＝先验红 9/2（V1b/V1c 恰 404→200 伪装两格）转 11/0。
- QA 独立验收通过零退回（判词 .collab/audits/完工判词-TK-OPS-VIEWSTAT-20261220-1.md＝先验红独立复现＋blob 独立现算恒等＋邻面四册全绿＋写域恰三枚零越界；F-2 生产 404 现效＝候装载项归主理）＝走账链完结 2e4a0930。
- 装载注记＝**已装载现效**（第十八笔＝2026-12-20 三腿合窗换码 19:55 窗＝三查过（锁口 pid 64456＋看门狗心跳 19:51:49 在场＋重拉链当日十七笔试演沿册）→停 64456→看门狗 20 秒自愈一拉即起 pid 2064＝零断服超设计窗；装载直证＝缺文件探针带键现读 **404**（404 伪装 200 退场翻绿）＋真坐标 audio/ComfyUI_00022.mp3 **200＋7,615,501B＋audio/mpeg**＋两册探针 key 阅后即焚 401 自证）。

### 2.81 TK-OPS-EXTENUM-20261220-1：产出物透传律落地·枚举腿整机退场（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候合窗换码第十九笔）
- 缘起＝用户两裁（18:10「对于后端来说，所有产出物无论什么类型都是同一套逻辑」＋18:17「产出什么就是什么，为什么要枚举」）＝**产出物透传律**：网关对宿主产出一律零类型特判零扩展名闭集，宿主报什么坐标转什么坐标。裁定件＝ADR-EXTENUM（G-F1..F7）。问责链＝七枚 ext 闭集缺 .flac＝独立期原始设计错＋12-14 MMDINT 逐字迁移带病入册（git -S 追溯定谳＝流程根因＝历次验收只验行为等价无原则审查）。
- 载荷五写段（comfy_gateway.py 487334dc→397151ef，+38/−82）＝①`_ab_face` 重写一行直取＝终段宿主 entry outputs 整包 verbatim；②V 段收腿换构造锚点 `H3_SAVE_VIDEO_NODE="92"`（build_b keep 集构造事实同源 CACHE_NODE=9001＝合法最小选择器判据＝选择输入只从网关构造面取）＋对外报 vface 整包＋重打包/subfolder 改写腿退场＋缺位文案中性化；③`_pick_output` 整机删除不留双形（abspath 合成键随退场＝网关不再合成宿主没报的对象）；④`_newest` 零消费者清算退场；⑤rev 注落律源面值。
- 新钉册＝`tests/selftest_extenum_passthru.py` 32 格（.flac/.webm/.qqq 深恒等整包对拍＋文本级枚举族字面恰零命中机判＋超集律键面三层不变）＝先验红 13/18（设计内十七枚逐格名＋夹具侧误断一枚 F6b 开工窗自纠）转 32/0。
- 随修钉＝parity P1 滚 397151ef／termdom `_run_h3_three_leg` 四钉收敛 911208213e7e＋G-K6 区段钉 dd7decc3；邻跑 registry_consume 52/0 等全绿。
- QA 独立验收通过零退回（判词 .collab/audits/完工判词-TK-OPS-EXTENUM-20261220-1.md＝硬判八面全绿＝七枚 ext 元组/`_pick_output`/`_newest`/92-videos/abspath/no video 生产码面恰零命中＋逐枚扩展名字面全零＋构造键在位；blob 链独立恒等；先验红独立复现 15/17 逐格名对位；十二邻册全绿）＝走账链完结 f3e4caa7（4→5 双签 93a97cbf／6→完结 full-rollout 单签）。
- QA 瑕疵随勘＝新册 docstring 先验红口径「十枚」与回执实数 17 枚不符＝收口窗已勘正为回执对表口径（十七枚＋夹具侧误断一枚）。
- 兼容＝超集律零滚版＝键面三层不变＋值集只增不减；abspath 登记「从未入对外契约口径」。
- 装载注记＝**已装载现效**（第十八笔同窗＝G-F7 补直证＝宿主 output 树 flac 四十二枚在场现读＋history 面坐标整包回面采样（当窗十二格无 flac 样本＝落盘侧在场直证＋真坐标 view 回面 200 直证）；#6 超集增量知会＝预告帖 7885827727＋装载通告 7886262272 已落）。

### 2.82 TK-OPS-WSEQUIV-20261220-1：WS 透传等价律落地·投影面整机退场（2026-12-20 · 维护票·微档 · 无开关随码 · 生效候合窗换码第二十笔）
- 缘起＝用户（作者）裁定 18:46（翻案定版）：「分段插件聚合内部分段 WS 为对上游统一 WS＝上游体验与直投 ComfyUI 的 WS 完全一致，有任何一点儿交互消息不同＝不合格；然后才是按 task_id/指纹做任务路由、分段任务聚合」＝**WS 透传等价律**；**推翻 J-18 甲旧裁**（2026-11-25 零 node 键/带重投影/段明细丢弃＝当时认可过、作者明确翻案＝白纸入册不留双形）。裁定件＝ADR-WSEQUIV（blob b9840f5b）。
- 载荷五段（comfy_gateway.py 397151ef→09da4409）＝①`_bridge_event` 重写＝退化为转发器（SEG_JOBS 查键不在册零前转→TASKERR 臂B 先入册→抑制闭集恰五枚 {status, execution_start, execution_success, executing(node=null), 段级 execution_error}→data 内 prompt_id 单键换值＝**唯一允许变换**（＝任务路由职责本体）→_send_ws 定向；集外含未知新帧型默认前转＝未来兼容臂；node 键保留/progress 逐段原生 value/max 直透/零投影零钳制零白名单丢弃）；②`_job_bands` 整机删除＋`Job.seg_bands`/`progress_last` 属性删除不留双形；③`run_passthrough` 补 `_seg_register(fpid,job,"full")`＋finally 释放对称臂（passthrough 任务 WS 现制失明＝与直投不等价＝等价律推论修复；自然键闭集扩 full＝沿 _LEG_RECOVERY 同词汇）；④`_lane_worker` 合成 execution_error 补原生键 `exception_type`＝具名 `gateway_lane_execution_error`（宿主内部键缺位不猜＝缺位恰是「无宿主节点败」事实面；start/success 两腿零改）；⑤律文注释五处滚正（文件头 /ws 行／Job 随体／k_table 注记／桥节头／docstring＋native-sample 随体注）。
- 等价语义定态＝会话边界帧归一（start/success 网关合成恰各一枚＋段级抑制＝防一上游 pid 收三对）＋图事件面零改写＋clientId 定向语义沿原生零触＋`_BRIDGE_SUB_NS` 零外泄沿册；安全边界变化登记＝段内部（9001 族/node 键/段图结构）不再对上游遮＝作者裁定背书；EXPVIZ 状态面零波及。
- 新钉册＝`tests/selftest_wsequiv_passthru.py` 26 格（W-1 帧型全集回放除 pid 逐字节恒等＋未知帧前转／W-2 回退序列零钳直证／W-3 不在册零前转／W-4 passthrough full 腿在册／W-5 合成 error 三键面＋宿主键零在场／W-6 定向三臂／W-7 文本级恰零命中＝`_job_bands`/`seg_bands`/`progress_last`/`"max": 1`）＝先验红 12/14 转 26/0。
- 随修钉＝parity P1 →09da4409／termdom G-V4 `_lane_worker` f2293d57／extenum F3a `run_passthrough` 0bc50665／VA-1 `_deliver` 选段钉 45c9de58（滚正理由＝选段含节头注释块随 E5 注释滚正＝本体行零改＝QA 独立核属实）＝一次改判一钉零二次滚。
- QA 独立验收通过零退回（判词 .collab/audits/完工判词-TK-OPS-WSEQUIV-20261220-1.md＝八判据全绿含违例猎捕＝造帧面合成 progress 字面零＋_deliver 调用点恰三＋_send_ws 无第四广播路＋注释态旧臂双形残留零；先验红独立复现 12/14 逐行 diff 恒等；payload-diff 逐字节 IDENTICAL；随修钉四枚独立现算全 HIT；十三邻册复跑全绿；"weight" 三枚命中＝eviction 监视账合法键非带残迹）＝走账链完结 cd9b4d0b（4→5 双签 9648e1a5）＝租约 1b1f475c（countersign architect:b9840f5b 互斥签注照登）。
- 遗留＝E7 API-DOC §3.2 承诺行滚正＋#6 线程装载预告帖（progress 语义换义＝A 侧可能已适配带投影单调＝**预告硬前置先于装载**）＝装载窗另笔；G5 现网 WS 录流对拍格候装载窗补直证。
- 装载注记＝**已装载现效**（第十八笔同窗＝三腿一次换码清账；G5 现网 WS 录流对拍＝**主理自跑已补录 2026-12-20 夜（DEC-HOST-ZHICAI9）＝读数两面：合成路全绿（start/success/error 各恰一枚＋status 会话边界一枚＋败路段级抑制臂B 入册）／段图事件帧现网零到达＝红**＝宿主侧 A/B 实验直证成因＝ComfyUI 宿主只向提交 client_id 同值 WS 连接发执行帧＝桥订阅 cid（facade-bridge-*）≠段提交 cid（facade-*-A/T/V）＝桥面对段帧天然失明（J-18 旧合成时代被遮蔽＝正法后裸现＝违等价律现网级＝缺陷立项候架构席）；夹具盲区如实登记＝wsequiv 喂帧入 _bridge_event 跳订阅 cid 面；E7 API-DOC §3.2 滚正＝v6 已出件随装载投知 7886262272）。
### 2.83 TK-OPS-SAFELOAD-20261220-1：装载窗安全前置自动化（三查脚本腿＋重拉连败告警腿）（2026-12-20 · 维护票·微档 · config 键＝阈值参数非特性开关）
- 缘起＝DEC-HOST-2026-12-20-ZHICAI4 直裁一＋裁面 `.collab/architect/裁面-SAFELOAD-立项-20261220.md`（三锚码面坐实＝连败无告警 guard_cycle 只反复同形 GUARD DOWN 零计数零升级／三查零脚本／事故锚＝MANIFEST 2.78 装载窗自杀未遂 12 分钟断码窗）。
- 载荷两腿＝①新脚本 `gateway/safeload_probe.py`（7e7d0326）三臂具名判行＋退出码闭集 0/2＝锁口 bind 直证（WATCHDOG_LOCK_PORT 43176 沿 lock_busy 形制）＋心跳尾读（600s 节律×2 阈）＋重拉链试演（touch relaunch-now.flag→offset 锚定 wake 行回读＝看护环活体直证＝历史 wake 永不误读＝门面在岗零扰动，零 import watchdog 自持 stdlib 沿 env_probe 先例）；②`gateway/ledger_watchdog.py`（1df4017c）guard_cycle per-service fails 计数（只在「端口下＋冷却过＋发起重拉」败枝落，CreateProcess 败与秒死同计＝两形态可分辨）＋具名 `GUARD ALARM: <name>:<port> relaunch failed <n> consecutive`（_due 120s 节流复报）＋端口见上清零重武装＋`read_fail_alarm_n` 有界热读缺省 5（config 键 `watchdog_fail_alarm_n` 沿 watchdog_*_s 族制单漏斗归因）＝健康路日志面零新行（反向不落码沿 LLMCOCAP 先例）。
- 新钉册＝`tests/selftest_safeload_probe.py`（e5716b45）G-SL1..5 十九格＝先验红 3 passed/16 failed（旧码 grep fail_n/GUARD ALARM 零命中基线直证）转 19/0；随修＝`tests/selftest_watchdog.py`（6b7c1287）F-3 名册 main 钉 ba73f27a→bb6fb719（QA 独立 ast+sha 重算恰等）。
- QA 独立验收通过零退回（fresh eyes 亲跑＝safeload_probe 19/0＋watchdog 95/0＋p5gate 25/0＋watch_guard_contract 22/0 邻册零伤；G-SL 五格全绿含 ALARM 行逐字符对票面；先验红 16 枚逐格 temp 树复现＋两枚复现树伪影如实注记归因；违例猎捕四项全清＝写域外零触＋健康路五路零触计数＋归因自洽＋探针零扰动）＝走账链完结 b1bdf3b9（4→5 双签 25a2b285）＝租约 0cef97fa（countersign architect:3cf759c0 互斥签注照登）。
- 派发纪律注＝首派未具名在册席位＝违例（DEC-HOST-ZHICAI5）＝判产无效零落盘＝重派具名 software-team-engineer 席完成本笔。
- 闸性如实登记（裁面 §七）＝三查落地＝程序性前置非机械硬闸（无机制强制未跑禁换码）＝效力居所＝票面 G 格＋本装载注记行；观察两件非阻断（O-1 计数键借秒族界 [1,300] 归因字面略费解＝沿单漏斗可接受；O-2 探针锁口 bind 瞬占与看护恰同拍启动理论竞态一窗＝装载窗前置读概率极小）。
- 装载注记＝**不须换码现效**（ledger_watchdog 改动＝下次看门狗自身重启随入＝看护环常驻进程改动归 watchdog 重启窗；safeload_probe＝按需脚本零常驻）＝下一装载窗起三查以 `python gateway/safeload_probe.py` 一条命令替代人肉三步。
### 2.84 TK-OPS-KEYSEED-20261220-1：装载窗凭据工序脚本化（种/检/焚三动作闭集）（2026-12-20 · 维护票·微档 · 零开关＝纯工具腿）
- 缘起＝DEC-HOST-ZHICAI4 直裁一凭据锚＋裁面-SAFELOAD 立项 §二-2（装载窗凭据工序零工具＝当日两窗人肉三步试错＝每窗重摸形制成本）。
- 载荷＝新工具 `gateway/keybook_tool.py`（6b3f4ebc）三动作闭集＝种（stdin/env 收裸 key→keyauth.fp_of 单源算 fp8→temp+fsync+os.replace 原子合入→stdout 只回 fp+label 零回显）／检（load_keybook 同判据预演＝脏行具名归因 key-not-8-hex-fp/label-not-nonempty-string 零键内容回显）／焚（按 label 删条目＝未知 label 具名败零扰动）；两册路径只从 config 读键（auth_key_files[0]＋plugin_agg_key_file＝QA 现读坐实真键名勘正）；硬约束全中＝裸 key 三路零落盘（stdout/stderr/册面字节级）＋源码零 sha256 字面（fp 律单源 import keyauth）＋册热读 mtime 零重启。
- 形制两制白纸（QA 验收背书）＝auth 面＝fp→label 平映射册（load_keybook 门面）／agg 面＝法定单行裸 key 供件（collector_proxy._agg_credentials readline 消费真源）＝工具分形制处理＝后续装载窗工序件引用锚。
- 新钉册＝`tests/selftest_keybook_tool.py`（473e4972）G-KS1..4 十九格（含 agg 恒等格）＝首跑 18 缺位直证转 19/0＝「无先验红族」如实登记（新面全仓零消费者）；邻册 qryledger 15/15＋keys_pull 11/0＋gateway_status 35/35 零伤（proxy 册唯红③-7＝MANIFEST encoding 环境层旧案＝本票零触直证）。
- QA fresh eyes 独立验收通过零退回（哈希三枚亲算全符＋入链面 375ec95 ls-tree 恰等＋G-KS 四格全绿含中断注入两型原子性夹具＋违例猎捕五项全零＝真册 mtime/字节三值基线恰等＋temp 冒烟独立复核 fp 三路对等）＝走账链完结 4fea8788（4→5 双签 7fd1c368）＝租约 f22ea7e0（countersign architect:3cf759c0）。
- 装载注记＝零换码现效（按需 CLI 工具）＝下一装载窗凭据工序＝`python gateway/keybook_tool.py` 种→带 key 现读→焚 一条命令链替代人肉三步。
### 2.85 TK-RULE-ZOMBIECLEAN-20261220-1：旧账僵尸笔清账与对账差归零（2026-12-20 · 流程变更·C1·规则票·全量档）
- 缘起＝seq=413 呈报差 18 目（无在册票据租约 26＋投影漂移 4＋intake 配对漂移 13）＋十枚僵尸笔（七枚停节点1＋三枚非标值注记）；裁面-ZOMBIECLEAN＝逐笔判据真源（签字不可伪造＝只认真复验补签通道）。
- 三直裁定案＝J-1 LEASEFLOW/SUBLEGSW 挂起-收口（补签即伪造＝--human-direct 面值已落）；J-2 intake 归位主通道（建桶 `.collab/intake/`＋13 枚原物按 INTK- 前缀归位＝配对漂移归零走归位非核销腿）；J-3 reconcile 补腿＝批准＋载体＝装配面落笔（①import lease-issuer.closed_ticket_ids 单源沿 D-65②配对臂消费 correction_registration③leases_closed_exempt/pair_corrected 具名读数④零自动修账零删行⑤三态夹具亲跑）。
- 七枚处置＝五枚真复验补签全链完结（CTKEYS a58c47d3＝QA 专件未落盘案型经修票勘正走 DECISIONS:846 誊录面通道／GATEACCT 28d6e75d＝引用从现势 4ee015e（9251e38 已被 69fc633 revert）／OBSFACE afdeef2a／FRAMENAN 9e9e0367＝缺陷链带 grade=P2 照登（审计席定级＝显示层卫臂缺失非失真非中断）／BATPY-1 ca1b4cc7＝微档三签档）＋两枚挂起-收口；三枚非标值笔＝correction_registration 四行只归因不覆写（裁面§三）。
- 签链面＝真复验批判词（四相符＋一不符经修票勘正通道）＋架构四票三签/产品四票两签/审计各签全部对既成事实真复验后出签＝追签先例 CONDCACHE/REFLATENT 案型；本票自身全链 1→完结 81868a79（工程师交付签＝六项相符回流件＋四臂验收格全绿）。
- 终跑读数＝diff=0／leases_closed_exempt=26（具名剔除非隐藏）／projection_drift=0／intake_pairing_drift=0＝对账差 18→0 闭合（票面 :26「diff=0 即闭合证明」声明判据兑现）。
- 遗留随登＝J-3⑤ 随码三态夹具完备面归专家包维护薄票（包面装配职权＝候呈报排产）；monitor 册 LEDGERALL S-3/S-4 红＝INTK-0008 台账族射程外登记级；派发纪律两违例已登记 ZHICAI5/6/7。

### 2.86 TK-DEF-BRIDGECID-20261220-1：WS 桥订阅 cid 与段提交 cid 双端单源对齐＋内核门 101 三头补全（2026-12-21 · 缺陷票 P1·双复核·无开关随码 · 生效＝换码窗第二十一笔·用户重启窗 03:41 实装）
- 缺陷＝桥订阅 cid `facade-bridge-<host>` 与段提交 cid `facade-<tag>-<lane>` 构造性永不同值＝宿主只向提交同值连接发执行帧＝桥面对段执行帧天然失明＝拆分任务上游 WS 只剩会话边界帧＝违 WS 透传等价律现网级（A/B 单变量直证＋两样本 124 vs 3 帧对拍账在册）。
- 刀一＝`_bridge_cid`/`_submit_cid` 具名纯函数双端单源共读（构造性同值）＋八提交点宿主名对位（DiT lane.host／aux.name／passthrough "A"＋`_URLS` 反查兜底＋缺位具名 RuntimeError 禁猜）＋旧形制整机退场不留双形＋桥节律文注释滚正（:4220-4229）。
- 刀二＝collector_proxy 内核门 101 响应补 `Connection: Upgrade` 一行（RFC6455 §4.1 三头闭集补全＝aiohttp 族严格客户端可接 /comfy/ws；浏览器/裸 socket 零扰动）。
- 随修钉＝parity P1→a0869f73／consume_legs C8→37d9dc50（3376 行）／termdom 四族→f34ba638／extenum F3a→11024315／qryledger F-3c `_gate_dispatch` 退 ZERO_TOUCH_ARMS 六臂→五臂（沿 rev-GWFACADE 先例＝退名册不废语义钉＝QA 复核合规判）。
- 夹具新册＝tests/selftest_bridgecid_gateface.py（G-B1 同值律机判／G-B2 旧字面族退场文本级／G-B3 名缺位具名拒／G-B4 零触哈希）＝先验红在册（.scratch 具名窗四件）。
- 测试＝bridgecid 11/0·wsequiv 26/0·taskerr 18/0·termdom 230/0·extenum 32/0·consume_legs 17/0·parity 55/0·qryledger 15/0＝QA 节点4 独立复跑七册相符＋R-1 taskerr 装载窗补跑闭合（18/0 恒等）。
- 现网判据 G-G5＝装载后录流 127 帧（装载前 3 帧）＝executing_with_node 27／progress_with_node 20／executed 2／cached 2／progress_state 72＝C1..C9 全绿 all_green=true（verdict postload 件＋读数证据件在册）＝**录流器夹具读取层级勘正笔如实登记（node 在 data{} 内层＝首跑四格红属夹具层非现网面＝.scratch 件待随修归清洁批）**。
- GATEWAY_VERSION 零 bump 登记（口径＝刀二＝RFC 闭集头补全非功能路由面＋查询面零扩键；QA 验收钉 37d9dc50 恒等保真＝滚针会毁验收面＝与 NEEDLE 先例区别白纸＝识别面归 MANIFEST 本节）。
- preview 二进制帧差异线沿册未闭（桥订阅腿 TEXT-only 丢弃＝候架构席裁＝R-2）。
- 走账＝1→…→4（P1 confirmed）→5（fe7efee1）→6（8ccd1f67）→完结（94ce7498）；入链 commit f855b55；派发违纪三笔登记 ZHICAI9/10/11/12（本票施工过程＝内存守卫四停点史实沿册）。

### 2.87 TK-DEF-PREVIEW-20261221-1：桥订阅腿二进制 preview 帧透传（执行窗路由＋字节孪生发面）（2026-12-21 · 缺陷票 P2 · 无开关随码 · 生效＝换码窗第二十二笔·主理自主 09:16 窗）
- 缺陷＝桥订阅腿 `msg.type != TEXT → continue` 静默丢弃宿主 preview 二进制帧（opcode 2 JPEG）＝直投面 14 枚 vs 分段面零＝违 WS 透传等价律二进制半（裁决件＝覆盖裁定四支在册＝.collab/architect/裁决-PREVIEW-二进制帧差异线-20261221.md）。
- 载荷单件三写段＝①_bridge_conn TEXT/BINARY 双分支＋连接级 cur_pid 执行窗路由（execution_start∈SEG_JOBS 置位／executing-null 收哨清除＝帧序构造性零全局表）＋BINARY 按 cur_pid→SEG_JOBS 查键原字节 verbatim 前转（窗间带/不在册零前转＝保守宁缺勿串播）②_send_ws_bytes 字节孪生（同池 WS_CLIENTS 同摘除臂＝池不 fork）③律文注释面滚正；旧丢弃臂退场不留双形。
- 新 blob 9af97f36（parity P1 钉 a0869f73→9af97f36 随登 rev-PREVIEW）；夹具新册 tests/selftest_preview_bridge.py G-P1..4（9 格）＝先验红 4 枚在册（evidence 具名件）；零触六枚哈希（_bridge_event/_send_ws/_conn_targets/_deliver/h_ws/_door_ws_bridge）双窗恒等。
- 测试＝preview_bridge 9/0＋邻册八册全绿对 BRIDGECID 完结面值恒等（QA 节点4 独立复跑相符＝验收签通过 37 判据全绿 blob 8b74f53d·O-1..5 非阻断登记）。
- 现网判据 G-G5 扩格 C10＝跑1 缓存命中不合格如实登记（13.3s/cached=2/progress=0＝宿主节点缓存＝夹具面 seed 破缓存修正）→跑2 真跑 61s＝**binary_preview_count=20 全 JPEG SOI 点验通过＋C1..C9 恒绿＋C10 绿＝all_green=true**＝等价律二进制半现网闭合（读数件＝PREVIEW-C10-装载后现网复跑读数-20261221.md）。
- 登记级＝窗置位跨线程窄窗（start 先于 _seg_register 落账＝该段 preview 零前转＝保守侧无串播面＝QA 独立读码同意登记级不入修面）。
- GATEWAY_VERSION 零 bump 口径沿 2.86 同款白纸（二进制透传＝原生帧恢复非查询面扩键）。
- 走账＝建账 ce882a92→1→2 f17bb54b→2→3 65a7c3ac→3→4 54d4d4e1→4→5 95667521→5→6 447bde14→完结 121190e5；入链 161c714（载荷）＋c0052ab（链件）；装载窗主理自主（09:16 杀 68540→看门狗自拉 46652）。




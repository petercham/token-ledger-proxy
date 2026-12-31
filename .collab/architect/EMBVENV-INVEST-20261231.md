# EMBVENV 调查 + 可行性设计：token-ledger-proxy 能否像 ComfyUI 一样构建成嵌入式虚拟环境

- 席位：架构席（embvenv-arch）· 日期：20261231
- 性质：只读调查 + 可行性设计。调查期未改任何文件、未建 venv、未装包、未启停/杀进程、未发请求、未回显任何 key/token 值（config.json 仅解析 `guard_services`/`proxy_launch`/`engine_launch` 的启动字段，敏感键未读取）。
- 仓：`C:\Work\Projects\token-ledger-proxy`，main，HEAD `078ce469f464297dfd832bb34a1f9eef79e0685d` 与 `origin/main` 同值（`git rev-parse` 现读）。
- 对照面：`C:\Work\ComfyUI-cu130`（只读）。

---

## ① 现状事实表（每条带文件路径 + 行号 / 命令输出摘要）

### 1.1 本仓当前 Python 环境

| # | 事实 | 证据 |
|---|---|---|
| F1 | `.venv` 存在，`pyvenv.cfg` 的 `home` 指向系统 Anaconda 安装目录，`include-system-site-packages = false`，`version = 3.11.5`，`executable`/`command` 均写死 `C:\ProgramData\anaconda3\python.exe`，venv 创建命令锚定本仓绝对路径 `C:\Work\Projects\token-ledger-proxy\.venv`。 | `.venv/pyvenv.cfg:1-5`（全文 5 行） |
| F2 | `.venv\Scripts\python.exe --version` = `Python 3.11.5`（Anaconda 打包，`sys.base_prefix = C:\ProgramData\anaconda3`，`sys.prefix = <仓>/.venv`，`sys.executable` 为 `.venv\Scripts\python.exe`——venv 启动器读 pyvenv.cfg 回 home）。 | Bash 现跑 `.venv\Scripts\python.exe --version` + `-c "import sys; ..."` |
| F3 | `.venv` 的 `pip list` 仅三包：`pip 23.2.1`、`psutil 7.2.2`、`setuptools 65.5.0`。`import aiohttp` / `import yaml` 均 `ModuleNotFoundError`；`import psutil` OK（7.2.2）。 | Bash 现跑 `.venv\Scripts\python.exe -m pip list` 与三个 import 探针 |
| F4 | `.venv` 已 gitignore：`.gitignore:39` `.venv/`，`git check-ignore -v .venv` 命中；`git ls-files .venv config.json` 空（均未跟踪）。`config.json` 由 `.gitignore:4` 忽略。 | `.gitignore:4,39`；Bash `git check-ignore -v` |
| F5 | 运行中的看门狗解释器是 Anaconda：`ledger_watchdog.py` 进程 `ExecutablePath = C:\ProgramData\anaconda3\python.exe`，PID 88576（`Get-CimInstance Win32_Process` 现查，仅报解释器路径与 PID）。另有一 PID 6936 的 python 进程解释器同为 Anaconda（命令行含 collector_proxy/split_gateway 匹配，未细分为哪一个脚本）。 | PowerShell `Get-CimInstance` 现查 |

### 1.2 依赖声明与缺包核查（订正任务前提两处）

| # | 事实 | 证据 |
|---|---|---|
| F6 | `requirements.txt` 全文 15 行，**唯一声明 `psutil>=5.9`**（:15），且自述主链纯标准库、psutil 缺失 fail-soft 降级。无 `pyproject.toml` / `setup.py` / `setup.cfg`（`ls` 均不存在）。 | `requirements.txt:1-15`；Bash `ls` 三文件缺失 |
| F7 | 对照 F3：`requirements.txt` 声明面**已满足**（psutil 7.2.2 ≥ 5.9）。所谓"缺 aiohttp"不是 requirements 缺位——**aiohttp 根本不在 requirements.txt 里**，它属于插件侧依赖。 | F3 + F6 对照 |
| F8 | aiohttp 的实际消费点是分段网关插件：`plugins/comfy_split/split_gateway.py:62-64`（`import aiohttp` / `from aiohttp import web` / `AppRunner, TCPSite`）。PyYAML 消费点：`plugins/comfy_split/registry_face.py:41,278,289,436`、`registry_status.py:98`、`safety_lines.py:105`、`split_gateway.py:557`（均为 `import yaml` / `yaml.safe_load`）。 | Bash `grep -rn "aiohttp\|yaml" plugins/ gateway/ monitor/ reporting/` |
| F9 | **订正：`gateway/safeload_probe.py` 不用 aiohttp。** 该文件 import 面纯标准库（`argparse, json, os, re, socket, sys, time, datetime`），自述"运维面自持 stdlib"（:24-29）。任务书"缺 aiohttp（safeload_probe.py 用到）"的归因不成立——缺位影响面是 8188 分段网关插件，不是探针。 | `gateway/safeload_probe.py:34-41` 及头注 :24-29 |
| F10 | Anaconda 环境里 aiohttp 3.8.5、PyYAML 6.0、psutil 5.9.0 俱全（Python 3.11.5）。即：当前系统能跑通，是因为启动链把 Anaconda 排在 `.venv` 之前（见 F13），而不是因为 `.venv` 自足。 | Bash `"C:\ProgramData\anaconda3\python.exe" -m pip list \| grep -i aiohttp\|yaml\|psutil` |
| F11 | `split_gateway.py`（8188 门面）的启动脚本在本仓未找到：仓内无 `start_comfy_gateway.bat`（`find -maxdepth 2` 空）；`plugin_declaration.json` 的 `guard_entries` 只列 comfy-A/B/V6 三个宿主启动 bat，`gate_target` 指向 `http://127.0.0.1:8188`（:10），但 8188 本身的拉起脚本/解释器未在本仓声明面出现。**8188 实际跑在哪个解释器下，未证**（观察项 O-1）。 | `plugins/comfy_split/plugin_declaration.json:10` + Bash `grep`/`find` |

### 1.3 解释器入口：硬编码 / 派生 / PATH 查找逐件核

| 件 | 解释器选取逻辑 | 证据 |
|---|---|---|
| `bootstrap.py` | **不建 venv、不检测 venv**。仅 `--init/--check/--selftest` 三参数；`sys.executable` 只用于 `--selftest` 拉起三套自测（:212）。"如何建/检测 venv" 的答案：**不存在此功能**——venv 靠人工 `python -m venv .venv` 一次性建（见 F1 的 `command` 行）。 | `bootstrap.py:4-9, 207-223, 226-240` |
| `start.bat` | `.venv\Scripts\python.exe`（`%~dp0` 相对）→ 不存在则 `TOKEN_LEDGER_PYTHON` → 兜底 PATH `python`。**`.venv` 优先**。 | `start.bat:5-7` |
| `start-proxy.bat` | `TOKEN_LEDGER_PYTHON` → **硬编码 `C:\ProgramData\anaconda3\python.exe`**（存在即用）→ `.venv` → PATH `python`。**Anaconda 优先于 `.venv`**，注释自认"same lineage as config proxy_launch"（:8-10）。这是 8080 能用 aiohttp 的真正原因。 | `start-proxy.bat:12-15` |
| `start-daily-report.bat` | `.venv` → `TOKEN_LEDGER_PYTHON` → PATH `python`。`.venv` 优先。 | `start-daily-report.bat:8-10` |
| `gateway/watchdog-launcher.py` | `PY = sys.executable`（:26），`os.execv(PY, [PY, WD])`（:64）——**派生自被谁拉起**，自身不选解释器；锁占用时打印并退出 0（:59-66）。 | `gateway/watchdog-launcher.py:25-27, 59-66` |
| `gateway/watchdog-console.bat` | `%~dp0..\.venv\Scripts\python.exe`（相对 gateway/ 上一级）→ `TOKEN_LEDGER_PYTHON` → PATH `python`。`.venv` 优先；且校验上一级有 `config.json` 才启动（:10-15）。 | `gateway/watchdog-console.bat:6-15` |
| `service-examples/Token ledger watchdog.vbs` | `TOKEN_LEDGER_PYTHON` → 旧名 `STRATA_PYTHON` → PATH `python`。**不查 `.venv`**（:28-30）。登录自启走 PATH/环境变量。 | `service-examples/Token ledger watchdog.vbs:28-32` |
| `service-examples/token-ledger.service` | `ExecStart=/usr/bin/python3 /opt/token-ledger-proxy/gateway/ledger_watchdog.py`（:11）——绝对路径占位，注释要求"改成实际 python3 路径"。 | `service-examples/token-ledger.service:9-11` |
| `service-examples/com.token.ledger.plist` | `ProgramArguments` 第一段 `/usr/bin/python3`（:10）——同为占位绝对路径。 | `service-examples/com.token.ledger.plist:9-12` |

### 1.4 config.json 的 guard_services / proxy_launch / engine_launch（只报是否写死 + 家族，不回显凭据）

| # | 事实 | 证据 |
|---|---|---|
| F12 | 本机 `config.json` 的 `guard_services` 共 3 条（llm-basalt 8787、llm-strata 8787、comfy-1001 1001）。**其 `launch.cmd` 本身不写任何 python 解释器**——全部是 `C:\Windows\System32\cmd.exe /c <外部 start-*.bat> --no-pause`（Basalt / Strata / ComfyUI-cu130 的启动 bat，cwd 指向各自安装目录）。解释器决策被委托给这些外部 bat（ComfyUI bat 内硬编码 py-overlay 路径，见 F15）。 | Bash 解析 `config.json` 的 `guard_services[].launch`（敏感键已屏蔽未读） |
| F13 | `proxy_launch.cmd` = `cmd.exe /c C:\Work\Projects\token-ledger-proxy\start-proxy.bat --no-pause`，cwd 为仓根绝对路径——**写死了本仓绝对路径**（换盘符/换目录即失效），但解释器仍由 `start-proxy.bat` 的 Anaconda 优先链决定。`engine_launch` 同形制指向 `C:\Work\LLM\Basalt\start-basalt.bat`。 | Bash 解析 `config.json` 的 `proxy_launch` / `engine_launch` |
| F14 | 看门狗拉起机制：`read_proxy_launch` 优先走 `proxy_launch` 脚本（`ledger_watchdog.py:662-676, 1206-1208`），否则 `[sys.executable, collector_proxy.py]`。拉起用 `subprocess.Popen`，Windows 下现行是 `CREATE_NEW_CONSOLE \| CREATE_NEW_PROCESS_GROUP`（:727-728），headless 腿用 `CREATE_NO_WINDOW`（:719-720）——**已不是 DETACHED_PROCESS**（头注 :123-131 记载 2026-12-06 由 DETACHED 改 CREATE_NEW_CONSOLE，DETACHED 下 bat 的 `title` 不生效）。看门狗自身启动行日志 `python=<sys.executable>`（:1389）。 | `gateway/ledger_watchdog.py:120-131, 662-734, 1203-1240, 1389` |

### 1.5 ComfyUI 对照面实况（与"官方便携包"做法分开陈述）

| # | 事实 | 证据 |
|---|---|---|
| F15 | `C:\Work\ComfyUI-cu130\` 根目录**无 `python_embeded/`、无 `venv/`、无 `.venv/`**。现行形态是两层：`py-base-cu130/`（Python 3.13.11 完整安装树：`python.exe`、`Lib/site-packages`、`DLLs`、`ensurepip` 俱全，**无 `pyvenv.cfg`、无 `python*.pth`**——不是 embeddable zip 解压形态，是完整发行树）+ `py-overlay-sm89-cu130/`、`py-overlay-sm120-cu130/` 两个 venv。 | Bash `ls` 根目录 + `ls -ld python_embeded venv .venv`（均不存在）+ `ls py-base-cu130` |
| F16 | overlay venv 的 `pyvenv.cfg`：`home = C:\Work\ComfyUI-cu130\py-base-cu130`、`include-system-site-packages = true`、`executable = <py-base>\python.exe`、`command = <py-base>\python.exe -m venv --system-site-packages <overlay>`。即 **base 是"系统"、overlay 是隔离层**，反过来与本仓 `.venv`（home=anaconda、`include-system-site-packages=false`）相反。 | `py-overlay-sm120-cu130/pyvenv.cfg`、`py-overlay-sm89-cu130/pyvenv.cfg`（全文各 5 行） |
| F17 | ComfyUI 启动 bat **硬编码绝对解释器**：`start_comfyui.bat:57` `GPY=C:\Work\ComfyUI-cu130\py-overlay-sm89-cu130\Scripts\python.exe`，`start_comfyui_pro5000_dit.bat:52` 直接调 `C:/Work/ComfyUI-cu130/py-overlay-sm120-cu130/Scripts/python.exe main.py ...`。`ComfyUI/main.py` 内仅 `sys.executable` 用于 `pip install`（:123），不选解释器。 | Bash `grep -n python\|GPY` 两 bat；`grep -n sys.executable ComfyUI/main.py` |
| F18 | 官方 ComfyUI 便携包的做法（python_embeded + `run_nvidia_gpu.bat` 用 `%~dp0python_embeded\python.exe`）在本机**未采用**——本机是自建 base+overlay 且路径全绝对化。任务书的对照设想与本机实况有出入，以本机实况为准。 | F15-F17 对照官方发行形态 |

---

## ② ComfyUI 做法对照

| 维度 | ComfyUI 本机实况 | token-ledger-proxy 现状 | 启示 |
|---|---|---|---|
| 解释器来源 | 自带 `py-base-cu130`（完整树，随目录走） | 借系统 `C:\ProgramData\anaconda3` | 本仓唯一耦合点就是 F1 的 home + F13 的 start-proxy 优先链 |
| 隔离层 | overlay venv，`include-system-site-packages=true`（共享 base 的大包，只装 sm 轮子差异） | `.venv`，`include-system-site-packages=false`（全隔离，只装 psutil） | 本仓包面极小，隔离层成本本就低 |
| 启动选解释器 | bat 硬编码绝对路径 | 多数 bat `%~dp0` 相对 + 兜底链；唯 `start-proxy.bat` 硬编码 Anaconda 优先 | 相对化已基本到位，只剩一处优先序问题 |
| 分发形态 | 整个目录拷走即用（路径全绝对 → 实际换目录要改 bat，见 F17） | 同样问题：`proxy_launch`/`engine_launch` 绝对路径（F13） | "随仓走"名实之间差在绝对路径残留，不是 venv 本身 |
| 看门狗拉起 | bat 直接 Popen（经本仓看门狗的 guard_services cmd） | 同：看门狗 Popen 配置里的 bat，解释器由 bat 决定 | 改解释器只动 bat 层，不动看门狗 Python 逻辑 |

结论性对照：ComfyUI 的"嵌入式"经验可迁移的只有一条——**把 base 解释器放进仓内目录、启动脚本用相对路径指它**；本机 ComfyUI 连这条都没做到（F17 绝对路径），其价值更多在于"overlay venv + system-site-packages"证明了小差异包面可隔离。本仓照搬 python_embeded 官方形态并非本机先例。

---

## ③ 可行性结论

**技术上：可做（部分可做）。** Windows 下嵌入式 Python（python.org embeddable zip：解压 → 在 `python311._pth` 取消注释/追加 `import site` → `ensurepip` 自举 pip）+ venv 组合是成熟路径：`pyvenv.cfg` 的 `home` 指向嵌入式 python 目录、venv 的 `python.exe` 是启动器（硬链接/桩），运行时按 pyvenv.cfg 回 home 找 DLL 与标准库。约束均为已知可控项：

1. **venv 不可整体移动**：`pyvenv.cfg` 的 `home`/`executable`/`command` 是绝对路径，换目录/换盘符后 venv 启动器找不到 base → 必须在目标位置重建（构建脚本解决，而非拷目录）。
2. **嵌入式版无 pip**：出厂 zip 不含 pip，需 `import site` 启用 site + `ensurepip`（或 get-pip）自举一次；自举后 venv 构建与普通发行版无异。
3. **看门狗 DETACHED / pyvenv.cfg home 校验**：现行拉起已是 `CREATE_NEW_CONSOLE`（F14），不受 DETACHED 限制；venv 启动器每次启动读 pyvenv.cfg 校验 home，home 不存在则直接报错退出——看门狗会按 5 秒巡检反复拉起并在日志留痕（fail-visible，不是静默死），但必须保证 home 随仓固定。
4. **杀毒/长路径**：仓内多层 venv + site-packages 易触发杀毒启发式（尤其 `python.exe` 启动器 + 可写 site-packages）；路径超 260 字符时 venv 构建与 DLL 加载可能失败，需短仓根路径（本仓 `C:\Work\Projects\...` 目前安全）。

**本仓约束下值不值得：A 档值得（去 Anaconda 耦合），B 档（嵌入式随仓分发）技术可做但当前不值，C 档（打包）不值。** 理由：本仓运行时包面只有 3 个（psutil / aiohttp / PyYAML，见 F6-F10），主链纯标准库；耦合 Anaconda 的实际损害是"换机器/卸载 Anaconda 后 8080 静默降级或起不来"，而非性能或体积。A 档用一次构建把解释器锚点从系统目录挪回仓内即可消除该损害，改动面最小；B 档要额外维护嵌入式 zip 的版本锁定、自举脚本、杀毒白名单与重建流程，收益（目标机零 Python 前置）目前没有明确交付场景（本仓是本机运行的记账网关，不是外发安装包）；C 档（PyInstaller 等）要重写全部 bat/看门狗拉起链、处理多进程 + DLL + `CREATE_NEW_CONSOLE` 标题窗语义，代价远超收益。

---

## ④ 三档方案对比

### A. 仓内自建 venv（不依赖系统 Anaconda，bootstrap 一键建）—— 推荐

- **做法**：用任意一台带 Python 3.11+ 的机器一次性 `python -m venv .venv`（或新增 `bootstrap.py --make-venv` 子命令，内部用当前 `sys.executable` 建仓内 `.venv` 并装依赖）；把 `start-proxy.bat` 的优先序改为 `.venv` 先于 Anaconda（或删 Anaconda 臂）；新增插件依赖声明 `requirements-gateway.txt`（`aiohttp` + `PyYAML`，版本下限对齐 Anaconda 现值 aiohttp 3.8.5 / PyYAML 6.0）并装进同一 `.venv`；`bootstrap.py --check` 增加对 `aiohttp`/`yaml` 的在场探针（缺位只警告，不 fail——保持主链 fail-soft 口径，但 8188 门面缺位要具名）。
- **改动面（具体文件）**：`bootstrap.py`（新增 `--make-venv` + check 探针）、`start-proxy.bat`（优先序 :12-15）、`requirements.txt`（不动）+ 新增 `requirements-gateway.txt`、`INSTALL.md` 第四步 2b（装机口径：先建 venv 再装两份 requirements）、`gateway/ledger_watchdog.py` 零改动（它只 Popen bat）、`.gitignore` 零改动（`.venv/` 已忽略）。
- **代价**：小。约 1 个施工票 + 1 个换码窗重启 8080 验证。目标机仍需预装一个 Python 3.11+（仅用于建 venv 一次，之后运行时只用 `.venv`）。
- **看门狗/自启/换码窗兼容性**：看门狗拉起链不变（Popen `proxy_launch` → `start-proxy.bat` → `.venv`）；`watchdog-launcher.py` 的 `sys.executable` 派生不变（由 `watchdog-console.bat` 的 `.venv` 优先链决定，VBS 仍走 PATH——**VBS 需同步改查 `.venv`，否则登录自启仍起 PATH python**，列为本档必补）；换码窗纪律不变（仍走 `switch_proxy.py`）。
- **aiohttp 缺位如何解决**：`requirements-gateway.txt` 装进 `.venv` + `start-proxy.bat` `.venv` 优先 → 8080 与门面同解释器、同包面；8188 若另有启动脚本（观察项 O-1 未证），须同改指向 `.venv`。
- **风险**：`.venv` 换机器/换目录须重建（F1 `command` 绝对路径）——由 `--make-venv` 兜底，文档写明"拷仓后先跑一次 --make-venv"；`start-proxy.bat` 删 Anaconda 臂后，若 `.venv` 建坏则 8080 起不来（fail-visible，看门狗日志留痕）。

### B. 嵌入式 Python + venv 随仓分发（运行时 gitignore，构建脚本生成）

- **做法**：构建脚本下载 python.org embeddable zip（版本钉死，如 3.11.x）→ 解压到仓内 `python_embeded/`（gitignore）→ 改 `python311._pth` 加 `import site` → `ensurepip` 自举 → 用它 `python -m venv .venv`（home 指向 `python_embeded/`）→ 装 `requirements.txt` + `requirements-gateway.txt`。启动 bat 全部改为 `%~dp0python_embeded\python.exe` 或 `%~dp0.venv\Scripts\python.exe`。
- **改动面**：新增构建脚本（仓根 `build_embedded.py` 或 `scripts/`）、`.gitignore` 加 `python_embeded/`、全部启动 bat（`start.bat` / `start-proxy.bat` / `start-daily-report.bat` / `gateway/watchdog-console.bat` / VBS）、`INSTALL.md`（新增"零 Python 前置"安装章节）、`bootstrap.py`（`--make-venv` 改为走嵌入式自举）、`config.json` 的 `proxy_launch` 绝对路径改相对（或构建期注入）。
- **代价**：中。构建脚本 + 版本锁定 + 自举失败回退 + 杀毒白名单验证；每次 Python 小版本升级要重跑全链。目标机真正零 Python 前置是唯一增量收益。
- **看门狗/自启/换码窗兼容性**：看门狗逻辑零改动；VBS 改指仓内解释器后登录自启不再依赖 PATH；换码窗不变。但 `pyvenv.cfg` home 校验（见 §③-3）意味着 `python_embeded/` 与 `.venv/` 必须成对重建——单独拷 `.venv` 无效，构建脚本须把"两件套"作为一个原子产物。
- **aiohttp 缺位如何解决**：同 A（`requirements-gateway.txt`），且因解释器完全自带，包面可控性最好。
- **风险**：嵌入式 zip 的 `import site` 修改若漏做，site-packages 不生效、装的包全部失效（经典坑，须有 `--check` 探针兜底）；杀毒对仓内 `python.exe` 启发式拦截概率高于系统安装；embeddable zip 不含 `tcl/tk` 等组件（本仓不用 GUI，无碍）；构建脚本下载源不可达时整链停摆（需离线缓存 zip 的处置）。

### C. 打包（PyInstaller / Nuitka 等单文件或 onedir）

- **做法**：把 `collector_proxy.py` / `ledger_watchdog.py` / `split_gateway.py` 分别打成 exe，看门狗改拉 exe。
- **改动面**：全部启动 bat、VBS、systemd/plist、`ledger_watchdog.py` 的拉起逻辑（`sys.executable` 派生失效、需改 exe 路径）、`switch_proxy.py` 的进程识别、全部自测册（`sys.executable` 拉起子进程的假设）。
- **代价**：大。aiohttp 的 C 扩展、PyYAML 的 C loader、psutil 的平台 DLL 都要逐个处理 hiddenimports；`CREATE_NEW_CONSOLE` 标题窗与 `pause` 语义在 exe 下要重做；看门狗"拉 bat"的一脚本一服务纪律（`start-proxy.bat:5-6` 注释）被打破。
- **兼容性**：看门狗/自启/换码窗全部要重验；分段网关（8188）与宿主 ComfyUI 的解释器隔离反而变差（打包后无法共享 overlay）。
- **aiohttp 缺位如何解决**：打包进 exe，缺位问题消失——但这是用"全量重构"换"一个依赖问题"。
- **风险**：最高。PyInstaller 对 asyncio + aiohttp 的打包已知有边缘问题；本仓"纯标准库主链 + 3 个依赖"的现状本就不需要打包，C 档纯属过度工程。

---

## ⑤ 推荐档 + 若采纳需拆的票（写域预估，不施工）

**推荐：A 档。** 先把解释器锚点从系统 Anaconda 挪回仓内 `.venv` 并补齐插件依赖声明——这是消除"换机器 8080 静默降级"的最小充分动作。B 档仅在出现"向无 Python 机器分发本仓"的明确需求时再立项（届时可复用 A 档的 `requirements-gateway.txt` 与 `--make-venv` 骨架）。C 档不建议。

**若采纳 A 档，需拆的票（预估，写域仅供排期参考，本设计件不施工）：**

| 票 | 内容 | 预估写域 |
|---|---|---|
| TK-EMBVENV-A1 | `bootstrap.py` 新增 `--make-venv`（用当前 `sys.executable` 建仓内 `.venv`、装两份 requirements、失败具名退出）+ `--check` 增 `aiohttp`/`yaml` 在场探针（缺位警告不 fail） | `bootstrap.py`、`.collab/tickets/` 票件 |
| TK-EMBVENV-A2 | 依赖声明分家：新增 `requirements-gateway.txt`（aiohttp + PyYAML 下限对齐现值），`requirements.txt` 保持 psutil 单条不动 | `requirements-gateway.txt`（新增）、`INSTALL.md` |
| TK-EMBVENV-A3 | 启动链优先序归一：`start-proxy.bat` 改 `.venv` 优先（删或降级 Anaconda 臂）、VBS 改查仓内 `.venv`（登录自启不再依赖 PATH）；`config.json` 的 `proxy_launch` 绝对路径改相对或构建期注入 | `start-proxy.bat`、`service-examples/Token ledger watchdog.vbs`、`INSTALL.md` |
| TK-EMBVENV-A4 | 换码窗施工 + 验收：停看门狗 → 重建 `.venv` → 装依赖 → 重启看门狗 → 验 8080 `/health` + `/ext.json` `ok:true` + 8188 门面在岗（依赖 O-1 先行确认 8188 启动解释器） | 运行态操作（无代码写域）、回流件 |

**观察项清单（施工前须先行确认）：**

- O-1：8188 分段网关（`plugins/comfy_split/split_gateway.py`）的实际启动脚本与解释器未在本仓声明面证实（F11）——A 档装 `aiohttp`/`yaml` 进 `.venv` 前须确认它是否与 8080 共用 `.venv`，否则门面仍缺包。
- O-2：`start-proxy.bat:13` 的 Anaconda 优先臂是否还有其他机器在依赖（注释称"宿主面值例外白纸"）——删臂前须确认无第二台机器靠它兜底。
- O-3：`bootstrap.py` 当前无 `--make-venv`（F8 订正），A1 的建 venv 逻辑须处理"目标机 Python 版本 < 3.11"与"`.venv` 已存在但 home 指向旧机器"的重建判定。
- O-4：`config.json` 的 `proxy_launch`/`engine_launch` 绝对路径（F13）在换目录场景下与 venv home 校验同属"不可整体移动"问题，A3 只治解释器层，路径层另行处置或登记为已知边界。
- O-5：任务书"缺 aiohttp（safeload_probe.py 用到）"归因已订正为 `split_gateway.py:62`（F9）——后续引用本设计件时以订正后归因为准。

**投递前对账（claim 登记表槽行）**：本设计件未引用 claim-commitment-governance 技能模板所填的 claim 登记表实例件（无主张登记表面），故无槽行可查；如实登记缺槽行例外——本件全部事实均带文件路径 + 行号 / 命令输出摘要，可逐条现读复核。

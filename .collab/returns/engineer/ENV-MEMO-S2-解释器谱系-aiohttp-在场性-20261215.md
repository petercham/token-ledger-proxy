# 环境备忘 — S-2 装载腿前置：解释器谱系 × aiohttp 在场性（只读现读件）

- 席位＝工程席（柯会码）· 2026-12-15 · 性质＝环境事实备忘（止交叠裁定后转 engineer-2 并入 S-2 前置）
- 全部读数＝当轮实跑直证（Get-CimInstance Win32_Process＋各解释器 import 探针＋netstat），零改动零写入生产面

## ① 在产 python 进程谱系（Win32_Process 现读）

| PID | 角色 | 解释器路径 | 版本 | aiohttp |
|---|---|---|---|---|
| **38640** | 内核 8080（**LISTENING 真主**） | `C:\ProgramData\anaconda3\python.exe` | 3.11.5 | **3.8.5 在场** |
| 52064 | 内核另一进程（`.venv` 起·**非 8080 监听主**） | `C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe` | 3.11.5 | **缺**（ModuleNotFoundError） |
| 55916 | 门面 8189（LISTENING） | `C:\Work\ComfyUI-cu130\python\python.exe` | 3.13.11 | **3.13.3 在场** |

- 端口直证：`netstat` 现读＝`0.0.0.0:8080 LISTENING → PID 38640`（anaconda）；`127.0.0.1:8189 LISTENING → PID 55916`（ComfyUI python）。
- **两枚内核进程并存**＝现场事实（52064 .venv 派生进程在场但非监听主，RSS 仅 ~3.7MB＝疑 bind 失败/待命态）＝S-2 现场滚码「撤旧 8080 重拉」时须按 PID 逐一处置，勿只认一枚（如实登记＝未判成因，看护锁面归看护侧）。

## ② 拉起链现读（谁用哪个解释器）

- `start-proxy.bat`（人肉入口＝看护 relaunch 同脚本）：`PY = %~dp0.venv\Scripts\python.exe` → 回退 `%TOKEN_LEDGER_PYTHON%` → 回退 `python`＝**脚本缺省指向 .venv＝无 aiohttp 谱系**；而现场 8080 真主走的是 anaconda＝现网实际生效谱系≠脚本缺省面（差因未查＝归现场处置窗）。
- config.json `guard_services` comfy-leg 条目（现读）：`windowless=1`，cmd 经 cmd.exe 链**硬指** `C:\Work\ComfyUI-cu130\python\python.exe comfy_gateway.py --host 127.0.0.1 --port 8189 --role local-split`（＝该腿解释器与引擎腿同谱系＝ComfyUI 自带 python）。

## ③ 对 S-2 装载腿的直推论（只呈事实链，选型归 engineer-2）

1. **runtime 折进内核后，内核解释器必须带 aiohttp**：bootstrap 装载腿 `import plugins.comfy_split.comfy_gateway` 即撞 `from aiohttp.web import ...`（comfy_gateway.py :53 顶层硬 import）＝内核谱系缺 aiohttp＝装载必 fail-soft 零注册＝handler 门永不注册＝G-B2/B3/B4 全格不可达。
2. **现场真主（anaconda 3.11.5＋aiohttp 3.8.5）已满足**；`.venv`（脚本缺省面）不满足＝若 S-2 后看护按 start-proxy.bat 重拉 8080，落回 .venv 谱系＝装载腿哑。处置面二择一（均归 engineer-2/主理现场裁）：a) `.venv` 装 aiohttp（requirements.txt 头注装机纪律已白纸「装进服务实际使用的那个解释器环境」）；b) 现场谱系钉死 anaconda（＝现状事实追正脚本缺省面）。
3. **适配器 API 基线须对 aiohttp 3.8.5 校核**（内核侧解释器版本）而非门面现跑的 3.13.3——AppRunner/NamedPipeSite 在 3.8.5 可用，3.13 系新 API 不落基线。
4. **Windows 环体约束（口径如实）**：本机 probe 脚本在 `import aiohttp` 即中止＝loop 探针步未跑到＝「默认环＝ProactorEventLoop（无 `create_unix_server`）」系 Windows asyncio 标准策略事实（非当轮探针直证＝如实标注）；aiohttp `web.NamedPipeSite` 是该 OS 下现成载体候选（只列事实候选，选型与 G-B 对位归 engineer-2 票内裁；如需探针直证，engineer-2 在带 aiohttp 的谱系里补跑一次即可）。

## ④ 纪律登记

- 本件＝只读调查产物＝零进程启停零 config 写入；52064 并存内核进程未处置（处置权归现场滚码窗·按 PID 处置勿按映像名群杀）。
- 落位＝`.collab/returns/engineer/`（读权开放交接面）＝供主理转 engineer-2 随 S-2 装载腿前置并入。

—— 工程席（柯会码）· 2026-12-15

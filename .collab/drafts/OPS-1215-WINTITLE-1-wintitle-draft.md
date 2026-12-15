# OPS-1215-WINTITLE-1 — 维护票（draft）：控制台窗口标题归位＝launch 面值载体带 title（三腿 1101/2001/3001＋8080）

- 席位＝架构席（开票·维护票型）· 2026-12-15 · 状态＝**draft 候主理排程＋票前复核**
- 起票依据＝用户两问坐实观感面（在岗四窗＝8080 反代＋三腿 ComfyUI 控制台窗口均无归因标题）；白纸张据＝看护 `proxy_launch` 面值 anaconda 直启绕过 bat title 层（沿册白纸）。
- 规范真源＝`.collab/decisions/DECISIONS.md` DEC-HOST-20261208-CONSOLE-TITLE（规范格式逐字 `title [端口] 中文名（关掉=<后果说明>）`，看门狗类无端口用 `[看门狗]`＝只指不搬）；工序先例＝DF-20261211-CONTITLE 直修单＋QA-ACCEPT-20261212-CONTITLE（GetConsoleTitleW 标题回读逐字等值＝验收锁形制真源）；越界红线沿册＝`.collab/audits/自纠登记-引擎bat越界改动回滚-20261215.md`（引擎侧 bat 不归本仓各席写＝修法禁触引擎 bat 本体）。

## 一、面值现读（本席当轮现读·ANCHOR c9acbca）

1. **8080 腿＝病根实钉（直启绕过 bat 坐实）**：config 运行副本 `proxy_launch.cmd`＝`["C:\ProgramData\anaconda3\python.exe","gateway\collector_proxy.py","--config",…]`＝**python 直启＝绕过 `start-proxy.bat` title 层**（`start-proxy.bat` :3 title 行 GBK 现读在岗 `[8080] Token Ledger 反代网关（关掉=断服务）`＋bat 头注释白纸「watchdog relaunches the proxy through THIS script＝manual boot == watchdog boot」＝面值与该注释已经背离＝一脚本一服务律破）。
2. **三腿＝面值形对而现窗无标题＝根因分支候票前复核钉死（本席不实钉）**：comfy-A/B/V6 `launch.cmd`＝`cmd.exe /c <引擎bat>`（bat :4 title 行现读均在场：`[1101] ComfyUI DiT主干 (4090)`／`[2001] ComfyUI TE辅助 (Pro5000)`／`[3001] ComfyUI VAE解码 (Pro5000)`）＋看护日志现读 `relaunch via its launch script`×3 在场＝**bat 路由在岗**。现窗仍无归因标题＝两候选分支＝①bat title 行后被引擎 python 进程 `SetConsoleTitle`/自身标题逻辑覆盖；②现窗非看护 bat 所起（历史起窗形制残留）。票前复核必补＝当轮现窗 `GetConsoleTitleW` 回读＋起窗 pid 对读＝分支钉死后本票射程定形（若＝①＝title 层改法归 launch cmd 面值段后置重设臂或回落案二；若＝②＝纯面值归位即闭）。
3. **windowless 臂边界白纸**：`ledger_watchdog.py` :588-607 两形制＝windowed（CREATE_NEW_CONSOLE 标题窗＝日志面本体）／windowless（条目级开关 0/1＝DETACHED 无窗＝std 入 `logs/guard-<name>.log`＝契约扩键甲案载荷现势在册）。**本票标题语义只适用有窗臂**＝windowless 条目无窗可归位＝验收格按条目载体形制分流＝不为其立任何标题断言。

## 二、定形方向（架构席两案裁·裁案一为主形）

- **案一（裁选）＝launch 面值载体带 title＝config 运行副本面值层＋仓内 bat 层零触引擎**：
  - 8080 腿＝`proxy_launch.cmd` 面值归位回 `cmd.exe /c …\start-proxy.bat` 路（title 层即 bat :3＝恢复「一脚本一服务」＝CONTITLE 直修窗已钉 cwd 消费与 bat 路由真跑＝回形成本＝面值单点）；
  - 三腿＝launch cmd 面值段 title 归因（`cmd /c "title [1101] ComfyUI-A(看护拉起) && <引擎bat>"` 形）＝**只改 config 运行副本 launch 面值＝引擎 bat 文件零触**（自纠登记红线沿册）；若票前复核钉死分支①（引擎 python 覆盖标题）＝同面值层链尾**后置**重设臂（`… && title [1101] …` 形）仍零触引擎＝案一自洽覆盖两分支。
  - 案一成本＝config 运行副本面值数点（git-ignore 面＝运行期装配件）＋可选 `start-proxy.bat` 顺检（仓内本权面）；**零内核码零契约零测试链**（面值形制＝watch-guard 契约 `launch` 键语义零变＝cmd 列表只读透传）。
- **案二（备用）＝看护起窗后 SetConsoleTitle 归因腿**＝`ledger_watchdog.py` 起窗腿加进程内归因＝触内核 B 区码＋selftest_watchdog 随钉＋C8 滚钉沿册＋windowed/windowless 分流码段＝成本高一档且语义越界（看护持被看护对象的中文名册＝与「看护不持服务语义」相抵）＝**只在案一面值层被证实不可达时启用**（如引擎覆盖时序压过面值层任何后置臂）。
- 裁语＝案一：归因标题属**载体面值**不是内核职责＝config 运行面本来就是主理/装配运行期载体；内核零扩＝K-6 禁词表律镜像（看护不持引擎名册）。

## 三、写域预判与租约预拟

- 写面＝`config.json`（运行副本＝git-ignore 面＝**主理笔/装配面执行**＝架构席只出面值不改运行面）；可选 `start-proxy.bat`（仓内＝OPS-1215-BATPY-1 曾开 bat 写域先例沿册）；**明确零触＝引擎侧三 bat（归属红线）／`ledger_watchdog.py`＋`tests/`（除非回落案二＝届时换租约重签）**。
- 租约面值预登记（供届时直取免二次往返＝只出面值不落账）＝族体 `architect:8e7f4625693fce06`（sha256 票号[:16] 现算）／笔一含后缀 `architect:d50a0d998b164a78`（+"-1"，path_globs 预拟＝["config.json","start-proxy.bat",".collab/returns/engineer/"]）；案二启用时另签内核笔（path_globs＝["gateway/ledger_watchdog.py","tests/**"]）。
- 注意白纸＝config.json 不在 git 跟踪面＝本票收口真相源＝面值现读前后对照＋标题回读读数（非 diff）＝验收格按此形制定。

## 四、验收格（QA 独立跑·全格可执行）

- **G-W1 三腿标题现读格**＝看护当轮起窗（或既有在岗窗起窗谱系坐实）后逐窗 `GetConsoleTitleW` 回读＝三腿窗标题＝可归因面值（含端口号 1101/2001/3001 对位）＝沿 CONTITLE T2 逐字等值形制；分支①钉死窗＝后置臂重设后回读对位。
- **G-W2 8080 标题格**＝看护 relaunch 路起窗后回读＝`[8080] Token Ledger 反代网关（关掉=断服务）`（GBK/chcp 936 全链无损沿 CONTITLE 读数）。
- **G-W3 服务不拖格**＝起窗归位全程 8080 `/health` 200＋三腿端口复扫在听＋看护循环无 relaunch 死循环（CONTITLE 死循环教训沿册＝面值改后冷却周期观察 ≥2 轮）。
- **G-W4 回归零触格**＝watchdog/selftest_watchdog 现跑零新增红（案一路＝该册零触恒等；案二路＝随钉只增零回改）；windowless 条目（若在册）＝`logs/guard-<name>.log` 路由保持零标题断言。
- **G-W5 红线格**＝引擎侧三 bat `diff -q` 对 `archive/config-bak/` 备份＝零改动直证（自纠登记红线复跑格）。

## 五、不做清单（YAGNI）

- 不做非 Windows 载体标题（POSIX 无 console 语义＝现网形制零触）；不做 windowless 臂任何标题面；不持看护侧服务名册（中文名一律居面值不居代码）；不重开 CONTITLE 直修已闭的 cwd 消费面；不立监视页/文档标题展示面（观感只在窗）。

## claim 登记表引用申报

- 本票零引用 claim 登记表（主张出处＝config/ledger_watchdog/bat 仓内与运行面现读＋看护日志现读＋DECISIONS 在册规范）＝投递前对账槽行不适用＝如实申报。

（draft·完·候主理排程＋票前复核补三腿标题现读直证钉根因分支）

---

## 事实标注（主理誊录·2026-12-15 14:1x·append-only 不改上文）

- 本票两臂实质面已被直修链消费＝**draft 终止不再开票**：
  - 三腿臂＝根因既非 §一.2 候选①也非②＝新分支③（bat 末行 stdio 重定向进文件＝窗壳无日志）；已由用户直令 D-20261215-WINCONSOLE 直修（三 bat 摘重定向·备份 .pre-winconsole-20261215）；14:10 全场标题现读＝三腿 `[1101]/[2001]/[3001]` 中文标题＋看护窗全在场＝bat title 层本就在岗。
  - 8080 臂＝§一.1 病根（proxy_launch anaconda 直启绕 bat）按 §二案一归位＝config 运行副本面值滚 bat 路（备份 config.json.pre-wintitle-20261215）＝主理笔沿 §三 写域预判（运行副本＝主理/装配面）；验证＝看护重拉后 `[8080] Token Ledger 反代网关（关掉=断服务）` 标题回读＋/health ok＋起窗谱系直读 bat 路。
- 验收格映射＝G-W1/G-W2 已过读数（标题回读在场）；G-W3 已过（重拉全程 8080 health ok＋三口复位＋看护无死循环）；G-W4 恒等（内核零触）；G-W5＝引擎 bat 改动属 WINCONSOLE 直修面（归属方直令例外通道），沿该登记备份对照＝每份仅末行一处。
- 案二（看护内核腿）＝未启用＝随票作废。

# OPS-1206-PORTPREFLIGHT selftest_proxy 测试端口占用预检＋孤儿自清（维护票·微档·施工票通道·纯 tests）

## 票头（登记区）

- 票 ID：`OPS-1206-PORTPREFLIGHT`
- 票名：tests/selftest_proxy.py 固定测试端口（PX_PORT=18080／UP_PORT=18787）无占用预检＋崩溃轮孤儿自清缺位——加起测前端口预检（占用即快速失败并报占用进程）＋子进程树登记自清＋假占用拦截锁
- 票型：**维护票（微档·L3 载体＝施工票通道）**——测试面健壮性缺陷修复票（测试套自身，网关代码零触碰）
- 来源＝人类输入 INTK-0065（产品需求类，B1 已登记；sha256＝`1c8cf76fbc5943f93ddd67727e7cf1e0719ac2198818dfdb95512960a423c3db`，本席当轮 `sha256sum .scratch/intake-20261206-selftest-port.txt` 实跑校验一致；ledger 登记笔＝seq 65／hash 25b1a7cc8e8e352c4ec771337b7c8f1411c4aa4a15df09b0c2e9c16d8654fede 现读在册）。输入件现读全文要点＝「selftest_proxy 固定测试端口无占用预检与孤儿自清：崩溃轮残留子进程 LISTEN 测试端口→后续轮 bind 失败早亡→请求被孤儿答→账本写另一 temp＝确定性误红（红貌随命中位置变：rows=0→IndexError／心跳失败／3/3 全红）；需端口占用预检＋finally 孤儿自清」。
- 缺陷现场在册（本面实体引证）＝`.collab/audits/QA-ACCEPT-20261206-GPUOVERFLOW.md`（blob `b46f77388cd33afab08265b7102b69cfbb3d0c0b`／63 行）§四-2：netstat 现读 18080/18787 LISTENING 占用→钉到两枚孤儿（16412＝挂死 selftest_proxy 父体、46820＝其 `--config %TEMP%\proxy-selftest-y4o2h8pp\config.json` 子体反代）→端口劫持两貌（rows=0→IndexError 崩出／心跳用例红）→手工清理两枚孤儿后 46/46 复绿；§五-1 观察项＝本缺陷入健康账转主理。本席＝该观察项的开票席。
- 开端读数（起草席当轮实跑）：ANCHOR＝`25721f5`（`git rev-parse --short HEAD`）；`git status --porcelain | wc -l`＝**0**；端口空闲现读＝起草起轮 `netstat -ano | grep -cE ":18080 .*LISTENING|:18787 .*LISTENING"`＝**0**（基线自测跑前）；selftest_proxy **46/46 PASS** 退出码 0（本席当轮亲跑，用时 1m42s）；其余四套读数沿今日 QA 验收件在册读数（monitor **73/73**、gateway_status **18/18**、registry **6/6**、daily_report **15/15**）。编码守卫现跑：tests/selftest_proxy.py noBOM＋全 CRLF（python 断言实跑＝True/True）。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**3**（tests/selftest_proxy.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中。
- 零对外契约变更：/ext.json、/gateway/status、/health、/v1/* 键面零触（gateway/** 整面 diff＝0 机检）；测试套自身改动不入任何对外面。
- 非 P0/P1 定级＝缺陷定级 P2（测试面健壮性，无生产面影响；QA 验收件判「非红项、不拦签」在册）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **零对外契约变更**：见上；gateway/**、monitor/**、其余四测试套零触碰（③-2 机检）。
2. **口径已裁**：缺陷修法方向输入件已定（预检＋自清）；机制细节（预检探针选型、占用时报而不杀 vs 定向自清、假占用拦截样张）属技法面，本席 A-1..A-6 自裁。候裁 0 枚。
3. **可机械验收**：③节＝闭集核验＋邻面 diff＝0＋静态锁（预检函数名／预检先行位／登记表在场）＋主套新锁断言逐名 PASS（假占用拦截＝端到端可测路径，见 S-3/A-4）＋四回归＋编码锁＋版本锁。
4. **不触真源**：gateway/collector_proxy.py 零触碰；生产端口 8080/8787 零触碰（既有纪律保持）；四套邻面测试零触碰。

### 影响面分析必答栏

- 装载面变化：无——tests/selftest_proxy.py 不入装载链；网关代码零改动。
- 用户会话面变化：无——纯测试套。
- 开发／验收会话面变化：selftest_proxy 起测前多做两枚端口 connect 探针（亚秒级）；被占用时由「跑到中途以红貌崩出」变为「起测即退出码 2＋报占用 PID＋命令行」；崩溃遗留孤儿场景下下一轮不再被静默毒化。
- 反例枚举（明确不影响面）：①既有用例语义——判据＝S-1 预检段只加在 main() 序段与 finally 段，:507-1564 用例体零改动（③-3 插段位锁＋③-4 主套 46 枚既有用例逐名在场）；②四套邻面与网关——③-2 diff＝0；③CI／验收链对既有「全绿退出码 0」判据不变——预检仅红占面（占用时报错属真红非误红）；④假占用拦截新用例不撞真端口纪律——其占用与快跑均在 18080/18787 测试端口面内（沿既有 throwaway ports 口径，禁触 8080/8787）。

---

## 票体四字段（自包含）

### ① 目标

给 tests/selftest_proxy.py 补齐两件事，使「崩溃轮孤儿占端口→后续轮确定性误红」这条链**起测即拦截、退出即自清**：

1. **端口占用预检**：main() 在任何 bind／Popen／tempdir 创建之前，探针 PX_PORT 与 UP_PORT——任一 connect 连通＝占用，打印占用进程 PID＋命令行，快速失败退出码 **2**（本轮零子进程零 temp，不留新孤儿）。
2. **孤儿自清**：两枚 proxy 子进程启动登记入册；finally 对登记内全部子进程做**进程树级**终止（Windows 走 taskkill /T /F，POSIX 回退 terminate/kill），替代现读只 terminate 单个 proc 变量的口径（restart 轮 :782 的第二枚 proc 覆盖第一枚引用＝现读自清面只兜最后一枚的缺口一并封上）。

### ② 规格

#### ②-0 根因取证（起草席当轮现读·行号钉死，blob `5d8be80fd4a928b930a4242b7a5f69bfe9247248`／1576 行）

1. `:35-36`＝`UP_PORT = 18787`／`PX_PORT = 18080`＝固定端口常量（无空闲挑选逻辑）。
2. `:507`＝`def main():`；`:509`＝`tempfile.mkdtemp(prefix="proxy-selftest-")`；`:521-522`＝`upstream = ThreadingHTTPServer(("127.0.0.1", UP_PORT), FakeUpstream)`＋serve_forever 线程＝**序段无任何占用预检**，bind 面直接进。
3. `:529-530`＝第一枚 proxy 子进程 `subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path], …)`；`:776-783`＝gate 阶段重启：`proc.terminate()` 后 `proc = subprocess.Popen(…)`＝**模块内 proc 变量被第二枚覆盖**＝finally 只兜最新引用。
4. `:1565-1572`＝finally＝`proc.terminate()/wait/kill` ＋ `upstream.shutdown()` ＋ `shutil.rmtree(tmp)`——**单引用、单层终止、无进程树**；且 finally 只在「异常穿到 finally」时执行——**父体被外部击杀（会话超时／任务取消）时 finally 根本不跑**＝QA 现场 16412（挂死父体）＋46820（子体反代 LISTEN 18080）两枚孤儿的产生通道。
5. 误红链在场：`wait_port(PX_PORT)`（:243-252）是 connect 探针——孤儿占位时它**秒过**（端口确在 LISTEN），`:532-535` 判「proxy boots」为假真；`:543`＝`rows[-1]["prompt"]`＝孤儿答＋账本写另一 temp→rows=0→IndexError 崩出（QA 现场红貌一）；命中位置不同红貌不同（心跳类红＝红貌二；全红＝红貌三）——与 QA-ACCEPT §四-2 取证逐面对上。
6. Windows 面注记（E-机制级，不依赖其成立）：HTTPServer.allow_reuse_address＝1 在 Windows 上允许对已 LISTEN 端口重复 bind＝「新轮 bind 成功但连接被孤儿答」的劫持通道之一；预检用 **connect 探针**（有监听即连通）对两种通道（bind 抢不成／bind 成但被劫持）统一判占用。

#### ②-1 声明闭集（本票唯一可写仓内面）

```
tests/selftest_proxy.py                    (S-1 预检＋自清；S-3 新锁用例)
CHANGELOG.md                               (S-2 登记节)
MANIFEST.md                                (S-2 登记节)
.collab/tickets/OPS-1206-PORTPREFLIGHT.md  (本票本体，登记面，不计施工验收 diff 面)
```

其余全部不入闭集零触碰，含：`gateway/**`、`monitor/**`、`tests/selftest_monitor.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`。

#### ②-2 禁动面

- `gateway/**`、`monitor/**`、其余四测试套、config 两件 diff＝0（③-2 机检）。
- selftest_proxy.py 既有用例体 :536-1564 语义零改动：46 枚既有断言名逐名在场（③-4 枚数账＋③-3 插段位锁）；`wait_port`／`FakeUpstream`／gate 段全部既有函数定义零重排。
- 生产端口纪律：8080/8787 零触碰不变；新代码不得对 18080/18787 之外端口 bind（③-3 字面锁：新增段不得引入新端口字面量——预检只复用 PX_PORT/UP_PORT 常量）。
- 既有 finally 三件套（terminate/wait/kill＋shutdown＋rmtree）语义保持：S-1 是**扩面**（登记表循环＋树级终止），不是替换删除。

#### ②-3 逐条施工规格

**S-1 tests/selftest_proxy.py 预检＋自清（判据主体前置件）**：

- 新增模块级函数 `port_free(port)`：connect 探针（对 127.0.0.1 做 `socket.create_connection(("127.0.0.1", port), timeout=0.3)`；连通＝False 占用，OSError＝True 空闲）。复用 `:243` wait_port 同族语义，独立函数不重排 wait_port。
- 新增模块级函数 `occupant_report(port)`：占用时报料——Windows 现取 `netstat -ano` 该端口 LISTENING 行 PID＋`wmic process where processid=<pid> get commandline`（或 PowerShell `Get-CimInstance Win32_Process -Filter ProcessId=<pid>`）命令行；POSIX 回退打印 PID 与 `/proc` 读行；取料失败不得抛穿（print 兜底「pid unknown」）。预检失败输出必含标记字面量 `PORT PREFLIGHT FAIL`＋端口号＋PID（③-5 断言锚）。
- 新增模块级登记表 `CHILD_PROCS = []`＋`kill_tree(p)`：`p` 为 Popen 对象；Windows＝`subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], …)`（进程树级），随后 `p.wait`；非 Windows＝现读 terminate/kill 同款；两处 Popen（现读 :529 与 :782）之后各加一行 `CHILD_PROCS.append(proc)`。
- main() 序段插入位＝现读 `:508`（`global` 行）与 `:509`（mkdtemp）之间：对 UP_PORT、PX_PORT 逐枚 `port_free` 预检；任一占用→`occupant_report` 打印→`return 2`（tempdir 未建、子进程未起＝不留新孤儿）。
- finally（现读 :1565-1572）扩面：`upstream.shutdown()` 与 `shutil.rmtree` 保持原位语义；对 `CHILD_PROCS` 全量循环 `kill_tree`（含 restart 轮被覆盖的第一枚引用）；`proc.terminate()` 现读段保留（对当前 proc 的快路径），kill_tree 段为其后追加。
- 纪律：以上全部落 tests/selftest_proxy.py 一个文件；无新依赖（stdlib only）；CRLF 行尾沿全件口径（③-6）。

**S-2 CHANGELOG.md＋MANIFEST.md 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## port-preflight (2026-12-0x) · OPS-1206-PORTPREFLIGHT`）＝一句话摘要：selftest_proxy 起测前端口占用预检（占用快速失败退出码 2＋报占用 PID／命令行）＋子进程树登记自清（finally 全量 taskkill /T 口径）；网关零改动、契约零变、既有用例语义零动。MANIFEST 第二节加同拍登记节。

**S-3 tests/selftest_proxy.py 新增用例（误红复现→预检拦截的可测路径·判据主体）**：

- 插入位＝main() 内预检段之后、tempdir/子进程启动之前不可行（占用即 return 2）——裁为 **__main__ 前置闸门函数**：`if __name__ == "__main__"` 段内、`main()` 调用之前跑一次「假占用拦截锁」`_preflight_selfcheck()`（A-4 样张）：
  1. 在**本进程内**起一枚假占用监听：`socket.socket()` bind `("127.0.0.1", PX_PORT)`＋`listen(1)`（此 bind 若因孤儿占位失败＝直接打印占用报料并 `sys.exit(2)`——顺带第二次预检语义在场）；
  2. `subprocess.run([sys.executable, os.path.abspath(__file__)], timeout=30)` 以**子进程**再跑 selftest_proxy：该子进程预检必判 PX_PORT 占用→预期退出码 **2**、stdout 含 `PORT PREFLIGHT FAIL` 与端口号、耗时 **< 15s**（快速失败界，非 100s 全套跑）；
  3. 关闭假占用监听→断言 `port_free(PX_PORT)` 转真；
  4. 判据 rec 名＝`preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker`——失败详情串带子进程退出码／stdout 摘录／耗时（既有 rec 形制）。
  5. 闸门在 UP_PORT 零占用前提下只测 PX_PORT 一枚（UP_PORT 同款通道由同一函数代码路径承载，不为第二枚翻倍假占面——A-4 附注）；闸门本体不计入 46 枚 RESULT 账（它在 rec 框架前跑，红即整退出码非 0＝③-4 双兜：退出码 0 必含闸门过）。
- 主套内新增第二枚 rec（名＝`preflight: port_free + CHILD_PROCS bookkeeping locked`）：对本件源码文本做三枚静态在场锁——`grep -F "def port_free"`＝1、`grep -F "CHILD_PROCS.append(proc)"` 计数＝**2**（两处 Popen 后各一）、`grep -F "taskkill"` ≥1；＋对 `main()` 现读锚：`PORT PREFLIGHT FAIL` 字面计数 ≥1（预检失败路径在场）。
- 既有 46 枚断言零改动。枚数账（A-6）＝主套内新 rec 计 1 枚→末行 **≥47/47**；闸门 1 枚为退出码级（在 rec 框架之外，不进 RESULT 账）。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `25721f5`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。测试全程禁触 8080/8787。

1. **闭集核验**：`git diff --name-only 25721f5 | grep -vE '^(tests/selftest_proxy\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-PORTPREFLIGHT\.md)$' | wc -l` ＝ **0**（主理登记笔在场则逐枚归因照登沿先例）。
2. **邻面零触碰硬门**：`git diff 25721f5 -- gateway/ monitor/ tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py config.json config.template.json | wc -l` ＝ **0**。
3. **结构锁（tests/selftest_proxy.py 文本级）**：
   - `grep -cF "def port_free" tests/selftest_proxy.py` ＝ **1**；`grep -cF "CHILD_PROCS.append(proc)" tests/selftest_proxy.py` ＝ **2**；`grep -cF "PORT PREFLIGHT FAIL" tests/selftest_proxy.py` ≥ **2**（预检失败路径＋闸门断言两处）；`grep -c "taskkill" tests/selftest_proxy.py` ≥ **1**。
   - 新端口字面量防扩面：`grep -cE "18081|18788|1808[1-9]|1878[0-689]" tests/selftest_proxy.py` ＝ **0**（预检只复用 PX_PORT/UP_PORT 常量）。
   - 既有用例体锚位在场：`grep -cF "def main():" tests/selftest_proxy.py` ＝ **1**；`grep -cF "tempfile.mkdtemp" tests/selftest_proxy.py` ＝ **1**（预检插于其前，锚不重排）。
4. **主套全绿＋新锁逐名在场**：`python tests/selftest_proxy.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥47**（46 基线＋≥1 枚主套新 rec），原始输出在场两枚新名逐名 PASS：`preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker`、`preflight: port_free + CHILD_PROCS bookkeeping locked`。
5. **拦截行为独立复跑（QA 亲跑）**：本席外第二席独立执行——先手起假占用（python 一行式 bind 18080 listen），再 `python tests/selftest_proxy.py`：退出码 **2**、stdout 含 `PORT PREFLIGHT FAIL`＋`18080`、耗时 **< 15s**；关闭假占用后复跑主套退出码 **0**。读数照贴。
6. **四套回归全绿**：`python tests/selftest_monitor.py` ≥ **73/73**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；退出码均 0。
7. **编码守卫**：`python -c "raw=open('tests/selftest_proxy.py','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**。
8. **GATEWAY_VERSION 不 bump**：`grep -c 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py` ＝ **1**。
9. **孤儿零残留读数**：主套跑毕 `netstat -ano | grep -cE ":18080 .*LISTENING|:18787 .*LISTENING"` ＝ **0**（自清面收口读数；②-2 纪律的现场兑现）。

### ④ 边界约束

- **票间关系**：本票＝QA-ACCEPT-20261206-GPUOVERFLOW §五-1 观察项的开票承接；与 GPUDEDUP/GPUSPLIT/GPUOVERFLOW 已闭三票零交叠（其 diff 面不含 tests/selftest_proxy.py——GPUOVERFLOW ②-1 明示该件在禁动列）。
- **契约红线**：纯测试套；网关／前端／契约面零触（③-2）。YAGNI 不入本票＝随机空闲端口改造（改端口常量语义波及 monitor 套与 /gateway/status 读数面）、跨套统一测试端口管理器、CI 容器化隔离、孤儿猎杀守护常驻进程（A-3 只裁报料不裁代杀默认值）。
- **安全边界（如实申明）**：预检对占用进程**只报料不代杀**（默认口径）——误杀非自家进程（如在岗服务改配到测试端口）代价大于毒化轮重跑代价；定向自清走显式旗标 `--reap-orphans`（命令行旗标在位：仅杀命令行含 `tests/selftest_proxy.py` 或 `proxy-selftest-` temp 路径特征且 PID≠自身的进程；默认关）。旗标实现属 S-1 附带面，验收不单独钉（闸门只测默认路径；③-3 字面锁 `--reap-orphans` 计数 ≥1 兜在场性并入 S-1 文本锁清单）。
- **运行面**：零重启依赖；测试不触在岗 8080/8787；假占用闸门只 bind 18080 一枚且同轮释放。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-PORTPREFLIGHT/`，完工前清零；单一工程师席新鲜实例、同席禁多实例。
- **链衔接与程序**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；message 挂票号。主理程序＝本票完整走 1→2→3（接收签→设计交付签→租约签注发租派工）。
- **交付与回执**：完工回执先行＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③-1..9 读数＋`.scratch/` 自查；落位由主理人程序定。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`tests/selftest_proxy.py`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-PORTPREFLIGHT.md`
- deny_globs：`gateway/**`、`monitor/**`、`tests/selftest_monitor.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_proxy.py` 全绿退出码 0（≥47/47＋两枚新名 PASS 在场）＋③-5 独立拦截复跑成立＋③-2 邻面 diff＝0＋③-9 端口零残留——测试环境判据，不依赖在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜预检探针＝connect 探针（不用 bind 试探）**：bind 试探在 Windows `allow_reuse_address` 语义下可能假成功（劫持通道），判不出占用；connect 对「bind 抢不成」与「bind 成但被劫持」两通道统一判红（有监听即连通）。探针 timeout 0.3s×2 枚＝亚秒成本，相对 100s 全套可忽略。
- **A-2｜预检位＝mkdtemp 之前＋占用即 return 2**：tempdir／子进程全在预检之后才产生＝预检失败轮**结构上零新孤儿**；退出码 2 区别于测试红（1）＝「环境态」与「代码态」分红可机判（QA 归因不再靠肉眼 §四 取证）。
- **A-3｜占用默认只报不杀＋`--reap-orphans` 特征定向自清（默认关）**：默认杀＝误杀非自家进程风险（在岗改配／他仓测试撞端口）；定向清需命令行特征闭集（`tests/selftest_proxy.py`／`proxy-selftest-`）＋PID≠自身双闸。人工兜底路径保持＝报料含 PID＋命令行，现场清理两枚孤儿的操作今日已实操在册（QA §四-2）。
- **A-4｜可测路径裁「假占用闸门」＝__main__ 前置＋子进程自跑对拍**：端到端复现「误红→预检拦截」的唯一自包含样张＝本套自己当占用者（本进程 bind 18080 假占→子进程跑 main 必被预检拦→退出码 2＋标记＋快耗界）；桩＝socket 监听一枚，无新依赖。放 __main__ 前置而不在 main 内：main 内预检在占用轮直接 return 2，测不到「拦截后主套仍能正常全绿」的恢复面——闸门先拦、关桩、主套续跑＝拦截与恢复双面同轮可测。只测 PX_PORT 一枚＝两枚端口同函数同路径，翻倍假占面只增竞态不增判别力。
- **A-5｜自清＝登记表＋树级终止（不只兜最新 proc 引用）**：现读缺口两处——restart 轮 `proc` 变量覆盖（:782）与 finally 不跑（父体被外部击杀）。登记表封第一处；树级 taskkill /T 把「子体的子体」纳入终止面；第二处（父体暴毙 finally 不跑）**结构上无法由 finally 自身兜**——其恢复面＝下一轮预检拦截＋定向自清（A-3/A-4 闭环），如实申明不假装修全。
- **A-6｜枚数账**＝基线 46＋主套新 rec 1 枚＝**≥47**；闸门 1 枚为退出码级（不进 RESULT 账）——③-4 双兜（末行枚数＋两枚新名在场；闸门红＝退出码非 0 且 stdout 无末行）。不虚报 48。
- **A-7｜GATEWAY_VERSION 不 bump**：测试套维护不占 rev 号（沿 GPUSPLIT/GPUOVERFLOW 先例）；③-8 辅检钉 rev17k。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- 0 枚（缺陷与修法方向输入件已定＝INTK-0065 原话点名两件事；机制细节 A-1..A-7 皆技法面自裁；票面无遗留未裁面）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（测试面健壮性缺陷修复，无新机制入生产／契约面——预检与自清只在测试套内）；三域归属＝仓机制层（测试套自身）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝缺陷修复类输入，产品闸不适用＝INTK-0065 原话即验收样张（沿 GPUDEDUP/GPUOVERFLOW 缺陷维护票先例不开产品规格件）；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝机械判据③-3/③-4/③-5＋③-9 现场读数在岗；投递前对账槽行＝不适用（本票工件不引用 claim 登记表实例件——②-0-6 Windows bind 语义注记已就地标 E-机制级）。

## 可施工性判定（架构席自评）

- 挂点实读在册：预检插入位＝main() :508-509 之间（锚＝`global` 行与 `tempfile.mkdtemp` 行 verbatim 取证行 2）；两处 Popen 行号 :529/:782（登记表插入锚取证行 3）；finally 段 :1565-1572（取证行 4）；误红崩点 :543（取证行 5）；闸门挂点＝`if __name__ == "__main__":` 现读 :1575-1576。改前对拍实跑＝端口占用计数 0（空闲）、主套 46/46 退出码 0、编码守卫 True/True、rev17k 计数 1。
- 判别力自评：③-5 独立复跑对「预检不拦截／拦截不走快路径／报料缺标记」判红；③-4 新 rec 对「结构走样／登记表漏第二枚 Popen」判红；③-3 字面锁对「探针改名／端口字面扩面／锚位重排」判红；③-9 对「自清不落地」判红；③-1/③-2 对越领地判红。
- 未实跑面（留施工/QA）：闸门用例在 CI 并行跑多测套时的端口争用面（本仓验收链＝串行闸在册＝一票活跃，风险受控，如实登记）；`--reap-orphans` 定向杀的特征闭集完备性（默认关＝不入验收主判据，命中误杀即回流件收紧）。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1206-PORTPREFLIGHT v1 · 开端 HEAD 实测 `25721f5`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

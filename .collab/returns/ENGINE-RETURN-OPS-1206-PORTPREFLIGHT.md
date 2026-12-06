# ENGINE-RETURN-OPS-1206-PORTPREFLIGHT · 完工回流件（回流四型之「完成」）

- 席位：工程师（software-team-engineer-5）· 日期 2026-12-06
- 票：`OPS-1206-PORTPREFLIGHT`（票现读 sha256 实算 `51b15b49de4a82349a6ac137b1c48eb35bdb9cc196ed79f63e2aa34288231594`＝与派发登记一致；票体零触碰）
- 租约 hash：`241d9a18fe62e11ae8711600138c2197809b7e06e05b445be69be27f5cd7b33e`（path_globs 内写盘；其余 deny 面零触发＝gateway/monitor/config/reporting/docs 全程零触碰，③-2 机检＝0 行坐实）
- commit：`b481f2f`（S-1/S-2/S-3 施工＋登记笔单笔：tests/selftest_proxy.py＋CHANGELOG.md＋MANIFEST.md，三枚单 pathspec `git add <file>` 紧邻 commit）；message 挂票号 OPS-1206-PORTPREFLIGHT；无 add -A、无 amend、无 --no-verify；未 push＝推送归主理
- 开端 HEAD（本席施工起笔实测）：`f3f3549`；票 ANCHOR＝`25721f5`，`25721f5..f3f3549` 仅一笔＝本票票本体＋EXT 工单登记笔＝主理登记笔归因照登（沿 GPUOVERFLOW 先例）。开端 `git status --porcelain`＝0 行；起轮端口现读 `netstat -ano | grep -cE ":18080 .*LISTENING|:18787 .*LISTENING"`＝**0**（空闲起跑）。

## 一、写入清单（字节数＋sha256 前→后，工作区面）

| 文件 | 字节 前→后 | sha256 前→后 |
|---|---|---|
| `tests/selftest_proxy.py` | 81294 → 91291 | `c18fba87afa86c9fe51425c1bb32c13247db170e4b4fba68afca6bcd5060940c` → `3330269a936d2892b42c21d9c5a7f101a5d4365d3bd407c80c4895caa25d5cf5` |
| `CHANGELOG.md` | 63554 → 64546 | `4c3f7101599b743d0bd4af98ad92661fdf2ae021fb28ed3fc280ea4a3d7c60f7` → `8d2751f945b72ec1658d8a2ad037553561bf244a2cb422f342b2f0e44e2e0886` |
| `MANIFEST.md` | 122432 → 125252 | `d70b521dbb45de91dac9f2103aedaed61caee6b7ba0b42f55877b4661f704c88` → `b47f671991e71d71acaff716d8b253e368fed41f7f20256814a07c1328e4f495` |

（前值＝本席改动前工作区现读实算；后值＝commit 后工作区现读实算。净增 233 行＝222＋3＋8，git show --stat 在册。）

## 二、改动要点（S-1/S-2/S-3·锚位沿票 ② 贴行）

**S-1 · tests/selftest_proxy.py 预检＋自清**：
- 新增 `port_free(port)`（connect 探针 `socket.create_connection(("127.0.0.1", port), timeout=0.3)`，连通＝False／OSError＝True；A-1）——插入位＝`wait_port`（:243）同族区之后、`raw_chunked_request` 之前，`wait_port` 定义零重排。
- 新增 `occupant_report(port)`：netstat -ano 取该端口 LISTENING 行 PID＋wmic／PowerShell Get-CimInstance 取命令行（POSIX 回退 /proc 读行），输出两行均含标记字面量 `PORT PREFLIGHT FAIL`＋端口号＋PID；取料经 `_run_captured`（字节捕获＋宽容解码）全程不抛穿，失败兜底 `pid unknown`。
- 新增 `CHILD_PROCS = []`＋`kill_tree(p)`（Windows＝`taskkill /PID <pid> /T /F` 树级＋`p.wait`，POSIX＝terminate/kill；finally 内不抛穿）；两处 Popen（现读 :529 与 :782 锚位）之后各加一行 `CHILD_PROCS.append(proc)`。
- main() 序段插入位＝`global` 行与 `tempfile.mkdtemp` 行之间：`(UP_PORT, PX_PORT)` 逐枚 `port_free` 预检，任一占用→`occupant_report` 打印→`return 2`（tempdir 未建、子进程未起＝结构上零新孤儿；A-2）。
- finally 扩面：现读三件套（proc.terminate/wait/kill＋upstream.shutdown＋shutil.rmtree）原位保留，`upstream.shutdown()` 之前追加 `CHILD_PROCS` 全量 `kill_tree` 循环（含 restart 轮被覆盖的第一枚引用；A-5）。
- `--reap-orphans` 旗标（A-3 默认关）：`reap_selftest_orphans(exclude_pid)` 只列命令行含 `selftest_proxy.py`／`proxy-selftest-` 特征且 PID≠自身者，逐个 `taskkill /T /F`（POSIX SIGKILL）；在场性字面计数＝**5**（≥1 兜底锁满足）。挂点两处＝main() 预检占用轮旗标开时先清再复检（仍占用→再报→return 2）＋__main__ 前置旗标在场时先清一轮（保闸门 bind 不被孤儿占）。
- stdlib only（新增 import signal 一枚），CRLF＋noBOM 全件保持。

**S-3 · 新锁两枚**：
- `__main__` 前置闸门 `_preflight_selfcheck()`（A-4）：本进程 bind `("127.0.0.1", PX_PORT)`＋listen(1) 假占（bind 本身失败＝真孤儿在场→`occupant_report`＋exit 2）→子进程 `subprocess.run([sys.executable, os.path.abspath(__file__), "--no-preflight-gate"], timeout=30)`→断言 退出码＝2＋stdout 含 `PORT PREFLIGHT FAIL` 与 `18080`＋耗时 <15s＋关桩后 `port_free(PX_PORT)` 转真；输出行沿既有 rec 形制（`PASS  <rec名>  <detail>`／`FAIL  <rec名>  code=… elapsed=… stdout=…`），rec 名逐字＝票面 `preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker`；闸门红＝整退出码非 0（不进 RESULT 账，A-6）。
- 主套新 rec `preflight: port_free + CHILD_PROCS bookkeeping locked`：读本件源码文本四 needle 计数锁（`def port_free`=1／`CHILD_PROCS.append(proc)`=2／`taskkill`≥1／`PORT PREFLIGHT FAIL`≥1）；rec 体内 needle 字符串以拼接写法避自计数。插入位＝`rec("proxy boots on throwaway port", True)` 之后（用例体 :536 起既有用例零改动）。
- 枚数账＝46＋1＝**47**（不虚报 48，A-6）。

**S-2 · CHANGELOG.md 置顶节**（节名样张照票 `## port-preflight (2026-12-06) · OPS-1206-PORTPREFLIGHT`）＋ **MANIFEST.md 2.37 节**（倒序置顶于「三、如实登记」前，形制沿 2.36 先例）；GATEWAY_VERSION rev17k 不 bump。

## 三、如实申报（技法面细节·判据内自裁，无规格偏离）

1. **闸门子进程携带 `--no-preflight-gate` 旗标**：票 S-3-2 要求「子进程再跑 selftest_proxy＝该子进程预检必判占用」——若子进程不带旗标，其自身 `__main__` 闸门会先于 main() 拦截（假占 bind 失败路径），测不到 main() 内预检拦截面。故子进程带旗标直达 main()，被 main() 预检实拦（＝A-4 原文「子进程跑 main 必被预检拦」的实现）。旗标只影响 `__main__` 前置段，不入用例体。
2. **报料取料实现＝字节捕获＋宽容解码**：zh-CN Windows 控制台 netstat/wmic/powershell 输出为本地代码页（GBK），严格 text=True 会 UnicodeDecodeError 抛穿（首跑实测触发过 reader-thread 解码异常）——改为 `_run_captured` 捕获 bytes＋`errors="replace"` 解码＋全链 Exception 兜底，兑现票面「取料失败不得抛穿（print 兜底 pid unknown）」；netstat PID 为字符串，命令行取料前 int 化＋try 兜（二跑实测修）。均居 tests 文件内、无新依赖。
3. **闸门只测 PX_PORT 一枚＋`--reap-orphans` 两处挂点**：沿票 A-4 附注（UP_PORT 同函数同路径不翻倍假占面）与 A-3（旗标实现属 S-1 附带面，验收不单独钉）。
4. 施工中发现的其余读数零异常：四回归、编码锁、rev17k、闭集均首跑即绿。

## 四、③ 九条读数（完工 commit `b481f2f` 上复跑）

1. **闭集核验**：本席开端 HEAD 起算 `git diff --name-only f3f3549 | grep -vE '^(tests/selftest_proxy\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-PORTPREFLIGHT\.md)$' | wc -l` ＝ **0**。票面字面锚 `25721f5` 起算多出且仅多出 `.collab/drafts/EXT-TICKET-20261206-TCB-MICRO-LANE.md`＝f3f3549 主理登记笔（EXT 工单起草笔），归因照登沿先例。
2. **邻面零触碰**：`git diff 25721f5 -- gateway/ monitor/ tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py config.json config.template.json | wc -l` ＝ **0**。
3. **结构锁**：`grep -cF "def port_free"`＝**1**；`grep -cF "CHILD_PROCS.append(proc)"`＝**2**；`grep -cF "PORT PREFLIGHT FAIL"`＝**4**（≥2）；`grep -c "taskkill"`＝**5**（≥1）；新端口字面量 `grep -cE "18081|18788|1808[1-9]|1878[0-689]"`＝**0**；`grep -cF "def main():"`＝**1**；`grep -cF "tempfile.mkdtemp"`＝**1**；（S-1 附带）`grep -cF -- "--reap-orphans"`＝**5**（≥1）。
4. **主套**：`python tests/selftest_proxy.py` 退出码 **0**，末行 **47/47 PASS**（用时 1m44s）；两枚新名原始输出在场逐名 PASS：
   - `PASS  preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker  child exit=2 elapsed=0.86s marker+port in stdout, PX_PORT free after un-stub`
   - `PASS  preflight: port_free + CHILD_PROCS bookkeeping locked  counts={'port_free_def': 1, 'child_appends': 2, 'taskkill_tree': 6, 'preflight_marker': 4}`
5. **假占用闸门面（本席自跑；③-5 的 QA 第二席独立复跑待 QA）**：python 一行式本进程 bind 18080 listen 后 `python tests/selftest_proxy.py --no-preflight-gate`（＝main() 预检面独立复跑）→退出码 **2**、stdout＝`PORT PREFLIGHT FAIL: port 18080 already in use (pid 41996)` ＋ `PORT PREFLIGHT FAIL report: pid=41996 commandline=…python.exe -…`（含标记与 18080）、耗时 **0.85s**（<15s）；关桩后主套续跑退出码 **0**（＝本表③-4 那次全绿跑，桩关后续跑序在册）。
6. **四回归全绿**：monitor **73/73 PASS** 退出码 0；gateway_status **18/18** 退出码 0；registry **6/6** 退出码 0；daily_report **15/15** 退出码 0。
7. **编码守卫**：`python -c "raw=open('tests/selftest_proxy.py','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**（CHANGELOG.md BOM＋CRLF／MANIFEST.md noBOM＋CRLF 沿基线字节形态未变）。
8. **版本锁**：`grep -c 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py` ＝ **1**（未 bump）。
9. **孤儿零残留**：主套跑毕 `netstat -ano | grep -cE ":18080 .*LISTENING|:18787 .*LISTENING"` ＝ **0**（回流件撰写轮再复测仍＝0）。

## 五、施工面自查

- `.scratch/OPS-1206-PORTPREFLIGHT/`：施工日志四件（mainrun／gs／reg／dr.log）已于 commit 后 `rm -rf` 清零，现 `ls .scratch/` 无该目录；其余内容为票前既有物未触碰。
- 提交程序：三枚单 pathspec `git add <file>` 紧邻单笔 commit `b481f2f`；无 add -A、无 amend、无 --no-verify；message 挂票号。未 push。
- deny 面零触发：gateway／monitor／其余四测试套／config 两件／reporting／docs／.collab 其余（票本体除外）全程零触碰。
- 生产端口纪律：8080/8787 全程零触碰；假占与快跑仅在 18080 测试端口面内且同轮释放。

—— 工程师席 software-team-engineer-5 · 2026-12-06 · 完工回流（完成型）

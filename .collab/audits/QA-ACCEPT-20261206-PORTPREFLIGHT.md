# QA-ACCEPT-20261206-PORTPREFLIGHT · OPS-1206-PORTPREFLIGHT 完工独立验收（节点3→4·QA充分性签＋QA审计签双用实体）

- 日期：2026-12-06 · 席位：QA（第二层独立验收·新眼复审）· 载体：租约段＋B5
- 对象：票 `OPS-1206-PORTPREFLIGHT` v1（现读 sha256 `51b15b49de4a82349a6ac137b1c48eb35bdb9cc196ed79f63e2aa34288231594`＝票面/回流登记一致）· commit `b481f2f`（S-1/S-2/S-3＋登记单笔）
- 上游回执：`.collab/returns/ENGINE-RETURN-OPS-1206-PORTPREFLIGHT.md`（本席现读实算 sha256 `3be6d6fecda31018785fce884680891fd260a6e43a3ec0913c24aa2bad5eb602`）
- 前件：QA可验收性签＋QA质量属性审计签（对话回执在册：改前对钉 0/0/0/0/0/1/1＋立据实体 blob b46f7738… 对上）
- 写面自证：本席仅新落本件（`.collab/audits/` 写域闭集）；代码域/票面/回流面零触碰；验收全程 git 只读＋测试运行＋grep 现读；进程清理仅限本席自己一轮被中断的 selftest 遗留孤儿两枚（26252/45884，命令行含 tests/selftest_proxy.py 与 proxy-selftest- 特征实证＝自测残留，非在岗 8080/8787）。

## 验收结论（一句）

**通过·双签**。主套 47/47＋四回归本席亲跑全绿；③-5 假占用拦截独立复跑成立（退出码 2＋标记＋0.53s/0.87s 快耗界＋释放转真）；③-9 跑毕端口 LISTENING=0 亲读；三项技法申报点名核读全部证实；验收轮自身经历一次「中断轮孤儿→下一轮预检即拦」＝机制现场活证。零红项。

## 一、测试面充分性（充分性签对面）

本席亲跑：

| 命令 | 本席读数 | 申报值 | 对账 | 退出码 |
|---|---|---|---|---|
| `python tests/selftest_proxy.py` | **47/47 PASS** | 47/47（≥47 ✓） | ✓ | 0 |
| `python tests/selftest_monitor.py` | **73/73 PASS** | 73/73 | ✓ | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 18/18 | ✓ | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 6/6 | ✓ | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 15/15 | ✓ | 0 |

两枚新名 PASS 原始行本席输出在场（detail 与回流所贴一致）：
- `PASS  preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker  child exit=2 elapsed=0.80s marker+port in stdout, PX_PORT free after un-stub`
- `PASS  preflight: port_free + CHILD_PROCS bookkeeping locked  counts={'port_free_def': 1, 'child_appends': 2, 'taskkill_tree': 6, 'preflight_marker': 4}`

枚数账 46＋1＝47 不虚报 48 ✓；既有 46 枚语义零改动＝③-4 逐名全绿辅证。

## 二、③-5 假占用拦截独立复跑（QA 侧义务面·本席外第二席）

**跑法 A（默认路径·闸门面）**：本席 python 一行式本进程 bind 18080 listen → `python tests/selftest_proxy.py` → **退出码 2**、耗时 **0.53s**（<15s ✓）、stdout 首两行含 `PORT PREFLIGHT FAIL: port 18080 already in use (pid 37392)`＋`PORT PREFLIGHT FAIL report: pid=37392 commandline=…`（标记＋端口号＋PID＋命令行全在场）；关桩后 `create_connection` 探不通＝port_free 转真 ✓。
**跑法 B（main() 预检面·沿回流同款）**：假占＋`--no-preflight-gate` → **退出码 2**、**0.87s**、标记两行在场 ✓。
**恢复面**：释放后主套续跑 **47/47 退出码 0**（§一那次即桩关后续跑）✓。
**③-9 孤儿零残留**：主套跑毕 `netstat -ano | grep -cE ":18080 .*LISTENING|:18787 .*LISTENING"`＝**0** 亲读 ✓。

## 三、验收轮活证（如实登记·非红项）

本席验收首跑撞「real occupant」拦（闸门 exit 2 报占用）→取证＝两枚 python（26252＝本席一轮被中断的 `tests/selftest_proxy.py` 父体、45884＝其 `--config %TEMP%\proxy-selftest-yihz8eyb\config.json` 子体 LISTEN 18080）＝**本席自己上一轮被取消的 foreground 跑遗留孤儿**→下一轮起测即被新闸门/预检拦下（＝本票所修缺陷链的正向活证：旧代码此场景＝静默误红，新代码＝起测即报占用 PID＋退出码 2）→清理两枚自测残留→复跑全绿。另一次中途红（WinError 10048 崩在 gate 段读 ext）＝另一席位并发跑测抢端口窗口（串行闸外的瞬时重叠，现读无残留进程）——如实照登：固定测试端口面的并发争用＝票 ②-2/可施工性判定已登记敞口（本仓验收链串行闸在册），非本票代码缺陷、非拦截机制缺陷（该轮预检已放行＝起测时端口确空闲，跑中被抢）。

## 四、③ 其余各条复核（本席亲跑）

- **③-1**：`git diff --name-only 25721f5` 超出白名单＝2 文件＝`.collab/drafts/EXT-TICKET-20261206-TCB-MICRO-LANE.md`（f3f3549 主理 EXT 登记笔）＋`.collab/returns/ENGINE-RETURN-OPS-1206-PORTPREFLIGHT.md`（6aa1768 回流登记笔）——逐枚归因照登沿先例 ✓
- **③-2 邻面硬门**：`git diff 25721f5 -- gateway/ monitor/ tests/selftest_monitor.py tests/selftest_gateway_status.py tests/selftest_registry.py tests/selftest_daily_report.py tests/selftest_watchdog.py config.json config.template.json | wc -l`＝**0** ✓
- **③-3 结构锁改后读数**：`def port_free`=**1**／`CHILD_PROCS.append(proc)`=**2**／`PORT PREFLIGHT FAIL`=**4**（≥2）／`taskkill`=**5**（≥1）／新端口字面量=**0**／`def main():`=**1**／`tempfile.mkdtemp`=**1**／`--reap-orphans`=**5**（≥1）——全合（与回流§四-3 逐枚对账一致）✓
- **③-6**：四回归全绿（§一表）✓ **③-7**：tests/selftest_proxy.py noBOM＋CRLF＋无混行尾断言退出码 **0** ✓ **③-8**：rev17k 计数＝**1** ✓
- 写入清单对账：三文件 sha256/bytes 现读＝回流§一后值逐字相符（selftest_proxy.py 91,291／`3330269a…`；CHANGELOG 64,546／`8d2751f9…`；MANIFEST 125,252／`b47f6719…`）；`git show --stat b481f2f`＝222+3+8＝233 insertions、0 deletions＝既有用例体零改动坐实 ✓

## 五、三项技法申报点名核读

1. **`--no-preflight-gate` 不入用例体**：`grep -n` 现读＝仅 :416/:420（闸门 `_preflight_selfcheck` 内子进程命令行＋注释）与 :1788/:1794（`__main__` 前置段）四处；用例体（main() :536 起）零出现 ✓ 申报成立。
2. **bytes 宽容解码**：:276 `decode("utf-8", errors="replace")`＋:294 `/proc` 读行 `errors="replace"`＋全程兜底——与申报「GBK 控制台首跑抛穿→bytes 捕获＋宽容解码」机制对位 ✓（本席跑法 A/B 报料行取到完整命令行＝取料链实际工作佐证）。
3. **闸门只测 PX_PORT**：`_preflight_selfcheck` 体内 bind 仅 `("127.0.0.1", PX_PORT)` 一处、无 UP_PORT bind ✓ 沿 A-4 附注。

## 六、观察项（非红项）

1. §三并发争用面：固定测试端口（18080/18787）跨席位并发窗口仍可中途抢（预检只保起测瞬间）——票面已登记（串行闸受控），本席一次实例照登入健康账，强化串行闸纪律执行即可，不拦签。
2. `.scratch/OPS-1206-PORTPREFLIGHT/` 现读不存在＝施工自查申报与现读相符 ✓。

## 哈希链

- 票 `51b15b49de4a82349a6ac137b1c48eb35bdb9cc196ed79f63e2aa34288231594`
- ← 回流 `3be6d6fecda31018785fce884680891fd260a6e43a3ec0913c24aa2bad5eb602`（本席现读实算）
- ← 本件 sha256：见落盘实算（随投递消息报值）

签字声明：**QA充分性签：OPS-1206-PORTPREFLIGHT**（测试面充分：两新名逐名 PASS＋③-3 结构锁改后八枚全合＋③-9 端口闭面亲读=0）；**QA审计签：OPS-1206-PORTPREFLIGHT（commit b481f2f）**（③-5 独立复跑两面成立＋三项技法申报核读证实＋§三活证归因如实）——节点3→4 迁移闸本席面通过，零红项。

# QA-ACCEPT-20261206-GPUOVERFLOW · OPS-1206-GPUOVERFLOW 完工独立验收（节点3→4·QA充分性签＋QA审计签双用实体）

- 日期：2026-12-06 · 席位：QA（第二层独立验收·新眼复审）· 载体：租约段＋B5
- 对象：票 `OPS-1206-GPUOVERFLOW` v1（现读 sha256 `f50471df33894cf1954f3d9a7a5592b21ee2ba79addcc0101554db4e5d1e805e`＝票面/回流登记一致）· commit `0e1b9fd`（S-1/S-2 css＋tests）＋ `6f35c2c`（S-3 登记笔）
- 上游回执：`.collab/returns/ENGINE-RETURN-OPS-1206-GPUOVERFLOW.md`（本席现读实算 sha256 `ac34fac0293ddc2faaa6f5118858d2168a6f90703ae02f34d0dd91566ecc1702`＝指令引用 ac34fac0… 相符）
- 前件：QA可验收性签＋QA质量属性审计签（对话回执在册：改前对拍计数 0/1/1/1/0 全合＋新规则三枚=0 真值差在位）
- 主理裁定件：`.collab/decisions/DECISIONS.md` DEC-HOST-20261206-GPUOVERFLOW-COMMENT（commit 72f961a 已落链）
- 写面自证：本席仅新落本件（`.collab/audits/` 写域闭集）；其余面零触碰；验收全程 git 只读＋测试运行＋grep 现读；进程清理仅限本仓测试端口孤儿（见§四-2）。

## 验收结论（一句）

**通过·双签**。五套本席亲跑全绿（proxy 首轮撞端口劫持孤儿进程，归因清理后两轮 46/46 复绿）；③-2 js 硬门＝0、③-3 八枚锁读数全合、新断言逐名 PASS 在场；申报①（注释改述·机械闸侧）经主理裁定 DEC-HOST 采信且落地核实不违规格；申报②（proxy 首轮抖动）本席独立复现并归因＝测试面环境态非代码态，判无因果照登成立。零红项。

## 一、测试面充分性（充分性签对面）

本席亲跑：

| 命令 | 本席读数 | 申报值 | 对账 | 退出码 |
|---|---|---|---|---|
| `python tests/selftest_monitor.py` | **73/73 PASS** | 73/73（≥73 ✓） | ✓ | 0 |
| `python tests/selftest_proxy.py` | 首轮 **FAIL（IndexError）**→清理孤儿进程后两轮 **46/46** | 46/46（申报含首轮 FAILED 心跳抖动如实登记） | ✓（归因见§四-2） | 0（复跑） |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 18/18 | ✓ | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 6/6 | ✓ | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 15/15 | ✓ | 0 |

新断言 PASS 行本席输出在场：`PASS  gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)  r1=True r2=True r3=True mxcount=3`——与回流§三-4 原始行逐字相符。总数 72→73＝+1 枚＝枚数账自洽；既有断言零改动（回流申报）经 ③-3 未动锁＋全绿辅证。

## 二、③ 八条复核读数（本席亲跑）

- **③-1**：`git diff --name-only 00afac8`＝7 文件＝声明闭集五文件＋`.collab/returns/…GPUOVERFLOW.md`（7fcd91b 回流登记笔）＋`.collab/decisions/DECISIONS.md`（72f961a 主理裁定笔）；票面 verbatim 命令现读＝**2**＝两枚治理登记笔逐枚归因照登沿先例 ✓ 不构成红项
- **③-2 js 零触碰硬门**：`git diff 00afac8 -- monitor/monitor.js | wc -l`＝**0** ✓
- **③-3 css 规则级锁八枚**：三枚新规则 verbatim `grep -cF`＝**1/1/1**；`grep -c 'data-mx-section'`＝**3**；`clamp(20px,2.2vw`＝**1**；`.st-metric__value small{font-size:var(--st-fs-md)`＝**1**；对齐锚 substring＝**1**；`white-space:normal`＝**0**——全合 ✓
- **③-4**：主套 73/73 退出码 **0**，新断言名 PASS 在场 ✓
- **③-5**：四回归全绿退出码 0（proxy 经§四-2 归因后）✓
- **③-6**：`git diff 00afac8 -- gateway/ monitor/monitor.js monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor-sprite.svg | wc -l`＝**0** ✓
- **③-7**：monitor.css 与 selftest_monitor.py 逐件 noBOM＋CRLF＋无混行尾断言退出码均 **0** ✓
- **③-8**：rev17k 计数＝**1**（未 bump）✓
- 写入清单对账：四文件 sha256 现读＝回流§一申报后值逐字相符（css `0946570e…`／selftest_monitor.py `d2218597…`／CHANGELOG `4c3f7101…`／MANIFEST `d70b521d…`）✓
- `git show --name-only`：0e1b9fd 仅触 css＋tests；6f35c2c 仅触 CHANGELOG＋MANIFEST——两笔挂票号，写集＝声明闭集子集 ✓

## 三、申报①点名核读（注释互斥自裁·主理裁定在册）

- 裁定件现读：DECISIONS.md :2-3＝DEC-HOST-20261206-GPUOVERFLOW-COMMENT 采信工程席取机械闸侧（注释短语改述、规则行逐字照贴、计数=3 成立、不触发修票权），commit 72f961a 已落链（append-only 在册）。
- 落地核实：css 现读插入块 :178-184＝注释四行＋三规则行；注释第三行字面＝「属性选择器取值 gpu」（改述样与申报一致，不含 `data-mx-section` 短语）；三规则行与票 ②-3 verbatim 逐字相符；全件 `data-mx-section` 计数＝3＝三规则独占成立——**不违规格：规则级 verbatim 未动、改述仅在注释层、机械闸语义（独占计数）保持，裁定与执行两侧一致** ✓

## 四、申报②点名核读＋本席独立归因（proxy 首轮红）

1. **申报内容**：回流§三-5 申报 selftest_proxy 首轮一次 `FAILED: gate:3rd stream survives full queue with heartbeats`（心跳节拍类抖动），当轮及后续三轮复跑均 46/46；判无因果照登（本票 diff 面不含 gateway/）。
2. **本席独立复现与归因**：本席首轮 proxy 红在更早位置（`non-stream: status… rows=0`→IndexError 崩出），非申报用例＝两种红貌同一环境根因，现场取证：`netstat` 现读 18080/18787 被 LISTENING 占用，`Get-NetTCPConnection`＋`Win32_Process` 钉到两枚 python 孤儿进程（16412＝一具挂死的 `tests/selftest_proxy.py` 父体、46820＝其 `--config %TEMP%\proxy-selftest-y4o2h8pp\config.json` 子体反代，17:15 起挂＝先于本席验收轮）＝**端口劫持**：新跑 fake-upstream 绑定失败后 POST 打到旧实例（旧临时账本路径）→ rows=0/用例红。清理两枚孤儿（测试端口孤儿，非在岗 8080/8787、非生产进程）→ 端口 free → 两轮 46/46 退出码 0 复绿。
3. **判定**：红＝测试面环境态（前轮崩溃遗留孤儿占测试端口），非代码态——本票 diff 面 css＋tests（monitor 套）不触 proxy 套与 gateway/（③-6=0 机检在位），与工程师席申报「无因果照登」**判无因果成立**；工程席申报的 FAILED 用例名与本席所撞不同＝心跳类 vs 崩出类，两貌同根（端口劫持下命中旧实例不同用例面），如实照登。**非红项、不拦签**；健康账素材一枚＝selftest_proxy 固定测试端口（18080/18787）无占用预检/无孤儿自清，崩溃轮遗留会毒化后续轮——入观察转主理（沿先例不在本票闭集内修）。

## 五、观察项（非红项）

1. §四-3 健康账素材（测试端口孤儿自清缺位）。
2. `.scratch/OPS-1206-GPUOVERFLOW/` 三枚插入脚本申报 commit 前清零——本席现读 `ls` 该目录不存在＝自查申报与现读相符 ✓。

## 哈希链

- 票 `f50471df33894cf1954f3d9a7a5592b21ee2ba79addcc0101554db4e5d1e805e`
- ← 回流 `ac34fac0293ddc2faaa6f5118858d2168a6f90703ae02f34d0dd91566ecc1702`（本席现读实算）
- ← 本件 sha256：见落盘实算（随投递消息报值）

签字声明：**QA充分性签：OPS-1206-GPUOVERFLOW**（测试面充分：新断言 r1/r2/r3＋mxcount=3 逐名在场＋既有断言零改动辅证）；**QA审计签：OPS-1206-GPUOVERFLOW（commit 0e1b9fd）**（申报①注释自裁经 DEC-HOST 裁定采信且落地核实不违规格；申报②代理首轮红经本席独立复现归因＝环境态无因果照登成立）——节点3→4 迁移闸本席面通过，零红项。

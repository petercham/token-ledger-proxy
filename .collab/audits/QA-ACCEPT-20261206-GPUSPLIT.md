# QA-ACCEPT-20261206-GPUSPLIT · OPS-1206-GPUSPLIT 完工独立验收（节点3→4·QA充分性签＋QA审计签双用实体）

- 日期：2026-12-06 · 席位：QA（第二层独立验收·新眼复审）· 载体：租约段＋B5
- 对象：票 `OPS-1206-GPUSPLIT` v2（现读 sha256 `104dd17bc53409b4950c4ec859ead3801f04f79dc51d956bf4cbd646ed922bab`，与票面/回流登记一致）· commit `6c0440430fa2f4681f4c347301f0d5d2a573b308`（S-1/S-2/S-3 施工笔）＋ `03201db`（S-4 登记笔）
- 上游回执：`.collab/returns/ENGINE-RETURN-OPS-1206-GPUSPLIT.md`（本席现读实算 sha256 `6cbdd99f145949976ef654a42cd94bcc0bf40f5847be0be2a02c6eb51f371e07`）
- 前件：QA可验收性签＋QA质量属性审计签（对话回执在册：③七条可判性证实＋静态锁真值差对钉 sp2 基线=3）
- 写面自证：本席仅新落本件（`.collab/audits/` 写域闭集）；代码域/tests/票面/回流面零触碰；验收全程 git 只读＋测试运行＋grep/sed/cat -A 现读。

## 验收结论（一句）

**通过·双签**。五套＋watchdog 旁证本席亲跑全绿且与回流申报逐一对账一致；新锁五枚逐名 PASS 行在册（含行为锁与缺数降级辅锁）＝测试面充分；点名核读两申报项（骨架 verbatim＋\u2013 转义保留／独立 harness _GPUSPLIT_SMOKE）均证实；③-2 六枚抽验全合；③ 七条零红项。

## 一、测试面充分性（充分性签对面）

本席亲跑（命令＝回流同款）：

| 命令 | 本席读数 | 申报值 | 对账 | 退出码 |
|---|---|---|---|---|
| `python tests/selftest_monitor.py` | **72/72 PASS** | 72/72（≥68 ✓） | ✓ | 0 |
| `python tests/selftest_proxy.py` | **46/46 PASS** | 46/46 | ✓ | 0 |
| `python tests/selftest_gateway_status.py` | **18/18 PASS** | 18/18 | ✓ | 0 |
| `python tests/selftest_registry.py` | **6/6 PASS** | 6/6 | ✓ | 0 |
| `python tests/selftest_daily_report.py` | **15/15 PASS** | 15/15 | ✓ | 0 |
| `python tests/selftest_watchdog.py`（旁证） | **RESULT: 35 passed, 0 failed** | 同 | ✓ | 0 |

新锁逐名 PASS 行本席输出在场（detail 与回流所贴一致）：
- `gpu split-value skeleton (splitValue opts, no sp2)`  sp2lines=3
- `gpu old mem segment in parts gone`  memutil-lines=1
- `gpu mem value rides pv slot`  memlines=1 pvtpl=True
- `gpu card mem value rides main row (right-aligned)`  pv=`0.1<small> / 24 GB</small>`、v 含 `5<small>%</small>`＋MCDM 徽章（height:20px 在场）、s 含「显存利用率」全串无「/ 24 GB」
- `gpu pv falls back to en-dash when mem data missing`  pv=`–`、v 正常

总数 67→72＝+5 枚＝回流申报枚数账自洽；`git diff b3f71c6 6c04404 -- tests/selftest_monitor.py`＝**183 insertions(+), 0 deletions**＝既有断言零改动坐实（回流§一-3 申报成立）。

## 二、如实申报点名核读

### 申报②（\u2013 转义分段编辑）：**证实**

骨架 :115-123 现读 verbatim 与票 ②-3 S-1 改后段逐字相符：`const twoCol = o.speed || o.splitValue;`＋双列两行 `${o.speed ? "解码" : ""}`／`${o.speed ? "预填充" : esc(o.splitLabel || "")}`＋默认支零动。转义保留核验：`sed -n '116,121p' | cat -A` 段内字面 `\u2013` 转义序列 2 枚在场（非渲染后 en-dash 字符）；全文件 `\u2013` 字面转义计数＝19 与文件既有形制一致。分段编辑申报＝内容零偏离证实：diff 面与票规格逐字对位，无夹带。

### 申报①（独立 harness _GPUSPLIT_SMOKE）：**证实**

`grep -n "_GPUSPLIT_SMOKE" tests/selftest_monitor.py`＝:1107 定义＋:1221 临时件写入在场（独立 harness 形制，沿 GATE/cadence 先例）；桩 fixture :1184 `gpu.mem_used_mib = 100`（mem_total_mib 24576 同规格口径 :1104 注释在册）→ 行为锁读数 pv=`0.1<small> / 24 GB</small>`（100/1024=0.0977→toFixed(1)=0.1；24576/1024=24 ✓ 数值账自洽）；缺数降级经 `__memdrop` 开关喂缺→ pv=`–`。既有 `_NODE_SMOKE` 桩 fixture（:180）未动（0 deletions 辅证）。

## 三、③ 七条复核读数（本席亲跑）

- **③-1**：`git diff --name-only b3f71c6`＝6 文件＝声明闭集五文件＋`.collab/returns/ENGINE-RETURN-OPS-1206-GPUSPLIT.md`；票面 verbatim 命令现读＝**1**＝回流件登记笔（921f270 主理登记笔，归因照登沿 GPUDEDUP/MONFE 先例）；票 ANCHOR..开端两笔票本体（03eee0c/81374e4）在闭集内 ✓ 不构成红项
- **③-2 静态锁六枚**：`"GB 显存"`＝**0**／`"显存利用率"`＝**1**／`grep -cF 'parts.push(`${(g.mem_used_mib'`＝**0**／`grep -c "g.mem_used_mib"`＝**1**／pv verbatim `<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>`＝**1**／`sp2`＝**3**（改前对钉值 3→改后 3 零增）——全合 ✓
- **③-3**：主套 72/72 退出码 **0**，逐名 PASS 如上 ✓
- **③-4**：四套回归 46/46、18/18、6/6、15/15 退出码均 0 ✓
- **③-5**：`git diff b3f71c6 -- gateway/ monitor/monitor_ext.py monitor/monitor.css monitor/ext.js monitor/monitor.html | wc -l`＝**0**（css diff=0 坐实规格件零改动判定）✓
- **③-6**：monitor.js 与 selftest_monitor.py 逐件 noBOM＋CRLF＋无混行尾断言退出码均 **0** ✓
- **③-7**：rev17k 计数＝**1**（未 bump）✓
- 写入清单对账：四文件 bytes/sha256 现读＝回流§二申报值逐字相符（monitor.js 53,218／`4ab0c0f5…`；selftest_monitor.py 75,612／`e919470b…`；CHANGELOG 62,865／`c4321f1f…`；MANIFEST 119,923／`cb8bfbe7…`）✓
- `git show --name-only`：6c04404 仅触 monitor.js＋selftest_monitor.py；03201db 仅触 CHANGELOG＋MANIFEST——两笔均挂票号，写集＝声明闭集子集 ✓

## 四、位点自证

`git status --porcelain` 代码/tests 面＝0 行（被测即已提交面）；本席验收时点 HEAD＝`921f270`（含两施工笔链）；`git status -sb`＝ahead 3（两施工笔＋回流登记笔未 push＝回流申报「未 push＝推送归主理」相符，发布态签留节点5 现读）。

## 哈希链

- 票 `104dd17bc53409b4950c4ec859ead3801f04f79dc51d956bf4cbd646ed922bab`
- ← 回流 `6cbdd99f145949976ef654a42cd94bcc0bf40f5847be0be2a02c6eb51f371e07`（本席现读实算）
- ← 本件 sha256：见落盘实算（随投递消息报值）

签字声明：**QA充分性签：OPS-1206-GPUSPLIT**（测试面充分：新锁五枚逐名在册＋既有断言零改动坐实）；**QA审计签：OPS-1206-GPUSPLIT（commit 6c04404）**（回流申报与验收实体一致性：§二两申报项证实＋§三读数逐项对账一致）——节点3→4 迁移闸本席面通过，零红项。

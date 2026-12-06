# ENGINE-RETURN-OPS-1206-GPUSPLIT · 完工回流件（回流四型之「完成」）

- 席位：工程师（software-team-engineer-3）· 日期 2026-12-06
- 票：`OPS-1206-GPUSPLIT`（票现态 v2，sha256 实算 `104dd17bc53409b4950c4ec859ead3801f04f79dc51d956bf4cbd646ed922bab`，前 8 位 `104dd17b` 与派发登记一致；票体零触碰）
- 租约 hash：`60bf2b9d861a6b5a1881458fcd771eca910450590e22115199744bd8e63a69c3`（path_globs 内写盘，越界零发生、deny 零触发）
- commit：`6c04404`（S-1/S-2/S-3 施工笔：monitor/monitor.js＋tests/selftest_monitor.py）＋ `03201db`（S-4 登记笔：CHANGELOG.md＋MANIFEST.md 2.35 节）；信息均挂票号 OPS-1206-GPUSPLIT；未 push＝推送归主理
- 开端 HEAD（本席施工起笔实测）：`81374e4`；票 ANCHOR＝`b3f71c6`，`b3f71c6..81374e4` 仅两笔＝本票票本体登记笔（`03eee0c` v1 建票＋`81374e4` v2 修票）＝主理登记笔归因照登（沿 GPUDEDUP/MONFE 先例）；靶面 `git diff b3f71c6..81374e4 -- monitor/monitor.js monitor/monitor.css tests/selftest_monitor.py | wc -l`＝**0**（规格件行号有效坐实）。开端 `git status --porcelain`＝0 行。

## 一、改动 verbatim（前后行）

**S-1 · monitor/monitor.js cardHtml 骨架（:116-122 段）**：骨架双列条件参数化，`-sp2` 组条件行零变（文件内 `\u2013` 为字面转义写法，改后逐字保留，cat -A 复核）：

```
改前：    const o = opts || {};
          const speed = o.speed
            ? `<div class="speed-values">
                 <div>…id="${id}-s">解码</span></div>
                 <div class="speed-prefill">…id="${id}-ps">预填充</span></div>
               </div>`
            : …
改后：    const o = opts || {};
          const twoCol = o.speed || o.splitValue;
          const speed = twoCol
            ? `<div class="speed-values">
                 <div>…id="${id}-s">${o.speed ? "解码" : ""}</span></div>
                 <div class="speed-prefill">…id="${id}-ps">${o.speed ? "预填充" : esc(o.splitLabel || "")}</span></div>
               </div>`
            : …（默认支零动）
```

`o.speed` 卡片输出与现串逐字相等（「解码」「预填充」经条件式保留原字面）；`speed-values`/`speed-prefill` 类名、`-v/-s/-pv/-ps` 槽 id 形制、`\u2013` 初始值全部沿用。

**S-2 · monitor/monitor.js renderGpus 改点**：

(1) ensure 行改后：`ensure(host, id, cardHtml(id, "gpu", label, { icon: "gpu", splitValue: true, splitLabel: "显存" }));`

(2) `-v` 写入块（零触碰，含 `height:20px` 徽章）之后新增两行（条件＋模板＋缺数降级三元合并单行＝A-4）：

```
      const pv = $(id + "-pv");
      if (pv) pv.innerHTML = (g.mem_used_mib != null && g.mem_total_mib) ? `${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>` : "\u2013";
```

(3) 删 parts 显存段两行（`if (g.mem_used_mib != null && g.mem_total_mib)` ＋ `parts.push(...GB`)；删后 parts 首段＝显存利用率。`-ps` 标签经骨架静态值承载（renderGpus 不动态写 `-ps`）；`-s`、`drawSpark`、parts 其余段零触碰。

**S-3 · tests/selftest_monitor.py 新增锁（既有断言零改动）**：静态锁三枚（名字锁定沿票 S-3）＝`gpu split-value skeleton (splitValue opts, no sp2)`（含 sp2 行计数改前对拍值 3 钉死）／`gpu old mem segment in parts gone`／`gpu mem value rides pv slot`（pv 模板 verbatim＋`g.mem_used_mib` 行计数＝1 grep -c 语义）。node 行为锁两枚（新立独立 harness `_GPUSPLIT_SMOKE`，桩 fixture mem_used_mib:100/mem_total_mib:24576/util:5/mode MCDM）＝`gpu card mem value rides main row (right-aligned)`（`-pv` 含「0.1」「/ 24 GB」；`-v` 含「5」「MCDM」；`-s` 含「显存利用率」且不含「/ 24 GB」）＋缺数降级辅锁（独立 rec，票面许可形制：mem_used_mib 缺席拍 → `-pv`＝`\u2013`、`-v` 正常）。总数 67→**72**。

**S-4 · CHANGELOG.md＋MANIFEST.md 登记**：CHANGELOG 倒序置顶新增 `## gpu-card-layout (2026-12-06) · OPS-1206-GPUSPLIT` 节（一句话摘要，不占 rev 号）；MANIFEST 第二节新增 `### 2.35 OPS-1206-GPUSPLIT：监视页显卡卡显存读数迁主数据行右列（2026-12-06 · 维护票·微档 · 不占 rev 号 · 网关代码零改动）` 同拍登记节（节号沿 2.34 GPUDEDUP 顺延）。`GATEWAY_VERSION` 不 bump。

## 二、写入清单（字节数＋sha256 前→后；前值＝ANCHOR `b3f71c6` 面实算，靶面零漂移坐实前值＝开端值）

| 文件 | 字节 前→后 | sha256 前→后 |
|---|---|---|
| `monitor/monitor.js` | 52066 → 53218 | `225c8212…1af297e8` → `4ab0c0f56d64c9dc531b97b6cee7dc26042c5c1bf5ec7119a0327231b7d4044d` |
| `tests/selftest_monitor.py` | 64858 → 75612 | `30124fac…e81a3dc3` → `e919470b4aa48b095c066156cb4f68def45698c6793af18ac2857c53152b638a` |
| `CHANGELOG.md` | 61917 → 62865 | `18858e82…b07c995d` → `c4321f1f1c8f6a8b5ed809477dd44123aa4ca3c3799f8f29f99c3b3581aca143` |
| `MANIFEST.md` | 117196 → 119923 | `8735610c…3f83469c` → `cb8bfbe76742ae198631e3fb81cf8ac0b8afc9e34ba0528a5b258219bfc44c28` |

## 三、③ 七条验收读数（回执自测·命令原文＋读数·完工当轮实跑）

1. **闭集核验**：`git diff --name-only b3f71c6 | grep -vE '^(monitor/monitor\.js|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-GPUSPLIT\.md)$' | wc -l` ＝ **0** ✓（diff 面＝四施工件＋票本体＝两枚主理登记笔归因照登）
2. **静态锁五枚**：`grep -c "GB 显存" monitor/monitor.js` ＝ **0** ✓；`grep -c "显存利用率"` ＝ **1** ✓；`grep -cF 'parts.push(`${(g.mem_used_mib'` ＝ **0** ✓；`grep -c "g.mem_used_mib"` ＝ **1** ✓；`grep -cF '<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>'` ＝ **1** ✓；辅 `grep -c "sp2"` ＝ 改前实跑 **3** → 改后 **3**（零增对钉）✓
3. **主套全绿＋行为锁**：`python tests/selftest_monitor.py` 末行 **72/72 PASS**（≥68 ✓），退出码 **0** ✓；逐名 PASS：`gpu split-value skeleton (splitValue opts, no sp2)`（sp2lines=3）／`gpu old mem segment in parts gone`（memutil-lines=1）／`gpu mem value rides pv slot`（memlines=1 pvtpl=True）／`gpu card mem value rides main row (right-aligned)`（pv=`0.1<small> / 24 GB</small>`、v 含 `5<small>%</small>`＋MCDM 徽章、s 含「显存利用率」无「/ 24 GB」）／`gpu pv falls back to en-dash when mem data missing`（pv=`–`）
4. **四套核心回归全绿**：proxy **46/46** / gateway_status **18/18** / registry **6/6** / daily_report **15/15**，退出码均 0 ✓；辅套 watchdog `RESULT: 35 passed, 0 failed` 退出码 0（旁证）✓
5. **后端与邻面零触碰**：`git diff b3f71c6 -- gateway/ monitor/monitor_ext.py monitor/monitor.css monitor/ext.js monitor/monitor.html | wc -l` ＝ **0** ✓（css diff＝0＝规格件「预期零改动」判定坐实）
6. **编码守卫**：`python -c "…noBOM＋CRLF＋无混行尾断言…"` 对 `monitor/monitor.js` 与 `tests/selftest_monitor.py` 各跑，退出码均 **0** ✓；登记两件复核＝CHANGELOG BOM 保持仅 1 枚起始 BOM、MANIFEST noBOM 保持，均全 CRLF 无混行尾 ✓
7. **版本锁**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1** ✓（不 bump）

## 四、链与自查

- 链衔接：单 pathspec add 紧邻 commit 两笔（monitor.js→tests/selftest_monitor.py 一笔；CHANGELOG.md→MANIFEST.md 一笔）；无 add -A、无 amend、无 --no-verify；commit message 挂票号；未 push（主理冻结）。
- 完工后 `git status --porcelain`＝仅本回流件一枚未跟踪（登记落位归主理程序，沿 GPUDEDUP 先例 `01c3e58` collab 笔归主理侧）。
- `.scratch/` 自查：本票未产生临时工作物，`.scratch/OPS-1206-GPUSPLIT/` 不存在；`.scratch/` 其余条目（bootlink/T-capabilities/intake 两件/lnkfix）均为他票/主理既有物，零触碰。
- 异常与阻塞：零。全程无越界写、无 deny 触发、无测试红。

## 五、如实申报（偏离与施工注记）

1. **node 行为锁桩形制**：票面许可「桩面若需元素级 `-pv` 存取，属 tests/** 闭集内合法桩补」——本席未改既有 `_NODE_SMOKE` 桩，另立独立 harness `_GPUSPLIT_SMOKE`（沿 GATE/cadence harness 先例）；既有断言与三既有 harness 期望零改动（67 基线枚枚全绿）。缺数降级辅锁采独立 rec 形制（票面许可两形制之一）。
2. **Edit 工序注记**：monitor.js 内 `\u2013` 为字面转义序列，工具层 JSON 传输会将其解为实际 en-dash 致精确匹配失败；本席以「绕开转义序列分段编辑」完成（每段均不含 `\u2013`），改后以现读＋cat -A 复核骨架逐字＝票面 S-1 verbatim、`\u2013` 转义原样保留。内容零偏离。
3. ③-2 六枚计数与主套内嵌静态锁（sp2 行计数＝3）＝改前对拍后双钉（开工先跑对拍读数：sp2=3/g.mem_used_mib=2/其余沿票面预期），改后全部落票面期望值。

—— 工程师席 software-team-engineer-3 · OPS-1206-GPUSPLIT 完工回流 · 2026-12-06

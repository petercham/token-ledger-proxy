# OPS-1206-GPUOVERFLOW 监视页显卡卡右列溢出修复（维护票·微档·施工票通道·纯 css）

## 票头（登记区）

- 票 ID：`OPS-1206-GPUOVERFLOW`
- 票名：/monitor 显卡卡主数据行右列（大数字＋「 / N GB」小字）溢出卡片边界——纯 css 字号阶梯＋间距适配，js 零触碰
- 票型：**维护票（微档·L3 载体＝施工票通道）**——缺陷修复票，缺陷由已闭合的 OPS-1206-GPUSPLIT 改版引入
- 来源＝人类输入 INTK-0057（产品需求类，B1 已登记；sha256＝`9169e1d1474d5a2043afdc34fc4e38a16c382b29bae84c41b38d4391e4a647e4`，本席当轮 `sha256sum .scratch/intake-20261206-gpuoverflow.txt` 实跑校验一致）。用户原话＝「60.8 / 72 GB 的 72 GB 全都出了格子了……」；输入件现读全文一行＝「监视页显卡卡改版（OPS-1206-GPUSPLIT 上线后）右列溢出：主数据行右列『60.8』大数字＋『/ 72 GB』小字整体超出卡片格子边界（用户截图描述：72 GB 全都出了格子了）。需修复右列宽度/字号适配，使大数字＋单位小字完整落在卡片内。」视觉方向用户原话已定＝不溢出且不破坏案二双列语义（主理派工指令在册）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`00afac8`（`git rev-parse --short HEAD`）；`git status --porcelain | wc -l`＝**0**；GPUSPLIT 改动链＝`6c04404`（`git log -1 -- monitor/monitor.js` 现读）。基线五套（当轮实跑，退出码均 0）：selftest_monitor **72/72**、selftest_proxy **46/46**、selftest_gateway_status **18/18**、selftest_registry **6/6**、selftest_daily_report **15/15**。编码守卫现跑：monitor.css 与 tests/selftest_monitor.py 均 noBOM＋全 CRLF（python 断言式退出码 0）。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**4**（monitor/monitor.css、tests/selftest_monitor.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中（沿 GPUSPLIT/GPUDEDUP 先例四文件面）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **零对外契约变更**：/ext.json、/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 键面与形态零改；css 为纯表现层，/monitor.css 路由与 Content-Type 零动（selftest 既有锁 :354-358、:1332-1334 在场）。
2. **口径已裁**：样张方向由用户原话裁定（不溢出＋双列语义不破坏）；机制两择一属技法面，本席裁纯 css（A-1）；字号阶梯数值本席按宽度预算算式自裁（A-3）。候裁 0 枚。
3. **可机械验收**：③节＝闭集核验＋js 零触碰 diff＝0＋css 规则级 verbatim 锁＋主套（新 css 锁断言）＋四回归＋邻面 diff＝0＋编码锁＋版本锁。
4. **不触真源**：monitor_ext.py 零触碰；monitor.js 整件零触碰（本票最大禁动面）；波形 util 语义零触。

### 影响面分析必答栏

- 装载面变化：仅 monitor/monitor.css 追加三条显卡卡专属规则（:177 之后）；monitor.js / monitor.html 装载零变化；css 随反代换脑生效（与 js 同静态资产路径）。
- 用户会话面变化：/monitor 显卡卡右列大数字字号上限 32px→22px（下限 20px→18px，vw 刻度 2.2→1.9）、右列单位 small 14px→12px 且 margin 4px→2px、显卡卡两列间距 12px→8px；数字与单位文本内容零变。
- 反例枚举（明确不影响面）：①速度卡/CPU 双插槽卡/其余全部卡——判据＝新规则选择器含 `[data-mx-section="gpu"]`，非显卡卡 `data-mx-section` 取值非 "gpu"（骨架 :125 `data-mx-section="${section}"` 现读，section 按卡种传值），选择器结构上不匹配＝零命中；辅证＝`grep -c 'clamp(20px,2.2vw' monitor/monitor.css` 改前后均＝**1**（:177 共享规则未动）＋`.st-metric__value small{font-size:var(--st-fs-md)...`（:122）verbatim 未动；②GPUSPLIT 三枚静态锁与 node 行为锁——判据＝monitor.js 整件 diff＝0（③-2），既有锁面逐字不重排；③/ext.json 输出零变——monitor_ext.py diff＝0（③-6）。

---

## 票体四字段（自包含）

### ① 目标

修复显卡卡主数据行右列溢出：右列大数字（如 `60.8`）＋单位 small（` / 72 GB`）在任何卡宽下完整落在卡片格子内，双列结构（左 util%＋徽章／右显存大数字＋单位＋「显存」标签）语义零破坏。机制＝**纯 css**：对显卡卡（属性选择器 `[data-mx-section="gpu"]`）右列施加字号阶梯＋单位缩字＋列间距收紧三条规则；monitor.js 零触碰。

### ② 规格

#### ②-0 溢出根因取证（起草席当轮现读·行号钉死）

1. `monitor/monitor.js:121`＝右列骨架 `<div class="speed-prefill"><span class="st-metric__value" id="${id}-pv">…`（GPUSPLIT 后现值）；`:483`＝ensure opts `splitValue: true, splitLabel: "显存"`；`:489`＝pv 写入模板 `${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>`——右列内容＝大数字＋8 字形长单位（「 / 72 GB」）。
2. `monitor/monitor.css:119`＝`.st-metric__value{…white-space:nowrap}`＝数字与单位恒一行，**不可折行**；
3. `:174`＝`.speed-values{display:flex;justify-content:space-between;gap:var(--st-s-3)}`＋`:175`＝`> div{…min-width:0}`＝flex 项可被压到内容宽度之下（溢出直接外溢卡框＝用户所见「全都出了格子了」的溢出通道）；
4. `:177`＝`.speed-values .st-metric__value{font-size:clamp(20px,2.2vw,var(--st-fs-stat))}`＝刻度是 **vw（视口）不是卡宽**：1920px 视口下 2.2vw=42px→钳到上限 **32px 恒满档**，与卡宽无关；
5. `:172`＝`.metrics{…grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}`＋`:173`＝`.metric-card{padding:var(--st-s-4) var(--st-s-5)}`＝最窄卡内容宽＝280−2×20＝**240px**；多卡行（用户真机多卡＋合计读数 60.8/72 GB）时每行卡数多、单卡贴近 280px 下限；
6. 宽度对账（＝E-估算级：字体度量按 0.55em 数字步进保守估，非浏览器实测；本票机械判据不依赖此算式，见 A-3 证据登记）：右列 32px 大数字「60.8」≈70px＋small 14px「 / 72 GB」≈60px＋margin 4px≈134px；左列「util%＋MCDM 徽章」≈130px；合计＋gap12 ≈ **276px > 240px**＝溢出成立。
7. 现读锁面在场：`tests/selftest_monitor.py:515-539`＝GPUSPLIT 三枚静态锁（pv 模板 verbatim `:516/:535`、sp2 行计数＝3 `:522-523`、`g.mem_used_mib` 行计数＝1 `:536`）；`:509`＝对齐锚锁 substring `min-height:var(--st-fs-stat);white-space:nowrap}`；`:1103-1221`＝`_GPUSPLIT_SMOKE` node 行为锁——js 零触碰前提下全部天然保持。

#### ②-1 声明闭集（本票唯一可写仓内面）

```
monitor/monitor.css                        (S-1 三条规则追加)
tests/selftest_monitor.py                  (S-2 新增 css 规则锁；既有断言零改动)
CHANGELOG.md                               (S-3 登记节)
MANIFEST.md                                (S-3 登记节)
.collab/tickets/OPS-1206-GPUOVERFLOW.md    (本票本体，登记面，不计施工验收 diff 面)
```

其余全部不入闭集零触碰，含：`monitor/monitor.js`（**纯 css 路线＝js 整件 diff＝0 硬门**）、`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`。

#### ②-2 禁动面

- `monitor/monitor.js` 整件 diff＝0（③-2 机检）——GPUSPLIT 语义段/renderGpus 数据行/cardHtml 骨架零动由整件零触碰覆盖。
- `gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg` diff＝0（③-6）。
- css 现读既有规则零改动：`:119`（nowrap＋32px 恒高行锚）、`:122`（共享 small 规则）、`:172`（grid minmax 280）、`:174-176`（共享 flex 规则）、`:177`（共享 clamp）＝只**追加**不改写既有行；辅锁＝③-3 对 `clamp(20px,2.2vw`、`:122` verbatim、`:119` 锚 substring 三处计数钉死。
- 新规则不得引入新类名（js 零触碰下无新类可挂）；不得新增 `white-space:normal`（现读计数＝0 保持＝③-3）；不得新增折行/省略号/裁剪机制（A-5）。

#### ②-3 逐条施工规格

**S-1 monitor.css 追加三条规则·插入位置＝现读 :177（`.speed-values .st-metric__value{…}`）之后**：

```
/* OPS-1206-GPUOVERFLOW：显卡卡右列＝大数字＋「 / N GB」长单位，:177 的 2.2vw 是视口刻度非卡宽刻度，
   1920px 屏恒满档 32px；最窄卡（280px 格，内容宽 240px）装不下数字＋单位＋左列之和，nowrap 下外溢卡框。
   修法＝仅对显卡卡（data-mx-section="gpu"）右列降字号阶梯＋缩单位＋收列间距；速度/CPU 等卡选择器不匹配零影响。
   宽度预算见票 A-3（E-估算级）：右列 ≈93px＋左列 ≈130px＋gap 8px ≈ 231px ≤ 240px。 */
.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}
```

纪律：三行 verbatim 逐字落笔（③-3 逐行 grep -F 锁）；只追加、既有行零改写；`speed-values`/`speed-prefill` 为骨架既有类（js:119/:121），选择器链经 `.speed-values` 祖先限定＝不会命中波形 `<g class="speed-prefill">`（js:132）。插入块注释与规则同段，CRLF 行尾沿全件口径（③-7 编码守卫）。

**S-2 tests/selftest_monitor.py 新增锁（判据主体·名字锁定·插入位置＝现读 :539 GPUSPLIT 锁块之后）**：

- 新增 rec（名＝`gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)`）：对既有 `css = m.answer("/monitor.css")` 响应体做三条 verbatim bytes 断言（S-1 三行逐字）＋`css[0].count(b'data-mx-section="gpu"]') == 3`；失败详情串带各断言现值（沿既有 rec 形制）。
- 既有断言零改动：GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁（:354-358）、对齐锚锁（:502-514）全部保持（js/css 既有行未动＝天然绿）。

**S-3 `CHANGELOG.md`＋`MANIFEST.md` 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## gpu-overflow-fix (2026-12-0x) · OPS-1206-GPUOVERFLOW`）＝一句话摘要：修显卡卡右列（显存大数字＋「 / N GB」单位）溢出卡框——css 三规则仅作用显卡卡（右列字号阶梯 22px 上限、单位 small 12px、列间距 8px），js 零触碰、契约零变、速度/CPU 卡零影响。MANIFEST 第二节加同拍登记节。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `00afac8`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only 00afac8 | grep -vE '^(monitor/monitor\.css|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-GPUOVERFLOW\.md)$' | wc -l` ＝ **0**（主理登记笔在场则逐枚归因照登沿先例）。
2. **js 零触碰硬门**：`git diff 00afac8 -- monitor/monitor.js | wc -l` ＝ **0**。
3. **css 规则级锁（verbatim 逐行＋计数）**：
   - 三条新规则逐行 `grep -cF` ＝ 各 **1**：
     `grep -cF '.metric-card[data-mx-section="gpu"] .speed-values{gap:var(--st-s-2)}' monitor/monitor.css`
     `grep -cF '.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{font-size:clamp(var(--st-fs-lg),1.9vw,22px)}' monitor/monitor.css`
     `grep -cF '.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value small{font-size:var(--st-fs-xs);margin-left:2px}' monitor/monitor.css`
   - `grep -c 'data-mx-section' monitor/monitor.css` ＝ **3**（起草实跑改前＝0＝选择器独占无撞车；只允许这三处）。
   - 既有规则未动三枚：`grep -c 'clamp(20px,2.2vw' monitor/monitor.css` ＝ **1**（改前实跑＝1）；`grep -cF '.st-metric__value small{font-size:var(--st-fs-md)' monitor/monitor.css` ＝ **1**；`grep -cF 'min-height:var(--st-fs-stat);white-space:nowrap}' monitor/monitor.css` ＝ **1**（:509 锚 substring 不破坏）。
   - 折行机制未引入：`grep -c 'white-space:normal' monitor/monitor.css` ＝ **0**（改前实跑＝0）。
4. **主套全绿＋新锁**：`python tests/selftest_monitor.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥73**（72 基线＋≥1 新锁；新断言名逐名 PASS 贴原始输出，含 `gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)`）。
5. **四套核心回归全绿**：`python tests/selftest_proxy.py` ＝ **46/46**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；退出码均 0。
6. **后端与邻面零触碰**：`git diff 00afac8 -- gateway/ monitor/monitor.js monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor-sprite.svg | wc -l` ＝ **0**。
7. **编码守卫**：`python -c "raw=open('monitor/monitor.css','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**（起草实跑基线该件 noBOM＋全 CRLF 已过；selftest_monitor.py 同款逐件）。
8. **GATEWAY_VERSION 不 bump**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（辅检；主判据＝③-6）。
9. **非机械判据（如实申明·不入机械闸）**：真机肉眼确认（用户 5090 多卡实机截图＝溢出消除＋双列语义保持）由主理程序安排人类核验；机械面＝③-1..8 全绿即施工验收，人类核验＝发布收口环节。

### ④ 边界约束

- **票间关系**：本票＝OPS-1206-GPUSPLIT（已闭合）引入缺陷的维护修复票；js 零触碰＝GPUSPLIT 全部锁面（静态三锁＋node 行为锁）天然保持，不构成回改；与 GPUDEDUP/MONFE 零交叠。
- **契约红线**：纯表现层；/ext.json 键面零触（monitor_ext.py diff＝0 机检）；单位文案「 / N GB」与 pv 模板串零动（js diff＝0 覆盖）；YAGNI 不入本票＝容器查询（container queries）、卡宽 minmax 全局调、GiB 名目更正、全卡型溢出普查防修。
- **已知边界（如实登记）**：字号阶梯按「四位大数字＋8 字形单位」宽度预算（A-3）；若未来出现五位读数（总显存 ≥100 GB）在 280px 最窄格仍可能贴边——命中即回流件另票（真实多卡组合总显存 ≤96 GB＝四位读数域内），本票不预修。
- **运行面**：零重启依赖——monitor.css 随反代换脑生效；测试不触在岗 8080/8787。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-GPUOVERFLOW/`，完工前清零；单一工程师席新鲜实例、同席禁多实例。
- **链衔接与程序**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；message 挂票号。主理程序＝本票完整走 1→2→3（接收签→设计交付签→租约签注发租派工）。
- **交付与回执**：完工回执先行＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③-1..8 读数＋`.scratch/` 自查；落位由主理人程序定。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`monitor/monitor.css`、`tests/**`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-GPUOVERFLOW.md`
- deny_globs：`monitor/monitor.js`、`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_monitor.py` 全绿退出码 0（≥73/73）＋③-5 四套回归全绿＋③-2 js diff＝0＋③-6 后端/真源/退役面 diff＝0——测试环境判据，不依赖换脑、不依赖在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜机制裁＝纯 css（不采 js 参数化字号）**：js 路线＝改 cardHtml/renderGpus 传内联字号或骨架参数化——直接撞 GPUSPLIT 已锁面（pv 模板串 verbatim 锁 selftest:516/:535、`g.mem_used_mib` 行计数＝1 锁），锁要重做、改动面扩大到 js 语义段；且字号数值进代码＝魔法数进逻辑层。css 路线＝js 整件 diff＝0，GPUSPLIT 锁面（静态＋node）天然保持，改动只在表现层追加三条规则，不回归速度卡由属性选择器结构保证（不匹配即零命中，无需逐卡断言）。按最小改面＋不回归原则裁 css；js 路线的锁重做成本记档＝若日后翻案须先补锁再动 js。
- **A-2｜作用域＝`[data-mx-section="gpu"]` 属性选择器（不采新类名）**：js 零触碰下无新类可挂；骨架 :125 已有 `data-mx-section="${section}"` 属性钩子，显卡卡取值 "gpu"（js:483 section 参数现读）。现读 `grep -c 'data-mx-section' monitor/monitor.css`＝**0**、monitor.html＝**0**＝选择器独占无撞车；速度/CPU/其余卡 section 取值非 "gpu"＝结构上零命中。
- **A-3｜字号阶梯数值＝上限 22px／下限 var(--st-fs-lg)(18px)／vw 刻度 1.9／单位 12px＋margin 2px／gap 8px**：由宽度预算算式推得（②-0-6：右列目标 ≈93px＝22px×0.55em×4 字形 48px＋12px 单位 43px＋margin 2px；左列 ≈130px 未动；gap 8px；总 ≈231px ≤ 240px 最窄内容宽，余量 ≈9px）。上限不取 24px（--st-fs-xl）＝预算仅差 5px 不贴最窄格；下限取令牌 --st-fs-lg；22px 为令牌阶梯外数值（介于 lg18 与 xl24），系于预算算式——**证据登记：该算式＝E-估算级**（字体度量 0.55em 保守估，非浏览器实测；机械判据不含布局计算，真机人类核验③-9 兜此估）。推翻路径＝回流件贴实测宽度改数值，票面其余零动。
- **A-4｜不改文本内容/结构**：「 / N GB」单位串、pv 槽、`-ps` 标签「显存」全部零动（GPUSPLIT 案二双列语义保持＝用户原话「不破坏案二双列语义」直接兑现）；只动表现层字号/间距。
- **A-5｜折行/省略号/裁剪三备选均弃**：折行（white-space:normal）＝撑破 :117-119「大数字行恒占 32px」跨卡小字对齐锚（该锚有 :509 锁与历史 hotfix 注释在册）＝破坏对齐语义；省略号/裁剪（text-overflow/overflow:hidden）＝丢读数数字＝违「完整落在卡片内」验收原话；grid minmax 280→更大＝全局布局改动波及所有卡＝超本票闭集与最小改面。
- **A-6｜新断言名**＝`gpu right column overflow fix: gpu-scoped font ladder + compact unit (css)`；单 rec 承载三条 verbatim＋计数锁（沿 GPUSPLIT 单 rec 多断言形制）。
- **A-7｜GATEWAY_VERSION 不 bump**：css 属静态资产内容维护，网关代码零改动（沿 GPUSPLIT「前端渲染面维护不占 rev 号」先例）；③-8 辅检钉 rev17k。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- 0 枚（视觉方向用户原话已定＝不溢出且不破坏案二双列语义；机制与数值属技法面＝本席 A-1/A-3 自裁；票面无遗留未裁面）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（纯表现层缺陷修复，无新机制/新状态引入——css 规则非状态机机制）；三域归属＝仓机制层（前端表现层）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝缺陷修复类输入，产品闸不适用＝用户原话即验收样张（主理派工指令「视觉方向用户原话已定」在册；沿 GPUDEDUP 缺陷维护票先例不开产品规格件）；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝机械判据③-3/③-4＋非机械真机核验③-9 两段在岗；投递前对账槽行＝不适用（本票工件不引用 claim 登记表实例件——A-3 宽度预算属票内自算主张，已就地标 E-估算级）。

## 可施工性判定（架构席自评）

- 挂点实读在册：根因六行取证（②-0，全部当轮现读行号 verbatim）；插入位＝css 现读 :177 之后（该行 verbatim 已在取证行 4）；tests 插入位＝现读 :539 GPUSPLIT 锁块之后；`css = m.answer("/monitor.css")` 变量在场现读 :354；改前对拍计数实跑＝`data-mx-section`(css) 0、`clamp(20px,2.2vw` 1、`white-space:normal` 0、`min-height:var(--st-fs-stat);white-space:nowrap}` 1、编码守卫两件 ok、基线五套 72/46/18/6/15。
- 判别力自评：③-2/③-6 对「动了 js/后端」判红；③-3 verbatim 三枚对「规则走样」、计数锁对「选择器扩面/既有规则被改写/引入折行」判红；③-4 新断言对「规则未落/字节级走样」判红（响应体级＝与浏览器实际下发同面）；③-1 对越领地判红；③-7 对编码走样判红。
- 未实跑面（留施工/QA/人类）：浏览器计算布局无 harness＝数值贴边风险由 A-3 预算＋③-9 人类核验双兜；新断言 bytes 逐字比对属 tests/** 闭集内常规。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1206-GPUOVERFLOW v1 · 开端 HEAD 实测 `00afac8`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

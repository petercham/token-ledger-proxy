# OPS-1206-GPUSPLIT 监视页显卡卡显存段双列版式改版（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`OPS-1206-GPUSPLIT`
- 票名：/monitor 显卡卡显存读数升主数据行右列（速度卡同款双列结构），副行删显存段
- 票型：**维护票（微档·L3 载体＝施工票通道）**
- 来源＝人类输入 INTK-0045（产品需求类，B1 登记 ledger.jsonl 第 45 笔 seq45，sha256＝`3ae1275ad4d477f388e21b6f71fa46c7aac57245c5f2d4c3905b599b117c8678` 现读校验一致，输入件 `.scratch/intake-20261206-gpuemph.txt`）；产品规格件 `.collab/drafts/PRD-20261206-GPU-CARD-LAYOUT.md`（sha256＝`b9b1874ec019da286c695ebd988da43f0e9170a27bf175f14166789ab7cde271`，14,312 字节，本席现读全文）。本席＝案二（双列）采纳，机制取规格件倾向 (b)（见 A-1）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`b3f71c6`；`git status --porcelain`＝空；NO_INDEX_LOCK。规格件基线＝`a6baf31`，`git diff a6baf31..b3f71c6 -- monitor/monitor.js monitor/monitor.css | wc -l`＝**0**＝规格件行号（cardHtml :115-135、renderGpus :468-511、parts :488-489）在 ANCHOR 现值上有效。主理违例登记件 `.collab/returns/HOST-NOTE-20261206-LEAD-WRITE-ATTEMPT.md` 在册＝monitor.js 工作树现值＝链上基线未污染（git status 空坐实）。基线五套（当轮实跑，退出码均 0）：selftest_monitor **67/67**、selftest_proxy **46/46**、selftest_gateway_status **18/18**、selftest_registry **6/6**、selftest_daily_report **15/15**。
- 起草席位／修票权席位：架构席
- 修订记录：**v2**（主理派工指令「候裁 0 枚为目标」：原 H-1 标签视觉项转本席自裁 A-7 采规格件默认值；票体①②③与租约段零动）；v1（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**4**（monitor/monitor.js、tests/selftest_monitor.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中（沿 OPS-1206-GPUDEDUP 先例四文件面）。
- 入线四词预核＝本仓无该词表放行登记在册（沿 MONFE/GPUDEDUP 先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **零对外契约变更**：/ext.json 键面与形态零改（mem_used_mib/mem_total_mib/mem_util 真源 monitor_ext.py 零触碰）；/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 零触碰。
2. **口径已裁**：版式样张由 INTK-0045 原话＋规格件④案二裁定；机制两择一属技法面，本席裁 (b)（A-1）；标签视觉项 v2 起本席自裁 A-7（采规格件默认值），候裁清零。
3. **可机械验收**：③节＝静态锁五枚＋主套（含 node 行为锁）＋四回归＋css diff＝0＋编码锁＋版本锁。
4. **不触真源**：monitor_ext.py 零触碰；波形 util 语义零触（规格件⑦ YAGNI 边界沿用）。

### 影响面分析必答栏

- 装载面变化：monitor.js 装载路径零变化（随反代换脑生效）；变化＝cardHtml 骨架新增 `splitValue` 双列分支（speed 分支既有行为零变）＋renderGpus 显卡卡 ensure opts 增两键＋新增 `-pv` 写入一行＋删 parts 显存段两行。
- 用户会话面变化：/monitor 页显卡卡主数据行变双列——左列 util%＋模式徽章（视觉零变动，结构迁入 `.speed-values`），右列右对齐大数字显存已用 GiB＋单位级小字「/ N GB」；副行首段「X / Y GB」消失，其余段原位；右列下小字标签「显存」。非显卡卡（速度/CPU/磁盘/网卡/闸/系统内存）零变化。
- 反例枚举（明确不影响面）：①速度卡与双插槽 CPU 卡——判据＝cardHtml `o.speed` 分支输出串零变（S-1 verbatim 锁内 speed 支字符串逐字保留）＋`-sp2` 波形组条件仍仅 `o.speed`；②/ext.json 输出零变——判据＝`git diff ANCHOR -- monitor/monitor_ext.py | wc -l`＝0（③-5）。

---

## 票体四字段（自包含）

### ① 目标

显卡卡显存读数从副行 parts 首段迁至主数据行右列（速度卡同款双列结构复用）：右列＝大数字 `mem_used GiB`（toFixed(1) 口径不变）＋单位级 small「 / N GB」（toFixed(0)，GB 文案沿用不改 GiB）；左列 util%＋徽章零动；缺数降级右列显「–」。机制＝cardHtml 新增 `splitValue` 选项（不产 `-sp2`）。

### ② 规格

#### ②-1 声明闭集（本票唯一可写仓内面）

```
monitor/monitor.js                       (S-1 骨架＋S-2 渲染)
tests/selftest_monitor.py                (S-3 新增锁：静态锁断言＋node 行为锁；既有断言零改动——现读确认无锁显存段模板串原文，:398-403 do-not-regress 锁不涉本改动行)
CHANGELOG.md                             (S-4 登记节)
MANIFEST.md                              (S-4 登记节)
.collab/tickets/OPS-1206-GPUSPLIT.md     (本票本体，登记面，不计施工验收 diff 面)
```

其余全部不入闭集零触碰，含：`gateway/**`、`monitor/monitor_ext.py`、`monitor/monitor.css`（规格件⑤判定＝预期零改动；css 不入闭集且 diff＝0 入③-5）、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`。

#### ②-2 禁动面

- `gateway/` 全域 diff＝0（③-5 机检）；`monitor/monitor_ext.py` diff＝0（/ext.json 真源零触）。
- `monitor/monitor.css` diff＝0（规格件③现读判定：`.speed-values` :174-177、`.st-metric__value` :119/:122 全复用，零新建类）。
- `monitor/monitor.html`、`monitor/monitor/ext.js` diff＝0。
- cardHtml 的 `o.speed` 分支输出串与 `-sp2` 组条件（仅 `o.speed`）零变（速度卡/CPU 卡回归兜底）。
- renderGpus 内 `-v` 写入块（:484-486 含 `height:20px` 徽章）、parts 其余段（:490-499）、`setSub(id+"-s")`、`drawSpark`（:501 波形 util 语义）零触碰。

#### ②-3 逐条施工规格

**S-1 cardHtml 新增 splitValue 双列支·monitor.js :115-135**：

现读（:116-122 段 verbatim）：

```
    const o = opts || {};
    const speed = o.speed
      ? `<div class="speed-values">
           <div><span class="st-metric__value" id="${id}-v">\u2013</span><span class="st-metric__sub" id="${id}-s">解码</span></div>
           <div class="speed-prefill"><span class="st-metric__value" id="${id}-pv">\u2013</span><span class="st-metric__sub" id="${id}-ps">预填充</span></div>
         </div>`
      : `<span class="st-metric__value" id="${id}-v">\u2013</span><span class="st-metric__sub" id="${id}-s"></span>`;
```

改后（骨架支条件与默认文案参数化，`-sp2` 组条件行零变）：

```
    const o = opts || {};
    const twoCol = o.speed || o.splitValue;
    const speed = twoCol
      ? `<div class="speed-values">
           <div><span class="st-metric__value" id="${id}-v">\u2013</span><span class="st-metric__sub" id="${id}-s">${o.speed ? "解码" : ""}</span></div>
           <div class="speed-prefill"><span class="st-metric__value" id="${id}-pv">\u2013</span><span class="st-metric__sub" id="${id}-ps">${o.speed ? "预填充" : esc(o.splitLabel || "")}</span></div>
         </div>`
      : `<span class="st-metric__value" id="${id}-v">\u2013</span><span class="st-metric__sub" id="${id}-s"></span>`;
```

纪律：`speed-values`/`speed-prefill` 类名、`-v/-s/-pv/-ps` 槽 id 形制、`\u2013` 初始值全部沿用；`o.speed` 卡片（速度/CPU 双插槽）输出与现串逐字相等（默认文案经条件式保留原字面）。

**S-2 renderGpus 改点·monitor.js :482/:487-489**：

(1) ensure 行（:482）现读：

```
      ensure(host, id, cardHtml(id, "gpu", label, { icon: "gpu" }));
```

改后：

```
      ensure(host, id, cardHtml(id, "gpu", label, { icon: "gpu", splitValue: true, splitLabel: "显存" }));
```

(2) 在 `-v` 写入块（:484-486）之后新增两行（`-pv` 写入＋缺数降级三元同单行——A-4 计数纪律）：

```
      const pv = $(id + "-pv");
      if (pv) pv.innerHTML = (g.mem_used_mib != null && g.mem_total_mib) ? `${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>` : "\u2013";
```

(3) 删 parts 显存段两行（现读 :488-489 verbatim，删后 parts 首段＝显存利用率）：

```
      if (g.mem_used_mib != null && g.mem_total_mib)
        parts.push(`${(g.mem_used_mib / 1024).toFixed(1)} / ${(g.mem_total_mib / 1024).toFixed(0)} GB`);
```

纪律：`-ps` 标签经骨架静态值承载（renderGpus 不动态写 `-ps`）；`-s`、`drawSpark`、parts 其余段零触。

**S-3 新增 selftest_monitor.py 锁（判据主体·名字锁定）**：

- 静态锁（对 monitor.js 响应体，沿既有 `js is not None` 锁形制）：
  - `gpu split-value skeleton (splitValue opts, no sp2)`：`splitValue: true, splitLabel: "显存"` 与 `o.speed || o.splitValue` 在场＋`sp2` 组条件串仍为 `(o.speed ?`（splitValue 不产 sp2）。
  - `gpu old mem segment in parts gone`：`parts.push(`${(g.mem_used_mib` ＝ 0；`GB 显存` ＝ 0（GPUDEDUP 锁不回归）；`显存利用率` 计数＝1。
  - `gpu mem value rides pv slot`：pv 模板串 verbatim 在场＝`${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>`；`g.mem_used_mib` 行计数（grep -c 语义）＝1（不留双份——A-4）。
- node 行为锁（既有 `_NODE_SMOKE` 桩 mem_used_mib:100/mem_total_mib:24576，util:5，mode MCDM）：
  - `gpu card mem value rides main row (right-aligned)`：显卡卡 `-pv` 文本含 `0.1` 与 `/ 24 GB`；`-v` 仍含 `5` 与 `MCDM`（左列零动辅证）；`-s` 文本含「显存利用率」且不含 `/ 24 GB`（显存段确实离副行）。桩面若需元素级 `-pv` 存取，属 tests/** 闭集内合法桩补，既有断言期望零改动。
  - 缺数降级辅锁（可选同名断言内嵌或独立 rec）：桩喂 mem_used_mib 缺 → `-pv` 文本＝`–`、`-v` 正常。
- 既有断言：现读确认 :398-411 显示基线 do-not-regress 锁（`height:20px`、`icon: "gpu"`、rev7c 标题锁）不涉本改动行，应零改动全绿。

**S-4 `CHANGELOG.md`＋`MANIFEST.md` 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## gpu-card-layout (2026-12-xx) · OPS-1206-GPUSPLIT`）＝一句话摘要：显卡卡显存读数升主数据行右列（速度卡同款双列，splitValue 机制），副行删显存段，缺数降级右列「–」；零 CSS、零契约、零 /ext.json 字段变化。MANIFEST 第二节加同拍登记节。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `b3f71c6`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only b3f71c6 | grep -vE '^(monitor/monitor\.js|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/tickets/OPS-1206-GPUSPLIT\.md)$' | wc -l` ＝ **0**（主理登记笔在场则逐枚归因照登沿先例）。
2. **静态锁五枚**：`grep -c "GB 显存" monitor/monitor.js` ＝ **0**；`grep -c "显存利用率" monitor/monitor.js` ＝ **1**；`grep -cF 'parts.push(`${(g.mem_used_mib' monitor/monitor.js` ＝ **0**；`grep -c "g.mem_used_mib" monitor/monitor.js` ＝ **1**；`grep -cF '<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small>' monitor/monitor.js` ＝ **1**（pv 槽 verbatim）＋`grep -c "sp2" monitor/monitor.js`＝**3**（sp2 面零增：定义注释外的两处引用行不变口径——以改前实跑数对钉，开工先跑对拍）。
3. **主套全绿＋行为锁**：`python tests/selftest_monitor.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥68**（67 基线＋≥1 新锁；S-3 各断言名逐名 PASS 贴原始输出，含 `gpu card mem value rides main row (right-aligned)`）。
4. **四套核心回归全绿**：`python tests/selftest_proxy.py` ＝ **46/46**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；退出码均 0。
5. **后端与邻面零触碰**：`git diff b3f71c6 -- gateway/ monitor/monitor_ext.py monitor/monitor.css monitor/ext.js monitor/monitor.html | wc -l` ＝ **0**（含 css diff＝0＝规格件「预期零改动」判定坐实）。
6. **编码守卫**：`python -c "raw=open('monitor/monitor.js','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**（实核基线该件 noBOM＋全 CRLF；selftest_monitor.py 同款逐件）。
7. **GATEWAY_VERSION 不 bump**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（辅检；主判据＝③-5）。

### ④ 边界约束

- **票间关系**：GPUDEDUP（已闭合）删尾缀「 显存」＝本票改动行前值（现读 :489 已无尾缀），两票改动居同两段但本票以现读 verbatim 贴行为准不构成回改；与 MONFE 节奏/曲线区零交叠；与 ext.js 归档退役票零交集。
- **契约红线**：/ext.json 键面零触（monitor_ext.py diff＝0 机检）；波形 util 语义零触；规格件⑦ YAGNI 全单（GiB 名目更正、显存曲线、其余卡版式统一）不入本票。
- **运行面**：零重启依赖——monitor.js 随反代换脑生效；测试不触在岗 8080/8787。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-GPUSPLIT/`，完工前清零；单一工程师席新鲜实例、同席禁多实例。
- **链衔接与程序**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；message 挂票号。主理程序注记在册＝本票建票后完整走 1→2→3（接收签→设计交付签→租约签注发租派工），勿再欠 2→3。
- **交付与回执**：完工回执先行＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③七条读数＋`.scratch/` 自查；落位由主理人程序定。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`monitor/monitor.js`、`tests/**`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-GPUSPLIT.md`
- deny_globs：`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`monitor/monitor_ext.py`、`monitor/monitor.css`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_monitor.py` 全绿退出码 0（≥68/68）＋③-4 四套回归全绿＋③-5 后端/真源/css/退役面 diff＝0——测试环境判据，不依赖换脑、不依赖在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜机制取 (b) 新增 opts `splitValue`（不采 (a) `speed:true` 复用）**：(a) 副作用＝骨架多生成 `-sp2` 波形组（:131-133），显卡卡不喂它＝空 path 组常驻 DOM；其「无害」判定规格件自标未验证＝采信它需票内赌一个未验证断言。(b) 改动面＝骨架条件参数化一处，`-sp2` 组条件零变，速度卡/CPU 卡输出逐字不变可锁。副作用面小，取 (b)；(a) 的 `-sp2` 空组副作用记档于此＝若日后有人改选 (a) 须先证空组无害并补锁。
- **A-2｜`splitLabel` 命名与承载位**：新增 opts 对 `splitValue:true`＋`splitLabel:"显存"`，标签经骨架 `-ps` 静态默认值承载、renderGpus 不动态写 `-ps`——少一处每拍写入、标签与骨架同源。
- **A-3｜缺数降级样＝`\u2013`（en-dash）**：与骨架初值同字符（现读 speed 分支 `-pv` 初始 `\u2013`）；小字缺、左列不受影响；不显示「0.0」伪装值（如实缺席口径）。
- **A-4｜计数锁语义钉死＝grep -c 行计数**：规格件「g.mem_used_mib 出现次数＝1」操作化为 `grep -c` 行计数＝1＝施工规格 (S-2(2)) 要求条件＋模板＋降级三元合并单行落笔；行计数口径下「不留双份」可机械判，出现次数口径（会＝2 因条件引用）不作判据——规格件意图（parts 不留旧段）由残留锁 `parts.push(`${(g.mem_used_mib`＝0 承载。
- **A-5｜新断言名**：node 行为锁采规格件建议名 `gpu card mem value rides main row (right-aligned)`；静态锁两名见 S-3。
- **A-6｜单位文案维持 GB**：规格件 4.2 verbatim＋⑦ 已裁（GiB 名目更正＝扩项不入本票），票面照录不再复议。
- **A-7｜右列 `-ps` 标签「显存」保留（v2 修票自裁，原 H-1 转 A）**：依据＝主理派工指令「候裁 0 枚为目标（用户原话已定样张方向）」＋规格件 4.2 默认值「规格默认带」＋用户原话「和速度卡片的结构相似」——速度卡右列带「预填充」标签行，同款结构＝标签在场才贴「结构相似」口径。若主理视觉后裁去标签＝回流件推翻此裁，修票删 S-2(1) 中 `splitLabel: "显存"` 一键（骨架 `esc(o.splitLabel || "")` 空串缺标签，其余零动）。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- 0 枚（主理派工指令「候裁 0 枚为目标·用户原话已定样张方向」在册＝原 v1 H-1 标签视觉项经修票权转本席自裁 A-7，票面无遗留未裁面）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（纯显示层版式维护，无新机制/新状态引入——splitValue 为渲染骨架参数非状态机机制）；三域归属＝仓机制层（前端渲染面）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝已过产品闸＝规格件 PRD-20261206-GPU-CARD-LAYOUT.md（产品席解析＋版式规格一件，路由建议「维护票（微档）即可，不需产品票」现读在册）；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝票内可测验收在岗（③-2 静态锁＋③-3 node 行为锁＝INTK-0045 样张「实时大数字＋单位小字右对齐」可直接判真）。

## 可施工性判定（架构席自评）

- 挂点实读在册：cardHtml :115-135 与 renderGpus :468-511 全文现读贴行（②-3 verbatim 前后对照）；`a6baf31..ANCHOR` 靶面零漂移坐实规格件行号有效；tests 桩 fixture（mem_used_mib:100/mem_total_mib:24576/util:5/mode MCDM）现读 :179-183；既有 do-not-regress 锁面（:398-411）现读不涉本改动行。
- 判别力自评：③-2 五枚对「未迁移/双份残留/speed 支被改/sp2 扩面」判红；③-3 行为锁对「右列无值/副行未删/左列被动」判红；③-1/③-5 对越领地判红；③-6 对编码走样判红。
- 未实跑面（留施工/QA）：新桩面对 `-pv` 的元素级存取（MONFE 修桩先例＝桩可补，tests/** 闭集内）。判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1206-GPUSPLIT v1 · 开端 HEAD 实测 `b3f71c6`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

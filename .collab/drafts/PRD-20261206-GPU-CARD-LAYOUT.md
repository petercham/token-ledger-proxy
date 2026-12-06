# 监视页显卡卡「显存」段版式改版 —— 产品解析件＋版式规格件（零代码）

- 日期：2026-12-06 · 席位：产品（software-team-product-3）
- 票向：INTK-0045（产品需求类，B1 登记＝ledger.jsonl 第 45 笔 seq45，sha256 `3ae1275ad4d477f388e21b6f71fa46c7aac57245c5f2d4c3905b599b117c8678` 现读校验＝与登记一致，输入件 `.scratch/intake-20261206-gpuemph.txt`）
- 性质：解析件（只引 intake，解读另立标注）；所有行号＝本席当轮现读（基线 HEAD＝`a6baf31`，monitor.js 947 行）；未核实处明标「未验证」
- 红线自查：/ext.json 数据面零改动；NAS 消费面（/health、/v1/capabilities、/gateway/status、/ports）零触碰；无新增字段。

---

## ① 用户原话与解读

intake 原话（2026-12-06 12:04）逐字：

⟦「61.5 / 72 GB
我觉得这部分的实时数据做成大数字，固定数据的部分做成小数字（单位）放在卡片主要数据行的右对齐位置会更好。和速度卡片的结构相似」⟧

产品解读（解读面，非 intake 正文）：
- 「这部分」＝显卡卡显存读数 `61.5 / 72 GB`（现为副行小字段一段，见②）。
- 「实时数据做成大数字」＝已用量 61.5（每拍变）升为大数字（`.st-metric__value` 级）。
- 「固定数据的部分做成小数字（单位）」＝总量 72 GB（恒定）做成单位级小字（`.st-metric__value small` 级，即现有 `t/s`、`%`、`MB/s` 那档字号）。
- 「放在卡片主要数据行的右对齐位置」＝该小字随大数字同处卡片主数据行，且位于行右端（右对齐）。
- 「和速度卡片的结构相似」＝复用速度卡既有结构（`.speed-values` 主数据行＋右列右对齐），不另立新结构/新类。

## ② 显卡卡现状（现读证据）

### 2.1 渲染函数与骨架

显卡卡由 `monitor/monitor.js::renderGpus(data)`（:468-511）渲染，卡片骨架走通用 `cardHtml(id, section, labelHtml, opts)`（:115-135），显卡卡走**非 speed 分支**（:482：`ensure(host, id, cardHtml(id, "gpu", label, { icon: "gpu" }))`）。

非 speed 分支骨架（:122-134）当前 DOM 结构：

```html
<div class="st-card metric-card" id="gpu-<hash>" data-mx-section="gpu">
  <div class="st-metric">
    <span class="st-metric__label">[svg icon]<span class="mx-label-t">#N 卡名</span></span>   <!-- label :479 -->
    <span class="st-metric__value" id="gpu-<hash>-v">96<small>%</small> <span class="st-badge" style="height:20px">MCDM</span></span>
    <span class="st-metric__sub"   id="gpu-<hash>-s">61.5 / 72 GB · 显存利用率 64% · 编码 0% · …</span>
    <svg class="st-metric__spark"  id="gpu-<hash>-sp">…util 历史曲线（max 100）…</svg>
  </div>
</div>
```

### 2.2 数据段清单（现读逐段）

| 数据段 | 位置 | 现读行号 | 现文本形态 |
|---|---|---|---|
| GPU 利用率 util＋模式徽章 | 大数字槽 `-v` | :484-486 | `` `${fmt(g.util)}<small>%</small>` ``＋`<span class="st-badge" style="height:20px">${g.mode}</span>` |
| **显存 已用/总量** | 副行 parts 第 1 段 | **:488-489** | `` `${(g.mem_used_mib/1024).toFixed(1)} / ${(g.mem_total_mib/1024).toFixed(0)} GB` `` |
| 显存利用率 mem_util | parts 第 2 段 | :490 | `"显存利用率 " + fmt(g.mem_util) + "%"` |
| 编码 enc_util | parts | :491 | `"编码 X%"` |
| 解码 dec_util | parts | :492 | `"解码 X%"` |
| 温度 temp | parts | :493 | `"X°C"` |
| 功率/限瓦 power | parts | :494 | `"X/Y W"` |
| SM 时钟 sm_clock | parts | :495 | `"X MHz"` |
| PCIe 链路 gen×宽 | parts | :496-499 | `"PCIe Gen5 ×8"` |

parts 连排方式：`setSub(id + "-s", parts.join(" · "))`（:500；setSub 定义 :203-206，textContent 赋值）。**结论：显存段现为副行一行 parts 连排中的一段**（前置票 OPS-1206-GPUDEDUP 已删尾缀「 显存」二字，commit `d02349b` 现读确认）。波形 `drawSpark(id+"-sp", hist.gpus[uid], 100)`（:501）画的是 util 历史。

## ③ 速度卡对照结构（可复用 class 抄录）

速度卡 `renderSpeed`（monitor.js :296-333），骨架 opts `speed:true`（:304）。骨架 speed 分支（:117-122）：

```html
<div class="speed-values">
  <div><span class="st-metric__value" id="card-speed-v">227.4<small>t/s</small></span>
       <span class="st-metric__sub"   id="card-speed-s">▬解码 · 当前</span></div>
  <div class="speed-prefill"><span class="st-metric__value" id="card-speed-pv">1450<small>t/s</small></span>
       <span class="st-metric__sub"   id="card-speed-ps">▬预填充 · …</span></div>
</div>
```

- 数值写入：左 `` `${fmt(speed,1)}<small>t/s</small>` ``（:316），右 `` `${fmt(prefill)}<small>t/s</small>` ``（:321）＝「大数字＋small 单位」同列右置。
- 同款双列先例：多插槽 CPU 卡也用 `speed:true`（:355），左插槽/右插槽两贴边读数（:358-359）。

CSS 对照（monitor.css 现读）：

| 类 | 行号 | 作用 | 可否复用 |
|---|---|---|---|
| `.speed-values` | :174 | flex＋`justify-content:space-between`（主数据行左右贴边） | ✓ |
| `.speed-values > div` | :175 | 列向排（值在上、小字在下） | ✓ |
| `.speed-values > div:last-child` | :176 | **右列右对齐**（＝用户要的"右对齐位置"既有实现） | ✓ |
| `.speed-values .st-metric__value` | :177 | 大数字 `clamp(20px,2.2vw,--st-fs-stat)` | ✓（随速度卡同缩） |
| `.st-metric__value` | :119 | 大数字本体（32px 恒行高锚） | ✓ |
| `.st-metric__value small` | :122 | **单位级小字**（fs-md、muted、左距4px）＝"小数字（单位）"既有实现 | ✓ |
| `.st-metric__sub` | :123 | 副行小字（min-height 两行） | ✓ |

现读判定：**大数字类、单位小字类、右对齐机制三者均已存在，无需新建 CSS 类**。

## ④ 改版方案判定＋样张

### 4.1 两案对比与判定（任务4 判点）

- 案一（单列替换）：主数据行＝显存已用 `61.5` 做大数字、右对齐小字 `/ 72 GB`，util% 降入副行。**不推荐**：util 被逐出主数据行会牵动三处既有基线锁——模式徽章"骑大数字"（:486，selftest_monitor.py :398-403 do-not-regress 锁 `height:20px`）、波形 util 语义与大数字脱钩、且用户原话未要求 util 降级。
- 案二（双列，**推荐**）：显卡卡主数据行改走速度卡同款双列结构——左列＝现大数字 util%＋徽章（零变动），右列（右对齐）＝大数字 `61.5`＋单位级小字 `/ 72 GB`；副行 parts 删除显存段，其余段原位保留。＝字面复用速度卡骨架（`.speed-values`/`-pv`/`-ps` 槽位语义），与「和速度卡片的结构相似」最贴。

### 4.2 样张（改前/改后，ASCII）

改前：

```
┌───────────────────────────────────────────┐
│ [gpu图标] #1 RTX PRO 5000 72GB            │
│ 96% [MCDM]                                │   ← -v 大数字行
│ 61.5 / 72 GB · 显存利用率 64% · 编码 0%    │   ← -s 副行（parts 连排）
│ · 解码 0% · 86°C · 300/300 W · 2,385 MHz  │
│ · PCIe Gen5 ×8                            │
│ ▁▂▄▆█ util 波形 ▁▂▄                      │
└───────────────────────────────────────────┘
```

改后（案二）：

```
┌───────────────────────────────────────────┐
│ [gpu图标] #1 RTX PRO 5000 72GB            │
│ 96% [MCDM]              61.5 / 72 GB      │   ← .speed-values：左=util 大数字；右=右对齐：61.5 大数字＋小字 " / 72 GB"
│ 显存 · 显存利用率 64% · 编码 0% · 解码 0%  │   ← -s（parts，显存段移出）；右列下 -ps 标签"显存"
│ · 86°C · 300/300 W · 2,385 MHz · PCIe ×8  │
│ ▁▂▄▆█ util 波形 ▁▂▄                      │
└───────────────────────────────────────────┘
```

右列内容规格：`pv.innerHTML = `${(g.mem_used_mib/1024).toFixed(1)}<small> / ${(g.mem_total_mib/1024).toFixed(0)} GB</small>``（大数字保持现 toFixed(1) 口径，总量保持 toFixed(0)，"GB" 文案沿用不改 GiB——单位名目更正属扩项，见⑦）；`-ps` 标签行＝「显存」（与速度卡"解码/预填充"标签行同构；是否要标签由主理人视觉定，规格默认带）。缺数降级支：`mem_used_mib`/`mem_total_mib` 任一缺（:488 现读条件）→ 右列大数字显 `–`、小字缺，左列不受影响。

### 4.3 其余段摆位（任务4 后半）

parts 族（利用率小字段「显存利用率」、编码、解码、温度、功率、时钟、PCIe）全部留在 `-s` 副行原位（:490-499 零触碰），仅删除 :488-489 显存一段；大数字行左列 util%＋徽章（:484-486）零触碰；波形（:501）零触碰。各段互不受影响——它们与显存段只共享 `parts.join(" · ")` 连排，显存段移出后连排自然变短。

## ⑤ 改动面清单（任务5）

| 文件 | 位置 | 改动 | 备注 |
|---|---|---|---|
| `monitor/monitor.js` | `cardHtml` :117-122/:131-133 | 显卡卡启用双列主数据行。**机制两择一（工程师选，票内锁定其一）**：(a) 显卡卡 `ensure`（:482）opts 加 `speed:true`——副作用＝骨架多生成 `-sp2` 波形组（:131-133），显卡卡不喂它即空 path（无 d 属性＝不画，判无害需票内记裁）；(b) cardHtml 新增 opts（如 `splitValue:true`）只产双列不产 `-sp2`。推荐 (b)，副作用面小 | 渲染层单文件 |
| `monitor/monitor.js` | `renderGpus` :484-500 | 新增 `-pv`/`-ps` 写入（4.2 规格）；删 parts 显存段 :488-489；其余行零触碰 | |
| `monitor/monitor.css` | — | **预期零改动**：`.speed-values`（:174-177）`.st-metric__value`（:119/:122）全部复用 | 见下"禁动面"说明 |
| `tests/selftest_monitor.py` | 新增锁 | 见⑥；现有断言零改动（现读确认：无断言锁显存段 JS 模板串原文，:398-411 基线锁不涉本改动行） | |
| `CHANGELOG.md`/`MANIFEST.md` | 登记 | 沿 OPS-1206-GPUDEDUP S-2 口径（不 bump GATEWAY_VERSION） | |

**monitor.css「禁动面」如实说明**：现读可见的 css 禁动＝**票内 deny_globs 条款**（`.collab/tickets/OPS-1206-GPUDEDUP.md` :58/:109、`rev15-monitor-date-ticket.md` :58/:119），属逐票闭集约束；本席未检索到全仓级 css 永久冻结条款（README/docs 未全量核查＝未验证）。案二若按预期零 css 改动，则无需任何解绑；若主理人视觉微调要求新增/改类（如右列小字独立类），把 `monitor/monitor.css` 写入新票闭集＋从 deny_globs 移除即可——**无需产品票/规则票先行解绑**。

## ⑥ 可验收性建议（selftest_monitor 锁）

可锁，两层（沿仓内既有"静态锁＋node 行为锁"双轨先例）：

1. **静态锁**（对 `/monitor.js` 响应体）：
   - 新行 verbatim 锁（票内 S-x 给改后行原文）：锁 `pv.innerHTML` 模板串含 `` ${(g.mem_used_mib / 1024).toFixed(1)}<small> / ${(g.mem_total_mib / 1024).toFixed(0)} GB</small> ``；
   - 计数锁：`g.mem_used_mib` 在 monitor.js 出现次数＝**1**（从 parts :489 迁至 pv 槽，不留双份）；
   - 残留锁：`parts.push(`${(g.mem_used_mib` ＝**0**（旧段不回归）；
   - 辅证锁：`grep -c "显存利用率" monitor/monitor.js`＝**1**（与 OPS-1206-GPUDEDUP ③-2 同判据，改版后仍应＝1）；`GB 显存`＝0（GPUDEDUP 锁不回归）。
2. **node 行为锁**（smoke 桩 gpus 已有现成数据：`mem_used_mib:100, mem_total_mib:24576`，selftest_monitor.py :179-183）：断言显卡卡 `-pv` 文本含 `0.1` 与 `/ 24 GB`、`-v` 仍含 util `5`＋`MCDM`、`-s` 文本含「显存利用率」且**不含** `/ 24 GB`（＝显存段确实离副行）。断言名建议（票内定名）：`gpu card mem value rides main row (right-aligned)`。
3. 回归套：selftest_monitor（现基线 67/67→新增后 ≥68）＋四套核心回归（proxy 46/gateway_status 18/registry 6/daily_report 15，读数沿 GPUDEDUP ③-4 现读）。

## ⑦ 范围外事项（YAGNI）

- **不做**（顺带亦不动）：波形改画显存历史或新增 `-sp2` 显存曲线（现波形＝util 语义，零触）；`GB`→`GiB` 单位名目更正（数据源 MiB÷1024，名目更正牵动全仓文案口径＝扩项）；显存利用率条形/可视化；双卡对比布局；速度卡/CPU/磁盘/网卡版式顺手统一；`cardHtml` 非 speed 分支整体重构。
- **数据面扩项不做**：/ext.json 零字段增减（mem_used_mib/mem_total_mib/mem_util 现读真源＝monitor_ext.py :263-270）；NAS 消费面零触碰。
- 备注一件不在本需求内：显存段与「显存利用率」段同含"显存"二字（改版后副行首段仍显「显存利用率 64%」），用户如要求再简化文案走后续微票，不在本件扩面。

## ⑧ 路由建议

**维护票（微档）即可，不需产品票。** 闭集＝`monitor/monitor.js`＋`tests/selftest_monitor.py`＋`CHANGELOG.md`＋`MANIFEST.md` 四文件（≤5 微档阈值，先例 OPS-1206-GPUDEDUP 同族同面同档）；monitor.css 不入闭集（方案按案二＝diff＝0 判据入③验收，如 `git diff ANCHOR -- monitor/monitor.css | wc -l`＝0）。仅当主理人视觉裁量要求新增 CSS 类时闭集扩至 5 文件（仍微档）；「css＝禁动面」系票内 deny_globs 条款而非仓级规则，票面点名即可解绑，不触产品本体变更（不改契约、不改状态机、不改席位权限，故不走产品票）。改动属显示规则变更，建议票内沿「host hotfix display-rule baseline」锁形制补新锁（⑥），基线锁面现读无冲突。

---

*引用面自查：本件只引 INTK-0045 登记件与链上实物（monitor.js/monitor.css/selftest_monitor.py/monitor_ext.py/前票/ledger.jsonl 行号均现读实得）；未引用账本外状态源；「未验证」两处＝仓级 css 冻结条款全量核查、`-sp2` 空组无害判定（需票内记裁）。*

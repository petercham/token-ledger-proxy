# TK-UNIGW-FRAMENAN-20261215-1 — 缺陷票：fetch-frame 骨架主数值位 NaN（非数值标量走数值格式化器出字面）

- 席位＝架构席（开票·缺陷票型）· 2026-12-15 · 状态＝**draft 候票前复核**
- 起票依据＝OBSFACE 收口窗 G-O6 现场观察定性（收口登记件 `.collab/audits/收口登记-TK-UNIGW-OBSFACE-20261215-1.md` 「G-O6 观察定性」段裁 a 在册）；现场直证＝截图留册 `.collab/evidence/G-O6监视页-fetch-frame卡现场留册-20261215.png`（主理运行期笔 `fff9013`）。
- 定性边界＝**非 OBSFACE 票验收失手**（OBSFACE G-O3/G-O6「出真数据非空壳」已实质满足：数据路 200＋键齐＋标量子行渲染正常＝数据面无罪）。本票病灶＝fetch-frame **通用骨架自身**对「无标量可显／标量非数值」形状未定义主数值位语义＝独立缺陷＝沿 OBSFIX/G4PRIORRED 缺陷票先例另立薄票。

## 一、病灶（现码现读定位·ANCHOR fff9013）

1. **主害链＝`monitor/monitor.js` `fillFrameCard`（:673）**：
   - 分类腿 :685-692＝数组只收「全 number」数组入 `arrays`；对象/对象数组（`ports[]` 行制、`in_flight` 映射）两列皆不入；
   - 主数值位腿 :695-703＝`scalars[0]` 取**首个非数值标量**（`/facade/status` 键序首标量＝`role` 字符串）→`typeof first !== "number"` →走 `[fmt(first), ""]`;
   - `fmt` :45＝`Number.isNaN(n)` **严格判**不拦非数值→`Number("local-split")`→NaN→`toLocaleString()`→页面出字面 **"NaN"**。
   - 四卡实形（截图直证）＝status-ports/status-unified/status-hosts/lanes-diag（`source_face=/facade/status`）数值位全 NaN。
2. **同形弱害＝布尔入数值位**＝status-capability（`/ports` 首标量 `ok:true`）→`Number(true)=1`→显 "1"＝有值假象语义弱（非 NaN 级，本票 G-N1 顺带覆盖其降级形）。
3. **同害潜伏腿＝`renderPlugins` 元数据腿 :753-756**＝同款 `typeof first === "number" ? rateParts : fmt` 结构＝历史未显形（段内无字符串标量）＝fetch-frame 臂首次喂真混形 JSON 才触发＝本票一并修语义（同函数族一处规则）。
4. **违律白纸**＝仓内显示律「缺位出 en-dash」＝`fmt` :45 null 臂自身即该律＝NaN 字面属误导形显示（数值位有值假象）＝非纯观感级（收口登记件裁 c 驳回理由在册）。

## 二、设计判词（架构席定形，工程席照形施工）

1. **修法＝主数值位语义定义，不碰数据路、不碰申报面、不碰内核**：`fillFrameCard` 主数值位取值序改定＝①存在数值标量→取首个数值标量（现势语义保留）；②无数值标量但存在数值数组→降级显条目计数 `arrays[0].length`（现 :699-700 已为此形，改的是**优先级**：数值数组降级先于非数值标量强显）；③两者皆无→「–」（en-dash＝缺位律）。**字符串/布尔标量永不入主数值位**＝只入 sub 明细行（现 :707 逐行形保留＝role/last_good 标量子行现势正常＝该腿零改）。
2. **`fmt` 加卫臂（防御纵深）**：非 number 且非可数值字符串→返回 en-dash＝NaN 字面在格式化器层封顶＝两处调用点（:697/:755）同时受护＝禁只在上游单点补形留卫臂缺位。
3. **元数据腿 :753-756 同步改序**＝与判词 1 同规则（同函数族一处规则＝禁两腿语义分叉）。
4. **前端镜像钉沿册零扩**＝修腿内禁七枚段名/`facade|ports_table|hosts_table` 等域字面入分支（G-O3 前端镜像钉＝`monitor.js` 全文件 grep hits=[] 格保持）；零新组件、零新申报键、契约零滚版（纯渲染腿语义＝申报面/内核面零触＝裁 b 驳回的形制兑现）。
5. **fail-soft 臂零改**＝取数失败卡内一行 `unavailable`（:713-715）＝本票只改「取数成功但无可显数值」的形。

## 三、写域与租约

- 写面＝`monitor/monitor.js`（fillFrameCard 主数值位腿＋fmt 卫臂＋元数据腿同步）／`tests/`（selftest_monitor 随码＝走 C1）。
- 在途 blob 钉盯件＝`monitor/monitor.js`＝C8 对位滚钉沿 OBSFIX/NEEDLE/OBSFACE 先例（consume_legs/相关册载荷后现值现算随笔）。
- 零触面白纸＝`gateway/**`／`data-defs/**`／`docs/**`／`config.json`／申报件＝全部零写入（病灶纯渲染腿）。
- 租约预拟（面值预登记已在 OBSFACE 收口登记件在册＝族体 `a6f7c26b06dc9280`／笔一 `791923a1ccafd65a`／笔二 `be29fd0e6af1b92b`）＝笔一 path_globs＝["monitor/monitor.js","tests/**"]；笔二 path_globs＝[".collab/returns/engineer/"]。

## 四、验收格（QA 独立跑，全格可执行）

- **G-N1 数值位真值格**：现网监视页七枚 fetch-frame 卡逐枚读数＝四枚 `/facade/status` 卡数值位＝**真值或合理降级**（数值标量真值／条目计数如 `ports` 行数 3／en-dash 三形之任＝**禁 NaN 字面**）；status-capability 卡数值位禁「布尔→1」裸显（改降级形＝计数或 en-dash）；截图留册复跑格（对位 fff9013 同页同卡集）。
- **G-N2 禁 NaN 字面格**：渲染后 DOM/截图 grep `NaN`＝**0**（fetch-frame 卡集范围）；＋`fmt` 卫臂夹具格＝字符串/布尔/null/undefined/NaN 入参五臂出 en-dash。
- **G-N3 标量子行不破格**：role/last_good/server_time 明细行现势渲染保持（截图比对＝OBSFACE 收口形制不退步）。
- **G-N4 镜像钉＋回归格**：`monitor.js` 全文件零域字面 grep hits=[] 保持；`selftest_monitor.py` 全绿（含新随码钉：主数值位取值序三臂＋卫臂五臂）＋`selftest_consume_legs.py` C8 滚钉对位恒等＋五册点名（monitor/observability_container/plugin_registry/parity/consume_legs）不新增红。
- **G-N5 fail-soft 不破格**：摘门闭/断源＝该卡一行 `unavailable`＋页面其余面不拖（沿 OBSFACE G-O6 断源臂同形复跑）。

## 五、不做清单（YAGNI＋射程外）

- 不改申报面（shape_policy_ref 语义/`source_face` 面值零触＝裁 b 白纸）；不动 `/facade/status` payload 形状（数据面有罪无罪与本票无关＝G-O3 键面是插件契约现势）；不扩 fetch-frame 组件 opts；不做 sparkline 数据语义（:712 `drawSpark(sp, arrays[0])` 对 /facade/status 无纯数值数组＝天然零画＝现势合法）；不补 report-tenants/ws-events 数据腿（缺位律合法＝事件流另案候需沿 OBSFACE §四）。

## claim 登记表引用申报

- 本票零引用 claim 登记表（主张出处＝仓内现码现读＋fff9013 留册截图＋OBSFACE 收口登记件在册判词）＝投递前对账槽行不适用＝如实申报。

（draft·完·待票前复核转正＋租约签注候主理排程）

---

## rev-2 票前复核转正笔（架构席 fresh 窗·2026-12-15·正文零回改·append-only）

复核窗现读基准＝ANCHOR `fff9013`→HEAD `9bee236`＝`git diff fff9013..HEAD -- monitor/monitor.js tests/` 读数空＝票面病灶行号零漂移（无需勘正行号）。

### ① 病灶逐点位现读确认（对位命中）

- `fillFrameCard` = `monitor/monitor.js` **:673**（async function 签名行＝票面 :673 对位✓）。
- 分类腿 **:685-692**（`for (const k of Object.keys(box))` → 数组只收 `val.every(typeof x === "number")` 入 `arrays`；对象/对象数组两列皆不入＝`ports[]` 行制与 `in_flight` 映射天然落空✓）。
- 主数值位腿 **:695-703**＝`:696 const first = scalars[0][1]` → `:697 typeof first === "number" ? rateParts(first) : [fmt(first), ""]`＝非数值标量强显腿在场✓。
- `fmt` **:45**＝`(n == null || Number.isNaN(n) ? "\u2013" : Number(n).toLocaleString(...))`＝`Number.isNaN` 严格判只对 number 型 NaN 生效＝非数值标量（字符串 `"local-split"`）不进 null 臂不进 NaN 臂→`Number()` 转 NaN→`toLocaleString()`→出字面 "NaN"＝病灶链复算成立✓。
- 元数据腿（`renderPlugins` 值列）**：753-756**＝`if (v && scalars.length) { const first = scalars[0][1]; const p = typeof first === "number" ? rateParts(first) : [fmt(first), ""]; }`＝与 :695-697 同构＝同害潜伏（段内现无字符串标量＝未显形）✓。
- 数据面直证补登＝`h_facade_status`（comfy_gateway.py :4977 起）payload 键序＝`ports`(对象数组)→`in_flight`(映射)→`role`(条件在场首标量字符串)＝票面"键序首标量＝role 字符串"✓；`h_ports`(:3017) 返回首键 `ok: true`＝status-capability 布尔入数值位→`Number(true)=1` 弱害✓。
- 卡集现读对等＝`plugin_declaration.json` 内 `render_hint: "fetch-frame"` 七枚＝status-ports/status-unified/status-hosts/lanes-diag（`source_face=/facade/status`）＋status-capability（`/ports`）＋report-tenants/ws-events（无 source_face＝退元数据卡＝现势合法）＝票面 §一.1 四卡同形＋§五 不做清单两腿缺位白纸＝对等✓。

### ② 设计判词五条自洽性复核＝通过零改

- 判词 1（取值序①数值标量→②数值数组降级计数→③en-dash）与仓内显示律自洽＝`fmt` :45 null 臂本身即「缺位出 en-dash」（`\u2013`）＝三形收尾同律✓；:699-700 现腿已具降级计数形＝本票改优先级非新建形✓。
- 判词 2（`fmt` 卫臂封顶）＝卫臂落格式化器层＝:697/:755 两调用点同护＝纵深不减不扩✓。
- 判词 3（元数据腿同步）＝两腿同规则＝禁语义分叉✓。
- 判词 4（前端镜像钉零扩）＝现跑 `tests/selftest_monitor.py` G-O3 零域字面钉在场绿（_domain_lits 十三枚：ports_table/capability_cards/unified_ports_table/hosts_table/lanes_panel/report_rows/event_stream/facade/status-ports/status-hosts/lanes-diag/report-tenants/ws-events＝hits=[]）＝修腿内禁入该面值沿册不变；`tests/selftest_observability_container.py` T3 组件枚举漂移钉（`sec.render_hint === "fetch-frame"` 字面锚）在场绿＝判词 4 的「零新组件／零新申报键／契约零滚版」与两钉现势对读无冲突✓（切缝④镜像钉律＋K-6 零域字面律零触）。
- 判词 5（fail-soft 臂零改）＝:713-715 `catch` 内一行 `unavailable`＝selftest_monitor「rev-OBSFACE fetch failure = one unavailable line, fail-soft」钉在场绿✓。

### ③ 验收格 G-N1..G-N5 可执行性＝全格可判

- G-N1/G-N2 可执行＝现网页＋DOM/截图 grep `NaN` 复跑格在册（对位 `fff9013` 同页同卡集＝留册件 `.collab/evidence/G-O6监视页-fetch-frame卡现场留册-20261215.png` 现读在位）；卫臂五臂夹具格可落 selftest_monitor（DOM-stub node smoke 形制现成＝:720/:916/:1169 三处 harness）。
- G-N3/G-N4/G-N5 可执行＝标量子行现势比对＋零域字面 grep＋selftest 五册＋断源臂复跑＝均具现成判据面。
- 基线现跑直证（本窗现跑＝开工不新增红分母）＝`selftest_monitor.py` **85/85 PASS**／`selftest_observability_container.py` **53 passed 0 failed**／`selftest_plugin_registry.py` **12 checks 12 green**／`selftest_comfy_split_parity.py` **51 passed 0 failed**／`selftest_consume_legs.py` **26 passed 0 failed**（含 C8 零回改钉绿）。

### ④ 勘正一枚（黄·措辞精度＝不改射程）

票面 §三「在途 blob 钉盯件＝`monitor/monitor.js`＝C8 对位滚钉沿 OBSFIX/NEEDLE/OBSFACE 先例」＝**现读不符形**＝`tests/selftest_consume_legs.py` C8 钉面（`ZERO_TOUCH` :76-112）五枚＝`gateway/gate_registry.py`／`gateway/plugin_registry.py`／`gateway/hook_registry.py`／`gateway/observability_container.py`／`gateway/collector_proxy.py`＝**monitor.js 不在 C8 钉面**（全 tests/ grep `monitor/monitor.js` 零命中＝blob 钉只对 gateway 五件）。本票载荷只触 `monitor/monitor.js`＋`tests/**`＝C8 五钉**零触＝恒等天然保持＝无需滚钉**（沿 OBSFIX 先例＝非载荷件禁随修滚更＝滚反而违零回改承诺）。G-N4 该格按「C8 五钉恒等保持＋五册点名不新增红」读＝语义不变、措辞落此勘正；若施工窗意外触五件任一枚＝才触发随修滚更形制（沿 CONSUME T4 随修注口径）。

### ⑤ 写域与租约面值可出账确认

- 写域对读（`seat-permissions.json` engineer 行 :53）＝`write_globs` 含 `tests/**`＋租约承载项目根/交付面前缀（`project_domain_md`＝`docs/STRUCTURE.md` :24 `delivery_paths` 含 `monitor/`）＝笔一 `["monitor/monitor.js","tests/**"]` 两枚均可签发＝写域子集校验可过✓；笔二 `[".collab/returns/engineer/"]` 在册 engineer write_globs 直列✓；零触面 `gateway/**`/`data-defs/**`/`docs/**`/`config.json` 与笔面 path_globs 无交集✓。
- 租约面值现算复核（sha256 现跑·对 OBSFACE 收口登记件预登记三枚）＝族体 `architect:a6f7c26b06dc9280`（sha256("TK-UNIGW-FRAMENAN-20261215-1")[:16]）／笔一后缀-1 `architect:791923a1ccafd65a`／笔二后缀-2 `architect:be29fd0e6af1b92b`＝**三枚恒等＝白纸可出账**；推导公式经 OBSFIX 先例反证恒等（sha256("TK-UNIGW-OBSFIX-202614-1... ") 同款＝`31d05633b505c338` 对账在册＝族体＋含后缀两值形制对位✓）。
- 签注/实例化（`lease-issuer.py`）＝候主理排程节点 5 执行＝本窗只出面值确认不落租约＝§7 唯一生产权时序沿册。

### ⑥ 票型面值落名读数（呈报主理一枚）

账本建立面值取 `ticket_type="缺陷"`＝`state-transition.py` §3 票型八类闭集具名（产品需求/开发/**缺陷**/部署/规则/流程变更/验收/维护）＋脚本 `DEFECT_TICKET_TYPE = "缺陷"` 对位值＝使 §18⑩ 定级确认前置签收在 3→4／4→5 缺陷链迁移机械在岗（P0/P1 未确认即拒迁＝门禁不弱化）。票面「缺陷票」＝票型描述语（沿 OBSFIX 票面 :4「票型＝缺陷票（薄票·微档）」）＝与账本具面值两立并存沿册（先例＝账本曾录「维护票/开发票/契约整改票」带后缀形＝与本席本次取具名值差异如实登记＝若主理裁定采后缀形面值＝本席呈报该裁定的 §18⑩ 缺陷链闸失配后果＝不自改账）。

### ⑦ 转正账目（state-transition.py 现跑回执照登）

- 建立笔＝`--from 1 --to 1 --kind dispatch --ticket-type 缺陷`→`OK established ticket=TK-UNIGW-FRAMENAN-20261215-1 state=1(需求)`。
- 账本行＝seq **111**／ts `2026-12-15T05:06:33Z`／type 派发／event `ticket_established`／ticket_type `"缺陷"`／timeout 48.0h／prev_hash `7edba0bb…dbdd`（＝seq 110 OBSFACE 1→2 REJECT 留痕行＝链衔恒等现读✓）／**ledger_hash `e8a7a5227b82a0d04cf321cab76e937b170f639e823c5686f4daae20d6dc13ae`**。
- states.json 回读＝`{"state": 1, "ticket_type": "缺陷"}`✓（ledger/states 居 gitignore 域不入 commit 沿 LLMPROBE/OBSFIX 先例口径＝账目真相源＝本行照登＋git 提交链）。

（rev-2 完·票前复核＝绿放行＝红 0 黄 1（④措辞勘正）观察 0＝转正入 state=1＝租约签注候主理排程节点 5）

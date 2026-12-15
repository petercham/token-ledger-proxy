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

# GPUFIT 监视页显卡卡右列单位溢出二次修复 · 直修工作记录（非票体·不入签字链）

> 口径改判注记（2026-12-06 19:0x）：本件起草按 DEC-HOST-20261206-GPUFIT-DRAFTSEAT（出票＋施工一体）完成；用户两连裁定 DEC-HOST-20261206-GPUFIT-DIRECTFIX＝**不出票、不走签字链、架构席零参与**，纠错＝工程席对审计问题直修（INTK-0075 挂名登记面保留；CHANGELOG/MANIFEST 节名挂 INTK-0075；commit 归工程席、push 归主理）。本件随裁定从 `.collab/tickets/` 移入 `.collab/drafts/` 改作**直修工作记录**：四字段/A-x/租约段全部降格为技法裁定存档（无流程效力），编号沿用不改以免断链；文中「票/本票」字样沿起草时口径阅读＝本记录。施工内容零变化。

## 票头（登记区）

- 票 ID：`OPS-1206-GPUFIT`
- 票名：/monitor 显卡卡右列「60.8 / 72 GB」单位段仍溢出卡框——前票字号阶梯未触及根因（flex 可压缩），本票给右列不可压缩固宽＋贴边呼吸量；纯 css，js 零触碰
- 票型：**维护票（微档·L3 载体＝施工票通道）**——缺陷修复票（对已闭合 OPS-1206-GPUOVERFLOW 的二次回流修复）
- 用户裁定（2026-12-06 18:4x，在册 `.collab/decisions/DECISIONS.md` DEC-HOST-20261206-GPUFIT-DRAFTSEAT）＝本票为纯代码面缺陷修复，工程席＝起草席＋施工席一体，票体 A-x 全部起草席自裁、无需架构设计件。
- 来源＝人类输入 INTK-0075（ledger seq 75 已登记；sha256＝`9d0f68683440aa70462c980506af79202e6c402c31b85c2432d4fa5ec2557bdd`，本席当轮 `sha256sum .scratch/intake-20261206-gpufit.txt` 实跑校验一致）。用户原话＝⟦「你管这个叫修好了？不自己截屏检查一下的吗？」⟧。上游产品席交接件 `.collab/drafts/PRD-20261206-GPUFIT.md`（sha[:16]＝`ce7aebd73a19bd4a`）判据 A-1~A-5 全部采纳入本票③。主理真机取证件 `.collab/evidence/20261206-gpufit-dom-geometry.json`（Playwright chromium 1400x900 视口，rev17k）＋截图 `.collab/evidence/20261206-gpufit-live-1400.png`＝溢出几何本体在册。
- 开端读数（起草席当轮实跑）：ANCHOR＝`e61c9ba`（`git rev-parse --short HEAD`）。`git status --porcelain`＝5 行＝主理登记/取证残留（`M .collab/decisions/DECISIONS.md`＝DEC-HOST-20261206-GPUFIT-DRAFTSEAT 裁定笔；`?? .collab/drafts/PRD-20261206-GPUFIT.md`＝产品席交接件；`?? .collab/evidence/`＝主理取证件两枚；`?? .playwright-cli/`＋`?? .tmp-evidence/`＝主理取证工具残留）——起草席未触、③-1 逐枚归因照登。基线五套（当轮实跑，退出码均 0）：selftest_monitor **73/73**、selftest_proxy **47/47**（OPS-1206-PORTPREFLIGHT 上线后基线 46→47）、selftest_gateway_status **18/18**、selftest_registry **6/6**、selftest_daily_report **15/15**。编码守卫现跑：monitor.css、tests/selftest_monitor.py、monitor/monitor.js 均 noBOM＋全 CRLF（python 断言式退出码 0）。`grep -c 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py`＝**1**。
- 起草席位／修票权席位：工程席（engineer-5，用户裁定起草＋施工一体）
- 修订记录：**v1**（初稿＝放行稿：用户裁定本票纯代码面缺陷修复、无需架构设计件，票面起草与施工同席；改四字段走回流件）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**4**（monitor/monitor.css、tests/selftest_monitor.py、CHANGELOG.md、MANIFEST.md；不含票本体）——≤5 微档阈值命中（沿 GPUOVERFLOW/GPUSPLIT/GPUDEDUP 先例四文件面）。
- 入线四词预核＝本仓无该词表放行登记在册（沿先例），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票）。

### 准入自查（票面自证）

1. **零对外契约变更**：/ext.json、/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 键面与形态零改；css 为纯表现层，/monitor.css 路由与 Content-Type 零动（selftest 既有锁在场）。
2. **口径已裁**：修复方向 intake 已给（右列不可压缩固宽，不限定手段）＋产品席 PRD 判据在册；机制两择一与呼吸量数值属技法面＝本席 A-1/A-2 自裁（用户裁定 A-x 全自裁）。候裁 0 枚。
3. **可机械验收**：③节＝闭集核验＋js 零触碰 diff＝0＋css 规则级 verbatim 锁＋主套（新 css 锁断言）＋四回归＋邻面 diff＝0＋编码锁＋版本锁＋**真机两视口几何读数判据（A-1 必交物）**。
4. **不触真源**：monitor_ext.py 零触碰；monitor.js 整件零触碰（最大禁动面）；波形 util 语义零触；仓根 `tests/` 内只动 selftest_monitor.py（本票闭集内），其余套零触。

### 影响面分析必答栏

- 装载面变化：仅 monitor/monitor.css 在 :184 之后追加注释块＋两条显卡卡专属规则；monitor.js / monitor.html 装载零变化；css 随反代换脑生效（静态资产，无需重启）。
- 用户会话面变化：/monitor 显卡卡右列容器不再被压缩（宽度＝内容固有宽＋4px 贴边呼吸量），「/ N GB」单位完整落框；左列退让空间 ≥179px（1400 视口实测卡）＝现有读数换行行为不变；数字与单位文本内容零变。
- 反例枚举（明确不影响面）：①速度卡/CPU 双插槽卡/其余全部卡——判据＝新规则选择器含 `[data-mx-section="gpu"]`，非显卡卡 `data-mx-section` 取值非 "gpu"（骨架 js:125 `data-mx-section="${section}"` 现读，section 按卡种传值＝gpu/disk/net/cpu，js:18 注释在册），选择器结构上不匹配＝零命中；辅证＝`grep -c 'clamp(20px,2.2vw' monitor/monitor.css` 改前后均＝**1**（:177 共享规则未动）＋`.st-metric__value small{font-size:var(--st-fs-md)...`（:122）verbatim 未动＋`:174-176` 共享 flex 规则 verbatim 未动（只追加不改写）；②GPUSPLIT/GPUOVERFLOW 全部锁面——判据＝monitor.js 整件 diff＝0（③-2）＋GPUOVERFLOW 三条 verbatim 各＝1（③-3）＋既有断言仅 count 3→5 一枚同步（A-5，其余零改动）；③/ext.json 输出零变——monitor_ext.py diff＝0（③-6）。

---

## 票体四字段（自包含）

### ① 目标

修复显卡卡主数据行右列溢出的**残余本体**：前票 OPS-1206-GPUOVERFLOW 字号阶梯已生效（真机右列值 fs=22px 坐实）但溢出照旧——根因＝flex `min-width:0` 把右列压到 nowrap 内容固宽（≈93px）之下（真机容器仅 46px），nowrap 内容外溢压容器出卡框（`<small>`「 / 72 GB」伸到 x=332..376，超卡框右缘 350 约 26px）。修法＝**纯 css**：对显卡卡右列（`[data-mx-section="gpu"] .speed-prefill`）施加 `flex:0 0 auto` 不可压缩固宽＋右列值 `padding-right:4px` 贴边呼吸量；左列既有 `min-width:0` 保持退让（sub 本可换行）；右列「大数字＋/ N GB」整体完整落在卡片内容区内且右缘留 ≥4px 呼吸量，双列结构语义零破坏。monitor.js 零触碰。

### ② 规格

#### ②-0 溢出根因取证（真机实测级·非 E-估算）

1. 真机几何（`.collab/evidence/20261206-gpufit-dom-geometry.json`，Playwright 1400x900，rev17k）：GPU 卡 #1 卡框 x=24..350（宽 326，padding 16px 20px，内容区 286）；`.speed-values` x=45..329（宽 **284**）；左列 x=45..275（宽 **230**，「94%＋MCDM 徽章＋可换行 sub」）；右列容器 `.speed-prefill` x=283..329（实宽仅 **46**）；右列值 span（text "60.8"，fs=22px，nowrap）x=283..329；`<small>`（" / 72 GB"，fs=12px，nowrap）x=**332..376**＝超出卡框右缘 350 约 26px＝溢出本体。
2. 右列 nowrap 内容固宽真数＝span 左缘 283 → small 右缘 376＝**93px**（真机直测，含 small margin-left:2px）。
3. `monitor/monitor.css:174`＝`.speed-values{display:flex;justify-content:space-between;gap:var(--st-s-3)}`＋`:175`＝`.speed-values > div{…min-width:0}`＝flex 项可被压到 nowrap 内容固宽之下＝溢出通道（前票②-0-3 同一行，当时未被利用为修法）。
4. 前票三条 `:182-184` 在场且生效（真机右列值 fs=22px 坐实）；左列吃 230px＝挤压源；右列被压 46px＝被压后外溢。
5. `monitor/monitor.js:121`＝右列骨架 `<div class="speed-prefill">…`（两列共用骨架类，js:119-122 现读）；`:125`＝`data-mx-section="${section}"`；js 内 span 为 `.speed-prefill`（column flex）子项→默认 stretch 至容器宽（真机 span 宽 46＝容器宽坐实），nowrap 文本溢出 span 框外——容器宽一旦＝内容固宽，溢出即消。
6. 现读锁面在场：`tests/selftest_monitor.py:515-539`＝GPUSPLIT 三锁；`:540-552`＝GPUOVERFLOW rec（含 `css[0].count(b'data-mx-section="gpu"]') == 3` 计数锁 :547）；`:502-514` 对齐锚锁——js 零触碰前提下全部天然保持（计数锁一处同步见 A-5）。

#### ②-1 声明闭集（本票唯一可写仓内面）

```
monitor/monitor.css                        (S-1 注释块＋两条规则追加)
tests/selftest_monitor.py                  (S-2 新增 css 规则锁＋一枚计数同步；其余既有断言零改动)
CHANGELOG.md                               (S-3 登记节)
MANIFEST.md                                (S-3 登记节)
.collab/tickets/OPS-1206-GPUFIT.md         (本票本体，登记面，不计施工验收 diff 面)
.collab/evidence/**                        (取证存档面：本票新增真机截图与几何 JSON，只增不改他件)
```

其余全部不入闭集零触碰，含：`monitor/monitor.js`（**纯 css 路线＝js 整件 diff＝0 硬门**）、`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`.collab/decisions/**`。

#### ②-2 禁动面

- `monitor/monitor.js` 整件 diff＝0（③-2 机检）——若施工判定必须动 js 结构才能修好＝停工回报主理，不得自行扩面（主理派工指令在册）。
- `gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg` diff＝0（③-6）。
- css 现读既有规则零改动：`:119`（nowrap＋32px 恒高行锚）、`:122`（共享 small 规则）、`:172`（grid minmax 280）、`:174-176`（共享 flex 规则——**只追加覆盖、零改写共享规则本体**）、`:177`（共享 clamp）、`:182-184`（GPUOVERFLOW 三条保留，A-4）＝只**追加**不改写既有行；辅锁＝③-3 对 `clamp(20px,2.2vw`、`:122` verbatim、`:119` 锚 substring、GPUOVERFLOW 三条 verbatim 计数钉死。
- 新规则不得引入新类名（js 零触碰下无新类可挂）；不得新增 `white-space:normal`（现读计数＝0 保持＝③-3）；不得新增折行/省略号/裁剪机制（沿前票 A-5 三弃，本票适用）。

#### ②-3 逐条施工规格

**S-1 monitor.css 追加注释块＋两条规则·插入位置＝现读 :184（GPUOVERFLOW 第三条）之后、:185 空行之前**：

```
/* OPS-1206-GPUFIT：前票字号阶梯生效（真机右列 22px）但溢出照旧——根因＝:175 min-width:0
   允许右列被压到 nowrap 内容固宽（真机 93px）之下（真机容器仅 46px），nowrap 内容外溢压容器出卡框。
   修法＝仅对显卡卡右列不可压缩固宽（flex:0 0 auto），左列 min-width:0 保持退让（sub 本可换行）；
   右列值 padding-right 4px＝贴边呼吸量（判据：small 右缘 ≤ 内容区右缘−4px，构造恒等式与内容宽无关）。
   宽度预算＝真机真数（②-0）：内容区 284 − gap 8（:182 已生效）− 右列 93+4 ＝ 左列可用 179px。 */
.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}
.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}
```

纪律：两行 verbatim 逐字落笔（③-3 逐行 grep -F 锁）；只追加、既有行零改写；`speed-prefill` 为骨架既有类（js:121），选择器链经 `[data-mx-section="gpu"]` 限定＝不命中波形 `<g class="speed-prefill">`（js:132）也零命中速度/CPU 卡（section≠"gpu"）。插入块注释与规则同段，CRLF 行尾沿全件口径（③-7 编码守卫）。

**S-2 tests/selftest_monitor.py 新增锁＋一枚同步（判据主体·名字锁定·插入位置＝现读 :552 GPUOVERFLOW rec 之后）**：

- 新增 rec（名＝`gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)`）：对既有 `css = m.answer("/monitor.css")` 响应体做两条 verbatim bytes 断言（S-1 两行逐字）＋`css[0].count(b'data-mx-section="gpu"]') == 5`；失败详情串带各断言现值（沿既有 rec 形制）。
- 既有断言同步一枚（沿主理指令）：GPUOVERFLOW rec :547 `== 3` → `== 5`（本票追加两条含该选择器子串的规则＝计数 3→5；该 rec 其余断言与详情串零改动）。除这一枚计数同步外既有断言零改动：GPUSPLIT 三锁、node `_GPUSPLIT_SMOKE`、css served 锁、对齐锚锁全部保持（js/css 既有行未动＝天然绿）。

**S-3 `CHANGELOG.md`＋`MANIFEST.md` 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## gpu-fit (2026-12-06) · OPS-1206-GPUFIT`）＝一句话摘要：二修显卡卡右列溢出——右列 flex:0 0 auto 不可压缩固宽＋4px 贴边呼吸量（前票字号阶梯保留），真机 1400/1920 两视口截图取证单位段完整落框；js 零触碰、契约零变、速度/CPU 卡零影响。MANIFEST 第二节加同拍登记节。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `e61c9ba`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only e61c9ba | grep -vE '^(monitor/monitor\.css|tests/selftest_monitor\.py|CHANGELOG\.md|MANIFEST\.md|\.collab/decisions/DECISIONS\.md)$' | wc -l` ＝ **0**（`DECISIONS.md`＝主理裁定登记笔 DEC-HOST-20261206-GPUFIT-DRAFTSEAT，归因照登沿先例）。untracked 新增面逐枚归因照登＝票本体、`.collab/evidence/` 本票新增取证件、主理残留三枚（`.collab/drafts/PRD-20261206-GPUFIT.md`、`.playwright-cli/`、`.tmp-evidence/`）＋本票 `.scratch/OPS-1206-GPUFIT/`（完工清零后不在场）；除此之外 untracked 零新增。
2. **js 零触碰硬门**：`git diff e61c9ba -- monitor/monitor.js | wc -l` ＝ **0**。
3. **css 规则级锁（verbatim 逐行＋计数）**：
   - 两条新规则逐行 `grep -cF` ＝ 各 **1**：
     `grep -cF '.metric-card[data-mx-section="gpu"] .speed-prefill{flex:0 0 auto}' monitor/monitor.css`
     `grep -cF '.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value{padding-right:var(--st-s-1)}' monitor/monitor.css`
   - 前票三条保留逐行 `grep -cF` ＝ 各 **1**（GPUOVERFLOW :182/:183/:184 verbatim，命令沿前票③-3）。
   - `grep -c 'data-mx-section' monitor/monitor.css` ＝ **5**（起草实跑改前＝3；只允许这五处）。
   - 既有规则未动三枚：`grep -c 'clamp(20px,2.2vw' monitor/monitor.css` ＝ **1**（改前实跑＝1）；`grep -cF '.st-metric__value small{font-size:var(--st-fs-md)' monitor/monitor.css` ＝ **1**；`grep -cF 'min-height:var(--st-fs-stat);white-space:nowrap}' monitor/monitor.css` ＝ **1**（:509 锚 substring 不破坏）。
   - 折行机制未引入：`grep -c 'white-space:normal' monitor/monitor.css` ＝ **0**（改前实跑＝0）。
4. **主套全绿＋新锁**：`python tests/selftest_monitor.py` 退出码 **0**，末行 `%d/%d PASS` 两数相等且总数 **≥74**（73 基线＋≥1 新锁；新断言名逐名 PASS 贴原始输出，含 `gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)`）。
5. **四套核心回归全绿**：`python tests/selftest_proxy.py` ＝ **47/47**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；退出码均 0。
6. **后端与邻面零触碰**：`git diff e61c9ba -- gateway/ monitor/monitor.js monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor-sprite.svg | wc -l` ＝ **0**。
7. **编码守卫**：`python -c "raw=open('monitor/monitor.css','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**（selftest_monitor.py 同款逐件；monitor.js 未动沿开端实跑＝辅检 PRD A-4，js 内 en-dash `\u2013` 转义由 ③-2 diff＝0 覆盖）。
8. **GATEWAY_VERSION 不 bump**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（辅检；主判据＝③-6）。
9. **真机两视口取证（A-1 必交物·PRD 判据直采）**：`npx --yes @playwright/cli@latest` 开 `http://192.168.31.148:8080/monitor`，视口 **1400x900** 与 **1920x1080** 两档各一张全页截图存 `.collab/evidence/`（文件名前缀 `20261206-gpufit-fixed-`），同轮 `getBoundingClientRect` 读数 JSON 存档（同前缀）。每档每张显卡卡一组读数，判据＝`small`（「 / N GB」）右缘 ≤ 该卡内容区右缘 − 4px（内容区右缘＝卡框 right − border − padding；等价判据 `small.right ≤ .speed-values.right − 4`）。截图前确认页面加载新 css＝eval 对拍（`getComputedStyle(document.querySelector('.metric-card[data-mx-section="gpu"] .speed-prefill .st-metric__value')).paddingRight` ＝ `"4px"`，辅证 fetch `/monitor.css` 含两条新规则子串）。读数全绿＝本枚 PASS；截图＋JSON 两样缺任一＝本枚 FAIL（仅 JS/CSS 静态锁不算本枚验收＝PRD A-1 原文）。

### ④ 边界约束

- **票间关系**：本票＝OPS-1206-GPUOVERFLOW（已闭合）修不彻底的二次回流修复；前票三条规则保留（A-4），覆盖须在票面记裁＝PRD §5 要求兑现于本行＋A-4；与 GPUSPLIT/GPUDEDUP/MONFE/PORTPREFLIGHT 零交叠。
- **契约红线**：纯表现层；/ext.json 键面零触（monitor_ext.py diff＝0 机检）；单位文案「 / N GB」与 pv 模板串零动（js diff＝0 覆盖）；不改数据流、不动 toFixed(1)/toFixed(0) 口径（PRD §4）；YAGNI 不入本票＝容器查询、卡宽 minmax 全局调、GiB 名目更正、全卡型溢出普查防修、js 骨架类名重构。
- **已知边界（如实登记）**：宽度预算＝真机真数（②-0，非 E-估算）：1400 视口实测卡内容区 284 → 左列可用 179px；最窄格（grid minmax 280 → 内容区 240）→ 左列可用 135px，左列大数字行 nowrap（util% ≤4 字形＋模式徽章）预算内但余量收窄；若未来出现五位总显存读数（≥100 GB）或超长徽章在最窄格贴边＝命中即回流件另票，本票不预修（沿前票边界登记口径，数值基座已换真数）。
- **运行面**：零重启依赖——monitor.css 随反代换脑生效；selftest 不触在岗 8080/8787；③-9 真机取证触在岗 8080 只读面（浏览器 GET），不写服务面。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-GPUFIT/`，完工前清零；单一工程师席新鲜实例（起草＋施工同＝本席）、同席禁多实例。
- **链衔接与程序**：不 commit（提交归主理人程序·主理派工指令在册）；单 pathspec add 紧邻 commit／禁 add -A／禁 amend／禁 --no-verify／message 挂票号＝主理侧程序知悉。
- **交付与回执**：完工回执＝票路径＋sha[:16]、施工 diff 摘要、③-1..8 全部读数、③-9 两视口截图＋几何 JSON 路径与逐枚读数、新 selftest 总数、`.scratch/` 自查清零。
- **票放行**＝用户裁定起草席自裁放行（DEC-HOST-20261206-GPUFIT-DRAFTSEAT），v1 即放行稿、起草与施工同轮连续。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`monitor/monitor.css`、`tests/**`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-GPUFIT.md`、`.collab/evidence/**`（本票取证存档面·主理派工指令增列）
- deny_globs：`monitor/monitor.js`、`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`.collab/decisions/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_monitor.py` 全绿退出码 0（≥74/74）＋③-5 四套回归全绿＋③-2 js diff＝0＋③-6 后端/真源/邻面 diff＝0——测试环境判据；③-9 真机几何判据＝QA 面换脑后可判（css 对在岗 8080 即时生效）。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜机制裁＝css `flex:0 0 auto`（不采 grid 化共享规则）**：grid 路线＝`.speed-values` 改 `grid;minmax(0,1fr) auto`——`.speed-values` 为速度/CPU/显卡卡共享规则（:174-177），改共享本体＝违本票「:174-176 零改写」禁动面＋波及非显卡卡（A-3 邻面零位移判据反被机制自伤）；gpu 作用域下 `flex:0 0 auto` 覆盖 :175 的可压缩性（specificity (0,3,0)＞(0,1,1)）＝共享规则本体零动、非显卡卡选择器结构上零命中。js 路线（骨架加类/参数化）撞 js 整件 diff＝0 硬门，不采。intake 给的两择一按此裁前者。
- **A-2｜呼吸量机制＝右列值 `padding-right:var(--st-s-1)`（4px）**：`justify-content:space-between`＋右列不可压缩＝右列容器右缘恒贴内容区右缘（收缩全落左列），呼吸量必须做在右列**框内**而非外边距（margin 不占内容区＝仍贴边）。padding 在 span（.st-metric__value）上＝small 右缘到内容区右缘距离恒＝4px，**构造恒等式与内容宽度、视口档位、读数位数无关**（③-9 判据等号稳）；不取 --st-s-2(8px)＝最窄格左列可用再减 4px 无必要；数值走令牌不走魔法数。替代案 small{margin-right} 同恒等式但把呼吸量计入内容宽＝语义绕，弃。
- **A-3｜宽度预算改真机真数（前票 E-估算已被真机证伪）**：②-0 全部为 Playwright 直测值——内容区 284、右列内容固宽 93（span 左 283→small 右 376）、gap 8（:182 GPUOVERFLOW 已生效档）、padding-right 4 → 左列可用 179px（1400 视口）／最窄格 135px。本票③判据核心不再是字号数值预算，而是③-9 真机几何读数＝「整体落框」直接可判；字号阶梯不重定（A-4 保留）。
- **A-4｜GPUOVERFLOW 三条 :182-184 保留（覆盖记裁＝PRD §5 义务兑现）**：真机坐实 22px 阶梯生效且字号非根因，但阶梯＋缩单位＋收间距三条是宽度预算成立的必要条件（右列 93px 档 vs 32px 满档 ≈140px+），拆掉即回退；本票不覆盖不替换，只追加。
- **A-5｜既有计数断言同步 3→5（唯一既有断言改动）**：GPUOVERFLOW rec :547 `count(b'data-mx-section="gpu"]') == 3` 因本票追加两条同族选择器规则须同步 ==5；沿例＝计数锁随规则追加同步改数先例（GPUOVERFLOW 立锁时即按改后计数 3 立值）；该 rec 其余断言与详情串零改动；新 rec 注明沿例。
- **A-6｜新断言名**＝`gpu right column fit: incompressible right column (flex 0 0 auto) + 4px edge breathing (css)`；单 rec 承载两条 verbatim＋计数锁（沿 GPUOVERFLOW 单 rec 多断言形制）。
- **A-7｜GATEWAY_VERSION 不 bump**：css 属静态资产内容维护，网关代码零改动（沿 GPUSPLIT/GPUOVERFLOW「前端渲染面维护不占 rev 号」先例）；③-8 辅检钉 rev17k。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- 0 枚（用户裁定 A-x 全部起草席自裁＝DEC-HOST-20261206-GPUFIT-DRAFTSEAT 在册；视觉方向用户原话已定＝不溢出＋PRD A-1~A-5 判据直采；机制与数值属技法面＝本席 A-1/A-2/A-3 自裁；票面无遗留未裁面）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（纯表现层缺陷二次修复，无新机制/新状态引入——css 规则非状态机机制）；三域归属＝仓机制层（前端表现层）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝缺陷修复类输入，产品闸不适用＝用户原话＋产品席 PRD 件（`.collab/drafts/PRD-20261206-GPUFIT.md`）即验收样张（PRD 判据 A-1~A-5 直采入③）；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝机械判据③-3/③-4＋真机取证判据③-9（本票起真机取证入机械闸＝前票③-9「非机械不入闸」通道关闭）；投递前对账槽行＝不适用（本票工件不引用 claim 登记表实例件——A-3 宽度预算取自主理真机取证件＝链上实物读数，非估算主张）。

## 可施工性判定（起草席自评）

- 挂点实读在册：根因六条取证（②-0，全部真机实测值＋当轮现读行号 verbatim）；插入位＝css 现读 :184 之后（该三条 verbatim 已在 :182-184 现读）；tests 插入位＝现读 :552 GPUOVERFLOW rec 之后；同步位＝现读 :547 计数锁；`css = m.answer("/monitor.css")` 变量在场；改前对拍计数实跑＝`data-mx-section`(css) **3**、`clamp(20px,2.2vw` **1**、`white-space:normal` **0**、`min-height:var(--st-fs-stat);white-space:nowrap}` **1**、GPUOVERFLOW 三条各 **1**、编码守卫三件 ok、基线五套 **73/47/18/6/15**、rev17k 钉 **1**。
- 判别力自评：③-2/③-6 对「动了 js/后端」判红；③-3 verbatim 两枚＋前票三条保留锁对「规则走样/覆盖前票」判红，计数锁对「选择器扩面/既有规则被改写/引入折行」判红；③-4 新断言对「规则未落/字节级走样」判红（响应体级＝与浏览器实际下发同面）；③-9 对「自测绿但真机没修好」判红（本票新增主闸）；③-1 对越领地判红；③-7 对编码走样判红。
- 未实跑面（留本席施工后 QA 复跑）：③-9 真机读数属施工完成后跑；构造恒等式（A-2）保证其在判据内成立，若读数异常＝根因外溢即回流件。判定＝**可施工**，无阻塞点。

—— 工程席（engineer-5，起草＋施工一体）· OPS-1206-GPUFIT v1 · 开端 HEAD 实测 `e61c9ba`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

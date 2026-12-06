# OPS-1206-GPUDEDUP 监视页显卡行「显存 · 显存」文案去重（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`OPS-1206-GPUDEDUP`
- 票名：/monitor 显卡卡副行「X / Y GB 显存」去「 显存」二字，消与后段「显存利用率」连排重复
- 票型：**维护票（微档·L3 载体＝施工票通道）**
- 来源＝人类输入 INTK-0036（指令类，B1 登记 ledger.jsonl 第 36 笔，sha256＝`39a875a9c918513318f2c511b465a6f21388de8c3ae7c51c934b5f56788a472d`，输入件 `.scratch/intake-20261206-monlabel.txt` 现读）。用户原话（2026-12-06 10:36）逐字：⟦把显卡的以上数据中 "显存 · 显存" 改成 " · 显存"⟧；目标样张（输入件内）：⟦61.5 / 72 GB · 显存利用率 64% · 编码 0% · 解码 0% · 86°C · 300/300 W · 2,385 MHz · PCIe Gen5 ×8⟧。
- 开端读数（起草席当轮实跑）：ANCHOR＝`5975445`；`git status --porcelain`＝空（0 行）；`git rev-parse --short HEAD`＝`5975445`；index.lock＝NO_INDEX_LOCK。基线套（当轮实跑，退出码均 0）：selftest_monitor **67/67**、selftest_proxy **46/46**、selftest_gateway_status **18/18**、selftest_registry **6/6**、selftest_daily_report **15/15**。
- 起草席位／修票权席位：架构席
- 修订记录：**v1**（初稿；本票放行前零施工）

### 分档判据读数（微档入档）

- 声明闭集文件数＝**4**（写集具名枚数现数：monitor/monitor.js、CHANGELOG.md、MANIFEST.md、＋条件面 tests/selftest_monitor.py 见 S-3；不含票本体）——≤5 微档阈值命中。
- 入线四词预核＝本仓无该词表放行登记在册（沿 OPS-1206-MONFE 先例形制），不适用申明一行。
- 入档结论＝**微档**；错判即红条款未触发申明。
- 攒批枚数账＝不适用（单票，无攒批票族）。

### 准入自查（票面自证）

1. **零对外契约变更**：/ext.json 键面与形态零改（文案改动纯前端渲染层）；/gateway/status、/v1/capabilities、/health、/ports、/metrics、/slots 零触碰。
2. **口径已裁**：删改范围由用户原话直接裁定（见 A-1），零未裁面候裁（H 节 0 枚）。
3. **可机械验收**：③节＝命令＋期望读数（静态锁两项＋主套＋四回归＋编码守卫）。
4. **不触真源**：monitor_ext.py 零触碰；/ext.json 字段真源零触碰。

### 影响面分析必答栏

- 装载面变化：monitor.js 装载路径与触发范围零变化（反代换脑随静态面生效）；变化＝显卡卡副行 parts 数组首项模板串尾部两字符＋一空格删除（monitor.js :489 现读定位）。
- 用户会话面变化：/monitor 页显卡卡副行「X / Y GB 显存 · 显存利用率 Z%」→「X / Y GB · 显存利用率 Z%」（用户样张即此）；其余卡与其余段零变化。
- 反例枚举（明确不影响面）：①「显存利用率 X%」段文字零变——判据＝同文件 :490 现读 `parts.push("显存利用率 " + fmt(g.mem_util) + "%")` 不在写集改动行内；②/ext.json 输出零变——判据＝`git diff <ANCHOR> -- monitor/monitor_ext.py | wc -l` 期望 0（③-5 机检）。

---

## 票体四字段（自包含）

### ① 目标

删除显卡卡显存量模板尾「 显存」二字（含前导一空格），消除与紧随「显存利用率」段的字样重复；渲染结果对齐用户样张。单文件单行文案改＋登记两节。

### ② 规格

#### ②-1 声明闭集（本票唯一可写仓内面）

```
monitor/monitor.js                       (S-1 单行文案)
CHANGELOG.md                             (S-2 登记节)
MANIFEST.md                              (S-2 登记节)
tests/selftest_monitor.py                (仅 S-3 条件面：现读确认无断言锁「GB 显存」样张——grep "GB 显存" 与 grep "显存" 于该文件，命中仅 :180/:251 fixture 键名 mem_total_mib/mem_used_mib，零文案断言；若施工时活体发现锁，停手回流修票，禁自行改测)
.collab/tickets/OPS-1206-GPUDEDUP.md     (本票本体，登记面，不计施工验收 diff 面)
```

其余全部不入闭集零触碰，含：`gateway/**`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`。

#### ②-2 禁动面

- `gateway/` 全域 diff＝0（③-5 机检）；`monitor/monitor_ext.py` diff＝0（/ext.json 真源零触）。
- `monitor/monitor.html`、`monitor/monitor.css`、`monitor/ext.js` diff＝0。
- monitor.js 内除 :489 该行外其余行零触碰（③-2 静态锁＋③-5 联合判定：monitor.js diff 面仅属该一行邻域）。
- 「显存利用率」「编码」「解码」「温度」「功率」「时钟」各 parts 段零触碰。

#### ②-3 逐条施工规格

**S-1 文案去重·monitor.js :489 单行**：
- 现读行 verbatim（:488-489 上下文，改动仅 :489 模板串尾）：

```
      if (g.mem_used_mib != null && g.mem_total_mib)
        parts.push(`${(g.mem_used_mib / 1024).toFixed(1)} / ${(g.mem_total_mib / 1024).toFixed(0)} GB 显存`);
```

- 改后行 verbatim：

```
        parts.push(`${(g.mem_used_mib / 1024).toFixed(1)} / ${(g.mem_total_mib / 1024).toFixed(0)} GB`);
```

- 施工纪律：仅删「 显存」（一空格＋两汉字）；模板串结构、反引号、分号、缩进零扰动；CRLF 行尾与无 BOM 保持（③-6）。

**S-2 `CHANGELOG.md`＋`MANIFEST.md` 登记**：倒序置顶新增节（不占 rev 号——网关代码零改动、GATEWAY_VERSION 不 bump；节名样张 `## monitor-label (2026-12-xx) · OPS-1206-GPUDEDUP`）＝一句话摘要：显卡行显存量文案去「 显存」二字消「显存 · 显存」连排重复，纯前端渲染层零契约。MANIFEST 第二节加同拍登记节。

**S-3 条件面（预期不启用）**：现读确认 tests/selftest_monitor.py 无锁「GB 显存」文案断言；若施工当轮活体检出锁（禁改判据语义，只准同步期望值）→ 属闭集内合法改动；若锁属其他语义 → 停手回报回流修票。预期施工笔 tests/ diff＝0（③-5 内嵌判定）。

### ③ 验收标准（全机械可判）

> 母本仓根跑，基线＝ANCHOR `5975445`；回执逐条附命令原文与读数。禁 git 写操作（验收全程只读 diff）。

1. **闭集核验**：`git diff --name-only 5975445 | grep -vE '^(monitor/monitor\.js|CHANGELOG\.md|MANIFEST\.md|tests/selftest_monitor\.py|\.collab/tickets/OPS-1206-GPUDEDUP\.md)$' | wc -l` ＝ **0**（若主理登记笔在场，逐枚归因照登沿 MONFE 先例）。
2. **靶面静态锁**：`grep -c "GB 显存" monitor/monitor.js` ＝ **0**；`grep -c "显存利用率" monitor/monitor.js` ＝ **1**（后段零变辅证）；`grep -c " 显存\`" monitor/monitor.js` ＝ **0**（模板尾残留锁）。
3. **本票主套全绿**：`python tests/selftest_monitor.py` 退出码 **0**，末行 `67/67 PASS`（S-3 条件面未启用＝总数不变；启用则 ≥67 且逐名 PASS 贴原始输出）。
4. **四套核心回归全绿**：`python tests/selftest_proxy.py` ＝ **46/46**；`python tests/selftest_gateway_status.py` ＝ **18/18**；`python tests/selftest_registry.py` ＝ **6/6**；`python tests/selftest_daily_report.py` ＝ **15/15**；退出码均 0。
5. **后端与邻面零触碰**：`git diff 5975445 -- gateway/ monitor/monitor_ext.py monitor/ext.js monitor/monitor.html monitor/monitor.css tests/ | wc -l` ＝ **0**（tests/ 零 diff＝S-3 未启用坐实）。
6. **编码守卫**：`python -c "raw=open('monitor/monitor.js','rb').read(); assert not raw.startswith(b'\xef\xbb\xbf') and b'\r\n' in raw and b'\n' not in raw.replace(b'\r\n', b'')"` 退出码 **0**（CRLF＋无 BOM＋无混行尾——实核基线该件 CRLF noBOM）。
7. **GATEWAY_VERSION 不 bump**：`grep -n 'GATEWAY_VERSION = "rev17k"' gateway/collector_proxy.py | wc -l` ＝ **1**（辅检；主判据＝③-5）。

### ④ 边界约束

- **票间关系**：与 OPS-1206-MONFE（已收口闭合）同文件不同行段——本票改动行 :489 不在 MONFE 施工段（其改动居节奏/状态行/曲线函数区），无交叠；与 ext.js 归档退役票零交集。
- **契约红线**：/ext.json 键面零触（monitor_ext.py diff＝0 机检）；所有本地路由既有边界不破。
- **运行面**：零重启依赖——monitor.js 随反代换脑生效；测试不触在岗 8080/8787。
- **施工面纪律**：临时工作物只落仓根 `.scratch/OPS-1206-GPUDEDUP/`，完工前清零；单一工程师席新鲜实例、同席禁多实例。
- **交付与回执**：完工回执先行＝开端 HEAD＋写入清单（字节数＋sha256 前→后）＋③七条读数＋`.scratch/` 自查；落位由主理人程序定。
- **链衔接**：单 pathspec add 紧邻 commit；禁 add -A／禁 amend／禁 --no-verify；commit message 挂票号。
- **票放行**＝主理人程序确认；本票 v1 起草不启施工。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化）

- path_globs：`monitor/monitor.js`、`tests/**`、`CHANGELOG.md`、`MANIFEST.md`、`.collab/tickets/OPS-1206-GPUDEDUP.md`
- deny_globs：`gateway/collector_proxy.py`、`gateway/ledger_watchdog.py`、`gateway/paths.py`、`monitor/monitor_ext.py`、`monitor/ext.js`、`monitor/monitor.html`、`monitor/monitor.css`、`monitor/monitor-sprite.svg`、`tests/selftest_proxy.py`、`tests/selftest_gateway_status.py`、`tests/selftest_registry.py`、`tests/selftest_daily_report.py`、`tests/selftest_watchdog.py`、`config.json`、`config.template.json`、`reporting/**`、`data/**`、`logs/**`、`README.md`、`INSTALL.md`、`docs/**`、`.collab/drafts/**`、`D:\Strata-toolkit\**`
- 灰度判据（票内声明字段·decision-pack 读取）：`python tests/selftest_monitor.py` 全绿退出码 0（≥67/67）＋③-4 四套回归全绿＋③-5 后端/邻面/tests diff＝0——测试环境判据，不依赖换脑、不依赖在岗服务。
- 席位 ID／票 ID／哈希：由状态机签发，非人工填写

## 票裁已决（A-x·起草席决；推翻走回流件）

- **A-1｜删改范围＝「 显存」三字符（一空格＋两汉字）**：用户原话⟦"显存 · 显存" 改成 " · 显存"⟧直接裁定；GB 保留（样张「61.5 / 72 GB · 」含空格连排）；不再加任何替代措辞（YAGNI）。
- **A-2｜验收以静态锁＋回归为主，不新增专项断言**：文案级删两字无可断言行为面；「显存利用率」段由 ③-2 第二锁兜住；新增断言徒增桩面（沿微档 YAGNI；若主理要求锁样张可修票补 S-4）。

## 候裁单列（H-x·决策者/主理人拍板，本席不裁）

- 0 枚（文案样张已由用户原话裁定，无未裁面）。

## 临时口径登记行＝不适用

三问可答字段＝豁免直送·仅在场性（纯文案维护微票，无新机制引入）；三域归属＝仓机制层（前端渲染面）；威胁实例背书＝不适用（非威胁类，一行申报）；产品闸状态＝豁免直送通道依据＝INTK-0036 指令类人类输入直接路由（B1 登记在册）；止痛归因声明＝不适用（无损耗口径命名）；回执收口并笔申明＝不适用（起草席无放行登记字段）；产品符合性确认＝票内可测验收③-2 规则清单在岗（样张对齐可判）。

## 可施工性判定（架构席自评）

- 挂点实读在册：monitor.js :489 目标行 verbatim 已贴②-3；:490 邻行现读佐证零触面；tests 锁面 grep 现读（零文案断言）；基线五套读数当轮实跑。
- 判别力自评：③-2 对「未删/删错位置/误删显存利用率」判红；③-1/③-5 对越领地判红；③-6 对编码走样判红。
- 判定＝**可施工**，无阻塞点。

—— 架构席 · OPS-1206-GPUDEDUP v1 · 开端 HEAD 实测 `5975445`（git -C C:\Work\Projects\token-ledger-proxy rev-parse --short HEAD）· 起草实核居本仓 .collab/ · 2026-12-06

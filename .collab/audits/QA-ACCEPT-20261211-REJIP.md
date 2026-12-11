# QA-ACCEPT-20261211-REJIP · INTK-0008（直修单）独立验收判词

- 日期：2026-12-11 · 席位：QA（沈得严·fresh eyes 独立实例）· 载体：租约段＋B5 · 验收档＝直修单独立验收（真机运行时面＝直修档硬项）
- 对象：INTK-0008（拒绝查看面行上增来源 ip 展示）· 功能件 commit `61c5fe1f3f79ec89d11ed73b1f8d6dc3e8f80bba`（HEAD 现读＝该 commit）← 开工锚 `dd2aac87fda64892afc1852fed5ac90f62e0bc83`
- 租约现读＝`.collab/ledger/leases.jsonl` 尾行（ts 2026-12-11T14:07:58Z·ticket_id=INTK-0008·path_globs=["monitor/monitor.js","tests/**"]·hash `95beeb428b56b4df7cc4f9065296b13587a0ee31f4f6ae4feff3d1f8c2d4c360`·会签 architect:INTK-0008-FG-REJ-IP-1）＝与派工知会一致 ✓
- 对照件（非判据）＝`.collab/returns/engineer/RET-INTK-0008.md`（sha256 现算 `3e5cc340f2116110414c7cae773ee78d19fea0f47bf54bd384b6b4e16e073fe2`）
- 独立验收申明：工程师申报读数逐条自行现跑对账（两套 selftest 全套现跑取现值＋服务面字节自取现算＋**自搭 node DOM smoke 渲染取证**＋编码直探针＋diff 面现读＋语义面函数体闭扫），未照抄回执读数。全程 git 只读（log/show/diff/status），零 git 写。取证留证＝`.scratch/INTK-0008/`（served 字节＋rejects.json＋render_smoke.js＋renderRejects.js 抽取件）。

## 一、逐判据三态读数（七条·全绿）

1. **commit 闭集＝PASS**：`git show --name-only 61c5fe1`＝恰好两文件 `monitor/monitor.js`＋`tests/selftest_monitor.py` ⊆ 租约 path_globs ✓；parent＝`dd2aac8`＝与回执开工锚对合 ✓；message 前缀 `INTK-0008:` ✓；diffstat `+20 −1`（回执 §六 `2 files changed, 20 insertions(+), 1 deletion(-)` 对合 ✓）；`gateway/` 不在 diff 面＝零触 ✓。
2. **改动面现读＝PASS**：monitor.js hunk＝现读 :804-:806＝插 `const ip = r.ip ? \` <span class="muted">${esc(r.ip)}</span>\` : "";` 一行＋行时间单元格 `<td>` 内 `${method}` 后插位 `${ip}`＝与回执 S-1 verbatim 逐字对合 ✓；拒行结构零变（拒徽章＋八 `\u2013` 数值格照旧）✓；`tests/selftest_monitor.py` hunk＝:414 后单 hunk `+18 −0`＝纯追加一枚静态锁，既有锁面零触 ✓；`colspan="9"` 计数＝**5**（工作区 grep＝5／served 字节＝5／parent commit 字节＝5＝改前改后恒 5）✓；`const ip = r.ip` 全文计数＝**1** ✓；**四处 IDS 闭集零触**＝parent :118/:764/:988/:1259 vs 现态 :118/:782/:1006/:1277（后三处行号位移＝纯因 :416 段 +18 行插入）＝四块 IDS 块逐字节 identical ✓。
3. **回归独立现跑＝PASS**：`python tests/selftest_monitor.py` → **81/81 PASS·exit 0**（现跑现值＝与申报 81/81 对账合；新锁具名行在场＝`PASS reject rows carry the source ip as muted small text (INTK-0008): … iptpl=True rowip=True colspan9=5 ipcount=1`）；`python tests/selftest_proxy.py` → **93/93 PASS·exit 0**（现值与申报 93/93 对账合）；红集零恶化（两套红集均空）。
4. **编码探针＝PASS【直探针】**：`monitor/monitor.js`＝noBOM＋CRLF 1132／孤立 LF **0**／孤立 CR 0／64,211 字节 ✓；`tests/selftest_monitor.py`＝noBOM＋CRLF 1603／孤立 LF **0**／孤立 CR 0／90,061 字节 ✓——字节数与回执 §一（64,211/90,061）对合；两文件 sha256[:16]＝`466155e7ed07a052`／`b0806ff578bb422a`＝与回执 §一 申报值逐字对合 ✓；`git diff HEAD` 对该两文件空＝工作区与 commit 面零差 ✓。
5. **真机运行时面＝PASS【本席自取自算·申报 iptpl/rowip 针未采信】**：
   - `GET http://127.0.0.1:8080/monitor.js`（免 key 白名单径）→ **200·64,211 字节**＝served 字节现算：ip 模板串在场 **True**＋`${route}${method}${ip}</td>` 在场 **True**＋colspan9=5＋ipcount=1；**served 字节 sha256[:16]＝`466155e7ed07a052`＝工作区文件＝commit 面文件＝三面对齐字节相等**＝在岗 8080 下发面即新代码 ✓。
   - `GET /ledger-rejects?limit=2`（带 key）→ **200**·`ok=true·count=2·total=4418`·rows=2 枚**全部含 `ip` 键**（ips＝`["192.168.31.197","192.168.31.197"]`）✓。
   - **渲染级取证（本席自跑）＝node DOM smoke**：renderRejects 函数体从 **served 字节**（非工作区拷贝）verbatim 抽取→eval 执行＋stub DOM 喂两枚拒行（r1 带 ip＝192.168.31.197／r2 ip 空）→ 渲染 HTML 实读数：r1 行含 `<span class="muted">192.168.31.197</span></td>` **true**（ip 小字渲染在位·插位紧随 method 小字）；r2 空 ip 行不出空 span（回落 `""` 分支正确）；两行 td 计数 **18**＝行 9 列结构零变 ✓。
6. **语义面＝PASS**：commit 不在场 collector_proxy.py（diff 面两文件坐实＝gateway/ 零触＝鉴权/白名单/face_of 语义面代码零变）；renderRejects 函数体（现读 30 行）闭扫 `authorization|whitelist|白名单|face_of|apikey|api-key|sk-strata|Bearer` → **命中 0**（函数体内仅两行涉 ip＝展示面）＝ip 只入展示不触鉴权语义 ✓。
7. **裁决册对账＝命中（登记状态如实登记）**：字面串 `DEC-HOST-20261211-FG-TRUST-PROOF` 现读 `.collab/decisions/DECISIONS.md` **命中**＝:181 行·文件尾段（append 尾段在岗）✓；登记状态＝该笔居工作区**未提交**态（`git diff` 对该件 +5 行·`git log -1` 停 12f279f）＝登记笔已落工作区未上 commit 链＝归主理代记面（该件非本席修·沿 CHANGELOG/MANIFEST 主理代记成例·本席不判笔面只供读数）。

## 二、红黄计数

- **红＝0**：判据 1-7 全绿，无缺陷票触发。
- **黄＝2（登记项·不阻收口）**：
  1. 裁决册/CHANGELOG 登记笔居工作区未提交态（DECISIONS.md +5 行／CHANGELOG.md +4 行）＝主理代记面在途笔，呈主理收口时一并落 commit。
  2. 回执 §七-2 自陈「浏览器截屏级取证不在工程席授权面」＝本席已以 node DOM smoke（served 字节抽取执行）补渲染级读数＝运行时结果面证据由本席取证在场；如决策者另需像素级截屏，非本判据集硬项，登记备查。

## 三、签结语

**PASS＝建议收口 INTK-0008（直修轨）。** 核心主张逐条独立现跑坐实：①ip 展示落地＝renderRejects :805-:806 两行改动 verbatim 现读对合＋四处 IDS 零触＋colspan9 恒 5；②回归无恶化＝monitor 81/81（新锁在场）＋proxy 93/93 本席现跑现值；③运行时面三面对齐＝工作区＝commit＝served 字节相等＋ledger-rejects rows ip 键在岗＋**渲染级 node smoke 实渲染 ip muted 小字**（机械锁绿未用于凑签＝渲染结果面以本席取证工件为输入）；④语义边界＝ip 纯展示·鉴权面零触（commit 不在场＋函数体闭扫零命中）；⑤写域纪律＝本席仅写 `.collab/audits/` 本判词＋`.scratch/INTK-0008/` 取证，tests/ 共写权零动用（无缺陷＝零写）。

## 四、哈希链

- 判据源＝派工知会（主理投递）＋票面 INTK-0008（租约段承载·`.collab/ledger/leases.jsonl` 尾行 hash `95beeb428b56b4df7cc4f9065296b13587a0ee31f4f6ae4feff3d1f8c2d4c360`）
- ← 工程席完工回流件 sha256 `3e5cc340f2116110414c7cae773ee78d19fea0f47bf54bd384b6b4e16e073fe2`（现算）
- ← 功能件 `61c5fe1f3f79ec89d11ed73b1f8d6dc3e8f80bba` ← 开工锚 `dd2aac87fda64892afc1852fed5ac90f62e0bc83`（HEAD 现读＝61c5fe1）
- ← 被验件 sha256[:16]：monitor.js `466155e7ed07a052`（工作区＝served 字节相等）／selftest_monitor.py `b0806ff578bb422a`
- ← 本件 sha256＝见落盘实算（随投递消息报值）

## 五、投递前对账与纪律回执

1. 投递前对账槽行＝**不适用**：本判词不引用 claim 登记表实例件内主张（全部锚点＝本仓代码/commit/served 字节现读＋本席现跑读数·沿 CWDEMPTY 判词先例口径）。
2. 验收全程 git 只读：零 commit/checkout/reset（仅 log/show/diff/status）。
3. 在岗零扰：8080 在岗服务未触未重启（只读 GET）；本席零进程残留（node smoke 为单次前台执行已退出）。
4. 取证落位＝`.scratch/INTK-0008/`（受票号命名·判词已录全部读数＝留证不依赖工件残存；主理收口后可清）。
5. 跨席经主理：未与产品/架构/工程直连。
6. 本席自产面＝`.collab/audits/` 本判词＋`.scratch/INTK-0008/`＝写域在册；tests/ 共写权零动用；缺陷票零出（红＝0）。
7. 机械锁绿≠验收绿申明：被验面含渲染结果类＝验收输入含本席渲染取证工件节（node DOM smoke 实渲染读数）＋运行时回读工件（served 字节/rejects.json 落 .scratch）；selftest 绿仅作对账项不单独作判。

—— QA 席（沈得严）· INTK-0008 独立验收判词 · 2026-12-11 · 全程 git 只读＋独立现跑。

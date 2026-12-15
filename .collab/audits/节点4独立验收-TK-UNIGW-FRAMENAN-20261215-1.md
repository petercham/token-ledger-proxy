# QA 节点4 独立验收判词 · TK-UNIGW-FRAMENAN-20261215-1（fetch-frame 主数值位 NaN 缺陷修复）

- 验收席＝QA 分票席位（qa-framenan 新实例·fresh 视角·不采信工程席自读数）·当轮现跑·2026-12-15
- 被验施工笔＝`f93eb94858a3c3fd0a1032753d1e5d399a223699`（恰两枚·标题含票号·Refs trailer 带票面路径）
- 票面真源＝`.collab/tickets/TK-UNIGW-FRAMENAN-20261215-1-framenan-nan.md`（正文＋rev-2①-⑦ 全读·state=1·ticket_type=缺陷·ledger_hash e8a7a522 seq=111 在册·黄1 勘正读法＝C8 零触天然保持无需滚钉）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现跑直证：笔一 line 40 ts `2026-12-15T05:07:24Z`·hash `586e071afcc33b980a0978ec5cd1018a1c9521e8c520c8bb651fc4d725ceb73f`·countersign `architect:791923a1ccafd65a`·path_globs=["monitor/monitor.js","tests/**"]；笔二 line 41 ts 同·hash `680a553cba336251a0bc5db102dc5a35526b901e3d856a9e602f83df3bf67dd7`·countersign `architect:be29fd0e6af1b92b`·path_globs=[".collab/returns/engineer/"]＝两 countersign 与 OBSFACE 收口登记件预登记面值（791923a1ccafd65a／be29fd0e6af1b92b）恒等✓＝与回执 §头两笔逐字段恒等✓
- 施工回执件＝`.collab/returns/engineer/TK-UNIGW-FRAMENAN1-施工回执-v1.md`（完成型·untracked 候收口笔带·自报读数供对拍·本件读数为真源）
- 现场现势＝8080 服务在位（`/health` 200 现读·全程零杀零触）／1101/2001/3001 三腿与 8787 零触；本席只读现读＋阅后即焚工序
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数＋本窗截图工件）

## 总结论

**红 0 · 黄 0 · 绿 8（V-1…V-8 全臂）· 备注 5 · 观察 2 · 总判＝通过（收口门绿）**

渲染结果类对象验收输入两型成物在册＝①渲染取证工件节（本窗 `#metrics` 区截图＋七卡 DOM 逐枚读数 JSON 现读）②人类核验（本席亲读截图＝四卡 en-dash 缺位形＋capability 卡非裸 1＋标量子行在场 视觉坐实）＝不以机械绿凑签（席位纪律在岗）。

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-1 写域对账＝绿
- `git show --stat f93eb94`＝**恰两枚**＝`monitor/monitor.js`（+37 −9）＋`tests/selftest_monitor.py`（+236）＝全落租约笔一射程（monitor/monitor.js exact＋tests/**）✓名册零越界✓
- 工作树同态＝`git diff HEAD --stat -- monitor/monitor.js tests/selftest_monitor.py` 空＋`git diff HEAD --stat -- monitor gateway config.json data-defs docs` 空＋`git status --short` 仅两枚 untracked（回执件候收口笔带＋`.playwright-cli/` 会话痕迹目录＝非码面）
- `git diff 65e64f0..f93eb94 --name-only`＝恰两枚＝rev-2 转正笔至施工笔间零夹带✓；零触面坐实＝`gateway/**`／`data-defs/**`／`docs/**`／`config.json`／申报件全程零写✓

### V-2 修复形状现读＝绿（四形逐款对判词）
1. **fmt 卫臂**（:45-54 现读）＝`n == null || typeof n === "boolean"` →en-dash→其余 `Number(n)` 后 `Number.isFinite(x)` 封顶（字符串/NaN/Infinity 全拦）→否则 toLocaleString＝字面 NaN 在格式化器层封顶＝两调用点同护＝判词2✓（旧链 `Number.isNaN(n)` 严格判不拦非数值＝复算成立）
2. **fillFrameCard 主数值位腿**（:701-715 现读）＝`numPair = scalars.find(([, val]) => typeof val === "number" && Number.isFinite(val))` →有＝`rateParts(numPair[1])`（现势语义保留）→无数值标量有数值数组＝`fmt(arrays[0].length)` 降级计数→皆无＝`\u2013`（en-dash 缺位律）＝取值序①→②→③对判词1✓；字符串/布尔标量只入 sub 明细行（:716-721 现腿零改）✓
3. **元数据腿同步**（:763-776 现读）＝与主数值位腿同款 numPair 三臂＝`grep -c "const numPair = scalars.find"`＝**恰两枚**＝两腿共用取值序行零分叉＝判词3✓；旧链 `typeof first === "number" ? rateParts` 全文件**零残留**（grep exit=1）＋`const first = scalars[0]` 零残留✓
4. **fail-soft unavailable 臂零改**＝catch 臂 :724-729 一行 `unavailable`（`<span class="muted">`）逐字节与 OBSFACE 窗现读形一致＝判词5✓
- 独立 grep 镜像钉＝`monitor.js` 全文件对 G-O3 十三枚域字面（ports_table/capability_cards/unified_ports_table/hosts_table/lanes_panel/report_rows/event_stream/facade/status-ports/status-hosts/lanes-diag/report-tenants/ws-events）＝**hits=[]**✓＝判词4 零扩保持

### V-3 G-N1 真值臂＝绿（本席自有工序全跑·key 阅后即焚）
- 工序＝原始字节备份两册（`.scratch/…/facade_keys.orig.bin` sha `d48ff5c1…`／`auth-keys.orig.bin` sha `723194b7…`）→本席自生临时裸 key（fp8＝`f07d22fb` 标签 `FRAMENAN-QA-GN1-tmp`）种入两册（fp8→label 平映射沿 G-O6/keys_shape_ok 形制）→playwright 开 `http://127.0.0.1:8080/monitor`＋localStorage `strata.apikey` 注入→reload→三拍静置后逐卡读数
- **七枚 fetch-frame 卡 DOM 逐枚读数**＝status-ports/status-unified/status-hosts/lanes-diag（`/facade/status`）数值位全 **`–`（en-dash 缺位形）**＋sub 行 `role local-split`/`last_good gen-image` 在场＝payload `ports[]` 对象数组＋`in_flight` 映射两列不入＝无数值标量无数值数组＝票面三形之 en-dash 合法形✓；status-capability 数值位＝**非布尔裸显**（`1755188.14 GB/s` 见 V-7 定性）＋sub 行 `ok true`/`routable false`/`server_time 1797312636` 三子行在场✓；report-tenants/ws-events（无 source_face 元数据卡）数值位 `–`✓
- **DOM grep NaN＝0**＝页面 body 全文 `NaN` 计数 **0**＋卡集内 NaN 卡集 `[]`✓
- 带 key `/facade/status`＝200／摘 key 后＝401（闸非一次性）✓
- **截图工件补链**＝`.collab/evidence/GN1-QA窗-fetchframe真值臂-20261215.png`（sha256 `7e1e0dec0e6b298c55f6b7315b87a9ccb407809b4135c9eaabce7fd6d627a268`·`#metrics` 区元素级取证＝七卡全览＋数值位/sub 行直读可辨）＝工程席图像件误删（sha `8abe3b82…` 在册但图像不在盘）之补链件＝本窗出图像件坐实 G-N1 截图格（处置随登备注①）

### V-4 G-N2/G-N3＝绿
- `python tests/selftest_monitor.py` 现跑＝**92/92 PASS**（基线 85＋新 7＝只增）
- 基线零回改＝`git diff f93eb94^..f93eb94 -- tests/selftest_monitor.py` 删除行数＝**0**（纯增量）✓
- 新七枚具名 PASS 行现读在册＝①fmt guard arm 静态锁（guard=True）②value-order both legs＋旧链零残留（legs=2 old=False）③G-N2 卫臂五臂（`fmt("local-split")/fmt(true)/fmt(null)/fmt(undefined)/fmt(NaN)` 全出 `–`＋正臂 `fmt(1234.5)='1,235'`）④G-N1 取值序三臂＋元数据布尔卡禁 1（a='–' b='42<small>MB/s</small>' c='3' meta='–'）⑤G-N3 sub 标量子行（role/active/server_time 渲染如常）⑥G-N5 fail-soft 一行 unavailable⑦DOM grep NaN=0（hits=[]）
- 现场标量子行不破（G-N3 页面格）＝真值臂四卡 `role local-split`/`last_good gen-image`＋capability 三子行 DOM 现读在场✓

### V-5 G-N4 五册点名＋全册＝绿
- 点名五册现跑＝monitor **92/92**／observability_container **26 passed 0 failed**／plugin_registry **53 passed 0 failed**／comfy_split_parity **51 passed 0 failed**／consume_legs **12 checks 12 green**（含「C8 零回改钉（五件 blob＋行数恒等对钉）」PASS 行在场）
- **C8 五钉恒等未滚独立反证**＝`git diff 65e64f0..f93eb94 --stat` 恰两枚不含 gateway 件＋`git show 65e64f0:<file> | sha256` vs `git show f93eb94:<file> | sha256` 逐枚＝gate_registry/plugin_registry/hook_registry/observability_container/collector_proxy **五枚全 GREEN 恒等**＝rev-2 黄1 勘正读法（零触天然保持禁滚钉）兑现✓
- 全册点名零新增红＝bzone_hooks 7/0·daily_report 20/20·env_profile 17/0·gate_registry 8/0·gateway_status 18/0·keys_pull 11/0·llm_probe 6/0·proxy **94/94**（当轮单跑全绿＝工程席首跑心跳臂先验红白纸沿册·本席未复现）·registry 6/0·seq_leg **8/8**·watch_guard_contract 22/0·meter_exit **判定面全 PASS**（exit=1＝平台 safe-delete 闸拦他票 scratch 残留清理腿＝沿 GATEACCT/OBSFACE 判例＝本席删除请求亦遭拒如实登记）·watchdog **51 passed 12 failed＝环境层定性见备注②**
- 读数口径差白纸＝rev-2 基线段 obs=53/registry=12 与本窗现跑 obs=26/registry=53＝册名错位笔误沿工程席登记＝以现跑 `RESULT:` 行为准✓

### V-6 G-N5 断源臂＝绿
- 现场＝摘 localStorage key→reload→六拍静置→七卡读数＝五枚带 source_face 卡数值位 `–`＋sub 各一行 **`unavailable`**（report-tenants/ws-events 元数据卡 `–`/空 sub＝缺位律）＋页面顶状态行「正常 · 显卡 2 张 · 每秒刷新（仅硬件） · 硬件 3s · 闸 6s · 反代 rev17z」不拖＋页面 NaN 计数 0✓
- 服务侧零滚码坐实＝`curl 8080/monitor.js` 现读＝numPair×6 命中＋卫臂 `Number.isFinite(x)` 在场＋旧链 `typeof first === "number"` 零命中＝8080 每请求现读磁盘送出新码＝看护/三腿/8787 全程零触零中断✓

### V-7 工程席呈报项定性（capability 卡 `1755188.14 GB/s` 观感）＝登记级·非本票红
- 修复前形状现读反证＝`git show f93eb94^:monitor/monitor.js` 旧链＝capability 卡 scalars[0]＝`[ok,true]`→`typeof true !== "number"`→`fmt(true)`→旧 fmt 不拦布尔→`Number(true).toLocaleString()`＝**裸 "1" 无数值单位**
- 修复后＝numPair 命中首个有限数值标量 `server_time 1797312636`（epoch 秒）→`rateParts` ≥1024 支→`(÷1024).toFixed(2)+"GB/s"`＝`1755188.14 GB/s`
- **定性＝该观感形属修复引入的降级择一**（裸 1→epoch 带 GB/s 单位误导形），**但严格从票面判词 1①「首个有限数值标量现势语义」＝施工零偏离**＝票面 G-N1 三形闭集含「数值标量真值」＝G-N1 核心判据（禁布尔裸 1）达成✓＝**裁登记级随口＝观感属设计面判词未覆盖的「数值位单位语义」缺口，非工程偏离非本票载荷红**；如需整改属新薄刀候需（归监视渲染语义设计面·架构席开票）＝不入本票黄
- G-N1 括注措辞差随登＝票 G-N1 对 capability 卡写「改降级形＝计数或 en-dash」，判词 1① 数值标量先行使该卡落「真值形」不达降级臂＝判词为施工真源＝行为合法＝措辞粒度差登记级（备注③）

### V-8 即焚反证复核＝绿
- 本席工序回写后两册现读 sha256＝`data/comfy-split-leg/facade_keys.json` **`d48ff5c1d615f49a513ffc3bdb1469afd24a0064acf91bac2ff49a635cb0a226`**（＝.orig.bin 恒等＝与回执/OBSFACE/G-O6 三处留册同值）／`data/auth-keys.json` **`723194b78814276f50a3dc687722c9c1a560628206b08e37de3ccf93ee501b0e`**（＝.orig.bin 恒等）✓
- grep 零命中＝两册对 `FRAMENAN`/`GN1`/`f07d22fb`（本席 key）/`6ca036d6`（工程席 key）全 **0 命中**✓；本席裸 key 明文文件（`.scratch/…/gn1_rawkey.txt`）随夹具目录即删✓；删后探针＝带已焚 key 请求 `/facade/status`＝**401**（闸关坐实）

## V-7 呈报项之外工程席回执对拍差异

- 回执 §三 G-N1 capability 读数 `1755187.55GB/s` vs 本席 `1755188.12/14 GB/s`＝server_time 实时增长所致同源漂移＝恒等形制✓非分歧
- 回执 §六 状态迁移 REJECT（seq 112 当前态=1）＝节点推进权不归工程席沿册＝完工真相源＝git 链＋回执＋呈报行＝本窗确认该形制合规

## 备注清单（不判红·随收口）

1. **工程席截图偏差处置**＝工程席图像件 `GN1-fetchframe-truth-20261215.png`（sha `8abe3b82…` 入回执 §三 反证行）按其 §七 票令随 scratch 即删＝图像不在盘＝sha 在册无图可对＝**本窗出补链图像件**（`.collab/evidence/GN1-QA窗-fetchframe真值臂-20261215.png` sha `7e1e0dec…`）＝G-N1 截图格以本窗工件坐实；原工件 sha 与图像不可对读之偏差归收口窗处置沿册（G-O6 先例＝运行期面留册归主理笔）。
2. **watchdog 册 12 failed＝环境层**＝三证在册＝①该册两被检面 `gateway/ledger_watchdog.py`＋`tests/selftest_watchdog.py` 跨施工笔 **diff 空＝字节恒等**；②失败日志直读＝`duplicate launch rejected (lock 43976 busy): another watchdog already runs`＋netstat 现读 **19080/19090 有 LISTENING 残听（pid 55568/50664）**＝前窗夹具残留抢占锁/端口；③当日 OBSFACE 窗 63/0 基线在册＋本窗 unit 臂 51 枚全 PASS＝判定红全落集成臂端口交棒＝**非本票载荷面新增红**＝泄漏残听与两他票 scratch 残留（TK-METEREXIT/DEF-QA-CWDEMPTY）归主理收口窗处置沿册。
3. **G-N1 括注 vs 判词1 形制措辞差**＝capability 卡落「数值标量真值形」非「计数或 en-dash」＝判词真源先行合法＝收口措辞勘正白纸候选（载体沿 OPS-1215-BATPY-1 判例 N2 口径）。
4. **回执件 untracked 未 commit**＝候收口笔带（笔二射程）＝正常态登记沿 OBSFACE 备注④。
5. **rev-2 基线段册名错位笔误白纸沿册**＝obs/plugin_registry 两值与现跑互换＝以现跑为准＝票体 append-only 不回改沿册。

## 观察（不入备注不判红）

- ① capability 卡 epoch→GB/s 单位语义缺口＝V-7 裁登记级随登＝是否立「数值位单位语义」薄刀候主理裁。
- ② `.playwright-cli/` 会话痕迹目录 untracked 于仓根＝两窗会话共面痕迹＝归主理收口窗定处置（非本席写域）。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件（fresh 窗）；收口（登记件＋DECISIONS＋MANIFEST＋签链＋commit 带本件＋回执件带）归主理笔＝本件落盘**不 commit**＝候收口笔带（沿先例）。
- 现场红线遵守＝8080/看护/三腿/8787 零杀零触（curl/netstat 只读）；`config.json` 零改；key 阅后即焚工序全跑＝原始字节回写＋两册 sha256 恒等反证＋明文即删＋401 关闸反证；本席零写生产码。
- 本席夹具面＝`.scratch/TK-UNIGW-FRAMENAN-20261215-1/`（orig.bin×2／gn1_rawkey.txt／读数 JSON×4／watchdog 日志）＝批毕即删（已删）；他票 scratch 零触零删（删除遭拒如实登记＝平台闸非本席动作）；浏览器会话已 close。
- 本窗真值臂 key 谱系自证＝本席 fp8 `f07d22fb` 种入→用→回写→零命中＝与工程席 `6ca036d6` 谱系互不污染。

（节点4 独立验收判词·完）

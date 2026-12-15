# TK-UNIGW-OBSFACE-20261215-1 — 观察面自渲染腿：fetch-frame 通用组件＋门内只读诊断路（Y2 收口）

- 席位＝架构席（开票）· 2026-12-15 · 状态＝**draft 候票前复核**
- 裁面真源＝`.collab/architect/裁面-Y1Y2BAT-20261215.md` 案一段（丙为口径·甲′机理·乙驳回）
- 病灶＝comfy 申报 observability 七节 hint 全部 `outside kernel component set -> section
  dropped`（`observability_container.py:49-52` COMPONENTS 现两枚／`:108-111` drop 腿），
  申报面（`plugin_declaration.json` observability 段七节）与内核装配面名实不符＝
  终局验收 Y2；旧内核同态＝存量缺陷非 B 案新增。

## 一、设计判词（架构席定形，工程席照形施工）

1. **组件枚举扩一枚通用组件，不扩七枚域组件**：`COMPONENTS` 增
   `fetch-frame`（opts 旗标子集＝`frozenset()` 缺省，随码面自定但须三处一体随登
   `data-defs/render-hint-components.md` 名册）。语义＝"该段声明一条门内只读路，
   渲染侧经 8080 自取 JSON 并按通用骨架渲染"＝骨架通用、零域字段名硬编码
   （切缝④前端镜像钉沿 `monitor.js:664 PLUGIN_META` 现制）。七枚旧 hint 名
   （ports_table 等）**不入枚举**＝域词汇零入内核词汇面（K-6 镜像律）。
2. **数据腿走门路不走容器腿**：观察容器禁读插件账（切缝①）零动；申报段只携
   指针。数据面＝插件自己的只读诊断路由经**申报门闭集扩两枚 GET 只读前缀**
   `/facade/status` `/ports`（`comfy_gateway.py:5045/5054` 在册路由，G-B2 边界
   白纸点名"8080 现不可达"＝本票扩闭集兑现）＝门表前缀内只读面＝顶闸 keyauth
   在岗（不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES` 豁免闭集＝default-deny 零放宽）。
3. **observability 段扩一枚可选键 `source_face`＝契约 v2→v3**（向后兼容超集＝
   沿 CTKEYS v0→v1／BHANDLER v1→v2 先例）＝非空 URL 面值字符串（形如
   `/facade/status`＝门内路路径面值；内核零解释＝只查非空字符串形状＝K-6 律）；
   缺位＝不携键＝段渲染退化为纯元数据卡（现势合法）。
   **三处一体禁漏钉**＝`docs/backend-plugin-contract.md`（§一 observability 段＋
   §四＋§五版本行 v3）＋`gateway/plugin_registry.py`（内核校验器形状闸）＋
   `gateway/plugins/comfy_split/plugin_declaration.py`（插件侧自校验器：段键闭集
   `:146-149` 扩 `source_face`＋CONTRACT_ID 滚 v2→v3）；三钉同源机检腿沿
   `tests/selftest_plugin_registry.py` G-C1 格滚（OPS-1215-CONTRACTID-RETRO 先例）。
4. **申报七节 hint 滚 `fetch-frame`＋各段携 `source_face`**：七节语义保留＝
   `shape_policy_ref` 继续作策略指针不解释；`ports_table`/`unified_ports_table`/
   `hosts_table` 三节可共 `source_face=/facade/status`＋策略区分＝section_id 去重
   律（容器 `:113-118`）现势零改。
5. **前端渲染腿**：`monitor.js renderPlugins`（:665-715）增 `fetch-frame` 臂＝
   按段 `source_face` 经同口（8080，凭据沿监视页现制）自取 JSON→标量/数组逐行
   通用渲染（既有 scalars/arrays 腿复用）；取数失败＝该卡一行"unavailable"＝
   fail-soft 不拖整页。**前端零段名字面分支**（机检格 G-O3）。
6. **docs 随修走代写通道**（架构席红线）：contract §一/§四/§五＋
   `data-defs/render-hint-components.md` 名册行＋`docs/unigw-architecture.md`
   §六一行（分段观察＝门内自渲染路口径）＝三处白纸随票走主理代写通道。

## 二、写域与租约

- 写面＝`gateway/observability_container.py`（COMPONENTS 一行）／
  `gateway/plugin_registry.py`（形状闸）／`gateway/plugins/comfy_split/
  plugin_declaration.py`（自校验器＋CONTRACT_ID）／`gateway/plugins/comfy_split/
  plugin_declaration.json`（七节 hint＋source_face＋route_prefixes 扩两枚）／
  `monitor/monitor.js`（fetch-frame 臂）／`tests/`（selftest 三册随码走 C1）。
- 在途 blob 钉盯件＝observability_container／plugin_registry／plugin_declaration／
  plugin_declaration.json／monitor.js＝C8 对位滚钉沿 OBSFIX/NEEDLE 先例；
  P1 parity 随钉重编译随笔（b0e2879 先例）。

## 三、验收格（QA 独立跑，全格可执行）

- **G-O1 启动归因格**：内核重启后 stdout/stderr `grep -c "\[obs-container\].*dropped"`
  ＝**0**；＋`/ext.json` 现读 `plugin_sections` 长度＝**7**（七节全装配＝
  `monitor_ext.py:483` 腿）。
- **G-O2 形状闸格**：申报 `source_face` 置空串/非字符串＝该段 drop＋一行归因
  （夹具临时申报件）；还原后七节复装＝last-good 律不破。
- **G-O3 只读路可达＋零域字面格**：带 key 经 8080 `GET /facade/status`＝200＋
  JSON 形状对位 8189 时代读数口径（`ports[]/in_flight` 键在场）；`GET /ports`＝200；
  不带 key＝401（default-deny）；`monitor.js` 渲染腿 grep 零七枚段名/零
  `facade|ports_table|hosts_table` 字面分支＝前端镜像钉。
- **G-O4 回归点名**：`selftest_observability_container.py`／
  `selftest_plugin_registry.py`／`selftest_comfy_split_parity.py`／
  `selftest_consume_legs.py`／`selftest_monitor.py` 全绿＋tests/ 全册不新增红。
- **G-O5 三处一体格**：contract §五版本行＝v3＋`plugin_registry.py`/
  `plugin_declaration.py` CONTRACT_ID/闭集三钉 grep 同势（沿 G-C1 同源机检）。
- **G-O6 页面格**：监视页对 `fetch-frame` 卡出真数据（非空壳）＝截图留册；
  断源臂（摘 runtime 门闭）＝该卡 unavailable 一行、页面其余面不拖。

## 四、不做清单（YAGNI＋射程外）

- 不扩七枚域组件、不在容器读任何插件账、不给 `/facade/stop|switch` 等写路
  入闭集（本票只扩两枚 GET 只读前缀）、不补 ws 事件流上观察页
  （`ws-events` 节先装配为元数据卡＝事件流渲染另案候需）。

## rev-2（append·票前复核转正登记·架构席·2026-12-15·正文不回改）

### ① 票前复核读数（架构席＝起草人现码再核，G-O 格可执行性）
- 锚点行号再核✓：`observability_container.py` COMPONENTS 现读 :49-52（两枚）✓／
  drop 腿 :108-111✓／section_id 去重律 :113-118✓；申报件 observability 段现读
  ＝七节 hint 全部在 COMPONENTS 缺位＝drop 归因七枚现势直证 Y2 病灶成立✓；
  `plugin_declaration.py` 段键闭集现读 :146-149（扩 `source_face` 点位）✓；
  `comfy_gateway.py` `/facade/status` :5045／`/ports` :5054 在册✓（8189 时代
  读数口径＝G-O3 对位真源在位）；`monitor.js` PLUGIN_META :664／renderPlugins
  :665-715✓；`monitor_ext.py` :483 `plugin_sections` 腿✓；
  `plugin_registry.py` 内核侧 observability 形状闸 :107-108／:153-160 在册
  ＝§一③ 三钉第三钉形状闸点位对位✓；CONTRACT_ID/CONTRACT_FACE 三钉现值
  ＝`backend-plugin/v2`（BHANDLER v1→v2 后现势）＝本票 v2→v3 起点对位✓。
- 验收格 G-O1…G-O6 全格可执行✓（G-O6 截图留册面＝主理运行期动作）。
- 转正＝drafts→tickets 搬桶已落＋states.json 经 state-transition.py 建立
  state=1（ticket_type＝开发票·ledger_hash 56437f433e2eb63c）。

### ② 租约与签注状态（排程裁面＝候 GATEACCT 收口再签·主理已裁在册）
- 本票**不出签注面值**（排程裁面＝OBSFACE 候 GATEACCT 收口再签＝GATEACCT 写面
  `gateway/collector_proxy.py`＋`tests/**` 与本票写面 `tests/**` 必交＝先签＝
  签注窗虽不受排程束（NEEDLE rev-2 白纸），但两窗交叠面＝后签票豁免理由可写
  实＝GATEACCT 闭窗后其租约笔入已闭窗分母＝豁免串干净＝不预签）。
- 签注预登记（供届时直取免二次往返）＝族体 `architect:00ad9a85b4b10511`
  （sha256 票号[:16]）／笔一含后缀 `architect:b6c58ef4522a2995`（+"-1"）／
  笔二 `architect:727bbb8989954b18`（+"-2"）；笔一 path_globs 预拟＝
  `gateway/observability_container.py`＋`gateway/plugin_registry.py`＋
  `gateway/plugins/comfy_split/**`＋`monitor/monitor.js`＋`tests/**`；
  笔二 path_globs＝`.collab/returns/engineer/`（回执面沿 MMDINT 笔二形制）。
  ＝预登记只出面值不落账＝届时以 GATEACCT 收口座入豁免串再走 lease-issuer。
- PF 预检闸现态如实登记：三票跑 `preflight-ticket.py` 均 BLOCK（PF-2 表头
  `| HEAD |` 锚＋PF-4 V0-V6 行＋OA-D6 悬空指针）＝**同态于已转正先例票**
  B-UNIGW-8188-HANDLER-20261215（同闸同读数 29 BLOCK）＝该闸件在本仓无
  vendored 装载态（`skills/sop/scripts/` 不在仓内＝复用闸件失联需 --check-ticket
  指包面路径＝钩子未装载同族现势）＝闸读数只登记不构成本轮转正阻断项＝
  转正依据＝架构席票前复核现码读数＋主理派发令在册；OA-D6 悬空三笔
  （裁面件/gitignore 域件/裸基名）属指针治理面随票登记。
- 转正轮 ANCHOR＝21d2c9c；票面 blob 登记轮现读 0cf2b0e2a9224f2c。

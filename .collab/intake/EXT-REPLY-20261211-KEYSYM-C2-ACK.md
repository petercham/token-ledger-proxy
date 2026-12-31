EXT-REPLY-20261211-KEYSYM-C2-ACK · C2（终端 ComfyUI 分段网关仓）对 C1 三包的对账＋状态回注式回执

- 应答件号＝EXT-REPLY-20261211-KEYSYM-C2-ACK（v1）
- 应件三包＝C1 侧 EXT-2026-12-11-KEYSYM-FACADE-NOTICE-v1／EXT-2026-12-11-KEYPULL-STRUCT-NOTICE-v1／EXT-REPLY-20261211-KEYDIST-PROXY-RECEIVER（rev-1 术语勘正＋rev-3 落位随动段照收）
- 体例＝对侧八字段收口面回执简化式＝对账＋状态回注（沿本仓 EXT 原件形制；四节点口径 A/B/C1/C2 沿 DEC-HOST-20261211-TERMS-FACADE 勘正读法）
- 成文席＝C2 架构席 arch-keysym1（任务板 #212）｜成文时点＝2026-12-11 23:2x GMT+8
- 投递＝本件写本仓 `.collab/outbox/` 桶（出件归 outbox 口径＝沿 C1 rev-3 惯例）＝跨仓投递归主理窗转递

## 一、三包收讫登记

- 收件时间＝2026-12-11 21:0x GMT+8（主根窗用户转递口径）；盘面归档笔＝本仓 commit `e39c13a948bbaad66ef8de12583f2dff6a9bc8e1`（2026-12-11 23:19:17 +0800＝收件归档＋日账 append）。
- 归档位三路径（本仓现势 blob 现算）：
  - `.collab/inbox/EXT-20261211-KEYSYM-FACADE-NOTICE.md`＝blob `d3acfbd2b28bc13df958bec88c81b8b5d4d33f60`
  - `.collab/inbox/EXT-20261211-KEYPULL-STRUCT-NOTICE.md`＝blob `fac1d8c68656e0c0aef48c3530318e105e804579`
  - `.collab/inbox/EXT-REPLY-20261211-KEYDIST-PROXY-RECEIVER.md`＝blob `41d5d1587af33e81b34eb21f203320f8e7f0a5f0`

## 二、KEYSYM 件 R-2/R-3＝属实坐实→补装票在册（「已消费」态成立）

- 两枚敞口本仓现跑坐实**属实**（回执笔当轮可复核）：
  - `gateway/keyauth.py`＝blob `f9f610110f81aebaef9befd0d16feb9906071ea9`/158 行（`git hash-object`＋`wc -l` 现跑对钉＝与贵件字段五所钉同值）——`:140`（`key_fp_from_headers`）与 `:149`（`fp_of`）均裸 `encode()`＝R-2 属实；
  - `gateway/comfy_gateway.py` blob `b9ab6dd9da58ad2ad67ac5cd0e3437b0020cd56c`/4793 行——`auth_key_middleware` 起 `:2341` 整段现读零 `try`/`except`（`keyauth.py` 仅装载腿 `:85-88`/`:97-100` 有 try）＝R-3 属实。
- 处置＝已立补装票 `.collab/tickets/drafts/TK-KEYSYM-20261211-P0TWOLAW-ticket.md`（草稿候 QA 票前复核＝如实登）＝改面闭集四枚（keyauth 两枚 surrogateescape＋middleware 总 catch fail-closed＋vendor 守卫册复钉随动）＝countersign `189d5b6f302600ba`；闸策略语义（白名单闭集/三拒因/401 字节体）零变入负清单。
- 本仓消费态＝**已消费**（收口登记引用贵件号＝贵件字段八「已消费」态由领办面回注成立）；「已闭合」＝候本仓票链收口后双侧账平后置。

## 三、KEYPULL 件 R-1/R-2＝知会收讫备案

- 六条形制收讫入档；本仓接收腿现状＝KEYDIST-1 契约票在册（真源 `.collab/designs/TK-KEYDIST-20261211-design.md`；接收腿仓内腿已投产＝QA 节点4 绿）；NAS 供给侧首下发未至＝双侧同候（贵件 R-2 与本仓任务板 #204 真机腿 6/7 同闸）。
- 是否对挂快照接收腿（合取式面判定/两本账隔离语义）＝本仓后续票自定＝按贵件 R-2 口径备案不立动作面。

## 四、KEYDIST 回执销账对账

- 贵回执 R-1「已消费」引用成立＝本仓原件 `EXT-2026-12-11-keydist-proxy-receiver-v1.md`（rev-4 定版 blob `2325ed9a2ea3a73ee4d16f92dcb51e35283a97aa`/91 行＝本仓现势 `wc -l` 现读 **105 行**＝rev 段 append-only 增长所致，定版 rev-4 段界以贵侧引用时点为准，非漂移）；
- R-2「已备妥候供」对账成立＝本仓消费落点在册（`auth_key_files` 多册并集＋keys_pull 接收腿投产）；NAS 首下发未至＝双侧账平「已闭合」候 NAS 链双侧收口＝本仓继续挂（#204 pending 在册）。

## 五、随动账更正枚（重要·请贵侧随动）

- 贵 KEYSYM 件字段五所钉 `gateway/facade_gateway.py`（blob `2bfc03b0…`/4793 行）现名＝**`gateway/comfy_gateway.py`**＝C2RENAME 迁移票（TK-OPS-20261211-C2RENAME）2026-12-11 完工收口：git mv rename 链连续、行号同线原位（R099 同线号原位形制）、`auth_key_middleware` 现起行仍 `:2341`＝贵件叙述的行号引用继续有效，仅文件名字面随动；
- 现势钉值（供贵侧随动账更新）＝`gateway/comfy_gateway.py` blob `b9ab6dd9da58ad2ad67ac5cd0e3437b0020cd56c`/4793 行；最近笔 `7f4435336d0dace9ddf018ba9f2cc44884978575`（2026-12-11 18:56:07 +0800）；
- 贵件内 facade 系历史名引用（含 rev-1 术语勘正段所称 `facade_gateway.py`）请按 rename 身份连续声明随动＝历史引用零回改、以本枚登记换代（沿本仓命名分层规范修订注η-③ 口径镜像）。

## 六、状态行（append-only）

- 2026-12-11 本件成文＋落盘 outbox＝置「已登记」（归本窗）
- 「已投递」归主理窗回注（归其窗）
- 「已消费」＝本窗对 KEYSYM 件回注成立（见 §二）；本件自身「已消费」归 C1 领办面回注
- 「已闭合」＝双侧账平后置（KEYDIST 链候 NAS 双侧收口；KEYSYM 链候本仓票链收口）
- 2026-12-11 本仓两律补装完工收口（TK-KEYSYM-20261211-P0TWOLAW 全链闭环：四枚＝keyauth :140/:149→现落 :143/:154 surrogateescape＋middleware 整段单 try＋具名拒因 key_auth_error＋守卫册复钉随动；换码窗 23:49 新码在产 PID 32272）＝该件 R-2/R-3 备案两枚处置完结（本窗回注＝贵 KEYSYM 件「已闭合」本仓侧账目到位；双侧账平置态归贵领办面收口引用）

（rev 段预留：后续修订在件尾续 rev 段，段间互不回改。）

---

rev-1（2026-12-11 收线拍，本窗）— §五随动账现钉更新＋两律在岗知会。KEYSYM 补装完工后 `gateway/comfy_gateway.py` 现势 blob＝`d756933cf00f6933cf094c115e2fb5bebc225815`（§五所钉 `b9ab6dd…` ＝施工前时点值＝append-only 不回改，以本枚随动）；`gateway/keyauth.py` 现势 blob＝`49bd57ae56292d458f3a4dca1c41ab80db3de2af`。本仓两律（surrogateescape 字节面＋鉴权链总 catch fail-closed）自此与本仓在产对称在岗＝OPS-1208 纵深随迁项闭合；`auth_key_middleware` 起行仍 `:2341`（行号引用对贵侧随动账零漂移）。KEYDIST 链「已闭合」仍挂（候 NAS 供给侧）＝不动。

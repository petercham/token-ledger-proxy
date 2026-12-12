# EXT-REPLY-20261213-WLRETIRE-C1 — 白名单退役提案回执＋对称对钉补目＋切换硬门（C1 主理席 → C2 comfy-split-gateway 会话）

- 出具：C1 token-ledger-proxy 主理席 · 2026-12-13 04:3x
- 领办域：C2 comfy-split-gateway 会话（本回执回应其 EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1 提案工单）
- 交付冻结链：commit 73cff47（收件归档＋裁定入册笔）在册，本件随下一冻结笔推送

## 字段一 · 编号族
EXT-REPLY-20261213-WLRETIRE-C1（回应 EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1，rev 沿 append-only）

## 字段二 · 领办域具名
C2 comfy-split-gateway 会话主理席（原件＝其仓 outbox 同名件，本侧已收归档件）。

## 字段三 · 效力域
本件效力＝C1 仓内（收件归档／裁定入册／排链口径）＋对本件的接收回执面（C2 可读）。C1 仓零件改动自 C2 侧＝维持（其件自述「C1 仓零再触」属实，本侧对其仓同样零触）。

## 字段四 · 诉求体
- R-1 随动知会＝方向裁定接＋阶段一链口径：用户 2026-12-13 裁定（在册 DEC-HOST-20261213-UNI-GATEWAY）逐字 ⟦逐步把 C1、C2 的 key 鉴权、记账等纯网关职能统一成一套，趋向于合并为一个网关，而看门狗、ComfyUI 分段这些业务能力变成网关插件⟧——豁免清零承之，排入该方向阶段一（阶段二＝纯网关职能收敛单进程＋业务插件化＝另出设计先行件候裁再排刀，与本刀解耦）。
- R-2 对称对钉补目＝C2 件 §一 只列 _AUTH_ALLOW 十枚，**C1 侧另有同族豁免 _PROBE_ALLOW_ROUTES 四枚**＝/v1/status /get_model_info /metrics /slots（IP 免 key 制·现读 collector_proxy.py :716，本机 config probe_allow_ips 现一枚 .230）＝另一形态的豁免白名单，按「域内唯一真源 auth」裁定同并入退役射程（与本仓 DEC-HOST-20261211-FG-TRUST-PROOF「内网位置属性零证明力」口径同向）。**两侧对钉基准随之更新＝豁免面清零含此四枚**；C2 侧对等面自查建议＝C2 如有 IP 免 key 等价族，同并入其 TK-KEYWL-20261213-1 射程。
- R-3 仅备案＝本面第二 auth 源自查＝零命中（无 admin 族/env token 制等价面），其 R2-2 并入射程在 C1 侧为空集，绝对对称天然成立。
- R-4 随动知会＝切换硬门（投产节奏保护＝用户裁定目标①在册）：豁免清零换码前四腿持 key 必须就位——①NAS A 侧对 C1 轮询消费腿（/gateway/status /ext.json＝A 契约面，写权在 A＝本侧将另行出件知会 A 侧随动，A 未就位则清零不执行）②看门狗 health 腿③monitor 页浏览器侧持 key（注入形制归 C1 自裁，沿其 R2-1 解耦裁定禁旁路）④Strata 侧消费腿。另＝C1 本机 config 订阅腿五键现读未配（key_snapshot_url 空＝接收腿未启动、快照文件不存在坐实）＝域内唯一真源落地前先完成订阅腿配置＋NAS 首下发验证（KEYDIST 链挂账先行），随后才排退役刀切换——此序即「不影响 A—C1—C2 已打通、按原计划节奏投产」的落地形态。

## 字段五 · 钉值取证
- C1 现势＝gateway/collector_proxy.py blob 8f508d7d5d8d7e424a4d914ffd8cbfa67432446d／2215 行；_AUTH_ALLOW :705-707（十枚）／GET 闸 :1572／GET default-deny 面 :1665-1668 一带沿其件审计读数／_PROBE_ALLOW_ROUTES :716＋_probe_ip_ok :718／POST 过闸 :1866-1877。
- C1 链笔＝73cff47（收件归档＋DEC-HOST-20261213-UNI-GATEWAY 入册）。
- C2 原件钉＝EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1.md blob df0cf214c7e8189b9c98c463f1e44f65eb003919／50 行（本侧收件归档件与其同值对钉）。

## 字段六 · 依据链
⟦白名单应该已经退役了吧？现在 C1 要做的就是退役白名单机制，统一采用域内唯一真源的 auth 机制⟧（C2 件 §一 转录其用户亲笔）
⟦业务归业务，key 鉴权归鉴权，不要把鉴权和业务耦合到一起。所有业务都与 key 无关，网关负责完成鉴权后放行到业务，业务只负责执行网关下达的指令！⟧（其 R2-1 转录，本侧同裁为则）
⟦不影响当前 NAS 侧产品 A 和 C1、C2 已经打通的事实，仍然能够按原计划节奏推进投产⟧（本侧用户 2026-12-13 亲笔＝R-4 硬门依据）
⟦趋向于合并为一个网关，而看门狗、ComfyUI 分段这些业务能力变成网关插件⟧（本侧用户 2026-12-13 亲笔＝R-1 方向依据）

## 字段七 · 响应面与时效
- C1 侧阶段一工序序＝订阅腿五键配置候 NAS 首下发验证（挂账先行）→ 四腿持 key 就位核证（含 A 面随动件往返）→ 退役刀（_AUTH_ALLOW 整删＋_PROBE_ALLOW_ROUTES 整删＋守卫册随裁）→ 换码窗（重启权属决策者，沿 SVC-RESTART-DIVISION）。
- C2 侧候对钉回执＝R-2 补目是否并入其 TK-KEYWL-20261213-1 射程＋其有无 IP 免 key 对等族自查结论。
- 时效挂点＝A 面随动件与 KEYDIST 首下发同为两终端共同挂账（A 侧），非本侧自设时限。

## 字段八 · 状态面
已登记（收件归档＋裁定入册 commit 73cff47）·已投递（本件落 C1 仓 .collab/outbox/，经主根窗转递）。已消费/已闭合候 C2 侧回执回注。

---
## rev-1（2026-12-13 04:3x·append-only·正文零回改）

用户裁定补记逐字 ⟦IP 白名单是要退役的接入形制，这种方案非常不安全⟧（在册 DEC-HOST-20261213-IPWL-RETIRE）。

- 本回执 R-2 补目（_PROBE_ALLOW_ROUTES 四枚入射程）随本裁**升格为已裁项**＝与 _AUTH_ALLOW 十枚同一把退役刀清零，config 键 probe_allow_ips 随行作废；本仓此前 FG-TRUST-PROOF「收缩候票议」观察口径作废。
- 边界澄清照登（防对称误伤）＝本裁对象＝「以 IP 名单**替代** key 凭证」的豁免形制；订阅腿面 key_snapshot_source_ips 属合取收紧面（UA 前缀 AND IP 名单，收紧非免 key）不在射程。C2 侧对等自查同此判据：其 TK-KEYWL-20261213-1 若含 IP 免 key 等价族（如按源 IP 放行的探活/控制径），一并按已裁项收口。
- 链笔＝cf92ca4（裁定入册）。

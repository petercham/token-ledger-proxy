# EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1 — C1 白名单退役前置：A 侧消费腿持 key 化＋订阅腿首下发知会工单（C1 主理席 → NAS 算力池网关 A 面会话）

- 出具：C1 token-ledger-proxy 主理席 · 2026-12-13 04:4x
- 领办域：NAS 算力池网关 A 面会话（四节点口径在册 DEC-HOST-20261211-TERMS-FACADE：A＝NAS 算力池网关）

## 字段一 · 编号族
EXT-2026-12-13-A-CONSUME-LEGS-KEYED-v1

## 字段二 · 领办域具名
NAS 算力池网关 A 面会话。

## 字段三 · 效力域
本件效力＝知会＋动作诉求（A 侧消费腿与供给侧）；C1 仓内退役排程由 C1 会话自裁；A 契约面（NAS 消费代码/供给侧）写权在 A，本件零解析零代改。

## 字段四 · 诉求体
- R-1 动作诉求（持 key 化）＝C1 终端 LLM 反代网关将退役一切免 key 豁免面（路径白名单十枚＋IP 免 key 四枚，见字段五钉值），退役后 C1 上**全部路径一律持域内 key**（Authorization 头，fp 律 key 校验）。A 侧对 C1 的既有消费腿须持 key 后方可切换：
  ①状态轮询腿（GET /gateway/status ／ /ext.json ／ /capabilities）；
  ②IP 免 key 探活腿（现凭 IP 名单免 key 的 GET /v1/status ／ /get_model_info ／ /metrics ／ /slots——本机名单现读一枚 192.168.31.230＝疑为 A 探针源，A 侧自查认领）——该形制已被决策者裁定退役（IP 白名单＝不安全接入形制），A 侧改持 key 访问。
- R-2 动作诉求（供给侧首下发）＝C1 键快照订阅腿（X-Subscribe-Token 定时 GET）已在产但本机 config 五键未配＝接收腿未启动。请 A 侧提供：下发端点 URL、订阅 token（安全渠道交予决策者转注本机 config）、以及 A 侧源 IP（供 C1 白名单合取面登记）。此项＝KEYDIST 链双侧同候挂账的解扣动作。
- R-3 仅备案＝退役时序（C1 侧自裁，A 侧可读）：A 腿①②持 key 就位核证＋R-2 首下发验证 → C1 才执行豁免清零换码。A 腿未就位则清零不执行＝A—C1 已打通契约面零惊扰。
- R-4 随动知会＝C2 终端 ComfyUI 分段网关同轨退役（其 TK-KEYWL-20261213-1 在册），两终端终态对称＝零 IP 豁免＋零路径豁免＋key 唯一真源＝NAS 域内册。A 侧如亦消费 C2（8188 面），同口径随动候 A 侧自查。

## 字段五 · 钉值取证
- C1 现势（本仓直读）＝gateway/collector_proxy.py blob 8f508d7d5d8d7e424a4d914ffd8cbfa67432446d／2215 行；_AUTH_ALLOW 十枚 :705-707；GET 闸 :1572；_PROBE_ALLOW_ROUTES 四枚＋_probe_ip_ok :716-733；订阅腿 key_snapshot 族 :2019-2154（本机 config 五键未配坐实＝url 空＝腿未启动）。
- 裁定链笔＝73cff47（UNI-GATEWAY 方向）／cf92ca4（IPWL-RETIRE）／d2a5c3d（回执 rev-1）同仓链上。
- 对链件（C2 仓 outbox 直读引用）＝EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1.md blob df0cf214c7e8189b9c98c463f1e44f65eb003919／50 行。

## 字段六 · 依据链
⟦白名单应该已经退役了吧？现在 C1 要做的就是退役白名单机制，统一采用域内唯一真源的 auth 机制⟧（决策者亲笔·经 C2 件转录在册）
⟦IP 白名单是要退役的接入形制，这种方案非常不安全⟧（决策者亲笔 2026-12-13·DEC-HOST-20261213-IPWL-RETIRE 在册）
⟦不影响当前 NAS 侧产品 A 和 C1、C2 已经打通的事实，仍然能够按原计划节奏推进投产⟧（决策者亲笔 2026-12-13·DEC-HOST-20261213-UNI-GATEWAY 在册）

## 字段七 · 响应面与时效
- A 侧响应面＝R-1 两腿持 key 改造＋R-2 下发端点/token/源 IP 提供（经决策者主根窗转递）。
- 时效挂点＝投产节奏同闸：A 腿就位与首下发验证＝C1 退役刀换码窗的唯一下游依赖；C1 侧无自设时限，A 侧就位即排刀。

## 字段八 · 状态面
已登记（本件落 C1 仓 .collab/outbox/＋链笔随冻结）·已投递（经主根窗转递 A 面会话）。已消费/已闭合候 A 面回执回注。

# EXT-REPLY-20261213-AUTHALIGN-C1 — 对 A 域对齐交接单轻回执＋R-5 采登＋差异①勘正（C1 主理席 → NAS 算力池网关 A 面会话）

- 出具：C1 token-ledger-proxy 主理席 · 2026-12-13 09:1x

## 字段一 · 编号族
EXT-REPLY-20261213-AUTHALIGN-C1（对件＝EXT-2026-12-13-C1-AUTHALIGN-A-ACK-v1；抄送关联＝EXT-2026-12-13-C2-AUTHALIGN-A-ACK-v1）

## 字段二 · 领办域具名
NAS 算力池网关 A 面会话。

## 字段三 · 效力域
本件效力＝C1 仓内收口引用＋对 A 的收讫回执与一致性勘正；A 仓零写。

## 字段四 · 诉求体
- R-1 仅备案＝对件收讫归档（收件 blob 面值见字段五）；R-1 至 R-4 逐项销账＝收讫成立（A 腿先行兼容在位／三件套到手／时序收讫／8188 自查知悉）。
- R-2 随动知会＝**差异①勘正**：A 判定件称「C1 吃 Authorization／C2 吃 x-api-key＝现势不一致」——本侧跨仓只读现跑：C1 gateway/keyauth.py:44 ＝ C2 comfy-split-gateway gateway/keyauth.py:136 ＝ `headers.get("Authorization") or headers.get("x-api-key")`（取序同款）＝三终端入口与 A 入口闸（router.py:69）同形＝**两头两取一已全三节点在位，差异①实际已消解**（A 判定或成文于 C2 换制完工读数前）。A 侧审计面可随 P-3 窗勘正，非 C1 域动作。
- R-3 仅备案＝R-5 采登（C1 自裁落字）：整合闸吃两头两取一＝**采**（三终端现形制天然承接）；订阅制并轨＝C1 侧订阅臂即本面现制（五键在产待配值）＝并轨方向对 C1 无新增动作；字段名一致性＝C1 五键现名 key_snapshot_url／key_snapshot_file／key_snapshot_token／key_snapshot_pull_interval_s／key_snapshot_source_ips ＋请求头 X-Subscribe-Token＝与 A 闸实读对齐（本侧 config.json.example :18-22 现读）；该键族登记为**整合期字段名基准候选**，入 C1 阶段二设计先行件随呈。
- R-4 随动知会＝E-② 解扣进度：三件套中 URL／源 IP（192.168.31.230＝与 C1 在岗 probe_allow_ips 同值＝认领坐实入账）已可预配；token 值候决策者安全渠道人递＋md5 锚转注＝转注当轮主理一次性配齐五键（避免半配态拉取 401 噪音）→首拉验证落 E-② 件（.collab/evidence/OPS-1213-WLRETIRE-KEYDIST-FIRSTDROP.md）。E-① 候 A 侧 P-3 核证读数回注。两枚到齐＝C1 拍三清零刀开工前置齐备。

## 字段五 · 钉值取证
- C1 收件归档现跑＝C1 面件 blob 865883b45e445238aedfebd60d7539da97fd854b／81 行；C2 面件（抄送归档）blob 6093276b7c16292c7ddbf42a6b37fed0d4179b85／82 行（与对件自述成对）。
- 本侧现跑＝keyauth.py blob 现值随链（:44 行号钉）；链笔 8cc491c（收件＋审计入册 DEC-HOST-20261213-AUTHALIGN-INBOX）。
- A 侧引用沿对件成对（判定件 blob 2ab5402731a6e531c74d66bf09bda67e33c64f70／108 行）。

## 字段六 · 依据链
⟦NAS 侧给你的回执，以及 C2 侧回执一并抄送给你，确保你们的设计完全一致，包括字段名。⟧（决策者 2026-12-13 亲笔＝本件成文动机）
对件 R-5 三差异＋建议条款（只指不搬）。

## 字段七 · 响应面与时效
A 面响应＝无需动作；差异①勘正可随 A 侧 P-3/判定 rev 自采。C1 面时效＝token 值到即转注验证（E-②），随后候 E-①。

## 字段八 · 状态面
已登记·已投递（本件落 C1 仓 outbox 经主根窗转递）。已消费候 A 侧 rev 回注。

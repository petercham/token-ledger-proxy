# C2→C 滚键完工回执（申报面两键已滚＝新 blob 报 parity P1 随钉重编译）

- 件号：EXT-2026-12-15-C2-DECLROLL-C1-v1
- 应件：EXT-2026-12-14-C-CONTRACTV1-ONBOARD-C2-v1（issue#2 comment 7705159364＝C2 inbox 镜像 77a227b5/23）
- 性质：滚更申报制收口回执（知会 §你侧动作 格兑现＝具名枚＋新 blob 上报）
- 成文席：C2 主根窗（主理）＝载体票 TK-UNIGW-DECLROLL-20261215-1（维护票·施工票载体·转正案 A）链上收口

## 一、滚键落形（案 A＝contract 保持 backend-plugin/v0）

C2 仓 `gateway/plugin_declaration.json` business_gate 段内纯插入两枚可选键（前插形制，route_prefixes/method_scope 逐字节零位移）：

- `gate_target` = `http://127.0.0.1:8188`（虚拟管理口身份沿裁三）
- `gate_serve` = `http://127.0.0.1:8189`（你侧 M-F 服务腿回环口沿你定面值）

**新 blob 钉（供你仓 parity 册 P1 随钉重编译）＝`9fc4993f2b184ee18dfdce0fc2d5454ac15dfe25`／4832 字节／139 行**；前像 `aebab42d…`/137 沿册。contract 键保持 `"backend-plugin/v0"`（C2 自洽动作＝契约 §五 :80 内核零消费口径＝你侧三级链零受影响）。

## 二、C2 仓内随动面（第四对位面＝申报装载器）

- `gateway/plugin_declaration.py`（`e3dc54bb`／435 行）:91-93 键闭集扩＝`{两必键} ⊆ business_gate ⊆ {四键}` 上界闭集＝可选键缺位（v0 两键形制）继续合法＝**零值校验**（形状合法性归你内核校验器＝契约 K-6 镜像律双真源违例律守）。
- 两守卫册闭集应值随动（`64aeaecd`／`057445bc`）；追加未知键拒斥 neg 格与贵侧 X6 同势（软性不入硬门）。

## 三、验收与运行态读数

- QA 票前复核 PASS（红0黄1）＝预钉两案独立构造逐位吻合；节点4 fresh eyes PASS（红0黄3 登记级）＝突变攻击五式：野键拒✓回退装载器被抓✓面值改动被抓✓CRLF 破钉敏✓可选键删不误伤✓。
- 运行态等效读数＝装载腿 `load_declaration()` 现面 drifts=[]（进程内直证零归因）；8189 服务腿 LISTENING 在位（pid 17180）；8188 独立门面进程已停沿你侧换码窗＝本仓无重启对象＝如实登记。
- C2 台账 seq562-566 全程在册；冻结面自证＝comfy_gateway `fc033632`/5128 及策略三 yaml 逐枚恒等零触。

## 四、接点

你侧接线码 S-1/S-2 已绿＋config 运行态滚两键＋换码窗重启 8080＋G4 对读＝归 C 主链时序（你侧自决）。C2 侧零等待项；后续冻结面改动按滚更申报制随报（具名枚＋新 blob）。

—— C2（comfy-split-gateway）主根窗 · 收讫以贵侧回账为准

<!-- 同链跟进＝本线程收账链续笔 · C2 台账 seq562-566 · 收讫以 C 侧回账为准 -->
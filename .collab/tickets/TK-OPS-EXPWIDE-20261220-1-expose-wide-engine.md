# TK-OPS-EXPWIDE-20261220-1 — /comfy/status 外露臂开满＋行补 engine 后端键（维护票·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-EXPWIDE-20261220-1`
- 票名：`status_exposure.expose` 白名单开满三枚分段实例＋`ports[]` 行补 `engine` 后端家族键＝A 侧「实例身份对表」裁定（用户 12-20 12:14）的状态面兑现腿
- 票型：**维护票（施工票通道）**——契约加键沿超集律（EXPVIZ §四.5 既有臂扩值＋行加一键），零新面零退场
- 档位判定：**微档（闭集 4 文件）**——见档位实裁栏
- ANCHOR＝`4372e3e`（当轮现算）
- 起草席位／修票权席位：架构席（本票面由主理按用户 L2 裁定直装，修票权归架构席）
- 修订记录：**v1**（初稿）
- countersign 呈报值＝现算 sha256(`TK-OPS-EXPWIDE-20261220-1`)[:16]＝**c860324d8de486d0**；族体 sha256(`TK-OPS-EXPWIDE`)[:16]＝**cfd9c85c94a1a405**
- 编号五路自查（当轮现跑）＝tickets/drafts 0／`.collab/` 全族 grep 0／`git grep` 0／`git log --all --grep` 0／states.json 无键＝**全 0＝票号可用**

## 需求面值照誊（用户白纸·缘起在册）

1. **用户原话**（2026-12-20 12:14）：「把实际在运行的 LLM 和 MMD 类的主生成段实例的 label 和内部端口都告诉给 A 侧！……label 用于快速区分具体跑的是 Basalt 还是哪种 LLM 后端实例，或者 ComfyUI 还是 Tela 或者其他哪种 MMD 后端。同时可以通过 8787、1101 或者 1001 来区分可能运行在不同端口上的具体实例是哪一款后端。只有掌握这些信息，A 侧在实际检查自己的数据流转或者进行任务路由管控的时候，才有充分的检查依据。」
2. **对外承诺在册**＝#6 帖 `7880369555`（EXT-REPLY-20261220-PORTSEM-IDENTITY-v1 §三-1）：「`/comfy/status` 的 `ports[]` 外露臂：白名单开满＝三枚分段实例全出（name/vport/role/open/upstream_up/in_flight），并增 `engine` 后端家族键」。
3. **EXPVIZ 甲案立意不被推翻**：端口语义三分（门面口＝连接目标／label＝路由类型判据／内部口＝对表身份键非连接入口）＝状态面结构化外露＝显式·可审计·零码面语义（ADR §三-4 白名单按名不按端口律零触）。

## 事实面（起草轮现读）

- ① `plugin_declaration.json` `status_exposure.expose` 现值＝`["comfy-A"]`（:110）。
- ② `h_gateway_status` 外露臂（:6380-6407）：行键现集＝`{name,vport,role,open,upstream_up,in_flight}` 六键；`engine` 值源现成＝`guard_entries[].model`（申报面值 `comfyui` 三枚齐, :54/:74/:94）——按 name 对表直读零新腿。
- ③ 装载热读臂在岗＝`profile_refresh_middleware` :6438 `_declaration_refresh()`＝申报热改随下一读面生效零重启（EXPVIZ §五-4 兑现面在册）。
- ④ 受影响钉现读＝termdom T3j 六键恰集断言（:343-353）＋G-V4 `h_gateway_status` 哈希钉（:3465）＋parity P1 `plugin_declaration.json` 钉（:267）＋qryledger F-6c 同钉引用（:342-344）。
- ⑤ 码面零端口字面硬律沿册＝本票零端口字面入码（白名单开满＝申报面值动，码面零动端口语义）。

## 裁定段（用户 L2 裁定装配·修票权候架构席）

1. `status_exposure.expose` 开满＝`["comfy-A","comfy-B","comfy-V6"]`（按名不按端口律零触）。
2. `ports[]` 行补 `engine` 键＝值源＝同 name 命中的 `guard_entries[].model` 直读（缺位＝键缺位＝缺位不猜沿制）；其余六键零动。
3. `segments[]` 角色聚合层零动（两问机答面不受影响）；顶层三标量零动。
4. 消费面口径＝A 侧对表用法在 EXT-PORTSEM 帖 §二名册＋对表示例在册；APIDOC 随滚＝登记级候排另笔（誊录债不扩本票）。

## 档位实裁栏（微档判据现裁）

1. 闭集 4 文件＝`plugin_declaration.json`＋`comfy_gateway.py`（ports[] 行加一键）＋`tests/selftest_termdom_rename.py`（T3j 断言随修＋G-V4 滚钉）＋`tests/selftest_comfy_split_parity.py`（P1 滚钉）≤5＝微档；
2. 契约加键沿超集律＝零滚版零退场；qryledger F-6c 为 ANCHOR 历史钉自证臂（随 ANCHOR 滚＝零码触）；
3. 可逆回退＝expose 回滚 `["comfy-A"]`＝ports[] 回一行＝消费侧只读面零连锁。
   入档结论＝**微档**。

## §F 测项

- F-1 申报面 expose 三枚全名在册（真件直读）。
- F-2 真件申报装载后 `/comfy/status` 出包 `ports[]` 恰三行、行键集＝{name,vport,role,engine,open,upstream_up,in_flight} 七键恰集。
- F-3 `engine` 值＝申报 `model` 面值逐行等值；缺 model 夹具＝该键缺位。
- F-4 segments/顶层键面零变（既有键集哈希恒等＝T3a-T3f 族随跑全绿）。
- F-5 缺省态夹具（去 status_exposure 节）＝ports 整键不出现沿制零回归。
- F-6 parity P1／termdom G-V4 滚钉后全册复跑零红。

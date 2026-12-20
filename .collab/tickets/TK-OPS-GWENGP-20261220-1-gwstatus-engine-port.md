# TK-OPS-GWENGP-20261220-1 — /gateway/status LLM 行补 engine_port 对表键（维护票·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-GWENGP-20261220-1`
- 票名：unified-status/v0 `ports[0]` 行补 `engine_port` 键＝内核 upstream 值源的引擎在岗口对表读数＝A 侧 LLM 域「具体哪台后端实例」检查依据兑现腿
- 票型：**维护票（施工票通道）**——契约加键沿超集律（envelope 零滚版＝行加一键）
- 档位判定：**微档（闭集 3 文件）**——见档位实裁栏
- ANCHOR＝`4372e3e`（当轮现算）
- 起草席位／修票权席位：架构席（本票面由主理按用户 L2 裁定直装，修票权归架构席）
- 修订记录：**v1**（初稿）
- countersign 呈报值＝现算 sha256(`TK-OPS-GWENGP-20261220-1`)[:16]＝**8e68e24d14a07c2f**；族体 sha256(`TK-OPS-GWENGP`)[:16]＝**2762e50d6fb58e18**
- 编号五路自查（当轮现跑）＝tickets/drafts 0／`.collab/` 全族 grep 0／`git grep` 0／`git log --all --grep` 0／states.json 无键＝**全 0＝票号可用**

## 需求面值照誊（用户白纸·缘起在册）

1. **用户原话**（2026-12-20 12:14）：「A 侧管理时 label 用于快速区分具体跑的是 Basalt 还是哪种 LLM 后端实例……同时可以通过 8787、1101 或者 1001 来区分可能运行在不同端口上的具体实例是哪一款后端。」
2. **对外承诺在册**＝#6 帖 `7880369555`（EXT-REPLY-20261220-PORTSEM-IDENTITY-v1 §三-2）：「`/gateway/status`（免 key）LLM 面行：增引擎在岗口对表键（当前＝8787）＋label 维持 `engine:"basalt"` 现值」。
3. 语义三分纪律（同帖 §一）＝该键＝**对表身份读数**非连接指引；A 侧连接目标永远只有门面口。

## 事实面（起草轮现读）

- ① `_gateway_status_payload`（collector_proxy.py :1126-1174）现读行键＝`{vport,engine,gpu_bind,vram_gb,available,current_tasks,engine_live}`；envelope＝`unified-status/v0`＋`domain:"llm"`。
- ② 引擎口值源现成＝config `upstream` 键现值 `http://127.0.0.1:8787`（当轮现读）；rev17l 白纸律＝引擎侧读数只准 engine-reported/config-declared，禁猜。
- ③ 守卫钉面现读＝selftest_gateway_status／selftest_meter_exit／selftest_proxy／selftest_consume_legs 涉 `_gateway_status_payload`；键面断言若为「恰集」形制则随修、若为「在场」形制则零触——施工轮现读定。
- ④ 该面免 key（_AUTH_ALLOW 在册）＝本键随包外露＝**属对外面**＝与 12-20 勘正纪律自洽＝结构化状态面对表身份，禁连接指引话术（文书纪律沿 12-20 精修版）。

## 裁定段（用户 L2 裁定装配·修票权候架构席）

1. `ports[0]` 行补 `engine_port` 键＝int＝config `upstream` 端口段解析值（rpartition 派生腿先例 :1120 同款）；`upstream` 缺位/坏形＝键缺位＝缺位不猜。
2. 值语义白纸入码注＝「引擎在岗口＝对表身份读数（A 侧用于把 label＋账行对到具体后端实例），非连接入口；A 侧连接目标只有门面 listen 口」。
3. envelope/既有键零动＝加键沿超集律＝A 侧零迁移成本。
4. `guard_services` 名册面零动（8787 双条目 main/standby 属看护面＝不并入状态行＝防第二口径；名册对表走 EXT-PORTSEM 帖 §二）。

## 档位实裁栏（微档判据现裁）

1. 闭集 3 文件＝`gateway/collector_proxy.py`＋`tests/selftest_gateway_status.py`（新钉 F 族）＋随修钉册（现读定名）≤5＝微档；
2. 零状态机面／零簿册面；
3. 可逆回退＝撤键＝行回七键旧形制＝消费侧只读零连锁。
   入档结论＝**微档**。

## §F 测项

- F-1 夹具 config upstream＝http://127.0.0.1:9 /缺位/坏形三态＝engine_port＝9／键缺位／键缺位。
- F-2 既有键集零变直证（只加键＝超集律）。
- F-3 envelope `unified-status/v0`＋`domain:"llm"` 面值零动。
- F-4 涉该 payload 既有钉册（gateway_status/meter_exit/proxy/consume_legs）复跑零红（恰集断言随修须注随修口径）。

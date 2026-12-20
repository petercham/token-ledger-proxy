# TK-UNIGW-GWFACADE-20261220-1 · /gateway/status 门面状态面聚合化（刀一＝落码＋随码钉）

## 一、票源与裁定（自包含）

- 票源＝用户（作者）裁定 2026-12-20 13:33：「gateway/status 就应该是网关唯一对外状态面，且应包含本网关正在提供服务的内部各端口的状态」＋改版档位拍＝「改一次到位」（v1 换代不留双形，A 侧跟滚一次）。
- 裁定件＝`.collab/architect/ADR-GWFACADE-门面状态面聚合化裁定-20261220.md`（架构席出品，本票直装其 §一 五条＋§四 形制面值＋§4.4 key 闸面值；施工口径以其为准，字段级 schema 见 §4.1，样例见 §4.2）。
- 五条裁定摘要：①聚合归内核（按 gate_registry 门表枚举在岗域）、内容归域（按申报 observability source_face 进程内只读取数原样透传）、内核零第二本账零插件字面；②envelope 滚 `unified-status/v1`＝顶层 `domain` 单值键＋顶层 `ports[]` 退场不留双形，换代 `domains[]`；③取数腿复用 handler 三门键 `handle_request`（S-1 进程内分发），每域预算 ≤2s best-effort，逐域 fail-soft＝败域 `sections` 缺位＋`error` 具名闭集 {gate_unregistered, handler_timeout, payload_invalid}；④key 闸甲案＝`/gateway/status` 退 `_AUTH_ALLOW`、入 `_PROBE_ALLOW_ROUTES`（GET-only/IP 白名单/fail-closed 先例形制零新建）——key 册与聚合**同刀落＝免 key 超露零过夜窗**；⑤插件面零触碰（`/comfy/status` 门内注册态不退场＝monitor＋内核聚合双消费者）。

## 二、载荷面（射程闭集）

1. `gateway/collector_proxy.py`：
   - `_gateway_status_payload`（:1126-1186）→ v1 envelope：键集恰 {schema:"unified-status/v1", machine_id, generated_at, domains}；llm 域恒列（内核自身域）＝`{"domain":"llm","sections":{"kernel/llm-status":{"ports":[<现八键行只换址零重写>]}}}`；插件域＝门表在册且 alive 真者，逐申报 observability 节按 `source_face` 进程内 GET→回包按 section_id 原样嵌入；`machine_id`/`generated_at` 派生腿逐字零动；`_gateway_identity`（:1110-1123）零触。
   - 聚合腿同步→插件 loop 跨环调用形制自定（`run_coroutine_threadsafe`＋超时＝handler_timeout 臂），预算面值 ≤2s/域；零新监听零 IPC 零 import 插件代码（契约 §一 :56 律）。
   - key 闸两闭集（:1194/:1205）＝`_AUTH_ALLOW` 删 `/gateway/status` 一枚＋`_PROBE_ALLOW_ROUTES` 增 `/gateway/status` 一枚，其余成员零动。
2. `tests/**` 随码钉（先验红形制沿 G4PRIORRED 先例）。
3. 零触面＝`gateway/plugins/comfy_split/**` 全列（`/comfy/status`、`h_gateway_status`、`plugin_declaration.json` 零触碰）；契约书/APIDOC/文档面随滚＝刀二另笔本票不扩。

## 三、§F 测项（验收判据）

- F-1 v1 封套键集恰等钉＝{schema, machine_id, generated_at, domains}（GS-1 滚钉；先验红＝旧五键集对 v1 断言必红）。
- F-2 llm 段行换址恒等钉＝`domains[domain=="llm"].sections["kernel/llm-status"].ports[0]` 八键闭集与现 v0 行逐键恒等（GS-2 换址重钉；engine_port 缺位臂沿 GWENGP 口径）。
- F-3 comfy 段字节级透传钉＝同窗对拉 `sections["status-unified"]` 与门内直取（夹具级＝构造 handler 回包逐字节对等断言；生产级现效候装载直证入回执）。
- F-4 败域具名 error 臂钉＝夹具门表三态（未注册→`gate_unregistered`／handler 超时→`handler_timeout`／回包非 dict→`payload_invalid`）＝`sections` 缺位＋error 面值恰等，不造第三态读数。
- F-5 §4.3 零出现机判臂＝夹具申报 expose 缺位/空态下，门面全文 JSON 文本级零出现三枚生成域 vport 字面（llm 域自身 vport 行键豁免＝JQ4 在册名分）。
- F-6 key 闸矩阵钉＝白名单 IP 无 key GET 200／非白名单无 key 401 具形／带 key 恒通（两闭集改册直证＋reload-proof 语义沿册）。
- F-7 邻册绿＝`selftest_gateway_status.py` 全册／`selftest_proxy.py`（:1246 读门面处随滚）／`selftest_consume_legs.py` 随滚／`selftest_meter_exit.py` G6＝identity 对称对零触直证／`selftest_termdom_rename.py` 邻跑。
- F-8 零触自证＝`_gateway_identity` diff 零触；`monitor/monitor.js` fetch-frame 腿走 source_face 不经门面＝零触直证入回执（若台账卡存 /gateway/status 取数腿＝随滚核对如实回报）。

## 三之二、增补射程（用户口径修正 2026-12-20 15:23＝ADR 增补节 §八–§十二 直装）

- **口径一·expose 入口段收敛**：`gateway/plugins/comfy_split/plugin_declaration.json` :110 `status_exposure.expose` → `["comfy-A"]`（MMD 域唯一上游消费入口＝D 段；comfy-B/2001、comfy-V6/3001＝流水线内部工序退名单外）。`_decl_expose_names`/外露臂通用腿零触。§五-#3「插件面零触碰」就此解锁一枚文件换值。随修钉＝parity P1 declaration 滚新 blob＋qryledger F-6c work 面期望滚新值＋termdom T3l 真件装载钉滚单行（先验红在册）；T3j/T3k 夹具自造零触。EXPWIDE-20261220 开满登记＝主理过度扩装，MANIFEST 随滚作废注记随笔。
- **§4.3 机判臂滚两子臂**：臂 A（expose 缺位态）三枚 vport 字面全零沿册；臂 B（收敛态）1101 应在、2001/3001 应零出现。
- **口径二·逐实例 GPU 完整信息**（沿 rev17l 引擎自报律，零新增申报键、零配置解析）：llm 行＋comfy D 行各挂 `gpu` 对象＝`{name（自报串原样）, vram_total_gb（round(bytes/2^30,1)）, vram_free_gb（源无 free 读数→键缺位）}`；多设备取 index-0。值源＝LLM 复用 `_engine_live_snapshot` 同一 /metrics body 扩解析 hardware 段（零新增 GET）＋ComfyUI 新 per-host `/system_stats` TTL 2.0s 缓存腿（沿 `_engine_live_snapshot` 先例，fail-soft＝缺位行照出）。既有 `gpu_bind`/`vram_gb` 声明键语义零动、与实测 `gpu` 分立并存。
- **§F 增项**：GW1 expose 收敛真件钉（ports[] 恰一行＋gpu 对象）／GW2 臂 A＋臂 B 文本级机判／GW3 llm gpu 钉（hardware fixture＋free 缺位臂＋engine 死缺位臂）／GW4 comfy gpu 钉（超时缺位＋TTL 窗内零重探打桩计数）／GW5 monitor 零伤回归钉（收敛态监视页主数值位不变）。GS-2 llm 行闭集滚九键（八键＋gpu）换址重钉。
- **开放项（候作者另裁不入本票）**：全机含 T/V 占卡普查对外呈现＝§十二-乙登记待裁。

## 四、纪律与回流

先验红在册→载荷→随修→复跑→回流 `.collab/returns/engineer/RTN-TK-UNIGW-GWFACADE-20261220-1-v1.md`（先验红读数→diff 摘要＋blob sha1→各册读数→F 逐格→遗留如实）。零 commit／零走账／票面四字段零触。租约写域＝`gateway/**` `tests/**`。解释器基座＝C:/ProgramData/Anaconda3/python.exe（aiohttp 3.8.5）。

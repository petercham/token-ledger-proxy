# 完工回传（回流四型＝完成）TK-UNIGW-GWFACADE-20261220-1（/gateway/status 门面状态面聚合化·v1 换代＋key 闸两闭集＋增补射程＝刀一落码＋随码钉）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-gwfacade）·回流时戳＝2026-12-20（本施工笔当轮）
- 票面真源＝`.collab/tickets/TK-UNIGW-GWFACADE-20261220-1-gwstatus-aggregate.md`（39 行）＋裁定件 `.collab/architect/ADR-GWFACADE-门面状态面聚合化裁定-20261220.md`（239 行）＝两件全文两读在册；票体四字段零改✓＝本席零触票面（票/ADR 居 `.collab/`＝租约外写域＝本席只读）
- 租约＝leases.jsonl 末行在册（hash a15c23b6）＝写域＝`gateway/**` `tests/**` `.collab/inbox/engineer/**` `.collab/returns/engineer/**`；`git status --porcelain` 现跑＝业务面恰十枚改动（三载荷＋七守卫册）＝全落租约面内零越界✓＋本回执＋`.scratch/TK-UNIGW-GWFACADE-20261220-1/` 临时工作物（席位守则落位）
- 起笔现读＝HEAD 清洁窗（仅票链 untracked 票面＋ADR＋一 .miora 杂物＝与判据无关如实注）
- 解释器基座＝`C:/ProgramData/Anaconda3/python.exe`（aiohttp 3.8.5／Python 3.11.5＝派发白纸口径）
- claim 登记表零引用＝投递前对账槽行不适用（本回执工件零引用 claim 登记表实例件内主张＝沿 GWENGP/EXPWIDE 先例形制）
- 零 commit／零 push／零入链／零走账＝归主理收口；state-transition 账零触✓

## 一、先验红读数（改码前定版跑·日志件 `.scratch/TK-UNIGW-GWFACADE-20261220-1/priorred_gateway_status.log`／`priorred_termdom.log`）

- gateway_status 先验红＝GS-1 v1 四键恰集＋GS-2 换址九键闭集先落册，对未施工码（v0 五键面）直跑＝**8/22 PASS**＝GS-1/GS-2/F-1/F-2 换址寻址面真红（v0 顶层 `ports[]` 对 v1 `domains[]` 寻址必红＝G4PRIORRED 先例形制）。
- termdom 先验红＝T3l 真件装载 `["comfy-A"]` 收敛单行钉先落册＝对 EXPWIDE 三枚全列态直跑＝**226/1**（唯红＝T3l 三行对一行）＝真先验红随码转绿。
- consume_legs 基线跑＝16/18（C8 collector_proxy blob 红＝载荷后预期随修面＝先验在册）。

## 二、三块载荷 diff 摘要＋blob sha1

### 载荷 A·v1 envelope＋聚合腿＋key 闸两闭集（`gateway/collector_proxy.py`＋351/−26）

blob：起笔 `500930b7d8eff30c255598993b662753c3075cf2`（3050 行）→ 终态现算 **`2a6b55e5742ec86435586ceab769435dba97f1ec`（3375 行）**（CRLF 3375/零 LF 混态现测✓）。

1. **聚合腿六函数**（:1228-1417＝`_AGG_DOMAIN_FACE`/`_AGG_LLM_SECTION_FACE`/`_AGG_GATE_TTL_S=2.0`/`_AGG_ERROR_FACE` 三面值＋）：
   - `_agg_plugin_gates()`＝门表**活面 `_DOORS` 只读消费**（door_roster 快照只出四键无 handler/loop＝三门键只在活面在册）＝在岗判定闭集 `kind=="handler" AND open AND callable(handler)`＝url 门（TCP relay）无进程内分发载体不入名册（ADR §一-3 射程白纸）；任何异常＝空册＝门面永不因问讯腿破面。
   - `_agg_sections(decl)`＝observability 节 `(section_id, source_face)` 面值直读零筛选零解释；无源面节＝空册（该域取数载体未注册）。
   - `_agg_plugin_ledger()`／`_agg_credentials(cfg)`＝凭证腿（取舍理由见 §五-2）＝env `GATEWAY_WORK` 下 gateway_keys.json 只读 fp 册＋config `plugin_agg_key_file(s)`／env `GATEWAY_RAW_KEYS` 显式供键逐枚 sha256[:8] 查集命中才携 `x-api-key`＝零硬编码 key 字面零裸 key 落盘零日志。
   - `_agg_call_handler(door, req)`＝**跨环形制定案**＝插件 `handle_request` 本体＝同步 callable（内部自包 run_coroutine_threadsafe＋result 1800s）＝内核 ≤2s 逐域预算只能由「daemon 工作线程＋限时 join」构成（票面白纸「跨环调用形制自定」兑现）；超时＝线程弃置＝handler_timeout＝不重试不放宽 default-deny。
   - `_aggregate_plugin_domains(cfg, cfg_path)`＝逐在岗门一域一行：域面值＝申报 `face_values.domain_value` 直读（零词表）；逐节进程内 GET（req 形制＝`_gate_dispatch` 同款 method/path/headers/body）→fixed 200＋JSON 对象按 section_id **原样嵌入**（逐字节透传＝内核零解释）；具名 error 三值恰闭集；逐域独立 fail-soft。
   - 申报真源＝`plugin_registry.load_declarations(cfg_path)` 公开 API＝`handler.cfg_path` 与装载面同源＝内核零 import 插件件（契约 §一 :56 律）✓。
2. **`_gateway_status_payload` 换代**＝返回恰四键 {schema:"unified-status/v1", machine_id, generated_at, domains}＝顶层 `domain` 单值键＋顶层 `ports[]` 退场不留双形；llm 域恒列居首＝`{"domain":"llm","sections":{"kernel/llm-status":{"ports":[<现八键行只换址零重写>]}}}`；`machine_id`/`generated_at`/`_gateway_identity` 派生腿逐字零动✓。
3. **key 闸两闭集**＝`_AUTH_ALLOW` 删 `/gateway/status` 一枚（余九成员零动）＋`_PROBE_ALLOW_ROUTES` 增一枚（四→五＝GET-only/IP 白名单 `probe_allow_ips` 热读/fail-closed 全臂沿 DEC-HOST-20261209 先例零新建）；**门面前后两臂＝闸前免 key 臂退场（留具名注释）＋闸后新臂插在 `/ledger-recent` 之前**＝placement 保证沿先例＝退场与入册同刀＝免 key 超露零过夜窗（ADR §4.4）。
4. 版本针：**GATEWAY_VERSION 保持 rev17z 零 bump**（沿 GWENGP/EXPWIDE/TASKERR 同族微票先例＝bump 归 NEEDLE 薄票另笔）＝proxy ③-8 rev17z 两 needle 零滚✓。

### 载荷 B·expose 收敛（`gateway/plugins/comfy_split/plugin_declaration.json` 恰 1 行换值）

:110 `"expose": ["comfy-A","comfy-B","comfy-V6"]` → `"expose": ["comfy-A"]`＝bytes 直改保 CRLF 字节态（len 5935）；blob＝LF norm **`d3ef951c5b1f684e087796dd12289233eeb15bc8`**／raw CRLF **`6c348b59f4a7ffca68374164f127c6b1c49a6d2a`**＝恰回 SAMEGATE-ON 时代历史值（EXPWIDE 开满＝主理过度扩装被作者新口径正当随滚更替＝开满即回退＝MANIFEST:1015 开满登记随滚作废注记随笔归主理面）。`_decl_expose_names`/外露臂通用腿零触✓。

### 载荷 C·逐实例 GPU 对象（ADR §九/§十）

- **llm 行**（collector_proxy＋gpu 腿三件）：`_ENGINE_GPU_TTL_S=2.0`/`_engine_gpu_cache`/`_ENGINE_METRICS_BODY`＋`_engine_gpu_from_body`（`hardware_static.gpus[]` index-0 `.name` 自报串原样＋`hardware.gpus[]` index-0 `.mem_total`→`round(/2**30,1)`＝basalt 无 free 字段→`vram_free_gb` 键缺位零算术推导）＋`_engine_gpu_snapshot`（同请求 /metrics body 停留优先＝**零新增 GET 主路**＝`_engine_fetch` insert-only 停留腿；停留缺位＝TTL 窗内一次 best-effort 重取）；行挂键＝在场才写＝engine 死/段缺位＝整键缺位。`gpu_bind`/`vram_gb` 申报键语义零动✓。
- **comfy D 行**（`comfy_gateway.py`＋89/−0）blob＝起笔 `e22e590f60e18b3503f598504beb59a34ddac81b` → 终态现算 **`2ee272efca83f752a0adb7c458ce43941df2e00d`**（7224 行＝LF 单态 raw==norm）：`_SYSSTAT_GPU_TTL_S=2.0`/`_sysstat_gpu_cache`（逐宿主 `{url:(mono_ts,gpu|None)}` 窗＝含缺位态不重探）＋`_sysstat_gpu_snapshot(urls)`（`/system_stats devices[]`→`name` 原样＋`vram_total/vram_free`→round 公式＝多设备 index-0＝混入非对象条目＝坏形缺位＝GIL 原子整体重绑无锁纪律）＋`h_gateway_status` 外露臂 prows 后挂 gpu 腿（url_by_port 对表＝`_managed_hosts` 现读＝码面零端口字面沿律）；`h_gateway_status` 函数体 sha256 现算＝**`a560343cda2cd834759d65619872809c4b359ca2d070184472cdc6c5b18d5d7c`**（G-V4 随滚值）。

## 三、随修钉滚更清单（先读现形制再滚·八枚全部落位）

| 钉 | 滚法 |
|---|---|
| consume_legs C8 | collector_proxy 行 `500930b7/3050`→**`2a6b55e5/3375`**＋rev-GWFACADE 随修注（载荷六函数＋gpu 腿＋两闭集＋do_GET 臂迁移＝白纸点名写面＝合法改码非弱化）＝其余四枚（gate_registry 30de95b1/651 等）照钉恒等✓ |
| parity P1 两枚 | declaration `a7159f80`→**`d3ef951c`**（raw 6c348b59 双态注＋EXPWIDE 开满登记作废随注）；comfy_gateway `e22e590f`→**`2ee272ef`**（3″ gpu 腿注） |
| qryledger F-6c | work 面期望 `a7159f80`→**`d3ef951c`**（＝恰回 ANCHOR 历史面值＝开满即回退注）；raw 臂 `69e92ee0`→`6c348b59`；ANCHOR 臂零动 |
| qryledger F-3c 名册 | `do_GET` 退出 ZERO_TOUCH_ARMS 名册（票 §二-1 白纸点名闸前→闸后迁移＝合法改码随滚名册＋注）＝其余六臂对 ANCHOR 哈希恒等自证在册 |
| termdom G-V4 | h_gateway_status 钉 `b7fd4099aa65`→**`a560343cda2c`**（§十-3″ 点名写面＝gpu 挂载腿）＝其余八枚零触恒等✓ |
| termdom T3l/T3j/T3m | T3l 先验红滚 `["comfy-A"]` 收敛单行＋gpu 两态 `_gpu_ok_` 形制在册；T3j/T3m 七键/六键恰集滚两态免疫（宿主在跑＝gpu 随自报在场合法）；T3m comfy-B 对照臂滚「降格 name 零行」直证（收敛真值下 comfy-B 退名单外＝对象面退场＝合法随滚非弱化＝engine 对表语义由 T3l 承载） |
| meter_exit G6 | 两读点换址（`domains[llm].sections["kernel/llm-status"].ports[0]` 寻址沿 gateway_status `_llm_row` 形制）＝identity 对称对语义零触（只换址不换算＝F-7 白纸）；G3 源码序钉零触不破 |
| proxy 六枚组＋新格 | allowline needle 滚新首行；probeset needle 滚五枚 verbatim 新串；T-GS 滚 v1 形制＋marker key；whitelist 六枚组滚五枚＋F-6 退场直证新格；A-3 `gs_status` 200→**401 具形**（闭集换册随滚注）；PROBE-IP 段 (1) 四枚 relay 零动＋**F-6 矩阵新格两枚**（白名单正臂 200 v1 本地应答零 relay hits／带 key 恒通）＋**placement 静态钉新格**（闸拦语先于臂先于 ledger-recent＝gsarm 恰一枚）；rev17z needles 零滚（不 bump） |

## 四、新格落码（F-3/F-4/GW2/GW3/GW4/GW5）

- **F-3 字节级透传（夹具级）**＝门表活面直插 handler 门（gate_registry selftest 直插先例）＋申报走 config `backend_plugins` 装载真路（plugin_registry 校验器在岗＝契约 v3 形状合＋K-6 不破）＝断言三枚：进程内 GET req 形制（method GET/path＝source_face 面值/body None）＋域面值 `face_values.domain_value` 直读＋嵌入段再序列化与 handler 回包**逐字节对等**。生产级现效候装载直证入遗留-1。
- **F-4 败域三态**＝gate_unregistered（门在岗＋申报缺位＝domain 退门键＋sections 缺位）／handler_timeout（`_AGG_GATE_TTL_S` patch 缩窗夹具＝模块级名引用沿 GS-4 先例）／payload_invalid（坏 JSON＋非 200（401 缺凭证案型）两变体）＝不造第三态读数✓。
- **GW2 臂 A＋臂 B**＝三枚 vport 面值从真申报件 `guard_entries[].port` 派生（测试码面零端口字面入写沿律）＝臂 A（expose 缺位态）三枚全零出现／臂 B（收敛态）首枚在、它枚零出现＝文本级判定面收窄至插件域行序列化文本（epoch 秒串含子串误判免疫＝如实注）＝llm 自身 vport 豁免天然成立（判定面不含 llm 行）。
- **GW3 llm gpu 三臂**＝hardware fixture（多设备取 index-0＋name 原样）→`{name, vram_total_gb:24.0}`＋`vram_free_gb` 键缺位／两节俱缺→整键缺位／engine 死（停留缺位＋fetch 拒连）→整键缺位行照出。
- **GW4 comfy gpu 三臂**（termdom）＝`cg._get` 打桩三键出值（round 公式对表 24.0/21.5）／TTL 窗内二次问讯**零重探**（打桩计数恰一枚）／宿主超时（`_get` 抛）→该行 gpu 缺位行照出零扰动。
- **GW5 monitor 零伤**＝monitor.js 全文 grep `/gateway/status` **零命中**直证（F-8 同格）＋fetch-frame 主数值位标量律源码在位钉（`val.every(x=>typeof x==="number")`＝ports[] 对象数组不入 arrays 不渲＝收敛＋gpu 零伤）。

## 五、gpu 腿落点取舍理由＋凭证方案取舍理由

1. **gpu 落点**＝llm 腿居内核 `_engine_fetch` 单点停留（ADR §9.4「零新增 GET」白纸＝一次 fetch 喂 live＋gpu 两快照＝停留居读腿＝insert-only 零热路径扰动）；comfy 腿居插件侧 `h_gateway_status`（ADR §十-3″＝内容归域＝缓存居域内＝门面透传零读探针）＝门面聚合腿对该段零解释。
2. **凭证定案（本窗实证在册）**＝插件侧 `auth_key_middleware`＝method×path 全矩阵 default-deny＝进程内 GET 申报 source_face 须携一枚 fp8 **命中插件台账**的裸 key。实证：engine_metrics_key（Basalt api-key.txt）fp=514c6a7e ∉ 插件台账（{355d4460,2818a2b4,3cf17374,4e4127cb,f6d9412f}）；auth-keys.json 只存 fp8 册（raw keys removed from disk＝OPS-1211-KEYSYM 在册）；RUNTIME_ENV 注入面仅 GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT/PYTHONUNBUFFERED＝**内核进程现无在册合法途径持一枚命中插件台账的裸 key**＝裁＝诚实缺省零凭证→插件侧 401→该域 payload_invalid fail-soft（缺位不猜＝不旁路不放宽 default-deny）＋显式供键新载键（config `plugin_agg_key_file(s)` 沿 engine_metrics_key_file 先例／env `GATEWAY_RAW_KEYS`＝夹具注入面）＝fp 查集命中才携。生产 comfy 域现效需主理配供键＝遗留-1。
3. **跨环机制**＝同步 handler＋daemon 线程限时 join（见载荷 A-1）＝不用 `run_coroutine_threadsafe(door["handler"](req), loop)`（同步函数非协程＝首版勘误已修在册）。

## 六、复跑全绿册单（载荷＋随修＋新格终态）

| 册 | 读数 |
|---|---|
| **selftest_gateway_status**（主钉册） | **35/35 PASS**（exit 0＝GS/F 旧格 22＋新格 F-3×3/F-4×3/GW2×2/GW3×3/GW5×2＝先验红随码转绿✓） |
| **selftest_termdom_rename** | **230 passed, 0 failed**（G-V4 滚钉命中＋T3l 收敛单行绿＋GW4×3 新格绿） |
| **selftest_comfy_split_parity** | **55 passed, 0 failed**（P1 两枚滚钉命中✓） |
| **selftest_qryledger** | **15/15 PASS**（F-6c/F-3c 随修后绿） |
| **selftest_consume_legs** | **17 checks, 17 green, 0 red**（C8 滚钉 blob＋行数恒等命中✓） |
| **selftest_meter_exit** | g1–g6 全 PASS（G6 换址后身份对称对绿）；exit=1＝该册清理腿触本机 safe-delete 批量闸（`TK-METEREXIT-SYM-20261212-1/guard` 残留＝在册旧案型＝非本票产物＝零重试零绕行） |
| **selftest_proxy**（真起子进程册） | **97/98 PASS**＝T-GS v1＋F-6 矩阵四格＋placement 钉＋A-3 401 具形＋whitelist 五枚组全绿；唯红＝③-7 编码守卫 `MANIFEST.md=False` 单面＝该件工作区 LF 单态（`git status` 零触＝非本票产物＝GWENGP 回执同款在册环境层旧案型） |
| 邻跑：taskerr | 18/18 |
| 邻跑：p5gate_samecard | 25/25 |
| 邻跑：registry_consume | 52/52 |
| 邻跑：switchctrl | 23/23 |
| 邻跑：llm_probe（双轨自证基座跑） | 6 green, 0 red |
| 邻跑：facade_route_arm | 12/12 |

§F 逐格：F-1 ✓（GS-1）／F-2 ✓（GS-2 换址九键闭集）／F-3 ✓（夹具级字节对等；生产级入遗留-1）／F-4 ✓（三态恰等）／F-5 ✓（GW2 两子臂）／F-6 ✓（proxy 矩阵四格＋placement 钉）／F-7 ✓（表上全册）／F-8 ✓（`_gateway_identity` diff 零触＋monitor.js grep 零命中入册）。§F-GW1 ✓（T3l）／GW2 ✓／GW3 ✓／GW4 ✓／GW5 ✓。

## 七、遗留如实

1. **生产级现效两枚候主理窗**：①comfy 域聚合段现效需主理配供键一枚（config `plugin_agg_key_file` 指认命中插件台账的裸 key 文件，或换码窗装载＋供键）＝未配态＝该域行如实 `{domain:"comfy",error:"payload_invalid"}`（dev 机夹具直证＝proxy 子进程域行 `gate_unregistered` 读数在册＝申报与门表不同 cfg 案型）；②内核码面改动＝门面进程候换码窗装载即效（沿 TASKERR/EXPWIDE 口径）。F-3 生产级现效（门内直取 vs 门面嵌段对拉）归该装载窗。
2. **双申报面同步实况登记（租约外零触）**＝仓根 `config.json`（untracked 运行件）内联 `backend_plugins[].status_exposure.expose` 现值**已＝`["comfy-A"]`**＝与盘上 `plugin_declaration.json` 本票换值同值＝两面已同步零不同步；`probe_allow_ips` 现值 `["192.168.31.230"]`（NAS 探针）在册；`plugin_agg_key_file(s)` 现缺位＝与遗留-1 对表。
3. **§十二甲/乙/丙零预**＝segments[] T/V 角色计数行零动（甲）；全机含 T/V 占卡普查不裁入对外面（乙）；多设备整卡清单/`gpu.name` 包裹串归一化零预（丙）；LLM free 减法推导零采（§十二-口径二行）。
4. **版本针零 bump**＝GATEWAY_VERSION 保持 rev17z（族针随册归 NEEDLE 薄票另笔＝GWENGP/EXPWIDE/TASKERR 先例形制）＝proxy rev17z 两 needle 零滚绿。
5. **在册环境层两枚非本票产物**＝proxy ③-7 MANIFEST.md 工作区 LF 单态红＋meter_exit 清理腿 safe-delete 闸拒＝两枚 GWENGP 回执同款在册旧案型＝归清洁/收口面＝本席零重试零绕行。
6. 仓根无 `skills/sop/scripts/` 实体（现读）＝脚本调用点归主理面＝本席零手改账本✓。
7. `.scratch/TK-UNIGW-GWFACADE-20261220-1/` 日志件（先验红两枚＋基线两枚）＝候收口窗清理（临时工作物守则）。

## 八、写域自证（`git diff --numstat` 终态现跑）

```
351  26  gateway/collector_proxy.py
 89   0  gateway/plugins/comfy_split/comfy_gateway.py
  1   1  gateway/plugins/comfy_split/plugin_declaration.json
 18   2  tests/selftest_comfy_split_parity.py
 12   1  tests/selftest_consume_legs.py
294  29  tests/selftest_gateway_status.py
 15   3  tests/selftest_meter_exit.py
114  20  tests/selftest_proxy.py
 16   4  tests/selftest_qryledger.py
124  18  tests/selftest_termdom_rename.py
```

＝恰十枚＝全落租约 path_globs（`gateway/**`＋`tests/**`）＋本回执（`.collab/returns/engineer/**` 租约内）＋`.scratch/<票号>/`＝零越界✓＝docs/.archive/仓根 tests 真源之外零触（本票无仓根 tests/ 面改动）＝他票票体零触✓。

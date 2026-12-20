# 完工判词 — TK-UNIGW-GWFACADE-20261220-1（QA 席独立验收·节点4·第二道）

- 验收轮＝2026-12-20（基座解释器 C:/ProgramData/Anaconda3/python.exe·HEAD `0b8792a` 现读·工作区十枚未提交载荷＝git status --porcelain 现跑恰十枚 M＋票链三件 untracked＋一 .miora 杂物与判据无关如实注）
- 输入件哈希链现算＝票面 `1996b5f408010dbafe4d7bcebd5fff6afe3555d8`／裁定件 ADR `7f2dbdb868e5cfb8d893ca09b4b4229800eaf987`／回执 `bc0e79f7f0c4216eaa1553c360dba676f1557a5d`（三件全文两读在册＝判据口径从票 §三＋§三之二＋ADR §四/§4.4/§八–§十二）
- claim 登记表零引用＝投递前对账槽行不适用（本判词工件零引用 claim 登记表实例件内主张＝沿 GWENGP/EXPWIDE 先例形制）
- 独立现跑现读十一项判据全数通过＝**通过（零退回）**＝瑕疵四条登记不阻断＋遗留核证两枚承认为候装载项非缺陷
- 零 commit／零走账／票面与回执零触＝本席验收面零改码；stash/pop 归因复核窗现场复原直证见 §九

## 1. F-1/GS-1 v1 封套键集恰等 ✓（读断言源码非只看 PASS）

- 断言源码直读（selftest_gateway_status.py GS-1 段）＝`set(p.keys()) == {"schema","machine_id","generated_at","domains"}` 恰等＋schema 面值 `"unified-status/v1"`＋**`"domain" not in p and "ports" not in p` 双退场直判**＝顶层 domain 单值键＋顶层 ports[] 不留双形钉在位；domains 数组 llm 行居首＋sections 含 kernel/llm-status 键钉在位。
- 现跑＝35/35 PASS（exit 0）＝先验红随码转绿成立；GS-1 旧五键集对 v1 断言形制＝G4PRIORRED 先例在册。

## 2. F-2/GS-2 llm 行九键换址恒等 ✓

- 换址寻址腿＝`_llm_row()`（domains[domain=="llm"].sections["kernel/llm-status"].ports[0]）＝全册八处旧 `["ports"][0]` 寻址全数换腿＝行构造零重写（collector_proxy diff 直读＝row 构造段仅 gpu 挂键 +4 行＝八键派生腿逐字零动）。
- 九键闭集＝{vport,engine,gpu_bind,vram_gb,available,current_tasks,engine_live,engine_port,gpu} ⊆ 断言＋七基础键必在场断言＝engine_port/gpu 两「在场才写」键缺位夹具合法（GW3 三态具名钉另格）；GS-4/GS-5/F-1 旧格换址后语义零变现跑绿。
- gpu 对象面值沿 ADR §9.3/§十：`_engine_gpu_from_body` 源码直读＝name 自报串原样（index-0 主设备选取＋单设备对位＋混入非对象坏形缺位）／vram_total_gb==round(mt/float(2**30),1)／basalt 无 free 字段→vram_free_gb 键缺位零算术推导＝逐键缺位不猜✓。GW3 三臂现跑绿（出值 24.0＋两节俱缺整键缺位＋engine 死缺位行照出）。

## 3. GW1 expose 收敛真件直读 ✓

- `git diff plugin_declaration.json`＝恰 :110 一行换值 `["comfy-A","comfy-B","comfy-V6"]`→`["comfy-A"]`＝diff 全文其余字节零动（hunk 恰一枚 ±1 行现读）；工作区 CRLF 160/LF-only 0/len 5935 现测✓。
- 哈希对表（git hash-object 现算）＝norm blob **`d3ef951c5b1f684e087796dd12289233eeb15bc8`**＝与回执申报恒等✓＋**恰回 SAMEGATE-ON 历史值**＝`git cat-file` 现读历史笔 `63f9c02`（SAMEGATE-ON 载荷）该文件 blob == d3ef951c 对表直证（开满即回退＝EXPWIDE a7159f80 退位）；raw CRLF 态 `6c348b59` 现算恒等✓。
- termdom T3l 真件装载钉＝现跑 PASS＝`[r.get("name") for r in pr_] == ["comfy-A"]` 恰一行＋七键基础闭集±gpu 两态＋engine 对表直读✓。

## 4. GW2 臂 B 文本级机判直证 ✓（夹具档·收窄如实注）

- 臂 B（收敛态）现跑绿＝首枚 vport（1101）在插件段文本、2001/3001 零出现；臂 A（expose 缺位态）三枚全零出现沿册✓；三枚 vport 面值从真申报件 `guard_entries[].port` 派生＝测试码面零端口字面入写沿律✓。
- 判定面收窄＝插件域行序列化文本（epoch 秒串子串误判免疫＝回执如实注在册）＝夹具级＝生产级全文本对拉归遗留核证-1（见文末）。

## 5. F-4 败域三态夹具真实 ✓

- 三态夹具源码直读＝(a) gate_unregistered＝门在岗＋申报缺位（无 backend_plugins 装载真路）→domain 退门键＋error 恰等＋sections 缺位；(b) handler_timeout＝`_AGG_GATE_TTL_S` 模块级 patch 缩窗 0.2s 对 sleep 1.0s handler（GS-4 patch 先例＝零码面值改）；(c) payload_invalid＝坏 JSON＋非 200（401 缺凭证案型）两变体＝error 面值恰等闭集三值、不造第三态读数✓。现跑三格全绿。

## 6. F-6 key 闸矩阵 ✓

- 两闭集 diff 直读＝`_AUTH_ALLOW` 删 `/gateway/status` 一枚（余九成员逐枚零动现码直读）＋`_PROBE_ALLOW_ROUTES` 四→五枚（verbatim 新串 needle 随滚）；门面路由臂闸前退场＋闸后 placement 新臂（`if gpath == "/gateway/status":` 恰一枚＋闸拦语先于臂先于 ledger-recent 静态钉现跑绿＝gate=123715 < arm=144084 < ledger=145128）。
- proxy 册现跑四格绿＝退场臂 keyless 无白名单→401 具形 byte-exact／白名单正臂 keyless 200＋v1 面＋零 relay hits（本地臂不转发）／带 marker key 恒通 200／A-3 双 key 册缺位态随闭集换册同落 401 具形（旧 200 面值滚＝合法随册非弱化＝随滚注在册）。

## 7. GW4 comfy gpu 腿 ✓

- 码面直读（comfy_gateway.py）＝`_SYSSTAT_GPU_TTL_S = 2.0`＋`_sysstat_gpu_cache` 逐宿主 `{url:(mono_ts, gpu|None)}` 窗（含缺位态不重探）＋`_sysstat_gpu_snapshot` devices[]→name 原样＋vram_total/vram_free round 公式＋多设备 index-0＋坏形缺位＋GIL 原子整体重绑无锁纪律沿册。
- 现跑三臂绿＝GW4b TTL 窗内二次问讯打桩计数恰一枚＋两面等值／GW4a 外露 D 行挂 gpu 三键（24.0/21.5 round 对表）／GW4c `_get` 抛＝该行 gpu 缺位行照出零扰动。

## 8. F-7 复跑＋哈希对表 ✓（本席独立现算）

| 册 | 回执申报 | 本席现跑 |
|---|---|---|
| selftest_gateway_status | 35/35 | **35/35 PASS（exit 0）** ✓ |
| selftest_termdom_rename | 230/0 | **230 passed, 0 failed** ✓ |
| selftest_comfy_split_parity | 55/0 | **55 passed, 0 failed** ✓ |
| selftest_qryledger | 15/15 | **15/15 PASS** ✓ |
| selftest_consume_legs | 17/17 | **17 checks, 17 green, 0 red** ✓ |
| selftest_proxy | 97/98 | **97/98 PASS**（唯红③-7 归因见 §9）✓ |

- 哈希独立现算对表（git hash-object 过滤面）＝collector_proxy 新 blob **`2a6b55e5742ec86435586ceab769435dba97f1ec`**（3375 行＝CRLF 3375 单态现测）✓／comfy_gateway **`2ee272efca83f752a0adb7c458ce43941df2e00d`**（LF 单态＝raw==norm 现算恒等）✓／declaration norm **`d3ef951c`**（对 git cat-file 历史笔 63f9c02 现读对表恒等＝恰回 SAMEGATE-ON 值）✓。
- G-V4 函数体哈希＝本席独立现算（_vq_abody 同款 async-aware 截取算法自写复跑）＝h_gateway_status 体 sha256 **`a560343cda2c…d5d7c`** 恒等✓＋同族其余八枚（_lane_worker/_submit/_wait/计量两腿/H3/桥面/h_queue）恒等零触✓。
- meter_exit g1–g6 全 PASS＋exit=1（safe-delete 闸＝§9 归因）；G6 换址两读点＝只换址不换算＝identity 对称对语义零触直读✓。

## 9. 两枚非绿归因复核 ✓（stash 双窗坐实既存债）

- 程序＝diff 备份（`.scratch/TK-UNIGW-GWFACADE-20261220-1/qa/qa_payload_backup.patch`）→ `git stash push` 十枚 → HEAD 基线复跑 → `git stash pop` 复原。
- proxy ③-7 MANIFEST LF：HEAD 基线复跑＝**93/94 同态红**（同枚③-7＝MANIFEST.md=False）＝既存债坐实；现测 MANIFEST.md 工作区 CRLF 0/LF 1026 单态＋`git status` 零触＝非本票产物＝GWENGP 回执同款在册环境层旧案型✓。
- meter_exit safe-delete exit=1：HEAD 基线复跑＝g1–g6 全 PASS＋同条 safe-delete 批量闸拒（`.scratch/TK-METEREXIT-SYM-20261212-1/guard` 残留触阈值）＋RC=1 同态＝既存债坐实＝本票零产物✓（该残留目录删除请求本席已被闸拒＝不重试不绕行＝归清洁/收口面）。
- 复原直证＝stash pop 后 `git status` 恰十枚 M＋`git diff HEAD --numstat` 逐枚行数与回执 §八 **逐字节恒等**（351/26·89/0·1/1·18/2·12/1·294/29·15/3·114/20·16/4·124/18）✓＋stash list 空✓。

## 10. 边界硬判（用户 17:43 裁定入判据）✓

- 对外载荷面零 T/V 身份＝GW2 臂 B 夹具收敛态插件段文本零 comfy-B/comfy-V6 行零 2001/3001 字面（§4）＋proxy 活体 T-GS 格 domains 现读＝comfy-split-gateway 行如实 error fail-soft 零身份行。
- 无全机占卡普查字段＝gpu 挂键位全码面 grep 闭集恰两枚＝collector_proxy :1482（llm 行）＋comfy_gateway :6503（prows＝仅 expose 命中行）＝零第三挂点位✓；segments[] T/V 角色计数行零动（甲案沿册）✓。
- 内核码面零生成域词表零端口字面＝聚合腿六函数＋gpu 腿两函数体扫描＝端口字面零命中；命中数字仅 OPS-1211 票号注释与 HTTP 200/401 状态判定（非端口非词表）＝面值常量直读＝`_AGG_DOMAIN_FACE="llm"`/`_AGG_LLM_SECTION_FACE="kernel/llm-status"`/`_AGG_GATE_TTL_S=2.0`/`_AGG_ERROR_FACE` 三值✓；comfy_gateway gpu 腿 url_by_port 从 `_managed_hosts()` 现读派生＝零端口字面沿律✓；`/comfy/ports` dit_ports D 段过滤臂（:4986 `roles.get(vport) != "D": continue`）码面在位直读＝臂 B 双保证 (b) 腿承沿。

## 11. F-8 零触自证 ✓

- `_gateway_identity`＝diff 唯一出现处＝hunk 头上下文标签行（`@@ -1123,15 +1215,222 @@ def _gateway_identity(cfg):`）非改动行；本席另以严格本体截取（顶格注释块不吞）对 HEAD 工作区两态现算＝函数体 sha256 恒等（606a6728… 两态同值）＝零触坐实✓。
- monitor.js＝diff 零行＋`git status monitor/` 零触＋GW5 两枚钉现跑绿（全文零 `/gateway/status` 引用＋fetch-frame 标量律源码在位＝ports[] 对象数组不入 arrays 不渲＝收敛+gpu 零伤）✓。
- GW5 monitor 零伤钉在场✓。

## 瑕疵清单（不阻断）

1. GW2 臂 B 判定面收窄＝夹具级插件域行文本（非生产全文本）＋夹具 handler 回包自造不经真 `/comfy/ports`＝ADR §8.4 双保证 (b) capability D 过滤腿在该夹具内未被穿过（码面臂在位已直证＝§10）＝生产级全文本零出现对拉归遗留核证-1 装载窗。
2. GW1/T3l gpu 两态断言＝宿主死活两态皆绿＝夹具对宿主免疫＝真宿主自报三键现值直证候装载窗（GW4a 系打桩出值夹具档）＝沿回执档位白纸非缺陷。
3. 回执 §载荷C 行数面值「7224 行」＝python splitlines 口径（文件末无换行）；wc -l 口径 7223＝两口径差一枚＝comfy_gateway 无行数钉在 C8（行数钉只 collector_proxy 3375＝wc 口径恒等✓）＝笔误级面值注登记。
4. `_agg_plugin_gates` 经 `_gate_registry._DOORS` 私有面只读消费（door_roster 快照无 handler/loop 三门键＝活面唯一源）＝回执 §载荷A-1 理由白纸在册＝内核 import 内核方向合规＝观察注非违例。

## 遗留核证（验收面承认为候装载项非缺陷）

1. **生产级 comfy 域聚合现效**＝候主理配供键一枚（config `plugin_agg_key_file` 指认命中插件台账裸 key，或换码窗装载＋供键）＋F-3 生产级现效（门内直取 vs 门面嵌段对拉）归该装载窗直证＝dev 夹具直证与缺配 fail-soft 具名读数在册（proxy 子进程域行 gate_unregistered＝申报与门表不同 cfg 案型）沿回执 §五-2/§七-1。
2. **内核码面改动换码窗装载即效**＝候主理窗（沿 TASKERR/EXPWIDE/GWENGP 口径）。

## 判词

**通过（零退回）**＝十一项判据独立现跑现读全绿＋三枚 blob/G-V4 函数体哈希独立现算恒等＋declaration 恰回 SAMEGATE-ON 历史值 git 对表直证＋两枚非绿 stash 双窗同态红既存债坐实＋十枚载荷 pop 复原 numstat 恒等＋先验红随码转绿成立。现效口径＝生产级 comfy 聚合候配供键＋换码窗装载归主理＝验收面承认为候装载项非缺陷。EXPWIDE 开满登记随滚作废注记＋MANIFEST 随滚笔归主理面随笔。

——QA 席（沈得严·独立验收·12-20）

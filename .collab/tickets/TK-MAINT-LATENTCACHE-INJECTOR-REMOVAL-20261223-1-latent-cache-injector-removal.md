# 施工票：摘除 latent cache 直连解码旁路注入器（维护·功能变更）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1`
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席 `injector-removal-arch`（开票实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-23）
- 前置票：无（与载体一/二/三原票为「原机制在册＋本票摘注入器」承继关系非互斥；删缓存本体另票未立）
- 候裁点：零枚（用户已拍板停用注入器，主理人转达；本票只细化落点不改方向）
- 设计件真源＝`.collab/architect/设计-摘除latent-cache注入器-20261223.md`（本票四字段与设计逐节对应：①↔§〇/§1.5、②↔§二逐刀、③↔§五验收钉、④↔§二刀 D／§四、⑤↔§七）
- 裁定来源：用户原话「为什么上游会知道你分段的事情？你把这种东西告诉上游，不是噪声吗？现在就因为这些噪声导致投送一直出问题！」（主理人转达·不得重新征询）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**摘除既有注入路径**＝删 `run_generic_ab` 命中路（`comfy_gateway.py:2088-2111` 判定＋:2132-2151 注入）、ditout 命中旁路（:2048-2079、:3399-3430）、`cond_split.build_t`/`build_dv` 空 latent 旁路（:245-271）；零新机制零新开关；
  - ② 状态持有问＝**零新盘上状态面**＝存量缓存根（`cache/reflatent_cache/`、`cache/ditout_cache/`）保留不读不删，索引零触；申报面仅两枚布尔值回滚 `true→false`；
  - ③ 失效归属问＝注入器摘除后失效方向为「命中加速面退场、段内重算」（性能回落），非「误杀正常请求」——分段主干桥零触，任务面恒定可执行；刀 C 空 latent 回落悬空为唯一可红点，验收钉 7 前置验证。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/` 三文件＋申报件）＋测试域（`tests/` 册滚更）；零契约域零 docs 域零宿主域
- 威胁实例背书＝用户事故实证＝上游（A 侧）从宿主 `/history` 回显看到 `LoadLatent`／`LoadMiniMaxH3AVLatentCache` 直连解码旁路与 `facade_<tag>_ab`／`facade_lfp_<fp>_enc`／`facade_cfp_*`／`facade_dfp_*` 桥文件名，投送持续出问题（主理人转达）
- 产品闸状态＝用户 L0 直拍（停用注入器）＝产品闸在场；零对外报文新增＝零对外词汇新增（宿主图内节点减少，非对外面新增）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋自测复跑）；关键例子＝见 §③
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指设计件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

用户裁定：**停用 facade latent cache 注入器**——`LoadLatent`／`LoadMiniMaxH3AVLatentCache` 直连解码旁路不得再被注入进投宿主的图。分段内部结构（桥文件名、保温件前缀、内部 client_id）不得经宿主 `/history` 回显外泄给上游。

1. **摘除射程＝仅注入器**：缓存命中后的直连解码旁路（`9012` LoadLatent 命中路、ditout 命中路 `b_path` 按名替换、`9005` 空 latent 旁路）摘除；缓存读写本体（指纹判定 `latent_fingerprint`／`ditout_fingerprint`、落盘写入 `SaveLatent 9011` 叠注＋`reflatent_cache_store`／`ditout_cache_store` 扣押腿、`index.json` 索引）**不一并删**——停用注入与彻底删缓存子系统分开，删本体另票（设计 §〇、§二刀 E）；
2. **命中回落＝正常段内生成**：摘除后缓存命中概念在代码层面消亡（`reflatent_cache_lookup`／`ditout_cache_lookup` 调用点全删），任务恒走段内生成（A/D 段照常提交、照常采样、照常过桥喂 B）；缓存只写不读（设计 §三）；
3. **分段主干零触**：T/D/V 段拆分、`run_split` 分派、`run_passthrough` 整图直投、`split_rules.apply_a`／`apply_b` 过盘桥零触；`_bridge_cid`／`_submit_cid` 同值律（`comfy_gateway.py:4284-4305`）零触，`client_id` 不改名；
4. **申报面裁定**：`plugin_declaration.json:146` `reflatent_cache.value` 与 `:152` `ditout_cache.value` 由 `true` 改 `false`（cap 两节零动，理由见设计 §二刀 D）；
5. **存量缓存处置**：`cache/reflatent_cache/` 与 `cache/ditout_cache/` 存量保温件与索引保留不读、不清理、不删索引（设计 §四）；
6. **测试连带**：`tests/selftest_comfy_split_parity.py` PINNED 钉滚更＋注入器机械钉；`tests/selftest_bridgecid_gateface.py` 零动。

### 缺口盘点（设计在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | reflatent 命中路 `9012` LoadLatent 注入（`comfy_gateway.py:2132-2151`） | **本票主修面**＝刀 A 删判定＋注入，改挂只写不读 |
| G-2 | ditout 命中路 `b_path` 按名替换直落 B 段（:2048-2079、:3399-3430） | **本票主修面**＝刀 B 删判定＋早返，扣押腿写入保留 |
| G-3 | H3 空 latent 旁路 `9005` LoadMiniMaxH3AVLatentCache（`cond_split.py:258-260`） | **本票随刀面**＝刀 C 摘读旁路、保写入配对，D 图回落原节点链 |
| G-4 | 缓存子系统本体（指纹／store／索引／回收） | **票外面**＝删本体另票（本票保留函数体） |
| G-5 | `cond_cache` 载体一（`facade_cfp_`） | **票外面**＝不在 LoadLatent 直连解码旁路射程（喂 `ConditioningLoader`），零触 |
| G-6 | `9011` SaveLatent 写入叠注仍在 A 图内可见 | **已知残留**＝只写不读保留（设计 §六 R-1）；若后续裁定写入亦摘另票 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 `gateway/plugins/comfy_split/comfy_gateway.py`（注入器摘除主面）

- **刀 A（reflatent 命中路，:2081-2151）**：
  - 删 `if bridge == "img" and reflatent_switch_face():` 命中判定整段（:2088-2111）：`latent_segment_info`／`latent_fingerprint` 调用、`reflatent_disk_free` 读数、`reflatent_cache_lookup`、`copyfile` 到 `COMFY_IN`、`latent_hit`／`lat_mid`／`lat_dst`／`lat_face` 命中半；
  - 删命中路 `if latent_hit:` 整块（:2132-2151）：`ag["9012"]` 构造、`lseg["consumers"]` 重接、`ag.pop(encode)`、悬空入边清理；
  - 写入叠注改挂：`elif lat_face:`（:2152-2162）改为在 `bridge == "img" and reflatent_switch_face()` 开关开且 fp 可算时直接叠注 `9011`（`lseg` 仍需 `latent_segment_info` 定位 encode 节点供 `[encode, 0]`，`lfp` 仍需 `latent_fingerprint` 命名保温件；**不做 lookup、不做复制**）＝只写不读；
  - `_reflatent_ab_clean()`（:2113-2124）简化：`lat_dst` 恒空（无 input 当发件），仅清 `9011` output 推定名件；缓存根保温件仍零触；
  - 搬运段（:2260-2284，`lat_face` 分叉 `reflatent_cache_store`）保留，仅触发条件随改挂收敛。
- **刀 B（ditout 命中旁路，:2045-2079 与 :3396-3430）**：
  - `run_generic_ab`：删 `ditout_hit` 判定块（:2048-2063）与命中早返块（:2065-2079）；`dfp` 保留为写入扣押判定（`if bridge == "img" and ditout_switch_face():` 仍算 `ditout_fingerprint`，仅供 :2236 扣押腿）；删 `ditout_cache_lookup`、`copyfile` 到 `COMFY_IN`、`b_path` 按名替换、`dout_keep_dst` 清单；
  - `run_generic_tsplit`：同形删（:3399-3414 判定块与 :3415-3430 早返块）；`dfp` 保留供 :3480 扣押腿；
  - 扣押腿（:2227-2252、:3473-3496）零触。
- **刀 C 随动（H3 空 latent，:3553-3572、:3595、:3677）**：
  - 删 `9003` 一致性校验腿（读 `th["outputs"]["9003"]["cache_path"]` 对拍 `empty_cache`）；
  - `build_dv` 调用去掉 `empty_cache` 参（:3595）；收口清理清单去掉 `empty_cache`（:3677）。
- **禁动面（本文件内）**：`_bridge_cid`（:4288）／`_submit_cid`（:4297）／`_ab_bridge_paths`（:1962）／`_ab_save_face`（:1985）／`_ab_leg_b`（:1939）／`run_split`（:1897）／`run_passthrough`（:3684）／`_run_h3_three_leg` 其余段（T/D/V 提交与 gauge）／`reflatent_cache_lookup`（:2541）／`reflatent_cache_store`（:2564）／`ditout_cache_lookup`（:2855）／`ditout_cache_store`（:2878）／各 `*_switch_face`／`*_cap_face`／`*_disk_free`／索引读写腿／回收四腿／`cond_cache_*` 载体一全族——**函数体一律字节零触**（lookup 函数成无调用点属预期，删本体另票）。

### ②-2 `gateway/plugins/comfy_split/cond_split.py`（刀 C）

- 删 `build_t` 的 `g[SAVE_EMPTY]`（:245-247）；删 `build_dv` 的 `g[LOAD_EMPTY]`（:258-260）与 `latent_targets` 重接（:269-271）——D 图回落原节点链重建空 latent；
- `build_dv` 签名去掉 `empty_cache` 形参；`SAVE_EMPTY`／`LOAD_EMPTY` 常量（:42）退场；
- `build_t` 的 `SAVE_COND`（:242）与 `build_dv` 的 `LOAD_COND`（:255）零触；
- **候验证点（施工前置）**：空 latent 产出器是否在 D 段 `_t_member_ids` 摘除集之外——用 H3 夹具对 `build_dv` 产物跑 `validate_quiet`（`split_rules.py:1125`）须返回 `[]`；若悬空，正解＝把空 latent 产出器从 T 摘除集豁免（沿 `VAE_REQUIRED_PRODUCERS` 豁免形制，`cond_split.py:227`），**禁恢复旁路**；豁免形制须在回执登记（设计 §二刀 C-5）。

### ②-3 `gateway/plugins/comfy_split/plugin_declaration.json`（刀 D 申报面）

- `reflatent_cache.value`（:146）`true→false`；`ditout_cache.value`（:152）`true→false`；
- `reflatent_cache_cap`（:149-150）、`ditout_cache_cap`（:155-156）值 `0` 字节零动；`cond_cache` 两节、`split_switch`、`samecard_gate` 零触。

### ②-4 `tests/`（刀 F 滚更）

- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉随 `comfy_gateway.py`／`cond_split.py` 字节变化现值现算滚更（旧→新对注，沿册形制）；头注 :449-450、:462-464 注入器描述改写为「只写不读」语义；增格：`9012` 命中路不存在的机械钉（构造命中夹具调 `run_generic_ab` 路径时提交图无 `9012`、`_submit` 调用次数与未命中路相等）；
- `tests/selftest_termdom_rename.py`：施工时复核是否引用 `9005`／`SAVE_EMPTY`／`LOAD_EMPTY`，引用则随刀 C 滚更；无引用则零动；
- `tests/selftest_bridgecid_gateface.py`：`_bridge_cid`／`_submit_cid` 同值律零触，本册零动。

### ②-5 禁动面（全票）

- `gateway/plugins/comfy_split/split_rules.py` **整文件零动**（`CACHE_CLASSES`／`apply_a`／`apply_b`／`find_bridge`／`latent_*`／`ditout_fingerprint` 全部保留）；
- `gateway/plugins/comfy_split/split_graphs.py` 零动（`build_b` 的 `LoadMiniMaxH3AVLatentCache` 是分段主干桥，非缓存命中旁路）；
- `docs/`、`.archive/`、`audits/`、宿主 ComfyUI 实例、`condcache_purge_tool.py` 零触。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（`9012` 命中路计数＝0）**＝`grep -n '"9012"' gateway/plugins/comfy_split/comfy_gateway.py` 计数＝0；`grep -n 'CACHE_CLASSES\["img"\]\["load"\]'` 命中路构造计数＝0；
- **验收②（lookup 调用点＝0）**＝`grep -n 'reflatent_cache_lookup(\|ditout_cache_lookup(' gateway/plugins/comfy_split/comfy_gateway.py | grep -v '^.*def '` 计数＝0（函数定义保留在 :2541／:2855）；
- **验收③（H3 旁路计数＝0）**＝`grep -n 'SAVE_EMPTY\|LOAD_EMPTY\|LoadMiniMaxH3AVLatentCache' gateway/plugins/comfy_split/cond_split.py` 计数＝0；`comfy_gateway.py` grep `9003` 一致性校验段计数＝0；
- **验收④（写入面保留钉）**＝`grep -n 'reflatent_cache_store('` 调用点＝1（:2279 段）、`ditout_cache_store(` 调用点＝2（:2247、:3491 段）、`ag\["9011"\]` 构造点＝1；`split_rules.py` `def latent_fingerprint`／`def ditout_fingerprint` 各＝1（文件零动直证）；
- **验收⑤（桥主干与 cid 同值律零触）**＝`git diff gateway/plugins/comfy_split/split_rules.py` 零行；`git diff` 对 `comfy_gateway.py` 的 :4284-4305（`_bridge_cid`／`_submit_cid`）与 :1962-1982（`_ab_bridge_paths`）区段零行；`tests/selftest_bridgecid_gateface.py` 独立复跑全绿；
- **验收⑥（申报面钉）**＝`plugin_declaration.json` `reflatent_cache.value`＝`false`、`ditout_cache.value`＝`false`；`cap` 两节值＝0 零 diff；`git diff --stat` 仅 `plugin_declaration.json`／`comfy_gateway.py`／`cond_split.py`／`tests/*` 四类文件；
- **验收⑦（H3 悬空钉）**＝`build_dv` 产物 `validate_quiet` 对 H3 夹具返回 `[]`（刀 C 候验证点直证，悬空未解视为验收未过）；
- **验收⑧（自测全绿）**＝`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_bridgecid_gateface.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致，新增 `9012` 机械钉在场）；
- **验收⑨（存量零触）**＝施工前后 `cache/reflatent_cache/` 与 `cache/ditout_cache/` 目录 listing 恒等（保温件＋`index.json` 未删未改）；
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）；
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**声明面关断**：`reflatent_cache.value`／`ditout_cache.value` 改 `false` 后，写入叠注（`9011`）与扣押腿随开关停写（开关读点保留）；读取面无代码可复活（调用点已删）。判据＝施工后 `plugin_declaration.json` 两节 `value` 机械读数为 `false`（验收⑥），且 `grep` 计数验收①②③＝0。
- 命中加速面退场为预期内性能回落（设计 §三），**非灰度回滚触发项**；回滚触发项仅验收⑦（H3 悬空）与验收⑧（自测红）——触发则整票 `git revert` 回滚（无数据迁移，存量零触，回滚后注入器恢复）。
- 运维侧「只关读、留写」姿势＝热改回 `true`（写入面恢复，读取面无复活路径），本票不设独立开关。

## ⑤ 边界约束

1. **摘除射程闭集**＝仅 `9012` LoadLatent 命中路、ditout 命中旁路、`9005` 空 latent 旁路三处；`SaveLatent` 桥（`apply_a`/`apply_b`）与 `LoadMiniMaxH3AVLatentCache` 桥（`split_graphs.build_b`、H3 `dg["9001"]`）是分段主干，零触；
2. **缓存本体保留**：指纹函数、`reflatent_cache_lookup`／`ditout_cache_lookup`、`reflatent_cache_store`／`ditout_cache_store`、索引读写腿、回收四腿、缓存根目录——函数体零触、存量文件零删，删本体另票；
3. **cid 同值律白纸**：`_bridge_cid`／`_submit_cid`（`comfy_gateway.py:4284-4305`）零 diff，`client_id` 保持 `facade-bridge-<host>`，禁改名；
4. **cond_cache 零触**：载体一 `facade_cfp_`／`cond_cache_*` 全族零触；
5. **刀 C 豁免纪律**：空 latent 产出器豁免（若验收⑦触发）须沿 `VAE_REQUIRED_PRODUCERS` 形制且回执登记，禁恢复旁路、禁静默扩大摘除集；
6. **写域闭集**：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_comfy_split_parity.py`（`tests/selftest_termdom_rename.py` 仅复核引用时随动）；写域外零文件；
7. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1`
- 路径集（glob）：`gateway/plugins/comfy_split/comfy_gateway.py`、`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`tests/selftest_comfy_split_parity.py`（`tests/selftest_termdom_rename.py` 候复核）
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §② 行号锚点（行号以施工时现读为准，漂移即停手上报）。

## 候裁单列（零枚·呈裁不自拍）

- 无。申报面 `true→false` 裁定（设计 §二刀 D）已由架构席在本票内裁定并给出理由，`ditout_cache`／`reflatent_cache` 开关改动不在候裁清单；删缓存本体为后续另票，不在本票射程。

## 风险登记入票

- R-1 `9011` 写入叠注仍在 A 图内可见（只写不读保留）＝分段内部信息残留泄漏，属用户裁定射程之外；后续裁定写入亦摘时另票（设计 §六）；
- R-2 命中加速面退场：重复图每次重算 encode 子树与 D 段，GPU 时间上升（裁定兑现代价，回执如实登记）；
- R-3 刀 C 空 latent 回落悬空（验收⑦ 候验证点）＝豁免形制预案在案，悬空未解前不合入；
- R-4 `reflatent_cache_lookup`／`ditout_cache_lookup` 成无调用点死函数（本票不删，删本体另票登记）；
- R-5 开关改 `false` 使写入停写、缓存根冻结（预期内；热改回 `true` 可恢复写入，读取面无复活路径）。

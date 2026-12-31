# G-9 设计件：`split_gateway.py` 拆分第二刀——声明/权重/缓存面外移

- 席位：架构席（顾长远，`g9-split-design-arch`）
- 日期：2026-12-31
- 性质：只读设计。未改动任何代码/测试/配置，未提交 git。行号全部为本席 2026-12-31 现读 `plugins/comfy_split/split_gateway.py`（**8,964 行**，含头部 BOM；AST 读行号）所得；任务书转递的盘点口径（9,054 行 / `:117` 等）已漂移，**现读为准**。现读 HEAD：`5607d82c626e8398970a92a4475401ba5a47ab49`（G-8 第一刀单提交，QA `G8-SPLIT-QA: PASS` 在册）。
- 前置：G-8 已闭环（`registry_status.py` 六函数 + `split_gateway.py` 同名薄转发 + 别名 import `import registry_status as _registry_status`）。本刀不重开 `registry_status.load_state` 签名、不触 `_registry_weight_face_fwhy` 接缝。
- 先例形制：`.collab/architect/G-8-split-gateway-registry-design-20261230.md`（16,863 字节）＋ `.collab/tickets/TK-STRUCT-SPLIT-GW-G8-20261230-1-dispatch-v1.md`。本件与 G-8 形制一致：纯计算/状态叶搬走、路由薄层留原地、强耦合处用惰性 callable 注入而非预取、parity 钉值滚更、新模块函数去前缀且禁止双命名并存、施工席不自行提交（主理人裁定后执行）、出界条件事先写死。

## 结论（一句）

**部分可拆：G-9 不能按盘点「`_decl_*` / `_weights_*` / `_condcache_*` / `_profile_*` 外移」整族搬走——现读核实：只有 `shape_gate`（纯函数）与 `_weights_extract` / `_weights_shape_ok` / `_internal_artifact_name` 三枚权重叶（连带 `_MODEL_SUFFIXES` 常量）可按 G-8 纯叶形制外移；其余目标 def 全部被模块级全局缓存 / 全局写面 / 路由期状态所有权锁定，必须留原地或转薄转发。且 `_shape_gate` 与 `split_rules.py` 现行判定面**无重叠、无可归一对象**——归一是虚构口径，G-9 只做搬运、判定逻辑零改动；若要归一须另票改判定语义。**

> 盘点差异登记：盘点口径称 `split_gateway.py` 9,043 行（现读 8,964）、`_registry_*` 区间 `:7690-8397`（G-8 已订正为三非连续段并闭环）；本刀目标 def 行号按 2026-12-31 AST 现读重钉（§①），盘点给出的 `:117/:126/:179/:199/:217/:537/:561/:611/:716/:1096/:3533/:3548/:3558/:3731/:6944/:6984` 与现读起行一致（仅 `_condcache_sweep_locked` 盘点未列 `cond_cache_*` 公开腿与 `cond_cache_*` 读数腿，§① 补全）。

## ① 现读核实：目标 def 全貌与调用点

### 1.1 目标 def 清单（AST 现读，含盘点未列的同族公开腿）

| # | def | 现读行号 | 形制（摘要） |
|---|---|---|---|
| D1 | `_decl_face(key)` | :117-123 | 读 `_DECL` 全局 + `_plugin_decl.face_value` + `_DECL_FACE_DEFAULTS` 常量 |
| D2 | `_declaration_refresh()` | :126-132 | `global _DECL` 写面；调 `_plugin_decl.load_declaration(hosts=_HOSTS, event_writer=_profile_events_write)` |
| P1 | `_profile_apply(prof)` | :179-187 | `global _PROF/_URLS/_HOSTS/D_URL/T_URL/V_URL` 写面 |
| P2 | `_profile_events_write(rec)` | :199-214 | 锁 `_PROFILE_EVENTS` + `env.work_dir()` append `facade_profile_events.jsonl` |
| P3 | `_profile_refresh()` | :217-273 | `global _PROF_CACHE/_REJECT_STAMP/_DEGRADE_STAMP`；命中 `os.stat`，未命中调 `_load_profile_full()` + `_profile_apply` + `_profile_events_write`；导入期 :276 首读 |
| W1 | `_weights_shape_ok(doc)` | :537-558 | 纯函数（仅 dict/list/str 判定） |
| W2 | `_weights_load()` | :561-596 | `global _WEIGHTS_CACHE/_WEIGHTS_REJECT_STAMP`；读 `env.WEIGHTS_PATH`，局部 `import yaml` |
| W3 | `_internal_artifact_name(v)` | :599-608 | 纯函数（依赖模块常量 `CACHE_DIR`） |
| W4 | `_weights_extract(graph)` | :611-630 | 纯函数（依赖 `_MODEL_SUFFIXES` 常量 + W3） |
| W5 | `_family_book_gate(graph, prompt_ext, observe=False)` | :633-694 | `global _WEIGHTS_ABSENT_STAMP/_WEIGHTS_OBSERVE_STAMP`；调 W4/W2/P2 |
| W6 | `_weights_gate(graph, prompt_ext)` | :716-734 | 派发：`_split_switch_face()` → `_registry_gate()` + W5(observe)；留原地（见 §②） |
| S1 | `_shape_gate(graph)` | :1096-1123 | 纯函数（仅 graph dict 遍历，零外部依赖） |
| C0 | `cond_cache_switch_face()` | :3410-3456 | `global _CONDCACHE_SWITCH_CACHE/_CONDCACHE_SWITCH_STAMP`；读 `_plugin_decl.DECLARATION_PATH`（mtime 守卫缓存形制） |
| C1 | `cond_cache_cap_face()` | :3459-3506 | `global _CONDCACHE_CAP_CACHE/_CONDCACHE_CAP_STAMP`；同上形制 |
| C2 | `cond_cache_disk_free()` | :3509-3517 | 纯读：`shutil.disk_usage(CONDCACHE_ROOT).free`（依赖模块常量 `CONDCACHE_ROOT`） |
| C3 | `cond_cache_effective_cap()` | :3520-3530 | 纯读组合：C1 + C2 + 常量 `CONDCACHE_SAFETY_PAD_B/CONDCACHE_MAX_TOTAL_B` |
| C4 | `_condcache_index_load()` | :3533-3545 | 纯读：`_CONDCACHE_INDEX_FILE` + 常量 `CONDCACHE_VERSION` |
| C5 | `_condcache_index_save(entries)` | :3548-3555 | 纯写：tmp + `os.replace` 原子写 `_CONDCACHE_INDEX_FILE`，常量 `CONDCACHE_VERSION` |
| C6 | `_condcache_sweep_locked(now)` | :3558-3604 | 锁内回收四腿：C4/C5 + C3 + 常量 `CONDCACHE_TTL_S/CONDCACHE_MAX_ENTRIES/CONDCACHE_MAX_TOTAL_B` |
| C7 | `cond_cache_lookup(fp)` | :3607-3631 | 锁 `_CONDCACHE_LOCK`；C4/C5 + 常量 `CONDCACHE_POISON_FP` |
| C8 | `cond_cache_scalars_lookup(fp)` | :3634-3653 | 锁 `_CONDCACHE_LOCK`；C4 |
| C9 | `cond_cache_store(fp, keys, nbytes, scalars=None, sm=None)` | :3656-3711 | 锁 `_CONDCACHE_LOCK`；C2/C4/C5/C6 + 常量 `CONDCACHE_SAFETY_PAD_B` |
| C10 | `_condcache_presweep_presubmit(paths)` | :3731-3740 | 纯函数（`os.path.isfile` + `os.remove` 点删，零外部依赖） |
| D3 | `_decl_roles_by_port()` | :6944-6955 | 读 `_DECL` 全局（`guard_entries[].role`） |
| D4 | `_decl_expose_names()` | :6984-6998 | 读 `_DECL` 全局（`status_exposure.expose`） |

> `_registry_weight_face`（:737-775，`global _REG_FACE`）与 `_registry_gate`（:829-872）**不在盘点 G-9 射程内**，本刀零触（属 registry 准入闸面）；仅因 `_weights_gate` 派发调 `_registry_gate` 而在 §② 记录接缝。`_registry_load_state`（:782-791）G-8 已收窄为薄转发，本刀零触。

### 1.2 调用点清单（全文 grep 现读，含测试册）

- **D1 `_decl_face`**：:5728、:5771（两处 `h_ports` 系 handler 行内调用）；测试册零命中（parity 仅注释提及）。
- **D2 `_declaration_refresh`**：:5454（`profile_refresh_middleware` 每 HTTP 面入口）、:8682（`start_runtime`）、:8907（`main`）；测试 `tests/selftest_termdom_rename.py:377,425,537,563` 直调 `cg._declaration_refresh()`。
- **P1 `_profile_apply`**：唯一调用点 :273（`_profile_refresh` 尾部）；测试册零命中。
- **P2 `_profile_events_write`**：:265（P3 degraded 归因）、:671/:685（W5 拒发行）、:866（`_registry_gate` 拒发行）、:4885（`_samecard_gate_note`）；测试册零命中。
- **P3 `_profile_refresh`**：:276（导入期首读）、:2319（`_aux_pick` 循环）、:4928（`_lane_worker` pickup）、:4991（`worker` 循环）、:5448（middleware）、:6282（`_door_patrol` 循环）；测试 `tests/selftest_bridgecid_gateface.py:80` 直调、`tests/selftest_p5gate_samecard.py:197,212,231` 保存/替换/复位、`tests/selftest_taskerr.py:180` 夹具替换、`tests/selftest_wsequiv_passthru.py:440` 夹具替换、`tests/selftest_te_sm_adapt_v2.py:453,464,479` 保存/替换/复位。
- **W1 `_weights_shape_ok`**：唯一调用点 :584（W2 内）；测试册零命中。
- **W2 `_weights_load`**：:663（W5）、:1371（`_meter_family_kinds`）；测试册零命中。
- **W4 `_weights_extract`**：9 处——:480（`_hot_register`）、:660（W5）、:768（`_registry_weight_face`）、:842（`_registry_gate`）、:1367（`_meter_family_kinds`）、:1692（`_gauges_footprint_for`）、:1732（`_weight_gauge_register`）、:1905（`_resident_observe`）、:1993（`_pre_submit_calibrate`）；测试册零命中（直接调用面为零，消费经各网关函数）。
- **W5 `_family_book_gate`**：唯一调用点 :733（W6 observe 拍）；测试册零命中。
- **W6 `_weights_gate`**：:1056（`_intake_submit`）、:5261（`h_prompt`）；测试册仅注释提及（`selftest_consume_legs.py:860`）。
- **S1 `_shape_gate`**：:1041（`_intake_submit`）、:5224（`h_prompt`）；测试册零命中（`selftest_registry_consume.py:640` 的 `r8_refs_shape_gate` 为 references 字段闸，**非** `_shape_gate`，命名撞车须区分）。
- **C4 `_condcache_index_load`**：:3564（C6）、:3619（C7）、:3647（C8）、:3682（C9）；测试 `selftest_termdom_rename.py:1501,1608` 直调 `cg._condcache_index_load()`。
- **C5 `_condcache_index_save`**：:3586、:3603（C6）、:3630（C7）、:3709（C9）；测试 `selftest_termdom_rename.py:1503,1610` 直调。
- **C6 `_condcache_sweep_locked`**：:3675、:3710（C9 内）；测试 `selftest_termdom_rename.py:1631` 直调 `cg._condcache_sweep_locked(...)`。
- **C7/C8/C9**：C7 :3914（`run_generic_tsplit` 分叉①）、C8 :3923、C9 :4139；测试直调面广——`selftest_condcache_lookup_poison.py:104`、`selftest_condcache_writeback.py:167-177`、`selftest_condcache_writeback_decouple.py:172-181`、`selftest_scalar_return.py:293-347`、`selftest_te_sm_adapt_v2.py:389-512`、`selftest_termdom_rename.py:1396-1687`（含 t14/t15 行为格与 t20/t26 cond 钉）。
- **C10 `_condcache_presweep_presubmit`**：:2606、:3994（两处生产调用；:2540/:2755/:3059 仅注释提及）；测试钉 t20（:2505）与 t26（:3326）函数体哈希在位。
- **C0/C1/C2/C3**：C0 :3903；C1 :3524（C3 内）；C2 :3527（C3）、:3672/:3676（C9）、:3912；C3 :3588（C6 内）。测试 monkeypatch 面广：`selftest_termdom_rename.py:1339-1573`（保存/替换/复位 `cond_cache_switch_face/cond_cache_cap_face/cond_cache_disk_free`）、`selftest_scalar_return.py:278-349`（monkeypatch `gw._CONDCACHE_INDEX_FILE`/`gw.cond_cache_disk_free`/`gw.CONDCACHE_*`）、`selftest_te_sm_adapt_v2.py:373-415,488-502`（同形 monkeypatch）、`selftest_condcache_writeback*.py` 桩 `cond_cache_switch_face/cond_cache_disk_free`。
- **D3 `_decl_roles_by_port`**：:5761（`h_ports` 系）、:7096（`h_status` 系）；:5748 仅注释提及。测试册零命中。
- **D4 `_decl_expose_names`**：唯一调用点 :7168；测试册零命中（parity 注释提及）。

### 1.3 依赖盘点（外移可行性关键面）

| 族 | 全局/常量所有权 | 耦合等级 | 外移代价 |
|---|---|---|---|
| `_DECL`（:103） | 网关运行期申报装载面；D2 写、D1/D3/D4 读 | **强耦合** | 新模块须注入 `_DECL` 读取 callable 或整体搬状态所有权（后者牵连 `_plugin_decl.load_declaration(hosts=_HOSTS, event_writer=...)` 双向依赖） |
| `_HOSTS`（:136） | `_profile_apply` 写、D2 读 | **强耦合** | 同上，`_declaration_refresh` 须同时注入 `hosts` 快照 |
| `_PROF/_URLS/_HOSTS/D_URL/T_URL/V_URL`（:134-145） | P1 写面 | **强耦合（写）** | P1 是网关路由/车道/宿主 URL 的唯一重绑点，搬走即把宿主状态所有权外移，`_HOSTS` 消费点散布全文件（`worker` :4992 等） |
| `_PROF_CACHE/_REJECT_STAMP/_DEGRADE_STAMP`（:170-176） | P3 守卫缓存 + print-once 族 | **强耦合** | 三槽缓存 + 印章家族所有权；`_profile_refresh` 还读 `_load_profile_full`（:88 `from profile import load_full`）并写 P2 账 |
| `_WEIGHTS_CACHE/_WEIGHTS_REJECT_STAMP/_WEIGHTS_ABSENT_STAMP/_WEIGHTS_OBSERVE_STAMP`（:531-534） | W2/W5 守卫缓存 + print-once 族 | **强耦合** | 族册读腿守卫缓存与 W5 拒发印章所有权 |
| `_CONDCACHE_INDEX_FILE/_CONDCACHE_LOCK/CONDCACHE_*`（:3385-3407，关键锚点已核：`CONDCACHE_ROOT` :3392、`_CONDCACHE_INDEX_FILE` :3394、`_CONDCACHE_LOCK` :3395、`_CONDCACHE_SWITCH_*` :3397-3398、`_CONDCACHE_CAP_*` :3399-3400，区间内其余为同族常量/注释） | 缓存面路径/锁/常量 | **强耦合（锁+路径）** | `_CONDCACHE_LOCK` 三锁零共锁律；测试 monkeypatch `gw._CONDCACHE_INDEX_FILE` 与 `gw.CONDCACHE_*` 常量（见 §1.2）——搬走即破测试夹具面 |
| `CACHE_DIR`（:303） | `_internal_artifact_name` 读 | 弱耦合 | 可随 W3 注入或新模块参数化 |
| `_MODEL_SUFFIXES`（:447） | W4 读 | 弱耦合 | 可随 W4 一并外移（新模块内同值定义并钉死，禁止二次定义漂移——G-8 `content_hashes` 先例） |
| `env.WEIGHTS_PATH` / `env.PROFILE_PATH` / `env.work_dir()` | W2/P3/P2 读 | 模块级单源 | 新模块可直 `import env`（G-8 新模块直 `import registry_face` 先例） |

## ② 逐 def 处置裁定

### 2.1 可外移（纯函数叶，G-8 纯叶形制）

| def | 处置 | 理由 |
|---|---|---|
| S1 `_shape_gate`（:1096-1123） | **外移** → `shape_gate(graph)` | 零外部依赖、零全局、零模块常量；仅 graph dict 遍历。唯一两调用点（:1041/:5224）经薄转发零改动 |
| W4 `_weights_extract`（:611-630） | **外移** → `weights_extract(graph)` | 仅依赖 `_MODEL_SUFFIXES`（随外移）与 W3；9 处调用点经薄转发零改动 |
| W1 `_weights_shape_ok`（:537-558） | **外移** → `weights_shape_ok(doc)` | 纯函数；唯一调用点 W2（:584）——W2 留原地时须调薄转发或新模块函数（见 §2.3 接缝） |
| W3 `_internal_artifact_name`（:599-608） | **外移** → `internal_artifact_name(v)` | 仅依赖 `CACHE_DIR`：外移时 `CACHE_DIR` 须参数注入（`internal_artifact_name(v, cache_dir)`）或由转发层传入；新模块内禁二次定义 `CACHE_DIR`（防与 `env.work_dir()` 派生分叉） |

### 2.2 留原地（全局状态所有权锁定，禁止外移）

| def | 处置 | 理由 |
|---|---|---|
| D2 `_declaration_refresh`（:126-132） | **留原地** | 写 `_DECL` 全局；调 `load_declaration(hosts=_HOSTS, event_writer=_profile_events_write)` 依赖宿主面与 P2 账写手。调用点含 middleware（每 HTTP 面）与两启动入口；`_DECL` 所有权外移须连带 `_HOSTS` 读面与装载器 event_writer 注入，收益不足以抵全局重绑风险 |
| D1 `_decl_face`（:117-123） | **留原地** | 读 `_DECL` 全局 + `_DECL_FACE_DEFAULTS` 常量；调用点仅两 handler。仅凭薄转发外移只换一层调用，不解耦全局读 |
| D3 `_decl_roles_by_port`（:6944-6955） | **留原地** | 读 `_DECL` 全局；两 handler 调用点。形制同 D1 |
| D4 `_decl_expose_names`（:6984-6998） | **留原地** | 读 `_DECL` 全局；唯一调用点 :7168 |
| P1 `_profile_apply`（:179-187） | **留原地** | 写面 `global _PROF/_URLS/_HOSTS/D_URL/T_URL/V_URL`——宿主 URL/车道状态所有权，消费面散布全文件 |
| P2 `_profile_events_write`（:199-214） | **留原地** | 锁 `_PROFILE_EVENTS` + `env.work_dir()` 账写手；被 P3/W5/`_registry_gate`/`_samecard_gate_note` 共用。外移即账写手所有权外移，锁须随迁且 `load_declaration(event_writer=...)` 注入点须重接 |
| P3 `_profile_refresh`（:217-273） | **留原地** | 守卫缓存三槽 + print-once 印章族 + `_load_profile_full` + `_profile_apply` + P2；导入期 :276 首读 + middleware/巡逻/车道五处热读。搬走即把宿主档案热读机制整体外移 |
| W2 `_weights_load`（:561-596） | **留原地** | `global _WEIGHTS_CACHE/_WEIGHTS_REJECT_STAMP` 守卫缓存 + `env.WEIGHTS_PATH`；两调用点（W5、计量面） |
| W5 `_family_book_gate`（:633-694） | **留原地** | `global _WEIGHTS_ABSENT_STAMP/_WEIGHTS_OBSERVE_STAMP` 印章族 + P2 账写手；W6 唯一调用点 |
| W6 `_weights_gate`（:716-734） | **留原地** | 准入闸派发位：调 `_split_switch_face()`（:7260，网关运行期开关）与 `_registry_gate()`（registry 准入闸面）；两提交路挂点（:1056/:5261）禁动。G-9 不动派发语义 |
| C0 `cond_cache_switch_face`（:3410-3456） | **留原地** | `global _CONDCACHE_SWITCH_CACHE/_CONDCACHE_SWITCH_STAMP` 守卫缓存；测试 monkeypatch 面广 |
| C1 `cond_cache_cap_face`（:3459-3506） | **留原地** | `global _CONDCACHE_CAP_CACHE/_CONDCACHE_CAP_STAMP` 守卫缓存；测试 monkeypatch 面广 |
| C2 `cond_cache_disk_free`（:3509-3517） | **留原地（本刀禁止转发，写域外）** | 纯读但依赖模块常量 `CONDCACHE_ROOT`；测试 monkeypatch `gw.cond_cache_disk_free`（:278/:373/:488 等）——转发不在 §7.1 写域内，施工席不得自行把实现外移后留转发（§7.4 出界条件补禁） |
| C3 `cond_cache_effective_cap`（:3520-3530） | **留原地** | 组合 C1+C2+常量；测试钉 `selftest_termdom_rename.py` G-D6/G-L6 钉其函数体哈希 |
| C4 `_condcache_index_load`（:3533-3545） | **留原地（本刀禁止转发，写域外）** | 读 `_CONDCACHE_INDEX_FILE` + `CONDCACHE_VERSION`；测试直调 `cg._condcache_index_load()` 与 monkeypatch `cg._CONDCACHE_INDEX_FILE`——转发不在 §7.1 写域内，施工席不得自行把实现外移后留转发（§7.4 出界条件补禁） |
| C5 `_condcache_index_save`（:3548-3555） | **留原地（本刀禁止转发，写域外）** | 同 C4；测试直调 |
| C6 `_condcache_sweep_locked`（:3558-3604） | **留原地** | 锁内回收四腿：C4/C5/C3 + 常量族；测试直调 `cg._condcache_sweep_locked` + monkeypatch `cg.CONDCACHE_*` 常量 |
| C7 `cond_cache_lookup`（:3607-3631） | **留原地** | 锁 `_CONDCACHE_LOCK` + `CONDCACHE_POISON_FP` 名单门；测试直调/monkeypatch 面最广（poison/writeback/scalar/te_sm 册） |
| C8 `cond_cache_scalars_lookup`（:3634-3653） | **留原地** | 锁 `_CONDCACHE_LOCK` + C4；测试直调 `gw.cond_cache_scalars_lookup` |
| C9 `cond_cache_store`（:3656-3711） | **留原地** | 锁 `_CONDCACHE_LOCK` + C2/C4/C5/C6；测试 monkeypatch `gw.cond_cache_store` + `gw._CONDCACHE_INDEX_FILE` + `gw.CONDCACHE_*` |
| C10 `_condcache_presweep_presubmit`（:3731-3740） | **留原地** | 纯函数（`os.path.isfile` + `os.remove` 点删），但函数体被 termdom t20（:2505）与 t26（:3326）钉表哈希恒等钉住（`_body`/`_body3` 形制），且 §7.1 写域未授权转发——外移只会换一层调用、函数体哈希随转发层改写而漂移，收益为零、钉面即破。调用点 :2606、:3994 零改动 |

### 2.3 转发与接缝（外移四枚的网关侧形制）

`split_gateway.py` 保留四枚同名薄转发（G-8 §3.3 先例），调用点零改动。import 形制**统一为 G-8 别名 import**（实测 `import registry_status as _registry_status` :102 + 转发调 `_registry_status.xxx`），禁止裸 `import shape_gate` / `import weights` 与 `shape_gate_module` / `weights_module` 伪名（照写即 `NameError`）：

```python
import shape_gate as _shape_gate_mod  # noqa: E402
import weights as _weights_mod        # noqa: E402


def _shape_gate(graph):
    return _shape_gate_mod.shape_gate(graph)

def _weights_extract(graph):
    return _weights_mod.weights_extract(graph)

def _weights_shape_ok(doc):
    return _weights_mod.weights_shape_ok(doc)

def _internal_artifact_name(v):
    return _weights_mod.internal_artifact_name(v, CACHE_DIR)
```

- W2（留原地，:584）调 `_weights_shape_ok` 时走薄转发（与现行调用行零改动）；W4 内调 W3 时新模块内直调本模块 `internal_artifact_name`。
- **禁止**在转发层预取任何状态：四枚外移函数均为无状态纯函数，转发层只做参数透传，零全局读。
- `_MODEL_SUFFIXES`：随 W4 外移至新模块内同值定义（`MODEL_SUFFIXES`），`split_gateway.py` 侧删定义、保留薄转发；grep 闭集明定 **(a) 代码体零命中、docstring/注释字面豁免**：新模块 `weights.py` 的**可执行代码体**（def 签名与函数体语句）内 `grep _MODEL_SUFFIXES` 零命中（防二次定义漂移，G-8 `grep _CONTENT_SYNC_WORKFLOW_FIELDS` 先例）；`_weights_extract` docstring 中 :613/:615 两处字面 `_MODEL_SUFFIXES` / `_MODEL_KIND` 随逐字搬运保留（docstring 非代码体，不构成定义）。**禁止采 (b) 改写 docstring 字面**——改写即破逐字搬运律。`_MODEL_KIND`（:450-453）**未被任何目标 def 使用**（仅头注引用，`_weights_extract` 宽口径只用 `_MODEL_SUFFIXES`，窄口径 kind 归因未入代码体），本刀零触、留原地；其在 `weights.py` docstring 中的字面提及属 (a) 豁免范围，代码体零引用。
- `CACHE_DIR`：所有权留 `split_gateway.py`（:303 `env.work_dir()` 派生），新模块 `internal_artifact_name` 以 `cache_dir` 形参接收，转发层裸传 `CACHE_DIR`。

### 2.4 处置汇总

- **外移 4 枚**：`_shape_gate`、`_weights_extract`、`_weights_shape_ok`、`_internal_artifact_name`（+ `_MODEL_SUFFIXES` 常量随迁）。
- **留原地 21 枚**：D1/D2/D3/D4、P1/P2/P3、W2/W5/W6、C0-C10（共 4+3+3+11=21）。目标 def 实为 **25 枚**（4 外移 + 21 留原地）。
- **转发 4 枚**：与外移四枚同名，位于原 def 位置附近（不删 def）。
- **本刀不含**：`_registry_weight_face`/`_registry_gate`（registry 准入闸面）、`cond_cache_switch_face` 等开关/容量读腿的任何行为变更、`split_rules.py` 判定面归一（见 §⑤）。

## ③ 新模块命名建议

**建议：拆两件——`plugins/comfy_split/shape_gate.py`（1 函数）+ `plugins/comfy_split/weights.py`（3 函数 + 1 常量）。不建 `decl_weights.py` 一件，不建 `condcache.py`。**

依据：

1. **耦合方向**：`shape_gate` 零依赖、与权重面无共享常量/无调用关系；`weights.py` 三函数中仅 `_weights_extract` 依赖 `_MODEL_SUFFIXES`、`_internal_artifact_name` 依赖 `CACHE_DIR` 注入接缝，`_weights_shape_ok` 两者皆不依赖（纯形状判定）——三者共享「权重提取/形状判定」职责族但依赖面不完全重合，合一件 `decl_weights.py` 会把零耦合的 shape 判定与权重提取焊死，且名字「decl」与本刀留原地的 `_decl_*` 混淆（误导读者以为声明面已外移）。
2. **G-8 先例一致性**：G-8 一刀一模块（`registry_status.py` 承载同族六函数）。本刀按职责族分两件，与 G-8「同族一模块」形制一致；`weights.py` 命名沿 `registry_status.py` 去前缀惯例（模块名已承载语义）。
3. **不建 `condcache.py` / `decl.py` / `profile.py`**：C0-C10 与 D1-D4/P1-P3 留原地（§2.2），新建空模块只会引入假象。待未来票（如 `condcache` 锁/路径所有权迁出另票）再建。
4. **import 闭集**：`shape_gate.py` 仅 stdlib（零 import）；`weights.py` 仅 `os`（`_internal_artifact_name` 的 `os.path`）+ 局部无。**禁止 import `split_gateway` / `env` / `plugin_declaration` / `registry_face`**（防循环导入，G-8 §3.1 先例；`CACHE_DIR` 经形参注入而非 `env.work_dir()` 直读）。
5. **P2 import 闭包**：新模块名须自动入 `SIBLING_LEAVES`（parity `PINNED` 派生，`tests/selftest_comfy_split_parity.py:1031`），无需手工改白名单。

### 拟名清单（去前缀，禁止双命名并存）

| 新模块函数 | 来源 def | 备注 |
|---|---|---|
| `shape_gate(graph)` | `_shape_gate` | 签名/返回 `(400, body)` 拒形逐字零变 |
| `weights_extract(graph)` | `_weights_extract` | 内部改调本模块 `internal_artifact_name` |
| `weights_shape_ok(doc)` | `_weights_shape_ok` | 纯函数逐字搬运 |
| `internal_artifact_name(v, cache_dir)` | `_internal_artifact_name` | **唯一签名变更**：新增 `cache_dir` 形参（G-8 `content_hashes` 参数化先例）；转发层裸传 `CACHE_DIR` |
| `MODEL_SUFFIXES` | `_MODEL_SUFFIXES`（:447） | 同值元组 `(".safetensors", ".ckpt", ".pt", ".pth", ".gguf")`，新模块内定义并钉死 |

> 主理人裁定点：本件拟名待主理人确认（G-8 §⑤-2 先例）；若主理人改名，施工票须同步改拟名清单，禁止两种命名并存于同一提交。

## ④ 强耦合处置（惰性 callable 注入点清单）

本刀外移四枚均为无状态纯函数，**无全局注入需求**。但须事先写死两条防线，避免施工席以「顺手」把留原地 def 的强耦合腿带走：

1. **`_DECL` / `_HOSTS` / `_PROF*` / `_WEIGHTS*` / `_CONDCACHE_*` 全局所有权全部留 `split_gateway.py`**。新模块内 `grep -E '_DECL|_HOSTS|_PROF|_WEIGHTS|_CONDCACHE|_REG_FACE'` 必须零命中（除 `weights.py` 内 `MODEL_SUFFIXES` 与形参 `cache_dir` 外）；`_MODEL_KIND` 与 `_MODEL_SUFFIXES` 字面仅豁免 `weights.py` 内 `_weights_extract` docstring 两处（:613/:615 逐字搬运，§2.3 (a) 口径），代码体零命中。
2. **禁止预取形制**：若未来票要外移 D/W/C 族，须按 G-8 `load_state(state, why, weight_face_fn)` 先例——在调用方以惰性 callable 注入（`lambda: ...`），新模块在原体调用序之后才取数；**禁止调用方预取 `fwhy`/`_DECL` 快照再传值**（预取会提前触发 print-once 印章与账写手副作用，破坏惰性语义）。本刀无此注入点，施工席不得自行新增。
3. **验收断言（本刀适用）**：转发层四枚在 `state`/全局未就位时行为与原体一致（纯函数无状态，无需计数桩）；`internal_artifact_name` 须以 `cache_dir` 参数对拍——施工席自证：`weights.internal_artifact_name("x.safetensors", CACHE_DIR)` 与原 `_internal_artifact_name` 在 `CACHE_DIR` 下的 facade_/缓存根排除结果一致；QA 复审须以此断言验收。
4. **若施工席发现某留原地 def 须读模块全局而无法纯函数化**（如 W2 的 `_WEIGHTS_CACHE`），立即停手上报，**不得**自行把该 def 塞入新模块或改签名——属出界信号（§⑥）。

## ⑤ `_shape_gate` 归一裁定（搬运 vs 判定逻辑变更分界）

**裁定：本刀只搬运 `_shape_gate`（纯函数叶），不做与 `split_rules.py` 的「归一」。归一口径在现读事实下无对象，须另票改判定语义。**

现读核实：

- `_shape_gate`（:1096-1123）＝提交受理前置的 `class_type` 在场检查（缺位/非字符串/空字符串 → 400 `shape_error`/`missing_class_type`，只回节点键名）。调用点 :1041（`_intake_submit`）、:5224（`h_prompt`），均在 `split_rules.classify` 与 `_weights_gate` **之前**。
- `split_rules.classify`（`split_rules.py:1442-1457`）＝判定态：`find_samplers`（执行采样器在场）+ `descendants`（切点有下游）→ `"split"` / `"passthrough"`。**不检查 `class_type` 在场**；其内部 `find_samplers` 用 `node.get("class_type", "")`（缺位取空串 → 不命中采样器 → 自然落 `passthrough`），与 `_shape_gate` 的「缺位即拒发」是**两个正交判定**（一个是受理形状门、一个是结构拆分判定）。
- `split_rules.py` 全文 `grep shape_gate|missing_class_type|shape_error` 零命中——**无同名/同义判定面可归一**。`_shape_gate` 的拒形（400/shape_error）与 `split_rules` 的 `ShapeHardFail`（:284，`shape_cross_leg`/`wiring_defect` 执行面硬拒发）也不是同一层（前者受理前置，后者执行面切点载荷校验）。
- 盘点 G-9 行「`_shape_gate` 与 `split_rules.py` 判定面归一」未给出归一内容（哪个函数吸收哪个、拒形是否合并）；现读证实不存在可逐字搬运的合并点——任何「归一」都须新增/删除判定臂，属**判定逻辑变更**，超出搬运刀射程。

**分界写死**：

- 搬运（本刀）：`_shape_gate` 函数体逐字剪切至 `shape_gate.py`，签名 `shape_gate(graph)`、返回 `(400, {"error": {"message": ..., "type": "shape_error", "code": "missing_class_type"}, "nodes": missing})` 逐字零变；两调用点经薄转发零改动；**不改拒形、不改节点枚举序、不增删判定臂**。
- 判定逻辑变更（另票）：把 `class_type` 在场检查并入 `split_rules.classify` 或 `ShapeHardFail` 链、合并 400 拒形与 `passthrough` 兜底语义、改节点枚举/消息字面——**一律不在 G-9**，须单独设计件 + 施工票 + 独立验收，且须先裁定受理前置门与判定态的责任分界（本设计不预判）。
- 出界条件：施工后 `split_rules.py` 任何一行改动、`shape_gate` 拒形字段缺位/值漂移、两调用点拒发行为变化 → 立即停手回滚（§⑥）。

## ⑥ parity 钉值滚更口径

### 6.1 HEAD 锚点

- 现读 HEAD：`5607d82c626e8398970a92a4475401ba5a47ab49`（G-8 单提交）。`split_gateway.py` 钉现值：`caf637612751c3bba88e5760db6c0a2150d4eb8c`（`tests/selftest_comfy_split_parity.py:949`，注释链尾 :942-948，raw 态 `7eae054d12822fee98d74a3593bbe26bd3ceeabb` 随注）。施工席须**先现读 HEAD 钉值再滚更**，禁止照抄本设计件中间态值。

### 6.2 旧钉值现算方法（`split_gateway.py`）

沿 G-8 先例：载荷后现值现算，钉值取 **CRLF→LF 归一态** `git hash-object` 口径（raw 态随注并收，双态并收先例）；`p1_blob_pins` 接受 raw 或 norm 命中其一。施工席改码后以 `git hash-object plugins/comfy_split/split_gateway.py`（归一态）现算新钉，注释链尾追加 `rev-STRUCT-SPLIT-GW-G9` 随修行（注明：四枚薄转发 + `import shape_gate` / `import weights` + `_MODEL_SUFFIXES` 删定义，行为零变）。

### 6.3 新模块入 P0 的钉值现算方法

- 新建 `shape_gate.py` 与 `weights.py` 各入 `PINNED` 一枚，blade 标 `M-E`（G-8 `registry_status.py` 先例 :956）；P0 应到集随之 **19 → 21 枚**（`STAGE` 计数注释 :1019-1030 须随登 `+rev-STRUCT-SPLIT-GW-G9 新目两枚`）。
- 钉值：新模块落盘后 `git hash-object` 现算（raw/norm 双态现算一致，LF 工作面）；注释链注明 import 闭包（`shape_gate.py` 零 import；`weights.py` 仅 `os`）与「禁 import split_gateway 防循环」。
- `SIBLING_LEAVES` 由 `PINNED` 派生（:1031），新模块名自动入白名单，**禁止手工改白名单**。

### 6.4 termdom 函数体钉（`selftest_termdom_rename.py`）——本刀的钉滚更陷阱

cond 族 **10 枚**函数体哈希恒等钉实际分布于 **两处**（现读订正：t16（:1691）钉表 :1721 仅钉 `_ab_bridge_paths` 与 `_run_h3_three_leg`，t24（:3128）与 t27（:3792）均为行为格，无 cond 钉；钉表归属以现读为准）：

- **t20（:2505，`_body` 形制，钉表 :2530）**：`cond_cache_lookup` :29021db9、`cond_cache_store` :9b2eaf93、`_condcache_index_load` :c30224d8、`_condcache_index_save` :c2631eae、`_condcache_sweep_locked` :75fa9beb、`cond_cache_switch_face` :634395cb、`cond_cache_cap_face` :aca1d512、`cond_cache_disk_free` :d145144a、`cond_cache_effective_cap` :d78c5708、`_condcache_presweep_presubmit` :2ed61b6b（同表另含 `_ab_bridge_paths`、`_run_h3_three_leg`、`run_generic_tsplit` 与 `split_rules` 侧钉，合计 15 枚，`_body` 终止形制含注释行）。
- **t26（:3326，`_body3` 形制，钉表 :3354）**：同一 10 枚 cond 族函数体以 `_body3` 顶格终止形制再钉（G-D6 零触碰点名钉，另含 reflatent 族与 `_ab_*` 钉）。

**本刀 C0-C10 全部留原地、函数体逐字零改 → termdom t20 与 t26 两处钉应零滚更。** 若施工席发现任一钉红，说明留原地函数体被误触（薄转发误替换/行邻域误剪）——**立即停手回滚，不得滚更钉值掩盖**。这是本刀的强约束：condcache 面零触是验收第一判据。

`selftest_registry_consume.py:640` 的 `r8_refs_shape_gate`（references 字段闸）与本刀无关，零触；`selftest_termdom_rename.py` 的 `cg._declaration_refresh()` 直调（:377/425/537/563）须仍成立（D2 留原地）。

### 6.5 守卫册全跑口径

- `selftest_comfy_split_parity.py` 全量绿（`split_gateway.py` 钉已现算滚更；`shape_gate.py`/`weights.py` 已入 P0 应到集钉 `M-E`；P2 import 闭包零越界）。
- `selftest_termdom_rename.py` 全量绿（**零钉滚更预期**；t14/t15 condcache 行为格与 t20/t26 cond 钉全绿）。
- `selftest_registry_consume.py` 全量绿（`_registry_gate`/`_weights_gate` 链零触）。
- 回归册抽跑：`selftest_condcache_lookup_poison.py`、`selftest_condcache_writeback.py`、`selftest_condcache_writeback_decouple.py`、`selftest_scalar_return.py`、`selftest_te_sm_adapt_v2.py`、`selftest_bridgecid_gateface.py`（`_profile_refresh` 直调）、`selftest_p5gate_samecard.py`（`_profile_refresh` 替换面）全量绿。
- 真机探活：8080 单杀重启后，`h_prompt` 提交伪图（缺 `class_type` 节点）返回 400 `missing_class_type` 与拆分前同配置基线逐字段对拍；`split_switch` 开态分段探活确认 `_weights_gate`/`_registry_gate` 准入拒发面未变；`GET /comfy/ports`、`GET /comfy/status` 的 `role`/`expose` 面逐字段对拍（D3/D4 留原地预期零漂移）。

## ⑦ 写域闭集、禁止触碰面、施工顺序、QA 验收要点、出界条件

### 7.1 写域闭集（租约段，越界即停）

| 路径 | 权限 |
|---|---|
| `plugins/comfy_split/shape_gate.py`（新建） | 唯一新建件一：承载 `shape_gate(graph)` 实现 |
| `plugins/comfy_split/weights.py`（新建） | 唯一新建件二：承载 `weights_extract` / `weights_shape_ok` / `internal_artifact_name` + `MODEL_SUFFIXES` 常量 |
| `plugins/comfy_split/split_gateway.py` | 仅限：新增别名 import `import shape_gate as _shape_gate_mod`、`import weights as _weights_mod` 两行（紧邻 :102 `registry_status` 别名 import）；将 `_shape_gate`/`_weights_extract`/`_weights_shape_ok`/`_internal_artifact_name` 四 def 函数体逐一替换为同名薄转发（def 名、行邻域、签名零变，转发体调别名模块，**保留原 def 的 docstring**——对齐 G-8 实绩 `5607d82` 的转发形制）；删除 `_MODEL_SUFFIXES` 定义（:447），**其头注 :444-446 随定义一并删除**（保留头注会悬空注释；`_MODEL_KIND` 头注 :449-453 保留）。**禁止改动**：D1-D4、P1-P3、W2/W5/W6、C0-C10、常量区 `_DECL_FACE_DEFAULTS`/`_MODEL_KIND`/`CACHE_DIR`/`CONDCACHE_*`、路由注册、import 头部其他行 |
| `tests/selftest_comfy_split_parity.py` | 仅限：`split_gateway.py` 钉现算滚更（含 CRLF→LF 归一态现算、raw 态随注并收）；新增 `shape_gate.py`/`weights.py` 入 P0 应到集钉 `M-E`；`STAGE` 计数注释随登。禁止改判定结构、禁止加格/弱化 |
| `tests/selftest_termdom_rename.py` | **零改动预期**：C0-C10 留原地函数体逐字零改，t20（:2505）与 t26（:3326）两处 cond 钉零滚更；若施工发现需改此册，立即停手上报（属出界信号） |

明确不可写：`docs/`、`.archive/`、`plugins/comfy_split/split_rules.py`、`registry_face.py`、`registry_status.py`、`profile.py`、`plugin_declaration.py`、`env.py`、其余全部 `tests/` 册、配置、启动脚本、`.collab/` 未授权子域、`audits/`。施工席落工作树改动＋回流件（落点 `.collab/returns/engineer/`），单提交入链由主理人裁定后执行，**施工席不自行提交 git**（独立票＋独立验收，不得与入链票合并）。

### 7.2 施工顺序

1. 先现读 HEAD 钉值（`split_gateway.py` `caf63761…`）与 termdom t20/t26 两处 cond 钉基线，落施工前基线读数于回流件。
2. 新建 `shape_gate.py`（`shape_gate` 逐字搬运）→ 新建 `weights.py`（三函数 + `MODEL_SUFFIXES`，`internal_artifact_name` 增 `cache_dir` 形参）。
3. `split_gateway.py`：四 def 换薄转发（保留原 docstring）+ 删 `_MODEL_SUFFIXES` 定义及其头注 :444-446 + 两行别名 import（紧邻 :102，形制 `import shape_gate as _shape_gate_mod` / `import weights as _weights_mod`）。
4. parity 钉滚更（`split_gateway.py` 新钉 + 两新模块入 P0）；termdom 零改动。
5. 全量守卫册 + 回归册抽跑（§6.5）；grep 自证（§7.3）；真机探活（§6.5）。
6. 落回流件，停手等主理人裁定入链。

### 7.3 QA 验收要点

1. **grep 闭集自证**：全仓 `grep _shape_gate\|_weights_extract\|_weights_shape_ok\|_internal_artifact_name` 命中集 = 本设计 §1.2 清单（薄转发 def + 调用点 + W2:584），无新增调用点；新模块内 `grep split_gateway\|_DECL\|_HOSTS\|_PROF\|_WEIGHTS\|_CONDCACHE\|_REG_FACE\|env\|plugin_declaration\|registry_face` 零命中；`_MODEL_SUFFIXES` / `_MODEL_KIND` 字面仅豁免 `weights.py` 内 `_weights_extract` docstring 两处（§2.3 (a) 口径），新模块**代码体**内两字面零命中（防二次定义漂移）；`split_gateway.py` 内 `grep _MODEL_SUFFIXES` 零命中（定义与头注 :444-446 已删）；四枚薄转发均保留原 docstring。
2. **行为对拍**：`shape_gate` 拒形（400/message/type/code/nodes 序）与原体逐字一致；`weights_extract` 9 处调用面提取结果一致（抽测含 `.gguf` 宽口径与 facade_/CACHE_DIR 排除）；`internal_artifact_name` 以 `CACHE_DIR` 注入对拍。
3. **condcache 零触**：termdom t20（:2505）与 t26（:3326）两处 cond 钉零滚更、t14/t15 全绿；`_CONDCACHE_INDEX_FILE`/`CONDCACHE_*` monkeypatch 面（scalar/te_sm/poison 册）全绿。
4. **声明/档案零触**：`_profile_refresh`/`_declaration_refresh` 直调与替换面（bridgecid/p5gate/taskerr/wsequiv/te_sm_v2 册）全绿；`h_ports`/`h_status` role/expose 面对拍零漂移。
5. **parity 全绿**：P0 应到集 21 枚、P1 钉全命中（raw 或 norm）、P2 import 闭包零越界、P3c body import + P3d argparse `-h` 零红。
6. **真机探活**（§6.5）逐字段对拍。

### 7.4 出界条件（写死：任一命中立即停手回滚，不自行修补、不扩大范围）

1. 任一守卫册出现非钉滚更可解释的红（尤其 termdom 任一 cond 钉红——本刀预期零滚更）；
2. `selftest_termdom_rename.py` 需改动；
3. `split_rules.py` 任何一行改动，或 `shape_gate` 拒形字段缺位/值漂移/节点枚举序变化；
4. `_weights_gate`/`_registry_gate`/`_weights_load`/`_family_book_gate` 任何一行改动，或准入拒发回包变化；
5. D1-D4/P1-P3/C0-C10 任何一行改动，或 `_DECL`/`_PROF*`/`_WEIGHTS*`/`_CONDCACHE_*` 全局所有权被外移；
5b. C2 `cond_cache_disk_free` / C4 `_condcache_index_load` / C5 `_condcache_index_save` 被改为薄转发或其实现被外移（本刀禁止转发，§2.2）；
6. 新模块 import `split_gateway`/`env`/`plugin_declaration`/`registry_face`/`profile`，或 `grep` 闭集出现未登记调用点；
7. `internal_artifact_name` 对拍失败（`cache_dir` 注入后排除结果与原体不一致）；
8. 8080 重启后 400 `missing_class_type` 探活 5xx 或拒形变化、分段探活准入面变化；
9. 施工席发现留原地 def 须读模块全局而无法纯函数化（§④-4）——立即停手上报，不得自行改签名或塞入新模块。

### 7.5 明确不在本刀

- `_shape_gate` 与 `split_rules.py` 判定面归一（§⑤：判定逻辑变更，另票）；
- `_registry_weight_face` / `_registry_gate` / `_registry_load_state` / `registry_status.py`（G-8 闭环面，零触）；
- `_decl_*` / `_profile_*` / `_weights_load` / `_family_book_gate` / `_weights_gate` / `cond_cache_*` / `_condcache_*` 的任何外移（留原地，§2.2）；
- `reflatent_*` / `ditout_*` 缓存族（同形制但非盘点 G-9 射程）；
- G-10 import 归一（包标记 / 相对 import / `sys.path` 收敛）——本刀新模块沿扁平 import 形制；
- handler 搬运（`h_prompt`/`h_ports`/`h_status` 等路由薄层全部留原地）；
- 任何行为变更：`shape_gate` 拒形、`weights_extract` 提取口径、`weights_shape_ok` 形状拒因字面、`internal_artifact_name` 排除律——逐字搬运零重排。

---

## 订正记录（2026-12-31，闭合 QA 盲审 FAIL-带必改 5 条 + 观察项 5 条）

审计件：`.collab/audits/QA-G-9-SPLIT-DESIGN-20261231.md`（`G9-DESIGN-QA: FAIL-带必改`）。本轮原地订正设计件本体，未新建 v2 文件。逐条去向：

- **必改 1（§2.3 转发伪码 vs §7.2 别名形制矛盾）**：已闭合。§2.3 伪码与 §7.2 施工顺序统一为 G-8 别名 import——`import shape_gate as _shape_gate_mod` / `import weights as _weights_mod`，转发调 `_shape_gate_mod.shape_gate(...)` / `_weights_mod.weights_extract(...)` 等，照写不再 `NameError`；明禁裸 import 与 `shape_gate_module`/`weights_module` 伪名。
- **必改 2（§6.4 termdom 钉表归属错位）**：已闭合。现读订正：cond 族 10 枚钉实际在 t20（:2505，钉表 :2530，`_body` 形制）与 t26（:3326，钉表 :3354，`_body3` 形制）两处；t16（:1691）钉表 :1721 仅钉 `_ab_bridge_paths`/`_run_h3_three_leg`，t24/t27 无 cond 钉。§6.4 枚数、函数名、行号、形制全部订正；§6.5/§7.1/§7.2/§7.3 引用同步改 t20/t26。
- **必改 3（C10 漏裁定）**：已闭合。§2.2 补 C10 留原地裁定行（t20/t26 钉体在位 + §7.1 写域未授权）；§2.4 计数订正为留原地 21 枚（C0-C10 共 11 枚，目标 def 实为 25 枚）；§1.2 补 C10 调用点 :2606、:3994（:2540/:2755/:3059 仅注释提及）。
- **必改 4（grep 闭集 vs 逐字搬运矛盾）**：已闭合。§2.3、§④-1、§7.3-1 三处统一明定 **(a) 代码体零命中、docstring/注释字面豁免**：`_weights_extract` docstring :613/:615 两处 `_MODEL_SUFFIXES`/`_MODEL_KIND` 字面随逐字搬运保留；新模块代码体零命中；明禁 (b) 改写 docstring 字面（破逐字搬运律）。
- **必改 5（C2/C4/C5「可选」转发口子）**：已闭合。§2.2 三行收口为「本刀禁止转发（留原地，写域外）」；§7.4 出界条件补 5b 条禁 C2/C4/C5 转发或实现外移。
- **O-1（薄转发 docstring）**：已闭合。§7.1 补明四枚薄转发保留原 docstring（对齐 G-8 实绩 `5607d82` 转发形制）；§7.3-1 验收要点同步。
- **O-2（`_CONDCACHE_*` 区间）**：已闭合。§1.3 如实标注已核锚点范围：`CONDCACHE_ROOT` :3392、`_CONDCACHE_INDEX_FILE` :3394、`_CONDCACHE_LOCK` :3395、`_CONDCACHE_SWITCH_*` :3397-3398、`_CONDCACHE_CAP_*` :3399-3400，区间内其余为同族常量/注释。
- **O-3（W6 `_split_switch_face` 锚点）**：已核。现读确认 `def _split_switch_face()` 在 :7260（§2.2 W6 行锚点准确），派发语义 :730 吻合。
- **O-4（`_MODEL_SUFFIXES` 头注去留）**：已闭合。§7.1 写死：删定义 :447 时头注 :444-446 随定义一并删除（保留会悬空注释）；`_MODEL_KIND` 头注 :449-453 保留。
- **O-5（§3 依据 1 表述收窄）**：已闭合。§3 依据 1 改为「仅 `_weights_extract` 依赖 `_MODEL_SUFFIXES`、`_internal_artifact_name` 依赖 `CACHE_DIR` 注入接缝，`_weights_shape_ok` 两者皆不依赖」；模块划分结论不变。

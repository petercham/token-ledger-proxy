# QA 验收签：TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1（刀 A/B/D/F）

- 验收席：QA 席 `injector-removal-qa`（新鲜实例，未参与本票实现）
- 回流件：`.collab/returns/engineer/RTN-TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1-v1.md`
- 判据权威源：票面 §③；验收范围调整依据：链条总设计 `.collab/architect/设计-三刀任务链-20261224.md` §2.4（刀 C 裁定 (c) 拆出另票 `TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`）
- 验收当拍：2026-12-24；工作区 HEAD `025f4ce`（与 ANCHOR 对拍一致）
- 验收方式：只读验收＋独立复跑测试；除本签外未改任何文件；不 commit；零杀零启零重启现网进程（本席全程仅执行 grep/git diff/python 自测/只读 md5 对拍）
- 工作区载荷现读：`git diff --stat` 4 文件、169 insertions / 226 deletions（与回流件自报一致）

## 逐条判定（刀 A/B/D/F 范围）

| 验收 | 判据 | 独立复跑读数 | 判定 |
|---|---|---|---|
| ① `9012` 命中路计数＝0 | `grep -c '"9012"' comfy_gateway.py`＝0；`CACHE_CLASSES["img"]["load"]` 计数＝0 | `"9012"` 计数＝0（grep 无命中）；img load 构造 grep 退出码 1（零命中） | **通过** |
| ② lookup 调用点＝0 | 非 `def` 行 `reflatent_cache_lookup(\|ditout_cache_lookup(` 计数＝0，函数定义保留 | 非 def 调用 grep 退出码 1（零命中）；定义保留 `def reflatent_cache_lookup` :2474、`def ditout_cache_lookup` :2788 | **通过** |
| ③ H3 旁路计数＝0 | `cond_split.py` SAVE_EMPTY/LOAD_EMPTY/LoadMiniMaxH3AVLatentCache 计数＝0；9003 校验段＝0 | **未执行本轮判定**：`cond_split.py` SAVE_EMPTY/LOAD_EMPTY 现态计数＝4，`comfy_gateway.py` 9003 一致性校验腿在位（:3455-3466 邻域）——与刀 C 拆出裁定一致 | **⏸ 延后至刀 C 另票**（非本轮失败；禁止宣称 H3 面已合规） |
| ④ 写入面保留钉 | `reflatent_cache_store(` 调用点＝1；`ditout_cache_store(` 调用点＝2；`ag["9011"]` 构造点＝1；`split_rules.py` 两指纹 def 各＝1 | store 调用：:2212（1 枚）；:2180、:3392（2 枚）；`ag["9011"]` :2087（1 枚）；`def latent_fingerprint` split_rules.py:403、`def ditout_fingerprint` :531，各 1 | **通过** |
| ⑤ 桥主干与 cid 同值律零触 | `split_rules.py` diff 零行；`comfy_gateway.py` cid/桥区段零行；bridgecid 自测全绿 | 三文件（split_rules/cond_split/split_graphs）`git diff` 零行；gateway 全部 hunk（U0）仅落 `run_generic_ab`（原 2020-2132）与 `run_generic_tsplit`（原 3388-3430）两函数；`_ab_bridge_paths` :1962、`_bridge_cid` :4189、`_submit_cid` :4198 零触；bridgecid 独立复跑 11 passed, 0 failed | **通过** |
| ⑥ 申报面钉 | `reflatent_cache.value`/`ditout_cache.value`＝false；cap 两节值＝0 零 diff；diff 仅四类文件 | 现读 `reflatent_cache.value` :146＝false、`ditout_cache.value` :152＝false；`git diff plugin_declaration.json` 恰两行（两 value `true→false`，cap 未动）；`git diff --name-only` 仅 comfy_gateway.py／plugin_declaration.json／tests 两册 | **通过** |
| ⑦ H3 悬空钉 | `build_dv` 产物 `validate_quiet` 对 H3 夹具返回 `[]` | **未执行本轮判定**：刀 C 未施工，`build_dv` 签名未变（`empty_cache` 参在位），悬空前置验证已由施工前探针定谳（回流件 §五） | **⏸ 延后至刀 C 另票**（非本轮失败；刀 C 另票须含 validate_quiet 零悬空＋真机等价门） |
| ⑧ 自测全绿 | parity 与 bridgecid 独立复跑全绿；新增 `9012` 机械钉在场 | `tests/selftest_comfy_split_parity.py`：64 passed, 0 failed（含 P4 五格：9012 字面＝0、img load＝0、lookup 调用点＝0、store 1＋2、9011 构造＝1）；`tests/selftest_termdom_rename.py`：233 passed, 0 failed；`tests/selftest_bridgecid_gateface.py`：11 passed, 0 failed（anaconda `C:/ProgramData/anaconda3/python.exe` 独立复跑，退出码均为 0） | **通过** |
| ⑨ 存量零触 | `cache/reflatent_cache/` 与 `cache/ditout_cache/` listing 恒等 | python 只读 md5 对拍：现态 65 文件 vs 施工前基线 `.scratch/TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1/cache_listing_before.md5` 65 文件 → `identical: True`（缺失 0、新增 0、变更 0） | **通过** |
| D-7 现网零扰动 | watchdog pid 恒等＋五业务端口 pid 恒等 | 本席未执行任何进程操作；回流件自报零现网操作。**诚实申报**：回流件未登记施工前 pid 基线，本席无法独立复核 pid 恒等——记为未独立复核（非红项，施工席自报在册） | **未独立复核**（自报零扰动） |
| G-4 硬门 | 全程零真网进程操作 | 本席全程零进程操作；工作区 diff 仅四文件、无现网装载迹象 | **通过** |

## diff 逐 hunk 审查（comfy_gateway.py）

- 全部 hunk 落 `run_generic_ab` 与 `run_generic_tsplit` 两函数内；无 `_bridge_cid`/`_submit_cid`、`_ab_bridge_paths`、`_split_switch_face` 触碰。
- 刀 A：命中判定（lookup＋copyfile）与 `ag["9012"]` 注入块（含 encode 子树 carve、consumers 重接、悬空入边清理）整段删除；改挂只写不读——开关开＋段在位＋fp 可算时直接置 `lat_face`，`elif lat_face:` 改 `if lat_face:`，`9011` 叠注（`[lseg["encode"], 0]`＋`Latent/facade_lfp_<fp>_enc`）与预清理腿保留。
- 刀 B（两处）：`ditout_hit` 判定块与命中早返块（含 `_ab_leg_b` 直落＋当发件收口）删除；`dfp` 保留供搬运段扣押腿；`_ab_leg_b(job, recipe, b_path)` 正常提交后调用仍在（:2218、:3398）。
- 未命中写入腿在场：搬运段 `ditout_cache_store`（:2180、:3392）与 `reflatent_cache_store`（:2212）调用点均在，拒存降级腿零动。
- 观察（非红项）：:2082 邻域残留一句旧头注「rev-REFLATENT 分叉①续＝命中路…注入」与新只写不读头注并置，属注释面残留、无行为影响；后续术语/注释清理票可顺手清。

## 刀 C 延后登记（强制）

- 本轮验收范围＝刀 A/B/D/F。验收③与验收⑦**明确延后至刀 C 另票 `TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`**，登记依据链条设计 §2.4 注记（`cond_split.py` 整文件零动、`_run_h3_three_leg` 9003 校验／`build_dv` 调用签名／清理清单零动已现读直证）。
- 本签不判定验收③/⑦为失败；同时**不宣称 H3 空 latent 旁路已合规**——`SAVE_EMPTY`/`LOAD_EMPTY`（9003/9005）旁路现态仍在，须刀 C 另票先过参数映射验证与真机等价验证门再施工。
- 第一刀 QA 过签后，第二刀（history 原始图回显）解锁条件按链条设计 §2.2 表行 1 满足（①②④⑤⑥⑧⑨ 通过＋③⑦ 延后登记在案）。

## 文档随动面登记（非本轮红项）

- `docs/product-requirements.md` 全文 grep `reflatent_cache\|ditout_cache` 计数＝0；`cache\|reflatent\|ditout` 计数＝0——独立复核与回流件自报一致：两节缓存开关在产品书无条目。
- 登记为产品席随动面（是否补登两节缓存开关关断态条目由产品席评估）；`docs/` 属工程师席不可写面，本票未写 docs，符合写域闭集。

## 验收结论

**刀 A/B/D/F：通过**（验收①②④⑤⑥⑧⑨ 全通过，G-4 通过；D-7 自报零扰动、本席未独立复核 pid 恒等已诚实申报）。
**验收③/⑦：延后**至刀 C 另票 `TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`，不判失败、不宣称 H3 面合规。
本签仅对工作区未提交 diff 验收，未 commit；换码装载候主理人裁走四段部署另闸。

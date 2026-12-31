# G-9 拆分设计盲审结论

G9-DESIGN-QA: FAIL-带必改

- 审计席：QA 席（沈得严，`g9-split-design-qa`）
- 审计对象：`.collab/architect/G-9-split-gateway-decl-weights-design-20261231.md`（36,266 字节）
- 审计基线：HEAD `5607d82` 实测一致；`plugins/comfy_split/split_gateway.py` 实测 8,964 行、`split_rules.py` 1,507 行，与设计件现读锚点一致。
- 性质：只读盲审，未改任何代码/测试/设计件本体，未提交 git。行号全部以审计席现读为准。
- 总评：主裁定成立（4 枚纯函数叶可外移、其余留原地、归一无对象、parity 钉值与滚更口径与 G-8 实绩一致），但设计件存在 5 处必改：2 处锚点事实错位（termdom 钉表归属、C10 漏裁）、2 处内部自相矛盾（转发 import 形制、grep 闭集 vs 逐字搬运）、1 处写域口子（C2/C4/C5「可选」转发）。必改闭合前不建议施工席开工。

## 一、核实成立面（证据摘要）

1. **4 枚拟外移 def 均为纯函数叶**（AST 实测起止行与设计件一致）：`_shape_gate` :1096-1123（仅 `graph.items()` 遍历，零全局/零常量）；`_weights_shape_ok` :537-558（仅 dict/list/str 判定）；`_internal_artifact_name` :599-608（唯一外部依赖模块常量 `CACHE_DIR`，:303 `env.work_dir()` 派生，注入点准确）；`_weights_extract` :611-630（唯一依赖 `_MODEL_SUFFIXES` :447 与 `_internal_artifact_name`）。`_MODEL_KIND` :450-453 代码体零引用，仅头注与 `_weights_extract` docstring 提及。
2. **20 枚留原地抽查成立**：`_decl_face` :117-123 读 `_DECL` 全局；`_profile_refresh` :217-273 写 `_PROF_CACHE/_REJECT_STAMP/_DEGRADE_STAMP` 三槽并调 `_load_profile_full`/`_profile_apply`/`_profile_events_write`，导入期 :276 首读；`_weights_load` :561-596 写 `_WEIGHTS_CACHE/_WEIGHTS_REJECT_STAMP`；`_weights_gate` :716-734 派发 `_split_switch_face()`（:730）→ `_registry_gate()`（:732）+ `_family_book_gate(observe=True)`（:733）；`_condcache_sweep_locked` :3558-3604 锁内调 `_condcache_index_load/save` + `cond_cache_effective_cap` + 常量族。调用点清单经全文 grep 复核无误（`_weights_extract` 9 处调用、W1 唯一调用点 :584、S1 两调用点 :1041/:5224 均吻合）。
3. **归一裁定成立**：`split_rules.py` 全文 grep `shape_gate|missing_class_type|shape_error` 零命中；`classify` :1442-1457 只判 `find_samplers` + `descendants`，`class_type` 缺位走 `.get("class_type", "")` 兜底落 `passthrough`，与 `_shape_gate` 的「缺位即拒发」正交；`ShapeHardFail` :284 属执行面硬拒发，非受理前置门。无可归一对象。
4. **parity 口径成立**：`tests/selftest_comfy_split_parity.py:949` `split_gateway.py` 钉 `caf63761…`，实测 norm 态（CRLF→LF）sha1 与之相等、raw 态 `7eae054d…` 与注释 :947 随注一致；PINNED 实测 19 枚、STAGE=4；`SIBLING_LEAVES` :1031 由 PINNED 派生，新模块自动入白名单。G-8 提交 `5607d82` 的 diff 形制（新模块 + 同名薄转发 + parity 三件改动）与设计件 §6/§7.2 所述一致。

## 二、必改项（5 条）

1. **§2.3 转发伪码 import 名与 §7.2 别名形制矛盾**。§2.3 写 `shape_gate_module.shape_gate(...)` / `weights_module.weights_extract(...)`，但 §7.2 第 3 步要求「沿 G-8 别名 import 形制」。实测 G-8 落盘形制为 `import registry_status as _registry_status`（:102）+ 转发调 `_registry_status.xxx`。按 §2.3 伪码写会 `NameError`。应订正：§2.3 与 §7.2 统一为别名 import 形制（如 `import shape_gate as _shape_gate_mod` / `import weights as _weights_mod`），转发调用随别名写死。
2. **§6.4 termdom 钉表归属错位（函数名、行号、枚数三处错误）**。设计件称钉表分布于 t16（:1691）/t24（:3128）/t27（:3792）三处、共 9 枚。实测：t16（:1691）钉表在 :1721，仅钉 `_ab_bridge_paths` 与 `_run_h3_three_leg`，无 cond 钉；t24（:3128）与 t27（:3792）均为行为格，无 cond 钉。cond 族十枚钉实际在 **t20（:2505，钉表 :2530，`_body` 形制）** 与 **t26（:3326，钉表 :3354，`_body3` 形制）** 两处，共 **10 枚**（`cond_cache_lookup`/`cond_cache_store`/`_condcache_index_load`/`_condcache_index_save`/`_condcache_sweep_locked`/`cond_cache_switch_face`/`cond_cache_cap_face`/`cond_cache_disk_free`/`cond_cache_effective_cap`/`_condcache_presweep_presubmit`）。应订正 §6.4 全部锚点与枚数，否则施工席按错位锚点核验会漏检真钉表。
3. **C10 `_condcache_presweep_presubmit` 漏裁定、漏计数、漏调用点**。§1.1 已列 C10（:3731-3740），但 §2.2 处置表无 C10 行，§2.4 汇总「留原地 20 枚（C0-C9）」漏算 C10——目标 def 实为 25 枚，留原地应为 21 枚（C0-C10 共 11 枚）。§1.2 调用点清单亦无 C10 条目，实测调用点为 :2606 与 :3994。应订正：补 C10 处置裁定行（建议留原地，理由与 C0-C9 同形：termdom t20/t26 钉体在位 + §7.1 写域未授权）、修正 §2.4 计数为 21 枚、补 §1.2 调用点。
4. **§4-1 / §7.3-1 grep 闭集与 §5/§7.5「逐字搬运」自相矛盾**。实测 `_weights_extract` docstring（:613/:615）含字面 `_MODEL_SUFFIXES` 与 `_MODEL_KIND`。逐字搬运后新模块内 `grep _MODEL_SUFFIXES` 与 `grep _MODEL_KIND` 必命中，与 §4-1「新模块内 grep 零命中」及 §7.3-1「新模块内 `grep _MODEL_SUFFIXES` 零命中」直接冲突，施工席照章必红。应订正：二处 grep 闭集明定「代码体零命中、docstring/注释字面豁免」或授权搬运时改写 docstring 中两处常量字面（二选一写死）。
5. **§2.2 C2/C4/C5「薄转发可选，但不推荐」与 §7.1 写域闭集矛盾**。§7.1 租约段只允许四 def 换薄转发，C2/C4/C5 转发不在写域内；§2.2 的「可选」给施工席留了自行扩围的口子，§7.4 出界条件亦未禁。应订正：§2.2 三行收口为「本刀禁止转发（留原地，写域外）」。

## 三、观察项（不阻塞施工，订正时一并处理即可）

- O-1：§7.1 未明定薄转发保留原 docstring；G-8 实绩为转发保留原 docstring（见 `5607d82` diff `_registry_status_load_state` 等），建议 §7.1 补一句对齐。
- O-2：§1.3 `_CONDCACHE_*` 区间写 :3385-3407，审计席仅逐行核实关键锚点 `_CONDCACHE_INDEX_FILE` :3394、`_CONDCACHE_LOCK` :3395、`_CONDCACHE_SWITCH_*` :3397-3398、`_CONDCACHE_CAP_*` :3399-3400 在区间内，未逐行核区间全貌；不影响裁定。
- O-3：§2.2 W6 行称 `_split_switch_face()` 在 :7260，审计席未逐行核该锚点（派发语义已实测 :730 吻合）。
- O-4：§7.1 删 `_MODEL_SUFFIXES` 定义（:447）时头注 :444-446 去留未定死（保留会悬空注释，建议随迁注释或明定删注）。
- O-5：§3 依据 1 表述「`weights.py` 三函数共享 `_MODEL_SUFFIXES` + `CACHE_DIR` 注入接缝」略宽——实测 `_weights_shape_ok` 两者皆不依赖；模块划分结论不受影响。

## 四、验收要点复核

- §7.3 grep 闭集自证与 §7.4 出界条件 1-9 整体可执行（termdom 钉红停手、`split_rules.py` 零触、全局所有权外移禁均写死），惟须先闭合必改 2（钉表锚点）、4（grep 闭集）、5（写域口子）后方可执行。
- §6.5 守卫册与回归册抽跑清单经 §1.2 调用点复核无遗漏；真机探活判据（400 `missing_class_type` 逐字段对拍、`h_ports`/`h_status` role/expose 对拍）与留原地裁定一致。

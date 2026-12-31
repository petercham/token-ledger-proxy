# TK-STRUCT-SPLIT-GW-G9-20261231-1：`split_gateway.py` 拆分第二刀——声明/权重/缓存面四枚纯函数叶外移

- 票号：TK-STRUCT-SPLIT-GW-G9-20261231-1（dispatch v1）
- 日期：2026-12-31
- 席位：架构席（顾长远）起草；施工席执行；QA 席独立验收（拆分须独立票＋独立验收，不得与入链票合并——盘点 §⑥ G-9 行）
- 设计件：`.collab/architect/G-9-split-gateway-decl-weights-design-20261231.md`（订正后 42,731 字节，含文末订正记录；本票四字段与设计件 §①-⑦ 一一对应；行号以设计件现读为准）
- 复审结论：`.collab/audits/QA-G-9-SPLIT-DESIGN-REVERIFY-20261231.md`（`G9-DESIGN-REVERIFY: PASS`，必改 0）
- 前置：G-8 已闭环（单提交 `5607d82`，`registry_status.py` 六函数 + 同名单行薄转发 + 别名 import `import registry_status as _registry_status`）。本票不重开 `registry_status.load_state` 签名、不触 `_registry_weight_face_fwhy` 接缝。

## ① 目标与范围

将 `plugins/comfy_split/split_gateway.py` 的 **四枚纯函数叶**的**真实实现**外移至两个新建模块，`split_gateway.py` 仅保留同名单行薄转发（**保留原 def 的 docstring**）。行为逐字等价：`shape_gate` 拒形（400 / `shape_error` / `missing_class_type`、节点枚举序）、`weights_extract` 提取口径（`_MODEL_SUFFIXES` 宽口径 + facade_/CACHE_DIR 排除律 + 节点迭代序）、`weights_shape_ok` 形状拒因字面、`internal_artifact_name` 排除律全部零重排零删臂。

**外移清单（逐 def，现读行号）**：

| 新模块函数 | 来源 def（现读） | 处置 |
|---|---|---|
| `shape_gate(graph)` → `plugins/comfy_split/shape_gate.py` | `_shape_gate`（:1096-1123） | 函数体逐字搬运，签名/返回 `(400, body)` 拒形零变 |
| `weights_extract(graph)` → `plugins/comfy_split/weights.py` | `_weights_extract`（:611-630） | 函数体逐字搬运（docstring :613/:615 两处 `_MODEL_SUFFIXES`/`_MODEL_KIND` 字面随搬保留，§③-2 (a) 口径）；内部改调本模块 `internal_artifact_name` |
| `weights_shape_ok(doc)` → `weights.py` | `_weights_shape_ok`（:537-558） | 纯函数逐字搬运，签名与返回值零变 |
| `internal_artifact_name(v, cache_dir)` → `weights.py` | `_internal_artifact_name`（:599-608） | **唯一签名变更**：新增 `cache_dir` 形参（G-8 `content_hashes` 参数化先例）；转发层裸传 `CACHE_DIR`；新模块内禁二次定义 `CACHE_DIR` |
| `MODEL_SUFFIXES` → `weights.py` | `_MODEL_SUFFIXES`（:447） | 同值元组 `(".safetensors", ".ckpt", ".pt", ".pth", ".gguf")`；`split_gateway.py` 侧删定义及其头注 :444-446（保留头注会悬空注释），`_MODEL_KIND` 定义 :450-453 与头注 :448-449 保留 |

**薄转发形制（别名 import，照写不再 `NameError`）**：新增 `import shape_gate as _shape_gate_mod`、`import weights as _weights_mod` 两行（紧邻 :102 `registry_status` 别名 import）；四 def 函数体逐一替换为同名薄转发（def 名、行邻域、签名、**docstring** 零变，转发体调别名模块）。**禁止**裸 `import shape_gate` / `import weights` 与 `shape_gate_module` / `weights_module` 伪名。

**parity 钉值滚更**：`split_gateway.py` 钉（现读 HEAD 锚点 :949，钉值 `caf637612751c3bba88e5760db6c0a2150d4eb8c`，注释链尾 :942-948）随本刀合法改码滚更——**施工席须先现读 HEAD 钉值再滚更，禁止照抄旧中间态值**；新增 `shape_gate.py` / `weights.py` 各入 P0 应到集钉 `M-E`，P0 应到集 **19 → 21 枚**；`selftest_termdom_rename.py` t20（:2505）与 t26（:3326）的 **10 枚 cond 钉预期零滚更**。

**明确排除（本票零触，越界即停）**：

- **21 枚留原地 def**：`_decl_face` / `_declaration_refresh` / `_decl_roles_by_port` / `_decl_expose_names`（读 `_DECL` 全局）、`_profile_apply` / `_profile_events_write` / `_profile_refresh`（宿主状态/守卫缓存所有权）、`_weights_load` / `_family_book_gate` / `_weights_gate`（族册缓存印章与准入派发位）、`cond_cache_*` / `_condcache_*` 十一枚 C0-C10——**含 C2 `cond_cache_disk_free` / C4 `_condcache_index_load` / C5 `_condcache_index_save` 禁止转发**（§④ 出界条件 5b）；
- `_shape_gate` 与 `split_rules.py` 判定面归一（无对象，判定逻辑变更另票，设计件 §⑤）；
- `_registry_weight_face` / `_registry_gate` / `_registry_load_state` / `registry_status.py`（G-8 闭环面）；
- G-10 import 归一（包标记 / 相对 import / `sys.path` 收敛）、handler 搬运（`h_prompt` / `h_ports` / `h_status` 等路由薄层全部留原地）、`reflatent_*` / `ditout_*` 缓存族；
- 任何行为变更：四枚外移函数的拒形、提取口径、形状拒因字面、排除律——逐字搬运零重排。

## ② 现读基线（起草时再现读核对，漂移以现读为准）

- HEAD：`5607d82c626e8398970a92a4475401ba5a47ab49`（G-8 单提交）；`split_gateway.py` 现读 **8,964 行**（含头部 BOM，AST 读行号）。
- 拟外移四枚（AST 现读起止行，与设计件 §1.1 一致）：`_weights_shape_ok` :537-558、`_internal_artifact_name` :599-608、`_weights_extract` :611-630、`_shape_gate` :1096-1123。
- 调用点清单（全文 grep 现读）：`_shape_gate` 唯一两调用点 :1041（`_intake_submit`）、:5224（`h_prompt`）；`_weights_extract` **9 处**调用：:480（`_hot_register`）、:660（`_family_book_gate`）、:768（`_registry_weight_face`）、:842（`_registry_gate`）、:1367（`_meter_family_kinds`）、:1692（`_gauges_footprint_for`）、:1732（`_weight_gauge_register`）、:1905（`_resident_observe`）、:1993（`_pre_submit_calibrate`）；`_weights_shape_ok` 唯一调用点 :584（`_weights_load` 内，走薄转发零改动）；`_internal_artifact_name` 唯一调用点 :627（`_weights_extract` 内，新模块内直调本模块函数）。
- 依赖盘点：`_shape_gate` 零外部依赖（仅 graph dict 遍历）；`_weights_shape_ok` 纯函数（仅 dict/list/str 判定）；`_weights_extract` 唯一依赖 `_MODEL_SUFFIXES`（:447，随迁）与 `_internal_artifact_name`；`_internal_artifact_name` 唯一外部依赖模块常量 `CACHE_DIR`（:303，`env.work_dir()` 派生）——外移时以 `cache_dir` 形参注入，转发层裸传 `CACHE_DIR`。
- 常量面：`_MODEL_SUFFIXES` 定义 :447、头注 :444-446（随定义一并删除）；`_MODEL_KIND` 定义 :450-453、头注 :448-449（**保留**，未被任何目标 def 使用，仅 `_weights_extract` docstring :615 字面提及，属 (a) 豁免范围）；`_weights_extract` docstring :613 实含 `_MODEL_SUFFIXES`、:615 实含 `_MODEL_KIND`（现读属实，逐字搬运保留）。
- parity 基线：`tests/selftest_comfy_split_parity.py:949` `split_gateway.py` 钉 `caf637612751c3bba88e5760db6c0a2150d4eb8c`（norm 态现算相等、raw 态 `7eae054d12822fee98d74a3593bbe26bd3ceeabb` 随注 :947）；PINNED 实测 19 枚、STAGE=4；`SIBLING_LEAVES` :1031 由 PINNED 派生（新模块自动入白名单，禁止手工改）。
- termdom 钉基线：cond 族 10 枚函数体哈希恒等钉在 t20（:2505，钉表 :2530，`_body` 形制）与 t26（:3326，钉表 :3354，`_body3` 形制）两处；t16（:1691）钉表 :1721 仅钉 `_ab_bridge_paths` / `_run_h3_three_leg`，t24（:3128）与 t27（:3792）无 cond 钉。

## ③ 施工要求（按设计件 §7 施工顺序）

1. **先现读基线**：现读 HEAD 钉值（`split_gateway.py` `caf63761…`）与 termdom t20/t26 两处 cond 钉基线，落施工前基线读数于回流件。
2. **新建 `shape_gate.py`**：`shape_gate(graph)` 函数体逐字搬运（含 docstring），零 import（纯函数）；**禁止 import `split_gateway` / `env` / `plugin_declaration` / `registry_face` / `profile`**（防循环导入）。
3. **新建 `weights.py`**：`weights_extract` / `weights_shape_ok` / `internal_artifact_name` + `MODEL_SUFFIXES` 常量；**两处签名变更**（均须在回流件显式登记）：`internal_artifact_name(v, cache_dir)`（设计件 §2.3 定案）、`weights_extract(graph, cache_dir)`（承接转发层注入，内部 `internal_artifact_name` 调用裸传 `cache_dir`）；`weights_shape_ok` 签名零变。`weights.py` 仅 import `os`（`os.path`）；**禁止 import `split_gateway` / `env` / `plugin_declaration` / `registry_face` / `profile`**（防循环导入）。**禁止自造 `cache_dir` 默认值**：`cache_dir` 缺位时行为未定义，转发层必须裸传 `CACHE_DIR`（第 4 步）。
4. **转发与接缝**：`split_gateway.py` 四 def 换薄转发（保留原 docstring，转发体调别名模块）；新增别名 import 两行紧邻 :102。`_internal_artifact_name` 转发裸传 `CACHE_DIR`；`_weights_extract` 转发裸传 `cache_dir=CACHE_DIR`；`_weights_shape_ok` / `_shape_gate` 转发单参透传。**禁止在转发层预取任何状态**：四枚外移函数均为无状态纯函数，转发层只做参数透传，零全局读。W2（留原地，:584）调 `_weights_shape_ok` 走薄转发（调用行零改动）。
5. **常量处置**：`_MODEL_SUFFIXES` 定义 :447 与头注 :444-446 一并删除原位；`_MODEL_KIND` 定义 :450-453 与头注 :448-449 保留。**grep 闭集明定 (a) 代码体零命中、docstring/注释字面豁免**：新模块 `weights.py` 的**可执行代码体**（def 签名与函数体语句）内 `grep _MODEL_SUFFIXES` / `grep _MODEL_KIND` 零命中（防二次定义漂移）；`_weights_extract` docstring :613/:615 两处字面随逐字搬运保留。**明禁 (b) 改写 docstring 字面**——改写即破逐字搬运律。
6. **parity 钉滚更**：`split_gateway.py` 钉以载荷后现值现算，取 **CRLF→LF 归一态** `git hash-object` 口径（raw 态随注并收，双态并收先例）；注释链尾追加 `rev-STRUCT-SPLIT-GW-G9` 随修行（注明：四枚薄转发 + 别名 import 两行 + `_MODEL_SUFFIXES` 删定义与头注，行为零变）。`shape_gate.py` / `weights.py` 各入 `PINNED` 一枚、blade 标 `M-E`，钉值以新模块落盘后 `git hash-object` 现算（raw/norm 双态现算一致，LF 工作面）；注释链注明 import 闭包（`shape_gate.py` 零 import；`weights.py` 仅 `os`）与「禁 import split_gateway 防循环」；`STAGE` 计数注释随登 `19 → 21 枚`。`SIBLING_LEAVES` 由 `PINNED` 派生，禁止手工改白名单。**`tests/selftest_termdom_rename.py` 零改动**：C0-C10 留原地函数体逐字零改，t20/t26 两处 cond 钉零滚更——若施工发现需改此册，立即停手上报（出界信号）。
7. **全量守卫册 + 回归册抽跑**（设计件 §6.5）：`selftest_comfy_split_parity.py` 全量绿（`split_gateway.py` 钉已现算滚更；`shape_gate.py` / `weights.py` 已入 P0 应到集钉 `M-E`；P2 import 闭包零越界；P3c body import + P3d argparse `-h` 零红）；`selftest_termdom_rename.py` 全量绿（**零钉滚更预期**；t14/t15 condcache 行为格与 t20/t26 cond 钉全绿）；`selftest_registry_consume.py` 全量绿；回归册抽跑：`selftest_condcache_lookup_poison.py`、`selftest_condcache_writeback.py`、`selftest_condcache_writeback_decouple.py`、`selftest_scalar_return.py`、`selftest_te_sm_adapt_v2.py`、`selftest_bridgecid_gateface.py`、`selftest_p5gate_samecard.py` 全量绿。
8. **行为对拍自证**：`shape_gate` 拒形（400/message/type/code/nodes 序）与原体逐字一致；`weights_extract` 9 处调用面提取结果一致（抽测含 `.gguf` 宽口径与 facade_/CACHE_DIR 排除）；`internal_artifact_name` 以 `CACHE_DIR` 注入对拍（`_weights_mod.internal_artifact_name("x.safetensors", CACHE_DIR)` 与原体在 `CACHE_DIR` 下的 facade_/缓存根排除结果一致）。施工席须以计数桩/对拍自证落回流件（无状态纯函数，无需全局计数桩）。
9. **探活判据**：8080 单杀重启后，`h_prompt` 提交伪图（缺 `class_type` 节点）返回 400 `missing_class_type` 与拆分前同配置基线逐字段对拍；`split_switch` 开态分段探活确认 `_weights_gate` / `_registry_gate` 准入拒发面未变；`GET /comfy/ports`、`GET /comfy/status` 的 `role` / `expose` 面逐字段对拍（D3/D4 留原地预期零漂移）。**若 8188 独立形制未监听属既有事实时，以 in-process 夹具对拍替代，不得宣称真机探活。**
10. **落回流件**（`.collab/returns/engineer/`），停手等主理人裁定入链。**施工席不自行提交 git**（独立票＋独立验收，不得与入链票合并；对齐 G-8 实绩 `5607d82` 单提交由主理人裁定执行）。

## ④ 验收与出界条件

### 4.1 写域闭集（租约段，越界即停）

| 路径 | 权限 |
|---|---|
| `plugins/comfy_split/shape_gate.py`（新建） | 唯一新建件一：承载 `shape_gate(graph)` 实现 |
| `plugins/comfy_split/weights.py`（新建） | 唯一新建件二：承载 `weights_extract` / `weights_shape_ok` / `internal_artifact_name` + `MODEL_SUFFIXES` 常量 |
| `plugins/comfy_split/split_gateway.py` | 仅限：新增别名 import 两行（紧邻 :102）；将 `_shape_gate` / `_weights_extract` / `_weights_shape_ok` / `_internal_artifact_name` 四 def 函数体逐一替换为同名薄转发（def 名、行邻域、签名、docstring 零变，转发体调别名模块）；删除 `_MODEL_SUFFIXES` 定义 :447 与头注 :444-446。**禁止改动**：D1-D4、P1-P3、W2/W5/W6、C0-C10、常量区 `_DECL_FACE_DEFAULTS` / `_MODEL_KIND`（含头注 :448-449）/ `CACHE_DIR` / `CONDCACHE_*`、路由注册、import 头部其他行 |
| `tests/selftest_comfy_split_parity.py` | 仅限：`split_gateway.py` 钉现算滚更（含 CRLF→LF 归一态现算、raw 态随注并收）；新增 `shape_gate.py` / `weights.py` 入 P0 应到集钉 `M-E`；`STAGE` 计数注释随登。禁止改判定结构、禁止加格/弱化 |
| `.collab/returns/engineer/`（回流件） | 施工回执落点 |

明确不可写：`docs/`、`.archive/`、`plugins/comfy_split/split_rules.py`、`registry_face.py`、`registry_status.py`、`profile.py`、`plugin_declaration.py`、`env.py`、`tests/selftest_termdom_rename.py`（零改动预期）、其余全部 `tests/` 册、配置、启动脚本、`.collab/` 未授权子域、`audits/`。

### 4.2 QA 验收要点（设计件 §7.3 逐条转写为可检项）

1. **AST 逐行 diff**：四枚外移函数体与原体逐行 diff——代码体零改（`weights_extract` 内部 `internal_artifact_name` 调用点改调本模块函数除外）；docstring 逐字一致（含 `_weights_extract` :613/:615 两处字面）；`_MODEL_SUFFIXES` 同值元组随迁。转发层四 def 保留原 docstring、转发体单行调别名模块。
2. **grep 闭集自证**：全仓 `grep _shape_gate\|_weights_extract\|_weights_shape_ok\|_internal_artifact_name` 命中集 = §② 调用点清单（薄转发 def + 调用点 + W2:584），无新增调用点；新模块内 `grep split_gateway\|_DECL\|_HOSTS\|_PROF\|_WEIGHTS\|_CONDCACHE\|_REG_FACE\|env\|plugin_declaration\|registry_face\|profile` 零命中；`_MODEL_SUFFIXES` / `_MODEL_KIND` 字面仅豁免 `weights.py` 内 `_weights_extract` docstring 两处，代码体零命中；`split_gateway.py` 内 `grep _MODEL_SUFFIXES` 零命中（定义与头注 :444-446 已删）。
3. **行为对拍**：`shape_gate` 拒形（400/message/type/code/nodes 序）与原体逐字一致；`weights_extract` 9 处调用面提取结果一致（`.gguf` 宽口径与 facade_/CACHE_DIR 排除抽测）；`internal_artifact_name` 以 `CACHE_DIR` 注入对拍；`_weights_shape_ok` 形状拒因字面零漂移。
4. **condcache 零触**：termdom t20（:2505）与 t26（:3326）两处 cond 钉零滚更、t14/t15 全绿；`_CONDCACHE_INDEX_FILE` / `CONDCACHE_*` monkeypatch 面（scalar/te_sm/poison 册）全绿。
5. **声明/档案零触**：`_profile_refresh` / `_declaration_refresh` 直调与替换面（bridgecid/p5gate/taskerr/wsequiv/te_sm_v2 册）全绿；`h_ports` / `h_status` role/expose 面对拍零漂移。
6. **parity 全绿**：P0 应到集 21 枚、P1 钉全命中（raw 或 norm）、P2 import 闭包零越界、P3c body import + P3d argparse `-h` 零红。
7. **探活对拍**（§③-9）：400 `missing_class_type` 逐字段对拍、分段准入面不变、role/expose 对拍零漂移；8188 未监听时以 in-process 夹具对拍替代，**回执不得宣称真机探活**。

### 4.3 出界条件（写死：任一命中立即停手回滚，不自行修补、不扩大范围）

1. 任一守卫册出现非钉滚更可解释的红（尤其 termdom 任一 cond 钉红——本刀预期零滚更，**不得滚更钉值掩盖**）；
2. `selftest_termdom_rename.py` 需改动；
3. `split_rules.py` 任何一行改动，或 `shape_gate` 拒形字段缺位/值漂移/节点枚举序变化；
4. `_weights_gate` / `_registry_gate` / `_weights_load` / `_family_book_gate` 任何一行改动，或准入拒发回包变化；
5. D1-D4/P1-P3/C0-C10 任何一行改动，或 `_DECL` / `_PROF*` / `_WEIGHTS*` / `_CONDCACHE_*` 全局所有权被外移；
5b. C2 `cond_cache_disk_free` / C4 `_condcache_index_load` / C5 `_condcache_index_save` 被改为薄转发或其实现被外移（本刀禁止转发，§2.2）；
6. 新模块 import `split_gateway` / `env` / `plugin_declaration` / `registry_face` / `profile`，或 `grep` 闭集出现未登记调用点；
7. `internal_artifact_name` 对拍失败（`cache_dir` 注入后排除结果与原体不一致）；或 `weights_extract` 的 `cache_dir` 形参未按 §③-3 注入（转发层未裸传 `CACHE_DIR`）；
8. 8080 重启后 400 `missing_class_type` 探活 5xx 或拒形变化、分段探活准入面变化；
9. 施工席发现留原地 def 须读模块全局而无法纯函数化——立即停手上报，不得自行改签名或塞入新模块；
10. 回执宣称真机探活但实测 8188 独立形制未监听（以 in-process 夹具对拍替代，§③-9）。

### 4.4 提交主体

**施工席不自行提交**：施工席只落工作树改动＋回流件，单提交入链由主理人裁定后执行（对齐 G-8 实绩 `5607d82`：独立票＋独立验收，不得与入链票合并）。任一验收断言未达成即停手报回，**不得自决扩大范围**（含不得把 C2/C4/C5、condcache 族、声明/档案族「顺手」外移）。

## 未决项（施工前须闭合）

- parity 钉滚更：现读 HEAD 钉在 `tests/selftest_comfy_split_parity.py:949`（值 `caf637612751c3bba88e5760db6c0a2150d4eb8c`）；施工席须先现读 HEAD 钉值再滚更，禁止照抄旧中间态值；`shape_gate.py` / `weights.py` 的 `M-E` 钉值施工席现算。
- `weights_extract` 签名扩 `cache_dir` 形参（§③-3）：须在回流件显式登记为第二签名变更（与 `internal_artifact_name` 的 `cache_dir` 形参同源，均为 `CACHE_DIR` 注入）；QA 验收须以转发层裸传 `CACHE_DIR` 为据对拍。

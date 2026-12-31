# TK-STRUCT-SPLIT-GW-G8-20261230-1：`split_gateway.py` 拆分第一刀——registry 状态/哈希面外移

- 票号：TK-STRUCT-SPLIT-GW-G8-20261230-1（dispatch v1）
- 日期：2026-12-30
- 席位：架构席（顾长远）起草；施工席执行；QA 席独立验收（拆分须独立票＋独立验收，不得与入链票合并——盘点 §⑥ G-8 行）
- 设计件：`.collab/architect/G-8-split-gateway-registry-design-20261230.md`（本票四字段与设计件 §①-⑥ 一一对应；行号以设计件现读为准）
- 前置：G-7 keyauth 双实现对拍已完成（任务 #427 在册）。本票不触 keyauth 面。

## ① 目标

将 `plugins/comfy_split/split_gateway.py` 的七个 `_registry_status_*` / `_registry_load_state` 纯计算 def 的**真实实现**外移至新建 `plugins/comfy_split/registry_status.py`，`split_gateway.py` 仅保留同名薄转发与两个 async handler 的路由薄层。行为逐字等价：四值判定序、guard 规范化 JSON 键集、semantic hash 语义、content hash 三类口径、文件 hash 同拍 fstat 语义全部零重排零删臂。**只含 G-8 一刀**：`_decl_*`、`_weights_*`、`_condcache_*`、`_profile_*`、`_shape_gate` 与 `split_rules.py` 判定面归一属 G-9，明确不在本票；`_registry_weight_face`、`_registry_gate`、全部 `_content_sync_*` 与两个 handler 本票零触。

## ② 写域闭集（租约段，越界即停）

| 路径 | 权限 |
|---|---|
| `plugins/comfy_split/registry_status.py`（新建） | 唯一新建件：承载 §③ 外移清单六个函数实现 |
| `plugins/comfy_split/split_gateway.py` | 仅限：新增 `import registry_status` 一行；将七个 def 函数体逐一替换为同名薄转发（def 名、行邻域、签名零变，`_registry_load_state` 除外见 §③-3）；`_registry_status_content_hashes` 转发补传 `_CONTENT_SYNC_WORKFLOW_FIELDS`。禁止改动 handler、`_registry_weight_face`、`_registry_gate`、`_content_sync_*`、路由注册、常量区任何一行 |
| `tests/selftest_comfy_split_parity.py` | 仅限：`split_gateway.py` 钉现算滚更（含 CRLF→LF 归一态现算、raw 态随注并收）；新增 `registry_status.py` 入 P0 应到集钉 `M-E`。禁止改判定结构、禁止加格/弱化 |
| `tests/selftest_registry_hash_content_sync.py` | **零改动预期**：A-6eq 四态等值格经转发层零改动成立；若施工发现需改此册，立即停手上报（属出界信号） |

明确不可写：`docs/`、`.archive/`、`plugins/comfy_split/registry_face.py`、`split_rules.py`、其余全部 `tests/` 册、配置、启动脚本、`.collab/` 未授权子域、`audits/`。禁止提交 git 之外动作：单提交入链由主理人裁定后执行，施工席只落工作树改动＋回流件（落点 `.collab/returns/engineer/`）。

## ③ 边界约束（施工口径，逐条可验）

1. **外移清单（逐 def，现读行号）**：`_registry_status_load_state`（:7701）、`_registry_status_file_hash`（:7717）、`_registry_status_guard_generation`（:7730）、`_registry_status_semantic_hash`（:7742）、`_registry_status_content_hashes`（:7759）、`_registry_status_guard`（:8404）、`_registry_load_state`（:777）。逐 def 剪切函数体，**禁止按行区间 :7690-8397 整段搬运**（该区间含两个 handler 与全部 `_content_sync_*`）。
2. **新模块签名处置**：
   - `file_hash` / `guard_generation` / `semantic_hash` / `build_guard`：函数体逐字搬运，签名与返回值零变；`build_guard` 内部改调本模块 `file_hash`。
   - `content_hashes(paths, workflow_fields)`：函数体逐字搬运，仅把 `_CONTENT_SYNC_WORKFLOW_FIELDS` 引用改为参数 `workflow_fields`（类型：元组本体 `tuple[str, ...]`，遍历点为 `for k in workflow_fields` 裸形）。转发 def 裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体，不加外层括号），两个 handler 调用行零改动。施工后新模块内 `grep _CONTENT_SYNC_WORKFLOW_FIELDS` 必须零命中（防二次定义漂移）；`yaml` 保持函数内局部导入沿现制。
   - `load_state(state, why, weight_face_fn)`：函数体逐字搬运，唯一改动是 `:7711 _face, fwhy = _registry_weight_face()` 改为惰性注入 callable——第三参为可调用对象 `weight_face_fn`（`() -> fwhy`），新模块内部在两条早返（`state is None`、`"last-good" in why`）之后才调用它取 `fwhy`，调用序与原体逐字一致。**禁止调用方预取 `fwhy` 再传值**。`_registry_face.last_rejections()` 保留为新模块内 `import registry_face as _registry_face` 直调，零注入零复制。
3. **薄转发层（旧调用方零改动优先）**：`split_gateway.py` 保留七个同名 def，函数体改为单行转发；新增模块级惰性 callable `_registry_weight_face_fwhy`（`return _registry_weight_face()[1]`）；`_registry_status_load_state` 转发注入该 callable（`return _registry_status.load_state(state, why, _registry_weight_face_fwhy)`），**禁止预取 `fwhy`**；`_registry_load_state` 新体明文为 `_guard, state, why = _registry_face.registry_load()` 后转发同 callable。转发层使原引用点（:786、:7796、:7834-7835、:7854、:7871、:7874、:7881、:8197、:8207-8208、:8388、:8395-8396、:8408-8409）逐字不动。**本票不授权删除转发 def**（测试 A-6eq 直调 `cg._registry_status_load_state`，删转发即破钉）。惰性验收断言：`unavailable` / `last_good_kept` 两态下 `_registry_weight_face` 调用计数为零（`note_template_rejections` 与 print-once 归因零触发），仅 degraded 判定前恰调一次——施工席须以计数桩自证。
4. **新模块 import 闭集**：仅 `hashlib`、`json`、`os`、`yaml`（局部）、`registry_face`。**禁止 import `split_gateway`**（防循环导入）；禁止 import `env`、`profile`、`plugin_declaration` 等其他兄弟模块。
5. **共享状态所有权**：`_REG_FACE` 全局守卫缓存唯一所有权留在 `split_gateway.py`，新模块不读不写不缓存；`_CONTENT_SYNC_WORKFLOW_FIELDS` 常量所有权留在 `split_gateway.py`；`_SYNC_HIGHEST_VERSION` / `_CONTENT_SYNC_LAST_CONTENT` / `_CONTENT_SYNC_LOCK` 零触。`_registry_weight_face`（:736）零触。
6. **行为零变更**：四值判定序 `unavailable → last_good_kept → degraded（why/fwhy/last_rejections 三析取）→ ok`；`guard_generation` 键集与 `sort_keys`/`separators`/`ensure_ascii=False` 序列化口径；`semantic_hash` 仅 `{entries, shared, vram_gb}` 排除 base 绝对路径；`file_hash` 读字节同拍 `os.fstat` 取 `(sha256, mtime_ns, size)`；`content_hashes` 三类 hash 口径与 `paths[0]` 取值规则——全部逐字搬运。
7. **命名裁定（主理人 2026-12-30 裁定）**：新模块函数去掉 `_registry_status_` 前缀，按 §③-2 拟名施工：`file_hash` / `guard_generation` / `semantic_hash` / `build_guard` / `content_hashes` / `load_state`。禁止两种命名并存。

## ④ 验收与灰度判据（票内声明字段，机械比对，禁现场裁量）

1. **守卫册全跑全绿**：`selftest_registry_hash_content_sync.py`（含 A-6eq 四态等值格 :567-580）零改动全绿；`selftest_comfy_split_parity.py` 全量绿（`split_gateway.py` 钉已现算滚更、`registry_status.py` 已入 P0 应到集钉 `M-E`）；`selftest_termdom_rename.py` 全量绿（路由册零漂移）；`selftest_registry_consume.py` 全量绿。
2. **真机探活**：8080 单杀重启后，`GET /comfy/admin/registry-status`（UA∧IP 合取）回包 `load_state` / `guard_generation` / `content_hashes` / `declared_paths` / `entry_count` 与拆分前同配置基线逐字段对拍；403 `caller_not_pool_gateway` 臂对拍；`split_switch` 开态分段探活确认 `_registry_gate` 准入拒发面未变。
3. **grep 闭集自证**：施工后全仓 `grep _registry_status_` 命中集 = 本设计 §1.3 清单（转发 def + 调用点 + 测试钉两行：`tests/selftest_comfy_split_parity.py:896-903` 注释链、`tests/selftest_registry_hash_content_sync.py:568-580` A-6eq 注释链），无新增调用点；新模块内 `grep split_gateway` 零命中；新模块内 `grep _CONTENT_SYNC_WORKFLOW_FIELDS` 零命中；新模块内 `workflow_fields` 遍历点为 `for k in workflow_fields` 裸形（禁止再包括号传参）。
4. **出界即停**（任一命中立即停手回滚，不自行修补）：① 任一守卫册出现非钉滚更可解释的红；② `selftest_registry_hash_content_sync.py` 需改动；③ handler 回包字段缺位或值漂移；④ 8080 重启后 registry-status 探活 5xx 或 403 臂变化；⑤ 发现家族成员有未登记外部调用点；⑥ `unavailable` / `last_good_kept` 两态下 `_registry_weight_face` 调用计数非零（惰性断言破）或 `load_state` 注入后 `fwhy` 调用序与原 :7711 不一致。
5. **回滚**：纯代码搬运，`git revert` 单提交即回滚；无数据面、无配置面、无迁移面。施工席落工作树改动＋回流件，单提交入链由主理人裁定后执行，施工席不自行提交 git（独立票＋独立验收，不得与入链票合并）。

## 未决项（施工前须闭合）

- parity 钉滚更：现读 HEAD 钉在 `tests/selftest_comfy_split_parity.py:942`（值 `5a24f0f8ef144aa1b76433bbaace535f3f0c6b1e`，注释链尾 :935-941）；施工席须先现读 HEAD 钉值再滚更，禁止照抄旧中间态值；`registry_status.py` 的 `M-E` 钉值施工席现算。

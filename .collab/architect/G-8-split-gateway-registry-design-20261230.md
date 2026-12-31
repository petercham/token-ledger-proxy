# G-8 设计件：`split_gateway.py` 拆分第一刀——registry 状态/哈希面外移

- 席位：架构席（顾长远，`g8-split-design-arch2`）
- 日期：2026-12-30
- 性质：只读设计。未改动任何代码/测试/配置，未提交 git。行号全部为本席 2026-12-30 现读 `plugins/comfy_split/split_gateway.py`（9,054 行）所得；盘点件行号（9,043 行 / `:7690-8397`）已漂移 11 行，现读为准。
- 前置：G-7（keyauth 双实现对拍闭合）已完成（任务 #427 在册）；本刀不触 keyauth 面。
- 配套施工票：`.collab/tickets/TK-STRUCT-SPLIT-GW-G8-20261230-1-dispatch-v1.md`（只含本刀；G-9 明确不在本票）。

## 结论（一句）

**可行，但仅限七个 `_registry_status_*` 纯计算 def 外移；`h_admin_registry_status` 与 `h_admin_registry_content_sync` 两个 async handler 必须留在 `split_gateway.py`，本刀不是「家族区间整段搬走」而是「纯函数叶搬走、路由薄层留原地」。**

## ① 现读核实：`_registry_status_*` 家族全貌

### 1.1 家族成员（现读行号，逐 def）

| # | def | 现读行号 | 形制 |
|---|---|---|---|
| 1 | `_registry_status_load_state(state, why)` | :7701-7714 | 纯计算，依赖外部状态源（见 §②） |
| 2 | `_registry_status_file_hash(path)` | :7717-7727 | 纯函数（仅 stdlib `open`/`os.fstat`/`hashlib`） |
| 3 | `_registry_status_guard_generation(paths, guards)` | :7730-7739 | 纯函数（仅 `json`/`hashlib`） |
| 4 | `_registry_status_semantic_hash(state)` | :7742-7756 | 纯函数（仅 `json`/`hashlib`） |
| 5 | `_registry_status_content_hashes(paths)` | :7759-7804 | 准纯函数：`import yaml` 局部导入；读 `paths` 参数派生文件；依赖模块常量 `_CONTENT_SYNC_WORKFLOW_FIELDS` |
| 6 | `_registry_status_guard(paths)` | :8404-8414 | 纯函数（仅调 `_registry_status_file_hash`） |
| 7 | `_registry_load_state()`（薄包装，**非** `_registry_status_*` 前缀，但为同义面） | :777-786 | 薄包装：`_registry_face.registry_load()` 后转发成员 1 |

### 1.2 家族区间不是连续块

盘点称「`:7690-8397`」实为**三个非连续段**的并集：

- 段 A：:7701-7804（成员 1-5 连体）；
- 段 B：:7807-7882 `h_admin_registry_status`（async handler，非家族成员，但调用成员 1/2/3/4/5）；
- 段 C：:8048-8401 `h_admin_registry_content_sync`（async handler，非家族成员，调用成员 2/3/5/6）；
- 段 D：:8404-8414（成员 6，孤立在 handler C 之后）。

因此「外移 :7690-8397」字面执行会连带搬走两个 handler 与全部 `_content_sync_*` 辅助函数（:7885-8036、:8417-8456），这超出 G-8 口径。**外移清单 = 上表七个 def 的函数体，逐 def 剪切，不按行区间整段搬。**

### 1.3 内部调用关系（现读 grep 全命中）

- 成员 5 → 成员 2（:7796）；成员 6 → 成员 2（:8408、:8409）；成员 1 → `_registry_weight_face()`（:7711，见 §② 耦合点）。
- `h_admin_registry_status` → 成员 1（:7854）、2（:7834-7835）、3（:7871）、4（:7874）、5（:7881）；另调 `_content_sync_caller_ok`、`_registry_face.declared_paths_ex()`、`_registry_face.registry_load()`、`_registry_face.last_rejections()`、`_sync_effective_names`、`_SYNC_HIGHEST_VERSION`、`_content_sync_403`。
- `h_admin_registry_content_sync` → 成员 5（:8197）、3（:8207）、6（:8208）、2（:8388）、3（:8395）、6（:8396）；另调 `_content_sync_*` 全套、`_registry_face.*`、`_sync_effective_names`、`_sync_key_fp`、`_admin_audit_row`、`env.work_dir()`、`_CONTENT_SYNC_LOCK`、`_SYNC_HIGHEST_VERSION`、`_CONTENT_SYNC_LAST_CONTENT`（`global` 声明 :8058）。
- 成员 7（`_registry_load_state`）→ 成员 1（:786）；唯一生产调用方为 `_registry_gate`（:845），另有测试直调（§③）。

## ② 共享状态耦合核实（外移可行性关键面）

### 2.1 七个 def 的依赖盘点

| def | 外部依赖 | 耦合等级 |
|---|---|---|
| `_registry_status_file_hash` | 仅 stdlib | 无耦合，可直接外移 |
| `_registry_status_guard_generation` | 仅 `json`/`hashlib` | 无耦合，可直接外移 |
| `_registry_status_semantic_hash` | 仅 `json`/`hashlib` | 无耦合，可直接外移 |
| `_registry_status_guard` | 成员 2 | 无耦合（随家族一起外移） |
| `_registry_status_content_hashes` | 局部 `import yaml`；模块常量 `_CONTENT_SYNC_WORKFLOW_FIELDS`（:7663，值 `("workflow", "bindings", "defaults", "params", "output_node")`） | **弱耦合**：常量属内容同步面语义（`_content_sync_build_models_text` :8009 亦用同一常量）；外移时必须以参数注入或在新模块内同值复制并钉死，禁止在新模块内二次定义并漂移。**推荐参数注入**（见 §③） |
| `_registry_status_load_state` | `_registry_weight_face()`（:7711，模块级全局 `_REG_FACE` 守卫缓存 :746、:771）；`_registry_face.last_rejections()`（:7712） | **强耦合**：`_registry_weight_face` 读 `_REG_FACE` 全局缓存并写回（`global _REG_FACE` :746），且依赖 `_weights_extract`、`_registry_face.template_for`、`_registry_face.note_template_rejections`——全部属 G-9 射程（`_weights_*`）/保留面。**禁止假设可纯函数化外移** |
| `_registry_load_state` | `_registry_face.registry_load()` + 成员 1 | 薄包装，依赖同上 |

### 2.2 定性结论

- 家族**不是**纯函数闭包：成员 1 的降级判定三析取（`why` / `fwhy` / `last_rejections()`）直接读网关运行期状态（`_REG_FACE` 守卫缓存 + `registry_face` 拒因清单）。外移成员 1 若不改签名，等于把全局缓存读腿搬进新模块——必须注入。
- `_registry_weight_face` 的守卫缓存语义（mtime/size 命中零重算）是性能与 `print-once` 归因限频的载体；若新模块自建第二份缓存，将出现双缓存不一致。**本刀不得让 `_registry_weight_face` 随行**（它属权重面 G-9/准入闸面，`_registry_gate` :840 亦直接消费）。

## ③ 外移设计

### 3.1 新模块落点

新建 `plugins/comfy_split/registry_status.py`，扁平 import 形制与插件包现行惯例一致（`import registry_face as _registry_face`，`import registry_status`），不引包相对 import（G-10 射程，本刀零触）。

新模块只依赖：`hashlib`、`json`、`os`、`yaml`（局部导入沿现制）、`registry_face`（仅 `last_rejections`）。**不 import `split_gateway`**（防循环导入：`split_gateway` 单向 import 新模块）。

### 3.2 外移清单与签名处置（逐 def）

| 新模块函数 | 来源 | 处置 |
|---|---|---|
| `file_hash(path)` | `_registry_status_file_hash` | **逐字搬运**，签名/返回 `(sha256\|None, mtime_ns\|None, size\|None)` 零变 |
| `guard_generation(paths, guards)` | `_registry_status_guard_generation` | 逐字搬运，零变 |
| `semantic_hash(state)` | `_registry_status_semantic_hash` | 逐字搬运，零变 |
| `build_guard(paths)` | `_registry_status_guard` | 逐字搬运，内部改调本模块 `file_hash` |
| `content_hashes(paths, workflow_fields)` | `_registry_status_content_hashes` | 函数体逐字搬运，仅把 `_CONTENT_SYNC_WORKFLOW_FIELDS` 引用改为参数 `workflow_fields`（类型：元组本体 `tuple[str, ...]`，遍历点为 `for k in workflow_fields` 裸形）。**转发 def 裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体，不加外层括号），两个 handler 调用行零改动。**签名变更须在票内显式登记（非行为变更，仅参数化） |
| `load_state(state, why, weight_face_fn)` | `_registry_status_load_state` | 函数体逐字搬运，**唯一改动**：`:7711 _face, fwhy = _registry_weight_face()` 改为惰性注入 callable——签名第三参为可调用对象 `weight_face_fn`（`() -> fwhy`），新模块内部在两条早返（`state is None`、`"last-good" in why`）之后才调用它取 `fwhy`，调用序与原体逐字一致。**禁止调用方预取 `fwhy` 再传值**（预取会提前触发 `note_template_rejections` 共享拒因清单重写与 print-once 归因，破坏原惰性语义）。`_registry_face.last_rejections()` 保留为新模块内 `import registry_face as _registry_face` 直调（与现行 `_registry_face` 单源一致，零注入） |

新模块函数命名去 `_registry_status_` 前缀（模块名已承载语义），但 `split_gateway.py` 侧保留**同名薄转发**（见 §3.3），保证旧调用方零改动。

### 3.3 `split_gateway.py` 保留薄层清单与转发策略

保留原位（**禁止外移**）：

- 两个 async handler：`h_admin_registry_status`（:7807）、`h_admin_registry_content_sync`（:8048）——路由 `_build_app` :8557-8559 注册，依赖 `web`、`_content_sync_*` 全套、`_admin_audit_row`、`env.work_dir()`、`_CONTENT_SYNC_LOCK`、`_SYNC_HIGHEST_VERSION`/`_CONTENT_SYNC_LAST_CONTENT`（global 写面）等网关运行期状态。
- `_registry_load_state()`（:777）薄包装：明文新体为
  ```python
  def _registry_load_state():
      _guard, state, why = _registry_face.registry_load()
      return _registry_status.load_state(state, why, _registry_weight_face_fwhy)
  ```
  其中 `_registry_weight_face_fwhy` 为模块级惰性 callable（`lambda: _registry_weight_face()[1]`，仅在新模块 `load_state` 命中 degraded 判定前才被调用）；`state is None` / `last-good` 两早返态不调用 `_registry_weight_face()`，与原 :7711 惰性语义逐字一致。
- `_registry_weight_face()`（:736）：本刀零触（G-9/准入闸面）。
- `_CONTENT_SYNC_*` 常量（:7657-7665）与全部 `_content_sync_*` 辅助函数（:7668-8456）：本刀零触（内容落位写面，非状态/哈希只读面）。

转发策略（**零改动优先**）：在 `split_gateway.py` 中保留以下同名薄转发，使家族原有全部引用点（:786、:7796、:7834-7835、:7854、:7871、:7874、:7881、:8197、:8207-8208、:8388、:8395-8396、:8408-8409）**逐字不动**：

```python
def _registry_weight_face_fwhy():
    return _registry_weight_face()[1]   # 惰性 callable：仅 degraded 判定前调用


def _registry_status_file_hash(path):
    return _registry_status.file_hash(path)
# ... 其余四枚同形；load_state 转发注入惰性 callable，禁止预取：
def _registry_status_load_state(state, why):
    return _registry_status.load_state(state, why, _registry_weight_face_fwhy)
```

薄转发层位于原家族 def 位置附近（施工时按原 def 顺序原地替换函数体为转发，**不删 def**），handler 与 `_registry_load_state` 的调用行零改动。`_registry_status_content_hashes` 转发裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体，不加外层括号），handler 调用行零改动。

**惰性验收断言**：`state is None`（unavailable）与 `why` 含 `last-good`（last_good_kept）两态下，转发版 `_registry_weight_face` 调用计数为零（`note_template_rejections` 与 print-once 归因零触发）；仅进入 degraded 判定（`why` / `fwhy` / `last_rejections()` 三析取）时才恰调一次。施工席须以计数桩自证，QA 复审须以此断言验收。

**取舍说明**：转发层使 `split_gateway.py` 仍保留 7 个 def 名，但函数体已是单行转发，真实实现已外移。盘点 M-02「registry 职责三处散布」中网关侧状态/哈希面即由本刀收敛为单模块；转发层是为保旧调用方（尤其测试 A-6eq 直调 `cg._registry_status_load_state`）零改动而付的最小代价。若施工席认为转发层可省，须另票评估测试钉改面——**本票不授权删转发 def**。

### 3.4 共享状态处置（禁止拍脑袋假设的闭合）

1. `_REG_FACE` 全局守卫缓存：**唯一所有权留在 `split_gateway.py`**。新模块不读、不写、不缓存；`load_state` 的 `fwhy` 经惰性 callable 注入（`_registry_weight_face_fwhy`），调用时机与原 :7711「两条早返之后、再判降级」逐字保持：unavailable / last_good_kept 两态零调 `_registry_weight_face()`，仅 degraded 判定前恰调一次（见 §3.3 惰性验收断言）。
2. `_registry_face.last_rejections()`：`registry_face` 模块自持拒因清单，新模块直调同名单源（与 `split_gateway` 现行 `import registry_face as _registry_face` 同形），不注入、不复制。
3. `_CONTENT_SYNC_WORKFLOW_FIELDS`：常量所有权留在 `split_gateway.py`；新模块 `content_hashes` 以参数接收。施工票须钉：新模块内 `grep _CONTENT_SYNC_WORKFLOW_FIELDS` 零命中（防二次定义漂移）。
4. `_SYNC_HIGHEST_VERSION` / `_CONTENT_SYNC_LAST_CONTENT` / `_CONTENT_SYNC_LOCK`：handler 写面，本刀零触。

## ④ 行为等价验证口径（灰度/回滚判据，票内声明字段）

1. **parity 钉滚更**：`tests/selftest_comfy_split_parity.py` 的 `split_gateway.py` 钉（现读 HEAD 锚点 :942、钉值 `5a24f0f8ef144aa1b76433bbaace535f3f0c6b1e`，注释链尾为 REV-DATA-DISSOLVE 随修 :935-941；施工席须以现读 HEAD 钉值为准现算，禁止照抄旧中间态值）随本刀合法改码滚更；新增 `registry_status.py` 须入 P0 应到集并钉 `M-E`。滚更口径沿既有先例：CRLF→LF 归一态现算，raw 态随注并收。
2. **守卫册全跑**：`selftest_registry_hash_content_sync.py` 全量绿（含 A-6eq 四态等值格 :567-580——`_registry_load_state() == _registry_status_load_state(*registry_load()[1:])`，转发层使之零改动成立）；`selftest_comfy_split_parity.py` 全量绿；`selftest_termdom_rename.py`（路由册）全量绿（路由注册零改动预期零漂移，若漂移即出界）。
3. **回归册抽跑**：`selftest_registry_consume.py`（403 码表/消费面，`_registry_gate` :845 调用链）全量绿。
4. **真机探活**：8080 重启后 `GET /comfy/admin/registry-status`（UA∧IP 合取，403 `caller_not_pool_gateway` 臂亦须对拍）返回 `load_state`/`guard_generation`/`content_hashes` 与拆分前同配置基线逐字段对拍；分段探活（`split_switch` 开态）确认 `_registry_gate` 准入拒发面未变。
5. **出界即停条件**（任一命中立即停手回滚，不自行修补）：① 任一守卫册出现非钉滚更可解释的红；② `h_admin_registry_status` / `h_admin_registry_content_sync` 回包字段缺位或值漂移；③ 8080 重启后 registry-status 探活 5xx 或 403 臂变化；④ 发现家族成员有未登记的外部调用点（grep `_registry_status_` 全仓命中集 ≠ 本设计 §1.3 清单 **＋ 测试钉两行**：`tests/selftest_comfy_split_parity.py:896-903` 注释链、`tests/selftest_registry_hash_content_sync.py:568-580` A-6eq 注释链）；⑤ `unavailable` / `last_good_kept` 两态下 `_registry_weight_face` 调用计数非零（惰性断言破），或 `load_state` 注入后 `fwhy` 调用序与原 :7711 不一致。
6. **回滚**：本刀为纯代码搬运，`git revert` 单提交即回滚；无数据面、无配置面、无迁移面。施工席落工作树改动＋回流件，单提交入链由主理人裁定后执行，施工席不自行提交 git（盘点整改建议：拆分须独立票＋独立验收，不得与入链票合并）。

## ⑤ 未决项（需主理人/施工席在票内闭合）

1. **P0 应到集钉值**：`registry_status.py` 入册后的 `M-E` 钉值由施工席现算（本席只读设计不算钉）。
2. **新模块函数命名**：主理人 2026-12-30 裁定——去 `_registry_status_` 前缀，按 §3.2 拟名：`file_hash` / `guard_generation` / `semantic_hash` / `build_guard` / `content_hashes` / `load_state`；禁止两种命名并存。
3. **parity 钉滚更**：现读 HEAD 钉在 `tests/selftest_comfy_split_parity.py:942`（值 `5a24f0f8…`，注释链尾 :935-941）；施工席须先现读 HEAD 钉值再滚更，禁止照抄旧中间态值。
4. **G-9 前置**：本刀完成后 `_registry_weight_face`（:736）仍在 `split_gateway.py`，`load_state` 的惰性 callable 注入点（`_registry_weight_face_fwhy`）是 G-9 外移 `_weights_*` 时的接缝——G-9 票须显式承接该接缝，禁止在 G-9 中重开 `load_state` 签名。

## ⑥ 明确不在本刀

- `h_admin_registry_status` / `h_admin_registry_content_sync` 及其全部 `_content_sync_*` 辅助函数与常量；
- `_registry_weight_face`、`_registry_gate`、`_registry_403_body`、准入闸面；
- `_decl_*`、`_weights_*`、`_condcache_*`、`_profile_*`、`_shape_gate`（G-9）；
- `registry_face.py` 本体（纯函数面，已是独立模块）；
- 包标记与 import 归一（G-10）、`docs/STRUCTURE.md` 扩充（G-12）；
- 任何行为变更：四值判定序（unavailable → last_good_kept → degraded 三析取 → ok）、guard 规范化 JSON 键集、semantic hash 排除 base 绝对路径的语义——逐字搬运零重排。

# 回流件：TK-STRUCT-SPLIT-GW-G8-20261230-1（G-8 拆分第一刀）

- 类型：**完成**（回流四型之「完成」）
- 席位：工程师席（柯会码，`g8-split-eng`）
- 日期：2026-12-30；基线 HEAD `41c11ec`
- 施工依据：设计 `.collab/architect/G-8-split-gateway-registry-design-20261230.md`、票 `.collab/tickets/TK-STRUCT-SPLIT-GW-G8-20261230-1-dispatch-v1.md`、复审 `QA-G-8-SPLIT-DESIGN-REVERIFY-20261230.md`（PASS）
- 状态：落工作树改动＋本回流件，**未提交 git**（单提交入链由主理人裁定后执行）。

## 结论

七 def 真实实现已外移至新建 `plugins/comfy_split/registry_status.py`；`split_gateway.py` 仅留同名薄转发＋两个 async handler 原位；四守卫册全绿、惰性计数断言四态全过。无出界项。施工中发现并当场闭合两处本刀内施工瑕疵（见「施工订正」），均未扩大写域。

## 外移清单（逐 def，现读行号 → 新模块）

| 来源 def（split_gateway.py） | 新模块函数 | 处置 |
|---|---|---|
| `_registry_status_load_state` :7701 | `load_state(state, why, weight_face_fn)` | 逐字搬运；唯一改动：`_registry_weight_face()` → 两早返之后惰性调用 `weight_face_fn()` |
| `_registry_status_file_hash` :7717 | `file_hash(path)` | 逐字搬运 |
| `_registry_status_guard_generation` :7730 | `guard_generation(paths, guards)` | 逐字搬运 |
| `_registry_status_semantic_hash` :7742 | `semantic_hash(state)` | 逐字搬运 |
| `_registry_status_content_hashes` :7759 | `content_hashes(paths, workflow_fields)` | 逐字搬运；`_CONTENT_SYNC_WORKFLOW_FIELDS` 引用改参数，遍历为 `for k in workflow_fields` 裸形 |
| `_registry_status_guard` :8404 | `build_guard(paths)` | 逐字搬运；内部改调本模块 `file_hash` |
| `_registry_load_state` :777 | （保留原位，新体） | `_registry_face.registry_load()` 后转发 `_registry_status.load_state(state, why, _registry_weight_face_fwhy)` |

## 转发清单（split_gateway.py 保留同名 def，函数体单行转发）

- 新增模块级惰性 callable `_registry_weight_face_fwhy()`：`return _registry_weight_face()[1]`；`_registry_status_load_state` 转发注入 callable 本身（禁止预取）。
- `_registry_status_content_hashes` 转发裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体，不加外层括号）。
- `import registry_status as _registry_status`（紧邻 `registry_face` import）；两个 handler（`h_admin_registry_status`、`h_admin_registry_content_sync`）调用行零改动（diff hunk 集仅七 def 区＋import 行＋callable 段，无 handler hunk）。
- 新模块 import 闭集：`hashlib`、`json`、`os`、`registry_face`＋函数内局部 `yaml`；无 `split_gateway` import（代码面 grep 仅头注释提及）；无 `_CONTENT_SYNC_WORKFLOW_FIELDS` 代码面残留。

## 施工订正（两处，均在写域内、均以现读代码为准）

1. **callable 形制**：设计 §3.2 钉死 `weight_face_fn` 形制 `() -> fwhy`（单值）。初版新模块误写 `_face, fwhy = weight_face_fn()`（沿原体解包），惰性桩 degraded 态报 `TypeError: cannot unpack non-iterable NoneType`。已改 `fwhy = weight_face_fn()`，桩四态全过。
2. **转发别名**：初版 `import registry_status` 与转发调用 `_registry_status.` 命名不咬合（`NameError`），已改别名 import。另：批量替换后转发 def 与下一 def 间空行被吞，已补回两空行分隔（行结构与原制一致）。

## 惰性断言结果（计数桩经网关转发层 monkeypatch `_registry_weight_face`）

| 态 | 预期 | 实测 |
|---|---|---|
| unavailable（`state is None`） | 调用 0 次 | **0 次 PASS** |
| last_good_kept（`why` 含 last-good） | 调用 0 次 | **0 次 PASS** |
| degraded（`why` 非空） | 恰 1 次 | **1 次 PASS** |
| degraded（`last_rejections()` 非空） | 恰 1 次 | **1 次 PASS** |

桩落 `.scratch/TK-STRUCT-SPLIT-GW-G8-20261230-1/laziness_probe.py`（临时工作物，未入交付面）。

## parity 钉滚更（现读 HEAD 钉值为准现算）

- `split_gateway.py`：`5a24f0f8ef144aa1b76433bbaace535f3f0c6b1e` → `caf637612751c3bba88e5760db6c0a2150d4eb8c`（CRLF→LF 归一态；raw 态 `7eae054d12822fee98d74a3593bbe26bd3ceeabb` 随注）；注释链尾沿既有先例追加。
- `registry_status.py` 入 P0 应到集钉 `M-E`：`1efe78f5a974316134291ed80994865cb8ae6f86`（git hash-object 口径，raw/norm 双态一致，LF 工作面）；P0 计数 18 → 19，`STAGE` 注释同步。

## 守卫册结果（基线施工前四册同口径全绿，施工后复跑）

| 册 | 结果 |
|---|---|
| `selftest_comfy_split_parity.py` | **82 passed, 0 failed**（基线 78，+4 为新模块 P0/P1/P2 三格＋闭集格） |
| `selftest_registry_hash_content_sync.py` | **54 passed, 0 failed**（零改动，含 A-6eq 四态等值格） |
| `selftest_termdom_rename.py` | **232 passed, 0 failed** |
| `selftest_registry_consume.py` | **56 passed, 0 failed** |

## 探活

- 8080 `/health`：`{"ok":true}`（200）；`/comfy/admin/registry-status` 经 8080 代理返回 401（内核 key 闸先于路由，拆分前同口径，403/401 臂未变）。
- 8188 split_gateway 现场未监听（独立启动形制已标注 legacy 残壳，现场终态走内核 runtime）；registry-status 路由行为以 `selftest_registry_hash_content_sync.py` in-process 夹具（A-1/A-6eq 等）全绿对拍替代真机重启探活，未启动独立 8188 进程。8080 内核进程未重启（其代码未动）。

## grep 闭集自证

`_registry_status_` / `_registry_load_state` 全仓命中集 = 设计 §1.3 清单（转发 def＋调用点）＋测试钉两行（parity :896-903 注释链、hash 册 :568-578 A-6eq）＋新模块头注释＋parity 滚更注记；无新增调用点。`selftest_registry_hash_content_sync.py` 零改动（git diff 仅 `split_gateway.py`＋`selftest_comfy_split_parity.py`，新增 `registry_status.py`）。

## 未动面（红线确认）

G-9 面（`_decl_*` / `_weights_*` / `_condcache_*` / `_profile_*` / `_shape_gate`）、keyauth 面、handler 本体、配置、启动脚本、`.collab/` 未授权子域均零触。未自评 QA，未提交 git。

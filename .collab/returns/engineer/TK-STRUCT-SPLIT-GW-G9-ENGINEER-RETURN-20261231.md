# TK-STRUCT-SPLIT-GW-G9-20261231-1 工程师回流件

- 票号：TK-STRUCT-SPLIT-GW-G9-20261231-1（dispatch v1）
- 席位：工程师席（g9-split-eng）
- 基线 HEAD：`5607d82c626e8398970a92a4475401ba5a47ab49`（G-8 单提交）
- 结论：**施工完成待验收**——四枚纯函数叶外移至两新模块，`split_gateway.py` 同名单行薄转发，parity 滚更到位，守卫册/回归册抽跑见 §4；`selftest_bridgecid_gateface.py` G-B2b 一红为 HEAD 基线既有红（见 §4.3），本刀未引入。施工席未提交 git，停手等主理人裁定入链。

## 1. 两新模块清单

| 新模块 | 函数 | 来源 def（HEAD 行号） | 处置 |
|---|---|---|---|
| `plugins/comfy_split/shape_gate.py`（新建，LF） | `shape_gate(graph)` | `_shape_gate`（:1096-1123） | 函数体逐字搬运，docstring 逐字保留，签名/返回零变 |
| `plugins/comfy_split/weights.py`（新建，LF） | `weights_shape_ok(doc)` | `_weights_shape_ok`（:537-558） | 逐字搬运，签名零变 |
| 同上 | `internal_artifact_name(v, cache_dir)` | `_internal_artifact_name`（:599-608） | 逐字搬运 + `cache_dir` 形参注入（见 §2） |
| 同上 | `weights_extract(graph, cache_dir)` | `_weights_extract`（:611-630） | 逐字搬运 + `cache_dir` 形参注入；内部改调本模块 `internal_artifact_name` |
| 同上 | `MODEL_SUFFIXES` | `_MODEL_SUFFIXES`（:447） | 同值元组 `(".safetensors", ".ckpt", ".pt", ".pth", ".gguf")`；头注 :444-446 随定义一并删除 |

`_MODEL_KIND` 定义 :450-453 与头注 :448-449 原位保留。搬运经 AST 行号切片脚本执行（`.scratch/` 临时件已清理），新模块函数体除下述注入点外与原体逐字一致；`_weights_extract` docstring :613/:615 两处 `_MODEL_SUFFIXES` / `_MODEL_KIND` 字面随逐字搬运保留（明禁 (b) 改写），新模块代码体（def 签名与函数体语句）两字面零命中，`split_gateway.py` 内 `grep _MODEL_SUFFIXES` 仅剩 :516 既有注释行与 :590 转发 docstring 字面，定义已删。

## 2. 转发与注入登记

- 别名 import 两行紧邻 :102 `registry_status` 别名 import：`import shape_gate as _shape_gate_mod`、`import weights as _weights_mod`；四 def 改同名单行转发，def 名、行邻域、签名、docstring 零变（AST 校验：参数/ docstring 逐字恒等、函数体唯一一条 `return`）。
- **签名变更登记（两处，均须显式登记）**：
  1. `internal_artifact_name(v, cache_dir)`——新增 `cache_dir` 形参（G-8 `content_hashes` 参数化先例）；转发层裸传 `CACHE_DIR`，新模块内禁二次定义 `CACHE_DIR`（已核代码体零 `CACHE_DIR`，docstring 字面除外）。
  2. `weights_extract(graph, cache_dir)`——承接转发层注入，内部 `internal_artifact_name(s, cache_dir)` 裸传；转发层 `return _weights_mod.weights_extract(graph, cache_dir=CACHE_DIR)`，禁自造默认值。
- 调用点逐字不动：`_shape_gate` :1041/:5224；`_weights_extract` 9 处；`_weights_shape_ok` 唯一 :584（W2 走薄转发）；`_internal_artifact_name` 唯一调用点已随 `_weights_extract` 内迁新模块直调。转发层零全局预取、零状态读取。
- 新模块 import 闭集：`shape_gate.py` 零 import；`weights.py` 仅 `os`；二者均禁 import `split_gateway` / `env` / `plugin_declaration` / `registry_face` / `profile`（grep 闭集零命中）。

## 3. parity 滚更前后钉值

| 件 | 滚更前 | 滚更后 | 口径 |
|---|---|---|---|
| `split_gateway.py` | `caf637612751c3bba88e5760db6c0a2150d4eb8c` | `46ef4c7a75cf88b15d5647375f0445404d28c11f` | CRLF→LF 归一态现算；raw 态 `b4e98f38eb35b15016fe0d93c741a9d3a378b962` 随注双态并收 |
| `shape_gate.py` | （无） | `a1e199f55a874117eb7f5488f64982306f0b156d` | raw/norm 双态一致（LF 工作面），blade `M-E` |
| `weights.py` | （无） | `1de1821b3a6429137d85a0de02afd6e0435fc612` | raw/norm 双态一致（LF 工作面），blade `M-E` |

P0 应到集 **19 → 21 枚**（STAGE 计数注释随登）；`SIBLING_LEAVES` 由 `PINNED` 派生，未手工改白名单。施工前基线读数：HEAD `git show` 双态现算均为 `caf63761…`（票面 §② 随注的 raw `7eae054d` 为 G-8 中间态，HEAD blob 已归一为 LF 态）；termdom t20（:2530）/ t26（:3354）cond 钉基线以现读文件为准，本刀零改动该册。

## 4. 守卫册结果

- `selftest_comfy_split_parity.py`：**90 passed, 0 failed**（P0 应到集 21 枚、P1 钉全命中、P2 import 闭包零越界、P3a–P3d 全绿）。
- `selftest_termdom_rename.py`：**232 passed, 0 failed**，零钉滚更（t20/t26 cond 钉全绿）。
- `selftest_registry_consume.py`：**56 passed, 0 failed**。
- 回归册抽跑：`selftest_condcache_lookup_poison.py` 10/10 绿；`selftest_condcache_writeback.py` 14/14 绿；`selftest_condcache_writeback_decouple.py` 14/14 绿；`selftest_scalar_return.py` 30/30 绿（4 gated 沿册）；`selftest_te_sm_adapt_v2.py` 35/35 绿；`selftest_p5gate_samecard.py` 25/25 绿。
- `selftest_bridgecid_gateface.py`：**11 passed, 1 failed**（G-B2b `facade-bridge-` 命名空间引号字面计数）——**既有红，非本刀引入**：将写域三件 stash 退至 HEAD 基线（新模块删除）后独立复跑，同一 G-B2b 同形红（`defn=1 quoted=0`，`_BRIDGE_SUB_NS` 定义在 split_gateway.py:5007 本刀未触）。退栈后写域三件已由 HEAD 重新重建并复跑 parity 90/90、探针 ALL OK，未残留 stash。

## 5. 行为对拍结果（探针证据，`.scratch/` 件已清理）

- **HEAD 原体 vs 新模块同口径对拍探针**（旧体取自 `git show HEAD:` 原体，新体取工作树模块，`cache_dir` 同值注入双侧）：`shape_gate` 8 格（空图/全在场/缺键/非字符串/空串/非 dict/枚举序/bool）全一致；`internal_artifact_name` 8 格（`facade_` 前缀/缓存根/子目录/分隔符守卫 `facade_cache_other`/普通名/Windows 反斜杠路径/`..` 字面前缀）全一致；`weights_extract` 4 格（`.gguf` 宽口径、数组逐元素、`facade_` 与缓存根排除、去重、节点迭代序、非 dict 节点）全一致；`weights_shape_ok` 12 格拒因字面全一致。**ALL OK**。
- **in-process 夹具探活**（`COMFY_SPLIT_GUARD=1` + 临时 `GATEWAY_WORK`，`cwd=plugins/comfy_split` 直调真实 `split_gateway`，零端口绑定、零服务重启）：`_shape_gate` 缺 `class_type` 返回 `(400, {error: {message: 'graph node(s) without class_type', type: 'shape_error', code: 'missing_class_type'}, nodes: ['1']})` 与原体逐字段一致；在场返回 `None`；`_weights_extract` 含 `.gguf` 宽口径与 `facade_` 排除一致；`_internal_artifact_name` 三面（facade_/缓存根/普通名）一致；转发模块接缝在位。**ALL OK**。
- 探活口径诚实申报：**未做真机探活**。8188 独立形制未监听（`netstat` 仅 8080 在岗），8080 进程为未换件旧进程；票面 §③-9「若 8188 未监听属既有事实时以 in-process 夹具对拍替代，不得宣称真机探活」口径执行。本刀为纯函数搬运，`_weights_gate` / `_registry_gate` 准入面未触（AST 全 def 恒等校验：除四枚转发外其余 def 逐字恒等）。

## 6. 写域外改动声明

写域闭集内改动仅四件：新建 `plugins/comfy_split/shape_gate.py`、`plugins/comfy_split/weights.py`；`plugins/comfy_split/split_gateway.py`（四 def 转发 + import 两行 + `_MODEL_SUFFIXES` 定义与头注删除）；`tests/selftest_comfy_split_parity.py`（钉滚更 + 两新目入 P0 + STAGE 注释）。**未改**：21 枚留原地 def（含 C2/C4/C5 禁止转发面）、`split_rules.py`、handler、`gateway/` 任何文件、`selftest_termdom_rename.py` 及其余测试册、配置、启动脚本；未重启任何服务（8080/8787/1101/2001/3001/看门狗零触）；未提交 git。`.scratch/TK-STRUCT-SPLIT-GW-G9/` 临时探针脚本已清理，工作树仅余上述四件改动。

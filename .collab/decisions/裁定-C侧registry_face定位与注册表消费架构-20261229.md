# 裁定 · C 侧 `registry_face` 定位与注册表消费架构（REGFACE-RULING-20261229）

- 落件席：架构席（`registry-face-ruling-arch`）
- 日期：2026-12-29
- 性质：**架构设计定案**（五问逐项判词，结论先行）。append-only 新件，不覆写既有件。
- 纪律与写面：纯只读现读复核；零改生产代码／配置／申报面／测试件／GitHub，零进程操作，零 HTTP 提交，零 git 写。唯一写入＝本裁定件。
- 用户质疑原话：「所以 registry_face 是个非常鸡肋的东西吧，它相当于把实际的注册表给架空了。 C 侧的校验词表、容错粒度和错误透传。感觉这都是很奇怪的东西。」
- 前序件（只读引用，零改）：`C:/Work/Projects/token-ledger-proxy/.collab/architect/设计-注册表hash状态与全局统一内容同步-20261229.md`、`C:/Work/Projects/token-ledger-proxy/.collab/tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`、`C:/Work/Projects/token-ledger-proxy/.collab/evidence/REGISTRY-PATH-403-RUNTIME-INVEST-20261229.md`
- 读态规则：本文全部行号、代码事实、哈希由本轮独立现读取得；每条承重断言均附绝对路径＋行号锚点；无「施工席定夺」悬空句。

---

## 〇、结论先行（五问判词表）

| # | 问题 | 判词（定案） |
|---|---|---|
| Q1 | `registry_face` 定位 | **保留为「权威注册表直读腿」（主定位不变），在其上明确划出「C 侧渲染适配层」职责；不降级为纯薄适配层、不移除、不由 B 侧语义快照取代。** 用户的「架空」直觉对**三处机制**成立，对**这个文件本身**不成立：真正架空 B 权威注册表的是 `registry_face.py:76` 漂移词表＋`:254-258` 整份拒＋`split_gateway.py:788-791` 错误折叠，不是直读腿这个职责。 |
| Q2 | 校验词表单源 | **选「C 侧只做最小结构闸，语义校验权完全交还 B 侧」；删除 `_MODE_CLOSED` 语义闭集（不是把它扩围成含 `music` 的第二份词表），并将 `_FIELD_TYPES` 收窄为渲染安全最小结构闸。** 语义单源＝B 侧 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/registry.py:512` 及其 `_build` 全量校验；拒绝「同源导出／共享常量」（破上游只读零写白纸与 P2 import 闭集）。既有票 D-4 的「扩围 `_MODE_CLOSED`」仅可作为现网止血过渡，**不得作为单源终态**。 |
| Q3 | 容错粒度统一 | **按层定粒度：结构坏形＝整份拒（fail-closed＋last-good 保旧，不逐条跳过）；模板／资源坏形＝逐条拒（skip 并具名归因，不连坐其余条目）。两层统一在「同一归因出口＋同一 fail-closed 准入线」：消费层逐条 skip 必须令 `load_state` 降为 `degraded`，`_registry_gate` 对 `load_state != "ok"` 一律 403 拒发。** 明确否决「全量逐条跳过」，理由正是题中要防的「磁盘与 A 一致但装载失败」的假一致被逐条跳过掩盖，且会破 S5a／R1d／R8b 既有钉。 |
| Q4 | 错误透传与错误码 | **`declared_paths()` 返回 `(paths, why)` 二元结构不改**（兼容全部既有消费面与钉），新增 `declared_paths_ex()` 返回 `(paths, code, detail)` 把四类折叠拆开；403 主码按「申报侧族码 `registry_path_unset`（兼容）＋ 细分 `detail`，文件缺位／解析败／条目拒／权重面空／降级面各自具名码」闭集映射；`fwhy` 透传最小改动点＝`split_gateway.py:788-791`、`:5183-5185` 与 `:908-916`（`/comfy/generate` 同映射，禁两路分叉）；S1–S8 与 R5a 零改全绿。 |
| Q5 | 既有施工票裁定 | **需修订既有施工票 `TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md` 的「随票必要修复」（S-7／D-4）及相应验收格与状态契约，不另立票取代、亦非「足够」。** 两新接口的契约、鉴权、落位、回滚、部署窗全部成立；修订集中在「删闭集而非扩围」「双层粒度与 `degraded` 状态」「完整 403 码表」「status 一致性判据严格化」四项。 |

**一句话总判**：`registry_face` 不是鸡肋、也不该移除，它是 C 侧不可缺的「权威注册表直读＋渲染适配腿」；用户的质疑准确命中了它身上**复制并漂移的语义裁判权**，裁定即剥夺该裁判权（删 `_MODE_CLOSED`、统一归因与 fail-closed 线），保留直读与渲染职责，并**修订**既有施工票的随修条款落定，而非另立新票。

---

## 一、本轮独立现读基线（逐项复核，不盲信前序）

| # | 复核对象 | 现读结论 | 绝对路径＋行号锚点 |
|---|---|---|---|
| B-1 | C 侧直读腿 | 模块头白纸「零写、不转存、不转义」；载体＝`models.yaml ∪ models.local.yaml` 文件直读＋`(mtime_ns,size)` 守卫缓存；上游 RoundAbout 仓零写 | `C:/Work/Projects/token-ledger-proxy/gateway/plugins/comfy_split/registry_face.py:2-35`、`:30` |
| B-2 | 漂移词表 | `_MODE_CLOSED = ("image", "video", "audio")`；`_entry_shape_bad` 在 `:142-144` 对 `mode` 做闭集拒；`_FIELD_TYPES` 十一字段类型闸（集外键不拒） | `.../registry_face.py:64-76`、`:136-156` |
| B-3 | B 侧权威词表 | `mode not in {"image", "video", "audio", "music"}` 是 B 侧唯一 mode 闭集；`_build` 另做 workflow 存在性／JSON 可解析／非 UI workflow／params 类型与 choices/min-max／bindings 重复／`_validate_bindings`／`_validate_references` 全量语义校验 | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/registry.py:391-558`、`:511-513`、`:172-214`、`:716-743`、`:814-918` |
| B-4 | 现网 `music` 三枚 | RoundAbout HEAD `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`；`models.yaml` `mode: music` 出现在 `:801`（`ace-step-1.5-turbo`）、`:901`（`ace-step-1.5-turbo-ref`）、`:990`（`yue2-3b`）；sha256 `725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`（42763 B）；`models.local.yaml` sha256 `044243b6b3970c09500c52abc308c7c0d1f06b430f62dea6d593a6f7a90b0e59` | `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml:801,901,990`；`sha256sum` 现算 |
| B-5 | 整份拒链 | `registry_load()` 逐条目 `_entry_shape_bad`，一坏即 `raise ValueError` → `state=None, why="shape/parse rejected: ..."`；`last-good` 保旧在 `:272-274`；print-once 在 `:275-279` | `.../registry_face.py:205-281`、`:254-258`、`:272-274`、`:275-279` |
| B-6 | 逐条 skip 链 | `_registry_weight_face()` 逐条目 `template_for` 异常 `print`＋`continue`，不连坐其余条目；`face` 空才给 `wwhy`（`:766-770`）；`_registry_gate` 仅检查 `face is None`，完全未消费 `wwhy` | `C:/Work/Projects/token-ledger-proxy/gateway/plugins/comfy_split/split_gateway.py:736-771`、`:753-765`、`:766-770`、`:788-800` |
| B-7 | 403 折叠链 | `declared_paths()` 四类折叠为 `registry_path_unset`；`_registry_gate` 已取 `fwhy` 却硬编码 403 `registry_path_unset`；`_registry_h_generate` 把非 `registry_path_unset` 的装载 `why` 全折叠为 `not_in_registry`；`intake refused` 打印不含 `detail` | `.../registry_face.py:85-130`、`:98-102,103-105,106-108,128-129`；`.../split_gateway.py:788-791`、`:908-916`、`:5183-5185` |
| B-8 | B 侧无快照出口 | B 侧网关仅 `/v1/models` 回 `ModelCard(id=s.name, created=BOOT_TS)` 与 reload，无 `ModelSpec`／模板可序列化语义快照出口；`ModelSpec` 含 `Path` 与 `template: dict`、`vram.total_vram_gb()` 硬件相关态 | `.../ComfyUI-Roundabout/gateway/handlers.py:593,660`；`.../gateway/registry.py:217-253`、`:474` |
| B-9 | 既有设计与票 | 设计 D-4 与票 S-7 写「`_MODE_CLOSED` 扩围含 `music`」＋「`fwhy` 二档透传」；`registry-status` 一致性判据为「`load_state=="ok"` ∧ 字节 hash ∧ 语义摘要」 | `C:/Work/Projects/token-ledger-proxy/.collab/architect/设计-注册表hash状态与全局统一内容同步-20261229.md:36,39,113-122,228-235`；`.../tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md:88-91,97-106` |
| B-10 | 测试钉面 | `registry_path_unset` 钉在 `selftest_registry_consume.py:262-263,565-567` 与 `selftest_registry_sync.py:395-400`（后者还钉 `detail == "registry_path_unset"`）；last-good 坏形钉在 `selftest_registry_consume.py:241-251,674-689` 与 `selftest_registry_sync.py:370-386`；源哈希钉在 `selftest_comfy_split_parity.py:858,884`；路由闭集 18 枚钉在 `selftest_termdom_rename.py:187-212` | `C:/Work/Projects/token-ledger-proxy/tests/` 各册对应行 |

**基线一句话**：用户所见 403 不是「漏拉注册表」，而是 C 侧用一份比 B 旧且更窄的闭集（`registry_face.py:76` vs `registry.py:512`）在直读腿上做了语义终审，再用整份拒＋错误折叠掩盖了真因（`split_gateway.py:788-791`）。

---

## 二、问一：定位裁定（保留直读腿＋明确渲染适配层，不移除）

### 2.1 三案比较与定案

| 候选 | 裁定 | 理由（锚点） |
|---|---|---|
| 甲：保留为「权威注册表直读腿」 | **采纳（主定位）** | 8080 是编排进程，必须在提交 `POST /comfy/prompt`（`split_gateway.py:948-951 _intake_submit`）之前把注册语义渲染成完整图 JSON；B 侧三宿主（1101/2001/3001）的 `Registry` 在各自进程内，且无快照出口（B-8）。直读腿是 C 侧取得注册语义的唯一低耦合入口，模块头「零写、不转存、不转义」（`registry_face.py:2-35`）与 A 侧「C 侧无注册数据镜像副本」的架构约束（设计件票头③＝`TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md:17`）正由此成立。 |
| 乙：降级为「薄适配层」（仅翻译 B 侧快照） | **否决** | 前提不成立：B 侧无 `ModelSpec` 序列化状态出口（`handlers.py:593,660`）；若强造快照须改 B 上游仓，破 `registry_face.py:30` 上游只读零写白纸，且每次渲染／守卫换代新增一次跨进程 HTTP 依赖，违背分段模 fail-closed 准入原则（`split_gateway.py:781-782`）。 |
| 丙：移除并由 B 侧权威语义快照／状态出口取代 | **否决** | 同乙，且额外破坏：① 申报面零路径字面与 `declared_paths()`（`registry_face.py:85-130`）需另找落点；② 零 torch 下的 `vram_gb` 申报面档位替代（`registry_face.py:25-29,471-488`）无 B 侧对应物（B 用 `vram.total_vram_gb()`，`registry.py:474`）；③ 渲染后 `__REF` 守卫（`registry_face.py:578-599`）与 `references_unsupplied` 前拒（`split_gateway.py:841-855,918-930`）属 C 侧独有纵深防线；④ 宿主全Down 时准入失去本地 fail-closed 判断源。 |

**定案**：`registry_face.py` 定位为 **「权威注册表直读腿（文件直读）＋ C 侧渲染适配层」**；主定位不变，但**明令剥夺其语义裁判权**——它不得再以自持词表判定「哪条注册表条目合法」，只做「可直读、可渲染、结构未损」的最小保证。

### 2.2 现承担职责逐项归类（不可用 vs 冗余）

| 职责／函数（锚点） | 归类 | 论证 |
|---|---|---|
| `declared_paths()` `registry_face.py:85-130` | **C 侧不可缺** | 申报段 `registry_paths` 直读＋`models.local.yaml` 自动同源拼装＋`vram_gb` 取数；码面零路径字面；`h_admin_registry_sync:7462` 与新两接口共用名册。 |
| `_guard_key()` / `registry_load()` `registry_face.py:184-281` | **C 侧不可缺（守卫与缓存）** | `(mtime_ns,size)` 守卫热改下一读拍生效、零第二张镜像册、fail-closed 准入源（`split_gateway.py:747-749`）；但其中 `_entry_shape_bad` 的语义闭集部分属下表冗余。 |
| `_merge_local()` `registry_face.py:162-181` | **必要对表复刻（保留）** | 与 B `_merge_local_models`（`registry.py:618-659`）逐字同形：顶层键 local 浅覆盖、`models` 按名合并、同名条目 `{**base, **local}`。C 准入须对「三实例并集」而非单一 B 进程态取数（`split_gateway.py:753`），故不可直接以某宿主内存态替代；以 parity 钉锁同形。 |
| `_device_overrides()` `registry_face.py:379-410` | **必要对表复刻（保留）** | 对表 B `_load_device_overrides`（`registry.py:662-698`）；C 必须产出与 B 同字节的提交图（AC-1 同图一致，`registry_face.py:543-547`），否则宿主端覆盖会二次改写图。 |
| `resolve_workflow_path()` / `_template_raw()` / `template_for()` `registry_face.py:369-376,413-446` | **C 侧不可缺** | 绝对路径原样／`workflows.local/` 优先回落 `workflows/`（对表 B `registry.py:97-114,421-428`）；`_TPL_CACHE` 守卫缓存＋深拷贝防污染；C 需实材化完整 graph。 |
| `get_path` / `set_path` `registry_face.py:315-363` | **C 侧不可缺** | 对表 B `registry.py:287-335`，末跳必命中已存在键，保证注入语义零分叉；`build_graph` 直接消费。 |
| `normalize_bindings` / `param_binds_defaults` / `effective_defaults` / `capabilities_for` / `select_tier` / `build_graph` `registry_face.py:452-528,543-564` | **C 侧渲染不可缺（语义解释权须收窄）** | 对表 B `_parse_param_specs`、`_normalize_bindings`、`_build` 合并序、`build_workflow`（`registry.py:460-492,507-509,716-726,922-947`）。C 必须算出与 B 一致的默认与注入结果；其中 `normalize_bindings` 有意不收 `KNOWN_PARAMS`（`registry_face.py:493-494`）以守零翻译律，属**已知非对称**而非本 403 病灶，不补词表。 |
| `assert_no_ref_placeholder()` `registry_face.py:578-599` | **C 侧不可缺** | rev-REFWIRE 纵深守卫；C 侧无参考供给面（`split_gateway.py:841-855`），渲染后 `__REF*` 字面拦截落既有 500 `generate_render_failed`（`split_gateway.py:940-947`）；B 侧无对应纯件。 |
| `alias_index()` / `resolve_entry()` `registry_face.py:290-305,602-615` | **C 侧不可缺** | `/comfy/generate` 注册名＋别名解析与查询面 `_registry_rows`（`split_gateway.py:803-835,908-917`）；首见胜出不猜冲突。 |
| **`_MODE_CLOSED` / `_FIELD_TYPES` / `_entry_shape_bad`** `registry_face.py:64-76,136-156` | **冗余且越权（裁定剥除语义裁判权）** | 不参与渲染输出，只以自持闭集决定整份注册面是否可用；`_MODE_CLOSED` 与 B `registry.py:512` 漂移正是 403 根因；`_FIELD_TYPES` 只闸 11 字段类型，既不及 B `_build` 全量语义校验，又握有整面否决权，形成「校验比 B 浅、否决比 B 狠」的架空结构。 |

---

## 三、问二：校验词表单源方案（删闭集，语义权交还 B）

### 3.1 双源漂移精确证据

- C：`registry_face.py:76 _MODE_CLOSED = ("image", "video", "audio")` → `:142-144` 拒 `mode` 集外键 → `:254-258` 一坏即 `raise ValueError` → `:270-271` `why="shape/parse rejected: ..."`。
- B：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/gateway/registry.py:511-513` `mode not in {"image", "video", "audio", "music"}`（全仓唯一 mode 闭集，本轮 grep 复核）。
- 触发面：`models.yaml:801,901,990` 三枚 `mode: music`；`_entry_shape_bad` 按 YAML 字典序在 `ace-step-1.5-turbo-ref` 首次命中并整份拒（运行态控制台逐字行见 `REGISTRY-PATH-403-RUNTIME-INVEST-20261229.md:143`）。
- 非对称后果：B 宿主已按 `bcc79aa` 正常装载这三枚 music 条目，C 侧却整面不可用 — 即用户所谓「把实际注册表架空」的机制直证。

### 3.2 三案裁定

| 方案 | 裁定 | 理由 |
|---|---|---|
| 词表同源导出（从 B 生成词表供 C 读） | **否决** | 需在 B 上游仓落产物或跨仓读 B 源码，破 `registry_face.py:30` 上游只读零写白纸；且 B 语义校验不是纯词表，是 `_build`＋`_validate_bindings`＋`_validate_references`（`registry.py:391-558,729-743,814-918`）依赖模板文件的上下文校验，导出常量解决不了。 |
| 共享常量（C import B 侧 `gateway/registry.py`） | **否决** | 破 P2 import 闭集钉（`tests/selftest_comfy_split_parity.py:866-884` 明确 `registry_face.py` 仅 stdlib＋`yaml`＋兄弟叶惰性 import）；B 侧 `registry` 为包内相对 import（`registry.py:22-23`），C 侧零 torch 环境无法装载；且同仓不同进程部署路径不保证一致。 |
| **C 侧只做最小结构闸，语义校验权完全交还 B 侧** | **采纳** | 与「零写、不转存、不转义」白纸（`registry_face.py:2-35`）及 fail-closed 准入（`split_gateway.py:781-782`）自洽；消除第二判官，不再随 B 上游新增 mode 而漂移。 |

### 3.3 可落地单源机制（写死）

1. **删 `_MODE_CLOSED`**：`registry_face.py:76` 删除；`_entry_shape_bad` `:142-144` 的 `mode` 闭集分支删除。`mode` 语义权威唯一在 B `.../ComfyUI-Roundabout/gateway/registry.py:512`。C 侧不再因 `mode` 值拒绝任何条目。
2. **`_FIELD_TYPES` 收窄为「渲染安全最小结构闸」**（名称与语义同步改写，不再称「闭集形状闸」）：只保留会直接导致 C 渲染器崩溃／误注入的结构约束——顶层 mapping、条目 mapping、`workflow` 非空字符串、`bindings`/`defaults`/`params` 若在场须为 dict、`aliases` 若在场须为非空字符串列表、`capabilities` 若在场须为字符串列表、`references` 若在场须为 dict（保 `R8b` 非 dict 拒钉）。**不再以类型闸冒充 B 的 `ParamSpec.validate` 类型／choices／min-max 语义校验**（`registry.py:136-169,172-214`）。
3. **未通过 B 语义校验的条目如何被发现（不造第二词表）**：
   - B 侧宿主 `_build` 启动即拒（`registry.py:511-513,546-547`），且 B 的 `/v1/models` 与 reload 结果忠实反映其生效册（`handlers.py:593,660`）；C 侧不复制该结论，但通过 `GET /comfy/admin/registry-status` 暴露 `current_registry_sha256`＋`effective_semantic_sha256`＋`load_state`，让 A 侧把「C 磁盘／生效面」与「A 全局统一注册表（与 B 同源）」机械对拍。
   - 段别错误若真被 A 推入，B 侧在装载/请求期拒，不产生 C 侧静默架空。
4. **与 A 侧全局统一同步接口的关系（设计件 D-1/D-2、票 S-2/S-4）**：
   - `weight_registry`／`workflow_registry` 的语义真源归 A 侧全局统一注册表（与 B `registry.py:512` 同源，票头③「A 侧负责版本单调生成、内容真源与哈希声明」＝`TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md:18`）；C 侧 `POST /comfy/admin/registry-content-sync` 的「形状预检」（设计件 §3.4-5、票 S-4）**由「扩围后 `_entry_shape_bad`」改为「上述最小结构闸」**，不得让新接口成为漂移词表的第二个生产者。
   - `GET /comfy/admin/registry-status` 的一致性判据（设计件 §2.4）仍由字节 hash＋装载态＋语义摘要三合取承载，不新增 C 侧 mode 词表作为第四判据。
5. **过渡与终态关系**：既有票 S-7 的「`_MODE_CLOSED` 扩围含 `music`」只解决现网 3 枚 `mode: music` 的立即放行，属**过渡止血**；终态必须删闭集。若把扩围当定案，B 下次新增第 5 种 mode 时同一 403 必然复发。

---

## 四、问三：容错粒度统一（按层定粒度＋统一 fail-closed 状态面）

### 4.1 粒度冲突的实质与裁定

现读表明两处 skip 不在同一层：

| 层 | 现码 | 失败对象 | 裁定粒度 |
|---|---|---|---|
| 装载／结构层 | `registry_load():254-258` 一坏即 `raise ValueError` → `state=None`＋`:272-274` last-good | YAML 解析败、顶层非 mapping、条目结构坏形（`workflow` 缺位／`aliases` 非列表／`references` 非 dict） | **整份拒（fail-closed）＋ last-good 保旧，不逐条跳过** |
| 渲染／消费层 | `_registry_weight_face():753-765` 逐条 `template_for` 异常 → `print`＋`continue`，`:766-770` 仅 `face` 空才给 `wwhy` | 条目的 workflow 模板缺位／JSON 坏形／`device_weights` 节点不存在 | **逐条拒（skip 并具名归因，不连坐其余条目）**，但**必须上行 degraded 状态** |

**明确判词：坏条目（结构坏形）应整份拒；坏模板／坏资源应逐条拒。** 否决「把 `registry_load` 也改成逐条跳过」：① 逐条跳过正是题中要防的「磁盘与 A 一致但装载失败」假一致的制造机——A 侧只比对 `current_registry_sha256` 时会以为表已全量生效，而坏条目已被静默摘除；② 直接破 `tests/selftest_registry_consume.py:241-251` R1d、`:674-689` R8b、`tests/selftest_registry_sync.py:370-386` S5a 三处 last-good 钉，与既有票「S1–S8 零改全绿」冲突；③ 结构损毁（YAML 合并层坏形）不是条目级资源问题，整份 fail-closed 是正确安全线。

### 4.2 两层合流的统一状态机（写死）

在 `registry_face.py` 增 `last_rejections()` 读取面（消费层逐条 skip 与装载层拒因共用同一归因清单，不改 `registry_load()` 三元返回签名，不改 `_registry_weight_face()` 二元签名）：

- `load_state` 闭集扩为 **`ok | degraded | last_good_kept | unavailable`**（替代 `_sync_reload_state` 现三值 `split_gateway.py:7538-7545`，但 `h_admin_registry_sync` 的 S5a/S5b 回包语义保持兼容）：
  - `ok`：所有申报实例文件级解析成功 ∧ 结构零拒 ∧ 消费层逐条模板 skip 数 0 ∧ `effective_from == "file"`；
  - `degraded`：当前磁盘已装载出部分可用面，但存在逐条模板 skip 或某实例文件级拒而其余实例装载成功；`state` 非 None，`entry_rejections` 非空，`detail` 具名；
  - `last_good_kept`：当前磁盘整体拒载且回退至上一份合法面（`registry_face.py:272-274`），`effective_from == "last_good"`；
  - `unavailable`：`state is None`（含申报段缺位）。
- **fail-closed 安全线（写死）**：分段模准入闸 `_registry_gate`（`split_gateway.py:774-800`）由「仅 `face is None` 拒」改为「`load_state != "ok"` 一律拒发」。逐条 skip 只**保住好条目的可见性与坏条目的具名定位**，**不放行降级面**；否则 `_registry_weight_face` 的逐条 skip 会继续以 `not_in_registry` 朦胧拒发（`split_gateway.py:792-799`）而掩盖 degraded 事实。
- **last-good 保旧臂口径（写死）**：`registry_face.py:272-274` 原样保留，但保旧时 `why` 必含 `last-good` → `load_state="last_good_kept"`、`effective_from="last_good"`，**永不报 `ok`**；保旧面与磁盘字节 hash 分离呈现，A 侧不得据字节 hash 单独判一致。

### 4.3 `registry-status` 一致性判据重定义（在逐条 skip 下防假一致）

既有设计件 §2.4 三合取（`:113-120`）**保留为必要条件并加严 `ok` 定义**：

```
A 与 C 全局统一注册表一致  ⇔
    load_state == "ok"                 ← 新定义：零结构拒 ∧ 零逐条模板 skip ∧ effective_from == "file"
 ∧  rejection_count == 0 且 entry_rejections == []
 ∧  single_source_file == true 且 current_registry_sha256 == A_global_models_yaml_sha256
    （多源情形：所有实例 declared_paths[].models_sha256 均等于 A 全局表 sha256
     且 current_registry_sha256 等于多源规范摘要）
 ∧  (A 无 local 层期望 ∨ effective_semantic_sha256 == A_expected_merged_semantic_sha256)
```

`GET /comfy/admin/registry-status` 响应（设计件 §2.3 `:71-102`）**增三字段**：`rejection_count`（int）、`entry_rejections`（`[{"instance","name","reason","layer":"load|template"}]`）、`effective_from`（设计件已有，取值收紧为 `"file"|"last_good"|"none"`；`degraded` 时仍可为 `"file"` 但 `load_state != "ok"` 已足以阻断一致性判定）。**反例直证**：若 A 推送的 `models.yaml` 字节 sha 与 A 全局一致，但其中某条目 workflow 模板缺位，`_registry_weight_face` 逐条 skip 后状态为 `degraded`、`rejection_count >= 1`，A 侧公式判「不一致」，假一致被机械阻断。

---

## 五、问四：错误透传与错误码词汇

### 5.1 `declared_paths()` 四类折叠的拆分（返回结构不改）

现读 `registry_face.py:85-130` 四类成因全折叠为 `registry_path_unset`：① 申报件 `open/json.load` 异常（`:98-102`）；② `registry_paths` 非 dict（`:103-105`）；③ `instances` 非 list（`:106-108`）；④ 合法条目剔后为空／重复名清空（`:109-129`）。

**裁定**：
- **`declared_paths()` 返回结构不改**，仍为 `(paths, why)` 二元；`why` 对申报侧四因仍统一返回 `"registry_path_unset"`，以保 `registry_face.py:214-224`、`split_gateway.py:7462`、`tests/selftest_registry_consume.py:262-263,565-567`、`tests/selftest_registry_sync.py:395-400`（含 `detail == "registry_path_unset"`）全部既有钉零改。
- **新增 `declared_paths_ex()` 返回 `(paths, code, detail)`** 作为细归因唯一出口：`declaration_read_failed`（附异常摘要）／`registry_paths_section_missing`／`registry_paths_instances_invalid`／`registry_path_unset_no_valid_instance`；`declared_paths()` 即调用它并折叠 `why`。`_registry_gate` 与 `h_admin_registry_status`／`h_admin_registry_content_sync` 调 `declared_paths_ex()` 取 `code`/`detail`，`h_admin_registry_sync` 继续调 `declared_paths()` 保持 S5b 钉。

### 5.2 403 错误码闭集（`error`／`detail`／`unlock_ref`）

| 成因 | `error`（主码） | `detail` | `unlock_ref` | 既有钉 |
|---|---|---|---|---|
| 申报侧四因（读败／节缺位／instances 非法／无有效实例） | `registry_path_unset`（族码兼容） | `declared_paths_ex()` 的 `code`＋摘要；**注意 `h_admin_registry_sync` 的 S5b 仍须 `detail == "registry_path_unset"`** | `registry_path_declare` | R5a `selftest_registry_consume.py:565-567`、S5b `selftest_registry_sync.py:395-400` 零改 |
| 全部实例 models.yaml 缺位且无 last-good（`absent`，`registry_face.py:238-240,266-267`） | `registry_file_absent` | `fwhy`（含 `absent`） | `registry_register` | 新增 |
| YAML 解析失败／顶层非 mapping／local 非 mapping／`_merge_local` 坏形（`registry_face.py:241-252,270-271`） | `registry_parse_failed` | `(fwhy or "")[:240]` | `registry_register` | 新增 |
| 条目结构坏形／整份拒／last-good 保旧（`registry_face.py:254-258,272-274`） | `registry_load_rejected` | `(fwhy or "")[:240]`（含具名条目与拒因） | `registry_register` | 既有设计 D-4 方向，保留为主码 |
| 消费层逐条模板 skip／权重面空（`split_gateway.py:753-770`） | `registry_degraded` | 逐条 `entry_rejections` 摘要＋`wwhy` | `registry_register` | 新增（替代原 `_registry_gate` 忽略 `wwhy`） |
| 面有效但提交图权重不在册（`split_gateway.py:792-799`） | `not_in_registry` | 原 `weights` 数组零改 | `registry_register` | R4c 零改 |
| 带参考槽无供给面（`split_gateway.py:918-930`） | `references_unsupplied` | 原码零改 | 既有 | R9a 零改 |

### 5.3 `fwhy` 透传的最小改动点与 `declared_paths()` 同步裁定

1. **`split_gateway.py:788-791`**：`face, fwhy = _registry_weight_face()` 后，按 §5.2 映射表由 `fwhy`＋`last_rejections()`＋`load_state` 生成 403 体；`registry_path_unset` 分支保留现字面（保 R5a），其余分支不再折叠。
2. **`split_gateway.py:5183-5185`**：`intake refused` 打印补带 `detail` 摘要（唯一终端归因行），消除控制台 `(registry_path_unset: )` 空括号误归因（证据报告 `:144,152,208`）。
3. **`split_gateway.py:908-916`**：`_registry_h_generate` 的 `hit is None` 分支现仅按 `why == "registry_path_unset"` 二分，其余全折成 `not_in_registry`（`:912-913`）；须复用同一 §5.2 映射函数，保证 `/comfy/generate` 与 `/comfy/prompt` 两路归因一致。
4. **`_registry_entry_or_none`（`split_gateway.py:803-811`）与 `declared_paths()`（`registry_face.py:85-130`）**：签名零改；细归因由 `declared_paths_ex()` 与 `registry_face.last_rejections()` 旁供，避免改动 `h_admin_registry_sync:7462` 与夹具消费面。
5. **S1–S8 零改**：`h_admin_registry_sync`、`_SYNC_CONTENT_KEYS`（`split_gateway.py:7223,7436-7441`）、`400 content_not_accepted`、403/409/幂等、审计五键全不动；`_sync_reload_state`（`:7538-7545`）在旧接口回包中维持 `ok|last_good_kept|unavailable` 与 S5b `detail`，新 `GET /comfy/admin/registry-status` 使用 §4.2 四值状态机。

---

## 六、问五：对既有施工票的裁定与影响面

### 6.1 判词

**需修订** `C:/Work/Projects/token-ledger-proxy/.collab/tickets/TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1.md`（及设计真源 `设计-注册表hash状态与全局统一内容同步-20261229.md` 的对应条目）；**不另立票取代，亦非「足够」**。两新接口 `GET /comfy/admin/registry-status`、`POST /comfy/admin/registry-content-sync` 的契约、鉴权、落位、保护、回滚、审计与部署窗全部成立，无须推翻；必须修订的是「随票必要修复」S-7／D-4 与由此派生的状态／验收格。

### 6.2 票内必改清单（逐条对位）

| 既有条款（锚点） | 修订为 |
|---|---|
| 设计 D-4 `:39`、票 S-7 `:90`：「`_MODE_CLOSED` 扩围含 `music`」 | **删除 `_MODE_CLOSED` 与 `_entry_shape_bad` 的 `mode` 闭集分支**（§3.3）；`_FIELD_TYPES` 收窄为最小结构闸；扩围仅登记为过渡止血，非终态单源 |
| 设计 §3.4-5 `:177`、票 S-4 `:72`：「扩围后 `_entry_shape_bad` 全量形状预检」 | 改为「C 侧最小结构闸全量预检」，禁新接口成为第二词表生产者（§3.3-4） |
| 票 S-7 `:91`：二档 `fwhy` 透传 | 升级为 §5.2 完整 403 码表；增 `declared_paths_ex()`、`last_rejections()`；同步改 `split_gateway.py:5183-5185` 与 `:908-916` |
| 设计 §2.3 `:76,104`、票 S-2 `:51`：`load_state` 三值 | 扩为 `ok|degraded|last_good_kept|unavailable`，增 `rejection_count`、`entry_rejections`，`ok` 定义含零拒＋`effective_from=="file"`（§4.2／§4.3） |
| 票 A-4 `:100`、A-6 `:102` 验收格 | A-4 一致性公式加 `rejection_count==0 ∧ entry_rejections==[]`；A-6 坏形条目断言改为 `registry_load_rejected`＋`detail`，新增逐条模板 skip → `degraded`＋`registry_degraded` 格与「`music` 三枚无词表过闸」格 |
| 票 §写域 `:119`：`registry_face.py` 仅 `:76` 一行 | 扩为「`registry_face.py` 内删 `_MODE_CLOSED`、收窄 `_FIELD_TYPES`、增 `declared_paths_ex`／`last_rejections`／`degraded` 状态出口」，**仍零新增 .py 件**（保 parity P0 目录闭集 18 枚不动） |

### 6.3 影响面清单（写死）

| 维度 | 影响与处置 |
|---|---|
| 测试钉滚更 | ① `tests/selftest_comfy_split_parity.py:858`（`split_gateway.py` 源 sha）、`:884`（`registry_face.py` 源 sha）载荷后现算滚更，沿 CRLF→LF 归一态＋raw 双态并收先例；P0 目录闭集仍 18 枚、P2 import 闭集不变。② `tests/selftest_termdom_rename.py:187-212` 路由闭集 18→20（沿用既有票）。③ `tests/selftest_registry_consume.py:262-263,565-567` `registry_path_unset` 钉、**`:241-251` R1d 与 `:674-689` R8b last-good 钉、`:508-512` R4c `not_in_registry` 钉均零改**（本裁定保留结构坏形整份拒＋last-good，故三钉不破）；新增 `music` 三枚无闭集过闸正例与 `degraded` 格。④ `tests/selftest_registry_sync.py` S1–S8 **零改全绿**（含 `:238-247` `content_not_accepted`、`:395-400` S5b `detail == "registry_path_unset"`、`:370-386` S5a `last_good_kept`）。⑤ 新建 `tests/selftest_registry_hash_content_sync.py` 的 A-4/A-6 按 §6.2 滚更。 |
| 路由闭集 | 18→20：`GET /comfy/admin/registry-status`、`POST /comfy/admin/registry-content-sync`；`/comfy` 门前缀已覆盖（`plugin_declaration.json:7 route_prefixes`），**零扩申报面、零新监听套接字、内核 `collector_proxy.py` 零改**。 |
| 申报面零改 | `gateway/plugins/comfy_split/plugin_declaration.json`（`registry_paths:165-183`、`sync_caller_ips:184`、`route_prefixes:7`）一字不动；`admin.html`／`admin.js` 零改；RoundAbout 上游仓零写（`registry_face.py:30` 白纸保持）；三宿主 1101/2001/3001 零改码零重启。 |
| 部署门窗与 8080 重启次数 | **仍只需单杀 8080 一次**（路由注册在 `_build_app()` `split_gateway.py:7648-7653` 启动时一次构建，进程内 `registry_face` 改动亦无热加载；设计件 §6.1、票 §部署硬门成立）；不杀看门狗、不杀三宿主；须空闲窗执行。重启后 `_SYNC_HIGHEST_VERSION` 复位、守卫缓存清空、读盘自愈；放行前以 `GET /comfy/admin/registry-status` 验 `load_state=="ok"` ∧ `rejection_count==0` ∧ `current_registry_sha256 == 725ab5b3…`（B-4 现算值）。 |
| 401/403 与 S1–S8 回归面 | 内核 key 闸 401 先于路由、handler UA∧IP 合取 403 `caller_not_pool_gateway`（`split_gateway.py:7474-7498`）、旧接口闭集与 `_SYNC_CONTENT_KEYS` 零改；既有拒放词汇 `not_in_registry`／`references_unsupplied`／`caller_not_pool_gateway` 零改；新增码仅作用于装载失败与降级面。 |

---

## 七、边界约束与自证

- **禁动面**：`gateway/collector_proxy.py`、`gateway/keyauth.py`、`gateway/gate_registry.py`、`gateway/plugin_bootstrap.py`、`gateway/plugin_registry.py`、`gateway/hook_registry.py`、`gateway/plugins/comfy_split/plugin_declaration.json`、`plugin_declaration.py`、`gateway/plugins/comfy_split/admin/*`、`gateway/models/` 实体与 `extra_model_paths.yaml`、`docs/`、`.archive/`、`audits/`、RoundAbout 上游仓源码与 git 元数据、任何权重二进制、三宿主进程与配置——本裁定零触碰。
- **未决观察项（非阻塞）**：`normalize_bindings` 对 `KNOWN_PARAMS` 的有意不筛（`registry_face.py:491-504` vs `registry.py:716-726`）为已知零翻译律下的语义非对称，不在本票扩词表；`comfy-A/B/V6` 与 `D/T/V` 命名债、 `_SYNC_HIGHEST_VERSION` 跨重启复位、双 IP 账同步继续沿既有票 OBS-1/2/3 另案。
- **自证**：本轮零改生产代码／配置／申报面／测试件／GitHub，零进程操作，零 HTTP 提交，零 git 写；唯一写入＝本新落盘裁定件（append-only，无覆写既有件）。全部承重断言已附绝对路径＋行号锚点，结论无模棱两可项。

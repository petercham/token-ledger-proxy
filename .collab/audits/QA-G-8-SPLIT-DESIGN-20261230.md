# QA 盲审：G-8 设计件与施工票（registry 状态/哈希面外移）

- 席位：QA 席（沈得严，`g8-split-design-qa2`）；性质：盲审，只审设计与票面，不施工、不改文件、不提交 git。
- 待审件：设计 `.collab/architect/G-8-split-gateway-registry-design-20261230.md`（139 行）；票 `.collab/tickets/TK-STRUCT-SPLIT-GW-G8-20261230-1-dispatch-v1.md`（47 行）。
- 现读基线：`plugins/comfy_split/split_gateway.py`（9,054 行）、`plugins/comfy_split/registry_face.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_registry_hash_content_sync.py`（行号均为本席现读，`git grep` 全仓复核）。
- 判词归属：本件为 QA 审计结论件，落 `.collab/audits/`；判词按 QA 纪律由签字席归口，本件给出审计判词与必改清单，终签归主理人。

G8-DESIGN-QA: FAIL-带必改

## 判词骨架

- 总评：家族盘点（§1.1/§1.2/§1.3）、耦合定性（§2）、写域闭集、G-9 排除、验收口径（parity＋守卫册全跑＋探活＋出界即停＋回滚）六面现读全部吻合，设计方向成立；但有 **2 项必改**未闭合，施工前必须订正（逐条见下），订正后可重审放行。
- 必改 1：`fwhy` 预取破坏原 `:7711` 惰性调用语义——设计 §3.3 转发片段与票 §③-3 要求无条件先调 `_registry_weight_face()`，而原函数在 `state is None` / `last-good` 两条早返路径根本不调它；预取会提前触发 `note_template_rejections()` 副作用写共享拒因清单与 print-once 归因，与「调用顺序逐字保持」自相矛盾。须改惰性：转发 def 保留两条早返守卫（或注入惰性 callable），`_registry_load_state` 新体同理。
- 必改 2：设计 §3.2 `content_hashes` 传参记为 `(_CONTENT_SYNC_WORKFLOW_FIELDS,)`（元组再包一层），与 §3.3「handler 零改动、转发补传常量」自相矛盾；按字面实现将使 `for k in workflow_fields` 遍历到内层元组、`decl` 恒空、`workflow_registry_sha256` 静默漂移。须订正为转发 def 裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`、handler 零改动一条口径，删去再包括号记法。
- 观察项（不阻断，见 §观察项）：parity 锚点 `:895-909` 与引用的中间态钉值 `676c6626…` 已陈旧（现行 HEAD 钉在 `:942`、值 `5a24f0f8…`），但两件均已写「现读 HEAD 再滚更」护栏；设计 §④-5 ④ grep 闭集表述漏测试钉（票 §④-3 表述正确）；`_registry_load_state` 新体未明文写出；§④-5 与 §② 单提交入链授权主体表述有张力。

（逐项证据见下节，证据行号全部现读。）

## 逐项证据

### 1. 家族成员齐全——通过（§1.1 逐 def 比对）

现读 `grep ^def _registry_status_|^def _registry_load_state` 命中 7 个 def，与设计 §1.1 七行逐一吻合（现读行号）：

| # | def | 现读行号 | 设计 §1.1 | 核对 |
|---|---|---|---|---|
| 1 | `_registry_status_load_state(state, why)` | :7701 | :7701-7714 | ✓（体至 :7714） |
| 2 | `_registry_status_file_hash(path)` | :7717 | :7717-7727 | ✓（体至 :7727） |
| 3 | `_registry_status_guard_generation(paths, guards)` | :7730 | :7730-7739 | ✓ |
| 4 | `_registry_status_semantic_hash(state)` | :7742 | :7742-7756 | ✓ |
| 5 | `_registry_status_content_hashes(paths)` | :7759 | :7759-7804 | ✓（体至 :7804） |
| 6 | `_registry_status_guard(paths)` | :8404 | :8404-8414 | ✓（体至 :8414） |
| 7 | `_registry_load_state()` | :777 | :777-786 | ✓（体至 :786） |

无漏报、无错报；无第八个 `_registry_status_*` def（grep 全命中集即此七行＋引用点）。设计 §1.2「三个非连续段」亦现读吻合：段 A :7701-7804 连体；段 B `h_admin_registry_status` :7807；段 C `h_admin_registry_content_sync` :8048；段 D `_registry_status_guard` :8404 孤立于 handler C 之后。`_registry_weight_face` 现读 :736、`_registry_gate` :824，与设计引用一致。

### 2. 两个 async handler 留原地——成立（但见必改 1 的转发层问题）

- `h_admin_registry_status`（:7807-7882）调成员 1（:7854）、2（:7834-7835）、3（:7871）、4（:7874）、5（:7881）；另调 `_content_sync_caller_ok`（:7818）、`_registry_face.declared_paths_ex()`（:7820）、`registry_load()`（:7821）、`last_rejections()`（:7869）、`_sync_effective_names`（:7883/:7886）、`_SYNC_HIGHEST_VERSION`（:7825/:7873）——与设计 §1.3 逐条吻合。
- `h_admin_registry_content_sync`（:8048-8401）：`global _SYNC_HIGHEST_VERSION, _CONTENT_SYNC_LAST_CONTENT`（:8058）、成员 5（:8197）、3（:8207）、6（:8208）、2（:8388）、3（:8395）、6（:8396）——吻合；另调 `_content_sync_*` 全套、`_admin_audit_row`（:8065）、`_sync_key_fp`（:8064）、`env.work_dir()` 等网关运行期状态，留原地成立。
- 路由注册现读 :8557-8559（`add_get`/`add_post` 两行），与设计 §3.3 引用吻合；handler 依赖 `web`（:63）、`_CONTENT_SYNC_LOCK`（:7657）等，薄转发保住 handler 零改动成立——**前提是转发层本身行为等价**，此前提被必改 1 破坏（见下）。

### 3. 耦合处置——弱耦合与强耦合定性属实，但注入方案有缺口（必改 1）

- `_registry_status_load_state` 现读 :7701-7714：`:7711 _face, fwhy = _registry_weight_face()` 位于两条早返（`state is None` → "unavailable" :7708-7709；`"last-good" in why` → "last_good_kept" :7710-7711）**之后**，`:7712` 调 `_registry_face.last_rejections()`。`_registry_weight_face`（:736-774）现读确认读模块全局 `_REG_FACE`（定义 :712，写回 :771，`global _REG_FACE` :746）并调 `_weights_extract`（:769）、`_registry_face.template_for`（:759）、`_registry_face.note_template_rejections`（:772）——设计 §2.1「强耦合」定性属实，`_registry_weight_face` 随行禁止成立。
- `_registry_status_content_hashes` 现读 :7759-7804：局部 `import yaml` 在 :7773；模块常量 `_CONTENT_SYNC_WORKFLOW_FIELDS` 定义 :7663-7664，引用仅两处：:7780（本函数）与 :8009（`_content_sync_build_models_text`）。设计 §2.1「弱耦合」定性属实。
- 注入参数方案覆盖：`_REG_FACE` 所有权留原地（§3.4-1）、`last_rejections()` 新模块直调同名单源（§3.4-2）、常量参数注入（§3.4-3）——三点闭集覆盖全部耦合点，无遗漏的隐性依赖（家族 def 无模块级常量、无导入副作用；新模块 import 闭集 `hashlib/json/os/yaml/registry_face` 与现读家族体所需 stdlib 吻合）。
- **但注入实现有缺口（必改 1）**：设计 §3.3 转发片段（:100-102）与票 §③-3（:31）要求转发 def **无条件**先调 `_registry_weight_face()` 取 `fwhy` 再注入。原函数 :7711 的调用是**惰性的**：`state is None` 或 `last-good` 时根本不调 `_registry_weight_face()`。预取将提前触发其副作用：`_registry_face.note_template_rejections(skips)`（registry_face.py:163-173，每次换代清除并重写共享 `_LAST_REJECTIONS` template 层清单）与 `print("[gateway] registry weight face degraded…")`（split_gateway.py:771-773，print-once 归因限频以 `_REG_FACE` 换代天然限频）。即 unavailable/last_good_kept 两态下，转发版会多做一次权重面重算、多写一拍拒因清单、多刷一遍归因行，违背设计 §3.4-1 自述的「调用顺序与原 :7711 语义逐字保持」与 §④-5 ⑤「`fwhy` 调用序与原 :7711 不一致即出界」。且 `_registry_load_state` 新体（§3.3 :90）同样写成无条件 `fwhy` 预取，但该函数在 `:786` 直接转发，`state`/`why` 由它自己先取（:785），两条早返守卫同样被破坏。
- `note_template_rejections` 的副作用面还影响 §2 结论：「薄转发策略能否保住行为等价」——仅当转发保持惰性时成立；无条件预取在 ok/degraded 态下因 `_REG_FACE` 守卫命中零重算而看似等价（守卫命中时 :764-765 直接返回缓存，`note_template_rejections` 不执行），但换代拍上（guard 变）转发版与原版的调用次数不同（转发版先取一次、原版在早返时不取）。验收 A-6eq 四态等值格无法检出此差（两调用同态、守卫恒定），故须在设计层订正，不能靠测试兜底。

### 4. 引用面闭合——通过（全仓 grep 三文件闭集）

`git grep -E '_registry_status_|_registry_load_state' -- '*.py'` 全命中集仅三文件：`plugins/comfy_split/split_gateway.py`（24 行）、`tests/selftest_comfy_split_parity.py`（:896-903 注释链）、`tests/selftest_registry_hash_content_sync.py`（:568-580）。无其他 `.py` 引用（grep 退出码 1 证无第四文件）。split_gateway.py 内引用行号与设计 §1.3/§3.3 清单逐一比对：:786、:845、:7796、:7834、:7835、:7854、:7871、:7874、:7881、:8197、:8207、:8208、:8388、:8395、:8396、:8408、:8409，全部在列，无漏报。设计 §④-5 ④ 的 grep 闭集表述「≠ 本设计 §1.3 清单」遗漏测试钉两行（§1.3 未列测试引用），票 §④-3 表述为「转发 def＋调用点＋测试钉」正确——以票面为准，见观察项。

薄转发保留同名策略使测试钉零改动成立，现读验证：A-6eq（:575-576）直调 `cg._registry_load_state()` 与 `cg._registry_status_load_state(*rf.registry_load()[1:])`，转发 def 保留同名同签名即零改动；parity :896-903 注释链钉的是 `split_gateway.py` 文件哈希（现行钉值见 §6），与 def 名无关。成立。

### 5. 票面四字段与写域——通过

- 四字段齐全：① 目标（:9-11）、② 写域闭集（:13-22）、③ 边界约束（:24-35）、④ 验收与灰度判据（:37-43）。
- 写域仅含新建 `registry_status.py` 与 `split_gateway.py` 转发改动（另含 parity 钉滚更、`selftest_registry_hash_content_sync.py` 零改动预期——与设计 §④-1 一致）；G-9 内容（`_decl_*`/`_weights_*`/`_condcache_*`/`_profile_*`/`_shape_gate`/`split_rules.py`）在 ① 与 ② 明确排除。
- 验收口径含 parity 测试＋守卫册全跑（④-1：hash_content_sync、parity、termdom、registry_consume 四册）＋真机探活（④-2：registry-status 逐字段对拍＋403 臂＋split_switch 准入面）＋出界即停（④-4 六条）＋回滚（④-5 `git revert` 单提交）。
- **注**：票 §②（:22）「施工席只落工作树改动＋回流件，单提交入链由主理人裁定后执行」与 §④-5（:43）「施工席单提交入链」主体表述有张力；设计 §④-6（:123）亦写「施工席须单提交入链」。入链主体应统一为「主理人裁定后执行、施工席不自行提交」口径（QA 红线同样禁施工席自提交）。见观察项。

### 6. 未决项——命名已裁定无残留；parity 锚点陈旧但护栏在位

- 命名裁定：设计 §⑤-2 与票 §③-7 均已落主理人 2026-12-30 裁定（去前缀拟名 `file_hash`/`guard_generation`/`semantic_hash`/`build_guard`/`content_hashes`/`load_state`，禁止两种命名并存），无「待裁定」残留。
- parity 中间态：设计 §④-1（:118）引用的钉值 `676c6626ea83ba37b486ebe8a27a570ae68f7599` 与锚点 :895-909 已陈旧——现读 HEAD 钉值在 `tests/selftest_comfy_split_parity.py:942` 为 `5a24f0f8ef144aa1b76433bbaace535f3f0c6b1e`，其注释链已滚经 REV-DATA-DISSOLVE 随修（:932-941）。但设计 §④-1 与 §⑤-3、票 §未决项（:47）三处均已写「须先现读 HEAD 钉值再滚更、禁止照抄中间态值」，口径可执行，属陈旧引用而非错误口径；施工席按护栏执行即可。`registry_status.py` 入 P0 应到集钉 `M-E` 的现算口径亦在位（设计 §④-1、票 §②）。

## 必改清单（逐条：问题＋证据行号＋修改要求）

### 必改 1：`fwhy` 注入必须保持 `:7711` 的惰性调用语义（行为等价缺口）

- 问题：设计 §3.3 转发片段与票 §③-3 要求转发 def 无条件先调 `_registry_weight_face()` 取 `fwhy` 再注入；原函数 `:7711` 的调用在 `state is None` 与 `last-good` 两条早返之后，预取会提前触发权重面重算与共享拒因清单副作用，破坏「逐字保持调用序」承诺。`_registry_load_state` 新体（设计 §3.3 :90）同样无条件预取，同病。
- 证据：`split_gateway.py:7708-7712`（早返在先、`_registry_weight_face()` 在后）；`:746` `global _REG_FACE`、`:771` 写回、`:772` `note_template_rejections(skips)`、`:771-773` print-once 归因；`registry_face.py:163-173` `note_template_rejections` 清除并重写 `_LAST_REJECTIONS` template 层（共享状态）；设计 §3.4-1（:111）「调用顺序与原 :7711 语义逐字保持」与 §④-5 ⑤（:122）出界条件自相矛盾；票 §③-3（:31）「调用序与原 :7711 逐字保持」与同段无条件预取自相矛盾。
- 修改要求：二选一落设计＋票 §③-3 唯一口径——(a) 转发 def 保留两条早返守卫（`state is None`→"unavailable"；`"last-good" in (why or "")`→"last_good_kept"），仅在进入 degraded 判定前调 `_registry_weight_face()`；新模块 `load_state` 签名同步改为接收惰性 callable（`weight_face_why` 为可调用对象）或在新模块内保留早返并把 `_registry_weight_face` 调用点注入为 callable；(b) 或新模块 `load_state` 接收 `weight_face_fn` callable，调用方在早返之后才调用它。`_registry_load_state` 新体同样适用。订正后须在设计 §3.4-1 与票 §③-3 显式写出「早返两态零调 `_registry_weight_face()`」判据，并把 §④-5 ⑤ 的出界条件改为可机械检验的「unavailable/last_good_kept 态下 `_registry_weight_face` 调用计数为零」。

### 必改 2：`content_hashes` 参数传法记法自相矛盾（`:80` 再包括号错误）

- 问题：设计 §3.2（:80）写调用方传 `(_CONTENT_SYNC_WORKFLOW_FIELDS,)`（外层再包一元组），而 §3.3（:105）写「`_registry_status_content_hashes` 转发补传 `_CONTENT_SYNC_WORKFLOW_FIELDS`」且 handler 零改动。若按 §3.2 字面实现，`content_hashes` 内 `for k in workflow_fields` 遍历到的是内层元组元素（即 `("workflow", "bindings", …)`），`{k: cfg[k] for k in workflow_fields if k in cfg}` 恒为空 dict，`workflow_registry_sha256` 静默漂移为 `sha256("{}")`，回包字段在位但值错，守卫册 A 类断言可能漏检（content hash 仅在 handler 回包面核对）。
- 证据：设计 :80 与 :105 两处表述冲突；`split_gateway.py:7780` 现读 `for k in _CONTENT_SYNC_WORKFLOW_FIELDS`（裸元组）；票 §③-2（:29）写「仅把 `_CONTENT_SYNC_WORKFLOW_FIELDS` 引用改为参数」未写再包括号——票面正确，设计 §3.2 记法错误。
- 修改要求：设计 §3.2（:80）删去再包括号，统一为「转发 def 裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体），handler 调用行零改动」；票 §③-3 增补一句同口径钉死（转发补传为裸元组、禁止再包一层），并在 §④-3 grep 自证中增一条「施工后 `registry_status.py` 内 `workflow_fields` 遍历点为 `for k in workflow_fields` 裸形」可检项。

## 观察项（不阻断，随订正一并吸收即可）

1. 设计 §④-5 ④（:122）grep 闭集表述漏测试钉两行（parity :896-903、hash_content_sync :568-580 注释链），§1.3 未列测试引用；票 §④-3（:41）表述正确（「转发 def＋调用点＋测试钉」），以票面为准，建议设计订正时同步。
2. 设计 §④-1（:118）parity 锚点 `:895-909` 与引用钉值 `676c6626…` 已陈旧（现行 HEAD 钉在 `tests/selftest_comfy_split_parity.py:942`，值 `5a24f0f8…`）；护栏「现读 HEAD 再滚更」已在位，建议订正时刷新锚点引用至 :942 与现行注释链尾。
3. 设计 §3.3（:90）`_registry_load_state` 新体未明文写出早返与 `fwhy` 注入的完整形制（仅写「同形」）；随必改 1 订正时一并明文化。
4. 单提交入链主体表述张力：票 §②（:22）「单提交入链由主理人裁定后执行，施工席只落工作树改动＋回流件」与票 §④-5（:43）、设计 §④-6（:123）「施工席须单提交入链」不一致；统一为「主理人裁定后执行，施工席不自行提交 git」。
5. 设计 §3.3 取舍说明（:107）称转发层「为保旧调用方（尤其测试 A-6eq 直调 `cg._registry_status_load_state`）零改动」，现读确认 A-6eq（`tests/selftest_registry_hash_content_sync.py:575-576`）确有此直调，表述属实，无需订正。

## 结论重申

G8-DESIGN-QA: FAIL-带必改

必改 2 条（`fwhy` 惰性注入、content_hashes 传参记法），订正后可重审放行；家族盘点、handler 留原地定性、耦合定性、引用面闭合、票面四字段与写域、命名裁定与 parity 护栏六面已通过，现读证据如上。QA 席只读审查，未改任何代码/票/设计件，未提交 git。

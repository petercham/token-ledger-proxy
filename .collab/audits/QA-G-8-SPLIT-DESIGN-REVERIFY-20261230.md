# QA 复审：G-8 设计订正（registry 状态/哈希面外移）

- 席位：QA 席（沈得严，`g8-split-design-reverify`）；性质：只审设计与票面订正，不施工、不改代码/票/设计件、不提交 git。
- 待审件：设计 `.collab/architect/G-8-split-gateway-registry-design-20261230.md`（150 行）；票 `.collab/tickets/TK-STRUCT-SPLIT-GW-G8-20261230-1-dispatch-v1.md`（47 行）。
- 首轮结论：`.collab/audits/QA-G-8-SPLIT-DESIGN-20261230.md`（FAIL-带必改 2 条＋观察项 5 条）。
- 现读基线：`plugins/comfy_split/split_gateway.py`（9055 行，HEAD `41c11ec`）、`tests/selftest_comfy_split_parity.py`、`tests/selftest_registry_hash_content_sync.py`；全部证据行号为本席本次现读，非采信架构席自述。
- 判词归属：本件为 QA 复审审计结论件，落 `.collab/audits/`；终签归主理人。

G8-DESIGN-REVERIFY: PASS

## 复审结论

首轮两项必改与四项观察项（观察项 5 首轮已判定属实无需订正）全部真闭合；回归抽查未发现订正引入的新错。判词：**PASS**，无必改。施工放行前注记见文末（非必改）。

## 逐项证据

### 必改 1：`fwhy` 惰性注入——真闭合

- 原体现读：`split_gateway.py:7701-7714` 两条早返（`state is None` :7706-7707；`"last-good" in (why or "")` :7708-7709）在 `_registry_weight_face()` 调用（:7711）**之前**，`last_rejections()` 在 :7712。`_registry_weight_face`（:736-774）确认写回 `_REG_FACE`（:771，`global _REG_FACE` :746）、调 `note_template_rejections(skips)`（:770）、print-once 归因（:772-773）——预取副作用面属实，订正方向对症。
- 设计订正落位：§3.2 表行 `load_state(state, why, weight_face_fn)`（设计 :81）声明第三参为可调用对象 `() -> fwhy`，新模块内部「在两条早返之后才调用它取 `fwhy`」，并明文「禁止调用方预取 `fwhy` 再传值」；§3.3 转发片段（设计 :103-111）新增模块级惰性 callable `_registry_weight_face_fwhy`（`return _registry_weight_face()[1]`），`_registry_status_load_state` 转发只注入 callable 本身（:110-111），无预取行；`_registry_load_state` 新体（设计 :90-96）明文化为 `registry_load()` 后转发同 callable，注记「两早返态不调用 `_registry_weight_face()`」。票 §③-2（:30）、§③-3（:31）同口径同步，无预取残留表述。
- 机械可检验性：设计 §3.3 惰性验收断言（:116）与票 §③-3（:31）、§④-3（:42 出界条件⑥）钉死「unavailable / last_good_kept 两态下 `_registry_weight_face` 调用计数为零（`note_template_rejections` 与 print-once 归因零触发），仅 degraded 判定前恰调一次——施工席须以计数桩自证」。计数桩为机械可执行的断言形制（桩注入计数、跑四态、比计数），不依赖目测；与原体早返顺序逐一对应。闭合。

### 必改 2：`content_hashes` 裸传元组——真闭合

- 原体现读：`split_gateway.py:7779-7781` 遍历为 `for k in _CONTENT_SYNC_WORKFLOW_FIELDS` 裸形（常量定义面首轮已核 :7663）；再包括号传参将使遍历落内层元组、decl 恒空，首轮判读属实。
- 设计订正落位：§3.2（:80）已删再包括号，声明签名类型「元组本体 `tuple[str, ...]`，遍历点为 `for k in workflow_fields` 裸形」，并明文「转发 def 裸传 `_CONTENT_SYNC_WORKFLOW_FIELDS`（元组本体，不加外层括号），两个 handler 调用行零改动」；§3.3（:114）转发层同口径重复钉死。票 §③-2（:29）同口径；票 §④-3（:41）增可检项「新模块内 `workflow_fields` 遍历点为 `for k in workflow_fields` 裸形（禁止再包括号传参）」。
- 残留 grep：对 `.collab/` 全文搜 `(_CONTENT_SYNC_WORKFLOW_FIELDS,)` / `(_CONTENT_SYNC_WORKFLOW_FIELDS...)`，唯一命中为首轮审计件自身引述（`QA-G-8-SPLIT-DESIGN-20261230.md:14`、:79），订正两件零残留。闭合。

### 观察项吸收核对——全部闭合

1. **parity 锚点刷新**：现读 `tests/selftest_comfy_split_parity.py:942` 钉为 `"split_gateway.py": ("5a24f0f8ef144aa1b76433bbaace535f3f0c6b1e", "M-E")`，注释链尾 :935-941 为 REV-DATA-DISSOLVE 随修。设计 §④-1（:129）、§⑤-3（:140）与票 §未决项（:47）三处均已刷新为锚点 :942、钉值 `5a24f0f8…`、链尾 :935-941，并保留「须现读 HEAD 钉值再滚更、禁止照抄旧中间态值」护栏。吻合现场。
2. **grep 闭集补齐测试钉**：设计 §④-5 ④（:133）已补「＋ 测试钉两行：`tests/selftest_comfy_split_parity.py:896-903` 注释链、`tests/selftest_registry_hash_content_sync.py:568-580` A-6eq 注释链」。现读两测试文件 grep 命中集与之逐一吻合（parity :896-903 注释链、hash_content_sync :568-578 含直调 :575-576）。票 §④-3（:41）同口径。
3. **`_registry_load_state` 新体明文化**：设计 §3.3（:90-96）已明文写出新体代码与惰性注记（见必改 1 段）；票 §③-3（:31）同步明文。
4. **单提交入链主体统一**：设计 §④-6（:134）、票 §②（:22）、票 §④-5（:43）三处统一为「施工席落工作树改动＋回流件，单提交入链由主理人裁定后执行，施工席不自行提交 git」。grep「施工席须单提交入链 / 施工席单提交」在两件中零命中（唯一命中为首轮审计件引述）。闭合。

### 回归抽查（订正未引入新错）

- 家族七 def 行号现读复核：`grep ^def _registry_status_|^def _registry_load_state` 命中 :777、:7701、:7717、:7730、:7742、:7759、:8404，与设计 §1.1 七行逐一吻合；无第八个 `_registry_status_*` def。
- handler 留原地：设计 §3.3 保留清单（:89）与票 §②（:18）均禁改 `h_admin_registry_status` / `h_admin_registry_content_sync`，转发策略「不删 def、调用行零改动」成立；A-6eq 直调面（测试 :575-576）保同名同签名前提在位。
- 薄转发同名策略：设计 §3.3（:100-114）、票 §③-3（:31）一致（七个同名 def 保留、`_registry_load_state` 例外新体）。
- 未决残留：两件 grep「待主理人确认 / 待裁定 / 待主理人 / 待.*确认」零命中；命名裁定（主理人 2026-12-30）已落设计 §⑤-2（:139）与票 §③-7（:35）。
- 工作树卫生：本席只读审查，`git status` 证未新增/修改任何代码、票或设计件；未提交 git。

## 结论重申

G8-DESIGN-REVERIFY: PASS

必改 0 条。首轮必改 1（`fwhy` 惰性 callable 注入）、必改 2（`content_hashes` 裸传元组）与观察项 1-4 全部真闭合；回归抽查无新错。放行施工。

放行前注记（非必改，施工席自证面）：惰性计数桩须真实注入到 `_registry_weight_face` 计数点并覆盖 unavailable / last_good_kept / degraded 三态，QA 独立验收时按设计 §3.3 断言复跑；parity 钉滚更仍须以施工后现算值为准（设计 §④-1 护栏在位）。

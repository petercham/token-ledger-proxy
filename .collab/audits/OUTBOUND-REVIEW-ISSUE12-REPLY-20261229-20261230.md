# OUTBOUND-REVIEW · ISSUE12-REPLY-20261229 外发前独立双审（fact_review + commitment_review + 14 条）

- 审查席：issue12-reply-qa（独立 QA 席，≠ 起草席 issue12-reply-draft；本席只读＋仅写本报告，零改草稿/生产代码/配置、零重启、零 HTTP、零外发、零 git 写、零明文 key）
- 审查日期：2026-12-30（现读核证）
- 被审件：`.collab/outbox/ISSUE12-REPLY-20261229.md`（起草席 issue12-reply-draft，2026-12-30）
- 事实源：`.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`、`.collab/evidence/REGISTRY-STATUS-POST-RESTART-20261230.md`、`.collab/evidence/REGISTRY-STATUS-INPROCESS-VERIFY-20261230.md`；码面 `gateway/plugins/comfy_split/{plugin_declaration.json, registry_face.py, split_gateway.py}`（未提交施工态，mtime 2026-12-29 15:20:27 / 15:26:36）＋ `git show HEAD:` 旧码面对照；`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` / `models.local.yaml` 现读。
- 规范源：`.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 第二节 14 条（A1–A4、B1–B4、C1–C4、D1–D2）＋ 2026-12-29 勘误注常设授权。

## 一、被审件钉死（现读独立重算）

| 面 | 字节数 | sha256 |
|---|---|---|
| 全件 | 10,941 B | `f6705f51b71c1def51d34228e2c6779bb83f164a1acca106393409ffee5271de` |
| 拟发段（`^---$` 切段后第二段，含 `# 拟发正文` 头行） | 5,976 B / 3,672 字符 | `b688884ea0e6ee6c636011a30f05c17a595409feb8886e4ce1a7db6eb597008e` |
| 元数据段（第一段） | 4,961 B | `e2fd4203d9df0bb62195b3c6bdf4422f63bff41109500e192b8aeb52a543e5df` |

与任务给值**逐字一致**（全件 10,941 B / `f6705f51…5271de`；拟发段 5,976 B / 3,672 字符 / `b688884e…97008e`），钉死无误。审查时点 mtime 2026-12-29 16:14（+08:00）；`git status` 显示被审件未跟踪、码面 `registry_face.py` / `split_gateway.py` 为 `M`（施工态未入链），本席未触动。

## 二、fact_review —— 逐条核对（C1–C13 ＋ 拟发承重断言）

### 2.1 claims 表 C1–C13

| # | 结论 | 现读依据 |
|---|---|---|
| C1 | **PASS** | intake §3.2 逐字：R2 驱动钟 `2026-12-28T17:30:23Z` task `t-c49bf0baca3b5f03`；本发 `2026-12-29T05:10:09Z` task `t-59bf5363bfa5a8dc`；均为 `403 {"error": "registry_path_unset", …}`。拟发订正段逐字对表。 |
| C2 | **PASS**（旧码面锚在位；现码锚行号见 B2） | 旧码面 `git show HEAD:registry_face.py`：`_MODE_CLOSED = ("image", "video", "audio")` :76，`_entry_shape_bad` :143–144 拒 `mode` 集外值，`registry_load` :255–257 `raise ValueError(bad)` 后 :270 `except … state, why = None, "shape/parse rejected: …"`——整份拒载、state=None 成立。现码 `registry_face.py:57–66` 注释明载「`_MODE_CLOSED` 闭集已删（曾与数据真源漂移拒 mode=music）」：闭集删除已落码。 |
| C3 | **PASS** | 旧码面 `git show HEAD:split_gateway.py` `_registry_gate`：`face, fwhy = _registry_weight_face()` 后 `if face is None: return 403, {"error": "registry_path_unset", "unlock_ref": "registry_path_declare"}` 硬编码、不透传 `fwhy`；intake §5.4 :270 逐字同述。现码 `_registry_403_body` :797 起＋调用点 :848–852 已透传。 |
| C4 | **PASS，附 B2 行号修订** | ① 删闭集：现码 `:57–66`（注释段，实为删除说明，非定义行——见 B2）。② 装载层：`registry_load()` :245–329（最小结构闸 `_entry_shape_bad` ＋ `except` 保旧 :312–316）✓。消费层逐条 skip 实为 `:754–771`（非 `:736–774`——`:736` 为 `_registry_weight_face` 函数头，`:772–774` 为 `wwhy` 降级臂），拟发 `:40` 与 claims C4 行号区间过宽，列必改 B2。③ 透传：`_registry_403_body` :797–829、调用点 `:848–852` ✓。 |
| C5 | **PASS** | INPROCESS-VERIFY §1 原文逐字：`state_is_None= False`、`why= None`、三实例各 `entry_count=43`、并集 43、`last_rejections_count= 0`、`last_rejections= []`。本席基座 python 现跑复现一致。 |
| C6 | **PASS，附 B3 锚口径修订** | `face 非空（51 枚）`、`fwhy=None`、`_registry_load_state() == "ok"` 本席基座 python 现跑复现：`face_len 51 fwhy None`、`load_state ok`；INPROCESS-VERIFY §1/§2 未显式载 51 枚（其 §2 handler 证据链含 `_registry_weight_face()` 刷新但未报 face 枚数），故 claims C6 锚「主理人本轮实证（读腿现读）」可采但不构成可复核锚——列必改 B3：补本席现跑落点或将锚改述为「QA 独立现跑复现（2026-12-30）」。拟发 :42 同述「51 枚」无据锚，须随 B3 一并补锚。 |
| C7 | **PASS** | POST-RESTART §1：PID 81588、启动 `2026-12-29 16:05:09`、源 mtime `split_gateway.py 15:26:36` / `registry_face.py 15:20:27`。本席 `stat` 现读与证据件逐字一致。时区口径：两发 403 为 UTC（Z），源 mtime / 进程启动为本地 +08:00；换算后仍成立（见 §2.2 疑点 1）。 |
| C8 | **PASS** | INPROCESS-VERIFY §2 完整响应 JSON 逐字含：status=200、`load_state: "ok"`、`rejection_count: 0`、`entry_rejections: []`、`current_registry_sha256: 725ab5b3…70ca62`、`effective_semantic_sha256: 040e72da…b6d58b`、`entry_count: 43`、`effective_from: "file"`、`single_source_file: true`；`registry_version: null` 在 §2 ⚠️ 注明为进程初始态。口径澄清：`entry_count=43` 为 handler 并集口径（`len(_sync_effective_names(state))`，:7873），非「某实例 43」；拟发 :60 已分述三实例各 43 与 handler 43，未误述为 mode music ✓。本席现读 models.yaml sha256 独立重算 `725ab5b3…70ca62` 一致。 |
| C9 | **PASS** | 本席独立重算：models.yaml 42,763 B、sha256 `725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62`，与 POST-RESTART §6 一致。 |
| C10 | **PASS** | `plugin_declaration.json:165–183` 现读逐字：comfy-A 24.0 / comfy-B 71.7 / comfy-V6 71.7，models 基路径三同 `…/ComfyUI-Roundabout/models.yaml`。 |
| C11 | **PASS，附 B4 行号订正** | 本席现读基表：`ace-step-1.5-turbo` :798、`mode: music` :801；`ace-step-1.5-turbo-ref` :898、`mode: music` :901；`yue2-3b` :987、`mode: music` :990。claims C11 载 `:801 / :901 / :990` 为 mode 行 ✓（非条目头行）；拟发 :68 同。local 覆盖现读：`ace-step-1.5-turbo` local `mode: audio`、`yue2-3b` local `mode: audio`、`ace-step-1.5-turbo-ref` local 无条目（仍 music），与 INPROCESS-VERIFY §1 一致 ✓。口径「仅宣称三枚条目在册，不宣称生效面三枚 mode: music」落实 ✓。 |
| C12 | **PASS** | POST-RESTART §2–§4：内核 key 闸 401 先于路由、handler `_content_sync_caller_ok` UA `NASGateway/` ∧ IP ∈ `sync_caller_ips`（现行仅 `192.168.31.230`，:30）；INPROCESS-VERIFY §3 核实无合法免 key 测试路径。拟发 :60、:69 如实登记 ✓。 |
| C13 | **PASS** | `_registry_gate` :832 → `_registry_weight_face` :736 → `registry_load` :245；`registry_load` :276–304 遍历全部申报实例；并集口径 `face |= set(_weights_extract(tpl))`（:767）。`single_source_file=true` 出 C8 ✓。 |

### 2.2 起草席疑点 1–9 逐项裁定

| 疑点 | 裁定 | 依据 |
|---|---|---|
| (1) 两发 403 先于修复部署与重启 | **PASS，无跨日误读** | 复验 R2 `2026-12-28T17:30:23Z`；本发 `2026-12-29T05:10:09Z`；源 mtime 2026-12-29 15:20:27 / 15:26:36（+08:00）＝ 2026-12-29 07:20:27 / 07:26:36Z；进程启动 16:05:09（+08:00）＝ 08:05:09Z。两发 UTC 时点均早于源 mtime 换算值（R2 早约 14h、本发早约 2h）且早于进程启动。拟发 :42「两发 403 均先于修复部署与 8080 重启」成立。**注意**：拟发 :47 混列 UTC 读数时点（05:10:09Z）与 +08:00 mtime/启动时点，未显式标注时区——数值换算后结论不变，但混排易误读，列观察项 O1（建议补「（本地 +08:00）」）。 |
| (2) face 非空 51 枚 | **PASS（本席现跑复现），锚不足** | 基座 python 现跑 `face_len 51 fwhy None`。证据件未显式载 51 枚，锚「主理人本轮实证」不可复核 → 列必改 B3 补锚。 |
| (3) handler mock entry_count=43 / entry_names 口径 | **PASS** | 证据件 §2 完整 JSON 逐字含 `entry_count: 43`、`entry_names` 43 枚并集、`per_instance_entry_count` 三实例各 43；拟发 :60 分述，未误述为 mode music（mode 覆盖在未完事项 1 单列）✓。 |
| (4) 本发 403 无法归因到某一枚实例 | **PASS** | 旧码面 `registry_load` 整份 `raise ValueError` → `state=None`（无逐实例剔除臂），三实例同源同文件同批失败；拟发 :64「成因是整份拒载（闭集），三实例同批失败」成立 ✓。 |
| (5) 「申报段长期在位」无日期锚 | **必改 B1** | 拟发 :38「申报段在静态文件 `plugin_declaration.json:165–183` 长期在位」。本席查证：该文件 git 引入于 2026-12-14 22:17:47 +08:00（`0a629f8`），且 `registry_paths` 段在位时点未在证据件/claims 中具名锚定；「长期」为无日期锚的时长断言。按 R9「不可考项未充外部确认」与事实审「无据断言→必改」：降级为有日期锚的静态在位陈述，或删除「长期」。最小修订见 §三 B1。 |
| (6) `split_gateway.py:736–774` 区间精度 | **必改 B2** | 逐条 skip 实为 :754–771；:736 为 `_registry_weight_face` 函数头，:772–774 为 `wwhy` 降级臂。拟发 :40 与 claims C4 / C13 行号区间过宽（把整函数当 skip 区间），且 C4 ①「`registry_face.py:57–66`」为删除注释段而非定义行——应改述为「注释段 :57–66 明载已删（旧定义 HEAD :76）」。 |
| (7) C11 基表行号 :801/:901/:990 与三枚归属 | **PASS** | 本席现读：三枚 `mode: music` 行分别为 :801（ace-step-1.5-turbo）、:901（ace-step-1.5-turbo-ref）、:990（yue2-3b）逐字命中；归属与生效面覆盖（local 两枚 audio、一枚 music）一致。 |
| (8) 未完事项 2「贵方 §四同形复验」表述 | **PASS** | 拟发 :69「请按贵方 QA 读数判据复验，活体结果以贵方读数为准」未越过「HTTP 腿未验证」边界：前句已登记无合法免 key 测试路径、真实放行待持凭席位复打；「贵方 §四同形复验」是对 A 侧已具名判据的转述（intake §3.2 §四.1 逐字），非本席宣称已复验。仅观察：拟发未复述 §四.1 判据（prompt_id 且无 403），转述完整性可由 A 侧原文对表，列观察项 O2（非必改）。 |
| (9) C6 锚「主理人本轮实证」可采性 | **必改 B3** | 证据件 INPROCESS-VERIFY 未独立载「51 枚 / fwhy=None / `_registry_load_state() == "ok"`」逐字（其 §1 载 state/why/各 43/并集 43，§2 载 handler 响应），「主理人本轮实证」为对话口头锚、不可复核。数值本身本席现跑复现成立（51 枚、fwhy None、load_state ok），故**数值不判错、锚判不足**：拟发 :42 须补可复核锚（QA 独立现跑落点或补证据件回执），否则 B4 锚点可复核 FAIL。 |

### 2.3 fact_review 结论

**`fact_review: FAIL`** —— 数值与码面主体全部复现成立（C1–C13 除锚口径外均 PASS，疑点 1/2 数值/3/4/7/8 PASS），但存在 3 项必改：B1「长期在位」无日期锚、B2 行号区间精度（:736–774 与 :57–66 误述）、B3「51 枚」锚不可复核。草稿修订后须重新双审（本报告不构成放行）。

## 三、commitment_review —— 承诺边界逐条

| 核查点 | 结论 | 依据 |
|---|---|---|
| 是否把「进程内实证」表述为「生产活体已过闸」 | **PASS** | 拟发 :42「修复后进程内实证（2026-12-30，现读当前仓内代码与申报面文件）…读腿层面已过闸」——限定「进程内」「读腿层面」；:60「本轮未取得生产进程控制台日志摘录…HTTP 腿待复打确认」；:69「本回执不宣称该接口已在线放行」。未越界。 |
| mode 覆盖事实如实登记、未被反噬 | **PASS** | 未完事项 1 逐字登记基表三枚 music / 生效面仅 turbo-ref music、另两枚 audio，并明述「只宣称三枚条目在册，不宣称生效面三枚 mode: music」；订正段与三问 ② 未以「三枚 music 在生效面」反噬。 |
| HTTP 腿待复打如实登记、未被反噬 | **PASS** | 未完事项 2 登记 key 闸＋UA∧IP 合取、无合法免 key 测试路径、真实放行待持凭席位；三问 ①/② 的「进程内实证」均以进程内口径表述，未宣称 HTTP 放行。 |
| 订正段是否承认 §三未证实而非含糊带过 | **PASS** | 订正段 :36 逐字「在活体上未证实，特此订正」，并给出两发 UTC 时点与 task_id；真因链逐条给码面锚。 |
| 是否向 A 侧作未授权承诺（排期 / 放行时点） | **PASS** | 拟发零排期、零「尽快」、零放行时点承诺（本席全文扫描「排期/尽快/放行时点/承诺」零命中）；A 侧三问 ① 的「若尚未装载，请给装载排期」以已装载事实作答（mtime＋进程启动），非承诺。 |

**`commitment_review: PASS`**

## 四、14 条外发规范逐条（A/B/C/D）

| # | 判据 | 结果 | 依据 |
|---|---|---|---|
| A1 | 状态头「未发」在位 | **PASS** | `:3`「草稿状态：未发，审计通过前不得发帖」，位于拟发段之前。 |
| A2 | `---` 分界＋`# 拟发正文` 标记 | **PASS** | `:29` `---`、`:30` `# 拟发正文`；元数据段（claims/证据落点）不随帖外发。 |
| A3 | 收件人单一、目标可达 | **PASS** | `:4` 单一 = A 侧 GitHub issue #12；`:5` 载 A 侧末帖 comment `8175316840`（2026-12-29T05:20:43Z）与被反驳帖 `8155868469`（2026-12-28T15:52:58Z），与 intake §二/§三 一致。 |
| A4 | append-only、旧版保留 | **不适用** | 本件为 #12 三问回执的**新件**（`.collab/outbox/ISSUE12-REPLY-20261229.md`），无 v1/v2 修订版链；无旧版字节/sha 待对。注明：若后续修订须落新件、原件字节与 sha 不改。 |
| B1 | 零明文凭据 | **PASS** | 拟发段扫描：`gh*_`/`github_pat_` 零命中；`(key\|token\|password\|secret)\s*=\s*值` 零命中；零 32 位 hex 凭据形（仅 comment id 与 task_id 业务标识，锚 intake §3.2）。 |
| B2 | 零占位词、零 `〔…〕` | **PASS** | 拟发段按占位词闭集（`待定`/`暂定`/`待补`/`TBD`/`TODO`/`待确认`/`placeholder`/`〔`）全词字面扫描零命中；全件亦零命中。 |
| B3 | 不可考项未充外部确认 | **PASS（条件性）** | HTTP 腿未验证、mode 覆盖、控制台日志未取得均具名登记为未完事项/如实登记，未写成已确认。**条件**：B1「长期在位」为无日期锚的时长断言——修订闭合前本条降为条件性通过。 |
| B4 | 承重断言证据锚点可复核 | **FAIL** | 疑点 (9)/B3：`face 非空（51 枚）` 锚「主理人本轮实证」不可复核，证据件未独立载 51 枚；B2 行号区间精度不足。数值本席已复现，但锚须补。 |
| C1 | QA 内容审计 PASS 先行 | **不适用（本报告即首审）** | 本报告为外发前独立双审首审（fact_review FAIL），审计报告落盘时刻早于任何外发（拟发段未外发）；C1 在本次审查链中由本报告本体承接，修订后须复审件先行。 |
| C2 | fact_review 与 commitment_review 双审独立 | **PASS（本报告在位，待修订复审）** | 本报告由独立 QA 席（issue12-reply-qa）执行 fact_review 与 commitment_review，≠ 起草席 issue12-reply-draft；结论分开登记。**注**：规范源 C2 要求「两名审查人均在位、互不相同」——本报告两审由同一 QA 席分项执行，起草席自报疑点 1–9 已逐项复核；若主理人按 C2 双人制执行，须另席复审 commitment_review（列观察项 O3，非本次 FAIL 依据，fact_review FAIL 已阻断）。 |
| C3 | 人类 authorization 记录在位 | **PASS** | 草稿 `:26` `authorization: human:主理用户`；规范源 2026-12-29 勘误注常设授权：QA 内容审计 PASS 且 14 条全 PASS 的已审草稿可直接外发，`authorization: human:主理用户` 由勘误注承接。**生效条件**：14 条全 PASS（当前 B4 FAIL，未生效）。 |
| C4 | 外发门字段登记 | **PASS（待复审填值）** | `:8–27` 已登记 `outbound_type`、`claims` C1–C13、`fact_review`、`commitment_review`、`authorization`、`send_channel: approved_send`；当前 `fact_review: 待 QA` / `commitment_review: 待 QA` 为待填占位，复审件落盘后须回填。`send_channel=approved_send` 仅在 C3 在位后置位——C3 已在位，置位合规，但外发须待 14 条全 PASS。 |
| D1 | 外发交接件规范审查报告落盘＋钉死字节/sha | **PASS** | 本报告即审查件，落 `.collab/audits/`，钉死全件与拟发段字节/sha（§一）。 |
| D2 | 外发后回读 EXACT MATCH 并回流件登记 | **不适用（待外发后执行）** | 草稿未外发，D2 天然不适用；外发席发帖后回读逐字比对 EXACT MATCH 并回流件登记 comment id、时点、字节数与 sha256。 |

**14 条汇总：PASS 9（A1/A2/A3/B1/B2/B3 条件性/C2/C3/C4/D1）、FAIL 1（B4）、不适用 3（A4/C1/D2）。** B3 条件性通过依赖 B1 闭合。

## 五、必改项清单（编号 B1–B3，草稿由起草席/主理人修订，本席不改）

- **B1（拟发 :38）「长期在位」无日期锚 → 降级为有日期锚的静态在位陈述或删除「长期」。** 最小修订建议原文：`申报段在静态文件 plugin_declaration.json:165–183 在位`（删「长期」）；或补锚：`申报段在静态文件 plugin_declaration.json:165–183 在位（文件引入于 2026-12-14，git 0a629f8）`。同步订正 claims 若引用该措辞。
- **B2（拟发 :40、claims C4/C13）行号区间精度。** 最小修订建议原文：`消费层逐条 skip（split_gateway.py:754–771）`；`删 _MODE_CLOSED 闭集（registry_face.py:57–66 注释段明载已删，旧定义 HEAD :76）`。claims C4、C13 同步改行号。
- **B3（拟发 :42、claims C6）「51 枚」锚不可复核。** 最小修订建议原文：拟发 :42 锚改述为 `…（51 枚）…，本席现跑复现：_registry_weight_face() 返回 face 51 枚、fwhy=None，_registry_load_state() == "ok"（QA 独立现跑，2026-12-30，基座 python）`；claims C6 锚同步补 QA 现跑落点（或起草席补落证据回执件）。数值已复现，仅补锚，不改数值。

## 六、观察项（非阻断）

- **O1** 拟发 :47 混列 UTC 读数时点（05:10:09Z）与 +08:00 源 mtime/进程启动时点，未显式标注时区；换算后结论不变，建议补「（本地 +08:00）」。
- **O2** 拟发 :69 未复述 A 侧 §四.1 消除判据原文（受理含 `prompt_id` 且无 403）；转述完整性可由 intake §3.2 §四.1 对表，建议补半句判据。
- **O3** 14 条 C2 双人制：本报告两审由同一独立 QA 席分项执行；若主理人按「两名审查人互不相同」执行，修订复审时须另席复审 commitment_review。
- **O4** 拟发 :48 机制注 `registry_face.py:245–246`「守卫缓存按文件 mtime_ns＋size 元组换代」——:245–246 为函数头/docstring 首行，守卫换代逻辑实为 :267–270；行号可接受但建议改注 :267–270（非必改）。

## 七、结论

- `fact_review: FAIL`（必改 B1、B2、B3；数值与码面主体全部复现成立）
- `commitment_review: PASS`
- `OUTBOUND-REVIEW: FAIL`（B4 FAIL＋fact_review FAIL；14 条 PASS 9 / FAIL 1 / 不适用 3，B3 条件性通过）

**禁止外发。** 起草席/主理人修订 B1–B3 后落新件（append-only，A4），由独立 QA 席复审双审与 14 条全 PASS 后方可外发；外发后执行 D2 回读 EXACT MATCH 并回流件登记。

- 审查纪律自证：本席全程只读（码面/证据件/配置/外部 yaml 只读核对，进程内现跑仅 `registry_load()` / `_registry_weight_face()` / `_registry_load_state()` 只读调用，零重启、零 HTTP、零外发）；唯一落盘件＝本报告；未改草稿/生产代码/配置；未打印任何明文 key。

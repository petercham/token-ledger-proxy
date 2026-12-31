# OUTBOUND-REVIEW · ISSUE12-REPLY-20261229-v2 外发前独立复审（fact_review + commitment_review + 14 条 + diff 逐行）

- 复审席：issue12-reply-reqa（独立 QA 席，≠ 首审席 issue12-reply-qa、≠ 起草席 issue12-reply-draft；本席只读＋仅写本报告，零改 v1/v2/生产代码/配置、零重启、零 HTTP、零外发、零 git 写、零明文 key）
- 复审日期：2026-12-30（现读核证）
- 被审件：`.collab/outbox/ISSUE12-REPLY-20261229-v2.md`（起草席 issue12-reply-draft 修订件，append-only 新件）
- 对照件：v1 `.collab/outbox/ISSUE12-REPLY-20261229.md`；首审报告 `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-20261230.md`
- 事实源：`.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`、`.collab/evidence/REGISTRY-STATUS-POST-RESTART-20261230.md`、`.collab/evidence/REGISTRY-STATUS-INPROCESS-VERIFY-20261230.md`；码面 `gateway/plugins/comfy_split/{plugin_declaration.json, registry_face.py, split_gateway.py}`（未提交施工态）＋ `git show HEAD:` 旧码面对照；`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/models.yaml` / `models.local.yaml` 现读。
- 规范源：`.collab/audits/OUTBOUND-HANDOFF-REVIEW-RETRO-20261228.md` 第二节 14 条（A1–A4、B1–B4、C1–C4、D1–D2）。
- 复审口径（窄复审）：只裁首审必改 B1–B3＋观察项 O1/O2＋diff 逐行核验＋14 条复查；首审已 PASS 的承诺审查与已复现数值不重跑（本席仅确认 v2 修订未反噬承诺边界，face 侧数值因 B3 锚口径涉复跑故本席一并独立现跑复现）。

## 一、钉死（本席独立重算）

| 面 | 字节数 | 字符 | sha256 | 与任务给值 |
|---|---|---|---|---|
| v2 全件 | 12,259 B | — | `8cf877dbf0ebb52a032a6ac84da24f35f12b6e60a6d46ed9faf51a241a17507a` | 一致 |
| v2 拟发段（`^---$` 切段后第二段，含 `# 拟发正文` 头行） | 6,410 B | 3,945 | `c8139e1e962742956432226f85c6f35b88cee6c104f107ede89f6c26f21eae43` | 一致 |
| v1 全件 | 10,941 B | — | `f6705f51b71c1def51d34228e2c6779bb83f164a1acca106393409ffee5271de` | 一致，未改 |
| 首审报告 | 20,176 B | — | `4389c977a01de2e68af1681f22a7dddc2ca7129bc70258dd9b09c64ce629ef0a` | 一致 |

v2 头部修订说明所载 v1 字节数（10,941）与 sha256 与本席现算逐字一致；v1 原件未被触动（append-only 成立）。审查时点码面仍为施工态（`git status`：`registry_face.py` / `split_gateway.py` 为 `M`、被审件未跟踪），本席未触动。

## 二、diff 逐行核验（v1 → v2 全件统一 diff）

diff 仅落在下列行位，其余行逐字不动（拟发段内改动恰为修订席自报 6 处，行号按 v1→v2 插入「修订说明」行后 +1 顺移）：

| # | v1 行 → v2 行 | 改动 | 核验 |
|---|---|---|---|
| M1 | :1 → :1 | 标题加 `-v2` 与 `（v2）` | 形制 ✓ |
| M2 | :3 → :3 | 状态行加「复审」 | 未发状态保留 ✓ |
| M3 | — → :7 | 新增修订说明行（v1 字节/sha＋首审三项结论＋append-only 声明） | v1 钉死值与首审 §七结论逐字对表 ✓ |
| M4 | :7 → :8 | 证据落点：新增审查报告锚（QA 独立现跑复现 face 51 枚，2026-12-30）；`split_gateway.py:736–774` → `:736`（`_registry_weight_face` 函数头）/ `:754–771` | 行号与现码对表 ✓（见 §三 B2） |
| M5 | :14 → :15（claims C4） | 删闭集锚补「注释段明载已删，旧定义 HEAD `:76`」；消费层 skip `:736–774` → `:754–771` | ✓（见 §三 B2） |
| M6 | :16 → :17（claims C6） | 锚「主理人本轮实证」→ 审查报告 `§二 C6/§2.2 疑点 2`（QA 独立现跑复现 face 51 枚，2026-12-30，基座 python）＋保留 INPROCESS-VERIFY §2 | 锚落点在首审报告现读命中（首审 :30、:44）✓ |
| M7 | :17 → :18（claims C7） | 启动与源 mtime 补「（本地 +08:00）」 | 与 POST-RESTART §1 对表 ✓ |
| M8 | :23 → :24（claims C13） | `_registry_weight_face` 补 `（split_gateway.py:736 函数头）`；锚 `:736–774` → `:736`（函数头） | ✓（见 §三 B2） |
| M9 | :24–25 → :25–26 | `fact_review` / `commitment_review`「待 QA」→「待 QA 复审」 | 门字段待本复审结论回填 ✓ |
| P1 | :38 → :39 | **B1**：「长期在位」→「在位（文件引入于 2026-12-14，git `0a629f8`）」 | 见 §三 B1 |
| P2 | :40 → :41 | **B2**：删闭集锚补「注释段明载已删，旧定义 HEAD `:76`」；skip `:736–774` → `:754–771` | 见 §三 B2 |
| P3 | :42 → :43 | **B3**：补句「本席现跑复现：`_registry_weight_face()` 返回 face 51 枚、`fwhy=None`，`_registry_load_state() == "ok"`（QA 独立现跑，2026-12-30，基座 python）。」 | 见 §三 B3 |
| P4 | :47 → :48 | **O1**：mtime 与进程启动补「（本地 +08:00）」 | 见 §四 O1 |
| P5 | :64 → :65 | **B2**：`_registry_weight_face`（`:736`）→（`:736` 函数头） | ✓ |
| P6 | :69 → :70 | **O2**：未完事项 2 末补「A 侧 §四.1 消除判据原文转述：同形复验受理回包含 `prompt_id` 且无 403（无 `registry_path_unset`）即消除。」 | 与 intake §四.1（:153/:294）逐字对表 ✓ |

未引入任何自报清单之外的拟发段断言；元数据 claims 改动（C4/C6/C13/C7、证据落点）逐条对码面/证据件核无误写。拟发段全文扫描：占位词闭集（`待定`/`暂定`/`待补`/`TBD`/`TODO`/`待确认`/`placeholder`/`〔`）零命中；`gh*_` / `github_pat_` / `sk-` 零命中；「长期」零命中；「排期/尽快/放行时点」零命中。

## 三、必改 B1–B3 逐项裁定

### B1（拟发 :39）日期锚 —— **PASS（闭合）**

本席现读 `git log --diff-filter=A -- gateway/plugins/comfy_split/plugin_declaration.json`：唯一引入提交 `0a629f8`，2026-12-14 22:17:47 +0800。v2 措辞「申报段在静态文件 `plugin_declaration.json:165–183` 在位（文件引入于 2026-12-14，git `0a629f8`）」中「长期」已删、日期锚具名且属实，符合首审 §五 B1 最小修订建议（删「长期」或补文件引入锚）。

观察（非阻断，登记 O5）：锚定的是**文件**引入时点；`registry_paths` 申报段本身首见于 `89f07bb`（2026-12-17，`git log -S "registry_paths"`）。v2 句式以「文件引入于」表述、未断言申报段自 12-14 在位，故不构成事实错误；如主理人求最严口径，可于外发前将锚改述为申报段引入时点（非必改）。

### B2（拟发 :41、:65；claims C4/C13）行号精度 —— **PASS（闭合）**

本席现读码面逐行命中：
- `registry_face.py:57–66` 为注释段，逐字载「`_MODE_CLOSED` 闭集已删（曾与数据真源漂移拒 mode=music）」；`git show HEAD:registry_face.py` 第 76 行 `_MODE_CLOSED = ("image", "video", "audio")`，143–144 拒集外 `mode`。v2「注释段明载已删，旧定义 HEAD `:76`」准确。
- `split_gateway.py:736` 为 `def _registry_weight_face():` 函数头；逐条 skip 循环为 :754 起（`for inst_name, inst in state["instances"].items():`）至 :771（`continue` 后循环体收束），:772–774 为 `wwhy` 降级臂（`if wwhy: print(... degraded ...)`）。v2 `:754–771` 区间准确、不再误包函数头与降级臂。
- `_registry_403_body` :797、调用点 :848–852、`_registry_gate` :832、handler `h_admin_registry_status` :7804 均现读命中；`plugin_declaration.json:165–183` 三实例（comfy-A 24.0 / comfy-B 71.7 / comfy-V6 71.7，models 基路径同 `…/ComfyUI-Roundabout/models.yaml`）逐字命中。

### B3（拟发 :43；claims C6）「51 枚」锚可复核 —— **PASS（闭合）**

v2 :43 补句与 claims C6 锚均回指首审报告 `§二 C6/§2.2 疑点 2`，落点现读命中（首审 :30、:44 载「本席基座 python 现跑复现：`face_len 51 fwhy None`、`load_state ok`」）。本席复审独立现跑复现（基座 python `C:/Work/ComfyUI-cu130/py-base-cu130/python`，只读调用）：

- `registry_load()` → state 非 None、`why=None`；实例序 `['comfy-A', 'comfy-B', 'comfy-V6']`；三实例各 `entry_count=43`、并集 43；`last_rejections()` 计数 0、内容 `[]`。
- `_registry_weight_face()` → `face_len: 51`、`fwhy: None`；`_registry_load_state()` → `ok`。

数值与锚双双可复核（本席第二次独立复现与首审一致）。另核：`models.yaml` 42,763 B、sha256 `725ab5b35269a21c7ce9d20cb833c5d8fc6a2aa992a54f65d5e239f0fa70ca62` 现读一致；基表三枚 `mode: music` 行 :801 / :901 / :990 命中，`models.local.yaml` 浅覆盖后 `ace-step-1.5-turbo` / `yue2-3b` 为 `mode: audio`、`ace-step-1.5-turbo-ref` 无 local 条目（仍 music）——与拟发未完事项 1 一致。

## 四、观察项 O1–O4 裁定

| # | 裁定 | 依据 |
|---|---|---|
| O1（拟发 :48） | **落实** | mtime 与 PID 81588 启动时点均补「（本地 +08:00）」；`stat` 现读 `split_gateway.py` 2026-12-29 15:26:36、`registry_face.py` 15:20:27，与 POST-RESTART §1 对表。 |
| O2（拟发 :70） | **落实** | 补判据半句，与 intake §四.1 逐字对表；以「A 侧 §四.1 消除判据原文转述」归属 A 侧判据，未越「HTTP 腿未验证」边界。 |
| O3（C2 双人制） | **闭合** | 首审席 issue12-reply-qa 与本复审席 issue12-reply-reqa 互异，均 ≠ 起草席 issue12-reply-draft；fact_review 与 commitment_review 均经两席在位复核。 |
| O4（拟发 :49） | **非阻断，登记保留** | `:245–246` 为 `registry_load()` 函数头/docstring 首行，守卫换代逻辑实为 :267–270；首审已判行号可接受。本席不阻断（机制注非承重断言，语义无误），保留为非阻断登记。 |
| O5（本席新增） | **非阻断** | B1 日期锚为文件引入时点（2026-12-14，`0a629f8`）；`registry_paths` 段首见 `89f07bb`（2026-12-17）。句式未断言申报段引入时点，无事实错误（见 §三 B1）。 |

## 五、commitment_review（窄口径复审）

v2 相对 v1 的全部改动不引入任何新承诺、不弱化既有边界：B1 为日期锚事实陈述；B2 为行号订正；B3 为现跑复现归属（QA 独立现跑，非承诺）；O1 时区标注；O2 转述 A 侧判据且以「请按贵方 QA 读数判据复验，活体结果以贵方读数为准」收口。拟发段「进程内实证／读腿层面已过闸」限定口径、未完事项 1（mode 覆盖）与 2（HTTP 腿待复打）如实登记、订正段承认 §三未证实、全文零排期/零放行时点承诺——与首审 §三 commitment_review 五项结论逐项一致，**未反噬**。

**`commitment_review: PASS`**（首审 PASS 维持，复审无反噬）。

## 六、14 条复查（A/B/C/D）

| # | 判据 | 结果 | 依据 |
|---|---|---|---|
| A1 | 状态头「未发」在位 | **PASS** | v2 :3「草稿状态：未发，审计通过前不得发帖」，位于拟发段之前。 |
| A2 | `---` 分界＋`# 拟发正文` 标记 | **PASS** | v2 :30 `---`、:31 `# 拟发正文`；元数据段不随帖外发。 |
| A3 | 收件人单一、目标可达 | **PASS** | v2 :4 单一 = A 侧 GitHub issue #12；:5 载末帖 `8175316840` 与被反驳帖 `8155868469`。 |
| A4 | append-only、旧版保留 | **PASS** | v2 为新件；v1 全件 10,941 B / `f6705f51…5271de` 现算与 v2 头部所载逐字一致、未改。 |
| B1 | 零明文凭据 | **PASS** | 拟发段扫描 `gh*_`/`github_pat_`/`sk-` 零命中，无凭据赋值形。 |
| B2 | 零占位词、零 `〔…〕` | **PASS** | 拟发段占位词闭集全词扫描零命中（元数据门字段「待 QA 复审」为待填值，非拟发段，见 C4）。 |
| B3 | 不可考项未充外部确认 | **PASS** | HTTP 腿未验证、mode 覆盖、控制台日志未取得具名登记为未完事项/如实登记；B1 日期锚已闭合，条件性通过转无条件通过。 |
| B4 | 承重断言证据锚点可复核 | **PASS**（由 FAIL 转 PASS） | B2 行号与 B3「51 枚」锚已闭合；本席独立现跑复现 face 51 枚 / load_state ok / 三实例各 43 / 并集 43 / 拒因 0。 |
| C1 | QA 内容审计 PASS 先行 | **PASS** | 本复审报告落盘时刻早于任何外发（v2 未外发）；首审 FAIL 件在链，复审件为放行前最后审计。 |
| C2 | 双审独立 | **PASS** | 首审席 issue12-reply-qa 与复审席 issue12-reply-reqa 互异，均 ≠ 起草席；fact/commitment 结论分开登记。 |
| C3 | 人类 authorization 记录在位 | **PASS** | v2 :27 `authorization: human:主理用户`；生效条件（14 条全 PASS）本复审后满足。 |
| C4 | 外发门字段登记 | **PASS（待回填）** | `outbound_type` / claims C1–C13 / `authorization` / `send_channel: approved_send` 已登记；`fact_review` / `commitment_review` 现为「待 QA 复审」——**回填条件**：本复审报告落盘后，由起草席/主理人回填 `fact_review: PASS`、`commitment_review: PASS`（本席不改草稿）。 |
| D1 | 审查报告落盘＋钉死字节/sha | **PASS** | 本报告即审查件，落 `.collab/audits/`，钉死 v1/v2 全件与拟发段字节/sha（§一）。 |
| D2 | 外发后回读 EXACT MATCH | **不适用** | v2 未外发；外发席发帖后回读逐字比对并回流件登记。 |

**14 条汇总：PASS 13（A1/A2/A3/A4/B1/B2/B3/B4/C1/C2/C3/C4/D1）、不适用 1（D2）、FAIL 0。** 相对首审（PASS 9 / FAIL 1 / 不适用 3，B3 条件性）：B4 由 FAIL 转 PASS，B3 条件性转无条件，A4 由不适用转 PASS，C1 由首审自承转复审件承接。

## 七、结论

- `fact_review: PASS`（B1/B2/B3 全部闭合，本席独立现读/现跑复现；无必改）
- `commitment_review: PASS`（首审 PASS 维持，v2 修订无承诺反噬）
- `OUTBOUND-REVIEW: PASS`（14 条 PASS 13 / 不适用 1 / FAIL 0）

**必改项：无。** 非阻断观察项 O4（拟发 :49 行号建议）与 O5（B1 锚为文件引入时点）登记保留，不阻断外发。

放行条件：外发席投递前回填门字段 `fact_review: PASS`、`commitment_review: PASS`（C4），并只发拟发段（`^---$` 第二段，6,410 B / sha256 `c8139e1e…eae43`）；外发后执行 D2 回读 EXACT MATCH 并回流件登记 comment id、时点、字节数与 sha256。

- 复审纪律自证：本席全程只读（码面/证据件/配置/外部 yaml 只读核对；基座 python 只读现跑 `registry_load()` / `_registry_weight_face()` / `_registry_load_state()`，零重启、零 HTTP、零外发）；唯一落盘件＝本报告；未改 v1/v2/生产代码/配置；未打印任何明文 key。

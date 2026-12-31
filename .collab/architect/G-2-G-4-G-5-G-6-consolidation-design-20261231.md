# 设计 · G-2 / G-4 / G-5 / G-6 四票合并处置（G-14 前置收口）

- 席位：架构席（g2-g4-g5-g6-design-arch2，接续上一席零落盘）
- 日期：2026-12-31
- 基线：HEAD `d3d749a`（G-13 已闭环，`git log -1` 现读核实）
- 性质：只出设计，零施工。未移动/删除/入链任何文件，未重启任何服务。
- 派发裁定（用户 2026-12-31，四项已落字，本设计照此执行，不另行裁定方向）：
  1. G-4：三组同义双目录合并为 `.collab/audits/`、`.collab/designs/`、`.collab/intake/`（旧目录 `.collab/audit/`、`.collab/design/`、`.collab/inbox/` 并入）。
  2. G-5：`.collab/architect/` 只留设计/裁定/ADR/评估；签批/回执/审计/指令单类件迁出至 `returns/`/`audits/`/`decisions/` 等归属目录。
  3. G-6：ISSUE12 v9 为终版、PLATFORM-DEFECT v3 为终版；补收口索引件（终版指针＋已外发版本登记）；`FOR-POST` 变体与正式版分面或标注。
  4. G-2：`eval/flux-bench/` 59 件为正式资产，入链＋补 `eval/README.md` 收口说明。

---

## §一 现读核实结果（逐项与主理人现读基线对照）

核实方法：`git ls-files` 全量比对磁盘 `os.listdir`（区分已跟踪/未跟踪）、三组同名集合求交、逐件头读歧义件、`git check-ignore -v` 验忽略、`docs/STRUCTURE.md` §二/§四/§五现读、outbox 13+3 件状态字样全量扫描。**基线有出入者以下以本节现读为准，施工票照本节数开。**

### 1.1 目录归属订正（结构性出入）

主理人基线表述的 `audits/`、`designs/`、`intake/` 均在 **`.collab/` 之下**，仓根无此三目录（`ls` 仓根三者均不存在，`git check-ignore` 仓根路径无命中）。合并目标路径一律写 `.collab/<名>/`。同理 G-5 目标 `decisions/`、`returns/`、`audits/` 均为 `.collab/` 子目录，现读均存在。

### 1.2 G-4 三组盘点（订正主理人跟踪数）

| 组 | 旧目录 | 现读 | 主理人基线 | 订正 |
|---|---|---|---|
| 审计 | `.collab/audit/` | **5 件，0 已跟踪 / 5 未跟踪** | 5 件全未跟踪 | 一致 |
| | `.collab/audits/` | **309 件，232 已跟踪 / 77 未跟踪** | 309 件（232 已跟踪） | 一致；未跟踪 77 件是本次合并以外的存量缺口，见 §五 未决 1 |
| 设计 | `.collab/design/` | **3 件，0 已跟踪 / 3 未跟踪** | 3 件全未跟踪 | 一致 |
| | `.collab/designs/` | **2 件，2 已跟踪 / 0 未跟踪** | 2 件全已跟踪 | 一致 |
| 收件 | `.collab/inbox/` | **64 件，61 已跟踪 / 3 未跟踪** | 64 件（61 已跟踪） | 一致；未跟踪 3 件为 `ISSUE-INTAKE-20261225.md`、`ISSUE-NEW-REPLIES-INTAKE-20261230.md`、`ISSUE-REPLY-403-INTAKE-20261229.md`（`2026-12-18-呈拍-condseg定级-v1.md` 为已跟踪件） |
| | `.collab/intake/` | **13 件，13 已跟踪 / 0 未跟踪** | 13 件全已跟踪 | 一致 |

同名冲突核实（三组集合求交，均为 **空集**）：`audit ∩ audits = ∅`、`design ∩ designs = ∅`、`inbox ∩ intake = ∅`。故合并无覆盖风险，逐件目标路径＝旧目录内同名文件直迁新目录。

### 1.3 G-5 `.collab/architect/` 盘点

现读磁盘 **100 件（99 件映射射程＋本设计件本身 `G-2-G-4-G-5-G-6-consolidation-design-20261231.md`），64 已跟踪 / 36 未跟踪**，与主理人基线一致。已跟踪 64 件逐件见 §2.2 逐件表 T 标注（留位 21 T＋迁出 43 T）；未跟踪 36 件中 35 件在 §2.2 射程内（留位 16 U＋迁出 19 U），另本设计件本身 1 件未跟踪，**随本票 `git add` 入链**（与 G-10～G-13 设计件同类留位）。

后果：architect/ 分面迁移以 `git mv` 的为 **64 件已跟踪**（留位 T 件零动作仅核验、迁出 T 件 `git mv`）；36 件未跟踪以 `git add` 入链（迁出 U 件 `mv`＋`git add`、留位 U 件直接 `git add`、本设计件随本票入链）。

### 1.4 G-6 `.collab/outbox/` 盘点

共 90 件（73 已跟踪 / 17 未跟踪），与基线一致。ISSUE12-REPLY 版本链 **13 件**：无后缀件＋v2、v3、v4、v5、v6、v7、v8、v9 及 v3/v5/v7/v9 的 `-FOR-POST` 变体（4 枚）；PLATFORM-DEFECT 3 件（v1/v2/v3，文件名含 `CONTEXT-COMPRESSION`）。全部 16 件均为未跟踪。另有 1 件未跟踪存量 `EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md`（非 ISSUE12/PLATFORM-DEFECT），不入本票射程，见 §五 未决 4。

**已外发核实（关键）**：全量扫描 16 件内 `已外发` 字样——**零命中**；`未发` 字样命中：ISSUE12 无后缀件及 v2～v9 正式版（9 件）、PLATFORM-DEFECT v2、v3（2 件）；`FOR-POST` 变体（4 枚）与 PLATFORM-DEFECT v1 无状态字样（FOR-POST 为切段投稿件，本体无状态头）。v9 件内修订说明与状态头自述「状态头仍为未发」「v9 为 v8 的外发准备件」；v3 件头「状态：未发（外发交接件规范审查通过前不得外发）」。

**结论：现读无任何一版已外发**。主理人基线「已外发版本登记」在本轮现读下＝登记「无外发版本」并以终版指针＋状态头为准。索引件不得把任何版本写成已外发（§2.3 写死）。`ISSUE12-REPLY-20261229-v9.md` 件内标题行误载「v6」字样（append-only 链头遗留，拟发段未动）——索引件终版指针以**文件名** v9 为准并注记标题行遗留，不改正文（§2.3）。

`.collab/outbox/INDEX.md` 现读不存在（`ls` 报错），新建落点无冲突。

### 1.5 G-2 `eval/` 盘点

`eval/` 共 **59 件，全未跟踪（0 已跟踪），唯一子目录 `flux-bench/`**，与基线一致。分类（扩展名现读）：`.md` 2（`flux-bench/README.md`、`flux-bench/RESULTS-20261223.md`）、`.py` 3（`run_bench.py`、`score.py`、`templates.py`）、`.json` 1（`prompts/prompts.json`）、`.jsonl` 6（`runs/` 下 manifest/scores）、`.log` 2、`__pycache__/*.pyc` 3、`.png` 42（`runs/full-20261223/flux2|flux3/` 各 20 枚＋`runs/smoke-flux2|flux3/` 各 1 枚）。

**忽略核实（两处出入）**：
- `eval/` 本身未被忽略：`git check-ignore -v eval/flux-bench/README.md` 无命中，`.gitignore` 无 eval/flux 行。
- 但 `__pycache__/` 与 `*.pyc`（`.gitignore:23`）命中 3 枚 `.pyc`——**入链集合为 56 件**，`.pyc` 排除。
- `*.log`（`.gitignore:20`）命中 `eval/flux-bench/runs/full-20261223.log` 与 `runs/full-20261223-score.log` 两枚——**若直接 `git add eval/`，两枚日志静默缺席**。§2.4 须二选一并写死：本设计裁定**保留两枚日志入链**（结果证据面的一部分），施工时 `.gitignore` 补 `!eval/flux-bench/runs/*.log` 例外行（紧邻 `*.log` 行后），或 `git add -f` 两枚——**采用例外行方案**（理由：`-f` 绕过忽略规则会掩盖未来新增日志的误入风险，例外行是显式声明面；见 §2.4）。

### 1.6 白名单机检核实

`docs/STRUCTURE.md` §四：仓根受版本管理文件恰十一件（排序集），机检命令 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort` 期望恰十一行，**现读无 `eval` 字样**。`eval/` 是仓根**子目录**（带 `/`），机检命令 `grep -v /` 天然不计入——**入链 56 件不改变机检行数（仍 11 行）**。`eval/` 属「六区目录」语义缺口：§二 delivery_paths 六区枚举（`gateway/ plugins/ monitor/ reporting/ docs/ models/`）与 §五目录语义表均无 `eval/`。§2.4 裁定：**STRUCTURE.md 补登记 `eval/` 为保留现位区**（先例＝§二「保留现位区：`config-examples/` · `service-examples/` · `tests/` · `legacy/` · `.collab/`」），施工票须含该改面；`eval/` 不入六区枚举、不计白名单十一件。STRUCTURE.md 属 `docs/`，架构席不可写——施工票写域须含该文件（§三），执行席落笔。

### 1.7 脚本入口核实（供 `eval/README.md`）

- `eval/flux-bench/run_bench.py`：生成阶段，提交 T2I 图到 ComfyUI `http://127.0.0.1:1101`，写 `<run_dir>/manifest.jsonl` 与 `<run_dir>/<model>/<prompt_id>.png`。用法现读自 `flux-bench/README.md`：`$PY eval/flux-bench/run_bench.py --models flux2,flux3 --limit 12 --seed 42`。
- `eval/flux-bench/score.py`：评分阶段，VLM 裁判走 `http://127.0.0.1:8787`（`muse-glimmer-1.5-30b`），文本渲染走 RapidOCR（无则降级 VLM 读图并标注），写 `scores.jsonl`。用法：`$PY eval/flux-bench/score.py --run eval/flux-bench/runs/<run_id>`。
- `templates.py`：`BUILDERS` 模板注册表（flux2 6 步 / flux3 16 步，seed 42，1024×1024）。
- `flux-bench/README.md` 已含维度表、用法与诚实口径（flux3 不接 prompt upsampler、VLM 裁判为本地 30B 非人工标注）。`eval/README.md` 为仓级收口说明，不重复该 README 全文（§2.4）。

---

## §二 四票处置表

### 2.1 G-4 合并映射表（72 件迁移）

**通用口径（写死）**：
- 已跟踪件：`git mv <旧> <新>`；未跟踪件：先 `mv` 再 `git add` 入链（G-4 盘点要求「入链」）。
- 目标路径：新目录内同名直迁（§1.2 已证三组同名冲突均为空集）。
- 迁移后旧目录为空：`rmdir` 显式删除（不用「空目录自然消失」——git 本不跟踪空目录，`rmdir` 动作本身是验收可复算项；若旧目录仍含文件则施工停手回报，不强删）。
- 迁移后回流件须登记**旧址→新址映射表**（72 行，逐件）：`inbox/` 内 ISSUE12 相关件被 `outbox/` v9 件内证据落点引用（如 `.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md`、`.collab/inbox/ISSUE-NEW-REPLIES-INTAKE-20261230.md`）——**引用面零改动**（append-only 外发件原件冻结），断链风险登记为已知项（§2.1 末注），由索引件/回流件映射表承担。

**A 组：`.collab/audit/`（5 件，全未跟踪 → `git add` 入链）**

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| A1 | `.collab/audit/AUDIT-RESIDENT-ADMISSION-20261225-REVIEW.md` | `.collab/audits/AUDIT-RESIDENT-ADMISSION-20261225-REVIEW.md` |
| A2 | `.collab/audit/AUDIT-RESIDENT-ADMISSION-20261225.md` | `.collab/audits/AUDIT-RESIDENT-ADMISSION-20261225.md` |
| A3 | `.collab/audit/TE-SM-ADAPT-V2-AUDIT-20261225.md` | `.collab/audits/TE-SM-ADAPT-V2-AUDIT-20261225.md` |
| A4 | `.collab/audit/VERIFY-RESIDENT-ADMISSION-20261225-FIXREVIEW.md` | `.collab/audits/VERIFY-RESIDENT-ADMISSION-20261225-FIXREVIEW.md` |
| A5 | `.collab/audit/VERIFY-RESIDENT-ADMISSION-20261225.md` | `.collab/audits/VERIFY-RESIDENT-ADMISSION-20261225.md` |

**B 组：`.collab/design/`（3 件，全未跟踪 → `git add` 入链）**

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| B1 | `.collab/design/TE-SM-ADAPT-DESIGN-20261225.md` | `.collab/designs/TE-SM-ADAPT-DESIGN-20261225.md` |
| B2 | `.collab/design/TE-SM-ADAPT-DESIGN-20261225-v2.md` | `.collab/designs/TE-SM-ADAPT-DESIGN-20261225-v2.md` |
| B3 | `.collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md` | `.collab/designs/TE-SM-ADAPT-DESIGN-20261225-v3.md` |

**C 组：`.collab/inbox/`（64 件：61 件 `git mv`、3 件 `git add` 入链）**

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| C1 | `.collab/inbox/2026-12-18-呈拍-condseg定级-v1.md` | `.collab/intake/2026-12-18-呈拍-condseg定级-v1.md` | T |
| C2 | `.collab/inbox/EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1.md` | `.collab/intake/EXT-2026-12-13-C1-AUTH-WL-RETIRE-v1.md` | T |
| C3 | `.collab/inbox/EXT-2026-12-13-C1-AUTHALIGN-A-ACK-v1.md` | `.collab/intake/EXT-2026-12-13-C1-AUTHALIGN-A-ACK-v1.md` | T |
| C4 | `.collab/inbox/EXT-2026-12-13-C2-AUTHALIGN-A-ACK-v1.md` | `.collab/intake/EXT-2026-12-13-C2-AUTHALIGN-A-ACK-v1.md` | T |
| C5 | `.collab/inbox/EXT-2026-12-14-C1-DOORLIFT-SPLITMATERIAL-v1.md` | `.collab/intake/EXT-2026-12-14-C1-DOORLIFT-SPLITMATERIAL-v1.md` | T |
| C6 | `.collab/inbox/EXT-2026-12-14-C1-FINALCOLLAB-A-REPLY-v1.md` | `.collab/intake/EXT-2026-12-14-C1-FINALCOLLAB-A-REPLY-v1.md` | T |
| C7 | `.collab/inbox/EXT-2026-12-14-C1-GUARDREGISTER-C2-READY-v1.md` | `.collab/intake/EXT-2026-12-14-C1-GUARDREGISTER-C2-READY-v1.md` | T |
| C8 | `.collab/inbox/EXT-2026-12-14-C1-P3-KEYPROOF-NOTE-v1.md` | `.collab/intake/EXT-2026-12-14-C1-P3-KEYPROOF-NOTE-v1.md` | T |
| C9 | `.collab/inbox/EXT-2026-12-14-C1-P5-REGMATERIAL-C2-v1.md` | `.collab/intake/EXT-2026-12-14-C1-P5-REGMATERIAL-C2-v1.md` | T |
| C10 | `.collab/inbox/EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1.md` | `.collab/intake/EXT-2026-12-14-C1-SUBTOKEN-HANDOFF-A-v1.md` | T |
| C11 | `.collab/inbox/EXT-2026-12-14-C3PICKET-CONSOLIDATED-v1.md` | `.collab/intake/EXT-2026-12-14-C3PICKET-CONSOLIDATED-v1.md` | T |
| C12 | `.collab/inbox/EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1.md` | `.collab/intake/EXT-2026-12-14-K7-SPLITPLAN-C2-REPLY-v1.md` | T |
| C13 | `.collab/inbox/EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1.md` | `.collab/intake/EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1.md` | T |
| C14 | `.collab/inbox/EXT-2026-12-14-P5STROKE-C2-RECEIPT-v1.md` | `.collab/intake/EXT-2026-12-14-P5STROKE-C2-RECEIPT-v1.md` | T |
| C15 | `.collab/inbox/EXT-2026-12-15-A-CGW-INTEGRATION-CONTRACT-v1.md` | `.collab/intake/EXT-2026-12-15-A-CGW-INTEGRATION-CONTRACT-v1.md` | T |
| C16 | `.collab/inbox/EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1.md` | `.collab/intake/EXT-2026-12-15-C-A-CGW-LEGACY-FACADE-v1.md` | T |
| C17 | `.collab/inbox/EXT-2026-12-15-C2-DECLROLL-C1-v1.md` | `.collab/intake/EXT-2026-12-15-C2-DECLROLL-C1-v1.md` | T |
| C18 | `.collab/inbox/EXT-2026-12-15-GW-HIDDEN-ISSUES-HANDOFF-002.md` | `.collab/intake/EXT-2026-12-15-GW-HIDDEN-ISSUES-HANDOFF-002.md` | T |
| C19 | `.collab/inbox/EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1.md` | `.collab/intake/EXT-2026-12-16-C-A-CGW-COMFYSTATUS-EXPOSE-WHITELIST-v1.md` | T |
| C20 | `.collab/inbox/EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1.md` | `.collab/intake/EXT-2026-12-16-C-A-CGW-COMFYSTATUS-SCHEMA-RESTORE-v1.md` | T |
| C21 | `.collab/inbox/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1.md` | `.collab/intake/EXT-2026-12-16-C-A-CGW-UPLOADROUTE-v1.md` | T |
| C22 | `.collab/inbox/EXT-2026-12-17-A-CSIDE-DISPUTE-v1.md` | `.collab/intake/EXT-2026-12-17-A-CSIDE-DISPUTE-v1.md` | T |
| C23 | `.collab/inbox/EXT-2026-12-17-A-CSIDE-REPLY-REV2-DISPUTE-v1.md` | `.collab/intake/EXT-2026-12-17-A-CSIDE-REPLY-REV2-DISPUTE-v1.md` | T |
| C24 | `.collab/inbox/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md` | `.collab/intake/EXT-2026-12-17-C-F05ARTIFACTEVIDENCE-v1.md` | T |
| C25 | `.collab/inbox/EXT-2026-12-17-F05SIGPROBE-PB-v1.md` | `.collab/intake/EXT-2026-12-17-F05SIGPROBE-PB-v1.md` | T |
| C26 | `.collab/inbox/EXT-2026-12-17-U05YOLOEWEIGHTS-v1.md` | `.collab/intake/EXT-2026-12-17-U05YOLOEWEIGHTS-v1.md` | T |
| C27 | `.collab/inbox/EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1.md` | `.collab/intake/EXT-2026-12-18-C-SIDE-PRODUCER-ISSUES-TICKET-v1.md` | T |
| C28 | `.collab/inbox/EXT-2026-12-19-A-C-DISPATCH-STALL-REPLY-ACK-v1.md` | `.collab/intake/EXT-2026-12-19-A-C-DISPATCH-STALL-REPLY-ACK-v1.md` | T |
| C29 | `.collab/inbox/EXT-2026-12-19-A-C-HOSTROOTCAUSE-FOLLOWUP-v1.md` | `.collab/intake/EXT-2026-12-19-A-C-HOSTROOTCAUSE-FOLLOWUP-v1.md` | T |
| C30 | `.collab/inbox/EXT-2026-12-19-A-DITFASTFAIL-ADDENDUM-10PAIRS-v1.md` | `.collab/intake/EXT-2026-12-19-A-DITFASTFAIL-ADDENDUM-10PAIRS-v1.md` | T |
| C31 | `.collab/inbox/EXT-2026-12-19-A-DITFASTFAIL-ADDENDUM-1217PAIRS-v1.md` | `.collab/intake/EXT-2026-12-19-A-DITFASTFAIL-ADDENDUM-1217PAIRS-v1.md` | T |
| C32 | `.collab/inbox/EXT-2026-12-19-A-DITFASTFAIL-INQ-v1.md` | `.collab/intake/EXT-2026-12-19-A-DITFASTFAIL-INQ-v1.md` | T |
| C33 | `.collab/inbox/EXT-2026-12-19-AC-UPLOADR-3REQ-v1.md` | `.collab/intake/EXT-2026-12-19-AC-UPLOADR-3REQ-v1.md` | T |
| C34 | `.collab/inbox/EXT-2026-12-19-C-A-DISPATCH-STALL-TICKET-v1.md` | `.collab/intake/EXT-2026-12-19-C-A-DISPATCH-STALL-TICKET-v1.md` | T |
| C35 | `.collab/inbox/EXT-2026-12-19-C-ARTFETCH-VIEWROUTE-TICKET-v1.md` | `.collab/intake/EXT-2026-12-19-C-ARTFETCH-VIEWROUTE-TICKET-v1.md` | T |
| C36 | `.collab/inbox/EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET-v1.md` | `.collab/intake/EXT-2026-12-19-C-CONSOLE-HOSTROOTCAUSE-TICKET-v1.md` | T |
| C37 | `.collab/inbox/EXT-2026-12-19-CB-AUDIOARTIFACT-TICKET-v1.md` | `.collab/intake/EXT-2026-12-19-CB-AUDIOARTIFACT-TICKET-v1.md` | T |
| C38 | `.collab/inbox/EXT-2026-12-20-A-ENGINE-DEATH-REPORT-v1.md` | `.collab/intake/EXT-2026-12-20-A-ENGINE-DEATH-REPORT-v1.md` | T |
| C39 | `.collab/inbox/EXT-2026-12-20-A-G2-LIGHTPROBE-V1V4-STATUS-v1.md` | `.collab/intake/EXT-2026-12-20-A-G2-LIGHTPROBE-V1V4-STATUS-v1.md` | T |
| C40 | `.collab/inbox/EXT-2026-12-20-A-REGISTRY3-RECHECK-CLOSE-v1.md` | `.collab/intake/EXT-2026-12-20-A-REGISTRY3-RECHECK-CLOSE-v1.md` | T |
| C41 | `.collab/inbox/EXT-2026-12-20-A-TASKREAD-G2CHASE-v1.md` | `.collab/intake/EXT-2026-12-20-A-TASKREAD-G2CHASE-v1.md` | T |
| C42 | `.collab/inbox/EXT-2026-12-20-A-V1V4-PROXY-FIRE-v1.md` | `.collab/intake/EXT-2026-12-20-A-V1V4-PROXY-FIRE-v1.md` | T |
| C43 | `.collab/inbox/EXT-REPLY-2026-12-13-CONTRACT-REV-CHECKOUT-C2-ACK-v1.md` | `.collab/intake/EXT-REPLY-2026-12-13-CONTRACT-REV-CHECKOUT-C2-ACK-v1.md` | T |
| C44 | `.collab/inbox/EXT-REPLY-2026-12-13-MODULE-MATRIX-v1.md` | `.collab/intake/EXT-REPLY-2026-12-13-MODULE-MATRIX-v1.md` | T |
| C45 | `.collab/inbox/EXT-REPLY-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1.md` | `.collab/intake/EXT-REPLY-2026-12-13-PLUGIN-CONTRACT-C2-CHECKOUT-v1.md` | T |
| C46 | `.collab/inbox/EXT-REPLY-20261211-KEYSYM-C2-ACK.md` | `.collab/intake/EXT-REPLY-20261211-KEYSYM-C2-ACK.md` | T |
| C47 | `.collab/inbox/EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK-C2-ACK-v1.md` | `.collab/intake/EXT-REPLY-20261213-MODULE-MATRIX-C1-FEEDBACK-C2-ACK-v1.md` | T |
| C48 | `.collab/inbox/EXT-REPLY-20261213-SKELETON-C2-CONFLICTCHECK-C2-v1.md` | `.collab/intake/EXT-REPLY-20261213-SKELETON-C2-CONFLICTCHECK-C2-v1.md` | T |
| C49 | `.collab/inbox/EXT-REPLY-20261219-A-BATCH-ACK-AND-3Q-ACCEPT-v1.md` | `.collab/intake/EXT-REPLY-20261219-A-BATCH-ACK-AND-3Q-ACCEPT-v1.md` | T |
| C50 | `.collab/inbox/EXT-REPLY-20261219-A-PREFIXFIX-LIVEVERDICT-v1.md` | `.collab/intake/EXT-REPLY-20261219-A-PREFIXFIX-LIVEVERDICT-v1.md` | T |
| C51 | `.collab/inbox/EXT-REPLY-20261219-A-THREAD-CLOSE-v1.md` | `.collab/intake/EXT-REPLY-20261219-A-THREAD-CLOSE-v1.md` | T |
| C52 | `.collab/inbox/EXT-REPLY-20261219-A-VISQUERY-SELFRESULT-v1.md` | `.collab/intake/EXT-REPLY-20261219-A-VISQUERY-SELFRESULT-v1.md` | T |
| C53 | `.collab/inbox/EXT-llmproxy-fp-gate-reg-2026-12-11-v2.md` | `.collab/intake/EXT-llmproxy-fp-gate-reg-2026-12-11-v2.md` | T |
| C54 | `.collab/inbox/EXT-llmproxy-probeleg-restored-notify-2026-12-11.md` | `.collab/intake/EXT-llmproxy-probeleg-restored-notify-2026-12-11.md` | T |
| C55 | `.collab/inbox/EXT-reply-fpgatereg-receipt-2026-12-11.md` | `.collab/intake/EXT-reply-fpgatereg-receipt-2026-12-11.md` | T |
| C56 | `.collab/inbox/HU-20261217-1.md` | `.collab/intake/HU-20261217-1.md` | T |
| C57 | `.collab/inbox/HU-20261217-2.md` | `.collab/intake/HU-20261217-2.md` | T |
| C58 | `.collab/inbox/INTK-1211-REJIP-ORDER.md` | `.collab/intake/INTK-1211-REJIP-ORDER.md` | T |
| C59 | `.collab/inbox/ISSUE-INTAKE-20261225-ERRATA-11.md` | `.collab/intake/ISSUE-INTAKE-20261225-ERRATA-11.md` | T |
| C60 | `.collab/inbox/ISSUE-INTAKE-20261225-R2.md` | `.collab/intake/ISSUE-INTAKE-20261225-R2.md` | T |
| C61 | `.collab/inbox/ISSUE-INTAKE-20261225.md` | `.collab/intake/ISSUE-INTAKE-20261225.md` | U |
| C62 | `.collab/inbox/ISSUE-NEW-REPLIES-INTAKE-20261230.md` | `.collab/intake/ISSUE-NEW-REPLIES-INTAKE-20261230.md` | U |
| C63 | `.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md` | `.collab/intake/ISSUE-REPLY-403-INTAKE-20261229.md` | U |
| C64 | `.collab/inbox/ISSUES-DISPOSITION-20261225.md` | `.collab/intake/ISSUES-DISPOSITION-20261225.md` | T |

**断链风险登记（已知、不修复正文）**：`.collab/outbox/ISSUE12-REPLY-20261229*.md` 证据落点引用 `.collab/inbox/ISSUE-REPLY-403-INTAKE-20261229.md` 与 `.collab/inbox/ISSUE-NEW-REPLIES-INTAKE-20261230.md`；`.collab/architect/复核-ISSUE12-REPLY方案正确性-20261230.md` 等亦有 `inbox/` 引用。外发件原件 append-only 冻结，**引用面零改动**；施工回流件须附上表 C1–C64 旧址→新址映射（72 行）作为查表依据，未来引用一律写新址。

### 2.2 G-5 `architect/` 分面迁移映射（99 件逐件）

**分类规则（前缀→归属，逐件标注 T/U：T 件 `git mv`，U 件 `mv`＋`git add` 入链；留位 T 件零动作仅核验、留位 U 件直接 `git add`；T/U 以 `git ls-files` 现读逐件核对）**：

| 前缀/形制 | 归属 | 理由 |
|---|---|---|---|
| `设计-*.md`、`G-*-design-*.md`、`G-1入链核对-*`（核对报告非设计？见逐件注） | 留 `architect/` | 设计类（用户裁定只留设计/裁定/ADR/评估） |
| `裁决-*.md`、`裁定-*.md`、`裁面-*.md`、`观察项清除判词-*`、`会签意见-*`、`放行-*` | `.collab/decisions/` | 裁定/决策类（`decisions/` 现读存在，29 件，`DECISIONS.md`/`D-*`/`HR-*` 形制已在岗） |
| `勘误-*.md`、`勘正-*.md`、`口径-*.md`、`复核-*.md`、`技术所有权复核-*`、`技术闸收敛-*`、`治理盘点-*`、`结构原则拆票-*`、`结构原则评估-*`、`评估-*`、`三书新鲜度审计-*`、`产品级文档新鲜度审计-*`、`对策分析-*`、`registry-consume-对表读数-*`、`cond-cache-kernel-spec-*`（内容稿）、`G-7-keyauth双实现对拍-*` | `.collab/audits/` | 复核/审计/评估/对拍类——**评估类例外**：用户裁定 architect/ 留「评估」，但本批 `评估-*.md` 与 `结构原则评估-*` 实为审计/复核链产物（前者为离线脚本评估、后者为结构原则评估），按文件名语义迁 `audits/`；若主理人对「评估」有留位清单则以该清单为准（§五 未决 2） |
| `*-架构席位签-*`、`*-架构PRD接收签-*`、`*-架构交付签-*`、`*-架构生成签-*`（22 件）、`签批-*`、`签认批-*` | `.collab/returns/` | 签批/签认类（`returns/` 现读 31 件，`*RETURN*`/`*-COMMIT`/`TK-*` 回流形制已在岗） |
| `回执-*` | `.collab/returns/` | 回执类 |
| `指令单-*` | `.collab/tickets/` | 指令单类（`tickets/` 现读 144 件，`TK-*`/`OPS-*` 形制已在岗；`tickets/` 现有形制＝施工/派单票，指令单属派单语义） |
| `ADR-*.md` | 留 `architect/` | ADR 类（用户裁定留位） |
| `契约书JQ4-*.md`、`proc-tree-rule-*.md` | 留 `architect/` | 前者为契约修订段落件（架构侧内容稿，非 docs/ 本体）；后者为设计白纸（自述「性质＝设计白纸」） |

迁移后 `architect/` 残留应为 **37 件**（设计 25＋ADR 4＋留位 2＋核对/评估留位 6，逐件见下表留位行）。**同名冲突已核实**：`architect/` 文件名与 `decisions/`/`returns/`/`audits/`/`tickets/` 四目录交集均为空集（现读求交）。迁移后历史引用断链风险同 §2.1 口径：回流件附 62 行旧址→新址映射，引用面零改动（已入链引用如 `口径-B侧校验表建议-ISSUE12-20261229-v2.md` 被 outbox v9 件内修订说明以 sha256 锚定——原件冻结，映射表查表）。

**逐件映射表（62 迁出 / 37 留位）**

留位（37 件，零动作，仅入链 U 件）：

| # | 文件 | 跟踪 | 类别 |
|---|---|---|---|
| L1 | `G-10-import-normalize-design-20261231.md` | T | 设计 |
| L2 | `G-11-instance-segment-mapping-design-20261231.md` | T | 设计 |
| L3 | `G-12-structure-expand-design-20261231.md` | T | 设计 |
| L4 | `G-13-scatter-cleanup-design-20261231.md` | T | 设计 |
| L5 | `G-3-ignore-config-bak-pre-design-20261231.md` | T | 设计 |
| L6 | `proc-tree-rule-20261215.md` | T | 设计白纸 |
| L7 | `G-8-split-gateway-registry-design-20261230.md` | U | 设计 |
| L8 | `G-9-split-gateway-decl-weights-design-20261231.md` | U | 设计 |
| L9 | `ADR-EXPVIZ-vport暴露面裁定-20261216.md` | T | ADR |
| L10 | `ADR-EXTENUM-产出物透传律裁定-20261220.md` | T | ADR |
| L11 | `ADR-GWFACADE-门面状态面聚合化裁定-20261220.md` | T | ADR |
| L12 | `ADR-WSEQUIV-WS透传等价律裁定-20261220.md` | T | ADR |
| L13 | `契约书JQ4-contract-jq4-修订段-20261216.md` | T | 契约修订段 |
| L14 | `设计-8080别名400重试-20261228.md` | U | 设计 |
| L15 | `设计-AB两腿准入时序-20261225.md` | T | 设计 |
| L16 | `设计-CONDCACHE-WRITEBACK-DECPLUE-20261226.md` | U | 设计 |
| L17 | `设计-CONDCACHE-WRITEBACK-DECPLUE-20261226-修订1.md` | U | 设计 |
| L18 | `设计-TE-SM-ADAPT去拦恢复正常分段-20261226.md` | U | 设计 |
| L19 | `设计-TE-SM-ADAPT去拦恢复正常分段-20261226-修订1.md` | U | 设计 |
| L20 | `设计-TE-SM-ADAPT去拦恢复正常分段-20261226-修订2.md` | U | 设计 |
| L21 | `设计-VRAM准入拒发腿退役-20261226.md` | U | 设计 |
| L22 | `设计-data语义分家-20261225.md` | U | 设计 |
| L23 | `设计-history回显原始图-第二刀-20261223.md` | T | 设计 |
| L24 | `设计-mmd权重资源布局-20261222.md` | T | 设计 |
| L25 | `设计-music3-cond共享扫描标量边豁免-20261225.md` | T | 设计 |
| L26 | `设计-三刀任务链-20261224.md` | T | 设计 |
| L27 | `设计-两卡对称-20261223.md` | T | 设计 |
| L28 | `设计-介质剖面-20261224.md` | T | 设计 |
| L29 | `设计-卡级互斥律-CARDMUTEX-20261221.md` | U | 设计 |
| L30 | `设计-双接入兼容-明文key直通腿-20261225.md` | U | 设计 |
| L31 | `设计-摘除latent-cache注入器-20261223.md` | T | 设计 |
| L32 | `设计-注册表hash状态与全局统一内容同步-20261229.md` | U | 设计 |
| L33 | `设计-注册表同步接口-20261225.md` | T | 设计 |
| L34 | `设计-网关唯一权重寻址-20261228.md` | T | 设计 |
| L35 | `设计-驻留感知准入-20261225.md` | U | 设计 |
| L36 | `G-1入链核对-在途diff-20261230.md` | U | 入链核对（工程师席落笔，但归属 architect/ 盘点射程；留位理由：入链核对属设计前置核查件，与 G-1 设计链同簇，迁 audits/ 会拆散 G-1 链） |
| L37 | `结构原则评估-models-plugins-data-archive-20261230.md` | U | 评估（用户裁定留「评估」；本批唯一以「评估」命名的结构原则评估件，留 architect/ 保持拆票链 L36–L37 邻接；其余 `评估-统一分段拆分离线脚本` 迁 audits/——理由见 §五 未决 2 备查） |

迁出至 `.collab/decisions/`（17 件：10 T＋7 U）：

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| D1 | `.collab/architect/裁决-C侧缓存防护-空caption拒存-20261222-v1.md` | `.collab/decisions/裁决-C侧缓存防护-空caption拒存-20261222-v1.md` | U |
| D2 | `.collab/architect/裁决-PREVIEW-二进制帧差异线-20261221.md` | `.collab/decisions/裁决-PREVIEW-二进制帧差异线-20261221.md` | T |
| D3 | `.collab/architect/裁决-插件key闸收归-20261222-v1.md` | `.collab/decisions/裁决-插件key闸收归-20261222-v1.md` | U |
| D4 | `.collab/architect/裁定-C侧registry_face定位与注册表消费架构-20261229.md` | `.collab/decisions/裁定-C侧registry_face定位与注册表消费架构-20261229.md` | U |
| D5 | `.collab/architect/裁定翻新-票2-models落点-20261230.md` | `.collab/decisions/裁定翻新-票2-models落点-20261230.md` | T |
| D6 | `.collab/architect/裁面-GWFACADE-十二甲-20261220.md` | `.collab/decisions/裁面-GWFACADE-十二甲-20261220.md` | T |
| D7 | `.collab/architect/裁面-SAFELOAD-立项-20261220.md` | `.collab/decisions/裁面-SAFELOAD-立项-20261220.md` | T |
| D8 | `.collab/architect/裁面-Y1Y2BAT-20261215.md` | `.collab/decisions/裁面-Y1Y2BAT-20261215.md` | T |
| D9 | `.collab/architect/裁面-ZOMBIECLEAN-处置-20261220.md` | `.collab/decisions/裁面-ZOMBIECLEAN-处置-20261220.md` | T |
| D10 | `.collab/architect/裁面-facade术语清算-20261215.md` | `.collab/decisions/裁面-facade术语清算-20261215.md` | T |
| D11 | `.collab/architect/裁面-租约随票登记与钩子装载态-20261215.md` | `.collab/decisions/裁面-租约随票登记与钩子装载态-20261215.md` | T |
| D12 | `.collab/architect/观察项清除判词-ISSUE12-20261229.md` | `.collab/decisions/观察项清除判词-ISSUE12-20261229.md` | U |
| D13 | `.collab/architect/会签意见-注册表直消费-20261217.md` | `.collab/decisions/会签意见-注册表直消费-20261217.md` | T |
| D14 | `.collab/architect/放行-OBSFACE签注面值出账-20261215.md` | `.collab/decisions/放行-OBSFACE签注面值出账-20261215.md` | T |
| D15 | `.collab/architect/技术闸收敛-推荐默认值-20261230.md` | `.collab/decisions/技术闸收敛-推荐默认值-20261230.md` | U |
| D16 | `.collab/architect/技术闸收敛-推荐默认值-20261230-v2.md` | `.collab/decisions/技术闸收敛-推荐默认值-20261230-v2.md` | U |
| D17 | `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` | `.collab/decisions/结构原则拆票-models-plugins-data-archive-20261230-v2.1.md` | U |

> D17 注：`结构原则拆票-*` 三件中 v2.1 终审件（被 5 个提交以 sha256 锚定的拆票本体）迁 decisions/（拆票属决策链产物，`decisions/` 已有 `DECISIONS-CARDMUTEX-草案` 等拆票草案形制）；v2 与 v1 见 A9–A10——三件同簇分置两目录（终审件 decisions/、修订史 audits/）以保持「终审件在决策面、过程稿在审计面」口径，理由写死。

迁出至 `.collab/audits/`（17 件：5 T＋12 U）：

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| A1 | `.collab/architect/勘正-票5验收#1口径-20261230.md` | `.collab/audits/勘正-票5验收#1口径-20261230.md` | T |
| A2 | `.collab/architect/勘误-裁定registry_face-B侧身份纠正-20261229.md` | `.collab/audits/勘误-裁定registry_face-B侧身份纠正-20261229.md` | U |
| A3 | `.collab/architect/口径-B侧校验表建议-ISSUE12-20261229.md` | `.collab/audits/口径-B侧校验表建议-ISSUE12-20261229.md` | U |
| A4 | `.collab/architect/口径-B侧校验表建议-ISSUE12-20261229-v2.md` | `.collab/audits/口径-B侧校验表建议-ISSUE12-20261229-v2.md` | U |
| A5 | `.collab/architect/复核-ISSUE12-REPLY方案正确性-20261230.md` | `.collab/audits/复核-ISSUE12-REPLY方案正确性-20261230.md` | U |
| A6 | `.collab/architect/复核-对策分析与取证-N1N2N3-20261230.md` | `.collab/audits/复核-对策分析与取证-N1N2N3-20261230.md` | U |
| A7 | `.collab/architect/技术所有权复核-8080别名400-20261228.md` | `.collab/audits/技术所有权复核-8080别名400-20261228.md` | U |
| A8 | `.collab/architect/治理盘点-落盘错位与分包模块划分-20261230.md` | `.collab/audits/治理盘点-落盘错位与分包模块划分-20261230.md` | U |
| A9 | `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230-v2.md` | `.collab/audits/结构原则拆票-models-plugins-data-archive-20261230-v2.md` | U |
| A10 | `.collab/architect/结构原则拆票-models-plugins-data-archive-20261230.md` | `.collab/audits/结构原则拆票-models-plugins-data-archive-20261230.md` | U |
| A11 | `.collab/architect/评估-统一分段拆分离线脚本-20261229.md` | `.collab/audits/评估-统一分段拆分离线脚本-20261229.md` | U |
| A12 | `.collab/architect/三书新鲜度审计-20261216.md` | `.collab/audits/三书新鲜度审计-20261216.md` | T |
| A13 | `.collab/architect/产品级文档新鲜度审计-20261216.md` | `.collab/audits/产品级文档新鲜度审计-20261216.md` | T |
| A14 | `.collab/architect/对策分析-A侧新回复N1N2N3-20261230.md` | `.collab/audits/对策分析-A侧新回复N1N2N3-20261230.md` | U |
| A15 | `.collab/architect/registry-consume-对表读数-20261217.md` | `.collab/audits/registry-consume-对表读数-20261217.md` | T |
| A16 | `.collab/architect/cond-cache-kernel-spec-内容稿-v1.md` | `.collab/audits/cond-cache-kernel-spec-内容稿-v1.md` | T |
| A17 | `.collab/architect/G-7-keyauth双实现对拍-20261230.md` | `.collab/audits/G-7-keyauth双实现对拍-20261230.md` | U |

> audits/ 迁出 17 件（A1–A17）。

迁出至 `.collab/returns/`（26 件：26 T＋0 U；迁入 `.collab/returns/` 平面层，不入 `architect/`/`engineer/` 子目录）：

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| R1 | `.collab/architect/2026-12-17-REFWIRE-架构席位签-v1.md` | `.collab/returns/2026-12-17-REFWIRE-架构席位签-v1.md` | T |
| R2 | `.collab/architect/2026-12-17-REGCONSUME-架构席位签-v1.md` | `.collab/returns/2026-12-17-REGCONSUME-架构席位签-v1.md` | T |
| R3 | `.collab/architect/2026-12-17-SWITCHCTRL-架构席位签-v1.md` | `.collab/returns/2026-12-17-SWITCHCTRL-架构席位签-v1.md` | T |
| R4 | `.collab/architect/2026-12-18-CONDCACHE-架构PRD接收签-v1.md` | `.collab/returns/2026-12-18-CONDCACHE-架构PRD接收签-v1.md` | T |
| R5 | `.collab/architect/2026-12-18-CONDCACHE-架构交付签-v1.md` | `.collab/returns/2026-12-18-CONDCACHE-架构交付签-v1.md` | T |
| R6 | `.collab/architect/2026-12-18-CONDCACHE-架构生成签-v1.md` | `.collab/returns/2026-12-18-CONDCACHE-架构生成签-v1.md` | T |
| R7 | `.collab/architect/2026-12-18-CONDENSEG-架构席位签-v1.md` | `.collab/returns/2026-12-18-CONDENSEG-架构席位签-v1.md` | T |
| R8 | `.collab/architect/2026-12-18-REFLATENT-架构PRD接收签-v1.md` | `.collab/returns/2026-12-18-REFLATENT-架构PRD接收签-v1.md` | T |
| R9 | `.collab/architect/2026-12-18-REFLATENT-架构交付签-v1.md` | `.collab/returns/2026-12-18-REFLATENT-架构交付签-v1.md` | T |
| R10 | `.collab/architect/2026-12-18-REFLATENT-架构生成签-v1.md` | `.collab/returns/2026-12-18-REFLATENT-架构生成签-v1.md` | T |
| R11 | `.collab/architect/2026-12-19-DITOUT-架构PRD接收签-v1.md` | `.collab/returns/2026-12-19-DITOUT-架构PRD接收签-v1.md` | T |
| R12 | `.collab/architect/2026-12-19-DITOUT-架构交付签-v1.md` | `.collab/returns/2026-12-19-DITOUT-架构交付签-v1.md` | T |
| R13 | `.collab/architect/2026-12-19-DITOUT-架构生成签-v1.md` | `.collab/returns/2026-12-19-DITOUT-架构生成签-v1.md` | T |
| R14 | `.collab/architect/2026-12-19-LLMCOCAP-架构PRD接收签-v1.md` | `.collab/returns/2026-12-19-LLMCOCAP-架构PRD接收签-v1.md` | T |
| R15 | `.collab/architect/2026-12-19-LLMCOCAP-架构交付签-v1.md` | `.collab/returns/2026-12-19-LLMCOCAP-架构交付签-v1.md` | T |
| R16 | `.collab/architect/2026-12-19-LLMCOCAP-架构生成签-v1.md` | `.collab/returns/2026-12-19-LLMCOCAP-架构生成签-v1.md` | T |
| R17 | `.collab/architect/2026-12-19-P5GATE-架构PRD接收签-v1.md` | `.collab/returns/2026-12-19-P5GATE-架构PRD接收签-v1.md` | T |
| R18 | `.collab/architect/2026-12-19-P5GATE-架构交付签-v1.md` | `.collab/returns/2026-12-19-P5GATE-架构交付签-v1.md` | T |
| R19 | `.collab/architect/2026-12-19-P5GATE-架构生成签-v1.md` | `.collab/returns/2026-12-19-P5GATE-架构生成签-v1.md` | T |
| R20 | `.collab/architect/2026-12-19-VISQUERY-架构PRD接收签-v1.md` | `.collab/returns/2026-12-19-VISQUERY-架构PRD接收签-v1.md` | T |
| R21 | `.collab/architect/2026-12-19-VISQUERY-架构交付签-v1.md` | `.collab/returns/2026-12-19-VISQUERY-架构交付签-v1.md` | T |
| R22 | `.collab/architect/2026-12-19-VISQUERY-架构生成签-v1.md` | `.collab/returns/2026-12-19-VISQUERY-架构生成签-v1.md` | T |
| R23 | `.collab/architect/签批-PREVIEW-节点12-20261221.md` | `.collab/returns/签批-PREVIEW-节点12-20261221.md` | T |
| R24 | `.collab/architect/签认批-BRIDGECID-节点123-20261220.md` | `.collab/returns/签认批-BRIDGECID-节点123-20261220.md` | T |
| R25 | `.collab/architect/签认批-ZOMBIECLEAN补签-20261220.md` | `.collab/returns/签认批-ZOMBIECLEAN补签-20261220.md` | T |
| R26 | `.collab/architect/回执-BRIDGECID-缺陷开票-20261220.md` | `.collab/returns/回执-BRIDGECID-缺陷开票-20261220.md` | T |

> R1–R22 共 22 件签件（`架构席位签` 3＋`架构PRD接收签/交付签/生成签` 19），R23–R25 签批/签认批 3 件，R26 回执 1 件；returns/ 实际迁出 26 件（R1–R26）。

迁出至 `.collab/tickets/`（2 件：2 T；迁入 `.collab/tickets/` 平面层，不入 `drafts/` 子目录）：

| # | 旧路径 | 新路径 | T/U |
|---|---|---|---|
| T1 | `.collab/architect/指令单-APIDOCv2-术语与面值勘正-20261215.md` | `.collab/tickets/指令单-APIDOCv2-术语与面值勘正-20261215.md` | T |
| T2 | `.collab/architect/指令单-APIDOCv2-术语与面值勘正-20261215-R2.md` | `.collab/tickets/指令单-APIDOCv2-术语与面值勘正-20261215-R2.md` | T |

**复算（写死，验收门）**：留位 37（21 T＋16 U）＋decisions 17（10 T＋7 U）＋audits 17（5 T＋12 U）＋returns 26（26 T）＋tickets 2（2 T）＝**99**；T 64＋U 35＋本设计件本身 1＝**100**，与 §1.3 磁盘 100 件闭合。施工前执行席先跑 §四 A-0 盘点命令逐件核对无遗漏、无重复后才动手。

### 2.3 G-6 outbox 收口索引件

- **落点**：新建 `.collab/outbox/INDEX.md`（现读不存在，§1.4）。索引件本身随本票 `git add` 入链（16 件外发件全未跟踪，索引件与其同批入链）。
- **终版指针（写死）**：
  - ISSUE12 回执终版：`ISSUE12-REPLY-20261229-v9.md`（拟发段逐字节与 v8 相同，外发门字段已回填，双审报告 `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v8-20261230.md` PASS）。注：v9 件内标题行误载「v6」字样（append-only 链头遗留），指针以文件名 v9 为准，索引件须注记该遗留且不改正文。
  - PLATFORM-DEFECT 终版：`PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v3.md`（拟发段与 v2 逐字节相同，外发门值形回填）。
- **已外发版本登记（写死）**：现读 16 件中**无任何一版已外发**——`已外发` 字样零命中，正式版状态头均为「未发」，`FOR-POST` 变体无状态头。索引件须如实登记「已外发版本：无」并逐版标注「未发」，**不得把 v9/v3 写成已外发**（它们仅为外发准备件）。登记表字段：版本文件、状态头原文、双审报告指针（v8 双审 PASS / PLATFORM-DEFECT v2 外发审查 PASS）、终版/非终版。v1–v8 旧版保留不删（append-only 链）。
- **FOR-POST 变体处置（二选一，写死）**：**保留原名原位＋索引标注**，不迁子目录。理由：`FOR-POST` 文件名已是分面标记（切段投稿件，`# 拟发正文` 标题行、无元数据/状态头）；迁入子目录会破坏 v3/v5/v7/v9 正式版与投稿变体的同名邻接与 sha 对拍习惯（v9 件内修订说明以 sha256 锚定 v5 与 v5-FOR-POST 原件）。索引件须逐枚标注「投稿变体，非正式版；正式版见同名无 `-FOR-POST` 后缀件」。
- **索引件内容闭集**：① 终版指针表（2 行）；② 已外发登记（无＋逐版未发表，16 行）；③ FOR-POST 变体分面标注（4 行）；④ 版本链保留声明（v1–v8、PLATFORM-DEFECT v1/v2 保留不删）；⑤ 断链注记（ISSUE12 正式版证据落点引用 `inbox/` 旧址，查 §2.1 映射表）。

### 2.4 G-2 eval 入链

- **入链集合：56 件**（59 盘点件减 3 枚 `__pycache__/*.pyc`，已被 `.gitignore:23` 忽略，排除）。含 42 枚 `.png`、6 枚 `.jsonl`、3 枚 `.py`、2 枚 `.md`、1 枚 `.json`、2 枚 `.log`。
- **`.gitignore` 修补**：在 `*.log`（第 20 行）后补 `!eval/flux-bench/runs/*.log` 例外行，使两枚 `.log` 可入链（理由见 §1.5）；不改 `__pycache__/` 与 `*.pyc` 规则。
- **新建 `eval/README.md`**（仓级收口说明，内容闭集）：
  1. 测评目的：flux2/flux3 本地标准化测评（GenEval/T2I-CompBench/DrawBench 式维度本地实测，不依赖官方 Elo），直投 ComfyUI 1101 DiT-only 宿主，纯文生图测权重生成能力。
  2. `flux-bench/` 结构：`run_bench.py`（生成）/`score.py`（评分）/`templates.py`（BUILDERS 注册表）/`prompts/prompts.json`（提示词集）/`runs/`（`full-20261223`、`smoke-flux2`、`smoke-flux3` 三个运行目录）/`README.md`（维度与口径详表）/`RESULTS-20261223.md`（2026-12-23 结果）。
  3. 复现命令（现读自 `flux-bench/README.md`）：`$PY eval/flux-bench/run_bench.py --models flux2,flux3 --limit 12 --seed 42`（`PY` 为 ComfyUI venv python）；评分 `$PY eval/flux-bench/score.py --run eval/flux-bench/runs/<run_id>`；前置：1101 宿主在岗、8787 VLM 裁判在岗（`muse-glimmer-1.5-30b`）。
  4. 结果口径：seed 42、1024×1024、flux2 6 步/flux3 16 步；VLM 裁判为本地 30B 非人工标注，断言式评分为主、质量分仅参考；flux3 不接 prompt upsampler，测的是当前实装口径，与官方含 upsampler 评测不可直接比较；文本渲染走 RapidOCR，无则降级 VLM 读图并标注。
- **STRUCTURE.md 补登记**：`eval/` 加入 §二「保留现位区」枚举（`config-examples/` · `service-examples/` · `tests/` · `legacy/` · `.collab/` · `eval/`），并在 §五目录语义表补一行 `eval/` 语义（flux-bench 本地测评资产，正式资产入链）。不入 §二六区枚举、不计 §四白名单十一件（§1.6 已证机检行数不变）。改面属 `docs/`，施工票写域含 `docs/STRUCTURE.md`（§三），执行席落笔。

---

## §三 写域闭集（四票合并一张施工票）

**git mv 集合**：§2.1 C1–C60、C64（61 件）；§2.2 迁出 T 件 43 件（decisions 10＋audits 5＋returns 26＋tickets 2）＋留位 T 件 21 件零动作仅核验。**git add 入链集合**：§2.1 A1–A5、B1–B3、C61–C63（11 件）；§2.2 U 件 35 件（迁出 U 19＋留位 U 16）＋本设计件本身 1 件；§2.3 outbox 16 件＋新建 INDEX.md（17 件）；§2.4 eval 56 件。计数闭合：迁出 62（decisions 17＋audits 17＋returns 26＋tickets 2）＋留位 37（T 21＋U 16）＝99；T 64（21＋43）＋U 35＋设计件 1＝100。

**新建文件集合**：`.collab/outbox/INDEX.md`、`eval/README.md`（2 件）。

**改动文件集合（仅 2 件）**：`.gitignore`（补 1 行例外）、`docs/STRUCTURE.md`（补 `eval/` 保留现位区登记）。

**禁改面（写死）**：
- 全部代码域（`gateway/`、`plugins/`、`monitor/`、`reporting/`、仓根 `.py`/`.bat`/`.sh`）零触。
- `tests/` 零触（本票无测试面）。
- `docs/` 仅 `STRUCTURE.md` 两处登记，余下 docs/ 件零触。
- `.archive/`、`.collab/evidence/`、`.collab/drafts/`、`.collab/product/`、`.collab/research/`、`.collab/board/`、`.collab/commitments/`、`.collab/config/`、`.collab/ledger/` 零触。
- 全部已入链文件正文零改：迁移仅改路径，不改内容（append-only 外发件与审计件冻结）。
- `.collab/audits/` 77 枚未跟踪存量件本票**不入链**（仅接纳 §2.1/§2.2 迁入的 22 件），见 §五 未决 1。
- 零服务重启、零进程操作、零外发、零网络动作。

**纯协作面文件操作**：本票全部动作为 `git mv`/`mv`/`git add`/`rmdir`/两文件新建/两文件行级补登记，零代码、零服务重启。

---

## §四 验收清单（可复算命令，施工后逐条跑）

- **A-0 盘点门（施工前）**：`git ls-files` 全量比对磁盘，确认 §2.1（72 件）、§2.2（99 件：37 留位＋62 迁出，T 64＋U 35；另本设计件本身 1 件未跟踪随本票入链）、§2.3（16 件）、§2.4（56 入链＋3 排除）逐件归属无遗漏、无重复；任一差额停手回报。
- **A-1 旧目录零文件**：`find .collab/audit .collab/design .collab/inbox -type f | wc -l` → `0`；且 `test ! -d .collab/audit && test ! -d .collab/design && test ! -d .collab/inbox` → 通过。
- **A-2 audits/designs/intake 计数**：`git ls-files .collab/audits/ | wc -l` → 254（232 既有已跟踪＋22 迁入）；`git ls-files .collab/designs/ | wc -l` → 5（2＋3）；`git ls-files .collab/intake/ | wc -l` → 77（13＋64）。
- **A-3 architect/ 只剩设计类**：`ls .collab/architect/ | wc -l` → 38（含本设计件本身 1 件；37 件 §2.2 留位＋设计件本身）；入链后 `git ls-files .collab/architect/ | wc -l` → 38；且 `ls .collab/architect/ | grep -vE '^(设计-|G-.*-design-|ADR-|proc-tree-rule-|契约书JQ4-|G-1入链核对-|结构原则评估-)' | wc -l` → `0`。
- **A-4 decisions/returns/tickets 增量**：`git ls-files .collab/decisions/ | wc -l` → 39（22＋17）；`git ls-files .collab/returns/ | wc -l` → 168（142＋26）；`git ls-files .collab/tickets/ | wc -l` → 123（121＋2）。
- **A-5 索引件终版指针**：`grep -c 'ISSUE12-REPLY-20261229-v9.md' .collab/outbox/INDEX.md` ≥ 1 且 `grep -c 'PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v3.md' .collab/outbox/INDEX.md` ≥ 1；`grep -n '已外发版本：无' .collab/outbox/INDEX.md` 命中；`grep -c '投稿变体' .collab/outbox/INDEX.md` → 4。
- **A-6 eval 已跟踪计数**：`git ls-files eval/ | wc -l` → 56；`git ls-files eval/ | grep -c '\.pyc$'` → `0`；`git ls-files eval/flux-bench/runs/*.log` 两枚命中；`test -f eval/README.md` → 通过。
- **A-7 白名单机检行数不变**：`git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` → `11`（与 §1.6 基线一致）。
- **A-8 正文零改**：`git diff --cached --name-status | grep -vE '^([RA] )' ` → 空（仅 rename/add，无 modify）；`git diff --cached --numstat | awk '$1!=0 || $2!=0'` 仅 `.gitignore`（+1/-0）与 `docs/STRUCTURE.md`（2 处登记，行数以实际 `git diff --numstat` 复核，不锁死行数）命中。
- **A-9 内容不变抽检**：`git diff --cached -M --stat` 显示 rename 相似度 100%（`git mv` 语义）；抽检 `git diff --cached -- .collab/audits/AUDIT-RESIDENT-ADMISSION-20261225.md` 为空。
- **A-10 零代码零重启**：`git diff --cached --name-only | grep -E '^(gateway|plugins|monitor|reporting)/|\.py$|\.bat$|\.sh$' | wc -l` → `0`（`eval/flux-bench/*.py` 3 件除外——已入链资产而非代码改动，命令须排除 `^eval/` 后再核为 0）。

---

## §五 未决项

1. **`.collab/audits/` 77 枚未跟踪存量件未入链**：本票仅接纳 §2.1/§2.2 迁入的 22 件（A 组 5＋architect audits 17），`audits/` 其余 77 枚未跟踪件（含 QA 验收/审计大量件）不在 G-4/G-5 四票射程。**不阻塞本票**，登记为 G-14 前置收口之后的存量入链另票；本票验收 A-2 的 254 口径以此为准。
2. **「评估」留位口径**：用户裁定 architect/ 留「设计/裁定/ADR/评估」。本设计以 `结构原则评估-*` 留位（L37）、`评估-统一分段拆分离线脚本` 迁 audits/（A11）的分界处理；若主理人另有「评估」留位清单，以该清单为准并由施工票修订本节后施工——**不阻塞本票**（两件的迁移方向均不影响 A-3 的前缀判据）。
3. **待必改项订正复核**：必改 1–5（§1.2/§1.3 基线、§2.2 T/U、§三计数、§四 A-2/A-4）订正并经 QA 复核通过后方可开票（票号建议 `TK-STRUCT-CONSOLIDATE-G2-G4-G5-G6-20261231-1`）。
4. **`.collab/outbox/` 其余未跟踪存量不入本票射程**：`EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md` 1 件不入本票（§2.3 射程仅 ISSUE12 13 件＋PLATFORM-DEFECT 3 件）。

---

---

## 订正记录（2026-12-31，QA 盲审 FAIL-带必改 6 条订正）

- 审计件：`.collab/audits/QA-G-2-G-4-G-5-G-6-CONSOLIDATION-DESIGN-20261231.md`（`G2-G4-G5-G6-DESIGN-QA: FAIL-带必改`）。本节为就地订正记录，不另起 v2；§1.1/§1.4/§1.5/§1.6/§1.7 未动。
- 必改 1：§1.2 audits 行改回 309 件、232 已跟踪 / 77 未跟踪，删「已跟踪实为 60」订正语；§三禁改面、§五未决 1 的 249 改 77；§四 A-2 期望 82 改 254（232＋22）。
- 必改 2：§1.2 inbox 行改为 64 件、61 已跟踪 / 3 未跟踪，未跟踪名单删 `2026-12-18-呈拍-condseg定级-v1.md`（已跟踪件）；§2.1 C1 跟踪列改 T、C 组标题改 61 `git mv`＋3 `git add`；§三 git mv 集合改 C1–C60、C64（61 件）、git add 集合改 A1–A5、B1–B3、C61–C63（11 件）。
- 必改 3：§1.3 改为磁盘 100 件（99 映射射程＋本设计件本身）、64 已跟踪 / 36 未跟踪；已跟踪 64 件逐件见 §2.2 T 标注；`git mv` 64 件、`git add` 36 件，本设计件本身随本票入链。
- 必改 4：§2.2 留位表 T/U 逐行按 `git ls-files` 现读订正（15 件 U→T：L9–L13、L15、L23–L25、L26–L28、L31、L33、L34），留位实为 21 T＋16 U；迁出四表补 T/U 列与表头订正（decisions 10 T＋7 U、audits 17 件 5 T＋12 U、returns 26 T、tickets 2 T，合计 43 T＋19 U）；D17 注 A19–A20 订正为 A9–A10。
- 必改 5：§四 A-2 audits 期望改 254（232＋22）；A-4 decisions 改 39（22＋17）、returns 改 168（142＋26）、tickets 改 123（121＋2）；designs 5、intake 77、A-3 37 不变（A-3 补入链后 38 含设计件本身）。
- 必改 6：§五未决 3 改为「待必改项订正复核」；补未决 4（outbox 其余未跟踪存量 `EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md` 不入本票射程）。
- 观察项采纳：O-1 设计件本身入链并入必改 3/§四 A-3；O-2 outbox 余 1 件登记；O-3 returns/tickets 平面层注记补入四表表头；O-4 STRUCTURE.md 表述改「2 处登记，不锁死行数」。
- 订正后对拍（2026-12-31，现读复跑）：§2.2 映射表与磁盘 `ls .collab/architect/` 差集仅设计件本身 1 件（表 99／磁盘 100，表-磁盘为空）；T/U 与 `git ls-files` 逐件核对零不符；新路径 62 行目标目录全部正确；T 64＋U 35＋设计件 1＝100 闭合。
- 纪律：仅订正本设计件，未施工、未移动/入链任何文件、未重启服务。

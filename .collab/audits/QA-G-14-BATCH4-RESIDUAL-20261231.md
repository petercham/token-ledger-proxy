# G-14 批次 4（全域收尾批）独立验收件

G14-BATCH4-RESIDUAL-QA: PASS

- 验收席：质量（沈得严）
- 日期：2026-12-31
- 被验收提交：`a9c63b5`（父 `bc990a3`，`git log -1 --format=%P` 复核一致）
- 设计依据：`.collab/architect/G-14-collab-batch-intake-design-20261231.md` §二.4（订正版 55 件）、§四（含 #6 全域收尾）、§二.6

## 一、独立复跑结果（QA 现读，未采信工程席自报）

| # | 判据 | 复跑命令 | 结果 |
|---|---|---|---|
| 1 | `git show --name-status --format= a9c63b5` 全为 `A`、件数 60 | `git show --name-status --format= a9c63b5` + 计数脚本 | ✅ 60 行，60 枚 `A`，无 `M`/`D`/`R`；分布 tickets 38、decisions 7、research 8、product 1、outbox 1、returns 3、audits 2；无其它路径。五残件 55 件 + 本轮回流验收 5 件（批次 1–3 回流 3 件 + 批次 2/3 验收件 2 件），与提交消息自述一致 |
| 2 | 已跟踪计数对拍 | `git ls-files .collab/<子目录>/ \| wc -l` | ✅ tickets 162、decisions 46、research 8、product 35、outbox 91、returns 275、audits 340，与设计 §四 #2 期望增量（124→162 / 39→46 / 0→8 / 34→35 / 90→91）及本轮回流验收 5 件增量一致 |
| 3 | 全域收尾 #6 | `git ls-files --others --exclude-standard \| wc -l`；`git status --porcelain`；`git ls-files .collab/ \| wc -l` | ✅ 未跟踪 0；`git status --porcelain` 0 行干净；`.collab/` 共 1284 = 937 基线 + 104（批次 1）+ 81（批次 2）+ 102（批次 3）+ 60（批次 4）= 1284 逐算吻合 |
| 4 | 内容未动 | 抽 3 件 `git show a9c63b5:<路径> \| sha256sum` 与磁盘比对 | ✅ 见下「口径说明」 |
| 5 | §2.6 抽查深核 | 取模口径见下 | ✅ 9 件全过，零剔除 |

### 口径说明（#4）

仓 `core.autocrlf=true`，磁盘文件为 CRLF、git blob 为 LF。抽 3 件：

- `.collab/decisions/DECISIONS-CARDMUTEX-草案-候用户终裁-20261221.md`：blob `c59f389a…`；磁盘 `tr -d '\r'` 后 `c59f389a…` 一致
- `.collab/tickets/TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-h3-build-dv-baseline-dangling.md`：blob `5a7cccced…`；归一后一致
- `.collab/research/flux2-flux3-20261223/evaluation.md`：blob `ff4c944c9…`；归一后一致

Python 字节级复核三件均 `disk.replace(b'\r\n', b'\n') == blob` 为真。差异仅行尾归一，入链为拷贝非编辑。

## 二、§2.6 抽查深核

- **取模口径**（设计 §2.6 钉死）：文件路径字节 sha256 前 8 位十六进制转十进制 `mod 6`，取余 0 入抽查集（不足 6 件则余数取 1 补足）。本批余数分布：0→9、1→8、2→9、3→12、4→14、5→8；mod 0 得 **9 件**（≥6，无需补足）。
- **抽查清单与结果**（逐件核版本链完整性：修订版与基版并存不缺位、草案件状态以文件名自述承载；不删除不归并）：

| 抽查件 | 结果 |
|---|---|
| `.collab/product/2026-12-22-PLUGCARD-内容规格-v1.md`（17,236 B） | ✅ 产品决策件 v1，首行自述版本 |
| `.collab/research/flux2-flux3-20261223/draft.md`（18,495 B） | ✅ 调研报告草稿，文件名自述承载状态，同目录 evaluation/registry/notes 并存 |
| `.collab/returns/G-14-BATCH1-RETURNS-ENGINEER-RETURN-20261231.md`（2,307 B） | ✅ 批次 1 回流件，首行「完成」 |
| `.collab/returns/G-14-BATCH2-AUDITS-ENGINEER-RETURN-20261231.md`（2,583 B） | ✅ 批次 2 回流件，首行「完成」 |
| `.collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt-v3.md`（12,379 B） | ✅ 首行自述「工单票 v3」；族内基版（`-te-sm-adapt.md`）、v2、v3 三件并存不缺位 |
| `.collab/tickets/TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`（31,880 B） | ✅ 施工票正文完整，非空 |
| `.collab/tickets/TK-MAINT-KEYGATE-20261222-1-key-gate-consolidation.md`（23,218 B） | ✅ 施工票，首行含状态自述 |
| `.collab/tickets/TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1-watchdog-mem-pressure-patrol.md`（29,582 B） | ✅ 施工票正文完整，非空 |
| `.collab/tickets/TK-STRUCT-MODELS-HOIST-20261230-1-presurvey-dispatch.md`（3,211 B） | ✅ 前置实读派单；族内 `dispatch-v2` 并存，版本链完整 |

- **全量核附查**：60 件逐件 `-s` 检查，无 0 字节件。
- **剔除**：无。无单件未验收、无成组脱节；本批无需 `git reset` 剔除重提交。

## 三、结论与残留说明

- 结论：**PASS**。批次 4 纯入链零正文改动、全域收尾归零、版本链完整。
- 推送状态（非缺陷，时序说明）：验收时 `HEAD=a9c63b5`、`origin/main=bc990a3`，推送尚未发生。设计 §四 #5 推送核对与 §2.5 验收门「QA 未签前不得推送」一致——本签为推送前置，推送由主理人放行后执行，推送后须再核 `HEAD == origin/main`。
- 本验收件落盘后将使全域未跟踪非零，属验收动作固有残留（设计 §四 #6 以提交后验收前口径为准）；本件后续单件补链或随下次提交入链，不影响本批结论。

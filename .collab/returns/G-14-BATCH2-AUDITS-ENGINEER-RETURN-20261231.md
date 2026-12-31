# G-14 批次 2 / audits 纯入链 · 工程回流件

- 回流类型：完成
- 席位：工程师（g14-batch2-audits-eng）
- 日期：2026-12-31
- 提交：`d11ee4229a8f60403218481133536b7f6f120010`（本地，未推送，待 QA 验收签后主理人放行推送）
- 父提交：`cada444`

## 施工内容

纯入链：仅以脚本生成逐项清单对 `.collab/audits/` 未跟踪件执行 `git add -- <逐项>`，未 `git add -A` / `git add .collab/`，未改任何文件正文、未改 `.gitignore`、未动其他子目录、未重启服务。

## 现读全量计数与差额登记

- 施工前 HEAD：`cada444`（符合派单要求）。
- `git ls-files --others --exclude-standard -- .collab/audits/` 现读：**81 件**。
- 派单基线：79 件 → 实际 81 件，**差额 +2 件**：
  - `QA-G-14-BATCH-INTAKE-DESIGN-20261231.md`（设计盲审审计件，本轮新增）
  - `QA-G-14-BATCH-INTAKE-DESIGN-REVERIFY-20261231.md`（复验审计件，本轮新增）
- 批次 1 验收件 `QA-G-14-BATCH1-RETURNS-20261231.md` 亦在现读全量内，随本批入链（与 79 基线之差已计入上述 +2，基线已含该验收件口径——以现读全量为准）。
- 集合类型核：81 件全部为 `*.md`，全部为审计/复核/验收/复验类件，无非审计类件，未触发停手上报条件。

## 前置全量核（设计 §2.6）

1. 非空：逐件字节 > 0，零命中（无 `ZERO:` 输出）。
2. `git add` 后 `git status --porcelain`：`A` 81 件，其余均为既有 `??` 未跟踪件（132 件），无 `M`/`D`/`R`；提交前 `git diff --cached --name-status`：81 条全 `A`。
3. 与已跟踪件无路径碰撞：逐件 `git ls-files --error-unmatch` 零命中。
4. 施工前已跟踪 audits 件：257 件。

## 自测结果（提交后）

- `git show --name-status HEAD`：81 条全 `A`，件数 = 实际 81。
- `git ls-files .collab/audits/ | wc -l`：**338** = 257 + 81 ✓
- `git ls-files --others --exclude-standard -- .collab/audits/ | wc -l`：**0** ✓
- 提交后 `git status --porcelain`：仅 `??` 132 件残留（其他子目录未跟踪件，归后续批次），无暂存/修改残留。
- 提交消息首行：`G-14 批次2/audits: 81件未跟踪件入链（纯入链零正文改动，现读全量含本轮审计/复验件）` ✓

## 备注

- 回流件按派单落 `.collab/returns/`（未跟踪，随批次 4 残件入链），未落 audits/ 以免自陷本批集合。
- 施工临时清单 `.scratch/batch2-audits-list.txt` 已清除。
- 未推送；QA 退回时以 `git reset` 兜底（本批无 amend/rebase）。

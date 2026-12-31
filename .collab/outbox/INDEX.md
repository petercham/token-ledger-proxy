# outbox 收口索引 · ISSUE12 / PLATFORM-DEFECT

- 落点：`.collab/outbox/INDEX.md`（新建）
- 依据：`.collab/architect/G-2-G-4-G-5-G-6-consolidation-design-20261231.md` §2.3；施工票 `TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1`
- 性质：收口索引（终版指针＋已外发登记＋变体分面），不改任何版本原件；版本链 append-only 冻结。
- 收录射程：ISSUE12-REPLY 13 件＋PLATFORM-DEFECT 3 件＝16 件。`EXT-REPLY-20261222-A-ISSUE9-10-MUSIC3-BYPASS-v1.md` 不入本票射程（不入链、不登记本索引射程）。

## 一 终版指针

| 链 | 终版（以**文件名**为准） | 状态 | 注记 |
|---|---|---|---|
| ISSUE12 回执 | `ISSUE12-REPLY-20261229-v9.md` | 未发（外发准备件） | 件内标题行误载「v6」字样（append-only 链头遗留，拟发段未动）；指针以文件名 v9 为准，不改正文。v9 为 v8 的外发准备件（拟发段逐字节与 v8 相同），双审报告 `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v8-20261230.md` PASS |
| PLATFORM-DEFECT | `PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v3.md` | 未发（外发准备件） | 拟发段与 v2 逐字节相同，外发门值形回填；审查报告 `.collab/audits/OUTBOUND-REVIEW-PLATFORM-DEFECT-20261229-v2-20261229.md` PASS |

## 二 已外发登记

**已外发版本：无**

现读 16 件内 `已外发` 字样零命中；正式版状态头均为「未发」，`FOR-POST` 变体无状态头，PLATFORM-DEFECT v1 状态头为「待用户转发」。逐版登记如下（状态头原文节录）：

| # | 版本文件 | 状态头 | 双审报告指针 |
|---|---|---|---|
| 1 | `ISSUE12-REPLY-20261229.md`（v1） | 草稿状态：未发，审计通过前不得发帖 | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-20261230.md`（FAIL/B4，v2 逐字落实必改后新件） |
| 2 | `ISSUE12-REPLY-20261229-v2.md` | 草稿状态：未发，审计通过前不得发帖 | 同上（v2 落实必改 B1–B3） |
| 3 | `ISSUE12-REPLY-20261229-v3.md` | 草稿状态：未发，审计通过前不得发帖 | fact_review / commitment_review PASS@issue12-reply-reqa（件内外发门回填） |
| 4 | `ISSUE12-REPLY-20261229-v4.md` | 草稿状态：未发，审计通过前不得发帖（尚未过 QA 双审） | 待复审 |
| 5 | `ISSUE12-REPLY-20261229-v5.md` | 草稿状态：未发，审计通过前不得发帖 | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v4-20261230.md` §八（外发门回填） |
| 6 | `ISSUE12-REPLY-20261229-v6.md` | 草稿状态：未发，审计通过前不得发帖（尚未过 QA 双审） | 待复审 |
| 7 | `ISSUE12-REPLY-20261229-v7.md` | 草稿状态：未发，审计通过前不得发帖 | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v6-20261230.md` §⑦（OUTBOUND-REVIEW v6: PASS） |
| 8 | `ISSUE12-REPLY-20261229-v8.md` | 草稿状态：未发，审计通过前不得发帖 | 待复审（v9 回填外发门时以 v8 双审 PASS 为据） |
| 9 | `ISSUE12-REPLY-20261229-v9.md` | 草稿状态：未发，审计通过前不得发帖 | `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v8-20261230.md`（OUTBOUND-REVIEW v8: PASS） |
| 10 | `PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v1.md` | 状态：待用户转发；为我方出件，非本仓库代码 | 无 |
| 11 | `PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v2.md` | 状态：**未发**（外发交接件规范审查通过前不得外发） | `.collab/audits/OUTBOUND-REVIEW-PLATFORM-DEFECT-20261229-v2-20261229.md` PASS |
| 12 | `PLATFORM-DEFECT-20261229-CONTEXT-COMPRESSION-v3.md` | 状态：**未发**（外发交接件规范审查通过前不得外发） | 同上（v3 取值自 v2 审查报告 §3） |

注：上表 12 行＝正式版；另 4 枚 FOR-POST 变体见第三节，合计 16 件。

## 三 FOR-POST 变体分面标注

以下 4 枚为切段投稿件，保留原名原位（不迁子目录），**投稿变体，非正式版**；正式版见同名无 `-FOR-POST` 后缀件：

| # | 变体件（投稿变体） | 正式版（同名无后缀） |
|---|---|---|
| 1 | `ISSUE12-REPLY-20261229-v3-FOR-POST.md`（投稿变体） | `ISSUE12-REPLY-20261229-v3.md` |
| 2 | `ISSUE12-REPLY-20261229-v5-FOR-POST.md`（投稿变体） | `ISSUE12-REPLY-20261229-v5.md` |
| 3 | `ISSUE12-REPLY-20261229-v7-FOR-POST.md`（投稿变体） | `ISSUE12-REPLY-20261229-v7.md` |
| 4 | `ISSUE12-REPLY-20261229-v9-FOR-POST.md`（投稿变体） | `ISSUE12-REPLY-20261229-v9.md` |

## 四 版本链保留声明

v1–v8 旧版、PLATFORM-DEFECT v1/v2 全部保留不删（append-only 链）；各版本原件字节与 sha 由各版本件内修订说明互锚，索引件不改正文。

## 五 断链注记

ISSUE12 正式版证据落点引用 `.collab/inbox/` 旧址（如 `ISSUE-REPLY-403-INTAKE-20261229.md`、`ISSUE-NEW-REPLIES-INTAKE-20261230.md`）；G-4 合并后新址为 `.collab/intake/` 同名件，查回流件 `TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1-ENGINEER-RETURN.md` 的旧址→新址映射表。外发件原件冻结，引用面零改动。

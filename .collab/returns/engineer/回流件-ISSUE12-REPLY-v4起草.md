# 回流件 · ISSUE12-REPLY-v4 起草（工程师席 · 仅起草，未发）

- **类型：完成**（起草落盘完成；v4 尚未过 QA 双审，不可投递）
- **出具：工程师席（issue12-reply-v4-draft），2026-12-30。只起草落盘，不投递、不改生产代码/配置、不发 GitHub 评论、零 git 写。**

## 产物

- 新落盘：`.collab/outbox/ISSUE12-REPLY-20261229-v4.md`
  - 全件：88 行 / 15,395 字节，sha256 `cec1e2982692001cfc86106fcf258b8b03b83ec330e77bcf068c355c48f8a552`（UTF-8 / LF，末尾换行）。
  - 拟发段（`# 拟发正文` 起）：54 行 / 7,826 字节，sha256 `9b2e78fade6e9f654a5a66854a80bcfd5e07c31970433ed1b84c611b4ef5e425`。
- 施工方式：拟发段由脚本从 v3 原件截取（`# 拟发正文` 起）逐字节拼装，仅在落款行前插入新增节 12 行；未手工重打 v3 拟发段正文。

## diff 说明（与 v3 拟发段）

- 拟发段相对 v3 拟发段（sha256 `c8139e1e962742956432226f85c6f35b88cee6c104f107ede89f6c26f21eae43`，6,410 字节）：**仅新增一节**——`## 索取贵方实际请求数据（用于端到端复打验证）`（含边界说明、索取清单 6 项、用途与先行三件说明），位于「未完事项」之后、落款行之前。
- 逐字节佐证：从 v4 拟发段删除该新增节后与 v3 拟发段逐字节相等（脚本断言 `True`）；订正、三问 ①②③、未完事项两项、落款逐字未动。新增节仅载索取清单与边界说明，未新增承重断言，未引用 v3 之外的新数字/行号/哈希。
- 元数据段沿用 v3 形制：标题改 v4、状态头仍「未发」、出具改本席；新增一条 append-only 修订说明（载 v3 全件行数/字节/sha256 与拟发段 sha256）；外发门六字段回填待复审状态——`fact_review` / `commitment_review` / `outbound_review_report` / `authorization` / `send_channel` 均标「待复审后回填」，`outbound_type` 保留 `issue_reply`，并注明 v3 的 `PASS@issue12-reply-reqa` 仅对 v3 成立、v4 新增节须重新复审。拟发段零占位词（TODO/TBD/XXX 等 grep 无命中）、零明文凭据。

## 原件未动佐证（施工前后各算一次 sha256）

| 文件 | 施工前 sha256 | 施工后 sha256 | 结论 |
|---|---|---|---|
| `.collab/outbox/ISSUE12-REPLY-20261229-v3.md`（74 行 / 13,125 字节） | `402f183d2b143a0e819c6cf26b98440f1e9c24d9df00851912c0cc1518abd961` | `402f183d2b143a0e819c6cf26b98440f1e9c24d9df00851912c0cc1518abd961` | 一字未改 |
| `.collab/outbox/ISSUE12-REPLY-20261229-v3-FOR-POST.md`（42 行 / 6,410 字节） | `c8139e1e962742956432226f85c6f35b88cee6c104f107ede89f6c26f21eae43` | `c8139e1e962742956432226f85c6f35b88cee6c104f107ede89f6c26f21eae43` | 一字未改 |

另核：v3 拟发段（`# 拟发正文` 起）与 v3-FOR-POST 逐字节一致（sha256 同为 `c8139e1e…`），作 v4 拟发段的逐字节基准。

## 需 QA 复审（是）

- v4 须重新过 **fact_review + commitment_review 双审**与外发门回填（含 `authorization` / `send_channel`），双审 PASS 后方可投递；投递前另需从 v4 拟发段生成 FOR-POST 件（本轮未生成，拟发段即为投递基准）。

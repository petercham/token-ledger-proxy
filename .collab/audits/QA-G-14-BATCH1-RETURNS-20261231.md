# QA 独立验收：G-14 批次 1（returns 103 + 设计件附带 1）入链提交 cada444

G14-BATCH1-RETURNS-QA: PASS

- 验收席：QA（沈得严 · g14-batch1-returns-qa），独立复跑，不采信工程席自报。
- 被验收提交：`cada444cec5409458966021e7688cc2a2113dc57`，父 `beef099baf6f25ad83a7fc2087c9fb7ea60976c8`。
- 设计依据：`.collab/architect/G-14-collab-batch-intake-design-20261231.md` §二.1 / §2.6 / §四。

## 一、机械复跑（§四）

1. **构成与全 `A`**：`git show --name-status --format= cada444` 共 104 行，状态字母全为 `A`；其中 `.collab/returns/` 103 件 + `.collab/architect/G-14-collab-batch-intake-design-20261231.md` 1 件，无其它路径。
2. **计数对拍**：`git ls-files .collab/returns/ | wc -l` = 272（169+103）✅；`git ls-files .collab/architect/ | wc -l` = 39（38+1）✅；`git ls-files --others --exclude-standard -- .collab/returns/ .collab/architect/` = 1 件，仅工程席回流件 `.collab/returns/G-14-BATCH1-RETURNS-ENGINEER-RETURN-20261231.md`（按设计 §三，随批次 2 入链，非批次 1 漏件）。
3. **构成分项**：`returns/engineer/` 57 + `returns/architect/` 18 + `returns/qa/` 11 + `returns/` 根层 17 = 103，与设计 §二.1 对拍一致；根层含 9 件 `*-COMMIT*` 形制提交回执件（7 件 `*-COMMIT.md` + 2 件 `*-COMMIT-*.md` / `*-G8-COMMIT-20261230.md`），与设计「含 9 件 `*-COMMIT.md` 提交回执件」数量一致。
4. **内容未动**：抽 3 件（`G1-G7STEP1-ENGINEER-RETURN-20261230.md`、`MANIFEST-LF-ENGINEER-RETURN-20261230.md`、`TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231-COMMIT.md`）`git show cada444:<路径> | sha256sum` 与磁盘 sha256 经行尾归一后一致（见 §三 行尾说明）；进一步对 104 件全量对拍，零真实差异。
5. **非空**：104 件 blob 逐件核查，0 字节清单为空。
6. **推送**：`HEAD` = `cada444`，`origin/main` = `beef099`（ahead 1），符合「QA 未签前不得推送」——推送待主理人放行。

## 二、§2.6 抽查深核（取模口径钉死）

口径：文件路径字节 sha256 前 8 位十六进制转十进制 `mod 10`，余为 0 入抽查集；不足 10 件则余为 1 补足。实测余 0 者 **8 件**（< 10），补取余 1 者 **2 件**，共抽查 10 件。

| # | 抽查件 | 闭环核查 |
|---|---|---|
| 1 | `returns/G1-G7STEP1-ENGINEER-RETURN-20261230.md`（余 0） | 对应 `audits/QA-验收-G1-G7STEP1-20261230.md` 结论 `G1-G7STEP1-QA: PASS-带必改`；所引提交 `053ba39e`、`42371c1e` 等存在。 |
| 2 | `returns/MANIFEST-LF-ENGINEER-RETURN-20261230.md`（余 0） | 对应 `audits/QA-复核-MANIFEST-LF-20261230.md` 结论 `MANIFEST-LF-QA: PASS`；所指 `8226c6f` 存在。 |
| 3 | `returns/TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1-COMMIT.md`（余 0） | COMMIT 件所指 `d992cdb` 存在（父 `b627656`、`69a7b49` 亦存在）；验收依据 `QA-TK-STRUCT-STRUCTURE-EXPAND-G12-20261231-1`（Q1～Q12 PASS）登记在件内。 |
| 4 | `returns/architect/TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1-arch-revise2-return.md`（余 0） | 架构修订回流件，属修订链在册件；对应施工/验收链 `TE-SM-ADAPT-UNBLOCK` 审计与验收件在 `audits/` 存在。 |
| 5 | `returns/engineer/TK-DEF-CONDCACHE-WRITEBACK-20261226-1-deploy-return.md`（余 0） | 部署回流件，结论首行「停手上报」自述未命中路未回写；对应 `audits/QA验收-TK-DEF-CONDCACHE-WRITEBACK-20261226-1-20261226.md`（通过可部署）与证据件 `evidence/CONDCACHE-WRITEBACK-DEPLOY-VERIFY-20261226.md` 闭环。件内 `514c6a7e` 系 key 指纹常量（非提交哈希），`git log` 无此对象属预期，非回执脱节。 |
| 6 | `returns/engineer/TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-eng6-return.md`（余 0） | eng-6 搬迁尝试 `BLOCKED`（kill 未生效、apply 未跑）的失败回流件——属中间尝试件，后续 eng-7/eng-8/eng-9 链已闭环，`audits/QA验收签-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261226.md` 验收签在册；非在途草稿，入链无碍。 |
| 7 | `returns/engineer/回流件-HJH-UTILITY-NAS-接入-20261228.md`（余 0） | HJH 接入回流件，属已执行施工回流（任务链 #317–#322 已闭环），非草稿。 |
| 8 | `returns/engineer/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-施工.md`（余 0） | 施工回流件；对应 `audits/QA验收-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md` 验收件在册；所引 `b8a5a41` 存在。 |
| 9 | `architect/G-14-collab-batch-intake-design-20261231.md`（余 1 补足） | G-14 设计件本身，附带例外入链；其订正依据 `audits/QA-G-14-BATCH-INTAKE-DESIGN-REVERIFY-20261231.md` 在册。 |
| 10 | `returns/TK-STRUCT-SEGMENT-MAPPING-G11-20261231-1-COMMIT.md`（余 1 补足） | COMMIT 件所指 `791616ea100d456723aabf3fbd20657317f2d756`（短 `791616e`）存在，父 `d992cdb` 存在；件内登记 QA 验收与复验结论件。 |

抽查结果：10 件全部有对应审计/验收件或提交回执闭环，`* -COMMIT*` 件所指提交全部在 `git log` 存在；**剔除件 0 件**，未触 §2.6 剔除 >10 件或回执脱节成组的整批停手例外。

## 三、LF→CRLF 警告 8 件说明

`core.autocrlf=true`（无 `.gitattributes`）。全量 104 件对拍结果：**7 件 blob 与磁盘逐字节一致，97 件仅差行尾**（磁盘 CRLF、blob LF，`disk == blob.replace(LF→CRLF)`），**真实内容差异 0 件**。工程席回流件自报「LF→CRLF 警告 8 件」与实测 97 件行尾归一不符（警告计数系提交时 git 提示口径，非全部件），但实质结论一致：差异仅限行尾规范化，正文内容零改动，`git status` 对本批路径无 `M` 行。验收以全量对拍为准，不以警告计数为准。

## 四、结论

机械面（全 `A`、计数对拍、分项构成、非空、内容未动）与 §2.6 抽查深核（10 件闭环、无剔除）全部通过。**`G14-BATCH1-RETURNS-QA: PASS`**。推送由主理人放行后执行；验收件本身不随本批提交，随批次 2 入链。

投递前对账：本验收件未引用 claim 登记表内主张，投递前对账槽行不适用（缺槽行例外登记于此行）。

# QA 独立验收：G-14 批次 2（audits 81 件）入链提交 d11ee42

G14-BATCH2-AUDITS-QA: PASS

- 被验提交：`d11ee4229a8f60403218481133536b7f6f120010`（父 `cada444cec5409458966021e7688cc2a2113dc57`，提交信息 `G-14 批次2/audits: 81件未跟踪件入链（纯入链零正文改动，现读全量含本轮审计/复验件）`）
- 验收席：g14-batch2-audits-qa（独立 QA 席；未采信工程席自报，全部命令独立复跑）
- 设计依据：`.collab/architect/G-14-collab-batch-intake-design-20261231.md` §四、§二.6、§二.2（现读全量口径）
- 回流件：`.collab/returns/G-14-BATCH2-AUDITS-ENGINEER-RETURN-20261231.md`（未跟踪，随批次 4）
- 验收日期：2026-12-31

## 一、复跑结果

| # | 判据 | 命令 / 口径 | 读数 | 结果 |
|---|------|-------------|------|------|
| 1 | `git show --name-status --format= d11ee42` 全为 `A`、件数 81、全部路径在 `.collab/audits/` 下 | `git show --name-status --format= d11ee42`；`awk -F'\t' '{print $2}' \| grep -v '^\.collab/audits/[^/]*$'` | 81 行、状态计数 `81 A`、零 `M`/`D`/`R`；81 路径全部为 `.collab/audits/` 根目录直属、单层无子目录 | ✅ |
| 2 | 计数对拍 | `git ls-files .collab/audits/ \| wc -l`；`git ls-files --others --exclude-standard -- .collab/audits/ \| wc -l`；父提交基线 `git ls-tree --name-only cada444 .collab/audits/ \| wc -l` | 338 = 257（父基线）+ 81；未跟踪 0 | ✅ |
| 3 | 差额登记核 | 81 件清单 grep 三件 + 复验类计数 + 文件名性质抽查 | 三件均在批（见 §二）；复验类 22 件；全部为审计/验收/复核/复验类（见 §二注） | ✅ |
| 4 | 内容未动 | 抽 3 件 `git show d11ee42:<路径> \| sha256sum` 与磁盘 `sha256sum` 对拍；全 81 件 blob↔磁盘逐字节分类复核 | 抽 3 件见 §三：1 件 raw 一致、2 件仅 CRLF 换行差异（`core.autocrlf=true`，`git hash-object` == 提交 blob、`git diff HEAD -- .collab/audits/` 空）；全 81 件：raw 相等 4 件、仅 CRLF 归一差异 77 件、其它差异 0 件 | ✅（带 CRLF 口径注，见 §三） |
| 5 | §2.6 抽查深核 | 取模口径钉死：文件路径字节 sha256 前 8 位十六进制转十进制 `mod 10`，余 0 入抽查集，不足 10 件则余 1 补足；逐件核含结论行（不核被审对象状态，§二.2 特别说明） | mod 0 得 9 件（<10），mod 1 补足 9 件，抽查集共 18 件；18 件全部含结论行（PASS/FAIL 首行形制或审计/复审/验收结论行，见 §四）；全 81 件 0 字节件 0 件 | ✅ |

## 二、差额登记核

- 三件均在批：`QA-G-14-BATCH-INTAKE-DESIGN-20261231.md`（盲审审计件）、`QA-G-14-BATCH-INTAKE-DESIGN-REVERIFY-20261231.md`（复验件）、`QA-G-14-BATCH1-RETURNS-20261231.md`（批次 1 验收件）。
- 与回流件差额登记对拍：回流件登记施工前现读 81 件、派单基线 79 件、差额 +2（设计盲审审计件 + 复验审计件），与本席复跑的 81 件清单一致；批次 1 验收件亦在现读全量内。
- 文件名性质：81 件中 `QA*` / `VERIFY-*` / `OUTBOUND-*` 前缀件 79 件；其余 2 件 `LLM-REMAINING-MIGRATION-INVENTORY-20261230.md`（只读盘点报告）与 `MODELS-HOIST-PRE-SURVEY-20261230.md`（前置只读实读报告）均为 audits/ 面内只读核查产物，属 §二.2 现读全量口径自然落盘件，非非审计类漂移；未发现剔除件。

## 三、内容未动抽查（抽 3 件）

| 文件 | blob sha256 | 磁盘 sha256 | 结论 |
|------|-------------|-------------|------|
| `.collab/audits/QA-G-14-BATCH-INTAKE-DESIGN-20261231.md` | `0b2adb96a00e57345227646c632868aa649fdbd2f9fd19e888ba42edad7f0868` | 同左 | raw 一致 |
| `.collab/audits/QA验收签-TK-FEAT-SCALAR-RETURN-20261224-1-gate-removal-20261224.md` | `2f1d68ecb11ceefc20dec55bbf4bc54c08890d1af8d36274c23fd6feb9c109d4` | `953f9e7944d0944ee4d21742c3a1670f6794551a7ec3cebae4969e24fc2764b7`（LF 归一后 == blob） | 仅 CRLF 差异 |
| `.collab/audits/QA审计-VRAM准入拒发腿退役-修订版-20261226.md` | `83a299e921f269f9850eb8c40420cc1caa996b63b5d09144a60d882b63db98b3` | `3486314007a376f7b831e0276f3768cb1e00b4bc710431b34bc262b6d393cf03`（LF 归一后 == blob） | 仅 CRLF 差异 |

口径注：本仓 `core.autocrlf=true`、无 `.gitattributes`；磁盘 CRLF 系检出归一化产物，`git hash-object`（工作树）与提交 blob 三件逐一相等，`git diff HEAD -- .collab/audits/` 为空——内容未动成立。§四 #4 按字面 `sha256sum` 直比会在 CRLF 件上误报，故本席以全 81 件逐字节分类复核补强：raw 相等 4 件、仅 CRLF 差异 77 件、其它差异 0 件。

## 四、§2.6 抽查深核（取模口径钉死）

- 口径：文件路径字节（UTF-8）sha256 前 8 位十六进制转十进制值 `mod 10`，余 0 入抽查集；mod 0 得 9 件不足 10 件下限，余 1 补足 9 件，共 18 件。抽查件由本席按口径机械选取，未自选。
- 逐件核含结论行（PASS/FAIL 首行形制或审计/复审/验收/复核结论行）；按 §二.2 特别说明不核被审对象状态。结果：18/18 含结论行，无单件未验收，无剔除件。

| 余数 | 文件 | 结论行证据 |
|------|------|-----------|
| 0 | `LLM-REMAINING-MIGRATION-INVENTORY-20261230.md` | 结论口径行（只读盘点结论） |
| 0 | `OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v2-20261230.md` | B1/B2/B3 逐项 `PASS（闭合）` |
| 0 | `QA-G-14-BATCH1-RETURNS-20261231.md` | 首行形制 `G14-BATCH1-RETURNS-QA: PASS` |
| 0 | `QA-TK-MAINT-LLM-REMAINING-RENAME-B2-20261230.md` | 首行 `LLM-RENAME-B2-QA: PASS` |
| 0 | `QA复审-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-设计修订5.md` | `## 总体判词：修订 5 闭合通过` |
| 0 | `QA审计-TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1-20261225.md` | `## 结论：带条件通过` |
| 0 | `QA验收-TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1-20261229.md` | `## 结论先行：PASS（带 2 项非阻塞观察）` |
| 0 | `QA验收签-TE-SM-ADAPT去拦-A5闭合-20261226.md` | `## 总判词`：A-5 闭合：通过可入链 |
| 0 | `VERIFY-TK-MAINT-AUTH-DUALPATH-20261225-1-20261225.md` | 逐项验收表 PASS（.1/.2/.3 等） |
| 1 | `MODELS-HOIST-PRE-SURVEY-20261230.md` | 结论行：窗口内哈希盘点可行…… |
| 1 | `OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v8-20261230.md` | 逐项 A1–A4 PASS + `fact_review`/`commitment_review: PASS@主理人现算` |
| 1 | `QA-G-10-IMPORT-DESIGN-REVERIFY-20261231.md` | `G10-DESIGN-REVERIFY: FAIL-带必改`（审计结论本身，§二.2 特别说明：入链审计件不等于其所审对象已验收） |
| 1 | `QA-G-8-SPLIT-DESIGN-20261230.md` | `G8-DESIGN-QA: FAIL-带必改` |
| 1 | `QA-TK-STRUCT-SPLIT-GW-G8-20261230-1-20261230.md` | 首行 `G8-SPLIT-QA: PASS` |
| 1 | `QA-盲审-技术闸收敛-20261230.md` | 逐项 `PASS-带必改` 判词 |
| 1 | `QA复审-CONDCACHE-WRITEBACK-DECPLUE-修订1-20261226.md` | `## 〇 结论首行`：通过可施工，必补 0 |
| 1 | `QA复审-TK-RESP-LEDGER-20261229-1-20261229.md` | B1/B2/B3 逐项 `PASS` |
| 1 | `QA验收-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md` | `## 总体结论：验收通过，可部署` |

## 五、结论

`G14-BATCH2-AUDITS-QA: PASS`。81 件纯入链成立：全 `A`、路径域纯净、计数 338 = 257 + 81、未跟踪归零、内容未动（CRLF 口径注见 §三）、§2.6 抽查 18 件结论行全在位、无剔除件。未推送状态维持（`d11ee42` 本地），放行推送归主理人裁定。

投递前对账：本验收件未引用 claim 登记表内主张，投递前对账槽行不适用（缺槽行例外登记于此行）。

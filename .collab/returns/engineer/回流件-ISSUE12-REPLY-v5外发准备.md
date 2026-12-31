# 回流件 · ISSUE12-REPLY v5 外发准备（完成）

- 回流类型：完成
- 执行席：工程师席（外发准备席，issue12-v5-outbound-prep），2026-12-30。
- 边界自证：零 git 写、零 HTTP 提交、零投递、零改 v4 / QA 报告 / 生产代码 / 配置 / 申报面 / 上游仓。已停在投递前，待人类投递后执行 D2 回读。

## 一、输入钉死核对（施工前现算，全吻合）

| 件 | 钉死 | 现算 |
|---|---|---|
| `.collab/outbox/ISSUE12-REPLY-20261229-v4.md` | 88 行 / 15,395 B / `cec1e2982692001cfc86106fcf258b8b03b83ec330e77bcf068c355c48f8a552` | 88 行 / 15,395 B / `cec1e298…` ✅ |
| `.collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v4-20261230.md` | 111 行 / 11,842 B / `96ccabaedb7ca2a9884403785ab3ba61fe374bb39b5ad73f1acf03626216e41d` | 111 行 / 11,842 B / `96ccabaa…` ✅ |

QA 判词现读：`OUTBOUND-REVIEW v4: PASS`；`fact_review: PASS@issue12-reply-v4-qa`（报告 §三）；`commitment_review: PASS@issue12-reply-v4-qa`（报告 §四）；14 条 PASS 12 / 待回填 2（C3、C4）/ 不适用 1（D2）/ FAIL 0；回填清单见报告 §八。

## 二、拟发段哈希口径定谳（派单钉死值与既定规则的出入，如实登记）

派单钉死的拟发段值 `9b2e78fade6e9f654a5a66854a80bcfd5e07c31970433ed1b84c611b4ef5e425`（54 行 / 7,826 B）实测系**去掉 `# 拟发正文` 首行（15 B）**后的口径。既定规则与两处权威一致，均按**含标题行**取 `^---$` 分界之后第二段：

- 先例对拍：v3 第二段 == v3-FOR-POST 逐字节（42 行 / 6,410 B / `c8139e1e…`），FOR-POST 首行即 `# 拟发正文`；
- QA 报告 §八末行明载「拟发段 sha256 前 16 位 `74df11a04078c639…`」——即含标题行口径。

故本席按既定规则施工（v3 先例 + QA §八），v5 与 FOR-POST 拟发段均为含标题行口径 `74df11a0…`；派单 `9b2e78fa…` 与其差额仅 `# 拟发正文\n`（15 B / 1 行），拟发正文内容零差异。另：v4 无 v4-FOR-POST 先例件（v4 为起草件），v5 修订说明中「与 v4-FOR-POST 逐字节一致」一句按任务书字面落位，实际对拍以 v4 拟发段逐字节相等断言为准（见 §四）。

## 三、产物

| 件 | 行数 | 字节 | sha256 |
|---|---|---|---|
| `.collab/outbox/ISSUE12-REPLY-20261229-v5.md` | 89 | 16,090 | `4616ddc69d17aba5243febbbbb12a71613ede6d29eeb7cabf943b6233ccd4242` |
| `.collab/outbox/ISSUE12-REPLY-20261229-v5-FOR-POST.md` | 55 | 7,841 | `74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077` |

- v5 构造：append-only，新件。元数据段仅两处变动——顶部（第 1 行之后）加一条 v5 修订说明；回填五字段（按 QA 报告 §八逐字）：
  - `fact_review: PASS@issue12-reply-v4-qa`
  - `commitment_review: PASS@issue12-reply-v4-qa`
  - `outbound_review_report: .collab/audits/OUTBOUND-REVIEW-ISSUE12-REPLY-20261229-v4-20261230.md`
  - `authorization: human:主理用户`
  - `send_channel: approved_send`（仅表示人类已授权，不表示系统已执行投递）
- 状态头仍为「未发」（v5:5）；claims C1–C13、证据落点、收件人等一字不动；`待复审` 占位残留 0。
- FOR-POST 切段：按行首 `^---$` 分界取第二段（v5 中唯一 1 处，分界行 v5:34），从 `# 拟发正文` 起至落款行止；未用字符偏移硬编码。

## 四、自证断言

- v4 施工前后 sha256 均 `cec1e298…`（不变）✅；QA 报告施工后 sha256 仍 `96ccabaa…`（不变）✅。
- v5 中 `^---$` 出现次数：1 ✅。
- 三件拟发段逐字节一致：v4 拟发段 == v5 拟发段 == v5-FOR-POST，sha256 均 `74df11a04078c63981a5bb5b51ebd313ccca85560c8b09e8a6266b6bf0016077` ✅。
- v4 → v5 unified diff（n=0）仅两处：新增 1 行修订说明；5 行外发门字段回填。拟发段零 diff ✅。

## 五、停位

已停在投递前（是）。`send_channel: approved_send` 仅表示人类已授权，系统未执行任何投递。待人类投递后执行 D2 回读。

# QA 复验：票 5 验收 #1 口径勘正（TK-STRUCT-ARCHIVE-DOT-20261230-1 必补项 1）

ARCHIVE-DOT-QA-REVERIFY: PASS

- 复验席：archive-dot-reverify（未参与施工与勘正，新鲜眼光复验）
- 复验范围：**仅首轮 QA 必补项 1（票面验收 #1 口径）**，不重跑全套 10 项
- 被验勘正提交：`89bd4dc`（HEAD）；施工提交 `424a9fa`；首轮 QA 结论件：`.collab/audits/QA-TK-STRUCT-ARCHIVE-DOT-20261230-1-20261230.md`（verdict `ARCHIVE-DOT-QA: FAIL-带必改`）
- 勘正件：`.collab/architect/勘正-票5验收#1口径-20261230.md`；补正回执：`.collab/returns/TK-STRUCT-ARCHIVE-DOT-20261230-补正.md`

## 复验判定

| # | 复验项 | 判定 | 实测证据（亲手复跑） |
|---|---|---|---|
| 1 | 勘正提交射程：仅 .collab 文档件，施工提交未动 | 通过 | `git rev-parse HEAD` = `89bd4dc`；`git show --stat 89bd4dc` 仅 2 文件（勘正件 +32 行、补正回执 +25 行），无代码/配置/测试改动；`git merge-base --is-ancestor 424a9fa 89bd4dc` 成立 |
| 2 | 勘正口径正确：旧路径验历史连续性、新路径零行定性 | 通过 | 勘正件订正命令 `git log --follow --oneline -- archive/config-bak/config.json.pre-termdom-20261215`，判读「`.archive/` 从未进入任何提交树属单提交约束必然读数、非施工次序错误、非缺陷」，与首轮 QA 独立判读一致 |
| 3 | 勘正件含亲手实测输出摘要（链 424a9fa→6bdcfd5→4dd3e37→a1ee277） | 通过 | 勘正件 L21-24 载旧路径 4 行非空、新路径零行；亲手复跑逐枚吻合（见下） |
| 4 | 验收 #2 复跑 | 通过 | `git ls-files .archive \| wc -l` = 0；`.archive/config-bak` 在位；`archive/` 不存在 |
| 5 | 验收 #3 复跑 | 通过 | `git grep -n 'archive[/\\]' -- '*.py'` 零命中（exit 1） |
| 6 | 票面 sha256 锚定引用论据 | 通过 | 现读 `sha256sum` 拆票 v2.1 = `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f`，与勘正件 L5 引用逐字一致 |

## 验收 #1 亲手实跑读数

- 旧路径（带 `--` 分隔符）：4 行，链 `424a9fa` → `6bdcfd5` → `4dd3e37` → `a1ee277`，与勘正件摘要逐枚一致（历史连续性确认）。
- 新路径（带 `--`）：0 行，确认「新路径 follow 必空」定性。
- 备注：无 `--` 的字面形 `git log --follow --oneline archive/...` 会因 git 将路径误读为 revision 而报错——勘正件订正命令已带 `--`，此为勘正命令的必要形制，非勘正缺陷。

## 结论

必补项 1（验收 #1 口径修订）已闭合：勘正走 B 新建勘正件、票面原件零触，口径订正正确且实测读数亲手复算一致。施工实体 `424a9fa` 维持在 HEAD，无返工。复验范围限必补项 1，其余验收项沿首轮 QA 结论通过。无代码/配置改动、无凭据明文输出、无 8080/看门狗触碰、无残留进程。

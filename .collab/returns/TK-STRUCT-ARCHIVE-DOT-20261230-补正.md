# 回流件：票 5 验收 #1 口径勘正补正（TK-STRUCT-ARCHIVE-DOT-20261230-1 必补）

- 类型：补正回流（QA 必补项 1，口径勘正，非施工返工）
- 施工提交：`424a9fa`（维持在 HEAD，未返工）
- QA 结论件：`.collab/audits/QA-TK-STRUCT-ARCHIVE-DOT-20261230-1-20261230.md`（`ARCHIVE-DOT-QA: FAIL-带必改`）

## 勘正方式（B 处置）

拆票 v2.1 票面为终审 PASS 件，且多件以 sha256 `7ff96146b3f9790c7985b5cf8dc60afd8590ae9806ea731d6d66086e4e62341f` 锚定引用（本轮现读实测一致），票面本体不可改写。故新建勘正件 `.collab/architect/勘正-票5验收#1口径-20261230.md` 承载订正，票面原件零触。

订正：验收 #1 历史连续性改以旧路径 `git log --follow --oneline -- archive/config-bak/config.json.pre-termdom-20261215` 验；新路径 follow 空输出为单提交方案（`git mv` + `git rm --cached` 净化为纯删除登记）下 `.archive/` 从未进提交树的必然读数，属策略 A 预期，非缺陷。

## 实测输出摘要（2026-12-30 亲手复跑）

- 勘正口径 #1（旧路径 follow）：非空，链 `424a9fa` → `6bdcfd5` → `4dd3e37` → `a1ee277`，exit 0 —— 通过。
- 原字面 #1（新路径 follow）：零行，exit 0 —— 预期空读数（见勘正件判读）。

## 验收 #2、#3 复跑结果

- #2：`git ls-files .archive | wc -l` = 0；`test -d .archive/config-bak && test ! -d archive` 通过 —— 通过。
- #3：`git grep -n 'archive[/\\]' -- '*.py'` 零命中（exit 1） —— 通过。

## 射程

本补正只落两枚 `.collab/` 文档件（勘正件 + 本回执），无代码/配置/测试改动，未碰 8080/看门狗，未输出凭据明文。

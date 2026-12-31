# 回流件：cond_cache 写回可观测化＋写回解耦修复入链

入链完成：单提交 da21c22a49b398e006ae115023ceeb27020e333c，五件入链，.collab/ 未跟踪保留。

- 票：TK-DEF-CONDCACHE-WRITEBACK-20261226-1（写回可观测化）＋ TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 修订 1（写回解耦修复），合并为一个提交入链。
- 提交 hash：`da21c22a49b398e006ae115023ceeb27020e333c`
- 新 HEAD：`da21c22 cond_cache 写回可观测化＋写回解耦修复入链（两票合并单提交）`（父提交 `f12fcf3`）。
- 未 push：ahead 27（`@{upstream}..HEAD`），push 裁定留主理人/用户。
- 提交后 `git status --short` 已跟踪 M 清零（仅未跟踪件保留：`.collab/` 文书、`eval/`、仓根 `.miora` 等历史遗留）。

## 暂存核对记录（提交前）

- `git status --short` 现读：已跟踪 M 三件（`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`、`tests/selftest_termdom_rename.py`），未跟踪新件含白名单两件（`tests/selftest_condcache_writeback.py` 344 行、`tests/selftest_condcache_writeback_decouple.py` 448 行）；`git diff --cached --stat` 提交前为空（无已暂存残留）。
- 预期外核实：`tests/selftest_condcache_writeback.py` 实为未跟踪新文件（非 M），仍在白名单内；`eval/`（2026-12-23）与仓根 `.miora`（2026-12-25）为历史遗留非本票件，不 stage。
- 逐件 `git diff` 抽查边界合规：`split_gateway.py` 仅搬运段逐枚独立＋`_00002_` 回填、写回段解耦判据＋归因行＋D 腿前置门、`_writeback_attribution` helper；parity 仅 split_gateway 钉 `e35d4b81→bf91843c` 滚更；termdom 仅 tsplit body `a9205bfb→aef164a8`、cond-fork region `b126d93f→dfddf957` 两枚钉滚更；新册 decouple 为 D1–D4 测试。
- `git add` 白名单五件逐一列名（禁 `git add .`）；`git diff --cached --stat` 复核暂存集合与白名单逐一相等（5 files changed, 925 insertions(+), 15 deletions(-)）后才 commit。

## git show --stat

```
commit da21c22a49b398e006ae115023ceeb27020e333c
Author: token-ledger-proxy <ledger@local>
Date:   Sat Dec 26 17:03:31 2026 +0800

    cond_cache 写回可观测化＋写回解耦修复入链（两票合并单提交）

 gateway/plugins/comfy_split/split_gateway.py       | 101 +++++-
 tests/selftest_comfy_split_parity.py               |  14 +-
 tests/selftest_condcache_writeback.py              | 344 +++++++++++++++++++
 tests/selftest_condcache_writeback_decouple.py     | 448 +++++++++++++++++++++++++
 tests/selftest_termdom_rename.py                   |  33 +-
 5 files changed, 925 insertions(+), 15 deletions(-)
```

## 提交信息载荷（要点）

- 合并入链理由：可观测化改动此前 QA 通过、部署实跑过但未提交；解耦修复在其上同批承接，两票改动落在同一文件段，无法无损拆分。
- 根因：搬运缺位/复制失败提前 `return run_generic_ab` 截断写回。
- 修复形制：`_00002_` 恰一点验回填、写回解耦（`cfp and emb_names`）、D 腿前置门 `set(emb_names) == set(refs)`、归因落盘镜像。
- 真机判据两笔（部署证据 `CONDCACHE-WRITEBACK-DECPLUE-DEPLOY-VERIFY-20261226`，全绿）：第一笔 prompt_id `1b241af3565b46debeb937059ed619de` 索引回写含 `scalars {"15.seconds": 31.28}`；第二笔 prompt_id `0a118f879b9d4701acd60fdc927d5995` legs 仅 `[["D",1101],["B",3001]]`、T 腿零提交。
- 验收依据：`.collab/audits/QA验收-TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-20261226.md`（「通过可部署，必补 0」）。
- 钉滚更现算：parity split_gateway `e35d4b81→bf91843c`；termdom tsplit body `a9205bfb→aef164a8`；cond-fork region `b126d93f→dfddf957`。

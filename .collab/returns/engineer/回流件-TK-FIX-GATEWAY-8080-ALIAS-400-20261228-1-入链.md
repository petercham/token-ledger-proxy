# 回流件：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 入链

- 类型：完成
- 票号：TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1
- 席位：工程师（alias400-commit）
- 日期：2026-12-28

## 放行依据

- 独立验收通过可部署：`.collab/audits/QA验收-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`
- 部署完成真机改写判据通过：`.collab/returns/engineer/回流件-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1-部署.md`（新 PID 80332，台账 17:34:51 行 model=canonical + model_alias 在场）

## 提交

- commit：`9958094aee5337321975bd5f63ae52acaf3ba2c2`
- 父提交：`b8a5a41`
- 分支：main
- 推送：未 push（push 另行裁定）
- 提交信息：`fix(gateway): 8080 别名入口改写——按后端实时登记改写 model，别名永不发往 8787（TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1）`
- 正文注明：入口改写腿 + 400 兜底重试（修订 5 前置门）+ upstream_error 报文捕获；验收 123/124 PASS（唯一 FAIL 基线 keydist ③-7）；部署真机判据通过。

## 提交范围（钉死三件）

显式 `git add` 三件后，`git diff --cached --name-status` 现读恰 3 件，`git diff --cached --stat` 现读：

```text
M	config.json.example
M	gateway/collector_proxy.py
M	tests/selftest_proxy.py
 config.json.example        |   5 +-
 gateway/collector_proxy.py | 283 ++++++++++++++++++++++++++--
 tests/selftest_proxy.py    | 461 +++++++++++++++++++++++++++++++++++++++++++++
 3 files changed, 737 insertions(+), 12 deletions(-)
```

提交后 `git show --stat HEAD` 复核同上；三件工作树状态为空（已入链干净）。

## 明确未混入

- 工作树另有 6 件 tests 改动未提交（ENV-RENAME-BASE 票的 py-base-cu130 解释器路径改名）：`tests/selftest_comfy_split_parity.py`、`tests/selftest_condcache_writeback.py`、`tests/selftest_condcache_writeback_decouple.py`、`tests/selftest_media_profile.py`、`tests/selftest_scalar_return.py`、`tests/selftest_te_sm_adapt_v2.py`。
- `.collab/` 全部未跟踪文书（设计/票/回流/审计）、`.scratch/` 日志、`config.json`（gitignore 实例件）均未 add、未提交。

# 提交回执 — TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231

- 提交哈希：`69a7b49`（父 `0106b0f`）
- 提交信息：`TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231: 400 超窗行账本记录真实 prompt（非 200 从 upstream_error 解析）`
- 暂存清单（5 件，逐个 add，`git diff --cached --stat` 核对）：`gateway/collector_proxy.py`（M，+45）、`tests/selftest_proxy.py`（M，6 行钉值订正）、`tests/selftest_overflow_prompt.py`（A，+112）、`.collab/returns/TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231.md`（A，+34）、`.collab/audits/QA-TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231.md`（A，+72；首行 `LEDGER-OVERFLOW-PROMPT-QA: PASS`）。`.collab/` 其余 ?? 历史件未触。
- 推送：`git -c http.proxy= -c https.proxy= push origin main` 成功，`0106b0f..69a7b49 main -> main`。提交后 `git rev-list --left-right --count HEAD...@{u}` = `0 0`，本地与远端同步。
- 重启 8080：旧 PID `105560`（启动 2026-12-30 17:01:51，命令行 `gateway\collector_proxy.py --config config.json`）已 `Stop-Process`；看门狗自动重拉，新 PID `6936`（启动 12/31/2026 08:38:25，提交后），命令行同为 collector_proxy。轮询 `http://127.0.0.1:8080/health` 首轮即 HTTP 200（约 90 秒上限内）。
- 未触：未改任何代码内容；未碰 `config.json`/凭据；未杀看门狗与 8787/1101/2001/3001。

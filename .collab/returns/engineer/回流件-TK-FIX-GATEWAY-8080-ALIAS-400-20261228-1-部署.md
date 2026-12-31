# 回流件 · TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 · 部署（单杀 8080 换件）

- 席位：工程师席（alias400-deploy）
- 日期：2026-12-28
- 类型：完成
- 放行依据：`.collab/audits/QA验收-TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1.md`（验收通过，可部署，必补无）
- 写域：零代码改动、零 config 改动、零 key 册触碰（部署只换进程；探针仅进程内读 key，key 明文未打印/未落盘）

## 1. 换件动作

| 项 | 旧 | 新 |
|---|---|---|
| PID | 52796 | 80332 |
| 命令行 | `"C:\ProgramData\anaconda3\python.exe"  gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"` | `"C:\ProgramData\anaconda3\python.exe"  gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"`（逐字同款） |
| 启动入口 | — | `C:\Work\Projects\token-ledger-proxy\start-proxy.bat --no-pause`（看门狗 `config.json` 的 `proxy_launch.cmd` 同款；bat 解释器优先级：`TOKEN_LEDGER_PYTHON` → anaconda3 → `.venv` → 裸 python，本次解析为 anaconda3） |

- 杀法：`cmd //c "taskkill /PID 52796 /F"`（Git Bash 斜杠转义）。杀前现读确认 52796 为 8080 LISTENING 进程且命令行是 `gateway\collector_proxy.py`；杀后确认 8080 无监听、8787 仍在监听（PID 89048）。
- 未触碰：看门狗（PID 70988、53292 仍在岗）、8787 引擎（89048）、ComfyUI 宿主 1101/2001/3001 均未杀、未重启。
- config.json 三键换件后现读在位：`alias400_retry: true`、`upstream_error_capture: true`、`upstream_error_max_bytes: 512`。

## 2. 探活三读数（换件后）

| 探活 | 读数 | 结论 |
|---|---|---|
| `GET http://127.0.0.1:8080/health` | 200 `{"ok":true}` | PASS |
| 带合法 key `GET /ledger-recent?limit=1` | 200（key 取自 `data/direct-keys.json` 进程内读取，只记指纹 `514c6a7e`、label 机主；最新行 ts `2026-12-28 17:34:48`、fp `2818a2b4`） | PASS |
| 无 key `GET /ledger-recent?limit=1` | 401 | PASS（对照） |
| `GET http://127.0.0.1:8787/v1/models` | 200，models = `[('muse-glimmer-1.5-30b', 'loaded')]`（恰一枚 loaded，取数面满足改写谓词） | PASS |

## 3. 真机一发（别名改写判据）

- 请求：经 8080 `POST /v1/chat/completions`，key 指纹 `514c6a7e`（脱敏），`model: "部署验收别名-20261228"`（不在册别名）、非流式、`messages: [{user, "ping"}]`、`max_tokens: 8`。
- 回样：HTTP **200**，`resp_len=813`，`chat_resp_model = muse-glimmer-1.5-30b`（canonical），`choices[0].message.content` 为空字符串（ping / max_tokens=8 下正常回样，HTTP 与 model 面判据满足）；`chat_error` 缺位。
- 台账新行（`data/requests-2026-12-28.jsonl` 直读 + `/ledger-recent` 匹配 `model_alias` 双读一致）：
  - `ts: 2026-12-28 17:34:51`、`model: muse-glimmer-1.5-30b`（canonical）、`model_alias: 部署验收别名-20261228`（原别名在场）、`fp: 514c6a7e`、`key: 机主`
  - `model_retry`：**无**（入口改写命中、未走兜底重试）；`upstream_error`：**无**。
- 判据结论：入口改写命中（取数面读到恰一枚 loaded → 改写为 canonical 后直发 200），非 fail-closed 原样转发、非 400 兜底重试。

## 4. 结论

部署成功：8080 已换上工作树新代码进程（80332），探活三读数全绿，真机别名改写判据通过（200 + 台账 model=canonical 且 model_alias 在场 + 无 model_retry）。无回滚触发。入链另派，本席未提交；工作树代码/配置原样未动（`git status`：`gateway/collector_proxy.py`、`config.json.example`、`tests/selftest_proxy.py` 三件仍为未提交施工态）。

探针脚本留 `.scratch/alias400-deploy/probe.py`（临时工作物，不入链）。

# QA 独立验收：TK-MAINT-LLM-GLIMMER-HOIST-20261230-1

GLIMMER-HOIST-QA: PASS

验收席：llm-glimmer-hoist-qa（独立验收，未采信施工席结论，全部亲手复算复测）
依据：派单 §六验收要点；回执 `.collab/returns/TK-MAINT-LLM-GLIMMER-HOIST-20261230.md`
方式：只读验收，未改任何文件，未重启任何服务。

## 逐项结论

### 1. 新副本 SHA256 与源逐字相等——通过
独立重算（certutil -hashfile SHA256，未读施工席 sha256-check.txt 采信）：
- DFlash：源 `cf586a3035eb727ba44394c9470bc728320f6cd48eefec387a909dc83654934b` = 副本同值；大小均 19,307,681,444 B。
- 非 DFlash：源 `4acd189d4a9d00e37f5337b02bdc4036550cad44fc59457ba907b94135f8415c` = 副本同值；大小均 17,437,003,994 B。

### 2. 两件启动配置 diff 仅 model 行——通过
- `diff -u` 备份 vs 现行：两件各仅 1 处单行差异（第 5 行 `model` 由 `C:/Work/LLM/models/...` 改为 `C:/Work/Projects/token-ledger-proxy/models/llm/...`），其余字段零变化。
- 备份在位：`.scratch/llm-hoist-20261230/glimmer-1.5-30b-0.10.0.json.20261230-201519.bak` 与 `...-nodrafter.json.20261230-201519.bak`。

### 3. 8787 新路径在岗 + 8080 前门推理可用——通过
- 引擎进程：basalt.exe PID 106876（父 81444，serve 主进程 81728），命令行 `--model C:\Work\Projects\token-ledger-proxy\models\llm\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`。
- `GET http://127.0.0.1:8787/v1/models` → HTTP 200，`id=muse-glimmer-1.5-30b`，`status.value=loaded`。
- 经 8080 前门 `POST /v1/chat/completions`（model=muse-glimmer-1.5-30b，max_tokens=32，key 仅程序内读取、未回显）→ HTTP 200，`content='pong'`，`finish_reason=stop`，usage prompt_tokens=157 / completion_tokens=26。

### 4. 旧源未动、在岗面全、未提交 git——通过
- 旧源两文件时间戳仍为 2026-12-23 02:40（DFlash）/ 02:00（非 DFlash）。
- 看门狗 PID 70988、53292 在岗；监听全在：1101(PID 65756)、2001(90648)、3001(71884)、8080(105560)、8787(81444)。
- `git status --porcelain --untracked-files=no` 输出为空（仓内跟踪文件零改动）；HEAD 为 41c11ec（MODELS-HOIST 提交，非本票），本票未提交 git。

## 结论

四项验收要点全部通过。本票施工符合派单 §三/§五 口径：只复制不改名、校验先于改配置、只杀引擎链不杀看门狗与四端口、未动旧源与 config.json/start-basalt.bat、未含 key 明文。判词归签字席，本件为 QA 独立验收证据面。

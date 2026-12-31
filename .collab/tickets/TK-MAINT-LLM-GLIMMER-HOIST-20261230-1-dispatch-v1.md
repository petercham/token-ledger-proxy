# 派单：LLM glimmer 模型迁入仓内 models/llm/（TK-MAINT-LLM-GLIMMER-HOIST-20261230-1）

## 一、裁定与背景

用户裁定 2026-12-30 20:06：LLM 模型全量约 294 GiB（编译包 Basalt-pack 147.9 GiB + 原始权重约 145 GiB），C 盘只剩约 63.9 GiB，复制全量物理放不下；选定「先只迁在用的 glimmer（推荐）」。本票只迁 8787 当前在用的 glimmer DFlash 编译包，其余模型（Qwen3.8/Qwen3.6/Glimmer 原始 safetensors/assistant、Qwen4 .basalt）不在本票范围，旧文件一律保留作回滚与后续迁移源。

## 二、现读基线（主理人 2026-12-30 现读）

- 在用进程：basalt.exe PID 91508，`--model C:\Work\LLM\models\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`（19.3 GiB，2026-12-23 02:40）。父链 61004（serve.server）← 74644 ← 57704（basalt.exe serve）← cmd 73300 ← 看门狗 53292。
- 看门狗 `config.json` guard_services：`llm-basalt` 8787 enabled=1，launch＝`cmd /c C:\Work\LLM\Basalt\start-basalt.bat --no-pause`；`start-basalt.bat` 无 --config 时默认钉死 `launch\glimmer-1.5-30b-0.10.0.json`。看门狗每 5s 巡检，探活失联即自动重拉——**重启 8787 不需要先停看门狗**，停掉引擎进程后看门狗会按新配置自动重拉；但须先改好配置再停进程（否则重拉回旧配置）。
- 换件配置两件（全文已读，`model` 行是唯一旧路径，其余字段 version/models[].alias/gpu/max-context/kv/vision/max-running/engine/server 一律不动）：
  - `C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json`（现役 DFlash 档，`max-running: 8`）
  - `C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0-nodrafter.json`（备档，指向非 DFlash 版 `Muse-Glimmer-1.5-30B-NVFP4.basalt` 17.4 GiB）
- `.gitignore` L18-19：`models/*` + `!models/extra_model_paths.yaml`——`models/llm/**` 权重文件被 `models/*` 忽略，**无需改 .gitignore**。本票仓内无任何 git 跟踪文件改动，**本票不提交**（只有仓外物理搬迁 + 仓外配置改动）。
- `C:\Work\LLM\models` 与仓根同在 C: 卷；复制峰值占用＝新增 19.3 GiB（DFlash）+ 若备档一并复制另 17.4 GiB。当前剩余约 63.9 GiB，复制后剩余仍 >25 GiB。

## 三、施工步骤（严格顺序，不得跳步）

1. **复制现役 DFlash 编译包**：`C:\Work\LLM\models\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt` → `C:\Work\Projects\token-ledger-proxy\models\llm\Basalt-pack\`（先建目录）。用 `robocopy /COPY:DAT` 或 PowerShell `Copy-Item`，**禁止用 rename/move**（旧文件保留回滚）。复制完立即做 SHA256 对等校验，**不一致立即停手上报，不得改配置**。
2. **同步复制备档非 DFlash 包**（17.4 GiB）：`Muse-Glimmer-1.5-30B-NVFP4.basalt` → 同一新目录，SHA256 对等校验。两份复制总计约 36.7 GiB，剩余空间仍安全。
3. **改两件启动配置**：两文件 `model` 行由 `C:/Work/LLM/models/Basalt-pack/...` 改为 `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/...`，其余字节一字不动。改前把两件原文件备份到 `.scratch/llm-hoist-20261230/`（带时间戳后缀）。
4. **重启 8787**：只杀引擎进程链（basalt.exe 91508 及其父链 serve.server 61004/74644——杀最底层 basalt.exe 即可触发父链退出；**禁止杀看门狗 70988/53292，禁止杀 8080、1101、2001、3001**）。看门狗按新配置自动重拉；等待至 8787 `/v1/models` 返回 200 且加载的模型路径为新路径（查新进程命令行或日志确认 `--model` 指向 `models/llm/`）。
5. **实证**：`GET http://127.0.0.1:8787/v1/models` 返回 200 且模型别名为 `muse-glimmer-1.5-30b`；再走 8080 前门发一条最小补全请求（经 8080，带有效 key——**key 只许程序内校验，禁止回显明文**），确认 8787 新路径下推理可用。实证结果写入回执。

## 四、回滚（零停机可逆）

两件启动配置还原备份 → 杀 8787 引擎进程 → 看门狗按旧配置自动重拉。旧 `C:\Work\LLM\models\Basalt-pack\` 两文件全程未动，回滚不依赖新副本。

## 五、红线

- 禁止删除/改名 `C:\Work\LLM\models\` 下任何文件；禁止动 Strata（enabled=0）、Qwen3.8/Qwen3.6/Qwen4 的任何文件与配置；禁止动 `config.json`、`start-basalt.bat` 本体、看门狗、8080/1101/2001/3001。
- 禁止在复制未校验通过前改配置；禁止一次杀掉看门狗；禁止把凭据明文写进回执/日志。
- 复制中途磁盘剩余 <10 GiB 立即停手上报。
- 本票不提交 git（仓内零跟踪改动）。回执落 `.collab/returns/TK-MAINT-LLM-GLIMMER-HOIST-20261230.md`，只写结论＋证据摘要＋路径，不贴全文、不含 key。

## 六、验收要点（供 QA 席）

1. 新副本两文件 SHA256 与源文件逐字相等（独立复算）。
2. 两件启动配置 diff 仅 `model` 行一条，其余字段零变化；备份在位。
3. 8787 进程命令行 `--model` 指向 `models/llm/Basalt-pack/...`，`/v1/models` 200，8080 前门补全实测通过。
4. 旧源文件未动、看门狗与五端口全程在岗。

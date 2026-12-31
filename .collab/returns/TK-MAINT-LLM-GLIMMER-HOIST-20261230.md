# 回流件：TK-MAINT-LLM-GLIMMER-HOIST-20261230-1（glimmer 迁入仓内 models/llm/）

回流类型：完成
接手席：llm-glimmer-hoist-eng2（上一席 llm-glimmer-hoist-eng 中断于收尾，接手只做步骤 4/5 与回执，未重做复制与改配置）

## 结论

已完成：两包 SHA256 对等校验通过 → 杀 serve 主进程 57704 → 看门狗整链重拉 → 8787 新引擎 `--model` 指向仓内新路径、`/v1/models` 200 → 8080 前门最小补全实测通过（`pong`）。旧源两文件未动，看门狗与 8080/1101/2001/3001 全程在岗。本票不提交 git。

## 证据摘要

1. **SHA256 对等（接手席现算，落 `.scratch/llm-hoist-20261230/sha256-check.txt`）**
   - DFlash：源 `CF586A30…83654934B` = 副本 `CF586A30…83654934B`，大小均为 19,307,681,444 B ✓
   - 非 DFlash：源 `4ACD189D…F8415C` = 副本 `4ACD189D…F8415C`，大小均为 17,437,003,994 B ✓
2. **配置 diff 仅 model 行**（diff 备份 vs 现行，两件均为第 5 行单行差异，其余字段零变化）
   - `glimmer-1.5-30b-0.10.0.json` → `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`
   - `glimmer-1.5-30b-0.10.0-nodrafter.json` → `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt`
   - 备份在位：`.scratch/llm-hoist-20261230/*.20261230-201519.bak`
3. **换件重启**：杀 serve 主进程 57704（未杀看门狗 70988/53292、未杀 8080/1101/2001/3001）；新链：serve 主进程 81728 → 81444 → 引擎子进程 **106876**，`--model C:\Work\Projects\token-ledger-proxy\models\llm\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`
4. **实证**：`GET http://127.0.0.1:8787/v1/models` → 200，`id=muse-glimmer-1.5-30b`、`status.value=loaded`；经 8080 前门 `POST /v1/chat/completions`（model=muse-glimmer-1.5-30b，max_tokens=32，key 仅程序内读取、未回显）→ HTTP 200，`content='pong'`、`finish_reason=stop`，usage prompt_tokens=153 / completion_tokens=26。
5. **零触核**：旧源 `C:\Work\LLM\models\Basalt-pack\` 两 glimmer 文件时间戳仍为 12-23 未动；`config.json`、`start-basalt.bat`、看门狗未动；未提交 git。

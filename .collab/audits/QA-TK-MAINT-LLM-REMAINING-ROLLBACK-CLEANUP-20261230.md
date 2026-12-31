# QA 验收结论：LLM 旧位回滚件清理

LLM-ROLLBACK-CLEANUP-QA: PASS

- 票号：TK-MAINT-LLM-REMAINING-ROLLBACK-CLEANUP-20261230
- 验收席：QA（沈得严）
- 验收方式：只读独立现读，未采信施工回执结论；未改任何文件、未杀进程、未重启服务。
- 施工回执：`.collab/returns/TK-MAINT-LLM-REMAINING-ROLLBACK-CLEANUP-20261230.md`（全文已读）

## 逐项核验（独立现读）

1. **旧位不存在** —— 通过。
   - `ls /c/Work/LLM/models`：No such file or directory。
   - `ls /c/Work/LLM/models/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`：不存在。
   - `ls -ld /c/Work/LLM/models/Basalt-pack`：不存在。

2. **新位文件存在且大小一致** —— 通过。
   - `stat`：`19307681444` 字节（19,307,681,444），路径 `models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`。

3. **models/llm/ 六目录齐** —— 通过。
   - `Basalt-pack`、`Muse-Glimmer-1.5-30B-NVFP4`、`Muse-Glimmer-1.5-30B-NVFP4-assistant`、`Qwen3.6-27B-GGUF`、`Qwen3.6-27B-MTP-GGUF`、`Qwen3.8-Flash-Next` 全部在位，未被误伤。

4. **8787 引擎指向新位，无旧位进程** —— 通过。
   - 8787 监听归属 PID 81444 `python.exe -m serve.server --config C:\Work\LLM\Basalt\launch\glimmer-1.5-30b-0.10.0.json`。
   - 子进程 `basalt.exe --serve --model C:\Work\Projects\token-ledger-proxy\models\llm\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`。
   - 全进程命令行扫描 `C:\Work\LLM\models`：仅命中本次验收自查的 powershell 查询进程本身，无真实进程指向旧位。
   - `GET http://127.0.0.1:8787/v1/models` → HTTP 200，`status.value = "loaded"`。

5. **8080 在岗** —— 通过。
   - `GET http://127.0.0.1:8080/health` → HTTP 200，`{"ok":true}`。

6. **git 与 launch 配置未动** —— 通过。
   - HEAD：`41c11ecc22e65060b0bb9320565116867cafebd0`（仍为 `41c11ec`）。
   - `git status --porcelain` 中无跟踪文件改动（仅未跟踪件）。
   - `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json` 第 5 行 `model` 仍指 `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`。

7. **回执与现场一致** —— 通过（附不可复验项说明）。
   - 删除顺序（单件文件 → 空 `Basalt-pack` → 空 `models`）与现场三级均不存在相符；删后复核（新位仍在、大小不变、8787/8080 仍在岗）逐条与现读一致，无虚报。
   - 哈希一致声明系删前现算，旧位删后已不存在，删后无法复算；新位大小与回执所载旧位大小一致、引擎已从新位 loaded，未见反证。记为「删前声明·删后不可复算」，不计入虚报。

## 结论

七项验收口径均满足，判 **PASS**。无必改项。

- 验收席：QA（沈得严）
- 验收日期：2026-12-30

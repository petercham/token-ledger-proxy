# 回流件：LLM 剩余旧位回滚件清理

- 票号：TK-MAINT-LLM-REMAINING-ROLLBACK-CLEANUP-20261230
- 回流类型：完成
- 席位：工程师（柯会码）
- 时间：2026-12-30 23:45
- 仓内跟踪改动：零（未提交 git；push 由主理人另行处理）

## 结论

旧位回滚副本已删除，旧位 `C:/Work/LLM/models/` 已不存在；新位文件完整在岗，8787 与 8080 均在岗。

## 删除前核实

- 旧位文件存在：`C:/Work/LLM/models/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`
  - 大小：19,307,681,444 字节，与派单预期一致。
  - 旧位 `C:/Work/LLM/models/` 仅含 `Basalt-pack/`，该目录仅含上述一件文件。
- 新位文件存在：`C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`
  - 大小：19,307,681,444 字节。
- SHA256 现算：旧位与新位**一致**（完整哈希不回显）。
- 8787 进程指向新位：
  - 监听 `127.0.0.1:8787` 的进程为 `serve.server`，经配置 `C:/Work/LLM/Basalt/launch/glimmer-1.5-30b-0.10.0.json` 启动；
  - 配置与子进程 `basalt.exe --serve --model` 均指向 `C:\Work\Projects\token-ledger-proxy\models\llm\Basalt-pack\Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`；
  - 未见任何进程命令行指向旧位文件。
- 删前探活：`GET http://127.0.0.1:8787/v1/models` 返回 200，模型状态 `loaded`；`GET http://127.0.0.1:8080/health` 返回 200。

## 删除动作

1. 删除旧位单件文件（`rm`），`Basalt-pack/` 变空。
2. `rmdir C:/Work/LLM/models/Basalt-pack`（空目录才删，成功）。
3. `rmdir C:/Work/LLM/models`（空目录才删，成功）。

未触碰 `models/llm/` 下任何文件、launch 配置、Strata/Qwen3.8/Qwen3.6/Qwen4 文件，未杀任何进程，未改 `config.json`、看门狗或启动 bat。

## 删除后复核

- 旧位文件不存在；`C:/Work/LLM/models/Basalt-pack/` 不存在；`C:/Work/LLM/models/` 不存在。
- 新位文件仍在，大小仍为 19,307,681,444 字节。
- `GET http://127.0.0.1:8787/v1/models` 仍返回 200，状态 `loaded`。
- `GET http://127.0.0.1:8080/health` 仍返回 200。

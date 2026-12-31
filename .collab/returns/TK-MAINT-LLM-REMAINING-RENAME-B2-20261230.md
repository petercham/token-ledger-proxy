# 回流件：TK-MAINT-LLM-REMAINING-RENAME-B2-20261230（LLM 剩余权重 rename 第二批）

- 类型：完成
- 执行席：llm-rename-b2-eng（工程师席）
- 盘点明细：`.scratch/LLM-RENAME-B2-before.txt`；grep 原始命中：`.scratch/LLM-RENAME-B2-grep.txt`；9 件配置改前备份：`.scratch/llm-rename-b2-bak/`
- 全程零杀进程、零重启、未动 start-basalt.bat / start-strata.bat / 仓内 config.json / 看门狗；未提交 git（models/llm/** gitignore，launch 配置仓外）。
- 本回执只载结论与证据摘要；不贴配置全文、不贴文件清单、不含任何 api_key/key 明文。

## 第 0 步 搬前盘点 + 哈希比对：PASS（全对等）

| 对象 | 实读 | 基线 | 结论 |
|---|---|---|---|
| 源 `C:/Work/LLM/models/Basalt-pack/` | 4 件，158,770,737,264 B | 同 | 一致 |
| 源 `C:/Work/LLM/models/Qwen3.8-Flash-Next/` | 10 文件，85,349,095,718 B | 同 | 一致（逐件字节见盘点明细） |
| `C:/Work/LLM/Basalt/models/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` | 87,641,785,313 B，mtime 2026-11-21 | 同 | 一致 |
| `C:/Work/LLM/Basalt/models/mtp-bf16/` | 35 文件，5,214,329,185 B | 只盘点 | 未动 |

哈希比对（SHA256）：
- `Basalt/models/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` 与源 `Basalt-pack/` 同名件：**两哈希完全相等** `630e533bb231c779db2f23637cbf2a07a5fde61d6f11b7dce38e964cca7bba51` → 按红线删除了 `Basalt/models/` 纯重复件（87,641,785,313 B），`mtp-bf16/` 未碰。
- 附加发现：目标 `models/llm/Basalt-pack/` 已存在同名 `Muse-Glimmer-1.5-30B-NVFP4.basalt`（inode 与源不同，非硬链）；源/目标两件 SHA256 完全相等 `4acd189d4a9d00e37f5337b02bdc4036550cad44fc59457ba907b94135f8415c` → 未覆盖搬运，删源重复件，目标件保留。

## 第 1 步 Basalt-pack 余件改名：PASS

- `mv`：`Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt`（87,641,785,313 B）、`Qwen4-35B-A3B-NVFP4.basalt`（34,384,266,513 B）→ 目标 `models/llm/Basalt-pack/`，inode 不变（同卷 rename），搬后字节逐件核对一致。
- glimmer 非 DFlash 备档：按哈希相等口径删源重复件（见第 0 步），目标件保留原样。
- **源 `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`（19,307,681,444 B）原位不动** —— 活体引擎最后回滚件，本批故意不搬。终态源 `Basalt-pack/` 仅剩此 1 件。

## 第 2 步 Basalt launch 配置改指（7 件）：PASS

- 7 件先备份至 `.scratch/llm-rename-b2-bak/`，仅换 `model` 行前缀 `C:/Work/LLM/models/Basalt-pack` → `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack`（字节级替换，保留原行尾：6 件 CRLF、qwen4 LF）。
- 逐件 `diff -u` 对照备份：**每件恰 2 行差异（1 删 + 1 增，均为 `model` 行）**；7 件 JSON 均可解析；旧前缀残留 0。
- 两件 glimmer 配置已指新位，未动。首次 sed 试改因行尾 CRLF→LF 被 diff 检出，已从备份恢复重做（无残留影响）。

## 第 3 步 Qwen3.8-Flash-Next 整目录改名：PASS

- `mv` 整目录 → `models/llm/Qwen3.8-Flash-Next`；搬后 10 文件 / 85,349,095,718 B 与搬前逐件一致；源 GONE；`IQ3_S/`、`mtp/rt/` 相对结构原样。

## 第 4 步 Strata 现役配置改指（2 件）：PASS（api_key 未触）

- `iq3_s-128k.json`：先备份；字节级替换（JSON 转义双反斜杠形 6 处 + 正斜杠形 2 处，共 8 处，与派单口径一致），仅路径前缀，斜杠形式逐行保持。`diff -u` 恰 16 行差异（8 对路径行）；JSON 可解析；反向还原前缀后与备份**逐字节相等**（证明 api_key 及全部其他字节未动）；旧前缀残留 0。
- `iq3_s-128k.choices.json`：先备份；仅行 14 `model_path` 1 处替换。`diff -u` 恰 2 行差异；JSON 可解析；反向还原逐字节相等；旧前缀残留 0。
- 未启用 llm-strata、未启动 Strata：仓内 `config.json` 中 `llm-strata` 仍 `enabled: 0`，git 状态未改。

## 第 5 步 残余引用 grep：PASS（现役配置零残留）

`grep -rni` 扫 `C:/Work/LLM/`（排除 `models/` 与 `*.log`），18 条命中，分类如下（无现役配置残留）：

| 类别 | 件数 | 明细 |
|---|---|---|
| `.bak-*` 备份（历史件，不改） | 4 | `Basalt/launch/qwen4-35b-a3b-0.10.0.json.bak-10slot-20261221-12slotwin`、`.bak-6slot-20261221`；`Strata/.../launch/iq3_s-128k.json.bak-before-teamkeys`（2 处） |
| `procs/` 运行态残留 | 1 | `Strata/localappdata/Strata/procs/29680.json`（运行态命令记录） |
| 文档 / 记忆件 | 5 | `.workbuddy/memory/` 下 4 件（11-03/11-21/12-16/MEMORY.md）+ `Basalt/.workbuddy/memory/2026-11-21.md` |
| llama.cpp 旧响应样本 | 7 | `llama.cpp/bin/{c1,c2,g2,g3,gen1,gen2,gen64k}.json`（历史响应内嵌旧路径文本） |
| 崩溃转储（二进制） | 1 | `Strata/terminal/strata-stall-4140.dmp` |

现役配置（7 件 Basalt launch + 2 件 Strata launch + glimmer 配置）残留 = 0。

## 第 6 步 dry-run / 校验探测：PASS（有校验面）

- `basalt.exe --help` 确有校验面：`basalt config check FILE`（读配置不启动）与 `basalt doctor`。
- `config check qwen4-35b-a3b-0.10.0.json` → exit 0（通过）。
- `config check iq3_s-128k.json` → exit 1，但报错为 `models[0]: --parallel is not an engine flag` 与 `--slot-full-context is not an engine flag`——系该旧版配置自带的引擎旗标问题，**与本次路径改指无关**（备份件同样报错性质；路径前缀本身未被判错）。静态校验（JSON 解析 + diff 仅路径行）已覆盖改指正确性，此缺口登记为既有配置债，未自行修补。

## 第 7 步 服务在岗确认（只探活）：PASS

- 8787 `/v1/models` → 200；8080 `/` → 401（在岗）；1101 / 2001 / 3001 `/api/system_stats` → 200。

## 终态

- 源 `C:/Work/LLM/models/`：仅剩 `Basalt-pack/`，内仅 `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt` 回滚件。
- 目标 `models/llm/Basalt-pack/`：4 件（2 件 B1 glimmer + Qwen3.8 + Qwen4）；`models/llm/Qwen3.8-Flash-Next/`：10 文件。
- `C:/Work/LLM/Basalt/models/`：仅剩 `mtp-bf16/`（重复 .basalt 已按哈希相等删除）。
- 全部 9 件配置改动均有 `.scratch/llm-rename-b2-bak/` 备份；零进程操作、零重启。

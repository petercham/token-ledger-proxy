LLM-RENAME-B2-QA: PASS

# QA 独立验收：TK-MAINT-LLM-REMAINING-RENAME-B2-20261230（LLM 剩余权重 rename 第二批）

- 验收席：llm-rename-b2-qa（沈得严）
- 方式：只读现读，未改任何文件、未启停任何进程；结论不采信施工席数字，逐项独立实读。
- 基线：`.collab/audits/LLM-REMAINING-MIGRATION-INVENTORY-20261230.md`；备份：`.scratch/llm-rename-b2-bak/`（9 件）。
- 本件只载结论与实读证据摘要，不贴文件清单全文，不含任何 api_key/key 明文。

## 1. 目标文件对等 — PASS

- `models/llm/Basalt-pack/` 实读 4 件（派单试探的「5 件」不成立，实读为准）：
  - `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt` 19,307,681,444 B
  - `Muse-Glimmer-1.5-30B-NVFP4.basalt` 17,437,003,994 B
  - `Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` 87,641,785,313 B
  - `Qwen4-35B-A3B-NVFP4.basalt` 34,384,266,513 B
  逐件字节与基线盘点一致；无 glimmer 额外副本（两个 glimmer 件即上述两件）。
- `models/llm/Qwen3.8-Flash-Next/` 实读 10 文件 / 85,349,095,718 B，逐件字节与基线一致；`IQ3_S/` 两分片（55,481,752,424 / 22,880,138,432 B）与 `.done`/`.meta`、`mtp/rt/`（dense.bin 116,099,072 / dense.txt 1,880 / experts.bin 707,788,800）、`mmproj-…BF16.gguf`（907,543,008 B）相对结构在位。

## 2. 源目录 GONE / 回滚件保留 — PASS

- `C:/Work/LLM/models/` 仅剩 `Basalt-pack/`，内仅 `Muse-Glimmer-1.5-30B-NVFP4-DFlash.basalt`（19,307,681,444 B）回滚件。
- `C:/Work/LLM/models/Qwen3.8-Flash-Next/` 不存在；源 `Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt` 不存在。
- `C:/Work/LLM/Basalt/models/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S.basalt` 已删；`mtp-bf16/` 仍在，35 文件 / 5,214,329,185 B，与搬前盘点一致。

## 3. glimmer 备档去重复核 — PASS

- 目标 `models/llm/Basalt-pack/Muse-Glimmer-1.5-30B-NVFP4.basalt` 实算 SHA256 前 8 位 `4acd189d`、后 8 位 `35f8415c`，与已知值 `4acd189d…f8415c` 前后 8 位吻合（哈希全文不回显）。
- 源同名件不存在（见 §2）。

## 4. 配置 diff 独立复核（对照 `.scratch/llm-rename-b2-bak/`）— PASS

- Basalt launch 7 件：逐件 `diff -u` 均恰 2 行差异（1 删 + 1 增），差异行仅 `model` 路径，旧值 `C:/Work/LLM/models/Basalt-pack/…` → 新值 `C:/Work/Projects/token-ledger-proxy/models/llm/Basalt-pack/…`；7 件 JSON 均可解析；旧前缀残留 0。
- Strata `iq3_s-128k.json`：恰 16 行差异（8 删 + 8 增）；JSON 可解析；旧前缀残留 0；程序内比对 `api_key` 字段与备份**一致**（不回显任何 key 值或文件内容）；非路径字段归一化后与备份全等；仓内 `config.json` 中 `llm-strata` 仍 `enabled=0`。
- Strata `iq3_s-128k.choices.json`：恰 2 行差异（1 删 + 1 增），差异在行 14 `model_path`；JSON 可解析；旧前缀残留 0。

## 5. 残余 grep — PASS（现役面零残留）

- 独立 `grep -rni` 扫 `C:/Work/LLM/`（排除 `models/` 与 `*.log`），20 条命中；按文件分类实读：
  - `.bak-*` 备份 4 处命中（qwen4 两枚 `.bak-*`、Strata `iq3_s-128k.json.bak-before-teamkeys` 2 处）；
  - `procs/` 运行态残留 1 件（`Strata/localappdata/Strata/procs/29680.json`）；
  - 文档/记忆件 6 处（`.workbuddy/memory/` 与 `llama.cpp/.workbuddy/memory/` 历史记录）；
  - llama.cpp 旧响应样本 7 件（`llama.cpp/bin/{c1,c2,g2,g3,gen1,gen2,gen64k}.json`）；
  - 崩溃转储 1 件（`Strata/terminal/strata-stall-4140.dmp`，二进制命中）；
  - 另 1 处未被施工席报告列入：`llama.cpp/start-8686.cmd` 一次性启动脚本行 10 指向已迁 `Qwen3.6-27B-MTP-GGUF` 旧位（非现役配置，非 Basalt/Strata 现役链；B1 批次范围外，登记观察，不构成 B2 必改项）。
- 现役配置（Basalt launch 7 件 + glimmer 两件 + Strata 现役 2 件）旧路径残留 = 0；分类与施工席报告大致一致（唯一增项为上述 `start-8686.cmd` 历史脚本）。

## 6. 服务在岗 — PASS

- 8787 `/v1/models` → 200（返回 `muse-glimmer-1.5-30b` loaded）；8080 `/` → 401（在岗）；1101 / 2001 / 3001 `/api/system_stats` → 200。

## 7. iq3_s-128k `config check` 报错定谳（既有债，非本批引入）

- 独立复跑 `basalt config check`：`Basalt/launch/iq3_s-128k.json` exit=1，报错仅两条 `models[0]: --parallel is not an engine flag` / `--slot-full-context is not an engine flag`，**无任何路径报错**；`qwen4-35b-a3b-0.10.0.json` exit=0。确认该报错与路径改指无关，属既有配置引擎旗标债；未修补。

## 结论

六项验收口径全部独立实读通过。`LLM-RENAME-B2-QA: PASS`（无必改项；唯一观察项 `llama.cpp/start-8686.cmd` 旧位引用属 B1 批次范围外历史脚本，不阻断本批验收）。

# 回流件：TK-MAINT-LLM-REMAINING-RENAME-B1-20261230

类型：完成
席位：工程师（柯会码）
执行：2026-12-30，同卷整目录 `mv` rename（源 `C:/Work/LLM/models/` → 目标 `C:/Work/Projects/token-ledger-proxy/models/llm/`），顺序 1→4，每目录搬后即复核。未改任何配置、未重启/杀任何进程、未删除任何文件、未提交 git。搬前/搬后盘点明细见 `.scratch/LLM-RENAME-B1-before.txt`（分段落盘）。

## 对等结论（搬前实读 vs 搬后实读，文件数/总字节逐目录相等）

| # | 目录 | 搬前 | 搬后 | 源状态 |
|---|------|------|------|--------|
| 1 | Muse-Glimmer-1.5-30B-NVFP4-assistant | 19 / 1,870,273,323 B | 19 / 1,870,273,323 B | GONE |
| 2 | Qwen3.6-27B-GGUF | 1 / 16,817,244,384 B | 1 / 16,817,244,384 B | GONE |
| 3 | Qwen3.6-27B-MTP-GGUF | 1 / 17,106,773,120 B | 1 / 17,106,773,120 B | GONE |
| 4 | Muse-Glimmer-1.5-30B-NVFP4 | 53 / 34,859,717,784 B | 53 / 34,859,717,784 B | GONE |

`.cache` 单列行（目录 4 内随整目录搬迁，未单独处理）：搬前 `.cache/huggingface` 35 / 17,429,569,421 B → 搬后 35 / 17,429,569,421 B，对等。

搬前实读与盘点报告所载文件数/字节数全部一致，无差异。盘中无任何文件缺失或字节偏差，未触发停手条件。

## 磁盘剩余（C 盘，`df -k /c`）

- 搬前：29,997,876 KiB（约 28.61 GiB）
- 搬后：29,996,176 KiB（约 28.60 GiB）
- 差值 1,700 KiB 属系统常规波动；同卷 rename 不产生新增占用。

## 保护面核验

- 目标根 `models/llm/Basalt-pack/`（现役 glimmer）完好未动。
- 源根残余仅 `Basalt-pack/` 与 `Qwen3.8-Flash-Next/`（第二批）两目录，均未触动。
- 目标根现存 5 目录：`Basalt-pack/` + 本批 4 目录。

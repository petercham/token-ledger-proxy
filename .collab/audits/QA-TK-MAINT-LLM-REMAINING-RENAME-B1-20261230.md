LLM-RENAME-B1-QA: PASS

# QA 独立验收：TK-MAINT-LLM-REMAINING-RENAME-B1-20261230（LLM 剩余权重同盘 rename 第一批）

- 验收席：QA 沈得严（llm-rename-b1-qa）
- 验收方式：只读独立现读，不采信施工席数字；未改任何文件、未重启/杀任何进程。
- 基线：`.collab/audits/LLM-REMAINING-MIGRATION-INVENTORY-20261230.md`（盘点 2026-12-30 21:21:57）；回执：`.collab/returns/TK-MAINT-LLM-REMAINING-RENAME-B1-20261230.md`；搬前盘点：`.scratch/LLM-RENAME-B1-before.txt`。
- 结论：五项验收全部合格。

## 验收项（分段追加）

### 1. 目标目录对等 — 合格（独立现读 os.walk 文件数/总字节）
| 目录 | 基线 | QA 实读 | 判定 |
|---|---|---|---|
| `models/llm/Muse-Glimmer-1.5-30B-NVFP4-assistant/` | 19 / 1,870,273,323 B | 19 / 1,870,273,323 B | 对等 |
| `models/llm/Qwen3.6-27B-GGUF/` | 1 / 16,817,244,384 B | 1 / 16,817,244,384 B | 对等 |
| `models/llm/Qwen3.6-27B-MTP-GGUF/` | 1 / 17,106,773,120 B | 1 / 17,106,773,120 B | 对等 |
| `models/llm/Muse-Glimmer-1.5-30B-NVFP4/` | 53 / 34,859,717,784 B | 53 / 34,859,717,784 B | 对等 |
| `…/Muse-Glimmer-1.5-30B-NVFP4/.cache/huggingface/` | 35 / 17,429,569,421 B | 35 / 17,429,569,421 B | 对等 |

### 2. 源目录 GONE — 合格
- 4 个源目录（assistant / Qwen3.6-27B-GGUF / Qwen3.6-27B-MTP-GGUF / Muse-Glimmer-1.5-30B-NVFP4）`exists=False`，已全部不存在。
- 源根 `C:/Work/LLM/models/` 残余仅 `Basalt-pack/` 与 `Qwen3.8-Flash-Next/` 两目录，与任务单预期一致。
- 目标根 `models/llm/` 现存 5 目录：Basalt-pack + 本批 4 目录。

### 3. 保护面未动 — 合格
- 目标 `models/llm/Basalt-pack/`：2 文件，合 36,744,685,438 B；逐件 DFlash 19,307,681,444 B（2026-12-23 02:40）与非 DFlash 17,437,003,994 B（2026-12-23 02:00），与基线 §二一致、mtime 无新痕迹。
- 源 `C:/Work/LLM/models/Basalt-pack/` 仍在：4 文件 158,770,737,264 B，与基线 §二一致。
- 源 `C:/Work/LLM/models/Qwen3.8-Flash-Next/` 仍在：10 文件 85,349,095,718 B，与基线 §二一致。

### 4. 零改配置 — 合格（附晚间时间戳定性）
- `git -C C:/Work/Projects/token-ledger-proxy status --short`：仅未提交新文件（`??`），跟踪文件零 `M`/`MM` 等改动（`NO_MODIFIED_TRACKED`）。
- 仓内 `config.json` mtime = 2026-12-30 13:23:34（白天），晚间施工期（盘点 21:21 起）无新痕迹，未改动。
- `C:/Work/LLM/Basalt/launch/` 晚间（≥18:00）mtime 仅 3 件，均非本批改动：
  - `glimmer-1.5-30b-0.10.0.json`（20:15:20）与 `glimmer-1.5-30b-0.10.0-nodrafter.json`（20:15:21）：行 5 模型仍指向 `models/llm/Basalt-pack/` 新位（与基线 §3.3/§3.4 一致），属此前 GLIMMER-HOIST 票（20:14 目标 Basalt-pack 目录 mtime 佐证）改指痕迹，非本批 4 目录。
  - `glimmer-1.5-30b-0.10.0.totals.json`（23:16:36）：运行态统计累计件（since/requests/prompt 等计数），引擎运行中自动写，非配置改动。
- `C:/Work/LLM/Strata/` 晚间仅 `usage/service-guard.log`（19:57:22）有新写：守护进程日志（SPAWN/CLAIM comfy 子进程），运行态日志，非配置。
- grep 本批 4 目录名于 `Basalt/launch/` 与 `Strata/`：无配置命中（仅 2 件历史 memory/报告文档提及）。

### 5. 服务在岗 — 合格（只探活，未重启/未杀进程）
- `curl http://127.0.0.1:8787/v1/models` → **200**
- `curl http://127.0.0.1:8080/` → **401**（有响应，鉴权在岗，符合验收口径）
- `1101 /api/system_stats` → **200**；`2001 /api/system_stats` → **200**；`3001 /api/system_stats` → **200**

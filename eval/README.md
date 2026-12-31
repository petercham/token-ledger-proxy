# eval — 本地标准化测评资产（仓级收口说明）

`eval/` 为正式资产入链（TK-STRUCT-CONSOLIDATE-G2G4G5G6-20261231-1，G-2）。本文件为仓级收口说明；维度表、口径详表与诚实标注见 `flux-bench/README.md`，本文件不重复其全文。

## 测评目的

flux2 / flux3 的本地标准化测评：对照 GenEval / T2I-CompBench / DrawBench 式维度本地实测，不依赖官方 Elo。直投 ComfyUI 1101（DiT-only 宿主），纯文生图，不走分段拆分——测的是权重本身的生成能力。

## flux-bench 结构

| 路径 | 内容 |
|---|---|
| `flux-bench/run_bench.py` | 生成阶段：提交 → 轮询 → 下载 → 记录时延/显存峰值 → 写 `manifest.jsonl` |
| `flux-bench/score.py` | 评分阶段：VLM 裁判（8787）逐断言评分；文本渲染走 RapidOCR（无则降级 VLM 读图并标注） |
| `flux-bench/templates.py` | `BUILDERS` 模板注册表（flux2 6 步 / flux3 16 步，seed 42，1024×1024） |
| `flux-bench/prompts/prompts.json` | 提示词集 |
| `flux-bench/runs/` | 运行目录：`full-20261223`（flux2/flux3 全量）、`smoke-flux2`、`smoke-flux3`；含 `manifest.jsonl` / `scores.jsonl` / 生成图与两枚 `.log` 结果证据 |
| `flux-bench/README.md` | 维度表、用法与诚实口径详表 |
| `flux-bench/RESULTS-20261223.md` | 2026-12-23 结果 |

## 复现命令

前置：1101 宿主在岗、8787 VLM 裁判在岗（`muse-glimmer-1.5-30b`）；`PY` 为 ComfyUI venv python。

```bash
$PY eval/flux-bench/run_bench.py --models flux2,flux3 --limit 12 --seed 42
$PY eval/flux-bench/score.py --run eval/flux-bench/runs/<run_id>
```

## 结果口径

- seed 42 全部 prompt，1024×1024，flux2 6 步 / flux3 16 步（各自模板默认）。
- VLM 裁判为本地 30B 多模态模型，非人工标注；断言式评分为主、质量分仅参考。
- flux3 不接 prompt upsampler，测的是当前实装口径，与官方含 upsampler 评测不可直接比较。
- 文本渲染走 RapidOCR，无则降级 VLM 读图并标注。
- 入链口径：56 件（59 盘点件减 3 枚 `__pycache__/*.pyc`，被忽略不入链）；两枚 `runs/*.log` 结果证据经 `.gitignore` 例外行 `!eval/flux-bench/runs/*.log` 入链。

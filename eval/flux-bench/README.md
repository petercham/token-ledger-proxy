# flux-bench — flux2 / flux3 本地标准化测评工具

对照 GenEval / T2I-CompBench / DrawBench 式标准化维度的**本地实测**，不依赖官方 Elo。
直投 ComfyUI 1101（DiT-only 宿主，4090），纯文生图，不走分段拆分——测的是权重本身的生成能力。

## 维度（与标准化基准对齐）

| 维度 | 对齐基准 | 判定方式 |
|---|---|---|
| 属性绑定 | GenEval / T2I-CompBench (color) | VLM 裁判逐断言 yes/no |
| 计数 | GenEval (count) | VLM 裁判逐断言 |
| 空间关系 | GenEval (position) | VLM 裁判逐断言 |
| 颜色 | GenEval (color) | VLM 裁判逐断言 |
| 复杂组合 | T2I-CompBench (complex) | VLM 裁判逐断言 |
| 文本渲染 | DrawBench (text) | OCR（RapidOCR）精确匹配率 |
| 质量/真实感 | 人类偏好近似 | VLM 裁判 1-10 打分（仅参考） |
| 速度/显存 | — | /prompt→完成墙钟 + nvidia-smi 采样峰值 |

## 用法

```bash
PY=C:/Work/ComfyUI-cu130/venv_cu130_sm89/Scripts/python.exe
$PY eval/flux-bench/run_bench.py --models flux2,flux3 --limit 12 --seed 42
$PY eval/flux-bench/score.py --run eval/flux-bench/runs/<run_id>
```

- `run_bench.py`：生成阶段。提交 → 轮询 → 下载 → 记录时延/显存峰值 → 写 manifest.jsonl。
- `score.py`：评分阶段。VLM 裁判走 8787（muse-glimmer-1.5-30b，image+text）；文本渲染走 RapidOCR（无则降级为 VLM 读图，报告标注）。

## 关键口径（诚实标注）

- flux3 模板不接 prompt upsampler（本地实装现状），测的是**当前实装口径**，与官方含 upsampler 的评测不可直接比较。
- 固定 seed 42 全部 prompt，1024×1024，flux2 6 步 / flux3 16 步（各自模板默认）。
- VLM 裁判为本地 30B 多模态模型，非人工标注；断言式评分比开放打分更可靠，质量分仅作参考。

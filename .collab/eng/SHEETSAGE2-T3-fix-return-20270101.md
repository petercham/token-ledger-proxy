# SHEETSAGE2-T3-fix 回流件：yue2-cover bindings 与 params 重复声明修复

- 席位：工程师席（sheetsage-t3）
- 日期：2027-01-01
- 缺陷来源：QA 复核（`Registry._build` 抛 `declared in both bindings and params`，`gateway/registry.py:467`）
- 回流四型：**完成**
- 写域实际：仅 `models.local.yaml` 的 `yue2-cover` 档（gitignored 工作树件）。未提交、未 push；未改其它任何文件。

## 1. 改前/改后 bindings 对照

改前（T3 原版）：

```yaml
    bindings:
      prompt: 25.inputs.style
      lyrics: 25.inputs.lyrics
      seed: 34.inputs.seed
      filename_prefix: 10.inputs.filename_prefix
```

改后（仅保留 `filename_prefix`，删 `prompt`/`lyrics`/`seed` 三条）：

```yaml
    bindings:
      filename_prefix: 10.inputs.filename_prefix
```

## 2. params 未动声明

`params` 五项及其 bind 一字未动，逐项读数（`yaml.safe_load` 实证）：

| param | default | bind |
|---|---|---|
| prompt | （无） | `25.inputs.style` |
| lyrics | `''` | `25.inputs.lyrics` |
| max_duration | `360` | `25.inputs.max_duration` |
| seed | `0` | `34.inputs.seed` |
| mode | `melody` | `41.inputs.mode` |

`capabilities`、`references`（audios `['45']`、slots nodes `['41']` clear `[]`）、`output_node: '10'`、`timeout: 3600`、`workflow`、`mode: music`、`description` 亦未动。

## 3. 自验结果

1. **yaml.safe_load**：`models.local.yaml` 解析通过；`yue2-cover.bindings` 读数为单条 `{'filename_prefix': '10.inputs.filename_prefix'}`；`params` 键集仍为 `{prompt, lyrics, max_duration, seed, mode}` 且 bind/default 与上表一致。✅
2. **全量 `_build` 复跑**：内存 `Registry().load(models.yaml, workflows/, "", workflows.local/)`（含 `_merge_local_models` 合并 `models.local.yaml`）——被 QA 报告的既存堵点挡住，与本修复无关：

   ```
   RuntimeError: model `utility-seedvr2-upscale-video`: workflow file not found: .../workflows/video_seedvr2_upscale.json
   ```

   按派单要求如实记录，未顺手修该处（及 `flux3-klein` 同名遮蔽），属跟进票。✅（堵点在册，非本票射程）
3. **yue2-cover 单独 `_build`**：`Registry()._build({"models": {"yue2-cover": <现读条目>}}, ...)` 通过；合并后 bindings 读数为 `filename_prefix + prompt/lyrics/max_duration/seed/mode` 六条——params 的 bind 已自动并入 bindings（`registry.py:464-469` 机制），重复声明报错消除。✅
4. **A/B 对照**：内存重构修复前 bindings（四条）在相同 `_build` 下复现原报错——

   ```
   RuntimeError: model `yue2-cover`: param `prompt` declared in both `bindings` and `params`
   ```

   证实缺陷与修复均落在其位。✅
5. **git 状态**：`git status --short` 仍仅 ` M weights.yaml`（T2）+ 3 个既存 `.bak`；`git diff --name-only` 仅 `weights.yaml`；`models.local.yaml` 为 gitignored 工作树件，不进 status。✅

## 4. 备注

- 本票未引用 claim-commitment-governance claim-register 实例件内主张，投递前对账登记此例外随件。

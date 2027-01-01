# SHEETSAGE2-BLOCKERS-return-20270101：两处全量 `_build` 堵点诊断与修复

- 席位：工程席（sheetsage-blockers）
- 日期：2027-01-01
- 依据：`.collab/audits/SHEETSAGE2-QA-20270101.md` 必补项 2、`.collab/audits/SHEETSAGE2-reverify-20270101.md` 复核 2（跟进 #584 / #585）
- 写域：仅 RoundAbout 仓 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/` 的 `models.local.yaml` 与 `workflows.local/`（gitignored 工作树件）。未提交、未 push；未触及任何跟踪文件（根因修复不需触及跟踪文件）。

## 堵点一（#584）utility-seedvr2-upscale-video 寻址不命中

### 根因诊断（实读证据）

- 条目位置：上游跟踪文件 `models.yaml:105-106`，`utility-seedvr2-upscale-video` → `workflow: video_seedvr2_upscale.json`；`bindings` 为 `multiplier: 3.inputs.scale_by`、`color_correction: 11.inputs.color_correction_method`、`seed: 9.inputs.seed`、`filename_prefix: 13.inputs.filename_prefix`，`references.videos: ['1']`，`output_node: '13'`。`models.local.yaml` 无此条目（grep `seedvr2` 零命中）。
- 寻址规则：`gateway/registry.py:97-114` `resolve_workflow_path`——绝对路径原样返回；相对名先查 `local_dir / wf_name`（`workflows.local/`），命中即用；未命中回落 `workflows_dir / wf_name`（`workflows/`）。**只做两层扁平查找，不支持子目录**（`candidate = local_dir / wf_name`，`wf_name` 不含目录段时只能命中两层根）。
- 现场：`workflows.local/` 根与 `workflows/` 均无 `video_seedvr2_upscale.json`；文件仅在 `workflows.local/_preserve-20270101/video_seedvr2_upscale.json`（1669 B，sha256 `d142653dce338eda84473d63cfb74193510c1a814f9274a7e42aee35d1327968`，mtime 2026-12-09）。其节点集 `1=LoadVideo / 3=ImageScaleBy / 9=KSampler / 11=SeedVR2PostProcessing / 13=SaveVideo` 与条目 bindings/references 逐一相符，确为该条目的工作流原件。
- `_preserve-20270101/` 5 件去向实读：`video_minimax_h3_edit_teacache.json`、`video_minimax_h3_int8.json`、`video_minimax_h3_veda.json` 与 `workflows.local/` 根同名件 sha256 逐一相同（`4bfc9653…` / `5475cf54…` / `5bee2d89…`），根目录已有同内容活件；`audio_minimax_music_3.json` 保全件 33185 B（`acb8ed64…`）与根目录活件 2346 B（`59326cb6…`）不同，根目录为较新瘦身版。唯 `video_seedvr2_upscale.json` 无根目录/模板层活件——故仅此一档在全量 `_build` 首堵。
- 基线复现：`Registry().load(models.yaml, workflows, "", workflows.local)` 抛 `RuntimeError: model 'utility-seedvr2-upscale-video': workflow file not found: .../workflows/video_seedvr2_upscale.json`（py-base-cu130）。

### 修复动作与改前/改后对照

- 动作：`mv workflows.local/_preserve-20270101/video_seedvr2_upscale.json → workflows.local/video_seedvr2_upscale.json`（纯回移，与移入前落位一致；内容未改，sha256 前后均为 `d142653d…`）。其余 4 件保全件未动（根目录已有活件或更新版）。
- 改后：`resolve_workflow_path` 命中 `workflows.local/video_seedvr2_upscale.json`（`wf_source=local`），条目 bindings 解析为 `3.inputs.scale_by / 11.inputs.color_correction_method / 9.inputs.seed / 13.inputs.filename_prefix`。

## 堵点二（#585）flux3-klein 同名 local 遮蔽

### 根因诊断（实读证据）

- 上游条目：`models.yaml:242-282` `flux3-klein-image-edit` → `workflow: image_flux3_klein_image_edit.json`；`bindings` 用数字节点 id（`9` 输出、`4`/`58` 文本、`7` KSampler），`references.images: ['54','55','56','57']`、`aggregator: '17'`，`defaults` steps 50 / cfg 1。模板层 `workflows/image_flux3_klein_image_edit.json`（2533 B）节点 id 恰为 `2,3,4,7,8,9,17,54-59`，与上游条目相符。
- 本地条目：`models.local.yaml:1627` 主名 **`flux3-klein`**（非 `flux3-klein-image-edit`）→ 同名 `workflow: image_flux3_klein_image_edit.json`；`bindings` 用字符串节点 id（`94` 输出、`76` 首图、`POS`/`NEG` 文本、`KS` KSampler），`references.images: ['76','IMG2','IMG3','IMG4']`、`aggregator: RML`，`output_node: '94'`，`defaults` steps 16。本地文件 `workflows.local/image_flux3_klein_image_edit.json`（3216 B，sha256 `560a9a84…`，mtime 2026-12-01）节点 id 恰为 `76,94,KS,POS,NEG,RML,IMG2…`，与本地条目相符。**两文件是两套不同管线（本地 int8 convrot 版 vs 上游模板版），并非同一文件的旧版残留。**
- 遮蔽机制：`resolve_workflow_path` local 优先 → 上游条目在 `_build` 中先读到本地字符串 id 文件，数字 id bindings 全部落空，`_validate_bindings` 抛 `binding path(s) not found in image_flux3_klein_image_edit.json`（复验报告口径 3 亦证）。
- 叠加别名撞名：本地 `flux3-klein` 条目的 `aliases` 原含 `flux3-klein-image-edit` 与 `image_flux3_klein_image_edit`（与上游主名/别名同名）。`registry.py:551-552` `_build` 注册别名时无唯一性校验、后写覆盖；合并顺序为上游条目先建、本地条目后追加（`_merge_local_models` `registry.py:618-659`），故即使工作流文件分开，本地别名仍会把 `flux3-klein-image-edit` 主名键覆盖为本地 spec，上游档不可达。
- 裁定：本地条目有独有价值（int8 convrot、steps 16、字符串 id 管线、2026-12-01 既存），按“保留并消除冲突”处置，不移入 `_preserve`、不删除任何文件。

### 修复动作与改前/改后对照

1. 工作流改名：`mv workflows.local/image_flux3_klein_image_edit.json → workflows.local/image_flux3_klein_image_edit_int8.json`（内容未改，sha256 前后均为 `560a9a84…`），与上游同名文件解耦。
2. `models.local.yaml` 本地 `flux3-klein` 条目：`workflow` 改为 `image_flux3_klein_image_edit_int8.json`；`aliases` 摘除 `flux3-klein-image-edit` 与 `image_flux3_klein_image_edit` 两条撞名别名，仅保留 `flux3`（主名 `flux3-klein` 不变）。改动附注释登记。`models.local.yaml` 经 `yaml.safe_load` 解析通过，条目 32 个。

## 修复后全量 `_build` 复跑结果

- 命令：`Registry().load(models.yaml, workflows, "", workflows.local)`（py-base-cu130，静态加载，不启网关、不跑 GPU）。
- 结果：**LOAD OK**，`order`（主名）46 个，`_models` 含别名共 **137 档（≥132）**，无报错。唯一日志为既存 `ace_step_1_m2m_editing: unknown binding key 'audio' (ignored)` 警告（非本次引入，非失败）。
- 关键档核验：
  - `utility-seedvr2-upscale-video` → `workflows.local/video_seedvr2_upscale.json`（local），bindings 四条与条目相符。
  - `flux3-klein-image-edit` → `workflows/image_flux3_klein_image_edit.json`（template），bindings `9/4/58/7`、refs `17/54-57`、defaults steps 50 / cfg 1。
  - `flux3-klein` → `workflows.local/image_flux3_klein_image_edit_int8.json`（local），bindings `94/76/POS/NEG/KS`、refs `RML/76/IMG2-4`、defaults steps 16；别名 `flux3` 同指本地 spec。
  - `flux3-klein-t2i` → 模板层正常；`yue2-cover` → `mode=music`、`is_music=True`、defaults `mode=melody`（T3-fix 未受影响）。
- 残留观察（非堵点，不影响全量加载）：上游 `flux3-klein-t2i` 的别名 `flux3-klein`（`models.yaml:238`）与本地主名 `flux3-klein` 仍按 `_build` 后写覆盖落到本地 int8 spec；`flux3-klein-t2i` 主名与 `flux3-t2i` 别名可正常解析。消除该残留需改跟踪文件 `models.yaml` 或改本地主名，均超出本票写域/既有调用面，未动，留主理人裁定。

## RoundAbout git 状态现读（修复后）

```
 M weights.yaml
?? models.local.yaml.bak-BREGSYNC-1217
?? models.local.yaml.bak-TK-PORT-1
?? models.yaml.bak-TK-WS-1
```

`git diff --name-only` 仅 `weights.yaml`；HEAD 仍 `0560e00`。`models.local.yaml` 与 `workflows.local/` 为 gitignored 工作树件（`git check-ignore` 命中 `.gitignore:23/26`），改动不入 git 状态面；`models.yaml`、`workflows/`、`nodes.py`、`weights.yaml`（除既存 +5 行 sheetsage 外）零新增改动。未提交、未 push。

投递前对账：本件未引用 claim-commitment-governance claim-register 实例件内主张，登记此例外随件。

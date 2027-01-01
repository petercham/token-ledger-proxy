# SHEETSAGE2-final-QA-20270101：堵点修复与全量加载最终验收

- 席位：QA 席（sheetsage-qa）
- 日期：2027-01-01
- 被验：`.collab/eng/SHEETSAGE2-BLOCKERS-return-20270101.md`（跟进 #584 / #585）；前序：`.collab/audits/SHEETSAGE2-QA-20270101.md`、`.collab/audits/SHEETSAGE2-reverify-20270101.md`
- 方法：只读独立复跑 `Registry().load`（py-base-cu130）与现读/哈希核对，未改任何文件（本报告除外），未启网关、未跑 GPU。

## 结论

**全链验收 PASS，可入仓。** 全量 `Registry().load` 无报错通过；#584、#585 修复落位与回执一致；回归面干净。本仓可提交件为 `plugins/comfy_split/mmd_weights.yaml`（+1 行）与 `.collab/` 文档；RoundAbout 侧全部为工作树件（`weights.yaml`）与 gitignored 本地件（`models.local.yaml`、`workflows.local/`），不提交、不推送。

## 1. 全量加载

独立复跑 `Registry().load(models.yaml, workflows, "", workflows.local)`：

- **LOAD OK**，无报错；主名 `order` **46** 个，`_models` 含别名共 **137** 档（≥132）。
- `yue2-cover` 在册：`mode=music`、`is_music=True`、capabilities `['audio-to-music','text-to-music']`、output `'10'`、命中 `workflows.local/audio_yue2_music_cover.json`；源 YAML `bindings` 仅 `filename_prefix: 10.inputs.filename_prefix`，params 五项完好（prompt `25.inputs.style`、lyrics `25.inputs.lyrics`、max_duration 360、`25.inputs.max_duration`、seed 0、`34.inputs.seed`、mode `melody`/`41.inputs.mode`）；合并后 bindings 六条、defaults 含 `mode: melody`。T3-fix 未受影响。
- 唯一日志为既存 `ace_step_1_m2m_editing: unknown binding key 'audio' (ignored)` 警告（非本次引入）。

## 2. #584：`utility-seedvr2-upscale-video` 寻址

- `workflows.local/video_seedvr2_upscale.json` 现位于 `workflows.local/` 根，sha256 `d142653dce338eda84473d63cfb74193510c1a814f9274a7e42aee35d1327968`，与回执一致；`_preserve-20270101/` 下原文件已不存在（纯回移）。
- 节点集实读：`1=LoadVideo`、`3=ImageScaleBy`、`9=KSampler`、`11=SeedVR2PostProcessing`、`13=SaveVideo` 等，与条目 bindings/references 相符。
- `resolve('utility-seedvr2-upscale-video')` 命中 `workflows.local/video_seedvr2_upscale.json`（local 层），output `'13'`，bindings `3.inputs.scale_by` / `11.inputs.color_correction_method` / `9.inputs.seed` / `13.inputs.filename_prefix`，refs `videos: ['1']`，defaults `multiplier: 2.0` / `color_correction: none`。**PASS**。

## 3. #585：flux3-klein 同名 local 遮蔽

- 本地工作流已改名 `workflows.local/image_flux3_klein_image_edit_int8.json`，sha256 `560a9a84368eabf048327372ef5ece3753ed5c559f3643c8665fa55902300e5a`，与回执一致（内容未改）；旧名 `workflows.local/image_flux3_klein_image_edit.json` 已不存在。节点 id 实读为字符串集（`76`/`94`/`KS`/`POS`/`NEG`/`RML`/`IMG2`…），与本地条目相符。
- `models.local.yaml` 的 `flux3-klein` 条目：`workflow: image_flux3_klein_image_edit_int8.json`、`output_node: '94'`、defaults `steps: 16`、bindings 数字/字符串 id 混用（`94`/`76`/`POS`/`NEG`/`KS`）相符；撞名别名 `flux3-klein-image-edit` 与 `image_flux3_klein_image_edit` 已摘除，`aliases` 仅剩 `['flux3']`，主名 `flux3-klein` 保留。
- `resolve('flux3-klein-image-edit')` 命中模板层 `workflows/image_flux3_klein_image_edit.json`（上游条目），output `'9'`、bindings `9/4/58/7`、refs `aggregator: '17'` / images `['54','55','56','57']`、defaults `steps: 50` / `cfg: 1`。**PASS**。
- `resolve('flux3-klein')` 与 `resolve('flux3')` 均指向本地 int8 spec（`image_flux3_klein_image_edit_int8.json`，output `'94'`，steps 16）。

## 4. 回归

- RoundAbout `git status --short` 仅 ` M weights.yaml` + 3 个未跟踪 `.bak-*`；HEAD 仍 `0560e00`；`models.yaml`、`workflows/`、`nodes.py`、`README.md`、`gateway/weights.py` diff 均为 0 行。
- 本仓 `git status` 仅 ` M plugins/comfy_split/mmd_weights.yaml`（+1 行）+ `.collab/` 未跟踪件。
- `yue2-3b` 未改：合并后解析与修复前一致（`capabilities: [text-to-music]`、workflow `audio_yue2_text2music.json`、output `'10'`；`mode: audio` 为既有本地合并覆盖，非本次引入）。
- 全部改动文件 grep `ref_capability|max_slots` 零命中（exit 1）。
- 权重再核：`models/audio_encoders/sheetsage2_bf16.safetensors` **1,386,868,122** 字节，SHA-256 `5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`，无 `.part` 残留。

## 5. 残留观察（非阻断，不判 FAIL）

上游 `flux3-klein-t2i` 的别名 `flux3-klein`（`models.yaml:238`，别名集 `['flux3-klein', 'flux3-t2i', 'image_flux3_klein_t2i']`）与本地主名 `flux3-klein` 仍按 `_build` 后写覆盖落到本地 int8 spec：`resolve('flux3-klein')` 返回本地 int8 档而非上游 t2i 档。主名 `flux3-klein-t2i` 与别名 `flux3-t2i` 均可正常解析到模板层 `workflows/image_flux3_klein_t2i.json`（output `'9'`、steps 50），无加载失败。消除该残留需改跟踪文件 `models.yaml` 或改本地主名，超出本票写域，登记由主理人裁定，不判 FAIL。

投递前对账：本件未引用 claim-commitment-governance claim-register 实例件内主张，登记此例外随件。

# SHEETSAGE2-reverify-20270101：T3-fix 判据 7 复验

- 席位：QA 席（sheetsage-qa）
- 日期：2027-01-01
- 被验：`.collab/eng/SHEETSAGE2-T3-fix-return-20270101.md`；原验收：`.collab/audits/SHEETSAGE2-QA-20270101.md`（判据 7 FAIL）
- 方法：只读现读 + 独立复跑 `Registry._build`（py-base-cu130），未改任何文件（本报告除外），未启网关、未跑 GPU。

## 结论

**判据 7 PASS。** T3-fix 修复精确命中：`bindings` 仅剩 `filename_prefix` 一条，params 五项未动，`yue2-cover` 单档 `_build` 建出、重复声明报错消除。T1/T2/T3 全链判据 1–11 全 PASS（两处既存全量 `_build` 堵点除外，单列跟进 #584/#585，非 T3 缺陷复发）。

## 复核 1：判据 7

现读 `models.local.yaml` 的 `yue2-cover`（`yaml.safe_load`）：

- `bindings: {'filename_prefix': '10.inputs.filename_prefix'}` —— 仅一条，`prompt`/`lyrics`/`seed` 已删。
- `params` 五项及 bind/default 与修复前一致：prompt（无 default，`25.inputs.style`）、lyrics（`''`，`25.inputs.lyrics`）、max_duration（360，`25.inputs.max_duration`）、seed（0，`34.inputs.seed`）、mode（`melody`、choices `['melody', 'full']`，`41.inputs.mode`）。
- params ∩ bindings = 空集；`mode: music`、capabilities 双项、references `audios: ['45']` / slots nodes `['41']`、output_node `'10'`、timeout 3600、workflow、route/aliases 缺位均未动。文件 61,215 → 61,127 字节（删 3 行），与修复面吻合。

独立复跑 `_build`（五口径）：

| # | 口径 | 结果 |
|---|---|---|
| 1 | 单档 `yue2-cover`（现读条目） | **PASS**：`mode=music`、`is_music=True`、capabilities `['audio-to-music','text-to-music']`、output `'10'`、命中 `workflows.local/audio_yue2_music_cover.json`；合并后 bindings 六条（filename_prefix + params 五项 bind 自动并入）、defaults 含 `mode: melody`、`lyrics: ''`、`max_duration: 360`、`seed: 0`；refs 规范化为 `audios: ['45']`、slots nodes `['41']` |
| 2 | 全量 `Registry().load(...)` | FAIL（预期）：首堵 `utility-seedvr2-upscale-video: workflow file not found: .../workflows/video_seedvr2_upscale.json` |
| 3 | 内存剔除 seedvr2 一档 | FAIL（预期）：次堵 `flux3-klein-image-edit: binding path(s) not found in image_flux3_klein_image_edit.json`（local 同名遮蔽） |
| 4 | 内存剔除两堵点 | **PASS**：建出 132 档，`yue2-cover` 正确 |
| 5 | A/B：内存重构修复前四条 bindings | FAIL（预期）：复现 `param 'prompt' declared in both 'bindings' and 'params'` |

第 1、4、5 口径共同证明：重复声明报错已消除且仅由本次修复消除；第 2、3 口径证明全量失败点已前移到既存堵点，与修复无关。

## 复核 2：两处既存堵点未被触动

- `utility-seedvr2-upscale-video`：`models.yaml:106` 仍 `workflow: video_seedvr2_upscale.json`；文件仍仅在 `workflows.local/_preserve-20270101/`，`workflows.local/` 根与 `workflows/` 均无此文件。未动，归因跟进票 **#584**。
- `flux3-klein` 同名遮蔽：`workflows.local/image_flux3_klein_image_edit.json` mtime 仍为 2026-12-01 16:51（修复前既存），未动；上游 `a538aaa` 的 `flux3-klein-image-edit` 条目与遮蔽冲突依旧。归因跟进票 **#585**。
- 两堵点均未被本次修复触动、亦非 T3 缺陷复发；在两堵清前全量 `load` 不通过，网关不得重启加载（与原 QA 报告口径一致）。

## 复核 3：回归抽查

- RoundAbout `git status --short` 仍仅 ` M weights.yaml` + 3 个未跟踪 `.bak-*`；`git diff --name-only` 仅 `weights.yaml`；HEAD 仍 `0560e00`。
- `models.yaml`、`workflows/`、`nodes.py`、`README.md` diff 均为 0 行；本仓 `git diff --name-only` 仅 `plugins/comfy_split/mmd_weights.yaml`。
- 本地 `yue2-3b` 现读与修复前一致（workflow/capabilities/aliases/timeout/params/bindings 键集无变化）。
- 全部改动文件 grep `ref_capability|max_slots` 零命中（exit 1）。

## 全链判据汇总

判据 1–11：**全 PASS**（判据 7 由本复验翻为 PASS；判据 5 的 `test_weights_index.py` 8 失败仍按原报告归因 README 非写域，不影响判据 5 的 PASS 口径）。两处全量 `_build` 堵点单列跟进 #584/#585，不计入本链判据；网关重启加载须待两堵清后另行验证。

投递前对账：本件未引用 claim-commitment-governance claim-register 实例件内主张，登记此例外随件。

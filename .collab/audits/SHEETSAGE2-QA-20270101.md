# SHEETSAGE2-QA-20270101：YuE2 cover 补齐独立验收

- 席位：QA 席（sheetsage-qa）
- 日期：2027-01-01
- 验收基准：`.collab/architect/SHEETSAGE2-ALIGN-20270101.md` §6 十一条判据
- 被验回执：`.collab/eng/SHEETSAGE2-T1-return-20270101.md`、T2、T3；摸底：`SHEETSAGE2-INVEST-20270101.md`
- 方法：全部现读/重算（git、stat、sha256sum、yaml.safe_load、JSON 解析、comfy-core 类定义实读、registry `_build` 静态干跑），不采信工程席自验结论。只读，未改任何文件（本报告除外），未下载、未跑 GPU、未启网关。

## 结论

**不可入仓 / 不可部署验收（T3 必补 1 项后复验）。** T1（拉取/保全）与 T2（下载/登记）全部判据通过；T3 的工作流摊平与新档字段值正确，但 `yue2-cover` 的 `params` 与 `bindings` 对 `prompt`/`lyrics`/`seed` 重复声明，注册表 `_build` 直接拒绝该档（`RuntimeError: param 'prompt' declared in both 'bindings' and 'params'`），网关加载后该档不可用。本仓唯一可提交件 `mmd_weights.yaml` 本身干净，可单独入仓；RoundAbout 工作树件（`weights.yaml`）与 gitignored 本地件（`models.local.yaml`、`workflows.local/`）须待必补 1 修复并复验 `_build` 后再验收。

另有两处与 T3 无关的全量 `_build` 堵点（T1 拉取落差 + 既有本地遮蔽），详见 §必补项 2，须另开跟进票，不在本票返工面内。

## §6 判据逐条

| # | 判据 | 结论 | 现读证据 |
|---|---|---|---|
| 1 | 拉取状态 | **PASS** | RoundAbout `git log -1` = `0560e001b63e103ede42dd5bbefccad61fcf2152`（上游 `a538aaa` + 1 保全重放提交）；`git status --short` 仅 ` M weights.yaml` + 3 个未跟踪 `.bak-*`。 |
| 2 | 保全改动未丢 | **PASS** | 分支 `preserve/prepull-20270101` = `dc5159e`（`models.yaml +23`、`nodes.py +36`，`git show --stat` 实测 59 增行）；HEAD `bcc79aa..HEAD --numstat`：`models.yaml 102`（上游 79 + 保全 23）、`nodes.py 36`，保全已重放。`workflows.local/_preserve-20270101/` 5 件在位，sha256 逐一与 T1 回执表吻合（`acb8ed64…`、`4bfc9653…`、`5475cf54…`、`5bee2d89…`、`d142653d…`）。 |
| 3 | 未推上游 | **PASS** | `git ls-remote b main/HEAD` = `a538aaa39902a3e916d7df7bb6ee2628b572a305`；`git ls-remote origin main/HEAD` = `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`。保全分支与重放提交未出现在任一远端。 |
| 4 | 权重真伪 | **PASS** | `models/audio_encoders/sheetsage2_bf16.safetensors`：`1386868122` 字节，SHA-256 `5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`，与 LFS oid 恰等；目录无 `.part` 残留（仅占位 `put_audio_encoders_here`）。 |
| 5 | `weights.yaml` 一致性 | **PASS**（观察项见下） | `git diff -- weights.yaml` 仅 +5 行：`file: sheetsage2_bf16.safetensors`、`dir: audio_encoders`、`repo: Comfy-Org/YuE2`、`path: audio_encoders/sheetsage2_bf16.safetensors`、`size_gb: 1.39`（十进制口径，1,386,868,122 ÷ 10⁹ = 1.387 → 1.39，非 GiB 的 1.29）。`yaml.safe_load` 通过，`files` 共 35 条，末条为 sheetsage。`tests/test_weights_index.py` 实跑：**221 passed / 8 failed**，8 失败全部可归因于 sheetsage 条目 + README 未同步（README 不在本票写域，设计 §6-5 明定为已知非阻断）：`referenced` 标记（仅 `workflows.local/` 引用，测试只扫 `workflows/*.json`）、README 表行数/文件集合、概览引用数与体积（摘除 sheetsage 后各项均回到容差内）。无其它失败。 |
| 6 | `mmd_weights.yaml` 一致性 | **PASS** | 本仓 `git diff` 仅 +1 行：`{file: "sheetsage2_bf16.safetensors", family: yue2}`，**无 `kind`**；`yaml.safe_load` 通过，`weights` 共 82 条，yue2 三条依次为两 checkpoint（带 `kind: checkpoint`）+ sheetsage（无 kind）。本仓 `git status` 仅该文件 ` M` + `.collab/` 未跟踪件。 |
| 7 | 工作流可加载 | **FAIL** | 子项分判：JSON 解析通过；无 `definitions`/子图/`_meta` 残留；节点集 `{5,8,9,10,15,18,25,34,41,43,45}`，无悬挂 link（每个 `["<id>", slot]` 均命中）；11 个 `class_type` 全部在 comfy-core 有定义（`nodes.py`：`CheckpointLoaderSimple`/`KSampler`/`ConditioningZeroOut`；`nodes_yue2.py`：`YuE2GenerateMusic`/`EmptyYuE2LatentAudio`；`nodes_audio.py`：`VAEDecodeAudio`/`SaveAudioAdvanced`/`LoadAudio`；`nodes_seed.py`：`SeedNode`；`nodes_audio_encoder.py`：`AudioEncoderLoader`/`SheetSage2AudioToABC`），且全部 input 名与类定义逐一相符；`resolve_workflow_path` 命中 `workflows.local/audio_yue2_music_cover.json`（local 优先，`registry.py:97-114`）；`_validate_references` 单独调用 **PASS**；`bindings`（4 条）+ `params.bind`（5 条）以 `registry.set_path` 逐条实测全部可达。**但** `Registry._build` 对 `yue2-cover` 抛 `RuntimeError: model 'yue2-cover': param 'prompt' declared in both 'bindings' and 'params'`（`registry.py:467`）——`prompt`/`lyrics`/`seed` 同时出现在 `params` 与 `bindings`。既有档先例（`models.yaml` 的 `yue2-3b`、`ace-step-1.5-turbo-ref` 与本地 `yue2-3b`/`minimax-music-3`）params 与 bindings 交集恒为空；params 的 bind 在 `_build` 中自动并入 bindings（`registry.py:465-470`），重复声明即拒绝。内存模拟仅把 `bindings` 收窄为 `filename_prefix` 一条后，`_build`（剔除另两处非 T3 堵点）**PASS**（建出 132 档，`yue2-cover` bindings/defaults 正确）。 |
| 8 | 新档声明 | **PASS**（字段值；结构缺陷计入判据 7） | `models.local.yaml` 的 `yue2-cover` 现读：`capabilities: [text-to-music, audio-to-music]`；`references.audios: ['45']` 长度 1 且 `'45'` = `LoadAudio`；`slots: [{nodes: ['41'], clear: []}]`（`'41'` = `SheetSage2AudioToABC`）；`output_node: '10'` = `SaveAudioAdvanced`；`timeout: 3600`；`params` 仅五项（prompt/lyrics/max_duration/seed/mode），`params.mode` 默认 `melody` 且**仅**绑 `41.inputs.mode`（`YuE2GenerateMusic.mode` 保持字面量 `"melody"`、未暴露）；无 `route`、无 `aliases`；`workflow: audio_yue2_music_cover.json`。字面量：`15.ckpt_name = yue2_3b_int8_convrot.safetensors`、`43.audio_encoder_name = sheetsage2_bf16.safetensors`、`45.audio = yue2_reference_song.flac`、`10` 输出 `audio/YuE2_cover`、flac；丢弃的 `PreviewAny`（23、44）与 `MarkdownNote`（46）无任何悬挂引用（25.abc 已透传改指 `["41", 0]`）。 |
| 9 | `yue2-3b` 未改 | **PASS**（观察项见下） | `models.yaml` 工作树零 diff；`bcc79aa..HEAD` 的 `models.yaml` diff 为纯增行（102 增 / 0 删），无 `yue2-3b` 相关行被触动，HEAD 上 `yue2-3b` 仍 `capabilities: [text-to-music]`、`workflow: audio_yue2_text2music.json`、`mode: music`。本地 `models.local.yaml` 的 `yue2-3b` 块（workflow/capabilities/aliases `yue2/yue/yue-2`/timeout 3600）与 T1 交接一致。**观察项**：本地 `yue2-3b` 的 `mode: audio` 是既有合并覆盖（`_merge_local_models` 按键浅合并，本地值覆盖上游 `mode: music`），非 T3 引入；有效态下 `yue2-3b` 走 audio 分流，系既存本地行为，不在本票处置面。 |
| 10 | 禁区未动 | **PASS** | 本仓 `git diff --stat` 仅 `plugins/comfy_split/mmd_weights.yaml`（+1 行）；RoundAbout `git diff --stat` 仅 `weights.yaml`（+5 行）。`media_profile.py`、`split_rules.py`、`plugins/comfy_split/gateway_tiers.yaml`、RoundAbout 的 `README.md`、`models.yaml`、`workflows/`、`nodes.py` 均零 diff。 |
| 11 | `ref_capability`/`max_slots` 未引入 | **PASS** | 对全部改动代码/配置/工作流文件（`weights.yaml`、`models.local.yaml`、`workflows.local/audio_yue2_music_cover.json`、`mmd_weights.yaml`、`media_profile.py`、`split_rules.py`、`gateway_tiers.yaml`）逐文件 grep 零命中（exit 1）。（`.collab/` 文档中的提及仅为讨论"不发明该字段"，非字段落地。） |

## T3 留白裁定：`mode: music` vs 本地其余音频条目 `mode: audio`

**裁定：非缺陷，`mode: music` 正确且功能必需。**

`mode` 不是展示标签，而是分流真源（`registry.py:511-513` 闭集校验 `image|video|audio|music`；`ModelSpec.is_audio/is_music` 派生属性）：

- `handlers.py:239-256` 按 `is_audio`/`is_music` 分别走 `AudioSpeechRequest`/`MusicGenerationRequest` 链路；
- `pipeline.generate_music`（`pipeline.py:1016-1018`）对 `not spec.is_music` 直接 400；`generate_audio` 同理要求 `is_audio`；
- 参考音频槽提示（`pipeline.py:1029`）只列 `is_music` 且声明 `audios` 的档；`toolinfo.py:213` 的 `reference_audio` 判定亦只对 `is_music` 生效。

本地 `models.local.yaml` 的 10 个 `mode: audio` 条目是 TTS/编辑类（`text-to-speech`、`voice-cloning`、`audio-to-audio`），与 `yue2-cover` 的作曲语义（`text-to-music`/`audio-to-music`）请求 schema 不同，不构成可比先例；上游 `models.yaml` 的 3 个 `mode: music` 条目恰为全部 `text-to-music` 档（ace-step turbo、ace-step-ref、yue2-3b）。若 `yue2-cover` 写 `mode: audio`，`/v1/audio/music` 将 400、参考音频槽提示也无法命中该档。故 T3 按设计 §5 写 `mode: music`，留白关闭。

## 必补项

1. **【T3 必补 · 阻塞】** `models.local.yaml` 的 `yue2-cover`：`bindings` 删除 `prompt`、`lyrics`、`seed` 三条（保留 `filename_prefix: 10.inputs.filename_prefix`），params 的 `bind` 由 `_build` 自动并入。修复后须以 `Registry._build` 静态复验该档建出（`mode: music`、`is_music`、capabilities 双项、output_node `'10'`、defaults 含 `mode: melody`）。此为唯一 T3 责任项，其余子项（摊平、class_type、input 名、references、output_node）已独立通过。

2. **【跟进票 · 非 T3 责任，但阻塞全量 `_build`】** 全量 `_build` 在必补 1 修复后仍有两堵（内存隔离实测）：
   - `utility-seedvr2-upscale-video`（保全提交引入的 `models.yaml` 条目）指向 `video_seedvr2_upscale.json`，该文件被 T1 移入 `workflows.local/_preserve-20270101/` 后 local 优先与模板回落均不命中 → 加载即失败。处置口径由主理人定（回移 `workflows.local/` 根或改条目），QA 不越权。
   - 上游 `a538aaa` 新增的 `flux3-klein-image-edit` 档与既有本地 `workflows.local/image_flux3_klein_image_edit.json`（2026-12-01，字符串节点 id）同名遮蔽，local 优先导致 bindings 不匹配。属上游新档与本地实例层的命名碰撞，非本任务引入。
   在两堵未清前网关不得重启加载；本任务的 T3 复验须以「剔除这两档后的 `_build`」或先清堵再做全量复验，并注明口径。

## 备注

- `tests/test_weights_index.py` 的 8 失败已如判据 5 归因（sheetsage + README），README 不在本票写域；若主理人要求全绿，须另票同步 README 表与概览数（或为 sheetsage 条目加 `referenced: false` 并复核概览体积口径——QA 仅陈述选项，不施工）。
- 本报告未引用 claim-commitment-governance claim-register 实例件内主张，投递前对账登记此例外随件。

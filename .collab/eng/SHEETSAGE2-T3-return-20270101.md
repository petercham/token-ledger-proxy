# SHEETSAGE2-T3 回流件：注册 yue2-cover 档并摊平 cover 工作流

- 席位：工程师席（sheetsage-t3）
- 日期：2027-01-01
- 依据：`.collab/architect/SHEETSAGE2-ALIGN-20270101.md` §4（摊平）/§5（新档）/§6 判据 7-9、11
- 前置：T1 裁定 PULL（RoundAbout HEAD `0560e00`，保全提交）；T2 权重双验落盘、`weights.yaml`/`mmd_weights.yaml` 已登记（工作树改动）
- 回流四型：**完成**
- 写域实际：仅 `models.local.yaml`（gitignored 工作树件）与 `workflows.local/audio_yue2_music_cover.json`（gitignored）。未提交、未 push；`models.yaml`、`workflows/`、`weights.yaml`、`nodes.py`、`yue2-3b` 零改动。

## 1. models.local.yaml 改前/改后对照

**改前**：`models.local.yaml`（`models:` 顶层键，59,355 字节）无 `yue2-cover` 条目（`grep yue2-cover` 零命中；顶层模型键清单无此项）。本地 `yue2-3b` 在 389–480 行（`mode: audio`，`capabilities: [text-to-music]`，aliases `yue2/yue/yue-2`）。

**改后**：在本地 `yue2-3b` 块之后、`minimax-music-3` 之前插入 `yue2-cover`（现 481–533 行，文件 61,215 字节）；`yue2-3b` 块一字未动（自验 §3-7 现读复核）。

新档全文：

```yaml
  yue2-cover:
    workflow: audio_yue2_music_cover.json
    description: YuE2 3B —— music cover（SheetSage2 转写参考音频旋律为 ABC + YuE2 按新 Style/Lyrics 重谱）：`prompt`(或 `style`) = 新风格描述（必填），`lyrics` = 新歌词（留空 = 纯音乐），`reference_audio` = 参考音频（单张，决定旋律）。`max_duration` 为时长上限（秒），实际时长由模型按歌词自定。权重 yue2_3b_int8_convrot（checkpoints）+ sheetsage2_bf16（audio_encoders）。产物 flac，默认 response_format=url。整曲较慢（3 分钟歌 ≈ 10+ 分钟），建议 background=pending
    mode: music
    capabilities:
    - text-to-music
    - audio-to-music
    references:
      audios:
      - '45'
      slots:
      - nodes:
        - '41'
        clear: []
    output_node: '10'
    timeout: 3600
    params:
      prompt:
        type: str
        bind: 25.inputs.style
        description: 新风格描述（必填）
      lyrics:
        type: str
        default: ''
        bind: 25.inputs.lyrics
        description: 新歌词；空串 = 纯音乐
      max_duration:
        type: float
        min: 4
        max: 900
        default: 360
        bind: 25.inputs.max_duration
        description: 时长上限（秒）；实际时长由模型按歌词自定
      seed:
        type: int
        min: 0
        max: 9007199254740991
        default: 0
        bind: 34.inputs.seed
        description: 随机种子
      mode:
        type: str
        choices:
        - melody
        - full
        default: melody
        bind: 41.inputs.mode
        description: SheetSage2 转写模式：melody=仅旋律（翻唱默认）；full=旋律+和声
    bindings:
      prompt: 25.inputs.style
      lyrics: 25.inputs.lyrics
      seed: 34.inputs.seed
      filename_prefix: 10.inputs.filename_prefix
```

设计裁定落实：`capabilities: [text-to-music, audio-to-music]`；`references.audios` 长度 1（`'45'` = LoadAudio）；`output_node: '10'`（SaveAudioAdvanced）；`params.mode` 默认 `melody` 仅绑 `41.inputs.mode`（SheetSage2AudioToABC）；不声明 `route`/`aliases`；`params` 仅五项（prompt/lyrics/max_duration/seed/mode），ckpt/audio_encoder 不做参数。字段命名/缩进以 `models.yaml` 中 `yue2-3b`（1066–1147）与 `ace-step-1.5-turbo-ref`（977–1065）实读为准；`mode: music` 按设计 §5 写法。

## 2. 摊平前后节点清单

源：`C:/Work/ComfyUI-cu130/py-base-cu130/Lib/site-packages/comfyui_workflow_templates_json/templates/audio_yue2_music_cover.json`（UI 格式 + 子图 `59dddde1…`）。子图内节点实读枚举共 **11** 枚（设计 §4.1 已预告以枚举为准，调查件称「9」不采信）。目标：`workflows.local/audio_yue2_music_cover.json`（API 格式，2 空格缩进、`class_type` 在前、无 `_meta`，与 `workflows.local/` 既有件惯例一致）。

| 源 id | class_type | 处置 | 目标 id |
|---|---|---|---|
| 10 | SaveAudioAdvanced | 原样保留（audio ← 子图输出 → `["9", 0]`；`filename_prefix: audio/YuE2_cover`、`format: flac`） | 10 |
| 33 | 子图实例 | 展开为子图内 11 节点 | — |
| 45 | LoadAudio | 原样保留（`audio: yue2_reference_song.flac`；UI 伪输入 `upload: null` 丢弃，非 schema 输入） | 45 |
| 46 | MarkdownNote | 丢弃（设计 §4.2-1） | — |
| 15 | CheckpointLoaderSimple | 原样保留（`ckpt_name: yue2_3b_int8_convrot.safetensors`） | 15 |
| 25 | YuE2GenerateMusic | 原样保留（`clip ← ["15", 1]`；`abc ← ["41", 0]`，见下；`seed ← ["34", 0]`；`mode: "melody"` 字面量不暴露；`max_duration: 360`、`temperature: 1`、`top_p: 0.95`、`top_k: 100`、`repetition_penalty: 1.2`；style/lyrics 取外层 widget 字面量） | 25 |
| 18 | ConditioningZeroOut | 原样保留（`conditioning ← ["25", 0]`） | 18 |
| 23 | PreviewAny | **丢弃**（源输入 25.seconds，无消费者） | — |
| 8 | KSampler | 原样保留（model/positive/negative/latent_image/seed 全 link；steps 32、cfg 1、dpm_2、sgm_uniform、denoise 1） | 8 |
| 5 | EmptyYuE2LatentAudio | 原样保留（`seconds ← ["25", 1]`；`batch_size: 1`） | 5 |
| 9 | VAEDecodeAudio | 原样保留（`samples ← ["8", 0]`；`vae ← ["15", 2]`） | 9 |
| 34 | SeedNode | 原样保留（`seed: 0`；UI 伪输入 `fixed: randomize` 丢弃） | 34 |
| 41 | SheetSage2AudioToABC | 原样保留（`audio_encoder ← ["43", 0]`；`audio ← ["45", 0]`；`mode: "melody"`） | 41 |
| 43 | AudioEncoderLoader | 原样保留（`audio_encoder_name: sheetsage2_bf16.safetensors`） | 43 |
| 44 | PreviewAny | **丢弃**（消费者 25.abc 改指 PreviewAny 的源输入 `["41", 0]`，按设计 §4.2-1 透传重指） | — |

id 无冲突（外层 10/45 与子图内 15/25/18/23/8/5/9/34/41/43/44 互不重叠），未触发「自 100 起重编」分支。摊平由脚本 `.scratch/SHEETSAGE2-T3/flatten_cover.py` 从源模板直读生成（link 解析 + PreviewAny 透传 + control_after_generate 伪输入丢弃），Style/Lyrics 字面量未手抄。生成后节点集断言：`{5, 8, 9, 10, 15, 18, 25, 34, 41, 43, 45}`。

**bindings 重写对照**（不复用 text2music 的 id；按 class_type + input 名从摊平后 JSON 定位，input 名均经 comfy-core 类定义实读）：

| 字段 | text2music（models.yaml yue2-3b） | cover（yue2-cover） |
|---|---|---|
| prompt | `54.inputs.value` | `25.inputs.style`（YuE2GenerateMusic） |
| lyrics | `55.inputs.value` | `25.inputs.lyrics`（YuE2GenerateMusic） |
| seed | `53.inputs.seed` | `34.inputs.seed`（SeedNode 单源） |
| filename_prefix | `10.inputs.filename_prefix` | `10.inputs.filename_prefix`（同为 SaveAudioAdvanced） |
| steps/cfg/sampler_name/scheduler | `50.inputs.*`（KSampler） | 不声明（cover 模板采样固定，params 仅五项） |
| max_duration（params） | `46.inputs.max_duration` | `25.inputs.max_duration` |
| mode（params） | `[42.inputs.mode, 46.inputs.mode]`（ABC+Music） | `41.inputs.mode`（仅 SheetSage2AudioToABC），默认 `melody` |

## 3. 自验逐项结果

1. **JSON 可解析**：`python -m json.tool` 通过；无 `definitions`/子图残留；无悬挂 link（每个 `["<id>", slot]` 的 id 均在节点集中）。✅
2. **class_type 全在 comfy-core**：11 类逐一 grep 命中定义——`CheckpointLoaderSimple`、`KSampler`、`ConditioningZeroOut`（`nodes.py`）；`YuE2GenerateMusic`、`EmptyYuE2LatentAudio`（`comfy_extras/nodes_yue2.py`）；`VAEDecodeAudio`、`LoadAudio`、`SaveAudioAdvanced`（`comfy_extras/nodes_audio.py`）；`SeedNode`（`comfy_extras/nodes_seed.py`）；`SheetSage2AudioToABC`、`AudioEncoderLoader`（`comfy_extras/nodes_audio_encoder.py`）。无第三方节点。✅ 输入名实读核对：`SheetSage2AudioToABC`（audio_encoder/audio/mode，mode 选项 `["melody", "full"]`）、`AudioEncoderLoader`（audio_encoder_name）、`YuE2GenerateMusic`（clip/style/lyrics/abc/seed/mode/max_duration/temperature/top_p/top_k/repetition_penalty/cfg_scale 可选——模板无 cfg_scale 故不写）、`SaveAudioAdvanced`（audio/filename_prefix/format）、`LoadAudio`（仅 audio）、`SeedNode`（仅 seed）、`EmptyYuE2LatentAudio`（seconds/batch_size）。✅
3. **references.audios 指向 LoadAudio**：`'45'` 在工作流中存在且为 `LoadAudio`。✅
4. **bindings/params 全部指向存在节点 id + input 名**：脚本逐条断言（bindings 4 条 + params 5 条 bind 全部命中）。✅
5. **`models.local.yaml` 解析**：py-base `yaml.safe_load` 通过；`yue2-cover` 字段读数与 §1 一致（capabilities 双项、audios 长度 1、output_node `'10'`、params.mode 默认 melody 仅绑 41、无 route/aliases）。✅
6. **output_node**：`'10'` = SaveAudioAdvanced。✅
7. **yue2-3b 未改**：本地条目现读（workflow `audio_yue2_text2music.json`、`mode: audio`、`capabilities: [text-to-music]`、aliases `yue2/yue/yue-2`、timeout 3600）与施工前一致；`models.yaml` diff 为空。✅
8. **git status 现读**（RoundAbout）：

   ```
    M weights.yaml
   ?? models.local.yaml.bak-BREGSYNC-1217
   ?? models.local.yaml.bak-TK-PORT-1
   ?? models.yaml.bak-TK-WS-1
   ```

   `git diff --stat` 仅 `weights.yaml | 5 +++++`（T2 的 sheetsage 条目，非本票写入）；`git diff --name-only -- models.yaml workflows/ nodes.py` 为空。`models.local.yaml` 与 `workflows.local/audio_yue2_music_cover.json` 均被 `.gitignore`（第 23/26 行）覆盖（`git check-ignore -v` 实证），与 T1 的 `workflows.local/_preserve-20270101/` 同为 gitignored 工作树件。HEAD `0560e001b63e103ede42dd5bbefccad61fcf2152`（T1 保全提交）。✅
9. **禁词 grep**：RoundAbout 全仓 `grep -rn "ref_capability\|max_slots"`（排除 `.git`/`__pycache__`/`.cache`）零命中（exit 1）。✅
10. **网关干跑**：未启动网关、未做 GPU 生成运行（设计 §4.3-3 明示本票不做）；仅静态验证，`resolve_workflow_path` 命中 `workflows.local/` 的 local 优先语义按 `registry.py:97-114` 既有机制，未实跑。✅（注明：留 QA/部署票实跑）

## 4. 备注

- `mode: music` 按设计 §5 写法（与 `models.yaml` 的 `yue2-3b`/`ace-step-1.5-turbo-ref` 一致）；本地 `models.local.yaml` 其余音频条目多用 `mode: audio`（走 `/v1/audio/speech`），本条未擅自改判，留 QA/主理人按注册表语义复核。
- 摊平脚本与中间产物在 `C:/Work/Projects/token-ledger-proxy/.scratch/SHEETSAGE2-T3/`（临时工作物落位合规），非交付件。
- 本票未引用 claim-commitment-governance claim-register 实例件内主张，投递前对账登记此例外随件。

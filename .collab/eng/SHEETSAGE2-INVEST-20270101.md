# SHEETSAGE2-INVEST-20270101：YuE2 cover 补齐事实底稿（只读摸底）

- 席位：sheetsage-invest（工程席，只读调查，唯一写入本件；未改任何其它文件，未下载任何权重）
- 日期：2027-01-01
- 任务：为「补齐 YuE2 cover：下载 `sheetsage2_bf16.safetensors` 权重，并把权重、工作流注册表、工作流库对齐到最新版 RoundAbout」提供事实底稿
- 用户原话锚：`sheetsage2_bf16.safetensors，ref_capability audio.max_slots=1，这套需要补齐，权重下载下来，权重、工作流注册表及工作流库需要对齐最新版本的 RoundAbout`

## 结论速览（先读这一节）

1. **RoundAbout 本机落后上游**：本机 `main` @ `bcc79aa`（2026-12-24），上游 `HJH-AILab/ComfyUI-Roundabout` `main` @ `a538aaa`（`git ls-remote` 实测，`fetch --dry-run` 显示 `bcc79aa..a538aaa`）。「最新版本」= 上游 `main` HEAD；上游是否已含 cover 工作流/注册，**未 fetch、未证**，施工前须 fetch 后核。
2. **cover 缺口只有两处实物**：① `sheetsage2_bf16.safetensors` 全盘不存在；② RoundAbout `workflows/` 与 `workflows.local/` 均无 cover 工作流、`models.yaml` 无 cover 档。两份 checkpoint 权重本机齐（`yue2_3b_int8_convrot` 在册在盘，`yue2_3b_bf16` 在盘在册但 cover 模板用的是 int8 档）。
3. **下载源已查实**：`Comfy-Org/YuE2` 仓 `audio_encoders/sheetsage2_bf16.safetensors`，**1,386,868,122 字节（≈1.29 GiB）**，LFS oid（即文件 SHA-256）`5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`，xetHash `428e03fedc2d39923cd3c2c96c4ddb3b6c090d93c3d9a1aaeb6ae59b3ea11816`（hf-mirror API 实测）。本机直连 `huggingface.co` 探测返回 **504**（经 WorkBuddy 代理网关超时），`hf-mirror.com` 探测 302 正常——下载应走 hf-mirror（RoundAbout 自带写法见 §7）。
4. **`ref_capability` / `audio.max_slots=1` 在 RoundAbout 与本仓代码中均零命中**（全仓 grep 无匹配）。现行机制是 `capabilities` 列表 + `references.audios` 槽位列表（长度即槽数）；cover 的「单参考音频」应按 ace-step `-ref` 档先例声明 `capabilities: [text-to-music, audio-to-music]` + `references.audios: [<LoadAudio 节点 id>]`（见 §3）。用户原话中的字段名在本机代码面不存在，施工时不得按字面 invent 字段。
5. **对齐要改的文件清单**（施工票参考）：RoundAbout `weights.yaml`（加 sheetsage 条目）、`workflows/` 或 `workflows.local/`（新增 cover 工作流，须把官方 UI 格式子图**摊平为 API 格式**）、`models.yaml` 或 `models.local.yaml`（新增 cover 档）、本仓 `plugins/comfy_split/mmd_weights.yaml`（加 sheetsage 登记行，`kind` 缺位）、权重落盘 `models/audio_encoders/`（网关权威寻址，`extra_model_paths.yaml` 已有 `audio_encoders` 键）。

---

## 1. RoundAbout 本体：git 仓、remote、版本

- **是 git 仓**：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/.git` 存在；`git rev-parse --is-inside-work-tree` → `true`。
- **remote**（`git remote -v`）：
  - `b` → `https://github.com/HJH-AILab/ComfyUI-Roundabout`（fetch/push）
  - `origin` → `https://github.com/0c0/ComfyUI-Roundabout`（fetch/push）
  - `pyproject.toml:34-36` 的 Repository/Documentation/Bug Tracker 均指向 `HJH-AILab/ComfyUI-Roundabout`，与 `b` 一致；`b` 为现行上游口径。
- **当前分支 / commit**：分支 `main`；HEAD `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`，`2026-12-24 20:01:22 +0800 update`。
- **工作树有未提交改动**：`git status --short` → `M models.yaml`、`M nodes.py`（diff 统计：`models.yaml +23`、`nodes.py +36`，均为纯增行）；另有未跟踪备份件（`models.local.yaml.bak-*`、`models.yaml.bak-TK-WS-1`）与 5 个未跟踪 `workflows/*.json`。**拉取上游前须先处置这批本地改动**（stash/备份），否则 fetch/merge 可能冲突——施工票须先定处置口径。
- **版本信息**：`pyproject.toml:19` `version = "1.50.0"`；注释 `pyproject.toml:18` 称 `tests/test_version.py` 守此值、运行期 VERSION 由本文件派生。**无 CHANGELOG 文件**（仓根 `ls | grep -i change/version/release` 零命中）；tag 只有 `v1`（陈旧）。「最新版本」从哪里查：**只能查上游 GitHub `main` HEAD**（`git ls-remote` / `git fetch b`），仓内无版本台账。实测上游 `main` @ `a538aaa39902a3e916d7df7bb6ee2628b572a305`，领先本机 `bcc79aa..a538aaa`（`fetch --dry-run b` 输出），领先提交数与内容**未拉取、未证**。

## 2. 注册表：模型注册表、工作流注册表、工作流库

RoundAbout **没有独立的「工作流注册表」文件**；注册面是两层 YAML + 一层目录扫描：

| 面 | 文件 | 格式 | 说明 |
|---|---|---|---|
| 模型/工作流注册表（上游） | `custom_nodes/ComfyUI-Roundabout/models.yaml`（1068 行，42763 字节） | YAML | 每个模型一条：`workflow`（指向 workflows/ 内文件名）、`mode`、`capabilities`、`output_node`、`timeout`、`params`、`bindings`、`aliases`，参考音频档另有 `references` / `route` 段。加载逻辑 `gateway/registry.py`（`load` / `_build`，registry.py:568-571）。 |
| 模型/工作流注册表（本机扩展） | `models.local.yaml`（59355 字节，gitignored） | YAML | 与 `models.yaml` 完全一致的写法，`registry.py:619-632` `_load_local` 合并；注释明示「上游更新 models.yaml 永不覆盖它」（registry.py:627）。本机 `models.local.yaml:389-390` 亦有 `yue2-3b` → `audio_yue2_text2music.json`。 |
| 权重下载索引 | `weights.yaml`（200 行） | YAML | 顶层 `weights:` 列表，每条 `file / dir / repo / path / size_gb`；`gateway/weights.py:121-145` 据此拼下载直链与 `curl` 命令（缺文件时给下载提示）。**当前无 sheetsage2 条目**（音乐段 weights.yaml:175-200 只有 ace-step 四枚 + `yue2_3b_int8_convrot`）。 |
| 工作流库（模板层） | `workflows/`（19 个 JSON） | API 格式 JSON | 仓库跟踪，更新会被覆盖。当前 yue2 只有 `audio_yue2_text2music.json`（5867 字节，Dec 28）。 |
| 工作流库（实例层） | `workflows.local/`（50+ 个 JSON + `workflow_lib/`） | API 格式 JSON | gitignored，部署端自维护，永不被仓库更新触碰。**无任何 cover 工作流**（`ls` 全枚举确认）。 |

- **放一个 JSON 是否自动被发现？否。** 发现机制是「注册表驱动」：`registry.py:97-114` `resolve_workflow_path()` 按 `models.yaml` 条目的 `workflow` 字段取文件名，相对名**先查 `workflows.local/`（实例层），未命中回落 `workflows/`（模板层）**（`gateway/config.py:260,263` 默认 `workflows` / `workflows.local`，可被 `WORKFLOWS_DIR` / `WORKFLOWS_LOCAL_DIR` 环境变量覆盖）。目录里有 JSON 但 `models.yaml`（或 `models.local.yaml`）无对应条目 → 网关不可见。反之，条目引用的文件缺失 → 加载校验报错。
- **字段结构举例**（`models.yaml:987-1068`，`yue2-3b`）：`workflow: audio_yue2_text2music.json`、`mode: music`、`capabilities: [text-to-music]`、`output_node: '10'`、`timeout: 3600`、`params:`（`mode`/`max_duration`/`temperature`…，每项 `type/min/max/default/bind/description`）、`bindings:`（`prompt: 54.inputs.value` 等 JSON 路径）、`aliases: [yue2, yue, yue-2]`。
- 参考音频档先例（`models.yaml:898-914`，`ace-step-1.5-turbo-ref`）：`capabilities: [text-to-music, audio-to-music]`，`references: {audios: ['200'], slots: [{nodes: ['201','202'], clear: []}]}`；`route` 段（`models.yaml:806-810`）声明 `reference_audio -> ace-step-1.5-turbo-ref` 换档。`references` 规范化/校验在 `registry.py:768-829`（`_normalize_references` / `_validate_references`）。

## 3. `ref_capability` 与 `audio.max_slots=1`

- **全仓零命中**：`grep -rn "ref_capability|max_slots"` 在 `ComfyUI-Roundabout`（含 tests/gateway/*.yaml/*.md）与 `C:/Work/Projects/token-ledger-proxy` 均**无匹配**；`C:/Work/ComfyUI-cu130/ComfyUI/blueprints/` 与 `comfy/` 亦无匹配。**这两个词在本机任何代码/文档面都不存在**，不是已落地的字段名。
- 现行「能力」机制（`gateway/registry.py:93-94` 定义 `CAP_TXT2IMG`/`CAP_IMG2IMG`；`registry.py:224,507` `ModelSpec.capabilities: set[str]`，默认 `{CAP_TXT2IMG}`；`models.yaml` 每条 `capabilities:` 列表；`mcp_server.py:255` / `toolinfo.py:306` 透出 `sorted(capabilities)`）。能力词汇实测：`text-to-image`、`image-to-image`、`text-to-video`、`text-to-music`、`audio-to-music`、`reference-to-video` 等（`tests/test_music_reference.py:69-70` 断言 `-ref` 档同时含 `audio-to-music` 与 `text-to-music`）。
- 参考音频「槽数」没有 `max_slots` 字段；**槽数 = `references.audios` 列表长度**（`registry.py:787-788`），每个元素是一个 LoadAudio 节点 id。ace-step `-ref` 档 `audios: ['200']`（单槽）；H3 edit 档 `audios` 多枚（`models.yaml:454,652`）。网关按槽逐个注入 `reference_audio`（单值归一化为列表，见 `tests/test_music_reference.py` docstring）。
- **cover 工作流应如何声明**（按 ace-step `-ref` 先例 + cover 模板结构推定，施工时以摊平后节点 id 为准）：
  - `capabilities: [text-to-music, audio-to-music]`；
  - `references.audios: [<LoadAudio 节点 id>]`（长度 1 = 「max_slots=1」的等价表达）；
  - `mode: music`；`params.mode` 默认 `melody`（cover 子图内 `SheetSage2AudioToABC` 默认 `melody`、`YuE2GenerateMusic` 模板内 `mode: melody`，见 §4）；
  - `yue2-3b` 现行对 `reference_audio` 是 **400 拒绝**（`API.md:356`、`mcp_server.py:546`、`tests/test_music_reference.py` B 段），cover 须新开档（如 `yue2-cover`），不得直接给 `yue2-3b` 加参考音频。

## 4. cover 工作流缺口：模板节点构成与权重对照

官方模板两处同源（UI 格式 + 子图，未摊平）：

- `C:/Work/ComfyUI-cu130/ComfyUI/blueprints/Music Cover (YuE2).json`：顶层仅 1 个子图节点（id 58），`widgets_values = ['', '', 360, 0, 'yue2_3b_int8_convrot.safetensors', 'sheetsage2_bf16.safetensors']`；输入 `value`(Style)/`value_1`(Lyrics)/`max_duration`/`seed`/`ckpt_name`/`audio`(AUDIO)/`audio_encoder_name`。
- `C:/Work/ComfyUI-cu130/py-base-cu130/Lib/site-packages/comfyui_workflow_templates_json/templates/audio_yue2_music_cover.json`：顶层 4 节点——`10 SaveAudioAdvanced`（`audio/YuE2_cover`，flac）、`33` 子图实例、`45 LoadAudio`（默认 `yue2_reference_song.flac`）、`46 MarkdownNote`（内含模型链接与落位说明）；子图 `59dddde1…` 内 9 节点：`15 CheckpointLoaderSimple`、`25 YuE2GenerateMusic`、`18 ConditioningZeroOut`、`23/44 PreviewAny`、`8 KSampler`、`5 EmptyYuE2LatentAudio`、`9 VAEDecodeAudio`、`34 SeedNode`、`41 SheetSage2AudioToABC`（`mode: melody`）、`43 AudioEncoderLoader`（`sheetsage2_bf16.safetensors`）。

**权重/资源需求只有两份文件，无独立文本编码器、VAE 文件**：

| 需求 | 落位键 | 本机有/无 |
|---|---|---|
| `yue2_3b_int8_convrot.safetensors`（3.96 GB，MarkdownNote 称 3.69 GB） | `checkpoints/` | **有**：`C:/Work/Projects/token-ledger-proxy/models/checkpoints/yue2_3b_int8_convrot.safetensors`（3,960,938,800 字节，Nov 26）；`mmd_weights.yaml:109` 已登记（`family: yue2, kind: checkpoint`） |
| `sheetsage2_bf16.safetensors`（1.29 GB） | `audio_encoders/` | **无**：`models/audio_encoders/` 仅占位 `put_audio_encoders_here`；宿主 `ComfyUI/models/audio_encoders/` 目录不存在；`mmd_weights.yaml` 无登记；RoundAbout `weights.yaml` 无条目 |
| 文本编码器 / VAE | — | **不需要独立文件**：checkpoint 内含（`CheckpointLoaderSimple` 一次取 model/cond/vae，`VAEDecodeAudio` 用 `41` 的 vae 输出；与 text2music 工作流 `workflows/audio_yue2_text2music.json` 节点 41/52 同构） |
| 参考音频输入 | `LoadAudio` | 运行时输入，非权重；模板默认 `yue2_reference_song.flac`（官方示例音频，`raw.githubusercontent.com/Comfy-Org/workflow_templates/.../input/yue2_reference_song.flac`，见 MarkdownNote），本机不预置亦可（用户运行时自带） |
| 节点实现 | comfy-core 内置 | **有**：`ComfyUI/comfy_extras/nodes_audio_encoder.py:8` `AudioEncoderLoader`（`folder_paths.get_filename_list("audio_encoders")`）、`:53` `SheetSage2AudioToABC`；`ComfyUI/comfy/audio_encoders/sheetsage2.py:124` `SheetSage2` 模型类。无第三方节点需求 |

- **格式缺口**：官方模板是 **UI 格式 + 子图**，RoundAbout 工作流库全为 **API 格式**（`{节点id: {class_type, inputs}}`，如 `workflows/audio_yue2_text2music.json`）。cover 施工须把子图摊平为 API 格式（展开 9 个内节点 + LoadAudio + SaveAudioAdvanced），并按摊平后节点 id 填写 `bindings`/`references`。`models.yaml` 现有 yue2 档绑定全部指向 text2music 的节点 id（如 `54.inputs.value`），不能复用。
- 网关寻址已就绪：`models/extra_model_paths.yaml`（网关权威）含 `audio_encoders: audio_encoders` 键（`models/` 下），宿主 yaml 由此派生；下载落 `C:/Work/Projects/token-ledger-proxy/models/audio_encoders/` 即可被 `AudioEncoderLoader` 枚举到。

## 5. `sheetsage2_bf16.safetensors` 下载源

- **官方来源**：HuggingFace `Comfy-Org/YuE2` 仓，路径 `audio_encoders/sheetsage2_bf16.safetensors`。依据：官方模板 MarkdownNote 模型链接（`audio_yue2_music_cover.json` 节点 46）明列 `https://huggingface.co/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors`（1.29 GB）；RoundAbout `README.md:425,443-444` 亦列同仓 `checkpoints/yue2_3b_int8_convrot.safetensors`（3.96 GB）下载写法。
- **大小**：1,386,868,122 字节（≈1.29 GiB），hf-mirror API `GET /api/models/Comfy-Org/YuE2/tree/main/audio_encoders` 实测（2027-01-01）。
- **校验值**：LFS oid（Git LFS 内容 SHA-256）`5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`；xetHash `428e03fedc2d39923cd3c2c96c4ddb3b6c090d93c3d9a1aaeb6ae59b3ea11816`（同 API 实测）。下载后可 `sha256sum` 对 LFS oid 验真。
- **直链**：`https://huggingface.co/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors`；镜像版 `https://hf-mirror.com/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors`；ModelScope 备用 `https://modelscope.cn/models/Comfy-Org/YuE2/resolve/master/audio_encoders/sheetsage2_bf16.safetensors`（RoundAbout `README.md:429` 备用源写法：`$B/<repo>/resolve/main/<路径>` → `https://modelscope.cn/models/<repo>/resolve/master/<路径>`；`gateway/weights.py:130-132` 拼链时 ModelScope 用 `master`、HF 系用 `main`）。
- WebSearch 本次调用两次均因工具侧编码错误失败（非查无）；以上 URL/大小/校验均来自本机模板 MarkdownNote + hf-mirror API 实测，未编造。**未查到**：官方是否另有发布说明/版本 tag（仓内仅 main 分支文件树）。

## 6. 本仓侧现状

- **`plugins/comfy_split/mmd_weights.yaml`**（111 行）：顶层 `weights:` 列表，每条单行 flow 映射，字段闭集（文件头 `mmd_weights.yaml:7-16`）：`file`（键，权重文件名面值）、`family`（必填）、`arch?`、`kind?`（五 kind 词汇 `unet/clip/lora/checkpoint/vae`，经 `_MODEL_KIND` 七 class_type 键映射；非标 loader＝kind 缺位不猜）、`model_id?`、`dest?`。语义：准入白名单真源——查不到＝不可用（文件头 :4-6）；登记动作＝放行动作，热改即生效零重启（:17-18）。yue2 现有两行：`:108` `yue2_3b_bf16.safetensors, family: yue2, kind: checkpoint`；`:109` `yue2_3b_int8_convrot.safetensors, family: yue2, kind: checkpoint`。**sheetsage2 无行**。注意：`AudioEncoderLoader` **不在** `_MODEL_KIND` 七键内（`split_gateway.py:448-451`：UNETLoader/CLIPLoader/LoraLoader/LoraLoaderModelOnly/CheckpointLoaderSimple/CheckpointLoader/VAELoader），按文件头「非标 loader＝kind 缺位不猜」规则，sheetsage 登记行应写 `{file: "sheetsage2_bf16.safetensors", family: yue2}`（**无 kind**）。
- **`media_profile.py`**：有 yue2 处理——`:104-106` `EmptyYuE2LatentAudio` 剖面（`medium: audio, shape_params: (seconds,)`）；`:139-144` `TE_SCALAR_OUTPUTS` 含 `"YuE2GenerateMusic": 1`。**无** `SheetSage2` / `AudioEncoderLoader` / cover 相关条目（grep 零命中）。
- **`split_rules.py`**：`:136-140` `AR_TE_CLASSES` 含 `YuE2GenerateABC`、`YuE2GenerateMusic`（AR 自回归采样型 TE 闭集）。**无** cover / SheetSage2 / AudioEncoderLoader 相关处理。
- **`gateway_tiers.yaml`**：50 行，纯机器角色档位表（`machine_id` / `profiles`：`gen-image`、`local-split` 的实例门牌），**无任何 yue2 / music / audio 条目**（grep 零命中）。cover 对齐不需动此文件。
- 另：`split_gateway.py` / `weights.py` 中 `_MODEL_KIND` 仅用于 kind 归段（`split_gateway.py:519,592`），不影响准入白名单本身；sheetsage 走 `mmd_weights.yaml` 登记即可放行。

## 7. 下载通道预判（只读判断，未执行下载）

- **本机直连 `huggingface.co` 不通**：`curl -sI --max-time 15 https://huggingface.co/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors` 返回 `HTTP/1.1 504 Gateway Timeout` + `X-WorkBuddy-Proxy-Status: gateway_timeout`（经本机代理网关超时，12.9s）。判定：直连不可用。
- **`hf-mirror.com` 通**：同文件 `curl -sI` 返回 `HTTP/1.1 200 Connection Established` 后 `302 Found`（2.7s）；API `GET https://hf-mirror.com/api/models/Comfy-Org/YuE2/tree/main/audio_encoders` 正常返回 JSON（§5 校验数据即由此得）。
- **既有绕代理写法**（只引用，不执行）：
  - RoundAbout `README.md:340-341`：`set HF_ENDPOINT=https://hf-mirror.com`（Windows）/ `export HF_ENDPOINT=https://hf-mirror.com`（Linux/macOS）；
  - RoundAbout `README.md:432`：`B=https://hf-mirror.com`（走官方就换 `https://huggingface.co`），随后 `curl -L -o models/... $B/<repo>/resolve/main/<路径>`；
  - RoundAbout `gateway/weights.py:121-145`：`download_url()` / `download_command()` 以 `weights.yaml` 的 `mirrors` 键（默认 hf-mirror）拼直链与 `curl -L -o <dest> <url>` 命令；
  - ModelScope 备用源写法见 §5。
- 本仓内未检索到针对 huggingface 的代理/镜像配置（`grep -l hf-mirror|HF_ENDPOINT` 在 `token-ledger-proxy` 零命中）；下载通道口径以 RoundAbout 自带写法为准。

---

## 附：对齐改动面汇总（供施工票）

| # | 文件 | 动作 | 依据 |
|---|---|---|---|
| 1 | `custom_nodes/ComfyUI-Roundabout`（git） | 先处置未提交改动（`M models.yaml`/`M nodes.py` + 未跟踪件），再 `git fetch b` 并对齐到上游 `main` HEAD `a538aaa`；fetch 后复核上游是否已含 cover 工作流/注册（若已含，跳过 3、4 的新增，按上游为准） | §1 |
| 2 | `models/audio_encoders/sheetsage2_bf16.safetensors`（网关 `models/`） | 下载（hf-mirror），`sha256sum` 对 LFS oid `5fd960ce…` 验真 | §5、§7 |
| 3 | `custom_nodes/ComfyUI-Roundabout/workflows/` 或 `workflows.local/` | 新增 `audio_yue2_music_cover.json`（**API 格式摊平版**：子图 9 节点 + LoadAudio + SaveAudioAdvanced；`mode` 默认 `melody`） | §2、§4 |
| 4 | `custom_nodes/ComfyUI-Roundabout/models.yaml` 或 `models.local.yaml` | 新增 cover 档（如 `yue2-cover`）：`workflow` 指 3 号文件，`capabilities: [text-to-music, audio-to-music]`，`references.audios: [<LoadAudio id>]`，`bindings` 按摊平后 id 重写，`output_node` 指 SaveAudioAdvanced | §2、§3、§4 |
| 5 | `custom_nodes/ComfyUI-Roundabout/weights.yaml` | 音乐段加 `sheetsage2_bf16.safetensors` 条目：`dir: audio_encoders, repo: Comfy-Org/YuE2, path: audio_encoders/sheetsage2_bf16.safetensors, size_gb: 1.29` | §2、§5 |
| 6 | `plugins/comfy_split/mmd_weights.yaml` | 加一行 `{file: "sheetsage2_bf16.safetensors", family: yue2}`（**无 kind**） | §6 |
| 7 | `plugins/comfy_split/media_profile.py` / `split_rules.py` | **无须改**（cover 复用 `YuE2GenerateMusic` 既有剖面与 `AR_TE_CLASSES`；`SheetSage2AudioToABC` 非 AR TE 类、非 latent 生产者）——如施工验证发现 SheetSage2 链影响分段，再另票 | §6 |
| 8 | `gateway_tiers.yaml` | **无须改**（无模型条目面） | §6 |

- 未做事项声明：未 fetch 上游（仅 `ls-remote` + `fetch --dry-run`）、未下载权重、未修改任何文件（除本调查件）、WebSearch 两次工具侧报错未重试（已用模板 MarkdownNote + hf-mirror API 替代查证）。

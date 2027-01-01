# SHEETSAGE2-ALIGN-20270101：YuE2 cover 补齐 — 设计与施工票

- 席位：架构席（sheetsage-arch）
- 日期：2027-01-01
- 事实底稿：`.collab/eng/SHEETSAGE2-INVEST-20270101.md`（只读调查件，以下行号引用均指该件；与本件冲突时以调查件现读行号为准，本件另有 2027-01-01 只读复核两处：RoundAbout 工作树与 `weights.yaml` 头部/音乐段）
- 唯一写入：本件。未改任何代码、配置、注册表，未下载任何权重。
- 任务：下载 `sheetsage2_bf16.safetensors`，并把权重、工作流注册表、工作流库对齐到最新版 RoundAbout。

## 0. 裁定速览（七问 → 结论）

| # | 问题 | 裁定 |
|---|---|---|
| 1 | 拉取策略 | 保全分支提交 → `fetch b` → **合并前**过 diff 闸 → 仅 `--ff-only` 合并；闸不过则降级停在 `bcc79aa`。三分支：PULL / ADOPT（上游已有 cover）/ DEGRADE（停 `bcc79aa`）。 |
| 2 | 写域 | 本仓仅 `plugins/comfy_split/mmd_weights.yaml`（提交）；RoundAbout 本地仓仅 `models.local.yaml`、`workflows.local/`（gitignored 工作树件，不提交）+ `weights.yaml`（**仅工作树改动，不提交**）；权重落 `models/audio_encoders/`。**RoundAbout 一律不推上游**（`b`/`origin` 均禁推）。 |
| 3 | 下载 | 直 `curl -L -C -` 走 hf-mirror，`.part` 暂存 → 大小 + SHA-256 双验 → 改名落盘；失败换 ModelScope 一次，再败即止。不走 `gateway/weights.py` 执行下载（仅作直链交叉核对）。 |
| 4 | 摊平 | 外层 id 10/45 保留，子图内节点 id 原样保留（无冲突），`PreviewAny` 两枚丢弃；`bindings` 按摊平后 id + comfy-core 类定义实读重写；`mode` 字面 `melody`，仅 `SheetSage2AudioToABC.mode` 暴露为 `params.mode`。 |
| 5 | 新档 | `yue2-cover` 落 `models.local.yaml`：`capabilities: [text-to-music, audio-to-music]`，`references.audios` 长度 1，`output_node` 指 `SaveAudioAdvanced`；`yue2-3b` 一字不动。 |
| 6 | 验收 | 见 §6 十一条判据，逐条可机械核验。 |
| 7 | 票拆分 | **三票串行**：T1 拉取 → T2 下载/登记 → T3 注册/摊平。T3 可在 T2 期间起草，落盘须等 T1 裁定。 |

---

## 1. RoundAbout 拉取策略（T1）

### 1.1 前置守卫（执行首步，全部现读、留档）

1. `git -C <RoundAbout> status --short` 全量输出存档（预期：`M models.yaml`、`M nodes.py` + 5 个未跟踪 `workflows/*.json` + 3 个 `.bak-*`；与预期不符即停，报告主理人）。
2. `git log -1 --format='%H %ci %s'`（预期 `bcc79aa…`，2026-12-24）；`git ls-remote b HEAD` / `git ls-remote b main` 现读上游 HEAD（不采信调查件的 `a538aaa`，以执行时现读为准）。
3. `git diff --stat` 记录未提交改动规模（调查件测得 `models.yaml +23`、`nodes.py +36`，纯增行）。

### 1.2 未提交改动处置：保全分支提交（不 stash、不直接提交 main）

理由：stash 默认不含未跟踪件、易遗失；直接提交 main 会使 main 分叉、破坏 `--ff-only`。处置：

1. `git switch -c preserve/prepull-20270101`（自 `bcc79aa` 起）。
2. 仅提交两枚已跟踪改动：`git add models.yaml nodes.py && git commit -m "preserve: local uncommitted changes pre-pull 20270101 (base bcc79aa)"`。记录保全提交哈希。
3. 未跟踪件：5 个 `workflows/*.json` **移入** `workflows.local/_preserve-20270101/`（gitignored 实例层，保留可发现性，避免上游新增同名文件时 pull 被未跟踪文件挡住）；记录源→目的映射表。3 个 `.bak-*` 原地不动（惰性件，不被任何加载器读取）。
4. `git switch main`（此时 main 工作树干净）。

保全分支为**本地-only**：禁止 push 到 `b` 或 `origin`。

### 1.3 合并前 diff 闸（fetch 后、merge 前判定，任一触发即降级）

```bash
git fetch b --prune
git rev-list --count bcc79aa..b/main            # 提交数
git diff --stat bcc79aa..b/main                 # 文件数与行数
git diff --name-only bcc79aa..b/main
git diff bcc79aa..b/main -- gateway/registry.py gateway/config.py gateway/weights.py gateway/mcp_server.py
git diff bcc79aa..b/main -- models.yaml         # 查 yue2-3b / ace-step-ref 条目与 workflow 文件
ls workflows/  # fetch 后在 b/main 上查 audio_yue2_music_cover.json 是否已存在（git ls-tree b/main -- workflows/）
```

**降级触发（命中任一 → DEGRADE，不 merge）**：

- 提交数 > 10，或变更文件数 > 30，或增删行合计 > 1500；
- `gateway/registry.py`、`gateway/config.py`、`gateway/weights.py`、`gateway/mcp_server.py` 任一被改（注册/寻址/下载索引语义面）；
- `models.yaml` 中 `yue2-3b`（`audio_yue2_text2music.json`）或 `ace-step-1.5-turbo-ref` 条目被改，或 `workflows/audio_yue2_text2music.json` 被改；
- `git merge --ff-only` 不可能（`b/main` 非 `bcc79aa` 的后代）；
- fetch 失败或上游 HEAD 现读不到。

**ADOPT 分支（不降级，改走上游）**：上游已含 `workflows/audio_yue2_music_cover.json` 或 `yue2-cover`/`yue2_cover` 注册条目 → 不重复新增，T3 缩减为「核验上游条目 + 补缺」（见 §5.3），T2 的 `weights.yaml` 条目若上游已有则跳过。

**PULL 分支**：无降级触发且非 ADOPT → `git merge --ff-only b/main`，记录新 HEAD。

### 1.4 合并后复核与保全改动重放

1. `git diff bcc79aa..HEAD --stat` 全量复核；定向重读（记录新行号）：
   - `gateway/registry.py`：`resolve_workflow_path` 仍 local 优先；`_normalize_references`/`_validate_references` 仍以 `audios` 长度计槽；
   - `gateway/weights.py`：`INDEX_FILE` 仍为根 `weights.yaml`；`download_url`/`download_command` 镜像默认仍 hf-mirror；
   - `models.yaml`：`yue2-3b` 仍 `capabilities: [text-to-music]`、仍指 `audio_yue2_text2music.json`。
2. 重放保全提交：`git cherry-pick <保全提交哈希>`。
   - 干净重放 → T1 完成（HEAD = 上游 HEAD + 1 保全提交）。
   - **冲突 → 立即中止重放**（`git cherry-pick --abort`），main 留在上游 HEAD 干净树，保全分支保留；T1 裁定记为 `PULLED-UNAPPLIED`；T2/T3 仍可按 §2 的 `.local`/工作树面继续（不依赖保全提交），保全改动重放另开跟进票。**禁止手工拼合保全 diff。**
3. DEGRADE 分支：main 停在 `bcc79aa`，`git cherry-pick <保全提交哈希>` 落到 main（基干净必成）；T2/T3 按 `bcc79aa+preserve` 施工，并在票面标注「基于 `bcc79aa`，待拉」；上游对齐遗留为独立跟进项。

---

## 2. 写域划分

| 域 | 路径 | 动作 | 提交/推送口径 |
|---|---|---|---|
| 本仓 token-ledger-proxy | `plugins/comfy_split/mmd_weights.yaml` | 追加 sheetsage 一行（§5.2） | 本仓提交（当前分支）；不推远程，除非主理人另令 |
| RoundAbout 本地仓 | `models.local.yaml` | 新增 `yue2-cover` 档 | gitignored 工作树件，**不提交**（提交无意义、且上游永不覆盖它，`registry.py:627`） |
| RoundAbout 本地仓 | `workflows.local/audio_yue2_music_cover.json` | 新增摊平版工作流 | gitignored 工作树件，**不提交** |
| RoundAbout 本地仓 | `weights.yaml` | 音乐段追加 sheetsage 条目 | **仅工作树改动，不提交、不推送**。理由：无 `weights.local.yaml` 变体（`gateway/weights.py:30` `INDEX_FILE` 唯一真源），提交到 main 会破坏未来 `--ff-only` 拉取；工作树件与 `.local` 面同等「本地扩展」性质。执行后记录 `git diff -- weights.yaml` 的哈希，随 T2 回执；未来每次拉取按 §1.4 复核时一并重放此 diff |
| ComfyUI-cu130 / 本仓 `models/` | `C:/Work/Projects/token-ledger-proxy/models/audio_encoders/` | 新建目录 + 落权重 | 二进制件，不入 git |
| 禁区 | `docs/`、`.archive/`、`audits/`、`media_profile.py`、`split_rules.py`、`gateway_tiers.yaml`、RoundAbout 的 `README.md`、`models.yaml`、`workflows/`（上游面） | **零改动** | — |

**选 `.local` 的理由**：`registry.py:97-114` 寻址 local 优先；`models.local.yaml` 与 `workflows.local/` 均 gitignored、上游更新永不覆盖；新增 cover 档不与上游 `models.yaml`/`workflows/` 分叉，降级分支（§1.3）下也能独立施工。`weights.yaml` 例外（无 local 变体），按上表工作树口径处理。

**推送禁令**：本任务一切 RoundAbout 侧改动禁止 push 到 `b`（HJH-AILab）或 `origin`（0c0），含保全分支与 `weights.yaml` 工作树改动。拉取仅 `fetch` + `merge --ff-only`。

---

## 3. 下载程序（T2）

### 3.1 通道与命令

- 主通道：hf-mirror（本机直连 `huggingface.co` 探测 504，调查件 §7）。`HF_ENDPOINT=https://hf-mirror.com` 仅对 `huggingface_hub` 客户端有效，本票用 curl 直链，**不设该变量**（README:340 是 hub 客户端写法）。
- 执行（先建目录，`.part` 暂存，断点续传 + 重试）：

```bash
mkdir -p "C:/Work/Projects/token-ledger-proxy/models/audio_encoders"
curl -L -C - --retry 5 --retry-delay 10 \
  -o "C:/Work/Projects/token-ledger-proxy/models/audio_encoders/sheetsage2_bf16.safetensors.part" \
  "https://hf-mirror.com/Comfy-Org/YuE2/resolve/main/audio_encoders/sheetsage2_bf16.safetensors"
```

- 不走 `gateway/weights.py` 的 `download_command` 执行：它是缺权重 400 提示的命令生成器（`weights.py:121-145`），执行会把下载耦合到同票未提交的 `weights.yaml` 改动；仅在下载后用它拼出的直链与实际 URL 做一次字符串交叉核对。
- ModelScope 备用（仅主通道失败时用一次）：`https://modelscope.cn/models/Comfy-Org/YuE2/resolve/master/audio_encoders/sheetsage2_bf16.safetensors`（`resolve/master`，README:429 / `weights.py:130-132`）。

### 3.2 前置守卫与验真

1. 执行前现读磁盘剩余空间：`df` 目标卷，须 ≥ 3 GiB（文件 1.29 GiB + 断点重下余量）；不足即停。
2. 下载完成判据：`.part` 大小 == **1,386,868,122** 字节（不符即视为半截，见 3.3）。
3. `sha256sum` 须 == LFS oid `5fd960ce3df281e3f3a889d174584d88f96247711480cf96377b12d7e8b6adc5`。
4. 双验通过后 `mv .part sheetsage2_bf16.safetensors`；**未验真文件一律不得改名为正式名**。落盘后 `AudioEncoderLoader` 经 `extra_model_paths.yaml` 的 `audio_encoders` 键即可枚举（目录已存在即生效，无需重启配置）。

### 3.3 半截/失败处理

- 大小不符或哈希不符：删除 `.part`，以 ModelScope 备用源重下一次（同双验流程）；第二次仍不符 → T2 阻塞，报告主理人，**不留半截文件在正式名下**。
- 中途断线：`curl -C -` 续传同一 `.part`，不另起新文件。

### 3.4 登记（同 T2）

- RoundAbout `weights.yaml` 音乐段（现 `weights.yaml:196-200` 之后）追加：

```yaml
  - file: sheetsage2_bf16.safetensors
    dir: audio_encoders
    repo: Comfy-Org/YuE2
    path: audio_encoders/sheetsage2_bf16.safetensors
    size_gb: 1.39
```

  `size_gb: 1.39` 是**十进制 GB**（文件头 `weights.yaml:11` 口径：1,386,868,122 B ÷ 10⁹ = 1.387 → 1.39）。调查件与任务摘要的 1.29 是 GiB 口径，**此处纠正**，不得写 1.29。
- 本仓 `plugins/comfy_split/mmd_weights.yaml` 追加一行：`{file: "sheetsage2_bf16.safetensors", family: yue2}`（**无 kind**——`AudioEncoderLoader` 不在 `_MODEL_KIND` 七键内，文件头「非标 loader＝kind 缺位不猜」；调查件 §6）。

---

## 4. 工作流摊平程序（T3）

### 4.1 源与节点构成

源：`C:/Work/ComfyUI-cu130/py-base-cu130/Lib/site-packages/comfyui_workflow_templates_json/templates/audio_yue2_music_cover.json`（UI 格式 + 子图 `59dddde1…`）。调查件 §4 称子图内 9 节点，但所列 id 共 11 枚（`15, 25, 18, 23, 44, 8, 5, 9, 34, 41, 43`）——**以执行时解析出的实际枚举为准，计数以枚举结果落档，不采信「9」**。

### 4.2 摊平规则

1. 展开子图内全部节点为顶层 API 节点（`{id: {class_type, inputs}}`）；丢弃 `MarkdownNote`（节点 46）；丢弃两枚 `PreviewAny`（23、44）——纯预览终端，若其输出被其它节点消费，则把消费者的输入改指 `PreviewAny` 的源输入，否则直接删除。
2. **id 规则**：外层 `10 SaveAudioAdvanced`、`45 LoadAudio` 原样保留；子图内节点 id 原样保留（`15/25/18/23/44/8/5/9/34/41/43` 与 10/45 无冲突）。若执行时发现冲突，内节点自 `100` 起按原 id 升序重编，并落一份 id 映射表随 T3 回执。
3. 子图输入槽 → 内节点输入：按子图定义中各内节点输入的 link 源解析（`Style`/`Lyrics`/`max_duration`/`seed`/`ckpt_name`/`audio`/`audio_encoder_name`）；link 转 API 形式 `"<src_id>": <output_index>`；`widgets_values` 按节点类定义转为具名 inputs。
4. **固定字面量**（不做参数）：`CheckpointLoaderSimple.ckpt_name = "yue2_3b_int8_convrot.safetensors"`；`AudioEncoderLoader.audio_encoder_name = "sheetsage2_bf16.safetensors"`；`LoadAudio` 的 `audio` 取模板默认 `yue2_reference_song.flac`（运行时用户自带参考音频，网关按槽注入，不预置）；`SaveAudioAdvanced` 输出 `audio/YuE2_cover`、flac（模板原值）。
5. **`mode` 默认 melody**：摊平后所有 `mode` 形输入一律写字面 `"melody"`（`SheetSage2AudioToABC` 与 `YuE2GenerateMusic` 模板内均如此）；`params.mode`（§5）**仅绑定 `SheetSage2AudioToABC.mode`**，`YuE2GenerateMusic.mode` 保持字面量、不暴露为参数。
6. `bindings` 重写：不复用 text2music 的 id（`models.yaml:987-1068` 全指向 text2music 节点）。按 **class_type + input 名** 从摊平后 JSON 定位目标节点，input 名执行时从 comfy-core 类定义（`comfy_extras/nodes_audio_encoder.py:8,53` 及对应节点类）实读，**不得猜测**；每条 binding 落档后逐一核对路径在 JSON 中存在。

### 4.3 验证

1. `python -m json.tool` 解析通过；断言无子图/`definitions` 残留；断言每个被引用的源 id 均存在。
2. 每个 `class_type` 与 comfy-core `NODE_CLASS_MAPPINGS` 交叉核对（预期集合：`CheckpointLoaderSimple`、`YuE2GenerateMusic`、`ConditioningZeroOut`、`KSampler`、`EmptyYuE2LatentAudio`、`VAEDecodeAudio`、`SeedNode`、`SheetSage2AudioToABC`、`AudioEncoderLoader`、`LoadAudio`、`SaveAudioAdvanced`；无第三方节点）。
3. 注册表干跑：网关加载后 `resolve_workflow_path` 命中 `workflows.local/audio_yue2_music_cover.json`；`_validate_references` 通过。本票不做 GPU 生成运行；若网关未运行，仅做静态验证并在回执注明。

---

## 5. 新档声明（T3，落 `models.local.yaml`）

```yaml
yue2-cover:
  workflow: audio_yue2_music_cover.json        # 相对名 → workflows.local/ 优先（registry.py:97-114）
  mode: music
  capabilities: [text-to-music, audio-to-music]
  references:
    audios: [<摊平后 LoadAudio id>]           # 长度 1 = 单参考音频槽（ace-step -ref 先例，models.yaml:898-914）
    slots: [{nodes: [<SheetSage2AudioToABC id>], clear: []}]
  output_node: '<摊平后 SaveAudioAdvanced id>'  # 预期 '10'
  timeout: 3600                                 # 与 yue2-3b 一致
  params:                                       # 仅以下五项；ckpt/audio_encoder 不做参数
    prompt:      # → Style 目标（YuE2GenerateMusic 对应输入，实读后填 bind）
    lyrics:      # → Lyrics 目标
    max_duration:
    seed:
    mode:        # default: melody，仅绑 SheetSage2AudioToABC.mode
  bindings:    # 按 §4.2 第 6 条重写
```

- **不声明 `route`**：`route` 段的 local 合并语义未核实（调查件 §2 仅见 `models.yaml:806-810` 上游写法）；`yue2-cover` 只以显式模型名调用。`yue2-3b` 对 `reference_audio` 的 400 拒绝保持不变（`API.md:356`、`mcp_server.py:546`），隔离成立。
- **不声明 `aliases`**：避免与 `yue2-3b` 的 `yue2/yue/yue-2` 混淆。
- **绑定的两份权重**：checkpoint `yue2_3b_int8_convrot.safetensors`（在盘在册）+ `sheetsage2_bf16.safetensors`（T2 下载）；无独立文本编码器/VAE 文件（checkpoint 内含）。
- **`yue2-3b` 隔离**：`models.yaml` 与 `models.local.yaml` 中 `yue2-3b` 条目零改动；`capabilities` 保持 `[text-to-music]`。
- **ADOPT 分支**：上游已有 cover 档/工作流时，不新增 `yue2-cover`；仅核验上游条目满足本节五项（capabilities、audios 长度 1、output_node、mode 默认 melody、yue2-3b 未动），缺项的补缺动作另行裁定，不在本票内自行改上游条目。

---

## 6. 验收判据（QA 用）

| # | 判据 | 方法 | 通过线 |
|---|---|---|---|
| 1 | 拉取状态 | `git log -1` + `git status --short`（RoundAbout） | PULL：HEAD 为上游 HEAD（或 +1 保全提交），工作树仅 `M weights.yaml`（T2 后）+ gitignored 件；DEGRADE：HEAD = `bcc79aa` + 1 保全提交，票面有「待拉」标注 |
| 2 | 保全改动未丢 | `git log --oneline preserve/prepull-20270101` + `git diff` 对照 | `models.yaml +23`、`nodes.py +36` 在保全分支或已重放；5 个 `workflows/*.json` 在 `workflows.local/_preserve-20270101/` 有映射 |
| 3 | 未推上游 | `git log --all --oneline` 与 `git ls-remote` 对照 | 无任何本任务提交出现在 `b`/`origin` 远程 |
| 4 | 权重真伪 | `stat` + `sha256sum` | 大小 1,386,868,122 B；SHA-256 == `5fd960ce…b6adc5`；`.part` 不残留 |
| 5 | `weights.yaml` 一致性 | `git diff -- weights.yaml` | 仅 +1 条 sheetsage（`dir: audio_encoders`、`size_gb: 1.39`）；`tests/test_weights_index.py` 结果落档（README 一致性失败属已知非阻断，README 不在本票写域） |
| 6 | `mmd_weights.yaml` 一致性 | `git diff`（本仓） | 仅 +1 行 `{file: "sheetsage2_bf16.safetensors", family: yue2}`，无 `kind` |
| 7 | 工作流可加载 | §4.3 静态验证 + 注册表干跑 | JSON 解析通过；class_type 全在 comfy-core；`resolve_workflow_path` 命中 `workflows.local/`；`_validate_references` 通过 |
| 8 | 新档声明 | 读 `models.local.yaml` 的 `yue2-cover` | capabilities 双项；`audios` 长度 1；`output_node` 为 SaveAudioAdvanced；`params.mode` 默认 `melody` 且仅绑 `SheetSage2AudioToABC` |
| 9 | `yue2-3b` 未改 | 对照 T1 前快照 | `models.yaml`/`models.local.yaml` 的 `yue2-3b` 条目 diff 为空；capabilities 仍 `[text-to-music]` |
| 10 | 禁区未动 | `git status`（本仓 + RoundAbout） | 本仓仅 `mmd_weights.yaml` + `.collab/`；`media_profile.py`/`split_rules.py`/`gateway_tiers.yaml`/`README.md` 无 diff |
| 11 | `ref_capability`/`max_slots` 未引入 | grep | 两词在全部改动文件中零命中 |

---

## 7. 票拆分与施工顺序

**三票串行**，不合一：拉取裁定（PULL/ADOPT/DEGRADE）会改写 T3 写集；下载是长时外部 IO，不应阻塞摊平起草；三票写域互不重叠（git 状态 / 权重+索引 / `.local` 注册面）。

| 票 | 内容 | 写域 | 前置 |
|---|---|---|---|
| T1 `SHEETSAGE2-PULL` | §1 全流程：保全、fetch、diff 闸、ff 合并或降级、语义重读 | RoundAbout git 状态 | 无 |
| T2 `SHEETSAGE2-DL` | §3 下载验真 + `weights.yaml` + `mmd_weights.yaml` | `models/audio_encoders/`、RoundAbout `weights.yaml`（工作树）、本仓 `mmd_weights.yaml` | T1 裁定（ADOPT 时跳过已有的 `weights.yaml` 条目） |
| T3 `SHEETSAGE2-REG` | §4 摊平 + §5 新档 + §4.3 验证 | RoundAbout `workflows.local/`、`models.local.yaml` | T1 裁定（基）+ T2 完成（权重在位，验证用） |

T3 可在 T2 期间起草摊平 JSON（源模板稳定），**落盘须等 T1 裁定**；ADOPT 分支下 T3 缩减为核验 + 补缺裁定。

**施工前置守卫汇总**：拉取前 `git status` 现读（§1.1）；下载前磁盘 ≥ 3 GiB 现读（§3.2）；上游 HEAD 执行时 `ls-remote` 现读（不采信调查件旧值）。

## 8. 显式不做

- 不发明 `ref_capability` / `audio.max_slots` 字段（代码面零命中，用户原话字段名不落地）；
- 不改 `media_profile.py` / `split_rules.py` / `gateway_tiers.yaml`（cover 复用 `YuE2GenerateMusic` 既有剖面与 `AR_TE_CLASSES`，调查件 §6）；
- 不改 `yue2-3b`；不编辑 RoundAbout `README.md`；不做 GPU 生成运行；不推送任何 RoundAbout 侧改动。

---

投递前对账：本件未引用 claim-commitment-governance claim-register 实例件内主张（无对账槽行可查），登记此例外随件。

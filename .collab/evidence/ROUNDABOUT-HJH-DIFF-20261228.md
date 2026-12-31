# 只读定谳：RoundAbout HJH-AILab（`b` remote）fetch+diff

调查席：comfy-upgrade-registry-invest（工程师席·只读调查席）
调查日：2026-12-28
仓：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout`（独立 git 仓）
纪律：本轮放行 `git fetch`（仅拉取远端对象到 FETCH_HEAD / remote-tracking ref，不动工作区与 HEAD）；零 commit/push/pull/checkout/reset/stash、零重启/杀进程、零 prompt 提交。唯一写入为本报告。

## 首行结论

- **领先提交数：2 个**（`aa3deb9` 2026-12-15、`bcc79aa` 2026-12-24），本地 HEAD `291af8b…` 是 `b/main` 的祖先（fast-forward 可达）。fetch 后 `FETCH_HEAD`/`b/main` = `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`，与上轮绕代理 ls-remote 读数一致。`origin`（0c0）fetch 后 `origin/main` 仍 = `291af8b…`，**0c0 面无新领先**。
- **注册表条目增删：纯新增 3 个 music 模型，零删除。** `models.yaml` diff 仅一处 hunk（+272 行）：`ace-step-1.5-turbo`（text2music）、`ace-step-1.5-turbo-ref`（参考音频 text2music）、`yue2-3b`（YuE2 3B text2music）。删除行零。`models.local.yaml` 远端未触碰（gitignored，本机文件）。同步后须经网关 `POST /comfy/admin/registry-sync` 强制重读（文件落位后）。
- **`nodes.py` 冲突判定：零冲突。** 远端 2 提交均未触碰 `nodes.py`（`git log --name-only` 与 `diff --name-only` 均零命中），本地未提交 SaveScalarProbe 增量（+36 行）与远端 diff 完全不重叠，pull 后本地增量保留。
- **`gateway/registry.py`：有改动（+41/−约10 行）。** 新增 `music` 模式支持：`KNOWN_PARAMS` 增 `lyrics`/`tags`/`max_duration`，`ModelSpec.is_music` 属性，mode 校验集扩 `music`，`_normalize_references`/`_validate_references` 的 slots 计数放宽为 images/audios 按类别计数。另 `gateway/handlers.py`/`pipeline.py`/`schemas.py`/`routes.py`/`toolinfo.py` 增 text2music 流水线与 `POST /v1/audio/music` 路由，`mcp_server.py` 增音乐工具，`weights.yaml` +27 行。
- **处置建议：`git stash push`（仅 models.yaml 与 nodes.py 两个跟踪文件，untracked 备份/workflow 不动）→ `git pull b main`（fast-forward）→ `git stash pop`，预期零冲突；然后经 8080 `registry-sync` 下达重读。** 详见 §④。只评估不执行。

## ① fetch 执行与哈希核对

- 首次在错误目录（工作区根）执行 `git fetch b` 失败：`fatal: 'b' does not appear to be a git repository`（已如实登记，系执行目录失误，非远端问题）。
- 在 RoundAbout 仓内绕代理 `git -c http.proxy= -c https.proxy= fetch b` 首次：`Recv failure: Connection was reset`（exit 128）；**重试成功**（exit 0），`FETCH_HEAD` = `f06e4c7ffde976afdb4e24fa88eaba7e146cd64d`（fetch 的默认 refspec 指向 `b/HEAD`/`b/main` 的分支提示？——实际读数：`rev-parse FETCH_HEAD b/main` 输出第一行 `f06e4c7…`（FETCH_HEAD）、第二行 `bcc79aa…`（b/main））。`f06e4c7…` 为 `b/feature/v1` 与标签 `v1` 的哈希（上轮 ls-remote 已读），FETCH_HEAD 指向 fetch 协商的分支提示面；**`b/main` = `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`，与 ls-remote 读数逐字一致**。
- `git fetch origin`（绕代理）成功：`FETCH_HEAD` / `origin/main` / `HEAD` 三者同为 `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`，确认 **0c0 面无新领先**。

## ② 领先清单（`291af8b..bcc79aa`，2 个提交）

| 提交 | 日期 | 标题 | 作者 | 规模 |
|---|---|---|---|---|
| `aa3deb9` | 2026-12-15 10:32:58 +0800 | `update` | zhangchunsheng | 16 文件，+723/−37 |
| `bcc79aa` | 2026-12-24 20:01:22 +0800 | `update` | zhangchunsheng | 9 文件，+590/−17 |

合计：18 文件，+1,306/−47。`merge-base --is-ancestor 291af8b bcc79aa` = yes（fast-forward）。

**关键文件触碰点名**（`git diff --name-only` 区间）：

- `models.yaml`：**两个提交均触碰**（`aa3deb9` +165 行、`bcc79aa` +107 行）。
- `gateway/registry.py`：**两个提交均触碰**（`aa3deb9` +22/−约2、`bcc79aa` +19/−约1）。
- `nodes.py`：**未触碰**（两个提交均零命中）。
- `models.local.yaml`：**未触碰**（gitignored，远端无此文件）。
- 其余：`gateway/handlers.py`、`gateway/pipeline.py`（+211）、`gateway/schemas.py`、`gateway/routes.py`、`gateway/toolinfo.py`、`mcp_server.py`、`API.md`、`README.md`、`WORKFLOWS.md`、`pyproject.toml`、`tests/test_music_reference.py`（新增 162 行）、`tests/test_mcp_default_on.py`、`tests/test_toolinfo.py`、`tests/test_weights_index.py`、`weights.yaml`、`workflows/audio_ace_step_music_ref.json`（新增 222 行）。

## ③ 内容 diff 定谳

### 3.1 `models.yaml`（纯新增，零删除）

区间 diff 仅一处 hunk：`@@ -773,0 +774,272 @@ models:`，新增 3 个模型条目（删除行计数为 0，唯一 `^-` 行是 `---` 文件头）：

| 模型 id | workflow | mode | timeout | aliases |
|---|---|---|---|---|
| `ace-step-1.5-turbo` | `audio_ace_step_music.json` | music | 1800 | ace-step、ace-step-turbo、ace15-turbo、ace-step-1.5、text2music |
| `ace-step-1.5-turbo-ref` | `audio_ace_step_music_ref.json` | music | 1800 | ace-step-ref、ace15-turbo-ref、ace-step-1.5-ref |
| `yue2-3b` | `audio_yue2_text2music.json` | music | 3600 | yue2、yue、yue-2 |

条目含 `capabilities: text-to-music`（ref 档另有 `audio-to-music`）、`params`、`bindings`、`output_node`（ace 档 `'107'`、yue2 `'10'`）等完整声明。**本地脏面条目 `utility-seedvr2-upscale-video` 在远端 `bcc79aa:models.yaml` 中不存在**（`git show` grep 零命中），说明该条目是本机独有增量，pull 不会覆盖它（但见 §④ 的 merge 位置问题）。

### 3.2 `nodes.py`（零改动）

远端区间 `diff --name-only` 零命中 `nodes.py`。本地未提交增量（`git diff -- nodes.py`，+36 行：`SaveScalarProbe` 类 + `NODE_CLASS_MAPPINGS`/`NODE_DISPLAY_NAME_MAPPINGS` 两处注册）落点在文件约 293~338 行邻域；远端无同文件 diff，**零重叠、零冲突**。

### 3.3 `gateway/registry.py`（music 模式支持，+41/−约10 行）

- `KNOWN_PARAMS`（`:77`）新增音乐档白名单：`lyrics`（歌词，空=纯音乐）、`tags`（`prompt` 的 ACE-Step 节点别名）、`max_duration`（YuE2 时长上限，与 `duration` 区分）。
- `ModelSpec` 增 `is_music` 属性（`:274`，`mode == "music"`）；mode 注释与校验集扩 `{"image", "video", "audio", "music"}`（`:512`）。
- `_normalize_references`（`:779`）与 `_validate_references`（`:889`）的 `slots` 计数放宽：按 `images` 有无决定对应 `images` 或 `audios` 类别计数（ACE-Step 音频参考链），混用时仍只按 images 计。
- 文件权限位变化 `100644 → 100755`（无内容含义）。

### 3.4 音乐腿配套面（附带定谳）

`gateway/handlers.py` 增 `generate_music_tracked` / `music_generations` / `_run_music_task`，`images_generations` 按 `spec.is_music` 分流；`gateway/routes.py` 增 `POST /v1/audio/music`；`gateway/schemas.py` 增音乐请求/响应 schema；`gateway/pipeline.py` 增 `generate_music`（+211 行）；`weights.yaml` +27 行（ace/yue2 权重登记）；`tests/test_music_reference.py` 新增 162 行。同步后 text2music 档经网关可达，须以实跑验证（本轮只读未跑）。

## ④ 本地脏面冲突预判与处置形制

### 4.1 冲突预判

| 本地脏面 | 远端区间 diff | 判定 |
|---|---|---|
| `models.yaml` +23 行：新增 `utility-seedvr2-upscale-video`，落点 `@@ -102,6 +102,29 @@`（`utility-seedvr2-upscale` 条目之后、`utility-sam3-segment` 之前） | 远端仅一处 hunk `@@ -773,0 +774,272 @@`（文件尾部追加 3 个 music 模型），与本地落点相距 670+ 行 | **无冲突**（不同区域、不同条目；merge 时本地条目保留在 102 行邻域，远端条目追加在文件尾）。远端 `bcc79aa:models.yaml` 不含本地条目，stash pop 时 git 以三方合并干净落地 |
| `nodes.py` +36 行：`SaveScalarProbe` 类与两处注册（293~338 行邻域） | 远端零触碰 `nodes.py` | **零冲突** |
| 未跟踪文件：`models.local.yaml.bak-*`、`models.yaml.bak-TK-WS-1`、5 个 `workflows/*.json` | 远端新增 `workflows/audio_ace_step_music_ref.json`（跟踪文件）；本地未跟踪 workflow 文件名与远端新增文件名无重叠 | **无冲突**（untracked 不参与 merge；但注意本地未跟踪 `workflows/video_seedvr2_upscale.json` 是 `utility-seedvr2-upscale-video` 条目的工作流载体，stash 只 stash 跟踪文件时它保留在工作区，pull 后仍在位） |

### 4.2 处置形制建议（只评估，不执行）

1. `git stash push -m "pre-b-sync-20261228" -- models.yaml nodes.py`——只 stash 两个跟踪脏文件；untracked 备份与 workflow 文件不动。
2. `git pull b main`——fast-forward（本地 HEAD 为祖先），工作区干净可直接拉。
3. `git stash pop`——预期零冲突；若 pop 报错（预期不会），以三方合并核对 102 行邻域与 774 行邻域两处 hunk 互不干扰。
4. 同步后经网关 `POST /comfy/admin/registry-sync` 下达重读（body 形制 `{"registry_version": <新版本>, "instances": [...]}`，版本词典序须高于最高受理版；该接口零写文件、只强制重读落位后的 `models.yaml`，见上轮报告 §⑤）。
5. 重启宿主（1101/2001/3001 共享源码树，RoundAbout 为 custom_node，拉取后须重启宿主生效）并以一笔 text2music 实跑验证 ace-step/yue2 档可达。
6. `origin`（0c0）面无领先，无需同步；后续同步基准切换为 `b`（HJH-AILab）。

## ⑤ 未证项清单

1. `b/feature/v1`（`f06e4c7…`，标签 `v1`）与 `b/main` 的关系——本轮未核该分支内容是否领先/落后于 main，未证（同步基准为 main，用户裁定）。
2. 同步后 text2music 档的实机可达性（ace-step/yue2 权重是否已落位、comfy-core 内置节点是否在 0.44.2 上可用）——本轮只读未跑，未证。
3. `gateway/pipeline.py` +211 行的完整内容细节——本轮仅 grep 锚点核对，未逐行读，未证其内部实现正确性。
4. `pyproject.toml` +2/−1 行的具体变化——未读，未证。
5. `weights.yaml` +27 行的权重登记与本机权重落位是否匹配——未核，未证。
6. `stash pop` 的实际执行结果——本轮只评估未执行；理论上零冲突（区域不重叠已证），实际 pop 行为未证。

## ⑥ 交付自检

- 唯一写入：本报告 `.collab/evidence/ROUNDABOUT-HJH-DIFF-20261228.md`。
- 本轮执行了 `git fetch b`（重试一次成功）与 `git fetch origin`（成功），仅拉取远端对象到 FETCH_HEAD / remote-tracking ref；工作区与 HEAD 未动（fetch 后 `HEAD` 仍 `291af8b…`，`git status` 脏面未变）。零 commit/push/pull/checkout/reset/stash、零重启/杀进程、零 prompt 提交。

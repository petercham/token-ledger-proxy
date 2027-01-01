# SHEETSAGE2-T1 回流件：RoundAbout 拉取上游并保全本地改动

- 票：T1 `SHEETSAGE2-PULL`（设计：`.collab/architect/SHEETSAGE2-ALIGN-20270101.md` §1）
- 席位：工程席（sheetsage-t1）
- 日期：2027-01-01
- 写域：仅 `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout` 一个 git 仓；回执除外，未改动该仓外任何文件。未向任何远端 push。
- 回流类型：**完成**（PULL 分支：diff 闸通过 → `--ff-only` 合并 → 保全提交干净重放）

## 1. 拉取前现读（§1.1 守卫，全部执行时现读）

`git status --short` 全量输出：

```
 M models.yaml
 M nodes.py
?? models.local.yaml.bak-BREGSYNC-1217
?? models.local.yaml.bak-TK-PORT-1
?? models.yaml.bak-TK-WS-1
?? workflows/audio_minimax_music_3.json
?? workflows/video_minimax_h3_edit_teacache.json
?? workflows/video_minimax_h3_int8.json
?? workflows/video_minimax_h3_veda.json
?? workflows/video_seedvr2_upscale.json
```

- HEAD：`bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`，`2026-12-24 20:01:22 +0800 update` —— 与预期一致。
- 未提交改动规模：`git diff --stat` = `models.yaml +23`、`nodes.py +36`，纯增行（`2 files changed, 59 insertions(+)`）。
- 远端名：`b` = `https://github.com/HJH-AILab/ComfyUI-Roundabout`；`origin` = `https://github.com/0c0/ComfyUI-Roundabout` —— 与预期一致。
- 上游 HEAD 现读（`git ls-remote b HEAD` / `b main`，不采信调查件旧值）：`a538aaa39902a3e916d7df7bb6ee2628b572a305`。
- 守卫结论：与设计 §1.1 预期完全吻合（M 两件 + 5 个未跟踪 `workflows/*.json` + 3 个 `.bak-*`），未触发停手条件。

## 2. 保全（§1.2，不 stash、不直提 main）

1. `git switch -c preserve/prepull-20270101`（自 `bcc79aa` 起）。
2. 仅提交两枚已跟踪改动：`git add models.yaml nodes.py` 后提交。
   - **保全提交：`dc5159e444ef40c5ccd07df608705fdf4b5f34ac`**，`2027-01-01 16:54:49 +0800`，`preserve: local uncommitted changes pre-pull 20270101 (base bcc79aa)`；`models.yaml +23`、`nodes.py +36`（共 59 增行），与拉取前 diff 规模一致。
   - 身份说明：本仓与全局均无 `user.name`/`user.email` 配置，首次提交被 git 拒（Author identity unknown）。未写任何 config 文件，以单次 `-c user.name="token-ledger-proxy" -c user.email="ledger@local"` 内联身份提交（与邻仓 `token-ledger-proxy` 本地提交惯用身份一致），保全分支为本地-only、永不 push；后续 cherry-pick 同法内联。登记此例外。
3. 5 个未跟踪 `workflows/*.json` **移入** `workflows.local/_preserve-20270101/`（`git check-ignore` 确认 `workflows.local/` 由 `.gitignore:26` 忽略）。移前/移后 sha256 逐一吻合：

| 源 | 目的 | sha256（移前 = 移后） |
|---|---|---|
| `workflows/audio_minimax_music_3.json` | `workflows.local/_preserve-20270101/audio_minimax_music_3.json` | `acb8ed644e7d86cf8612f0ec2aca461d15cff7a9a055c90657090ad4b30e77c5` |
| `workflows/video_minimax_h3_edit_teacache.json` | `workflows.local/_preserve-20270101/video_minimax_h3_edit_teacache.json` | `4bfc9653ec65e05cc5e1fa4f40e5b0479371ff4331027f7f277e8107f529d6bd` |
| `workflows/video_minimax_h3_int8.json` | `workflows.local/_preserve-20270101/video_minimax_h3_int8.json` | `5475cf548eaaef507440a0438cfaf1cb569f20ef15e9ad7dd47ad200b9702c12` |
| `workflows/video_minimax_h3_veda.json` | `workflows.local/_preserve-20270101/video_minimax_h3_veda.json` | `5bee2d89f210184a93fbab58c8afa3216a84ea9cb205a6f7a8d0f1683175af1f` |
| `workflows/video_seedvr2_upscale.json` | `workflows.local/_preserve-20270101/video_seedvr2_upscale.json` | `d142653dce338eda84473d63cfb74193510c1a814f9274a7e42aee35d1327968` |

4. 3 个 `.bak-*`（`models.local.yaml.bak-BREGSYNC-1217`、`models.local.yaml.bak-TK-PORT-1`、`models.yaml.bak-TK-WS-1`）原地不动，未提交、未删除。
5. `git switch main`：main 回到 `bcc79aa`，无已跟踪改动（仅 3 个 `.bak-*` 未跟踪残留，系设计明定原地不动）。

## 3. 合并前 diff 闸（§1.3，`git fetch b --prune` 后、merge 前判定）

fetch 结果：`bcc79aa..a538aaa main -> b/main`，`b/main` 现读 `a538aaa39902a3e916d7df7bb6ee2628b572a305`（`2026-12-31 20:04:05 +0800 update`）。

| 闸项 | 读数 | 阈值 | 结果 |
|---|---|---|---|
| 提交数 `rev-list --count bcc79aa..b/main` | **1**（仅 `a538aaa update`） | > 10 降级 | 未触发 |
| 变更文件数 | **5** | > 30 降级 | 未触发 |
| 增删行合计 | **276**（273 insertions + 3 deletions） | > 1500 降级 | 未触发 |
| `gateway/registry.py`、`gateway/config.py`、`gateway/weights.py`、`gateway/mcp_server.py` | 四文件 diff **全空** | 任一被改即降级 | 未触发 |
| `models.yaml` 中 `yue2-3b` / `ace-step-1.5-turbo-ref` 条目 | diff 仅新增 `flux3-klein-t2i` / `flux3-klein-image-edit` 两档，上述两条目零触动 | 被改即降级 | 未触发 |
| `workflows/audio_yue2_text2music.json` | 不在 name-only 清单，未改 | 被改即降级 | 未触发 |
| `--ff-only` 可行性 | `git merge-base --is-ancestor bcc79aa b/main` 成立 | 不可能即降级 | 可行 |

变更文件清单（`bcc79aa..b/main`）：`README.md`（+12/−3）、`models.yaml`（+79）、`weights.yaml`（+10，仅 flux3 权重两条）、`workflows/image_flux3_klein_image_edit.json`（新增）、`workflows/image_flux3_klein_t2i.json`（新增）。

**diff 闸结论：无降级触发 → 不降级，进入 PULL 分支。**

## 4. 合并与保全重放

1. `git merge --ff-only b/main`：Fast-forward，`bcc79aa..a538aaa`，5 文件、273 增 / 3 删。合并后 HEAD = `a538aaa39902a3e916d7df7bb6ee2628b572a305`。
2. `git cherry-pick dc5159e444ef40c5ccd07df608705fdf4b5f34ac`：**干净重放，无冲突**（`Auto-merging models.yaml`，`models.yaml +23`、`nodes.py +36`）。
   - **最终 HEAD：`0560e001b63e103ede42dd5bbefccad61fcf2152`**（`2027-01-01 16:55:09 +0800`），即上游 HEAD + 1 保全重放提交。
   - 保全分支 `preserve/prepull-20270101` 原样保留（`dc5159e`），本地-only。

## 5. 合并后复核（§1.4）

- `git diff bcc79aa..HEAD --stat`：6 文件，332 增 / 3 删（上游 5 文件 + 保全重放 `models.yaml +23` / `nodes.py +36`）。
- `gateway/registry.py`：`resolve_workflow_path`（行 97）仍 local 优先（`local_dir` 命中即用、未命中回落 `workflows_dir`）；`_normalize_references` / `_validate_references` 仍以 `audios` 长度计槽（行 779–889 段 `audios` 槽处理在位）。
- `gateway/weights.py`：`INDEX_FILE = BASE_DIR / "weights.yaml"`（行 30）仍为根 `weights.yaml`；`download_url` / `download_command` 镜像默认仍 hf-mirror（行 121–140）。
- `models.yaml`：`yue2-3b`（行 1066）仍 `workflow: audio_yue2_text2music.json`、`capabilities: [text-to-music]`、`output_node: '10'`、`timeout: 3600`。
- 保全内容在位：HEAD `models.yaml` 行 105 `utility-seedvr2-upscale-video`；HEAD `nodes.py` 行 293 `SaveScalarProbe`（类定义 / `NODE_CLASS_MAPPINGS` / `NODE_DISPLAY_NAME_MAPPINGS` 三处均在）。

## 6. ADOPT / BUILD 判读：**BUILD**

依据（上游 `b/main` = `a538aaa` 与本地合并后 HEAD 双查）：

- `git ls-tree -r b/main -- workflows/`：无 `audio_yue2_music_cover.json`（仅有 `audio_yue2_text2music.json` 等 16 件）；合并后 HEAD `workflows/` 同样无 cover 工作流。
- `b/main:models.yaml` grep `yue2-cover` / `yue2_cover` / `music_cover`：仅命中一行无关注释（行 950，`is_covers` 语境），**无 `yue2-cover` 注册条目**；HEAD `models.yaml` 同样无此三词。
- `b/main:weights.yaml` 与 HEAD `weights.yaml`：无 `sheetsage` / `music_cover` 条目。
- 本地 `bcc79aa` 基线与工作树 `models.local.yaml`（59,355 字节，2026-12-17，T1 未触动）：无 `yue2-cover` / `music_cover` / `sheetsage`；`workflows.local/` 无 cover 文件（仅 `_preserve-20270101/` 五件）。

结论：上游未含 cover → **BUILD**（T3 按设计 §4 摊平 + §5 新档施工，不降级为核验）。

## 7. 未推核验与最终状态

- 未执行任何 `git push`。`git ls-remote b main` 仍为 `a538aaa39902a3e916d7df7bb6ee2628b572a305`；`git ls-remote origin main` 仍为 `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`。保全分支与重放提交均未出现在任一远端。
- 备注：`main` 相对 `origin/main`（0c0 fork 线）原已 ahead 2（拉取前现读即然），拉取 + 重放后为 ahead 4，系既有分叉 + 本票本地提交所致，非本票推导；`origin` 不在 T1 写域内，未做任何处置。

最终 `git status --short`（`main` @ `0560e00`）：

```
?? models.local.yaml.bak-BREGSYNC-1217
?? models.local.yaml.bak-TK-PORT-1
?? models.yaml.bak-TK-WS-1
```

即：无已跟踪改动、无暂存内容；仅剩设计明定原地不动的 3 个未跟踪 `.bak-*`。`git log --oneline -3`：`0560e00 preserve…` ← `a538aaa update` ← `bcc79aa update`。本地分支：`main 0560e00`、`preserve/prepull-20270101 dc5159e`。

## 8. 对下游票的交接

- T2（下载/登记）：基 = `0560e00`（上游 `a538aaa` + 保全重放）；上游 `weights.yaml` 无 sheetsage 条目，T2 需按设计 §3.4 追加。
- T3（注册/摊平）：判 BUILD，落 `workflows.local/audio_yue2_music_cover.json` + `models.local.yaml` 的 `yue2-cover` 档；`yue2-3b` 在 HEAD `models.yaml:1066`、工作树 `models.local.yaml:389` 两处均在，零改动。
- 无跟进票需求（cherry-pick 无冲突，未触发降级）。

投递前对账：本回执未引用 claim-commitment-governance claim-register 实例件内主张（无对账槽行可查），登记此例外随件。

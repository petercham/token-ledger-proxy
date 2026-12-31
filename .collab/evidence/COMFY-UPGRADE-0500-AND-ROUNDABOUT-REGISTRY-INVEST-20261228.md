# 只读调查：ComfyUI 升级 0.50.0 与 RoundAbout 远端注册表更新

调查席：comfy-upgrade-registry-invest（工程师席·只读调查席）
调查日：2026-12-28
工作区：`C:\Work\Projects\token-ledger-proxy`（网关仓）
宿主仓：`C:\Work\ComfyUI-cu130\ComfyUI`
RoundAbout 插件目录：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\`
纪律：全程只读——零改任何文件、零重启/杀进程、零提交 prompt、零 git 写操作（无 commit/push/pull/checkout/reset；无 fetch；远端面只用 `git ls-remote`）。全部结论独立现读核对，未转述任何旧回执当证据。唯一写入为本报告。

## 首行结论

- **ComfyUI 升级 0.50.0**：本地现势 **v0.44.2**（`e6515b16ed360b01bd6548bffaca193f88f181fb`，2026-11-06），**远端 v0.50.0 标签已证存在**（ls-remote 读到 `908b255d84823bcd8449ce149bdd1ef3706a6490 refs/tags/v0.50.0`，本地标签同哈希）。代差 **344 个提交**（HEAD..v0.50.0），跨 0.44.2 → 0.50.0 共 22 个发布标签。可执行性判定：**有条件可执行**——目标标签已在本地与远端双证，但升级不是干净 fast-forward：本地分支与 `origin/master` 已分叉（本地独有 11 提交 + 工作区 5 文件未提交改动），且上游在该区间内触碰了全部 5 个本地脏文件。**阻塞项**：①本地 11 提交处置未定（它们已是 v0.44.2 发版史的一部分，见 §1.3）；②5 个脏文件（`main.py` / `server.py` / `comfy/sd.py` / `comfy/pinned_memory.py` / `comfy_extras/nodes_cond.py`）必须先 stash/备份/合并，不得 checkout 覆盖；③ComfyUI 仓升级**不覆盖** RoundAbout（宿主仓 `git ls-files custom_nodes/ComfyUI-Roundabout` 零命中＝独立仓，见 §1.3），SaveScalarProbe 风险来自 RoundAbout 自身 pull，须与本升级分票处置。
- **RoundAbout 远端注册表更新**：本地 HEAD `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`（2026-11-24，`chore: manifest 同步 h3-playbook 2.8.2`），`origin`（`https://github.com/0c0/ComfyUI-Roundabout`）远端 `HEAD` 与 `refs/heads/main` ls-remote 读数**同为 `291af8b…`**＝远端**未领先**，本地与远端哈希相等。可执行性判定：**当前无可同步的远端领先**——"远端 git 已经更新了注册表"在本机可达的 origin 面上**未证**（哈希无差）；`b` remote（`https://github.com/HJH-AILab/ComfyUI-Roundabout`）两次 ls-remote 均网络失败（curl 28/Recv failure），其领先与否**未证**。**阻塞项**：①`models.yaml` + `nodes.py` 本地未提交改动（59 行新增，含 SaveScalarProbe 注册）须先处置，pull 会冲突/覆盖；②注册表内容差异在不 fetch 前提下无法 diff，须先 fetch+diff 再决定 pull 还是经网关同步接口下达。网关侧 `POST /comfy/admin/registry-sync` handler 已在岗（`split_gateway.py:7401` 定义、`:7652` 路由注册），形制为**指令受理腿**（只带版本+实例范围、零写注册表文件、零转存内容），可用于"文件已落位后强制重读"环节，但不替代 git 同步本身。

## ① ComfyUI 现势与定制面清单

### 1.1 仓现势（现读）

| 面 | 读数 |
|---|---|
| 分支 | `master` |
| HEAD | `e6515b16ed360b01bd6548bffaca193f88f181fb`，2026-11-06 20:37:56 +0000，`ComfyUI v0.44.2`（与线索一致，独立复核确认） |
| `git describe --tags` | `v0.44.2` |
| remote | `origin https://github.com/comfyanonymous/ComfyUI.git`（fetch/push） |
| 与 `origin/master` 分叉 | 本地独有 **11** 个提交，`origin/master` 独有 **358** 个提交 |
| `origin/master` 本地缓存 HEAD | `798b234e81e0ef4de497c88937c9bacc536d6986`，2026-12-28，`Bump comfyui-frontend-package to 1.62.4 (#18692)`（注意：此为本地已缓存的远端引用，未在本调查中 fetch，反映上次同步时的远端状态） |

### 1.2 版本代差与远端可达性

- 本地标签序列（`git tag --list 'v0.*' --sort=-v:refname` 前 20）：`v0.50.0, v0.49.3, v0.49.2, v0.49.1, v0.49.0, v0.48.2, v0.48.1, v0.48.0, v0.47.5, v0.47.4, v0.47.3, v0.47.2, v0.47.1, v0.47.0, v0.46.4, v0.46.3, v0.46.2, v0.46.1, v0.46.0, v0.45.6`——**本地已有 `v0.50.0` 标签**（非缺失），其提交为 `908b255d84823bcd8449ce149bdd1ef3706a6490`（2026-12-22 15:09:13 -0500，`ComfyUI v0.50.0`，轻量标签）。
- 代差：`HEAD..v0.50.0` = **344 个提交**；`v0.50.0` 已在本地缓存的 `origin/master` 内（`merge-base --is-ancestor v0.50.0 origin/master` = yes）。HEAD 与 v0.50.0 互不为祖先（HEAD 是发版后分叉的本地史，见下）。
- 远端可达性：`git ls-remote --tags … 'v0.50.0'` 成功读到 `908b255d84823bcd8449ce149bdd1ef3706a6490 refs/tags/v0.50.0`，与本地标签哈希一致。`git ls-remote 'v0.50*'` 首次尝试网络重置（curl 56，exit 128），第二次精确标签查询成功。结论：**远端 v0.50.0 存在已证**。

### 1.3 本地定制面（升级 pull 时可能被覆盖/冲突）

**A. 本地独有 11 提交**（`origin/master..HEAD`，均为 2026-11-04~11-07 的上游发版史内容，非本地定制代码）：
`e6515b16e` v0.44.2、`b0fa7a564` ByteDance Seedance 2.5 4K、`49b61c3cd` v0.44.1、`c28e2c68c` workflow templates v0.11.103、`0d44271b2` Gemini Omni Flash 1.2、`4f9088320` Qwen Image → Comfy Router、`5a6d2b5e6` OpenAI GPT Image 2.6、`efb201b43` Kling 4.0 Flash、`d4035aa1a` Tencent HY LLM、`685c49b90` Pika Soundtrack/SFX/Music、`011783a80` Pika H3 Flex。处置要点：这些提交已包含在 v0.50.0 的祖先链上（上游发版史），升级形制应为**重置/合并到 v0.50.0 标签**而非 pull 续写本地史；但"重置本地 11 提交"须主理人显式裁定（属 git 写操作，本调查未执行）。

**B. 工作区未提交改动（5 文件，+87/−9）**——全部为本机定制，均被上游 HEAD..v0.50.0 区间触碰（`git diff --name-only HEAD..v0.50.0` 五文件全命中），**直接 pull/checkout 必冲突或丢失**：

| 文件 | diff 规模 | 说明 |
|---|---|---|
| `comfy/pinned_memory.py` | +19/−2 | RAM 定制（见同名 `.bak-ram43b` 备份） |
| `comfy/sd.py` | +3/−1 | RAM 定制（`.bak-ram35`） |
| `comfy_extras/nodes_cond.py` | +40/−4 | conditioning 定制（`.bak-nested`） |
| `main.py` | +19/0 | 启动/运行定制（`.bak-ram34`） |
| `server.py` | +15/−2 | 服务器定制 |

未跟踪文件：`.scratch/weights-music/dl.sh`、`2.0.0`、`480p`（内容未读，命名疑似临时/误落物）、`comfy/pinned_memory.py.bak-ram43b`、`comfy/sd.py.bak-ram35`、`comfy_extras/nodes_cond.py.bak-nested`、`main.py.bak-ram34`。升级前须逐文件三方合并或先备份+stash；`.bak-*` 备份文件已在位，可作回退锚。

**C. RoundAbout 与宿主仓关系**：宿主仓 `git ls-files "custom_nodes/ComfyUI-Roundabout"` **零命中**——RoundAbout 是**独立 git 仓**（其目录内 `.git` 存在，见 §3），宿主仓升级（pull/reset 到 v0.50.0）**不会触碰** `custom_nodes/ComfyUI-Roundabout/`。因此 SaveScalarProbe（`nodes.py:293` 类定义、`:331` NODE_CLASS_MAPPINGS 注册、`:338` 显示名映射）不在 ComfyUI 升级覆盖面内；其丢失风险只来自 RoundAbout 仓自身的 pull（§3.1 脏面）。注：`nodes.py` 与 `models.yaml` 均已 git 跟踪（`ls-files --error-unmatch` 命中），SaveScalarProbe 是**未提交的本地增量**（`git diff -- nodes.py` 显示 +36 行新增类与两处注册行），不是已提交内容。

### 1.4 venv 与启动脚本现势（只读摘录）

宿主根 `C:\Work\ComfyUI-cu130\` 现有 venv：`venv_cu130_sm89`（RTX 4090 / sm89）、`venv_cu130_sm120`（Pro5000 / sm120）；无其他 venv 目录。

| 启动脚本 | venv | 端口 | 关键参数 |
|---|---|---|---|
| `start_comfyui.bat`（1101 D 段） | `venv_cu130_sm89` | 1101 | `--listen 127.0.0.1 --port 1101 --auto-launch --preview-method auto --cuda-malloc --use-ck-attention`；GPU 按 UUID 锁定 RTX 4090 单卡；`--highvram` 与 `--vram-headroom` 均已移除（脚本注释 2026-11-30/12-01 记载） |
| `start_comfyui_tv.bat`（2001 T 段） | `venv_cu130_sm120` | 2001 | 同上基础参数 + `--vram-headroom 12` |
| `start_comfyui_vae.bat`（3001 V 段） | `venv_cu130_sm120` | 3001 | 同上基础参数 + `--highvram --vram-headroom 12` |
| `start_comfyui_pro5000_dit.bat`（1001，备用 D 段） | `venv_cu130_sm120` | 1001 | 同上基础参数 + `--vram-headroom 2` |

四脚本均以 `main.py` 为入口，经 `service_guard.py`（`C:\Work\LLM\Strata\usage\service_guard.py`）`run` 包装 + `stdio_tee.py` 持久化控制台日志。venv 本身不受源码升级影响（torch 等依赖面未在本调查核查，见未证项）。

## ② 升级风险与建议形制（只评估，不执行）

### 2.1 变更量与 API 变化面（本地可达范围核查）

- `HEAD..v0.50.0` 变更量：**349 个文件，+45,908 / −7,942 行**。
- 本地 `git log` grep 核查：无 `breaking` 命中；`deprecat` 命中 2 条（均为 Partner Nodes / API 前缀警告类，非核心 API 移除）；`remove` 命中 10 条（多为 Partner Nodes 与冗余代码清理）。仓内**无 CHANGELOG/RELEASE/NEWS/HISTORY 文件**（`ls | grep -iE` 零命中）。结论：**核心 API 破坏性变化未证**——本地可达证据不足以断言"无破坏"或"有破坏"，升级后须以实跑验证（§2.3）兜底，不得外推。
- 关键被触碰面：本地 5 个脏文件全部在上游区间内被改动，合并冲突面 = 5/5；`main.py`/`server.py` 的本地定制（+19/+15 行）与上游对启动/服务器逻辑的改动叠加，须逐行三方核对。
- 远端 `origin/master` 缓存 HEAD（2026-12-28）已领先 v0.50.0 标签（358 个提交含 v0.50.0 之后内容）——若升级目标定为"0.50.0"而非"最新 master"，形制应为**检出 v0.50.0 标签**（`908b255d…`），而非 pull master，避免引入 0.50.0 之后的未发布变化。

### 2.2 建议形制（供主理人裁定）

1. **停机范围**：宿主三实例（1101/2001/3001）共享同一源码树 `C:\Work\ComfyUI-cu130\ComfyUI`，任一源码切换都使三实例代码面不一致。形制建议：**三宿主全停**（不是只杀 8080 网关），停机窗口内完成 5 文件备份 + stash/合并 + 检出 v0.50.0，再逐段重启（1101 → 2001 → 3001）并逐段探活。1001 备用脚本不常驻，按需处理。
2. **脏面处置**：5 文件先 `git stash`（含 untracked `.bak-*` 单独归档）或手工三方合并；本地 11 提交因已含于 v0.50.0 祖先链，建议以"检出标签 + cherry-pick 核对（预期零独有内容）"收口，须主理人显式批准写操作。
3. **启动脚本**：四脚本参数面（端口/venv/headroom）无版本绑定证据，升级后**预期不改**；但须重启后核对控制台日志确认 `--vram-headroom` 等 flag 仍被新版 `main.py` 接受（flag 移除风险未证，见未证项）。
4. **RoundAbout 分票**：RoundAbout 独立仓不受宿主升级波及，SaveScalarProbe 的保护动作（先提交或 stash 其 nodes.py + models.yaml 脏面）应与 RoundAbout 同步票合并处置，不并入 ComfyUI 升级票。
5. **验证**：升级后三段逐段空队列探活 + 一笔分段实跑（D 段 1101）+ 一笔 T/V 段实跑，方可宣告完成；只换代码不实跑不算验收。

## ③ RoundAbout 仓与远端面

### 3.1 仓身份与本地现势

- `.git` 存在（`custom_nodes\ComfyUI-Roundabout\.git`，mtime 2026-12-28 03:44）＝**独立 git 仓**，宿主仓不跟踪。
- 分支 `main`，本地 HEAD `291af8bfb3a9fbc904512d7c13117f0ac33e3e05`（2026-11-24 10:50:26 +0800，`chore: manifest 同步 h3-playbook 2.8.2`，作者 0c0）。
- remotes：`origin https://github.com/0c0/ComfyUI-Roundabout`、`b https://github.com/HJH-AILab/ComfyUI-Roundabout`。
- 本地 `git status`：与 `origin/main` 本地缓存"up to date"；未提交改动 `models.yaml`（+23 行）与 `nodes.py`（+36 行，含 SaveScalarProbe）；未跟踪：`models.local.yaml.bak-BREGSYNC-1217`、`models.local.yaml.bak-TK-PORT-1`、`models.yaml.bak-TK-WS-1`、5 个 `workflows/*.json`（audio_minimax_music_3、video_minimax_h3_edit_teacache、video_minimax_h3_int8、video_minimax_h3_veda、video_seedvr2_upscale）。

### 3.2 远端面（ls-remote 只读）

- `origin`（0c0）：`git ls-remote origin HEAD` = `291af8bfb3a9fbc904512d7c13117f0ac33e3e05 HEAD`；`--heads` = 同哈希 `refs/heads/main`。**远端 HEAD = 本地 HEAD，零领先**。
- `b`（HJH-AILab）：两次 ls-remote 均失败——`curl 28 Failed to connect to github.com:443 after 21075 ms` 与 `Recv failure: Connection was reset`（exit 128）。其远端状态**未证**。
- 结论："RoundAbout 远端 git 已经更新了注册表"在本机可达的 origin 面上**未证**（哈希无差）；若更新在 `b` remote 或其他分支/标签上，本调查因网络失败未能证实。领先数量在不 fetch 前提下无法定谳。

## ④ 注册表文件面

| 文件 | mtime | 大小 | git 状态 |
|---|---|---|---|
| `models.yaml` | 2026-12-09 08:00 | 33,173 B | 已跟踪，**未提交改动 +23 行**（新增 `utility-seedvr2-upscale-video` 模型条目） |
| `models.local.yaml` | 2026-12-17 22:27 | 59,355 B | **gitignored**（`.gitignore:23`），本地本机扩展，`git log` 无记录；loader 注释（`gateway/registry.py:605-613`）明确"上游更新 models.yaml 永不覆盖它" |
| `models.local.yaml.example` | 2026-10-14 10:10 | 1,578 B | 已跟踪 |
| `gateway/registry.py` | 2026-10-22 10:50 | 41,162 B | 已跟踪；loader 面：读 `models.yaml`（默认 `Path("models.yaml")`，`:557`），合并可选 `models.local.yaml`（`:605`） |
| `models.yaml.bak-TK-WS-1` / `models.local.yaml.bak-*` | 2026-12-01 / 12-17 | — | 未跟踪备份 |

- 本地注册表文件最近提交（`git log --oneline -5 -- models.yaml models.local.yaml`）：`ffa15b3 fix(release): fetch 不通时远端一致性改标未验`、`9e898f0 update`、`5e68d98 feat(h3): turbo 未传 steps 时自动按 8 步跑`、`10abf30 feat(h3): turbo LoRA 升 v1.1 768p 并补 sigma shift 落点`、`6b67bdd feat(h3): hybrid 底模 / edit VPack / SelfLift lift, 分块模板兜底+highres_tiling 开关 (1.48.1)`。
- 远端注册表内容差异：**未证**（不 fetch 前提下无法 diff；origin 哈希与本地一致故 origin 面无内容差可言，`b` remote 未证）。

## ⑤ 网关同步面现状（只读）

网关仓 HEAD：`eb1f557b6c6d9f17f3adb7b44b0c52d3d475cd51`（2026-12-27）。

- `POST /comfy/admin/registry-sync` handler `h_admin_registry_sync` 定义于 `gateway/plugins/comfy_split/split_gateway.py:7401`，路由注册于 `:7652`（`app.router.add_post("/comfy/admin/registry-sync", h_admin_registry_sync)`）。
- 形制（docstring `:7402-7418`）：**同步指令受理腿**——只带 `{"registry_version": str, "instances": [str, ...]}`，受理后以 `(mtime_ns, size)` 守卫换代强制重读注册表文件；**零写注册表文件、零转存、零内容校验**（带内容键的体 400 `content_not_accepted`）；鉴权＝内核 key 闸 + handler 内 NASGateway UA ∧ 申报段 `sync_caller_ips` 精确 IPv4 合取硬门（403 `caller_not_pool_gateway`）；版本单调守卫（低于最高版 409 `stale_version`，等于最高版 200 幂等臂）。
- 适用性判定：**可用于本次同步的"文件落位后强制重读"环节**——前提是注册表文件已先经 git pull/fetch 落位到本地；该接口本身不执行 git 操作、不接收注册表内容，不能替代 RoundAbout 仓的 fetch/pull。若 origin 无领先（§3.2），则无可同步内容，本接口调用无意义；若 `b` remote 有更新，须先 fetch+diff 定谳后再决定走 git pull 还是经本接口下达重读指令。

## ⑥ 未证项清单

1. ComfyUI 0.44.2 → 0.50.0 是否有核心 API 破坏性变化——本地 `git log` grep 与仓内 changelog 面均未证实（无 CHANGELOG 文件；grep 命中均为 Partner Nodes/API 前缀警告类），未外推。
2. 上游 `main.py`/`server.py` 在该区间内是否移除了 `--vram-headroom`/`--cuda-malloc`/`--use-ck-attention` 等 flag——未核 diff 细节，启动脚本是否需改未证。
3. venv（torch 2.13+cu130）与 v0.50.0 的依赖兼容性——未核 `requirements.txt` 区间 diff，未证。
4. RoundAbout `b` remote（HJH-AILab）远端 HEAD/分支与注册表内容——两次 ls-remote 网络失败（curl 28 / Connection reset），未证；其领先与否、领先多少均未证。
5. RoundAbout 远端注册表内容与本地 `models.yaml` 的实际 diff——不 fetch 前提下无法 diff，未证；本报告对"远端已更新注册表"的断言仅限 origin 面哈希无差这一负证。
6. `2.0.0`、`480p` 两个未跟踪文件的内容与归属——未读，未证。
7. `origin/master` 缓存 HEAD（2026-12-28）是否仍为当前远端最新——本次未 fetch，缓存读数反映上次同步状态，未证。
8. 网关 `registry-sync` 接口的实机可用性（UA/IP 申报段配置在位与否）——仅静态代码核查，未调用（只读纪律），未证。
9. 本地 11 提交与 v0.50.0 祖先链的逐提交包含关系——仅以 `merge-base --is-ancestor` 互斥读数与提交主题核对，未逐提交 `git cherry` 定谳，未证。

## ⑦ 交付自检

- 唯一写入：本报告 `.collab/evidence/COMFY-UPGRADE-0500-AND-ROUNDABOUT-REGISTRY-INVEST-20261228.md`。
- 零 git 写操作、零 fetch、零重启/杀进程、零 prompt 提交。远端面仅 `git ls-remote`（ComfyUI origin 精确标签查询成功一次；RoundAbout origin 成功；HJH-AILab 两次失败已如实登记）。

# 只读调查：ComfyUI_Hjh_nodes 自定义节点安装面

调查席：comfy-upgrade-registry-invest（工程师席·只读调查席）
调查日：2026-12-28
工作区：`C:\Work\Projects\token-ledger-proxy`（网关仓）
宿主仓：`C:\Work\ComfyUI-cu130\ComfyUI`
纪律：全程只读——零改任何文件、零重启/杀进程、零 git 写操作、零 fetch/克隆；远端面只用 `git ls-remote` + WebFetch/WebSearch 现读。唯一写入为本报告。

## 首行结论

**仓身份/远端可达性：候选仓 `ComfyUI_Hjh_nodes` 在两个候选组织（HJH-AILab、0c0）下均不存在——已证。** `git -c http.proxy= -c https.proxy= ls-remote` 绕代理直连对 `https://github.com/HJH-AILab/ComfyUI_Hjh_nodes` 与 `https://github.com/0c0/ComfyUI_Hjh_nodes`（及 6 个拼写变体）均返回 `remote: Repository not found. fatal: repository '…' not found`（exit 128）；WebFetch 该 URL 返回 GitHub 404 页；WebSearch 两轮亦无该仓命中。HJH-AILab 组织公开仓库列表（WebFetch 现读，共 16 个、展示 10 个）中无任何含 `Hjh`/`HJH`/`nodes` 字样的 ComfyUI 节点仓——其 ComfyUI 节点仓实为 `ComfyUI_StableAnimator`、`ComfyUI_CosyVoice2`、`ComfyUI_Facefusion`、`ComfyUI_LatentSync`、`ComfyUI-Roundabout` 五枚。**已在位与否：本地未安装**——`custom_nodes/` 25 个条目无任何含 Hjh 字样目录，三仓（网关仓 + ComfyUI 仓 + RoundAbout 仓）grep `ComfyUI_Hjh` / `Hjh_nodes` 零命中，无任何引用方期望它提供节点/能力。**安装形制：无法执行**——无可克隆的远端仓。**版本兼容信号：无**——无 README、无版本下限/上限证据，与 ComfyUI 0.50.0 的耦合顺序因此**未证**（不得默认"先装后升"或"先升后装"）。**阻塞项**：须主理人/用户先确认正确仓库地址（组织 + 精确仓名，或私有仓授权/本地 zip 交付路径）；在地址未定谳前，本项不可施工。

## ① 本地在位性与引用面（现读）

### 1.1 `custom_nodes/` 现势清单

`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\` 共 25 个条目：

`ComfyUI-Drama3`、`ComfyUI-GGUF`、`ComfyUI-Impact-Pack`、`ComfyUI-IndexTTS-2.5`、`ComfyUI-IndexTTS-2.5.bak-TK-ENV2.disabled`、`ComfyUI-KJNodes`、`ComfyUI-MiniMaxH3-TeaCache`、`ComfyUI-RMBG`、`ComfyUI-Roundabout`、`ComfyUI-Spark-H3`、`ComfyUI-VideoHelperSuite`、`ComfyUI_Custom_Nodes_AlekPet`、`ComfyUI_IPAdapter_plus`、`ComfyUI_UltimateSDUpscale`、`Spark-VPack`、`TTS-Audio-Suite`、`Veda-on-ComfyUI`、`__pycache__`、`_triton_ptxas_warm.log`、`_triton_ptxas_warm.py`、`comfyui-SelfLift`、`comfyui-te-pinvalve`、`comfyui-vae-residency-anchor`、`comfyui_controlnet_aux`、`example_node.py.example`、`websocket_image_save.py`。

含 Hjh/HJH/hjh 字样目录 glob 全部零命中（exit 2）。**结论：本地未安装任何 Hjh 节点包。**

### 1.2 引用面 grep（谁引用它、期望什么能力）

| 检索仓 | 模式 | 结果 |
|---|---|---|
| 网关仓 `C:/Work/Projects/token-ledger-proxy` | `ComfyUI_Hjh\|Hjh_nodes\|HJH-AILab` | **零命中**（Grep 工具 + bash grep 双核） |
| ComfyUI 宿主仓（整仓，含 custom_nodes 除 RoundAbout 外） | 同上 | **零命中**（bash grep `ComfyUI_Hjh` / `Hjh_nodes` 全仓零命中） |
| RoundAbout 仓 | 同上 | 仅 `HJH-AILab` 命中（其 RoundAbout 自身的 pyproject/README/mcp_server/gateway/skills.py 中指向 HJH-AILab 的 Roundabout-skill、h3-playbook、qwen-image-prompt-writing 等 skill/仓库链接）；**无 `ComfyUI_Hjh` / `Hjh_nodes` 命中** |

**结论：三仓无任何引用方指望 `ComfyUI_Hjh_nodes` 提供节点或能力。** 它不在 RoundAbout `models.yaml` 的模型注册面、不在网关分段逻辑面。安装它是纯增量能力引入，无既有工作流/票件依赖。

## ② 仓身份与远端可达性

### 2.1 代理面与绕代理口径

本机环境 `HTTP_PROXY` / `HTTPS_PROXY` = `http://127.0.0.1:54030`（`env` 现读），git 全局配置无 proxy 项。对照实验：`git -c http.proxy= -c https.proxy= ls-remote https://github.com/HJH-AILab/ComfyUI-Roundabout HEAD` **成功**读到 `bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`（即上轮 `b` remote 经代理两次网络失败的仓，绕代理后可达；该哈希领先本地 RoundAbout HEAD `291af8b…`，与上轮报告 §3.2 的"HJH-AILab 远端未证"形成对照——绕代理口径已补证 RoundAbout 的 HJH-AILab 面有领先，但本轮任务聚焦 Hjh_nodes，该补证结论附带登记、不展开）。**因此绕代理口径有效，`ComfyUI_Hjh_nodes` 的"Repository not found"不是代理假阴性。**

### 2.2 候选仓逐一核查（全部绕代理 ls-remote）

| 候选 URL | 读数 | 判定 |
|---|---|---|
| `https://github.com/HJH-AILab/ComfyUI_Hjh_nodes`（HEAD + `--heads --tags`） | `remote: Repository not found. fatal: repository '…' not found` exit 128 | 不存在 |
| `https://github.com/0c0/ComfyUI_Hjh_nodes`（HEAD + `--heads --tags`） | 同上 exit 128 | 不存在 |
| `HJH-AILab/ComfyUI_HJH_Nodes` | 同上 | 不存在 |
| `HJH-AILab/ComfyUI-Hjh-nodes` | 同上 | 不存在 |
| `HJH-AILab/ComfyUI-Hjh_Nodes` | 同上 | 不存在 |
| `HJH-AILab/ComfyUI_Hjh_Nodes` | 同上 | 不存在 |
| `0c0/ComfyUI_HJH_Nodes` | 同上 | 不存在 |
| `0c0/Hjh_nodes` | 同上 | 不存在 |
| `HJH-AILab/Hjh_nodes` | 同上 | 不存在 |

WebFetch `https://github.com/HJH-AILab/ComfyUI_Hjh_nodes`：GitHub 404 页（"Page not found · GitHub"），无任何仓库内容。
WebSearch `"ComfyUI_Hjh_nodes" OR "ComfyUI_HJH_Nodes" GitHub` 与 `"ComfyUI_Hjh" OR "Hjh_nodes" OR "HJH_Nodes" custom_nodes` 两轮：无该仓命中；命中的 Hjh 相关实体均为 HJH-AILab 的其他仓（StableAnimator/CosyVoice2/Facefusion/LatentSync/Roundabout）与 `n8n-nodes-hjhcomfyui`（n8n 侧集成，非 ComfyUI custom node）。

### 2.3 HJH-AILab 组织公开仓库面（WebFetch 现读）

组织共 16 个公开仓库（页面展示 10 个，其余含 6 个置顶仓），ComfyUI 节点仓实证清单：`ComfyUI_StableAnimator`（StableAnimator 节点）、`ComfyUI_CosyVoice2`（CosyVoice2 封装）、`ComfyUI_Facefusion`（Facefusion 封装）、`ComfyUI_LatentSync`（LatentSync 封装）、`ComfyUI-Roundabout`（本机已装）。另有 skill 仓（roundabout-skill / h3-playbook-skill / qwen-image2.1-prompt-writing-skill）、`hjh-ai-demo`、`n8n-workflows`、`n8n-nodes-hjhcomfyui`、`portal-web`、`.github`。**无 `ComfyUI_Hjh_nodes`。** 未展示的 6 个仓库未逐一展开核查（页面 "Showing 10 of 16 repositories"），故"组织内无此仓"以 10/16 展示面 + 9 个候选 URL 逐一 ls-remote 全负证共同支撑；剩余 6 个未展示仓的排除属未证项（见 §⑤）。

## ③ 内容面（节点 / 依赖 / 版本要求 / 安装形制）

**未证——无内容可读。** 候选仓在两个组织下均不存在（§2.2 双证：ls-remote Repository not found + WebFetch 404），README、节点清单、requirements、ComfyUI 版本要求（是否标注 0.50.0 / 前端版本）、安装形制均无任何证据面。不得以 HJH-AILab 其他节点仓的惯例（多为 `git clone` 进 `custom_nodes/`）推断本仓形制——那是类比而非证据。

## ④ 安装落点与冲突面

### 4.1 落点形制（参照已证的独立仓先例）

`custom_nodes/` 下 18 个目录为独立 git 仓（`.git` 在位），5 个非 git 目录（`ComfyUI-Spark-H3`、`comfyui-te-pinvalve`、`comfyui-vae-residency-anchor`、`__pycache__`、`example_node.py.example` 等）。宿主仓 `git ls-files custom_nodes/…` 对 RoundAbout 零命中已证：**custom_nodes 内独立仓不受宿主仓升级（pull/reset 到 v0.50.0）波及**。若 `ComfyUI_Hjh_nodes` 远端日后定谳，通用形制为 `git clone <URL> custom_nodes\ComfyUI_Hjh_nodes`（独立仓、目录名即仓名），与宿主升级互不干扰——但这只是形制推断，其仓是否以 git 发布、是否带 `requirements.txt`、是否需 `install.py` 均未证。

### 4.2 冲突面

- **节点类名撞车**：未证。无仓内容可读，无法与现行 18+ 个 custom_nodes 的 `NODE_CLASS_MAPPINGS` 对拍。安装后须以启动日志 `import failed` / 重复注册报错为准验收。
- **与 RoundAbout 注册表 / 网关分段逻辑的依赖**：已证无——三仓零引用（§1.2），`models.yaml` 与分段逻辑均未提及它。安装它不需要改注册表、不需要改网关。
- **venv 依赖冲突**：未证。无 requirements 可读；若带新依赖，须按宿主惯例用对应 venv 的 python 安装（sm89/sm120 两 venv 分别核），不得用系统 python——但这是惯例而非本仓证据。

## ⑤ 与升级的耦合

**未证——无版本下限/上限证据。** 无 README、无 pyproject、无发布说明可读，无法断言 `ComfyUI_Hjh_nodes` 要求 ComfyUI ≥ 某版、≤ 某版或与 0.50.0 兼容。顺序结论（先装后升 vs 先升后装）**不得写死**：若日后定谳的仓带版本下限（如要求 0.50.0+），则须先升后装；若带上限或用已废弃的旧 API，则须先装并在升级票内评估其兼容性。当前唯一可执行的顺序是：**先定谳地址 → 读 README 版本信号 → 再排安装与升级的先后**。在地址未定谳前，安装与升级两票互不阻塞（安装无仓可执行，升级不受其影响）。

## ⑥ 未证项清单

1. `ComfyUI_Hjh_nodes` 的正确仓库地址——两个候选组织 × 9 个拼写变体全负证，但未穷举全部 GitHub 组织/用户与私有仓可能性；可能是私有仓（未授权时 ls-remote 与 WebFetch 均表现为不存在）、已重命名/删除、或在 Gitee 等其他托管。须用户/主理人给出确切地址。
2. HJH-AILab 组织未展示的 6 个公开仓库（页面 "Showing 10 of 16"）是否含 Hjh 字样节点仓——未逐一展开核查。
3. 该节点包提供的节点清单、功能、依赖（requirements / install.py）——无仓内容可读，未证。
4. ComfyUI 版本要求（下限/上限、前端版本）与 0.50.0 兼容性——未证。
5. 安装形制（git clone / ComfyUI-Manager / ZIP / 本地交付）与 venv 依赖安装路径——未证。
6. 节点类名与现行 custom_nodes 的撞车面——无内容可对拍，未证。
7. 是否有本地 zip / 离线包 / 其他存放位置（本机其他盘、网关仓外路径）——本轮只查了 `custom_nodes/` 与三仓引用面，未做全盘检索，未证。

## ⑦ 交付自检

- 唯一写入：本报告 `.collab/evidence/HJH-NODES-INSTALL-INVEST-20261228.md`。
- 零 git 写操作、零 fetch/克隆、零重启/杀进程、零 prompt 提交。远端面仅 `git ls-remote`（绕代理口径）+ WebFetch/WebSearch 现读。
- 附带补证（与本轮主任务相邻、不展开）：绕代理口径读到 `HJH-AILab/ComfyUI-Roundabout` HEAD `bcc79aa2…`（领先本地 `291af8b…`），即上轮报告 §3.2 登记的"HJH-AILab 远端未证"在绕代理后已补证有领先；RoundAbout 同步处置仍须另行 fetch+diff 定谳，本报告不作同步结论。

# COMFY-UPGRADE-0500 执行回流件

- 票：ComfyUI v0.50.0 升级执行窗（Phase 1 换件 + Phase 2 重启验证收尾）
- 执行席：comfy-upgrade-exec（前任，停手）→ comfy-upgrade-exec-2（接续，单席独占）
- 日期：2026-12-28
- 宿主仓：`C:\Work\ComfyUI-cu130\ComfyUI`，HEAD=`908b255d84823bcd8449ce149bdd1ef3706a6490`（`switch --detach v0.50.0`，非 pull master）
- 备份目录：`C:\Work\ComfyUI-cu130\ComfyUI\.work\comfy-upgrade-0500\`

## 1. 接续起点核实

- 前任现场已核实后接续，未重复已完成步骤（未重复杀进程、未重复 stash、未重新 switch 标签）。
- 5 文件合回：工作区 `git diff HEAD --stat` 与 `stash@{0}` stat 均 `5 files changed, 87 insertions(+), 9 deletions(-)`；逐行比对工作区 diff 与 stash diff，仅 hunk 行号偏移（v0.50.0 基线位移），内容同形；特征行 `TE_PIN_SEG_WINDOW_BYTES` 在 `comfy/pinned_memory.py` 在位（3 处）。判定：stash 已三方合回（merge-file 零冲突），合回完成，不重复 pop。
- stash 保留状态：宿主 `stash@{0}: On master: pre-upgrade-0500-5files-20261228` **保留未 drop**。RoundAbout stash 已 pop 消费（见 §5）。

## 2. 备份哈希

`.work/comfy-upgrade-0500/SHA256SUMS.txt` 登记（接续时复核文件在盘）：

| 文件 | SHA256 |
|---|---|
| pre-upgrade-5files.patch | 7db2e1a32d181be9d2e8c6751cdad1e0874d7f6f1a6ca5af15e265f5766777c8 |
| roundabout-pre-sync.patch | 4f6dca1d5436e916d5fc67395be8fa0f3d49f3485da4808fcc4c98ffb99e6b77 |
| config.json.pre-pause-20261228 | 94d231dd1d5c74cdd6e8dd2eaf4252e7e22b9ad2a533c8a4ae1e7271341d5a82 |
| worktree/comfy/pinned_memory.py | bb316436965186592a76fa4a804dc919a9c639dc57e8ed0d236d7ed68f9c693e |
| worktree/comfy/sd.py | 0b172ec885ae0c50badfcda43ae7d8309dc8d883cb75b9e088e2cbec0a21bab4 |
| worktree/comfy_extras/nodes_cond.py | 80e8a5e2c190e4a29212a3c54b379619fcb116fb2c7aedd56b963110549cc9c9 |
| worktree/main.py | 4a3304636e8f75391dd07a4649602f0908eb7340cc90b0ddff1a518aa563e6b1 |
| worktree/server.py | 3e878b7bb1a3be09e2712b5300f8de7efafc94f838993089832f9ccf0ddd947e |

另落盘：`pip-sm89.log`（前任首轮，未读完、无成功行，接续重跑闭合）、`pip-sm89-rerun.log`、`pip-sm120-rerun.log`、`pip-hjh-sm89.log`、`pip-hjh-sm120.log`。

## 3. 暂停 / 恢复 diff 自证

- 暂停态（接续独立核实）：live config `C:\Work\Projects\token-ledger-proxy\config.json` 与备份 diff 仅 217/242/267 三行 `enabled: 1 → 0`（comfy-A/B/V6 guard_entries）。
- 恢复：三行改回 1 后，行尾规范为 CRLF，`cmp` 与备份 **字节级一致**，SHA256=`94d231dd…` 与 SHA256SUMS.txt 相符。语义 JSON diff 亦零差异。
- 未改 bat、未改任何 headroom/highvram 值。

## 4. flag / 依赖核查与两 venv pip

- 四 flag 在 v0.50.0 `main.py --help` 均被接受：`--vram-headroom`、`--cuda-malloc`、`--use-ck-attention`、`--highvram`。
- requirements.txt pin 变化（frontend 1.62.3 / workflow-templates 0.11.145 / embedded-docs 0.5.21 / comfy-aimdo 0.6.2 / comfy-kitchen 0.2.45）：
  - `venv_cu130_sm89`：`pip install -r requirements.txt` **exit=0**（23.5 分钟）。
  - `venv_cu130_sm120`：**exit=0**。
- 三宿主 `GET /system_stats` 均 200，`comfyui_version=0.50.0`，`required_frontend_version=1.62.3`、`installed_templates_version=0.11.145` 与新依赖一致。

## 5. RoundAbout 同步

- `git stash push -- models.yaml nodes.py`（基线 291af8b）→ `git -c http.proxy= -c https.proxy= pull b main`（首发连接重置，第二次成功）→ HEAD=`bcc79aa227d8a0313d72d8bb12ffa3163931fe5a`（fast-forward，领先 2 提交）→ `stash pop` 零冲突（Auto-merging models.yaml）。
- 核验：models.yaml 含新增 3 music 模型（`audio_ace_step_music` / `audio_ace_step_music_ref`，mode: music 及关联）；本地 `utility-seedvr2-upscale-video` 行在位（105 行邻域）。diff 形态与 `roundabout-pre-sync.patch` 一致（models.yaml 25 行、nodes.py 38 行）。

## 6. HJH（ComfyUI_Hjh_nodes）

- 远端历史重写裁定（用户/主理人）：派单定谳 `cea359f5` 已不在现历史中；以现 HEAD `bb8e7e64d7a96359813410ac75b67e32179045a1`（"Release: clean public tree"）为准。
- 移位处置：目标空目录 `custom_nodes\ComfyUI_Hjh_nodes` 被首次 clone 残留 git/ssh 进程占用（已杀 PID 60328/63628/58448），且 safe-delete 钩子拦截删除；改内容级移位：clone-tmp 树内容移入目标名，HEAD 核实 `bb8e7e64…`，requirements.txt 在位。
- 两 venv `pip install -r requirements.txt` 均 **exit=0**（日志 `pip-hjh-sm89.log` / `pip-hjh-sm120.log`）。
- **六节点探针未证项（明文登记，挂账）**：三宿主 `/object_info/HjhLoadImage` 等六节点均返回 `{}`。根因：`ComfyUI_Hjh_nodes/image_nodes.py:2824` 顶层无条件 `from custom_nodes.ComfyUI_BiRefNet_ll.birefnetNode import RembgByBiRefNet`，`custom_nodes` 无 `ComfyUI_BiRefNet_ll`（仅 `ComfyUI-RMBG`）、HJH `requirements.txt` 未声明该包；`__init__.py:8` 核心域无条件星号导入上抛，整插件 IMPORT FAILED、未注册。用户裁定升级窗收尾、HJH 挂账，另票处置（安装 BiRefNet_ll 或降级该导入为可选域）。

## 7. 逐段重启探活

- config enabled 恢复后看门狗拉起：1101（comfy-A/D）→ 2001（comfy-B/T）→ 3001（comfy-V6/V）逐段 `GET /system_stats` 均 **200**，`comfyui_version=0.50.0`。8080（52796）与 8787（89048）全程在岗未杀。

## 8. registry-sync

**未证项**：未下达。硬门 `NASGateway UA ∧ source IP ∈ sync_caller_ips`（申报段 `plugin_declaration.json:184` = `["192.168.31.230"]`，NAS 池网关），本机出口 IP=192.168.31.148 不在名单 → 必 403 `caller_not_pool_gateway`。未发请求（不绕过硬门、不落审计行）；另 `registry_version` 单调守卫需高于最高已受理版，本地无该读数。需 NAS 侧下达或另行裁定入名单。

## 9. 分段实跑

**未证项**：未执行。前置核实：三宿主 0.50.0 在岗 ✓；`split_switch.value=true` ✓；GPU0 31276/73415 MiB、GPU1 336/24564 MiB ✓。阻塞：8080 内核 key 闸顶闸（无凭据请求实测 401）；`auth-keys.json`/`direct-keys.json` 含真实 key，读取被敏感共享拒绝，本席不得绕过；`plugin_agg_key_file` 指向的 `data/comfy-split-leg/.agg_key` 缺位。恰好一次提交无凭据，停手未提交。

## 10. 残留目录（未清，待手动清理）

- `custom_nodes\ComfyUI_Hjh_nodes.clone-tmp`（空目录）、`ComfyUI_Hjh_nodes.orphan-clonefail`、`ComfyUI_Hjh_nodes` 内嵌套空壳 `ComfyUI_Hjh_nodes\.git`（无效 HEAD 残留）——safe-delete 钩子 fail-closed 拦截删除，登记待手动清理。均不影响运行（宿主已跳过导入失败项）。

## 11. 未证项清单

1. HJH 六节点探针（BiRefNet_ll 缺包挂账，见 §6）。
2. registry-sync 重读下达（硬门 IP 不满足，见 §8）。
3. 分段实跑一笔（无提交凭据，见 §9）。
4. 残留目录清理（safe-delete 钩子拦，见 §10）。

# ENV-RENAME-BASE-OVERLAY-20261228 — ComfyUI 三环境语义化改名 + base/overlay 分工重部署回流件

- 执行席：env-rename-eng（唯一执行席，串行）
- 日期：2026-12-28
- 结论：**改名 + overlay 重建 + 引用面同步 + 恢复探活全部完成；旧 overlay 按裁定保留待单独授权删除；8080 分段实跑未证（key 闸 401，凭据纪律禁读明文 key 册），以宿主 /object_info 枚举替代判据。**

## 1. Phase 0 现场核对

| 核对项 | 读数 |
|---|---|
| `git -C C:\Work\ComfyUI-cu130\ComfyUI status --short` | 5 个 M 文件：comfy/pinned_memory.py、comfy/sd.py、comfy_extras/nodes_cond.py、main.py、server.py；另有既存未跟踪项（.scratch/、.work/、*.bak-* 等），与预期一致 |
| `git log -1 --oneline` / HEAD | `908b255d ComfyUI v0.50.0`（908b255d84823bcd8449ce149bdd1ef3706a6490），detached HEAD（`branch --show-current` 空） |
| 端口 LISTENING（netstat -ano） | 1101 PID 83560、2001 PID 15480、3001 PID 84068、8080 PID 52796、8787 PID 89048 |
| sm120 轮子备份路径 | 存在：`.scratch\spark-upgrade\pkg_sm120\ComfyUI-Spark-H3\wheelhouse\spark_h3_kitchen-0.2.37+spark.h3.sm120.cu130.1-cp312-abi3-win_amd64.whl`（另有 0.2.39 备件，本轮用 0.2.37） |
| 两 overlay pyvenv.cfg | 均 `include-system-site-packages = true`、`home = C:\Work\ComfyUI-cu130\python`、`executable = …\python\python.exe` |
| 目录体积（改名前） | `python` 7.7G、两 overlay 各 1.2G；overlay 内各 1 枚 spark dist-info（sm89 / sm120 0.2.37） |

## 2. 备份（落 `C:\Work\ComfyUI-cu130\ComfyUI\.work\env-rename-20261228\`）

8 件 + SHA256SUMS.txt（SHA256SUMS.txt 本身 sha256：`9a59ce6aa20a885fd5d7173bc8ec1c4dedd8639a3dc09b6f7b6f1f6873667ed9`）：

| 文件 | sha256 |
|---|---|
| config.json | 94d231dd1d5c74cdd6e8dd2eaf4252e7e22b9ad2a533c8a4ae1e7271341d5a82 |
| pyvenv.cfg.sm120 | 275bab2e8c929ad8324308317b4c05597c8c70d665aaca2b412e1fd6599992f0 |
| pyvenv.cfg.sm89 | 292e1dd15eaef217362964d485de08b2689ab4051fc0a31d14d3d89ea165b540 |
| runtime_metadata.json | b4a6d278468b647f44a54fc21df7a5c409fe76dda0768bc425d4176ed009c12a |
| start_comfyui.bat | 446e74d378fb39ed5c5dfddeb200c7cacba932d82573de5748d0c303e4e04115 |
| start_comfyui_pro5000_dit.bat | 44a35401ab7106b5035cb7c1b576b06ccff2dd9f6a5d25f7089e6a39864806a5 |
| start_comfyui_tv.bat | 1e5b886dc65c14f991b54571c55d223b04b51c2c4f737a2740cf5e10a3011188 |
| start_comfyui_vae.bat | 116a03109d5caa0137ae86dbcee5004a1b2ef5ab66077beaa8e07ddf94bb61be |

## 3. sm120 轮子归位

- 复制源：`C:\Work\Projects\comfy-split-gateway\.scratch\spark-upgrade\pkg_sm120\ComfyUI-Spark-H3\wheelhouse\spark_h3_kitchen-0.2.37+spark.h3.sm120.cu130.1-cp312-abi3-win_amd64.whl`
- 目标：`C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Spark-H3\wheelhouse\`（与 sm89 并列）
- sha256 源与目标一致：`f7aabf83ed2136a4cece24d02abef588f344ff478200174af882e0521612dadd`
- sm89 轮子（既存）sha256：`45daa5debb069d64ec8a05fe6848379d81540f7b0495a2aea968e0daac9421f8`

## 4. 看门狗暂停 / 停机 / 恢复自证

- **暂停**：行级编辑 `C:\Work\Projects\token-ledger-proxy\config.json` 第 217 / 242 / 267 行（comfy-A / comfy-B / comfy-V6 的 `"enabled": 1` → `"enabled": 0`）。`diff` 对备份仅三行差异（首次尝试用 json.dump 全文重排缩进，已废弃并从备份恢复后改行级编辑）。暂停后等 15s，再 `cmd //c "taskkill /PID <pid> /F"` 杀 83560 / 15480 / 84068；复查 1101/2001/3001 全空且 12s 内无重拉；8080（52796）与 8787（89048）全程未动。
- **恢复**：行级编辑同三行 `0` → `1`；`diff` 对备份 **IDENTICAL**；`guard_entries` 读数为 `[('comfy-A', 1), ('comfy-B', 1), ('comfy-V6', 1)]`。恢复后约 20s 内看门狗拉起三宿主。

## 5. 改名清单

| 现名 | 新名 | 方式 |
|---|---|---|
| `C:\Work\ComfyUI-cu130\python` | `C:\Work\ComfyUI-cu130\py-base-cu130` | PowerShell `Rename-Item`（`cmd //c ren` 在 Git Bash 下语法失败，未改用 rm 重建）；改名后 `python.exe --version` = Python 3.13.11 |

## 6. overlay 重建

- `rm -rf` 旧 overlay 被平台 safe-delete 闸拒绝（9999 项）；主理人裁定选 ②：**保留旧 overlay 作回退，先验通新 overlay；删除本轮不做**（见 §10 待删范围）。
- 新建：`py-base-cu130\python.exe -m venv --system-site-packages` → `py-overlay-sm89-cu130` / `py-overlay-sm120-cu130`；新 pyvenv.cfg 的 home/executable 均自动指向 `py-base-cu130`、`include-system-site-packages = true`。
- 装轮子（按轮子文件直装，`--no-index`）：
  - sm89：首次 pip 报"已装同版"——因基座 site-packages 既存 sm89 0.2.37（`spark_h3_kitchen-0.2.37+spark.h3.sm89.cu130.1.dist-info`），pip 判定满足；改 `--force-reinstall` 后落入 sm89 overlay 本地 site-packages。
  - sm120：直接装入 sm120 overlay 本地 site-packages（pip 提示基座外有 sm89 安装，不卸载，正常）。
- **验通四项**：
  1. pyvenv.cfg：home/executable = `C:\Work\ComfyUI-cu130\py-base-cu130`、include-system-site-packages=true ✓
  2. `sys.prefix` = 对应 py-overlay、`sys.base_prefix` = `C:\Work\ComfyUI-cu130\py-base-cu130` ✓（两 overlay 均验）
  3. overlay 本地 `*.dist-info`：仅 `pip-25.3` + 本 sm 的 `spark_h3_kitchen-0.2.37+spark.h3.<sm>.cu130.1` ✓（`pip list` 含基座继承包系 `--system-site-packages` 预期，非本地安装）；`import spark_h3_kitchen` 在两 overlay 均解析到各自 overlay 本地目录 ✓
  4. 基座冒烟：`py-base-cu130\python.exe -c "import torch, triton, aiohttp, yaml"` → torch 2.13.0+cu130、triton 3.5.1、aiohttp 3.13.3、yaml ok ✓；基座已含全部依赖，**未向基座补装任何包**。
- **体积**：新 overlay 各 26M（旧 overlay 各 1.2G）；基座 7.7G。分工边界判据成立：overlay 只剩 sm 轮子 + pip。

## 7. 引用面同步（11 个文件，路径仅改、其余零动）

- 4 枚 bat：GBK 编码，字节级 ASCII 路径替换；`diff` 对备份仅路径行差异（`--vram-headroom` / `--highvram` / 端口 / GPU 锁定全部未动）。pro5000_dit 的两处 `rem` 注释仍含旧名 `venv_cu130_sm120`（注释文字，非引用面，按"除路径外零改动"保留）。
- TTS `runtime_metadata.json`：`inherited_base_site_packages` → `py-base-cu130\Lib\site-packages`；`source_python` → `py-overlay-sm89-cu130\Scripts\python.exe`；JSON 校验通过，`diff` 仅两行。
- 网关 `tests/` 6 个文件：默认/注释解释器 `ComfyUI-cu130\python\python.exe` → `ComfyUI-cu130\py-base-cu130\python.exe`（共 7 处，含 parity 931 行 `COMFY_SPLIT_PY` 默认值）；`git diff` 仅路径行，`py_compile` 全 OK。
- grep 自证（限定 11 文件）：新名 `py-overlay-*/py-base-cu130` 各文件均在位；`ComfyUI-cu130\python` / `ComfyUI-cu130/python` **零残留**；`venv_cu130` 仅 pro5000_dit 两处 rem 注释。未触 `.collab/` 历史文档。

## 8. 逐段探活（恢复 enabled 后）

| 端口 | PID | /system_stats | 设备 | ComfyUI 版本 | 进程命令行 |
|---|---|---|---|---|---|
| 1101 | 42156 | HTTP 200 | cuda:0 RTX 4090 25756696576 | 0.50.0 | `…\py-overlay-sm89-cu130\Scripts\python.exe main.py --listen 127.0.0.1 --port 1101 --auto-launch --preview-method auto --cuda-malloc --use-ck-attention` |
| 2001 | 104332 | HTTP 200 | cuda:0 RTX PRO 5000 72GB 76691144704 | 0.50.0 | `…\py-overlay-sm120-cu130\Scripts\python.exe main.py --listen 127.0.0.1 --port 2001 --preview-method auto --cuda-malloc --use-ck-attention --vram-headroom 12` |
| 3001 | 35792 | HTTP 200 | cuda:0 RTX PRO 5000 72GB 76691144704 | 0.50.0 | `…\py-overlay-sm120-cu130\Scripts\python.exe main.py --listen 127.0.0.1 --port 3001 --preview-method auto --cuda-malloc --use-ck-attention --highvram --vram-headroom 12` |
| 8080 | 52796 | `/health` → `{"ok":true}` HTTP 200 | — | — | 未杀、未重启 |

- `/object_info`：1101 / 2001 各 1952 节点、3001 1953 节点；三宿主均含 `MiniMaxH3SparkAttentionSM89` 与 `SparkVPack`；1101 枚举文本 `IMPORT FAILED` 标记 0 枚。
- 基座读数：python_version 3.13.11、pytorch_version 2.13.0+cu130。

## 9. 分段实跑验收

- **8080 分段实跑未证**：无凭据条件下 `POST http://127.0.0.1:8080/comfy/prompt` 返回 HTTP 401 `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`。凭据纪律：禁读明文 key 册，未读取任何 key 文件。
- **替代判据（已执行）**：三宿主 `/object_info` 枚举通过（节点数与 spark 节点如 §8）；未做串行基线直投 D 段（无既定图件与提交口径可直接复用，且不带病续跑原则下不另行构造提交）。
- 未证项登记：① 8080 `split_switch=true` 分段三腿 done 实跑；② 串行基线直投 D 段；③ 1001（pro5000 DiT，guard disabled）未启动验证（TRITON_PTXAS_PATH 路径已同步，待其上岗窗验证）。

## 10. 旧 overlay 待删范围（停在删除前，待主理人单独授权）

| 目录 | 文件数 | 体积 |
|---|---|---|
| `C:\Work\ComfyUI-cu130\venv_cu130_sm89` | 28410 | 1.2G |
| `C:\Work\ComfyUI-cu130\venv_cu130_sm120` | 28413 | 1.2G |

- 两目录仍在原位，未做任何删除 / 移位 / 绕过 safe-delete 的处置。
- 回退凭据：备份目录 `C:\Work\ComfyUI-cu130\ComfyUI\.work\env-rename-20261228\`（含两份旧 pyvenv.cfg 与 SHA256SUMS.txt，sha256 见 §2）。
- 验通证据：§6 验通四项 + §8 探活/命令行 + §7 grep 零残留。

## 11. 零触核验

- 看门狗代码未改；8080 未杀；`docs/`、`.archive/`、`.collab/` 历史文档未改；ComfyUI 仓 5 个合回 M 文件未动（`git status` 与 Phase 0 一致）；网关仓 config.json 恢复后与备份逐字节一致。
- 交付物不含任何主张登记表引用，无 claim 槽行义务；本件无明文 key 回显。

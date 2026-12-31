# 回流件 HJH-NODES-ENABLE-20261228（受阻）

票号：HJH-NODES-ENABLE（启用已拉取 ComfyUI_Hjh_nodes 新版 f5ba787）
席位：工程师席 hjh-enable-eng（单席串行）
日期：2026-12-28
回流类型：**受阻**

## 一、已完成（本轮已落定，不可逆动作零触）

### 1.1 依赖四枚（requirements.txt:34-38 精确约束）

| 包 | 约束 | 基座 py-base-cu130 装前 | 装后 | overlay 现状 |
|---|---|---|---|---|
| timm | >=1.0.0 | 1.0.19 | 1.0.19（已在位，未装） | sm89/sm120 经 --system-site-packages 继承同版 |
| einops | >=0.8.0 | 0.8.1 | 0.8.1（已在位，未装） | 同上 |
| kornia | >=0.7.0 | 0.8.2 | 0.8.2（已在位，未装） | 同上 |
| huggingface_hub | >=0.25.0 | 1.33.0 | 1.33.0（已在位，未装） | 同上 |

装前即满足约束，本轮零 pip install；overlay 零触（仅只读 pip show 核查）。注：宿主实际运行解释器为
`py-overlay-sm89-cu130`（start_comfyui.bat:57），overlay `include-system-site-packages = true`，
四枚经基座继承满足。

### 1.2 BiRefNet 权重身份核实（成立）

- 后端 `predict/birefnet/nodes.py:31-32,53-54`：`'General': 'BiRefNet'`，文件名取
  `<model_name>.safetensors`（`General.safetensors`）。
- 源权重 `gateway/models/background_removal/birefnet.safetensors`（444,473,596 字节）张量头实测：
  754 张量，`__metadata__` format=pt；`bb` 357 张量，Swin stages blocks 数 [2,2,18,2]、
  embed_dim 192（`bb.patch_embed.proj.weight [192,3,4,4]`）、decoder 侧通道
  `conv_ms_spvn_4/3/2 = [1536,768,384]`、`conv_out1 [240,1,1,1]`。
- 与 `predict/birefnet/config.py:78-84` 骨干表对照：stages [2,2,18,2] + embed 192 +
  lateral_channels `swin_v1_l [1536,768,384,192]`（mul_scl_ipt=cat ×2 → 3072/1536/768/384，
  对应 conv_ms_spvn [1536,768,384]；conv_out1 入通道 192+48=240）唯一命中
  **swin_v1_l = bb_index 6 = General 默认变体**（nodes.py 默认 bb_index=6）。
- 判定成立 → 复制（禁移动，原件保留）到 `gateway/models/BiRefNet/General.safetensors`，
  sha256 源与目标逐字一致：
  `9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154`

### 1.3 寻址对齐

- `gateway/models/extra_model_paths.yaml`：插件自定义键区增 `birefnet: BiRefNet`
  （同 TTS/rmbg 一族；网关权威文件，base_path: .）。
- `ComfyUI/extra_model_paths.yaml`：同步誊写 `birefnet: BiRefNet`（宿主派生形制，
  base_path 绝对指向 gateway/models）。
- `ComfyUI/models/BiRefNet` 建 junction → `gateway/models/BiRefNet`（与 TTS/embeddings
  既有 junction 先例同形制）。双 yaml 解析核 `birefnet == BiRefNet`。
- 宿主日志实证：`Adding extra search path birefnet C:\Work\Projects\token-ledger-proxy\gateway\models\BiRefNet`；
  `GET http://127.0.0.1:1101/models/birefnet` → `["General.safetensors"]`。

### 1.4 三宿主重启

| 宿主 | 杀前 PID | 杀法 | 拉起新 PID | /health 200 |
|---|---|---|---|---|
| 1101 | 64980 | Stop-Process -Force | 85104 | ~12s |
| 2001 | 102408 | Stop-Process -Force | 59556 | ~12s |
| 3001 | 103992 | Stop-Process -Force | 73544 | ~12s |

看门狗自动拉起，逐枚探活后杀下一枚；重启后 1101/2001/3001/8080 /health 均 200。
看门狗、8080、8787 零触。

## 二、受阻：HJH 整包 IMPORT FAILED

重启后 1101 `object_info` 无 BiRefNet 节点类（仅既有 `BiRefNetRMBG`，非本仓）；
`GET /object_info/LoadRembgByBiRefNetModel` → `{}`；日志三连
`Cannot import ... ComfyUI_Hjh_nodes module ... No module named 'imagehash'`
（c1101-console.log:24343/23866/23343，24492 IMPORT FAILED）。

根因：HJH `__init__.py` 顶层经 `image_nodes.py:23 → utils/common_utils.py:3207` 导入
`imagehash`，基座与两 overlay 均无此包。整包顶层导入失败 → 全部节点（含
`predict/birefnet/nodes.py` 的 6 个 BiRefNet 类）不注册。另核 requirements.txt 全表：
`opencv-python`、`ultralytics` 同缺；`insightface` 现 0.2.1 不满足 `>=0.7.3`。
此三项均不在本票"新增 4 枚、只装这 4 枚"授权内，装入基座属授权外动作 → 停手上报，
未自行 `pip install -r`、未下载任何权重（`AutoDownloadBiRefNetModel` 未触发）。

## 三、四字段求助包（W3-8）

- **阻塞点**：HJH 整包顶层导入 `imagehash` 缺失，`object_info` 无 BiRefNet 节点类，
  本票验收"BiRefNet 节点在册"不成立；且 requirements.txt 全表还有 opencv-python /
  ultralytics 缺失、insightface 0.2.1 < 0.7.3，装完 imagehash 后大概率连锁暴露。
- **已试路径**：现读 requirements.txt 全文；基座与两 overlay `pip show` 全表核查；
  权重身份张量头定谳 + 复制 sha256 对账；双 yaml + junction 对齐并经日志与
  `/models/birefnet` 实证；三宿主逐枚杀+探活全绿。未试：装任何新包（授权外）。
- **所需主理动作**：裁定 HJH requirements.txt 全表补装授权（逐枚 vs 限定子集，如仅
  imagehash/opencv-python/ultralytics/insightface 升级）与落点（基座 + overlay 继承，
  延续本票规矩 1）；裁定后由本席或新派单席装入并重新重启三宿主复验节点注册。
  若裁定本轮仅限 4 枚，本票验收口径需改判为"依赖+权重+寻址就绪，节点注册待补装"。
- **等待熔断语义**：本席停手，不再杀宿主、不反复尝试；求助包发出后等待主理人裁定，
  裁定前不进 overlay、不动 pip、不 commit/push。权重/寻址/重启三项成果保留在位，
  不回滚（无害且已实证）。

## 四、纪律自证

- HJH 仓代码零改（工作树干净，HEAD f5ba787bc2c10e3898ef3486a661f1e6c268f986）；
  网关代码零改（仅 gateway/models/extra_model_paths.yaml 一行增补 + 权重文件落位）；
  clone-tmp / orphan-clonefail 残留零触；无 commit/push；8080/8787/看门狗零触。
- 功能实跑（最小 BiRefNet 图）未做：节点未注册，实跑无从构造，挂账待补装后复验。

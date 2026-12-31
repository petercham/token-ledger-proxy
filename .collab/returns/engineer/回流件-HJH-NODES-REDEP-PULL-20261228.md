# 回流件 HJH-NODES-REDEP-PULL-20261228

票号：HJH-NODES-ENABLE 接续（强制重置拉取 bbf7e09 + 整轮重验）
席位：工程师席 hjh-enable-eng（单席串行）
日期：2026-12-28
回流类型：**完成（伴既有未闭合项，见第六节）**

## 一、拉取（强推孤立根，禁 fast-forward）

- 拉取前：HEAD `f5ba787bc2c10e3898ef3486a661f1e6c268f986`，工作树干净，
  `main...origin/main [ahead 1, behind 1]` 强推态。
- `git fetch origin`：前两次网络失败（curl 56 连接重置 / github.com:443 连接超时）；
  第三次成功（FETCH_EXIT 0）。复核 `origin/main == FETCH_HEAD ==
  bbf7e098822ee4d3a7af0945af87e94b89b081f2` ✓。
- `git reset --hard origin/main`：HEAD is now at bbf7e09。
- 复核：HEAD `bbf7e098822ee4d3a7af0945af87e94b89b081f2`，工作树干净；
  `git diff --stat f5ba787..HEAD` = 5 文件（face_nodes.py、requirements.txt、
  tests/test_face_swapper_v2_landmark_batch.py 新增、tests/test_requirements_loose.py、
  tests/test_requirements_pin.py；705 insertions / 24 deletions）；
  `__init__.py / model_nodes.py / predict/` diff = 0 行 ✓；
  `tests/test_face_swapper_v2_landmark_batch.py` 在位（27,141 字节）。
- 零改仓内任何文件（无 cherry-pick / 编辑 / stash）；零装包（基座现状：
  imagehash 5.0.3 / ultralytics 8.4.263 / einops 0.8.1 / opencv-contrib-python-headless
  4.13.0.90 / insightface 0.2.1，与新版下限全覆盖）；零改 yaml；零动 NAS；
  未触发 AutoDownloadBiRefNetModel。

## 二、整轮重验：重启 PID 序列

| 宿主 | 杀前 PID | 新 PID | /health 200 |
|---|---|---|---|
| 1101 | 86880 | 81472 | ~9s |
| 2001 | 69544 | 100324 | ~12s |
| 3001 | 31072 | 89284 | ~12s |

逐枚杀后探活再杀下一枚；重启后 1101/2001/3001/8080 /health 均 200；
8080 / 看门狗 / 8787 零触。

## 三、日志实证

三宿主最新启动段均 `0.8/0.7 seconds: ComfyUI_Hjh_nodes`（导入成功）；
`Cannot import ComfyUI_Hjh_nodes module` / `IMPORT FAILED` 仅见旧段（imagehash 缺失期，
行号 24343/24492 等），最新段无。
五键 Adding extra search path 全在（c1101:28163-68、c2001:12316-21、c3001:11276-81）：
birefnet 双行（本地 `C:\Work\Projects\token-ledger-proxy\gateway\models\BiRefNet` +
`\\Nas65a682\ai\Resource\Models\Local\background_removal`）+ ViT / dlib / FaceRestore /
Rembg（均 `\\NAS65A682\SD-Share\models\<键>`）。

## 四、object_info 逐项（1101 主验，2001/3001 复核）

- 节点总数：1101 = 2083、2001 = 2083、3001 = 2084。
- BiRefNet 六类全注册（1101）：LoadRembgByBiRefNetModel、AutoDownloadBiRefNetModel、
  RembgByBiRefNet、RembgByBiRefNetAdvanced、GetMaskByBiRefNet、
  BlurFusionForegroundEstimation ✓；2001/3001 LoadRembgByBiRefNetModel ✓。
- `GET /models/birefnet`（三宿主）：`["General.safetensors", "birefnet.safetensors",
  "put_background_removal_models_here"]`——含本地 General 与 NAS 的 birefnet.safetensors ✓。
- FaceParsingModel / GenderAgeModel / FaceEnhanceModel / RembgONNXModel：三宿主全注册 ✓；
  FaceEnhanceModel face_enhance_model 下拉 n=7（含 NAS FaceRestore 的
  codeformer-v0.1.0.pth 等）；RembgONNXModel rembg_model 下拉 n=7（含 NAS Rembg 的
  isnet-anime.onnx 等）。
- FaceSwapperV2：三宿主在册 ✓。
- DlibDetectorModel：三宿主仍缺（上游注册缺口，如实记录，不修复）。

## 五、BiRefNet 最小实跑 + FaceSwapperV2 单测

- 实跑：prompt_id `7d165693-4463-43ee-a433-8abb0f0211aa`
  （LoadImage 028db5d7bf0e-0_refimg_0.png → LoadRembgByBiRefNetModel
  General.safetensors/float16 → RembgByBiRefNet → SaveImage），status `success`
  completed `True`，产物
  `C:/Work/ComfyUI-cu130/ComfyUI/output/hjh-birefnet-redep-pull-test_00001_.png`
  （1,075,364 字节，1024×1024，与上一轮 1,075,360 字节仅差 4 字节，同口径）。
- FaceSwapperV2 新单测：`PYTHONPATH=C:/Work/ComfyUI-cu130/ComfyUI python -m unittest
  custom_nodes.ComfyUI_Hjh_nodes.tests.test_face_swapper_v2_landmark_batch -v`
  → **Ran 14 tests OK（skipped=1）**。跳过项为测试内显式 BLOCKED 登记：
  真实权重 `models/insightface/models/buffalo_l/1k3d68.onnx` 缺位（宿主 models/
  无 insightface 目录，权重在 gateway/models/insightface），stub 门 13 项全过。

## 六、未闭合项（既有，零新增）

1. DlibDetectorModel：上游 `__init__.py` 注册表未收录（新版零 diff），dlib 键与
   NAS 4 枚 .dat 完好，节点未注册。
2. InswapperModel：`model_nodes.py` 无 `__all__`，`from .model_nodes import *`
   未导出（新版零 diff）。
3. insightface 仍 0.2.1（要求 >=0.7.3；升版因 cv2.pyd 占用被 safe-delete 拒删）。
4. opencv-python 名义要求未满足（cv2 由 opencv-contrib-python-headless 4.13.0.90
   提供，功能满足、pip 名义不满足）；新版未改此条。

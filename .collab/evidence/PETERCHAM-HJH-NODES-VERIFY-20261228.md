# 只读核查：petercham/ComfyUI_Hjh_nodes 仓

调查席：comfy-upgrade-registry-invest（工程师席·只读调查席）
调查日：2026-12-28
正确地址（用户定谳）：`https://github.com/petercham/ComfyUI_Hjh_nodes`
纪律：全程只读——零改任何文件、零重启/杀进程、零 git 写操作、零 fetch/克隆；远端面仅绕代理 `git ls-remote` + WebFetch 现读。唯一写入为本报告。

## 首行结论

- **可达性：已证可达。** 绕代理 ls-remote `HEAD` = `cea359f5e6970ba0bfad7391d43938a1bf78aa49`；`--heads --tags` 读到唯一分支 `refs/heads/main` = 同哈希，**零标签**（无 release/tag）。提交史为 2026-12-26~12-27 两日集中开发（页面可见 35 条），最新提交 `cea359f`（2026-12-27，HjhLoadImage 路径绕过修复）。
- **节点清单：138 个注册节点**（`__init__.py` 经 11 个域模块动态生成 `NODE_CLASS_MAPPINGS`；核心域 84 个无条件注册、可选域 54 个 ImportError 降级跳过）。含 `HjhLoadImage`/`HjhSaveImage`/`HjhLoadVideo`/`HjhSaveVideo`/`HjhLoadAudio`/`HjhSaveAudio` 等"六正式节点"（commit `b7d7d72` 统一改名并解 SaveImage 遮蔽），另有人脸（19）、图像（36）、mask（16）、模型加载（14）、分割（5）等域。**无 README、无描述、无 topics**（About 空）；`pyproject.toml` 与 `install.py` 均 404。
- **版本要求：无下限/上限声明（未证），但有 0.50.0 对齐信号。** `__init__.py` 与 `requirements.txt` 无任何 ComfyUI 版本声明；但提交 `b1d071b`（2026-12-27）标题"补齐官方 v0.50.0 的 SaveVideo mov/prores 与 SaveImageAdvanced png channels"与 `f8b490f`"默认值与官方对齐"表明该节点包**已按 ComfyUI 0.50.0 官方行为对齐开发**（方向信号，非兼容性断言）。
- **安装形制：git clone 进 `custom_nodes\ComfyUI_Hjh_nodes`（惯例推断 + 结构证据）。** 根目录有 `__init__.py` + `requirements.txt` + `js/`（`WEB_DIRECTORY = "./js"`），为标准 custom node 结构；无 `install.py`、无 pyproject 元数据（ComfyUI-Manager 无法识别其元数据，须手动 clone）。依赖以宿主 venv python 安装 `requirements.txt`（14 声明，含 `av>=17,<20`、`onnxruntime>=1.21.1`、`opencv-python>=4.11.0.86`、`insightface>=0.7.3`、`ultralytics>=8.4.24`、`numba>=0.61.2` 等），须分 sm89/sm120 两 venv 各装。
- **与 0.50.0 的顺序：先升后装（建议性定谳，非写死断言）。** 理由：仓内唯一版本信号指向"已对齐官方 0.50.0"；在 0.44.2 上装入存在 SaveVideo/SaveImageAdvanced 等节点行为对齐落空的风险（该对齐是对 0.50.0 官方行为的补齐，旧版核心节点行为不同）。但仓内无显式版本下限，无法写死"0.44.2 必坏"——故定为**先升后装为推荐顺序**，且装后须实跑六正式节点探针验证。
- **冲突面预判：类名撞车已证无直接冲突（在可比对面内）；功能重叠未证。** 138 个键全部为 Hjh 专有命名空间或 KJNodes 衍生通用名（`BatchCropFromMask`、`GrowMaskAdv`、`MaskToBox` 等），与本地 25 个 custom_nodes 条目目录名无一相同；本地可比对的仅目录名与已知节点名（Roundabout 的 `SaveScalarProbe` 等），逐名对拍不可行（其余 custom_nodes 的 `NODE_CLASS_MAPPINGS` 未逐一现读）——类名撞车在可比对面内未发现，整体登记为低风险但未全证。

## ① 可达性（绕代理 ls-remote）

| 查询 | 读数 |
|---|---|
| `git -c http.proxy= -c https.proxy= ls-remote … HEAD` | `cea359f5e6970ba0bfad7391d43938a1bf78aa49 HEAD` exit 0 |
| `ls-remote --heads --tags`（首次） | 网络超时 curl 28 exit 128（已重试） |
| `ls-remote --heads --tags`（重试） | `cea359f5e6970ba0bfad7391d43938a1bf78aa49 refs/heads/main` exit 0，**零标签** |

对照：上轮对 HJH-AILab/0c0 同名仓 9 个 URL 全部 `Repository not found`，petercham 地址是唯一存在的仓——与用户定谳一致。

## ② 内容面

### 2.1 仓库结构（WebFetch 首页现读）

根目录：`__init__.py`、9 个节点域模块（`audio_nodes.py`、`video_nodes.py`、`crop_nodes.py`、`face_nodes.py`、`image_nodes.py`、`logic_nodes.py`、`mask_nodes.py`、`model_nodes.py`、`segment_nodes.py`、`util_nodes.py`）、子目录 `backends/`、`config/`、`integrate/`、`js/`、`operations/`、`predict/`、`scripts/`、`tests/`、`utility/`、`utils/`、`vision_algorithm/`、`workflow_nodes/`、`requirements.txt`、`requirements_old.txt`、`example.png`、`.gitignore`、`.collab/architect/`、`.scratch/AV-S/`。About：无 description / website / topics；0 stars / 0 forks；Releases 与 Packages 均空。**无 README.md（raw 404）、无 pyproject.toml（raw 404）、无 install.py（raw 404）。**

### 2.2 节点清单（`__init__.py` raw 现读，138 项）

`__init__.py` 以 `NODE_CONFIG` 合并 11 个域字典，经 `generate_node_mappings()` 动态生成 `NODE_CLASS_MAPPINGS` / `NODE_DISPLAY_NAME_MAPPINGS`；`WEB_DIRECTORY = "./js"`。核心域（无条件星号导入，ImportError 上抛）：audio（2）、video（2）、crop（7，注释 `# from KJNodes`）、image（36）、logic（9）、util（15）、workflow（13）＝**84 个**。可选域（各自 try/except 降级为空字典）：mask（16）、model（14）、segment（5）、face（19）＝**54 个**。

逐域清单（键即 `NODE_CLASS_MAPPINGS` 键）：

- **audio**：`HjhLoadAudio`、`HjhSaveAudio`
- **video**：`HjhLoadVideo`、`HjhSaveVideo`
- **crop**：`BatchCropFromMask`、`BatchCropFromMaskAdvanced`、`FilterZeroMasksAndCorrespondingImages`、`InsertImageBatchByIndexes`、`BatchUncrop`、`BatchUncropAdvanced`、`SplitBboxes`
- **face**：`AlignFaceLandmark`、`AlignFeature`、`CropBestFaceList`、`CropBox`、`CropBoxList`、`CropMaxFaceList`、`CropMaxFace`、`FaceDetectorAdv`、`FaceEnhancer`、`FacePose`、`FaceSwapper`、`FaceSwapperV2`、`FaceSwap`、`FindPersonMaskByMaxFace`、`FindMaxBox`、`GenderAgeAnalysis`、`InsightFaceAnalysis`、`MaxFaceAnalysis`、`PasteBackCroppedFace`
- **image**：`ApplyMask`、`ConstrainImage`、`CropKeepPerson`、`CompositionOptimization`、`DebugPlot`、`DenoisePrintGrid`、`DrawBox`、`DrawCoordinate`、`DrawLandmark`、`FilterEffects`、`FilterCV2`、`GetImageSize`、`GetInContextResource`、`GetLatentSize`、`ImageAnomaly`、`ImageBatch2List`、`ImageCompositionOptimization`、`ImageList2Batch`、`ImageStitch`、`ImageToNp`、`HjhLoadImage`、`MakeForeground`、`PasteTobox`、`PSBlender`、`RemoveBG`、`ResizeImage`、`ResizeImageAdvanced`、`ResizeImageByLongest`、`ResizeImageListToBatch`、`ResizeToSquare`、`RgbaToRgb`、`StaggerBackground`、`StaggerForeground`、`HjhSaveImage`、`SimpleImageOverlay`、`CopyImage`、`UpscaleByOnnx`
- **logic**：`CalBoxSize`、`CalRatioSize`、`CalTargetShaper`、`FilterFourier`、`FinderNearestMultiple`、`SorterHVS`、`SorterRangeFLOAT`、`SorterRangeINT`、`ValsSum`
- **mask**：`FindMaxFacePersonMask`、`FindMaxInterMask`、`FindMaxIouMask`、`GaussianBlurMask`、`GetBoxSymmetryPoint`、`GetMaskGravity`、`GetMaskInter`、`GrowMaskAdv`、`MaskCenter`、`MaskToBox`、`MergeFaceHairMask`、`MergeMask`、`MergeMasks`、`RetainMaxMask`、`ResizeMask`、`ScaleMaskNonzero`
- **model**：`FaceDetectionAdvModel`、`FaceEnhanceModel`、`FaceLandmarkModel`、`FaceParsingModel`、`FaceRecognitionModel`、`FastSAMModel`、`GenderAgeModel`、`InsightFaceModel`、`InswapperModel`、`RembgONNXModel`、`SAMModel`、`UnpackFaceModel`、`UpscaleOnnxModel`、`YOLOSegmentModel`
- **segment**：`FindMaxHead`、`SegmentByFaceParsing`、`SegmentByFastSAM`、`SegmentBySAM`、`SegmentByYOLO`
- **util**：`AbsolutePathToPrefix`、`BatchDim2List`、`CombineStrings`、`FitStraightEdge`、`GetCenter`、`GetImageHash`、`GetRelativeBox`、`GetRelativeCoord`、`GetRelativeKeypoint`、`InspectAnyObject`、`List2BatchDim`、`RandomImageByHash`、`ShowText`、`StringInput`、`StringConcat`
- **workflow**：`BBox`、`Padding`、`Color`、`RandomSeed`、`TensorToPIL`、`PILToTensor`、`LoadPIL`、`TextImage`、`BoxMask`、`MergeTwoPILs`、`FillPILWithMask`、`PastePILs`、`ReturnPost`

### 2.3 依赖形制（`requirements.txt` raw 现读，14 声明）

| 声明 | 备注 |
|---|---|
| `av>=17.0.0,<20.0.0` | 锚定上游 ≥17 与 19.x 快照复验；升 20+ 须重跑全探针 |
| `imagehash>=4.3.2` | image_saver 顶层直引 |
| `imageio>=2.37.2` | image_saver 顶层直引 imageio.v3 |
| `imageio-ffmpeg==0.5.1` | 锚 |
| `numba>=0.61.2` | composition 热点冷编译必需 |
| `onnxruntime>=1.21.1` | GPU 变体 onnxruntime-gpu 同源满足 |
| `opencv-python>=4.11.0.86` | cv2；headless 变体亦满足导入 |
| `scikit-image>=0.25.2` | line_utils/mask_nodes 顶层直引 |
| `scipy>=1.18.0` | |
| `insightface>=0.7.3` | 人脸链（face/model 可选域降级依赖） |
| `ultralytics>=8.4.24` | SAM/YOLO 链（segment/model 可选域降级依赖）；下限由原 8.3.140 上调 |
| `matplotlib>=3.10.3` | 可选：仅 line_utils 调试绘图，函数内导入 |
| `psutil>=7.0.0` | 可选：image_loader 内存探测有回退值 |
| `scikit-learn>=1.9.0` | 可选：惰性化后仅 FilterCV2 调用时需要 |
| `xxhash>=3.5.0` | 可选：image_saver Hasher 有 blake2b 回退 |

提交 `7504539`（DEP-LIST）注明"四层 requirements（14 声明，drop numpy）"，与现读一致。无 `pyproject.toml`、无 `install.py`。

### 2.4 版本要求与升级耦合

- `__init__.py`：无 Python / ComfyUI 版本声明、无版本探测代码；仅标准 `__all__` 导出 + 可选域降级 + `WEB_DIRECTORY`。
- `requirements.txt`：无 ComfyUI 版本约束。
- 提交史版本信号（WebFetch commits 现读，35 条可见）：
  - `b1d071b`（2026-12-27）：**"MOV-PRORES-CHANNELS: 补齐官方 v0.50.0 的 SaveVideo mov/prores 与 SaveImageAdvanced png channels"**——唯一显式 ComfyUI 版本锚点，指向 0.50.0。
  - `f8b490f`：默认值与官方对齐（M1-M6 + A1-A6 验收）。
  - `c52a1b9`（T6）：Save 节点 format 改 DynamicCombo+子输入（音频质量档/视频 codec）。
  - `6eda810`：移除 TensorFlow；`58485fb`：移除 HEIF；`7504539`：依赖分层与 numpy 摘除。
- 结论：**无下限/上限声明**（未证"要求 ≥ 0.50.0"），但开发对齐锚点明确指向 0.50.0 官方行为。顺序建议：**先升 ComfyUI 到 0.50.0，再装本节点包**（推荐，非写死断言）；装后须实跑六正式节点（HjhLoad*/HjhSave*）探针，验证 SaveVideo/SaveImageAdvanced 行为对齐与可选域降级日志。

## ③ 冲突面预判

- **目录级**：`custom_nodes/` 无 `ComfyUI_Hjh_nodes` 目录（上轮已证），clone 不撞目录名。
- **类名级**：138 个键全部为 Hjh 专有命名或 KJNodes 衍生通用名（`BatchCropFromMask`、`GrowMaskAdv`、`MaskToBox` 等）。本地可比对面仅限：custom_nodes 25 个条目目录名 + 本调查已知节点名（Roundabout 的 `SaveScalarProbe`/`RoundaboutSizeProbe` 等）。**可比对面内无一撞名**；但其余 24 个 custom_nodes 的 `NODE_CLASS_MAPPINGS` 未逐一现读，整体撞名风险登记为未证（低风险推断：KJNodes 衍生名与本机已装 `ComfyUI-KJNodes` 的同名节点存在理论撞车面，须装后以启动日志重复注册报错验收）。
- **功能重叠**：与已装 `ComfyUI-KJNodes`（crop/mask 域）、`ComfyUI-RMBG`（RemoveBG）、`ComfyUI_Impact_Pack` 等功能重叠未证——本轮未核其节点清单；重叠不构成安装障碍，仅影响工作流选型。
- **与 RoundAbout / 网关**：上轮已证三仓零引用本节点包；本仓结构亦无对 RoundAbout `models.yaml` 的依赖声明。安装不需要改注册表、不需要改网关。

## ④ 未证项清单

1. `ComfyUI_Hjh_nodes` 是否要求 ComfyUI ≥ 0.50.0（或有上限）——无显式声明，仅 `b1d071b` 对齐信号；"先升后装"为推荐顺序，未写死断言。
2. 其余 24 个已装 custom_nodes 的 `NODE_CLASS_MAPPINGS` 逐名对拍——未逐一现读，类名撞车整体未证（尤其与 `ComfyUI-KJNodes` 的 KJNodes 衍生名）。
3. 可选域（face/model/segment/mask）在宿主两 venv 下的实际降级情况——须装后以启动日志 `可选域导入失败` 警告验收，未证。
4. `requirements.txt` 14 声明与现有两 venv（torch 2.13+cu130、sm89/sm120）的实际冲突（onnxruntime-gpu / av / numba 等）——未核 venv 现装版本，未证。
5. 仓内 `.collab/architect/` 与 `.scratch/AV-S/` 的开发产物随 clone 落入 custom_nodes 是否有副作用——未核，未证（建议 clone 后核查这两个目录是否可剔除，但本轮只读不执行）。
6. `requirements_old.txt` 的内容与用途——未读，未证。
7. 35 条提交之后是否有更新提交——WebFetch commits 页面可能分页截断，ls-remote HEAD `cea359f…` 与页面最新条目一致，但提交总数未穷举。

## ⑤ 交付自检

- 唯一写入：本报告 `.collab/evidence/PETERCHAM-HJH-NODES-VERIFY-20261228.md`。
- 零 git 写操作、零 fetch/克隆、零重启/杀进程、零 prompt 提交。远端面仅绕代理 `git ls-remote` + WebFetch 现读。

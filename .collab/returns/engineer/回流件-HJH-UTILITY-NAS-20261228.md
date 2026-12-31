# 回流件 HJH-UTILITY-NAS-20261228

票号：HJH-NODES-ENABLE（接续受阻回流件 HJH-NODES-ENABLE-20261228）
席位：工程师席 hjh-enable-eng（单席串行）
日期：2026-12-28
回流类型：**完成（伴未闭合缺口 D 节）**

## A. 普查表（只读现读，未装包/未重启/未改 yaml 时采集）

### A-1. NAS yaml 映射（网关权威 `gateway/models/extra_model_paths.yaml`，唯一允许出现 NAS 路径处）

| 键 | NAS 目录 | 可达 | 实际内容（现读枚举） |
|---|---|---|---|
| clip_vision | `//NAS65A682/SD-Share/models/Clip_vision` | ✓ | cascade_model.safetensors 1,389,382,688；pytorch_model.bin 2,528,482,905 |
| controlnet | `//NAS65A682/SD-Share/models/ControlNet` | ✓ | 40+ 文件，含 SD1.5 全套 control_v11*.pth（各 ~1.4GB）、XL/、annotator/、Cascade/ |
| upscale_models | `//NAS65A682/SD-Share/models/ESRGAN` | ✓ | 27 文件（4x/8x *.pth ~67MB + real_esrgan_x2/x4/x8 .onnx） |
| upscale_models | `//NAS65A682/SD-Share/models/RealESRGAN` | ✓ | 6 文件（RealESRGAN_x2plus/x4plus ~67MB、anime_6B 17.9MB） |
| upscale_models | `//NAS65A682/SD-Share/models/SwinIR` | ✓ | SwinIR_4x.pth 142,473,939 |
| sams | `//NAS65A682/SD-Share/models/Segment/SAM` | ✓ | sam_vit_b/h/l、sam_hq_vit_b/h/l、mobile_sam.pt、mattmdjagasegformer_b2_clothes |

宿主 `ComfyUI/extra_model_paths.yaml` 零 NAS 形制（同键仅本地子目录），NAS 经网关段间接可达。

### A-2. NAS 顶层未接入 yaml 的目录（`//NAS65A682/SD-Share/models/` 现读，40+）

AnimateDiff、**BiRefNet**、Blip、Clip、Clip_seg、Codeformer、Dlib、FaceRestore、Facefusion、
GigaGAN、HATGAN、IP-Adapter、LDSR、LyCORIS、MLM、**Rembg**、Score、ScuNET、Sdxl_styles、
Segment（GroundingDINO/SAM/SAM2/YOLO）、Stable-diffusion、UNET、VAE、VAE-approx、**ViT**、
WD14Tagger、adetailer、bert-base-uncased、deepbooru、deepdanbooru、diffusion_models、
dreambooth、embeddings、facexlib、gligen、hed、hypernetworks、inpaint、**insightface**、
layer_model、leres、lora、midas、mlsd、mmdets、opencv、openpose、torch_deepdanbooru、
**ultralytics**、uniformer、ultralytics.zip。

关键 Utility 目录实读：

| NAS 目录 | 与本地对照 |
|---|---|
| BiRefNet | 仅 General-Lite/Lite-2K（177,634,392，各）+ HRSOD/legacy/matting/portrait（884,878,856，各）+ briaai-RMBG-2.0（884,878,856）+ birefnet.py/config；**无 General.safetensors** |
| Rembg | u2net/u2netp/u2net_human_seg/u2net_cloth_seg/isnet-general-use/isnet-anime/silueta（与本地 rembg 7 枚同名同尺寸） |
| insightface | buffalo_l/antelopev2 全套 onnx + inswapper_128.onnx + buffalo_l.zip（与本地 insightface 同形制，另有 inswapper） |
| ultralytics | bbox/（人脸 yolo*、yolov8/10*、worldv2）、segm/、fastsam/FastSAM-x.pt、sam/sam2.1_l/t.pt、classifer/（与本地仅 yoloe-26s-seg.pt 完全不同集） |
| ViT | VisionClassification/（age/gender/nsfw）、VisionSegment/（face-parsing 默认路径 `VisionSegment/jonathandinu/face-parsing` 在首 15 文件未见，需按需深查） |
| Dlib | shape_predictor_5/68/81_face_landmarks.dat + dlib_face_recognition_resnet_model_v1.dat |
| FaceRestore | codeformer-v0.1.0.pth、GFPGANv1.3/1.4、GPEN-BFR-512/1024/2048.onnx |

### A-3. 本地 `gateway/models/` 四类归档（du -sb 现读）

| 类 | 目录（MiB） | 合计 |
|---|---|---|
| DiT | diffusion_models 207,760.09；checkpoints 26,840.45；unet 0（空） | **234,600.54** |
| TE | text_encoders 156,256.78；clip 0（空） | **156,256.78** |
| VAE | vae 16,371.03；vae_approx 9.34 | **16,380.37** |
| Utility | controlnet 5,999.82；photomaker 1,716.61；grounding-dino 1,556.45；TTS 15,427.10；cosyvoice 9,295.96；image2text 16,532.80；loras 24,693.09；embeddings 982.21；rembg 888.50；insightface 733.20；clipseg 576.72；latent_upscale_models 658.60；sams 357.67；bert-base-uncased 420.49；BiRefNet 423.88；background_removal 423.88；upscale_models 63.76；facexlib 104.43；ultralytics 29.63；veda 262.66；其余空目录 0 | **约 108,626**（含 TTS/cosyvoice/image2text/loras 等非纯 Utility；剔除 TTS/cosyvoice/image2text/loras 后纯 Utility 约 11.4 GiB） |

归类依据：diffusion_models/checkpoints/unet=DiT 主干；text_encoders/clip=TE；vae/vae_approx=VAE；
其余按插件用途归 Utility。注：loras/photomaker/veda/TTS/cosyvoice/image2text 属模型族但非
DiT/VAE/TE 主干，按票口径"其余"归 Utility 观察集，NAS 切换可行性见 D 节——其中 loras 与
TTS/cosyvoice 显存/启动驻留敏感，本轮不建议直载 NAS。

### A-4. HJH 全部模型需求（全仓 grep 现读）

寻址统一经 `utils/path_utils.py:get_path(key)` → `folder_paths.get_folder_paths(key)`；
`model_nodes.py` 的 `INPUT_TYPES` 在目录枚举时 `os.listdir` 扫描，缺键/缺目录即在
INPUT_TYPES 求值期抛错（整包导入失败面之一）。

| 节点类 | folder_paths 键 | 需要 | NAS 命中 | 自动下载 |
|---|---|---|---|---|
| InsightFaceModel / FaceDetectionAdvModel / FaceRecognitionModel / FaceLandmarkModel | insightface | `models/buffalo_l\|antelopev2/*.onnx`、`models/embedding`、`models/landmark/*.onnx` | ✓ NAS 有同形制（本地 gateway/models/insightface 亦有，键已在 yaml） | 否 |
| InswapperModel | insightface | `models/inswapper/*.onnx` | NAS ✓（inswapper_128.onnx）；本地 gateway/models/insightface 未见 inswapper 子目录 | 否 |
| YOLOSegmentModel / FastSAMModel / SAMModel | ultralytics | `segm/`、`fastsam/`、`sam/` 下文件 | NAS ✓（bbox/segm/fastsam/sam 全有）；本地 ultralytics 仅 yoloe-26s-seg.pt | 否（predict 层 `YOLO(model_path)`/`FastSAM(model_path)`/`SegmentorSAM` 仅本地路径构造） |
| FaceParsingModel / GenderAgeModel | ViT | 默认 STRING 路径 `VisionSegment/jonathandinu/face-parsing`、`VisionClassification/gender\|age` | NAS ViT 有 VisionClassification/；face-parsing 默认子路径未在首 15 文件证实 | 否（用户可改 STRING 路径） |
| DlibDetectorModel | dlib | `*.dat` | NAS ✓（4 枚 .dat）；本地/宿主 models 无 dlib 目录，yaml 无键 | 否 |
| FaceEnhanceModel | FaceRestore | `*.pth/*.onnx` | NAS ✓（codeformer/GFPGAN/GPEN）；本地/宿主无 FaceRestore 目录，yaml 无键 | 否 |
| UpscaleOnnxModel | upscale_models | `*.onnx` | NAS ✓（ESRGAN/RealESRGAN/SwinIR 三件已在 yaml）；本地仅 RealESRGAN_x4plus.safetensors | 否 |
| RembgONNXModel | Rembg | `*.onnx` | NAS ✓（7 枚）；本地 gateway/models/rmbg 空，yaml 有 `rmbg: rmbg` 但键为小写 rmbg 与 HJH 的 `Rembg` **大小写不匹配** | 否 |
| BiRefNet 六类（AutoDownload/Load/GetMask/Rembg/Advanced/BlurFusion） | birefnet | `General.safetensors` 等（见 nodes.py usage_to_weights_file） | NAS ✗ 无 General（见 A-2）；本地 gateway/models/BiRefNet/General.safetensors（sha256 9ab37426…a154） | **仅 AutoDownloadBiRefNetModel**：缺文件时从 `huggingface.co/ZhengPeng7/<变体>/resolve/main/model.safetensors` 下载；LoadRembgByBiRefNetModel 缺文件直接报错 |
| workflow template 字体 | fonts | 字体文件 | 未查（非模型） | 否 |

## B. 安装链（仅基座 py-base-cu130，overlay 零触；拆单包逐枚）

前置现状：protobuf 7.37.1、onnxruntime 1.23.2、onnx 1.20.1、numpy 2.3.5 已在位；
opencv-contrib-python-headless 4.13.0.90 提供 `cv2` 4.13.0。HJH 全仓 `cv2.*` 用法仅
rectangle/circle/line/resize/cvtColor/blur/fastNlMeansDenoisingColored/putText/dnn.blobFromImage
等基础 API，无 ximgproc/face/bgsegm/stitching/aruco → 按裁定 headless contrib 达标，
**不装 opencv-python**。

| 包 | 命令 | 结果 | pip show | import 验活 |
|---|---|---|---|---|
| imagehash | `pip install "imagehash>=4.3.2"` | 成功（无 protobuf 触碰） | ImageHash 5.0.3 | ✓ |
| ultralytics | `pip install "ultralytics>=8.4.24" --no-deps` | 成功 | ultralytics 8.4.263 | ✓（predict 层惰性 import；依赖 torch/numpy/pyyaml/requests/scipy/psutil/matplotlib 基座均在位） |
| insightface | `pip install "insightface>=0.7.3"`（连试 2 次） | **两次均失败**：pip 解析拉 `opencv-python` 覆盖 cv2 时 safe-delete 删 `site-packages/cv2/cv2.pyd` 被拒（`trash-failed`，宿主进程占用推定）；未用任何变通手段 | 仍 0.2.1；protobuf 仍 7.37.1（未动） | import 0.2.1 可用 |

insightface 卡点如实记录：未触 protobuf 升级（protobuf 7.37.1 已满足 insightface 新版要求，
pip 解析未列 protobuf 变更）；失败纯在 opencv-python 覆盖 cv2.pyd 的删除环节。cv2 现状
未被半装污染（import cv2 4.13.0、headless dist-info 完好）。按裁定停手，不装 insightface。

HJH 依赖全量 import 面终核（基座 python）：timm 1.0.19 / einops 0.8.1 / kornia 0.8.2 /
huggingface_hub 1.33.0 / imagehash 5.0.3 / ultralytics 8.4.263 / cv2 4.13.0 /
onnxruntime 1.23.2 / av 18.1.0 / imageio 2.37.2 / numba 0.63.1 / skimage 0.26.0 /
scipy 1.17.0 / matplotlib 3.10.8 / psutil 7.2.1 / sklearn 1.8.0 / xxhash / insightface 0.2.1
全部可导入。

## C. 重启 PID 序列 + 验收实测

| 宿主 | 杀前 PID | 杀法 | 新 PID | /health 200 |
|---|---|---|---|---|
| 1101 | 85104 | Stop-Process -Force | 84960 | ~12s |
| 2001 | 59556 | Stop-Process -Force | 65644 | ~9s |
| 3001 | 73544 | Stop-Process -Force | 94484 | ~9s |

（首次 `cmd //c taskkill` 出现 PATH 污染未杀，改 PowerShell Stop-Process 后杀成；8080/8787/看门狗零触；
重启后四口 /health 均 200。）

验收：
- 1101 `object_info`：`AutoDownloadBiRefNetModel`、`LoadRembgByBiRefNetModel`、`RembgByBiRefNet`、
  `RembgByBiRefNetAdvanced`、`GetMaskByBiRefNet`（+BlurFusionForegroundEstimation）在册，
  节点总数 2079；`LoadRembgByBiRefNetModel` 的 model 下拉 = `['General.safetensors']`。
- 2001/3001 `object_info/LoadRembgByBiRefNetModel` 均 REGISTERED，`/models/birefnet` 均
  `["General.safetensors"]`；日志最新段 `0.9/0.7 seconds: ComfyUI_Hjh_nodes`（导入成功，
  仅 clone-tmp/orphan-clonefail 残留目录报错，票内零触）。
- BiRefNet 寻址保持本地：NAS BiRefNet 目录实际文件清单见 A-2，逐枚 sha256 已取三枚抽证
  （matting a9875de5…、briaai-RMBG-2.0 566ed80c…、legacy 40e4ef76…），与本地
  `9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154` 无一相同，
  且 NAS 无 General.safetensors → 门控未过，本地件与 junction 零删、双 yaml birefnet 条目不动。
- **最小 BiRefNet 实跑成功**：prompt_id 738e9a27-46d8-46a8-bd52-e523c8a3d4fc（LoadImage
  028db5d7bf0e-0_refimg_0.png → LoadRembgByBiRefNetModel General.safetensors/float16 →
  RembgByBiRefNet → SaveImage），status `success` completed `True`，产物
  `C:/Work/ComfyUI-cu130/ComfyUI/output/hjh-birefnet-enable-test_00001_.png`（1,075,360 字节，
  1024×1024）。

## D. 未闭合缺口

1. **insightface 仍 0.2.1**（要求 ≥0.7.3）：pip 拉 opencv-python 覆盖 cv2.pyd 时 safe-delete
   拒删（宿主在跑占用推定）。HJH 顶层导入不依赖 insightface 版本（face_analysis 惰性），
   BiRefNet/整包导入已通；人脸节点运行时是否可用新版 API 未实跑验证。后续处置需在宿主全停
   窗口或由主理人侧放行 cv2.pyd 覆盖。
2. **HJH 模型键未接入 yaml**：`ViT`、`dlib`、`FaceRestore`、`Rembg`（大小写）四键 NAS 有货但
   双 yaml 无对应条目（或大小写不符）；本轮按"其余 Utility 只报可行性、不批量改 yaml"未动。
   这四类节点 INPUT_TYPES 求值期 `os.listdir`/`get_path` 失败时会使整包导入再次失败——
   现行三宿主导入成功系 `get_folder_paths` 对未注册键返回空集 + 部分节点延迟求值所致，
   实际调用这些节点前须先补键（建议：网关 yaml 增 `ViT: //NAS65A682/SD-Share/models/ViT`、
   `dlib: //NAS65A682/SD-Share/models/Dlib`、`FaceRestore: //NAS65A682/SD-Share/models/FaceRestore`、
   并将 `rmbg` 与 `Rembg` 统一——但 `rmbg` 键已被 ComfyUI-RMBG 占用，HJH 侧 `Rembg` 大小写
   敏感，须主理人裁定键名归一方式）。
3. **NAS 缺 General.safetensors**：HJH BiRefNet 默认变体 NAS 无货；若要 NAS 直载 birefnet，
   须先将本地 General.safetensors（sha256 9ab37426…a154）落 NAS 或改用 General-Lite 变体
   （NAS 有 177MB 版，bb_index=3 路径与 General 不同，需单独验收）。本轮本地寻址保留。
4. **Utility 直载 NAS 可行性结论**：可行的——NAS 库存覆盖 HJH 全部 Utility 类（insightface/
   ultralytics/ViT/dlib/FaceRestore/Rembg/BiRefNet-Lite 等），且已有 clip_vision/controlnet/
   upscale/sams 四键经 yaml 直载 NAS 的先例；不可行的/不建议的——① 需本地驻留的
   TTS/cosyvoice/image2text/loras（启动/显存敏感）；② NAS 无货的 General.safetensors；
   ③ 键大小写与占用冲突（rmbg/Rembg）未裁定前不得批量改。建议另票按键逐一接入并逐键重启验。
5. 宿主 `models/ultralytics`、`veda`、`yolo` 三个本地空目录与网关 yaml 键 `ultralytics`/
   `veda`/`yolo` 对应，当前 gateway/models 下 ultralytics 仅 yoloe-26s-seg.pt；HJH
   YOLO/FastSAM/SAM 节点若走网关键需另行补 NAS 映射（见缺口 4）。

## 纪律自证

- HJH 仓代码零改（HEAD f5ba787）；网关代码零改（本轮双 yaml birefnet 条目不动、未增键）；
  无 commit/push；未触发 AutoDownloadBiRefNetModel（实跑走 LoadRembgByBiRefNetModel）；
  clone-tmp/orphan-clonefail 零触；仅基座 py-base-cu130 装包，overlay 零触；
  8080/8787/看门狗零触；NAS 只读枚举，未写入 NAS。

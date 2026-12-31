# 回流件 HJH-NAS-AI-RESOURCE-20261228（只读普查）

票号：HJH-NODES-ENABLE 接续（四键接入与 BiRefNet General 落 NAS 前置核查）
席位：工程师席 hjh-enable-eng
日期：2026-12-28
纪律执行：零写 NAS、零下载、零装包、零改 yaml、零重启、零进程操作、零 git。全部结论独立现读。

## 一、路径可达性与顶层结构

`\\Nas65a682\ai\Resource\Models` **可达**（ls EXIT 0）。顶层 22 个目录（无文件）：

3D、CKPT、Clip、ControlNet、CosyVoice、External、Face、IPAdapter、LLM、LoRA、Local、
Music、OCR、OmniGen、SLM、Segment、Speech、Style、T5、Upscale、VAE、transformers。

与 `//NAS65A682/SD-Share/models/`（40+ 旧式目录）**不是同库不同路径**：顶层命名体系完全
不同（新路径按模型族：Face/Clip/ControlNet/VAE；旧路径按插件键：ViT/Dlib/FaceRestore/Rembg/
BiRefNet），且新路径下不存在 ViT/Dlib/FaceRestore/Rembg/BiRefNet 任何同名目录
（find -iname 深查仅命中 Local/background_removal/birefnet.safetensors 与 Clip 内 ViT 模型文件）。
新路径总体量 `du -sh` 实测 4.2T（扫描 SD-Share 时超时中止，未取其总量，不臆报）。

## 二、四键逐项核查（需求文件为行，两 NAS 为列）

HJH 需求口径（model_nodes.py 现读）：ViT 须 `VisionSegment/jonathandinu/face-parsing` 与
`VisionClassification`（age/gender/nsfw）；dlib 须 shape_predictor_5/68/81 +
dlib_face_recognition_resnet_model_v1.dat；FaceRestore 须 codeformer-v0.1.0.pth、
GFPGANv1.3/1.4、GPEN-BFR-512/1024/2048.onnx；Rembg 须 u2net/u2netp/u2net_human_seg/
u2net_cloth_seg/isnet-general-use/isnet-anime/silueta。

### 2.1 ViT

| 需求文件 | `\\Nas65a682\ai\Resource\Models` | `//NAS65A682/SD-Share/models/ViT` |
|---|---|---|
| VisionSegment/jonathandinu/face-parsing/（config.json、preprocessor_config.json、quantize_config.json、pytorch_model.bin、jonathandinu-face-parsing.safetensors） | **缺失**（无 ViT 目录） | **有**（5 文件全在） |
| VisionClassification age（circulus/vits-age-gender-detect、nateraw/vit-age-classifier、dima806/facial_age_image_detection） | **缺失** | **有** |
| VisionClassification gender（rizvandwiki/gender-classification） | **缺失** | **有** |
| VisionClassification nsfw（Falconsai-nsfw_image_detection.safetensors） | **缺失** | **有** |
| 补充：VisionSegment/briaai-RMBG-1.4、facebook-maskformer-swin-base-coco、VisionDetection/google-owlv2 | 缺失 | 有 |

结论：ViT 唯一来源 = SD-Share。`Face/Classification/gender_age.onnx`（1.26MB）与
`Face/Segmentation/faceparsing.onnx`（324.55MB）是新路径同类但**非 HJH 键期望的 HF 目录
结构**，不能直接满足 FaceParsingModel/GenderAgeModel 的默认 STRING 路径。

### 2.2 dlib

| 需求文件 | `\\Nas65a682\ai\Resource\Models` | `//NAS65A682/SD-Share/models/Dlib` |
|---|---|---|
| shape_predictor_5_face_landmarks.dat（9,150,489） | **缺失** | 有 |
| shape_predictor_68_face_landmarks.dat（99,693,937；sha256 fbdc2cb8…11b92f） | **缺失** | 有 |
| shape_predictor_81_face_landmarks.dat（19,743,860） | **缺失** | 有 |
| dlib_face_recognition_resnet_model_v1.dat（22,466,066） | **缺失** | 有 |

结论：dlib 唯一来源 = SD-Share，4/4 全命中。新路径 Face/Detection 有 retinaface/scrfd/yunet
等现代检测器但无 dlib .dat。

### 2.3 FaceRestore

| 需求文件 | `\\Nas65a682\ai\Resource\Models/Face/Enhancement` | `//NAS65A682/SD-Share/models/FaceRestore` |
|---|---|---|
| codeformer-v0.1.0.pth（376,637,898；sha256 1009e537…5684b7） | **缺失**（仅 codeformer.onnx 359.49MB，sha256 21710e7a…b550f，格式不同） | 有 |
| GFPGANv1.3（348,632,874） | 部分：gfpgan_1.3.onnx（324.53MB，格式不同） | 有 .pth |
| GFPGANv1.4（348,632,874 .pth / 340,256,690 .onnx） | 部分：gfpgan_1.4.onnx（324.53MB） | 有 .pth 与 .onnx |
| GPEN-BFR-512.onnx（284,244,491） | 部分：gpen_bfr_512.onnx（271.17MB） | 有 |
| GPEN-BFR-1024.onnx（285,101,993） | 部分：gpen_bfr_1024.onnx（271.99MB） | 有 |
| GPEN-BFR-2048.onnx（285,469,146） | 部分：gpen_bfr_2048.onnx（272.35MB） | 有 |

结论：FaceRestore 需求文件名/格式**唯一来源 = SD-Share**；新路径 Face/Enhancement 有同类
.onnx 变体（命名与尺寸均不同），HJH FaceEnhanceModel 的 `os.listdir` 枚举可扫到 .onnx，
但不能宣称"同文件命中"——接入时若指新路径，节点将枚举到的是 gfpgan_1.*.onnx /
gpen_bfr_*.onnx / codeformer.onnx / restoreformer_plus_plus.onnx 这批，需单独验证
FaceEnhance 预测器对这些文件的兼容性。

### 2.4 Rembg

| 需求文件 | `\\Nas65a682\ai\Resource\Models` | `//NAS65A682/SD-Share/models/Rembg` |
|---|---|---|
| u2net.onnx（175,997,641；sha256 8d10d2f3…12b491） | **缺失** | 有（与本地 gateway/models/rembg/u2net.onnx sha256 逐字相同） |
| u2netp.onnx（4,574,861） | 缺失 | 有 |
| u2net_human_seg.onnx（175,997,641） | 缺失 | 有 |
| u2net_cloth_seg.onnx（176,194,565） | 缺失 | 有 |
| isnet-general-use.onnx（178,648,008） | 缺失 | 有 |
| isnet-anime.onnx（176,069,933） | 缺失 | 有 |
| silueta.onnx（44,173,029） | 缺失 | 有 |

结论：Rembg 唯一来源 = SD-Share，7/7 全命中。新路径无任何 u2net/isnet/silueta 文件。

## 三、BiRefNet / General

### 3.1 `\\Nas65a682\ai\Resource\Models` 侧

- 无 BiRefNet 目录；唯一 BiRefNet 权重：`Local/background_removal/birefnet.safetensors`
  （444,473,596 字节），**sha256 = 9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154
  与本地 `gateway/models/BiRefNet/General.safetensors` 及 `gateway/models/background_removal/birefnet.safetensors`
  逐字一致**——即 General 权重本体已在新 NAS 路径（文件名 birefnet.safetensors，非 General.safetensors）。
- `Local/` 其余：diffusion_models、loras、text_encoders、vae（本轮未深挖，属主干类）。

### 3.2 `//NAS65A682/SD-Share/models/BiRefNet` 侧（逐枚 sha256 现读）

| 文件 | 字节数 | sha256 | 与本地 General 一致？ |
|---|---|---|---|
| General-Lite-2K.safetensors | 177,634,392 | aa2e4a5a…46021d | 否 |
| General-Lite.safetensors | 177,634,392 | 4417d897…52d0815 | 否 |
| ZhengPeng7-BiRefNet-HRSOD.safetensors | 884,878,856 | dcc61b9f…5034b8c | 否 |
| ZhengPeng7-BiRefNet-legacy.safetensors | 884,878,856 | 40e4ef76…d9a42cc | 否 |
| ZhengPeng7-BiRefNet-matting.safetensors | 884,878,856 | a9875de5…46c25bb | 否 |
| ZhengPeng7-BiRefNet-portrait.safetensors | 884,878,856 | 4a4eb3a5…d97182 | 否 |
| briaai-RMBG-2.0.safetensors | 884,878,856 | 566ed80c…02c3a7 | 否 |

**SD-Share 无 General.safetensors，7 枚无一同 sha256**。General 唯一来源 =
`\\Nas65a682\ai\Resource\Models\Local\background_removal\birefnet.safetensors`。

## 四、两 NAS 路径合并对照与同库/重复关系证据

- **不是同库**：命名体系与内容组织不同；新路径 4.2T 为现行主库，SD-Share 为旧 SD 共享库。
- **重复存同一批 Utility 权重：否（四键层面）**——ViT/dlib/FaceRestore/Rembg 的需求文件
  全部只在 SD-Share 一处；新路径 Face/* 是另一批现代 onnx 模型（命名/格式/尺寸均不同）。
- **同名文件 sha256 抽证**：u2net.onnx 在 SD-Share 与本地 gateway/models/rembg 逐字相同
  （8d10d2f3…12b491）；birefnet.safetensors 在新 NAS Local/ 与本地两处逐字相同
  （9ab37426…a154）。两处 NAS 之间无同名文件可比对（路径互斥），故"两处重复"不成立。
- 新路径顶层还有哪些未接入 yaml 的 Utility 类目录：Face（人脸检测/识别/换脸/修复/分割，
  与 HJH 人脸域同类但键形制不同）、Segment（sam3.1_multiplex_fp16.safetensors）、Upscale
  （SeedVR2）、External（Landmark3D）、OCR、Clip/vision_encoders、ControlNet、IPAdapter、
  Style 等——均为新路径独有，未接入网关权威 yaml。

## 五、接入建议（供主理人裁定，本轮零改 yaml）

| 键 | 建议指向 | 理由 |
|---|---|---|
| ViT | `\\Nas65a682\ai\Resource\Models` 侧**无** → 指向 `//NAS65A682/SD-Share/models/ViT` | 唯一来源；face-parsing 默认子路径与 VisionClassification 全在 |
| dlib | `//NAS65A682/SD-Share/models/Dlib` | 唯一来源，4/4 命中 |
| FaceRestore | `//NAS65A682/SD-Share/models/FaceRestore` | 需求文件名/格式唯一来源；新路径 Face/Enhancement 的 .onnx 变体需单独兼容性验证后才可替代 |
| Rembg | `//NAS65A682/SD-Share/models/Rembg` | 唯一来源，7/7 命中；**独立键名 `Rembg`（大写 R）指向 NAS，不改既有小写 `rmbg`**（rmbg 已被 ComfyUI-RMBG 占用） |
| birefnet | `\\Nas65a682\ai\Resource\Models\Local\background_removal` | General 本体已在（sha256 一致），但文件名是 `birefnet.safetensors` 而 HJH `LoadRembgByBiRefNetModel` 枚举/选文件按文件名——**接入前须在 NAS 侧另存为 `General.safetensors`**（复制 + sha256 校验门 9ab37426…a154），或在接入票内裁定改用文件名映射。未落位前 birefnet 保持本地寻址，零删 |

建议接入顺序：先落 NAS `General.safetensors`（新路径）→ 网关权威 yaml 增 birefnet NAS 条目
+ 宿主 yaml 派生 → 重启验 `/models/birefnet`；四键随后逐键接入并逐键重启验
`INPUT_TYPES` 求值（缺键时整包导入失败，须逐键验证而非批量）。

## 纪律自证

零写 NAS、零下载、零装包、零改 yaml、零重启、零进程操作、零 git；唯一落盘本回流件。

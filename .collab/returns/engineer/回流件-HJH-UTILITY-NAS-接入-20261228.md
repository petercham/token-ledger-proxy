# 回流件 HJH-UTILITY-NAS-接入-20261228

票号：HJH-NODES-ENABLE 接续（四键接入 + BiRefNet General 落 NAS）
席位：工程师席 hjh-enable-eng（单席串行）
日期：2026-12-28
回流类型：**完成（伴一未闭合项：DlibDetectorModel 仓内未注册）**

## 一、NAS 落位 sha256 对账（General）

- 源：`\\Nas65a682\ai\Resource\Models\Local\background_removal\birefnet.safetensors`
  （444,473,596 字节，mtime Sep 10 19:43，未动）
- 目标：`\\Nas65a682\ai\Resource\Models\Local\background_removal\General.safetensors`
  （复制另存，禁止移动；444,473,596 字节）
- sha256 目标 = 源 = 本地 `gateway/models/BiRefNet/General.safetensors` =
  `9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154` ✓
- 注：主理人中途读到 56,623,104 字节为复制写入中间读数；21:08 后现读完整并过门。

## 二、双 yaml 改动 diff 面

### 网关权威 `gateway/models/extra_model_paths.yaml`

```diff
     birefnet: |
         BiRefNet
+        //Nas65a682/ai/Resource/Models/Local/background_removal
+    # HJH 四键（model_nodes.py get_path 现读键名 ViT/dlib/FaceRestore/Rembg，
+    # 唯一来源 = SD-Share 旧库；Rembg 大写独立键，不改小写 rmbg）
+    ViT: //NAS65A682/SD-Share/models/ViT
+    dlib: //NAS65A682/SD-Share/models/Dlib
+    FaceRestore: //NAS65A682/SD-Share/models/FaceRestore
+    Rembg: //NAS65A682/SD-Share/models/Rembg
```

birefnet 本地 `BiRefNet` 条目保留为首行，NAS 追加行在后（同键多行追加先例：
clip_vision/controlnet/upscale_models/sams）。本地 `gateway/models/BiRefNet/General.safetensors`
与 junction 零删。

### 宿主 `ComfyUI/extra_model_paths.yaml`

同形制同步誊写（base_path 绝对指向 gateway/models，NAS 绝对路径原样保留）：
birefnet 两行（BiRefNet + NAS background_removal）+ 四键四行。双 yaml YAML 解析核
birefnet/ViT/dlib/FaceRestore/Rembg 五键一致。

## 三、键名/类名现读确认

HJH `model_nodes.py` get_path 现读：`ViT`（:317/:337）、`dlib`（:361）、
`FaceRestore`（:425）、`Rembg`（:485）——与裁定一致，无漂移。
类名：FaceParsingModel、GenderAgeModel、DlibDetectorModel、FaceEnhanceModel、
RembgONNXModel。

## 四、四键逐键验实测（1101 先行 → 2001/3001）

### A. birefnet NAS 追加行

| 宿主 | 杀前 PID | 新 PID | /health | `/models/birefnet` | 日志 Adding extra search path birefnet |
|---|---|---|---|---|---|
| 1101 | 84960 | 93328 | 200 (~15s) | `["General.safetensors", "birefnet.safetensors", "put_background_removal_models_here"]` | 本地 BiRefNet + `\\Nas65a682\ai\Resource\Models\Local\background_removal`（c1101:25646-47） |
| 2001 | 65644 | 94944 | 200 (~12s) | 同上三项 | 本地 + NAS（c2001:11404-05） |
| 3001 | 94484 | 86896 | 200 (~12s) | 同上三项 | 本地 + NAS（c3001:10382-83） |

### B. 四键（双 yaml 一并改后重启 1101 验，再重启 2001/3001）

1101（杀前 93328 → 新 103856 → 复验杀 103856 → 新 86880）：

- 日志四键 Adding extra search path 全在（c1101:26228-31 与 26997-27000）；
- `object_info`（2083 节点）：FaceParsingModel ✓ / GenderAgeModel ✓ /
  FaceEnhanceModel ✓ / RembgONNXModel ✓ / DlibDetectorModel ✗（见未闭合项）；
- FaceEnhanceModel face_enhance_model 下拉 n=7，含
  `\\NAS65A682\SD-Share\models\FaceRestore\codeformer-v0.1.0.pth`、
  `GFPGANv1.3.pth` 等 NAS 文件；RembgONNXModel rembg_model 下拉 n=7，含
  `\\NAS65A682\SD-Share\models\Rembg\isnet-anime.onnx` 等；
- 无 `Cannot import ComfyUI_Hjh_nodes` / `IMPORT FAILED`（最新段
  `0.7 seconds: ComfyUI_Hjh_nodes`）。

2001（杀前 94944 → 新 69544）：四键 Adding 日志（c2001:11815-18）；
object_info 2083 节点，五类（FaceParsing/GenderAge/FaceEnhance/RembgONNX/
LoadRembgByBiRefNetModel）全 REGISTERED；`/models/birefnet` NAS 枚举三项。

3001（杀前 86896 → 新 31072）：四键 Adding 日志（c3001:10784-87）；
object_info 2084 节点，五类全 REGISTERED；`/models/birefnet` NAS 枚举三项。

8080 /health 全程 200；看门狗、8787 零触。

## 五、PID 序列汇总

1101：84960 → 93328 → 103856 → 86880
2001：65644 → 94944 → 69544
3001：94484 → 86896 → 31072

## 六、未闭合项

1. **DlibDetectorModel 在 object_info 中缺失**（三宿主同）：根因在 HJH 仓内而非接入——
   `__init__.py:63-80` 的 model_nodes 注册表未收录 `DlibDetectorModel`（亦未收录
   InswapperModel），且 `model_nodes.py` 无 `__all__`。dlib 键已接入且日志
   `Adding extra search path dlib \\NAS65A682\SD-Share\models\Dlib` 实证，NAS 侧
   4 枚 .dat 完好；但节点类未注册，属 HJH 仓注册缺口，**本票零改 HJH 仓**，
   需另票/上游补注册后才可验收该类。ViT/FaceRestore/Rembg 三键的节点类均已在册。
2. insightface 仍 0.2.1（上一轮卡点，见回流件 HJH-UTILITY-NAS-20261228 B 节）。

## 纪律自证

NAS 只写授权一处（General.safetensors 复制，源未动）；HJH 仓零改；网关代码零改
（仅两 yaml）；无 commit/push；未触发自动下载；8080/8787/看门狗零触；clone-tmp/
orphan-clonefail 零触；本地 BiRefNet 权重与 junction 零删。

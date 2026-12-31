# 回流件：TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1 阶段 1 dry-run

- 席位：工程师席（gateway-addr-dryrun-eng）
- 阶段：1（dry-run，零搬迁、零停机、零进程操作、零 git 写）
- 日期：2026-12-28
- 回流类型：**完成**（阶段 1 全项完成；U-3 硬门停手上报已在 §三明文登记，不阻塞清单与对账落盘，阻塞阶段 3 cosyvoice 处置）

## 一、落盘件（字节数）

| 件 | 字节 |
|---|---|
| `.collab/evidence/搬迁清单-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-DRYRUN-20261228.tsv` | 116,869 |
| `.collab/evidence/sha256对账报告-TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1-DRYRUN-20261228.md` | 73,868 |
| 生成脚本（.scratch 临时工作物）：`.scratch/TK-MAINT-GATEWAY-MODELS-UNIFIED-ADDRESSING-20261228-1/dryrun_hash.py` | 11,253（只读 hashlib 枚举，源目录零写） |

清单：451 件（A 345 + B 32 + B-SD 74），总字节 59,622,875,476（≈55.5 GiB）。
A 17,206,403,567（embeddings 289 + TTS 56 全量口径，含 2 个 0 字节文件）；
B cu130 八单体 13 文件 3,693,238,832（>0 字节仅 8 个 + 占位 5 个）；
B cu121 cosyvoice 19 文件 9,747,517,123；
B SD-ComfyUI 74 个 >0 字节文件 28,975,715,954（93 全量 − configs 11 排除 − 19 个 0 字节占位/`.no_exist` 占位删除意图）。

## 二、sha256 对账结论

- 网关 `gateway/models/` 现仅 7 子目录（checkpoints/clip/diffusion_models/loras/text_encoders/unet/vae），搬迁目标目录全部不存在：**网关侧同名文件 0 个，无去重候选**。
- 清单内部 sha256 重复组 **25 组**，已逐组登记（阶段 3「同 sha256 只留一份」依据）。最大组：119 件同 sha256 `5fec73b9…`（758,264 字节 cond/facade 产物）——阶段 3 去重须逐组裁定保留件，**本阶段不预判删除**（facade/cond 产物语义由主理人/架构席定案）。跨宿主同目标组：`sams/sam_vit_b_01ec64.pth`（cu130 与 SD-ComfyUI 同 sha256、同目标 `gateway/models/sams/`）——搬迁时同目标只留一份。
- 0 字节文件 7 个：A 级 2（embeddings 占位、TTS `.gitkeep`）+ 八单体占位 5，登记在对账报告 §一。

## 三、未证项核查结论（票 §2.6）

### U-3（硬门）：硬路径 — 停手上报

证据（grep 现读，cu121 实际消费方为 `ComfyUI_FL-CosyVoice3`，非票面预设的 TTS-Audio-Suite——cu121 无 TTS-Audio-Suite 安装）：

- `C:/Work/ComfyUI-cu121/ComfyUI/custom_nodes/ComfyUI_FL-CosyVoice3/utils/model_manager.py:39` `base_models_dir = folder_paths.models_dir`；`:46` `cosyvoice_dir = os.path.join(base_models_dir, "cosyvoice")`。
- `nodes/save_speaker.py:32`、`nodes/speaker_clone.py:29`、`nodes/speaker_instruct2.py:30`：`os.path.join(folder_paths.models_dir, "cosyvoice", "speaker")`。
- 全插件 grep `add_model_folder_path` / `get_folder_paths` / `get_filename_list`：**零命中**；全插件仅 4 处 `folder_paths.models_dir` 硬路径引用（上列）。
- README.md:68 明文：Models download automatically on first use to `ComfyUI/models/cosyvoice/`。

结论：**硬路径 `models_dir/cosyvoice`，非 `TTS` 键、非任何 folder_paths 键枚举**。按票 §2.6 硬门：**停手上报**。cosyvoice 收归处置（宿主 `models/cosyvoice` 改 junction 指向 `gateway/models/cosyvoice/` vs 另案）待主理人裁定，本席禁改插件代码、不擅自按键处置。清单中 cosyvoice 19 文件已按 `gateway/models/cosyvoice/` 目标预列（仅清单，不执行）。

### U-1：insightface 硬路径已证实

- `C:/Work/SD-ComfyUI/ComfyUI/custom_nodes/ComfyUI_IPAdapter_plus/utils.py:152`：`path = os.path.join(folder_paths.models_dir, "insightface")`（现行行号 152，设计引用 163 系版本差；语义一致）。`:153` `FaceAnalysis(name="buffalo_l", root=path, ...)`。
- 调用链已定位：`utils.py:146` `insightface_loader(provider)` ← `IPAdapterPlus.py:505`（`LoadIPAdapter` 预设加载）与 `IPAdapterPlus.py:568`（`INSIGHTFACE` 节点 `load_insightface`）。
- 结论：硬路径已证；宿主 `models/insightface` 改 junction 指向 `gateway/models/insightface/` 可达（设计 §2.4 定案维持）。

### U-2：IndexTTS-2.5 加载机制已定位（硬锚，非键枚举）

- `C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-IndexTTS-2.5/model_loader.py:6` 注释「模型目录约定：`<ComfyUI>/models/TTS/IndexTTS-2.5`」；`:49` `self._model_dir = os.path.join(self._models_root, "TTS", self.DEFAULT_DIRNAME)`；`:61-68` `_default_models_root()` 由文件相对路径向上 3 级拼 `models`。`models_root` 参数存在但全插件 grep 无注入调用（`get_shared_loader` 零参调用）。
- `indextts/utils/model_download.py:109-116` 的 `models--*` 目录为 `hf_cache/` 辅助模型（w2v-bert/campplus/bigvgan）下载缓存，非主权重定位。
- 结论：主权重走**相对路径硬锚 `models/TTS/IndexTTS-2.5`**（非 folder_paths 键、非 `TTS` 枚举）。A 级设计「宿主 `models/TTS` 搬空后删除」将使该路径失效——**须主理人/架构席裁定处置（junction vs 另案），本阶段不擅自处置**，已在对账报告 §五登记。`TTS/qwen3_tts/` 消费方未定位（未见插件 grep 命中，登记未证）。

### facexlib / image2text 消费方定位

- `facexlib`：SD-ComfyUI 与 cu130 custom_nodes grep 仅 `ComfyUI-Manager/model-list.json:2095-2130` 下载登记命中，**无任何插件代码消费**——登记未证，按硬路径类 junction 处置不阻塞（设计 §2.4 定案）。
- `image2text`：SD-ComfyUI custom_nodes grep **零命中**——登记未证，按 `gateway/models/image2text/` + junction 处置不阻塞（设计 §2.4/§四 定案）。

## 四、三宿主现状计数复核（现测 vs 普查基线 §二 / 设计 §二复核表）

| 宿主 models/ | 现测 | 基线 | 判定 |
|---|---|---|---|
| cu130 | 390 文件 / 369 >0 字节 | 390 / 369 | 一致 |
| cu121 | 47 文件 / 30 >0 字节 | 47 / 30 | 一致 |
| SD-ComfyUI | 93 文件 / 74 >0 字节 | 93 / 74 | 一致 |
| VLM 两份 .bin | 9,983,919,738 + 7,350,094,452 = 17,333,741,190 | 同 | 一致 |
| facexlib `detection_Resnet50_Final.pth` | 109,497,761 | 同 | 一致 |
| cu130 `models/.cache/` | 7 文件 | 7 | 一致（排除保留） |

- 基线不符项：**无**。普查基线 §②-B「TTS 14 文件 >100 KiB」、§②-D「cosyvoice 9 文件」为 >100 KiB 阈值口径，与全枚举 56/19 文件不冲突（设计修订 1 已订正）。
- cu130 现行 5 条 junction（checkpoints/diffusion_models/loras/text_encoders/vae → gateway）经 `find -type l` 复核在位。

## 五、阶段 2 / 3 前置判定

- 清单与对账：**可进入阶段 2 主理人核对**。
- 阶段 3 阻塞点（须主理人裁定后方可开窗）：
  1. U-3：cosyvoice 硬路径处置（junction / 另案）——硬门停手。
  2. U-2：IndexTTS-2.5 `models/TTS` 硬锚处置（junction / 另案）——A 级删除口径与插件硬锚冲突。
  3. 25 组重复 sha256 的保留件裁定（尤其 119 件 cond/facade 同哈希组）。

## 六、纪律自证

零搬迁、零删除、零 junction 换向、零 yaml/.gitignore/代码改动、零进程操作、零 git 写。仅只读枚举与进程内哈希；唯一落盘为 `.collab/evidence/` 两件 + 本回流件 + `.scratch/` 生成脚本。

# 回流件 HJH-NODES-REDEP-20261228（只读核查）

票号：HJH-NODES-ENABLE 接续（远端「重依赖治理」只读核查）
席位：工程师席 hjh-enable-eng
日期：2026-12-28
纪律执行：仅 `git fetch origin` + `git diff/show/log` 只读；零 checkout、零 reset、
零装包、零重启、零改 yaml、零改仓内文件、零 NAS 写入、零 AutoDownload。

## 一、远端 HEAD 与分叉关系

- 本地 HEAD：`f5ba787bc2c10e3898ef3486a661f1e6c268f986`（未动）
- 远端 HEAD（FETCH_HEAD）：`bbf7e098822ee4d3a7af0945af87e94b89b081f2`
- fetch 结果：`+ f5ba787...bbf7e09 main -> origin/main (forced update)`——**强推**
  （远端历史被重写，本地 f5ba787 不是远端新 HEAD 的祖先：`merge-base --is-ancestor`
  判定 DIVERGED；新 HEAD 为无父提交的根提交，`git log -1 --format=%P` 为空）。
- 领先提交数：`rev-list --count f5ba787..FETCH_HEAD` = **1**（但因强推/孤立根提交，
  语义上是整树重发而非单提交增量；本地 f5ba787 的提交不在远端历史中）。
- 新 HEAD 提交原文：
  - HASH：bbf7e098822ee4d3a7af0945af87e94b89b081f2
  - DATE：2026-12-28T21:10:23+08:00
  - AUTHOR：petercham <petercham@users.noreply.github.com>
  - SUBJECT：`Release: clean public tree from 321b721 (dependency governance closed; self-contained BiRefNet backend, no third-party dependency; tests included)`
  - BODY：空

## 二、新旧 diff stat（f5ba787..FETCH_HEAD，5 文件）

| 文件 | 变更 |
|---|---|
| face_nodes.py | 20 行改动（FaceSwapperV2 landmark 逐图 batch=1 修复 + iou_matched_boxes 变量改名） |
| requirements.txt | 10 行改动（仅 ultralytics 与 einops 下限放宽 + 注释） |
| tests/test_face_swapper_v2_landmark_batch.py | 新增 657 行（新测试） |
| tests/test_requirements_loose.py | 10 行改动 |
| tests/test_requirements_pin.py | 32 行改动 |

**无新/删文件**（除新增一测试文件）；`__init__.py`、`model_nodes.py`、
`predict/`（含 birefnet）**零 diff**——新版所谓「重依赖治理」实际只动 requirements
两处下限与 FaceSwapperV2 一处 bug 修复。

## 三、requirements 对比表

| 包 | f5ba787 | FETCH_HEAD (bbf7e09) | 变化 |
|---|---|---|---|
| ultralytics | >=8.4.24 | >=8.3.167 | 下限放宽（注释：本机实装 8.3.167 四模块导入实测全通；8.4.24 曾为 portable 实测上调） |
| einops | >=0.8.0 | >=0.7.0 | 下限放宽（注释：本机实装 0.7.0 rearrange 用法实测通过） |
| 其余 16 枚 | 同 | 同 | 无变化 |

逐项确认未动：`insightface>=0.7.3`（**未放宽**）、`opencv-python>=4.11.0.86`
（**未改 headless/可选**）、`imagehash>=4.3.2`（未降级）、timm/kornia/
huggingface_hub/av/imageio/numba/onnxruntime/scikit-image/scipy/matplotlib/
psutil/scikit-learn/xxhash/imageio-ffmpeg==0.5.1 全部同。

## 四、注册表 / 导入面结论

- `__init__.py` model_nodes 注册表：**零 diff**，仍未收录 `DlibDetectorModel`；
  `InswapperModel` 仍在注册表中（上一轮实测缺失系 `model_nodes.py` 无 `__all__`
  导致 `from .model_nodes import *` 未导出该类，fetch 后仍无 `__all__`，同问题未解）。
  即：上一轮未闭合的 DlibDetectorModel 注册缺口**新版未解决**。
- 顶层 import 治理：**无**。`model_nodes.py` 顶层仍直引 onnxruntime 与
  `predict.face_analysis`（insightface）等；`image_nodes.py` 顶层 imagehash 导入面
  未治理（此前整包 IMPORT FAILED 的根因仍在新版代码中，靠装 imagehash 解决）。
- `predict/birefnet`：**零 diff**，自带后端与寻址逻辑不变；五键
  （birefnet/ViT/dlib/FaceRestore/Rembg）yaml 接入不受新版影响。
- 唯一实质代码变更：FaceSwapperV2 landmark 逐图切片修复（batch 错位 bug）+
  对应新测试 `test_face_swapper_v2_landmark_batch.py`（657 行）。

## 五、与现行基座对账（py-base-cu130 现读既有状态）

| 要求（新版） | 现行基座 | 满足？ |
|---|---|---|
| imagehash >=4.3.2 | 5.0.3 | ✓ 已满足 |
| ultralytics >=8.3.167 | 8.4.263 | ✓ 已满足（且高于旧版地板 8.4.24） |
| einops >=0.7.0 | 0.8.1 | ✓ 已满足 |
| timm >=1.0.0 / kornia >=0.7.0 / huggingface_hub >=0.25.0 | 1.0.19 / 0.8.2 / 1.33.0 | ✓ 已满足 |
| opencv-python >=4.11.0.86 | cv2 由 opencv-contrib-python-headless 4.13.0.90 提供；`pip show opencv-python` 无记录 | ⚠ 功能满足（基础 cv2 API），pip 名义不满足——新版未改此条，现状不变 |
| insightface >=0.7.3 | 0.2.1（升版因 cv2.pyd 占用被 safe-delete 拒删失败） | ✗ 仍缺/仍冲突——新版未放宽、未惰性化，现状不变 |
| av/imageio/numba/onnxruntime/scikit-image/scipy/matplotlib/psutil/scikit-learn/xxhash | 18.1.0/2.37.2/0.63.1/1.23.2/0.26.0/1.17.0/3.10.8/7.2.1/1.8.0/3.6.0 | ✓ 已满足 |

结论：拉取新版**不需要改 yaml、不需要改仓内文件、不需要新装任何包**——依赖面
在新旧两版下对现行基座的满足情况完全相同（仅 insightface 与 opencv-python 名义
两项未变）。新版下限放宽只影响「换机器/重装」场景，不影响本机现行启用状态。

## 六、拉取建议

**暂不拉取，依据如下：**

1. 新版实质增量只有 FaceSwapperV2 landmark 逐图修复一处 + 测试；依赖治理名义
   上只有 ultralytics/einops 两处下限放宽（本机现装版本均已高于新旧地板）。
2. 未闭合项无一被解决：DlibDetectorModel 注册缺口、InswapperModel `__all__`
   导出缺口、insightface>=0.7.3 要求、opencv-python 名义要求、imagehash 顶层导入
   全部原样。
3. 强推孤立根提交（无父提交、本地 f5ba787 不在远端历史中）——拉取方式不能用
   fast-forward，须强制重置工作树，操作风险高于收益；且本地已按 f5ba787 完成
   启用与验收（BiRefNet 实跑 success、四键接入实证），换树须整轮重验。
4. 若后续确需 FaceSwapperV2 landmark 修复：建议单独开票，评估「强制重置到
   bbf7e09 后整轮重验（重启三宿主 + object_info + BiRefNet 实跑）」或「上游
   修复合并回 f5ba787 衍生线」二选一，由主理人裁定；本轮只读核查不执行。

## 纪律自证

仅 git fetch/diff/show/log 只读；工作树与 HEAD 零改（HEAD 仍 f5ba787）；
零装包、零重启、零 yaml 修改、零 NAS 写入、零 AutoDownload。

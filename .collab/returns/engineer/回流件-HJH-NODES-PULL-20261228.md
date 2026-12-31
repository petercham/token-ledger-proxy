# 回流件 · HJH-NODES-PULL-20261228

- 回流类型：完成
- 席位：工程师（hjh-pull-eng）
- 目标仓：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI_Hjh_nodes`（独立 git 仓，remote `https://github.com/petercham/ComfyUI_Hjh_nodes`）
- 范围：只拉取与核实；未重启任何宿主，未装任何依赖，未改任何权重 / extra_model_paths。

## 一、拉取过程

| 项 | 读数 |
|---|---|
| 拉取前 HEAD | `bb8e7e64d7a96359813410ac75b67e32179045a1`（`git status --short` 输出为空，工作树干净，`## main...origin/main`） |
| `git fetch origin` | 第 1 次即成功，FETCH_OK（重试次数 0） |
| FETCH_HEAD / origin/main | `f5ba787bc2c10e3898ef3486a661f1e6c268f986`，与核实值一致（未擅拉未核实版本） |
| fetch stderr | `+ bb8e7e6...f5ba787 main -> origin/main (forced update)` |
| 拉取后 HEAD | `f5ba787bc2c10e3898ef3486a661f1e6c268f986`（`git reset --hard origin/main`，未 merge、未 force-push） |
| 拉取后工作树 | `## main...origin/main`，干净 |
| HEAD 元数据 | 无 `parent` 行（干净树重发，与旧历史不相连）；提交信息：`Release: clean public tree from ce08119 (self-contained BiRefNet backend, no third-party dependency; tests included)` |

## 二、核实结果（只读 grep / ls 现读）

### 1. 第三方 BiRefNet 导入：生产代码零命中

- 导入形制正则 `^\s*(import|from)\s+.*ComfyUI_BiRefNet_ll`（含 `importlib.import_module` / `__import__` 变体）排除 `tests/` 后：**零命中**（exit=1）。
- 全树同形制仅 2 处，均在 `tests/test_birefnet_parity.py` 第 45–46 行，且被守卫包裹：`importlib.util.find_spec(UPSTREAM_MODULE) is None` 时 `skipTest`（第 36–39 行）；`ImportError` 时亦 `skipTest`（第 43–49 行）——即上游包未安装时该对拍测试跳过，不构成生产导入。
- 裸 `grep -rn "ComfyUI_BiRefNet_ll" --include="*.py"` 另有命中，均非导入：`predict/birefnet/` 下 14 个文件的第 1 行 SPDX 归属注释（`adapted from ComfyUI_BiRefNet_ll v1.1.4`，MIT 归属保留）与 `tests/test_no_birefnet_thirdparty_imports.py` 的门禁自检字符串 / 夹具。
- 结论：**自带后端已脱钩第三方运行时导入**；裸 grep 零命中不成立（归属注释与门禁测试保留字面量），以“导入形制零命中”为验收口径。

### 2. 自带后端在位

- `predict/birefnet/`：`__init__.py`、`config.py`、`dataset_const.py`、`nodes.py`、`util.py`、`models/{birefnet.py, backbones/{build_backbone,pvt_v2,swin_v1}.py, modules/{aspp,decoder_blocks,deform_conv,lateral_blocks,utils}.py, refinement/{refiner,stem_layer}.py}` 全在位。
- `tests/test_no_birefnet_thirdparty_imports.py` 在位（14414 字节）。

### 3. image_nodes.py 引用已改指本仓 predict.birefnet

- 第 2215–2223 行 `_birefnet_rem_bg()`：惰性 `from .predict.birefnet.nodes import RembgByBiRefNet`，返回 `RembgByBiRefNet().rem_bg`；缺依赖时降级报错（文案提及 `timm/einops/kornia/huggingface_hub`）。
- 消费点：第 2501 行、第 3059 行 `seg_func = _birefnet_rem_bg()`；输入形制 `"birefnet_model": ("BIREFNET",)` 在第 2449、2794、3005 行。
- 无任何对外部 `ComfyUI_BiRefNet_ll` 包的 import。

### 4. 权重寻址（predict/birefnet/nodes.py 现读）

- 第 17–21 行：`models_dir_key = "birefnet"`，默认目录 `folder_paths.models_dir / "BiRefNet"`，幂等注册。
- 第 54 行：权重路径 `<models/BiRefNet>/<model_name>.safetensors`（如 `General.safetensors`）。
- 第 70–75 行：缺失时从 `https://huggingface.co/ZhengPeng7/{权重文件}/resolve/main/model.safetensors` 下载。
- 第 117 行 `AutoDownloadBiRefNetModel`、第 156 行 `LoadRembgByBiRefNetModel`；第 178–180 行注释：仅支持 safetensors v1，旧 `.pth` 遗留权重已裁除。

### 5. requirements.txt 增减（新版 vs `git show bb8e7e6:requirements.txt`，未安装任何依赖）

- 新增 4 项（BiRefNet 推理链，惰性导入）：
  - `timm>=1.0.0`
  - `einops>=0.8.0`
  - `kornia>=0.7.0`
  - `huggingface_hub>=0.25.0`
- 删除 0 项；其余 15 项依赖行与版本锚原样未动。

## 三、权重路径缺口（后续适配项）

- 宿主期望路径 `C:/Work/ComfyUI-cu130/ComfyUI/models/BiRefNet/`：**目录不存在**。
- 派单消息所述“本机现存 birefnet.safetensors 在 gateway/models/background_removal/”：**现读未证实**——`C:/Work/ComfyUI-cu130/gateway/models/background_removal/` 目录不存在；全仓 `find -iname "birefnet*.safetensors"` 零命中；`extra_model_paths.yaml` 无 birefnet 条目。故本仓现无任何 BiRefNet 权重实体。
- 结论：拉取本身不带权重，启用 BiRefNet 需另行处理（装 4 项新依赖 + 放置 / 下载权重至 `models/BiRefNet/`），本票不做。

## 四、未触面确认

- 未重启 1101/2001/3001，未杀任何进程；未安装依赖；未改权重与 extra_model_paths。
- 同级残留目录 `ComfyUI_Hjh_nodes.clone-tmp` 与 `ComfyUI_Hjh_nodes.orphan-clonefail` 均仍在，未动（另行裁定）。

## 验收结论

- HEAD == `f5ba787bc2c10e3898ef3486a661f1e6c268f986` 且工作树干净：**通过**。
- 第三方 BiRefNet 导入零命中（生产代码）、predict/birefnet 自带后端在位：**通过**（裸 grep 字面量残留系 SPDX 归属注释与门禁测试，已逐项分类）。
- 回流件落盘：本件。

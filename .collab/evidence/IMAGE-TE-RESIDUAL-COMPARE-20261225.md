# 证据报告：生图 TE 段跨宿主残差对照（IMAGE-TE-RESIDUAL-COMPARE）

- 报告日期：2026-12-25（系统实际日期）
- 执行席：image-te-residual-compare（工程师席执行实例）
- 对照对象：flux2-klein-9b 生图 TE 段（Qwen3-VL 8B FP8 文本编码器），与既定谳 MiniMaxMusic3 TE 段（AR 自回归采样）跨宿主残差作同形对照
- 宿主实测：2001 `cuda:0 NVIDIA RTX PRO 5000 72GB Blackwell`（任务书称 RTX 5090，以 `system_stats` 实测型号为准；Blackwell 架构 sm_120 系与 5090 同代）；1101 `cuda:0 NVIDIA GeForce RTX 4090`（sm_89）。两宿主 ComfyUI 0.44.2，torch 2.13.0+cu130
- 提交方式：直投宿主 `/prompt`，绕过 8080 网关，无鉴权、无 key；零改代码/配置/缓存索引、零重启、零动 split_switch/cond_cache、未提交完整工作流
- 生成上限：每宿主最多 2 次，本轮各用 1 次（2001 一次、1101 一次），未触发换 seed 重投

## 结论（先行）

**生图 TE 段跨宿主同样不逐位一致**，但漂移量级与 music3 AR 案不可同日而语：

- **正 conditioning**：两宿主 shape 完全一致 `(1, 512, 12288)` float32，`attention_mask (1, 512)` 完全相等；但 `conditioning` 逐元素 **99.9957% 不等**（6,291,186 / 6,291,456），首个不同位置即 **(0, 0, 0)**（2001 = -1.4409477710723877，1101 = -1.441267728805542），512 行中逐行完全相等的行 **0 / 512**。漂移量级：max abs diff **0.854492**，mean abs diff **0.00157715**。
- **负 conditioning**（空 text，text=""）：同形，shape 一致、`attention_mask` 完全相等；`conditioning` **99.9964% 不等**（6,291,232 / 6,291,456），首个不同位置亦为 (0, 0, 0)，max abs diff **0.854492**，mean abs diff **0.00191939**，逐行完全相等 0 / 512。负 conditioning 非全零（非零元素 6,291,456 / 6,291,456，两宿主均非 ConditioningZeroOut 抹零），故为真实 TE 前向输出，计入证据。
- 与 music3 对比：music3 正 conditioning 公共前缀 99.89% 不等、max abs diff 156.0、mean 0.7236、帧数本身发散（856 vs 1221）；生图 TE 漂移集中在末位浮点级（max 0.85、mean 0.0016），属确定性前向跨架构（Blackwell vs Ada + fp8 量化核路径）数值漂移，非采样轨迹分叉。**结论：跨宿主 TE 漂移非 music3 AR 独有——生图确定性前向同样存在逐元素漂移，但量级约 music3 的 1/183（max）、1/459（mean）。**

## 1. 模板与 TE 节点清单

- 模板：`C:/Work/ComfyUI-cu130/ComfyUI/custom_nodes/ComfyUI-Roundabout/workflows/image_flux2_klein_image_edit_turbo.json`（flux2-klein-9b turbo，7354 B，`eval/flux-bench/templates.py` 的 flux2 源模板）
- TE 段节点（原文入参逐字保留）：

| node_id | class_type | 入参 |
|---|---|---|
| 92:111 | CLIPLoader | `clip_name=qwen3vl_8b_fp8_scaled.safetensors`，`type=flux2`，`device=default` |
| 92:113 | CLIPTextEncode（正） | `text=` 模板原文长提示词（"A stylish young woman with dark skin..."，全文见留存 `te_only_*.json`），`clip=["92:111", 0]` |
| 92:87 | CLIPTextEncode（负） | `text=""`，`clip=["92:111", 0]` |

- TE 输出：各 CLIPTextEncode 第 0 输出（conditioning），接 SaveConditioning 落盘（节点 9102←92:113 正，9101←92:87 负）。纯 TE 图仅 5 节点：上述 3 个 + 2 个 SaveConditioning；已删除全部采样器/VAE/UNet/空 latent/参考图链。

## 2. 纯 TE 图与 diff 证明

- 构造脚本：`.scratch/IMAGE-TE-RESIDUAL-COMPARE-20261225/build_te_graph.py`（sha256 `bac340a8…ff0b`）
- 图：`te_only_2001.json`（sha256 `cbe603d4…8a62`）与 `te_only_1101.json`（sha256 `a5cbfb26…acb2`），各 1579 B。
- `diff` 原文（唯一两处差异，均仅宿主前缀）：
  ```
  46c46
  <    "filename_prefix": "image-te-compare/2001/pos"
  ---
  >    "filename_prefix": "image-te-compare/1101/pos"
  56c56
  <    "filename_prefix": "image-te-compare/2001/neg"
  ---
  >    "filename_prefix": "image-te-compare/1101/neg"
  ```
  无 seed 改动（生图 TE 前向无 seed 入参）。
- 投 1101 前，2001 产物已快照复制进留存目录（`conditioning_2001_pos_00001_.safetensors` / `conditioning_2001_neg_00001_.safetensors`），防止同名覆盖；实际两宿主输出目录亦分属 `output/image-te-compare/2001/` 与 `.../1101/`。

## 3. 两次提交与 fresh 判据

前置门：两宿主 `GET /object_info/SaveConditioning` HTTP 200；`GET /queue` running/pending 均空（投 2001 前与投 1101 前各复核一次）。日志基线：`c2001-console.log` 9,312 行、`c1101-console.log` 13,802 行（投前）。

### 3.1 2001（第 1 次）

- `prompt_id`：`b766fdad-1d0f-46b7-b766-bf1e6961948a`（留存 `submit_2001.json`，sha256 `41743e0a…24000`）
- history：`status_str=success`，`completed=true`；messages：`execution_start` → `execution_cached {"nodes": []}` → `execution_success`。**execution_cached 为空 → TE 节点未命中缓存 = fresh**（留存 `history_2001_b766fdad.json`，sha256 `efe442a0…001`）
- console 增量（`console_delta_2001.log`，sha256 `de610da2…ae1`）：`Requested to load Flux2TEModel_` → `Prompt executed in 2.93 seconds`（非 0.0x 秒回显，实跑前向）
- 产物：`output/image-te-compare/2001/pos_00001_.safetensors` 与 `neg_00001_.safetensors`，各 25,170,136 B；sha256 `a3a0a938…88ce0`（pos）、`fc03ed6c…94ffd`（neg）

### 3.2 1101（第 2 次）

- `prompt_id`：`86791171-6825-49d4-ab04-3ed19b59aeb6`（留存 `submit_1101.json`，sha256 `ce1a6791…976a`）
- history：`status_str=success`，`completed=true`；messages：`execution_start` → `execution_cached {"nodes": []}` → `execution_success`。**fresh**（留存 `history_1101_86791171.json`，sha256 `95d1adf5…511f`）
- console 增量（`console_delta_1101.log`，sha256 `67bc6110…430d`）：`Requested to load Flux2TEModel_` → `Prompt executed in 2.05 seconds`
- 产物：`output/image-te-compare/1101/pos_00001_.safetensors` 与 `neg_00001_.safetensors`，各 25,170,136 B；sha256 `e90edcfe…a7e76`（pos）、`92f885aa…78db8`（neg）

## 4. 量化对比（宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe`，safetensors 加载；脚本 `compare.py` sha256 `4b507d3d…227e0a`，结果 `compare_result.json` sha256 `46c651a6…cf8b6`）

两份产物键清单一致：`conditioning (1, 512, 12288) float32` + `attention_mask (1, 512) int64`；shape/dtype 全等，无需公共前缀切片。

### 4.1 正 conditioning

| 指标 | 值 |
|---|---|
| 不等元素 | 6,291,186 / 6,291,456（99.9957%） |
| max abs diff | 0.854492 |
| mean abs diff | 0.00157715 |
| 首个不同位置 | (0, 0, 0)：2001 = -1.4409477710723877，1101 = -1.441267728805542 |
| 逐行（dim1 token）完全相等 | 0 / 512 |
| attention_mask | 完全相等（0/512 不等） |

### 4.2 负 conditioning（text=""，非全零，真实 TE 输出）

| 指标 | 值 |
|---|---|
| 不等元素 | 6,291,232 / 6,291,456（99.9964%） |
| max abs diff | 0.854492 |
| mean abs diff | 0.00191939 |
| 首个不同位置 | (0, 0, 0)：2001 = -1.4409477710723877，1101 = -1.441267728805542 |
| 逐行（dim1 token）完全相等 | 0 / 512 |
| attention_mask | 完全相等（0/512 不等） |
| 非零核查 | 两宿主 neg 均为 6,291,456 / 6,291,456 非零（mean_abs ≈ 1.13），非 ConditioningZeroOut 抹零 |

补充核查：2001 pos vs neg 逐元素不等 6,254,592（空 text 与长 prompt 编码确实不同）；两宿主 attention_mask 求和分别为 pos 127、neg 12（token 有效长度一致，mask 跨宿主一致）。

## 5. 结论与口径

1. **生图 TE 前向跨宿主不逐位一致**：首元素起即漂移、512 行无一完全相等；但漂移量级为浮点末位级（mean 0.0016），与 music3 AR 案（mean 0.72、max 156、帧数发散）的采样轨迹分叉性质不同。
2. 漂移归因限定为"Blackwell（2001）vs Ada（1101）fp8 量化核/Attention 实现数值差异"——本轮未做单变量隔离（未在同卡双跑），不主张具体核路径；只定谳"跨架构前向漂移存在、量级如表"。
3. 两次提交均为 fresh（execution_cached 空），未换 seed、未重投；零改动任何代码/配置/缓存索引，零重启，未走网关。
4. 任务书宿主型号口径勘正：2001 实测 `NVIDIA RTX PRO 5000 72GB Blackwell`（非 RTX 5090），1101 实测 `NVIDIA GeForce RTX 4090`，以 `system_stats` 实测为准。

## 6. 留存清单（`.scratch/IMAGE-TE-RESIDUAL-COMPARE-20261225/`）

| 文件 | 字节数 | sha256 |
|---|---|---|
| `te_only_2001.json` | 1,579 | `cbe603d4c9727e931b50ce9ba72f51eac83275fa3f222908bdf862885e1d8a62` |
| `te_only_1101.json` | 1,579 | `a5cbfb26c85e5e01218bac32088d2ed613c954365f624c32297e1d13abb4acb2` |
| `submit_2001.json` | 85 | `41743e0a91bcf75321f2563d4bda461641b7e536d9054147455830fa1ba24000` |
| `submit_1101.json` | 85 | `ce1a67913011016d6e55c5dcc616ecc506ad483df91d9721c36866f19576a97c` |
| `history_2001_b766fdad.json` | 2,568 | `efe442a03e9f35004dd286c701cd869ff31bd0a64bb64e364a2e17546714c001` |
| `history_1101_86791171.json` | 2,568 | `95d1adf57913a124ebf60ed78ce4166e5fe652db95fd3e6ac731cc0da4fe511f` |
| `console_delta_2001.log` | 835 | `de610da23249bfbad3e3dcd5b5978936796c6836b6fea6c5f34edba7ae7c0ae1` |
| `console_delta_1101.log` | 835 | `67bc6110e29699bc09f6aa0796acf0a7b72faca2efdd496cd47cde3623b1430d` |
| `conditioning_2001_pos_00001_.safetensors` | 25,170,136 | `a3a0a938d5cfa33db7ee1c7bc31d78142628656b399fcc897f4dc36acaa88ce0` |
| `conditioning_2001_neg_00001_.safetensors` | 25,170,136 | `fc03ed6c58b6a15e51bec6888aaf3b84336e086766f9be988d3498fc89494ffd` |
| `conditioning_1101_pos_00001_.safetensors` | 25,170,136 | `e90edcfea39d1884757b6e7bf1f6bf5a3d12cc963045ccd9f3a2aba3ec4a7e76` |
| `conditioning_1101_neg_00001_.safetensors` | 25,170,136 | `92f885aa88021d478fc1036a828b530a24a0957910e7a0c5e3489407b7378db8` |
| `compare_result.json` | 1,471 | `46c651a6b6ea52fdffa42eb32c76644e1cd473a87a3d2095e60473c4855cf8b6` |
| `build_te_graph.py` | 1,832 | `bac340a8866b54235db79eeb598523617198f510d108d8d1d74264df91e2ff0b` |
| `submit.py` | 2,206 | `6b12131c8faa28fbb1dbb1735ae1ccc6d68a791bf2fb3f7760bbea69b203977c` |
| `compare.py` | 2,651 | `4b507d3d435777f2cc3542ad13b70e142c57e7c68d87e697210eb2df7d227e0a` |

注：留存 `conditioning_*.safetensors` 为宿主输出 `output/image-te-compare/{2001,1101}/` 的快照副本（投 1101 前已快照 2001，投后快照 1101），原位产物未动。

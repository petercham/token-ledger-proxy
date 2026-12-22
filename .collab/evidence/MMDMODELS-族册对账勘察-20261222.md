# 勘察报告 · MMD 权重族册对账（C-5 一次性勘察·非在册守卫）

- 票号＝`TK-MAINT-MMDMODELS-CENTRAL-20261222-1`（刀二·models 集中存储包）
- 勘察席位＝工程师席 `mmdmodels-eng`（本票唯一新鲜实例·只读勘察）
- 日期＝2026-12-22
- ANCHOR＝`a11a89b`
- 形制声明＝**一次性勘察报告（非在册守卫·不进 parity 钉·不进 CI）**＝沿 C-5 裁定（建一次性勘察非守卫·YAGNI 准入）
- 勘察方法＝`.scratch/TK-MAINT-MMDMODELS-CENTRAL-20261222-1/reconcile.py`（只读对拍·非交付面·仓根临时工作物）
- 对读族册＝`gateway/plugins/comfy_split/mmd_weights.yaml`（**现名＝刀一并行改名后新名**；勘察脚本对 `gateway_weights.yaml`→`mmd_weights.yaml` 两名兼容·存在哪个读哪个）

---

## §1 对拍读数（机械直证）

| 面 | 枚数 | 来源 |
|---|---|---|
| 族册 `weights:` 段 `file` 键 | **81** | mmd_weights.yaml:23-103（逐枚 `file:` 键正则枚举） |
| cu130 五子目录实体枚（去占位文件） | **83** | diffusion_models 15／text_encoders 19／vae 15／checkpoints 5／loras 29（占位文件不计） |
| 交集（族册 ∩ cu130 五子目录） | **66** | — |
| 族册登记但 cu130 五子目录无实体 | **15** | 见 §2 |
| cu130 五子目录有实体但族册未登记 | **17** | 见 §3 |

**关键更正（设计稿 §2.4/§2.1 数差口径直证更正）**：

设计稿在册「数差 7 枚＝cu130 五子目录 88 实体枚 vs 族册 81 file 键」系**起草轮粗估口径**。本轮逐枚对拍直证：

1. **cu130 五子目录实体枚实为 83（非 88）**——设计稿 §2.1 枚数表（16/20/16/6/30＝88）含占位文件计入；本轮剔除 5 枚 `put_*_here` 占位文件后实体枚＝83（15/19/15/5/29）；
2. **数差非单向 7 枚，实为双向对账缺口**：族册登记但盘上五子目录无＝15 枚；盘上五子目录有但族册未登记＝17 枚。设计稿「88−81＝7」的单向净额口径**掩盖了双向真实缺口**，如实更正。

---

## §2 族册登记但 cu130 五子目录无实体（15 枚·归因）

### §2-A 实存于非闭集子目录（6 枚·非漏枚＝闭集划定所致）

族册登记的这 6 枚在 cu130 树内**实存**，但落于**五类主权重闭集之外的子目录**（background_removal／photomaker／ultralytics／latent_upscale_models／veda／embeddings）＝刀二迁移闭集（C-3 裁五类主权重）**不含**这些子目录＝**非真漏枚，系闭集射程外**：

| 族册 file 键 | 实存位置 | kind/family |
|---|---|---|
| `birefnet.safetensors` | `models/background_removal/` | family birefnet（无 kind） |
| `photomaker-v2.bin` | `models/photomaker/` | family misc（无 kind） |
| `yoloe-26s-seg.pt` | `models/ultralytics/` | family misc（无 kind） |
| `minimax_h3_latent_upscaler_3d_fp16.safetensors` | `models/latent_upscale_models/` | family minimax-h3（无 kind） |
| `minimax_h3_t2va_veda_8nfe_600step_preview_fp8.safetensors` | `models/veda/` | family minimax-h3（无 kind） |
| `minimaxh3_art_is_explosion.safetensors` | `models/embeddings/` | family minimax-h3（无 kind） |

**归因**＝这 6 枚属宿主功能件族（background_removal／photomaker／ultralytics／latent_upscale／veda／embeddings），非 C-3 裁定的五类主权重闭集射程。迁移闭集只含 diffusion_models/text_encoders/vae/checkpoints/loras——**这 6 枚随其原属子目录留 cu130 原位零触（不入 gateway/models/ 迁移面）**＝对账层面「族册登记但五子目录无」系**射程界定正常结果，非缺陷**。

### §2-B 全树无实体（9 枚·真缺枚候选＝族册登记但盘上全盘无）

以下 9 枚族册登记 `file` 键，经**全 cu130 models 树递归查找（含变体线索 boogu/z_image/latent/veda 相关枚）**均**无实体**：

| # | 族册 file 键 | family | kind |
|---|---|---|---|
| 1 | `boogu_image_base_fp8_scaled.safetensors` | boogu | unet |
| 2 | `boogu_image_edit_int8_convrot.safetensors` | boogu | unet |
| 3 | `boogu_image_turbo_hotfix_int8_convrot.safetensors` | boogu | unet |
| 4 | `minimax_h3_fl2va_int8_convrot.safetensors` | minimax-h3 | unet |
| 5 | `minimax_h3_fl2va_pruned_w6a8.safetensors` | minimax-h3 | unet |
| 6 | `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors` | minimax-h3 | unet |
| 7 | `minimax_h3_ref2va_pruned_w6a8.safetensors` | minimax-h3 | unet |
| 8 | `z_image_int8_convrot.safetensors` | z-image | unet |
| 9 | `z_image_turbo_int8_convrot.safetensors` | z-image | unet |

**归因与是否须补登记建议（如实申报·禁掩盖）**：

- 这 9 枚**族册已登记为在册白名单枚，但 cu130 全盘（含非闭集子目录）无对应实体文件**——变体线索查找亦无近似名（boogu 族仅有 lora 枚 `boogu_image_turbo_*_lora_rank_128_bf16.safetensors` 在册；z_image 族全树无实体）。
- **两类可能**（勘察席位不能自决归因，如实并列）：
  - **(a) 历史登记残留**＝族册播种源为「档案 model_manifest 段 49 枚派生缓存 ∪ 在册工作流引用枚」（族册头注 L19-20），这 9 枚可能系播种自 manifest 但**权重实体从未落 cu130 盘**（或曾落后被清理）＝登记面残留＝非本轮迁移引入的退化（现势既有状态）；
  - **(b) 命名漂移**＝实体或在他处以异名存在（本轮变体查找未命中，但不排除跨盘/异目录），勘察射程限于 cu130 models 树，未穷尽全盘。
- **对刀二迁移的影响**＝刀二迁移只搬 cu130 现有实体（83 枚），这 9 枚盘上无实体＝**迁移零涉及**＝不属刀二「漏枚」风险面（刀二漏枚风险＝「盘上有的没搬全」，而这 9 枚盘上本就无）；
- **是否须补登记/清册建议**＝**本勘察席位不自决**（登记面处置归族册真源治理·非布局面）。建议主理人另议：若属 (a) 历史残留＝族册治理面评估是否清册；若属 (b) 命名漂移＝另轮全盘核对。**刀二本轮零触登记面**＝如实登记此缺口在册，禁掩盖。

---

## §3 cu130 五子目录有实体但族册未登记（17 枚·登记缺口候选）

以下 17 枚 cu130 五子目录实存但族册 `file` 键无登记＝**登记缺口候选**（白名单未覆盖＝准入腿会拒放该权重）：

| # | 实体文件 | 所在子目录 |
|---|---|---|
| 1 | `MiniMax-H3-FL2VA-Acc-8Step.safetensors` | loras |
| 2 | `MiniMax-H3-Ref2VA-Acc-8Step.safetensors` | loras |
| 3 | `boogu_image_turbo_lora_rank_128_bf16.safetensors` | loras |
| 4 | `drama3_w4a8experts_bf16.safetensors` | diffusion_models |
| 5 | `gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | loras |
| 6 | `krea2_darkbrush.safetensors` | loras |
| 7 | `krea2_dotmatrix.safetensors` | loras |
| 8 | `krea2_kidsdrawing.safetensors` | loras |
| 9 | `krea2_neondrip.safetensors` | loras |
| 10 | `krea2_rainywindow.safetensors` | loras |
| 11 | `krea2_retroanime.safetensors` | loras |
| 12 | `krea2_softwatercolor.safetensors` | loras |
| 13 | `krea2_sunsetblur.safetensors` | loras |
| 14 | `krea2_turbo_lora_rank_64_bf16.safetensors` | loras |
| 15 | `krea2_vintagetarot.safetensors` | loras |
| 16 | `minimax_h3_fl2v_lightx2v_turbo_4step_v0.1_comfy.safetensors` | loras |
| 17 | `motion_helper.safetensors` | loras |

**归因**：

- 17 枚中 15 枚落于 loras/（含 krea2 风格 lora 全族 10 枚＋MiniMax-H3 Acc 系列 2 枚＋boogu turbo lora＋gemma abliterated lora＋minimax fl2v lightx2v＋motion_helper）＝**krea2 风格 lora 族系（10 枚）整族未入册**＝显著登记缺口；
- 2 枚落 diffusion_models/（`drama3_w4a8experts_bf16` ＋ `drama3_w4a8experts` 系 drama3 族变体，族册在册 `drama3_int8experts_bf16` 但 w4a8 变体未登记）；
- **是否须补登记建议**＝**本勘察席位不自决**（登记动作＝放行动作，归族册真源治理）。如实申报：这 17 枚现势未入白名单＝准入腿对含这些权重的提交会走拒放语义（fail-closed 沿族册缺席律）＝**若用户欲放行须另议补登记**。**刀二本轮零触登记面**＝这 17 枚系布局面勘察直证的既有登记缺口，非本刀引入。

---

## §4 结论摘要（呈主理人·禁掩盖）

1. **设计稿「数差 7 枚」口径更正**＝cu130 五子目录实体枚实为 **83**（非 88·设计稿计入占位文件）；数差实为**双向**＝族册登记但五子目录无 **15 枚** ＋ 五子目录有但族册未登记 **17 枚**（非单向净额 7）；
2. **15 枚「族册登记但五子目录无」归因**＝6 枚实存于闭集外子目录（射程界定正常·非漏枚）＋9 枚全树无实体（真缺枚候选·族册登记残留或命名漂移·勘察不自决）；
3. **17 枚「五子目录有但族册未登记」归因**＝登记缺口候选（krea2 风格 lora 全族 10 枚＋drama3 w4a8 变体＋MiniMax/boogu/gemma/minimax/motion 系列），准入腿现走拒放；
4. **对刀二迁移的影响**＝刀二只搬盘上 83 枚实体，**迁移漏枚风险＝零**（83 枚全数搬，验收判据①以迁前 83 枚为基线恒等比对）；§2-B 9 枚盘上本就无实体＝迁移零涉及；§3 17 枚登记缺口系**既有状态非本刀引入**＝刀二零触登记面；
5. **补登记/清册建议**＝归族册真源治理面另议（登记动作＝放行动作，非布局面职权）；本勘察席位如实列册禁掩盖，不自行补登。

---

## §5 投递前对账槽行

本勘察报告引用 claim 登记表内主张＝**零**（主张面全指本仓现码现读＋勘察脚本实跑读数＋设计稿 §2 在册表更正）。槽行义务不适用＝如实申报沿票头 KEYGATE/REFWIRE/REGCONSUME 先例句式。

---

*勘察落笔＝工程师席 mmdmodels-eng·2026-12-22·只读勘察·零代码零迁移面改动（.scratch 临时脚本非交付面）。*
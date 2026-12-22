# QA 验收签 · TK-MAINT-MMDMODELS-CENTRAL-20261222-1（MMD 权重 models 集中存储包·准备面）

- 验收席位＝QA 席 `mmdmodels-qa`（本票新鲜实例·未参与本票实现＝独立验收）
- 验收日期＝2026-12-22（验收轮时戳≈23:47–23:50）
- 验收对象＝回流件 `.collab/returns/engineer/RTN-TK-MAINT-MMDMODELS-CENTRAL-20261222-1-v1.md`＋工作区未提交改动（git status/diff 现读）
- 票面真源＝`.collab/tickets/TK-MAINT-MMDMODELS-CENTRAL-20261222-1-mmd-models-central-store.md`（ANCHOR `a11a89b` 现读 `git log --oneline -1` 吻合）
- 验收方式＝只读现读＋独立复算＋dry-run 复跑（零实删零真移零启停）；除本签件外零文件改动；零 commit
- 用户裁定基准＝C-0 甲案 gateway/models/／C-2 甲案 junction／C-3 五类原名＋unet/clip 空占位／C-5 一次性勘察／C-6 候用户定窗＝本轮实删禁做

---

## 判据逐条判定（六条全过）

### 1. 目录面＝通过

现读 `gateway/models/` 七子目录实存：diffusion_models/text_encoders/vae/checkpoints/loras/unet/clip（mkdir 时戳 23:47 全数在册）。七占位文件实存且 size=0。**工程师席勘正三处属实**——本席现读 `C:\Work\ComfyUI-cu130\ComfyUI\models\` 对应目录直证：

| 子目录 | cu130 现读占位名 | gateway/models/ 占位名 | 勘正判定 |
|---|---|---|---|
| text_encoders | `put_text_encoder_files_here` | `put_text_encoder_files_here` | 勘正属实（票面模板名 models→files ✓） |
| vae | `put_vae_here` | `put_vae_here` | 勘正属实（票面模板名 files 无→实无 ✓） |
| loras | `put_loras_here` | `put_loras_here` | 勘正属实（票面模板名 lora_files→实无 ✓） |
| diffusion_models | `put_diffusion_model_files_here` | 同名 | ✓ 一致 |
| checkpoints | `put_checkpoints_here` | 同名 | ✓ 一致 |
| unet | `put_unet_files_here` | 同名 | ✓ 一致 |
| clip | `put_clip_or_text_encoder_models_here` | 同名 | ✓ 一致 |

C-3 裁定符合：五类原名（宿主扫描键名不变）＋unet/clip 空占位沿 put_* 形制。

### 2. gitignore 面＝通过

- `.gitignore` 第 6–7 行增注释＋规则行（位于 `data/` 与 `*.log` 之间）＝与回流件 diff 逐字吻合；既有行零触（现读 1–9 行核实）。
- `git check-ignore -v` 双枚命中直证：`gateway/models/diffusion_models/put_diffusion_model_files_here` 与 `gateway/models/loras/put_loras_here` 均命中 `.gitignore:7:gateway/models/`（exit=0）。
- `git ls-files gateway/models/`＝0 枚（七目录零已跟踪）；`git status --short | grep -c "gateway/models"`＝0（零污染）。

### 3. 勘察报告独立复算＝通过（数差与枚名逐枚吻合·零偏差）

本席**不照单全收**，以独立脚本＋独立 shell 计数复算，全面对拍勘察报告 `.collab/evidence/MMDMODELS-族册对账勘察-20261222.md`：

| 面 | 报告声称 | 本席独立复算 | 判定 |
|---|---|---|---|
| 族册 `file:` 键（mmd_weights.yaml 新名·刀一改名称在册） | 81 | `grep -c "file:"`＝81（L23–103 逐枚现读） | ✓ |
| cu130 五子目录实体枚（去 put_ 占位） | 83（15/19/15/5/29） | 独立 ls 计数＝15/19/15/5/29＝83 | ✓ 逐目录吻合 |
| 交集 | 66 | 集合运算＝66 | ✓ |
| 族册有树内无（五子目录） | 15 | 差集＝15 枚 | ✓ 枚数吻合 |
| 树内有族册无 | 17 | 差集＝17 枚 | ✓ 枚数吻合 |

**逐枚对拍**（本席差集清单 vs 报告 §2/§3 清单）：

- 15 枚「族册有树内无」＝6 枚闭集外实存（birefnet/photomaker-v2.bin/yoloe-26s-seg.pt/minimax_h3_latent_upscaler_3d_fp16/minimax_h3_t2va_veda_8nfe_600step_preview_fp8/minimaxh3_art_is_explosion）＋9 枚真缺枚候选（boogu×3：base_fp8_scaled/edit_int8_convrot/turbo_hotfix_int8_convrot；minimax_h3 fl2va 系×4：fl2va_int8_convrot/fl2va_pruned_w6a8/hybrid_fl2va_ref2va_b25-49-int8/ref2va_pruned_w6a8；z_image×2：z_image_int8_convrot/z_image_turbo_int8_convrot）＝**与报告 §2-A/§2-B 逐枚吻合**。
- 本席独立全 cu130 models 树递归 `find` 直证：6 枚闭集外实存位置逐枚与报告 §2-A 表吻合（background_removal/photomaker/ultralytics/latent_upscale_models/veda/embeddings）；9 枚候选全树 NOT-FOUND＝报告 §2-B「全树无实体」声称属实。
- 17 枚「树内有族册无」＝krea2 风格 lora 全族 10（darkbrush/dotmatrix/kidsdrawing/neondrip/rainywindow/retroanime/softwatercolor/sunsetblur/turbo_lora_rank_64_bf16/vintagetarot）＋MiniMax-H3 Acc 系 2（FL2VA/Ref2VA-Acc-8Step）＋boogu turbo lora＋gemma abliterated lora＋drama3_w4a8experts_bf16＋minimax fl2v lightx2v＋motion_helper＝**与报告 §3 表逐枚吻合**（含所在子目录归属）。
- 报告「设计稿 88 系含占位计入、实为 83」更正逻辑自洽（cu130 五子目录 put_* 占位恰 5 枚·88−5=83）。

**结论＝勘察报告数差与枚名逐枚吻合，零偏差零掩盖**；「双向缺口非单向 7」归因如实，9 枚真缺枚候选与 17 枚登记缺口如实列册不自决（席位职权边界正确）。

### 4. 迁移脚本审读＋dry-run 复跑＝通过（附两条非阻断观察项）

**审读**（`tools/migrate-mmd-models.ps1` 现读 233 行）：默认 dry-run（`$Apply` 缺省关）✓；`--apply` 实删门✓；`-Rollback` 两步（rmdir junction 检 ReparsePoint 属性防误删实体→实体移回）✓；停宿主前置检查（Get-NetTCPConnection 只读探测三宿主，`$Apply` 且宿主在跑→return false 硬拒）✓；迁后核验段（fsutil reparsepoint 预期 0xa0000003＋枚数恒等逐目录比＋三宿主 object_info 探针清单）✓；实体枚排除集＝七枚 put_* 实名（与勘察同口径）✓；启宿主禁脚本自启（明示候用户手动）✓。逻辑自洽。

**dry-run 复跑**（本席实跑·禁 --apply）：

- 停宿主前置检查：三宿主 1101/2001/3001 全在跑（PID=43544/4308/56388）＝**与回流件 §三读数逐字吻合**；dry-run 不阻断✓；
- 迁前基线：15/19/15/5/29＝合计 83＝与勘察同口径吻合✓；
- 动作清单（move 五子目录→rmdir+mklink /J→占位→核验）全数打印✓；
- 迁后枚数恒等节在 dry-run 下全 MISMATCH（迁后=0）＝干跑未实移的正确信号（与回流件申报一致）；
- `-Rollback` dry-run 复跑：两步打印在册（rmdir junction＋实体移回）＋「启宿主候用户手动」声明✓，无实删无实移。

**观察项（非阻断·候迁移窗实施时注意）**：① `Create-Junctions` 对 src 残留文件仅警告不中止即 Remove-Item -Recurse——迁移窗内若 move 阶段部分失败，残留实体将被连目录删除；建议实施时加残留即中止闸（本轮回流件未声称有该闸，非虚报）；② `-Rollback` 步骤2 实体移回未排除 put_* 占位（gateway/models/ 侧占位会被移回 cu130）——与正向 move 的排除口径不对称，回退后 cu130 将多出占位副本，功能无害但与基线口径有差。两枚均不违本轮验收判据（本轮零实删），如实列册。

### 5. 实删未做直证（C-6 核对面）＝通过

- cu130 models/ 五子目录（＋unet/clip）PowerShell 属性直证：**reparse=False 全七目录**（非 junction 非 reparse）＝仍为实体目录；
- 枚数未变：15/19/15/5/29（＋unet/clip 0）＝与迁前基线恒等；
- `gateway/models/` 五类子目录零实体迁入（仅占位文件·判据1 现读直证）；
- 三宿主进程未触（只读探测·PID 现读与 dry-run 输出吻合·禁杀禁启禁重启零违例）。

### 6. deny 面零触＝通过

- `git status --short` 现读：本票改动面＝` M .gitignore`＋`?? .collab/evidence/MMDMODELS-…`＋`?? tools/`＋ignored 数据面＋`.scratch/TK-MAINT-MMDMODELS-CENTRAL-20261222-1/reconcile.py`（临时件落位仓根 .scratch/ 符合席位守则）＝全落写域闭集；
- `gateway/plugins/comfy_split/` 域改动（comfy_gateway.py/env.py/mmd_weights.yaml 改名/plugin_declaration.json/parity 测试）＝**刀一并行施工件**（git status 暂存区在册·回流件 §四已如实注记非本席产物）＝非本票越界；
- 三宿主 bat/cu121/aki＝本席与工程师席均未触（脚本零路径涉及·现网进程零启停）；
- HEAD 现读 `a11a89b`＝零 commit 声明属实。

---

## 总体结论＝**通过（六条判据全绿·零红项）**

准备面交付（七子目录＋占位/gitignore/勘察报告/迁移脚本/dry-run 演练）与用户裁定 C-0/C-2/C-3/C-5/C-6 全数对位；勘察报告经独立复算数差与枚名逐枚吻合；dry-run 读数与回流件声称逐字一致；实删未做直证成立；deny 面零触。观察项两条（junction 前残留闸／回退占位排除口径）列册候迁移窗实施票考量，不构成本轮不通过理由。

**验收签**＝QA 席 `mmdmodels-qa`·2026-12-22·本签为验收结论载体（判词依票面 §③ 机械判据面·迁移窗真删验收候 C-6 定窗后另行开具·本签仅覆盖准备面射程）。

**投递前对账槽行**＝本签件引用 claim 登记表内主张＝零（主张面全指本仓现码现读＋本席独立复算实跑读数＋票面/回流件在册表）＝槽行义务不适用＝如实申报。

---

*验收落笔＝QA 席 mmdmodels-qa·2026-12-22·只读验收＋dry-run 复跑·除本签件外零改动零 commit。*
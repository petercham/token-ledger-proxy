# 完工回传（回流四型＝完成）TK-MAINT-MMDMODELS-CENTRAL-20261222-1（MMD 权重 models 集中存储包·非停宿主准备面·v1）

- 席位＝mmdmodels-eng（工程师席·本票唯一新鲜实例）·回流时戳＝2026-12-22（本轮施工笔）
- 票面真源＝`.collab/tickets/TK-MAINT-MMDMODELS-CENTRAL-20261222-1-mmd-models-central-store.md`（123 行·架构席起草件）＋设计稿 `.collab/architect/设计-mmd权重资源布局-20261222.md` §2（299 行）＝两件全文两读在册；票体四字段零改✓＝本席零触票面
- 派单口径＝主理裁定候裁点 C-0～C-6 全数已拍（23:47）：C-0＝甲案 gateway/models/／C-2＝甲案目录 junction／C-3＝五类主权重原名入闭集＋unet/clip 建空占位／C-4＝junction 回指／C-5＝建一次性勘察／C-6＝迁移窗候用户定窗＝**本轮禁做实删，只做非停宿主准备面**
- 本轮射程＝准备面（新建目录＋gitignore＋勘察＋迁移脚本准备＋干跑演练）＝**迁移窗实删候用户定窗另行派发（C-6）**＝本施工完成≠迁移完成
- 起笔现读＝HEAD `a11a89b`（票头在册）；工作区含刀一并行施工件（comfy_split 域改名）＝与刀二写域零交集（如实注·非本席产物）
- claim 登记表零引用＝投递前对账槽行不适用（本回执工件零引用 claim 登记表实例件内主张＝沿票头 KEYGATE/REFWIRE/REGCONSUME 先例句式）
- 零 commit／零 push／零入链＝归主理收口（票面明载「不 commit」）

## 一、施工范围与交付清单

### 交付面（新建·写域闭集内）

1. **`gateway/models/` 七子目录＋七占位文件**（新建·运行树数据面）
   - 五类主权重：`diffusion_models/` `text_encoders/` `vae/` `checkpoints/` `loras/`
   - 空占位（C-3 保守案）：`unet/` `clip/`
   - 占位文件名＝**现读 cu130 对应目录核实后置**（非凭记忆·票面模板名与现读实有出入已勘正）：

   | 子目录 | 占位文件名（现读 cu130 核实·size=0 空文件） | 票面模板名对照 |
   |---|---|---|
   | diffusion_models | `put_diffusion_model_files_here` | ✓ 一致 |
   | text_encoders | `put_text_encoder_files_here` | 票面写 `put_text_encoder_models_here` ✗→勘正为 files |
   | vae | `put_vae_here` | 票面写 `put_vae_files_here` ✗→勘正 |
   | checkpoints | `put_checkpoints_here` | ✓ 一致 |
   | loras | `put_loras_here` | 票面写 `put_lora_files_here` ✗→勘正 |
   | unet | `put_unet_files_here` | ✓ 一致 |
   | clip | `put_clip_or_text_encoder_models_here` | ✓ 一致 |

   现读实据：cu130 七占位文件全 size=0（空标记文件）＝gateway/models/ 占位同置空文件沿形制。

2. **`.gitignore` 增 `gateway/models/` 行**（沿 data/ 先例形制·既有行零触）
   - diff（增一行注释＋一行规则·插在 `data/` 与 `*.log` 之间）：
   ```
    config.json
    data/
   +# MMD weights central store — runtime data plane, never commit (TK-MAINT-MMDMODELS-CENTRAL-20261222-1)
   +gateway/models/
    *.log
   ```
   - 直证：`git check-ignore gateway/models/diffusion_models/put_diffusion_model_files_here` 命中✓；`git status --short` 无 gateway/models/ 已跟踪项✓。

3. **C-5 一次性勘察报告**＝`.collab/evidence/MMDMODELS-族册对账勘察-20261222.md`（形制声明＝一次性勘察非在册守卫·沿 C-5 裁定）

4. **迁移执行脚本**＝`tools/migrate-mmd-models.ps1`（新建 tools/ 目录·仓内无既有 .ps1 沿形制＝选 PowerShell·junction/fsutil/move/回退逻辑 PowerShell 最贴形）
   - 形制：默认 dry-run 只打印动作不执行；实删须显式 `--apply`；回退分支内建（`-Rollback`）
   - 七步（迁前基线录制→停宿主前置检查（三宿主 1101/2001/3001 只读探测·在跑则 --apply 硬拒·禁杀禁启禁重启）→五子目录实体 move→原位建 junction（mklink /J）→unet/clip 空占位→迁后核验（fsutil reparsepoint 直证 0xa0000003＋枚数恒等＋三宿主探针命令清单）→回退两步）
   - 实体枚统计排除集＝全 `put_*_here` 占位（现读核实名）＝与勘察脚本同口径（五子目录实体枚 83·去占位）

### 临时工作物（非交付面）

- `.scratch/TK-MAINT-MMDMODELS-CENTRAL-20261222-1/reconcile.py`＝勘察对拍脚本（只读·席位守则落位仓根 .scratch/·候收口窗清理）

## 二、勘察结论摘要（C-5·数差归因·如实列册禁掩盖）

**设计稿「数差 7 枚」口径经逐枚对拍直证更正**：

- 族册 `file` 键＝**81**；cu130 五子目录实体枚（去占位）＝**83**（15/19/15/5/29·非设计稿 §2.1 的 88＝88 系含 5 占位文件计入）；
- 数差**非单向 7 枚，实为双向对账缺口**：
  - **族册登记但 cu130 五子目录无实体＝15 枚**＝归因两类：6 枚实存于闭集外子目录（birefnet/photomaker/yoloe/latent_upscaler/veda/art_is_explosion＝背景去除/photomaker/ultralytics/latent_upscale/veda/embeddings 功能件族·C-3 闭集射程外＝非漏枚）＋9 枚全树无实体（boogu×3／minimax_h3 fl2va 系列×4／z_image×2＝真缺枚候选·族册登记残留或命名漂移·勘察不自决归因）；
  - **cu130 五子目录有实体但族册未登记＝17 枚**＝登记缺口候选（krea2 风格 lora 全族 10 枚＋drama3 w4a8 变体＋MiniMax/boogu/gemma/minimax/motion 系列·准入腿现走拒放 fail-closed）。

**对刀二迁移的影响**＝刀二只搬盘上 83 枚实体，**迁移漏枚风险＝零**（83 枚全数搬·验收判据①以迁前 83 枚为基线恒等比对）；9 枚盘上本就无实体＝迁移零涉及；17 枚登记缺口系**既有状态非本刀引入**＝刀二零触登记面。补登记/清册建议归族册真源治理面另议（登记动作＝放行动作·非布局面职权）＝本席如实列册禁掩盖不自行补登。详见勘察报告 §2/§3/§4。

## 三、迁移脚本 dry-run 读数（回退可逆演练＝干跑面·禁真删真移）

### 迁移主流程 dry-run（默认）

- **停宿主前置检查**：三宿主 1101/2001/3001 全在跑（PID 43544/4308/56388·只读探测）＝dry-run 不阻断，提示实删前须停宿主（C-6 定窗）✓；
- **迁前基线枚数**：diffusion_models 15／text_encoders 19／vae 15／checkpoints 5／loras 29＝**合计 83**（去占位·与勘察同口径）✓；
- **动作清单**：move 五子目录实体→rmdir+mklink /J 建 junction→unet/clip 占位→迁后核验（fsutil 0xa0000003＋枚数恒等＋三宿主 object_info 探针清单）全数打印✓；
- **迁后枚数恒等**：dry-run 下迁后=0（未实移·gateway/models/ 五子目录仅占位文件被排除计）＝**如实反映 dry-run 未执行 move**＝MISMATCH 是干跑正确信号（--apply 实移后应恒等）。

### 回退分支 dry-run（-Rollback）

- 两步可逆打印：①rmdir 五子目录 junction 链接点（不触实体）②实体移回 cu130 原位＝启宿主候用户手动（禁脚本自启）✓；
- dry-run 无实删无实移。

### deny 面零触自证（干跑后现跑）

- cu130 五子目录仍为实体目录（15/19/15/5/29 未触·未 move 未建 junction 未删）✓；
- 三宿主 bat 零触／cu121 全树零触／aki 壳零触／现网进程禁杀禁启禁重启（脚本只探测不操作）✓；
- gateway/plugins/comfy_split/ 代码域零触（刀一施工域·本席零碰）✓；
- gateway/models/ 七子目录＋七占位齐在位✓。

## 四、写域自证（`git status --short` 现跑·本席改动面）

```
 M .gitignore                          （本席·增 gateway/models/ 行）
?? .collab/evidence/MMDMODELS-族册对账勘察-20261222.md  （本席·勘察报告）
?? tools/                              （本席·新建含 migrate-mmd-models.ps1）
（gateway/models/ ＝已 ignore 不入 git）
（.scratch/TK-MAINT-MMDMODELS-CENTRAL-20261222-1/ ＝临时工作物·席位守则落位）
```

＝恰本席三交付面（.gitignore／勘察报告／tools 脚本）＋ignored 数据面＋临时工作物＝全落派单写域闭集内零越界✓。他票件（comfy_split 改名·ticket 起草件·他席 evidence/回执）＝非本席产物如实注零触。

## 五、遗留如实（候主理/候用户）

1. **迁移窗实删候用户定窗（C-6）**＝本轮零做实删（禁动面）；脚本 `tools/migrate-mmd-models.ps1` 备妥，实删须 `--apply` 且先停宿主 1101/2001/3001（脚本硬拒在跑态）＝迁移窗另行派发；
2. **刀一并行改名实况登记（租约外零触）**＝勘察时族册已由 `gateway_weights.yaml` 改名为 `mmd_weights.yaml`（git mv RM 在册）＝勘察脚本两名兼容读新名✓＝写域零交集；
3. **族册对账缺口 9 枚真缺枚候选＋17 枚登记缺口**＝归族册真源治理面另议（登记/清册动作＝放行动作·非布局面职权）＝本席如实列册不自行补登（勘察报告 §2-B/§3）；
4. **占位文件名勘正三处**（text_encoders/vae/loras 票面模板名与 cu130 现读实有出入）＝按现读核实名置＝勘察报告与本回执双记；
5. `.scratch/TK-MAINT-MMDMODELS-CENTRAL-20261222-1/reconcile.py` ＝候收口窗清理（临时工作物守则）。

## 六、投递前对账槽行

本回执工件引用 claim 登记表内主张＝**零**（主张面全指用户裁定原话＋本仓现码现读＋勘察脚本实跑读数＋设计稿 §2 在册表更正）。槽行义务不适用＝如实申报沿票头 KEYGATE/REFWIRE/REGCONSUME 先例句式。

---

*回流落笔＝工程师席 mmdmodels-eng·2026-12-22·本轮非停宿主准备面完成（迁移窗实删候用户定窗 C-6 另行派发）。零 commit 归主理收口。*
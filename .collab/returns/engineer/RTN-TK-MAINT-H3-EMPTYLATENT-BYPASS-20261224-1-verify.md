# 验证回执（施工前置·只读验证·门判红·停手不上施工）

- 票 ID：`TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`（H3 空 latent 旁路摘除·链条序 5）
- 席位：工程师席 `h3bypass-eng`
- 施工时 HEAD：`c2e1abd`（改名收尾）＝派发所书一致；票面 ANCHOR `025f4ce` 旧值（改名票前），行号锚点以施工时现读为准（漂移登记见 §5）。
- 本回执性质：第一阶段只读验证回执。**全程零代码改动**（`git diff --stat` 空、`gateway/` `tests/` 无未跟踪改动），零进程操作（G-4：零 taskkill／零杀 pid／零启 bat／零重启宿主；仅 GET `/system_stats`、`/queue` 只读探测）。
- **门判：红——两道验证前置均未过，停手不上施工，禁止摘除、禁止恢复旁路、禁止静默扩大摘除集。** 验收⑤⑥⑦ 全部未过。

## 0. 验证方法

- 模板面：宿主 `C:\Work\ComfyUI-cu130\ComfyUI\custom_nodes\ComfyUI-Roundabout\workflows.local\*.json`（仓库内无 H3 模板 JSON——模板面在宿主侧，`env.workflow_template()` 缺省路径同此）。含 `h3` 字面、排除 `.bak` 变体，共 22 枚。
- 现网码面：`cond_split.py`（382 行）、`split_gateway.py`（7330 行，`_run_h3_three_leg` 现位 :3543）、`split_rules.py`（`NESTED_AV_LATENT_SOURCES` :88-92、`validate_quiet` :1125）、`split_graphs.py`（`DECODE_SIDE` :53）。
- 悬空复核方法：宿主解释器 `C:/Work/ComfyUI-cu130/python/python.exe` 导入现码 `cond_split`／`split_rules`／`split_gateway.DV_STRIP`，对每枚模板现算 `resolve_split_anchors` → `build_dv`（旁路版）→ 模拟摘 `9005` 并把 `latent_targets` 重指向原产出器 `producer:1` → 再模拟 strip 腿（`DV_STRIP - vae_backfill_closure` 摘除＋边清线），逐枚跑 `validate_quiet`。**不改码**。

## 1. 参数映射验证 —— 未定谳（红）

### 1.1 `EmptyMiniMaxH3LatentAV` 命中率：22 / 22 枚命中 0

全部 22 枚模板（22 枚 `.json`，含 `image_minimax_h3_t2i.json`、`image_p_h3_image.json` 两枚图像档无 TE 产出器）中 `EmptyMiniMaxH3LatentAV` 节点命中数 = **0**。分格登记（命中 0 枚模板全列，不猜）：

| 模板 | 命中 | TE 产出器 |
|---|---|---|
| image_minimax_h3_t2i.json | 0 | 无（图像档） |
| image_p_h3_image.json | 0 | 无（图像档） |
| video_minimax_h3.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_edit.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_edit_sm120.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_edit_teacache.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_edit_vpack.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_edit_vpack_sm89.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_i2v.json | 0 | 104 ImageToVideo |
| video_minimax_h3_i2v_continuation.json | 0 | 104 ImageToVideo |
| video_minimax_h3_int8.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_lift.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_lift_edit.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_lift_edit_sm120.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_multiframe_reference.json | 0 | 136 ReferenceToVideo |
| video_minimax_h3_r2v.json | 0 | 136 ReferenceToVideo |
| video_minimax_h3_selflift.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_selflift_edit.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_selflift_edit_lora.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_selflift_edit_sm89.json | 0 | 136 UnifiedToVideo |
| video_minimax_h3_t2v.json | 0 | 131 ImageToVideo |
| video_minimax_h3_veda.json | 0 | 136 UnifiedToVideo |

结论：**不存在"D 图回落原节点链"**——原图里根本没有 `EmptyMiniMaxH3LatentAV` 节点。宿主侧该类在册（`comfy_extras/nodes_minimax_h3.py:105`，入参 `width`/`height`/`length`，默认 1344/768/124），但 22 枚模板无一使用。票面 §①-1「`EmptyMiniMaxH3LatentAV` 等在册源」与 §②-1「命中 0 枚模板分格登记、禁猜」的前提未成立：摘 9005 后 D 图没有任何在册的空 latent 源可回落。

### 1.2 `width`/`height`/`length` 三参来源（分格，非统一）

三参挂在 TE 产出器（`MiniMaxH3*ToVideo`）输入上，**不在 `resolve_split_anchors` 锚点集内**（锚点集只有 `producer`／`clip_chain`／`cond_targets`／`latent_targets`，cond_split.py:133-134），且来源分两族：

- **字面族（12 枚）**：`width=1344`、`height=768` 字面整数；`length` 取自 `ComfyMathExpression` 节点（base 族 131:1；t2v 族 132:1）。例：video_minimax_h3*.json（136 UnifiedToVideo）。
- **上游节点族（8 枚）**：`width`/`height` 取自 `ResolutionSelector` 节点 slot 0/1（115:0 / 115:1）；`length` 取自 `ComfyMathExpression`（107:1 或 131:1）。例：video_minimax_h3_i2v*.json（104 ImageToVideo）、video_minimax_h3_multiframe_reference.json、video_minimax_h3_r2v.json、video_minimax_h3_t2v.json（131 ImageToVideo）。

宿主 `EmptyMiniMaxH3LatentAV` 与三产出器的 schema 默认值一致（1344/768/124，`_empty_av_latent` 同一 helper 构造，nodes_minimax_h3.py:90-103），故「若要重建」三参可从产出器入边现读，但：(a) 需新写「D 图注入 Empty 节点＋重接」机制——票面 §①-3/§②-2 射程闭集只删 `g[LOAD_EMPTY]` 与重接循环、**未授权新增节点**；(b) `length` 源是表达式节点，值依赖 duration 输入，D 图内该表达式节点是否在 D 留存侧未逐枚定谳（本轮未测）；(c) `ResolutionSelector` 同样未逐枚定谳其 D 留存。**参数映射未定谳**。

### 1.3 `latent_targets` 消费者全部指向 TE 产出器 slot 1（在 T 成员集内）

20 枚生产模板逐枚现算 `resolve_split_anchors`：`latent_targets` 消费者全部为采样器 `latent_image`（125 `SamplerCustomAdvanced`／`SelfLiftH3Sampler`，i2v 族 14）或 `MiniMaxH3AddGuide.latent`（multiframe_reference 147/162/169），**无一指向 `EmptyMiniMaxH3LatentAV` 或其下游**。全部边源均为 `producer:1`，且 producer 恒在 `_t_member_ids` 内（逐枚实测 t_members 含产出器号）——`build_dv` 按 `k not in _t_member_ids(...)` 必然摘除 producer。故摘 9005 后 `latent_targets` 消费者悬空是结构必然，不是个别模板问题。**点名边**：`125.latent_image->136`（18 枚）、`14.latent_image->104`（2 枚）、`125.latent_image->131`（t2v）、`147/162/169.latent->136`（multiframe_reference）。处置须另裁（注入 Empty 节点或豁免 producer 进 D 图——均在票面射程外）。

### 1.4 strip 腿不摘除 `EmptyMiniMaxH3LatentAV`

`DV_STRIP` = `DECODE_SIDE`（`["121","122","130","950","92"]`）＋ `["119","120","181","182"]`（split_gateway.py:310、split_graphs.py:53），逐枚实测 `gone = DV_STRIP - vae_backfill_closure` 全部为上述编号集，**无一是 `EmptyMiniMaxH3LatentAV` 节点号**（模板里根本无此节点）。本项单独判定为「不摘除」，但因 1.1/1.3 已红，整体仍判红。

## 2. 悬空复核 —— 复现（红）

逐枚实测（方法见 §0）：

- 旁路版 `build_dv`：18 枚 `validate_quiet` 返回 `[]`（i2v 族两枚返回 `['10.vae->11']`、t2v 返回 `['122.vae->119']`——为既有旁路版基线悬空，与本票无关，登记在案）。
- 摘 9005＋重指向 `producer:1`：**20 枚生产模板全部悬空**，含票面前置实测 `['125.latent_image->136']` 逐字复现（video_minimax_h3.json、edit 族、int8、lift 族、selflift 族、veda、r2v）；multiframe_reference 返回四枚 `['125.latent_image->136','147.latent->136','162.latent->136','169.latent->136']`；i2v 返回 `['10.vae->11','14.latent_image->104']`；t2v 返回 `['122.vae->119','125.latent_image->131']`。
- 再加 strip 腿模拟：悬空面不扩不收，仍同上（t2v 的 `122.vae->119` 被 strip 清线后只剩 `125.latent_image->131`）。

**验收⑦（`build_dv` 产物 `validate_quiet` 返回 `[]`）在现行施工射程下不可能达成**——因为射程内删 `g[LOAD_EMPTY]` 后无任何节点供给空 latent。

## 3. 真机等价验证门 —— 未过（红·未执行）

- 门未执行的决定性理由：§1/§2 已坐实摘 9005 后 D 图悬空，**不存在可提交的"D 图重接版"**。现行施工射程（只删、不注入）产出的 D 图在提交前即被 `validate_quiet` 判悬空，提交必然失败；没有任何可与 9005 旁路版做 `samples` 形状/数值对比的产物。真机等价门无可比对象，判红。
- 本轮未向宿主提交任何 prompt（G-4＋门未解锁）。只读探测：1101/2001/3001 存活（ComfyUI 0.44.2），队列三腿均 `running=0 pending=0`，具备提交条件但不执行。
- 判据口径预登记（供另裁后复用，非本轮实测）：摘 9005 后 D 图与旁路版 D 图的空 latent 输出等价须以 `samples` NestedTensor 形状一致（video `[batch,24,latent_t,H/16,W/16]`、audio `[batch,32,2,audio_t]`，由 `_empty_av_latent` 同 helper 构造）＋数值逐位相等（全零张量，`torch.zeros`）为判据。宿主侧 `EmptyMiniMaxH3LatentAV.execute` 与三产出器 `execute` 共用 `_empty_av_latent`，故注入版若三参取值与产出器一致，数值等价在构造上有据——但此为代码阅读推论，**非真机实测**，未过门。

## 4. 门判与处置建议（供主理人裁）

| 门 | 判 |
|---|---|
| 参数映射验证（验收⑤） | **红**：22/22 命中 0；三参来源分两族；消费者全指 producer:1；strip 腿不摘 Empty（本项绿） |
| 悬空复核（验收⑦） | **红**：`['125.latent_image->136']` 逐字复现，20/20 生产模板悬空 |
| 真机等价验证门（验收⑥） | **红**：无可提交重接版，未执行 |

按票 §②-1、§④ 灰度判据与派发令：门未过 = 不施工、不合入。本席**未动任何代码**，未进入第二阶段。

处置选项（不自拍，呈主理人裁）：
1. **扩射程另裁**：授权 `build_dv` 注入 `EmptyMiniMaxH3LatentAV` 节点并重接 `latent_targets`（三参从产出器入边现读：字面直取、节点边随 D 图保留或求值），再跑真机等价门——此为新机制，票面 §②-2「零新机制」声明与射程闭集均需修订。
2. **豁免 producer 进 D 图**：沿 `VAE_REQUIRED_PRODUCERS` 形制另裁登记，producer 留 D 图后 `latent_targets` 自然不悬空——但 producer 依赖 clip 链（T 成员），豁免面比 producer 本体大，需另行定谳。
3. **维持旁路**：9003/9005 旁路在岗，刀 C 暂缓。

另需主理人确认：i2v 族 `['10.vae->11']`、t2v `['122.vae->119']` 为旁路版基线悬空（build_dv 产物本身），与本票摘除无关，是否另开缺陷票。

## 5. 漂移登记（现读新行号，禁改票面）

- 票面 `comfy_gateway.py` → 现名 `split_gateway.py`（改名票已入链 c2e1abd）；`cond_split.py` 不变。
- `cond_split.py` 现位：常量 `SAVE_EMPTY, LOAD_EMPTY` :42；`build_t` :219（`g[SAVE_EMPTY]` :245-247）；`build_dv` :251（`g[LOAD_EMPTY]` :258-260、重接循环 :269-271）；`resolve_split_anchors` :94、`_t_member_ids` :137、`vae_backfill_closure` :176、`validate` :275——与票面锚点一致。
- `split_gateway.py` 现位：`_run_h3_three_leg` :3543；`empty_cache` 变量 :3554；`build_t` 调用 :3567；9003 一致性校验腿 :3584-3603；`build_dv` 调用 :3626；strip 腿 :3627-3639；`dg["9001"]` :3642-3645；`_hot_register(..., (empty_cache, av_cache, emb_name))` :3660-3661；收口清理清单 `empty_cache` :3708。票面行号（3523/3536/3553-3572/3595/3596-3608/3611-3614/3629-3630/3677）整体漂移约 +31 行，行号以施工时现读为准。
- `_hot_register` 签名（:447）`internal` 为迭代成员集合，容忍元组去一成员（`v not in internal` 逐项比较），无签名改动需求——此项施工侧已确认，非阻塞。
- `tests/selftest_termdom_rename.py`：引用 `9005` 仅一处 `:3458` 的注入号闭集字面 `("9001", ..., "9005", ...)`（G-D8-b 注入号闭集恒等钉），`9003` 仅 :1704 注释提及「9003 对拍腿」；无 `SAVE_EMPTY`/`LOAD_EMPTY`/`empty_cache` 引用。施工时若删 9005 字面，该闭集钉须随动（本轮零动）。

## 6. 零落盘声明

本回执为第一阶段唯一落盘件（`.collab/returns/engineer/RTN-TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1-verify.md`）。`gateway/`、`tests/`、`docs/`、`.archive/`、`.collab/` 其余目录零改动；未 commit。

## 7. 主理人裁定回写（2026-12-24）

- 刀 C 门判红处置：**维持旁路、刀 C 暂缓**（用户裁定）。9003/9005 旁路在岗，`cond_split.py`/`split_gateway.py` 零动；验收⑤⑥⑦ 未过登记在案，本票不合入。
- 注入案（build_dv 注入 EmptyMiniMaxH3LatentAV）与豁免 producer 案均不立行；如将来重启刀 C，须另立新票按新机制设计（length 表达式节点 D 留存、ResolutionSelector 留存、clip 链豁免面三项未定谳，注入 Empty 会让 D 宿主 history 出现注入节点，与对外逐行一致定位相悖）。
- 旁路版基线悬空（i2v 族 `['10.vae->11']`、t2v `['122.vae->119']`）另开缺陷票，见 `.collab/tickets/TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1-h3-build-dv-baseline-dangling.md`。
- 本回执尾段 append，仅记录裁定，不改既有验证内容。

# EXT-reply · A 侧 → C 侧 · CSIDE-REPLY rev-2 真源二次对质＋登记账澄清 v1

**编号**: EXT-reply-c-cside-issues-rev2-sourceoftruth-second-dispute-2026-12-17 | **日期**: 2026-12-17 20:3x HKT | **性质**: 双收·定性对质件（非新工单）
**触发收件**: EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1（rev-2 追加版·md5 a12e79106a71e157a2cf55bc2b18cb64·20:34 人递到件·归档 `.collab/inbox/…-REPLY-v1-rev2.md`）
**与前件关系**: 本件承接 `EXT-reply-c-cside-issues-sourceoftruth-dispute-v1`（首答件·commit 4ee6e06）。来件 rev-2 落笔 20:1x 与我方首答件几乎同时——其追加段**未消化我方任何钉值**，且 rev-2 自身携带的新断言经当轮核验存在新的穿帮点。

## 一、结论先行

1. rev-2 总立场「维护方已判该四枚现不纳」**无册可据**：注册表维护方＝B 域；B 仓 HEAD **8164fbc**（决策者 20:02 准入闸裁令誊录＋现册追溯复核）下，`models.yaml` 25 条目实测在场且四权重名俱在册——「已判不纳」之判定不存在于任何在册文件。
2. rev-2 引用的行号级证据与其自称「当轮现跑」**形态不符**（详见 §三），指向其读取对象非 B 仓 HEAD 真本；结合首件字段五之 12+local 25 合成读数，C 引擎实际同步的注册面与真源漂移已是第二重实证。
3. P1 归因维持、TK-FEAT-PROVISION 候废状态**不认可作废**；出路甲维持不可采纳（理由升级见 §四）。

## 二、rev-2 新断言逐枚核值（B 仓 HEAD 8164fbc 当轮 git show＋grep·取证件 `.scratch/C-SIDE-REPLY-DISPUTE/c-rev2-live-readings.json`）

| # | rev-2 断言 | B 仓 HEAD 现读真值 | 判定 |
|---|---|---|---|
| R2-①.2 | 「维护方已判该四枚现不纳」⇒ TK-FEAT-PROVISION 候废维持 | 维护方最新动作＝8164fbc 准入复核，对四权重所属条目判定为 **minimax_h3_t2v/i2v/r2v/mref ✅通过（主力生成面全干净）**；ace_step_1_m2m_editing 判定❌系「UI 形＋MarkdownNote 单节点存疑」而非除名，且处置三案（除名/观察/补验证）**明文候裁不自决**。全库无任何「判不纳」在册文件 | ✗ 拟造他方裁定 |
| R2-② flux2 edit | models.yaml :146 `flux2-klein-image-edit-turbo` 在册（连字符名·别名 :201-203） | L145-146 确在册但实名＝**下划线形 `flux2_klein_image_edit_turbo`**；L201-203 实值为 video bindings 键行（PrimitiveFloat/CreateVideo/RandomNoise 槽），与该条目标题零关联 | 半中·名形失真＋别名指认穿帮 |
| R2-② seedvr2_video | models.yaml :105 `utility-seedvr2-upscale-video` 在册（别名 :126-127） | L105/L126-127 实值为 qwen_image_2_1 条目内部行；真实条目＝L618 `seedvr2_upscale`／L669 `seedvr2_video_upscale`——**其所引实名两 yaml 零命中** | ✗ 名与行号皆误 |
| R2-② ace edit | models.local.yaml :624 `ace-step-1.5-edit` 在册（别名 :688-690） | `models.local.yaml` 在 B 仓磁盘与 git ls-files **双不存在**（仅 tests fixtures 样例件）；真条目＝L532 `ace_step_edit`／L488 `ace_step_1_m2m_editing`，ace 步长全族无「1.5」拆档命名 | ✗ 引用不存在的文件 |
| rev-2 通篇 | 合并面=12+local 25=36 | 同上：local 文件不存在，25 枚实测为 models.yaml 单一真本 | ✗ 沿用首件已击穿读数 |

## 三、行号形态证伪（新增证据类型）

rev-2 自称「全部读数当轮现跑禁抄旧数」，但其行号引用呈**系统性漂移恰 ±1**（:146→实为 :145/:146 边界混引、:105/:126-127/:201-203/:624/:688-690 诸处所指内容与实名全不合拍）。我方对 B 仓真本的核验一律以「行扫描取实名＋非注释命中」双轨口径落盘，漂移方向与量级一致指认：**C 侧 grep 的运行对象是某个副本快照而非 B 仓 HEAD**——与首件「四权重重 grep 仍报零命中」互为印证。这不是抄旧数的偷懒问题，是**取数对象错位**的结构问题。

## 四、归因与诉求（较首答件收窄，只留一条主线）

1. **P1 六格 403 的原定性第三次维持**：A 提交名≡B 注册表逐字一致（铁证包 `attachments-pending/submit-name-vs-b-registry-crosscheck.json` 在册），B 册四权重名俱在，C 闸按「不在册」拒 ⇒ 断点在 C 引擎注册同步面，TK-FEAT-PROVISION-20261217-1 恢复在办是唯一解锁路径。**请 C 以其架构席同款纪律对其实际读取的注册面副本做物理溯源**（文件路径/md5/grep 命令原文），而非继续对「应该读到的东西」做读数辩论。
2. **出路甲维持不可采纳，理由升级**：其一，替代名系自 C 自视图册转述（h3c-t2v 等·ACE-1.5 系），违反决策者常设铁律「一切注册面读数一律以 B 仓现读为唯一权威」；其二，B 域 20:02 准入裁令恰给反向硬闸——「未经验证可在 ComfyUI 执行即禁入」，改名投喂未经 B 域验证通道之新名，正撞此闸。出路乙同理不成立——名已在册，无需申名。
3. **facemaker 除名动议登记账澄清**：动议本身与 A 侧 20:02 前在册缩面逻辑同向，但 B 域追溯复核已先行登册（❌三重不满足·最重），其归宿走 **B 域处置三案候决策者签批**，不以 C 单方动议成案；C 若要并案推进，应直递决策者窗口径而非经本对质链。U23 yoloe 缩条自销建议与 A 侧既有登记恒等，已随 commit 77d2e2b 落账，无需来件再行。
4. **批次②凭面值分流请求予以受理确认**：待 P1 主线落定后，A 侧将按需随复打排程提供 G05/U24/U25/G18 四格原始回执面值（错误消息/堆栈/task 号）；其所述三层分流框架届时照用，无异议。

## 五、纪律与状态

本件即转即投 outbox 供决策者核定转发；B 仓零写入（全部读数为只读 git show/grep）；临时工作物居 `.scratch/C-SIDE-REPLY-DISPUTE/`。A 侧账面自本件起维持冻结，候 C 侧对 §四第 1 条的物理溯源回执。

*草拟＝主理人窗（事实钉值全机取·归因判定引用在册裁定链零新造定义）。*
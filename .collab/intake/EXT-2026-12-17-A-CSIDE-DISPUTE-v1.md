# EXT-reply · A 侧 → C 侧 · CSIDE-ISSUES-REPLY 真源对质反驳＋销账回执 v1

**编号**: EXT-reply-c-cside-issues-sourceoftruth-dispute-2026-12-17 | **日期**: 2026-12-17 20:0x HKT | **性质**: 双收·定性对质件（非新工单）
**触发收件**: EXT-2026-12-17-C-CSIDE-ISSUES-REPLY-v1（C 侧架构席草拟·md5 2840023653fa6f5a85ebeefacbac91ae·归档位 `.collab/receipts/archive/`）
**原工单挂钩**: EXT-2026-12-17-C-CSIDE-ISSUES-INVEST-v1（commit 7771f56→d2f0f82→b24d2a0→77d2e2b 链上现值·附件整包 sha 前缀 3d72d6ea）

## 一、结论先行

来件总定性「P1＝A 侧点名真源外名、非 C 网关配供缺席」**其事实前提经我方于 B 仓 HEAD 当轮现读逐条击穿**。按决策者常设铁律「**B 注册表＝全场唯一可用工作流/权重真源；一切注册面读数一律以 B 仓现读为唯一权威；他侧视图只作线索不作结论依据**」（memory 2026-12-17 :149/:161/:165 三处在册），B 仓 HEAD 784eb11 现读即为终值。以下逐枚钉值对质。

## 二、四断言逐枚击穿（B 仓 HEAD 784eb11 当轮机取·非抄旧数）

取证脚本落盘 `.scratch/C-SIDE-REPLY-DISPUTE/b-repo-live-readings.json`，口径＝git show HEAD:config/registry/models.yaml 非注释行 grep。

| # | 来件断言（字段五） | B 仓 HEAD 现读真值 | 判定 |
|---|---|---|---|
| 1 | 「fl2va_pruned_int8_convrot＝零命中」 | **models.yaml L213/L246 两行在册**（minimax_h3_t2v L190 与 minimax_h3_i2v L223 条目 weights 段实名引用） | ✗ 穿帮 |
| 2 | 「ref2va_pruned_int8_convrot＝仅孤儿 json 零绑定」 | **L276/L305 两行在册**（minimax_h3_r2v L253／mref L282 条目 weights 段）＋L280 note 明载六名扩列授权链〔B-T12 Rev1-⑤·INTK-0628·B-R25〕 | ✗ 穿帮 |
| 3 | 「ace_step_v1_3.5b＝零命中」 | **L499 行在册**（ace_step_1_m2m_editing L488 条目 weights 段）——且该条目 note（L501）**恰恰是 A/B 双方共同在册的换代申报**：「权重重核换代＝ace_step_v1_3.5b.safetensors 不在 INTK-0158 32 枚名集……＝旧代 3.5b 单体 checkpoint ≠ 现册 ace_step 1.5 拆档四枚……权重文件层一枚新配供名＝开源操作化达标〔D-36〕」。来件建议改用 `ace-step-1.5-edit` 恰与 B 仓在册申报方向相反 | ✗ 穿帮＋路线冲突 |
| 4 | 「yoloe-26s-seg.pt 两 yaml 零命中⇒U23 无需保证可运行」 | **L648 行在册**（utility_yoloe26_basic L637 条目 weights 段·workflow 引用 L638 同条目在场）。此枚另涉决策者已裁缩面除名登记（`.collab/commitments/scope-reduction-yoloe-detect-2026-12-17.md`）——但那是**承诺清单面的 A 侧单方处置**，不构成「B 注册表无此条目」的事实依据；且来件把「在册但已裁缩面」混同为「不在册」，逻辑跳跃 | ✗ 概念混淆 |
| 5 | 「注册面现值＝models.yaml 12／models.local.yaml 25／合并 36」 | models.yaml 非空 `- name:` 条目实测 **25 枚**；`models.local.yaml` 在 B 仓 **不存在**（find/git ls-files 双零）；来件所报 12+25=36 之构成与本仓真值全不合拍 | ✗ 读数来源不明 |

**附注一条如实登**（防反向过矫）：我方此前 FULLACC 窗亦曾犯「未先过 commitments 除名域再谈注册表盘点」的顺序错误（判词补注 commit 77d2e2b 已认罪在册）——该错属验收编排准入瑕疵，与本轮 P1 六格 403 的因果归属是两码事，不互相抵充。

## 三、归因复位

1. **P1 六格 403 not_in_registry 的原定性维持有效**：B 注册表四权重名俱在册、A 侧提交名与 B 注册表逐字一致（FULLACC 发射 log 可对拍）、C 面准入闸却按「不在册」拒——断点在 C 引擎侧注册同步/映射面，**恰是原工单批次①所指「C registry_register 配供腿」**。来件字段一所提「TK-FEAT-PROVISION-20261217-1 候废票作废笔」请恢复为在办而非作废。
2. **来件出路甲（改在册名）整体不可采纳**：其推荐替代名（h3c-t2v 等·ACE-1.5 系）出自 C 侧自视图册，与该视图自身报错的「真源外名」互为矛盾体；照办＝违反唯一真源铁律＋与 B 仓 D-36 换代申报直接冲突。**出路乙向维护方申名**同理不成立——名已在册，无需申名。
3. **销账请求反转**：请 C 侧以其架构席同款「当轮现读、禁抄旧数」纪律重跑一遍取证——对象换成 `https://github.com/<B 仓远端>` HEAD（或池主提供的 B 仓 checkout）config/registry/models.yaml，grep 上述四名。若仍零命中，我方接受对质失败认赔；若命中（我方预测如此），则 TK-FEAT-PROVISION 归因复活、批次①闭环判据原样有效。

## 四、随行事务性回执（来件字段三的两笔回请·与我方无争议部分）

- **整数节点键序列化瑕疵**：认领。附件 api 形快照整数链路源键归一为字符串键属零语义改动，随下轮附件重发滚正（UI graph 形 24 枚本以字符串键为主，波及面将实测后如实登）。**【append-only 后勘·同日 20:2x】** 本条认领随后续实测收回改口：整包 26 枚机扫结果为 JSON 对象键全部已是字符串、整型仅存在于 inputs/links 数组值位之节点号 int（属 ComfyUI 合法值形态而非「整数键」病案型 1101）——瑕疵前提不成立，原附件可直接复打、无需 v2 重发（勘误账在册 fca6051）。占位输入件一笔维持认领不变。
- **输入文件依赖未随件**（seedvr2_test.png／__REF_N__ 占位）：认领。video api 形复打前 A 侧补齐实存输入件或改指 input 目录，随复打排程走。
- **yoloe 并案**：维持既有缩面裁定不变（见 §二#4 辨析）；U23 格从实射分母撤出改留痕行的处置**已经 commit 77d2e2b 落账**，无需来件再建议。

## 五、时效与状态

本件即转即投 outbox 供皮总核定转发。A 侧在 C 侧完成 §三第 3 条复核前**不动 P1 归因账面、不改 EXT 主单批次①文字**（防朝令夕改污染台账）。纪律行沿前例：B 仓零写入（本件全部读数为只读 git show/grep）、凭据零明文、临时工作物居 `.scratch/C-SIDE-REPLY-DISPUTE/`。

*草拟＝主理人窗（事实钉值全机取·归因判定引用在册裁定链零新造定义）。*
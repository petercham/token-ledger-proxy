# 缺陷票：H3 `build_dv` 旁路版基线悬空（i2v / t2v）

状态：**draft**（开票轮＝只写票面；不动代码不动租约；租约候主理排程后实例化）

## 票头（登记区）

- 票 ID：`TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1`
- 票型：缺陷·现网既有悬空边（与刀 C 摘除无关）
- 起草席位：主理人（验证回执承继·只读现读）
- 开端读数：HEAD＝`c2e1abd`（2026-12-24）；缺陷面以 `cond_split.build_dv` 现行产物为准
- 发现来源：`TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1` 第一阶段只读验证回执 §2（`.collab/returns/engineer/RTN-TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1-verify.md`）——旁路版 `build_dv`（9005 在岗）逐枚 `validate_quiet` 复核时，18 枚返回 `[]`，两族返回既有悬空边。
- 前置票：无（独立缺陷）；关联票：刀 C（暂缓，裁定见验证回执 §7）；处置依赖：刀 C 若将来重启注入/豁免方案，本缺陷悬空边须一并复核是否被新机制波及。
- 候裁点：处置方向（strip 腿豁免 / `vae_backfill_closure` 补入 / 锚点集扩面）未定谳，**开票不预设**，验证阶段定谳后呈裁。
- 产品闸状态：缺陷票，零对外报文新增；验收格全机械可判。

## ① 目标

复现并消除 `build_dv` 旁路版产物中两族既有悬空边：

- **i2v 族（2 枚）**：`video_minimax_h3_i2v.json`、`video_minimax_h3_i2v_continuation.json` → `validate_quiet` 返回 `['10.vae->11']`。
- **t2v 族（1 枚）**：`video_minimax_h3_t2v.json` → `validate_quiet` 返回 `['122.vae->119']`。

两边均为 `vae` 入边指向 `DV_STRIP` 摘除集内节点（`122` ∈ `DECODE_SIDE`、`119` ∈ 补充集，`cond_split.py`/`split_graphs.py:53` 现读确认），即消费者留 D 图而供给节点被 strip 腿摘除。与刀 C 摘 9005 无关（旁路版即存在），与 `latent_targets` 悬空无关。

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 验证前置（施工前必过·回执登记）

- 逐枚现读定谳 `10` 与 `122` 节点身份（class_type / 入出边 / 是否 `VAE_REQUIRED_PRODUCERS` 形制内）、`11` 与 `119` 消费者的 D 留存理由（为何未被 strip 摘除）。
- 定谳 `vae_backfill_closure` 现行闭包是否本应覆盖这两节点、未覆盖原因（锚点集缺口 / strip 集过宽 / 消费者侧未豁免）；三类处置候选逐一评估副作用面（补入闭包 → 节点进 D 图的权重/内存代价；strip 豁免 → 解码侧职责泄漏面；锚点扩面 → `resolve_split_anchors` 禁动面评估）。
- 处置方向未定谳前**不施工**；定谳后呈主理人裁，禁自拍。

### ②-2 写域（定谳后按裁定展开·开票预登记）

- 候选写面：`gateway/plugins/comfy_split/cond_split.py`（`vae_backfill_closure` / `resolve_split_anchors`）、`gateway/plugins/comfy_split/split_graphs.py`（`DECODE_SIDE`）、`gateway/plugins/comfy_split/split_gateway.py`（strip 腿调用点）；测试域 `tests/selftest_comfy_split_parity.py`（钉滚更＋增格）。
- **禁动面**：`split_rules.py` 整文件零动（`validate_quiet` 是判据本身，改判据即自证）；`plugin_declaration.json`、`docs/`、宿主 ComfyUI 实例零触；G-4 硬门全程在岗（零 taskkill / 零杀 pid / 零启现网 bat / 零重启宿主）。

## ③ 验收标准（全部机械可判·QA 独立跑）

- **验收①（悬空清零）**：i2v 两枚、t2v 一枚模板旁路版 `build_dv` 产物 `validate_quiet` 返回 `[]`（QA 独立复跑夹具钉，方法与刀 C 验证回执 §0 一致：宿主解释器导入现码逐枚现算）。
- **验收②（无回归）**：其余 19 枚 H3 模板旁路版产物 `validate_quiet` 仍为 `[]`；`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_bridgecid_gateface.py` 全绿。
- **验收③（diff 闭集）**：`git diff --stat` 仅 §②-2 候选写面文件；`split_rules.py` 零行。
- **D-7 现网零扰动**：watchdog pid 恒等＋五业务端口 pid 恒等（换码装载另闸）。

## ④ 灰度判据

- 灰度形式＝验证前置定谳 + 主理人裁定处置方向后才施工；回滚触发项：验收①或②任一不符＝`git revert` 整票回滚（无数据迁移）。
- 在岗行为声明：施工前 i2v/t2v 分段腿行为与现码恒等（悬空边在岗）；换码装载走四段部署另闸，本票施工不现效。

## ⑤ 边界约束

1. 只修两族两边，不扩面处理其他模板（逐枚复核面 22 枚全列于验证回执 §1.1，19 枚 `[]` 零触）。
2. 不改 `validate_quiet` 判据；不为清零而放宽 strip 腿以外的新摘除。
3. 验证前置定谳未出前零施工；处置方向呈裁不自拍。
4. 施工时现读发现行号锚点漂移须停手上报，禁改票面。

## 租约段（票内·未实例化）

- 票 ID：`TK-DEFECT-H3-BUILD-DV-BASELINE-DANGLING-20261224-1`
- 路径集（glob·定谳后收窄）：`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/split_graphs.py`、`gateway/plugins/comfy_split/split_gateway.py`、`tests/selftest_comfy_split_parity.py`
- 席位 ID：工程师席（验证＋施工）／QA 席（验收）——租约实例化时由主理人排程

## 裁定回写（2026-12-24·验证前置 §②-1 定谳后）

1. **i2v 处置：豁免供给节点出 T 成员**——供给节点（VAELoader）在 D 图另有消费者（VAEDecode）时不吸入 T 成员，供给节点双图留存。机制细节以施工席现读 `cond_split.py` 全文定谳为准（`_t_member_ids` 双用 keep/exclude 与 `build_t` vae pop 语义协同）；冲突即停手上报，禁静默改机制。
2. **验收①口径修订**：由「旁路版 `build_dv` 产物」改为「**strip 腿后产物** `validate_quiet` 返回 `[]`」；t2v 在岗 strip 腿后已自愈，满足；必修面只剩 i2v 两枚。
3. **候选 (a) 否决**：`VAE_CONSUMED_CLASSES` 表零动。
- 本裁定回写只追加，不改票面既有内容；施工以本节为准。

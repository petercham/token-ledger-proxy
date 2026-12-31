# 施工票：H3 空 latent 旁路摘除（第一刀刀 C 拆出另票）

状态：**draft**（开票轮＝只写票面；不动代码不动租约不动账本；租约候主理排程后经 B2 lease-issuer 实例化）

## 票头（登记区）

- 票 ID：`TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`
- 票型：维护·功能变更（轻量工作分支）
- 起草席位／修票权席位：架构席（链条设计实例·零施工）
- 开端读数：ANCHOR＝`025f4ce`（起草轮实跑 `git rev-parse --short HEAD`·2026-12-24）
- 前置票：`TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1`（术语治理，链条序 4；本票为链条序 5、链条尾项，解锁条件＝术语治理 QA 签）；承继关系：`TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1` 刀 C 拆出（第一刀先行刀 A/B/D/F，本票闭合刀 C）
- 候裁点：零枚（刀 C 拆出另票为链条设计 §三 推荐裁定 (c)；本票只细化落点与验证前置不改方向）
- 设计件真源＝`.collab/architect/设计-三刀任务链-20261224.md` §1.1、§3（本票四字段与设计逐节对应：①↔§3.1、②↔§3.2、③↔§四验收门、④↔§3.2、⑤↔§六）；前置设计 `.collab/architect/设计-摘除latent-cache注入器-20261223.md` §二 刀 C 承继（本票不改前置设计）
- 裁定来源：用户已拍板停用 facade latent cache 注入器（`LoadMiniMaxH3AVLatentCache` 直连解码旁路不得再被注入）＋链条设计 §三 推荐裁定 (c)（主理人转达·不得重新征询）
- 回执收口并笔：回执收口并笔
- 放行登记落位：本票放行登记＝票面尾段 append＝不单落放行登记文件
- 三问可答字段（机制类·三答必填）：
  - ① 执行点问＝**摘 H3 空 latent 旁路 9003/9005**＝`cond_split.build_t` 删 `SAVE_EMPTY`（:245-247）、`build_dv` 删 `LOAD_EMPTY`（:258-260）与 `latent_targets` 重接（:269-271）；`_run_h3_three_leg` 删 9003 一致性校验腿（:3553-3572）、`build_dv` 调用去 `empty_cache` 参（:3595）、清理清单去 `empty_cache`（:3677）；零新机制（D 图回落原节点链重建空 latent，参数映射须验证前置定谳）；
  - ② 状态持有问＝**零新盘上状态面**＝`CACHE_DIR/<tag>_empty.safetensors` 写入与读取随旁路退场（T 图不再落、D 图不再读）；`empty_cache` 变量退场；其余 H3 三段腿（`av_cache` D→V 桥、cond 桥 `9002`／`9004`）零动；
  - ③ 失效归属问＝失效方向为「D 图悬空」——摘 9005 后 `latent_targets` 消费者回落吃 `producer:1`，而 producer 在 T 成员集内、`build_dv` 摘除集把它一并摘除，前置实测 `validate_quiet` 返回 `['125.latent_image->136']`（20+ 枚 H3 模板全同形制）；验证前置（参数映射＋真机等价门）未过＝不合入，非「误杀正常请求」——H3 三段腿在验证前保持现码行为。
- 三域归属：插件代码域（`gateway/plugins/comfy_split/cond_split.py`＋`comfy_gateway.py`）＋测试域（`tests/` 册滚更）；零契约域零 docs 域零宿主域零申报域
- 威胁实例背书＝用户事故实证（第一刀承继）＝上游从宿主 `/history` 回显看到 `LoadMiniMaxH3AVLatentCache` 直连解码旁路与 `<tag>_empty.safetensors` 文件名，投送持续出问题（主理人转达）；H3 空 latent 旁路是注入器总表 I-4／I-5 的剩余射程
- 产品闸状态＝用户 L0 直拍（停用注入器）＋链条设计 (c) 裁定＝产品闸在场；零对外报文新增（宿主图内节点减少，非对外面新增）
- 产品符合性确认＝验收格全机械可判（③ 判据皆 grep 计数＋`validate_quiet` 夹具钉＋真机等价门）；关键例子＝见 §③ 验收⑦
- 灰度判据＝见 §④（票内声明字段·机械比对·不得现场裁量）
- 投递前对账槽行＝本票零引用 claim 登记表内主张（主张面全指设计件在册裁定＋本仓现码现读＋起草轮实跑读数）＝槽行义务不适用＝如实申报沿先例

## ① 目标（需求面值全誊·裁定在册）

摘除 H3 空 latent 旁路（第一刀刀 C）：T 段不再落 `<tag>_empty.safetensors`（`9003` SaveMiniMaxH3AVLatentCache）、D 段不再读盘（`9005` LoadMiniMaxH3AVLatentCache），D 图回落原节点链重建空 latent（`EmptyMiniMaxH3LatentAV` 等在册源，`split_rules.py:88-92` `NESTED_AV_LATENT_SOURCES`）。前置实测已坐实悬空（`validate_quiet` 返回 `['125.latent_image->136']`、20+ 枚 H3 模板全同形制）——本票的施工前置是**验证**，不是**施工**：

1. **参数映射验证（验证前置一）**：`EmptyMiniMaxH3LatentAV` 的 `width`／`height`／`length` 三参在 20+ 枚 H3 模板中的来源现读定谳（节点号／字段名／默认值），逐模板比对；来源不统一处分格登记、禁一刀切；
2. **真机等价验证门（验证前置二）**：摘 9005 重接后 D 图产物 `validate_quiet` 返回 `[]` **且**真机提交 D 图与 9005 旁路版的空 latent 输出等价（`samples` 形状与数值可比口径在回执声明）；真机门未过＝不合入；
3. **旁路摘除**：`build_t` 删 `SAVE_EMPTY`、 `build_dv` 删 `LOAD_EMPTY` 与 `latent_targets` 重接、`_run_h3_three_leg` 删 9003 校验腿与 `empty_cache` 参/清理项；`SAVE_EMPTY`／`LOAD_EMPTY` 常量（`cond_split.py:42`）退场；
4. **分段主干零触**：`build_t` 的 `SAVE_COND`（:242）与 `build_dv` 的 `LOAD_COND`（:255）零触；`_run_h3_three_leg` 的 T/D/V 提交、strip 腿（:3596-3608）、`dg["9001"]` D→V 桥（:3611-3614）、`build_b` V 段零触；`_bridge_cid`／`_submit_cid` 同值律零触；
5. **测试连带**：`tests/selftest_comfy_split_parity.py` PINNED 钉滚更＋H3 悬空增格；`tests/selftest_termdom_rename.py` 复核是否引用 `9005`／`SAVE_EMPTY`／`LOAD_EMPTY`（引用则随动）。

### 缺口盘点（设计在册·本票修哪条）

| # | 缺口 | 本票处置 |
|---|---|---|
| G-1 | T 图 `9003` SaveMiniMaxH3AVLatentCache 落 `<tag>_empty.safetensors`（`cond_split.py:245-247`） | **本票主修面**＝删 `g[SAVE_EMPTY]` |
| G-2 | D 图 `9005` LoadMiniMaxH3AVLatentCache 读盘旁路（`cond_split.py:258-260`）＋`latent_targets` 重接（:269-271） | **本票主修面**＝删 `g[LOAD_EMPTY]` 与重接，D 图回落原节点链 |
| G-3 | `9003` 一致性校验腿（`comfy_gateway.py:3553-3572`） | **本票随动面**＝随 `9003` 退场一并删除 |
| G-4 | D 图悬空（摘 9005 后 `validate_quiet` 返回 `['125.latent_image->136']`） | **本票前置面**＝参数映射验证＋真机等价验证门（§②-1）；悬空未解前不合入 |
| G-5 | D→V 桥 `dg["9001"]`／`split_graphs.build_b` 的 `LoadMiniMaxH3AVLatentCache`（`av_cache`） | **票外面**＝分段主干桥，零触 |
| G-6 | `SAVE_EMPTY`／`LOAD_EMPTY` 常量（`cond_split.py:42`） | **本票随动面**＝退场 |

## ② 规格（声明闭集＝本票唯一可写面·写域级）

### ②-1 验证前置（施工前必过·回执登记）

- **参数映射验证**：施工席在写代码前先落验证回执，逐项现读定谳：
  - `EmptyMiniMaxH3LatentAV` 节点在 20+ 枚 H3 模板（现网模板面）中的命中率（命中 0 枚模板须分格登记——若某模板无 `EmptyMiniMaxH3LatentAV`，D 图回落链须另定来源，禁猜）；
  - `width`／`height`／`length` 三参的来源（原图哪个节点/哪个字段、是否可从 `resolve_split_anchors` 锚点集派生、默认值口径）；
  - D 图回落后 `latent_targets` 消费者（采样器 `latent_image` 入边）是否全部指向 `EmptyMiniMaxH3LatentAV`（或其下游）——若有消费者指向 producer:1 且 producer 在 T 成员集内，须在回执点名该边与处置（豁免 producer 进 D 图须另裁登记，禁静默扩大摘除集）；
  - strip 腿（`comfy_gateway.py:3596-3608`，`DV_STRIP - vae_backfill_closure` 摘除集）是否摘除 `EmptyMiniMaxH3LatentAV`——若摘除，D 图回落后悬空面比参数映射更宽，须在回执点名并给出处置（strip 腿豁免形制另裁）。
- **真机等价验证门**：验证回执含真机提交对比——摘 9005 重接后 D 图与 9005 旁路版 D 图的空 latent 输出等价判据（`samples` 形状一致＋数值可比口径声明）；**真机门未过＝不合入**（第一刀票 §六 R-3 形制承继）。

### ②-2 `gateway/plugins/comfy_split/cond_split.py`（刀 C 主面）

- `build_t`（:219-248）：删 `g[SAVE_EMPTY]`（:245-247）；`build_t` 签名去 `empty_cache` 参（:219）；`SAVE_COND`（:242）零触；T 成员集 `_t_member_ids`（:222）零动。
- `build_dv`（:251-272）：删 `g[LOAD_EMPTY]`（:258-260）与 `latent_targets` 重接循环（:269-271）；`build_dv` 签名去 `empty_cache` 参（:251）；`LOAD_COND`（:255）与 `cond_targets` 重接（:263-265）零触；D 图留存集 `if k not in _t_member_ids(...)`（:253-254）零动。
- 常量（:42）：`SAVE_EMPTY, LOAD_EMPTY = "9003", "9005"` 退场（`SAVE_COND, LOAD_COND = "9002", "9004"` 零动）。
- **禁动面（本文件内）**：`resolve_split_anchors`（:94-134）、`_t_member_ids`（:137-173）、`vae_backfill_closure`（:176-212）、`validate`（:275-283）零动；`build_t`／`build_dv` 其余段零动。

### ②-3 `gateway/plugins/comfy_split/comfy_gateway.py`（刀 C 随动）

- `_run_h3_three_leg`：删 `empty_cache` 变量（:3523）；删 `build_t` 调用参（:3536）；删 `9003` 一致性校验腿（:3553-3572）；`build_dv` 调用去 `empty_cache` 参（:3595）；收口清理清单去 `empty_cache`（:3677）；`_hot_register(..., (empty_cache, av_cache, emb_name))`（:3629-3630）的 `empty_cache` 元组成员退场（改 `(av_cache, emb_name)`，施工席现读确认 `_hot_register` 签名容忍）。
- **禁动面（本文件内）**：strip 腿（:3596-3608）、`dg["9001"]`（:3611-3614）、`rewrite_arch_suffix`（:3616）、T/D/V 提交与 gauge、cond 桥推定名（:3586-3591）、`_bridge_cid`／`_submit_cid`、段腿 `run_split`／`run_generic_ab`／`run_generic_tsplit`／`_ab_leg_b`／`run_passthrough`——函数体一律字节零触。

### ②-4 `tests/`（刀 F 滚更）

- `tests/selftest_comfy_split_parity.py`：PINNED 哈希钉随 `cond_split.py`／`comfy_gateway.py` 字节变化现值现算滚更（旧→新对注，沿册形制）；增格：`build_dv` 产物 `validate_quiet` 对 H3 夹具返回 `[]`（验收⑦ 机械钉）；头注中 `9003`／`9005` 旁路描述改写为「D 图回落原节点链」语义。
- `tests/selftest_termdom_rename.py`：施工时复核是否引用 `9005`／`SAVE_EMPTY`／`LOAD_EMPTY`，引用则随动滚更；无引用则零动。
- `tests/selftest_bridgecid_gateface.py`：`_bridge_cid`／`_submit_cid` 同值律零触，本册零动。

### ②-5 禁动面（全票）

- `gateway/plugins/comfy_split/split_rules.py` **整文件零动**（`validate_quiet`／`NESTED_AV_LATENT_SOURCES`／`apply_a`／`apply_b` 全部保留；若验证前置定谳需豁免形制落 `split_rules`，须停手上报另裁，禁顺手改）；
- `gateway/plugins/comfy_split/split_graphs.py` 零动（`build_b` 的 `LoadMiniMaxH3AVLatentCache` 吃 `av_cache` 是分段主干桥）；
- `plugin_declaration.json`、`docs/`、`.archive/`、`audits/`、宿主 ComfyUI 实例零触。

## ③ 验收标准（全部机械可判·QA 独立跑·逐条可独立验证）

- **验收①（H3 旁路计数＝0）**＝`grep -n 'SAVE_EMPTY\|LOAD_EMPTY' gateway/plugins/comfy_split/cond_split.py` 计数＝0；`grep -n 'LoadMiniMaxH3AVLatentCache' gateway/plugins/comfy_split/cond_split.py` 计数＝0；`comfy_gateway.py` grep `9003` 一致性校验段计数＝0。
- **验收②（签名去参钉）**＝`grep -n 'def build_t\|def build_dv' cond_split.py` 签名均无 `empty_cache` 形参；`grep -n 'empty_cache' comfy_gateway.py` 计数＝0（`_run_h3_three_leg` 内 `empty_cache` 变量与清理项全灭）。
- **验收③（cond 桥零触钉）**＝`grep -n 'SAVE_COND\|LOAD_COND\|9002\|9004' cond_split.py` 调用点计数与施工前恒等；`git diff cond_split.py` 对 `resolve_split_anchors`／`_t_member_ids`／`vae_backfill_closure` 区段零行。
- **验收④（D→V 桥零触钉）**＝`git diff comfy_gateway.py` 对 `dg["9001"]`（:3611-3614）与 strip 腿（:3596-3608）区段零行；`git diff split_graphs.py` 零行。
- **验收⑤（参数映射验证回执在位）**＝回执含 §②-1 参数映射验证四项定谳（命中率、三参来源、`latent_targets` 消费者指向、strip 腿摘除评估）；来源不统一处分格登记在位。
- **验收⑥（真机等价验证门在位）**＝回执含真机提交对比读数（摘 9005 重接后 D 图与旁路版空 latent 输出等价判据与实测结果）；真机门未过＝验收未过。
- **验收⑦（H3 悬空钉）**＝`build_dv` 产物 `validate_quiet`（`split_rules.py:1125`）对 H3 夹具返回 `[]`（前置实测 `['125.latent_image->136']` 须清零；QA 独立复跑夹具钉）。
- **验收⑧（自测全绿）**＝`python tests/selftest_comfy_split_parity.py` 与 `python tests/selftest_bridgecid_gateface.py` 独立复跑全绿（PINNED 钉滚值与施工后码面现值一致，新增 `validate_quiet` 增格在场）；`git diff --stat` 仅 `cond_split.py`／`comfy_gateway.py`／`tests/*` 三类文件。
- **D-7 现网零扰动（QA 验收当拍现读）**＝watchdog pid 恒等＋五业务端口 pid 恒等＋`nvidia-smi --query-compute-apps` 只 query 子命令零写参（换码装载＝四段部署另闸＝本票只落声明不现效）。
- **G-4 硬门**＝全程零真网进程操作＝零 taskkill／零杀 pid／零启现网 bat／零重启宿主。

## ④ 灰度判据（票内声明字段·机械比对·不得现场裁量）

- 灰度形式＝**验证门先行、施工后行**：§②-1 两道验证前置（参数映射＋真机等价）回执在位才解锁施工；判据＝验收⑤⑥机械读数在位＋验收①②③④⑦⑧全过。
- **回滚触发项**：验收⑦（H3 悬空）与验收⑥（真机等价门）任一不符＝整票 `git revert` 回滚（无数据迁移、`<tag>_empty.safetensors` 写入/读取同时恢复）；回滚后 H3 旁路恢复、D 图悬空面与现码恒等。
- **在岗行为声明**：验证前置与施工完成前，H3 三段腿行为与现码逐字节恒等（9003/9005 旁路在岗）——本票施工不现效，换码装载走四段部署另闸。

## ⑤ 边界约束

1. **摘除射程闭集**＝仅 `9003` T 图落盘旁路、`9005` D 图读盘旁路及其重接；D→V 桥（`dg["9001"]`／`build_b` 的 `LoadMiniMaxH3AVLatentCache`）与 cond 桥（`9002`／`9004`）是分段主干，零触；
2. **验证前置纪律**：参数映射验证与真机等价验证门未过＝不施工、不合入；豁免 producer 进 D 图（若验证前置定谳需要）须沿 `VAE_REQUIRED_PRODUCERS` 形制并在回执登记，禁恢复旁路、禁静默扩大摘除集；
3. **cid 同值律白纸**：`_bridge_cid`／`_submit_cid`（`comfy_gateway.py:4284-4305`）零 diff，`client_id` 保持 `facade-bridge-<host>`，禁改名；
4. **写域闭集**：`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`tests/selftest_comfy_split_parity.py`（`tests/selftest_termdom_rename.py` 仅复核引用时随动）；写域外零文件；
5. **零现网操作**：G-4 硬门全程在岗，换码装载走四段部署另闸，本票施工不现效；
6. **前置件只读承继**：第一刀设计／票与链条设计零改动；本票施工中现读发现行号锚点漂移须停手上报，禁自行改写锚点。

## 租约段（票内·经架构签注由 B2 lease-issuer 实例化·本 draft 未实例化）

- 票 ID：`TK-MAINT-H3-EMPTYLATENT-BYPASS-20261224-1`
- 路径集（glob）：`gateway/plugins/comfy_split/cond_split.py`、`gateway/plugins/comfy_split/comfy_gateway.py`、`tests/selftest_comfy_split_parity.py`（`tests/selftest_termdom_rename.py` 候复核）
- 席位 ID：工程师席（施工）／QA 席（验收）——租约实例化时由主理人排程
- 哈希：实例化时由 lease-issuer 计算（本 draft 未实例化）

## 状态机与串行闸注

- 维护票轻量工作分支：节点 1–3 合并为轻签点（产品＋架构合签），节点 4–6 全保；串行执行纪律＝一票活跃，本票施工与验收在位期间不并行其他写票。
- 前置解锁：术语治理 `TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1` QA 签件在位才施工（链条序 5、链条尾项）；验证前置（§②-1）回执在位才解锁代码施工。
- ANCHOR `025f4ce` 与施工时 HEAD 不一致时，工程师席须先复核 §② 行号锚点（行号以施工时现读为准，漂移即停手上报）。

## 候裁单列（零枚·呈裁不自拍）

- 无。刀 C 拆出另票为链条设计 §三 推荐裁定 (c)（理由在案）；验证前置两道门为架构席裁定并给出理由（§②-1：(a) 闭包测算与 (b) 参数映射均未定谳，验证前置隔离到独立票是唯一可机械验收的路径）。

## 风险登记入票

- R-1 D 图悬空未解（前置实测 `['125.latent_image->136']`）＝验证前置两道门＋验收⑦ 守卫，悬空未解前不合入；
- R-2 `EmptyMiniMaxH3LatentAV` 参数来源不统一（20+ 模板分格）＝§②-1 分格登记纪律，禁一刀切；
- R-3 strip 腿摘除 `EmptyMiniMaxH3LatentAV`＝§②-1 strip 腿评估，摘除则豁免形制另裁；
- R-4 真机等价门误判（`samples` 数值可比口径未声明）＝回执须声明可比口径，QA 独立复跑；
- R-5 `_hot_register` 元组去 `empty_cache` 成员误伤＝§②-3 现读确认签名容忍，回执登记。

# CONDENSEG 产品范围签 v1（节点 3 离开·追签·2026-12-18）

- 席位＝产品（姜通透）·fresh 窗单实例（prod-condseg-n35·同窗串行两枚之签一）·日期＝2026-12-18·本件居 `.collab/product/`（本席写域）
- 被签票＝`TK-DEF-CONDENSEG-20261218-1`（缺陷·修复票·单刀·正式桶 released 态）
- 签认范围＝**单枚：产品范围签（节点 3 离开·3→4）＝追签性质**（白纸见 §四）。产品交付签（节点 1）已另笔在册（`2026-12-18-CONDENSEG-产品交付签-v1.md`）；节点5 收口产品签＝本窗同笔串行另落（另件另 sha）。
- 三判据＝①零产品语义新增（能力面 fail-safe 收口）②范围零扩张（正刀 REFPRUNE 另票轨不混入＋同源 CONDCACHE 另票不混入）③可用面零收窄（28 枚快照 26 枚逐字节零扰动＋H3 族点名钉）——逐判见 §一～三。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读＋链上读数＋引用锚，沿 REFWIRE／REGCONSUME／CONDENSEG 交付签同判在册；与被签票面「claim 登记表引用申报」段零引用申报互证一致）。

## 〇、现读输入面（全部本席现读·sha256 前16 实算）

| 引用锚 | 现读 sha256（前16） | 链对齐 |
|---|---|---|
| 票面 `.collab/tickets/TK-DEF-CONDENSEG-20261218-1-condseg-bridge-exemption.md` | `3bb129ac5ce91cda` | ＝交付签窗值恒等✓＝放行登记 append 后现值零改再证 |
| 判定件 `docs/product-requirements.md` | `03e1a2e8f8e30a48` | ＝交付签窗值恒等✓＝判定件零滚动（§一-2 直证） |
| 产品交付签（节点1 追签笔）`.collab/product/2026-12-18-CONDENSEG-产品交付签-v1.md` | `8721e609c8de19fe` | ＝链上登记笔 2030626 自宣值恒等✓ |
| 施工回执 `.collab/returns/engineer/TK-DEF-CONDENSEG1-施工回执-v1.md` | `d5fd5cf81e005017` | ＝QA 节点4 验收件链值恒等✓ |
| 节点4 判词 `.collab/audits/QA-NODE4-TK-DEF-CONDENSEG.md` | `4e46b83aaf415bba` | 现值（链上笔 c032236 载荷件） |
| QA G-C2 重放读数件 `.scratch/QA-CONDSEG-N4/gc2-replay-out.json` | `62ab50a59079ad63` | ＝QA 验收件哈希链值恒等✓ |
| QA G-C3 复算读数件 `.scratch/QA-CONDSEG-N4/gc3-recipe-recompute-out.json` | `350d509029dafa88` | ＝QA 验收件哈希链值恒等✓ |
| CONDCACHE 另票 draft `.collab/tickets/drafts/TK-FEAT-CONDCACHE-20261218-1-cond-bridge-content-fingerprint-cache.md` | `6da1c0a97ed1bcc6` | 现值＝状态行白纸 draft（未放行未搬桶·票面现读首段） |
| 先例形制 `.collab/product/2026-12-18-REFWIRE-节点5-产品签-v1.md` | `2e1042ef19c51527` | 现值（收口四目形制参照＝签二载体） |

开窗锚＝HEAD `75153ca`（本席现跑 `git rev-parse --short HEAD`）；git 零操作（不 commit、不 push·沿主理受命指令）。
链上两笔现跑核验（`git merge-base --is-ancestor`）：节点4 施工 `533151a` **在 HEAD 链**＋节点4 独立验收 `c032236` **在 HEAD 链**＝本签判据全部挂已在链实据面。

## 一、判据① 零产品语义新增＝**成立**

1. **修复口径＝用户 L0 已裁在册＝能力面向 fail-safe 收口。**决策者白纸（2026-12-18 转达）「不可拆的就不拆，跟着主生成段即可」＝最高裁定源在册；票头「产品闸状态＝不适用新裁」＝裁的是既有三段拆承诺（判定件条目 19／26）在特定图族上的缺位判定补齐，非新能力、非新语义面——该定性交付签 §一.1/§一.2 已逐项签认＝本签引用不重开，范围面对其无对立主张。
2. **判定件零滚动直证**＝判定件现读 `03e1a2e8…`＝本席交付签窗值恒等＝自批版后零改；条目 19「三段拆分」／条目 26「在册模三段路由」面值不变＝「不可拆的不拆」不触发判定件任何改宣（交付签 §四-3 白纸兑现直证）＝**产品语义面在本票范围内零新增、零变更**。
3. **承诺面一句话范围不变**＝本票产品承诺面＝「ACE1.5 族脏格（`generate_audio_codes` 真值位）直落两腿现状路」（交付签 §三白纸）＝范围签对该承诺面范围零扩写、零收窄异议。

## 二、判据② 范围零扩张＝**成立**

1. **码面声明闭集兑现直证**＝票 §② 声明闭集＝四件（`split_rules.py`＋两枚 tests＋回执落位）；QA 节点4 G-C4 现读＝`git diff --name-only 903b5d3..HEAD` 恰 **4 文件** ⊆ 租约三目；`comfy_gateway.py` blob 恒等 `e33b9e07…`（REFWIRE 在册值＝本票零触）；六函数（`apply_cond_t`／`apply_cond_d`／`cond_replayable`／`cond_stale`／`derive`／`resolve_recipe`）AST 函数体 sha 新旧**六枚恒等**（`a854dcd3…`/`e0254293…`/`3aa60d2d…`/`12b56133…`/`4484bf43…`/`3b5f1bd1…`）＋`RECIPE_VERSION` 新旧均 2 零滚＋diff hunk 恰三处＝判定新增限定在 `cond_split_info` 第四族单点＝无隐藏语义扩面。
2. **禁动面兑现**＝deny_globs 零命中（QA 边界审计：`registry_face.py`／`plugin_declaration.*`／`gateway_weights.yaml`／`data/**`（配方盘 mtime 零触）／`monitor/**`／`collector_proxy.py`／`keyauth.py`／`config.json`／`docs/**`）＝配方缓存盘零手工触／B 快照图零触／实例进程零触＝范围收口全机械可审。
3. **正刀 REFPRUNE 另票轨不混入**＝REFWIRE 先例在册候名 `TK-FEAT-REFPRUNE-*` 未用未开（REFWIRE 收口登记 §九「正刀正票＝候名另票轨」沿宣在册）；本票收口面与载荷面零「参考图支持面」语义＝两票零交集直证（本票 diff 四目不含 registry_face／参考图族任何件）。
4. **同源 CONDCACHE 另票不混入**＝`TK-FEAT-CONDCACHE-20261218-1`（cond 桥内容指纹缓存·TE 段跨请求保温＝**新能力面**）现读态＝**draft**（`.collab/tickets/drafts/` 未放行未注入租约·票面状态行白纸）＝其任何语义（缓存保温＝新可用面）零入本票范围；放行笔 S-1 次序落字＝CONDCACHE 后于本票施工且串行义务由其侧核对③单侧承担＝两票边界制度面在册。本票载荷对 CONDCACHE＝纯前置基线（G-K4/G-K5 依赖向）＝范围零互掺。

## 三、判据③ 可用面零收窄＝**成立**

1. **快照重放面＝只收脏格**＝QA G-C2 独立重放（`62ab50a5…` 读数件在场）：28 枚在册快照 cond 面修复前 7 枚→修复后 5 枚＝**恰 2 枚翻 None**＝钉值 sig `a04f072f6f3585d3`／`eb9af02421d3d180`＝两枚 T 腿 ValueError error 直证图（票 §① 探针直证对位）＝**翻的恰是本来就红的脏格**；其余 **26 枚逐字节零扰动**（非翻枚 cond 面 JSON 规范化序列化恒等＋derive 其余配方面恒等＋签名 28 枚前后稳定＝三读数全 true）＋与起草轮基线四字段全枚咬合（flip 预言恰此两枚）。
2. **配方盘面＝clean 族逐字节不变**＝QA G-C3 离线复算（`350d5090…` 读数件在场）：现盘 24 枚（放行笔 S-2 口径吻合）——五枚 clean cond 配方（`6a8442fecee7e778`／`a000e196c34973b0`／`066758caf10b02d1`／`2d6173012748b362`／**`b59ff6693f1b058c`＝H3 族在册拆法·字符串节点 ID 面点名钉**）stale＝False 且 cond 面 closure/carve/sampler/refs **逐字节不变**（byte_identity 全 true）；新笔 `a666ab717e5fac55` 零扰动；两枚脏 sig stale True→derive cond None＝自愈路＝对「本来就必红」的格换路不缩路。
3. **拆能力反臂钉格在场**＝T11 系八枚逐名绿（S-3 逐名口径＝H3 路零回归）＋T12b widget False／T12c ZeroOut 洗涤屏障／T12d unknown TE＝三枚反臂钉「干净格照拆」＝判定形制**只紧不松**（widget 缺位按默认真值位＝命中只扩脏面不扩拆面）；H3／music3／qwen／seedvr2 现 cond 面在位族判定零扰动＝既有拆能力零损失。
4. 产品侧结论：本票从「先红再兜」变「直落两腿」＝ACE 脏格可用面**净增**（每发省一次昂贵 TE 白烧）；在册其余族可用面**零减**（26/28 逐字节＋五 clean 点名钉＋H3 点名钉三重直证）＝「修一条缺口不伤在册可用面」判定在范围面成立。

## 四、追签性质白纸（非偏差·如实登记）

- 账本只读现读：`states.json` 本票 `state=5`；`ledger.jsonl` seq **179**＝3→4 迁移笔已随「架构生成签＋产品范围签＋QA充分性签」签字集走账（`grade_confirm: P1`／`severity_confirmed: true`）＝**节点 3 离开迁移已发生**＝本签＝该签字输入中产品侧一枚的事后实体补齐，非事前闸；追签系主理受命指派非本席擅后；本签判据全部挂已在链实据现读＝追签不降判据标准（沿交付签 §一.7 同判）。
- 定级面零自判：P1 现按 QA 双复核判词生效（用户裁定 D-20261218-GRADING＝链上笔 `75153ca` 现读＝定级归审计席职责不逐件呈拍）＝本签引用在册面值、不构成定级背书；迁移登记本身必经主理 `state-transition.py` 走账＝本席不碰账本。

## 五、席位签白纸

| 席位签 | 迁移位 | 本次状态 | 签据 |
|---|---|---|---|
| **产品范围签** | 节点 3 离开（3→4·追签） | **已签**（无条件·追签性质白纸在册） | §一零产品语义新增（L0 裁在册＋判定件零滚动＋承诺面范围不变）；§二范围零扩张（声明闭集兑现＋diff 恰四文件⊆租约＋REFPRUNE 另票轨＋CONDCACHE draft 另票零混入）；§三可用面零收窄（26/28 逐字节零扰动＋五 clean 配方逐字节不变含 H3 族点名钉＋T11 八枚零回归＋只紧不松反臂钉格） |

**范围签偏差＝零。**效力边界白纸：本签＝范围面产品侧判定输入件；收口登记、`5→6`/`6→完结` 迁移、MANIFEST 版本针随滚、换码上线部署各归主理/架构笔；节点5 收口产品签＝本窗串行签二另笔（`2026-12-18-CONDENSEG-节点5-产品签-v1.md`）。

## 席位申报与哈希链

- 本席写域＝`.collab/product/`（本窗两枚＝本件＋节点5 签；落笔前 `.collab/product/` 现读列举确认两路径均不存在＝新件）；代码域／票面／租约段／账本／他人 drafts／`docs/`／`.archive/` 零触；git 零操作（不 commit、不 push·沿主理受命指令）；push 冻结沿主理。
- 同席多实例＝本窗单实例（fresh）；task #118（节点1 交付签）已闭不重叠；本席不自判缺陷定级、不自判验收格。
- 上游哈希链＝§〇 表九枚现读实算；票面/判定件/交付签/回执/QA 读数件五枚与链上在册值恒等＝链对齐✓。
- 禁检索自救申报＝本窗全部判断挂 §〇 表件现读＋链上读数现跑（`rev-parse`／`merge-base --is-ancestor`／账本 jsonl 只读现读），零外部检索；零受控查证工序步启用。
- claim 登记表零引用重申＝投递前对账槽行义务不适用＝如实申报（沿 REFWIRE／REGCONSUME／CONDENSEG 交付签先例句式）。

（CONDENSEG 产品范围签 v1·完）

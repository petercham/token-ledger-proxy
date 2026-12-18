# TK-DEF-CONDENSEG-20261218-1 · 架构席位签（节点1~3 三枚白纸签·追签性质）· 2026-12-18

- 席位＝架构席新鲜实例（arch-condseg-sign）——开票窗已由另一架构席实例完成（票体＝其产出），
  本窗**不重开票**，只补三枚签＋核票体自洽；同席多实例＝两窗先后不并发（开票窗已闭）。
- 开窗锚＝HEAD `c032236`（现跑 `git rev-parse --short HEAD`＝节点4 独立验收件笔＝总判可进节点5）。
- 追签性质白纸＝节点4 施工（`533151a`〔CONDENSEG〕）与独立验收（`c032236`〔QA-CONDSEG-N4〕）
  已先行落 HEAD 链＝本签属节点1~3 追签（沿 REFWIRE 先例
  `.collab/architect/2026-12-17-REFWIRE-架构席位签-v1.md` 形制）。
- 写域＝仅本件一枚（`.collab/architect/`）；账本/票面/代码域/audits 零触（只读）；git 零操作
  （不 commit 不 push，沿主理指令）。
- claim 登记表引用申报＝本签件零引用 claim 登记表实例件（全部主张挂仓内现码现读＋
  blob/AST 只读现算＋账本租约行只读现读＋探针件路径只读在场核验）＝投递前对账槽行义务
  不适用＝如实申报沿票同判在册（票 §claim 申报句与 REFWIRE/REGCONSUME 先例句式一致）。

## 〇、现读输入面（本席现读·sha256 前16 实算）

| 引用锚 | 票面/台账申报值 | 本窗现读值 | 对读 |
|---|---|---|---|
| 票面件 `.collab/tickets/TK-DEF-CONDENSEG-20261218-1-condseg-bridge-exemption.md` | 搬桶 released＋放行登记 append（票尾主理笔） | `3bb129ac5ce91cda` | 现值登记（放行登记已 append 在岗＝票面正文零改写沿 append-only 律）✓ |
| QA 票前复核件 `.collab/tickets/drafts/QA-PREREVIEW-CONDENSEG-CONDCACHE-20261218.md` | 可放行·面值钉值全部现读复算吻合 | `78fff4711d8e5804` | 在场 ✓ |
| `split_rules.py` 现值 blob | 票 §②-1 起草现钉 `762e5fb63bf554df…` | `git rev-parse HEAD:` = `7adcb7c98affdc6f4942b2f2…` | 起草现钉＝ANCHOR `903b5d3` 旧值 `762e5fb63bf554df207c0c7c3b14a8c227bb917c`（现读 blob 对读吻合）→ 现值＝本票施工滚更（533151a 唯一码面笔）＝与 parity P1 现钉 `7adcb7c98affdc6f4942b2f2677b5f94db710a0d`（tests/selftest_comfy_split_parity.py :75 现读）逐字咬合 ✓ |
| `comfy_gateway.py` blob | 票禁动面/G-C4 起草钉 `97b01b3b…` | `903b5d3:` 与 `HEAD:` 双端现算均 `e33b9e07a536eee5…` | **恒等面成立·钉值滚更有账上出处**＝`97b01b3b` 系起草锚 `b0286e8` 现值，REFWIRE 收口笔 `8cbb6e8`（其 MANIFEST 2.59 节白纸 `97b01b3b→e33b9e07`）先滚＝本票开工窗起锚至 HEAD 零漂移＝G-C4「恒等」按开工窗口径成立（登记见§三-1）✓ |
| 租约台账 `.collab/ledger/leases.jsonl` | engineer 臂已登 hash `8ddc9c05…` | 现读 :61 行恰一笔 CONDENSEG：path_globs 三目（split_rules／`tests/**`／returns-engineer）＋countersign `architect:` 前缀＋hash `8ddc9c0551f5cb05…` | 恒等 ✓（`tests/**` 桶行沿 REGCONSUME 0a30e565 先例＝票面两 tests 件居桶内＝票 §② 四件⊆租约三目） |
| §② 写域四件 vs 施工 diff | 单刀四件 | `git diff --name-only 903b5d3..533151a` 现算＝恰四文件（split_rules／termdom／parity／returns 回执） | ⊆ §② 闭集 ✓ |
| 六函数本体（apply_cond_t／apply_cond_d／cond_replayable／cond_stale／derive／resolve_recipe） | §②-1 本体零改声明 | 本席 AST 现算（903b5d3 vs HEAD）＝`a854dcd3`／`e0254293`／`3aa60d2d`／`12b56133`／`4484bf43`／`3b5f1bd1` 六枚逐名新旧恒等 | 零改直证 ✓（与验收窗 c032236 commit 正文登记六值逐枚交叉吻合） |
| RECIPE_VERSION | 零滚声明 | `45:RECIPE_VERSION = 2` 新旧双端现读恒等 | 零滚 ✓ |
| 直证链路径（§①） | 探针三件＋计量册＋基线件 | `.scratch/h2001-probe.json`／`.scratch/BREGSYNC-1217/facade-history-probe.json`／`.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-baseline.json`（＋随销读数件 after-fix／gc3 两枚）／`.scratch/h1101-probe.json` | 全部现读在场 ✓ |

## 签一 · 架构PRD接收签（节点1）

**状态＝签**（缺陷输入面接收确认）。

判据核对（一句判据挂实据）：
1. **缺陷面值在场**＝票 §① 白纸「cond 外拆桥对 conditioning 可存形态无条件缺失判定」＋
   `COND_BRIDGE` 注入节点号律 `910%d` 与核心可存四闭集真源指认（`nodes_cond.py:133-161`
   只指不复写）＝机制描述与现码 `apply_cond_t` 注入段（现读 docstring＋SaveConditioning
   注入形制）自洽 ✓；
2. **归因链直证在场可回读**＝实例 2001 探针（`227cd55f`／`48440372` 两笔 execution_error
   node_id=9102 ValueError `audio_codes` 面）＋门面 28 枚快照件＋计量册
   `data/comfy-split-leg/facade_task_metering.jsonl`＋反例 6 枚 success 细格（复核注 N-4
   两型干净路径：ZeroOut 洗／widget False）＝四组证据路径本窗现读全部在场 ✓；
3. **归因链闭合无跳环节**＝触发族（ACE1.5 `generate_audio_codes` 真值位→`audio_codes`
   list-of-list[int]＝四闭集全不入）＋脏臂自洽（9102＝positive 臂＝脏源 94 直达、
   negative 经 47 ZeroOut 洗干净）＋对照兜底臂直证（081f1408da76 T 红→两腿 success）
   ＝主因链「T 必红先行」闭合，兜底腿归因如实外置（§④ 不并票）✓；
4. **裁决与闸面**＝修复口径＝用户 L0 已裁（「不可拆的不拆」）＝零候裁面＋零产品新裁声明
   自洽；定级 P1＝建议值候 §18⑩ 决策者确认＝本签只接收不重裁 ✓；
5. **复核注 N-1~N-5 形制**＝主理面值三处差（9101/9102 正反互换／outs=107 未复核出／
   extra_data 字段缺位）全部白纸修正登记不推翻主因链＝输入面诚实度合格 ✓。

## 签二 · 架构交付签（节点2·票体规格闭集自洽）

**状态＝签**（§② 规格作为设计交付物自洽·与租约/deny 面咬合）。

1. **写域单件＋tests 两件＋回执落位**：§② 四件＝split_rules 唯一码面＋termdom／parity
   两 tests＋returns 回执——现读租约三目（`tests/**` 桶行）逐目覆盖且零多余目；施工 diff
   现算恰四文件＝声明面与演出面咬合 ✓；
2. **判定函数规格与现码逐字对位**：具名纯函数 `cond_unsavable_options(g, refs)` 现读 :278
   在岗；常量册① `UNSAVABLE_OPTION_PRODUCERS = {"TextEncodeAceStepAudio1.5":
   ("audio_codes", "generate_audio_codes")}` 现读 :120 逐值吻合；常量册②
   `COND_WASH_BARRIER_CLASSES = frozenset({"ConditioningZeroOut"})` 现读 :126 吻合；
   第四族调用位＝「refs/closure 成形后、return 前」现读 :386-389（D 断供判据之后、
   `return {"sampler":…}` 之前）＝票面规格落位 ✓；
3. **本体零改声明机械可验且已验**：§②-1 六函数零改＋RECIPE_VERSION 零滚——本席 AST
   独立现算六枚本体哈希新旧恒等（见§〇表）＝规格声明非口头声明 ✓；
4. **tests 规格格钉死**：T12a-e 五语义格（六 rec＝T12a 脏两式拆名）现读 :765-813 段逐格
   在场；T11 系八 rec 名清单（放行登记 S-3 钉）沿验收窗逐名点名在册 ✓；parity P1 随滚
   ＋P0 零变（零新文件）规格与现册 :11/:74-75 注释＋钉值吻合 ✓；
5. **禁动面清单与 deny_globs 咬合**：§② 禁动清单（comfy_gateway／registry_face／h3 腿／
   passthrough 闸／申报两件／weights／配方缓存盘／B 快照／真表／实例进程／ComfyUI 核心／
   data／monitor／collector_proxy／keyauth／config／docs）与票内租约段 deny_globs 逐项
   对应（仓外面＝白纸＋G-C4 diff 后检＝声明如实）✓；
6. **状态机与串行闸注自洽**：两核对（REFWIRE 收口笔＋INTK-0115 回执）在场即开工窗开
   ＝搬桶放行笔 903b5d3 commit 正文白纸逐条吻合 ✓。

## 签三 · 架构生成签（节点3·生成放行·裁定一语义承接论证）

**状态＝签**（裁定一 derive 侧第四族落点论证成立＋G-C1~G-C5 全机械可判）。

1. **None 腿三处承接现读在位**＝`cond_split_info` 返回 None→recipe `cond: null` 后——
   ① `run_split` 分派腿 comfy_gateway.py :1716 `if recipe.get("cond"):`（False 即不建
   T 腿＝两腿现状路）；② `apply_cond_t` :610-611 `cond = recipe.get("cond"); if not cond:`
   →None（缺位不猜＝调用方落两腿现状腿＝docstring 白纸）；③ `cond_replayable` :663-664
   `if not recipe.get("cond"): return True`（无 cond 面＝恒真＝两腿现状语义逐字保全）
   ＝三处既有 None 语义自动承接、网关侧零改动声明属实 ✓；
2. **失效腿自洽（裁定一理由2）现码坐实**＝`cond_stale` :405 `cur = cond_split_info(g, s)`
   与 `derive` :452 `cond = cond_split_info(g, s)` **同一函数同一调用形制**＝判定入
   cond_split_info 后，脏旧配方对拍必 stale→derive→同 sig 覆写＝无「cond 在位」回见
   永久抖动面（T12e 防抖钉格在岗）✓；
3. **缓存零手工工序（裁定一理由3）**＝RECIPE_VERSION = 2 双端恒等零滚＋配方缓存盘零手工
   触声明＝自愈沿 TSPLIT seedvr2 先例语义 ✓；
4. **G-C1~G-C5 全机械可判确认**：G-C1＝selftest 整册 exit 0＋T11 八枚逐名＋T12 全绿
   （纯离线）；G-C2＝`.scratch` 快照只读重放对拍表（28 枚＝恰 2 枚翻 None 钉值 sig
   `a04f072f6f3585d3`／`eb9af02421d3d180`＋26 枚逐字节恒等——两枚钉值即 §① error 直证图
   ＝面值自洽）；G-C3＝在册配方离线复算（S-2 现算口径钉 23→24 枚在册＝放行笔落值在岗、
   五 clean＋两脏点名 sig 不漂）；G-C4＝`git rev-parse HEAD:blob` ≡ 值＋
   `git diff --name-only ANCHOR..HEAD` ⊆ §② 四件＋parity 随滚＋点名 selftest 族不新增红
   （全 git/test 命令可判）；G-C5＝引用格只引 1101 原生 history 锚（`.scratch/h1101-probe.json`
   现读在场）零 GPU 零重采＝五格无一需活体＝生成放行无灰度载体（票面具名声明不适用＋
   decision-pack 核对面自洽：无流量切分载体）✓；
5. **边界约束如实**＝白名单保守面（T12d 自钉＝未知类推定干净系有意选择）＋收口话术禁写
   「ACE 三段已通」＋兜底腿归因外置＝残留风险登记完备 ✓。

## 三、白纸注记与如实登记

1. **G-C4 comfy_gateway 钉值滚更登记**＝票面起草钉 `97b01b3b…`（锚 `b0286e8` 现值）→
   REFWIRE 收口笔 `8cbb6e8` 滚至 `e33b9e07…`（该笔 MANIFEST 2.59 节白纸在账）＝本窗现算
   `903b5d3`（开工窗起锚）与 HEAD 双端 blob 恒等 `e33b9e07a536eee5…`＝G-C4「blob 恒等」
   按开工窗口径成立＝验收窗 c032236 以 `e33b9e07` 为钉＝账上有出处、非票体虚值＝登记不阻签
   （沿 REFWIRE 先例 §三-2 同款处理）。
2. **追签时序注记**＝本签落笔时节点4 已完工并通过独立验收（G-C1~G-C5 五格全通过）＝
   三枚签系对已演出工序的节点1~3 白纸追认＝签的判据全部按现码现读独立复算（六函数 AST
   哈希与验收窗登记值逐枚交叉吻合＝两窗互验），非转抄验收结论。
3. **席位纪律申报**＝本窗零检索外部信息（全部主张挂仓内现读＋blob/AST 只读现算）；
   账本/票面/代码域/audits 只读零写；git 零操作（连 commit 记账不做，沿主理指令）。

## 四、回执与哈希链（本席现读实算）

- 票面件 sha256 前16＝`3bb129ac5ce91cda`（现值＝放行登记 append 后）
- QA 票前复核件＝`78fff4711d8e5804`
- `split_rules.py`＝起锚 `762e5fb63bf554df`／现值 `7adcb7c98affdc6f`（＝parity P1 现钉逐字咬合）
- `comfy_gateway.py`＝`e33b9e07a536eee5`（起锚与 HEAD 双端恒等；滚更出处见§三-1）
- 租约 CONDENSEG 笔 hash＝`8ddc9c0551f5cb05…`（leases.jsonl :61 现读在场）
- 六函数 AST 本体哈希（903b5d3 ≡ HEAD）＝`a854dcd3`／`e0254293`／`3aa60d2d`／
  `12b56133`／`4484bf43`／`3b5f1bd1`
- 三枚签状态＝**签／签／签**（节点1 接收签·节点2 交付签·节点3 生成签）

（TK-DEF-CONDENSEG-20261218-1 架构席位签 v1 · 完）

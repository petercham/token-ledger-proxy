# QA 节点4 独立验收 · TK-DEF-CONDENSEG-20261218-1（cond 外拆桥不可存盘 conditioning 形态适用性判定）· 2026-12-18

- 验收席＝qa-condseg-n4（节点4 独立验收窗·fresh 实例·不复用工程席读数＝全部现跑现算）
- 开窗 HEAD＝`533151a`（工程载荷笔＝当 HEAD）＝ANCHOR（开工锚）`903b5d3` 区间唯一笔
- 票面态＝released（放行登记 S-1/S-2/S-3 钉值在场＝本窗逐条消费）
- 租约＝leases.jsonl 2026-12-18T04:29:19Z engineer 臂三目在位（hash `8ddc9c05…`）
- 红线遵守＝零改码零改票面零动租约账本；写域＝本件＋`.scratch/QA-CONDSEG-N4/`（读数件）；不 commit 不 push（随主理收口笔入链）
- 解释器口径（如实登记）＝本窗守卫册与重放脚本用 `C:/Work/ComfyUI-cu130/python/python.exe`（termdom/parity 册需 aiohttp runtime 装载面＝基座无 aiohttp＝与工程席申报口径同一事实必然＝独立面＝读数全部本席现跑现算＝不复用任何工程读数）

## 〇、真源件哈希与基线咬合（本席现读实算）

- 票面件 sha256＝`3bb129ac5ce91cda…`（放行登记 append 后现值）
- 回执件 sha256＝`d5fd5cf81e005017…`
- 门面 28 枚快照 `facade-history-probe.json` sha256＝`e3083a2095e795c2…`
- 起草轮基线 `cond-face-baseline.json` sha256＝`5384090d2994c2a2…`（28 条·pid/sig/cond_now/flip_to_none 形制）
- 开工基线咬合＝`git show 903b5d3:…split_rules.py` 现读 blob＝`762e5fb6…`＝票 §②-1 现钉恒等；载荷后现值＝`git rev-parse HEAD:gateway/plugins/comfy_split/split_rules.py`＝`7adcb7c98affdc6f4942b2f2677b5f94db710a0d`＝与 parity P1 滚后新钉逐字恒等＝钉码咬合
- `comfy_gateway.py` blob（HEAD）＝`e33b9e07a536eee520efb3d625c1f1103026b610`＝REFWIRE 收口在册值＝本票零触直证（票 §状态机注「若见 blob 漂移＝非本票笔」＝无漂移）

## 一、G-C1 判定函数夹具格＝**通过**

- `tests/selftest_termdom_rename.py` 本席现跑整册＝**73 passed, 0 failed（exit 0）**＝工程申报 73/0 复算吻合＝既有 67 枚零回改＋T12 系 6 rec 在场绿；
- **T11 系八枚逐名在场读数绿**（放行笔 S-3 逐名口径）＝T11a／T11b／T11b2／T11b3／T11c／T11d／T11e／T11f 全 PASS（＝H3 路零回归）；
- **T12 系新臂逐枚绿**＝T12a widget-True／T12a widget-absent（两式＝脏格 cond None→derive cond None→apply_cond_t None→replayable 恒真）／T12b widget False（cond 面在位＝拆能力零损失）／T12c wash barrier（ZeroOut 屏障＝cond 面在位）／T12d unknown TE（白名单保守面自钉）／T12e cond_stale 对拍自洽（脏旧配方 stale True＝自愈；clean fresh stale False＝防抖动钉）＝票 §②-2 语义格钉死逐条对位。

## 二、G-C2 在册快照离线重放格＝**通过**

本席独立重放脚本＝`.scratch/QA-CONDSEG-N4/gc2_replay.py`（读数件 `.scratch/QA-CONDSEG-N4/gc2-replay-out.json` sha256＝`62ab50a59079ad63…`）＝**新旧两码面同窗对拍**＝`split_rules_pre.py`（903b5d3 旧面直提）与在岗新面各自 `structure_signature`＋`derive` 只读跑（零调 store/lookup/recipes_dir＝零写盘）：

- 28 枚快照＝cond 面修复前 **7** 枚 → 修复后 **5** 枚＝**恰 2 枚翻 None**＝sig `a04f072f6f3585d3`／`eb9af02421d3d180`＝票面钉值逐字吻合（flip_sigs_match_pin＝true）；
- 其余 **26 枚零新增红零扰动**＝非翻枚 cond 面（sampler/refs/closure/carve）JSON 规范化序列化逐字节恒等（non_flip_byte_identity_all＝true）＋derive 其余配方面（除 cond 外全键）恒等（recipe_other_identity_all＝true）＋签名 28 枚前后稳定（sig_stable_all＝true）；
- 与起草轮基线对拍＝28 枚全枚 pid 命中＋sig 恒等＋cond_now（修复前面值）恒等＋flip_to_none 预测恒等（四字段全 true＝flip 预测恰此两枚＝基线预言与修复演出咬合）。

## 三、G-C3 缓存配方自愈格（离线复算·零写盘）＝**通过**

本席独立复算脚本＝`.scratch/QA-CONDSEG-N4/gc3_recipes.py`（读数件 `.scratch/QA-CONDSEG-N4/gc3-recipe-recompute-out.json` sha256＝`350d509029dafa88…`）＝图源载体面本席自主扫描（门面快照／h1101／h2001／APIDOC get_history＋job_history／EXT-A hfull／SFXTEST* graph／PROVISION templates／RoundAbout workflows* 真源只读），按 `structure_signature` 反查配对，不指向工程席读数件：

- 现盘枚数现算＝**24 枚**（放行登记 S-2 口径＝开工窗现算＝起草轮 23→现盘 24 吻合＝新笔 `a666ab717e5fac55` 在场）；
- 两枚脏 sig（点名钉 `a04f072f6f3585d3`／`eb9af02421d3d180`）＝`cond_stale(原图,旧配方)`＝**True**（新判定下）→ derive 新产出 cond＝**None**（两格均真）＝缓存自愈路自洽；
- 五枚 clean 点名钉（`6a8442fecee7e778`／`a000e196c34973b0`／`066758caf10b02d1`／`2d6173012748b362`／**`b59ff6693f1b058c`＝H3 族在册拆法·字符串节点 ID 面点名钉**）＝stale＝**False** 且 cond 面 closure/carve/sampler/refs 逐字节不变（byte_identity 全 true）；
- 新笔 `a666ab717e5fac55`＝cond 面在位＋stale False＋cond 面逐字节不变＝零扰动；
- 四枚 sig（`2981121420ed019f`／`9cf0ac9fec41df1a`／`ccb1838fd254c114`／`d45431b5d3523844`）＝原图不在在场载体面＝离线复算不可达＝如实登记（四枚均 cond_in_recipe=False＝无 cond 面＝与判定面无涉＝不阻本格；与工程回执同判＝两席独立扫描同一不可达集＝载体面事实非读数复用）；
- 零写盘自证＝复算前后配方盘 mtime 最新笔 ≤ 2026-12-17T17:18:25（本窗零触）＋`git status` 工作面除本件/.scratch 外零变化。

## 四、G-C4 零触碰与随滚格＝**通过**

- `git rev-parse HEAD:gateway/plugins/comfy_split/comfy_gateway.py` ≡ **`e33b9e07a536eee520efb3d625c1f1103026b610`**（REFWIRE 在册值＝本票零触直证；票 §② 起草轮旧值 `97b01b3b…` 已被 REFWIRE 收口滚过＝非本票漂移＝回执「开工后现读 e33b9e07＝在册值」对位）；
- `git diff --name-only 903b5d3..HEAD`＝恰 **4 文件**＝`split_rules.py`／`selftest_termdom_rename.py`／`selftest_comfy_split_parity.py`／回执件 ⊆ 租约三目（split_rules.py＋tests/**＋returns-engineer）＝票 §② 四件面吻合；
- parity 册本席现跑＝**55 passed 0 failed（exit 0）**＝P1 `split_rules.py` 钉 `7adcb7c9…` 现值现算咬合（＝HEAD blob 恒等·见〇节）＋P0 目录闭集格在场绿（STAGE=4 恰 16 枚计数不变＝零新文件）＋册头 rev-CONDENSEG 注释一行在场（diff 面直证＝判定结构零变＝非加格非弱化）；
- 现册点名 selftest 族本席现跑（不新增红）＝proxy **94/94**·registry_consume **46/0**·consume_legs **17/17**·switchctrl **23/0**·termdom **73/0**·parity **55/0**·watch_guard_contract **22/0**＝七册全绿。

## 五、G-C5 两腿路可表达引用格＝**通过**（引用不重采）

- ACE 族两腿 A 腿 success 锚在册＝`.scratch/h1101-probe.json`（1101 原生 history·15 枚）现读＝`4e46f340-a7fe-…`（status success/completed＝TextEncodeAceStepAudio1.5＋ConditioningZeroOut＋**SaveLatent** 在场）＋`1ef335d6-d5c6-…`（success/completed＝ACE1.5＋ZeroOut＝音频路 A 腿＝出图节点面值＝SaveAudioMP3）＝票面括注「SaveLatent success」字面恰配 4e46f340 型＝1ef335d6 为同族音频 A 腿 success（细差如实登记见观察节）；
- 本验收窗零 GPU 零活体零 key 零重启零 /free＝红线宣守。

## 六、边界审计（写面⊆租约＋deny 零触＋零改面 AST 自证）

- diff 恰四文件⊆租约三目（见 G-C4）；
- deny_globs 零命中＝`comfy_gateway.py`（blob 恒等直证）／`registry_face.py`／`plugin_declaration.*`／`gateway_weights.yaml`／`data/**`（配方盘 mtime 零触＋git status 零变化）／`monitor/**`／`collector_proxy.py`／`keyauth.py`／`config.json`／`docs/**`＝diff 四目不含任何 deny 路径＝全零触；
- **六函数本体零改＝AST 独立自证**＝`git show 903b5d3` 旧面 vs 工作树新面各自 `ast.get_source_segment` 提取函数体 sha256 前16 对拍＝`apply_cond_t a854dcd3…`／`apply_cond_d e0254293…`／`cond_replayable 3aa60d2d…`／`cond_stale 12b56133…`／`derive 4484bf43…`／`resolve_recipe 3b5f1bd1…` **六枚前后恒等**；
- `RECIPE_VERSION` 零滚＝新旧面均 `RECIPE_VERSION = 2`（AST 提取恒等）；
- diff hunk 面自证＝split_rules 三处 hunk＝两常量册插入＋新函数 `cond_unsavable_options` 插入＋`cond_split_info` docstring/判据段第四族调用（refs/closure 成形后、return 前＝票裁定一规格钉判定序吻合＝三族先判逐字零扰动）＝无第四处＝与回执「零改面自证」吻合。

## 七、形制缺陷登记（一枚·候处置·不判红）

- 工程 commit `533151a` 正文**首尾各多一枚 `@` 字符**（here-string 未展开残留＝`git show` 现读 body 首行＝`@`、末行＝`@`）；
- 定性＝形制缺陷非语义缺陷＝〔CONDENSEG〕前缀＋`Refs: TK-DEF-CONDENSEG-20261218-1`＋`Refs: …回执-v1.md` trailer 均在位＝语义完整＝**不判红**；
- 处置＝登记入本验收件随账＝是否勘正（amend 或收口笔注记）归主理裁。

## 八、观察登记（不阻验收）

- O-1（G-C5 细差）：票面括注「`4e46f340`/`1ef335d6`＝ACE1.5＋ZeroOut＋SaveLatent success」——`4e46f340` 逐字吻合（SaveLatent 在场）；`1ef335d6` 出图节点＝`SaveAudioMP3`（音频生成路 A 腿）＝两枚 success＋ACE1.5＋ZeroOut 状态面成立＝括注的「SaveLatent」形制只配图路枚＝按在场读数登记（沿票复核注 N-2/N-3「在场读数登记」先例句式）；
- O-2（仓面既有杂物·非本窗非本票）：`git status` 见未跟踪 `gateway/plugins/.work/`（内一枚 `b88ebb109b342a39.json`＝与在册配方盘同名件字节恒等＝sha256 现算互证）＝目录 mtime 系 2026-12-15/12-17＝早于本窗＝与本票零关＝如实呈候主理归置（本席零触）；
- O-3（收口话术纪律沿票 §④）：本票只承诺「ACE1.5 脏格直落两腿」＝收口禁写「ACE 三段已通」＝producer 闭集＝白名单最小刀＝上游新增不可存盘选项节点同型红再现候观另票（T12d 自钉）。

## 总判

**G-C1／G-C2／G-C3／G-C4／G-C5 五格全通过＋边界审计通过＝总判＝可进节点5。**

- 缺陷本体销账＝cond 桥第四族判定在码＝ACE1.5 脏格（audio_codes 型）cond 面不落→两腿现状路＝用户 L0 裁语义承接沿册＝在册快照恰两枚脏图翻 None＋五 clean 零扰动＋H3 点名钉不变＝修复面精确收敛无过拆；
- 缓存自愈演出＝两脏 stale True→derive None 替换路自洽＋RECIPE_VERSION 零滚零清盘＝裁定一失效腿自洽直证；
- 形制缺陷一枚（commit 正文 `@` 残留）登记随账不判红。

## 哈希链（席位侧现读输入/输出面 sha256·本席实算）

- 票面件＝`3bb129ac5ce91cda…`／回执件＝`d5fd5cf81e005017…`
- 门面快照＝`e3083a2095e795c2…`／起草轮基线＝`5384090d2994c2a2…`／h1101 探针＝`04d20361d321debd…`
- 本席读数件＝`gc2-replay-out.json` `62ab50a59079ad63…`／`gc3-recipe-recompute-out.json` `350d509029dafa88…`（脚本＝`gc2_replay.py`／`gc3_recipes.py`／`split_rules_pre.py` 同落 `.scratch/QA-CONDSEG-N4/`）
- 被验码面现值＝`split_rules.py` 文件体 sha256＝`6bef3bdca391c169…`（git blob `7adcb7c9…`）／`comfy_gateway.py` 文件体 sha256＝`d7688824216fc3b4…`（git blob `e33b9e07…`）
- 锚＝开窗 HEAD `533151a`／开工锚 `903b5d3`／租约笔 hash `8ddc9c05…`

## 席位申报

- 写域＝`.collab/audits/`（本件）＋`.scratch/QA-CONDSEG-N4/`（读数件）；代码域／票面／租约账本／`docs/`／`.archive/` 零触；不 commit 不 push（随主理收口笔入链）；
- 验收窗零 GPU 零活体零 key 零重启零写盘（配方缓存盘 mtime＋git status 双自证）；
- 状态变更零手改账本＝验收/签字状态迁移登记归主理 state-transition 走账；
- 判词效力边界＝节点4 独立验收结论输入件＝节点5 release-qa 签／集成验收／节点6 full-rollout 单签归后续独立窗签字席＝本席不自写自判；机械锁绿未当验收绿＝本件结论输入含 28 枚快照新旧同窗重放＋24 枚配方盘离线复算＋AST 本体对拍三型工件（全离线只读＝活体格按票 G-C5 白纸引用不重采）；
- claim 登记表引用申报＝本件零引用 claim 登记表实例件（主张出处＝仓内现码现算＋在场探针件只读复算＋本席读数件）＝投递前对账槽行义务不适用＝如实申报沿前票同判在册（REFWIRE/REGCONSUME/CONDENSEG 回执先例句式）。

（QA 节点4 独立验收 · TK-DEF-CONDENSEG-20261218-1 · 完）

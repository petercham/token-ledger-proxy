# TK-DEF-CONDENSEG-20261218-1 施工回执 v1（回流四型＝完成）

- 席位＝工程席（eng-condseg·当票 fresh 实例·一票一新鲜实例零复用）
- 票＝`TK-DEF-CONDENSEG-20261218-1`（缺陷修复票·单刀·released）
- 开工锚＝HEAD `903b5d3`（开工轮实跑 `git rev-parse --short HEAD`）
- 开工基线自证＝被验两码现算 blob `split_rules.py 762e5fb6…`／`comfy_gateway.py
  97b01b3b…`＝票 §②/§禁动面值逐字恒等＝零触码在场起笔；开工后 comfy_gateway.py
  blob 现读 `e33b9e07…`＝REFWIRE 收口在册值＝本票零触（非漂移）
- 租约面＝leases.jsonl 现读末笔 2026-12-18T04:29:19Z engineer 臂三目在位
  （hash `8ddc9c05…`＝split_rules.py／tests/**／returns-engineer）
- 串行闸两核对＝①REFWIRE 收口笔 `8cbb6e8` 落 HEAD（开工轮 git log 直证）
  ②INTK-0115 回执 `980d71b` 在场＝票 §状态机注两核对均满足＝开工窗开
- MANIFEST 版本针随滚＝**本席零触**（主理裁定 2026-12-18 转达＝归主理收口笔＝
  沿 REFWIRE 2.59 节先例＝票 §④ 该句按此解释）
- claim 登记表引用申报＝本回执零引用 claim 登记表实例件（全部主张挂仓内现码
  现读＋守卫册现跑读数＋在场探针件只读复算）＝投递前对账槽行义务不适用＝
  如实申报沿前票同判在册（REFWIRE/REGCONSUME 先例句式）

## 一、改动清单（票 §② 声明闭集逐项落·三码面件）

1. `gateway/plugins/comfy_split/split_rules.py`（唯一码面）
   - 常量册①`UNSAVABLE_OPTION_PRODUCERS = {"TextEncodeAceStepAudio1.5":
     ("audio_codes", "generate_audio_codes")}`（类名 →（不可存选项名，widget
     闸门键）＝白名单最小刀＝表外类推定干净＝票 §④ 残留风险在册）；
   - 常量册②`COND_WASH_BARRIER_CLASSES = frozenset({"ConditioningZeroOut"})`
     ＝核心 nodes.py zero_out 清选项语义镜像（复刻非回填）；
   - 具名纯函数 `cond_unsavable_options(g, refs)`（裁定一钉名钉形制）＝各 ref
     源自身＋沿入边上溯祖先（每 ref 独立）扫 producer 闭集：命中 producer 类
     且闸门 widget 真值位＝True；widget **缺位按上游 INPUT 默认真值位处理**
     （nodes_ace.py default=True）＝缺位＝命中＝只紧不松；widget 被连线（面值
     不可读）＝只紧不松＝命中；扫描遇 COND_WASH_BARRIER_CLASSES 截断不再上溯
     （该臂干净）＝在册干净两型（洗／widget False）同认；零 mutation、只读类名
     与闸门 widget 面值（边界约束①不破）；
   - `cond_split_info` 判据段追加**第四族**调用＝居 refs/closure 成形后、
     return 前（票面规格钉＝判定序面值入册）＝命中＝返回 None；docstring 判据
     段随登④族语义（＝两腿现状路＝用户 L0 裁「不可拆的就不拆，跟着主生成段」）；
   - **零改面自证**＝`apply_cond_t`／`apply_cond_d`／`cond_replayable`／
     `cond_stale`／`derive`／`resolve_recipe` 本体零改（git diff hunk 仅三处：
     常量册＋新函数＋cond_split_info 内判据段与 docstring）；RECIPE_VERSION
     **零滚**（＝缓存失效腿演出自愈＝零版本换代零清盘）。
2. `tests/selftest_termdom_rename.py`
   - 新臂 `t12_condseg_unsavable()`＝T12a（两式＝widget True／widget 缺位）
     T12b T12c T12d T12e 共 6 rec 只增不减；语义格按票 §②-2 钉死：脏格 cond
     None→derive cond None→apply_cond_t None→cond_replayable 恒真；widget False
     ＝cond 面在位（拆能力零损失）；ZeroOut 屏障＝cond 面在位；unknown TE＝
     cond 面在位（白名单保守面自钉）；cond_stale 对拍自洽（脏旧配方 stale True
     ＝自愈替换；clean 新配方 stale False＝防永久抖动钉）；
   - T11 系八枚（T11a／T11b／T11b2／T11b3／T11c／T11d／T11e／T11f＝放行笔 S-3
     逐名清单）零回改＝完工轮逐名在场读数绿。
3. `tests/selftest_comfy_split_parity.py`
   - P1 载荷钉 `split_rules.py` 滚更＝现值现算（开工基线 `762e5fb6…`＝票面现钉
     恒等 → 载荷后 `7adcb7c98affdc6f4942b2f2677b5f94db710a0d`＝git hash-object
     与册内算法两路恒等直证）；P0 目录闭集零变（零新文件）；册头随登注释一行
     （rev-CONDENSEG＝P1 单钉滚更＝判定结构零变＝非加格非弱化）。

## 二、验收格自评（QA 独立跑为准·本席只出读数）

- **G-C1**：`selftest_termdom_rename.py` 整册 **73 passed, 0 failed**（exit 0）
  ＝既有 67 枚零回改＋T12 系 6 rec 全绿；T11 系八枚逐名绿（S-3 逐名口径）。
  解释器＝`C:/Work/ComfyUI-cu130/python/python.exe`（aiohttp 3.13.3 在岗＝
  邻面同口径；基座 miniconda 无 aiohttp＝本册需 runtime 装载面＝如实登记口径）。
- **G-C2**：`.scratch/BREGSYNC-1217/facade-history-probe.json` 28 枚原图 prompt
  面（`entry["prompt"][2]`）只读重放（derive/cond_split_info 纯函数面·零落盘
  缓存）＝读数件 `.scratch/TK-DEF-CONDENSEG-20261218-1/cond-face-after-fix.json`
  现算读数：cond 面在位 **5 枚**（修复前 7 枚）＝恰 **2 枚翻 None**＝sig
  `a04f072f6f3585d3`（463c20389dd4）／`eb9af02421d3d180`（081f1408da76）＝票面
  钉值逐字吻合；其余 **26 枚零新增红零扰动**（非翻枚 cond 读数 closure/carve
  对在册配方逐字节一致＝mismatch 清单为空）；28 枚全枚与起草轮基线
  `cond-face-baseline.json` 一致（all_consistent_with_baseline＝true＝flip 预测
  恰此两枚）。
- **G-C3**：在册配方盘 `data/comfy-split-leg/split_recipes/` 现盘 **24 枚**
  （放行笔 S-2 口径＝开工窗现算）离线复算（零写盘）＝读数件
  `.scratch/TK-DEF-CONDENSEG-20261218-1/gc3-recipe-selfheal-out.json`：两枚脏
  sig `cond_stale(原图,旧配方)`＝**True**、derive 新产出 cond＝**None**
  （a04f072f6f3585d3／eb9af02421d3d180）；五枚 clean cond 配方
  （6a8442fecee7e778／a000e196c34973b0／066758caf10b02d1／2d6173012748b362／
  **b59ff6693f1b058c**＝H3 族在册拆法·字符串节点 ID 面）stale＝**False** 且
  cond 面 closure/carve **逐字节不变**（byte_identity 全 true）；新笔
  a666ab717e5fac55（观测演出正常派生）stale False＝零扰动。原图载体面＝28 枚
  门面快照＋`.scratch/SFXTEST*/`＋RoundAbout `workflows*/`（只读真源·零写）。
- **G-C4**：`git rev-parse HEAD:gateway/plugins/comfy_split/comfy_gateway.py`
  ≡ `e33b9e07…`（＝REFWIRE 收口在册值＝本票该件零写）；本票 diff（ANCHOR
  903b5d3..本笔）⊆ §② 三码面件＋本回执（＝票 §② 四件面·MANIFEST 按主理裁定
  出本席写域）；现册点名 selftest 族完工轮全绿零新增红＝proxy **94/94**·
  registry_consume **46/0**·consume_legs **17/17**·switchctrl **23/0**·
  termdom **73/0**·parity **55/0**·watch_guard_contract **22/0**；
  deny_globs 零命中（registry_face.py／plugin_declaration.*／gateway_weights.yaml／
  data/**／monitor/**／collector_proxy.py／keyauth.py／config.json／docs/**
  全零触＝git status 直证工作面仅三 M＋本回执＋.scratch 读数件未入链）。
- **G-C5**：两腿路可表达＝引用不重采＝ACE 族两腿 A 腿 success 锚在册＝实例
  1101 原生 history `4e46f340`／`1ef335d6`（ACE1.5＋ZeroOut＋SaveLatent
  success）；本票验收零 GPU 活体格、零 key、零重启、零 /free、零申报改动。

## 三、边界与如实登记

- 收口话术纪律沿票 §④：本票只承诺「ACE1.5 脏格直落两腿」＝**不承诺** ACE1.5
  族三段拆可用＝禁写「ACE 三段已通」。
- producer 闭集＝白名单最小刀＝上游新增不可存盘选项节点＝同型红再现候观另票
  （T12d 钉格自证＝未知推定干净系有意选择非疏漏）。
- 463c2038 兜底腿未竟全功归因（close 行 legs=[]）不入本票必判格＝主因链（T
  必红先行）已闭＝欲追兜底腿归因另开不并本票。
- 配方缓存盘零手工触（`data/comfy-split-leg/split_recipes/**` 零写＝脏配方替换
  ＝码路失效腿演出非本席工序）；B 快照图／models.local.yaml／真表零触；实例
  进程零触（未重启任何宿主）。
- 换码上线＝四段部署流程沿册＝部署动作独立票闸＝本席未换码未重启；push 冻结
  沿主理（本席未 push）。
- 提交前缀〔CONDENSEG〕＋`Refs: TK-DEF-CONDENSEG-20261218-1` trailer；MANIFEST
  版本针归主理收口笔（主理裁定在册）。

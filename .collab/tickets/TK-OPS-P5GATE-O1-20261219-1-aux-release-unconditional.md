# TK-OPS-P5GATE-O1-20261219-1 — aux 卸记无条件化（`_aux_gate_release` 开关守卫摘除＝热翻窗挂记滞留销案）（候选票·维护票·微档·draft）

## 票头（登记区）

- 票 ID：`TK-OPS-P5GATE-O1-20261219-1`（票号＝候名 `P5GATE-O1` 承值转正沿号段）
- 票名：aux 卸记无条件化——`_aux_gate_release` 首行开关守卫（`if not samecard_switch_face(): return`）摘除＝卸记腿无条件化＝「挂记时 ON→在飞翻 OFF→释放腿跳过→pid 挂记滞留 `_AUX_GATE`」窄窗滞留面销案；挂记侧守卫保留不动
- 票型：**维护票（微档·施工票通道）**——观察面收口补修（销 O-1 登记）＋守卫册随修，零新增功能面、零对外报文面、非缺陷修复本体（O-1＝benign 面登记级＝QA 判词白纸不判红不开缺陷票＝§事实面①直证）；前缀随族＝TK-OPS（P5GATE 系观察销案薄修沿 OPS 非缺陷族判定＝理由随通道判定栏逐条核）
- 缘起（白纸在册·起草席现读复核）：①`.collab/audits/QA-NODE4-TK-FEAT-P5GATE.md` :38 观察项 O-1 白纸＝「`_aux_gate_release` 首行同查开关＝挂记时开关 ON→作业在飞期间翻 OFF→释放腿跳过时该 pid 挂记滞留 `_AUX_GATE`，再翻回 ON 后理论上可产生幻影顺延（至换码重载自清）。触发需作业在飞窗内两次换值＝窗口极窄＋语义保守向＝benign 面；登记供收口注记或后票补『卸记无条件』薄修」；②`.collab/audits/收口登记-TK-FEAT-P5GATE-20261219.md` :28＝「候名入册 `P5GATE-O1`＝开关热翻在飞窗残留挂记（保守向＝只多顺延不误放行）＝卸记无条件化薄修候名（产品节点5签提请＝本笔转正入候办）」；③`.collab/product/2026-12-19-P5GATE-节点5产品签-v1.md` :95＝「O-1 候名 P5GATE-O1 转登＝收口登记配套……本签路由确认该后票候名 P5GATE-O1 归主理入候办＝不构成本票回撤输入」＝本票即该候办的开票承接。
- 开端读数（起草席当轮实跑）：ANCHOR＝`11c7d97`（`git rev-parse --short HEAD`）；`git status --porcelain`＝空＝清洁窗（仓根 `nul` 杂物沿册不入写域）；时点＝`2026-12-19T16:2x+08:00`。现网在场（只读现跑）：8080 门面＝pid 45900；comfy 实例 1101/2001/3001＝pid 60096/46504/61160；8787＝pid 53688＝现网旧码在场（换码窗未开＝§③）。
- 起草席位／修票权席位：架构席（draft 落 `.collab/tickets/drafts/` 沿本仓 drafts 先例＝SETPATH／DITOUTON 票头落位说明案型沿）
- 修订记录：**v1**（初稿；本票放行前零施工）
- countersign 呈报值＝现算 sha256(`TK-OPS-P5GATE-O1-20261219-1`)[:16]＝**328c54bb13a72603**；族体 sha256(`TK-OPS-P5GATE-O1`)[:16]＝**395f82137fc0a9ae**
- 编号五路自查（当轮现跑）＝`.collab/tickets/`＋`.collab/tickets/drafts/`／`.collab/decisions/DECISIONS.md`＋`MANIFEST.md`＋`CHANGELOG.md`＋`docs/`／`git log --all --grep=TK-OPS-P5GATE-O1`／`.collab/ledger/states.json` 键面／`.collab/` 全族含未跟踪＝**票号五路零命中＝票号可用**；候名体 `P5GATE-O1` 命中面＝仅 P5GATE 系三枚（判词 :38／收口 :28／产品签 :95）＝候名在册承值＝非冲突（读数行随票尾注）。
- 投递前对账槽行＝不适用申明：本票面零引用 claim 登记表实例件内主张＝如实申报（沿 CACHEON／SENTCHECK／P5GATE／SETPATH 先例形制）。

## 档位实裁栏（微档三判据现裁）

1. **声明闭集文件数＝3**（`gateway/plugins/comfy_split/comfy_gateway.py` 一枚＋`tests/selftest_p5gate_samecard.py` 扩格＋`tests/selftest_comfy_split_parity.py` P1 滚钉＝不含票本体；工程师回执 `.collab/returns/engineer/` 一枚＝回执目不入波及面沿 P5GATE 票链形制）——≤5 微档阈值命中；
2. **零契约面／零状态机面／非行为扩张面**：载荷＝release 函数体内删两行守卫＝**判定语义零新增**（不新增任何准入判定＝对照 P5GATE 档位栏「派发准入语义新增不入微档」判据＝本票反方向＝摘一枚早退）；`plugin_declaration.json`（447421e4）／`plugin_declaration.py`（58c4029a）零触＝申报附挂节 `samecard_gate` 形状零变＝**零契约面**；`.collab/ledger/`／transition 落账面零触＝**零状态机面**；对外 API／报文／受理链零触；开关 OFF 恒态行为差＝零（§事实面② pop 幂等论证）；
3. **夹具型维护**：新格一枚（P-8a 热翻窗卸记直证＝先验红形制＝改前码必红＝§② 判据 5）＋现格 P 系 24 枚零回改复跑＋parity P1 钉滚＝夹具随修形制。
   入档结论＝**微档**；错判即红条款未触发申明；攒批枚数账＝不适用（单票）。

## 通道判定登记

直修档不适用逐条核：①**无被戳破的失败主张**＝O-1 系 QA 判词白纸「benign 面＝登记级＝不判红不擅开缺陷票」＋产品节点5签「零发布障碍」＝现形制在册、滞留面系窄窗理论面（触需作业在飞窗内两次换值）＝非缺陷现形＝不入直修；②零新增对外功能面；③需守卫册随修（p5gate 扩格＋parity P1 滚钉）；④属观察项销案收口非灰度动作。四枚贴合方向＝**维护票走施工票通道**（准入四判据逐条自证随下）；未达判据转流程变更票重审（架构基线 §17 维护票词条口径）。

**轻量维护准入四判据逐条自证**：
1. 无 API 变更＝`_aux_gate_release(job)` 签名/调用点位（恰四处 :1814/:3180/:3398/:3506）零变、`_AUX_GATE` 数据结构零变、网关报文零触；
2. 无数据迁移＝零状态新持（`_AUX_GATE`＝进程内纯 dict :3800＝无盘上持）；
3. 单域文件集＝comfy_split 插件域一枚码件＋tests 两册＝单域闭合；
4. 可逆回滚＝载荷回退另笔（git revert）＝`comfy_gateway.py` blob 回 `c541d2dac62e3f7064c62b1ec783440eea2edd13`＝P1 钉随滚回＝字节级回承诺态。

（灰度判据读取＝票内声明字段＝§④本体，不现场裁量；decision-pack 装配核对面沿册。）

## 事实面（当轮逐项现读·禁抄旧数·行号级）

**① 观察项链直证**：判词 `QA-NODE4-TK-FEAT-P5GATE.md` :38（O-1 原文＝本票修法指向）＋收口登记 :28（候名入册）＋产品节点5签 :70/:95（零发布障碍＋候名归主理入候办路由确认）＝三件白纸闭合＝本票＝候办兑现。

**② 码面现读（`gateway/plugins/comfy_split/comfy_gateway.py`＝当前哈希 `c541d2dac62e3f7064c62b1ec783440eea2edd13` 本窗 `git hash-object` 现算对等吻合✓）**：
- `_AUX_GATE = {}`（:3800＝pid→aux host name 纯 dict 记号·无锁＝benign race 白纸）；
- `_aux_gate_mark`（:3857-3864）＝首行开关守卫（:3860-3861）＋job/pid 缺位守卫（:3862-3863）＝**挂记侧守卫保留不动**（白纸）；
- `_aux_gate_release`（:3867-3874）＝docstring :3868-3869＋开关守卫 :3870-3871（**本票唯一删面**）＋job/pid 缺位守卫 :3872-3873（**保留**）＋`_AUX_GATE.pop(job.pid, None)` :3874（**幂等＝缺位不猜**）；
- 调用点位恰四枚（:1814/:3180/:3398/:3506＝均 `finally` 释放臂形制＝**零动**）；
- **行为差闭集论证（pop 幂等安全）**：开关 OFF 恒态＝挂记腿零挂（mark 守卫保留）→`_AUX_GATE` 恒空→release 无条件 pop 恒空转＝**OFF 恒态行为差＝零**；ON 恒态＝release 原守卫恒不触发＝删守卫零差＝**ON 恒态行为差＝零**；唯一行为差＝「ON 期挂记→在飞翻 OFF→释放腿」窄窗＝原路跳过释放＝滞留挂记＝**恰为欲修之 O-1 滞留面**＝行为差只出现在目标缺陷面＝无 collateral。

**③ 波及守卫册名册现读（核毕·闭集三枚）**：
- `tests/selftest_comfy_split_parity.py`（当前哈希 2aae3fa2）：P1 钉 :408 `"comfy_gateway.py": ("c541d2da…", "M-E")` ＝本修滚钉面；P0 目录闭集恰 16 枚（:430）＝本票零新文件＝计数不变；P1 其余两钉（plugin_declaration.json/py）零触；
- `tests/selftest_p5gate_samecard.py`（当前哈希 52db71bc＝24 格）：P-1d（:284/:288＝ON 态调 release 断言清空）＝改后同路＝**不翻案**；P-2（:322-328＝OFF/ON 两带录带恒等）＝OFF 带挂记零挂→pop 空转恒等（§事实面②论证）＝**不翻案**；P-4（:378-390＝新码面 grep 启停族）＝本修只删行＋docstring 随修＝**docstring 禁族字面**（taskkill/start_runtime/Popen/subprocess/launch/start_comfyui＝沿 P5GATE 判词 O-2 口径注防口径差）；P-7a/b（:483/:489＝调用点计数恰四对＋先例点位邻域）＝不动调用点＝**不翻案**；
- `tests/selftest_termdom_rename.py`（当前哈希 45379283）：函数体四钉＝`_lane_worker` `7476f9295673…`（:3450）／`_run_h3_three_leg` `4c76700942f3…`（:1418/:2213/:2959/:3460 同笔收敛零二次滚）／`run_generic_tsplit` `d08c73e541db…`（:2223）／`_ab_leg_b` `05f58e6db5e8…`（:2968）——**四枚零滚白纸**：钉对的是四枚宿主函数体＝本修只触独立顶层 `_aux_gate_release` 本体（宿主函数内调用点位字节零动）＝宿主体内字节零变＝**四钉现值直过**（起草轮现算直证：四枚函数体现算哈希==册钉面值逐枚恒等✓）；termdom 册零引用 `_aux_gate_release`/`_aux_gate_mark` 本体钉＝grep 零命中直证；
- `split_rules.py` 2235a0ee 零触（沿 P5GATE 收口 :12 白纸）。

**④ 出厂态与现网在场（现读）**：`plugin_declaration.json` :133-135 `samecard_gate.value=false` 出厂关闸在册（hash-object 现算 447421e4 与收口承值吻合✓）；现网＝45900@8080＋60096@1101＋46504@2001＋61160@3001＋53688@8787 在场（StartTime 面值随 G-5）＝P5GATE 载荷未装载＝O-1 面与本案修面同候换码窗＝现窗零收益承诺（如实）。

**⑤ 改前基线读数（起草轮现跑·两解释器恒等）**：anaconda 3.11.5（`C:/ProgramData/anaconda3/python.exe`）＋comfyui 3.13.11（`C:/Work/ComfyUI-cu130/python/python.exe`）现跑＝p5gate **24/0**、parity **55/0·P0 恰 16**、termdom **225/0**——三册改前全绿＝改前基线在册（P-8a 先验红预期＝该格对改前码必红＝见 §② 判据 5）。

**⑥ 改前段哈希锚（起草轮现算·sha256 函数体沿 termdom `_body` 切片口径）**：`_aux_gate_release`＝`580e78e70f815aecfdcecae450afa25d222c4712d5c3bfd4df3bdd7df39f0406`（改前基线锚）；`_aux_gate_mark`＝`af72457f7f20fef6539f5b8871fae0f0dc7df8f39da47951d7fc307ef2db5639`／`samecard_switch_face`＝`ee214200962f1cdc742fc24eca1916822f91317d0d43127346d1753014bd86d1`／`_samecard_gate_conflict`＝`7c8644b630551713d88e7445070d18a99bef8cf8e1d2ef474a2a9d48b5c727ca`（三枚＝G-4 零改面值）；`_samecard_gate_note`＝`04832597c5764bae3f262d38c009bc6fa8f9b2bae6e17c331fad631f528c6aa6`（邻函数登记备查）。

## ①写域（租约候实例化·三 glob＋回执目）

```
gateway/plugins/comfy_split/comfy_gateway.py
tests/**
.collab/returns/engineer/
```

- 写面闭集（代码+测试）＝**三文件白纸**＝`comfy_gateway.py`＋`tests/selftest_p5gate_samecard.py`＋`tests/selftest_comfy_split_parity.py`；`tests/**` glob 内实际触面＝上述两册（termdom 册禁触＝四钉零滚承诺）；
- 禁动面逐项写死＝`_aux_gate_mark` 全函数（:3857-3864）**字节级零改**；`samecard_switch_face`／`_samecard_gate_conflict`／`_samecard_gate_note` 三函数体零改（G-4 面值哈希）；四枚调用点位（:1814/:3180/:3398/:3506）零改；`plugin_declaration.json`／`plugin_declaration.py`／`split_rules.py` 零入；`workflows/**`／`data/**`／`docs/**`／`config.json` 零入；`.collab/**` 除 `returns/engineer/` 外零入；`.archive/**`／`CHANGELOG.md`／`MANIFEST.md` 零入；链上史件零回改；账本零手写。

## ②施工判据（放行前不施工）

1. **唯一删面**＝`_aux_gate_release` 函数体内 `if not samecard_switch_face():` ＋ `return` 两行（:3870-3871）＝此外码面零增删（无新行、无重排）。
2. **docstring 随修登**＝:3868-3869 两行随修＝须说明三要素＝①卸记无条件化（O-1 销案指向）②开关 OFF 期挂记腿零挂＝pop 恒空转＝行为差仅落「ON 挂记→在飞翻 OFF」窄窗＝恰为欲修滞留面③pop 幂等安全（缺位不猜）；**docstring 禁启停族字面**（P-4 grep 面沿宣＝O-2 口径防再发）。
3. **保留面白纸**＝job/pid 缺位守卫（:3872-3873）保留＝缺位不猜律零衰变；`_aux_gate_mark` 守卫保留不动。
4. **parity 随修**＝`selftest_comfy_split_parity.py` :408 P1 钉 `c541d2da…`→**施工落盘现值现算**滚登（随修口径沿册＝一次改判一钉零二次滚）＋随修注一行（承本票号）；P0 计数恰 16 不变。
5. **p5gate 扩格 P-8a＝热翻窗卸记直证（先验红形制）**＝现册 `p7_static_pins` 之后新函数＋`main()` 挂载＝夹具形制＝`set_switch(True)`→`_aux_gate_mark(job, host)`→断言挂记在册→`set_switch(False)`（热翻＝`_SCG_SWITCH_CACHE` 置 None 腿沿 :124-128 先例）→`_aux_gate_release(job)`→**断言 `cg._AUX_GATE` 清空**（滞留面销案直证）＋附带断言同 job 再 release 幂等零抛（pop 安全面）。**先验红预期白纸＝改前码此格必红**（改前 release 遇 OFF 早退＝挂记滞留＝断言败）＝节点4 复跑应绿；只增不减律＝现 24 格零回改。

### 完工判据（机械面·G 系）

- **G-0 存量册绿（邻面回归·两解释器恒等）**：p5gate 只增不减（24 现格零回改复跑绿）＋parity **55/0·P0 恰 16**＋termdom **225/0**＋switchctrl **23/0** 邻面复跑＝anaconda 3.11.5＋comfyui 3.13.11 读数恒等（命令＝`python -B tests/selftest_<册名>.py`；期望末行 `RESULT: N passed, 0 failed`）；
- **G-1 P-8a 直证格（验收格①）**：`selftest_p5gate_samecard.py` 全绿＝**24→25 格**（`RESULT: 25 passed, 0 failed`×两解释器）＋P-8a 格名可 grep 在场＝热翻窗卸记直证＋先验红随登（回执须带改前复跑 P-8a 红读数一行）；
- **G-2 parity 滚钉恒等（验收格②）**：P1 钉滚值＝`git hash-object gateway/plugins/comfy_split/comfy_gateway.py` 落盘现算值与册钉字面等＋`selftest_comfy_split_parity.py` 全绿（55/0·P0 恰 16）；
- **G-3 termdom 四钉零滚（验收格③）**：`selftest_termdom_rename.py` 全绿（225/0）＝四钉现值直过（`_lane_worker` 7476f929…／`_run_h3` 4c767009…／`tsplit` d08c73e5…／`_ab_leg_b` 05f58e6d…＝册内零滚＝diff 面 termdom 册只可带随修注不可带钉值改）；
- **G-4 diff 面恰一 hunk＋邻函数段哈希零改（验收格④）**：`git diff -U0 -- gateway/plugins/comfy_split/comfy_gateway.py | grep -c '^@@'`＝**恰 1** 且 hunk 行号落 `_aux_gate_release` 函数体邻域（改前 3867-3874 区间±）；＋三枚邻函数体 sha256 恒等面值＝`_aux_gate_mark` `af72457f7f20…5639`／`samecard_switch_face` `ee214200962f…86d1`／`_samecard_gate_conflict` `7c8644b63055…27ca`（§事实面⑥现算值逐字对拍＝核验脚本沿 termdom `_body` 切片口径）；＋`_aux_gate_release` 改后体哈希现算随登（本票不预钉＝回执带值）；＋四枚调用点位计数＝P-7a `marks=4 rels=4` 读数不变（该格绿即含此证）；
- **G-5 禁重启硬门（验收格⑤）**：现网 pid 四值 StartTime 窗首窗尾恒等＝`60096`=2026-12-15 14:06:12／`46504`=2026-12-18 10:56:22／`61160`=2026-12-18 10:56:22／`53688`=2026-12-16 03:37:48（PowerShell `Get-Process -Id 60096,46504,61160,53688 | Select Id,StartTime`）＋端口归属恒等（8080→45900／1101→60096／2001→46504／3001→61160／8787→53688）＝回执零重启动作＝生效随换码窗（§③）。

## ③生效面界定

- 代码载荷生效窗＝**换码窗**（四段部署独立票闸归主理＝本票零触该窗）＝落盘≠现效白纸；
- 换码窗冻结名册在册现值现读＝**八笔在册**（`收口登记-TK-OPS-SETPATH-DEF-20261219.md` :20＝CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE/P5GATE（86b0a04）/SETPATHDEF（6dd1efb））＝本票含码载荷＝**第九笔随注候补入册**（装载＝L2 用户专属另腿沿册＝本票不承诺装载时点）；
- 现网在场＝45900 旧码（StartTime 早于 P5GATE 载荷笔）＝O-1 滞留面本身与本案修面同候换码＝**现窗零收益承诺**（防御收口性质＝消除未来开闸后热翻窗滞留面＝不硬造现窗触发）；
- 出厂态＝`samecard_gate.value=false` 现册（§事实面④）＝本修不推动开闸＝开闸另腿归用户 L2 专属沿 CACHEON/DITOUTON 案型。

## ④灰度／回退判据（票内声明字段·不现场裁量）

- 无开关随码＝本修即「摘守卫」＝无新开关语义（沿 SENTCHECK 补装案型反向＝卸载案型）＝回退＝载荷回退另笔（git revert）＝`comfy_gateway.py` blob 回 `c541d2dac62e3f7064c62b1ec783440eea2edd13`＝P1 钉随滚回＋P-8a 格随回（回退面该格回红＝如实）＝字节级回承诺态；
- 回退不需额外动作＝随下次换码/自然重拉兑现＝不承诺现效时点；灰度手段归主理排程段自决不呈拍沿册。

## ⑤排程与候裁清单（起草席不自拍）

- 排程＝候排（不堵在途链）；入场与否归主理排程段（批次编排类不上楼＝不入候裁）；
- **候裁清单＝无**——修法＝唯一正解已裁（§事实面②行为差闭集论证：删 release 守卫是唯一「OFF 恒态零差＋目标窄窗销案」两全落点；删 mark 守卫＝OFF 期挂记入闸＝扩射程破出厂逐字节现路＝不可采；两守卫都删＝破「挂记侧保守」设计面＝不可采）＝白纸直陈不硬列候裁；
- **主理自决项一枚（起草席给建议＋理由，不呈拍）**：P-8a 格号与夹具落点＝**建议沿现册尾 `p7_static_pins` 后另起 `p8_hotflip_release()` 函数**（现册函数族并列形制＝只增不减＝main() 挂载一行）；若主理欲并入 P-1 族＝G-1 计数格口径随改（24→25 不变）；
- 候处置类登记＝无此类登记＝写无。

## 票尾注（登记义务随票）

- 编号五路自查读数（当轮现跑 2026-12-19T16:2x）＝`ls .collab/tickets/ .collab/tickets/drafts/ | grep -i TK-OPS-P5GATE`＝零命中；`git grep "TK-OPS-P5GATE-O1"`（链面）＝零命中；`git log --all --grep=TK-OPS-P5GATE-O1`＝零命中；`grep -rl "TK-OPS-P5GATE-O1" .collab/`＝零命中；`grep -c "TK-OPS-P5GATE-O1" .collab/ledger/states.json`＝**0**；`MANIFEST.md`/`CHANGELOG.md` 计数＝0/0＝**票号可用**；候名体 `P5GATE-O1` 命中＝P5GATE 系三枚承值件＝非冲突；
- countersign 复算＝`328c54bb13a72603`（含顺位后缀）／`395f82137fc0a9ae`（族体）＝现算值与票头呈报值字面等；
- 基线三册改前读数＋四钉现算恒等＋三枚邻函数段哈希面值＝§事实面⑤⑥＝起草轮现跑在册；
- 预检读数行随尾注（落笔当轮 sentcheck 现跑值随 SendMessage 报主理，见回报件）；
- 租约＝本票 draft 落盘笔零代码写域＝租约申请不适用（架构席 drafts 写域居席位卡写域行沿 OBSFIX／NEEDLE／SETPATH 先例）；施工租约呈形＝§① 三 glob 候主理转正后经 B2 `lease-issuer.py` 实例化（架构席签注唯一生产权沿册）；
- 起草席零 git 写零账本零状态机＝draft 落盘即止；开票笔／转正搬桶／MANIFEST 随滚＝归主理走账另腿；受控查证申报＝本窗外部仓检索＝**零**（全部现读面居本仓＝判词/收口/产品签/码面/守卫册/现网进程只读＝锚点定位级＝无自选取证）；同席多实例核查＝本窗单实例（沿席位守则）；临时工作物＝本窗零产出＝`.scratch/` 零落位。

（维护票·微档 draft v1·完·候票前复核＋候转正搬桶——修法＝release 守卫两行摘除＋docstring 随修＝唯一正解·候裁清单＝无·一枚主理自决项随注·冻结名册第九笔候补入册）

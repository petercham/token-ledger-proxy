# QA 节点6 full-rollout 单签 · TK-OPS-SETPATH-DEF-20261219-1 · 2026-12-19

- 席位＝QA 席 qa-setpath-n4-2（本席＝节点4 验收窗 qa-setpath-n4 同席续单＝沿 SEATLIVE／CACHEON／DITOUTON／REFPARSE 同席跨节点先例出节点6 单签；判词独立性＝本窗全部读数现读现跑现算＝不抄节点4 窗值作本窗读数＝节点4 窗值仅作对拍引用）；不自写自判沿册＝本席未产本票票面／回执
- 开窗锚＝HEAD `3deda6f`（节点4 判词 `2c99369b` 入册笔＝主理走账在册·`git rev-parse --short HEAD` 现读）·被验载荷＝`6dd1efb`（ANCHOR＝开票笔 `51f685c`）·`git status --porcelain`＝`?? nul`（仓根杂物＝清洁窗候办沿册＝非本票载荷零触）tracked 零脏；`git diff 6dd1efb..HEAD --name-only`＝仅 `gateway/`／`tests/` 外一枚（节点4 判词入册）＝**载荷代码面零笔零漂移直证**（`git diff 6dd1efb..HEAD --stat -- gateway/ tests/`＝空输出现跑）
- 声明判据＝票 §④ 灰度／回退判据真源＝**无开关随码**（防御补全＝无开关语义＝沿 SENTCHECK 补装案型）＋回退＝载荷回退另笔（git revert）＝`registry_face` blob 回 `af8931ba2fcf43841ddd6537bcd81bc4e1509578`＝P1 钉随滚回＝字节级回承诺态＋回退不需额外动作＝随下次换码/自然重拉兑现＝不承诺现效时点——full-rollout 语义＝**落盘即全量（码面三枚恒等）**＋生效候换码窗（第八笔随注）＋收益白纸现窗零承诺＝装载腿真读复验归换码窗不预支
- 账本现读＝states.json `TK-OPS-SETPATH-DEF-20261219-1 → {state:6, ticket_type:"维护"}`＋ledger 尾三笔 seq 300（`3→4` 微档直通 hash `2ee1d10b…`）／seq 301（`4→5` 工程师交付签＋QA审计签·回流型「完成」hash `6f7e2287…`）／seq 302（`5→6` 微档直通 hash `38104923…`）＝**QA 只此一枚签**（节点6 full-rollout 按声明判据单签）；租约现读＝leases.jsonl :74（engineer 席 glob 面·countersign `architect:f951ef02`·hash `a7606606…`）在册
- 红线遵守＝零重启任何进程（8080＋comfy 三腿＋8787 pid 五值 StartTime 本窗现读恒等见核面②）·零 GPU 零活体开火·零实例／看护／网关触面·账本零触零手改·票面零触·代码域零触·守卫三册本体零触；`.scratch/QA-SETPATHDEF-N6/` 本窗零夹具落仓＝快跑直 stdout（沿用票链「快跑直 stdout 零夹具」口径）
- claim 登记表引用申报＝本票链无 claim 登记表实例件（票面 :14 不适用申明沿 CACHEON／SENTCHECK／P5GATE 先例）＝本判词引用＝票内自证读数面非 claim 表主张＝投递前对账槽行义务不适用＝随件如实登记不静默投递
- 白纸申明＝本票票型＝**维护（微档）**＝零定级格白纸（states.json `ticket_type:"维护"` 现读）；设计验收账节触发面＝本票零设计类交付物＝不触发（具名闭集沿册）
- 解释器口径＝基座 anaconda `C:/ProgramData/anaconda3/python.exe`（3.11.5）＝**本窗现跑现算＝不采信任何回执读数**；两解释器恒等＝节点4 窗本席现跑值引用对拍（anaconda＋cu130 3.13.11 四册恒等沿册）；本窗快跑一枚＝派工令口径

---

## 总结论 · full-rollout（QA按声明判据单签）＝ **签（无保留签·生效面如实界定）**

**签字声明：TK-OPS-SETPATH-DEF-20261219-1（build_graph 消费侧具名归因腿＝`set_path` 返回值从忽略改读＋`(path,key)` stamp print-once 具名归因一行·`set_path`/`get_path` 本体字节级零改＝parity 补全·微档）按票 §④ 声明判据出 full-rollout 单签——①灰度／回退＝本票无开关随码（票 §④ 口径现读）＝回退＝`git revert` 载荷回退另笔：本窗现算 `git rev-parse 51f685c:gateway/plugins/comfy_split/registry_face.py`＝**`af8931ba2fcf43841ddd6537bcd81bc4e1509578`**＝与票 §④ 承诺目标**逐字恒等**＝回退目标可取可算直证＋P1 钉随滚回路径在案（`git show 51f685c:tests/selftest_comfy_split_parity.py` :420 现读＝开票时点钉面值恰 `af8931ba…`＝回退后 P1 绿＝滚回路径自洽）；②生效面三态分明＝落盘全量＝三枚 blob 三路恒等（链上 `6dd1efb` 树＝HEAD 树＝工作树 `git hash-object` 现算：`9ec63256…`／`d58ce17e…`／`2aae3fa2…` 逐值等）／生效候换码窗＝**第八笔随注在册**（冻结名册现读核对＝REFPARSE 收口 :33 六笔 CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON/REFPARSE＋P5GATE 收口 :20 承值七笔含 P5GATE 载荷 `86b0a04`＋本票载荷 `6dd1efb`＝第八笔候补入册归主理收口承值）／收益面白纸＝现窗零收益承诺沿宣＋归因行现网零出现直证（`logs/*.log` 全族 grep「model binding failed to」零命中＋pid 45900 StartTime `12/18 20:38:19` 早于载荷笔 `6dd1efb` `12/19 15:39:51`＝旧码未装载＝预期态非缺陷）；③守卫面零衰变＝本窗快跑（anaconda 一枚）termdom **225/0**＋parity **55/0**（P0 恰 16 `missing=- extra=-`＋P1 新钉 `registry_face.py 9ec63256` 绿）＋registry_consume **52/0**＋switchctrl **23/0**＋`git diff 6dd1efb..HEAD` 代码面（gateway/＋tests/）**零笔**＝读数对拍有效；④话术红线＋观察随登＝「结果缓存」票面 0／回执 0 命中复核（节点4 判词一枚＝红线定义句自指沿册非违例）＋随登三枚（第八笔随注归收口承值／换码装载腿真读复验归该窗不预支／pid 五值窗内恒等现读）。**保留项清单＝空。**

## 核面① 灰度／回退＝无开关随码＋回退可取可算 ＝ **在场**

- **回退目标现算直证**＝票 §④「回退＝载荷回退另笔（git revert）＝`registry_face` blob 回 `af8931ba…`＝P1 钉随滚回＝字节级回承诺态」＝本窗 `git rev-parse 51f685c:gateway/plugins/comfy_split/registry_face.py`＝`af8931ba2fcf43841ddd6537bcd81bc4e1509578`＝承诺目标链上**可取**（git 对象实存）＋**可算**（现取现比对恒等）＝构造性直证（本票载荷非换值型＝回退载体＝revert 另笔沿票面白纸）；
- **P1 钉随滚回路径在案**＝开票时点（`51f685c`）parity :420 钉面值＝`af8931ba…` 现读＝revert 后工作树 blob 回该值＝P1 该枚随滚回自洽；现窗 HEAD 态 P1 新钉 `9ec63256` 绿（本窗现跑）＝前进态钉在岗；
- **无开关随码**＝归因腿＝观察面补全＝零开关语义（票 §④ 白纸沿 SENTCHECK 补装案型）＝零灰度载体＝全量语义落盘即定；
- 回退不需额外动作＝随下次换码/自然重拉兑现＝不承诺现效时点（票 §④ 沿宣＝本窗如实随登）。

## 核面② 生效面三态分明（落盘全量／生效候换码第八笔／收益白纸） ＝ **在场**

- **落盘全量＝三枚 blob 恒等（本窗三路现算）**＝`git ls-tree 6dd1efb`（载荷笔树）＝`git ls-tree HEAD`（链上现态）＝`git hash-object`（工作树）三路对拍恒等＝`registry_face.py 9ec632563c79265421fc520269ae5bacf584a5dc`＋`selftest_registry_consume.py d58ce17e…`＋`selftest_comfy_split_parity.py 2aae3fa2…`＝落盘面无漂移＝**落盘即全量**；
- **生效候换码窗＝第八笔随注在册（本窗现读名册核对）**＝REFPARSE 收口 :33「冻结主干第六笔在册」＋P5GATE 收口 :20「七笔在册＝…＋P5GATE（载荷 86b0a04）」＋本票载荷 `6dd1efb`＝**第八笔**＝随注候补入册归主理收口承值（节点4 判词 :23＋回执 :27 随注行在岗＝本窗零违例）；禁现效外推沿宣；
- **收益面白纸＝现窗零收益承诺**＝票 §③ 白纸「现路本无实发缺键＝防御面对象＝未来注册表改键/模板改键/typo 场景」沿宣＝本签零收益表述；
- **归因行现网零出现直证（旧码未装载）**＝`logs/` 全册 grep「model binding failed to」＝**零命中**（现跑）＋pid 五值现读＝8080→**45900**（StartTime `2026/12/18 20:38:19`）／1101→60096（`12/15 14:06:12`）／2001→46504（`12/18 10:56:22`）／3001→61160（`12/18 10:56:22`）／8787→53688（`12/16 03:37:48`）＝门面宿主 StartTime 早于载荷笔 `6dd1efb`（`2026-12-19 15:39:51`）＝现载旧码无归因腿＝零出现属预期态；对照基线如实注＝旧两枚 `[gateway] registry face` 归因行在 `logs/` 亦零命中（console 册装载腿面＝SEATLIVE 随自然重拉兑现沿收口 J-2）＝归因回读面收益同候换码/重拉窗；
- 换码窗＝四段部署独立票闸归主理＝本票零触该窗＝装载腿真读复验归该窗不预支。

## 核面③ 守卫面零衰变（本窗快跑＋载荷零漂移） ＝ **在场**

- 本窗快跑（anaconda 3.11.5 一枚·派工令口径）＝termdom **225 passed 0 failed**＋parity **55/0**＋`P0 closed-set exact (stage=4, expect 16 files) missing=- extra=-`（恰 16）＋`P1 blob pin registry_face.py 9ec63256` 绿（P1 新钉在岗＝P5GATE 三钉 c541d2da/447421e4/58c4029a＋split_rules 2235a0ee 同屏绿）＋registry_consume **52/0**（46→52 只增不减维持）＋switchctrl **23/0**＝四册零新红；
- 两解释器恒等对拍引用＝节点4 窗本席现跑值（termdom 225/0＋parity 55/0＋switchctrl 23/0＋registry_consume 52/0 两基座恒等＝旧册跑新码 46/0 零回改）＝本窗单解释器读数与前窗恒等＝零衰变；
- 载荷零漂移＝`git diff 6dd1efb..HEAD --name-only`＝仅节点4 判词一枚＝`gateway/`＋`tests/` 代码面**零笔**＝无「读数后码又动」窗口＝守卫读数对拍有效。

## 核面④ 话术红线＋观察随登 ＝ **在场**

- 三词红线复核（本窗现跑）＝「结果缓存」＝票面 **0**／回执 **0** 命中＝节点4 判词一枚＝红线定义句自指（「『结果缓存』类＝零命中✓」）＝非正面表述＝沿 DITOUTON／VISQUERY 先例不构成违例；本票零收益话术面＝无命中率／无缓存收益表述（归因腿＝纯可观测面）；
- 归因行面值现读＝`[gateway] registry face: model binding failed to inject …`（:560 现码在场）＝启停族零命中沿节点4 判词直证引用；
- 观察随登三枚＝①第八笔随注归收口承值（主理收口登记另腿）；②换码装载腿真读复验（归因腿装载后首次真触发＝归该窗复验＝不预支）；③归因回读面＝SEATLIVE console 册随自然重拉兑现（J-2 用户亲裁沿册）＝归因收益盘上可回读同窗采——三枚均登记级不入保留。

## full-rollout 语义本体 ＝ **落盘即全量（码面三枚恒等）·判定成立（生效候换码第八笔／收益白纸随登＝装载腿真读复验候该窗白纸）**

本票＝观察面补全＝无开关随码＝零灰度载体＝判定对象＝**载荷三枚三方恒等字节冻结（9ec63256 链上＝工作树＝parity P1 钉三方合拢＝本窗现算）＋回退承诺目标可取可算（51f685c 链上 af8931ba 恒等＝本窗现算）＋P1 钉随滚回路径自洽（开票时点钉值现读）＋生效面三态分明（落盘全量＝直证／生效候换码第八笔＝名册现读核对／收益白纸＝归因行现网零出现＋pid StartTime 前置直证）**＝四件齐＝full-rollout 签成立。三态分明沿册：落盘（三枚 blob 恒等＝全量）／生效（装载腿＝候换码窗第八笔＝独立票闸）／收益（防御面对象＝未来改键/typo 场景＝现窗零承诺）。

**保留项清单＝空。** 观察级不入保留：①第八笔随注入册＝归收口登记承值（主理另腿）；②装载腿真读复验＋归因行首触发观察＝换码窗另票（四段部署独立票闸）；③归因回读面随 SEATLIVE console 册自然重拉兑现（J-2 沿册）；④`6→完结` 迁移笔归主理 `state-transition.py` 走账＝本席零触账本；⑤仓根 `nul` 杂物＝清洁窗候办沿登不重开。

## 对收口登记笔的前置要求（白纸）

1. 收口登记随登＝维护票·微档案型（零定级格白纸）＋换码窗冻结名册滚更承值＝**第八笔 `6dd1efb` 入册**（沿 P5GATE 收口 :20 承值形制）＝归主理落；
2. `6→完结` 迁移登记＝归主理 B2 面 `state-transition.py`＝本席零触；
3. 收口话术从核面②④口径＝现窗零收益承诺不外推／防御面对象＝未来改键/typo/模板改键场景逐字；
4. 回退预案在册随收口＝载荷回退另笔（git revert）＝`registry_face` blob 回 `af8931ba…`（可取可算已验＝核面①）＋P1 钉随滚回＋回退不需额外动作＝随下次换码/自然重拉兑现＝不承诺现效时点。

## 席位申报与哈希链（本席现读实算）

- 写域＝`.collab/audits/`（本件一枚）＝只写该一枚；代码域／docs／账本／票面／实例进程＝零触；**不 commit 不 push**＝git 零写（记账归主理沿先例）；快跑直 stdout＝零夹具落仓（`.scratch/QA-SETPATHDEF-N6/` 零落位）；
- 同席多并发＝本窗 SETPATHDEF 节点6 单实例（qa-setpath-n4 节点4 窗已闭＝不重叠＝续单沿 SEATLIVE／DITOUTON／REFPARSE 同席跨节点先例）；
- 机械绿≠验收绿纪律申报＝被验面＝观察面补全（消费侧归因一行）＋守卫册随修＝**无渲染结果类对象**＝验收结论输入＝本窗 blob 三路恒等＋回退目标现算＋守卫快跑＋diff 零漂移＋states/ledger/leases 现读＋pid 五值 StartTime 现读＋日志面零出现 grep 七型现读工件＝充分；生效面显式列候换码第八笔＋收益白纸＋装载腿候复验＝不以守卫全绿外推生效。

哈希链：
- 票面件现算 blob＝**`f951ef02f076bbd587ee55c43dd8012710db2f4f`**（＝节点4 判词钉值＝draft 转正随冻值字面等✓）
- 回执件现算 blob＝`42983f5a9d0e3b830750342a09f2514120eeec0b`（＝节点4 判词引用值字面等✓）
- 载荷三枚三方恒等＝`9ec632563c79265421fc520269ae5bacf584a5dc`／`d58ce17e35c1b3d29e69eaf88d6d6540e4c8e9b6`／`2aae3fa25783942b534648be48b35c7ffef1caff`（链上 `6dd1efb`＝HEAD＝工作树三路现算）
- 回退目标现算＝`git rev-parse 51f685c:<registry_face>`＝`af8931ba2fcf43841ddd6537bcd81bc4e1509578`＝票 §④ 承诺值字面等✓；开票时点 P1 钉现读（`51f685c` parity :420）＝同值✓
- 现场锚＝开票笔 `51f685c`＋载荷笔 `6dd1efb`＋入册笔 `3deda6f`（开窗 HEAD）＋工作树 tracked 零脏（`?? nul` 杂物沿册）＋states.json state 6（维护·零定级格）＋ledger seq 300（`3→4` `2ee1d10b…`）／seq 301（`4→5` 完成回流 `6f7e2287…`）／seq 302（`5→6` 微档直通 `38104923…`）尾位＋租约 `a7606606…` 在册＋五在岗进程 pid/StartTime 恒等（45900／60096／46504／61160／53688）＋`logs/` 归因行零命中＋冻结名册七笔在册现读核对（本票＝第八笔候承值入册）

（QA 节点6 full-rollout 单签 · TK-OPS-SETPATH-DEF · qa-setpath-n4-2 · 2026-12-19 · 完）

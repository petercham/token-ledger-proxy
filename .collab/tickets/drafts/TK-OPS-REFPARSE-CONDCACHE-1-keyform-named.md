# TK-OPS-REFPARSE-CONDCACHE-1 — comfy_split 载体一 cond 指纹素材键改判具名键族（O-2 upload 键形制假阴闭合）（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-REFPARSE-CONDCACHE-1`（候名兑现票＝母票收口登记 §七 O-2 候名 `REFPARSE-CONDCACHE-1` 立票＝命名沿在册候名不改）
- 票名：载体一 `cond_fingerprint` 素材引用面由「白名单类全部 str 面值当路径」改判「具名键族点名读取」——upload 键按普通面值入 V 行不入摘要＝O-2 假阴（真实 API upload 形制图永不命中）在载体一面闭合
- 票型：**维护票（微档·施工票通道）**——既有指纹腿键族解析形制改判＋守卫册随修，零新增功能面、非缺陷修复（定性见通道判定）
- 落位说明（起草席如实注）：主理指令落位 `.collab/tickets/drafts/`＝与布局原则（过程件一律居 `.collab/`）相符＝零违例；本件沿本仓 drafts 先例（DITOUTON/CACHEON 微档完整形制）落位。
- 缘起＝`收口登记-TK-FEAT-CONDCACHE-20261218.md` :53 O-2 白纸在册：「真实 API upload 键形制 LoadImage→fp None 假阴＝降级安全面成立（现路零扰动＋28 枚历史快照全单键形制＋网关零注入）＝候后续薄票改具名键族候名 `REFPARSE-CONDCACHE-1`（B 快照模板面带 upload 字段＝载体二实装票同面相关＝可并载体二票）」；O-2 原始展开＝`QA-NODE4-TK-FEAT-CONDCACHE.md` :44（建议行「把白名单类素材键改具名键族（image/audio/mask）只解析在册键」）。
- **候名在载体二票链处置态＝未并＝白纸沿册（任务单要求现读坐实）**：REFLATENT 票面裁定三（draft :66-69）选「白纸承接母票转登」＋载体二自身面先装具名键族（`REFLATENT_FILE_KEY_FACES`），载体一面**零改**；架构生成签裁定三（`2026-12-18-REFLATENT-架构生成签-v1.md` :39）「`REFPARSE-CONDCACHE-1` 候名薄票另案在岗不撤」；产品范围签判据②（:6）「O-2 载体一面另案不并入」；节点5 产品签（:36）「候名不撤不并」；收口登记-REFLATENT :65 候排薄票在册。＝本票＝该候名的独立立票兑现＝非补并。
- 开端读数（起草席当轮实跑）：ANCHOR＝`5a7d313`（SENTCHECK 收口笔＝HEAD）；`git status --porcelain`＝`?? nul`（仓根未跟踪杂物＝DITOUTON 收口 O-5 清洁窗候办＝不入本票写域不碰）；`split_rules.py` 链上 blob＝`6a297574747fe874b9dd64e0a075d6b27cd87608`（＝`git ls-files -s`＝parity P1 现钉 :127 三方恒等）；declaration 现值＝三载体开闸态 `cond_cache:true`／`reflatent_cache:true`／`ditout_cache:true`＋cap 三节 `0`（:115-132 现读＝CACHEON/DITOUTON 开闸态在岗）；现网 8080＝pid 45900（`Get-NetTCPConnection`＋`Get-Process` 现读 StartTime＝12/18/2026 20:38:19＝早于全部三载体机制体入场笔＝旧码无消费臂在场＝本票码面改判对现网零现效＝见 §③）；守卫面基线现跑＝termdom **223/0**（anaconda 3.11.5＋ComfyUI-cu130 3.13.11 两解释器恒等）＋parity **55/0**（P0 恰 16）＋switchctrl **23/0**。
- 起草席当轮假阴直证探针（`.scratch/TK-OPS-REFPARSE-CONDCACHE-1/probe_fp.py`＝夹具内联零仓污染）：F 系同图单键 LoadImage→`cond_fingerprint`＝`213f4b7613f4b13899ed7f6e`；同图仅增 `upload:'upload:"image"'` 一键→**fp＝None**（GL-d2 夹具面复跑同＝None＝与现册 GL-d2 断言吻合）＝假阴机理代码面现读见 §②-0。
- 起草席位／修票权席位：架构席（维护票→架构席修·修票权＝票类作者权沿册）
- 修订记录：**rev-1**（两裁落字滚入本体·v1→rev-1＝J-1 裁乙案／J-2 裁并案＝2026-12-19 用户亲裁·AskUserQuestion 形制沿 VISQUERY 先例；只滚裁落面·其余内容零动；本票放行前零施工零 git 写零账本零租约）

### 通道判定登记

缺陷票 vs 维护票现裁定**维护票**，逐条核：①**无被戳破的失败主张**＝upload 形制→fp None 落 `cond_fingerprint` docstring 声明的 None 出口③「素材文件缺位/不可读」（split_rules.py:196-197 在册清单）＝实现与申报一致＝按设计在场非缺陷；O-2 原判语定性白纸＝「降级安全面成立…候后续薄票改具名键族」＝审计面已预定性维护薄票；②零对外 API 变更零新数据面；③守卫册需随修（GL-d2 改判＋哈希钉滚）＝非直修档；④收益面缺口（该类图永不命中）非正确性缺陷＝命中面扩展＝任务面现路零扰动零风险面。四枚不贴合缺陷＝**走维护票（轻量工作分支·施工票通道·准入四判据）**。直修档不适用＝改函数体＋哈希钉族滚＋守卫格改判＝超直修面。

### 微档入界自证签（三判据自证段）

1. **声明闭集文件数＝4**（`gateway/plugins/comfy_split/split_rules.py`、`tests/selftest_termdom_rename.py`、`tests/selftest_comfy_split_parity.py`、施工回执 `.collab/returns/engineer/` 一枚＝登记面回执沿 DITOUTON/CACHEON 先例；不含票本体）——≤5 微档阈值命中。
2. **入线四词预核（闸体在岗＝预检读数直引）**＝起草轮现跑 `sentcheck.py --target` 本件＝**exit 0＝BLOCK 0 枚／NOTE 9 枚（路二）**＝用词面命中 4（判词/台账/条款/裁决＝全部落引用语境＝所引收口登记与判词件名、架构基线条款引用、呈拍候裁语义＝词表过渡档 NOTE 非阻断沿 SENTCHECK 收口径）＋形制 NOTE（未裁确认/上位已裁指针/三形制三行等＝draft 态形制行缺位如实登记＝放行走账前由主理侧补齐或不阻随裁）。
3. **入档结论＝微档**；错判即红条款未触发申明。攒批枚数账＝不适用（单票）。

### 轻量维护准入四判据逐条自证（架构基线 §17 维护票词条：无 API 变更／无数据迁移／单域文件集／可逆回滚）

1. **无 API 变更**：对外报文／端点闭集／capabilities／申报面（declaration 两节）／契约文档零触；`CONDCACHE_FILE_REF_CLASSES` 定义行（:149-150）字节级零动（J-1 已裁乙案＝复用该常量为键名指针＝定义行面值零动在岗）；函数名/入出签名零变＝纯函数旁路形制沿册。
2. **无数据迁移**：缓存根/索引零预置零清盘＝改判后单键形制图 fp 面值**不变**（G-R2 重放格直证）＝历史保温件键零失效；upload 形制图由「永不入键」变「可入键」＝增量面自增零迁移；索引版本键 `{"__v__":1}` 零滚。
3. **单域文件集**：写域恰三处＝comfy_split 插件域 split_rules 一枚＋tests 判据真源两册（termdom／parity）＝单域闭合；回执落位 `.collab/returns/engineer/`＝登记面另腿沿册。
4. **可逆回滚**：回退＝split_rules.py 字节级回 `6a297574…`（另笔＝P1 钉随滚回＋G-L6/G-D6 两枚 cond_fingerprint 钉随滚回 d4d4b9cb）＝行为字节级回现态（upload 形制→fp None＝降级安全面复现）＝零数据工序（miss 自愈沿册）。

（灰度判据读取＝票内声明字段＝§④节本体，不现场裁量。）

## ①写域（租约候实例化·三 glob）

```
gateway/plugins/comfy_split/split_rules.py
tests/**
.collab/returns/engineer/
```

租约段候架构签注由 B2 实例化；`data-defs/**`（规格落位件＝§9.2 语义注随滚＝落位件另笔候修沿 REFLATENT「不私改 data-defs 落位件」先例）、`comfy_gateway.py`／`plugin_declaration.*`／`cond_split.py`、`docs/**`、`.archive/**`、`.collab/` 其余登记面零入写域。MANIFEST／账本随滚＝登记面沿册另腿。

## ②施工判据

### ②-0 假阴机理现读（代码面 file:行·起草轮坐实）

`split_rules.py:219` `is_ref_cls = ct in CONDCACHE_FILE_REF_CLASSES`（名册 :149-150＝类名→载荷类别名）→ `:225` `if is_ref_cls and isinstance(v, str):`＝**白名单类节点全部非连线 str 面值逐个当素材路径**→ `:226-230` join `env.comfy_input()`→`_condcache_file_digest` 打不开→`:230 return None`（出口③）＝真实 API upload 形制 LoadImage（`image`＋`upload` 两键＝upload 面值 `'upload:"image"'`/`"image"` 标记串）必落③＝fp None 假阴＝该图载体一永不命中（miss＝现路照常＝只紧不松安全面成立）。对照先例＝载体二 `REFLATENT_FILE_KEY_FACES`（:288-291 具名键族点名＋upload 按普通 V 行不入摘要＝注释 :284-287 在册）＝G-L8 已闭合载体二面（termdom GL-d1 :1911 绿在位）。防漂移腿 :232-234（未知类 str 面值以 `CONDCACHE_MEDIA_SUFFIXES` 结尾→None）沿册不动。

### ②-1 split_rules 具名键族改判

- 素材摘要腿改判＝白名单类节点**只点具名文件名键**入摘要（键面值非字符串→None＝兑现 docstring 已申报未实现的出口②＝J-2 已裁并案＝并案改动面详见 §②-4）；`upload`/其余键按普通面值入 V 行不入摘要（＝「upload:"image"」标记串不再被当路径＝假阴闭合）；F 行形制/`_condcache_file_digest` 调用/防漂移腿 `CONDCACHE_MEDIA_SUFFIXES` 调用**零改**；`cond_fingerprint` docstring None 出口清单①-⑤面值零滚（②由实现补上＝申报-实现自洽化）。
- 名册载体＝**J-1 已裁乙案**（复用 `CONDCACHE_FILE_REF_CLASSES` 现值作键名指针＝定义行 :149-150 面值零动＝:147-148 语义注释随改）落字后施工；`cond_fingerprint` 函数体改＝**预期内哈希滚值**（G-R3）；其余函数（`latent_fingerprint`/`ditout_fingerprint`/cond 判定族/`structure_signature` 等）本体字节级零动。

### ②-2 termdom 守卫面随修（改判＋新增·只增不减律 223→≥225＝rev-1 随裁滚：J-2 已裁并案＝新增两枚格均建＝下限随滚 ≥225）

- **GL-d2 改判**（:1936-1938＝现册断言「载体一 upload 形现态 None 如实注」翻正）：格名保持 `GL-d2` 不改＝断言改「具名键族后 upload 形制 `cond_fingerprint` 非 None＝载体一面 O-2 闭合直证」；G-L4 点名臂（:2226-2241 名册＝F/K/R/T11/T12/G-K 族）不含 GL-d＝零波及；GL-d1（载体二面）零动。
- **新增格两枚（rev-1 随裁滚＝J-2 已裁并案＝两枚均建在岗）**：①「named-key roster upload-key 素材一字节改必 miss（upload 形制下 F-b 同族＝摘要真在素材字节不只键名）」；②「具名键面值非字符串→fp None（出口②实现直证＝随 §②-4 并案改动面建格）」。
- **哈希钉随滚（非删格＝旧→新对注沿随修口径）**：`("sr","cond_fingerprint")` 钉 `d4d4b9cb49fe…98da` 两枚点名处（G-L6 十五枚 :2186-2187＋G-D6 四十枚 :2939-2940）滚施工轮现值；其余钉全零回改＝`latent_fingerprint b20af0c2`／`_condcache_file_digest c07037f1`／`run_generic_tsplit a300e05f`／ditout 新落十枚／G-K6 三枚＝代码面零触＝恒等照登。
- **G-K8② 态乙两格零动自证（rev-1 随裁滚＝J-1 已裁乙案）**：函数体 `LoadImage` 字面读数保持 0（:1446-1458）＋名册常量在位文本腿（:1460-1461 `"CONDCACHE_FILE_REF_CLASSES = {" in sr_src`）＝乙案（复用旧常量＝定义行 :149-150 零动）两格天然绿在岗；甲案（新常量）分支存档不采。

### ②-3 parity P1 钉滚更

:127 `split_rules.py ("6a297574747fe874b9dd64e0a075d6b27cd87608","M-C")` → 滚施工轮现值（载荷后现值现算口径沿册＝预测只作对注＝本票起草轮不做多行改动的构造性预测）；随修注旧→新对注＋rev-REFPARSE 册头随登一行；P0 目录闭集 16 零变（零新文件）。

### ②-4 出口②并案改动面（DOC-CONDCACHE-1 并入＝rev-1 随裁新增）

- 申报行具名（rev-1 起草席当轮现读坐实）＝`split_rules.py:196` docstring None 出口清单「② 素材引用节点面值非字符串/不可解析」白纸在册；现实现面核查＝函数体 `:201-236` 各 `return None` 分支＝①（:202/:205）／③（:230）／④（:234）各有落点臂，**②无独立落点臂**＝O-1「申报未实现」在码面坐实（＝申报自洽性微差＝沿收口登记 O-1 原判语）。
- 并案改动格＝具名键族点名读取处恰为实现位：白名单类节点点名具名键（乙案＝`CONDCACHE_FILE_REF_CLASSES` 现值即键名指针）后，**该具名键面值非字符串→`return None`（新落点臂入出口②＝docstring 清单①-⑤面值零滚＝实现向申报对齐＝申报-实现自洽化）**；`upload` 等非具名键按普通 V 行零触＝不误伤。
- 守卫面承接＝termdom 新增格②（§②-2 滚注）＝出口②实现直证格；改动落 `cond_fingerprint` 函数体＝哈希滚值与 G-R3 同笔收敛（一次改判一钉滚值＝零二次滚）。

### 完工判据（机械面·G-R 系草拟·rev-1 随裁滚＝六枚→七枚＝新增 G-R7）

- **G-R0 写域三面**：diff ⊆ ①三 glob；落盘码面恰 split_rules 一枚＋tests 两册＋回执一枚；`data-defs`/gateway 其余/docs 零触。
- **G-R1 改判行为面**：GL-d2 翻正格绿（两解释器）＝upload 形制 fp 非 None；同图素材一字节改必 miss（新格①）；具名键非 str→None（新格②＝J-2 已裁并案在岗＝建格断言）；单键形制图 fp 与改判前同值（F-a 系夹具复算直证＝单键路零漂移）。
- **G-R2 存量快照零漂移重放**：28 枚历史语料（`data/comfy-split-leg/split_recipes/` 固化 24 枚＋QA 语料 `.scratch/BREGSYNC-1217/facade-history-probe.json`＝gitignored 观测域语料＝语料缺位＝面值不硬造如实呈＝沿 SENTCHECK 缺件口径）离线重放＝fp 有值五枚字面沿 G-K5 在册值不变（`e76aa69ae37d70ae9d823e74`／`d01045865530a655bfb71028`×2／`f3c6a07b0ad24e39ff6e1fb9`／`e0d8c7215f43e47ae819ed88`）＋why 分布 5/18/4/1 恒等＝历史保温件键零失效直证。
- **G-R3 哈希钉收敛**：cond_fingerprint 新钉值＝落码现算＝两点名处（G-L6/G-D6）三方恒等；旧值 d4d4b9cb 以旧→新对注在册非删格；其余钉零回改恒等照登。
- **G-R4 守卫册绿**：termdom ≥225 passed 0 failed 两解释器恒等（改判格名保持＋新增两枚均建＝只增不减；223 基线＋GL-d2 改判不减＋新格①②两枚＝rev-1 随 J-2 并案裁滚 ≥224→≥225）；parity 55/0（P0 恰 16）；switchctrl 23/0 复跑坐实。
- **G-R5 名册归位不倒**：G-K8② 两格绿（函数体类名字面 0＋常量在位腿）；`CONDCACHE_*` 常量定义行 diff 零（面值零滚）。
- **G-R6 话术红线承接**：回执/登记面零「必然命中」「结果缓存」正面表述＋命中率不承诺（字面全等才命中沿册）＋「命中返回上次产出物」口径承接。
- **G-R7 出口②申报-实现自洽面（rev-1 随 J-2 并案裁新增）**：新落点臂在岗直证＝具名键面值非字符串→fp None（termdom 新格②）；`cond_fingerprint` docstring None 出口清单①-⑤面值 diff 零（＝实现向申报对齐、申报面零滚＝O-1 闭合＝DOC-CONDCACHE-1 候名随收口销名的判据腿）。

## ③生效面界定

- **现网装载面三态分明白纸（现读直证）**：8080 pid 45900 起跑 12-18 20:38:19（现读）＝晚于载体一入场笔 `f912c12`（12-18 17:18:14）与载体二入场笔 `1447a7d`（12-18 19:40:51）＝**载体一/二机制体已在活体**（DITOUTON 收口 :34 直证只钉「早于载体三 `74d17f1` 12-19 03:34:15」＝ditout 不在活体＝两立不互斥）＋CACHEON 开闸值经 mtime 热读入现路（159fc24 00:52 节点6 判词「码面＋申报面已生效」在册）＝**O-2 假阴＝现网在场态**（upload 形制图若投＝cond fp None→miss→现路＝降级安全面 active＝零任务面风险白纸沿 O-2 原判定）。
- **本票改判属码面＝生效必经换码窗（非热读面）**：`cond_fingerprint`＝进程内已装载模块函数＝改判不走 declaration mtime 热读＝随换码窗新码入活体即生效＝换码前现网行为字节级不变（现态假阴继续在场＝安全面无损）。
- **换码窗第六笔候入场注记**：换码窗冻结五笔在册＝`收口登记-TK-OPS-DITOUTON-20261219.md` :36（CACHEON/DITOUT/VISQUERY/SEATLIVE/DITOUTON）＝本票载荷涉码面＝**第六笔候入场**＝入场排程归主理（四段部署独立票闸＝本票零触该窗＝非换码票）；装载腿真读复验随换码窗观察臂沿册。
- **生效收益面白纸**：改判即时收益面＝「upload 形制且素材在盘」的提交从永不命中→可命中＝现网历史语料零触发（O-2 面值）＝收益候上游直提 upload 形制图出现＝不外推不承诺命中率；观察旁证如实登＝`data/requests-*.jsonl` `/upload/image` 端点透传调用 12-19 九枚/12-18 五枚＝上传通道实际在用＝upload 形制图出现概率在册（不构成现网触发直证＝metering 册不录图面）。
- **开闸联动白纸**：cond_cache 现值 true（CACHEON 开闸）＝本票入活体后载体一该类图即入缓存路＝无需另开闸；回退面见 §④。

## ④灰度／回退判据（票内声明字段）

- 灰度起点＝改判即灰度：单键形制 fp 面值不变＝存量保温件/索引零失效（G-R2）＝增量命中面只在 upload 形制出现时生效＝无开关依赖（机制总闸 cond_cache 现值 true 在册＝回切面沿 CACHEON flip-back 格零回改）。
- 回退＝split_rules.py 字节级回 `6a297574…` 另笔（维护票回退沿册＝代码回退票）＝P1 钉＋G-L6/G-D6 两枚哈希钉随滚回＝行为复现现态（upload 形制→fp None＝降级安全面）＝零数据工序。
- 回退不需重启≠此票面＝本票载荷在码面＝回退码同样随换码窗入活体＝与 declaration 热读面分列白纸。

## ⑤排程与备注

- 排程＝候排（不堵任何在途链）；放行窗＝主理放行拍；码面入场与换码窗五笔合流或另窗＝主理裁（手段类归主理自决不呈拍沿册）。
- **候裁清单＝两枚＝rev-1 全部滚「已裁」面值态（裁语时点＝2026-12-19 用户亲裁·AskUserQuestion 形制沿 VISQUERY 先例·主理呈裁落账）**：
  - **J-1 具名键族名册载体形制＝已裁＝乙案**（2026-12-19 用户亲裁＝起草席荐案获裁）。甲案存档不采＝「新常量 `CONDCACHE_FILE_KEY_FACES = {"LoadImage":"image","LoadImageMask":"image","LoadAudio":"audio"}`（沿 REFLATENT 新常量命名先例＝旧名册定义行零动，但旧常量改判后无消费方＝死名册债随登）」；**乙案在岗**＝「复用 `CONDCACHE_FILE_REF_CLASSES` 现值作键名指针（类别面值恰＝文件名键名＝少一枚常量零死名册，＝常量语义由『类别归因』扩为『类别＋键名』双载＝:148 注释随改＋data-defs §9.2 语义注候修随行）」＝效力面：定义行（:149-150）面值零动＝G-K8② 在位文本腿天然绿＝零死名册债；随工面＝`:147-148` 常量语义注释随改（注释面非定义行）＋data-defs §9.2 语义注候修另腿沿 §① 零入写域申明不变。
  - **J-2 O-1（出口②申报未实现＝DOC-CONDCACHE-1 候名）是否并入本票＝已裁＝并案**（2026-12-19 用户亲裁＝起草席荐案获裁）。并案在岗＝具名键点名读取处恰为出口②实现位＝同一函数体同批改动零边际成本；**候名册面滚注＝`DOC-CONDCACHE-1` 已并入本票 rev-1＝随本票收口销名**（该候名在册位置＝`收口登记-TK-FEAT-CONDCACHE-20261218.md` :52 ＋`收口登记-TK-FEAT-REFLATENT-20261218.md` :65 两枚＝两件居 `.collab/audits/`＝本席写域外零触＝销名笔随收口登记另腿由持写权席落；本票面 rev-1 白纸自证该候名不再另案）。不并案分支作废存档。改动面详见 §②-4（rev-1 新增）＋G-R7（rev-1 新增）。
- upload 字段取源面值＝**无两难**：upload 键为前端按钮标记串非素材源（B 快照读数件 `load_family_nodes.widget_keys` 直证＝`image` 键持文件名／`upload` 键持 `"image"` 标记＝`.scratch/TK-FEAT-CONDCACHE-20261218-1/gk10-bsnapshot-i2v-r2v-mref.json` 三枚点名在册）＝具名键族只点 `image/audio` 文件名键＝无 url 值/文件名/sha 取源裁点。
- 投递前对账槽行＝不适用申明：本票面未引用 claim 登记表实例件内主张（全部主张挂仓内现读＋链上读数＋登记件引用锚＝沿 DITOUTON/SENTCHECK「不适用如实申明」先例）。
- sentcheck 预检读数行（起草轮随件登记）＝`sentcheck.py --target 本件 exit=0｜用词面命中=4（全落引用语境）｜射程面在场=否｜查重面(号段级重复=0·关键词级复现=0)｜BLOCK=0 NOTE=9（路二·形制行缺位 NOTE＝draft 态如实）`＝预检读数行形制沿 SENTCHECK 收口「呈拍族面预检读数行入链」口径；rev-1 裁落滚笔后复跑同值＝exit 0／BLOCK 0／NOTE 9（路二·同枚数）／用词面命中=4（全落引用语境）／查重面零复现＝rev-1 裁落面零新增入线词直证（2026-12-19 12:16 复跑随登）。
- 起草席零 git 写零账本零租约＝draft 落盘即止；租约签注／开票笔／MANIFEST 随滚＝候主理走账另腿。

（维护票·微档 draft rev-1·完·候放行窗）

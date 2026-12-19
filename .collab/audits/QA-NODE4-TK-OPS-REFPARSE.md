# 节点4 独立验收判词 · TK-OPS-REFPARSE-CONDCACHE-1（载体一 cond 指纹素材键改判具名键族＋出口②并案·微档·G-R0~R7＋三枚附加格）

- 席位＝QA 验收席 qa-refparse-n4（独立窗·fresh 单实例＝不背书施工席回执读数＝逐格独立复跑／独立现读／独立现算／独立自写探针；本席票前零参与＝零自判链）
- 验收对象＝载荷笔 `b9c49d9`（开票随冻 `0a5aef0`＝票体 rev-1 自哈希 e19a8170 链上现读复算恒等；完工回执 `.collab/returns/engineer/2026-12-19-REFPARSE-完工回执.md` 只作对照，不采信其自判读数）
- 判据真源＝票面 §完工判据 G-R0~G-R7（rev-1 七枚＝六→七随 J-2 并案裁滚）＋§① 写域三 glob＋§②-1/②-2/②-3/②-4 施工判据＋任务单九格
- 测试解释器＝`C:/ProgramData/anaconda3/python.exe`（**3.11.5**）＋`C:/Work/ComfyUI-cu130/python/python.exe`（**3.13.11**）双真主复跑（未用 workbuddy shim＝任务书钉兑现）
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔归各签字席；本席零 git add／零 commit／零 push／零改施工面；写域＝`.collab/audits/` 一枚＋`.scratch/QA-REFPARSE-N4/`（夹具临时件跑毕自清）；代码／docs／票面／账本／data-defs／包域零触
- 投递前对账槽行＝本票链上无 claim-commitment-governance claim 登记表实例件（票面 §⑤ 白纸＝零引用该表＝槽行义务不适用）＝按席位义务如实登记随件不静默投递（沿 DITOUTON／VISQUERY／SENTCHECK 先例句式）

## 〇、输入面核对（前置）

- 工作区＝HEAD `b9c49d9`（＝载荷笔本身）tracked 零脏（`git status --porcelain`＝仅 `?? nul`＝仓根 0 字节未跟踪杂物＝mtime 12-19 03:43 开工前已在册＝多窗候清洁窗杂物＝本席零触）✓
- 载荷笔 `git show --stat b9c49d9`＝**恰四文件**＝`split_rules.py`（20 行改）＋`selftest_termdom_rename.py`（41 行）＋`selftest_comfy_split_parity.py`（10 行）＋回执一枚＝与回执申报恒等 ✓
- 票面 rev-1 链上现读（`git show 0a5aef0:` 起件）＝自哈希现算 `e19a8170`＝票面申报恒等＋工作树版＝链上版＝同哈希（票面零后续私改）✓
- 回执件链上版＝工作树版字节级 sha 前 12 恒等（`f33e459582cd`）＝回执零落盘后私改 ✓
- 本席现读 `cond_fingerprint` 函数体全幅（改判后）＝具名键点名形制（`keyface = CONDCACHE_FILE_REF_CLASSES.get(ct)`＋`k == keyface`）＋出口②新落臂（`if not isinstance(v, str): return None`）＋防漂移腿 `keyface is None and … endwith(CONDCACHE_MEDIA_SUFFIXES)` 原语义沿在 ✓

## 一、九格逐格读数表（全部本席独立复跑／独立现读／独立现算／独立自写探针）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **1 G-R0 写域三面** | `git show --stat b9c49d9`＝恰四文件；comfy_gateway／cond_split／plugin_declaration／data-defs／docs 零触 | 恰四文件（§〇 已核＝diff ⊆ 租约三 glob）；`git log 0a5aef0..b9c49d9 -- data-defs/ docs/ comfy_gateway.py cond_split.py plugin_declaration.{json,py}`＝**空输出＝零触直证**；仓根 `nul` 未碰未入 staged ✓ | **PASS** |
| **2 G-R1 行为面四腿** | termdom 现跑＝GL-d2 翻正格绿（upload 形 fp 非 None）＋GL-d3（素材一字节改必 miss）＋GL-d4（具名键非 str→None）×两解释器＋单键路 fp 改判前后同值（本席自写探针对 `0a5aef0` 版复算） | 守卫册现跑＝GL-d2/d3/d4 **PASS ×两解释器**（225 册内逐名现读）；**本席自写探针** `.scratch/QA-REFPARSE-N4/probe_qa.py`（与工程席夹具零同源＝自造图自造素材＝对旧码变体（`git show 0a5aef0:` 落盘）／新码变体分别现跑）＝**L1 单键形制 fp 改判前后同值 `22567ad9a932cb9e413664a5`＝单键路零漂移直证**；**L2 upload 形制＝旧码 `null`（假阴复现）→新码 `70d73e9c955b5c45225d2fbb`（O-2 闭合直证）**；**L3 upload 形素材一字节改→fp 变 `70d73e9c…`→`90a99b26…`（必 miss）**；**L4 具名键面值非 str（closure 在场排除①）→新码 `null`＝出口②落臂在岗** ✓ | **PASS** |
| **3 G-R2 存量重放** | 28 枚语料离线重放复跑＝fp 五枚字面恒等＋四桶 5/18/4/1 恒等＋eb9af024 漂移枚如实核注（非本票引入） | **本席自写重放** `.scratch/QA-REFPARSE-N4/gr2_qa.py`（不采信工程席 `gr2_replay_new.json`）＝**28 枚 ×28 枚基线（gk5-final-replay-with-fp.json mtime 12-18 17:14 母票基线在场）＝四桶 5/18/4/1 恒等＋fp 有值五枚字面＝`e76aa69ae37d70ae9d823e74`／`d01045865530a655bfb71028`×2／`f3c6a07b0ad24e39ff6e1fb9`／`e0d8c7215f43e47ae819ed88` 与票面 G-K5 面值逐字恒等＋sig/why 28 枚 mismatch＝空**；derive 零盘写（temp GATEWAY_WORK 跑毕零文件）；**eb9af024 漂移枚核注直证**＝固化件 `eb9af02421d3d180.json` mtime **12-17 17:18** 早于 CONDENSEG 收口笔 `b6bfac9`（**12-18 16:29:14**）＝旧形制残留先于本票在场白纸坐实＋固化 cond 在位 vs 现 derive `cond_present=false why=ok fp=null`（＝gk5 基线同 pid `081f1408` 记 cond_present=false→自愈路沿册）＋载荷笔未触 `data/**`（格1 空输出直证）＝非本票引入成立 ✓ | **PASS** |
| **4 G-R3 钉收敛** | cond_fingerprint 新钉 d7be1615… 两点名处（G-L6/G-D6）现算＝链上 blob＝工作树现算三方恒等；旧 d4d4b9cb 旧→新对注非删格；其余钉零回改现读核 | **本席独立现算**（自写选段形制复算＝_body 跳注释形制与 _body3 顶格终止形制两式）＝工作树盘现算＝链上 `b9c49d9` blob 现算＝**两形制四读数同值 `d7be16152e2bb9eb…ed2a`**＋链上 `0a5aef0` 旧版现算＝`d4d4b9cb49fe…98da`（旧值复现）＝三方恒等＋新旧对拍齐；tests 两点名处（:2217/:2973）面值＝现算值恒等；旧值 `d4d4b9cb…98da` 以旧→新对注两枚注释行在册（:2216/:2971）＝非删格 ✓；其余钉零回改＝`latent_fingerprint b20af0c2`／`_condcache_file_digest c07037f1` 本席 _body3 形制现算恒等＋`run_generic_tsplit a300e05f` 盘钉原样＋`git diff 0a5aef0..b9c49d9` tests 钉面值行改动＝**恰 cond_fingerprint 两枚＋parity P1 一枚**（grep 计数直证）＝零回改 ✓；**交叉反验**＝旧版测试件跑新码＝223 格中恰 5 枚红（GL-d2 旧断言＋G-L6/G-D6 两钉＋两枚族聚合代位笔 G-D/G-V4-b）＝改判行为面与哈希面真实生效非装饰 ✓ | **PASS** |
| **5 G-R4 守卫册** | termdom ≥225/0×两解释器（225 恰值核）＋parity 55/0 P0 恰 16＋switchctrl 23/0 | 本席分窗现跑＝termdom **225 passed 0 failed exit0** ×anaconda ＋ **225/0** ×cu130（两输出 PASS 行 diff 恒等＝225 恰值≥225 达标）；parity **55/0** ×两解释器＋`P0 closed-set exact (stage=4, expect 16 files) missing=- extra=-`＝P0 恰 16 零变；switchctrl **23/0** ×两解释器 ✓ | **PASS** |
| **6 G-R7 申报自洽** | docstring None 出口清单①-⑤对 `0a5aef0` diff 零触＋GL-d4 直证出口②落臂在岗 | **docstring 五型清单四行字节级恒等**（本席对两版链上 blob 逐行 compare＝`docstring block equal: True`）；diff 五 hunk 全落函数体与名册注释区（@@ -147/-218/-225/-230/-232）＝清单行零触直证；出口②落臂＝**本席差分探针直证**＝单键形制＋image 面值非 str（int 7）：旧码 `b4c0944bf5773afd210268e7` 非 None（＝O-1「申报未实现」旧码面复现）→新码 `null`（closure 在场排除①＝落臂唯一解释）＝实现向申报对齐 ✓；GL-d4 两解释器 PASS（格2） | **PASS** |
| **7 只增不减＋G-K8② 两格** | 223→225＝GL-d2 格名保持断言翻正核（对 `0a5aef0` 版格名 diff 核＝旧格名零回改）＋G-K8② 两格天然绿＋`CONDCACHE_FILE_REF_CLASSES` 定义行 :149-150 diff 零 | **旧版测试件现跑新码＝RESULT 223 格（218P/5F）＝基线 223 恰值独立复现**；新旧 rec 名集现算对比＝旧名集减新名集＝**仅 GL-d2 旧文案一行（格名 `GL-d2` 前缀保持＝断言文案翻正）**＝其余 215 枚旧格名零回改＋新名集增 GL-d2 新文案／GL-d3／GL-d4＝计数 223→225 只增不减 ✓；G-K8② 两格（函数体字面读数全零＋`CONDCACHE_FILE_REF_CLASSES = {` 在位文本腿）**PASS ×两解释器**；定义行两行本席链上两版逐行 compare＝**`DEF LINE EQUAL: True`**（diff grep 定义行零命中）＝乙案面值零动兑现；`CONDCACHE_MEDIA_SUFFIXES` 定义行 diff 零 ✓ | **PASS** |
| **8 禁重启硬门** | pid 四值现读（45900/60096/46504/61160）对拍恒等＝现网零扰动直证 | 本席**验收窗前后两读**（Get-NetTCPConnection＋Get-Process）＝8080=**45900**／1101=**60096**／2001=**46504**／3001=**61160** 四值恒等＋StartTime 四值恒等（8080 起跑 12-18 20:38:19＝早于载荷笔 12-19 12:26＝新码未入活体＝票 §③「本票属码面生效必经换码窗」现网在场态自洽）＝现网零扰动直证 ✓ | **PASS** |
| **9 话术红线＋写域外申明** | 三词零正面表述＋data-defs §9.2 候修申明在册核 | 回执全文 grep 三禁语族（省重编／必然免／结果缓存／必然命中）＝**恰一枚落 G-R6 申报行引用语境**（「零『必然命中』『结果缓存』正面表述」＝被引非正面使用）＋载荷笔 commit message 零命中＋代码面 G-D9-a／G-V8-a 三禁语零命中格在册恒绿（225 册内现读）；命中率不承诺口径在位（回执 §四「不外推不承诺命中率」）；**data-defs §9.2 语义注候修申明**＝票面 :43＋J-1 乙案行 :102 白纸在册（「data-defs 语义注候修另腿沿 §① 零入写域申明不变」）＋回执 :20 零触申明＋链上 data-defs 零触（格1）＝申明三处齐＋另笔候修归收口窗沿 REFLATENT 先例 ✓ | **PASS** |

## 二、重点审查面结论（不只看绿）

1. **假阴闭合集成立＝点名读取非黑名单兜底**：改判后白名单类节点只点 `k == keyface` 入 F 行；`upload` 面值落普通 V 行（本席探针 L2 图含 upload V 行仍出 fp＝标记串不再被当路径）；防漂移腿（未知类 str 面值以素材后缀结尾→④）语义不变（`keyface is None and` 前件等价替换 `not is_ref_cls`）＝只紧不松安全面零松动。
2. **出口②并案非纸面**：差分探针（旧码非 str 单键→fp 有值／新码→None）＝落臂唯一归因闭合；docstring 清单行字节恒等＝申报面零滚＝O-1 闭合＝DOC-CONDCACHE-1 随收口销名判据腿兑现。
3. **历史键零失效直证独立复现**：本席自写重放与母票 gk5 基线逐枚对拍（sig/why/fp 三维）＝mismatch 空；eb9af024 一枚漂移系 CONDENSEG 前固化残留（mtime 直证早于收口笔 23 小时）＝非本票引入＝回执如实核注与链上时间线咬合。
4. **哈希一次收敛**：一处改判一钉滚值＝G-L6/G-D6 两点名处同值＝本席两形制独立现算四读数恒等；其余钉族改动面 grep 恰三行（cond_fingerprint×2＋parity P1×1）＝零误滚。
5. **交叉反验两向**：旧测试跑新码恰五红（断言翻正＋钉滚＋两族代位＝预期内）＝新测试跑新码全绿＝改判真实且无第三处行为漂移；旧件跑新码总格数 223＝基线计数独立复现。
6. **现网面三态清白**：四 pid 两窗恒等＋8080 StartTime 早于载荷笔＝新码未入活体＝「码面改判对现网零现效」白纸兑现＝换码窗第六笔候入场归主理排程（本票零触部署闸）。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否随收口处置）

- **O-1（探针夹具面值差异防误读）**：本席单键探针 fp=`22567ad9…`／upload 形=`70d73e9c…` 与回执申报 `213f4b76…`／`0695a3a0…` 不同值＝**夹具图与素材字节不同所致非矛盾**＝两席各自「改判前后同值／翻正非 None」判据各自闭合＝登记防后续对值误读；
- **O-2（eb9af024 固化件残留面）**：该固化配方文件 cond 字段旧形制残留＝derive 现读 None 自愈路沿册＝清洁归固化面换代（RECIPE_VERSION 机制）非本票面＝沿回执如实注升格直证（mtime 直证）；
- **O-3（⑤ 与③ 同臂形制）**：函数体 `③` 行内注释本次改注「（⑤ IO 异常同臂）」＝`_condcache_file_digest` 内 `except OSError→None` 折入③ 属既有实现（该函数钉 c07037f1 恒等零改）＝注释显性化非行为变更＝docstring 清单①-⑤行零触（本格已核）＝登记防「⑤ 无独立臂」误读为缺臂；
- **O-4（载体三不在活体旁证）**：8080 StartTime 12-18 20:38 早于 ditout 入场笔 `74d17f1`（12-19 03:34）＝与 DITOUTON 收口 :34 白纸咬合＝本票 §③ 三态分明白纸与现读一致＝随登；
- **O-5（旧件跑新码两枚族聚合红）**：交叉反验五红中 G-D 族名笔／G-V4-b 族笔为族聚合代位（内嵌 G-L6/G-D6 红传导）＝非独立缺陷＝登记防计数误读；
- **O-6（仓根 `nul` 游离件持续在场）**：0 字节未跟踪＝DITOUTON 收口 O-5 清洁窗候办＝本席与载荷笔均零触＝沿登不擅删。

## 四、缺陷开出

**0 枚**（红 0／黄 0）。观察六枚均观察级（防误读登记／既有残留归换代窗／注释显性化说明），是否并收口处置归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论与 QA 审计签判定

**节点4 独立验收＝通过**。九格全绿＝缺陷 0＝红 0／黄 0；逐格读数＝本席独立复跑／独立现读／独立现算／独立自写探针（不采信回执自判）。关键面值三行＝**termdom 225/0 ×两解释器（223→225 只增不减＝GL-d2 格名保持翻正＋GL-d3/d4 新建）**＋**G-R2 重放四桶 5/18/4/1 恒等＋fp 五枚字面沿 G-K5 不变＋mismatch 空**＋**cond_fingerprint 新钉 `d7be1615…ed2a` 工作树＝链上＝两点名处三方恒等（旧 `d4d4b9cb` 对注非删格）＋parity P1 `2235a0ee` 工作树＝链上＝index 三方恒等**。主判点＝出口②落臂差分直证（旧码有值→新码 None）＋单键路改判前后同值直证（`22567ad9…` 双现跑）＋写域恰四文件零越界＋现网四 pid 两窗恒等零扰动。

**QA 审计签判定行**＝TK-OPS-REFPARSE-CONDCACHE-1 节点4 验收结论＝**可签（通过·无条件）**；后续＝节点5 签字集／节点6 full-rollout 另笔归各签字席；本判词链入归主理收口笔；DOC-CONDCACHE-1 销名笔随收口登记另腿由持写权席落（票面 §⑤ 申明沿册）。

（判词完·qa-refparse-n4·2026-12-19T12:32:58+08:00·自哈希前8随回执件面报告＝本行不自载防自指哈希循环）

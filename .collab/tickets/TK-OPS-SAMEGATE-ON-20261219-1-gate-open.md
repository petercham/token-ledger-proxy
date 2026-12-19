# TK-OPS-SAMEGATE-ON-20261219-1 — Pro5000 同卡对门面互斥闸开闸（samecard_gate 申报值 false→true·零重启热读生效）（维护票·微档·施工票通道）

## 票头（登记区）

- 票 ID：`TK-OPS-SAMEGATE-ON-20261219-1`
- 票名：开闸＝同卡互斥闸换值随滚——`gateway/plugins/comfy_split/plugin_declaration.json` :133-135 `samecard_gate.value` false→**true**（唯一行为面＝判定腿/挂记腿开关翻真）＋p5gate 册 P-S6 真件值断言随滚改判＋parity P1 钉随滚
- 票型：**维护票（微档·施工票通道）**——开关换值＋守卫册随修，零新增功能面、零对外报文面、非缺陷修复（开闸＝灰度动作沿 CACHEON/DITOUTON 案型）
- 落位说明（起草席如实注）：主理指令模板路径＝`.collab/tickets/drafts/`＝与布局原则相符＝零违例；本件沿本仓 drafts 先例落位（DITOUTON/P5GATE-O1 案型沿）。
- **缘起与授权白纸（用户 L2 直拍）**：用户原话口径「**同卡互斥必须开**」＝开闸授权在册（L2 专属裁定＝开闸动作的决策层输入＝沿 P5GATE 收口登记 :24「开闸另笔（value→true＝L2 用户专属另笔 OPS 薄票沿 CACHEON/DITOUTON 案型）」白纸候办的兑现承接）。前链三件：①P5GATE 票面落裁段 :113 J-4 甲＝「开关＝申报附挂节·出厂 false＝开闸＝value→true 另笔（沿 CACHEON/DITOUTON 开闸案型）」；②`收口登记-TK-FEAT-P5GATE-20261219.md` :24＝开闸另笔候办在册；③P5GATE-O1 收口 :21＝卸记无条件化已在册＝开闸前置防御面闭合。
- **现网装载直证（起草席当轮现读·改值即生效零重启的成立前提）**：门面宿主已换＝pid **33700**（StartTime＝2026-12-19 16:47:26·`Get-CimInstance Win32_Process` 现读 cmdline＝`"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config "C:\Work\Projects\token-ledger-proxy\config.json"`＝指本仓✓）；P5GATE 载荷笔 `86b0a04`（12-19 14:57:03）与 P5GATE-O1 载荷笔 `ec49dd2`（12-19 16:30:01）均早于 33700 起动时点＝**本仓冻结名册九笔载荷已全部装载在场**；`samecard_switch_face()`（comfy_gateway :3806-3854）＝(mtime_ns,size) 守卫申报面热读腿（:3815-3823 守卫命中零开零解析＝热改随下一守卫拍生效 ≤5s＝沿 ditout_switch_face 形制）＝**改申报件值即生效零重启**（≠DITOUTON 当时「旧码无消费臂」案型＝本票开闸对现网**即刻现效**）。
- 开端读数（起草席当轮实跑）：ANCHOR＝`0b8f08d`（`git rev-parse --short HEAD`）；`git status --porcelain`＝**空＝清洁窗**；三文件现算 `git hash-object`＝`plugin_declaration.json`＝`447421e461b93578e62c7bc5cd175762f70e8edb`（与 parity P1 钉现值 :260 对等吻合✓）／`tests/selftest_p5gate_samecard.py`＝`6bab9e63c0dec3699669bff524a01a926ac893a6`／`tests/selftest_comfy_split_parity.py`＝`19c2d13e8cf76d9f424d0884f167e9714ebcd334`；申报件现读＝`samecard_gate {"value": false}`（:133-135）＋mtime_ns＝`1797662508162984600`／size＝`5936`。现网在场（只读现跑）：8080→33700／1101→60096／2001→46504／3001→61160／8787→53688（`Get-NetTCPConnection -State Listen` 端口归属现读＋`Get-Process` StartTime 现读随 G-3 面值）。
- 起草席位／修票权席位：架构席（维护票→架构席修·修票权＝票类作者权沿册）
- 修订记录：**v1**（初稿；本票放行前零施工）
- countersign 呈报值＝现算 sha256(`TK-OPS-SAMEGATE-ON-20261219-1`)[:16]＝**39d234767ab0d598**；族体 sha256(`TK-OPS-SAMEGATE-ON`)[:16]＝**4b308cbcf7a87af0**
- 编号五路自查（当轮现跑）＝`.collab/tickets/`＋`.collab/tickets/drafts/`／`.collab/` 全族 grep SAMEGATE／`git grep SAMEGATE`（链面）／`git log --all --grep=TK-OPS-SAMEGATE`／`.collab/ledger/states.json` 键面（grep 计数＝0）／`MANIFEST.md`＋`CHANGELOG.md`（0/0）／`docs/`＝**票号五路零命中＝票号可用**（读数行随票尾注）。
- 投递前对账槽行＝不适用申明：本票面零引用 claim 登记表实例件内主张＝如实申报（沿 CACHEON／SENTCHECK／P5GATE／SETPATH／P5GATE-O1 先例形制）。

## 档位实裁栏（微档三判据现裁）

1. **声明闭集文件数＝3**（`gateway/plugins/comfy_split/plugin_declaration.json` 一枚＋`tests/selftest_p5gate_samecard.py` 改判随滚＋`tests/selftest_comfy_split_parity.py` P1 滚钉＝不含票本体；工程师回执 `.collab/returns/engineer/` 一枚＝回执目不入波及面沿先例）——≤5 微档阈值命中（CACHEON/DITOUTON 开闸案型同族先例）；
2. **零契约面／零状态机面／非行为扩张面**：载荷＝申报值一枚布尔翻真＝**零新增判定语义**（判定腿/挂记腿/落账腿码面 :3794-3960 族体零触＝开闸只是把 P5GATE 已验收的判定语义从「零挂出厂态」切到「在册在场态」）；`plugin_declaration.py`（58c4029a）零触＝`samecard_gate` 节形状闸早已随扩在岗（P5GATE 载荷 :3828-3836 装载臂零触）＝**零契约面**；`.collab/ledger/`／transition 落账面零触＝**零状态机面**；对外 API／报文／受理链零触；
3. **随修型维护**：p5gate 现格 P-S6 **改判**（真件值断言 false→true＝非加格非删格＝计数 25 不变）＋册头注记随登＋parity P1 单钉滚＝现格其余逐格零触（P-S1..S5、P-1..P-8 全走夹具申报面 FIX_DECL＝:96-105 真件副本改节＝**零触真件**＝改真值不波及）＝夹具隔离直证随 §事实面②逐格核。
   入档结论＝**微档**；错判即红条款未触发申明；攒批枚数账＝不适用（单票）。

## 通道判定登记

直修档不适用逐条核：①无被戳破的失败主张（出厂 false＝P5GATE J-4 甲按设计在场＝非缺陷）；②零新增对外功能面；③需守卫册随修（P-S6 改判＋P1 滚钉）；④属灰度开闸动作非缺陷修复。四枚贴合方向＝**维护票走施工票通道**（沿 DITOUTON/CACHEON 开闸案型逐字）；未达判据转流程变更票重审（架构基线 §17 维护票词条口径）。

**轻量维护准入四判据逐条自证**：
1. 无 API 变更＝申报节 `samecard_gate` 节名与键结构字节级零动＝仅一枚 `value: false→true`；`check_shape` 形状闸零触动（断形状不断面值＝P-S4/S5 现读坐实）；网关对外面（端点闭集／capabilities 键面／报文）零触；
2. 无数据迁移＝开闸零盘上新持＝`_AUX_GATE`（进程内纯 dict）／`_SCG_DEFER`（进程内 dict）零盘上持；归因落账复用现成账 `facade_profile_events.jsonl`（QA-GA-1 禁第二本账＝event=`samecard_gate_defer` 行制已在册 P-6 格钉）；
3. 单域文件集＝comfy_split 插件域申报件一枚＋tests 两册＝单域闭合；
4. 可逆回滚＝回退＝`samecard_gate.value→true→false` 另笔＝申报件字节级回承诺态（LF 态 blob sha 回 `447421e461b93578e62c7bc5cd175762f70e8edb`＝P1 钉随滚回＋P-S6 断言随滚回）＝回退同走 mtime 热读零重启＝判定腿回零挂逐字节现路（P-5a 承诺态面）。

（灰度判据读取＝票内声明字段＝§④本体，不现场裁量；decision-pack 装配核对面沿册。）

## 事实面（当轮逐项现读·禁抄旧数·行号级）

**① 申报件面值现读**：`plugin_declaration.json` :133-135＝`"samecard_gate": { "value": false }`（现读✓＝改值唯一面）；相邻节 `ditout_cache_cap` :130-132／`launch_flags_mirror` :136-140 字节级零动承诺。

**② p5gate 册逐格核（现哈希 6bab9e63·25 格）**：
- **P-S6（:182-184）＝本册唯一改判格**＝`_decl_live`（:90 直读真件 `plugin_declaration.json`）断 `samecard_gate.value is False`＝真件换 true 后此格必红＝**改判为 `is True`**（开闸在册直证）＋格名文案随改（「真件 plugin_declaration.json 出厂 value=false（装载零行为差）」→「真件 plugin_declaration.json 开闸态 value=true（开闸在册直证）」）＋**册头注记随登**（docstring 格子段 :17-18 与 P-S 描述行随登开闸日＝2026-12-19 用户 L2 裁定「同卡互斥必须开」引用＝一行注不重写册头）；
- **P-S1/S2/S3（:151-162）＝夹具臂不翻案**＝`set_switch()`（:127-131）走 `_write_decl()`（:96-105）＝真件副本改节写 FIX_DECL＋`_SCG_SWITCH_CACHE = None` 热读腿直读夹具面＝真件零触；
- **P-S4/S5（:163-180）＝形状闸断形状不断面值＝零触**；
- **P-1/P-2/P-3/P-6/P-8（:237-522 族）＝全夹具驱动（set_switch＋FIX_PROFILE 夹具档案 :63-85）＝零触真件＝不翻案**；P-2 基线承诺态首跑录带＝夹具带内恒等语义零变；
- **P-4 纯度格（:378-390）＝不翻案**＝grep 面＝新码段五具名（samecard_switch_face/_aux_gate_mark/_aux_gate_release/_samecard_gate_conflict/_samecard_gate_note）启停族零命中＝本票**码面零新行**＝该格读数零变；
- **P-5a（:401-408）＝不翻案白纸**＝格内首行 `set_switch(False)`＝夹具申报面垫 false 驱动（非真件值）＝真件换 true 后该格仍走夹具臂＝逐字节现路断言零扰（＝「真件开闸＋夹具垫关」两态隔离直证＝本票邻面零衰变的关键格）；
- 只增不减律＝25 格计数不变（改判非删格）＝G-0 期望 25/0。

**③ parity 册现读（现哈希 19c2d13e）**：P1 钉 :260 `"plugin_declaration.json": ("447421e4…", "M-D")`＝本票滚钉面；P0 目录闭集恰 16（STAGE=4 :438）＝零新文件＝计数不变；P1 其余钉（comfy_gateway b8b8f753／plugin_declaration.py 58c4029a／split_rules 2235a0ee）零触；改后 LF 态 blob sha1 **构造性预演预测值＝`d3ef951c5b1f684e087796dd12289233eeb15bc8`**（起草席现算：`git show HEAD:…` canonical 面 :134 单处 `false→true` 换字面＝替换命中计数现算＝1＝沿 DITOUTON 预测-现算口径＝P1 钉随滚值＝施工落盘后现值现算为准，预测只作票面对注）；raw CRLF 态预测 sha8＝`9fc07738`（len 5935）随注。

**④ 邻册申报面触点逐册核（闭集外零波及论证）**：
- `selftest_registry_consume.py`（52 格）＝R11（:826-840）直读真件只取 `registry_paths` 节＋temp 逐字节副本指真表只读＝`samecard_gate` 面值零依赖（grep samecard 计数＝0）＝**不翻案**；
- `selftest_plugin_registry.py`＝G-C1/G-C2（:364-381）直读真件只取 `contract` 节＋check_shape 形状判定（开闸态形状合法＝P-S4 同款）＝**不翻案**；
- `selftest_termdom_rename.py`（225 格）＝FIX_DECL 夹具（:136）＋真件多处 json 直读均取载体/路由/契约节（grep samecard 计数＝0＋grep gpu_uuid 计数＝0）＝**不翻案**；
- `selftest_switchctrl.py`（23 格）＝FIX_DECL 夹具（:79）＝零触真值＝**不翻案**；
- 起草轮改前基线五册现跑（anaconda 3.11.5）＝p5gate **25/0**＋parity **55/0·P0 恰 16**＋termdom **225/0**＋registry_consume **52/0**＋switchctrl **23/0**；comfyui 3.13.11 现跑＝p5gate 25/0＋parity 55/0＝改前基线在册（两解释器恒等口径沿先例）。

**⑤ 现网在场与热读腿直证**：33700 cmdline 指本仓✓（§票头）＝新码装载态在场＝`samecard_switch_face` 守卫腿居 :3806 在岗；申报件现 mtime_ns＝`1797662508162984600`（12-19 14:41:48＝上次随 P5GATE 载荷滚新值）＝**改值落盘 mtime_ns 必滚**＝下一守卫拍 ≤5s 读真；账本现成账尾三行＝`plugin_declaration_drift` 旧码期野键归因（ts≤14:41:48＝早于 33700 起动＝旧宿主 45900 期遗留面＝新码装载后白名单已含该三键＝不再复现＝登记级非缺陷沿 P5GATE 收口观察臂口径）＋`samecard_gate_defer` 现账 grep 计数＝**1**（沿 P5GATE/P-6 夹具零触现账＝该 1 命中即野键 drift 行内字符串＝非 defer 事件行＝如实注）。

## ①写域（租约候实例化·三 glob＋回执目）

```
gateway/plugins/comfy_split/plugin_declaration.json
tests/**
.collab/returns/engineer/
```

- 写面闭集（代码+测试）＝**三文件白纸**＝`plugin_declaration.json`＋`tests/selftest_p5gate_samecard.py`＋`tests/selftest_comfy_split_parity.py`；`tests/**` glob 内实际触面＝上述两册（termdom／registry_consume／switchctrl／plugin_registry 四册禁触＝§④ 不翻案承诺）；
- 禁动面逐项写死＝申报件除 :134 `value: false→true` 一枚字面外**全文件字节级零动**（节名/键结构/相邻节/键序/缩进全零动＝diff 恰一行）；`comfy_gateway.py`（b8b8f753）／`plugin_declaration.py`（58c4029a）／`split_rules.py`（2235a0ee）零入；`workflows/**`／`data/**`／`docs/**`／`config.json` 零入；`.collab/**` 除 `returns/engineer/` 外零入；`.archive/**`／`CHANGELOG.md`／`MANIFEST.md` 零入；链上史件零回改；账本零手写。

## ②施工判据（放行前不施工）

1. **申报件换值（唯一行为面）**＝:134 `"value": false` → `"value": true`＝单行单字面；换行态沿现文件（`core.autocrlf=true`＝入库 LF＝P1 钉按 LF 态现算沿先例）。
2. **p5gate P-S6 改判随滚**＝断言 `is False`→`is True`＋格名文案随改＋`detail` 面 `sec=%s` 保持（读数面零弱化）；**册头注记随登一行**＝开闸日 2026-12-19＋「用户 L2 裁定『同卡互斥必须开』沿 P5GATE 收口 :24 候办兑现」指向注（docstring 内＝不落启停族字面＝P-4 grep 面守住沿 O-2 口径）；其余格零触（§事实面②逐格核白纸）。
3. **parity P1 滚钉**＝:260 `447421e4…`→**施工落盘现值现算**滚登（预测 `d3ef951c…` 命中即注预测-命中沿 DITOUTON 案型）＋随修注一行（承本票号＝rev-SAMEGATEON 口径沿册）；P0 计数恰 16 不变；其余钉零滚。

### 完工判据（机械面·G 系）

- **G-0 两解释器邻面回归恒等**：p5gate **25/0**（P-S6 改判后计数不变）＋parity **55/0·P0 恰 16·P1 新钉绿**＋termdom **225/0**＋registry_consume **52/0**＋switchctrl **23/0**＝anaconda 3.11.5＋comfyui 3.13.11 读数恒等（命令＝`python -B tests/selftest_<册名>.py`；期望末行 `RESULT: N passed, 0 failed`）；
- **G-1 申报件现读三面**：`json.load` 现读 `samecard_gate.value is True`＋`plugin_declaration.check_shape(现读件)` **直跑返回 `[]`**（形状闸过＝现跑命令随回执）＋diff 面恰一行 :134 字面（`git diff -U0 | grep -c '^@@'`＝1 且落 :133-135 邻域）；
- **G-2 现网生效直证（零重启）**＝四枚并列：①申报件 mtime_ns 滚新直证（现值 `1797662508162984600`→改后现读现算随登＝守卫必然失效重读）；②`/capabilities` 200 在场（起草轮现跑＝200/len 4243 在册＝回执复跑）；③pid 33700 StartTime 恒等＝`2026-12-19 16:47:26`（＝改值过程零进程动作）；④现成账 `data/comfy-split-leg/facade_profile_events.jsonl` 尾行零新 `samecard_gate_defer` 事件行＝**属预期**（现窗同卡对＝1101 D 段居 4090、Pro5000 上无 D 段宿主＝闸在而无对＝可达面窄＝沿 P5GATE 收口 :24「现窗射程窄如实」口径如实登＝不硬造触发不承诺收益）；
- **G-3 禁重启硬门**＝现网 pid 五值 StartTime 窗首窗尾恒等＝门面 **33700**（`2026-12-19 16:47:26`＝新基线沿今日账本笔）＋ComfyUI 四宿主 `60096`（1101/4090＝`2026-12-15 14:06:12`）／`46504`（2001＝`2026-12-18 10:56:22`）／`61160`（3001＝`2026-12-18 10:56:22`）／`53688`（8787＝`2026-12-16 03:37:48`）＋端口归属恒等（8080→33700／1101→60096／2001→46504／3001→61160／8787→53688）＝回执零重启动作（PowerShell `Get-Process -Id 33700,60096,46504,61160,53688 | Select Id,StartTime`）；
- **G-4 话术红线＋码面纯度**：「结果缓存」零命中沿册（回执与登记面零正面表述沿 CACHEON/DITOUTON G-T4 承接口径＝命中率不承诺）＋p5gate P-4 启停族零命中复跑绿（本票码面**零新行**＝申报值一枚＋测试断言随滚＝无新码段可 grep＝读数零变直证）。

## ③生效面界定（冻结名册注＋射程界定白纸）

- **现效面定性白纸（不入换码冻结名册）**：申报件开关值属**现效面**＝判定腿码已装载（33700 新码在场）＋值走 mtime 热读腿＝改值落盘即生效不需换码窗＝**非码载荷**＝不入九笔冻结名册滚更（区别于 P5GATE/P5GATE-O1＝码载荷入册候换码）＝如实界定沿 CACHEON/DITOUTON 开闸不冻结口径；
- **生效时点**＝改值落盘→守卫拍 ≤5s 读真（沿 :3809 现读形制）＝回执带生效窗直证（G-2 四枚）；
- **射程界定白纸**：本票仅取**工顺延闸开闸**＝samecard_gate 语义沿 P5GATE 票面（同 uuid D lane 取工前判定＝同卡对 aux 活跃→不 pop 顺延＝队头零扰动）；**T×V 同卡并行不纳闸**＝拆段流水设计面沿宣（P-3 格语义＝aux×aux 非互斥＝开闸不改）；**LLM×D 段安置级共存禁＝用户新裁定另案**——边界＝只禁 LLM 类实例×DiT/主生成段宿主同卡；处置＝拉起腿拒拉起＋具名日志；落点＝看护侧 watchdog 拉起腿＋安置面＝**另票**＝本票零涉零预支（白纸登记候办不混账）；
- **开闸≠收益承诺**：现窗可达面窄如实登（G-2④）＝开闸后 defer/resume 读数归观察臂另腿登记面（沿 P5GATE 收口观察臂口径）。

## ④灰度／回退判据（票内声明字段·不现场裁量）

- 开闸即灰度起点：闸体保守向＝只多顺延不误放行（P5GATE O-1 定性沿册）＋O-1 滞留面已由 P5GATE-O1 卸记无条件化销案＝开窗前置防御闭合；
- 回退＝`samecard_gate.value→false` **另笔**＝申报件字节级回承诺态（LF 态 blob sha 回 `447421e461b93578e62c7bc5cd175762f70e8edb`＝P1 钉随滚回＋P-S6 断言随滚回＝回退后该格对 false 值复绿直证）＝同走 mtime 热读零重启＝判定腿回零挂＝逐字节现路（P-5a 承诺态语义）；
- 回退不需额外动作＝随下次换值笔兑现＝不承诺现效时点；灰度手段归主理排程段自决不呈拍沿册。

## ⑤排程与候裁清单（起草席不自拍）

- 排程＝候排（不堵在途链）；放行窗＝主理放行拍（开闸决策层输入＝用户 L2 白纸已给＝手段类归主理自决不呈拍沿 CACHEON 收口条款）；
- **候裁清单＝无**——开闸＝用户已裁（L2 直拍白纸入票头）；面值目标唯一（true）；cap/其余节零动＝无待裁参数；P-S6 改判落点唯一（真件值断言）＝白纸直陈不硬列候裁；
- 候处置类登记＝无此类登记＝写无。

## 票尾注（登记义务随票）

- 编号五路自查读数（当轮现跑 2026-12-19T17:0x）＝`ls .collab/tickets/ .collab/tickets/drafts/ | grep -i SAMEGATE`＝零命中；`grep -rl SAMEGATE .collab/`＝零命中；`git grep -l SAMEGATE`＝零命中；`git log --all --grep=TK-OPS-SAMEGATE`＝零命中；`grep -c TK-OPS-SAMEGATE .collab/ledger/states.json`＝**0**；`MANIFEST.md`/`CHANGELOG.md` 计数＝0/0；`docs/` grep＝零命中＝**票号可用**；
- countersign 复算＝`39d234767ab0d598`（含顺位后缀）／`4b308cbcf7a87af0`（族体）＝现算值与票头呈报值字面等；
- 改前基线五册读数＋comfyui 两册读数＋申报件现值/mtime/size＋预测 blob sha1 三面＝§事实面③④⑤＝起草轮现跑在册；
- 预检读数行随尾注（落笔当轮 sentcheck 现跑值随 SendMessage 报主理，见回报件）；
- 租约＝本票 draft 落盘笔零代码写域＝租约申请不适用（架构席 drafts 写域居席位卡写域行沿 OBSFIX／NEEDLE／SETPATH／P5GATE-O1 先例）；施工租约呈形＝§① 三 glob 候主理转正后经 B2 `lease-issuer.py` 实例化（架构席签注唯一生产权沿册）；
- 起草席零 git 写零账本零状态机＝draft 落盘即止；开票笔／转正搬桶／MANIFEST 随滚＝归主理走账另腿；受控查证申报＝本窗外部仓检索＝**零**（全部现读面居本仓＝票面/收口/码面/守卫册/现网进程只读＝锚点定位级＝无自选取证）；同席多实例核查＝本窗单实例（沿席位守则）；临时工作物＝本窗零落盘＝`.scratch/` 零产出（预测哈希系内存构造性演算未落盘＝如实注）。

（维护票·微档 draft v1·完·候票前复核＋候转正搬桶——开闸授权＝用户 L2 直拍在册·候裁清单＝无·现效面不入冻结名册·LLM×D 安置级共存禁另案白纸）

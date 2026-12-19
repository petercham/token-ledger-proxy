# QA 票前复核判词回执 · TK-FEAT-LLMCOCAP-20261219-1（LLM×D 段宿主同卡互斥·看护侧拉起腿硬禁闸·功能票·标准档）

- 复核席＝QA 票前复核窗（沈得严席位·qa-llmcocap-pre）·当轮现读现跑（HEAD＝`16a5af1`＝票面开端读数 ANCHOR `30670c3`＋唯一间隔笔＝开票转正笔＝码面/数据面零漂移＝ANCHOR 未过期）
- 复核对象＝`.collab/tickets/TK-FEAT-LLMCOCAP-20261219-1-llm-dit-card-exclusion.md`（130 行·certutil sha256 现算＝`3acdcbdb77167eaf1f292251fcc563b501e81b67e6ae015b8046f3ab235a9986`＝派工令钉值 `3acdcbdb…` 字面等 ✓／`git hash-object`＝`b3c6cc9352fb832b655c3eb3f17531ae571ca4f5`）
- 需求面值真源对照＝`.collab/decisions/DECISIONS.md` `DEC-HOST-2026-12-19-SAMEGATE-ADJ`（:975 节题＋:977 开闸授权 17:04:14／:978 语义纠偏注①／:979 安置级共存禁三字段＝现读在册＝票面照誊忠实 ✓）
- 纪律自报＝全程只读＋只读现跑（netstat／nvidia-smi／tasklist／两册 selftest／sentcheck／grep 族／JSON 现读全部本窗现跑现算＝不采信任何回执读数）；唯一落盘物＝本件（`.collab/audits/`＝席位写域行）；零 git 写、零账本、零状态机、零改票面与任何施工面；不 push。

## 总结论

**红 0 · 黄 1 · 绿放行（一枚黄＝施工入场前票面随修必带）＋观察 4 枚（不阻断）**

- 红计数＝0
- 黄计数＝1（Y1＝修法建议见下）
- 绿计数＝16（G-1…G-16）
- 观察计数＝4（O1…O4）
- 一句话结论＝**可开票**（票已 16a5af1 转正＝Y1 随修＝rev-2 案型＝归起草席修票权·施工入场票链前落字即可）

## 黄（放行·施工入场前票面随修必带）

- **Y1 F-1 臂四判据与裁定一插桩形制存在一枚接缝**＝裁定一白纸插桩落位＝`:815` 冷却已过块内、`GUARD DOWN…relaunch` 日志行之前**无条件插入判定**，`card_exclusion_block` 的 join 缺位/D 段位过滤在**函数体内**（返回 `(False, None)`）；现码直证＝`:815` 块居 `guard_cycle` 服务循环内对**全部守项**（含 `family llm` 条目）执行＝按裁定一形制，LLM 守项 port down 进拉起块时 `card_exclusion_block` **必被调用一次**（8787 不在 gateway_profile hosts/layouts＝join 缺位臂→返回 `(False,None)`＋按裁定二还会打 `no profile host for port <p> (card exclusion skipped)` 节流行）。而 F-1 臂四写「LLM 条目 port down＝`card_exclusion_block` **调用计数＝0**」＝按现票面施工该臂必红；连带 F-3 臂四「日志行序列对拍恒等」也被该 skipped 新行破坏＝且该行为与臂四「照常拉起沿现路」＋「反向不落码白纸」话术有噪音差（LLM 拉起路径新增归因行）。**随修建议（推荐枝 a）**＝裁定一插桩行补一句钉死前置过滤＝「插桩点对 `family == "llm"` 守项直接跳过判定（＝反向不落码白纸在插桩点本体直证·`card_exclusion_block` 零调用零日志）」＝臂四/F-3 期望原样保住＝改动全在写域声明内；枝 b＝臂四改判「调用计数 ≥1 但返回值 `(False,None)`＋`llm_resident_on` 调用计数＝0」＝则 F-3 臂四日志对拍须随允 skipped 新行＝两处连改＝不推荐。

## 绿（逐枚·当轮现读／现跑对钉）

- **G-1 票面完整性＋哈希对钉**＝票头登记区／三问三答／① 目标＋射程界定结论三行／裁定一~四／② 规格＋禁动面／③ 验收 F-1~F-5＋G-4／④ 边界约束／租约段／状态机串行闸注／候裁单列 J-1＝逐节在场；130 行＋sha256 `3acdcbdb…` ✓。
- **G-2 链面零漂移＋编号无重复占号**＝`30670c3..HEAD` 间隔笔＝恰一枚 `16a5af1`〔LLMCOCAP开票转正〕（仅票面 130 行 insert＝代码/档案面零动＝ANCHOR 起草轮读数在本窗全部复现成立）；五路复跑：tickets＝恰一枚／drafts＝零／DECISIONS＝零 LLMCOCAP 直笔（缘起＝SAMEGATE-ADJ 笔在册）／ledger.jsonl＝恰开票派发 :323／states.json＝恰一键 state=1／`git log --all --grep=LLMCOCAP`＝恰 16a5af1＝MANIFEST/CHANGELOG/docs＝零＝占号面＝预期族无重复 ✓。
- **G-3 config.json guard_services 三枚面值全等**＝`llm-basalt`（8787·family llm·enabled **1**·launch＝`C:\Work\LLM\Basalt\start-basalt.bat` ✓）／`llm-strata`（8787·enabled **0** ✓）／`comfy-1001`（1001·family comfyui·role **dit**·enabled **0**·model 含「Pro5000；LLM 下岗后上岗」逐字 ✓）。
- **G-4 plugin_declaration `guard_entries` 三枚面值全等**＝comfy-A（1101·role D·enabled 1）／comfy-B（2001·role T·enabled 1）／comfy-V6（3001·role V·enabled 1）✓。
- **G-5 gateway_profile.json 档案面值全等**＝hosts A `["D"]`→`GPU-32e1a01e…`／B `["T"]`→`GPU-885ea2f3…`／V6 `["V"]`→`GPU-885ea2f3…`；`layouts.surge`＝A（字符串引用）＋C dict `["D","T","V"]`→`GPU-885ea2f3…`＋`surge_gate`（PRO 5000·vram_free_above_gb 50.0）＝「段位标注＋gpu_uuid 现成＝零新档案零新键」主张直证 ✓；`profile.py:137` 引用命中＝`layout()`（def :136·:137 即引文所述语义 docstring「surge 里字符串项引用 hosts 表，dict 项为覆盖新增宿主」逐字对位 ✓＝只读参照不 import 形制可行）。
- **G-6 watchdog 行锚批核全中**＝blob 现算 `f1c67ed44d6fbbbd…`＝票钉 `f1c67ed4` ✓＋1275 行 ✓；`guard_cycle` def :710 ✓；拉起块 :815-828（:815 冷却条件行＋:816 `GUARD DOWN…relaunch` 行＋:820 `launch_guarded` 执行点＋:825/:826 置 `last_launch`/`gens`）逐行 ✓；`launch_guarded` def :636 ✓；`_due` :702＋dep :782（120）/alive :798（60）/tgt :810（300）三先例档 ✓；`apply_type_gate` :981 ✓；`_validate_guard_item` :344 ✓；`LOG_PATH`＝`logs/ledger-watchdog.log` 恰 :101 ✓。
- **G-7 前置拍单点插入可执行性直证**＝全文件 `launch_guarded` **唯一调用点＝:820**（grep 现跑＝def :636＋调用 :820 两枚）＝拉起腿唯一执行点白纸成立；`blocked→continue` 语义在现码结构下不触 `st["last_launch"]`/`gens`（:825/:826 在插入点之后）＝「不消耗冷却不推代际＝节律顺延」与现码兼容 ✓；`watchdog_interval_s`＝config 现值 5 ✓。
- **G-8 selftest_watchdog 先例在册**＝blob 现算 `2ee67ed0bb95cce1…`＝票钉 `2ee67ed0` ✓；假端口族现读 :25-27 `PORT=19080`/`EPORT=19090`/`LOCK=43976` 面值全等 ✓；夹具既有 `importlib` 装载 watchdog（:108）＋`--cycles` 真身短跑先例（:718/:810）＋`--launch-cmd` 覆盖＝F-1 桩面（monkeypatch `launch_guarded`/`llm_resident_on`＋计数桩）形制现成可落 ✓。
- **G-9 T4 AST 钉相容性直证**＝`selftest_watch_guard_contract.py` 现读 T4＝import roots ⊆ stdlib ∪ {paths}＋**import-node count == 18 硬钉**（ANCHOR cc342d7 基线）；裁定三随件所需 `os`/`json`/`subprocess` 全已在现 import 面（:84-93 现读）＋`nvidia-smi` 经 subprocess＝**零新 import 语句可满足**＝「零新 import 源」＋「该册零随修＝T1/T4 天然绿」成立 ✓。
- **G-10 现网对拍十值全等（起草轮读数复现）**＝netstat：8080→33700／8787→53688／1101→60096／2001→46504／3001→61160 五枚 pid 字面等＋**1001 未 LISTEN** ✓；`nvidia-smi --query-compute-apps`＝48596 `basalt.exe`＋61368 `basalt-vision.exe`→`GPU-885ea2f3`、46504/61160→`GPU-885ea2f3`、60096→`GPU-32e1a01e` 五行全等 ✓；watchdog＝pid 12956（`.venv\Scripts\python.exe`）＋12752（`anaconda3\python.exe`）同起 **12-15 17:02:58** ✓；＝「D@4090×LLM@Pro5000＝现窗零触发面」直证 ✓。
- **G-11 DECISIONS 真源引用忠实**＝`DEC-HOST-2026-12-19-SAMEGATE-ADJ` 现读 :975-980 在册＝:977 开闸 L2 直拍＋热读现效 17:04:14／:978 语义纠偏注①（LLM×DiT 根本不允许同卡共存＝安置/拉起层非取工排队层）／:979 三字段（禁面边界·处置拒拉起＋具名日志不挪卡不告警·落点拉起腿＋安置面＋数据源现成零新档案）＝票 §① 照誊零另创方向 ✓。
- **G-12 两闸分账主张成立**＝`samecard_gate.value` 现读＝**true**＋plugin_declaration mtime＝**2026-12-19 17:04:14**（票面「17:04:14 起热读现效」字面等）；码面 `samecard_switch_face` :3806／`_samecard_gate_conflict` :3879／`_samecard_gate_note` :3910 全居票面所述 :3796-3970 区段＝写域外零触主张可核；§④「两闸分账互不替」＋「收口话术禁『本闸替代顺延闸』」白纸在位 ✓。
- **G-13 反向腿登记级界定如实直证**＝`_validate_guard_item` 返回键现数＝17 键（name/port/cmd/cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model/windowless）＝**闭集无 `gpu_uuid` 键** ✓；gateway_profile.json hosts/layouts 仅登记 comfy 宿主（零 LLM 行）✓；`C:\Work\LLM\Basalt\start-basalt.bat` 现读零设备钉（grep `CUDA_VISIBLE|device`＝零命中）✓＝「watchdog 无从先知 LLM 落卡＝反向禁面归安置纪律＝登记级不硬造判定腿」定性成立非漏裁。
- **G-14 基线两册现跑恒等绿**＝`selftest_watch_guard_contract.py`＝**22 passed 0 failed**＋`selftest_watchdog.py`＝**70 passed 0 failed**（现值入册＝F-3「与既有码夹具对拍恒等」锚定基线）。
- **G-15 话术红线哨兵过**＝sentcheck 现跑＝exit 0·BLOCK 0·NOTE 7·用词面命中 1（判词＝词表过渡档）·查重 0/0＝预检绿；「杜绝」仅现于 §④ 自禁行（话术禁令本体）＝票内零违禁话术；§④「可达面窄如实登＋收益不承诺」白纸在位 ✓。
- **G-16 候裁与生效边界自洽**＝J-1 单枚呈裁不自拍白纸在位；转正笔 `16a5af1` 落字「J-1 主理自决采甲＝随码常驻无开关＝L1 知情入账」与 §④「无开闸动作」＋灰度判据「装载时点本身＝四段部署＋人类闸」自洽；换码装载＝现网双 watchdog 装载窗＝L2 专属＝本票只落盘不现效＝生效边界重申在位 ✓。

## 观察（不阻断·随票链处置）

- **O1 状态行措辞漂移**＝票头 :3 仍写 `draft`＋票尾「候票前复核＋租约候主理排程」，而票已在正式桶 `.collab/tickets/`＋states 键 state=1（派发）＝与 P5GATE 转正后票头仍留 draft 同形制＝沿册观察级＝不损判定。
- **O2 行锚区间精度**＝「两层契约装载面 :463-563」：合并腿三函数（`read_declared_guard_groups` :491／`merge_declared_guard_entries` :530／`read_guard_roster` :556）在区间内 ✓，但顶层装载腿 `read_guard_services` def＝:428 在区间外（:463 起＝合并契约注释块中段）＝区间覆盖「合并面」未含「顶层装载面」＝引用精度观察级＝零判定损失（两函数均居禁动白名单点名列表＝零触主张仍全核）。
- **O3 F-5 pid 恒等格时敏性**＝五业务端口 pid＋watchdog pid 恒等＝验收当拍现读形制有效，但窗口拉长遇任何人工重启即假红＝建议验收窗贴近合入当拍跑（票面已写「QA 验收当拍现读」＝基本自护＝登记级注记）。
- **O4 J-1 落裁登记面精度**＝J-1 采甲读数现仅见转正笔 commit 字面（「主理自决采甲…L1 知情入账」），DECISIONS/账本零独立落裁笔（P5GATE 四枚案型有独立落裁节）＝L1 自决沿新裁纪律不强制 DECISIONS 笔＝登记面精度观察＝归主理走账腿随登。

## 基线旁证现跑（当轮）

- 工作区＝`git status --porcelain` 全净（票面已随 16a5af1 入链）＝与票头开端读数纪律一致。
- states.json 键面：P5GATE/SAMEGATE-ON/P5GATE-O1/VISQUERY 完结态在册＝票面「前置票全完结态」主张复现 ✓；LLMCOCAP＝state 1 ✓。

## 席位申报

- 本席全程只读复核＋只读现跑；唯一落盘物＝本判词件；判词归签字席＝本件为票前复核输入件；rev-2 随修落字归起草席（修票权席）＝随修核对与租约签注归主理链。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 :32 同口径先例句式）。
- 判词件落位＝`.collab/audits/`（派工令指定）；不 commit＝随回执入仓由后续笔带（沿 P5GATE 先例）。

## 复核窗现跑证据清单（命令＋读数）

1. `certutil -hashfile <票面> SHA256`＝`3acdcbdb77167eaf…` ✓／`git hash-object`＝`b3c6cc93…`／`grep -c ""`＝130 行 ✓
2. `git rev-parse --short HEAD`＝`16a5af1`；`git log 30670c3..HEAD`＝恰一枚转正笔（--stat＝票面 130 insert 唯一文件）；`git status --porcelain`＝净
3. `git hash-object gateway/ledger_watchdog.py tests/selftest_watchdog.py`＝`f1c67ed4…`／`2ee67ed0…`（票钉字面等）＋1275/873 行
4. config.json／plugin_declaration.json／gateway_profile.json JSON 现读＝G-3/G-4/G-5 面值逐枚
5. 行锚批核现读＝watchdog :101/:344/:428/:491/:530/:556/:636/:702/:710/:782/:798/:810/:815-828/:981＋profile.py :136/:137/:145＋comfy_gateway :3806/:3879/:3910＋DECISIONS :975-980 全部命中
6. `netstat -ano`＝五端口 pid＋1001 缺席 ✓；`nvidia-smi --query-compute-apps`＝五行在场 ✓；`tasklist`＋`Get-Process`＝12956(.venv)/12752(anaconda) 起 12-15 17:02:58 ✓；plugin_declaration mtime＝2026-12-19 17:04:14 ✓
7. 两册基线现跑＝contract 22/0·watchdog 70/0 ✓
8. `sentcheck.py --target <票面>`＝exit 0·BLOCK 0·NOTE 7·命中 1·查重 0/0 ✓
9. 五路 grep LLMCOCAP＝tickets 恰一枚＋ledger :323＋states 一键＋commit 一枚＝占号面自洽
10. `start-basalt.bat` 现读＋grep 设备钉零命中＝反向腿不可判定性直证

（票前复核判词完·红0黄1绿放行随修一枚＋观察4·可开票＝Y1 随修归 rev-2·判词件自哈希见回执）

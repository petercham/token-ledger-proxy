# TK-FEAT-LLMCOCAP-20261219-1 · 架构PRD接收签（节点1）· 2026-12-19

- 席位＝架构席（arch-llmcocap-sig·起草席同票续窗）；签种＝节点1「架构PRD接收签」（需求面值接收确认·节点1→2 三签之二）；形制真源＝`.collab/architect/2026-12-19-P5GATE-架构PRD接收签-v1.md`（沿其判据清单结构）。
- 性质白纸＝本签＝节点1 签面实体（正向签＝非追签）：状态机现值＝**state 1**（`.collab/ledger/states.json` 本窗现读＝34 键·`TK-FEAT-LLMCOCAP-20261219-1`＝{state:1, ticket_type:"功能"}）；establish 笔＝ledger :323 `ticket_established` hash `66136656…`（seq 323·actor＝state-transition.py 形制）＋ledger :324 `host_ledger`（票前复核入链＋rev-2 已派起草席随修＋J-1 落裁注）现读在岗＝1→2 迁移未发生＝本签＝该迁移签字集合的架构侧签字输入之一，落件即在岗、迁移登记必经主理 `state-transition.py` 走账。
- 开窗锚＝HEAD `e7f1476`（本窗实跑 `git rev-parse --short HEAD`）；`git status --porcelain` 现读＝`?? .collab/product/2026-12-19-LLMCOCAP-产品交付签-v1.md`（产品席签件disk在岗未入链＝归主理入链腿）其余全净；`git log 30670c3..HEAD`＝恰两枚（`16a5af1` 转正笔＋`e7f1476` 复核入链＋rev-2 笔）＝`git diff --name-only 30670c3..HEAD`＝判词件＋票面两文件＝**码面/数据面零漂移**＝票引现值全部仍有效。
- 写域＝仅 `.collab/architect/` 本一枚新签件；票面／代码域／租约／账本／audits／DECISIONS／`data/**` 只读零写；git 零操作（不 add 不 commit，沿主理指令）；零状态机（节点迁移待 state-transition.py 走账＝席位纪律「状态变更必经脚本」）。
- 引用件 sha 指针（本窗现读实算 sha256 前 8）：
  - 票面 `.collab/tickets/TK-FEAT-LLMCOCAP-20261219-1-llm-dit-card-exclusion.md`（rev-2 定版·150 行 `wc -l` 现跑）＝sha256 `0da6d432a6fcf35c…`（＝派工令面值 `0da6d432…` 字面等✓）／`git hash-object`＝`039c37fe…`；
  - 票面 append-only 两层直证：前 130 行（rev-1 面全量）重建现算＝`3acdcbdb…`（＝判词登记 rev-1 面值／产品交付签 §〇 表所载值字面等✓）＝v1/rev-1→rev-2 零回改机械直证本窗再现；
  - QA 票前复核判词 `.collab/audits/票前复核-TK-FEAT-LLMCOCAP-20261219-1.md`＝`21193cda…`（＝判词自钉／rev-2 节引用值字面等✓＝派工令面值吻合）；
  - 产品交付签 `.collab/product/2026-12-19-LLMCOCAP-产品交付签-v1.md`＝`981cff2e…`（＝派工令面值吻合＝节点1 产品侧签已在场＝三签之二在本窗齐）；
  - DECISIONS `.collab/decisions/DECISIONS.md`＝整件 `879f2b92d04fa826`（＝产品交付签 §〇 表所载窗值恒等＝本窗再加一度）＝DEC-HOST-2026-12-19-SAMEGATE-ADJ 节题 :975 现读命中（:977-980 射程）；
  - 码面 blob 重算＝`gateway/ledger_watchdog.py` `f1c67ed4…`（1275 行）／`tests/selftest_watchdog.py` `2ee67ed0…`（873 行）＝票 §② 钉值字面等✓。
- 租约状态如实登记＝`leases.jsonl` 现读 77 行＝`LLMCOCAP` 键**零命中**＝本票租约**未实例化**（＝票尾「租约候主理排程后经 B2 lease-issuer 实例化」申明一致＝与 P5GATE 签窗租约已在场不同＝本票签窗薄一格如实呈）＝签面不候租约＝租约实例化归主理排程腿。
- claim 登记表引用申报＝本签零引用 claim 登记表实例件（主张面全指票面在册件＋DECISIONS／ledger／states／leases 在册笔＋仓内现读）＝投递前对账槽行义务不适用＝如实申报沿票头 :32 申明（REFWIRE／REGCONSUME／CONDENSEG／CONDCACHE／REFLATENT／DITOUT／VISQUERY／P5GATE 先例句式）。

## 判据清单与逐项核对（需求面值接收）

1. **需求面值原文入册在场（本窗现读对位）**：
   - **DEC-HOST-2026-12-19-SAMEGATE-ADJ 三字段**＝DECISIONS :975 节题现读命中＋:977 开闸授权（L2 用户直拍「同卡互斥必须开」＝热读现效 17:04:14）＋:978 语义纠偏注①（「同卡互斥」非取工顺延语义之全＝**LLM 类型实例与 DiT/主生成段实例根本不允许同卡共存**＝安置/拉起层互斥非取工排队层）＋注②（段位归属纠偏＝D 段宿主居 4090、Pro5000＝LLM＋T＋V＝现网不违本裁定＝判断前缀词降级禁令）＋:979 安置级共存禁裁定三字段（禁面边界／处置＝拒拉起＋具名日志不挪卡不告警扩面／落点＝看护侧拉起腿＋安置面）＝本窗逐节现读✓；
   - **面值↔票面 §① 照誊对位**：三字段逐句对位票面 §① 1-3 款（禁面边界四类排除式白字点名＝T/VAE×LLM 不禁／T×V 不禁／D×T×V 同宿主 surge C 不禁／非 D 段新宿主零判定）＋§① 落点二分承接（正向腿落码＋反向腿登记级＝与裁定「拉起腿＋安置面」二分同形）＝**零夹带零缩水接收✓**；票头 :28 威胁实例背书＝:978 注①照引在册✓；
   - **产品交付签 `981cff2e` 在场引用（不重开）**＝节点1 产品侧签字输入已在岗（§一 核对结论＝一致·签·条件清单空）；其**范围意见十条**（§一-4＝不挪卡／不杀在场者／不告警扩面／反向不落码／无开闸动作／零触 samecard_gate 现效码面／零新档案零新键／不处置已在场共存／族名单外不识／不动 enabled 现值／不做域级统一治理）＝与本票 §② 禁动面＋§④ 边界约束逐枚同格＝本架构签接收该范围白纸不重开；**1001 候位注**（§一-5＝开 1001 指 Pro5000＝D 段宿主入射程＝届时 basalt 在场则拉起被拒＝安置决策归用户 L2 另腿＝本票零触 enabled 现值）＝产品面注在册不重开。

2. **J-1 采甲接收＝L1 主理自决＝知情注记随签登不重开**：开关形制候裁已落**甲案（随码常驻无开关）**＝落裁在场三链现读＝①转正笔 `16a5af1` commit 字面「J-1主理自决采甲随码无开关L1知情入账」命中✓②ledger :324 host_ledger 落裁注在册✓③票 rev-2 O4 登记级只记采甲事实不补裁✓＝落裁性质＝L1 技术层主理自决＋用户仅收知情播报（沿 P5GATE-CLOSE-ADJ 新裁纪律＝DECISIONS :974 案型在册）＝**本签只接收该事实不重开落裁**；乙案代价面（写域扩 plugin_declaration 两枚＋装载腿＋「关＝禁面失效」三态）＝票候裁单列如实呈已废＝随裁面 F-1/F-3 装钉无开关臂＋§④「无开闸动作」行接收✓；灰度载体＝换码装载时点本身（四段部署＋人类闸＝L2 专属）＋判据机械面 F-3/F-1＝具名声明在位（decision-pack 拒出无声明包口径可过）✓。

3. **技术面确认·正向腿落点（架构席核判＝插桩结构现读直证）**：
   - `:815` 拉起块本窗 sed 现读＝`if st["last_launch"] is None or now - st["last_launch"] >= cd:` **恰在 :815**（行锚真）→ `GUARD DOWN…-> relaunch` 日志行 → `launch_guarded`(:636 def 现读命中) → `st["last_launch"] = now`＋`gens` 置位在 launch 之后＝裁定一「前置拍插于日志行之前＋blocked＝`continue`＝不置 last_launch 不动 gens＝不消耗冷却不推代际＝下一 cycle（interval 5s 现读）自然重试」**结构兼容直证✓**；
   - rev-2 插桩补钉＝采判词 Y1 推荐枝 a 照落（`family == "llm"` 守项在插桩点直接跳过＝反向不落码白纸在插桩行本体直证＝`card_exclusion_block` 调用计数＝0＋零日志新增行）＝F-1 臂四与 F-3 臂四期望零改＝**Y1 销案面接收✓**（判词 Y1 接缝分析＝`:815` 块对全部守项执行＝按原形制 LLM 条目必触发一次＝补钉后消除＝本窗沿判词在册不复判）；
   - 三具名随件（`split_profile_face`／`llm_resident_on`／`card_exclusion_block`）落点＝ledger_watchdog.py 内 stdlib∪{paths} 依赖面＝`tests/selftest_watch_guard_contract.py` **T4 AST 零 gateway import 钉本窗现读在岗**（:15/:152/:164 命中＝零新 import 源主张有随码钉背书）✓。

4. **技术面确认·数据源零新档案＋两闸分账＋反向腿登记级（三证面）**：
   - **数据源零新档案**＝`data/comfy-split-leg/gateway_profile.json` JSON 现读＝hosts A `["D"]`→`GPU-32e1a01e…`／B `["T"]`→`GPU-885ea2f3…`／V6 `["V"]`→`GPU-885ea2f3…`＋`layouts.surge`＝A 字符串引用＋C dict `["D","T","V"]`→`GPU-885ea2f3…`＋`surge_gate` 在位＝段位标注＋gpu_uuid 现成＝**零新档案零新键接收✓**（judgment G-5 同判在册）；精度注（登记级不损判定）＝hosts 条目无独立 `port` 键＝join 键＝`url`（`http://127.0.0.1:1101`/`:1001`）解析端口＋layouts 展开沿 `profile.py` `layout()` def :136/:137 语义（判词在册＝只读参照不 import＝T4 钉兼容）＝施工读腿细节＝票「port→(services,gpu_uuid) join 表」语义可达；
   - **两闸分账**＝`samecard_gate` 附挂节现读＝`{"value": true}`＋plugin_declaration mtime＝**2026-12-19 17:04:14**＝顺延闸开闸现效直证在岗（comfy_gateway.py :3796-3970 区段注释现读＝该闸码面在本票写域外＝`gateway/plugins/comfy_split/**` 在 deny 点名）＝本票看护拉起层闸与取工顺延层闸**两闸分账互不替**白纸接收＝收口话术禁「本闸替代顺延闸」在位✓；
   - **反向腿登记级**＝三据本窗独立复现＝①`_validate_guard_item`（:344 def 现读）返回键**现数 17 键闭集无 `gpu_uuid`**（name/port/cmd/cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model/windowless＝判词 G-13 计数再现✓）②profile hosts/layouts 仅登记 comfy 宿主零 LLM 行（现读三枚＋surge C 全 comfy）③`start-basalt.bat` 零设备钉（判词 G-13＋产品签 §〇 双证在册＝本席引其在场）＝「watchdog 无从先知 LLM 落卡＝反向禁面归 LLM 侧安置纪律＝登记级不硬造判定腿」定性成立非漏裁接收✓；残余面（已在场不处置＝用户裁「不杀在场者」镜像）登记级随收口转登接收✓。

5. **租约写域闭集确认（签面核＝未实例化态下票内声明面核对）**：
   - path_globs（engineer 臂）四枚＝`gateway/ledger_watchdog.py`（blob `f1c67ed4` 本窗重算恒等）＋`tests/selftest_watchdog.py`（`2ee67ed0` 恒等）两枚沿册＋`.collab/returns/engineer/`＋`.scratch/TK-FEAT-LLMCOCAP-20261219-1/**`＝**watchdog 域沿册＝单件现枚零扩目**＝与 §② 声明闭集逐枚咬合✓；architect 臂＝无（零对表读数勘正件＝本签窗亦零 W-1 面产出）✓；
   - deny_globs 点名面与 §② 禁动面白名单互核＝`gateway/plugins/comfy_split/**`（两闸分账上闸码面）／`config.json`（守项 enabled 现值）／`data/**`（gateway_profile 只读真源）三枚点名＋`config.json.example`／`monitor/**`／`collector_proxy.py`／`keyauth.py`／`docs/**`／三枚 selftest 册（watch_guard_contract＝键闭集零扩 T1 天然绿／p5gate_samecard＝另闸另册／termdom+parity）＝**闭集自洽接收✓**；
   - 在途对位＝leases.jsonl 现读＝`ledger_watchdog.py` 无在途租约＋本票租约未实例化＝**该件零同件写者＝天然互斥闸在岗**（票 §状态机注「再现同件票＝天然互斥」主张现读成立）；现网双 watchdog（12956/12752）＝换码装载窗 L2 专属＝本票链只落盘不现效边界接收✓。

6. **QA 票前复核格接收（判词 `21193cda` 在册）**＝红 0·黄 1（Y1）·**绿放行**（绿 16）＋观察 4（O1~O4 不阻断）；Y1＝rev-2 补钉销案（判据-3 对位✓）；观察四枚处置登记逐枚现读在场＝O1 状态行措辞漂移（转正事实以 `16a5af1`＋states 键 state=1 为证＝append-only 不改写前文＝本签按正式桶＋states 现读认定转正成立）／O2 行锚区间精度（`read_guard_services` def :428 本窗现读命中＝该函数在 §② 禁动白名单＝零触主张全核不受损）／O3 F-5 时敏格转登验收席（现读值见判据-7＝本签不构成验收背书）／O4 J-1 落裁登记面精度（DECISIONS 独立落裁笔归主理段已另行入账＝票面不涉）＝均登记级不阻断✓；append-only 机械直证＝前 130 行重建 `3acdcbdb…` 恒等（本窗再现✓）。

7. **三问可答字段自洽＋禁语红线沿册＋现网零扰动现读**：
   - 三问：①执行点全在仓内＋系统现成 CLI（watchdog 进程内具名纯函数＋仅 D 段宿主拉起前夕一拍 nvidia-smi 只读查询＝正常在岗态零查询）；②状态持有＝**零新盘上状态面**＝mtime 守卫缓存＋判定即拍即用即弃＋归因行落现成 watchdog 日志（`LOG_PATH`＝logs/ledger-watchdog.log :101）＝禁第二本账沿 QA-GA-1；③失效归属＝档案任一变 mtime 自跟／探测失败 fail-open＋节流具名归因（看护生存性优先＝§裁定四白纸）／族名单改册走另票（登记级）＝三答自洽接收✓；
   - 禁语红线沿册＝§④ 自禁「杜绝同卡」（残余面在场＝禁绝对化）／DECISIONS :978 注②「生成宿主」一刀切禁令／禁「本闸替代顺延闸」＝三禁白纸在位接收✓；低频安全向＝收益不承诺白纸接收✓；
   - 现网对拍本窗现跑复现（＝票 :19 十值全中）＝GPU 在场五行（basalt.exe 48596＋basalt-vision.exe 61368→`GPU-885ea2f3`／46504、61160→`GPU-885ea2f3`／60096→`GPU-32e1a01e`）＋端口五枚（8080→33700／8787→53688／1101→60096／2001→46504／3001→61160）＋watchdog pid 12956/12752 在岗＋1001 未 LISTEN＝**现网安置 D@4090×LLM@Pro5000＝本闸现窗零触发面如实登**（可达面窄三例沿票 §④）＝本签不构成 F-5 验收背书（归 QA 验收当拍）。

## 结论

**签＝无条件签**（节点1 需求面值接收无歧义：DEC-HOST-2026-12-19-SAMEGATE-ADJ 三字段＋语义纠偏注①②现读入册与票 §① 照誊零夹带零缩水＋产品交付签 `981cff2e` 在场（范围意见十条＋1001 候位注接收不重开）＋J-1 采甲 L1 主理自决知情入账三链在场不重开＋正向腿 :815 前置拍结构现读兼容＋rev-2 插桩补钉销 Y1＋数据源零新档案 join 现成＋两闸分账 samecard_gate 现效零互替＋反向腿登记级三据复现＋租约写域闭集两枚沿册 deny 点名自洽＋在途零同件写者＋QA 判词 `21193cda` 红0黄1绿放行接收＋append-only 前 130 行重建恒等＋禁语三红线沿册＝候裁面零开放裁点·条件清单＝空）。

## 席位纪律申报

- 本窗零检索外部信息（全部主张挂票面现读＋DECISIONS／ledger／states／leases 只读现读＋config／plugin_declaration／gateway_profile JSON 现读＋码面 def 锚／:815 块／profile hosts sed／JSON 现读＋`nvidia-smi`／`netstat`／`tasklist` 只读现跑＋QA 判词／产品签引用在册）；检索申报＝锚点定位级＋现网对拍只读现跑＝无自选取证；`nvidia-smi` 仅 `--query-compute-apps` 只读子命令（零写参＝G-4 同源自证）；
- 写域＝仅 `.collab/architect/` 本一枚（落笔前现读列举＝LLMCOCAP 架构签件不存在＝新件）；票面／代码域／租约／账本／audits／DECISIONS／`data/**` 零触；git 零操作（不 add 不 commit＝主理统一走账）；零状态机手写；
- claim 投递前对账义务＝本签零引用 claim 登记表实例件＝槽行义务不适用（沿票头 :32 申明）；
- 同席多实例核查＝本窗单实例（沿席位守则）；临时工作物＝本窗零产出＝`.scratch/` 零落位。

（TK-FEAT-LLMCOCAP-20261219-1 架构PRD接收签 v1 · 完）

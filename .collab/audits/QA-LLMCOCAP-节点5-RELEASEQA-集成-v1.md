# QA 节点5 RELEASE-QA 集成签 · TK-FEAT-LLMCOCAP-20261219-1（看护侧 LLM×D 段宿主同卡互斥闸）· 2026-12-19

- 席位＝QA 新鲜窗（qa-llmcocap-n5b＝节点5 集成验收独立窗＝节点4 判词窗 qa-llmcocap-n5 另席另窗＝**不自写自判**＝节点4 判词 `8e48e1a9` 只作引用继承件哈希对拍＋读数在场性抽查，其判词本体零复判零背书加码；本签＝节点5 签字集 RELEASE-QA 集成单签＝沿 P5GATE/DITOUT/VISQUERY 先例体例）
- 开窗锚＝HEAD `d450b54`（〔LLMCOCAP节点4判词〕笔）；`git status --porcelain`＝**空**＝清洁窗（本票链七笔已全入链）；被验发布实体＝载荷笔 `bd22155`（ANCHOR＝节点3 三签笔 `f0938ab`＝链上恰前置·父链现读 `d450b54→bd22155→f0938ab→a2dd19b→859e4bc→e7f1476→16a5af1→30670c3` 逐笔父子恒等）＝**落件窗复测＝HEAD 滚至 `dfad08f`＝窗内滚动补注见末节＝代码面仍零滚＝结论零动摇**
- 红线遵守＝**零改码·零 git 写·零账本·零状态机·零杀启任何现网进程**；受控查证豁免沿册（节点级现读面居本仓＋现网只读查询面＝`nvidia-smi --query-compute-apps` 只读子命令＋`Get-CimInstance` 进程表只读＝G-4 允许面）；唯一落盘物＝本签件；git 零写＝本签件记账归主理收口笔统一入链沿先例
- claim 登记表引用申报（投递前对账义务＝随件登记不静默投递）＝本票链上零引用 claim-commitment-governance claim 登记表实例件（票面 :32＋节点4 判词 :9 同判在册）＝槽行义务不适用＝如实登记于本签件头行
- 白纸申明＝本票票型＝功能（states.json `{"state": 5, "ticket_type": "功能"}` 现读）＝零定级格＝ledger seq 328 `grade_confirm:null`＝本签不入任何定级裁面
- 解释器口径＝**自执行解释器**（anaconda `C:/ProgramData/anaconda3/python.exe` 直跑＝O-QA-1 采甲验收口径登记钉沿派工令）＝本窗 F-5/观察臂＝系统现读面（Get-CimInstance/netstat/nvidia-smi 只读）＋夹具读数件现读在场性抽查＝守卫册全跑读数＝消费节点4 在册值不重跑（节点4＝两自执行解释器 95P/0F 双跑在册）
- 行尾制＝本件 LF（audits 面现制沿 P5GATE 同判）

---

## 签面 · RELEASE-QA 集成签 ＝ **可签（5→6 判定成立·离线判据面＋现网零扰动现读面口径）**

**签声明：LLMCOCAP-20261219-1（看护侧拉起腿同卡互斥硬禁闸＝`guard_cycle` 拉起块前置拍＋`split_profile_face` 档案 join＋`llm_resident_on` 现算探针＋rev-2 插桩行 `family llm` 直跳）发布态集成复核通过——载荷纯插入 775 行零删行、载荷后代码面零笔直证（`git diff bd22155..HEAD`＝恰判词一件）、两码面三方恒等（watchdog `fa045df3`／selftest_watchdog `0f44fca2`＝载荷=HEAD=工作树＝回执申报值字面等）、票面 rev-2 定版三方恒等（`0da6d432` sha256 现算＝派工令钉字面等）、链完整性十枚签件逐节点 commit 核对在场全对拍（见取证一）、§③ F/G 系判据覆盖矩阵对节点4 读数逐项对位＋F-5 类时敏格本窗当拍现读七枚 pid StartTime＋五端口归属＋nvidia-smi 在场集全恒等零增业务进程（见取证三）、回退面＝换码回退唯一臂随四段部署在册——集成面判定成立＝可签 5→6。**（本票 J-1 采甲＝随码常驻无开关＝无开闸动作＝现网生效臂归换码装载窗＝差异如实注见观察节。）

### 取证一 · 链完整性＝各节点签件实体逐节点 commit 在场核对（git ls-tree＋sha256 现算对拍）

| 链节点（commit） | 签件实体（链上在场） | 本窗现算 sha256 前8 | 链上自宣对拍 | 判定 |
|---|---|---|---|---|
| `16a5af1` 开票转正 | 票面转正版 blob `b3c6cc93` | 该版 sha256 `3acdcbdb` | 转正笔 message「票面3acdcbdb」恒等 | ✓ |
| `e7f1476` 票前复核＋rev-2 | 票前复核件 blob `f912cda7`＋票面 rev-2 blob `039c37fe` | 复核 sha256 `21193cda`／票面 sha256 `0da6d432` | 复核自钉 `21193cda`＋派工令钉 `0da6d432` 字面等 | ✓ |
| `859e4bc` 节点1三签 | 产品交付签／架构PRD接收签／QA可验收性签 | `981cff2e`／`0f4c8869`／`535d963d` | 笔 message 三值逐枚恒等 | ✓ |
| `a2dd19b` 节点2两签 | 架构交付签／QA质量属性审计签 | `5edd253f`／`4075ce26` | 笔 message 两值恒等 | ✓ |
| `f0938ab` 节点3三签 | 架构生成签／产品范围签／QA充分性签 | `88deb83e`／`0ee95411`／`a44f569c` | 笔 message 三值恒等（含面值更正 architect:0da6d432 采纳注） | ✓ |
| `bd22155` 节点4载荷 | watchdog blob `fa045df3…`／selftest blob `0f44fca2…`／工程回执 blob `6229aa30…` | 回执 blob 现算 `6229aa306d23…` | 笔 message `f1c67ed4→fa045df3`／`2ee67ed0→0f44fca2` 恒等＝ANCHOR 现钉 `f0938ab` 两 blob＝`f1c67ed4`／`2ee67ed0` 字面等（票 §② 现钉对拍） | ✓ |
| `d450b54` 节点4判词 | 判词件 blob `e17c5840` | sha256 `8e48e1a9a78a…`＝前8 `8e48e1a9` | 派工令钉 `8e48e1a9` 字面等＝判词自宣「哈希链」节票面/回执/码面三值本窗复算全对拍 | ✓ |

＝**票前复核＋节点1 三签＋节点2 两签＋节点3 三签＋节点4 判词＋工程回执＝十枚链上实体逐节点在场、hash 对拍零漂移**（各签判词本体零复判＝引用继承成立不重开）；工程回执 sha256 全值现算 `276eadb2…`＝blob `6229aa30` 与节点4 判词哈希链节在册值恒等✓（其自判读数不采信＝消费面见取证二）。

### 取证二 · §③ 判据覆盖矩阵（对节点4 判词读数逐项对位·消费不重跑）

| §③ 判据 | 节点4 在册读数（消费） | 本窗在场性抽查（不重跑） | 覆盖判定 |
|---|---|---|---|
| F-1 四臂 | 臂一零拉起＋hold 行恰一行＋`last_launch/gens` 不动；臂二日志序对拍恒等；臂三 `probe_calls=0`；臂四 `block_calls=0` | 夹具 log 现读＝`F-1a … zero launch []`／`F-1c … probe_calls=0`／`F-1d … block_calls=0` 字面绿行在 `.scratch/…/selftest_green.log` 在场；插桩行真身现读 `:1044 if svc.get("family") != "llm":`＋blocked=`continue` 居 `st["last_launch"]`/`gens` 置位腿之前＝结构直证 | ✓ |
| F-2 各格 | join miss／档案缺／JSON 坏／surge D 判／mtime 守卫两向／fail-open 三臂＝全 PASS | 转绿 log 95 PASS 行计数现读＝95＝与读数面值恒等；先验红 log 尾 `70 passed, 25 failed`＝先验红形制在册 | ✓ |
| C-1 核销 | 真身三态格＋argv 只读钉＋真身现网直证三态＝核销成立 | 绿 log `C-1 real body` 三格＋argv 格字面在场（`('basalt.exe', 11111)`／False／False） | ✓ |
| F-3 恒等 | 16/16 枚点名臂 AST 体哈希改前后恒等＋非触发面 logseq 对拍恒等＋diff ⊆ §② | `.scratch/…/f3_hash_pre.json` vs `f3_hash_post.json` 本窗 `diff`＝空＝全等直证；载荷 diff＝恰三枚（两码＋回执）⊆ §② 写域现读 | ✓ |
| F-4 一行制 | 240s 在场恰 3 行（120s 节流）＋离场下拍拉起复现＋零新账名目 | 绿 log `F-4 sustained hold 240s -> <=3 lines holds=3 gens={}` 字面在场 | ✓ |
| F-5 现网零扰动 | 节点4 窗七枚 pid＋五端口＋nvidia-smi 五行恒等 | **本窗当拍现读见取证三**（时敏格不复用节点4 值） | ✓ |
| G-4 硬门 | 夹具段 grep 现网端口/taskkill 零命中＋watchdog 只 `--query-compute-apps` 只读 | 本窗复算：selftest `:841-1252` 段 grep 现网端口五值＋taskkill＝exit 1 零命中；watchdog `nvidia-smi` 出现面＝docstring 4＋argv 1＝只读子命令；`-lgc` 类写参零命中 | ✓ |
| 夹具读数件落位 | 八枚居 `.scratch/TK-FEAT-LLMCOCAP-20261219-1/` | `ls` 现读＝八枚在位（f3×4＋hash_named_arms＋logseq_probe_pre＋两 log）＝gitignored（`check-ignore` 直证 `.gitignore:13`） | ✓ |

＝**§③ 全判据覆盖矩阵闭合**＝节点4 通过零退回点结论（`8e48e1a9`）消费成立＋关键读数在场性本窗抽查零缺＝无重开必要零复判。

### 取证三 · F-5 类时敏格＝本窗当拍现读（贴近 5→6 当拍·不复用节点4 值）

- 七枚 pid StartTime 现读（`Get-CimInstance Win32_Process` CreationDate）＝33700（门面 8080）＝**2026-12-19 16:47:26**／12956＋12752（双 watchdog）＝2026-12-15 17:02:58／60096（1101 A/4090）＝2026-12-15 14:06:12／46504（2001 B）＋61160（3001 V6）＝2026-12-18 10:56:22／53688（8787）＝2026-12-16 03:37:48＝**基线七值全恒等＝载荷笔（12-19 18:57:40）后零重启** ✓；
- 五端口→pid 归属现读（netstat LISTENING）＝8080→33700／8787→53688／1101→60096／2001→46504／3001→61160＝恒等 ✓；
- `nvidia-smi --query-compute-apps` 本窗现读＝**恰五行**＝basalt-vision.exe 61368＋basalt.exe 48596＋python 46504＋python 61160（均 `GPU-885ea2f3` Pro5000）＋python 60096（`GPU-32e1a01e` 4090）＝与回执完工值/节点4 值三窗对拍**零增业务进程** ✓；
- 双 watchdog 身份现读（cmdline）＝12956＝仓 `.venv` 解释器／12752＝anaconda 直跑，均居本仓 `gateway/ledger_watchdog.py`＝在岗腿在场 ✓；
- 夹具端口族现读＝19080/19090/43976/19283-19288 零 LISTENING＝`FIXTURE_PORTS_CLEAN` 零僵尸残留（回执 §二 所报 19232 不在场） ✓。

### 取证四 · 状态面/票面/发布面现读

1. **状态面**＝`states.json` 本票 `{"state": 5, "ticket_type": "功能"}`；`ledger.jsonl` 本票链＝seq **323**（`ticket_established`·state 1）→**325**（`1→2`·产品交付签＋架构PRD接收签＋QA可验收性签）→**326**（`2→3`·架构交付签＋QA质量属性审计签）→**327**（`3→4`·架构生成签＋产品范围签＋QA充分性签）→**328**（`4→5`·工程师交付签＋QA审计签·return_type=完成·grade_confirm **null**·actor=state-transition.py）＝prev_hash→hash 逐笔咬合现读（323 hash `66136656`→325 prev 同值 `96d8da64`→`b7f7ab27`→`383444db`→`f78a14af` 与派工令链面值五枚全恒等）；**`5→6`/`6→完结` 尚未在册**＝如实登记＝归主理收口笔走账＝非签面障碍；seq 324＝host_ledger 笔（票前复核入链＋J-1 采甲落裁注）；
2. **租约面**＝leases.jsonl :78 engineer 臂 hash `91e15469…` 在位＝countersign `architect:0da6d432`（＝票面 rev-2 sha256 前8）＝与回执 §〇 申报值恒等 ✓；
3. **票面**＝正式桶 rev-2 blob `039c37fe`＝HEAD=链上＝rev-2 定版后零改直证；转正版 `3acdcbdb`→rev-2 `0da6d432` 两态链上各居其笔＝append-only 成立；
4. **发布实体零滚动**＝`git log --oneline bd22155..HEAD`＝恰判词笔一枚＝`git diff --name-only` 同＝载荷后代码/测试/配置/数据面零笔直证；`git diff --stat bd22155..HEAD -- gateway tests monitor reporting data-defs config.json bootstrap.py MANIFEST.md`＝**空输出** ✓；
5. **push 冻结面如实登记**＝`origin/main`＝`30670c3`（SAMEGATE-ON 收口笔）＝`git rev-list --count origin/main..HEAD`＝**7**＝本票链七笔未推＝归主理 push 沿册＝非签面障碍；
6. **产品节点5 签面**＝本窗现读＝`.collab/product/` 本票仅产品交付签/产品范围签两枚＝**节点5 产品签未落**＝归主理排程（P5GATE 先例节点5 签字集＝产品签＋RELEASE-QA 集成签两枚）＝本签如实登记时序在场性＝不阻塞本签 RELEASE-QA 面判定。

### 观察臂随登面（不构成签面障碍·归置登记）

1. **本闸现网零触发面（装载即效面零扰动预期如实登）**＝现网安置现读＝D 段 60096 居 4090、LLM 两进程居 Pro5000（取证三）＝`samecard_gate` 顺延闸与本闸均现窗零触发面；现网在岗 watchdog 日志现读＝`logs/ledger-watchdog.log`（2.1MB 在岗）内 `card exclusion` 行数＝**0**＝旧码未装载态预期值＝防后续引用者把 0 当收益面（收益面白纸沿票 §④ 可达面窄＝低频安全向＝话术禁「杜绝同卡」）；
2. **`samecard_gate_defer` 读数臂在册注**＝`data/comfy-split-leg/facade_profile_events.jsonl` 本窗现读＝总 20 行＝`plugin_declaration_drift` 12／`submit_reject_weights` 2／`submit_reject_not_in_registry` 6＝`samecard_gate_defer`＝**0 枚**＝开闸现效（17:04:14 起）后现窗无顺延触发＝与取证三安置现读自洽＝该臂读数归换码装载窗后续观察沿 P5GATE/SAMEGATE-ON 先例；本票新闸**零该账触点**（归因行落 watchdog 现成日志＝禁第二本账沿 QA-GA-1）；
3. **换码冻结名册滚更行（沿 P5GATE 先例＝本签登载）**＝链上最新名册承值＝MANIFEST :993「九笔在册」＋MANIFEST blob 载荷前后恒等（`46f2fea5` 零滚）＝LLMCOCAP 载荷笔 `bd22155` 属 gateway 码载荷而名册未随滚＝**随注未兑现＝本签登载滚更行＝冻结主干十笔在册**＝`CACHEON／DITOUT／VISQUERY／SEATLIVE／DITOUTON／REFPARSE／P5GATE／SETPATHDEF／P5GATE-O1／LLMCOCAP(载荷 bd22155)`＝一次换码＋自然重拉＝十笔同入场＝归四段部署独立票闸候排归主理＝**禁现效外推**（只点名不排程）；本票收口登记件落笔时应承此名册滚值（归收口窗核对目）；
4. **O-QA-1 处置登记核对（采甲＝验收口径登记钉「自执行解释器」）**＝本窗复核确认：①定性面成立＝该红格系 `.venv` 存根解释器（`_base_executable` 转发另生子进程）与旧格 pid 对拍形制的交互＝节点4 对照矩阵四跑＋ANCHOR 改前同红直证＝环境层非载荷回归＝**不另立票修格不成立为缺陷阻塞**＝采甲口径（anaconda 自执行直跑＝本窗及节点4 读数口径）可复核；②**如实呈一处登记面缺位**＝采甲口径「自执行解释器」钉**链上未找到落盘工件**（`.collab/ledger/`、`DECISIONS.md`、`board/`、`inbox/` 全域现读零命中该口径字样）＝采甲事实现居派工令面值＝建议主理以 host_ledger 一行（或收口登记节内一句）把口径钉落盘成物＝本席无账本写权零处置＝登记级不阻塞签面；若采乙立票修格＝本窗复核结论＝无必要（环境层窗口态＝换机即消）；
5. 反向腿登记级＋已在场不处置＋族名单外不识＝票 §④/§射程界定残余面＝收口归主理段转登沿节点4 判词随登行＝非验收缺陷。

### 生效边界重申白纸（§⑤）

- **本票只落盘不现效**＝现网双 watchdog（12956/12752·12-15 起）＋门面宿主 33700（12-19 16:47:26·装载码＝九笔载荷树＝CODESWAP-20261219 走账在册）**StartTime 均早于载荷笔 18:57:40**＝LLMCOCAP 新码未入场任何在岗进程＝未换码直证＝本票发布实体＝冻结码面（工作树=HEAD）而非现网进程；
- 换码装载＝**四段部署另闸（L2 用户专属）**＝本闸 J-1 甲案＝随码常驻无开关＝**无开闸动作**＝装载即效（触发条件满足即拦）；回退臂＝换码回退（git revert 或换回旧码）＝链上承诺态可取可算＝ANCHOR `f0938ab` 两码 blob `f1c67ed4`／`2ee67ed0` 本窗 `git ls-tree` 直取 ✓；不承诺现效时点沿票 §④ 白纸。

### 机械绿不凑签（席位纪律白纸）

本签输入面＝链完整性十枚签件逐节点 hash 对拍＋§③ 覆盖矩阵对节点4 读数逐项对位＋关键读数夹具 log 在场性现读抽查＋F-3 表件 diff 全等复算＋G-4 grep 本窗复算＋F-5 类时敏格当拍现读＋码面三方恒等＋状态面/租约面现读；被验面对象含渲染结果类零涉及（本票验收格全离线夹具＋只读探针＝活体装载臂归换码窗白纸）＝无需渲染取证工件节＝如实登记；**本签不以夹具全绿外推现网生效结论**＝现网生效面显式列为未证（归换码装载窗）＝收益面（闸实际拦下违例）现网零触发面白纸在册不夸大。

## 席位申报与哈希链（本席现读实算）

- 写域＝`.collab/audits/`（本件一枚）；代码域/`docs/`/账本/票面/prd-design drafts/`data/**`/config 面零触（只读哈希与只读查询零写入）；git 零写操作（只读 log/diff/rev-parse/ls-tree/status/hash-object/show/check-ignore）；**不 commit 不 push**；
- 同席多并发＝本窗本票节点5 集成签单实例（qa-llmcocap-n4/n5 各窗已闭＝节点4 判词仅引用继承不复判）；
- 投递前对账槽行＝本件零引用 claim 登记表实例件＝槽行义务不适用（头行随件登记＝无自动闸＝人工哨兵口径沿席位卡 D-38 行）；
- 节点6 full-rollout 单签＝**未出**＝须等主理 5→6 走账后续单（形制沿 `QA-P5GATE-节点6-FULLROLLOUT-v1.md` 先例＝另笔 `.collab/audits/QA-LLMCOCAP-节点6-FULLROLLOUT-v1.md`）。

哈希链（本窗现算 sha256 前8／blob 前8）：
- 票面件 rev-2 sha256 `0da6d432`（blob `039c37fe`＝转正版 sha256 `3acdcbdb` 链上另笔在册）
- 节点4 判词件 sha256 `8e48e1a9`（blob `e17c5840`＝派工令钉字面等✓）
- 票前复核件 sha256 `21193cda`（blob `f912cda7`）
- 签集八枚 sha256 前8＝产品交付 `981cff2e`／架构PRD接收 `0f4c8869`／QA可验收 `535d963d`／架构交付 `5edd253f`／QA质量属性审计 `4075ce26`／架构生成 `88deb83e`／产品范围 `0ee95411`／QA充分性 `a44f569c`（逐枚与链笔 message 自宣恒等✓）
- 工程回执 sha256 `276eadb2`／blob `6229aa30`（＝节点4 哈希链节在册值恒等✓）
- 被验码 blob＝两枚三方恒等（`fa045df3`／`0f44fca2`＝载荷=HEAD=工作树＝回执申报值字面等）＋ANCHOR 承诺态 `f1c67ed4`／`2ee67ed0` 可取可算✓
- 租约只读＝engineer 臂 `91e15469`（leases.jsonl :78·countersign `architect:0da6d432`）在位
- 现场锚＝HEAD `d450b54`（开窗＝落件窗复测零滚动见预检行）＋tracked 零脏＋`origin/main`＝`30670c3` ahead 7（本票链未推＝归主理）＋states.json state 5（功能）＋ledger seq 323/325/326/327/328 五迁在册咬合＋`5→6` 未在册＋七枚 pid StartTime 基线恒等＋五端口归属恒等＋nvidia-smi 五行零增＋夹具端口族 CLEAN＋现网日志 `card exclusion`＝0＋观察账 `samecard_gate_defer`＝0＋冻结主干滚至十笔（本签登载）＋O-QA-1 采甲口径落盘工件缺位如实呈（建议主理 host_ledger 一行钉口径）

预检读数行（本件改毕当轮现跑）｜`tests/acceptance/sentcheck.py --target .collab/audits/QA-LLMCOCAP-节点5-RELEASEQA-集成-v1.md`｜读数随 SendMessage 报主理。

### 落件窗内滚动补注（本签件落盘当轮 HEAD 复测现读＝沿 DITOUT 窗内滚动补注先例）

- 本签件落件窗复测＝`git rev-parse --short HEAD`＝**`dfad08f`**（开窗 `d450b54`→落件 `dfad08f` 滚一笔）＝该笔＝〔LLMCOCAP节点5产品签〕＝**恰为本票节点5 签字集另一枚（产品签）入链笔**＝非第三方他票笔＝签集齐面直证；
- 该笔 diff 面＝恰一枚＝`.collab/product/2026-12-19-LLMCOCAP-节点5产品签-v1.md`＝本窗现算 sha256 `4ab5f887071d…`＝前8 `4ab5f887`＝笔 message 自宣「4ab5f887」字面等 ✓（blob `85e65697`）＝判词本体零复判＝只哈希对拍引用；
- 取证四.6 更正承值＝**产品节点5 签面已落盘已入链**（`dfad08f` 在岗）＝原「未落」登记作废＝节点5 签字集两枚（产品签 `4ab5f887`＋本 RELEASE-QA 集成签）齐面在场；
- 代码面零滚复测＝`git diff --stat bd22155..dfad08f -- gateway tests monitor reporting data-defs config.json bootstrap.py MANIFEST.md`＝**空输出**＝载荷后链上两笔（判词笔＋产品签笔）全为 `.collab/` 文书面＝取证一/二/三全部读数零动摇＝**签面判定成立不变**；
- 冻结主干十笔名册滚更行（取证四观察.3）承值仍成立（该滚动笔零触 MANIFEST）。

（QA 节点5 RELEASE-QA 集成签 · TK-FEAT-LLMCOCAP-20261219-1 · 完·qa-llmcocap-n5b·2026-12-19·自哈希前8随报）

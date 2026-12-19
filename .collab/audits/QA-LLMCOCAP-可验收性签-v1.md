# QA 可验收性签 · TK-FEAT-LLMCOCAP-20261219-1（LLM×D 段宿主同卡互斥·看护侧拉起腿硬禁闸·节点1→2 三签之三·rev-2 面）

- 签席＝QA 票前复核窗续窗（沈得严席位·qa-llmcocap-pre）＝本窗＝票前复核窗既有上下文追加签＝当轮现读现跑
- 签对象＝`.collab/tickets/TK-FEAT-LLMCOCAP-20261219-1-llm-dit-card-exclusion.md`（rev-2 定版＝现读 **150 行**；certutil sha256 现算＝`0da6d432a6fcf35c99f4271447dd1c50202e3c8250bdebad9e89041b8125ffe6`＝派工令钉值 `0da6d432…` 字面等 ✓／`git hash-object`＝`039c37fe…`；**前 130 行重建现算＝`b3c6cc9352fb832b655c3eb3f17531ae571ca4f5`＝本窗票前复核轮现算值恒等** ✓＝rev-2 段纯 append 复核复现＝随修段 :132-150 只增）
- 上游判词链＝票前复核判词件 `.collab/audits/票前复核-TK-FEAT-LLMCOCAP-20261219-1.md` 现算 `git hash-object`＝`f912cda7b4dbdae90db78eb9f76d6d6285c8d31b`（sha256 `21193cda…`＝rev-2 :134 登载值字面等 ✓）＝**本签不重开该判词**（红0黄1绿放行＋观察四枚口径维持＝唯一黄已随修落字＝销案确认见本签 §2）
- ANCHOR 现跑＝`git rev-parse --short HEAD`＝`e7f1476`＝ANCHOR `30670c3`＋两笔（`16a5af1` 转正笔＋`e7f1476` 复核+rev-2 入链笔）＝`git diff --name-only 30670c3..HEAD`＝**恰两枚＝判词件＋票面＝代码面零漂移**＝ANCHOR 起草轮读数全部承值有效（本窗复核轮已全量复现＝承值＋当轮再抽：见 §3）
- 签面性质＝**可验收性签**＝只判「F 系＋G-4 验收格可否机械判读＋夹具可达＋口径可复现」＝**不构成节点4 验收背书**（白纸 §5）
- 纪律自报＝全程只读＋只读现跑；唯一落盘物＝本签件（`.collab/audits/`＝席位写域行）；零 git 写（零 add／零 commit）、零账本、零状态机、零改票面与任何施工面；不 push。

## 总结论

**可验收性＝签（无条件）**＝F-1～F-5＋G-4 逐格有机械判点＋取数口径＋可复现命令形制；rev-2 补钉后臂四接缝销案确认成立；夹具先例在册性承值＋当轮再证；哈希钉族六枚 ANCHOR 现算可落册；F-5 时敏口径随签登（采 O3）。随附观察注记三枚（N-1～N-3＝不阻断＝验收窗执行口径注）。**无不可判项＝零退回点。**

## 1·F 系＋G-4 逐格现读（机械判点／取数口径／可复现命令形制三面对表）

- **F-1 判定腿四臂夹具（主格 ✓）**＝四臂断言面全行为级：臂一＝`launch_guarded` 桩零调用＋归因行恰一行字面点名＋`st["last_launch"]` 不置＋`gens` 不动（四枚断言皆对象状态直读＝st dict/gens dict 纯结构现读 :815-828 块形制＝夹具可直构）；臂二＝launchcmd 参数＋日志序列对拍恒等（现路基线＝ANCHOR 承诺态首跑录带沿 N-2 口径）；臂三＝`llm_resident_on` 桩调用计数＝0（计数桩＝monkeypatch 形制先例在册 §3）；臂四＝`card_exclusion_block` 调用计数＝0＝**rev-2 补钉后接缝销案**（见 §2）。夹具垫入面＝假档案（临时 JSON 垫 `split_profile_face` 读取路径＝参数化 config_path 形制沿 selftest T3 临时 config 先例）＋假 roster（`read_guard_services` 现读现成＋`--launch-cmd` 覆盖先例 :422-424）。
- **F-2 join 与失败臂格 ✓**＝五子格各自独立可判：port 缺档案＝skipped 归因行字面比对；档案缺/JSON 坏＝空表断言＋print-once 差分（首拍一行二拍零行）；`nvidia-smi` 桩抛/超时/坏输出＝fail-open 行＋照常拉起（三输入一断言组＝桩面 monkeypatch 可控）；surge C `["D","T","V"]` 行＝含 D 即判直证（假档案垫 layouts 即可＝不依赖现网档案）；mtime 守卫腿＝未变零重读差分＝读计数桩可判。
- **F-3 现路字节对等＋零触钉 ✓**＝六枚点名函数 AST 定位当轮现算可落册（本窗 ANCHOR 现跑值入册见证据清单 4＝`launch_guarded` c1e8113d／`child_alive` 981a0f71／`_due` d88a55f8／`_validate_guard_item` 58efdfdc／`read_guard_services` ac568126／`apply_type_gate` ef31f191——sha256 前8 形制＝termdom T-9f src 读腿先例形制在岗＝函数体文本哈希＝AST 定位切片可算可复跑）；非触发面对拍＋`git diff --name-only 30670c3..HEAD ⊆ §②` 命令形制现成（本窗已示范跑＝恰两枚治理面文件＝判据链面天然绿）。
- **F-4 现成账一行制 ✓**＝夹具临时日志行数断言（`--log` 覆盖先例 :424 在岗＝夹具 work 目录零新账名目＝目录文件名目集合断言可判）＋240s 节流差分 ≤3 行（`_due` 档＝now 可控注时＝guard_cycle 直调形制＝纯函数级驱动不启进程）＋离场后下一 cycle 拉起复现＝`last_launch` 不置直读。
- **F-5 现网在岗零扰动（QA 验收当拍现读 ✓·时敏口径随签登 §4）**＝十值恒等表（watchdog 12956/12752＋五端口 pid 五枚＋在场集不增业务进程）＝netstat/tasklist/nvidia-smi 三命令现读形制＝本窗票前复核轮已全等复现一次（当轮再抽一行＝§3 末）。
- **G-4 硬门 ✓**＝假端口族现读在册（selftest_watchdog :25-27 `PORT=19080/EPORT=19090/LOCK=43976`＝票面面值字面等）；「零 taskkill/零杀 pid/零启现网 bat/只 query 子命令」四禁面＝夹具源码 grep＋diff 面 grep 命令形制现成；「零现网端口硬编」抽查格＝grep 1101/2001/3001/8787/8080 于夹具拉起面＝射程＝新增夹具段（从 `git diff` tests 面取＝验收窗从 diff 具名取新段即可判＝沿 P5GATE 签 N-1 同口径）。

## 2·rev-2 补钉后 Y1 接缝销案确认（复核主张 vs rev-2 落字对拍）

- 本窗复核 Y1 主张（判词件在案）＝裁定一插桩＝:815 块内无条件插入＋过滤在函数体内→LLM 条目进拉起块时 `card_exclusion_block` 必被调用一次＋skipped 归因行噪音→与臂四/F-3 臂四冲突；
- rev-2 落字（:137-141）＝采复核推荐枝 a 原样：插桩点本体对 `family == "llm"` 直接跳过判定（非仅函数体内 join 过滤）＝臂四「调用计数＝0」＋F-3 臂四「日志序列对拍恒等」期望零改白纸＋裁定二 skipped 行射程随之澄清（LLM 条目不入 join 腿）＝写域自证段（:141）钉死改动全在 §②-1 声明内＋deny_globs 零改；
- 对拍结论＝**落字与复核主张逐面对位＝销案成立**＝销案句（:135）＋补钉节题自注「本句为裁定一要件组成部分」＝与裁定一原文 append-only 并存无矛盾（原文零改＝补钉增量语义清晰）；补钉后 F-1 臂四机械判点恢复可达＝计数桩可判。

## 3·夹具先例在册性（承值＋当轮再抽一行）

- 承值（本窗票前复核轮 G-8 已证）＝selftest_watchdog 假端口族 :25-27＋`importlib.util.spec_from_file_location` 装载 watchdog（:108）＋`--launch-cmd` 覆盖（:422-424）＋`--cycles` 真身短跑先例（:718/:810）＋FAKE_SERVICE 假监听形制（:51-）＝F-1/F-2/F-4 所需桩面（monkeypatch `launch_guarded`/`llm_resident_on`/计数桩）全部有先例可依；contract 册 T4「import-node count == 18」硬钉＝随件 stdlib 已覆盖（os/json/subprocess 现 import 面）＝零新 import＝该册天然绿主张承值。
- 当轮再抽（本签窗现跑）＝`grep -n "guard_cycle" tests/selftest_watchdog.py gateway/ledger_watchdog.py`＝watchdog 侧 def :710＋main 调用 :1263（夹具现走真身循环＝--cycles 短跑＝F 系臂组亦可 importlib 装载后 guard_cycle 直调＝两型形制皆在岗）；`git hash-object gateway/ledger_watchdog.py`＝`f1c67ed4…` 承值恒等（1275 行）；基线两册承值＝contract 22/0＋watchdog 70/0（票前复核窗现跑值＝验收窗届时重跑取现值）。
- nvidia-smi 只读面可跑性＝本窗已现跑 `nvidia-smi --query-compute-apps=pid,process_name,gpu_uuid --format=csv`（＝裁定三查询面值同形制）exit 0 五行在场零副作用＝只 query 面可跑直证；夹具侧用桩替代，真身查询仅在 F-5 当拍现读用＝同一子命令零写参。

## 4·F-5 时敏口径（采 O3 随签登白纸）

- 白纸＝F-5 十值恒等格属时敏格：**验收窗该格贴近合入当拍跑**（合入笔落链后即刻跑一轮＝中途任何人工重启即假红＝届时以当拍现值＋「非本票动作」归因注记处置，不预设豁免）；票面「QA 验收当拍现读」自护行已在位＋rev-2 O3 转登行（:147）在册＝口径三处一致；
- 起草轮/复核轮现值十值全等已两窗复现（＝基线带在案＝验收窗直接对拍）。

## 5·签面白纸＋判词不重开

- 本签＝**节点1→2·QA 可验收性签**＝只判 F/G 系可判性与夹具可达＝**不构成节点4 验收背书**（节点4＝届时独立窗按 F 系＋G-4 逐格直证＋夹具读数件两型工件沿律）；
- 票前复核判词 `21193cda`/`f912cda7` **不重开**＝红0黄1绿放行＋观察四枚口径维持＝唯一黄已随修闭环（本签 §2）＝本签不改其任何判值；
- 不可判项清单＝**空**＝零退回点；租约实例化＋登记滚笔＝归主理链另腿。

## 观察注记（不阻断·验收窗执行口径）

- **N-1**＝G-4「零现网端口硬编」与四禁面 grep 射程＝**新增夹具段**（从 `git diff tests/selftest_watchdog.py` 面取）＝现册存量含历史形制（如 FAKE_SERVICE 自启假进程＝非现网端口）＝射程误用会误报＝验收窗从 diff 具名取新段即判＝可验收性不受损；
- **N-2**＝臂二/F-3「对拍恒等」基线＝ANCHOR（`30670c3`）承诺态夹具首跑录带＝票面零预置钉值＝验收窗现跑现取（沿「开工轮现值现算先落者为准」句式）；本窗六枚函数体哈希 ANCHOR 现算值已在证据清单 4 入册＝可作验收窗先落参考带（验收窗重跑现算为准）；
- **N-3**＝`split_profile_face` mtime 守卫缓存的「未变零重读差分」判点依赖施工侧缓存键形制（票面未钉内部符号）＝断言在行为面（读计数/解析计数可观察）＝不阻断；若节点4 该差分无可观察面＝该子格判红归验收窗＝F-2 其余四子格不受累。

## 本窗现跑证据清单（命令＋读数）

1. `certutil -hashfile <票面> SHA256`＝`0da6d432a6fcf35c…` ✓／`git hash-object`＝`039c37fe…`／`grep -c ""`＝150 行 ✓
2. `head -130 <票面> | git hash-object --stdin`＝`b3c6cc93…`＝本窗复核轮现算值恒等（append-only 直证）✓；`git hash-object <判词件>`＝`f912cda7…`（不重开直证）✓
3. `git rev-parse --short HEAD`＝`e7f1476`；`git diff --name-only 30670c3..HEAD`＝恰两枚（判词件＋票面）＝代码/档案面零漂移 ✓；工作区＝两枚在途签件 `??`（架构 PRD 接收签＋产品交付签＝节点1→2 两签在场旁证）
4. 六枚哈希 ANCHOR 现算（AST 定位切片 sha256 前8）＝`launch_guarded (636-687) c1e8113d`／`child_alive (689-699) 981a0f71`／`_due (702-707) d88a55f8`／`_validate_guard_item (344-425) 58efdfdc`／`read_guard_services (428-456) ac568126`／`apply_type_gate (981-1010) ef31f191` ✓
5. 夹具先例当轮再抽＝selftest_watchdog :25-27 假端口/:108 importlib/:422-424 --launch-cmd+--log/:718,810 --cycles 承值复核命中＋guard_cycle def :710/调用 :1263 现读 ✓
6. `nvidia-smi --query-compute-apps=pid,process_name,gpu_uuid --format=csv` 现跑＝exit 0 五行（＝票面查询式面值同形制只读可跑）✓

## 席位申报

- 本席全程只读复核＋只读现跑（哈希重建／AST 哈希／grep 族／nvidia-smi 全部本窗现跑现算＝不采信任何回执读数）；唯一落盘物＝本签件。
- 检索申报＝本窗检索＝rev-2 票面＋自窗判词件＋watchdog/tests 锚点邻域＝锚点定位级＝无自选取证（受控查证工序面外本窗＝签核窗沿票前复核同口径）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿票面 :32 同口径）。
- 同席多实例核查＝本窗单实例（未见第二并发实例＝沿席位守则）；临时工作物＝本窗零产出＝`.scratch/` 零落位。
- 判词归签字席＝本件＝节点1→2 三签之 QA 可验收性签输入件＝租约签注/登记滚笔归主理链；不 commit＝随回执入仓由后续笔带（沿 P5GATE／VISQUERY 先例）。

（可验收性签完·签＝无条件·零退回点＋观察注记三枚 N-1~N-3 不阻断＝签件自哈希见回执）

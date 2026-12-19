# 节点4 独立验收判词 · TK-FEAT-P5GATE-20261219-1（Pro5000 同卡对门面互斥闸·标准档·G-0~G-7＋邻面）

- 席位＝QA 验收席 qa-p5gate-n4（节点4 独立窗·fresh 单实例＝不背书施工席回执读数＝逐格独立复跑／独立现读／独立现算；本席票链前段无参与＝零自判链）
- 验收对象＝载荷笔 `86b0a04`（ANCHOR＝节点3 签齐笔 `4a1cd86`＝链上现读恰前置；完工回执 `.collab/returns/engineer/2026-12-19-P5GATE-完工回执.md`＝b42a35c1 现算恒等＝只作对照，不采信其自判读数）
- 判据真源＝票面 `.collab/tickets/TK-FEAT-P5GATE-20261219-1-p5-samecard-gate.md`＝a98c620d 现算恒等（rev-2 定稿＝§② 方案甲四节＋G-0~G-7 定版＋随修段 Y1/Y2 口径＝效力居随修段沿册）
- 测试解释器＝`C:/ProgramData/anaconda3/python.exe`（3.11.5）＋`C:/Work/ComfyUI-cu130/python/python.exe`（3.13.11）双在册基座对值复跑；会话缺省 `python`＝3.13.14 缺 aiohttp（现跑 `ModuleNotFoundError` 直证）＝非在册基座不入读数沿 ENV-MEMO 口径
- 本判词＝QA 节点4 结论面；节点5 签字集／节点6 full-rollout 另笔归各签字席＝本席不自写自判；写域＝`.collab/audits/` 一枚＋`.scratch/TK-FEAT-P5GATE-N4/`（gitignored 夹具与读数留档）；零 git add／零 commit／零 push／零改施工面／零账本／零状态机
- 输入面核对＝HEAD `86b0a04`＝载荷笔本身；`git status --porcelain`＝`?? nul`（仓根杂物沿清洁窗候办册＝非载荷零触）＝tracked 零脏＝工作树＝链上面；`states.json` 现读＝P5GATE 键态 4（功能票）在岗；租约 `410953a1`（leases.jsonl :73 现读在册＝engineer 宽臂）⊇ 票 §① 五 glob＝实写面见格5
- 投递前对账槽行＝本票链上无 claim-commitment-governance claim 登记表实例件（票头 :14 白纸＝本票零引用该表）＝槽行义务不适用＝按席位义务如实登记随件不静默投递（沿 DITOUTON／VISQUERY 先例句式）

## 一、逐格读数表（全部本席独立复跑／独立现读／独立现算·禁抄回执）

| 格 | 判据 | QA 独立读数 | 判定 |
|---|---|---|---|
| **1 G-0 存量三册＋新册两解释器** | termdom 225/0＋parity 55/0（P0 恰 16）＋switchctrl 23/0＋p5gate 24/0×两解释器恒等 | 本席现跑 anaconda 3.11.5＝termdom **225/0**／parity **55/0**（`P0 closed-set exact (stage=4, expect 16 files) missing=- extra=-`＝恰 16）／switchctrl **23/0**／p5gate **24/0**；cu130 3.13.11＝**225/0·55/0·23/0·24/0** 四册两路恒等 ✓ | **PASS** |
| **2 P1 钉滚值链上现算** | 链上 blob 现算＝c541d2da/447421e4/58c4029a／split_rules 2235a0ee 零滚／parity·termdom 钉面值对拍 | 本席 `git show 86b0a04:<file> \| git hash-object --stdin` 现算六枚＝comfy_gateway **c541d2da**／declaration.json **447421e4**／declaration.py **58c4029a**／p5gate 新册 **52db71bc**／termdom **45379283**／parity **1b16ebf8**＝与派工令钉值六枚字面等；split_rules 链上前后笔（86b0a04 与 4a1cd86）现算**同值 2235a0ee**＝零滚直证；parity P1 现钉三枚＝`comfy_gateway.py→c541d2da`／`plugin_declaration.json→447421e4`／`plugin_declaration.py→58c4029a`＋`split_rules.py→2235a0ee` 零滚 ✓ | **PASS** |
| **3 函数体钉四枚＋cond 区段子钉现算** | termdom P1 函数体钉滚值＝本席对链上 blob 独立现算三方恒等 | 本席按 termdom 同款 `_body` 切函数法对链上 c541d2da 现算 sha256＝`_lane_worker` **7476f92956736f33…（40-hex 全值对拍＝MATCH_TERMDOM_PIN=True）**／`_run_h3_three_leg` **4c76700942f3**／`run_generic_tsplit` **d08c73e541db**／`_ab_leg_b` **05f58e6db5e8**＝四枚与 termdom 现钉恒等（码面现算＝termdom 钉＝本席现算＝三方恒等）；cond-fork 区段子钉现算 **5013f794f147** 恒等；禁动对照钉 `_ab_bridge_paths 1099936c`／h3 命名区 `fe43862a` 现算恒等＝非写面零变 ✓ | **PASS** |
| **4 G-1 独立夹具差分** | 本席自建夹具（不复用工程师 .scratch 件）：两 lane 同 uuid 一方忙→另一方取 D 顺延不 pop／aux 挂记触发顺延／开关 true 才拦 false 现路／passthrough 纳闸／卸记解除 | 本席自写 `band_runner.py`（合成 uuid/端口/六宿主档案＝LA/LB 同卡 X＋LC/TA/VA 同卡 Y＋LU 无 uuid＝独立形制）＋ANCHOR 码面独立副本（`git show 4a1cd86:` 现提取＝blob 现算 c8409144/da5f2bab/686cfd18 字面等）＝**三带驱动**（ANCHOR／载荷 OFF／载荷 ON）×13 场景＋`band_diff.py` 断言器＝**BAND_DIFF=PASS**。开关两态差分直证：S2（他 lane 同 uuid busy）OFF→取工带 `[run_split,close]`／ON→**零取工＋队头滞留**（不 pop）；S3 passthrough 同型纳闸（O-A1 按动作归类直证）；S4 aux 挂记（`_aux_gate_mark` 夹具垫）触发顺延；S5 挂记→对称卸记后恢复取工＋`_AUX_GATE` 清空 ✓ | **PASS** |
| **5 G-2 跨卡现路字节对等** | 现网形制（跨卡）夹具回放＝提交/取工/收口行字节级对等＝开关两态＋对 ANCHOR 承诺态 | 本席独立三带：全部非冲突场景（S1 跨卡基线／S6 异卡取工×同卡 T+V 对／S9a 基线拍／S10a aux 基线）三带 `calls/queue/lanes_busy` **逐字段恒等**（band_diff CORE 断言全绿）；补闭环＝冲突场景 **载荷 OFF 带＝ANCHOR 带全等**（`OFF_VS_ANCHOR_ALL=PASS`＝八场景 calls/queue/prints 恒等）＝开关 OFF＝承诺态逐字节现路直证 | **PASS** |
| **6 G-2/G-5 缺位臂三式** | uuid 缺位／宿主行缺位／申报节缺位→判定零动作现跑 | S7（LU 宿主行无 `gpu_uuid`）ON＝取工照做零闸行；S8（lane 宿主 `ZZ` 档案无行）ON＝取工照做零闸行；**节缺位臂独立跑**（夹具删 `samecard_gate` 节）＝冲突场景 S2/S3/S4 全照取工＋带面与 ANCHOR 恒等（`ABSENT_ARM_ALL_EQ_ANCHOR=PASS`）＋恰一行缺位归因 `[gateway] samecard-gate face degraded … section absent … default False`（print-once 族＝全程一行不刷屏）＝缺位不猜三式直证 | **PASS** |
| **7 G-3 T×V 同卡并行零扰动** | B/V6 同 uuid 非互斥对＝拆段流水设计面不在闸射程 | S6＝TA(T/V)＋VA(V) 双挂记同 uuid Y＋D lane LA 卡 X 取工＝两态（ON/OFF）均照常取工零扰动；且 aux×aux 同 uuid（挂记两枚并存）不构成冲突＝判定语义闭集「D 段 × 非 D 段」直证（闸内零 T×V 互斥路径＝码面现读＋夹具直证双形制）✓ | **PASS** |
| **8 G-4 纯度** | `git diff --name-only 4a1cd86..86b0a04` ⊆ 写域五 glob＋新增行 grep taskkill\|launch\|start_\|Popen 零命中 | 本席现跑 name-only＝恰六枚代码/测试＋回执一枚＝⊆ §① 五枚 glob 零扩目；启停族 grep **载荷代码面**（gateway/plugins/comfy_split/ 三文件新增行）＝**0 命中**；全 diff 新增行该族命中 6 行＝逐行归因＝两行居回执叙述文＋四行居 p5gate 新册断言字面（`banned = [t for t in (…)]` 等＝P-4 自检器本体＝非码面动作腿）＝如实口径注见观察 O-2；新码段五具名＋挂卸记四点＋判定段＝零拉起／零启停＝永不启停硬面直证（夹具全程零端口零实例＝本席带面亦证） | **PASS** |
| **9 G-6 一行制** | 归因落 `facade_profile_events.jsonl` 事件名具名＋状态变更才打（差分口径） | 本席 S9 序列独立跑（基线拍→他 lane busy 插入→解除）＝**基线拍零闸行→翻冲突恰一行 defer**（print 一行＋账一行 `{"ts","event":"samecard_gate_defer","lane","gpu_uuid","conflict","unlock_ref"}` 键形恰六＝归因键 `conflict=lane@LB` 具名）→**翻回恰一行 resume**（print-only 不落账＝账面零行）；多拍持续冲突（S9b ≥3 拍）＝**不刷屏恰一行**（M-3 直证）；S10 aux 路 transition＝恰一行 defer＋归因 `conflict=aux@VA:<pid前12>`＝信号②具名；首判基线律（D-1 同律＝进程首拍即冲突＝零行顺延）＝S2/S4 带面 prints 空直证 ✓ | **PASS** |
| **10 G-7 禁重启硬门** | 现网 pid 四值 StartTime 现跑对拍＋端口归属恒等＝现网零扰动直证 | 本席窗首现跑＝60096（2026/12/15 14:06:12）／46504（2026/12/18 10:56:22）／61160（2026/12/18 10:56:22）／53688（2026/12/16 03:37:48）＝与工程师三窗值恒等；1101→60096／2001→46504／3001→61160／8787→53688 LISTENING 归属恒等＋**1001 无 LISTENING 行**＝票面「1001 未起」现窗再证；本席全程只读现跑（零 bat／零拉起／夹具全桩零端口）＋窗尾复跑四值 StartTime **再次恒等**＝现网零扰动直证 ✓ | **PASS** |
| **11 邻面回归＋watchdog 归因** | watchdog 册环境竞争面＝本窗复现或旁证归因＝如实注不判红 | 邻面五册本席现跑全绿＝plugin_registry 53/0＋gateway_status 18/18＋facade_route_arm 12/0＋consume_legs 17/17＋seq_leg 8/8；watchdog 册本窗现跑＝**56 passed/14 failed**＝失败簇全部落 integration 段＝日志直证 `duplicate launch rejected (lock 43976 busy): another watchdog already runs`＝**归因直证**：现进程表 pid **13916**（cmdline＝`ledger_watchdog.py --config …wd-selftest-ewhrkv4d… --lock-port 43976`＝StartTime 2026/12/19 14:53:29）＝**工程师窗遗留的 selftest watchdog 进程持锁**＝非现网在岗 watchdog（其在岗锁＝config `watchdog_lock_port` 43176＝工程师注①「现网在岗 watchdog 持锁」措辞精度勘注见观察 O-3）＝环境竞争面复现＋归因到位＝非载荷引入（本票零触 watchdog 面＝链上 diff 零该域文件直证）＝如实注不判红；本席跑毕亦自清（无新增遗留进程＝窗尾进程表复查） | **PASS（邻面如实注）** |
| **12 代码纯度抽查＋话术红线** | 新码段无调试残留／无 print 刷屏／无死码；话术红线「结果缓存」类零命中 | 新码段（五具名＋挂点段）扫描＝print 恰三枚且各居归因位（degraded print-once／defer／resume＝皆 transition 位＝无周期裸 print／无 TODO／无 breakpoint／无调试残留／无死码路——缺位臂全 `return None` 现路形制）；`_AUX_GATE`/`_SCG_DEFER` 具名注释白纸 benign race 按拍自净（O-A2 沿票面口径）；挂卸记调用点＝diff 面恰四对（mark×4＋release×4＝`_aux_pick` 调用点闭集对称）；话术红线＝diff 新增行＋回执 grep `结果缓存`＝**零命中**（本票非缓存族零混宣）✓ | **PASS** |

## 二、重点审查面结论（不只看绿）

1. **开关两态行为差分＝本验收主判点**：本席独立三带（ANCHOR c8409144／载荷 OFF／载荷 ON）×13 场景——冲突场景 OFF 带与 ANCHOR 带**逐字段全等**（现路字节级）＋ON 带**零取工＋队头滞留**（顺延不 pop＝J-5 甲）；非冲突场景三带全等＝装载零行为差（J-4 甲出厂态）＝两态差分闭环＝G-1/G-2 双坐实。
2. **信号源两枚对「非 D 段工作」闭合（Y2 兑现）**：信号①他 lane busy 旗（S2 直证）＋信号②aux 归属挂记（S4/S10b 直证＝挂记→顺延→卸记→恢复全链）；挂卸记调用点恰四对居 `job.legs.append`＋`finally _seg_release` 先例点位邻域＝P-7a 调用点闭集与 diff 面双证互洽；passthrough 同型纳闸（O-A1 按动作归类）＝闸射程全貌＝票头「含在册常驻 LLM」按 Y1 分账＝本闸对 8787 零信号腿（码面现读零在岗信号源吻合）。
3. **归因账复用现成账（QA-GA-1 兑现）**：defer 行落 `facade_profile_events.jsonl`（`_profile_events_write` 复用腿）＝夹具 work 目录仅此一枚新账名目＋键形恰六＋归因键具名（`lane@<host>`/`aux@<host>:<pid12>`）＋`unlock_ref=conflict_clear`；一行制差分＝基线零行／翻转恰一行／持续不刷屏／resume 侧 print-only 不落账＝四律逐一直证。
4. **三方恒等族**：P1 三钉（链上 blob＝测试现钉＝派工令值）＋函数体四钉＋cond 区段子钉＋`_lane_worker` 40-hex 全值＝本席对链上 blob 独立现算全部恒等＝码面／钉册／派工令三面合拢。
5. **禁重启硬门双时点**：窗首窗尾两次 pid 四值 StartTime 恒等＋端口归属恒等＋1001 缺席再证；本席夹具全桩零端口零实例（`_lane_alive` 桩＝TCP 零发）＝验收窗自身对现网零扰动亦自证。

## 三、观察项登记（不构成验收红＝不判缺陷＝归主理裁是否随收口处置）

- **O-1（开关热翻窗残留挂记＝登记级）**：`_aux_gate_release` 首行同查开关＝「挂记时开关 ON→作业在飞期间翻 OFF→释放腿跳过」时该 pid 挂记滞留 `_AUX_GATE`，再翻回 ON 后理论上可产生幻影顺延（至换码重载自清）。触发需作业在飞窗内两次换值＝窗口极窄＋语义保守向（多顺延不多放行）＝benign 面；登记供收口注记或后票补「卸记无条件」薄修，本席不判红不擅开缺陷票；
- **O-2（G-4 全 diff grep 口径注）**：派工令字面命令（全 diff 新增行 grep 启停族）命中 6 行＝两枚居回执叙述文＋四枚居 p5gate 新册 P-4 自检器断言字面＝均非码面动作腿；载荷代码面（三文件）＝**0 命中**＝判定按代码面口径绿＝口径差如实登（沿回执「一次改判＝注释面禁族字面改述」同族精度案型）；
- **O-3（watchdog 归因措辞勘注）**：工程师注①「现网在岗 watchdog 持锁」＝本席直证精化＝持锁者为**其窗遗留 selftest watchdog 进程 pid 13916（锁 43976）**，现网在岗 watchdog 绑 config 锁 43176＝两锁两名目；遗留进程属清洁窗候办面（沿仓根 `nul` 同族）＝登记级＝非载荷非缺陷；
- **O-4（首判基线律现窗语义）**：进程装载首拍即冲突＝零归因行顺延（D-1 同律）＝观察面「现场只见 resume 不见首 defer」属预期语义＝登记防后链误读为漏报。

## 四、缺陷开出

**0 枚**（红 0／黄 0）。观察四枚均登记级（零验收格红＋零现网风险＋O-1 窄窗保守向），是否并随收口注记或另薄票归主理裁；本席不擅开缺陷票占串行闸。

## 五、结论与签判定

**节点4 独立验收＝通过**。十二格全绿＝缺陷 0＝红 0／黄 0／观察 4。主判点读数一行＝**开关两态差分直证（OFF 带＝ANCHOR 承诺态逐字节全等／ON 带＝冲突顺延不 pop）＋独立三带 13 场景 BAND_DIFF=PASS＋三方恒等钉族（P1 三枚＋函数体四枚＋cond 子钉＋`_lane_worker` 40-hex）全对齐＋pid 四值双时点恒等**。

**签判定行**＝TK-FEAT-P5GATE-20261219-1 节点4 验收结论＝**可签工程师交付签／QA 审计签（通过·无条件）**＝4→5 签字输入成立；后续＝节点5 签字集／节点6 full-rollout 另笔归各签字席；换码上线＝四段部署流程沿册＝独立票闸＝落盘≠现效白纸沿票 §③（冻结主干第七笔候补入册归主理段）；开闸（`samecard_gate.value→true`）＝另笔归主理排程沿 CACHEON/DITOUTON 案型；本判词链入归主理收口笔。

## 六、席位纪律回执＋预检读数行

- 本笔＝QA 写域 `.collab/audits/` 一枚＝零改码／零 git 写（零 add／零 commit／零 push）／零账本／零状态机／零触施工面与在岗进程（G-7 硬门本席自证）；
- 夹具与读数留档＝`.scratch/TK-FEAT-P5GATE-N4/`（gitignored）＝自写 `band_runner.py`/`band_diff.py`＋三带＋缺位臂 jsonl 读数；**码面副本与 work 目录用毕已清**（`pkg_anchor`/`gw_anchor`/`work_*` 已删＝ANCHOR blob 恒等值留档于 jsonl 与本判词）；工程师 .scratch 件零复用零触；
- 检索申报＝本窗检索＝票面／回执／判词先例（DITOUTON）／码面与测试面现读＝锚点定位级＝无自选取证；会话缺省 python 缺 aiohttp 沿 ENV-MEMO 在册口径不入读数；
- claim 投递前对账义务＝本判词零引用 claim 登记表实例件＝槽行义务不适用（沿票头 :14 申明）；
- 同席多实例核查＝本窗单实例（未见第二并发 P5GATE 节点4 实例＝沿席位守则）；
- 预检读数行（判词改毕当轮现跑）｜`python tests/acceptance/sentcheck.py --target .collab/audits/QA-NODE4-TK-FEAT-P5GATE.md`｜读数随 SendMessage 报主理。

（判词完·qa-p5gate-n4·2026-12-19·自哈希前8随报）

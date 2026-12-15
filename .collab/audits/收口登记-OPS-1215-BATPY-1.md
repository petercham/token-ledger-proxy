# 收口登记 · OPS-1215-BATPY-1（start-proxy.bat 解释器缺省钉真主·维护票）【重做窗版】

- 收口时点＝2026-12-15（架构席收口笔·主理派工授权落 `.collab/audits/`＝OPS-1211-KEYSYM host-ruled-into-lease 先例形制＝如实具名）
- 换窗白纸＝本票旧窗落码笔 `01b4f67` 经用户裁定 D-20261215-SEATVOID（DECISIONS.md :931-936）判窗不可观测无效＝回滚笔 `91c4210`；旧窗 QA 判词件 `.collab/audits/节点4独立验收-OPS-1215-BATPY-1.md`＋回执 v1 连带失效＝标注不删 append-only（已随装配笔 0f151ca 入册留链＝其内容不再作判据输入）；旧窗无独立收口笔＝本件＝唯一收口登记。
- 链＝裁面 `.collab/architect/裁面-Y1Y2BAT-20261215.md` 案三（独立薄刀定形）→开票＋rev-2（转正＋state=1 建立·票型＝维护票·ledger_hash 85cbbf3c7cdbccaf）→租约两笔签注实例化（leases.jsonl 现跑直证：笔一 line 35 ts 2026-12-15T00:47:47Z·lease hash `7ec630aef8d1ba0757d7a1a73f925e6cd117de62f368ebd5d9ed6feb810d61a5`·countersign `architect:4390dd1254d6b723`·path_globs＝["start-proxy.bat"]；笔二 line 34 ts 2026-12-15T00:47:39Z·lease hash `56032e5ddfa7c0bb147735db2ee4e0a35c309a908af45683e90495e2fdb960b9`·countersign `architect:30d7ef56fb19b47e`·path_globs＝[".collab/returns/engineer/"]）→旧窗笔 01b4f67 revert 91c4210→重做施工笔 `6cae21f`（换窗重做笔·ANCHOR 链上 f944263 后）→节点4 fresh 独立验收（重做窗）**通过（红0黄0绿4 V-7…V-9 全臂＋口径差 1 格 V-10 勘误级定性在册·备注3·总判绿）**（qa-rework 新实例·判词件＝`.collab/audits/节点4独立验收-OPS-1215-BATPY-1-重做窗.md` 已入册 0f151ca）→本收口笔。
- 租约现势白纸（沿 QA 重做窗判词 N2）＝换窗未续新租约＝原两笔 ts 00:47（原窗轮）射程仍覆盖 6cae21f 写面（单文件 path_globs 恒等·countersign 在岗）＝与 GATEACCT 重做窗有续租笔之形制差＝如实登记不触效力判定（write-guard 装载态现读不在岗＝`.git/hooks/` 只剩 sample＝人工哨兵口径下租约对钉＝回执 v2 §头两笔逐字段恒等✓）。
- 节点4 关键直证（QA 重做窗当轮现跑）：字节面 sha256 `ed11a51346ef75214026dfe621505114a09d5f847263827fc3c6971cfbc4fb40` 恒等＋GBK 无损＋全 CRLF＋零 UTF-8 重编码；定形四段现读＝env 覆写①→anaconda 面值②→.venv→python 回退③→interpreter 自报行④居启动行前＝四臂汇聚单点＋fail-soft 语义零改；四格复跑全绿＝缺省臂指 anaconda＋8080 主 PID 44352 Win32_Process anaconda 直证／覆写臂随值如实出／回退臂等价夹具落 .venv＋fail-soft 一行归因端到端直证／回归点名 selftest_watchdog 63/63。
- 状态链读数（收口笔现跑·脚本真源＝包面 `…\baigong-software-experts\skills\sop\scripts\state-transition.py`）＝states.json 现读该票 state=1＝按签链试推 1→2（本席只带架构PRD接收签）＝**REJECT rc=2「签字集合缺席：['产品交付签','QA可验收性签']」**（呈报事件 ledger.jsonl seq=108 留痕·同形单次呈沿 R-2 不再连发）＝沿 CTKEYS 判例＝留 state=1 建立态＋**收口真相源＝git 链＋收口登记件＋QA 判词件**白纸；若主理判定补跑全签链（OPS-1206 形制）＝归主理动作非本席。

## G-P3 口径差勘正白纸（勘误级·QA 判词 V-10 定性随收口笔转正）

- 票面 G-P3 字面＝「看护 relaunch 走同脚本（脚本头注白纸＝manual==watchdog）」；bat 头注 :5-6 与 watchdog `read_proxy_launch` docstring :556-558 三处同源文案同措辞。
- 现码/现 config 面值直证不符＝`config.json` `proxy_launch`＝anaconda python 直启非 bat 载体；watchdog 消费腿 cmd 原样 Popen＝relaunch 现势不经 bat；活体父链 44352 cmd 面值佐证在册。
- 实质判定＝看护链 interpreter（proxy_launch cmd[0]＝anaconda 面值）与 bat 缺省臂②（anaconda 面值）＝**两路同指同谱系**＝G-P3 验收意图（看护与手动解释器一致·防 .venv 哑门落回）达成＝零行为差零功能影响。
- 定性＝**勘误级非缺陷级**（措辞陈旧＝载体漂移）；票 §四 白纸「不动 config proxy_launch」＝票自身承认现 config 为在岗真主＝文案漂移登记。本白纸＝措辞滚更收口侧兑现（票面正文 append-only 不回改＝本段即滚更载体）。
- 载体级统一（config proxy_launch 改指 bat）如采＝**另薄票候需不立**（YAGNI＝两路已同指＝归架构席届时开票）。

- 备注三枚处置＝**N1** 旧窗失效工件已入册留链＝失效标注以本件＋SEATVOID 裁定行为准；**N2** 换窗未续租白纸＝如上登记级；**N3** `.venv` conda 谱系 venv 报错路径前缀怪癖＝登记级读数注非缺陷。
- 生效窗＝6cae21f 换码窗后现网在岗（8080 主 PID 44352 anaconda 载体＝G-P1 直证）；bat 手动起法缺省臂自此指真主。
- countersign 族体 `ccea56bdca5b7d01`／笔一 `architect:4390dd1254d6b723`／笔二 `architect:30d7ef56fb19b47e`。

（收口登记·OPS-1215-BATPY-1·完）

# OPS-1215-LEASEFLOW-1 — 租约随票登记＋write-guard 钩子装载态整改（流程变更·OPS 级）

- 席位＝架构席（开票）· 2026-12-15 · 状态＝开票候排窗（票型＝流程变更·OPS 级）
- 裁面真源＝`.collab/architect/裁面-租约随票登记与钩子装载态-20261215.md`（裁＝立·判词五条在册）
- 排程白纸＝排 TK-UNIGW-GATEACCT-20261215-1 收口后、TK-UNIGW-OBSFACE-20261215-1 签注前＝本票开出即候窗，不阻塞 OPS-1215-BATPY-1 在飞；OBSFACE 施工窗起直接吃钩子装载态收益（裁面 §4）。

## 一、开票判词（只引裁面不回放）

- 敞口实然面直证在册：①write-guard/pre-commit 钩子在 `.git/hooks/` 无装载态（只剩 sample）＝G1 机械事前阻断当晚全程不在岗＝四笔生产改动（56f9584/67f1950/7ab29bb/3af2a20）合规性只系人工遵守；②`preflight-ticket.py` 复用闸件仓根无 vendored 装载态＝PF 闸在岗性待装配面确认；③leases.jsonl 在飞分母 35 笔（leases.jsonl 现跑 wc＝35＝僵尸笔照列＝豁免面疲劳）。
- 今晚四笔**不追溯补租约**＝append-only 禁回填时间戳＝白纸随票面（补签＝伪造时序）＝整改对象＝装载态与登记纪律非四笔本身；四笔票面追认已由 OPS-1215-BANNER-RETRO／OPS-1215-CONTRACTID-RETRO／B-UNIGW-8188-HANDLER 票链承接。

## 二、载荷四目（工程席可施工面＝装配/脚本面，零业务码）

1. **钩子装载装配面**＝`install-hooks.sh`（sop 技法域在册实体）走装配面装载 write-guard＋pre-commit 入 `.git/hooks/`＝只装配不新写；**装载直证格**＝夹具越界写（非当票租约路径）→ write-guard deny exit≠0 读数留册（沿 write-guard deny 出路探针形制）＋装载态 `ls .git/hooks` 非 sample 读数随登。
2. **租约随票登记纪律转正白纸**＝「施工窗开工＝当票租约笔在岗」为开工前置：钩子装载后由 G1 机械兑现；装载前过渡窗＝回执必含「租约笔 ts＋hash」一行（人工哨兵＝本轮 BATPY/GATEACCT 两窗已按此走＝转正成纪律白纸入 STRUCTURE/dev-discipline 通道，措辞本体归装配面定形）。
3. **`.scratch/**` 夹具面归属三案其一择定**（装配面定形）＝a) 夹具面入 engineer 写域枚／b) 走 C1／c) write-guard 对 `.scratch/**` 白名单段——探针直证 `.scratch/OPS-*/**` 越出 engineer 写域行＝钩子一装载首个夹具落位即咬＝不择定则载荷 1 装载即自伤；择定建议＝c＋现纪律（仓根 .scratch 验证运行重定向＋批毕即删）并存最小改动（架构席建议非终裁＝装配面定形权）。
4. **seat-permissions engineer 行 `start-proxy.bat` 注入随装配批**＝已在册笔 `4149bf1`（OPS-1211-KEYSYM host-ruled-into-lease 先例形制＝STRUCTURE §二 delivery_paths 同源填充＝非扩权）＝随本票装配批照登核对，不重开。

随办登记项（归主理动作不入工程席载荷）＝台账清理＝收口座补登或运行期清理＝把在飞分母 35 笔降到真在途集（裁决册 D-65 收口两源口径在册＝架构席只出分母读数＝35 枚现跑在册）。

## 三、验收格（QA 独立跑）

- **G-L1 装载直证格**：`.git/hooks/` 现读含 write-guard/pre-commit 非 sample 枚；夹具越界写（无租约路径）现跑 exit≠0＋deny 归因读数留册；恢复夹具绿。
- **G-L2 纪律白纸格**：纪律条文落位名册 grep 在场；下一票回执含「租约笔 ts＋hash」一行直证（或钩子机械拦截直证替代）。
- **G-L3 夹具面择定格**：择定白纸在册＋按择定案夹具落位/写入现跑不破（载荷 1 装载态下夹具动作不咬或走白名单段直证）。
- **G-L4 回归点名**：tests/ 全册不新增红；生产码/config/data 零触（diff 空直证）。

## 四、不做清单

- 不追溯补租约四笔（白纸禁回填）；不动业务码；不清账本（归主理随办项）；不预扩 `_scratch` 外白名单；preflight 闸件 vendored 化＝只登记在岗性缺口候需另票（YAGNI）。

## rev-1（append·开票转正登记·架构席·2026-12-15·正文不回改）

- 转正＝drafts→tickets 搬桶本笔随落；states.json 经 state-transition.py 建立 state=1（ticket_type＝流程变更）＝ledger 呈报/派发行在场（现跑 hash 入装配笔 subject 照登）。
- 开票轮 ANCHOR＝`01b4f67`（OPS-1215-BATPY-1 完工笔）＋收口批前置笔（GATEACCT 收口登记＋docs 随修＝排程白纸兑现＝本票转正晚于该笔）。
- 票面 blob 登记轮现算随装配笔照登。

## rev-2（append·载荷追加目·架构席·2026-12-15·正文不回改）

- **追加目五＝席位窗可观测性缺陷处置转正**＝病灶实然面＝D-20261215-SEATVOID（DECISIONS.md :931-936）：旧窗席位 UI 对话流未渲染（右侧"暂无对话记录"）＝席位产出不可观测→整窗判无效→两票换窗重做代价实证＝SEATVOID 裁定行白纸「可观测性缺陷登记＝入本票载荷追加目」。
- 转正纪律白纸＝重做窗已采且已兑现有效的处置＝**席位窗每关键步（落码完成/自检绿/全册读数/滚码窗/逐格读数）SendMessage 回传主理＝全程无长静默段＝开工前置纪律**（GATEACCT/BATPY 重做窗回执＋qa-rework 判词双件在册＝处置实证面＝回执 v2 「可观测纪律（派工文书随登）」行直证）。
- 落点＝归载荷 2「租约随票登记纪律转正」同通道＝纪律条文措辞本体归装配面定形（本追加目只出病灶实然面＋已验证处置＝不预建监测机制＝YAGNI＝窗渲染缺陷本体属宿主/平台面非本仓可修面＝登记级）。
- 本追加目不扩 G-L 验收格（G-L2 纪律白纸格现射程已覆盖＝条文落位名册 grep 在场即含本目）。

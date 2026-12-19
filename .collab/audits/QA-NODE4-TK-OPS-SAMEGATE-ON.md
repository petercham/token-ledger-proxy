# QA-NODE4-TK-OPS-SAMEGATE-ON — 节点4 独立验收判词（TK-OPS-SAMEGATE-ON-20261219-1·samecard_gate 开闸换值·维护微档）

- 验收席位＝software-team-qa（节点4 fresh 眼·未参与本票实现＝独立验收合法·本席单实例＝同席多实例核查零并行）；窗＝2026-12-19；独立复跑＝零抄回执
- 被验物＝commit **63f9c02bc59072e1bda4205e60ee96d200c8acd5**（HEAD 现读＝63f9c02·〔SAMEGATE-ON载荷〕）；改动三枚 blob 链上现算（`git ls-tree HEAD`＋工作区 `git hash-object` 双路对拍恒等）＝`plugin_declaration.json` `447421e4…`→**`d3ef951c5b1f684e087796dd12289233eeb15bc8`**／`selftest_p5gate_samecard.py` `6bab9e63…`→**`da72509cc68927d195b058f31ecddf69e3cf902a`**／`selftest_comfy_split_parity.py` `19c2d13e…`→**`9ba66a4c570cd1ad4f4125d3935a975d263afcd1`**＝三枚链上值与工作区现算值字面恒等✓＝与回执 §七随登三枚字面等✓＝与载荷提交消息三对哈希字面等✓
- 票面＝`.collab/tickets/TK-OPS-SAMEGATE-ON-20261219-1-gate-open.md`（转正件 v1·现读全文在岗）；回执＝`.collab/returns/engineer/2026-12-19-SAMEGATE-ON-完工回执.md`（引用不重开）
- 开窗锚＝HEAD `63f9c02`（载荷提交即 HEAD＝链上现读）；`.collab/ledger/states.json` 现读＝`TK-OPS-SAMEGATE-ON-20261219-1 → state 5`（**如实登＝4→5 走账笔先于本判词落盘＝程序偏差债注随判词补登＝见文末债注一枚**）；`git show HEAD --stat`＝四件＝三码文件＋回执一枚＝**闭集**✓；`git status --porcelain` 开窗＝空＝清洁窗；窗尾复核＝porcelain 仍空＝本验收窗零染工作树
- 走账链现读（只读）＝`.collab/ledger/ledger.jsonl` 同票链五笔：派发→1→2（微档入界自证签）→3（微档入界自证签）→4（节点3微档零签集）→**4→5（signoff·signs＝工程师交付签＋QA审计签·hash `3aca9972efc0…`·ts 2026-12-19T09:07:07Z）**；链段核对＝带 hash 字段 256 条 prev_hash 链**断链零**（六十三枚无链字段行＝ops_action/lead_action 辅助面行沿 12-17 起先例＝非本票面＝观察⑥随登）；本窗账本零手写零状态变更
- 租约现读＝leases.jsonl 尾行＝ticket 吻合／seat=engineer／lease.hash `3258bea4d6ed99f6…`（回执 §头引用值吻合✓）／countersign `architect:1543604d`；租约 glob 19 枚（工程师席位缺省模板面）宽于票 §① 三 glob＝观察④随登（实际触面三文件⊆两两侧＝零越界）
- countersign 独立复算＝sha256(`TK-OPS-SAMEGATE-ON-20261219-1`)[:16]＝**39d234767ab0d598**／族体 sha256(`TK-OPS-SAMEGATE-ON`)[:16]＝**4b308cbcf7a87af0**＝与票头呈报值字面等✓
- 解释器两基座在册＝anaconda 3.11.5（`C:/ProgramData/anaconda3/python.exe` 版本行现读印证）＋ComfyUI-cu130 3.13.11（`C:/Work/ComfyUI-cu130/python/python.exe` 版本行现读印证）；会话缺省 python 不入读数沿册

## 逐格判词（G-0～G-4＋开闸语义独立审＋话术纯度·全部本窗现跑现算·零抄回执）

**G-0 五册两解释器恒等＝PASS**
anaconda＋cu130 两跑五册恒等＝p5gate **25/0**＋parity **55/0**（P0 「closed-set exact (stage=4, expect 16 files)」**missing=- extra=-** 恰 16 在岗）＋termdom **225/0**＋registry_consume **52/0**＋switchctrl **23/0**；五册末行 `RESULT: N passed, 0 failed` 两解释器字面恒等✓；**P-S6 读数行明取**＝`PASS P-S6 真件 plugin_declaration.json 开闸态 value=true（开闸在册直证） sec={'value': True}`（改判格对真件 true 绿＝开闸在册直证）；P-4 读数行 `hits=[]` 在场✓。

**G-1 申报件现读三面＋diff 全读＋三 blob 双路对拍＝PASS**
- `json.load` 现读＝`samecard_gate.value is True`✓（raw 节读数 `{'value': True}`）；
- `plugin_declaration.check_shape(现读真件)` **直跑返回 `[]`**✓（形状闸过＝本窗现跑 anaconda 3.11.5）；
- diff 面＝`git diff -U0 HEAD^..HEAD -- 申报件` hunk 计数＝**恰 1**＝`@@ -132,5 +132,5 @@` 落 :133-135 邻域＝改面恰 `"value": false`→`"value": true` 一枚字面；`:130-140` 现读＝相邻节 `ditout_cache_cap`／`launch_flags_mirror` 字节级零动✓（diff 全读＝申报件内除该行外零 hunk）；
- **三枚 blob 双路对拍**＝`git ls-tree HEAD` 三枚值＝`git hash-object` 工作树三枚值＝字面恒等（d3ef951c／da72509c／9ba66a4c）✓；
- p5gate 册 diff 现读＝恰两处＝①docstring 册头 rev-SAMEGATEON 随登注（见观察③）②P-S6 格：格名文案随改＋断言 `is False`→`is True`＋`detail` 面 `sec=%s` 保持（读数面零弱化）；其余格零触（diff 面零其余 hunk＝P-S1..S5／P-1..P-8 白纸兑现）；
- parity 册 diff 现读＝恰 P1 钉一行滚值（447421e4→d3ef951c·M-D 字段保持）＋rev-SAMEGATEON 随修注（承本票号）；P0 STAGE=4 零触；其余钉零滚（读数行 58c4029a 在场）✓。

**G-2 现网生效直证四枚（零重启）＝PASS**
1. 申报件 mtime_ns 滚新＝现读 **`1797671054349282800`**／size **5935**／LastWrite `2026-12-19 17:04:14`＝与回执 §四-1 登值字面等✓（改前 `1797662508162984600`/5936 沿票 §事实面⑤）＝`(mtime_ns,size)` 守卫必然失效重读直证；
2. `curl 127.0.0.1:8080/capabilities`＝**HTTP 200／len 4243**（本窗现跑＝与回执复跑值对等）；
3. pid 33700 StartTime＝`2026-12-19 16:47:26` 恒等（见 G-3＝改值过程零进程动作）；
4. 现成账 `data/comfy-split-leg/facade_profile_events.jsonl` 尾三行＝改前同三枚 `plugin_declaration_drift` 旧码期野键归因行（ts≤`1797662508`＝14:41:48＝早于 33700 起动 16:47:26＝登记级非缺陷沿 P5GATE 收口观察臂口径）；`grep -c '"event": "samecard_gate_defer"'`＝**0**；`grep -c samecard`＝1＝恰系 drift 行内字符串（野键列表含 `samecard_gate`）＝票 §事实面⑤「计数＝1」口径复核成立✓＝**零新 defer 属预期**（现窗 Pro5000 无 D 段宿主＝闸在而无对＝可达面窄如实登＝不硬造触发不承诺收益）✓。

**G-3 禁重启硬门＝PASS**
本窗 PowerShell 现跑两回（窗首窗尾）＝pid 五值 StartTime 恒等＝`33700`(2026-12-19 16:47:26 新基线)／`60096`(2026-12-15 14:06:12)／`46504`(2026-12-18 10:56:22)／`61160`(2026-12-18 10:56:22)／`53688`(2026-12-16 03:37:48)＝与回执 §五登值**字面恒等**；端口归属窗首窗尾恒等＝8080→33700／1101→60096／2001→46504／3001→61160／8787→53688；本席验收全程零重启零进程动作✓。

**开闸语义独立审（现读件驱动判定腿＝本窗现算）＝PASS**
本席沿 P5GATE 先例夹具形制自搭复现件（`.scratch/QA-SAMEGATEON-N4/qa_live_decl_leg2.py`＝不落仓＝判词落笔后自清）＝**GATEWAY_DECLARATION 指真件驱动**（`pdecl.DECLARATION_PATH` 白纸现读＝真件路径）＝两解释器现跑各 **12 passed / 0 failed**：
- L-1 `samecard_switch_face()` 真件驱动＝**True**（装载态权威面直证）；L-2 守卫缓存 `(mtime_ns,size)`＝真件现值✓；
- L-3 真件字节级副本改 `false`→**不重置缓存＝纯守卫拍自然失效重读＝False**＝「改值落盘→守卫失效→≤5s 读真」语义链独立复现✓（真件零触＝零改现网申报面）；
- L-5..L-9 **defer 判定复现**＝C@Pro5000（D+T+V lane）× V6@Pro5000（非 D aux）挂记在册→`_samecard_gate_conflict` 返回冲突键 `('GPU-885ea2f3…', 'aux@V6:qa-aux-pid-1')`（信号② aux 活跃腿）→归因一行制复现＝基线零行／翻冲突**恰一行现成账**（temp 账行现读＝`{"event": "samecard_gate_defer", "lane": "C", "gpu_uuid": "GPU-885ea2f3…", "conflict": "aux@V6:…", "unlock_ref": "conflict_clear"}`＝事件行制与 P-6 格钉同型）／持续冲突零行（M-3 不刷屏）；
- L-10 卸记→判定腿 `None`（恢复臂）；L-11 控制组＝A@4090 × aux@Pro5000 跨卡＝`None`（不误触）；
- 如实注＝首版复现件两枚红系**本席自搭夹具缺陷**（运行中改 `os.environ` 对模块装载期绑定的 `DECLARATION_PATH` 无效＝换属性腿修正；profile 缺省 RAM 归因行入 temp 账致计数断言偏＝改只核 defer 行数）＝非被验物缺陷＝二版修正后两解释器全绿；
- 挂记腿守卫现读＝`_aux_gate_mark` 首行 `samecard_switch_face()` 守卫在岗（开闸后挂记腿由零挂切在册）／`_aux_gate_release` 卸记无条件化（P5GATE-O1 载荷）在岗＝开闸前置防御面闭合直证。

**G-4 话术红线＋码面纯度＝PASS**
- 「结果缓存」＝diff 新增行＋回执 grep＝**零命中**✓（沿 CACHEON/DITOUTON G-T4 承接口径）；
- 启停族（taskkill/start_runtime/Popen/subprocess/launch/restart/重启/启动）＝`git diff HEAD^..HEAD -- gateway/ tests/` 新增行 grep＝**零命中**✓＝本票码面零新行直证（申报值一枚＋测试断言随滚＋注释随登＝无新码段可 grep）＋p5gate P-4 现跑 `hits=[]` 恒等；
- 调试残留族（pdb/breakpoint/TODO/FIXME/HACK）＝diff 新增行零命中✓；
- 「命中率」字样＝回执及 payload 内回执新增行各 1 枚＝恰系「**命中率零承诺**」负面表述行＝非红线词「结果缓存」命中＝红线判据本体零命中成立＝如实随登（观察⑤）；
- 开闸语义边界现读复核＝回执 §六白纸沿票 §③（仅取工顺延闸开闸／T×V 同卡并行不纳闸＝P-3 语义零触／LLM×D 安置级共存禁＝另案另票零涉零预支）✓。

**回执-git 现场一致性抽查＝PASS**
- `git diff --numstat HEAD^..HEAD`＝申报件 `1+1-`／parity `8+1-`／p5gate `6+3-`＝与回执 §一「三文件闭集 1+1-／8+1-／6+3-」逐枚字面等✓；
- 「首发中止零写入」叙述抽查＝工作树 porcelain 空＋申报件目零 `.bak/.orig/.tmp` 杂物＋diff 恰一 hunk 无半成品叠痕＝叙述与 git 现场一致（首发动作本身不可回溯重演＝以现场一致性抽查为限＝如实）✓；
- 写面闭集＝链上四件（三码＋回执）＝⊆ 票 §① 写域三 glob∩租约 glob ✓；`comfy_gateway.py`／`plugin_declaration.py`／`split_rules.py`／邻四册／`workflows|data|docs|config.json|.archive`／MANIFEST／CHANGELOG 零入（diff 名面现读闭集内零出现）✓。

## 红黄计数与缺陷

- **红＝0／黄＝0／缺陷＝0**；缺陷票不开（开闸＝P5GATE 收口 :24 候办兑现＝用户 L2 直拍白纸入票头＝零新缺陷面）

## 观察随登（六枚＝如实注非问题项＝供签字席免疑）

1. **程序偏差债注（本票唯一流程债）**＝本票 4→5 走账笔（ledger seq 319·hash `3aca9972…`·工程师交付签＋QA审计签两枚签登记）**先于本判词落盘**＝先例序应为「判词先于走账」（判词＝签的判词输入＝P5GATE-O1 案型判词在场后走账）＝本笔主理程序偏差＝判词补登随注＝债注登记在册（补登不注销＝沿登记级口径）；
2. 票 §事实面③ raw CRLF 态预测 `9fc07738` 与回执现算 `6c348b59` 并存＝本窗两法现算对拍定性＝纯文件字节 sha1（无 blob 头）现算＝**`9fc07738`＝与票面预测恰中**／blob 头置 sha1（`git hash-object --no-filters`＝与册内 `git_blob_sha1` 同法）现算＝**`6c348b59`＝与回执现算恰中**＝两值并存系算法不同源（票面对注用纯字节法、册内双态核验用 blob 头法）＝回执「未命中以现算为准」如实登兑现＝P1 钉按 LF 归一态 `d3ef951c` 绿＝零影响＝登记供免疑；
3. p5gate 册头注记票面措辞「随登一行」实落 docstring 折行三物理行（一逻辑注）＝与 P5GATE-O1 G-4 docstring 语义张力同款＝逻辑一行＝合规直证非偏离；
4. 租约实例化 glob 面 19 枚（工程师席位缺省模板含 `gateway/`、MANIFEST、CHANGELOG 等）宽于票 §① 三 glob＝租约实例形制沿 B2 模板＝实际触面三文件⊆票面写域∩租约 glob＝零越界＝登记供免疑；
5. 「命中率」字样两枚命中均系「命中率零承诺」负面表述行＝红线词本体（结果缓存）零命中成立；
6. 账本 63 枚无 hash/prev_hash 字段行（ops_action/lead_action 辅助面行）＝12-17 起先例形制＝链上带字段 256 条 prev_hash 核对断链零＝本票五笔链全绿。

## 结论与签判定

- **结论＝PASS 可签**＝节点4 独立验收通过＝**4→5 签字输入的判词补全件（追签性质）**＝G-0～G-4 全格绿＋开闸语义独立审复现绿＋现网生效直证四枚在位；
- 回退可取可算沿票 §④＝`samecard_gate.value→false` 另笔＝申报件回 `447421e4…` 承诺态＋P1 钉随滚回＋P-S6 断言随滚回（回退后该格对 false 复绿）＝同走 mtime 热读零重启＝判定腿回零挂逐字节现路（P-5a 夹具垫语义沿册）；
- 开闸≠收益承诺沿票 §③白纸＝现窗射程窄如实（G-2④）＝defer/resume 读数归观察臂另腿登记面；后续节点5/6 签不归本窗。

## 席位与投递行

- 投递前对账槽行＝**不适用申明**：本判词零引用 claim 登记表（claim-commitment-governance templates/claim-register.md）实例件内主张＝如实申报（票面 :16 申明沿宣＋CACHEON／SENTCHECK／P5GATE／SETPATH／P5GATE-O1 先例形制）；
- 临时工作物＝`.scratch/QA-SAMEGATEON-N4/`（qa_live_decl_leg.py 首版含夹具缺陷＋qa_live_decl_leg2.py 修正版复现件）＝判词落笔后**用毕自清**（目录整体删除＝随本判词）；本窗真件／真账／现网进程零触零染（复现件申报面走 temp 副本腿＋GATEWAY_WORK 指 temp＝facade_profile_events 真账窗尾复核尾三行零变）；
- 本席零 git 写、零账本、零状态机、零改施工面（porcelain 窗首窗尾皆空直证）；
- 受控查证＝本窗零外部仓检索（全部现读面居本仓票面／回执／码面／守卫册／链上 blob／账本只读／现网进程只读＝锚点定位级＝无自选取证）；P3[未验证] 诚实申报沿席位卡；
- 同席多实例核查＝本窗单实例（沿席位守则）；
- 判词归签字席口径＝本件＝节点4 审计验收结论件（4→5 两枚签的判词补登输入）＝节点5/6 判词不归本席自写；机械锁绿不替代本判词＝本窗凡被验面含渲染结果类者已以现跑读数＋现网直证＋复现件三型成物为输入。

（判词体例＝逐格现跑值直陈·真源＝本窗 git/五册/复现件/curl/PowerShell 现算；G 系面值↔票 §完工判据一一对位；程序偏差债注一枚居观察①）

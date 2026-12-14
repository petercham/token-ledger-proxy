# QA 节点4 独立验收判词 · TK-UNIGW-OBSFIX-20261214-1（观察容器归因去重·缺陷票·薄票）

- 验收席＝QA 分票席位（沈得严·qa-obsfix-accept 新实例）·当轮现跑（判词窗链顶现读＝684e99a；主施工笔＝`8c88699`·ANCHOR `f4c2418`；随修枚＝`684e99a`·parent `8c88699`）
- 票面真源＝`.collab/tickets/TK-UNIGW-OBSFIX-20261214-1-attr-dedup.md` blob `03c197eb` 现跑对钉成立（含 rev-1 采甲／rev-2 租约段 hash `5023dc7d`）
- 租约对钉＝leases.jsonl 现跑 tail 末两行直证：OBSFIX 笔 ts 2026-12-14T04:05:03Z·hash `5023dc7d456bb6…`·seat engineer·path_globs ["gateway/observability_container.py","tests/**"]（随修枚 consume_legs 居 tests/** 射程＝不另签合规）
- 施工回执件＝`.collab/returns/engineer/TK-UNIGW-OBSFIX1-施工回执-v1.md`（untracked·只读消费·自报读数供对拍·本件读数为真源）
- 纪律自报＝全程只读验收＋只读现跑（零改码零 add 零 commit；独立臂夹具只居系统 temp；本席 scratch＝`.scratch/TK-UNIGW-OBSFIX-20261214-1/probe_dedup.py` 留证；隔离 worktree 用毕已 `git worktree remove`）；不 push。

## 总结论

**红 0 · 黄 0 · 备注 4 · 放行（收口门绿）**

- 绿计数＝13（V-1…V-13）
- 备注计数＝4（N1…N4）
- 红＝0／黄＝0

## 验收臂逐枚读数（全当轮现跑·禁抄回执·对拍差异见备注）

- **V-1 G1 两环境主守卫册**＝repo 树现跑 `python tests/selftest_observability_container.py`（3.13.14）＝**22 passed 0 failed exit 0**；`.venv/Scripts/python.exe`（3.11.5）＝**22 passed 0 failed exit 0**＝原 21 格零红＋T7 加项＝总格数 22 具名对钉回执。
- **V-2 G2 面单两施工笔分别 exact**＝`git show --name-only 8c88699`＝恰两枚（observability_container.py＋selftest_observability_container.py）⊆ 票 §写集；`git show --name-only 684e99a`＝恰一枚（tests/selftest_consume_legs.py）＝随修枚零越界。
- **V-3 G3 禁动面**＝受限 diff `f4c2418..684e99a`（collector_proxy／monitor_ext／gate_registry／plugin_bootstrap／plugin_registry／hook_registry／config.json／data／data-defs／docs／CHANGELOG／MANIFEST／selftest_proxy）＝**0 字节**；六枚 blob 链面（684e99a）恒等现跑＝`feb2e9c9`／`bdf90652`／`c6dad5dc`／`324e91c5`／`d66a46bd`／`01e475ef` 全中对钉面值；链面 selftest_proxy＝`2db6ee25`（＝OBSFIX 两笔零触直证）。
- **V-4 G4 内核主册链隔离复跑**＝8c88699 链上 detached worktree 现跑 `python tests/selftest_proxy.py`＝**94/94 PASS exit 0**（rev17y 链上现针零 bump＝`git show 8c88699:gateway/collector_proxy.py`＝`feb2e9c9` 现跑）。脏树两轮 port-preflight 环境红归因入 N3。
- **V-5 G5 邻面四册**（8c88699 worktree 复跑）＝llm_probe **6/6** exit 0＋plugin_registry **24/24** exit 0＋gate_registry **8/8** exit 0＋gateway_status **18/18** exit 0＝Y1 滚更名册全绿。
- **V-6 G5 扩容名册 consume_legs（主理验收窗扩容令）**＝684e99a 链隔离面两环境现跑＝python 3.13＝**8 checks 8 green 0 red exit 0**／.venv 3.11.5＝**8 checks 8 green 0 red exit 0**＝C1-C8 全格绿（含 C8 五钉对钉）。
- **V-7 随修枚 684e99a 滚更值对拍**＝diff 现读＝observability_container 钉 `a7a86fda51c3…`/110 → `a7a335aca85c8ece8107c206b3c5332578d2055e`/129＝与 OBSFIX 载荷现值（`git hash-object`＋`wc -l` 现跑＝a7a335ac/129）**恒等对钉✓**；随修语义注一行具名在场（ZERO_TOUCH 上方注释块＝钉随载荷滚更＝改前基线具名＝非弱化）；其余四枚钉行零触（gate/reg/hook/proxy 钉原位）＝blob＋行数恒等校验本体零改＝弱化零。
- **V-8 独立去重复验臂（自写夹具·不复用工程席脚本）**＝`.scratch/TK-UNIGW-OBSFIX-20261214-1/probe_dedup.py`（importlib 独立装载容器＋系统 temp 夹具）＝**17 项全绿 exit 0**：A1 四拍 transition（首见1／复拍0／整改0／再犯1）＋行全文恒等＋功能面对等（修好拍段在场）；A2 两族混排独立去重＝beat1 撞名＋hint 两族各打一行／beat2 双族静默／beat3 整改 hint 后**持续撞名族仍静默**（逐签名记忆非整闸开关直证）／beat4 仅再武装 hint 族重打且与首见行全文恒等；A3 异常路径（load_declarations raise 注入＝防御层唯一可达面）＝单点发首见1／复拍0／恢复拍整体替换摘除异常签名（重新首见两族签名直证「当拍集整体替换」语义）／再坏重现 1 行恒等；A4 属性直触复位（`oc._ATTR_SEEN = set()`）再武装 1/0/1；A5 unreadable cfg 容器零打＋REG 族归因自去重（`_LAST_BAD_MARK` 闸）射程外在册。
- **V-9 T7 格内容现读核**＝守卫册 :335-365 现读＝一格四拍三直证（首/复/修/再犯）断言合票面 rev-1 :71 四句硬钉（首见必打一行✓／同款复拍必零打✓／修复再犯必重新可打✓＋行全文恒等 lines4[0]==lines1[0] 加强✓／守卫册三拍直证落同一断言面＝单 rec 合取✓）；secs3 在场断言＝修好拍功能面对等✓；O2 纪律现读＝reset_state 只在 beat1 前一次＝三拍间隙零触（注释白纸在场）✓；`reset_state()` 清记忆行现锚 **:94**（`oc._ATTR_SEEN = set()`＝O1 属性直触沿 `_DECL_CACHE` 先例形制✓；派工文书 :88 系早期修订位移＝现锚以本件为准）。
- **V-10 代码纯度臂**＝`git diff f4c2418..8c88699 -- gateway/observability_container.py` 现读逐句对位票面 S-1：S-1.1 先攒后发✓（三处归因调用点 :109/:115 改 `attrs.append`＋装载失败兜底 :96 异常路径单点＋循环尾 :128 统一发）；S-1.2 去重闸门✓（模块级 `_ATTR_SEEN` set＋签名＝格式化后消息全文＋`_flush_attributions` 当拍集整体替换＝首见打／消失摘除）；S-1.3 属性可达零新公开 API✓（`_` 前缀两件＝`_ATTR_SEEN`/`_flush_attributions`＝守卫册属性直触）；S-1.4 零新 import 现跑 grep 新增 import 计数＝**0**✓＋键形常量 AST 现扫＝键形串常量越闭集读数 **[]**（T2 同逻辑复算＝零新键字样入 T2 闭集外）✓；异常路径单点发不吞归因✓（V-8 A3 直证）。
- **V-11 契约面对等**＝assemble_sections 签名/返回值/异常面零变（diff 现读＝签名未触＋返回 `sections` 构造零变）；COMPONENTS／SECTION_META_KEYS 两常量零触（diff 零行）；T1 结构对等＋遍历顺序钉同轮复绿（V-1）；fail-soft 永不 raise 保持（T6 三格＋V-8 A3 注入臂全绿）。
- **V-12 commit 纪律面**＝两笔 subject 前缀〔TK-UNIGW-OBSFIX-20261214-1〕✓；两笔 message 全消息 at-sign 计数现跑＝**0**／反引号＝**0**✓；Refs 三钉照登（8c88699：DECISIONS 点名行／OBS 票 :61 口径出处／countersign 族体 `dc4e985bf90711fc`＋含后缀 `31d05633b505c338`＝两值独立复算同码现跑✓）；不 push 直证＝判词窗 `main...origin/main ahead` 覆盖两施工笔✓。
- **V-13 回执对拍**＝回执自报 G1-G5 读数与本席真源读数逐枚同值（22/22×两环境·两枚 exact·受限 diff 空＋六 blob·94/94·邻面四册）；回执 G6「归节点4」→ 本件 N1 承接；回执「in-process 四拍 1/0/0/1」与本席 V-8 独立臂同象（不同夹具不同装载面＝交叉印证）。

## 备注（入案不阻断）

- **N1 G6 现网对读归换码窗工序**＝票面白纸＋派工文书令＝生效窗＝NEEDLE 换码（rev17z）后 8080 重启时点＝同款 drop 行「启动首拍一行、后续拍零刷屏」届时对读＝登记级＝不判红＝归 ops 工序另笔（NEEDLE 收口链承接）。
- **N2 consume_legs C8 proxy 钉预存红归因入案（主理落裁(b)沿册）**＝判词窗脏树读数（HEAD 684e99a 时点）＝8 checks 7 green 1 red＝红目＝C8 collector_proxy 钉 `feb2e9c9` vs 工作树 `86995707`＝**NEEDLE 在飞换码载荷（rev17z 未 commit 时）致脱针**＝非 OBSFIX 行为缺陷＝OBSFIX 生效面对该臂只核 observability 钉（绿 V-7）。判词窗后 NEEDLE 施工笔 `7929ea3` 已落链（面单含 consume_legs＝其随修滚更自持）＝沿册不入本判。
- **N3 G4 环境层 port-preflight 碰撞登记**＝脏树两轮 selftest_proxy 各一枚红＝PX_PORT 18080 被并发实例在飞 selftest 子进程占驻（pid 现读直证＝另一席 scratch wt-verify collector_proxy＋anaconda proxy 现跑）＝环境并发碰撞非码缺陷＝链隔离 worktree 复跑 94/94 exit 0 为真源读数；另登记方法注＝git archive 无 .git 隔离树跑 G4 出 92/94（③-4 ANCHOR AST 臂需仓 git 面）＝隔离复跑正形制＝detached worktree。CONSUME 收口 G4 flaky 先例在册同款。
- **N4 票面 G5 名册缺 consume_legs 登记级（沿 Y1 同案型）**＝票面 :44 G5 名册未列 consume_legs＝OBSFIX 载荷合法改码即致该册 C8 脱针（NEEDLE 开工预检直证 7绿2红）＝随修笔 684e99a subject 自注「归因＝OBSFIX 票 G5 点名册缺 consume_legs＝票面精度缺陷登记级」＝开票侧精度缺口入案＝不改规格本体＝验收窗扩容令已机械补臂（V-6）。

## 观察项移交（登记·非判据）

- 同拍内重复签名打两行形制（单插件两段同 sid 同坏 hint＝消息全文相同＝首见拍打两条＝transition 语义零违）＝现网申报面未现该形制＝不构成回归＝留观察。
- OBSFIX 载荷后 observability_container＝`a7a335ac`/129＝后续票禁动面对钉应从该现值读（C8 已滚更＝单源在岗）。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件；收口（登记件＋DECISIONS＋MANIFEST）归主理笔。
- 本席全程只读：零改码零 add 零 commit；判词件落 `.collab/audits/` 不 commit＝host 收口笔带（沿先例）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（票 §五白纸同口径）。
- 独立臂脚本留证于 `.scratch/TK-UNIGW-OBSFIX-20261214-1/probe_dedup.py`（临时工作物仓根落位沿册）；隔离 worktree 已拆。

（节点4 独立验收判词·完）

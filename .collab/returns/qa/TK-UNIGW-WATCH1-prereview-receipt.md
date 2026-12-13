# TK-UNIGW-WATCH-20261213-1 票前复核回执（qa-reviewer·审票不审码）

- 复核对象＝`.collab/tickets/drafts/TK-UNIGW-WATCH-20261213-1-watch-guard.md`（当轮现读 sha256[:16]＝`9e55ffa4e846680d`／122 行·Status=草稿·ANCHOR=`cc342d7`）
- 落位说明＝派发单指定桶 `.collab/qa/` 本仓不存在＝现读 `.collab/` 实桶枚举无此名＝沿本仓 QA 票前复核判词桶实位 `.collab/returns/qa/`（先例＝`TK-METEREXIT-SYM1-prereview-receipt.md` 同型同桶）
- 纪律＝全程只读＋只写本回执；不改票面/设计/代码/账本；不 commit；租约与 seat-permissions 只读现读；跑码只读（G8 现跑＝免真机夹具册沿仓内先例·临时端口不触 8080/43176/43177）
- 票面已裁背景（三枚候裁主理已裁·开工前置闸两枚非缺陷）＝按派发单口径消费＝未再呈未推翻
- 状态：**收线**（总判＝**黄**＝放行＋黄随修三枚·红零枚·观察六枚）

## 一、钉值对账（本席当轮独立现算）

- **ANCHOR**＝`cc342d7`＝当轮 `git rev-parse --short HEAD` 现读吻合 ✓（票起笔当轮读数属实）。
- **blob 钉五枚现拉全中**（≥3 枚要求超额）：design `8a48fe00fd2d1726d5380792852133cd9c0e3d46` ✓ 281 行 ✓ sha256[:16] 现算＝`9c466acefef3d107` ✓（票 §产品闸面值逐字符吻合）／watchdog `d37e1fb2…` ✓ 1024 行 ✓／launcher `d78e9de4…` ✓ 76 行 ✓／example `161a006d…` ✓ 39 行 ✓ 键枚举现读**零 guard_services 键**（S-2 补位前提属实）／STRUCTURE `fbfeed52…` ✓。
- **countersign 两值现算全中**：sha256("TK-UNIGW-WATCH-20261213")[:16]＝`9ceeb49c61df3190` ✓／含后缀＝`96102ec87ff0b2df` ✓（两值并存照登沿 METEREXIT 勘正先例＝形制合规）。
- **编号自查复核**：全 `.collab/` grep "TK-UNIGW-WATCH"＝drafts 本稿一枚外零命中；ledger.jsonl grep "TK-UNIGW"＝0 ✓＝不占号成立。
- **C2 bat 两枚直证复核**：`C:/Work/Projects/comfy-split-gateway/start_comfy_gateway.bat` 在岗 ✓；本机 config.json（只读）`guard_services` **七条目**在册 ✓＝gate-comfy-split（8188·enabled=1）launch.cmd 首两枚 `C:\Windows\System32\cmd.exe` `/c`＋第三枚指该 bat ✓·cwd＝C2 仓根 ✓·grace/cooldown＝30/30 ✓＝票 §引用真源节与 S-2 缺省读数逐值吻合＝「C2 路径无需人递」成立。

## 二、四字段自包含性＝绿（一枚观察）

- ①目标＝一句话终态可判（三产出＋四零触）✓；②规格＝S-1 十章节闭集／S-2 样例条目族与逐字段缺省／S-3 T1-T5＋运行读数／S-4 回执口径＝工程席凭票面可独立开工零追问 ✓；③验收 G1-G8 全命令＋期望读数 ✓；④边界＝票间关系／换窗权属／引用纪律／commit 纪律闭环 ✓。
- 票型＝开发·九类取一 ✓；禁动面点名勿并含 A 契约面回归硬钉＋C2 仓零写 ✓。
- 观察 O6：样例面 LLM main／ComfyUI dit 两条目仅形制字段（launch 内容/port）未写死＝T1 闸（喂 `_validate_guard_item` 非 None）已框住形制＝落定权归施工面＝不构成追问。

## 三、写集闭集与 deny_globs＝黄 Y1/Y2/Y3（三枚·机械直证）

写集四枚 exact 互斥自查：deny_globs 九枚与写集四枚交集空 ✓；其余 tests 七册由写集 exact 天然排除 ✓；回执落 `returns/engineer/`（席位写域在册）不占租约沿先例 ✓。

- **〔黄Y1·S-1 写面 `docs/watch-guard-contract.md` 不在 engineer 现势签发面＝签发路必拦·须票面指权源通道〕**＝直证＝`.collab/config/seat-permissions.json` 现读：engineer 行 write_globs 零 docs 行＋explicitly_not_writable 具名 `docs/`＋deny_globs 具名 `docs/**`＋write_globs_note 白纸「delivery_paths 逐行注入时 **docs/ 让位** engineer 行 explicitly_not_writable」；lease-issuer 零裁量子集校验（`any(g==d or g.startswith(d.rstrip('/')) or d in g)`）当轮内存仿真＝该枚 **REJECT**。先例对照：METEREXIT 写集不触 docs；STRUCTURE §六＝规范域新增件先例＝「架构席票面声明＋放行后执行席落位」经 git 通道非租约写。修订建议（择一入票面·修票权＝架构）：a) 票面指 S-1 枚经主理 delivery 注入裁定（DEC 登记）／b) 经主理「docs/转正代写」通道落位＋写集注记分腿／c) 立候裁请主理裁注入面。＝不裁＝起笔施工必撞机械墙。
- **〔黄Y2·§四「leases 尾枚 path_globs 与本票写集零交集」陈述不实＝在飞冲突实存·须补处置登记〕**＝直证＝尾枚 METEREXIT 租约 path_globs＝[`gateway/collector_proxy.py`,`tests/**`]；lease-issuer `glob_overlap`（wild↔具名＝fnmatch 单枚命中即交）当轮仿真＝`tests/**` ∩ 本票 tests 枚＝**True**；且交集闸含**同席在飞臂**（seat_id=engineer 命中在飞票＝SEAT-CONFLICT 型 REJECT）。＝§四「零交集」读反。根因＝METEREXIT 票实已收线（链上 b70f58d QA 节点4 放行）但账本机械收口笔缺位＝ledger.jsonl action 枚举现读∈{写入,呈报,派发,签字,intake 登记}零 CLOSE_ACTIONS 笔（闭集＝{closeout,closure,收口登记,ticket-close}）＋桶扫（qa/product/audits/receipts 文件名含「收口登记」）零命中＝lease-issuer 保守判在飞（不开 fail-open）。修订建议：请主理经脚本补 METEREXIT 收口登记笔（救济口在册＝票面 Y2 同款先例）＋§四该行改钉「在飞冲突实存＋收口登记已补／或经架构 --allow-overlap 显式互斥签注（理由携票号可核引用）」＝**登记级碰撞＝可修不拆骨架＝沿 METEREXIT 黄Y1 同型先例**。
- **〔黄Y3·§五 呈报值 tests 枚 exact 形制命中子集校验 REJECT 面＝呈报形制应注〕**＝直证＝子集校验对 `tests/selftest_watch_guard_contract.py` vs 席位行 `tests/**`：startswith('tests/**') False＋'tests/**' in 字面 False＝当轮仿真 SUBSET False；METEREXIT 实际签发行 path_globs＝`["gateway/collector_proxy.py","tests/**"]`（具名通配沿席位行字面＝非 concrete exact）＝先例形制＝通配枚。修订建议＝§五 仓内腿呈报注记「tests 腿签发形制沿 METEREXIT 先例＝`tests/**` 通配枚（写集闭集效力仍以 §二 四枚 exact 为准＝租约面与票面写集两立＝写侧『路径∉当票租约』兜底＋票面 exact 判收）」。

## 四、G1-G8 可判性＝绿（基线值已取两枚）

| G | 判定 | 当轮读数 |
|---|---|---|
| G1 | 命令语法可判 ✓（example 现无 guard_services＝KeyError＝**施工后断言**＝合法） | — |
| G2 | 文件未建＝语法可判 ✓（T1-T5 逐枚判形制闭环） | — |
| G3 | **现跑基线**＝ANCHOR `cc342d7` 面读数＝**18**（ast Import+ImportFrom 节点）＝恒等判据基线登记 ✓ | 18 |
| G4 | 命令可执行 ✓（施工后空输出判据） | — |
| G5 | **现跑**＝10 ✓＝白名单十件具名逐枚吻合（.gitignore/CHANGELOG/INSTALL/MANIFEST/README/bootstrap/requirements/start-proxy.bat/start.bat/start.sh） | 10 |
| G6 | 基线现跑＝`git ls-files docs/`＝**5**（期望＋1＝6）／`git ls-files data-defs/*.md`＝**0**（期望 1）✓ | 5/0 |
| G7 | 可判 ✓（§S-1 条款5 字样「看护不 import 网关内部函数」含『不 import』带空格＝与 grep 字样自洽；见 O5） | — |
| G8 | **现跑**＝`python tests/selftest_watchdog.py`＝**48 passed 0 failed·EXIT 0**＝不回归钉基线绿 ✓ | 48/0 |

## 五、引用真源抽查＝绿（两枚行锚精度观察 O1）

- blob 五枚＝§一全中；行锚抽查 ≥2 全中：`read_guard_services` :344-373 ✓（:373 `return out` 实测）／每拍重读 :966 ✓／watchlist 交棒 :375/:968-987 ✓／类型级安全启动 :997 ✓（type-level safe boot 注释行实位）／`port_gens` :898/:1013 ✓／`child_alive` :470/:578 ✓／`port_is_up` :613 raw TCP connect_ex 白纸 ✓／import 清单 :78-87 stdlib ✓／:796 faulthandler 族 ✓／惰性 `from paths import expand_path` :291 ✓。
- design 行锚九枚抽中：:111-119（§3.1 三要素）✓／:121-126（§3.2 解耦证据·四条接口枚举白纸实读吻合）✓／:128-147（§3.3·:141-142 key env 先例行吻合·:147 两层分立判词吻合）✓／:149-151（§3.4）✓／:163（B5 最易刀位）✓／:204（刀一「只加注册条目与契约文档」白纸＝票 §禁动面直证引用属实）✓／:265/:270/:276（Q2甲/Q7甲/SKELETON）✓。
- DECISIONS 三节行锚 :224/:243/:299 ✓ 三节名逐字吻合。
- 观察 O1：`_validate_guard_item` 函数体实止 **:341**（:344 起＝read_guard_services·:375＝WATCHLIST_REFRESH_S）＝票面七处引「条目校验闭集 :271-378」**尾超范围**入邻函数＋常量。字段闭集内容仍在 271-341 射程内＝T1 键闭集断言从运行返回取＝不触机检；沿 METEREXIT 随修注①「引用面值精度面就地勘正」惯例＝建议勘正为 :271-341（登记级）。

## 六、风险扫描＝绿（观察 O2/O3/O4/O5）

- **三源漂移防护落实** ✓＝S-1 描述面照录字段闭集＋白纸「字段增删必经票改码」＋§S-2 note 只指不搬＋变更纪律「三处一体」（码＋契约文档＋S-3 随动）＝双源＋同步律闭环；票面字段枚举现读比对 `:271-341` 返回键十九枚（name/port/cmd/cwd/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model＋launch{cmd,cwd} 输入形制）＝零杜撰零漏枚（enabled 缺省开语义在册 :324-325 注释白纸）。
- **T4 零 import 闭集口径无漏洞** ✓＝ast 全量现算模块集＝{argparse,json,os,shlex,socket,subprocess,sys,time,traceback,datetime,faulthandler,threading,urllib.parse,urllib.request,paths} ⊆ stdlib ∪ {paths}；惰性 import（含 `from paths import` 五枚 :144/:216/:291/:436/:825）被 {paths} 正确豁免 ✓。
- 观察 O2（实施口径防呆）：码面**注释/docstring 含** collector_proxy/switch_proxy 字样九处（:27/:34/:39/:41/:138/:140/:157/:417/:667）＝T4 第二腿若施工侧写成全文 grep＝**必假红**；票面口径「模块级 import」正确＝建议票面/回执随注「该腿＝ast Import/ImportFrom 模块名集合判定非文本 grep」。
- 观察 O3（描述面完备性）：票 §引用真源「import 清单纯 stdlib（:78-87＋:796＋惰性 :291）」为枚举示例形制＝码面全量＝18 ast 节点（另有 :144/:216/:436/:825 paths 惰性＋:388-389 urllib 枚未列）＝不影响 G3 恒等判；建议契约文档负清单首条按 ast 全量 18 枚列举＝防描述面自身成第三漂移源（O2 同族）。
- 观察 O4（新装机语义）：`bootstrap.py` 以 config.json.example 直生 config.json（:28/:65 现读）＝本票样例 guard_services 段落入新装机首份 config＝LLM/ComfyUI 样例枚无 enabled 键＝缺省**开**语义＋占位路径＝新机看护腿会对不存在脚本反复起拉失败。本机在产零触 ✓ 不破 G 面＝建议样例三条目一律显式 `enabled: 0` 或 note 注 bootstrap 首装语义（登记级·归 S-2 施工笔）。
- 观察 O5：G7 grep 字样依赖「不 import」空格形制＝票面 S-1 条款5 已同款自洽 ✓＝施工落文笔持同形制即可。

## 七、格式合规（沿 sop 票模板）＝绿

- 票头登记区字段逐项在位：票 ID（沿仓内 TK-* 先例形制＝T7③ 引用面合法）／票型九类取一 ✓／起草席位＋修票权映射 ✓／ANCHOR 附回执 ✓／前置票 ✓／候裁点单列 ✓／候处置完成条件 ✓／止痛归因声明 ✓／回执收口并笔 ✓／放行登记落位 ✓／三问可答＝豁免申报一行 ✓／三域归属 ✓／威胁实例背书 ✓／产品闸状态＋一票多指 ✓／产品符合性「槽不适用」申报禁静默缺栏 ✓。
- 前端三闸输入声明＝不适用申报行在位（规格块内）✓；租约段呈报不手写账本 ✓；回执落桶如实申报「模板 receipts 桶本仓未立＝沿 returns/」✓；claim 登记表零引用如实申报 ✓（本回执同款零引用＝投递前对账槽行不适用）。
- 观察 O6：Agent 适配度字段无申报行（T6＝内部票可省**须**申报一行）＝METEREXIT 先例同缺＝沿先例不单独追＝登记级。

## 八、总判

**黄＝放行（票可转正）＋黄随修三枚（Y1 docs 枚权源通道·Y2 在飞冲突与收口登记·Y3 tests 腿签发形制）·红零枚·观察六枚（O1-O6）。**

- 黄三枚全部＝机械直证＋救济路径在册（改票面注记／主理收口登记／架构互斥签注三型）＝不动 G1-G8 判据骨架与候裁面＝施工开工前两枚前置闸之外应随修。
- 本回执＝票前复核判定＝不含改动授权（T3 效力形态）；修票权归架构席·收口登记权归主理。
- 基线登记供施工后对读：G3＝18／G5＝10／G6＝docs 5＋data-defs.md 0／G8＝48/0 EXIT0／ANCHOR＝cc342d7。

（回执完·qa-reviewer·2026-12-13·全程只读＋只写本回执）

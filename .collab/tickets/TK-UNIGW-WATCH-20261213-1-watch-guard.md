# TK-UNIGW-WATCH-20261213-1 开发票（施工·薄刀）：刀一＝看护打包独立模块（watch-guard）——契约白纸化＋C2 注册条目形制＋契约机检

- Status: **正式**（QA 票前复核黄＝放行→主理转正 2026-12-13·沿 TK-METEREXIT-SYM-20261212-1 先例）
- **QA 票前复核收线＝黄·放行**（判词＝`.collab/returns/qa/TK-UNIGW-WATCH1-prereview-receipt.md`·红零枚·黄三枚随修注①见票尾）
- **主理裁三枚候裁（2026-12-13）**＝①契约版本名＝`watch-guard/v0`（甲）；②data-defs 注记＝甲·立 `data-defs/guard-services-note.md` 独立件；③B5 日报进程化＝另立候裁不预留（采票面倾向）。
- 票型＝开发（九类取一·施工票通道·刀一＝设计 §六 首刀）
- 起草席位＝architect（修票权＝架构·票模板 §修票权映射）
- 开端读数：ANCHOR＝`cc342d7`（起笔当轮现读 `git rev-parse --short HEAD` 回执）
- 前置票＝无（设计先行件与裁决登记＝引用真源非票不占号；**开工前置闸两枚见 §四**）
- 编号自查＝tickets 桶＋tickets/drafts＋ledger＋全 `.collab/` grep "TK-UNIGW-WATCH" 当轮现读零命中＝票号 `TK-UNIGW-WATCH-20261213-1` 可用
- countersign 呈报值（登记级·签核权在主理/签核席，本席呈报不手写账本）＝族体现算 `sha256("TK-UNIGW-WATCH-20261213")[:16]`＝**`9ceeb49c61df3190`**；含顺位后缀现算值 `sha256("TK-UNIGW-WATCH-20261213-1")[:16]`＝`96102ec87ff0b2df`——两值并存照登沿 METEREXIT 勘正先例
- 候裁点＝三枚单列见 §六（起草席不自行拍）
- 候处置完成条件＝无此类登记
- 止痛归因声明＝不适用
- 回执收口并笔＝不适用（候裁三枚在册＝收口登记候裁落定后随回执尾段）
- 放行登记落位＝票面尾段 append（不单落放行登记文件）
- 三问可答字段＝豁免申报一行＝机制本体真源＝设计先行件 §三＋§八（已裁面），本票＝实装笔非立项/提案票
- 三域归属＝仓机制层
- 威胁实例背书＝不适用一行（本票零代码改动零行为变化＝无攻击面增量；契约负清单沿先行件 §3.2 直证）
- 产品闸状态＝判定件指向＝`.collab/designs/TK-UNIGW-20261213-design.md`（blob `8a48fe00fd2d1726d5380792852133cd9c0e3d46`／281 行／sha256[:16] `9c466acefef3d107`）§三＋§六刀一定义＋§八 SKELETON 定案；一闸三查读数＝判定件一票多指合法
- 产品符合性确认＝无产品面变化·槽不适用（申报禁静默缺栏＝本票产出面＝契约文档＋样例＋守卫测试，零用户可见行为变化）
- 前端三闸输入声明＝不适用（非前端类·申报一行）

## 引用真源（现读坐实·引用不回放）

- 设计先行件＝`.collab/designs/TK-UNIGW-20261213-design.md`（281 行·blob 上钉）——§三「看护打包独立模块」边界设计（3.1 三要素清点 :111-119／3.2 解耦证据 :121-126／3.3 看护插件契约草案·候裁 :128-147／3.4 失效发现面 :149-151）＋§六刀一定义 :204＋§八 SKELETON 定案段（Q2 甲看护独立进程·Q7 甲 C2 注册进 guard_services :265/:270/:276）。**正文与 append 段零回改**＝本票只引用。
- 裁决链＝`.collab/decisions/DECISIONS.md` 三节当轮现读：DEC-HOST-20261213-WATCH-ZONE（:243 起·看护本体＝网关旁独立模块·插件化对象＝守护条目申报面）＋DEC-HOST-20261213-SKELETON（:299 起·§八 定案＝Q2 甲/Q7 甲·送核义务与解锁律白纸）＋DEC-HOST-20261213-MATRIX-C2-ACK（:224 起·K1 看护口径收讫对表）。
- 看护本体＝`gateway/ledger_watchdog.py`（1024 行·blob `d37e1fb2de556969f9e759a343173135d8e52fc9`）——条目校验闭集 `_validate_guard_item` :271-378／花名册热读 `read_guard_services` :344-373＋每拍重读 :966／watchlist 交棒腿 `watch_url`＋`WATCHLIST_REFRESH_S` :375/:968-987／类型级安全启动 :997 起＋世代错峰 `port_gens` :898/:1013／`child_alive` :470/:578／探活 `port_is_up` :613（raw TCP）／import 清单纯 stdlib（:78-87 ＋ :796 faulthandler 族＋惰性 `from paths import expand_path` :291）＝**零 import 网关代码直证面**。
- 主控台＝`gateway/watchdog-launcher.py`（76 行·blob `d78e9de4bc96bcb297be98af69e657bfc7fdf105`·锁 43176 bind-only）。
- 样例面＝`config.json.example`（39 行·blob `161a006d261d8f9e1f9d0226fab3d9f02962511c`）——当轮现读**现无 guard_services 段**（键枚举零命中）＝本票 S-2 补样例位。
- 本机在产花名册（gitignore 面·只读引用不落 git 读数进票）＝config.json `guard_services` 七条目在册，其中 **gate-comfy-split（8188·C2 门面门）已在册**：launch 指向 `C:\Work\Projects\comfy-split-gateway\start_comfy_gateway.bat`——该 bat 路径两枚直证＝本机 config.json 在册条目＋当轮现读 `C:/Work/Projects/comfy-split-gateway/start_comfy_gateway.bat` 文件在岗＝**C2 启动脚本路径无需人递**（当轮现读坐实）。
- 仓根规范＝`docs/STRUCTURE.md`（blob `fbfeed52a9a24b41d22e33b688982b8a580aaf1a`）——仓根白名单十件＋`config.json.example` 模板例外照旧；`docs/`＝规范域新增件合法；`data-defs/`＝随包分发数据定义区（保留现位）。

## 〇、四字段自包含

### ① 目标

一句话终态＝看护契约（watch-guard）白纸化落 `docs/` 一份正式契约文档＋C2 网关守护条目形制样例入 `config.json.example`＋契约字段/解耦/热读三面对 `tests/` 机检守卫一枚——**全程零改 `gateway/**` 一行代码、零触本机 config.json、零触 A 契约面、零触 C2 仓**。

### ② 规格

**写集闭集（本票唯一可写面·exact 枚举·禁通配扩面）：**

```
docs/watch-guard-contract.md                 ← S-1 新建：watch-guard 契约正式文档（白纸化）
config.json.example                          ← S-2 修改：追加 guard_services 样例段（纯 JSON 无注释面）
data-defs/guard-services-note.md             ← S-2 新建：条目形制注记（只指不搬＝字段真源指契约文档与 :271-378）
tests/selftest_watch_guard_contract.py       ← S-3 新建：契约机检守卫册（命名沿仓内 selftest_*.py 族先例）
```

**S-1 看护契约白纸化**（候裁①版本名具名·§六）：把设计 §3.3 契约草案按 §八 SKELETON 定案（Q2 甲＝看护独立进程终裁·Q7 甲＝C2 注册进 guard_services）落成正式契约文档，落位 `docs/watch-guard-contract.md`（STRUCTURE 规范域＝规范件合法位）。契约为**描述件**＝字段机器真源＝`ledger_watchdog.py::_validate_guard_item` :271-378 现制（文档照录字段闭集并白纸「字段增删必经票改码」），文档本体零新字段零改码。章节闭集：
1. 定位一句话＝看护＝网关旁体外独立常驻进程（Q2 甲·WATCH-ZONE 在册论据三条随引）；插件化对象＝守护条目申报面非看护本体。
2. 注册面＝guard_services 条目字段闭集（照录 :271-378：name/port/launch{cmd[],cwd}/grace_s/cooldown_s/wait_for/stabilize_s/wait_timeout_s/dep_timeout_action/family/watch_url/enabled/use/role/model；缺省与限界值照录）＋三条件白纸（可关、可拉、launch 绝对路径指向该服务自己的脚本）。
3. health 两级语义＝L1 TCP 在场即活（缺省唯一强依赖·:613）／L2 HTTP health 面携 key（可选升级位·沿设计 §3.3 注）。
4. key 载体＝env 形制（键名在册值不落盘·先例引 design :141-142 所钉 switch_proxy 白纸）。
5. 负清单首条＝看护不 import 网关内部函数（现状直证＝import 清单 :78-87 stdlib＋paths.py 小件；白纸化不破）＋两进程全部现存接口四条枚举（config 只读／TCP 探活／flag 文件／env 键名）＝无函数级共享。
6. 锁律对称＝看护 43176／网关 43177 各持一枚互不认领（launcher docstring＋watchdog docstring 在册）。
7. 时序律＝类型级安全启动（LLM 族先稳后起 comfyui 族·:997 起白纸）＋世代错峰 port_gens＋child_alive 防重拉＋条目内 dep_generation/dep_timeout_action 语义——**登记为契约不变量供 S-3 机检对照**。
8. 失效发现面＝heartbeat 行（10min/健康一行）＋crash log（faulthandler）＋控制台标题窗（DEC-HOST-20261208-CONSOLE-TITLE 引用）＋**重启动作权属＝决策者专属**（DEC-HOST-20261211-SVC-RESTART-DIVISION 引用不回放）。
9. C2 受守形制（Q7 甲）＝注册一条目即得 TCP 探活＋bat 拉起待遇、C2 零改码；watch_url 交棒面（GET /watchlist）同族申报＝在册形制引用；C2 lane 自愈环≠进程看护两层分立判词随引（§3.3 :147）。
10. 变更纪律＝契约字段闭集增删＝必经开发票改 `_validate_guard_item`＋同步本文件＋S-3 守卫随动（三处一体）。

**S-2 C2 网关注册条目形制**：`config.json.example` 追加 `guard_services` 样例段＝**形制样例非本机实配**：
- 样例条目族＝LLM main 一条＋ComfyUI dit 一条＋**C2 门面门一条**（name=`gate-comfy-split`·port=8188·role=`facade`·use=`comfyui`·launch.cmd 首两枚 `C:\\Windows\\System32\\cmd.exe` `/c`＋第三枚指向 C2 自己的启动 bat——**路径真值当轮现读在册**（见引用真源节两枚直证），样例面以 `<C2仓根>\start_comfy_gateway.bat` 占位形制书写＋cwd 同占位——example 属随包分发面禁带单机绝对路径；bat 文件名本体具名不猜）；
- C2 条目样例缺省 **`enabled: 0`**（受守启用＝运维窗笔候用户口令沿本机在产制；样例只教形制）；`grace_s`/`cooldown_s` 沿本机在产同族读数形制（30/30）；
- 样例 JSON 必过 `json.load`（example 无注释位＝纪律注记落 data-defs/guard-services-note.md：条目字段闭集／enabled 缺省开语义／样例路径占位说明／**字段真源只指契约文档与 :271-378 不复制正文**＝防三源漂移）；
- **本机 config.json 零触**（gitignore 运行时面；在产 gate-comfy-split 条目已存在＝S-2 不产本机运维动作，运维窗笔权属用户沿册）。

**S-3 契约机检测试**（`tests/selftest_watch_guard_contract.py`·免真机 in-process 沿 selftest_watchdog.py 先例·临时端口纪律沿册禁触 8080/43176/43177）：
- T1 样例过闸＝config.json.example 内每条 guard_services 样例逐条喂 `_validate_guard_item`（importlib 装载 watchdog）→ 非 None＋返回键闭集断言（:271-378 现制键集＝漂移即红）；
- T2 三条件静态钉＝样例 launch.cmd 具名脚本元素绝对路径形制断言（盘符或 UNC 头）；launch 缺失/cmd 空＝drop 条目不 raise（三条件「可拉」负格）；
- T3 enabled 热读语义不回归＝临时 config 写 enabled=0 → `read_guard_services` 读回 enabled False；改 1 → True；条目其余键不动＝热读面行为钉（沿 :966 每拍重读制）；
- T4 零 import 网关静态钉＝读 `gateway/ledger_watchdog.py` 全文 import 行（ast 解析）⊆ stdlib 闭集 ∪ {paths}；且全文零出现 `collector_proxy`/`keyauth`/`switch_proxy` 模块级 import（A 契约零触碰回归面）；
- T5 契约文档在场钉＝docs/watch-guard-contract.md 存在＋关键节（负清单首条／锁律／变更纪律）grep 计数≥1。
- 运行读数＝`python tests/selftest_watch_guard_contract.py` 退出 0。

**S-4 完成回执口径**：完工回执落 `.collab/returns/` 桶（本仓回执桶实态；票模板所称 receipts 桶本仓未立＝如实沿现位）＝命名 `TK-UNIGW-WATCH1-施工回执-<席名>-vN.md`＝开端 HEAD＋§二写集逐枚清单＋§三 G 系列逐条实测读数＋候裁处置单列。

**禁动面（零触碰清单·点名勿并）**：`gateway/**` 全件（本票看护零改码——刀一「只加注册条目与契约文档」§六 :204 白纸直证）；`config.json`／`data/**`／`logs/**`（运行时 ignore 域）；`.collab/designs/**`（含 append 段）；`.collab/decisions/DECISIONS.md`；`tests/` 其余七册（daily_report／gateway_status／meter_exit／monitor／proxy／registry／watchdog＝当轮现读枚举）；A 契约面（unified-status/v0·/ledger-metering·chat/messages 字节契约）零触碰＝本票面本不涉，登记为回归硬钉；**C2 仓（comfy-split-gateway）零写**＝跨面施工禁；CHANGELOG.md／MANIFEST.md 零触（零代码改动＝无 rev 声明 bump＝沿 METEREXIT 随修注①版本针逻辑反向适用：无功能代码改动＝无 bump 义务，如 QA 判需随记则另笔呈报不扩本票写集）。

### ③ 验收标准（全机械可判）

- G1 `python -c "import json;d=json.load(open('config.json.example',encoding='utf-8-sig'));gs=d['guard_services'];assert len(gs)>=3 and all(_ for _ in gs)"` 退出 0（样例段≥3 条含 gate-comfy-split 枚）；
- G2 `python tests/selftest_watch_guard_contract.py` 退出 0（T1–T5 全绿·FAIL 清单空）；
- G3 `python -c "import ast;t=ast.parse(open('gateway/ledger_watchdog.py',encoding='utf-8').read());print(sum(1 for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))))"` 读数对开工 ANCHOR `cc342d7` 面同命令读数**恒等**（看护零改码直证）；
- G4 `git diff --name-only cc342d7..HEAD -- gateway/ config.json data/ logs/` 输出**空**；
- G5 `git ls-files | grep -v / | grep -v '^config.json.example$' | sort | wc -l` ＝ **10**（仓根白名单十件不涨＝STRUCTURE §四机检沿跑）；
- G6 `git ls-files docs/ | wc -l` ＝ ANCHOR 读数＋1；`git ls-files data-defs/*.md | wc -l` ＝ 1；
- G7 `grep -c '不 import' docs/watch-guard-contract.md` ≥ 1（负清单首条落文直读）；
- G8 回归沿册：`python tests/selftest_watchdog.py` 退出 0（既有看护守卫不红＝不回归钉）。

**灰度判据（票内声明字段）**＝§三 G1–G8 免真机全绿＝施工收口；无真机随窗腿（零代码改动零行为变化＝换窗零需求；受守启用窗另候用户口令见 §五）。

**证伪条件（票级）**＝G3/G4 任一非恒等＝看护面被越界改动＝收口门回退修票；G2 T4 红＝零 import 契约回归＝按缺陷票回流。

### ④ 边界约束

- 票间关系＝本票＝设计 §六刀一的正票；刀二/三/四/五不因本票解锁（各自 Q 裁与前置闸沿 §八）；B5 日报进程化**不入本票**＝候裁③另立候裁（可选段在册＝设计 §四-5 :163「最易刀位」判词滚用）。
- 投产换窗权属＝**用户口令专属**；本票零排换窗零运维笔（DEC-HOST-20261211-SVC-RESTART-DIVISION 沿册）。
- 同源与引用纪律＝契约文档/注记/测试三面全部**只指不搬**字段正文（单真源＝:271-378 码面＋契约文档描述面；note 只指不复制）；不消费未落盘件＝本票引用全部 blob 钉在册。
- 回执与 commit 纪律＝转正 commit subject 带 `[TK-UNIGW-WATCH-20261213-1]`＋Refs 三钉（设计 blob `8a48fe00…` · DEC 三节名 · countersign 对钉行）；施工笔起笔现读 leases.jsonl 尾＋`.collab/config/seat-permissions.json` 现势为准（沿 METEREXIT 随修注①Y3 两面现读制）；当轮现读＝leases 尾枚 `TK-METEREXIT-SYM-20261212-1`（2026-12-12T17:59:20Z·path_globs 与本票写集零交集）＝无在途冲突直证。

## 五、租约＋countersign（呈报字段·不手写账本）

- 仓内腿呈报：seat=engineer；path_globs＝§二写集四枚 exact（`docs/watch-guard-contract.md`／`config.json.example`／`data-defs/guard-services-note.md`／`tests/selftest_watch_guard_contract.py`）；
- deny_globs＝`gateway/**`·`config.json`·`data/**`·`logs/**`·`start*.bat`·`CHANGELOG.md`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`9ceeb49c61df3190`（族体）／`96102ec87ff0b2df`（含后缀照登）——**本席开票笔不请租约不签注**＝租约行候架构签注后由 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 一枚（表2-1 架构行票面文档权）＝零越界。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全数出处＝仓内现读行锚＋blob 钉＋链上裁定名引＝无 claim 实例件被引）。

## 六、候裁面（三枚·起草席不自行拍）

1. **契约版本具名**＝设计 §3.3 白纸「watch-guard/v0 候选名」——倾向甲＝定名 `watch-guard/v0` 落契约文档标题；乙＝另具名。主理裁。
2. **data-defs 注记载体**＝倾向甲＝`data-defs/guard-services-note.md`（md＝注记语义清晰，data-defs 区语义「随包分发数据定义」容纳）；乙＝不立 data-defs 件、注记并入契约文档单文件（写集缩至三枚）。主理裁（涉及随包分发面形制）。
3. **B5 日报进程化可选段**＝本票不纳＝登记「另立候裁」：是否随刀一后半独立薄票（设计 §四-5 :163 判词零风险刀位）由主理排程裁；本票不为它预留写面。

**不挂候裁面（点名勿呈）**＝Q2/Q7 定案本体（§八 终裁＝已裁勿再呈）；看护本体归属（WATCH-ZONE）；enabled 缺省语义与字段闭集（现制沿册）；换窗权属（用户口令册）。

## 七、开工前置闸（两枚·票生效≠开工）

1. **C2 冲突/歧义确认回执落账**＝DEC-HOST-20261213-SKELETON 白纸「送核义务＋无冲突回执落定＝§六各刀按 Q 裁解锁」＝当轮现读 `.collab/inbox/` **无 SKELETON 确认回执收件**（outbox 已发 `EXT-20261213-SKELETON-C2-CONFLICTCHECK-v1.md`＝在途）＝本票**可起草可审可转正，开工施工笔候该回执落 DECISIONS/inbox**；刀一射程内 C2 零改码＝回执风险面预期低，如实登记不预判。
2. **用户点名开工单**＝排刀闸沿册（SKELETON「开工单候用户点名」白纸）。

## 随修注①（主理登记级·2026-12-13·消 QA 黄三枚·不动票体四字段）

- **Y1 消解（docs 写面权源）**＝S-1 `docs/watch-guard-contract.md` 落位走**主理「docs/转正代写」通道**（seat-permissions host 行 write_globs 在册该具名通道＋STRUCTURE §六先例）＝工程席产出交主理代写落位，工程席写集实际三枚；租约呈报按此调整（docs 枚不入 engineer 租约）。
- **Y2 消解（leases 在飞假象）**＝METEREXIT 收口登记笔已补＝`.collab/audits/收口登记-TK-METEREXIT-SYM-20261212-1.md`（host 写域合法·lease-issuer 源②文件名尾段咬合口径）；票 §四「尾枚零交集」陈述自此修正为实况＝METEREXIT 已收口出飞，tests/** 交集闸不再触发。
- **Y3 消解（tests 枚形制）**＝租约签发 tests 腿沿 METEREXIT 先例通配枚 `tests/**`；**写集闭集效力仍以票面四枚 exact 为准**（G4/回执逐枚对读不变）。
- 观察项处置＝O1 行锚精度勘正（`_validate_guard_item` 函数体止 :341）＝契约文档照录以码面现读为准；O2＝T4 第二腿以 ast 模块名判定禁全文 grep（工程席任务单照此写明）；O4＝样例 guard_services 段全条目**显式 `enabled: 0`**（消 bootstrap 首装缺省开语义风险）＋note 注首装语义一行。
- 租约呈报终态（候架构签注）＝seat=engineer／path_globs＝`config.json.example`＋`data-defs/guard-services-note.md`＋`tests/**`（三枚）；docs 枚走主理代写不入租约。

（票体完）

## 放行登记（票尾 append·2026-12-13）

- 节点4 独立验收＝放行（QA fresh-eyes·判词 .collab/returns/qa/TK-UNIGW-WATCH1-node4-receipt.md·红0黄0·观察五枚）。
- 观察处置＝O-B＝docs 首节落位自述已改＋drafts 双位副本清理（T5 双候选钉 docs 面仍绿）；O-A/O-C/O-D/O-E＝登记级照收不改。
- 收口笔＝本笔＋O-B 处置笔；租约 TK-UNIGW-WATCH-20261213-1 随收口登记出飞。刀一＝完结（节点6 灰度＝零行为变化免灰度沿票面灰度判据声明）。

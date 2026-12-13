# TK-UNIGW-DAYPROC-20261214-1 开发票草稿（重构薄票·B5 出内核）：日报调度族自 collector_proxy 摘出＝reporting/ 独立入口常驻进程＋start-daily-report.bat 接启动链（collector_proxy 减行票＝S-5 原语搬家先例镜像方向）

- Status: **正式**（主理转正 2026-12-14·搬桶 tickets/·候裁三枚主理直裁见文末终裁笔·排期连带＝重启窗与 rev17w 换码窗同窗合并沿票内注记）。
- 票型＝**重构（薄票·施工票通道）**＝B5 日报调度进程化＝DECISIONS 挂账「B5 日报进程化另立候裁」的执行开票（挂账行真源＝DEC-HOST-20261213-CONTRACT-FINAL 段 :387「挂账不变＝B5 日报进程化另立候裁」＋设计书 §二-5 :163「B5 日报调度＝现在就已可拆（最易刀位）」＋§六 刀一 :204「可选 B5 日报进程化后入册受守」）。
- 起草席位＝architect（修票权＝架构）
- 开端读数（起笔当轮现读·施工笔起笔另现读覆写）：ANCHOR＝`68bbd78`（HEAD）；`git status --porcelain` 跟踪面零脏。现场码 blob／行数（当轮 hash-object 现钉）：`gateway/collector_proxy.py` `817bbc6e09dde2c5f0eba73e283b2da725482c6b`／**2613 行**（rev17w·HOOK 后行号已移位＝本票行锚全为当轮现读）；`reporting/daily_report.py` `9289064c401a90d7dbf3658e500ce6675f2d2b62`／**323 行**（CLI 入口 main :301-321＋run_daily :292-299 幂等白纸）；`reporting/html_report.py` `45e4355714dc6faca5fd5de78003486032c9e440`／**445 行**；`tests/selftest_daily_report.py` `cc5d2536fd08051dfd465958e1e3dc2e57f72079`／**179 行**（15 格在册＝F-A/F-B/F-C1/F-C2 四态＋隐私扫＋幂等格＋节序钉）；`start-proxy.bat` `4c4814f7…`／16 行；`config.json.example` `3cf927f2…`／86 行。仓根受版本文件（剔 config.json.example 例外）＝**10**（当轮现跑 `git ls-files | grep -v / | grep -v '^config.json.example$' | wc -l`＝10 直证）。
- 现码锚（collector_proxy blob `817bbc6e…`/2613 当轮现读·日报调度三族）：节说明＝docstring :39-41（「Since 2026-11-09 this process ALSO owns the daily-report trigger (formerly scheduler.py)…single resident process」）＋import 随动腿 :76（`sys.path.insert … reporting`＝注释自注「调度线程 import 随动」＝日报消费方唯一）；append 族＝`_append_line` :2352-2359（**通用腿＝主链 :2586 ledger-service.log 另用＝不摘**）；触发族＝`_fire_daily` :2361-2372（`scheduler fired (boot check)`／`scheduler ERROR:` 日志字节制）；调度环＝`_report_scheduler_loop` :2375-2410（boot check 补火→20s 唤醒→跨日 `report_hour:report_minute` 后触发＝`time.sleep(20)` :2410 收口＝:2413 起为 KEYPULL 节注释带）；main 挂载腿＝:2586-2589（ledger-service.log 启动行内含「daily report merged into this process (daemon thread)」字样）＋:2590-2594（注释带＋`threading.Thread(target=_report_scheduler_loop … name="ledger-daily-report", daemon=True)`＋start）＋:2607（stdout 行「daily report scheduler merged in daemon thread (single resident process)」）。守卫面＝`tests/selftest_proxy.py` grep `daily|scheduler` **零命中**（当轮现读＝proxy 册无日报腿＝守卫随动只落 selftest_daily_report.py）。
- 编号自查＝tickets 桶＋drafts＋`.collab/ledger/`＋全 `.collab/` grep「DAYPROC」＋`git log --all --grep="DAYPROC"` 当轮现读**零命中**＝票号可用。
- countersign 呈报值＝族体 `sha256("TK-UNIGW-DAYPROC-20261214")[:16]`＝**`4d1130d463cda495`**；含顺位后缀现算 `sha256("TK-UNIGW-DAYPROC-20261214-1")[:16]`＝`509298ae8d0cca65`
- 候裁点＝三枚（摘除深度＝S-1／进程入口载体＝S-2／守卫随动形制＝S-3）＝见 §六·本席不自拍；**主理预裁口径（候确认段）＝采甲枝＝进程化**（B 区语义出内核方向钉）＝§六 候裁面仍列全对照。
- 止痛归因声明＝不适用（非缺陷票）
- 三问可答字段＝机制本体真源＝设计书 :96 B5 行（「现已可拆（与内核零共享状态）＝独立进程/插件最易例」：仅 cfg＋out_dir＋独立包 import／daemon 线程自持／幂等 run_daily）＋:163 判词五证据＋DECISIONS :387 挂账行；本票＝进程化实装笔。
- 三域归属＝仓机制层（启动链＋主链挂载段＋reporting/ 包入口面）
- 威胁实例背书＝推演标：①**双跑窗**＝换码窗内旧线程未停＋新常驻进程已起＝同日双触发＝`run_daily` 幂等兜底（有报即跳＝现码 docstring 白纸 :2380「manually started legacy scheduler.py cannot produce duplicate reports」同源语义）＝最坏＝daily-report.log 多一行 fired 记录，**不产双报表**＝本票灰度判据直证格；②**日报断供**＝常驻进程启动失败＝报表停更＝手动 CLI（`python reporting/daily_report.py --config …`）即补＝恢复面白纸＝如实标注推演级。零实发。
- 产品闸状态＝判定件指向＝`docs/unigw-architecture.md` 挂账现势行（B5 进程化候裁面）＋DECISIONS `DEC-HOST-20261213-CONTRACT-FINAL` :387 挂账行＋设计书 §二-5/§六 刀一（`.collab/designs/TK-UNIGW-20261213-design.md` 底账真源沿册）。
- 产品符合性确认＝用户可见变化＝日报调度载体形态变（反代进程内线程→独立常驻进程·经 bat 起跑）；**报表内容/格式/落点/触发节拍语义零改**（`daily-report.log` 行制字节兼容沿 `_fire_daily` 现日志制＝旧消费者不断）；受守入册（guard_entries 引用制条目）＝可选不随票（沿 SUBLEGSW 枝①「受守条目归口令运维笔」先例）。
- 前端三闸输入声明＝不适用（零前端改动＝申报一行）。

## ① 目标

一句话终态＝日报调度族（触发＋调度环）自 `gateway/collector_proxy.py` **摘出**＝`reporting/daily_report.py` 增**独立常驻入口**（自循环节拍＝沿现调度环语义：起跑补火＋跨日 `report_hour:report_minute` 后触发＋20s 唤醒＋异常吞一行归因永不炸环）＋新建 `start-daily-report.bat` 接启动链；collector_proxy 摘调度环＋触发族＋main 挂载腿＋docstring 随动句＝**减行票**（本团首例出内核方向＝S-5 原语搬家先例的镜像）；`run_daily` 幂等语义与报表内容面（build_report/html_report）**零触碰**。

## ② 规格

**写集闭集（exact 枚举·禁通配扩面）：**

```
gateway/collector_proxy.py            ← S-1 摘除腿（深度＝候裁 S-1：甲＝整族退役／乙＝只摘 main 挂载腿）
reporting/daily_report.py             ← S-2 独立入口段（形制＝候裁 S-2：甲＝本件加 --loop 常驻入口／乙＝新建 reporting/daily_scheduler.py）
start-daily-report.bat                ← S-2 启动载体（仓根新建·一脚本一定义一服务沿 start-proxy.bat 注释先例）
tests/selftest_daily_report.py        ← S-3 守卫随动（独立入口守卫腿·形制＝候裁 S-3）
CHANGELOG.md                          ← S-4 登记笔（行为变＝进程形态＝GATEWAY_VERSION bump 义务评估随候裁 S-1 落定；票面预登记＝若主理裁不 bump＝闭集内零差分空触口径沿先例）
```

**S-1 摘除腿**（collector_proxy 现锚见开端读数）：
- 候裁 S-1 甲＝**整族退役**：`_fire_daily` :2361-2372＋`_report_scheduler_loop` :2375-2410＋main 挂载段 :2590-2594＋stdout 行 :2607 全摘；docstring :39-41 改写（去「ALSO owns the daily-report trigger…single resident process」＝改指独立进程）；ledger-service.log 启动行 :2589 内「daily report merged into this process (daemon thread)」字样随摘（该行其余字段零动）；import 随动腿 :76 reporting 插入去留随裁（摘出后本件零 reporting import＝倾向摘，登记级）。收口态＝collector_proxy grep `daily_report|_fire_daily|_report_scheduler_loop|ledger-daily-report` **零命中**。
- 候裁 S-1 乙＝**只摘挂载腿**：函数族保留＝回退备用载体（SUBLEGSW 甲枝同款形制）＝grep 收口态只保证 main 挂载腿零在场。
- 两枝共同硬钉＝`_append_line` :2352 不摘（主链 :2586 另用）；reporting/ 消费包其余零触；A 契约面/Gate 排队闸族/keyauth 族/monitor 面零触碰；摘线程后 `srv.serve_forever()` 与 monitor 双线程、gate 读数腿语义零变（G8 钉）。

**S-2 独立入口＋启动载体**：
- 候裁 S-2 甲＝`reporting/daily_report.py` 本件增 `--loop`（或等价旗名）常驻入口＝main :301-321 增分支＝环体语义逐维对位现调度环：boot check 补火一次→跨日且 `(now.hour, now.minute) >= (report_hour, report_minute)` 触发→`time.sleep(20)`→异常吞进 `daily-report.log`；日志行制字节兼容 `[{ts}] scheduler fired ({why})`／`scheduler ERROR: {traceback}`＝旧消费者不断；写集不扩新 reporting 文件。
- 候裁 S-2 乙＝新建 `reporting/daily_scheduler.py` 独立环文件＝main 零触＝写集加一枚 reporting 件（对读：多一枚写枚·换码面稍散）。
- 丙＝主理另定。
- 两枝共同＝`start-daily-report.bat`（仓根）起跑＝`python reporting/daily_report.py --config <out_dir>/config.json --loop` 等价语义（脚本内容沿 start-proxy.bat 形制＝锚路径自解析＝零新 config 键：`report_hour/report_minute/out_dir` 全是既有键＝载体律 Q5 甲零新键沿册）；受守条目（watch-guard/v0 C 区契约＋config.json.example guard_services 引用制 16 键）**不随本票落**＝归 C2 受守口令运维笔（SUBLEGSW 枝①先例白纸）。

**S-3 守卫随动**（selftest_daily_report.py＝15 格不回退＋新腿）：
- 候裁 S-3 甲＝**环体语义直调格**：入口环体拆为可注入函数（时钟/节拍参数化）＝夹具直调＝补火格＋跨日触发格＋未到时点不触发格＋异常吞归因格（各一格）；
- 候裁 S-3 乙＝**入口存在＋单拍格**：只钉 `--loop` 旗名在场＋子进程起跑一拍 boot check 落 `daily-report.log` 一行（进程终止自理）＝薄但依赖子进程时钟；
- 丙＝主理另定。
- 两枝共同＝现 15 格（F-A/F-B/F-C1/F-C2＋隐私扫＋幂等＋节序）零改不回退＝「日报语义零改」的守卫镜像。

**禁动面（零触碰清单）**：`reporting/html_report.py`（报表渲染面＝防混主钉）／`daily_report.py` 内 `build_report`/`gate_section`/`load_day`/`do_day`/`run_daily` 函数体（调度载体搬＝语义面零改＝G3 差形制判）／`gateway/keys_pull.py`·`keyauth.py`·`monitor/**`／`config.json`·`config.json.example`（零新键）／`start.bat`·`start-proxy.bat`／`data/**`·`logs/**`／`docs/**`·`.collab/designs/**`·`DECISIONS.md`／A 契约面零触碰＝回归硬钉。

**连带义务（随票在册·沿 SUBLEGSW 枝①终裁笔先例白纸）**：①仓根受版本文件钉 **10→11** 演化（`start-daily-report.bat` 入册）＝G6 钉值＋STRUCTURE §四白名单十件→十一件＋§机检命令随动＝守卫随动沿族针先例；②MANIFEST 第一节＋docs/STRUCTURE.md 仓根白名单登记义务＝登记笔归同刀窗执行席落位或主理另笔（票面声明义务＝白名单任何增减必经架构席票面声明条款沿 STRUCTURE §末行）；③**排刀序联动注记**：SUBLEGSW（候口令·零租约）若先落＝其枝①已长 `start-keys-pull.bat`＝本票落时仓根钉 11→**12** 顺位再演化＝排刀先后归主理＝本票锚值施工窗现读覆写勿沿用。

## ③ 验收标准（全机械可判·形制分支钉随候裁落定）

- G1 `python tests/selftest_daily_report.py` 退出 0（现 15 格不回退＋S-3 新腿全绿）；
- G2 `git diff --name-only <ANCHOR>..HEAD` ⊆ S-1..S-4 五枚（exact 随候裁落定）；
- G3 语义面零触直证＝`git diff <ANCHOR>..HEAD -- reporting/html_report.py` 输出**空**＋`git diff <ANCHOR>..HEAD -- reporting/daily_report.py` 的删除行（`^-`）＝**零**（纯增段＝build_report/gate_section/run_daily 等函数体不动；候裁 S-2 乙时该枚改判新文件纯增）；
- G4 摘除收口直证（候裁 S-1 甲）＝collector_proxy 现码 grep `daily_report|_fire_daily|_report_scheduler_loop|ledger-daily-report|daily report` 零命中（乙枝＝只钉 main 挂载腿 `reporter`/`_report_scheduler_loop` 启线程零在场）；
- G5 回归沿册各退出 0：`tests/selftest_proxy.py` 全绿（现势计数）＋`selftest_gateway_status.py` 18/18＋`selftest_meter_exit.py`＋`selftest_monitor.py`；
- G6 仓根受版本文件数＝**11**（剔 config.json.example 例外·当轮基线 10＋本票一枚＝钉值演化白纸；SUBLEGSW 先落则 **12** 顺位＝随排刀现读落钉）＋STRUCTURE §四白名单行同步；
- G7 键载体零改＝`git diff <ANCHOR>..HEAD -- config.json.example config.json` 输出**空**；
- G8 他线程不受扰钉＝collector_proxy diff 中 monitor 接线段＋`serve_forever`＋gate 读数腿零差分行＋`_append_line` 函数体零差分（日报缺席窗主链其余线程不受扰＝设计 §二-5「与内核零共享状态」的镜像直证）。

**灰度判据（票内声明字段）**＝①日报进程独立起跑＝`start-daily-report.bat` 起跑＋一节拍窗内 `daily-report.log` 见 boot check fired 行；②幂等双跑不双报表直证＝新常驻进程在岗时手动再跑 `python reporting/daily_report.py --config …` 一次＝当日报表文件**不重写**（mtime/内容不变）＋log 多行无碍＝换码窗双跑最坏态直证；③collector_proxy 摘线程后重启窗语义＝与 rev17w 换码窗**同窗合并**（登记级注记·排期归主理）＝重启后 /health＋/capabilities 现势＋G5 面全绿＝三格齐绿收口；任格红＝回退原窗（revert＋重启）＋缺陷票回流。

**证伪条件（票级）**＝G3 非空＝报表语义被触＝违「只搬载体」防混钉即停上报；G1 现 15 格任一红＝日报回归＝收口门回退；灰度②双报表＝幂等击穿＝即停回退；G2/G6 越界＝回退修票。

## ④ 边界约束

- 票间关系＝本票与 SUBLEGSW／GATE **同文件族（collector_proxy main 区）＝排刀必串行**（串行闸精神白纸）；SUBLEGSW 候口令＝零租约＝当前不撞；GATE 候 C2 S-3 供物体＝不落不施工＝当前不撞；GS4NAME 已收口；本票对其余内核已完工件码面只读（G5 零回改）。
- 本票＝B5 出内核首刀＝设计书 §六 刀一「可选 B5 日报进程化后入册受守」的前半段；受守入册半段＝guard_entries 条目＋enabled 启用＝归 C2 受守口令运维笔不随票（Q7 甲沿册）。
- 投产纪律＝换码/重启窗权属用户口令沿册（本票灰度③同窗合并建议仅为登记级注记＝排期拍板归主理）；`config.json` 运行树零动作（无开关键可摘＝线程启停现无 config 开关＝纯代码面摘挂）。
- 回执与 commit 纪律＝subject 带 `[TK-UNIGW-DAYPROC-20261214-1]`＋禁 @＋Refs 三钉（设计书号 TK-UNIGW-20261213 · DECISIONS :387 挂账节名 DEC-HOST-20261213-CONTRACT-FINAL · countersign 对钉行）；施工笔起笔现读覆写 ANCHOR＋重钉 blob＋行号现钉（勿沿用本票行号）。

## 五、租约＋countersign（呈报字段·候签注）

- seat=engineer；path_globs（随候裁落定）＝`gateway/collector_proxy.py`·`reporting/daily_report.py`·`start-daily-report.bat`·`tests/selftest_daily_report.py`·`CHANGELOG.md`；
- deny_globs＝`reporting/html_report.py`·`gateway/keys_pull.py`·`gateway/keyauth.py`·`gateway/hook_registry.py`·`gateway/plugin_registry.py`·`config.json*`·`data/**`·`logs/**`·`start.bat`·`start-proxy.bat`·`monitor/**`·`docs/**`·`MANIFEST.md`·`.collab/designs/**`·`.collab/decisions/**`；
- countersign 呈报＝`4d1130d463cda495`（族体）／`509298ae8d0cca65`（含后缀照登）；租约候主理转正＋排刀后由架构签注经 lease-issuer.py 实例化；
- 架构席本票笔写域＝`.collab/tickets/drafts/` 票面一枚＝零越界；
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。

## 六、候裁面（呈裁·本席不自拍·主理预裁口径候确认段随转正笔落字）

1. **摘除深度 S-1**＝甲「整族退役」＝触发族＋调度环＋挂载腿＋说明句全摘＝collector_proxy 减行收口干净（日报零在场＝B 区语义出内核完全体；回退＝git revert）／乙「只摘挂载腿」＝函数族保留作回退备用载体（SUBLEGSW 甲同款＝改动薄·但日报语义仍驻内核＝与本票「出内核」方向钉相悖＝对照列呈）＝**呈裁**（两枝均不越报表语义零改/写域闭集＝手段级）。
2. **进程入口载体 S-2**＝甲「daily_report.py 加 --loop 常驻入口」＝写集最紧·入口与消费者一本（对读：main 面被触＝G3 纯增段判兜底）／乙「新建 reporting/daily_scheduler.py」＝daily_report.py 零触（对读：多一枚写枚·环体与消费者两本维护面散）／丙＝主理另定＝**呈裁**。
3. **守卫随动形制 S-3**＝甲「环体拆可注入函数＋四语义格直调」＝免子进程时钟依赖·确定性高（对读：入口段结构为测试微整形＝仍在纯增段内）／乙「旗名在场＋子进程单拍落行」＝薄·依赖夹具进程管理＝**呈裁**。
4. **不挂候裁面（点名勿呈）**＝报表内容/格式/落点零改（防混钉已裁）；受守条目不随票（SUBLEGSW 枝①先例已裁）；零新 config 键（载体律 Q5 甲已裁）；换码/重启窗权属用户口令（投产硬门沿册）；仓根钉 10→11 演化＋MANIFEST/STRUCTURE 登记义务（连带义务已白纸·值随排刀顺位现读落钉）。

**主理预裁口径（候确认段·写入票面待转正笔确认）**＝采**甲枝＝进程化**（S-1 甲／S-2 甲／S-3 倾向甲＝B 区语义出内核方向钉；乙枝「保持线程零成本」＝设计 :163 对照枝已列候裁对照）；排期建议＝与 rev17w 换码窗同窗合并（登记级·拍板归主理）。

（草稿态：未开票、未签注租约、未施工；转正/放行归主理拍，候裁三枚归主理裁。）

## 主理终裁（append·2026-12-14·DEC-HOST-20261214-DAYPROC-ADJ 誊录指针）

呈拍自检＝三枚各枝均不越硬约束（A 契约零触碰／报表语义零改防混钉／零新 config 键 Q5 甲／写域闭集）＝手段级直裁不呈拍：
- **S-1＝甲**（整族退役·grep 日报族零命中收口＝出内核完全体）＝设计书判词点名"零风险最易刀位"＋run_daily 幂等＋15 格守卫镜像在场＝乙"只摘挂载腿留回退载体"的回退必要性不成立驳回。`_append_line` 通用腿不摘钉维持（主链 ledger-service.log 另用）。
- **S-2＝甲**（daily_report.py 加 --loop 常驻入口）＝写集最紧·入口消费者一本；乙＝环体与消费者两本维护面散驳回。版本针 bump 义务＝**落**（rev17w→rev17x＝摘调度线程属网关可见行为变＝stdout 行变；沿 SEQLEG 族针随册先例，非 HOOK 零行为变不 bump 口径）。
- **S-3＝甲**（环体拆可注入函数＋四语义格直调）＝免子进程时钟依赖确定性高；乙子进程单拍格依赖夹具进程管理驳回。现 15 格零改不回退硬钉维持。
- 转正＝drafting→**正式**（搬桶 tickets/）；架构席如实申报①认可＝设计书 Read 被敏感面拦＝sed 定点取三段真源料＝票内引用行号以该区段现读为准＝未越界。
- 部署注记＝本票施工不需重启＝完工后重启窗与 rev17w 换码窗同窗合并（水位空窗择机·排期归主理沿票）。

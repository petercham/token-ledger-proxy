# 版本改动登记（CHANGELOG）

## bat-launch-converge (2027-01-02) · BAT-LAUNCH 收敛：5 枚自有启动脚本 `git mv` 收敛进 `launch/` 平铺包（`start.bat` / `start.sh` / `start-proxy.bat` / `start-daily-report.bat` / `gateway/watchdog-console.bat` 原名只搬家）+ 逐枚锚点上溯一级 + `start.bat` / `start.sh` 条件闸（`config.json` 缺失才 `--init`，`--check` 恒跑，通过才拉看门狗）+ `config.json` `proxy_launch` 改指 `launch/start-proxy.bat` 绝对路径与 `launch` cwd（仅两字段）+ `docs/STRUCTURE.md` 白名单十一件→七件同步与 README / INSTALL / MANIFEST 现行登记行同步
- 一句话摘要：仓根零 `.bat` / `.sh` 启动脚本；`launch/` 为启动入口唯一存放包；看门狗花名册其余条目与 `service-examples/` 自启链零改动；`gateway/` 内 `.py` 零改动（两处注释陈旧按票 §三.7 豁免另立薄票）。

## version-needle-17z (2026-12-14) · OPS-1214-NEEDLE：版本针滚更 rev17y→rev17z＝CONSUME 落裁1b 挂账兑现（一次带上 CONSUME＋OBSFIX 两载荷＝换码窗只开一次）＝gateway/collector_proxy.py :162 单行 replace＋tests/selftest_proxy.py 两 rec 随钉（94 格零变）
- 一句话摘要：S-1＝GATEWAY_VERSION rev17y -> rev17z 单行性 replace（numstat 1/1＝V3 直证；/capabilities 自报字符串＝运维识别面零功能变＝:939 读取腿零触）；S-2＝④-8 keyauth law-verbatim 族与③-8 keydist 族两 rec 随钉滚更＝旧针退场一格（rev17y 计数期望 0）＋新针 rev17z 计数期望 1＋fam 族计数 1 形制零变＝随钉非加格＝格名与总格数 94 恒等。
- 载荷对读：rev17z 一次带两载荷＝TK-UNIGW-CONSUME-20261214-1（申报消费腿接线＝门转发腿生效线接通）＋TK-UNIGW-OBSFIX-20261214-1（观察容器归因去重＝_attribute 兑现 transition 自声明契约）＝排程白纸＝本票合并晚于 OBSFIX 施工笔（V0 宽窗 N=12 主判据命中在册）。
- 换码窗工序注记一行＝rev17z 生效＝用户重启 8080 时点（ops 面白纸非本票施工面）＝届时门转发腿＋消费腿＋OBSFIX 归因去重三载荷同窗对读；登记面编码守卫＝本文件 BOM+CRLF 既有态保持（④-7／③-7 两编码守卫 rec 复绿直证在册）。

## consume-legs-wiring (2026-12-14) · TK-UNIGW-CONSUME-20261214-1：申报消费腿接线＝插件申报面→内核消费面（comfy-split-facade 首件消费）＝gateway/plugin_bootstrap.py 装载腿扩段（申报→门实体接线＋门实体派生＋节拍启动＝G-C1 甲·零新写枚·挂载行现成零改）＋新建守卫册 tests/selftest_consume_legs.py 八格＋selftest_llm_probe T4 负锁随修（主理授权）（GATEWAY_VERSION 零 bump rev17y 不动＝版本针 bump 挂另笔薄票 OPS-1214-NEEDLE）
- 一句话摘要：S-1 扩段三段＝①申报读取腿（只经 plugin_registry.load_declarations 公开 API 读有效集＝该件本体零改＝GATE S-2.4 同款钉滚用）②门实体派生段（每有效申报→register_gate＝门键＝plugin_id 直用合 GATE_KEY_RE·route_prefixes＝申报面值直传零筛零补·target＝内核 config upstream 面值＝G-C2 甲-1 relay 等价变沿最小·数值槽＝register_gate 缺省值面零新数值键）③节拍启动段（≥1 门注册后起单 daemon 线程跑 gate_registry.door_patrol 环＝常驻启动权白纸归消费侧兑现＝一 task 一机制零新环＝线程名 gate-registry-patrol 在岗钉＝重复接线不重起幂等＝申报零枚/target 缺位不起拍＝现势对等）；四空册缺省零装载＝零 register_leg/clear_legs 调用位＝禁预埋值面（GATE G-2 甲律滚用）；G-C3 甲缺省律＝接线段整体 fail-soft try 兜一行归因永不 raise＝申报缺位/校验红/装载失败/target 缺位→零门注册不起拍＝现势逐字节对等＝热更不重接线＝生效＝进程重启白纸（热挂归后续票）；watch_url 不消费零触交棒腿＝guard_entries/absorb hook 两枝驳回沿册零接。
- 守卫与灰度：新建 tests/selftest_consume_legs.py C1–C8 八格（C1 对形钉＝门键直用＋前缀直传＋target 面值＋缺省数值槽／C2 K-6 漂移 drop 臂＝链路贯穿／C3 缺省四臂＋问讯恒缺位＋零申报零线程／C4 幂等＝重指定一行归因＋注册目不倍增＋线程计数 1／C5 节拍在岗＝起拍线程→门开可达→door_hit 命中→撤 listen→下一拍闭＋门亡账亡／C6 fail-soft 独立臂＝装载面/注册面炸→吞归因→现路径不变／C7 词表纯度＋import 纯度＋禁预埋值面 AST 钉＝零前缀字面量零引擎词表零键名字面／C8 五件 blob＋行数恒等对钉）＝8/8 绿×两环境（python3.13＋.venv3.11＝INTK-0082 口径）；selftest_llm_probe T4 随修＝「零 plugin_registry import」全文负锁滚更为「非 stdlib import 根 ⊆ {hook_registry, plugin_registry, gate_registry, plugins 白名单恰一枚}」闭集钉＋语义随修注一行具名（主理落裁＝T4 原语义前提＝装载腿零申报消费＝被 G-C1 甲推翻＝滚更非弱化＝闭集仍机械可判；backend_plugins 字样负锁保留不动）＝6/6 绿×两环境。G4 selftest_proxy 94/94 零触现针绿（rev17y 针不动＝1b 落裁）；G5 邻面册全绿（gate 8/plugin_registry 24/obs 21/bzone 7/gateway_status 18/meter_exit G1-G6/seq 8/daily 20/keys_pull 11/env_profile 17/monitor .venv 81/81＝O1 采钉在册；watchdog 白纸排除沿 Y2）。
- 灰度＝现网申报一枚在岗＝换码窗后生效窗开启＝/prompt 族九前缀落点由 relay upstream 改投门 target（现势 upstream 8787＝relay 等价投＝变沿最小＝G9 对读归换码窗工序）；本票零 bump＝版本针随 OPS-1214-NEEDLE 薄票换码窗前另笔。

## gate-registry-mechanism-absorb (2026-12-14) · TK-UNIGW-GATE-20261214-1：路由门禁＝门机制族吸收（K-7 抽取枝·内核五件②）＝gateway/gate_registry.py 五段骨架容器（门注册/开闭差分/探活/TTL/门亡账亡＋四空册挂腿注册面·G-1/2/3 甲三裁在册）＋collector_proxy 两问讯/转发腿（insert-only·两闸后分流前·缺省零注册＝现势逐字节对等）＋data-defs/gate-mechanism-note.md 机制面注记（GATEWAY_VERSION bump rev17x→rev17y）
- 供物体＝C2 EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1（六格＝签名面 19 枚闭集/docstring 逐字随段/零 C2 域 import 直证/行为等价回执/契约四键防混/ws fail-soft 具名）＝搬运随段勿剥注释在册；跨域直呼三枚处置＝want 参入口/doors_of_profile 编译面对位/_profile_refresh 挂点重挂；宿主形制差＝开门载体对位＝健康标志内联（无虚拟端口 site 面＝零新环零新线程律随迁）。
- 灰度＝缺省零注册＝问讯腿恒缺位＝现势对等沿 HOOK/LLMPROBE 先例＝零换窗需求；门转发腿生效＝C2 插件门注册在岗后＝另窗（载体②申报驱动接线随插件重构刀另票）。

## llmprobe-plugin-body (2026-12-14) · TK-UNIGW-LLMPROBE-20261214-1：B2 引擎观察面拆腿＝LLM 探针插件本体首件（gateway/plugins/llm_probe.py＋装载腿 plugin_bootstrap.py·插件 N 件家族第一枚·GATEWAY_VERSION 零 bump rev17x 不动）
- 一句话摘要：插件本体首件（设计 §四-2「B2＝可拆（探针插件）」判词实装·三候裁全甲＝P-1 甲双轨保留／P-2 ①甲静态装载腿／P-3 甲 gateway/plugins/ 子包）。新建 `gateway/plugins/__init__.py`＋`gateway/plugins/llm_probe.py`（引擎观察族三型解析 lineage/prom/llamacpp＋取数/引擎键/仪表小件**逐字节随迁**＝ast.dump 独立复核直证·import 面⊆stdlib 零内核模块·TTL 缓存零读写归内核·对引擎只 GET）＋`gateway/plugin_bootstrap.py`（内核侧装载腿＝静态显式 import＋register_hook("engine_live_provider", source="plugin:llm-probe")·fail-soft 永不 raise）；collector_proxy **insert-only 恰 11 行**（import 7＋main 挂载一问讯 4＝difflib tags={equal,insert} 直证·adapters 回落腿全保留＝双轨）；新建守卫册 `tests/selftest_llm_probe.py` 六格（T1 十臂双 fixture 逐字节对等钉／T2 TTL 不绕／T3 fail-soft／T4 红线 ast／T5 口径字面／T6 注册归因）。缺省零注册态＝零可见变化＝版本针不 bump；灰度＝in-process 装载链装载前后 engine_live 读数 json 逐字节等值直证。QA 节点4＝放行（绿·红0黄0备注2偏差1）＝写集五枚 exact⊆租约·GS-2 行键集零反转＝NAS B 区字节契约在场。SEATVOID 链＝原起草/签注席（resume 类型回落通用席）落盘件作废→有效架构席重认核 fbfd0b0＋租约重签（现势笔 ts22:42:11Z）＝偏差级注记「施工先于有效签注」如实入案（DEC-HOST-20261214-SEATVOID／LEASE-REISSUE 两笔在册）。

## dayproc-report-processization (2026-12-14) · TK-UNIGW-DAYPROC-20261214-1：日报调度族自 collector_proxy 整族退役＝reporting/daily_report.py `--loop` 独立常驻进程＋仓根 `start-daily-report.bat` 接启动链（重构薄票·B5 出内核·GATEWAY_VERSION bump rev17w→rev17x）
- 一句话摘要：B5 日报进程化（DEC-HOST-20261214-DAYPROC-ADJ 三候裁全甲）＝`_fire_daily`＋`_report_scheduler_loop`＋main 挂载腿（线程启挂＋stdout 行＋ledger-service.log 启动行内「daily report merged…」文案）＋docstring 说明段＋reporting sys.path 插入腿自 gateway/collector_proxy.py **整族摘除**（collector_proxy 日报族 grep 零命中收口＝出内核完全体）；`reporting/daily_report.py` **纯增段**加 `--loop` 常驻入口＝环体拆可注入函数（now_fn/sleep_fn/fire_fn）＝语义逐维对位旧调度环：boot check 补火一次→跨日 `(hour,minute)>=(report_hour,report_minute)` 触发→`time.sleep(20)`→异常吞一行归因永不炸环；`daily-report.log` 行制**字节兼容** `[{ts}] scheduler fired ({why})`／`scheduler ERROR: {traceback}`＝旧消费者不断；`run_daily` 幂等语义与报表内容面（build_report/html_report）**零触碰**（html_report.py diff 空＋daily_report.py 零删除行直证）；新建仓根 `start-daily-report.bat`（GBK+CRLF·沿 start-proxy.bat 形制＝锚路径自解析·零新 config 键）；守卫随动＝selftest_daily_report 四语义格＋日志行制字节兼容格（现 15 格零改＝20/20）＋selftest_proxy 版本针随 bump 改钉 rev17x（族针随册先例）。仓根受版本文件 10→11（bat 入册＝连带义务①白纸）。
- 灰度直证（施工窗内自证）：①`python reporting/daily_report.py --config config.json --loop` 起跑一拍＝`daily-report.log` 落 `[ts] scheduler fired (boot check)` 一行后终止进程（bat 起跑同判据同读数）；②同拍窗 CLI 二连＝37 枚 `usage-report-*.md` name/mtime/size/sha 全等＝**不产双报表**（run_daily 幂等白纸在岗态直证＝换码窗双跑最坏态）。
- 排期注记＝本票施工不需重启＝完工后重启窗与 rev17x 换码窗同窗合并（排期归主理沿票）；受守入册（watch-guard C 区条目）归 C2 受守口令运维笔不随票（SUBLEGSW 枝①先例）。

## wlretire-beat1-basic-keyed-legs (2026-12-13) · OPS-1213-WLRETIRE 拍一：前置兼容件＝Basic 取头改写腿＋401 凭据窗提示头＋switch_proxy /health 持 key 腿（维护票·normal 档·GATEWAY_VERSION 零 bump rev17v 不动·白名单四词号零触）
- 一句话摘要：白名单退役票（DEC-HOST-20261213-UNI-GATEWAY＋DEC-HOST-20261213-IPWL-RETIRE 执行链）三拍时序之**拍一＝前置兼容件**，本笔只落 S-2/S-3 兼容腿＋S-6 新增行为锁——**S-1 清零刀零字面落盘**（`_AUTH_ALLOW` 十枚／`_PROBE_ALLOW_ROUTES` 四枚／`_probe_ip_ok`／config 键 `probe_allow_ips` 现值零删零改＝grep 读数随回执），刀笔受 S-5 时序硬门（E-①A 回执＋E-②订阅腿首下发两枚验证候）。①**S-2 Basic 取头改写腿**＝collector_proxy.py 策略面新小函数 `_basic_key_view(headers)`：`Authorization: Basic <b64>`→base64 解码→冒号拆 user:pass＝key 取 password（浏览器原生凭据窗把 key 放 password 字段），pass 空取 user；解码失败/非 UTF-8/双空＝**诚实回落原 headers**（该请求走原判定零变）；产出视图＝原 headers 去 Authorization 行＋`x-api-key: <key>`＝喂 `_auth_ok` 与 `key_identity`（POST 顶闸/GET 兜底闸/chat hoist 三处＝改取头不改身份＝C2 R2-3⑤ 口径＝同 key 同 fp 同环＝零第二 auth 源＝decode 面不入 keyauth＝keyauth 整件 blob 零差分 148bc0d3）。GET/POST 两处 401 响应补 `WWW-Authenticate: Basic realm="gateway"` 头（两面恒加＝零路径判别；`_AUTH_401_BODY` 字节零动＝NAS 契约红线）。既有 Bearer/x-api-key/localStorage 腿零动＝两取头形制共存。②**S-3 switch_proxy /health 持 key 腿**＝health() 补 `Authorization: Bearer <key>`，key 载体＝环境变量 `TOKEN_LEDGER_GATEWAY_KEY`（候裁 H-1 主理已裁候选①＝沿 TOKEN_LEDGER_PYTHON 机况先例＝不入 config 键不入任何可同步文件＝泄漏面最小；消费者侧凭证非网关 auth 源＝S-3 具名登记）；无该环境变量＝请求照发不带 key＝腿诚实走既有错误面语义（ERR/401 可见＝禁静默当 PASS）。看门狗探活＝裸 TCP connect_ex＝天然零触＝ledger_watchdog.py／watchdog-launcher.py 整件 diff＝0。③**S-6 新增行为锁**＝selftest_proxy 新 rec `WLRETIRE basic face: prompt header + decode leg + no second source`＝白名单在场态可判子集四判项：GET/POST 既有 401 面带 WWW-Authenticate 头＋body 字节对等／Basic b64(":"+key) 非白名单 POST 面＝200 进闸／错 key Basic＝401 字节对等／解码失败回落走原判定＋user-field 腿＋静态反锁（decode 面在 collector_proxy 恰一枚＋两闸视图喂入＋keyauth 零 asic/base64 字样）；票 rec 中「GET /monitor 无 key＝401」属拍三态判据＝本次不落（白名单在场 GET /monitor 仍 200＝归因登记归拍三）。KEYPULL 静态锁 callsites 针随形改钉（三处 key_identity 视图入参＝family-needle 先例归因）。GATEWAY_VERSION 版本针不动（沿票 S-5 拍一）。selftest_proxy **93→94 只增不减**全绿；邻面对基线＝monitor 79/81／gateway_status 15/18／watchdog 47/48／registry 6/6／daily_report 15/15／meter_exit 6/6。INSTALL.md `TOKEN_LEDGER_GATEWAY_KEY` 释义行＝租约外候主理补（归因登记）。真机两场景取证（S-2 ③-9）属换码窗后工序＝本笔不触在岗 8080/8787。

## reject-ledger-ip-display (2026-12-11) · INTK-0008：鉴权拒绝台账查看面行上增来源 IP（直修双轨档·展示面·GATEWAY_VERSION 零 bump）
- 一句话摘要：决策者 22:01/22:03 两笔（「拒绝的日志应该直接记录上来源 IP」→「加上」）。取证定性＝数据面自 INTK-0001 分账起 IP 三处俱在（rec401 两处落盘 collector_proxy.py :1384-1387/:1671-1675＋stdout 计数行＋/ledger-rejects 原样回吐），唯一缺口＝monitor.js renderRejects 行不渲染 r.ip＝展示面直修档准入（零契约变更∧真根因钉死∧成文判据＝指令本身；架构席四指涉现读对账属实后签注）。租约＝lease-issuer 签发 hash 95beeb42（path_globs＝monitor/monitor.js＋tests/**；包级 config 跨盘 relpath 炸＝改经仓内 .scratch/sop/ 副本走通＝运行期噪音登记备查）。施工＝commit 61c5fe1 两文件＋20−1：renderRejects :805-806 ip muted 小字一枚＋selftest_monitor 静态锁纯追加一枚（colspan=9 恒五∧四处 IDS 闭集零触∧gateway/ 零触）。QA 独立现跑＝PASS 七判据全绿（判词 QA-ACCEPT-20261211-REJIP sha 6c43d4ad）＝monitor 81/81∧proxy 93/93∧编码 noBOM+CRLF 复探绿∧真机三面对齐（served 字节 sha[:16]＝工作区＝commit）＋node DOM smoke 渲染级实渲染 <span class="muted">192.168.31.197</span> 在位∧空 ip 不出空 span∧td 计数 18 行结构零变∧语义面闭扫零命中（ip 纯展示零准入效力＝沿 DEC-HOST-20261211-FG-TRUST-PROOF 口径）。静态 js＝按请求现读＝浏览器刷新即生效零重启。CHANGELOG/DECISIONS 本笔＋裁决册笔＝主理代记随收口 commit（黄-1 落账）。
## probe-allow-197-add-then-revert (2026-12-11) · .197 白名单误加→同轮回滚（违例登记＋机器面零变更终态）
- 一句话摘要：.197 拒行刷屏归因闭环＝NAS 侧查明 AI-Space001＝.197（浏览器会话轮询 /metrics+/slots 无凭据＝rejects 日账 1361 枚）。主理窗把「查明了，AI-Space001 是 197」（21:52）**身份陈述误读为放行裁定**，按 DEC-HOST-20261209-PROBE-IP-ALLOW 把 .197 追加进 `probe_allow_ips`；决策者戳破（21:56 原话「没必要给 197 白名单啊，拒绝了就对了」）＝**同轮回滚**，现值＝["192.168.31.230"] 逐字节回到误加前。违例定性＝呈拍查重闸同族反向形态＝把决策者输入自动升格为未拍的准入面变更（上轮呈拍选项 A/B/C 尚在候拍＝身份答复≠选项选定）。机器面终态＝config 零变更（白名单沿 [.230] 单枚）；.197 拒行照旧审计全落 rejects 账＝default-deny 正常工作。登记链＝本笔取代同时段 probe-allow-197-add 笔（该笔未出窗口即废＝不留生效痕迹于账外）。
## probekey-gate-admission (2026-12-11) · 算力池网关探测 key 准入＋运行树 key 册 fp 形制换算补齐（机器面直执·不出票·CHANGELOG 主理代记）
- 一句话摘要：算力池网关（192.168.31.230）转令＝新探测 key（fp 3cf17374）入本面准入环＝pool-fast 端到端消红最后一步。现场取证链＝rejects-2026-12-11 内 fp=3cf17374 拒行 7 枚（GET /v1/models 探针周期 ≈10 分钟）；同时暴露更深红堵点＝**19:50:35 换窗开机链上岗 rev17u fp 册读码后，data/auth-keys.json 仍是 Dec 8 旧裸 key 形制**→load_keybook 全行读不进→ring={}→stdout "key files present but hold no key -> rejecting"→本机主 key（31acd3ee）19:47-19:55 一并 401（拒行三枚在册）＝KEYSYM 票「运行树换算＋换窗重启」工序未随换窗执行＝即刻补救。工序：①备份 data/auth-keys.json.bak-20261212-probekey→册重写 fp8→label 平铺形制＝{9eb6250d:华成炀, 31acd3ee:陈翯, b21d2552:张春生, cb34e937:待命名-4（第四枚命名/退役候拍旧案沿存＝本轮只随形制前置）, 3cf17374:算力池网关-探测（本轮准入）, _usage:…}＝裸 key 自此不落盘。②config.json 归因两键增补＝key_snapshot_file=data/nas-key-snapshot.json＋key_snapshot_source_ips=["192.168.31.230"]（启用 OPS-1211-KEYPULL 间接面署名＝NASGateway/ UA ∧ 源 IP 合取防同机直连误标；快照文件缺席→indirect 行取 NASGW 面标签；拉取腿 key_snapshot_url 仍空＝整腿停用零联网面；归因专属零触鉴权闸＝auth_ok AST 零触碰；**此两键为执行代伴决，候主理可否决**）。③mtime 热读当轮生效＝零重启（分工常设令沿守＝本轮无需换窗）。真机坐实＝keyauth.key_ring 现跑 5 枚含 3cf17374；在岗真打 keyed GET /v1/models→200（主 key 恢复）＋免 key GET /v1/models→401（default-deny 完好）；池侧下一探针周期（≈20:10:44）起 3cf17374 不再新增拒行＝pool-fast 消红可观测点。机器面（data/＋config.json）不入 git＝本件零 commit。
## watchdog-launch-cwd-emptyfix (2026-12-11) · DEF-QA-20261211-CWDEMPTY（P2）：launch_ledger popen cwd 空串态落 HERE（QA 伴生缺陷票·直修施工·GATEWAY_VERSION 零 bump rev17u 不动）
- 一句话摘要：OPS-1212 主档 QA 独立验收 PASS 伴生出票＝:698 实现 `via_script["cwd"] if via_script else HERE` 与 DF S-1 规格 `or HERE` 不等价——read_proxy_launch 对合法 dict 缺 cwd 键／cwd="" 态返回 cwd=""（:432/:434/:439-440），三元只挡 None 不挡 ""，Popen(cwd="") 于 Windows 抛 WinError 123＝绝对 bat 无 cwd 键形制修前（3f67ee1 硬编码 HERE）可用、修后永不拉起＝小回归（在岗零实害＝生产无 proxy_launch 键）。改点一行＝`(via_script["cwd"] if via_script else HERE) or HERE`。**规格偏差呈报在册**＝票 §三-1 字面 `via_script["cwd"] or HERE` 不可实施（via_script=None 态＝缺省直起路由＋--launch-cmd 分支天天在走＝抛 TypeError＝与票 §四 字节对等边界＋回退六锁互斥），实施形＝守卫 or（None→HERE 字节对等 ∧ ""→HERE 缺陷修 ∧ 有效值原样），cwd 字段语义与 launch_guarded/launch_engine 收敛（那两处调用点恒非 None 故字面 or 成立）；偏差经工程席如实呈报→QA 小验收独立裁定（判词 QA-ACCEPT-20261212-CWDEMPTY）。锁＝selftest_watchdog 44→**48**（cap_launch shim 直证锁两枚：缺 cwd 键／cwd="" →popens cwd kw＝HERE；真机回归锁＝throwaway 19122/锁43982 绝对 bat 无 cwd 键→看门狗 --cycles 实跑 port_up True＝修前可用形制修后可用坐实＋端口/锁 free 断言＋夹具自清＋POSIX skip 行）。proxy 93/93 不恶化；五态回退锁沿册零触；编码 noBOM＋CRLF 两文件探针绿。commit b9493a0（只两文件）。CHANGELOG/MANIFEST 登记笔＝主理代记（裁决③成例沿续）。

## watchdog-proxy-launch-cwd (2026-12-11) · OPS-1212-CONTITLE：看门狗 bat 拉起路由真跑化——launch_ledger 消费 proxy_launch["cwd"]（直修·不出票·DF-20261211-CONTITLE · GATEWAY_VERSION 零 bump rev17u 不动）
- 一句话摘要：决策者戳破「看门狗拉起的服务窗口不带规范标题」＋主理开键实投即败（relaunch 死循环 16:21:52-16:24:25 日志在册→主理回退恢复直起）。根因（架构席改钉取证＝.scratch/DF-20261211-CONTITLE/ 探针 V1 rc=1 快退/V2 绝对路径存活对照）＝`launch_ledger` 消费 `read_proxy_launch()` 时**从不使用 via_script["cwd"]**，popen cwd 硬编码 HERE（gateway/）→ 键内相对路径 bat 按 gateway/ 解析找不到→cmd rc=1 快退→每冷却周期 relaunch 死循环＝**bat 拉起腿自 rev17c 落地起为纸面功能**（selftest_watchdog 对 proxy_launch 零用例实证）；主理主嫌疑面「CREATE_NEW_CONSOLE＋重定向 std 杀 cmd」经探针排除（该约束 6148f14 起已在岗合规）。唯一改点＝popen cwd 改 `via_script["cwd"] if via_script else HERE`（launch_guarded 同形制先例＝语义 2 行＋注释 3 行）＋`via_script = None` 初始化（--launch-cmd 分支防 NameError＝最小必需）。std 形制零改／cmd 选取零改／bat 本体零改（GBK+CRLF+title 合规实证在案）。**回退安全面锁死**＝无键/非 dict/非 list/空 cmd/空 token 五态→直起路由 cmd+cwd 逐项对等（新 rec 六枚＝DEC-HOST-20261210-PRODSEATS-NOAUTO 事件当天该路径刚救场＝字节对等＝fail-safe 零变）。**真机实拉起机锁三枚**（本缺陷根＝纸面验证→验收禁再纸面）＝throwaway 19120/锁 43980 配相对路径 bat（生产形制）→看门狗经真 bat 实拉起→端口起监听断言＋GetConsoleTitleW 窗口标题回读＝`[19120] OPS-1212 bat repro (关掉=停服务)` 逐字等值断言＋relaunch 日志在场断言（nt 分支＝POSIX skip 行在册）。selftest_watchdog **35→44**；proxy 主套 93/93 两跑不恶化；四邻对快照零增长（monitor 78/80 {gate_at×2}／gateway_status 15/18 {GS-2,4,5}／registry 6/6／daily_report 15/15）。GATEWAY_VERSION 零 bump＝collector_proxy 字节零变（架构席裁＝/capabilities 自报版本面无关看门狗·6148f14 同类先例）。生产在岗验证＝V-4 换窗后主理机况工序（config 落 proxy_launch 键→重启序→标题实测）＝候窗口令。CHANGELOG/MANIFEST 两笔＝主理代记（工程席读面被敏感值闸拦＝裁决③改派归因入回执）。



## keydist-snapshot-pull (2026-12-11) · OPS-1211-KEYPULL：NAS key 快照接收腿＝定时 pull 供给侧 → 只喂间接接入面标签归因（维护票·微档·rev bump rev17t→rev17u · 决策裁定 PD-20261211 接入面隔离署名）
- 一句话摘要：供给侧（compute-pool-gateway）就绪知会解锁的接收腿（INTK-IN-20261211-KEYDIST R-2 路由→…-SUPPLY 触发）。①**拉取腿**＝collector_proxy.py 新 daemon 线程 `keydist-snapshot-pull`（沿 _report_scheduler_loop 先例＝启动首拉＋每 key_snapshot_pull_interval_s（缺省 3600）再拉；总 catch 包装＝任何异常不杀进程不碰鉴权）GET key_snapshot_url（缺省空＝整腿停用＝行为与 rev17t 逐字节对等），携 X-Subscribe-Token 头（值取 config key_snapshot_token＝不入 git/日志/报错回显），timeout 10s；成功＝顶层 mapping 逐行过滤（脏行跳过、"_usage" 载体行**原样落盘不解析**＝S-4）后**原子写**（同目录 tmp＋os.replace）至 key_snapshot_file（缺省 data/key-snapshot.json＝运行树不入 git，随 config 目录展开）；失败闭集（非200/HTTPError/OSError·timeout/JSON 坏/顶层非映射）＝旧快照字节不动＋一行状态 stdout（仅类型名/状态码＝零 token 回显）＋下轮再试；供给侧不可达＝零影响＝不阻断任何在岗鉴权。②**归因链＝接入面隔离**（PD-1 三候选链被决策者裁定撤销＝「自持 key＝直接接入、NAS 网关＝间接接入，两套署名不混」）＝新面判定 `face_of(ua, ip)`（keyauth 归因策略面）：indirect＝UA 前缀 `NASGateway/` ∧ 连接源 IP ∈ 新键 key_snapshot_source_ips（缺省 []＝停用；精确 IPv4 沿 probe_allow_ips 先例；合取防同机直接接入流量误标＝单 IP 判必混面；spoof 最坏＝署名挪进对端册＝本面册不被污染）；direct 侧＝册 label→config key_labels→fp **现势链逐字节零变**（快照层零在场）；indirect 侧＝快照 label→不在册取 `NASGW` 面标签（不回落 fp 免混面）。`key_identity(headers, cfg, ip=None)` 缺省 None＝恒 direct（安全侧缺省）；三调用点（chat 主链/401 POST/401 GET）随勘补传 client_ip(self)＝台账回读 tag 直证接线在场（3b'-W）。key_tag 包装现仓零调用＝签名扩展零消费者触达。③**鉴权链零触碰**＝auth_ok/auth_ok_decide/key_ring 三函数 ast.dump 对 1cc01e2 逐枚相等（selftest 内机械反锁＝default-deny/fail-closed/键环比对语义零触）；**路径单用途负锁**＝key_snapshot_file ∈ auth_key_files＝快照层拒读＋拒拉（一本两用封堵供给侧 fp 误喂键环＝键环函数体零改）。④config.json.example 五键族＋释义随动（候裁-3/4 主理已裁改入租约）；手动刷新端点自决不建（S-5＝入站端点＝新攻击面）。selftest_proxy **81→93**：新 rec `keydist snapshot pull: face-isolated attribution + ring isolation` 锁族＝3a 拉取六态（含夹具实测 X-Subscribe-Token 头在场＋脏行过滤＋_usage 原样）／3a 五失败态（旧册字节不动＋零 token 回显）／3b' 面判定六形＋direct 零在场／3b'-W 完整 HTTP 腿台账回读 tag（间接取快照 label、同键无 UA 前缀取本地册 label＝防漏传 ip 静默失效）／3c 扩形两枚（快照 label 键 401 字节对等＋间接探针＝闸权与面判定解耦）／3d 路径单用途反锁＋键环函数零快照引用／3e 停用态（线程零命中＋overlay 缺席＝现势对等）／3f token 哨兵零命中（捕获面＋落盘面）／③-4 AST 零差分（git show 只读）／静态针（三调用点带 client_ip＋旧形零枚＋线程名/原子写/头注入在场＋读面不入策略件＋IP 零新增对 ANCHOR 差分）／③-7 六件编码守卫／③-8 版本针 rev17t=0/rev17u=1。KEYSYM 静态锁版本针随 bump 改钉 rev17u（沿 INTK-0080/0081 family-needle 先例＝自票字面针与 bump 构造性互斥＝归因在册）。回归对开工快照：proxy 主套只增不减（新锁族全绿；早期并发计时锁两枚 client disconnect/5-concurrent 本窗机器 flaky＝ANCHOR 副本对照取证随回执）；monitor 78/80 红集 {{gate_at 两枚}}／gateway_status 15/18 红集 {{GS-2,GS-4,GS-5}}／registry 6/6／daily_report 15/15 零增长。NAS 契约面零触碰；401 报文 `_AUTH_401_BODY` 字节零动；台账列结构/分页零触；在岗 8080/8787 零扰（产物＝盘上品，换窗＋token 注入＋五键落 config 归主理口令；供给侧真网联调＝本票＋OPS-1211 Runbook 两件齐呈窗口令）。UA 打标（PD-3）＝A 侧增量动作经主理呈拍＝打标未就位前全部流量归 direct＝现势对等＝无顺序依赖。

## keys-symmetry-keyauth (2026-12-11) · OPS-1211-KEYSYM：本仓 key 族提取 gateway/keyauth.py＋册形制一步切 fp 册（维护票·微档·DEC-HOST-20261211-KEY-SYMMETRY · rev bump rev17s→rev17t）
- 一句话摘要：裁定件 DEC-HOST-20261211-KEY-SYMMETRY（两终端网关＝各自仓内可复用 key 模块，契约面＋结构绝对对称）本面侧第一张票。①**搬家**＝collector_proxy.py 内 key 族（_raw_key :670／key_identity :684／key_tag :714／_load_keybook :741／_key_ring :774／_auth_ok :830／_auth_ok_decide :843／_KEY_RING_CACHE+STATE :737-738／main --fp 腿 :1933-1934）提取为独立模块 `gateway/keyauth.py`（与门面仓同名＝结构对称，禁跨仓共享文件）；搬家零变制＝函数体逐字节等值＋改名七对白名单（_raw_key→raw_key／_load_keybook→load_keybook／_key_ring→key_ring／_auth_ok→auth_ok／_auth_ok_decide→auth_ok_decide／_KEY_RING_CACHE→KEYS_CACHE／_KEY_RING_STATE→KEYS_STATE；key_identity／key_tag 同名）＋体内调用随动；本体留 import 腿＋别名绑定段（facade_gateway.py :2292-2303 先例＝调用点零改名）；`--fp` 工具腿改调 `keyauth.fp_tool_leg`（fp_of＋fp_tool_leg 与门面同名族，keyauth 直跑入口＝迁移工序 ① 用）。②**册形制一步切 fp 册**（票 ② 枝甲＝已裁方向）＝键册由 {{"keys": [{{"key","label"}}]}} 裸 key JSON 改 fp8→label 平铺 {{"<fp8>":"<label>",…,"_usage":"…"}}（与门面册/NAS 快照同形＝裸 key 不落盘）；load_keybook 形制面＝顶层映射必需、非 8 位小写十六进制行键／空 label 行＝脏行跳过、"_usage" 载体行不进闸面；键环改 {{fp: label}}；auth_ok_decide 改「sha256(raw 字节)[:8] ∈ 环键集」——**时序语义变更登记**：判定耗时不再与环内键数线性相关（现态 O(n) 恒时逐枚比对退场）、进入查集的输入为定长摘要＝比对面不携可变长 key 明文、无提前退出公共前缀通道、拒行面全量审计在案；本面环规模 <10＝不劣于现态。册未换而新码在岗＝全部读不进＝ring None＝default-deny 401（fail-closed 只错关不错开）。运行树 data/auth-keys.json 换算＋换窗重启＋在岗四态探针复跑＝主理换窗口令窗工序（本票产物＝盘上品）。③**三律对称**＝surrogateescape 字节面 encode＋鉴权总 catch fail-closed 两枚＋fp 律 sha256[:8] 本面两律 verbatim 随迁不丢（④-3 逐针锁：key_identity 与 decide 的 surrogateescape 律针＝2、auth_ok 总 catch＋return False、key_identity 总 catch＋return ("none","none") 全在场）；策略面留本体＝与门面「策略面不入 keyauth」口径对称（401 字节体／白名单／探活白名单／拒行读面／两处闸口接线＝keyauth 内六符号计数全 0 反锁）。④**selftest_proxy 78→81 只增不减**＝三枚新锁（`keyauth four-state auth probe`＝throwaway fp 册四态：无 key 401 字节对等／Bearer 200／x-api-key 200 透传 echo／错 key 401 字节对等＋脏册负锁＝裸 key 形制行按构造不进环＝fail-closed；`keyauth module: law-verbatim + policy-face-absent`＝律 verbatim 针＋策略面不在场反锁＋别名腿 ≥6（实测 9）＋compare_digest 两件调用成对归零＋版本锁 rev17s=0/rev17t=1；`KEYSYM encoding guard`＝keyauth/proxy/selftest noBOM＋全 CRLF、CHANGELOG BOM＋CRLF 既有态保持）；夹具面适配逐枚归因＝write_keybook 改 fp 册写入器（夹具面＝断言面零改）、AUTH_KEYS_CLOSURE 零改、KEYS-AS-DATA wrong-shape 锁构造随动（{{"keys":"not-a-list"}}→映射只含脏行＝环面空＝同语义）、dirty-row 锁构造随动（裸 key 行/大写 hex/短串/空 label/非十六进制＝fp 册脏行五型，断言语义零改）、INTK-0081 静态锁 digest 针 1→0＋keybook 针改钉别名绑定行、P0-fix 静态锁空集真空真登记（调用面归零＝字节面律改由 keyauth 逐针锁钉）。config.json.example 键册释义随动（候裁一枚＝主理放行判入租约）：fp 册形制说明＋"_usage" 载体行＋--fp 算指纹工序＋旧两形制退役申明。`GATEWAY_VERSION`＝rev17t。五套回归对开工快照零恶化（proxy **81/81**；monitor **78/80** 红集 {{gate_at 两枚}}＝§六 遗留在册；gateway_status **15/18** 红集 {{GS-2,GS-4,GS-5}}＝§六 遗留在册；registry 6/6；daily_report 15/15）。NAS 契约面零触碰＝_AUTH_401_BODY 字节体／三形态对话路径行为零变（DEC-HOST-20261208-NAS-CONTRACT-FROZEN）；在岗 8080/8787 零扰。门面侧对称差额＝知会件 EXT-20261211-KEYSYM-FACADE-NOTICE（R-2 surrogateescape／R-3 总 catch）经用户转递，其落点归其面自定。
## ledger-reject-split (2026-12-10) · INTK-0001 直修：鉴权拒绝分账＋计数分离（不出票·直修单 DF-INTK-20261210-LEDGERSPLIT · rev bump rev17r→rev17s）
- 一句话摘要：用户戳破台账「全部」视图混入 `none /favicon.ico` 等鉴权拒行（模型列 none＋token 全 –＝用量台账被拒行污染）。决策者裁定选项①「分账＋计数分离」。**写面**＝两处 rec401（POST 顶闸＋GET 兜底闸）落盘从 `requests-{day}.jsonl` 改落独立 `rejects-{day}.jsonl`（机制＝第二个 Recorder 实例沿 gate-events 先例＝零新机制），拒行字段集新增 `method`（GET/POST 可分辨），审计义务不减＝每次拒绝仍恰落一行＋stdout 计数行保留。**读面**＝`/ledger-recent` 的 rows 与 total 不再含任何 `auth_reject` 标记行——含当日 switch 前已写入 requests 文件的存量拒行（读取侧按行 marker 过滤＝不回填不改写历史文件；total 由物理行数改为按行过滤计数＝有界前向扫描纪律不变）；字节游标与分页语义零变化（游标＝字节偏移＝跳过行语义天然保持）。**计数面**＝`/ledger-recent` 响应新增 `auth_rejects` 字段＝rejects 文件行数＋当日 requests 文件存量拒行数（今日全量真值）；台账视图顶部新增「今日鉴权拒绝 N 条」按钮（＝查看面入口）。**查看面**＝新只读端点 `GET /ledger-rejects?limit&before`（读 rejects 日文件尾部，与 /ledger-recent 同款有界游标分页；不入 `_AUTH_ALLOW`/`_PROBE_ALLOW_ROUTES`＝default-deny 按分流位置覆盖＝免 key 401 字节对等沿 LEDGERALL S-2「placement 即保证」形制）；前端拒绝查看面复用现表壳（method 小字进时间列＝GET/POST 可辨）。台账表列结构与分页机制零动。selftest_proxy 75→**78**（三枚新锁＝V2 审计不少账锁：GET＋POST 各一拒→rejects 恰两行含 method GET/POST＋requests 零增长／V3＋V4 读面锁：存量拒行滤出 rows/total＋auth_rejects 求和对账／V4 查看锁：/ledger-rejects 带 key 200 免 key 401 字节对等）；既有断言同步一枚＝LEDGERALL ③-1 total 251→250＋③-1b count 251→250（分账后 probe 拒行不再入 requests 日文件＝直修单钉死唯一同步位）；INTK-0081 A wrong-key 锁读数源改 rejects 文件（断言面零改）；selftest_monitor 静态 harness IDS 补 `req-rej`（既有锁面零触碰＝徽章行断言天然绿）。五套回归对开工快照零增长（proxy 78/78；monitor 78/80 红集 {gate_at 两枚}＝§六 遗留项；gateway_status 15/18 红集 {GS-2,GS-4,GS-5}＝§六 遗留项；registry 6/6；daily_report 15/15）。已知边界＝历史日文件不回改不回填；daily_report 失败计数依数据源自动生效（分账后新日报告天然不含拒行）；拒绝查看面只服务当日 rejects 文件（存量拒行经计数面计入）。`GATEWAY_VERSION`＝rev17s。真机取证＝`.collab/evidence/20261210-ledgersplit-*`（两截图＋读数 JSON：台账视图无拒行＋顶部计数＋拒绝查看面 GET/POST 可辨）。

## auth-key-files-path-resolution 修复 (2026-12-08 23:1x, rev17r 运行态)

- **故障现象**：换窗到 rev17r 后，带正确 key 也 401（no-key 401 属预期，bearer 正确 key 仍 401 属故障）。
- **根因（rev17o 引入）**：`gateway/paths.py` 的 `PATH_FIELDS` 只展开 `out_dir/web_root/collector_script/log_dir/active_log` 五键，**`auth_key_files` 未纳入**。配置写相对路径 `data/auth-keys.json` 时按**进程 CWD（＝gateway/）**解析成 `gateway/data/auth-keys.json`（不存在）→ 键册不可读 → 按 A-3 fail-closed 全拒 → 所有非白名单路径 401。文档承诺的「相对路径按 config 文件目录解析」对 auth_key_files 失效。
- **修复**：`paths.py` 新增 `LIST_PATH_FIELDS = ("auth_key_files",)` 并在 `load_config` 内逐项 `expand_path`（list-of-paths 形态；不动 PATH_FIELDS 语义）。
- **验证**：`load_config` 后 `auth_key_files -> ['D:////Strata-toolkit////token-ledger-proxy////data////auth-keys.json']`；`_key_ring` → `ok keys=4`。运行态四态探针：no-key 401／Bearer 200／x-api-key 200／错 key 401／/monitor 200／/gateway/status 200；真打 chat 200。
- **运维教训登记**：换看门狗时使用 `taskkill /T` 导致子树连坐（反代＋引擎被一并终止），与「看门狗代码无 job object／子进程独立进程组」的静态结论不矛盾——`/T` 是 taskkill 侧显式递归，属操作选择错误。今后重启单件一律不带 `/T`，逐 PID 终止。

## bat-paths-local 追加：控制台标题规范随动 (2026-12-08)

- 用户规范（2026-12-08 22:51 原话在册 DEC-HOST-20261208-CONSOLE-TITLE）：`title [端口] 中文名（关掉=<后果>）`；看门狗类无端口用 `[看门狗]`；bat＝GBK 无 BOM＋CRLF＋含中文头部 `chcp 936 >nul`。
- 本仓两常驻 bat（start-proxy / watchdog-console）实样已合规（现跑核验逐字对上参考表）。
- 随动两件：`start.bat` 与运行树专属 `run-ledger-watchdog.bat` 的 `start "Token ledger watchdog"` 窗名 -> `"[看门狗] Token Ledger 总控看护（关掉=停看护）"`（与 watchdog-console 同字）；补 `chcp 936 >nul` 头（窗名含中文）。零服务重启。

## ledger-recent-webui (2026-12-08) · OPS-1208-LEDGERALL：WebUI「全部」读数源改网关台账＋分页（维护票·rev bump rev17q→rev17r）
- 一句话摘要：WebUI「最近请求」的「全部」按钮此前＝引擎 /metrics 环形缓冲（容量 12）的空操作展开（kept 恒 12＝无意义）。按用户裁定（DEC-HOST-20261208-LEDGERALL）改读**网关自己的台账**：网关新增只读端点 `GET /ledger-recent?limit=N&before=<游标>`（读**当日** `requests-YYYY-MM-DD.jsonl` 尾部，缺省 100 条/页、上限 500 钳制；**seek 回溯 64 KiB 分块有界读取＝禁整文件读入**，游标＝字节偏移＝页间必不重叠必不丢条；行指纹＝位置，与时间戳无关）；端点**不入鉴权白名单**＝default-deny 闸按分流位置天然覆盖（免 key＝401 字节对等，代码零例外）；前端「全部」＝读数源切换：默认视图＝引擎 12 条**零变化**（slice(0,12) verbatim＋`/metrics?requests=all` 旧取数删除＝不留双路），点「全部」调 /ledger-recent 拉第一页（100 条）渲染进现表列（映射：ts＋key 人名进时间列、prompt/cached/gen/decode_tok_s/gen_ms 对齐既有列、无值列显 –、route 小字进时间列；auth_reject/401 行标「拒」红徽章**标注不隐藏**＝S-4），下一页按钮文案「台账（第 N 页 · 共 M 条）」＋滚动到底自动加载；游标耗尽＝按钮收起。selftest_proxy 68→**72**（四枚新锁＝③-1 免 key 401 字节＋带 key 200＋limit 钳 500／③-1b 钳制读数／③-2 三页不重叠不丢条倒序单调／③-3 3.8 MB 台账页响应 0.008s＝有界读取坐实）；selftest_monitor 79→**80**（静态锁一枚＝引擎 slice(0,12) verbatim＋旧 ?requests=all 不在场＋/ledger-recent 取数＋before 游标＋拒行徽章在场）；真机目检三件（throwaway 19099＋真当日台账 3,440 行副本＋假引擎 12 条）＝默认 12 条→点「全部」DOM 100 行含「机主」人名行与「拒」徽章→下一页 DOM 200 行→回「只看最近」复原 12 条。`GATEWAY_VERSION`＝rev17r。INTK-0081 static 锁版本针随 bump 改 family 形式（rev17q 字面针与 bump 构造性互斥＝沿 INTK-0080 先例·归因入回执）。E 面＝NAS/引擎契约零触碰（/metrics 转发面零动，引擎只被默认视图按旧样消费）。
## gateway-key-auth-keys-as-data (2026-12-08) · OPS-1208-GWKEYAUTH P0 追补：键册结构化 JSON（DEC-HOST-20261208-KEYS-AS-DATA · rev bump rev17p→rev17q）
- 一句话摘要：用户裁定（原话）「团队成员名字只是 key 的配套附加字段，我认为之前的 txt 的秘钥本本身就不是正确的配置方式，而应该使用 json 或者 yaml 实现真正的数据入库」——P0 根因面**重定性**＝不是「中文行混进 txt」这一表层，而是**行式文本承载不了「key＋人名」结构数据**（无 schema、表头/注释/键值三态混写必然出脏行）。据此 `auth_key_files` 语义升级＝**键册 JSON**：每条目形制 `{"keys": [{"key": "sk-…", "label": "人名"}, …]}`，逐条取 key（须非空 ASCII str）label 选填；**S-1 的 strip／跳注释／冒号右取规则整体废除**（不留 txt 兼容枝＝不养两套）；JSON 解析失败／形制错＝该册视为读不到（逐册 fail-closed，其余册照常供键）；mtime 热读保持（per-request，`_gate_params` 前例零线程）。**label 归一**＝`key_identity` 的标签查表改由键册 label 派生（fp＝sha256(key)[:8] 现算、人名随键走＝数据入库的语义落点），config `key_labels` 指纹表降为兼容覆盖层（键册有 label 用 label → 无则回退 key_labels → 再无则 fp）。P0 两条纵深防御保留不变＝字节面比对（两侧 `encode("utf-8","surrogateescape")` 后 `hmac.compare_digest`）＋鉴权全程 try→401 fail-closed（JSON 挡脏数据，try 挡运行时意外）。测试夹具同步 JSON 化＝closure 键册（11 枚 fake key＋label）、中文 label 合法册、坏形制册、脏条目册（空 key／非 ASCII key／非 dict／缺 key 字段）。新锁四枚＝`KEYS-AS-DATA` 中文 label 合法键 200／错键 401 字节等；台账 label 取自键册（证明 label 优先级压过 config key_labels）；坏形制册不贡献＋旧 txt 形态＝读不到（fail-closed）；脏条目跳过不炸且余键可用（非 ASCII 凭据 401 而非断连）。static 锁补两针＝旧 txt token 规则 `line.split(":", 1)[1]` 计数 **0**＋`_load_keybook` 在场 **1**（机械钉「不留双格式」）。selftest_proxy 65→**68**；四套回归不恶化（monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18 红集 {GS-2,GS-4,GS-5} 不变）。`GATEWAY_VERSION`＝**rev17q**（键册 JSON 化占号：rev17p 已在岗跑 P0 修，本笔改数据形制＝功能变更单独占号）。config.template 缺省 `auth_key_files` 改 `["data/auth-keys.json"]`＋注释同步 JSON 形制／落位指引／旧 txt 不再解析。运维注意＝旧 txt 键文件现一律读不到（fail-closed 全拒），换 rev17q 前须先落一份 JSON 键册。
## gateway-key-auth-p0 (2026-12-08) · OPS-1208-GWKEYAUTH P0：鉴权闸非 ASCII 键崩溃修（线上断服·rev bump rev17o→rev17p）
- 一句话摘要：rev17o 上在岗后**任何带 key 的请求一律断连**（`RemoteDisconnected`／客户端零响应；白名单径正常）。根因坐实两段＝①真实键文件 `C:/Work/LLM/Basalt/team-keys.txt` 第 1 行是 `Strata 团队密钥（4 把 …）2026-11-04`（首行形态现读＝ASCII 前缀＋CJK＋日期，**无冒号**），S-1 解析规则「无冒号即整行为候选 key」把该中文表头整行收进键环；②`hmac.compare_digest` 传入 str 且任一侧含非 ASCII 字符即抛 `TypeError: comparing strings with non-ASCII characters is not supported`，异常从 do_POST/do_GET 的鉴权判定穿到连接层＝socket 直关＝客户端看到「无响应」（比 401 更糟）。盲区成因＝施工期 harness tmp 键文件是纯 ASCII 11 枚闭集，未镜像真实键文件形态＝62 锁全绿没抓到。修法三件（缺一不可）＝①**比对改字节面**：两侧统一 `.encode("utf-8", "surrogateescape")` 后 `hmac.compare_digest`（bytes 无字符集限制，仍恒时）；②**解析侧过滤**：S-1 规则补「跳过非 ASCII 行」（表头/注释性中文行），ASCII 且非空才算候选 key，`api-key.txt` 裸 key 行仍整行取；③**鉴权路径异常一律 fail-closed**：`_auth_ok` 拆为 fail-closed 总闸（`try/except Exception`→False→401）＋`_auth_ok_decide` 判定体，`key_identity`（在 401 落账路径上二次调用）同步加 try/except→("none","none")＝**任何异常绝不允许穿透到连接层**，401 恒定字节体必达。新锁三枚（机械兑现本次盲区）＝`P0-fix static`（每条 `hmac.compare_digest` 调用点须同行/邻行 `encode("utf-8"`＝grep 锁）／`P0-fix` 非 ASCII 表头键环（夹具显式放一行中文表头镜像真实 team-keys.txt 形态→合法 key 仍 200、错 key 仍 401 字节等）／`P0-fix` 鉴权路径异常→401 永不丢连接（黑盒构造＝`auth_key_files` 放非路径对象使键环查询抛 TypeError，断言响应是干净 401 字节体而非 DROPPED，白名单 /health 仍 200）。selftest_proxy 62→65；四套回归不恶化（monitor 79/79、registry 6/6、daily_report 15/15、gateway_status 15/18 红集 {GS-2,GS-4,GS-5} 不变）。`GATEWAY_VERSION`＝rev17p（修 bug 占号）。纪律＝不 push；在岗 8080 重启归主理。
## gateway-key-auth-gate (2026-12-08) · OPS-1208-GWKEYAUTH：网关补装 key 鉴权闸 default-deny（安全缺陷修复票·紧急·rev bump rev17o）
- 一句话摘要：审计坐实（INTK-0081）＝引擎多 key 补丁撤除后全链路零鉴权、网关听 0.0.0.0:8080＝局域网免 key 可用（用户实测免 key chat 200；主理＋架构现探免 key GET /metrics＝200 运行读数裸奔）——网关入口补装 **default-deny 鉴权闸（H-1 主理裁）**：白名单闭集十径代码硬钉免 key 放行（/capabilities /v1/capabilities /gateway/status /ext.json /monitor /monitor.js /monitor.css /monitor-sprite.svg /ext.js /health），**其余全部路径（POST 与 GET，含 /v1/*、控制面 /unload /sleep /tokenize、读数面 /metrics、控制台 /）必须携 key**＝反向白名单闭掉敞口不留另票。提 key＝`key_identity` 同源单点（Authorization: Bearer／x-api-key，scheme 大小写不敏感＝A-2 一个提取口径一个身份）；键集＝`auth_key_files`（缺省 Basalt `team-keys.txt`＋`api-key.txt`）并集＝逐行 strip／跳空行与 `#` 注释／冒号右取 token／**mtime 热读改 key 免重启**；比较仅 `hmac.compare_digest`（③-4 反锁禁 ==）；键文件全不可读＝**fail-closed** 全拒（A-3，补文件即热恢复）；校验失败＝本机合成 401 **模块级 verbatim bytes 常量**字节对等引擎 0.7.1 形态 `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`（NAS 报错解析不改＝硬裁沿例）＋台账一行（error=401＋auth_reject＋fp＋ip＋route＝审计链）＋stdout 计数行（零键明文）。**无开关直接生效**（A-5 安全闸不设关）；闸在 gate acquire 之前＋urlopen 之前＝不占槽不排队不产生上游流量（gate untouched 锁钉）；与 absorb_engine_contract 零耦合（A-4）。NAS 断供风险排除＝三日台账 11502 行全带 fp（②-0-4 实证）。selftest_proxy 53→62（S-3 新锁九枚＝static／gate untouched／热读换键／错键 401 字节＋台账行／无 key chat+responses 顶闸覆盖／双 header 过闸／白名单六径无 key 200／default-deny GET /metrics＋POST /unload 401 零上游命中／A-3 fail-closed）；既有 53 枚适配＝harness tmp 键文件注入（11 枚 marker/字面键闭集＝H-2 主案）＋post()/raw 面补 marker key（:876/:948 两枚＝票枚举＋raw_sse/判据⑦×2/fit2x/roomsynth/respnative/respfit200/chatsynth/c2×3/garbage/badjson 等施工现撞枚＝逐枚归因在回执·断言逻辑零改）。已知边界五枚在册票④（控制台页浏览器直访需 key＝敞口闭合的定义性代价等）。`GATEWAY_VERSION`＝rev17o；在岗 8080 换 rev17o＝主理候窗重启（本票无 flag＝部署即生效）。

## gateway-absorb-contract (2026-12-08) · OPS-1208-GWABSORB：网关吸收 Basalt 引擎契约补丁 A/B/C/D（维护票·微档·rev bump rev17m→rev17n）
- 一句话摘要：Basalt fork 完全还原上游 v0.7.1，其 serve 层六条契约补丁移交本网关吸收（DEC-HOST-20261208-GWABSORB，交接件 `.collab/evidence/gateway-absorb-contract-patches-20261208.md`）——**A** context-fit 重放：网关捕引擎 400→按 v0.7.1 钉死句法解析引擎回传余量（`at most {R} here`＝零自算）→改 max 字段单发重放→照常 200，二次 400 终态透传（限单发防环，A-1 机制裁＝非转发前预检）；**B** Anthropic 溢出文案合成（仅 /v1/messages）：锚命中时按 fork `anthropic_text` 逐字复刻转写（关键词句＋原句拼接），wrapper `{"error":{"type":"invalid_request_error","message":…}}` 与 fork 现态逐字对等；**C** 三形态形状选择：messages 合成／chat 纯透传不注水／responses 原生形状（自带 code/param）透传＋fit 重放枝（_pass_post 内，无台账行沿语义）；**D** 台账 rec 新增可选 `fit` 字段（from/to/prompt/context）＋stdout 一行贴合日志（对等 fork shortening_note）；**E/F** 源码实证＝v0.7.1 原生/网关零消费＝零施工，验证项入换窗回归（③-9）。**NAS 契约面冻结硬裁（DEC-HOST-20261208-NAS-CONTRACT-FROZEN）在册**＝⟦确定当前修改，一定不要触碰和 NAS 的契约面⟧＝三形态合成/重放/透传结果字段闭集与 fork 现态相等（不多不少）＝S-4 C2 字段闭集对等硬闸锁钉。新键 `absorb_engine_contract` 缺省 false＝部署即零行为变（flag 关态三形态含 patch 句式 400 一律字节等透传＝A-5「一次只动一边」机制化）；置 true＝引擎补丁撤除换窗同批部署动作（主理候窗，重启在岗 8080 归主理）。撤销顺序 F→E→D→A+B+C。锚 miss＝fail-open 透传（A-2，绝不合成未知 400）；合成/重放只在 `responded`＋`gate_headers_sent` 双 False 面；gate/SSE 节奏/CL 纪律零动。selftest_proxy 45→53（S-4 新锁八枚＝A 重放×2／B 合成／C 字节对等透传／C2 字段闭集硬闸／A-2 fail-open／A-5 flag 关态＋静态锁一枚）；四回归不恶化（monitor 79/registry 6/daily_report 15 全绿；gateway_status 15/18 在岗红 {GS-2,GS-4,GS-5}＝rev17m engine_live 既成漂移沿开端读数，归因 H-3 另案）。已知边界五枚如实登记于票④（gate 心跳叠合／responses 重放无台账行／CTX_SLACK=8 跨仓钉死／其余路径不吸收／fit 后引擎独立 400 终态）。`GATEWAY_VERSION`＝rev17n。

## gpu-hist-sink (2026-12-07) · INTK-0079：GPU/PCIe 波形历史下沉后端环形缓冲（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户戳破「显卡卡片上的利用率线形图明显没有对应上显卡实际工作的周期」——三根因现读坐实＝R-a 时间轴不同族（速度卡吃引擎 history，GPU 卡吃前端本地每 ext 拍 push）＋R-b 节拍失真（后端 GPU 采样 2s、前端 1s 每拍无条件 push＝每读数重复入缓冲 2 次；主理连采 20 拍见 ×4 重复同族）＋R-c 隐藏断档（标签页隐藏 10s 空拍不 push＝隐藏期波形压缩消失，后端采样却持续跑）。根修＝历史下沉后端与速度卡同族：Sampler 新增按 uuid 的 `_gpu_hist`/`_pcie_hist`（deque maxlen 180＝6min 窗，只在 GPU 拍 append 一次、缺采补 0、消失卡随拍清退），/ext.json 发布三新键 `gpu_hist`/`pcie_hist`/`gpu_hist_step`（发布＝新 list 拷贝＝S-6/P-8 逐行拷贝纪律同款）；renderGpus/renderPcie 波形优先吃后端历史、旧「每 ext 拍无条件 push」路径删除、本地 hist 仅作旧后端回退枝；版式/徽章/small/通栏/PCIe 常驻线语义（db30599）零动只换数据源；速度/CPU/RAM/硬盘/网卡波形零动。selftest 76→79（静态锁一枚＝js 两分支 verbatim＋旧无门 push 不在场反锁＋py 缓冲与发布键 verbatim；行为锁两枚＝GPU 拍唯一 append＋三键发布拷贝不漂移＋消失 uuid 随拍清退）；四回归＋daily_report 不回归（proxy 47/gateway_status 18/registry 6/watchdog 35/daily_report 15）。取证（临时 19099 真采样实例·不触在岗 8080）＝ext.json 连采 6 拍 gpu_hist 长度 5→10 逐拍 +1 无重复失真（对比改前每读数 ×2/×4）＋浏览器波形 d 长 415→514/12s（按 2s 节拍增长）＋两视口截图与版式判据 fixed5 同口径全绿（32px/32px、通栏全宽 256.66、徽章 12px、small 14px×9）。如实登记：1920 卡 gpu-14zvcij 左列 offW122<scrollW131＝util 两位数＋徽章形态命中五更已登记「预算收窄命中即另票」既有边界（本案零触该面）；在岗 8080 仍跑旧后端＝前端走回退枝兼容，重启归主理部署动作。契约面＝/ext.json 仅新增三可选键（旧消费面零影响），`GATEWAY_VERSION` 不 bump（rev17k 不动）。
## gate-curve-card-removal (2026-12-07)

「排队闸 · 等待」会话差分曲线卡（OPS-1206-MONFE S-5）经用户裁定撤销。裁定原话（2026-12-07 11:2x）：「既然我从来没有让在卡片列表里增加排队闸卡片，还不赶紧去掉？保持和远程 git 相同版本」。
定性：该卡＝席位自发起产品分析件 P-6 借维护票快车道长出的界面净新增面，未经人类界面裁定（裁决册零 MONFE 笔、票面候裁段无新增卡候裁点）；案型已递他域工单 EXT-2026-12-07-百工维护票界面缝隙三案-v1（T-1..T-3）。

- monitor/monitor.js：renderGateCurve 及 gate 差分缓冲全部移除；pruneStaleGateCard gate 区豁免集清空（在岗页缓存里的 card-gate-curve 残留随下一拍清除）。
- tests/selftest_monitor.py：断言5 反转反锁（curve probe 恒空＋源码零 card-gate-curve 字面）；S-3 闸两文案断言（状态卡 state-gate 行）与「闸 Ns」新鲜度文案保留——属状态卡非曲线卡，不在撤除射程。
- 回归：74/76＝改动前基线持平（ext.json gate_at 两条红＝MONFE 存量红，stash 对拍实证，非本次引入）。
- 契约零触：/ext.json gate 段与 gate_at 推送零改动（数据面保留＝日报 T+1 与 NAS 消费不受影响），GATEWAY_VERSION rev17k 不动。

## config-example-rename (2026-12-07) · 样例件更名 config.template.json→config.json.example（直修·用户裁定）
- 一句话摘要：用户裁定「config.template.json→config.json.example 才是符合我们习惯的样例定义，避免直接使用 json 形成误读」——`.json` 后缀易被误读为现行配置件；改 `example` 后缀＝业界通用样例语义。git mv 在册（rename 不裂史）；随动面＝`bootstrap.py`（TEMPLATE 常量＋提示文案两处）、`.gitignore`:2 注释、`docs/STRUCTURE.md` 三处（模板例外面＋白名单条款括注＋**机检命令** `grep -v '^config.json.example$'`）、`MANIFEST.md` 第一节节名行；历史节（CHANGELOG/MANIFEST 旧笔）零回改＝当时名实在册。仓根白名单机检复跑＝恰九行绿；运行树同改名＋`bootstrap.py --check` 全绿；`config.json` gitignore 域零触。契约零变（rev17k 不动）、服务零重启。
## bats-dehardcoded (2026-12-07) · 启动脚本解释器链全机化（直修·不出票·用户裁定同轨）
- 一句话摘要：用户裁定「本地环境路径应该走配置，而非硬编码，否则这个网关部署到任何一个终端都要重复一次这个错误，而 config 本身不进 git，我们可以只提供一个 example 即可」——上一节 `bat-paths-local` 的修法仍把本机 venv 路径作缺省回落写进了共享仓四件 bat＝本机机况仍入仓＝与 2026-11-24「机况不入共享仓」裁定冲突，本节矫正。终态解释器链＝两级全机通用：`%TOKEN_LEDGER_PYTHON%`（用户环境变量，INSTALL.md:71 既有口径）→ 回落 `python`；四件（`start-proxy.bat`／`start.bat`／`gateway/watchdog-console.bat`／运行树 `run-ledger-watchdog.bat`）内零 `D:\Strata` 字面，两树同哈希。配置面既有体制零新立：`config.json` 已在 `.gitignore`:4、`config.template.json`＋`config-examples/` 两机样例在册、`engine_launch.cmd` 等机况键已在 config；本次＝把体制外漏网的最后四处硬编码收进体制。契约零变（rev17k 不动）、服务零重启。
## bat-paths-local (2026-12-07) · 脚本路径按本机为准（直修·不出票）
- 一句话摘要：用户裁定「本机运行时和开发仓是已经合并了对吗？那么 .bat 的路径肯定要按本机为准」——三处写死路径在本机全不存在（`C:\Work\LLM\...` 与 `C:\Work\Projects\...` 均为历史机位），改为本机语义：`start-proxy.bat` 解释器 → `%TOKEN_LEDGER_PYTHON%`（缺省回落 `D:\Strata\.venv\Scripts\python.exe`，末级仍回落 `python`）；`gateway/watchdog-console.bat` 的 `cd /d C:\Work\Projects\...`＋硬编码解释器 → `cd /d "%~dp0"`＋同一解释器解析链；运行树专属 `run-ledger-watchdog.bat` 仍指向迁移前的根 `ledger_watchdog.py` → `%~dp0gateway\ledger_watchdog.py`（ROOTLAYOUT 迁移后的真实位置）。编码保持 GBK＋CRLF（`chcp 936` 下中文不乱码），两树逐字节复核同哈希。干跑实测（不启服务）：`PY_RESOLVED=D:\Strata\.venv\Scripts\python.exe`（EXISTS）、解释器 Python 3.13.14。契约零变（`GATEWAY_VERSION` rev17k 不动）；服务零重启——看门狗直拉 `collector_proxy.py`（config 无 `proxy_launch` 键），三件均不在在跑路径上；console 脚本另增「非运行树」拦截（上一级无 config.json 即打印提示并退出，防在开发仓副本上起一个无配置的看门狗）。；`start.bat` 同步本机化（裸 `python` → `%PY%` 同一解释器链，提示行的 `switch_proxy.py` 补 `gateway/` 前缀）——venv 解释器干跑 `bootstrap.py --check` 全绿（psutil／nvidia-smi 可用，仅 8080 已监听与 key_labels 未填两条常规注意）。
## pcie-allslots (2026-12-06) · INTK-0078：PCIe 卡波形全插槽线条常驻（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户原话「PCIe 卡应该同时把所有插槽的线条一起画出来，而不是读数显示谁才显示谁」——读码坐实＝`renderPcie` 历史虽按 uuid 每卡分桶，但图面 `series = leadUid ? [lead] : []` 只画本轮读速最大的一条线＋每 tick 单线换色重绘＝「读数显示谁才显示谁」的确切机制；修法＝`series = gpus.map((g,i) => {uid, color: SERIES_COLORS[i%6], values: hist.pcie[uid]})` 每张在页 GPU 各画一条、按枚举序固定取色（与领先色块同取色式），缺数沿例由 `push(v==null→0)` 补零＝空闲卡平线常驻不消失，卡数变化时 `built`（mline 数≠series 数）判据自动重建；删除 leadUid 局部与单线 `setAttribute("stroke", leadColor)` 重绘；大数字（lead 即时读速＋GenN ×N）与小字两行（当前最高读速＋色块＋卡名）语义零动；「所有插槽」＝页内实际可画集合＝全部在页 GPU 卡＝数据面可画集合无出入（monitor_ext.py 每卡 pcie_rx_mb 采集零触碰＝未扩采集面）。selftest 75→76（原 rev5 rec 标题去 lead-line only＋新增 INTK-0078 rec＝series 逐卡 map verbatim／lead-only series 与单线换色重绘双反锁禁回归）；四回归不回归（proxy 47 / gateway_status 18 / registry 6 / watchdog 35）。真机两视口取证（前缀 `20261206-pcie-allslots-`）＝1400/1920 `.mline` 计数 == GPU 卡数 == 2 恒等、两线颜色 #10b981/#f59e0b、两线 d 非空（4090 近空闲轮其线仍常驻 d 长 307/606）＝线条恒在不随读数增删；换脑生效 curl /monitor.js diff=0。契约零变（`monitor_ext.py`/`gateway/**`/`monitor.html` diff＝0、`GATEWAY_VERSION` 不 bump＝rev17k 不动）。

## gpu-label-followup-r5 (2026-12-06) · INTK-0076 追加五更：徽章字号复原跨卡统一（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户五更（「MCDM 和 WDDM 的字号和之前也不一样了吧」）——三更徽章收字枝（`padding:0 6px;font-size:10px;gap:3px`）的字号/点距覆盖侵入未授权面＝徽章文字尺寸不得变；修正＝该规则改写只留 `padding:0 6px`（收窄不动文字尺寸＝授权枝），font-size/gap 覆盖删除回归共享 12px/6px。宽度账按四更（small 统一 14px）后重算（探针实测 1920 四卡行）：徽章全参数复原（padding 10）need 255 余仅 1.7px＝贴边弃；枝① padding 收窄＝pad8 need 244（余 12.7）／pad6 need 240（余 16.7）＝选定（三更 pad 值保持）；枝② gap 8→6（单用 need 235）与枝③合用未触（枝①已达标）。判据＝全卡型徽章 computed fontSize 对拍表两视口＝12px ×3 唯一值（gpu MCDM/WDDM＋disk NVME SSD 跨卡一致；padding 差异 gpu 6 vs disk 10＝授权枝①结果文字零差）＋单位 small 对拍表保持 14px ×9＋三更判据全保持（30.8/30.8 @1400、32/32 @1920、badgeInValueRow/subHasBadge=false/psSlotExists=false/通栏全宽/edgeMargin=4/零溢出 leftOffW==scrollW）。selftest 75/75（三更锁内收字规则 verbatim 改 padding-only＋新增五更反锁＝`font-size:10px;gap:3px` 字面不在场）；四套回归不回归（proxy 47 / gateway_status 18 / registry 6 / daily_report 15）；取证两视口截图＋JSON 前缀 `20261206-gpulabel-fixed5-`；契约零变（rev17k 不动）。

## gpu-label-followup-r4 (2026-12-06) · INTK-0076 追加四更：大字区单位小字跨卡统一（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户四更（「大字区域内的单位小字字号每张卡片没有统一！看起来你把速度卡、显卡卡的相关小字都缩小了？！」）——现状取证坐实不统一精确形态＝显卡卡右列 `-pv` 单位 small 走 GPUOVERFLOW gpu 作用域覆盖（12px/margin 2px）vs 全部其余 small 共享 14px/margin 4px（含显卡卡自身左列 `%`）；git 历史核查＝共享 `.st-metric__value small` 规则自 rev8 逐字未动＝速度卡未被实际改动，不统一仅由该覆盖造成。修法＝删除该 small 覆盖一条，显卡卡单位回归共享 14px/4px（字号与 margin 均以共享为准＝统一口径）；gpu 族规则计数 5→4。防溢真数账（1920 四卡行探针）：统一前 need 227/208，统一后 237/218 ≤ 内容区 256.7（右列 pvScrollW 117→127，余 19.7px）零溢出＝徽章再收/gap 微调区域外枝未触、small 差异化与小字通栏区与徽章落位零触；GPUFIT `flex:0 0 auto`＋4px 呼吸恒等式保持（edgeMargin=4）。selftest 75/75（GPUOVERFLOW rec 沿例＝small 覆盖字面反转为不在场断言＋两 rec 计数锁 5→4）；取证两视口＝全卡型 small 读数表 14px×9 唯一值（1400/1920 同）＋三更判据全保持（badgeInValueRow/通栏全宽/psSlotExists=false/edgeMargin=4/零溢出）＋截图目检单位视觉一致，前缀 `20261206-gpulabel-fixed4-`；四套回归不回归（proxy 47 / gateway_status 18 / registry 6 / daily_report 15）。契约零变（`GATEWAY_VERSION` rev17k 不动）。

## gpu-label-followup-r3 (2026-12-06) · INTK-0076 三更纠正（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户第三枚纠正令（「MCDM 和 WDDM 为什么又给放下面去了？！……我的需求从始至终没让动一点点小字区域的版式！」）——二更把模式徽章挪挂通栏明细尾部＝把通栏小字变相改回双栏＝违已裁边界；返工＝①徽章回大字行内联原位（原始 GPUSPLIT 形制「94% ● MCDM」恢复，`v.innerHTML` 尾部徽章拼接复原、`setSub(id+"-s", …)` 纯 textContent 复原、二更 `s.innerHTML`＋`.st-metric__sub .st-badge` css 删除）；②小字通栏版式零动（`splitSub:false` 结构保持＝大字行两列＋通栏明细＋-ps 不产出）；③1920 宽度冲突在小字区之外按实测选型：徽章原尺寸内联实测 need 264＞256.7 溢出→候选实测 a 收字（padding 10→6/字号 12→10/gap 6→3＝246≤256.7 余 10.7）选定，a+b（gap 8→6）仅再省 2px 弃，c 降右列字号（违刚裁字号对齐）/d 换行（形态跳变）未触，`.metrics` grid 全局禁动零触＝新增 css 一条 gpu 作用域 `.speed-values .st-metric__value .st-badge{padding:0 6px;font-size:10px;gap:3px}`。selftest 75/75（三更锁改写＝徽章回 -v verbatim＋小字行无徽章双反锁＋css 收字规则 verbatim＋gpu 族计数 4→5；node 行为锁改判＝-v 含 MCDM／-s 不含 MCDM／-ps 不存在）。真机两视口取证（前缀 `20261206-gpulabel-fixed3-`）＝1400 左右 30.8/30.8、1920 左右 32/32、badgeInValueRow=true×4（y 区间与大数字行重叠）、subHasBadge=false×4、-ps 不存在×4、通栏 284/256.7 全宽、edgeMargin=4、零溢出、截图目检徽章不重叠右值无破版；四套回归不回归（proxy 47 / gateway_status 18 / registry 6 / daily_report 15）。契约零变（`monitor_ext.py`/`gateway/**`/`monitor.html` diff＝0、`GATEWAY_VERSION` 不 bump＝rev17k 不动）。

## gpu-label-followup (2026-12-06) · INTK-0075 追加修正·二更收口（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX 同轨）
- 一句话摘要：用户验收戳破两枚视觉缺陷（「显存实际占用数据的字号都不对，下方还有"显存"两个字占了下方右侧一大块空间」）＋二更裁定（「为什么要保留骨架槽位？……底部小字部分根本就不应该分成左右两端，只有大字部分参考速度卡片！」）——D-1＝显卡卡右列大数字字号被 GPUOVERFLOW 的 22px 钳制压小（左列走共享 clamp(20px,2.2vw,32px) 档），该上限系已被真机证伪的估算级预算＝删除该 font-size 钳制规则，右列回归共享大数字阶梯；GPUOVERFLOW 另两条真数有效规则（gap 8＋small 12px）与 GPUFIT 两条保留。D-2 结构级（一更「splitLabel 置空＝槽位空挂」被用户裁定作废）＝显卡卡不走「两列各挂 sub」形制：cardHtml 新增 `splitSub:false` 分支（大字行仍两列 -v/-pv 参考速度卡；其下明细小字＝卡级通栏单行，-s 提到 .speed-values 之外；`-ps` 槽对显卡卡**不产出**＝非空挂），速度/CPU 卡路径语义零触碰；模式徽章从左列大数字 nowrap span 挪挂通栏明细尾部（真数账：1920 内容区 256.7，右列 32px 档固宽 116.8＋gap 8＋左列 nowrap 含徽章固宽 152＝276.8＞256.7 必溢＝徽章必须移出；移出后左列 132/151（1920）、162/180（1400）零溢出）。css 补一条 `.st-metric__sub .st-badge{vertical-align:middle}`（徽章居中不撑行·仅显卡卡命中）。selftest_monitor 74→75（新锁一枚＝通栏 -s 模板＋徽章挂通栏尾部 verbatim＋共享阶梯 css 锁＋sub-badge css 锁＋`setSub(id + "-s", parts.join` 计数 2→1；GPUOVERFLOW/GPUFIT 两 rec 计数锁 5→4 沿例同步＋钳制字面不在场断言；GPUSPLIT skeleton 锁改 `splitSub: false` verbatim；node 行为锁沿例改判＝`-ps` 元素不存在断言＋明细/徽章并入 -s innerHTML）；真机两视口取证（前缀 `20261206-gpulabel-fixed2-`）＝1400x900 左右字号 30.8/30.8、1920x1080 左右 32/32、`-ps` 元素不存在、通栏明细宽 284.0/256.7==内容区全宽、徽章在明细尾部、edgeMargin=4、逐卡 offW==scrollW 零溢出、截图目检无破版无重叠；四套回归不回归（proxy 47 / gateway_status 18 / registry 6 / daily_report 15）。契约零变（`monitor_ext.py`/`gateway/**`/`monitor.html` diff＝0、`GATEWAY_VERSION` 不 bump＝rev17k 不动）。一更（空挂方案）取证在册 `20261206-gpulabel-fixed-geometry.json`；二更收口读数＝`20261206-gpulabel-fixed2-geometry.json`。

## gpu-fit (2026-12-06) · INTK-0075（直修·不出票·DEC-HOST-20261206-GPUFIT-DIRECTFIX）
- 一句话摘要：二修 /monitor 显卡卡右列溢出——前票字号阶梯真机坐实生效（右列 22px）但溢出照旧，根因＝`.speed-values > div{min-width:0}` 允许右列被压到 nowrap 内容固宽（真机 93px）之下（真机容器仅 46px）；修法＝css 两条显卡卡专属规则（`[data-mx-section="gpu"]`：右列 `flex:0 0 auto` 不可压缩固宽＋右列值 `padding-right:var(--st-s-1)` 4px 贴边呼吸量），前票三条保留不覆盖；js 零触碰（monitor.js 整件 diff＝0）、契约零变（monitor_ext.py diff＝0、`GATEWAY_VERSION` 不 bump＝不占 rev 号）、速度/CPU 等卡选择器不匹配零影响。宽度预算改真机真数（取证 json 1400x900：内容区 284／右列固宽 93／左列可用 179）。selftest_monitor 73→74（新增 css 规则锁一枚＋GPUOVERFLOW 计数锁 3→5 同步一枚＝A-5 沿例）；真机两视口（1400x900／1920x1080）截图＋DOM 几何读数取证＝③-9 必交物入机械闸；四套回归不回归（proxy 47 / gateway_status 18 / registry 6 / daily_report 15）。

## port-preflight (2026-12-06) · OPS-1206-PORTPREFLIGHT
- 一句话摘要：selftest_proxy 起测前端口占用预检（`port_free` connect 探针 UP_PORT/PX_PORT，占用即 `occupant_report` 报占用 PID／命令行＋快速失败退出码 2＝本轮零子进程零 temp 不留新孤儿）＋子进程树登记自清（`CHILD_PROCS` 两处 Popen 登记＋finally 全量 `taskkill /T /F` 树级终止）＋假占用拦截锁两枚（`__main__` 前置闸门＝本进程 bind 18080 假占→子进程跑 main 必拦退出码 2＋标记＋快耗 <15s；主套静态账锁一枚）；`--reap-orphans` 特征定向自清默认关（只杀命令行含 selftest 特征且 PID≠自身者）。网关零改动、契约零变、既有用例语义零动（`GATEWAY_VERSION` 不 bump＝不占 rev 号）。selftest_proxy 46→47（主套新 rec 1 枚；闸门 1 枚为退出码级不入 RESULT 账）；四套回归不回归（monitor 73 / gateway_status 18 / registry 6 / daily_report 15）。

## gpu-overflow-fix (2026-12-06) · OPS-1206-GPUOVERFLOW
- 一句话摘要：修 /monitor 显卡卡主数据行右列（显存大数字＋「 / N GB」单位）溢出卡框——css 三规则仅作用显卡卡（`[data-mx-section="gpu"]`：右列字号阶梯 clamp(18px,1.9vw,22px)、单位 small 12px＋margin 2px、两列间距 8px），js 零触碰（monitor.js 整件 diff＝0）、契约零变（monitor_ext.py diff＝0、`GATEWAY_VERSION` 不 bump＝不占 rev 号）、速度/CPU 等卡选择器不匹配零影响。selftest_monitor 72→73（新增 css 规则锁一枚）；五套回归不回归（monitor 73 / proxy 46 / gateway_status 18 / registry 6 / daily_report 15）。

## gpu-card-layout (2026-12-06) · OPS-1206-GPUSPLIT
- 一句话摘要：/monitor 显卡卡显存读数升主数据行右列（速度卡同款双列结构，cardHtml 新增 `splitValue` 机制·不产 `-sp2` 波形组），副行删「X / Y GB」显存段，缺数降级右列「–」；零 CSS、零契约、零 /ext.json 字段变化（`monitor_ext.py` diff＝0、网关代码零改动、`GATEWAY_VERSION` 不 bump＝不占 rev 号）。selftest_monitor 67→72（静态锁三枚＋node 行为锁两枚）；五套回归不回归（monitor 72 / proxy 46 / gateway_status 18 / registry 6 / daily_report 15）。

## monitor-label (2026-12-06) · OPS-1206-GPUDEDUP
- 一句话摘要：/monitor 显卡卡副行显存量文案去「 显存」二字（「X / Y GB 显存」→「X / Y GB」），消与后段「显存利用率」的「显存 · 显存」连排重复；纯前端渲染层单行文案改，零契约变更（/ext.json 键面零触、网关代码零改动、`GATEWAY_VERSION` 不 bump＝不占 rev 号）。「显存利用率」段零变；五套回归不回归（monitor 67 / proxy 46 / gateway_status 18 / registry 6 / daily_report 15）。

## monitor-cadence (2026-12-06) · OPS-1206-MONFE
- 一句话摘要：取数分频（/ext.json 1s·/metrics+/slots 2.5s 时戳门控单循环）＋标签页隐藏 10s 空拍降频（visibilitychange 门控·回前台即时缩回全速）＋状态行如实性（硬件/闸新鲜度秒差＋在岗反代版本一次性拉 /v1/capabilities）＋闸「自本页打开」会话差分曲线＋snapshot 发布逐行拷贝竞态一行修（monitor_ext.py 仅两行：gate_at＋竞态）。
- /ext.json 仅新增可选键 `gate_at`（gate 推送时刻；gate 段缺席时一并缺席）；/gateway/status envelope 五字段＋ports 行闭集、/v1/capabilities、/health、/ports、/metrics、/slots 透传形态零触碰，NAS 消费面零改动；`GATEWAY_VERSION` 不 bump（rev17k 不动）。selftest_monitor 57→67（S-7 七项＋静态锁、harness 三模式在场、gate 缺席不含 gate_at 三项辅登记）；五套回归不回归（proxy 46/gateway_status 18/registry 6/daily_report 15/watchdog 35）。

## (2026-11-23) · OPS-1123-ROOTLAYOUT-T1 仓根分层迁移
- 仓根收敛白名单九件（H-8 裁①：`start-proxy.bat` 留根入列），代码与数据下沉 `gateway/` `monitor/` `reporting/` `data-defs/` 五区（17 条 git mv 全 rename 在册）＋全部引用链随动；`docs/STRUCTURE.md`＋`.workbuddy/swb-anchor` 建档收口。
- **GATEWAY_VERSION 零 bump（rev17k 不动＝无功能变更）**；六套自测套数不变（proxy 46 / watchdog 31 / monitor 57 / daily_report 15 / registry 6 / gateway_status 18）。明细见 MANIFEST 2.32 节。

## rev17k (2026-11-23) · OPS-1123-GWSTATUS
- 新增只读路由 `GET /gateway/status`（unified-status/v0·NAS 算力池对接）：envelope 五字段（schema/machine_id/domain/generated_at/ports）＋ports 行契约（vport/engine/gpu_bind/vram_gb/available/current_tasks）；`available = serving − Gate.inflight` 进程内合成（serving＝闸 limit 或引擎启动配置槽位，皆不可得→null）；speed_bias 无档案＝整字段缺席（v1 一律缺席，不填 1.0）；gpu_bind/vram_gb 只认 config 可选键 `machine_profile` 申报，缺位 null（不推断）；machine_id＝config 可选键，空/缺退 `socket.gethostname()`。只读：零 upstream 流量、零账本行、零 gate 事件，沿 /health 无鉴权先例。
- selftest 两条入册：`tests/selftest_gateway_status.py`（新增·import 直调桩法·GS-1～GS-5·18/18）＋`tests/selftest_proxy.py` 新增在岗用例 `T-GS:route /gateway/status live shape`（45→46）。
- `GATEWAY_VERSION` rev17i→rev17k（rev17j 已被 DOCSRENAME 拍占用＝网关代码零改动拍；本票实变更新取 rev17k）。`/capabilities` 的 gateway.version 自动跟随。
- 既有路由零改（/health、/ext.json、/capabilities、/monitor*、/v1/*）；四套回归不回归：proxy 46/46、watchdog 31 passed 0 failed、monitor 57/57、daily_report 15/15（辅套 registry 6/6 旁证）。

## registry-contract-v2 (2026-11-23) · OPS-1123-LOADSWEEP-T1（registry 契约扩展 · 不占 rev 号）
- `benchmark-registry.json`：契约扩展＝顶层 `schema_version: 2`＋`contract_note`（layer 行族语义自述：anchor/map/calibration）；两条既有 `bench-6x256k-v1` 记录迁移为 map 行，尾部追加 `layer`/`template_id`/`model_pack`/`engine_version`/`scalars`(三槽位全 null)/`scalars_note` 六键；全部旧键旧值字节冻结（append-only）。
- `tests/selftest_registry.py` 入册：schema 校验＋旧值不变锁＋/capabilities 响应结构与透传锁（import 直调桩 handler，不起服务、不触在岗端口），6/6。
- `/capabilities` 响应结构不变（registry 整包透传）；网关代码 diff＝0 行，`GATEWAY_VERSION` 不动（不占 rev 号）。

## rev17j (2026-11-23)
- `SKILL.md` → `INSTALL.md`（git rename）：该文件是给任意操作者（人类或宿主 Agent）的仓根部署工序文档，命名与 Strata 官方 INSTALL.md 对齐；原名易被误解为「依赖 Agent 平台环境的通用 skill 工具」。同时摘除 frontmatter（name/description/agent_created——平台 skill 装载器的标志物，本包不发布为平台 skill）。正文开头加声明：本文件不是 skill 包；运行时对 Agent 平台零依赖（依赖方向刻意单向，不得逆转）。
- `README.md`「Agent 部署入口」节引用同步改名。

## rev17i (2026-11-23)
- GET /capabilities + /v1/capabilities: gateway self-description for NAS compute-pool schedulers, symmetric to the split-gateway facade. Reports gateway version, endpoints, admission gate state (enabled / max_concurrency), engine parallel slots + concurrency_ceiling, live queue, routable flag, engine /health passthrough, and versioned benchmark registry (benchmark-registry.json, template bench-6x256k-v1).
- Concurrency semantics explicit: LLM decode-slot parallelism, NOT comparable to DiT-instance lane counts.
- config.json gained engine_launch_config (disclosure only; gate_follow remains the sole tuning consumer).


倒序登记本包历次改动。详细逐项改动对照表见 `MANIFEST.md` 第二节；本文件只做人读摘要，不重复展开。

---

## 2026-11-22（rev17a）· 引擎看护首查修复：`last_engine_launch` 初始化 0.0 → None（缺陷修复）

- **症状**：重启实机验证时发现——开机后看门狗 27 秒内不拉引擎（日志显示宽限期剩 32.6s 起步），而本看门狗从未拉过引擎，宽限无从谈起。
- **根因**：`last_engine_launch` 初始化 0.0，宽限判定 `now - last_engine_launch < grace` 里 `now = time.monotonic()` 在 Windows 开机早期取值很小（本次实测开机后系统单调钟仅 ~85s），grace=120s 时首查被虚假宽限吞掉。慢开机（monotonic 大）不触发＝潜伏缺陷，快开机必中。
- **修复**：初始化 `None`＝本进程从未拉过引擎，开机首查立即放行；grace 只约束"自己拉过之后"的窗口。语义与注释同步。
- **实证链**：本机 01:32:26 开机→启动目录单入口 VBS 自动拉起看门狗（rev17 单入口自启首次实机通过）→首查被假宽限吞→01:34:26 才拉引擎→90 秒后端 8787 就绪＝期间"本地后端连不上"的直接原因。反代 8080 同理由看门狗 01:33:53 秒补岗，用户侧断连窗口≈开机到看门狗上岗约 1.5 分钟。
- **验证**：`selftest_watchdog.py` 31/31（既有宽限集成断言不回归）。

---

## 2026-11-22（rev17）· 看门狗引擎看护：一快捷方式拉起全套（看门狗→反代＋后端引擎）（功能新增 · 四套全绿）

- **现象/动机**：人类令（逐字要义）：「升级看门狗，同时看守反代和反代沟通的后端，并且当前具体使用 Strata 还是 Basalt 后端，直接在看门狗程序配置，Windows 启动目录里只需要放一个拉起看门狗的快捷方式即可把全套服务拉起来」。此前引擎自启挂在另一条登录自启链上（Strata autostart.bat），与看门狗两条自启并存＝引擎崩了反代空转、自启面双入口。
- **改动**（`ledger_watchdog.py`＋`config.template.json`＋`selftest_watchdog.py`；`collector_proxy.py`/`monitor*` 零触碰）：
  1. 四配置键（每轮热读，改值不重启）：`guard_engine`（缺省 **false**＝行为与 rev16 逐字节一致）、`engine_backend`（"strata"/"basalt"，日志标注＋配置自述）、`engine_launch`（`{cmd: argv 数组, cwd 支持 @here/@pkg/~}`）、`engine_grace_s`（缺省 120s，引擎刚拉起后宽限静默——模型加载期端口本就关着，防重复拉爆显存）。
  2. 引擎探测＝从 `upstream` URL 解析尾端口（与 listen 同法，支持 IPv6 括号形制），raw TCP 与反代同法；纪律沿例：健康端口永不触碰、引擎一律本看门狗 detached 子进程、cooldown＋grace 双限速、看护异常不拖垮反代循环（独立 try）。
  3. 启动日志明示两态：`engine guard ON: backend=… probe=…grace=…`／`engine guard off`；cmd 非法（非列表/空/含非字符串项）＝当轮静默关闸不崩循环。
- **与既有看护划界**：Strata 官方壳自带引擎 restart（tries=3），用 Strata 时 `guard_engine` 保持 false 勿双看护；Basalt 的 serve→engine 看护只兜"serve 壳内引擎"，serve 壳进程本身没人看——Basalt 部署面开 guard。引擎切换/重启仍走人类窗口（`switch_proxy.py` 有会话硬拒绝纪律延伸到引擎＝人类拍板）。
- **selftest**：watchdog 套 **16→31**（看护单测 8＝缺省关/无 cmd 关/四键解析/尾端口含路径与 IPv6/非法 cmd 两项关/坏配置不崩；集成 7＝缺省日志态/热开闸不重启/拉起/日志标注/宽限期抑制二拉（计数=1）/宽限后单次补拉（计数=2）/反代假服务全程存活）。proxy **45/45**、monitor **57/57**、daily_report **15/15** 回归全绿。
- **边界（不粉饰）**：引擎带外启动（人肉 bat）后看门狗不认领其进程所有权，仍按端口探测；grace 期内引擎真死＝最多晚 grace 秒补岗；双看门狗交接窗口内引擎探测短暂空窗（看门狗锁切换既有语义）。

---

## 2026-11-22（本地补丁 · 未推送）· 反代控制台输出独立落 `collector-proxy.log`

- **症状**：客户端请求中途断开时，Python `socketserver` 会往子进程 stderr 打整段 traceback；此前子进程 stdout/stderr 与看门狗自己的日志共用 `ledger-watchdog.log`，把 probe/relaunch 这些运维第一眼要看的行埋掉。
- **改动**：`ledger_watchdog.py` 的 `launch_ledger()` 把子进程输出改到 `<日志目录>/collector-proxy.log`（`CHILD_LOG_NAME` 常量）；`Popen` 后关闭父进程持有的文件句柄，修掉每次重启泄漏一个 fd 的老问题。
- **不动面**：看门狗自身日志、重启判定、端口与锁语义全部不变；子进程仍 `DETACHED_PROCESS`，仍由看门狗单独养活。
- **验证**：`selftest_watchdog.py` 16/16、`bootstrap.py --selftest` 三套全绿。
- **生效时点**：无需停机——新代码在下一次看门狗/反代重启（含重开机）时接管；改动前已在跑的进程仍写旧文件，直到它自己换代。
---

## 2026-11-21（更名）· 仓名/包名 strata-ledger-proxy → token-ledger-proxy（决策者拍板 · 功能代码零触碰）

- **动机**：旧名无 llm/token/usage 任一搜索词，外部发现性最弱；曾议「保留 strata」口径作废。
- **改动面**：GitHub 远程仓改名（旧链接自动重定向）；服务示例三件改名＋VBS 解释器变量 `TOKEN_LEDGER_PYTHON`（旧名 `STRATA_PYTHON` 保留退路）；配置模板/样例 `name` 键；README/SKILL clone 地址与标题（新标题保留 Strata/Basalt 兼容关键词）；argparse 描述、sprite 注释、start.bat 窗口标题（GBK+CRLF 不动）。明细＝MANIFEST 2.27。
- **不动面**：`tickets/` 历史票与 CHANGELOG/MANIFEST 历史节旧名（append-only 证据如实性）；在岗机器本地 `config.json` 与已装旧自启件（行为不变）。

---

## 2026-11-19（rev16）· 双后端支持：Basalt 启动配置闸解析＋监视页逐槽状态＋进度条速度表退路（功能新增 · 四套全绿 · 2026-11-21 转正）

- **来源与形态说明（如实登记）**：本 rev 四文件改动发生在运行时部署面（`D:/Strata-toolkit/`）而非本地仓＝部署面裸改窗口实例；2026-11-21 对拍发现后按「仓为基底＋四较新文件覆盖」合回本地仓（备份＝`strata-ledger-proxy-BACKUP-20261121`），commit `542eb74` 曾带 `(wip)` 标记，本节即转正登记，历史 commit 不回改。
- **改动**（`collector_proxy.py`＋`monitor.js`＋`monitor.html`＋`selftest_monitor.py`；`monitor_ext.py`/`daily_report.py` 零触碰）：
  1. `_strata_parallel_parse` 识别 Basalt 启动配置形态：无顶层 `parallel`、值在 `models[].parallel`——Basalt 单显存一轮一脑，在岗条目不可从文件判定，闸取各条目有效值 **max**（闸只卡上限，沿 INTK-0003 裁定）；无有效 parallel 的条目按单发语义贡献 1；两形态皆无＝读失败退 None→静态兜底，绝不猜。
  2. 监视页闸态固定行（人类 2026-11-19 口径）：一行常驻＝最大并发＋各状态实际进程数（basalt `/slots` 带 `state`→「读取 n · 生成 n」；Strata `/slots` 仅 `is_processing`→退「运行 n」不谎报拆态；`/slots` 不可得退 live 聚合单跑语义）＋闸排队＋引擎排队。
  3. 进度条两口径：引擎报 `max_tokens`→完成度（Strata 路）；不报（basalt `live.max_tokens=None` 实测在案）→绿条退速度表，基线 227 tok/s＝本机 basalt 单流满载实测锚点 226.9（压测报告 N=1 在册），条长＝当前 tok/s ÷ 基线每秒实时动。
  4. `fetchSlots()`＝2.5s 超时 abort、带 key、两引擎同路径不同形状（形状归渲染端）；`monitor.html` 增 `state-gate` 锚点行。
- **selftest**：monitor **57/57**（新增闸行三态断言：无 slots／basalt 逐槽／Strata 聚合）；proxy **45/45**、watchdog **16 passed 0 failed**、daily_report **15/15** 回归全绿（2026-11-21 转正时复跑读数）。

---

## 2026-11-19（rev15）· 监视页排队显示改版：独立「等待中」卡撤销、并入顶部模型状态卡＋汇总行日期口径（人类直令 · 四套全绿）

- **现象**：人类 13:45 令（逐字要义）：「等待中卡片根本没有意义……直接放在顶部的模型状态即可！里面不是有个队列吗？只需要区分网关队列还是引擎队列，以及在实际有排队的时候，往标签里面放一个数字即可」。另一令（INTK-0010）：汇总行「自 周二00:21」跨周歧义，「至少应该（实际年月日期）」。
- **改动**（`monitor.js`＋`selftest_monitor.py`＋文档，`monitor_ext.py`/`collector_proxy.py` 零触碰）：
  1. 独立「等待中」卡（rev10 `renderGate`）撤销——`card-gate` 不再产出，旧在岗页缓存残留由每 tick prune 清除。
  2. 顶部模型状态卡承载两队列：排队徽标任一队列 >0 即亮并带数字（`排队 N`，N＝引擎 queued＋网关 gate queued）；标签行按来源区分——「网关队列 N 个在等闸」／「引擎队列 N 个在排队」／双队列并存「排队 N（网关 a · 引擎 b）」。数据源两路本就分置（`/metrics live.queued` vs `/ext.json gate.queued`），口径不混。
  3. 汇总行起始时刻 `{weekday,hour,minute}` → 写死可锁格式 `YYYY-MM-DD HH:MM`（手写 pad，不用 `toLocaleString`——带选项读数随浏览器 locale 变、不可逐字锁，票 A-1）。前后样张：「自 周二00:21：…」→「自 2025-12-17 06:41：…」（票 `2026-11-19-ledger-monitor-date` S-1）。
- **selftest**：monitor 套 gate 段断言反转改版（独立卡永不出现＋状态卡标签承载「网关队列」字样＋归零回退 idle）＋S-2 两枚（静态锁写死两行逐字节＋smoke 行为断言 `^自 \d{4}-\d{2}-\d{2} \d{2}:\d{2}：\d` 不含「周」），**56/56 PASS**；proxy 45/45、watchdog 16/0、daily_report 15/15 回归全绿。红线机检：`monitor.js` 对基线删除行＝1（S-1 单点）、`weekday:` 计数＝0。
- **同日追加（INTK-0011·16:09）**：「网卡合计」独立行撤销（rev8 起老块 `mx-note`，同款低信息量独立块）——每网卡卡已带 ↓/↑ 明细；仅无已连接网卡时留一条状态提示（补 `data-mx-section="net"` 防残留）；`sumDown/sumUp` 死变量清理。monitor 套 56/56 复跑绿。
- **生效时机**：monitor.js/monitor.html 每请求现读磁盘（`_read_asset`）——同步在岗即生效，**不依赖换脑**。

## 2026-11-19（rev13）· 日报补排队闸拦截三指标：`## 排队闸拦截统计` 节四态口径（功能新增 · 四套全绿）

- **现象**：rev12 闸事件日志已落但日报未消费（rev12 票④明示「日报消费 gate-events＝另票后置」）。人类 00:19 令（INTK-0007 逐字）：「网关日报需要补充报告当前拦截入栈次数，拦截请求的最长等待时间和平均等待时间」。
- **改动**：`daily_report.py` 新增 `## 排队闸拦截统计` 节（落位＝「覆盖窗口」后、「按小时分布」前），**纯插入**（diff 对既有行删除/修改＝0，`build_report` 签名不变，幂等/skip/`--day`/`--all`/`--reported` 机制零触碰）。三指标＝拦截入栈次数（当日 `gate-events-<day>.jsonl` 的 `queued` 行数）、最长等待／平均等待（当日 `released` 行 `waited_ms` 的 max/mean，ms 取整展示＋秒括号一位小数）。四态状态机两态禁混淆：A 有当日事件文件→三指标＋补充观察列（released 总数／强制放行数／心跳合计）＋跨日口径标注（「N 项等待自前日跨入」，按文件日归属不做跨文件 join）；B 无事件文件但当日总账有 `queue_wait_ms` 行→**回填口径**（从总账同源字段派生三指标＋显式标注非逐事件日志口径）；C1 无文件无佐证且生成时刻 config 静态关闸→「闸未启用」文案不出数字；C2 无文件无佐证且 config 开闸（含 gate_follow）→三指标 0／—＋口径注。C1/C2 均带「开闸判定按日报生成时刻 config 现值，回填历史日时该判定可能失真」诚实标注。闸统计节只出聚合计数与统计量，不逐请求列出（隐私红线沿 rev12）。新独立测试套 `selftest_daily_report.py`（fixture 驱动、纯标准库、无网络不起服务）15 断言全绿；`bootstrap.py` REQUIRED 加一行。**上线不依赖 rev12 换脑**：四态验收全部测试环境 fixture 化。**在岗 11-18 及以前逐请求闸数据不可恢复**（换脑前的在岗脑不产 gate-events 文件）→该期间日报三指标走**回填口径**（总账 `queue_wait_ms` 同源证据＋降级标注；禁编造≠禁回填），11-16 起该字段行数 0/3/226/31 实测在册。
- **selftest**：新套 `selftest_daily_report.py` **15/15 PASS**；既有三套零触碰原样通过——proxy **45/45**（`grep -c '^PASS  gate:'`＝23 不增不减）、monitor **54/54**、watchdog **16 passed 0 failed**。红线机检：`git diff f775864 -- daily_report.py` 删除行＝**0**（纯增量）；`collector_proxy.py` diff＝0；幂等机制面（`skip|force=|pending`）diff 零命中。MANIFEST 2.24。网页报表/监视页消费 gate-events＝仍另票后置；在岗生效随下次换脑/部署（主理人排窗）。


## 2026-11-18（rev12）· 排队闸拦截事件独立日志：每个入栈请求留「核实在飞＋放行决策」证据，与记账账本严格分离（功能新增 · 三套全绿）

- **现象**：闸按 limit 守住路数时，「拦截真实发生」只在总账请求行 `queue_wait_ms` 字段＋ext.json 瞬时快照里体现，不成事件流——快照回答「此刻有没有人排队」，回答不了「今天拦了几次、拦了谁、等了多久、有没有等死被强发」，更证明不了「每次入栈请求网关都核实过在飞数并做过放行/排队决策」。人类 08:02 令（INTK-0005 逐字）：「如果真实出现了拦截，我希望你能够做成独立的日志」；08:04 补令（续 INTK-0005）：「让我能够确定，你对每次入栈请求都做到了核实在飞进程并决策是否放行，不要和记账日志放在一起」。
- **改动**：新独立事件日志 `data/gate-events-YYYY-MM-DD.jsonl`（Recorder 加 `prefix` 参复用总账同族机制＝按天分文件、append-only、line-buffered、行锁纪律、构造不建文件）。三形态闭集：快路 `admitted` 一行（含临界区内 `inflight_at_decision` 读数＋`limit` 快照）；被拦 `queued`（进闸瞬间，含当次读数）＋`released`（放行/强发，含 `waited_ms`/`heartbeats` 实发帧数/`forced` 强发可辨识）。决策读点写死＝`Gate.acquire` 临界区内取局部量（快路在 `inflight += 1` 前、入队同锁内），发事件一律 off-lock（写盘 I/O 禁入锁）。挂点＝acquire 尾参 `on_event`（默认 None 既有调用零改）＋Handler `_gate_event` 闭包＋`key_identity` 上提复用（同请求值逐位相同）。`main()` 挂 `Handler.gate_rec = Recorder(out, "gate-events")`——闸关 acquire 不跑＝零事件零文件零新字节（缺省零回归红线）。**红线六（补令字面）＝记账/决策分离**：`event/seq/inflight_at_decision/heartbeats/forced` 禁入 `requests-*.jsonl` 键面，总账 rec 字典零新增键（机检 diff `rec[` 加行＝0＋断言内总账 scan）；`queue_wait_ms` 保留不动、双写互证、事件日志＝拦截/决策查证权威源。隐私闭集：三形态字段写死＋禁记请求体内容（可辨识面＝route/model/key/fp 同总账口径）。无新配置键（闸开才有事件，加开关＝加死面）。
- **闸核心冻结（`git diff -w` token 闭集口径）**：`inflight`/`_waiters`/`_seq`/`queued`/`waited_total`/`beat_total`/`_cond.wait|notify`/`release()`/`snapshot()` 全部 token 行零改动（±行＝0）；唯一被允许的语义面触碰＝快路 `return 0` 改「锁内读点→出锁发 admitted→return 0」（返回值/返回条件/快路零等待不变，补令语义所迫）；`acquire` 返回类型仍 `-> int`。防误杀族四断言零改动在场（族面 diff 零行＋逐名 PASS）；既有 41 断言零作废、零删除行。
- **selftest**：proxy 41→**45/45**（只增不减）；新四断言 `gate:gate-events queued line visible while still queued`（排队中 queued 行已在盘＝「进闸即写」行为证＋决策读数 1/1＋分离 scan）／`gate:gate-events forced line on gate_wait_s expiry`（强发态 forced=True/waited≥900/heartbeats=0 非流式实发口径＋行序 queued<released）／`gate:gate-events no file with gate off`（T-1 全程闸关零 gate-events 文件，总账在场作对照）／`gate:gate-events admitted line carries decision reading`（直放留痕 0/1＝「核实到有空位才直放」）；`grep -c '^PASS  gate:'`＝**23**（基线 19＋新 4）；新标记键三枚 KEY_GE1/GE2/GE3 专用（禁复用 KEY_FAST/KEY_WAIT/KEY_3RD——QA 票前审 D-1 撞计数案）。monitor **54/54**、watchdog **16 passed 0 failed** 零触碰原样通过。红线机检：`urlopen`=3、`threading.Thread`=1、Lock=1、Condition=1 逐值不变；`(429|409)`=0；`queue_wait_ms`=1 且 diff ±行=0；冻结 token ±行=0；`rec[` 加行=0。MANIFEST 2.23。监视页/日报消费 gate-events 日志＝另票后置；在岗换脑＝主理人另排安全窗口。

---

## 2026-11-18（rev11a）· 排队闸跟随形态回流：读数源从引擎运行时轮询改为启动配置文件定死值（口径变更回流 · 三套全绿）

- **现象**：rev11 的跟随实现是网关后台线程周期 GET 上游 `/v1/status` 读引擎**运行时**并发（含 `fit_parallel` 显存降级后的真实槽数）。人类 23:13 裁定驳回该口径（INTK-0003 逐字）：「引擎侧自己往下压和网关有什么关系？网关只负责卡住上限，引擎自己爱干什么干什么！」——跟随运行时值＝网关职权越界（卡上限≠跟降级）。
- **根因**：rev11 票裁 R-2 把人类 21:08「看 Strata 实际的启动配置」过度延伸为「读运行时生效值」，把引擎内部降级机制引入网关关注面。本票系定向回流：rev11 按其票面是合格完工（三套全绿），回流＝口径变更非施工质量。
- **改动**：`gate_follow` 开关沿用，新增 `strata_config`（启动配置文件路径，支持 @here/相对），删 `gate_follow_poll_s`。跟随态闸的有效 limit＝该文件顶层 `"parallel"` 定死值（int≥1 取该值不钳制——钳制归引擎；False/None/缺席/bool/非 int/负＝引擎单发语义，闸卡 1）。读法＝模块级缓存＋`(st_mtime_ns, st_size)` 守卫（人类 00:31 续话 INTK-0004：「这个数字启动之后还会变吗？只要 Strata 启动一次没有死掉就不用重读啊！」）：每请求仅一次 `os.stat`（~4µs），守卫命中零 open 零解析，文件保存即自动跟随、无需重启网关。失败态两态同一条（缺文件/路径空/JSON 坏）＝缓存作废＋当请求退 `max_inflight` 静态兜底，不沿旧值、不缓存坏值，文件恢复即自愈。回退链收缩两级（文件读数→静态兜底→0 关闸）。rev11 轮询子系统定向拆尽＝六项 grep 归零（`_follow_loop`/`_engine_status_fetch`/`_engine_reading`/`gate_follow_poll_s`/`global _engine_reading`/main() 线程挂点）——零线程、零 HTTP、零轮询；跟随态对话路径亦零上游 GET（stub 计数 hits=0 行为证）。作废三断言逐名登记（`follow limit tracks engine serving`/`follow last-good on status loss`/`follow poll bypasses gate and records nothing`），新三断言承接行为面（`follow limit from strata_config parallel`＝文件值判别＋mtime 变更生效＋守卫命中恒值／`follow file failure falls back to static`＝缺文件与坏 JSON 两态退静态／`follow on still never polls upstream`＝hits=0）。
- **边界（不粉饰）**：引擎运行时往下压（显存降级/自调）网关不跟——闸仍卡启动配置文件上限，超出引擎能力的并发由引擎自身队列承接（最坏＝无闸现状），这是「网关只负责卡住上限」（23:13 裁定）的设计语义；配置文件中途不可读＝异常配置事故，当请求退兜底、下请求自愈、不沿旧缓存值。README 第九节第 11、12、13 条改写。
- **selftest**：proxy 41→**41/41**（41−作废 3＋新 3）；`grep -c '^PASS  gate:'`＝**19**（rev10/rev10a 10＋防误杀 4＋保留跟随 2＋新增 3）；monitor **54/54**、watchdog **16 passed 0 failed** 不变。红线机检：`urlopen` 回基线 **3**、`v1/status`＝0、`threading.Thread` 回 **1**、`global _engine_reading`＝0、`gate_follow_poll_s`（代码）＝0；无新锁（Lock=1、Condition=1 逐值不变）；新缓存面落位机检（`_strata_parallel_cache`/`_strata_parallel_limit`/`st_mtime_ns`/`global _strata_parallel_cache` 在场，float `st_mtime` 守卫禁语归零）；防误杀族四断言零改动（diff 族面零行＋逐名 PASS）；Gate 类本体零改动。MANIFEST 2.22。在岗 `config.json` 删 `gate_follow_poll_s`＋加 `"strata_config": "D:/Strata/strata-unsloth-ud-iq4_xs.json"`＋换脑＝票后置动作（安全窗口主理人另排）。

---

## 2026-11-17（rev11）· 排队闸跟随引擎实际并发：闸阈值从网关自填值改为上游引擎运行时读数（功能改动 · 三套全绿）

- **现象**：rev10 排队闸的上限 `max_inflight` 是人在网关侧另填的一个数，与引擎运行时实际并发是两处口径——引擎 `fit_parallel` 显存降级、`--batch` 引擎自调都会改真实槽数，而网关那个数不会自己动。两处填数＝漂移风险；人类 21:08 裁定口径（INTK-0001 逐字）：「对，所以网关不需要自己创造，就看 Strata 实际的启动配置就好了」。
- **根因**：闸的 limit 来源设计为静态配置，未接引擎运行时读数源（`/v1/status` → `concurrency.serving`＝引擎为「宁愿问也不猜」设计的客户端契约面，已含降级后真值）。
- **改动**：新开关 `gate_follow`（缺省 false＝行为与 rev10a 完全一致）＋`gate_follow_poll_s`（缺省 5s）。置 true 后：后台 daemon 线程（`name="gate-follow"`）周期 GET `{upstream}/v1/status` 读 `concurrency.serving`，缓存于模块级单写元组（唯一写者＝该线程，整体重绑 GIL 原子，读侧无锁）；对话请求每请求重读口径下解引用缓存——limit 自动跟随引擎运行时并发，人不用两处填数。回退链唯一口径：最后成功值（无限期有效）→ 静态 `max_inflight` 兜底（在岗保留人类已裁并发数当兜底）→ 兜底 0＝关闸；**无「临时全通」档**（不违 20:56「按 2slot 守住关卡」裁定）。监视页 limit 展示零改动即动态化（`_last_limit`→`snapshot`→`/ext.json` 链路 rev10 已备）。红线五条全守：无拒绝态；跟随下调不回收在飞（README §九 12）；缺省零回归（既有 32 断言逐字原样＋缺省态对上游零新增 GET——stub 计数 hits=0 为证）；热路径零新增上游同步调用零新增锁（Lock/Condition 计数逐值不变）；读数 GET＝旁路（不经闸、不进账本——闸满窗口内 hits 增长而账本行数增量 0）。**验收重心＝防误杀族（人类 21:18 补令「主要是测试第3路不会被误杀，一定有心跳机制通讯保活」）**：满 2 槽队列的第 3 路流式请求，先收 ≥2 帧带到达时间戳的 `: ping` 心跳（首帧 ≤0.8s、间隔 ≤0.8s），全程单一状态行不断连不 reset，空位后拿到上游真实 SSE（8 帧＋`[DONE]`），账本行 `queue_wait_ms≥400` 无 error；在飞两路速率不受排队者扰动（各自 ≤ 基线+1.0s）；心跳期客户端强断不留幽灵占位（终态 inflight=0 queued=0）；非流式第 3 路静默排队等满 `gate_wait_s` 照样 200 转发。
- **边界（不粉饰）**：跟随生效有一个轮询周期时延；等待中的请求 limit＝进闸时刻快照，新值自下一请求起效；跟随值下调瞬间在飞可超新 limit（闸不放新人，超额由引擎自身队列承接，最坏＝无闸现状）；引擎重启降并发后、新读数落地前可能短暂超放（同上）。README 第九节第 11、12、13 条。
- **selftest**：proxy 32→**41/41**（既有 22 基础＋10 gate 组逐字零改动＋跟随 5＋防误杀 4）；monitor **54/54**、watchdog **16 passed 0 failed** 均同基线。红线机检：`grep -cE '(429|409)'`=0；Lock=1、Condition=1 逐值不变；`urlopen` 3→4（新点＝`_engine_status_fetch` 体内唯一新增）；Gate 类本体 diff 零命中。MANIFEST 2.21。在岗 `config.json` 加 `gate_follow:true`＋换脑属票后置动作（安全窗口主理人另排）。

---

## 2026-11-17（rev10a）· 排队闸 v3 维护小批：入队观测即时可见＋死字段注释＋票面勘误登记（观测时效修复 · 三套全绿）

- **现象**：满位时第二请求入列后、首个 `queue_beat_s` 心跳前，`/ext.json` 的 `gate.queued` 滞后至多一个心跳周期才可见——QA 复攻 C3 探针实测 `queued_seen_in_ext=0`（观测损失根因＝入列与等待内环同处一个 `with self._cond:` 临界区，块内无 push 点，入队后首个 push 落在 10s 心跳）。
- **根因定位**：`Gate.acquire` 入列瞬间不推观测；`_push_gate` 三调用点（acquire 返回后/release 后/心跳计数后）全部晚于入列时刻。属观测时效缺陷，非闸语义缺陷。
- **改动**：E-2＝`Gate.acquire` 拆两段临界区——入列段（快路＋入列＋局部标志）退出锁后、首次 `_cond.wait` 前**锁外** `_push_gate` 恰一次（与 `on_beat` 同纪律：持锁不做 monitor 侧推送）；快路不入列不 push、每 acquire 至多一次入队 push、既有三处调用点内容零改动、`_last_limit` 时序不破坏。E-3＝`Gate.__init__` `self.queued = 0` 就近注释（展示真值走 `_waiters`，勿读此字段；`snapshot` 的 `queued` 键用 `len(self._waiters)` 实时值），语义零改动。T-2＝proxy 自测新增 gate 断言 `gate:queued visible in ext before first beat`（`queue_beat_s=10.0` 不重启调参＋3s 轮询窗口＋`t_seen < 10` 判别，修复前判红、修复后 ≈1–2s 判绿；收尾恢复 cfg）。
- **边界（不粉饰）**：观测时效修复，闸语义零变化——无拒绝态、不触在飞、缺省 `max_inflight=0` 行为不变全部沿 rev10 红线；`queued` 键仅**出现时机**提前，`/ext.json` 键面契约不变。
- **勘误登记（仓外）**：rev10 票 ②-3 S-5 伪码（`_gate_beat` 未置 `responded = True`）与 S-8 声明自相矛盾，落独立登记件 `rev10-gate-v3-erratum.md`（治理族，不在仓内）；81783d5 实现已置位＝必要纠正（QA 判据③ `status_lines=1` 佐证）；rev10 票本体 append-only 不回改。
- **selftest**：proxy 31→**32/32**（既有 15＋9 组逐字零改动＋新 1）；monitor **54/54**、watchdog **16** 均与基线同数。红线机检 `grep -cE '(429|409)' collector_proxy.py` = 0；`_push_gate` 调用点 3→4（新点居两段临界区之间·锁外）。MANIFEST 2.20。在岗换脑属票后置动作（安全窗口主理人另排）。

---

## 2026-11-17（rev10）· 排队闸 v3：网关侧对话请求 FIFO 准入＋SSE 等待心跳（功能改动 · 三套全绿）

- **现象**：引擎并行模式（本机 parallel=2）准入环节无闸、work-conserving、无 FIFO 序——多请求并发时会话降成龟速（实机：双满每行 ~32 tok/s vs 独行 ~110）。源码核对实锤引擎 `QUEUE_BEAT_S=10` 心跳纯保活非准入闸。
- **根因定位**：缺口在网关补——反代是唯一能看见全部入栈请求的中立层；不给 Strata 源码再背调度器补丁（已 1700+ 行本地补丁）。
- **改动**：`config.json` 三参数（`max_inflight` 缺省 0＝关／`queue_beat_s` 缺省 10／`gate_wait_s` 缺省 600），每对话请求重读＝改值不重启下一请求即效。`max_inflight>0` 时仅 `/v1/chat/completions`、`/v1/messages` 挂闸：在飞达上限→新对话请求进网关 FIFO 队列按序等待（空位**直接移交队首**，新到者不得截胡）；等待超 `queue_beat_s` 的流式请求先收响应头＋`: ping` SSE 注释心跳帧（chunk 帧格式与 `_pump` 一致），槽位一空无缝接引擎真实流；等满 `gate_wait_s` **照样转发**——全程无拒绝态（429 重试风暴事故实证在先，闸门绝不产出上游永远不会产生的东西）、绝不触碰在飞请求（finally 归还是唯一出口）。观测：`/ext.json` 新增 `gate` 段五键（闸未启用＝字段整体缺席）；监视页「等待中」卡仅 `queued>0` 时出现（防与引擎原生 queued 混淆）；账本行等待过才写 `queue_wait_ms`。
- **边界（不粉饰）**：心跳承诺不可撤回——头已上线则同连接容不下第二响应，排队期间上游本身出错（413 超长类）降为流内/流断形态，账本 `error` 如实登记；非流式对话请求排队全程静默（无可发字节），等满照样放行。详见 README 第九节第 9、10 条。
- **selftest**：proxy 22→**31/31**（原 15 组断言逐字零改动＝缺省零回归面＋9 组 `gate:` 断言：判据②~⑧＋gate 段形状＋缺省无 gate 段）；monitor 52→**54/54**（H-1 态甲：node 行为冒烟喂 gate 三态——缺席无卡／queued=2 出卡含「网关等待」文案／回 0 清卡）；watchdog **16** 不变。红线机检 `grep -cE '(429|409)' collector_proxy.py` = 0；三参数缺省全关落模板。
- MANIFEST 2.19。在岗换脑属票后置动作（安全窗口主理人另排；在岗首值 `max_inflight: 1` 不在本票执行）。

---

## 2026-11-17（rev8 后补六）· 边界条改写＋看护声明补核对出处（纯文档，功能代码零改动）

- 第九节第 2 条「非流式长请求仍会静默」改写：该现象是非流式协议本性（接不接本工具都存在），移出本包代价口径；本包定位＝对使用体验零改变、只加细粒度 token 记账。≥600 秒设备读超时建议保留，定性为通用环境建议。
- 第八节「官方引擎壳自带引擎看护」补上游核对出处：官方 tag `v0.2.6` pristine `serve/server.py` 实有 `restart(tries=3)`/`RESTART_RETRY_S=15`/`ENGINE_SILENCE_S=300`（#481/#1317 quick watchdog）＋官方 `test_fatal_recovery.py`/`lifeline.py`。origin/main 领先基线未核（通路 502），如实登记。
- MANIFEST 2.18。

---

## 2026-11-17（rev8 后补五）· 省钱口径进 README + 价表 csv 随包（纯文档/数据，功能代码零改动）

- 皮总点题：本地算力用户最核心的一句话＝「自己用了多少、相比接 API 省了多少钱」。自查发现网页报表的**省钱计算器**（内置 22 款模型牌价折算）在 README 卖点区完全没提，且注释引用的 `api-price-table.csv` 从未随包——002 拿到的悬空指针。
- **`api-price-table.csv` 补入仓**（公开牌价＋各家官方页出处＋峰谷/分档备注，2026-11-05 核验；与在岗 csv cmp 一致）。README 卖点区新增省钱条目（排第二）、第四节加计算器导读段＋真机折算实拍 `docs/savings-calculator.png`（近 30 天账本：最贵一档 $5,600≈¥39,300 vs 最便宜可比 $29≈¥205；口径注释随图）。
- MANIFEST 2.17、文件数 33→35；脱敏实证：csv 全公开牌价、截图裁切区无身份列。

---

## 2026-11-17（rev9）· CPU 卡标题带型号（`ext.cpu_name`）

- **采样端**：`monitor_ext.py` 新增 `cpu_name()`——Windows 走注册表 `ProcessorNameString`（与任务管理器显示同源），Linux 走 `/proc/cpuinfo` 的 `model name`；纯标准库、静态读一次进缓存；多余空格折叠、64 字符截断、任何失败返回空串——**采不到就保持光 "CPU" 标题，绝不编名字**。字段进 `/ext.json` 为 `cpu_name`。
- **前端**：CPU 卡（单插槽与多插槽两分支）标题变 `CPU · 型号`；`ensure` 只在卡片首建时写标题，而 `/ext.json` 可能晚于 `/metrics` 到——label 节点每拍**幂等刷新**补齐。型号过长进 `mx-label-t` 一行省略号口径，不撑卡。
- **selftest** 52/52（新增两条：标题两分支+幂等刷新+裸标题永不复活的反例守卫；采样端源锁〔注册表键/proc 路径/空格折叠/截断〕）；proxy 22/22、watchdog 16/16 不变。node 冒烟 stub 喂含 `<x>` 的型号名走 `esc` 转义链。
- 在岗换脑走 `switch_proxy.py`：第一轮判有 2 条 idle 连接**硬拒绝**未 force（纪律优先于便利）；第二轮在操作会话处工具段、无在飞生成的安全窗 `--force` 切成——1.52 秒回岗、`/ext.json` 出 `cpu_name`（AMD Ryzen 9 7950X 16-Core Processor）、前端实拍确认标题一行不撑。README 硬件区截图同步刷新为带型号版。

---

## 2026-11-17（rev8 后补四）· README 配真机在岗截屏两张（纯文档，功能代码零改动）

- 新增 `docs/monitor-hardware.png` / `docs/monitor-ledger.png`：`/monitor` 页真机在岗实拍（Edge headless 截取后按内容边界裁切），插在第一屏卖点区——上半页逐卡逐盘逐网卡硬件读数，下半页逐请求 token 账＋合计行＋对话缓存卡，配两句读法图注（82% 输入复用 ↔ 解码稳 110+ tok/s；深浅两套主题、按 UUID 绑卡）。
- **坚持实拍不示意图**；脱敏双检（截图前目检＋入仓前复检）：无指纹/姓名/key/IPv6——该机无 key 模式，请求表本就无身份列；MANIFEST 新增 2.15 节并登记文件数 31→33。

---

## 2026-11-17（rev8 后补三）· README 开头重写为价值主张开场（纯文档，功能代码零改动）

- **标题区重写**：问题式定位（谁在用 / 用了多少 / 这台机器扛不扛得住）＋五条卖点——①账按人算、数字取引擎官方字段；②长生成不掐线（逐块转发、首字节约 0.01 秒，含「号称流式实为整包缓冲」这个坑的实机 A/B 实证）；③开箱监控页（异构逐卡、读数与任务管理器同源）；④5 秒自愈＋有人用即拒切换；⑤零依赖主链仅标准库。随后紧跟「代价也先说清楚」段引流第九节，再接「三分钟上手」命令块（clone→init→check→start）。
- **第一节主语通用化**：从「我们内部旧链 vs 本工具」改为「自己写脚本读引擎日志的通用做法 vs 本工具」——外部访客没有我们的旧链，对照对象必须是他们会走的路。
- **两处如实化**：开头引用块里指向内部工具包路径的提醒删除（分叉事实仍登记于 MANIFEST 第三节与 SKILL.md，公开仓不写只有我们可达的路径）；macOS 从「实测跑通」改为「同套启动件＋平台模拟验证」（无 macOS 实机，不混称实测）。
- 第二节往后的实操章节口径一律未动。

---

## 2026-11-17（rev8 后补二）· 第十一节改版为「真机踩坑登记」（纯文档，功能代码零改动）

- 原 6 条结论式全部改写为「**症状 → 根因 → 对策**」三段式——排障的人先见到症状、不知道要找什么，结论式不可对照。节名同步改「真机踩坑登记」。
- **新增 4 条**（共 10 条）：②`gaierror 11001` 无限重拉单列成条，附「002 首版在跑先 `git pull`」升级指引；③**引擎区红≠本工具坏**——监视页上半区是浏览器直连引擎 `/metrics`，与反代两条独立链路，先分半页再查引擎进程与 `upstream`；⑨**端口口径全网统一**：门面 `8080`、引擎退环回 `8787`，各机只改数值内的东西，偏离＝全网变更不是本机自由；⑩`listen`+防火墙放行+看门狗重启**三件套同轮**完成，防「端口通但没人守」。
- 不入仓边界同轮裁定：宿主平台行为、本机网络形态、执行沙箱限制、另一产品线档案——与本包无关，一律不入。

---

## 2026-11-17（rev8 后补）· 样例与实测经验入仓（纯文档/样例，功能代码零改动）

- **新增 `config-examples/`**：两份脱敏实例配置——`windows-5090-single-gpu.json`（Windows 单卡终端**在岗实机抄录**，示范 IPv6 双栈门面 + 引擎退环回 + lock 避让改值）与 `ubuntu-pro5000-4090-dual-gpu.json`（Linux 双卡工作站**装配参考**，示范双卡零配置、缺依赖降级、systemd 口径）。机型不是本包配置项（监控按 UUID 动态逐卡发现），样例只示范结构与端口口径；真实地址、指纹、姓名 0 命中。
- **README 新增第十一节「真机实测登记」**：限定与本包功能相关的实测结论 6 条——①IPv6 双栈地址族须在实例化前定类属性（rev8 修）＋改 listen 必重启看门狗（旧脑闪窗定式）；②Win11 注册表 `~MHz` 钉死基准＝废源，实时频率唯一正确源＝PDH × 基准（`PdhClock` 已内置）；③消费卡空闲 ASPM Gen1、负载 Gen5 是链路本态非读数陈旧（饱和拷贝实验实证）；④双卡异构组合无需配置，旧 `ext.js` 槽位分桶有串卡风险已退役；⑤缺 `psutil`/`nvidia-smi` 只降级监控，补装要装进**服务实际使用的那个解释器**；⑥登录环境无交互 PATH，自启件解释器一律绝对路径。
- 第二节第 3 步加样例导读表；`MANIFEST.md` 同步（文件数 29→31、新增 2.12 节）。

## 2026-11-17（rev8）· 000 实测场：双栈监听修复 + CPU/PCIe 卡实时增强 + 改 git 仓分发

全部改动在 000（5090 单卡终端）实测验证后回流。本仓为该包首个 git 分发形态（此前以 zip 传递）。

- **[bug 修] IPv6 双栈监听必炸**：`collector_proxy.py` 的地址族在 `server_bind()` 里才定——但 socketserver 先建 socket 后调 bind，AF_INET 套接字绑 `::` 必 gaierror 11001，看门狗连拉数十次起不来。修法＝地址族在实例化前定为类属性（host 含 `:` → AF_INET6，IP_V6ONLY=0 双栈）。实测：v4+v6 `/health` 双绿、看门狗 5 秒巡检补岗生效。**002 母包需带此修。**
- **CPU 卡大数字后跟实时 GHz（两轮，第一轮被实锤作废）**：第一轮取注册表 `~MHz`——Win11 上它钉死基准频率（实测常年 4500，睿频不进，任务管理器并不读它），4500↔4501 的"吻合"是撞低频瞬间。第二轮＝新增 `PdhClock`（ctypes → pdh.dll，纯标准库无新依赖）：PDH 计数器 `\Processor Information(_Total)\% Processor Performance`（英文计数器路径，中文系统 locale-proof）× `MaxClockSpeed` 基准，与任务管理器"速度"完全同源。实测 5.06–5.15 GHz 跟随负载。任何失败＝字段缺失、前端自动省略，不破账纪律不变。**定式：Windows 实时 CPU 频率唯一正确源＝PDH × 基准频率；注册表 `~MHz` 不可用。**
- **PCIe 线路卡大数字后跟领先卡实际链路 `GenN ×W`**：数据源 nvidia-smi `pcie.link.gen/width.current`（NVML 即时查询，不落注册表）。A/B 饱和拷贝实验验证读数真实：空闲 Gen1×16/SM 195MHz → 9 秒固定内存 H2D 搬运 418.8GiB（≈46GB/s，Gen5 量级，物理上排除虚报）→ 瞬跳 Gen5×16/2902MHz → 停载后 ASPM 延迟降档属链路本态，非读数陈旧。
- **`selftest_monitor.py` 断言对表**：CPU 单插槽大数字断言放宽为「`%` 大数字＋可选 GHz 后缀（门控 `ext.cpu_mhz`）」形态；新增反例守卫＝旧无 GHz 行形态与无门控路径永不复活。当次 **50/50** 全绿；proxy 22/22、watchdog 16/16 不变。
- **分发形态改 git**：仓库只含包体。本机专属件一律不入库（`.gitignore`：`config.json`、`data/`、`*.log`、`relaunch-now.flag`、本机启动 bat）——换机安装走 `python bootstrap.py --init`（template→config，从不覆盖已有配置）。端口口径按 README 缺省：门面 `listen 8080`、引擎环回 `upstream 127.0.0.1:8787`；`lock_port`/`watchdog_lock_port` 按各机在用软件避让自选（000 填 43180/43179 避旧链）。

---

## 2026-11-16（monitor-rev6）· 监视页六稿：磁盘/网卡/CPU 卡形态重构 + 小字基线对齐 + 一起前端事故的收拢

对应 `MANIFEST.md` 2.11 节（明细对照表在该节，此处只收拢叙事）。主理人在生产连续热修前端，本席做「断言对表 + node 冒烟 + 重打 ZIP」收口；功能代码改动均已落生产+母本两边、字节级一致。

- **线上事故与修复（先登记）**：五稿收口后的一版热修引用了未定义常量 `SPEED_DECODE`/`SPEED_PREFILL`，页面 JS 抛 ReferenceError，**所有读数全部消失**（用户线上实锤）。修复为 CSS 类方案（`swc(cls)` 助手 + `.mx-sw--decode/--prefill`）。**新增 node 冒烟守卫**：selftest 内联最小 DOM stub 真跑 monitor.js IIFE + tick 渲染链——`node --check` 抓不到未定义标识符，只有真跑能抓（正是这类事故）；js 中 `SPEED_DECODE`/`SPEED_PREFILL` 永不允许出现（回归断言锁死）。
- **磁盘卡重构**：标题 = `#编号 盘符 型号 · 容量`（编号内部 0 基、显示从 #1 起）；大数字 = 数值 + 单位 + 总线规格代码徽章（去 `Disk N · ` 前缀）；读/写移入小字两行（绿/橙 10×3 短线图例）。
- **网卡卡**：无线网卡标题就叫「无线网卡」且不出徽章；有线网卡标题 = 适配器真名 + 「有线」徽章（中途 `NET_KIND_LABEL`/WLAN 方案已废，断言反向锁死永不复活）；大数字 = 下行数值 + 单位；小字两行 = 下行/上行。
- **CPU 卡图例**：双插槽时左右小字各一条短线对应左右波形色；单插槽也有图例（短线 + 核/线程或「整机」）；波形右线（预填充色）改 `currentColor 65%` 加深——图例颜色恒与所在卡波形色一致。
- **小字基线对齐**：各卡「大数字下面的小字」起始高度统一——`cardHtml` 标题文本包 `mx-label-t`（恒一行 + 超长省略号）、`.st-metric__value` 定高（徽章撑不高行）；徽章撑高行框的真凶用 `.st-metric__value .st-badge{vertical-align:middle}` 修掉（中途 `inline-flex` 方案因间距副作用已撤销并有反例守卫）。
- **GPU 卡序号前置**：标题改为 `#序号 + 卡名`（与磁盘同款、从 1 起），序号带「槽位号会漂，仅供对照，不作为身份」提示；旧「名称在后带 0 基 #index」形态有反例守卫。
- **`selftest_monitor.py`**：断言按以上终态对表（作废旧 `&nbsp;` 大数字、`NET_KIND_LABEL`、单插槽 `setSub`、0 基 `#index` 四组旧锁并转反例守卫），当次 **50/50** 全绿；proxy 22/22、watchdog 16/16 不变。
- **重打包**：`strata-ledger-proxy-2026-11-16.zip` 覆盖重打 **29 文件**，解包实测三套全绿；未启动/停止/重启任何生产进程，8080 未动。

---

## 2026-11-16（monitor-rev5）· 监视页五稿收口：PCIe 卡单卡化对齐 selftest + 重打 ZIP

对应 `MANIFEST.md` 2.11 节。摘要：

- **前端终态登记（主理人热修已落两边，本轮未改功能代码）**：PCIe 线路卡简化为单卡单线——大数字 = 本轮读速最快那张卡的即时 MB/s；小字固定两行（「当前最高读速」+ 同色短线图例与显卡名）；独立图例区删除。磁盘/网卡卡小字走 `innerHTML`（内嵌 10×3 `mx-sw` 短线图例）。零告警纪律与显示基线不变。
- **`selftest_monitor.py` 对齐**：作废「每卡图例行 `mx-legend__row` 存在」断言；PCIe 卡断言改锁五稿终态（lead 选择逻辑关键串、「当前最高读速」固定文案、小字 `innerHTML` 图例+卡名）；新增独立图例区缺席、disks/net `innerHTML`、`.mx-sw` 10×3 短线三组断言；「告警缺席」断言加强（js+css 同时断言四类告警元素全缺席）、「显示基线」断言原样保留。当次 **39/39 全绿**。
- **文档同步**：README 第六节 PCIe 卡描述改为五稿终态；MANIFEST 新增 2.11 节并更新修订口径与文件表。
- **重打包**：`strata-ledger-proxy-2026-11-16.zip` 覆盖旧 27 文件版（旧版漏打 `monitor.css`/`monitor-sprite.svg`），按包内全量重打 **29 文件**，打包后 `zipfile` 核对。
- **母本↔生产**：核心件逐文件 `cmp` 字节级一致；未启动 / 停止 / 重启任何生产进程，8080 未动。

---

## 2026-11-16（monitor-standalone）· 监控页重构：自持独立页，按卡的唯一身份绑卡

对应 `MANIFEST.md` 2.8 节。摘要：

- **彻底弃用官方页面注入**：删掉整套「往 Strata 控制台页面塞脚本」的机制（`attach/pages/Watcher`）。本工具从此不写任何它不拥有的页面；配置里的 `web_root` 字段弃用（留着不报错，可删）。
- **自带监控页**：打开 `http://<主机>:<端口>/monitor` 即完整监控页（`monitor.html` + `monitor.js`，数据走同源 `/ext.json`），卡片布局大数字+副行+波形，零第三方依赖，深浅色跟随系统。
- **修根因**：旧注入页把显卡波形按 nvidia-smi 槽位号存历史，而槽位号会漂（本机实证：A 卡波形画到 B 卡卡片上）。新页一律按显卡唯一身份（UUID）绑定卡片与波形历史，槽位号只在标题展示；极老驱动没有 UUID 时退卡名，绝不退槽位。
- **数据接口只增不改**：`/ext.json` 的 GPU 行新增 `uuid`、显存/编码/解码利用率四个字段（nvidia-smi 查询 10 列 → 14 列）；旧注入页过渡期照常渲染。`/ext.js` 仅为过渡兼容保留，官方页恢复原状后即可退役。
- **新增第三套回归 `selftest_monitor.py`**（本轮 21/21 通过；含「槽位 0/1 互换、唯一身份不变→历史不串卡」用例）。`bootstrap.py --selftest` 现跑三套。
- **记账主链零改动**：`collector_proxy.py` 只改了文档注释和一行启动提示；转发契约、记账、看门狗、切换纪律全部未动。
- **同日工程复核后补修（11-16 二稿）**：①`GPU_QUERY` 编解码字段改驱动实证可用的 `utilization.encoder/utilization.decoder`（旧名 `encoder.utilization/decoder.utilization` 在 621.24 驱动下整条 nvidia-smi 查询 rc=2 失败、所有显卡消失——真 bug，真机复验新名 rc=0 双卡 14 列全解析）；②更正 11-12 段不存在的 `archive/` 回滚件说法；③README/SKILL/MANIFEST 补看门狗划界：本包 `ledger_watchdog.py` 只守护本包记账反代，与 Strata 官方引擎壳（`terminal/serve/server.py`）自带的引擎进程看护无关、不碰不依赖；④`ext.js` 本轮跨源 API 解析改动补登记进 MANIFEST 2.8；⑤`bootstrap.py` 自测口径「两套」改「三套」；⑥README 补旧注入页过渡期仍按槽位分桶可能串卡的提示、补 /monitor 自身故障的退回路径。
- **同日三稿：`/monitor` 升级为官方监视页完整复刻 + 硬件卡融合视图**（用户拍板终极形态，对应 `MANIFEST.md` 2.9 节）：视觉与之前寄宿官方页的形态一致，但页面、样式、图标、数据、渲染 100% 本包自有文件——新增 `monitor.css`（官方 st-* 令牌/组件/布局逐条移植，深浅色两套）与 `monitor-sprite.svg`（12 个图标 symbol 逐字拷自官方 sprite）；`monitor.html`/`monitor.js` 重写为融合视图（模型状态卡、Speed 双曲线、每 GPU 卡按 UUID 绑定、CPU、System RAM 含 swap、每物理盘、每已连接网卡+合计、Context fill 环表+三条进度、Recent requests 9 列+totals、Conversation cache）；每秒并发 fetch `/ext.json` 与 `/metrics`（反代原样转发引擎）两源独立容错；引擎 key 读写官方同键 `localStorage["strata.apikey"]`，401 时页面小输入框补填存回同键；页脚自报账本工具自持页面。`monitor_ext.py` 唯一 py 改动 = 加 `/monitor.css` 与 `/monitor-sprite.svg` 两条静态路由（上线需按切换纪律重启一次窗口，时机主理人定）；`bootstrap.py --check` 必需文件 13→15 项；三套回归扩断言后按当次实际输出全绿。GPU 采样/14 列契约、记账主链、看门狗、切换纪律、`ext.js` shim 未动；官方 `terminal/serve/web/` 未写一字。
- **同日四稿（含用户口径修订）：每卡 PCIe 链路字段（GPU 查询 14→18 列）+ 每卡多色实时线路波形**（对应 `MANIFEST.md` 2.10 节）：`/ext.json` 的 GPU 行新增 `pcie_gen / pcie_width / pcie_gen_max / pcie_width_max` 四个链路字段（621.24 驱动真机实证 rc=0）与每卡吞吐 `pcie_rx_mb / pcie_tx_mb`（该驱动无 `pcie.throughput.*` 查询字段，rc=2 实证；改走 `nvidia-smi dmon -s t` 同 tick 按枚举序配对 uuid）。监视页顶部 PCIe 卡升级为**每 GPU 一条彩色实时波形**，图例每卡一行「卡名 · Gen5 ×8 · 360 MB/s」，另并入引擎侧实测一条；GPU 卡副行加中性 `PCIe Gen5 ×8` 文字。**不做任何退化告警/红标**——用户口径：本机 ×8 就是稳态正常值（7950X 双卡各 8 lane），空闲降代显示 Gen1 也属正常；首版做过的退化徽章机制已全部移除并有回归断言防复活。旧 14 列形态整行丢弃规则保留。生产上线需要 8080 按切换纪律重启一次窗口。
- **生产待办（本包不代做）**：官方页面从 `index.html.orig` 恢复（README 6.1 给了命令）；8080 按切换纪律（先 `switch_proxy.py --check`）重启一次生效。本轮未启动 / 停止 / 重启 / 连接 / 占用任何生产服务端口。

---

## 2026-11-12（startup-example-fix）· 修正 Windows 自启示例 / 终版重打包

对应 `MANIFEST.md` 2.7 节。摘要：

- **修掉一个会静默失败的坑**：`service-examples/Strata ledger watchdog.vbs` 原注释让人「把 VBS 放进启动夹」，但脚本按自身目录找 `ledger_watchdog.py`；复制过去后目录变成启动夹，看门狗根本起不来且不报错。改为 **VBS 留在包目录、启动夹只放快捷方式**（快捷方式启动时脚本解析到的仍是自己的真实路径，所在目录不变）。
- **解释器可指定**：新增 `STRATA_PYTHON` 环境变量覆盖（Python 不在 PATH 时指向 `python.exe` 全路径），不再经额外的命令处理器中转、直接运行解释器；用 `Chr(34)` 拼引号避免转义出错；`--lock-wait 86400` 与纯 ASCII + CRLF 保持不变。
- **文档同步**：`README.md` 第二节表格与说明、第九节第 7 条，`SKILL.md` 第 6 步表格与说明，全部改成「启动夹放快捷方式」并写清原因与 `STRATA_PYTHON`。
- **重打包**：`strata-ledger-proxy-2026-11-12.zip` 覆盖为终版（24 文件）。回滚件即 dist 下现存的 `strata-ledger-proxy-2026-11-12.zip` 与更早的 `strata-ledger-proxy-2026-11-11.zip`（当时另存于 `archive/` 的说法不实，2026-11-16 已更正——该文件从未存在）。
- **未动任何运行主链**：包内 `.py` / 配置模板 / `start.bat` / `start.sh` 一字未改；未启动或停止任何生产进程。

---
## 2026-11-12（watchdog-align）· 看门狗对齐 / 自启接管 / 重打包

对应 `MANIFEST.md` 2.6 节。摘要：

- **生产看门狗对齐**：`usage/ledger_watchdog.py` 新增自包含 `ports_from_config()`（不 `import paths`）、`--port` / `--lock-port` 默认跟随 `config.json`、`launch_ledger()` 的 POSIX 分支加 `start_new_session=True`；`resolve_collector()` 默认路径与 `--lock-wait` 候补锁循环未动。
- **开机自启接管**：两个 Windows 启动夹 VBS 追加 `--lock-wait 86400`，登录副本改为热备候补、旧看门狗退出后零缝隙接管；注释改纯 ASCII、CRLF（清掉 P3-5）。
- **回归自测**：`usage/selftest_watchdog.py` 新增端口解析 / 显式参数优先 / 候补接管用例，原有回归用例逐字保留，按当次实际用例数报出；`bootstrap.py --selftest` 两套回归全绿。
- **文档与工程化**：`bootstrap.py` 加 `sys.path` 兜底（P3-2）；`README.md` 补畸形 `Bearer ` 边界（P3-1）与 VBS 候补说明；`MANIFEST.md` 清掉写死用例数（P3-4）、文件总数口径改 24；新增本记录。
- **重打包**：`strata-ledger-proxy-2026-11-12.zip`（24 文件），保留 11-09 / 11-11 两个旧 ZIP。
- **生产进程状态（如实）**：生产 `8080` 已于 2026-11-12 20:19 切换到 11-11 归因修复版并实证生效；**看门狗磁盘代码已对齐但进程待主理人交接**。本轮只改磁盘文件，未启动 / 停止 / 重启 / 连接 / 占用任何生产服务端口。

---

## 2026-11-12（docs-r2）· 文档层重构

- 新增 `SKILL.md`：宿主 Agent 的部署工序入口（模式判定表、前置自检、必问人类拍板项、编号工序、验收判据、运维与故障、边界与债、每日投递工序）。
- 新增 `CHANGELOG.md`：本文件。
- `README.md`：顶部插入「Agent 部署入口」短小节（指引宿主 Agent 直接按 `SKILL.md` 执行；README 其余内容一字未动）。
- `MANIFEST.md`：文件清单登记两个新文件；改动登记新增 2.5 docs-r2 小节；发行版本修订日期更新为 2026-11-12。

**本次未改任何 `.py` / `.bat` / `.sh` / 配置模板，契约不变量全部未动。**

---

## 2026-11-11（rev）· 按 key 归因修复轮

对应 `MANIFEST.md` 2.4 节。摘要：

- `collector_proxy.py`：新增 `key_identity()`——先 `strip()` 再按 RFC 7235 大小写不敏感剥 `Bearer ` 前缀，`Bearer` / `bearer` / `BEARER` 归一；账本每行新增 `fp` 字段（原始 8 位指纹永久留存，便于事后拆分合并、追查撞码）。
- `selftest_proxy.py`：新增归因用例（大小写归合同 `key`+`fp`、`x-api-key` 记录合法 `fp`、全量账本行 `fp` 格式校验），用例数按当次实际输出报出。
- `bootstrap.py --check`：新增 `key_labels` 纯读取校验（键须 8 位小写 hex、值须非空、同姓名合并仅 warn、空配置 warn）；`lock_port == watchdog_lock_port` 改为不合格。
- `README.md`：第三节补三个坑（裸 key 不带 `Bearer `、空 `key_labels` 看似撞车、同姓名合并不可从历史拆开）；第九节新增「8 位指纹可能撞码、不做自动检测」边界。
- `daily_report.py` / `html_report.py`：已核查未改（按 `key` 分组，`fp` 不影响出表）。
- 回归自测：两套均按当次实际用例数报出且全绿。
- 生产母本同步改磁盘但**未重启任何进程**（磁盘代码已更新 ≠ 进程已生效）。

---

## 2026-11-09（v1）· 首版发行

给另一台机器（代号 5090）替换旧「旁路边读引擎日志」账本链的独立工具包。首发内容：

- **反代逐块流式修复**：响应头立即发出、每个上游数据块到达即 `flush()`（首字节约 0.01 秒）；源母本的 `resp.read()` 整包缓冲会原样复现 502，本包版本已修正。
- **按 key 指纹归人**：SHA-256 前 8 位十六进制指纹映射姓名，配置不存原始 key，`python collector_proxy.py --fp <key>` 算指纹。
- **看门狗**：5 秒巡检、掉了自动补岗、配置热更新、立即补岗标记、脱离会话拉起服务。
- **切换纪律**：`switch_proxy.py` 唯一切换入口，有客户端会话硬拒绝且 `--force` 不覆盖，判忙窗口 5 分钟。
- **两套回归自测**：`selftest_proxy.py`（假上游 + 临时端口）+ `selftest_watchdog.py`，不碰正式服务。
- **三平台启动件**：Windows 启动夹 VBS / Linux systemd（`Restart=always`）/ macOS launchd（`KeepAlive`）。
- **legacy 兼容件**：旧读日志采集器 + 排程（可选，主链不依赖）。
- 交付前修复轮（同日）：路径相对化（`@here`/`@pkg`/`~`）、端口自动跟随（`ports_from_config`）、脱会话子进程（`start_new_session`）、去硬编码、指纹/姓名脱敏、日报与网页报表口径如实化——逐项见 `MANIFEST.md` 2.1–2.3 节。

# QA-ACCEPT-20261212-CONTITLE · OPS-1212-CONTITLE 看门狗 proxy_launch bat 拉起腿 cwd 消费修复 · 直修单取证验收判词

- 日期：2026-12-11 · 席位：QA（沈得严）· 载体：租约段＋B5 · 验收档＝直修单全量独立（机检全套＋单席全量独立·DF §一分档口径申明标准档）
- 对象：OPS-1212-CONTITLE 直修 · 功能件 commit `bce2090` ← 开工锚 `3f67ee1`；登记笔 `9079da8`（HEAD 现读·`git merge-base --is-ancestor` 两段链序坐实）
- 直修单真源＝`.collab/drafts/DF-20261211-CONTITLE.md`（sha256 `af59b97011d3b454cdb75bfa5a5a7aa967341dc79c00224a806f8119e0458ce5` 现算吻合派发申明·现读全文＝验收锁 V-1～V-7 定义处）
- 对照件（非判据）＝`.collab/returns/engineer/OPS-1212-CONTITLE-return.md`（sha256 现算 `715ce840992cfbcc007a014f96cc42218b6741e9c82d0b96d01ca6309ad47edc`）
- 独立验收申明：本席全部关键断言自行现跑（五套 selftest 复跑＋**自搭真机实拉起夹具三臂＋修前代码副本对照臂**＋回退五态自写探针＋diff 面现算＋编码直探针），未照抄回执读数。验收全程 git 只读（show/diff/log/rev-parse/status），零 git 写。夹具与读数留证＝`.scratch/QA-1212/`。

## 一、逐测项三态取值＋实测读数

### T1 五套 selftest 复跑＝PASS【本席独立现跑】

- watchdog：`python tests/selftest_watchdog.py` 退出码 **0**·末行 **44 passed, 0 failed**（基线 35＋新 9＝只增·派发口径 ≥44 成立·`wd_selftest.log`）。新 9 rec 中真机三枚（real-launched via relative bat / console title verbatim / relaunch logged）＋回退锁六枚本席窗内全绿具名在场。
- proxy 主套：两跑互验＝run1 **93/93 PASS**／run2 **93/93 PASS**（退出码均 0·`proxy_run1/2.log`）＝派发在册的 gate 心跳计时枚本窗零红，两跑读数如实登记。
- 四邻对在册快照零增长：monitor **78/80**（FAIL 枚名＝{`ext.json optional key gate_at only`,`ext.json without a fresh push carries neither gate nor gate_at`}＝{gate_at×2} ⊆ 允许集 ✓）／gateway_status **15/18**（红集具名＝{GS-2,GS-4,GS-5} ⊆ 允许集 ✓）／registry **6/6**／daily_report **15/15**（`monitor/gwstatus/registry/dailyreport.log`）。

### T2 真机实拉起独立复现＝PASS【本席自搭夹具·与工程席夹具不同码同形制】

夹具＝`.scratch/QA-1212/rm/`（throwaway 端口 **19231**／锁 **43991**·与 selftest 19120/43980 零撞）：自写 GBK+CRLF+规范 title 行 bat（`[19231] QA1212 bat repro (关掉=停服务)`）＋自写 listener＋config 配 `proxy_launch={"cmd":["cmd.exe","/c","qa-rel-start.bat"],"cwd":"<bat_dir>"}`＝**相对 bat＋cwd 键＝生产形制**。看门狗 `--cycles 2` 实跑：

- **端口起监听＝True**（bat 路由真跑实据）；看门狗日志行 `relaunch issued: pid=34676 cmd=['cmd.exe', '/c', 'qa-rel-start.bat']`＝bat 路由在场。
- **GetConsoleTitleW 标题回读逐字等值＝True**（读数 `[19231] QA1212 bat repro (关掉=停服务)`＝GBK bat 内 `title` 行经 chcp 936 全链无损）。
- 测毕自产面清理：children taskkill＋端口/锁复扫 **0 枚监听**（free）✓。

### T3 回退五态＝PASS【自写探针＋真机臂，不只看 selftest 绿】

直探针 `wd.read_proxy_launch`（七态含两加分态）：无键／非 dict／cmd 非 list／空 cmd／空串 token／非 str token／cmd=True → **全部返回 None**＝fail-safe 对等 ✓。真机臂 C：`proxy_launch={"cmd":[]}`（坏值→None）＋`collector_script` 指夹具 listener → 看门狗走**直起路由** `cmd=[sys.executable, <listener>, --config, cfg]`→端口起监听＝回退安全实路证 ✓（坏值态＝直起对等·回退五态＝键缺失/键坏→直起路由语义坐实）。

### T4 diff 闭集＝PASS（具名登记两点·见 §二-2/3）

- `git diff --name-only 3f67ee1..9079da8`＝**六文件**＝watchdog＋selftest_watchdog＋CHANGELOG＋MANIFEST（＝派发四枚预期面）＋`.collab/drafts/DF-20261211-CONTITLE.md`＋`.collab/returns/engineer/OPS-1212-CONTITLE-return.md`（＝登记笔 9079da8 内的两枚单据面·非代码面）。
- DF V-1 命令在 HEAD 现跑＝**2**（＝上述两枚 collab 单据件·工程席当时跑＝0 因当时两枚未跟踪/未存在＝时点差如实登记）；**代码面闭集成立**：`git diff 3f67ee1..9079da8 -- gateway/collector_proxy.py gateway/keyauth.py start-proxy.bat`＝**0 行**；功能件 bce2090 单笔文件面＝四枚＝代码改动面零越集。
- 改动量现读：watchdog `+5 −1`（`via_script = None` 初始化 1 行＋cwd 改点 1 行＋注释 3 行）＝语义 2 行在 S-1「≤5 行」界内；selftest `+153`。
- `grep -c 'GATEWAY_VERSION = "rev17u"' gateway/collector_proxy.py`＝**1**＝零 bump ✓。

### T5 在岗零扰＝PASS

前后 PID 实扫一致：8080＝PID **6396**／8787＝PID **44288**（验收全程逐字对等·本席全程只读生产面）。生产 config（`D:\Strata-toolkit\token-ledger-proxy\config.json`）现读 `proxy_launch` 键＝**不存在**＝主理已回退现状如实登记 ✓。

### T6 编码锁＝PASS【直探针】

ledger_watchdog.py＝noBOM＋CRLF 1024／LFonly 0／loneCR 0 ✓；selftest_watchdog.py＝noBOM＋CRLF 502／LFonly 0 ✓；CHANGELOG.md＝BOM＋CRLF 415／LFonly 0 ✓；MANIFEST.md＝noBOM＋CRLF 798／LFonly 0 ✓（主理插入段形制独立验净）。

### T7 登记笔核面＝PASS（主理代记面·非席位 diff）

CHANGELOG 条目＋MANIFEST §2.50 要点与本席复跑读数对合：35→44／93/93 两跑／四邻快照具名／GATEWAY_VERSION 零 bump／五态回退锁＝逐点吻合，无虚记。

## 二、诚实登记（黄）

1. **V-4 生产在岗验证未做**＝换窗后主理机况工序（DEC-HOST-20261210-PRODSEATS-NOAUTO）；本判词不含在岗读数；生产 config 现无 proxy_launch 键＝bat 路由在岗仍未激活。
2. **CHANGELOG/MANIFEST 登记笔＝主理代记**（工程席读面被敏感值闸拦＝裁决③在册）＝归因面如实登记；笔面内容 T7 已核。
3. **登记笔 commit 含两枚 collab 单据文件**（DF 草稿＋回流件入链）＝V-1 在 HEAD 读数 2≠0＝治理单据面随登记笔入链＝沿 KEYPULL collab 面口径具名登记，不构成代码面越集。
4. **monitor 78/80 {gate_at×2}／gateway_status 15/18 {GS-2,4,5} 旧红案沿册**（对开工快照零增长成立）。
5. **真机对照臂读数与派发预期不符＝缺陷非绿**：派发预期「删 cwd 键（坏值态）→看门狗走直起路由服务仍起」经本席实测**不成立**——`proxy_launch` 合法 dict 无 cwd 键**不是坏值态**（read_proxy_launch 返回 `{"cmd":[...], "cwd":""}`），修后 popen `cwd=""` 直抛 `WinError 123`＝该臂端口永不起（看门狗主循环 :925 总 catch 续跑不崩）。真回退＝五坏值态→None→直起（T3 臂 C 证绿）。缺陷已立案＝见 §三。

## 三、伴生缺陷票（本席出票＋定级）

`.collab/tickets/DEF-QA-20261211-CWDEMPTY.md`＝**P2**：`launch_ledger` :698 实现 `via_script["cwd"] if via_script else HERE` ≠ DF S-1 规格原文 `via_script["cwd"] or HERE`（launch_guarded :450／launch_engine 同形制先例）；工程席回执 §三「判定等价（空串落 HERE＝or 语义）」断言不实（三元只挡 None 不挡空串）。回归实证两臂对照（本席夹具）：

- 臂 E（`proxy_launch`＝合法 dict＋**绝对路径 bat**＋无 cwd 键）：**修前**（3f67ee1 代码副本 `.scratch/QA-1212/pre/`跑同一 config）port_up＝**True**＝修前可用形制；**修后**（HEAD）WinError 123·端口永不起＝**修前可用、修后败北**回归。
- 事故期键形制（相对 bat＋无 cwd 键）：修前 rc=1 死循环／修后 WinError 123＝两态皆不可用＝在岗零实害（生产现无该键＝T5 坐实）。
- 最小直探针：`Popen(cmd, cwd="")` on Windows 即抛 WinError 123（＝非夹具特殊形制，普适语义）。

修法建议已随票：改 `or HERE` 收敛三处同形制＋补两枚 selftest 锁（绝对 bat 无 cwd 键回归臂＋cwd="" 落 HERE 直证）。

## 四、红黄计数

- **红（V 系锁面 FAIL）＝0**（V-1～V-7 全部对号 PASS：V-4 非机械锁＝主理工序移交在册）。
- 黄（登记项）＝5（§二-1～5）。
- **伴生缺陷票＝1 枚·P2**（DEF-QA-20261211-CWDEMPTY·缺陷面在 V 系锁面外＝不判红主档、独立立案追修）。

## 五、签结语

**PASS＝建议收口 OPS-1212-CONTITLE 主档，伴生缺陷票 DEF-QA-20261211-CWDEMPTY（P2）追修不挂本单。** 核心主张逐条独立现跑坐实：①bat 拉起腿从纸面转真跑＝本席自搭夹具实拉起端口起＋GetConsoleTitleW 标题回读逐字等值（相对 bat＋cwd 键＝生产形制）；②回退安全＝五坏值态全 None→直起路由实路证（臂 C 端口起）；③代码改动面闭集＝watchdog＋selftest 两枚·collector_proxy/keyauth/bat 零行·GATEWAY_VERSION 零 bump；④五套对开工快照零增长（watchdog 44／proxy 93/93×2／四邻具名红集⊆允许集）；⑤编码四形制锁净；⑥在岗零扰（PID 前后一致·生产无键现状登记）。唯一规格偏差＝三元 vs `or` 空串态＝已立案 P2 追修（回归臂修前/修后对照双证在册）＝修复后另笔小验收即可。

## 六、哈希链

- 直修单真源 sha256 `af59b97011d3b454cdb75bfa5a5a7aa967341dc79c00224a806f8119e0458ce5`（现算吻合）
- ← 工程席回执 sha256 `715ce840992cfbcc007a014f96cc42218b6741e9c82d0b96d01ca6309ad47edc`（现算）
- ← 功能件 `bce2090` ← 锚 `3f67ee1`；登记笔 `9079da8`（merge-base --is-ancestor 两段坐实）
- ← 本件 sha256＝见落盘实算（随投递消息报值）

## 七、投递前对账与纪律回执

1. 投递前对账槽行＝**不适用**：本判词不引用 claim 登记表实例件内主张（全部锚点＝本仓代码现读＋本席现跑读数·沿 KEYPULL 判词先例口径）。
2. 验收全程禁 git 写：零 commit/checkout/reset（仅 show/diff/log/rev-parse/merge-base/status 只读）。
3. 真机臂全程 throwaway（19231/43991）＝未触在岗 8080/8787；测毕自产进程清理＋端口/锁复扫 free；修前代码副本居 `.scratch/QA-1212/pre/`（git show 只读取源）。
4. 跨席经主理：未与产品/架构/工程直连。
5. 本席自产面＝`.collab/audits/` 本判词＋`.collab/tickets/` 缺陷票（写域在册）＋`.scratch/QA-1212/`（五套日志＋真机三臂夹具与读数＋修前副本·随票销）。
6. 机械锁绿≠验收绿申明：本单被验面含渲染结果类（bat 窗口标题）＝判词以本席真机取证工件（title.txt 回读＋端口实扫）为输入，未以 selftest 绿凑签。

—— QA 席（沈得严）· 直修单全量独立取证验收判词 · 2026-12-11 · 全程 git 只读＋独立现跑。

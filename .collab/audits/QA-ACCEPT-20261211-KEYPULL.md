# QA-ACCEPT-20261211-KEYPULL · OPS-1211-KEYPULL NAS key 快照接收腿（接入面隔离归因）· 维护微档 V 系取证验收判词

- 日期：2026-12-11 · 席位：QA（沈得严）· 载体：租约段＋B5 · 验收档＝维护票微档（票链档：验收＝V 系逐条独立现跑＋判词）
- 对象：OPS-1211-KEYPULL 施工 · 功能件 commit `34207c1`（主理所 commit·HEAD 现读）← 开工锚 `1cc01e2`（`git merge-base --is-ancestor` 坐实链序）
- 票面真源＝`.collab/tickets/drafts/OPS-1211-KEYPULL.md`（v2·sha256 `fde87608dd7361d805d7868192fb3636ed814f31dfc8c66cb743c1576d56107a` 现算吻合票头申明·现读全文＝验收锁 3a/3b'/3b'-W/3c/3d/3e/3f/③-4～③-9 定义处）
- 对照件（非判据）＝`.collab/returns/engineer/OPS-1211-KEYPULL-return.md`（sha256 `2fbe4ab4b331db48e530ebb5fa037602b8c8472ac155fc112e3736b00c5f5e02`）
- 决策口径件＝`.collab/drafts/PD-20261211-SNAPSHOT-LABEL-AUTHORITY.md`（sha256 `57a60aeb7392e48a3060e6303a281fb9e6b664c42776874e5e564b592b7f97d2`·红线＝自持 key 直接接入／NAS 网关间接接入＝两本署名不混）
- 独立验收申明：本席全部关键断言自行现跑（自写 AST 探针＋自搭真机腿夹具＋五套 selftest 复跑＋diff 面现算＋直探针），未照抄工程席回执读数。验收全程 git 只读（show/diff/log/rev-parse），零 git 写。

## 一、逐测项三态取值＋实测读数

### T1 五套 selftest 全套复跑＝PASS【本席独立现跑】

- proxy 主套：`python tests/selftest_proxy.py` 退出码 **0**·末行 **93/93 PASS**（`qa_proxy_run1.log`）＝③-2 基线 ≥81 只增不减成立；**本席一跑全绿，未撞工程席登记的 flaky 两枚**（client disconnect／5 concurrent streams）＝无需两跑互验，如实登记一跑读数。
- monitor：78/80 退出码 1·红集＝{`ext.json optional key gate_at only…`}（gate_at×2 枚名）⊆ 允许集 {gate_at×2} ✓
- registry：6/6 退出码 0 ✓
- daily_report：15/15 退出码 0 ✓
- gateway_status：15/18 退出码 1·红集具名＝{GS-2, GS-4, GS-5} ⊆ 允许集 ✓（`qa_{monitor,registry,daily_report,gateway_status}.log`）
- 结论：邻四套对在册开工快照**零新增失败枚**（③-5 成立）。

### T2 ③-4 鉴权链 AST 零差分＝PASS【本席自写探针独立复跑】

`.scratch/QA-KEYPULL/qa_ast_probe.py`（`git show` 只读取两版本→`ast.parse`→逐枚 `ast.dump` 比对）：

- `auth_ok` EQUAL（dump len=1085）／`auth_ok_decide` EQUAL（len=1116）／`key_ring` EQUAL（len=4634）·退出码 0
- 函数集差分：ADDED＝`['face_of', 'snapshot_labels']`（预期新增）／REMOVED＝`[]` ✓
- 本席扩展面（超出票锁·加分取证）：台账分页与闸参数族函数级 ast 比对＝`_ledger_recent_payload`／`_ledger_rejects_page`／`_query_params`／`client_ip`／`_probe_ip_ok`／`_gate_params`／`_forward_headers` 全 EQUAL；`do_GET`/`do_POST` 体内差分逐行归因＝仅三处 `key_identity(self.headers, cfg[, client_ip(self)])` 调用点行（do_GET 1 对＋do_POST 2 对），闸判定语义零变。

### T3 接入面隔离实测（真机腿）＝PASS 15/15【本席自搭夹具现跑】

夹具＝throwaway 网关子进程（listen 127.0.0.1:18099／lock 43993／out_dir＋快照册全落 `.scratch/QA-KEYPULL/`）＋本地 ThreadingHTTPServer 快照供给侧（18793）＋假上游（18794）；脚本 `.scratch/QA-KEYPULL/qa_live_face_leg.py`（三跑绿收敛，前两跑红为本席夹具缺陷＝见 §二-5，非被测面缺陷）。探针读数（tag 一律台账/rejects 行回读＝完整 HTTP 腿，非仅直调）：

- (e-pre) url 置位→启动首拉落盘＋`[proxy] keydist snapshot pull leg on (interval 2s)` 在场＋**夹具实测收到 X-Subscribe-Token 哨兵头**（tokens=1）＝PASS
- (a) UA=`NASGateway/qa2-1.0` ∧ IP 127.0.0.1∈白名单＋快照在册 key→200·requests 行 `key=快照署名K1`＝PASS
- (b) 同 key 直连（UA 无标）→200·requests 行 `key=本面册署名K1`（同 fp 两行两署名＝快照零在场）＝PASS
- (c) UA 有标 ∧ IP 不在列（cfg 置 10.255.255.1）→direct·末行 `key=本面册署名K1`＝PASS
- (d) indirect＋fp 不在快照册→usage 面（在册 K3）`key=NASGW` 不回落 fp；reject 面（无册 K4）`key=NASGW`＋401 字节对等＝PASS
- (f) 供给侧挂（夹具 shutdown＋server_close→拒连）→旧快照册**字节不动**（103B==103B）＋stdout 恰见 `keydist: pull failed …` 状态行 1 枚＋**哨兵 token 零出现于子进程 stdout**＋在岗 chat 仍 200＝鉴权零影响＝PASS
- (e) `key_snapshot_url=""`（缺省停用态）→子进程 stdout **无** `pull leg on` 行＋夹具 hits 零增长（1→1）＝线程不启动；reject 行 `key=fp 自身（99af02e9）`＝现势对等＝PASS
- 3c 闸隔离扩形：快照在册但本面册不在册 key（K2）direct GET＝401 字节对等 ∧ indirect POST＝401 字节对等（rejects 行 2 枚）＝快照与面判定均不授予/不撤销闸权＝PASS
- 辅助直探针（`.scratch` 内联）：3d 路径单用途负锁＝`key_snapshot_file ∈ auth_key_files`→`snapshot_labels` 返回 None＋一次性状态行在场（含 Windows normcase 分隔符变体仍拒）；`key_identity(ip 缺省 None)` 恒 direct＝本面册 label；direct 侧快照专 key→tag＝fp 自身（快照层零在场）；`face_of` 畸形输入（ua None／ip 空／ips 非 list）全落 direct（安全侧）＝全绿

### T4 零明文哨兵＝PASS

- diff 面（`git diff 1cc01e2..34207c1`）token 相关新增行逐枚现读：代码面＝`cfg.get("key_snapshot_token")` 读取面＋`req.add_header("X-Subscribe-Token", token)` 注入面（零字面值）；config.json.example＝`"key_snapshot_token": ""` 空占位＋comment 释义（零真值）；selftest＝夹具假 token `KD_TOKEN = "kd-sentinel-token-4c1d"`（票 ④ 允许夹具假值·形制核验＝显式 sentinel 命名非真实形制）。
- 本席真机腿哨兵 `qa2-sentinel-token-zx9k`：childA/B/C.log＋outA/outB 全部 requests/rejects/daily-report/ledger-service 文件 `grep -c` **全 0**。
- 硬编码面：diff 新增行 IPv4 字面值扫描＝gateway/** 新增行 **0 枚**；10.0.0.9×2 枚居 selftest 探针反例（夹具 IP-not-listed 用例）；127.0.0.1 枚全居测试夹具面＝代码零硬编码地址申明坐实。

### T5 diff 面闭集＝PASS

- `git diff --stat 1cc01e2..34207c1`＝**六文件闭集**（CHANGELOG.md＋3／MANIFEST.md＋14／config.json.example＋7／gateway/collector_proxy.py＋129／gateway/keyauth.py＋96／tests/selftest_proxy.py＋503；合计 +743 −9）＝与票面 5 文件＋候裁-3/4 已裁改扩容后的 example 吻合。
- ③-1 命令（闭集正则含 example 随裁改口径）越集计数＝**0**。
- ③-6 邻面：`git diff 1cc01e2..34207c1 -- monitor/ reporting/ bootstrap.py data/ docs/ logs/ tests/selftest_{monitor,registry,daily_report,watchdog,gateway_status}.py`＝**0 行** ✓（example 已裁改入租约＝从本面移出＝§二-2 登记）。
- 鉴权参数面逐针现读：`_AUTH_401_BODY`／`_AUTH_ALLOW`／`_PROBE_ALLOW_ROUTES` 定义行两版本逐字节 EQUAL；diff 新增行对 `_AUTH_401_BODY|_AUTH_ALLOW|_PROBE_ALLOW_ROUTES|_probe_ip_ok|fail-closed` 命中数＝**0**＝白名单闭集/default-deny/fail-closed 零触。

### T6 不可动项抽查＝PASS

- 台账分页机制：`_ledger_recent_payload`／`_ledger_rejects_page`／`_query_params` 函数级 ast 两版本 EQUAL（T2 扩展面）。
- 台账表列结构：真机腿 requests/rejects 行回读＝字段面 `ts/src/model/key/fp/method/ip/error/auth_reject/route` 既有闭集内＝indirect 署名走既有 `key` 列＝零扩列（票 v2 识别形制裁定 6 坐实）。

### ③-7 编码守卫＝PASS【直探针】

六面逐件现算：keyauth/proxy/selftest/MANIFEST/example＝noBOM＋全 CRLF ✓；CHANGELOG＝BOM＋CRLF 保持 ✓（六面全 True）。

### ③-8 版本锁＝PASS

`grep -c '"rev17t"' gateway/collector_proxy.py`＝**0**／`'"rev17u"'`＝**1**（PD-2 已裁 bump＝按裁值验）；selftest 内版本针同读数（93/93 内含）。

### ③-9 非机械申明＝N.A.（不入机械闸·沿册）

在岗激活＝主理机况工序（五键落 config＋token 人递＋换窗）；供给侧真网联调＝本票＋OPS-1211 Runbook 两件齐呈窗口令——本判词不含在岗读数。

## 二、诚实登记（黄·不判红）

1. `.collab/config/seat-permissions.json` **M 态未入 commit**＝主理侧既存改动（开工前既存·工程席未触碰·非本席产出）＝处置归主理 commit 时单独裁决。
2. `config.json.example` 已入 commit＝候裁-3/4 **已裁改**口径（租约 path_globs 含 example）＝票 ④ 禁动清单原文（候裁未裁态）与之的差＝沿 KEYSYM 候裁先例随动＝本席按裁改后口径判绿具名登记。
3. **PD-3（A 侧 UA 打标）未就位**＝现势全部流量归 direct＝行为逐字节对等＝过渡态语义在册（真机腿 (e) 缺省停用态实测对等成立）。
4. **生产五键落 config＋token 人递＋换窗未做**＝在岗仍 rev17r（本票产物＝盘上品候口令）。
5. **本席真机腿前两跑各 1 枚红＝本席夹具缺陷**（①夹具 shutdown 未 server_close→监听套接字残留连接挂起非拒接；②(f-pre) 探针双重否定逻辑反），非被测面缺陷＝修正后三跑 **15/15 全绿**；三跑过程日志与脚本全留 `.scratch/QA-KEYPULL/` 可复核。
6. LAN 无 TLS＝源 IP/UA 可伪造＝归因面固有敞口（票 v2 识别形制裁定 4 在册·非机械可锁面·闸权不受其影响＝最坏＝署名挪进对端册＝本面册不被污染＝本席真机腿 (c)(d) 实测佐证合取判定与不回落语义）。

## 三、红黄计数

- **红（判红面 FAIL）＝0**
- 黄（登记项·不判红）＝6（上表 §二-1～6；其中 1/4 归主理机况面，5 系本席取证过程自纠登记，3 系过渡态在册）

## 四、签结语

**PASS＝建议收口。** 核心主张逐条独立现跑坐实：①鉴权链三函数 AST 逐枚零差分（本席自写探针）；②接入面隔离归因真机腿全绿＝direct 侧署名链现势零变＋快照层零在场，indirect 侧只取快照 label／NASGW 不回落 fp，两本署名互不穿透（决策者 14:29 红线机械坐实）；③拉取腿失败闭集＝旧册字节不动＋状态行零 token＋在岗鉴权零影响；④停用态（缺省）＝线程不启动＝行为现势对等；⑤快照路径单用途负锁封堵一本两用；⑥闸权与面判定解耦（快照在册 key direct/indirect 双侧 401 字节对等）；⑦diff 六文件闭集＋邻面零触碰＋鉴权参数面逐针零变＋台账列结构/分页零触；⑧主套 93/93＋邻四套对开工快照零增长；⑨零明文哨兵三面（diff 面／真机腿产出面／夹具形制）全净。遗留四项归主理另案（在岗换窗＋token 注入＋seat-permissions M 态＋PD-3 A 侧），不挂本单。

## 五、哈希链

- 票面真源 sha256 `fde87608dd7361d805d7868192fb3636ed814f31dfc8c66cb743c1576d56107a`（现算吻合票头申明）
- ← 工程席回执 sha256 `2fbe4ab4b331db48e530ebb5fa037602b8c8472ac155fc112e3736b00c5f5e02`
- ← 决策口径件 sha256 `57a60aeb7392e48a3060e6303a281fb9e6b664c42776874e5e564b592b7f97d2`
- ← 功能件 commit `34207c1` ← 锚 `1cc01e2`（merge-base --is-ancestor 坐实）
- ← 本件 sha256：见落盘实算（随投递消息报值）

## 六、投递前对账与纪律回执

1. 投递前对账槽行＝**不适用**：本判词不引用 claim 登记表实例件内主张（全部锚点＝本仓代码现读＋本席现跑读数·沿 LEDGERSPLIT 判词先例口径）。
2. 敏感值共享闸零拒读（无回避取用·无停手点）。
3. 跨席经主理：未与产品/架构/工程直连。
4. 验收全程禁 git 写：零 commit/branch/checkout/reset（仅 show/diff/log/rev-parse/status 只读）。
5. 真机腿全程 throwaway（18099/18793/18794＋lock 43993）＝未触在岗 8080/8787；测毕端口三枚复扫全 free，无残留监听进程。
6. 本席自产面＝`.scratch/QA-KEYPULL/`（脚本＋五套日志＋真机腿夹具与读数留证，随票销）＋本判词（`.collab/audits/` 写域）。

—— QA 席（沈得严）· 维护微档 V 系取证验收判词 · 2026-12-11 · 全程 git 只读＋独立现跑。

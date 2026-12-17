# QA 节点4 独立验收判词 · TK-UNIGW-SWITCHCTRL-20261217-1（控制面基建·写面＋审计行＋split-switch 热开关＋管控页骨架）

- 验收席＝QA（本窗新实例·fresh 视角·不采信工程席自读数·全当轮现跑）·2026-12-17
- 被验笔＝载荷 `2ab608e65251da1fc31196946fa3000f2e281323`（八枚）＋回执 `759cfd9de4698a445c6b5762d4edbfa302829581`（回执本件一枚）·ANCHOR 前笔 `2b463d8f35d559c82c6acde7cf3aa13d441fc085`
- 票面真源＝`.collab/tickets/TK-UNIGW-SWITCHCTRL-20261217-1-control-plane-infra.md`（released·票体四字段＋租约段全读）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现读直证：line 52 ts 2026-12-17T03:23:53Z hash `db1944a4…` 五目 path_globs＋line 53 `lease_amend` ts 03:35:00Z signed_by lead＝扩两枚（plugin_declaration.py＋tests/selftest_comfy_split_parity.py）＝与回执 §头逐字段恒等✓
- AC 编号真源＝`.collab/drafts/PRDDOC/产品需求书-v0.2-增补段.md` 7.5＋九节（AC-7/9/10/11/12/13/14 全文现读）
- 现场红线＝8080 生产面零触·config.json 零触·生产申报件（git-tracked plugin_declaration.json）零写·全部夹具居系统 temp·本席全程独立跑不重启不杀进程
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（全部主张挂仓内现读＋命令现跑读数·沿 12-15/12-16 回执同判在册）

## 总结论

**总判＝通过（收口门绿）· 红 0 实施面 · 字面臂如实红 1（归因＝票面措辞·DEF-1 呈拍级）· 观察 3 · 候主理验收窗四枚（活体锚）**

实施面（被验两 commit）零红项；AC-13 字面 grep 臂＝措辞面恒不可达（命中笔系 ANCHOR 前既有 prose 注释·票自设禁动面所锁），行为面全绿＝如实登记＋定级呈出不终裁。活体锚四枚需 8080 换码窗＝候主理验收窗＝如实登记不假报。

## A. 逐项 AC 判定（逐项通过/不通过＋证据读数）

### AC-7 直通模零编排 legs 单腿 full ＝ 通过（仓内面）· 活体臂候主理窗
- 复跑 S4 三钉绿（classify 计数桩零触＋kind=passthrough＋计量提交行 kind_task=passthrough）＝本席现跑；
- **QA 自有无桩臂**（探针 P7/P7b）：直通模真链提交＝200＋job.kind=passthrough＋`facade_task_metering.jsonl` submit 行 kind_task=passthrough＝零桩直证；legs 单腿 `("full", A_URL)`＝`run_passthrough` :1837 现码直读（job.legs append full 面值）＋`_LEG_RECOVERY` full→free 族在册；
- 活体在册图计量收口行 family=full grep prompt_id＝需生产真图提交＝候主理换码窗。

### AC-9 切换零损失（在途按提交时模式·零重启）＝ 通过（仓内面）· 活体臂候主理窗
- 复跑 S5 绿：提交定判后翻开关（True→False→True 交叠在途窗）job.kind 零变＝kind 入栈定判冻结钉；
- 现码直读：kind 在 `Job(ext, kind, …)` 入栈一次性携带（:2443）＝执行器按 job.kind 分派（:2117 `if job.kind == "split"`）＝切换动作对在途 job 实体零回写路径＝构造性成立；
- 8080 pid 零变对读＝生产面＝候主理换码窗。

### AC-10 控制卡端到端 ≤5s ＝ 通过（仓内面）· 浏览器活体臂候主理窗
- 复跑 S2a/S2b 热翻一拍往返绿＋写面回包 `effective_by_s:5`（S3c 绿）；
- **QA 自有同源臂**（探针 P4/P5）：写面落值后下一守卫读即真（True）；手改申报件与写面对守卫读恒等（False）＝(mtime_ns,size) 守卫＋提交腿每拍现读＝秒级传导构造性成立；
- 浏览器翻页活体直证＋截图＝闸三真机面＝候主理换码窗（工程席回执 §二已如实申报未完范围）。

### AC-11 写面与提交面同闸 ＝ 通过
- 复跑 S3a 绿：无 key `POST /comfy/admin/split-switch` 与无 key `POST /comfy/prompt` **401 报文逐字节恒等**；
- **QA 探针 P1 独立复现**恒等＋P6b `GET /comfy/admin` 无 key 401（页面同矩阵闸内）；
- 现码直读：写面 handler 体内零 key 判定腿＝闸＝`auth_key_middleware` method×path 全矩阵 default-deny 单源（:2641 现读·闸先于路由＝401 先于 404）＝单源律无二次闸✓；
- 8080 内核面：`_AUTH_ALLOW` 闭集（collector_proxy:1181-1184 现读十枚）零含 `/comfy/admin*`＝内核顶闸先于门分流（do_POST :2303 现读）＝两路 /comfy 路由同闸＝回执 §三「两谱系并存」如实申报在册（plugin key_unset 三段体 vs kernel `_AUTH_401_BODY` authentication_error）＝各自对等成立·8080 面活体读数形制随换码窗对读。

### AC-12 审计行统一形制 ＝ 通过
- 复跑 S3e/S3f 绿：一行四键 `{ts,key_fp,object,old,new}`＋object=split_switch＋old/new 对翻＋fp=sha256[:8]；
- **QA 探针 P3b/P3c**：审计文件落 `out_dir`（GATEWAY_WORK 夹具面）`comfy-admin-audit.jsonl`＝尾行四键恒等＋**账面无 key 明文**（fp-only 隐私面直证）；
- fail-open 壳＝写炸一行归因不拦控制（计量先例逐字·现码 :4424 直读）＝形制在册。

### AC-13 两面分治 ＝ 行为面通过 · 字面 grep 臂如实红（措辞面既有命中·DEF-1 呈拍级）
- 行为面全绿（复跑 S6a/S6b）：monitor.js/ext.js 零 POST 调用位（`method\s*[:=]\s*["']POST` 双 0）；`git diff 2b463d8..HEAD -- monitor/` **零差分**（本席现跑空输出）；admin.js 恰一行 fetch 且目标钉死 `/comfy/admin/split-switch`、零 fetch /monitor 或 /ext；
- 字面臂：票面串 `grep -c 'fetch.*POST|method.*POST'`＝monitor.js **1**／ext.js 0＝≠0 判据面值不成立；**根因直证**＝命中行＝monitor.js:934 prose 注释（`// … method (GET/POST) rides in the time cell…`）＝`git show 2b463d8:monitor/monitor.js | grep -cE` 现跑＝**1**（ANCHOR 前既有）＝monitor/ 属票面自设禁动面＝**修字面即违禁动白纸**＝措辞臂恒不可达；
- 判：行为面（分治本体＝零写请求／动作不落 monitor 面）通过；字面臂不通过属**票面判据措辞缺陷**（未锚 ANCHOR 基线），归因开票侧非实施侧＝见 DEF-1 呈拍。

### AC-14 控制链同源 ＝ 通过（附 OBS-1 观察）
- 路径单源＝`_plugin_decl.DECLARATION_PATH`（装载腿/写面/读面三处同源现读直证·零第二路径源）；
- 恒等臂（探针 P4/P5）：管控页写 vs 手改申报文件→守卫读行为恒等＝条目38 控制链契约同源直证；
- 附挂节白名单扩名沿 EXPVIZ 先例（S2e 两臂复跑绿＝check_shape 布尔形状闸在岗＋内核 plugin_registry.validate 零顶层野键闸零触沿裁）；
- 观察 OBS-1（见缺陷/观察清单）：写面整档重排＋parity P1 钉与活开关面相撞＝治理摩擦非功能缺陷。

## B. 独立复跑读数（anaconda `C:/ProgramData/anaconda3/python.exe`·本席自跑不采信回执）

```
selftest_switchctrl.py            RESULT: 23 passed, 0 failed      ✓（新套全绿）
selftest_termdom_rename.py        RESULT: 67 passed, 0 failed      ✓（路由册 16＝14+2 相对式·绝对值如实）
selftest_comfy_split_parity.py    RESULT: 51 passed, 0 failed      ✓（P1 三钉滚更后）
selftest_plugin_registry.py       RESULT: 53 passed, 0 failed      ✓（邻面零回归）
selftest_consume_legs.py          16 checks, 16 green, 0 red       ✓
selftest_monitor.py               92/92 PASS                       ✓
selftest_observability_container.py RESULT: 26 passed, 0 failed    ✓
selftest_facade_route_arm.py      RESULT: 12 passed, 0 failed      ✓（六册只增不减·超出票点名六册加跑一枚）
```

＝与回执 §三读数逐项对拍恒等·本席读数为真源。

## C. 代码纯度抽查 ＝ 全绿

- **写域闭集差分**＝`git show --stat 2ab608e` 恰八枚：comfy_gateway.py／plugin_declaration.json／admin/admin.html／admin/admin.js（四枚落租约五目）＋tests/selftest_switchctrl.py＋selftest_termdom_rename.py（两枚落 tests/** 声明闭集）＋plugin_declaration.py＋selftest_comfy_split_parity.py（两枚落 lease_amend 03:35Z 裁扩目）＝**名册零越界**；回执笔 759cfd9 恰一枚落 `.collab/returns/engineer/`（租约在册目）✓
- **deny 面零触直证**＝`git diff 2b463d8..HEAD -- monitor/ gateway/keyauth.py gateway/collector_proxy.py gateway_weights.yaml config.json docs/ data/` **空输出**（现跑）；
- **parity 三钉实算**＝`git rev-parse 2ab608e:<三件>` ＝ `f07475a5…`／`e8f28cb7…`／`71c39bdc…`＝与 P1 册内新钉逐枚恒等＝「现值现算滚更」申报属实；
- **夹具零仓内落盘**＝全仓 find `*.sw.tmp`／`comfy-admin-audit.jsonl`／`switchctrl_declaration*` ＝ 0（探针跑后复验仍 0）；
- **comfy_gateway.py 既有 handler 语义**＝h_prompt 唯一改行＝`kind = split_rules.classify(graph)` **逐字移入 else 分支**（diff 直证：删一行＝`+        kind = split_rules.classify(graph)` 缩进随 if 落位＝假路字节语义零动）；其余全为纯新增段（控制面段＋路由册尾两枚）＝既有路由/中间件/闸面零触碰；
- **路由计数**＝`grep -n add_post` 现读 5 枚（prompt/upload/free/interrupt＋**admin/split-switch 新增 1**）＋GET 新增 1（/comfy/admin :4590）＝回执申报恒等；
- 工作树现势＝HEAD=759cfd9·码面 tracked 零脏（status 仅他席在途治理件＝与本票两 commit 无关不入判面）。

## D. 黑盒探针（QA 自有独立臂·in-process runtime 同形制装载·零生产触）

夹具＝系统 temp 全套（GATEWAY_WORK/PROFILE/DECLARATION/COMFY_ROOT）＋fixture key fp8 映射；脚本留证 `.scratch/QA-SWITCHCTRL-1217/qa_blackbox_probe.py`（gitignore 区沿册）。

- **P1 无 key 恒等**＝401＋与 /comfy/prompt 报文逐字节恒等 ✓
- **P2 错体扩充集七式**＝int-value/null-value/missing-key/json-list/json-scalar/empty-obj 全 400 具名 ✓；**double-key-plus**（`{"value":true,"value":false}`）＝200 写 false＝JSON 解析器重复键 last-wins 塌缩后过闭集（OBS-2 登记级观察＝语义确定无安全面）
- **P3 审计面**＝申报夹具落值 ✓＋out_dir 审计尾行四键＋fp ✓＋**账面无 key 明文** ✓（P3b 首读 rows=2＝探针自身 P2 意外合法写所致＝实现无错＝本席复核对账后归零）
- **P4/P5 同源恒等**＝写面→守卫读即真／手改申报→守卫读恒等 ✓（AC-14 臂）
- **P6 页骨架**＝带 key 200 text/html＋BOOT 注入＋JS 内联＋零残占位（`__ADMIN_JS__`/`/*__BOOT__*/null` 零在位）＋无 key 401 ✓
- **P7 直通真链**＝无桩提交 kind=passthrough＋submit 行 kind_task ✓
- **P8 卫生**＝`.sw.tmp` 残留 0＋申报件重写后仍合法 JSON ✓

探针 PROBE 2 项 FAIL 甄别＝P2 一式＋P3b 行数均归因探针自身预期/JSON 解析惯例＝实现面零违例＝观察登记不判红。

## E. 活体锚四枚（候主理验收窗·如实登记）

1. AC-10 活体＝管控页浏览器翻页→`git diff` 申报文件值变→≤5s 提交面行为随模（生产 8080）；
2. AC-7 活体＝在册图直通态计量收口行 family=full＋legs 单腿 grep prompt_id；
3. AC-9 活体＝切换窗三 Comfy 队列零在途读数＋8080 pid 零变对读；
4. 闸三＝浏览器真机开关卡一轮截图（含直通模常驻警示条回显）。

＝config.json 属禁动面＋换码/重启动作归主理四段部署流程＝本席判候主理窗不构成判红输入；8080 面两谱系 401 读数形制对读随该窗顺收。

## 缺陷清单（呈现定级·不终裁）

- **DEF-1（票面措辞缺陷·建议定级 P2 登记级·归因开票侧）**：AC-13 字面 grep 判据（＝0）未锚 ANCHOR 基线＝monitor.js:934 prose 注释命中系 ANCHOR 前既有（`git show 2b463d8` 现跑＝1 直证）＝判据措辞面恒不可达（达成需触票自设禁动面 monitor/＝两白纸自斥）。工程席未动禁动面＋如实登记字面 1/0＋行为面 0/0＝处置正确。建议处置＝票面 AC-13 措辞勘正（行为面调用位钉为判据真源·字面臂加 ANCHOR 基线注）随收口笔或勘正薄票。**实施面不因此判红。**
- **OBS-1（观察·沿册移交后续票）**：写面整档 `json.dumps(indent=2)` 重排＝单值写重排整文件布局（compact 数组展开＝git diff 面大于值变化本体）；同时 parity P1 钉 plugin_declaration.json `e8f28cb7…`＝**生产真翻开关后 parity 册 P1 判红**（QA 仿真直证：翻 True 后现算 blob `b019a6a3…`≠pin·翻回亦非逐字节还原＝格式已重排）＝活开关面与转递钉面相撞＝治理摩擦（建议：OPS 薄票裁定 P1 对附挂节值豁免或活面随翻滚钉口径）。票 AC-10「git diff 申报文件值变」本体反因此可满足＝不构成功能缺陷。
- **OBS-2（观察）**：body 重复键塌缩 last-wins（P2 实测 200 写 false）＝RFC 8259 解析器惯例＝值语义确定＋审计 old/new 落值对＝无安全面＝登记即可。
- **OBS-3（既有事实沿册）**：401 两谱系并存（plugin key_unset 三段体 vs kernel `_AUTH_401_BODY`）＝回执 §三如实申报在册＝两面各自对等成立＝8080 面活体读数随换码窗对读。
- states.json 本票迁移登记＝主理 B2 面债沿册（回执 §一已申报）＝非缺陷。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件；收口（登记＋DECISIONS＋MANIFEST＋APIDOC 随滚）归主理笔；本席 commit 仅记账本判词件（前缀〔QA-SWITCHCTRL〕）·push 不做沿主理冻结；
- 本席全程只读生产面：8080/config.json/生产申报件/monitor/ 零触；探针夹具全居系统 temp；独立臂脚本留证 `.scratch/QA-SWITCHCTRL-1217/`（gitignore 区）；
- 同席多并发零＝本窗单实例；票体四字段零回改。

## 哈希链

- 票面件 sha256＝`a1923d03dcc5feab5b9dad340efded4cfc82392295151df79dd4908ae3aab2f1`（本席现读实算）
- ← 回流件 sha256＝`59cb51f81cd7968c1f8d9c949b8e028228aca5c9dd5faffe259c3922edcc5718`（本席现读实算）
- ← 载荷 commit `2ab608e65251da1fc31196946fa3000f2e281323` · 回执 commit `759cfd9de4698a445c6b5762d4edbfa302829581` · ANCHOR 前笔 `2b463d8f35d559c82c6acde7cf3aa13d441fc085`
- 本判词文件＝落盘后由 commit 笔承载（sha 见 commit 对象＝账本增量登记面·全量对账真相源＝git 提交链）

（节点4 独立验收判词·完）

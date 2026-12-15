# QA 节点4 独立验收判词 · OPS-1215-BATPY-1（start-proxy.bat 解释器缺省钉真主·维护票）

- 验收席＝QA 分票席位（qa-batpy 新实例·fresh 视角）·当轮现跑（被验施工笔＝`01b4f672933bc0364985e575bd3b7b875fea2163`＝判词窗链顶 HEAD 同笔）
- 票面真源＝`.collab/tickets/OPS-1215-BATPY-1-bat-interpreter.md`（正文＋rev-2 全读·states.json 现读 state=1 维护票✓）
- 租约对钉＝`.collab/ledger/leases.jsonl` 现跑 grep 直证两笔：笔一 ts 2026-12-15T00:47:47Z·hash `7ec630aef8d1ba0757d7a1a73f925e6cd117de62f368ebd5d9ed6feb810d61a5`·countersign `architect:4390dd1254d6b723`·path_globs=["start-proxy.bat"]；笔二 ts 2026-12-15T00:47:39Z·hash `56032e5ddfa7c0bb147735db2ee4e0a35c309a908af45683e90495e2fdb960b9`·countersign `architect:30d7ef56fb19b47e`·path_globs=[".collab/returns/engineer/"]＝与回执 §头两笔面值逐字段恒等✓
- 施工回执件＝`.collab/returns/engineer/OPS-1215-BATPY1-施工回执-v1.md`（只读消费·自报读数供对拍·本件读数为真源）
- 纪律自报＝全程只读＋无害夹具（短命 bat 臂现跑＋.scratch 临时副本＋.venv 解释器直调装载腿一问讯）；零杀服务零重启（8080/看护/三腿 1101/2001/3001/8787 在岗全程未触）；config.json 零改；bat 本体零改；零 add 零 commit；不 push。
- 夹具落位＝`.scratch/OPS-1215-BATPY-1-qa/`（本席自有＝批毕即删＝已删申报见席位节）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（主张出处＝仓内现读＋命令现跑读数）。

## 总结论

**红 0 · 黄 0 · 绿 6（V-1…V-6 全臂）· 口径差定性＝勘误级（非缺陷）· 备注 3 · 放行（收口门绿）**

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-1 写域对账＝绿
- `git show --stat 01b4f67` 现跑＝写集恰一枚 `start-proxy.bat`（+8/-2=numstat `8 2` 现读恒等）＝租约笔一 path_globs 射程逐字✓；租约外零写＝diff 名册零第二枚✓。
- 回执面（笔二射程）＝`.collab/returns/engineer/OPS-1215-BATPY1-施工回执-v1.md` untracked 在场（候收口笔带＝形制沿 GATEACCT 先例）✓。
- `git diff HEAD -- start-proxy.bat` 空＝工作树与 commit 逐字节同态；commit 内 blob＝`cee4b1a50d25a37cae6f01d16c571f6e00fc259a`＝回执 §头面值恒等✓。

### V-2 字节面核验＝绿
- 工作树 `start-proxy.bat` sha256 现算（certutil）＝`ed11a51346ef75214026dfe621505114a09d5f847263827fc3c6971cfbc4fb40`＝派工白纸面值恒等✓。
- 编码保真现跑＝1271 字节·非 ASCII 104B·`gbk` 解码全文件无异常✓·`utf-8` 解码抛 UnicodeDecodeError（＝非 UTF-8 直证＝GBK 守约）✓·CRLF 22＝行数 22·裸 LF 0＝全 CRLF 行制✓。

### V-3 定形四段对位现读＝绿
现码（GBK 解码逐行现读）：
- :12 `set "PY=%TOKEN_LEDGER_PYTHON%"`＝env 覆写居首①✓；
- :13 `if not defined PY if exist "C:\ProgramData\anaconda3\python.exe" set …`＝anaconda 面值臂②（带 :11 宿主面值例外白纸注释行一枚＝先例 watchdog-console.bat 口径文案在场）✓；
- :14-15 `if not defined PY if exist "%~dp0.venv\Scripts\python.exe" …` → `set "PY=python"`＝回退臂③保留（他机可迁）✓；
- :16 `echo [start-proxy] interpreter=%PY%`＝自报行④居 :19 启动行之前＝每臂选定后必出（四臂汇聚单点 echo）✓。
- fail-soft 语义零改＝diff 面零触 `gateway/plugin_bootstrap.py`（commit 写集单枚 bat 已证）＋装载腿归因行码面现读在场（plugin_bootstrap :170-172）✓；脚本头注 manual==watchdog（:5-6）零改保留✓。

### V-4 G-P1 缺省臂格＝绿（三读数闭格）
- 本席现跑 `set TOKEN_LEDGER_PYTHON= && start-proxy.bat --no-pause` → 自报行 `[start-proxy] interpreter=C:\ProgramData\anaconda3\python.exe`（缺省臂落 anaconda）✓；
- 撞锁一行归因 `[proxy] another proxy already runs, nothing to do`（bat exit=0）＝8080/锁 43177 在岗互斥＝派工白纸口径＝归因闭格非缺陷（码面对位现读＝collector_proxy :2878-2883 lock.bind 先于一切装载腿）；
- Win32_Process 现读佐证：8080 监听主 PID=36108·ExecutablePath=`C:\ProgramData\anaconda3\python.exe`·CommandLine＝anaconda python 直启 collector_proxy.py✓；
- 门注册活体正证（非 fail-soft）＝在岗 anaconda 内核 requests 册 `kind:"gate"` 行现跑计数 **26 枚**（tail 直证 plugin_id=comfy-split-facade·gate_kind=handler·status:200·seq 至 6426）＝门表 handler 门注册实锤；anaconda 解释器现核＝3.11.5＋aiohttp 3.8.5（import 现跑直证）＝缺省臂谱系装载腿零 fail-soft✓。

### V-5 G-P2 覆写臂格＝绿
- 现场环境事实（本席现读）＝宿主用户环境原生带 `TOKEN_LEDGER_PYTHON=C:\Work\LLM\Strata\terminal\python\python.exe`＝不设自设覆写时裸跑 bat → 自报行指该 Strata 值＝可覆面在岗活证✓；
- 本席另设 `TOKEN_LEDGER_PYTHON=C:\ProgramData\anaconda3\python.exe` 现跑 → 自报行 `[start-proxy] interpreter=C:/ProgramData/anaconda3/python.exe`（指该 env 值逐字＝本窗 set 传入即该正斜杠形制＝自报行忠实回显 env 值＝覆写臂语义达成）✓。

### V-6 G-P3 回退臂＋看护链＋G-P4 回归＝绿
- **回退臂夹具**（本席自有等价法）＝真身 bat GBK 读入→仅改 anaconda 面值→`C:\no-such-dir\anaconda3\python.exe`＋`%~dp0` 展开为仓根绝对路径（副本落 .scratch 时 %~dp0 语义等价保持）→GBK 重编码落 `probe-fallback-copy.bat`→清 env 现跑 → 自报行 `[start-proxy] interpreter=C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe`＝interpreter 落 .venv✓；
- **fail-soft 一行归因在场**（.venv 谱系装载腿直证）＝回退臂 bat 现跑撞锁先归（锁先于装载腿＝在岗互斥＝该臂不触 bootstrap＝码面 :2880 return 先于 :2905 bootstrap_hooks 现读白纸）＝本席改以 `.venv\Scripts\python.exe` 直调 `plugin_bootstrap.bootstrap_hooks()` 现跑 → `[plugin-bootstrap] plugin runtime load failed (ModuleNotFoundError: No module named 'aiohttp') -> zero handler gate, kernel default path (fail-soft, never raises)` 一行归因在场✓＝降级臂白纸不破；环境事实沿 ENV-MEMO-S2 白纸再核＝.venv 3.11.5＋`find_spec('aiohttp')` None（现跑直证）✓。
- **看护链现读**＝config.json `proxy_launch.cmd` 面值现读＝`["C:\ProgramData\anaconda3\python.exe","gateway\collector_proxy.py","--config","…\config.json"]`＝anaconda 面值；watchdog-launcher 腿现读＝ledger_watchdog :844 `read_proxy_launch` → :1045-1046 在岗路由行（logs/ledger-watchdog.log 路由行在场沿册）＋在跑实例活证＝8080 主 PID 36108 之父进程 54780＝anaconda python 直启 ledger_watchdog.py（Win32_Process 现读）＝看护 relaunch 腿与 bat 缺省臂**两路同指 anaconda**＝G-P3 同谱系判据达成✓（措辞差定性见口径差节）。
- **G-P4 回归**＝anaconda 解释器现跑 `tests/selftest_watchdog.py`＝**RESULT: 63 passed, 0 failed**＝绿✓。

## 口径差定性（派工要求项⑤）＝勘误级·非缺陷

- 差面＝票 §三 G-P3 措辞「看护 relaunch 走同脚本（脚本头注白纸＝manual==watchdog）」vs 现势：config `proxy_launch` 已 anaconda **直启** collector_proxy.py（不走 bat）＝bat 追正实际兑出面＝人肉起法。
- 本席现读三件定性依据：① ledger_watchdog `read_proxy_launch`＋relaunch 腿码面＝机制仍支持经脚本启动（proxy_launch cmd 配 bat 即走 bat），**现势 config 面值＝直启 anaconda**＝机制在岗、载体面值已滚；② 在岗活证＝8080 主进程由看护进程（54780·anaconda）relaunch 所生＝看护链实际取径＝直启 anaconda；③ G-P3 验收意图＝看护链与缺省臂同解释器谱系（anaconda）＝**已达成**（面值逐字恒等）。
- 判定＝票面该句属**票前复核未滚的现势陈述**（票 §一② 自证「config proxy_launch 同谱系追正」＝架构席开票时已知 config 已 anaconda 直启＝G-P3「走同脚本」措辞与 §一② 自相矛盾居票面）＝**勘误级＝票面措辞滚更白纸**（回执 ④ 兑出面移位白纸＋主理批准两路同指收法在册）；行为面无不达＝G-P3 判据实质（同谱系读数）绿＝不构成缺陷级。

## 备注（入案不阻断）

- **N1 状态链缺口归主理**＝states.json 现读该票 state=1（ticket_established）＝节点 2/3/4 签字链未在册＝工程席两次迁移呈 REJECT rc=2 如实留痕（ledger seq=103/104 在册沿回执 §五）＝本件＝节点4 验收结论输入件＝推态归主理按签链补跑（沿 CTKEYS/GATEACCT 判例形制）＝非码面缺陷。
- **N2 G-P2 自报行正斜杠形制**＝env 值以正斜杠传入时自报行逐字回显正斜杠＝bat 不自规范化路径＝语义无损（Windows 路径两形制等价＋`if exist` 臂不经该值）＝观察级非缺陷；宿主环境原生 `TOKEN_LEDGER_PYTHON` 指 Strata python＝覆写臂在岗活证顺带在册（该值持有者起服务＝落 Strata 谱系＝aiohttp 在场性归该宿主环境另案＝本票射程外）。
- **N3 `.scratch` 滞留面**＝工程席自有 `.scratch/OPS-1215-BATPY-1/` 留证件候验收闭窗后删（回执 §④ 白纸）＝本席建议随收口笔后清；untracked `tests/spike_ws_bridge.py`＝GATEACCT 审计 N5 既登沿册＝非本票产物。

## 观察项移交（登记·非判据）

- 锁臂先于装载腿（:2880 return 先于 :2905 bootstrap）＝互斥窗内 fail-soft 归因行不出＝「回退臂 bat 端到端出 fail-soft 行」只在锁可得时成立＝形状事实如实登记（不影响 G-P3 判据达成＝归因行已由 .venv 谱系直调直证）。
- bat :13 双臂同行 `if not defined PY if exist …` 形制紧凑可读性可，YAGNI 级不预改。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件；收口（登记件＋DECISIONS＋MANIFEST＋推态＋commit 带本件）归主理笔＝本件不 commit＝候收口笔带（沿先例）。
- 本席全程只读＋无害夹具：零改码零 add 零 commit；本席夹具面 `.scratch/OPS-1215-BATPY-1-qa/`（gp1/gp2/gp3 三读数件＋make_fixture.py＋probe-fallback-copy.bat）＝**批毕即删已执行**（判词落件后即清＝回执 §④「候验收闭窗后删」仅指工程席自有夹具面）。
- 现场红线遵守＝8080/看护/三腿/8787 零杀零重启；config.json 零改；bat 本体零改；key 面零触。

（节点4 独立验收判词·完）

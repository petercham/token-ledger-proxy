# QA 节点4 独立验收判词 · OPS-1215-BATPY-1（重做窗·start-proxy.bat 解释器缺省钉真主·维护票）

- 验收席＝QA 分票席位（qa-rework 新实例·fresh 视角·不采信工程席自读数）·当轮现跑·2026-12-15
- 换窗白纸＝本窗＝D-20261215-SEATVOID（DECISIONS.md :931-936 现读）处置序列③重验；旧窗判词件 `.collab/audits/节点4独立验收-OPS-1215-BATPY-1.md`（qa-batpy·untracked）随 SEATVOID 连带失效＝标注不删 append-only＝本件＝重做窗唯一有效判词输入
- 被验施工笔＝`6cae21f3e4b54073ab400b3d3be7dbdbc4e79aac`（换窗重做笔·标题含票号＋SEATVOID 白纸）
- 票面真源＝`.collab/tickets/OPS-1215-BATPY-1-bat-interpreter.md`（正文＋rev-2①② 全读·states state=1 维护票 ledger_hash 85cbbf3c 白纸在册）
- 租约对钉＝leases.jsonl 现跑 grep 直证：笔一 line 35 ts 2026-12-15T00:47:47Z·hash `7ec630aef8d1ba07…0d61a5`·countersign `architect:4390dd1254d6b723`·path_globs=["start-proxy.bat"]；笔二 line 34 ts 00:47:39Z·hash `56032e5ddfa7c0bb…b960b9`·countersign `architect:30d7ef56fb19b47e`·path_globs=[".collab/returns/engineer/"]＝与回执 v2 §头两笔逐字段恒等✓（换窗未续新租约＝原笔射程仍覆盖＝单文件写面白纸在册）
- 施工回执件＝`.collab/returns/engineer/OPS-1215-BATPY1-施工回执-v2.md`（只读消费·本件读数为真源）
- 纪律自报＝全程只读＋无害夹具（短命 bat 臂现跑×3＋`.venv` 谱系隔离夹具直调一次·锁 43998/listen 8098＝在岗面零触·12s timeout 自灭）；零改码零 add 零 commit 不 push；8080（pid 44352）/看护（54780/52948）/三腿/8787 零杀零重启；config.json 只读取证零改；key 面零触
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报

## 总结论

**红 0 · 黄 0 · 绿 4（V-7…V-9）＋口径差 1 格定性在册（V-10＝勘误级非缺陷级）· 备注 3 · 总判＝通过（收口门绿）**

## 验收臂逐枚读数（全当轮现跑·不复用工程席读数）

### V-7 字节面＝绿
- 工作树 `start-proxy.bat` sha256 现算（certutil）＝`ed11a51346ef75214026dfe621505114a09d5f847263827fc3c6971cfbc4fb40`＝派工面值恒等✓
- 编码保真现跑＝1271 字节·CRLF 22·裸 LF 0＝全 CRLF✓；`gbk` 解码全文件无异常（1219 字符）＝GBK 无损✓；`utf-8` 解码抛 UnicodeDecodeError（byte 0xb7 @52）＝非 UTF-8 直证＝零 UTF-8 重编码守约✓
- 写域对账随登＝`git show --numstat 6cae21f`＝恰一枚 `start-proxy.bat` 8/2＝租约笔一射程逐字✓；`git diff HEAD -- start-proxy.bat` 空＝工作树与 commit 同态✓

### V-8 定形四段现读＝绿（GBK 解码逐行现读）
- :12 `set "PY=%TOKEN_LEDGER_PYTHON%"`＝env 覆写居首①✓
- :13 `if not defined PY if exist "C:\ProgramData\anaconda3\python.exe" set …`＝anaconda 面值臂②；其例外白纸＝:11 注释行一枚在册（「宿主面值例外白纸…先例 watchdog-console.bat 面值文案」）✓
- :14-15 `%~dp0.venv\Scripts\python.exe` → `python`＝回退臂③两枚保留✓
- :16 `echo [start-proxy] interpreter=%PY%`＝自报行④居 :19 启动行前＝四臂汇聚单点✓
- fail-soft 语义零改＝commit 写集单枚 bat＝`gateway/plugin_bootstrap.py` 零触（V-7 名册直证）✓

### V-9 四格复跑＝绿（四格全本席当轮现跑）
- **G-P1 缺省臂**＝现跑 `env -u TOKEN_LEDGER_PYTHON cmd //c start-proxy.bat --no-pause` → `[start-proxy] interpreter=C:\ProgramData\anaconda3\python.exe`✓＋撞锁一行归因 `[proxy] another proxy already runs, nothing to do`（在岗互斥＝不强拆在岗＝归因即闭格·码面对位 :2878-2882 lock.bind 先于装载腿）✓；**8080 主 PID Win32_Process 现读佐证**＝pid 44352·cmd 面值＝`C:\ProgramData\anaconda3\python.exe gateway\collector_proxy.py --config …config.json`＝anaconda 直证✓（父＝54780 ledger_watchdog.py 同载体）
- **G-P2 覆写臂**＝现跑设 `TOKEN_LEDGER_PYTHON=C:\ProgramData\anaconda3\python.exe` → 自报行随覆写值如实出（`interpreter=C:/ProgramData/anaconda3/python.exe`）＝可覆面在岗✓（另注：本会话 shell 预置该 env＝WorkBuddy 注入面＝工程席回执归因同款＝本席清 env 复跑成立）
- **G-P3 回退臂等价夹具**＝本席自有夹具落 `.scratch/OPS-1215-BATPY-1-qa2/`（bat 副本＝anaconda3→anacondaZZ 面值臂不可达替换×2 处＋`%~dp0.venv` 绝对化指仓根真 .venv＝等价性＝原 bat 仓根运行时 :14 臂同一载体）→ 现跑自报行 `interpreter=C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe`✓；降级臂白纸＝`.venv` python 隔离夹具直调（config 副本锁 43998/listen 8098/out_dir 落夹具目录/key_snapshot_url 关闸＝在岗 8080/43177/看护锁零触）stdout 归因行在场＝`[plugin-bootstrap] plugin runtime load failed (ModuleNotFoundError: No module named 'aiohttp') -> zero handler gate, kernel default path (fail-soft, never raises)`✓＝fail-soft 语义零改端到端直证（`.venv` 3.11.5 无 aiohttp 现跑 import 直证）
- **G-P4 回归**＝anaconda 解释器现跑 `tests/selftest_watchdog.py`＝**63 passed, 0 failed**✓
- 夹具面批毕即删＝见席位申报✓

### V-10 口径差复核＝勘误级（非缺陷级）·定性入案
- 票面 G-P3 字面＝「看护 relaunch 走同脚本（脚本头注白纸＝manual==watchdog）」；bat 头注 :5-6 字面＝「The watchdog relaunches the proxy through THIS script too」；watchdog `read_proxy_launch` docstring :556-558 字面＝「relaunch … through a script (start-proxy.bat)」
- **现码/现 config 面值直证不符**＝`config.json` `proxy_launch` 现读（只读）＝`{"cmd": ["C:\\ProgramData\\anaconda3\\python.exe", "gateway\\collector_proxy.py", "--config", …], "cwd": …}`＝**python 直启非 bat 载体**；watchdog 消费腿 :844 `via_script = read_proxy_launch(args.config)` → cmd 原样 Popen＝relaunch 不经 bat；**活体父链佐证**＝44352（工程席滚码窗 10:15:06 taskkill 后看护 10:15:08 重拉之产物）cmd＝anaconda python 直启＝看护 relaunch 链现势不经 bat 白纸直证
- **实质判定成立**＝看护链 interpreter（proxy_launch cmd[0]＝anaconda 面值）与 bat 缺省臂②（anaconda 面值）**同面值同谱系＝两路同指**＝G-P3 验收意图（看护与手动解释器一致·防 .venv 哑门落回）达成＝零行为差零功能影响
- **定性＝勘误级**＝「走同脚本」系载体措辞陈旧（头注/docstring/票面 G-P3 三处同源文案）非功能缺陷；票 §四 白纸「不动 config proxy_launch（已在岗真主钉）」＝票自身承认现 config 为在岗真主＝载体与措辞不一致系文案漂移；处置建议＝收口/勘正批随登一行（「manual==watchdog」现势效力＝解释器谱系级同指，载体级现势为 proxy_launch python 直启；如采载体统一＝另薄票滚 config proxy_launch 指 bat＝归架构席裁）＝不判红不入缺陷票

## 备注（入案不阻断）

- **N1 旧窗失效工件仍盘上**＝旧窗判词件＋回执 v1（`OPS-1215-BATPY1-施工回执-v1.md`）untracked 在场＝SEATVOID append-only＝失效标注处置归主理勘正批（序列④）＝本席零触碰。
- **N2 换窗未续租白纸**＝BATPY 两笔租约 ts 00:47（原窗轮）＝重做窗复用射程（单文件 path_globs 仍覆盖 6cae21f 写面）＝GATEACCT 重做窗有续租笔而 BATPY 无＝形制差如实登记＝租约效力判定不触（射程恒等·countersign 在岗）。
- **N3 .venv venv 重定向怪癖随登**＝`.venv\Scripts\python.exe` 系 conda 谱系 venv（pyvenv.cfg home=anaconda3）＝文件不存在时报错行前缀显 anaconda 路径非 .venv 路径＝与本票验收无关（interpreter 选择面与报错面两面分开）＝登记级读数注。

## 席位申报

- 判词归签字席＝本件为节点4 独立验收结论输入件（fresh 窗）；收口归主理笔＝本件落盘不 commit＝候收口笔带（沿先例）。
- 现场红线遵守＝8080/看护/三腿 1101/2001/3001/8787 零杀零重启；config.json 运行件只读零改；key 面零触；本席零写生产码。
- 本席夹具面＝`.scratch/OPS-1215-BATPY-1-qa2/`（bat 副本＋config 副本＋run.log＋data/）＝**批毕即删已执行**（判词落件后即清＝见回执本席尾注）。

（节点4 独立验收判词·重做窗·完）

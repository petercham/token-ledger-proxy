# OPS-1215-BATPY-1 施工回执 v1（完工回传·回流四型＝完成）

- 席位＝工程席（当席唯一活跃实例·一票一新鲜实例）
- 票＝`.collab/tickets/OPS-1215-BATPY-1-bat-interpreter.md`（正文＋rev-2 全读·state=1 维护票）
- 完工笔＝`01b4f672933bc0364985e575bd3b7b875fea2163`（署名 engineer <engineer@local>·标题含票号·不 push）
- 完工 HEAD blob（start-proxy.bat）＝`cee4b1a50d25a37cae6f01d16c571f6e00fc259a`
- 工作树 sha256（GBK 字节面＝certutil 现跑）＝`ed11a51346ef75214026dfe621505114a09d5f847263827fc3c6971cfbc4fb40`
  ＝候选件 `.scratch/OPS-1215-BATPY-1/start-proxy.candidate.bat` sha256 恒等（先核恒等再落＝直落零重编码）

## 租约两笔（leases.jsonl 现读 ts＋hash 白纸行）

- 笔一＝`{"ts":"2026-12-15T00:47:47Z","ticket_id":"OPS-1215-BATPY-1","path_globs":["start-proxy.bat"],"seat_id":"engineer","hash":"7ec630aef8d1ba0757d7a1a73f925e6cd117de62f368ebd5d9ed6feb810d61a5","countersign":"architect:4390dd1254d6b723"}`
- 笔二＝`{"ts":"2026-12-15T00:47:39Z","ticket_id":"OPS-1215-BATPY-1","path_globs":[".collab/returns/engineer/"],"seat_id":"engineer","hash":"56032e5ddfa7c0bb147735db2ee4e0a35c309a908af45683e90495e2fdb960b9","countersign":"architect:30d7ef56fb19b47e"}`

写域闭集＝start-proxy.bat（笔一）＋本回执面 `.collab/returns/engineer/`（笔二）＝零越界（写侧零 deny 记录在册）。

## ① 完成范围（票 §一 四段·一行级刀）

start-proxy.bat 单文件（租约笔一 path_globs 逐字）：解释器缺省序由现面 `.venv→%TOKEN_LEDGER_PYTHON%→python`
滚为四臂——

1. `set "PY=%TOKEN_LEDGER_PYTHON%"`（环境变量钉＝可覆面居首）
2. 缺位 → `C:\ProgramData\anaconda3\python.exe`（宿主真主面值＝3.11.5＋aiohttp 3.8.5 现核直证在场）
3. 再缺位 → `%~dp0.venv\Scripts\python.exe` → `python`（回退臂保留＝他机可迁）
4. 每臂选定后 `echo [start-proxy] interpreter=%PY%` 一行自报（可观测面）

- 宿主面值例外白纸＝注释行一枚入 git tracked bat（先例 watchdog-console.bat 面值文案口径）在册。
- fail-soft 语义零触＝内核装载腿 `gateway/plugin_bootstrap.py` 零改（diff 面零触）；脚本头注 manual==watchdog（:5-6）零改保留。
- GBK 字节级保真落盘：原面 655B／非 ASCII 22B → 新面 1271B／非 ASCII 104B，全 CRLF（16→22 行），
  新面 GBK 往返恒等＝bat GBK 守约沿册（零 UTF-8 重编码）；numstat `8 2`。
- 零触 config.json（运行件不入 git＝主理窗面值在册备核不变）。

## ② 未完范围／阻塞点

无（完成型）。

## ③ 验收自测读数（G-P1..G-P4 逐格）

- **G-P1 缺省臂格**（在岗互斥口径＝派工白纸）：清 `TOKEN_LEDGER_PYTHON` 后跑**真实** start-proxy.bat `--no-pause`
  → stdout 自报行 `[start-proxy] interpreter=C:\ProgramData\anaconda3\python.exe`
  → 内核启动腿撞锁一行归因 `[proxy] another proxy already runs, nothing to do`（bat exit=0＝8080/锁 43177 在岗互斥＝不强拆现场）
  → **Win32_Process 现读佐证**：8080 监听主 PID=36108 的 ExecutablePath=`C:\ProgramData\anaconda3\python.exe`、
  CommandLine=`"C:\ProgramData\anaconda3\python.exe" gateway\collector_proxy.py --config ...\config.json`＝anaconda python 在岗；
  → **插件装载腿非 fail-soft（门注册行在场）活体正证**＝在岗 anaconda 内核 requests 册 `kind:"gate"` 行在场
  （`{"plugin_id":"comfy-split-facade","gate_kind":"handler","status":200,"route":"/history/..."}` 连续多枚 seq 6417+）＝门表 handler 门注册实锤＝缺省臂谱系（anaconda＋aiohttp 3.8.5）装载腿零 fail-soft。
  该格＝「interpreter= 指 anaconda＋Win32_Process 现读 anaconda＋门注册 kind:gate 活体正证」三读数闭格（锁拒归因白纸入现场节）。
- **G-P2 覆写臂格**：设 `TOKEN_LEDGER_PYTHON=C:\ProgramData\anaconda3\python.exe` 跑真实 bat
  → 自报行 `[start-proxy] interpreter=C:/ProgramData/anaconda3/python.exe`（指该 env 值＝可覆面在岗）✓；
  dry 夹具 run-gp2 同读数交叉。
- **G-P3 看护链格＋回退臂格**：
  - 看护链＝脚本头注 manual==watchdog 白纸（:5-6）在册；看护 relaunch 腿 `read_proxy_launch` 现读 config
    `proxy_launch.cmd=['C:\ProgramData\anaconda3\python.exe', ...]`＝anaconda 面值＝与 bat 缺省臂自报同指 anaconda
    ＝**两路同指 anaconda 收法**（主理批准口径）＝同谱系判据达成。
    现势 config 已 anaconda 直启 collector_proxy.py（pre-launchpath-fix 后看护不走 bat＝bat 追正实际兑出面＝人肉起法追正＝见 ④ 兑出面移位白纸）。
  - 回退臂（删 env＋模拟 anaconda 缺位等价夹具 probe-fallback2，`C:\no-such-dir\anaconda3\python.exe`）
    → 自报行落 `.venv`＝`[start-proxy] interpreter=C:\Work\Projects\token-ledger-proxy\.venv\Scripts\python.exe`✓
    ＋**fail-soft 一行归因在场**（.venv 缺 aiohttp 谱系装载腿直证）＝
    `[plugin-bootstrap] plugin runtime load failed (ModuleNotFoundError: No module named 'aiohttp') -> zero handler gate, kernel default path (fail-soft, never raises)`
    ＋ `door_roster` 空册 `{}`＝降级臂白纸不破✓；.venv 解释器现读＝3.11.5＋缺 aiohttp（ModuleNotFoundError 直证）在册。
- **G-P4 回归**：`tests/selftest_watchdog.py` anaconda 解释器现跑＝**63 passed，0 failed**（改后复跑＝绿）。

## ④ 边界申报

- 写域＝租约两笔 path_globs（bat 单文件＋本回执面）＝越界零申报（写侧零 deny）。
- **兑出面移位白纸**：现势 config `proxy_launch` 已 anaconda 直启 collector_proxy.py（pre-launchpath-fix 后看护腿不走 bat）
  ＝本刀 bat 追正实际兑出面＝**人肉起法追正**（缺省落回 .venv→零注册门哑＝挂账 IN-1 兑现对象）；票 §三 G-P3「看护 relaunch 走同脚本」
  措辞与现码看护腿（直启）差呈 QA＝脚本头注白纸 vs config 面值实际载体两路同指 anaconda＝主理批准收法白纸在册。
- **在岗互斥竞态事实**（现场节·环境形状非刀错）：8080 网关＋看护＋三腿 ComfyUI＋8787 全程在岗＝G-P1 跑真实 bat 撞锁拒起一行归因
  （锁先到先得）＝不强拆现场（派工纪律白纸）＝该格按「锁拒归因＋Win32_Process 现读佐证」闭格；零杀在岗服务（全程只读核查 netstat/Get-CimInstance/GET /capabilities）。
- **工具层反斜杠改写环境事实**在册（前窗夹具两次咬中＝字节安全构造复验在册＝本窗夹具沿该口径）。
- `.scratch/OPS-1215-BATPY-1/` 夹具面＝留证件（候选件＋probe/run-gp*＋run-gp2-live＋commitmsg）＝候验收闭窗后删
  （沿 GATEACCT 先例＝本票自有 .scratch 留证件随验收闭窗可删；本窗自有即产 throwaway 件已清）。
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报。
- 不 push（主理冻结沿册）。

## ⑤ 迁移登记如实呈（脚本现跑·零裁量面）

- `state-transition.py --ticket OPS-1215-BATPY-1 --from 4 --to 5 --kind signoff --sign 工程师交付签 --return-type 完成`
  现跑＝**REJECT rc=2「当前态=1 与请求离开态=4 不符」**（呈报事件 ledger.jsonl seq=103 hash 链在场）。
- `state-transition.py --ticket OPS-1215-BATPY-1 --from 1 --to 2 --kind signoff --sign 工程师交付签`
  现跑＝**REJECT rc=2「签字集合缺席：[产品交付签, 架构PRD接收签, QA可验收性签]」**（呈报事件 ledger.jsonl seq=104 hash 链在场）。
- 原因白纸＝states.json 现读该票 state=1（ticket_established seq=99 hash `85cbbf3c7cdbccaf…`）＝节点 2/3/4 签字链
  （产品/架构/QA 签）未在册＝本席无他席签字权不得伪造签字链推态（零裁量＝呈拍归主理）。
  沿 CTKEYS 判例（seq 95/96 同形两拒在册、其现势仍 state=1）＝执行席义务面＝**本回执＝完成型回流件落盘**（四型闭集＝完成）
  ＋迁移登记候主理按签链补齐后续跑；本席不连发照旧（R-2 语义＝同形单次呈已留痕＝两形各一拒即停）。

（完工回传·完成型·完）

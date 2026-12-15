# OPS-1215-BATPY-1 — start-proxy.bat 解释器缺省钉真主（挂账 IN-1 兑现·独立薄刀）

- 席位＝架构席（开票）· 2026-12-15 · 状态＝**draft 候票前复核**
- 裁面真源＝`.collab/architect/裁面-Y1Y2BAT-20261215.md` 案三段（独立薄刀定形）
- 挂账＝B-UNIGW-8188-HANDLER-20261215 §四 IN-1 白纸"bat 解释器追正＝另票"＝本票兑现；
  环境直证＝`.collab/returns/engineer/ENV-MEMO-S2-解释器谱系-aiohttp-在场性-20261215.md`
  （`.venv` 缺 aiohttp＝人肉起法落回 .venv＝插件装载 fail-soft 零注册＝门哑）。

## 一、定形（一行级刀）

现面（`start-proxy.bat` :8-10）＝缺省 `.venv` → `%TOKEN_LEDGER_PYTHON%` → `python`。
滚为：

1. `PY=%TOKEN_LEDGER_PYTHON%`（环境变量钉＝可覆面居首）；
2. 缺位→ `C:\ProgramData\anaconda3\python.exe`（宿主真主面值＝3.11.5＋aiohttp
   3.8.5＝config `proxy_launch` 同谱系追正；面值入 git tracked bat＝宿主面值
   例外白纸一行注释＝先例 watchdog-console.bat 面值文案）；
3. 再缺位→ `%~dp0.venv\Scripts\python.exe` → `python`（回退臂保留＝他机可迁）；
4. 每臂选定后 `echo [start-proxy] interpreter=%PY%` 一行自报（可观测面）。

fail-soft 语义零改＝插件路 aiohttp 缺位仍装载腿 fail-soft 一行归因（白纸免责不变）。

## 二、写域

- 写面＝`start-proxy.bat`（仓根我方写面＝本仓 git tracked）。零触 config.json
  （运行件不入 git＝主理窗面值在册备核不变）。

## 三、验收格

- **G-P1 缺省臂格**：清 `TOKEN_LEDGER_PYTHON` 环境后跑 `start-proxy.bat --no-pause`
  → stdout `interpreter=` 行指 anaconda → `netstat` 8080 监听主 PID 的
  Win32_Process 现读＝anaconda python → 内核 stdout 插件装载腿**非** fail-soft
  （门注册一行在场或门表在册）。
- **G-P2 覆写臂格**：设 `TOKEN_LEDGER_PYTHON=<anaconda 路径>` → interpreter 行
  指该值（可覆面在岗）。
- **G-P3 看护链格**：看护 relaunch 走同脚本（脚本头注白纸＝manual==watchdog）＝
  与 G-P1 同读数；回退臂（删 env＋模拟 anaconda 路径缺位的等价夹具＝改测
  `.venv` 臂可达性）＝interpreter 行落 `.venv`＋插件 fail-soft 一行归因在场＝
  降级臂白纸不破。
- **G-P4 回归**：`tests/selftest_watchdog.py` 绿（看护链邻面点名）。

## 四、不做清单

- 不动 `.venv` 本体装机（requirements 头注装机纪律沿册）；不动 `start.bat`/
  `start.sh`（他面候需另票）；不动 config `proxy_launch`（已在岗真主钉）。

## rev-2（append·票前复核转正＋租约签注面值笔·架构席·2026-12-15·正文不回改）

### ① 票前复核读数（架构席现码再核）
- `start-proxy.bat` 现读 :8-10＝缺省 `.venv`→`%TOKEN_LEDGER_PYTHON%`→`python`
  三臂形制对位✓；脚本头注 manual==watchdog 白纸 :5-6✓（G-P3 看护链格依据在位）。
- 环境面值再核：`C:\ProgramData\anaconda3\python.exe` 现读＝3.11.5＋aiohttp
  3.8.5✓（与票 §一② 面值一致）。
- 验收格 G-P1…G-P4 全格可执行✓。
- 转正＝drafts→tickets 搬桶已落＋states.json 经 state-transition.py 建立
  state=1（ticket_type＝维护票·ledger_hash 85cbbf3c7cdbccaf）。

### ② 租约签注面值（countersign＝架构席唯一生产权履行·台账落笔归主理 lease-issuer）
- 签注族体＝`architect:ccea56bdca5b7d01`（sha256 票号[:16]）；含顺位后缀现算
  笔一＝`architect:4390dd1254d6b723`（+"-1"）／笔二＝`architect:30d7ef56fb19b47e`
  （+"-2"）＝沿 OPS-1214-NEEDLE §五 呈报对钉形制。
- 笔一 path_globs＝`start-proxy.bat`（载荷闭集单枚）；
  笔二 path_globs＝`.collab/returns/engineer/`（回执落盘面＝沿 MMDINT 笔二形制
  在册先例＝回执不落件即违纪 §7）。
- **签发前置＝seat-permissions engineer 行注入（host 写域动作＝本席只出裁面）**：
  lease-issuer 探针直证＝`.collab/config/seat-permissions.json` engineer 行
  write_globs 现缺 `start-proxy.bat` 枚（该面只有 `start-daily-report.bat`），
  笔一请求路径 REJECT「越出席位 engineer 写域行」＝**须先走 OPS-1211-KEYSYM
  host-ruled-into-lease 先例形制**＝主理向 engineer 行 write_globs 注入
  `start-proxy.bat` 一枚（该件本在 docs/STRUCTURE.md §二 delivery_paths 白名单
  十一件在册＝注入＝机检对账同源填充＝非扩权＝deny_globs_note 同源填充条款在册）；
  注入笔落地前笔一不可签发＝如实登记不绕行。
- 笔一零豁免需求＝`start-proxy.bat` 与全部在飞租约目零交集（探针直证唯一
  REJECT 目＝写域非交集）。
- 笔二 overlap 豁免白纸面值（`--allow-overlap` 理由串）＝
  「`.collab/returns/engineer/` 交集对象＝TK-UNIGW-MMDINT-20261214-1 笔二
  ＝其工序④/P4B 完工验收闭窗（节点4 验收闭沿册）＝该租约笔属已闭窗残留
  非在途写者＋同席并存臂对象 OPS-1206-MONFE＝states.json 现读完结无收口座
  ＝僵尸笔照列分母沿裁决册 D-65 收口两源口径＋OPS-1214-NEEDLE／MMDINT 笔二
  overlap_waiver 先例形制沿册＝两施工窗机械不同时开」。
- `.scratch/OPS-1215-BATPY-1/` 夹具面**不入租约**（裁面）＝`.scratch/**` 越出
  engineer 写域行（lease-issuer 探针 REJECT 直证在册）＝夹具落位沿 write-guard
  验证运行重定向纪律（仓根 `.scratch/<票号>/` 批毕即删）；现态钩子未装载＝
  夹具面写零拦；日后钩子装载态如咬阻＝走同票续租补签＝不预扩＝此残留面归
  ③ 流程票载荷（见裁面件）。
- 转正轮 ANCHOR＝21d2c9c；票面 blob 登记轮现读 203390d730ac6b2a。

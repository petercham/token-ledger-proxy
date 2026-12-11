# OPS-1212-CONTITLE 完工回流件（完成型 · 回流四型之「完成」）

- 席位：工程师席（一票一新鲜实例·直修单通道）
- 单号：OPS-1212-CONTITLE（租约 hash 9c41c951…·写权闭集＝gateway/ledger_watchdog.py／tests/**／CHANGELOG.md／MANIFEST.md）
- 直修单真源＝`.collab/drafts/DF-20261211-CONTITLE.md`（sha256 af59b970…现读全文后动工）·ANCHOR＝`3f67ee1`·完工 HEAD 未动（**禁 git 写·未 commit**·diff stat 见 §一）
- 完工类型＝**完成**（S-1 唯一改点建成·V 系逐条自跑读数见 §二；唯 CHANGELOG/MANIFEST 登记笔＝读面被用户拒享拦截挂起呈报＝见 §四遗留-1，代码/测试/验收面全绿）

---

## 一、改动面清单（git diff --stat 3f67ee1）

```
gateway/ledger_watchdog.py     +5 −1   S-1 改点＋via_script 初始化（见下）
tests/selftest_watchdog.py   +153      V-2 回退安全锁 6 rec＋V-3 真机实拉起机锁 3 rec（nt 分支；POSIX skip 申明行）＋夹具自清
CHANGELOG.md                    0      零触＝主理裁决③代记（§四-1 登记文案请求·改派归因在册）
MANIFEST.md                     0      同上
```

diff stat 原文＝`git diff --stat 3f67ee1`：`gateway/ledger_watchdog.py | 6 +-`／`tests/selftest_watchdog.py | 153 +++...`＝**158 insertions, 1 deletion**。

**S-1 改点落地形制**（launch_ledger :694 面）：

```python
-        "cwd": HERE,
+        # via_script["cwd"] or HERE (same shape as launch_guarded): hardcoding
+        # HERE resolved a relative bat in the proxy_launch key against gateway/
+        # -> cmd rc=1 -> relaunch death loop.
+        "cwd": via_script["cwd"] if via_script else HERE,
```

加 `via_script = None` 一行（函数头·`--launch-cmd` 分支下 via_script 未定义＝不加则 selftest 集成腿 NameError＝改点成立的最小必需初始化）。**如实登记**：语义改动＝2 行＋注释 3 行＝对直修单「≤5 行」预估在界内（不含注释＝2 行）；无其他改面。std 重定向形制零改；cmd 选取逻辑零改；bat 本体零改；缺省直起路由字节对等（V-2 锁在场）。

**未 commit 申明**：本席禁 git 写操作，全部改动留工作区待主理 commit。

## 二、V 系验收锁逐条读数（全机械可判·母本仓根跑·对 3f67ee1·全程零 git 写）

| 锁 | 命令原文（要点） | 读数 | 判定 |
|---|---|---|---|
| V-1 闭集核验 | `git diff --name-only 3f67ee1 \| grep -vE '^(gateway/ledger_watchdog\.py\|tests/selftest_watchdog\.py\|CHANGELOG\.md\|MANIFEST\.md)$' \| wc -l` | **0**（改动面＝py 两枚全在租约闭集；登记面 CHANGELOG／MANIFEST＝**零触＝主理代记**·裁决③改派归因见 §四-1） | 绿 |
| V-2 回退安全锁 | selftest 新 rec：无键→`direct cmd/cwd identical to pre-rev17c`（cmd＝[sys.executable, gateway/collector_proxy.py, --config, cfg]＋cwd＝HERE 逐项断言）；坏值三态（非 dict／cmd 非 list／空 cmd／空串 token）→read_proxy_launch **None**；坏键→launch_ledger 仍走直起路由对等 | 6 rec 全 **PASS** | 绿 |
| V-3 真机实拉起机锁（本单核心） | selftest nt 分支集成用例：throwaway config（listen 19120／lock 43980／落 `.scratch/OPS-1212-CONTITLE/selftest/`）配 `proxy_launch={"cmd":["cmd.exe","/c","rel-start.bat"],"cwd":"<bat_dir>"}`＝**相对路径 bat＝生产形制**；bat 本体 GBK＋CRLF＋规范 title 行；看门狗 `--cycles 2` 实跑 | `watchdog real-launched ledger via relative bat (port up)` **PASS**（端口 19120 起监听＝经真 bat 实拉起实据）；`console title verbatim = spec format` **PASS**＝GetConsoleTitleW 回读读数 `[19120] OPS-1212 bat repro (关掉=停服务)` 逐字等值；`bat-route relaunch logged` **PASS**；夹具＋进程自清＋端口/锁释放复核 free | 绿 |
| V-4 生产在岗 | 不归本席（换窗后主理工序·DEC-HOST-20261210-PRODSEATS-NOAUTO）；本席零触生产树/在岗 8080/8787 | — | 移交主理 |
| V-5 回归 | watchdog 套 `python tests/selftest_watchdog.py`＝**44 passed, 0 failed**·退出码 0（基线 35＋新 9＝只增）；proxy 主套两跑＝**93/93 PASS**／**93/93 PASS**·退出码均 0（gate 心跳计时枚本窗零红＝两跑互验）；四邻对快照零增长：monitor **78/80**（红集＝{gate_at×2} 同基线）／gateway_status **15/18**（红集＝{GS-2,GS-4,GS-5} 同基线）／registry **6/6**／daily_report **15/15** | 全达标（≥36／93 不恶化／邻套零新增红） | 绿 |
| V-6 编码锁 | python 断言：ledger_watchdog.py＝noBOM＋CRLF 1024／LFonly 0；selftest_watchdog.py＝noBOM＋CRLF 502／LFonly 0；CHANGELOG.md 未触碰（BOM＋CRLF 既有态保持·LFonly 0） | 退出码 0 | 绿 |
| V-7 版本锁 | `grep -c 'GATEWAY_VERSION = "rev17u"' gateway/collector_proxy.py` | **1**（零 bump＝rev17u 不动·collector_proxy 字节零变） | 绿 |

最终 watchdog 全量日志＝`.scratch/OPS-1212-CONTITLE/final_watchdog.log`（44/44）。

## 三、与架构席取证对合

- 根因吻合：改点即 R-a 钉点（:694 cwd 硬编码 HERE 从不消费 via_script["cwd"]）；改形制＝launch_guarded `svc["cwd"] or HERE` 同形制先例（直修单 §三 S-1 逐字）。
- `via_script["cwd"] if via_script else HERE` 与 `via_script["cwd"] or HERE` 判定等价（read_proxy_launch 在场时 cwd 键可为空串＝空串落 HERE＝or 语义；本写法避免三元外一层，行为对等·V-2/V-3 双锁覆盖）。
- std 重定向／CREATE_NEW_CONSOLE 形制零触＝架构席 §二「已在岗合规」申明照守。
- V-3 机锁＝直修单 §四-3 要求形制全覆盖（throwaway 端口＋独立锁落 .scratch＋相对 bat＋端口起监听断言＋GetConsoleTitleW 回读逐字断言＋POSIX skip 行）。

## 四、遗留项 / 停手点（如实呈报）

1. **CHANGELOG.md／MANIFEST.md 登记笔＝主理裁决③代记（停手点已裁闭）**：开工即呈四字段求助包（本席 inbox 投递在册）→主理裁案③＝登记笔转主理时代记，本席写权面收窄＝两文件从本席 diff 面剔除（V-1 改钉＝diff 面 py 两枚·登记面零触）。本席附**登记文案请求**（要点齐·执笔归主理）：
   - **行为面变化要点（CHANGELOG 条目·主理格式锚点随动）**：slug 建议 `watchdog-proxy-launch-cwd`；标题＝`看门狗 proxy_launch bat 拉起腿 cwd 消费修复`；要点＝①`launch_ledger` popen cwd 由硬编码 HERE 改 `via_script["cwd"] or HERE` 形制（launch_guarded 同形制先例）＝bat 路由自 rev17c 纸面转真跑（休眠能力激活）；②缺省直起路由（键缺失/坏值三态）字节对等零变＝回退安全面机械锁随钉；③GATEWAY_VERSION 零 bump（rev17u 不动＝collector_proxy 字节零变·变化面＝看门狗行为面）；④selftest_watchdog 35→44（回退安全锁 6 rec＋nt 真机 bat 实拉起机锁 3 rec＝相对路径 bat 生产形制＋GetConsoleTitleW 标题回读逐字断言·POSIX skip 行）＝五套对开工快照零增长口径随 2.49 先例。
   - **MANIFEST 节要点**＝`### 2.50 OPS-1212-CONTITLE：看门狗 bat 拉起腿 cwd 消费`（2026-12-11·直修·不出票（DF-20261211-CONTITLE）·看门狗行为面·GATEWAY_VERSION 零 bump·五套对开工快照零增长）沿 2.47/2.48/2.49 先例格式；正文四要点同上。
2. **`.collab/drafts/DF-20261211-CONTITLE.md`（?? 未跟踪态）**＝架构席草稿件·开工前既存·非本席产出·未触碰不入本单写域（沿 KEYPULL 先例口径登记）。
3. **架构席夹具 `.scratch/DF-20261211-CONTITLE/` 未清**（派发词＝别动·验收后主理处置）；本席夹具 `.scratch/OPS-1212-CONTITLE/selftest/` 用例内自清＋施工块文件已删，仅留取证日志 `final_watchdog.log`。
4. **在岗零触申明**：全程 throwaway 端口 19120／独立锁 43980；完工后端口/锁 free 复核实测在册；生产 config、D:\Strata-toolkit 树、8080/8787 零触。

## 五、纪律回执

- 一票一新鲜实例·票间串行：本席仅本单一实例。
- 回流四型：本件＝完成型（四型之一·非口头回流）。
- 不改票体四字段：直修单只读现读·目标/规格/验收/边界零改。
- 写必经租约：改动两文件＋回流件＋.scratch 落位全在授权面；越界零发生。
- 跨席经主理：未与产品/架构/QA 直连（架构席夹具只读不动）。
- 产出必落件：改动留工作区 diff＋本回流件＋final_watchdog.log；未 commit（commit 归主理）。
- 禁检索自救：只见本单＋上游注入内容·零自行检索。
- 授权外阻塞即发四字段求助包＝CHANGELOG/MANIFEST 读拒已按 W3-8 即发（§四-1）；W3-9 同类失败连三即停手呈报（未试第四次）。
- 临时工作物落 `.scratch/OPS-1212-CONTITLE/`＝在岗·收尾自清已执行。

# DF-20261211-CONTITLE — 看门狗 proxy_launch bat 拉起腿纸面功能修复 · 直修单（不出票·不上签字链）

> 出品席位＝架构席（顾长远）·2026-12-11 · 开端 ANCHOR＝`3f67ee1`（当轮 `git rev-parse --short HEAD` 实跑）
> 依据＝主理勘正投递（决策者 16:16 戳破在册·主理 16:19 实投即败取证＋16:24 回退恢复在册）；规范真源＝`.collab/decisions/DECISIONS.md` DEC-HOST-20261208-CONSOLE-TITLE（:106 原话逐字在册＝只指不搬）。
> 形制真源＝skills/sop/references/cross-instance-protocol.md R6（只指不搬）；直修先例件＝`.collab/drafts/DF-INTK-20261210-LEDGERSPLIT.md`（同席同型）。

## 开端读数（起草席当轮实跑）

- ANCHOR＝`3f67ee1`；`git status --porcelain`＝**0**（KEYPULL 族已全部落链）；
- `wc -l gateway/ledger_watchdog.py`＝**1020**；`wc -l tests/selftest_watchdog.py`＝**349**；
- watchdog 套当轮实跑 `python tests/selftest_watchdog.py`＝**35 passed, 0 failed**（退出码 0；日志 `.scratch/DF-20261211-CONTITLE/wd_selftest.log`）；
- proxy 主套当轮实跑两遍：run1＝**92/93**（红＝`gate:3rd stream survives full queue with heartbeats`，first_ping=0.82s 越 0.8s 钉＝计时抖动型）；run2＝**93/93 PASS**（退出码 0）＝抖动判定如实登记（非本单相关·基线取 93）；
- `GATEWAY_VERSION = "rev17u"`（collector_proxy.py :104 现读）；
- 编码现读：ledger_watchdog.py／selftest_watchdog.py＝均 **noBOM＋全 CRLF**（BOM False，CRLF 1020/349，LF-only 0）；`start-proxy.bat`＝CRLF 16／LF-only 0，title 行 GBK 解码在场（`title [8080] Token Ledger 反代网关（关掉=断服务）`）＝bat 本体合规实证。

## 一、通道判定登记（直修双轨档三条件逐条核·架构席判·主理不代判）

**范畴先判闸**（R6.1a）：无在飞施工票范畴挂账问题＝本笔入「需求进入通道」侧直修分流判定。

1. **成文判据＝PASS**：DEC-HOST-20261208-CONSOLE-TITLE 在册（规范格式逐字：`title [端口] 中文名（关掉=<后果说明>）`，看门狗类无端口用 `[看门狗]`）＋决策者本轮 16:16 戳破（在岗重启后窗口不带规范标题）＝缺陷戳破＋成文判据两条件在场。
2. **真根因已由取证钉死＝PASS**（本席当轮现跑复核＝独立复现＋隔离探针，见 §二；**主理主嫌疑面经探针排除**，败因改钉＝见 §二 R-a）。
3. **零契约变更＝PASS**：看门狗无对外 HTTP 契约面；`proxy_launch` 为**既有可选键语义零变**（rev17c 落地即在册，修的是它能不能真跑）；缺省直起路由字节对等＝不可动项（决策者钉＋本单沿守）。

**结论＝直修档适用成立**：不出票、不上六节点签字链；工程师席直修（租约经 lease-issuer 以 DF-20261211-CONTITLE 号签发）＋取证验收（§四 V-4 真机实拉起锁必交）。
**分档口径申明**＝行为扩张面必答（SWB-BG-12 三触发词）命中**「休眠能力激活」**一枚＝bat 路由自 rev17c 起纸面（从未真跑），修后装载运行＝审制面按**标准档**走（机检全套＋单席 QA 全量独立），直修通道与档位审制各判各的＝两闸不打架申明。

## 二、根因复核（本席当轮现跑·对主理锚点的确认与改钉）

**复现锚**（`.scratch/DF-20261211-CONTITLE/repro/` 在册：config.json＋fake-bat-start.bat＋wd.log）：throwaway 端口 19180／锁 43988，现势代码＋`proxy_launch={"cmd":["cmd.exe","/c","<bat>"],"cwd":"."}` → 看门狗日志 16:36:39-16:36:44 **每 2s（夹具冷却）relaunch 死循环、端口起不来**＝与生产 16:21:52-16:24:25 每 5s 死循环同形复现 ✓。

**隔离探针三变体**（`.scratch/DF-20261211-CONTITLE/repro/probe_popen.py`→probe_out.log 读数）：

| 变体 | 形制 | 读数 |
|---|---|---|
| V1 | 现势 launch_ledger 原样：popen `cwd=HERE(gateway/)`＋**相对路径 bat** | **rc=1 快退**（cmd 报「系统找不到指定的路径」）＝死循环燃料 |
| V2 | `cwd=HERE`＋**绝对路径 bat**（std 不重定向＋CREATE_NEW_CONSOLE＋stdin=DEVNULL） | **存活 8s 被杀**（监听起＝端口活） |
| V3 | `cwd=ROOT`＋绝对 bat＋stdin 继承 | 存活 |

**R-a 真根因（改钉）**：`read_proxy_launch` 已解析并展开 `cwd` 字段（:427-441，expand_path 按 config 目录），**但 `launch_ledger` 从不消费 `via_script["cwd"]`——popen `cwd` 硬编码 HERE（:694）**。生产键值 `"cmd":["cmd.exe","/c","start-proxy.bat"]` 的相对 bat 路径按 popen cwd＝`gateway/` 解析＝cmd 找不到 bat＝rc=1 快退＝每冷却周期重试＝死循环＋8080 起不来。

**主嫌疑面排除申明**：主理「CREATE_NEW_CONSOLE＋redirected std handles 杀 cmd」约束（watchdog :669-671 注释自证 2026-12-06 verified）**已在岗**——commit `6148f14` 起 launch_ledger Windows 面已采「新控制台＋stdout/stderr 不重定向」形制（现读 :693-704：Windows 分支零 std 重定向，logf 仅 POSIX 分支）；V2/V3 探针实证 `stdin=DEVNULL＋CREATE_NEW_CONSOLE` 组合下 bat 存活拉起监听成功＝该约束不构成现败因。修复**无需**再切 launch_guarded 形制；残余缺陷＝cwd 未消费一枚。

**纸面功能实证**：`grep -n proxy_launch tests/selftest_watchdog.py`＝**零命中**＝该路由自 rev17c 落地起零测试覆盖＝纸面功能判定坐实。

## 三、变更面闭清单（R6.3 属性级·完工回报唯一口径）

**S-1 唯一改点（bat 路由 cwd 消费）**：`launch_ledger` 内，`via_script` 在场时 popen `cwd` 由硬编码 HERE 改 **`via_script["cwd"] or HERE`**（launch_guarded :451 `svc["cwd"] or HERE` 同形制先例）；`cmd` 选取逻辑零改。直起路由（无 via_script）的 cmd 构造与 cwd＝HERE **字节对等零变**＝回退安全面机械锁随钉（V-2）。改动量预估 ≤5 行。

**S-2 零改面申明**：std handles 形制零改（已在岗合规＝§二）；`read_proxy_launch` 解析面零改；bat 文件本体零改（合规实证在开端读数节）；`launch_engine`／`launch_guarded`／鉴权／台账／monitor／reporting 全零触；`config.json.example` 零触（proxy_launch 释义已在册 watchdog 头部文档串 :54；example 扩容属主理候裁面不在本单射程）。生产 config 落键＝主理机况工序不入席租约。

## 四、验收标准（全机械可判·母本仓根跑·基线＝ANCHOR `3f67ee1`·验收全程禁 git 写操作·回执逐条附命令原文与读数）

1. **闭集核验**：`git diff --name-only 3f67ee1 | grep -vE '^(gateway/ledger_watchdog\.py|tests/selftest_watchdog\.py|CHANGELOG\.md|MANIFEST\.md)$' | wc -l` ＝ **0**。
2. **回退安全锁**（selftest_watchdog 内）：config 无 `proxy_launch`（／键坏值＝非 dict／cmd 非 list／空串 token）→ `launch_ledger` 命令构造＝`[sys.executable, <collector>, "--config", …]`＋popen cwd＝HERE——缺省直起路由与 pre-rev17c 行为对等（坏值三态各＝None→直起＝fail-safe 零变）。
3. **真机实拉起机锁（本缺陷根＝纸面验证，验收禁再纸面）**：selftest_watchdog 新增集成用例（`os.name=="nt"` 分支；POSIX＝skip 申明行）＝throwaway 端口＋独立锁落 `.scratch/`：throwaway config `proxy_launch={"cmd":["cmd.exe","/c","<tmp.bat>"],"cwd":"<tmpdir>"}`（tmp bat＝GBK＋CRLF＋规范 title 行＋起假监听）→看门狗 `--cycles` 实跑→**端口起＝port_up True（看门狗经 bat 真拉起实据）**＋**窗口标题实测读数**：tmp bat 内 `GetConsoleTitleW` 回写落盘件→断言＝规范格式字符串逐字等值（本席已验通该回读工序＝`.scratch/DF-20261211-CONTITLE/repro/title-readback.txt` 读数 `[19180] CONTITLE repro (关掉=停服务)` ✓）。
4. **生产在岗验证（验收物·窗口序归主理）**：换窗令后生产 config 落 `proxy_launch` →看门狗重启带新码→**窗口标题肉眼/回读读数**＋**8080 活证**（`port_is_up` 或 health 读数）。生产进程重启序受 DEC-HOST-20261210-PRODSEATS-NOAUTO 约束＝本项＝主理机况工序验收项，V-3 机锁＝其可重复机检等价面。
5. **主套只增不减**：watchdog 套退出码 0 且计数 **≥36**（基线 35 当轮实跑在册）；proxy 主套 **93/93** 不恶化；四邻套（monitor/registry/daily_report/gateway_status）回归零新增红（对基线读数具名）。
6. **编码守卫**：ledger_watchdog.py／selftest_watchdog.py 改后仍 noBOM＋全 CRLF（python 断言退出码 0）；CHANGELOG.md BOM＋CRLF 既有态保持。
7. **版本锁**：`grep -c 'GATEWAY_VERSION = "rev17u"' gateway/collector_proxy.py`＝**1**（零 bump＝见 §五）。

## 五、GATEWAY_VERSION 判定（归本席）

**零 bump（rev17u 不动）**。理由：GATEWAY_VERSION 为 collector_proxy 自报版本（/capabilities 面＝**网关功能变化才 bump**，:104 注释自证）；本单改动面＝看门狗进程行为面，网关代码字节零变；先例＝`6148f14`（同类看门狗 console 修复）零 bump＋CHANGELOG 既有登记行「GATEWAY_VERSION 零 bump（rev17k 不动＝无功能变更）」同口径。如实登记：看门狗行为面变化＝**有**（休眠路由激活），网关版本面＝零。

## 六、租约请求集（报主理经 B2/lease-issuer 以 DF-20261211-CONTITLE 号实例化）

```
path_globs:
  gateway/ledger_watchdog.py
  tests/**
  CHANGELOG.md
  MANIFEST.md
```

deny_globs（重点显列）：`start-proxy.bat`（预判零改＝合规实证在开端读数节）、`gateway/collector_proxy.py`、`gateway/keyauth.py`、`monitor/**`、`reporting/**`、`config.json.example`、`config.json`、`data/**`、`logs/**`、`docs/**`、生产树（`D:\Strata-toolkit\token-ledger-proxy`）、在岗 8080/8787。

验证临时物全部落仓根 `.scratch/DF-20261211-CONTITLE/`（throwaway 端口＋独立锁；本席复现夹具＋探针＋标题回读件已在其内＝验收后可清理）；生产 config／在岗进程零触。

（草稿态：未开票、未签注租约、未施工。租约段待签注实例化后方可开工。）

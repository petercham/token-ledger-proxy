# 完工回传（回流四型＝完成）TK-OPS-QRYLEDGER-20261219-1（查询族路由记账降档·打标过滤案·维护票微档）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-qryledger）·回流时戳＝2026-12-19（本施工笔当轮）
- 票面真源＝`.collab/tickets/TK-OPS-QRYLEDGER-20261219-1-qryledger-tagging.md`（143 行·开工前双口径现算对拍＝`git hash-object` **e44df26a26f6af25079b0f666ba1dd60e8914ff1**／sha256 前8 **d4b02bf3**＝派工令值字面等✓＝票体四字段零改✓）
- 租约对钉＝leases.jsonl `"ts": "2026-12-19T11:58:56Z"`·lease hash `ac4519185e26175de59dc3dee23e2d93cdf9b4c6ec9f1cf2ac26a32d4da2e561`（engineer 臂）·countersign `architect:d4b02bf3`＝实际写域自锁＝票 §租约段点名闭集四枚＋tests 邻格随修（`tests/**` 在册沿宣）
- 起笔现读＝HEAD `95dc380`（票面转正笔）＝ANCHOR `169619b` 链上三码面 blob 现读在册（见 §二改前列）；`git status --porcelain` 起笔＝空＝清洁窗✓
- claim 登记表零引用＝投递前对账槽行不适用＝如实申报（沿 CACHEON／SENTCHECK／P5GATE／SETPATH／SAMEGATE-ON／票面 :14 同口径）
- 零 commit／零 push／零 MANIFEST＝入链归主理（本席落盘面＝五枚工作区改动候主理按签链走账）

## 一、开工双口径对拍＋先验红（改码前）

先验红纪律＝先写新钉册 `tests/selftest_qryledger.py`（F 系照票 §F 系逐格＋J-2 随修格 F-sw＋静态钉 F-6 系）→改码前先跑＝新格红＝先验红在册，旧面格绿＝旧面零衰变。

- 先验红定版跑（anaconda 3.11.5）＝**6/15 PASS·9 枚红**＝红格全列＝F-1／F-2／F-4a／F-4b／F-5b／F-sw／F-6pre／F-6a／F-6b（全部候改码面＝真先验红）；绿格＝F-3a／F-3b／F-3c（点名臂哈希恒等·改前面自然恒等）／F-5a／F-6c／F-6d（旧面自然绿）＝旧面绿✓
- 如实登记夹具两修：首跑 4/15 含两枚夹具口径缺陷（stub 字符串格式化笔误＋F-6c/F-6d 夹具对 blob 归一口径与 `ls-tree` 目录条目口径＝非判据弱化）＝修夹具后定版 6/15＝两跑日志均在夹具件（`qryledger-priorred-anaconda.log` 首跑 2 枚红＋夹具修后定版覆盖＝首跑读数另登于此）
- 读数件＝`.scratch/TK-OPS-QRYLEDGER-20261219-1/qryledger-priorred-anaconda.log`

## 二、点名臂哈希对拍表（改前现算＝对 ANCHOR 169619b `git show` 面；改后现算；函数体 ast 段 sha256 前16）

**点名改码臂三枚（本票合法改码对象）**

| 臂 | 改前（＝ANCHOR 恒等） | 改后 | 判定 |
|---|---|---|---|
| collector_proxy `_gate_account` | `302a1a9bdd6c324d` | `d175eab9cbdf3881` | 点名改码✓ |
| collector_proxy `_qry_roster_hit` | —（新腿） | `760d4a90009765d0` | 新增在册✓ |
| switch_proxy `ledger_recent` | `421e7d054092633b` | `bfa6040650e20f7c` | J-2 随修-2✓ |
| daily_report `build_report` | `0d935f8a3a2b5845` | `4ef440433ac3a13a` | 随修-1✓ |

**未点名臂恒等钉（F-3c 绿行＝改后 worktree vs ANCHOR 现算恒等）**

| 臂 | 哈希（改前＝改后恒等） |
|---|---|
| `_gate_dispatch` | `3b12baf1f58bdb7f` |
| `_gate_relay` | `0bca1ec0c74d2b07` |
| `_ledger_page`（WebUI `/ledger-recent` 审计面保持全量＝票 §裁定段③ 零随修直证） | `087dc3e63b576f4c` |
| `do_GET` / `do_POST` | `48f4b19c3a641a00` / `2a9381786e450d67` |
| `Recorder`（requests 册唯一写出口零动） | `c16fdb33b0c6b34e` |
| `client_ip` | `0ffcd951aa1919ee` |
| switch_proxy `port_activity` / `watchdog_on_duty` | `9c24244a400eaef5` / `4a9f064902a7cebe` |
| daily_report `load_day` / `gate_section` | `f0f49f275d39e56c` / `f130fe99dd67a4a2` |

## 三、四枚 blob 改前/改后 hash-object 现算（＋邻格随修一枚随登）

| 件 | 改前 blob（行数） | 改后 blob（行数） |
|---|---|---|
| `gateway/collector_proxy.py` | `4a90f1781c79674ed81599278cf9a80f7c54eebe`（2994） | **`102085a9b71db92b6f25045d0f2ae7caeb7ae600`（3038）** |
| `reporting/daily_report.py` | `75787a39558dfa98a8d02359e8445a3c19daf03b`（390） | **`293a007579dc6ad98fd1cd701569c3f07efed52e`（400）** |
| `gateway/switch_proxy.py` | `16834087a35180d492d010e08df00a37018fc242`（416） | **`fa0cb31c23d1c77043f7646405c783b8afb54f60`（425）** |
| `tests/selftest_qryledger.py`（新钉册） | —（新文件） | **`819b70ec25967ae9dadbde68a464f8cd1954820e`（374）** |
| `tests/selftest_consume_legs.py`（邻格随修＝C8 钉滚） | `1efc9e32db32a3e7bb2537ed532499fa235a3123`（865） | `3da845e7f3c7f143ae69c83c684d064ba76ea0e9`（871） |

- consume_legs C8 随修注在册＝collector_proxy 钉 `4a90f178`/2994 → `102085a9`/3038＝族针随册先例形制（沿 GATEACCT/TERMDOM 随修注同款＝合法改码非弱化＝零回改承诺对象＝其余四枚零回改钉零触）；随修前该册两枚红（blob＋行数对钉＝本票合法改码面）如实登记＝滚钉后 17/17 绿
- 行尾制式核验＝四改件全 CRLF noBOM bareLF=0（沿本仓承诺面）；新册 LF noBOM（沿 selftest_watch_guard_contract 等新册先例）

## 四、写域自证

`git diff --name-only` 现跑＝恰四枚：`gateway/collector_proxy.py`／`gateway/switch_proxy.py`／`reporting/daily_report.py`／`tests/selftest_consume_legs.py` ＋ untracked 新册 `tests/selftest_qryledger.py`＝全落票 §租约段点名闭集（＋tests 邻格随修沿宣）。

deny 点名面零触直证：`gateway/plugins/comfy_split/**`（F-6d 目录闭集对 ANCHOR 恒等＋F-6c 申报件 blob ANCHOR＝worktree＝`d3ef951c5b1f684e087796dd12289233eeb15bc8` 零滚）／`config.json`／`data/**`（零回改零新册＝F-5a 直证）／`monitor/**`／`reporting/html_report.py`＝diff 面零命中✓。

如实注：票 §F-6 引用申报件 P1 钉值 `447421e4`＝历史承诺面（P5GATE 窗）；该件现链上值＝SAMEGATE-ON 载荷后 `d3ef951c`＝本票对 ANCHOR `169619b` 现读现钉＝零滚直证以链上现值为准＝如实随登（F-6c 绿行注内含）。

## 五、G 系硬门（七枚 pid StartTime 改前/改后对拍表）

| pid | 改前 StartTime | 改后 StartTime | 判定 |
|---|---|---|---|
| 33700 | 2026-12-19 16:47:26.7990232 | 2026-12-19 16:47:26.7990232 | 恒等✓ |
| 12956 | 2026-12-15 17:02:58.0057114 | 2026-12-15 17:02:58.0057114 | 恒等✓ |
| 12752 | 2026-12-15 17:02:58.0117264 | 2026-12-15 17:02:58.0117264 | 恒等✓ |
| 60096 | 2026-12-15 14:06:12.3327427 | 2026-12-15 14:06:12.3327427 | 恒等✓ |
| 46504 | 2026-12-18 10:56:22.9073010 | 2026-12-18 10:56:22.9073010 | 恒等✓ |
| 61160 | 2026-12-18 10:56:22.5664871 | 2026-12-18 10:56:22.5664871 | 恒等✓ |
| 53688 | 2026-12-16 03:37:48.1741449 | 2026-12-16 03:37:48.1741449 | 恒等✓ |

- G-0 零现网重启✓＝零杀零启现网进程；G-2 装载等待态一行＝**collector_proxy／switch_proxy＝门面码面＝本票只落盘不现效＝换码装载候现效沿册（载荷四枚入在场名册＝下次换码装载即效；装配·覆盖缓存独立票另出＝部署动作硬门沿册）**；Q-1..Q-4 现效判据候换码窗现跑（非本票落盘窗判据）
- 夹具零真网端口✓＝新册全 in-process（`_AcctStub` 打桩两分发支＝记账收口 finally 真身在岗＝零 bind/零 listen；19080 仅 `client_address` 元组标签与 stub target 字符串＝假端口族沿先例）；Recorder/日报/switch 全落临时盒＝跑毕自清

## 六、转绿两跑读数＋邻面回归

**转绿两跑（新钉册 15/15＝F 系格数＝六格族展开 15 读数行：F-1／F-2／F-3a·b·c／F-4a·b／F-5a·b／F-sw／F-6pre·a·b·c·d）**

- anaconda 3.11.5＝**15/15 PASS**（`.scratch/TK-OPS-QRYLEDGER-20261219-1/qryledger-postgreen-anaconda.log`）
- ComfyUI-cu130 python 3.13.11＝**15/15 PASS**（`qryledger-postgreen-comfyui.log`）＝双解释器恒等

**邻面回归（F-6 点名四册＋读被改面全邻册·anaconda 基座）**

| 册 | 读数 |
|---|---|
| selftest_proxy | **94/94**（含 GATEWAY_VERSION rev17z 族针恒等＝本票不滚针申明：记账面数据卫生降档＝对外报文零变＝沿 GATEACCT 同域先例不 bump） |
| selftest_daily_report | **20/20**（双解释器） |
| selftest_watch_guard_contract | **22 passed, 0 failed**（双解释器） |
| selftest_consume_legs | **17/17**（随修后＝C8 五件 blob＋行数恒等对钉全对） |
| selftest_gate_registry 8/8／selftest_seq_leg 8/8／selftest_bzone_hooks 7/7／selftest_meter_exit g1–g6 全 PASS／selftest_switchctrl **23/0**（双解释器）／selftest_gateway_status 18/18 | 全绿 |
| selftest_comfy_split_parity | **55 passed, 0 failed**＋P0 闭集 16 枚零变（P1 申报钉 `d3ef951c` 在场零滚） |
| selftest_termdom_rename | **225 passed, 0 failed** |
| selftest_facade_route_arm 12/0／selftest_registry_consume 52/0 | 全绿 |

日志件＝`.scratch/TK-OPS-QRYLEDGER-20261219-1/`（priorred×2／postgreen×2／nbreg part1-3／consume-legs fails+post）。如实随登：selftest_meter_exit 清理腿触本机 safe-delete 批量闸拒删（`TK-METEREXIT-SYM-20261212-1/guard` 残留＝该册自带清理腿被闸在册旧案型在册＝非本票产物＝g1–g6 判定面全 PASS＝零重试零绕行）。

## 七、对账口径一行＋落码形制对票逐款

- **对账口径一行＝账单面＝requests 册中 `qf` 键缺位行；查询族量＝`qf==1` 行**（票 §裁定段①兑现）。
- 裁定段①＝打标＝`_gate_account` 收口载荷字典内单点条件加键（`**({"qf": 1} if _qry_roster_hit(route) else {})`＝单点记账律沿 GATEACCT＝非命中行零加键＝行键差集恰一 F-1 直证＝无开关随码沿票面判定）。
- 裁定段②＝名册具名单列冻结集（`_QRY_ROSTER_EXACT` 八精确枚＋`_QRY_ROSTER_PREFIX` 一枚前缀腿＝九枚面值全列 J-1 现形制零收窄 F-6pre/F-2 直证＝落内核记账腿近旁＝插件面零触）。
- 裁定段③随修-1＝events 聚合行单列计数（`并发/事件 | gate N 次（其中查询族 qf M 次）`＝无 qf 数据括号零出现＝回退零连锁 F-4a/F-4b 直证）；随修-2＝`ledger_recent()` 谓词逐字对位 auth_reject 先例（`not row.get("auth_reject") and not row.get("qf")`＝F-6b 恰一处钉＋F-sw 行为格直证）；WebUI `/ledger-recent`＝零随修＝`_ledger_page` 哈希恒等直证（§二表）。
- G-3 禁第二本账＝F-5a 直证（qf 行与 gate 行同册同 Recorder 出口＝零新 jsonl）。

## 八、未尽如实列

1. 现效面（Q-1..Q-4 换码装载后抽检）＝候换码窗另票／主理窗执行＝本票落盘态零现效＝如实登记等待态（§五 G-2 行）。
2. 本席零 commit＝四改件＋一新册候主理入链（MANIFEST/CHANGELOG/账本收口归主理签链）；docs 随修段（架构书记账行制一节补 qf 一行）＝代写通道非本席写面＝未写＝随报候处置（沿 GATEACCT v2 §六 同笔口径）。
3. 票 §F-6 P1 钉引用值 `447421e4` 与链上现值 `d3ef951c` 差一历史随滚笔（SAMEGATE-ON）＝本席以 ANCHOR 现读为对拍真源＝已如实注 §四；若主理认为票面引用值应随票面勘正＝归修票权席位面＝本席零触票体。
4. `.scratch/TK-OPS-QRYLEDGER-20261219-1/` 夹具读数件＝候主理验收窗后请求清理（受本机 safe-delete 闸辖）。
5. 迁移登记面＝本回执＝完成型回流件落盘（四型闭集＝完成）；state-transition 登记候主理按签链走账（脚本装载态沿 GATEACCT v2 §五 同形呈一次）。

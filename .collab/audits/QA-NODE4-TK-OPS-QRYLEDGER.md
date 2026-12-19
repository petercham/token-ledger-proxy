# 节点4 独立验收判词 TK-OPS-QRYLEDGER-20261219-1（查询族路由记账降档·打标过滤案·维护票微档）

- 判词席位＝QA（qa-qryledger-n4·新鲜眼独立窗）＝判词落本件＝判词归签字席面（本席＝验收结论面·微档无同席多实例）
- 被验载荷＝`f7ed9d5`（节点4 施工载荷笔＝2026-12-19 20:21:54 +0800）／ANCHOR 链＝票头钉 `169619b`＋转正笔 `95dc380`（19:58:42）
- 判定＝**通过（零退回）**／观察随登＝4 枚（OBS-1..OBS-4＝零必办退回点）
- 投递前对账槽行＝不适用申明：本判词零引用 claim 登记表实例件内主张＝如实申报（沿票面 :14／回执 :7 同口径）

## ① 票面与入链对拍（独立现算）

- 票面＝`.collab/tickets/TK-OPS-QRYLEDGER-20261219-1-qryledger-tagging.md`＝143 行／sha256 前8 `d4b02bf3`（全值 `d4b02bf331f7eaf8...5318`）／`git hash-object` `e44df26a26f6af25079b0f666ba1dd60e8914ff1`＝派工令值＋回执 §票面真源值字面等✓＝票体零改；
- 本窗 HEAD＝`f7ed9d5`＝载荷笔在链（Refs 行具名票号）；`git status --porcelain`＝空＝清洁窗✓；
- 载荷 stat＝六文件＝回执 §三五枚＋回执本体＝与回执逐枚对位✓。

## ② 独立复跑读数（anaconda 3.11.5＝`C:\ProgramData\anaconda3\python.exe` 自执行解释器直跑＝O-QA-1 采甲口径＝与 start-proxy.bat 缺省序首位一致）

| 册 | 本窗独立现跑值 | 回执申报值 | 判定 |
|---|---|---|---|
| selftest_qryledger | **15/15 PASS** | 15/15（双解释器） | ✓ |
| selftest_consume_legs | **17/17**（17 checks, 17 green, 0 red） | 17/17（随修后） | ✓ |
| selftest_proxy | **94/94 PASS**（含 rev17z 族针恒等格在场） | 94/94 | ✓ |
| selftest_comfy_split_parity | **55 passed, 0 failed** | 55/0 | ✓ |
| selftest_daily_report（加抽） | **20/20 PASS** | 20/20 | ✓ |

- parity P0＝`closed-set exact (stage=4, expect 16 files) missing=- extra=-`＝16 枚零变✓；P1 十九针全 PASS＝其中申报件针 `d3ef951c` 在场零滚✓。
- 先验红读数件复核（`.scratch/TK-OPS-QRYLEDGER-20261219-1/qryledger-priorred-anaconda.log`）＝`6/15 PASS`＋FAILED 行恰列九枚（F-1/F-2/F-4a/F-4b/F-5b/F-sw/F-6pre/F-6a/F-6b）＝与回执 §一先验红定版值吻合✓。

## ③ 打标腿源码级核读（非空跑·核 assertion 对象）

1. **名册九枚具名逐枚对位✓**＝`collector_proxy.py:1843-1853`：`_QRY_ROSTER_EXACT` 八枚（`/comfy/queue`·`/comfy/status`·`/comfy/ports`·`/comfy/history`·`/comfy/view`·`/comfy/object_info`·`/comfy/system_stats`·`/facade/status`）＋`_QRY_ROSTER_PREFIX = ("/comfy/history/",)` 前缀腿＝九枚面值与票 §裁定段②逐枚一致＝J-1 落裁现形制零收窄✓；名册＝模块级 frozenset/tuple 冻结集＝落记账腿近旁＝插件面零落✓。
2. **非命中行零加键✓**＝打标点 `:1975` `**({"qf": 1} if _qry_roster_hit(route) else {})`＝收口载荷字典内单点条件加键＝全文件 `"qf"` 字面恰一处（grep 直证）＝单点记账律兑现。**本席独立实跑**（`.scratch/.../n4-livefeed.py`＝自写夹具直调 `_gate_account` 落临时盒）：`/comfy/queue`→qf=1 keys=13／`/comfy/history/deadbeef`→qf=1 keys=13／`/facade/status`→qf=1 keys=13／`/comfy/prompt`→无 qf keys=12／`/comfy/nonexistent`→无 qf keys=12＝行键差集恰 `{qf}`✓；`_qry_roster_hit(None)`／`(123)`→False＝fail-soft 零炸面✓；临时盒文件集＝`requests-<day>.jsonl`＋`ledger-seq.json`（seq 现制）＝零第二本账✓（G-3）。
3. **kind 零动✓**＝diff 面 `"kind"` 行唯一变化＝`"kind": "gate"})` → `"kind": "gate",`＝尾标点位移＝键值字节零动✓。
4. **`/ledger-recent` 台账视图腿零随修✓**＝本席独立 AST 体哈希（n4_f3hash.py＝text-mode 归一口径）：`_ledger_page` `95dc380` 面 `087dc3e63b576f4c` ＝ worktree `087dc3e63b576f4c`＝恒等＝WebUI 审计面保持全量＝票 §裁定段③零随修直证✓。

## ④ J-2 格核读

- `gateway/switch_proxy.py:215`＝`if not row.get("auth_reject") and not row.get("qf"):`＝谓词逐字对位 auth_reject 先例（:196-209 注释块携 DEC-HOST-20261209-PROBE-IP-ALLOW 先例随迁＋qf 段具名同形病灶归因）＝谓词全文件恰一处（grep -c＝1）✓；F-sw 绿行＋本席 §⑥独立格双证。

## ⑤ 对账口径实证（关键独立格）

- 现读 `data/requests-2026-12-19.jsonl`＝窗起 76,516 行→窗尾 76,697 行（现网账册自然增量＝本席零触）；grep `"qf"`＝**0 命中**＝现存行零 qf 键＝**未装载态直证**＝qf 缺位行＝账单面＝全量属预期✓；
- 本席独立打标夹具（§②③）跑后即见 qf=1 行落临时盒册＝后装载口径成立✓；
- **日报两态独立直证**（`.scratch/.../n4-daily2.py`＝自写合成账 qf4＋gate 非 qf2＋LLM3 喂 `build_report`）：装载态＝`请求数 3（失败 0）`（＝LLM 行数＝kind 分面零差）＋`并发/事件 | gate 6 次（其中查询族 qf 4 次）`✓；回退态（零 qf 数据）＝`并发/事件 | gate 6 次`＝括号零出现＝零连锁兼容✓；`build_report` 内 `.get("qf")` 恰一处（F-4b 同判据独立复算✓）。

## ⑥ F-3 点名臂哈希独立抽算（本席自写夹具＝非照抄回执）

- 口径＝`ast.get_source_segment` 体段 sha256 前16（text-mode＝selftest F-3c 同口径）；改前＝`git show 95dc380:`面，改后＝worktree：

| 臂 | 本席改前 | 本席改后 | 回执值（前→后） | 判定 |
|---|---|---|---|---|
| `_gate_account` | `302a1a9bdd6c324d` | `d175eab9cbdf3881` | 同左 | 点名改码✓ |
| `_qry_roster_hit`（新腿） | — | `760d4a90009765d0` | `760d4a90009765d0` | 新增在册✓ |
| `ledger_recent` | `421e7d054092633b` | `bfa6040650e20f7c` | 同左 | J-2 随修✓ |
| `build_report` | `0d935f8a3a2b5845` | `4ef440433ac3a13a` | 同左 | 随修-1✓ |

- 未点名臂恒等抽验（≥2 枚义务＝实抽三枚）：`_ledger_page`＝`087dc3e6` 恒等／`Recorder`＝`c16fdb33` 恒等（requests 册唯一写出口零动）／`do_GET`＝`48f4b19c` 恒等✓。
- blob 面独立复算＝worktree `hash-object`：`102085a9`／`293a0075`／`fa0cb31c`／`819b70ec`／`3da845e7`＝回执改后五枚逐枚等✓；ANCHOR `95dc380` 面＝`4a90f178`／`16834087`／`75787a39`／`1efc9e32`＝回执改前四枚逐枚等✓；申报件＝`169619b`面＝`95dc380`面＝worktree＝`d3ef951c` 三点恒等零滚✓。

## ⑦ G 系当拍现读

- 七枚 pid StartTime（Get-Process 现读＝与回执改前/改后表七值逐字恒等）：33700＝`2026-12-19 16:47:26.7990232`／12956＝`2026-12-15 17:02:58.0057114`／12752＝`2026-12-15 17:02:58.0117264`／60096＝`2026-12-15 14:06:12.3327427`／46504＝`2026-12-18 10:56:22.9073010`／61160＝`2026-12-18 10:56:22.5664871`／53688＝`2026-12-16 03:37:48.1741449`＝**恒等✓＝G-0 零现网重启**；
- 五端口 LISTENING 归属（netstat 现读）＝8080→33700／1101→60096／2001→46504／3001→61160／8787→53688＝与历史审计基线恒等✓（12956/12752＝双 watchdog 零 LISTEN＝预期形制）；
- **未装载直证**＝七枚 StartTime 全早于载荷笔 `f7ed9d5`（2026-12-19 20:21:54）＝新码未入任何在岗进程＝G-2 装载等待态在册＝Q-1..Q-4 候换码窗另判（非本落盘窗判据）。

## ⑧ 写域自证复算

- `git diff --name-only 95dc380..f7ed9d5`＝`gateway/collector_proxy.py`／`gateway/switch_proxy.py`／`reporting/daily_report.py`／`tests/selftest_qryledger.py`／`tests/selftest_consume_legs.py`＋回执件＝票 §租约段点名闭集四枚＋tests 邻格随修（C1 沿宣）＋回执＝**域外零命中**✓；
- deny 点名面独立复跑＝`git diff 95dc380..f7ed9d5 -- gateway/plugins/comfy_split data monitor config.json reporting/html_report.py`＝**空**✓；新钉册行尾独立核验＝LF noBOM（CR 字节＝0／首四字节无 BOM）＝回执 §三申明吻合✓；
- meter_exit 清理腿残留旧案抽验＝`.scratch/TK-METEREXIT-SYM-20261212-1/guard` 残留在场（g1-* 目录）＝回执 §六如实随登之旧案非本票产物＝直证✓。

## ⑨ 回执 §八 未尽五项如实核阅

1. 现效面候换码窗另票＝如实＝本票落盘窗不判＝§⑦ 未装载直证对位✓；
2. 零 commit 候主理入链＋docs 随修段未写＝归主理面（docs/**＝本席及工程席 deny 面）＝如实✓；
3. 票面 §F-6 P1 钉引用 `447421e4` 勘正归修票权面＝**本席复核如实呈＝构成票面观察 OBS-1**（详见 §⑩）＝工程席处置正确（以 ANCHOR 现读为对拍真源＋§四/§八.3 如实注）＝非工程面退回点；
4. `.scratch` 夹具候主理验收窗后清理（safe-delete 闸辖）＝如实✓＝本席四枚自写夹具同落 `.scratch/TK-OPS-QRYLEDGER-20261219-1/` 随同候清；
5. state-transition 登记候主理按签链走账＝如实✓（本席零状态机写＝验收结论以本件承载）。

## ⑩ 观察随登（4 枚·零退回）

- **OBS-1（票面引用值勘正候选）**＝票 §F-6 写「`plugin_declaration.json` blob sha 对 `447421e461b93578e62c7bc5cd175762f70e8edb` 不动」＝该值系 P5GATE 窗历史钉＝链上现值＝SAMEGATE-ON 载荷滚后的 `d3ef951c`（滚笔 `63f9c02`＝12-19 17:07:07 直证）；`447421e4` 本身为有效 blob 对象（`git cat-file -t`＝blob）；本票 P1 针实值＝`d3ef951c`＝锚内零滚成立＝**票面引用值＝历史面＝勘正归修票权席位面（票面 append-only）**＝实质验收结论不受影响。
- **OBS-2（双 ANCHOR 口径）**＝回执 §二「改前＝ANCHOR 恒等」用 `95dc380` 面，票头 ANCHOR＝`169619b`。本席复算＝`git diff --name-only 169619b..95dc380`＝仅票面文件一枚＝三枚被对臂＋全部邻臂在两 Anchor 等值（`_gate_account` 两值皆 `302a1a9b`／`ledger_recent` 两值皆 `421e7d05`／`build_report` 两值皆 `0d935f8a`）＝对拍数值零差＝无实质影响＝如实登记口径注。
- **OBS-3（行尾口径备忘）**＝worktree 盘页 CRLF（`core.autocrlf=true`）vs 链上 blob bareLF：本席首版抽算夹具 raw-bytes 读面曾出全假漂移（`_ledger_page` 等「CHANGED」＝纯行尾噪声）＝text-mode 归一后全恒等；selftest F-3c 夹具已用 text-mode＝**守卫册无缺陷**＝登记供后续窗免踩。
- **OBS-4（夹具描述文字两跑微漂）**＝先验红日志 F-6a 名串「…guarded by the roster name」vs 转绿「…guarded by the roster-hit leg」＝判据体不变（名册冻结＋qf 单点受命中腿守卫＝两跑皆按同判据跑）＝回执 §一「夹具两修后定版覆盖」在册＝形制注＝非判据弱化。

## ⑪ 席位与投递行

- 本席零改码／零 git 写／零账本／零状态机／零杀启现网进程（G 系现读全只读）；唯一落盘＝本判词件；
- 临时工作物＝`.scratch/TK-OPS-QRYLEDGER-20261219-1/` 内本席自写四件（`n4_f3hash.py`／`n4_hash2.py`／`n4-livefeed.py`／`n4-daily.py`＋`n4-daily2.py`）＝与回执夹具同落位＝候主理清理窗随清；
- 受控查证＝本窗零外部仓检索＝全部现读现跑取自仓内实体＋进程面只读现读；P3[未验证] 诚实申报沿席位卡；
- 机械绿≠验收绿条款：本票被验面＝记账数据面打标＋消费面谓词＝无渲染结果类对象＝本判词以独立复跑＋源码级核读＋独立实跑夹具＋进程面现读四型成物为输入＝条款不触发（如实申明）。

（判定＝**通过·零退回·观察四枚随登**＝装载等待态如实＝Q-1..Q-4 现效判据归换码窗独立另判＝节点5/6 签字输入以本件＋回执＋载荷 `f7ed9d5` 为面）

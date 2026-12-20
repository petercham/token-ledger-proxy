# 完工回传（回流四型＝完成）TK-OPS-TASKERR-20261220-1（task-errors 败因簿册·两臂插桩＋先验红随码·维护票微档）

- 席位＝engineer（工程席·一票一新鲜实例＝eng-taskerr）·回流时戳＝2026-12-20（本施工笔当轮）
- 票面真源＝`.collab/tickets/TK-OPS-TASKERR-20261220-1-taskerrors-ledger.md`（76 行·开工现读 blob＝`git hash-object` **40cc612bb1e1c91fb7e6c5618292327e3541f68c**＝票体四字段零改✓）
- 租约对钉＝leases.jsonl `"ts": "2026-12-20T01:26:14Z"·lease hash 729dccc35e9f870f…`（engineer 臂·path_globs＝gateway/**、tests/**、.collab/inbox/engineer/**、.collab/returns/engineer/**）·countersign `architect:87a14527`＝实际写域自锁＝闭集两文件（gateway/plugins/comfy_split/comfy_gateway.py＋tests/selftest_taskerr.py）＋本回执＋.scratch/<票号>/ 临时工作物（席位守则落位）
- 起笔现读＝HEAD `719b296`（票 ANCHOR `dd627a2` 链上后段·开工轮 `git status --porcelain`＝零业务面改动＝清洁窗✓，仅一未tracked .miora 杂物与票链无关如实注）
- claim 登记表零引用＝投递前对账槽行不适用＝票面 :14 已申明（沿 QRYLEDGER／SETPATH 先例形制）＝本回执工件零引用 claim 登记表实例件内主张
- 零 commit／零 push／零入链＝归主理（本席落盘面＝两枚工作区改动候主理按签链走账）
- 状态迁移登记＝本席工作区无 `skills/sop/scripts/` 实体（现读＝仓根无 skills/ 目录）＝回流四型件＝本回执＝唯一回传载体；账本迁移登记归主理面 state-transition 脚本（ledger.jsonl 现读＝该票已入 4 节点态 seq364＝施工窗零本席手改✓）

## 一、先验红读数（改码前定版跑·回执义务项）

- 定版先验红＝**2 passed, 15 failed**（改码前 live tree 直跑·解释器 C:/Work/ComfyUI-cu130/python/python.exe＝aiohttp 3.13.3 在岗面＝anaconda 转发存根坑沿册未用）＝红格全列＝F-1a／F-1b／F-1c／F-2／F-3／F-4a／F-4b／F-4c／F-4d／F-5／F-6a／F-7a／F-7b／F-8／F-10a（全部＝候改码面＝真先验红）；绿格＝F-9／F-10b（旧面自然绿＝改码前消费面本来零引用／本来零双写）
- 补充复现跑＝`git show HEAD:` 预改码门面副本对同册＝**1 passed, 16 failed**（日志在案）＝该复现窗 F-9 一枚红＝复现夹具排除面对位错位（副本态扫到 live 已改码门面本体＝非判据弱化＝如实登记＝定版以 live 首跑 2/15 为准）
- 日志件＝`.scratch/TK-OPS-TASKERR-20261220-1/`（taskerr-priorred-comfyui.log＋priorred/ 副本盒）

## 二、转绿读数（新码态）

| 册 | 读数 |
|---|---|
| **selftest_taskerr（新钉册·F 系＝本票主判面）** | **18 passed, 0 failed**（exit 0·日志＝taskerr-postgreen-comfyui.log） |
| selftest_p5gate_samecard | **25 passed, 0 failed** |
| selftest_switchctrl 23/0／selftest_facade_route_arm 12/0／selftest_registry_consume 52/0／selftest_consume_legs 17/17／selftest_gateway_status 18/18／selftest_watchdog 95/0／selftest_llm_probe 6 green／selftest_bzone_hooks 7 green／selftest_daily_report 20/20 | 全绿（日报口径零触直证） |
| selftest_meter_exit | g1–g6 判定面全 PASS＝exit≠0 因该册自带清理腿触本机 safe-delete 批量闸拒删（`TK-METEREXIT-SYM-20261212-1/guard` 残留＝该册旧案型在册＝非本票产物＝零重试零绕行如实登记） |
| selftest_comfy_split_parity | **54 passed, 1 failed**＝唯红＝P1 comfy_gateway blob 钉（预期随修红＝本票合法改码面＝见 §六滚钉交接） |
| selftest_termdom_rename | **224 passed, 1 failed**＝唯红＝G-V4 `_lane_worker` 整函数钉（预期随修红＝臂A 落点＝票面白纸点名写面＝见 §六） |

## 三、改动 blob 哈希与行数

| 件 | 改前 blob（行数） | 改后 blob（行数） |
|---|---|---|
| `gateway/plugins/comfy_split/comfy_gateway.py` | `b8b8f7538fd7d7f14292fe11d167305063e781ee`（6945 行／363708 B） | **`65aa02241df0bfbf4503f0bd8db6de22b38abd45`（7126 行／374841 B）**（diff＝+186/−4·LF noBOM＋BOM 沿册头＝UTF-8 BOM 零变） |
| `tests/selftest_taskerr.py`（新钉册） | —（新文件） | **`6459384c90f762e3815d413b512622c47eb47063`（605 行）** |

- 写域自证＝`git diff --name-only` 现跑＝恰一枚 comfy_gateway.py＋untracked 新册一枚＝租约 path_globs 内零越界；禁面零触直证＝requests 册／日报口径／`/ledger-*` 读面／monitor 前端／metering close 行字段面／宿主侧代码／plugin_declaration.json＝diff 面零命中✓（close 行／history_entry／_named_close_stub 函数体哈希对 HEAD 恒等＝见 §五）。

## 四、落码形制对票逐款＋F-1..F-10 自证

- **F-1（写点唯一）✓**：文件名常量具名钉 `_TASK_ERRORS_PREFIX = "task-errors-"` 恰一枚；task-errors 字面全仓恰一处；唯一写手 `_task_errors_write`（写手体内 open 恰一枚只 "a"）；两臂调用点各恰一处（`_task_error_close_row`＝lane except 收口位／`_task_error_frame_row`＝`_bridge_event` execution_error 帧臂）。写手落点＝三写手函数族并列位＝紧贴形制真源 `_task_metering_write` 本体；LEDGER_CONTAINER_AUTHORITY 同款缝注释沿册（不另立缝不预埋容器换挂）。
- **F-2（append-only）✓**：打开模式只 "a"（写手体静态钉）＋行为钉＝行数单调不减＋前字节＝后字节前缀（逐字节不变）＋返回 rec。
- **F-3（字段闭集）✓**：行键闭集 {ts, prompt_id, arm, error_class, error_head, fp, leg}；野键＝不产出；arm 闭集两枚沿既有不自造；leg＝[seg, port] 沿 close 行 legs 面值；缺位不带键（臂A legs 空不带 leg／error_class 缺位不带键）。
- **F-4（红线·配对判据）✓ 实体 fixture 非空转**：四枚驱动 pid 的 metering error close 行按 pid 对齐 task-errors 行＝零缺行；一 pid 可多行白纸直证（臂B 双帧两行在册）；消费面按 pid 取首行对账＝arm 派生律（legs 空⇔submit_rejected／非空⇔execution_error＝沿 _named_close_stub 派生律同源）；孤行只准显式 arm 孤类（4 孤行全带闭集内 arm）。
- **F-5（截断）✓**：error_head ≤512＋超长显式尾标 `[truncated]`（1200 字符臂B 靶直证）；一行一 JSON 硬门（零撕裂行）；禁裸换行（多行异常 fixture 折叠转义直证）。
- **F-6（红线·消毒）✓ 实体 fixture 非空转**：臂A 靶（宿主 url＋Authorization＋sk- 明文 key）入册行＝`[host]`＋`[redacted]`＋fp-only（明文 key 标签 `guard-caller-label-zulu` 零入册只准 fp=9f8e7d6c）；臂B 帧面同款消毒（含明文/含宿主 ip 即红＝leak=0）。消毒机械律＝「://」→[host] 沿 `_named_close_stub` 现码同款＋凭据族 sk- 枚＋敏感键名闭集后随枚→[redacted]＝零语义分支零正则。
- **F-7（纪元）✓**：文件名日分片 `task-errors-<day>.jsonl` 今日册在场；行内 ts＝字符串日时制 `%Y-%m-%d %H:%M:%S` 与 requests 册同制（跨账对读零换算）。
- **F-8（fail-open）✓**：写阻断（GATEWAY_WORK 指普通文件之下）＝stdout 归因一行 `[gateway] task errors ledger write failed:`＋不 raise＋返回 rec＝主路零阻塞（G4 先例形制）。
- **F-9（消费面闭集）✓**：gateway/＋reporting/＋monitor/ 生产面全 grep（py/js/html/css/json/yaml）对 task-errors／task_errors 零引用（写侧本体排除）。
- **F-10（覆盖＋互斥）✓**：臂A 活体直证行（真 `_lane_worker` except 收口位驱动＝error_class＝RuntimeError／arm＝submit_rejected／legs 空不带 leg 键）＋臂B 活体直证行（真 `_bridge_event` 喂真 execution_error 帧＝leg=[D,1101] 沿 close 面值）；互斥＝`_registry_gate` 拒因路静态钉（submit_reject_not_in_registry 在 profile_events 在岗＋该函数体零 `_task_error` 引用）＋行为钉（拒路一发＝本册零行增量）＝双写红防条在岗。

### 两臂活体直证方式说明（无法活体的测项如实标注候装载窗）

- 臂A＝线程驱动真 `_lane_worker`（_lane_alive 桩＝TCP 零发；run_split 桩抛真异常＝except 收口语义真码路；`_metering_close_row` 真写手＝F-4 两册同源）＝免真机形制沿 selftest_p5gate_samecard 先例＝收口入行活体直证✓
- 臂B＝进程内喂真 `_bridge_event`（SEG_JOBS 在册 job＋真 execution_error 帧形制＝顺带入行真码路）＝帧→入册活体直证✓；**端到端真宿主 WS 帧臂（`_bridge_conn` 常连收帧→`_bridge_event(evt, name, url)` 随体三参调用形制）＝代码面在册（随体传入＝leg port 面值源）＝活体候装载窗**（现网门面换码窗 8080 主进程重启窗装载后即效＝本落盘窗非现效＝沿 QRYLEDGER「只落盘不现效＝换码装载候现效」口径）
- 装载声明＝零现网重启零杀零启；两臂对新码＝装载即效面；新册零历史行（新册起算＝零迁移沿票 裁定⑧）。

## 五、禁动哈希恒等对拍（改后 worktree vs 起笔 HEAD 719b296·函数体段 sha256）

**恒等钉（零触直证）**：`_metering_close_row` b840c89b…（close 行字段面零改＝票 §挂点 close 行零改动直证）／`_named_close_stub` b5f7f800…／`_submit`／`_wait`／`_run_h3_three_leg`／`_ab_bridge_paths`／`h_queue`／`h_gateway_status`／`run_generic_ab`／`run_generic_tsplit`／`run_split`／`run_passthrough`／`_weights_gate`／`_registry_gate`／`h_prompt`／`h_interrupt`／`_deliver`／`_registry_h_generate`／`_task_metering_write`（形制真源本体零改）＝改前＝改后字节恒等✓

**点名改码面新值（随修钉交接件见 §六）**：
- `_lane_worker` 整函数钉 7476f929…→**e9e54acd5ec3166ceca1ad28acae5190967dc6d46af3dfa9460e5e87dc81bdcd**（臂A 一行＋随注四行＝票面白纸点名落点）
- `_bridge_event` 体新钉 **f5f23c2000bbb3e5fb2a9a8a2daf558aeed0c7c2a3d595c7ca3a5b673b8af754**（臂B 帧臂段＋签名扩两参缺省兼容）
- `_bridge_conn` 体新钉 **6fa09c38285bb5f01361a165bd2a81f275a526478024df9b274617d13b64391c**（随体两参传入一行）
- 新函数体自钉（诚实申报＝起笔 HEAD 不存在＝施工轮现算自钉沿 O-4 句式）：`_task_error_sanitize` **887b7f02889f…**／`_task_errors_write` **8d679cfa9221…**／`_task_error_close_row` **34fd05b56b9c…**／`_task_error_frame_row` **7bc3b969e4f6…**（sha256 前16）

## 六、随修钉交接（归主理/QA 滚钉窗·本席两文件闭集外零触申明）

本票写面闭集＝2 文件（档位实裁栏现裁沿册），故两枚既有守卫钉随修不属本席写面，如实交接：
1. `tests/selftest_comfy_split_parity.py` P1 `comfy_gateway.py` 钉 `b8b8f753…`→现值现算 **`65aa02241df0bfbf4503f0bd8db6de22b38abd45`**（LF 单态双态恒等＝374841 B·现算直证）＝随修口径沿册（合法改码非弱化＝判定结构零变＝P0 闭集零变＝plugin_declaration.json 零触＝P1 申报钉零滚）。
2. `tests/selftest_termdom_rename.py` G-V4 `_lane_worker` 钉 `7476f929…`→现值现算 `e9e54acd5ec3…`（值见 §五）＝一次改判一钉零二次滚口径。

## 七、防跑偏申明＋既存债如实登记

- 零触面直证＝requests 册／日报口径／`/ledger-*` 读面／metering close 行字段面／monitor 前端／宿主侧代码／plugin_declaration.json／他票票体＝全 diff 零命中；除两文件外零改动（＋本回执＋.scratch/<票号>/ 临时工作物＋日志件）。
- git 操作＝零（不 commit 不 push＝入链归主理）；amend/rebase＝零。
- 既存债如实登记（票 裁定⑧）＝既存门面三册无日分片＝形制不对称＝本册起算零迁移；meter_exit 册清理腿 safe-delete 触闸旧案型＝非本票产物。
- 档位＝微档（闭集 2 文件）命中未越＝错判即红条款未触发申明沿票面。
- 禁第二本账申明兑现＝本册与三账四职分立（头注四账分职注释＝三账分职先例延伸）＝写臂互斥闭集 F-10b 双证在岗。

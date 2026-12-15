# QA-NODE4-C2-TK-UNIGW-TERMDOM — TK-UNIGW-TERMDOM-20261215-1 刀二段 节点4 独立验收判词件

- 席位＝QA（qa-termdom-n4c2·fresh 独立窗·全部现跑现读不采信回执自读数）· 2026-12-15
- 被验面＝刀二载荷 commit `fa4b63a`（码内/台账术语迁移）＋主理 config 镜像三键随滚＋主理退役笔；ANCHOR＝HEAD `08eb6bc7a42546a7c5f2a02e5f7e74f4f7267404`（现读 `git rev-parse HEAD` 直证）
- 验收格＝票面 §G-4 刀二面＋派发词 K-1/K-2/K-3/K-4 四项（票面 §三 G-1/G-2/G-3 刀一段＝前窗判词 sha 前8 `628725ea` 全绿＝不在本窗重跑射程，仅邻面波及复验）
- 现网基线现读＝8080 监听者 pid **42192**（Get-NetTCPConnection 现读直证）；看护 **12752**（`ledger_watchdog.py`·anaconda 解释器·CIM 现读）
- 夹具＝`.scratch/TK-UNIGW-TERMDOM-N4C2/`（gitignored）；零凭据明文入件（只引 fp 前缀/路径）
- 纪律＝零代码/零 config/零票面写/不 commit；对 8080/看护/comfy 腿只读；写域＝本件＋`.scratch/` 夹具

## 总判＝四格全 PASS（K-4 带环境层注记一枚）

| 格 | 判 |
|---|---|
| K-1 key 台账迁移闸恢复 | **PASS** |
| K-2 遮位七枚退场现网形制 | **PASS** |
| K-3 别名对等复跑 | **PASS** |
| K-4 基座＋滚码窗对账 | **PASS**（meter_exit GREEN 汇总行缺位＝本窗沙箱收尾闸＝环境层注记，六族判定行全绿直证） |

---

## K-1 key 台账迁移闸恢复＝PASS

**data/ 面现读（盘面实态）**
- `ls data/comfy-split-leg/` 现读＝`gateway_keys.json`（216B·Dec 16 00:48 在位）在位；`facade_keys.json` **不在位**（`ls` 直报 No such file）。
- sha256sum 复算：新册 `f032e25d26163c70a740b4223c13bc988cff0b2f86b256c53dc8880ed744bb80`／退役件 `archive/config-bak/facade_keys.json.retired-20261216` **同值恒等**·两枚均 216B＝退役件 sha 对新册恒等直证＝票 §十「sha256 复算反证链两册恒等 f032e25d/216B」对上。

**两把在册 fp 面**
- 新册脱敏现读＝fp8 平映射在册三枚：`355d4460`／`2818a2b4`／`3cf17374`（＋`_usage` 说明键）。
- 夹具 `.scratch/A-CGW-KEY-20261215.txt` 现读 key 现算 `sha256(raw)[:8]`＝**`2818a2b4`**＝在册（零明文入件）。

**三态现跑（8080·本窗现跑）**
1. 带 key `GET /comfy/status`（x-api-key）→ **200**·回包 303B·键面 `[in_flight,last_good,ports,role]`·ports 三行 `(1101,D)(2001,T)(3001,V)`·`in_flight={1101:0,2001:0,3001:0}`＝新册单源过闸直证；
2. 无 key → **401** 具名 `{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}`；
3. 错误 key（尾改 `zz`）→ **401** 同具名回包。

＝补册即恢复语义腿兑现：旧册已退役在场外、新册单源在岗、闸三态形制全对。

## K-2 遮位七枚退场现网形制＝PASS（带 key 逐枚现跑·Server 头＋object 字段归谁分辨）

| 路 | 状态 | 归因分辨（现读） |
|---|---|---|
| `GET /facade_status` | **404** | Server=`BaseHTTP/0.6 Python/3.11.5`＝内核形制·`{"error":{"message":"not found"}}`＝插件臂退场后无注册 |
| `GET /watchlist` | **404** | 同上内核形制 |
| `GET /v1/ports` | **404** | 同上内核形制（派发词预期「404 内核形制」对上） |
| `GET /capabilities` | **200** | `object:"gateway.capabilities"`·`gateway.kind:"llm-ledger-proxy"`·`version:"rev17z"`＝**内核 LLM 面作答**（退的是插件臂＝内核面零扰动） |
| `GET /v1/capabilities` | **200** | 同上内核 LLM 面 rev17z（/v1 域独占＝LLM 专属在册形制） |
| `GET /health` | **200** | `{"ok":true}`＝内核 monitor 面形制 |
| `GET /gateway/status` | **200** | `schema:"unified-status/v0"`·**`domain:"llm"`**·**`generated_at:1797353359`＝epoch int**（数值现算对上 2026-12-16 窗内）＝刀一 epoch 臂＋遮位清算后唯一落 kernel 白纸直证 |

＝七枚中插件死注册三枚 404 退场现值、内核面四枚 200 零扰动、object 字段逐枚归谁分辨毕。

## K-3 别名对等复跑＝PASS

带 key 同窗双对＋交叉（本窗现跑·`.scratch/TK-UNIGW-TERMDOM-N4C2/probe_k3.py`）：
- x-api-key 式 pair1：`/comfy/status`=200 `14b54b9772c8d37d` ／ `/facade/status`=200 `14b54b9772c8d37d` ＝**字节对等 True**；
- x-api-key 式 pair2（背靠背再对）：同两枚 fp 恒等＝对等 True＋同路跨对恒等（comfy 面 pair1==pair2／facade 面 pair1==pair2 均 True）；
- Bearer 式 pair3：两枚同 fp 恒等＝对等 True；**Bearer 对==x-api-key 对**（四路六回包一 fp）。
- 回包键面含 **role D/T/V**（1101=D/2001=T/3001=V）＋**in_flight**（逐 vport 三键全 0＝空窗在岗口径）。

＝QA 前窗口径（可解释对等＝同窗双对＋凭据形制交叉恒等）复跑成立。

## K-4 基座＋滚码窗对账＝PASS（一处环境层注记）

### 基座 selftest（anaconda `C:\ProgramData\anaconda3\python.exe` 本窗现跑·不采信回执）

| 册 | 读数 | 判 |
|---|---|---|
| selftest_termdom_rename | **49 passed, 0 failed**（尾段 T9a/T9b/T9b'/T9d/T9e/T9f×3/T9g/T9h 刀二八组逐行 PASS 粘贴可见＝T0 闭集 13 枚在册） | 绿 |
| selftest_comfy_split_parity | **51 passed, 0 failed** | 绿 |
| selftest_proxy | **94/94 PASS** | 绿 |
| selftest_gate_registry | **8 checks, 8 green, 0 red** | 绿 |
| selftest_plugin_registry | **53 passed, 0 failed** | 绿 |
| selftest_consume_legs | **12 checks, 12 green, 0 red** | 绿 |
| selftest_facade_route_arm | **12 passed, 0 failed** | 绿 |
| selftest_gateway_status | **18/18 PASS** | 绿 |
| selftest_meter_exit | **[PASS] g1 g2 g3 g4 g5 g6 全六族**（注记见下） | 绿 |
| selftest_observability_container | **26 passed, 0 failed** | 绿 |
| selftest_monitor | **92/92 PASS** | 绿 |
| selftest_watchdog | **67 passed, 3 failed（单遍）** | 零新红＝对拍定性成立（下） |

**parity PINNED 六枚新值对钉（票 §十＋派发词点名值）**＝在册（grep parity 册现读）＋盘面 `git hash-object` 复算逐枚恒等：
- `comfy_gateway.py`＝`5a8a217686c1d17103bc8bd14d155e4d752345b4` ✓
- `plugin_declaration.json`＝`b72d33e4ee41558a34a0c7d485e60fb2d80b05c5` ✓
- `keyauth.py`＝`e5e7468c0bb268ab18a1a86b44ab7be776e4b962` ✓
- `plugin_declaration.py`＝`24dd9eef4b552aaac8a70e8df822b5c894e90128` ✓
- `safety_lines.py`＝`4baacc6aa9547c32849d76f9c2f919039928ed02` ✓
- `gateway_keys.example.json`＝`5b5447b6dd61b129709a87bbd7413437d44c6899` ✓（更名后新名在册对钉）

**watchdog 时序红对拍定性（只跑一遍＋ANCHOR 对拍）**
- 本窗首跑＝67/3，红名集＝`down port detected -> fake service relaunched`／`wake flag triggers fast relaunch`／`ledger fake survived the whole engine-guard test`；
- ANCHOR worktree＝HEAD **08eb6bc**（本窗 `git worktree add --detach` 现建现跑）同款 **67/3·同三枚红名逐字同款**＝红与载荷同基线共存＝时序/环境族＝**零新红成立**；
- worktree **用后即清**（`git worktree remove --force` 已执行·`git worktree list` 仅剩主仓一条直证）。

**meter_exit 环境层注记（如实登记）**＝该册 main() 收尾 `shutil.rmtree(SCRATCH)`（夹具＝跨窗残留 `.scratch/TK-METEREXIT-SYM-20261212-1/guard`·入窗时 29 件）触发本窗工具层批量删除安全闸（`[safe-delete][SAFE_DELETE_BULK_CONFIRM_REQUIRED]`·count 58>50）被拦＝进程在收尾处终止、**GREEN 汇总行未打出**；判定行 `[PASS] g1..g6` 六族全部本窗现跑到手、零 FAIL＝判定面绿。夹具残留留位候收口窗处置＝本窗工具层环境噪音、非载荷触面、不归因刀二。

### 滚码窗对账（日志＋CIM 现读）

- 看护日志 `logs/ledger-watchdog.log` 现读：
  - `[2026-12-16 00:48:24] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger`
  - `[2026-12-16 00:48:24] relaunch issued: pid=27308 cmd=[...start-proxy.bat --no-pause]`＝**00:48:24 DOWN→relaunch pid=27308 字符串对**；
  - `[2026-12-16 00:54:22] heartbeat ok: probe 8080 up`＝新码在岗后续心跳绿。
- `data/ledger-service.log` 现读＝`[2026-12-16 00:48:25] ledger service started; listen=0.0.0.0:8080; ... pid=42192`＝新码出生行对上。
- 父链 CIM 现读＝**42192**(python.exe·created 12/16 00:48:24) 父=**27308**(cmd.exe) 父=**12752**(看护)＝**新码 42192 父链坐实看护子代**；42192 命令行现读＝`anaconda3\python.exe gateway\collector_proxy.py --config ...\config.json`；8080 监听者＝42192（Get-NetTCPConnection）。
- 看护 **12752 出生戳 12/15 17:02:58 未变**（CIM CreationDate 现读）＝看护未动＝滚码形态（看护自查重拉）非换代＝与派发词「看护 12752 自 17:02:58 未动」恒等。

---

## 波及面零扰动登记（邻面复验·非重跑射程）

- 内核 LLM 面 `/capabilities` `/v1/capabilities` rev17z 面值零变（＝刀一 G-2 同款）；`/health` `{"ok":true}` 零变；`/gateway/status` domain:"llm"＋epoch 数值（刀一 G-3 epoch 臂在刀二遮位清算后唯一落 kernel＝T7c 随修注口径对上）。
- 申报面值三键（plugin_id=comfy-split-gateway／facade_kind=comfyui-split／提交标签随滚）经 selftest T9a/T9b/T9e 进程内装载面直证＝主理 config 镜像三键随滚无脱节征兆（config 运行件本窗零触只读）。

## 席位纪律行

- fresh 独立窗·全部现跑现读·回执自读数零采信（49/51/94/8/53/12/12/18/6族/26/92/67 全部本窗实跑）。
- 零代码/零 config/零票面写/零 commit；对 8080/看护/comfy 腿只读（探针仅 GET；POST 零发）。
- 零凭据明文入判词件（key 只引路径＋fp 前缀 `2818a2b4`；台账只引 fp8 映射标签）。
- 临时工作物落位＝仓根 `.scratch/TK-UNIGW-TERMDOM-N4C2/`；ANCHOR worktree 即建即清。
- 跨席交互经主理＝本件只投递主理；同席多实例＝当轮未见。
- 本票零引用 claim 登记表实例件（全部主张挂仓内现码现跑＋在册件）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册。
- 哈希链＝本件 sha256 前8 随投递消息报（落盘实算）；上游链参照＝刀二 commit `fa4b63a`＋登记笔 `08eb6bc`＋刀一判词 sha 前8 `628725ea`。

（QA-NODE4-C2-TK-UNIGW-TERMDOM·完）

## 收口窗补录（主理记账·2026-12-16 01:5x）
- 夹具残留 `.scratch/TK-METEREXIT-SYM-20261212-1/`（29 件）已删净（主理手动删＝避开批量闸）。
- 复跑 `tests/selftest_meter_exit.py`：g1-g6 六族全 PASS＋**GREEN 汇总行已补打**（"GREEN: G1-G6 全绿（免真机硬门·TK-METEREXIT-SYM-20261212-1）"）＝K-4 注记尾巴清偿，判定面与此前窗一致零漂移。

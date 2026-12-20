# 回流件 RTN-TK-DEF-BRIDGECID-20261220-1-v1（型＝完成）

- 票：TK-DEF-BRIDGECID-20261220-1（缺陷修复＝WS 桥订阅 cid 与段提交 cid 构造性永不同值→桥面对段执行帧天然失明）
- 票面：`.collab/tickets/TK-DEF-BRIDGECID-20261220-1-bridge-cid-blindness.md`（租约 hash b83b580d·holder=engineer）
- 席位：工程师席（本票唯一新鲜实例·票间串行）
- 票面四字段：零触（目标/规格/验收标准/边界约束未动一字）
- 回执日期：2026-12-20（第4轮净场续派完工）

---

## 0. 开工轮起点钉核验（第4轮续派起点＝沿前三轮同一现场）

| 面 | 票面钉 | 开工现算 | 判定 |
|---|---|---|---|
| `gateway/plugins/comfy_split/comfy_gateway.py` | `09da44096e3ce86ec1226cdfefa10e3a3c436b91` | `09da4409…`（git hash-object） | 相符 |
| `gateway/collector_proxy.py` | `2a6b55e574…` / 3375 行 | 同值 / 3375 行 | 相符 |

起点钉相符→按序开刀。三次 RAM 守卫中断（free 695 MiB／1960 MiB 两停点如实登记＝见 §7）后第4轮净场（主理现读 free=24260 MiB）续派，续派起点先做上表状态核验＝相符再继续。

## 1. 先验红在册（未施工码直跑＝开工窗读数）

落件：`.scratch/TK-DEF-BRIDGECID-20261220-1/prior-red-run.txt`

新册 `tests/selftest_bridgecid_gateface.py`（沿 `selftest_bridgecid*` 夹具形制）对未施工码直跑：

```
RESULT: 2 passed, 3 failed
FAIL G-B1  同值律（开工窗＝_bridge_cid 缺位具名读数＝先验红①）
FAIL G-B2a gateway/** 生产码面 "facade-" + 拼接字面族命中（旧段 cid 形制在场＝先验红②）
FAIL G-B3  名缺位具名拒（开工窗＝_submit_cid 缺位具名读数＝非先验红族＝如实登记）
PASS G-B2b facade-bridge- 命名空间定义恰一处（开工窗即在位＝面值零改）
PASS G-B4  零触恒等 x4（开工轮现算自钉）
```

先验红①②在位＝缺陷真实在册直证（订阅/提交双 cid 永不同值＋旧拼接形制在场）。

## 2. 载荷 diff 摘要（git diff --stat＝六改一件增）

```
gateway/collector_proxy.py                   |  1 +
gateway/plugins/comfy_split/comfy_gateway.py | 54 ++++++++++++----
tests/selftest_comfy_split_parity.py         | 15 ++++-
tests/selftest_consume_legs.py               |  8 ++-
tests/selftest_extenum_passthru.py           | 27 ++++++--
tests/selftest_termdom_rename.py             | 92 +++++++++++++++++++++++-----
+ tests/selftest_bridgecid_gateface.py（新册）
```

### 刀一（comfy_gateway.py）

- 新增具名纯函数（:4238 具名锚后）：
  - `_bridge_cid(name) = _BRIDGE_SUB_NS + name`（`_BRIDGE_SUB_NS = "facade-bridge-"` 面值零改）
  - `_submit_cid(name, url)`：名取值→`_bridge_cid`；名缺位＝`_URLS` 反查 url→name 兜底臂；仍缺位＝具名 `RuntimeError("submit host identity unresolved @%s (缺位不猜＝禁猜 cid)")`
- 订阅腿（:4319）：`params={"clientId": _bridge_cid(name)}`
- 八处提交点 cid 实参改为提交目标宿主 `_bridge_cid(host)`（现码行号）：
  - :1923 aux-B（bpid）＝`_submit_cid(aux.get("name"), aux_url)`
  - :2145 DiT-A（apid）＝`_submit_cid((lane or {}).get("host"), dit_url)`
  - :3292 tsplit-T／:3509 h3-T（tpid）＝aux 名
  - :3405 tsplit-D／:3588 h3-D（dpid）＝lane host
  - :3620 aux-V（vpid）＝aux 名
  - :3663 passthrough（fpid）＝`_submit_cid("A", A_URL)`
- 旧形制 `"facade-" + …` 全部退场：不留双形、不留开关（G-B2a 文本级恰零直证）。
- 桥节头律文注释滚正（:4200-4227 区）：新律文「每宿主唯一桥会话＝提交与订阅同值构造性」＋律源注「作者裁 12-20 18:46＋G5REC A/B 直证 12-20」。

### 刀二（collector_proxy.py）

101 响应（原 :2447-2449）补一行 `self.send_header("Connection", "Upgrade")`＝RFC6455 §4.1 三头补全。该行居 `Handler._gate_dispatch` 臂体内（AST 确认 101 腿在 2354-2463 函数内）。

### 夹具新册（tests/selftest_bridgecid_gateface.py）

两枚具名宿主档案 A(1101,D)／B(2001,T·V)＋`_profile_refresh()`；进程内假 `_submit`/`_wait`/`ws_connect` 捕获，免真机免服务。

## 3. 随修钉滚值全表（一次改判一钉·零二次滚）

| 册 | 钉 | 旧值→新值 |
|---|---|---|
| parity P1 | comfy_gateway blob | `09da4409…`→`a0869f739a4c3bf25cb1aa654c34cf1099d39995` |
| consume_legs C8 | collector_proxy blob/行数 | `2a6b55e5…/3375`→`37d9dc505b2994bf31356c1869a792acc4429821/3376` |
| termdom G-K6/G-L6/G-D6/G-V4 | `_run_h3_three_leg` 函数体 | `911208213e7e…`→`f34ba638fb5b9e9aa4f80671d3827cd95be05f38cb080ec8e6653b41c0601158` |
| termdom G-L6/G-D6 | `run_generic_tsplit`（含 rec 期望值） | `d08c73e5…`→`9f5d8f46f993e6a46656ff759a81fc019162fea86977d198cf0b1a80dbe61344` |
| termdom G-D6 | `_ab_leg_b` | `05f58e6db5e8…`→`9981a68181336dcb5019e9ad911f3c10a6139bc915ceccb2cd301c9611a475b2` |
| termdom GD6-cfork | 区段子钉 | →`2769a1798dc4b115d94aef49daf74cb8a86a0991aab8ebaefde843e3f60042bf` |
| extenum F3a | `run_passthrough` 基线哈希 | →`11024315e2cfb07f68704f1f2e684cdef4a1bb4572091c26d5dcc27ea4accbf7` |

另：termdom 夹具侧随修＝`_cc_install_stubs`/`_rl_install_stubs` 的 `seen["submits"]` 改记 `cid + "#sub-" + _seg_of(graph)`（模块级 `_seg_of`），使邻册 `endswith("-T"/"-D"/"-A")` 判点语义沿册零变；extenum `_h3_stubs` 补 `cg._URLS = {"A": cg.A_URL}`（lane=None 时走票裁的 `_URLS` 反查兜底臂）＋seq 假 pid 形制。两册均为夹具侧随滚、零生产语义变（申报面见 §7）。

## 4. 载荷后测试绿红计数（单册串行·解释器 C:/ProgramData/Anaconda3/python.exe）

| 册 | 读数 |
|---|---|
| bridgecid（新册 G-B1..B4） | **11 passed / 0 failed**（落件 `.scratch/TK-DEF-BRIDGECID-20261220-1/gb-run-postblade.txt`） |
| wsequiv | 26 / 0 |
| taskerr | 18 / 0 |
| termdom | 230 / 0 |
| extenum | 32 / 0 |
| consume_legs | 17 / 0 |
| parity | 55 / 0 |

票面邻册清单六册全绿。服务（3001/8080/1101）零启停、生成任务零跑。

## 5. 零触哈希（G-B4·开工轮现算自钉→载荷后恒等直证）

| 函数 | sha256（函数体） |
|---|---|
| `_bridge_event` | `20669d9d3e3eeff8856ca95c7b980c817de44052a51bdb36473a529fc79f60ef` |
| `_conn_targets` | `ec8a1df587e1406d6a17f8fb3093b4b766c07925fcd4f32e5b79fd3ab82d5912` |
| `_deliver` | `7a5614c52c38fedf93a3559e5c180583273c03553a0daf887297b78410b87846` |
| `h_ws` | `4e595dcbc7e3876dea61744afee75dee23894d4c3bbe1954ede6458764084256` |

抑制闭集／TASKERR 双臂／合成三帧腿＝零触（哈希恒等入格）。

## 6. 证伪条件①②③自查

- **①（宿主语义事实＝只向提交同值连接发执行帧）**：前提未翻。G5REC A/B 单变量直证读数沿册引用；本席未复跑 A/B 现网对照（G-G5 现网复跑格归主理装载窗，见 §7）。票面裁定一按该事实照施工。
- **②（旧段 cid 无在役回读腿）**：现读直证＝生产码面 grep 无任何在役消费腿回读 `facade-<tag>-<lane>` 形制 cid（`job.client_id` 系上游面独立；`_wait` 以 prompt_id 为键；`_metering_submit_row` 计量取 `ext`＝prompt_id 非 cid）。旧形制退场无回流依赖。
- **③（零合成帧回场）**：合成三帧腿居零触面（`_bridge_event`/`_deliver`/`h_ws` 哈希恒等），零合成帧回场直证。

## 7. 如实申报面

1. **qryledger F-3c 漂移（票面邻册清单未含该册）**：刀二一行居 `collector_proxy.py` `_gate_dispatch` 臂体内；`tests/selftest_qryledger.py` F-3c 对该 named-arm 臂体做 ANCHOR `169619b` `git show` 面 sha256 恒等钉→该册复跑必漂移。本席未改该册（不在租约随修清单＝未擅滚），漂移属预期合法改码所致，请主理裁定该钉滚值归属（主理已裁＝随修归属工程师席，补轮处置见 §10）。
2. **extenum／termdom 夹具侧随修**：两册各含夹具侧随滚（`_seg_of` 记法、`_URLS` 兜底臂、seq 假 pid）＝fixture 面适配新 cid 构造，零生产语义变；邻册全绿读数为据。
3. **G-G5 现网复跑格归主理**：本席按派单禁跑生成任务／禁启停服务，现网级 WS 透传等价复跑未跑。
4. **RAM 守卫停点两枚如实登记**：第2轮 free=695 MiB、第3轮 free=1960 MiB 被守卫挡停（一次命令被策略拦截＝未重试硬闯）；第4轮净场续派完工。

## 8. 纪律回执

- 零 commit／零走账／零改票面（`git status` 只现租约域内六改一件增；`.collab/architect/签批件…`、`.miora` 系非本席物零触）。
- 写域＝当票租约 path_globs（gateway/**、tests/**、.collab/evidence/**、.collab/returns/engineer/**、.scratch 具名窗）；域外零写。
- 代码纯度：生产码面零调试残留；夹具进程内自足免真机。
- 测试单册串行、零并行测试进程。

## 9. 完工声明

票面载荷①-⑪全部落地；先验红在册→载荷→随修钉→夹具全绿→邻册全绿链路完整。回流型＝**完成**。

## 10. 补轮：qryledger F-3c 钉滚值（主理裁 12-20＝随修归属工程师席·与 C8 同笔同域）

- **漂移红读数（未滚钉态直跑在册）**：`.scratch/TK-DEF-BRIDGECID-20261220-1/qryledger-drift-red.txt`
  ```
  FAIL F-3c named-arm body-hash identity vs ANCHOR 169619b
       :: drift=[('gateway/collector_proxy.py', '_gate_dispatch', '56c02d61', '3b12baf1')]
  14/15 PASS（其余十四格全绿＝漂移恰一臂＝刀二一行所致直证）
  ```
- **滚法（该册在册口径＝退名册非滚参照）**：该册 F-3c＝「现面 vs ANCHOR `169619b` `git show` 面 sha256 恒等」动态对拍——无静态 hex 钉可换；ANCHOR 系链上历史提交面，本票零 commit＝链上不存在含刀二提交面＝ANCHOR 参照点不可滚。故照该册自身在册滚法＝沿 rev-GWFACADE `do_GET` 先例：**`_gate_dispatch` 随合法改码退出 ZERO_TOUCH_ARMS 恒等名册**（退名册不废语义钉），随修注 rev-BRIDGECID 同款落该册（引用漂移红读数路径）。名册旧→新：
  - 旧：`_gate_dispatch, _gate_relay, _ledger_page, do_POST, Recorder, client_ip`（六臂）
  - 新：`_gate_relay, _ledger_page, do_POST, Recorder, client_ip`（五臂＝`_gate_dispatch` 退名册）
  - 只动 F-3c 该钉一处，该册其余格零触。
- **复跑全绿读数**：`.scratch/TK-DEF-BRIDGECID-20261220-1/qryledger-post-green.txt` ＝ **15 passed / 0 failed**（F-3c 以五臂对 ANCHOR 哈希恒等 PASS）。
- **同窗现读**：补轮开工前 free=23367 MiB 达标（一次 wmic 缺命令致读数失败＝换 Get-CimInstance 口径成功＝未误判守卫停）。

补轮后 §4 表增一行：qryledger 15/0。

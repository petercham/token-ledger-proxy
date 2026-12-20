# QA 验收签 · TK-DEF-BRIDGECID-20261220-1 节点4 独立验收 · 2026-12-21

- 签席＝software-team-qa（当窗唯一在席＝单席串行合规）＝续窗（节点1-3 三签在册 `.collab/audits/QA三签-BRIDGECID-节点123-20261220.md` blob `c12e86c7`）
- 验收对象＝回流件 `.collab/returns/engineer/RTN-TK-DEF-BRIDGECID-20261220-1-v1.md`（§1-§10 全读）＋工作区改动面（git status 现读：M collector_proxy／M comfy_gateway／M parity／M consume_legs／M extenum／M qryledger／M termdom＋?? selftest_bridgecid_gateface.py＋?? 回流件）
- 开窗锚＝`git rev-parse --short HEAD`＝`673c302`；工程师零 commit＝改动全在工作区面＝**本签 blob 口径＝`git hash-object`（工作区面）**（`git ls-files -s` 链上面仍起点钉＝两口径差值即「零 commit」直证）
- 水位现读＝开窗 `Get-CimInstance` free＝23376 MiB≥2048 ✓；跑册全程单册串行零并行
- 纪律自报＝只读＋跑测试＋本签件唯一落盘物；零 git 写／零走账／零改票面／零 commit／不 push；测试解释器＝`C:/ProgramData/Anaconda3/python.exe`
- claim 登记表引用申报＝本件零引用 claim 登记表实例件＝投递前对账槽行义务不适用（沿前签句式）

## 总结论

**验收签＝通过（零退回）**（票面载荷①-⑪逐项独立复核落地＋新钉对账恒等＋零触四枚独立现算恒等＋随修钉七枚独立复算恒等＋八册独立复跑七册计数全相符一枚如实登记未复现＝拦所致非测红＋先验红窗四件在册＋补轮滚法复核合规＋证伪三条件与纪律面自查复核通过）。

**签注记＝G-G5 现网复跑格候装载窗**（归主理装载窗复跑录流器 H3 i2v＝现网级唯一判据＝本窗不判红不代跑＝装载前本票不发布语义）。

**未独立复现面一枚（如实）**＝taskerr 册本窗复跑被环境安全策略拦截＝**不重试不换路**（拦截纪律）＝申报值 18/0 承值未独立复现＝登记级不阻判＝如需补可另窗复跑该册。

## §1 新钉对账（判据1）

| 面 | 工程师申报 | QA 独立现算（git hash-object 工作区面） | 判定 |
|---|---|---|---|
| comfy_gateway.py | `a0869f739a4c3bf25cb1aa654c34cf1099d39995` | 同值 | ✓ |
| collector_proxy.py | `37d9dc505b2994bf31356c1869a792acc4429821`／3376 行 | 同值／`wc -l`＝3376 | ✓ |

起点承值复核＝开工窗起点钉表（§0）与票面①钉（`09da4409…`/`2a6b55e5…`/3375）三面对表相符；`git ls-files -s` 链上面＝起点钉原值＝改动全工作区面＝零 commit 口径直证 ✓。

## §2 票面载荷①-⑪逐项落地核（判据2）

| # | 判据 | 独立现读读数 | 判定 |
|---|---|---|---|
| ① | `_bridge_cid` 具名纯函数新增＋订阅腿改读 | :4242 def＋`return _BRIDGE_SUB_NS + name`；订阅腿 :4319 `params={"clientId": _bridge_cid(name)}`；`_BRIDGE_SUB_NS` 面值 `"facade-bridge-"` 零改（:4238） | ✓ |
| ① | `_submit_cid` 提交构造腿＝双端同一 `_bridge_cid` 单源 | :4251-4259＝名取值→`_bridge_cid`；缺位＝`_URLS` 反查 url→name；仍缺位＝具名 RuntimeError（缺位不猜）；提交与订阅终落同一具名函数＝构造性单源 | ✓ |
| ② | 八提交点宿主名对位 | 现读八枚：:1923 `_submit_cid(aux.get("name"), aux_url)`／:2145 `(lane or {}).get("host"), dit_url`／:3292 T-aux／:3405 D-lane／:3509 T-aux／:3588 D-lane／:3620 V-aux／:3663 `_submit_cid("A", A_URL)`＝逐枚宿主名取值与票裁定一规格对位；`grep '"facade-" *+' gateway/`＝**恰零命中**（亲跑 exit=1） | ✓ |
| ② | 旧形制整机退场不留双形不留开关 | 文本级亲跑：`"facade-" +` 族 gateway/** 零命中＋`f"facade-`/`facade-{` 零命中（O-4 加强哨兵已并跑）＋开关面 grep 无随码开关新增 | ✓ |
| ③ | 桥节律文注释滚正 | :4220-4229 rev-BRIDGECID 段在位＝「每宿主唯一桥会话＝提交与订阅同值构造性」＋§二.8 滚正句＋律源注（作者裁 12-20 18:46＋G5REC A/B 直证）＝与裁定一.1 逐句对位 | ✓ |
| ④ | 零触面（`_bridge_event`/抑制闭集/臂A臂B/`_conn_targets`/`h_ws`/合成三帧两腿） | 四枚点名函数哈希独立现算恒等（§3）；`_bridge_event` 函数体 diff 面零触＝diff 摘要 comfy_gateway 54 行改动逐 hunk 落 :1923/:2145/:3292/:3405/:3509/:3588/:3620/:3663 提交点＋:4206-4259 桥节＝零触函数不在改动 hunk 内 | ✓ |
| ⑤ | 刀二一行（101 三头） | collector_proxy diff＝**恰一行** `+ self.send_header("Connection", "Upgrade")` 居 :2449＝101 段三头闭集补全（Upgrade/Connection/Sec-WebSocket-Accept 现读 :2447-2450） | ✓ |
| ⑥ | parity P1 钉滚 | 新值 `a0869f73…` 在册恰一处＋旧值 `09da4409` 非注释行零残留（grep 直证）；P0 目录闭集零变＝parity 55/0 跑绿承 | ✓ |
| ⑦ | termdom G-V4 `_run_h3_three_leg` 随修＋其余钉零触 | 新值 `f34ba638…` 四处同笔在册；termdom 230/0 跑绿＝零触钉族全恒等自证 | ✓ |
| ⑧ | consume_legs 册钉滚 | 新值 `37d9dc50…`＋3376 在册恰一处；17/0 跑绿 | ✓ |
| ⑨ | 夹具新格 G-B1..B4 | 新册 `tests/selftest_bridgecid_gateface.py`（503 行）现读＝G-B1a 八提交点逐点＝`_bridge_cid(host)` 恒等＋G-B1b 订阅腿假 sess 捕获 clientId 逐宿主恒等（补盲区＝订阅面真码路 `_bridge_conn` 直跑＝正是 wsequiv W 族跳过的面）＋G-B2a/b＋G-B3a-d（具名拒＋反查兜底＋名在场优先＋活体臂提交前拒 `_submit` 零捕获）＋G-B4 自钉＝票面⑨规格全覆盖无缺格 | ✓ |
| ⑩ | 邻册复跑全绿 | 六册本窗独立复跑＝§4 表（taskerr 一枚拦截如实） | ✓（一枚如实） |
| ⑪ | G-G5 现网复跑 | 归装载窗＝本窗不判（签注记在册） | 候装载窗 |

## §3 独立复算哈希表（判据3·不信申报值）

零触四枚（AST get_source_segment＋sha256 utf-8）：

| 函数 | 申报值 | QA 现算 | 判定 |
|---|---|---|---|
| `_bridge_event` | `20669d9d…` | `20669d9d3e3eeff8856ca95c7b980c817de44052a51bdb36473a529fc79f60ef` | MATCH |
| `_conn_targets` | `ec8a1df5…` | `ec8a1df587e1406d6a17f8fb3093b4b766c07925fcd4f32e5b79fd3ab82d5912` | MATCH |
| `_deliver` | `7a5614c5…` | `7a5614c52c38fedf93a3559e5c180583273c03553a0daf887297b78410b87846` | MATCH |
| `h_ws` | `4e595dcb…` | `4e595dcbc7e3876dea61744afee75dee23894d4c3bbe1954ede6458764084256` | MATCH |

双窗对照直证＝链上未施工面（`git show HEAD:` 09da4409 面）同四枚 sha 前缀现算＝`20669d9d/ec8a1df5/7a5614c5/4e595dcb` 同值＝载荷前后零触面逐字节恒等＝G-B4 自钉非循环证（开工窗自钉＝起点面即此值）。

随修钉四枚（按各在册册切片形制复算＝termdom `_body3` 顶格终止/extenum `_body` 顶格#随体）：

| 钉 | 申报新值 | QA 现算 | 判定 |
|---|---|---|---|
| `_run_h3_three_leg` | `f34ba638fb5b9e9a…` | `f34ba638fb5b9e9a…` | MATCH |
| `run_generic_tsplit` | `9f5d8f46f993e6a4…` | `9f5d8f46f993e6a4…` | MATCH |
| `_ab_leg_b` | `9981a68181336dcb…` | `9981a68181336dcb…` | MATCH |
| `run_passthrough`（extenum F3a） | `11024315e2cfb07f…` | `11024315e2cfb07f…` | MATCH |

注＝AST get_source_segment 口径下四枚随修钉值不同（`f310dd96/b58c708a/da8b78c4/cdbe4326`）＝切片形制差（docstring 内顶格行终止差）＝两口径各自内部自洽且与在册册一致＝口径如实注明非矛盾；GD6-cfork 区段子钉 `2769a179…` 在册一处＋termdom 全册跑绿承。

## §4 八册独立复跑计数对账（判据4·单册串行）

| 册 | 申报 | QA 本窗独立复跑 | 判定 |
|---|---|---|---|
| bridgecid（新册） | 11/0 | **11 passed / 0 failed**（exit 0） | ✓ |
| wsequiv | 26/0 | **26 / 0** | ✓ |
| taskerr | 18/0 | **未复现＝本窗复跑被环境安全策略拦截（命令级拦截非测试红）＝不重试不换路＝申报值承值登记** | 如实登记 |
| termdom | 230/0 | **230 / 0** | ✓ |
| extenum | 32/0 | **32 / 0** | ✓ |
| consume_legs | 17/0 | **17 green / 0 red** | ✓ |
| parity | 55/0 | **55 / 0** | ✓ |
| qryledger | 15/0 | **15/15 PASS** | ✓ |

七册计数与申报逐枚相符；夹具面申报「零真机零服务零生成任务」＝本窗复跑同口径（无端口无网络＝假 sess/假提交桩形制现读 ✓）。

## §5 先验红窗在册核（判据5）

`.scratch/TK-DEF-BRIDGECID-20261220-1/` 四件现读在位：

- `prior-red-run.txt`＝**2 passed / 3 failed**＝G-B1 先验红①（`_bridge_cid` 缺位具名读数）＋G-B2a 先验红②（hits=comfy_gateway.py＝旧拼接族在场）＋G-B3 非先验红族如实登记（`_submit_cid` 缺位读数）＋G-B2b/G-B4 PASS＝与票 §②-9 先验红分类逐枚对位 ✓（＝节点3 签窗观察 O-1 预估「G-B3 开工窗读数红或落空」＝实际落形＝函数缺位具名红＝如实面闭合）
- `gb-run-postblade.txt`＝载荷后 11/0（G-B3b/c/d＋G-B4 全 PASS）✓
- `qryledger-drift-red.txt`＝14/15＝FAIL F-3c drift=[('_gate_dispatch','56c02d61','3b12baf1')]＝漂移恰一臂 ✓
- `qryledger-post-green.txt`＝15/15 PASS ✓

## §6 补轮滚法复核（判据6）

- **该钉本意现读**＝F-3c＝「named-arm body-hash identity vs ANCHOR `169619b`」＝ZERO_TOUCH_ARMS 名册逐臂对 ANCHOR 链上面 sha256 恒等＝语义＝**守护未被本票改动的臂**；
- **滚法**＝`_gate_dispatch` 退名册（六臂→五臂）＝刀二一行合法改码入该臂体（AST 现读 `_gate_dispatch` 行界 2354-2464＝改动行 :2449 在界内）＝该臂已非"零触臂"＝退名册＝**如实改名册非弱化**（留在名册＝钉必红＝红的是"零触"这个已假的前提，不是代码质量）；
- **不废语义钉直证**＝其余五臂对 ANCHOR 哈希恒等自证在册（本窗 15/15 跑绿＝五臂恒等格 PASS 在场）；ANCHOR 参照不可滚论证成立（本票零 commit＝链上不存在含刀二提交面＝动态对拍无新参照面）＝沿该册在册 rev-GWFACADE `do_GET` 退名册同款先例（该册注释现读先例注在位）；
- **覆盖承接复核**＝退名册后该文件改动面见证＝consume_legs C8 blob 钉（`37d9dc50…`/3376 滚值在册）＋刀二 diff 恰一行白纸点名写面＝覆盖未失；
- **判定＝滚法合规不违该册本意**（登记级观察：主理已裁随修归属工程师席＝补轮归属程序在册 ✓）。

## §7 证伪三条件＋纪律面（判据7）

- **证伪①（宿主前提）**＝工程师未复跑 A/B 现网对照（如实申报＝G-G5 归装载窗）＝前提仍系 G5REC 直证在册＝未翻＝施工依据成立；装载窗复跑格承接最终验证；
- **证伪②（旧 cid 回读腿）**＝申报「无在役回读腿」与节点3 签窗本席独立现读结论一致（`_wait` 以 prompt_id 键／`job.client_id` 上游面独立／计量取 ext＝prompt_id）；本窗对载荷后码面复扫＝新码八提交点宿主名取值不产旧形制字面＝零回读依赖直证沿册；
- **证伪③（零合成回场）**＝合成三帧腿零触（四枚哈希恒等独立现算 §3）＋新码面零合成 progress 字面（G-B2 族亲跑零命中＋extenum F2 同族机判在册承）＝不回场 ✓；
- **票面四字段零触**＝`git diff HEAD -- <票面>`＝恰零改＋`git hash-object` 票面＝`ed9c9816…`＝入册登载值恒等 ✓；
- **租约写域**＝改动面逐枚对 path_globs：`gateway/**`（两枚）／`tests/**`（六枚含新册）／`.collab/returns/engineer/**`（回流件）／`.scratch/TK-DEF-BRIDGECID-20261220-1/**`（四件）＝全在域内 ✓；域外工作区面唯一 `M .collab/decisions/DECISIONS.md`＝内容现读＝DEC-HOST-2026-12-21-ZHICAI12（派席违纪＋内存基线账勘正）＝**主理未入链笔非工程师笔**＝登记级归因注记不判违例；
- 代码纯度抽验＝新码零调试 print 新增（diff 面 comfy_gateway 54 行逐 hunk＝注释＋cid 构造腿＋提交点换形制＝无裸 print）✓。

## §8 残留观察（不阻断·随签登记）

- **R-1**＝taskerr 本窗未独立复现（拦截所致）＝承值登记；装载窗复跑格如顺带可补跑该册；
- **R-2**＝preview 二进制帧族差异线沿节点3 签呈报在册（票射程外）＝cid 对齐后该缺面仍在＝候架构席另笔裁＝本票 G-G5 复跑时建议 `frame_type_counts` 对 progress_state/execution_cached/preview 到达数随件照登（节点3 O-5 口径沿注）；
- **R-3**＝C8 虚绿口径勘正沿节点3 签在册＝G-G5 装载窗 C8 须以 C7>0 非虚化前置联判；
- **R-4**＝夹具侧随修两册（termdom `_seg_of` 记法/extenum `_URLS` 兜底臂）＝fixture 面适配零生产语义变＝两册跑绿承＋diff 面现读未见生产断言被改弱（termdom diff 92 行＝钉值滚＋记法改＋随修注＝判定结构零变）。

## §9 本窗现跑证据清单

1. `git rev-parse --short HEAD`＝`673c302`；`git status --porcelain`＝M 八枚（两码面＋五夹具册＋DECISIONS.md＝末枚归因 §7）＋?? 四枚（架构签批件／回流件／新册／非本席 .miora）；free＝23376 MiB 现读达标。
2. `git diff --stat`＝六代码/夹具面＋qryledger 补轮＋DECISIONS＝与回执 §2/§10 对位；票面 diff 恰零改＋hash `ed9c9816…` 恒等。
3. blob 现算＝`a0869f73…`／`37d9dc50…`（3376 行）＝申报值恒等；`git ls-files -s`＝链上起点钉原值（零 commit 口径注）。
4. 文本级亲跑＝`"facade-" +` 零命中／f-string 形制零命中／`_BRIDGE_SUB_NS` 定义恰一处。
5. 哈希独立现算＝零触四枚 MATCH（§3）＋链上面同四枚恒等双窗对照＋随修四枚 MATCH（各册切片口径）。
6. 八册串行复跑＝11/0＋26/0＋(拦截如实)＋230/0＋32/0＋17/0＋55/0＋15/15。
7. 先验红窗四件＋回流 §10 漂移红/绿读数对拍一致（14/15→15/15＝恰一臂差）。
8. qryledger diff 现读＝名册六臂→五臂＋rev-BRIDGECID 随修注在位；`_gate_dispatch` AST 行界 2354-2464 含改动行。

（QA 验收签 · TK-DEF-BRIDGECID-20261220-1 节点4 · 完）

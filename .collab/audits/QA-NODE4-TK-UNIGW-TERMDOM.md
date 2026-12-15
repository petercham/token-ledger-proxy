# QA-NODE4 — TK-UNIGW-TERMDOM-20261215-1 刀一 节点4 独立验收判词件

- 席位＝QA（qa-termdom-n4·fresh 独立窗·全部现跑现读·不采信回执自读数）· 2026-12-15
- ANCHOR＝HEAD `d41bc694415f280e125448f0a3c0b7a80c92dded`（主理登记笔在岗·刀一载荷＝`cff7c69`·主理 config 笔随滚）
- 票面＝`.collab/tickets/TK-UNIGW-TERMDOM-20261215-1-facade-rename-queryface.md`（sha256＝`928b8d186ed14882d7c4a39e64c040a85de3191cf24f0b143fa8f56432ab3619` 当轮现算）
- 射程＝刀一段 G-1/G-2/G-3/G-4（刀二＝码内术语迁移＝未开＝不在本窗射程）
- 夹具＝`.scratch/TK-UNIGW-TERMDOM-N4/`（gitignored）：probe-g1.txt／probe-alias-diff.txt／probe-alias-adversarial.txt／probe-g2g3.txt／probe-g2-bytes.txt／probe-g3-epoch.txt（并入 g2g3）／probe-prompt-min.txt／probe-ws-meter.txt／probe-view-ws.txt／probe-kernel-1st-layer.txt／selftest_*.out×10
- key 面＝`.scratch/A-CGW-KEY-20261215.txt` 现读取用·**零凭据明文入本件与全部夹具**（grep 反查＝夹具零命中直证）
- claim 登记表引用申报＝本件零引用 claim 登记表实例件（全部主张挂现跑探针＋现读码／日志／进程面＋在册件）＝投递前对账槽行义务不适用＝如实申报沿 12-15 回执同判在册

## 总判

**G-1 PASS／G-2 PASS／G-3 PASS／G-4 PASS**＝刀一四格全绿·零新红·别名对等定性成立（详见 G-1 附节与存疑点定性节）。

---

## G-1＝更名主格＋A 复跑断言口径 ＝ **PASS**

### 主格（带 key `GET /comfy/status`·现跑）
- 200＋`Server: BaseHTTP/0.6 Python/3.11.5`（内核装载态形制）；
- ports 三行＝`{1101 open/upstream_up:true role:"D"} {2001 role:"T"} {3001 role:"V"}`＝**role 行键逐行对申报面恒等**（申报件现读＝`plugin_declaration.json` `/guard_entries`＝1101=D／2001=T／3001=V 三枚逐值等）；
- `in_flight`＝按**案一逐 vport 形制**落形直证＝`{"1101":0,"2001":0,"3001":0}`（三 vport 键全覆盖＝非旧自账总量复制填充形制）；空窗在岗 0 恒等成立（`GET /comfy/queue` 同窗＝`queue_running:[] / queue_pending:[]`＝零在途佐证）；
- 顶层 `role:"local-split"`＋`last_good:"gen-image"` 在册形制零变。

### 别名过渡腿（存疑点定性＝见专节）
- 同窗连续双对采样＝`/facade/status` vs `/comfy/status` **字节恒等**（ROUND1/ROUND2 `bytes_identical=True`）；
- 对抗性复跑＝跨 3 秒窗三对采样＋x-api-key／Bearer 两凭据形制交叉＝`facade↔comfy` 四路全字节恒等（probe-alias-adversarial.txt）。

### 门辨附格
- 带 key `GET /comfy/view/anything` → **404 `{"error": {"message": "route not registered", "type": "route_error", "code": "route_not_registered"}}`** 具名（门转发腿随新前缀在岗直证＝剥前缀臂落裸路径面后进注册层兜底臂）；
- `GET /comfy/ports` → 200＋`dit_ports: []`＋`routable: false`＝退化如实形制在册（`server_time` epoch 数值在位）。

### 全 11 路可达性面查（带 key·现跑）
| 路 | 法 | 读数 |
|---|---|---|
| /comfy/queue | GET | 200 queue_running/queue_pending 键闭集 |
| /comfy/history | GET | 200 `{}` |
| /comfy/history/{pid} | GET(fake pid) | 200 `{}` |
| /comfy/object_info | GET | 200（KSampler 起首＝上游活数据） |
| /comfy/system_stats | GET | 200（os/ram/comfyui_version 0.44.2） |
| /comfy/view | GET 裸路 | 200（空体＝h_view 在岗） |
| /comfy/free | POST 合法空 body | 200 `{}` |
| /comfy/interrupt | POST 合法空 body | 200 `{}` |
| /comfy/prompt | POST 最小提交 `{"prompt":{}}` | 400 `missing_prompt_graph` 具名＝**handler 可达直证**（非 404／非上游透传＝路在岗·未出图零负担合规） |
| /comfy/ws | 升级探针 | **101**（Upgrade 握手成）；裸 GET＝连接断＝ws 判定随命名域在岗 |
| /comfy/status＋别名 /facade/status | GET | 200/200（上行） |
| /comfy/metering（env 闸外沿） | GET | 404 `route_not_registered`＝env 闸默认退场语义零变（开闸在册归 T0c/T0d 单元钉＋selftest 现跑绿） |

＝11 路＋别名腿＋metering env 闸路全部在岗具名，零缺路。

### 存疑点定性（主理 cmp 读数「别名两路回包非字节恒等」）
- **本窗定性＝别名腿回包对等成立（PASS）**。复跑面＝①同窗双对字节恒等；②跨窗对抗采样四路字节恒等；③两凭据形制（x-api-key／Bearer）交叉恒等。
- **可复现的非恒等成因＝凭据形制差**：无 key 腿落内核一层 401（`{"error": {"type": "authentication_error", ...}}`＝`_AUTH_401_BODY` 形制），有 key 腿落插件二层回包＝两路回包当然非恒等——此差＝采样时头组不同所致，非别名腿结构差。本窗现证＝`/facade/status` 与 `/comfy/status` 无 key 均 401 同字节、带 key 均 200 同字节（probe-kernel-1st-layer.txt）。
- 主理原读数不可复现＝按其读数形态最合理解释＝两腿采样窗/凭据形制不一致；两路 handler 同源（`h_facade_status` 同一注册函数·码面 :5140-5141 现读）＝无结构差分叉面可寻。
- **定性结论＝可解释对等（非结构差）＝不判红**；进程内钉（selftest T2a/T2b）与现网字节对等两型互印。

---

## G-2＝遮位零波及＋退场格＋LLM 面回归 ＝ **PASS**

### 遮位四枚＝内核先答零扰动（现跑·无 key）
- `/capabilities`＝200 LLM 面 rev17z（`kind:"llm-ledger-proxy"`）；`/v1/capabilities`＝200 **与 /capabilities 字节恒等**（同 len=4243·同 sha16）＝同 handler 双路沿册；
- `/gateway/status`＝200＋`domain:"llm"`＋`schema:"unified-status/v0"`＝内核面形制对在册基线（R2 探针件比对＝唯一变面＝`generated_at` 由 `"2026-12-15 21:38:20"` 字符串换 epoch 数值＝**该变面＝裁定四载荷本身＝预期内**，其余结构逐键等）；
- `/health`＝200 `{"ok":true}` 逐字节在册形制；
- 逐枚 sha16 登记＝capabilities 族 `9d2080580e1b7691`／gateway_status `a717ad91373563ff`（动态字段 server_time/generated_at 豁免沿册＝跨窗比对 capabilities 族仅 `server_time` 一动＝结构零变直证）。

### 退场格（带 key·现跑）
- `POST /comfy/stop`／`POST /comfy/switch`／`GET /comfy/report`＝**404 `route_not_registered` 三段体具名** 三枚全中（控制面退场＝注册层 default-deny 直证）；
- 旧径 `POST /facade/stop`＝404 `{"error": {"message": "not found"}}` ＝**上游透传形制现值不变**（对在册基线 probe-transcript-r2.txt 逐字等＝非内核具名形制＝归因沿票臂 D-1-4 白纸）。

### LLM 面回归
- 带 key `POST /v1/chat/completions` 最小请求 → 200 真补全（`content:"pong"` finish_reason=stop·usage 全量 58/34/92 tokens·model=qwen3.8-flash-next-iq3_s）＝真补全体非壳；
- 无 key 同请求 → 401 `_AUTH_401_BODY` 字节形制在册。

---

## G-3＝epoch 面值格 ＝ **PASS**

- `GET /gateway/status` → `generated_at = 1797345016`＝**int 数值**（非字符串）；
- 同请求包裹前后本机 `time.time()` 窗＝`t0=1797345016 / t1=1797345016` → **窗内恒等**（in_window=True·复跑第二枚 1797345032 同样对窗成立）；
- 码面现读＝`collector_proxy.py` `_gateway_status_payload` 内 `"generated_at": int(time.time())`＝插件面先例并轨落形＝显示层 era 污染免疫成立（本机 era 补丁在岗环境下数值面干净＝epoch 语义达的正是该的＝根因归 OPS-1216 环境层另案沿票零裁）；
- 落形＝单键换值案（票面裁定四过渡窗候 A 回话择一＝合规落形）；知会面＝指令单 R2＋API-DOC v2 件在岗（`.collab/architect/指令单-...-R2.md`＋`.collab/outbox/EXT-2026-12-15-C-A-CGW-API-DOC-v2.md` 现读在位＝知会**送达**归主理通道＝本席只在册登记不代判）。

---

## G-4＝滚码窗对账＋基座回归 ＝ **PASS**

### 滚码窗三段对账（日志＋进程面现读）
- 看护日志＝`[2026-12-15 22:28:06] DOWN: 127.0.0.1:8080 refused connection -> relaunch ledger` ＋ `[同刻] relaunch issued: pid=51732 cmd=[...start-proxy.bat --no-pause]`——两行字符串对在位；
- 进程链现读（CIM）＝看护 **12752**（`ledger_watchdog.py`·anaconda 解释器）**出生戳 2026-12-15 17:02:58 未变**＝看护未动＝滚码形态非换代；`51732`（cmd /c start-proxy.bat）父＝**12752**·出生 22:28:06；新码 **26428**（`collector_proxy.py --config ...`）父＝**51732**·出生 22:28:06——**父链坐实＝看护子代**；
- 形态判定＝旧 8080 停 → 在岗看护自查 DOWN → 看护自拉新码＝**看护未动前提下的滚码＝三段序律合规**（沿票 §四-4 持锁者先查＋12-15 换代窗执行主体对账形制；本窗直证看护零触＝日志 22:24→22:28 心跳连续＋出生戳恒等）。

### 基座 selftest（anaconda `C:\ProgramData\anaconda3\python.exe` 现跑·全部本窗现跑不采信回执）
| 册 | 读数 |
|---|---|
| selftest_termdom_rename（新钉册） | **31 passed 0 failed** |
| selftest_comfy_split_parity | **51/51** ＝PINNED 对钉现算直证：`git hash-object` 盘面对＝comfy_gateway `39d4fc86…`/5611 行＋declaration `ce710f5f…`＋collector_proxy `4a90f178…`/2994 行（与册内新值逐字等·`git rev-parse cff7c69:` 两枚恒等） |
| selftest_proxy | **94/94 PASS** |
| selftest_watchdog | 67 passed 3 failed（见下 ANCHOR 对拍） |
| selftest_gate_registry | **8 green 0 red** |
| selftest_plugin_registry | **53/53** |
| selftest_consume_legs | **12 green 0 red** |
| selftest_facade_route_arm | **12/12** |
| selftest_gateway_status | **18/18 PASS** |

### watchdog 三红＝ANCHOR 对拍定性＝**零新红**
- 本窗首跑 65/5、复跑 67/3——红名集不稳定＝时序/环境族征兆；
- **ANCHOR worktree（`0157dea`＝刀一前笔）同款现跑＝67/3·同三枚红**（`down port detected -> fake service relaunched`／`wake flag triggers fast relaunch`／`ledger fake survived the whole engine-guard test`）＝红在载荷前已在＝**非刀一引入＝零新红成立**；
- worktree 用后即清（`git worktree remove --force` 已执行·`git worktree list` 零残留直证）。

---

## 席位纪律行

- 判词归签字席：本件＝刀一 G 格**验收结论输入件**（两型成物＝现网取证工件节＋本席人类亲读逐值）；票级终判／签链／收口（登记件＋DECISIONS＋MANIFEST＋commit）归主理＋对应签字席＝本席不自写自判＝本件落盘**不 commit**。
- 写域＝本席唯一授权写入＝本判词件（`.collab/audits/`）＋`.scratch/TK-UNIGW-TERMDOM-N4/` 夹具（gitignored）；**零代码／零 config／零票面触改／不 commit**；对 8080／看护／comfy 腿只读（合法最小面＝G-1 可达性 POST 三枚：free/interrupt 空 body 于空载 no-op 语义＋prompt 缺图 400 不落任务；LLM 一枚最小补全）＝零生产进程触。
- 禁检索自救申报＝上下文＝任务内自包含件＋票面/申报件/码面现读＋受控查证工序步（路由册面值现读＝验收本意）；未自行检索补上下文。
- 同席多实例＝当轮未见（若见＝立即停手上报沿席位守则）。
- 哈希链＝本件 sha256＝落盘实算（值随投递消息报＝链尾当轮以实算为准）；上游链参照＝票面件 sha `928b8d18…`＋刀一 commit `cff7c69`＋登记笔 `d41bc69`。
- 临时工作物落位＝仓根 `.scratch/TK-UNIGW-TERMDOM-N4/`＝证物链留册候收口窗处置；ANCHOR worktree 已即建即清。

（QA-NODE4-TK-UNIGW-TERMDOM·完）

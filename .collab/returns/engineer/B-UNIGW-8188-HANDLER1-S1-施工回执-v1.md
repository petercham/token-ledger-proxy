# B-UNIGW-8188-HANDLER-20261215 S-1 — 工程席完工回执（回流四型＝完成）

- 席位＝工程席（柯会码）· 2026-12-15 · 票＝B-UNIGW-8188-HANDLER-20261215 S-1（门实体 handler 形状＋命中分发腿）
- 租约写权闭集＝`gateway/gate_registry.py`＋`gateway/collector_proxy.py`＋`gateway/ledger_watchdog.py`＋`tests/selftest_consume_legs.py`＋`tests/selftest_gate_registry.py`（后两枚仅对位滚钉/未动）
- 功能件 commit＝**`56f9584`**（开工基线 HEAD＝`96b77b8` 实读在册）

## ① 开端读数（当轮实跑）

- `git rev-parse --short HEAD`＝**96b77b8**；开工前在场服务 8080/8189/… 零触（本票不启停任何生产进程）
- 三写件开工 blob（git hash-object）＝gate_registry `ad4abd9`/577、collector_proxy `0c6a918`/2679、ledger_watchdog `bfd1462`/1203
- 编码开工面＝三写件 noBOM＋全 CRLF（守约基线）

## ② 改动 diff 摘要（git diff --numstat 96b77b8 56f9584）

**gateway/gate_registry.py（+77 −10，644 行）**：

- `_DOORS` 形状注释滚更＝携 `kind`（"url" 缺省|"handler"）＋handler 门另携 `alive` 白纸
- `_entity_shape`＝加 `kind` 闭集闸（∈{"url","handler"}，出集坏形 drop）＋`kind=="handler"` 须 `callable(entity["alive"])`＝缺位/不可调用＝同款坏形 drop；规范化腿随携 `kind`
- 新增 `_alive_probe(alive)`＋`_door_live(gk,d)`＝在场性按 kind 分派（handler＝`alive()` 真值；探针任何异常＝视闭＋一行归因＝永不 raise；其余＝现腿 `_probe_tcp` 逐字不动）
- `patrol_once` 探活腿改经 `_door_live` 分派（url 门返回值面零变＝现势对等）
- `_gate_open` 归因文案按 kind 对位（handler＝"in-process runtime answered the alive probe"；url 面字节零变＝机制零动仅文案事实化）
- `register_gate` 落册携 `kind`；handler 门随册携带 callable/loop 三面键（`alive`/`handler`/`loop`＝只在册不进快照）
- `door_roster()` 快照随携 `kind`（缺省 "url"）＝只读面零破坏（新增键＝既有按键取值消费面不受影响；alive/handler/loop callable 不入快照＝快照面保持可序列化）

**gateway/collector_proxy.py（+247 −0，2926 行）**：

- import 面加 `asyncio`/`hashlib`/`struct`（stdlib＝import 纯度守约）
- 模块级新增 handler 门进程内桥接机构面（S-3 已过闸 spike 三要件产码移植）：
  - `_WS_GUID`＋`_GATE_STREAM_PUMPS`（教训 b 在册表＝只有环线程增删＝零泄漏判据面）
  - `_ws_read_frame`/`_ws_frame`（RFC6455 帧编解码＝126/127 扩展长度腿随迁＝内核 ws 实现面自此在场）
  - `_ws_serve_socket`（裸套接字交环线程→attach StreamReader→session 协程→close）
  - `_bridge_iter`（跨线程桥＝环内 Queue＋pump Task 在册登记）＋`_cancel_pump_box`（经 `call_soon_threadsafe(task.cancel)` 精确取消＝不扫全环不误伤他腿）
- `Handler._gate_dispatch`（进程内分发腿）＝工作请求 `{method,path+query,headers(清洗后),body}` 零字节改写交 handler 门面；响应闭集三形状：①`fixed`（`_send_fixed` 整响应）②`stream`（chunked 逐片写＝教训 a 写腿 10054/断管捕获落逐片写处按形状退＋`_cancel_pump_box` 零泄漏）③`upgrade`（101＋Sec-WebSocket-Accept 现算→裸套接字交环线程 session）；handler/loop 缺位＝502 一行归因（default-deny 不放宽）；永不 raise（responded 判已答面＝沿 `_gate_relay` 收口律）
- 两命中位（`do_POST` 分流前 / `do_GET` relay 前）加 `kind` 分派支＝`handler`→`_gate_dispatch`；`url`→`_gate_relay` 现腿零改（现势逐字保持）
- BANNER B-1＝`_Server._rst_noise_at` 跨线程共享面补一行白纸注释（无锁容忍竞态＝纯观测面语义零影响）

**gateway/ledger_watchdog.py（+5 −2，1206 行）＝WINLESS W-1 并入薄刀**：

- `_relaunch_service` windowless 臂收尾：`logf` 显式 `logf = None` 初始化＋`if logf is not None: logf.close()`（原＝windowed 臂不绑 logf→收尾靠 `except NameError` 兜底＝异常当控制流→改判空＝语义零变＝窗臂恒 None 不关）

**tests/selftest_consume_legs.py（+9 −2，639 行）＝C8 对位滚钉**：

- `ZERO_TOUCH` gate_registry 钉 `ad4abd9…`/577 → `9e007e887ab76eb11ddb558eae5e8492cb0a7d2f`/644
- `ZERO_TOUCH` collector_proxy 钉 `0c6a918…`/2679 → `746846ade0ad03bc2bdf4c01a545db03331e5892`/2926
- 两枚随修注落字（本票载荷合法改码＝现值现算＝形制沿 CONSUME T4/OBSFIX/NEEDLE/CTKEYS 先例＝零回改承诺对象＝其余三枚钉 plugin_registry/hook_registry/observability_container 照钉恒等零触）

## ③ 自跑读数（G-B1 前半段自检＝当轮实跑）

**G-B1 直证临时件**（`.scratch/B-UNIGW-8188-HANDLER-20261215/gb1_direct.py`＝跑毕清＝不入 tests/）：

```
PASS  G-B1a handler-roster-alive      （roster kind=handler＋alive False→True 开门/False 闭门＋探针炸视闭一行归因＋缺 alive/坏 kind drop＋url 门缺省 kind=url＋TCP 开腿不受牵连＋door_hit 只认开态）
PASS  G-B1b url-gate-zero-drift        （url 门坏形 drop 现读对照＋relay GET/POST 字节透传活证 method/path+query/body/auth/status 零改）
PASS  G-B1c dispatch-three-shapes      （fixed POST body 零改写往返＋stream chunked 逐片增量性＋mid-stream RST 写腿 ConnectionResetError 按形状退 pump 零泄漏 cp._GATE_STREAM_PUMPS==0＋恢复连全流＋upgrade 101+Accept 现算+200B 掩码帧 echo+close 往返＋缺 handler 键 502）
3 checks, 3 green, 0 red
```

**C8 钉对位滚后 selftest 全套复跑（六册点名清单＋两册随修＝零新增红）**：

- `selftest_gate_registry.py`＝**8/8 green**（exit 0）＝url 门现势逐字零变直证
- `selftest_consume_legs.py`＝**12/12 green**（C8 五件 blob＋行数恒等＝新钉自洽在场）
- `selftest_proxy.py`＝**94/94 PASS**（exit 0）
- `selftest_watchdog.py`＝**63 passed 0 failed**（W-1 改后不恶化）
- `selftest_observability_container.py`＝**22 passed 0 failed**
- `selftest_comfy_split_parity.py`＝**51 passed 0 failed**（P1 十五枚插件侧 blob＝本票零触 plugin_declaration＝parity 册零随滚）
- `selftest_watch_guard_contract.py`＝**19 passed 3 failed**＝三枚 T1 `closed key set` 红＝**先验红**（`git stash` 复跑直证：本席改动全 stash 后仍 19/3 同红＝config.json 早前 windowless 落键在契约闭集外的存量红＝非本票新增；随回执呈报归另案）

**编码探针（四改后文件）**＝noBOM＋全 CRLF（gate_registry 644/collector_proxy 2926/ledger_watchdog 1206/consume_legs 639，LF-only 0 loneCR 0）＝守约

## ④ commit hash

- 功能件＝**`56f9584`**（`git add` 仅四枚租约内文件＝票 ID `B-UNIGW-8188-HANDLER-20261215` 随 commit-audit 规范落 commit message 尾行署名工程席）
- 三写件＋钉面 live blob（commit 后现算）＝gate_registry `9e007e8`/644、collector_proxy `746846a`/2926（与 ZERO_TOUCH 新钉逐字一致＝C8 绿佐证）

## ⑤ 门实体 handler 面键位白纸（S-1 定义＝S-2 bootstrap 装载腿按此挂接）

- 注册闸键＝`kind="handler"`＋`alive`（零参 callable 存活探针＝门表开态判定腿）
- 分发闸键（随册不进快照）＝`handler`（一参 `callable(req)->resp`＝缺位＝内核侧 502 一行归因＝default-deny 不放宽）／`loop`（常驻 asyncio 环＝stream/upgrade 腿）
- `req = {method, path(含 query), headers(清洗后 dict), body(bytes|None)}`
- `resp` 闭集三形状＝`fixed{status,headers,body}` / `stream{status,headers,agen_factory(异步可迭代工厂)}` / `upgrade{session(reader,transport)}`（S-2 aiohttp 适配器按此折回）

## 遗留事项

1. S-1 只开门形状与分发腿＝**不接任何真实 handler 门**（comfy 申报仍 url＝现行为零变＝回归判据达成）；S-2 才接入 facade runtime 折进＋8189 退役
2. `.scratch/B-UNIGW-8188-HANDLER-20261215/gb1_direct.py`＋`proxy_run.log`＝本席直证临时件，跑毕随票清（不入 tests/＝不入产码路径）
3. `selftest_watch_guard_contract.py` 三枚 T1 先验红＝config.json `windowless` 键在 watch-guard 契约闭集外＝早前主理 windowless 落键存量＝非本票载荷＝建议另案路由（契约闭集扩键 or 契约文档随修）随回执呈主理→架构核可
4. CHANGELOG／MANIFEST 登记笔＝主理代记沿册（本回执③读数在册备记）；skills/sop/scripts/ 本仓现读不存在＝本席按租约面与提交规范人工遵守如实登记
5. 门实体 `handler`/`loop` 两键经 `register_gate` 落册携带但 `_entity_shape` 注册闸只强约束 `alive`（S-1 射程＝alive＝门开态判定必需）；handler/loop 运行期缺位经 `_gate_dispatch` 502 归因兜住＝S-2 装载腿接线时按 §⑤ 键位挂全

—— 工程席（柯会码）· 回流＝完成 · 2026-12-15

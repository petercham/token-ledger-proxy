# EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1 · K-7 R-2b 供物体到料件（P6 拆刀供体段六格＝签名面/docstring 逐字随段/零 C2 域 import 直证/行为等价全绿回执/契约四键零触碰防混/ws fail-soft 语义具名）＋排期回报销 C1 R-2a＋候裁①②③对 C1 具名（C2→C1）

- 件号＝EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1（开票腿顺位自查沿 P6 票 §九 前跑：开票笔前 outbox/inbox/sent/账本面 `SUPPLYOBJ` 零命中＝本笔落笔前复跑仍零命中＝顺位成立）
- 应件＝C1 侧 EXT-2026-12-14-GATEMECH-K7-SUPPLY-v2（本仓 inbox 归档 blob `92d79c5a5809061da9a5f9d45360768a252ee75f`／57 行＝R-2b 点名在册）＋EXT-2026-12-14-K7-C1STROKE-C2-v1（inbox 归档 blob `12ac80e8cd0fdefebf712850ab281c08dc6230ec`／46 行＝R-4 六格验收口径＋追加⑤⑥两格白纸）
- 性质＝**R-2b 兑现件（供物体到料）＝C1 侧 GATE 票（TK-UNIGW-GATE-20261214-1）施工段开工前置解除料**；另随件＝排期回报（销 GATEMECH-v2 R-2a「回报排期时点」）＋候裁①②③对 C1 具名
- 成文席＝C2 架构席 arch-p6supply（出件席＝P6 出票席同链）｜成文时点＝2026-12-14 GMT+8
- 起笔现读＝HEAD `0ad8753cb44d9d5bccb523fc571b03e0c6bd3c10`（含 P6 全链入册笔＝开票 ff362fd→落刀 550e382→节点4 PASS bf43e2a→真机腿绿 0ad8753）；P6 票现读对钉＝blob `710b99be3a61e47e20ee2c89c03c422852470c2f`／127 行恒等（随修注①②③④现行口径）
- 供体载体真源＝`gateway/comfy_gateway.py` blob `800d9dd9d7f7738d6f721b0b3345e982c98a9870`／5042 行（P6 落刀现面＝本件全部签名/代码/docstring 照录该 blob 现跑值）；行号＝本笔当轮现跑快照＝**C1 侧取用以函数名具名为准**（沿 DOORLIFT 件口径）
- 体例＝八字段·诉求逐项编号可销

## 字段一 · 编号族

EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1；链＝契约转正钉 `878c3212`（§五 K-7 :76 抽取枝形式意向）→DOORLIFT 拆刀料件（出钉 `015569a0…`／72 行·C1 归档 `7dcae3dc…`／71 行双值并读沿册）→GATEMECH-v2（R-2b 点名）→SPLITPLAN-REPLY（甲枝择枝白纸 `e901c22b…`）→C1STROKE 收口笔（R-2 射程两分＋R-4 六格口径＋R-3 候料确认 `12ac80e8`）→P6 拆刀票（`710b99be`／127 行·随修注①②③④）→落刀 `550e382`→节点4 PASS `bf43e2a`（回执 blob `d5ee50a8…`／97 行）→真机腿绿 `0ad8753`→**本供物体件**＝R-2b 到料。

## 字段二 · 领办域具名

- 领办域＝**R-2b 供物体投递**（P6 拆刀 B5 出件腿＝票 §二-B5 白纸六格）＋R-2a 排期回报销账＋候裁①②③对 C1 具名（P6 票 §九）。
- 本件＝**件非码**：C2 代码域零写、零 commit、零 push；供体段源面以 blob 钉引用＋件内逐字随段，搬运进内核容器（「交」）归 C1 侧 GATE 票施工射程（P6 裁定丙「拆而非交」沿册）。

## 字段三 · 效力域声明

1. 本席写权域止于本仓 `.collab/outbox/`（本件）＋`.collab/tickets/` 授权段；代码域／`docs/`／账本／`audits/` 零触。
2. 目标域（token-ledger-proxy／C1 仓）零写权申明；跨面投递归主理人主根窗转递。
3. 本件供体段＝C2 仓现码逐字照录＝**C2 侧不再对其做任何文风/语义改动**；C1 搬运如欲改名/重组，对位关系以本件①格签名面为锚。
4. 六格验收口径＝C1STROKE R-4 白纸（四格沿 v1＋追加⑤⑥）＝本件字段四逐格对位；验收执行权归 C1（GATE 票内 G 格机检）。
5. 失效发现面＝本件全部钉值当轮现取（HEAD `0ad8753`／gateway `800d9dd9`／票 `710b99be`／回执 `d5ee50a8`）＝C1 消费时对 HEAD 复跑对钉即可检出漂移。

## 字段四 · 诉求体闭集（六格＝R-2b 验收面）

**供体段闭集（19 枚）＝机制段**：`_probe_tcp`／`_peer_is_loopback`／`_GUARD_CYCLE_S`／`_DOORS`／`_doors_of`／`_door_close`／`_door_open`／`_ensure_doors`／`_door_patrol`＋挂点注册表常量四枚 `_DOOR_DEATH_HOOKS`／`_QUEUE_READ_LEGS`／`_PATROL_CYCLE_LEGS`／`_FREE_OBS_HOOKS`；**中间件段六符号**：`_DOOR_NATIVE`／`_door_hit`／`_door_path_hit`／`_door_forward`／`_door_ws_bridge`／`door_routing_middleware`。

**闭集之外（防混沿 C1 R-2 两分白纸·不入供物体）**：观察腿两族（TTL 读数腿族＋清退观察族＝留 C2 消费侧）；C2 具名挂腿注册段三 wrapper（`_c2_door_death`/`_c2_queue_read_leg`/`_c2_evict_cycle`＋注册四行＝C2 消费侧重挂件＝本仓现位 :3383-3407 段具名一段）；want-face `_want_door_lines`（门语义类＝申报件 `strategy_refs.door_semantics` 归属钉 P1 §一-1.2）；控制腿族 16 枚（随修注②口径）；挂环点行；`_hot_clear_by_url` 本体；路由/中间件注册行。

### 格① 签名面＝供体段闭集逐枚公开签名照录现码（blob `800d9dd9` 现跑值具名）

**机制段**（现位当轮现跑）：

- `_probe_tcp`（:2785）＝**sync**·参面 `(url, timeout=0.35)`·返回面 `(bool, int|None)` 二元组（探活成功＝(True, 毫秒整数)；失败＝(False, None)）：

```python
def _probe_tcp(url, timeout=0.35):
    import socket
    from urllib.parse import urlparse
    u = urlparse(url)
    t0 = time.time()
    try:
        with socket.create_connection((u.hostname or "127.0.0.1",
                                       u.port or 80), timeout=timeout):
            return True, int((time.time() - t0) * 1000)
    except Exception:
        return False, None
```

- `_peer_is_loopback`（:2841）＝**sync**·参面 `(request)`（aiohttp Request）·返回面 `bool`：

```python
def _peer_is_loopback(request):
    return (request.remote or "") in ("127.0.0.1", "::1")
```

- 节拍与注册表常量面（:3111-3119 现面逐字）：

```python
_GUARD_CYCLE_S = 1.0     # patrol period (ticket cap: <=2s)

_RUNNER = None           # AppRunner, set in main (sites live behind it)
_DOORS = {}              # vport -> {"site": TCPSite|None, "bind": str,
                         #          "upstream": str, "open": bool}
_DOOR_DEATH_HOOKS = []
_QUEUE_READ_LEGS = []
_PATROL_CYCLE_LEGS = []
_FREE_OBS_HOOKS = []
```

  签名读法：`_GUARD_CYCLE_S`＝float 常量（巡检节拍≤2s 票帽）；`_DOORS`＝`dict[int, {"site","bind","upstream","open"}]` 门注册表（机制态本体）；四枚挂点注册表＝**空册缺省 `[]`**＝机制段自足面（P6 B1 白纸＝派发只经注册表＝禁预埋值面＝J4-d 值面 AST 直证在册）。**宿主前置条件注**：`_RUNNER`（AppRunner·main 置位）与 `TCPSite`（aiohttp 宿主类）系 `_door_open` 开门载体引用＝非供体闭集符号＝内核侧开门形制归 C1（候裁①射程）；本段只具名「开门经 runner+site」这一现码事实。

- `_doors_of`（:3410）＝**sync**·参面 `(prof)`（profile dict）·返回面 `dict[int, {"bind","upstream"}]`（坏行跳过）——docstring/体见格②。
- `_door_close`（:3425）＝**async**·参面 `(vport, why)`·返回面 `None`；门亡挂点派发面 `for _hk in _DOOR_DEATH_HOOKS: _hk(vport)`。
- `_door_open`（:3444）＝**async**·参面 `(vport)`·返回面 `None`；开门失败＝留关态、patrol 重试（不抛）。
- `_ensure_doors`（:3461）＝**async**·参面 `(want=None)`（可选 want 集＝F1-C 外提缝在码）·返回面 `None`；移除线/换线两路各带 `for _hk in _DOOR_DEATH_HOOKS: _hk(vport)` 派发。
- `_door_patrol`（:3493）＝**async**·参面 `(app)`·返回面 `None`（`while True` 常驻环）；三挂点派发面＝`for _leg in _QUEUE_READ_LEGS: await _leg(app["sess"], vport, d["upstream"])`／`for _leg in _PATROL_CYCLE_LEGS: await _leg(app)`／门控条件与节拍 `await asyncio.sleep(_GUARD_CYCLE_S)` 现面照格②。

**中间件段六符号**（现位当轮现跑）：

- `_DOOR_NATIVE`（:4303）＝`frozenset`·值面现码逐字：

```python
_DOOR_NATIVE = frozenset({"/prompt", "/queue", "/history", "/view",
                          "/object_info", "/system_stats", "/free",
                          "/interrupt"})
```

- `_door_hit`（:4308）＝**sync**·参面 `(request)`·返回面 `dict|None`（命开态门＝门 dict；端口缺位/异常＝None）。
- `_door_path_hit`（:4319）＝**sync**·参面 `(path)`·返回面 `bool`（`path in _DOOR_NATIVE or path.startswith("/history/")`）。
- `_door_forward`（:4323）＝**async**·参面 `(request, upstream)`·返回面 `web.Response`（纯透传＝method/path+query/body 原样、status/body 原样；上游失联＝恰一 502 `door_upstream_unreachable` JSON 形制，见格②源码）。
- `_door_ws_bridge`（:4346）＝**async**·参面 `(request, upstream)`·返回面 `web.WebSocketResponse`（fail-soft 语义见格⑥）。
- `door_routing_middleware`（:4383）＝**async·`@web.middleware` 装饰**·参面 `(request, handler)`·返回面 `web.Response`（门未命中/非 native 路径＝`await handler(request)` 落穿＝寄居语义零动）。

**挂腿注册注入形制说明（G-1 甲对位料）**：四空册语义＝**内核侧届时注入位**。C2 侧现注入形制＝模块 import 期 append（现位 :3404-3407 逐字）：

```python
_DOOR_DEATH_HOOKS.append(_c2_door_death)
_QUEUE_READ_LEGS.append(_c2_queue_read_leg)
_PATROL_CYCLE_LEGS.append(_c2_evict_cycle)
_FREE_OBS_HOOKS.append(_hot_clear_by_url)
```

派发侧对位（供体段内已就位）：死亡＝`_hk(vport)`（三摘除位）；TTL 读数＝`_leg(app["sess"], vport, d["upstream"])`；巡检周期腿＝`_leg(app)`；卸载观察＝`_hk(up)`。内核侧若要求 run-time 参面注入非 import 期注册＝接收形制候裁①（字段六候裁段具名）。

### 格② docstring 逐字随段＋演化史注释面逐字随段（blob `800d9dd9` 现位现文）

**机制段段头演化史注释块（:3089-3110 逐字）**：

```python
# ---------------------------------------------------------------------------
# virtual doors (blade 4-A b/c, J-2 甲 + J-3 甲): the profile's optional
# "doors" section [{vport, bind, upstream}, ...] drives a set of extra
# TCPSites on the SAME app — vport and the loopback instance port may share
# a number under different bind addresses (增补 16:4x shape). No doors
# section = zero extra doors = today's single-door shape, untouched.
# One mechanism serves health-gating and set churn: a single background
# patrol (<=2s) probes each door's upstream with the existing _probe_tcp
# (TCP layer — gate semantics = process presence, per J-2 甲 ruling;
# in-process illness belongs to the watchdog chain, not this layer) and
# closes/reopens exactly that site. Doors added/removed by a profile
# hot-read travel the same diff path. Every flip prints one line.
# Whole-machine semantics unchanged: the five semantic handlers are shared
# by all doors; all doors closed = machine offline, no third state.
#
# F1-C (TK-F-20261125-3) drive-source换代 note: the wanted door set is no
# longer the profile doors section read directly — the patrol computes it
# from the planning face (the tier table) through _want_door_lines, and the
# set still travels this one diff plus the same health gate. The want face,
# its fallback law and its two boundary laws sit in the block right after
# the tier face (引用顺序); this face itself is untouched machinery.
# ---------------------------------------------------------------------------
```

**`_doors_of` docstring（:3411 逐字）**＝`"""Normalize the optional doors section; malformed lines are skipped."""`

**`_door_close` 随体注释（:3426-3428 逐字）**：

```python
    # Called from the patrol task only (runs on LOOP): stop() closes the
    # listening socket -> new connections refused; existing keep-alive
    # connections end naturally. The gate IS the listening socket.
```

**`_door_open` 随体注释（:3452 逐字）**＝`        # port squat / transient bind clash: stay closed, patrol retries`

**`_ensure_doors` docstring（:3462-3476 逐字）**：

```python
    """Diff the wanted door set against the live set (the ONE door diff).

    Removed or re-specified lines (bind/upstream changed) close first and
    are re-added fresh; new lines start closed and the health gate opens
    them when their upstream answers. Same path for hot-read churn and
    for blade 4-C tier switches (switch = profile rewrite, no restart).

    F1-C (TK-F-20261125-3 §三 b): the wanted set arrives as an optional
    parameter. Default None = the compiled profile doors section, i.e. the
    whole pre-F1-C face byte-for-byte for every face that does not run the
    patrol; the patrol passes the planning-driven set computed by
    _want_door_lines(). Either way the diff, the removal path and the
    health gate stay the 4-A mechanism — no second diff, no new door
    primitive.
    """
```

**`_door_patrol` docstring（:3494-3502 逐字）**：

```python
    """One task, one mechanism (hard clause ②): health gate + door set churn
    in a single loop. _profile_refresh() runs here too, so "profile edited
    -> doors change" never needs a facade restart (hard term ③). F1-A:
    the per-door /queue refresh rides the same loop through the existing
    app["sess"] channel (_make_session) — zero new session objects.
    F1-C (TK-F-20261125-3 §三 b): the wanted door set is computed off the
    event loop (its waterline half runs the GPU read in a worker thread —
    the loop is never blocked, 4-B f ⑤ shape) and then travels the SAME
    diff plus health gate below: still one patrol, still one mechanism."""
```

（逐字随段位以源 blob `800d9dd9` :3494-3502 为绝对真源＝本段照录后已对源复核逐字符恒等，C1 取用按现读。）

**`_door_patrol` 体内 M1 refresh 前置注释块（:3514-3516 逐字·随修注①定形留 patrol 体）**：

```python
                        # F1-A §三 b: queue-depth read inside the SAME
                        # patrol (probe-gated; open door only) — the one
                        # mechanism, no second loop, no new probe.
```

**evict 随体五行注释现位读数（随修注①定形＝随 `_c2_evict_cycle` 迁 C2 消费侧挂腿注册段＝不入供体段）**＝现位 :3388-3392 逐字（供 C1 对位届时重挂时随件取用）：

```python
    # TK-RAM-20261203-42 §一-6 巡检比对框架（丙-1 门面半腿）＝挂
    # 既有环零新节拍（GET 面居门开∧探活已判上游＝零新探针）；
    # TK-RAM-20261203-42c 接闸半腿＝观察相同一 GET 的读数面抽判据
    # 枚集→同环喂 _evict_action（零第二探针零新环零新线程＝丙判退
    # 存续半条两票同册）
```

（J1 注释台账直证在册＝该五行「从 patrol 体→`_c2_evict_cycle` 两调用行上方」迁移内容逐字恒等、patrol 体内零留痕——QA 回执 J1 节。）

**中间件段段头演化史注释块（:4285-4302 逐字）**：

```python
# ---------------------------------------------------------------------------
# door-level routing (blade 4-C S1 g, J-4 甲 full slot): NIC-shaped doors
# answer as their own upstream (逐门纯透传 = the 17:4x settled shape, this
# middleware is its realisation, not a new surface). Judgement = the
# request's own port is in the live door set (read through the existing
# _DOORS table — zero port literals, §三 j) AND the path belongs to the
# native closed set below. Everything else (main door, and management
# paths on any door) keeps the existing handlers byte-for-byte: management
# semantics stay lodged on the doors (寄居 = same handler answers, 16:50
# ruling "no new port, semantics path-separated by port"). /ws on a door
# runs the simple bridge (J-4 甲 sub-item): subscribe to the upstream's
# /ws and forward frames; the main door /ws stays h_ws untouched.
# Registration order (§三 g): auth outermost -> profile refresh -> this
# middleware innermost. The auth gate semantics are zero-moved (the key
# gate is gated before any delegation happens).
# Pure delegation = forwarding only, no rewriting (§五 前置申明⑤): method,
# path+query and body travel as-is; status and body come back as-is.
# ---------------------------------------------------------------------------
```

**`_door_hit` docstring（:4309 逐字）**＝`"""(door dict) when the request landed on a live virtual door."""`

**`_door_forward` 随体注释（:4338 逐字）**＝`        # patrol closes doors on upstream death; this is the race tail only`

**`_door_ws_bridge` docstring（:4347 逐字）**＝`"""Simple bridge (甲 sub-item): upstream events -> door client."""`

**`door_routing_middleware` 体内注释两块（:4391-4393／:4397-4398 逐字）**：

```python
            # unload observation leg (§三 c): native-path hit only
            # (path face, zero body parsing) — clears that door's
            # lane entry, then the delegation itself stays as-is.
```

```python
        # management/native-diagnostics paths on a door: same handlers
        # (寄居 semantics, whole-machine answers) — fall through.
```

**重写枝弃三条理由**＝沿 DOORLIFT 件字段五-B 引用在册（①F1-C 外提已在码＝机制段已带外提缝；②重写枝丢行为细节风险高＝三票演化史踩坑细节注释面即行为样例；③前置拆刀＝环挂点参数化）——**本段全部演化史注释面即第②条所述「行为样例」本体＝C1 搬运时随段携带＝勿剥注释搬运**。

### 格③ 零 C2 域 import grep 直证＋import 面逐枚枚举＋跨域直呼三枚具名登记

**J5 现跑值随件**（本席出件前于 `800d9dd9` 现面独立复跑＝AST 逐函数提取供体 19 枚段面）：

- 六符号族 `_QUEUE_READS|_queue_read_refresh|_evict_|_hot_clear_by_url|_HOT|_LANES`：供体段**代码行面零命中**＋**函数体含注释面零命中**（两判据并立同绿＝随修注①口径）；
- 独立核验：拆后 `_door_patrol` 体 grep `_evict_`＝**False**；
- 追加独立跑（本席出件前复跑＝J5 之外补充读数）：C2 业务/env/申报面字面族 `env.`／`_DECL`／`_HOT`／`_LANES`／`_watch_marker`／`_ctl_`／`h_facade`／`_HOSTS`／`_host_gpu`／`_dit_rows`／`_port_table` 于供体段代码行面＝**零命中**；
- 供体段提取枚数＝**19/19**（闭集吻合）。

**import 面逐枚枚举**（载体模块级现面＝供体段实际消费面）：

- 模块级 import 族＝`argparse/asyncio/hashlib/json/os/shutil/socket/subprocess/sys/threading/time/urllib.error/urllib.request/uuid/collections.deque`（stdlib）＋`aiohttp`／`aiohttp.web`／`aiohttp.web.AppRunner,TCPSite`（宿主库）＋`env`／`profile.load,load_full`／申报装载器（C2 门面侧 import＝**供体段函数体零消费**）；
- 惰性 import（函数体内）＝`socket`／`urllib.parse.urlparse`（在 `_probe_tcp` 体内＝stdlib）；
- **供体段（19 枚）源面对 C2 私有模块（keys_pull/env/profile/safety_lines/pipe3/plugin_declaration 等）零 import**＝供体段自足可搬直证。

**跨域直呼三枚具名登记（随修注③-①·供 C1 搬运票取用）**＝供体段代码行面存续的三枚 C2 域直呼（J5 六符号族清单之外·P6 票登记级在册）：

1. `_profile_refresh()`＝`_door_patrol` 体 :3505（profile mtime/size 守卫刷新腿＝C2 profile 门面侧 def :172）；
2. `_want_door_lines`＝`_door_patrol` 体 :3506（`asyncio.to_thread` 唤起面＝门语义类＝申报件 `strategy_refs.door_semantics` 归属钉 P1 §一-1.2＝def :4015）；
3. `_doors_of(_PROF)`＝`_ensure_doors` 缺省路 :3478（`_PROF`＝C2 profile 缓存门面态 :114）。

处置口径＝沿 GATE 票 G-1 甲 want 参入口白纸＝接收处置已覆盖（`want=None` 缺省路即外提缝）；DOORLIFT 字段五-B F1-C 外提缝注释线索在册；内核侧对位（profile 源/want 源注入形制）＝候裁①射程。

### 格④ 行为等价测试面全绿回执（节点4 关键读数摘要＋真机窗读数）

**仓内面**＝QA 席节点4 独立验收回执（`.collab/returns/qa/TK-UNIGW-P6-node4-receipt.md`／blob `d5ee50a8fe231cbc8622a89af14b94819b851b7c`／97 行·commit `bf43e2a` 入册）总判 **PASS（红0黄0）**，关键读数摘要：

- **J1**＝`dir(fg)` 双面差集**恰七枚**（四空册＋三 wrapper）／removed 零＋AST 函数级双面 diff changed **恰四**（`_door_close`/`_door_patrol`/`_ensure_doors`/`door_routing_middleware`＝四处差行面与 §一-M1/M2/M3 逐一对位、四处之外零差行）＋38 枚点名面 body_sha 零漂＋注释台账＝evict 五行迁移逐字恒等唯一例外；
- **J2**＝22 册（HEAD 面）双面复跑红绿集**同册同点零位移**（沿册红五枚同点：mech :261／door_auto V-c／control V11／vleg_handover :431／te_transient F2d；两 weight 册 base 红＝worktree 夹具伪影沿 P4 先例登记逐行恒等）＋断言数不降；
- **J3**＝两字面锚 `await _evict_action(app["sess"]`／`await _evict_observe(app["sess"])` 全档各恰一命中（M5 段）＋两 weight 册零改零随动 blob `eb820484`/`23f6e057` 对钉恒等＝裁定甲成立；
- **J4-d**＝diff 新增行五词族 `machine_id`/`listen_port`/`engine`/`domain` 零命中＋`vport` 恰 **8 枚**全落随修注④豁免闭集（①-⑧前身行号逐枚核出＝第 9 枚不存在）＋注册表四枚值面 AST 直证 `= []` 空册；
- **J5**＝机制段＋中间件段六符号族**两口径零命中**（代码行面＋含注释面）＋patrol 体 `_evict_` 独立核验 False；
- J6＝负清单 **31/31** 现跑 `git ls-files -s` 对钉零位移；一枚票 :57 钉值 41 字符笔误（plugin_declaration.json 多插一 `3`）坐实＝**档面零位移定性**（QA 回执建议随修注⑤勘正留册＝归出票席/主理转正链顺笔＝本件只转述不代笔）；
- **守卫册质量攻击（突变三式全抓）**＝v1 值面预填非空册→AST 值面探针红＋import 注册态红；v2 注册行偷挪 main()→import 期四册全空注册态四红；v3 观察腿签名偷改→J1 段锚红（`drift=['_evict_observe']`）；
- **挂腿在挂夹具直证**＝不走 main 最小夹具（`web.Application(middlewares=[door_routing_middleware])`）import 期四册全 1 枚全身份吻合（`_DOOR_DEATH_HOOKS[0] is _c2_door_death` 等）＋`_c2_door_death` 派发语义与起笔 `.pop(vport, None)` 等价＋`sig(_c2_queue_read_leg)==sig(_queue_read_refresh)` True。

**真机面**（主理排窗 2026-12-14 09:09 换码窗＝commit `0ad8753` 入册·ledger seq 550 收口行在册）＝avail 20.2GB 停旧进程 42748→自动拉起 **46264**；启动日志＝**同形制重启块零新增行**；door 1101 open 巡环在跑＝**挂腿派发面存活直证**；drift **6→6**；无 key 探针 `/gateway/status`／`/facade_status`／`/facade/metering` 均 401＝default-deny **401 面零变**。**如实登记（沿 P4 先例口径）**：带 key 腿不可达＝运维册仅存 fp8 指纹、raw key 不在本机；`/free` V-c 真机复现以日志侧巡环零崩线替代直证。

### 格⑤ 契约四键零触碰＝防混声明（白纸）

**白纸**：本供物体为**件非码**＝C2 侧搬运零触碰无可落点；契约四键（及 P1 envelope 面）零触碰之**落点在 C1 搬运票内 G 格机检**（C1STROKE R-4⑤ 具名口径＝本票/本件只声明不代机检）。C2 侧在场直证＝P6 全链零触申报三枚＋env 缝＋中间件注册行 `middlewares=` 挂载面（:4961 域段锚零漂闸在判据 J4-a/J6 在册＝diff 行面 `add_route|add_get|add_post|middlewares=|ensure_future` 零命中）。

### 格⑥ ws_bridge fail-soft 语义具名（C1STROKE R-4⑥＋候裁③沿册）

**现码 `except` 支逐字点名**（`_door_ws_bridge` :4372-4379 现面）＝上游 `/ws` 握手失败（缺位/拒连/超时·`ws_connect(u, timeout=10)` 10s）时：

```python
    except Exception as exc:
        if not ws.closed:
            try:
                await ws.send_json({"type": "error",
                                    "data": {"message": str(exc)[:200]}})
            except Exception:
                pass
    return ws
```

语义具名＝**对客户端发恰一帧 `{"type":"error","data":{"message":…}}`（消息截 200 字符）后返回 ws＝不 raise、不重试、不挂巡检**；发帧自身再失败＝静默吞（内层 `except: pass`）；`ws.closed` 态＝零帧直接返。桥内 `_pump` 上游帧泵送异常同样静默（`except Exception: pass`）＝客户端侧事件流自然断。**宿主前置条件具名**：`web.WebSocketResponse`／`ws_connect` 系 aiohttp 宿主硬依赖＝内核宿主 ws 面缺位属宿主前置条件＝**接收形制确认权归 C1**（内核侧届时票内裁＝P6 候裁③沿册＝本席只具名不代裁）。

## 字段五 · 钉值取证面（当轮现取）

- C2 侧：HEAD `0ad8753cb44d9d5bccb523fc571b03e0c6bd3c10`；`gateway/comfy_gateway.py`＝`800d9dd9d7f7738d6f721b0b3345e982c98a9870`／5042 行（`git hash-object` 现跑＝起笔对钉恒等）；P6 票＝`710b99be3a61e47e20ee2c89c03c422852470c2f`／127 行；QA 节点4 回执＝`d5ee50a8fe231cbc8622a89af14b94819b851b7c`／97 行；ledger 收口行 seq 550（hash `47fa80a3…` 入链）。
- 依据链钉＝契约转正 `878c3212…`／88 行；DOORLIFT 出钉 `015569a0…`／72 行（C1 归档 `7dcae3dc…`／71 行双值沿册）；GATEMECH-v2 `92d79c5a…`／57 行；C1STROKE `12ac80e8…`／46 行；SPLITPLAN-REPLY `e901c22b…`／107 行。
- C1 侧消费建议＝以函数名具名为准（行号只作本仓当轮快照）；GATE 票开工前置解除判定归 C1 侧消费账落字。

## 字段六 · 依据链与候裁项对 C1 具名

依据链＝契约转正→rev-CHECKOUT K-7→K-5 ACK→DOORLIFT 拆刀料→GATEMECH-v2 R-2b 点名→SPLITPLAN 甲枝→C1STROKE R-2 两分＋R-4 六格→P6 票（随修注①②③④）→落刀→节点4 PASS→真机窗绿→本件。

候裁三项对 C1 具名（P6 票 §九沿册＝本件不自拍·接收权归 C1）：

- **候裁①＝内核侧挂点接收形制**＝run-time 参面注入 vs 注册表语义对位＝归 C1 GATE 票（G-1/2/3 甲值终裁在册）＝本件格①只供四空册＋派发形制＋C2 侧 import 期注册例证（:3404-3407）＝内核消费面形制届时票内裁；
- **候裁②＝`_hot_clear_by_url` 卸载观察腿之内核侧对位**＝该腿（热集车道账＝`_FREE_OBS_HOOKS` 现挂对象）语义属 C2 业务域＝C1 吸收中间件段时 `/free` 观察位是否另立对位腿归 C1 实现权＝本链已按 C1STROKE 白纸完成额外挂腿具名登记（P6 §〇-③④枚）；
- **候裁③＝格⑥ ws fail-soft 面值确认权归 C1**＝内核宿主 ws 缺位时的接收前置由 C1 搬运票内裁＝本件只预告具名。

## 字段七 · 排期回报销账白纸（销 GATEMECH-v2 R-2a「回报排期时点」）

**排期白纸沿 C2 侧 SPLITPLAN-REPLY 已落（甲枝＝排前置拆刀＋排期建议 P3/P4 后）→兑现实账如下**：P6 开票＝**2026-12-14**（触发三条件齐直证＝①P3 闭册 `889e4c4`②P4 闭册 `11c0232`③C1 候料确认笔 `12ac80e8` 件）→**当日全链闭**（转正链 `ff362fd`→落刀 `550e382`→节点4 QA PASS `bf43e2a`→真机换码窗绿 `0ad8753`＝ledger seq 550 收口）→**供物体到料＝本件**＝R-2a/R-2b 两枚残欠至此并销；C1 侧 GATE 票施工段开工前置（C1STROKE R-3「施工段候 R-2b 到料成立」）随本件到料解除判定归 C1 消费账。R-3 接口面会签邀约（门注册形状/差分事件语义/TTL 载体建议稿两域各一笔即闭）＝C2 侧一笔已在 SPLITPLAN-REPLY 落字在册＝候 C1 侧另一笔。

## 字段八 · 状态面（append-only）

- 2026-12-14 本件成文＋落盘 outbox＝置「待转递 C1 域」＝「已投递」归主根窗回注（沿 DOORLIFT/P5 先例口径）。
- 出件自钉＝本件 blob＋行数主根窗投递时现算登记；J 系自查＝件号顺位 grep 零命中先例在册＋零明文 key（本件无 key 面）＋git status 自检＝只触 outbox 一枚。

（件完·C2 架构席 arch-p6supply·件非码·零代码域写·零 commit 零 push·C1 仓零写）

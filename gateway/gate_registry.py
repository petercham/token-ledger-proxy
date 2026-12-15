#!/usr/bin/env python3
"""门机制容器内核件（TK-UNIGW-GATE-20261214-1 S-1＝K-7 抽取枝吸收段）.

码体真源＝C2 供物体 EXT-2026-12-14-K7-SUPPLYOBJ-C2-v1（inbox 归档 335 行）
格① 签名面＋格② docstring/演化史注释面＝行为样例本体随段携带（供物体白纸
「勿剥注释搬运」＝英文注释面逐字随迁＝宿主差异行随行具名）。C1 侧宿主形制
＝BaseHTTPRequestHandler＋ThreadingHTTPServer（C2 载体＝aiohttp TCPSite/
AppRunner）＝开门载体对位＝本机 http.server 监听套接字＝票面白纸归 C1 实现权；
机制语义（健康门＝TCP 层在场性／单一巡检环零新环零新线程律／差分一条路／
每翻转一行归因）逐段随迁零丢。

三枚终裁落值（DEC-HOST-20261214-GATE-ADJ＝照此施工）：
  G-1 甲＝门键＋门实体两参注册 register_gate(gate_key, entity)
         ＝门键具名小写连字符形状沿 plugin_registry.PLUGIN_ID_RE 同族（形状
         非名册）；实体＝{target(host:port), route_prefixes, 节拍/超时数值槽}
         ＝数值全注入（缺省＝供体段现码值面＝_GUARD_CYCLE_S 1.0 巡检节拍≤2s
         票帽／probe timeout .35＝_probe_tcp 签名现值）；注册来源＝载体①
         内核族显式调用（沿 HOOK/plugin_bootstrap 先例形制＝申报驱动载体②
         不入本票）。
  G-2 甲＝容器内联状态迁移＋一行归因＋挂点回调（差分即迁移＝观察腿经挂点
         参注入＝沿 C 段拆刀取向「机制段自足、观察腿留消费侧按需重挂」＝
         四空册缺省＝机制段自足＝禁预埋值面）。
  G-3 甲＝容器内读数 dict＋时效戳（gate_observations 族＝_QUEUE_READS 等价
         语义＝键沿供体段具名 _gate_obs_*）；门亡账亡＝差分段内联原子触发
         （门实体亡＝伴账亡）。

四空册＝挂点注册表语义逐枚对位 C2 供体段（G-2 甲＝C1 对位名自定语义对位）：
  _DOOR_DEATH_HOOKS  （C2 同名对位）＝门亡派发＝_hk(gate_key)＝三摘除位
                       （移除线/换线/close 各一＝供体段派发面逐位随迁）
  _QUEUE_READ_LEGS   （C2 同名对位）＝TTL 读数腿＝_leg(sess, gate_key,
                       target)＝sess＝urlopen 调用对（内核侧注入形制＝宿主
                       差异＝C2 aiohttp ClientSession 对位；None＝腿被跳＝
                       机制段自足面：读数腿归消费侧按需重挂）
  _PATROL_CYCLE_LEGS （C2 同名对位）＝巡检周期腿＝_leg(sess)
  _FREE_OBS_HOOKS    （C2 同名对位）＝卸载观察腿＝_hk(target)＝native-path
                       命中位派发（供体段中间件段 _hot_clear_by_url 语义
                       ＝该腿本体归 C2 业务域＝候裁②沿册＝本容器只留挂位）

跨域直呼三枚处置（供物体格③登记枚×G-1 甲 want 参入口白纸）：
  _want_door_lines  ＝门语义类不搬（want-face 梯级算门＝申报件
                      strategy_refs.door_semantics 归属钉＝票 §④）＝
                      _ensure_gates(want=None) 参入口＝缺省路＝_doors_of
                      对位编译面（外提缝随段在场）；
  _doors_of(_PROF)  ＝对位名 _doors_of(prof) 随段保留（prof dict 注入＝
                      内核侧 profile 源归消费侧）；
  _profile_refresh  ＝patrol 体刷新腿＝消费侧经挂点重挂（机制段自足＝环内
                      直呼腿不搬＝供物体「观察腿留 C2 消费侧」口径对位）。

词表纯度＋import 纯度（票 §②S-1.6）：容器零门语义词汇（want-face/梯级/门
语义算式零入件＝守卫册 T7 钉＝K-6 禁查词表镜像）；import 面 ⊆ stdlib（零
gateway 互 import＝零插件 import＝架构书 §七红线＝守卫册 T7/T8 钉）。

ws fail-soft（供物体格⑥＝接收形制确认权归 C1＝本票落裁登记）：内核宿主
（BaseHTTPRequestHandler）无 ws 升级面＝`/ws` 桥接收形制缺位＝按 fail-soft
语义对位＝升级请求落穿内核现路径（现势 relay＝零新面）＝不 raise、不重试、
不挂巡检（语义逐维对位＝桥体六符号 `_door_ws_bridge` 不搬＝宿主前置条件
具名在册＝C2 侧 aiohttp web.WebSocketResponse/ws_connect 系宿主硬依赖）。
"""
from __future__ import annotations

import asyncio
import re
import socket
import time
from urllib.parse import urlparse

# 门键形状＝具名小写连字符（G-1 甲＝沿 plugin_registry.PLUGIN_ID_RE 同族；
# 本地立形制＝零 gateway 互 import＝该件不在本件 import 闭集内＝同族形状
# 由守卫册 T7 钉对位）.
GATE_KEY_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

# ---- 机制段（供体段 :3089-3119 逐字随迁＝注释面即行为样例本体）----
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
# C1 宿主形制差（TK-UNIGW-GATE-20261214-1 搬运笔具名）：vport+bind 形制＝
# C2 aiohttp TCPSite；内核对位＝bind 恒回环＋门键具名（G-1 甲两参注册）＝
# 开门载体＝本机 http.server 监听套接字＝机制语义零丢（健康门＝TCP 层
# 在场性／差分一条路／每翻转一行归因）。
# ---------------------------------------------------------------------------

GUARD_CYCLE_S = 1.0      # patrol period (ticket cap: <=2s)＝G-1 甲数值缺省槽

_DOORS = {}              # gate_key -> {"target", "prefixes", "kind", "open": bool,
                         #   kind："url"（缺省＝TCP 探针门＝现势零变）| "handler"
                         #   （进程内门＝alive 探针取代 _probe_tcp＝B-UNIGW-8188
                         #   -HANDLER-20261215 S-1＝开态＝注册表内健康标志白纸的
                         #   进程内对位＝零新监听套接字语义更强）；
                         #   handler 门另携 "alive"（零参 callable 存活探针）；
                         #          patrol_s/probe_timeout_s/obs_ttl_s 数值槽}
_DOOR_DEATH_HOOKS = []
_QUEUE_READ_LEGS = []
_PATROL_CYCLE_LEGS = []
_FREE_OBS_HOOKS = []


def _attribute(msg):
    """一行归因（状态变更才一行＝沿 REG/OBS/HOOK 归因不刷屏口径）；永不 raise。"""
    print("[gate-registry] %s" % msg, flush=True)


# ---- 探活段（供体段 _probe_tcp :2785 逐字随迁＝raw TCP connect_ex 级对位）----
# 票面 §②S-1.3 白纸＝create_connection ≡ connect_ex 等价语义对位＝形制按
# 供物体现码随迁（socket 层在场性探针＝零 HTTP 字节）＝数值超时＝注入参数。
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


# 进程内门在场性探针（S-1＝TCP 探针的进程内对位＝票面白纸 alive callable 形状）：
# handler 门开态判定＝alive() 返回真值＝探针自身任何异常＝视闭＋一行归因
# （永不 raise 律随迁＝巡检环永不因探针破面）.
def _alive_probe(alive):
    try:
        return bool(alive())
    except Exception as exc:
        _attribute("alive probe raised %s -> treated as closed (never raises)"
                   % type(exc).__name__)
        return False


def _door_live(gk, d):
    """按 kind 分派的在场性判定（S-1）＝"handler" 门＝alive 探针（零 TCP
    字节＝TCP 在场性对进程内运行时不适用＝_probe_tcp 不跑）；其余＝现腿
    _probe_tcp 逐字不动（返回值面二元组取首元对位）＝永不 raise."""
    if d.get("kind") == "handler":
        return _alive_probe(d["alive"])
    live, _ms = _probe_tcp(_target_url(d["target"]), timeout=d["probe_timeout_s"])
    return live


# 回环谓词（契约 §二 :54「回环谓词留内核」点名＝供体段 :2841 对位＝
# client_address/host 两面等价语义＝入内核现码位＝本容器零 HTTP 请求面）.
def _peer_is_loopback(host_or_ip):
    return (host_or_ip or "") in ("127.0.0.1", "::1")


# ---- 挂腿注册面（G-2 甲＝挂点回调＝fail-soft 吞一行归因永不 raise）----
# 注册来源＝载体①内核族显式调用（沿 HOOK 先例＝source 只作归因不作准入
# 判定＝准入靠 import 拓扑＝本件只被内核族 import＝T8 钉）.
def register_leg(kind, fn, source):
    """挂腿注册原语 → bool（在岗/被拒）；永不 raise.

    kind ∈ 四空册闭集（只查册名在场＝闭集形状查＝K-6 禁查语义词表镜像）；
    出集 drop＋一行归因；fn 不可调用＝同款 drop；重复注册＝整体重绑
    （沿 OBS/HOOK 无锁重绑口径＝append 幂等去重＝后到替换旧值）。
    """
    try:
        table = {"door_death": _DOOR_DEATH_HOOKS,
                 "queue_read": _QUEUE_READ_LEGS,
                 "patrol_cycle": _PATROL_CYCLE_LEGS,
                 "free_obs": _FREE_OBS_HOOKS}.get(kind)
        if table is None:
            _attribute("register %r outside the leg registry closed set -> "
                       "dropped (source=%r)" % (kind, source))
            return False
        if not callable(fn):
            _attribute("register %r: %r is not callable -> dropped "
                       "(source=%r)" % (kind, fn, source))
            return False
        while fn in table:               # 幂等重绑＝后到替换（零重复派发）
            table.remove(fn)
        table.append(fn)
        return True
    except Exception:                    # 注册面永不 raise（fail-soft＝F-4 族）
        _attribute("register failed for %r -> dropped (never raises)" % (kind,))
        return False


def clear_legs():
    """测试复位腿＝清空四空册；永不 raise（缺省零注册＝现势对等面）."""
    try:
        for table in (_DOOR_DEATH_HOOKS, _QUEUE_READ_LEGS,
                      _PATROL_CYCLE_LEGS, _FREE_OBS_HOOKS):
            del table[:]
    except Exception:
        pass


# ---- 门注册段（G-1 甲两参注册＝_doors_of/_ensure_doors 等价语义三原语）----
def _entity_shape(entity):
    """门实体闭集形状查（形状非语义）＝target 非空 host[:port] 字符串＋
    route_prefixes 非空字符串数组＋数值槽在场即正数（全注入＝缺省走
    本件值面）＝过闸返回规范化 dict，坏形返回 None＝永不 raise。

    B-UNIGW-8188-HANDLER-20261215 S-1＝kind 判别键闭集 ∈ {"url","handler"}
    （缺省 "url"＝现势零变）；kind="handler"＝进程内门＝实体须另携
    alive＝零参 callable（runtime 存活探针）＝缺该键/不可调用＝同款坏形
    drop（沿"实体坏形＝drop"现律＝target 键仍必填＝虚拟口身份面值载体＝
    只是不参与 TCP 探针）＝出集 kind＝同款 drop。
    """
    try:
        if not isinstance(entity, dict):
            return None
        target = entity.get("target")
        if not isinstance(target, str) or not target.strip():
            return None
        prefixes = entity.get("route_prefixes")
        if (not isinstance(prefixes, list) or not prefixes
                or not all(isinstance(p, str) and p.startswith("/") and p.strip()
                           for p in prefixes)):
            return None
        kind = entity.get("kind", "url")
        if kind not in ("url", "handler"):
            return None
        if kind == "handler" and not callable(entity.get("alive")):
            return None
        for slot in ("patrol_s", "probe_timeout_s", "obs_ttl_s"):
            v = entity.get(slot)
            if v is not None:
                if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
                    return None
        return dict(entity, target=target.strip(), route_prefixes=list(prefixes),
                    kind=kind)
    except Exception:
        return None


def _target_url(target):
    """target(host:port) → 探针/转发共用 URL（供体段 target 恒带 scheme＝
    内核侧两参注册允许 host:port 裸形＝规范化腿＝零语义）."""
    return target if "://" in target else "http://" + target


def register_gate(gate_key, entity):
    """门注册原语（G-1 甲＝门键＋门实体两参）→ bool；永不 raise.

    门键＝具名小写连字符形状（GATE_KEY_RE＝PLUGIN_ID_RE 同族形状非名册）；
    出形 drop＋一行归因；实体坏形＝同款 drop；重复注册＝重指定路＝旧门先
    闭（含账亡原子＝门亡账亡三挂点之一）再按新实体重开（换线差分语义）。
    source＝内核族调用方经 entity 外层自述（归因用＝载体①白纸）。
    """
    try:
        if not isinstance(gate_key, str) or not GATE_KEY_RE.match(gate_key.strip()):
            _attribute("gate key %r outside the named lowercase-hyphen shape "
                       "-> dropped" % (gate_key,))
            return False
        gate_key = gate_key.strip()
        ent = _entity_shape(entity)
        if ent is None:
            _attribute("gate %r: bad entity shape %r -> dropped" % (gate_key, entity))
            return False
        ent.setdefault("patrol_s", GUARD_CYCLE_S)
        ent.setdefault("probe_timeout_s", 0.35)
        ent.setdefault("obs_ttl_s", 5.0)
        old = _DOORS.get(gate_key)
        if old is not None:
            _attribute("gate %r re-registered -> closing the previous entity "
                       "first (re-specify = close+re-add path)" % gate_key)
            _gate_close(gate_key, "re-specified")   # 账亡原子随 close 内联
        # TK-UNIGW-GATEACCT-20261215-1 rev-② 甲案＝门身份载体键 insert-only：
        # _DOORS 以 gate_key 为键＝在册补携身份键＝零语义新增（记账腿取门键
        # 经门 dict 正门＝零跨模块私有面反扫＝乙案驳回口径随裁在册）；
        # door_roster 快照腿逐键构造（只出 target/prefixes/kind/open）＝该键
        # 不入快照＝只读面零破坏；_entity_shape 校验入参实体非在册 dict＝
        # 形状闸零撞（甲案判词三条随注在册）。
        _DOORS[gate_key] = {"gate_key": gate_key,
                            "target": ent["target"], "prefixes": ent["route_prefixes"],
                            "kind": ent["kind"],
                            "patrol_s": ent["patrol_s"],
                            "probe_timeout_s": ent["probe_timeout_s"],
                            "obs_ttl_s": ent["obs_ttl_s"],
                            "open": False}
        if ent["kind"] == "handler":
            # callable/loop 面键只在册携带＝门判定腿与分发腿消费＝不进快照
            # （door_roster 只出可序列化面＝只读面零破坏）＝随迁键闭集三枚：
            # alive（存活探针＝判定腿）／handler（工作请求门面＝分发腿＝缺位
            # ＝内核侧 502 一行归因）／loop（常驻环＝stream/upgrade 腿）
            for k in ("alive", "handler", "loop"):
                if callable(ent.get(k)) or (k == "loop"
                                            and isinstance(ent.get(k),
                                                           asyncio.AbstractEventLoop)):
                    _DOORS[gate_key][k] = ent[k]
            _attribute("gate %r registered: kind=handler prefixes=%s (closed "
                       "until the alive probe says otherwise)" % (gate_key,
                                                                  ent["route_prefixes"]))
            return True
        _attribute("gate %r registered: target=%r prefixes=%s (closed until "
                   "the health gate says otherwise)" % (gate_key, ent["target"],
                                                        ent["route_prefixes"]))
        return True
    except Exception:                    # 注册面永不 raise
        _attribute("register failed for gate %r -> dropped (never raises)"
                   % (gate_key,))
        return False


def unregister_gate(gate_key):
    """门注销原语（显式注销＝消费侧内核族调用）→ bool；永不 raise.

    注销＝先闭（若在开态）再摘注册目＝门亡账亡原子同路（伴读数账同摘）。
    """
    try:
        if gate_key in _DOORS:
            _gate_close(gate_key, "unregistered")
            del _DOORS[gate_key]
            _attribute("gate %r unregistered -> removed (obs ledger dropped)"
                       % gate_key)
            return True
        return False
    except Exception:
        _attribute("unregister failed for gate %r (never raises)" % gate_key)
        return False


def doors_of_profile(prof):
    """编译面等价语义（供体段 _doors_of :3410 对位名＝_doors_of 随段保留）.

    Normalize the optional doors section; malformed lines are skipped.
    prof＝注入 profile dict（C2 `_doors_of(_PROF)` 直呼＝G-1 甲 want 参入口
    白纸＝prof 由消费侧注入＝内核不持 profile 源）。
    """
    try:
        out = {}
        for line in (prof or {}).get("doors") or []:
            if not isinstance(line, dict):
                continue
            gk = line.get("gate_key")
            tgt = line.get("target")
            if not isinstance(gk, str) or not GATE_KEY_RE.match(gk.strip()):
                continue
            if not isinstance(tgt, str) or not tgt.strip():
                continue
            ent = _entity_shape({"target": tgt,
                                 "route_prefixes": line.get("route_prefixes"),
                                 "patrol_s": line.get("patrol_s"),
                                 "probe_timeout_s": line.get("probe_timeout_s"),
                                 "obs_ttl_s": line.get("obs_ttl_s")})
            if ent is None:
                continue
            out[gk.strip()] = ent
        return out
    except Exception:
        return {}


# ---- TTL 段（G-3 甲＝容器内读数 dict＋时效戳＝_QUEUE_READS 等价语义）----
_GATE_READS = {}         # gate_key -> {"value": any, "stamp": float}
                         # ＝TTL 秒＝门实体注入槽 obs_ttl_s（数值策略不归容器）


def put_gate_obs(gate_key, value):
    """读数置入原语（消费侧读数腿回写＝沿挂腿派发链）→ 恒 None；永不 raise。"""
    try:
        _GATE_READS[gate_key] = {"value": value, "stamp": time.monotonic()}
    except Exception:
        _attribute("obs write failed for gate %r (never raises)" % gate_key)


def gate_obs(gate_key):
    """读数读取原语＝过 TTL 即缺位（时效戳判）→ value 或 None；永不 raise。

    判缺沿 HOOK 随修注①口径＝None 是唯一缺位语义＝调用侧 `is None` 判缺、
    `or` 回退禁用（读数值域不可预设＝假值＝在场读数）。
    """
    try:
        row = _GATE_READS.get(gate_key)
        if row is None:
            return None
        ent = _DOORS.get(gate_key)
        ttl = (ent or {}).get("obs_ttl_s")
        if ttl is None or time.monotonic() - row["stamp"] > ttl:
            _GATE_READS.pop(gate_key, None)     # 过期即摘＝账面不存陈旧
            return None
        return row["value"]
    except Exception:
        return None


def clear_gates():
    """测试复位腿＝注册目＋读数账＋四空册全清；永不 raise。"""
    try:
        for gk in list(_DOORS):
            try:
                _gate_close(gk, "cleared")
            except Exception:
                pass
        _DOORS.clear()
        _GATE_READS.clear()
        clear_legs()
    except Exception:
        pass


# ---- 开闭差分段（G-2 甲＝容器内联状态迁移＋一行归因＋挂点回调）----
# C1 宿主形制差（搬运笔具名＝票面「开门载体对位归 C1 实现权」白纸）：
# C2 现码＝runner+site（aiohttp TCPSite）＝「the gate IS the listening
# socket」；C1 宿主＝单端口 ThreadingHTTPServer＝无虚拟端口 site 面＝门开
# 态＝注册表内健康标志（TCP 层在场性判定＝_probe_tcp 唯一探针＝零第二探针
# 律随迁）＝问讯腿读标志＝透传腿只在开态命中＝闭态零委托（default-deny
# 构造零动）。零新监听套接字＝不占 target 端口＝whole-machine 语义对位＝
# 语义 handler 全门共享＝内核 relay 共享＝所有门关＝无第三态。
def _gate_close(gate_key, why):
    """闭一门（供体段 _door_close :3425 等价语义随段）＝永不 raise.

    Called from the patrol task only (runs on LOOP): stop() closes the
    listening socket -> new connections refused; existing keep-alive
    connections end naturally. The gate IS the listening socket.
    （C1 对位＝开态标志落关＝问讯腿即刻零命中＝新连接走现路径；随体注释
    逐字随迁＝行为样例本体。）
    门亡账亡＝内联原子：闭即摘伴读数账（G-3 甲）＋_DOOR_DEATH_HOOKS 派发
    （三摘除位之一＝fail-soft 吞一行归因永不 raise）。
    """
    try:
        d = _DOORS.get(gate_key)
        if d is None:
            return
        if d["open"]:
            d["open"] = False
            _attribute("gate %r closed (%s) — one line per flip" % (gate_key, why))
        _GATE_READS.pop(gate_key, None)         # 门亡账亡＝账摘无条件随闭
        for _hk in _DOOR_DEATH_HOOKS:
            try:
                _result = _hk(gate_key)
                if asyncio.iscoroutine(_result):
                    _result.close()             # 同步派发位＝协程腿不吊挂
            except Exception as exc:
                _attribute("door-death leg raised %s on gate %r -> swallowed "
                           "(fail-soft, never breaks the patrol)"
                           % (type(exc).__name__, gate_key))
    except Exception as exc:
        _attribute("gate close failed for %r: %s (never raises)"
                   % (gate_key, type(exc).__name__))


def _gate_open(gate_key):
    """开一门（供体段 _door_open :3444 等价语义随段）＝永不 raise.

    port squat / transient bind clash: stay closed, patrol retries
    （C1 对位＝开态只由探活判定驱动＝本原语只被 patrol 在 live 判定后调用
    ＝失败路径＝下拍重试＝无半开态＝随体注释逐字随迁。）
    """
    try:
        d = _DOORS.get(gate_key)
        if d is None or d["open"]:
            return
        d["open"] = True
        if d.get("kind") == "handler":
            # 进程内门＝开态由 alive 探针判定（文案事实化＝机制零动）
            _attribute("gate %r opened (the in-process runtime answered the "
                       "alive probe) — one line per flip" % gate_key)
            return
        _attribute("gate %r opened (target=%r answered the TCP probe) — one "
                   "line per flip" % (gate_key, d["target"]))
    except Exception as exc:
        _attribute("gate open failed for %r: %s (never raises)"
                   % (gate_key, type(exc).__name__))


async def ensure_gates(want=None, prof=None):
    """差分一条路（供体段 _ensure_doors :3461 等价语义随段·外提缝在码）.

    Diff the wanted door set against the live set (the ONE door diff).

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

    C1 搬运笔具名（跨域直呼三枚处置在册）：want=None 缺省路＝doors_of_profile
    (prof) 编译面（`_doors_of(_PROF)` 直呼对位＝prof 注入参）；want 由消费侧
    计算传入（门语义类 _want_door_lines 归属钉不搬＝票 §④）。
    载体①内核侧注（G-1 甲白纸）＝两参均 None＝本拍无差分源＝零差分（内核
    注册面即活面＝register_gate/unregister_gate 直改活面＝自对表）＝diff 源
    ＝prof/want 注入面＝申报驱动载体②届时随插件重构刀另票接线。
    """
    try:
        if want is None and prof is None:
            return
        wanted = want if want is not None else doors_of_profile(prof)
        for gk in list(_DOORS):
            d = _DOORS[gk]
            w = wanted.get(gk)
            if w is None or w.get("target") != d["target"] or \
                    list(w.get("route_prefixes", [])) != list(d["prefixes"]):
                _gate_close(gk, "removed or re-specified")   # 死亡派发①移除线
                _DOORS.pop(gk, None)
                _attribute("gate %r removed from the live set (one line per "
                           "state change)" % gk)
        for gk, ent_in in wanted.items():
            if gk in _DOORS:
                continue
            if not register_gate(gk, ent_in):
                continue
        return
    except Exception as exc:
        _attribute("ensure diff failed: %s (never raises)" % type(exc).__name__)


# ---- 巡检环（供体段 _door_patrol :3493 等价语义＝唯一环零新环零新线程律）----
# 内核宿主＝ThreadingHTTPServer（非 aiohttp app）＝app 参对位＝sess 注入参
# （urlopen 调用对＝None 缺省＝读数腿按挂腿注册语义自足跳过）＝G-2 甲观察腿
# 经挂点参注入白纸（机制段自足、观察腿留消费侧按需重挂）。
async def door_patrol(sess=None, want=None, prof=None, cycle_s=None):
    """One task, one mechanism (hard clause ②): health gate + door set churn
    in a single loop. _profile_refresh() runs here too, so "profile edited
    -> doors change" never needs a facade restart (hard term ③). F1-A:
    the per-door /queue refresh rides the same loop through the existing
    app["sess"] channel (_make_session) — zero new session objects.
    F1-C (TK-F-20261125-3 §三 b): the wanted door set is computed off the
    event loop (its waterline half runs the GPU read in a worker thread —
    the loop is never blocked, 4-B f ⑤ shape) and then travels the SAME
    diff plus health gate below: still one patrol, still one mechanism.

    C1 搬运笔具名：常驻 while True 环＝消费侧启动权（本票守卫册用单拍
    patrol_once＝同体节拍腿不预埋＝零新环律在场）；M1 profile refresh 腿
    （C2 :3505 直呼）＝消费侧挂点重挂（跨域直呼不搬）；want 计算腿
    （_want_door_lines 门语义类＝归属钉）＝消费侧传入 want 参。
    """
    while True:
        await patrol_once(sess, want, prof, cycle_s)
        await asyncio.sleep(cycle_s if cycle_s is not None else GUARD_CYCLE_S)


async def patrol_once(sess=None, want=None, prof=None, cycle_s=None):
    """巡检一拍（patrol 环体对位＝守卫册与消费侧单次驱动共用同一差分路）.

    差分 → 逐门探活（按 kind 分派＝"url" 门＝TCP 层 _probe_tcp 现腿逐字
    不动；"handler" 门＝开态判定＝alive() 返回真值＝探针自身异常＝视闭
    ＋一行归因＝永不 raise 律随迁＝S-1 进程内门）→ 开闭即翻转一行归因 →
    TTL 读数腿派发（probe-gated; open door only）→ 周期腿派发 → 卸载观察位
    零触（其派发点在中间件命中段＝对位＝内核问讯腿 free_obs 派发）。
    """
    try:
        await ensure_gates(want, prof)
        for gk, d in list(_DOORS.items()):
            live = _door_live(gk, d)
            if live and not d["open"]:
                _gate_open(gk)
            elif not live and d["open"]:
                _gate_close(gk, "upstream down (patrol probe)")  # 死亡派发②
            # F1-A §三 b: queue-depth read inside the SAME
            # patrol (probe-gated; open door only) — the one
            # mechanism, no second loop, no new probe.
            if live and d["open"]:
                for _leg in _QUEUE_READ_LEGS:
                    try:
                        r = _leg(sess, gk, d["target"])
                        if asyncio.iscoroutine(r):
                            await r
                    except Exception as exc:
                        _attribute("queue-read leg raised %s on gate %r -> "
                                   "swallowed (fail-soft)"
                                   % (type(exc).__name__, gk))
        for _leg in _PATROL_CYCLE_LEGS:
            try:
                r = _leg(sess)
                if asyncio.iscoroutine(r):
                    await r
            except Exception as exc:
                _attribute("patrol-cycle leg raised %s -> swallowed (fail-soft)"
                           % type(exc).__name__)
    except Exception as exc:
        _attribute("patrol beat failed: %s (never raises)" % type(exc).__name__)


# ---- 中间件段六符号对位（供体段 :4303-4398＝S-1 命中腿射程＝控制腿族不入）----
# 门级路由（blade 4-C S1 g, J-4 甲 full slot）对位：NIC 形门以自身 upstream
# 应答＝逐门纯透传＝判定＝请求自身落点 ∈ 开态门集（读既有注册表＝零端口
# 字面）AND 路径 ∈ native 闭集之下。内核问讯腿＝单 dict 查表＝缺位零额外
# 开销＝问讯只在两闸后分流前（default-deny 构造零动＝auth 语义在任何委托
# 发生之前已被闸住＝Registration order §三 g 对位）。
_DOOR_NATIVE = frozenset()      # C2 native 闭集六符号面＝内核侧不预设值面＝
                                # route_prefixes 随门实体申报注入（G-1 甲）＝
                                # 缺省空册＝native 判定恒穿＝现势对等钉面


def door_hit(path):
    """命中腿（供体段 _door_hit/_door_path_hit 合一对位·C1 宿主形制）.

    (door dict) when the request landed on a live virtual door.
    ＝(开态门 AND path ∈ 门 route_prefixes 前缀命中) → 门 dict；
    缺位/未命中/异常 → None（fail-soft＝问讯腿永不破现路径）。
    单 dict 查表＋前缀扫＝门集规模个位数＝缺位零额外开销（热路径注释具名
    ＝永不入 relay 转发热路径加算＝问讯只在两闸后分流前单点）。
    """
    try:
        for d in _DOORS.values():
            if not d["open"]:
                continue
            for p in d["prefixes"]:
                if path == p or path.startswith(p.rstrip("/") + "/"):
                    return d
        return None
    except Exception:
        return None


def door_roster():
    """门表现势快照（横幅/观察面只读消费·内核族内）→
    {gate_key: {"target","prefixes","kind","open"}}；永不 raise（坏形＝空册）.

    S-1＝快照随携 kind（"url"/"handler"）＝只读面零破坏（新增键＝既有消费
    面按键取值不受影响＝横幅腿现读 v['prefixes'] 零触）；alive callable
    不入快照＝快照面保持可序列化.
    """
    try:
        return {k: {"target": d["target"], "prefixes": list(d["prefixes"]),
                    "kind": d.get("kind", "url"), "open": d["open"]}
                for k, d in _DOORS.items()}
    except Exception:
        return {}


def free_obs_dispatch(target):
    """卸载观察位派发（供体段 _FREE_OBS_HOOKS.append(_hot_clear_by_url) 语义
    对位＝native-path hit only（path face, zero body parsing）＝腿本体归
    消费侧（候裁②沿册）＝fail-soft 吞一行归因永不 raise。"""
    try:
        for _hk in _FREE_OBS_HOOKS:
            try:
                _hk(target)
            except Exception as exc:
                _attribute("free-obs hook raised %s on target %r -> swallowed "
                           "(fail-soft)" % (type(exc).__name__, target))
    except Exception:
        pass

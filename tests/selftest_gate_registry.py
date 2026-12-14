#!/usr/bin/env python3
"""TK-UNIGW-GATE-20261214-1 守卫册：门机制容器（T1–T8·exit≠0 即红）.

判据真源＝票 §②S-3 T1-T8＋§③ G1/G8；三枚终裁落值在册＝G-1 甲（门键＋门
实体两参注册＝数值全注入）＋G-2 甲（容器内联状态迁移＋一行归因＋挂点回调
＝四空册缺省＝机制段自足＝禁预埋值面）＋G-3 甲（容器内读数 dict＋时效戳＝
门亡账亡差分段内联原子）。

免真机 in-process 形制（沿 selftest_llm_probe/selftest_bzone_hooks 先例＝
loopback listen 端口探活夹具＝跑毕关停）。
临时件＝仓根 .scratch/TK-UNIGW-GATE-20261214-1/guard/（沿 SCRATCH 制），跑毕自清。

T1 注册/对表正格钉＝两参注册形状闸（门键小写连字符出形 drop＋实体坏形 drop）
   ＋ensure_gates 差分（开新/撤亡/换线三路）正确＋一行归因计数；
T2 探活夹具格＝本地 listen 端口＝活／关闭端口＝亡（connect_ex 级直证＝
   _probe_tcp 返回面二元组）＋patrol 一拍开闭翻转（开态标志＝C1 宿主对位）；
T3 TTL 时效格＝读数置入→过 TTL→读数失效＋账面自摘＋假值在场（is None 判缺
   口径）＋TTL 秒＝夹具注入参数（obs_ttl_s 槽）；
T4 门亡账亡格＝三挂点等价态各一格（移除线／换线重指定／显式注销）＋巡环
   探活判亡闭门一格＝四态伴读数账同摘＋_DOOR_DEATH_HOOKS 派发在场；
T5 fail-soft 钉＝四空册任何腿抛异常→派发位吞一行归因→机制段自足＝永不
   raise；_gate_query 容器炸→内核默认 None＋归因行；register_leg 出集 drop；
T6 缺省零注册钉＝未注册＝door_hit 恒 None＝现势对等（G4 组互锁）＋载体①
   活面自对表（patrol 无差分源＝零 purge＝注册目不因空拍蒸发）；
T7 词表纯度＋import 纯度 AST 钉＝gate_registry 非 docstring 字符串常量零门
   语义词族（want-face/梯级/门语义算式）＋import 根 ⊆ stdlib 零 gateway 互
   import 零插件 import（REG T4/G7 先例滚用）＋collector_proxy import 根差
   分 ⊆ {gate_registry}（G8 直证）；
   判定面口径＝docstring 除外（供物体格②「行为样例本体＝随段勿剥」＝文档
   自述字样居 docstring＝判定面外＝沿 bzone T5 注口径＝逐字随迁直证）。
T8 路由门不破钉＝两问讯腿 ast 行位判（POST 面＝401 短路块后／GET 面＝兜底
   闸 401 块后 relay 前＝闸后位置＝default-deny 构造不破）＋_AUTH_401_BODY
   字节字面在场零变＋命中腿 _gate_relay 字节透传活证（method/path+query/
   body 原样·status/body 原样＝内核不改字节）＋上游失联恰一 502 尾巴。

exit≠0 即红。
"""
import ast
import asyncio
import io
import json
import os
import shutil
import socket
import sys
import threading
import time
from contextlib import redirect_stdout
from email.message import Message
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))
# Bash sessions carry HTTP_PROXY, which answers 127.0.0.1 urllib calls with a
# fake 502. The production process never has it; strip it for this run too
# (selftest_proxy harness precedent :1061-1064).
for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
import collector_proxy as cp          # noqa: E402  (import-safe: main() guarded)
import gate_registry as gr            # noqa: E402

GATE_FILE = os.path.join(ROOT, "gateway", "gate_registry.py")
PROXY_FILE = os.path.join(ROOT, "gateway", "collector_proxy.py")
SCRATCH = os.path.join(ROOT, ".scratch", "TK-UNIGW-GATE-20261214-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _attr_lines(buf):
    return [L for L in buf.getvalue().splitlines() if L.startswith("[gate-registry]")]


def _gate(key, port, prefixes=("/prompt",), ttl=5.0, pt=0.35):
    return {"target": "http://127.0.0.1:%d" % port,
            "route_prefixes": list(prefixes),
            "obs_ttl_s": ttl, "probe_timeout_s": pt}


def _listen():
    """一次性 loopback listen 夹具（探活活臂＝accept 泵排空 backlog＝
    多次 connect_ex 探针恒可达）＝返回 (srv, port)."""
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.bind(("127.0.0.1", 0))
    srv.listen(16)

    def _pump():
        while True:
            try:
                c, _ = srv.accept()
                c.close()
            except OSError:
                return
    threading.Thread(target=_pump, daemon=True).start()
    return srv, srv.getsockname()[1]


class _Upstream(BaseHTTPRequestHandler):
    """命中腿字节对等夹具＝记录 method/path/body/auth 上送面，按表回样."""
    table = {}          # path -> (status, body_bytes)
    seen = []

    def _handle_any(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b""
        _Upstream.seen.append({"method": self.command, "path": self.path,
                               "body": body,
                               "auth": self.headers.get("Authorization")})
        status, payload = self.table.get(self.path.split("?", 1)[0], (404, b"{}"))
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    do_GET = _handle_any
    do_POST = _handle_any

    def log_message(self, *a):
        pass


def _start_upstream(table, auth=None):
    _Upstream.table = table
    _Upstream.seen = []
    srv = ThreadingHTTPServer(("127.0.1.3", 0), _Upstream)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv


class _RelayOnly(cp.Handler):
    """_gate_relay 活证夹具＝不经 socket 的 Handler 实例（wfile＝BytesIO）."""

    def __init__(self, command, path, headers):
        self.command = command
        self.path = path
        self.requestline = "%s %s HTTP/1.1" % (command, path)
        self.headers = headers
        self.request_version = "HTTP/1.1"
        self.close_connection = True
        self.wfile = io.BytesIO()


def _relay_call(command, path, headers, target, body=None):
    buf = io.StringIO()
    h = _RelayOnly(command, path, headers)
    with redirect_stdout(buf):
        h._gate_relay(target, body)
    return h.wfile.getvalue(), buf.getvalue()


# ---------------------------------------------------------------- T1 注册/对表
def t1():
    fails = []
    gr.clear_gates()
    srv, port = _listen()
    try:
        buf = io.StringIO()
        with redirect_stdout(buf):
            ok1 = gr.register_gate("alpha-door", _gate("alpha-door", port))
            ok2 = gr.register_gate("b2", _gate("b2", port, prefixes=["/queue"]))
            badkey = gr.register_gate("Bad_Key", _gate("x", port))
            badkey2 = gr.register_gate("", _gate("x", port))
            badtgt = gr.register_gate("c", {"target": "", "route_prefixes": ["/x"]})
            badpfx = gr.register_gate("c", {"target": "127.0.0.1:1",
                                            "route_prefixes": []})
            badnum = gr.register_gate("c", _gate("c", port, ttl=0))
            attrs1 = _attr_lines(buf)
        if not (ok1 and ok2):
            fails.append("T1 valid registrations rejected: %r %r" % (ok1, ok2))
        if badkey or badkey2 or badtgt or badpfx or badnum:
            fails.append("T1 shape gate accepted bad registration")
        if len(_DOOR_COUNT()) != 2:
            fails.append("T1 registry face after valid pair: %r" % _DOOR_COUNT())
        if len(attrs1) < 3:
            fails.append("T1 attribution lines for accept+drop faces: %r" % attrs1)
        # 对表差分＝开新/撤亡/换线三路（want 参入口＝G-1 甲白纸）
        want = {"alpha-door": _gate("alpha-door", port),          # 在岗不变
                "b2": _gate("b2", port, prefixes=["/queue", "/history"]),  # 换线
                "new-door": _gate("new-door", port)}              # 开新
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            asyncio.run(gr.ensure_gates(want=want))
        face = _DOOR_COUNT()
        if sorted(face) != ["alpha-door", "b2", "new-door"]:
            fails.append("T1 diff face after reconcile: %r" % sorted(face))
        if face.get("b2") != ["/queue", "/history"]:
            fails.append("T1 re-specify line prefix face: %r" % face.get("b2"))
        attrs2 = _attr_lines(buf2)
        if not any("closed" in L and "b2" in L for L in attrs2):
            fails.append("T1 re-specified line must close first: %r" % attrs2)
        if not any("registered" in L and "new-door" in L for L in attrs2):
            fails.append("T1 new line attribution missing: %r" % attrs2)
        # 撤亡线
        buf3 = io.StringIO()
        with redirect_stdout(buf3):
            asyncio.run(gr.ensure_gates(want={"alpha-door": _gate("alpha-door", port)}))
        if sorted(_DOOR_COUNT()) != ["alpha-door"]:
            fails.append("T1 removed line not purged: %r" % sorted(_DOOR_COUNT()))
        if not any("removed" in L for L in _attr_lines(buf3)):
            fails.append("T1 removal attribution missing: %r" % _attr_lines(buf3))
        # 编译面对位（_doors_of(prof) 直呼对位＝prof 注入参）
        prof = {"doors": [{"gate_key": "from-prof", "target": "127.0.0.1:%d" % port,
                           "route_prefixes": ["/view"]},
                          "junk-line"]}
        got = gr.doors_of_profile(prof)
        if list(got) != ["from-prof"] or got["from-prof"]["target"] != "127.0.0.1:%d" % port:
            fails.append("T1 profile compile face (bad lines skipped): %r" % got)
    finally:
        srv.close()
        gr.clear_gates()
    return fails


def _DOOR_COUNT():
    return {k: list(v["prefixes"]) for k, v in gr._DOORS.items()}


# ---------------------------------------------------------------- T2 探活夹具
def t2():
    fails = []
    gr.clear_gates()
    live_srv, live_port = _listen()
    dead = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    dead.bind(("127.0.0.1", 0))
    dead_port = dead.getsockname()[1]
    dead.close()
    try:
        ok, ms = gr._probe_tcp("http://127.0.0.1:%d" % live_port, timeout=0.35)
        if not ok or not isinstance(ms, int):
            fails.append("T2 live port probe: %r" % ((ok, ms),))
        ok2, ms2 = gr._probe_tcp("http://127.0.0.1:%d" % dead_port, timeout=0.35)
        if ok2 or ms2 is not None:
            fails.append("T2 dead port probe: %r" % ((ok2, ms2),))
        # 裸 host:port 形制对位（两参注册允许面）
        ok3, _ = gr._probe_tcp(gr._target_url("127.0.0.1:%d" % live_port), timeout=0.35)
        if not ok3:
            fails.append("T2 bare host:port target normalize leg broken")
        # patrol 一拍＝开新门（TCP 在场＝开态标志翻转一行归因＝C1 宿主对位）
        gr.register_gate("live-gate", _gate("live-gate", live_port))
        gr.register_gate("dead-gate", _gate("dead-gate", dead_port))
        buf = io.StringIO()
        with redirect_stdout(buf):
            asyncio.run(gr.patrol_once())
        if not gr._DOORS["live-gate"]["open"]:
            fails.append("T2 live gate not opened by patrol beat")
        if gr._DOORS["dead-gate"]["open"]:
            fails.append("T2 dead gate opened")
        attrs = _attr_lines(buf)
        if not any("opened" in L and "live-gate" in L for L in attrs):
            fails.append("T2 open flip line missing: %r" % attrs)
        # 活→亡＝闭态翻转（listen 套接字关＝TCP 层在场性消失）
        live_srv.close()
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            asyncio.run(gr.patrol_once())
        if gr._DOORS["live-gate"]["open"]:
            fails.append("T2 live gate stayed open after socket closed")
        if not any("closed" in L and "live-gate" in L for L in _attr_lines(buf2)):
            fails.append("T2 close flip line missing")
    finally:
        try:
            live_srv.close()
        except OSError:
            pass
        gr.clear_gates()
    return fails


# ---------------------------------------------------------------- T3 TTL 时效
def t3():
    fails = []
    gr.clear_gates()
    srv, port = _listen()
    try:
        gr.register_gate("ttl-gate", _gate("ttl-gate", port, ttl=0.05))
        gr.put_gate_obs("ttl-gate", {"depth": 2})
        if gr.gate_obs("ttl-gate") != {"depth": 2}:
            fails.append("T3 fresh read missing")
        # 假值在场＝is None 判缺口径（0/""/False 均＝在场读数）
        gr.put_gate_obs("ttl-gate", 0)
        if gr.gate_obs("ttl-gate") != 0:
            fails.append("T3 falsy value treated as absent (or-fallback breach)")
        time.sleep(0.09)
        if gr.gate_obs("ttl-gate") is not None:
            fails.append("T3 stale read not expired")
        if "ttl-gate" in gr._GATE_READS:
            fails.append("T3 expired row left in ledger face")
        # 无门读数＝缺位语义
        if gr.gate_obs("no-such-gate") is not None:
            fails.append("T3 read for absent gate not None")
    finally:
        srv.close()
        gr.clear_gates()
    return fails


# ---------------------------------------------------------------- T4 门亡账亡
def t4():
    fails = []
    gr.clear_gates()
    srv, port = _listen()
    deaths = []
    try:
        gr.register_leg("door_death", lambda gk: deaths.append(gk), "selftest-gate")
        # 挂点①移除线
        gr.register_gate("g-rem", _gate("g-rem", port))
        gr.put_gate_obs("g-rem", {"v": 1})
        asyncio.run(gr.ensure_gates(want={}))
        if "g-rem" in gr._GATE_READS or "g-rem" in gr._DOORS:
            fails.append("T4 removed line: obs ledger/gate face not dropped")
        if deaths != ["g-rem"]:
            fails.append("T4 death hook (removal line): %r" % deaths)
        # 挂点②换线重指定
        gr.register_gate("g-re", _gate("g-re", port))
        gr.put_gate_obs("g-re", {"v": 2})
        deaths.clear()
        gr.register_gate("g-re", _gate("g-re", port, prefixes=["/history"]))
        if "g-re" in gr._GATE_READS:
            fails.append("T4 re-specify line: obs ledger not dropped")
        if deaths != ["g-re"]:
            fails.append("T4 death hook (re-specify line): %r" % deaths)
        # 挂点③显式注销
        gr.put_gate_obs("g-re", {"v": 3})
        deaths.clear()
        gr.unregister_gate("g-re")
        if "g-re" in gr._GATE_READS or "g-re" in gr._DOORS:
            fails.append("T4 unregister: obs ledger/gate face not dropped")
        if deaths != ["g-re"]:
            fails.append("T4 death hook (unregister): %r" % deaths)
        # 巡环判亡闭门＝账同摘（伴账随闭＝G-3 甲内联原子）
        dead = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        dead.bind(("127.0.0.1", 0))
        dport = dead.getsockname()[1]
        dead.close()
        gr.register_gate("g-pat", _gate("g-pat", dport))
        gr._DOORS["g-pat"]["open"] = True          # 夹具预设开态（翻转起点）
        gr.put_gate_obs("g-pat", {"v": 4})
        deaths.clear()
        asyncio.run(gr.patrol_once())
        if "g-pat" in gr._GATE_READS:
            fails.append("T4 patrol-probe close: obs ledger not dropped")
        if deaths != ["g-pat"]:
            fails.append("T4 death hook (patrol close): %r" % deaths)
        if gr._DOORS["g-pat"]["open"]:
            fails.append("T4 patrol close flip not applied")
    finally:
        srv.close()
        gr.clear_gates()
    return fails


# ---------------------------------------------------------------- T5 fail-soft
def t5():
    fails = []
    gr.clear_gates()
    srv, port = _listen()
    try:
        # 注册面＝出集 drop＋不可调用 drop＝永不 raise
        buf = io.StringIO()
        with redirect_stdout(buf):
            badk = gr.register_leg("no_such_kind", lambda *a: None, "selftest")
            badfn = gr.register_leg("door_death", "not-callable", "selftest")
        if badk or badfn:
            fails.append("T5 register_leg accepted bad kind/fn")
        if not _attr_lines(buf):
            fails.append("T5 register drop attribution missing")
        # 四空册炸腿＝派发位吞一行归因＝机制段自足＝永不 raise
        gr.register_leg("door_death", _boom, "selftest")
        gr.register_leg("queue_read", _boom3, "selftest")
        gr.register_leg("patrol_cycle", _boom1, "selftest")
        gr.register_leg("free_obs", _boom1, "selftest")
        gr.register_gate("boom-gate", _gate("boom-gate", port))
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            asyncio.run(gr.patrol_once())          # 开＋queue_read 炸＋cycle 炸
            asyncio.run(gr.ensure_gates(want={}))  # 闭＋door_death 炸
            gr.free_obs_dispatch("x")              # free_obs 炸
        attrs = _attr_lines(buf2)
        need = ("queue-read leg raised", "patrol-cycle leg raised",
                "door-death leg raised", "free-obs hook raised")
        for n in need:
            if not any(n in L for L in attrs):
                fails.append("T5 attribution %r missing in: %r" % (n, attrs))
        # 内核问讯腿＝容器炸→吞一行归因→None（内核默认＝现路径）
        saved = gr.door_hit
        gr.door_hit = _boom1
        buf3 = io.StringIO()
        try:
            with redirect_stdout(buf3):
                got = cp._gate_query("/anything")
        finally:
            gr.door_hit = saved
        if got is not None:
            fails.append("T5 exploding door_hit leaked non-None to kernel")
        if "gate query raised" not in buf3.getvalue():
            fails.append("T5 kernel-side query leg attribution missing")
    finally:
        srv.close()
        gr.clear_gates()
    return fails


def _boom1(*a):
    raise RuntimeError("leg-1-boom")


def _boom(gk):
    raise RuntimeError("death-leg-boom")


def _boom3(sess, gk, target):
    raise RuntimeError("read-leg-boom")


# ---------------------------------------------------------------- T6 缺省零注册
def t6():
    fails = []
    gr.clear_gates()
    if gr._DOORS or gr._GATE_READS:
        fails.append("T6 zero-registration face not empty")
    for path in ("/v1/chat/completions", "/metrics", "/anything/deep/path", "/"):
        if gr.door_hit(path) is not None:
            fails.append("T6 empty registry hit on %r" % path)
        if cp._gate_query(path) is not None:
            fails.append("T6 kernel query leg hit on %r" % path)
    # 四空册缺省＝机制段自足＝禁预埋值面（G-2 甲白纸直证）
    for tbl, name in ((gr._DOOR_DEATH_HOOKS, "_DOOR_DEATH_HOOKS"),
                      (gr._QUEUE_READ_LEGS, "_QUEUE_READ_LEGS"),
                      (gr._PATROL_CYCLE_LEGS, "_PATROL_CYCLE_LEGS"),
                      (gr._FREE_OBS_HOOKS, "_FREE_OBS_HOOKS")):
        if tbl:
            fails.append("T6 pre-embedded value face: %s non-empty" % name)
    # 载体①活面自对表＝注册目不因无差分源空拍蒸发
    srv, port = _listen()
    try:
        gr.register_gate("stay", _gate("stay", port))
        asyncio.run(gr.patrol_once())
        if "stay" not in gr._DOORS:
            fails.append("T6 carrier-① live face purged by source-less beat")
        if not gr._DOORS["stay"]["open"]:
            fails.append("T6 live target not opened by beat")
        # 未命中＝现路径（前缀未落＝None）
        if gr.door_hit("/v1/chat/completions") is not None:
            fails.append("T6 unmatched path hit on open gate")
        if gr.door_hit("/prompt") is None:
            fails.append("T6 matched path missed on open gate")
    finally:
        srv.close()
        gr.clear_gates()
    return fails


# ---------------------------------------------------------------- AST 公共腿
def _import_roots(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    roots = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module:
            roots.add(n.module.split(".")[0])
    return tree, roots


def _non_docstring_consts(tree):
    """ast 字符串常量面（docstring 除外＝供物体格② 逐字随迁的行为样例本体
    ＝文档自述字样不入判定面＝沿 bzone T5 注口径）."""
    docs = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef,
                          ast.ClassDef)) and n.body and \
                isinstance(n.body[0], ast.Expr) and \
                isinstance(n.body[0].value, ast.Constant) and \
                isinstance(n.body[0].value.value, str):
            docs.add(id(n.body[0].value))
    return [n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)
            and id(n) not in docs]


# ------------------------------------------------- T7 词表纯度＋import 纯度
def t7():
    fails = []
    tree, roots = _import_roots(GATE_FILE)
    # import 纯度＝⊆ stdlib（零 gateway 互 import＝零插件 import＝架构书 §七）
    outside = sorted(r for r in roots if r not in sys.stdlib_module_names)
    if outside:
        fails.append("T7 gate_registry import roots outside stdlib: %s" % outside)
    kernel_mods = {"collector_proxy", "hook_registry", "plugin_registry",
                   "plugin_bootstrap", "keyauth", "paths", "monitor_ext",
                   "env_probe", "env_profile", "keys_pull", "ledger_watchdog",
                   "observability_container", "gate_registry", "plugins"}
    if roots & kernel_mods:
        fails.append("T7 gate_registry imports kernel/plugin modules: %s"
                     % sorted(roots & kernel_mods))
    if "__import__" in open(GATE_FILE, encoding="utf-8").read() or \
            "importlib" in open(GATE_FILE, encoding="utf-8").read():
        fails.append("T7 gate_registry: dynamic-import wording present")
    # 词表纯度＝门语义词族零入码面（want-face/梯级/门语义算式＝K-6 镜像）
    vocab = ("want_door", "want_face", "want face", "tier", "ladder",
             "waterline", "strategy_refs", "door_semantics", "gateway_tiers",
             "梯级")
    consts = _non_docstring_consts(tree)
    hits = sorted({(w, s) for s in consts for w in vocab if w in s.lower()})
    if hits:
        fails.append("T7 door-semantics vocabulary in code face constants: %s" % hits)
    # G8＝collector_proxy import 根差分 ⊆ {gate_registry}（对 HEAD 锚现算面
    # 在 G8 闸跑 git diff 面＝本册跑码面在场钉）
    _, proot = _import_roots(PROXY_FILE)
    if "gate_registry" not in proot:
        fails.append("T7 collector_proxy missing gate_registry import leg")
    return fails


# ---------------------------------------------------------------- T8 不破钉
def t8():
    fails = []
    src = open(PROXY_FILE, encoding="utf-8").read()
    tree = ast.parse(src)
    # _AUTH_401_BODY 字节字面在场零变（401 报文字节对等组零反转销）
    if '_AUTH_401_BODY = b\'{"error": {"type": "authentication_error", "message": ' \
            '"missing or wrong API key"}}\'' not in src:
        fails.append("T8 _AUTH_401_BODY byte literal face drifted")
    # 闸后行位判＝两问讯腿均在 401 短路之后（default-deny 构造不破）
    for fn_name in ("do_POST", "do_GET"):
        fn = next((n for n in ast.walk(tree)
                   if isinstance(n, ast.FunctionDef) and n.name == fn_name), None)
        if fn is None:
            fails.append("T8 %s not found" % fn_name)
            continue
        gq = [n.lineno for n in ast.walk(fn)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
              and n.func.id == "_gate_query"]
        sends = [n.lineno for n in ast.walk(fn)
                 if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                 and n.func.attr == "_send_fixed"
                 and n.args and isinstance(n.args[0], ast.Constant)
                 and n.args[0].value == 401]
        if not gq:
            fails.append("T8 %s has no _gate_query call site" % fn_name)
        elif not sends or min(gq) < max(sends):
            fails.append("T8 %s: query leg at %r NOT after 401 sends at %r"
                         % (fn_name, gq, sends))
    # 命中腿字节透传活证（method/path+query/body 原样·status/body 原样）
    up = _start_upstream({"/prompt/one": (200, b'{"ok":1}'),
                          "/queue": (404, b'{"err":"nope"}')})
    try:
        target = "http://127.0.1.3:%d" % up.server_address[1]
        hdr = Message()
        hdr["Authorization"] = "Bearer gate-test-key"
        raw, _out = _relay_call("GET", "/prompt/one?x=1", hdr, target)
        got = _Upstream.seen[-1]
        if got["method"] != "GET" or got["path"] != "/prompt/one?x=1" \
                or got["auth"] != "Bearer gate-test-key":
            fails.append("T8 relay shape (GET+query+auth): %r" % got)
        if b"HTTP/1.1 200" not in raw or not raw.endswith(b'{"ok":1}'):
            fails.append("T8 relay response bytes: %r" % raw[:120])
        raw2, _o2 = _relay_call("POST", "/queue", hdr, target, body=b'{"m":2}')
        got2 = _Upstream.seen[-1]
        if got2["method"] != "POST" or got2["body"] != b'{"m":2}':
            fails.append("T8 relay shape (POST body): %r" % got2)
        if b"HTTP/1.1 404" not in raw2 or not raw2.endswith(b'{"err":"nope"}'):
            fails.append("T8 relay status/body passthrough drift: %r" % raw2[:120])
        # 上游失联＝恰一 502 尾巴（door_upstream_unreachable）
        dead = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        dead.bind(("127.0.1.3", 0))
        dport = dead.getsockname()[1]
        dead.close()
        raw3, _o3 = _relay_call("GET", "/prompt", hdr, "http://127.0.1.3:%d" % dport)
        if raw3.count(b"502") != 1 or b"door_upstream_unreachable" not in raw3:
            fails.append("T8 race-tail single-502 face: %r" % raw3[:160])
    finally:
        up.shutdown()
        up.server_close()
    return fails


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH, exist_ok=True)
    try:
        for label, fn in (("T1 注册/对表正格钉（两参形状闸＋差分三路＋归因）", t1),
                          ("T2 探活夹具格（connect_ex 级二元组＋巡环开闭翻转）", t2),
                          ("T3 TTL 时效格（注入 TTL＋过期自摘＋假值在场）", t3),
                          ("T4 门亡账亡格（三挂点＋巡环判亡＝伴账同摘＋死亡派发）", t4),
                          ("T5 fail-soft 钉（四册炸腿＋问讯炸→吞归因→内核默认）", t5),
                          ("T6 缺省零注册钉（空册恒缺位＋禁预埋值面＋活面自对表）", t6),
                          ("T7 词表纯度＋import 纯度 AST 钉（⊆stdlib＋零门语义词族）", t7),
                          ("T8 路由门不破钉（闸后行位＋401 字节零变＋透传活证）", t8)):
            fails = fn()
            if fails:
                for f in fails:
                    rec(label, False, f)
            else:
                rec(label, True)
    finally:
        gr.clear_gates()
        shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS), len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

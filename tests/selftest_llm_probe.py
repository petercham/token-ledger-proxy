#!/usr/bin/env python3
"""TK-UNIGW-LLMPROBE-20261214-1 守卫册：LLM 探针插件 v1（T1–T6·exit≠0 即红）.

判据真源＝票 §②S-4 T1-T6＋§③ G1/G7/G8；终裁在册＝P-1 甲（双轨保留＝内核
adapters 回落腿全在场）＋P-2 ①甲（装载腿静态显式 import＋register_hook 显式调用
＝零 importlib/零 __import__/零名册查表）＋P-3 甲（plugins/ 子包）。

免真机 in-process 形制（沿 selftest_bzone_hooks/selftest_seq_leg 先例＝零代理实例＝
upstream 指本机一次性 http.server 假引擎＝跑毕关停）。
临时件＝仓根 .scratch/TK-UNIGW-LLMPROBE-20261214-1/guard/（先例＝selftest_meter_exit
SCRATCH 制），跑毕自清。

T1 供值等价钉＝同夹具 config（lineage dict/list 两形状＋vllm/sglang prom＋
   llamacpp slots＋未知标号嗅探臂两枝＋probe-key 文件臂＋失联臂）下
   provide_engine_live 输出与内核现势 adapters 输出逐字节对等（json.dumps sort_keys
   等值＝双 fixture 同跑＝甲枝对等直证）。
T2 TTL 不绕钉＝插件经装载腿注册在岗后二次读数＝provider 不二跑（夹具计数断言
   ＝沿 bzone_hooks T4 形制）＋挂点命中仍写内核 TTL 缓存。
T3 fail-soft 钉＝provider 抛异常＝调用侧吞一行归因→内核默认（甲枝＝adapters
   现势逐字节对等＝归因行在场钉）。
T4 红线 ast 钉＝S-1 文件 import 面 ⊆ stdlib 零内核模块零动态 import；S-2 装载腿
   ast 扫＝零 __import__/importlib/名册查表＝静态显式 import 白名单枚举在场
   （plugin_bootstrap 唯一插件 import 根＝plugins.llm_probe）。
T5 口径字面钉＝rev17l 口径字样（never guessed／never from startup-config／
   ProxyHandler／rev17l）S-1 在场＋写面零＝S-1 码面零 POST 字样 ast/文本直证。
T6 注册归因钉＝source 字符串 "plugin:llm-probe" S-2 常量在场＋bootstrap_hooks()
   在岗后 get_hook＝插件入口本体（身份等值）＋零装载态（clear_hooks）＝get_hook
   恒 None＝现势对等（沿 bzone T1/T3 形制）。

exit≠0 即红。
"""
import ast
import io
import json
import os
import shutil
import sys
import threading
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))
import collector_proxy as cp          # noqa: E402  (import-safe: main() guarded)
import hook_registry as hr            # noqa: E402
import plugin_bootstrap as pb         # noqa: E402
import plugins.llm_probe as lp        # noqa: E402  插件本体＝stdlib import 面＝独立可装载

PROBE_FILE = os.path.join(ROOT, "plugins", "llm_probe.py")
BOOT_FILE = os.path.join(ROOT, "gateway", "plugin_bootstrap.py")
SCRATCH = os.path.join(ROOT, ".scratch", "TK-UNIGW-LLMPROBE-20261214-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def canon(x):
    """逐字节对等基准＝json 规范序列化（sort_keys 键序无关＝值/形状逐字节）."""
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


# ---- fake engine：一个按路径喂响应的小服务器（夹具表驱动） ------------------
class _FakeEngine(BaseHTTPRequestHandler):
    routes = {}          # {"/metrics": (200, body_bytes), "/slots": ...}
    require_auth = None  # 非 None＝Authorization 头必须逐字节等值，否则 401
    hits = 0

    def do_GET(self):
        _FakeEngine.hits += 1
        if self.require_auth is not None and \
                self.headers.get("Authorization") != self.require_auth:
            self.send_response(401)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        code, body = self.routes.get(self.path, (404, b""))
        self.send_response(code)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def start_fake_engine(routes, require_auth=None):
    _FakeEngine.routes = routes
    _FakeEngine.require_auth = require_auth
    _FakeEngine.hits = 0
    srv = ThreadingHTTPServer(("127.0.1.1", 0), _FakeEngine)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv


LINEAGE_DICT = json.dumps({"live": {"slots": {"total": 4, "active": 1,
                                              "queue_depth": 2}}}).encode()
LINEAGE_LIST = json.dumps({"live": {"slots": [
    {"state": "idle"}, {"state": "generating"}, {"state": None}]}}).encode()
VLLM_PROM = (b"# HELP vllm:num_requests_running Running requests\n"
             b'vllm:num_requests_running{model_name="M"} 2\n'
             b'vllm:num_requests_waiting{model_name="M"} 1\n')
SGLANG_PROM = (b'sglang:num_running_reqs{model_name="M"} 3\n'
               b'sglang:num_queue_reqs{model_name="M"} 0\n')
LLAMA_METRICS = (b"llamacpp:requests_processing 3\n"
                 b"llamacpp:requests_deferred 1\n")
LLAMA_SLOTS = json.dumps([{"id": 0}, {"id": 1}]).encode()
GARBAGE = b"not a metrics endpoint at all"


def fixtures():
    """(label, routes, require_auth, cfg) 夹具表——两径共用同一 cfg 形状."""
    return [
        ("lineage-dict/basalt", {"/metrics": (200, LINEAGE_DICT)}, None,
         {"engine_backend": "basalt"}),
        ("lineage-list/strata", {"/metrics": (200, LINEAGE_LIST)}, None,
         {"engine_backend": "strata"}),
        ("prom/vllm+cap", {"/metrics": (200, VLLM_PROM)}, None,
         {"engine_backend": "vllm", "engine_capacity": 8}),
        ("prom/sglang-nocap", {"/metrics": (200, SGLANG_PROM)}, None,
         {"engine_backend": "sglang"}),
        ("llamacpp/slots", {"/metrics": (200, LLAMA_METRICS),
                            "/slots": (200, LLAMA_SLOTS)}, None,
         {"engine_backend": "llamacpp"}),
        ("llamacpp/noslots-declared", {"/metrics": (200, LLAMA_METRICS),
                                       "/slots": (404, b"")}, None,
         {"engine_backend": "llamacpp", "engine_capacity": 5}),
        ("sniff-unknown/prom-arm", {"/metrics": (200, VLLM_PROM)}, None,
         {"engine_backend": "mystery-engine", "engine_capacity": 9}),
        ("sniff-unknown/json-arm", {"/metrics": (200, LINEAGE_DICT)}, None,
         {"engine_backend": "mystery-engine"}),
        ("backend-absent", {"/metrics": (200, LINEAGE_DICT)}, None, {}),
        ("garbage-body", {"/metrics": (200, GARBAGE)}, None,
         {"engine_backend": "sglang"}),
    ]


def kernel_snapshot(cfg):
    """内核现势 adapters 读数（零注册缺位面＝缓存腿每夹具复位）."""
    hr.clear_hooks()
    cp._engine_live_cache = None
    return cp._engine_live_snapshot(cfg)


def t1():
    fails = []
    for label, routes, auth, cfg in fixtures():
        srv = start_fake_engine(routes, auth)
        try:
            c = dict(cfg, upstream="http://127.0.1.1:%d" % srv.server_address[1])
            # 内核现势（hooks 清零＝adapters 分派腿逐字节现势·P-1 甲回退载体）
            kout = kernel_snapshot(c)
            # 插件本体直调（独立于内核缓存＝每次现取）
            pout = lp.provide_engine_live(dict(c))
            if canon(kout) != canon(pout) or kout is None and label != "garbage-body":
                # garbage 臂两径都应 None＝对等即绿；其余臂 None＝夹具红
                fails.append("T1 %s: kernel=%r plugin=%r" % (label, kout, pout))
        finally:
            srv.shutdown()
            srv.server_close()
    # probe-key 文件臂：env 缺位→engine_metrics_key_file 读档→Authorization 上送
    keyf = os.path.join(SCRATCH, "probe-key.txt")
    with open(keyf, "w", encoding="utf-8") as f:
        f.write("sekrit-probe-key\n")
    srv = start_fake_engine({"/metrics": (200, LINEAGE_DICT)},
                            require_auth="Bearer sekrit-probe-key")
    try:
        c = {"engine_backend": "basalt",
             "upstream": "http://127.0.1.1:%d" % srv.server_address[1],
             "engine_metrics_key_file": "probe-key.txt",
             "config_dir": SCRATCH}
        kout = kernel_snapshot(c)
        pout = lp.provide_engine_live(dict(c))
        if kout is None or canon(kout) != canon(pout):
            fails.append("T1 probe-key-file: kernel=%r plugin=%r" % (kout, pout))
    finally:
        srv.shutdown()
        srv.server_close()
    # 失联臂：上游端口关闭＝两径 None（缺席不猜）
    dead = start_fake_engine({"/metrics": (200, LINEAGE_DICT)})
    port = dead.server_address[1]
    dead.shutdown()
    dead.server_close()
    c = {"engine_backend": "basalt", "upstream": "http://127.0.1.1:%d" % port}
    kout, pout = kernel_snapshot(c), lp.provide_engine_live(dict(c))
    if kout is not None or pout is not None:
        fails.append("T1 dead-engine: kernel=%r plugin=%r (both must be None)"
                     % (kout, pout))
    return fails


def t2():
    fails = []
    srv = start_fake_engine({"/metrics": (200, LINEAGE_DICT)})
    try:
        c = {"engine_backend": "basalt",
             "upstream": "http://127.0.1.1:%d" % srv.server_address[1]}
        calls = []

        def counting_provider(cfg_c):
            calls.append(1)
            return lp.provide_engine_live(cfg_c)

        hr.clear_hooks()
        cp._engine_live_cache = None
        hr.register_hook("engine_live_provider", counting_provider,
                         "selftest-llmprobe")
        s1 = cp._engine_live_snapshot(c)
        s2 = cp._engine_live_snapshot(c)
        if s1 != {"capacity": 4, "active": 1, "queued": 2} or s2 != s1:
            fails.append("T2 snapshot face: s1=%r s2=%r" % (s1, s2))
        if len(calls) != 1:
            fails.append("T2 provider ran %d times (TTL cache must absorb the "
                         "2nd query＝插件不绕缓存)" % len(calls))
        if cp._engine_live_cache is None or cp._engine_live_cache[1] != s1:
            fails.append("T2 provider hit did NOT write kernel TTL cache: %r"
                         % (cp._engine_live_cache,))
        # 插件本体自身零缓存＝连续两次直调＝引擎两次命中（自证本件不绕内核缓存面）
        cp._engine_live_cache = None
        hr.clear_hooks()
        hits_before = _FakeEngine.hits
        lp.provide_engine_live(dict(c))
        lp.provide_engine_live(dict(c))
        if _FakeEngine.hits - hits_before != 2:
            fails.append("T2 plugin must carry NO cache of its own (2 direct "
                         "calls must hit engine twice): delta=%d"
                         % (_FakeEngine.hits - hits_before))
    finally:
        hr.clear_hooks()
        cp._engine_live_cache = None
        srv.shutdown()
        srv.server_close()
    return fails


def t3():
    fails = []
    srv = start_fake_engine({"/metrics": (200, LINEAGE_DICT)})
    try:
        c = {"engine_backend": "basalt",
             "upstream": "http://127.0.1.1:%d" % srv.server_address[1]}
        want = {"capacity": 4, "active": 1, "queued": 2}
        base = kernel_snapshot(c)          # adapters 现势基线
        if base != want:
            fails.append("T3 adapters baseline: %r" % (base,))
        cp._engine_live_cache = None

        def boom(cfg_c):
            raise RuntimeError("probe-explodes")

        hr.register_hook("engine_live_provider", boom, "selftest-llmprobe")
        buf = io.StringIO()
        with redirect_stdout(buf):
            got = cp._engine_live_snapshot(c)
        hr.clear_hooks()
        if canon(got) != canon(want):
            fails.append("T3 exploding provider must fall back to adapters "
                         "byte-identical: %r" % (got,))
        if "engine_live_provider raised" not in buf.getvalue():
            fails.append("T3 attribution line missing: %r" % buf.getvalue())
    finally:
        hr.clear_hooks()
        cp._engine_live_cache = None
        srv.shutdown()
        srv.server_close()
    return fails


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
    """ast 字符串常量面（docstring 除外＝文档自述字样不入机检判定面）."""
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


def t4():
    fails = []
    # S-1＝插件本体：import 面 ⊆ stdlib＝零内核模块零动态 import 字样
    src1 = open(PROBE_FILE, encoding="utf-8").read()
    if "__import__" in src1 or "importlib" in src1:
        fails.append("T4 llm_probe.py: dynamic-import wording present")
    tree1, roots1 = _import_roots(PROBE_FILE)
    outside = sorted(r for r in roots1 if r not in sys.stdlib_module_names)
    if outside:
        fails.append("T4 llm_probe.py import roots outside stdlib: %s" % outside)
    kernel_mods = {"collector_proxy", "hook_registry", "plugin_registry",
                   "plugin_bootstrap", "keyauth", "paths", "monitor_ext",
                   "env_probe", "env_profile", "keys_pull", "ledger_watchdog",
                   "observability_container"}
    if roots1 & kernel_mods:
        fails.append("T4 llm_probe.py imports kernel modules: %s"
                     % sorted(roots1 & kernel_mods))
    # S-2＝装载腿：零 __import__/importlib/名册查表＝静态显式 import 白名单枚举在场
    src2 = open(BOOT_FILE, encoding="utf-8").read()
    if "__import__" in src2 or "importlib" in src2:
        fails.append("T4 plugin_bootstrap.py: dynamic-import wording present")
    tree2, roots2 = _import_roots(BOOT_FILE)
    plugin_imports = []
    for n in ast.walk(tree2):
        if isinstance(n, ast.Import):
            plugin_imports += [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module:
            plugin_imports.append(n.module + ("" if not n.names else ""))
    static_plugin = [m for m in plugin_imports if m.split(".")[0] == "plugins"]
    # 【随修注 B-UNIGW-8188-HANDLER-20261215 S-2·主理批复选型一在册＝装载腿
    # handler 臂静态显式两枚（comfy_split 申报面＋runtime 面）＝白名单唯一一枚
    # 滚三枚＝沿 CONSUME 随修注口径＝合法扩非弱化＝零动态装载语义不变；
    # selftest_consume_legs C7 同名针同笔滚＝两册镜像一致性随票收口】
    if static_plugin != ["plugins.comfy_split.plugin_declaration",
                         "plugins.comfy_split.split_gateway",
                         "plugins.llm_probe"]:
        fails.append("T4 plugin_bootstrap.py static plugin import whitelist "
                     "drift: %s" % static_plugin)
    # 名册查表负锁＝装载腿代码面零配置键读取（文档自述字样居 docstring＝不入
    # 机检判定面＝沿 bzone T5 注口径）。
    # 【随修注 TK-UNIGW-CONSUME-20261214-1·主理授权＝import plugin_registry
    # 全文字样负锁滚更为非 stdlib import 根闭集钉＝T4 原语义前提＝装载腿零申报
    # 消费＝被本票 G-C1 甲（接线段落本件＝只经 load_declarations 公开 API）推翻
    # ＝负锁按新闭集滚更＝非弱化＝闭集仍机械可判；plugins 根归上方静态白名单针
    # 恰一枚管＝backend_plugins 字样负锁保留不动＝接线腿零键名字面＝该锁仍成立】
    _nonstd = sorted(r for r in roots2 if r not in sys.stdlib_module_names)
    if set(_nonstd) - {"hook_registry", "plugin_registry", "gate_registry",
                       "plugins"}:
        fails.append("T4 plugin_bootstrap.py import roots outside kernel-family "
                     "closed set: %s" % _nonstd)
    nd_consts = _non_docstring_consts(tree2)
    if any("backend_plugins" in s for s in nd_consts):
        fails.append("T4 plugin_bootstrap.py code face references "
                     "backend_plugins config key＝名册查表零在场钉破")
    # 主链内核件对插件包零 import（红线射程①甲＝collector_proxy/hook_registry 面）
    for f in ("collector_proxy.py", "hook_registry.py"):
        s = open(os.path.join(ROOT, "gateway", f), encoding="utf-8").read()
        if "plugins.llm_probe" in s or "import plugins" in s:
            fails.append("T4 kernel mainline %s imports plugin package" % f)
    return fails


def t5():
    fails = []
    src1 = open(PROBE_FILE, encoding="utf-8").read()
    # 口径字面钉＝随迁原文按 case-insensitive＋空白归一对齐（票 §七 O2 观察白纸＝
    # 原 docstring 换行断词＝逐字连写不在场＝对齐口径判定＝随迁原文零改直证）
    flat = " ".join(src1.split()).lower()
    for needle in ("never guessed", "never from its startup-config",
                   "proxyhandler", "rev17l"):
        if needle not in flat:
            fails.append("T5 rev17l 口径字样缺位: %r" % needle)
    if "ProxyHandler({})" not in src1:
        fails.append("T5 ProxyHandler({}) opener 腿缺位")
    # 写面零＝对引擎只 GET＝零 POST 字样（ast 非 docstring 常量面直证＝文档自述
    # 「零 POST」字样居 docstring＝判定面外＝沿 bzone T5 注口径）
    tree1, _ = _import_roots(PROBE_FILE)
    nd1 = _non_docstring_consts(tree1)
    if any("POST" in s for s in nd1):
        fails.append("T5 POST wording in plugin code face")
    tree1, _ = _import_roots(PROBE_FILE)
    method_calls = [n for n in ast.walk(tree1)
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                    and n.func.attr in ("post", "put", "delete", "patch",
                                        "putrequest", "putheader")]
    if method_calls:
        fails.append("T5 non-GET call surface in plugin: %d" % len(method_calls))
    return fails


def t6():
    fails = []
    # source 归因字符串常量在场（ast 常量面）
    tree2, _ = _import_roots(BOOT_FILE)
    consts = {n.value for n in ast.walk(tree2)
              if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    if "plugin:llm-probe" not in consts:
        fails.append("T6 source literal 'plugin:llm-probe' absent in "
                     "plugin_bootstrap constants")
    # 装载态＝get_hook 在岗＝身份等值＝插件入口本体
    hr.clear_hooks()
    n = pb.bootstrap_hooks()
    fn = hr.get_hook("engine_live_provider")
    if n != 1 or fn is not lp.provide_engine_live:
        fails.append("T6 bootstrap face: n=%r fn=%r (want plugin entry identity)"
                     % (n, fn))
    # 零装载态＝get_hook 恒 None（插件缺位/未装载＝现势对等面）
    hr.clear_hooks()
    if hr.get_hook("engine_live_provider") is not None:
        fails.append("T6 zero-load face: get_hook not None after clear")
    # 装载失败臂＝fail-soft 永不 raise 直证＝损坏插件模块夹具＝一行归因＋零注册
    srcdir = os.path.join(SCRATCH, "loadfail")
    fake_pkg = os.path.join(srcdir, "plugins")
    os.makedirs(fake_pkg, exist_ok=True)
    open(os.path.join(fake_pkg, "__init__.py"), "w").close()
    with open(os.path.join(fake_pkg, "llm_probe.py"), "w",
              encoding="utf-8") as f:
        f.write('raise ImportError("simulated broken plugin module")\n')
    saved_path = list(sys.path)
    try:
        # 子进程装载链＝srcdir 的损坏 plugins 包遮蔽真包（后插者靠前）＝真装载腿
        # 面对 ImportError 族＝fail-soft 兜＝读数应为 "0 None"（零注册＋get_hook None）
        import subprocess
        # TK-STRUCT-PLUGINS-HOIST-20261230-1 随修：plugin_bootstrap 顶层
        # 仓根插入居首，子进程插序须 gateway→srcdir→仓根（仓根在 srcdir
        # 之后＝损坏 plugins 包居首遮蔽真包，bootstrap_hooks 仍 fail-soft
        # 兜零注册；仓根前插时真包遮蔽损坏包＝装载成功返回 1 误判）。
        r = subprocess.run([sys.executable, "-c",
                            "import sys\n"
                            "sys.path.insert(0, %r)\n"
                            "sys.path.insert(0, %r)\n"
                            "sys.path.insert(0, %r)\n"
                            "import plugin_bootstrap as pb\n"
                            "n = pb.bootstrap_hooks()\n"
                            "import hook_registry as hr\n"
                            "print(n, hr.get_hook('engine_live_provider'))\n"
                            % (ROOT, srcdir, os.path.join(ROOT, "gateway"))],
                           capture_output=True, text=True, timeout=30)
        if "0 None" not in r.stdout:
            fails.append("T6 broken-plugin arm: want '0 None' got %r (stderr=%r)"
                         % (r.stdout.strip(), r.stderr.strip()[:300]))
    finally:
        sys.path[:] = saved_path
        hr.clear_hooks()
    return fails


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH, exist_ok=True)
    try:
        for label, fn in (("T1 供值等价钉（夹具全臂×插件 vs 内核 adapters 逐字节对等）", t1),
                          ("T2 TTL 不绕钉（provider 不二跑＋仍写内核缓存＋插件零自缓存）", t2),
                          ("T3 fail-soft 钉（provider 炸→adapters 现势对等＋归因行）", t3),
                          ("T4 红线钉（S-1 import 面 stdlib 闭集＋S-2 零动态 import＋主链零插件 import）", t4),
                          ("T5 口径字面钉（rev17l 字样＋写面零 GET-only）", t5),
                          ("T6 注册归因钉（source 字面＋身份等值＋零装载态 None＋坏模块 fail-soft）", t6)):
            fails = fn()
            if fails:
                for f in fails:
                    rec(label, False, f)
            else:
                rec(label, True)
    finally:
        hr.clear_hooks()
        cp._engine_live_cache = None
        shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS), len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

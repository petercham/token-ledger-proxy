#!/usr/bin/env python3
"""TK-UNIGW-HOOK-20261213-1 守卫册：B 区挂点化（T1–T7·exit≠0 即红）.

判据真源＝票 §②S-3 T1-T7＋§三 G1/G7/G8；终裁在册＝H-1 甲（挂点闭集四枚＝
absorb_plan／absorb_rewrite／absorb_synth_message／engine_live_provider）＋
载体①（注册原语只接受内核族显式调用＝本票无声明式申报载体）；随修注①效力
面值＝挂点返回值在场（含假值）即终值、仅 None＝缺位/异常→内核默认（`or`
回退禁用、判缺 `is None`）＝T1 falsy 钉＋T2 异常归因钉；随修注②＝G6 面值 10
＝本册外收口读数（非本册断言面）。

免真机 in-process 形制（沿 selftest_seq_leg 先例＝零端口、零代理实例）＝
`import collector_proxy` 直实例化夹具：
  GWABSORB＝纯函数级三形状夹具（fit/synth/anchor-miss）＝复用 INTK-0080
    钉句语义（FIT/ROOM/PATCH 句＋N/M/C/R 数值自跑重写＝不 import
    selftest_proxy＝票 §②S-3 T1 白纸）；
  引擎观察＝upstream 指到本机一次性 http.server 假引擎（/metrics JSON
    lineage 形状＝basalt 默认 adapter＝零真机引擎面），跑毕关停。
临时件＝仓根 .scratch/TK-UNIGW-HOOK-20261213-1/guard/（先例＝selftest_meter_exit
SCRATCH 制），跑毕自清。

T1 缺位对等钉＝零注册时 GWABSORB 三形状（fit/synth/anchor-miss）与引擎观察
   adapters 读数＝改动前逐字节对等（现码锚面＝_overflow_plan/_anthropic_overflow/
   _fit_rewrite 与 _live_lineage 输出钉死值）＋假值终值格＝问讯腿返回 False/
   空 dict（含假值在场）＝终值采纳＝非缺位语义（随修注①）。
T2 fail-soft 钉＝四挂点各注册一抛异常实现→四问讯腿读数＝内核默认逐字节对等
   ＋stdout 归因行各一行在场（[gateway] hook <id> raised）。
T3 闭集形状钉＝register_hook("not-a-hook")＝drop（返回 False）＋归因行＋
   get_hook 仍 None；fn 不可调用＝同款 drop。
T4 热路径钉＝engine_live 挂点命中臂仍写 TTL 缓存（第二次快照不触发 provider
   二跑＝夹具计数断言）＋假值快照终值格（返回 {}＝TTL 写入 {}＝第二次仍不二跑）。
T5 红线钉＝ast 扫 hook_registry.py＋collector_proxy.py：动态 import 字样
   （__import__/importlib）零出现；hook_registry import 根 ⊆ stdlib；
   hook_registry 零插件代码 import（插件代码＝仓外 backend-plugin/v0 申报
   件＝其 import 根必落 stdlib 之外＝由 ⊆ stdlib 负锁覆盖＝登记级口径）。
   注：hook_registry 注释面含中文「插件」字样＝红线自述文本（G7 输出＝空
   违规集＝违规集按 import/调用点名判＝如实登记见回执）。
T6 挂点号漂移钉＝HOOK_IDS 码面值集与 collector_proxy.py 问讯字面（ast 常量
   提取）对读＝漂移即红（码面↔问讯两面＝单真源防三源沿 OBS T3 先例）。
T7 词表纯度钉＝ast 扫 hook_registry.py 字符串常量集 ⊆ HOOK_IDS ∪ 归因文案
   族（域语义词零入件＝与 K-6 禁查词表两立律镜像＝英文插件/域词汇表扫描）。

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

HOOKS_FILE = os.path.join(ROOT, "gateway", "hook_registry.py")
PROXY_FILE = os.path.join(ROOT, "gateway", "collector_proxy.py")
SCRATCH = os.path.join(ROOT, ".scratch", "TK-UNIGW-HOOK-20261213-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


# ---- INTK-0080 钉句语义自跑（不 import selftest_proxy＝票 §②S-3 T1 白纸）----
OVF_N, OVF_M, OVF_C, OVF_R = 200000, 70000, 262144, 62136
FIT_SENTENCE = ("request exceeds the context window: prompt (%d tokens) + max tokens (%d) "
                "exceeds the context (%d); requests are never truncated. Send a smaller "
                "max_tokens (at most %d here), or start the server with --fit-max-tokens "
                '(or set "fit-max-tokens": true in the "engine" section or a model entry '
                "of the --config file) to shorten it to the room left"
                % (OVF_N, OVF_M, OVF_C, OVF_R))
ROOM_SENTENCE = ("request exceeds the context window: prompt (%d tokens) leaves no room "
                 "to answer in the context (%d); requests are never truncated"
                 % (OVF_N, OVF_C))
FIT_BODY = json.dumps({"error": {"type": "invalid_request_error", "message": FIT_SENTENCE}}).encode()
ROOM_BODY = json.dumps({"error": {"type": "invalid_request_error", "message": ROOM_SENTENCE}}).encode()
GARBAGE_BODY = b"this is not json at all"


def run_leg(leg_id, args, kernel_default, hook=None):
    """问讯腿读数＝(腿返回, 归因输出)；hook=None＝零注册缺位面."""
    hr.clear_hooks()
    if hook is not None:
        hr.register_hook(leg_id, hook, "selftest-bzone")
    buf = io.StringIO()
    with redirect_stdout(buf):
        got = cp._hook_query(leg_id, args)
    return got, buf.getvalue()


# ---- fake engine (T4): one-shot local /metrics lineage server --------------
class _FakeEngine(BaseHTTPRequestHandler):
    hits = 0

    def do_GET(self):
        _FakeEngine.hits += 1
        body = json.dumps({"live": {"slots": {"total": 4, "active": 1, "queue_depth": 2}}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def start_fake_engine():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _FakeEngine)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv


def live_snapshot_via_adapters(cfg_c):
    """adapters 现势读数（清 TTL 缓存后直调）."""
    cp._engine_live_cache = None
    return cp._engine_live_snapshot(cfg_c)


# ---------------------------------------------------------------------------
def t1():
    fails = []
    # 缺位＝现路径逐字节现势＝现码锚输出钉死值
    plan_fit = cp._overflow_plan(FIT_BODY, "/v1/chat/completions", {"max_tokens": OVF_M})
    if plan_fit != ("fit", OVF_N, OVF_M, OVF_C, OVF_R):
        fails.append("T1 fit plan drift: %r" % (plan_fit,))
    rew = cp._fit_rewrite({"max_tokens": OVF_M}, "/v1/chat/completions", OVF_R)
    if rew is None or rew[0].get("max_tokens") != OVF_R or rew[1] != OVF_M:
        fails.append("T1 fit rewrite drift: %r" % (rew,))
    plan_synth = cp._overflow_plan(ROOM_BODY, "/v1/chat/completions", {})
    if plan_synth != ("synth", OVF_N, None, OVF_C):
        fails.append("T1 synth plan drift: %r" % (plan_synth,))
    anth = cp._anthropic_overflow(OVF_N, OVF_C, None, "ORIG")
    want_anth = ("prompt is too long: %d tokens > %d maximum; ORIG"
                 % (OVF_N, OVF_C - cp._CTX_SLACK - 1))
    if anth != want_anth:
        fails.append("T1 anthropic wording drift: %r" % (anth,))
    if cp._overflow_plan(GARBAGE_BODY, "/v1/chat/completions", {}) is not None:
        fails.append("T1 anchor-miss must stay None")
    # 问讯腿缺位面＝四枚恒 None（零注册＝现势＝get_hook 恒 None）
    for leg_id, args in (("absorb_plan", (FIT_BODY, "/v1/chat/completions", {})),
                         ("absorb_rewrite", ({}, "/v1/chat/completions", 1)),
                         ("absorb_synth_message", (1, 2, 3, "x")),
                         ("engine_live_provider", ({},))):
        got, out = run_leg(leg_id, args, None)
        if got is not None or out != "":
            fails.append("T1 leg %s zero-registration face: got=%r out=%r" % (leg_id, got, out))
    # falsy 在场即终值格（随修注①＝仅 None＝缺位）
    for falsy in (False, 0, "", {}, []):
        got, out = run_leg("absorb_plan", (FIT_BODY, "/x", {}), None, hook=lambda *a: falsy)
        if got is not falsy:
            fails.append("T1 falsy-not-terminal for %r: got=%r" % (falsy, got))
    return fails


def t2():
    fails = []

    def boom(*a):
        raise RuntimeError("hook-body-explodes")

    # 四挂点各注册一抛异常实现→问讯腿读数 None＝调用侧走内核默认（上面 T1
    # 钉死值＝默认路径输出逐字节对等面由 T1 现码锚直证；此处直证腿吞异常＋归因）
    for leg_id in hr.HOOK_IDS:
        got, out = run_leg(leg_id, (None,) * 3, None, hook=boom)
        if got is not None:
            fails.append("T2 %s exploding hook leaked %r" % (leg_id, got))
        if ("[gateway] hook %s raised RuntimeError" % leg_id) not in out:
            fails.append("T2 %s attribution line missing: %r" % (leg_id, out))
    # 内核默认仍可达＝问讯腿异常吞后 plan 走内核
    hr.register_hook("absorb_plan", boom, "selftest-bzone")
    buf = io.StringIO()
    with redirect_stdout(buf):
        hook_side = cp._hook_query("absorb_plan", (FIT_BODY, "/v1/chat/completions",
                                                   {"max_tokens": OVF_M}))
    kernel = cp._overflow_plan(FIT_BODY, "/v1/chat/completions", {"max_tokens": OVF_M})
    hr.clear_hooks()
    if hook_side is not None:
        fails.append("T2 exception should fall back to None (kernel default): %r" % (hook_side,))
    if hook_side is None and kernel != ("fit", OVF_N, OVF_M, OVF_C, OVF_R):
        fails.append("T2 kernel default after fail-soft drift: %r" % (kernel,))
    return fails


def t3():
    fails = []
    buf = io.StringIO()
    with redirect_stdout(buf):
        ok = hr.register_hook("not-a-hook", lambda *a: None, "selftest-bzone")
        got = hr.get_hook("not-a-hook")
    if ok is not False or got is not None:
        fails.append("T3 out-of-set register: ok=%r get=%r" % (ok, got))
    if "outside HOOK_IDS closed set -> dropped" not in buf.getvalue():
        fails.append("T3 attribution line missing: %r" % buf.getvalue())
    buf2 = io.StringIO()
    with redirect_stdout(buf2):
        ok2 = hr.register_hook("absorb_plan", "not-callable", "selftest-bzone")
        got2 = hr.get_hook("absorb_plan")
    if ok2 is not False or got2 is not None:
        fails.append("T3 non-callable register: ok=%r get=%r" % (ok2, got2))
    hr.clear_hooks()
    return fails


def t4():
    fails = []
    srv = start_fake_engine()
    port = srv.server_address[1]
    try:
        c = {"upstream": "http://127.0.0.1:%d" % port, "engine_backend": "basalt"}
        want = {"capacity": 4, "active": 1, "queued": 2}
        # adapters 现势基线（假引擎一击＝TTL 缓存写入）
        _FakeEngine.hits = 0
        base = live_snapshot_via_adapters(c)
        if base != want or _FakeEngine.hits != 1:
            fails.append("T4 adapters baseline: snap=%r hits=%d" % (base, _FakeEngine.hits))
        # 挂点命中臂＝provider 一击＋仍写 TTL 缓存（第二次问讯不触发 provider 二跑）
        calls = []

        def provider(cfg_c):
            calls.append(1)
            return {"capacity": 9, "active": 8, "queued": 7}

        hr.clear_hooks()
        cp._engine_live_cache = None
        hr.register_hook("engine_live_provider", provider, "selftest-bzone")
        s1 = cp._engine_live_snapshot(c)
        s2 = cp._engine_live_snapshot(c)
        if s1 != {"capacity": 9, "active": 8, "queued": 7} or s2 != s1:
            fails.append("T4 provider snapshot face: s1=%r s2=%r" % (s1, s2))
        if len(calls) != 1:
            fails.append("T4 provider ran %d times (TTL cache must absorb the 2nd query)" % len(calls))
        if cp._engine_live_cache is None or cp._engine_live_cache[1] != s1:
            fails.append("T4 provider hit did NOT write TTL cache: %r" % (cp._engine_live_cache,))
        # 假值快照终值格＝provider 返回 {}＝在场即终值＝TTL 写入 {}（非缺位不猜）
        hr.clear_hooks()
        cp._engine_live_cache = None
        hr.register_hook("engine_live_provider", lambda cfg_c: {}, "selftest-bzone")
        s3 = cp._engine_live_snapshot(c)
        if s3 != {} or cp._engine_live_cache[1] != {}:
            fails.append("T4 falsy provider snapshot must be terminal: %r" % (s3,))
        hr.clear_hooks()
        cp._engine_live_cache = None
        # provider 抛异常＝现 adapters 逐字节现势
        def bad(cfg_c):
            raise ValueError("probe-explodes")
        hr.register_hook("engine_live_provider", bad, "selftest-bzone")
        s4 = cp._engine_live_snapshot(c)
        hr.clear_hooks()
        if s4 != want:
            fails.append("T4 exploding provider must fall back to adapters: %r" % (s4,))
    finally:
        srv.shutdown()
        srv.server_close()
    return fails


def t5():
    fails = []
    srcs = {"hook_registry.py": open(HOOKS_FILE, encoding="utf-8").read(),
            "collector_proxy.py": open(PROXY_FILE, encoding="utf-8").read()}
    for fname, src in srcs.items():
        if "__import__" in src or "importlib" in src:
            fails.append("T5 %s: dynamic-import wording present" % fname)
    # hook_registry import 根 ⊆ stdlib（＝永不 import 主链件＝永不 import
    # 插件代码：插件代码＝仓外 backend-plugin/v0 申报件＝其根必落 stdlib 外
    # ＝由本负锁覆盖＝登记级口径见册头 T5 注）
    tree = ast.parse(srcs["hook_registry.py"])
    roots = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module:
            roots.add(n.module.split(".")[0])
    outside = sorted(r for r in roots if r not in sys.stdlib_module_names)
    if outside:
        fails.append("T5 hook_registry import roots outside stdlib: %s" % outside)
    banned = {"collector_proxy", "keyauth", "ledger_watchdog", "monitor", "monitor_ext"}
    if roots & banned:
        fails.append("T5 hook_registry banned imports: %s" % sorted(roots & banned))
    return fails


def t6():
    fails = []
    tree = ast.parse(open(PROXY_FILE, encoding="utf-8").read())
    lit = set()
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                and n.func.id == "_hook_query" and n.args
                and isinstance(n.args[0], ast.Constant)
                and isinstance(n.args[0].value, str)):
            lit.add(n.args[0].value)
    if lit != set(hr.HOOK_IDS):
        fails.append("T6 drift: code=%s queries=%s" % (sorted(hr.HOOK_IDS), sorted(lit)))
    # 挂点位计数钉（票 §②S-2＝插位 exact）：absorb_plan×2（调用点①responses
    # 面＋调用点②chat-first-400 面）／absorb_rewrite×1（调用点②）／
    # absorb_synth_message×1（调用点③anthropic 面）／engine_live_provider×1
    # （快照位④）＝五腿四号＝任何号出 0 或总数出 5 即漂移即红
    count = {}
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                and n.func.id == "_hook_query" and n.args
                and isinstance(n.args[0], ast.Constant)):
            count[n.args[0].value] = count.get(n.args[0].value, 0) + 1
    want_count = {"absorb_plan": 2, "absorb_rewrite": 1,
                  "absorb_synth_message": 1, "engine_live_provider": 1}
    if count != want_count:
        fails.append("T6 query-site counts: %s (want %s)" % (count, want_count))
    return fails


def t7():
    fails = []
    tree = ast.parse(open(HOOKS_FILE, encoding="utf-8").read())
    consts = [n.value for n in ast.walk(tree)
              if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    # 词表纯度＝域语义词零入件（沿 REG G7 引擎名族扫描先例＝英文词表面；
    # HOOK_IDS 四枚字面＝允许值豁免＝⊆ HOOK_IDS ∪ 归因文案族口径）
    vocab = ("collector_proxy", "model", "prompt", "token", "anthropic",
             "openai", "ledger", "metering", "vllm", "sglang", "llamacpp",
             "strata", "basalt", "keyauth", "monitor_ext", "chat",
             "completion", "messages", "completion_tokens")
    allowed = set(hr.HOOK_IDS)
    hits = sorted({(w, s) for s in consts if s not in allowed
                   for w in vocab if w in s.lower()})
    if hits:
        fails.append("T7 vocabulary hits in string constants: %s" % hits)
    return fails


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH, exist_ok=True)
    try:
        for label, fn in (("T1 缺位对等钉（三形状＋adapters 现势＋falsy 终值格）", t1),
                          ("T2 fail-soft 钉（四挂点抛异常→默认对等＋归因行）", t2),
                          ("T3 闭集形状钉（出集 drop＋归因＋get_hook None）", t3),
                          ("T4 热路径钉（provider 命中仍写 TTL＋假值终值＋异常回 adapters）", t4),
                          ("T5 红线钉（动态 import 字样零＋import 根 ⊆ stdlib）", t5),
                          ("T6 挂点号漂移钉（HOOK_IDS↔问讯字面两面＋插位计数）", t6),
                          ("T7 词表纯度钉（hook_registry 字符串常量域词零入件）", t7)):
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

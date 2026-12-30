#!/usr/bin/env python3
"""LLM 探针插件本体 v1（TK-UNIGW-LLMPROBE-20261214-1 S-1·P-3 甲落位）.

plugin_id = "llm-probe"（注册主键面·连字符）／模块名 = llm_probe（import 语法面）
＝一实两形白纸（票 §②写集注）。

本件＝引擎观察族三型解析本体（lineage 型／prom 型／llamacpp 型＋取数腿/引擎键/
仪表读数小件）＝自内核 collector_proxy.py 引擎观察族 :622-828 逐字节随迁（P-1 甲
双轨保留＝内核侧现势副本全在场＝本件＝插件侧同语义体＝漂移守卫＝守卫册 T1 双
fixture 逐字节对等钉）。

provider 入口＝provide_engine_live(c)＝挂点 engine_live_provider 签名＝入参
config dict、出 {capacity, active, queued} 或 None。注册方向＝内核族装载腿
gateway/plugin_bootstrap.py 静态显式 import 本件＋register_hook 显式调用
（载体①＝P-2 ①甲在册）＝本件对内核零 import＝依赖图单向（契约 §一 :49／架构书
§七 红线射程①甲读白纸）。

import 面硬钉＝stdlib 闭集＝永不 import 任何内核模块（含 hook_registry／
collector_proxy／paths）＝永不 import 插件代码。paths.expand_path 因此＝语义随迁
腿＝本件私有 _expand_path＝函数体逐字节随迁（stdlib 闭集硬钉下的受控随迁＝漂移
守卫＝T1 夹具含 engine_metrics_key_file 相对路径臂＝逐字节对等钉覆盖）。

TTL 缓存归内核＝本件零缓存零读写（永不读写内核 _engine_live_cache／永不自带缓存）
＝缓存判定与写入腿在内核挂点位原位不动（HOOK 票 S-2 既裁语义）＝插件不绕缓存打
热路径。2s 超时预算随迁（_engine_fetch timeout=2）。

写面零硬钉＝本件对引擎只 GET 零 POST 零控制面调用（契约 §四 只读不反向＝
MONITOR-ZONE 边界①）。

口径随迁零走样硬钉（rev17l＝DEC-HOST-20261208-NAS-CONTRACT-FROZEN 同源）＝
「只吃引擎自报端点·永不吃启动配置·永不猜」＝provide_engine_live docstring 逐字
随迁内核 _engine_live_snapshot docstring（never guessed／never from startup-config
／ProxyHandler 字样在场＝守卫册 T5 字面钉）。任何失败→None（缺席不猜）。
"""
import json
import os
from urllib import request as urlreq


# ---- paths.expand_path 语义随迁腿（函数体逐字节＝def 行改名一枚＝白纸见册头）----
# PKG_DIR ＝仓根（@pkg 基准）＝本件在 plugins/ 下＝上跳两枚＝paths.py（gateway/
# 下上跳两枚）同实（TK-STRUCT-PLUGINS-HOIST-20261230-1：三级→两级）。
PKG_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _expand_path(value, config_dir=None):
    """Turn one path value from config into a portable absolute path."""
    if value is None:
        return None
    s = str(value).strip()
    if not s:
        return ""
    base = config_dir or PKG_DIR
    if s.startswith("@here"):
        rest = s[len("@here"):].lstrip("/\\")
        s = os.path.join(base, rest) if rest else base
    elif s.startswith("@pkg"):
        rest = s[len("@pkg"):].lstrip("/\\")
        s = os.path.join(PKG_DIR, rest) if rest else PKG_DIR
    elif s.startswith("@home"):
        rest = s[len("@home"):].lstrip("/\\")
        s = os.path.join(os.path.expanduser("~"), rest) if rest else os.path.expanduser("~")
    elif s == "~" or s.startswith("~/") or s.startswith("~\\"):
        s = os.path.expanduser(s)
    # Plain relative paths must resolve against the CONFIG FILE's directory,
    # not the process CWD. @here / @pkg / @home / ~ already produced an
    # absolute path above, so this branch only affects bare "data"-style values.
    if not os.path.isabs(s) and not os.path.splitdrive(s)[0]:
        s = os.path.join(base, s)
    return os.path.normpath(os.path.abspath(s))


def _prom_gauge(text, name):
    """Sum one Prometheus gauge family across its label sets (engines tag the
    same gauge per model_name). Pure text parse, zero deps: the gateway must
    never need the prometheus_client package. Absent/garbage -> None."""
    total = None
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, val = line.partition(" ")
        if key.split("{", 1)[0] != name:
            continue
        try:
            v = float(val)
        except ValueError:
            continue
        total = v if total is None else total + v
    if total is None:
        return None
    return int(total) if total == int(total) else total


def _engine_key(c):
    """Probe key for engine status endpoints: env tier then file tier (same
    discipline as the engine's --api-key-file). Probe-only: the relay still
    never injects it unless upstream_key_env says so."""
    key = os.environ.get(c.get("upstream_key_env", ""), "").strip()
    if not key:
        raw_f = c.get("engine_metrics_key_file")
        if raw_f:
            try:
                with open(_expand_path(raw_f, c.get("config_dir")),
                          encoding="utf-8") as f:
                    key = f.readline().strip()
            except Exception:
                key = ""
    return key


def _engine_fetch(c, opener, path):
    """GET upstream+path with the probe key; (text) or None on any failure."""
    try:
        headers = {}
        key = _engine_key(c)
        if key:
            headers["Authorization"] = key if key.lower().startswith("bearer ") \
                else "Bearer " + key
        req = urlreq.Request(c["upstream"].rstrip("/") + path, headers=headers)
        with opener.open(req, timeout=2) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def _pos(v):
    return v if isinstance(v, int) and not isinstance(v, bool) and v >= 0 else None


def _live_lineage(c, opener):
    """Strata-lineage engines (official Strata AND its Basalt fork): JSON
    /metrics -> live.slots. Dict shape {total, active, queue_depth} (Basalt
    0.5.5/0.7.1); list shape = one entry per slot (Strata BATCHING docs), so
    capacity = len and active counts entries whose state is not idle. Both
    stay engine-REPORTED; the engine.batch_slots tier is the shape fallback."""
    body = _engine_fetch(c, opener, "/metrics")
    if body is None:
        return None
    try:
        m = json.loads(body)
    except Exception:
        return None
    live = m.get("live") or {}
    slots = live.get("slots")
    total = active = queued = None
    if isinstance(slots, dict):
        total = _pos(slots.get("total"))
        active = _pos(slots.get("active"))
        queued = _pos(slots.get("queue_depth"))
    elif isinstance(slots, list):
        total = len(slots)
        states = [s.get("state") for s in slots if isinstance(s, dict)]
        if any(st is not None for st in states):
            active = sum(1 for st in states if st and st != "idle")
    else:
        total = _pos((m.get("engine") or {}).get("batch_slots"))
    if total is None and active is None and queued is None:
        return None
    return {"capacity": total, "active": active, "queued": queued}


def _live_prom(c, opener, running_name, waiting_name):
    """Continuous-batching engines that self-report Prometheus text gauges
    (vLLM, SGLang). Capacity is NOT in their metrics (it is a launch-level
    cap: max_num_seqs / max_running_requests) — a declared engine_capacity
    config value fills it, otherwise it stays absent. Never guessed."""
    body = _engine_fetch(c, opener, "/metrics")
    if body is None:
        return None
    active = _prom_gauge(body, running_name)
    queued = _prom_gauge(body, waiting_name)
    if active is None and queued is None:
        return None
    return {"capacity": _pos(c.get("engine_capacity")),
            "active": active, "queued": queued}


def _live_llamacpp(c, opener):
    """llama.cpp llama-server: /metrics (--metrics) gauges for active/deferred;
    capacity from GET /slots (--slots): one entry per slot. Declared
    engine_capacity fills in only if /slots is off."""
    body = _engine_fetch(c, opener, "/metrics")
    active = queued = None
    if body is not None:
        active = _prom_gauge(body, "llamacpp:requests_processing")
        queued = _prom_gauge(body, "llamacpp:requests_deferred")
    total = None
    slots_body = _engine_fetch(c, opener, "/slots")
    if slots_body is not None:
        try:
            s = json.loads(slots_body)
            if isinstance(s, list):
                total = len(s)
        except Exception:
            pass
    if total is None:
        total = _pos(c.get("engine_capacity"))
    if total is None and active is None and queued is None:
        return None
    return {"capacity": total, "active": active, "queued": queued}


_LIVE_PROM_NAMES = {            # backend -> (running gauge, waiting gauge)
    "vllm": ("vllm:num_requests_running", "vllm:num_requests_waiting"),
    "sglang": ("sglang:num_running_reqs", "sglang:num_queue_reqs"),
}


def provide_engine_live(c):
    """rev17l onwards (user rulings 2026-12-08): the engine's OWN live
    readings — pool capacity, how many requests are active, how many queue
    INSIDE the engine — normalised to {capacity, active, queued} from the
    engine's own status endpoints, never from its startup-config file (key
    names are the engine's internal business and churn across versions).

    This snapshot has per-backend adapters. The NAS talks ONLY to
    the gateway; the gateway is the normaliser. Backends by the config's
    engine_backend label: strata | basalt (JSON lineage), vllm | sglang
    (Prometheus gauges), llamacpp (gauges + /slots). Unknown label ->
    content-sniff: JSON lineage shape first, then any known Prometheus gauge
    family seen in the body. A gauge we cannot see stays null (absent), never
    guessed — vLLM/SGLang carry no capacity gauge, so that one comes from the
    declared engine_capacity config key or is absent.

    Best-effort display surface: ANY failure (engine down, key missing,
    shape changed) -> None. TTL-cached (2s). NEVER on the request relay
    hot path.
    

    [插件侧入口＝挂点 engine_live_provider＝provider 签名＝入参 config dict、
    出 {capacity, active, queued} 或 None；TTL 缓存判定/写入腿归内核挂点位（本件零缓存）；
    内核 adapters 分派回落腿 P-1 甲双轨保留＝本件缺位/异常＝现势逐字节回退。]
    """
    # ProxyHandler({}): a machine-level HTTP_PROXY must never fake this
    # probe (known 502 forgery trap on this host).
    opener = urlreq.build_opener(urlreq.ProxyHandler({}))
    backend = str(c.get("engine_backend") or "basalt").strip().lower()
    snap = None
    try:
        if backend in ("basalt", "strata"):
            snap = _live_lineage(c, opener)
        elif backend in _LIVE_PROM_NAMES:
            snap = _live_prom(c, opener, *_LIVE_PROM_NAMES[backend])
        elif backend in ("llamacpp", "llama.cpp"):
            snap = _live_llamacpp(c, opener)
        else:                                   # unknown label: sniff, don't guess
            body = _engine_fetch(c, opener, "/metrics")
            if body is not None:
                stripped = body.lstrip()
                if stripped.startswith("{"):
                    snap = _live_lineage(c, opener)
                else:
                    candidates = list(_LIVE_PROM_NAMES.values()) + [
                        ("llamacpp:requests_processing", "llamacpp:requests_deferred"),
                    ]
                    for running, waiting in candidates:
                        a, q = _prom_gauge(body, running), _prom_gauge(body, waiting)
                        if a is not None or q is not None:
                            snap = {"capacity": _pos(c.get("engine_capacity")),
                                    "active": a, "queued": q}
                            break
    except Exception:
        snap = None                       # engine down / no key / new shape: absent, no guess
    return snap

# -*- coding: utf-8 -*-
"""comfy_gateway.py - the standing facade of the ComfyUI split gateway (rev17c).

Virtual port 8188 (standard ComfyUI port) is the ONLY outward door (federation law: the real segment
hosts bind loopback and stay LAN-invisible). A client posts a full H3 graph to
/prompt exactly like it would to a single instance; the facade splits a known
template graph deterministically into T -> D -> V, dispatching to the hosts
registered in gateway_profile.json (A = D @ 1101, B = T+V @ 2001), bridging
through the official Save/Load latent + conditioning cache nodes on disk.
Unknown graphs fall back: the whole graph is passed through to host A, so the
facade never loses functionality it cannot segment.

HTTP surface (post-and-poll clients):
  POST /prompt   {"prompt": graph, "client_id": ...} -> {"prompt_id": uuid}
  GET  /history  / GET /history/{pid}   GET /queue
  GET  /view?... proxied to the V host   GET /object_info /system_stats -> A
  POST /free /interrupt  broadcast to both hosts
  GET  /facade_status    diagnostics
  GET  /ws?clientId=     minimal events (status/execution_start/success/error)

One job at a time (serial lane). B is model-freed between T and V (pipe3
policy). Cache bridges live in .work/facade_cache, cleaned after a job.
Single instance: service_guard marker `facade` (43179) + port 8188.

Watchlist contract (ticket TK-F-20261123-2 rev2, user ruling 2026-11-23):
GET /watchlist hands the external watchdog the list of doors to guard --
one entry per segment host: its port plus the ABSOLUTE PATH of its own
self-contained launch script (script holds all params and its own
single-instance gate). The watchdog probes and relaunches straight from
that list; instance order/placement/timing stay inside this gateway's
profile. The only sequencing the watchdog may apply is type-level (LLM
backends first, this gateway's family after) -- never host-to-host.
Order in the list is advisory only.
"""
import argparse
import asyncio
import functools
import hashlib
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from collections import deque

import aiohttp
from aiohttp import web
from aiohttp.web import AppRunner, TCPSite  # blade 4-A: explicit runner/sites

import env

# ---------------------------------------------------------------------------
# profile face (blade 4-A, J-1 甲): mtime/size guarded cache — NOT a one-shot
# import-time read anymore. Guard semantics are the collector_proxy.py
# "mtime-guarded cache" precedent (token-ledger-proxy, L343-375): every call
# pays one cheap os.stat; while (mtime_ns, size) is unchanged the cached
# profile is reused with zero open and zero parse. When it changes, the
# reload runs profile.load() WITH the cheap fingerprint check (GPU/RAM/
# version/model-sizes): ProfileError or any other failure = the new file is
# rejected, the running face keeps the previous profile, and one attribution
# line is printed (path + reason, never the profile body).
# Lock-free discipline is the precedent's verbatim: the cache is one tuple
# rebound atomically (GIL); concurrent misses may parse twice (idempotent
# read, last-write-wins, no torn read) — adding a lock here would be the bug.
# The first read still happens at import and keeps the old shape: a missing
# profile = debug fallback, never a crash. D-1 (rev3): the fallback face and
# its two legacy port literals are the frozen blade-1..3 tier -- preserved
# verbatim ("registered as-is, not cleared"); the new-code ban (N3 mirror)
# applies to everything this blade adds, which carries zero such literals.
# ---------------------------------------------------------------------------
from profile import load as _load_profile  # noqa: E402
from profile import load_full as _load_profile_full  # noqa: E402  (TK-ARCH-20261202-2)

# TK-UNIGW-20261213-P1-PLUGIN T1 装载挂点＋T3 回读面（backend-plugin/v0 申报面）:
# 申报件＝gateway/plugin_declaration.json（插件自持申报面本体）＝装载器＝
# plugin_declaration.py（形状预检＋装载＋last-good 保旧 F-4 族＝漂移降格不
# 阻塞服务＝fail-open）。装载挂点＝main() 启动段（_declaration_refresh 一枚）；
# 申报缺位/被拒＝_DECL 保持 None/旧面＝现腿照跑＝天然回退面（票 §二-3 T1）。
import plugin_declaration as _plugin_decl  # noqa: E402
_DECL = None                # 当装申报面（None＝申报面缺位＝回退面在岗）


# T3 容器面域字面→申报回读（切缝④）：报文面值字面只居申报件 face_values 节；
# 本字典＝申报缺位/面值不咬合时的回退腿＝报文字节等价硬闸（不咬合＝现值照登
# ＝J5 判据构造性成立）。J4-d grep 面＝T3 枚举四枚函数段（随修注① 黄③乙案
# scope 定形），本回退腿居该 grep 面外＝白纸登记（面值名分归申报件）。
_DECL_FACE_DEFAULTS = {"engine": "comfyui", "domain_value": "comfy",
                       "facade_kind": "comfyui-split-facade",
                       "bench_id": "bench_gateway/v1"}


def _decl_face(key):
    """T3 回读腿＝申报 face_values → 与现值逐字节对表 → 等值方取申报值。
    申报缺位/键缺位/值不咬合＝回退现值＝报文零变硬闸（只换来源不换值）。"""
    v = _plugin_decl.face_value(_DECL, key)
    if v == _DECL_FACE_DEFAULTS.get(key):
        return v
    return _DECL_FACE_DEFAULTS[key]


def _declaration_refresh():
    """T1＝启动段装载（fail-open）：申报缺位/形状被拒＝现腿照跑（回退面）＋
    漂移归因 print-once＋归因账复用 facade_profile_events.jsonl（禁第二本账）。
    装载器自带 (mtime,size) 缓存＝热改申报件随下一次读面生效。"""
    global _DECL
    _DECL, _drifts = _plugin_decl.load_declaration(
        hosts=_HOSTS, event_writer=_profile_events_write)

_PROF = {}
_URLS = {}
_HOSTS = []
# TK-F-20261125-7 old-face retirement note (registration note, not a
# removal): the A_URL/B_URL name-keyed pair exits the split-path auxiliary
# landing chain — the T/V legs are archive-declaration-driven now
# (_aux_pick below). Every other consumer of this pair (h_view /
# h_object_info / h_system_stats / h_free / h_interrupt / run_passthrough /
# the startup banner, and the _profile_apply rebind lines) stays byte-level
# untouched under the J-25 pre-ruling.
A_URL = _URLS.get("A", "http://127.0.0.1:1101")
B_URL = _URLS.get("B", "http://127.0.0.1:2001")
_PROF_CACHE = None    # (path, (mtime_ns, size), prof|None, drifts|None) —
                      # one atomic rebind (TK-ARCH-20261202-2 注②: the 4th
                      # slot carries the degraded-face drifts summary;
                      # slot number itself is NOT a guard assertion face —
                      # "降格态可反查" is what the guard suite pins)
_REJECT_STAMP = None  # (path, guard, msg) of the last rejected read, print-once
_DEGRADE_STAMP = None  # (path, guard, drifts-tuple) print-once family (TK-ARCH-20261202-2)


def _profile_apply(prof):
    global _PROF, _URLS, _HOSTS, A_URL, B_URL
    _PROF = prof
    _URLS = {h["name"]: h["url"] for h in prof.get("hosts", [])}
    if prof.get("hosts"):
        _HOSTS = list(prof["hosts"])
    A_URL = _URLS.get("A", A_URL)
    B_URL = _URLS.get("B", B_URL)


_PROFILE_EVENTS = threading.Lock()  # profile-events writer lock (its own
                                    # file's lock; the admission writer
                                    # keeps _TIER_EVENTS, 两账本各司其职)
# 三账容器权威归属申报随动（TK-UNIGW-20261214-P4-KEYSPULL·§二-B2b）＝本锁
# 族独立零共锁律零变；容器权威面＝内核 Recorder 容器未就位时的本地兼容容器
# （申报全文见下方「三账分职」头注块＋具名交接缝 LEDGER_CONTAINER_AUTHORITY／
# ledger_container_authority()＝三账共用一枚·§五-2 裁定乙）。


def _profile_events_write(rec):
    """One reverse-lookup ledger for the profile face (TK-ARCH-20261202-2
    设计 §1.3): facade_profile_events.jsonl — an INDEPENDENT file, never
    mixed into facade_admission.jsonl (准入账本语义纯度·两账本各司其职先例).
    Writer shape = the _admission_ledger_write precedent (lock + append +
    failure prints, never raises)."""
    try:
        with _PROFILE_EVENTS:
            with open(os.path.join(env.work_dir(),
                                   "facade_profile_events.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[facade] profile events ledger write failed: %s" % exc,
              flush=True)
    return rec


def _profile_refresh():
    """Re-read the profile only when (mtime, size) changed. Never raises.

    TK-ARCH-20261202-2 分面装载腿: the read runs profile.load_full() —
    shape/hard-law failure still raises = the old rejection path byte-for-
    byte (keep the previous face, print-once). A (prof, drifts) return with
    drifts non-empty = degraded machine-face: the ROUTING face applies as
    normal (the 12-02 incident face retires — doors no longer wait for a
    probe recompile), plus one print-once attribution line and one reverse-
    lookup ledger row (facade_profile_events.jsonl, unlock_ref=probe_rerun).
    Drifts land in the cache's 4th slot (可反查; slot index not asserted).
    Stamp law: the same (path, guard, drifts) never re-prints/re-lands.

    Call sites: every semantic face handler at entry, the worker at pickup,
    the door patrol each cycle. Cost on the hit path = one os.stat.
    """
    global _PROF_CACHE, _REJECT_STAMP, _DEGRADE_STAMP
    path = env.PROFILE_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None            # file gone: keep the last good face
    cache = _PROF_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return                  # hit: zero open, zero parse (also known-bad)
    try:
        prof, drifts = _load_profile_full()  # 分面: shape raises, drifts don't
    except Exception as exc:
        msg = str(exc)[:300]
        stamp = (path, guard, msg)
        if _REJECT_STAMP != stamp:
            if cache is None or cache[2] is None:
                print("[facade] profile unavailable, fallback shape:", exc,
                      flush=True)
            else:
                print("[facade] profile reload rejected %s: %s -- keeping the "
                      "previous profile" % (path, msg), flush=True)
            _REJECT_STAMP = stamp
        _PROF_CACHE = (path, guard, None, None)
        return
    _REJECT_STAMP = None
    if drifts:
        dstamp = (path, guard, tuple(drifts))
        if _DEGRADE_STAMP != dstamp:
            print("[facade] profile face degraded %s: %s -- routing face "
                  "kept, machine face stale (rerun probe_gateway.py)"
                  % (path, "; ".join(drifts)[:300]), flush=True)
            _profile_events_write({
                "ts": int(time.time()), "event": "profile_face_degraded",
                "path": path, "drifts": [d[:300] for d in drifts],
                "routing": "kept", "unlock_ref": "probe_rerun"})
            _DEGRADE_STAMP = dstamp
    else:
        _DEGRADE_STAMP = None
    _PROF_CACHE = (path, guard, prof, drifts or None)
    _profile_apply(prof)


_profile_refresh()  # first read at import (same guarded path as later reloads)
if not _HOSTS:
    _HOSTS = [{"name": "A", "url": A_URL, "services": ["D"]},
              {"name": "B", "url": B_URL, "services": ["T", "V"]}]

# rev17d: the facade is the ONLY LAN door; segments stay loopback.
_SERVE_HOST = "0.0.0.0"
_SERVE_PORT = 8188

from cond_split import (build_t, build_dv, resolve_split_anchors,  # noqa: E402
                        vae_backfill_closure, _t_member_ids)  # TK-D-4 strip 腿回填豁免复用件
from split_graphs import (build_b, DECODE_SIDE,  # noqa: E402
                          v_dedicated_declares, resolve_cut_sampler)
import split_rules  # TK-F-20261126-3 S2：运行面拆分规则自洽件（gateway 内·零技能包依赖）
import safety_lines  # TK-RAM-20261201-32：资源安全线配置单装载器＋RAM 准入闸

# TK-RAM-20261201-32 装载面 fail closed 铁律：facade 启动即装载校验，
# 单缺失/不可解析/形制被拒＝拒绝启动（ProfileError 拒启动先例同款＝不开
# fail-open 窗口、无第三态、无静默退回缺省值腿）。运行期人改单＝guard
# (mtime,size) 即时重读（_TIER_CACHE 先例），被拒重载续用上一份合法面。
_SAFETY_LINES = safety_lines.load_required()

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
COMFY_OUT = env.comfy_out()
COMFY_IN = env.comfy_input()   # LoadLatent enum face: input root, one-level flat (§D-2.3 landing)
EMBEDS = env.embeds()
CACHE_DIR = os.path.join(env.work_dir(), "facade_cache")
os.makedirs(CACHE_DIR, exist_ok=True)

# TK-F-20261126-3 R-1 甲：SPLIT_MARKERS 退位＝H3 结构签名的快速通道别名
# （已登记拆法的 H3 模板锚字面·仅参与配方注册查找，不再是判定闸）。
# 判定闸换代＝split_rules.classify 通用链（结构签名→配方缓存→derive_probe
# 同族规则推导→零悬空校验门固化→任何 miss＝passthrough 中性兜底）。
SPLIT_MARKERS = ("125", "136", "138", "92")
DV_STRIP = list(DECODE_SIDE) + ["119", "120", "181", "182"]


class Job:
    def __init__(self, pid, kind, graph, client_id=None, key=None, fp=None):
        self.pid = pid
        self.kind = kind          # "split" | "passthrough"
        self.graph = graph
        self.state = "queued"     # queued / running / done / error
        self.phase = ""
        self.t0 = time.time()
        self.t_end = None
        self.outputs = {}
        self.error = None
        # F1-D internals (§三 d + user ruling 2026-11-25 12:1x port-is-
        # routing law). Internal-only keys: none of them ever enters a WS
        # frame, /history or /queue payload (V-d consumer-face closure;
        # /facade_status diagnostics face stays the only face that reads
        # job-side internals at all — §三 g exemption 沿册).
        self.client_id = client_id   # submit-time clientId (None = absent)
        # TK-KEY-20261210-1 submit-time identity pair (key = ledger label,
        # fp = 8-hex fingerprint; None/None = the unguarded fixture face —
        # rows keep both keys absent, 缺位不猜). Same internal-only face
        # as client_id: never enters a WS frame, /history or /queue body.
        self.key = key
        self.fp = fp
        self.lane = None             # DiT host this job runs on (set at
                                     # pickup by that lane's own thread)
        self.seg_bands = {}          # synthesized-progress bands (§三 e)
        self.progress_last = 0.0     # monotone clamp watermark
        # TK-RAM-20261201-33 乙域·腿登记表（设计 §3.1）：每枚 _submit 成功后
        # append 一行 (seg, url)＝恰六处提交点各一枚（T/D/V/A/B/full＝提交点
        # 段身份词汇，与 _seg_register 并发闸名册记法刻意分离——A 腿闸册记
        # "D"、B 腿闸册记 "V"，本表只认提交点面值）。只增不清：成功段不出册，
        # 已成功腿在后续失败时回收＝no-op 合法入账。提交拒/闸拒＝提交前败＝
        # 天然不入册（legs 空＝回收零动作）。内部面：零入 WS/history/queue
        # 报文（V-d 消费面闭包沿册）。
        self.legs = []

    def history_entry(self):
        return {
            "prompt": [self.pid, "facade", self.graph, {}, ""],
            "outputs": self.outputs,
            "status": {
                "status_str": {"done": "success", "error": "error"}.get(
                    self.state, None),
                "completed": self.state in ("done", "error"),
            },
        }


JOBS = {}
QUEUE = deque()
QLOCK = threading.Lock()
# F1-D (§三 d): the ONE connection pool gains a client key — ws -> clientId
# (None = the connection asked for no attribution and keeps the whole-
# broadcast shape of the pre-F1-D face). No second pool (复用清单·禁第二连接池).
WS_CLIENTS = {}
LOOP = None  # asyncio loop, set in main
# F1-D segment registry: upstream prompt_id -> (job, "T"|"D"|"V"). Written
# by lane threads at submit, read by the per-host WS bridge on the loop;
# plain GIL-safe dict (last-write-wins discipline of the _PROF_CACHE family).
SEG_JOBS = {}


# hot-set self-ledger (TK-F-20261125-6 S1 a, 13:1x 热态自账律): lane name
# -> the model list of that lane's LAST SUCCESSFUL D-segment submit. The
# gateway is itself the party that submits every D segment, so this is a
# certain fact on the gateway's own task ledger — no observation, no
# inference, no VRAM diff. Process memory only: a facade restart zeroes
# it naturally (V14 guarded-face precedent). Same key family as _LANES
# (lane name = profile host name); gateway-internal, no consumer face
# reads it (两制落档·登记对内).
_HOT = {}

# model-file suffix closed set (§三 a: hard-coded, zero regex guessing;
# TK-ARCH-20261202-2 修订注B(i): ".gguf" joins — the widening lands on the
# validation face, class_type precise map NOT extended (注B(ii): 七键维持))
_MODEL_SUFFIXES = (".safetensors", ".ckpt", ".pt", ".pth", ".gguf")
# kind map: loader class_type -> contract kind; a class_type outside this
# map yields no kind key (缺位不猜 law family).
_MODEL_KIND = {"UNETLoader": "unet", "CLIPLoader": "clip",
               "LoraLoader": "lora", "LoraLoaderModelOnly": "lora",
               "CheckpointLoaderSimple": "checkpoint",
               "CheckpointLoader": "checkpoint", "VAELoader": "vae"}


def _hot_register(lane_name, dg, internal):
    """Ledger write at the D-segment execution-success point. Whole-list
    replace for this lane (one success one write = only the last segment
    kept = §一 边界③ lower-bound mechanical shape). `internal` = this
    gateway's own per-job cache names, removed by identity comparison
    (QA 签 D-1 甲案: they hit the suffix set but are per-job artifacts,
    not resident weights — registering them would inflate). Registration
    order = node iteration order, zero sorting (禁引入新语义)."""
    names = []
    for node in dg.values():
        for v in (node.get("inputs") or {}).values():
            if (isinstance(v, str) and v not in internal
                    and v.endswith(_MODEL_SUFFIXES)
                    and v not in names):
                names.append(v)
    kinds = {}
    for node in dg.values():
        k = _MODEL_KIND.get(node.get("class_type"))
        if k is None:
            continue
        for v in (node.get("inputs") or {}).values():
            if isinstance(v, str) and v in names:
                kinds.setdefault(v, k)
    now = int(time.time())
    _HOT[lane_name] = [{"name": n, "kind": kinds.get(n), "loaded_at": now}
                       for n in names]


def _hot_payload():
    """Read leg (§三 d): {"weights": [...]} — never null. Empty ledger
    = [] = an on-site "nothing on record" declaration; the contract
    decision 10 fallback needs an ABSENT value to arm, so the absence
    face is gone mechanically. Rows merged across DiT lanes by name
    (loaded_at keeps the max), row order = profile hosts-array order.
    size_mb = profile model_manifest[] direct byte count converted to
    whole MB; missing manifest entry -> key absent (缺位不猜).
    resident = true by ledger definition (reported set is a subset of
    the resident set = 下界口径). Entry keys = contract §4.1 shape."""
    merged = {}
    order = []
    for h in _HOSTS:
        if "D" not in (h.get("services") or []):
            continue
        for e in _HOT.get(h.get("name"), []):
            m = merged.get(e["name"])
            if m is None:
                merged[e["name"]] = dict(e)
                order.append(e["name"])
            else:
                if e["loaded_at"] > m["loaded_at"]:
                    m["loaded_at"] = e["loaded_at"]
                if e.get("kind") and not m.get("kind"):
                    m["kind"] = e["kind"]
    manifest = {}
    for mm in _PROF.get("model_manifest") or []:
        if isinstance(mm, dict) and mm.get("name") and mm.get("size"):
            manifest[mm["name"]] = mm["size"]
    weights = []
    for n in order:
        e = merged[n]
        w = {"name": n, "resident": True, "loaded_at": e["loaded_at"]}
        if e.get("kind"):
            w["kind"] = e["kind"]
        if n in manifest:
            w["size_mb"] = int(manifest[n] // (1024 * 1024))
        weights.append(w)
    return {"weights": weights}


def _hot_clear_by_url(upstream):
    """Unload observation leg (§三 c, 边界② 下界性质守恒): an unload that
    reaches an instance through a live door zeroes that lane's entry.
    Path-face match only — zero body parsing, zero rewriting (纯透传律)."""
    for name, l in list(_LANES.items()):
        if l.get("url") == upstream:
            _HOT.pop(name, None)


# ---------------------------------------------------------------------------
# weights family ledger face (TK-ARCH-20261202-2 域乙 — user rulings
# 08:40/08:53/08:55 + 追加裁定五/六/七, D-20261202 链侧真源).
# The family ledger (族册) = the high-frequency declaration plane (weights
# change monthly; the routing topology is a hardware function and stays
# frozen). Truth source = git-tracked gateway/gateway_weights.yaml, loaded
# through env.WEIGHTS_PATH (GATEWAY_WEIGHTS env first -> HERE default,
# TIERS_PATH 三行形制). Guard/shape/print-once = the _tier_load family
# verbatim (one os.stat on the hit path; a rejected hot reload keeps the
# previous face; absent = its own state).
# Admission law (08:53, closed scope 08:55): every weight literal carried by
# an intake graph MUST be registered — unregistered = refuse THAT workflow
# at intake (HTTP 403, error=weights_not_registered, unlock_ref=
# weights_register). Doors, routable face and sibling workflows stay
# untouched (scope closure = that weight / that workflow; refusal NEVER
# collapses an outward face).
# Absence law (追加裁定五, fail-closed): the ledger file absent = the gate
# stays shut for weight-bearing submissions (拒准入不拒启动 — the facade
# starts normally, the refusal lives at the intake face). Weight-free
# submissions pass regardless (修订注A⑤(b) written law).
# Extraction law (修订注B, thin widening): wide face = _MODEL_SUFFIXES
# closed set (".gguf" joined), scanned over every node's string inputs
# INCLUDING array-valued inputs element-wise (LoraLoader-family lists);
# narrow face = the seven _MODEL_KIND class_type keys (NOT extended) —
# a non-standard loader's literal is caught by the wide face, its kind
# stays absent (提取得名、kind 查不到留缺位 = 缺位不猜律). Gateway per-job
# artifact names (facade_* naming law) are excluded by the _hot_register
# `internal` precedent (勘正注④ default).
# Ledger face: facade_profile_events.jsonl (same events writer as the
# degraded-profile family — two refusal rows named submit_reject_weights /
# submit_reject_weights_manifest; the manifest-missing face stamps like the
# reject-stamp family so the absence window never floods).
# ---------------------------------------------------------------------------
_WEIGHTS_CACHE = None          # (path, (mtime_ns,size)|None, doc|None, why|None)
_WEIGHTS_REJECT_STAMP = None   # (path, guard, why) — parse/shape print-once
_WEIGHTS_ABSENT_STAMP = None   # (path, why) — refusal-face ledger stamp family


def _weights_shape_ok(doc):
    """Shape check for the family ledger; None = accepted."""
    if not isinstance(doc, dict):
        return "top level is not a mapping"
    entries = doc.get("weights")
    if not isinstance(entries, list):
        return "weights section missing or not a list"
    seen = set()
    for e in entries:
        if not isinstance(e, dict):
            return "weights[] has a non-mapping entry"
        f = e.get("file")
        if not isinstance(f, str) or not f:
            return "weights[] entry lacks a non-empty file key"
        if f in seen:
            return "duplicate file key in weights[]: %s" % f
        if not isinstance(e.get("family"), str) or not e.get("family"):
            return "weights[%s] lacks a non-empty family key" % f
        for k in ("kind", "model_id", "dest", "arch"):
            if k in e and not isinstance(e[k], str):
                return "weights[%s].%s is not a string" % (f, k)
    return None


def _weights_load():
    """Guarded family-ledger read (the _tier_load shape verbatim)."""
    global _WEIGHTS_CACHE, _WEIGHTS_REJECT_STAMP
    path = env.WEIGHTS_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _WEIGHTS_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache                    # hit: zero open, zero parse
    doc, why = None, None
    if guard is None:
        why = "absent"
    else:
        try:
            import yaml
            with open(path, encoding="utf-8") as f:
                doc = yaml.safe_load(f)
        except Exception as exc:
            doc, why = None, "read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            bad = _weights_shape_ok(doc)
            if bad:
                doc, why = None, "shape rejected: %s" % bad
    if why is not None and why != "absent":
        stamp = (path, guard, why)
        if _WEIGHTS_REJECT_STAMP != stamp:
            print("[facade] weights ledger rejected %s: %s" % (path, why),
                  flush=True)
            _WEIGHTS_REJECT_STAMP = stamp
    elif why is None:
        _WEIGHTS_REJECT_STAMP = None
    _WEIGHTS_CACHE = (path, guard, doc, why)
    return _WEIGHTS_CACHE


def _internal_artifact_name(v):
    """Gateway per-job artifact face (the _hot_register `internal` exclusion
    precedent, 勘正注④ default): the naming law of everything THIS gateway
    synthesizes per job — the facade_* filings (embeddings/conditioning/ab
    bridge prefixes) and the facade_cache bridge artifacts (absolute paths
    under CACHE_DIR = the empty/av cache family). A registered naming law,
    not a guess: such literals are per-job artifacts, not resident weights."""
    return (os.path.basename(v).startswith("facade_")
            or os.path.normcase(v).startswith(
                os.path.normcase(CACHE_DIR) + os.sep))


def _weights_extract(graph):
    """Intake extraction (双口径并集·修订注B 薄加宽定形): wide face = the
    _MODEL_SUFFIXES closed set over every node's string inputs, list-valued
    inputs scanned element-wise (LoraLoader-family loras lists); narrow
    face = the seven _MODEL_KIND class_type keys (kind attribution only —
    a literal's name comes from the wide face, its kind may stay absent).
    internal-face exclusion per the naming law; registration order = node
    iteration order, zero sorting (禁引入新语义)."""
    names = []
    for node in graph.values():
        if not isinstance(node, dict):
            continue
        for v in (node.get("inputs") or {}).values():
            vals = v if isinstance(v, list) else [v]
            for s in vals:
                if (isinstance(s, str) and s.endswith(_MODEL_SUFFIXES)
                        and not _internal_artifact_name(s)
                        and s not in names):
                    names.append(s)
    return names


def _weights_gate(graph, prompt_ext):
    """Intake admission gate (h_prompt 入栈前置·QUEUE.append 唯一入队点的
    前置闸). Returns None = pass, or a (status, body) refusal pair.

    ① zero extracted literals = weight-free submission: passes regardless
       of the ledger face (修订注A⑤(b) 写死 — the refusal set covers the
       judgement over weight-bearing submissions only; absence does not
       extend to weight-free workflows).
    ② ledger face unusable (file absent / parse or shape rejected on a
       cold face) = gate shut for weight-bearing submissions: 403 +
       error=weights_manifest_missing + unlock_ref=weights_register
       (追加裁定五案乙 fail-closed; 拒准入不拒启动). Ledger row
       submit_reject_weights_manifest, stamped (缺位窗不刷屏).
    ③ registered ledger: every extracted literal must be a registered
       file key; any miss = 403 + error=weights_not_registered + the
       missing literals逐枚 + unlock_ref=weights_register. One ledger row
       submit_reject_weights per refusal. Scope closure = this workflow
       only — doors/routable/sibling jobs untouched (zero face touched).
    """
    global _WEIGHTS_ABSENT_STAMP
    names = _weights_extract(graph)
    if not names:
        return None
    cache = _weights_load()
    if cache[3] is not None:
        # cold/unusable ledger face (absent / unreadable / shape rejected)
        stamp = (cache[0], cache[3])
        if _WEIGHTS_ABSENT_STAMP != stamp:
            _profile_events_write({
                "ts": int(time.time()),
                "event": "submit_reject_weights_manifest",
                "path": cache[0], "why": cache[3],
                "unlock_ref": "weights_register"})
            _WEIGHTS_ABSENT_STAMP = stamp
        return 403, {"error": "weights_manifest_missing",
                     "unlock_ref": "weights_register"}
    registered = {e["file"] for e in (cache[2].get("weights") or [])}
    missing = [n for n in names if n not in registered]
    if missing:
        _profile_events_write({
            "ts": int(time.time()), "event": "submit_reject_weights",
            "prompt_ext": prompt_ext, "weights": missing,
            "unlock_ref": "weights_register"})
        return 403, {"error": "weights_not_registered",
                     "weights": missing,
                     "unlock_ref": "weights_register"}
    return None


def _shape_gate(graph):
    """Intake shape gate (TK-DEFECT-20261212-SENDGUARD S1, pure function,
    挂 _weights_gate 同族位): per-node class_type presence pre-check =
    the facade running the host intake layer's FIRST validation early
    (mirrors ComfyUI execution.py `'class_type' not in prompt[x]` ⇒
    missing_node_type). 不新增校验强度，只把拒点从宿主搬回门面提交口.

    族入册（票 §S1-2 定名裁决）＝shape 族＝400 / type shape_error /
    code missing_class_type——与鉴权族（401 auth_error＝「你是谁」）、
    权重族（403＝准入在册问题）三族正交三门（401/403/400）。
    Node value not a dict, or class_type absent / non-string / empty
    string = that node key joins the named `nodes` enumeration (调用方
    自纠直证面); zero payload echo (只回节点键名＝不把载荷原样吐回).
    Returns None = pass, or a (400, body) refusal pair."""
    missing = []
    for nid, node in graph.items():
        if not isinstance(node, dict):
            missing.append(nid)
            continue
        ct = node.get("class_type")
        if not (isinstance(ct, str) and ct):
            missing.append(nid)
    if missing:
        return 400, {"error": {"message": "graph node(s) without class_type",
                               "type": "shape_error",
                               "code": "missing_class_type"},
                     "nodes": missing}
    return None


# ---------------------------------------------------------------------------
# TK-METER-20261210-1 任务计量账（甲档按族记账＋乙档算力当量·观测面第三本台账）
# 缺口本体＝网关无任何任务级记账（设计 链0 现状底）＝新台账
# `facade_task_metering.jsonl`（env.work_dir() 面＝.work/ gitignore 观测域＝
# 不入 git 真源·落位律沿 gauges 头注）。三账分职＝facade_admission.jsonl
# （准入闸账）／facade_profile_events.jsonl（权重档案反查账）／本账（任务
# 计量账）各不相混＝「两账本各司其职」先例注释（:113-118）扩三。
# 行制＝两阶段 append（jsonl 无 upsert＝提交相一行＋收口相一行，prompt_id
# 键配对＝对账面·沿 admission 提交腿/回收腿分段行制先例）；拒发行随提交行
# 族（leg:"submit"＋outcome:"rejected"）＝提交量对总需要拒发维度。
# 词汇全部取现面值（done/error/rejected、T/D/V/A/B/full、403 具名码）＝
# 台账语系纪律沿册·零另造名目（票 §边界④）。
# 字段闭集（票 §口径·野键＝不产出＝缺证字段不带键）：
#   提交行 {ts, leg:"submit", prompt_id, family, kind_w, wf_sig, kind_task
#           ＋乙档 steps/width/height/frames/batch/eu}
#         （caller＝恒缺位预留位：现码生成路径匿名无身份维度、client_id 非
#           凭证不入账＝key 签发/吊销/配额＝另一域＝票 §边界①）
#   拒发行 {ts, leg:"submit", prompt_id, outcome:"rejected", reason, family?,
#           wf_sig}——与 profile_events 既有 submit_reject_weights* 行分账
#           并存＝计量拒行不带 unlock 流字段（防双账＝守卫 G3 断言面）
#   收口行 {ts, leg:"close", prompt_id, outcome, lat_s, legs ＋gpu_s_norm?}
#   family/kind_w 缺位＝不带键（族册面不可用或零权重枚＝缺位不猜＝票 裁定②；
#   多族一发＝family 集合原样落行＝不拆行不摊分＝票 裁定③）
#   kind_w＝族册 kind 登记面值入账（kind 不证明运行时装载出口＝yaml 头注⚠
#   在册·票 裁定⑥保留登记级）
# fail-open 写死（票 §挂点＋租约节）：写手永不 raise＋挂点保护壳吞异常＝
# 记账任何异常＝该发缺行＋一行 print 归因，提交/派发/收口语义零扰动
# （计量腿崩不能拖死业务路）。锁独立＝_TASK_METERING_LOCK（三锁各族零共锁
# 沿 _GAUGES_LOCK 注释律）。不轮转、不设上限＝票 裁定④（env 旋钮不建）。
# 面分离铁条款（票 §口径 乙档＋§边界⑤）：参数值读取＝只读计量腿专属，
# 零参与选路/配方/一切对外报文；split_rules 全域字节不动（wf_sig 只直用
# structure_signature 现成件不修改）。
# 容器权威归属申报（TK-UNIGW-20261214-P4-KEYSPULL·§二-B2b·换挂预备刀）＝
# 三本台账（准入／权重档案反查／任务计量）现居「本地兼容容器」＝锁＋append
# ＋jsonl＋fail-open 写手形制在册。权威面指认＝账本容器权威源＝C1 内核
# Recorder 容器族（矩阵判定＝形制入内核·册仍分立）；换挂读法＝「改投容器」
# 非「并册」＝三账语义册分立不变·三锁各族独立零共锁恒在·禁并册禁一写手
# 转两账（§五-1 裁定甲）。挂点粒度＝三账共用一枚具名交接缝
# `LEDGER_CONTAINER_AUTHORITY`／`ledger_container_authority()`（下方具名一处
# ＝不落三写手体内·§五-2 裁定乙）＝内核 Recorder 容器未就位＝恒返本地层名
# ＝本刀零接线零消费者＝行为零变；物理换挂（写手腿改投容器）归内核容器
# 消费形制就位后的接入腿另票。
# ---------------------------------------------------------------------------
_TASK_METERING_LOCK = threading.Lock()   # 本账专属锁（与 _PROFILE_EVENTS／
                                         # admission 面 _TIER_EVENTS／
                                         # _GAUGES_LOCK 各族独立＝零共锁）
_METER_FILE = "facade_task_metering.jsonl"

# 具名交接缝（TK-UNIGW-20261214-P4-KEYSPULL·§二-B2b·§五-2 裁定乙）＝三账
# 共用一枚（换挂对象＝容器载体＝Recorder 族一枚，非三独立容器＝不为未来
# 分账挂点预埋 YAGNI；届时逐账分缝＝扩缝归接入腿票）＝内核 Recorder 容器
# 未就位＝恒返本地层名；就位＝换缝值或接入腿换挂＝本刀不接线、零消费者＝
# 行为零变。缝纪律白纸＝只准常量＋最小读腿＝缝内禁 config 读／禁 IO／禁新
# import（本模块 import 面恒等）。
LEDGER_CONTAINER_AUTHORITY = "facade-local-v0"


def ledger_container_authority():
    return LEDGER_CONTAINER_AUTHORITY


def _task_metering_write(rec):
    """One ledger file (facade_task_metering.jsonl) — 逐字形制沿
    _admission_ledger_write 先例＝自带锁＋append＋失败 print 归因＋
    永不 raise＋返回 rec（票 §挂点 fail-open 写死·设计 链7 失效发现＝
    stdout 归因行可查，不发台账自报）。"""
    try:
        with _TASK_METERING_LOCK:
            with open(os.path.join(env.work_dir(), _METER_FILE),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[facade] task metering write failed: %s" % exc, flush=True)
    return rec


def _meter_family_kinds(graph):
    """族/kind 集合＝只读复用 _weights_extract＋_weights_load 现成解析腿
    （票 §挂点＝零新解析器；代价＝guard 缓存命中一次 os.stat）。去重保序
    ＝_weights_extract 节点迭代序（禁引入新语义）。族册面不可用／零权重枚
    ＝两集合皆空＝调用侧落键缺位（缺位不猜＝票 裁定②）。未在册枚＝缺位
    不猜（正常提交路该窗不存在＝_weights_gate 前置闸，拒发路走拒发行）。"""
    names = _weights_extract(graph)
    fams, kinds = [], []
    if not names:
        return fams, kinds
    cache = _weights_load()
    if cache[3] is not None or not isinstance(cache[2], dict):
        return fams, kinds              # 族册面不可用＝无族可归（不猜）
    byfile = {e.get("file"): e for e in (cache[2].get("weights") or [])
              if isinstance(e, dict)}
    for n in names:
        e = byfile.get(n)
        if e is None:
            continue
        f = e.get("family")
        if isinstance(f, str) and f and f not in fams:
            fams.append(f)
        k = e.get("kind")
        if isinstance(k, str) and k and k not in kinds:
            kinds.append(k)
    return fams, kinds


# 乙档参数直读键名闭集（票 裁定①＝五键不扩；值＝记账键面值：length→frames、
# batch_size→batch＝票 §口径 记账键名面值）
_METER_PARAM_KEYS = {"steps": "steps", "width": "width", "height": "height",
                     "length": "frames", "batch_size": "batch"}
_METER_EU_ORDER = ("steps", "width", "height", "frames", "batch")
_METER_BLOCK_PX = 65536                 # 256×256 像素块·步（票 §口径 单位面值）


def _meter_params(graph):
    """乙档参数直读（读法写死＝票 §口径＋租约节）：全图节点 inputs 内键名
    命中即采，多节点同键名取 max（保守上界向），零命中＝该键缺位；非数值
    （bool/str/list）视同缺位。零 class_type 语义＝只读计量腿专属（面分离
    铁条款＝零入选路/配方/对外报文）。返回 记账键→数值 dict（缺位不落键）。"""
    out = {}
    for node in graph.values():
        if not isinstance(node, dict):
            continue
        for k, v in (node.get("inputs") or {}).items():
            bk = _METER_PARAM_KEYS.get(k)
            if bk is None or isinstance(v, bool) \
                    or not isinstance(v, (int, float)):
                continue
            if bk not in out or v > out[bk]:
                out[bk] = v
    return out


def _meter_eu(p):
    """派生当量（公式写死可机械复算＝票 §口径＋守卫 G6 行内重算对账）：
    图像 eu = steps*batch*(width*height)/65536；
    视频 eu = steps*batch*(width*height)*frames/65536（frames 在位＝视频式）。
    任一必需输入（steps/batch/width/height）缺位 → None＝调用侧 eu 不带键
    （缺位不猜＝不猜半参当量）。"""
    if any(k not in p for k in ("steps", "batch", "width", "height")):
        return None
    eu = (p["steps"] * p["batch"] * p["width"] * p["height"]
          / float(_METER_BLOCK_PX))
    if "frames" in p:
        eu *= p["frames"]
    return eu


def _meter_speed_bias(host_name):
    """D 宿主 speed_bias＝档案面在册现成件直读（facade-contract
    ports[].speed_bias＝bench 定版刻度 4090=1.0 系·票 在册关系＝本票不重测
    刻度）。配对腿复用 _report_gpu（gpu_uuid 直配）＝零新查表。
    host/speed_bias 缺位或非正数 → None＝调用侧 gpu_s_norm 不带键。"""
    h = next((x for x in _HOSTS if x.get("name") == host_name), None)
    if h is None:
        return None
    v = _report_gpu(h).get("speed_bias")
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
        return None
    return v


# TK-UNIGW-SIZEINJ-20261214-1 窄注入腿（use_custom_size 派生＝host 侧既有
# 约定补腿：Roundabout pipeline.py :415-416 `values["use_custom_size"] =
# not (ref_imgs or images)`＋models.yaml bindings `use_custom_size:
# 468.inputs.switch`＝语义同款非代码搬运；三值同步契约白纸＝票 §二 白纸段
# ＝契约真源首件）。唯一可突变字段＝ComfySwitchNode inputs.switch
# （false→true 单向滚）＝禁向任何节点写 width/height/resolution 等业务
# 参数值（456 入参由提交方自带＝门面只滚路由开关）。
_SIZEINJ_SWITCH_CT = "ComfySwitchNode"
_SIZEINJ_LATENT_CT = "EmptyLatentImage"
_SIZEINJ_TE_CT = "TextEncodeQwenImage21"


def _size_ref_active(te_node, graph):
    """参考图激活判定（同 host `not (ref_imgs or images)` 语义＝票 S-1.1）：
    TextEncode 节点 inputs.images.image_* 任一键带有效连线（连线源节点在
    图内）或非空字符串值 ⇒ 激活（edit 档＝维持缺省 switch=false 零扰动）。"""
    for k, v in (te_node.get("inputs") or {}).items():
        if not k.startswith("images.image"):
            continue
        if isinstance(v, list) and v and str(v[0]) in graph:
            return True
        if isinstance(v, str) and v.strip():
            return True
    return False


def _size_semantics_apply(graph):
    """S-1 窄注入腿（判定闭集＝声明式·夹具可判＝票 S-1.1）：图内含
    ComfySwitchNode 位形制（其 on_true 连线源 class_type＝EmptyLatentImage
    族 ∧ on_false 连线源 class_type＝TextEncodeQwenImage21 族）∧ 该
    TextEncode 无参考图激活 ⇒ 滚该 switch 节点 inputs.switch=true（唯一
    突变字段＝其余任何节点任何键逐字节零触）；位形制任一不满足／参考图
    激活／switch 已 true（幂等）⇒ 该位零突变。全部位零突变＝返回 None
    ＝零注入（非 qwen-merged 形制图零扰动＝票 S-1.4 边界）。
    返回元组＝（注入与否，(latent 节点号, width 读数, height 读数)，
    计量同族读面 dict（_meter_params 全图 inputs 键名 max 读同款），
    归因字段）＝S-1b 兜底警示消费点读取。"""
    hits = []
    for nid, node in graph.items():
        if not isinstance(node, dict) \
                or node.get("class_type") != _SIZEINJ_SWITCH_CT:
            continue
        ins = node.get("inputs") or {}
        ot, of = ins.get("on_true"), ins.get("on_false")
        if not (isinstance(ot, list) and ot and isinstance(of, list) and of):
            continue
        lat = graph.get(str(ot[0]))
        te = graph.get(str(of[0]))
        if not (isinstance(lat, dict) and str(lat.get("class_type", ""))
                .startswith(_SIZEINJ_LATENT_CT)):
            continue
        if not (isinstance(te, dict) and str(te.get("class_type", ""))
                .startswith(_SIZEINJ_TE_CT)):
            continue
        if _size_ref_active(te, graph) or ins.get("switch") is True:
            continue
        ins["switch"] = True
        latt = lat.get("inputs") or {}
        hits.append((str(ot[0]), latt.get("width"), latt.get("height")))
    if not hits:
        return None
    return (True, hits[0], _meter_params(graph),
            "qwen-merged t2i injected switch=true")


def _metering_submit_row(graph, ext, kind_task, rej=None, key_id=None):
    """提交行/拒发行组装＋写入（挂点保护壳＝票 §挂点 fail-open：计量任何
    异常＝该发缺行＋恰一行 print 归因，提交/拒发语义零扰动）。
    rej is None＝提交行（A1 挂点＝QUEUE.append 成功后才记＝「提交成功后」
    时点律沿 gauges 登记腿注释同款＝入栈异常不落）；
    rej 非 None＝拒发行（A2 挂点＝_weights_gate 拒分支内 return 前）＝
    reason 直取 403 具名码面值（weights_manifest_missing／未在册具名码＝
    现成面值·零另造名目）。
    TK-KEY-20261210-1 key_id＝闸校验挂值 (label, fp)＝A1/A2 两腿同带
    key/fp 两键（命名逐字对称反代行制；A2 格必已过 key 闸＝挂值链上
    现成）；挂值缺位＝两键缺位不猜（闸旁路夹具面形制＝历史行同款）。"""
    try:
        fam, kinds = _meter_family_kinds(graph)
        rec = {"ts": int(time.time()), "leg": "submit", "prompt_id": ext,
               "wf_sig": split_rules.structure_signature(graph)}
        if key_id is not None:
            rec["key"], rec["fp"] = key_id
        if fam:
            rec["family"] = fam         # 多族集合原样落行（票 裁定③）
        if rej is None:
            p = _meter_params(graph)
            rec["kind_task"] = kind_task
            if kinds:
                rec["kind_w"] = kinds   # 登记面值入账（票 裁定⑥）
            for k in _METER_EU_ORDER:
                if k in p:
                    rec[k] = p[k]
            eu = _meter_eu(p)
            if eu is not None:
                rec["eu"] = eu
        else:
            rec["outcome"] = "rejected"
            err = rej[1].get("error")
            # TK-DEFECT-20261212-SENDGUARD S1：shape 族拒体＝error 三段体
            # dict＝reason 直取 body 内 error.code 面值（missing_class_type
            # ＝与 400 体 code 逐字同值＝单源律沿制）；权重族既有 error 串
            # 面值腿零变（403 具名码沿制）。
            if isinstance(err, dict):
                err = err.get("code")
            if isinstance(err, str) and err:
                rec["reason"] = err     # 具名码缺位＝不带键（缺位不猜）
        _task_metering_write(rec)
    except Exception as exc:
        print("[facade] task metering submit row failed: %s" % exc,
              flush=True)


def _metering_close_row(job):
    """收口行组装＋写入（B1 挂点＝_lane_worker t_end 赋值后单点覆盖
    done/error 两相＝零新增状态翻转点·不采轮询回收＝门面 state 翻转＝
    完成唯一权威源，双源反推＝对账打架源＝票 §挂点 防跑偏声明）。
    outcome 直取 state 翻面值；lat_s＝round(t_end−t0,1) 现成件直读；
    legs＝job.legs 只读登记表换算 [[seg, port], ...]（端口经 _port_of
    现成腿＝零新增登记腿）；gpu_s_norm＝lat_s/speed_bias（D 宿主＝job.lane
    直读·乙档归一 GPU-秒·speed_bias 缺位→键缺位）。
    TK-KEY-20261210-1 key/fp 两键＝Job 构造随体直读（单源律＝校验时刻
    一次读取随体到收口，禁收口重读 header/册）；随体缺位＝两键缺位不猜。"""
    try:
        lat = round(job.t_end - job.t0, 1)
        rec = {"ts": int(time.time()), "leg": "close", "prompt_id": job.pid,
               "outcome": job.state, "lat_s": lat,
               "legs": [[seg, _port_of(url)] for seg, url in job.legs]}
        if getattr(job, "key", None) is not None \
                and getattr(job, "fp", None) is not None:
            rec["key"], rec["fp"] = job.key, job.fp
        sb = _meter_speed_bias(job.lane)
        if sb is not None:
            rec["gpu_s_norm"] = round(lat / sb, 1)
        _task_metering_write(rec)
    except Exception as exc:
        print("[facade] task metering close row failed: %s" % exc, flush=True)


# ---------------------------------------------------------------------------
# TK-RAM-20261203-42 gauges 标定登记面（B3 首入栈自动登记＋B1 逐权重闸面值源）
# 缺口本体＝无任何逐权重水位面值在册（设计 §〇-1）＝网关自写观测账
# `facade_weight_gauges.json`（env.work_dir() 面＝.work/ gitignore 域＝不入
# git 真源·QA 点名在册）。落位律＝不入两 yaml（人编辑声明册零写回零自演化
# 沿 safety_lines 头注；观测值非声明值＝禁人抄面值入册＝设计 §1.2 三理由）。
# 装载器＝(path, mtime_ns, size) guard＋GIL 原子换绑（_TIER_CACHE/_WEIGHTS_
# CACHE 先例逐字）＝热改即生效；缺位＝空册缺省（零减项放行＝B3 语义自洽）；
# 被拒重载＝续用上一份合法面＋print-once 归因（4-A/weights 先例形制）。
# 登记腿＝提交成功后 history 回收时点 priv4 前后两读差值＝样本（每装载窗
# 两读＝票 §〇-④ 代价账声明面值；port 归因取该提交 url 经 _port_of＝seg
# 随动＝勘正注②定形＝_t_gate_port 仅表匹配形制参考不直调）。归因纪律＝
# 一 submit 图内恰一枚 loader＝attributed:true 参与 max；多枚窗台阶不可
# 分账＝attributed:false 不入 max（多枚归因缺位不猜＝守卫可判机械律）。
# 更新律写死＝footprint_gb := max(旧,新台阶)（保守向＝闸宁严勿松）＋samples++；
# 读数 None/pid 变（实例重启窗）＝outcome=absent 弃记零写 gauges（缺证不
# 登记假面值）。台账＝facade_admission.jsonl 同行制 {leg:"gauge", ts, seg,
# file, footprint_gb, attributed, outcome}（禁静默沿册）。
# ---------------------------------------------------------------------------
_GAUGES_CACHE = None          # (path, (mtime_ns,size)|None, doc|None, why|None)
_GAUGES_REJECT_STAMP = None   # print-once（parse/shape 被拒面）
_GAUGES_LOCK = threading.Lock()   # 读-改-写换绑＝lane 线程并发面唯一写序
                                  # （_admission_ledger_write 同族一锁形制＝
                                  # 丢更新＝面值少记＝违宁严勿松向＝加锁非猜）


def _gauges_path():
    return os.path.join(env.work_dir(), "facade_weight_gauges.json")


def _gauges_shape_ok(doc):
    """Shape check for the gauges observation face; None = accepted.
    行体闭集＝{footprint_gb(数值), samples(int), ts_first, ts_last}（file
    键即映射键）；野键/非数面值＝shape rejected（缺位不猜＝不猜野形制）。"""
    if not isinstance(doc, dict):
        return "top level is not a mapping"
    for f, ent in doc.items():
        if not isinstance(f, str) or not f:
            return "gauges key must be a non-empty file string"
        if not isinstance(ent, dict):
            return "gauges[%s] is not a mapping" % f
        fp = ent.get("footprint_gb")
        if not isinstance(fp, (int, float)) or isinstance(fp, bool):
            return "gauges[%s].footprint_gb missing/non-numeric" % f
        if not isinstance(ent.get("samples"), int) \
                or isinstance(ent.get("samples"), bool):
            return "gauges[%s].samples missing/non-int" % f
    return None


def _gauges_load():
    """Guarded gauges read (_weights_load shape verbatim). Never returns
    None: absent / rejected-without-good-face = the empty map (zero
    subtrahend = B3 缺标定不拒 semantic, the RAM gate legs stay intact)."""
    global _GAUGES_CACHE, _GAUGES_REJECT_STAMP
    path = _gauges_path()
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _GAUGES_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2]                 # hit: zero open, zero parse
    doc, why = None, None
    if guard is None:
        why = "absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            bad = _gauges_shape_ok(doc)
            if bad:
                doc, why = None, "shape rejected: %s" % bad
    if why is not None and why != "absent":
        stamp = (path, guard, why)
        if _GAUGES_REJECT_STAMP != stamp:
            print("[facade] weight gauges rejected %s: %s" % (path, why),
                  flush=True)
            _GAUGES_REJECT_STAMP = stamp
    elif why is None:
        _GAUGES_REJECT_STAMP = None
    face = doc if doc is not None else (
        (cache[2] if cache is not None and cache[2] is not None else {}))
    # absent/rejected 面也换绑缓存（guard 与 why 随行＝缺位窗零重析）；
    # 合法面必存，被拒续用上一份合法面（4-A reload precedent）
    _GAUGES_CACHE = (path, guard, face, why)
    return face


def _gauges_footprint_for(graph):
    """Gate consumption face: the seg graph's loader literals 逐字对 gauges
    键（面值来源闭集＝图内 loader 输入面值＝沿 _weights_gate 同款对键律）。
    多枚窗口径＝现读面值取 max（各枚单独须过线＝保守可判；多枚合计＝台阶
    不可分账＝无机械面值可加＝票证伪条件「减项口径复议」在册）＝全缺位＝
    None＝零减项（B3 首入栈不拒）。"""
    face = _gauges_load()
    vals = []
    for name in _weights_extract(graph):
        ent = face.get(name)
        if isinstance(ent, dict):
            fp = ent.get("footprint_gb")
            if isinstance(fp, (int, float)) and not isinstance(fp, bool) \
                    and fp > 0:
                vals.append(fp)
    return max(vals) if vals else None


def _gauge_sample(url):
    """priv4 读数腿的具名探针面（勘正注②定形＝port 归因取该提交 url 经
    _port_of → profile hosts 匹配取 port＝seg 随动；_t_gate_port 不直调＝
    其按 hosts 含 "T" 标签解析固定 T 门端口＝A/D/V 照用读错实例）。
    形制＝(pid, priv4_gb)；读数缺位＝(None, None) 族＝缺位不猜。"""
    try:
        port = _port_of(url)
        pid = safety_lines._pid_listening_on(port) if port else None
        val = safety_lines.priv4_gb(port) if port else None
    except Exception:
        pid, val = None, None
    return (pid, val)


def _weight_gauge_register(seg, url, graph, pre):
    """Gauge registration leg (TK-RAM-20261203-42 B3): lands at each split
    segment's history-recycle success point (gate 提交成功回收时点＝装载的
    网关侧最近可观测完成面). `pre` = the (pid, priv4) pair read right
    before that segment's _submit.

    样本＝priv4 前后两读差值；归因＝图内 loader 枚数恰一＝attributed:true
    入 max/samples++；多枚＝各落一行 attributed:false 不入 max（gauges 面值
    不变）；读数 None／pid 变（重启窗）／负台阶（窗口在卸载非装载）＝
    outcome=absent 零写 gauges（缺证不登记假面值）。台账 per file 一行
    {leg:"gauge", ts, seg, file, [footprint_gb], attributed, outcome}（禁
    静默沿册；absent 面 footprint 缺位不猜不带）。零新线程零定时器（登记挂
    既有时点＝丙判退存续半条沿册）。B8 钉＝登记腿永不成为第二失败源（全
    异常族静默归 absent，不上抛任务错）。"""
    global _GAUGES_CACHE
    try:
        names = _weights_extract(graph)
        if not names:
            return                      # 无权重字面＝零动作零行（缺位不猜）
        now = int(time.time())
        pid0, v0 = pre if isinstance(pre, tuple) and len(pre) == 2 \
            else (None, None)
        pid1, v1 = _gauge_sample(url)
        ok = (v0 is not None and v1 is not None and pid0 == pid1
              and (v1 - v0) >= 0)
        delta = round(v1 - v0, 4) if ok else None
        attributed = ok and len(names) == 1
        if attributed:
            with _GAUGES_LOCK:
                face = dict(_gauges_load())
                ent = face.get(names[0]) or {}
                old = ent.get("footprint_gb")
                new = delta
                if isinstance(old, (int, float)) and not \
                        isinstance(old, bool) and old > 0:
                    new = max(old, delta)   # 保守向更新律写死＝面值不降
                face[names[0]] = {
                    "footprint_gb": new,
                    "samples": int(ent.get("samples") or 0) + 1,
                    "ts_first": ent.get("ts_first", now),
                    "ts_last": now,
                }
                path = _gauges_path()
                tmp = path + ".tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump(face, f, ensure_ascii=False, indent=1)
                os.replace(tmp, path)     # atomic rebind write (cache 先例)
                st = os.stat(path)
                _GAUGES_CACHE = (path, (st.st_mtime_ns, st.st_size), face,
                                 None)
        for name in names:
            rec = {"leg": "gauge", "ts": now, "seg": seg, "file": name,
                   "attributed": attributed,
                   "outcome": "ok" if ok else "absent"}
            if ok:
                rec["footprint_gb"] = delta   # absent＝台阶缺位不猜不带
            _admission_ledger_write(rec)
    except Exception as exc:            # 登记腿永不第二失败源（B8 沿册）
        print("[facade] weight gauge leg failed (%s): %s" % (seg, exc),
              flush=True)


def _weight_admission_or_reject(seg, host_url, graph):
    """Per-seg RAM start-pad leg at the weight-level face (T/V 段提交前入闸
    ＝same gate body (`safety_lines.ram_admission_gate`＝同闸非第二闸＝同一
    台账同行制). TK-RAM-20261209-45 教义收口＝判定式＝起跑垫 PAD 薄判定
    （avail≥PAD 即放行；avail<PAD 或读数 None＝发即必败态诚实拒＋落账）；
    TK-RAM-20261203-42 footprint 减项消费腿随四线退册同死（占用读数不进
    起跑线＝教义；gauges 标定登记腿零位移照留＝读数合法）.
    Reject = the honest task-level failure (GR-1 拒发语义 zero dilution);
    拒行 unlock_ref 新账闭集面值＝"ram_pad"（ram_line/weight_line 退场＝
    历史语义居历史账）. 让路接线＝RAM-38 两调用点闭集不扩（_yield_reclaim
    零触＝T 型 shrink 排除面/V 型让路面均一字不改；T/V 拒＝任务级诚实失败
    ＝梯级①射程仍居 DiT 段级腿）. Zero new probe: the gate reads avail
    only（priv4 语境读数腿随选线腿退场＝gate 内零 priv4 读；gauge 登记腿
    的 priv4 两读零位移）.
    让路族零并线＝RAM-38 两调用点闭集不扩（T/V 拒＝任务级诚实失败＝
    梯级①射程仍居 DiT 段级腿；_LEG_RECOVERY 失败语境回收零触零改）."""
    landed = []

    def _capture(rec):
        _admission_ledger_write(rec)
        landed.append(rec)

    if not safety_lines.ram_admission_gate(_PROF, seg, _capture):
        raise RuntimeError(
            "RAM admission rejected before %s submit (ledger: "
            "facade_admission.jsonl, unlock_ref=%s)"
            % (seg, landed[0].get("unlock_ref") if landed else "ram_pad"))


# A/D 挂点＝段级两挂点现位保留（`_ram_admission_or_reject` 两调用点字面
# 逐字节零位移＝ram_gate_yield Y6／ram_safety_lines C8 零位移族
# byte-literal 在册）；TK-RAM-20261203-42 footprint thread-local hand-off
# 随减项腿退册（TK-RAM-20261209-45＝消费腿死码不留；`_gauge_pre` 返回值
# 语义不变＝仍供登记腿 (pid, priv4) 前读对）。挂点四处＝同一
# ram_admission_gate 腿消费＝同闸同行制＝非第二闸。


def _gauge_pre(seg, url, graph):
    """Submit-point pre-leg of the gauge pair (TK-RAM-20261203-42):
    priv4 前读数（登记腿两读样本之前枚＝装载窗两读之一，代价账
    票 §〇-④ 已登记）. Returns the (pid, priv4) pre pair.
    （TK-RAM-20261209-45＝footprint hand-off 腿随减项退册删除＝返回值语义
    不变＝登记腿零位移。）"""
    return _gauge_sample(url)



def _post(base, path, payload, timeout=60):
    req = urllib.request.Request(
        base + path, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"})
    return json.loads(OPENER.open(req, timeout=timeout).read())


def _get(base, path, timeout=30):
    return json.loads(OPENER.open(base + path, timeout=timeout).read())


def _submit(base, graph, cid, front=False):
    body = {"prompt": graph, "client_id": cid}
    if front:
        body["front"] = True  # federation §十三: VAE output preempts queued TE
    r = _post(base, "/prompt", body)
    if "prompt_id" not in r:
        raise RuntimeError("submit rejected @%s: %s"
                           % (base, json.dumps(r, ensure_ascii=False)[:400]))
    return r["prompt_id"]


def _wait(base, pid, timeout=3600):
    t0 = time.time()
    while time.time() - t0 < timeout:
        # TK-F-20261126-2 §三 b（预裁甲并入）: 单次轮询级网络抖动不杀任务
        # ——连接异常族逐次吸收后续轮询（静默吸收＝M-2 先例族：等待窗零周期
        # 裸 print）。总预算 = 既有 timeout 形参（零改·缺省 3600），超时仍
        # raise 现文案。_get 本体零改（_probe 等消费面零扰动）。
        # urllib.error.URLError 与 socket.timeout 均为 OSError 子类（族的
        # 覆盖面自洽旁注在册），显式三写＝意图面清晰。
        try:
            h = _get(base, "/history/" + pid)
        except (urllib.error.URLError, TimeoutError, OSError):
            time.sleep(1.5)
            continue
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") != "success":
                msgs = [json.dumps(m, ensure_ascii=False)[:200]
                        for m in (st.get("messages") or [])]
                raise RuntimeError("%s %s failed: %s" % (base, pid, msgs))
            return h[pid]
        time.sleep(1.5)
    raise RuntimeError("timeout waiting %s %s" % (base, pid))


def _free(base):
    try:
        _post(base, "/free", {"unload_models": True, "free_memory": True})
    except Exception:
        pass


def _probe(base):
    try:
        _get(base, "/system_stats", timeout=4)
        return True
    except Exception:
        return False


# F1-D §三 c 注记: the split path is re-sourced off this scanner — T/D/V
# artifacts come straight off the history entry outputs the instance
# reports (§6-c ① 并发前置修正: an mtime sweep mis-claims under
# concurrency — the §4.3 registered failure mode). Body kept untouched;
# it has zero consumer on the split path anymore.
def _newest(folder, ext, not_before):
    best, mt = None, 0
    for d, _, fs in os.walk(folder):
        for f in fs:
            if f.endswith(ext):
                p = os.path.join(d, f)
                m = os.path.getmtime(p)
                if m > not_before and m > mt:
                    best, mt = p, m
    return best

def _pick_output(entry, ext):
    """§三 c source switch: direct read of the history entry's outputs
    (native filename/subfolder/type keys). Missing = None and the caller
    raises a task-level error (§6-c ⑤ verbatim); a disk-scan fallback
    stays banned (concurrent mis-claim = §4.3 registered failure mode)."""
    outs = (entry or {}).get("outputs") or {}
    for key in sorted(outs):
        face = outs[key]
        if not isinstance(face, dict):
            continue
        for name in sorted(face):
            for o in face[name] or []:
                if isinstance(o, str):
                    # §三 c 扩形：str 列表成员（9003 ui cache_path 报形的
                    # 列表形）归一为 dict 形；abspath 键＝该归一形专用，既有
                    # dict 形条目零扰动。dict/str 两形之外＝判缺＝调用方任务
                    # 级错（换源律：禁一切兜底猜测）。
                    if str(o).endswith(ext):
                        return {"filename": os.path.basename(o),
                                "abspath": o, "subfolder": None,
                                "type": "cache"}
                elif isinstance(o, dict) and str(o.get("filename", "")
                                                 ).endswith(ext):
                    return o
    return None


def _seg_register(seg_pid, job, seg):
    SEG_JOBS[seg_pid] = (job, seg)


def _seg_release(seg_pid):
    SEG_JOBS.pop(seg_pid, None)


# ---------------------------------------------------------------------------
# TK-F-20261125-7: auxiliary segment landing (08:1x-a classification law +
# 11:3x-a split-dispatch = the gateway's own duty + 12:4x: the registration
# data plane feeds the scheduler for the first time).
# Scope = ALL non-DiT auxiliary work (TE / VAE / Other — SAM, YOLO,
# InsightFace and the rest; classification truth source = the 08:1x DiT
# judgement law), never narrowed to TE+VAE (13:0x naming ruling).
# A segment leg lands on an archive hosts row that DECLARES auxiliary
# service: its services list carries the segment tag ("T" / "V") or the
# general "AUX" tag (08:1x-a: no preset closed enum). Name keys (A_URL /
# B_URL) no longer decide the aux landing.
# DiT-declaring rows (services carries "D") are excluded from the candidate
# set = the dual face of "the DiT trunk never runs on an aux instance":
# auxiliary work never occupies a DiT host. Under the real archive shape
# (A=["D"] / B=["T","V"]) the landing is the same row as before = degenerate
# equivalence clause (live behaviour zero change).
# Selection order = registration order (archive hosts array order = the
# registration-order truth source, F1-D rev3 same-family reading; J-24
# alpha): the first ALIVE declared row wins. Liveness reuses the existing
# _lane_alive / _probe_tcp family — zero second probe.
# One aux per task, never split across auxes (11:3x-b one-aux-many-masters):
# the V leg prefers the aux the T leg used while it stays alive and
# V/AUX-declaring; many DiT lane threads share the same aux instance, the
# aux instance's own /prompt queue is the segment queue (no second queue on
# the gateway side), V keeps front=True (FR-07 precedent, zero change).
# Aux missing or unreachable = bounded wait with re-probes on the existing
# _LANE_PROBE_S cadence, kept silent (M-3: no periodic bare print in the
# wait window); past the cap the task fails task-level (6-c item 5).
# Cap = GATEWAY_AUX_WAIT_TIMEOUT_S (default 120 s), resolved inline in this
# file — the GATEWAY_QUEUE_READ_TTL_S / tier-window precedent form (M-2).
# Zero new threads, instances, queues, endpoints or ledgers here: the aux
# half is remote-instance addressing only (the gateway never scales aux out).
# ---------------------------------------------------------------------------


def _aux_wait_timeout_s():
    try:
        v = float(os.environ.get("GATEWAY_AUX_WAIT_TIMEOUT_S") or 120.0)
    except (TypeError, ValueError):
        return 120.0
    return v if v > 0 else 120.0


_AUX_WAIT_TIMEOUT_S = _aux_wait_timeout_s()


def _aux_declares(h, seg):
    svc = h.get("services") or []
    if "D" in svc:
        return False            # DiT host never lands an aux segment
    return seg in svc or "AUX" in svc


def _aux_candidates(seg):
    # registration order = the archive hosts array order, zero reordering
    # and zero weights (J-24 alpha; no selection-state face, no ledger).
    return [h for h in _HOSTS if _aux_declares(h, seg)]


def _aux_pick(seg, preferred=None):
    """First alive declared row in registration order. preferred = the aux
    this task already serves: reused while alive and declaring this segment
    (one aux per task, never split). No alive candidate = bounded silent
    wait, then a task-level raise (aux-wait task semantics, J-23 alpha)."""
    deadline = time.time() + _AUX_WAIT_TIMEOUT_S
    while True:
        _profile_refresh()        # declaration truth source = hot profile
        if (preferred is not None and _lane_alive(preferred.get("url", ""))
                and _aux_declares(preferred, seg)):
            return preferred
        for h in _aux_candidates(seg):
            if _lane_alive(h.get("url", "")):
                return h
        if time.time() >= deadline:
            raise RuntimeError("no alive auxiliary host declaring %s "
                               "within %ds" % (seg,
                                               int(_AUX_WAIT_TIMEOUT_S)))
        time.sleep(_LANE_PROBE_S)


def _host_sm(host):
    """目标宿主架构声明值（TK-F-20261128-6 §一 取值链＝lane 宿主名（连接时刻
    已定·端口即路由律零扰动）→profile hosts 行→gpu_uuid 归一 join
    _PROF["gpus"] 行取 sm 键（_report_gpu 同款 join 先例））。宿主行缺位／
    gpu_uuid 缺位／gpus 行缺位／sm 键缺位＝None＝不改写＝现状保全（缺位不猜
    律同族）。只读档案既有面＝零新增选路/路由面、零对外报文。"""
    h = next((x for x in _HOSTS if x.get("name") == host), None)
    if not h or not h.get("gpu_uuid"):
        return None
    g = next((x for x in _PROF.get("gpus", [])
              if x.get("uuid") == h.get("gpu_uuid")), {})
    return g.get("sm")


def run_split(job, lane=None):
    """Split-execution face (TK-F-20261126-3 S1 a换代). Two forms:
      * H3 旧账三段腿（别名快速通道命中）＝现体字节级零触腿
        （_run_h3_three_leg）。
      * 通用配方 A/B 两段（run_generic_ab 另腿）＝derive_probe 在册语义回放。
    配方来源＝split_rules.resolve_recipe（签名命中→推导→固化→校验门）；
    任何 miss／桥家族不可表达／校验不过＝run_passthrough 整图提交兜底
    （rev2 D-2＝提交态兜底，判定态 kind="split" 不撤销；兜底不升级错误、
    不申报「不认识」、不向消费方索取补充信息——会签件 §一 兜底条款逐字）。
    F1-D换壳沿册: the D leg runs on the lane that picked the job (user
    ruling 2026-11-25 12:1x 端口即路由律 — the DiT destination is the port
    the consumer bound to; the lane set is the alive-D-host mirror, so
    "which D" was decided at connect time, never here), and every artifact
    is addressed off the history outputs (§三 c), not off a disk sweep."""
    g = job.graph
    if split_rules.h3_markers_in(g):
        # H3 已登记拆法＝三段腿（marker 别名快速通道命中·仅参与配方注册
        # 查找面）＝现体字节级零触腿。
        return _run_h3_three_leg(job, lane)
    recipe = split_rules.resolve_recipe(g)
    if recipe is None:
        # 提交态中性兜底（§三 a ④·指提交态非判定态）：整图 passthrough。
        return run_passthrough(job)
    return run_generic_ab(job, recipe, lane)


def _ab_face(job):
    """Terminal-artifact addressing = direct read of the history entry's
    outputs face (existing _pick_output shape; node/face keys are entry
    face values; 缺位不猜 = whole-face copy, zero disk sweep)."""
    bh = getattr(job, "ab_entry", None) or {}
    outs = (bh or {}).get("outputs") or {}
    picked = None
    for ext in (".mp4", ".png", ".jpg", ".webp", ".gif", ".wav", ".mp3"):
        picked = _pick_output(bh, ext)
        if picked:
            break
    if picked and picked.get("abspath") is None:
        node_key, face_key, obj = None, None, None
        for nid in sorted(outs):
            face = outs[nid]
            if not isinstance(face, dict):
                continue
            for name in sorted(face):
                for o in face[name] or []:
                    if isinstance(o, dict) and o is picked:
                        node_key, face_key, obj = nid, name, o
                        break
                if node_key:
                    break
            if node_key:
                break
        if node_key is not None:
            job.outputs = {node_key: {face_key: [obj]}}
        else:
            job.outputs = outs
    else:
        job.outputs = outs


def _ab_leg_b(job, recipe, b_path):
    """B leg: Load-bridge + decode side onto a declared V/AUX aux host
    (front=True along FR-07). Missing bridge file = native red on the
    segment instance = instance-side environment fact (会签 §二.3)."""
    aux = _aux_pick("V")
    aux_url = aux.get("url", "")
    job.phase = "B@" + str(aux.get("name") or "?")
    bg = split_rules.apply_b(job.graph, recipe, b_path)
    bpre = _gauge_pre("B", aux_url, bg)  # 勘正注③闭合路＝B 图含喂 VAEDecode 的 VAE loader＝首装载尝试居 B 提交＝登记腿事后补账（B 段不入闸＝判定式不扩 B 挂点）
    bpid = _submit(aux_url, bg, "facade-" + job.pid[:12] + "-B", front=True)
    job.legs.append(("B", aux_url))   # TK-RAM-33 腿登记（提交点面值 B·宿主 aux）
    _seg_register(bpid, job, "V")
    try:
        bh = _wait(aux_url, bpid)
        job.ab_entry = bh
        _weight_gauge_register("B", aux_url, bg, bpre)
    finally:
        _seg_release(bpid)


def _ab_bridge_paths(tag, bridge):
    """Bridge path face (TK-F-20261126-4 D-2.1/D-2.2换代).
    av pair stays on the books (the family can no longer be chosen on the
    generic chain after the payload gate — gate-refused; landing face zero
    touch, zero cleanup leg).
    img = A-leg Save bridge filename_prefix law: `Latent/facade_<tag>_ab`
    (deterministic naming source #1). The B-leg bridge FILE NAME is no
    longer inferred and never disk-swept: the old inferred
    `_00001.latent` did not even match the native on-disk format
    `_00001_.latent` (nodes.py SaveLatent.save face value
    f"{filename}_{counter:05}_.latent" — named patch, kills the
    self-increment counter uncertainty). B value = runtime direct read of
    the A-leg history entry ui face (_ab_save_face = naming source #2);
    this face returns None as a placeholder so no inferred value can
    ever reach apply_b."""
    if bridge == "av":
        p = os.path.join(CACHE_DIR, tag + "_ab_av.safetensors")
        return p, p
    lat = "Latent"
    a_prefix = os.path.join(lat, "facade_" + tag + "_ab")
    return a_prefix, None


def _ab_save_face(ah, save_id):
    """Direct read of the Save-bridge ui face off the A-leg history entry
    (D-2.2, same law as _ab_face: face-value direct read, zero disk
    sweep, 缺位不猜). SaveLatent is an OUTPUT_NODE: the entry carries the
    native FileLocator rows (filename/subfolder/type:"output" — nodes.py
    save() results face value). Missing or ill-formed = None = caller
    falls into the move-miss leg = whole-graph passthrough fallback
    (D-2.4 premise-broken form)."""
    face = ((ah or {}).get("outputs") or {}).get(str(save_id))
    if not isinstance(face, dict):
        return None
    for name in sorted(face):
        for o in face[name] or []:
            if (isinstance(o, dict) and o.get("filename")
                    and o.get("type") == "output"):
                return o
    return None


def run_generic_ab(job, recipe, lane=None):
    """Generic two-leg replay (S1 a, derive_probe semantics on the runtime
    face): A = sampler + all ancestors + Save bridge (shared loaders kept),
    lands on the DiT lane (port-is-routing law along); B = Load bridge +
    decode consumers (+ non-A deps), lands on a declared V/AUX aux host.
    T-segment separation stays H3-legacy-only (product countersign 1: the
    generic form mixes T into the A-side ancestor segment = efficiency, not
    correctness; T-split = separate ticket). Missing bridge family = the
    segment instance's native red = instance-side environment fact
    (会签件 §二.3); zero new dependency-check/declaration faces."""
    g = job.graph
    tag = job.pid[:12]
    bridge = (recipe.get("_diag") or {}).get("bridge") or "img"
    dit_url = (lane or {}).get("url") or A_URL
    a_path, b_path = _ab_bridge_paths(tag, bridge)
    job.phase = "A@D"
    ag = split_rules.apply_a(g, recipe, a_path)
    # 架构分档改写＝DiT 腿提交前（TK-F-20261128-6 §一·sm 缺位＝不改写＝现状保全）
    ag = split_rules.rewrite_arch_suffix(ag, _host_sm((lane or {}).get("host")))
    apre = _gauge_pre("A", dit_url, ag)  # TK-RAM-20261203-42：priv4 登记腿前读（RAM-45＝hand-off 腿随退册）
    _ram_admission_or_reject("A", dit_url)  # TK-RAM-20261201-32 RAM 腿（GR-2 双账）
    # TK-RAM-20261202-38 勘正注④：提交点段宿主传参（dit_url :907 现成＝驻留基数所在）
    apid = _submit(dit_url, ag, "facade-" + tag + "-A")
    job.legs.append(("A", dit_url))   # TK-RAM-33 腿登记（提交点面值 A·宿主 DiT lane）
    _seg_register(apid, job, "D")
    try:
        ah = _wait(dit_url, apid)
        # hot-set ledger point along ticket -6 law (success-return only):
        # A = the sampling side = resident-weights face (existing
        # _hot_register reused, internal bridge name excluded same shape;
        # None bridge value filtered — img b_path only exists post-move).
        _hot_register((lane or {}).get("host") or "?", ag,
                      tuple(x for x in (b_path,) if x))
        # TK-RAM-20261203-42 B3 登记腿（提交成功回收时点·成功路装载完成面）
        _weight_gauge_register("A", dit_url, ag, apre)
    finally:
        _seg_release(apid)
    if bridge == "img":
        # D-2.2 deterministic naming source #2: read the landed-file face
        # straight off the A-leg history entry (zero inference, zero
        # disk sweep; 缺位不猜).
        face = _ab_save_face(ah, recipe.get("save_id"))
        # D-2.3 landing move: COMFY_OUT/<subfolder>/<filename> -> input
        # root, flat (LoadLatent enum = os.listdir one level off the
        # input root = landing sub-criterion; env.comfy_input() is the
        # new resolution line). Timing = A _wait done -> move -> B
        # submit (existing serial leg: the file is inside the enum set
        # before B validates; zero race window).
        # D-2.4 cross-host visibility premise named: both instances share
        # one ComfyUI root (live truth: 1101/2001 same box same root).
        # Premise-broken forms (ui face missing / move source absent /
        # target not writable) = the bridge family is not expressible for
        # this task = whole-graph passthrough fallback (bridge-missing
        # precedent family; kind="split" verdict state kept = two-state
        # separation rev2). Decision = face presence + filesystem
        # existence = mechanical, zero business semantics.
        if face is None:
            return run_passthrough(job)
        fname = str(face["filename"])
        srcp = os.path.join(COMFY_OUT, face.get("subfolder") or "", fname)
        if not os.path.isfile(srcp):
            return run_passthrough(job)
        try:
            shutil.copyfile(srcp, os.path.join(COMFY_IN, fname))
        except OSError:
            return run_passthrough(job)
        # B-leg bridge input = LoadLatent enum face value (input-root
        # flat file name — NOT an absolute path, NOT the output dir;
        # nodes.py LoadLatent.INPUT_TYPES enum shape along).
        b_path = fname
    _ab_leg_b(job, recipe, b_path)
    _ab_face(job)


def _run_h3_three_leg(job, lane=None):
    """H3 legacy three-leg pipeline (T -> D -> V) — the registered split,
    segment graph construction byte-level zero-change (regression-green
    leg F-1). F1-D换壳 along: the D leg runs on the lane that picked the
    job (user ruling 2026-11-25 12:1x 端口即路由律 — the DiT destination
    is the port the consumer bound to; the lane set is the alive-D-host
    mirror, so "which D" was decided at connect time, never here), and
    every artifact is addressed off the history outputs (§三 c), not off
    a disk sweep."""
    g = job.graph
    tag = job.pid[:12]
    empty_cache = os.path.join(CACHE_DIR, tag + "_empty.safetensors")
    av_cache = os.path.join(CACHE_DIR, tag + "_av.safetensors")
    emb_name = "facade_" + tag + ".safetensors"
    dit_url = (lane or {}).get("url") or A_URL

    aux = _aux_pick("T")
    aux_url = aux.get("url", "")
    # phase label: host name rides the landing dynamically (diagnostics
    # face exemption family; no consumer face and no outward face reads it)
    job.phase = "T@" + str(aux.get("name") or "?")
    # TK-D-20261201-3：锚点一次解析，T/D 两腿复用（build_t/build_dv 同图各调
    # 一次等价，此处复用＝省一次纯解析；anchors=None 缺省路径在守卫册在案）。
    anchors = resolve_split_anchors(g)
    tg = build_t(g, "conditioning/facade_" + tag, empty_cache, anchors)
    # TK-RAM-20261203-42 §一-3：T 段提交前入闸（TK-RAM-45 教义收口＝起跑垫
    # PAD 薄判定＝同闸同行制非第二闸；减项腿随退册，priv4 读数腿归登记腿）
    _weight_admission_or_reject("T", aux_url, tg)
    tpre = _gauge_pre("T", aux_url, tg)   # 登记腿 priv4 前读（RAM-45＝hand-off 腿随退册）
    tpid = _submit(aux_url, tg, "facade-" + tag + "-T")
    job.legs.append(("T", aux_url))   # TK-RAM-33 腿登记（提交点面值 T·宿主 aux）
    _seg_register(tpid, job, "T")
    try:
        th = _wait(aux_url, tpid)
        # TK-RAM-20261203-42 B3 登记腿＝提交成功回收时点（成功路＝装载完成
        # 最近可观测面；失败段禁登记＝多报破下界沿 _hot_register 同律）
        _weight_gauge_register("T", aux_url, tg, tpre)
    finally:
        _seg_release(tpid)
    # §三 c 一致性校验腿（fail-fast·非缺陷本体·预裁申明）：读取路径具名＝
    # th["outputs"]["9003"]["cache_path"] 列表直读首成员＋str 类型点验（M-1
    # 定形）；不合形＝报形缺位＝中性放行（现行为保全）。报出值与自建
    # empty_cache 经 os.path.normcase 字面等值对拍；不等＝任务级 raise。
    # M-2 已知界：对拍＝字面路径等值·非同文件判定——真机侧 expanduser().
    # resolve() 与门面 CACHE_DIR 自建路径无联接点/映射盘时字面同形；若
    # GATEWAY_WORK 走联接点/短名/映射盘＝字面不等＝假红 fail-fast（性质仍
    # 安全：误杀合法任务，绝不错源投喂）。
    # 红线：条件缓存永不取自 9003 面（该面内容＝AV latent 缓存非
    # conditioning）；扩形 _pick_output 消费面＝仅 V 段 mp4 既有调用。
    try:
        cp = th["outputs"]["9003"]["cache_path"]
        if not (isinstance(cp, list) and cp and isinstance(cp[0], str)):
            cp = None
    except (TypeError, KeyError, IndexError):
        cp = None
    if cp is not None and os.path.normcase(cp[0]) \
            != os.path.normcase(empty_cache):
        raise RuntimeError("empty cache mismatch @9003 (一致性校验·fail-fast)")
    # §三 d 条件缓存自定名推定路线（主理 13:17x 甲案预裁沿册·用户追裁通道
    # 沿册）：名字来源链＝注入时网关自定名恰一处（run_split 传
    # "conditioning/facade_" + tag → build_t 注入 9002 filename_prefix，
    # cond_split 注入面零动）＋原生落盘律逐字镜像（folder_paths.
    # get_save_image_path：basename(normpath(prefix)) + "_%05d" +
    # "_.safetensors"；counter = 同前缀名最大值+1）。00001 成立论证＝tag＝
    # uuid4 hex 前 12 位·一 pid 一 run（门面零内部重试·重提交换新 pid）＝
    # 同前缀旧档仅第三方手工投放时出现＝后端实施面走样非网关校验对象（
    # 08:1x-c 律）→推定名不中＝判缺＝任务级错＝fail-fast 非扫盘改拿。
    # 校验面＝恰一次 os.path.isfile 点验（对推定唯一路径的存在性点验＝
    # 确定性来源校验·非扫盘非枚举）；判缺 raise 现文案逐字零改。
    # 红线复申＝_newest 零复引／扫盘三族（目录遍历·通配符·修改时间）零新面
    # ／推定失败零目录列举兜底。
    cond_file = os.path.join(COMFY_OUT, "conditioning",
                             "facade_" + tag + "_00001_.safetensors")
    if not os.path.isfile(cond_file):
        raise RuntimeError("T reported no conditioning outputs (换源直取·"
                           "禁回落扫盘)")
    shutil.copyfile(cond_file, os.path.join(EMBEDS, emb_name))
    _free(aux_url)  # pipe3 policy: drop CLIP before the decode stage later

    job.phase = "D@A"
    dg = build_dv(g, emb_name, empty_cache, anchors)
    # TK-D-20261201-4 strip 腿换代（设计 §2.2 落点定形＝回填豁免落点居本
    # 现位；build_dv 内做会被本腿再摘＝无效落点）：摘除集＝DV_STRIP 基线
    # 清单 **减去** vae_backfill_closure 回填豁免闭包（D 留存侧必用 VAE
    # 供给链节点豁免摘除＋其边字节保全；途经 SelectVAEDevice 保留模板自有
    # device 面值＝现势律）。DV_STRIP 常量基线面值零动（判据对账面）。
    gone = set(DV_STRIP) - vae_backfill_closure(
        g, _t_member_ids(g, anchors["producer"]))
    for nid in gone:
        dg.pop(nid, None)
    for node in dg.values():
        for k, v in list((node.get("inputs") or {}).items()):
            if isinstance(v, list) and str(v[0]) in gone:
                node["inputs"].pop(k, None)
    # A11 认死采样器号随 anchors 化：切点编号解析自原图（切点现势不动＝
    # 现势仍 125 系面值，零位移律守卫册在案）
    dg["9001"] = {"class_type": "SaveMiniMaxH3AVLatentCache",
                  "inputs": {"samples": [resolve_cut_sampler(g), 0],
                             "cache_path": av_cache},
                  "_meta": {"title": "D: save av latent"}}
    # 架构分档改写＝DiT 腿提交前（dg 构造完备后·TK-F-20261128-6 §一）
    dg = split_rules.rewrite_arch_suffix(dg, _host_sm((lane or {}).get("host")))
    dpre = _gauge_pre("D", dit_url, dg)  # TK-RAM-20261203-42：priv4 登记腿前读（RAM-45＝hand-off 腿随退册）
    _ram_admission_or_reject("D", dit_url)  # TK-RAM-20261201-32 RAM 腿（GR-2 双账）
    # TK-RAM-20261202-38 勘正注④：提交点段宿主传参（dit_url :978 现成＝驻留基数所在）
    dpid = _submit(dit_url, dg, "facade-" + tag + "-D")
    job.legs.append(("D", dit_url))   # TK-RAM-33 腿登记（提交点面值 D·宿主 DiT lane）
    _seg_register(dpid, job, "D")
    try:
        _wait(dit_url, dpid)
        # success-return registration point (§三 a / §五 预裁申明一):
        # a failed segment may already have loaded weights = 多报 =
        # 破下界, so only the execution-success return writes the ledger.
        _hot_register((lane or {}).get("host") or "?", dg,
                      (empty_cache, av_cache, emb_name))
        # TK-RAM-20261203-42 B3 登记腿（提交成功回收时点·成功路装载完成面）
        _weight_gauge_register("D", dit_url, dg, dpre)
    finally:
        _seg_release(dpid)

    aux = _aux_pick("V", preferred=aux)
    aux_url = aux.get("url", "")
    job.phase = "V@" + str(aux.get("name") or "?")
    # TK-RAM-27 c案·V 门常驻强锚注入闸＝split_graphs.v_dedicated_declares
    # （仅 V-dedicated 门＝3001 --highvram 驻留契约门；T+V 双职旧形制门
    # 缺省字节零扰动）。锚节点居实例内 custom node 模块级 registry，清缓存
    # 不拆显存驻留（solution-space §10.4；先弃旧锚同拍挂新锚在锚节点内闭合）。
    vg = build_b(g, av_cache, anchor=v_dedicated_declares(
        (aux.get("services") or [])))
    # federation §十三: V is tail-latency critical -- insert at the head of
    # the T/V host queue so a pending decode never waits behind queued TE.
    # TK-RAM-20261203-42 §一-3：V 段提交前入闸（沿 D 形制对 VAE 枚面值；
    # B3 缺标定＝零触＝现势零位移。勘正注③如实注在册＝B 窗内 VAE 首装载
    # 无闸＋本闸居已装载后＝双记保守向＝闭合路＝B 登记腿事后补账）
    _weight_admission_or_reject("V", aux_url, vg)
    vpre = _gauge_pre("V", aux_url, vg)   # 登记腿前读（V aux 实例 priv4 两读）
    vpid = _submit(aux_url, vg, "facade-" + tag + "-V", front=True)
    job.legs.append(("V", aux_url))   # TK-RAM-33 腿登记（提交点面值 V·宿主 aux）
    _seg_register(vpid, job, "V")
    try:
        vh = _wait(aux_url, vpid)
        # TK-RAM-20261203-42 B3 登记腿＝V 段回收时点（VAE 台阶现读面）
        _weight_gauge_register("V", aux_url, vg, vpre)
    finally:
        _seg_release(vpid)
    mp4 = _pick_output(vh, ".mp4")
    if not mp4:
        raise RuntimeError("V reported no video outputs (换源直取·"
                           "禁回落扫盘)")
    job.outputs = {"92": {"videos": [{
        "filename": mp4["filename"],
        "subfolder": (mp4.get("subfolder") or "").replace("\\", "/"),
        "type": mp4.get("type") or "output"}]}}

    for p in (empty_cache, av_cache, os.path.join(EMBEDS, emb_name)):
        try:
            os.remove(p)
        except OSError:
            pass


def run_passthrough(job):
    job.phase = "full@A"
    # TK-RAM-33：单提交内联形制拆为两行＝机械等价（_submit 返回值先落名，
    # _wait 入参与调序逐字节不变）；legs 登记面自此可达（full 提交点面值）。
    # TK-RAM-20261203-42 勘正注③如实注＝passthrough/full 图含全套 loader＝
    # 现码零闸＝既有覆盖面登记级非扩面（用户 A 笔语境＝分段模式）；登记腿
    # 挂回收时点＝B3「所有权重」完整性（首入栈补账闭合路同款）。
    fpre = _gauge_pre("full", A_URL, job.graph)
    fpid = _submit(A_URL, job.graph, "facade-" + job.pid[:12])
    job.legs.append(("full", A_URL))  # TK-RAM-33 腿登记（提交点面值 full）
    h = _wait(A_URL, fpid)
    # §三 a 直修（TK-D-20261126-1 D-1）：_wait 返回＝历史条目本体
    # （L338 return h[pid]），values() 循环多余一层——首值＝prompt 五元列表，
    # 逐值 .get 必崩（真机 'list' object has no attribute 'get'）。直取。
    job.outputs = h.get("outputs", {})
    _weight_gauge_register("full", A_URL, job.graph, fpre)


# ---------------------------------------------------------------------------
# TK-RAM-20261201-33 乙域：任务级失败路径驻留回收（设计 §3.2 路由表＋
# §3.3 档①执行错·修订注①红 R1 补 B 行）。缺位本体＝TK-D-3 §3b 坐实的
# 1101 炸后权重驻留不卸（priv3 10.78→31.56GB 台阶全窗不还＝后段闸拒
# 基数下移成因）：except 分支现形制零回收。判定输入＝job.legs（_submit
# 成功后 append·只增不清）＝「本发在哪些宿主装过权重」的机械事实，
# 禁读异常文本、禁猜宿主（_HOT 成功登记律零触，失败语境空册禁作判据）。
# 回收≠取消语义：不碰 cancel 面（h_interrupt 本体零触；取消识别面缺位
# ＝候裁②随裁，本腿居 except＝执行错族统一扣＝保守超卸少报向，登记回执）。
# ---------------------------------------------------------------------------

# 段身份面值→动作 路由表（六面值闭集·设计 §3.2＋§七注记① B 行；表外
# 面值＝保守零动作＋落账，不猜）。free＝_free 现位逐字节复用；shrink＝
# 2001 te-pinvalve 实体刀（TK-RAM-30 在册面）。
_LEG_RECOVERY = {"D": "free", "A": "free", "full": "free",
                 "V": "free", "B": "free", "T": "shrink"}


def _post_failure_unload(job):
    """Failure-path resident-weight reclaim, routed off job.legs (TK-RAM-33
    乙域). Action set = legs projected onto _LEG_RECOVERY, deduped per url
    = 恰一发; a url carrying both a free-family leg and a T leg takes
    `free` = conservative over-unload (2001 dual-role door: TE 全卸一次性
    冷读税入代价账＝修订注③定形；T 行 shrink 只辖成功/静置语境的让路，
    两语境分账不互斥). Empty legs (pre-submit failure = gate reject /
    submit reject / build blow-up) = zero action. A reclaim leg must never
    become the second failure source: _free keeps its swallowing body,
    shrink 404/unreachable = silent landing, table-out seg face value =
    zero action + 落账. 已成功腿 no-op 合法入账（空池 shrink freed 0／
    无载 /free 空操作——legs 只增不清，修订注④）。"""
    if not job.legs:
        return
    acts = {}
    # 档③取消旗标点验（设计 §3.3＝缺省不回收·候裁②）：旗标承载位在册、
    # 置位面（h_interrupt 到达打标）随裁另笔＝本票不预置＝不预裁。现码零
    # 置位＝旗标恒 False＝执行错族照扣（保守超卸少报向＝登记回执）。
    if getattr(job, "cancelled", False):
        return
    for seg, url in job.legs:
        act = _LEG_RECOVERY.get(seg)
        if act is None:
            print("[facade] failure-recovery table-out seg %s @%s: "
                  "zero-action (缺位不猜)" % (seg, url), flush=True)
            continue
        prev = acts.get(url)
        acts[url] = "free" if (prev == "free" or act == "free") else act
    for url in sorted(acts):
        if acts[url] == "free":
            print("[facade] failure-recovery /free @%s" % url, flush=True)
            _free(url)
        else:
            print("[facade] failure-recovery /te-pinvalve/shrink @%s"
                  % url, flush=True)
            try:
                _post(url, "/te-pinvalve/shrink", {})
            except Exception:
                pass  # 404/不可达＝静默落账（回收腿禁成第二失败源）


# ---------------------------------------------------------------------------
# TK-RAM-20261202-41 任务间隙水位条件归还腿（成功尾收缩腿·成功语境禁 /free）
# 缺口本体＝RAM-40 归因收口（裁决注⑦）定性的「可清·不自返·每真 T 重生」pin
# 池循环＝归还时点缺位（清场语义现势仅手动二清腿时点存在）。刀体全在册实体面
# 复用：端点＝TK-RAM-30 `/te-pinvalve/shrink`（回环闸＋busy 闸＋free_pins
# destroy 路线归还物理页＝实例侧零写）；通道＝_post 本体逐字节复用；台账＝
# _admission_ledger_write 复用（同文件具名行）。与在册面分账不互斥＝
# RAM-38 `_yield_reclaim` 让路面（拒窗语境·T→shrink 型排除面一字不改）／
# RAM-33 乙域 `_post_failure_unload`（失败语境·本体一字不改）——本腿＝成功
# 尾既有时点，零新线程零定时器（裁决注④-4 实施钉死＝丙判退「新后台节拍面」
# 存续半条）。触发制式＝用户 2026-12-03 09:2x 水位条件裁决（D-20261203-ram41-
# waterline-conditional·覆盖设计 §一-1 无条件刀）：挂点时点现读 avail 对
# safety_lines 现读 line_A_safe.value——avail<线（过压力闸＝吃紧）→ 恰一发
# shrink（牺牲 ≈7.2s 级重建税保运行余量）；avail≥线（宽松）→ 零 POST＋落行
# skipped_waterline（驻留保下次运行性能·跳过也落账禁静默沿册）；读数 None＝
# 零动作＋落行 skipped（fail-safe＝发刀须吃紧被证实，缺证不砍）。
# ---------------------------------------------------------------------------


def _gap_shrink_enabled():
    """Env gate `GATEWAY_TE_GAP_SHRINK`（缺省开＝每成功任务一发无冷却窗；
    置 0＝撤退面一键全关＝连读数带行全零）。call-time 解析沿 `_yield_cooldown_s`
    /`_aux_wait_timeout_s` 同族现读形制（夹具短窗确定性＝零时钟注入条款沿册）；
    解析失败/缺位＝缺省开（缺位不猜＝缺省态即定形态）；唯一关闸面值＝0（0.0
    同值）。冷却窗不加＝节律天然每任务一发（任务粒度限频已内含·裁量输入面不加）。"""
    try:
        v = float(os.environ.get("GATEWAY_TE_GAP_SHRINK") or 1.0)
    except (TypeError, ValueError):
        return True
    return v != 0.0


def _gap_shrink_reclaim(job):
    """Success-tail waterline-conditional pin reclaim (TK-RAM-20261202-41).

    换型标签（TK-RAM-20261203-42 §一-4·登记级＝D-20261203 C 补裁归位）＝
    **分层/非全量上卡型·水位条件腿**：本刀射程＝pinvalve pin 池（pin backup
    层＝分层型「内存重复拷贝」对应物）＝C 补裁「非全量上卡型＝吃紧才归还」
    恰配＝原地归位；全量上卡型无条件清退腿（B2＋勘正 D「显存入驻即内存
    清退」）＝另型另腿＝42 观察相＋42c 动作腿＝两腿并存不互斥按装载型分岔。
    枚举本体与行为零改（票 §一-4；零位移族＝gap 全册重放在册）。

    job.legs (只增不清·提交点面值) projected onto seg=="T" = deduped url set,
    exactly one `/te-pinvalve/shrink {}` per url — action closed set = shrink
    only, 成功语境禁 /free（D/A 热态驻留 HOTWIN 保全＝RAM-33 语义零位移；
    `_LEG_RECOVERY` 表本体零改＝本腿不复用其 free 族）. No T leg (passthrough /
    full / AB2seg) = zero action zero row（缺位不猜沿册）.

    Waterline condition (用户裁决 D-20261203-ram41-waterline-conditional·
    挂点时点恰一读数): avail = `safety_lines.avail_phys_gb()`（具名探针复用＝
    复用非新建·GR-2 语境分账）对 `safety_lines.safety_lines()` 现读
    `ram_admission_lines.line_A_safe.value`（阈值来源闭集＝走既有装载路·
    **线面值禁抄入码**；line_A_hard registered_inactive 不入条件；条件线单线
    定形不引 ctx A/B 语境判定＝动作选择线≠准入闸语境腿防混账）. avail < 线 →
    发刀；avail ≥ 线 或读数/线缺位（None）→ 零 POST＋落行 skipped_waterline
    （fail-safe＝缺证不砍）. 本读数＝动作选择腿非第二闸：`ram_admission_gate`
    /提交点拒语义/拒行台账零触.

    Ledger（禁静默沿册·勘正注③案（b）写死行体）＝一 dispatch attempt 恰一行
    `{leg:"gap_shrink", ts, seg:"T", target:url, outcome, [三摘要字段]}`，
    outcome∈{ok,busy,absent,err,skipped_waterline}（裁决注④-3 五值闭集·
    RAM-42 随修⑤措辞勘正＝面值枚数五枚以票注④-3 闭集为准，枚举本体零改）：
    ok＝200 回包析出（空池 freed=0 仍 ok·三摘要必带·析自回包）／busy＝409
    busy 闸在跑拒（成功尾唯一跨 job 竞态型）／absent＝404 端点缺位／err＝其余
    异常族含不可达／skipped_waterline＝宽松或读数缺位. outcome≠ok 摘要缺位不猜
    不带＝busy-409 拒发与成功空池账面可分. env 门关闭＝不 dispatch＝零行.

    A reclaim leg must never become the second failure source（B8 先例沿册）：
    409/404/不可达/装载异常＝静默（不二次抛、不重试、不上抛任务错）非不落账.
    ts 自携沿 :546/:2576 先例."""
    if not _gap_shrink_enabled():
        return
    urls = []
    for seg, url in job.legs:
        if seg == "T" and url and url not in urls:
            urls.append(url)
    if not urls:
        return                      # 无 T 腿＝零动作零行（缺位不猜）
    avail, line_v = None, None
    try:
        avail = safety_lines.avail_phys_gb()
        line_v = (((safety_lines.safety_lines() or {})
                   .get("ram_admission_lines") or {})
                  .get("line_A_safe") or {}).get("value")
    except Exception as exc:        # 装载/读数异常＝读数缺位面（缺证不砍）
        print("[facade] gap-shrink waterline read failed: %s" % exc,
              flush=True)
    now = int(time.time())
    for url in urls:
        if avail is None or not isinstance(line_v, (int, float)) \
                or avail >= line_v:
            # 宽松（avail≥线·含恰平格）或读数/线缺位＝零 POST＋落行 skipped
            _admission_ledger_write({"leg": "gap_shrink", "ts": now,
                                     "seg": "T", "target": url,
                                     "outcome": "skipped_waterline"})
            continue
        outcome, summary = "err", {}
        try:
            resp = _post(url, "/te-pinvalve/shrink", {})
            outcome = "ok"
            if isinstance(resp, dict):
                for k in ("free_pins_reported_freed", "total_pinned_before",
                          "total_pinned_after"):
                    if k in resp:
                        summary[k] = resp[k]   # 析自回包（在册端点闭集字段）
        except urllib.error.HTTPError as exc:
            if exc.code == 409:
                outcome = "busy"
            elif exc.code == 404:
                outcome = "absent"
            # 其余 HTTP 码＝err（缺位不猜＝不猜端点语义）
        except Exception:
            pass                    # 不可达等异常族＝err（静默·恰一发尝试）
        rec = {"leg": "gap_shrink", "ts": now, "seg": "T", "target": url,
               "outcome": outcome}
        rec.update(summary)         # outcome=ok 必带／≠ok 缺位不猜不带
        _admission_ledger_write(rec)


async def _send_ws(evt, conns):
    """One send path for the ONE pool (复用清单·禁第二广播器): the pool
    never forks; only the addressing face gained the client key."""
    for ws in list(conns):
        try:
            await ws.send_json(evt)
        except Exception:
            WS_CLIENTS.pop(ws, None)


def _conn_targets(job):
    """Task-level addressing (§三 d). A connection that registered a
    clientId only sees its own job's task-level events; a connection that
    registered none keeps the pre-F1-D whole-broadcast compatibility."""
    out = []
    for ws in list(WS_CLIENTS):
        wc = WS_CLIENTS.get(ws)
        if wc is None:
            # --WS-BROADCAST-FALLBACK-- (恰一处·缺位连接回落全广播＝现行为保全)
            out.append(ws)
        elif job.client_id is None or wc == job.client_id:
            # --WS-TARGETED-PUSH-- (恰一处·按任务归属定向推)
            out.append(ws)
    return out


def _deliver(evt, job):
    if LOOP is None:
        return
    LOOP.call_soon_threadsafe(
        lambda: asyncio.ensure_future(_send_ws(evt, _conn_targets(job))))


# ---------------------------------------------------------------------------
# F1-D lane pool (母单实施要点 a/c; ARCH §6-a + §6-c; PRD FR-02/FR-05;
# 11:3x-a 拆段＝网关本职·11:4x-a 消费者面无感律·11:4x-b 并发数＝DiT 实例数;
# user ruling 2026-11-25 12:1x 端口即路由律: the outward ports ARE the
# routing — a consumer connects to its DiT port, so this gateway holds no
# task-body routing decision and NO selection function lands. Lane set ≡
# alive DiT host set (profile hosts services∋"D" = the door-set mirror;
# one door, one lane, one dedicated instance). Pool = one pipeline thread
# per lane, in-lane FIFO, per-lane concurrency 1 — the ADR-2 identity
# (总并发位＝存活 D 数×1) holds by construction, zero dispatch-selection
# code. T/V hosts stay shared single instances: T/V segments queue on the
# T/V host with V front=True (沿册·§6-a 边界② correct semantics, not part
# of the port-is-routing law). Degenerate equivalence clause ④ (rev2/M-1
# 勘正口径): one alive D host = one lane thread = the pre-F1-D single-
# worker FIFO byte-for-byte. k_table keeps exactly one consumer in this
# generation — the synthesized-progress weights (§三 e); speed_bias has
# zero consumers on this ticket and _host_gpu_trio stays untouched.
# ---------------------------------------------------------------------------
_LANES = {}          # host name -> lane dict (dispatcher-owned churn)
_LANE_PROBE_S = 0.5  # idle probe cadence (same shape as the old worker sleep)


def _lane_alive(url):
    # 复用清单点名: TCP presence = alive (§三 a) — the existing _probe_tcp
    # primitive, same gate semantics the door patrol carries; zero new probe.
    return _probe_tcp(url)[0]


def _lane_worker(lane):
    """One lane = one thread = in-lane FIFO, concurrency 1 (ARCH §6-a
    边界①②③). Dead lanes idle-poll (no pickup); retired lanes exit and
    the dispatcher re-arms it on revival (车道增删随热读＋存活翻转自然发生)."""
    while not lane.get("retired"):
        if not _lane_alive(lane["url"]):
            lane["up"] = False
            # 边界①: a dead lane = its instance restarted (or is
            # gone) = the ledger entry is void. Idempotent pop.
            _HOT.pop(lane["host"], None)
            time.sleep(_LANE_PROBE_S)
            continue
        lane["up"] = True
        job = None
        with QLOCK:
            if QUEUE and not lane.get("retired"):
                job = QUEUE.popleft()
        if job is None:
            time.sleep(_LANE_PROBE_S)
            continue
        _profile_refresh()  # worker pickup point (blade 4-A a): fresh face
        job.state = "running"
        job.lane = lane["host"]        # internal attribution (V-d closure)
        lane["busy"] = job.pid
        _deliver({"type": "execution_start",
                  "data": {"prompt_id": job.pid,
                           # TK-F-20261127-5 D2: native sample law --
                           # history messages carry the timestamp key;
                           # synthetic delivery-time value, epoch seconds
                           "timestamp": int(time.time())}}, job)
        try:
            if job.kind == "split":
                run_split(job, lane)
            else:
                run_passthrough(job)
            job.state = "done"
            _deliver({"type": "execution_success",
                      "data": {"prompt_id": job.pid,
                               # D2 timestamp key (same law as start above)
                               "timestamp": int(time.time())}}, job)
            _gap_shrink_reclaim(job)  # TK-RAM-20261202-41 成功尾水位条件归还腿
        except Exception as exc:
            job.state = "error"
            job.error = str(exc)[:500]
            print("[facade] job %s failed in %s: %s"
                  % (job.pid, job.phase, job.error), flush=True)
            # TK-RAM-20261201-33 乙域主接线：执行错回收腿（缺陷本位＝此分支
            # 现形制零回收＝TK-D-3 §3b 炸后驻留不卸）。legs 空＝提交前败＝
            # 零动作；取消识别面缺位＝候裁②——档③缺省不回收的机械落法＝
            # job.cancelled 旗标点验（现码零置＝旗标缺位＝执行错族照扣＝
            # 保守超卸向；h_interrupt 打标面随裁另笔，本票不预置）。
            _post_failure_unload(job)
            _deliver({"type": "execution_error",
                      "data": {"prompt_id": job.pid,
                               "exception_message": job.error}}, job)
        job.t_end = time.time()
        # TK-METER-20261210-1 挂点 B1（收口行）：t_end 赋值后一处落行覆盖
        # done/error 两相（沿现成收口位＝零新增状态翻转点）；不采 /queue
        # /history 轮询反推收口＝门面 state 翻转＝完成唯一权威源。
        _metering_close_row(job)
        lane["busy"] = None


def worker():
    """Dispatcher generation (was the single take-one-run-one worker —
    队头阻塞现形制 retired): syncs the lane pool with the hot-read profile
    plus TCP liveness and arms one pipeline thread per alive D lane.
    Threads are not instances (08:1x-c zero-pull clause: this face starts
    and retires threads only, never an instance)."""
    while True:
        try:
            _profile_refresh()    # worker pickup point family (4-A a)
            urls = {h.get("url", "") for h in _HOSTS}
            for name in [n for n, l in _LANES.items()
                         if l["url"] not in urls]:
                _LANES[name]["retired"] = True
                _LANES.pop(name, None)   # lane removed by the hot read
                _HOT.pop(name, None)
            for h in _HOSTS:
                if "D" not in (h.get("services") or []):
                    continue
                name = h.get("name") or "?"
                url = h.get("url", "")
                lane = _LANES.get(name)
                if lane is not None and lane["url"] != url:
                    lane["retired"] = True     # re-specified line: re-lane
                    _LANES.pop(name, None)
                    _HOT.pop(name, None)
                    lane = None
                if lane is None:
                    lane = {"host": name, "url": url, "up": False,
                            "busy": None, "thread": None, "retired": False}
                    _LANES[name] = lane
                    th = threading.Thread(target=_lane_worker, args=(lane,),
                                          daemon=True)
                    lane["thread"] = th
                    th.start()
        except Exception as exc:
            print("[facade] lane dispatcher error: %s" % exc, flush=True)
        time.sleep(_GUARD_CYCLE_S)


def _lane_diag():
    """诊断面申报 (§三 f · rev2/D-1 定形): mounted INSIDE the gateway key
    of /facade_status as the lanes/lanes_active subkeys — top-level five-
    key set zero add/remove; banned mounts: hosts key / jobs key /
    dit_ports / routable. 两制单列: this split-pool face and the door-
    form concurrency_model (F1-B execution_form face) never reference
    each other. Values derive from live pool state only — never literals.
    栈深 reads the task-level queue (J-16 甲: /queue 保持任务级自账 —
    lane-level pending detail would be 段内明细 on a consumer face)."""
    with QLOCK:
        depth = len(QUEUE)
    rows = []
    for name in sorted(_LANES):
        l = _LANES[name]
        rows.append({"host": name, "up": bool(l["up"]),
                     "busy": l["busy"], "depth": depth})
    return rows


# ---------------------------------------------------------------------------
# F1-D per-host WS bridge + synthesized progress (母单实施要点 c; ARCH
# §6-c ①-⑤; 11:4x-a 消费者面无感律执行面; user 2026-11-25 12:0x ComfyUI
# 原生 WS 样本律: outward event type names, lifecycle order and key shapes
# follow the native six-piece family (execution_start / progress /
# execution_success / execution_error with the prompt_id key) — any
# deviation from the native sample is a defect).
# Subscription governance = J-17 甲 (用户认可): one always-on loopback WS
# per profile host through the ONE existing app["sess"] (复用清单:
# ws_connect 经 sess, 禁第二 session 族); the subscription cid namespace
# "facade-bridge-<host>" stays disjoint from segment submit cids
# "facade-<tag>-<lane>" (federation §二.8 session-ownership law).
# M-2 named failure path: five existing selftests' fakes carry no /ws
# route — a failed subscribe is the COMMON path, not an exception: silent
# absorb (zero crash path), reconnect throttled on the existing
# _GUARD_CYCLE_S cadence (1.0s, ≤2s cap — no bare tight loop), zero
# periodic bare print (log-style family avoided away from the mech
# "profile reload rejected" and door_auto "[facade] virtual port"
# assertion families; print-once stamp left unused).
# ---------------------------------------------------------------------------
_BRIDGE_SUB_NS = "facade-bridge-"   # 具名锚：内部订阅命名空间（V-g 第四条坐实）
_BRIDGE_TASKS = {}                  # host name -> task (loop-owned, single)


def _job_bands(job):
    """§三 e segment weights wT:wD:wV = the job's k_table tier (档案数据面
    流入·零字面). Tier = the graph's step count (read off the graph nodes,
    form along split_graphs --steps face) matched to the NEAREST existing
    k_table tier — 禁外推 verbatim (ARCH §6-a 边界④). k_table missing or
    the step key unreadable = None = honest absence: raw segment progress
    gets dropped, no invented weights (缺位不猜 law family)."""
    if job.seg_bands is not None and job.seg_bands != {}:
        return job.seg_bands or None
    steps = None
    for nid in ("124", "159"):
        v = ((job.graph.get(nid) or {}).get("inputs") or {}).get("steps")
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            steps = v
            break
    kt = _PROF.get("k_table") or {}
    tier = None
    if steps is not None and kt:
        try:
            kbest = min((k for k in kt
                         if str(k).strip().lstrip("-").isdigit()),
                        key=lambda k: abs(int(k) - int(steps)))
            tier = kt.get(kbest)
        except (TypeError, ValueError):
            tier = None
    if not isinstance(tier, dict):
        job.seg_bands = False       # absence marker
        return None
    try:
        wt, wd, wv = (float(tier["T"]), float(tier["D"]), float(tier["V"]))
    except (KeyError, TypeError, ValueError):
        job.seg_bands = False
        return None
    s = wt + wd + wv
    if s <= 0:
        job.seg_bands = False
        return None
    job.seg_bands = {"T": (0.0, wt / s), "D": (wt / s, wd / s),
                     "V": ((wt + wd) / s, wv / s)}
    return job.seg_bands


def _bridge_event(evt):
    """One upstream frame, one judgement — task-level projection only.
    Native segment detail (executing / executed / execution_cached /
    injected 9001 family / any non-progress raw frame) = dropped; native
    progress = re-projected into the job's band with the monotone clamp
    (回退事件丢弃) and rewritten to the facade pid with ZERO node key
    (J-18 甲, 用户认可). A progress frame carrying keys beyond
    {prompt_id, value, max} carries segment internals = dropped — this IS
    the interception face V-d's red state exercises (rebuilt frames leave
    no marker side-channel either)."""
    if not isinstance(evt, dict) or evt.get("type") != "progress":
        return
    data = evt.get("data")
    if not isinstance(data, dict):
        return
    hit = SEG_JOBS.get(data.get("prompt_id"))
    if hit is None:
        return
    if set(data) - {"prompt_id", "node", "value", "max"}:
    # native sample law (user 2026-11-25 12:0x): a native progress
    # frame may carry the node key (upstream node identity) — a
    # legal input shape, stripped off the synthesized frame (J-18).
        return                      # 段内明细外泄面＝丢弃（拦截即在此）
    v, m = data.get("value"), data.get("max")
    if isinstance(v, bool) or isinstance(m, bool):
        return
    if not isinstance(v, (int, float)) or not isinstance(m, (int, float)):
        return
    if m <= 0:
        return
    job, seg = hit
    bands = _job_bands(job)
    if bands is None:
        return
    lo, wd = bands[seg]
    g = lo + (float(v) / float(m)) * wd
    if g > 1.0:
        g = 1.0
    if g < job.progress_last:
        return                      # 钳制：回退事件丢弃
    job.progress_last = g
    asyncio.ensure_future(_send_ws(
        {"type": "progress",
         "data": {"prompt_id": job.pid, "value": g, "max": 1}},
        _conn_targets(job)))


async def _bridge_conn(app, name, url):
    try:
        async with app["sess"].ws_connect(
                url.rstrip("/") + "/ws",
                params={"clientId": _BRIDGE_SUB_NS + name},
                timeout=10) as ups:
            async for msg in ups:
                if msg.type != aiohttp.WSMsgType.TEXT:
                    continue
                try:
                    evt = json.loads(msg.data)
                except Exception:
                    continue
                _bridge_event(evt)
    except asyncio.CancelledError:
        raise
    except Exception:
        return   # M-2: no /ws upstream = the common path — silent absorb;
                 # the supervisor re-subscribes on the throttled scan (J-17 甲)


async def _bridge_supervisor(app):
    """常连形制 (J-17 甲): desired set = _URLS (profile hot read); churn
    and liveness flips travel this one scan; a finished task (upstream
    closed / route absent) re-arms on the next cycle = throttled
    reconnect on _GUARD_CYCLE_S (M-2②). One supervisor task, no second
    loop, no per-cycle print."""
    while True:
        try:
            want = dict(_URLS)
            for name in [n for n in _BRIDGE_TASKS if n not in want]:
                _BRIDGE_TASKS.pop(name).cancel()
            for name, url in want.items():
                t = _BRIDGE_TASKS.get(name)
                if t is None or t.done():
                    _BRIDGE_TASKS[name] = asyncio.ensure_future(
                        _bridge_conn(app, name, url))
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            print("[facade] bridge supervisor error: %s" % exc, flush=True)
        await asyncio.sleep(_GUARD_CYCLE_S)


async def h_prompt(request):
    body = await request.json()
    # TK-KEY-20261210-1 单源律＝闸校验成功时挂 request 的 (label, fp)
    # 在此一次性读取，向下随体（Job/两行制）；本 handler 与收口腿禁重读
    # 册或 header。挂值缺位＝None（闸旁路夹具面）＝行键缺位不猜。
    key_id = getattr(request, _KEY_ATTR, None)
    graph = body.get("prompt")
    if not isinstance(graph, dict) or not graph:
        # TK-DEFECT-20261212-SENDGUARD 裁②随刀补＝缺图 400 补三段体
        # （shape 族三门面齐整＝400/shape_error 族值与 _shape_gate 拒体
        # 同族；message 面值零变＝既有观察面字面保持）。计量行不入＝该格
        # ext 未生＋载荷非图＝wf_sig/族解析无面＝缺位不猜沿制（如实登记）。
        return web.json_response(
            {"error": {"message": "missing prompt graph",
                       "type": "shape_error",
                       "code": "missing_prompt_graph"}}, status=400)
    # TK-DEFECT-20261212-SENDGUARD S1＝受理前置形状闸（挂点＝graph 非空
    # 判定后、classify/权重闸前；key 闸先于路由＝该拒行必带 key/fp）。
    # 伪图（任一节点无 class_type）由「入栈烧 passthrough 腿后 error
    # 收口」改「提交即 400 具名拒发＋计量拒发行」＝拒点从宿主搬回门面。
    shape_rej = _shape_gate(graph)
    if shape_rej is not None:
        ext = uuid.uuid4().hex
        print("[facade] intake refused %s (shape_error: missing_class_type"
              " nodes=%s)" % (ext, ",".join(shape_rej[1]["nodes"])[:200]),
              flush=True)
        # 计量拒发行沿 A2 挂点形制＝leg=submit＋outcome=rejected＋reason
        # 直取 400 体 error.code 面值（missing_class_type＝与拒因定名单源
        # 律）；kind 在拒支未判＝kind_task 不带（rej 腿本不消费＝缺位不猜）；
        # ext 与响应 prompt_ext 同源＝行↔响应反查可用（沿 prompt_ext 现键）。
        _metering_submit_row(graph, ext, None, rej=shape_rej,
                             key_id=key_id)
        return web.json_response(dict(shape_rej[1], prompt_ext=ext),
                                 status=shape_rej[0])
    # TK-F-20261126-3 S1 a：marker 硬闸废除，接通用判定链（FR-01 语义·
    # 运行面形制＝split_rules）。判定态（rev2 D-2）＝提交时刻结构命中＝
    # 执行采样器在场（EXEC_SAMPLERS 同族口径·采样器工厂除外）＋切点推导
    # 可达 ⇒ kind="split"；出界族（无执行采样器＝结构判定不可表达）⇒
    # kind="passthrough"（两态同值）。配方 miss／桥不可表达＝提交态兜底腿
    # （run_split→run_passthrough），kind 标签保留＝判定态不撤销。
    # kind 只落诊断面 jobs 现键内＝消费者面无感律（11:4x-a）。
    kind = split_rules.classify(graph)
    ext = uuid.uuid4().hex
    # TK-ARCH-20261202-2 域乙（08:53 在册白名单拒放·08:55 作用域闭集）：
    # 入栈前置权重在册校验闸（QUEUE.append 唯一入队点的前置）。拒＝该工作流
    # 不入栈（403 具名码＋台账行反查），门集/对外面/同窗在册工作流零扰动。
    rej = _weights_gate(graph, ext)
    if rej is not None:
        print("[facade] intake refused %s (%s: %s)"
              % (ext, rej[1].get("error"),
                 ",".join(rej[1].get("weights", []))[:200]), flush=True)
        # TK-METER-20261210-1 挂点 A2（拒发行）：拒也落行＝提交量对总需要
        # 拒发维度；与 profile_events 既有 submit_reject_weights* 行分账
        # 并存＝本行不带 unlock 流字段（防双账＝守卫 G3）。
        # TK-KEY-20261210-1：A2 腿同带 key/fp（该格必已过 key 闸）。
        _metering_submit_row(graph, ext, kind, rej=rej, key_id=key_id)
        return web.json_response(rej[1], status=rej[0])
    # TK-UNIGW-SIZEINJ-20261214-1 S-1 窄注入腿调用点（use_custom_size 派生
    # ＝qwen 合并档 t2i 形制滚 468.switch 一字段）：挂点＝_weights_gate 通过
    # 后、Job 入栈前＝注入后的 graph 即入栈/提交宿主之图。A1 计量行读面
    # （width/height/batch/steps 键值）零变＝注入只动 switch＝行制零触沿制。
    # S-1b 兜底警示＝滚 switch 时 456 入参 w/h 与计量同族读面（_meter_params
    # 全图 max 读）不一致 ⇒ print 恰一行归因（每次受理至多一行＝不刷屏口径）；
    # 一致 ⇒ 零 print。fail-soft＝注入腿任何异常零扰动受理（计量壳
    # :804-806 先例同款）＝异常时按原图入栈（退化缺陷原态＝不炸受理）。
    try:
        _sz = _size_semantics_apply(graph)
        if _sz is not None:
            _sz_inj, _sz_hit, _sz_meter, _sz_why = _sz
            _mw, _mh = _sz_meter.get("width"), _sz_meter.get("height")
            if _sz_hit[1] != _mw or _sz_hit[2] != _mh:
                print("[facade] size-semantics warn %s (qwen-merged t2i "
                      "injected switch=true; EmptyLatentImage #%s w/h=%s/%s"
                      " vs meter-read %s/%s mismatch)"
                      % (ext, _sz_hit[0], _sz_hit[1], _sz_hit[2], _mw, _mh),
                      flush=True)
    except Exception as exc:
        print("[facade] size-semantics inject error: %s" % exc, flush=True)
    # 12:1x 端口即路由律: no selection face here — the job joins the one
    # whole-machine task-level FIFO (J-16 甲 self-ledger, /queue two-key
    # closed set zero perturbation) and is picked up by exactly one lane
    # thread (in-lane FIFO, per-lane concurrency 1). The DiT destination
    # was fixed by the port the consumer connected through; this gateway
    # picks nothing (选路概念整体不成立).
    cid = body.get("client_id")
    cid = cid if isinstance(cid, str) else None
    klabel, kfp = key_id if key_id is not None else (None, None)
    job = Job(ext, kind, graph, cid, key=klabel, fp=kfp)
    JOBS[ext] = job
    with QLOCK:
        QUEUE.append(job)
    # TK-METER-20261210-1 挂点 A1（提交行）：QUEUE.append 成功后、return 前
    # ＝「提交成功后」时点律（入栈异常不落）；乙档参数直读＋族集合在此记。
    # TK-KEY-20261210-1：A1 腿带 key/fp（闸保证受理必过校验＝挂值在位）。
    _metering_submit_row(graph, ext, kind, key_id=key_id)
    print("[facade] queued %s (%s)" % (ext, job.kind), flush=True)
    return web.json_response({"prompt_id": ext, "node_id": ext})


async def h_history(request):
    pid = request.match_info.get("pid")
    done = {j.pid: j.history_entry() for j in JOBS.values()
            if j.state in ("done", "error")}
    if pid:
        return web.json_response(done.get(pid, {}))
    return web.json_response(done)


async def h_queue(request):
    running = [[j.pid, j.graph] for j in JOBS.values() if j.state == "running"]
    with QLOCK:
        pending = [[j.pid, j.graph] for j in QUEUE]
    return web.json_response({"queue_running": running,
                              "queue_pending": pending})


async def h_view(request):
    async with request.app["sess"].get(
            B_URL + "/view?" + request.query_string) as r:
        body = await r.read()
        return web.Response(body=body,
                            content_type=r.content_type or "image/png")


async def h_object_info(request):
    async with request.app["sess"].get(A_URL + "/object_info") as r:
        return web.json_response(await r.json())


async def h_system_stats(request):
    try:
        return web.json_response(_get(A_URL, "/system_stats"))
    except Exception as exc:
        return web.json_response({"error": str(exc)}, status=502)


async def h_free(request):
    payload = await request.json()
    for base in (A_URL, B_URL):
        try:
            _post(base, "/free", payload)
        except Exception:
            pass
    # unload observation leg (§三 c): the controlled-face /free is
    # whole-machine unload semantics = every DiT lane entry goes
    # with it (clearing may exceed the broadcast target = 少报
    # direction = 合规下界, 观察面纯读语义零 body 解析改写).
    for _n in list(_HOT):
        _HOT.pop(_n, None)
    return web.json_response({})


async def h_interrupt(request):
    payload = {}
    try:
        if request.can_read_body:
            payload = await request.json()
    except Exception:
        pass
    for base in (A_URL, B_URL):
        try:
            _post(base, "/interrupt", payload)
        except Exception:
            pass
    return web.json_response({})


# ---------------------------------------------------------------------------
# unified status face (facade-contract v0.2 §10, J-3/RR-③④) — blade 2
# GET /gateway/status  envelope unified-status/v0, domain=comfy.
# One row per DiT host (one-to-one law). machine_id = real terminal id
# (USER RULING 2026-11-24 12:00: report COMPUTERNAME, short alias "002" is
# a spoken shorthand only and must never enter payloads).
# Auth: TK-KEYWL-20261213-1 终裁⑤乙＝admin 族（旧 env token 制式第二 auth
# 源）整族退役＝本径与 /facade/ 全族改落 key 闸内（auth_key_middleware
# method×path 全矩阵 default-deny＝闸先于路由沿 blade 1＝401 先于 404
# 门辨收口为一格）。A 域三面消费腿改取头不改身份（册内 nas-pool／
# nas-outbound-ext002 身份已在＝x-api-key 域内 key）。
# ---------------------------------------------------------------------------


@web.middleware
async def profile_refresh_middleware(request, handler):
    # blade 4-A a): every HTTP face entry pays one guard call (hit path =
    # one os.stat, no open/parse). Registered after auth in the middleware
    # list = auth stays outermost (gate still precedes routing, blade 1
    # semantics untouched); the five semantic-face handlers themselves
    # stay byte-identical (blade 4 §三 d zero-perturbation anchors).
    _profile_refresh()
    return await handler(request)


# ---------------------------------------------------------------------------
# key 三件套已 vendor 至 gateway/keyauth.py（TK-KEYAUTH-20261211）＝
# import 随动腿：别名绑定使调用点零改名（_keys_load／_key_fp_from_headers／
# _keys_shape_ok／_keys_path）；装载器族可变状态随族迁 keyauth（开窗读码
# 定＝随迁枝＝三既有册 fg._KEYS_CACHE 直戳复位的冷面语义由 guard 元组独立
# 保证＝§三-2 全册重放全绿直证）。策略面（auth_key_middleware／_key_denial／
# _key_reject_row／_KEY_ATTR）留门面＝§一-3 不 vendor 面。
# ---------------------------------------------------------------------------
import keyauth as _keyauth  # noqa: E402  （vendor 单源＝§一-1）

_keys_path = _keyauth.keys_path                   # 别名绑定零改名
_keys_shape_ok = _keyauth.keys_shape_ok
_keys_load = _keyauth.keys_load
_key_fp_from_headers = _keyauth.key_fp_from_headers


# Guarded face: TK-KEYWL-20261213-1（白名单退役刀·主理终裁①甲＋裁注①升级）
# ＝单格制与 GET 白名单具名闭集随退役**整删**（豁免清零＝代码面零豁免残留
# ＝退役直证判据＝全仓 grep 零命中）＝闸判改 method×path 全矩阵 default-deny：
# GET 全径入闸／POST 全径入闸（现读 POST 径闭集五枚＝/prompt /free /interrupt
# /facade/stop /facade/switch，其中 stop/switch 原 admin 裸奔面收口改 key 取头）
# ／其余 method（PUT/DELETE/PATCH/OPTIONS 及未名）全径入闸＝闸先于路由＝
# 401 先于 405/404（门辨收口为一格「闸内一律 401 先于路由」＝路由面对已
# 认证请求照旧）。POST /prompt 语义零变＝四具名码沿册；GET/POST 及未名
# method 拒行一律带 method 键（票二终裁①制沿册扩至全矩阵）。
# Request-side carrier for the verified (label, fp) pair — single-source
# law (§一 / 设计 §二-3): read once at the gate, handed to h_prompt and
# the Job; rows and close never re-read the ledger or the headers.
_KEY_ATTR = "_key_id"


def _key_denial(code, message):
    """401 three-part body (the admin-family auth_error shape, §一-3)."""
    return web.json_response(
        {"error": {"message": message, "type": "auth_error", "code": code}},
        status=401)


def _key_reject_row(code, request, fp, method=None):
    """Named reject row into the metering ledger (§一-7): leg reject_key,
    written by the middleware reject branch. NOT the _metering_submit_row
    shape (that one binds graph/ext — here no pid exists yet = 缺位不猜,
    so key_unset/keys_unset rows carry no fp either). fail-open shell as
    every metering leg (异常＝该发缺行＋一行归因，拒发语义零扰动).
    TK-KEYP0-20261213-2 终裁①＝method 键随刀补一枚：GET 读面拒行带
    method 键（GET/POST 拒行分账＝审计 P1-3 的 C2 半边顺收）；POST 入栈
    面拒行不带＝既有行键闭集零扰动（task_metering 册 G1 扫尾在岗直证）."""
    try:
        rec = {"ts": int(time.time()), "leg": "reject_key", "code": code,
               "path": request.path}
        if method is not None:
            rec["method"] = method
        if fp is not None:
            rec["fp"] = fp
        _task_metering_write(rec)
    except Exception as exc:
        print("[facade] key reject row failed: %s" % exc, flush=True)


@web.middleware
async def auth_key_middleware(request, handler):
    """Intake key gate (TK-KEY-20261210-1): fail-closed before routing
    (blade 1 middleware-precedes-routing precedent). Ledger unusable ->
    keys_unset; no usable header -> key_unset; fp outside the ledger ->
    invalid_key. Refusals answer, they never stop the process (册＝运行
    面数据，补册即恢复＝区别于 bat 层 token 拒启动). On pass the
    (label, fp) pair rides on the request for the metering legs.
    P0 两律补装（TK-KEYSYM-20261211-P0TWOLAW 枚③＝裁①甲＋裁②甲落定）＝
    装载→取 fp→查集整段单 try 总 catch fail-closed：链异常（encode 残余面/
    属性族）从异常逃逸（500/断连族）改为干净 401 具名拒因 key_auth_error＋
    reject_key 拒行在账（拒行复用 _key_reject_row 现成 fail-open 壳＝自身
    异常不 drop socket＝沿 C1 key_identity catch 同族语义）；三存量拒因
    语义与 401 字节体零变＝非受护面直通行零触。
    TK-KEYP0-20261213-2 GET 读面收紧（default-deny＋白名单具名闭集）随
    TK-KEYWL-20261213-1 白名单退役刀升级为 method×path 全矩阵 default-deny
    ＝豁免清零（终裁①甲：白名单整删／裁注①：单格制整删＋POST 全径入闸／
    终裁⑤乙：admin 豁免面随族退役清零）。现势闸判＝一切 (method, path)
    落闸内＝GET／POST／其余 method（PUT/DELETE/PATCH/OPTIONS 及未名）全径
    入闸＝无豁免格；闸先于路由＝401 先于 405/404（门辨收口为一格）；四具名码
    ＋三段体＋_key_reject_row 全复用零另造；拒行带 method 键（票二终裁①
    GET 制沿册扩至全矩阵＝非入栈面拒行同样分账），唯 POST /prompt 入栈面
    现护格语义零变＝拒行不带 method 键（既有行键闭集零扰动＝task_metering
    册 G1 扫尾在岗直证）。"""
    # TERMDOM 刀一＝入栈面现护格路径面值随命名域滚（POST /comfy/prompt＝
    # 更名后继＝拒行不带 method 键的既有行键闭集零扰动语义逐字节保持＝
    # TK-KEYP0-20261213-2 终裁①制沿册）
    mkey = None if (request.method, request.path) == ("POST", "/comfy/prompt") \
        else request.method
    try:
        face = _keys_load()[2]
        if face is None:
            _key_reject_row("keys_unset", request, None, mkey)
            return _key_denial("keys_unset", "facade key ledger not available")
        fp = _key_fp_from_headers(request.headers)
        if fp is None:
            _key_reject_row("key_unset", request, None, mkey)
            return _key_denial("key_unset", "no facade key provided")
        label = face.get(fp)
        if label is None:
            _key_reject_row("invalid_key", request, fp, mkey)
            return _key_denial("invalid_key", "facade key not registered")
    except Exception:
        _key_reject_row("key_auth_error", request, None, mkey)
        return _key_denial("key_auth_error", "facade key gate error")
    setattr(request, _KEY_ATTR, (label, fp))
    return await handler(request)


def _machine_id():
    # real-cased terminal id: socket.gethostname() preserves case
    # (COMPUTERNAME env is uppercased on Windows); same source as LLM face.
    import socket
    return (socket.gethostname()
            or os.environ.get("COMPUTERNAME")
            or _PROF.get("machine_id") or "unknown")


# ---------------------------------------------------------------------------
# TK-METERPUSH-20261212-1 read-only metering exit — GET /facade/metering?since=
# <byte offset>（甲案 A 定时拉取＝用户 12-12 终裁）. env 门 opt-in
# GATEWAY_METER_EXIT（缺省＝route absent＝404＝TK-F-20261125-4 J-19 甲先例）;
# TK-KEYWL-20261213-1 终裁⑥＝本径改落 key 闸内（auth_key_middleware 全矩阵
# 承之＝A 侧拉取腿带域内 key＝EXT 鉴权条款随动归主理路由）. 读段共
# _TASK_METERING_LOCK 只读一次＋完整行only（撕裂尾行不可见）＋非行首入参对齐
# 下一行首. 身份＝_machine_id()＋_SERVE_PORT 派生（零新 env＝裁定②）.
# since>filesize＝reset:true 从 0 重放（fail-safe＝keys_pull 滚用）; 读面异常
# ＝stdout 一行归因＋500（不拖服务＝:653-654 写腿 fail-open 对称）.
# ---------------------------------------------------------------------------
def _meter_exit_open():
    return (os.environ.get("GATEWAY_METER_EXIT") or "").strip().lower() \
        in ("1", "true")


def _meter_exit_limit(name, default):
    try:
        v = int(os.environ.get(name) or "")
    except ValueError:
        return default
    return v if v > 0 else default


async def h_metering_exit(request):
    try:
        since = int(request.query.get("since", "0"))
        if since < 0:
            raise ValueError
    except ValueError:
        return web.json_response(
            {"error": {"message": "since must be a byte offset",
                       "type": "shape_error", "code": "bad_since"}}, status=400)
    try:
        path = os.path.join(env.work_dir(), _METER_FILE)
        with _TASK_METERING_LOCK:
            reset = since > os.path.getsize(path)
            start = 0 if reset else since
            with open(path, "rb") as f:
                if start > 0:            # 非行首入参＝对齐下一行首
                    f.seek(start - 1)
                    if f.read(1) != b"\n":
                        start += len(f.readline())
                blob = f.read()
    except Exception as exc:
        print("[facade] metering exit read failed: %s" % exc, flush=True)
        return web.json_response(
            {"error": {"message": "metering exit read failed",
                       "type": "gateway_error",
                       "code": "metering_exit_error"}}, status=500)
    blob = blob[:blob.rfind(b"\n") + 1]  # 完整行only（撕裂尾行不可见）
    max_r = _meter_exit_limit("GATEWAY_METER_EXIT_MAX_ROWS", 2000)   # §六-2
    max_b = _meter_exit_limit("GATEWAY_METER_EXIT_MAX_BYTES", 1048576)
    rows, used, head_ts, tail_ts = [], 0, None, None
    for ln in blob.splitlines(True):
        if len(rows) >= max_r or (rows and used + len(ln) > max_b):
            break
        try:
            rec = json.loads(ln)
        except ValueError:
            break
        rows.append(rec)
        used += len(ln)
        t = rec.get("ts") if isinstance(rec, dict) else None
        head_ts = t if head_ts is None else head_ts
        tail_ts = t
    return web.json_response(           # 行体＝册行 json.loads 原样（G2）
        {"machine_id": _machine_id(), "listen_port": _SERVE_PORT,
         "cursor_from": start, "cursor_next": start + used,
         "reset": reset, "head_ts": head_ts, "tail_ts": tail_ts,
         "rows": rows})


def _register_meter_exit_route(router):
    # TERMDOM 刀一（裁定一）＝面值随滚 /comfy/metering＝env 闸 GATEWAY_METER_EXIT
    # 语义零变（缺省＝route absent＝404＝开闸即按 {alias}/* 规范自然在册）.
    if _meter_exit_open():
        router.add_get("/comfy/metering", h_metering_exit)


def _host_of_port(port):
    """档案 hosts 行按端口对表（_port_of 现成件形制）。"""
    for h in _HOSTS:
        if _port_of(h.get("url", "")) == port:
            return h
    return None


def _unified_rows():
    """Status-face rows: one row per OPEN door (TK-F-20261125-1 §三 a,
    J-5 甲: 行源＝开态门集). vport = the door-table key; the profile host
    row is looked up per door upstream port for the gpu trio (对表缺位＝
    三件套取数缺位形制保持·行仍报＝门即候选行，一一对应律的门形态投影).
    current_tasks/available come from the per-door /queue cache (R-002-3
    synthesis on the :8188 face); no fresh-enough reading = the two keys
    are paired-absent together (R-002-2 缺位弃权镜像·§五 勘正①), never a
    guessed value and never a null third state. Empty door set = empty
    ports[] = whole-machine offline for the NAS face (A6 mirror).
    """
    rows = []
    now = time.time()
    for vport, d in sorted(_DOORS.items()):
        if not d["open"]:
            continue
        h = _host_of_port(_port_of(d.get("upstream") or ""))
        g = next((x for x in _PROF.get("gpus", [])
                  if x.get("uuid") == h.get("gpu_uuid")), {}) if h else {}
        read = _QUEUE_READS.get(vport)
        fresh = bool(read) and (now - read[0]) <= _QUEUE_READ_TTL_S
        slots = int((h or {}).get("slots", 1))  # contract: default slots=1
        sb = g.get("speed_bias")
        row = {"vport": vport, "engine": _decl_face("engine")}
        if h is not None:
            # trio: current reading shape kept byte-for-byte
            row["gpu_bind"] = (
                ["%s (%s)" % (g.get("uuid"), g.get("name"))]
                if g.get("uuid") else [])
            row["vram_gb"] = int(round((g.get("vram_mib") or 0) / 1024.0) or 0) or None
        if fresh:
            _ts, running, queued = read
            row["available"] = max(0, slots - max(running, queued))
            row["current_tasks"] = {"in_flight": running, "queued": queued}
        if h is not None and sb is not None:
            row["speed_bias"] = {
                "value": sb,
                "bench_id": _decl_face("bench_id"),
                "measured_at": _PROF.get("built_at"),
                "source": "prior",   # face side always prior (contract rule)
            }
        rows.append(row)
    return rows


async def h_unified_status(request):
    # auth for this face = the single key gate (auth_key_middleware,
    # TK-KEYWL-20261213-1); success response body shape is untouched since
    # blade 2 QA green.
    return web.json_response({
        "schema": "unified-status/v0",
        "machine_id": _machine_id(),
        "domain": _decl_face("domain_value"),
        "generated_at": int(time.time()),
        "ports": _unified_rows(),
    })


# ---------------------------------------------------------------------------
# facade report face (facade-contract v0 §4, GET /facade/report) — blade 3
# (TK-A-20261124-3). Slow loop for A (5s+). J-3 hard clause: fully
# independent handler, computed fresh per request — never reads the
# /gateway/status composed result, never calls _unified_rows(), shares no
# cached object with it. Status-face-only keys (domain / available /
# current_tasks) must never appear in this payload.
# Auth = the single key gate (auth_key_middleware, method×path full matrix,
# TK-KEYWL-20261213-1); zero new auth code on this face.
# ---------------------------------------------------------------------------

_REPORT_ROLE = None  # set from --role launch arg (see main), J-3 甲


def _report_role():
    # J-3 甲 ruling: role = launch arg or profile current value, direct
    # read only; no source -> the key is absent from the payload.
    # Tier table is blade 4 scope; inventing aliases is banned.
    return _REPORT_ROLE or _PROF.get("role")


def _report_gpu(h):
    return next((x for x in _PROF.get("gpus", [])
                 if x.get("uuid") == h.get("gpu_uuid")), {})


def _report_tenants(h):
    # resident_tenants = direct read of the profile registration face,
    # two sources:
    #  1) measured_lane_bias.entries[].resident_tenant matched by gpu_uuid
    #     (on-record entry, e.g. Pro5000 -> "strata-llm-pinned");
    #  2) the --vram-headroom guard marker inside this host's launch args
    #     (same profile-registered signal _host_gpu_trio already surfaces).
    # Never inferred from vram usage: unregistered -> empty list.
    tenants = []
    seen = set()
    for e in (_PROF.get("measured_lane_bias") or {}).get("entries", []):
        if (isinstance(e, dict) and e.get("gpu_uuid") == h.get("gpu_uuid")
                and e.get("resident_tenant")):
            t = str(e["resident_tenant"])
            if t not in seen:
                seen.add(t)
                tenants.append({"abstraction": "tenant", "note": t})
    if "--vram-headroom" in (h.get("launch") or []):
        guard = "vram-headroom guard (co-resident LLM suspected)"
        if guard not in seen:
            seen.add(guard)
            tenants.append({"abstraction": "guard", "note": guard})
    return tenants


def _report_rows():
    # Two-regime filing (TK-F-20261125-7, 12:4x): this face is the inward
    # ledger — every managed host is listed here, auxiliary rows included
    # (registration is inward-visible). Outward faces stay DiT-only per
    # 11:4x-b. The vport key here carries the instance port number = a
    # ledger id sense, not a virtual door plate; renaming or reshaping it
    # is a contract-face change = another ticket (note filed in receipt).
    # One row per managed host (profile hosts[] — the full managed set,
    # not DiT-filtered here); every value a direct profile read.
    # Missing profile field -> key absent, never a guessed value.
    rows = []
    for h in _HOSTS:
        g = _report_gpu(h)
        row = {"vport": _port_of(h.get("url", "")), "engine": _decl_face("engine")}
        if g.get("uuid"):
            # federation card-labeling law: GPU-UUID + model name,
            # never a bare index.
            row["gpu_bind"] = ["%s (%s)" % (g.get("uuid"), g.get("name"))]
        if g.get("vram_mib"):
            row["vram_gb"] = int(round(g["vram_mib"] / 1024.0))
        if g.get("speed_bias") is not None:
            row["speed_bias"] = {
                "value": g["speed_bias"],
                "bench_id": _decl_face("bench_id"),
                "measured_at": _PROF.get("built_at"),
                "source": "prior",   # face side always prior (contract rule)
            }
        row["resident_tenants"] = _report_tenants(h)
        rows.append(row)
    return rows


async def h_facade_report(request):
    # GET /facade/report (contract §4.1; J-1 closed = GET per contract).
    # Fields one-for-one against §4.2.
    payload = {
        "machine_id": _machine_id(),       # same source as status face, no 2nd copy
        "generated_at": int(time.time()),  # epoch seconds
        "ports": _report_rows(),
        # 13:1x 热态自账律 (TK-F-20261125-6): the authority for the hot
        # face is the gateway's own per-lane ledger — the last model set
        # this gateway successfully submitted for that DiT lane. Zero
        # inference, zero VRAM diff: diff guesswork must never
        # impersonate the authority on this face (禁令保留字样). The
        # value is never null, so the contract decision 10 fallback
        # clause has no arm condition left on this gateway side.
        "hot_set": _hot_payload(),
    }
    role = _report_role()
    if role:
        payload["role"] = role
    if "layout" in _PROF:            # display note only; absent = absent
        payload["layout"] = _PROF.get("layout")
    notes = {}
    for k in ("ram_free_th", "disk_read_gbps"):
        if k in _PROF:
            # TK-RAM-20261201-32 ④: the ram_free_th display face reads the
            # manifest legacy row (single source; the guard asserts
            # manifest.legacy.ram_free_th == profile.ram_free_th, so the
            # value face stays equivalent — key set zero change, §三-8).
            notes[k] = (safety_lines.legacy_ram_free_th()
                        if k == "ram_free_th" else _PROF.get(k))
    if notes:
        payload["machine_notes"] = notes
    return web.json_response(payload)


async def h_status(request):
    rows = _dit_rows() if not _peer_is_loopback(request) else _port_table()
    return web.json_response({
        "gateway": {"port": _SERVE_PORT, "bind": _SERVE_HOST,
                    "version": "rev17g",
                    # F1-D §三 f · rev2/D-1 定形：拆段池申报挂 gateway 键块
                    # 内嵌子键 lanes/lanes_active（顶层五键集合零增删；禁触
                    # hosts 键／禁 jobs 内嵌／dit_ports·routable 无内嵌受体）。
                    # 诊断面豁免族（§三 g 先例）：lanes 族禁入消费者三面与
                    # 对外三面；申报源＝池实况派生，零写死。
                    "lanes": _lane_diag(),
                    "lanes_active": sum(1 for l in _LANES.values()
                                        if l["up"])},
        "dit_ports": rows,
        "routable": bool(rows) and all(r["up"] for r in rows),
        "hosts": {r["name"]: {"url": r["url"], "up": r["up"]} for r in rows},
        "jobs": {j.pid: {"kind": j.kind, "state": j.state, "phase": j.phase,
                         "error": j.error} for j in JOBS.values()},
    })


def _port_of(url, default=0):
    try:
        from urllib.parse import urlparse
        return urlparse(url).port or default
    except Exception:
        return default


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


def _host_gpu_trio(h):
    g = next((x for x in _PROF.get("gpus", [])
              if x.get("uuid") == h.get("gpu_uuid")), {})
    tenant = ("vram-headroom guard (co-resident LLM suspected)"
              if "--vram-headroom" in (h.get("launch") or []) else None)
    return {"speed_bias": g.get("speed_bias"),
            "vram_mib": g.get("vram_mib"),
            "resident_tenant": tenant}


def _port_table():
    rows = []
    for h in _HOSTS:
        url = h.get("url", "")
        up, ms = _probe_tcp(url)
        row = {
            "name": h.get("name"),
            "port": _port_of(url),
            "url": url,
            "services": h.get("services", []),
            "gpu_uuid": h.get("gpu_uuid"),
            "up": up,
            "latency_ms": ms,
            "direct_from_lan": False,
            "is_dit_host": "D" in (h.get("services") or []),
        }
        # federation §二.6: capacity (vram_mib) and compute (speed_bias)
        # reported side by side -- never derived from each other.
        row.update(_host_gpu_trio(h))
        rows.append(row)
    return rows


def _dit_rows():
    """Outward port inventory: DiT-capable hosts only (contract one-to-one law).

    rev17g hotfix: segment lane hosts (services without "D") must never
    appear on NAS-facing tables -- they cannot consume DiT work and used
    to leak internal topology (NAS sentinel report 2026-11-24 02:48).
    """
    return [r for r in _port_table() if r["is_dit_host"]]


def _peer_is_loopback(request):
    return (request.remote or "") in ("127.0.0.1", "::1")


# ---------------------------------------------------------------------------
# per-door capability rows (TK-F-20261125-2 F1-B §三 a): one row per OPEN
# door, same row-source law as _unified_rows() (the mechanical base that
# keeps the two outward faces free of contradiction). Shared data plane,
# NOT a shared handler: rows are built here, the status-face payload
# objects are never reused; queue-depth readings come read-only from the
# F1-A cache face (_QUEUE_READS / _QUEUE_READ_TTL_S), zero second reader.
# Anchors: D-20261125 08:0x (a tier row with vport null instantiates zero
# doors: routing/registration/capability faces never see that instance),
# 08:1x-a (door existence carries the DiT-class declaration; lane "D" is
# a declaration, not runtime classification, zero classification code on
# this face), 08:1x-b (planning values: bias / bench yardstick / tier
# inputs are published as-is from the archive face; live readings travel
# their own track, the two never mix), 08:1x-c (facade duties closed set:
# probe per own config, filter alive-and-registered DiT doors, expose the
# mapping; this face is the outward declaration of duties 2+3, zero
# launch side effects), ARCH 6-d + parent-ticket 实施要点 d
# (concurrency_model declares the lane=D queue semantics; per-door
# bias/presence/alive detail; each door answers with its real /queue
# depth), J-6/J-8 甲 (real instance urls stay off both outward faces;
# host topology lives on the native diagnostics face /facade_status only).
# ---------------------------------------------------------------------------

# J-9 乙 (D-20261125 08:3x ruling, verbatim value text): the facade
# self-ledger stays on the capability face with an honest scope note:
# static declaration string, carries no reading logic, present in every
# payload. Authoritative queue depth = per-door ComfyUI /queue.
_SELF_LEDGER_SCOPE = ("计数只覆盖经网关拆段/主门通道任务；经分段门转发任务不在此账；"
                      "权威排队读数＝逐门 ComfyUI /queue 真深度")


def _door_capability_rows():
    """Per-door capability rows for the two outward faces (F1-B §三 a).

    Outward row key closure (TK-F-20261126-4 §四, 21:13 minimal-field
    law + 21:17 ceiling-declaration law): vport / engine / up / available
    / current_tasks / max_concurrency. max_concurrency = 1 is a static
    framework fact (ComfyUI single-task serial), never a live reading; it
    pairs with available/current_tasks as the ceiling-plus-current regime
    (semantic precedent = concurrency_model per_port:1 below). Retired
    outward keys: gpu_bind / vram_gb / speed_bias / presence
    (+declared_tenant) / latency_ms / lane — none sits in the intake
    decision closure; their lawful habitat is the internal faces
    (/facade/report, the ② status face, native diagnostics). `up` stays
    in the closure (consumer liveness code zero-break + row self-witness;
    under the narrowed row source it is constant true).
    Row-source law换代 (21:14 liveness-filter law): outward row set =
    registered DiT declaration AND alive right now — `up` false from one
    _probe_tcp = the row is never generated (unstarted instance = zero
    outward trace; revival reappears it automatically, zero档案
    zero通报). The 15:19 "listed-always" semantics migrates entirely off
    this face (迁域非留半句·防双口径): the planning/ledger/internal faces
    keep the registration-fact row source untouched (射程三分立 along
    TK-F-20261126-3定形). The waterline filter STAYS retired — the filter
    closed set carries liveness only (21:14: 显存水位等动态内部读数仍禁入
    过滤; what is restored is the liveness line, not the waterline).
    available+current_tasks come from the F1-A /queue cache: fresh
    inside _QUEUE_READ_TTL_S means real values (slots - max(running,
    queued)); missing or stale means both keys absent together, paired
    (R-002-2 mirror), never a null third state, row still reported.
    """
    rows = []
    now = time.time()
    for vport, d in sorted(_DOORS.items()):
        up, _ms = _probe_tcp(d.get("upstream") or "")
        if not up:
            # The one restored liveness line (21:14). The TCP reading
            # gates row generation and itself never surfaces (latency
            # stays off the wire — J-8 甲承接).
            continue
        h = _host_of_port(_port_of(d.get("upstream") or ""))
        row = {"vport": vport, "engine": _decl_face("engine"), "up": True,
               "max_concurrency": 1}   # 21:17 static ceiling, not a reading
        read = _QUEUE_READS.get(vport)
        fresh = bool(read) and (now - read[0]) <= _QUEUE_READ_TTL_S
        if fresh:
            slots = int((h or {}).get("slots", 1))  # contract: default slots=1
            _ts, running, queued = read
            row["available"] = max(0, slots - max(running, queued))
            row["current_tasks"] = {"in_flight": running, "queued": queued}
        rows.append(row)
    return rows


async def h_ports(request):
    """Contract for the NAS: one port, one list of routable DiT doors.

    Both peer regimes (loopback and LAN) answer from one row source:
    registered DiT rows AND alive right now (TK-F-20261126-4 §四 — the
    outward list IS the set of instances a task can be handed to at this
    moment; an unstarted instance leaves zero trace, revival reappears
    it with zero档案 zero通报). The 15:19 "listed-always" reading lives
    on the internal/planning faces only now (迁域收口·A-1); the status
    face (_unified_rows) keeps its open-door row source untouched
    (射程三分立). Row keys carry the intake minimal closure (vport/
    engine/up/available/current_tasks/max_concurrency). Host-port
    topology is not advertised here (J-8 甲); the native diagnostics
    face /facade_status keeps it untouched.
    """
    rows = _door_capability_rows()
    return web.json_response({
        "ok": True,
        "gateway": {"port": _SERVE_PORT, "bind": _SERVE_HOST,
                    "submit": "/prompt", "poll": "/history", "events": "/ws",
                    "version": "rev17g"},
        "dit_ports": rows,
        "routable": bool(rows) and all(r["up"] for r in rows),
        "server_time": int(time.time()),
    })


def _bench_block():
    """Standard measurement reference values, straight from the profile.

    A consumer comparing two gateways needs the same yardstick on both
    sides, so these numbers are published as-is with their method attached
    instead of being recomputed per request.
    """
    gpus = []
    for g in _PROF.get("gpus", []):
        gpus.append({
            "uuid": g.get("uuid"),
            "name": g.get("name"),
            "vram_mib": g.get("vram_mib"),
            "matmul_tflops": g.get("matmul_tflops"),
            "mem_gbps": g.get("mem_gbps"),
            "attn_ms": g.get("attn_ms"),
            "speed_index": g.get("speed_index"),
            "speed_bias": g.get("speed_bias"),
        })
    return {
        "method": "bench_gateway.py - weightless micro-benchmark "
                  "(bf16 matmul / memcpy bandwidth / SDPA at DiT shape)",
        "definition": {
            "matmul_tflops": "bf16 8192x8192 matmul, Tensor Core proxy",
            "mem_gbps": "1 GiB clone, read plus write",
            "attn_ms": "bf16 SDPA, batch2 x 16 heads x seq4096 x dim128",
            "speed_index": "fastest GPU inside this host = 1.0",
            "speed_bias": "pool-wide scale, RTX 4090 reference = 1.0",
        },
        "per_gpu": gpus,
        # k_table/k_table_note retired from the outward benchmarks block
        # (A-3: 11:5x 定性＝合成进度段权重数据面＝对内数据面; NAS 消费值
        # 零). The k-table itself stays untouched on the profile/tier
        # plane (对内零触).
        "profile_built_at": _PROF.get("built_at"),
        "comfyui_version": _PROF.get("comfyui_version"),
        "caveat": "weightless estimate; production kernels "
                  "(ck-attention / streamed weights) differ by 5-15 percent",
        "baseline_rtx_4090": {"matmul_tflops": 166.3, "mem_gbps": 907.1,
                              "attn_ms": 2.57, "speed_bias": 1.0},
        "baseline_note": "yardstick anchor; source of truth = B4090 "
                         "constants in scripts/bench_gateway.py",
    }


async def h_capabilities(request):
    """Symmetric to the LLM reverse proxy model list (F1-B generation).

    One request tells a scheduler everything it needs before dispatching:
    how many DiT-class doors this facade currently exposes, what each
    door declares (lane, alive, presence note, bias trio) and its real
    /queue depth, and the standard benchmark yardstick behind the bias.

    Consumer semantics mirror the LLM reverse-proxy model list: query
    capabilities before dispatching; concurrent slots come from
    capacity.concurrency_model (ADR-2; M-2 note换代 along
    TK-F-20261126-4 A-4: per_port stays constant 1, total_slots = the
    alive open-row count x 1 — a mechanical consequence of the restored
    liveness row source, code zero-change, self-drift registered).
    capacity.instances shares the single row source with /v1/ports
    (zero cross-face contradiction); rows carry the same intake minimal
    closure. The benchmarks block = machine-level slow-changing yardstick
    (two-regime filing: 21:13 誊录段「能力面与入栈面两制分列」); the
    k_table family is internal-only (11:5x 对内数据面定性·A-3 摘除).
    Four old hardcoded keys are retired with this generation (closed set
    of capacity is declared shape).
    """
    rows = _door_capability_rows()
    with QLOCK:
        pending = len(QUEUE)
    running = sum(1 for j in JOBS.values() if j.state == "running")
    concurrency_model = {"model": "lane=D queue", "per_port": 1,
                         # M-2 note换代 (TK-F-20261126-4 A-4): slots = the
                         # alive open-row count — the row source now
                         # filters on liveness (§四), so len(rows) IS the
                         # honest "此刻真道数" with zero code change
                         # (row-source law's mechanical consequence).
                         "total_slots": len(rows)}
    if rows:
        # 缺位不猜: no open door = nothing to declare on this key
        # (absence, never a third state).
        concurrency_model["execution_form"] = "per_door_full_chain"
    return web.json_response({
        "ok": True,
        "object": "gateway.capabilities",
        "gateway": {
            "kind": _decl_face("facade_kind"),
            "version": "rev17g",
            "port": _SERVE_PORT,
            "bind": _SERVE_HOST,
            "endpoints": {
                "submit": "/prompt", "poll": "/history", "events": "/ws",
                "queue": "/queue", "ports": "/v1/ports",
                "capabilities": "/v1/capabilities",
            },
        },
        "capacity": {
            "concurrency_model": concurrency_model,
            "instances": rows,
            "queue": {"running": running, "pending": pending,
                      "self_ledger_scope": _SELF_LEDGER_SCOPE},
            "routable": bool(rows) and all(r["up"] for r in rows),
        },
        "benchmarks": _bench_block(),
        "server_time": int(time.time()),
    })


async def h_ws(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    # §三 d registration gains the client key: clientId from the query
    # (缺位 = None = the pre-F1-D whole-broadcast consumer, 现行为保全).
    WS_CLIENTS[ws] = request.query.get("clientId")
    try:
        await ws.send_json({"type": "status", "data": {
            "status": {"exec_info": {"queue_remaining": len(QUEUE)}}}})
        async for _ in ws:
            pass
    finally:
        WS_CLIENTS.pop(ws, None)
    return ws


async def _make_session(app):
    app["sess"] = aiohttp.ClientSession(
        trust_env=False, timeout=aiohttp.ClientTimeout(total=600))


async def _close_session(app):
    await app["sess"].close()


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
_GUARD_CYCLE_S = 1.0     # patrol period (ticket cap: <=2s)

_RUNNER = None           # AppRunner, set in main (sites live behind it)
_DOORS = {}              # vport -> {"site": TCPSite|None, "bind": str,
                         #          "upstream": str, "open": bool}
_DOOR_DEATH_HOOKS = []
_QUEUE_READ_LEGS = []
_PATROL_CYCLE_LEGS = []
_FREE_OBS_HOOKS = []


# ---------------------------------------------------------------------------
# per-door /queue readings (TK-F-20261125-1 F1-A §三 b, J-3 甲): the status
# face's current_tasks/available come from each OPEN door's real upstream
# GET /queue depth (queue_running/queue_pending list lengths). Refresh lives
# inside the ONE existing patrol loop (no second loop, no new probe —
# _probe_tcp gates every read; probe fail = no HTTP read at all). The cache
# is one dict written from the single event loop (same single-loop ownership
# as _DOORS, zero new locks). Lines die with their door: popped at the
# _door_close / _ensure_doors removal points, so a reopened door can never
# ride an old upstream's numbers.
# GATEWAY_QUEUE_READ_TTL_S (default 3s) = freshness window, resolved inline
# in comfy_gateway.py (M-2 甲案: landing point named = this file, env-first
# -> default form of the GATEWAY_TIER_WINDOW_S precedent family, NOT
# gateway/env.py); the self-test shortens through the same key. GET /queue
# timeout cap 1.5s; any failure = the row is not refreshed and ages out.
# ---------------------------------------------------------------------------
def _queue_read_ttl_s():
    try:
        v = float(os.environ.get("GATEWAY_QUEUE_READ_TTL_S") or 3.0)
    except (TypeError, ValueError):
        return 3.0
    return v if v > 0 else 3.0


_QUEUE_READ_TTL_S = _queue_read_ttl_s()
_QUEUE_READS = {}          # vport -> (ts, running, queued) — one-loop-owned
_QUEUE_READ_TIMEOUT_S = 1.5   # ticket cap: GET /queue timeout <= 1.5s


async def _queue_read_refresh(sess, vport, upstream):
    url = upstream.rstrip("/") + "/queue"
    try:
        async with sess.get(
                url,
                timeout=aiohttp.ClientTimeout(total=_QUEUE_READ_TIMEOUT_S)
        ) as r:
            if r.status != 200:
                return              # no refresh: the row ages out (弃权)
            body = await r.json(content_type=None)
    except Exception:
        return                      # timeout / HTTP-dead: same aging path
    if not isinstance(body, dict):
        return
    running = body.get("queue_running")
    pending = body.get("queue_pending")
    if not isinstance(running, list) or not isinstance(pending, list):
        return                      # shape mismatch: never refresh
    _QUEUE_READS[vport] = (time.time(), len(running), len(pending))


# ---------------------------------------------------------------------------
# TK-RAM-20261203-42 §一-6 巡检比对框架（丙-1 门面半腿·观察相 only）
# 缺口本体＝全量型清退（B2＋勘正 D）需「显存驻留∧内存份仍在」在场性信号
# ＝网关现码无该信号源（nvidia-smi＝GPU 级总值无枚归因＝丙-3 判退）＝
# 借实例侧 pinvalve snapshot 面（GET /te-pinvalve/status＝在册两枚路由之一）。
# 节拍＝_door_patrol 唯一环（1s 既有＝零新线程零新定时器＝丙判退存续半条）；
# 通道＝app["sess"] 既有会话（F1-A 同款＝零新 session 对象）；探活门＝开门
# ∧_probe_tcp 已判活（零新探针）；射程＝hosts 声明 T/AUX 服务的开门上游
# （pinvalve 阀居 opt-in T 实例＝2001 域；DiT 门无阀＝天然不触＝缺位不猜）。
# 观察相零发清退 POST（无端点不清退＝42c 动作腿落地后由主理排窗接闸）；
# 落账行制（设计附·勘正注①写死）＝
#   observed 行 {leg, ts, target, weight, on_gpu, ram_bytes, outcome}
#   absent/err 行 {leg, ts, target, outcome}（读数缺位字段不带＝缺位不猜）
# 防刷屏落行律＝翻转去重沿水位旁报 D-1/M-1 先例＝每 (target,weight) 键首
# 观察＝基线不落行，此后仅状态翻转落恰一行，同态零行（1s 节拍恒落行＝
# 台账洪水＝违禁静默律的本意反面；攒账语义＝在场性变化账＝42c 基线比对式
# Σ{ram_bytes|on_gpu=true} 由最新 observed 行可读）。落行 cadence 属观察相
# 实现细节＝回执登记候 QA 复核对号。B8 钉＝观察腿永不成为第二故障源
# （全异常族归 err 态静默记账，不 print 刷屏不上抛）。
# ---------------------------------------------------------------------------
_EVICT_OBS = {}     # (url, weight|None) -> last signature — patrol task 独占
                    # 单环所有权（_DOORS/_QUEUE_READS 同族＝零新锁）


def _evict_obs_signature(snap):
    """(weight -> signature, models-absent face) off one snapshot read.
    读数面现读＝models 数组逐枚 {class→weight, on_gpu, 内存份读数→ram_bytes}
    （te_pinvalve snapshot 在册字段＝缺位不猜＝无该字段＝None）。
    TK-RAM-20261203-42c §一-1 双族并集随动＝内存份读数对位＝dynamic 族
    `loaded_ram_bytes`（pin backup 在册名·42 面值零位移）优先，非 dynamic
    族 `ram_bytes`（42c 补面＝model_offloaded_memory 侧＝勘正注②(a) 语义
    钉）＝42 附·勘正注①基线式 Σ{ram_bytes|on_gpu=true} 全量化读数面。"""
    out = {}
    models = (snap or {}).get("models")
    if not isinstance(models, list):
        return out, False
    for m in models:
        if not isinstance(m, dict):
            continue
        w = m.get("class")
        if not isinstance(w, str) or not w:
            w = "?"                       # 权重名缺位＝该枚仍记形制＝键不猜名
        on_gpu = m.get("on_gpu")
        rb = m.get("loaded_ram_bytes")
        if not (isinstance(rb, int) and not isinstance(rb, bool)):
            rb = m.get("ram_bytes")       # 非 dynamic 族补面（42c）
        out[w] = (on_gpu if isinstance(on_gpu, bool) else None,
                  rb if isinstance(rb, int) and not isinstance(rb, bool)
                  else None)
    return out, bool(models)


def _evict_targets(sigs):
    """TK-RAM-20261203-42c 接闸判据（设计 §一-3·票 §三-4）＝snapshot 双族
    读数面上 `on_gpu is True ∧ ram_bytes > 0` 的枚＝全量上卡型（驻留期内存
    份在场）＝无条件腿对象。读数缺位（None）＝判据不成立（缺位不猜）；
    on_gpu=false／ram_bytes=0／classic 部分装载桩（on_gpu=false＝整份入驻
    语义钉＝勘正注②(b)）＝免疫＝零 POST 零行。返回 sorted url-无关枚名集
    （本函数纯逻辑＝夹具直判面）。"""
    return sorted(w for w, (og, rb) in sigs.items()
                  if og is True and isinstance(rb, int)
                  and not isinstance(rb, bool) and rb > 0)


async def _evict_action(sess, url):
    """TK-RAM-20261203-42c 动作半腿（接闸＝无条件清退 POST 一发/实例/窗）.

    挂点＝_door_patrol 唯一 1s 环（零新环零新线程＝丙判退存续半条）；判据
    输入＝观察相同一 GET 的 snapshot 读数面（零第二探针＝票 §〇-③）；每
    判据成立窗对每实例恰一发 evict POST（防抖＝构造性自熄＝清后非 dynamic
    ram_bytes/dynamic loaded_ram_bytes 归零→下窗判据不成立；409＝下窗再比
    ＝无冷却窗沿 gap_shrink 节律先例）。端点＝实例侧在册新增
    `/te-pinvalve/evict-loaded`（体＝free_pins(SHRINK_ALL, loaded=True)＝
    最窄全池扫语义钉居实例侧）。

    落账＝`{leg:"evict_full", ts, target, outcome, [三摘要]}`——outcome 动作
    相闭集 {ok,busy,absent,err}（票 §〇-③＝evict_full 行族观察相 observed
    之外四值；**无条件腿无 skipped_waterline 型**＝与条件刀五值集机械可分
    防混账）；ok 摘要三键必带析自回包（free_pins_reported_freed/
    total_pinned_before/total_pinned_after＝shrink 同族白名单沿 gap_shrink
    先例）≠ok 缺位不带。B8 静默族沿册＝不二次抛不重试不上抛任务错非不落账；
    ts 自携沿册。"""
    now = int(time.time())
    outcome, summary = "err", {}
    try:
        async with sess.post(
                url.rstrip("/") + "/te-pinvalve/evict-loaded",
                json={}, timeout=aiohttp.ClientTimeout(total=5.0)
        ) as r:
            if r.status == 200:
                outcome = "ok"
                try:
                    body = await r.json(content_type=None)
                except Exception:
                    body = None
                if isinstance(body, dict):
                    for k in ("free_pins_reported_freed",
                              "total_pinned_before", "total_pinned_after"):
                        if k in body:
                            summary[k] = body[k]  # 析自回包（缺位不猜）
            elif r.status == 409:
                outcome = "busy"          # busy 闸在跑拒＝下窗再比
            elif r.status == 404:
                outcome = "absent"        # 端点缺位＝无阀/旧码实例
            # 其余 HTTP 码＝err（缺位不猜＝不猜端点语义）
    except Exception:
        pass                              # 不可达族＝err（静默·B8）
    rec = {"leg": "evict_full", "ts": now, "target": url,
           "outcome": outcome}
    rec.update(summary)                   # ok 必带／≠ok 缺位不带
    _admission_ledger_write(rec)


async def _evict_observe(sess):
    """One observation pass per patrol cycle. 42 观察相行制零位移（42 册
    W5obs 累计落行断言重放在册）；TK-RAM-20261203-42c 接闸随动＝同读数面
    抽判据枚集（零第二 GET）→返回值＝[(url, [判据枚名...]), ...] 供
    _door_patrol 喂 _evict_action（本体仍零发清退 POST＝42 册观察体零
    清退字面静态钉存续）。"""
    doors_open = set()
    for d in _DOORS.values():
        if d.get("open") and d.get("upstream"):
            doors_open.add(d["upstream"])
    now = int(time.time())
    fired = []
    for h in _HOSTS:
        url = h.get("url", "")
        if not url or url not in doors_open:
            continue
        svc = h.get("services") or []
        if "T" not in svc and "AUX" not in svc:
            continue                      # 无阀声明域＝零 GET（缺位不猜）
        outcome, sigs, present = "err", {}, False
        try:
            async with sess.get(
                    url.rstrip("/") + "/te-pinvalve/status",
                    timeout=aiohttp.ClientTimeout(total=1.5)
            ) as r:
                if r.status == 200:
                    snap = await r.json(content_type=None)
                    sigs, present = _evict_obs_signature(snap)
                    outcome = "observed" if present else "absent"
                elif r.status == 404:
                    outcome = "absent"    # 端点缺位＝无阀实例（classic 枚
                                          # snapshot 覆盖面缺口＝如实非红）
        except Exception:
            outcome = "err"               # 不可达族＝err 态（静默＝B8）
        # 42c 接闸＝同读数面抽判据（与落行律解耦＝busy 窗条件存续＝下窗
        # 再比语义）＝observed∧判据成立→本窗对该实例一发 evict POST
        if outcome == "observed":
            tg = _evict_targets(sigs)
            if tg:
                fired.append((url, tg))
        # 落行律＝翻转去重（D-1/M-1 水位旁报先例）：每 url 首观察＝基线
        # 零行（含当轮已在场各枚＝静默建档）；此后＝变化账——在场性翻转
        # （url 键）与逐枚在场性/读数翻转（weight 键）各落恰一行，同态
        # 零行（1s 环恒落行＝台账洪水违禁静默律本意＝回执登记级实现细节）。
        pkey = (url, None)
        psig = "st:" + outcome
        prev_p = _EVICT_OBS.get(pkey)
        if prev_p is None:
            _EVICT_OBS[pkey] = psig
            for w, sig in sigs.items():   # 首观察＝逐枚静默建档
                _EVICT_OBS[(url, w)] = ("obs", sig)
            continue
        if prev_p != psig:
            _EVICT_OBS[pkey] = psig
            _admission_ledger_write({"leg": "evict_full", "ts": now,
                                     "target": url, "outcome": outcome})
            # url 级翻回 observed＝新在场快照＝枚级记忆清空重建（在场枚经
            # 下方枚级循环按「入册翻转」逐枚落行＝变化账不断链）
            if outcome == "observed":
                for k in [k for k in list(_EVICT_OBS)
                          if k[0] == url and k[1] is not None]:
                    _EVICT_OBS.pop(k, None)
        if outcome != "observed":
            # 出册记忆保留（url 级 absent/err 已记账＝枚级不猜在场性）
            continue
        live = set(sigs)
        # 逐枚翻转（新入册/读数变/出册）恰一行
        for w in sorted(live):
            key = (url, w)
            sig = ("obs", sigs[w])
            prev = _EVICT_OBS.get(key)
            if prev is None:              # url 基线后新入册＝入册翻转一行
                _EVICT_OBS[key] = sig
                _admission_ledger_write({"leg": "evict_full", "ts": now,
                                         "target": url, "weight": w,
                                         "outcome": "observed"})
                continue
            if prev != sig:
                _EVICT_OBS[key] = sig
                og, rb = sigs[w]
                row = {"leg": "evict_full", "ts": now, "target": url,
                       "weight": w, "outcome": "observed"}
                if og is not None:
                    row["on_gpu"] = og
                if rb is not None:
                    row["ram_bytes"] = rb
                _admission_ledger_write(row)
        for key in [k for k in list(_EVICT_OBS)
                    if k[0] == url and k[1] is not None and k[1] not in live]:
            _EVICT_OBS.pop(key, None)     # 出册＝翻转一行（读数缺位不带）
            _admission_ledger_write({"leg": "evict_full", "ts": now,
                                     "target": url,
                                     "weight": key[1],
                                     "outcome": "observed"})
    return fired


# ---------------------------------------------------------------------------
# C2 消费侧挂腿注册段（TK-UNIGW-20261214-P6-DOORSPLIT B2＝观察腿留消费侧
# 按需重挂＝机制段直呼面解绑后，本段三 wrapper＋注册四行在 import 期即在挂；
# 原巡检环挂腿调用行逐字随迁＝weight 两册全档面字面锚零漂）。
# ---------------------------------------------------------------------------
async def _c2_evict_cycle(app):
    # TK-RAM-20261203-42 §一-6 巡检比对框架（丙-1 门面半腿）＝挂
    # 既有环零新节拍（GET 面居门开∧探活已判上游＝零新探针）；
    # TK-RAM-20261203-42c 接闸半腿＝观察相同一 GET 的读数面抽判据
    # 枚集→同环喂 _evict_action（零第二探针零新环零新线程＝丙判退
    # 存续半条两票同册）
    for _eurl, _ew in await _evict_observe(app["sess"]):
        await _evict_action(app["sess"], _eurl)


async def _c2_queue_read_leg(sess, vport, upstream):
    await _queue_read_refresh(sess, vport, upstream)


def _c2_door_death(vport): _QUEUE_READS.pop(vport, None)


_DOOR_DEATH_HOOKS.append(_c2_door_death)
_QUEUE_READ_LEGS.append(_c2_queue_read_leg)
_PATROL_CYCLE_LEGS.append(_c2_evict_cycle)
_FREE_OBS_HOOKS.append(_hot_clear_by_url)


def _doors_of(prof):
    """Normalize the optional doors section; malformed lines are skipped."""
    out = {}
    for d in prof.get("doors") or []:
        if not isinstance(d, dict):
            continue
        try:
            vport = int(d["vport"])
        except (KeyError, TypeError, ValueError):
            continue
        out[vport] = {"bind": str(d.get("bind") or "127.0.0.1"),
                      "upstream": str(d.get("upstream") or "")}
    return out


async def _door_close(vport, why):
    # Called from the patrol task only (runs on LOOP): stop() closes the
    # listening socket -> new connections refused; existing keep-alive
    # connections end naturally. The gate IS the listening socket.
    d = _DOORS.get(vport)
    if d is None or not d["open"]:
        return
    try:
        await d["site"].stop()
    except Exception as exc:
        print("[facade] door %d close failed: %s" % (vport, exc), flush=True)
        return
    d["site"] = None
    d["open"] = False
    for _hk in _DOOR_DEATH_HOOKS: _hk(vport)
    print("[facade] door %d closed (%s upstream %s)"
          % (vport, why, d["upstream"]), flush=True)


async def _door_open(vport):
    d = _DOORS.get(vport)
    if d is None or d["open"]:
        return
    try:
        site = TCPSite(_RUNNER, d["bind"], vport)
        await site.start()
    except Exception as exc:
        # port squat / transient bind clash: stay closed, patrol retries
        print("[facade] door %d open failed: %s" % (vport, exc), flush=True)
        return
    d["site"] = site
    d["open"] = True
    print("[facade] door %d open (bind %s upstream %s)"
          % (vport, d["bind"], d["upstream"]), flush=True)


async def _ensure_doors(want=None):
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
    if want is None:
        want = _doors_of(_PROF)
    for vport in sorted(set(_DOORS) - set(want)):
        await _door_close(vport, "profile removed it")
        _DOORS.pop(vport, None)
        for _hk in _DOOR_DEATH_HOOKS: _hk(vport)
    for vport in sorted(set(want) & set(_DOORS)):
        if (want[vport]["bind"] != _DOORS[vport]["bind"]
                or want[vport]["upstream"] != _DOORS[vport]["upstream"]):
            await _door_close(vport, "profile line changed")
            _DOORS.pop(vport)
            for _hk in _DOOR_DEATH_HOOKS: _hk(vport)
    for vport in sorted(set(want) - set(_DOORS)):
        _DOORS[vport] = dict(want[vport], site=None, open=False)


async def _door_patrol(app):
    """One task, one mechanism (hard clause ②): health gate + door set churn
    in a single loop. _profile_refresh() runs here too, so "profile edited
    -> doors change" never needs a facade restart (hard term ③). F1-A:
    the per-door /queue refresh rides the same loop through the existing
    app["sess"] channel (_make_session) — zero new session objects.
    F1-C (TK-F-20261125-3 §三 b): the wanted door set is computed off the
    event loop (its waterline half runs the GPU read in a worker thread —
    the loop is never blocked, 4-B f ⑤ shape) and then travels the SAME
    diff plus health gate below: still one patrol, still one mechanism."""
    while True:
        try:
            _profile_refresh()
            want = await asyncio.to_thread(_want_door_lines)
            await _ensure_doors(want)
            for vport, d in list(_DOORS.items()):
                up, _ms = _probe_tcp(d["upstream"])
                if up:
                    if not d["open"]:
                        await _door_open(vport)
                    if d["open"] and d.get("upstream"):
                        # F1-A §三 b: queue-depth read inside the SAME
                        # patrol (probe-gated; open door only) — the one
                        # mechanism, no second loop, no new probe.
                        for _leg in _QUEUE_READ_LEGS:
                            await _leg(app["sess"], vport, d["upstream"])
                elif d["open"]:
                    await _door_close(vport, "upstream down")
            for _leg in _PATROL_CYCLE_LEGS:
                await _leg(app)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            print("[facade] door patrol error: %s" % exc, flush=True)
        await asyncio.sleep(_GUARD_CYCLE_S)


# ---------------------------------------------------------------------------
# tier table face (blade 4-C, TK-A-20261124-6 S1 a/b): the machine role tier
# table (facade-contract §5.3 — the layer that was not built until now) is
# read from env.TIERS_PATH (GATEWAY_TIERS override, same env family as
# GATEWAY_PROFILE). Guard shape is the 4-A _profile_refresh precedent copied
# semantically — one os.stat per call on the hit path, parse only when
# (mtime_ns, size) changed, a rejected read keeps the previous face with one
# print-once attribution line. No second guard mechanism.
# Closed set of tier-face refusals (§三 a + §五 前置申明①):
#   path has no file            -> tier_table_absent   (4-B semantics kept)
#   path present, read/parse or shape fails -> tier_table_unreadable
#   role not in profiles        -> tier_unknown
# Shape key closure (§三 b, contract §5.3 L211-229 as the shape source):
#   top: machine_id / listen_port /
#        profiles{<role>: {command, cwd,
#                          instances[{vport, comfy_port, gpu, engine}],
#                          last_good}}
#   （原「档位表 env 名」形制键随 TK-KEYWL-20261213-1 Y6 裁删除＝admin 族
#   退役＝形制键闭集注释改白；tracked yaml 真源同步删除＝主理裁②(i)）
# Registered readings: listen_port = the MAIN door port, not a new listener
# (16:50 ruling "no 29002" overrides the contract yaml example); the
# machine_id key here is self-declaration only — payload machine_id source
# stays _machine_id(). A half-tier face is banned: refusals start/stop
# nothing and touch nothing.
# ---------------------------------------------------------------------------
_TIER_CACHE = None        # (path, (mtime_ns, size)|None, table|None, why|None)
_TIER_REJECT_STAMP = None


class TierError(Exception):
    """Tier-face refusal carrying the closed-set code."""

    def __init__(self, code, message):
        Exception.__init__(self, message)
        self.code = code
        self.message = message


def _tier_shape_ok(tbl):
    """Shape check against the key closure; returns None or an attribution."""
    if not isinstance(tbl, dict):
        return "top level is not a mapping"
    profs = tbl.get("profiles")
    if not isinstance(profs, dict) or not profs:
        return "profiles section missing or not a mapping"
    for role, p in profs.items():
        if not isinstance(p, dict):
            return "profile %s is not a mapping" % role
        insts = p.get("instances")
        if not isinstance(insts, list) or not insts:
            return "profile %s instances missing or empty" % role
        for it in insts:
            if not isinstance(it, dict):
                return "profile %s has a non-mapping instance line" % role
            if "comfy_port" not in it:
                return "profile %s instance lacks comfy_port" % role
    return None


def _tier_load():
    """Guarded tier-table read (4-A guard shape, hit path = one os.stat)."""
    global _TIER_CACHE, _TIER_REJECT_STAMP
    path = env.TIERS_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _TIER_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache                    # hit: zero open, zero parse
    tbl, why = None, None
    if guard is None:
        why = "absent"
    else:
        try:
            import yaml
            with open(path, encoding="utf-8") as f:
                tbl = yaml.safe_load(f)
        except Exception as exc:
            tbl, why = None, "read/parse failed: %s" % str(exc)[:200]
        if tbl is not None:
            bad = _tier_shape_ok(tbl)
            if bad:
                tbl, why = None, "shape rejected: %s" % bad
    if why is not None and why != "absent":
        stamp = (path, guard, why)
        if _TIER_REJECT_STAMP != stamp:
            print("[facade] tier table rejected %s: %s" % (path, why),
                  flush=True)
            _TIER_REJECT_STAMP = stamp
    elif why is None:
        _TIER_REJECT_STAMP = None
    _TIER_CACHE = (path, guard, tbl, why)
    return _TIER_CACHE


def _tier_lookup(role):
    """(table, profile) for one role, or TierError with the closed code."""
    cache = _tier_load()
    if cache[3] == "absent":
        raise TierError("tier_table_absent",
                        "no tier table at the configured path")
    if cache[2] is None:
        raise TierError("tier_table_unreadable",
                        "tier table unreadable: " + (cache[3] or "")[:200])
    prof = (cache[2].get("profiles") or {}).get(role)
    if prof is None:
        raise TierError("tier_unknown",
                        "role %s is not a profile of the tier table" % role)
    return cache[2], prof


def _tier_last_good(tbl):
    """last_good key direct read (contract L230 landing: table key + the
    rollback ledger face; §五 前置申明③)."""
    for role, p in (tbl.get("profiles") or {}).items():
        if isinstance(p, dict) and p.get("last_good") is True:
            return role
    return None



# ---------------------------------------------------------------------------
# admission self-check (blade 4-C S1 e, contract §5.4 A6 verbatim scope):
# a deployment-feasibility check BEFORE the tier chain starts anything —
# not task admission (authority closure untouched). Collection reuses the
# profile.surge_ok query shape (nvidia-smi --query-gpu, existing primitive
# family, not a new invention): uuid + memory.free per line.
# Rule: free − resident-tenant deduction < D floor (manifest read,
# TK-RAM-20261201-32 收编) -> that host
# line in the tier generates NO virtual door (its vport set = empty, A6)
# plus one ledger line. The resident deduction is recorded as 0 with an
# attribution note for every profile-registered entries[].resident_tenant —
# the observation authority for resident vram is unresolved (registered in
# §五 前置申明④, never a guessed value). No third state anywhere.
# ---------------------------------------------------------------------------
def _d_floor_mib():
    """D floor single read point (TK-RAM-20261201-32): value lives only in
    gateway_safety_lines.yaml vram_lines.d_floor_mib — no recompute and no
    second source (the want-face law made literal; 值不落码、只落单)."""
    return safety_lines.d_floor_mib()


def _gpu_free_mib_by_uuid():
    import subprocess
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=uuid,memory.free",
             "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=15).stdout
    except Exception as exc:
        print("[facade] admission: gpu free read failed: %s" % exc, flush=True)
        return {}
    free = {}
    for line in out.strip().splitlines():
        parts = [x.strip() for x in line.split(",")]
        if len(parts) >= 2:
            try:
                free[parts[0]] = int(parts[1])
            except ValueError:
                continue
    return free


def _resident_note(gpu_uuid):
    """Profile-registered resident tenants for one card (0 deduction + note)."""
    for e in (_PROF.get("measured_lane_bias") or {}).get("entries", []):
        if (isinstance(e, dict) and e.get("gpu_uuid") == gpu_uuid
                and e.get("resident_tenant")):
            return ("resident tenant on record: %s (deduction recorded as 0 "
                    "- observation authority unresolved)"
                    % e["resident_tenant"])
    return ""


def _admission_reject(role, gpu_uuid, free_mib, note, why):
    """A6 ledger line: one row, no third state, unlock_ref = waterline."""
    rec = {"ts": int(time.time()), "role": role, "gpu_uuid": gpu_uuid,
           "free_mib": free_mib, "d_floor_mib": _d_floor_mib(),
           "resident_note": note, "verdict": "rejected",
           "unlock_ref": "waterline"}
    if why:
        rec["reason"] = why
    _admission_ledger_write(rec)
    return rec


def _admission_ledger_write(rec):
    """One ledger file (facade_admission.jsonl) — never a second: the vram
    waterline face and the RAM admission leg (TK-RAM-20261201-32 ⑤落账)
    share this writer and the same _TIER_EVENTS lock."""
    try:
        with _TIER_EVENTS:
            with open(os.path.join(env.work_dir(),
                                   "facade_admission.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[facade] admission ledger write failed: %s" % exc, flush=True)
    return rec


def _ram_admission_or_reject(seg, host_url):
    """TK-RAM-20261209-45 起跑垫腿（PAD 薄判定）：ONE function, called at
    both DiT-lane submit points (_run_h3_three_leg D leg + run_generic_ab
    A leg) immediately before _submit(dit_url, ...)——函数名与两调用点字节位
    零位移（零位移族在册）。Mechanical order zero discretion:
    ①avail (GlobalMemoryStatusEx) ②判定＝avail ≥ PAD 即放行；avail < PAD
    或读数 None → rejected（发即必败态诚实拒）——PAD＝safety_lines 单现读
    ram_floor.safe_mb.value 换算（面值单源律禁抄码）。ctx 选线/safe-hard
    分档/footprint 减项/P2 查表四腿随 ram_admission_lines 段整段退册同死。
    ③one ledger row {avail_gb, pad_gb, verdict, leg, seg} on the same file
    （ctx/band/admission_line/footprint_gb 四键退场＝新行不再产出；历史行
    零回改零迁移）。Reject raises the honest task-level failure (GR-1 拒发
    语义: 读数/阈值全落账, unlock_ref="ram_pad"). GR-2 double-entry: the
    vram waterline leg stays byte-level untouched; the two legs never
    substitute for each other.

    TK-RAM-20261202-38 梯级①（闸拒即让路·拒不变让路给后续）: the reject
    branch runs _yield_reclaim BEFORE the raise — the verdict and the raise
    are byte-level unchanged (被拒任务仍诚实失败, GR-1 零稀释; 让路对象＝
    后续提交的 avail 带). host_url = the submit-point segment host passed
    by the two call sites (勘正注④定形「调用点传参」＝提交点段宿主直取
    ＝驻留基数所在, 对档案换代天然免疫). TK-RAM-45 勘正注①甲枝＝让路腿
    ctx 入参源随拒行 ctx 键退场须随动＝固定让路语境面值 `or "pad"`
    （调用位点零位移、让路腿语义零变＝只换语境面值；_YIELD_STAMPS 冷却戳
    键随固定面值归单键＝跨段共一冷却窗保守向；_yield_reclaim 函数体/yield
    行制/失败回收路由表零触）。Admitted face never reaches this branch
    (成功语境零触沿 B9)."""
    landed = []

    def _capture(rec):
        _admission_ledger_write(rec)
        landed.append(rec)

    if not safety_lines.ram_admission_gate(_PROF, seg, _capture):
        # 拒行文案 unlock_ref 面值＝台账真值直取（新账唯一面值 ram_pad＝
        # 历史 ram_line/weight_line 居历史账不回改）
        _ur = landed[0].get("unlock_ref") if landed else "ram_pad"
        _yield_reclaim(seg, host_url,
                       (landed[0].get("ctx") if landed else None) or "pad")
        raise RuntimeError(
            "RAM admission rejected before %s submit (ledger: "
            "facade_admission.jsonl, unlock_ref=%s)" % (seg, _ur))


# ---------------------------------------------------------------------------
# TK-RAM-20261202-38 梯级①：A 语境即时让路面（闸拒即驱逐热态驻留）
# 唯一触发＝闸拒发生（admitted 零触／取消腿零触／乙域失败回收流零改零并线
# ——两腿分立防混＝RAM-33 定形「Empty legs = zero action」一字不动）。
# 语义三钉：拒语义不变／成功语境零触不变／取消腿零触。冷却窗 env＝
# GATEWAY_YIELD_COOLDOWN_S（缺省 120s，解析沿 GATEWAY_AUX_WAIT_TIMEOUT_S
# 同族现读形制）；stamp 跳发不落 yield 行（一让一行·禁静默沿册）。
# ---------------------------------------------------------------------------


def _yield_cooldown_s():
    """Cooldown window seconds, resolved at call time (same-shape face as
    _aux_wait_timeout_s above; call-time read keeps the fixture env-short-
    window face deterministic without any clock injection into the prod
    leg — 勘正注⑤定形)."""
    try:
        v = float(os.environ.get("GATEWAY_YIELD_COOLDOWN_S") or 120.0)
    except (TypeError, ValueError):
        return 120.0
    return v if v > 0 else 120.0


_YIELD_STAMPS = {}  # ctx -> last dispatch time (跨语境独立＝互不转嫁律
                    # contract §2.4: B 语境让路不救 A 语境). Lane threads
                    # are the only writers; single-key dict ops are GIL-
                    # atomic (lock-free precedent of _PROF_CACHE — adding
                    # a second lock would be the bug); stamp lands BEFORE
                    # the POST so a concurrent same-ctx reject skips; the
                    # worst interleaving = two /free to two different lane
                    # hosts in one window = 各自驻留宿主幂等空操作无害
                    # (设计 §三 实例侧行在册).


def _yield_reclaim(seg, host_url, ctx):
    """Gate-reject yield leg (TK-RAM-20261202-38): one /free to the
    submit-point segment host, routed off the existing 乙域 vocabulary —
    _LEG_RECOVERY judges the action type only (D/A/full -> free); any
    other face value (table-out seg, or the T->shrink type which stays
    out of this leg — TE 峰属候选②判退随注) = zero action + 落账 line,
    缺位不猜沿册. 恰一发 per cooldown window per ctx; the POST reuses
    _free byte-for-byte (吞异常体＝让路腿永不成为第二失败源沿乙域钉).
    Ledger: one named row {leg:"yield", ts, ctx, seg, action, target,
    cooldown_s} on facade_admission.jsonl (ts 自携沿 :546/:2576 先例＝
    勘正注④c; 与拒行同文件可反查因果); a stamp-skipped window lands
    no row."""
    if ctx is None or not host_url:
        print("[facade] gate-reject yield seg %s: ctx/host 缺位＝零动作"
              "(缺位不猜)" % seg, flush=True)
        return
    act = _LEG_RECOVERY.get(seg)
    if act != "free":
        print("[facade] gate-reject yield seg %s action %r: zero-action "
              "(缺位不猜／非 free 型不入让路面)" % (seg, act), flush=True)
        return
    now = time.time()
    cd = _yield_cooldown_s()
    prev = _YIELD_STAMPS.get(ctx)
    if prev is not None and (now - prev) < cd:
        return                      # 冷却窗内跳发＝stamp 跳发不落行
    _YIELD_STAMPS[ctx] = now
    _admission_ledger_write({"leg": "yield", "ts": int(now), "ctx": ctx,
                             "seg": seg, "action": "free",
                             "target": host_url, "cooldown_s": cd})
    _free(host_url)


def _tier_door_lines(role, profile, ledger=True, decisions=None):
    """Virtual door lines for one tier profile after the admission check.

    A host line failing admission generates no door (empty vport set for
    that end — A6) and writes exactly one ledger line. vport null/absent in
    the table = declared no-door (local-split shape: doors empty = offline
    for the NAS face), which is a declaration, not a rejection = no ledger
    line. Bind comes from the tier/profile data plane only — never a NIC
    literal in code (§三 j).

    F1-C (TK-F-20261125-3 §三 a 边界约束② + rev2 D-1): optional
    ledger=False skips the ledger landing (the want face lands its own
    flip-only lines); optional decisions collects the per-line judgement
    tuples (vport, gpu, rejected, free_mib, note, why) for that caller.
    With both defaults this is the 4-C switch-chain face.

    TK-F-20261126-3 S1 d（15:19 放行面语义律）：水位半不再摘行——free
    读数/下限判定腿保留但只落台账旁报（翻转律九键零扰动），不再 continue
    摘行；null-vport 零门声明律（08:0x）不受影响＝声明面语义本体。
    """
    lines = []
    gpu_wanted = [it.get("gpu") for it in (profile.get("instances") or [])
                  if it.get("vport") is not None and it.get("gpu")]
    free = _gpu_free_mib_by_uuid() if gpu_wanted else {}
    for it in profile.get("instances") or []:
        vport = it.get("vport")
        if vport is None:
            continue
        try:
            vport = int(vport)
        except (TypeError, ValueError):
            continue
        comfy = it.get("comfy_port")
        if comfy is None:
            continue
        gpu = it.get("gpu")
        if gpu:
            # TK-F-20261126-3 S1 d: the waterline half only reports to the
            # ledger side-channel now; the door line itself is declared and
            # stays listed regardless of the free reading.
            fmib = free.get(gpu)
            note = _resident_note(gpu)
            if fmib is None:
                if ledger:
                    _admission_reject(role, gpu, None, note,
                                      "free reading missing for this uuid")
                if decisions is not None:
                    decisions.append((vport, gpu, True, None, note,
                                      "free reading missing for this uuid"))
            elif fmib - 0 < _d_floor_mib():
                if ledger:
                    _admission_reject(role, gpu, fmib, note, None)
                if decisions is not None:
                    decisions.append((vport, gpu, True, fmib, note, None))
            elif decisions is not None:
                decisions.append((vport, gpu, False, fmib, note, None))
        lines.append({"vport": vport, "bind": "127.0.0.1",
                      "upstream": "http://127.0.0.1:%s" % comfy})
    return lines


# ---------------------------------------------------------------------------
# want door set (F1-C proper, TK-F-20261125-3 §三 a) — 门集驱动源换代.
# Rulings: D-20261125 08:0x (zero-door auxiliary declaration), 08:1x-b
# (planning authority vs implementation authority — the gateway admits only
# from its own standardized configuration: tier table + compiled profile
# face; the single channel to change planning = a human editing the tier
# table, no runtime self-evolution), 08:1x-c (the gateway owns exactly three
# jobs — probe liveness, filter the registered live DiT ports, expose them
# as doors; the puller closed set = {humans, the watchdog and other
# external services} — the gateway left the puller list (08:1x-c), so
# this face has NO pull branch), 11:4x-b (outward ports = the
# DiT port closed set; the three conditions serve "does this DiT port
# exist", never a new outward face). ARCH §4.2 capacity-consistency law +
# §6-b automation half + §9.3/§9.5 target-state notes; mother ticket
# 验收 1 projection: a candidate row appears when an instance lights up,
# dies when judged dead, rehangs when it revives.
#
# The want set = declaration half (the current role tier's instances, i.e.
# the explicit planning declaration, only ever changed by a human edit)
# filtered by the admission waterline half (the existing _tier_door_lines
# internals — _gpu_free_mib_by_uuid / _resident_note / _admission_reject /
# _d_floor_mib(), no recompute and no second source). The TCP-alive half is
# NOT folded in here: it stays exactly where 4-A put it, the patrol's
# _probe_tcp health gate (a door opens only for a live upstream, a door
# closes when the upstream drops). Everything opens/closes through
# _ensure_doors/_door_open/_door_close — zero new invention.
#
# Boundary law ① (declaration-namespace governance): the tier face governs
# door lines ONLY inside the namespace its instances rows declare (the
# {vport, comfy_port} value set). A profile doors line whose vport is
# outside that namespace is undeclared planning-wise, so it keeps the
# compiled profile face — no invented door for an undeclared instance and
# no silent removal of one either (缺位不猜 law family, A6 shape; the strict
# reading is J-14 候追裁). Inside the namespace the tier face holds sole
# governance: an explicit non-null vport passing admission enters want; a
# null-vport line or an admission refusal does not — its live door is
# removed by the same patrol diff (the 08:0x zero-door consequence).
#
# Fallback face (half-tier ban read positively, 4-B): if the tier face is
# unusable — the three closed refusal codes or the role being absent — want
# falls back to the compiled profile doors face plus a print-once
# attribution line keyed like the _TIER_REJECT_STAMP precedent
# (path, guard, why); role absence carries "role absent" in why.
#
# Throttle (waterline re-probe <=60s hard line): the result is cached under
# (tier path, tier guard, profile guard, role) with age <=
# GATEWAY_WANT_TTL_S (default 60, resolved inline in this file = the
# GATEWAY_QUEUE_READ_TTL_S / F1-A rev2 M-2 甲案 precedent: the landing
# point is named here, the write set does not widen; the self-test shortens
# through the same key). A cache hit costs zero GPU read and zero
# open/parse — the _tier_load hit-path semantics. A human edit of the tier
# table or the profile flips a guard and forces an immediate recompute, so
# the planning channel stays both the only one and the instant one.
#
# Ledger de-dup (边界约束② + rev2 D-1定形): the want path calls
# _tier_door_lines with ledger=False and lands a line ONLY when a
# (role, gpu_uuid) judgement flips relative to the baseline kept in the
# want cache. The FIRST judgement of a pair (no baseline) records the
# baseline and lands nothing; landing happens only with a flip relative to
# that baseline. One ledger file (facade_admission.jsonl) — never a second.
#
# Zero self-evolution hard clause: this face reads the tier table and the
# profile only — no write, no swap, no write-back of either face (the one
# profile-writing path remains the controlled switch chain), and it starts,
# stops or retries nothing.
# ---------------------------------------------------------------------------
def _want_ttl_s():
    try:
        v = float(os.environ.get("GATEWAY_WANT_TTL_S") or 60.0)
    except (TypeError, ValueError):
        return 60.0
    return v if v > 0 else 60.0


_WANT_TTL_S = _want_ttl_s()
_WANT_CACHE = None        # (tier path, tier guard, profile guard, role,
                          #  computed_at, lines, admission baseline) — one
                          #  tuple rebound atomically (GIL, lock-free like
                          #  the _PROF_CACHE / _TIER_CACHE precedents).
                          #  baseline: (role, row vport) -> rejected flag
_WANT_REJECT_STAMP = None  # (path, guard, why) of the last fallback print


def _want_admission_ledger(role, decisions, baseline):
    """Flip-only admission landing for the want path (边界约束② + D-1).

    decisions = this pass's per-line judgement tuples; baseline = the
    previous judgement map kept in the want cache, keyed (role, row
    vport) — "该行 (role, gpu_uuid) 判定结果相对上次缓存翻转" read with the
    instance LINE as the subject and (role, gpu_uuid) as the landed
    payload (the read that satisfies §三 a 边界约束② wording, the rev2
    D-1 first-judgement-baseline rule, the §四 V-c exactly-one-line
    expectation and the tier selftest V10b zero-extra-line premise at the
    same time; declared for the receipt). The FIRST judgement of a line
    records the baseline with zero line; a line lands only on a flip
    relative to that baseline, and only into the one existing ledger
    through _admission_reject (a pass flip has no reject line type, A6).
    Returns the new baseline."""
    base = dict(baseline)
    for vport, gpu, rejected, fmib, note, why in decisions:
        key = (role, vport)
        if key not in base:
            base[key] = rejected    # first judgement: baseline only
            continue
        if base[key] != rejected:
            base[key] = rejected
            if rejected:            # a pass has no ledger line type (A6)
                _admission_reject(role, gpu, fmib, note, why)
    return base


def _want_door_lines():
    """The patrol's wanted door set: declaration half only (TK-F-20261126-3
    S1 d: the waterline half retired from filtering — it only reports to
    the admission ledger side-channel now; alive half = the patrol health
    gate). Returns the _doors_of shape
    {vport: {"bind", "upstream"}}; bind carries over from the profile doors
    section for the same vport (缺位 = the loopback default of _doors_of),
    so NIC addresses live only on the data plane — never a code literal."""
    global _WANT_CACHE, _WANT_REJECT_STAMP
    tier = _tier_load()           # hit path = one os.stat (guard precedent)
    prof_guard = _PROF_CACHE[1] if _PROF_CACHE else None
    role = _report_role()
    now = time.time()
    c = _WANT_CACHE
    if (c is not None and c[0] == tier[0] and c[1] == tier[1]
            and c[2] == prof_guard and c[3] == role
            and now - c[4] <= _WANT_TTL_S):
        return c[5]               # hit: zero GPU read, zero recompute
    why = None
    prof = None
    if tier[3] is not None and tier[3] != "absent":
        why = tier[3]
    elif role is None:
        why = "role absent"
    else:
        try:
            _tbl, prof = _tier_lookup(role)
        except TierError as exc:
            why = exc.message
    if why is not None:
        # fallback: the compiled profile face (08:1x-b truth-source pair:
        # when the tier half is uncomputable the compiled half still is).
        # Attribution discipline: a tier-LOAD refusal already carries its
        # own print-once line from _tier_load (same (path, guard, why)
        # stamp family) — want never double-prints it and adds an
        # attribution only for its own why (role absence, unknown role).
        load_rejected = tier[3] is not None and tier[3] != "absent"
        stamp = (tier[0], tier[1], why)
        if why != "absent" and not load_rejected and \
                _WANT_REJECT_STAMP != stamp:
            print("[facade] tier table rejected %s: %s (want falls back to "
                  "the profile doors face)" % (tier[0], why), flush=True)
            _WANT_REJECT_STAMP = stamp
        _WANT_CACHE = (tier[0], tier[1], prof_guard, role, now,
                       _doors_of(_PROF), (c[6] if c else {}))
        return _WANT_CACHE[5]
    _WANT_REJECT_STAMP = None
    decisions = []
    tl = _tier_door_lines(role, prof, ledger=False, decisions=decisions)
    base = _want_admission_ledger(role, decisions, c[6] if c else {})
    prof_doors = _doors_of(_PROF)
    namespace = set()
    for it in prof.get("instances") or []:
        for k in ("vport", "comfy_port"):
            try:
                namespace.add(int(it.get(k)))
            except (TypeError, ValueError):
                continue
    lines = {}
    for d in tl:                       # namespace-inside: tier governs
        pd = prof_doors.get(d["vport"])
        if pd and pd.get("bind"):
            d["bind"] = pd["bind"]     # bind承接 (N3 / 4-C §三 j沿册)
        lines[d["vport"]] = {"bind": d["bind"], "upstream": d["upstream"]}
    for vport, d in prof_doors.items():
        if vport not in namespace:     # boundary law ①: undeclared keeps face
            lines[vport] = dict(d)
    _WANT_CACHE = (tier[0], tier[1], prof_guard, role, now, lines, base)
    return lines



# ---------------------------------------------------------------------------
# tier switch chain (blade 4-C S1 c/d — hard term ① trigger face proper;
# start leg retired by TK-F-20261125-4 S1 a ③ / J-20 甲):
# switch = atomic profile rewrite + planned stop of what the previous face
# manages, through the shutdown primitives below. The facade never pulls an
# instance up on this path and is itself never restarted here (PID parity =
# V8-a); doors travel the 4-A patrol diff path (hard term ②, zero new door
# mechanism) and reopen on their own once the external puller brings an
# instance back (want self-heal — 08:1x-c).
# Failure set (§三 d, contract A4 note — post-retirement closed set):
# ProfileError from the profile reload (cheap fingerprint refusal) OR the
# snapshot/rewrite step itself failing. The old "managed ports not
# answering within env.TIER_WINDOW_S" branch is retired together with the
# start leg (GATEWAY_TIER_WINDOW_S = 消费面退役, registered). Failure
# effect = restore the pre-换代 snapshot atomically + one ledger line +
# NEVER retry the new tier automatically (no second switch attempt; the
# profile stays at the snapshot until the next explicit command). Success
# lands one line in the same ledger (§5.4 reverse-lookup chain).
# Ledger: work_dir()/facade_tier_events.jsonl
#   {ts, command, from_role, to_role, verdict, reason, rolled_back_to,
#    last_good}
# ---------------------------------------------------------------------------
_TIER_EVENTS = threading.Lock()


def _tier_event(role_from, role_to, verdict, reason, rolled_back_to,
                last_good):
    rec = {"ts": int(time.time()), "command": "switch",
           "from_role": role_from, "to_role": role_to, "verdict": verdict,
           "reason": reason, "rolled_back_to": rolled_back_to,
           "last_good": last_good}
    try:
        with _TIER_EVENTS:
            with open(os.path.join(env.work_dir(),
                                   "facade_tier_events.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[facade] tier event write failed: %s" % exc, flush=True)
    return rec


def _profile_snapshot():
    """pre-换代 copy -> work_dir()/tier_backup/<ms>.json (tmp + os.replace)."""
    with open(env.PROFILE_PATH, "rb") as f:
        raw = f.read()
    bdir = os.path.join(env.work_dir(), "tier_backup")
    os.makedirs(bdir, exist_ok=True)
    path = os.path.join(bdir, "%d.json" % int(time.time() * 1000))
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(raw)
    os.replace(tmp, path)
    return path, raw


def _tier_profile_new(base_raw, role, profile):
    """New profile object from the tier profile (§三 c iii).

    Hosts re-point to the tier instances; watch sections carry over per
    comfy_port (launch scripts/markers are instance facts, not tier facts —
    watchlist contract untouched). Door lines come from the admission-passed
    set; bind carries over per vport from the previous doors section, so
    real NIC binds live on the data plane and never on code literals
    (§三 j). role key feeds _report_role() (V12/rev3 clarification)."""
    prof = json.loads(base_raw.decode("utf-8"))
    prev_hosts = {}
    for h in prof.get("hosts", []):
        prev_hosts[_port_of(h.get("url", ""))] = h
    prev_doors = {}
    for d in prof.get("doors") or []:
        try:
            prev_doors[int(d["vport"])] = d
        except (KeyError, TypeError, ValueError):
            continue
    hosts = []
    for it in profile.get("instances") or []:
        port = it.get("comfy_port")
        prev = prev_hosts.get(port) or {}
        h = dict(prev)
        h["name"] = prev.get("name") or ("N%s" % port)
        h["url"] = "http://127.0.0.1:%s" % port
        h["listen"] = "127.0.0.1"
        h["services"] = prev.get("services") or ["D", "T", "V"]
        if it.get("gpu"):
            h["gpu_uuid"] = it["gpu"]
        if it.get("engine"):
            h["engine"] = it["engine"]
        if "watch" in prev:
            h["watch"] = prev["watch"]
        hosts.append(h)
    prof["hosts"] = hosts
    doors = _tier_door_lines(role, profile)
    for dl in doors:
        pd = prev_doors.get(dl["vport"])
        if pd and pd.get("bind"):
            dl["bind"] = pd["bind"]
    prof["doors"] = doors
    prof["role"] = role
    return prof


def _restore_snapshot(backup_path, role_from, role_to, last_good, reason):
    """last-good rollback: atomic restore, one ledger line, no auto-retry."""
    restored = False
    try:
        with open(backup_path, "rb") as f:
            raw = f.read()
        tmp = env.PROFILE_PATH + ".tmp"
        with open(tmp, "wb") as f:
            f.write(raw)
        os.replace(tmp, env.PROFILE_PATH)
        restored = True
    except Exception as exc:
        reason += "; rollback write failed: %s" % str(exc)[:120]
    _profile_refresh()
    _tier_event(role_from, role_to, "rolled_back" if restored else "failed",
                reason, backup_path if restored else None, last_good)
    print("[facade] tier switch %s: %s"
          % ("rolled back" if restored else "failed (restore write error)",
             reason), flush=True)
    return restored


def _switch_sync(role, tbl, profile):
    """Effective chain (§三 c i-v), run in a worker thread (4-B f ⑤ shape:
    the event loop is never blocked). Returns the verdict string."""
    from_role = _report_role()
    last_good = _tier_last_good(tbl)
    try:
        backup_path, base_raw = _profile_snapshot()
    except Exception as exc:
        _tier_event(from_role, role, "failed",
                    "snapshot failed: %s" % str(exc)[:200], None, last_good)
        return "failed"
    prev_hosts = list(_HOSTS)
    new_prof = _tier_profile_new(base_raw, role, profile)
    try:
        tmp = env.PROFILE_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(new_prof, f, ensure_ascii=False, indent=1)
        os.replace(tmp, env.PROFILE_PATH)
    except Exception as exc:
        _tier_event(from_role, role, "rolled_back",
                    "profile rewrite failed: %s" % str(exc)[:200], None,
                    last_good)
        return "rolled_back"
    # legs (TK-F-20261125-4 S1 a ③ / J-20 甲): stop what the previous face
    # manages (placeholder first — the 4-B J-1 甲 shape). The start leg of
    # the new face is retired: revival stays with the external puller
    # (watchdog / humans) plus the want-driven door patrol — the facade
    # left the puller list (08:1x-c). Instances only: the facade process
    # is never touched (hard term ①).
    stop_set = [h for h in prev_hosts
                if isinstance(h.get("watch"), dict) and _watch_marker(h)]
    skipped = [h.get("name") for h in prev_hosts
               if isinstance(h.get("watch"), dict) and not _watch_marker(h)]
    if skipped:
        print("[facade] switch: stop leg skipped for %s (watch.marker key "
              "absent — placeholder chain not available; registered)"
              % skipped, flush=True)
    if stop_set:
        _ctl_stop_sync(stop_set)
    _profile_refresh()
    # Failure set after the start-leg retirement (J-20 甲): only the
    # ProfileError family stays — the cheap fingerprint refusal on reload
    # (A4 note). The "managed ports not answering within the observation
    # window" half of the old failure set is retired together with the
    # start leg: GATEWAY_TIER_WINDOW_S has no consumer face on this path
    # any more (退役如实登记, 08:1x-c — revival belongs to the external
    # puller plus the want-driven patrol, not to a facade-side window).
    bad = None
    try:
        _load_profile()  # A4 note: fingerprint refusal lands here
    except Exception as exc:
        bad = "profile rejected on reload: %s" % str(exc)[:200]
    if bad is None:
        _profile_refresh()
        _tier_event(from_role, role, "ok", None, None, last_good)
        print("[facade] tier switch ok: %s -> %s (%d door lines)"
              % (from_role, role, len(new_prof["doors"])), flush=True)
        return "ok"
    _restore_snapshot(backup_path, from_role, role, last_good, bad)
    return "rolled_back"


# J-3 甲定案注记（TK-F-20261125-1 §三 f·法定更动＝旧 J-5 乙口径钉注释换代·
# 禁留双口径）：/gateway/status 每行 available/current_tasks 读数源＝逐开态
# 门 upstream GET /queue 真实深度（queue_running/queue_pending 两列表长度·
# TTL 缓存 GATEWAY_QUEUE_READ_TTL_S 缺省 3s）＝facade-contract v0.2 R-002-3
# 合成面在状态面的兑现；无有效读数（探活失败/超时/非 200/形制不合/age 超
# TTL）＝两键同源配对弃权（R-002-2「缺位弃权镜像」生成侧落笔·§五 勘正①·
# 门直连时代门面自账恒 0 违 NFR-04 上报诚实性＝D-20261125 裁定件 J-3 理由
# 行）。旧「自账恒在·弃权分支无触发面」注释随本笔换代作废。对 A fixture
# 的对拍核销挂号 T9 窗随迁（挂号行随回流）。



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
_DOOR_NATIVE = frozenset({"/prompt", "/queue", "/history", "/view",
                          "/object_info", "/system_stats", "/free",
                          "/interrupt"})

# TK-UNIGW-TERMDOM-20261215-1 刀一（裁定一「门辨腿随滚」＝刀一必改臂白纸）：
# 路由册面值挂 {插件别名} 前缀后，落到本中间件的路径面带 /comfy 前缀＝对
# _DOOR_NATIVE 裸路径集与 "/ws" "/free" 三处判定的匹配必须先剥别名前缀＝
# 单点剥一次（本函数＝中间件单点＝最小改面白纸）＝语义零变（剥前缀只换匹配
# 面不换判定语义）。漏改＝门转发腿全断（票面 G-1 附格钉）。剥前缀腿同时随
# _door_forward 交去前缀后的 path_qs＝上游 ComfyUI 只认裸原生路径＝纯透传
# 语义零变（§五 前置申明⑤对位）。
_ALIAS_PREFIX = "/comfy"


def _strip_alias_prefix(path):
    """/comfy/* → 裸路径面（别名前缀单点剥一次＝无/错前缀原样返回）."""
    if path == _ALIAS_PREFIX:
        return "/"
    if path.startswith(_ALIAS_PREFIX + "/"):
        return path[len(_ALIAS_PREFIX):]
    return path


def _door_path_face(request):
    """匹配面（剥前缀后裸路径）＋转发面（剥前缀后 path+query）一并派生."""
    path = _strip_alias_prefix(request.path)
    qs = request.query_string
    return path, (path + ("?" + qs if qs else ""))


def _door_hit(request):
    """(door dict) when the request landed on a live virtual door."""
    try:
        port = request.url.port
    except Exception:
        return None
    if port is None:
        return None
    return _DOORS.get(port)


def _door_path_hit(path):
    return path in _DOOR_NATIVE or path.startswith("/history/")


async def _door_forward(request, upstream, path_qs=None):
    # TERMDOM 刀一＝转发面取去别名前缀后的 path+query（上游 ComfyUI 只认裸
    # 原生路径＝剥前缀属匹配/寻址面＝纯透传语义零变＝method/body 照旧零改写）
    url = upstream.rstrip("/") + (path_qs if path_qs is not None
                                  else request.path_qs)
    body = await request.read() if request.can_read_body else None
    headers = {}
    ctype = request.headers.get("Content-Type")
    if ctype:
        headers["Content-Type"] = ctype
    try:
        async with request.app["sess"].request(
                request.method, url, data=body, headers=headers,
                allow_redirects=False) as r:
            data = await r.read()
            return web.Response(status=r.status, body=data,
                                content_type=r.content_type or None)
    except Exception as exc:
        # patrol closes doors on upstream death; this is the race tail only
        return web.json_response(
            {"error": {"message": "door upstream unreachable: %s"
                                 % str(exc)[:200],
                       "type": "upstream_error",
                       "code": "door_upstream_unreachable"}}, status=502)


async def _door_ws_bridge(request, upstream):
    """Simple bridge (甲 sub-item): upstream events -> door client."""
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    u = upstream.rstrip("/") + "/ws"
    if request.query_string:
        u += "?" + request.query_string
    try:
        async with request.app["sess"].ws_connect(u, timeout=10) as ups:
            async def _pump():
                try:
                    async for msg in ups:
                        if msg.type == aiohttp.WSMsgType.TEXT:
                            await ws.send_str(msg.data)
                        elif msg.type == aiohttp.WSMsgType.BINARY:
                            await ws.send_bytes(msg.data)
                        else:
                            break
                except Exception:
                    pass
            pump = asyncio.ensure_future(_pump())
            try:
                async for _ in ws:
                    pass
            finally:
                pump.cancel()
    except Exception as exc:
        if not ws.closed:
            try:
                await ws.send_json({"type": "error",
                                    "data": {"message": str(exc)[:200]}})
            except Exception:
                pass
    return ws


@web.middleware
async def door_routing_middleware(request, handler):
    d = _door_hit(request)
    if d is not None:
        # TERMDOM 刀一必改臂（裁定一「门辨腿随滚」白纸）＝别名前缀单点剥一次：
        # 匹配面（/ws /free _door_path_hit 三判定）与转发面（upstream+path_qs）
        # 全按去 /comfy 前缀后的裸路径命中＝语义零变；现腿裸路径客户端（直连
        # 虚拟门板＝无/错前缀）剥腿自然不触＝现势逐字节对等。
        path, path_qs = _door_path_face(request)
        up = d.get("upstream") or ""
        if path == "/ws" and up:
            return await _door_ws_bridge(request, up)
        if up and path == "/free":
            # unload observation leg (§三 c): native-path hit only
            # (path face, zero body parsing) — clears that door's
            # lane entry, then the delegation itself stays as-is.
            for _hk in _FREE_OBS_HOOKS: _hk(up)
        if up and _door_path_hit(path):
            return await _door_forward(request, up, path_qs)
        # management/native-diagnostics paths on a door: same handlers
        # (寄居 semantics, whole-machine answers) — fall through.
    return await handler(request)



# ---------------------------------------------------------------------------
# watchlist (TK-F-20261123-2 rev2): the gateway tells the watchdog WHO to
# guard. Each entry = one self-contained launch script + its port. The
# watchdog runs the script verbatim when the port is down; it never learns
# or decides instance order -- scripts carry every parameter and hold their
# own service_guard single-instance gate, so parallel relaunch is safe.
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# TK-UNIGW-20261213-P1-PLUGIN T2 申报回读挂点：guard_entries 由申报件读
# （loader.watchlist_rows 逐条与现腿合成分对表＝不咬合＝条目级回退＝载荷
# 字节等价硬闸 J3；envelope 四键＋载荷六键＋advisory_order 序零变）。
# 申报缺位（_DECL=None）＝现腿合成分照跑＝现腿回退腿在场（看门狗外拉
# ＋readface 夹具面在册消费腿零锁死）。watchlist 载荷不入 observability
# （切缝②）＝其本体在 guard_entries[] 申报面。
# ---------------------------------------------------------------------------
_DECL_WL_STAMP = None  # T2 回读漂移 print-once 戳（h_watchlist 面·沿族先例形制）


def h_watchlist(request):
    # rev17g: launch-script paths are loopback-only (watchdog lives on-box).
    if not _peer_is_loopback(request):
        return web.json_response({"ok": False, "error": "loopback only"},
                                 status=403)
    global _DECL_WL_STAMP
    entries, wl_drifts = _plugin_decl.watchlist_rows(_DECL, _HOSTS)
    if entries is None:
        entries = []
        for h in _HOSTS:
            w = h.get("watch") or {}
            script = w.get("script")
            port = _port_of(h.get("url", ""))
            if not (script and port):
                continue
            cmd = [os.environ.get("ComSpec", r"C://Windows//System32//cmd.exe"),
                   "/c", script] + list(w.get("args", []))
            entries.append({
                "name": "comfy-%s" % h.get("name"),
                "port": port,
                "launch": {"cmd": cmd, "cwd": w.get("cwd") or
                           os.path.dirname(script)},
                "grace_s": w.get("grace_s", 300),
                "cooldown_s": w.get("cooldown_s", 30),
            })
    elif wl_drifts:
        stamp = tuple(wl_drifts)
        if _DECL_WL_STAMP != stamp:
            print("[facade] watchlist declaration readback drifted: %s -- "
                  "现腿合成分回退＝载荷字节等价不破" % "; ".join(wl_drifts)[:300],
                  flush=True)
            _DECL_WL_STAMP = stamp
    return web.json_response({
        "ok": True,
        "gateway": "comfy-split-facade",
        "port": _SERVE_PORT,
        "advisory_order": [e["name"] for e in entries],
        "services": entries,
    })


# ---------------------------------------------------------------------------
# controlled endpoints (blade 4-B, TK-A-20261124-5; start/restart retired by
# TK-F-20261125-4 S1 a ②, J-19 甲) — /facade/{status,stop,switch}. They
# lodge on the doors that already exist: zero new listener (增补 16:5x — the
# controlled face never opens a third door). Auth is NOT re-invented:
# TK-KEYWL-20261213-1 裁注①＝本族 POST 径（stop/switch）随 method×path 全矩阵
# 落 key 闸内（原 admin 豁免面收口＝A 域控制腿改 key 取头）＝auth runs before
# route matching (a retired route still answers 401 unauthenticated, 404
# route-absent only past the gate = 401 先于 404 门辨收口为一格). Judgment
# order is fixed by §三 c: auth (gate) -> body shape
# -> target resolution -> 409 in-flight guard -> serial gate -> accept.
#
# 退役注记（08:1x-c 法定更动·TK-F-20261125-4）：本族原为「拉停原语」＝
# 拉起半区＋停机半区两半（4-B 交付面）。拉起半区（start 腿／起端点／起复
# 端点／起记账面）已随「网关退出拉方名单」退场＝拉方闭集＝{人类、看门狗等
# 外部服务}；保留半区＝停机原语（计划停机）＋marker 互斥面（J-1 甲设计依
# 赖：停了不被外部拉方抢窗）。沿革＝§一 更动链（11-23 面门自拉 → watchlist
# 传达制 → 08:1x-c 拉起权出网关 → 本票代码面退场）。
#
# Error closure (§三 b — finite table; unlisted branches are banned):
#   400 bad_request/bad_body              body unparsable / field wrong type
#   404 not_found/unknown_vport           vport absent from the live profile
#   409 busy_error/busy_in_flight         in-flight guard (facade self-ledger)
#   409 busy_error/busy_control_in_flight one control action at a time (§三 l)
#   501 tier_error/tier_table_absent      role target / switch before the tier
#                                         table exists (blade 4-C carries it)
#   501 state_error/launch_guard_absent   instance lacks watch.marker that
#                                         the stop command needs (§三 f ③)
# Messages state attribution only — never the profile body, never token
# material, never an absolute launch-script path.
#
# stop x watchdog mutual exclusion (J-1 甲 — this ticket's design point):
# placeholder BEFORE termination (f ②). hosts[].watch.marker (optional int
# key; semantics defined here, real values land in 4-C) is a service_guard
# marker port. Binding 127.0.0.1:<marker> is byte-for-byte the claim that
# service_guard itself makes, so the relaunch chain's own check/run gate
# prints "[skip] ... marker held" and idles: the "instance dies -> watchdog
# relaunches it next cycle" window closes without the watchdog reading
# anything of ours (the gate lives in the launch chain's own yard — rev2
# 计划停机通道注记). The holder is this facade process: if it dies the
# socket closes and the external service_guard chain heals itself
# (named exemption face, rev3 M-1: this chain = the EXTERNAL puller's own
# relaunch chain — the facade left the puller list, 08:1x-c; it is not a
# facade-side pull action). Termination = process
# tree kill of the loopback listener located with the stock system tool
# (netstat -ano -> taskkill /T /F), zero instance-port literals (N3 mirror:
# every number arrives from the profile). Door effect: a dead instance's
# door closes through the blade 4-A patrol — no new closing mechanism and
# no new probe (hard term ④).
#
# watch-section field map (TK-F-20261125-4 §三 c 随动注记):
#   watch.script/args/cwd = 外部拉方交接面 — handed to the external puller
#       through h_watchlist only; the facade never consumes them itself
#       (the in-facade consumption face retired with the start leg).
#   watch.marker          = 停腿互斥面 (planned-stop placeholder, above).
#   watch.grace_s/cooldown_s = 看门狗节拍交接面 (watchlist payload keys,
#       handoff shape unchanged — the 13:0x one-time alignment note).
# ---------------------------------------------------------------------------

_MARKERS = {}        # marker port -> socket placeholder held by this process
# _CTRL_PIDS retired (TK-F-20261125-4 S1 a ④): this face keeps no record of
# externally pulled chains — it pulls nothing (08:1x-c). The stop leg locates
# the loopback listener with the stock system tool either way.
_CTRL_GATE = threading.Lock()
_CTRL_BUSY = False   # at most one control action in acceptance (§三 l)


class _Ctl(Exception):
    """One branch of the closed error set: (status, type, code, message)."""

    def __init__(self, status, etype, code, message):
        Exception.__init__(self, message)
        self.status = status
        self.etype = etype
        self.code = code
        self.message = message


def _ctl_error(exc):
    # contract §5.1 three-part shape, verbatim: {"error":{message,type,code}}
    return web.json_response(
        {"error": {"message": exc.message, "type": exc.etype,
                   "code": exc.code}}, status=exc.status)


def _inflight_total():
    """The 409 guard's reading source = the facade's own ledger, computed
    fresh under QLOCK (JOBS running + QUEUE waiting). Deliberately not the
    _unified_rows() output object (blade-3 independent-face mirror)."""
    with QLOCK:
        running = sum(1 for j in JOBS.values() if j.state == "running")
        queued = len(QUEUE)
    return running + queued


def _managed_hosts():
    """Managed instances = profile hosts carrying a watch section — the set
    this face can start/stop (same section the watchlist hands the watchdog).
    Role targets stay unresolvable until the tier table exists (4-C): they
    answer 501 rather than a half-implemented tier switch."""
    return [h for h in _HOSTS if isinstance(h.get("watch"), dict)]


def _watch_marker(host):
    mk = (host.get("watch") or {}).get("marker")
    if isinstance(mk, bool) or not isinstance(mk, int) or mk <= 0:
        return None
    return mk


async def _ctl_body(request):
    """Absent or empty body = {} (start/stop/restart default = every managed
    instance). Unparsable / non-object = 400 bad_body."""
    if not request.can_read_body:
        return {}
    raw = await request.text()
    if not raw.strip():
        return {}
    try:
        body = json.loads(raw)
    except Exception:
        raise _Ctl(400, "bad_request", "bad_body",
                   "request body must be a JSON object")
    if body is None:
        return {}
    if not isinstance(body, dict):
        raise _Ctl(400, "bad_request", "bad_body",
                   "request body must be a JSON object")
    return body


def _target_hosts(body):
    """Target resolution closed set (§三 e/f/g): absent body or {} = every
    managed instance; {"vport": n} = that instance; {"role": ...} = tier
    table not built -> 501 (contract §5.1 role bodies: 4-B lands vport/global
    first, registered in §五 前置申明段). Wrong field type = 400."""
    if "role" in body:
        raise _Ctl(501, "tier_error", "tier_table_absent",
                   "tier table is not built yet: role targets land in 4-C")
    hosts = _managed_hosts()
    vport = body.get("vport")
    if vport is None:
        if not hosts:
            raise _Ctl(501, "state_error", "launch_guard_absent",
                       "no managed instance in the current profile")
        return hosts
    if isinstance(vport, bool) or not isinstance(vport, int):
        raise _Ctl(400, "bad_request", "bad_body",
                   "vport must be an integer")
    host = next((x for x in hosts if _port_of(x.get("url", "")) == vport),
                None)
    if host is None:
        raise _Ctl(404, "not_found", "unknown_vport",
                   "no managed instance on that vport in the current profile")
    return [host]


# _require_startable retired (TK-F-20261125-4 S1 a ⑤, J-19 甲): the start
# half of this face is gone — no start precondition remains to check.
# The stop precondition below (_require_stoppable / watch.marker) stays.


def _require_stoppable(hosts):
    # f ③: without watch.marker the stop semantics are not available — no
    # half-stop, no "close the door and call it stopped".
    for h in hosts:
        if _watch_marker(h) is None:
            raise _Ctl(501, "state_error", "launch_guard_absent",
                       "host %s has no launch-guard placeholder key "
                       "(watch.marker)" % h.get("name"))


def _marker_hold(mport):
    """Placeholder = exactly the bind service_guard claims for that name
    (claim: bind 127.0.0.1:<marker>, held for the holder's whole lifetime).
    Already held by us = idempotent True; held elsewhere = False."""
    if mport in _MARKERS:
        return True
    sock = socket.socket()
    try:
        sock.bind(("127.0.0.1", mport))
    except OSError:
        sock.close()
        return False
    _MARKERS[mport] = sock
    return True


def _marker_release(mport):
    """start releases our own placeholder: from here on the instance is
    meant to be up again, and the launch chain re-claims the marker itself
    through its own service_guard run gate."""
    sock = _MARKERS.pop(mport, None)
    if sock is not None:
        try:
            sock.close()
        except OSError:
            pass


def _loopback_listener_pid(port):
    """Locate the pid listening on 127.0.0.1:<port> with the stock system
    tool; the number arrives from the profile (no port literal)."""
    try:
        # netstat speaks the console codepage (GBK on this box), not UTF-8:
        # decode bytes with replacement instead of text=True.
        out = subprocess.run(["netstat", "-ano"], capture_output=True,
                             timeout=15).stdout.decode("gbk", "replace")
    except Exception as exc:
        print("[facade] control: listener lookup failed: %s" % exc, flush=True)
        return None
    suffix = ":%d" % port
    for line in out.splitlines():
        f = line.split()
        if len(f) < 5 or f[0].upper() != "TCP":
            continue
        if f[1].startswith("127.0.0.1") and f[1].endswith(suffix) \
                and f[3].upper() == "LISTENING":
            try:
                return int(f[4])
            except ValueError:
                return None
    return None


def _terminate_tree(pid):
    try:
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)],
                       capture_output=True, timeout=30)
    except Exception as exc:
        print("[facade] control: terminate pid %s failed: %s" % (pid, exc),
              flush=True)


def _wait_port_refused(port, deadline_s=5.0):
    url = "http://127.0.0.1:%d" % port
    t0 = time.time()
    while time.time() - t0 < deadline_s:
        up, _ms = _probe_tcp(url, timeout=0.3)
        if not up:
            return True
        time.sleep(0.25)
    return False


def _ctl_stop_sync(hosts):
    """停机原语（计划停机）(planned stop) — f ①-⑥ shape kept
    (J-19 甲: the stop half stays, stop behaviour unchanged): placeholder
    first, then terminate the process tree (the loopback listener is
    located with the stock system tool). Runs in a worker thread — the
    event loop is never blocked (f ⑤). The instance's door closes via the
    4-A patrol.

    退役注记（TK-F-20261125-4 S1 a ④）：本原语族原为「拉停原语」两半区；
    拉起半区已随 08:1x-c（网关退出拉方名单）退场，_CTRL_PIDS 记账面
    随摘（本门面不再拉起任何链，无记账对象）。沿革指 §一。"""
    for h in hosts:
        port = _port_of(h.get("url", ""))
        mk = _watch_marker(h)
        name = h.get("name")
        held = _marker_hold(mk)
        if not held:
            # Placeholder currently held by the live launch chain itself
            # (it releases when its child exits): terminate first, then
            # claim as fast as the chain lets us. Registered honestly —
            # never a silent half-stop.
            print("[facade] control: marker %s held elsewhere, best-effort "
                  "claim after termination" % mk, flush=True)
        listener = _loopback_listener_pid(port)
        if listener is not None:
            # the actual loopback listener — killed through the same
            # termination primitive (zero port literals: the number
            # arrives from the profile)
            _terminate_tree(listener)
        else:
            print("[facade] control: no listener on %d for host %s "
                  "(nothing to terminate)" % (port, name), flush=True)
        if not _wait_port_refused(port):
            print("[facade] control: host %s port %d still answering after "
                  "terminate" % (name, port), flush=True)
        if not held:
            for _ in range(10):
                if _marker_hold(mk):
                    break
                time.sleep(0.2)



def _ctl_gate_acquire():
    global _CTRL_BUSY
    with _CTRL_GATE:
        if _CTRL_BUSY:
            return False
        _CTRL_BUSY = True
        return True


def _ctl_gate_release():
    global _CTRL_BUSY
    with _CTRL_GATE:
        _CTRL_BUSY = False


def _receipt_write(command, target):
    """d 项 J-4 甲: one entity per accepted command =
    work_dir()/facade_receipts/<receipt_id>.json (tmp write + os.replace =
    atomic). actor is the reverse-lookup handle for A's control ledger
    (§5.4 receipt_id = control-ledger command receipt id source)."""
    rid = uuid.uuid4().hex
    rec = {"receipt_id": rid, "command": command, "target": target,
           "received_at": int(time.time()), "actor": "facade"}
    try:
        rdir = os.path.join(env.work_dir(), "facade_receipts")
        os.makedirs(rdir, exist_ok=True)
        path = os.path.join(rdir, rid + ".json")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        os.replace(tmp, path)
    except Exception as exc:
        print("[facade] control: receipt write failed: %s" % exc, flush=True)
    return rid


def _ctl_target_note(hosts):
    return {"vports": [_port_of(h.get("url", "")) for h in hosts]}


async def _ctl_run(command, hosts, rid):
    # 202 was already returned: acceptance is not completion (d 项). The
    # action lands asynchronously; effect is judged through /facade/status
    # and the door state. start/restart branches retired (TK-F-20261125-4
    # S1 a ②, J-19 甲) — only the planned-stop branch remains.
    try:
        if command == "stop":
            await asyncio.to_thread(_ctl_stop_sync, hosts)
    except Exception as exc:
        print("[facade] control: %s failed: %s" % (command, exc), flush=True)
    finally:
        print("[facade] control: %s done (receipt %s)" % (command, rid),
              flush=True)
        _ctl_gate_release()


async def _ctl_command(request, command):
    # Fixed order: auth (middleware gate, already passed) -> body shape ->
    # target resolution -> 409 in-flight guard -> serial gate.
    # force: any value carries no effect on this face (contract §9-③ open;
    # switch_proxy precedent = BUSY hard-rejects, force does not cover).
    try:
        body = await _ctl_body(request)
        hosts = _target_hosts(body)
        # only "stop" reaches this face now (start/restart routes retired,
        # J-19 甲); the stop precondition stays (watch.marker required).
        _require_stoppable(hosts)
        if _inflight_total() > 0:
            raise _Ctl(409, "busy_error", "busy_in_flight",
                       "in-flight sessions on this facade")
        if not _ctl_gate_acquire():
            raise _Ctl(409, "busy_error", "busy_control_in_flight",
                       "another control action is in acceptance (serial "
                       "gate: no queueing, no parallel actions)")
    except _Ctl as exc:
        return _ctl_error(exc)
    rid = _receipt_write(command, _ctl_target_note(hosts))
    asyncio.ensure_future(_ctl_run(command, hosts, rid))
    return web.json_response({"receipt_id": rid}, status=202)


# h_facade_start / h_facade_restart retired (TK-F-20261125-4 S1 a ②,
# J-19 甲): the /facade/start and /facade/restart routes are removed
# (404 route-absent behind the auth gate — the gateway left the puller
# list, 08:1x-c). Only the planned-stop handler remains in this family.
async def h_facade_stop(request):
    return await _ctl_command(request, "stop")


async def h_facade_switch(request):
    # blade 4-C registered path (§三 c — replaces the 4-B pre-table closed
    # set). Judgment order stays the 4-B _ctl_command shape: auth (gate,
    # already passed) -> body shape 400 -> 409 in-flight guard (guard
    # precedes tier lookup) -> tier lookup (501 closed set: absent /
    # unreadable / unknown) -> serial gate -> 202 {receipt_id}.
    # A 501 refusal performs NOTHING: no snapshot, no rewrite, no start/
    # stop, no door churn (禁半档位面). force: any value carries no effect
    # (§9-③: automatic paths never force; force never crosses the 409
    # gates — 4-B semantics kept).
    try:
        body = await _ctl_body(request)
        role = body.get("role")
        if not isinstance(role, str) or not role:
            raise _Ctl(400, "bad_request", "bad_body",
                       "switch requires a string role target")
        if _inflight_total() > 0:
            raise _Ctl(409, "busy_error", "busy_in_flight",
                       "in-flight sessions on this facade")
        try:
            tbl, prof = _tier_lookup(role)
        except TierError as te:
            raise _Ctl(501, "tier_error", te.code, te.message)
        if not _ctl_gate_acquire():
            raise _Ctl(409, "busy_error", "busy_control_in_flight",
                       "another control action is in acceptance (serial "
                       "gate: no queueing, no parallel actions)")
    except _Ctl as exc:
        return _ctl_error(exc)
    rid = _receipt_write("switch", {"role": role})
    asyncio.ensure_future(_ctl_run_switch(role, tbl, prof, rid))
    return web.json_response({"receipt_id": rid}, status=202)


async def _ctl_run_switch(role, tbl, prof, rid):
    # 202 = acceptance, not completion (4-B d 项 shape). The chain runs in
    # a worker thread; effect is judged through /facade/status, the door
    # state and the tier-events ledger. The facade process itself is never
    # touched here (hard term ① — PID parity is the mechanical face).
    try:
        await asyncio.to_thread(_switch_sync, role, tbl, prof)
    except Exception as exc:
        print("[facade] control: switch failed: %s" % exc, flush=True)
    finally:
        print("[facade] control: switch done (receipt %s)" % rid, flush=True)
        _ctl_gate_release()




def _decl_roles_by_port():
    """TERMDOM 刀一·裁定二①（行键 role＝D/T/V 段别）：值源＝申报面
    guard_entries[].role 按 port 对表直读（1101=D/2001=T/3001=V 现读在册＝
    plugin_declaration.json :83/:103/:123 对位）。申报缺位/条目缺位/role 缺位
    ＝该行键缺位＝缺位不猜（§5.4/§10.2 镜像），不造段别第三态。"""
    roles = {}
    for g in (_DECL or {}).get("guard_entries", []) or []:
        if isinstance(g, dict) and isinstance(g.get("port"), int):
            r = g.get("role")
            if isinstance(r, str) and r.strip():
                roles[g["port"]] = r
    return roles


def _running_jobs_by_port():
    """TERMDOM 刀一·裁定二②（逐 vport 在岗归因）：取数参照现读定案＝
    job.legs 提交点登记表（每枚 _submit 成功后 append 一行 (seg, url)＝恰六
    处提交点各一枚＝票臂D-3-4 具名 vport 合法取数参照的现码同源＝:931 收口行
    legs 换算同款读法只读一次）＝运行中 job 的在途段按宿主端口计数＝三 vport
    全覆盖（D/T/V/A/B/full 提交点各落其宿主）。非猜测值、非第三态：无在途段
    ＝0。车道 job.lane 只覆 D 派工面＝覆盖面不足不采；_QUEUE_READS 门表缓存
    runtime 形制空册＝死面不采（现读白纸）。queued 逐 vport＝runtime 无喂＝
    缺位如实（补喂腿属 runtime 扩面＝另票候裁·本票零预）。J-3 甲的「JOBS 无
    门归因＝自账总量复制填充」态随本裁换代＝本面不再复制 _inflight_total()
    （409 守卫臂仍用该现成件＝零触）。"""
    with QLOCK:
        rungs = [(j.state, list(j.legs)) for j in JOBS.values()]
    out = {}
    for state, legs in rungs:
        if state != "running":
            continue
        seen = set()
        for _seg, url in legs:
            p = _port_of(url or "")
            if p and p not in seen:
                seen.add(p)
                out[p] = out.get(p, 0) + 1
    return out


async def h_facade_status(request):
    # i 项 J-3 甲: role = _report_role() taken as-is (launch arg or profile
    # value; no source -> key absent, no invented alias). ports = one row
    # per managed instance; open = the patrol's live state for the door that
    # guards that instance (main-door semantics when no door guards it);
    # upstream_up = one fresh _probe_tcp. in_flight = per managed vport —
    # TERMDOM 刀一·裁定二②：值换代＝逐实例在岗归因（车道派工段归属现码面
    # ＝_running_jobs_by_host；旧「自账总量复制填充」态随裁退役＝J-3 甲归因
    # 限制在该臂的登记随本裁更替）. last_good stays
    # absent while the tier table is not built: 缺位不猜 (§5.4/§10.2).
    # Computed fresh per request, never the _unified_rows()/_port_table()
    # output objects as a cache. /facade_status (native diagnostics) stays a
    # separate face: two faces, two regimes.
    # TERMDOM 刀一·裁定二①＝行键 role（段别 D/T/V）＝申报 guard_entries role
    # 按 port 对表（A 侧据 role:"D" 筛主生成段行数即实例数）.
    roles = _decl_roles_by_port()
    running_by_port = _running_jobs_by_port()
    doors = {d["upstream"]: d for d in _DOORS.values()}
    rows, inflight = [], {}
    for h in _managed_hosts():
        url = h.get("url", "")
        vport = _port_of(url)
        d = doors.get(url)
        up, _ms = _probe_tcp(url)
        row = {"vport": vport,
               "open": bool(d["open"]) if d else True,
               "upstream_up": up}
        _rl = roles.get(vport)
        if _rl:
            row["role"] = _rl
        rows.append(row)
        inflight[str(vport)] = running_by_port.get(vport, 0)
    payload = {"ports": rows, "in_flight": inflight}
    role = _report_role()
    if role:
        payload["role"] = role
    # blade 4-C d 项/V12 换代：last_good = 档位表 last_good 键直读（表在册
    # 且可装载时出值＝4-B 缺席态的换代）；表缺席/不可读时该键保持缺席＝
    # 缺位不猜（§5.4/§10.2 镜像）。读数源=_tier_load 缓存面，零新守卫件。
    try:
        _tc = _tier_load()
    except Exception:
        _tc = None
    if _tc is not None and _tc[2] is not None:
        _lg = _tier_last_good(_tc[2])
        if _lg:
            payload["last_good"] = _lg
    return web.json_response(payload)


def _build_app():
    """B-UNIGW-8188-HANDLER-20261215 S-2＝main() 路由册段原样抽取（语义零重写）.

    main() 独立启动形制与内核装载 runtime 形制共用同一 app 构面＝middlewares／
    on_startup／路由闭集逐字随迁（4-C g 注册序＝auth outermost→profile refresh→
    door routing innermost＝闸先于路由沿 blade 1）。
    """
    app = web.Application(
        middlewares=[auth_key_middleware,
                     profile_refresh_middleware,
                     door_routing_middleware])  # 4-C g: routing innermost
    app.on_startup.append(_make_session)
    app.on_cleanup.append(_close_session)
    # ── TK-UNIGW-TERMDOM-20261215-1 刀一（裁定一＝命名域整改·用户 D-20261215-ROUTEDOM
    # 三裁落码）＝在册 11 路逐一挂 {插件别名} 前缀 /comfy/*（h_* 语义腿零重写＝
    # 只滚路由册面值）；default-deny 保证面从门层迁到注册层＝控制面三枚
    # /facade/report /facade/stop /facade/switch 随刀退场不更名在岗（整合态零
    # 消费者＝死注册＝在岗即违 default-deny 不放宽沿 LEGFAC 不做清单口径；
    # 退场后 POST /comfy/stop|switch、GET /comfy/report 落 LEGFAC cca53ce 兜底臂
    # 404 route_not_registered 具名）；/facade/status＝过渡别名腿同 handler
    # 保留注册（窗内回包字节对等＝A 切改窗后另笔退役刀退场）；遮位/对内死注册
    # （/facade_status /gateway/status /health /watchlist /capabilities /v1/*）
    # ＝刀二清算＝本刀零动（票面裁定五白纸）。
    app.router.add_post("/comfy/prompt", h_prompt)
    app.router.add_get("/comfy/history", h_history)
    app.router.add_get("/comfy/history/{pid}", h_history)
    app.router.add_get("/comfy/queue", h_queue)
    app.router.add_get("/comfy/view", h_view)
    app.router.add_get("/comfy/object_info", h_object_info)
    app.router.add_get("/comfy/system_stats", h_system_stats)
    app.router.add_post("/comfy/free", h_free)
    app.router.add_post("/comfy/interrupt", h_interrupt)
    app.router.add_get("/facade_status", h_status)
    app.router.add_get("/gateway/status", h_unified_status)
    # blade 4-B controlled face (same doors, same gate)
    # /comfy/status＝/facade/status 更名后继主面；/facade/status＝过渡别名腿
    app.router.add_get("/comfy/status", h_facade_status)
    app.router.add_get("/facade/status", h_facade_status)
    # /facade/start + /facade/restart retired (TK-F-20261125-4, J-19 甲 =
    # 404 route absent); stop/switch retired with TERMDOM 刀一 (ruling 1 =
    # control face exits, renamed routes do not exist = 404 route_not_registered).
    # TK-METERPUSH-20261212-1: metering exit is registered only behind the
    # GATEWAY_METER_EXIT gate (default = route absent = 404); TK-KEYWL-
    # 20261213-1 终裁⑥＝本径在 key 闸内（全矩阵承之＝A 侧拉取腿带域内 key）;
    # TERMDOM 刀一＝面值随滚 /comfy/metering（env 闸语义零变＝开闸即按规范在册）.
    _register_meter_exit_route(app.router)
    app.router.add_get("/comfy/ports", h_ports)
    app.router.add_get("/v1/ports", h_ports)
    app.router.add_get("/health", h_ports)
    app.router.add_get("/watchlist", h_watchlist)
    app.router.add_get("/v1/capabilities", h_capabilities)
    app.router.add_get("/capabilities", h_capabilities)
    app.router.add_get("/comfy/ws", h_ws)
    return app


# ===========================================================================
# B-UNIGW-8188-HANDLER-20261215 S-2＝runtime 形制出口（facade 折进内核进程内）
#
# 票 §二 S-2＝start_runtime(cfg) -> handle／stop_runtime(handle)：环线程＋路由册
# ＋车道状态＝现势模块级状态原样随迁（5129 行语义腿零重写）；TCPSite 绑定腿退场
# ＝runtime 形制 AppRunner 无 site 在岗（setup 不绑任何监听套接字＝零新监听＝
# gate_registry C1 宿主形制白纸「门开态＝注册表内健康标志＝零新监听套接字」兑现）。
# handler 适配器＝handle_request(req)：内核工作请求（method/path+query/头/body）
# 喂 aiohttp router（app._handle＝middlewares 全在岗＝key 闸/刷新/门路由语义腿
# 零重写）；aiohttp Response 折回 S-1 响应闭集＝fixed（整响应）；/ws 折回
# upgrade（session＝环侧协程工厂＝裸套接字帧 shim 对接 WS_CLIENTS 广播语义腿
# ＝h_ws 之外的池/推送腿复用零重写）。stream 臂＝门面现势零 SSE 路＝缺位如实
# （对位判据＝8189 直连现值两跑同形＝见回执 G-B4）。
# _door_patrol 不随 runtime 起＝该腿操作 TCPSite 开闭（profile doors/tier 虚拟门
# ＝监听套接字载体）＝runtime 形制零 site＝起之必撞绑口违例；其 queue-read 腿
# 现势即缺位对等（8189 现进程 patrol 对 1101 门常年 open failed＝引擎腿持口）。
# _bridge_supervisor（F1-D per-host WS 桥＝WS_CLIENTS 事件源）随 runtime 起＝
# /ws 服务端推送序对位的上游腿。
# ===========================================================================


class _PayloadProtocolStub:
    """StreamReader 协议面最小桩（S-2 现场咬现：aiohttp 3.8.5
    StreamReader.read() 流控腿直读 self._protocol._reading_paused＝无 None 卫
    ＝protocol=None 载荷带 body 读必炸 AttributeError（GET 零体读不触＝现场
    GET 五路绿 POST 两路 502 的形状差直证）.本桩三面＝_reading_paused 旗＋
    pause/resume 零动作＝载荷已 feed_eof＝流控永不误挂＝两版谱系（3.8.5 读
    协议旗/3.13.x 读自身旗）构造签名兼容．"""
    _reading_paused = False

    def pause_reading(self):
        pass

    def resume_reading(self):
        pass


def _runtime_payload(body):
    """内核工作请求 body(bytes|None) → aiohttp StreamReader 载荷（make_mocked
    _request 同款喂法＝payload 注入＝can_read_body/read()/json() 语义腿在岗）."""
    from aiohttp.streams import StreamReader
    sr = StreamReader(_PayloadProtocolStub(), limit=2 ** 16)
    sr.feed_data(body if isinstance(body, (bytes, bytearray)) else b"")
    sr.feed_eof()
    return sr


class _RuntimeWs:
    """裸套接字 ws shim＝对接 WS_CLIENTS 广播语义腿的最小会话面（服务端腿）.

    内核 S-1 已完成 RFC6455 握手（101＋Sec-WebSocket-Accept）并交 reader/
    transport；本 shim 只承担帧编解码与会话语义：send_json/send_str→文本帧、
    __aiter__ 消费入帧直至 close、ping→pong、close 帧回 1000 收口。掩码腿＝
    客户端→服务端必掩码（解掩码在 _rt_read_frame）；服务端→客户端不掩码。
    形制真源＝tests/spike_ws_bridge.py W3（已过闸）＋内核 collector_proxy
    _ws_read_frame/_ws_frame（S-1 在册）＝本件独立实现零跨仓 import（P2 纯度）。
    """

    _CLOSE = 0x8
    _PING = 0x9
    _PONG = 0xA

    def __init__(self, reader, transport):
        self._reader = reader
        self._transport = transport
        self._q = asyncio.Queue()
        self.closed = False

    @staticmethod
    def _frame(opcode, payload, masked=False):
        out = bytearray([0x80 | opcode])
        n = len(payload)
        if n < 126:
            out.append((0x80 if masked else 0) | n)
        elif n < 65536:
            out.append((0x80 if masked else 0) | 126)
            out += struct.pack("!H", n)
        else:
            out.append((0x80 if masked else 0) | 127)
            out += struct.pack("!Q", n)
        if masked:
            mask = b"\x24\x2b\x2f\x31"
            out += mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        else:
            out += payload
        return bytes(out)

    async def _read_frame(self):
        b0, b1 = await self._reader.readexactly(2)
        opcode = b0 & 0x0F
        masked = bool(b1 & 0x80)
        ln = b1 & 0x7F
        if ln == 126:
            ln = struct.unpack("!H", await self._reader.readexactly(2))[0]
        elif ln == 127:
            ln = struct.unpack("!Q", await self._reader.readexactly(8))[0]
        mask = await self._reader.readexactly(4) if masked else b""
        data = await self._reader.readexactly(ln)
        if masked:
            data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        return opcode, data

    async def _read_loop(self):
        """入帧泵＝text/binary 喂会话队列；ping 回 pong；close 回 close 收口；
        任何读断＝哨收口（会话 async for 结束＝finally 摘池沿 h_ws 现律）."""
        try:
            while True:
                opcode, data = await self._read_frame()
                if opcode == self._CLOSE:
                    if not self.closed:
                        try:
                            self._transport.write(
                                self._frame(self._CLOSE, struct.pack("!H", 1000)))
                        except Exception:
                            pass
                        self.closed = True
                        break
                elif opcode == self._PING:
                    self._transport.write(self._frame(self._PONG, data))
                elif opcode in (0x1, 0x2):
                    await self._q.put(data)
                # 其余（continuation/pong）＝消费不转发（h_ws 消费腿 `async for _`
                # 从不解析入帧内容＝对位 aiohttp 消费语义）
        except (asyncio.IncompleteReadError, ConnectionResetError,
                asyncio.LimitOverrunError, ValueError):
            pass
        finally:
            self.closed = True
            await self._q.put(None)     # 末哨＝async for 收口

    async def __aiter__(self):
        while True:
            item = await self._q.get()
            if item is None:
                return
            yield item

    async def send_str(self, data):
        if self.closed:
            raise ConnectionResetError("runtime ws closed")
        self._transport.write(self._frame(0x1, data.encode("utf-8")))

    async def send_bytes(self, data):
        if self.closed:
            raise ConnectionResetError("runtime ws closed")
        self._transport.write(self._frame(0x2, data))

    async def send_json(self, obj):
        await self.send_str(json.dumps(obj))

    async def close(self):
        if not self.closed:
            try:
                self._transport.write(
                    self._frame(self._CLOSE, struct.pack("!H", 1000)))
            except Exception:
                pass
            self.closed = True


async def _runtime_ws_session(reader, transport, client_id):
    """upgrade 臂＝环侧 session 协程（内核 _ws_serve_socket 调 session(reader,
    transport)＝partial 补 client_id）＝h_ws 会话语义逐段对位：注册 WS_CLIENTS
    （clientId 缺位＝None＝全广播兼容沿 §三 d）→status 首帧（queue_remaining
    面值同款）→消费入帧直至 close→finally 摘池。广播腿 _send_ws/_deliver/
    _conn_targets（job 定向推）＝现势语义腿零重写。"""
    ws = _RuntimeWs(reader, transport)
    WS_CLIENTS[ws] = client_id
    pump = asyncio.ensure_future(ws._read_loop())
    try:
        await ws.send_json({"type": "status", "data": {
            "status": {"exec_info": {"queue_remaining": len(QUEUE)}}}})
        async for _ in ws:
            pass
    finally:
        WS_CLIENTS.pop(ws, None)
        ws.closed = True
        pump.cancel()


_RUNTIME = None      # start_runtime 在岗 handle＝{"loop","runner","app","stopped"}


def start_runtime(cfg=None):
    """内核装载腿入口＝环线程＋AppRunner(setup 无 site)＋路由册＋车道线程.

    cfg＝插件自申报 RUNTIME_ARGS 直递（选型 1 主理批形）＝{"host","port","role"}；
    port 键在 runtime 形制无绑定对象＝缺位/None＝_SERVE_PORT 面值不动（虚拟口
    身份归申报 gate_target＝内核门表面值）。fail-soft 归装载腿（bootstrap）＝
    本函数可 raise（ImportError 族之外＝setup 失败＝调用侧一行归因零注册）。
    """
    global LOOP, _RUNNER, _SERVE_HOST, _REPORT_ROLE, _RUNTIME
    cfg = cfg or {}
    host = cfg.get("host") or "127.0.0.1"
    _SERVE_HOST = host
    role = cfg.get("role")
    if role:
        _REPORT_ROLE = role

    # T1 装载挂点随迁（申报装载与 main 形制同源＝fail-open 现腿照跑律不变）
    _declaration_refresh()

    threading.Thread(target=worker, daemon=True).start()

    app = _build_app()
    LOOP = asyncio.new_event_loop()

    def _loop_boot():
        asyncio.set_event_loop(LOOP)
        LOOP.run_forever()

    th = threading.Thread(target=_loop_boot, name="comfy-runtime-loop",
                          daemon=True)
    th.start()

    runner = web.AppRunner(app, handle_signals=False)
    fut = asyncio.run_coroutine_threadsafe(runner.setup(), LOOP)
    fut.result(timeout=30)                # on_startup＝_make_session 就位
    async def _spawn_bridge():
        # 任务必须在 LOOP 上下文内建＝run_coroutine_threadsafe 只收协程＝
        # 直接 ensure_future 建 Task 再投＝TypeError（S-2 现场探针咬现）
        return asyncio.ensure_future(_bridge_supervisor(app))
    fut = asyncio.run_coroutine_threadsafe(_spawn_bridge(), LOOP)
    bridge_task = fut.result(timeout=10)  # WS 事件源腿（per-host 桥）随 runtime 起
    _RUNNER = runner
    _RUNTIME = {"loop": LOOP, "runner": runner, "app": app,
                "thread": th, "stopped": False, "bridge": bridge_task}
    print("[facade] runtime in-process: no TCPSite, zero listener "
          "(virtual door face = kernel gate registry table; bind face %s "
          "-> A=%s (D) B=%s (T,V))" % (host, A_URL, B_URL), flush=True)
    return _RUNTIME


def runtime_alive(handle=None):
    """alive 探针真源（门表开态判定腿＝零参 callable 由 bootstrap 包装）."""
    h = handle or _RUNTIME
    try:
        return bool(h and not h["stopped"] and h["loop"].is_running()
                    and h["thread"].is_alive())
    except Exception:
        return False


def stop_runtime(handle=None):
    """内核退出腿＝cleanup（on_cleanup 关 sess）→取消残 task→环停→环闭.

    永不 raise（退出面收口＝一行归因）；重复调用幂等（stopped 旗先置）。"""
    global _RUNTIME
    h = handle or _RUNTIME
    if h is None or h["stopped"]:
        return
    h["stopped"] = True
    loop, runner = h["loop"], h["runner"]

    async def _teardown():
        bridge = h.get("bridge")
        if bridge is not None:
            bridge.cancel()
            await asyncio.gather(bridge, return_exceptions=True)
        await runner.cleanup()

    try:
        fut = asyncio.run_coroutine_threadsafe(_teardown(), loop)
        fut.result(timeout=30)
    except Exception as exc:
        print("[facade] runtime cleanup failed: %s" % type(exc).__name__,
              flush=True)
    try:
        loop.call_soon_threadsafe(loop.stop)
        h["thread"].join(timeout=10)
    except Exception:
        pass
    try:
        loop.close()
    except Exception:
        pass


async def _runtime_fixed_async(req):
    """工作请求 → aiohttp router（app._handle＝middlewares 全在岗）→ fixed 折回.

    请求构形＝make_mocked_request 形制（aiohttp 正式公开模块＝payload/loop 注入
    两版 API 探针直证：3.8.5 内核谱系＋3.13.3 门面谱系同跑绿）＝method/path+
    query/头/body 零字节改写＝透传形状声明随迁；door_routing 腿见 URL 无 host
    →port None→零命中＝正确（内核已命中＝门面门表语义不二次判定）。
    """
    from aiohttp.test_utils import make_mocked_request
    loop = asyncio.get_running_loop()
    headers = [(k, v) for k, v in (req.get("headers") or {}).items()]
    mr = make_mocked_request(
        req["method"], req["path"], headers=headers,
        app=_RUNTIME["app"], payload=_runtime_payload(req.get("body")),
        loop=loop)
    resp = await _RUNTIME["app"]._handle(mr)
    if isinstance(resp, web.WebSocketResponse):
        # /ws 已在 handle_request 顶部拦＝此臂＝路由册漂移防御＝折 502 具名
        # （不可把未握手 ws 藏进 fixed＝缺位不猜）
        return {"kind": "fixed", "status": 502, "headers": {},
                "body": b'{"error": "runtime_ws_route_drift"}'}
    hdrs = {}
    for k, v in resp.headers.items():
        lk = k.lower()
        if lk in ("transfer-encoding", "connection", "keep-alive", "upgrade",
                  "content-length"):
            continue
        if lk in hdrs:
            hdrs[lk] = hdrs[lk] + ", " + v
        else:
            hdrs[lk] = v
    body = resp.body if isinstance(resp, web.Response) else b""
    return {"kind": "fixed", "status": int(resp.status),
            "headers": hdrs, "body": body or b""}


def handle_request(req):
    """内核分发门面（S-1 门实体 handler 键＝一参 callable(req)->resp）.

    同步调用自内核工作线程＝run_coroutine_threadsafe 交环＝.result() 等待
    （超时沿内核 relay 律 1800s）；异常面永不 raise＝两形制分折（R-2 分形制
    ＝TK-UNIGW-LEGFAC-20261215-1 裁定二）＝HTTPException（route-miss 404／
    405 族＝客户端契约错误面）折自身 status 具名 code（闭集两值
    route_not_registered／http_error_<status>），其余异常＝502 具名
    runtime_handler_failed fixed（对位 _door_forward 502 语义＝default-deny
    不放宽）。ws 升级判定＝申报闭集内 /ws
    面值精确路径＋GET＝upgrade 臂（clientId query 自 path 解析＝partial 补进
    session＝内核完成 101 后交裸套接字）。
    """
    try:
        path = req.get("path") or ""
        gpath = path.split("?", 1)[0]
        # TERMDOM 刀一＝ws 升级判定随命名域滚＝/comfy/ws 新面值＋/ws 裸路径
        # 对位（申报闭集内面值精确路径律＝剥前缀腿复用＝语义零变）
        if req.get("method") == "GET" and gpath in ("/ws", "/comfy/ws"):
            from urllib.parse import urlparse, parse_qs
            qs = parse_qs(urlparse(path).query)
            cid = (qs.get("clientId") or [None])[0]
            return {"kind": "upgrade",
                    "session": functools.partial(_runtime_ws_session,
                                                 client_id=cid)}
        fut = asyncio.run_coroutine_threadsafe(_runtime_fixed_async(req), LOOP)
        return fut.result(timeout=1800)
    except web.HTTPException as he:
        # R-2 分形制（TK-UNIGW-LEGFAC-20261215-1 裁定二）＝route-miss 系
        # HTTPNotFound／405 族＝aiohttp 本征返回（runner.setup 后 middlewares
        # 在岗＝auth 401 腿已在其位干净应答＝能穿到本臂的 HTTPException 必是
        # 路由面错误）。HTTPException 本身是 Response＝折自身 status 具名
        # fixed＝契约外路径不再被 502 兜底臂吞＝可诊断性沿 default-deny 律。
        # 具名 code 闭集两值＝route_not_registered（404）／http_error_<status>
        # （其余 HTTPException 按 exc.status 透传归因）；三段体沿 _key_denial
        # 同款形制。print 行与 502 臂同规格（控制台可见面沿 WINCONSOLE 现状）。
        code = ("route_not_registered" if he.status == 404
                else "http_error_%d" % he.status)
        print("[facade] runtime route error: %s %s"
              % (code, str(he)[:200]), flush=True)
        return {"kind": "fixed", "status": int(he.status), "headers": {},
                "body": json.dumps(
                    {"error": {"message": "route not registered"
                                     if he.status == 404
                                     else "http error %d" % he.status,
                               "type": "route_error",
                               "code": code}
                     }).encode()}
    except Exception as exc:
        print("[facade] runtime handler failed: %s: %s"
              % (type(exc).__name__, str(exc)[:200]), flush=True)
        return {"kind": "fixed", "status": 502, "headers": {},
                "body": json.dumps(
                    {"error": {"message": "runtime handler failed",
                               "type": "runtime_error",
                               "code": "runtime_handler_failed"}
                     }).encode()}


def main():
    global LOOP, _SERVE_HOST, _SERVE_PORT, _REPORT_ROLE
    if "--fp" in sys.argv:
        # offline tool leg — vendor 单源（TK-KEYAUTH-20261211）：语义逐字同款（the collector_proxy --fp precedent, verbatim
        # semantics）: print the 8-hex fingerprint of a key to fill
        # .work/facade_keys.json; the raw key stays on the process
        # argument face only — zero logging, zero ledger write.
        _keyauth.fp_tool_leg(sys.argv)
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8188)
    ap.add_argument("--host", default="0.0.0.0",
                    help="bind address: 0.0.0.0 = LAN door, 127.0.0.1 = local only")
    ap.add_argument("--role", default=None,
                    help="machine role tier name for /facade/report "
                         "(J-3 甲: launch arg or profile value, "
                         "no source -> key absent)")
    args = ap.parse_args()
    _SERVE_PORT = args.port
    _SERVE_HOST = args.host
    _REPORT_ROLE = args.role

    # T1 装载挂点（票 §二-3）＝启动段挂 load_declaration()：fail-open＝申报
    # 缺位/拒收→_DECL None→现腿照跑＝天然回退面＋漂移 print-once（装载器内
    # 载）。夹具面（不走 main）零装载＝_DECL None＝回退面在岗＝报文零变。
    _declaration_refresh()

    threading.Thread(target=worker, daemon=True).start()

    app = _build_app()

    LOOP = asyncio.new_event_loop()
    print("[facade] standalone serve socket %d bind %s -> A=%s (D) B=%s (T,V)"
          "  (独立启动形制＝申报不启用＝现场终态走内核 runtime＝零监听)"
          % (_SERVE_PORT, _SERVE_HOST, A_URL, B_URL), flush=True)

    # blade 4-A b): web.run_app -> AppRunner + explicit TCPSite set. The main
    # door keeps --host/--port semantics exactly; profile doors are extra
    # sites opened/closed by the single patrol task. The loop below mirrors
    # aiohttp's own _run_app (setup -> sites -> sleep forever in 1h
    # intervals -> cleanup), so Ctrl-C behaviour stays the same shape.
    global _RUNNER
    _RUNNER = AppRunner(app, handle_signals=True)

    async def _serve_forever():
        patrol = None
        bridge = None
        try:
            await _RUNNER.setup()
            await TCPSite(_RUNNER, _SERVE_HOST, _SERVE_PORT).start()
            patrol = asyncio.ensure_future(_door_patrol(app))
            bridge = asyncio.ensure_future(_bridge_supervisor(app))
            while True:
                await asyncio.sleep(3600)
        finally:
            if patrol is not None:
                patrol.cancel()
            if bridge is not None:
                bridge.cancel()
            await _RUNNER.cleanup()

    try:
        asyncio.set_event_loop(LOOP)
        LOOP.run_until_complete(_serve_forever())
    except KeyboardInterrupt:
        pass
    finally:
        pending = [t for t in asyncio.all_tasks(LOOP) if not t.done()]
        for t in pending:
            t.cancel()
        if pending:
            LOOP.run_until_complete(
                asyncio.gather(*pending, return_exceptions=True))
        LOOP.run_until_complete(LOOP.shutdown_asyncgens())
        LOOP.close()
        _RUNNER = None


if __name__ == "__main__":
    main()
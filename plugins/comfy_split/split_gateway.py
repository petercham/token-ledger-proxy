# -*- coding: utf-8 -*-
"""split_gateway.py - the standing ComfyUI split gateway (rev17c).

Virtual port 8188 (standard ComfyUI port) is the ONLY outward door (federation law: the real segment
hosts bind loopback and stay LAN-invisible). A client posts a full H3 graph to
/prompt exactly like it would to a single instance; the gateway splits a known
template graph deterministically into T -> D -> V, dispatching to the hosts
registered in gateway_profile.json (A = D @ 1101, B = T+V @ 2001), bridging
through the official Save/Load latent + conditioning cache nodes on disk.
Unknown graphs fall back: the whole graph is passed through to host A, so the
the gateway never loses functionality it cannot segment.

HTTP surface (post-and-poll clients):
  POST /prompt   {"prompt": graph, "client_id": ...} -> {"prompt_id": uuid}
  GET  /history  / GET /history/{pid}   GET /queue
  GET  /view?... proxied to the V host   GET /object_info /system_stats -> A
  POST /free /interrupt  broadcast to both hosts
  GET  /comfy/status     diagnostics
  GET  /ws?clientId=     native-family events forwarded verbatim with the
                         prompt_id remap only (rev-WSEQUIV＝作者裁 12-20
                         18:46 等价律＝帧族全集＝status/execution_start/
                         executing/progress/executed/execution_cached/
                         execution_interrupted/execution_error/
                         execution_success＋未知帧型默认前转＋二进制
                         preview 帧 opcode 2 同腿执行窗相关原字节透传
                         （rev-PREVIEW TK-DEF-PREVIEW-20261221-1）；任务级
                         start/success/error 由网关合成各恰一枚)

One job at a time (serial lane). B is model-freed between T and V (pipe3
policy). Cache bridges live in .work/facade_cache, cleaned after a job.
Single instance: service_guard marker 43179 + port 8188.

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
import copy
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
# rev-REGCONSUME（TK-UNIGW-REGCONSUME-20261217-1 刀一 §②-1）＝实例侧注册表直读腿
# （单一读腿＝注册数据唯一消费入口＝NAS 换载体只动该一枚件）＝文件直读
# models.yaml ∪ models.local.yaml＋(mtime_ns,size) 守卫装载器（装载器族同形制）＝
# 不转存不转义（HR-20261217-REGISTRY-CONSUME 裁文）。路径值源＝申报段 registry_paths
# 节（码面零路径字面＝缺位具名拒 registry_path_unset）。
import registry_face as _registry_face  # noqa: E402
_DECL = None                # 当装申报面（None＝申报面缺位＝回退面在岗）


# T3 容器面域字面→申报回读（切缝④）：报文面值字面只居申报件 face_values 节；
# 本字典＝申报缺位/面值不咬合时的回退腿＝报文字节等价硬闸（不咬合＝现值照登
# ＝J5 判据构造性成立）。J4-d grep 面＝T3 枚举四枚函数段（随修注① 黄③乙案
# scope 定形），本回退腿居该 grep 面外＝白纸登记（面值名分归申报件）。
_DECL_FACE_DEFAULTS = {"engine": "comfyui", "domain_value": "comfy",
                       # rev-TERMDOM 刀二＝facade_kind 面值随滚（与申报件
                       # face_values 同值＝字节对等硬闸构造性保持＝键名沿册）
                       "facade_kind": "comfyui-split",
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
# TK-MAINT-HOST-NAME-TERMINOLOGY-20261224-1 段别名面注：D_URL/T_URL/V_URL
# 按段别命名（D=DiT 主生成段 1101、T=TE 段 2001、V=VAE 段 3001）；旧
# 双字母名面退役。T/V 腿分段落点仍由档案声明驱动（_aux_pick 按
# services 判定）；其余消费点（h_view / h_object_info / h_system_stats /
# h_free / h_interrupt / run_passthrough / 启动横幅 / _profile_apply
# 重绑腿）随段别名面同步改写。
D_URL = _URLS.get("D", "http://127.0.0.1:1101")
T_URL = _URLS.get("T", "http://127.0.0.1:2001")
V_URL = _URLS.get("V", "http://127.0.0.1:3001")
# ---------------------------------------------------------------------------
# 统一归因打印规范（2026-12-23 立＝见 docs/observability-attribution.md）
# 所有网关归因行经 emit() 单点发出，强制三件事：flush=True（防缓冲乱序/滞后）、
# 节流键（同键窗内至多一行，防刷屏）、可选 source（method/path/IP/指纹等来源
# 事实，缺位不猜）。无 source 的旧 print 不受影响（只加不改），新归因一律走
# emit。应答字节零触——emit 只写 stdout。
# ---------------------------------------------------------------------------
_EMIT_LAST = {}


def emit(tag, msg, *, source=None, throttle_s=60.0):
    """统一归因行：print(flush=True) + 可选节流。tag 形如 '[gateway] route'。
    节流键＝(tag, msg, source)；首次必打，窗内同键压制。"""
    key = (tag, msg, source)
    now = time.time()
    if throttle_s and now - _EMIT_LAST.get(key, 0.0) < throttle_s:
        return
    _EMIT_LAST[key] = now
    if source:
        print("%s %s | source=%s" % (tag, msg, source), flush=True)
    else:
        print("%s %s" % (tag, msg), flush=True)


_PROF_CACHE = None    # (path, (mtime_ns, size), prof|None, drifts|None) —
                      # one atomic rebind (TK-ARCH-20261202-2 注②: the 4th
                      # slot carries the degraded-face drifts summary;
                      # slot number itself is NOT a guard assertion face —
                      # "降格态可反查" is what the guard suite pins)
_REJECT_STAMP = None  # (path, guard, msg) of the last rejected read, print-once
_DEGRADE_STAMP = None  # (path, guard, drifts-tuple) print-once family (TK-ARCH-20261202-2)


def _profile_apply(prof):
    global _PROF, _URLS, _HOSTS, D_URL, T_URL, V_URL
    _PROF = prof
    _URLS = {h["name"]: h["url"] for h in prof.get("hosts", [])}
    if prof.get("hosts"):
        _HOSTS = list(prof["hosts"])
    D_URL = _URLS.get("D", D_URL)
    T_URL = _URLS.get("T", T_URL)
    V_URL = _URLS.get("V", V_URL)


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
        print("[gateway] profile events ledger write failed: %s" % exc,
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
                print("[gateway] profile unavailable, fallback shape:", exc,
                      flush=True)
            else:
                print("[gateway] profile reload rejected %s: %s -- keeping the "
                      "previous profile" % (path, msg), flush=True)
            _REJECT_STAMP = stamp
        _PROF_CACHE = (path, guard, None, None)
        return
    _REJECT_STAMP = None
    if drifts:
        dstamp = (path, guard, tuple(drifts))
        if _DEGRADE_STAMP != dstamp:
            print("[gateway] profile face degraded %s: %s -- routing face "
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
    _HOSTS = [{"name": "D", "url": D_URL, "services": ["D"]},
              {"name": "T", "url": T_URL, "services": ["T"]},
              {"name": "V", "url": V_URL, "services": ["V"]}]

# rev17d: the gateway is the ONLY LAN door; segments stay loopback.
_SERVE_HOST = "0.0.0.0"
_SERVE_PORT = 8188

from cond_split import (build_t, build_dv, resolve_split_anchors,  # noqa: E402
                        vae_backfill_closure, _t_member_ids)  # TK-D-4 strip 腿回填豁免复用件
from split_graphs import (build_b, DECODE_SIDE,  # noqa: E402
                          v_dedicated_declares, resolve_cut_sampler)
import split_rules  # TK-F-20261126-3 S2：运行面拆分规则自洽件（gateway 内·零技能包依赖）
import safety_lines  # TK-RAM-20261201-32：资源安全线配置单装载器＋RAM 准入闸

# TK-RAM-20261201-32 装载面 fail closed 铁律：网关插件启动即装载校验，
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
# rev-EXTENUM（TK-OPS-EXTENUM-20261220-1＝产出物透传律·ADR §一-3 合法最小
# 选择器判据）＝链内 V 段完成判定唯一选择输入＝网关构造面具名键：存视频
# 节点号居 build_b keep 集构造事实（split_graphs keep 含 92/950＋DECODE_SIDE
# 含 92＝网关自己保留的模板锚点，同 CACHE_NODE=9001 注入事实同源形制）。
# 零宿主类型知识（零扩展名、零 MIME、零类名）；对外坐标面＝整包 verbatim
# 透传面，本键只辖「链内收没收到」判定、永不入出包键位合成。
H3_SAVE_VIDEO_NODE = "92"


class Job:
    def __init__(self, pid, kind, graph, client_id=None, key=None, fp=None):
        self.pid = pid
        self.kind = kind          # "split" | "passthrough"
        self.graph = graph
        # TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1 刀 B＝构造时冻结原始图
        # 快照：history_entry 只读本字段，执行面 self.graph 与提交入口原对象
        # 后续任何突变不污染回显。冻结点在构造内（_size_semantics_apply
        # 之后）＝与现役回显物语义一致，本刀不改回显内容只加隔离。
        self.graph_frozen = copy.deepcopy(graph)
        self.state = "queued"     # queued / running / done / error
        self.phase = ""
        self.t0 = time.time()
        self.t_end = None
        self.outputs = {}
        self.error = None
        # F1-D internals (§三 d + user ruling 2026-11-25 12:1x port-is-
        # routing law). Internal-only keys: none of them ever enters a WS
        # frame, /history or /queue payload (V-d consumer-face closure;
        # /comfy/status diagnostics face stays the only face that reads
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
        # rev-WSEQUIV（TK-OPS-WSEQUIV-20261220-1 E2）＝带缓存与单调钳制水印
        # 两随体属性随投影面整机退场不留双形（律源＝作者裁 2026-12-20 18:46
        # ＝WSEQUIV 等价律＝progress 逐段原生直透＝网关不再合成不再钳制）。
        # TK-RAM-20261201-33 乙域·腿登记表（设计 §3.1）：每枚 _submit 成功后
        # append 一行 (seg, url)＝恰六处提交点各一枚（T/D/V/A/B/full＝提交点
        # 段身份词汇，与 _seg_register 并发闸名册记法刻意分离——A 腿闸册记
        # "D"、B 腿闸册记 "V"，本表只认提交点面值）。只增不清：成功段不出册，
        # 已成功腿在后续失败时回收＝no-op 合法入账。提交拒/闸拒＝提交前败＝
        # 天然不入册（legs 空＝回收零动作）。内部面：零入 WS/history/queue
        # 报文（V-d 消费面闭包沿册）。
        self.legs = []

    def history_entry(self):
        entry = {
            "prompt": [self.pid, "gateway", self.graph_frozen, {}, ""],
            "outputs": self.outputs,
            "status": {
                "status_str": {"done": "success", "error": "error"}.get(
                    self.state, None),
                "completed": self.state in ("done", "error"),
            },
        }
        # rev-VISQUERY（TK-DEF-VISQUERY-20261219-1 乙案＝J-1 落裁）＝已 close
        # 任务经既有出包形制补具名终态 stub＝外层只加 `close` 一键＝既有三键
        # （prompt/outputs/status）逐字段零变（契约加键沿超集律零滚版＝
        # INTK-0115 先例）；未 close 态＝stub None＝键不出现（缺位不猜）。
        stub = _named_close_stub(self)
        if stub is not None:
            entry["close"] = stub
        return entry


def _named_close_stub(job):
    """rev-VISQUERY（TK-DEF-VISQUERY-20261219-1 修票① b 案落字）＝读侧具名
    纯函数（由查询面出包腿 history_entry/h_history 调用；写侧零挂标＝
    `_lane_worker` 全体函数体一行不触＝整函数哈希钉 19ffb017 沿册）。
    已 close（done/error）任务出具名终态 stub：outcome＝state 翻面值直取；
    arm＝闭集两枚·legs 单字段派生律（修票② c 案裁死）＝legs 空 ⇔
    submit_rejected（提交前败族）／legs 非空 ⇔ execution_error（执行窗内
    败族＝_wait 非 success＋总预算耗尽＋其余任务级 raise 同型并一枚）＝
    只读 job.legs/state/error 三既有属性＝禁读异常对象做语义分支
    （_post_failure_unload 禁读异常文本律沿册）。
    零外露律＝error 摘要走 url 记号剔除＋截断＝宿主 url/vport/端口身份
    零入包（沿 EXPVIZ 零 vport 身份律）；key/fp 身份对零新增（V-d 消费面
    闭包沿册）。语义域如实＝两枚表达「是否进过执行窗＋收口族」非逐腿
    归因（票面修票②三则白纸沿册）。口径＝本腿只补我方查询面终态可辨识
    面＝不承诺 A 侧行为（A 侧消费/派生面成对性＝另账）。"""
    if job.state not in ("done", "error"):
        return None
    stub = {"outcome": job.state}
    if job.state == "error":
        stub["arm"] = "execution_error" if job.legs else "submit_rejected"
        # error 摘要＝job.error 既有属性（收口位 str(exc)[:500]）走机械
        # 记号剔除（含 :// 的宿主 url 记号整枚换 [host]＝零语义分支＝输出
        # 卫生腿）＋二次截断＝V-f 零 vport/宿主身份格判据面对象。
        err = " ".join(t if "://" not in t else "[host]"
                       for t in (job.error or "").split())
        stub["error"] = err[:200]
    return stub


JOBS = {}
QUEUE = deque()
QLOCK = threading.Lock()
# F1-D (§三 d): the ONE connection pool gains a client key — ws -> clientId
# (None = the connection asked for no attribution and keeps the whole-
# broadcast shape of the pre-F1-D face). No second pool (复用清单·禁第二连接池).
WS_CLIENTS = {}
LOOP = None  # asyncio loop, set in main
# F1-D segment registry: upstream prompt_id -> (job, "T"|"D"|"V"|"full")
# (rev-WSEQUIV＝自然键闭集扩 "full" 一枚＝run_passthrough 补登记＝passthrough
# 任务桥面失明修复＝与 _LEG_RECOVERY full 行同词汇). Written
# by lane threads at submit, read by the per-host WS bridge on the loop;
# plain GIL-safe dict (last-write-wins discipline of the _PROF_CACHE family).
SEG_JOBS = {}
# resident self-ledger (TK-F-20261125-6 S1 a hot-set self-ledger law,
# expanded by TK-MAINT-RESIDENT-ADMISSION-20261225-1 §三): host_url
# (_port_of-normalized port) -> {names, ts, pid} of that host's LAST
# SUCCESSFUL submit (all legs: A/B/T/D/V/full, written at the _wait
# success-return point only). The gateway is itself the party that
# submits every segment, so this is a certain fact on the gateway's own
# task ledger — no observation, no inference, no VRAM diff. Process
# memory only: a gateway restart zeroes it naturally (V14 guarded-face
# precedent); host restart voids the entry by PID fingerprint
# (_hot_lookup). Consumers: _resident_observe (attribution only — VRAM
# admission leg retired, TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1:
# ledger no longer gates admission, any hit shape admits) and the RAM
# admission /free decision in _pre_submit_calibrate (same-weight hit
# skips /free; different-weight hit consumes the flag with one empty
# prompt). No entry / stale fingerprint: the RAM leg keeps its
# flag-only /free + sleep recheck form.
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


def _hot_register(host_url, dg, internal):
    """Resident-ledger write at a segment's execution-success point
    (_wait success return only — a failed segment may already have
    loaded weights = over-report = lower-bound break, so only the
    success return writes). Whole-entry replace for this host_url
    (one success one write = only the last submit kept).
    `internal` = this gateway's own per-job cache names, removed by
    identity comparison (QA 签 D-1 甲案: they hit the suffix set but
    are per-job artifacts, not resident weights — registering them
    would inflate). Identity face = `_weights_extract` (single
    extraction source shared with the registry/gauge legs; kind narrow
    face stays attribution-only, absent kind is never guessed).
    Host fingerprint = the PID listening on the host port at write
    time; a missing fingerprint means no entry is created (缺指纹不建账).
    Registration leg must never become a second failure source: the
    whole write is swallowed with a named attribution line.
    """
    try:
        port = _port_of(host_url)
        if not port:
            return
        pid = safety_lines._pid_listening_on(port)
        if pid is None:
            return
        names = [n for n in _weights_extract(dg) if n not in internal]
        _HOT[host_url] = {"names": names, "ts": int(time.time()),
                          "pid": pid}
    except Exception as exc:
        print("[gateway] resident ledger write failed (%s): %s"
              % (host_url, exc), flush=True)


def _hot_clear_by_url(upstream):
    """Unload observation leg (§三 c, 边界② 下界性质守恒): an unload that
    reaches an instance through a live door zeroes that host_url's
    resident-ledger entry (键换位后按 upstream 直清·_port_of 归一对键).
    Path-face match only — zero body parsing, zero rewriting (纯透传律)."""
    if _port_of(upstream):
        _HOT.pop(upstream, None)


# ---------------------------------------------------------------------------
# weights family ledger face (TK-ARCH-20261202-2 域乙 — user rulings
# 08:40/08:53/08:55 + 追加裁定五/六/七, D-20261202 链侧真源).
# The family ledger (族册) = the high-frequency declaration plane (weights
# change monthly; the routing topology is a hardware function and stays
# frozen). Truth source = git-tracked
# plugins/comfy_split/mmd_weights.yaml, loaded through env.WEIGHTS_PATH
# (GATEWAY_WEIGHTS env first -> HERE default,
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
# stays shut for weight-bearing submissions (拒准入不拒启动 — the gateway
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
_WEIGHTS_OBSERVE_STAMP = None  # rev-REGCONSUME 刀二＝族册观察臂 print-once stamp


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
            print("[gateway] weights ledger rejected %s: %s" % (path, why),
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


def _family_book_gate(graph, prompt_ext, observe=False):
    """族册判定腿（rev-REGCONSUME 刀二＝原 `_weights_gate` 判定本体随名平移＝
    面值/拒形逐字零动＝S 系/G 系拒因钉零翻红；派发面见新 `_weights_gate`）。
    observe=True＝观察拍（票 §②-2＝族册现腿在分段模下降格为文件准入观察面＝
    能力真源退役＝PRDDOC 条目33 两闸合一读注册表）＝判定形制照跑照返，账行
    事件名换 observe_family_book* 前缀（未拒发＝submit_reject_* 词汇归属诚实
    分立＝回执观察项在册；族册文件本体观察一拍后 OPS 薄票退役沿票边界白纸）。

    Intake admission gate (family book = file dimension). Returns None = pass,
    or a (status, body) refusal pair (observe 拍返回的拒形由派发侧只归因不入拒).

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
    global _WEIGHTS_ABSENT_STAMP, _WEIGHTS_OBSERVE_STAMP
    names = _weights_extract(graph)
    if not names:
        return None
    cache = _weights_load()
    if cache[3] is not None:
        # cold/unusable ledger face (absent / unreadable / shape rejected)
        ev = ("observe_family_book_manifest" if observe
              else "submit_reject_weights_manifest")
        stamp = (cache[0], cache[3])
        held = (_WEIGHTS_OBSERVE_STAMP if observe else _WEIGHTS_ABSENT_STAMP)
        if held != stamp:
            _profile_events_write({
                "ts": int(time.time()),
                "event": ev,
                "path": cache[0], "why": cache[3],
                "unlock_ref": "weights_register"})
            if observe:
                _WEIGHTS_OBSERVE_STAMP = stamp
            else:
                _WEIGHTS_ABSENT_STAMP = stamp
        return 403, {"error": "weights_manifest_missing",
                     "unlock_ref": "weights_register"}
    registered = {e["file"] for e in (cache[2].get("weights") or [])}
    missing = [n for n in names if n not in registered]
    if missing:
        _profile_events_write({
            "ts": int(time.time()),
            "event": "observe_family_book" if observe
            else "submit_reject_weights",
            "prompt_ext": prompt_ext, "weights": missing,
            "unlock_ref": "weights_register"})
        return 403, {"error": "weights_not_registered",
                     "weights": missing,
                     "unlock_ref": "weights_register"}
    return None


# ---------------------------------------------------------------------------
# rev-REGCONSUME（TK-UNIGW-REGCONSUME-20261217-1）＝注册表直消费三腿：
#   刀一＝① 语义提交渲染腿 h_generate（注册名→读腿取图/bindings/defaults/params
#     →渲染整图→进既有受理链）＋② 词汇贯通（查询面注册语义节＝capabilities/
#     aliases 逐字节原样＝AC-4 零翻译硬闸）＋③ 计量行注册名维度（family 段别
#     词汇零改＝两维分立互不翻译＝条目30）；
#   刀二＝分段模（split_switch=True）能力准入闸源归一＝提交面注册语义闸改读读腿
#     （册外名/册外工作流＝具名拒 not_in_registry）；族册 _weights_gate 现腿在
#     分段模下降格为文件准入观察面（能力真源退役＝HR-SPLITSWITCH 迁移路径在册
#     ＝拒放语义仍逐字节现值不动＝防既有 S 系/G 系拒因钉翻红＝如实登记回执）；
#     直投基线模（False）全闸旁路＝SWITCHCTRL 票语义零动。
# 硬闸面：h_prompt 现腿字节零动（禁动面白纸＝AC-5 零回归）；族册 mmd_weights.yaml
# 不吸收注册数据（不转存）；查询面禁另立第二套在册回显（本票＝形制真源持有者
# ＝产品席联动①点名）。
# ---------------------------------------------------------------------------

_REG_FACE = None   # (guard, face|None, why) — 注册面权重集守卫缓存（族四槽形制）


def _weights_gate(graph, prompt_ext):
    """rev-REGCONSUME 刀二＝准入闸派发位（闸源归一＝PRDDOC 条目33/AC-8）＝
    h_prompt/`_intake_submit` 两提交路调用名零改＝挂点位零动（h_prompt 现腿
    字节零动＝禁动面白纸）。    双模派发：
      · 直投基线模（split_switch=False）＝全闸旁路返 None＝册外权重/工作流验证
        需求在此模内合法化（条目33 白纸·语义反转后 False＝不分段跑串行基线
        整图直投 D 段宿主）＝SWITCHCTRL 票语义零动（该票「本票不预动准入
        语义」注记的兑现位＝本票）；
      · 分段模（True）＝能力准入闸源归一＝判定读注册表（`_registry_gate`＝
        提交图权重枚 ⊆ 注册面权重集，册外＝403 具名拒 not_in_registry）；
        族册腿同拍跑观察臂（observe=True＝判定照跑不入拒＝文件准入观察面归因
        账行 observe_family_book*＝票 §②-2 降格语义＝拒放词汇归属诚实分立）。
    两闸互不复制数据＝族册不吸收注册数据/注册面不落我方册（AC-3 不转存硬闸＝
    两路 grep 数据源互不包含＝AC-6 现段直证面）。"""
    if not _split_switch_face():
        return None                     # 直投基线模＝全闸旁路（SWITCHCTRL 语义零动）
    rej = _registry_gate(graph, prompt_ext)
    _family_book_gate(graph, prompt_ext, observe=True)   # 观察拍＝只归因不入拒
    return rej


def _registry_weight_face():
    """刀二＝注册面权重集（分段模能力准入闸的判定源＝读腿→各在册条目配套
    workflow 图→宽口径提权重枚＝「RoundAbout 在册条目＋配套 workflow 图」口径
    的机器面真值·含 device_weights 本机覆盖后的实际枚名）。

    守卫缓存＝(guard, face|None, why)：guard＝读腿装载守卫值（models.yaml/
    models.local.yaml mtime_ns+size 元组）＝命中零 stat 零提枚（热改下一守卫拍
    换generation＝P-2 秒级机制面同款）；模板文件本体漂移＝语义级兜底（AC-1
    同图一致）＋族册观察面照拍不失明（如实登记回执观察项）。
    读腿不可用＝(None, why)＝具名缺位（分段模 fail-closed＝沿追加裁定五形制）。"""
    global _REG_FACE
    guard, state, why = _registry_face.registry_load()
    if state is None:
        return None, (why or "registry_path_unset")
    if _REG_FACE is not None and _REG_FACE[0] == guard:
        return _REG_FACE[1], _REG_FACE[2]
    face, wwhy = set(), None
    skips = []
    for inst_name, inst in state["instances"].items():
        for name, cfg in inst["entries"].items():
            try:
                tpl = _registry_face.template_for(inst["base"], cfg["workflow"])
            except Exception as exc:
                # 逐条目臂＝该条目模板缺位/坏形＝不入册（该名下提交由渲染腿
                # 具名拒）＝其余条目照集＝不连坐整面（「取到就能用、取不到
                # 就拒放」逐条目落点＝票三问③）；一行归因不刷屏（print-once
                # 由 _REG_FACE 换代天然限频＝同守卫拍零重算）
                print("[gateway] registry weight face entry skipped %s: %s"
                      % (name, str(exc)[:160]), flush=True)
                skips.append((inst_name, name, str(exc)))
                continue
            face |= set(_weights_extract(tpl))
    if not face:
        wwhy = "registry weight face empty (no consumable entry templates)"
    _registry_face.note_template_rejections(skips)
    _REG_FACE = (guard, face, wwhy)
    if wwhy:
        print("[gateway] registry weight face degraded: %s" % wwhy, flush=True)
    return face, wwhy


def _registry_load_state():
    """四值装载态（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 S-7／
    裁定 §4.2）：ok｜degraded｜last_good_kept｜unavailable。
    ok 定义：registry_load() state 在岗 ∧ why 为空 ∧ effective_from ==
    "file"（why 空即非保旧）∧ last_rejections() 零拒因（装载层结构拒
    与消费层逐条模板 skip 皆空）；degraded：state 在岗但逐条 skip 或
    权重面空（why/wwhy 层降级）；last_good_kept：why 含 last-good；
    unavailable：state is None（含申报段缺位）。"""
    _guard, state, why = _registry_face.registry_load()
    return _registry_status_load_state(state, why)


def _registry_403_body(fwhy):
    """完整 403 码表映射（裁定 §5.2·_registry_gate 与 _registry_h_generate
    共用单一映射函数·禁两路分叉）：申报侧四因 → 主码
    registry_path_unset（族码兼容）＋ detail 载 declared_paths_ex()
    细归因；全部实例 models.yaml 缺位 → registry_file_absent；YAML
    解析失败/顶层非 mapping/local 非 mapping → registry_parse_failed；
    条目结构坏形/整份拒/last-good 保旧 → registry_load_rejected；
    消费层逐条模板 skip/权重面空 → registry_degraded。"""
    _paths, code, detail = _registry_face.declared_paths_ex()
    if _paths is None or not _paths:
        return {"error": "registry_path_unset",
                "detail": (detail or code or "")[:240],
                "unlock_ref": "registry_path_declare"}
    w = fwhy or ""
    if "last-good" in w:
        # last-good 保旧（含 absent 保旧）→ 整份拒/last-good 保旧主码
        return {"error": "registry_load_rejected", "detail": w[:240],
                "unlock_ref": "registry_register"}
    if w == "absent" or ("absent" in w and "shape/parse" not in w):
        return {"error": "registry_file_absent", "detail": w[:240],
                "unlock_ref": "registry_register"}
    if "shape/parse rejected" in w:
        if "read/parse failed" in w or "top-level must be a mapping" in w \
                or "must be a mapping" in w or "no models defined" in w:
            return {"error": "registry_parse_failed", "detail": w[:240],
                    "unlock_ref": "registry_register"}
        return {"error": "registry_load_rejected", "detail": w[:240],
                "unlock_ref": "registry_register"}
    if fwhy:
        return {"error": "registry_load_rejected", "detail": w[:240],
                "unlock_ref": "registry_register"}
    return {"error": "registry_path_unset",
            "unlock_ref": "registry_path_declare"}


def _registry_gate(graph, prompt_ext):
    """刀二＝分段模能力准入闸（源归一＝读注册表·PRDDOC 条目33/AC-8）＝挂在
    _weights_gate 判定源位（h_prompt 现腿字节零动＝禁动面白纸不破＝AC-5 零回归
    构造性成立）。

    判定闭集＝提交图提取的权重枚 ⊆ 注册面权重集；任一 miss＝403 具名拒放
    error=not_in_registry（＋missing 逐枚可反查＝拒放回执词汇原样）。
    读腿缺位＝403 具名 registry_path_unset（禁猜路径＝分段模 fail-closed＝
    沿追加裁定五「拒准入不拒启动」形制）；读腿装载降级（load_state !=
    "ok"）＝403 具名码按完整码表透传 fwhy（degraded/last_good_kept/
    unavailable 皆不放行）。
    零提取枚＝无权重载荷＝放行沿现律（修订注A⑤(b) 写死语义零变＝零新语义）。
    计量拒发行 reason 直取拒体 error 面值＝单源律沿制。"""
    names = _weights_extract(graph)
    if not names:
        return None
    face, fwhy = _registry_weight_face()
    if face is None:
        # 读腿不可用＝按完整 403 码表透传 fwhy（裁定 §5.2），不再折叠
        # registry_path_unset（仅申报侧四因保留该主码·detail 载细归因）
        return 403, _registry_403_body(fwhy)
    if _registry_load_state() != "ok":
        # 降级面 fail-closed：逐条模板 skip（degraded）/权重面空（wwhy）/
        # last-good 保旧＝一律拒发（逐条 skip 只保好条目可见性与具名
        # 定位，不放行降级面＝裁定 §4.2 安全线）
        detail = ""
        if fwhy:
            detail = fwhy[:240]
        elif _registry_face.last_rejections():
            detail = "; ".join(
                "%s/%s: %s" % (r.get("instance"), r.get("name"),
                               r.get("reason"))
                for r in _registry_face.last_rejections()[:4])[:240]
        return 403, {"error": "registry_degraded", "detail": detail,
                     "unlock_ref": "registry_register"}
    missing = [n for n in names if n not in face]
    if missing:
        _profile_events_write({
            "ts": int(time.time()), "event": "submit_reject_not_in_registry",
            "prompt_ext": prompt_ext, "weights": missing,
            "unlock_ref": "registry_register"})
        return 403, {"error": "not_in_registry", "weights": missing,
                     "unlock_ref": "registry_register"}
    return None


def _registry_entry_or_none(name):
    """读腿回读封装＝命中→(instance, base, reg_name, entry, shared, vram_gb)
    缺位→(None, why)。why ∈ {registry_path_unset, absent, shape/parse...}."""
    hit = _registry_face.resolve_entry(name)
    if hit is None:
        return None, None
    if len(hit) == 2:
        return None, hit[1]
    return hit, None


def _registry_rows():
    """查询面注册语义行（刀一②词汇贯通＝/comfy/ports·/comfy/status 并入现链
    ＝禁另立第二套在册回显＝本票＝形制真源持有者）：逐受管实例逐注册名一行
    {name, aliases, capabilities, mode}＋行级 alias 解析面（原样词汇零翻译）。

    读腿缺位/装载不可用＝整键缺位（缺位不猜不造第三态＝键值两臂随体）＝键值
    缺位＝键不出现；行制＝实例现序×注册名首现序（别名不重复出行＝aliases 段
    承载＝查询面回显与提交面 alias 解析同源＝单一读腿）。"""
    _guard, state, why = _registry_face.registry_load()
    if state is None:
        return None
    rows = []
    for inst_name, inst in state["instances"].items():
        for name, cfg in inst["entries"].items():
            bindings = _registry_face.normalize_bindings(cfg)
            row = {"name": name,
                   "instance": inst_name,
                   "mode": cfg.get("mode") or "image",
                   "capabilities": _registry_face.capabilities_for(cfg, bindings),
                   "aliases": [str(a) for a in (cfg.get("aliases") or [])]}
            rows.append(row)
    return rows


_REF_MEDIA_FAMILIES = ("images", "videos", "audios")


def _references_unsupplied(entry):
    """rev-REFWIRE（TK-DEFECT-REFWIRE-20261217-1 裁定一）＝带参考槽无供给面
    判定（纯件·零 IO）。

    条目 `references` 段（注册面第十一字段＝装载面顶层 dict 形状闸已保形）
    任一媒体族（images/videos/audios）在场非空＝本路零供给面（最小刀阶段＝
    语义提交路既不供给参考图输入、也不剪枝未用槽＝「既不用也不拒」敞口＝
    DEF-LIVE-2 病灶）＝fail-closed 无条件拒放读数。
    空段/空族（references:{} 或 images:[]）＝无参考图载荷＝放行（零误拒＝
    G-W1 非参考族臂）；正刀（供给＋剪枝臂）到场后该码收窄为「本次请求未供」
    臂＝同一码平滑收窄＝消费者侧规避面（换非参考族条目）从码名即可读。"""
    refs = entry.get("references") if isinstance(entry, dict) else None
    if not isinstance(refs, dict):
        return False
    return any(refs.get(fam) for fam in _REF_MEDIA_FAMILIES)


async def _registry_h_generate(request):
    """刀一①语义提交渲染腿＝POST /comfy/generate（P-1 甲案·/comfy 门前缀内＝
    route_prefixes 零扩；h_prompt 零触）＝注册名＋语义参数→读腿取图→渲染整图
    →进既有受理链（拆分判定/准入闸/入栈/计量全复用＝两条提交路共用一套词汇）。

    请求体闭集＝{"model": 注册名（含 aliases 解析＝原样词汇）,
                 "params": {语义参数}, "client_id"?: str, "seed"?: int}
    拒面具名（全部落既有三门族形制＝400 shape_error／403 准入族）：
      · 体形不合→400 bad_generate_body（shape_error 族沿现码三面）；
      · 读腿缺位→403 registry_path_unset（禁猜路径具名）；
      · 册外名→403 not_in_registry（AC-8 面值具名码＝拒因词汇原样）；
      · 带参考槽无供给面→403 references_unsupplied（rev-REFWIRE 裁定一＝
        403 准入族同族同位＝渲染前拒＝不落计量提交行＝词素 references ＝
        真表字段名原样复用＝AC-4 零翻译律兼容）；
      · 图/参数渲染败→500 generate_render_failed（注册条目内容质量归注册表
        维护方＝票三问③「取到就能用、取不到就拒放」＝我方不修条目只具名拒；
        rev-REFWIRE 守卫臂命中 __REF* 占位字面＝ValueError 同落本臂＝零新码）；
      · 权重文件准入照过＝渲染图进 _weights_gate 现腿（注册名在册≠权重放行
        ＝拒因沿用现具名拒词汇 weights_not_registered／weights_manifest_missing
        ＝产品席候裁⑤口径落点）。
    成功→与 h_prompt 同形制回包 {prompt_id,node_id}＋计量提交行带注册名维度
    （reg_name 键＝可寻址性＝family 词汇零改）。"""
    key_id = getattr(request, _KEY_ATTR, None)
    try:
        body = await request.json()
    except Exception:
        return web.json_response(
            {"error": {"message": 'body must be a JSON mapping with "model"',
                       "type": "shape_error", "code": "bad_generate_body"}},
            status=400)
    if not isinstance(body, dict):
        return web.json_response(
            {"error": {"message": 'body must be a JSON mapping with "model"',
                       "type": "shape_error", "code": "bad_generate_body"}},
            status=400)
    name = body.get("model")
    if not (isinstance(name, str) and name.strip()):
        return web.json_response(
            {"error": {"message": 'body closed set requires "model" (non-empty '
                                  'registered name or alias)',
                       "type": "shape_error", "code": "bad_generate_body"}},
            status=400)
    params = body.get("params")
    if params is None:
        params = {}
    if not isinstance(params, dict):
        return web.json_response(
            {"error": {"message": '"params" must be a JSON mapping',
                       "type": "shape_error", "code": "bad_generate_body"}},
            status=400)
    hit, why = _registry_entry_or_none(name)
    if hit is None:
        # 具名臂＝读腿缺位/降级（申报段缺位·文件缺位·解析败·结构坏形·
        # last-good 保旧）按完整 403 码表透传（与 _registry_gate 同一映射
        # 函数·禁两路分叉）；装载面在岗但查询名不在册∪别名 → not_in_registry
        if why:
            body = _registry_403_body(why)
            return web.json_response(
                {"error": {"message": "registered name not consumable: %s"
                           % (why or ""), "type": "admission_error",
                           "code": body["error"]}},
                status=403)
        return web.json_response(
            {"error": {"message": "registered name not consumable: %s" % (why or ""),
                       "type": "admission_error",
                       "code": "not_in_registry"}}, status=403)
    inst_name, base_dir, reg_name, entry, shared, vram_gb = hit
    # rev-REFWIRE 拒放臂（裁定一落点＝注册名命中后、渲染前）＝条目 references
    # 段任一媒体族在场非空 → 403 具名拒 references_unsupplied（403 admission
    # _error 族同族同位＝受理前拒＝不落计量提交行＝not_in_registry 同款零行）
    # ＝「取到就能用、取不到就拒放」在册口径的实施面兑现（DEF-LIVE-2 病灶闭）。
    if _references_unsupplied(entry):
        print("[gateway] generate refused %s (%s) references_unsupplied"
              % (name, reg_name), flush=True)
        return web.json_response(
            {"error": {"message": "registered entry carries reference slots "
                                  "(references images/videos/audios) but this "
                                  "path has no reference supply face",
                       "type": "admission_error",
                       "code": "references_unsupplied"}}, status=403)
    try:
        template = _registry_face.template_for(base_dir, entry["workflow"])
        bindings = _registry_face.normalize_bindings(entry)
        defaults = _registry_face.effective_defaults(entry, shared, vram_gb)
        graph = _registry_face.build_graph(template, bindings, defaults, params)
        # rev-REFWIRE 守卫调用（裁定三·进程内臂＝渲染后进受理链前）＝渲染图
        # 序列化面值含 __REF* 占位字面 → ValueError 落本既有 except 臂＝500
        # generate_render_failed＝零新码（纵深内衬＝拒放刀在岗后真表现路理论
        # 不可达＝禁无守卫裸递的反面落点）
        _registry_face.assert_no_ref_placeholder(graph)
    except Exception as exc:
        print("[gateway] generate render refused %s (%s)" % (name, str(exc)[:200]),
              flush=True)
        return web.json_response(
            {"error": {"message": "workflow render failed for registered name",
                       "type": "gateway_error",
                       "code": "generate_render_failed"}}, status=500)
    # 进既有受理链＝判定/闸/入栈/计量全复用（两条路共用一套词汇与一套编排）。
    cid = body.get("client_id")
    cid = cid if isinstance(cid, str) else None
    return _intake_submit(graph, key_id=key_id, reg_name=reg_name, client_id=cid)


def _intake_submit(graph, key_id=None, reg_name=None, client_id=None):
    """受理链共用段（h_prompt 语义腿复用＝注册名路不复制判定/闸/入栈/计量码段）.

    形制逐字沿 h_prompt 现腿＝shape_gate→双模开关消费腿→_weights_gate 准入闸
    →size 语义窄注入→Job 入栈→计量提交行；差异只两处＝注册名维度随体（计量
    reg_name 键＋print 归因）＝两维分立互不翻译（条目30＝family 词汇零改）。
    注＝本段不改写 h_prompt 本体（禁动面白纸＝其字节零动＝AC-5 零回归真源）＝
    注册名路自带同形制腿＝复用＝复制判定语义不复制 handler。"""
    shape_rej = _shape_gate(graph)
    if shape_rej is not None:
        ext = uuid.uuid4().hex
        print("[gateway] intake refused %s (shape_error: missing_class_type"
              " nodes=%s)" % (ext, ",".join(shape_rej[1]["nodes"])[:200]),
              flush=True)
        _metering_submit_row(graph, ext, None, rej=shape_rej, key_id=key_id,
                             reg_name=reg_name)
        return web.json_response(dict(shape_rej[1], prompt_ext=ext),
                                 status=shape_rej[0])
    if not _split_switch_face():
        kind = "passthrough"
    else:
        kind = split_rules.classify(graph)
    ext = uuid.uuid4().hex
    rej = _weights_gate(graph, ext)
    if rej is not None:
        print("[gateway] intake refused %s (%s: %s)"
              % (ext, rej[1].get("error"),
                 ",".join(rej[1].get("weights", []))[:200]), flush=True)
        _metering_submit_row(graph, ext, kind, rej=rej, key_id=key_id,
                             reg_name=reg_name)
        return web.json_response(rej[1], status=rej[0])
    try:
        _sz = _size_semantics_apply(graph)
        if _sz is not None:
            _sz_inj, _sz_hit, _sz_meter, _sz_why = _sz
            _mw, _mh = _sz_meter.get("width"), _sz_meter.get("height")
            if _sz_hit[1] != _mw or _sz_hit[2] != _mh:
                print("[gateway] size-semantics warn %s (qwen-merged t2i "
                      "injected switch=true; EmptyLatentImage #%s w/h=%s/%s"
                      " vs meter-read %s/%s mismatch)"
                      % (ext, _sz_hit[0], _sz_hit[1], _sz_hit[2], _mw, _mh),
                      flush=True)
    except Exception as exc:
        print("[gateway] size-semantics inject error: %s" % exc, flush=True)
    # 刀二闸源归一臂＝上方 `_weights_gate` 派发位已按双模归一（直投基线模全闸旁路／
    # 分段模闸源＝注册表＝册外权重枚具名拒 not_in_registry＋族册观察拍归因），
    # 注册名在册判定另在 h_generate 前置完成（resolve_entry 命中＝在册）＝
    # 两路共用一套闸派发＝本段零补腿（防双闸＝单源）。
    cid = client_id
    klabel, kfp = key_id if key_id is not None else (None, None)
    job = Job(ext, kind, graph, cid, key=klabel, fp=kfp)
    if reg_name:
        job.reg_name = reg_name
    JOBS[ext] = job
    with QLOCK:
        QUEUE.append(job)
    _metering_submit_row(graph, ext, kind, key_id=key_id, reg_name=reg_name)
    print("[gateway] queued %s (%s%s)"
          % (ext, job.kind, (" reg=%s" % reg_name) if reg_name else ""),
          flush=True)
    return web.json_response({"prompt_id": ext, "node_id": ext})


def _shape_gate(graph):
    """Intake shape gate (TK-DEFECT-20261212-SENDGUARD S1, pure function,
    挂 _weights_gate 同族位): per-node class_type presence pre-check =
    the gateway running the host intake layer's FIRST validation early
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
LEDGER_CONTAINER_AUTHORITY = "gateway-local-v0"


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
        print("[gateway] task metering write failed: %s" % exc, flush=True)
    return rec


# ---------------------------------------------------------------------------
# TK-OPS-TASKERR-20261220-1 分段任务败因簿（task-errors 日分片新册·观测域
# 第四本台账·prompt_id 自然键联接断环＝「收口↔败因」两环接上）
# 缺口本体＝事实面①：lane except 收口位 job.error 内存态＋print＋close 行
# 零错误文本＝败因不落簿（A 侧 issue #4 十枚快败败因原文簿内不可考＝已认领
# 欠账兑现面）＝新观测账 task-errors-<day>.jsonl（env.work_dir() 面＝观测域
# 不入 git 真源律沿册·日分片起算）。
# 四账分职（三账分职注释先例延伸）＝facade_admission.jsonl（准入闸账）／
# facade_profile_events.jsonl（权重档案反查账）／facade_task_metering.jsonl
# （任务计量账）／本册（任务败因索引账）各不相混＝写臂互斥闭集：
# submit_reject_not_in_registry 类拒因已在 profile_events 在岗＝不入本册
# （同败因恰落一册＝双写漂移防条＝QA R-5＝h_prompt 前置闸拒＝job 未生＝
# 天然不经两臂）。
# 联接形制＝独立册＋prompt_id 自然键；metering close 行零改动（不加
# error_ref／不加 err 标＝YAGNI＋悬空指针否决）。册语义边界白纸＝本册＝
# 索引面（pid＋arm＋败因首行），异常全文＝console 镜像面；对外口径只承诺
# 「pid＋arm＋败因首行可考」不承诺全文可考；本册不依赖 console 兜底臂
# （leg-console 死腿沿册＝白纸零依赖）。消费面闭集＝日报/账单口径/
# /ledger-*/WebUI 对本册零引用（QA T-9＝日终对账判据入 selftest 不入日报）。
# 事件册语义白纸＝一 pid 可多行合理（臂A 收口＋臂B 宿主每腿一帧＝归因
# 粒度）；消费面按 pid 取首行对账 close 行（孤行只准显式 arm 孤类）。
# 行键闭集（野键＝不产出＝缺证字段不带键）：
#   {ts, prompt_id, arm, error_class, error_head, fp, leg}
#   ts＝字符串日时制（requests 册同制＝跨账对读零换算）；arm＝沿既有闭集
#   两枚不自造名目（_named_close_stub legs 单字段派生律＝legs 空⇔
#   submit_rejected／legs 非空⇔execution_error）；error_class＝异常类型名
#   （臂B 取帧 exception_type 面值＝缺位不带键）；error_head＝败因首行
#   消毒后 ≤512；fp＝key 指纹随体单源（校验时点一次读取随 Job 属性直读＝
#   禁收口重读 header/册）＝禁明文 key 身份标签入册（fp-only 硬条款）；
#   leg＝可选键 [seg, port] 沿 close 行 legs 面值（臂B 单腿归因＝臂A
#   任务级多腿单键不可表＝缺位不猜不带键）。
# 消毒硬条款（QA T-6 红线）＝异常文本入册前过机械律三则＝①含 :// 记号
#   枚整枚换 [host]（_named_close_stub 机械律同款＝宿主 url/vport/端口
#   身份零入册）②凭据族记号＝sk- 前缀枚＋敏感键名闭集（authorization／
#   bearer／api_key／apikey／x-api-key／token／password／passwd／secret）
#   后随枚→[redacted]＝零语义分支零正则猜值③折叠后 ≤512 字符超长显式
#   截断尾标 [truncated]＝一行一 JSON 硬门（空白折叠零裸换行）。
# 写点唯一（QA T-1）＝门面模块内单一写手 _task_errors_write＝自带锁＋
# append "a"＋fail-open 永不 raise＋返回 rec（形制逐字沿 _task_metering_
# write＝三写手函数族并列位落点＝本段紧贴该写手本体）；两臂调用＝臂A
# lane except 收口位＋臂B per-host WS execution_error 帧顺带＝同模块同
# 写者闭集不破（架构席 J3-a）。
# 保留策略声明面值＝「日文件为保留与轮转最小单元，保留窗口属运维决策面
# 不入码」＝不建自动轮转码；例外条款＝单日 >100MB 或磁盘水位告警→运维
# 薄票外部归档。既存门面三册无日分片＝形制不对称既存债如实登记，零迁移
# （史面零迁律），新册起算。
# 容器权威归属随注（LEDGER_CONTAINER_AUTHORITY 同款缝注释沿册）＝本册与
# 三账同居「本地兼容容器」＝锁独立零共锁恒在；具名交接缝＝既有三账共用
# 一枚不落本册写手体内＝本册不另立缝不预埋容器换挂＝物理换挂归内核
# Recorder 容器消费形制就位后的接入腿另票。
# ---------------------------------------------------------------------------
_TASK_ERRORS_LOCK = threading.Lock()        # 本册专属锁（四锁各族独立零共锁
                                            # 律沿 _GAUGES_LOCK 注释律）
_TASK_ERRORS_PREFIX = "task-errors-"        # 日分片文件名前缀（写点唯一
                                            # 具名钉＝F-1 判面对象）
_TASK_ERROR_HEAD_MAX = 512                  # 首行入册上限（超长显式尾标）
_TASK_ERR_SEC_TOKENS = ("authorization", "bearer", "api_key", "apikey",
                        "x-api-key", "token", "password", "passwd",
                        "secret")           # 敏感键名闭集（消毒②＝小写
                                            # 归一枚比对＝机械律零语义分支）


def _task_error_sanitize(text):
    """败因首行消毒纯函数（三则机械律＝零语义分支＝QA T-6 红线判面对象）
    ＝空白折叠零裸换行＋含 :// 记号枚→[host]（_named_close_stub 同款
    输出卫生腿）＋凭据族→[redacted]＋≤上限超长截断尾标 [truncated]。"""
    s = " ".join(t if "://" not in t else "[host]"
                 for t in (text or "").split())
    out = []
    red_next = False
    for t in s.split(" "):
        if red_next:
            out.append("[redacted]")
            red_next = False
            continue
        if "sk-" in t:
            out.append("[redacted]")
            continue
        if t.strip(":,;=").lower() in _TASK_ERR_SEC_TOKENS:
            out.append(t)
            red_next = True
            continue
        out.append(t)
    s = " ".join(out)
    if len(s) > _TASK_ERROR_HEAD_MAX:
        s = s[:_TASK_ERROR_HEAD_MAX - len("[truncated]")] + "[truncated]"
    return s


def _task_errors_write(rec):
    """败因册唯一写手（task-errors-<day>.jsonl 日分片）＝形制逐字沿
    _task_metering_write 先例＝自带锁＋append＋失败 print 归因＋永不
    raise＋返回 rec（票 §挂点 fail-open 写死＝记账任何异常＝该行缺＋一行
    stdout 归因＝收口/帧消费语义零扰动＝QA T-8＝记账腿崩不拖死业务路）。
    日分片最小单元＝文件名日键当轮现算（跨日自然换册＝零轮转码）。"""
    try:
        with _TASK_ERRORS_LOCK:
            with open(os.path.join(
                    env.work_dir(),
                    _TASK_ERRORS_PREFIX + time.strftime("%Y-%m-%d")
                    + ".jsonl"),
                    "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[gateway] task errors ledger write failed: %s" % exc,
              flush=True)
    return rec


def _task_error_close_row(job, exc):
    """臂A＝lane except 收口位入行（挂点＝job.error 具名赋值后＝单源律
    ＝sanitizer 只读既有属性＋exc 只取类型名零读栈帧）。arm 派生律＝
    _named_close_stub legs 单字段派生沿册（legs 空⇔submit_rejected＝
    提交前败族／legs 非空⇔execution_error＝执行窗内败族＝闭集两枚零自造）。
    fp 随体单源＝Job 属性直读（校验时点一次读取随体到收口＝禁收口重读
    header/册）；随体缺位＝键缺位不猜；key 身份标签零入册（fp-only 硬
    条款）。leg 键臂A 不带（任务级多腿单键不可表＝缺位不猜）。挂点保护壳
    ＝组装任何异常＝该发缺行＋恰一行 print 归因（fail-open 沿计量两腿
    形制）。"""
    try:
        rec = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
               "prompt_id": job.pid,
               "arm": "execution_error" if job.legs else "submit_rejected",
               "error_class": type(exc).__name__,
               "error_head": _task_error_sanitize(job.error or str(exc))}
        fp = getattr(job, "fp", None)
        if fp:
            rec["fp"] = fp
        _task_errors_write(rec)
    except Exception as exc2:
        print("[gateway] task errors close row failed: %s" % exc2,
              flush=True)


def _task_error_frame_row(job, seg, data, host_url):
    """臂B＝per-host WS execution_error 帧顺带入行（SEG_JOBS 换算＝段
    prompt_id→gateway prompt_id 自然键落行＝段 pid 零入册＝宿主身份零入
    册）。leg＝[seg, port] 沿 close 行 legs 面值（_port_of 现成腿＝单腿
    归因＝宿主每腿一帧粒度）；error_class＝帧 exception_type 面值（缺位
    不带键）；error_head＝帧 exception_message 消毒后首行（缺位不带键）；
    fp 随体单源同臂A。fail-open 保护壳同款。"""
    try:
        rec = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
               "prompt_id": job.pid, "arm": "execution_error",
               "leg": [seg, _port_of(host_url)]}
        et = data.get("exception_type")
        if isinstance(et, str) and et.strip():
            rec["error_class"] = _task_error_sanitize(et.strip())
        head = _task_error_sanitize(str(data.get("exception_message") or ""))
        if head:
            rec["error_head"] = head
        fp = getattr(job, "fp", None)
        if fp:
            rec["fp"] = fp
        _task_errors_write(rec)
    except Exception as exc:
        print("[gateway] task errors frame row failed: %s" % exc, flush=True)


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


def _metering_submit_row(graph, ext, kind_task, rej=None, key_id=None,
                         reg_name=None):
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
        # rev-REGCONSUME 刀一③＝注册名维度（可寻址性＝提交行只增 reg_name 键＝
        # 超集律零滚版；family 段别词汇 T/D/V/A/B/full 零改＝两维分立互不
        # 翻译＝条目30）；整图路缺位＝键不出现（缺位不猜沿制）。
        if reg_name:
            rec["reg_name"] = reg_name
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
        print("[gateway] task metering submit row failed: %s" % exc,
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
        print("[gateway] task metering close row failed: %s" % exc, flush=True)


# ---------------------------------------------------------------------------
# TK-RAM-20261203-42 gauges 标定登记面（B3 首入栈自动登记＋B1 逐权重闸面值源）
# 缺口本体＝无任何逐权重水位面值在册（设计 §〇-1）＝网关自写观测账
# `facade_weight_gauges.json`（本机专属支持数据＝仓根件＝不入 git 真源·QA 点
# 名在册·TK-MAINT-DATA-SEMANTIC-SPLIT-20261225-1 归位 data/；TK-STRUCT-DATA-
# DISSOLVE-20261230-1 data/ 分流消亡后落仓根，与 gateway_profile.json 并列）。
# 落位律＝不入两 yaml（人编辑声明册零写回零自演化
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
    return os.path.join(env.REPO_ROOT, "facade_weight_gauges.json")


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
            print("[gateway] weight gauges rejected %s: %s" % (path, why),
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
        print("[gateway] weight gauge leg failed (%s): %s" % (seg, exc),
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


# 提交前校准（TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1）＝六腿统一入口
# `_pre_submit_calibrate` 居两闸体之上编排（闸体本体 `_ram_admission_or_reject`
# / `_weight_admission_or_reject` 保留不删＝回滚面与既有钉面，挂点改为调校准
# 入口）；A/D 挂点现位保留 `_gauge_pre` 顺序、B/full 沿 `_gauge_pre` 先行。
# 减项复活腿（C-1 主理人定值）＝`_gauges_footprint_for` 返非 None 才入对照，
# 缺位/形制被拒退 PAD 薄判定（不得因缺标定拒发）；复检失败处置（C-2 定值）
# ＝诚实拒发。两闸体判定式零改、让路射程零扩（A/D 拒时 `_yield_reclaim`
# 照常，T/V/B/full 拒时不让路）。
_PRE_SUBMIT_RECHECK_S = 60.0   # /free 后复检间隔（票 §②-2 工程选项表 60s：
# /free 旗标须下次 prompt 消费＋回落观察窗；模块全局＝夹具可 monkeypatch）


def _pad_gb():
    """PAD GiB 单读点（校准腿）＝与 `safety_lines.judge_ram_admission` 同源
    `ram_floor.safe_mb.value / 1024.0`（面值单源真源律·禁抄面值入码）。"""
    return safety_lines.safety_lines()["ram_floor"]["safe_mb"]["value"] / 1024.0


def _calibrate_ram_ok(avail, pad, footprint):
    """校准判定式：有标定（footprint 非 None）→ `avail - footprint >= PAD`；
    无标定 → `avail >= PAD` 薄判定（缺标定不拒·C-1 定值）。"""
    if footprint is not None:
        return avail - footprint >= pad
    return avail >= pad


def _calibrate_ram_ledger(seg, avail, pad, verdict, reason=None):
    """校准 RAM 行制＝与 `safety_lines.ram_admission_gate` 同行制
    {verdict, ts, avail_gb, pad_gb, leg:"ram", seg, [拒时 reason+unlock_ref]}；
    减项面不入行键（历史行制 footprint_gb 退场零回改沿册）。"""
    rec = {"verdict": verdict, "ts": int(time.time()),
           "avail_gb": None if avail is None else round(avail, 2),
           "pad_gb": pad, "leg": "ram", "seg": seg}
    if reason:
        rec["reason"] = reason
        rec["unlock_ref"] = "ram_pad"
    _admission_ledger_write(rec)
    return rec


def _calibrate_reject(seg, host_url, reason):
    """RAM 拒发：A/D 拒时先 `_yield_reclaim` 让路再诚实拒发（沿
    `_ram_admission_or_reject` 现成形制）；T/V/B/full 拒时不让路（沿
    `_weight_admission_or_reject` 现成形制）＝让路射程零扩。"""
    if seg in ("A", "D"):
        _yield_reclaim(seg, host_url, "pad")
    raise RuntimeError(
        "RAM admission rejected before %s submit (ledger: "
        "facade_admission.jsonl, unlock_ref=ram_pad)" % seg)


def _hot_lookup(host_url):
    """Resident-ledger read with PID-fingerprint invalidation
    (TK-MAINT-RESIDENT-ADMISSION-20261225-1 §三.4). Returns
    (entry, stale) where entry is the `_HOT[host_url]` dict
    {names, ts, pid} or None (no entry / voided), and stale is None
    (no entry) or a `resident_stale` attribution value (fingerprint
    mismatch / unreadable PID). A mismatch or missing read voids the
    entry — the host may have restarted, so the resident identity can
    no longer be trusted; the caller treats it as no entry — the
    resident observer lands a `hit:"none"` row and the RAM /free
    decision falls back to its flag-only form (VRAM waterline gate
    retired, TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1). The ledger
    is never trusted on freshness alone: no TTL, no
    'was good before' inference.
    """
    entry = _HOT.get(host_url)
    if not isinstance(entry, dict):
        return None, None
    port = _port_of(host_url)
    if not port:
        _HOT.pop(host_url, None)
        return None, "pid_unreadable"
    try:
        pid = safety_lines._pid_listening_on(port)
    except Exception:
        pid = None
    if pid is None or pid != entry.get("pid"):
        _HOT.pop(host_url, None)
        if pid is None:
            return None, "pid_unreadable"
        return None, {"old_pid": entry.get("pid"), "new_pid": pid}
    return entry, None


def _resident_observe(seg, host_url, graph):
    """Resident attribution only (TK-MAINT-VRAM-ADMISSION-RETIRE-
    20261226-1 §1.4): the VRAM admission leg is retired — VRAM
    scheduling belongs to the host (same-weight reuse, different-
    weight auto-offload in load_models_gpu); this leg reads the
    resident ledger, lands exactly one `leg:"resident"` attribution
    row, and NEVER rejects (no exception path, no free/total
    reading, no capacity assertion). VRAM shortage surfaces
    natively as host load/sample failure downstream.
    Same/different-weight knowledge decides /free only in the RAM
    leg (_pre_submit_calibrate §2.1b); this leg never touches
    /free."""
    entry, stale = _hot_lookup(host_url)
    want = _weights_extract(graph)
    if entry is not None and want and entry.get("names"):
        if set(want) == set(entry.get("names") or []):
            rec = {"ts": int(time.time()), "role": seg, "leg": "resident",
                   "hit": "same", "host_url": host_url, "names": want,
                   "verdict": "admitted"}
            _admission_ledger_write(rec)
            print("[gateway] resident admission admitted seg=%s hit=same "
                  "host=%s names=%s" % (seg, host_url, want), flush=True)
            return
        rec = {"ts": int(time.time()), "role": seg, "leg": "resident",
               "hit": "different", "host_url": host_url, "names": want,
               "resident_names": entry.get("names"),
               "verdict": "admitted"}
        _admission_ledger_write(rec)
        print("[gateway] resident admission admitted seg=%s hit=different "
              "host=%s names=%s" % (seg, host_url, want), flush=True)
        return
    rec = {"ts": int(time.time()), "role": seg, "leg": "resident",
           "hit": "none", "host_url": host_url, "verdict": "admitted"}
    if stale is not None:
        rec["resident_stale"] = stale
    _admission_ledger_write(rec)
    print("[gateway] resident admission admitted seg=%s hit=none host=%s "
          "names=%s" % (seg, host_url, want), flush=True)


def _ram_reclaim_consume(host_url):
    """RAM-leg reclaim consume for a different-weight resident hit
    (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 §2.1b): /free the
    segment host, then consume the unload flag with one empty prompt
    so the recheck reads a recovered free level. Shape follows the
    _ab_pre_b_reclaim precedent (:2358, unchanged): _free +
    _submit(host_url, _AB_PRE_B_RECLAIM_GRAPH, _submit_cid(None,
    host_url)) + _wait(timeout=120). Consume failure (an exception
    from _submit / _wait / _submit_cid) is swallowed with a named
    attribution line and never propagates — the recheck judges on
    its own merits. Success deletes only the presumed
    ab-pre-b-reclaim_00001_.latent (best-effort, no disk sweep)."""
    _free(host_url)      # _free swallows POST exceptions itself
    try:
        reclaim_pid = _submit(
            host_url, _AB_PRE_B_RECLAIM_GRAPH,
            _submit_cid(None, host_url))
        _wait(host_url, reclaim_pid, timeout=120)
    except Exception as exc:
        print("[gateway] ram reclaim consume failed @%s: %s"
              % (host_url, exc), flush=True)
        return
    try:
        os.remove(os.path.join(COMFY_OUT, "latents",
                               "ab-pre-b-reclaim_00001_.latent"))
    except OSError:
        pass


def _pre_submit_calibrate(seg, host_url, graph):
    """六腿统一提交前校准入口（TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1
    §②-1 四步机械序·零裁量）：①实读 avail（`None` → 落账拒行＋诚实拒发，
    fail closed 沿册）；②段预估对照：`footprint = _gauges_footprint_for(graph)`
    （有标定入减项式、无标定退 PAD 薄判定，C-1 定值）；驻留观测腿
    `_resident_observe` 只落归因行永不拒（显存腿退役·
    TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1）；③判定不足先按驻留集分流
    （设计 §2.1b）：同权重不发 `/free` 直复检（不睡）、异权重
    `_ram_reclaim_consume`（`/free`＋空 prompt 消费腿·不睡）、无账本／作废
    现行 `_free`＋睡 `_PRE_SUBMIT_RECHECK_S`；④复检放行（落放行行）/
    诚实拒发（C-2 定值·A/D 先让路）。放行返回 None。校准腿是两闸体的上层
    调度编排，闸体判定式零改。"""
    pad = _pad_gb()
    try:
        footprint = _gauges_footprint_for(graph)
    except Exception:
        footprint = None     # 标定腿永不成为第二失败源＝退薄判定
    avail = safety_lines.avail_phys_gb()
    if avail is None:
        _calibrate_ram_ledger(seg, None, pad, "rejected",
                              "avail reading unavailable (fail closed)")
        _calibrate_reject(seg, host_url,
                          "avail reading unavailable (fail closed)")
    _resident_observe(seg, host_url, graph)
    if _calibrate_ram_ok(avail, pad, footprint):
        _calibrate_ram_ledger(seg, avail, pad, "admitted")
        return
    # RAM 不足分流（设计 §2.1b）：先查驻留集再决定发不发 /free——同权重
    # 不发（直复检）、异权重消费腿、无账本／作废现行旗标形制。分流归因只
    # 落控制台行；复检判定式与 footprint 减项对三支逐字零改（同权重不
    # 豁免减项）。
    entry, _stale = _hot_lookup(host_url)
    want = _weights_extract(graph)
    if entry is not None and want and entry.get("names"):
        if set(want) == set(entry.get("names") or []):
            print("[gateway] ram admission recheck seg=%s hit=same "
                  "host=%s free=skipped" % (seg, host_url), flush=True)
        else:
            _ram_reclaim_consume(host_url)
            print("[gateway] ram admission recheck seg=%s hit=different "
                  "host=%s free=consumed" % (seg, host_url), flush=True)
    else:
        _free(host_url)          # 段内回收（_free 吞 POST 异常·不因异常直接拒发）
        time.sleep(_PRE_SUBMIT_RECHECK_S)
        print("[gateway] ram admission recheck seg=%s hit=none host=%s "
              "free=flag-only" % (seg, host_url), flush=True)
    avail2 = safety_lines.avail_phys_gb()
    if avail2 is None:
        _calibrate_ram_ledger(seg, None, pad, "rejected",
                              "avail reading unavailable (fail closed)")
        _calibrate_reject(seg, host_url,
                          "avail reading unavailable (fail closed)")
    # 复检只重判 RAM 判定式（票 §②-1 步骤 4）；观测腿已在首检落行，复检不重读
    if _calibrate_ram_ok(avail2, pad, footprint):
        _calibrate_ram_ledger(seg, avail2, pad, "admitted")
        return
    if footprint is not None:
        reason = ("avail %s GB - footprint %s GB < start pad %s GB"
                  "（发即必败态诚实拒）"
                  % (round(avail2, 2), round(footprint, 2), round(pad, 2)))
    else:
        reason = ("avail %s GB < start pad %s GB（发即必败态诚实拒）"
                  % (round(avail2, 2), round(pad, 2)))
    _calibrate_ram_ledger(seg, avail2, pad, "rejected", reason)
    _calibrate_reject(seg, host_url, reason)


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


def _scalar_probe_id(i):
    """探针 id 形制（TK-FEAT-SCALAR-RETURN-20261224-1 锚点①）：912<n>，n=1
    起按 shape.edges 顺序枚举——与 910<n>（apply_cond_t）/ 911<n>
    （apply_cond_d）号段零撞号。"""
    return "912%d" % (i + 1)


def _inject_scalar_probes(tg, edges):
    """锚点① 探针注入：按 shape.edges 顺序逐边向 T 图 tg 注入一枚
    SaveScalarProbe 固定 id 912<n>，形制钉死：
    {"class_type": "SaveScalarProbe", "inputs": {"value": [src, src_index]}}。
    原地改 tg（apply_cond_t 返回图）并返 tg；edges 缺位 / 非 list → 零注入。
    边缺 src/src_index → 跳过该边（调用方注入后 validate_quiet 悬空校验
    兜底：注入不全的残缺边在 D 图侧读标量 / 改写阶段以 shape_scalar_read_miss
    炸穿）。"""
    if not isinstance(edges, list):
        return tg
    for i, edge in enumerate(edges):
        if not isinstance(edge, dict) or "src" not in edge \
                or "src_index" not in edge:
            continue
        tg[_scalar_probe_id(i)] = {
            "class_type": "SaveScalarProbe",
            "inputs": {"value": [edge["src"], edge["src_index"]]},
        }
    return tg


def _read_probe_scalars(th, edges):
    """锚点② 读标量：按 shape.edges 顺序逐边读 T 腿 history UI 面
    th["outputs"][probe_id]["scalar"][0]（探针 OUTPUT_NODE 纯 UI 回显·列表
    化形制·取首元素，设计件 §7.2 定案）。命中返 rewrites = {node: {input:
    value}}（锚点③ / 分叉② 持久化消费）；缺 outputs / 缺 probe_id / 缺
    scalar 键 / scalar 为空列表 / 元素不可用 → raise ShapeHardFail(
    code="shape_scalar_read_miss", edges=<本配方 shape.edges>)，_diag 形制
    `shape scalar read miss @edge <node>.<input> (probe <probe_id>)` + 边清单。
    读不到处置＝炸穿（零 D 腿提交、零 passthrough、零两腿重跑）。"""
    outputs = (th or {}).get("outputs") if isinstance(th, dict) else None
    rewrites = {}
    for i, edge in enumerate(edges or []):
        probe_id = _scalar_probe_id(i)
        node = edge.get("node") if isinstance(edge, dict) else None
        inp = edge.get("input") if isinstance(edge, dict) else None
        face = outputs.get(probe_id) if isinstance(outputs, dict) else None
        scalar = face.get("scalar") if isinstance(face, dict) else None
        if not isinstance(scalar, (list, tuple)) or not scalar:
            raise split_rules.ShapeHardFail(
                "shape_scalar_read_miss", edges=edges or [],
                message="shape scalar read miss @edge %s.%s (probe %s)"
                        % (node, inp, probe_id))
        value = scalar[0]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise split_rules.ShapeHardFail(
                "shape_scalar_read_miss", edges=edges or [],
                message="shape scalar read miss @edge %s.%s (probe %s)"
                        % (node, inp, probe_id))
        rewrites.setdefault(str(node), {})[str(inp)] = value
    return rewrites


def _rewrite_scalar_edges(dg, rewrites, edges):
    """锚点③ 改写：逐条 dg[node]["inputs"][input] = value（连线 [src, oi]
    → 字面量）。原地改 dg 并返 dg。dg 缺 node → raise ShapeHardFail(
    code="shape_scalar_read_miss", edges=edges)，_diag 前缀 `shape rewrite
    target missing @<node>`；改写后 validate_quiet(dg) 非空 → 同 code raise
    （_diag 前缀 `shape rewrite dangling @<node>.<input>`，首个悬空边）。
    命中侧 / 未命中路标量来源二选一由调用方注入 rewrites（未命中路取锚点
    ② 读数、命中路取 cond_cache 持久化 scalars 归一形制）。"""
    for node, inputs in (rewrites or {}).items():
        if str(node) not in dg:
            raise split_rules.ShapeHardFail(
                "shape_scalar_read_miss", edges=edges or [],
                message="shape rewrite target missing @%s" % node)
        for inp, value in (inputs or {}).items():
            dg[str(node)]["inputs"][str(inp)] = value
    bad = split_rules.validate_quiet(dg)
    if bad:
        first = bad[0].split("->", 1)[0]
        raise split_rules.ShapeHardFail(
            "shape_scalar_read_miss", edges=edges or [],
            message="shape rewrite dangling @%s" % first)
    return dg


def _rewrites_to_scalars(rewrites):
    """rewrites {node: {input: value}} → 持久化 scalars {edge_key: scalar}，
    edge_key 钉死 `<node>.<input>`（与锚点② _diag 边键同形）。"""
    return {("%s.%s" % (node, inp)): value
            for node, inputs in (rewrites or {}).items()
            for inp, value in (inputs or {}).items()}


def _scalars_to_rewrites(scalars, edges):
    """命中侧持久化 scalars {edge_key: scalar} → rewrites {node: {input:
    value}}（按 shape.edges 逐边查 edge_key）。缺 scalars 子面（None / 空）
    或缺任一 edge_key → raise ShapeHardFail(code="shape_scalar_read_miss",
    edges=edges)，_diag 前缀 `shape cache scalar miss @<edge_key>`，零 D 腿
    提交、零 passthrough、零近似字面量（存量无 scalars 子面条目同此臂·禁回退
    T 腿重跑）。"""
    for edge in edges or []:
        node = edge.get("node") if isinstance(edge, dict) else None
        inp = edge.get("input") if isinstance(edge, dict) else None
        edge_key = "%s.%s" % (node, inp)
        if not isinstance(scalars, dict) or edge_key not in scalars:
            raise split_rules.ShapeHardFail(
                "shape_scalar_read_miss", edges=edges or [],
                message="shape cache scalar miss @%s" % edge_key)
    rewrites = {}
    for edge in edges or []:
        rewrites.setdefault(str(edge["node"]), {})[str(edge["input"])] \
            = scalars["%s.%s" % (edge["node"], edge["input"])]
    return rewrites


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


# rev-EXTENUM（TK-OPS-EXTENUM-20261220-1＝产出物透传律落地·ADR §一-2/§一-5）
# ＝枚举腿整机退场不留双形：按 ext 逐枚试探腿（含 str 归一形携合成键＝网关
# 合成宿主没报的对象）与 mtime 扫盘枚举祖形（split 路零消费者）两函数体随
# 本刀删除退场。律源＝作者裁 2026-12-20 18:17 面值「产出什么就是什么，
# 为什么要枚举」＋前帖「对于后端来说，所有产出物无论什么类型都是同一套
# 逻辑」。str 列表成员（9003 ui cache_path 报形族）以宿主原形随整包自然
# 透传（零归一化）；禁回落扫盘沿 §6-c ⑤／§4.3 在册失败模式（并发误认领＝
# 登记态＝换源律零兜底零扫盘）。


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
# general "AUX" tag (08:1x-a: no preset closed enum). Segment-name keys
# (D_URL / T_URL / V_URL) no longer decide the aux landing.
# DiT-declaring rows (services carries "D") are excluded from the candidate
# set = the dual face of "the DiT trunk never runs on an aux instance":
# auxiliary work never occupies a DiT host. Under the real archive shape
# (D=["D"] / T=["T"] / V=["V"]) the landing is the same row as before =
# degenerate equivalence clause (live behaviour zero change).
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


def _host_row_sm(h):
    """宿主行（_HOSTS dict）的 sm join 读数（_host_sm 的行直读形·与
    _host_sm 同源 join：gpu_uuid → _PROF["gpus"] 行取 sm 键）；行缺位 /
    gpu_uuid 缺位 / gpus 行缺位 / sm 键缺位＝None（缺位不猜·与 _host_sm
    恒等）。TE-SM-ADAPT 预防层候选过滤消费面（_aux_candidates / _aux_pick
    sm 参）。"""
    if not isinstance(h, dict) or not h.get("gpu_uuid"):
        return None
    g = next((x for x in _PROF.get("gpus", [])
              if x.get("uuid") == h.get("gpu_uuid")), {})
    return g.get("sm")


def _aux_candidates(seg, sm=None):
    # registration order = the archive hosts array order, zero reordering
    # and zero weights (J-24 alpha; no selection-state face, no ledger).
    # TE-SM-ADAPT v3 §二-3 预防层：sm 在位 ⇒ 只留 sm 全等的声明行
    # （宿主行 sm 缺位排除＝缺位不猜）；sm=None ⇒ 现行零过滤（不钉死）。
    if sm is None:
        return [h for h in _HOSTS if _aux_declares(h, seg)]
    return [h for h in _HOSTS if _aux_declares(h, seg)
            and _host_row_sm(h) == sm]


def _aux_pick(seg, preferred=None, sm=None):
    """First alive declared row in registration order. preferred = the aux
    this task already serves: reused while alive and declaring this segment
    (one aux per task, never split). No alive candidate = bounded silent
    wait, then a task-level raise (aux-wait task semantics, J-23 alpha).
    TE-SM-ADAPT v3 §二-3 预防层：sm 在位 ⇒ preferred 复用与候选扫描均须
    sm 全等（preferred sm 缺位/不等 ⇒ 不复用、落候选扫描）；sm=None ⇒
    现行零过滤（T 段 D sm 缺位不钉死）。"""
    deadline = time.time() + _AUX_WAIT_TIMEOUT_S
    while True:
        _profile_refresh()        # declaration truth source = hot profile
        if (preferred is not None and _lane_alive(preferred.get("url", ""))
                and _aux_declares(preferred, seg)
                and (sm is None or _host_row_sm(preferred) == sm)):
            return preferred
        for h in _aux_candidates(seg, sm=sm):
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
    # TK-FEAT-MEDIAPROFILE-20261224-1 R3 捕获点钉死：resolve_recipe 调用
    # 包裹 try/except ShapeHardFail —— shape 数据管线不可表达（derive 侧
    # raise）不捕获进 (None, reason) 折叠、也不走 run_passthrough /
    # run_generic_ab 兜底：捕获后如实重抛，冒泡至 worker 既有 except
    # Exception（_lane_worker :4212 起）→ job.state = "error" 硬失败出口
    # （任务级拒绝、零提交）。炸穿律边界：仅针对 shape 数据管线异常，不
    # 触既有 run_generic_ab / run_passthrough 执行腿兜底面（T 宿主缺位 /
    # 桥件缺失等）。
    try:
        recipe = split_rules.resolve_recipe(g)
    except split_rules.ShapeHardFail:
        raise
    if recipe is None:
        # 提交态中性兜底（§三 a ④·指提交态非判定态）：整图 passthrough。
        return run_passthrough(job)
    if recipe.get("cond"):
        # 三段腿通用化（TK-UNIGW-TSPLIT-20261216-1）：配方带 cond 侧桥面＝
        # TE 子树外拆 T 宿主；T 宿主缺位/桥面不合＝run_generic_ab 两腿兜底
        # （现语义零破坏·兜底中性沿册）。
        return run_generic_tsplit(job, recipe, lane)
    return run_generic_ab(job, recipe, lane)


def _ab_face(job):
    """rev-EXTENUM（TK-OPS-EXTENUM-20261220-1＝产出物透传律·ADR-EXTENUM
    §一-1）＝注册收集臂枚举退场＝当发终段宿主 entry outputs 面逐字节整包
    直取：零扩展名筛选、零类型特判、零归一化、零重打包、零单对象收窄
    （现状三条出路两条已是整包＝收窄形＝被裁少数派异端形＝整包形唯一化）。
    空面＝空面（不补闸不造第三态＝换源律 §一-5 沿册）；str 列表成员以宿主
    原形随整包自然透传（零归一化）。选择输入零宿主类型知识＝ab_entry 当发
    面键直读。律源＝作者裁 12-20「产出什么就是什么」。四个调用点零触。"""
    job.outputs = (getattr(job, "ab_entry", None) or {}).get("outputs") or {}


# AB pre-B reclaim consume graph (TK-MAINT-ABLEG-ADMISSION-20261225-1
# §②-1): two-node zero-model graph, verbatim along the HFREE-VURL
# evidence 533v3-requests.json (only filename_prefix swapped to the
# gateway-owned prefix). One prompt after /free consumes the host
# unload flag (server.py flag -> main.py unload_all_models on next
# prompt completion).
_AB_PRE_B_RECLAIM_GRAPH = {
    "1": {"class_type": "EmptyLatentImage",
          "inputs": {"width": 64, "height": 64, "batch_size": 1}},
    "2": {"class_type": "SaveLatent",
          "inputs": {"samples": ["1", 0],
                     "filename_prefix": "latents/ab-pre-b-reclaim/"}},
}


def _ab_pre_b_reclaim(dit_url, lane):
    """Pre-B reclaim for run_generic_ab (TK-MAINT-ABLEG-ADMISSION-20261225-1
    §②-1): after the A leg closes, /free the DiT host and immediately
    consume the unload flag with one empty prompt, so B admission reads a
    recovered free level. Invariants: never registers job.legs, never
    enters _seg_register, never enters the gauge pair (_gauge_pre /
    _weight_gauge_register), never changes job.phase. Consume failure
    (_submit / _wait / _submit_cid double-miss raise) is swallowed with
    a named attribution line and never raises — B admission judges on
    its own merits and honest waterline-rejects if memory is still
    short; the reclaim leg is never a second failure source. Cleanup
    deletes only the presumed _00001_.latent name (best-effort, no disk
    sweep); counter drift after a failed cleanup leaves a later
    _00002_.latent behind — accepted transient noise, no sweep
    compensation."""
    _free(dit_url)      # _free swallows POST exceptions itself
    try:
        reclaim_pid = _submit(
            dit_url, _AB_PRE_B_RECLAIM_GRAPH,
            _submit_cid((lane or {}).get("host"), dit_url))
        _wait(dit_url, reclaim_pid, timeout=120)
    except Exception as exc:
        # _submit_cid double-miss raise lands here too: consume leg
        # skipped entirely, attribution line present, B admission
        # proceeds on its own merits.
        print("[gateway] ab pre-B reclaim consume failed @%s: %s"
              % (dit_url, exc), flush=True)
        return
    try:
        os.remove(os.path.join(COMFY_OUT, "latents",
                               "ab-pre-b-reclaim_00001_.latent"))
    except OSError:
        pass


def _ab_leg_b(job, recipe, b_path):
    """B leg: Load-bridge + decode side onto a declared V/AUX aux host
    (front=True along FR-07). Missing bridge file = native red on the
    segment instance = instance-side environment fact (会签 §二.3)."""
    aux = _aux_pick("V")
    aux_url = aux.get("url", "")
    job.phase = "B@" + str(aux.get("name") or "?")
    bg = split_rules.apply_b(job.graph, recipe, b_path)
    bpre = _gauge_pre("B", aux_url, bg)  # 勘正注③闭合路＝B 图含喂 VAEDecode 的 VAE loader＝首装载尝试居 B 提交＝登记腿事后补账
    _pre_submit_calibrate("B", aux_url, bg)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（B 段补挂点）
    bpid = _submit(aux_url, bg, _submit_cid(aux.get("name"), aux_url),
                   front=True)
    job.legs.append(("B", aux_url))   # TK-RAM-33 腿登记（提交点面值 B·宿主 aux）
    _seg_register(bpid, job, "V")
    _aux_gate_mark(job, aux)          # P5GATE Y2 挂记（同点位＝legs 登记邻域）
    try:
        bh = _wait(aux_url, bpid)
        job.ab_entry = bh
        _hot_register(aux_url, bg, ())
        _weight_gauge_register("B", aux_url, bg, bpre)
    finally:
        _seg_release(bpid)
        _aux_gate_release(job)        # P5GATE 对称卸记（沿 _seg_release 臂形制）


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
    dit_url = (lane or {}).get("url") or D_URL
    a_path, b_path = _ab_bridge_paths(tag, bridge)

    # ---- rev-REFLATENT 写入判定＝A 提交前算 lseg/lfp（开关开＋段在位＋fp
    # 在位→叠 9011 写入叠注）＝仅两腿 A 路＝tsplit/h3/av 全零触（票裁定
    # 四禁动白纸）。TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1 刀 A
    # ＝命中路摘除后 A 段恒走段内生成（encode 子树照常提交、切点桥 save
    # 9001 在岗过桥喂 B）；写入叠注（具名 id 9011 吃 [encode_nid, 0]＋推定
    # 名律 filename_prefix "Latent/facade_lfp_<fp>_enc"）＋提交前预清理腿
    # （复用 _condcache_presweep_presubmit 调用＝体零改＝消指纹名复用×原生
    # counter 自增＝提交后 _00001_.latent 推定由构造成立）只写不读保留。
    # 开关 False／段不可识别／fp None／盘读数 None＝现路字节级现状
    # （G-L7＋G-L5 零扰动＝分叉全旁路）。
    # rev-DITOUT 写入扣押判定（载体三＝开关开＋桥族 img＋fp 在位→算 dfp）
    # ＝D 段产出＝切点桥 save（recipe save_id 9001）落盘件＝扣押面在搬运腿
    # （分叉②）只写不读。TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1
    # 刀 B：命中旁路摘除＝不再查索引（ditout_cache_lookup 零调用点）、不再
    # 复制 input 当发件、不再 b_path 按名替换早返＝A 段恒走段内生成（开关
    # False／桥族非 img／fp None／盘读数 None＝现路字节级现状＝G-D4 零扰动）。
    dfp = None
    if bridge == "img" and ditout_switch_face():
        dfp = split_rules.ditout_fingerprint(g, recipe)
        if dfp and ditout_disk_free() is None:
            dfp = None      # 盘读数腿失败＝该发不可缓存（缺位不猜）＝现路现状

    # rev-REFLATENT 写入判定（只写不读）：开关开＋段在位＋fp 在位时叠 9011
    # 写入叠注（lseg 定位 encode 节点供 [encode, 0]、lfp 命名保温件）。
    # TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1 刀 A：命中路摘除
    # ＝不再查索引（reflatent_cache_lookup 零调用点）、不再复制 input 当发
    # 件、不再摘 encode 子树注入 9012＝A 段恒走段内生成（开关 False／段
    # 不可识别／fp None／盘读数 None＝现路字节级现状＝G-L7 零扰动）。
    lfp = None
    lat_dst = []                              # input 根当发瞬时件（收口删）
    lat_out = []                              # 9011 output 落盘件（收口删）
    lat_face = None                           # 9011 注入标记（含前缀）
    lseg = None
    if bridge == "img" and reflatent_switch_face():
        smp = str((recipe.get("cut") or {}).get("cut_node") or "")
        lseg = split_rules.latent_segment_info(g, smp)
        if lseg:
            lfp = split_rules.latent_fingerprint(g, lseg)
            if lfp and reflatent_disk_free() is None:
                lfp = None      # 盘读数腿失败＝该发不可缓存（缺位不猜）＝现路现状
        if lfp:
            lat_face = {"prefix": "Latent/" + _REFLATENT_KEEP_PREFIX + lfp
                        + "_enc"}

    def _reflatent_ab_clean():
        """A 路异常/兜底分支清 9011 output 推定名件（lat_dst 恒空＝刀 A
        命中路摘除后无 input 当发件）＝不清缓存根保温件（＝「已做的不该
        丢」内核 §4＝载体一裁定三同语义随动）；零 9011 发＝清单空＝清理
        面零触＝现路清理语义零扰动。"""
        for p in ([os.path.join(COMFY_OUT, "Latent",
                                _REFLATENT_KEEP_PREFIX + lfp + "_enc"
                                + "_00001_.latent")]
                  if (lat_face and lfp) else []):
            try:
                os.remove(p)
            except OSError:
                pass

    job.phase = "A@D"
    ag = split_rules.apply_a(g, recipe, a_path)
    # 架构分档改写＝DiT 腿提交前（TK-F-20261128-6 §一·sm 缺位＝不改写＝现状保全）
    ag = split_rules.rewrite_arch_suffix(ag, _host_sm((lane or {}).get("host")))
    # ---- rev-REFLATENT 分叉①续＝命中路在 apply_a 产物上叠 encode 子树摘除
    # ＋LoadLatent 注入；未命中路（fp 在位）叠 SaveLatent 9011＋预清理 ----
    # ---- rev-REFLATENT 写入叠注＝只写不读：fp 在位时叠 SaveLatent 9011＋预清理
    if lat_face:
        # ag＝apply_a 新造图（_strip deepcopy 产物＝突变零外溢＝零第二副本）
        ag["9011"] = {
            "class_type": split_rules.CACHE_CLASSES["img"]["save"],
            "inputs": {"samples": [str(lseg["encode"]), 0],
                       "filename_prefix": lat_face["prefix"]},
            "_meta": {"title": "A: save latent (reflatent store)"}}
        _condcache_presweep_presubmit([
            os.path.join(COMFY_OUT, "Latent",
                         _REFLATENT_KEEP_PREFIX + lfp + "_enc"
                         + "_00001_.latent")])
    apre = _gauge_pre("A", dit_url, ag)  # TK-RAM-20261203-42：priv4 登记腿前读（RAM-45＝hand-off 腿随退册）
    _pre_submit_calibrate("A", dit_url, ag)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（A 挂点换名）
    # TK-RAM-20261202-38 勘正注④：提交点段宿主传参（dit_url :907 现成＝驻留基数所在）
    # rev-REFLATENT＝A submit 异常分支＝只清 output 落盘件（9011 推定名）＋
    # input 当发瞬时件、不清缓存根保温件（＝载体一裁定三同语义随动＝「已做的
    # 不该丢」内核 §4）；异常照原样上抛＝任务面零扰动（现腿异常语义零改）。
    try:
        apid = _submit(dit_url, ag, _submit_cid((lane or {}).get("host"),
                                                dit_url))
    except Exception:
        _reflatent_ab_clean()
        raise
    job.legs.append(("A", dit_url))   # TK-RAM-33 腿登记（提交点面值 A·宿主 DiT lane）
    _seg_register(apid, job, "D")
    try:
        ah = _wait(dit_url, apid)
        # hot-set ledger point along ticket -6 law (success-return only):
        # A = the sampling side = resident-weights face (existing
        # _hot_register reused, internal bridge name excluded same shape;
        # None bridge value filtered — img b_path only exists post-move).
        _hot_register(dit_url, ag,
                      tuple(x for x in (b_path,) if x))
        # TK-RAM-20261203-42 B3 登记腿（提交成功回收时点·成功路装载完成面）
        _weight_gauge_register("A", dit_url, ag, apre)
    finally:
        _seg_release(apid)
    _ab_pre_b_reclaim(dit_url, lane)  # TK-MAINT-ABLEG-ADMISSION-20261225-1: A closed -> /free + empty-prompt consume before B admission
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
        # rev-REFLATENT＝兜底分支随动清理＝具名清 9011 output 件＋input 当发
        # 件不清缓存根保温件（零注入发＝清理面零触＝现路清理语义零扰动）。
        if face is None:
            _reflatent_ab_clean()
            return run_passthrough(job)
        fname = str(face["filename"])
        srcp = os.path.join(COMFY_OUT, face.get("subfolder") or "", fname)
        if not os.path.isfile(srcp):
            _reflatent_ab_clean()
            return run_passthrough(job)
        try:
            shutil.copyfile(srcp, os.path.join(COMFY_IN, fname))
        except OSError:
            _reflatent_ab_clean()
            return run_passthrough(job)
        # B-leg bridge input = LoadLatent enum face value (input-root
        # flat file name — NOT an absolute path, NOT the output dir;
        # nodes.py LoadLatent.INPUT_TYPES enum shape along).
        b_path = fname
        # ---- rev-DITOUT 扣押腿（未命中路缓存面写入＝搬运腿加拍复制）----
        # 既有 FileLocator 直读＋isfile 点验＋copyfile 成功后加拍：srcp（切点
        # save 桥落盘件＝D 段产出本体）复制一枚至缓存根 facade_dfp_<fp>.latent
        # （网关自定名＝推定名由构造成立）→ditout_cache_store（含 store 前置
        # 水位检查＝不足先回收→复读→仍不足→拒存＝缓存根零残留＋一行具名归因
        # ditout refuse-store＋该发现路照常执行＝任务面零扰动＝任务 success
        # 并存）。复制/store 失败＝缓存面零触＝该发现路照常（禁因缓存面炸
        # 任务面白纸沿册）。提交点＝D 段产出落缓存根时点＝D 后续（B/V 段）
        # 成败不清缓存（内核 §4「已做的不该丢」）。零新桥节点零新注入号。
        if dfp:
            dkeep = os.path.join(DITOUT_ROOT, _DITOUT_KEEP_PREFIX + dfp
                                 + ".latent")
            dtotal = 0
            dkeep_ok = False
            try:
                shutil.copyfile(srcp, dkeep)
                dtotal = os.path.getsize(dkeep)
                dkeep_ok = True
            except OSError:
                pass
            if dkeep_ok and not ditout_cache_store(
                    dfp, {"latent": dkeep}, dtotal):
                try:
                    os.remove(dkeep)   # 拒存＝缓存面零增长坐实
                except OSError:
                    pass

    # ---- rev-REFLATENT 分叉②＝搬运段未命中路缓存面写入（J-2 甲案同制）----
    # 9011 FileLocator 直读（具名 save_id＝禁扫盘沿 _ab_save_face 形制）→
    # 缓存根搬一份（单一真相源＝索引 keys 指缓存根）→reflatent_cache_store
    # （含 store 前置水位检查＝不足先回收→复读→仍不足→拒存降级＝缓存根零
    # 残留＋一行具名归因＋该发现路照常执行＝任务面零扰动）。命中路零执行
    # （保温已在＝提交点＝latent 落缓存根时点＝A 后续成败不清缓存＝内核 §4）。
    if lat_face:
        face2 = _ab_save_face(ah, "9011")
        if face2 is not None:
            f2 = str(face2["filename"])
            src2 = os.path.join(COMFY_OUT, face2.get("subfolder") or "", f2)
            lat_out.append(src2)            # output 落盘点当发收口删
            # 具名重命名律＝缓存根保温件名由网关自定（facade_lfp_<fp>_enc
            # .latent＝推定名由构造成立＝沿载体一 embeddings 重命名搬运先例
            # J-2 甲案同制＝原生 _00001_ counter 面不入保温名）
            keep2 = os.path.join(REFLATENT_ROOT, _REFLATENT_KEEP_PREFIX + lfp
                                 + "_enc.latent")
            total_b2 = 0
            keep_ok = False
            try:
                shutil.copyfile(src2, keep2)
                total_b2 = os.path.getsize(keep2)
                keep_ok = True
            except OSError:
                pass
            if keep_ok and not reflatent_cache_store(lfp, {"latent": keep2},
                                                     total_b2):
                try:
                    os.remove(keep2)   # 拒存＝缓存面零增长坐实
                except OSError:
                    pass
    _ab_leg_b(job, recipe, b_path)
    _ab_face(job)
    # rev-REFLATENT 收口清理腿＝9011 output 落盘件＋input 根当发瞬时件（命中
    # 路复制件）一律清；缓存根保温件（REFLATENT_ROOT 内 facade_lfp_ 族）不在
    # 两清单＝收口不清＝保温跨请求在岗（单一真相源＝缓存根＝瞬时件不入 Σbytes
    # 账＝当发删＝增量有界＝载体一收口清理腿形制逐字）。
    # rev-DITOUT 扩容注＝本腿在位路＝ditout 未命中路（命中路自前半段收口返回
    # ＝dout_keep_dst 彼路已清）＝未命中路该清单恒空＝清理语义零扰动＝票 §②-2
    # 「收口清理腿扩容」以命中路自收口兑现（形制如实登＝零死码冗余）。
    for p in lat_dst + lat_out:
        try:
            os.remove(p)
        except OSError:
            pass


# ===========================================================================
# rev-REFLATENT（TK-FEAT-REFLATENT-20261218-1）＝跨会话输入 hash 缓存命中机制
# · 载体二（参考素材输入面 VAE-encode latent）适配层：开关装载腿＋容量配置
# 装载腿＋盘可用读数腿＋索引检索/入库腿（含回收四腿与 store 前置检查拒存
# 降级）＝载体一 cond_cache 九腿**代码分立实例**（票裁定一＝内核规格层共用、
# 函数实例分立＝载体一全部 `_condcache_*`/`cond_cache_*` 腿零改＝G-L6 恒等
# 钉；调用复用＝_condcache_presweep_presubmit/_condcache_file_digest 体零改）。
# 内核规格真源＝docs/cond-cache-kernel-spec.md（Part A 后端无关内核＋
# Part B §10 载体二接口位）；本节＝Part B §10 载体实例面（J-2 甲案同制缓存
# 根＝GATEWAY_WORK/cache/reflatent_cache/＝运行时缓存面专属目录＝与 output/
# 产出面物理分离＝内核要素⑤；索引 index.json 同根＝单一真相源＝缓存根；
# 与载体一缓存根 cache/cond_cache/ 零共目录零共锁零共索引）。
# 开关与容量两节正交＝reflatent_cache.value 总闸（缺省 false＝出厂零流量＝
# G-L7）、reflatent_cache_cap.value 容量配置项（缺省 0＝自动派生态＝§5.2）。
# ===========================================================================

# 内核缺省值册（规格件 §8＝均 tests 夹具面可 monkeypatch）＋载体二实例常量
# 命名（裁定一具名册＝沿载体一 CONDCACHE_* 形制逐字）：TTL／条目数＝常量；
# SAFETY_PAD＝安全垫常量（参与派生）；MAX_TOTAL_B＝派生公式静态护城河项。
# （素材字节上界 REFLATENT_MEDIA_MAX_B＝指纹腿输入面常量＝随件 split_rules.py
# ＝判定腿侧；＝2 GiB 规格件 §10 面值＝命名漂移勘正候修票另笔＝不私改
# docs 落位件。）
REFLATENT_TTL_S = 259200          # 72h（内核 §8 常量）
REFLATENT_MAX_ENTRIES = 64        # 条目数界（内核 §8 常量）
REFLATENT_MAX_TOTAL_B = 8589934592    # 8 GiB＝Σbytes 静态护城河项
REFLATENT_SAFETY_PAD_B = 4294967296   # 4 GiB 安全垫（常量）
REFLATENT_VERSION = 1             # 索引版本键 {"__v__":1}＝不合＝空索引全 miss
                                  # 自然重演＝零迁移零清盘工序（内核 §3 沿制）
REFLATENT_ROOT = os.path.join(env.work_dir(), "cache", "reflatent_cache")
os.makedirs(REFLATENT_ROOT, exist_ok=True)
_REFLATENT_INDEX_FILE = os.path.join(REFLATENT_ROOT, "index.json")
_REFLATENT_LOCK = threading.Lock()   # 本索引专属锁（三锁各族独立零共锁沿册律＝
                                     # _CONDCACHE_LOCK 先例＝非复用）
_REFLATENT_SWITCH_CACHE = None   # (path,(mtime_ns,size)|None,value|None,why|None)
_REFLATENT_SWITCH_STAMP = None   # print-once 归因族沿 *_REJECT_STAMP 先例
_REFLATENT_CAP_CACHE = None      # 同形制＝(path,guard,int|None,why|None)
_REFLATENT_CAP_STAMP = None
_REFLATENT_KEEP_PREFIX = "facade_lfp_"   # 保温落盘件名族（缓存根内＝J-2 甲案
                                         # 同制＝facade_lfp_<fp>_enc.latent）


def reflatent_switch_face():
    """载体二总闸装载腿（内核 Part B §10＋§12 附挂节 reflatent_cache.value＝
    沿 cond_cache_switch_face/_split_switch_face mtime 守卫形制逐字＝
    (mtime_ns,size) 守卫缓存＝命中一次 os.stat 零开零解析＝热改随下一守卫拍
    生效 ≤5s；真源＝申报面 reflatent_cache.value＝_plugin_decl.
    DECLARATION_PATH 装载器同文件零第二源）。缺节/缺键/非布尔＝last-good 优先、
    无 good＝缺省 False（出厂零流量＝G-L7）＋一行归因 print-once＝禁静默猜值。"""
    global _REFLATENT_SWITCH_CACHE, _REFLATENT_SWITCH_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _REFLATENT_SWITCH_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else False   # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("reflatent_cache") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool):
                value = v
            else:
                why = "reflatent_cache section absent or value not bool"
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（F-4 族＝坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _REFLATENT_SWITCH_STAMP != stamp:
            print("[gateway] reflatent-cache face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default False"), flush=True)
            _REFLATENT_SWITCH_STAMP = stamp
    else:
        _REFLATENT_SWITCH_STAMP = None
    _REFLATENT_SWITCH_CACHE = (path, guard, good, why)
    return good if good is not None else False


def reflatent_cap_face():
    """载体二容量配置项装载腿（沿 cond_cache_cap_face mtime 守卫形制逐字）：
    读申报段 reflatent_cache_cap.value＝非负整数闸（0 合法＝自动派生态＝内核
    §5.2 缺省派生规则在 reflatent_effective_cap 演出）。非整数/负值/非对象＝
    装载腿拒＝last-good 优先、无 good＝0（＝自动派生）＋print-once 归因＝
    禁真值性猜值沿册；节缺位/value 缺位＝缺省 0（缺位不猜）。"""
    global _REFLATENT_CAP_CACHE, _REFLATENT_CAP_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None
    cache = _REFLATENT_CAP_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else 0
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("reflatent_cache_cap") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool) or not isinstance(v, int) or v < 0:
                why = "reflatent_cache_cap section absent or value not " \
                      "non-negative int"
            else:
                value = v
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧
    if why is not None:
        stamp = (path, guard, why)
        if _REFLATENT_CAP_STAMP != stamp:
            print("[gateway] reflatent-cache cap face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default 0 = auto derived"), flush=True)
            _REFLATENT_CAP_STAMP = stamp
    else:
        _REFLATENT_CAP_STAMP = None
    _REFLATENT_CAP_CACHE = (path, guard, good, why)
    return good if good is not None else 0


def reflatent_disk_free():
    """盘可用读数腿（内核 §5.5 水位读数同盘律＝读数盘＝落盘目标盘＝载体二
    缓存根所在盘）：shutil.disk_usage(缓存根).free（标准库·单路径 stat 族
    读数非列举＝禁扫盘反验注沿 G-K9 口径）；读失败＝None＝该发不可缓存
    （缺位不猜律＝只紧不松）；tests 夹具面 monkeypatch 垫点（G-L9）。"""
    try:
        return shutil.disk_usage(REFLATENT_ROOT).free
    except Exception:
        return None


def reflatent_effective_cap():
    """有效容量上界＝§5.2 缺省派生规则（cap>0＝用配置值；cap=0＝自动派生
    max(0, min(盘可用 − 安全垫, 静态护城河))）。配置值不豁免安全垫＝仍受
    store 前置检查约束（载体一 rev-2 C-2 白纸沿制）。"""
    cap = reflatent_cap_face()
    if cap > 0:
        return cap
    free = reflatent_disk_free()
    if free is None:
        return 0                        # 读数缺位＝不可缓存腿在调用方承接
    return max(0, min(free - REFLATENT_SAFETY_PAD_B, REFLATENT_MAX_TOTAL_B))


def _reflatent_index_load():
    """索引读腿（锁内调用＝内核 §3 体例）：单文件 index.json＋版本键 __v__
    不合＝空索引全 miss 自然重演（零迁移零清盘工序）；读失败/坏 JSON＝空索引
    （缺位不猜＝索引只是寻址面＝落盘件本身＝唯一真相源）。"""
    try:
        with open(_REFLATENT_INDEX_FILE, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception:
        return {}
    if not isinstance(doc, dict) or doc.get("__v__") != REFLATENT_VERSION:
        return {}
    entries = doc.get("entries")
    return entries if isinstance(entries, dict) else {}


def _reflatent_index_save(entries):
    """索引写腿＝tmp＋os.replace 原子形制（载体一 _condcache_index_save 先例
    逐字＝内核 §3 原子写）；锁内调用（专属锁 _REFLATENT_LOCK）。"""
    doc = {"__v__": REFLATENT_VERSION, "entries": entries}
    tmp = _REFLATENT_INDEX_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    os.replace(tmp, _REFLATENT_INDEX_FILE)


def _reflatent_sweep_locked(now):
    """回收四腿（内核 §5.3 事件驱动＝store 后演出＋store 前置不足时预触＝
    §5.4）：①落盘件缺位（isfile 点验）→ 具名删行；②TTL 过期 → 删行＋删文件；
    ③条目数 > MAX_ENTRIES 或 Σbytes > min(静态护城河, 有效 cap) → 按 ts 最旧
    LRU 淘汰至界内；④水位界腿＝store 前置检查承接（cap 界并入 ③ 演出面）。
    删除＝索引具名点删＋该条目 keys 具名删文件＝禁扫盘三族零新面沿册。
    水位分账＝本缓存根读数（载体一四界共用形制＝cap 节各立＝票裁定一）。"""
    entries = _reflatent_index_load()
    total_b = 0
    changed = False
    for fp in sorted(entries):
        ent = entries[fp] or {}
        keys = ent.get("keys") or {}
        if any(not os.path.isfile(p) for p in keys.values()):
            entries.pop(fp, None)       # ① 缺位点删（文件已不在＝零删文件腿）
            changed = True
            continue
        ts = ent.get("ts") or 0
        if now - ts > REFLATENT_TTL_S:  # ② TTL 过期
            for p in keys.values():
                try:
                    os.remove(p)
                except OSError:
                    pass
            entries.pop(fp, None)
            changed = True
            continue
        total_b += ent.get("bytes") or 0
    if changed:
        _reflatent_index_save(entries)
    # ③ 条目数/Σbytes（含有效 cap 界）LRU 淘汰至界内
    cap = reflatent_effective_cap()
    while entries and (len(entries) > REFLATENT_MAX_ENTRIES
                       or (total_b > 0 and (total_b > REFLATENT_MAX_TOTAL_B
                                            or total_b > cap))):
        oldest = min(sorted(entries),
                     key=lambda f: ((entries[f] or {}).get("ts") or 0, f))
        ent = entries.pop(oldest) or {}
        for p in ((ent.get("keys") or {}).values()):
            try:
                os.remove(p)
            except OSError:
                pass
        total_b -= ent.get("bytes") or 0
        changed = True
    if changed:
        _reflatent_index_save(entries)
    return entries


def reflatent_cache_lookup(fp):
    """检索腿（内核 §7 lookup 面·载体二实例名）：指纹字面全等＋该条目全部
    keys 落盘件存在性点验全中＝命中→keys；否则 miss→None（存在性谓词＝isfile
    具名点验）。不做模糊/部分/近似命中（内核 §4 命中语义律）。命中同时刷新
    ts（最后使用＝LRU 依据·锁内演出）。读失败＝None（缺位不猜＝只紧不松）。"""
    if not fp:
        return None
    with _REFLATENT_LOCK:
        entries = _reflatent_index_load()
        ent = entries.get(fp)
        if not isinstance(ent, dict):
            return None
        keys = ent.get("keys") or {}
        if not keys:
            return None
        for p in keys.values():
            if not os.path.isfile(p):
                return None             # §3 缺位自愈＝判缺重演腿
        ent["ts"] = int(time.time())    # 最后使用刷新（锁内）
        _reflatent_index_save(entries)
        return dict(keys)


def reflatent_cache_store(fp, keys, nbytes):
    """入库腿（内核 §7 store 面·载体二实例名＝含 §5.4 前置检查与拒存降级）：
    锁内演出＝①盘可用读数（读失败 None＝拒存）②free ≥ 待存体积＋安全垫？不足
    →先触回收腿→复读→仍不足→拒存（该条目不落缓存＋该发走现路照常执行＝一行
    具名归因 reflatent refuse-store；禁因缓存面炸任务面＝任务面零扰动）
    ③过检查→写行 {keys,bytes,ts,sig}（sig＝消费者侧图签名关联字段＝内核只存
    不释义）→回收四腿演出。落盘件本体由调用方先落缓存根（本腿＝索引面）。
    拒存不锁后续发（下发现场复判＝事件驱动沿册）。返回 True=存入／False=拒存。"""
    if not fp or not keys:
        return False
    now = int(time.time())
    with _REFLATENT_LOCK:
        free = reflatent_disk_free()
        need = int(nbytes or 0)
        if free is None or free < need + REFLATENT_SAFETY_PAD_B:
            _reflatent_sweep_locked(now)        # 先回收再复读（C-4 序列沿制）
            free = reflatent_disk_free()
            if free is None or free < need + REFLATENT_SAFETY_PAD_B:
                print("[gateway] reflatent refuse-store @fp=%s free=%s "
                      "need=%s" % (fp, free, need + REFLATENT_SAFETY_PAD_B),
                      flush=True)
                return False                    # 拒存降级＝任务面零扰动
        entries = _reflatent_index_load()
        ent = entries.get(fp)
        if isinstance(ent, dict):
            keep = set(keys.values())
            for p in (ent.get("keys") or {}).values():
                if p not in keep:
                    try:
                        os.remove(p)            # 同 fp 覆写＝旧具名件点删
                    except OSError:
                        pass
        entries[fp] = {"keys": dict(keys), "bytes": int(nbytes or 0),
                       "ts": now,
                       "sig": ent.get("sig") if isinstance(ent, dict) else None}
        _reflatent_index_save(entries)
        _reflatent_sweep_locked(now)            # 回收四腿＝事件驱动
        return True


# ===========================================================================
# rev-DITOUT（TK-FEAT-DITOUT-20261219-1）＝跨会话输入 hash 缓存命中机制
# · 载体三（D→V 桥面扣押 DiT 采样段产出物跨请求保温）适配层：开关装载腿＋
# 容量配置装载腿＋盘可用读数腿＋索引检索/入库腿（含回收四界与 store 前置
# 检查拒存降级）＝载体一 cond_cache／载体二 reflatent_cache 九腿**代码分立
# 实例**（票裁定一＝内核规格层共用、函数实例分立＝两载体全部
# `_condcache_*`/`cond_cache_*`/`_reflatent_*`/`reflatent_cache_*` 腿零改＝
# G-D6 哈希恒等钉；调用复用＝_condcache_presweep_presubmit／
# _condcache_file_digest／_reflatent_fv_line／cond_fingerprint 体零改）。
# 内核规格真源＝docs/cond-cache-kernel-spec.md（Part A 后端无关内核＋
# Part B 载体接口位＝只指不搬·sha 76efb63b 零触）；本节＝载体三实例面＝缓存
# 根 GATEWAY_WORK/cache/ditout_cache/（运行时缓存面专属目录＝与 output/ 产出
# 面物理分离＝内核要素⑤；索引 index.json 同根＝单一真相源＝缓存根；与
# cache/cond_cache/、cache/reflatent_cache/ 零共目录零共锁零共索引）。
# 开关与容量两节正交＝ditout_cache.value 总闸（出厂 false＝零流量＝J-1 甲案
# ＝G-D4）、ditout_cache_cap.value 容量配置项（缺省 0＝自动派生态＝§5.2）。
# 扣押/命中全在网关中转腿面（裁定三白纸）＝零新桥节点、零新注入号：D 段
# save 桥（recipe save_id）本就在位＝扣押＝搬运腿加拍复制缓存根；命中＝
# 保温件复制 input 根 flat 当发瞬时件→b_path 按名替换→_ab_leg_b 现腿零改
# ＝D/A 段整段零提交（legs 面无 ("A"/"D") 行＋DiT lane 提交计数归零＝G-D2
# 主机械判点）。
# 话术契约（票 §④ 红线四条）＝宣「命中返回上次产出物」不宣「等价重算/必同」
# ＝GPU 非严格位级确定＝同 key 重烧产物可微差＝保温语义本体＝契约面如实登记；
# 命中率不承诺（输入面字面全等才命中）；同名换血属运维事件＝清缓存根即净＝
# 零 stat 腿零设防（用户裁白纸）。
# ===========================================================================

# 内核缺省值册（规格件 §8＝均 tests 夹具面可 monkeypatch）＋载体三实例常量
# 命名（裁定一具名册＝沿载体一 CONDCACHE_*／载体二 REFLATENT_* 形制逐字）。
# 单枚 latent 体积大于载体一/二维度＝容量实态候开闸后读数另宣＝本票不预调
# （YAGNI＝cap 可配沿册＝票 §④ 回收缺省值册行照落）。
DITOUT_TTL_S = 259200           # 72h（内核 §8 常量）
DITOUT_MAX_ENTRIES = 64         # 条目数界（内核 §8 常量）
DITOUT_MAX_TOTAL_B = 8589934592     # 8 GiB＝Σbytes 静态护城河项
DITOUT_SAFETY_PAD_B = 4294967296    # 4 GiB 安全垫（常量）
DITOUT_VERSION = 1              # 索引版本键 {"__v__":1}＝不合＝空索引全 miss
                                # 自然重演＝零迁移零清盘工序（内核 §3 沿制）
DITOUT_ROOT = os.path.join(env.work_dir(), "cache", "ditout_cache")
os.makedirs(DITOUT_ROOT, exist_ok=True)
_DITOUT_INDEX_FILE = os.path.join(DITOUT_ROOT, "index.json")
_DITOUT_LOCK = threading.Lock()   # 本索引专属锁（三族各立零共锁沿册律＝
                                  # _CONDCACHE_LOCK/_REFLATENT_LOCK 先例＝非复用）
_DITOUT_SWITCH_CACHE = None    # (path,(mtime_ns,size)|None,value|None,why|None)
_DITOUT_SWITCH_STAMP = None    # print-once 归因族沿 *_REJECT_STAMP 先例
_DITOUT_CAP_CACHE = None       # 同形制＝(path,guard,int|None,why|None)
_DITOUT_CAP_STAMP = None
_DITOUT_KEEP_PREFIX = "facade_dfp_"   # 保温落盘件名族（缓存根内＝facade_dfp_
                                      # <fp>.latent＝网关自定名＝推定名由构造成立）


def ditout_switch_face():
    """载体三总闸装载腿（内核 Part B §12 附挂节 ditout_cache.value＝沿
    cond_cache_switch_face/_split_switch_face/reflatent_switch_face mtime 守卫
    形制逐字＝(mtime_ns,size) 守卫缓存＝命中一次 os.stat 零开零解析＝热改随
    下一守卫拍生效 ≤5s；真源＝申报面 ditout_cache.value＝_plugin_decl.
    DECLARATION_PATH 装载器同文件零第二源）。缺节/缺键/非布尔＝last-good 优先、
    无 good＝缺省 False（出厂零流量＝G-D4）＋一行归因 print-once＝禁静默猜值。"""
    global _DITOUT_SWITCH_CACHE, _DITOUT_SWITCH_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _DITOUT_SWITCH_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else False   # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("ditout_cache") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool):
                value = v
            else:
                why = "ditout_cache section absent or value not bool"
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（F-4 族＝坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _DITOUT_SWITCH_STAMP != stamp:
            print("[gateway] ditout-cache face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default False"), flush=True)
            _DITOUT_SWITCH_STAMP = stamp
    else:
        _DITOUT_SWITCH_STAMP = None
    _DITOUT_SWITCH_CACHE = (path, guard, good, why)
    return good if good is not None else False


def ditout_cap_face():
    """载体三容量配置项装载腿（沿 cond_cache_cap_face/reflatent_cap_face
    mtime 守卫形制逐字）：读申报段 ditout_cache_cap.value＝非负整数闸（0 合法
    ＝自动派生态＝内核 §5.2 缺省派生规则在 ditout_effective_cap 演出）。
    非整数/负值/非对象＝装载腿拒＝last-good 优先、无 good＝0（＝自动派生）＋
    print-once 归因＝禁真值性猜值沿册；节缺位/value 缺位＝缺省 0（缺位不猜）。"""
    global _DITOUT_CAP_CACHE, _DITOUT_CAP_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None
    cache = _DITOUT_CAP_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else 0
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("ditout_cache_cap") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool) or not isinstance(v, int) or v < 0:
                why = "ditout_cache_cap section absent or value not " \
                      "non-negative int"
            else:
                value = v
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧
    if why is not None:
        stamp = (path, guard, why)
        if _DITOUT_CAP_STAMP != stamp:
            print("[gateway] ditout-cache cap face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default 0 = auto derived"), flush=True)
            _DITOUT_CAP_STAMP = stamp
    else:
        _DITOUT_CAP_STAMP = None
    _DITOUT_CAP_CACHE = (path, guard, good, why)
    return good if good is not None else 0


def ditout_disk_free():
    """盘可用读数腿（内核 §5.5 水位读数同盘律＝读数盘＝落盘目标盘＝载体三
    缓存根所在盘）：shutil.disk_usage(缓存根).free（标准库·单路径 stat 族
    读数非列举＝禁扫盘反验注沿 G-K9 口径）；读失败＝None＝该发不可缓存
    （缺位不猜律＝只紧不松）；tests 夹具面 monkeypatch 垫点（G-D7 场景三）。"""
    try:
        return shutil.disk_usage(DITOUT_ROOT).free
    except Exception:
        return None


def ditout_effective_cap():
    """有效容量上界＝§5.2 缺省派生规则（cap>0＝用配置值；cap=0＝自动派生
    max(0, min(盘可用 − 安全垫, 静态护城河))）。配置值不豁免安全垫＝仍受
    store 前置检查约束（载体一 rev-2 C-2 白纸沿制）。"""
    cap = ditout_cap_face()
    if cap > 0:
        return cap
    free = ditout_disk_free()
    if free is None:
        return 0                        # 读数缺位＝不可缓存腿在调用方承接
    return max(0, min(free - DITOUT_SAFETY_PAD_B, DITOUT_MAX_TOTAL_B))


def _ditout_index_load():
    """索引读腿（锁内调用＝内核 §3 体例）：单文件 index.json＋版本键 __v__
    不合＝空索引全 miss 自然重演（零迁移零清盘工序）；读失败/坏 JSON＝空索引
    （缺位不猜＝索引只是寻址面＝落盘件本身＝唯一真相源）。"""
    try:
        with open(_DITOUT_INDEX_FILE, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception:
        return {}
    if not isinstance(doc, dict) or doc.get("__v__") != DITOUT_VERSION:
        return {}
    entries = doc.get("entries")
    return entries if isinstance(entries, dict) else {}


def _ditout_index_save(entries):
    """索引写腿＝tmp＋os.replace 原子形制（载体一 _condcache_index_save 先例
    逐字＝内核 §3 原子写）；锁内调用（专属锁 _DITOUT_LOCK）。"""
    doc = {"__v__": DITOUT_VERSION, "entries": entries}
    tmp = _DITOUT_INDEX_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    os.replace(tmp, _DITOUT_INDEX_FILE)


def _ditout_sweep_locked(now):
    """回收四界（内核 §5.3 事件驱动＝store 后演出＋store 前置不足时预触＝
    §5.4）：①落盘件缺位（isfile 点验）→ 具名删行；②TTL 过期 → 删行＋删文件；
    ③条目数 > MAX_ENTRIES 或 Σbytes > min(静态护城河, 有效 cap) → 按 ts 最旧
    LRU 淘汰至界内；④水位界腿＝store 前置检查承接（cap 界并入 ③ 演出面）。
    删除＝索引具名点删＋该条目 keys 具名删文件＝禁扫盘三族零新面沿册。
    水位分账＝本缓存根读数（三载体四界共用形制＝cap 节各立＝票裁定一）。
    同名换血属运维事件＝清缓存根即净＝本腿不加 stat/mtime/内容再校验族
    （用户裁白纸＝票 §④ 换血风险零设防行照落）。"""
    entries = _ditout_index_load()
    total_b = 0
    changed = False
    for fp in sorted(entries):
        ent = entries[fp] or {}
        keys = ent.get("keys") or {}
        if any(not os.path.isfile(p) for p in keys.values()):
            entries.pop(fp, None)       # ① 缺位点删（文件已不在＝零删文件腿）
            changed = True
            continue
        ts = ent.get("ts") or 0
        if now - ts > DITOUT_TTL_S:     # ② TTL 过期
            for p in keys.values():
                try:
                    os.remove(p)
                except OSError:
                    pass
            entries.pop(fp, None)
            changed = True
            continue
        total_b += ent.get("bytes") or 0
    if changed:
        _ditout_index_save(entries)
    # ③ 条目数/Σbytes（含有效 cap 界）LRU 淘汰至界内
    cap = ditout_effective_cap()
    while entries and (len(entries) > DITOUT_MAX_ENTRIES
                       or (total_b > 0 and (total_b > DITOUT_MAX_TOTAL_B
                                            or total_b > cap))):
        oldest = min(sorted(entries),
                     key=lambda f: ((entries[f] or {}).get("ts") or 0, f))
        ent = entries.pop(oldest) or {}
        for p in ((ent.get("keys") or {}).values()):
            try:
                os.remove(p)
            except OSError:
                pass
        total_b -= ent.get("bytes") or 0
        changed = True
    if changed:
        _ditout_index_save(entries)
    return entries


def ditout_cache_lookup(fp):
    """检索腿（内核 §7 lookup 面·载体三实例名）：指纹字面全等＋该条目全部
    keys 落盘件存在性点验全中＝命中→keys；否则 miss→None（存在性谓词＝isfile
    具名点验）。不做模糊/部分/近似命中（内核 §4 命中语义律）。命中同时刷新
    ts（最后使用＝LRU 依据·锁内演出）。读失败＝None（缺位不猜＝只紧不松）。"""
    if not fp:
        return None
    with _DITOUT_LOCK:
        entries = _ditout_index_load()
        ent = entries.get(fp)
        if not isinstance(ent, dict):
            return None
        keys = ent.get("keys") or {}
        if not keys:
            return None
        for p in keys.values():
            if not os.path.isfile(p):
                return None             # §3 缺位自愈＝判缺重演腿
        ent["ts"] = int(time.time())    # 最后使用刷新（锁内）
        _ditout_index_save(entries)
        return dict(keys)


def ditout_cache_store(fp, keys, nbytes):
    """入库腿（内核 §7 store 面·载体三实例名＝含 §5.4 前置检查与拒存降级）：
    锁内演出＝①盘可用读数（读失败 None＝拒存）②free ≥ 待存体积＋安全垫？不足
    →先触回收腿→复读→仍不足→拒存（该条目不落缓存＋该发现路照常执行＝一行
    具名归因 ditout refuse-store；禁因缓存面炸任务面＝任务面零扰动＝该发
    success 并存＝G-D7 场景二）③过检查→写行 {keys,bytes,ts,sig}（sig＝消费者
    侧图签名关联字段＝内核只存不释义）→回收四界演出。落盘件本体由调用方先落
    缓存根（本腿＝索引面）。拒存不锁后续发（下发现场复判＝事件驱动沿册）。
    返回 True=存入／False=拒存。"""
    if not fp or not keys:
        return False
    now = int(time.time())
    with _DITOUT_LOCK:
        free = ditout_disk_free()
        need = int(nbytes or 0)
        if free is None or free < need + DITOUT_SAFETY_PAD_B:
            _ditout_sweep_locked(now)           # 先回收再复读（C-4 序列沿制）
            free = ditout_disk_free()
            if free is None or free < need + DITOUT_SAFETY_PAD_B:
                print("[gateway] ditout refuse-store @fp=%s free=%s "
                      "need=%s" % (fp, free, need + DITOUT_SAFETY_PAD_B),
                      flush=True)
                return False                    # 拒存降级＝任务面零扰动
        entries = _ditout_index_load()
        ent = entries.get(fp)
        if isinstance(ent, dict):
            keep = set(keys.values())
            for p in (ent.get("keys") or {}).values():
                if p not in keep:
                    try:
                        os.remove(p)            # 同 fp 覆写＝旧具名件点删
                    except OSError:
                        pass
        entries[fp] = {"keys": dict(keys), "bytes": int(nbytes or 0),
                       "ts": now,
                       "sig": ent.get("sig") if isinstance(ent, dict) else None}
        _ditout_index_save(entries)
        _ditout_sweep_locked(now)               # 回收四界＝事件驱动
        return True


# ===========================================================================
# rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1）＝跨会话输入 hash 缓存命中机制
# · 载体一（ComfyUI 分段 cond 桥）适配层：开关装载腿＋容量配置装载腿＋盘可用
# 读数腿＋索引检索/入库腿（含回收四腿与 store 前置检查拒存降级）。
# 内核规格真源＝docs/cond-cache-kernel-spec.md（Part A 后端无关内核＋
# Part B 适配层名册）；本节＝Part B §9 载体实例面（J-2 甲案缓存根＝
# GATEWAY_WORK/cache/cond_cache/＝运行时缓存面专属目录＝与 output/ 产出面物理
# 分离＝内核要素⑤；索引 index.json 同根＝单一真相源＝缓存根）。
# 内核三腿名钉死（S-4 钉值＝执行窗不自选）＝cond_fingerprint（split_rules.py
# 随件）／cond_cache_lookup／cond_cache_store；开关与容量两节正交＝cond_cache.
# value 总闸（缺省 false＝出厂零流量＝G-K7）、cond_cache_cap.value 容量配置项
# （缺省 0＝自动派生态＝§5.2 缺省派生规则）。
# ===========================================================================

# 内核缺省值册（规格件 §8＝均 tests 夹具面可 monkeypatch）＋载体实例常量命名
# （Part B §9.4）：TTL／条目数＝常量；SAFETY_PAD＝安全垫常量（参与派生）；
# MAX_TOTAL_B＝rev-2 降格注记＝派生公式静态护城河项（用户未给 cap 面值时拍值
# 与派生值取小＝现网既有拍值不劣化＝非内核判据本体）。
CONDCACHE_TTL_S = 259200          # 72h（内核 §8 常量）
CONDCACHE_MAX_ENTRIES = 64        # 条目数界（内核 §8 常量）
CONDCACHE_MAX_TOTAL_B = 8589934592    # 8 GiB＝Σbytes 静态护城河项（rev-2 C-2）
CONDCACHE_SAFETY_PAD_B = 4294967296   # 4 GiB 安全垫（rev-2 C-2 常量）
CONDCACHE_VERSION = 1             # 索引版本键 {"__v__":1}＝不合＝空索引全 miss
                                  # 自然重演＝零迁移零清盘工序（内核 §3 沿
                                  # RECIPE_VERSION 语义）
CONDCACHE_ROOT = os.path.join(env.work_dir(), "cache", "cond_cache")
os.makedirs(CONDCACHE_ROOT, exist_ok=True)
_CONDCACHE_INDEX_FILE = os.path.join(CONDCACHE_ROOT, "index.json")
_CONDCACHE_LOCK = threading.Lock()   # 本索引专属锁（三锁各族独立零共锁沿册律＝
                                     # _ADMIN_WRITE_LOCK 先例＝非复用）
_CONDCACHE_SWITCH_CACHE = None   # (path,(mtime_ns,size)|None,value|None,why|None)
_CONDCACHE_SWITCH_STAMP = None   # print-once 归因族沿 *_REJECT_STAMP 先例
_CONDCACHE_CAP_CACHE = None      # 同形制＝(path,guard,int|None,why|None)
_CONDCACHE_CAP_STAMP = None
_COND_EMBED_PREFIX = "facade_cfp_"    # 保温落盘件名族（缓存根内·J-2 甲案）
# 命中侧毒指纹名单门（TK-MAINT-CONDCACHE-POISON-20261224-1 §②-1 方案甲·
# C-2 裁定）：命中侧纵深防御＝清盘外第二道门——既有毒条目 e0d8 在索引内
# 仍可被命中（第六型只挡新发 fp），名单门在 cond_cache_lookup 锁外早退挡其
# 复发。开集：后续毒指纹随票追加；面值与工具 condcache_purge_tool.py
# POISON_FP_LIST 同值——双真源须双笔同改，禁单改其一。
CONDCACHE_POISON_FP = frozenset({"e0d8c7215f43e47ae819ed88"})


def cond_cache_switch_face():
    """载体一总闸装载腿（内核 Part B §9.4＝沿 _split_switch_face mtime 守卫
    形制逐字＝(mtime_ns,size) 守卫缓存＝命中一次 os.stat 零开零解析＝热改随
    下一守卫拍生效 ≤5s；真源＝申报面 cond_cache.value＝_plugin_decl.
    DECLARATION_PATH 装载器同文件零第二源）。缺节/缺键/非布尔＝last-good 优先、
    无 good＝缺省 False（出厂零流量＝G-K7）＋一行归因 print-once＝禁静默猜值。"""
    global _CONDCACHE_SWITCH_CACHE, _CONDCACHE_SWITCH_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _CONDCACHE_SWITCH_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else False   # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("cond_cache") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool):
                value = v
            else:
                why = "cond_cache section absent or value not bool"
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（F-4 族＝坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _CONDCACHE_SWITCH_STAMP != stamp:
            print("[gateway] cond-cache face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default False"), flush=True)
            _CONDCACHE_SWITCH_STAMP = stamp
    else:
        _CONDCACHE_SWITCH_STAMP = None
    _CONDCACHE_SWITCH_CACHE = (path, guard, good, why)
    return good if good is not None else False


def cond_cache_cap_face():
    """载体一容量配置项装载腿（rev-2 C-1＝沿 _split_switch_face mtime 守卫
    形制逐字）：读申报段 cond_cache_cap.value＝非负整数闸（0 合法＝自动派生
    态＝内核 §5.2 缺省派生规则在 cond_cache_effective_cap 演出）。非整数/负值/
    非对象＝装载腿拒＝last-good 优先、无 good＝0（＝自动派生）＋print-once
    归因＝禁真值性猜值沿册；节缺位/value 缺位＝缺省 0（缺位不猜）。"""
    global _CONDCACHE_CAP_CACHE, _CONDCACHE_CAP_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None
    cache = _CONDCACHE_CAP_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else 0
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("cond_cache_cap") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool) or not isinstance(v, int) or v < 0:
                why = "cond_cache_cap section absent or value not " \
                      "non-negative int"
            else:
                value = v
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧
    if why is not None:
        stamp = (path, guard, why)
        if _CONDCACHE_CAP_STAMP != stamp:
            print("[gateway] cond-cache cap face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default 0 = auto derived"), flush=True)
            _CONDCACHE_CAP_STAMP = stamp
    else:
        _CONDCACHE_CAP_STAMP = None
    _CONDCACHE_CAP_CACHE = (path, guard, good, why)
    return good if good is not None else 0


def cond_cache_disk_free():
    """盘可用读数腿（rev-2 C-3＝内核 §5.5 水位读数同盘律＝读数盘＝落盘目标盘
    ＝缓存根所在盘）：shutil.disk_usage(缓存根).free（标准库·单路径 stat 族
    读数非列举＝禁扫盘反验注沿 G-K3）；读失败＝None＝该发不可缓存（缺位不猜
    律＝只紧不松）；tests 夹具面 monkeypatch 垫点（G-K9）。"""
    try:
        return shutil.disk_usage(CONDCACHE_ROOT).free
    except Exception:
        return None


def cond_cache_effective_cap():
    """有效容量上界＝§5.2 缺省派生规则（cap>0＝用配置值；cap=0＝自动派生
    max(0, min(盘可用 − 安全垫, 静态护城河))）。配置值不豁免安全垫＝仍受
    store 前置检查约束（rev-2 C-2 白纸）。"""
    cap = cond_cache_cap_face()
    if cap > 0:
        return cap
    free = cond_cache_disk_free()
    if free is None:
        return 0                        # 读数缺位＝不可缓存腿在调用方承接
    return max(0, min(free - CONDCACHE_SAFETY_PAD_B, CONDCACHE_MAX_TOTAL_B))


def _condcache_index_load():
    """索引读腿（锁内调用＝内核 §3 体例）：单文件 index.json＋版本键 __v__
    不合＝空索引全 miss 自然重演（零迁移零清盘工序）；读失败/坏 JSON＝空索引
    （缺位不猜＝索引只是寻址面＝落盘件本身＝唯一真相源）。"""
    try:
        with open(_CONDCACHE_INDEX_FILE, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception:
        return {}
    if not isinstance(doc, dict) or doc.get("__v__") != CONDCACHE_VERSION:
        return {}
    entries = doc.get("entries")
    return entries if isinstance(entries, dict) else {}


def _condcache_index_save(entries):
    """索引写腿＝tmp＋os.replace 原子形制（recipes store 先例逐字＝内核 §3
    原子写＝tmp＋rename 类形制）；锁内调用（专属锁 _CONDCACHE_LOCK）。"""
    doc = {"__v__": CONDCACHE_VERSION, "entries": entries}
    tmp = _CONDCACHE_INDEX_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    os.replace(tmp, _CONDCACHE_INDEX_FILE)


def _condcache_sweep_locked(now):
    """回收四腿（内核 §5.3 事件驱动＝store 后演出＋store 前置不足时预触＝
    §5.4）：①落盘件缺位（isfile 点验）→ 具名删行；②TTL 过期 → 删行＋删文件；
    ③条目数 > MAX_ENTRIES 或 Σbytes > min(静态护城河, 有效 cap) → 按 ts 最旧
    LRU 淘汰至界内；④水位界腿＝store 前置检查承接（cap 界并入 ③ 演出面）。
    删除＝索引具名点删＋该条目 keys 具名删文件＝禁扫盘三族零新面沿册。"""
    entries = _condcache_index_load()
    total_b = 0
    changed = False
    for fp in sorted(entries):
        ent = entries[fp] or {}
        keys = ent.get("keys") or {}
        if any(not os.path.isfile(p) for p in keys.values()):
            entries.pop(fp, None)       # ① 缺位点删（文件已不在＝零删文件腿）
            changed = True
            continue
        ts = ent.get("ts") or 0
        if now - ts > CONDCACHE_TTL_S:  # ② TTL 过期
            for p in keys.values():
                try:
                    os.remove(p)
                except OSError:
                    pass
            entries.pop(fp, None)
            changed = True
            continue
        total_b += ent.get("bytes") or 0
    if changed:
        _condcache_index_save(entries)
    # ③ 条目数/Σbytes（含有效 cap 界）LRU 淘汰至界内
    cap = cond_cache_effective_cap()
    while entries and (len(entries) > CONDCACHE_MAX_ENTRIES
                       or (total_b > 0 and (total_b > CONDCACHE_MAX_TOTAL_B
                                            or total_b > cap))):
        oldest = min(sorted(entries),
                     key=lambda f: ((entries[f] or {}).get("ts") or 0, f))
        ent = entries.pop(oldest) or {}
        for p in ((ent.get("keys") or {}).values()):
            try:
                os.remove(p)
            except OSError:
                pass
        total_b -= ent.get("bytes") or 0
        changed = True
    if changed:
        _condcache_index_save(entries)
    return entries


def cond_cache_lookup(fp):
    """检索腿（内核三腿名钉死 S-4·§7 lookup 面）：指纹字面全等＋该条目全部
    keys 落盘件存在性点验全中＝命中→keys；否则 miss→None（存在性谓词＝isfile
    具名点验＝内核「谓词由适配层供」在本载体的落地）。不做模糊/部分/近似命中
    （内核 §4 命中语义律）。命中同时刷新 ts（最后使用＝LRU 依据·锁内演出）。
    读失败＝None（缺位不猜＝只紧不松）。"""
    if not fp:
        return None
    if fp in CONDCACHE_POISON_FP:  # 名单门（锁外早退·不刷新 ts·不写索引）
        print("[gateway] condcache lookup refused: poison fp=%s" % fp)
        return None
    with _CONDCACHE_LOCK:
        entries = _condcache_index_load()
        ent = entries.get(fp)
        if not isinstance(ent, dict):
            return None
        keys = ent.get("keys") or {}
        if not keys:
            return None
        for p in keys.values():
            if not os.path.isfile(p):
                return None             # §3 缺位自愈＝判缺重演腿
        ent["ts"] = int(time.time())    # 最后使用刷新（锁内）
        _condcache_index_save(entries)
        return dict(keys)


def cond_cache_scalars_lookup(fp):
    """scalars 读腿（TK-FEAT-SCALAR-RETURN-20261224-1·设计件 §7.3 归属
    回传票）：命中侧 scalar_return 改写消费面——返索引条目 `scalars` 子面
    {edge_key: scalar} 的 dict 副本；无条目 / 无 scalars 子面（存量条目）/
    scalars 非 dict → None（缺位不猜＝调用方 hard_fail 零 D 腿提交，禁回退
    T 腿重跑）。纯只读：不刷新 ts、不写索引（cond_cache_lookup 命中侧已刷新
    ts——两腿语义分层：keys 命中判据零触，scalars 只是读索引条目随附面）。
    毒指纹名单门在 cond_cache_lookup 锁外早退先行——本腿只被 lookup 命中
    后调用，毒 fp 不会到达（双保险沿门面语义：本腿不重复名单判定＝命中
    语义唯一在 lookup）。"""
    if not fp:
        return None
    with _CONDCACHE_LOCK:
        ent = (_condcache_index_load() or {}).get(fp)
        if not isinstance(ent, dict):
            return None
        scalars = ent.get("scalars")
        if not isinstance(scalars, dict) or not scalars:
            return None
        return dict(scalars)


def cond_cache_store(fp, keys, nbytes, scalars=None, sm=None):
    """入库腿（内核三腿名钉死 S-4·§7 store 面＝含 §5.4 前置检查与拒存降级）：
    锁内演出＝①盘可用读数（读失败 None＝拒存）②free ≥ 待存体积＋安全垫？不足
    →先触回收腿→复读→仍不足→拒存（该条目不落缓存＋该发走现 tag 路照常执行
    ＝一行具名归因 condcache refuse-store；禁因缓存面炸任务面＝任务面零扰动）
    ③过检查→写行 {keys,bytes,ts,sig}（sig＝消费者侧图签名关联字段＝内核只存
    不释义）→回收四腿演出。落盘件本体由调用方先落缓存根（本腿＝索引面）。
    拒存不锁后续发（下发现场复判＝事件驱动沿册）。返回 True=存入／False=拒存。
    TE-SM-ADAPT v3 §二-6：sm 可选参＝T 宿主 sm 写索引行（与产物头部声明
    te_sm 同源同值、全部配方一律写不分流）；仅观测面、只写不读于比对关；
    sm 缺位（None）时保留既有条目的 sm 键（不丢旧观测值·新条目不写键
    存量形制零漂移）。"""
    if not fp or not keys:
        return False
    now = int(time.time())
    with _CONDCACHE_LOCK:
        free = cond_cache_disk_free()
        need = int(nbytes or 0)
        if free is None or free < need + CONDCACHE_SAFETY_PAD_B:
            _condcache_sweep_locked(now)        # 先回收再复读（C-4 序列）
            free = cond_cache_disk_free()
            if free is None or free < need + CONDCACHE_SAFETY_PAD_B:
                print("[gateway] condcache refuse-store @fp=%s free=%s "
                      "need=%s" % (fp, free, need + CONDCACHE_SAFETY_PAD_B),
                      flush=True)
                return False                    # 拒存降级＝任务面零扰动
        entries = _condcache_index_load()
        ent = entries.get(fp)
        if isinstance(ent, dict):
            keep = set(keys.values())
            for p in (ent.get("keys") or {}).values():
                if p not in keep:
                    try:
                        os.remove(p)            # 同 fp 覆写＝旧具名件点删
                    except OSError:
                        pass
        # TK-FEAT-SCALAR-RETURN-20261224-1：scalars 子面（键=cfp·值={edge_key:
        # scalar}）仅 scalar_return 且 rewrites 非空时传入；缺省 / 空 → 条目
        # 无 scalars 键（存量条目形制零漂移·命中侧读腿返 None → hard_fail）。
        # TE-SM-ADAPT v3 §二-6：sm 在位 → 索引行写 sm（观测面·只写不读）；
        # sm 缺位（None）时保留既有条目的 sm 键（不丢旧观测值·新条目不写
        # 键存量形制零漂移）——重跑成功但 T 宿主 sm 档案缺位时亦然，
        # 观测面旧值保留、比对关只读头部不受影响。
        _sm_keep = sm if sm is not None else (ent.get("sm")
                                              if isinstance(ent, dict)
                                              and isinstance(ent.get("sm"), str)
                                              else None)
        entries[fp] = {"keys": dict(keys), "bytes": int(nbytes or 0),
                       "ts": now,
                       "sig": ent.get("sig") if isinstance(ent, dict) else None,
                       **({"scalars": dict(scalars)}
                          if isinstance(scalars, dict) and scalars else {}),
                       **({"sm": _sm_keep} if _sm_keep else {})}
        _condcache_index_save(entries)
        _condcache_sweep_locked(now)            # 回收四腿＝事件驱动
        return True


def _writeback_attribution(line):
    """写回归因行落盘镜像（TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1
    §②-4·修订 1 B2）：stdout print 逐字保留之外 append 一行至
    CONDCACHE_ROOT 同父级派生的 writeback-attribution.log——CONDCACHE_ROOT
    本身即由 env.work_dir() 经 GATEWAY_WORK 派生，helper 只读模块级
    CONDCACHE_ROOT 一处（禁另读 env.work_dir()·防加载时序下两读数分叉）。
    只取证不改任务面：写失败静默不 raise。"""
    try:
        with open(os.path.join(CONDCACHE_ROOT,
                               "writeback-attribution.log"), "a",
                  encoding="utf-8") as f:
            f.write(line + "\n")
            f.flush()
    except Exception:
        pass


def _condcache_presweep_presubmit(paths):
    """预清理腿（票 §②-2＝推定落盘名恰一点删 os.remove(isfile)＝消「指纹名
    复用 × 原生 counter 自增」推定名失准＝指纹命名下 `_00001` 推定由构造成立）。
    具名点删＝禁扫盘三族沿册。"""
    for p in paths:
        if os.path.isfile(p):
            try:
                os.remove(p)
            except OSError:
                pass


def _read_te_sm(path):
    """TE-SM-ADAPT v3 §二-4 读声明：读 8 字节小端头长＋头部 JSON →
    `__metadata__.get("te_sm")`；任何异常（文件缺位/截断/JSON 坏形/
    __metadata__ 非 dict）→ None（声明缺失·缺位不猜）。比对关唯一声明
    读入口——只读产物头部，索引行 sm 不参与判定（§二-6 / C-5）。"""
    try:
        with open(path, "rb") as f:
            raw_hlen = f.read(8)
            if len(raw_hlen) < 8:
                return None
            hlen = struct.unpack("<Q", raw_hlen)[0]
            hdr_raw = f.read(hlen)
            if len(hdr_raw) < hlen:
                return None
        hdr = json.loads(hdr_raw.decode("utf-8"))
        if not isinstance(hdr, dict):
            return None
        meta = hdr.get("__metadata__")
        if not isinstance(meta, dict):
            return None
        v = meta.get("te_sm")
        return v if isinstance(v, str) and v else None
    except Exception:
        return None


def _stamp_te_sm(dst, sm):
    """TE-SM-ADAPT v3 §二-4 盖章：读头长＋头部 JSON → `__metadata__`
    增/覆 `te_sm` 键（其余键键值逐字保留；序列化键序/空白可变、JSON
    语义不变）→ 紧凑序列化重算头长 → 写回 8 字节头长＋新头部＋原张量
    段流式拷贝。`data_offsets` 与张量段逐位不变（data_offsets 相对张量
    段起点·头长平移只移绝对位置）。异常 → 不盖章＋归因行（不 raise）；
    盖章失败落盘半写由 tmp 同目录重命名原子替换规避（tmp 残留点删）。"""
    try:
        with open(dst, "rb") as f:
            raw_hlen = f.read(8)
            if len(raw_hlen) < 8:
                raise ValueError("header too short")
            hlen = struct.unpack("<Q", raw_hlen)[0]
            hdr_raw = f.read(hlen)
            if len(hdr_raw) < hlen:
                raise ValueError("header truncated")
            tensor_start = 8 + hlen
        hdr = json.loads(hdr_raw.decode("utf-8"))
        if not isinstance(hdr, dict):
            raise ValueError("header not a dict")
        meta = hdr.get("__metadata__")
        if not isinstance(meta, dict):
            meta = {}
            hdr["__metadata__"] = meta
        meta["te_sm"] = sm
        new_hdr = json.dumps(hdr, separators=(",", ":"),
                             ensure_ascii=False).encode("utf-8")
        tmp = dst + ".te-sm-tmp"
        with open(dst, "rb") as src, open(tmp, "wb") as out:
            out.write(struct.pack("<Q", len(new_hdr)))
            out.write(new_hdr)
            src.seek(tensor_start)
            shutil.copyfileobj(src, out, 1024 * 1024)
        os.replace(tmp, dst)
    except Exception as exc:
        try:
            if os.path.isfile(dst + ".te-sm-tmp"):
                os.remove(dst + ".te-sm-tmp")
        except OSError:
            pass
        print("[gateway] te-sm-adapt stamp failed: %s @%s (%s)"
              % (sm, dst, str(exc)[:200]), flush=True)


def _te_sm_declared_ok(cond_dst, d_sm):
    """观测面声明全等判据（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 Q1 甲）：
    cond_dst 逐枚读头部 te_sm，全部非 None 且与 d_sm 全等 → True；任一
    缺失/不等 → False。纯读 helper，零执行副作用——观测函数据此分支落
    归因行（全等/不等/缺失），不再处置重跑/炸穿。"""
    for p in cond_dst:
        v = _read_te_sm(p)
        if v is None or v != d_sm:
            return False
    return True


def _te_sm_observe(job, recipe, lane, cond_dst, ar_te):
    """TE-SM-ADAPT 去拦观测面（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 Q1 甲
    ＋Q2 ①现位保留）：rewrite_arch_suffix 与 _gauge_pre 之间、D 腿 _submit
    之前调用。读全部 cond_dst 当发件头部声明 vs D 宿主 sm（_host_sm 同
    源）后只落一行归因——全等 / 不等漂移 / 缺失 / D sm 缺位 skip 四支，
    前缀沿用现行 te-sm-adapt 形制（compare → observe）。适配是 best-effort
    一致性观测、不是准入门：本函数永不 raise、永不递归、永不删件、零写
    执行状态（job / dg / cond_dst / emb_names 只读）；声明缺失/比对不等/
    盖章失败一律直通，D 腿提交时序不受扰动。"""
    d_sm = _host_sm((lane or {}).get("host"))
    if d_sm is None:
        print("[gateway] te-sm-adapt observe skip: D host sm unknown",
              flush=True)
        return None
    if _te_sm_declared_ok(cond_dst, d_sm):
        print("[gateway] te-sm-adapt observe: declared te_sm=%s == D "
              "sm=%s (ar_te=%s)"
              % (",".join(str(_read_te_sm(p)) for p in cond_dst) or None,
                 d_sm, bool(ar_te)), flush=True)
        return None
    decls = [ _read_te_sm(p) for p in cond_dst]
    if all(v is None for v in decls):
        print("[gateway] te-sm-adapt observe missing: declared te_sm=None "
              "vs D sm=%s (ar_te=%s, passthrough)"
              % (d_sm, bool(ar_te)), flush=True)
    else:
        print("[gateway] te-sm-adapt observe drift: declared te_sm=%s != "
              "D sm=%s (ar_te=%s, passthrough)"
              % (",".join(str(v) for v in decls) or None, d_sm,
                 bool(ar_te)), flush=True)
    return None


def run_generic_tsplit(job, recipe, lane=None):
    """Generic three-leg replay (TK-UNIGW-TSPLIT-20261216-1): TE closure
    off the sampler's conditioning inputs lands on a declared T aux host
    (SaveConditioning bridge → models/embeddings → ConditioningLoader by
    deterministic name, same law as the H3 legacy pipeline); D = sampler +
    non-cond ancestors + SaveLatent bridge on the DiT lane; B = decode side
    on the V host (existing _ab_leg_b, zero change). Fallbacks are neutral
    and structural: no alive T host / cond face ill-formed / bridge file
    missing at any pre-submit point = run_generic_ab two-leg replay (the
    current semantic, zero destruction). Post-submit points follow the
    existing failure family (task-level raise / face-missing passthrough).
    TE-SM-ADAPT 去拦（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）：T 段安置
    恢复注册序（_aux_pick("T") 无 sm 钉定）、T 段任何 RuntimeError / 搬运
    缺位 / 复制失败统一 run_generic_ab 两腿兜底、命中侧直投；sm 适配降为
    消费入口纯观测（_te_sm_observe 只落归因行、零执行动作）。"""
    g = job.graph
    tag = job.pid[:12]
    cond = recipe.get("cond") or {}
    _t_host_sm = None   # T 腿实际执行宿主 sm（搬运盖章值＋cond_cache sm
                        # 索引行同源同值·TE-SM-ADAPT v3 §二-4/§二-6）
    refs = cond.get("refs") or {}
    bridge = (recipe.get("_diag") or {}).get("bridge") or "img"
    dit_url = (lane or {}).get("url") or D_URL
    a_path, b_path = _ab_bridge_paths(tag, bridge)
    # TK-FEAT-SCALAR-RETURN-20261224-1：两阶段执行腿口径——
    # scalar_return 标记与 shape.edges 消费面：锚点① 探针注入（未命中路）/
    # 锚点② 读标量 / 锚点③ 改写（命中路取缓存 scalars）。硬拒发闸已删
    # （删闸收口·前置 SaveScalarProbe 注册验收回执在位），scalar_return
    # 配方改走本段两阶段执行腿。
    _shape = recipe.get("shape") or {}
    _scalar_return = _shape.get("disposition") == "scalar_return"
    _shape_edges = _shape.get("edges") or []
    scalar_rewrites = None          # 未命中路锚点②读数 / 命中路缓存归一

    # ---- rev-CONDCACHE 分叉①＝T 提交前查索引（开关开＋fp 在位→lookup）----
    # 命中＝T 段整段零提交（零 pick/零 submit/零 wait/零 gauge 计量＝legs 面
    # 无 ("T",…) 行＝G-K2 机械判点）；保温件从缓存根复制到原生寻址面＝当发
    # 瞬时件·当发收口删＝单一真相源仍在缓存根（J-2 甲案）。复制失败＝判缺
    # 降级＝落现 tag 路（只紧不松）。未命中＝预清理腿＋提交（fp 在位＝缓存
    # 命名；fp None＝现 tag 命名字节级现状）。
    cfp = None
    cache_hit = False
    emb_names, cond_src, cond_dst = {}, [], []
    # 去拦（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）：命中侧直投——缓存
    # 条目声明缺失/不等不再作废、零重跑；cfp 算定后 lookup 恒查。
    if cond_cache_switch_face():
        cfp = split_rules.cond_fingerprint(g, cond)
        if cfp is None:
            # rev-CONDCACHE-EMPTYTEXT 归因一行（票 §②-3 白纸＝:2859 ditout
            # refuse-store／:2545 reflatent refuse-store 归因先例同制＝
            # cfp None 成因含既有五型＋第六型空文本键＝通用族文案收口＝
            # 指纹腿返回形制零扩＝纯函数纪律零破）
            print("[gateway] condcache skip-fingerprint (fp=None): "
                  "not-cacheable this job", flush=True)
        if cfp and cond_cache_disk_free() is None:
            cfp = None        # 盘读数腿失败＝该发不可缓存（C-3 缺位不猜）＝现 tag 命名
        hit = cond_cache_lookup(cfp) if cfp else None
        if hit and set(hit) == set(refs):       # 条目键集与配方 ref 键集不合＝判缺
            if _scalar_return:
                # TK-FEAT-SCALAR-RETURN-20261224-1 命中侧改写：cond_cache
                # 持久化 scalars 直接归一改写、不重跑 T 腿、不注入探针；
                # 缺子面 / 缺 edge_key → ShapeHardFail 炸穿（零 D 腿提交、
                # 零 passthrough）。缺位时 raise——hits 侧 ts 刷新已由 lookup
                # 完成，炸穿语义独立于 ts 面。
                scalar_rewrites = _scalars_to_rewrites(
                    cond_cache_scalars_lookup(cfp), _shape_edges)
            for key in sorted(hit):
                emb = os.path.basename(str(hit[key]))
                dst = os.path.join(EMBEDS, emb)
                try:
                    shutil.copyfile(str(hit[key]), dst)
                except OSError:
                    break
                cond_dst.append(dst)   # 当发瞬时件（收口删＝不入 Σbytes 账）
                emb_names[key] = emb
            if len(emb_names) == len(hit):
                cache_hit = True
            else:
                # 复制半途中断＝判缺降级＝当发已复制瞬时件具名点删（缓存根
                # 真相源零触＝只紧不松）→落现 tag 路照常执行
                for p in cond_dst:
                    try:
                        os.remove(p)
                    except OSError:
                        pass
                emb_names, cond_src, cond_dst = {}, [], []   # 判缺降级

    # 去拦（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）：T 段安置恢复注册序
    # ——统一 _aux_pick("T")（无 preferred、无 sm 钉定），首个存活 T 声明
    # 行即取（现行拓扑＝2001）；sm 过滤不再制造候选恒空假死。无存活 T
    # 宿主的 120 s 等待＋raise 属既有 aux-wait 语义（J-23），不属本票。
    if not cache_hit:
        try:
            aux = _aux_pick("T")
        except RuntimeError:
            return run_generic_ab(job, recipe, lane)   # T 宿主缺位＝两腿兜底
        aux_url = aux.get("url", "")
        job.phase = "T@" + str(aux.get("name") or "?")
        _t_host_sm = _host_row_sm(aux)   # TE-SM-ADAPT v3 §二-4：T 实际执行
                                         # 宿主 sm（盖章值＋索引行同源）
        if cfp:
            # 缓存命名（Part B §9.4＝facade_cfp_<fp> 族）＝指纹命名下推定名
            # 由构造成立（预清理腿消 counter 自增失准）
            prefix_pos = "conditioning/" + _COND_EMBED_PREFIX + cfp + "_ts"
            prefix_neg = "conditioning/" + _COND_EMBED_PREFIX + cfp + "_ts_neg"
        else:
            prefix_pos = "conditioning/facade_" + tag + "_ts"
            prefix_neg = "conditioning/facade_" + tag + "_ts_neg"
        tg = split_rules.apply_cond_t(g, recipe, prefix_pos, prefix_neg)
        if tg is None:
            return run_generic_ab(job, recipe, lane)
        if _scalar_return:
            # TK-FEAT-SCALAR-RETURN-20261224-1 锚点①：apply_cond_t 之后、
            # T 腿 _submit 之前注入 912<n> 探针（apply_cond_t 本体零改）。
            # 注入后 validate_quiet(tg) 悬空 → ShapeHardFail(
            # code="shape_unreachable") 炸穿（M-2 钉死：探针注入悬空＝shape
            # 边源不在 T 图＝构图缺陷 / shape 数据管线异常，不走 run_generic_ab
            # 兜底——与 D 图 :3474 既有兜底区分，T 图注入后悬空是本票新引入
            # 的异常面）。tg is None 既有两腿兜底逐字不动。
            tg = _inject_scalar_probes(tg, _shape_edges)
            if split_rules.validate_quiet(tg):
                raise split_rules.ShapeHardFail(
                    "shape_unreachable", edges=_shape_edges,
                    message="shape probe inject dangling: probe src "
                            "outside T graph (edges=%s)"
                            % (_shape_edges,))
        elif split_rules.validate_quiet(tg):
            return run_generic_ab(job, recipe, lane)
        _pre_submit_calibrate("T", aux_url, tg)   # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（tsplit T 挂点换名）
        tpre = _gauge_pre("T", aux_url, tg)
        # T 腿 submit/wait 异常族＝三段表达对该宿主不可成立（类缺位验证红＝
        # 网关自选拆法失败，非消费者所求）＝退两腿兜底（会签 §一 兜底条款：
        # 识别失败不升级错误）；legs 面同步清理＝收口行不留死 T 痕。
        if cfp:
            # 预清理腿＝推定落盘名恰一点删（消「指纹名复用 × 原生 counter
            # 自增」的推定名失准＝提交后 _00001 推定由构造成立）
            _condcache_presweep_presubmit([
                os.path.join(COMFY_OUT, "conditioning",
                             os.path.basename(prefix_neg if key == "negative"
                                              else prefix_pos)
                             + "_00001_.safetensors")
                for key in sorted(refs)])
        try:
            tpid = _submit(aux_url, tg, _submit_cid(aux.get("name"), aux_url))
            job.legs.append(("T", aux_url))
            _seg_register(tpid, job, "T")
            _aux_gate_mark(job, aux)  # P5GATE Y2 挂记（同点位形制沿 _ab_leg_b）
            try:
                th = _wait(aux_url, tpid)
                if _scalar_return:
                    # TK-FEAT-SCALAR-RETURN-20261224-1 锚点②：读标量代码落
                    # 内层 try 内（M-1 钉死）——ShapeHardFail 非 RuntimeError
                    # 子类，不落外层 except RuntimeError 兜底；内层 finally
                    # 先行 _seg_release / _aux_gate_release 释放（register 与
                    # release 配对），外层 except ShapeHardFail 剥 T 行后原样
                    # 冒泡至 worker 既有 except Exception → job.state="error"
                    # 硬失败出口。零 D 腿提交、零 passthrough、零两腿重跑。
                    scalar_rewrites = _read_probe_scalars(th, _shape_edges)
                _hot_register(aux_url, tg, ())
                _weight_gauge_register("T", aux_url, tg, tpre)
            finally:
                _seg_release(tpid)
                _aux_gate_release(job)  # P5GATE 对称卸记（同 _ab_leg_b 形制）
        except split_rules.ShapeHardFail:
            job.legs[:] = [l for l in job.legs if l[0] != "T"]
            raise
        except RuntimeError:
            job.legs[:] = [l for l in job.legs if l[0] != "T"]
            # 去拦（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）：T submit/wait
            # 失败统一两腿兜底（fa7227b 前形制），ar_te 与否同形。
            return run_generic_ab(job, recipe, lane)
        # cond 桥搬运＝推定名律（h3 旧账 §三 d 逐字镜像：网关自定名恰一处＋
        # 原生落盘律 _00001_.safetensors；isfile 恰一次点验·禁扫盘；判缺＝
        # 桥不可表达＝两腿兜底，非任务级错——TE 重做在兜底图内，语义安全）
        # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-1：逐枚独立——
        # _00001_ 缺位且 cfp 在位时同 base 前缀 _00002_ 恰一点验回填（禁
        # 扫盘、禁探测 _00003_ 及更高序号）；两枚均缺或复制失败只记缺位集
        # + 归因行 + continue，不整发 return；写回判据与 D 腿前置门解耦
        # （§②-2/§②-3）。cfp 为空（tag 路）只点 _00001_，缺位即记缺位集。
        transport_missing = []
        for key in sorted(refs):
            pfx = prefix_neg if key == "negative" else prefix_pos
            base = os.path.basename(pfx)
            src = os.path.join(COMFY_OUT, "conditioning",
                               base + "_00001_.safetensors")
            if not os.path.isfile(src):
                if cfp:
                    alt = os.path.join(COMFY_OUT, "conditioning",
                                       base + "_00002_.safetensors")
                    if os.path.isfile(alt):
                        src = alt
                        _attr = ("[gateway] condcache writeback transport "
                                 "backfilled @%s %s_00002_"
                                 % (key, base))
                        print(_attr, flush=True)
                        _writeback_attribution(_attr)
                    else:
                        transport_missing.append(key)
                        _attr = ("[gateway] condcache writeback transport "
                                 "missing @%s %s (presumed _00001_/_00002_ "
                                 "both absent)" % (key, base))
                        print(_attr, flush=True)
                        _writeback_attribution(_attr)
                        continue
                else:
                    transport_missing.append(key)
                    _attr = ("[gateway] condcache writeback transport "
                             "missing @%s %s (presumed _00001_/_00002_ "
                             "both absent)" % (key, base))
                    print(_attr, flush=True)
                    _writeback_attribution(_attr)
                    continue
            if cfp:
                emb = _COND_EMBED_PREFIX + cfp + (
                    "_neg.safetensors" if key == "negative"
                    else "_pos.safetensors")
            else:
                emb = "facade_" + tag + ("_neg.safetensors" if key == "negative"
                                         else "_pos.safetensors")
            try:
                shutil.copyfile(src, os.path.join(EMBEDS, emb))
            except OSError:
                # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-1：
                # 复制失败同形记缺位集 + 归因行 + continue，不整发 return。
                transport_missing.append(key)
                _attr = ("[gateway] condcache writeback transport copy "
                         "failed @%s %s" % (key, os.path.basename(src)))
                print(_attr, flush=True)
                _writeback_attribution(_attr)
                continue
            cond_src.append(src)
            cond_dst.append(os.path.join(EMBEDS, emb))
            emb_names[key] = emb
            # TE-SM-ADAPT v3 §二-4：搬运后每枚 dst 盖章 te_sm＝T 腿实际执行
            # 宿主 sm；全部 ref（正/负）一律盖章不分流。_t_host_sm 缺位不盖
            # （缺位不猜）；盖章异常不 raise＋归因行（_stamp_te_sm 内）。
            if _t_host_sm is not None:
                _stamp_te_sm(os.path.join(EMBEDS, emb), _t_host_sm)
        # ---- rev-CONDCACHE 分叉②＝搬运段未命中路缓存面写入（J-2 甲案）----
        # 保温件落缓存根（单一真相源＝索引 keys 指缓存根路径）→store（含
        # store 前置水位检查＝不足先回收→复读→仍不足→拒存降级＝缓存根零
        # 残留＋一行具名归因＋该发现 tag 路照常执行＝任务面零扰动）。
        # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-2：写回判据解耦
        # 为 cfp 非空且 emb_names 非空即尝试（含部分回填）；两枚均缺才兜底。
        if cfp and emb_names:
            keep_map, total_b = {}, 0
            for key in sorted(emb_names):
                keep = os.path.join(CONDCACHE_ROOT, emb_names[key])
                try:
                    shutil.copyfile(os.path.join(EMBEDS, emb_names[key]), keep)
                    total_b += os.path.getsize(keep)
                    keep_map[key] = keep
                except OSError as exc:
                    # TK-DEF-CONDCACHE-WRITEBACK-20261226-1 §②-1：复制失败
                    # 落归因行（异常类型未证·只取证不猜）·仍续行不入
                    # keep_map、任务面零扰动＝不 raise / 不兜底 / 不影响 D 腿。
                    # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-4：
                    # 落盘镜像（stdout 逐字保留）。
                    _attr = ("[gateway] condcache writeback copy failed @%s %s "
                             "(%s)" % (key, keep, str(exc)[:200]))
                    print(_attr, flush=True)
                    _writeback_attribution(_attr)
            # TK-DEF-CONDCACHE-WRITEBACK-20261226-1 §②-2：keep_map 空 / 部分
            # 缺失落汇总归因行（store 调用条件保持 if keep_map 不变·只加
            # 可观测性·与逐枚失败行可同发不互斥）。
            if not keep_map:
                _attr = ("[gateway] condcache writeback skipped: keep_map "
                         "empty (cfp=%s)" % cfp)
                print(_attr, flush=True)
                _writeback_attribution(_attr)
            elif len(keep_map) < len(emb_names):
                _attr = ("[gateway] condcache writeback partial: keep_map=%d/%d "
                         "(cfp=%s)" % (len(keep_map), len(emb_names), cfp))
                print(_attr, flush=True)
                _writeback_attribution(_attr)
            # TK-FEAT-SCALAR-RETURN-20261224-1：scalar_return 且 rewrites
            # 非空 → 随 store 写 scalars 子面（edge_key "<node>.<input>"）；
            # 非 scalar_return 发 scalars 缺省不写（旧索引条目形制零漂移）。
            # TE-SM-ADAPT v3 §二-6 / C-1：全部配方一律传 T 宿主 sm（与盖章
            # 同口径不分流、值与头部声明 te_sm 同源同值）；索引行 sm 仅
            # 观测面、只写不读于比对关。
            if keep_map and not cond_cache_store(
                    cfp, keep_map, total_b,
                    scalars=(_rewrites_to_scalars(scalar_rewrites)
                             if _scalar_return and scalar_rewrites else None),
                    sm=_t_host_sm):
                for p in keep_map.values():
                    try:
                        os.remove(p)   # 拒存＝缓存面零增长坐实
                    except OSError:
                        pass
        elif cfp and not emb_names:
            # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-2：两枚均
            # 缺位（emb_names 空）才整发兜底；部分回填已在上分支写回。
            return run_generic_ab(job, recipe, lane)
        # TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1 §②-3：D 腿前置门
        # ——到 D 腿必 emb_names 键集与 refs 全等（解耦后显式恢复不变量；
        # 部分写回已先行演出，随后兜底，写回与兜底不互斥）。
        if set(emb_names) != set(refs):
            return run_generic_ab(job, recipe, lane)

    job.phase = "D@D"
    ag0 = split_rules.apply_a(g, recipe, a_path)
    dg = split_rules.apply_cond_d(ag0, recipe, emb_names)
    if _scalar_return:
        # TK-FEAT-SCALAR-RETURN-20261224-1 锚点③：apply_a / apply_cond_d
        # 之后、_submit(dit_url, dg) 之前逐条改写连线 → 字面量（未命中路取
        # 锚点② 读数、命中路取 cond_cache 持久化 scalars 归一形制）。
        # scalar_rewrites 缺位（分叉① 命中键集不合判缺降级 → cache_hit False
        # 走未命中路锚点② 恒有读数；或未命中路 _scalar_return 读标量已炸穿
        # 不可达）→ 守卫 raise shape_scalar_read_miss，禁带着连线进 D 腿。
        if not scalar_rewrites:
            raise split_rules.ShapeHardFail(
                "shape_scalar_read_miss", edges=_shape_edges,
                message="shape rewrite scalar missing: no rewrites "
                        "(cache_hit=%s)" % cache_hit)
        dg = _rewrite_scalar_edges(dg, scalar_rewrites, _shape_edges)
        if dg is None:
            return run_generic_ab(job, recipe, lane)
    elif dg is None or split_rules.validate_quiet(dg):
        return run_generic_ab(job, recipe, lane)
    dg = split_rules.rewrite_arch_suffix(dg, _host_sm((lane or {}).get("host")))
    # TE-SM-ADAPT 去拦观测面（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 Q1 甲
    # ＋Q2 ①现位保留）：rewrite_arch_suffix 与 _gauge_pre 之间、D 腿 _submit
    # 之前，零移位。_te_sm_observe 只落归因行（全等/不等/缺失/skip）、永不
    # raise/递归/删件/写执行状态；返回值不消费，恒续行 D 段。
    _te_sm_observe(job, recipe, lane, cond_dst,
                   bool((recipe.get("cond") or {}).get("ar_te")))
    # rev-DITOUT 写入扣押判定（tsplit·D 提交前算 dfp）＝载体三三段侧＝
    # 开关开＋桥族 img＋fp 在位→算 dfp 供 D 搬运段扣押腿写入（只写不读）。
    # TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1 刀 B：命中旁路摘除
    # ＝不再查索引（ditout_cache_lookup 零调用点）、不再复制 input 当发件、
    # 不再 b_path 按名替换早返＝D 腿恒走段内生成（开关 False／桥族非 img
    # ／fp None／盘读数 None＝现路字节级现状）。
    dfp = None
    if bridge == "img" and ditout_switch_face():
        dfp = split_rules.ditout_fingerprint(g, recipe)
        if dfp and ditout_disk_free() is None:
            dfp = None      # 盘读数腿失败＝该发不可缓存（缺位不猜）＝现路现状
    dpre = _gauge_pre("D", dit_url, dg)
    _pre_submit_calibrate("D", dit_url, dg)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（tsplit D 挂点换名）
    # D 腿 submit 校验拒（类面值/入边形制在该 DiT 宿主不可验证）＝三段表达
    # 不成立＝清 cond 桥件退两腿（提交前败＝无半执行面残留风险；T 腿产物
    # 未消费＝全清）。D 腿执行败＝原生红沿册（采样链真败，两腿同炸非兜底域）。
    try:
        dpid = _submit(dit_url, dg, _submit_cid((lane or {}).get("host"),
                                                dit_url))
    except Exception:
        # rev-CONDCACHE 裁定三随动＝D submit 异常分支只清 output 落盘件＋
        # embeddings 当发瞬时件（cond_src/cond_dst 两型）不清缓存根保温件＝
        # TE 段结果有效性独立于 D/B 成败＝「已做的不该丢」（两腿兜底图内 TE
        # 重做语义零动＝兜底路照常）。
        for p in cond_src + cond_dst:
            try:
                os.remove(p)
            except OSError:
                pass
        job.legs[:] = [l for l in job.legs if l[0] != "T"]
        return run_generic_ab(job, recipe, lane)
    job.legs.append(("D", dit_url))
    _seg_register(dpid, job, "D")
    try:
        dh = _wait(dit_url, dpid)
        _hot_register(dit_url, dg,
                      tuple(x for x in (b_path,) if x))
        _weight_gauge_register("D", dit_url, dg, dpre)
    finally:
        _seg_release(dpid)
    if bridge == "img":
        face = _ab_save_face(dh, recipe.get("save_id"))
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
        b_path = fname
        # ---- rev-DITOUT 扣押腿（tsplit·D 搬运段未命中路缓存面写入）＝与
        # run_generic_ab 同款＝既有 copyfile 成功后加拍 srcp→缓存根具名保温
        # facade_dfp_<fp>.latent→ditout_cache_store（前置水位＝不足先回收→
        # 复读→仍不足→拒存＝缓存根零残留＋一行具名归因＋该发现路照常＝任务
        # 面零扰动）。复制/store 失败＝缓存面零触＝该发现路照常。提交点＝D
        # 段产出落缓存根时点＝后续 B/V 成败不清缓存（内核 §4）。零新桥节点
        # 零新注入号（save 桥 recipe save_id 本就在位）。
        if dfp:
            dkeep = os.path.join(DITOUT_ROOT, _DITOUT_KEEP_PREFIX + dfp
                                 + ".latent")
            dtotal_b = 0
            dkeep_ok = False
            try:
                shutil.copyfile(srcp, dkeep)
                dtotal_b = os.path.getsize(dkeep)
                dkeep_ok = True
            except OSError:
                pass                        # 缓存面零触＝该发现路照常
            if dkeep_ok and not ditout_cache_store(dfp, {"latent": dkeep},
                                                   dtotal_b):
                try:
                    os.remove(dkeep)   # 拒存＝缓存面零增长坐实
                except OSError:
                    pass
    _ab_leg_b(job, recipe, b_path)
    _ab_face(job)
    # 桥件收口清理（沿 h3 成功路形制：cond 落盘件＋embeddings 回填件）＝
    # rev-CONDCACHE 分叉③收口清理腿＝cond_src（output 落盘点）＋cond_dst
    # （embeddings 当发瞬时件＝命中路复制件/未命中路搬运件）一律清；缓存根
    # 保温件（CONDCACHE_ROOT 内 facade_cfp_ 族）不在两清单＝收口不清＝保温
    # 跨请求在岗（单一真相源＝缓存根＝J-2 甲案＝瞬时件不入 Σbytes 账＝当发
    # 删＝增量有界）。
    for p in cond_src + cond_dst:
        try:
            os.remove(p)
        except OSError:
            pass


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
    dit_url = (lane or {}).get("url") or D_URL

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
    _pre_submit_calibrate("T", aux_url, tg)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（h3 T 挂点换名）
    tpre = _gauge_pre("T", aux_url, tg)   # 登记腿 priv4 前读（RAM-45＝hand-off 腿随退册）
    tpid = _submit(aux_url, tg, _submit_cid(aux.get("name"), aux_url))
    job.legs.append(("T", aux_url))   # TK-RAM-33 腿登记（提交点面值 T·宿主 aux）
    _seg_register(tpid, job, "T")
    _aux_gate_mark(job, aux)          # P5GATE Y2 挂记（同点位形制沿 _ab_leg_b）
    try:
        th = _wait(aux_url, tpid)
        # TK-RAM-20261203-42 B3 登记腿＝提交成功回收时点（成功路＝装载完成
        # 最近可观测面；失败段禁登记＝多报破下界沿 _hot_register 同律）
        _hot_register(aux_url, tg, ())
        _weight_gauge_register("T", aux_url, tg, tpre)
    finally:
        _seg_release(tpid)
        _aux_gate_release(job)        # P5GATE 对称卸记（同 _ab_leg_b 形制）
    # §三 c 一致性校验腿（fail-fast·非缺陷本体·预裁申明）：读取路径具名＝
    # th["outputs"]["9003"]["cache_path"] 列表直读首成员＋str 类型点验（M-1
    # 定形）；不合形＝报形缺位＝中性放行（现行为保全）。报出值与自建
    # empty_cache 经 os.path.normcase 字面等值对拍；不等＝任务级 raise。
    # M-2 已知界：对拍＝字面路径等值·非同文件判定——真机侧 expanduser().
    # resolve() 与门面 CACHE_DIR 自建路径无联接点/映射盘时字面同形；若
    # GATEWAY_WORK 走联接点/短名/映射盘＝字面不等＝假红 fail-fast（性质仍
    # 安全：误杀合法任务，绝不错源投喂）。
    # 红线：条件缓存永不取自 9003 面（该面内容＝AV latent 缓存非
    # conditioning）；rev-EXTENUM 注＝按 ext 枚举试探消费腿已整机退场（本面
    # 直读＝th["outputs"]["9003"] 具名键＝构造侧注入事实＝零类型知识）。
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
    # 红线复申＝扫盘枚举零复引／扫盘三族（目录遍历·通配符·修改时间）零新面
    # ／推定失败零目录列举兜底。
    cond_file = os.path.join(COMFY_OUT, "conditioning",
                             "facade_" + tag + "_00001_.safetensors")
    if not os.path.isfile(cond_file):
        raise RuntimeError("T reported no conditioning outputs (换源直取·"
                           "禁回落扫盘)")
    shutil.copyfile(cond_file, os.path.join(EMBEDS, emb_name))
    _free(aux_url)  # pipe3 policy: drop CLIP before the decode stage later

    job.phase = "D@D"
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
    _pre_submit_calibrate("D", dit_url, dg)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（h3 D 挂点换名）
    # TK-RAM-20261202-38 勘正注④：提交点段宿主传参（dit_url :978 现成＝驻留基数所在）
    dpid = _submit(dit_url, dg, _submit_cid((lane or {}).get("host"),
                                            dit_url))
    job.legs.append(("D", dit_url))   # TK-RAM-33 腿登记（提交点面值 D·宿主 DiT lane）
    _seg_register(dpid, job, "D")
    try:
        _wait(dit_url, dpid)
        # success-return registration point (§三 a / §五 预裁申明一):
        # a failed segment may already have loaded weights = 多报 =
        # 破下界, so only the execution-success return writes the ledger.
        _hot_register(dit_url, dg,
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
    _pre_submit_calibrate("V", aux_url, vg)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（V 挂点换名）
    vpre = _gauge_pre("V", aux_url, vg)   # 登记腿前读（V aux 实例 priv4 两读）
    vpid = _submit(aux_url, vg, _submit_cid(aux.get("name"), aux_url),
                   front=True)
    job.legs.append(("V", aux_url))   # TK-RAM-33 腿登记（提交点面值 V·宿主 aux）
    _seg_register(vpid, job, "V")
    _aux_gate_mark(job, aux)          # P5GATE Y2 挂记（同点位形制沿 _ab_leg_b）
    try:
        vh = _wait(aux_url, vpid)
        # TK-RAM-20261203-42 B3 登记腿＝V 段回收时点（VAE 台阶现读面）
        _hot_register(aux_url, vg, ())
        _weight_gauge_register("V", aux_url, vg, vpre)
    finally:
        _seg_release(vpid)
        _aux_gate_release(job)        # P5GATE 对称卸记（同 _ab_leg_b 形制）
    # rev-EXTENUM（TK-OPS-EXTENUM-20261220-1＝产出物透传律·ADR §一-3 两件事
    # 切两半）＝「链内收哪个」＝构造侧具名锚点（H3_SAVE_VIDEO_NODE＝build_b
    # keep 集构造事实）在场性判定：锚点面缺位＝任务级具名错（文案中性化＝
    # 构造节点面对位＝禁宿主类型枚举行文复引）；「对外报什么」＝V 段 entry
    # outputs 整包 verbatim＝节点键名合成重打包腿与 subfolder 分隔符改写腿
    # 退场（改写本身＝类型特判下游产物＝出门＝宿主原值＝A 侧原生拼 query
    # 姿势沿 LEGFAC 直证）。音频族坐标随整包自然回面（超集律＝值集只增不减）。
    vface = (vh.get("outputs") or {})
    if H3_SAVE_VIDEO_NODE not in vface:
        raise RuntimeError("V 段未报存视频节点面 @%s (换源直取·"
                           "禁回落扫盘)" % H3_SAVE_VIDEO_NODE)
    job.outputs = vface

    for p in (empty_cache, av_cache, os.path.join(EMBEDS, emb_name)):
        try:
            os.remove(p)
        except OSError:
            pass


def run_passthrough(job):
    job.phase = "full@D"
    # TK-RAM-33：单提交内联形制拆为两行＝机械等价（_submit 返回值先落名，
    # _wait 入参与调序逐字节不变）；legs 登记面自此可达（full 提交点面值）。
    # TK-RAM-20261203-42 勘正注③如实注＝passthrough/full 图含全套 loader＝
    # 现码零闸＝既有覆盖面登记级非扩面（用户 A 笔语境＝分段模式）；登记腿
    # 挂回收时点＝B3「所有权重」完整性（首入栈补账闭合路同款）。
    # rev-WSEQUIV（载荷③＝ADR §一-5 推论裁定）＝passthrough 现制零 SEG_JOBS
    # 登记＝该任务原生帧桥面失明＝与「直投同图」不等价＝补登记对称臂；
    # 自然键闭集扩 "full" 一枚＝与 _LEG_RECOVERY full 行同词汇。
    fpre = _gauge_pre("full", D_URL, job.graph)
    _pre_submit_calibrate("full", D_URL, job.graph)  # TK-MAINT-RAMADMISSION-CALIBRATION-20261224-1 六腿统一校准入口（full 段补挂点）
    fpid = _submit(D_URL, job.graph, _submit_cid("D", D_URL))
    job.legs.append(("full", D_URL))  # TK-RAM-33 腿登记（提交点面值 full）
    _seg_register(fpid, job, "full")
    try:
        h = _wait(D_URL, fpid)
        # §三 a 直修（TK-D-20261126-1 D-1）：_wait 返回＝历史条目本体
        # （L338 return h[pid]），values() 循环多余一层——首值＝prompt 五元列表，
        # 逐值 .get 必崩（真机 'list' object has no attribute 'get'）。直取。
        job.outputs = h.get("outputs", {})
        _hot_register(D_URL, job.graph, ())
        _weight_gauge_register("full", D_URL, job.graph, fpre)
    finally:
        _seg_release(fpid)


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

# 段身份面值→动作 路由表（段面值闭集 {"D", "full", "V", "T"}·设计 §3.2；
# 表外面值＝保守零动作＋落账，不猜）。free＝_free 现位逐字节复用；shrink＝
# T 段 2001 te-pinvalve 实体刀（TK-RAM-30 在册面）。
_LEG_RECOVERY = {"D": "free", "full": "free",
                 "V": "free", "T": "shrink"}


def _post_failure_unload(job):
    """Failure-path resident-weight reclaim, routed off job.legs (TK-RAM-33
    乙域).     Action set = legs projected onto _LEG_RECOVERY, deduped per url
    = 恰一发; a url carrying both a free-family leg and a T leg takes
    `free` = conservative over-unload (T 段 2001 door: TE 全卸一次性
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
            print("[gateway] failure-recovery table-out seg %s @%s: "
                  "zero-action (缺位不猜)" % (seg, url), flush=True)
            continue
        prev = acts.get(url)
        acts[url] = "free" if (prev == "free" or act == "free") else act
    for url in sorted(acts):
        if acts[url] == "free":
            print("[gateway] failure-recovery /free @%s" % url, flush=True)
            _free(url)
        else:
            print("[gateway] failure-recovery /te-pinvalve/shrink @%s"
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
        print("[gateway] gap-shrink waterline read failed: %s" % exc,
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


async def _send_ws_bytes(payload, conns):
    """rev-PREVIEW（TK-DEF-PREVIEW-20261221-1 裁定一·规格 3）＝`_send_ws`
    字节孪生发面＝同池 `WS_CLIENTS` 同摘除臂（send_bytes＋except 摘除）＝
    一池两发面（JSON/bytes）＝池不 fork（复用清单滚正注＝发面孪生非第二
    广播器＝禁第二广播器沿 _send_ws 本体注记）。二进制帧零封装零转码＝原
    字节 verbatim＝「唯一允许变换＝pid 重映射」律面对无键二进制族＝恒等
    变换（合成回场禁＝BRIDGECID 证伪③同判）。"""
    for ws in list(conns):
        try:
            await ws.send_bytes(payload)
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
# worker FIFO byte-for-byte. k_table 消费面现状＝零代码消费者态如实登记
# （rev-WSEQUIV TK-OPS-WSEQUIV-20261220-1 E5＝唯一消费者＝合成 progress
# 权重带随投影面整机退场＝档案字段本体＋profile.py 观察打印零触＝声明面
# 不随退）; speed_bias has
# zero consumers on this ticket (_host_gpu_trio 随 TERMDOM 刀二遮位面
# 清算随退＝本注释史笔对位)。
# ---------------------------------------------------------------------------
_LANES = {}          # host name -> lane dict (dispatcher-owned churn)
_LANE_PROBE_S = 0.5  # idle probe cadence (same shape as the old worker sleep)


def _lane_alive(url):
    # 复用清单点名: TCP presence = alive (§三 a) — the existing _probe_tcp
    # primitive, same gate semantics the door patrol carries; zero new probe.
    return _probe_tcp(url)[0]


# ---------------------------------------------------------------------------
# TK-FEAT-P5GATE-20261219-1 — Pro5000 同卡对门面互斥闸（派发侧薄闸·rev-2 定稿）.
# 判定语义闭集（§②-1/J-3 承解）＝同一 gpu_uuid 上「D 段工作 × 非 D 段工作
# （T/V/AUX）」互斥；T×V 同卡并行＝拆段流水设计面＝不在闸射程（G-3）；
# 在岗常驻 LLM（Basalt 8787）＝本闸非触发放侧＝放行侧永真（Y1 分账口径＝
# 网关码面对 8787 活跃度零在岗信号腿＝LLM 对位互斥归看护守界侧＋信箱族）。
# 信号源两枚＝零新探针臂（O-A2）：①同 uuid 他 lane busy 旗（:3796/:3833
# 现成面只读）②aux 归属挂记（Y2 口径＝`_aux_pick` 选中后纯 dict 记号＝
# 提交/取工路径落记·收口/释放臂对称卸记沿 job.legs/_seg_release 先例形制；
# 跨线程无锁读容忍＝benign race 按拍自净）。
# 动作面闭集（§②-3/J-5 甲）＝取工顺延（不 pop＝队头零扰动）＋归因一行
# （transition 一行制＝状态变更才打＝差分先例沿 flip-only 族 G-6）
# ＝永不启停任何引擎/实例（决策者专属律 :688/:160-164
# 封堵＝G-4 机械核验臂＝新码段对启停四族字面零命中＝本注只载语义不载字面）。
# 缺位不猜律族沿 _host_sm docstring＝uuid 缺位/宿主行缺位＝判定零动作＝现路
# 逐字节（G-5）。开关＝申报附挂节 samecard_gate.value 出厂 false（J-4 甲＝
# 装载零行为差＝判定腿零挂）＋mtime 守卫热读 ≤5s（沿 ditout_switch_face
# 形制）。落账归因复用现成账 facade_profile_events.jsonl（QA-GA-1 禁第二本账）。
# ---------------------------------------------------------------------------
_AUX_GATE = {}            # pid -> aux host name（纯 dict 记号·无锁＝benign race）
_SCG_DEFER = {}           # lane host -> None(首判基线)/""(非冲突)/key(冲突中)
_SCG_SWITCH_CACHE = None  # (path,(mtime_ns,size)|None,value|None,why|None)
_SCG_SWITCH_STAMP = None  # print-once 归因族沿 *_REJECT_STAMP 先例


def samecard_switch_face():
    """同卡对互斥闸总闸装载腿（P5GATE §②-4·J-4 甲＝申报附挂节
    samecard_gate.value＝沿 ditout_switch_face/cond_cache_switch_face mtime
    守卫形制逐字＝(mtime_ns,size) 守卫缓存＝命中一次 os.stat 零开零解析＝
    热改随下一守卫拍生效 ≤5s；真源＝申报面 samecard_gate.value＝_plugin_decl.
    DECLARATION_PATH 装载器同文件零第二源）。缺节/缺键/非布尔＝last-good 优先、
    无 good＝缺省 False（出厂零挂＝G-5 缺位/出厂臂）＋一行归因 print-once＝
    禁静默猜值。"""
    global _SCG_SWITCH_CACHE, _SCG_SWITCH_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _SCG_SWITCH_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else False   # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("samecard_gate") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool):
                value = v
            else:
                why = "samecard_gate section absent or value not bool"
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（F-4 族＝坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _SCG_SWITCH_STAMP != stamp:
            print("[gateway] samecard-gate face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default False"), flush=True)
            _SCG_SWITCH_STAMP = stamp
    else:
        _SCG_SWITCH_STAMP = None
    _SCG_SWITCH_CACHE = (path, guard, good, why)
    return good if good is not None else False


def _aux_gate_mark(job, aux):
    """aux 归属挂记（Y2 口径＝`_aux_pick` 选中后纯 dict 记号＝零新探针零查表
    外扩）。开关 false＝零挂＝出厂逐字节现路；job/pid/宿主名缺位＝零挂不猜。"""
    if not samecard_switch_face():
        return
    if job is None or aux is None or not getattr(job, "pid", None):
        return
    _AUX_GATE[job.pid] = aux.get("name")


def _aux_gate_release(job):
    """对称卸记（沿 finally: _seg_release(bpid) :1811-1812 释放臂形制）＝
    收口/释放臂一点卸＝跨线程 pop 幂等。卸记无条件（TK-OPS-P5GATE-O1-20261219-1
    ＝O-1 销案＝开关守卫摘除）＝开关 OFF 期挂记腿零挂（挂记侧守卫保留）→挂记面
    恒空→本腿 pop 恒空转＝OFF 恒态行为差零／ON 恒态守卫恒不触发零差；唯一行为差
    ＝「ON 期挂记→在飞翻 OFF→释放腿」窄窗＝原路跳过释放＝挂记滞留＝恰为欲修滞留面
    ＝无 collateral。pop 幂等安全＝缺位不猜（None 缺省＝零抛零猜值）。"""
    if job is None or not getattr(job, "pid", None):
        return
    _AUX_GATE.pop(job.pid, None)


def _samecard_gate_conflict(lane):
    """判定腿＝lane 宿主名→gpu_uuid（档案 hosts 行 join 先例沿 _report_gpu
    :4494 同款＝零新查表）→同 uuid 活跃非 D 信号两枚比对。缺位不猜＝宿主行
    缺位/gpu_uuid 缺位＝None＝判定零动作（G-5）。开关 false＝零挂＝None＝
    现路逐字节。冲突＝返回归因键（uuid, source）；非冲突＝None。
    按 lane 取工动作归类不按 kind 过滤（O-A1＝passthrough 全卡作业同型纳闸
    ＝本判定居取工前段＝kind 分支之前）。"""
    if not samecard_switch_face():
        return None                     # 判定腿零挂＝逐字节现路（G-5 出厂臂）
    host = lane.get("host")
    h = next((x for x in _HOSTS if x.get("name") == host), None)
    if not h or not h.get("gpu_uuid"):
        return None                     # 缺位不猜＝判定零动作＝现路逐字节
    uuid = h["gpu_uuid"]
    # 信号①：同 uuid 他 lane busy 旗（dispatcher-owned 面只读＝零新探针）
    for name, l in list(_LANES.items()):
        if name == host or l.get("retired") or not l.get("busy"):
            continue
        h2 = next((x for x in _HOSTS if x.get("name") == name), None)
        if h2 and h2.get("gpu_uuid") == uuid:
            return uuid, "lane@" + str(name)
    # 信号②：aux 归属挂记在册活跃腿（Y2＝uuid 比对同走档案 hosts 行 join）
    for pid, aux_name in list(_AUX_GATE.items()):
        if not aux_name:
            continue
        h3 = next((x for x in _HOSTS if x.get("name") == aux_name), None)
        if h3 and h3.get("gpu_uuid") == uuid:
            return uuid, "aux@" + str(aux_name) + ":" + str(pid)[:12]
    return None


def _samecard_gate_note(lane, conflict):
    """归因一行（transition 一行制＝状态变更才打＝G-6＝差分先例沿
    flip-only 族：首判只记基线零行；相对基线翻转到
    冲突＝一行 print＋一行的现成账 facade_profile_events.jsonl（QA-GA-1
    禁第二本账＝_profile_events_write 复用腿）；翻回非冲突＝一行 print
    恢复（gate 开闭差分先例）；持续冲突/持续非冲突＝零行＝不刷屏（M-3 沿
    :1662-1663 先例）。返回 None＝调用侧无感。"""
    key = lane.get("host")
    state = _SCG_DEFER.get(key)
    if conflict is None:
        if state is not None and state != "":
            # 翻回非冲突＝gate 开闭差分先例＝恰一行恢复归因（账面无 pass
            # 行型＝A6 同律＝只 print 不落账）
            print("[gateway] samecard gate resume lane=%s" % key, flush=True)
        _SCG_DEFER[key] = ""
        return None
    uuid, source = conflict
    if state != uuid:
        if state is not None:           # 相对基线翻转到冲突＝恰一行＋现成账一行
            print("[gateway] samecard gate defer lane=%s gpu_uuid=%s "
                  "conflict=%s" % (key, uuid, source), flush=True)
            _profile_events_write({
                "ts": int(time.time()), "event": "samecard_gate_defer",
                "lane": str(key), "gpu_uuid": uuid, "conflict": source,
                "unlock_ref": "conflict_clear"})
        else:
            pass                        # 首判只记基线零行（D-1 同律）；顺延照做
        _SCG_DEFER[key] = uuid
    return None


def _lane_worker(lane):
    """One lane = one thread = in-lane FIFO, concurrency 1 (ARCH §6-a
    边界①②③). Dead lanes idle-poll (no pickup); retired lanes exit and
    the dispatcher re-arms it on revival (车道增删随热读＋存活翻转自然发生)."""
    while not lane.get("retired"):
        if not _lane_alive(lane["url"]):
            lane["up"] = False
            # 边界①: a dead lane = its instance restarted (or is
            # gone) = the ledger entry is void. Idempotent pop.
            _HOT.pop(lane["url"], None)
            time.sleep(_LANE_PROBE_S)
            continue
        lane["up"] = True
        job = None
        # TK-FEAT-P5GATE-20261219-1 J-2 甲落点＝popleft 前置判定（有队头才
        # 判定＝取工前段语义）：冲突在场＝本拍不取（不 pop＝队头零扰动）
        # 沿 _LANE_PROBE_S 节律顺延；开关 false＝判定腿零挂＝逐字节现路
        # （G-5 出厂臂）。判定/归因（含申报面热读与现成账 IO）全居 QLOCK
        # 外＝零锁内文件 IO；`if QUEUE` 居锁外＝存在性探针（GIL 内 bool
        # 原语），pop 仍在 QLOCK 内复查现律。
        scg = None
        scg_eval = False
        if QUEUE:
            scg = _samecard_gate_conflict(lane)
            scg_eval = True
        with QLOCK:
            if scg is None and QUEUE and not lane.get("retired"):
                job = QUEUE.popleft()
        if scg_eval:
            _samecard_gate_note(lane, scg)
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
            print("[gateway] job %s failed in %s: %s"
                  % (job.pid, job.phase, job.error), flush=True)
            # TK-OPS-TASKERR-20261220-1 臂A（败因册收口臂）＝job.error 具名
            # 赋值后一处入行（同写者闭集＝写点唯一不破）＝接上「收口↔败因」
            # 断环；写手 fail-open 永不 raise＝收口语义零扰动（本臂零新增
            # 状态翻转点＝零读栈帧＝exc 只取类型名）。
            _task_error_close_row(job, exc)
            # TK-RAM-20261201-33 乙域主接线：执行错回收腿（缺陷本位＝此分支
            # 现形制零回收＝TK-D-3 §3b 炸后驻留不卸）。legs 空＝提交前败＝
            # 零动作；取消识别面缺位＝候裁②——档③缺省不回收的机械落法＝
            # job.cancelled 旗标点验（现码零置＝旗标缺位＝执行错族照扣＝
            # 保守超卸向；h_interrupt 打标面随裁另笔，本票不预置）。
            _post_failure_unload(job)
            # rev-WSEQUIV（载荷④＝ADR §三-1）＝合成 error 键面补原生键
            # exception_type＝具名面值（网关域败＝细分归因走 task-errors
            # 臂A 不占帧面）；宿主内部键（node_id/node_type/
            # exception_stack_trace/audit_type）缺位不猜＝缺位恰是「无宿主
            # 节点败」事实面（自生帧＝原生键面减宿主内部键＝诚实形制）。
            _deliver({"type": "execution_error",
                      "data": {"prompt_id": job.pid,
                               "exception_message": job.error,
                               "exception_type":
                                   "gateway_lane_execution_error"}}, job)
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
                _HOT.pop(_LANES[name]["url"], None)
                _LANES.pop(name, None)   # lane removed by the hot read
            for h in _HOSTS:
                if "D" not in (h.get("services") or []):
                    continue
                name = h.get("name") or "?"
                url = h.get("url", "")
                lane = _LANES.get(name)
                if lane is not None and lane["url"] != url:
                    lane["retired"] = True     # re-specified line: re-lane
                    _HOT.pop(lane["url"], None)
                    _LANES.pop(name, None)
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
            print("[gateway] lane dispatcher error: %s" % exc, flush=True)
        time.sleep(_GUARD_CYCLE_S)


# ---------------------------------------------------------------------------
# F1-D per-host WS bridge — forwarder face (rev-WSEQUIV 律面滚正＝律源＝
# 作者裁 2026-12-20 18:46＝WS 透传等价律：桥面＝「SEG_JOBS 自然键过滤＋
# 逐帧 prompt_id 单键重映射＋零其他改写」转发器；上游消费分段插件 WS 与
# 消费不分段直投 ComfyUI 的 WS 逐帧等价＝合成/投影/钳制/node 键剥离/白名
# 单丢弃全部退场（J-18 甲旧裁 2026-11-25 翻案白纸·不留双形·不留开关）。
# 唯一网关自生对位帧＝任务级 execution_start/execution_success/
# execution_error 各恰一枚（_lane_worker 两腿形制零改沿 D2 原生样本律＝
# timestamp 键在册；error 腿补 exception_type 具名面值＝ADR §三-1）；
# 桥面对段级会话边界帧与 status/executing(node=null)/段级 execution_error
# 抑制（抑制闭集五枚＝ADR §一-4）＝集外帧含未知新帧型默认前转＝未来兼容
# 臂。母单实施要点 c / ARCH §6-c ①-⑤ / 11:4x-a 消费者面无感律＝本律面
# 对其「无感」语义的终态兑现＝帧体原生形制逐字节保留＝一切偏离原生样本
# 的动作退场).
# Subscription governance = J-17 甲 (用户认可): one always-on loopback WS
# per profile host through the ONE existing app["sess"] (复用清单:
# ws_connect 经 sess, 禁第二 session 族). rev-BRIDGECID（TK-DEF-BRIDGECID-
# 20261220-1 裁定一）＝每宿主唯一桥会话＝提交与订阅同值构造性：段/passthrough
# 提交 cid 与桥订阅 cid 双端同一具名函数 _bridge_cid 单源共读＝宿主只向提交
# client_id 同值连接发执行帧（G5REC A/B 单变量直证 12-20＝旧两族名册不相交制
# ＝桥面对段执行帧天然失明＝违 WS 透传等价律现网级＝整机退场不留双形不留
# 开关）；联邦 §二.8 会话所有权律随裁滚正＝每宿主恰一枚网关注册身份（J-17 甲
# 常连恰一条＝所有权更干净）＝滚正而非违例。律源＝作者裁 12-20 18:46 等价律
# ＋G5REC A/B 直证 12-20。
# M-2 named failure path: five existing selftests' fakes carry no /ws
# route — a failed subscribe is the COMMON path, not an exception: silent
# absorb (zero crash path), reconnect throttled on the existing
# _GUARD_CYCLE_S cadence (1.0s, ≤2s cap — no bare tight loop), zero
# periodic bare print (log-style family avoided away from the mech
# "profile reload rejected" and door_auto "[gateway] virtual port"
# assertion families; print-once stamp left unused).
# ---------------------------------------------------------------------------
_BRIDGE_SUB_NS = "facade-bridge-"   # 具名锚：内部订阅命名空间（V-g 第四条坐实）
_BRIDGE_TASKS = {}                  # host name -> task (loop-owned, single)


def _bridge_cid(name):
    """每宿主唯一桥会话 cid（rev-BRIDGECID＝TK-DEF-BRIDGECID-20261220-1
    裁定一）＝提交与订阅同值构造性：订阅腿与八处提交点双端同一具名函数
    单源共读＝非约定非镜像（同值律夹具 G-B1 机判可钉）。律源＝作者裁
    12-20 18:46 等价律＋G5REC A/B 直证 12-20（宿主只向提交 client_id 同值
    连接发执行帧）。"""
    return _BRIDGE_SUB_NS + name


def _submit_cid(name, url):
    """提交 cid 构造腿（rev-BRIDGECID＝八提交点共用一枚）＝目标宿主名
    取值→_bridge_cid；名缺位＝_URLS 反查 url→name 兜底腿＝仍缺位＝提交
    具名 RuntimeError（缺位不猜＝禁猜 cid＝宿主身份未定即不发）。"""
    resolved = name or next((n for n, u in _URLS.items() if u == url), None)
    if resolved is None:
        raise RuntimeError("submit host identity unresolved @%s "
                           "(缺位不猜＝禁猜 cid)" % url)
    return _bridge_cid(resolved)
# rev-WSEQUIV（TK-OPS-WSEQUIV-20261220-1＝ADR §一-4 抑制闭集白纸＝桥面前转
# 的例外面＝恰五枚闭集：本三元组＋executing(node=null)＋段级 execution_error
# （后两枚在 _bridge_event 内独立判定＝臂B 入册后抑制）。集外帧（含未知新
# 帧型）默认前转＝等价律未来兼容臂。带投影源函数与 Job 两随体属性随本刀
# 整机退场不留双形（字面不复引＝extenum F2 同族机判在册）＝律源＝作者裁
# 2026-12-20 18:46＝WSEQUIV 等价律。
_BRIDGE_SUPPRESS_TYPES = ("status", "execution_start", "execution_success")


def _bridge_event(evt, name=None, host_url=None):
    """One upstream frame, one judgement — forwarder only (rev-WSEQUIV,
    律源＝作者裁 2026-12-20 18:46＝WS 透传等价律：上游消费分段插件 WS 与
    消费不分段直投 ComfyUI 的 WS 逐帧等价＝一切合成/投影/钳制/剥离/白名
    单丢弃退场＝J-18 甲投影面白纸翻案不留双形).

    形制＝SEG_JOBS 自然键查键（不在册 pid 零前转＝任务路由＝网关职责本
    体）→抑制闭集五枚 {status, execution_start, execution_success,
    executing(node=null), 段级 execution_error}→data 内 prompt_id 单键换
    值（段 pid→网关 job.pid＝唯一允许变换）→_send_ws 定向转发。零投影、
    零钳制、零白名单丢弃、零 node 键剥离；progress＝逐段原生 value/max
    直透（上游按 node 面理解＝原生消费姿势）；集外帧（含未知新帧型）默认
    前转＝未来兼容臂。

    TASKERR 臂B（TK-OPS-TASKERR-20261220-1）幸存＝段级 execution_error 先
    入败因册（同模块同写者闭集＝SEG_JOBS 自然键换算＝单腿归因 leg＝
    [seg, port]）后抑制转发：任务级 execution_error 仍由 _lane_worker 合
    成恰一枚＝与原生单跑「一败一 error」等价（桥面同帧前转＝同任务两枚
    error＋赛跑竞态＝违恰一次终态）。name/host_url＝桥连接随体（订阅 scan
    单源＝缺位＝leg port 缺省 0 不猜）。"""
    if not isinstance(evt, dict):
        return
    etype = evt.get("type")
    data = evt.get("data")
    if not isinstance(data, dict):
        return
    hit = SEG_JOBS.get(data.get("prompt_id"))
    if hit is None:
        return                      # 不在册 pid＝零前转（任务路由＝非泄漏）
    job, seg = hit
    if etype == "execution_error":
        # TASKERR 臂B 幸存＝先入册后抑制＝臂形制零改（零对外语义扰动）
        _task_error_frame_row(job, seg, data,
                              host_url or _URLS.get(name or "", ""))
        return                      # 段级败＝任务级合成恰一枚（抑制前转）
    if etype in _BRIDGE_SUPPRESS_TYPES:
        return                      # 会话边界归一＝网关合成各恰一枚
    if etype == "executing" and data.get("node") is None:
        return                      # 会话收哨＝宿主队列侧事实不外露
    out = dict(evt)
    nd = dict(data)
    nd["prompt_id"] = job.pid   # 唯一允许变换＝pid 重映射（其余键面值 verbatim）
    out["data"] = nd
    asyncio.ensure_future(_send_ws(out, _conn_targets(job)))


async def _bridge_conn(app, name, url):
    # rev-PREVIEW（TK-DEF-PREVIEW-20261221-1 裁定一）＝入帧循环 TEXT/BINARY
    # 双分支＝旧 `!= TEXT → continue` 丢弃臂整机退场不留双形不留开关＝律源＝
    # 作者裁 2026-12-20 18:46 等价律＋G5-TWOSAMPLE preview 差异线裁决（宿主
    # 二进制 preview 帧 opcode 2＝直投 14 枚 vs 分段 0 枚＝违律现网级残面）。
    # 同腿执行窗＝连接级局部窗变量 cur_pid（非全局表非缓存＝置位/清除仅经该
    # 腿帧序构造性给出＝宿主单实例队列串行＋WS 同连接有序＝归属非启发猜测）；
    # BINARY 帧按 cur_pid→SEG_JOBS 查键→_send_ws_bytes 原字节 verbatim 前转
    # （零封装零转码＝「唯一允许变换＝pid 重映射」对无键二进制族＝恒等变换）；
    # 窗间带／查键不在册＝零前转（保守侧＝宁缺勿串播＝路由语义沿册＝非泄漏）。
    cur_pid = None
    try:
        async with app["sess"].ws_connect(
                url.rstrip("/") + "/ws",
                params={"clientId": _bridge_cid(name)},
                timeout=10) as ups:
            async for msg in ups:
                if msg.type == aiohttp.WSMsgType.TEXT:
                    try:
                        evt = json.loads(msg.data)
                    except Exception:
                        continue
                    if (isinstance(evt, dict)
                            and evt.get("type") == "execution_start"
                            and isinstance(evt.get("data"), dict)):
                        _win = evt["data"].get("prompt_id")
                        if _win in SEG_JOBS:
                            cur_pid = _win  # 开跑＝置位在册段 pid（与路由门同键）
                    elif (isinstance(evt, dict)
                            and evt.get("type") == "executing"
                            and isinstance(evt.get("data"), dict)
                            and evt["data"].get("node") is None):
                        cur_pid = None      # 收哨＝清除（会话边界＝抑制臂沿册）
                    # TK-OPS-TASKERR-20261220-1 臂B 随体＝桥连接 (name, url)
                    # 单源传入（leg 面值读腿＝禁帧内反查宿主身份）
                    _bridge_event(evt, name, url)
                elif msg.type == aiohttp.WSMsgType.BINARY:
                    hit = SEG_JOBS.get(cur_pid) if cur_pid else None
                    if hit is not None:
                        await _send_ws_bytes(msg.data,
                                             _conn_targets(hit[0]))
                    # 窗间带／cur_pid 空／查键不在册＝零前转（见上注＝登记级）
                # else 族＝close/closing 等＝async for 沿 aiohttp 语义自然收口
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
            print("[gateway] bridge supervisor error: %s" % exc, flush=True)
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
        print("[gateway] intake refused %s (shape_error: missing_class_type"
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
    # rev-SWITCHCTRL 双模开关消费腿（TK-UNIGW-SWITCHCTRL-20261217-1 §二-1）＝
    # 提交时刻读 _split_switch_face()（mtime 守卫缓存＝命中一次 os.stat）：
    # False＝直投基线模＝跳过三段拆分判定（classify 零触＝编排判定腿零触），
    # kind 面值＝"passthrough"＝整图直投 D 段现腿（run_passthrough＝A_URL＝
    # 主生产段宿主＝legs 单腿 family=full 收口行自然成形＝AC-7）；True＝分段
    # 模＝现行分段链路逐字零动。在途任务按提交时模式跑完＝kind 入栈定判＝
    # 执行器既有语义零新机制（AC-9）。准入闸（_weights_gate 族册）零触＝本
    # 票不预动准入语义（分段模闸源归一归 REGCONSUME 票刀二＝票 §二-1 白纸）。
    if not _split_switch_face():
        kind = "passthrough"
    else:
        kind = split_rules.classify(graph)
    ext = uuid.uuid4().hex
    # TK-ARCH-20261202-2 域乙（08:53 在册白名单拒放·08:55 作用域闭集）：
    # 入栈前置权重在册校验闸（QUEUE.append 唯一入队点的前置）。拒＝该工作流
    # 不入栈（403 具名码＋台账行反查），门集/对外面/同窗在册工作流零扰动。
    rej = _weights_gate(graph, ext)
    if rej is not None:
        print("[gateway] intake refused %s (%s: %s)"
              % (ext, rej[1].get("error"),
                 ",".join(rej[1].get("weights", []))[:200]
                 + (" | detail=%s" % rej[1].get("detail")[:160]
                    if rej[1].get("detail") else "")), flush=True)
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
                print("[gateway] size-semantics warn %s (qwen-merged t2i "
                      "injected switch=true; EmptyLatentImage #%s w/h=%s/%s"
                      " vs meter-read %s/%s mismatch)"
                      % (ext, _sz_hit[0], _sz_hit[1], _sz_hit[2], _mw, _mh),
                      flush=True)
    except Exception as exc:
        print("[gateway] size-semantics inject error: %s" % exc, flush=True)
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
    print("[gateway] queued %s (%s)" % (ext, job.kind), flush=True)
    return web.json_response({"prompt_id": ext, "node_id": ext})


async def h_history(request):
    pid = request.match_info.get("pid")
    done = {j.pid: j.history_entry() for j in JOBS.values()
            if j.state in ("done", "error")}
    if pid:
        # rev-VISQUERY（TK-DEF-VISQUERY-20261219-1 甲案＝J-2 落裁）＝未知 id
        # （非我方簿键 prompt_ext）具名空态最小语义：HTTP 仍 200＝零契约
        # 扩面零 v6（API-DOC v5 §2.3 语义面以加键超集律覆盖）；三态可辨＝
        # 已 close＝entry／已受理未 close＝裸空 dict（执行窗内空面既有形制
        # 零变）／不在 JOBS＝具名空态键 `unknown_prompt_id`（与执行窗内空面
        # 可分辨）。JOBS 写入先于 QUEUE.append＝真受理 pid 自受理起即在册＝
        # 具名化不误伤在途任务＝票面机械安全注沿册。
        if pid in done:
            return web.json_response(done[pid])
        if pid in JOBS:
            return web.json_response({})
        return web.json_response({"unknown_prompt_id": pid})
    return web.json_response(done)


async def h_queue(request):
    running = [[j.pid, j.graph] for j in JOBS.values() if j.state == "running"]
    with QLOCK:
        pending = [[j.pid, j.graph] for j in QUEUE]
    return web.json_response({"queue_running": running,
                              "queue_pending": pending})


async def h_view(request):
    async with request.app["sess"].get(
            T_URL + "/view?" + request.query_string) as r:
        body = await r.read()
        # rev-VIEWSTAT（TK-OPS-VIEWSTAT-20261220-1＝#3 Q5 认领兑现腿）＝上游
        # status 全谱 verbatim 透传（200/404/其他）＝现腿缺 status＝上游
        # 404+0B 出门面成 200+空体＝缺席伪装成功＝A 侧采回腿误判源；
        # 对照先例＝同文件 h_upload 已带 status=r.status。content_type
        # 回退 "image/png" 腿零动（上游空 ct 回退沿现码＝如实保留注记）。
        return web.Response(body=body, status=r.status,
                            content_type=r.content_type or "image/png")


# rev-UPLOADROUTE（TK-UNIGW-UPLOADR-20261216-1＝A 侧 UPLOADROUTE 工单消费＝
# 路由册缺位遗漏补腿）＝D 段宿主同源律：LoadImage 属采样器祖先＝上传落点必与
# D 段执行宿主同源＝宿主取 D_URL 对表值现腿（禁硬编码端口字面）。转发姿势＝
# 原样字节透传：body＋原 Content-Type（含 boundary）直转上游 /upload/image＝
# 回包 status/body verbatim 零改写（A 消费 name/subfolder/type 回填 /comfy/prompt
# ＝形制不得改写、不得重打包 multipart）。网关层不解析 multipart＝不可解析面
# （空体/非 multipart）400 具名（沿现码 400 三段体 shape_error 族）；上游不可达
# 502 具名（沿 h_* 错误臂惯例）。裸 /upload/image 维持不注册＝命名空间纪律。
async def h_upload(request):
    body = await request.read()
    ct = request.headers.get("Content-Type", "")
    if "multipart/" not in ct:
        return web.json_response(
            {"error": {"message": "missing multipart body",
                       "type": "shape_error",
                       "code": "missing_multipart_body"}}, status=400)
    try:
        async with request.app["sess"].post(
                D_URL + "/upload/image", data=body,
                headers={"Content-Type": ct}) as r:
            out = await r.read()
            return web.Response(body=out, status=r.status,
                                content_type=r.content_type
                                or "application/json")
    except Exception:
        return web.json_response(
            {"error": {"message": "upstream unreachable",
                       "type": "upstream_error",
                       "code": "upstream_unreachable"}}, status=502)


async def h_object_info(request):
    async with request.app["sess"].get(D_URL + "/object_info") as r:
        return web.json_response(await r.json())


async def h_system_stats(request):
    try:
        return web.json_response(_get(D_URL, "/system_stats"))
    except Exception as exc:
        return web.json_response({"error": str(exc)}, status=502)


async def h_free(request):
    payload = await request.json()
    for base in (D_URL, T_URL, V_URL):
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
    for base in (D_URL, T_URL, V_URL):
        try:
            _post(base, "/interrupt", payload)
        except Exception:
            pass
    return web.json_response({})


# ---------------------------------------------------------------------------
# (TERMDOM 刀二＝插件侧 unified-status 遮位死注册清算：GET /gateway/status
#  插件臂退场＝内核先答面遮位直证 QA 判词 628725ea G-2＝整合态任何白名单
#  形制下插件臂永轮不到＝死 Letter＝退场现值不变钉。原 blade 2 段体
#  （facade-contract v0.2 §10 envelope unified-status/v0）随退。
#  Auth 律沿册＝auth_key_middleware method×path 全矩阵 default-deny＝
#  闸先于路由沿 blade 1＝401 先于 404 门辨收口为一格。)
# ---------------------------------------------------------------------------


@web.middleware
async def profile_refresh_middleware(request, handler):
    # blade 4-A a): every HTTP face entry pays one guard call (hit path =
    # one os.stat, no open/parse). Registered after auth in the middleware
    # list = auth stays outermost (gate still precedes routing, blade 1
    # semantics untouched); the five semantic-face handlers themselves
    # stay byte-identical (blade 4 §三 d zero-perturbation anchors).
    _profile_refresh()
    # rev-EXPVIZ 刀一（ADR-EXPVIZ §五-4 热更挂点补臂）＝申报面读面守卫一枚
    # （profile_refresh 先例形制＝装载器自带 (mtime,size) 缓存＝命中零解析＝
    # 每 HTTP 面_entry 一次 os.stat 守卫调用）＝热改申报件（status_exposure
    # 白名单等敏感字段）随下一次读面生效＝与 config 热读语义平价。fail-open
    # 律不变＝申报被拒＝last-good 保旧现腿照跑（F-4 族归装载器在册）。
    _declaration_refresh()
    return await handler(request)


# ---------------------------------------------------------------------------
# G-7 收敛步骤 2/3（TK-STRUCT-PLUGINS-HOIST-20261230-1 同窗附加义务）＝
# 插件 B 叶 keyauth.py 退役（四函数 keys_path/keys_shape_ok/keys_load/
# key_fp_from_headers 零活消费者），_keyauth 唯一解析到内核 A 叶
# gateway/keyauth.py：装载腿/测试夹具 gateway/ 居 sys.path 首；裸 cwd
# import 形制（parity P3）以本段上溯三级至仓根再补 gateway/ 兜底
# （__file__ 在 plugins/comfy_split/：一级 plugins/、二级仓根、三级补
# gateway/；仓根相对形制＝env.REPO_ROOT 先例同源）；测试册夹具面
# cg._keyauth.fp_of 消费恒在，唯一真源＝A 叶 fp_of。
# rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝插件侧自持查集源四别名
# （_keys_load／_key_fp_from_headers／_keys_shape_ok／_keys_path）随
# auth_key_middleware 退役消解（全仓零消费者＝退役直证）。
# ---------------------------------------------------------------------------
_GATEWAY_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))), "gateway")
if _GATEWAY_DIR not in sys.path:
    sys.path.insert(0, _GATEWAY_DIR)               # A 叶 keyauth 解析兜底
import keyauth as _keyauth  # noqa: E402  （A 叶真源＝G-7 收敛）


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
        print("[gateway] key reject row failed: %s" % exc, flush=True)


# rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝插件侧 auth_key_middleware 整挂
# 退役（用户裁定原话「插件为什么关心 key？key 鉴权本来就是网关本体的职责」）＝
# /comfy/* 全矩阵鉴权归内核 key 闸统一承载；插件进程内 handle_request 零闸
# 语义（无 key 调用直通 handler 或路由错误）；_KEY_ATTR 挂值缺位＝None＝三处
# 消费点行键缺位不猜沿制（计量/审计行形制零改）。缓拆另刀期保留代码面＝
# _key_denial/_key_reject_row/_KEY_ATTR（独立形制残壳缓拆登记级）。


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
# TK-KEYWL-20261213-1 终裁⑥＝本径改落 key 闸内（rev-KEYGATE 后归内核闸统一
# 承载＝A 侧拉取腿带域内 key＝EXT 鉴权条款随动归主理路由）. 读段共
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
        print("[gateway] metering exit read failed: %s" % exc, flush=True)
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


_REPORT_ROLE = None  # set from --role launch arg (see main), J-3 甲


def _report_role():
    # J-3 甲 ruling: role = launch arg or profile current value, direct
    # read only; no source -> the key is absent from the payload.
    # Tier table is blade 4 scope; inventing aliases is banned.
    return _REPORT_ROLE or _PROF.get("role")


def _report_gpu(h):
    return next((x for x in _PROF.get("gpus", [])
                 if x.get("uuid") == h.get("gpu_uuid")), {})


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


# ---------------------------------------------------------------------------
# per-door capability rows (TK-F-20261125-2 F1-B §三 a): one row per OPEN
# door, same row-source law as the (retired, TERMDOM 刀二) unified-status
# face (the mechanical base that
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
# their own track, the two never mix), 08:1x-c (gateway duties closed set:
# probe per own config, filter alive-and-registered DiT doors, expose the
# mapping; this face is the outward declaration of duties 2+3, zero
# launch side effects), ARCH 6-d + parent-ticket 实施要点 d
# (concurrency_model declares the lane=D queue semantics; per-door
# bias/presence/alive detail; each door answers with its real /queue
# depth), J-6/J-8 甲 (real instance urls stay off both outward faces;
# host topology lives on the native diagnostics face /comfy/status only).
# ---------------------------------------------------------------------------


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
    (native diagnostics face h_gateway_status). `up` stays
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


async def _runtime_capability_rows(request):
    """INTK-0115 直修·runtime 形制兜底臂（审计取证钉死：runtime 进程内
    _door_patrol 不起＝该腿操作 TCPSite 开闭而 runtime 零 site（:4340-4342
    白纸）＝_DOORS 恒空＝_door_capability_rows 恒零行＝/comfy/ports 退化
    dit_ports:[]/routable:false（2026-12-15 NOTICE 已白纸不得据以判无实例））.

    行源换代＝现读受管实例：_managed_hosts() 中申报 role=="D" 者（对表
    _decl_roles_by_port() 申报面值＝零端口字面入码；role 缺位/非 D＝该行
    零出＝缺位不猜沿册）。逐行现测 _probe_tcp（活线律沿 21:14＝不活零外现
    痕）＋现读该实例 GET /queue（通道＝request.app["sess"] 既有会话＝零新
    session 对象；超时沿 _QUEUE_READ_TIMEOUT_S 1.5s 先例＝零新常量；失败/
    形状不合＝available/current_tasks 两键成对缺位＝R-002-2 镜像律＝永不
    null 第三态，行照出）。行键闭集沿 _door_capability_rows 既有口径＝
    vport/engine/up/available/current_tasks/max_concurrency（slots 取
    hosts 行 slots 缺省 1＝契约口径同款；max_concurrency=1 静态上限沿
    21:17 律）。本臂只在 _DOORS 空时被呼＝standalone 形制（_DOORS 非空）
    行为逐字零变＝既有 P 钉不红。顺带兑现 2026-12-16 状态面审计呈拍②
    「补 upstream 实读」方向（①/comfy/status 侧与③LLM available 双口径
    不在本笔射程＝候裁）。"""
    rows = []
    roles = _decl_roles_by_port()
    sess = request.app["sess"]
    for h in _managed_hosts():
        url = h.get("url", "")
        vport = _port_of(url)
        if roles.get(vport) != "D":
            continue                      # 申报段别缺位/非 D＝零行（缺位不猜）
        up, _ms = _probe_tcp(url)
        if not up:
            continue                      # 活线门沿 21:14＝停机零外现痕
        row = {"vport": vport, "engine": _decl_face("engine"), "up": True,
               "max_concurrency": 1}      # 21:17 静态上限＝非读数
        body = None
        try:
            async with sess.get(
                    url.rstrip("/") + "/queue",
                    timeout=aiohttp.ClientTimeout(total=_QUEUE_READ_TIMEOUT_S)
            ) as r:
                if r.status == 200:
                    body = await r.json(content_type=None)
        except Exception:
            body = None                   # 超时/HTTP 死＝两键成对缺位臂（弃权沿册）
        if isinstance(body, dict):
            running = body.get("queue_running")
            pending = body.get("queue_pending")
            if isinstance(running, list) and isinstance(pending, list):
                slots = int(h.get("slots", 1))  # contract: default slots=1
                row["available"] = max(0, slots - max(len(running),
                                                      len(pending)))
                row["current_tasks"] = {"in_flight": len(running),
                                        "queued": len(pending)}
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
    face (unified-status, retired TERMDOM 刀二) keeps its row-source law
    (射程三分立). Row keys carry the intake minimal closure (vport/
    engine/up/available/current_tasks/max_concurrency). Host-port
    topology is not advertised here (J-8 甲); the native diagnostics
    face h_gateway_status keeps it untouched.
    INTK-0115 换代注：行源两臂＝_DOORS 非空（standalone 形制＝patrol 在岗
    喂门表＋_QUEUE_READS 缓存）→ _door_capability_rows 逐字零变；_DOORS 空
    （runtime 形制＝零 site 零 patrol＝门表恒空）→ _runtime_capability_rows
    现读受管 D 段实例（行键闭集/活线门/两键成对缺位律同册）。routable 语义
    沿现腿＝bool(rows) 且逐行 up。
    """
    rows = _door_capability_rows()
    if not rows and not _DOORS:
        # runtime 形制兜底臂（_DOORS 空＝门表腿天然零行＝改以现读出行；
        # standalone 形制 _DOORS 非空时本臂不触＝现行为逐字保全）
        rows = await _runtime_capability_rows(request)
    # rev-REGCONSUME 刀一②＝词汇贯通（票 §②-2＝查询面注册语义节并入现链＝
    # 禁另立第二套在册回显＝本票＝形制真源持有者）＝只加顶层 `registry` 键
    # ＝契约加键沿超集律（INTK-0115 先例＝零滚版）；行制＝_registry_rows()
    # 单一读腿现出（capabilities/aliases 逐字节原样＝AC-4 零翻译硬闸）；
    # 读腿缺位＝整键缺位（缺位不猜不造第三态）。dit_ports/routable 现腿零动。
    payload = {
        "ok": True,
        "gateway": {"port": _SERVE_PORT, "bind": _SERVE_HOST,
                    "submit": "/prompt", "poll": "/history", "events": "/ws",
                    "version": "rev17g"},
        "dit_ports": rows,
        "routable": bool(rows) and all(r["up"] for r in rows),
        "server_time": int(time.time()),
    }
    reg_rows = _registry_rows()
    if reg_rows is not None:
        payload["registry"] = reg_rows
    return web.json_response(payload)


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
# in split_gateway.py (M-2 甲案: landing point named = this file, env-first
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
        print("[gateway] door %d close failed: %s" % (vport, exc), flush=True)
        return
    d["site"] = None
    d["open"] = False
    for _hk in _DOOR_DEATH_HOOKS: _hk(vport)
    print("[gateway] door %d closed (%s upstream %s)"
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
        print("[gateway] door %d open failed: %s" % (vport, exc), flush=True)
        return
    d["site"] = site
    d["open"] = True
    print("[gateway] door %d open (bind %s upstream %s)"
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
    -> doors change" never needs a gateway restart (hard term ③). F1-A:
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
            print("[gateway] door patrol error: %s" % exc, flush=True)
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
            print("[gateway] tier table rejected %s: %s" % (path, why),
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
# admission ledger writer (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1):
# the VRAM waterline leg (blade 4-C S1 e) is retired — the gateway no
# longer reads GPU free/total, no D floor, no waterline reject line;
# VRAM scheduling belongs to the host. What remains here is the single
# ledger writer shared by the RAM admission leg, the resident
# observation leg and the yield/gap_shrink/gauge legs.
# ---------------------------------------------------------------------------
# _TIER_EVENTS 锁＝准入账写手专属锁（TERMDOM 刀二随 tier switch chain 段
# 退场只留锁本体＝_admission_ledger_write 仍持用＝锁随活消费腿存续，
# tier event 写手本体随控制面退场）。
_TIER_EVENTS = threading.Lock()


def _admission_ledger_write(rec):
    """One ledger file (facade_admission.jsonl) — never a second: the RAM
    admission leg (TK-RAM-20261201-32 ⑤落账) and the resident
    observation leg share this writer and the same _TIER_EVENTS lock.
    （TERMDOM 刀二分面裁定＝三账名目 facade_admission/facade_profile_events/
    facade_task_metering 沿册零迁＝运行数据面值非内码名＝append-only 史面＋
    A 侧 metering 游标跨版连续律＝票面刀二载荷只点名 keys 台账族更名。）"""
    try:
        with _TIER_EVENTS:
            with open(os.path.join(env.work_dir(),
                                   "facade_admission.jsonl"),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[gateway] admission ledger write failed: %s" % exc, flush=True)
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
    语义: 读数/阈值全落账, unlock_ref="ram_pad"). GR-2 double-entry
    retired (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1): the VRAM
    waterline leg is gone — VRAM scheduling belongs to the host; the
    RAM leg is the gateway's only admission rejector.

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
    _LEG_RECOVERY judges the action type only (D/full/V -> free); any
    other face value (table-out seg, or the T->shrink type which stays
    out of this leg — TE 峰属候选②判退随注) = zero action + 落账 line,
    缺位不猜沿册. 恰一发 per cooldown window per ctx; the POST reuses
    _free byte-for-byte (吞异常体＝让路腿永不成为第二失败源沿乙域钉).
    Ledger: one named row {leg:"yield", ts, ctx, seg, action, target,
    cooldown_s} on facade_admission.jsonl (ts 自携沿 :546/:2576 先例＝
    勘正注④c; 与拒行同文件可反查因果); a stamp-skipped window lands
    no row."""
    if ctx is None or not host_url:
        print("[gateway] gate-reject yield seg %s: ctx/host 缺位＝零动作"
              "(缺位不猜)" % seg, flush=True)
        return
    act = _LEG_RECOVERY.get(seg)
    if act != "free":
        print("[gateway] gate-reject yield seg %s action %r: zero-action "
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
    """Virtual door lines for one tier profile. The waterline half is
    retired (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 §1.5): no GPU
    free reading, no D-floor judgement, no admission reject line —
    door declaration is unconditional on VRAM. vport null/absent in
    the table = declared no-door (local-split shape: doors empty =
    offline for the NAS face), which is a declaration, not a
    rejection. Bind comes from the tier/profile data plane only —
    never a NIC literal in code (§三 j).

    `ledger`/`decisions`/`role` are kept for call-shape compatibility
    (the want face passes ledger=False, decisions=[]) but produce no
    side effects: no judgement tuples are collected and no ledger
    line is landed (the flip-only landing is retired with the
    waterline leg)."""
    lines = []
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
# The want set = declaration half only (the current role tier's
# instances, i.e. the explicit planning declaration, only ever
# changed by a human edit). The admission waterline half is retired
# (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 §1.5): _tier_door_lines
# declares doors unconditionally on VRAM and lands no ledger line.
# The TCP-alive half is NOT folded in here: it stays exactly where
# 4-A put it, the patrol's _probe_tcp health gate (a door opens only
# for a live upstream, a door closes when the upstream drops).
# Everything opens/closes through _ensure_doors/_door_open/_door_close
# — zero new invention.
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
# Ledger de-dup (边界约束② + rev2 D-1定形) retired with the waterline
# leg (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 §1.5): _tier_door_lines
# collects no judgements and lands no line, so the want cache keeps no
# admission baseline (6-tuple); the flip-only landing is gone.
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
                          #  computed_at, lines) — 6-tuple rebound
                          #  atomically (GIL, lock-free like the
                          #  _PROF_CACHE / _TIER_CACHE precedents);
                          #  the admission-baseline 7th slot is retired
                          #  with the waterline leg
                          #  (TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1).
_WANT_REJECT_STAMP = None  # (path, guard, why) of the last fallback print


def _want_door_lines():
    """The patrol's wanted door set: declaration half only (the waterline
    half is retired — TK-MAINT-VRAM-ADMISSION-RETIRE-20261226-1 §1.5:
    _tier_door_lines declares doors unconditionally on VRAM and lands no
    ledger line; alive half = the patrol health gate). Returns the
    _doors_of shape {vport: {"bind", "upstream"}}; bind carries over
    from the profile doors section for the same vport (缺位 = the
    loopback default of _doors_of), so NIC addresses live only on the
    data plane — never a code literal."""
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
            print("[gateway] tier table rejected %s: %s (want falls back to "
                  "the profile doors face)" % (tier[0], why), flush=True)
            _WANT_REJECT_STAMP = stamp
        _WANT_CACHE = (tier[0], tier[1], prof_guard, role, now,
                       _doors_of(_PROF))
        return _WANT_CACHE[5]
    _WANT_REJECT_STAMP = None
    tl = _tier_door_lines(role, prof, ledger=False, decisions=[])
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
    _WANT_CACHE = (tier[0], tier[1], prof_guard, role, now, lines)
    return lines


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


def _is_history_face(path):
    """history 面判定（TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1 刀 A）：
    /history 与 /history/* 收归路由册 h_history 应答，永不经 _door_forward
    转发到段宿主原生 /history（上游只见提交原始图，零段结构）。"""
    return path == "/history" or path.startswith("/history/")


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
        if up and _door_path_hit(path) and not _is_history_face(path):
            return await _door_forward(request, up, path_qs)
        # TK-MAINT-HISTORY-ORIGINAL-GRAPH-20261223-1 刀 A：history 面收归
        # h_history（读 Job.history_entry() 冻结原始图），永不转发宿主段图。
        # 裸 /history（无别名前缀）未注册路由，须按 path 注入 pid 再调；
        # 带别名前缀时路由册已匹配，match_info.pid 既在位零动。
        if _is_history_face(path):
            if path != _ALIAS_PREFIX + "/history" and not path.startswith(_ALIAS_PREFIX + "/history/"):
                request.match_info["pid"] = path[len("/history/"):] \
                    if path.startswith("/history/") else ""
            return await h_history(request)
        # management/native-diagnostics paths on a door: same handlers
        # (寄居 semantics, whole-machine answers) — fall through.
    return await handler(request)


def _managed_hosts():
    """Managed instances = profile hosts carrying a watch section — the set
    this face can start/stop (same section the watchlist hands the watchdog).
    Role targets stay unresolvable until the tier table exists (4-C): they
    answer 501 rather than a half-implemented tier switch."""
    return [h for h in _HOSTS if isinstance(h.get("watch"), dict)]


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
    门归因＝自账总量复制填充」态随本裁换代＝本面不复制自账总量
    （旧 409 守卫臂 _inflight_total 随控制面 TERMDOM 刀二退场）。"""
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


def _decl_expose_names():
    """EXPVIZ 刀一·申报外露白名单回读腿（ADR-EXPVIZ §四.5 白纸附挂节消费面）：
    值源＝_DECL.status_exposure.expose（guard entry name 账键白名单＝按名不按
    端口＝本腿零端口字面）；节缺位/expose 缺位/空数组/非字符串元素全剔除后为
    空＝None＝缺省态零实例身份外露（`ports` 键整键不出现＝缺位不猜不造第三态）。
    未命中 name 的降格归因在校验器面（plugin_declaration.check_exposure_face
    ＝fail-open 族）＝本腿只按 name 对表，对不上的 name 天然零行。"""
    se = (_DECL or {}).get("status_exposure")
    if not isinstance(se, dict):
        return None
    ex = se.get("expose")
    if not isinstance(ex, list):
        return None
    names = [n for n in ex if isinstance(n, str) and n.strip()]
    return names or None


# ---- TK-UNIGW-GWFACADE-20261220-1 载荷 C·逐实例 GPU 自报腿（ADR §9.3/§9.4）----
# 值源＝rev17l 同款引擎自报律（该实例在哪卡由实例自陈＝零跨域 join 零第二本账
# ＝零新增申报键零 config 解析）：该宿主 /system_stats devices[] 自报面＝
# name 自报串原样（cuda:N … : <alloc> 包裹＝版本免疫＝零裁剪）＋
# vram_total/vram_free → round(字节/2**30,1)（GiB·1 位小数＝§9.3 消歧白纸）；
# 多设备取 index==0 主设备；devices 空/坏形/宿主超时/死＝gpu 键缺位（缺位
# 不猜）。/system_stats 较重→每宿主 TTL 2.0s 缓存（沿内核 _engine_live_
# snapshot 先例＝GIL 原子整体重绑无锁纪律＝字典重绑整体替换）；与现
# per-request TCP 存活探针分立（TCP 廉价不缓存沿 EXPVIZ 现腿）。expose 收敛
# 态下每请求最坏 1 次 /system_stats（入口 D 宿主），TTL 窗内零触。
_SYSSTAT_GPU_TTL_S = 2.0
_sysstat_gpu_cache = None    # {host_url: (mono_ts, gpu|None)}＝逐宿主窗＝整体重绑


def _sysstat_gpu_snapshot(urls):
    """逐宿主 /system_stats gpu 快照（逐宿主 TTL 窗＝窗内复用零重探）.

    → {host_url: gpu dict|None}；任何异常＝上次面（永不 raise＝展示面
    fail-soft 沿内核 engine_live 口径）。GPU 读数走缓存不破每请求实时律
    （适用范围＝聚合计算层＝ADR §9.4 白纸）。"""
    global _sysstat_gpu_cache
    now = time.time()
    prev = _sysstat_gpu_cache or {}
    face = {}
    for url in urls:
        ent = prev.get(url)
        if ent is not None and now - ent[0] < _SYSSTAT_GPU_TTL_S:
            face[url] = ent[1]           # 窗内复用（含缺位态＝不重探不猜）
            continue
        try:
            doc = _get(url, "/system_stats", timeout=4)
        except Exception:
            face[url] = None
            prev[url] = (now, None)
            continue
        devs = doc.get("devices") if isinstance(doc, dict) else None
        if not isinstance(devs, list) or not devs:
            face[url] = None
            prev[url] = (now, None)
            continue
        entries = [d for d in devs if isinstance(d, dict)]
        if len(entries) != len(devs):
            face[url] = None
            prev[url] = (now, None)
            continue
        dev = None
        for d in entries:
            if d.get("index") == 0 and not isinstance(d.get("index"), bool):
                dev = d
                break
        if dev is None and len(entries) == 1:
            dev = entries[0]
        if dev is None:
            face[url] = None
            prev[url] = (now, None)
            continue
        gpu = {}
        nm = dev.get("name")
        if isinstance(nm, str) and nm.strip():
            gpu["name"] = nm
        vt = dev.get("vram_total")
        if (isinstance(vt, (int, float)) and not isinstance(vt, bool)
                and vt > 0):
            gpu["vram_total_gb"] = round(vt / float(2 ** 30), 1)
        vf = dev.get("vram_free")
        if (isinstance(vf, (int, float)) and not isinstance(vf, bool)
                and vf >= 0):
            gpu["vram_free_gb"] = round(vf / float(2 ** 30), 1)
        face[url] = gpu or None
        prev[url] = (now, face[url])
    _sysstat_gpu_cache = dict(prev)      # GIL 原子整体重绑（无锁纪律沿册）
    return face


async def h_gateway_status(request):
    # EXPVIZ 刀一换代（ADR-EXPVIZ-vport暴露面裁定-20261216 §四＝采甲案角色聚合
    # 行制）：出包聚合层换代＝segments[] 逐申报段一行（role/instances/
    # instances_up/all_open/in_flight）＝零 vport 身份；顶层 in_flight 逐 vport
    # 键 map 与逐受管实例 ports[] 两键退场不留双形；`ports` 名分语义换代＝
    # 「受管全集」→「申报外露子集」（status_exposure.expose 白名单在场且非空
    # 才出键，缺位＝整键不出现＝缺位不猜）。取值腿零重写（_decl_roles_by_port/
    # _running_jobs_by_port/_managed_hosts/_probe_tcp＝端口键聚合后即弃＝内部
    # 映射不出包）。每请求实时计算律沿册（非缓存复用）。缺位不猜律沿册＝段别
    # 缺位的实例不聚入任何段行、在途读数不猜归属（段行 in_flight 只计已归因
    # 者）；段无实例时 all_open 键不出现（§四.1）；queued 补喂腿缺位如实零预。
    # A 侧两问机答（§4.4）＝segments 中 role=="D" 行 instances/in_flight 之和。
    # 码面零端口字面沿契约 §二硬律（守卫钉＝写面 grep 数字字面零命中）：段别
    # 枚举与外露白名单全取申报面值，无段别词/端口字面入码。
    # INTK-0115 直修·聚合层补三枚顶层标量键（instances_total/instances_up/
    # in_flight_total）：理由＝监视页 /monitor 插件卡 fetch-frame 通用腿只渲染
    # 标量与纯数值数组（monitor.js fillFrameCard），EXPVIZ 甲案聚合层换代后
    # segments[]/ports[] 皆对象数组＋字符串标量＝主数值位渲染不出＝空卡。
    # 值从既有 per_host 现算＝只加键不改既有键＝契约加键沿超集律（零滚版）。
    # 顶层 role 自报键（J-3 甲＝launch arg 或 profile 值，无源＝键缺位）与
    # last_good 档位直读键（4-C d 项/V12＝表缺席时缺位）两腿零动。
    roles = _decl_roles_by_port()
    running_by_port = _running_jobs_by_port()
    doors = {d["upstream"]: d for d in _DOORS.values()}
    # 逐受管实例现测一次（探针单源沿册＝每实例一枚 _probe_tcp），随后按段聚合
    per_host = []
    for h in _managed_hosts():
        url = h.get("url", "")
        vport = _port_of(url)
        d = doors.get(url)
        up, _ms = _probe_tcp(url)
        per_host.append({"vport": vport,
                         "open": bool(d["open"]) if d else True,
                         "up": up,
                         "flight": running_by_port.get(vport, 0),
                         "role": roles.get(vport)})
    # 段别枚举＝申报 guard_entries role 首现序（申报缺位＝零段行＝如实缺位不猜）
    seg_order = []
    for g in (_DECL or {}).get("guard_entries", []) or []:
        if isinstance(g, dict):
            _r = g.get("role")
            if isinstance(_r, str) and _r.strip() and _r not in seg_order:
                seg_order.append(_r)
    for e in per_host:
        if e["role"] and e["role"] not in seg_order:
            seg_order.append(e["role"])
    segments = []
    for _rl in seg_order:
        rows = [e for e in per_host if e["role"] == _rl]
        row = {"role": _rl,
               "instances": len(rows),
               "instances_up": sum(1 for e in rows if e["up"])}
        if rows:
            row["all_open"] = all(e["open"] for e in rows)
        row["in_flight"] = sum(e["flight"] for e in rows)
        segments.append(row)
    payload = {"segments": segments,
               # INTK-0115·聚合三标量键（逐受管实例现算＝fetch-frame 通用腿
               # 主数值位可渲＝对象数组渲不出的换代缺陷直修；超集律只加键）
               "instances_total": len(per_host),
               "instances_up": sum(1 for e in per_host if e["up"]),
               "in_flight_total": sum(e["flight"] for e in per_host),
               # TK-MON-PLUGCARD 卡2 主数值词汇统一＝别名键（与 in_flight_total
               # 同值同式＝既有消费方零触只加键＝超集律；卡2 声明 value_key 改
               # 读 inflight 与卡1 同词汇）
               "inflight": sum(e["flight"] for e in per_host),
               # 同票卡2 port 键改显 MMD 实例端口（用户裁 2026-12-23＝不显网关
               # 8080）＝字符串面值直出（"1101/2001/3001" 形）＝声明面 port 行
               # 直读零渲染改动；枚举源＝per_host vport（_managed_hosts 现成
               # 零新探测）＝升序定序；空册＝键缺位不猜（声明面 port 行如实标缺）
               "port_display": "/".join(str(e["vport"]) for e in
                                        sorted(per_host, key=lambda e: e["vport"]))
                               or None}
    if payload["port_display"] is None:
        payload.pop("port_display")
    # TK-MON-PLUGCARD-SYMCARDS 卡2 段②③对称落卡＝逐对象六键（用户裁
    # 2026-12-23 00:36「端口号+承载对象：1101-DiT，2001-TE，3001-VAE；
    # 并发数 DiT n/1，TE n/1，VAE n/1」）：端口三键＝字符串面值（per_host
    # vport 按角色对表直出）＋flight 三键＝数字（running_by_port 现成零新
    # 探测）；角色码→键名映射 D→dit/T→te/V→vae 入插件码面（主理人裁
    # 2026-12-23 C-3＝插件自持面·K-6 内核零解释律不侵·码面零端口数字
    # 字面沿契约）；角色缺位＝该键缺位不猜零第三态；空册＝六键全缺位。
    _role_key_map = {"D": "dit", "T": "te", "V": "vae"}
    for _e in per_host:
        _rk = _role_key_map.get(_e["role"])
        if not _rk:
            continue                    # 角色缺位＝该键缺位不猜（缺位不猜律）
        payload["%s_port" % _rk] = str(_e["vport"])
        payload["%s_flight" % _rk] = _e["flight"]
    # 申报外露臂（§四.5）：白名单在场非空＝ports[] 恰含白名单行（name→申报
    # port→受管对表＋role 段别键＝与段聚合同源（roles 按 vport 对表直读），
    # role 缺位＝该键缺位＝缺位不猜不造第三态；对不上的 name 零行＝降格臂
    # 语义＝缺位不猜）；缺位＝缺省态
    expose = _decl_expose_names()
    if expose:
        name_port = {}
        name_model = {}
        for g in (_DECL or {}).get("guard_entries", []) or []:
            if (isinstance(g, dict) and isinstance(g.get("name"), str)
                    and isinstance(g.get("port"), int)):
                name_port[g["name"]] = g["port"]
                if isinstance(g.get("model"), str) and g["model"].strip():
                    name_model[g["name"]] = g["model"]
        by_vport = {e["vport"]: e for e in per_host}
        prows, seen_names = [], set()
        for nm in expose:
            if nm in seen_names:
                continue
            seen_names.add(nm)
            e = by_vport.get(name_port.get(nm))
            if e is None:
                continue
            row = {"name": nm, "vport": e["vport"]}
            if roles.get(e["vport"]) is not None:
                row["role"] = roles[e["vport"]]
            # rev-EXPWIDE 行加一键＝engine＝同 name 命中申报 guard_entries[].model
            # 直读（后端家族名＝对表身份键非连接入口＝端口语义三分沿 ADR-EXPVIZ）；
            # model 缺位＝该键缺位＝缺位不猜沿制；其余六键零动＝超集律
            if nm in name_model:
                row["engine"] = name_model[nm]
            row["open"] = e["open"]
            row["upstream_up"] = e["up"]
            row["in_flight"] = e["flight"]
            prows.append(row)
        # TK-UNIGW-GWFACADE-20261220-1 载荷 C（ADR §9.3·rev17l 引擎自报律）＝
        # 外露行挂 gpu 对象＝该宿主 /system_stats 自报 devices[] 派生（每宿主
        # TTL 2.0s 缓存腿＝§9.4 预算白纸）；宿主超时/死/坏形＝该行 gpu 键缺位
        # （缺位不猜＝行照出零扰动）；与 per-request TCP 存活探针分立零触。
        url_by_port = {}
        for _h in _managed_hosts():
            _p = _port_of(_h.get("url", ""))
            if _p:
                url_by_port.setdefault(_p, _h.get("url", ""))
        _urls = [u for u in (url_by_port.get(r["vport"]) for r in prows) if u]
        _gface = _sysstat_gpu_snapshot(_urls) if _urls else {}
        for r in prows:
            _g = _gface.get(url_by_port.get(r["vport"]))
            if _g is not None:
                r["gpu"] = _g
        payload["ports"] = prows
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
    # rev-REGCONSUME 刀一②＝/comfy/status 同链并入注册语义节（与 /comfy/ports
    # 同一行源 _registry_rows()＝单一读腿零第二套回显）＝只加键沿超集律＝
    # 读腿缺位＝键缺位（缺位不猜沿制）。segments/ports 现腿零动。
    reg_rows = _registry_rows()
    if reg_rows is not None:
        payload["registry"] = reg_rows
    return web.json_response(payload)


# ===========================================================================
# rev-SWITCHCTRL（TK-UNIGW-SWITCHCTRL-20261217-1）＝控制面基建首刀：申报面
# 热开关（split-switch）＋首个受闸写面 POST /comfy/admin/split-switch＋审计行
# ＋管控页骨架 GET /comfy/admin。
# 控制链契约真源＝HR-20261217-ADMFACE 条目38（通用控制链＝真源在申报面→mtime
# 守卫热读（≤5s 零重启，HOTWIRE 巡检拍同款常驻成本≈一次 stat）→POST /comfy/
# admin/* 写面（key 闸复用＋审计行统一形制 ts/key_fp/object/old/new）→管控页
# 控制卡）。开关真源＝申报面布尔（条目35 白纸）＝git-tracked 申报件＝仓机制层
# 持有＝专家包零状态宣称不触（票三问②）。key 闸＝auth_key_middleware 同一闸
# （method×path 全矩阵 default-deny＝闸先于路由）＝AC-11 与提交面同闸语义＝
# 401 三段体字节对等（handler 零二次闸＝单源律）。
# ===========================================================================

_SPLIT_SWITCH_CACHE = None   # (path, (mtime_ns,size)|None, value|None, why|None)
_SPLIT_SWITCH_STAMP = None   # print-once 归因族（path, guard, why）沿 *_REJECT_STAMP 先例
_ADMIN_WRITE_LOCK = threading.Lock()   # 本写面专属锁（三锁各族独立零共锁沿册律）
_ADMIN_AUDIT_FILE = "comfy-admin-audit.jsonl"
# admin 页资产落位＝插件自家目录（票 v1.1 签注＝表2-1 engineer 写域行原样实例化
# ＝_plugin_decl.__file__ 同包零第二路径源＝_ADMIN_DIR 派生单源）
_ADMIN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "admin")


def _split_switch_face():
    """申报段布尔装载腿（票 §二-1 白纸＝(mtime_ns,size) 守卫缓存＝
    _WEIGHTS_CACHE/_TIER_CACHE 先例逐字形制＝命中一次 os.stat 零开零解析）：
    读申报件 split_switch.value（真源＝申报面＝条目35＝路径单源取
    _plugin_decl.DECLARATION_PATH＝装载器同文件零第二源）。缺节/缺键/非布尔
    ＝last-good 优先、无 good＝缺省 False（直投安全缺省＝缺省不分段、整图直投
    D 段宿主；分段须显式开启＝呈拍五裁）＋一行归因 print-once＝禁静默猜值。
    热改随下一守卫拍生效＝≤5s 承诺面值
    （呈拍二甲案秒级＝HOTWIRE 撤/增申报 ≤5s 同款读数形制）。"""
    global _SPLIT_SWITCH_CACHE, _SPLIT_SWITCH_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _SPLIT_SWITCH_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2] if cache[2] is not None else False   # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            sec = doc.get("split_switch") if isinstance(doc, dict) else None
            v = sec.get("value") if isinstance(sec, dict) else None
            if isinstance(v, bool):
                value = v
            else:
                why = "split_switch section absent or value not bool"
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（F-4 族＝坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _SPLIT_SWITCH_STAMP != stamp:
            print("[gateway] split-switch face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept value=%s" % good) if good is not None
                     else "no good face = default False"), flush=True)
            _SPLIT_SWITCH_STAMP = stamp
    else:
        _SPLIT_SWITCH_STAMP = None
    _SPLIT_SWITCH_CACHE = (path, guard, good, why)
    return good if good is not None else False


_SYNC_CALLER_IPS_CACHE = None   # (path, (mtime_ns,size)|None, tuple|None, why|None)
_SYNC_CALLER_IPS_STAMP = None   # print-once 归因族（path, guard, why）沿 *_REJECT_STAMP 先例
_SYNC_HIGHEST_VERSION = None    # 进程内单调守卫 best-effort（重启复位＝文件为唯一真源）
_SYNC_CONTENT_KEYS = ("models", "workflow", "bindings", "params", "entries")
_SYNC_UA_PREFIX = "NASGateway/"


def _sync_caller_ips_face():
    """申报段 sync_caller_ips 装载腿（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-2）：
    (mtime_ns,size) 守卫缓存（_split_switch_face 同形制＝命中一次 os.stat 零开零
    解析·热改 ≤5s 生效·独立模块级槽零共锁）。缺节/缺键/非数组/含非精确 IPv4
    元素＝last-good 优先、无 good＝None（消费腿 fail-closed 恒拒 403＋一行归因
    print-once·禁静默猜值）。只收精确 IPv4 字符串（与 check_shape 同律·
    isinstance 守卫先行·禁 CIDR/通配）。"""
    global _SYNC_CALLER_IPS_CACHE, _SYNC_CALLER_IPS_STAMP
    path = _plugin_decl.DECLARATION_PATH
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _SYNC_CALLER_IPS_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache[2]                 # hit: zero open/parse
    value, why = None, None
    if guard is None:
        why = "declaration face absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "declaration read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            raw = doc.get("sync_caller_ips") if isinstance(doc, dict) else None
            if raw is None:
                why = "sync_caller_ips section absent"
            elif not isinstance(raw, list) or not raw:
                why = "sync_caller_ips section absent or not a non-empty array"
            else:
                import ipaddress
                ips = []
                for x in raw:
                    if not (isinstance(x, str) and "/" not in x
                            and "*" not in x):
                        why = "sync_caller_ips element not exact IPv4: %r" % (x,)
                        break
                    try:
                        if not isinstance(ipaddress.ip_address(x),
                                          ipaddress.IPv4Address):
                            why = "sync_caller_ips element not IPv4: %r" % (x,)
                            break
                    except Exception:
                        why = "sync_caller_ips element not IPv4: %r" % (x,)
                        break
                    ips.append(x)
                if why is None:
                    value = tuple(ips)
    good = value
    if good is None and cache is not None and cache[2] is not None:
        good = cache[2]                 # last-good 保旧（坏面不撤已装值）
    if why is not None:
        stamp = (path, guard, why)
        if _SYNC_CALLER_IPS_STAMP != stamp:
            print("[gateway] sync-caller-ips face degraded %s: %s -- %s"
                  % (path, why,
                     ("last-good kept %d ip(s)" % len(good)) if good
                     else "no good face = fail-closed 403"), flush=True)
            _SYNC_CALLER_IPS_STAMP = stamp
    else:
        _SYNC_CALLER_IPS_STAMP = None
    _SYNC_CALLER_IPS_CACHE = (path, guard, good, why)
    return good


def _sync_key_fp(request):
    """审计行 key_fp 现算（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-1）：
    请求头 x-api-key／Authorization 经 _keyauth.fp_of 现算（_KEY_ATTR 挂值在
    runtime 形制缺位为 None·禁依赖）。头缺位／非字符串／fp_of 抛错一律 None
    （fail-open 审计壳·不拦控制动作）。Authorization Bearer 前缀剥离沿
    key_fp_from_headers 同款口径。"""
    try:
        hdrs = request.headers or {}
    except Exception:
        return None
    try:
        raw = hdrs.get("x-api-key") or hdrs.get("X-Api-Key")
        if not raw:
            auth = hdrs.get("Authorization") or hdrs.get("authorization")
            if isinstance(auth, str) and auth.lower().startswith("bearer "):
                raw = auth[7:].strip()
            elif isinstance(auth, str) and auth.strip():
                raw = auth.strip()
    except Exception:
        return None
    if not isinstance(raw, str) or not raw:
        return None
    try:
        return _keyauth.fp_of(raw)
    except Exception:
        return None


def _admin_audit_row(object_name, key_fp, old_v, new_v):
    """审计行 append＝out_dir/comfy-admin-audit.jsonl（ADMFACE 条目38 统一形制
    四键 {ts,key_fp,object,old,new}＝各控制对象共用一条链一本账＝禁对象各立账）；
    key_fp＝闸校验挂值 fp（单源律＝禁重读 header）。fail-open 壳＝写炸一行归因
    不拦控制动作（计量 fail-open 先例逐字）；锁本账专属独立。"""
    try:
        with _ADMIN_WRITE_LOCK:
            with open(os.path.join(env.work_dir(), _ADMIN_AUDIT_FILE),
                      "a", encoding="utf-8") as f:
                f.write(json.dumps(
                    {"ts": int(time.time()), "key_fp": key_fp,
                     "object": object_name, "old": old_v, "new": new_v},
                    ensure_ascii=False) + "\n")
    except Exception as exc:
        print("[gateway] admin audit row write failed: %s" % exc, flush=True)


async def h_admin_switch(request):
    """写面首枚＝POST /comfy/admin/split-switch（key 闸＝middleware 同闸复用
    现腿＝AC-11 语义与提交面一致＝401 先于路由零新闸面）。请求体闭集
    {"value": true|false}（严格布尔＝禁真值性猜值沿册；其余形状 400 具名
    shape_error 族沿现码三面）→ 申报文件重载→只换 split_switch 节→原子写
    （tmp+os.replace＝零半面窗）→审计行（先落行后回包）→回
    {ok, value, effective_by_s:5}。申报面不可读＝500 具名（写面前置读败＝
    不猜不写）；AC-14 控制链同源＝本写面与手改申报文件对巡检/守卫拍恒等
    （同一真源同一守卫腿）。"""
    key_id = getattr(request, _KEY_ATTR, None)
    _klabel, kfp = key_id if key_id is not None else (None, None)
    try:
        body = await request.json()
    except Exception:
        return web.json_response(
            {"error": {"message": 'body must be JSON {"value": true|false}',
                       "type": "shape_error",
                       "code": "bad_switch_body"}}, status=400)
    if not isinstance(body, dict) or set(body) != {"value"} \
            or not isinstance(body.get("value"), bool):
        return web.json_response(
            {"error": {"message": 'body closed set = {"value": true|false}',
                       "type": "shape_error",
                       "code": "bad_switch_body"}}, status=400)
    new_v = body["value"]
    path = _plugin_decl.DECLARATION_PATH
    with _ADMIN_WRITE_LOCK:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            print("[gateway] admin switch refused: declaration unreadable: %s"
                  % exc, flush=True)
            return web.json_response(
                {"error": {"message": "declaration face unreadable",
                           "type": "gateway_error",
                           "code": "declaration_unreadable"}}, status=500)
        sec = doc.get("split_switch") if isinstance(doc, dict) else None
        old_v = sec.get("value") if isinstance(sec, dict) else None
        if not isinstance(old_v, bool):
            old_v = False               # 缺省态面值（直投安全缺省 False＝非猜值）
        doc["split_switch"] = {"value": new_v}
        tmp = path + ".sw.tmp"
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(doc, f, ensure_ascii=False, indent=2)
                f.write("\n")
            os.replace(tmp, path)       # 原子写＝os.replace 单点替换
        except Exception as exc:
            print("[gateway] admin switch write failed: %s" % exc, flush=True)
            return web.json_response(
                {"error": {"message": "declaration write failed",
                           "type": "gateway_error",
                           "code": "declaration_write_failed"}}, status=500)
    _admin_audit_row("split_switch", kfp, old_v, new_v)
    print("[gateway] split-switch -> %s by fp=%s (audit row appended)"
          % (new_v, kfp), flush=True)
    return web.json_response({"ok": True, "value": new_v,
                              "effective_by_s": 5})


async def h_admin_registry_sync(request):
    """POST /comfy/admin/registry-sync（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-1）
    ＝同步指令受理腿（非注册表管理腿）：只带版本＋实例范围，受理后作废读腿
    守卫缓存＋同步强制重读＋回执重读结果；零写注册表文件、零转存、零内容校验。

    鉴权两层：内核 key 闸顶闸（唯一真源·401 先于路由·零新代码）＋handler 内
    NASGateway UA ∧ 申报段 sync_caller_ips 精确 IPv4 合取硬门（任一不合 403
    caller_not_pool_gateway·与内核 config 名单两本账分立·禁直调归因面判定）。
    校验序：体形制 → 实例名册 → UA∧IP 合取 → 版本单调 → 守卫换代重读。
    版本词典序比较：低于最高版 409 stale_version；等于最高版 200 幂等臂
    （applied:false·不作废不重读·不落审计行）；    高于/未受理过＝同步臂：registry_load 同步重读（零后台任务零超时处置·沿
    h_admin_switch 同步 open 先例）→ 审计行先落后回包 → 更新最高版。
    强制重读＝(mtime_ns,size) 守卫换代：文件已落位则必重读（指令到达时文件
    已改·守卫换代即重装载），文件未变则守卫命中零开零解析（热读兜底已感知·
    同内容终态等价）；不调 invalidate()：作废清 _CACHE 会使读腿 last-good
    保旧臂（registry_load :272-274·依赖入口 cache）不触发，坏形重读得
    unavailable 而非 last_good_kept——与票 S5 last_good_kept 语义互斥，
    故同步臂以守卫换代重读实现强制重读（文件改必重读·坏形保旧·计数恰 1 次）。"""
    global _SYNC_HIGHEST_VERSION
    try:
        body = await request.json()
    except Exception:
        return web.json_response(
            {"error": {"message": 'body must be JSON {"registry_version": str,'
                                   ' "instances": [str, ...]}',
                       "type": "shape_error",
                       "code": "bad_sync_body"}}, status=400)
    if not isinstance(body, dict):
        return web.json_response(
            {"error": {"message": 'body must be JSON {"registry_version": str,'
                                   ' "instances": [str, ...]}',
                       "type": "shape_error",
                       "code": "bad_sync_body"}}, status=400)
    # 内容键优先拒收（AC-3 不转存机械防线）：带注册表数据键的体不论其余
    # 形制一律具名 content_not_accepted，接口无接收内容通道
    if any(k in body for k in _SYNC_CONTENT_KEYS):
        return web.json_response(
            {"error": {"message": "registry content not accepted: sync carries"
                                   " version + instance scope only",
                       "type": "shape_error",
                       "code": "content_not_accepted"}}, status=400)
    if set(body) != {"registry_version", "instances"}:
        return web.json_response(
            {"error": {"message": 'body closed set = {"registry_version": str,'
                                   ' "instances": [str, ...]}',
                       "type": "shape_error",
                       "code": "bad_sync_body"}}, status=400)
    version = body.get("registry_version")
    insts = body.get("instances")
    if not (isinstance(version, str) and version
            and len(version) <= 256) \
            or not (isinstance(insts, list) and insts
                    and all(isinstance(x, str) and x for x in insts)):
        return web.json_response(
            {"error": {"message": 'registry_version: non-empty string (<=256);'
                                   ' instances: non-empty string array',
                       "type": "shape_error",
                       "code": "bad_sync_body"}}, status=400)
    # 实例名册校验：申报 registry_paths 名册（declared_paths 消费面·缺位拒）。
    # 名册在场但含未知名 → 400 unknown_instance；名册整体缺位（申报缺节）
    # → 名册为空不做未知名拒放，落同步臂如实回执 unavailable（registry_path_unset）
    paths, pwhy = _registry_face.declared_paths()
    if paths:
        roster = {e["name"] for e in paths}
        unknown = [x for x in insts if x not in roster]
        if unknown:
            return web.json_response(
                {"error": {"message": "unknown instance(s): %s"
                           % ", ".join(unknown),
                           "type": "shape_error",
                           "code": "unknown_instance"}}, status=400)
    # UA∧IP 合取硬门（client_ip 经 _runtime_fixed_async 的 mr["client_ip"]
    # 注入·缺位/非字符串 fail-closed 恒拒·禁转发头兜底）
    ua = ""
    try:
        ua = request.headers.get("User-Agent") or ""
    except Exception:
        ua = ""
    try:
        cip = request.get("client_ip")
    except Exception:
        cip = None
    ips = _sync_caller_ips_face()
    if not (isinstance(ua, str) and ua.startswith(_SYNC_UA_PREFIX)
            and isinstance(cip, str) and cip and ips and cip in ips):
        _admin_audit_row("registry_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, version)
        print("[gateway] registry-sync refused 403 caller_not_pool_gateway "
              "version=%s ua_ok=%s ip_ok=%s by fp=%s"
              % (version,
                 isinstance(ua, str) and ua.startswith(_SYNC_UA_PREFIX),
                 isinstance(cip, str) and bool(cip) and bool(ips)
                 and cip in ips, _sync_key_fp(request)), flush=True)
        return web.json_response(
            {"error": {"message": "caller not pool gateway (NASGateway UA +"
                                   " source IP conjunction required)",
                       "type": "forbidden",
                       "code": "caller_not_pool_gateway"}}, status=403)
    # 版本单调守卫（词典序·Unicode 码点序）
    if _SYNC_HIGHEST_VERSION is not None and version < _SYNC_HIGHEST_VERSION:
        _admin_audit_row("registry_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, version)
        print("[gateway] registry-sync refused 409 stale_version version=%s "
              "highest=%s by fp=%s" % (version, _SYNC_HIGHEST_VERSION,
                                       _sync_key_fp(request)), flush=True)
        return web.json_response(
            {"error": {"message": "stale registry_version %s: below highest "
                                   "accepted %s" % (version,
                                                    _SYNC_HIGHEST_VERSION),
                       "type": "conflict",
                       "code": "stale_version"}}, status=409)
    if version == _SYNC_HIGHEST_VERSION:
        # 幂等臂：只命中缓存读数回执·不作废不重读·不落审计行
        _guard, state, why = _registry_face.registry_load()
        reload_state, detail = _sync_reload_state(state, why)
        names = _sync_effective_names(state) if state is not None else []
        return web.json_response(
            {"ok": True, "registry_version": version, "applied": False,
             "reload": reload_state, "detail": detail,
             "instances": list(insts), "names": names, "effective_by_s": 0})
    # 同步臂：同步强制重读（零后台任务·零超时处置）——守卫换代重读而非
    # 作废（见 docstring：作废清 _CACHE 摧毁 last-good 保旧入口）
    _guard, state, why = _registry_face.registry_load()
    reload_state, detail = _sync_reload_state(state, why)
    names = _sync_effective_names(state) if state is not None else []
    old_v = _SYNC_HIGHEST_VERSION
    _admin_audit_row("registry_sync", _sync_key_fp(request), old_v, version)
    print("[gateway] registry-sync applied version=%s reload=%s by fp=%s "
          "(audit row appended)" % (version, reload_state,
                                    _sync_key_fp(request)), flush=True)
    _SYNC_HIGHEST_VERSION = version
    return web.json_response(
        {"ok": True, "registry_version": version, "applied": True,
         "reload": reload_state, "detail": detail,
         "instances": list(insts), "names": names, "effective_by_s": 0})


def _sync_reload_state(state, why):
    """重读态判定（票 §②-1）：state 非空且 why 空 → ok；state 非空且 why 含
    last-good → last_good_kept；state 为空 → unavailable。detail 载 why 截 240 字。"""
    if state is not None and not why:
        return "ok", ""
    if state is not None and "last-good" in (why or ""):
        return "last_good_kept", (why or "")[:240]
    return "unavailable", (why or "")[:240]


def _sync_effective_names(state):
    """生效面注册名并集排序（仅字符串清单·零条目内容回显）。"""
    try:
        out = set()
        for _inst_name, inst in (state.get("instances") or {}).items():
            out.update(str(k) for k in (inst.get("entries") or {}))
        return sorted(out)
    except Exception:
        return []


# ===========================================================================
# rev-REGISTRY-HASH-CONTENT-SYNC（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1）
# ＝GET /comfy/admin/registry-status（hash 状态查询）＋POST
# /comfy/admin/registry-content-sync（A 侧全局统一内容落位）两枚新接口。
# 另立新接口·不扩旧 registry-sync（_SYNC_CONTENT_KEYS 400 content_not_accepted
# 与 S1–S8 零改）；鉴权两层 AND 同旧接口（内核 key 闸 401 先于路由＋handler
# 内 NASGateway/ UA ∧ sync_caller_ips 精确 IPv4 合取·403
# caller_not_pool_gateway）；落位禁调 invalidate()（保 last-good 入口）；
# B 侧身份＝MCP 服务＋权重/工作流注册表与工作流模板统一数据唯一真源
# （语义校验权在数据真源加载期 _build，非 MCP/REST 出口）。
# ===========================================================================
_CONTENT_SYNC_LOCK = threading.Lock()   # 内容落位写面专属锁（独立零共锁）
_CONTENT_SYNC_LAST_CONTENT = None       # 上次受理内容 sha 指纹（幂等判据·
                                        # 进程内 best-effort·重启复位）
_CONTENT_SYNC_MAX_BODY = 16 * 1024 * 1024
_CONTENT_SYNC_MAX_FILE = 2 * 1024 * 1024
_CONTENT_SYNC_MAX_FILES = 512
_CONTENT_SYNC_WORKFLOW_FIELDS = ("workflow", "bindings", "defaults", "params",
                                 "output_node")
_CONTENT_SYNC_HEX64 = set("0123456789abcdefABCDEF")


def _content_sync_caller_ok(request):
    """UA∧IP 合取硬门（与 h_admin_registry_sync 同形制·禁 XFF 兜底）。"""
    ua = ""
    try:
        ua = request.headers.get("User-Agent") or ""
    except Exception:
        ua = ""
    try:
        cip = request.get("client_ip")
    except Exception:
        cip = None
    ips = _sync_caller_ips_face()
    return (isinstance(ua, str) and ua.startswith(_SYNC_UA_PREFIX)
            and isinstance(cip, str) and cip and ips and cip in ips)


def _content_sync_403(request, version=None):
    """403 caller_not_pool_gateway 臂（审计行沿旧接口先例落）。"""
    _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                     _SYNC_HIGHEST_VERSION, version)
    return web.json_response(
        {"error": {"message": "caller not pool gateway (NASGateway UA +"
                               " source IP conjunction required)",
                   "type": "forbidden",
                   "code": "caller_not_pool_gateway"}}, status=403)


def _content_sync_err(message, code, typ="shape_error", status=400):
    return web.json_response(
        {"error": {"message": message, "type": typ, "code": code}},
        status=status)


def _registry_status_load_state(state, why):
    """新接口四值装载态（裁定 §4.2）：state None → unavailable；why 含
    last-good → last_good_kept；why 非空或 last_rejections() 非空 →
    degraded；其余 → ok（零结构拒 ∧ 零逐条模板 skip ∧ effective_from ==
    "file" 的状态机等价面：why 空即非保旧）。"""
    if state is None:
        return "unavailable"
    if "last-good" in (why or ""):
        return "last_good_kept"
    # 先算权重面刷新逐条 skip 清单（守卫换代时重算），再判降级
    _face, fwhy = _registry_weight_face()
    if why or fwhy or _registry_face.last_rejections():
        return "degraded"
    return "ok"


def _registry_status_file_hash(path):
    """读字节同拍 fstat 取 (sha256|None, mtime_ns|None, size|None)。"""
    if not path:
        return None, None, None
    try:
        with open(path, "rb") as f:
            raw = f.read()
            st = os.fstat(f.fileno())
    except Exception:
        return None, None, None
    return hashlib.sha256(raw).hexdigest(), st.st_mtime_ns, st.st_size


def _registry_status_guard_generation(paths, guards):
    """guard 规范化 UTF-8 JSON 的 sha256 hex（换代即变·跨重启可复算）。"""
    blob = json.dumps(
        [{"name": g["name"], "models": g["models"],
          "models_mtime_ns": g["models_mtime_ns"], "models_size": g["models_size"],
          "local": g["local"], "local_mtime_ns": g["local_mtime_ns"],
          "local_size": g["local_size"], "vram_gb": g["vram_gb"]}
         for g in guards],
        sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _registry_status_semantic_hash(state):
    """生效 state 语义摘要（仅 {实例名: {entries, shared, vram_gb}}·
    排除 base 本机绝对路径）；state None → None。"""
    if state is None:
        return None
    try:
        payload = {name: {"entries": inst.get("entries") or {},
                          "shared": inst.get("shared") or {},
                          "vram_gb": inst.get("vram_gb")}
                   for name, inst in (state.get("instances") or {}).items()}
        return hashlib.sha256(json.dumps(
            payload, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False, default=str).encode("utf-8")).hexdigest()
    except Exception:
        return None


def _registry_status_content_hashes(paths):
    """现算三类内容 hash（零进程状态·跨重启恒等）：weight_registry_sha256
    ＝models.yaml 字节 hash；workflow_registry_sha256＝models.yaml
    models.<name> 工作流声明段规范化 JSON hash；workflow_library_manifest
    ＝workflows/*.json 按文件名排序 [{path,sha256}] 规范化 JSON hash。
    申报缺位/文件缺位对应项 None。"""
    out = {"weight_registry_sha256": None, "workflow_registry_sha256": None,
           "workflow_library_manifest_sha256": None}
    if not paths:
        return out
    models_path = paths[0].get("models")
    if models_path and os.path.isfile(models_path):
        try:
            raw = open(models_path, "rb").read()
            out["weight_registry_sha256"] = hashlib.sha256(raw).hexdigest()
            import yaml
            doc = yaml.safe_load(raw.decode("utf-8")) or {}
            decl = {}
            for name, cfg in ((doc or {}).get("models") or {}).items():
                if isinstance(cfg, dict):
                    decl[str(name)] = {k: cfg[k]
                                       for k in _CONTENT_SYNC_WORKFLOW_FIELDS
                                       if k in cfg}
            out["workflow_registry_sha256"] = hashlib.sha256(json.dumps(
                decl, sort_keys=True, separators=(",", ":"),
                ensure_ascii=False, default=str).encode("utf-8")).hexdigest()
        except Exception:
            pass
    if models_path:
        wroot = os.path.join(os.path.dirname(models_path), "workflows")
        try:
            files = sorted(n for n in os.listdir(wroot) if n.endswith(".json"))
        except Exception:
            files = []
        manifest = []
        for fn in files:
            try:
                h, _m, _s = _registry_status_file_hash(
                    os.path.join(wroot, fn))
            except Exception:
                h = None
            manifest.append({"path": fn, "sha256": h})
        out["workflow_library_manifest_sha256"] = hashlib.sha256(json.dumps(
            manifest, sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode("utf-8")).hexdigest()
    return out


async def h_admin_registry_status(request):
    """GET /comfy/admin/registry-status（只读零状态变更·不落审计行）：
    文件字节 sha256（单源/多源规范摘要）＋四值 load_state＋逐实例申报
    路径与 hash＋守卫代＋生效语义摘要＋拒因计数与逐条拒因＋内容 hash。
    鉴权两层 AND 同旧接口（UA∧IP 合取 403 caller_not_pool_gateway）。"""
    if not _content_sync_caller_ok(request):
        return _content_sync_403(request)
    paths, code, detail = _registry_face.declared_paths_ex()
    _guard, state, why = _registry_face.registry_load()
    if not paths:
        return web.json_response({
            "ok": True, "hash_algorithm": "sha256-raw-bytes",
            "registry_version": _SYNC_HIGHEST_VERSION,
            "load_state": "unavailable", "last_good": False,
            "detail": "registry_path_unset",
            "guard_generation": hashlib.sha256(b"[]").hexdigest(),
            "guard": [], "declared_paths": [],
            "single_source_file": True, "current_registry_sha256": None,
            "effective_semantic_sha256": None, "effective_from": "none",
            "entry_count": 0, "per_instance_entry_count": {},
            "entry_names": [], "rejection_count": 0, "entry_rejections": [],
            "content_hashes": {"weight_registry_sha256": None,
                               "workflow_registry_sha256": None,
                               "workflow_library_manifest_sha256": None},
            "computed_at": int(time.time()), "effective_by_s": 0})
    declared, guards = [], []
    for e in paths:
        mh, mm, ms = _registry_status_file_hash(e.get("models"))
        lh, lm, ls = _registry_status_file_hash(e.get("local"))
        declared.append({"name": e["name"], "models": e.get("models"),
                         "models_sha256": mh, "local": e.get("local"),
                         "local_sha256": lh, "vram_gb": e.get("vram_gb")})
        guards.append({"name": e["name"], "models": e.get("models"),
                       "models_mtime_ns": mm, "models_size": ms,
                       "local": e.get("local"), "local_mtime_ns": lm,
                       "local_size": ls, "vram_gb": e.get("vram_gb")})
    key_set = {(d["models"], d["local"]) for d in declared}
    single = len(key_set) <= 1
    if single:
        current = declared[0]["models_sha256"] if declared else None
    else:
        ordered = sorted(declared, key=lambda d: d["name"])
        current = hashlib.sha256(json.dumps(
            [{"name": d["name"], "models_sha256": d["models_sha256"],
              "local_sha256": d["local_sha256"]} for d in ordered],
            sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode("utf-8")).hexdigest()
    load_state = _registry_status_load_state(state, why)
    last_good = "last-good" in (why or "")
    if state is None:
        effective_from = "none"
    elif last_good:
        effective_from = "last_good"
    else:
        effective_from = "file"
    rejections = _registry_face.last_rejections()
    per_inst = {}
    for name, inst in ((state or {}).get("instances") or {}).items():
        per_inst[name] = len(inst.get("entries") or {})
    return web.json_response({
        "ok": True, "hash_algorithm": "sha256-raw-bytes",
        "registry_version": _SYNC_HIGHEST_VERSION,
        "load_state": load_state, "last_good": last_good,
        "detail": (why or "")[:240] if load_state != "ok" else "",
        "guard_generation": _registry_status_guard_generation(paths, guards),
        "guard": guards, "declared_paths": declared,
        "single_source_file": single, "current_registry_sha256": current,
        "effective_semantic_sha256": _registry_status_semantic_hash(state),
        "effective_from": effective_from,
        "entry_count": len(_sync_effective_names(state)) if state else 0,
        "per_instance_entry_count": per_inst,
        "entry_names": _sync_effective_names(state) if state else [],
        "rejection_count": len(rejections),
        "entry_rejections": rejections,
        "content_hashes": _registry_status_content_hashes(paths),
        "computed_at": int(time.time()), "effective_by_s": 0})


def _content_sync_is_hex64(v):
    return isinstance(v, str) and len(v) == 64 \
        and all(c in _CONTENT_SYNC_HEX64 for c in v)


def _content_sync_fingerprint(body):
    """受理载荷指纹：按内容键排序的 {键: sha256} 规范化 JSON 的 sha256
    （weight/workflow 用请求内 sha256；workflow_library 用
    manifest_sha256）——幂等同版同内容判据单源。"""
    parts = {}
    for k in ("weight_registry", "workflow_registry"):
        if k in body:
            parts[k] = body[k].get("sha256", "")
    if "workflow_library" in body:
        parts["workflow_library"] = body["workflow_library"].get(
            "manifest_sha256", "")
    return hashlib.sha256(json.dumps(
        parts, sort_keys=True, separators=(",", ":"),
        ensure_ascii=False).encode("utf-8")).hexdigest()


def _content_sync_sha256_of(content):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _content_sync_atomic_write(path, data_bytes):
    """同目录 <target>.<pid>.<ts>.tmp → "wb" 写字节 → flush+fsync →
    os.replace；异常时临时文件清理。"""
    tmp = "%s.%d.%d.tmp" % (path, os.getpid(), int(time.time() * 1000))
    try:
        with open(tmp, "wb") as f:
            f.write(data_bytes)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            os.remove(tmp)
        except Exception:
            pass
        raise


def _content_sync_safe_target(workflows_root, rel):
    """workflow_library path 白名单：相对路径正则、禁 ..／盘符／UNC／反斜杠
    ／.bak 段；realpath 落在 workflows_root 内且非根本身、目标非符号链接。
    不合 → None。"""
    import re
    if not isinstance(rel, str) or not rel:
        return None
    if "\\" in rel or rel.startswith("/") or rel.startswith("\\"):
        return None
    if re.match(r"^[A-Za-z]:", rel):
        return None
    if not re.match(r"^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*\.json$", rel):
        return None
    if any(seg in ("", ".", "..") for seg in rel.split("/")):
        return None
    # 禁 *.bak* 段（票 S-4：禁 .bak——段名含 .bak 子串或 stem == "bak"，
    # 如 bak.json / x.bak.json / x.json.bak 均拒）
    def _is_bak_seg(seg):
        low = seg.lower()
        stem = low.rsplit(".", 1)[0] if "." in low else low
        return ".bak" in low or stem == "bak"
    if any(_is_bak_seg(seg) for seg in rel.split("/")):
        return None
    target = os.path.normpath(os.path.join(workflows_root, *rel.split("/")))
    root_real = os.path.realpath(workflows_root)
    tgt_real = os.path.realpath(target)
    if tgt_real != root_real and not tgt_real.startswith(root_real + os.sep):
        return None
    if os.path.islink(target) or os.path.lexists(target) \
            and os.path.islink(target):
        return None
    return target


def _content_sync_parse_yaml_text(content, field):
    import yaml
    try:
        doc = yaml.safe_load(content)
    except Exception as exc:
        raise ValueError("%s YAML parse failed: %s" % (field, str(exc)[:160]))
    if doc is None:
        doc = {}
    if not isinstance(doc, dict):
        raise ValueError("%s top-level must be a mapping" % field)
    return doc


def _content_sync_build_models_text(base_text, weight_text, workflow_text):
    """合成最终 models.yaml 文本：基表（weight_registry 在场用它·否则读当前
    磁盘原文）＋ workflow_registry 按模型名对 models.<name> 工作流声明字段
    浅覆盖；同字段冲突（同模型同字段两载荷值不同）→ ValueError
    content_field_conflict。序列化为 UTF-8 YAML 文本（唯一允许重排场合）。"""
    import yaml
    base_doc = _content_sync_parse_yaml_text(
        weight_text if weight_text is not None else base_text, "weight_registry")
    if weight_text is None and base_text is None:
        base_doc = {}
    if workflow_text is not None:
        wf_doc = _content_sync_parse_yaml_text(workflow_text, "workflow_registry")
        wf_models = wf_doc.get("models")
        if wf_models is not None and not isinstance(wf_models, dict):
            raise ValueError("workflow_registry `models` must be a mapping")
        if isinstance(wf_models, dict) and wf_models:
            base_models = base_doc.get("models")
            if base_models is None:
                base_models = {}
            if not isinstance(base_models, dict):
                raise ValueError("weight_registry `models` must be a mapping")
            for mname, mcfg in wf_models.items():
                if not isinstance(mcfg, dict):
                    raise ValueError(
                        "workflow_registry model `%s` must be a mapping"
                        % mname)
                tgt = base_models.get(mname)
                if tgt is None:
                    base_models[mname] = dict(mcfg)
                    continue
                if not isinstance(tgt, dict):
                    raise ValueError(
                        "weight_registry model `%s` must be a mapping"
                        % mname)
                for k in _CONTENT_SYNC_WORKFLOW_FIELDS:
                    if k in mcfg and k in tgt and mcfg[k] != tgt[k] \
                            and weight_text is not None:
                        raise ValueError(
                            "content_field_conflict: model `%s` field `%s`"
                            % (mname, k))
                    if k in mcfg:
                        tgt[k] = mcfg[k]
            base_doc["models"] = base_models
    return yaml.safe_dump(base_doc, sort_keys=False, allow_unicode=True)


def _content_sync_shape_precheck(models_text, library_files):
    """落盘前最小结构闸全量预检：合成后 models.yaml 逐条过
    _entry_shape_bad；workflow_library 每文件 json.loads 顶层 dict 校验。
    失败 → ValueError（具名条目/拒因）。"""
    import yaml
    try:
        doc = yaml.safe_load(models_text) or {}
    except Exception as exc:
        raise ValueError("synthesized models.yaml parse failed: %s"
                         % str(exc)[:160])
    if not isinstance(doc, dict):
        raise ValueError("synthesized models.yaml top-level must be a mapping")
    for name, cfg in (doc.get("models") or {}).items():
        bad = _registry_face._entry_shape_bad(str(name), cfg)
        if bad:
            raise ValueError(bad)
    for fn in library_files:
        try:
            parsed = json.loads(fn["content"])
        except Exception as exc:
            raise ValueError("workflow_library `%s` JSON parse failed: %s"
                             % (fn["path"], str(exc)[:160]))
        if not isinstance(parsed, dict):
            raise ValueError("workflow_library `%s` top-level must be a JSON "
                             "mapping" % fn["path"])


async def h_admin_registry_content_sync(request):
    """POST /comfy/admin/registry-content-sync（A 侧全局统一内容落位腿）：
    三类内容（weight_registry → models.yaml；workflow_registry → 合成进同一
    models.yaml；workflow_library → workflows/*.json）经哈希校验、最小
    结构闸预检、本机独有保护后原子落位、写后强制重读、失败全量回滚。
    校验序写死：内核 key 闸 401 → UA∧IP 403 → 体形制/体积 400/413 →
    instances 名册 400 → 版本单调 409 → 载荷 sha256 400 hash_mismatch →
    合成冲突 400 content_field_conflict → 结构闸预检 400
    registry_shape_rejected → 备份 → 原子写 → 写后重读。禁调
    invalidate()（保 last-good 臂）；成功审计行先落后回包。"""
    global _SYNC_HIGHEST_VERSION, _CONTENT_SYNC_LAST_CONTENT
    # 体积硬闸：Content-Length 与实读字节双检（>16 MiB → 413·零落盘）
    try:
        clen = request.content_length
    except Exception:
        clen = None
    if isinstance(clen, int) and clen > _CONTENT_SYNC_MAX_BODY:
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, None)
        return _content_sync_err("request body exceeds 16 MiB",
                                 "payload_too_large", "shape_error", 413)
    try:
        raw_body = await request.read()
    except Exception:
        # 读流超限（载体 limit 拒收）＝超限拒放臂：零落盘·具名 413
        # （非 400 形制错——体未读全无法判形制，超限是唯一可归因面）
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, None)
        return _content_sync_err("request body exceeds size limit",
                                 "payload_too_large", "shape_error", 413)
    if len(raw_body) > _CONTENT_SYNC_MAX_BODY:
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, None)
        return _content_sync_err("request body exceeds 16 MiB",
                                 "payload_too_large", "shape_error", 413)
    # UA∧IP 合取硬门（先于体形制·沿旧接口时序）
    if not _content_sync_caller_ok(request):
        return _content_sync_403(request)
    try:
        body = json.loads(raw_body.decode("utf-8"))
    except Exception:
        return _content_sync_err("body must be a JSON mapping",
                                 "bad_content_sync_body")
    if not isinstance(body, dict):
        return _content_sync_err("body must be a JSON mapping",
                                 "bad_content_sync_body")
    allowed = {"registry_version", "instances", "weight_registry",
               "workflow_registry", "workflow_library"}
    if not set(body) <= allowed or "registry_version" not in body \
            or "instances" not in body:
        return _content_sync_err(
            "body closed set = registry_version + instances + at least one "
            "of weight_registry/workflow_registry/workflow_library",
            "bad_content_sync_body")
    version = body.get("registry_version")
    insts = body.get("instances")
    if not (isinstance(version, str) and version and len(version) <= 256) \
            or not (isinstance(insts, list) and insts
                    and all(isinstance(x, str) and x for x in insts)):
        return _content_sync_err(
            "registry_version: non-empty string (<=256); instances: non-empty "
            "string array", "bad_content_sync_body")
    content_keys = [k for k in ("weight_registry", "workflow_registry",
                                "workflow_library") if k in body]
    if not content_keys:
        return _content_sync_err("at least one content key required",
                                 "bad_content_sync_body")
    # 内容形制（sha256/manifest_sha256 64 hex·content UTF-8 文本·单文件
    # <=2 MiB·files <=512 枚·只校验在场键·缺位＝不动对应落点）
    for k in ("weight_registry", "workflow_registry"):
        if k not in body:
            continue
        v = body[k]
        if not isinstance(v, dict) or set(v) != {"sha256", "content"} \
                or not _content_sync_is_hex64(v.get("sha256")) \
                or not isinstance(v.get("content"), str):
            return _content_sync_err(
                "%s must be {sha256: <64 hex>, content: <UTF-8 text>}" % k,
                "bad_content_sync_body")
        if len(v["content"].encode("utf-8")) > _CONTENT_SYNC_MAX_FILE:
            return _content_sync_err("%s content exceeds 2 MiB" % k,
                                     "payload_too_large", "shape_error", 413)
    if "workflow_library" in body:
        lib = body["workflow_library"]
        if not isinstance(lib, dict) or set(lib) != {"manifest_sha256", "files"} \
                or not _content_sync_is_hex64(lib.get("manifest_sha256")) \
                or not isinstance(lib.get("files"), list) or not lib["files"]:
            return _content_sync_err(
                "workflow_library must be {manifest_sha256: <64 hex>, "
                "files: [{path, sha256, content}]}", "bad_content_sync_body")
        if len(lib["files"]) > _CONTENT_SYNC_MAX_FILES:
            return _content_sync_err("workflow_library files exceeds 512",
                                     "payload_too_large", "shape_error", 413)
        for fn in lib["files"]:
            if not isinstance(fn, dict) \
                    or set(fn) != {"path", "sha256", "content"} \
                    or not _content_sync_is_hex64(fn.get("sha256")) \
                    or not isinstance(fn.get("content"), str):
                return _content_sync_err(
                    "workflow_library files[] must be {path, sha256, content}",
                    "bad_content_sync_body")
            if len(fn["content"].encode("utf-8")) > _CONTENT_SYNC_MAX_FILE:
                return _content_sync_err(
                    "workflow_library file exceeds 2 MiB",
                    "payload_too_large", "shape_error", 413)
    # instances 名册（申报段缺位 → 400 registry_path_unset）
    paths, _pwhy = _registry_face.declared_paths()
    if not paths:
        return _content_sync_err("registry_paths declaration absent",
                                 "registry_path_unset")
    roster = {e["name"] for e in paths}
    unknown = [x for x in insts if x not in roster]
    if unknown:
        return _content_sync_err("unknown instance(s): %s"
                                 % ", ".join(unknown), "unknown_instance")
    # 版本单调双键
    if _SYNC_HIGHEST_VERSION is not None and version < _SYNC_HIGHEST_VERSION:
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, version)
        return _content_sync_err(
            "stale registry_version %s: below highest accepted %s"
            % (version, _SYNC_HIGHEST_VERSION), "stale_version",
            "conflict", 409)
    # 载荷 sha256 比对
    for k in ("weight_registry", "workflow_registry"):
        if k in body and _content_sync_sha256_of(body[k]["content"]) \
                != body[k]["sha256"].lower():
            return _content_sync_err("%s sha256 mismatch" % k, "hash_mismatch")
    if "workflow_library" in body:
        lib = body["workflow_library"]
        for fn in lib["files"]:
            if _content_sync_sha256_of(fn["content"]) != fn["sha256"].lower():
                return _content_sync_err(
                    "workflow_library `%s` sha256 mismatch" % fn["path"],
                    "hash_mismatch")
        ordered = sorted(lib["files"], key=lambda f: f["path"])
        manifest = hashlib.sha256(json.dumps(
            [{"path": f["path"], "sha256": f["sha256"]} for f in ordered],
            sort_keys=True, separators=(",", ":"),
            ensure_ascii=False).encode("utf-8")).hexdigest()
        if manifest != lib["manifest_sha256"].lower():
            return _content_sync_err("workflow_library manifest_sha256 "
                                     "mismatch", "hash_mismatch")
    # 幂等臂：等于最高版且内容 sha256 全同 → 200 applied:false（不落盘·
    # 不落审计）；等于最高版而内容不同 → 409 content_mismatch_for_version。
    # 判据单源＝上次受理请求载荷指纹（落盘经 safe_dump 重排，磁盘字节
    # sha 与请求内 sha 本就不同·不能用磁盘 hash 判同）。
    if version == _SYNC_HIGHEST_VERSION:
        _guard, state, _why = _registry_face.registry_load()
        current = _registry_status_content_hashes(paths)
        same = _CONTENT_SYNC_LAST_CONTENT == _content_sync_fingerprint(body)
        if same:
            return web.json_response({
                "ok": True, "registry_version": version, "applied": False,
                "reload": "ok", "detail": "", "instances": list(insts),
                "names": _sync_effective_names(state) if state else [],
                "current_registry_sha256":
                    current.get("weight_registry_sha256"),
                "guard_generation":
                    _registry_status_guard_generation(
                        paths, _registry_status_guard(paths)),
                "local_preserved": [], "local_kept": [],
                "files_written": [], "backup_dir": None,
                "effective_by_s": 0})
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         _SYNC_HIGHEST_VERSION, version)
        return _content_sync_err(
            "registry_version %s already applied with different content"
            % version, "content_mismatch_for_version", "conflict", 409)
    # 合成与冲突检测
    models_path = paths[0]["models"]
    base_text = None
    if "weight_registry" not in body and os.path.isfile(models_path):
        try:
            base_text = open(models_path, encoding="utf-8").read()
        except Exception as exc:
            return _content_sync_err(
                "current models.yaml unreadable: %s" % str(exc)[:120],
                "registry_shape_rejected")
    try:
        models_text = _content_sync_build_models_text(
            base_text,
            body["weight_registry"]["content"]
            if "weight_registry" in body else None,
            body["workflow_registry"]["content"]
            if "workflow_registry" in body else None)
    except ValueError as exc:
        if "content_field_conflict" in str(exc):
            return _content_sync_err(str(exc), "content_field_conflict")
        return _content_sync_err(str(exc), "registry_shape_rejected")
    # workflow_library 路径白名单（零落盘预检）
    workflows_root = os.path.join(os.path.dirname(models_path), "workflows")
    lib_targets = []
    if "workflow_library" in body:
        for fn in body["workflow_library"]["files"]:
            tgt = _content_sync_safe_target(workflows_root, fn["path"])
            if tgt is None:
                return _content_sync_err(
                    "unsafe workflow_library path: %r" % fn["path"],
                    "unsafe_target_path")
            lib_targets.append((fn, tgt))
    # 落盘前最小结构闸全量预检
    try:
        _content_sync_shape_precheck(
            models_text,
            [fn for fn, _t in lib_targets])
    except ValueError as exc:
        return _content_sync_err(str(exc), "registry_shape_rejected")
    # 本机独有条目保护：写前磁盘 models 键集 − 合成后键集 → 并入
    # models.local.yaml（同名保留 local 现值不覆·新名追加）
    local_preserved, local_kept = [], []
    local_path = paths[0].get("local")
    if not local_path:
        local_path = os.path.join(os.path.dirname(models_path),
                                  "models.local.yaml")
    import yaml
    try:
        old_doc = yaml.safe_load(open(models_path, encoding="utf-8")) or {} \
            if os.path.isfile(models_path) else {}
    except Exception:
        old_doc = {}
    new_doc = yaml.safe_load(models_text) or {}
    old_models = old_doc.get("models") or {}
    new_models = new_doc.get("models") or {}
    local_doc = {}
    if os.path.isfile(local_path):
        try:
            local_doc = yaml.safe_load(open(local_path, encoding="utf-8")) or {}
        except Exception as exc:
            return _content_sync_err(
                "models.local.yaml unreadable: %s" % str(exc)[:120],
                "registry_shape_rejected")
    local_models = local_doc.get("models") if isinstance(local_doc, dict) \
        else None
    if not isinstance(local_models, dict):
        local_models = {}
    local_text = None
    for mname in sorted(set(old_models) - set(new_models)):
        if mname in local_models:
            local_kept.append(mname)
        else:
            local_models[mname] = old_models[mname]
            local_preserved.append(mname)
    if local_preserved:
        local_doc["models"] = local_models
        local_text = yaml.safe_dump(local_doc, sort_keys=False,
                                    allow_unicode=True)
    # 备份 → 原子写 → 写后强制重读（禁调 invalidate()）
    with _CONTENT_SYNC_LOCK:
        backup_root = os.path.join(env.work_dir(), "registry-content-backups")
        version_safe = "".join(c if c.isalnum() or c in "-_." else "-"
                               for c in version)[:80] or "v"
        backup_dir = os.path.join(
            backup_root, "%d-%s" % (int(time.time()), version_safe))
        try:
            os.makedirs(backup_dir, exist_ok=True)
            index = []
            for label, tgt in [("models.yaml", models_path),
                               ("models.local.yaml", local_path)] + \
                              [("workflows/" + fn["path"], tgt)
                               for fn, tgt in lib_targets]:
                if os.path.isfile(tgt):
                    raw = open(tgt, "rb").read()
                    with open(os.path.join(backup_dir,
                                           label.replace("/", "__")),
                              "wb") as bf:
                        bf.write(raw)
                    index.append({"path": label,
                                  "sha256": hashlib.sha256(raw).hexdigest(),
                                  "size": len(raw)})
                else:
                    index.append({"path": label, "sha256": None,
                                  "size": None})
            with open(os.path.join(backup_dir, "index.json"), "w",
                      encoding="utf-8") as f:
                json.dump(index, f, ensure_ascii=False, indent=1)
        except Exception as exc:
            print("[gateway] registry-content-sync backup failed: %s" % exc,
                  flush=True)
            _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                             _SYNC_HIGHEST_VERSION, version)
            return _content_sync_err("backup failed: %s" % str(exc)[:120],
                                     "content_apply_failed", "gateway_error",
                                     500)
        # 写序：models.local.yaml（仅保护并入时）→ models.yaml →
        # workflows/<path> 按字典序
        write_plan = []
        if local_text is not None:
            write_plan.append((local_path, local_text.encode("utf-8")))
        write_plan.append((models_path, models_text.encode("utf-8")))
        for fn, tgt in sorted(lib_targets, key=lambda t: t[0]["path"]):
            write_plan.append((tgt, fn["content"].encode("utf-8")))
        written = []
        try:
            for tgt, data in write_plan:
                _content_sync_atomic_write(tgt, data)
                written.append(tgt)
        except Exception as exc:
            _content_sync_rollback(backup_dir, index)
            print("[gateway] registry-content-sync write failed: %s" % exc,
                  flush=True)
            _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                             _SYNC_HIGHEST_VERSION, version)
            return web.json_response(
                {"error": {"message": "content apply failed: %s"
                           % str(exc)[:160],
                           "type": "gateway_error",
                           "code": "content_apply_failed",
                           "rolled_back": True}}, status=500)
        # 写后强制重读（守卫换代即重装载·禁 invalidate() 保 last-good 臂）
        _guard, state, why = _registry_face.registry_load()
        if state is None or why:
            _content_sync_rollback(backup_dir, index)
            print("[gateway] registry-content-sync reload rejected: %s"
                  % (why or ""), flush=True)
            _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                             _SYNC_HIGHEST_VERSION, version)
            return web.json_response(
                {"error": {"message": "registry reload rejected after apply: "
                                      "%s" % (why or "")[:200],
                           "type": "gateway_error",
                           "code": "registry_reload_rejected",
                           "detail": (why or "")[:240],
                           "rolled_back": True}}, status=422)
        # 成功：审计行先落 → 更新最高版 → 回包
        old_v = _SYNC_HIGHEST_VERSION
        _CONTENT_SYNC_LAST_CONTENT = _content_sync_fingerprint(body)
        _admin_audit_row("registry_content_sync", _sync_key_fp(request),
                         old_v, version)
        print("[gateway] registry-content-sync applied version=%s files=%d "
              "by fp=%s (audit row appended)"
              % (version, len(written), _sync_key_fp(request)), flush=True)
        _SYNC_HIGHEST_VERSION = version
        files_written = []
        if local_text is not None:
            files_written.append("models.local.yaml")
        files_written.append("models.yaml")
        files_written.extend("workflows/" + fn["path"]
                             for fn, _t in sorted(lib_targets,
                                                  key=lambda t: t[0]["path"]))
        mh, _mm, _ms = _registry_status_file_hash(models_path)
        return web.json_response({
            "ok": True, "registry_version": version, "applied": True,
            "reload": "ok", "detail": "", "instances": list(insts),
            "names": _sync_effective_names(state),
            "current_registry_sha256": mh,
            "guard_generation":
                _registry_status_guard_generation(
                    paths, _registry_status_guard(paths)),
            "local_preserved": local_preserved, "local_kept": local_kept,
            "files_written": files_written,
            "backup_dir": "registry-content-backups/%s"
            % os.path.basename(backup_dir),
            "effective_by_s": 0})


def _registry_status_guard(paths):
    """逐实例 guard 展开（与 h_admin_registry_status 同形制供回包复用）。"""
    guards = []
    for e in paths:
        _h, mm, ms = _registry_status_file_hash(e.get("models"))
        _h2, lm, ls = _registry_status_file_hash(e.get("local"))
        guards.append({"name": e["name"], "models": e.get("models"),
                       "models_mtime_ns": mm, "models_size": ms,
                       "local": e.get("local"), "local_mtime_ns": lm,
                       "local_size": ls, "vram_gb": e.get("vram_gb")})
    return guards


def _content_sync_rollback(backup_dir, index):
    """按备份逆序同形原子写全量回滚（缺席备份项＝写前不存在·删目标）。
    目标路径由 index 标签派生（models.yaml/models.local.yaml 居注册表
    父目录，workflows/<path> 居 workflows/ 内）；备份 index 不存绝对
    路径（便携）→ 回滚时以 declared_paths() 派生根目录（申报段在写
    面期间不变）。"""
    if not index:
        return
    base = _content_sync_rollback_base()
    if base is None:
        return
    for entry in reversed(index):
        label = entry["path"]
        if label.startswith("workflows/"):
            tgt = os.path.join(
                base, "workflows",
                *label[len("workflows/"):].split("/"))
        else:
            tgt = os.path.join(base, label)
        if entry.get("sha256") is None:
            try:
                if os.path.isfile(tgt):
                    os.remove(tgt)
            except Exception:
                pass
            continue
        try:
            raw = open(os.path.join(backup_dir, label.replace("/", "__")),
                       "rb").read()
            _content_sync_atomic_write(tgt, raw)
        except Exception as exc:
            print("[gateway] registry-content-sync rollback item failed "
                  "%s: %s" % (label, exc), flush=True)


def _content_sync_rollback_base():
    paths, _why = _registry_face.declared_paths()
    if not paths:
        return None
    return os.path.dirname(paths[0].get("models") or "")


async def h_admin_page(request):
    """管控页骨架＝GET /comfy/admin（两面分治白纸＝monitor 页零改动零写请求
    ＝AC-13；本面独立导航互不混卡＝条目36）。GET 只读零闸外语义＝落同矩阵
    闸内（闸先于路由＝零第二凭证）；页内数据读取走既有 GET 面＋POST 带 key
    （页体 fetch 沿 monitor 现制凭据载体）。当前读数＝申报面值随页装载注入
    （BOOT＝一次守卫读＝页零新数据面）；直投基线模（False）开启态页面常驻警示条
    （条目35 二次确认＋常驻警示白纸）；闭集其余六对象不预建卡（YAGNI＝
    条目39 分级排程在册）。样式基线＝/monitor.css 只读引用（monitor 文件零触）。"""
    try:
        with open(os.path.join(_ADMIN_DIR, "admin.html"), encoding="utf-8") as f:
            html = f.read()
        with open(os.path.join(_ADMIN_DIR, "admin.js"), encoding="utf-8") as f:
            js = f.read()
    except Exception as exc:
        print("[gateway] admin page asset missing: %s" % exc, flush=True)
        return web.json_response(
            {"error": {"message": "admin page asset missing",
                       "type": "gateway_error",
                       "code": "admin_asset_missing"}}, status=500)
    boot = json.dumps({"split_switch": bool(_split_switch_face())})
    html = html.replace("/*__BOOT__*/null", boot)
    html = html.replace("__ADMIN_JS__", js)
    return web.Response(text=html, content_type="text/html")


def _build_app():
    """B-UNIGW-8188-HANDLER-20261215 S-2＝main() 路由册段原样抽取（语义零重写）.

    main() 独立启动形制与内核装载 runtime 形制共用同一 app 构面＝middlewares／
    on_startup／路由闭集逐字随迁（4-C g 注册序＝auth outermost→profile refresh→
    door routing innermost＝闸先于路由沿 blade 1）。
    """
    # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝插件侧 key 闸退役＝middlewares
    # 序余两枚（profile_refresh/door_routing）注册序零动（4-C g 序白纸在册＝
    # routing innermost）；/comfy/* 鉴权归内核闸统一承载。
    app = web.Application(
        middlewares=[profile_refresh_middleware,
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
    # ＝刀二清算（TK-UNIGW-TERMDOM-1 顺位二本刀落刀＝逐枚现读消费面证零后退场：
    # /facade_status /gateway/status /health /watchlist /capabilities
    # /v1/capabilities /v1/ports 七枚退场＝内核先答面遮位直证 QA 判词 628725ea
    # G-2 零波及＝退场后现值不变钉；/watchlist 交接腿＝看护 S-6 申报消费腿
    # （merge_declared_guard_entries）替代在册＝fetch_watchlist 现网零喂
    # （config guard_services watch_url 俱缺位现读在册）＝退场零消费者）。
    app.router.add_post("/comfy/prompt", h_prompt)
    # rev-REGCONSUME（TK-UNIGW-REGCONSUME-20261217-1 刀一·P-1 甲案）＝
    # POST /comfy/generate 语义提交渲染路注册（/comfy 门前缀内＝route_prefixes
    # 零扩；h_prompt 零触＝两条提交路各自 handler 共用受理链）。
    app.router.add_post("/comfy/generate", _registry_h_generate)
    # rev-UPLOADROUTE（TK-UNIGW-UPLOADR-20261216-1）＝POST /comfy/upload/image
    # 补注册（消费链刚需腿＝A 段宿主同源）；裸 /upload/image 维持不注册。
    app.router.add_post("/comfy/upload/image", h_upload)
    app.router.add_get("/comfy/history", h_history)
    app.router.add_get("/comfy/history/{pid}", h_history)
    app.router.add_get("/comfy/queue", h_queue)
    app.router.add_get("/comfy/view", h_view)
    app.router.add_get("/comfy/object_info", h_object_info)
    app.router.add_get("/comfy/system_stats", h_system_stats)
    app.router.add_post("/comfy/free", h_free)
    app.router.add_post("/comfy/interrupt", h_interrupt)
    # blade 4-B controlled face retired with TERMDOM 刀一 (ruling 1)
    # /comfy/status＝/facade/status 更名后继主面；/facade/status＝过渡别名腿
    app.router.add_get("/comfy/status", h_gateway_status)
    app.router.add_get("/facade/status", h_gateway_status)
    # /facade/start + /facade/restart retired (TK-F-20261125-4, J-19 甲 =
    # 404 route absent); stop/switch retired with TERMDOM 刀一 (ruling 1 =
    # control face exits, renamed routes do not exist = 404 route_not_registered).
    # TK-METERPUSH-20261212-1: metering exit is registered only behind the
    # GATEWAY_METER_EXIT gate (default = route absent = 404); TK-KEYWL-
    # 20261213-1 终裁⑥＝本径在 key 闸内（全矩阵承之＝A 侧拉取腿带域内 key）;
    # TERMDOM 刀一＝面值随滚 /comfy/metering（env 闸语义零变＝开闸即按规范在册）.
    _register_meter_exit_route(app.router)
    app.router.add_get("/comfy/ports", h_ports)
    app.router.add_get("/comfy/ws", h_ws)
    # rev-SWITCHCTRL（TK-UNIGW-SWITCHCTRL-20261217-1）＝控制面两枚＝均落既有
    # /comfy 门前缀＝申报面 route_prefixes 零扩（AC-14 控制链同源＝门/页/写面
    # 同一真源）；写面鉴权 rev-KEYGATE 后归内核闸统一承载（插件侧零闸）；
    # 剥前缀后门辨腿零命中（/admin ∉ _DOOR_NATIVE＝门转发零扰）。
    app.router.add_post("/comfy/admin/split-switch", h_admin_switch)
    # rev-REGISTRY-SYNC（TK-FEAT-REGISTRY-SYNC-20261225-1）＝POST
    # /comfy/admin/registry-sync 注册表同步受理面（紧邻 split-switch 同域同形·
    # /comfy 门前缀零扩·内核顶闸 401 先于路由·handler 内 UA∧IP 合取硬门）
    app.router.add_post("/comfy/admin/registry-sync", h_admin_registry_sync)
    # rev-REGISTRY-HASH-CONTENT-SYNC（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-
    # 20261229-1）＝GET hash 状态查询＋POST 全局统一内容同步另立两枚
    # （紧邻 registry-sync 同域同形·/comfy 门前缀零扩·内核顶闸 401 先于
    # 路由·handler 内 UA∧IP 合取硬门·旧 registry-sync 闭集零改）
    app.router.add_get("/comfy/admin/registry-status", h_admin_registry_status)
    app.router.add_post("/comfy/admin/registry-content-sync",
                        h_admin_registry_content_sync)
    app.router.add_get("/comfy/admin", h_admin_page)
    # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝插件侧 key 闸退役登记：
    # 用户裁定「插件为什么关心 key？key 鉴权本来就是网关本体的职责」「后端
    # 的归后端，网关的归网关」＝auth_key_middleware 整挂退役（函数定义与
    # middlewares 挂点零在位）；/comfy/* 全矩阵鉴权归内核 key 闸统一承载；
    # 插件进程内 handle_request 零闸语义（无 key 直通 handler 或路由错误）；
    # _KEY_ATTR 挂值缺位＝None＝三处消费点行键缺位不猜沿制（计量/审计行
    # 形制零改）。缓拆另刀期保留代码面＝_key_denial/_key_reject_row/
    # _KEY_ATTR（独立形制残壳登记级＝裁决件 §六-1）。
    return app


# ===========================================================================
# B-UNIGW-8188-HANDLER-20261215 S-2＝runtime 形制出口（插件腿折进内核进程内）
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
    print("[gateway] runtime in-process: no TCPSite, zero listener "
          "(virtual door face = kernel gate registry table; bind face %s "
          "-> D=%s T=%s V=%s)" % (host, D_URL, T_URL, V_URL), flush=True)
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
        print("[gateway] runtime cleanup failed: %s" % type(exc).__name__,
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
    # rev-REGISTRY-SYNC（TK-FEAT-REGISTRY-SYNC-20261225-1 订正 v2 必补①）＝
    # client_ip 注入通道：内核 req 字典键 client_ip（collector_proxy 单点
    # ::ffff: 归一·handler 可信）挂入 mocked request 供 handler 取
    # request.get("client_ip")（make_mocked_request 无 remote 关键字·实证
    # TypeError·禁 remote 关键字形制）；req 缺键挂 None＝handler 缺位
    # fail-closed。
    mr["client_ip"] = req.get("client_ip")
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
        # 统一归因打印（emit 单点：flush=True＋节流＋来源事实）；应答字节
        # 零触——仅压制刷屏，不藏错误事实。source 统一口径（归因规范 §2）：
        # method+path+query ＋ ip（内核 _gate_dispatch 透传的 client_ip，
        # 与记账行 ip / auth reject 日志同源同律）＋ fp（key 指纹，永不落
        # 明文）＋ xff（转发头在场时首段）；缺位写 '-'，禁猜。使 404/405
        # 首行即见真章：过去无 path/ip 的 print 导致无法定位是谁打的、
        # 打的什么接口。
        _hdrs = req.get("headers") or {}
        _src = "%s %s ip=%s" % (req.get("method") or "-",
                                req.get("path") or "-",
                                req.get("client_ip") or "-")
        _fp = _hdrs.get("x-api-key") or _hdrs.get("X-Api-Key") or ""
        if _fp:
            _src += " fp=%s" % hashlib.sha256(
                _fp.encode("utf-8", "surrogateescape")).hexdigest()[:8]
        _ip = _hdrs.get("x-forwarded-for") or _hdrs.get("X-Forwarded-For") or ""
        if _ip:
            _src += " xff=%s" % str(_ip).split(",", 1)[0].strip()
        emit("[gateway] runtime route error", "%s %s" % (code, str(he)[:200]),
             source=_src, throttle_s=60.0)
        return {"kind": "fixed", "status": int(he.status), "headers": {},
                "body": json.dumps(
                    {"error": {"message": "route not registered"
                                     if he.status == 404
                                     else "http error %d" % he.status,
                               "type": "route_error",
                               "code": code}
                     }).encode()}
    except Exception as exc:
        print("[gateway] runtime handler failed: %s: %s"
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
        # offline tool leg — A 叶真源（G-7 收敛步骤 2/3）：语义逐字同款
        # （the collector_proxy --fp precedent, verbatim semantics）: print
        # the 8-hex fingerprint of a key to fill .work/gateway_keys.json;
        # the raw key stays on the process argument face only — zero
        # logging, zero ledger write.
        _keyauth.fp_tool_leg(sys.argv)
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8188)
    ap.add_argument("--host", default="0.0.0.0",
                    help="bind address: 0.0.0.0 = LAN door, 127.0.0.1 = local only")
    ap.add_argument("--role", default=None,
                    help="machine role tier name (feeds /comfy/status "
                         "role key) "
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
    # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝独立形制残壳归因横幅（裁决件
    # §六-1 缓解措施）＝服务面不保留但代码缓拆另刀（G-5 登记级）。
    print("[gateway] standalone form is legacy, key gate retired with consolidation"
          "  (独立启动形制＝legacy 残壳缓拆另刀)", flush=True)
    print("[gateway] standalone serve socket %d bind %s -> D=%s T=%s V=%s"
          "  (独立启动形制＝申报不启用＝现场终态走内核 runtime＝零监听)"
          % (_SERVE_PORT, _SERVE_HOST, D_URL, T_URL, V_URL), flush=True)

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
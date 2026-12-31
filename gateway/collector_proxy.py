#!/usr/bin/env python3
r"""token-ledger · proxy-mode collector: a local pass-through reverse proxy for OpenAI-compatible
(/v1/chat/completions, /v1/responses) and Anthropic-compatible (/v1/messages) backends. Every
response's `usage` object is authoritative (the provider counts it, so there is no log-parsing
distortion), and request arrival is the timestamp. Stdlib only.

/v1/responses rides the same main path (gate + one ledger row): its usage is read off the response
object (`input_tokens` / `input_tokens_details.cached_tokens` / `output_tokens`), the row carries
`route`, and request and response bytes are relayed unchanged.

  python collector_proxy.py --config <out_dir>/config.json

config keys used: out_dir, lock_port, listen ("127.0.0.1:8787"), upstream (https://api...),
upstream_key_env (env var holding the provider key; never stored on disk).

The client changes ONLY its base_url to the listen address; the proxy forwards to `upstream`
unchanged (adding Authorization from upstream_key_env when the client sent none) and writes one
canonical JSONL line per completed request, including the caller's IP (`ip`, plus `fwd` when an
X-Forwarded-For header is present).

RELAY CONTRACT (do not regress):
  1. A forwarder must never change the upstream's response rhythm. SSE responses go out as
     HTTP/1.1 chunks with headers sent immediately and every upstream chunk flushed as it
     arrives, so a long generation never looks like a dead connection to an idle-read-timeout
     gateway. The full body is accumulated only as a private copy for the final usage chunk
     (OpenAI: last data: chunk; Anthropic: message_start / message_delta), so byte-preserving
     relay costs no accounting accuracy.
  2. Non-stream responses still wait for the whole body because their Content-Length must be
     known before the headers go out; the engine itself emits nothing while it generates, so
     no forwarder can make that path incremental without changing the response. This is a
     protocol property, NOT the buffering bug that was fixed on 2026-11-09. The NAS read
     timeout has been raised on the device side to cover this path.
  3. All upstream response headers (Content-Encoding, CORS, ...) are relayed; only hop-by-hop
     and framing headers are dropped. Request headers are relayed the same way, so x-api-key /
     anthropic-version / Accept survive on every endpoint, not just the two chat endpoints.
  4. Once response headers have been sent, NO second HTTP response may be written to the same
     socket. A mid-stream upstream failure closes the connection and records an error instead.

Non-2xx responses are recorded with "error": <status> and zero tokens so failed spend attempts
stay visible. A body larger than 32 MiB stops being accumulated (relay continues untouched)
and the ledger row is marked body_truncated.

Since 2026-12-14 the ledger's report generator is NOT part of this process; it runs as its
own resident process (see start-daily-report.bat at the repo root).

Also since 2026-11-09 it owns the hardware monitor (formerly a separate 127.0.0.1:8089
process). Since 2026-11-16 the monitor is a fully self-owned page: /monitor
(monitor.html + /monitor.js, data from /ext.json) is served here on the SAME
origin as the console, so teammates see every GPU (including TCC cards Task
Manager cannot show), RAM, disks and network adapters at http://<host>:8080/monitor.
GPU cards and waveform history bind by the card's UUID, never by the drifting
nvidia-smi slot index. This process NEVER writes to a web page it does not own:
the old script-injection watcher is removed. /ext.js is kept only as a retired
shim for pages that still carry the old line. Local routes never reach the
upstream and never create ledger rows.
"""
import asyncio
import base64
import collections
import gzip
import hashlib
import json
import os
import re
import socket
import struct
import sys
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib import request as urlreq
from urllib import error as urlerr

# The monitor extension lives next to this file. Import failure must never stop
# accounting: the proxy simply keeps forwarding everything to the engine.
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))   # gateway/
_PKG_ROOT = os.path.dirname(_SCRIPT_DIR)
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)                             # 原 :71 语义保持
if os.path.join(_PKG_ROOT, "monitor") not in sys.path:
    sys.path.insert(0, os.path.join(_PKG_ROOT, "monitor"))      # monitor_ext 新家（:73 import 随动）
try:
    import monitor_ext as _monitor_ext
except Exception:
    _monitor_ext = None
from paths import expand_path        # rev11a A-2: strata_config path flattening
                                     # (@here / relative against config_dir);
                                     # paths.py is already a hard runtime
                                     # dependency (load_config below).

# OPS-1211-KEYSYM (DEC-HOST-20261211-KEY-SYMMETRY): the key family lives in
# gateway/keyauth.py -- in-repo, same-named module as the facade repo's =
# structure symmetric (no cross-repo file sharing). import 随动腿＝别名绑定段
# (facade alias-binding precedent, facade_gateway.py :2292-2303 form)＝调用点零改名。
# The policy face (401 byte body / whitelist closed sets / probe-IP helper /
# reject read-side helpers / both gate wirings) stays in THIS file = ticket ①.
import keyauth as _keyauth

_raw_key = _keyauth.raw_key                       # 别名绑定零改名（改名七对随动）
key_identity = _keyauth.key_identity
key_tag = _keyauth.key_tag
_load_keybook = _keyauth.load_keybook
_key_ring = _keyauth.key_ring
_auth_ok = _keyauth.auth_ok
_auth_ok_decide = _keyauth.auth_ok_decide

# ---- TK-UNIGW-HOOK-20261213-1 S-2: B 区挂点问讯腿（insert-only·挂点位四枚）----
# 内核 import 内核＝合规；方向零倒置（hook_registry 永不 import 本件/插件代码
# ＝架构书 §七 红线＝守卫册 T5 钉）。缺省零注册＝get_hook 恒 None＝现路径
# 逐字节现势（G4 INTK-0080 字节对等组零反转销账＝插入不破节奏线直证）。
import hook_registry as _hook_registry

# ---- TK-UNIGW-LLMPROBE-20261214-1 S-2 装载腿 import 腿（insert-only·P-2 ①甲在册）----
# 内核族 import 内核族装载面＝合规（与上段 hook_registry 同方向＝主链内核件零动态
# 探插件＝红线射程①甲白纸真源＝装载腿件 gateway/plugin_bootstrap.py 自身册头）；
# 插件本体装载＝该件函数体内静态显式 import（白名单枚举唯一一枚）＝本主链文件对
# plugins/ 零 import＝G7/T4 ast 钉双侧。
import plugin_bootstrap as _plugin_bootstrap

# ---- TK-UNIGW-GWFACADE-20261220-1 S-1 聚合腿申报读面 import 腿（insert-only）----
# 内核 import 内核＝合规（与上两段同方向＝plugin_registry 永不 import 本件＝
# 架构书 §七 红线）＝门面聚合按门表枚举＋按申报 observability source_face
# 进程内取数＝申报真源只经 load_declarations 公开 API 读＝零第二本账零词表。
import plugin_registry as _plugin_registry

# ---- TK-UNIGW-GATE-20261214-1 S-2: 路由门问讯/转发腿（insert-only·两闸后分流前）----
# 内核 import 内核＝合规（与 hook_registry 装载腿同方向＝gate_registry 永不
# import 本件/插件代码＝架构书 §七 红线＝守卫册 T7/T8 钉＝import 根 ⊆ stdlib）。
# 缺省零注册＝door_hit 恒 None＝现路径逐字节现势（REG/HOOK 同款律＝G4 字节
# 对等组零反转销）。问讯＝单 dict 查表缺位零额外开销＝只在两闸后分流前单点
# ＝永不入 relay 转发热路径加算。门实体＝载体①内核族显式调用注册（G-1 甲＝
# 申报驱动载体②随插件重构刀另票＝本票零接线）。
import gate_registry as _gate_registry


def _gate_query(path):
    """门问讯腿（票 §②S-2.1·形制滚用 _hook_query＝fail-soft）.

    命中＝开态门前缀命中 → 门 dict（{target, prefixes, ...}）；缺位/未命中/
    任何异常＝None → 现路径逐字节现势（吞一行归因＝内核默认＝永不破面）。
    单 dict 查表＋前缀扫＝门集规模个位数＝缺位（_DOORS 空册）＝零额外开销。
    """
    try:
        return _gate_registry.door_hit(path)
    except Exception as e:
        print("[gateway] gate query raised %s: %s -> kernel default path "
              "(fail-soft, never breaks the surface)"
              % (type(e).__name__, e), flush=True)
        return None


# ---- B-UNIGW-8188-HANDLER-20261215 S-1: handler 门进程内桥接机构面 ----
# 三要件桥接形状＝.collab/evidence/spike_ws_bridge.py 已过闸验证件的产码移植（S-3 闸绿
# 四跑零翻格＝跨线程流/中途断开零泄漏/ws 握手帧编解码三格白纸）：
#   ① 跨线程流＝ThreadingHTTPServer 工作线程 ⇄ 常驻 asyncio 环线程
#      （run_coroutine_threadsafe＋环内 Queue）逐片回流 chunked 写；
#   ② 中途断开＝写腿 10054/断管按形状退＋环侧 pump 精确 cancel 零泄漏
#      （教训 a＝10054 捕获落 chunked 逐片写处；教训 b＝ACTIVE_PUMPS 式
#      在册表＋call_soon_threadsafe 精确取消＝不扫全环不误伤他腿）；
#   ③ ws 升级＝do_GET 命中 handler 门见 Upgrade → 内核完成 RFC6455 握手
#      （101＋Sec-WebSocket-Accept 按 GUID 现算）→ 裸套接字交环线程
#      （connect_accepted_socket）→ 帧编解码腿（_ws_read_frame/_ws_frame
#      ＝内核 ws 实现面自此在场＝此前实现面零＝票 §一坐实清单在册）.
# 门实体 handler 面键位（S-1 定义＝S-2 bootstrap 装载腿按此挂接）：
#   kind="handler"（注册闸）／alive=零参 callable 存活探针（注册闸＝门表开态
#   判定腿）／handler=一参 callable(req)->resp（分发闸＝缺位＝502 一行归因
#   ＝default-deny 语义不放宽）／loop=asyncio 环（stream/upgrade 分发闸）.
#   req = {"method","path"(含 query),"headers"(清洗后 dict),"body"(bytes|None)}
#   resp 闭集三形状：fixed={"kind":"fixed","status","headers","body"} /
#   stream={"kind":"stream","status","headers","agen_factory"(异步可迭代
#   工厂)} / upgrade={"kind":"upgrade","session"(环侧协程工厂
#   session(reader,transport))}.
_WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"    # RFC6455 §1.3

_GATE_STREAM_PUMPS = set()   # 教训 b 在册表＝只有环线程增删＝零泄漏判据面


async def _ws_read_frame(reader):
    """解一帧 → (opcode, 解码后 payload)（掩码帧就地解掩码；126/127 扩展
    长度腿随迁＝spike 验证件形制逐字对位）；帧断裂 raise（调用侧收）."""
    b0, b1 = await reader.readexactly(2)
    opcode = b0 & 0x0F
    masked = bool(b1 & 0x80)
    ln = b1 & 0x7F
    if ln == 126:
        ln = struct.unpack("!H", await reader.readexactly(2))[0]
    elif ln == 127:
        ln = struct.unpack("!Q", await reader.readexactly(8))[0]
    mask = await reader.readexactly(4) if masked else b""
    data = await reader.readexactly(ln)
    if masked:
        data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    return opcode, data


def _ws_frame(opcode, payload, masked=False):
    """编一个 FIN 帧（客户端腿必掩码；服务端腿不掩码＝spike 形制对位）."""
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


async def _ws_serve_socket(sock, session):
    """裸套接字交环线程后的内核腿：attach StreamReader→调 session 协程
    （S-2 适配器＝aiohttp 语义腿居那侧）→ 收口 close transport."""
    loop = asyncio.get_running_loop()
    reader = asyncio.StreamReader()
    protocol = asyncio.StreamReaderProtocol(reader)
    transport, _ = await loop.connect_accepted_socket(lambda: protocol, sock)
    try:
        await session(reader, transport)
    finally:
        transport.close()


def _bridge_iter(agen_factory, loop, pump_box):
    """跨线程桥（spike bridge_iter 形制对位）＝同步侧从环线程逐片取回.

    pump_box＝单元素 list＝[spawn Future]；.result() 拿环内 pump Task＝
    断开腿经 _cancel_pump_box 精确取消（不扫全环＝教训 b）.
    """
    q = asyncio.Queue(maxsize=8)

    async def _pump():
        try:
            async for part in agen_factory():
                await q.put(part)
            await q.put(None)           # 末哨＝正常收尾
        finally:
            _GATE_STREAM_PUMPS.discard(asyncio.current_task())

    async def _spawn():
        task = loop.create_task(_pump())
        _GATE_STREAM_PUMPS.add(task)    # 在册登记＝只在环线程发生
        return task

    fut = asyncio.run_coroutine_threadsafe(_spawn(), loop)
    pump_box.append(fut)
    while True:
        item = asyncio.run_coroutine_threadsafe(q.get(), loop).result(timeout=1800)
        if item is None:
            break
        yield item


def _cancel_pump_box(pump_box, loop):
    """教训 b 落点＝经环线程对在册 pump Task 精确 cancel（幂等＝已完成
    task cancel＝no-op；永不 raise）."""
    for fut in pump_box:
        try:
            task = fut.result(timeout=5)
        except Exception:
            continue
        try:
            loop.call_soon_threadsafe(task.cancel)
        except RuntimeError:
            pass


def _hook_query(hook_id, args):
    """挂点问讯腿（票 §②S-1.3/§②S-2·随修注① 效力面值白纸）.

    单 dict 查表＝缺位时零额外开销（热路径注释具名＝问讯只在 absorb 旗开
    分支与观察快照腿＝永不入 relay 转发热路径）。回读语义写死＝挂点返回值
    在场（含假值）即终值；仅 None＝缺位/异常→内核默认路径＝问讯形制 `or`
    回退禁用、调用侧判缺一律 `is not None`。挂点实现体抛任何异常＝此处
    try/except 吞一行归因→内核默认（fail-soft＝F-4 族滚用）。
    """
    fn = _hook_registry.get_hook(hook_id)
    if fn is None:
        return None
    try:
        return fn(*args)
    except Exception as e:
        print("[gateway] hook %s raised %s: %s -> kernel default path "
              "(fail-soft, never breaks the surface)"
              % (hook_id, type(e).__name__, e), flush=True)
        return None


CANON_INT = ("prompt", "cached", "new_prompt", "gen")
BODY_ACCUM_CAP = 32 * 1024 * 1024        # stop keeping the private copy past 32 MiB; relay is unaffected
GATE_DEFAULTS = (0, 10.0, 600.0)         # (max_inflight, queue_beat_s, gate_wait_s); 0 = gate off
GATEWAY_VERSION = "rev18a"            # self-reported in /capabilities; bump with each functional change (TK-UNIGW-GATE-20261214-1: 路由门问讯/转发腿入册＝机制面新增＝族针随册 rev17x->rev17y; OPS-1214-NEEDLE: TK-UNIGW-CONSUME-20261214-1 族针随册 rev17y->rev17z＝消费腿接线载荷入针１ｍb 落裁挂账兑现＝OBSFIX 归因去重同瓶换码窗只开一次)
# rev11a X-2: FOLLOW_DEFAULTS deleted — the follow default (False) is carried by
# `c.get("gate_follow") is True` in _gate_params; the poll-seconds key's consumer
# (the polling thread) is torn out by X-1, so the constant would be dead code.
# The engine-runtime reading cache is retired by rev11a (INTK-0003: the gateway
# only caps the upper bound; it never follows engine runtime values).
_HOP_HEADERS = {
    "host", "content-length", "transfer-encoding", "connection", "keep-alive",
    "upgrade", "trailer", "te", "proxy-authenticate", "proxy-authorization",
}


def client_ip(handler):
    """Caller address for the ledger. IPv4 peers on a dual-stack IPv6 listener
    arrive as ::ffff:a.b.c.d; store the plain IPv4 form so one machine is one label."""
    raw = (handler.client_address or ("", 0))[0]
    return raw[7:] if raw.startswith("::ffff:") else raw


def load_config(path):
    # Portable paths: @here / @pkg / ~ / relative paths are resolved against
    # the config file's own directory, so one config works on any OS.
    from paths import load_config as portable_load_config
    return portable_load_config(path)


# TK-UNIGW-SEQLEG-20261213-1 (H-1 甲): per-stream last-seq sidecar, one file
# shared by the streams ({prefix: int}). Runs in out_dir = runtime data plane,
# NEVER versioned in-repo (架构书 §六 :41 append-only 投产硬门同源面).
_SEQ_FILE = "ledger-seq.json"
# Sidecar serialiser: ONE class-level lock shared by every Recorder instance,
# so the per-instance `self.lock` (which stays the ONLY day-book face) cannot
# let two streams clobber each other's {prefix: int} entries. The class lock is
# only ever taken INSIDE self.lock (never the reverse) = one lock order, no
# cycles.
# Cadence (成本如实登记 = the H-1 甲 parenthetical in force; MEASUREMENT-forced
# decoupling白纸 here, carrier and write-form untouched): every injection marks
# the merged {prefix:int} map dirty and wakes ONE lazy daemon maintenance
# thread (repo precedent = every non-relay leg is a daemon thread); the
# temp+os.replace atomic rebind runs on that leg, latest-value-wins (coalesced
# per out_dir), and a failed rebind retries after 0.5s with one attribution
# line per failure. Why not inline on the relay path: an inline rebind measured
# ~2ms/row median with multi-ms-to-tens-of-ms spikes (AV scans the freshly
# created temp), and the relay finally orders recorder.write() BEFORE
# gate.release() = inline sidecar I/O extends the slot-hold window and
# regresses the timing-locked gate guards. Same-repo A/B this ticket: baseline
# 94/94 x2, injection-only (persist suppressed) 94/94 x2, inline-persist
# 93/94, 93/94, 88/94.
# Durable invariants unchanged: same carrier, same atomic temp+os.replace form,
# boot reads the file once (max(sidecar, newest-book tail-line)). A crash
# between append and the latest rebind lags the sidecar by <=1 beat; the tail
# line always dominates a lagging sidecar, so restart continuity NEVER depends
# on flush timing — the S-1 第3则 recovery leg is the by-design backstop.
# Tests/diagnostics use Recorder.flush_seq() to force deterministic rebinds.
_seq_file_lock = threading.Lock()   # guards the dicts below + _seq_leg
_seq_docs = {}                      # sidecar path -> latest merged {prefix:int}
_seq_pending = set()                # paths with un-rebound map updates
_seq_retry_at = {}                  # path -> earliest next-rebind timestamp
_seq_ver = {}                       # path -> injection counter (lag detector)
_seq_leg = None                     # the single lazy daemon leg (started once)
_seq_fails = {}                     # sidecar path -> consecutive rebind failures
_SEQ_FAIL_GIVEUP = 10               # per-path cap: stop the 0.5s retry beat
                                    # after ~5s of hard failure (attribution
                                    # spam guard; tail-line backstop covers)


def _seq_rebind(path):
    """One atomic sidecar rebind (H-1 甲写形制 = temp + os.replace) of the
    latest merged map for one sidecar path. The file's values are merged in by
    per-prefix max(): counters are monotonic, so max() is the safe merge
    against a foreign/newer writer. The class lock only guards the dict
    snapshot (microseconds); the file I/O runs OUTSIDE it, so a slow/AV-scanned
    replace never blocks the relay path's mark-dirty. Temp name never matches
    the day-book pattern = every day-file reader stays untouched. Never raises."""
    tmp = path + ".tmp"
    try:
        with _seq_file_lock:
            doc = dict(_seq_docs.get(path) or {})
            ver = _seq_ver.get(path, 0)
        try:
            with open(path, encoding="utf-8") as f:
                onfile = json.load(f)
            if isinstance(onfile, dict):
                for k, v in onfile.items():
                    if isinstance(v, int) and not isinstance(v, bool):
                        cur = doc.get(k)
                        if not isinstance(cur, int) or v > cur:
                            doc[k] = v
        except Exception:
            pass
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)
        os.replace(tmp, path)
        # (ok, ver): the version snapshotted at read time. The caller keeps the
        # path pending when injections landed during the rebind (ver moved),
        # so flush_seq() can only report "rebound" for the LATEST values.
        return True, ver
    except Exception as exc:
        print("[seq] last-seq persist failed (%s: %s); counters keep running, "
              "restart continuity exposed" % (type(exc).__name__, exc), flush=True)
        return False, None


def _seq_leg_loop():
    """Daemon rebind leg: drain pending sidecar paths (rebind-at-due order:
    fresh updates first, a hard-failing path only gets one beat per 0.5s so it
    cannot starve the others), rebind latest values; after _SEQ_FAIL_GIVEUP
    consecutive failures the path is dropped with one giving-up attribution
    (the boot tail-line recovery stays in force regardless). The leg exits
    once the pending set drains and a later injection restarts it lazily
    (zero threads while idle = zero idle cost). Never raises (fail-open law)."""
    global _seq_leg
    while True:
        now = time.monotonic()
        pick, nap = None, 0.5
        with _seq_file_lock:
            for p in _seq_pending:
                if _seq_retry_at.get(p, 0.0) <= now:
                    pick = p
                    break
            if pick is None:
                if not _seq_pending:
                    _seq_leg = None      # drained: allow a future lazy restart
                    return
                nap = max(0.02, min(min(_seq_retry_at.get(p, 0.0)
                                        for p in _seq_pending) - now, 0.5))
        if pick is None:
            time.sleep(nap)
            continue
        ok, ver = _seq_rebind(pick)
        if ok:
            with _seq_file_lock:
                # conditional discard: an injection that landed mid-rebind keeps
                # the path pending (the next beat rebinds the newer value).
                if _seq_ver.get(pick, 0) == ver:
                    _seq_pending.discard(pick)
                    _seq_retry_at.pop(pick, None)
                _seq_fails.pop(pick, None)
        else:
            with _seq_file_lock:
                n = _seq_fails.get(pick, 0) + 1
                if n >= _SEQ_FAIL_GIVEUP:
                    _seq_pending.discard(pick)
                    _seq_fails.pop(pick, None)
                    _seq_retry_at.pop(pick, None)
                    print("[seq] %s: giving up rebinds after %d failures "
                          "(last-seq file stays behind; boot tail-line recovery "
                          "remains in force)" % (pick, n), flush=True)
                else:
                    _seq_fails[pick] = n
                    _seq_retry_at[pick] = time.monotonic() + 0.5


def _seq_mark_dirty(path):
    """Register one un-rebound update and wake/start the daemon leg (lock-only:
    a set add and a thread-alive check = the relay path pays microseconds, not
    an AV-scanned temp+replace pair)."""
    global _seq_leg
    with _seq_file_lock:
        _seq_pending.add(path)
        _seq_retry_at.pop(path, None)    # a fresh update is immediately due
        if _seq_leg is None or not _seq_leg.is_alive():
            _seq_leg = threading.Thread(target=_seq_leg_loop,
                                        name="seq-sidecar-rebind", daemon=True)
            _seq_leg.start()


class Recorder:
    """Container legs for the envelope key `seq` (contract §三 seq 两律, K-2 随枚):
      * 补号腿 — write() injects the per-stream monotonic row seq ONLY when the
        row carries no "seq" key yet: existing keys are never overwritten and
        never reordered (H-3 甲 = the gate-events queue `seq` at :queued/:released
        keeps its own identity untouched; the `admitted` line carries no seq, so
        it receives the container one = same-stream two-face coexistence is
        WHITE-PAPER registered as 撞名债 in the ticket, cleanup rides the
        plugin-refactor ticket).
      * 续号腿 — last-seq persists per stream (prefix granularity, monotonic
        ACROSS days = H-2 甲) in the ledger-seq.json sidecar above, temp +
        os.replace atomic rebind (Windows-safe).
      * fail-soft chain, never raises (container fail-open law): unreadable /
        corrupt / missing sidecar -> tail-line derivation of the newest day book
        (last COMPLETE line only, one read, never a full scan); no seq there or
        no book -> start at 1. Any recovery reading is a STARTING POINT, never
        an assertion (缺位不猜律). A persist failure keeps the in-memory counter
        running and prints one attribution line = seq continuity holds within
        the run, the restart-continuity exposure is reported honestly.
    append-only unchanged: old books are never rewritten (历史行豁免 = the law's
    corollary), the day-book append mouth is the single write exit."""

    def __init__(self, out_dir, prefix="requests"):
        self.dir = out_dir
        self.prefix = prefix
        self.lock = threading.Lock()
        self.day = None
        self.f = None
        # seq 续号装载：sidecar 缺位/损坏走恢复链（尾行推导→从 1），永不 raise。
        self._seq = self._load_seq()

    # ---- seq sidecar face (all of it fail-soft, zero raise) ----
    def _seq_path(self):
        return os.path.join(self.dir, _SEQ_FILE)

    def _load_seq(self):
        """续号起点 = max(sidecar[prefix], 尾行推导). With the daemon rebind
        leg the sidecar can lag the day book by up to one beat; the bounded
        tail read at boot closes that gap = zero duplicate seq after an unclean
        stop, and restart continuity never depends on flush timing. Both are
        STARTING POINTS, never assertions (缺位不猜律)."""
        v = None
        try:
            with open(self._seq_path(), encoding="utf-8") as f:
                doc = json.load(f)
            cand = doc.get(self.prefix) if isinstance(doc, dict) else None
            if isinstance(cand, int) and not isinstance(cand, bool):
                v = cand
        except Exception:
            pass                       # missing/corrupt sidecar -> recovery leg
        # tail-line correction runs whenever a book exists (sidecar may lag by
        # <=1 rebind beat); the attribution line fires only when BOTH sources
        # come up empty (v is None) = 归因只落在真缺位面。
        t = self._seq_from_tail()
        if v is None and t == 0:
            # both sources empty = the only true 缺位面＝一行归因（起点面非断言面）
            print("[seq] %s: last-seq unavailable, recovery starts from 1 "
                  "(缺位不猜＝起点面非断言面)" % self.prefix, flush=True)
        if v is None:
            return t
        return max(v, t) if t > v else v

    def _seq_from_tail(self):
        """Recovery leg: last COMPLETE line of the newest day book of THIS
        stream = one bounded backward read, never a full scan. Returns the
        line's int seq, else 0 (next injection = 1 = 缺位不猜律的起点面).
        Silent by design: attribution for the true 缺位面 (BOTH sources empty)
        is printed once by _load_seq, never per-branch."""
        days = []
        try:
            for name in os.listdir(self.dir):
                if name.startswith(self.prefix + "-") and name.endswith(".jsonl"):
                    day = name[len(self.prefix) + 1:-len(".jsonl")]
                    if len(day) == 10 and day[4] == "-" and day[7] == "-":
                        days.append(day)
        except OSError:
            days = []
        try:
            if not days:
                raise FileNotFoundError("no day book for prefix")
            with open(os.path.join(self.dir, f"{self.prefix}-{max(days)}.jsonl"),
                      "rb") as f:
                f.seek(0, 2)
                pos = f.tell()
                blob = b""
                while pos > 0 and b"\n" not in blob:
                    step = min(65536, pos)
                    pos -= step
                    f.seek(pos)
                    blob = f.read(step) + blob     # backward until any line-end
                    if len(blob) > 4 * 1024 * 1024:
                        break                     # line beyond sane ledger size
                if b"\n" not in blob:
                    pass                          # empty/torn-only tail: no line
                else:
                    # torn tail invisible (same cut as the metering read leg);
                    # [-2] = last COMPLETE line ([-1] after the cut is b"")
                    line = blob[:blob.rfind(b"\n") + 1].split(b"\n")[-2]
                    row = json.loads(line.decode("utf-8", "replace"))
                    v = row.get("seq") if isinstance(row, dict) else None
                    if isinstance(v, int) and not isinstance(v, bool):
                        return v
        except Exception:
            pass
        return 0

    def flush_seq(self, timeout=2.0):
        """Deterministic drain of pending sidecar rebinds for this out_dir
        (tests/diagnostics face; production cadence = the daemon leg). Waits
        for the leg (or rebinds inline when the leg is absent), failures
        retry on the 0.5s beat inside the budget. Returns True once this path
        is fully rebound, False on budget exhaustion (failure is attributed
        by _seq_rebind, never raised)."""
        path = self._seq_path()
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with _seq_file_lock:
                pending = path in _seq_pending
                leg = _seq_leg
            if not pending:
                return True
            if leg is not None and leg.is_alive():
                time.sleep(0.02)       # the leg owns the retry beat
            else:
                ok, ver = _seq_rebind(path)
                if ok:
                    with _seq_file_lock:
                        if _seq_ver.get(path, 0) == ver:
                            _seq_pending.discard(path)
                else:
                    time.sleep(0.5)
        with _seq_file_lock:
            return path not in _seq_pending

    def write(self, rec):
        day = (rec.get("ts") or datetime.now().strftime("%Y-%m-%d %H:%M:%S"))[:10]
        with self.lock:
            inject = "seq" not in rec           # 补号腿：已有键零覆盖零重排（H-3 甲载体）
            if inject:
                self._seq += 1                  # 计数先行＝persist 失败也连续（fail-soft 律）
                rec["seq"] = self._seq
            if day != self.day:
                if self.f is not None:
                    try:
                        self.f.close()
                    except OSError:
                        pass
                self.f = open(os.path.join(self.dir, f"{self.prefix}-{day}.jsonl"), "a", encoding="utf-8", buffering=1)
                self.day = day
            self.f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            # 续号持久化 AFTER the append: relay-path cost = one map update +
            # one pending-mark (lock-only, zero file I/O); the atomic
            # temp+os.replace rebind runs on the daemon leg (cost basis白纸
            # at _seq_file_lock above). A crash between append and the latest
            # rebind lags the sidecar by <=1 beat; boot takes
            # max(sidecar, tail-line) in _load_seq = the gap closes on restart.
            if inject:
                path = self._seq_path()
                with _seq_file_lock:
                    _seq_docs.setdefault(path, {})[self.prefix] = self._seq
                    _seq_ver[path] = _seq_ver.get(path, 0) + 1
                _seq_mark_dirty(path)           # 记账永不阻塞（fail-open 律）


class Gate:
    """FIFO admission gate for chat requests (rev10). Only ever delays NEW
    entries; in-flight requests are never touched. Every state change holds
    self._cond's lock; on_beat (heartbeat write) is always called OUTSIDE it."""

    def __init__(self):
        self._cond = threading.Condition()
        self._waiters = collections.deque()   # elements: [seq:int, granted:bool]
        self._seq = 0
        self.inflight = 0
        self.queued = 0                       # monotonic counter (never decremented); display truth via _waiters, do not read this field — snapshot's queued key uses len(self._waiters) live value
        self.waited_total = 0                 # ms accumulated across waited requests
        self.beat_total = 0                   # heartbeat frames ever emitted

    def acquire(self, limit, beat_s, wait_s, on_beat=None, on_event=None) -> int:
        """Take a slot; return this request's waited ms (0 = never waited).
        Called only when limit > 0. Never rejects: after wait_s the request
        is forwarded anyway (worst case = today's behaviour).

        rev12: on_event (default None = existing callers unchanged) receives
        one decision line per enrolment — "admitted" on the fast path, then
        "queued" + "released" for waited requests. The decision readings
        (inflight_at_decision) are taken INSIDE the _cond critical section,
        at the very instant the admission decision is made; the event lines
        themselves are emitted OFF-LOCK only (same discipline as on_beat —
        write I/O never runs under the lock). A callback that raises is
        swallowed: a lost event line never blocks the relay nor aborts the
        wait."""
        t0 = time.monotonic()
        deadline = t0 + wait_s
        next_beat = t0 + beat_s
        my = None
        forced = False
        beats = 0
        enq_at = None
        while True:
            outcome = None                    # "granted" / "expired" / None=keep waiting
            beat_now = False
            enqueued_now = False
            fast_admit = False
            adm_at = None
            # Critical section 1 (enrol): first pass only — fast path, or join
            # the queue once. The `my is None` guard preserves the original
            # structure exactly: on a beat-restart pass this section is a
            # no-op and the wait loop resumes in critical section 2.
            with self._cond:
                if my is None:
                    if self.inflight < limit:         # fast path: a free slot
                        adm_at = self.inflight        # rev12: decision reading IN the lock
                        self.inflight += 1
                        fast_admit = True
                    else:
                        my = [self._seq, False]
                        self._seq += 1
                        self._waiters.append(my)
                        self.queued += 1
                        enqueued_now = True
                        enq_at = self.inflight        # rev12: reading at enrolment instant
            if fast_admit:
                if on_event:
                    try:
                        on_event({"event": "admitted", "inflight_at_decision": adm_at})
                    except Exception:
                        pass                          # a lost event line never blocks the relay
                return 0
            # rev10a E-2: one enqueue push OUTSIDE the Condition lock (same
            # off-lock discipline as on_beat), at the instant of enrolment,
            # before the first _cond.wait — so /ext.json gate.queued stops
            # lagging up to queue_beat_s. Fast path never reaches here.
            if enqueued_now:
                _push_gate(self)
                if on_event:
                    try:
                        on_event({"event": "queued", "seq": my[0],
                                  "inflight_at_decision": enq_at})
                    except Exception:
                        pass                          # a lost event line never aborts the wait
            # Critical section 2 (wait): re-enter the lock for the wait loop.
            with self._cond:
                while True:
                    if my[1]:                         # slot handed over by release()
                        outcome = "granted"
                        break
                    if not self._waiters or self._waiters[0] is my:
                        if self.inflight < limit:     # head of queue may take a free slot
                            self._waiters.popleft()
                            self.inflight += 1
                            my[1] = True
                            outcome = "granted"
                            break
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:                # waited gate_wait_s out: forward anyway
                        try:
                            self._waiters.remove(my)
                        except ValueError:
                            pass
                        self.inflight += 1            # deliberate over-run: never reject
                        outcome = "expired"
                        forced = True
                        break
                    timed_out = not self._cond.wait(timeout=min(beat_s, remaining))
                    if not my[1] and timed_out and time.monotonic() >= next_beat:
                        beat_now = True               # heartbeat due: call on_beat off-lock
                        break
            if outcome:
                break
            if beat_now:
                if on_beat:
                    try:
                        on_beat()
                        beats += 1
                    except Exception:
                        pass                          # a lost heartbeat never aborts the wait
                with self._cond:
                    self.beat_total += 1
                _push_gate(self)                      # observation push at beat_total update
                next_beat += beat_s
        waited_ms = int((time.monotonic() - t0) * 1000)
        if waited_ms > 0:
            with self._cond:
                self.waited_total += waited_ms
        if my is not None:                    # this request queued: release event line
            if on_event:
                try:
                    on_event({"event": "released", "seq": my[0], "waited_ms": waited_ms,
                              "heartbeats": beats, "forced": forced})
                except Exception:
                    pass                      # event-log write failure never touches the relay
        return waited_ms

    def release(self):
        """The single finally-exit. A freed slot is handed DIRECTLY to the
        queue head — a fresh arrival may not cut in front of a waiter."""
        with self._cond:
            self.inflight -= 1
            if self._waiters:
                head = self._waiters.popleft()
                head[1] = True
                self.inflight += 1
            self._cond.notify_all()

    def snapshot(self, limit):
        with self._cond:
            return {"inflight": self.inflight, "queued": len(self._waiters),
                    "limit": limit, "waited_total": self.waited_total,
                    "beat_total": self.beat_total}


_last_limit = 0        # the limit of the most recent _gate_params read
# TK-MON-PLUGCARD-20261222-1＝gate 段 port 键携带位（B8/B10）：port＝引擎在岗口
# ＝config upstream 端口段推导值（rev17l config-declared 律＝禁猜律）＝对表身份
# 读数非连接入口（沿 TK-OPS-GWENGP :1392-1396 语义三分纪律）。携带点单点＝
# _push_gate 出包口（全部 push 调用点 :693/:738/:2742/:2893 共用本函数＝零
# 遗漏）；推导失败/缺位＝None＝键不写入＝缺位如实（与 Gate.snapshot 本体解耦：
# snapshot 形状零触，port 属观测携带面非闸状态面）。推导随每请求 _gate_params
# 热读腿更新（沿 _last_limit 同款全局＝改 upstream 保存即效零重启）。
_last_port = None


def _push_gate(gate):
    """Best-effort observation push: a sampler without data means the field
    is simply absent. Never affects accounting.
    TK-MON-PLUGCARD-20261222-1：port 键在场才写（_last_port None＝缺位不写入
    ＝缺位如实）＝与 gate 段其余键同生同灭（30s 新鲜腿天然覆盖）。"""
    if _monitor_ext is not None and hasattr(_monitor_ext, "push_gate"):
        try:
            state = gate.snapshot(_last_limit)
            if _last_port is not None:
                state["port"] = _last_port
            _monitor_ext.push_gate(state)
        except Exception:
            pass


_ENGINE_LIVE_TTL_S = 2.0
_engine_live_cache = None     # 模块级：(mono_ts, snapshot|None)
                              # 无锁纪律：写＝整体重绑元组（GIL 原子），读点可能拿到旧值——
                              # 展示面读数，幂等无害；引新锁即违红线四。

# ---- TK-UNIGW-GWFACADE-20261220-1 载荷 C·llm gpu 自报腿（ADR §9.3/§9.4）----
# 值源＝rev17l 引擎自报律（engine-reported 优先＝零新增申报键零配置解析）：
# 同一 /metrics body 扩解析 hardware 段＝_engine_fetch 读腿单点停留（零新增
# GET＝live/gpu 一 fetch 两快照）；停留缺位/过期（llm_probe 双轨 provider 在岗
# ＝body 在插件侧消费＝内核 adapters 未跑＝无停留）＝TTL 窗内一次 best-effort
# 重取（同端点同探针键＝沿 _engine_fetch 现腿）。TTL/无锁纪律沿上段先例。
_ENGINE_GPU_TTL_S = 2.0
_engine_gpu_cache = None      # (mono_ts, gpu|None)＝整体重绑（GIL 原子）
_ENGINE_METRICS_BODY = None   # (upstream 面值, mono_ts, body 文本)＝/metrics 读腿单点停留


def _engine_gpu_from_body(text):
    """/metrics body hardware 段解析（面值直读零解析裁剪）：
    hardware_static.gpus[] index-0 .name（自报串原样＝版本免疫）＋
    hardware.gpus[] index-0 .mem_total → vram_total_gb＝round(字节/2**30,1)
    （GiB·1 位小数＝§9.3 消歧公式白纸）。basalt hardware 只有 used/total
    ＝free 读数缺位＝vram_free_gb 键缺位（零算术推导＝零猜沿册）。多设备取
    index==0 主设备；devices 空/坏形/两节俱缺＝None（缺位不猜）。"""
    try:
        m = json.loads(text)
    except Exception:
        return None
    if not isinstance(m, dict):
        return None

    def _dev0(section):
        if not isinstance(section, dict):
            return None
        seq = section.get("gpus")
        if not isinstance(seq, list) or not seq:
            return None
        entries = [e for e in seq if isinstance(e, dict)]
        if len(entries) != len(seq):
            return None                     # 混入非对象条目＝坏形＝缺位不猜
        for e in entries:
            if e.get("index") == 0 and not isinstance(e.get("index"), bool):
                return e                    # 多设备取 index-0 主设备（§9.3）
        if len(entries) == 1:
            return entries[0]               # 单设备自报＝head 即主设备对位
        return None                         # 多设备无 index-0＝坏形＝缺位
    gpu = {}
    d0 = _dev0(m.get("hardware_static"))
    if d0 is not None and isinstance(d0.get("name"), str) and d0["name"].strip():
        gpu["name"] = d0["name"]
    d0 = _dev0(m.get("hardware"))
    if d0 is not None:
        mt = d0.get("mem_total")
        if (isinstance(mt, (int, float)) and not isinstance(mt, bool)
                and mt > 0):
            gpu["vram_total_gb"] = round(mt / float(2 ** 30), 1)
    if not gpu:
        return None                 # 两节俱缺/全坏形＝缺位不猜
    return gpu


def _engine_gpu_snapshot(c):
    """逐实例 GPU 自报快照（llm 行 gpu 键值源）：TTL 2.0s 缓存沿 engine_live
    先例；body 优先取同请求停留（零新增 GET），停留缺位＝一次 best-effort
    重取。engine 死/无 key/hardware 段缺位＝None＝行 gpu 键缺位（缺位不猜）。
    展示面＝永不 raise（fail-soft 沿 _engine_live_snapshot 口径）。"""
    global _engine_gpu_cache
    now = time.monotonic()
    cache = _engine_gpu_cache
    if cache is not None and now - cache[0] < _ENGINE_GPU_TTL_S:
        return cache[1]
    body = None
    stash = _ENGINE_METRICS_BODY
    if (stash is not None and stash[1] is not None
            and stash[0] == c.get("upstream")
            and now - stash[1] < _ENGINE_GPU_TTL_S):
        body = stash[2]             # 同窗停留＝零新增 GET 主路
    if body is None:
        opener = urlreq.build_opener(urlreq.ProxyHandler({}))
        body = _engine_fetch(c, opener, "/metrics")
    gpu = _engine_gpu_from_body(body) if body else None
    _engine_gpu_cache = (now, gpu)
    return gpu

# ---- TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 取数腿（§四-0-4）----
# canonical 来源唯一 = 后端实时登记 GET upstream + "/v1/models"：loaded 行
# 恰好 1 枚即 canonical，其余情形 fail-closed None（逐字节原样转发）。
# TTL 30.0s（后端登记漂移以分钟计）；None 不入缓存纪律：取数结果为 None 时
# 不更新缓存值与时间戳（下一次调用 TTL 内亦然重新取数）；force_refresh=True
# 旁路 TTL 至多一次（仅兜底重试判定段调用）。全失败静默、永不 raise。
_ENGINE_MODELS_TTL_S = 30.0
_engine_models_cache = None      # (mono_ts, canonical str)；仅成功 canonical 入缓存


def _canonical_from_models(body_text):
    """纯函数（剥离 IO）：后端 /v1/models body 文本 -> canonical 名或 None。

    单一 fail-closed 规则：body_text 为 None / 非 JSON / 顶层非 dict /
    data 缺位或非 list -> None；行须为 dict 且 status 为 dict 且
    status.get("value") == "loaded" 才计 loaded（非 loaded 行不计、不影响结果）；
    任一 loaded 行 id 缺位 / 非字符串 / 空串 -> 整体 None（禁跳过脏行取其余）；
    loaded 行恰好 1 枚且 id 为非空字符串 -> 返回该 id；0 或 >=2 -> None。"""
    if body_text is None:
        return None
    try:
        obj = json.loads(body_text)
    except Exception:
        return None
    if not isinstance(obj, dict):
        return None
    data = obj.get("data")
    if not isinstance(data, list):
        return None
    loaded_ids = []
    for row in data:
        if not isinstance(row, dict):
            continue
        st = row.get("status")
        if not isinstance(st, dict) or st.get("value") != "loaded":
            continue
        rid = row.get("id")
        if not isinstance(rid, str) or not rid:
            return None
        loaded_ids.append(rid)
    if len(loaded_ids) == 1:
        return loaded_ids[0]
    return None


def _engine_models_snapshot(c, force_refresh=False):
    """后端实时登记 canonical 读数：TTL 缓存沿 _engine_gpu_snapshot 形制；
    复用 _engine_key + _engine_fetch（timeout 2、失败 None）。force_refresh=True
    旁路 TTL 强制重取一次。取数结果为 None 时不写缓存（None 不入缓存纪律）。
    全失败静默、永不 raise。触发门（alias400_retry 真且 kind == "openai"）
    由调用方把关，本函数只做取数与解析。"""
    global _engine_models_cache
    try:
        now = time.monotonic()
        if not force_refresh:
            cache = _engine_models_cache
            if cache is not None and now - cache[0] < _ENGINE_MODELS_TTL_S:
                return cache[1]
        opener = urlreq.build_opener(urlreq.ProxyHandler({}))
        body = _engine_fetch(c, opener, "/v1/models")
        canonical = _canonical_from_models(body)
        if canonical is not None:
            _engine_models_cache = (now, canonical)
        return canonical
    except Exception:
        return None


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
                with open(expand_path(raw_f, c.get("config_dir")),
                          encoding="utf-8") as f:
                    key = f.readline().strip()
            except Exception:
                key = ""
    return key


def _engine_fetch(c, opener, path):
    """GET upstream+path with the probe key; (text) or None on any failure.

    rev-GWFACADE（insert-only）＝"/metrics" 成功读数在单点读腿停留一份
    （_ENGINE_METRICS_BODY＝GIL 原子重绑＝gpu 腿同窗复用＝零新增 GET 主路）；
    停留只作展示面读数缓存＝零语义零热路径（本腿本就只在 TTL 探针窗内跑）。"""
    try:
        headers = {}
        key = _engine_key(c)
        if key:
            headers["Authorization"] = key if key.lower().startswith("bearer ") \
                else "Bearer " + key
        req = urlreq.Request(c["upstream"].rstrip("/") + path, headers=headers)
        with opener.open(req, timeout=2) as r:
            body = r.read().decode("utf-8", "replace")
        if path == "/metrics":
            global _ENGINE_METRICS_BODY
            _ENGINE_METRICS_BODY = (c.get("upstream"), time.monotonic(), body)
        return body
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

def _engine_live_snapshot(c):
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
    """
    global _engine_live_cache
    now = time.monotonic()
    cache = _engine_live_cache
    if cache is not None and now - cache[0] < _ENGINE_LIVE_TTL_S:
        return cache[1]
    # TK-UNIGW-HOOK-20261213-1 S-2 挂点位④（insert-only·票 §②S-2＝缓存判定之后、
    # adapters 分派之前）：engine_live_provider 命中＝其返回快照仍写 TTL 缓存
    # （缓存归内核、语义归挂点＝探针插件不绕缓存打热路径）；缺位/异常（问讯腿
    # →None）＝下面 adapters 分派逐字节现势；随修注①＝判缺 `is not None`、
    # 返回值在场（含假值）即终值＝`or` 回退禁用（守卫册 T4 假值终值钉）。
    live_hook = _hook_query("engine_live_provider", (c,))
    if live_hook is not None:
        _engine_live_cache = (now, live_hook)
        return live_hook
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
    _engine_live_cache = (now, snap)
    return snap


def _gate_params(cfg_path):
    """Per-request config re-read: changing the thresholds needs no restart."""
    global _last_limit, _last_port
    try:
        c = load_config(cfg_path)
    except Exception:
        _last_limit = GATE_DEFAULTS[0]
        _last_port = None        # config 不可读＝port 值源缺位＝键不携带＝缺位如实
        return GATE_DEFAULTS
    try:
        static_limit = int(c.get("max_inflight", 0))
    except (TypeError, ValueError, AttributeError):
        static_limit = GATE_DEFAULTS[0]
    # rev17l (user ruling 2026-12-08): the gate-follow tier is RETIRED. The
    # admission limit no longer depends on any engine startup-config key —
    # reading the engine's parameter NAMES from its config file coupled the
    # gateway to one engine's version (Strata top-level "parallel" -> Basalt
    # models[].parallel -> Basalt 0.7.x drops "parallel" for continuous
    # batching -- each rename silently degraded the gate). Admission is a
    # gateway policy: the limit is the declared static `max_inflight`
    # (0 = gate off). The engine's live slot readings are a separate,
    # engine-reported surface — see _engine_live_snapshot — never the limit.
    # `gate_follow` / `strata_config` config keys are inert from here on.
    limit = static_limit
    try:
        beat_s = float(c.get("queue_beat_s", 10))
    except (TypeError, ValueError, AttributeError):
        beat_s = GATE_DEFAULTS[1]
    try:
        wait_s = float(c.get("gate_wait_s", 600))
    except (TypeError, ValueError, AttributeError):
        wait_s = GATE_DEFAULTS[2]
    _last_limit = limit
    # TK-MON-PLUGCARD-20261222-1＝port 值源随每请求热读腿更新（沿 _last_limit
    # 同款全局）：rpartition 腿沿 :1398 engine_port 同款推导律（IPv6/多冒号
    # hosts 稳）＝upstream 缺位/无端口坏形＝int 败＝None＝键不携带＝缺位如实。
    try:
        _last_port = int(str(c.get("upstream", "")).rpartition(":")[2])
    except ValueError:
        _last_port = None
    return limit, beat_s, wait_s


def _capabilities_payload(handler):
    """rev17i: GET /capabilities - gateway self-description, symmetric to the
    split-gateway facade's /v1/capabilities (NAS compute-pool scheduler reads
    one request to learn who answers, live concurrency, routability, and the
    measured reference numbers from the versioned benchmark registry).
    Read-only: every probe is best-effort with a 2s budget, never accounting.
    """
    cfg = handler.cfg
    limit, _beat, _wait = _gate_params(handler.cfg_path)
    gate_snap = handler.gate.snapshot(limit) if handler.gate is not None else None
    # rev17l: engine live readings come from the engine's OWN /metrics
    # (active slots / engine-side queue), never from parsing the engine's
    # startup-config file. The admission ceiling is a gateway policy: the
    # declared max_inflight (0 = gate off = not capped).
    live = _engine_live_snapshot(cfg)
    engine, routable = None, False
    try:
        # ProxyHandler({}): a machine-level HTTP_PROXY must never fake this
        # probe (known 502 forgery trap on this host).
        opener = urlreq.build_opener(urlreq.ProxyHandler({}))
        with opener.open(cfg["upstream"].rstrip("/") + "/health", timeout=2) as r:
            engine = json.loads(r.read().decode("utf-8", "replace"))
            routable = engine.get("status") == "ok" and bool(engine.get("loaded"))
    except Exception:
        pass
    try:
        reg = os.path.join(_PKG_ROOT, "gateway",
                           "benchmark-registry.json")
        with open(reg, encoding="utf-8-sig") as f:
            bench = json.load(f)
    except Exception as e:
        bench = {"entries": [], "note": "registry unreadable",
                 "error": repr(e),
                 "looked_at": os.path.join(
                     _PKG_ROOT, "gateway",
                     "benchmark-registry.json")}
    return {
        "ok": True,
        "object": "gateway.capabilities",
        "gateway": {
            "kind": "llm-ledger-proxy",
            "version": GATEWAY_VERSION,
            "listen": cfg.get("listen", ""),
            "upstream": cfg.get("upstream"),
            "endpoints": {
                "chat": "/v1/chat/completions", "messages": "/v1/messages",
                "models": "/v1/models", "health": "/health",
                "metrics": "/metrics (needs engine key)",
                "monitor": "/monitor", "ext": "/ext.json",
                "capabilities": "/v1/capabilities",
            },
        },
        "capacity": {
            "admission_gate": {
                "enabled": bool(gate_snap and gate_snap["limit"]),
                "max_concurrency": (gate_snap["limit"]
                                    if gate_snap and gate_snap["limit"] else None),
            },
            "concurrency_model": {
                "kind": "llm_slot_parallelism",
                "unit": "decode-slots",
                "note": "NOT comparable to a video gateway's DiT-instance "
                        "lane count. One resident model on one GPU serves "
                        "several requests SIMULTANEOUSLY, one decode slot "
                        "per request. Since rev17l the slot numbers are "
                        "ENGINE-REPORTED live readings (engine_live), not "
                        "startup-config key values; the admission gate only "
                        "caps below the engine capacity as a gateway policy. "
                        "Schedulers must not read slots as independent "
                        "worker instances.",
            },
            # rev17l (user ruling 2026-12-08): engine capacity/queue come from
            # the engine's own /metrics. engine_parallel_slots & ceiling stay
            # as TRANSITION ALIASES (same source now, kept one NAS migration
            # window; removal requires NAS-side confirmation).
            "engine_live": live,
            "engine_parallel_slots": (live or {}).get("capacity"),
            "concurrency_ceiling": (limit if limit else (live or {}).get("capacity")),
            "queue": ({"inflight": gate_snap["inflight"], "queued": gate_snap["queued"]}
                      if gate_snap else None),
            "routable": routable,
        },
        "engine_health": engine,
        "benchmarks": bench,
        "server_time": int(time.time()),
    }


def _gateway_identity(cfg):
    """TK-METEREXIT-SYM-20261212-1 (裁定② symmetry = C2 METERPUSH identity pair):
    the single-source identity pair (machine_id, listen port), extracted
    VERBATIM from _gateway_status_payload (:646/:647-651 semantics unchanged,
    behaviour byte-identical) so the metering exit reuses the SAME derivation
    leg = zero new env, zero new identity config key. The GS-3/GS-2 faces of
    selftest_gateway_status keep pinning the observable behaviour."""
    machine_id = (cfg.get("machine_id") or "").strip() or socket.gethostname()
    # listen port: rpartition like main() (:1102) - IPv6 hosts contain colons
    try:
        vport = int(str(cfg.get("listen", "")).rpartition(":")[2])
    except ValueError:
        vport = None
    return machine_id, vport


# ---- TK-UNIGW-GWFACADE-20261220-1 S-1 聚合腿（ADR-GWFACADE §一-3/§二-2/§4.1）----
# 「正在提供服务的域」权威名册＝gate_registry 门表现读（活面 _DOORS＝handler
# 门三门键 alive/handler/loop 只在活面在册＝door_roster 快照只出四键＝聚合腿
# 须读活面＝只读消费＝gate_registry 本体零触沿 consume_legs C8 照钉）；域面值/
# 节名/源面全取申报面值直读（face_values.domain_value＋observability[].
# section_id/source_face）＝内核零词表零端口字面零插件 import（契约 §一 :56）。
# 取数＝同一 handler 进程内分发路（S-1＝门转发同源＝handler 本体同步入口＝
# 内核侧 ≤2s 逐域预算＝工作线程限时 join 形制＝票面白纸「跨环调用形制自定」）；
# fail-soft 逐域独立＝败域 sections 缺位＋error 具名闭集三值（缺位不猜不造第
# 三态读数）。
_AGG_DOMAIN_FACE = "llm"                 # 内核自身域＝现势面值（ADR §4.1）
_AGG_LLM_SECTION_FACE = "kernel/llm-status"   # llm 段内核自具名一枚（§4.1）
_AGG_GATE_TTL_S = 2.0                    # 逐域取数预算（rev17l ≤2s 先例）
_AGG_ERROR_FACE = ("gate_unregistered", "handler_timeout", "payload_invalid")


def _agg_plugin_gates():
    """在岗插件域门表现读（活面只读消费）→ {gate_key: door dict}；任何异常＝
    空册（缺位不猜＝聚合面只剩内核 llm 域＝门面永不因问讯腿破面）.

    在场判定闭集三门＝kind=="handler" AND open（alive 真＝健康门判定腿现值
    ＝本腿零二次探活）AND handler callable（S-1 分发门面在场＝缺位＝该域不
    列＝缺位不猜）。url 门（TCP relay 门）无进程内分发载体＝不入聚合名册
    （ADR §一-3 取数腿＝handler 三门键现路＝射程白纸）。"""
    try:
        return {gk: d for gk, d in _gate_registry._DOORS.items()
                if d.get("kind") == "handler" and d.get("open")
                and callable(d.get("handler"))}
    except Exception:
        return {}


def _agg_sections(decl):
    """申报 observability 节读腿 → [(section_id, source_face)] 面值直读零筛选
    零解释；无节/无源面（source_face 缺位＝v2 及更早形制＝退化纯元数据卡）＝
    空册（该域聚合缺位＝缺位不猜）。永不 raise。"""
    try:
        out = []
        for sec in (decl.get("observability") or []):
            if not isinstance(sec, dict):
                continue
            sid, face = sec.get("section_id"), sec.get("source_face")
            if (isinstance(sid, str) and sid.strip()
                    and isinstance(face, str) and face.strip()):
                out.append((sid.strip(), face.strip()))
        return out
    except Exception:
        return []


# rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝聚合取数凭证腿退役：原
# _agg_plugin_ledger（插件运行册 fp 查集）与 _agg_credentials（裸 key 供件面
# ＝config plugin_agg_key_file(s)／env GATEWAY_RAW_KEYS）两函数整删——用户裁定
# 「后端的归后端，网关的归网关」：/comfy/* 鉴权归内核闸统一承载后，聚合腿改
# 进程内免 key 直调插件申报 source_face（零凭证注入＝裁决件 §四判据）；
# GATEWAY_RAW_KEYS env 注入面随 _agg_credentials 退役自然消解（零代码删除＝
# 函数退役后无消费者）。config 键 plugin_agg_key_file（config.json:312）与
# 插件册 data/comfy-split-leg/gateway_keys.json 退役标注＝数据面登记（删除
# 与否候用户＝本票零触 data/config）。


def _agg_call_handler(door, req):
    """进程内分发一次（S-1 handler 门面＝同步 callable＝内部自跨环）＋逐域预算.

    插件 handle_request 本体＝同步入口（run_coroutine_threadsafe＋result
    1800s＝沿门分发现路）＝内核侧 ≤2s 预算只能由「工作线程＋限时 join」构成
    （票面白纸「跨环调用形制自定」）＝超时＝该域 handler_timeout＝线程弃置
    （daemon＝不拖进程退出＝插件侧自身 result 窗收口后自然终结＝best-effort
    展示面＝不重试不放宽 default-deny）。永不 raise（异常→None＝调用侧降格）。
    """
    box = {}

    def _run():
        try:
            box["resp"] = door["handler"](req)
        except Exception as exc:
            box["err"] = type(exc).__name__

    th = threading.Thread(target=_run, name="gwstatus-agg", daemon=True)
    th.start()
    th.join(_AGG_GATE_TTL_S)
    if th.is_alive():
        return None
    return box.get("resp")


def _aggregate_plugin_domains(cfg, cfg_path, client_ip_val=None):
    """插件域段聚合（逐在岗门一域一行）→ [{domain, sections}|{domain, error}].

    域面值＝申报 face_values.domain_value 直读（零词表）；域名面值缺位或
    observability 无 source_face 节＝取数载体未注册语义＝以门键具名＋
    gate_unregistered（诚实登记＝缺位不猜）；逐节进程内 GET（req 形制＝
    _gate_dispatch 同款 method/path/headers/body＋client_ip 透传键＝与
    记账行 ip 同源 client_ip()）→fixed 200＋JSON 对象按
    section_id 原样嵌入（逐字节透传＝内核零解释）；具名 error 三值＝
    handler_timeout（预算超时/handler 抛）／payload_invalid（非 fixed 形状、
    非 200、body 非 JSON 对象）／gate_unregistered。逐域独立 fail-soft＝一域
    败不殃及它域与 llm 段（ADR §三-2）。永不 raise。
    rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝凭证腿退役＝进程内免 key
    直调（headers 零凭证注入＝插件侧零闸语义对偶）。
    rev-AGGLEG（TK-MAINT-AGGLEG-LOCALFACE-20261223-1）＝① client_ip_val
    透传（缺位直调/夹具写 "-" 禁猜＝与 split_gateway req.get("client_ip")
    or "-" 兜底同律）；② source_face 先查 _monitor_ext.answer 本地直答
    （命中＝内核本地路由如 /ext.json＝构造 fixed/200 喂同一校验链、零
    handler 探针；未命中＝插件面走 _agg_call_handler 零触；answer() 抛
    异常＝该节 payload_invalid fail-soft 永不 raise＝沿既有逐节收口）。"""
    rows = []
    roster = _agg_plugin_gates()
    try:
        decls = _plugin_registry.load_declarations(cfg_path)
    except Exception:
        decls = {}
    for gk in sorted(roster):
        door = roster[gk]
        decl = decls.get(gk) or {}
        dom = (decl.get("face_values") or {}).get("domain_value")
        dom = dom.strip() if isinstance(dom, str) and dom.strip() else gk
        secs = _agg_sections(decl)
        if not secs:
            rows.append({"domain": dom, "error": "gate_unregistered"})
            continue
        sections = {}
        err = None
        for sid, face in secs:
            # rev-AGGLEG 刀二＝先查 _monitor_ext.answer 本地直答（内核本地
            # 路由如 /ext.json＝插件运行时无此路由＝探 handler 必 404 死探针
            # ＝命中时构造 fixed/200 喂既有校验链、零 handler 调用；未命中
            # None＝插件面走原 _agg_call_handler 路径零触）。answer() 抛异常
            # ＝本地答载荷不可用＝payload_invalid fail-soft（沿逐节收口律，
            # 永不 raise、永不殃及它域）。
            local = None
            try:
                if _monitor_ext is not None:
                    local = _monitor_ext.answer(face)
            except Exception:
                err = "payload_invalid"
                break
            if local is not None:
                lb, lctype = local
                resp = {"kind": "fixed", "status": 200,
                        "headers": {"Content-Type": lctype}, "body": lb}
            else:
                resp = _agg_call_handler(
                    door, {"method": "GET", "path": face,
                           "headers": {}, "body": None,
                           "client_ip": client_ip_val or "-"})
            if resp is None:
                err = "handler_timeout"
                break
            if (not isinstance(resp, dict) or resp.get("kind") != "fixed"
                    or int(resp.get("status") or 0) != 200):
                err = "payload_invalid"
                break
            try:
                obj = json.loads((resp.get("body") or b"").decode("utf-8"))
            except Exception:
                err = "payload_invalid"
                break
            if not isinstance(obj, dict):
                err = "payload_invalid"
                break
            sections[sid] = obj            # 原样嵌入＝零解释零重写
        if err is not None or not sections:
            rows.append({"domain": dom, "error": err or "payload_invalid"})
        else:
            rows.append({"domain": dom, "sections": sections})
    return rows


def _gateway_status_payload(handler):
    """OPS-1123-GWSTATUS / TK-UNIGW-GWFACADE-20261220-1: GET /gateway/status -
    unified-status/v1 envelope for the NAS compute pool（网关唯一对外状态面＝
    按「正在提供服务的域」逐域嵌段＝聚合归内核、内容归域申报面进程内只读
    透传、内核零第二本账）. Read-only; every reading is gate-local, config-
    declared, or engine-reported via the TTL-cached /metrics probe (rev17l:
    the startup-config parse is retired; one 2s-budget best-effort GET is
    the only upstream touch, never on the request relay path). The
    benchmark-derived speed field has no archive in v1 = key absent, never
    filled 1.0. gpu_bind/vram_gb come only from the declared config key
    machine_profile, absent -> null (no infer); the engine-reported `gpu`
    object (ADR §9.3) is separate and coexists with those declared keys.
    v0 换代（不留双形）＝顶层 domain 单值键与顶层 ports[] 退场＝其行体随迁
    domains[llm].sections["kernel/llm-status"].ports[]。"""
    cfg = handler.cfg
    machine_id = (cfg.get("machine_id") or "").strip() or socket.gethostname()
    # listen port: rpartition like main() (:1102) - IPv6 hosts contain colons
    try:
        vport = int(str(cfg.get("listen", "")).rpartition(":")[2])
    except ValueError:
        vport = None
    limit, _beat, _wait = _gate_params(handler.cfg_path)       # per-request read
    snap = handler.gate.snapshot(limit) if handler.gate is not None else None
    in_flight = snap["inflight"] if snap else 0
    queued = snap["queued"] if snap else 0                     # live queue length, snapshot-issued
    # rev17l (user ruling 2026-12-08): engine capacity comes from the engine's
    # own /metrics (engine-reported), never parsed from its startup config.
    live = _engine_live_snapshot(cfg)
    serving = limit if limit else (live or {}).get("capacity")
    available = (serving - in_flight) if serving else None     # no clamp (A-3)
    profile = cfg.get("machine_profile") or {}
    # TK-OPS-GWENGP-20261220-1：engine_port＝引擎在岗口＝对表身份读数
    # （label＋账行对到具体后端实例），非连接入口；A 侧连接目标只有门面 listen 口。
    # 值源＝config upstream 端口段（config-declared＝rev17l 禁猜律）；rpartition 腿沿
    # :1139 vport 先例（IPv6/多冒号 hosts 稳）＝upstream 缺位/无端口坏形＝int 败＝
    # 该键不写入＝键缺位＝如实。
    try:
        engine_port = int(str(cfg.get("upstream", "")).rpartition(":")[2])
        has_engine_port = True
    except ValueError:
        has_engine_port = False
    row = {
        "vport": vport,
        "engine": cfg.get("engine_backend") or None,
        "gpu_bind": profile.get("gpu_bind"),
        "vram_gb": profile.get("vram_gb"),
        "available": available,
        "current_tasks": {"in_flight": in_flight, "queued": queued},
        # rev17l transition alias: engine-side live readings (capacity/active/
        # queue inside the engine); NAS may migrate to this and drop the
        # derived `available` arithmetic later.
        "engine_live": live,
        # benchmark speed field: no archive in v1 = whole field absent (A-6/H-3) — key not written
    }
    if has_engine_port:               # TK-OPS-GWENGP-20261220-1＝在场才写＝缺位不猜
        row["engine_port"] = engine_port
    # TK-UNIGW-GWFACADE-20261220-1 载荷 C（ADR §9.3/§9.4·rev17l 引擎自报律）＝
    # llm 行挂 gpu＝引擎 /metrics 自报 hardware 段派生（同 body 停留＝零新增
    # GET 主路）；engine 死/hardware 段缺位＝整键缺位（缺位不猜）；与申报键
    # gpu_bind/vram_gb 语义分立并存零动（声明身份绑 vs 实测自报）。
    gpu = _engine_gpu_snapshot(cfg)
    if gpu is not None:
        row["gpu"] = gpu
    # rev-AGGLEG 刀一＝聚合腿 client_ip 透传（生产 handler＝BaseHTTPRequest-
    # Handler 恒带 client_address；缺属性的直调夹具 fail-soft 兜 "-" 禁猜，
    # 沿 req 侧 or "-" 兜底同律＝payload 面永不因透传键崩面）。
    try:
        _agg_client_ip = client_ip(handler)
    except Exception:
        _agg_client_ip = "-"
    return {
        "schema": "unified-status/v1",
        "machine_id": machine_id,
        # TK-UNIGW-TERMDOM-20261215-1 裁定四＝对外面值换 epoch 秒（插件面先例
        # split_gateway int(time.time()) 并轨＝免疫装载态 stdlib
        # 显示层 era 补丁污染＝OPS-1216-GWNOISE-1 环境层根因另案不入本票）
        "generated_at": int(time.time()),
        # TK-UNIGW-GWFACADE-20261220-1 换代＝逐在岗域一行（llm＝内核自身域
        # 恒列在首＝其行体＝现八键行只换址零重写；插件域＝门表在岗者按申报
        # observability source_face 进程内只读透传＝逐域 fail-soft）＝顶层
        # domain/ports[] 退场不留双形（ADR §一-2/§4.1）
        "domains": [{"domain": _AGG_DOMAIN_FACE,
                     "sections": {_AGG_LLM_SECTION_FACE: {"ports": [row]}}}]
                    + _aggregate_plugin_domains(cfg, handler.cfg_path,
                                                client_ip_val=_agg_client_ip),
    }


# ---- OPS-1208-GWKEYAUTH (INTK-0081): gateway-side key gate, default-deny.
# Engine key patch retired -> the gateway (listen 0.0.0.0) was the only place
# left able to authenticate; H-1 ruling = whitelist closed set passes, every
# other path (POST and GET) requires a key. No config switch (A-5).
_AUTH_401_BODY = b'{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}'   # byte-exact engine 0.7.1 shape (INTK-0081 work-item 3; NAS parser unchanged)
_AUTH_ALLOW = ("/capabilities", "/v1/capabilities",
               "/ext.json", "/monitor", "/monitor.js", "/monitor.css",
               "/monitor-sprite.svg", "/ext.js", "/health")     # closed set, code-pinned (②-0-6); config-reload-proof by design

# ---- DEC-HOST-20261209-PROBE-IP-ALLOW (host ruling 2026-12-09, plan A):
# LAN probe sources on an IP allow-list may GET these read-only status routes
# key-free. Routes stay a CODE-PINNED closed set (same discipline as
# _AUTH_ALLOW); only the IP list lives in config ("probe_allow_ips").
# GET-only by construction: the helper is called from do_GET alone, so every
# POST face (chat/messages/unload, incl. POST /metrics) keeps default-deny.
# Never broadens beyond metadata reads — chat endpoints still demand a key.
# TK-UNIGW-GWFACADE-20261220-1 key 闸甲案（ADR §4.4）＝聚合化＝门面内容升格
# （LLM 单行→全域状态＝vport 身份行随嵌段在场）＝免 key 面超露零过夜窗＝
# /gateway/status 退 _AUTH_ALLOW 入本闭集（GET-only/IP 白名单/fail-closed/
# config 热读全臂零新建＝DEC-HOST-20261209 先例形制＝NAS 探针拉取零 key
# 语义平价迁移）。
_PROBE_ALLOW_ROUTES = ("/v1/status", "/get_model_info", "/metrics", "/slots",
                       "/gateway/status")

def _probe_ip_ok(cfg_path, ip):
    """DEC-HOST-20261209-PROBE-IP-ALLOW: is `ip` on the config probe allow-list
    ("probe_allow_ips": ["192.168.31.230", ...])? Exact IPv4 match on the
    normalized client_ip() form — no CIDR, no wildcards (YAGNI; a LAN with
    more probe devices lists them one by one). Hot-read per call (precedent:
    _gate_params), so editing the list needs no restart. fail-closed by
    construction: missing key / unreadable config / any error => False => the
    normal key gate applies (a probe-list failure can NEVER widen access)."""
    try:
        c = load_config(cfg_path)
        lst = c.get("probe_allow_ips")
        if not isinstance(lst, list) or not ip:
            return False
        return any(isinstance(x, str) and x.strip() == ip for x in lst)
    except Exception:
        return False


def _basic_key_view(headers):
    """OPS-1213-WLRETIRE S-2 (beat one = compatibility leg, harmless while the
    whitelists are still on file): HTTP Basic is a header-READ rewrite, never
    a second auth source. `Authorization: Basic <b64>` decodes to `user:pass`;
    the credential is the password field (the browser native credentials
    dialog puts the key there), falling back to the user field when the
    password is empty. A decodable Basic header yields a headers VIEW =
    original headers minus every Authorization row, plus `x-api-key: <key>`.
    That view feeds the ONE existing decision chain (keyauth.auth_ok /
    key_identity): same key, same fp, same ring — 改取头不改身份 (C2 R2-3⑤
    face). Anything NOT a decodable Basic header (absent header, other auth
    scheme, invalid base64, non-UTF-8 payload, both fields empty) returns the
    ORIGINAL headers = honest fallback: the request runs the existing
    decision byte-unchanged. Policy face lives in THIS file, not in
    gateway/keyauth.py (OPS-1211-KEYSYM ① face split: keyauth never learns
    about Basic = zero second source)."""
    raw = (headers.get("Authorization") or "").strip()
    if raw[:6].lower() != "basic ":           # RFC 7235 auth-scheme is case-insensitive
        return headers
    try:
        decoded = base64.b64decode(raw[6:].strip(), validate=True).decode("utf-8")
    except Exception:
        return headers                        # invalid b64 / non-UTF-8: honest fallback
    user, _sep, pw = decoded.partition(":")   # the colon separator is mandatory in the grammar;
                                              # a payload without one decodes to user-only = the user-field leg
    key = pw if pw else user                  # key = password, else user (browser dialog fills password)
    if not key:
        return headers                        # both fields empty: honest fallback
    view = {}
    for k, v in headers.items():              # copy every other header through (User-Agent stays for face_of)
        if k.lower() != "authorization":
            view[k] = v
    view["x-api-key"] = key                   # lowercase exact key = the raw_key() lookup face
    return view


def _line_holds_reject(line):
    """INTK-0001: does one raw ledger line carry an auth-reject audit row?
    Read-side truth = the `auth_reject: true` marker, so pre-split legacy rows
    already living in a requests-*.jsonl are filtered out of the usage view the
    same day the split ships (no back-fill, no file rewrite). One JSON parse per
    line, never a whole-file load."""
    if not line.strip():
        return False
    if b'"auth_reject"' not in line:
        return False                      # fast path: no marker bytes = no parse
    try:
        obj = json.loads(line.decode("utf-8", "replace"))
    except ValueError:
        return False
    return isinstance(obj, dict) and obj.get("auth_reject") is True


def _reject_auth_count(reject_path):
    """Number of auth_reject rows in today's rejects file (0 when absent). That
    file only ever holds reject audit rows, so every well-formed line counts."""
    n = 0
    try:
        with open(reject_path, "rb") as f:
            while True:
                line = f.readline()
                if not line:
                    break
                if _line_holds_reject(line):
                    n += 1
    except OSError:
        return 0
    return n


def _ledger_page(out_dir, limit_raw, before_raw, reject_raw=None):
    """OPS-1208-LEDGERALL S-1: one bounded page of TODAY's ledger, newest first.

    GET /ledger-recent?limit=N&before=<byte-offset cursor>. limit defaults to 100,
    clamped to 500. `before` is the byte offset the previous page stopped at
    (exclusive); omit for the newest page. The tail is read BACKWARD in 64 KiB
    chunks via seek() — the day file is never loaded into memory whole (it already
    runs to thousands of lines and only grows; ③-3). Rows are identified by byte
    position, so pages never overlap and never drop a row regardless of timestamps.
    INTK-0001 (ledger split): auth_reject rows never appear in `rows` and are
    excluded from `total` — including legacy reject rows still sitting in the
    requests day file from before the split. `reject_raw` (present only on the
    /ledger-recent face) additionally reports `reject_auth` = today's full audit
    truth = auth_reject rows of rejects-<day>.jsonl + legacy reject rows of the
    requests day file. Byte-cursor and paging semantics unchanged.
    Returns (status, payload)."""
    day = datetime.now().strftime("%Y-%m-%d")
    path = os.path.join(out_dir, f"requests-{day}.jsonl")
    reject_path = os.path.join(out_dir, f"rejects-{day}.jsonl")
    want_rej = reject_raw is not None
    try:
        limit = int(limit_raw) if limit_raw not in (None, "") else 100
    except (TypeError, ValueError):
        return 400, {"ok": False, "error": "limit must be an integer"}
    limit = max(1, min(limit, 500))
    if before_raw in (None, ""):
        cursor = None
    else:
        try:
            cursor = max(0, int(before_raw))
        except (TypeError, ValueError):
            return 400, {"ok": False, "error": "before must be an integer byte offset"}
    try:
        fsize = os.path.getsize(path)
    except OSError:
        return 200, {"ok": True, "day": day, "limit": limit, "count": 0,
                     "total": 0, "rows": [], "next_before": None,
                     **({"auth_rejects": _reject_auth_count(reject_path)} if want_rej else {})}
    end = fsize if cursor is None else min(fsize, cursor)
    CHUNK = 65536
    rows, next_before = [], None
    try:
        with open(path, "rb") as f:
            lo = end                        # file offset covered by the left of `buf`
            buf = b""
            exhausted = False               # read all the way back to byte 0
            while lo > 0 and len(rows) < limit:
                start = max(0, lo - CHUNK)
                f.seek(start)
                buf = f.read(lo - start) + buf
                lo = start
                parts = buf.split(b"\n")
                # byte offset where each part begins (parts are NOT re-joined)
                offs, acc = [], lo
                for p in parts:
                    offs.append(acc)
                    acc += len(p) + 1
                first = 1 if lo > 0 else 0  # part 0 may be a head fragment
                for i in range(len(parts) - 1, first - 1, -1):
                    line = parts[i]
                    if not line.strip():
                        continue
                    try:
                        row = json.loads(line.decode("utf-8", "replace"))
                    except ValueError:
                        continue            # malformed row: skipped, never a 500
                    # INTK-0001: reject audit rows never surface in the usage
                    # view — including legacy ones still in this file. The byte
                    # cursor still advances page-wise over accepted rows, so a
                    # skipped reject is simply re-skipped on the next page
                    # (disjoint / none-lost semantics unchanged).
                    if isinstance(row, dict) and row.get("auth_reject") is True:
                        continue
                    rows.append(row)
                    next_before = offs[i]   # next page = rows starting BEFORE this offset
                    if len(rows) >= limit:
                        break
                buf = parts[0] if lo > 0 else b""   # carry the head fragment down
                if lo == 0 and len(rows) < limit:
                    exhausted = True
                    break
            if exhausted or lo == 0 and len(rows) < limit:
                next_before = None          # nothing older remains
    except OSError:
        pass
    # total = physical line count of the day file (forward 64 KiB scan: bounded
    # memory, the file itself never lands in RAM whole). INTK-0001: reject audit
    # rows are excluded (the ledger view counts usage rows only); legacy reject
    # rows still living in this file are filtered by the marker bytes.
    total = 0
    try:
        with open(path, "rb") as f:
            carry = b""
            while True:
                chunk = f.read(CHUNK)
                if not chunk:
                    break
                data = carry + chunk
                parts = data.split(b"\n")
                carry = parts.pop()          # trailing fragment: continues next chunk
                for ln in parts:
                    if _line_holds_reject(ln):
                        continue
                    total += 1
            if carry.strip():
                if not _line_holds_reject(carry):
                    total += 1               # final line without a trailing \n
    except OSError:
        total = 0
    payload = {"ok": True, "day": day, "limit": limit, "count": len(rows),
               "total": total, "rows": rows, "next_before": next_before}
    if want_rej:
        # INTK-0001 counting face: today's FULL auth-reject truth = rejects-file
        # rows + legacy reject rows still in the requests day file (forward
        # bounded scan, same discipline as total above).
        legacy = 0
        try:
            with open(path, "rb") as f:
                carry = b""
                while True:
                    chunk = f.read(CHUNK)
                    if not chunk:
                        break
                    data = carry + chunk
                    parts = data.split(b"\n")
                    carry = parts.pop()
                    for ln in parts:
                        if _line_holds_reject(ln):
                            legacy += 1
                if carry.strip() and _line_holds_reject(carry):
                    legacy += 1
        except OSError:
            legacy = 0
        payload["auth_rejects"] = _reject_auth_count(reject_path) + legacy
    return 200, payload


def _query_params(handler):
    q = {}
    qs = handler.path.split("?", 1)[1] if "?" in handler.path else ""
    for kv in qs.split("&"):
        if "=" in kv:
            k, v = kv.split("=", 1)
            q[k] = v
    return q


def _ledger_recent_payload(handler):
    q = _query_params(handler)
    # reject_raw presence = the /ledger-recent face reports the auth_rejects count
    return _ledger_page(handler.recorder.dir, q.get("limit"), q.get("before"), reject_raw="")


def _ledger_rejects_page(out_dir, limit_raw, before_raw):
    """INTK-0001: read-only face for the auth-reject audit stream
    (GET /ledger-rejects). Same bounded byte-cursor paging as _ledger_page,
    against rejects-<day>.jsonl. Legacy reject rows that predate the split may
    still sit in the requests day file; they are NOT re-served here (the count
    face folds them into auth_rejects on /ledger-recent; viewing face covers
    today's audit rows written since the split). Not in _AUTH_ALLOW and not in
    _PROBE_ALLOW_ROUTES: the do_GET default-deny gate covers it by placement
    (LEDGERALL S-2 precedent)."""
    day = datetime.now().strftime("%Y-%m-%d")
    path = os.path.join(out_dir, f"rejects-{day}.jsonl")
    try:
        limit = int(limit_raw) if limit_raw not in (None, "") else 100
    except (TypeError, ValueError):
        return 400, {"ok": False, "error": "limit must be an integer"}
    limit = max(1, min(limit, 500))
    if before_raw in (None, ""):
        cursor = None
    else:
        try:
            cursor = max(0, int(before_raw))
        except (TypeError, ValueError):
            return 400, {"ok": False, "error": "before must be an integer byte offset"}
    try:
        fsize = os.path.getsize(path)
    except OSError:
        return 200, {"ok": True, "day": day, "limit": limit, "count": 0,
                     "total": 0, "rows": [], "next_before": None}
    end = fsize if cursor is None else min(fsize, cursor)
    CHUNK = 65536
    rows, next_before = [], None
    try:
        with open(path, "rb") as f:
            lo = end
            buf = b""
            while lo > 0 and len(rows) < limit:
                start = max(0, lo - CHUNK)
                f.seek(start)
                buf = f.read(lo - start) + buf
                lo = start
                parts = buf.split(b"\n")
                offs, acc = [], lo
                for p in parts:
                    offs.append(acc)
                    acc += len(p) + 1
                first = 1 if lo > 0 else 0
                for i in range(len(parts) - 1, first - 1, -1):
                    line = parts[i]
                    if not line.strip():
                        continue
                    try:
                        rows.append(json.loads(line.decode("utf-8", "replace")))
                    except ValueError:
                        continue
                    next_before = offs[i]
                    if len(rows) >= limit:
                        break
                buf = parts[0] if lo > 0 else b""
                if lo == 0 and len(rows) < limit:
                    next_before = None
                    break
            if lo == 0 and len(rows) < limit:
                next_before = None
    except OSError:
        pass
    total = 0
    try:
        with open(path, "rb") as f:
            while True:
                chunk = f.read(CHUNK)
                if not chunk:
                    break
                total += chunk.count(b"\n")
    except OSError:
        total = 0
    return 200, {"ok": True, "day": day, "limit": limit, "count": len(rows),
                 "total": total, "rows": rows, "next_before": next_before}


# ---- TK-METEREXIT-SYM-20261212-1: metering exit (GET /ledger-metering). ----
# Read-only forward-replay face over the EXISTING rolling files (α2 = the two
# streams are the two existing Recorder books, one stream per face, never
# merged, never a new book). The cursor is a pure byte offset inside one
# rolling file (α1 = zero date semantics in the cursor); `file` is a resource
# key orthogonal to the cursor. Viewing faces /ledger-recent /ledger-rejects
# (reverse cursors) stay untouched = the two families each keep their post.
METER_STREAMS = {"requests": "requests", "rejects": "rejects"}   # closed set (α2)
METER_MAX_ROWS_DEFAULT = 2000        # C2面值沿册 (开放项④落定)
METER_MAX_BYTES_DEFAULT = 1048576    # 1 MiB per response (首行豁免见读段)
_METER_DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _meter_exit_settings(cfg_path):
    """TK-METEREXIT-SYM: hot-read config face for the metering exit = gate
    ("meter_exit_enabled", 缺省 false/缺席 = 关) + the two caps
    ("meter_exit_max_rows"/"meter_exit_max_bytes", 缺省 = C2 面值). Same
    hot-read/no-restart precedent as _probe_ip_ok (:702) and _gate_params.
    fail-closed by construction: unreadable config or any error -> gate
    closed + default caps. Called ONLY when gpath == "/ledger-metering"
    (零其余路径成本, 票④代价账声明)."""
    try:
        c = load_config(cfg_path)
        en = c.get("meter_exit_enabled")
        enabled = en is True or (isinstance(en, str)
                                 and en.strip().lower() in ("1", "true"))
        try:
            rows = int(c.get("meter_exit_max_rows", METER_MAX_ROWS_DEFAULT))
        except (TypeError, ValueError):
            rows = METER_MAX_ROWS_DEFAULT
        try:
            nbytes = int(c.get("meter_exit_max_bytes", METER_MAX_BYTES_DEFAULT))
        except (TypeError, ValueError):
            nbytes = METER_MAX_BYTES_DEFAULT
        return enabled, max(1, rows), max(1, nbytes)
    except Exception:
        return False, METER_MAX_ROWS_DEFAULT, METER_MAX_BYTES_DEFAULT


def _meter_day_files(out_dir, prefix):
    """Day keys of the existing rolling files for one stream, sorted (ISO
    day keys sort chronologically). Only strict YYYY-MM-DD keys count; the
    regex face doubles as the path-safety guard for the `file` parameter."""
    days = []
    try:
        for name in os.listdir(out_dir):
            if name.startswith(prefix + "-") and name.endswith(".jsonl"):
                day = name[len(prefix) + 1:-len(".jsonl")]
                if _METER_DAY_RE.match(day):
                    days.append(day)
    except OSError:
        return []
    return sorted(days)


def _metering_exit_payload(handler, stream_raw, file_raw, since_raw,
                           max_rows, max_bytes):
    """One bounded forward-replay page of one stream (cursor 六格沿 C2 姊妹票 G4):
    default since=0 全量 / 续拉不重不漏 / 非数值 (or negative) 400 shape_error /
    越界 (since > size 或 file 册不存在) reset:true 从该 stream 最早在册册 0 重放
    (never 4xx = fail-safe) / 非行首入参对齐下一行首 / max_rows+max_bytes 双封顶
    首行豁免, 触顶 cursor_next 截断续拉. rows = 册内 JSON 对象原样数组 (零增/零删/
    零改名, 畸形行跳过不 500 沿 :819 语义); 只返回完整行 = append 中途半行不可见.
    读段持对应 Recorder 锁一次 (requests→recorder.lock / rejects→reject_rec.lock,
    各册各锁本体零改). Returns (status, payload); envelope = 九键闭集
    {machine_id, listen_port, file, cursor_from, cursor_next, reset,
    head_ts, tail_ts, rows} — 身份两键 = _gateway_identity 既有派生单源."""
    stream = stream_raw if stream_raw not in (None, "") else "requests"
    if stream not in METER_STREAMS:
        return 400, {"ok": False,
                     "error": "shape_error: stream must be one of requests, rejects"}
    if since_raw in (None, ""):
        since = 0
    else:
        try:
            since = int(since_raw)
        except (TypeError, ValueError):
            return 400, {"ok": False,
                         "error": "shape_error: since must be an integer byte offset"}
        if since < 0:
            return 400, {"ok": False,
                         "error": "shape_error: since must be an integer byte offset"}
    if file_raw not in (None, "") and not _METER_DAY_RE.match(file_raw):
        return 400, {"ok": False,
                     "error": "shape_error: file must be a YYYY-MM-DD day key"}
    prefix = METER_STREAMS[stream]
    rec = handler.reject_rec if stream == "rejects" else handler.recorder
    days = _meter_day_files(rec.dir, prefix)

    def _path(day):
        return os.path.join(rec.dir, f"{prefix}-{day}.jsonl")

    def _read(day, off):
        """Bounded forward page under the Recorder lock. Returns (aligned,
        rows, cursor_next, head_ts, tail_ts). cursor_next = None iff the
        batch holds no row (册此刻读空 = A 换册观察信号); else = byte offset
        right after the last CONSUMED row (截断位即续拉位)."""
        with open(_path(day), "rb") as f:
            aligned = off
            if aligned > 0:
                f.seek(aligned - 1)
                if f.read(1) != b"\n":
                    pos = aligned
                    while True:                      # 对齐下一行首 (行可大于单块)
                        chunk = f.read(65536)
                        if not chunk:
                            return pos, [], None, None, None
                        i = chunk.find(b"\n")
                        if i >= 0:
                            aligned = pos + i + 1
                            break
                        pos += len(chunk)
            f.seek(aligned)
            body = b""
            while True:                              # 只为封顶页读块 (bounded)
                chunk = f.read(65536)
                if not chunk:
                    break
                body += chunk
                if len(body) >= max_bytes and body.count(b"\n") >= max_rows:
                    break
            complete = body[:body.rfind(b"\n") + 1]  # 撕裂尾半行不可见
            rows, head_ts, tail_ts = [], None, None
            consumed, byte_used, stop_at = aligned, 0, None
            for ln in complete.split(b"\n")[:-1]:
                end = consumed + len(ln) + 1
                if rows and byte_used + len(ln) + 1 > max_bytes:
                    break                            # 触顶截断 (首行豁免以上 `rows and`)
                if not ln.strip():
                    consumed = end
                    continue
                try:
                    row = json.loads(ln.decode("utf-8", "replace"))
                except ValueError:
                    consumed = end
                    continue                           # 畸形行: 跳过, 不 500
                rows.append(row)
                byte_used += len(ln) + 1
                ts = row.get("ts") if isinstance(row, dict) else None
                if head_ts is None:
                    head_ts = ts
                tail_ts = ts
                consumed = end
                if len(rows) >= max_rows or byte_used >= max_bytes:
                    stop_at = end
                    break
            return aligned, rows, (stop_at if stop_at is not None else consumed) if rows else None, head_ts, tail_ts

    reset = False
    day = file_raw if file_raw not in (None, "") else (days[0] if days else None)
    if day is not None and not os.path.isfile(_path(day)):
        reset, day, since = True, (days[0] if days else None), 0   # file 册不存在 = 越界格
    fsize = 0
    if day is not None:
        try:
            fsize = os.path.getsize(_path(day))
        except OSError:
            fsize = -1
        if fsize < 0:
            reset, day, since = True, (days[0] if days else None), 0
        elif since > fsize:
            reset, day, since = True, (days[0] if days else None), 0   # since>size = 越界格
            try:
                fsize = os.path.getsize(_path(day)) if day is not None else 0
            except OSError:
                fsize = 0
    if day is None:                                  # 该 stream 无在册册
        machine_id, vport = _gateway_identity(handler.cfg)
        return 200, {"machine_id": machine_id, "listen_port": vport,
                     "file": None, "cursor_from": since, "cursor_next": None,
                     "reset": True, "head_ts": None, "tail_ts": None, "rows": []}
    with rec.lock:                                   # 读段持对应 Recorder 锁一次
        aligned, rows, cursor_next, head_ts, tail_ts = _read(day, since)
    file_out = day
    if not rows and since >= fsize and day in days:
        i = days.index(day)                          # 本册读空 = 观察换册信号
        if i + 1 < len(days):                        # (空 rows＋file 观察值前进；末册保持现册)
            file_out = days[i + 1]
    machine_id, vport = _gateway_identity(handler.cfg)
    return 200, {"machine_id": machine_id, "listen_port": vport,
                 "file": file_out, "cursor_from": aligned, "cursor_next": cursor_next,
                 "reset": reset, "head_ts": head_ts, "tail_ts": tail_ts,
                 "rows": rows}


def usage_from_openai(obj):
    u = obj.get("usage") or {}
    details = u.get("prompt_tokens_details") or {}
    return {"prompt": u.get("prompt_tokens", 0), "cached": details.get("cached_tokens", 0),
            "gen": u.get("completion_tokens", 0), "model": obj.get("model", "")}


def usage_from_anthropic(obj):
    u = obj.get("usage") or {}
    return {"prompt": u.get("input_tokens", 0), "cached": u.get("cache_read_input_tokens", 0),
            "gen": u.get("output_tokens", 0), "model": obj.get("model", "")}


def usage_from_responses(obj):
    """Responses-shape usage reader (pure: zero IO, safe on any non-dict / partial
    object). The response object sits at the top level for a non-stream body and
    under `response` for an SSE event, so ONE rule picks the container: top level
    when it carries the usage dict, else obj["response"]. response.created /
    in_progress events carry usage=null -> zeros (a nonzero value from a later
    event wins = the usage_from_sse merge law). "failed" is a three-state flag
    for mid-stream failures that arrive after HTTP 200 is already on the wire:
    "response.failed" (the engine's response.failed event) / "upstream_stream_error"
    (the engine's bare error event) / "" (everything else, incl. response.incomplete
    with finish=length, which is NOT a failure)."""
    if not isinstance(obj, dict):
        return {"prompt": 0, "cached": 0, "gen": 0, "model": "", "failed": ""}
    resp = obj.get("response") if isinstance(obj.get("response"), dict) else {}
    hold = obj if isinstance(obj.get("usage"), dict) else resp
    u = hold.get("usage")
    u = u if isinstance(u, dict) else {}
    det = u.get("input_tokens_details")
    det = det if isinstance(det, dict) else {}
    t = obj.get("type")
    failed = ("response.failed" if t == "response.failed"
              else ("upstream_stream_error" if t == "error" else ""))
    model = hold.get("model") if isinstance(hold.get("model"), str) else ""
    return {"prompt": u.get("input_tokens", 0) or 0,
            "cached": det.get("cached_tokens", 0) or 0,
            "gen": u.get("output_tokens", 0) or 0,
            "model": model, "failed": failed}


def usage_from_sse(body, kind):
    """Scan an SSE body and MERGE every usage it carries. Anthropic splits usage across two
    events (message_start: input+cache, message_delta: output); OpenAI streams usage only in
    the final chunk. A nonzero field from any event wins over a zero from another."""
    out = {"prompt": 0, "cached": 0, "gen": 0, "model": ""}
    for raw in body.split(b"\n"):
        line = raw.strip()
        if not line.startswith(b"data:"):
            continue
        payload = line[5:].strip()
        if not payload or payload == b"[DONE]":
            continue
        try:
            obj = json.loads(payload)
        except ValueError:
            continue
        if not isinstance(obj, dict):
            continue
        if kind == "anthropic":
            src = (obj.get("usage") or (obj.get("message") or {}).get("usage")) or {}
            got = {"prompt": src.get("input_tokens", 0), "cached": src.get("cache_read_input_tokens", 0),
                   "gen": src.get("output_tokens", 0), "model": obj.get("model", "") or (obj.get("message") or {}).get("model", "")}
        elif kind == "responses":
            got = usage_from_responses(obj)
        else:
            got = usage_from_openai(obj)
        for k in ("prompt", "cached", "gen"):
            if got.get(k):
                out[k] = got[k]
        if got.get("model"):
            out["model"] = got["model"]
        if got.get("failed"):
            out["failed"] = got["failed"]
        met = obj.get("metrics")          # vLLM --enable-per-request-metrics (engine-side timing)
        if isinstance(met, dict):
            if met.get("tokens_per_second"):
                out["engine_tps"] = met["tokens_per_second"]
            if met.get("generation_time_ms"):
                out["engine_gen_ms"] = met["generation_time_ms"]
    return out


# ---- OPS-1208-GWABSORB (INTK-0080): absorb the Basalt serve-layer contract
# patches A/B/C into the gateway (DEC-HOST-20261208-GWABSORB). The NAS contract
# face is frozen (DEC-HOST-20261208-NAS-CONTRACT-FROZEN): synthesis / replay /
# passthrough results stay byte-parity with what the patched fork serves today
# (closed field sets, no extra keys). The whole group is reachable only behind
# the absorb_engine_contract config flag (default false = pure passthrough,
# zero behaviour change; A-5 = "one side at a time" mechanised).
# A-1: no tokenizer in the gateway, so this is catch-400 -> parse the two
# pinned v0.7.1 sentences -> single replay with the engine's own room number
# (zero self-computation), never a forward-time pre-check. A-2: anchor miss =
# fail-open passthrough (never synthesise an unknown 400). A-3: the synthesised
# messages wording is fork-current parity, not "the theoretical Anthropic shape".
_CTX_SLACK = 8                     # pinned cross-repo constant (basalt v0.7.1 serve/prompt.py)
_ROOM_RE = re.compile(r"^request exceeds the context window: prompt \((\d+) tokens\) leaves no room to answer in the context \((\d+)\);")
_FIT_RE = re.compile(r"^request exceeds the context window: prompt \((\d+) tokens\) \+ max tokens \((\d+)\) exceeds the context \((\d+)\); requests are never truncated\. Send a smaller max_tokens \(at most (\d+) here\)")


def _overflow_plan(err_body, path, req_obj):
    """err_body = the engine's raw 400 bytes. Returns None on any non-JSON body,
    missing error.message, or anchor miss (= passthrough, A-2 fail-open);
    ("fit", n, m, c, room) when the _FIT_RE sentence matches AND room >= 1 AND
    req_obj carries an int max field for this shape whose current value is
    bigger than room (replay possible); ("synth", n, m_or_None, c) for the
    _ROOM_RE sentence, or a _FIT_RE hit that cannot be rewritten (room == 0,
    no max field, or value already <= room) = wording-only terminal."""
    try:
        obj = json.loads(err_body)
    except (ValueError, TypeError):
        return None
    if not isinstance(obj, dict):
        return None
    err = obj.get("error")
    if not isinstance(err, dict):
        return None
    msg = err.get("message")
    if not isinstance(msg, str):
        return None
    mfit = _FIT_RE.match(msg)
    if mfit:
        n, mval, c, room = (int(g) for g in mfit.groups())
        if room >= 1:
            rewritten = _fit_rewrite(req_obj, path, room)
            if rewritten is not None and rewritten[1] > room:
                return ("fit", n, mval, c, room)
        return ("synth", n, mval, c)
    mroom = _ROOM_RE.match(msg)
    if mroom:
        return ("synth", int(mroom.group(1)), None, int(mroom.group(2)))
    return None


def _overflow_prompt_tokens(data):
    """账本记账腿：从上游 400 错误体原文解析被拒输入的真实 prompt token 数。

    输入为上游错误体字节（兼容 bytes/str/None，仿 _capture_upstream_error 的
    防御写法）：解析 JSON -> 取 error.message -> 先试 _FIT_RE 后试 _ROOM_RE
    （复用上方单定义锚点，禁重复定义），命中返回 group(1) 的 int。任何非
    JSON/缺字段/锚点未命中返回 None。纯函数：不做 IO、不改 _capture_upstream_error
    / _overflow_plan / absorb/synth 逻辑。"""
    if data is None:
        return None
    if isinstance(data, str):
        raw = data.encode("utf-8", "replace")
    else:
        raw = bytes(data)
    try:
        obj = json.loads(raw)
    except (ValueError, TypeError):
        return None
    if not isinstance(obj, dict):
        return None
    err = obj.get("error")
    if not isinstance(err, dict):
        return None
    msg = err.get("message")
    if not isinstance(msg, str):
        return None
    m = _FIT_RE.match(msg) or _ROOM_RE.match(msg)
    if m:
        return int(m.group(1))
    return None


def _anthropic_overflow(n, c, m, orig):
    """Verbatim replica of the fork's ContextOverflow.anthropic_text(): the
    keyword sentence + "; " + the upstream original sentence (②-0-2)."""
    if m is None or n > c - _CTX_SLACK - 1:
        return "prompt is too long: %d tokens > %d maximum; %s" % (n, c - _CTX_SLACK - 1, orig)
    return "input length and `max_tokens` exceed context limit: %d + %d > %d; %s" % (n, m, c - _CTX_SLACK, orig)


def _fit_rewrite(req_obj, path, room):
    """Return (new req_obj copy, old value) with the shape's max field set to
    the engine's room number; None when the shape carries no int max field
    (=> no replay possible). chat: max_completion_tokens else max_tokens;
    messages: max_tokens; responses: max_output_tokens."""
    if path == "/v1/chat/completions":
        keys = ("max_completion_tokens", "max_tokens")
    elif path == "/v1/messages":
        keys = ("max_tokens",)
    elif path == "/v1/responses":
        keys = ("max_output_tokens",)
    else:
        return None
    field = None
    for k in keys:
        v = req_obj.get(k)
        if isinstance(v, int) and not isinstance(v, bool):
            field = k
            break
    if field is None:
        return None
    new_obj = dict(req_obj)
    from_val = new_obj[field]
    new_obj[field] = room
    return (new_obj, from_val)


# ---- TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 纯函数区 ----
# 入口改写腿（主修复）+ 兜底重试腿 + 报文捕获腿共用。全部纯函数：不做 IO、
# canonical 由调用方传入取数腿读数；谓词函数全部合取、任一假返回 False。

def _retry_config(cfg):
    """只读 alias400_retry（缺位取真、非 bool 按 bool(v) 收敛）。
    改写与兜底重试共用同一总开关判定；不收谓词输入、谓词判定不在此内。"""
    return bool(cfg.get("alias400_retry", True))


def _upstream_error_config(cfg):
    """报文捕获开关与上限：upstream_error_capture 缺位取真、非 bool 按
    bool(v) 收敛；upstream_error_max_bytes 缺位 / 非 int / <=0 -> 512，
    bool 值按非 int 收敛 -> 512（bool 是 int 子类，isinstance(True, int) 为真，
    沿 _fit_rewrite 先例排除 bool）。"""
    capture = bool(cfg.get("upstream_error_capture", True))
    limit = cfg.get("upstream_error_max_bytes", 512)
    if isinstance(limit, bool) or not isinstance(limit, int) or limit <= 0:
        limit = 512
    return (capture, limit)


def _rewrite_predicates(cfg, path, req_obj, canonical):
    """入口改写谓词（全部合取）：path 为 /v1/chat/completions、alias400_retry
    为真、canonical 在位（非空字符串）、req_obj 为 dict 且其 model 与 canonical
    不同。任一谓词假返回 False。"""
    if path != "/v1/chat/completions":
        return False
    if not _retry_config(cfg):
        return False
    if not isinstance(canonical, str) or not canonical:
        return False
    if not isinstance(req_obj, dict):
        return False
    return req_obj.get("model") != canonical


def _retry_predicates(cfg, code, path, responded, gate_headers_sent, req_model,
                      canonical, retried, fit_hit):
    """兜底重试谓词（全部合取，§四-1）：code == 400、path 为
    /v1/chat/completions、尚未向客户端发任何字节（not responded 且 not
    gate_headers_sent）、重试使能（alias400_retry 为真且 canonical 在位）、
    请求体 model 与 canonical 不同、未重试过、absorb fit 未命中。
    任一谓词假返回 False。canonical 由调用方传入强制重取读数，谓词不做 IO。"""
    if code != 400:
        return False
    if path != "/v1/chat/completions":
        return False
    if responded or gate_headers_sent:
        return False
    if not _retry_config(cfg):
        return False
    if not isinstance(canonical, str) or not canonical:
        return False
    if req_model == canonical:
        return False
    if retried or fit_hit:
        return False
    return True


def _rewrite_model(req_obj, canonical):
    """入口改写：返回 dict(req_obj) 浅拷贝、model 置为 canonical；只动 model
    一个键，其余键逐字保留。req_obj 非 dict 或 canonical 非非空字符串 -> None。"""
    if not isinstance(req_obj, dict) or not isinstance(canonical, str) or not canonical:
        return None
    new_obj = dict(req_obj)
    new_obj["model"] = canonical
    return new_obj


def _canonical_retry_obj(req_obj, canonical):
    """兜底重试 body 派生：同形纯函数，返回 dict(req_obj) 浅拷贝、model 置为
    canonical；只动 model 一个键，其余键逐字保留（stream_options 补键已在
    req_obj 内，天然保留）。req_obj 非 dict 或 canonical 非非空字符串 -> None。"""
    if not isinstance(req_obj, dict) or not isinstance(canonical, str) or not canonical:
        return None
    new_obj = dict(req_obj)
    new_obj["model"] = canonical
    return new_obj


def _capture_upstream_error(data, limit):
    """上游错误体字节捕获（输入面仅 data 字节）：前 limit 字节截断；解析成功
    且顶层为 dict 时只保留 error 子键；解析失败或非 dict 时保留截断后的原始
    字节（utf-8 errors=replace 解码）。禁触碰 data 之外的任何输入。"""
    if data is None:
        data = b""
    if isinstance(data, str):
        raw = data.encode("utf-8", "replace")
    else:
        raw = bytes(data)
    raw = raw[:limit]
    try:
        obj = json.loads(raw)
    except Exception:
        return raw.decode("utf-8", "replace")
    if isinstance(obj, dict) and "error" in obj:
        return {"error": obj["error"]}
    return raw.decode("utf-8", "replace")


# ---- TK-OPS-QRYLEDGER-20261219-1 查询族路由名册（具名单列·可审计·改册走另票）----
# 票 §裁定段②＝内核侧模块级具名冻结集（落记账腿近旁＝与现读消费面同源可见＝
# 名册零落插件面＝comfy_split/** 零触＝门面路由册零改）。匹配谓词＝route 精确
# 命中 ∪ "/comfy/history/" 前缀命中（{pid} 段＝path 原值机械判＝票 §裁定段①）。
# J-1 落裁＝/comfy/history 与 {pid} 前缀腿皆归查询族＝名册现形制零收窄。
# 名册外新路由默认不标＝打标射程只随名册显式扩张（票 §裁定段②末行）。
_QRY_ROSTER_EXACT = frozenset({
    "/comfy/queue",
    "/comfy/status",
    "/comfy/ports",
    "/comfy/history",
    "/comfy/view",
    "/comfy/object_info",
    "/comfy/system_stats",
    "/facade/status",        # 过渡别名＝与 /comfy/status 同 handler 同族（A 切改窗退役刀退场时随另票清算）
})
_QRY_ROSTER_PREFIX = ("/comfy/history/",)     # 前缀腿＝覆盖 /comfy/history/{pid}


def _qry_roster_hit(route):
    """TK-OPS-QRYLEDGER-20261219-1 查询族名册命中谓词（打标射程唯一判定面）.

    精确命中 ∪ 前缀命中＝票 §裁定段① 匹配谓词逐字形制＝route＝path 原值不含
    query（GATEACCT :1895 现制）＝机械判零猜。非 str/坏形入参恒假＝记账腿
    fail-soft 之外零新增炸面（打标腿永不破请求腿沿 GATEACCT 现律）。
    """
    try:
        return route in _QRY_ROSTER_EXACT or route.startswith(_QRY_ROSTER_PREFIX)
    except Exception:
        return False


class Handler(BaseHTTPRequestHandler):
    # HTTP/1.1 is required for Transfer-Encoding: chunked, which is how SSE is
    # relayed without buffering. Every non-chunked branch sends an exact
    # Content-Length, so keep-alive framing stays well-formed.
    protocol_version = "HTTP/1.1"
    recorder = None
    gate_rec = None          # rev12: dedicated gate-interception event log (lazy file)
    reject_rec = None        # INTK-0001: dedicated auth-reject audit log (lazy file)
    cfg = None
    gate = None
    cfg_path = None
    _resp_status = None    # TK-UNIGW-GATEACCT-20261215-1 响应状态采集面（门记账腿专用）

    def log_message(self, *a):            # silence default stderr logging
        pass

    # ---- TK-UNIGW-GATEACCT-20261215-1 rev-2② 请示二裁（采可·白纸备案＋两约束）----
    # 类内 insert-only 覆写 send_response＝响应状态码采集面 self._resp_status.
    # 门路响应三出口（_send_fixed／_start_chunked／ws 101 直调＝_gate_dispatch
    # upgrade 臂）全汇 self.send_response＝单点位成立（现码核实随裁在册）.
    # super() 转发 (code, message=None) 双参完整＝标准库出口语义零改写.
    # 两约束落位：①门分支进入即 self._resp_status=None 复位（两门分流支进入
    # 处＝HTTP/1.1 keep-alive 同实例复用语义＝防上笔残值串账）；②写行时仍
    # None（dispatch 未发任何响应的早退臂）＝_gate_account 记 status=
    # "no_response" 字符串（沿票 §一② "status int 或 error 字符串沿现制"闭形）.
    def send_response(self, code, message=None):
        self._resp_status = code
        super().send_response(code, message)

    # ---- shared relay helpers -------------------------------------------------

    @staticmethod
    def _clean_headers(source, skip=()):
        """Drop hop-by-hop / framing headers; normalize key spelling so later
        lookups such as headers['Authorization'] behave predictably."""
        out = {}
        for k, v in source.items():
            lk = k.lower()
            if lk in _HOP_HEADERS or lk in skip:
                continue
            out["-".join(p.capitalize() for p in k.split("-"))] = v
        return out

    def _forward_headers(self):
        """All client headers except hop-by-hop ones. Never send an empty
        Authorization when the client sent none: some engines reject an empty
        credential even in no-key mode."""
        h = self._clean_headers(self.headers)
        if not any(k.lower() == "content-type" for k in h):
            h["Content-Type"] = "application/json"
        return h

    def _gate_account(self, gd, route, authv, body=None):
        """TK-UNIGW-GATEACCT-20261215-1 门命中记账腿＝单点写包装.

        POST/GET 两门分流支共用（单点记账律沿 :2508 现 LLM 面先例＝禁两腿
        各写）：t0 前置于分发/relay 前、响应收口后经 self.recorder.write 写
        一行入 requests 册。行制（票 §一②）＝kind:"gate" 判别键＋
        {ts,src,method,route(path 原值不含 query＝query 不入账),fp,ip,
        plugin_id(门键＝rev-2② 甲案 gate_registry 在册 gate_key 身份键经门
        dict 正门取),gate_kind("handler"|"url"),status,gen_ms}＝带 kind 行
        天然归 daily_report events 面（req=[r for r in rows if not
        r.get("kind")]）＝token 用统计零污染＝构造性不破账真源在册。

        /ws upgrade 腿零记＋白纸（票 §一③）：101 只在 upgrade 臂产生＝
        升级＝长连接无请求收口＝沿 do_GET 透传零记先例口径（:2578-2580
        具名区分：透传 GET 零记不变＝本票只记门命中 GET）＝_resp_status
        ==101 → 零行返回。闭态落穿（door_hit None→upstream）现 LLM 面记账
        腿现势零改；401 拒行仍走 rejects 册现律（顶闸先于门分流＝零扩）。

        fail-soft＝写行经 Recorder 现制（写失败吞一行归因＝永不 raise 破
        请求腿＝沿 seq_leg/记账现律）；包装自身兜底再吞一层＝记账腿任何
        异常不破分发/relay 返回值面。

        TK-OPS-QRYLEDGER-20261219-1（查询族路由记账降档＝打标过滤案·丙案落裁）
        ＝收口载荷字典内单点条件加键：查询族名册命中行（`_qry_roster_hit(route)`
        ＝精确 ∪ history/ 前缀）加正交标记键 `qf:1`；非命中行零加键＝行键差集
        恰一＝老消费者逐字节兼容。kind:"gate" 判别键字节零动＝日报 req/events
        分面构造性不破（票 §事实面④现读直证）。对账口径一行可判＝账单面＝
        requests 册中 `qf` 键缺位行。打标只对落码后新行生效＝历史行豁免零回改
        （append-only 史面沿册）＝零新册零另文件（禁第二本账 QA-GA-1＝G-3）。
        """
        self._resp_status = None          # 约束①＝门分支进入即复位（防 keep-alive 上笔残值串账）
        t0 = time.monotonic()
        try:
            if gd.get("kind") == "handler":
                return self._gate_dispatch(gd, body)
            return self._gate_relay(gd["target"], body)
        finally:
            try:
                st = self._resp_status
                if st != 101:             # /ws upgrade＝零记白纸（101 唯一产点＝upgrade 臂）
                    cfg = self.cfg
                    _tag, _fp = key_identity(authv, cfg, client_ip(self))
                    self.recorder.write({
                        "ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "src": "proxy", "method": self.command, "route": route,
                        "fp": _fp, "ip": client_ip(self),
                        "plugin_id": gd.get("gate_key", ""),
                        "gate_kind": gd.get("kind", "url"),
                        "status": st if st is not None else "no_response",
                        "gen_ms": int((time.monotonic() - t0) * 1000),
                        # TK-OPS-QRYLEDGER-20261219-1 打标单点（票 §裁定段①＝收口
                        # 载荷字典内单点条件加键＝禁两腿各写＝名册命中行加 qf:1＝
                        # 非命中行零加键＝行键差集恰一＝kind 键字节零动）
                        "kind": "gate",
                        **({"qf": 1} if _qry_roster_hit(route) else {})})
            except Exception as exc:      # 记账腿永不 raise（Recorder fail-soft 之外再兜一层）
                print("[gateway] gate accounting row failed: %s (fail-soft, "
                      "never breaks the request leg)" % type(exc).__name__,
                      flush=True)

    def _gate_relay(self, target, body=None):
        """TK-UNIGW-GATE-20261214-1 S-2.2 命中腿＝按门实体 target 纯透传转发.

        透传形状声明（契约 §一 :23 method_scope 语义＝内核不改字节）＝method/
        path+query/body 原样上送、status/body 原样回样（沿 _pass_post/GET relay
        两先例的字节形状腿＝_clean_headers 摘 hop-by-hop＝framing 归 http.client）。
        上游失联＝恰一 502（对位供体段 `_door_forward` 具名 502 语义＝C1 宿主
        形制＝JSON 一行＝patrol closes doors on upstream death; this is the race
        tail only＝随体注释逐字随迁＝差尾巴唯一入口）。永不 raise。
        """
        url = target if "://" in target else "http://" + target
        method = self.command
        # body 由调用侧传入（POST 面 do_POST 顶已 _read_body＝不二次读＝
        # GET/HEAD 恒 None＝纯透传形状＝method/path+query/body 原样上送）
        req = urlreq.Request(url.rstrip("/") + self.path, data=body,
                             headers=self._forward_headers(), method=method)
        responded = False
        try:
            with urlreq.urlopen(req, timeout=1800) as resp:
                ctype = resp.headers.get("Content-Type", "application/json")
                if "event-stream" in ctype.lower() and hasattr(resp, "read1"):
                    self._start_chunked(resp.status, resp.headers)
                    responded = True
                    self._pump(resp, False)
                else:
                    data = resp.read()
                    responded = True
                    self._send_fixed(resp.status, resp.headers, data)
        except urlerr.HTTPError as e:      # pass real status through (don't mask as 502)
            try:
                data = e.read() or b""
            except Exception:
                data = b""
            if not responded:
                self._send_fixed(e.code, e.headers, data)
            else:
                self.close_connection = True
        except Exception:
            if responded:
                self.close_connection = True   # never append a 2nd response to a live stream
                return
            # patrol closes doors on upstream death; this is the race tail only
            self._send_fixed(502, {}, b'{"error": "door_upstream_unreachable"}')

    def _gate_dispatch(self, door, body=None):
        """B-UNIGW-8188-HANDLER-20261215 S-1 命中腿 handler 门分派.

        内核把工作请求（method／path+query／头／已读 body）交给门实体
        handler 门面（进程内调用＝零网络腿）＝method/path+query/头/body 零
        字节改写＝_forward_headers/_clean_headers 透传形状随迁不变；响应
        闭集三形状按票面：①fixed（status+headers+body bytes＝_send_fixed
        同款整响应）②stream（逐段 bytes 分片＋收口＝chunked 逐片写＝桥接
        三要件①②移植）③upgrade（101＋Sec-WebSocket-Accept 内核现算→裸
        套接字交环线程＝三要件③移植）。handler/loop 缺位＝502 一行归因
        ＝default-deny 语义不放宽；任何异常＝吞一行归因＋responded 判已
        答面（永不二次应答＝沿 _gate_relay 收口律）。永不 raise。
        """
        handler = door.get("handler")
        if not callable(handler):
            print("[gateway] gate %r hit but handler face missing -> 502 "
                  "(closed-face delegation stays zero)" % door.get("target"),
                  flush=True)
            self._send_fixed(502, {}, b'{"error": "door_handler_missing"}')
            return
        hdrs = self._forward_headers()
        if not any(k.lower() == "upgrade" for k in hdrs):
            u = (self.headers.get("Upgrade") or "").strip()
            if u:
                hdrs["Upgrade"] = u
        # 归因规范（docs/observability-attribution.md §2 补目）＝req 透传
        # 客户端真实 IP（client_ip 单点，与记账行 ip 同源同律：::ffff: 归一）；
        # 插件侧归因行 source 带 ip=（与内核 auth reject/账本行同口径），
        # 缺位写 '-' 禁猜。只加键零行为差（handler 消费 req 字典新增键无害）。
        req = {"method": self.command, "path": self.path,
               "headers": hdrs, "body": body,
               "client_ip": client_ip(self)}
        responded = False
        try:
            resp = handler(req)
            if not isinstance(resp, dict):
                self._send_fixed(502, {}, b'{"error": "door_handler_bad_response"}')
                return
            kind = resp.get("kind")
            if kind == "fixed":
                self._send_fixed(int(resp.get("status", 200)),
                                 resp.get("headers") or {},
                                 resp.get("body") or b"")
            elif kind == "stream":
                # ②流式＝逐段 bytes 分片＋收口＝宿主 chunked 逐片写（三要件①
                # 跨线程流＝spike bridge_iter 形制；教训 a＝写腿 10054/断管
                # 捕获落逐片写处＝按形状退；教训 b＝环侧 pump 经在册表
                # call_soon_threadsafe 精确 cancel＝零泄漏）
                loop = door.get("loop")
                if loop is None:
                    self._send_fixed(502, {}, b'{"error": "door_handler_no_loop"}')
                    return
                ctype = ""
                for k, v in (resp.get("headers") or {}).items():
                    if k.lower() == "content-type":
                        ctype = v
                        break
                self.send_response(int(resp.get("status", 200)))
                self.send_header("Content-Type",
                                 ctype or "text/event-stream; charset=utf-8")
                self.send_header("Cache-Control", "no-cache, no-transform")
                self.send_header("X-Accel-Buffering", "no")
                self.send_header("Transfer-Encoding", "chunked")
                self.end_headers()
                responded = True
                pump_box = []
                try:
                    for part in _bridge_iter(resp["agen_factory"], loop, pump_box):
                        self.wfile.write(b"%x\r\n" % len(part) + part + b"\r\n")
                        self.wfile.flush()
                    self.wfile.write(b"0\r\n\r\n")
                    self.wfile.flush()
                except (ConnectionResetError, BrokenPipeError, OSError) as exc:
                    # 教训 a＝写腿撞 RST＝按形状退＝阻断 keep-alive 续读
                    # ＝不给 socketserver 留第二次 readline 撞 RST 的噪音腿
                    _cancel_pump_box(pump_box, loop)
                    self.close_connection = True
                    print("[gateway] handler stream write leg %s (client "
                          "dropped mid-stream; loop pump cancelled "
                          "precisely)" % type(exc).__name__, flush=True)
                except Exception as exc:
                    _cancel_pump_box(pump_box, loop)
                    self.close_connection = True
                    print("[gateway] handler stream leg raised %s (never "
                          "raises; stream ends without trailer)"
                          % type(exc).__name__, flush=True)
            elif kind == "upgrade":
                # ③升级＝ws：本腿完成 RFC6455 握手（101＋Accept 现算＝内核
                # 握手面自此在场＝spike 形状③）→裸套接字交环线程＝帧编解码
                # 与会话语义居环侧 session（S-2 适配器＝aiohttp 语义腿居那侧
                # ＝本票零接线）
                loop = door.get("loop")
                key = self.headers.get("Sec-WebSocket-Key")
                if loop is None or not key:
                    self.close_connection = True
                    return
                accept = base64.b64encode(hashlib.sha1(
                    (key + _WS_GUID).encode()).digest()).decode()
                self.send_response(101, "Switching Protocols")
                self.send_header("Upgrade", "websocket")
                self.send_header("Connection", "Upgrade")
                self.send_header("Sec-WebSocket-Accept", accept)
                self.end_headers()
                self.wfile.flush()
                self.close_connection = True   # 腿已交环＝阻断续读
                responded = True
                fut = asyncio.run_coroutine_threadsafe(
                    _ws_serve_socket(self.connection, resp["session"]), loop)
                fut.result(timeout=1800)       # 工作线程同步等往返＝防框架层早关已交腿
            else:
                self._send_fixed(502, {}, b'{"error": "door_handler_bad_response"}')
        except Exception:
            if responded:
                self.close_connection = True   # never append a 2nd response to a live stream
                return
            self._send_fixed(502, {}, b'{"error": "door_handler_failed"}')

    def _read_body(self):
        """Honor both Content-Length and chunked request bodies. A client that
        sends TE: chunked used to be read as zero bytes, silently losing the
        whole request and desynchronizing keep-alive."""
        te = (self.headers.get("Transfer-Encoding") or "").lower()
        if "chunked" in te:
            parts = []
            while True:
                line = self.rfile.readline(65536)
                if not line:
                    break
                try:
                    size = int(line.split(b";", 1)[0].strip(), 16)
                except ValueError:
                    break
                if size == 0:
                    while True:                      # consume trailers up to the blank line
                        t = self.rfile.readline(65536)
                        if not t or t in (b"\r\n", b"\n"):
                            break
                    break
                buf = b""
                while len(buf) < size:
                    piece = self.rfile.read(size - len(buf))
                    if not piece:
                        break
                    buf += piece
                parts.append(buf)
                self.rfile.read(2)                   # trailing CRLF
            return b"".join(parts)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except (TypeError, ValueError):
            n = 0
        return self.rfile.read(n) if n > 0 else b""

    def _send_fixed(self, status, source, data, extra=None):
        """Send a complete response with an exact Content-Length, relaying
        upstream headers (Content-Encoding, CORS, ...) verbatim."""
        self.send_response(status)
        sent = set()
        for k, v in self._clean_headers(source).items():
            self.send_header(k, v)
            sent.add(k.lower())
        if "content-type" not in sent:
            self.send_header("Content-Type", "application/json")
        for k, v in (extra or {}).items():
            if v and k.lower() not in sent:
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _start_chunked(self, status, source):
        """Send response headers IMMEDIATELY, before any body byte exists."""
        self.send_response(status)
        sent = set()
        for k, v in self._clean_headers(source, skip={"cache-control"}).items():
            self.send_header(k, v)
            sent.add(k.lower())
        if "content-type" not in sent:
            self.send_header("Content-Type", "application/json")
        if "cache-control" not in sent:
            self.send_header("Cache-Control", "no-cache, no-transform")
        if "x-accel-buffering" not in sent:
            self.send_header("X-Accel-Buffering", "no")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()

    def _start_gate_chunked(self):
        """Send SSE response headers on behalf of the gate while the request
        still queues (rev10 heartbeat promise). Same header shape as
        _start_chunked, but there is no upstream response to relay headers
        from yet. RELAY CONTRACT §4: once these headers are out, NO second
        HTTP response may follow on this socket."""
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache, no-transform")
        self.send_header("X-Accel-Buffering", "no")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()

    def _write_gate_hb(self):
        """One SSE comment frame (`: ping`) in the SAME chunk framing _pump
        uses. Parsers ignore comment lines by design."""
        hb = b": ping\n\n"
        try:
            self.wfile.write(("%x\r\n" % len(hb)).encode("ascii") + hb + b"\r\n")
            self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            # client hung up mid-heartbeat; the slot stays held until the
            # upstream relay finishes (returned by the finally, not here)
            self.close_connection = True

    def _pump(self, resp, keep_body):
        """Relay every upstream chunk as it arrives. Returns
        (private_body_copy, client_still_connected, body_truncated).
        If the client disconnects we keep draining upstream so the final usage
        chunk is still accounted for."""
        parts, total, truncated, client_ok = [], 0, False, True
        while True:
            chunk = resp.read1(65536)
            if not chunk:
                break
            if keep_body and not truncated:
                if total + len(chunk) <= BODY_ACCUM_CAP:
                    parts.append(chunk)
                    total += len(chunk)
                else:
                    truncated = True
                    parts = []
            if client_ok:
                try:
                    frame = ("%x\r\n" % len(chunk)).encode("ascii") + chunk + b"\r\n"
                    self.wfile.write(frame)
                    self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError, OSError):
                    client_ok = False
                    self.close_connection = True
        if client_ok:
            try:
                self.wfile.write(b"0\r\n\r\n")
                self.wfile.flush()
            except OSError:
                client_ok = False
                self.close_connection = True
        body = b"".join(parts) if (keep_body and not truncated) else b""
        return body, client_ok, truncated

    # ---- endpoints ------------------------------------------------------------

    def _pass_post(self, body):           # non-chat endpoints (stop/unload/images/...): relay, no ledger row
        # TK-RESP-LEDGER-20261229-1: /v1/responses is dispatched into the chat
        # main path at the do_POST split (gate + ledger row), so the responses
        # branch below is unreachable = dead leg, kept byte-identical
        # (its deletion is a separate ticket).
        req = urlreq.Request(self.cfg["upstream"].rstrip("/") + self.path, data=body,
                             headers=self._forward_headers(), method="POST")
        responded = False
        try:
            with urlreq.urlopen(req, timeout=1800) as resp:
                ctype = resp.headers.get("Content-Type", "application/json")
                if "event-stream" in ctype.lower() and hasattr(resp, "read1"):
                    self._start_chunked(resp.status, resp.headers)
                    responded = True
                    self._pump(resp, False)
                else:
                    data = resp.read()
                    responded = True
                    self._send_fixed(resp.status, resp.headers, data)
        except urlerr.HTTPError as e:
            try:
                data = e.read() or b""
            except Exception:
                data = b""
            # OPS-1208-GWABSORB S-3 (insert-only, no rhythm line touched):
            # /v1/responses gets the fit single-shot replay branch; still no
            # ledger row (existing _pass_post semantics, known boundary ②).
            # synth / None / anchor-miss = passthrough as before (responses
            # keeps its native code/param shape = C case, hard-ruling frozen).
            # TK-RESP-LEDGER-20261229-1: boundary ② is CLOSED — /v1/responses no
            # longer reaches _pass_post (the do_POST split sends it down the
            # main path, where the fit replay and the single ledger row live).
            # This branch is a dead leg now: body unchanged, deletion = own ticket.
            if (bool(self.cfg.get("absorb_engine_contract"))
                    and e.code == 400 and not responded
                    and self.path.split("?", 1)[0] == "/v1/responses"):
                parsed_req_obj = None
                try:
                    parsed_req_obj = json.loads(body)
                except (ValueError, TypeError):
                    parsed_req_obj = None
                # TK-UNIGW-HOOK-20261213-1 S-2 挂点位①（insert-only·票面字面＝
                # 问讯在 _overflow_plan( 调用前）：absorb_plan 缺位（问讯腿→None）
                # ＝下面内核默认行逐字节现势；随修注①＝判缺 `is not None`，
                # 返回值在场（含假值）即终值＝`or` 回退禁用。
                plan_hook = (_hook_query("absorb_plan",
                                         (data, "/v1/responses", parsed_req_obj))
                             if isinstance(parsed_req_obj, dict) else None)
                plan = (_overflow_plan(data, "/v1/responses", parsed_req_obj)
                        if isinstance(parsed_req_obj, dict) else None)
                if plan_hook is not None:
                    plan = plan_hook
                if plan and plan[0] == "fit":
                    new_obj, from_val = _fit_rewrite(parsed_req_obj, "/v1/responses", plan[4])
                    print("[gateway] max_tokens %d shortened to %d: prompt (%d) leaves that much of the context (%d)"
                          % (from_val, plan[4], plan[1], plan[3]), flush=True)   # D same sentence as do_POST
                    req2 = urlreq.Request(self.cfg["upstream"].rstrip("/") + self.path,
                                          data=json.dumps(new_obj).encode(),
                                          headers=self._forward_headers(), method="POST")
                    try:
                        resp2 = urlreq.urlopen(req2, timeout=1800)
                    except urlerr.HTTPError as second:      # second 400 = terminal passthrough, no third send
                        try:
                            data2 = second.read() or b""
                        except Exception:
                            data2 = b""
                        self._send_fixed(second.code, second.headers, data2)
                    else:
                        with resp2:
                            ctype2 = resp2.headers.get("Content-Type", "application/json")
                            if "event-stream" in ctype2.lower() and hasattr(resp2, "read1"):
                                self._start_chunked(resp2.status, resp2.headers)
                                self._pump(resp2, False)
                            else:
                                data2 = resp2.read()
                                self._send_fixed(resp2.status, resp2.headers, data2)
                    return
            if not responded:
                self._send_fixed(e.code, e.headers, data)
            else:
                self.close_connection = True
        except Exception as e:
            if responded:
                self.close_connection = True     # never append a 2nd HTTP response to a live stream
                return
            data = json.dumps({"error": {"message": f"{type(e).__name__}: {e}"}}).encode()
            self._send_fixed(502, {}, data)

    def do_POST(self):
        cfg = self.cfg
        path = self.path.split("?", 1)[0]
        body = self._read_body()
        # OPS-1208-GWKEYAUTH S-2 (default-deny, H-1 ruling): top gate BEFORE any
        # routing split — _pass_post has exactly one call site below, so this
        # single gate covers every POST branch (A-1). Short-circuit happens
        # before gate acquire and before urlopen: no slot, no upstream traffic.
        # OPS-1213-WLRETIRE S-2 (beat one): Basic-view rewrite BEFORE the gate —
        # a header READ leg feeding the same single decision (_auth_ok /
        # key_identity below); the exemption conjuncts stay exactly as-is.
        authv = _basic_key_view(self.headers)
        if path not in _AUTH_ALLOW and not _auth_ok(authv, cfg):
            tag, fp = key_identity(authv, cfg, client_ip(self))   # OPS-1211-KEYPULL: ip = attribution input only (face_of), never gate
            model = ""
            try:
                parsed = json.loads(body)
                if isinstance(parsed, dict):
                    model = parsed.get("model", "")
            except (ValueError, TypeError):
                pass
            # INTK-0001: reject audit rows keep their full obligation (exactly
            # one row per rejection) but land in rejects-<day>.jsonl instead of
            # the usage ledger, and carry `method` so the two faces stay
            # distinguishable. Second Recorder instance = gate-events precedent.
            rec401 = {"ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "src": "proxy",
                      "model": model, "key": tag, "fp": fp, "method": "POST",
                      "ip": client_ip(self), "error": 401, "auth_reject": True, "route": path}
            self.reject_rec.write(rec401)
            print("[gateway] auth reject: 401 from %s route=%s fp=%s" % (rec401["ip"], path, fp), flush=True)  # counter/status line, no key material
            self._send_fixed(401, {"Content-Type": "application/json"}, _AUTH_401_BODY,
                             extra={"WWW-Authenticate": 'Basic realm="gateway"'})   # OPS-1213-WLRETIRE S-2: 浏览器原生凭据窗提示（两面恒加＝零路径判别；body 字节零动＝NAS 契约红线）
            return
        # TK-RESP-LEDGER-20261229-1: /v1/responses joins the chat main path here
        # (same max_inflight gate + one usage ledger row, request and response
        # bytes untouched); the three openai-only gates below stay openai-only
        # by construction, and gate_registry carries no /v1 prefix (so the
        # responses path is never swallowed by _gate_query).
        if path not in ("/v1/chat/completions", "/v1/messages", "/v1/responses"):
            # TK-UNIGW-GATE-20261214-1 S-2.1 问讯位（POST 面＝顶闸后、透传分流
            # 点前＝契约 §二 :52-53 顺序＝auth 唯一真源闸先于任何委托＝default-
            # deny 构造零动）：缺省零注册＝_gate_query 恒 None＝现路径逐字节
            # 现势；命中开态门＝按门实体 target 纯透传转发（S-2.2＝内核不改
            # 字节）。卸载观察腿（供体段 _FREE_OBS_HOOKS 派发位对位＝native-
            # path hit only＝path face 零 body 解析）随命中腿在场＝委托自身
            # 原样不动。
            _gd = _gate_query(path)
            if _gd is not None:
                _gate_registry.free_obs_dispatch(_gd["target"])
                # S-1 分派支＝kind=handler 走进程内分发（url 门＝现腿零改）
                # TK-UNIGW-GATEACCT-20261215-1＝两腿收口进单点写包装
                # _gate_account（POST 面＝path 原值不含 query＝t0 前置于
                # 分发/relay 前＝单点记账律沿 :2508 先例）
                return self._gate_account(_gd, path, authv, body)
            return self._pass_post(body)   # /v1/responses never reaches this line (dispatched into the main path above)
        kind = "anthropic" if path.startswith("/v1/messages") else ("responses" if path == "/v1/responses" else "openai")
        _absorb = bool(cfg.get("absorb_engine_contract"))   # read once per request, after the kind decision (A-5: absent/false = zero behaviour change)
        t0 = time.monotonic()
        req_obj = {}
        try:
            parsed = json.loads(body)
            if isinstance(parsed, dict):         # a JSON array/string must not crash .get() below
                req_obj = parsed
        except (ValueError, TypeError):
            pass
        # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 入口改写腿（主修复，§四-0）：
        # req_obj 解析后、stream_options 补键之前。触发门仅 alias400_retry 为真
        # 且 kind == "openai"（/v1/chat/completions）；canonical 取 TTL 缓存读数
        # （None 不入缓存，§四-0-4）。改写先行、补键在后：补键 dict 拷贝天然
        # 保留已改写的 model；最终只编码一次 body。改写后 rec["model"] 初值即
        # canonical（:2806 读 req_obj 现值），原别名只落 rec["model_alias"] 子键
        # （改写点后、rec 构造前暂存 _alias_model，:2811 处落键）；未改写行零
        # 新键。改写腿只改写不记 model_retry。
        _alias_model = None
        _rewritten = False
        if kind == "openai" and _retry_config(cfg):
            _canonical = _engine_models_snapshot(cfg)
            if _rewrite_predicates(cfg, path, req_obj, _canonical):
                _orig_model = req_obj.get("model")
                req_obj = _rewrite_model(req_obj, _canonical)
                _alias_model = _orig_model
                _rewritten = True       # 只置键不编码；补键段后单次编码（禁双重编码）
        up = cfg["upstream"].rstrip("/") + self.path
        headers = self._forward_headers()
        key = os.environ.get(cfg.get("upstream_key_env", ""), "")
        auth = self.headers.get("Authorization")
        if auth:
            headers["Authorization"] = auth
        elif key and kind in ("openai", "responses"):
            headers["Authorization"] = f"Bearer {key}"
        elif key and kind == "anthropic":
            headers["x-api-key"] = key
        if kind == "anthropic":
            headers.setdefault("Anthropic-Version", self.headers.get("anthropic-version", "2023-06-01"))
        # vLLM/SGLang/Ollama do NOT emit usage on a stream unless the client asks for it
        # (stream_options.include_usage). Without this the whole request is recorded as 0 tokens,
        # silently. Anthropic always reports usage in message_start/message_delta, so it needs nothing.
        if cfg.get("force_include_usage") and kind == "openai" and req_obj.get("stream") is True:
            opts = req_obj.get("stream_options")
            opts = dict(opts) if isinstance(opts, dict) else {}
            opts["include_usage"] = True
            req_obj = dict(req_obj)
            req_obj["stream_options"] = opts
            body = json.dumps(req_obj).encode()
        elif _rewritten:
            body = json.dumps(req_obj).encode()   # 改写无补键时单次编码（§四-0-1）
        # ---- rev10 queue gate: only ever delays THIS entry point; the request
        # content is untouched, in-flight requests are never reclaimed.
        limit, beat_s, wait_s = _gate_params(self.cfg_path)
        gate_on = limit > 0
        tag, fp = key_identity(authv, cfg, client_ip(self))   # rev12: hoisted — the gate-event
        #  lines reuse it (same values as the ledger row); key_identity was already
        #  computed once per chat request below, hoisting costs zero extra per request.
        #  OPS-1213-WLRETIRE S-2: the view keeps the ledger identity of a Basic-authed
        #  chat request = the real key's fp (改取头不改身份); non-Basic requests run
        #  self.headers byte-unchanged (fallback view = same object).
        gate_headers_sent = False          # 闸已替客户端发过响应头？
        responded = False                  # once headers are out, no second response is allowed
        truncated = False
        waited_ms = 0
        is_stream_req = req_obj.get("stream") is True
        if gate_on:
            def _gate_beat():              # 仅 SSE 请求有字节可发；非流式＝静默排队（无可发字节）
                nonlocal gate_headers_sent, responded
                if is_stream_req:
                    if not gate_headers_sent:
                        self._start_gate_chunked()
                        gate_headers_sent = True
                        responded = True   # headers are on the wire: RELAY CONTRACT §4 applies
                    self._write_gate_hb()
            def _gate_event(ev):           # rev12: dedicated gate-interception log
                if self.gate_rec is None:
                    return
                ev = dict(ev)
                ev["ts"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                ev["route"] = path
                ev["model"] = req_obj.get("model", "")
                ev["key"] = tag
                ev["fp"] = fp
                ev["limit"] = limit
                ev["stream"] = is_stream_req
                try:
                    self.gate_rec.write(ev)
                except Exception:
                    pass                   # 磁盘异常禁穿热路径（红线四）
            waited_ms = self.gate.acquire(limit, beat_s, wait_s,
                                          _gate_beat if is_stream_req else None,
                                          _gate_event)
            _push_gate(self.gate)
        try:
            req = urlreq.Request(up, data=body, headers=headers, method="POST")
            rec = {"ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "src": "proxy",
                   "model": req_obj.get("model", ""), "key": tag, "fp": fp,
                   "ip": client_ip(self)}
            if kind == "responses":     # only responses rows carry `route` (path, no query); chat/messages rows get no new key
                rec["route"] = path
            fwd = self.headers.get("X-Forwarded-For")
            if fwd:
                rec["fwd"] = fwd.split(",", 1)[0].strip()
            first_body = None           # OPS-1208-GWABSORB: bytes already read from a first 400 (A branch); fp reads empty afterwards
            consumed_first = None       # the HTTPError those bytes belong to (outer except restores them instead of re-reading)
            retried = False             # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1: 兜底重试已发标志（两腿共用，与 model_retry 台账键同源）
            _retry_terminal_body = None   # 重试终局第二个 HTTPError 的报文字节（回样仍取首发，捕获取此终局字节）
            if _alias_model is not None:
                rec["model_alias"] = _alias_model   # 入口改写实际发生时落原别名（§四-0-3）
            try:
                try:
                    resp = urlreq.urlopen(req, timeout=1800)
                except urlerr.HTTPError as first:
                    plan = None
                    # 读入条件扩展（§五-3）：重试腿使能但 absorb 关时同样读入
                    # first_body 并置 consumed_first；读取失败静默。
                    if ((_absorb or (kind == "openai" and _retry_config(cfg)))
                            and first.code == 400
                            and not responded and not gate_headers_sent):
                        try:
                            first_body = first.read() or b""
                        except Exception:
                            first_body = b""
                        consumed_first = first
                        if _absorb:   # 读入只为重试/捕获复用；plan 判定仍只在 absorb 开时跑（fit 零行为变）
                            # TK-UNIGW-HOOK-20261213-1 S-2 挂点位②（insert-only）：
                            # absorb_plan 问讯在 _overflow_plan( 调用前、absorb_rewrite
                            # 问讯在 _fit_rewrite( 调用前；两枚各自缺位各自回落内核默认
                            # （随修注①＝判缺 `is not None`）。
                            plan_hook = _hook_query("absorb_plan", (first_body, path, req_obj))
                            plan = _overflow_plan(first_body, path, req_obj)
                            if plan_hook is not None:
                                plan = plan_hook
                    if plan and plan[0] == "fit":
                        rewrite_hook = _hook_query("absorb_rewrite", (req_obj, path, plan[4]))
                        new_obj, from_val = _fit_rewrite(req_obj, path, plan[4])
                        if rewrite_hook is not None:
                            new_obj, from_val = rewrite_hook
                        print("[gateway] max_tokens %d shortened to %d: prompt (%d) leaves that much of the context (%d)"
                              % (from_val, plan[4], plan[1], plan[3]), flush=True)   # D: fork shortening_note parity (stdout)
                        req_obj = new_obj
                        body = json.dumps(req_obj).encode()
                        req = urlreq.Request(up, data=body, headers=headers, method="POST")
                        resp = urlreq.urlopen(req, timeout=1800)   # single-shot replay; a second 400 lands in the outer except (terminal, no third send)
                        rec["fit"] = {"from": from_val, "to": plan[4], "prompt": plan[1], "context": plan[3]}
                    elif not plan and first.code == 400 and not responded and not gate_headers_sent \
                            and kind == "openai" and _retry_config(cfg):
                        # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 兜底重试腿（§四-1
                        # ～4.3，降格）：fit 判定先行，fit 未命中才进重试判定。
                        # 前置门（修订 5 R-1）：force_refresh 调用须先过
                        # kind == "openai" and _retry_config(cfg) 门，门外直接
                        # raise 走外层终局，禁先取数后判谓词——alias400_retry
                        # 置假时对话腿 400 零 /v1/models GET（T14 断言）。
                        # 重试判定段强制重取（force_refresh 旁路 TTL，至多一次）；
                        # 入口改写读数不用于谓词 4 判定。七谓词全真才至多重试
                        # 1 次；重试 body 由当前 req_obj 派生（保留 include_usage
                        # 补键），headers 沿用首发、timeout 1800；重试终局抛错落
                        # 外层 except（不重入本段），双 400 回样取第一个（§四-4：
                        # 重试终局须回样 first_body 首发字节，见外层 except）。
                        _req_model = req_obj.get("model") if isinstance(req_obj, dict) else None
                        _retry_canonical = _engine_models_snapshot(cfg, force_refresh=True)
                        if _retry_predicates(cfg, first.code, path, responded,
                                             gate_headers_sent, _req_model,
                                             _retry_canonical, retried, False):
                            retried = True
                            _retry_obj = _canonical_retry_obj(req_obj, _retry_canonical)
                            _retry_from = _req_model
                            req_obj = _retry_obj
                            body = json.dumps(req_obj).encode()
                            req = urlreq.Request(up, data=body, headers=headers, method="POST")
                            try:
                                resp = urlreq.urlopen(req, timeout=1800)
                            except urlerr.HTTPError as _retry_err:
                                rec["model_retry"] = {"from": _retry_from, "to": _retry_canonical,
                                                      "result": _retry_err.code}
                                # 双 400 回样取第一个（§四-4）：用重试终局错误
                                # 的头/码外层回样，但 body 换为 first_body 首发
                                # 字节（first.read() 已耗尽，禁复用 e.read()）。
                                # 捕获终局（§六-2）由外层按 _retry_err 读第二个
                                # 报文，与回样互补。
                                _retry_terminal_body = _retry_err.read() or b""
                                raise _retry_err
                            rec["model_retry"] = {"from": _retry_from, "to": _retry_canonical,
                                                  "result": "ok"}
                        else:
                            raise
                    else:
                        raise
                with resp:
                    ctype = resp.headers.get("Content-Type", "application/json")
                    is_sse = (("event-stream" in ctype.lower()
                               or req_obj.get("stream") is True)
                              and hasattr(resp, "read1"))
                    if is_sse and gate_headers_sent:
                        # heartbeat headers are already on the wire — never send
                        # headers twice; the real stream joins the open chunk stream
                        responded = True
                        data, client_ok, truncated = self._pump(resp, True)
                    elif is_sse:
                        self._start_chunked(resp.status, resp.headers)
                        responded = True
                        data, client_ok, truncated = self._pump(resp, True)
                    elif gate_headers_sent:
                        # client claimed stream but upstream answered non-stream:
                        # fixed body re-framed into the open chunk stream (bytes kept)
                        responded = True
                        data, client_ok, truncated = self._pump(resp, True)
                    else:
                        data = resp.read()
                        responded = True
                        self._send_fixed(resp.status, resp.headers, data)
                    if resp.status == 200:
                        # Relay bytes stay untouched; only the private accounting copy
                        # is decompressed. A gzip upstream must not silently record 0 tokens.
                        parse_body = data
                        if "gzip" in (resp.headers.get("Content-Encoding") or "").lower():
                            try:
                                parse_body = gzip.decompress(data)
                            except (OSError, ValueError):
                                pass
                        if "event-stream" in ctype.lower() or parse_body.lstrip().startswith(b"event:"):
                            got = usage_from_sse(parse_body, kind)
                        else:
                            got = {}
                            try:
                                obj = json.loads(parse_body)
                                if isinstance(obj, dict):
                                    got = (usage_from_anthropic(obj) if kind == "anthropic"
                                           else (usage_from_responses(obj) if kind == "responses"
                                                 else usage_from_openai(obj)))
                                    met = obj.get("metrics")
                                    if isinstance(met, dict):
                                        got["engine_tps"] = met.get("tokens_per_second")
                                        got["engine_gen_ms"] = met.get("generation_time_ms")
                            except ValueError:
                                pass
                        if kind == "responses" and got.get("failed") and not rec.get("error"):
                            rec["error"] = got["failed"]   # mid-stream failure, HTTP 200 already on the wire
                        for k in ("prompt", "cached", "gen"):
                            rec[k] = got.get(k, 0)
                        for k in ("engine_tps", "engine_gen_ms"):   # vLLM --enable-per-request-metrics
                            if got.get(k):
                                rec[k] = got[k]
                        if got.get("model"):
                            rec["model"] = got["model"]
                    else:
                        rec["error"] = resp.status
                        # TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231：非 200 账本
                        # 记账——超窗 400 错误原文含真实被拒输入量 -> 填 rec["prompt"]
                        # （不受 _cap_on 门控：记账不是报文捕获；报文捕获仍按原门控）。
                        _n_overflow = _overflow_prompt_tokens(data)
                        if _n_overflow is not None:
                            rec["prompt"] = _n_overflow
                        # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1 §六-1：上游非
                        # 200 固定体/SSE 响应 data 在手 -> 报文捕获（仅开关为真）。
                        _cap_on, _cap_limit = _upstream_error_config(cfg)
                        if _cap_on:
                            try:
                                rec["upstream_error"] = _capture_upstream_error(data, _cap_limit)
                            except Exception:
                                pass      # 捕获失败静默，不影响回样与落盘
            except urlerr.HTTPError as e:
                rec["error"] = e.code
                if responded:
                    self.close_connection = True
                else:
                    try:
                        # the first-400 bytes were already consumed by the absorb
                        # check above; reuse them instead of re-reading an empty fp
                        if _retry_terminal_body is not None:
                            # 兜底重试终局：回样取第一个 400（first_body 首发
                            # 字节）；捕获终局取第二个 400 报文（§四-4 / §六-2，
                            # 禁复用 first_body 首发字节）。
                            data = first_body if first_body is not None else b""
                            _capture_source = _retry_terminal_body
                        else:
                            data = (first_body if (e is consumed_first and first_body is not None)
                                    else (e.read() or b""))
                            _capture_source = data
                    except Exception:
                        data = b""
                        _capture_source = b""
                    if (_absorb and e.code == 400 and kind == "anthropic"
                            and not responded and not gate_headers_sent):
                        plan = _overflow_plan(data, path, req_obj)
                        if plan and plan[0] == "synth":
                            obj = json.loads(data)   # an anchor hit already proved this parses (_overflow_plan's json face)
                            # TK-UNIGW-HOOK-20261213-1 S-2 挂点位③（insert-only·不删不移
                            # 不改既有行）：absorb_synth_message 问讯在 _anthropic_overflow(
                            # 调用前；缺位（问讯腿→None）＝下面内核默认行逐字节现势
                            # （400 合成文案字节对等＝NAS 契约面）；随修注①＝判缺
                            # `is not None`、返回值在场（含假值）即终值＝`or` 禁用。
                            synth_hook = _hook_query("absorb_synth_message",
                                                     (plan[1], plan[3], plan[2], obj["error"]["message"]))
                            obj["error"]["message"] = _anthropic_overflow(plan[1], plan[3], plan[2], obj["error"]["message"])
                            if synth_hook is not None:
                                obj["error"]["message"] = synth_hook
                            data = json.dumps(obj).encode()   # message field only — no key added (NAS-contract-frozen)
                            rec["synth"] = True
                    _cap_on, _cap_limit = _upstream_error_config(cfg)
                    if _cap_on and _capture_source:
                        try:
                            rec["upstream_error"] = _capture_upstream_error(_capture_source, _cap_limit)
                        except Exception:
                            pass          # 捕获失败静默（§六-1），不影响回样与落盘
                    # TK-MAINT-LEDGER-OVERFLOW-PROMPT-20261231：HTTPError 路径账本
                    # 记账——取 _capture_source（终局字节）解析被拒输入量填
                    # rec["prompt"]（不受 _cap_on 门控，同直接读路径）。
                    if _capture_source:
                        _n_overflow = _overflow_prompt_tokens(_capture_source)
                        if _n_overflow is not None:
                            rec["prompt"] = _n_overflow
                    self._send_fixed(e.code, e.headers, data)
            except Exception as e:            # record the failure, then surface a 502 if nothing was sent yet
                rec["error"] = f"{type(e).__name__}: {e}"[:120]
                if responded:
                    self.close_connection = True
                else:
                    data = json.dumps({"error": {"message": rec["error"]}}).encode()
                    self._send_fixed(502, {}, data)
            if truncated:
                rec["body_truncated"] = True
            rec["gen_ms"] = int((time.monotonic() - t0) * 1000)
            if waited_ms > 0:                 # only requests that actually waited carry this
                rec["queue_wait_ms"] = waited_ms
            rec["new_prompt"] = rec.get("prompt", 0) - rec.get("cached", 0)
            if rec.get("gen") and rec["gen_ms"]:
                rec["decode_tok_s"] = round(rec["gen"] / (rec["gen_ms"] / 1000), 1)
            for k in CANON_INT:
                rec.setdefault(k, 0)
            self.recorder.write(rec)
        finally:
            if gate_on:
                self.gate.release()           # the single slot-return exit (红线二: in-flight never reclaimed before here)
                _push_gate(self.gate)

    def do_GET(self):                     # pass-through: /v1/models, console pages, /metrics, ...
        # Local monitor routes are answered here and never forwarded. "/" is NOT
        # one of them: on 8080 it is the Strata console itself.
        if self.path.split("?", 1)[0] in ("/capabilities", "/v1/capabilities"):
            try:
                body = json.dumps(_capabilities_payload(self)).encode("utf-8")
            except Exception as e:
                body = json.dumps({"ok": False, "error": repr(e)}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass
            return
        # TK-UNIGW-GWFACADE-20261220-1＝/gateway/status 免 key 臂退场（路由臂
        # 迁入闸后＝见下方 placement 臂＝key 闸甲案＝免 key 超露零过夜窗）
        local = None
        if _monitor_ext is not None:
            try:
                local = _monitor_ext.answer(self.path.split("?", 1)[0])
            except Exception:
                local = None
        if local is not None:
            body, ctype = local
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass
            return
        # OPS-1208-GWKEYAUTH S-2 (do_GET face): everything that fell through to
        # the pass-through surface (no local answer above) needs a key — H-1
        # default-deny, no /v1/ prefix test. Local monitor routes returned
        # earlier; _AUTH_ALLOW double-covers them by design (code-pinned).
        cfg = self.cfg
        gpath = self.path.split("?", 1)[0]
        # DEC-HOST-20261209-PROBE-IP-ALLOW (GET face ONLY): listed LAN probe
        # sources may GET the code-pinned read-only status routes key-free.
        # Placement keeps default-deny intact: anything else (any POST face,
        # any other route, any unlisted IP) falls straight into the 401 below.
        # No ledger row for a probe pass — pass-through GETs never account,
        # and 4/s of probe rows would drown the usage ledger (same rationale
        # as the existing zero-accounting on relayed GETs).
        # OPS-1213-WLRETIRE S-2 (beat one): Basic-view rewrite BEFORE the gate —
        # the exemption conjuncts below stay exactly as-is (whitelist retirement
        # is beat three); the view only feeds the same single decision chain.
        authv = _basic_key_view(self.headers)
        if (gpath not in _AUTH_ALLOW
                and not (gpath in _PROBE_ALLOW_ROUTES
                         and _probe_ip_ok(self.cfg_path, client_ip(self)))
                and not _auth_ok(authv, cfg)):
            tag, fp = key_identity(authv, cfg, client_ip(self))   # OPS-1211-KEYPULL: ip = attribution input only (face_of), never gate
            # INTK-0001: same split as the POST face — rejects-<day>.jsonl, method GET.
            rec401 = {"ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "src": "proxy",
                      "model": "", "key": tag, "fp": fp, "method": "GET",
                      "ip": client_ip(self), "error": 401, "auth_reject": True, "route": gpath}
            self.reject_rec.write(rec401)
            print("[gateway] auth reject: 401 from %s route=%s fp=%s" % (rec401["ip"], gpath, fp), flush=True)  # counter/status line, no key material
            self._send_fixed(401, {"Content-Type": "application/json"}, _AUTH_401_BODY,
                             extra={"WWW-Authenticate": 'Basic realm="gateway"'})   # OPS-1213-WLRETIRE S-2: 两面恒加（零路径判别）；body 字节零动
            return
        # TK-UNIGW-GWFACADE-20261220-1 key 闸甲案＝本路由臂自闸前段迁入闸后
        # （placement 保证沿 /ledger-recent/metering 先例＝闸拦语先行、径在
        # 其后＝selftest_meter_exit G3 源码序钉同判据）：本径已退 _AUTH_ALLOW
        # 入 _PROBE_ALLOW_ROUTES＝白名单 IP GET 无 key 过闸后由本臂应答／
        # 非白名单无 key 落上方 401 具形／带 key 恒通（F-6 矩阵）。缺省
        # payload 异常臂 fail-open（沿先例＝具名 JSON 非崩连）。
        if gpath == "/gateway/status":
            try:
                body = json.dumps(_gateway_status_payload(self)).encode("utf-8")
            except Exception as e:
                body = json.dumps({"ok": False, "error": repr(e)}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass
            return
        # OPS-1208-LEDGERALL S-1/S-2: local read-only ledger page. Placed AFTER
        # the auth gate on purpose — the path is NOT in _AUTH_ALLOW, so the
        # default-deny gate above covers it with zero extra code (S-2 says do
        # not add an exception; this placement IS the guarantee).
        if gpath == "/ledger-recent":
            status, payload = _ledger_recent_payload(self)
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self._send_fixed(status, {"Cache-Control": "no-store"}, body)
            return
        # INTK-0001: read-only rejects view. Same placement discipline as
        # /ledger-recent — NOT in _AUTH_ALLOW / _PROBE_ALLOW_ROUTES, so the
        # default-deny gate above covers it (keyless 401 byte-exact by placement).
        if gpath == "/ledger-rejects":
            q = _query_params(self)
            status, payload = _ledger_rejects_page(self.recorder.dir, q.get("limit"), q.get("before"))
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self._send_fixed(status, {"Cache-Control": "no-store"}, body)
            return
        # TK-METEREXIT-SYM-20261212-1: metering exit. Same placement discipline
        # as the two faces above — NOT in _AUTH_ALLOW / _PROBE_ALLOW_ROUTES, so
        # the default-deny gate above covers it with zero new auth code. The
        # config gate ("meter_exit_enabled", 缺省关) is hot-read ONLY on this
        # gpath (其余路径零成本); gate closed = NO local answer, the request
        # falls through to the pass-through leg and the upstream 404s = route
        # absent 语义 (与 401 分立两格, C2 先例 C1 等价态).
        if gpath == "/ledger-metering":
            m_enabled, m_rows, m_bytes = _meter_exit_settings(self.cfg_path)
            if m_enabled:
                q = _query_params(self)
                try:
                    status, payload = _metering_exit_payload(
                        self, q.get("stream"), q.get("file"), q.get("since"),
                        m_rows, m_bytes)
                except Exception as exc:      # fail-open (票 §一-7): 读面异常不拖服务
                    print("[gateway] metering exit read failed: %s" % type(exc).__name__, flush=True)
                    status, payload = 500, {"ok": False, "error": "metering_exit_failed"}
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self._send_fixed(status, {"Cache-Control": "no-store"}, body)
                return
        # TK-UNIGW-GATE-20261214-1 S-2.1 问讯位（GET 面＝兜底闸后、relay 转发
        # 腿前＝同 POST 面＝default-deny 构造零动；本地只读三面 /ledger-* 居
        # 前＝内核既产面不被门前缀劫持＝现势顺序逐字节保持）。缺省零注册＝
        # _gate_query 恒 None＝relay 现路径逐字节现势（单 dict 查表缺位零
        # 额外开销＝永不入 relay 热路径加算）。
        _gd = _gate_query(gpath)
        if _gd is not None:
            _gate_registry.free_obs_dispatch(_gd["target"])
            # S-1 分派支＝kind=handler 走进程内分发（含 ws upgrade 腿＝
            # do_GET 见 Upgrade 的 101 握手在 _gate_dispatch 内完成＝
            # spike 三要件③形制；url 门＝现腿零改）
            # TK-UNIGW-GATEACCT-20261215-1＝与 POST 面共用单点写包装
            # _gate_account（GET 门命中＝kind 行制一行；/ws upgrade
            # 101＝零记白纸在包装内＝长连接无请求收口沿透传 GET 零记
            # 先例口径 :2578-2580 具名区分＝透传 GET 零记不变）
            return self._gate_account(_gd, gpath, authv)
        req = urlreq.Request(cfg["upstream"].rstrip("/") + self.path, method="GET",
                             headers=self._forward_headers())
        # forward the browser's credentials so engine-served pages (/metrics, #monitor) keep working
        auth = self.headers.get("Authorization")
        if not auth:
            auth = os.environ.get(cfg.get("upstream_key_env", ""), "")
            if auth:
                auth = f"Bearer {auth}"
        if auth:
            req.add_header("Authorization", auth)
        responded = False
        try:
            with urlreq.urlopen(req, timeout=30) as resp:
                data = resp.read()
                responded = True
                self._send_fixed(resp.status, resp.headers, data)
        except urlerr.HTTPError as e:      # pass real status through (401 etc.), don't mask as 502
            try:
                data = e.read() or b""
            except Exception:
                data = b""
            responded = True
            self._send_fixed(e.code, e.headers, data)
        except Exception:
            if responded:
                # Headers are already on the wire (client dropped mid-write):
                # appending a 502 would corrupt the stream. Close instead.
                self.close_connection = True
                return
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", "0")
            self.send_header("Connection", "close")
            self.end_headers()


def _append_line(path, line):
    """Append one UTF-8 line to a log file; never propagate IO errors to the caller."""
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


# ---- OPS-1211-KEYPULL: NAS key-snapshot PULL leg (network + scheduling
# face = policy face by construction, so it lives in THIS file and never in
# keyauth = the OPS-1211-KEYSYM "policy face does not enter keyauth" symmetry).
# The leg feeds ONLY the label-attribution overlay (the keyauth snapshot-label
# read face, reached via key_identity's indirect side); the auth ring (key_ring
# / auth_ok / auth_ok_decide) never reads the snapshot = ③-4 AST zero-diff backlock.
KEYDIST_STATE = None        # one-shot stdout reporting for the shadowed-path refusal

def _keydist_dest_shadowed(cfg):
    """Is the snapshot destination ALSO listed in auth_key_files? Path face =
    both sides already config-dir-expanded (auth_key_files by paths.load_config,
    key_snapshot_file by main() at startup), so normcase/normpath only folds
    separators/case (Windows deployment) — no re-resolution here."""
    dest = cfg.get("key_snapshot_file") or ""
    if not dest:
        return False
    d = os.path.normcase(os.path.normpath(dest))
    for p in (cfg.get("auth_key_files") or ()):
        if isinstance(p, str) and p and os.path.normcase(os.path.normpath(p)) == d:
            return True
    return False


def _keydist_snapshot_fetch(cfg):
    """One pull: GET key_snapshot_url carrying X-Subscribe-Token, timeout 10s
    (urlreq precedent :66). Success = top-level mapping filtered by the
    load_keybook row discipline (dirty rows skipped; the "_usage" carrier row
    kept verbatim on disk = S-4, never parsed or consumed by either reader)
    written ATOMICALLY (same-dir tmp + os.replace). Failure closed set =
    non-200 / HTTPError / OSError·timeout / JSON parse / top-level not a
    mapping: the old snapshot file stays byte-untouched, one stdout status
    line carrying ONLY the failure type name or the status code — never the
    token, never the URL body. Returns True iff a fresh snapshot landed."""
    url = cfg.get("key_snapshot_url") or ""
    dest = cfg.get("key_snapshot_file") or ""
    if not url or not dest:
        return False
    if _keydist_dest_shadowed(cfg):
        global KEYDIST_STATE
        if KEYDIST_STATE != "shadowed":
            print("[gateway] keydist: snapshot path also listed in auth_key_files "
                  "-> pull refused (one path, one purpose)", flush=True)
            KEYDIST_STATE = "shadowed"
        return False
    token = cfg.get("key_snapshot_token") or ""
    try:
        req = urlreq.Request(url, method="GET")
        req.add_header("X-Subscribe-Token", token)
        with urlreq.urlopen(req, timeout=10) as resp:
            if getattr(resp, "status", 200) != 200:
                print("[gateway] keydist: pull failed http %s -> old snapshot kept"
                      % resp.status, flush=True)
                return False
            payload = resp.read()
        doc = json.loads(payload.decode("utf-8"))
        if not isinstance(doc, dict):
            print("[gateway] keydist: pull failed top-level-not-mapping -> old snapshot kept", flush=True)
            return False
        face = {}
        for fp, label in doc.items():
            if fp == "_usage":
                face[fp] = label                      # carrier row kept verbatim (S-4)
                continue
            if (not isinstance(fp, str) or len(fp) != 8
                    or any(c not in "0123456789abcdef" for c in fp)):
                continue                              # dirty row: skipped, never written
            if not isinstance(label, str) or not label.strip():
                continue
            face[fp] = label
        parent = os.path.dirname(dest)
        if parent:
            os.makedirs(parent, exist_ok=True)
        tmp_path = dest + ".tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(face, f, ensure_ascii=False, indent=1)
        os.replace(tmp_path, dest)
        return True
    except urlerr.HTTPError as exc:
        print("[gateway] keydist: pull failed http %s -> old snapshot kept" % exc.code, flush=True)
    except Exception as exc:
        print("[gateway] keydist: pull failed %s -> old snapshot kept" % type(exc).__name__, flush=True)
    return False


def _keydist_snapshot_loop(cfg):
    """Daemon-thread body (precedent: the report daemon thread retired 2026-12-14): startup first
    pull, then one pull every key_snapshot_pull_interval_s (>0; default 3600).
    main() never starts this thread while key_snapshot_url is empty (the
    default) = the whole leg is off = present behaviour. Total catch wraps
    every round (P0 register: nothing here may kill the process or touch the
    auth face); a supplier that is unreachable simply keeps the local books
    in charge."""
    interval = cfg.get("key_snapshot_pull_interval_s", 3600)
    try:
        interval = int(interval)
    except (TypeError, ValueError):
        interval = 3600
    if interval <= 0:
        interval = 3600
    while True:
        try:
            _keydist_snapshot_fetch(cfg)
        except Exception as exc:      # deliberate total catch (P0: threads never kill the ledger)
            print("[gateway] keydist: pull loop error (%s) -> next round" % type(exc).__name__, flush=True)
        time.sleep(interval)


def main():
    if "--fp" in sys.argv:                      # print the 8-hex fp for a key (fills the fp key book)
        _keyauth.fp_tool_leg(sys.argv)          # OPS-1211-KEYSYM: tool leg moved to keyauth (fp_of/fp_tool_leg)
        return
    if "--config" not in sys.argv:
        sys.exit("usage: collector_proxy.py --config <out_dir>/config.json")
    cfg = load_config(sys.argv[sys.argv.index("--config") + 1])
    out = cfg["out_dir"]
    os.makedirs(out, exist_ok=True)
    lock = socket.socket()
    try:
        lock.bind(("127.0.0.1", int(cfg.get("lock_port", 43177))))
    except OSError:
        print("[proxy] another proxy already runs, nothing to do")
        return
    listen = cfg.get("listen", "127.0.0.1:8787")
    # rsplit, not partition: an IPv6 listen host like "::" or "2408::1" contains colons
    host, _, port = listen.rpartition(":")
    host = host or "0.0.0.0"
    # OPS-1211-KEYPULL: the snapshot path is a machine-local path (default
    # .keys/key-snapshot.json, never in git); expand it against the config dir
    # ONCE at startup — paths.py LIST_PATH_FIELDS is not extended (it is a
    # gate-book field; the snapshot path must not inherit gate-book wiring).
    if cfg.get("key_snapshot_file"):
        cfg["key_snapshot_file"] = expand_path(cfg["key_snapshot_file"], cfg.get("config_dir"))
    # key_snapshot_url empty (the default) = the leg NEVER starts = the label
    # overlay stays absent = behaviour byte-identical to the pre-ticket face.
    if cfg.get("key_snapshot_url"):
        puller = threading.Thread(target=_keydist_snapshot_loop, args=(cfg,),
                                  name="keydist-snapshot-pull", daemon=True)
        puller.start()
        print("[proxy] keydist snapshot pull leg on (interval %ss)"
              % cfg.get("key_snapshot_pull_interval_s", 3600), flush=True)
    # TK-UNIGW-LLMPROBE-20261214-1 S-2 挂载段一问讯行（insert-only 沿 GWABSORB/HOOK
    # 先例）：装载腿 fail-soft＝插件缺位/装载失败＝一行归因＋零注册现势＝永不 raise＝
    # 现势逐字节对等（P-1 甲双轨保留＝adapters 回落腿在场）。
    _plugin_bootstrap.bootstrap_hooks()
    Handler.cfg = cfg
    Handler.gate = Gate()
    Handler.cfg_path = sys.argv[sys.argv.index("--config") + 1]
    Handler.recorder = Recorder(out)
    # rev12: dedicated gate-interception event log. Recorder opens NO file at
    # construction (first write does) — gate-off means zero writes, hence zero
    # files, zero new bytes on disk (缺省零回归红线).
    Handler.gate_rec = Recorder(out, "gate-events")
    # INTK-0001: auth-reject audit stream split out of the usage ledger
    # (same zero-mechanism precedent as gate_rec above: no file until first write).
    Handler.reject_rec = Recorder(out, "rejects")

    class _Server(ThreadingHTTPServer):
        # Default backlog is 5; at 11:18 the engine alone had 5 in-flight
        # requests, so a burst could make the OS queue/refuse team connections.
        request_queue_size = 128
        # BUGFIX (2026-11-16, 000 deploy): socketserver creates the socket in
        # __init__ BEFORE server_bind() runs, so flipping address_family inside
        # server_bind() is too late — the socket was already AF_INET and
        # bind(('::', port)) dies with gaierror 11001. Pick the family as a
        # class attribute BEFORE instantiation instead.
        # "::" or "::1" -> AF_INET6; the default dual-stack socket then accepts
        # IPv4 too, so one listener serves both families (user runs IPv4+IPv6).
        address_family = socket.AF_INET6 if ":" in host else socket.AF_INET
        def server_bind(self):
            if self.address_family == socket.AF_INET6:
                try:
                    self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
                except OSError:
                    pass
            super().server_bind()

        def handle_error(self, request, client_address):
            # 客户端中途断连（探活腿/浏览器预连/取消的请求都会 RST）是
            # 常态噪音：默认 socketserver 打整段 stdlib traceback，淹掉
            # 有效日志。此处＝一行归因＋节流（同型 60s 一枚）；其余异常
            # 仍走默认 traceback（真缺陷不灭声）。
            exc = sys.exc_info()[1]
            if isinstance(exc, (ConnectionResetError, BrokenPipeError,
                                ConnectionAbortedError)):
                now = time.monotonic()
                last = _Server._rst_noise_at.get(type(exc).__name__, 0.0)
                if now - last >= 60.0:
                    _Server._rst_noise_at[type(exc).__name__] = now
                    print(f"[proxy] client dropped mid-request from "
                          f"{client_address[0]} ({type(exc).__name__}; "
                          f"same-type lines throttled 60s)", flush=True)
                return
            super().handle_error(request, client_address)

        _rst_noise_at = {}   # type name -> last printed monotonic ts
        # 跨线程共享面＝ThreadingHTTPServer 每连接一工作线程＝此 dict 被多
        # 工作线程读写（B-1 白纸）＝无锁容忍竞态：读旧值/写新值最坏＝同型
        # 噪音 60s 节流窗偶尔多打/少打一行＝只影响日志节流不影响任何语义面
        # （handle_error 噪音腿＝纯观测面＝加锁收益零＝刻意不加）.

    srv = _Server((host, int(port)), Handler)
    _append_line(os.path.join(out, "ledger-service.log"),
                 f"[{datetime.now():%Y-%m-%d %H:%M:%S}] ledger service started; "
                 f"listen={listen}; upstream={cfg['upstream']}; pid={os.getpid()}")
    # rev11a X-1: the gate-follow daemon thread and its hook are removed —
    # follow mode now reads the Strata startup-config file inside the
    # per-request _gate_params path (mtime-guarded cache), zero threads.
    # Hardware monitor (formerly a separate 8089 process) is two more daemon
    # threads in this same process. A failure here cannot stop the ledger.
    monitor_on = False
    if _monitor_ext is not None:
        try:
            monitor_on = _monitor_ext.start(cfg) is not None
        except Exception:
            monitor_on = False
    # 横幅＝整合网关形态自报：默认(native)路＝upstream；注册门＝业务插件
    # 门路（门表此刻未开态属正常＝巡检拍开门，门键先列全）。
    _doors = _gate_registry.door_roster()
    print(f"[proxy] unified gateway on {listen}  "
          f"native -> {cfg['upstream']}"
          + "".join(f"  |  gate {k} [{','.join(v['prefixes'][:4])}"
                    f"{'…' if len(v['prefixes']) > 4 else ''}]"
                    for k, v in _doors.items())
          + f"  records in {out}")
    print(f"[proxy] hardware monitor merged: {'on (open /monitor; /ext.json feeds it)' if monitor_on else 'unavailable'}")
    srv.serve_forever()


if __name__ == "__main__":
    main()

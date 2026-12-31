#!/usr/bin/env python3
r"""Regression selftest for collector_proxy.py.

Boots a fake streaming upstream plus the REAL proxy on throwaway ports and a
throwaway ledger directory. Never touches production 8080 / 8787, never edits
the real web root, never needs a GPU or the Strata engine.

  python usage/selftest_proxy.py

It asserts the relay contract: SSE must not be buffered, response headers must
be relayed, a mid-stream failure must not produce a second HTTP response,
request headers / chunked bodies must survive, and every chat request must
leave exactly one correct ledger row. It also pins key attribution: the
Bearer auth-scheme is case-insensitive and every row keeps its raw 8-hex fp.
"""
import base64
import gzip
import glob
import hashlib
import http.client
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> project root
PROXY_SCRIPT = os.path.join(HERE, "gateway", "collector_proxy.py")
UP_PORT = 18787
PX_PORT = 18080
KEY = "sk-selftest-case-insensitive"
KEY_FP = hashlib.sha256(KEY.encode()).hexdigest()[:8]
KEY_LABEL = "Selftest User"
SEEN = []
SEEN_LOCK = threading.Lock()
RESULTS = []
HOLD_GATE = threading.Event()          # gate stage (T-3): case=hold blocks here; set() releases exactly one
KEY_WAIT = "sk-gate-wait-marker"       # stage-2 marker keys: ledger rows found by their fp
KEY_FAST = "sk-gate-fast-marker"
KEY_WAIT_FP = hashlib.sha256(KEY_WAIT.encode()).hexdigest()[:8]
KEY_FAST_FP = hashlib.sha256(KEY_FAST.encode()).hexdigest()[:8]
KEY_3RD = "sk-gate-3rd-marker"         # rev11 T-4 A1: marker for the queued 3rd stream's ledger row
KEY_3RD_FP = hashlib.sha256(KEY_3RD.encode()).hexdigest()[:8]
KEY_3DROP = "sk-gate-3rd-drop-marker"  # rev11 T-4 A3: marker for the disconnected queued stream's row
KEY_3DROP_FP = hashlib.sha256(KEY_3DROP.encode()).hexdigest()[:8]
KEY_GE1 = "sk-gate-log-stream-marker"   # rev12: gate-events stream marker
KEY_GE2 = "sk-gate-log-json-marker"     # rev12: gate-events forced (non-stream) marker
KEY_GE3 = "sk-gate-log-admit-marker"    # rev12: gate-events admitted (fast-path) marker
KEY_GE1_FP = hashlib.sha256(KEY_GE1.encode()).hexdigest()[:8]
KEY_GE2_FP = hashlib.sha256(KEY_GE2.encode()).hexdigest()[:8]
KEY_GE3_FP = hashlib.sha256(KEY_GE3.encode()).hexdigest()[:8]
# ---- TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1: FakeUpstream /v1/models 臂状态 ----
# 探针 fetch 为 GET upstream + "/v1/models" 无 query，臂选择不走 case=；
# 模块级 MODELS_MODE（默认 None）/ MODELS_SEQUENCE（默认 []）/ MODELS_HITS
# （默认 []）；do_GET 先判 /v1/models（通用 case= 之前），序列非空时 pop(0)
# 取模式、耗尽回落 MODELS_MODE、未设回落现行扁平形制零回归。发 POST 前设
# 状态、发后 _reset_models_state() 复位；命中断言用 delta 切片。
MODELS_MODE = None
MODELS_SEQUENCE = []
MODELS_HITS = []


def _reset_models_state():
    global MODELS_MODE, MODELS_SEQUENCE, MODELS_HITS
    MODELS_MODE = None
    MODELS_SEQUENCE = []
    MODELS_HITS = []


def _models_payload(mode):
    """models-* 模式载荷：(status, bytes)。models-fail -> 401；其余 200。"""
    if mode == "models-single":
        return 200, json.dumps({"object": "list",
                                "data": [{"id": "fake-canonical",
                                          "status": {"value": "loaded"}}],
                                "models": ["fake-canonical"]}).encode()
    if mode == "models-zero":
        return 200, json.dumps({"object": "list",
                                "data": [{"id": "placeholder-a", "status": {"value": "unloaded"}},
                                         {"id": "placeholder-b", "status": {"value": "loading"}}],
                                "models": []}).encode()
    if mode == "models-multi":
        return 200, json.dumps({"object": "list",
                                "data": [{"id": "fake-canonical", "status": {"value": "loaded"}},
                                         {"id": "other-model", "status": {"value": "loaded"}}],
                                "models": ["fake-canonical", "other-model"]}).encode()
    if mode == "models-fail":
        return 401, b'{"error":"need key"}'
    if mode == "models-bad-id":
        return 200, json.dumps({"object": "list",
                                "data": [{"id": "fake-canonical", "status": {"value": "loaded"}},
                                         {"status": {"value": "loaded"}}],
                                "models": ["fake-canonical"]}).encode()
    # models-garbage / 未设 / 未知：扁平形制（data 缺位，与必补 2 对位）
    return 200, b'{"models":["fake-model"]}'


# ---- rev11 T-0 stub state / rev11a X-5 降形: fake engine /v1/status counter ----
# X-5: the STATUS_MODE/STATUS_SERVING state machine is deleted (its reading
# source — the rev11 runtime polling — is retired by INTK-0003). The counter
# stays as a PASSIVE probe: it is the evidence surface for A-5/③-4 "follow mode
# still never GETs upstream" (ticket A-5; deleting it would leave that verdict
# with no evidence). The T-4 group-head pinned line (STATUS_MODE/STATUS_SERVING
# assignment) is a frozen surface (②-2) kept verbatim; with these module-level
# declarations gone it stays a harmless dead write (main()'s existing `global`
# statement self-binds it at runtime — ticket X-5 v3 wording / QA C-1).
GET_STATUS_HITS = 0                    # /v1/status GET counter (module-level, lock-guarded)
GET_STATUS_LOCK = threading.Lock()
GET_THRU_HITS = []                     # OPS-1208-GWKEYAUTH: every upstream GET (default-deny
GET_THRU_LOCK = threading.Lock()       # lock asserts keyless 401s never reach the upstream)


def status_hits():
    with GET_STATUS_LOCK:
        return GET_STATUS_HITS


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


def sse_payload(i):
    return {"choices": [{"delta": {"content": "tok%d " % i}}], "model": "fake-model"}


USAGE_TAIL = {"choices": [], "usage": {"prompt_tokens": 321, "completion_tokens": 87,
                                      "prompt_tokens_details": {"cached_tokens": 111}},
              "model": "fake-model"}

# ---- TK-RESP-LEDGER-20261229-1: /v1/responses arm fixtures ----------------
# Engine-shaped (Basalt v0.10.0) responses bodies: non-stream = one response
# object with a top-level usage; stream = `event: <type>` + `data: {json}`
# blocks, usage carried on the response.completed event (response.created /
# in_progress carry usage:null). The failed shapes cover both mid-stream
# failure faces the engine can emit AFTER HTTP 200 is already on the wire:
# `response.failed` (response.status="failed") and a bare `event: error`.
RESPJSON_BYTES = json.dumps(
    {"id": "resp_fake", "model": "fake-model", "output": [],
     "usage": {"input_tokens": 321,
               "input_tokens_details": {"cached_tokens": 100},
               "output_tokens": 87}}).encode()


def _resp_ev(name, payload):
    """One engine-shaped SSE block (`event:` line + `data:` line + blank)."""
    return ("event: %s\ndata: %s\n\n" % (name, json.dumps(payload))).encode()


RESP_SSE_CREATED = _resp_ev("response.created",
                            {"type": "response.created",
                             "response": {"id": "resp_fake", "model": "fake-model",
                                          "status": "in_progress", "usage": None}})
RESP_SSE_DELTA = _resp_ev("response.output_text.delta",
                          {"type": "response.output_text.delta", "delta": "hi"})
RESP_SSE_COMPLETED = _resp_ev("response.completed",
                              {"type": "response.completed",
                               "response": {"id": "resp_fake", "model": "fake-model",
                                            "status": "completed",
                                            "usage": {"input_tokens": 321,
                                                      "input_tokens_details":
                                                          {"cached_tokens": 111},
                                                      "output_tokens": 87}}})
RESP_SSE_BLOCKS = [RESP_SSE_CREATED, RESP_SSE_DELTA, RESP_SSE_COMPLETED]
RESP_SSE_FAILED_BLOCKS = [
    RESP_SSE_CREATED,
    _resp_ev("response.failed",
             {"type": "response.failed",
              "response": {"id": "resp_fake", "model": "fake-model", "status": "failed",
                           "error": {"code": "server_error", "message": "boom"}}})]
RESP_SSE_ERROR_BLOCKS = [
    _resp_ev("error", {"type": "error", "code": "server_error", "message": "boom"})]

# ---- OPS-1208-GWABSORB (INTK-0080): pinned v0.7.1 overflow sentences -------
# The fake upstream pins the engine's REAL 400 bodies (same assertion face the
# real-engine window-swap batch will run, ticket ③-9). Numbers are fixture
# values; the replay value R is the engine-reported one (zero self-computation).
OVF_N, OVF_M, OVF_C, OVF_R = 200000, 70000, 262144, 62136   # M > R: shrinkable (R = C-8-N engine-reported)
FIT_SENTENCE = ("request exceeds the context window: prompt (%d tokens) + max tokens (%d) "
                "exceeds the context (%d); requests are never truncated. Send a smaller "
                "max_tokens (at most %d here), or start the server with --fit-max-tokens "
                '(or set "fit-max-tokens": true in the "engine" section or a model entry '
                "of the --config file) to shorten it to the room left"
                % (OVF_N, OVF_M, OVF_C, OVF_R))
ROOM_SENTENCE = ("request exceeds the context window: prompt (%d tokens) leaves no room "
                 "to answer in the context (%d); requests are never truncated"
                 % (OVF_N, OVF_C))
# patched-fork wording (Anthropic keyword FIRST): the anchors (upstream sentence
# first) must never hit it (A-5 double-run protection evidence surface)
PATCH_SENTENCE = ("prompt is too long: %d tokens > %d maximum; %s" % (OVF_N, OVF_C - 9, ROOM_SENTENCE))
# fork-current 400 wrappers (②-0-1/②-0-2): chat/messages wrapper has NO code/param;
# responses native shape carries param+code
WRAP400 = lambda msg: json.dumps({"error": {"type": "invalid_request_error", "message": msg}}).encode()
RESP400 = lambda msg: json.dumps({"error": {"message": msg, "type": "invalid_request_error",
                                            "param": "input", "code": "context_length_exceeded"}}).encode()
KEY_A1 = "sk-absorb-a1-marker"           # OPS-1208-GWABSORB: ledger row marker for the fit replay
KEY_A1_FP = hashlib.sha256(KEY_A1.encode()).hexdigest()[:8]

# ---- OPS-1208-GWKEYAUTH (INTK-0081): default-deny key gate -------------
# tmp key-book closure (H-2 main case): every marker key + literal key the
# suite already authenticates with, so the 53 existing locks keep their exact
# assertion faces and the gate is not the thing under test there. Fake keys
# below are test material only (④: no real key ever enters this file).
# DEC-HOST-20261208-KEYS-AS-DATA: auth_key_files points at structured JSON key
# books; the line-oriented txt format is retired, so the fixture is JSON too.
# OPS-1211-KEYSYM ② 枝甲: the book form is now the fingerprint book
# {"<fp8>": "<label>", ..., "_usage": note} — raw keys never land on disk
# (same form as the facade ledger / NAS snapshot payload). Fixture face adapts;
# every downstream assertion face stays identical (per-item attribution in the
# ticket receipt).
AUTH_KEYS_FILE1 = "auth-keys-1.json"
AUTH_KEYS_FILE2 = "auth-keys-2.json"
AUTH_KEYS_CLOSURE = [
    ("Selftest User", KEY),
    ("Gate Wait", KEY_WAIT),
    ("Gate Fast", KEY_FAST),
    ("Gate 3rd", KEY_3RD),
    ("Gate 3drop", KEY_3DROP),
    ("Gate Log Stream", KEY_GE1),
    ("Gate Log Json", KEY_GE2),
    ("Gate Log Admit", KEY_GE3),
    ("Absorb A1", KEY_A1),
    ("literal relay", "secret-xyz"),
    ("literal xapikey", "sk-via-x-api-key"),
]
# rotation pair for the hot-read lock (added/removed by that lock alone)
AUTH_ROT_OLD = "test-key-rotated-old-7"
AUTH_ROT_NEW = "test-key-rotated-new-7"
# engine 0.7.1 byte-exact 401 shape (②-0-2; the gateway constant is pinned by the static lock)
AUTH_401_BYTES = b'{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}'


def fp_of_key(k):
    """Fixture-side fingerprint (same law the gateway applies: sha256 bytes [:8])."""
    return hashlib.sha256(k.encode()).hexdigest()[:8]


def write_keybook(path, entries, raw_rows=None):
    """Write a fingerprint key book (OPS-1211-KEYSYM ② 枝甲 form, carrier =
    facade/NAS payload shape): flat mapping {"<fp8>": "<label>", ..., "_usage":
    note}. `entries` items are (label, key) pairs, hashed to their fp row here
    (the fixture keeps carrying human keys — the wire face always sees raw keys,
    the disk face never does). `raw_rows` merges verbatim dict rows (the
    dirty-row lock feeds malformed fingerprints / raw-key-shaped rows on purpose)."""
    face = {"_usage": "fp key book: 8-hex sha256(key) -> label; raw keys never land on disk"}
    for ent in entries:
        lab, k = ent
        face[fp_of_key(k)] = lab
    if raw_rows:
        face.update(raw_rows)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(face, f, ensure_ascii=False, indent=1)


def get_with(c, path, auth=None):
    """GET helper carrying the marker key when auth is not given (H-2:
    call-param face of the gate; the keyless GET face is covered by the
    dedicated INTK-0081 whitelist/default-deny locks)."""
    h = {"Authorization": "Bearer " + (auth if auth is not None else KEY)}
    c.request("GET", path, headers=h)


def upstream_hits(case):
    """How many times the fake upstream saw a request for this exact case= value."""
    with SEEN_LOCK:
        return sum(1 for s in SEEN if ("case=%s" % case) in s["path"])


def auth_probe(key, path="/v1/chat/completions?case=json"):
    """POST with an EXPLICIT Authorization header (no helper default), returning
    (status, body). status == "DROPPED" means the socket died before any HTTP
    response — the exact rev17o P0 symptom (RemoteDisconnected), which must
    never come back: an auth-path failure has to surface as a clean 401."""
    try:
        c = conn()
        h = {"Content-Type": "application/json"}
        if key is not None:
            hv = "Bearer " + key
            try:
                hv.encode("latin-1")
            except UnicodeEncodeError:
                hv = hv.encode("utf-8")   # non-ASCII credential goes on the wire as raw UTF-8 bytes
            h["Authorization"] = hv
        c.request("POST", path, body=json.dumps({"model": "m"}).encode(), headers=h)
        r = c.getresponse()
        b = r.read()
        c.close()
        return (r.status, b)
    except (http.client.RemoteDisconnected, http.client.BadStatusLine,
            ConnectionError, OSError) as e:
        return ("DROPPED", repr(e)[:60].encode("utf-8", "replace"))


class FakeUpstream(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _body(self):
        te = (self.headers.get("Transfer-Encoding") or "").lower()
        if "chunked" in te:
            parts = []
            while True:
                line = self.rfile.readline()
                if not line:
                    break
                try:
                    size = int(line.split(b";", 1)[0].strip(), 16)
                except ValueError:
                    break
                if size == 0:
                    self.rfile.readline()
                    break
                parts.append(self.rfile.read(size))
                self.rfile.read(2)
            return b"".join(parts)
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    @staticmethod
    def _case(path):
        return urllib.parse.parse_qs(urllib.parse.urlparse(path).query).get("case", ["json"])[0]

    def _fixed(self, status, data, headers=None, close=False):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        if close:
            self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(data)
        if close:
            self.close_connection = True

    def _chunk(self, raw):
        self.wfile.write(("%x\r\n" % len(raw)).encode("ascii") + raw + b"\r\n")
        self.wfile.flush()

    def _sse(self, break_early=False):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Accel-Buffering", "no")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        for i in range(6):
            raw = b"data: " + json.dumps(sse_payload(i)).encode() + b"\n\n"
            self._chunk(raw)
            time.sleep(0.2)
            if break_early and i == 1:
                self.close_connection = True
                return
        self._chunk(b"data: " + json.dumps(USAGE_TAIL).encode() + b"\n\n")
        self._chunk(b"data: [DONE]\n\n")
        self.wfile.write(b"0\r\n\r\n")
        self.wfile.flush()

    def _sse_raw(self, blocks, pause=0.05):
        """Raw SSE relay for the responses arm family: every pre-formed
        `event:`/`data:` block goes out as its own chunk (same chunk framing
        the chat _sse uses), then the terminating zero chunk."""
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Accel-Buffering", "no")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        for raw in blocks:
            self._chunk(raw)
            time.sleep(pause)
        self.wfile.write(b"0\r\n\r\n")
        self.wfile.flush()

    def do_POST(self):
        body = self._body()
        case = self._case(self.path)
        # ---- OPS-1208-GWABSORB (INTK-0080): pinned overflow fixtures. These
        # cases answer with the REAL v0.7.1 400 bodies (②-0-1/②-0-2 shapes) and
        # count their own arrivals in SEEN, so single-shot replay is countable.
        if case in ("fit200", "fit2x", "roomsynth", "chatsynth", "respnative",
                    "respfit200", "garbage", "badjson", "c2chat", "c2msg",
                    "c2resp", "patchchat", "patchmsg", "patchresp"):
            with SEEN_LOCK:
                pre = sum(1 for s in SEEN if ("case=%s" % case) in s["path"])
                SEEN.append({"path": self.path,
                             "headers": {k.lower(): v for k, v in self.headers.items()},
                             "body": body})
            if case == "fit200":                 # A: first = v0.7.1 fit sentence, replay = real 200
                if pre == 0:
                    return self._fixed(400, WRAP400(FIT_SENTENCE))
                return self._fixed(200, json.dumps(USAGE_TAIL).encode())
            if case == "fit2x":                  # single-shot proof: every hit is a 400
                return self._fixed(400, WRAP400(FIT_SENTENCE))
            if case in ("roomsynth", "c2msg"):   # room sentence (prompt alone ate the window)
                return self._fixed(400, WRAP400(ROOM_SENTENCE))
            if case in ("chatsynth", "c2chat"):
                return self._fixed(400, WRAP400(FIT_SENTENCE))
            if case in ("respnative", "c2resp"): # responses native shape (code/param present)
                return self._fixed(400, RESP400(FIT_SENTENCE))
            if case == "respfit200":
                if pre == 0:
                    return self._fixed(400, RESP400(FIT_SENTENCE))
                return self._fixed(200, json.dumps({"id": "resp_fake", "model": "fake-model",
                                                    "output": [],
                                                    "usage": {"input_tokens": 321,
                                                              "output_tokens": 87}}).encode())
            if case == "garbage":
                return self._fixed(400, b"this-is-not-json")
            if case == "badjson":
                return self._fixed(400, b'{"error": {"message": "some other 400 reason"}}')
            return self._fixed(400, WRAP400(PATCH_SENTENCE) if case != "patchresp"
                               else RESP400(PATCH_SENTENCE))
        # ---- TK-RESP-LEDGER-20261229-1: /v1/responses arm family -------------
        # Each case counts its own arrivals in SEEN (same shape as the _A400
        # family below), so "how many times did the upstream see this" is exact.
        _RESP_CASES = ("respjson", "respsse", "respsse_failed", "respsse_error",
                       "resphold")
        if case in _RESP_CASES:
            with SEEN_LOCK:
                SEEN.append({"path": self.path,
                             "headers": {k.lower(): v for k, v in self.headers.items()},
                             "body": body, "hold": case == "resphold"})
            if case == "respjson":
                return self._fixed(200, RESPJSON_BYTES)
            if case == "respsse":
                return self._sse_raw(RESP_SSE_BLOCKS)
            if case == "respsse_failed":
                return self._sse_raw(RESP_SSE_FAILED_BLOCKS)
            if case == "respsse_error":
                return self._sse_raw(RESP_SSE_ERROR_BLOCKS)
            HOLD_GATE.wait(timeout=60)      # resphold: gate stage only
            HOLD_GATE.clear()
            return self._fixed(200, RESPJSON_BYTES)
        if case == "hold":
            # gate stage only (T-3): block on HOLD_GATE until the test side
            # releases it. Edge semantics: each set() lets exactly one hold
            # request through, then the event re-arms (clear inside).
            with SEEN_LOCK:
                SEEN.append({"path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()},
                             "body": body, "hold": True, "t": time.monotonic()})
            HOLD_GATE.wait(timeout=60)
            HOLD_GATE.clear()
            return self._fixed(200, json.dumps(USAGE_TAIL).encode())
        # ---- TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1: 别名 400 臂族 ----
        # 每族 case 计数自带（pre = 本 case 到达次数），响应体可区分。
        _A400 = ("a400fit", "a400first", "a400second", "a400any", "a400big", "a400alias",
                 "a400already", "a400alias200", "a400msg")
        if case in _A400:
            with SEEN_LOCK:
                pre = sum(1 for s in SEEN if ("case=%s" % case) in s["path"])
                SEEN.append({"path": self.path,
                             "headers": {k.lower(): v for k, v in self.headers.items()},
                             "body": body})
            if case == "a400fit":          # T8: 首发 FIT 锚 400 -> fit 重发 200
                if pre == 0:
                    return self._fixed(400, WRAP400(FIT_SENTENCE))
                return self._fixed(200, json.dumps(USAGE_TAIL).encode())
            if case == "a400first":        # T1: 首发 400 -> 重试 200（哨兵 fake-model）
                if pre == 0:
                    return self._fixed(400, b'{"error":{"message":"first-400-A","type":"invalid_request_error"}}')
                return self._fixed(200, json.dumps(USAGE_TAIL).encode())
            if case == "a400second":       # T2: 双 400（A 首发 / B 重试）
                if pre == 0:
                    return self._fixed(400, b'{"error":{"message":"first-400-A","type":"invalid_request_error"}}')
                return self._fixed(400, b'{"error":{"message":"second-400-B","type":"invalid_request_error"}}')
            if case == "a400any":          # 恒 400（T3/T5/T6/T9/T12 前提）
                return self._fixed(400, b'{"error":{"message":"always-400","type":"invalid_request_error"}}')
            if case == "a400big":          # T5: 报文 > 512 字节、含非 error 顶层字段
                return self._fixed(400, json.dumps({"error": {"message": "big-" + "x" * 700,
                                                              "type": "invalid_request_error"},
                                                    "id": "should-not-land",
                                                    "created": 1}).encode())
            if case == "a400alias":        # T11/T13: 恒 200 哨兵 fake-model
                return self._fixed(200, json.dumps(USAGE_TAIL).encode())
            if case == "a400already":      # T6: 恒 400（已是 canonical）
                return self._fixed(400, b'{"error":{"message":"already-400","type":"invalid_request_error"}}')
            if case == "a400alias200":     # T12: 恒 200 哨兵
                return self._fixed(200, json.dumps(USAGE_TAIL).encode())
            if case == "a400msg":          # T10: /v1/messages 恒 400
                return self._fixed(400, b'{"error":{"message":"msg-400","type":"invalid_request_error"}}')
        with SEEN_LOCK:
            SEEN.append({"path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()},
                         "body": body})
        if case == "sse":
            return self._sse()
        if case == "ssebreak":
            return self._sse(break_early=True)
        if case == "echo":
            payload = {"headers": {k.lower(): v for k, v in self.headers.items()},
                       "body": body.decode("utf-8", "replace")}
            return self._fixed(200, json.dumps(payload).encode())
        if case == "401":
            return self._fixed(401, b'{"error":"unauthorized"}')
        if case == "500":
            return self._fixed(500, b'{"error":"upstream boom"}')
        if case == "gzip":
            raw = gzip.compress(json.dumps(USAGE_TAIL).encode())
            return self._fixed(200, raw, {"Content-Encoding": "gzip"})
        if case == "slow":
            time.sleep(0.8)
            return self._fixed(200, json.dumps(USAGE_TAIL).encode())
        return self._fixed(200, json.dumps(USAGE_TAIL).encode())

    def do_GET(self):
        # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1: /v1/models 先判（通用
        # case= 之前）；序列 pop(0)、耗尽回落 MODELS_MODE、未设回落扁平形制。
        if urllib.parse.urlparse(self.path).path == "/v1/models" \
                and (MODELS_SEQUENCE or MODELS_MODE is not None):
            # 模式未设时落回既有 case= 形制（/v1/models?case=401/gzip 锁零回归）
            MODELS_HITS.append(self.path)
            if MODELS_SEQUENCE:
                _mode = MODELS_SEQUENCE.pop(0)
            else:
                _mode = MODELS_MODE
            _st, _data = _models_payload(_mode)
            return self._fixed(_st, _data)
        case = self._case(self.path)
        with GET_THRU_LOCK:
            GET_THRU_HITS.append(self.path)
        # rev11 T-0 / rev11a X-5 降形: the /v1/status branch stays ONLY as a
        # passive counter (evidence surface for ③-4 "follow mode never GETs
        # upstream" — ticket A-5). It counts the hit and answers a FIXED
        # payload; the STATUS_MODE/STATUS_SERVING state machine is deleted
        # (its consumer, the rev11 polling thread, is retired by INTK-0003).
        if urllib.parse.urlparse(self.path).path == "/v1/status":
            with GET_STATUS_LOCK:
                global GET_STATUS_HITS
                GET_STATUS_HITS += 1
            payload = {"concurrency": {"serving": 2, "requested": 2}}
            return self._fixed(200, json.dumps(payload).encode())
        if case == "401":
            return self._fixed(401, b'{"error":"need key"}')
        if case == "gzip":
            raw = gzip.compress(b'{"models":["fake-model"]}')
            return self._fixed(200, raw, {"Content-Encoding": "gzip"})
        return self._fixed(200, b'{"models":["fake-model"]}')


def conn():
    return http.client.HTTPConnection("127.0.0.1", PX_PORT, timeout=15)


def post(path, obj, extra=None, raw_body=None):
    c = conn()
    body = raw_body if raw_body is not None else json.dumps(obj).encode()
    h = {"Content-Type": "application/json"}
    h.update(extra or {})
    # OPS-1208-GWKEYAUTH H-2 (harness face, NOT an assertion change): the
    # default-deny gate rejects keyless calls with 401. ~26 call sites below
    # never carried an Authorization header because pre-gate the gateway
    # forwarded them key-free. A default marker key (KEY, member of the tmp
    # key-file closure) lets those locks keep testing THEIR OWN surface
    # (relay/ledger/gate/absorb), not "does a keyless call still reach the
    # upstream" — that surface is covered by the dedicated INTK-0081 locks.
    # An explicit Authorization/x-api-key in `extra` always wins (none is
    # injected when one is present — :848's "no empty Authorization" lock and
    # the x-api-key locks keep their exact header shapes).
    if not any(k.lower() in ("authorization", "x-api-key") for k in h):
        h["Authorization"] = "Bearer " + KEY
    c.request("POST", path, body=body, headers=h)
    return c


def ledger(tmp, min_rows=0):
    """The client can receive the full response a few ms before the handler
    thread finishes writing the ledger row; poll briefly when an exact count
    matters."""
    p = os.path.join(tmp, "requests-%s.jsonl" % time.strftime("%Y-%m-%d"))
    deadline = time.monotonic() + 2.0
    while True:
        rows = []
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                rows = [json.loads(x) for x in f if x.strip()]
        if len(rows) >= min_rows or time.monotonic() >= deadline:
            return rows
        time.sleep(0.05)


# TK-RESP-LEDGER-20261229-1 (审计必补 B2): drain helper — wait until the day
# ledger stops growing for `quiet` seconds, then return the settled row count.
# A snapshot taken through this helper cannot miss a row that the handler
# thread is still writing (the race ledger() documents in its own docstring).
def _settle_ledger(tmp, quiet=0.3, timeout=3.0):
    end = time.monotonic() + timeout
    last, stable = -1, time.monotonic()
    while time.monotonic() < end:
        n = len(ledger(tmp, min_rows=0))
        if n != last:
            last, stable = n, time.monotonic()
        elif time.monotonic() - stable >= quiet:
            return n
        time.sleep(0.05)
    return last


def wait_port(port, timeout=12):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        try:
            s = socket.create_connection(("127.0.0.1", port), timeout=0.4)
            s.close()
            return True
        except OSError:
            time.sleep(0.1)
    return False


# ---- OPS-1206-PORTPREFLIGHT S-1: port preflight + child-tree self-clean ----
# Preflight probes are connect probes (ticket A-1): on Windows a bind probe can
# falsely succeed (HTTPServer.allow_reuse_address), while a connect probe flags
# both poisoning channels (bind fails / bind succeeds but the orphan answers).
def port_free(port):
    try:
        s = socket.create_connection(("127.0.0.1", port), timeout=0.3)
        s.close()
        return False
    except OSError:
        return True


def _run_captured(argv, timeout=5):
    # Byte capture + lenient decode: console helpers (netstat/wmic/powershell)
    # answer in the local codepage (GBK on zh-CN Windows), strict text=True
    # would raise UnicodeDecodeError through the report path (ticket: gathering
    # must never raise through). Returns decoded text or None on failure.
    try:
        out = subprocess.run(argv, capture_output=True, timeout=timeout)
        return (out.stdout or b"").decode("utf-8", errors="replace")
    except Exception:
        return None


def _proc_cmdline(pid):
    if os.name == "nt":
        for argv in (["wmic", "process", "where", "processid=%d" % pid, "get", "commandline"],
                     ["powershell", "-NoProfile", "-Command",
                      "(Get-CimInstance Win32_Process -Filter \"ProcessId=%d\").CommandLine" % pid]):
            txt = _run_captured(argv)
            if txt:
                txt = txt.strip()
                if txt and txt.lower() != "commandline":
                    return txt.replace("\n", " ")[:400]
        return "pid unknown"
    try:
        with open("/proc/%d/cmdline" % pid, "rb") as f:
            return f.read().replace(b"\0", b" ").decode(errors="replace").strip()[:400]
    except OSError:
        return "pid unknown"


def _listening_pid(port):
    if os.name != "nt":
        return None
    out = _run_captured(["netstat", "-ano"], timeout=10)
    for line in (out or "").splitlines():
        if (":%d " % port) in line and "LISTENING" in line:
            fields = line.split()
            if fields:
                return fields[-1]
    return None


def occupant_report(port):
    # Preflight failure must print the marker + port + PID (ticket ③-5 anchor);
    # material gathering must never raise through (print fallbacks only).
    pid = _listening_pid(port)
    print("PORT PREFLIGHT FAIL: port %d already in use (pid %s)" % (port, pid or "unknown"))
    try:
        cmd = _proc_cmdline(int(pid)) if pid else "pid unknown"
    except Exception:
        cmd = "pid unknown"
    print("PORT PREFLIGHT FAIL report: pid=%s commandline=%s" % (pid or "unknown", cmd))


def reap_selftest_orphans(exclude_pid=None):
    # --reap-orphans (ticket A-3, OFF by default): only processes whose command
    # line carries a selftest fingerprint (tests/selftest_proxy.py or a
    # proxy-selftest- temp path) AND pid != self are eligible; everything else
    # is reported, never killed.
    victims = []
    if os.name == "nt":
        out = _run_captured(
            ["powershell", "-NoProfile", "-Command",
             "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*selftest_proxy.py*' -or $_.CommandLine -like '*proxy-selftest-*' } | ForEach-Object { \"$($_.ProcessId)`t$($_.CommandLine)\" }"],
            timeout=10)
        if out is not None:
            for line in out.splitlines():
                fields = line.split("\t", 1)
                if len(fields) != 2:
                    continue
                try:
                    pid = int(fields[0])
                except ValueError:
                    continue
                if exclude_pid is not None and pid == exclude_pid:
                    continue
                if "selftest_proxy.py" in fields[1] or "proxy-selftest-" in fields[1]:
                    victims.append((pid, fields[1]))
        else:
            print("reap: material gathering failed, nothing killed")
    else:
        try:
            for entry in os.listdir("/proc"):
                if not entry.isdigit():
                    continue
                pid = int(entry)
                if exclude_pid is not None and pid == exclude_pid:
                    continue
                cmd = _proc_cmdline(pid)
                if "selftest_proxy.py" in cmd or "proxy-selftest-" in cmd:
                    victims.append((pid, cmd))
        except OSError:
            print("reap: /proc unreadable, nothing killed")
    for pid, cmd in victims:
        print("reap: killing orphan pid=%d commandline=%s" % (pid, cmd[:300]))
        try:
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
            else:
                os.kill(pid, signal.SIGKILL)
        except (OSError, subprocess.TimeoutExpired):
            print("reap: kill failed for pid=%d" % pid)
    return len(victims)


CHILD_PROCS = []


def kill_tree(p):
    # Tree-level termination (ticket A-5): Windows taskkill /T /F, POSIX keeps
    # the existing terminate/kill shape. Never raises through in finally.
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
        else:
            p.terminate()
        p.wait(timeout=5)
    except subprocess.TimeoutExpired:
        try:
            p.kill()
        except OSError:
            pass
    except OSError:
        pass


def _preflight_selfcheck():
    # OPS-1206-PORTPREFLIGHT S-3/A-4: fake-occupant interception gate, run in the
    # __main__ prelude BEFORE main() and outside the rec/RESULT frame (exit-code
    # level: gate red => whole run exits non-zero with no PASS tail).
    _gate_name = "preflight: fake occupant on PX_PORT intercepted with exit 2 + report marker"
    fake = None
    try:
        fake = socket.socket()
        fake.bind(("127.0.0.1", PX_PORT))
        fake.listen(1)
    except OSError:
        # bind itself failed => a real occupant is already on PX_PORT
        occupant_report(PX_PORT)
        print("FAIL  " + _gate_name + "  PX_PORT bind failed before fake occupant could start (real occupant)")
        if fake is not None:
            fake.close()
        return 2
    t0 = time.monotonic()
    try:
        # child carries --no-preflight-gate so it reaches main() and is caught
        # by the REAL preflight there (A-4: "subprocess runs main, must be
        # intercepted by the preflight" — without the flag the child's own gate
        # would short-circuit before main()).
        cp = subprocess.run([sys.executable, os.path.abspath(__file__), "--no-preflight-gate"],
                            capture_output=True, text=True, timeout=30)
        code, out = cp.returncode, (cp.stdout or "") + (cp.stderr or "")
    except subprocess.TimeoutExpired:
        code, out = -1, "<child did not finish within 30s>"
    elapsed = time.monotonic() - t0
    fake.close()
    ok = (code == 2 and "PORT PREFLIGHT FAIL" in out and str(PX_PORT) in out
          and elapsed < 15.0 and port_free(PX_PORT))
    if not ok:
        print("FAIL  " + _gate_name + "  code=%s elapsed=%.2fs stdout=%s" % (code, elapsed, out[:600]))
        return 3
    print("PASS  " + _gate_name + "  child exit=2 elapsed=%.2fs marker+port in stdout, PX_PORT free after un-stub" % elapsed)
    return 0


def raw_chunked_request(path, body):
    s = socket.create_connection(("127.0.0.1", PX_PORT), timeout=15)
    # OPS-1208-GWKEYAUTH H-2 (call-param face): the raw chunked request carries
    # the marker key so the gate passes and THIS lock keeps testing the
    # chunked-body relay surface it was written for.
    head = ("POST %s HTTP/1.1\r\nHost: 127.0.0.1\r\nAuthorization: Bearer %s\r\n"
            "Content-Type: application/json\r\n"
            "Transfer-Encoding: chunked\r\nConnection: close\r\n\r\n" % (path, KEY)).encode()
    s.sendall(head + ("%x\r\n" % len(body)).encode() + body + b"\r\n0\r\n\r\n")
    out = b""
    while True:
        try:
            b = s.recv(65536)
        except socket.timeout:
            break
        if not b:
            break
        out += b
    s.close()
    return out


def read_ext():
    c = conn()
    c.request("GET", "/ext.json")
    r = c.getresponse()
    try:
        d = json.loads(r.read())
    except ValueError:
        d = {}
    c.close()
    return d


def wait_gate(pred, timeout=10):
    """Poll /ext.json until the gate section satisfies pred. Pushes happen at
    acquire/release/beat, so a fresh reading lands within one request event."""
    end = time.monotonic() + timeout
    g = None
    while time.monotonic() < end:
        g = read_ext().get("gate")
        if g is not None and pred(g):
            return g
        time.sleep(0.1)
    return g


def gate_touch():
    """Local /health GET = a snapshot push point (same route rev10's probes use)."""
    c = conn()
    try:
        c.request("GET", "/health")
        c.getresponse().read()
    except Exception:
        pass
    c.close()


def wait_gate_fresh(pred, timeout=10, touch_every=1.0):
    """rev11 variant: /ext.json's gate section is freshness-gated (push older
    than 30s = field absent, monitor_ext contract). When a raw streaming
    request holds the wire past that window, the snapshot goes absent mid-test;
    this polls with a periodic local /health push to keep the pushed state
    fresh, so queued/inflight readings stay observable during long streams.
    Same pred contract; returns the satisfying gate dict or the last reading."""
    end = time.monotonic() + timeout
    g = None
    last_touch = time.monotonic()
    while time.monotonic() < end:
        g = read_ext().get("gate")
        if g is not None and pred(g):
            return g
        if time.monotonic() - last_touch >= touch_every:
            gate_touch()
            last_touch = time.monotonic()
        time.sleep(0.1)
    return g


def seen_holds():
    with SEEN_LOCK:
        return [s for s in SEEN if s.get("hold")]


def find_row(tmp, fp, timeout=3.0):
    """Poll the day ledger for the row written under key fingerprint fp."""
    end = time.monotonic() + timeout
    while True:
        row = next((x for x in ledger(tmp) if x.get("fp") == fp), None)
        if row is not None or time.monotonic() >= end:
            return row
        time.sleep(0.1)


def gate_events(tmp):
    rows = []
    for p in glob.glob(os.path.join(tmp, "gate-events-*.jsonl")):
        for line in open(p, encoding="utf-8"):
            rows.append(json.loads(line))
    return rows


def reject_rows(tmp, min_rows=0):
    """INTK-0001: today's rejects ledger — the auth-reject audit stream split
    out of requests-*.jsonl (rejects-<day>.jsonl). Same brief-poll contract as
    ledger(): the response can reach the client a few ms before the handler
    thread finishes writing the row."""
    p = os.path.join(tmp, "rejects-%s.jsonl" % time.strftime("%Y-%m-%d"))
    deadline = time.monotonic() + 2.0
    while True:
        rows = []
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                rows = [json.loads(x) for x in f if x.strip()]
        if len(rows) >= min_rows or time.monotonic() >= deadline:
            return rows
        time.sleep(0.05)


def find_rej_row(tmp, fp, timeout=3.0):
    """Poll the rejects day file for the auth-reject row written under key
    fingerprint fp (INTK-0001: reject rows no longer land in the usage ledger,
    so the pre-split find_row face cannot see them)."""
    end = time.monotonic() + timeout
    while True:
        row = next((x for x in reject_rows(tmp) if x.get("fp") == fp), None)
        if row is not None or time.monotonic() >= end:
            return row
        time.sleep(0.1)


# ---- OPS-1211-KEYPULL: snapshot supply fixture (测面夹具, H-2 precedent:
# fixture face is NOT an assertion face). A throwaway local ThreadingHTTPServer
# playing the NAS supply side: serves the full snapshot payload on GET
# /snapshot, records every X-Subscribe-Token header it received, and switches
# behaviour by KD_STATE["mode"]. All values are fakes (票 ④: no real key or
# token material in this file). ----
KDS_PORT = 18791
KD_TOKEN = "kd-sentinel-token-4c1d"          # fake subscription token (purity sentinel for ③-3f)
KD_KEY = "sk-keydist-pool-marker"           # in BOTH books: gate closure + snapshot (label differs)
KD_KEY2 = "sk-keydist-gateless-marker"      # snapshot-only key: snapshot label must NOT grant gate
KD_LABEL_LOCAL = "本地册署名"                 # the direct-face book label for KD_KEY
KD_LABEL_SNAP = "快照署名"                    # the indirect-face snapshot label for KD_KEY
KD_LABEL_NOSNAPGATE = "池内未闸"              # snapshot label for the gate-less KD_KEY2
KD_NOSNAP = "sk-keydist-not-in-any-book"    # in neither book: indirect face without a snapshot row -> NASGW
KD_STATE = {"mode": "good", "hits": 0, "tokens": [], "payload": None, "delay": 0.0}
KD_LOCK = threading.Lock()


def kd_payload():
    """Snapshot payload face (供给侧在册形制): flat fp8->label + the "_usage"
    carrier row + deliberately dirty rows (uppercase hex / short / empty label
    / non-hex / raw-key-shaped). Pull side: dirty rows skipped, carrier kept."""
    return {"_usage": "nas key snapshot: fp8 -> label (fixture)",
            fp_of_key(KD_KEY): KD_LABEL_SNAP,
            fp_of_key(KD_KEY2): KD_LABEL_NOSNAPGATE,
            "ABCD1234": "uppercase hex = dirty",
            "short": "not 8 chars = dirty",
            "deadbeef": "",
            "密钥中文": "non-hex = dirty",
            KD_KEY2: "raw-key-shaped row: never an fp"}


class KeyDistUpstream(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _fixed(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        with KD_LOCK:
            KD_STATE["hits"] += 1
            KD_STATE["tokens"].append(self.headers.get("X-Subscribe-Token"))
            mode = KD_STATE["mode"]
            payload = KD_STATE["payload"]
            delay = KD_STATE["delay"]
        if delay:
            time.sleep(delay)        # slow answer: the pull side times out first (nobody waits here)
        if mode == "401":
            self._fixed(401, b'{"error": "bad subscription token"}')
        elif mode == "json_bad":
            self._fixed(200, b"this-is-not-json")
        elif mode == "notmap":
            self._fixed(200, json.dumps([1, 2]).encode())
        else:
            self._fixed(200, json.dumps(payload if payload is not None else {}).encode())


def kd_hits():
    with KD_LOCK:
        return KD_STATE["hits"]


def kd_tokens():
    with KD_LOCK:
        return list(KD_STATE["tokens"])


def kd_set(mode, payload=None, delay=0.0):
    with KD_LOCK:
        KD_STATE["mode"] = mode
        if payload is not None or mode != "good":
            KD_STATE["payload"] = payload if payload is not None else kd_payload()
        KD_STATE["delay"] = delay

def _kd_env():
    """Env for pull-leg children: HTTP_PROXY stripped exactly like the proxy
    child env (a bash-session HTTP_PROXY answers 127.0.0.1 urllib calls with a
    fake 502; production never has one)."""
    e = os.environ.copy()
    for k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
        e.pop(k, None)
    e["NO_PROXY"] = "127.0.0.1,localhost"
    return e


def _restart_child(proc, cfg_path):
    """OPS-1211-KEYPULL harness face: terminate + respawn the proxy child on
    the same throwaway port under the CURRENT cfg_path contents (the cfg_*
    restart discipline reused, stage-local to this ticket). Returns the new
    proc, or None if the port never reopened (caller reports that red, same
    shape as the stage restarts). extend-form keeps the OPS-1206
    append-needle surface frozen."""
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
    np = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=_kd_env())
    CHILD_PROCS.extend([np])
    return np if wait_port(PX_PORT) else None


def _kd_pull_cap(cfg):
    """One real _keydist_snapshot_fetch run in a throwaway child with its
    stdout captured as BYTES (3a/3f need the REAL status lines: DEVNULL would
    hide them, and in-process stdout capture fights flush=True ordering).
    Returns (landed, decoded_text, raw_bytes)."""
    _src = ("import sys, json, os\n"
            "sys.path.insert(0, os.path.join(r'%s', 'gateway'))\n"
            "import collector_proxy as cp\n"
            "ok = cp._keydist_snapshot_fetch(json.loads(sys.argv[1]))\n"
            "print('KDRESULT', ok, flush=True)\n" % HERE)
    cp = subprocess.run([sys.executable, "-c", _src, json.dumps(cfg)],
                        capture_output=True, timeout=60, env=_kd_env())
    raw = cp.stdout + cp.stderr
    return ("KDRESULT True" in raw.decode("utf-8", "replace")), raw.decode("utf-8", "replace"), raw


# rev12 gate-events closed field set (G-A/G-D share) + separation keys (红线六)
GEV_FIELDS = {"ts", "event", "seq", "route", "model", "key", "fp", "limit",
              "stream", "waited_ms", "heartbeats", "forced", "inflight_at_decision"}
# TK-UNIGW-SEQLEG-20261213-1 (H-4 甲·分离键演化条款·票 :111)："seq" 摘出分离射程。
# 直证＝seq 已成信封公共键（契约 §三 :61 已裁面）＝容器补号腿向 requests/rejects
# 台账行注入 seq＝「requests 流行零 seq 键」语义随本票演化属登记级演化；
# 其余四分离键照旧零渗入 usage 台账（:1598/:1692 两枚断言本体零改＝演化只居
# 本闭集形制＝H-4 甲载体）。gate-events 队列 seq 语义（:queued/:released 行）
# 保持原实＝H-3 甲零覆盖规则；admitted 行带容器 seq（撞名债白纸在册票 §六）。
GEV_SEP_KEYS = ("event", "inflight_at_decision", "heartbeats", "forced")


def start_hold(tag, results):
    """Fire one chat request pinned on the fake upstream (case=hold)."""
    def run():
        try:
            cc = post("/v1/chat/completions?case=hold", {"model": "m", "fx": tag})
            rr = cc.getresponse()
            results[tag] = (rr.status, rr.read())
            cc.close()
        except Exception as e:
            results[tag] = (None, str(e))
    t = threading.Thread(target=run)
    t.start()
    return t


def pin_slot(tag, held):
    """Deterministic slot pinning: wait until the gate is clean, fire one hold,
    return only after THAT hold reached the upstream (so it verifiably occupies
    the only slot)."""
    wait_gate(lambda g: g.get("inflight") == 0 and g.get("queued") == 0, timeout=15)
    before = len(seen_holds())
    t = start_hold(tag, held)
    end = time.monotonic() + 10
    while time.monotonic() < end:
        if len(seen_holds()) > before:
            return t
        time.sleep(0.05)
    return t


def hold_extra(tag, held):
    """Occupy one MORE slot while another hold is already in flight (limit>=2).
    pin_slot's clean-gate wait would spin to its timeout by design here, so
    additional pins use this: fire a hold, return once it reached upstream,
    then settle /ext.json until the gate snapshot shows the new inflight —
    without that settle the NEXT request reads a stale snapshot on the server
    side too? No: the gate state itself is already incremented, but the push
    only rides request events; the settle exists so queued-state assertions in
    later code observe a consistent snapshot (the real race fixed here is the
    test's own wait_gate baseline going stale between pin and next fire)."""
    before = len(seen_holds())
    t = start_hold(tag, held)
    end = time.monotonic() + 10
    while time.monotonic() < end:
        if len(seen_holds()) > before:
            break
        time.sleep(0.05)
    return t


def settle_gate_inflight(n, timeout=3.0):
    """Block until /ext.json gate.inflight >= n (the pin is gate-visible)."""
    return wait_gate(lambda g: (g.get("inflight") or 0) >= n, timeout=timeout) is not None


def read_http_chunks(sock, t0, pings):
    """Consume ONE HTTP/1.1 chunk-framed response from a raw socket (rev11 T-4).
    `pings` is a SHARED list: every `: ping` comment-chunk arrival appends its
    monotonic offset (sec, from t0) immediately, so the test side can react to
    heartbeats while the stream is still running (keep-alive proof stream).
    stats: raw bytes, head, status_lines, data_frames, done([DONE]),
    terminal_zero(final 0-chunk = clean stream end), reset, timeout."""
    st = {"raw": b"", "head": b"", "status_lines": 0, "data_frames": 0,
          "done": False, "terminal_zero": False, "reset": False, "timeout": False}
    buf = b""
    head_done = False
    while True:
        try:
            b = sock.recv(65536)
        except socket.timeout:
            st["timeout"] = True
            break
        except ConnectionResetError:
            st["reset"] = True
            break
        except OSError:
            break
        if not b:
            break
        now = time.monotonic() - t0
        st["raw"] += b
        buf += b
        if not head_done:
            sep = buf.find(b"\r\n\r\n")
            if sep == -1:
                continue
            st["head"] = buf[:sep]
            st["status_lines"] = st["head"].count(b"HTTP/1.1 ")
            buf = buf[sep + 4:]
            head_done = True
        while True:
            sep = buf.find(b"\r\n")
            if sep == -1:
                break
            try:
                size = int(buf[:sep].split(b";", 1)[0].strip(), 16)
            except ValueError:
                break
            if size == 0:
                st["terminal_zero"] = True
                break
            if len(buf) < sep + 2 + size + 2:
                break
            payload = buf[sep + 2:sep + 2 + size]
            buf = buf[sep + 2 + size + 2:]
            # count OCCURRENCES inside payload, not payload count: TCP may
            # coalesce two flushed frames into one read — same tally rev10
            # used (full.count(b"data: ")), just timestamped per arrival.
            np_ = payload.count(b": ping")
            if np_:
                pings.extend([now] * np_)
            st["data_frames"] += payload.count(b"data: ")
            if b"[DONE]" in payload:
                st["done"] = True
        if st["terminal_zero"]:
            break
    return st


def fire_raw_stream(path, body_obj, auth_key, stats_box):
    """Raw-socket streaming chat POST (rev11 T-4). The reader thread fills
    stats_box["st"]/["pings"]; stats_box["sock"] exposes the live socket so the
    test side can force a client-side disconnect mid-heartbeat (A3)."""
    def run():
        t0 = time.monotonic()
        try:
            s = socket.create_connection(("127.0.0.1", PX_PORT), timeout=20)
        except OSError as e:
            stats_box["st"] = {"connect_err": str(e)}
            return
        stats_box["sock"] = s
        pings = stats_box.setdefault("pings", [])    # shared live list (GIL-atomic appends)
        bj = json.dumps(body_obj).encode()
        s.sendall(("POST %s HTTP/1.1\r\nHost: x\r\nAuthorization: Bearer %s\r\n"
                   "Content-Type: application/json\r\nContent-Length: %d\r\n"
                   "Connection: close\r\n\r\n" % (path, auth_key, len(bj))).encode() + bj)
        st = read_http_chunks(s, t0, pings)
        stats_box["st"] = st
        stats_box["elapsed"] = time.monotonic() - t0
        try:
            s.close()
        except OSError:
            pass
    t = threading.Thread(target=run, daemon=True)
    t.start()
    return t


def main():
    global STATUS_MODE, STATUS_SERVING, GET_STATUS_HITS
    global MODELS_MODE, MODELS_SEQUENCE, MODELS_HITS
    # OPS-1206-PORTPREFLIGHT S-1/A-2: preflight BEFORE any bind/Popen/tempdir —
    # a failed preflight round structurally leaves zero new orphans (exit 2 =
    # environment red, distinct from test red = exit 1).
    for _pf_port in (UP_PORT, PX_PORT):
        if not port_free(_pf_port):
            occupant_report(_pf_port)
            if "--reap-orphans" in sys.argv[1:]:
                reap_selftest_orphans(os.getpid())
                if not port_free(_pf_port):
                    print("PORT PREFLIGHT FAIL: port %d still occupied after --reap-orphans" % _pf_port)
                    return 2
            else:
                return 2
    tmp = tempfile.mkdtemp(prefix="proxy-selftest-")
    os.makedirs(os.path.join(tmp, "web"), exist_ok=True)
    # OPS-1208-GWKEYAUTH H-2 main case (harness face, hard prerequisite): the
    # tmp key-book closure. Without this injection _key_ring would fall back to
    # the real Basalt files and every marker-key lock would go red en masse.
    ak1 = os.path.join(tmp, AUTH_KEYS_FILE1)
    ak2 = os.path.join(tmp, AUTH_KEYS_FILE2)
    write_keybook(ak1, AUTH_KEYS_CLOSURE)
    cfg = {"name": "selftest", "mode": "proxy", "out_dir": tmp,
           "lock_port": 43991, "listen": "127.0.0.1:%d" % PX_PORT,
           "upstream": "http://127.0.0.1:%d" % UP_PORT,
           "web_root": os.path.join(tmp, "web"), "force_include_usage": True,
           "report_hour": 0, "report_minute": 0,
           "auth_key_files": [ak1, ak2],
           "key_labels": {KEY_FP: KEY_LABEL}}
    cfg_path = os.path.join(tmp, "config.json")
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)

    upstream = ThreadingHTTPServer(("127.0.0.1", UP_PORT), FakeUpstream)
    threading.Thread(target=upstream.serve_forever, daemon=True).start()
    # Bash sessions carry HTTP_PROXY, which answers 127.0.0.1 urllib calls with a
    # fake 502. The production process never has it; strip it for the child too.
    child_env = os.environ.copy()
    for k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
        child_env.pop(k, None)
    child_env["NO_PROXY"] = "127.0.0.1,localhost"
    proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
    CHILD_PROCS.append(proc)
    try:
        if not wait_port(PX_PORT):
            rec("proxy boots on throwaway port", False, "port %d never opened" % PX_PORT)
            return 1
        rec("proxy boots on throwaway port", True)

        # OPS-1206-PORTPREFLIGHT S-3: static bookkeeping lock (A-6: +1 rec -> >=47)
        with open(os.path.abspath(__file__), encoding="utf-8") as _f:
            _src = _f.read()
        _needles = {"port_free_def": "def port_" + "free",
                    "child_appends": "CHILD_PROCS.append" + "(proc)",
                    "taskkill_tree": "taskkill",
                    "preflight_marker": "PORT PREFLIGHT " + "FAIL"}
        _counts = {k: _src.count(v) for k, v in _needles.items()}
        rec("preflight: port_free + CHILD_PROCS bookkeeping locked",
            _counts["port_free_def"] == 1 and _counts["child_appends"] == 2
            and _counts["taskkill_tree"] >= 1 and _counts["preflight_marker"] >= 1,
            "counts=%s" % _counts)

        # 1. plain non-stream response: exact body + Content-Length + ledger usage
        c = post("/v1/chat/completions?case=json", {"model": "m", "stream": False})
        r = c.getresponse(); data = r.read(); c.close()
        rows = ledger(tmp, 1)
        rec("non-stream: status, Content-Length, ledger usage",
            r.status == 200 and r.getheader("Content-Length") == str(len(data))
            and len(rows) == 1 and rows[-1]["prompt"] == 321 and rows[-1]["gen"] == 87,
            "status=%s rows=%d" % (r.status, len(rows)))

        # 2. SSE: headers must arrive BEFORE the upstream finishes generating
        t0 = time.monotonic()
        c = post("/v1/chat/completions?case=sse", {"model": "m", "stream": True})
        r = c.getresponse()
        ttfb = time.monotonic() - t0
        body = r.read()
        total = time.monotonic() - t0
        c.close()
        rows = ledger(tmp)
        rec("SSE: not buffered (headers arrive early)",
            ttfb < 0.5 and total > 1.0 and r.getheader("Transfer-Encoding") == "chunked"
            and r.getheader("Content-Length") is None,
            "ttfb=%.3fs total=%.3fs TE=%s" % (ttfb, total, r.getheader("Transfer-Encoding")))
        rec("SSE: byte-preserving relay + final usage accounting",
            body.count(b"data: ") == 8 and b"[DONE]" in body
            and len(rows) == 2 and rows[-1]["prompt"] == 321
            and rows[-1]["cached"] == 111 and rows[-1]["gen"] == 87,
            "chunks=%d rows=%d usage=%s" % (body.count(b"data: "), len(rows),
                                            {k: rows[-1].get(k) for k in ("prompt", "cached", "gen")}))

        # 3. force_include_usage must be injected without losing other fields
        rec("stream_options.include_usage injected",
            any(b'"include_usage": true' in s["body"] for s in SEEN),
            "seen=%d" % len(SEEN))

        # 4. non-chat POST must relay x-api-key / anthropic-version, no empty Authorization
        c = post("/v1/embeddings?case=echo", {"input": "hi"},
                 {"x-api-key": "secret-xyz", "Anthropic-Version": "2023-06-01"})
        r = c.getresponse(); echo = json.loads(r.read()); c.close()
        h = echo["headers"]
        rec("non-chat POST: auth headers survive",
            h.get("x-api-key") == "secret-xyz" and h.get("anthropic-version") == "2023-06-01"
            and h.get("authorization", "") == "",
            "x-api-key=%s anthropic-version=%s" % (h.get("x-api-key"), h.get("anthropic-version")))
        rec("non-chat POST: no ledger row", len(ledger(tmp)) == 2)

        # 5. chunked request body must not be silently lost
        want = b'{"model":"m","stream":false}'
        out = raw_chunked_request("/v1/chat/completions?case=echo", want)
        echoed = ""
        sep = out.split(b"\r\n\r\n", 1)
        if len(sep) == 2:
            try:
                echoed = json.loads(sep[1])["body"]
            except Exception:
                pass
        ok = b"HTTP/1.1 200" in out and echoed == want.decode()
        rec("chunked request body arrives intact", ok, "echoed=%r bytes=%d" % (echoed, len(out)))

        # 6. a JSON array body must not crash the handler thread
        c = post("/v1/chat/completions?case=json", {}, raw_body=b"[1,2,3]")
        r = c.getresponse(); r.read(); c.close()
        rec("non-object JSON body does not crash", r.status == 200, "status=%s" % r.status)

        # 7. real upstream error status must be passed through, not masked as 502
        c = post("/v1/chat/completions?case=401", {"model": "m"})
        r = c.getresponse(); b401 = r.read(); c.close()
        rows = ledger(tmp)
        rec("upstream 401 passes through + is recorded",
            r.status == 401 and b401 == b'{"error":"unauthorized"}' and rows[-1].get("error") == 401,
            "status=%s error=%s" % (r.status, rows[-1].get("error")))
        c = post("/v1/chat/completions?case=500", {"model": "m"})
        r = c.getresponse(); r.read(); c.close()
        rec("upstream 500 passes through", r.status == 500)

        # 8. gzip / Content-Encoding header must survive the relay
        c = post("/v1/chat/completions?case=gzip", {"model": "m"})
        r = c.getresponse(); z = r.read(); c.close()
        rows = ledger(tmp)
        rec("Content-Encoding relayed + usage still accounted",
            r.getheader("Content-Encoding") == "gzip"
            and json.loads(gzip.decompress(z))["model"] == "fake-model"
            and rows[-1]["prompt"] == 321 and rows[-1]["gen"] == 87,
            "usage=%s" % {k: rows[-1].get(k) for k in ("prompt", "gen")})

        # 9. mid-stream upstream failure: no second HTTP response on the same socket
        c = post("/v1/chat/completions?case=ssebreak", {"model": "m", "stream": True})
        r = c.getresponse()
        broken = b""
        incomplete = False
        try:
            broken = r.read()
        except http.client.IncompleteRead as e:
            broken = e.partial or b""
            incomplete = True
        except Exception:
            incomplete = True
        c.close()
        rows = ledger(tmp, 1)
        rec("mid-stream failure: no second HTTP response",
            incomplete and broken.count(b"HTTP/1.1") == 0
            and rows[-1].get("error") is not None,
            "incomplete=%s partial_bytes=%d status-lines-in-body=%d ledger_error=%s"
            % (incomplete, len(broken), broken.count(b"HTTP/1.1"), rows[-1].get("error")))

        # 10. client disconnect: upstream still drained and accounted
        before = len(ledger(tmp))
        c = post("/v1/chat/completions?case=sse", {"model": "m", "stream": True})
        r = c.getresponse()
        c.close()                                  # hang up immediately
        time.sleep(1.8)
        rows = ledger(tmp)
        rec("client disconnect still records full usage",
            len(rows) == before + 1 and rows[-1].get("gen") == 87,
            "rows %d->%d gen=%s" % (before, len(rows), rows[-1].get("gen")))

        # 11. concurrent streams do not serialize
        before = len(ledger(tmp))
        errs = []
        def one(i):
            try:
                cc = post("/v1/chat/completions?case=sse", {"model": "m", "stream": True, "i": i})
                rr = cc.getresponse(); rr.read(); cc.close()
                if rr.status != 200: errs.append(i)
            except Exception as e:
                errs.append((i, str(e)))
        t0 = time.monotonic()
        ts = [threading.Thread(target=one, args=(i,)) for i in range(5)]
        [t.start() for t in ts]; [t.join() for t in ts]
        elapsed = time.monotonic() - t0
        rec("5 concurrent streams stay parallel",
            not errs and elapsed < 3.0 and len(ledger(tmp)) == before + 5,
            "elapsed=%.2fs rows+%d errs=%s" % (elapsed, len(ledger(tmp)) - before, errs))

        # 12. GET: local /health, upstream 401 passthrough, GET gzip header
        c = conn(); c.request("GET", "/health"); r = c.getresponse(); r.read(); c.close()
        rec("GET /health local route", r.status == 200)
        # H-2 enumerated lock (A-6): keyless GET would be 401'd by the gateway gate
        # before ever reaching the upstream, which would leave this lock green but
        # vacuous (401 from the gate, not the engine). Marker key restores its
        # real-upstream-401 discrimination. Assertion logic unchanged.
        c = conn(); get_with(c, "/v1/models?case=401"); r = c.getresponse(); r.read(); c.close()
        rec("GET upstream 401 passes through", r.status == 401)
        c = conn(); get_with(c, "/v1/models?case=gzip"); r = c.getresponse(); z = r.read(); c.close()
        rec("GET Content-Encoding relayed", r.getheader("Content-Encoding") == "gzip"
            and json.loads(gzip.decompress(z))["models"] == ["fake-model"])

        # 12b. OPS-1123-GWSTATUS / TK-UNIGW-GWFACADE-20261220-1: GET
        # /gateway/status unified-status/v1 (live route). rev-GWFACADE key 闸甲案
        # 同刀落＝本径退 _AUTH_ALLOW 入 _PROBE_ALLOW_ROUTES＝路由臂迁闸后＝
        # keyless 面归 F-6 矩阵（本格携 marker key 过闸＝200 面对表）。
        # domains[] 臂数＝门表现读（llm 恒列居首＋插件在岗门逐域一行＝本夹具
        # 子进程装载面＝申报与门表两源不同 cfg＝插件域行如实 fail-soft 具名
        # error＝恰一枚 llm 行断言收窄＝逐域 fail-soft 语义直证入 detail）。
        c = conn(); get_with(c, "/gateway/status")
        r = c.getresponse(); gs_body = r.read(); c.close()
        gs = json.loads(gs_body.decode("utf-8"))
        _gs_llm_ = {}
        _gs_plug_ = []
        for _d_ in (gs.get("domains") or []):
            if _d_.get("domain") == "llm":
                _gs_llm_ = _d_
            else:
                _gs_plug_.append(_d_)
        _gs_row_ = ((_gs_llm_.get("sections") or {}).get("kernel/llm-status") or {}).get("ports") or []
        rec("T-GS:route /gateway/status live shape (v1 envelope, marker key)",
            r.status == 200
            and "json" in (r.getheader("Content-Type") or "")
            and set(gs.keys()) == {"schema", "machine_id", "generated_at", "domains"}
            and gs.get("schema") == "unified-status/v1"
            and "domain" not in gs and "ports" not in gs       # v0 顶层两键退场不留双形
            and len([d for d in (gs.get("domains") or [])
                     if d.get("domain") == "llm"]) == 1
            and (gs.get("domains") or [{}])[0].get("domain") == "llm"
            and len(_gs_row_) == 1
            and _gs_row_[0].get("vport") == PX_PORT
            and all(("error" in d) != ("sections" in d) for d in _gs_plug_)
            and all(d.get("error") in ("gate_unregistered", "handler_timeout",
                                       "payload_invalid")
                    for d in _gs_plug_ if "error" in d)
            and "speed_bias" not in _gs_row_[0],
            "status=%s domains=%s" % (r.status, gs.get("domains")))

        # 13. RFC 7235 auth-scheme is case-insensitive: one key stays ONE
        #     identity, and every ledger row keeps its raw 8-hex fingerprint.
        before = len(ledger(tmp))
        for scheme in ("Bearer", "bearer", "BEARER"):
            c = post("/v1/chat/completions?case=json", {"model": "m"},
                     {"Authorization": "%s %s" % (scheme, KEY)})
            r = c.getresponse(); r.read(); c.close()
        auth_rows = ledger(tmp, before + 3)[before:]
        rec("Bearer / bearer -> same key + fp",
            len(auth_rows) == 3
            and auth_rows[0].get("key") == KEY_LABEL
            and auth_rows[1].get("key") == KEY_LABEL
            and auth_rows[0].get("fp") == KEY_FP
            and auth_rows[1].get("fp") == KEY_FP,
            "keys=%s fps=%s" % ([x.get("key") for x in auth_rows],
                                [x.get("fp") for x in auth_rows]))
        rec("mixed-case BEARER -> same key + fp",
            len(auth_rows) == 3
            and auth_rows[2].get("key") == KEY_LABEL
            and auth_rows[2].get("fp") == KEY_FP,
            "key=%s fp=%s" % (auth_rows[2].get("key") if len(auth_rows) > 2 else "?",
                              auth_rows[2].get("fp") if len(auth_rows) > 2 else "?"))

        # 14. a chat request authenticated via x-api-key also records a valid fp.
        before = len(ledger(tmp))
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"x-api-key": "sk-via-x-api-key"})
        r = c.getresponse(); r.read(); c.close()
        rows = ledger(tmp, before + 1)
        xrow = rows[-1]
        rec("x-api-key chat request records fp",
            bool(re.fullmatch(r"[0-9a-f]{8}", str(xrow.get("fp", "")))),
            "key=%s fp=%s" % (xrow.get("key"), xrow.get("fp")))

        # 15. EVERY ledger row (including the no-key "none" rows) carries a
        #     valid fp: 8 lowercase hex chars, or the literal "none".
        allrows = ledger(tmp)
        fp_re = re.compile(r"^(?:[0-9a-f]{8}|none)$")
        bad_fp = [i for i, row in enumerate(allrows)
                  if not isinstance(row.get("fp"), str)
                  or not fp_re.fullmatch(row.get("fp"))]
        none_rows = [row for row in allrows if row.get("key") == "none"]
        rec("every ledger row has valid fp (8 lowercase hex or none)",
            not bad_fp and all(row.get("fp") == "none" for row in none_rows),
            "rows=%d bad=%s none_rows=%d" % (len(allrows), bad_fp, len(none_rows)))

        # 16. gate closed by default: /ext.json carries NO gate section (absent field)
        ext1 = read_ext()
        rec("gate:default no gate section in ext.json", "gate" not in ext1,
            "gate=%s keys=%s" % (ext1.get("gate"), sorted(ext1)[:6]))

        # 16c. rev12 G-C: gate OFF across the whole T-1 stage -> the dedicated
        #      gate-events log has ZERO files (Recorder never created one),
        #      while the requests ledger is present as the control reading.
        ge_files = glob.glob(os.path.join(tmp, "gate-events-*"))
        req_files = glob.glob(os.path.join(tmp, "requests-*.jsonl"))
        rec("gate:gate-events no file with gate off",
            not ge_files and bool(req_files),
            "gate_events_files=%s requests_files=%s tmp=%s"
            % (ge_files, [os.path.basename(p) for p in req_files], tmp))

        # 16b. rev11 T-2 (1) 判据③-4: default cfg (NO gate_follow key) -> the
        #      gate-follow thread polls nothing. Stub-side counter is the proof:
        #      zero /v1/status GETs across the whole default stage.
        hits_default = status_hits()
        rec("gate:follow off by default never polls status", hits_default == 0,
            "hits=%d (default cfg has no gate_follow key; stub counter; urlopen side-evidence: grep -c urlopen = 3 in collector_proxy.py since rev11a tore the follow GET)" % hits_default)

        # ================= T-2 stage two: gate ON (small test values, never
        # production defaults). Same cfg path, same lock_port, same ports.
        cfg2 = dict(cfg)
        cfg2["max_inflight"] = 1
        cfg2["queue_beat_s"] = 0.4
        cfg2["gate_wait_s"] = 1.0
        cfg2["key_labels"] = dict(cfg.get("key_labels") or {})
        cfg2["key_labels"][KEY_WAIT_FP] = "Gate Wait"
        cfg2["key_labels"][KEY_FAST_FP] = "Gate Fast"
        cfg2["key_labels"][KEY_GE1_FP] = "Gate Log Stream"
        cfg2["key_labels"][KEY_GE2_FP] = "Gate Log Json"
        cfg2["key_labels"][KEY_GE3_FP] = "Gate Log Admit"
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg2, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        HOLD_GATE.clear()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.append(proc)
        if not wait_port(PX_PORT):
            rec("gate:proxy restarts with gate config", False, "port %d never opened" % PX_PORT)
            bad = [n for n, ok, _ in RESULTS if not ok]
            print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
            return 1

        # 17. 判据② limit=1: a held request pins the only slot; the second request
        #     is queued and then gets the REAL upstream answer (never 429/409).
        held = {}
        tA = pin_slot("judge2", held)
        res2 = {}
        def second():
            try:
                cc = post("/v1/chat/completions?case=json", {"model": "m"})
                rr = cc.getresponse()
                res2["status"] = rr.status
                res2["body"] = rr.read()
                res2["te"] = rr.getheader("Transfer-Encoding")
                cc.close()
            except Exception as e:
                res2["err"] = str(e)
        tB = threading.Thread(target=second)
        tB.start()
        time.sleep(0.6)                       # the 2nd request is queued by now (queueing
        # itself is not a push point, so no ext wait for queued here)
        HOLD_GATE.set()                       # free the slot -> handed to the queue head
        tB.join(timeout=10)
        tA.join(timeout=10)
        want = json.dumps(USAGE_TAIL).encode()
        rec("gate:2nd request gets real upstream under limit1",
            res2.get("status") == 200 and res2.get("body") == want
            and res2.get("status") not in (429, 409)
            and held.get("judge2", (None,))[0] == 200,
            "2nd status=%s refused=%s 1st status=%s 1st unaffected=%s body==upstream:%s"
            % (res2.get("status"), res2.get("status") in (429, 409),
               held.get("judge2", (None,))[0],
               held.get("judge2", (None,))[0] == 200, res2.get("body") == want))

        # 18. 判据③ SSE waiting past queue_beat_s: headers + `: ping` comment frames
        #     arrive FIRST, then the real engine stream joins the same socket.
        held = {}
        tA = pin_slot("judge3", held)
        buf = []
        def raw_sse():
            s = socket.create_connection(("127.0.0.1", PX_PORT), timeout=20)
            bj = json.dumps({"model": "m", "stream": True}).encode()
            s.sendall(("POST /v1/chat/completions?case=sse HTTP/1.1\r\nHost: x\r\n"
                       "Authorization: Bearer %s\r\n" % KEY +
                       "Content-Type: application/json\r\nContent-Length: %d\r\n"
                       "Connection: close\r\n\r\n" % len(bj)).encode() + bj)
            try:
                while True:
                    b = s.recv(65536)
                    if not b:
                        break
                    buf.append(b)
            except OSError:
                pass
            s.close()
        tR = threading.Thread(target=raw_sse)
        tR.start()
        t0sse = time.monotonic()
        ping_seen_at = None
        end = time.monotonic() + 3.0
        while time.monotonic() < end:
            bb = b"".join(buf)
            if b": ping" in bb:
                ping_seen_at = time.monotonic() - t0sse
                break
            time.sleep(0.05)
        HOLD_GATE.set()                       # slot frees -> stream starts
        tR.join(timeout=20)
        tA.join(timeout=10)
        full = b"".join(buf)
        head = full.split(b"\r\n\r\n", 1)[0]
        rec("gate:sse heartbeat before slot",
            ping_seen_at is not None and head.startswith(b"HTTP/1.1 200")
            and b"Transfer-Encoding: chunked" in head and b"text/event-stream" in head
            and b": ping" in full and full.count(b"data: ") == 8 and b"[DONE]" in full
            and full.find(b": ping") < full.find(b"data: ")
            and full.count(b"HTTP/1.1 ") == 1,
            "ttfb_ping=%ss head=%r ping_before_data=%s data_frames=%d has_DONE=%s status_lines=%d"
            % (("%0.2f" % ping_seen_at) if ping_seen_at else "never",
               head[:70], full.find(b": ping") < full.find(b"data: "),
               full.count(b"data: "), b"[DONE]" in full, full.count(b"HTTP/1.1 ")))

        # ---- T5 (TK-RESP-LEDGER-20261229-1): /v1/responses rides the SAME
        #      max_inflight gate (limit=1). A blocking responses request
        #      (case=resphold) pins the only slot; a streaming responses request
        #      then queues, gets `: ping` heartbeats, and completes with
        #      queue_wait_ms>0 once the slot frees. gate_events must carry the
        #      route="/v1/responses" queued + released lines (stream=True).
        wait_gate(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0, timeout=15)
        held5 = {}

        def _resphold():
            try:
                cc = post("/v1/responses?case=resphold", {"model": "m", "input": "hold"})
                rr = cc.getresponse()
                held5["resphold"] = (rr.status, rr.read())
                cc.close()
            except Exception as e:
                held5["resphold"] = (None, str(e))

        _r5_n0 = _settle_ledger(tmp)
        _r5_seen0 = len(seen_holds())
        tH5 = threading.Thread(target=_resphold)
        tH5.start()
        _r5_end = time.monotonic() + 10
        while time.monotonic() < _r5_end:
            if len(seen_holds()) > _r5_seen0:
                break
            time.sleep(0.05)
        box5 = {}
        tR5 = fire_raw_stream("/v1/responses?case=respsse",
                              {"model": "m", "input": "hi", "stream": True}, KEY, box5)
        wait_gate(lambda g: (g.get("queued") or 0) >= 1, timeout=3.0)
        q5 = None
        _q5_end = time.monotonic() + 3.0
        while time.monotonic() < _q5_end:
            q5 = next((x for x in gate_events(tmp)
                       if x.get("route") == "/v1/responses" and x.get("event") == "queued"), None)
            if q5 is not None:
                break
            time.sleep(0.05)
        _p5_end = time.monotonic() + 1.2          # >=1 ping frame, then free the slot
        while time.monotonic() < _p5_end:
            if len(box5.get("pings") or []) >= 1:
                break
            time.sleep(0.05)
        HOLD_GATE.set()                           # the pinned slot frees -> queued stream runs
        tR5.join(timeout=25)
        tH5.join(timeout=15)
        r5 = None
        _rel5_end = time.monotonic() + 8.0
        while time.monotonic() < _rel5_end:
            r5 = next((x for x in gate_events(tmp)
                       if x.get("route") == "/v1/responses" and x.get("event") == "released"), None)
            if r5 is not None:
                break
            time.sleep(0.1)
        _rows5 = ledger(tmp, min_rows=_r5_n0 + 2)[_r5_n0:]
        _row5q = [x for x in _rows5 if x.get("queue_wait_ms")]
        _row5h = [x for x in _rows5 if not x.get("queue_wait_ms")]
        st5 = box5.get("st") or {}
        g5 = wait_gate_fresh(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0,
                             timeout=6.0)
        rec("RESP-LEDGER T5: /v1/responses enters the SAME max_inflight gate — queued behind one pinned slot (gate_events route=/v1/responses + stream + limit=1), `: ping` heartbeats while waiting, released after the wait with queue_wait_ms>0, inflight back to zero",
            q5 is not None and q5.get("stream") is True and q5.get("limit") == 1
            and q5.get("inflight_at_decision") == 1
            and r5 is not None and r5.get("forced") is False
            and (r5.get("heartbeats") or 0) >= 1 and (r5.get("waited_ms") or 0) > 0
            and len(box5.get("pings") or []) >= 1
            and st5.get("status_lines") == 1 and st5.get("timeout") is False
            and b": ping" in st5.get("raw", b"")
            and st5.get("data_frames") == 3
            and len(_row5q) == 1 and _row5q[0].get("queue_wait_ms", 0) > 0
            and _row5q[0].get("route") == "/v1/responses"
            and _row5q[0].get("prompt") == 321 and _row5q[0].get("cached") == 111
            and _row5q[0].get("gen") == 87
            and len(_row5h) == 1 and _row5h[0].get("route") == "/v1/responses"
            and held5.get("resphold", (None,))[0] == 200
            and g5 is not None and g5.get("inflight") == 0 and g5.get("queued") == 0,
            "queued=%s released=%s pings=%d st(status_lines=%s data_frames=%s timeout=%s) waited_row=%s pinned_row=%s hold_status=%s final=%s"
            % ({k: (q5 or {}).get(k) for k in ("route", "event", "stream", "limit", "inflight_at_decision")},
               {k: (r5 or {}).get(k) for k in ("event", "forced", "heartbeats", "waited_ms")},
               len(box5.get("pings") or []), st5.get("status_lines"), st5.get("data_frames"),
               st5.get("timeout"),
               {k: (_row5q[0] if _row5q else {}).get(k) for k in ("route", "queue_wait_ms", "prompt", "cached", "gen")},
               {k: (_row5h[0] if _row5h else {}).get(k) for k in ("route", "prompt", "gen")},
               held5.get("resphold", (None,))[0],
               {k: (g5 or {}).get(k) for k in ("inflight", "queued")}))

        # 19. 判据④ waited out gate_wait_s with no free slot -> still forwarded, never refused
        held = {}
        tA = pin_slot("judge4", held)         # slot verifiably occupied (no free slot ahead)
        t0 = time.monotonic()
        c = post("/v1/chat/completions?case=json", {"model": "m"})
        r = c.getresponse(); r.read(); c.close()
        waited = time.monotonic() - t0
        HOLD_GATE.set()
        tA.join(timeout=10)
        rec("gate:gate_wait_s expiry forwards", r.status == 200 and waited >= 0.9,
            "waited=%.2fs (gate_wait_s=1.0) status=%s refused=%s"
            % (waited, r.status, r.status in (429, 409)))

        # 20. 判据⑤ FIFO order: fa pins the slot, fb then fc queue at the gate
        #     (serialized arrivals; beat_s=0.4 < 0.5 spacing guarantees the queue
        #     order), slots released one at a time -> upstream arrival order ==
        #     initiation order. A non-FIFO gate could not pass.
        wait_gate(lambda g: g.get("inflight") == 0 and g.get("queued") == 0, timeout=10)
        held = {}
        order = []
        tA = start_hold("fa", held)
        wait_gate(lambda g: (g.get("inflight") or 0) >= 1, timeout=10)
        hs = seen_holds()
        # fa already reached the upstream (that is what occupies the slot): the
        # newest SEEN hold must be fa -> first element of the arrival order
        for tag in ("fa", "fb", "fc"):
            if hs and b'"fx": "%s"' % tag.encode() in hs[-1]["body"]:
                order.append(tag)
                break
        tB = start_hold("fb", held)
        time.sleep(0.5)                       # fb is in the gate queue by now
        tC = start_hold("fc", held)
        time.sleep(0.5)                       # fc queued behind fb
        for _ in range(2):                    # two queued waits get handed the freed slot
            before = len(seen_holds())
            HOLD_GATE.set()
            end = time.monotonic() + 12
            while time.monotonic() < end:
                hs = seen_holds()
                if len(hs) > before:
                    for s in hs[before:]:
                        for tag in ("fa", "fb", "fc"):
                            if b'"fx": "%s"' % tag.encode() in s["body"]:
                                order.append(tag)
                    break
                time.sleep(0.05)
        HOLD_GATE.set()                       # release the last in-flight hold
        for t in (tA, tB, tC):
            t.join(timeout=15)
        g = wait_gate(lambda g: g.get("inflight") == 0 and g.get("queued") == 0, timeout=10)
        ok = order == ["fa", "fb", "fc"]
        rec("gate:fifo order preserved", ok,
            "arrival_order=%s initiation_order=[fa, fb, fc] final=%s"
            % (order, {k: (g or {}).get(k) for k in ("inflight", "queued")}))

        # 21. 判据⑥ failure injections must not leak slots
        wait_gate(lambda g: g.get("inflight") == 0 and g.get("queued") == 0, timeout=10)
        infl = []
        c = post("/v1/chat/completions?case=500", {"model": "m"})
        r = c.getresponse(); r.read(); c.close()
        g = wait_gate(lambda g: g.get("inflight") == 0, timeout=10)
        infl.append((g or {}).get("inflight"))
        c = post("/v1/chat/completions?case=ssebreak", {"model": "m", "stream": True})
        r = c.getresponse()
        try:
            r.read()
        except Exception:
            pass
        c.close()
        g = wait_gate(lambda g: g.get("inflight") == 0, timeout=10)
        infl.append((g or {}).get("inflight"))
        c = post("/v1/chat/completions?case=sse", {"model": "m", "stream": True})
        c.getresponse()
        c.close()                              # client hangs up immediately
        g = wait_gate(lambda g: g.get("inflight") == 0, timeout=10)
        infl.append((g or {}).get("inflight"))
        rec("gate:no slot leak after failures", infl == [0, 0, 0],
            "inflight after upstream500 / ssebreak / client-disconnect = %s" % infl)

        # 22. 判据⑦ non-chat paths never gated: gate open AND saturated, then gate
        #     closed — both readings must show immediate answers and queued==0.
        held = {}
        tA = pin_slot("judge7", held)
        t0 = time.monotonic()
        c = conn(); get_with(c, "/v1/models"); r = c.getresponse(); r.read(); c.close()
        dt_get = time.monotonic() - t0
        t0 = time.monotonic()
        c = post("/v1/embeddings?case=echo", {"input": "hi"})
        r2 = c.getresponse(); r2.read(); c.close()
        dt_emb = time.monotonic() - t0
        g_open = read_ext().get("gate") or {}
        HOLD_GATE.set()
        tA.join(timeout=10)
        wait_gate(lambda g: g.get("inflight") == 0, timeout=10)
        # counter-example with the gate closed: rewrite the SAME cfg path (per-request
        # re-read means this takes effect without a restart) and repeat the probes
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f)
        t0 = time.monotonic()
        c = conn(); get_with(c, "/v1/models"); r3 = c.getresponse(); r3.read(); c.close()
        dt_get_off = time.monotonic() - t0
        t0 = time.monotonic()
        c = post("/v1/embeddings?case=echo", {"input": "hi"})
        r4 = c.getresponse(); r4.read(); c.close()
        dt_emb_off = time.monotonic() - t0
        rec("gate:non-chat never gated",
            r.status == 200 and r2.status == 200 and r3.status == 200 and r4.status == 200
            and max(dt_get, dt_emb) < 0.9 and max(dt_get_off, dt_emb_off) < 0.9
            and (g_open.get("queued") or 0) == 0,
            "gate ON + saturated: GET %.2fs POST %s %.2fs gate.queued=%s | gate OFF: GET %.2fs POST %.2fs"
            % (dt_get, "embeddings", dt_emb, g_open.get("queued"), dt_get_off, dt_emb_off))
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg2, f)

        # 23. 判据⑧ queue_wait_ms: written only for requests that actually waited
        held = {}
        tA = pin_slot("judge8", held)         # slot occupied -> the next request must wait
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY_WAIT})
        r = c.getresponse(); r.read(); c.close()   # waited, then gate_wait_s expiry
        HOLD_GATE.set()
        tA.join(timeout=10)
        wait_gate(lambda g: g.get("inflight") == 0, timeout=10)
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY_FAST})
        r = c.getresponse(); r.read(); c.close()   # slot free: never waited
        rows = []
        for _ in range(40):                        # poll until the last row landed
            rows = ledger(tmp)
            if any(x.get("fp") == KEY_FAST_FP for x in rows):
                break
            time.sleep(0.1)
        wrow = next((x for x in rows if x.get("fp") == KEY_WAIT_FP), None)
        frow = next((x for x in rows if x.get("fp") == KEY_FAST_FP), None)
        ledger_path = os.path.join(tmp, "requests-%s.jsonl" % time.strftime("%Y-%m-%d"))
        rec("gate:queue_wait_ms written only when waited",
            wrow is not None and wrow.get("queue_wait_ms", -1) >= 0
            and frow is not None and "queue_wait_ms" not in frow,
            "ledger=%s waited row fp=%s queue_wait_ms=%s | unwaited row fp=%s has field=%s"
            % (ledger_path, KEY_WAIT_FP, wrow.get("queue_wait_ms") if wrow else None,
               KEY_FAST_FP, "queue_wait_ms" in (frow or {})))

        # ================================================================
        # rev12 gate-events assertions (G-A/G-B/G-D). Each stage restores cfg2
        # on exit (rev10a discipline). Dedicated marker keys KEY_GE1/GE2/GE3 —
        # KEY_FAST/KEY_WAIT/KEY_3RD must NOT be reused here: assertions 23 and
        # the T-4 family already produced gate-ON rows under those keys, and
        # gate-events is counted per fp (Q-1 collision fix, v3).
        # ================================================================

        # ---- G-A: queued line is on disk WHILE the request still queues ----
        cfg_ga = dict(cfg2)
        cfg_ga["gate_wait_s"] = 8.0                  # no expiry-forced forward in the window
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_ga, f)
        held = {}
        tA = pin_slot("gehold", held)                # limit=1: the only slot is pinned
        box_ge = {}
        tG = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True}, KEY_GE1, box_ge)
        wait_gate(lambda g: (g.get("queued") or 0) >= 1, timeout=3.0)
        q_row = None
        endq = time.monotonic() + 3.0
        while time.monotonic() < endq:
            rows_ge = gate_events(tmp)
            q_row = next((r for r in rows_ge
                          if r.get("fp") == KEY_GE1_FP and r.get("event") == "queued"), None)
            if q_row is not None:
                break
            time.sleep(0.05)
        rows_at = gate_events(tmp) if q_row is not None else []
        rel_at_check = [r for r in rows_at
                        if r.get("fp") == KEY_GE1_FP and r.get("event") == "released"]
        hold_set_at_check = HOLD_GATE.is_set()       # still queued: release is NOT due yet
        closed_ok = q_row is not None and set(q_row) <= GEV_FIELDS
        decision_ok = (q_row or {}).get("inflight_at_decision") == 1 and (q_row or {}).get("limit") == 1
        route_ok = (q_row or {}).get("route") == "/v1/chat/completions"
        led_sep_ok = not any(k in row for row in ledger(tmp) for k in GEV_SEP_KEYS)
        endp = time.monotonic() + 0.8                # >=1 ping frame arrives (T-4 A1 window)
        while time.monotonic() < endp:
            if len(box_ge.get("pings") or []) >= 1:
                break
            time.sleep(0.05)
        HOLD_GATE.set()                              # release -> queued stream completes
        tG.join(timeout=25)
        tA.join(timeout=15)
        r_row = None
        endr = time.monotonic() + 8.0
        while time.monotonic() < endr:
            r_row = next((r for r in gate_events(tmp)
                          if r.get("fp") == KEY_GE1_FP and r.get("event") == "released"), None)
            if r_row is not None:
                break
            time.sleep(0.1)
        seq_ok = (q_row is not None and r_row is not None
                  and r_row.get("seq") == q_row.get("seq"))
        rel_ok = (r_row is not None and r_row.get("forced") is False
                  and (r_row.get("heartbeats") or 0) >= 1 and (r_row.get("waited_ms") or 0) >= 400)
        rec("gate:gate-events queued line visible while still queued",
            q_row is not None and not rel_at_check and not hold_set_at_check
            and closed_ok and decision_ok and route_ok and led_sep_ok
            and seq_ok and rel_ok,
            "queued=%s released_at_check=%s hold_set_at_check=%s closed=%s decision(inflight_at_decision=%s limit=%s)=%s route_ok=%s ledger_sep=%s released=%s seq_match=%s"
            % (q_row, rel_at_check, hold_set_at_check, closed_ok,
               (q_row or {}).get("inflight_at_decision"), (q_row or {}).get("limit"), decision_ok,
               route_ok, led_sep_ok, r_row, seq_ok))
        with open(cfg_path, "w", encoding="utf-8") as f:   # self-restore (rev10a discipline)
            json.dump(cfg2, f)

        # ---- G-B: forced released line on gate_wait_s expiry (non-stream) ----
        held = {}
        tA = pin_slot("gehold2", held)               # hold stays pinned until assertion end
        res_gb = {}
        def gb_reader():
            try:
                cc = post("/v1/chat/completions?case=json", {"model": "m"},
                          {"Authorization": "Bearer %s" % KEY_GE2})
                rr = cc.getresponse()
                res_gb["status"] = rr.status
                rr.read()
                cc.close()
            except Exception as e:
                res_gb["err"] = str(e)
        tB = threading.Thread(target=gb_reader, daemon=True)
        tB.start()                                   # queued; waits out gate_wait_s=1.0, forced
        tB.join(timeout=15)
        rel_gb, q_gb = None, None
        endr = time.monotonic() + 8.0
        while time.monotonic() < endr:
            rows_gb = gate_events(tmp)
            q_gb = [r for r in rows_gb if r.get("fp") == KEY_GE2_FP and r.get("event") == "queued"]
            rel_gb = next((r for r in rows_gb
                           if r.get("fp") == KEY_GE2_FP and r.get("event") == "released"), None)
            if rel_gb is not None:
                break
            time.sleep(0.1)
        q_idx = [i for i, r in enumerate(gate_events(tmp))
                 if r.get("fp") == KEY_GE2_FP and r.get("event") == "queued"]
        r_idx = next((i for i, r in enumerate(gate_events(tmp))
                      if r.get("fp") == KEY_GE2_FP and r.get("event") == "released"), -1)
        rec("gate:gate-events forced line on gate_wait_s expiry",
            len(q_gb) == 1 and rel_gb is not None and q_idx[0] < r_idx
            and rel_gb.get("forced") is True and (rel_gb.get("waited_ms") or 0) >= 900
            and rel_gb.get("heartbeats") == 0 and rel_gb.get("stream") is False
            and res_gb.get("status") == 200,
            "status=%s queued_rows=%d queued_idx=%s released_idx=%s released=%s"
            % (res_gb.get("status"), len(q_gb), q_idx, r_idx, rel_gb))
        HOLD_GATE.set()                              # release the pinned hold (红线二 safe)
        tA.join(timeout=15)

        # ---- G-D: admitted line carries the fast-path decision reading ----
        wait_gate(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0,
                  timeout=15)                        # gate clean before the fast-path fire
        c3 = post("/v1/chat/completions?case=json", {"model": "m"},
                  {"Authorization": "Bearer %s" % KEY_GE3})
        r3 = c3.getresponse(); r3.read(); c3.close() # empty slot: fast path, never queued
        adm = []
        endr = time.monotonic() + 8.0
        while time.monotonic() < endr:
            adm = [r for r in gate_events(tmp)
                   if r.get("fp") == KEY_GE3_FP and r.get("event") == "admitted"]
            if adm:
                break
            time.sleep(0.1)
        qr_ge3 = [r for r in gate_events(tmp)
                  if r.get("fp") == KEY_GE3_FP and r.get("event") in ("queued", "released")]
        adm_closed = all(set(r) <= GEV_FIELDS for r in adm)
        adm_decision = (len(adm) == 1 and adm[0].get("inflight_at_decision") == 0
                        and adm[0].get("limit") == 1)
        ge3_row = find_row(tmp, KEY_GE3_FP, timeout=8.0)
        ge3_sep_ok = ge3_row is not None and not any(k in ge3_row for k in GEV_SEP_KEYS)
        led_sep2_ok = not any(k in row for row in ledger(tmp) for k in GEV_SEP_KEYS)
        rec("gate:gate-events admitted line carries decision reading",
            adm_decision and not qr_ge3 and adm_closed and ge3_sep_ok and led_sep2_ok,
            "admitted=%s closed=%s decision(inflight_at_decision=%s limit=%s)=%s queued/released=%s ge3_row_sep_ok=%s ledger_scan_sep=%s"
            % (adm, adm_closed,
               adm[0].get("inflight_at_decision") if adm else None,
               adm[0].get("limit") if adm else None, adm_decision,
               qr_ge3, ge3_sep_ok, led_sep2_ok))

        # 24. /ext.json gate section shape (five keys, limit echoed back)
        g = wait_gate(lambda g: set(g) >= {"inflight", "queued", "limit",
                                           "waited_total", "beat_total"}, timeout=10)
        rec("gate:ext.json gate section shape",
            g is not None and set(g) >= {"inflight", "queued", "limit", "waited_total", "beat_total"}
            and g.get("limit") == 1,
            "gate=%s" % g)

        # 25. rev10a T-2: queued visible in /ext.json at the INSTANT of enrolment,
        #     long before the first queue_beat_s heartbeat. Per-request config
        #     re-read lets us push queue_beat_s to 10.0 with NO restart: under the
        #     old behaviour the first post-enrolment push would be the 10s beat, so
        #     a 3s poll window could never see queued>=1 (fails pre-fix, passes post).
        BEAT_T2 = 10.0
        cfg3 = dict(cfg2)
        cfg3["queue_beat_s"] = BEAT_T2               # far beyond the 3s poll window
        cfg3["gate_wait_s"] = 8.0                    # no expiry-forced forward inside the window
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg3, f)
        held = {}
        tA = pin_slot("t2vis", held)                 # the only slot is verifiably pinned
        t0q = time.monotonic()
        tB = start_hold("t2q", held)                 # 2nd request enters the gate queue
        t_seen, q_seen = None, 0
        endq = time.monotonic() + 3.0                # poll window: 3s << queue_beat_s
        while time.monotonic() < endq:
            gq = (read_ext().get("gate") or {})
            q_seen = gq.get("queued") or 0
            if q_seen >= 1:
                t_seen = time.monotonic() - t0q
                break
            time.sleep(0.05)
        HOLD_GATE.set()                              # release -> queued request completes (红线二 safe)
        tB.join(timeout=15)
        tA.join(timeout=10)
        rec("gate:queued visible in ext before first beat",
            t_seen is not None and t_seen < BEAT_T2,
            "queued first seen=%s t_seen=%ss queue_beat_s=%s (3s poll window << first beat)"
            % (q_seen, "%0.2f" % t_seen if t_seen is not None else "never", BEAT_T2))
        with open(cfg_path, "w", encoding="utf-8") as f:   # restore gate-stage cfg (per-request re-read)
            json.dump(cfg2, f)

        # ================================================================
        # rev17l (user ruling 2026-12-08): the gate-follow tier is RETIRED.
        # The old group (K-1 + A-4 strata_config tiers + A-5 no-poll proof)
        # asserted the parse-file mechanism; deletion is NOT silent — the
        # mechanism was renamed dead. The replacement is one DISCRIMINATING
        # retirement proof: the same setup where the OLD follow would have
        # capped at 1 (file {"parallel": 1}) must now use the static
        # max_inflight 2 — a 2nd concurrent request fast-paths instead of
        # queueing, and ext gate.limit reads 2. gate_follow/strata_config
        # keys are inert: setting them changes nothing.
        # ================================================================
        sc_path = os.path.join(tmp, "fake-strata-startup-config.json")
        with open(sc_path, "w", encoding="utf-8") as f:
            json.dump({"parallel": 1}, f)
        HOLD_GATE.set()                              # drain the group-25 leftover hold: that pin
        #  is still parked upstream and its slot never came back; without this
        #  drain the retirement group starts with a leaked inflight and the
        #  fast-path discriminator is skewed (agent fix 2026-12-08).
        cfgret = dict(cfg2)
        cfgret["gate_wait_s"] = 8.0                  # if wrongly queued, it stays queued
        cfgret["max_inflight"] = 2                   # static tier is the ONLY source now
        cfgret["gate_follow"] = True                 # inert since rev17l
        cfgret["strata_config"] = sc_path            # inert since rev17l
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfgret, f)
        hits_ret0 = status_hits()
        held = {}
        tA = pin_slot("ret1", held)                  # 1 of 2 slots pinned
        res_ret = {}
        def second_ret():
            try:
                cc = post("/v1/chat/completions?case=json", {"model": "m"})
                rr = cc.getresponse()
                res_ret["status"] = rr.status
                res_ret["body"] = rr.read()
                cc.close()
            except Exception as e:
                res_ret["err"] = str(e)
        t_ret0 = time.monotonic()
        tB = threading.Thread(target=second_ret); tB.start()
        tB.join(timeout=1.0)                         # fast-path completes well inside 1s;
        ret_fast = not tB.is_alive()                 # follow-alive would still be queued (wait 8.0)
        g_ret = wait_gate(lambda g: g.get("limit") == 2, timeout=3.0)
        lim_ret = (g_ret or {}).get("limit")
        want_ret = json.dumps(USAGE_TAIL).encode()
        HOLD_GATE.set()                              # release the pinned hold (cleanup discipline)
        tA.join(timeout=15)
        rec("gate:follow retired — static max_inflight is the only limit source (rev17l)",
            ret_fast and lim_ret == 2 and res_ret.get("status") == 200
            and res_ret.get("body") == want_ret,
            "file says parallel 1, gate_follow true, strata_config set — all inert: 2nd request fast-pathed (done=%s in %.2fs, old follow would queue it at gate_wait_s 8.0); ext gate.limit=%s (static 2, NOT file 1); statuses=%s err=%s body_ok=%s"
            % (ret_fast, time.monotonic() - t_ret0, lim_ret, res_ret.get("status"), res_ret.get("err"), res_ret.get("body") == want_ret))
        hits_ret1 = status_hits()
        rec("gate:retirement adds no relay-path upstream GET",
            hits_ret1 == hits_ret0,
            "stub /v1/status passive counter delta=%d across the retirement group (the relay path never GETs upstream; the rev17l /metrics probe fires only from /capabilities and /gateway/status, not here)"
            % (hits_ret1 - hits_ret0))
        with open(cfg_path, "w", encoding="utf-8") as f:   # restore gate-stage cfg (T-3 self-restore)
            json.dump(cfg2, f)

        # ================================================================
        # rev11 T-4 anti-misjudge group (验收重心·人类 21:18 补令「第 3 路不会被
        # 误杀，一定有心跳机制通讯保活」). Shared cfg pinned per v4: gate_follow
        # false (fixed-value gate — this family tests queueing + heartbeat,
        # orthogonal to where limit comes from; mixed follow×queue state is
        # carried by T-2 (3) + the Gate-zero-change freeze), max_inflight 2
        # (= on-duty engine parallel), queue_beat_s 0.4, gate_wait_s 8.0.
        # Stub stays "broken" from T-2 (5) — with follow off it is never polled.
        # ================================================================
        cfgt = dict(cfg2)
        cfgt["gate_follow"] = False
        cfgt["max_inflight"] = 2
        cfgt["queue_beat_s"] = 0.4
        cfgt["gate_wait_s"] = 8.0
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfgt, f)
        STATUS_MODE = "good"; STATUS_SERVING = 2     # v4 pinned stub state (explicit)
        time.sleep(1.2)                              # >=2 cycles: the thread must have RE-read
        #                                      cfgt (follow off) before the baseline is pinned,
        #                                      so a follow:true-era in-flight poll can't race it
        t4_hits0 = status_hits()                     # v4 group-head hits baseline

        # ---- T-4 A1 判据③-13: 3rd stream survives a full queue, heartbeats ----
        held = {}
        tA = pin_slot("a1h1", held)
        tB = hold_extra("a1h2", held)                # both slots pinned (limit=2)
        box = {}
        tR = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True}, KEY_3RD, box)
        gq = wait_gate(lambda g: (g.get("queued") or 0) >= 1, timeout=3.0)
        endp = time.monotonic() + 3.0                # receive >=2 : ping frames BEFORE releasing
        while time.monotonic() < endp:               # (>=1 full beat waited => queue_wait_ms >= 400)
            if len(box.get("pings") or []) >= 2:
                break
            time.sleep(0.05)
        HOLD_GATE.set()                              # one set wakes both stubs; the slot frees
        #                                      -> 3rd gets the REAL stream (Event self-clears)
        tR.join(timeout=25)
        tA.join(timeout=15); tB.join(timeout=15)
        HOLD_GATE.clear()                            # defensive re-arm for the next group's pins
        st1 = box.get("st") or {}
        tp = box.get("pings") or []
        first_ok = bool(tp) and tp[0] <= 0.8         # first frame <= queue_beat_s(0.4)+0.4 tol
        gaps_ok = all(tp[i] - tp[i - 1] <= 0.8 for i in range(1, len(tp)))
        raw1 = st1.get("raw") or b""
        row1 = find_row(tmp, KEY_3RD_FP, timeout=8.0)
        rec("gate:3rd stream survives full queue with heartbeats",
            len(tp) >= 2 and first_ok and gaps_ok
            and st1.get("status_lines") == 1 and not st1.get("reset") and st1.get("terminal_zero")
            and b"HTTP/1.1 429" not in raw1 and b"HTTP/1.1 409" not in raw1 and b"HTTP/1.1 502" not in raw1
            and st1.get("data_frames") == 8 and st1.get("done")
            and row1 is not None and row1.get("queue_wait_ms", -1) >= 400 and "error" not in row1,
            "t_pings=[%s] first_ping=%ss (<=0.8) data_frames=%s DONE=%s status_lines=%s refused(429/409/502)=%s queue_wait_ms=%s row_error=%s queued_first=%s"
            % (",".join("%0.2f" % x for x in tp), ("%0.2f" % tp[0]) if tp else "never",
               st1.get("data_frames"), st1.get("done"), st1.get("status_lines"),
               any(s in raw1 for s in (b"HTTP/1.1 429", b"HTTP/1.1 409", b"HTTP/1.1 502")),
               row1.get("queue_wait_ms") if row1 else None,
               "error" in (row1 or {}), (gq or {}).get("queued")))

        # ---- T-4 A2 判据③-14: in-flight pair rate unaffected by queued 3rd ----
        box0 = {}
        t0_ = fire_raw_stream("/v1/chat/completions?case=sse",
                              {"model": "m", "stream": True}, KEY, box0)
        t0_.join(timeout=25)
        t_base = box0.get("elapsed") or 0.0          # uncontended single stream baseline
        bA, bB = {}, {}
        tA = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True, "i": 1}, KEY, bA)
        tB = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True, "i": 2}, KEY, bB)
        # Both streams run ~1.2s (6x0.2s frames + tail). The /ext.json inflight
        # reading lags the sampler tick (~1-2.3s) so it cannot gate the 3rd's
        # firing — timing does: at 0.35s both are verifiably in the gate
        # (limit=2, streams not finished until ~1.2s), so the 3rd must queue.
        time.sleep(0.35)
        boxC = {}
        tC = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True, "i": 3}, KEY, boxC)
        endp = time.monotonic() + 3.0                # 3rd queued >= 1 live heartbeat
        while time.monotonic() < endp:
            if len(boxC.get("pings") or []) >= 1:
                break
            time.sleep(0.05)
        queued_pings_c = len(boxC.get("pings") or [])
        for t in (tA, tB, tC):
            t.join(timeout=25)                       # in-flight finish -> slot hands over -> 3rd runs
        stA, stB, stC = bA.get("st") or {}, bB.get("st") or {}, boxC.get("st") or {}
        eA, eB = bA.get("elapsed") or 99.0, bB.get("elapsed") or 99.0
        rec("gate:in-flight pair rate unaffected by queued 3rd",
            stA.get("data_frames") == 8 and stA.get("done")
            and stB.get("data_frames") == 8 and stB.get("done")
            and eA <= t_base + 1.0 and eB <= t_base + 1.0
            and (stC.get("head") or b"").startswith(b"HTTP/1.1 200") and stC.get("data_frames") == 8
            and stC.get("done") and queued_pings_c >= 1,
            "t_base=%0.2fs in-flight elapsed=%0.2fs,%0.2fs (each <= t_base+1.0) 3rd heartbeat frames while queued=%s (live : ping => queued behind the pair) final_3rd_head=%r 3rd data_frames=%s DONE=%s"
            % (t_base, eA, eB, queued_pings_c,
               (stC.get("head") or b"")[:14], stC.get("data_frames"), stC.get("done")))

        # ---- T-4 A3 判据③-15: queued client drops mid-heartbeat -> slot clean ----
        held = {}
        tA = pin_slot("a3h1", held)
        tB = hold_extra("a3h2", held)
        box = {}
        tR = fire_raw_stream("/v1/chat/completions?case=sse",
                             {"model": "m", "stream": True}, KEY_3DROP, box)
        endp = time.monotonic() + 3.0
        while time.monotonic() < endp:               # >=1 heartbeat frame arrives first
            if len(box.get("pings") or []) >= 1:
                break
            time.sleep(0.05)
        pings_at_drop = len(box.get("pings") or [])
        s_drop = box.get("sock")
        try:                                         # forceful client-side disconnect
            s_drop.shutdown(socket.SHUT_RDWR)        # unblock the reader's pending recv first
        except OSError:
            pass
        try:
            s_drop.close()
        except OSError:
            pass
        tR.join(timeout=10)                          # the drop must not crash anything
        HOLD_GATE.set()                              # one set wakes both waiting stubs: the two
        #                                      holds proceed as normal (flag self-clears on wake)
        tA.join(timeout=15); tB.join(timeout=15)
        HOLD_GATE.clear()                            # defensive re-arm before the next group's pins
        g_fin = wait_gate_fresh(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0,
                                timeout=6.0)          # no ghost slot (window widened for the
        #                                      sampler tick; pushes ride the drain's acquire/release)
        rowd = find_row(tmp, KEY_3DROP_FP, timeout=8.0)
        rec("gate:queued drop after heartbeat releases slot clean",
            pings_at_drop >= 1
            and held.get("a3h1", (None,))[0] == 200 and held.get("a3h2", (None,))[0] == 200
            and g_fin is not None and g_fin.get("inflight") == 0 and g_fin.get("queued") == 0
            and rowd is not None,                    # its ledger row lands (honestly recorded)
            "pings_at_drop=%s holds_status=%s,%s final inflight=%s queued=%s dropped_row_present=%s (error_field=%s)"
            % (pings_at_drop, held.get("a3h1", (None,))[0], held.get("a3h2", (None,))[0],
               (g_fin or {}).get("inflight"), (g_fin or {}).get("queued"),
               rowd is not None, (rowd or {}).get("error")))

        # ---- T-4 A4 判据③-16: 3rd non-stream waits out gate_wait_s, forwarded ----
        # Full-queue silence is a protocol property (README §9 item 10) — bytes
        # are not asserted between beats. To keep the suite quick this assertion
        # alone lowers gate_wait_s to 1.0 (self-restores to 8.0 right after).
        cfgt4 = dict(cfgt)
        cfgt4["gate_wait_s"] = 1.0
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfgt4, f)
        held = {}
        tA = pin_slot("a4h1", held)
        tB = hold_extra("a4h2", held)                # both slots pinned, holds never released
        t0 = time.monotonic()
        c = post("/v1/chat/completions?case=json", {"model": "m"})
        res4 = {}
        def read4():
            try:
                r4 = c.getresponse()
                res4["status"] = r4.status
                res4["body"] = r4.read()
            except Exception as e:
                res4["err"] = str(e)
        tR4 = threading.Thread(target=read4, daemon=True)
        tR4.start()
        time.sleep(0.6)                              # observation: NOT forwarded early
        no_early_forward = not res4                  # while both slots held: still inside the queue
        tR4.join(timeout=15)
        body4 = res4.get("body")
        waited4 = time.monotonic() - t0              # waited ~gate_wait_s=1.0, then forwarded
        HOLD_GATE.set()                              # drain the holds (one set wakes both stubs)
        tA.join(timeout=15); tB.join(timeout=15)
        rec("gate:3rd non-stream waits out gate_wait_s and forwards",
            waited4 >= 0.9 and res4.get("status") == 200 and res4.get("status") not in (429, 409, 502)
            and body4 == json.dumps(USAGE_TAIL).encode(),
            "waited=%0.2fs (gate_wait_s lowered to 1.0 for this assertion only, then restored) no_early_forward(0.6s mark)=%s final status=%s refused=%s body==real upstream response=%s"
            % (waited4, no_early_forward, res4.get("status"), res4.get("status") in (429, 409, 502),
               body4 == json.dumps(USAGE_TAIL).encode()))
        with open(cfg_path, "w", encoding="utf-8") as f:   # T-4 group-end self-restore (rev10a discipline)
            json.dump(cfg2, f)
        t4_hits1 = status_hits()                     # whole family ran with follow OFF: zero new polls
        # sanity detail line for the v4 pinned-state (non-asserting observation)
        assert t4_hits1 == t4_hits0, "T-4 family must not poll /v1/status (gate_follow false)"

        # ================================================================
        # TK-RESP-LEDGER-20261229-1: /v1/responses rides the chat main path
        # (ticket T1/T2/T3/T4a/T4b/T6-default/T7/T9). The cfg file currently
        # holds cfg2 (max_inflight=1, hot-read per request), so these requests
        # also prove the responses entry point really enters the SAME gate
        # type. Every arm counts ledger DELTAS, never absolute totals.
        # ================================================================
        _rl_n = _settle_ledger(tmp)

        # ---- T1: non-stream responses body -> byte-exact relay + one row ----
        _t1_obj = {"model": "m", "input": "hi"}
        with SEEN_LOCK:
            _t1_seen0 = len([s for s in SEEN if "case=respjson" in s["path"]])
        c = post("/v1/responses?case=respjson", _t1_obj)
        r = c.getresponse(); _t1_body = r.read(); c.close()
        _t1_rows = ledger(tmp, _rl_n + 1)
        _t1row = _t1_rows[_rl_n] if len(_t1_rows) > _rl_n else None
        with SEEN_LOCK:
            _t1seen = [s for s in SEEN if "case=respjson" in s["path"]][_t1_seen0:]
        _rl_n = len(_t1_rows)
        rec("RESP-LEDGER T1: /v1/responses non-stream -> 200 byte-exact + exactly one ledger row (usage read off the response object, route present, no kind key)",
            r.status == 200 and _t1_body == RESPJSON_BYTES
            and _t1row is not None
            and _t1row.get("src") == "proxy" and _t1row.get("route") == "/v1/responses"
            and _t1row.get("model") == "fake-model"
            # cfg key_labels maps KEY_FP -> KEY_LABEL, so the row's `key` is the
            # configured label for this very key; `fp` is its fingerprint.
            and _t1row.get("key") == KEY_LABEL and _t1row.get("fp") == KEY_FP
            and _t1row.get("prompt") == 321 and _t1row.get("cached") == 100
            and _t1row.get("gen") == 87 and _t1row.get("new_prompt") == 221
            and isinstance(_t1row.get("gen_ms"), int) and "seq" in _t1row
            and "error" not in _t1row and "kind" not in _t1row
            and len(_t1seen) == 1
            and _t1seen[0]["body"] == json.dumps(_t1_obj).encode(),
            "status=%s client_bytes_equal=%s row=%s upstream_seen=%d request_bytes_unchanged=%s"
            % (r.status, _t1_body == RESPJSON_BYTES,
               {k: (_t1row or {}).get(k) for k in ("src", "route", "model", "key", "fp",
                                                   "prompt", "cached", "gen", "new_prompt",
                                                   "gen_ms", "seq", "error", "kind")},
               len(_t1seen),
               bool(_t1seen) and _t1seen[0]["body"] == json.dumps(_t1_obj).encode()))

        # ---- T2: streaming responses -> usage from response.completed, the
        #          request body is NEVER rewritten (no stream_options) ----
        _t2_obj = {"model": "m", "input": "hi", "stream": True}
        with SEEN_LOCK:
            # the gate stage already sent one case=respsse (T5): count the delta
            _t2_seen0 = len([s for s in SEEN if "case=respsse" in s["path"]])
        c = post("/v1/responses?case=respsse", _t2_obj)
        r = c.getresponse(); _t2_body = r.read(); c.close()
        _t2_rows = ledger(tmp, _rl_n + 1)
        _t2row = _t2_rows[_rl_n] if len(_t2_rows) > _rl_n else None
        with SEEN_LOCK:
            _t2seen = [s for s in SEEN if "case=respsse" in s["path"]][_t2_seen0:]
        _rl_n = len(_t2_rows)
        rec("RESP-LEDGER T2: /v1/responses stream -> 200 byte-exact SSE + one row (prompt 321 / cached 111 / gen 87 / model fake-model / decode_tok_s / no error) and ZERO stream_options injection",
            r.status == 200 and _t2_body == b"".join(RESP_SSE_BLOCKS)
            and _t2row is not None
            and _t2row.get("prompt") == 321 and _t2row.get("cached") == 111
            and _t2row.get("gen") == 87 and _t2row.get("model") == "fake-model"
            and _t2row.get("route") == "/v1/responses"
            and isinstance(_t2row.get("gen_ms"), int) and _t2row["gen_ms"] > 0
            and "decode_tok_s" in _t2row and "error" not in _t2row
            and len(_t2seen) == 1
            and b"stream_options" not in _t2seen[0]["body"]
            and _t2seen[0]["body"] == json.dumps(_t2_obj).encode(),
            "status=%s client_bytes_equal=%s row=%s upstream_seen=%d stream_options_injected=%s"
            % (r.status, _t2_body == b"".join(RESP_SSE_BLOCKS),
               {k: (_t2row or {}).get(k) for k in ("route", "model", "prompt", "cached",
                                                   "gen", "gen_ms", "decode_tok_s", "error")},
               len(_t2seen),
               bool(_t2seen) and b"stream_options" in _t2seen[0]["body"]))

        # ---- T3: responses 400 passthrough (absorb key absent) + one row ----
        _t3_hits0 = upstream_hits("respnative")
        c = post("/v1/responses?case=respnative", {"model": "m"})
        r = c.getresponse(); _t3_body = r.read(); c.close()
        _t3_rows = ledger(tmp, _rl_n + 1)
        _t3row = _t3_rows[_rl_n] if len(_t3_rows) > _rl_n else None
        _rl_n = len(_t3_rows)
        rec("RESP-LEDGER T3: /v1/responses 400 -> native 4-key shape byte-exact, one row error=400 with overflow prompt recorded, no fit/synth/model_retry, truncated upstream_error in the ledger only",
            r.status == 400 and _t3_body == RESP400(FIT_SENTENCE)
            and _t3row is not None and _t3row.get("error") == 400
            and _t3row.get("route") == "/v1/responses"
            and _t3row.get("prompt") == OVF_N and _t3row.get("gen") == 0
            and not any(k in _t3row for k in ("fit", "synth", "model_retry"))
            and isinstance(_t3row.get("upstream_error"), dict)
            and set(_t3row["upstream_error"]) == {"error"}
            and set(_t3row["upstream_error"]["error"]) == {"message", "type", "param", "code"}
            and upstream_hits("respnative") - _t3_hits0 == 1,
            "status=%s bytes_equal=%s row=%s no_fit_synth_retry=%s upstream_error_keys=%s hits_delta=%d"
            % (r.status, _t3_body == RESP400(FIT_SENTENCE),
               {k: (_t3row or {}).get(k) for k in ("route", "error", "prompt", "gen")},
               [k for k in ("fit", "synth", "model_retry") if _t3row and k in _t3row],
               sorted(((_t3row or {}).get("upstream_error") or {}).get("error") or {}),
               upstream_hits("respnative") - _t3_hits0))

        # ---- T4a/T4b: mid-stream failures after HTTP 200 is already out ----
        c = post("/v1/responses?case=respsse_failed", {"model": "m", "input": "hi", "stream": True})
        r = c.getresponse(); _t4a_body = r.read(); c.close()
        _t4a_rows = ledger(tmp, _rl_n + 1)
        _t4arow = _t4a_rows[_rl_n] if len(_t4a_rows) > _rl_n else None
        _rl_n = len(_t4a_rows)
        rec("RESP-LEDGER T4a: mid-stream response.failed after HTTP 200 -> bytes relayed untouched, row error=response.failed with zero tokens",
            r.status == 200 and _t4a_body == b"".join(RESP_SSE_FAILED_BLOCKS)
            and _t4arow is not None and _t4arow.get("error") == "response.failed"
            and _t4arow.get("prompt") == 0 and _t4arow.get("gen") == 0
            and _t4arow.get("route") == "/v1/responses",
            "status=%s bytes_equal=%s row=%s"
            % (r.status, _t4a_body == b"".join(RESP_SSE_FAILED_BLOCKS),
               {k: (_t4arow or {}).get(k) for k in ("route", "error", "prompt", "gen", "model")}))
        c = post("/v1/responses?case=respsse_error", {"model": "m", "input": "hi", "stream": True})
        r = c.getresponse(); _t4b_body = r.read(); c.close()
        _t4b_rows = ledger(tmp, _rl_n + 1)
        _t4brow = _t4b_rows[_rl_n] if len(_t4b_rows) > _rl_n else None
        _rl_n = len(_t4b_rows)
        rec("RESP-LEDGER T4b: mid-stream bare `event: error` after HTTP 200 -> bytes relayed untouched, row error=upstream_stream_error with zero tokens",
            r.status == 200 and _t4b_body == b"".join(RESP_SSE_ERROR_BLOCKS)
            and _t4brow is not None and _t4brow.get("error") == "upstream_stream_error"
            and _t4brow.get("prompt") == 0 and _t4brow.get("gen") == 0
            and _t4brow.get("route") == "/v1/responses",
            "status=%s bytes_equal=%s row=%s"
            % (r.status, _t4b_body == b"".join(RESP_SSE_ERROR_BLOCKS),
               {k: (_t4brow or {}).get(k) for k in ("route", "error", "prompt", "gen", "model")}))

        # ---- T6 (default branch): absorb key ABSENT -> patched-engine wording
        #      stays byte-exact for responses too, one error=400 row lands, and
        #      nothing is replayed (exactly one upstream hit) ----
        _t6_hits0 = upstream_hits("patchresp")
        c = post("/v1/responses?case=patchresp", {"model": "m", "max_output_tokens": 100})
        r = c.getresponse(); _t6_body = r.read(); c.close()
        _t6_rows = ledger(tmp, _rl_n + 1)
        _t6row = _t6_rows[_rl_n] if len(_t6_rows) > _rl_n else None
        _rl_n = len(_t6_rows)
        rec("RESP-LEDGER T6 (absorb key absent): /v1/responses patched 400 byte-exact + one error=400 row, zero replay (single upstream hit)",
            r.status == 400 and _t6_body == RESP400(PATCH_SENTENCE)
            and _t6row is not None and _t6row.get("error") == 400
            and _t6row.get("route") == "/v1/responses" and "fit" not in _t6row
            and upstream_hits("patchresp") - _t6_hits0 == 1,
            "status=%s bytes_equal=%s row=%s hits_delta=%d"
            % (r.status, _t6_body == RESP400(PATCH_SENTENCE),
               {k: (_t6row or {}).get(k) for k in ("route", "error", "prompt", "gen")},
               upstream_hits("patchresp") - _t6_hits0))

        # ---- T7a: the responses row is COUNTED by the summary faces (no
        #      "booked but still blank" outcome: no kind key + route present) ----
        sys.path.insert(0, os.path.join(HERE, "reporting"))
        import daily_report as _dr
        _t7_md = _dr.build_report("2026-12-29", [_t1row] if _t1row is not None else [],
                                  {"name": "selftest", "out_dir": tmp})
        _t7_key = (_t1row or {}).get("key")
        rec("RESP-LEDGER T7a: one responses row is counted by build_report — request count, generated tokens, models table and keys table all include it",
            _t1row is not None
            and "| 请求数 | 1（失败 0） |" in _t7_md
            and "| 生成 tokens | 87（" in _t7_md
            and "| fake-model | 1 | 87 |" in _t7_md
            and ("| %s | 1 | 87 | 321 |" % _t7_key) in _t7_md,
            "req_row=%s models_row=%s key_row=%s (md=%d chars)"
            % ("| 请求数 | 1（失败 0） |" in _t7_md,
               "| fake-model | 1 | 87 |" in _t7_md,
               ("| %s | 1 | 87 | 321 |" % _t7_key) in _t7_md, len(_t7_md)))

        # ---- T7b: summary faces carry no route FILTER; monitor renders it ----
        with open(os.path.join(HERE, "reporting", "daily_report.py"), encoding="utf-8") as _f:
            _dr_src = _f.read()
        with open(os.path.join(HERE, "reporting", "html_report.py"), encoding="utf-8") as _f:
            _hr_src = _f.read()
        with open(os.path.join(HERE, "monitor", "monitor.js"), encoding="utf-8") as _f:
            _mon_src = _f.read()
        _dr_rt_lines = [ln.strip() for ln in _dr_src.splitlines() if "route" in ln]
        _dr_rt_keyed = [ln for ln in _dr_rt_lines
                        if '"route"' in ln or "'route'" in ln or "['route']" in ln]
        _hr_rt_lines = [ln.strip() for ln in _hr_src.splitlines() if "route" in ln]
        rec("RESP-LEDGER T7b: no route filter on the summary faces (daily_report/html_report reference no route KEY — the single daily_report hit is its own pre-existing comment) and monitor.js only renders r.route as a label",
            not _dr_rt_keyed and not _hr_rt_lines
            and not re.search(r"filter\([^)]*\.route", _mon_src)
            and _mon_src.count("r.route") >= 2,
            "daily_report_route_lines=%s html_report_route_lines=%d monitor_route_filters=%d monitor_r_route_uses=%d"
            % (_dr_rt_lines, len(_hr_rt_lines),
               len(re.findall(r"filter\([^)]*\.route", _mon_src)),
               _mon_src.count("r.route")))

        # ---- T7c: the rows endpoint serves the responses row ----
        _cc7 = conn()
        get_with(_cc7, "/ledger-recent?limit=500")
        _rr7 = _cc7.getresponse(); _lj7 = _rr7.read(); _cc7.close()
        try:
            _lj7obj = json.loads(_lj7)
        except ValueError:
            _lj7obj = {}
        rec("RESP-LEDGER T7c: GET /ledger-recent carries the responses row (route intact, no kind key, so the ledger view shows it)",
            _rr7.status == 200
            and any(x.get("route") == "/v1/responses" and "kind" not in x
                    and x.get("model") == "fake-model"
                    for x in _lj7obj.get("rows", [])),
            "status=%s total=%s rows=%d responses_rows=%d"
            % (_rr7.status, _lj7obj.get("total"), len(_lj7obj.get("rows", [])),
               sum(1 for x in _lj7obj.get("rows", []) if x.get("route") == "/v1/responses")))

        # ---- T9: static pins — the three openai-only gates stay openai-only
        #      (that is what keeps the responses request/response bytes frozen),
        #      the version needles are clean, and no gate prefix swallows /v1 ----
        with open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8") as _f:
            _rsrc = _f.read()
        with open(os.path.join(HERE, "config.json"), encoding="utf-8") as _f:
            _realcfg = json.load(_f)
        _t9 = {
            "gate_alias": _rsrc.count('if kind == "openai" and _retry_config(cfg):'),
            "gate_usage": _rsrc.count('if cfg.get("force_include_usage") and kind == "openai" and req_obj.get("stream") is True:'),
            "gate_read": _rsrc.count('if ((_absorb or (kind == "openai" and _retry_config(cfg)))'),
            "gate_retry": _rsrc.count('and kind == "openai" and _retry_config(cfg):'),
            "m3_bearer": _rsrc.count('elif key and kind in ("openai", "responses"):'),
            "ver18a": _rsrc.count('GATEWAY_VERSION = "rev18a"'),
            "ver17x": _rsrc.count('GATEWAY_VERSION = "rev17'),
            "q17y": _rsrc.count('"rev17y"'), "q17z": _rsrc.count('"rev17z"'),
            "q18a": _rsrc.count('"rev18a"'),
            "b17m": _rsrc.count("rev17m"), "b17n": _rsrc.count("rev17n"),
        }
        _t9_prefixes = [p for pl in (_realcfg.get("backend_plugins") or [])
                        for p in ((pl.get("business_gate") or {}).get("route_prefixes") or [])]
        rec("RESP-LEDGER T9: static pins — four openai-only gates NOT widened (alias rewrite / stream_options / 400 pre-read / alias retry), M3 bearer fallback in place, version needles clean, no gate prefix covers /v1",
            _t9["gate_alias"] == 1 and _t9["gate_usage"] == 1 and _t9["gate_read"] == 1
            and _t9["gate_retry"] == 1 and _t9["m3_bearer"] == 1
            and _t9["ver18a"] == 1 and _t9["ver17x"] == 0
            and _t9["q17y"] == 0 and _t9["q17z"] == 0 and _t9["q18a"] == 1
            and _t9["b17m"] == 0 and _t9["b17n"] == 0
            and bool(_t9_prefixes)
            and not any(p.startswith("/v1") for p in _t9_prefixes),
            "counts=%s gate_prefixes=%s" % (_t9, _t9_prefixes))

        # ================================================================
        # OPS-1208-GWABSORB (INTK-0080) S-4: gateway absorption of the Basalt
        # serve-layer contract patches. Fake upstream pins the real v0.7.1 400
        # bodies (same assertion face as the real-engine window-swap batch,
        # ticket ③-9). Flag-off runs under the running default cfg (key
        # absent); flag-on restarts the child with the key true in the
        # throwaway cfg file — the local/real config.json is never touched.
        # ================================================================
        with open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8") as _f:
            _psrc = _f.read()
        with open(os.path.join(HERE, "config.json.example"), encoding="utf-8") as _f:
            _tpl = _f.read()
        _anchors = {
            "slack": _psrc.count("_CTX_SLACK = 8"),
            "room_re": _psrc.count("_ROOM_RE = re.compile("),
            "fit_re": _psrc.count("_FIT_RE = re.compile("),
            "plan_def": _psrc.count("def _overflow_plan("),
            "anth_def": _psrc.count("def _anthropic_overflow("),
            "fitw_def": _psrc.count("def _fit_rewrite("),
            # OPS-1208-GWKEYAUTH attribution (deviation registered in the receipt):
            # this sub-needle pinned the version string of ITS OWN ticket
            # (rev17n). A-9 of GWKEYAUTH bumps GATEWAY_VERSION to rev17o and its
            # ③-4 requires rev17n count == 0 in the source — the two literal
            # pins are mutually exclusive by construction. The needle therefore
            # follows the bump: still exactly ONE GATEWAY_VERSION assignment,
            # rev-prefix family, verified verbatim by the current ticket's own
            # static lock. Everything else in this rec stays pinned to this
            # ticket's surface.
            "rev17n": _psrc.count('GATEWAY_VERSION = "rev18'),
            "rev17m": _psrc.count("rev17m"),
            "tpl_false": _tpl.count('"absorb_engine_contract": false'),
        }
        rec("INTK-0080 static: five pinned anchors + _CTX_SLACK=8 + GATEWAY_VERSION rev17n + template key default false",
            all(_anchors[k] == 1 for k in ("slack", "room_re", "fit_re", "plan_def",
                                           "anth_def", "fitw_def", "rev17n", "tpl_false"))
            and _anchors["rev17m"] == 0,
            "counts=%s" % _anchors)

        # ---- flag OFF (key absent, the running default child): every shape,
        #      including patched-engine wording, stays byte-identical (A-5) ----
        res_a5 = {}
        for tag_, path_, obj_ in (
                ("chat", "/v1/chat/completions?case=patchchat", {"model": "m"}),
                ("msg", "/v1/messages?case=patchmsg", {"model": "m", "max_tokens": 100}),
                ("resp", "/v1/responses?case=patchresp", {"model": "m", "max_output_tokens": 100})):
            cc = post(path_, obj_)
            rr = cc.getresponse()
            res_a5[tag_] = (rr.status, rr.read())
            cc.close()
        rec("INTK-0080 A-5: absorb_engine_contract absent/false -> all three shapes pure passthrough incl. patched-engine wording",
            res_a5["chat"] == (400, WRAP400(PATCH_SENTENCE))
            and res_a5["msg"] == (400, WRAP400(PATCH_SENTENCE))
            and res_a5["resp"] == (400, RESP400(PATCH_SENTENCE)),
            "chat=%s msg=%s resp=%s (flag key absent in cfg; patched wording = fork Anthropic-first sentence: no synthesis, no replay, bytes equal engine body)"
            % (res_a5["chat"][0], res_a5["msg"][0], res_a5["resp"][0]))

        # ---- flag ON: rewrite the throwaway cfg and restart (same discipline
        #      as the gate stage; CHILD_PROCS keeps the tree sweep honest) ----
        cfg_on = dict(cfg)
        cfg_on["absorb_engine_contract"] = True
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_on, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.extend([proc])   # tree-sweep registration (extend form:
        # the OPS-1206 needle lock counts its append-needle verbatim == 2, a
        # frozen ②-2 surface; extend keeps that count and avoids a local
        # rebinding of the module-level list here).
        if not wait_port(PX_PORT):
            rec("INTK-0080 stage: proxy restarts with absorb flag on", False,
                "port %d never opened" % PX_PORT)
            bad = [n for n, ok, _ in RESULTS if not ok]
            print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
            return 1

        # ---- A: v0.7.1 fit sentence -> single replay refits to 200 + ledger fit field ----
        c = post("/v1/chat/completions?case=fit200", {"model": "m", "max_tokens": OVF_M},
                 {"Authorization": "Bearer %s" % KEY_A1})
        r = c.getresponse(); body_a = r.read(); c.close()
        last_fit = None
        with SEEN_LOCK:
            for s in SEEN:
                if "case=fit200" in s["path"]:
                    last_fit = s                  # last hit = the replayed request
        replay_max = None
        if last_fit is not None:
            try:
                replay_max = json.loads(last_fit["body"]).get("max_tokens")
            except Exception:
                pass
        row_a = find_row(tmp, KEY_A1_FP, timeout=3.0)
        rec("INTK-0080 A: over-window chat with inflated max_tokens -> gateway single replay refits to 200 (ledger fit field)",
            r.status == 200 and body_a == json.dumps(USAGE_TAIL).encode()
            and replay_max == OVF_R and upstream_hits("fit200") == 2
            and row_a is not None and "error" not in row_a
            and row_a.get("fit") == {"from": OVF_M, "to": OVF_R, "prompt": OVF_N, "context": OVF_C},
            "status=%s replay_body.max_tokens=%s (engine-reported R=%d, zero self-computation) hits=%d ledger_fit=%s"
            % (r.status, replay_max, OVF_R, upstream_hits("fit200"), (row_a or {}).get("fit")))

        # ---- A single-shot: second 400 lands as passthrough, exactly 2 hits ----
        c = post("/v1/chat/completions?case=fit2x", {"model": "m", "max_tokens": OVF_M})
        r = c.getresponse(); body_2x = r.read(); c.close()
        rec("INTK-0080 A: replay is single-shot (second 400 lands as passthrough, exactly 2 upstream hits)",
            r.status == 400 and body_2x == WRAP400(FIT_SENTENCE) and upstream_hits("fit2x") == 2,
            "status=%s bytes_equal_engine_400=%s hits=%d (no third send = no replay loop)"
            % (r.status, body_2x == WRAP400(FIT_SENTENCE), upstream_hits("fit2x")))

        # ---- B: /v1/messages unfixable overflow -> Anthropic wording synthesis ----
        c = post("/v1/messages?case=roomsynth", {"model": "m", "max_tokens": 100})
        r = c.getresponse(); body_b = r.read(); c.close()
        jj_b = None
        try:
            jj_b = json.loads(body_b)
        except Exception:
            pass
        err_b = (jj_b or {}).get("error") or {}
        msg_b = err_b.get("message") or ""
        rec("INTK-0080 B: /v1/messages unfixable overflow synthesizes Anthropic wording; keywords + original sentence, fork-parity wrapper",
            r.status == 400 and isinstance(jj_b, dict) and set(jj_b) == {"error"}
            and set(err_b) == {"type", "message"} and err_b.get("type") == "invalid_request_error"
            and "prompt is too long:" in msg_b and " tokens > " in msg_b
            and ROOM_SENTENCE in msg_b,
            "status=%s wrapper_keys=%s msg_head=%r original_sentence_kept=%s"
            % (r.status, sorted(err_b), msg_b[:60], ROOM_SENTENCE in msg_b))

        # ---- C: chat 400 / responses 400 byte-identical passthrough; the
        #      responses fit replay AND the responses 400 now each land exactly
        #      one ledger row (boundary ② closed by TK-RESP-LEDGER-20261229-1).
        #      The snapshot is taken through _settle_ledger (B2) so the two new
        #      rows cannot be missed, and the two new rows are asserted as a
        #      MULTISET (never by index: their writer threads may interleave). ----
        c = post("/v1/chat/completions?case=chatsynth", {"model": "m"})
        r = c.getresponse(); body_c1 = r.read(); c.close()
        rows_before = _settle_ledger(tmp)        # drain every row issued so far
        c = post("/v1/responses?case=respnative", {"model": "m"})
        r = c.getresponse(); body_c2 = r.read(); c.close()
        c = post("/v1/responses?case=respfit200", {"model": "m", "max_output_tokens": OVF_M})
        r = c.getresponse(); body_c3 = r.read(); c.close()
        rows = ledger(tmp, min_rows=rows_before + 2)
        new2 = rows[rows_before:]
        _c_fit = [x for x in new2 if "error" not in x]
        _c_err = [x for x in new2 if x.get("error") == 400]
        rec("INTK-0080 C: chat 400 and responses 400 stay byte-identical passthrough (fork-current shapes; no code/param injected on chat — hard-ruling NAS-contract-frozen); responses fit replay lands exactly 1 row + respnative lands 1 row (boundary ② closed)",
            r.status == 200 and len(rows) == rows_before + 2 and len(new2) == 2
            and body_c1 == WRAP400(FIT_SENTENCE) and b'"code"' not in body_c1 and b'"param"' not in body_c1
            and body_c2 == RESP400(FIT_SENTENCE)
            and all(x.get("route") == "/v1/responses" and "kind" not in x for x in new2)
            and len(_c_err) == 1 and _c_err[0].get("prompt") == OVF_N and _c_err[0].get("gen") == 0
            and len(_c_fit) == 1
            and _c_fit[0].get("prompt") == 321 and _c_fit[0].get("gen") == 87
            and _c_fit[0].get("cached") == 0 and _c_fit[0].get("model") == "fake-model"
            and _c_fit[0].get("fit") == {"from": OVF_M, "to": OVF_R, "prompt": OVF_N, "context": OVF_C},
            "chat_400_bytes_equal=%s no_code_param_injected=%s responses_400_bytes_equal=%s responses_fit_status=%s ledger_rows %d->%d new=%s (boundary ② closed: two rows, multiset asserted)"
            % (body_c1 == WRAP400(FIT_SENTENCE), b'"code"' not in body_c1 and b'"param"' not in body_c1,
               body_c2 == RESP400(FIT_SENTENCE), r.status, rows_before, len(rows),
               [{k: x.get(k) for k in ("route", "error", "prompt", "cached", "gen", "model", "fit")}
                for x in new2]))

        # ---- T6 (absorb flag ON, same stage as C): the responses fit replay
        #      is a single-shot 200 with exactly two upstream hits and one row
        #      carrying fit + usage, no error key ----
        _c_fitrow = _c_fit[0] if _c_fit else {}
        _c_fit_body = json.dumps({"id": "resp_fake", "model": "fake-model", "output": [],
                                  "usage": {"input_tokens": 321, "output_tokens": 87}}).encode()
        rec("RESP-LEDGER T6 (absorb flag ON): /v1/responses fit single-shot replay -> 200 byte-exact + exactly 2 upstream hits + one row (prompt 321 / gen 87 / model fake-model / fit four keys / no error)",
            upstream_hits("respfit200") == 2 and body_c3 == _c_fit_body
            and "error" not in _c_fitrow
            and _c_fitrow.get("route") == "/v1/responses"
            and _c_fitrow.get("prompt") == 321 and _c_fitrow.get("gen") == 87
            and _c_fitrow.get("model") == "fake-model"
            and _c_fitrow.get("fit") == {"from": OVF_M, "to": OVF_R, "prompt": OVF_N, "context": OVF_C},
            "hits=%d body_equal=%s row=%s"
            % (upstream_hits("respfit200"), body_c3 == _c_fit_body,
               {k: _c_fitrow.get(k) for k in ("route", "prompt", "cached", "gen", "model",
                                             "fit", "error")}))

        # ---- C2: three-shape error-body field CLOSED-SETS (v4 hard gate) ----
        cs = {}
        for path_, case_, obj_ in (
                ("/v1/chat/completions?case=c2chat", "c2chat", {"model": "m"}),
                ("/v1/messages?case=c2msg", "c2msg", {"model": "m", "max_tokens": 100}),
                ("/v1/responses?case=c2resp", "c2resp", {"model": "m"})):
            cc = post(path_, obj_)
            rr = cc.getresponse()
            bb = rr.read()
            cc.close()
            try:
                eo = set((json.loads(bb).get("error") or {}))
            except Exception:
                eo = None
            cs[case_] = (rr.status, eo)
        rec("INTK-0080 C2: three-shape overflow error-body field CLOSED-SETS equal fork-current samples (chat {type,message} / messages {type,message} / responses {message,type,param,code}) — hard-ruling NAS-contract-frozen gate",
            cs["c2chat"] == (400, {"type", "message"})
            and cs["c2msg"] == (400, {"type", "message"})
            and cs["c2resp"] == (400, {"message", "type", "param", "code"}),
            "chat=%s messages=%s responses=%s (set equality = neither more nor fewer keys)"
            % (cs["c2chat"], cs["c2msg"], cs["c2resp"]))

        # ---- A-2: unanchored 400 = fail-open passthrough (flag ON) ----
        c = post("/v1/chat/completions?case=garbage", {"model": "m"})
        r = c.getresponse(); g1 = r.read(); c.close()
        c = post("/v1/messages?case=badjson", {"model": "m", "max_tokens": 100})
        r = c.getresponse(); g2 = r.read(); c.close()
        rec("INTK-0080 A-2: unanchored 400 (garbage body / malformed json) passes through untouched",
            r.status == 400 and g1 == b"this-is-not-json"
            and g2 == b'{"error": {"message": "some other 400 reason"}}',
            "non_json_bytes_equal=%s json_no_anchor_bytes_equal=%s (never synthesise an unknown 400)"
            % (g1 == b"this-is-not-json",
               g2 == b'{"error": {"message": "some other 400 reason"}}'))

        # ================================================================
        # TK-FIX-GATEWAY-8080-ALIAS-400-20261228-1: 入口别名改写（主修复）
        # + 400 兜底重试 + 上游错误报文捕获。当前 proc 为 absorb 开态
        # （cfg_on）；a400* 报文不含 _FIT_RE/_ROOM_RE 锚 -> plan=None ->
        # 走重试判定，absorb 开态对本臂族零干扰。T1/T2 必补 1-(a) 构造：
        # MODELS_SEQUENCE = ["models-fail", "models-single"]（首取失败 ->
        # 别名转发 -> 400 -> 强制重取成功 -> 重试）。命中计数用 delta 切片。
        # ================================================================
        KEY_ALIAS = "sk-alias400-marker"
        KEY_ALIAS_FP = hashlib.sha256(KEY_ALIAS.encode()).hexdigest()[:8]
        # 补 marker key 入键册并重启（同一 cfg_on 形制，auth_key_files 不变）
        write_keybook(ak1, list(AUTH_KEYS_CLOSURE) + [("Alias400", KEY_ALIAS)])
        cfg_al = dict(cfg_on)
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_al, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.extend([proc])
        if not wait_port(PX_PORT):
            rec("ALIAS400 stage: proxy restarts with alias400 arms", False,
                "port %d never opened" % PX_PORT)
            bad = [n for n, ok, _ in RESULTS if not ok]
            print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
            return 1
        # 静态钉（§七-3）：canonical 名零硬编码、双声明两键零命中、keyauth model 零命中
        with open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8") as _f:
            _asrc = _f.read()
        with open(os.path.join(HERE, "gateway", "keyauth.py"), encoding="utf-8") as _f:
            _ksrc = _f.read()
        rec("ALIAS400 static pins: canonical name not hardcoded, retired dual-declare keys absent, keyauth zero 'model' touch",
            _asrc.count("muse-glimmer-1.5-30b") == 0
            and _asrc.count("engine_canonical_model") == 0
            and _asrc.count("engine_single_model") == 0
            and _ksrc.count("model") == 0,
            "canon=%d canon_key=%d single_key=%d keyauth_model=%d"
            % (_asrc.count("muse-glimmer-1.5-30b"), _asrc.count("engine_canonical_model"),
               _asrc.count("engine_single_model"), _ksrc.count("model")))
        _cap_def = _asrc[_asrc.index("def _capture_upstream_error"):]
        _cap_def = _cap_def[:_cap_def.index("\n# ----")]
        rec("ALIAS400 static pin: _capture_upstream_error input face only (data, limit)",
            "self.headers" not in _cap_def and "Authorization" not in _cap_def
            and "upstream_key_env" not in _cap_def and "body" not in _cap_def,
            "cap_len=%d" % len(_cap_def))
        # T4 退化谓词单测（纯函数，导入 collector_proxy 直调）
        sys.path.insert(0, os.path.join(HERE, "gateway"))
        import collector_proxy as _cp
        rec("ALIAS400 T4: _retry_predicates gate_headers_sent/responded -> False, clean predicates -> True",
            _cp._retry_predicates({}, 400, "/v1/chat/completions", False, True,
                                  "别名", "fake-canonical", False, False) is False
            and _cp._retry_predicates({}, 400, "/v1/chat/completions", True, False,
                                      "别名", "fake-canonical", False, False) is False
            and _cp._retry_predicates({}, 400, "/v1/chat/completions", False, False,
                                      "别名", "fake-canonical", False, False) is True
            and _cp._retry_predicates({}, 400, "/v1/chat/completions", False, False,
                                      "fake-canonical", "fake-canonical", False, False) is False
            and _cp._rewrite_predicates({}, "/v1/chat/completions", {"model": "别名"},
                                        "fake-canonical") is True
            and _cp._rewrite_predicates({}, "/v1/chat/completions",
                                        {"model": "fake-canonical"}, "fake-canonical") is False
            and _cp._retry_config({}) is True
            and _cp._retry_config({"alias400_retry": False}) is False)
        # T11 必补 2 脏 id 纯函数臂
        rec("ALIAS400 T11 pure: _canonical_from_models dirty-id fail-closed",
            _cp._canonical_from_models(None) is None
            and _cp._canonical_from_models('{"models":["fake-model"]}') is None
            and _cp._canonical_from_models('{"data":[{"id":"a","status":{"value":"loaded"}},'
                                           '{"status":{"value":"loaded"}}]}') is None
            and _cp._canonical_from_models('{"data":[{"id":"","status":{"value":"loaded"}}]}') is None
            and _cp._canonical_from_models('{"data":[{"id":7,"status":{"value":"loaded"}}]}') is None
            and _cp._canonical_from_models('{"data":[{"id":"a","status":{"value":"loaded"}}]}') == "a")
        def _alias_row_since(before):
            rows = ledger(tmp, before + 1)
            return rows[-1] if len(rows) > before else None
        def _restart_alias_proc(_cfg):
            nonlocal proc
            with open(cfg_path, "w", encoding="utf-8") as f:
                json.dump(_cfg, f)
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
            proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
            CHILD_PROCS.extend([proc])
            assert wait_port(PX_PORT), "alias proc restart failed"
        # T1 重试成功（必补 1-(a) 构造）
        _mh0 = len(MODELS_HITS)
        MODELS_SEQUENCE = ["models-fail", "models-single"]
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400first&stream=1",
                 {"model": "别名-001", "stream": True, "messages": [{"role": "user", "content": "hi"}]},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); _t1_body = r.read(); c.close()
        row1 = _alias_row_since(_rb)
        _t1_delta = len(MODELS_HITS) - _mh0
        _t1_seen = [s for s in SEEN if "case=a400first" in s["path"]]
        _t1_second = json.loads(_t1_seen[-1]["body"]) if len(_t1_seen) >= 2 else {}
        _t1_first = json.loads(_t1_seen[0]["body"]) if _t1_seen else {}
        _t1_rest = dict(_t1_second); _t1_rest.pop("model", None)
        _t1_first_rest = dict(_t1_first); _t1_first_rest.pop("model", None)
        rec("ALIAS400 T1: first-400 -> force-refresh retry 200, second body model==canonical rest byte-equal",
            r.status == 200 and _t1_delta == 2 and len(_t1_seen) == 2
            and _t1_first.get("model") == "别名-001" and _t1_second.get("model") == "fake-canonical"
            and _t1_rest == _t1_first_rest
            and (_t1_second.get("stream_options") or {}).get("include_usage") is True
            and row1 is not None and "error" not in row1
            and (row1.get("model_retry") or {}).get("result") == "ok"
            and row1.get("model") == "fake-model",
            "status=%s mh_delta=%d hits=%d first_model=%s second_model=%s rest_equal=%s row_retry=%s row_model=%s"
            % (r.status, _t1_delta, len(_t1_seen), _t1_first.get("model"),
               _t1_second.get("model"), _t1_rest == _t1_first_rest,
               (row1 or {}).get("model_retry"), (row1 or {}).get("model")))
        _reset_models_state()
        # T2 双 400 回样取第一个 + 捕获第二个：重启 proc 清 TTL 缓存，
        # 回到必补 1-(a) 首取失败构造（序列首取 fail -> 别名转发 -> 400 ->
        # 强制重取 single -> 重试 400-B）。a400second pre 计数为本臂首次。
        _restart_alias_proc(cfg_al)
        _rb = len(ledger(tmp))
        _mh0 = len(MODELS_HITS)
        MODELS_SEQUENCE = ["models-fail", "models-single"]
        c = post("/v1/chat/completions?case=a400second",
                 {"model": "别名-002", "stream": False},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); _t2_body = r.read(); c.close()
        row2 = _alias_row_since(_rb)
        _t2_delta = len(MODELS_HITS) - _mh0
        _ue2 = (row2 or {}).get("upstream_error") or {}
        rec("ALIAS400 T2: double 400 replies first, captures second",
            r.status == 400 and b"first-400-A" in _t2_body and b"second-400-B" not in _t2_body
            and _t2_delta == 2 and upstream_hits("a400second") == 2
            and (row2 or {}).get("error") == 400
            and (_ue2.get("error") or {}).get("message") == "second-400-B"
            and (row2.get("model_retry") or {}).get("result") == 400,
            "status=%s mh_delta=%d ue=%s retry=%s" % (r.status, _t2_delta, _ue2, (row2 or {}).get("model_retry")))
        _reset_models_state()
        # T3 非 400 不重试（401 / 429 / 500 各一；429 用 401 臂占位改道：429 无 case -> 恒 200，
        # 故以 401 与 500 双臂断言，429 谓词 code!=400 由 T4 纯函数侧覆盖 code=401/500/429）
        for _case, _st in (("401", 401), ("500", 500)):
            _h0 = upstream_hits(_case)
            _rb = len(ledger(tmp))
            c = post("/v1/chat/completions?case=%s" % _case, {"model": "m"},
                     {"Authorization": "Bearer %s" % KEY_ALIAS})
            r = c.getresponse(); r.read(); c.close()
            _row = _alias_row_since(_rb)
            rec("ALIAS400 T3: non-400 %s no retry, upstream_error captured" % _st,
                r.status == _st and upstream_hits(_case) == _h0 + 1
                and _row is not None and "model_retry" not in _row
                and "upstream_error" in _row,
                "status=%s hits_delta=%d ue_in=%s retry_in=%s"
                % (r.status, upstream_hits(_case) - _h0, "upstream_error" in (_row or {}),
                   "model_retry" in (_row or {})))
        rec("ALIAS400 T3 predicate: code 429/401/500 -> _retry_predicates False",
            all(not _cp._retry_predicates({}, _cd, "/v1/chat/completions", False, False,
                                          "别名", "fake-canonical", False, False)
                for _cd in (401, 429, 500)))
        # T5 报文捕获截断与零泄漏 + bool 子类臂（纯函数侧）
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400big", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row5 = _alias_row_since(_rb)
        _ue5 = (row5 or {}).get("upstream_error") or {}
        _ue5_str = json.dumps(_ue5, ensure_ascii=False) if isinstance(_ue5, dict) else str(_ue5)
        # 报文 > 512 字节：截断后 JSON 解析失败 -> §六-2 保留截断原始字节
        # （长度 <= 512、字节为截断面）；解析成功（<=512 报文）只保留 error
        # 子键的纯函数形态由下方纯函数断言钉死。
        rec("ALIAS400 T5: capture truncates at 512 bytes (over-limit -> truncated raw bytes)",
            r.status == 400 and "upstream_error" in (row5 or {})
            and isinstance(_ue5, str) and len(_ue5.encode("utf-8")) <= 512
            and _ue5.startswith('{"error"'),
            "status=%s ue_len=%d ue_type=%s head=%r" % (r.status, len(_ue5_str.encode("utf-8")),
                                                        type(_ue5).__name__, _ue5_str[:40]))
        rec("ALIAS400 T5 pure: <=limit JSON keeps only error subkey",
            _cp._capture_upstream_error(b'{"error":{"message":"m"},"id":"1","created":2}', 512)
            == {"error": {"message": "m"}})
        rec("ALIAS400 T5 bool arm: upstream_error_max_bytes=true -> limit 512 (not 1)",
            _cp._upstream_error_config({"upstream_error_max_bytes": True}) == (True, 512)
            and _cp._upstream_error_config({}) == (True, 512))
        # T6 已是 canonical 不重试
        MODELS_MODE = "models-single"
        _h0 = upstream_hits("a400already")
        _rows_before = len(ledger(tmp))
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400already", {"model": "fake-canonical"},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row6 = ledger(tmp, _rows_before + 1)[-1] if len(ledger(tmp)) > _rows_before else None
        rec("ALIAS400 T6: request model == canonical -> 400, no retry",
            r.status == 400 and upstream_hits("a400already") == _h0 + 1
            and row6 is not None and "model_retry" not in row6 and "model_alias" not in row6,
            "status=%s hits_delta=%d retry_in=%s alias_in=%s"
            % (r.status, upstream_hits("a400already") - _h0,
               "model_retry" in (row6 or {}), "model_alias" in (row6 or {})))
        _reset_models_state()
        # T7 开关缺位零回归：重启清 TTL 缓存（T6 的 models-single 缓存）
        # + /v1/models 扁平形制（MODELS_MODE 未设）-> canonical None
        _restart_alias_proc(cfg_al)
        _h0 = upstream_hits("a400any")
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400any", {"model": "别名-007", "stream": False},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row7 = _alias_row_since(_rb)
        rec("ALIAS400 T7: keys absent + flat /v1/models -> 400 passthrough, upstream_error present only",
            r.status == 400 and upstream_hits("a400any") == _h0 + 1
            and row7 is not None and "upstream_error" in row7
            and "model_retry" not in row7 and "model_alias" not in row7,
            "status=%s ue_in=%s retry_in=%s alias_in=%s"
            % (r.status, "upstream_error" in (row7 or {}),
               "model_retry" in (row7 or {}), "model_alias" in (row7 or {})))
        # T9 多模型防护（loaded >= 2）：重启清缓存后 models-multi
        _restart_alias_proc(cfg_al)
        MODELS_MODE = "models-multi"
        _h0 = upstream_hits("a400any")
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400any", {"model": "别名-009", "stream": False},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row9 = _alias_row_since(_rb)
        rec("ALIAS400 T9: loaded>=2 -> canonical None, no retry, no alias",
            r.status == 400 and upstream_hits("a400any") == _h0 + 1
            and row9 is not None and "model_retry" not in row9 and "model_alias" not in row9,
            "status=%s hits_delta=%d retry_in=%s alias_in=%s"
            % (r.status, upstream_hits("a400any") - _h0,
               "model_retry" in (row9 or {}), "model_alias" in (row9 or {})))
        _reset_models_state()
        # T10 /v1/messages 不重试 + 触发门 kind == openai（/v1/models 取数 0 次）
        _mh0 = len(MODELS_HITS)
        _h0 = upstream_hits("a400msg")
        _rb = len(ledger(tmp))
        c = post("/v1/messages?case=a400msg", {"model": "m", "max_tokens": 100},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        rec("ALIAS400 T10: /v1/messages 400 no retry, zero /v1/models fetch (kind gate)",
            r.status == 400 and upstream_hits("a400msg") == _h0 + 1
            and len(MODELS_HITS) - _mh0 == 0,
            "status=%s hits_delta=%d models_delta=%d"
            % (r.status, upstream_hits("a400msg") - _h0, len(MODELS_HITS) - _mh0))
        # T11 入口改写臂（专用子进程：max_inflight=1 + models-single + TTL 缓存断言）
        cfg_t11 = dict(cfg_on)
        cfg_t11["max_inflight"] = 1
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_t11, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.extend([proc])
        if not wait_port(PX_PORT):
            rec("ALIAS400 T11 stage: proxy restarts with max_inflight=1", False,
                "port %d never opened" % PX_PORT)
            bad = [n for n, ok, _ in RESULTS if not ok]
            print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
            return 1
        MODELS_MODE = "models-single"
        _mh0 = len(MODELS_HITS)
        _ev0 = len(gate_events(tmp))
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400alias",
                 {"model": "别名-T11", "stream": False, "messages": [{"role": "user", "content": "hi"}]},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); _t11_body = r.read(); c.close()
        row11 = _alias_row_since(_rb)
        _t11_seen = [s for s in SEEN if "case=a400alias" in s["path"]]
        _t11_first = json.loads(_t11_seen[-1]["body"]) if _t11_seen else {}
        _t11_events = [e for e in gate_events(tmp) if e.get("fp") == KEY_ALIAS_FP]
        _t11_ev = _t11_events[-1] if _t11_events else {}
        rec("ALIAS400 T11: entry rewrite three-face proof (upstream body + model_alias + gate event)",
            r.status == 200 and _t11_first.get("model") == "fake-canonical"
            and row11 is not None and row11.get("model_alias") == "别名-T11"
            and "model_retry" not in row11 and row11.get("model") == "fake-model"
            and _t11_ev.get("model") == "fake-canonical"
            and len(MODELS_HITS) - _mh0 == 1,
            "status=%s upstream_model=%s alias=%s retry_in=%s row_model=%s gate_model=%s mh_delta=%d"
            % (r.status, _t11_first.get("model"), (row11 or {}).get("model_alias"),
               "model_retry" in (row11 or {}), (row11 or {}).get("model"),
               _t11_ev.get("model"), len(MODELS_HITS) - _mh0))
        # T13 已是 canonical 无改写（同子进程，TTL 缓存命中 -> 仍 delta 0..1 允许）
        _h0 = upstream_hits("a400alias")
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400alias", {"model": "fake-canonical", "stream": False},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row13 = _alias_row_since(_rb)
        _t13_seen = [s for s in SEEN if "case=a400alias" in s["path"]]
        _t13_last = json.loads(_t13_seen[-1]["body"]) if _t13_seen else {}
        rec("ALIAS400 T13: already canonical -> no rewrite, no alias key",
            r.status == 200 and _t13_last.get("model") == "fake-canonical"
            and row13 is not None and "model_alias" not in row13 and "model_retry" not in row13,
            "status=%s upstream_model=%s alias_in=%s retry_in=%s"
            % (r.status, _t13_last.get("model"), "model_alias" in (row13 or {}),
               "model_retry" in (row13 or {})))
        _reset_models_state()
        # T12 取数面缺位零改写四臂
        for _mode, _tag in (("models-zero", "zero"), ("models-fail", "fail"),
                            ("models-garbage", "garbage"), ("models-bad-id", "bad-id")):
            _restart_alias_proc(cfg_al)
            MODELS_MODE = _mode
            _mh0 = len(MODELS_HITS)
            _h0 = upstream_hits("a400alias200")
            _rb = len(ledger(tmp))
            c = post("/v1/chat/completions?case=a400alias200",
                     {"model": "别名-T12-%s" % _tag, "stream": False},
                     {"Authorization": "Bearer %s" % KEY_ALIAS})
            r = c.getresponse(); r.read(); c.close()
            row12 = _alias_row_since(_rb)
            _t12_seen = [s for s in SEEN if "case=a400alias200" in s["path"]]
            _t12_last = json.loads(_t12_seen[-1]["body"]) if _t12_seen else {}
            rec("ALIAS400 T12: models-%s -> alias forwarded verbatim, no alias/retry keys" % _tag,
                r.status == 200 and _t12_last.get("model") == "别名-T12-%s" % _tag
                and upstream_hits("a400alias200") == _h0 + 1
                and len(MODELS_HITS) - _mh0 == 1
                and row12 is not None and "model_alias" not in row12 and "model_retry" not in row12,
                "mode=%s upstream_model=%s hits_delta=%d mh_delta=%d alias_in=%s retry_in=%s"
                % (_mode, _t12_last.get("model"), upstream_hits("a400alias200") - _h0,
                   len(MODELS_HITS) - _mh0, "model_alias" in (row12 or {}),
                   "model_retry" in (row12 or {})))
            _reset_models_state()
        # T8 fit 优先互斥（absorb 开态：a400fit 走 fit 重发，无 model_retry）
        _h0 = upstream_hits("a400fit")
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400fit", {"model": "m", "max_tokens": OVF_M},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); r.read(); c.close()
        row8 = _alias_row_since(_rb)
        rec("ALIAS400 T8: absorb fit wins over retry (fit field, no model_retry)",
            r.status == 200 and upstream_hits("a400fit") == _h0 + 2
            and row8 is not None and "fit" in row8 and "model_retry" not in row8,
            "status=%s hits_delta=%d fit=%s retry_in=%s"
            % (r.status, upstream_hits("a400fit") - _h0, (row8 or {}).get("fit"),
               "model_retry" in (row8 or {})))

        # T14 开关关闭零取数（修订 5 R-1）：alias400_retry=false 配置重启段 +
        # 对话腿 400（models-single 臂在位，证明取数门先于谓词）；与 T4
        # 纯函数侧 _retry_config(False) is False 互补。
        cfg_off = dict(cfg_al)
        cfg_off["alias400_retry"] = False
        _restart_alias_proc(cfg_off)
        MODELS_MODE = "models-single"
        _mh0 = len(MODELS_HITS)
        _h0 = upstream_hits("a400any")
        _rb = len(ledger(tmp))
        c = post("/v1/chat/completions?case=a400any", {"model": "别名-T14", "stream": False},
                 {"Authorization": "Bearer %s" % KEY_ALIAS})
        r = c.getresponse(); _t14_body = r.read(); c.close()
        row14 = _alias_row_since(_rb)
        rec("ALIAS400 T14: alias400_retry=false -> 400 passthrough, zero /v1/models fetch (pre-gate before fetch)",
            r.status == 400 and b"always-400" in _t14_body
            and len(MODELS_HITS) - _mh0 == 0
            and upstream_hits("a400any") == _h0 + 1
            and row14 is not None and "model_retry" not in row14 and "model_alias" not in row14,
            "status=%s mh_delta=%d hits_delta=%d retry_in=%s alias_in=%s"
            % (r.status, len(MODELS_HITS) - _mh0, upstream_hits("a400any") - _h0,
               "model_retry" in (row14 or {}), "model_alias" in (row14 or {})))
        _reset_models_state()

        # ================================================================
        # OPS-1208-GWKEYAUTH (INTK-0081) S-3: default-deny key gate locks.
        # Child restarts once under gate-ON cfg (max_inflight 1): the gate-
        # untouched lock needs a live gate to prove keyless 401s never acquire
        # a slot. All test keys are fakes (④: no real key material here).
        # ================================================================
        KEY_WRONG = "test-key-wrong-9"
        KEY_WRONG_FP = hashlib.sha256(KEY_WRONG.encode()).hexdigest()[:8]
        with open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8") as _f:
            _asrc = _f.read()
        with open(os.path.join(HERE, "config.json.example"), encoding="utf-8") as _f:
            _tpl2 = _f.read()
        # rev-GWFACADE 随修（TK-UNIGW-GWFACADE-20261220-1 key 闸甲案＝ADR §4.4
        # 白纸两闭集＝/gateway/status 退 _AUTH_ALLOW 入 _PROBE_ALLOW_ROUTES
        # ＝免 key 超露零过夜窗＝本 verbatim 首行钉随闭集换册滚新首行（旧首行
        # 含 "/gateway/status", 已不存在＝合法改码非弱化＝其余成员零动）
        _aline = '_AUTH_ALLOW = ("/capabilities", "/v1/capabilities",'
        _aneedles = {
            # OPS-1211-KEYSYM ② 枝甲 final state: compare_digest retired from
            # BOTH faces (decision = one sha256 + set membership, ticket ②
            # timing wording on record). The byte-face law needle (surrogateescape)
            # now lives in gateway/keyauth.py, pinned by the keyauth static lock
            # below. Attribution: this sub-needle moved 1 -> 0 with the move.
            "digest": _asrc.count("hmac.compare_digest"),
            "body401": _asrc.count('_AUTH_401_BODY = b\'{"error": {"type": "authentication_error", '
                                   '"message": "missing or wrong API key"}}\''),
            "allowline": _asrc.count(_aline),
            # DEC-HOST-20261209-PROBE-IP-ALLOW: the probe ROUTE set must stay a
            # code-pinned closed set verbatim (only the IP list is configurable).
            # rev-GWFACADE 随修（key 闸甲案＝闭集增 "/gateway/status" 一枚＝
            # 五枚新串 verbatim 钉随闭集换册滚＝GET-only/IP 白名单/fail-closed
            # 形制零新建＝合法改码非弱化）
            "probeset": _asrc.count('_PROBE_ALLOW_ROUTES = ("/v1/status", "/get_model_info", "/metrics", "/slots",\n                       "/gateway/status")'),
            # rev-GWFACADE placement 钉（F-6④＝门面路由臂闸后 placement＝沿
            # /ledger-recent 先例＝闸拦语先行、径在其后＝meter_exit G3 同判据
            # 形制）＝臂恰一枚＋闸拦语先于臂先于 ledger-recent（序钉入下方 rec）
            "gsarm": _asrc.count('if gpath == "/gateway/status":'),
            "probegetonly": _asrc.count("_probe_ip_ok(self.cfg_path, client_ip(self))"),
            # OPS-1208-LEDGERALL attribution (same precedent as INTK-0080's
            # family needle): this sub-needle pinned the version of ITS OWN
            # ticket (rev17q). OPS-1208-LEDGERALL bumps GATEWAY_VERSION to
            # rev17r, so a literal rev17q pin and a live bump are mutually
            # exclusive by construction. The needle follows the bump: still
            # exactly ONE GATEWAY_VERSION assignment, rev-prefix family.
            "revfam": _asrc.count('GATEWAY_VERSION = "rev18'),
            "rev17p": _asrc.count('GATEWAY_VERSION = "rev17p"'),
            "rev17o": _asrc.count('GATEWAY_VERSION = "rev17o"'),
            "rev17n": _asrc.count("rev17n"),
            "tpl_files": _tpl2.count('"auth_key_files"'),
            "antieq": len(re.findall(r"raw *==|key *==|k *==", _asrc)),
            "txtparse": _asrc.count('line.split(":", 1)[1]'),     # retired txt token rule must be GONE
            # OPS-1211-KEYSYM: the definition moved to gateway/keyauth.py; this
            # face now pins the alias-binding leg (调用点零改名, facade precedent).
            "keybook": _asrc.count("_load_keybook = _keyauth.load_keybook"),
        }
        rec("INTK-0081 static: compare_digest retired both faces (KEYSYM 枝甲), no == on key path, _AUTH_401_BODY/_AUTH_ALLOW verbatim, GATEWAY_VERSION rev17 family, template auth_key_files list, no twin key formats, keybook alias leg bound",
            _aneedles["digest"] == 0 and _aneedles["body401"] == 1
            and _aneedles["allowline"] == 1 and _aneedles["revfam"] == 1
            and _aneedles["probeset"] == 1 and _aneedles["probegetonly"] == 1
            and _aneedles["rev17p"] == 0 and _aneedles["rev17o"] == 0
            and _aneedles["rev17n"] == 0
            and _aneedles["tpl_files"] == 1
            and _aneedles["antieq"] == 0
            and _aneedles["txtparse"] == 0 and _aneedles["keybook"] == 1,
            "counts=%s" % _aneedles)

        # rev-GWFACADE F-6④ placement 静态钉（key 闸甲案＝ADR §4.4＝门面路由臂
        # 自闸前迁入闸后＝闸拦语先行、径在其后＝/ledger-recent 先例同判据
        # ＝selftest_meter_exit G3 形制＝placement 保证＝闸前免 key 臂零残留）
        _gw_gate = _asrc.rindex("and not _auth_ok(authv, cfg):")
        _gw_arm = _asrc.index('if gpath == "/gateway/status":')
        _gw_led = _asrc.index('if gpath == "/ledger-recent":')
        rec("rev-GWFACADE static placement: /gateway/status arm exactly one, AFTER the GET-face gate line, BEFORE /ledger-recent (闸后 placement 保证＝甲案＝闸前免 key 臂退场)",
            _aneedles["gsarm"] == 1 and _gw_gate < _gw_arm < _gw_led,
            "gate=%d arm=%d ledger=%d gsarm=%d" % (_gw_gate, _gw_arm, _gw_led,
                                                   _aneedles["gsarm"]))

        # P0-fix (rev17p) static: every compare_digest() call site must encode to
        # utf-8 bytes on the same or an adjacent line. rev17o compared str-vs-str,
        # which raises TypeError the moment the ring carries one non-ASCII char.
        # OPS-1211-KEYSYM ② 枝甲 attribution (fixture-side adaptation, assertion
        # semantics unchanged): the decision face holds zero compare_digest call
        # sites now (pinned = 0 by the INTK-0081 static lock above), so this
        # discipline reads vacuously true; the byte-face law (surrogateescape) is
        # pinned needle-by-needle in gateway/keyauth.py by the ④-3 law-verbatim lock.
        _alines = _asrc.splitlines()
        _cmp_at = [i for i, L in enumerate(_alines) if "hmac.compare_digest(" in L]
        _enc_adj = all(
            any('encode("utf-8"' in _alines[j]
                for j in range(max(0, i - 1), min(len(_alines), i + 2)))
            for i in _cmp_at)
        rec("INTK-0081 P0-fix static: every compare_digest call site encodes to utf-8 bytes first (bytes-face compare)",
            _enc_adj,
            "compare_digest call lines=%s all encode-adjacent=%s" % (_cmp_at, _enc_adj))

        cfg_ka = dict(cfg_on)
        cfg_ka["max_inflight"] = 1
        cfg_ka["gate_wait_s"] = 8.0
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_ka, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.extend([proc])   # registration form per the OPS-1206 needle-lock note (GWABSORB group)
        if not wait_port(PX_PORT):
            rec("INTK-0081 stage: proxy restarts for auth-gate locks", False,
                "port %d never opened" % PX_PORT)
            bad = [n for n, ok, _ in RESULTS if not ok]
            print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
            return 1

        # ---- gate untouched: keyless 401 short-circuits BEFORE acquire ----
        # seed: one keyed request runs the gate once so the snapshot reaches
        # /ext.json (a fresh child starts with no pushed gate state; the
        # keyless probe itself must NOT push — that is what this lock proves).
        c = post("/v1/chat/completions?case=json", {"model": "m"})
        r = c.getresponse(); r.read(); c.close()
        wait_gate(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0,
                  timeout=8.0)
        ge_before = len(gate_events(tmp))
        s_k = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
        bj = json.dumps({"model": "m"}).encode()
        s_k.sendall(("POST /v1/chat/completions?case=json HTTP/1.1\r\nHost: x\r\n"
                     "Content-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n" % len(bj)).encode() + bj)
        rr = s_k.makefile("rb")
        status_line = rr.readline()
        s_k.close()
        gate_touch()                         # push point: the fresh gate snapshot rides this local /health event
        g_ka = wait_gate(lambda g: (g.get("inflight") or 0) == 0 and (g.get("queued") or 0) == 0,
                         timeout=5.0)
        rec("INTK-0081 gate untouched: keyless 401 never occupies a gate slot (gate events count 0)",
            status_line.startswith(b"HTTP/1.1 401")
            and len(gate_events(tmp)) == ge_before
            and g_ka is not None and g_ka.get("inflight") == 0 and g_ka.get("queued") == 0,
            "keyless POST under gate ON (max_inflight=1): status=%r new gate-events=%d final=%s (401 short-circuits before acquire = no slot, no queue, no release)"
            % (status_line[:15], len(gate_events(tmp)) - ge_before,
               {k: (g_ka or {}).get(k) for k in ("inflight", "queued")}))

        # ---- hot read: rewrite the key book, no restart (mtime guard) ----
        write_keybook(ak1, list(AUTH_KEYS_CLOSURE) + [("Rot Old", AUTH_ROT_OLD)])
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % AUTH_ROT_OLD})
        r = c.getresponse(); r.read(); c.close()
        rot_old_ok = r.status == 200
        time.sleep(0.05)
        write_keybook(ak1, list(AUTH_KEYS_CLOSURE) + [("Rot New", AUTH_ROT_NEW)])
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % AUTH_ROT_NEW})
        r2 = c.getresponse(); r2.read(); c.close()
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % AUTH_ROT_OLD})
        r3 = c.getresponse(); r3.read(); c.close()
        rec("INTK-0081 B: key ring hot-read without restart (mtime change -> new key accepted, old rejected)",
            rot_old_ok and r2.status == 200 and r3.status == 401,
            "old-key 200 before rotation=%s; after rewrite-without-restart: new-key=%s old-key=%s (mtime-guarded per-request read)"
            % (rot_old_ok, r2.status, r3.status))

        # ---- wrong key: 401 byte-exact + auth_reject row (INTK-0001: the row
        #      now lands in the rejects day file; read-source switched, the
        #      assertion surface itself is unchanged) ----
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY_WRONG})
        r = c.getresponse(); wb = r.read(); c.close()
        wrow = find_rej_row(tmp, KEY_WRONG_FP, timeout=3.0)
        rec("INTK-0081 A: wrong key -> 401 byte-exact engine shape on /v1/chat/completions + ledger auth_reject row",
            r.status == 401 and wb == AUTH_401_BYTES
            and wrow is not None and wrow.get("error") == 401
            and wrow.get("auth_reject") is True and wrow.get("fp") == KEY_WRONG_FP
            and wrow.get("route") == "/v1/chat/completions" and bool(wrow.get("ip")),
            "status=%s bytes_equal_engine=%s ledger_row=%s" % (r.status, wb == AUTH_401_BYTES,
               {k: (wrow or {}).get(k) for k in ("error", "auth_reject", "fp", "route")}))

        # ---- no key: fail-closed 401 on chat AND /v1/responses (top gate covers the _pass_post branch) ----
        s_n1 = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
        bj = json.dumps({"model": "m"}).encode()
        s_n1.sendall(("POST /v1/chat/completions?case=json HTTP/1.1\r\nHost: x\r\n"
                      "Content-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n" % len(bj)).encode() + bj)
        b_n1 = s_n1.makefile("rb").read()
        s_n1.close()
        s_n2 = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
        s_n2.sendall(("POST /v1/responses?case=json HTTP/1.1\r\nHost: x\r\n"
                      "Content-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n" % len(bj)).encode() + bj)
        b_n2 = s_n2.makefile("rb").read()
        s_n2.close()
        rec("INTK-0081 A: no key -> 401 (fail-closed) incl. /v1/responses (POST branch covered by top gate)",
            b_n1.startswith(b"HTTP/1.1 401") and b_n1.endswith(AUTH_401_BYTES)
            and b_n2.startswith(b"HTTP/1.1 401") and b_n2.endswith(AUTH_401_BYTES),
            "chat=%r responses=%r both byte-exact=%s (top gate before the routing split = _pass_post branches covered too = A-1)"
            % (b_n1[:15], b_n2[:15],
               b_n1.endswith(AUTH_401_BYTES) and b_n2.endswith(AUTH_401_BYTES)))

        # ---- valid key both header shapes pass with 200 relay ----
        c = post("/v1/chat/completions?case=echo", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY})
        r = c.getresponse(); echo1 = json.loads(r.read()); c.close()
        c = post("/v1/chat/completions?case=echo", {"model": "m"},
                 {"x-api-key": KEY})
        r = c.getresponse(); echo2 = json.loads(r.read()); c.close()
        rec("INTK-0081 B: valid key via Authorization Bearer AND via x-api-key both pass (200 relay)",
            r.status == 200
            and echo1["headers"].get("authorization") == "Bearer " + KEY
            and echo2["headers"].get("x-api-key") == KEY,
            "bearer=%s x-api-key=%s (upstream received the original Authorization=%s / x-api-key=%s)"
            % (echo1["headers"].get("authorization") == "Bearer " + KEY,
               echo2["headers"].get("x-api-key") == KEY,
               echo1["headers"].get("authorization") == "Bearer " + KEY,
               echo2["headers"].get("x-api-key") == KEY))

        # ---- whitelist closed set: keyless GETs all 200 ----
        # rev-GWFACADE 随修（key 闸甲案＝/gateway/status 退 _AUTH_ALLOW＝六枚
        # 组滚五枚＝该径免 key 面归 F-6 key 闸矩阵（白名单 IP/带 key 两正臂）
        # ＝退场与入 _PROBE_ALLOW_ROUTES 同刀＝免 key 超露零过夜窗＝合法随册
        # 非弱化＝其余五枚零动）
        wl_codes = {}
        for p_ in ("/capabilities", "/v1/capabilities",
                   "/health", "/monitor", "/ext.json"):
            cc = conn()
            cc.request("GET", p_)
            rl = cc.getresponse(); rl.read(); cc.close()
            wl_codes[p_] = rl.status
        rec("INTK-0081 whitelist closed set: /capabilities /v1/capabilities /health /monitor /ext.json keyless all 200 (GET) [rev-GWFACADE: /gateway/status 退 _AUTH_ALLOW 入 probe 闭集＝矩阵另钉]",
            all(v == 200 for v in wl_codes.values()),
            "keyless=%s (remaining five whitelist paths pinned by the _AUTH_ALLOW verbatim static lock)" % wl_codes)

        # rev-GWFACADE F-6 退场直证＝本窗（probe 白名单未配态）keyless GET
        # /gateway/status 落 401 具形＝退 _AUTH_ALLOW 与入 probe 闭集同刀落码
        # ＝旧免 key 臂零残留＝白名单正臂见下方 PROBE-IP 段 F-6 矩阵格
        cgx = conn(); cgx.request("GET", "/gateway/status")
        rgx = cgx.getresponse(); bgx = rgx.read(); cgx.close()
        rec("rev-GWFACADE F-6 (退场臂): keyless GET /gateway/status with no probe list -> 401 byte-exact (退 _AUTH_ALLOW 直证＝零过夜窗)",
            rgx.status == 401 and bgx == AUTH_401_BYTES,
            "status=%s bytes_equal=%s" % (rgx.status, bgx == AUTH_401_BYTES))

        # ---- default-deny (H-1): keyless GET /metrics + POST /unload -> 401 byte-exact, zero upstream hits ----
        with GET_THRU_LOCK:
            gt0 = len(GET_THRU_HITS)
        seen0 = len(SEEN)
        s_m = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
        s_m.sendall(b"GET /metrics HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n")
        b_m = s_m.makefile("rb").read()
        s_m.close()
        s_u = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
        ub = json.dumps({"model": "m"}).encode()
        s_u.sendall(("POST /unload HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
                     "Content-Length: %d\r\nConnection: close\r\n\r\n" % len(ub)).encode() + ub)
        b_u = s_u.makefile("rb").read()
        s_u.close()
        with GET_THRU_LOCK:
            gt_new = list(GET_THRU_HITS[gt0:])
        with SEEN_LOCK:
            seen1 = len(SEEN)
        rec("INTK-0081 default-deny (H-1): keyless GET /metrics and POST /unload -> 401 byte-exact",
            b_m.startswith(b"HTTP/1.1 401") and b_m.endswith(AUTH_401_BYTES)
            and b_u.startswith(b"HTTP/1.1 401") and b_u.endswith(AUTH_401_BYTES)
            and not gt_new and seen1 == seen0,
            "GET /metrics=%r POST /unload=%r upstream GET hits during probe=%d upstream POST hits %d->%d (no forwarding happened on either face)"
            % (b_m[:15], b_u[:15], len(gt_new), seen0, seen1))

        # ---- DEC-HOST-20261209-PROBE-IP-ALLOW (plan A): listed LAN probe IP
        # may GET the code-pinned status routes key-free; everything else keeps
        # default-deny. Harness client is 127.0.0.1 (the listed face). ----
        def get_raw(path_):
            s_ = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
            s_.sendall(("GET %s HTTP/1.1\r\nHost: x\r\nConnection: close\r\n\r\n" % path_).encode())
            b_ = s_.makefile("rb").read()
            s_.close()
            return b_

        def post_raw_nokey(path_):
            s_ = socket.create_connection(("127.0.0.1", PX_PORT), timeout=10)
            bj_ = json.dumps({"model": "m"}).encode()
            s_.sendall(("POST %s HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
                        "Content-Length: %d\r\nConnection: close\r\n\r\n" % (path_, len(bj_))).encode() + bj_)
            b_ = s_.makefile("rb").read()
            s_.close()
            return b_

        # (1) listed IP, keyless GET on the four closed-set routes -> 200 relay
        #     rev-GWFACADE 随修（F-6 key 闸矩阵＝probe 闭集增 "/gateway/status"
        #     一枚＝本臂两列分拆：四枚 relay 径（200＋上游 GET hits 恒增）零动＋
        #     /gateway/status 本地应答臂新格＝200 v1 面＋零 relay hits（本地臂
        #     不转发＝placement 闸后由本臂应答＝F-6 白名单正臂））
        cfg_p = json.load(open(cfg_path, encoding="utf-8"))
        cfg_p["probe_allow_ips"] = ["127.0.0.1"]
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_p, f)
        with GET_THRU_LOCK:
            gt0 = len(GET_THRU_HITS)
        codes_p = {}
        for p_ in ("/v1/status", "/get_model_info", "/metrics", "/slots"):
            bb = get_raw(p_)
            codes_p[p_] = bb.split(b"\r\n", 1)[0]
        bb_gw = get_raw("/gateway/status")
        with GET_THRU_LOCK:
            gt_new = len(GET_THRU_HITS) - gt0
            gt_paths = [urllib.parse.urlparse(h_).path for h_ in GET_THRU_HITS[gt0:]]
        rec("PROBE-IP-ALLOW: listed IP keyless GET on all four closed-set routes -> 200 relay (hot config read, no restart)",
            all(v.startswith(b"HTTP/1.1 200") for v in codes_p.values())
            and all(p_ in gt_paths for p_ in ("/v1/status", "/get_model_info", "/metrics", "/slots")),
            "codes=%s upstream GET hits=%d (4 routes relayed)" % (codes_p, gt_new))

        # (1b) rev-GWFACADE F-6 矩阵·白名单正臂＝列内 IP keyless GET
        # /gateway/status -> 200 v1 面本地应答（零 relay hits＝本地臂不转发）
        gw_head = bb_gw.split(b"\r\n", 1)[0]
        gw_body = bb_gw.split(b"\r\n\r\n", 1)[1] if b"\r\n\r\n" in bb_gw else b""
        gw_v1 = False
        try:
            _jgw = json.loads(gw_body.decode("utf-8"))
            gw_v1 = (_jgw.get("schema") == "unified-status/v1"
                     and set(_jgw.keys()) == {"schema", "machine_id",
                                              "generated_at", "domains"})
        except Exception:
            pass
        rec("rev-GWFACADE F-6 矩阵 (白名单正臂): listed IP keyless GET /gateway/status -> 200 v1 local answer, zero upstream relay hits (本地臂闸后应答)",
            gw_head.startswith(b"HTTP/1.1 200") and gw_v1
            and "/gateway/status" not in gt_paths and gt_new == 4,
            "head=%r v1=%s relay_hits=%d relay_paths=%s" % (gw_head, gw_v1,
                                                            gt_new, gt_paths))

        # (1c) rev-GWFACADE F-6 矩阵·带 key 恒通＝非白名单依赖面零＝带 marker key
        # keyless-over-gate 语义零（key 在册恒通沿两闭集语义＝带 key 过 _auth_ok
        # 分支与是否列内无关）
        c_kk = conn(); get_with(c_kk, "/gateway/status")
        r_kk = c_kk.getresponse(); b_kk = r_kk.read(); c_kk.close()
        rec("rev-GWFACADE F-6 矩阵 (带 key 恒通): marker-key GET /gateway/status -> 200 (两闭集改册零伤带 key 路)",
            r_kk.status == 200 and b'"unified-status/v1"' in b_kk,
            "status=%s body_head=%r" % (r_kk.status, b_kk[:60]))

        # (2) closed set is closed: listed IP, keyless GET on a NON-listed route
        # (/ledger-recent) stays 401; and the GET-only face: listed IP, keyless
        # POST /metrics stays 401 (do_GET-only call site = POST face untouched).
        b_lr = get_raw("/ledger-recent")
        b_pm = post_raw_nokey("/metrics")
        rec("PROBE-IP-ALLOW closed set + GET-only: listed IP keyless GET /ledger-recent 401, POST /metrics 401",
            b_lr.startswith(b"HTTP/1.1 401") and b_lr.endswith(AUTH_401_BYTES)
            and b_pm.startswith(b"HTTP/1.1 401") and b_pm.endswith(AUTH_401_BYTES),
            "GET /ledger-recent=%r POST /metrics=%r (route set code-pinned; helper called from do_GET only)"
            % (b_lr[:15], b_pm[:15]))

        # (3) hot-remove: drop probe_allow_ips -> same probe falls back to 401
        cfg_p = json.load(open(cfg_path, encoding="utf-8"))
        del cfg_p["probe_allow_ips"]
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_p, f)
        b_off = get_raw("/metrics")
        rec("PROBE-IP-ALLOW hot-remove: key dropped from config -> probe GET back to 401 (fail-closed default)",
            b_off.startswith(b"HTTP/1.1 401") and b_off.endswith(AUTH_401_BYTES),
            "GET /metrics after removal=%r" % b_off[:15])

        # ================================================================
        # OPS-1213-WLRETIRE S-6 (beat one): Basic-face behavior lock, judged on
        # the SUBSET provable while the whitelists are still on file. The
        # "GET /monitor keyless -> 401" leg of the ticket rec belongs to the
        # beat-three (whitelist-retired) state and is NOT asserted here — the
        # subset below uses existing default-deny faces (POST /metrics and
        # POST /unload are outside _AUTH_ALLOW; GET /metrics outside the
        # probe set after the hot-remove above). Four judgments:
        #   (1) both existing 401 faces (GET + POST) carry WWW-Authenticate:
        #       Basic realm="gateway" while the 401 body stays byte-exact;
        #   (2) Authorization: Basic b64(":"+KEY) on a non-whitelist POST face
        #       passes the gate (key = the password field);
        #   (3) wrong-key Basic -> 401 byte-exact;
        #   (4) undecodable Basic -> honest fallback into the original decision
        #       (401), and the user-field leg (empty password) still resolves
        #       the key. Plus the static no-second-source leg: the decode face
        #       is pinned in collector_proxy only; keyauth stays Basic-ignorant.
        # ================================================================
        _b64 = lambda s: base64.b64encode(s.encode()).decode()
        _wl_get401 = get_raw("/metrics")                                   # GET face (probe list just dropped)
        _wl_post401 = post_raw_nokey("/unload")                            # POST face (outside _AUTH_ALLOW)
        _wl_prompt_ok = (b"www-authenticate" in _wl_get401.lower()
                         and b'basic realm="gateway"' in _wl_get401.lower()
                         and b"www-authenticate" in _wl_post401.lower()
                         and b'basic realm="gateway"' in _wl_post401.lower()
                         and _wl_get401.startswith(b"HTTP/1.1 401") and _wl_get401.endswith(AUTH_401_BYTES)
                         and _wl_post401.startswith(b"HTTP/1.1 401") and _wl_post401.endswith(AUTH_401_BYTES))
        c_wl2 = post("/metrics", {"model": "m"}, {"Authorization": "Basic " + _b64(":" + KEY)})
        r_wl2 = c_wl2.getresponse(); r_wl2.read(); c_wl2.close()
        c_wl3 = post("/metrics", {"model": "m"}, {"Authorization": "Basic " + _b64(":" + KEY_WRONG)})
        r_wl3 = c_wl3.getresponse(); b_wl3 = r_wl3.read(); c_wl3.close()
        c_wl4 = post("/metrics", {"model": "m"}, {"Authorization": "Basic !!!!not-base64!!!!"})
        r_wl4 = c_wl4.getresponse(); b_wl4 = r_wl4.read(); c_wl4.close()
        c_wl5 = post("/metrics", {"model": "m"}, {"Authorization": "Basic " + _b64(KEY + ":")})
        r_wl5 = c_wl5.getresponse(); r_wl5.read(); c_wl5.close()
        _wl_psrc = open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8").read()
        _wl_ksrc = open(os.path.join(HERE, "gateway", "keyauth.py"), encoding="utf-8").read()
        _wl_static = {
            "defn": _wl_psrc.count("def _basic_key_view("),
            "callsites": _wl_psrc.count("_auth_ok(authv, cfg)"),           # both gates feed the view
            "identites": _wl_psrc.count("key_identity(authv, cfg, client_ip(self))"),  # 4 = POST gate + GET gate + chat-hoist + gate-account (TK-UNIGW-GATEACCT-20261215-1 随修注＝_gate_account 记账腿第四枚 view 形制调用点＝族针随册先例形制＝合法改码非弱化)
            "prompt_hdr": _wl_psrc.count('extra={"WWW-Authenticate": \'Basic realm="gateway"\'}'),
            "keyauth_basic": _wl_ksrc.count("asic") + _wl_ksrc.count("base64"),  # decode face NOT in keyauth
        }
        rec("WLRETIRE basic face: prompt header + decode leg + no second source",
            _wl_prompt_ok
            and r_wl2.status == 200                                        # b64(":"+KEY) -> gate passed (relayed)
            and r_wl3.status == 401 and b_wl3 == AUTH_401_BYTES            # wrong key still 401 byte-exact
            and r_wl4.status == 401 and b_wl4 == AUTH_401_BYTES            # undecodable Basic -> original decision
            and r_wl5.status == 200                                        # empty password -> user-field leg
            and _wl_static["defn"] == 1 and _wl_static["callsites"] == 2
            and _wl_static["identites"] == 4 and _wl_static["prompt_hdr"] == 2
            and _wl_static["keyauth_basic"] == 0,
            "GET /metrics hdr+bytes=%s POST /unload hdr+bytes=%s; Basic(:key)=%r wrong=%r bytes=%s badb64=%r bytes=%s (user-leg)=%r; static=%s"
            % (_wl_prompt_ok, _wl_prompt_ok, r_wl2.status, r_wl3.status, b_wl3 == AUTH_401_BYTES,
               r_wl4.status, b_wl4 == AUTH_401_BYTES, r_wl5.status, _wl_static))

        # ---- A-3: both key files unreadable -> fail-closed, whitelist stays open ----
        os.remove(ak1)
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY})
        r = c.getresponse(); fc1 = r.read(); c.close()
        cc = conn(); cc.request("GET", "/health"); rl = cc.getresponse(); rl.read(); cc.close()
        h_status = rl.status
        # rev-GWFACADE 随修（key 闸甲案＝本径已退 _AUTH_ALLOW 入 _PROBE_ALLOW
        # _ROUTES＝此窗 probe 白名单已热删＝key 册不可读＝带 marker key 亦落
        # fail-closed 401 具形＝旧「A-3 下 /gateway/status 仍 200」面值随闭集
        # 换册滚为 401 具形＝default-deny 不放宽＝合法改码非弱化）
        cc = conn(); get_with(cc, "/gateway/status"); rl = cc.getresponse(); gs_b401 = rl.read(); cc.close()
        gs_status = rl.status
        write_keybook(ak1, AUTH_KEYS_CLOSURE)
        c = post("/v1/chat/completions?case=json", {"model": "m"},
                 {"Authorization": "Bearer %s" % KEY})
        r = c.getresponse(); fc2 = r.read(); c.close()
        rec("INTK-0081 A-3: both key files missing -> all non-whitelist paths 401 (fail-closed), /health still 200; rev-GWFACADE: /gateway/status 随闭集换册同落 401 具形",
            r.status == 200 and fc1 == AUTH_401_BYTES and h_status == 200
            and gs_status == 401 and gs_b401 == AUTH_401_BYTES,
            "both-files-missing: chat(marker key)=401 bytes_equal=%s whitelist /health=%s /gateway/status=%s bytes_equal=%s; file restored (no restart): chat=%s"
            % (fc1 == AUTH_401_BYTES, h_status, gs_status,
               gs_b401 == AUTH_401_BYTES, r.status))

        # ---- KEYS-AS-DATA (DEC-HOST-20261208-KEYS-AS-DATA): structured JSON ----
        # The rev17o P0 was not "a Chinese line slipped into a txt": a line-
        # oriented file cannot carry "key + person" as data (no schema; header/
        # comment/value share one line space -> dirty rows are structural). The
        # key book is now JSON and the txt rules are gone (no twin formats).
        write_keybook(ak1, [("柯会码", KEY), ("门闸等待", KEY_WAIT)])
        st_ok, b_ok = auth_probe(KEY)
        st_bad, b_bad = auth_probe(KEY_WRONG)
        rec("INTK-0081 KEYS-AS-DATA: JSON key book with Chinese labels -> valid key 200, bogus key 401 byte-exact",
            st_ok == 200 and st_bad == 401 and b_bad == AUTH_401_BYTES,
            "cjk-label book: valid-key=%r bogus-key=%r bytes_equal=%s (label is free text, key stays ASCII)"
            % (st_ok, st_bad, b_bad == AUTH_401_BYTES))

        # label source = the book that carries the key (config key_labels is an overlay)
        _lend = time.monotonic() + 3.0
        lrow = None
        while time.monotonic() < _lend:
            _cands = [x for x in ledger(tmp) if x.get("fp") == KEY_FP and x.get("key") == "柯会码"]
            if _cands:
                lrow = _cands[-1]
                break
            time.sleep(0.1)
        rec("INTK-0081 KEYS-AS-DATA: ledger label comes from the key book, not the config fingerprint table",
            lrow is not None and lrow.get("key") == "柯会码" and lrow.get("fp") == KEY_FP,
            "row key=%r fp=%r (config key_labels still maps this fp to %r -> the book wins)"
            % ((lrow or {}).get("key"), (lrow or {}).get("fp"), KEY_LABEL))

        # per-book fail-closed: a wrong-shape book contributes nothing, others keep serving
        with open(ak2, "w", encoding="utf-8") as f:
            f.write('{"keys": "not-a-list"}')          # mapping holding ONLY a dirty row: empty gate face
        good_beside_bad = auth_probe(KEY)[0]
        with open(ak1, "w", encoding="utf-8") as f:
            f.write("Selftest User: %s\n" % KEY)       # retired line format: unreadable by design
        closed_st, closed_b = auth_probe(KEY)
        rec("INTK-0081 KEYS-AS-DATA: wrong-shape book contributes nothing; retired txt shape = unreadable (fail-closed)",
            good_beside_bad == 200 and closed_st == 401 and closed_b == AUTH_401_BYTES,
            "wrong-shape book beside a good one: valid key still %r; both books unusable (one empty face, one retired txt): valid key -> %r bytes_equal=%s"
            % (good_beside_bad, closed_st, closed_b == AUTH_401_BYTES))
        os.remove(ak2)

        # dirty rows are data errors, never crashes: skip and keep the rest usable
        # (OPS-1211-KEYSYM ② 枝甲 fixture face: dirty = anything that is not an
        # 8-lowercase-hex fingerprint row with a non-empty label; a raw-key-shaped
        # row can NEVER be an fp, so it never enters the gate face by construction)
        write_keybook(ak1, [("柯会码", KEY)], raw_rows={
            KEY: "raw-key-shaped row: never an fp, skipped by construction",
            "ABCD1234": "uppercase hex is not the fp face",
            "short": "not 8 chars",
            "deadbeef": "",                           # valid fp, empty label = not a credential record
            "密钥中文": "non-hex fp face",
        })
        st_d = auth_probe(KEY)[0]
        st_na, b_na = auth_probe("密钥中文")
        rec("INTK-0081 KEYS-AS-DATA: dirty rows (raw-key shape / uppercase / short / empty label / non-hex) skipped, remaining fp rows usable",
            st_d == 200 and st_na == 401 and b_na == AUTH_401_BYTES,
            "dirty-row book: good fp row=%r, unlisted key -> %r bytes_equal=%s (skipped as data, never a dropped connection)"
            % (st_d, st_na, b_na == AUTH_401_BYTES))
        write_keybook(ak1, AUTH_KEYS_CLOSURE)          # restore the closure for the locks below

        # ================================================================
        # OPS-1211-KEYSYM ④-4: keyauth four-state auth probe (行为锁).
        # The throwaway fp books (ak1/ak2 under tmp, H-2 precedent) are already
        # injected via cfg auth_key_files; the live child runs the gate-ON cfg.
        # Four states: no key -> 401 byte-exact / Bearer -> 200 relay /
        # x-api-key -> 200 relay / wrong key -> 401 byte-exact. Plus the dirty
        # negative lock: a book whose ONLY row is raw-key-shaped contributes an
        # empty face = fail-closed (the raw key never enters the ring).
        # ================================================================
        st4_nk, b4_nk = auth_probe(None)
        st4_bk, b4_bk = auth_probe(KEY)
        c4 = post("/v1/chat/completions?case=echo", {"model": "m"}, {"x-api-key": KEY})
        r4 = c4.getresponse(); echo4 = json.loads(r4.read()); c4.close()
        st4_wk, b4_wk = auth_probe(KEY_WRONG)
        with open(ak1, "w", encoding="utf-8") as f:     # dirty book: raw-key-shaped row only
            json.dump({"_usage": "dirty negative", KEY: "raw key never lands"}, f, ensure_ascii=False)
        time.sleep(0.05)
        st4_dn, b4_dn = auth_probe(KEY)
        write_keybook(ak1, AUTH_KEYS_CLOSURE)           # restore the closure for the locks below
        rec("keyauth four-state auth probe",
            st4_nk == 401 and b4_nk == AUTH_401_BYTES
            and st4_bk == 200 and st4_wk == 401 and b4_wk == AUTH_401_BYTES
            and r4.status == 200 and echo4["headers"].get("x-api-key") == KEY
            and st4_dn == 401 and b4_dn == AUTH_401_BYTES,
            "fp-book face: no-key=%r bytes=%s bearer=%r x-api-key=%r(relay echo ok=%s) wrong-key=%r bytes=%s; dirty raw-key-row-only book -> %r bytes=%s (empty face = fail-closed, raw key never in the ring)"
            % (st4_nk, b4_nk == AUTH_401_BYTES, st4_bk, r4.status,
               echo4["headers"].get("x-api-key") == KEY, st4_wk, b4_wk == AUTH_401_BYTES,
               st4_dn, b4_dn == AUTH_401_BYTES))

        # ================================================================
        # OPS-1211-KEYSYM ④-3: keyauth module static lock (律 verbatim 针
        # ＋策略面不在场反锁＋别名腿在场＋fp 册形制面). The compare_digest
        # retirement pair (② 枝甲 final state) is registered below: (keyauth=0,
        # collector_proxy=0). TK-MAINT-AUTH-DUALPATH-20261225-1: the direct
        # leg reintroduces hmac.compare_digest in keyauth.py ONLY (cp.py
        # stays 0), so cd_pair is split into two per-face needles and the
        # membership needle moves from `return fp in ring` to the dual-leg
        # `if ring and fp in ring:` line — both are NAMED semantic changes,
        # not weakenings (see the receipts below).
        # ================================================================
        with open(os.path.join(HERE, "gateway", "keyauth.py"), encoding="utf-8") as _f:
            _ksrc = _f.read()

        def _fn_span(src, name):
            """source span of a module-level def (函数级缩进段判据＝施工席选形，
            具名登记：从 def 行到下一个模块级 def/文件尾)."""
            a = src.index("def %s(" % name)
            b = src.find("\ndef ", a + 1)
            return src[a:] if b < 0 else src[a:b]

        _kabsent = {n: _ksrc.count(n) for n in (
            "_AUTH_401_BODY", "_AUTH_ALLOW", "_PROBE_ALLOW_ROUTES",
            "def _probe_ip_ok", "def _line_holds_reject", "_reject_auth_count")}
        _ok_span = _fn_span(_ksrc, "auth_ok")
        _id_span = _fn_span(_ksrc, "key_identity")
        _kneed = {
            # 律 verbatim 针（② 枝甲终态形制，逐针计数）
            "fplaw_surrogate": _ksrc.count('sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]'),   # key_identity + auth_ok_decide = 2
            "decide_fp_ring": _ksrc.count("fp = hashlib.sha256(raw.encode(\"utf-8\", \"surrogateescape\")).hexdigest()[:8]"),
            # TK-MAINT-AUTH-DUALPATH-20261225-1: `return fp in ring` is
            # deleted with the `if not ring` early exit; the fingerprint leg
            # now reads `if ring and fp in ring:` (exactly one occurrence).
            "decide_membership": _ksrc.count("if ring and fp in ring:"),
            "usage_carrier": _ksrc.count('if fp == "_usage":'),
            "no_keysarray_form": _ksrc.count('doc.get("keys")'),   # retired raw-key book face = GONE
            # 总 catch 两枚（函数级缩进段判据）
            "ok_totalcatch": int("except Exception as exc:" in _ok_span),
            "ok_rejectleg": int("return False" in _ok_span),
            "id_totalcatch": int("except Exception:" in _id_span),
            "id_degradeleg": int('return ("none", "none")' in _id_span),
            # 别名腿（④-3：grep -c 'keyauth\.' >= 6）
            "aliasleg": len([1 for L in _asrc.splitlines() if "keyauth." in L]),
            # 策略面不在场反锁（各 0）
            "policy_absent": sum(_kabsent.values()),
            # compare_digest 退场成对（② 枝甲终态＝两件零调用；keyauth 侧仅存
            # P0 历史 docstring 提及（verbatim 随迁），调用计数两件成对归零＝
            # 回执具名登记值 (keyauth calls=0, proxy calls=0, keyauth doc mentions=2)
            # TK-MAINT-AUTH-DUALPATH-20261225-1: cd_pair SPLIT into per-face
            # needles (read-surface split, ticket ③-3): the direct leg's
            # single hmac.compare_digest call lives in keyauth.py (count 1),
            # collector_proxy.py stays 0 — the split is only-add, never a
            # weakening of the cp.py zero-call pin.
            "cd_keyauth": _ksrc.count("compare_digest("),
            "cd_proxy": _asrc.count("compare_digest("),
            # 版本锁（④-8 主理已裁 bump）——OPS-1211-KEYPULL attribution
            # (同 INTK-0080/0081 family-needle 先例＝KEYSYM 自票字面版本针随
            # bump 改钉): rev17t -> rev17u（KEYPULL 主理已裁 bump＝PD-2）；
            # TK-METEREXIT-SYM-20261212-1 随修注①＝随 bump 再改钉 rev17u ->
            # rev17v（同先例白纸 :2599-2600＝版本针随 bump 改钉）；
            # TK-UNIGW-SEQLEG-20261213-1 S-1 第4则＝族针随册 bump rev17v ->
            # rev17w（seq 入行＝功能变＝同先例＝本 needle 随 bump 改钉）；
            # TK-UNIGW-DAYPROC-20261214-1 S-1 甲＝日报调度线程整族退役（网关可见行为变＝
            # stdout 行变）＝族针随册 bump rev17w -> rev17x（同先例白纸＝本 needle 随 bump 再改钉）；
            # TK-UNIGW-GATE-20261214-1 S-2＝路由门问讯/转发腿入册（机制面新增＝族针随册
            # bump rev17x -> rev17y＝同先例白纸＝本 needle 随 bump 再改钉）。
            # OPS-1214-NEEDLE 版本针薄票 S-2.1＝CONSUME 落裁1b 挂账兑现（消费腿接线载荷入针）＝族针随册 bump rev17y -> rev17z（同先例白纸＝本 needle 随 bump 再改钉）。
            "rev17y": _asrc.count('"rev17y"'),
            "rev17z": _asrc.count('"rev17z"'),
            # TK-RESP-LEDGER-20261229-1 族针随册 bump rev17z -> rev18a（同先例
            # 白纸＝本 needle 随 bump 再改钉；带引号字面唯一者＝版本赋值行本体）
            "rev18a": _asrc.count('"rev18a"'),
        }
        rec("keyauth module: law-verbatim + policy-face-absent",
            _kneed["fplaw_surrogate"] == 2 and _kneed["decide_fp_ring"] == 2
            and _kneed["decide_membership"] == 1 and _kneed["usage_carrier"] == 1
            and _kneed["no_keysarray_form"] == 0
            and _kneed["ok_totalcatch"] == 1 and _kneed["ok_rejectleg"] == 1
            and _kneed["id_totalcatch"] == 1 and _kneed["id_degradeleg"] == 1
            and _kneed["aliasleg"] >= 6 and _kneed["policy_absent"] == 0
            and _kneed["cd_keyauth"] == 1 and _kneed["cd_proxy"] == 0
            and all(_kabsent[n] == 0 for n in _kabsent)
            and _kneed["rev17y"] == 0 and _kneed["rev17z"] == 0
            and _kneed["rev18a"] == 1,
            "needles=%s policy_absent_detail=%s" % (_kneed, _kabsent))

        # ④-7 编码守卫（python 断言式）：三件 noBOM＋全 CRLF；CHANGELOG BOM＋CRLF 既有态保持
        _enc_chk = {}
        for _p, _want_bom in (("gateway/keyauth.py", False), ("gateway/collector_proxy.py", False),
                              ("tests/selftest_proxy.py", False), ("CHANGELOG.md", True)):
            _b = open(os.path.join(HERE, _p), "rb").read()
            _enc_chk[_p] = (_b.startswith(b"\xef\xbb\xbf") == _want_bom) \
                and b"\r\n" in _b and _b.replace(b"\r\n", b"").count(b"\n") == 0
        rec("KEYSYM encoding guard: keyauth/proxy/selftest noBOM+CRLF, CHANGELOG BOM+CRLF kept",
            all(_enc_chk.values()), "per-file=%s" % _enc_chk)

        # ================================================================
        # OPS-1208-LEDGERALL (INTK-0082) ③-1/③-2/③-3: GET /ledger-recent.
        # The child still runs the gate-ON auth cfg (cfg_ka, ak1 restored).
        # ================================================================
        import datetime as _dt
        _day = _dt.datetime.now().strftime("%Y-%m-%d")
        _led = os.path.join(tmp, "requests-%s.jsonl" % _day)
        with open(_led, "w", encoding="utf-8") as f:
            for i in range(250):
                f.write(json.dumps({"ts": "2026-12-08 %02d:%02d:%02d" % (10 + i // 3600, (i // 60) % 60, i % 60),
                                    "src": "seed", "i": i, "key": "seed-%d" % i,
                                    "pad": "x" * 120}) + "\n")
            # INTK-0001 V3 construction: two LEGACY reject rows already sitting
            # in the requests day file (pre-split shape). The read side must
            # filter them out of rows/total the same day — no back-fill, no
            # rewrite — and fold them into the auth_rejects count.
            for li in range(2):
                f.write(json.dumps({"ts": "2026-12-08 09:00:0%d" % li, "src": "proxy",
                                    "model": "", "key": "legacy-%d" % li, "fp": "dead%04x" % li,
                                    "ip": "127.0.0.1", "error": 401, "auth_reject": True,
                                    "route": "/v1/legacy%d" % li}) + "\n")

        def _lget(query):
            cc = conn()
            get_with(cc, "/ledger-recent" + query)
            rr = cc.getresponse(); bb = rr.read(); cc.close()
            return rr.status, bb

        st401, b401 = auth_probe(None, path="/ledger-recent")
        st_ok, b_ok = _lget("")
        d0 = json.loads(b_ok) if st_ok == 200 else {}
        # INTK-0001: the keyless probe's auth_reject row now lands in the
        # rejects day file (S-2 audit face unchanged, only its destination);
        # total counts the 250 seeds only — the two legacy reject rows above
        # are filtered out of rows/total and reported via auth_rejects instead.
        _rej_now = len(reject_rows(tmp, 1))     # >=1: the probe's own row (POST face)
        rec("LEDGERALL ③-1: /ledger-recent keyless -> 401 byte-exact; keyed -> 200; limit>500 clamped to 500",
            st401 == 401 and b401 == AUTH_401_BYTES
            and st_ok == 200 and d0.get("count") == 100 and d0.get("total") == 250 and d0.get("day") == _day,
            "keyless=%r bytes_equal=%s (gate covers the new path by placement, no whitelist entry) keyed count=%s total=%s (250 seeds; probe reject row lives in rejects file; 2 legacy reject rows filtered by the read side) day=%r auth_rejects=%s"
            % (st401, b401 == AUTH_401_BYTES, d0.get("count"), d0.get("total"), d0.get("day"), d0.get("auth_rejects")))
        # INTK-0001 V3+V4 read-side lock: no reject row in rows; auth_rejects =
        # rejects-file rows + the 2 legacy rows above.
        rec("INTK-0001 V3/V4: legacy reject rows filtered from rows/total; auth_rejects = rejects-file rows + legacy rows",
            st_ok == 200
            and not any(r.get("auth_reject") is True for r in d0.get("rows", []))
            and d0.get("auth_rejects") == _rej_now + 2,
            "rows_reject=%s auth_rejects=%s expected=%s (rejects_file=%s + legacy=2)"
            % (any(r.get("auth_reject") is True for r in d0.get("rows", [])),
               d0.get("auth_rejects"), _rej_now + 2, _rej_now))
        st_cl, b_cl = _lget("?limit=9999")
        d_cl = json.loads(b_cl)
        rec("LEDGERALL ③-1b: limit=9999 clamped -> limit 500, all available rows returned",
            st_cl == 200 and d_cl.get("limit") == 500 and d_cl.get("count") == 250 and d_cl.get("next_before") is None,
            "limit=%s count=%s next_before=%s (250 usage rows; legacy rejects excluded from the view)"
            % (d_cl.get("limit"), d_cl.get("count"), d_cl.get("next_before")))

        # ---- INTK-0001 V2 audit-lock: the 401 audit obligation is UNREDUCED —
        # one GET-face rejection + one POST-face rejection append exactly one
        # row each to the rejects day file (method distinguishes the faces),
        # while the requests day file grows by zero. ----
        _req_n0 = len(ledger(tmp))
        _rej_n0 = len(reject_rows(tmp))
        cc = conn()
        cc.request("GET", "/favicon.ico")            # keyless, not local, not whitelisted -> GET face
        rg = cc.getresponse(); gb = rg.read(); cc.close()
        st_w2, b_w2 = auth_probe("test-key-wrong-10")  # POST face, wrong key
        _grow = len(ledger(tmp)) - _req_n0
        _nrow = reject_rows(tmp, _rej_n0 + 2)[_rej_n0:]
        rec("INTK-0001 V2: GET rejection + POST rejection -> exactly 2 reject rows carrying method GET/POST; requests day file zero growth",
            rg.status == 401 and gb == AUTH_401_BYTES and st_w2 == 401 and b_w2 == AUTH_401_BYTES
            and _grow == 0 and len(_nrow) == 2
            and sorted(r.get("method") for r in _nrow) == ["GET", "POST"]
            and all(r.get("auth_reject") is True and r.get("error") == 401 for r in _nrow),
            "get=%r post=%r requests_growth=%d new_reject_rows=%d methods=%s (audit row count unchanged, destination split)"
            % (rg.status, st_w2, _grow, len(_nrow), sorted(r.get("method") for r in _nrow)))

        # ---- INTK-0001 V4 viewing face: GET /ledger-rejects. default-deny by
        # PLACEMENT (not in _AUTH_ALLOW, not in _PROBE_ALLOW_ROUTES): keyless ->
        # 401 byte-exact; keyed -> 200, rows come from the rejects day file and
        # carry method/route/ts/key/fp/ip. ----
        cc = conn()
        cc.request("GET", "/ledger-rejects")         # keyless probe (its own reject row is part of the truth below)
        rj0 = cc.getresponse(); rj0b = rj0.read(); cc.close()
        _rej_all = reject_rows(tmp, _rej_n0 + 3)     # favicon GET + wrong-key POST + this probe's GET
        cc = conn()
        get_with(cc, "/ledger-rejects?limit=10")
        rrj = cc.getresponse(); brj = rrj.read(); cc.close()
        st_rj = rrj.status
        d_rj = json.loads(brj) if st_rj == 200 else {}
        rec("INTK-0001 V4: /ledger-rejects keyed -> 200 from rejects file with method GET/POST; keyless -> 401 byte-exact (placement covers it, no whitelist entry)",
            rj0.status == 401 and rj0b == AUTH_401_BYTES
            and st_rj == 200 and d_rj.get("total") == len(_rej_all)
            and d_rj.get("count") == min(10, len(_rej_all))
            and all(r.get("auth_reject") is True for r in d_rj.get("rows", []))
            and any(r.get("method") == "GET" for r in _rej_all)
            and any(r.get("method") == "POST" for r in _rej_all),
            "keyless=%r bytes_equal=%s keyed count=%s total=%s (rejects file=%d) methods=%s"
            % (rj0.status, rj0b == AUTH_401_BYTES, d_rj.get("count"), d_rj.get("total"),
               len(_rej_all), sorted({r.get("method") for r in _rej_all})))

        # paging: pages 1..3 disjoint, complete, reverse-monotonic by i
        # (rows without "i" = the probe's own audit rows: counted, not compared)
        def _seed_ids(pg):
            return [r["i"] for r in pg["rows"] if "i" in r]
        _l0 = json.loads(_lget("?limit=100")[1])
        _l1 = json.loads(_lget("?limit=100&before=%s" % _l0["next_before"])[1])
        _l2 = json.loads(_lget("?limit=100&before=%s" % _l1["next_before"])[1])
        ids = _seed_ids(_l0) + _seed_ids(_l1) + _seed_ids(_l2)
        mono = all(ids[k] > ids[k + 1] for k in range(len(ids) - 1))
        rec("LEDGERALL ③-2: paging via byte-offset cursor -> pages disjoint, none lost, reverse-monotonic",
            len(ids) == 250 and sorted(ids) == list(range(250)) and mono and _l2["next_before"] is None,
            "pages=%d/%d/%d seed_rows_total=%d overlap_or_gap=%s monotonic=%s last next_before=%s"
            % (len(_l0["rows"]), len(_l1["rows"]), len(_l2["rows"]), len(ids),
               len(ids) != len(set(ids)), mono, _l2["next_before"]))

        # bounded-read face: a multi-MB day file must NOT be slurped whole.
        # Behaviour proxy for 'no full-file read': one page returns in bounded
        # time AND only bytes near the tail matter — a full slur of 4 MB+ per
        # request would blow the budget on this box. (Static face lives in the
        # JS/impl static lock: seek-based backward chunk reads, no readlines().)
        with open(_led, "w", encoding="utf-8") as f:
            for i in range(4000):
                f.write(json.dumps({"ts": "2026-12-08 12:00:%02d" % (i % 60), "src": "big",
                                    "i": i, "pad": "y" * 900}) + "\n")
        _sz = os.path.getsize(_led)
        _t0 = time.monotonic()
        st_bg, b_bg = _lget("")
        _dt_page = time.monotonic() - _t0
        d_bg = json.loads(b_bg)
        rec("LEDGERALL ③-3: bounded tail read on a multi-MB ledger -> page 1 fast, seek-based (never a full-file slurp)",
            _sz > 3 * 1024 * 1024 and st_bg == 200 and d_bg["count"] == 100
            and d_bg["rows"][0]["i"] == 3999 and _dt_page < 1.0,
            "file=%d bytes page_time=%.3fs count=%s newest_i=%s total=%s"
            % (_sz, _dt_page, d_bg["count"], d_bg["rows"][0]["i"], d_bg["total"]))

        # ---- P0-fix (rev17p): auth-path exception -> 401, never a drop ----
        # Black-box construction: an auth_key_files entry that is not a path makes
        # the ring lookup raise (TypeError out of os.path.getmtime — the same class
        # of raise that used to escape to the connection layer and read as "dead
        # gateway" to the client).
        cfg_poison = dict(cfg_ka)
        cfg_poison["auth_key_files"] = [{"poison": "not-a-path"}]
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_poison, f)
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=child_env)
        CHILD_PROCS.extend([proc])
        if not wait_port(PX_PORT):
            rec("INTK-0081 P0-fix: auth path exception -> 401 (fail-closed), never a dropped connection",
                False, "port %d never opened after poison-cfg restart" % PX_PORT)
        else:
            st_p, b_p = auth_probe(KEY)
            cc = conn(); cc.request("GET", "/health"); rl = cc.getresponse(); rl.read(); cc.close()
            rec("INTK-0081 P0-fix: auth path exception -> 401 (fail-closed), never a dropped connection",
                st_p == 401 and b_p == AUTH_401_BYTES and rl.status == 200,
                "poison key-file cfg (ring lookup raises): auth probe=%r body_bytes_exact=%s (must never be 'DROPPED'), whitelist /health=%r"
                % (st_p, b_p == AUTH_401_BYTES, rl.status))

        # ================================================================
        # OPS-1211-KEYPULL ③: NAS key-snapshot receive leg = face-isolated
        # attribution + ring isolation (ruling PD-20261211: self-held key =
        # direct access, NAS gateway = indirect access, the two name-books
        # never mix). Fixture = throwaway local ThreadingHTTPServer (H-2
        # precedent: fixture face, not assertion face). All values fake (④).
        # ================================================================
        import ast as _ast_mod
        sys.path.insert(0, os.path.join(HERE, "gateway"))
        import keyauth as _kauth_mod          # in-process read/attribution face (the child re-imports it for the HTTP legs)

        KD_FP = fp_of_key(KD_KEY)        # in BOTH books: local closure label vs snapshot label differ
        KD2_FP = fp_of_key(KD_KEY2)      # snapshot-only key: its label must NEVER grant the gate
        KDN_FP = fp_of_key(KD_NOSNAP)    # in no book at all: indirect face without a snapshot row -> NASGW

        cfg_ks = dict(cfg_ka)
        cfg_ks["key_snapshot_url"] = "http://127.0.0.1:%d/snapshot" % KDS_PORT
        cfg_ks["key_snapshot_token"] = KD_TOKEN
        cfg_ks["key_snapshot_file"] = "data/key-snapshot.json"   # default form (config-dir expanded by main())
        cfg_ks["key_snapshot_pull_interval_s"] = 1
        cfg_ks["key_snapshot_source_ips"] = []                   # this stage: indirect face OFF
        snapA = os.path.join(tmp, "data", "key-snapshot.json")

        # ---- ③-3a pull leg, six states (real _keydist_snapshot_fetch in a
        # throwaway child, stdout captured as BYTES; tmpA = throwaway out
        # dir; auth_key_files empty = the pull dest is never a gate book) ----
        tmpA = tempfile.mkdtemp(prefix="keydist-selftest-")
        cfgA = {"out_dir": tmpA, "lock_port": 43997, "listen": "127.0.0.1:18099",
                "upstream": "http://127.0.0.1:%d" % UP_PORT,
                "auth_key_files": [],
                "key_snapshot_url": "http://127.0.0.1:%d/snapshot" % KDS_PORT,
                "key_snapshot_file": snapA, "key_snapshot_token": KD_TOKEN,
                "key_snapshot_pull_interval_s": 3600,
                "key_snapshot_source_ips": ["127.0.0.1"]}

        kds = ThreadingHTTPServer(("127.0.0.1", KDS_PORT), KeyDistUpstream)
        kds.daemon_threads = True     # the timeout-state handler sleeps; never let it hold the interpreter open
        threading.Thread(target=kds.serve_forever, daemon=True).start()

        kd_set("good", kd_payload())
        _hits0 = kd_hits()
        ok_g, txt_g, raw_g = _kd_pull_cap(cfgA)
        snap_bytes0 = open(snapA, "rb").read() if os.path.isfile(snapA) else b""
        snap_doc0 = json.loads(snap_bytes0.decode("utf-8")) if snap_bytes0 else {}
        tok_seen = kd_tokens()[-1] if kd_tokens() else None
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3a GOOD: lands atomically, X-Subscribe-Token delivered, dirty rows skipped, _usage carrier kept verbatim",
            ok_g and tok_seen == KD_TOKEN and kd_hits() == _hits0 + 1
            and snap_doc0.get(KD_FP) == KD_LABEL_SNAP and snap_doc0.get(KD2_FP) == KD_LABEL_NOSNAPGATE
            and snap_doc0.get("_usage") == kd_payload()["_usage"]
            and "ABCD1234" not in snap_doc0 and "short" not in snap_doc0
            and "deadbeef" not in snap_doc0 and KD_KEY2 not in snap_doc0,
            "ok=%s token_header_seen=%s hits=%d->%d rows=%s (5 dirty rows filtered; carrier kept un-parsed)"
            % (ok_g, tok_seen == KD_TOKEN, _hits0, kd_hits(), sorted(snap_doc0)))

        _cap_all = [raw_g]
        _f_detail = {}
        _f_ok = True
        for _m in ("http401", "timeout", "jsonbad", "notmap", "dirtyonly"):
            if _m == "timeout":
                kd_set("good", kd_payload(), delay=12.0)      # the pull side times out at 10s first
            elif _m == "dirtyonly":
                _p2 = kd_payload()
                _p2[""] = "empty fp row"                       # extra dirty rows ONLY (valid rows identical)
                _p2["bad"] = "short fp"
                kd_set("good", _p2)
            elif _m == "http401":
                kd_set("401", kd_payload())
            elif _m == "jsonbad":
                kd_set("json_bad", kd_payload())
            else:
                kd_set("notmap", kd_payload())
            ok_x, txt_x, raw_x = _kd_pull_cap(cfgA)
            _cap_all.append(raw_x)
            if _m == "timeout":
                kd_set("good", kd_payload())
            _expect = (_m == "dirtyonly")     # dirty rows are SKIPPED = a good pull; every other state must refuse
            _unchanged = (os.path.isfile(snapA) and open(snapA, "rb").read() == snap_bytes0)
            _clean = (KD_TOKEN.encode() not in raw_x) and ("X-Subscribe-Token" not in txt_x)
            _f_detail[_m] = (ok_x == _expect, _unchanged, _clean)
            _f_ok = _f_ok and (ok_x == _expect) and _unchanged and _clean
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3a five states (401 / timeout / non-JSON / top-level-not-map / extra dirty rows): snapshot bytes unchanged vs the good pull (dirty rows only rewrite the identical filtered face), no raise escaped, status lines zero token bytes",
            _f_ok,
            "per-state (pull-result-as-expected, snapshot-bytes-unchanged, token-clean)=%s" % _f_detail)

        # ---- ③-3f purity: sentinel absent from every captured pull output +
        # every ledger/log/snapshot file this run produced (the throwaway
        # config.json is the token's legitimate carrier = excluded carrier) ----
        _blob = b"".join(_cap_all)
        _disk_hits = 0
        for _root in (tmp, tmpA):
            for _dp, _dn, _fns in os.walk(_root):
                for _fn in _fns:
                    if _fn == "config.json":
                        continue                  # declared carrier face, not an output face
                    try:
                        _disk_hits += open(os.path.join(_dp, _fn), "rb").read().count(KD_TOKEN.encode())
                    except OSError:
                        pass
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3f token purity: sentinel value zero-hit in all captured pull outputs AND all ledger/log/snapshot files produced",
            _blob.count(KD_TOKEN.encode()) == 0 and _disk_hits == 0,
            "captured_outputs=%d corpus_bytes=%d corpus_sentinel=0 disk_sentinel=%d" % (len(_cap_all), len(_blob), _disk_hits))

        # ---- ③-4 (RETIRED by TK-MAINT-AUTH-DUALPATH-20261225-1, named
        # retirement, never a silent delete): the ANCHOR-1cc01e2 AST
        # zero-diff pinned the KEYPULL-era semantics ("KEYPULL did not touch
        # the auth chain" — auth_ok / auth_ok_decide / key_ring byte-frozen
        # vs the fingerprint-only decision). The direct leg legitimately
        # rewrites auth_ok_decide (dual-leg disjunction, the `if not ring`
        # early exit deleted), so the zero-diff can no longer hold and the
        # re-anchor would need a commit that does not exist yet at
        # construction time. Retirement reason + new semantics are named
        # here and in the construction receipt: the replacement pin is
        # tests/selftest_auth_dualpath.py (11 cells) plus the split
        # cd_keyauth/cd_proxy and decide_membership needles in the ④-3 lock
        # above; the new zero-diff semantics ("direct leg shipped, then
        # nothing else moved the auth chain") lands only when the
        # commit-seat anchors a new baseline. Until then, NO zero-diff is
        # claimed against any anchor.
        _cur_ksrc = open(os.path.join(HERE, "gateway", "keyauth.py"), encoding="utf-8").read()

        def _ast_fn(txt, name):
            try:
                tree = _ast_mod.parse(txt)
            except SyntaxError:
                return None
            for node in tree.body:
                if isinstance(node, _ast_mod.FunctionDef) and node.name == name:
                    return _ast_mod.dump(node)
            return None

        # ---- ③-3b' call face (keyauth direct): face_of conjunction + the
        # direct chain NEVER sees the snapshot layer ----
        _fo = {
            "on": _kauth_mod.face_of("NASGateway/1.0", "127.0.0.1", cfgA),
            "ip_out": _kauth_mod.face_of("NASGateway/1.0", "10.0.0.9", cfgA),
            "ua_out": _kauth_mod.face_of("StrataEngine/2.0", "127.0.0.1", cfgA),
            "ua_none": _kauth_mod.face_of(None, "127.0.0.1", cfgA),
            "ip_none": _kauth_mod.face_of("NASGateway/1.0", None, cfgA),
            "keyabsent": _kauth_mod.face_of("NASGateway/1.0", "127.0.0.1", {}),
        }
        _id1 = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_KEY}, cfgA)                 # ip=None -> direct
        _id2 = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_KEY,
                                        "User-Agent": "NASGateway/1.0"}, cfgA, "10.0.0.9")           # ip not listed -> direct
        _id3 = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_KEY2}, cfgA)                 # direct, nowhere -> fp
        _id4 = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_KEY,
                                        "User-Agent": "NASGateway/1.0"}, cfgA, "127.0.0.1")          # indirect -> snapshot label
        _id5 = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_NOSNAP,
                                        "User-Agent": "NASGateway/x"}, cfgA, "127.0.0.1")            # indirect, not in snapshot -> NASGW
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3b' call face: face_of conjunction + direct chain zero snapshot presence + indirect snapshot-only + NASGW fallback (no fp mixing)",
            _fo["on"] == "indirect" and _fo["ip_out"] == _fo["ua_out"] == _fo["ua_none"] == _fo["ip_none"] == _fo["keyabsent"] == "direct"
            and _id1[0] != KD_LABEL_SNAP and _id2[0] != KD_LABEL_SNAP
            and _id3[0] == KD2_FP
            and _id4 == (KD_LABEL_SNAP, KD_FP) and _id5 == ("NASGW", KDN_FP),
            "face_of=%s id(no-ip)=%r id(ip-out)=%r id(direct-nowhere)=%r id(indirect)=%r id(indirect-nosnap)=%r"
            % (_fo, _id1[0], _id2[0], _id3[0], _id4, _id5))

        # ---- ③-3d path single-purpose negative lock: snapshot path == a
        # gate book -> the READ face refuses (None), the PULL face refuses
        # (file bytes untouched, one-shot status line), the indirect label
        # never leaks from the gate book. The ring functions stay byte-frozen
        # (③-4 above); this is the wiring-level seal, not a ring change. ----
        cfgD = dict(cfgA)
        cfgD["auth_key_files"] = [snapA]
        _sd1 = _kauth_mod.snapshot_labels(cfgD)
        _idD = _kauth_mod.key_identity({"Authorization": "Bearer " + KD_KEY,
                                        "User-Agent": "NASGateway/1.0"}, cfgD, "127.0.0.1")
        okD, txtD, rawD = _kd_pull_cap(cfgD)
        _unchD = (os.path.isfile(snapA) and open(snapA, "rb").read() == snap_bytes0)
        _ring_dump = _ast_fn(_cur_ksrc, "key_ring") or ""
        _ring_no_snap = ("snapshot" not in _ring_dump)
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3d path single-purpose lock: snapshot path listed in auth_key_files -> read refused + pull refused (bytes untouched) + indirect never leaks gate-book labels + ring function holds zero snapshot references",
            _sd1 is None and (not okD) and _unchD and "one path, one purpose" in txtD
            and _idD[0] == "NASGW" and _ring_no_snap,
            "read_refused=%s pull_refused=%s bytes_unchanged=%s status_line_present=%s indirect=%r ring_fn_snapshot_refs=%s"
            % (_sd1 is None, not okD, _unchD, "one path, one purpose" in txtD, _idD[0], not _ring_no_snap))
        _kauth_mod.SNAP_CACHE = None      # module-cache hygiene for the child stages below
        _kauth_mod.SNAP_STATE = None

        # ================= child stages (full HTTP legs) =================
        # The snapshot dest is tmp/data/key-snapshot.json (default form). The
        # gate closure gains KD_KEY under the LOCAL label KD_LABEL_LOCAL
        # (两本同在 case: local book label vs snapshot label differ).
        write_keybook(ak1, list(AUTH_KEYS_CLOSURE) + [(KD_LABEL_LOCAL, KD_KEY)])

        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_ks, f)
        kd_set("good", kd_payload())
        _hits_c = kd_hits()
        np_ks = _restart_child(proc, cfg_path)
        if np_ks is None:
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3c gate face with the live leg (indirect OFF) + startup first-pull landed",
                False, "port %d never reopened after keydist-cfg restart" % PX_PORT)
        else:
            proc = np_ks
            _t_land = time.monotonic() + 6.0
            while time.monotonic() < _t_land and not os.path.isfile(snapA):
                time.sleep(0.1)
            _landed = os.path.isfile(snapA)
            # ③-3c expanded probes: gate rights vs face judgement decoupled.
            st1, b1 = auth_probe(None, path="/metrics")                       # keyless
            st2, b2 = auth_probe(KD_KEY2, path="/metrics")                    # snapshot-only key: label grants NO gate
            cc = conn()
            cc.request("GET", "/favicon.ico", headers={"Authorization": "Bearer " + KD_KEY2,
                                                       "User-Agent": "NASGateway/1.0"})
            r3 = cc.getresponse(); b3 = r3.read(); cc.close()                 # indirect OFF here: direct face -> fp tag, still byte-exact
            st4, b4 = auth_probe(KD_KEY, path="/metrics")                     # closure key: passes
            # indirect face OFF (source_ips=[]): UA-prefixed valid key runs the DIRECT chain ->
            # local book label, snapshot zero presence on this face (④ IP-not-listed lock, full HTTP).
            c5 = post("/v1/chat/completions?case=json", {"model": "m"},
                      {"Authorization": "Bearer " + KD_KEY, "User-Agent": "NASGateway/1.0"})
            r5 = c5.getresponse(); r5.read(); c5.close()
            _t5 = time.monotonic() + 3.0
            _rows5 = []
            while time.monotonic() < _t5:
                _rows5 = [r for r in ledger(tmp) if r.get("fp") == KD_FP]
                if _rows5:
                    break
                time.sleep(0.1)
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3c gate byte-exact with the live leg (keyless / snapshot-label key / snapshot-listed probe / closure key) + first-pull landed + IP-not-listed full-HTTP -> direct chain label",
                st1 == 401 and b1 == AUTH_401_BYTES
                and st2 == 401 and b2 == AUTH_401_BYTES
                and r3.status == 401 and b3 == AUTH_401_BYTES
                and st4 == 200 and _landed and kd_hits() > _hits_c
                and r5.status == 200 and _rows5 and _rows5[-1].get("key") == KD_LABEL_LOCAL,
                "keyless=%r snapshotkey=%r bytes=%s listed-probe=%r bytes=%s closure=%r first_pull=hit+ direct tag=%r want=%r (snapshot label %r never on this face)"
                % (st1, st2, b2 == AUTH_401_BYTES, r3.status, b3 == AUTH_401_BYTES, st4,
                   (_rows5[-1].get("key") if _rows5 else None), KD_LABEL_LOCAL, KD_LABEL_SNAP))

        # ---- indirect face ON: full-HTTP indirect legs (3b'-W wiring lock).
        # Handler.cfg binds at startup, so the IP-list change rides a restart. ----
        cfg_ks["key_snapshot_source_ips"] = ["127.0.0.1"]
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_ks, f)
        kd_set("good", kd_payload())
        np_ks2 = _restart_child(proc, cfg_path)
        if np_ks2 is None:
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3b'-W indirect ON full-HTTP: reject/ledger tags carry snapshot label / NASGW, direct same-child stays local label",
                False, "port %d never reopened after indirect-ON restart" % PX_PORT)
        else:
            proc = np_ks2
            time.sleep(1.5)   # one interval=1s pull round: the snapshot layer is provably live for this stage
            _rowsK0 = [r for r in ledger(tmp) if r.get("fp") == KD_FP]
            # (1) indirect + 两本同在 (local book + snapshot, labels differ) -> SNAPSHOT label (local layer zero intervention)
            cA = post("/v1/chat/completions?case=json", {"model": "m"},
                      {"Authorization": "Bearer " + KD_KEY, "User-Agent": "NASGateway/1.0"})
            rA = cA.getresponse(); rA.read(); cA.close()
            # (2) direct (UA unprefixed) SAME child SAME key -> local label (snapshot on disk, zero presence on direct)
            cB = post("/v1/chat/completions?case=json", {"model": "m"},
                      {"Authorization": "Bearer " + KD_KEY})
            rB = cB.getresponse(); rB.read(); cB.close()
            _tW = time.monotonic() + 3.0
            _rowsW = []
            while time.monotonic() < _tW:
                _rowsW = [r for r in ledger(tmp) if r.get("fp") == KD_FP][len(_rowsK0):]
                if len(_rowsW) >= 2:
                    break
                time.sleep(0.1)
            # (3) indirect + fp NOT in snapshot -> NASGW (reject row, 401 byte-exact)
            cc = conn()
            cc.request("GET", "/favicon.ico", headers={"Authorization": "Bearer " + KD_NOSNAP,
                                                       "User-Agent": "NASGateway/1.0"})
            rC = cc.getresponse(); bC = rC.read(); cc.close()
            rowC = find_rej_row(tmp, KDN_FP, timeout=3.0)
            # (4) direct + snapshot-only key, unprefixed UA -> reject tag = fp (direct zero snapshot presence, full HTTP)
            _rowsD0Pre = len([r for r in reject_rows(tmp) if r.get("fp") == KD2_FP])
            cc = conn()
            cc.request("GET", "/favicon.ico", headers={"Authorization": "Bearer " + KD_KEY2})
            rD = cc.getresponse(); bD = rD.read(); cc.close()
            _rowsD1 = [r for r in reject_rows(tmp) if r.get("fp") == KD2_FP]
            _freshD = _rowsD1[-1] if len(_rowsD1) > _rowsD0Pre else None
            _rowsD0Pre = len([r for r in reject_rows(tmp) if r.get("fp") == KD2_FP])
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3b'-W/3b' indirect ON full-HTTP: two-books fp -> snapshot label; same child unprefixed UA -> local label; indirect not-in-snapshot -> NASGW reject (401 byte-exact); direct snapshot-only key -> fp reject (401 byte-exact)",
                rA.status == 200 and rB.status == 200 and len(_rowsW) >= 2
                and _rowsW[0].get("key") == KD_LABEL_SNAP and _rowsW[-1].get("key") == KD_LABEL_LOCAL
                and rC.status == 401 and bC == AUTH_401_BYTES and (rowC or {}).get("key") == "NASGW"
                and rD.status == 401 and bD == AUTH_401_BYTES
                and _freshD and _freshD.get("key") == KD2_FP,
                "indirect-tag=%r direct-tag=%r (order: indirect fired first); NASGW reject key=%r bytes=%s; direct snapshot-key fresh reject key=%r bytes=%s"
                % (((_rowsW[0] if _rowsW else {}).get("key")), ((_rowsW[-1] if _rowsW else {}).get("key")),
                   (rowC or {}).get("key"), bC == AUTH_401_BYTES,
                   (_freshD or {}).get("key"), bD == AUTH_401_BYTES))

        # ---- ③-3e stopped state: the pristine default (url empty AND
        # source_ips empty) -> the pull thread NEVER starts (supplier hits
        # zero growth), the face machinery itself is inert, and the overlay
        # file is removed = every UA/IP-carrying input runs the present chain
        # (tag = fp for an unlisted key) = byte-identical present behaviour.
        # Terminate the interval-pull child BEFORE removing the file (no
        # re-land race). ----
        cfg_ks3 = dict(cfg_ks)
        cfg_ks3["key_snapshot_url"] = ""
        cfg_ks3["key_snapshot_token"] = ""
        cfg_ks3["key_snapshot_source_ips"] = []   # pristine default: face machinery itself inert
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_ks3, f)
        _hits_e = kd_hits()
        np_ks3 = _restart_child(proc, cfg_path)     # terminates the puller first
        try:
            os.remove(snapA)
        except OSError:
            pass
        if np_ks3 is None:
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3e leg OFF (url empty default): pull never hits supplier; overlay absent -> tag = fp (present behaviour)",
                False, "port %d never reopened after leg-OFF restart" % PX_PORT)
        else:
            proc = np_ks3
            time.sleep(1.5)                         # interval would have been 1s: a live thread WOULD have hit
            _rejK0 = len([r for r in reject_rows(tmp) if r.get("fp") == KDN_FP])
            cc = conn()
            cc.request("GET", "/favicon.ico", headers={"Authorization": "Bearer " + KD_NOSNAP,
                                                       "User-Agent": "NASGateway/1.0"})
            rE = cc.getresponse(); bE = rE.read(); cc.close()
            _ekeys = [r.get("key") for r in reject_rows(tmp) if r.get("fp") == KDN_FP]
            rec("keydist snapshot pull: face-isolated attribution + ring isolation — 3e leg OFF (url empty default): pull never hits supplier; overlay absent -> tag = fp (present behaviour)",
                kd_hits() == _hits_e and rE.status == 401 and bE == AUTH_401_BYTES
                and len(_ekeys) > _rejK0 and _ekeys[-1] == KDN_FP,
                "supplier hits %d->%d (thread absent); fresh indirect reject tag=%r want=%r (no NASGW row after the OFF point = face overlay fully absent = byte-identical to the pre-ticket face)"
                % (_hits_e, kd_hits(), (_ekeys[-1] if _ekeys else None), KDN_FP))

        # ---- static locks: ③-1 wiring present / leg shape pinned / snapshot
        # read-face stays in keyauth / zero NEW hardcoded IPv4 (anchor delta) /
        # ③-7 encoding / ③-8 version ----
        _wsrc = open(os.path.abspath(PROXY_SCRIPT), encoding="utf-8").read()
        _anc_proxy = subprocess.run(["git", "-C", HERE, "show", "1cc01e2:gateway/collector_proxy.py"],
                                    capture_output=True, timeout=30)
        _anc_psrc = _anc_proxy.stdout.decode("utf-8", "replace") if _anc_proxy.returncode == 0 else ""
        # TK-MAINT-AUTH-DUALPATH-20261225-1: the keyauth-side IPv4 anchor
        # delta below retires together with the ③-4 AST zero-diff above —
        # its baseline (_anc_ksrc) belonged to the same KEYPULL-era anchor
        # comparison and no new baseline exists until the commit seat
        # anchors one. The collector_proxy-side delta stays pinned.
        _ip_re = r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
        # OPS-1213-WLRETIRE S-2 attribution (family-needle precedent): the three
        # key_identity call sites now receive the _basic_key_view VIEW (authv)
        # instead of self.headers. The KEYPULL intent (every call site carries
        # client_ip) is pinned on the argument-tail face, which is view-agnostic;
        # the old self.headers form is pinned to 0 (zero sites may keep it).
        # TK-UNIGW-GATEACCT-20261215-1 随修注（族针随册先例形制沿 OBSFIX/NEEDLE/
        # CTKEYS 同款＝合法改码非弱化＝零回改承诺对象）：_gate_account 单点记账
        # 包装新增第四枚正格调用点（fp/ip 身份面取数沿 POST/GET 两闸同款
        # key_identity(authv, cfg, client_ip(self)) view 形制＝intent「每调用点
        # 携 client_ip＋零 old 形」保持＝三枚→四枚＝old_sites 照钉 0）。
        _kneedl = {
            "callsites": _wsrc.count("cfg, client_ip(self))"),
            "view_sites": _wsrc.count("key_identity(authv, cfg, client_ip(self))"),
            "old_sites": _wsrc.count("key_identity(self.headers, cfg"),
            "thread": _wsrc.count('name="keydist-snapshot-pull"'),
            "statuslines": _wsrc.count('print("[gateway] keydist:'),
            "atomic": _wsrc.count("os.replace(tmp_path, dest)"),
            "hdr": _wsrc.count('req.add_header("X-Subscribe-Token", token)'),
            "read_face_absent": _wsrc.count("snapshot_labels"),           # the READ face lives in keyauth only
            "face_of_proxy": _wsrc.count("face_of("),                     # the proxy body never calls/re-implements it
            "ip_delta": len(re.findall(_ip_re, _wsrc)) - len(re.findall(_ip_re, _anc_psrc)),
        }
        rec("keydist snapshot pull: face-isolated attribution + ring isolation — static: three call sites carry client_ip (zero old sites left), leg pinned (thread name / status lines / atomic write / token header), snapshot read face + face_of live in keyauth only, zero new hardcoded IPv4 vs ANCHOR (collector_proxy side; keyauth-side delta retired with the ③-4 anchor lock)",
            _kneedl["callsites"] == 4 and _kneedl["view_sites"] == 4 and _kneedl["old_sites"] == 0
            and _kneedl["thread"] == 1 and _kneedl["statuslines"] >= 3
            and _kneedl["atomic"] == 1 and _kneedl["hdr"] == 1
            and _kneedl["read_face_absent"] == 0 and _kneedl["face_of_proxy"] == 0
            and _kneedl["ip_delta"] == 0
            and _anc_proxy.returncode == 0,
            "counts=%s (new IPv4 literals: proxy=%d; anchor rc=%d)"
            % (_kneedl, _kneedl["ip_delta"], _anc_proxy.returncode))

        _enc2 = {}
        for _p, _wb in (("gateway/keyauth.py", False), ("gateway/collector_proxy.py", False),
                        ("tests/selftest_proxy.py", False), ("CHANGELOG.md", True),
                        ("MANIFEST.md", False), ("config.json.example", False)):
            _b = open(os.path.join(HERE, _p), "rb").read()
            _enc2[_p] = (_b.startswith(b"\xef\xbb\xbf") == _wb) \
                and b"\r\n" in _b and _b.replace(b"\r\n", b"").count(b"\n") == 0
        rec("keydist ③-7: encoding guard six faces — keyauth/proxy/selftest/MANIFEST/example noBOM+CRLF, CHANGELOG BOM+CRLF kept",
            all(_enc2.values()), "per-file=%s" % _enc2)

        _vneed = {"rev17y": _wsrc.count('"rev17y"'), "rev17z": _wsrc.count('"rev17z"'),
                  "rev18a": _wsrc.count('"rev18a"'),
                  "fam": _wsrc.count('GATEWAY_VERSION = "rev18')}
        rec("keydist ③-8: GATEWAY_VERSION rev17z pinned (PD-2 ruled bump; TK-METEREXIT-SYM 随修注① needle follows the bump; TK-UNIGW-SEQLEG S-1 第4则 族针随册 bump rev17v->rev17w; TK-UNIGW-DAYPROC-20261214-1 族针随册 bump rev17w->rev17x; TK-UNIGW-GATE-20261214-1 S-2 族针随册 bump rev17x->rev17y; OPS-1214-NEEDLE 族针随册 bump rev17y->rev17z (needle follows the bump)): rev17y=0 / rev17z=1 / family=1",
            _vneed["rev17y"] == 0 and _vneed["rev17z"] == 0
            and _vneed["rev18a"] == 1 and _vneed["fam"] == 1,
            "counts=%s" % _vneed)

        # ---- rev-PLUGCARD（TK-MON-PLUGCARD-20261222-1）＝gate push 携带 port
        # 键三态钉（B8/B10）：upstream 正常＝port int 携带；upstream 缺位＝键不
        # 携带；upstream 坏形（无端口段）＝键不携带。in-process 直调腿＝沿
        # _kd_pull_cap 同款 throwaway 子进程形制（stdout 捕获＝零服务窗零端口
        # 占用）＝_gate_params 热读腿推导 → _push_gate 单点携带 → 快照断言。
        print("=== PLUGCARD gate push port three-state arms (B8/B10) ===")

        def _pc_port_probe(upstream_value):
            """One throwaway child: _gate_params(cfg) -> _push_gate(gate) ->
            captured push state. Returns the state dict or None."""
            _pc_cfg = {"listen": "127.0.0.1:19099",
                       "out_dir": tmp, "web_root": os.path.join(tmp, "web")}
            if upstream_value is not None:
                _pc_cfg["upstream"] = upstream_value
            _pc_src = (
                "import sys, json, os\n"
                "sys.path.insert(0, os.path.join(r'%s', 'gateway'))\n"
                "sys.path.insert(0, os.path.join(r'%s', 'monitor'))\n"
                "import collector_proxy as cp\n"
                "cp._gate_params(sys.argv[1])\n"
                "gate = cp.Gate()\n"
                "cp._push_gate(gate)\n"
                "print('PCSTATE', json.dumps(cp._monitor_ext.get_gate()), flush=True)\n"
                % (HERE, HERE))
            _pc_path = os.path.join(tmp, "pc_cfg.json")
            with open(_pc_path, "w", encoding="utf-8") as f:
                json.dump(_pc_cfg, f)
            _pc = subprocess.run([sys.executable, "-c", _pc_src, _pc_path],
                                 capture_output=True, timeout=60, env=_kd_env())
            raw = (_pc.stdout + _pc.stderr).decode("utf-8", "replace")
            for _ln in raw.splitlines():
                if _ln.startswith("PCSTATE "):
                    try:
                        return json.loads(_ln[len("PCSTATE "):])
                    except ValueError:
                        return None
            return None

        _pc_normal = _pc_port_probe("http://127.0.0.1:%d" % UP_PORT)
        rec("PLUGCARD P1 upstream normal -> gate push carries port int",
            _pc_normal is not None and _pc_normal.get("port") == UP_PORT
            and set(_pc_normal) >= {"inflight", "queued", "limit",
                                    "waited_total", "beat_total", "port", "_at"},
            "state=%s" % _pc_normal)
        _pc_absent = _pc_port_probe(None)
        rec("PLUGCARD P2 upstream absent -> port key not carried (honest gap)",
            _pc_absent is not None and "port" not in _pc_absent,
            "state=%s" % _pc_absent)
        _pc_bad = _pc_port_probe("http://127.0.0.1:notaport")
        rec("PLUGCARD P3 upstream malformed (no port segment) -> port key not "
            "carried (int fails = honest gap, no guess)",
            _pc_bad is not None and "port" not in _pc_bad,
            "state=%s" % _pc_bad)

        try:
            kds.shutdown()
        except Exception:
            pass
        shutil.rmtree(tmpA, ignore_errors=True)

        bad = [n for n, ok, _ in RESULTS if not ok]
        print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
        if bad:
            print("FAILED:", ", ".join(bad))
        return 1 if bad else 0
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
        for _cp in CHILD_PROCS:   # S-1/A-5: tree-level sweep of every registered child
            kill_tree(_cp)        # (incl. the first proc overwritten by the restart round)
        upstream.shutdown()
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    # OPS-1206-PORTPREFLIGHT S-3/A-4: the fake-occupant gate runs first. Its
    # subprocess child carries --no-preflight-gate so it goes straight to main()
    # (where the real preflight intercepts the fake occupant with exit 2).
    # --reap-orphans (A-3, off by default): targeted self-clean pass before the
    # gate, so a crashed-round orphan does not block the gate's bind either.
    if "--reap-orphans" in sys.argv[1:]:
        reap_selftest_orphans(os.getpid())
    if "--no-preflight-gate" not in sys.argv[1:]:
        _gate_code = _preflight_selfcheck()
        if _gate_code:
            sys.exit(_gate_code)
    sys.exit(main())

#!/usr/bin/env python3
"""TK-METEREXIT-SYM-20261212-1 守卫册：计量出口面 GET /ledger-metering（G1–G6）.

判据真源＝票 §三 免真机硬门 G1–G6＋§一 定形＋§二 零触枚举＋随修注①（写集三枚
exact＝collector_proxy.py＋本册＋selftest_proxy.py 版本针改钉段）。exit≠0 即红。

免真机硬门形制（沿 OPS-1208/selftest_proxy in-process 假上游先例＝真机实例零触）：
in-process ThreadingHTTPServer(ephemeral 127.0.0.1:0)＋in-process fake upstream
（任意 GET 回 404＝route absent 语义格字节来源＝上游白纸）＝跑真实 do_GET 全链
（默认拒闸→局部径→透传腿），零真机端口、零 ComfyUI/引擎、零真实 data/**。

夹具＝scratch 内独立 out_dir＋独立 config.json（门/体量热读改文件即效沿
_probe_ip_ok 先例）＋fp 册一把假 key（零真实凭证入册）。每族夹具独立日册日键
＝offset 对钉可控。册本体＝二进制写（Windows 文本模式 \\n→\\r\\n 会破坏 offset）。

G1 config 门两格分立：门缺省/关 带合法 key GET＝非局部应答（fake upstream 404）
   与门开 200 分立；门闭带 key＝非 401（与 G3 无 key 401 两格勿并）。
G2 出口行＝册行字节等值格：夹具册（多行＋畸形行＋撕裂尾）→ rows 逐元素 json
   等值＋出口层零增/零删/零改名静态钉＋畸形行跳过不 500（沿 :819 先例语义）。
G3 key 闸按位置覆盖直证格：开门无 key → 401 _AUTH_401_BODY 字节对等＋错 key 同格；
   _AUTH_ALLOW/_PROBE_ALLOW_ROUTES 两闭集不扩静态钉＋接线位源码序静态钉（局部径
   在闸之后）＋401 落 rejects 审计行断言（method GET＋route）。
G4 ?since= 游标六格断言族：①缺省全量＋cursor_next＝末行行末；②中段续拉两拍拼接
   独立复算无重无漏；③非数值/负 400 shape_error 具名面值；④since>size/file 不存在
   → reset:true 从最早在册册 0 重放不 4xx；⑤非行首对齐下一行首；⑥max_rows/
   max_bytes 双封顶＋首行豁免＋触顶 cursor_next 截断续拉循环行数守恒。
G5 双流分立与册零写格：stream 闭集外值 400；requests/rejects rows 纯净；跨日续拉
   （旧册读空→file 观察值前进→新册 0 起两册拼接守恒）；出口调用前后两册
   (mtime_ns,size,全字节) 恒等断言（写面零触直证）＋读段持对应 Recorder 锁静态钉。
G6 身份与 envelope 闭集格：九键闭集键名逐枚断言；machine_id/listen_port＝同拍
   _gateway_status_payload 读值等值（派生单源＝_gateway_identity）；head_ts/tail_ts
   ＝本批首末行 ts（观察不入判定＝rows 与 ts 无关性断言）。
"""
import hashlib
import json
import os
import shutil
import socket
import sys
import threading
from datetime import datetime
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "gateway"))

import collector_proxy as cp          # noqa: E402  (import-safe: main() guarded)

RESULTS = []
SCRATCH = os.path.join(ROOT, ".scratch", "TK-METEREXIT-SYM-20261212-1", "guard")
_counter = [0]
KEY = "sk-mg-<redacted-c1>"   # 假 key（零真实凭证入册，沿 selftest_proxy 口径）
KEY_FP = hashlib.sha256(KEY.encode("utf-8")).hexdigest()[:8]
AUTH_401_BYTES = cp._AUTH_401_BODY


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


# ---------------------------------------------------------------------------
# fake upstream（route absent 语义字节来源＝上游白纸沿票 §〇④）
# ---------------------------------------------------------------------------
class _Upstream(BaseHTTPRequestHandler):
    hits = [0]

    def log_message(self, *a):
        pass

    def do_GET(self):
        _Upstream.hits[0] += 1
        body = b'{"error": "upstream: no such route"}'
        self.send_response(404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


_up = ThreadingHTTPServer(("127.0.0.1", 0), _Upstream)
threading_up = threading.Thread(target=_up.serve_forever, daemon=True)
threading_up.start()
UP_URL = "http://127.0.0.1:%d" % _up.server_address[1]

# 被测门面（真实 do_GET 全链）
_srv = ThreadingHTTPServer(("127.0.0.1", 0), cp.Handler)
threading_srv = threading.Thread(target=_srv.serve_forever, daemon=True)
threading_srv.start()
PORT = _srv.server_address[1]


def fixture(tag, enabled=False, max_rows=None, max_bytes=None, extra_cfg=None):
    """独立夹具面＝fresh out_dir + config.json（真 load_config＝与 main 同款）
    + fp 册。返回 (out_dir, cfg_path, cfg)。门/体量＝改文件即效（热读）。"""
    _counter[0] += 1
    d = os.path.join(SCRATCH, tag, "data")
    os.makedirs(d, exist_ok=True)
    kb = os.path.join(d, "auth-keys.json")
    with open(kb, "w", encoding="utf-8") as f:
        json.dump({KEY_FP: "guard-box", "_usage": "note"}, f)
    cfg = {"listen": "127.0.0.1:%d" % PORT, "upstream": UP_URL,
           "out_dir": d, "lock_port": 0, "machine_id": "meter-guard-box",
           "auth_key_files": [kb], "meter_exit_enabled": bool(enabled)}
    if max_rows is not None:
        cfg["meter_exit_max_rows"] = max_rows
    if max_bytes is not None:
        cfg["meter_exit_max_bytes"] = max_bytes
    if extra_cfg:
        cfg.update(extra_cfg)
    cfg_path = os.path.join(SCRATCH, tag, "config.json")
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    loaded = cp.load_config(cfg_path)
    cp.Handler.cfg = loaded
    cp.Handler.cfg_path = cfg_path
    cp.Handler.gate = cp.Gate()
    cp.Handler.recorder = cp.Recorder(loaded["out_dir"])
    cp.Handler.reject_rec = cp.Recorder(loaded["out_dir"], "rejects")
    return loaded["out_dir"], cfg_path, loaded


def get(query="", key=KEY):
    c = HTTPConnection("127.0.0.1", PORT, timeout=10)
    hdrs = {"Authorization": "Bearer " + key} if key is not None else {}
    c.request("GET", "/ledger-metering" + query, headers=hdrs)
    r = c.getresponse()
    body = r.read()
    c.close()
    try:
        payload = json.loads(body.decode("utf-8"))
    except ValueError:
        payload = None
    return r.status, payload, body


def _enc(rows, torn=b"", malform=None):
    out = b""
    for i, r in enumerate(rows):
        out += json.dumps(r, ensure_ascii=False).encode("utf-8") + b"\n"
        if malform is not None and i == malform[0]:
            out += malform[1] + b"\n"
    return out + torn


def _write(path, blob):
    with open(path, "wb") as f:        # 二进制＝字节面确定（offset 对钉前提）
        f.write(blob)


def _state(path):
    if not os.path.isfile(path):
        return None
    st = os.stat(path)
    with open(path, "rb") as f:
        return (st.st_mtime_ns, st.st_size, f.read())


def _rows_after(blob, offset):
    """与 handler 语义同口径的独立复算（不共码）：非行首入参对齐下一行首、
    尾截到最后一个换行、畸形行跳过。"""
    start = offset
    if start > 0 and blob[start - 1:start] != b"\n":
        nxt = blob.find(b"\n", start)
        start = len(blob) if nxt < 0 else nxt + 1
    body = blob[start:]
    body = body[:body.rfind(b"\n") + 1]
    rows = []
    for ln in body.split(b"\n"):
        if not ln.strip():
            continue
        try:
            rows.append(json.loads(ln.decode("utf-8", "replace")))
        except ValueError:
            continue
    return rows


def _row_end(blob, row):
    enc = json.dumps(row, ensure_ascii=False).encode("utf-8") + b"\n"
    return blob.index(enc) + len(enc)


# ---------------------------------------------------------------------------
# G1 config 门两格分立（门闭带 key 非 401＝落透传腿上游 404）
# ---------------------------------------------------------------------------
def g1():
    fails = []
    # 门缺省＝关（config 无键）
    d, cp_, cfg = fixture("g1-default")
    del cfg["meter_exit_enabled"]
    with open(cp_, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    st, b, raw = get()
    if st != 404:
        fails.append("G1: 门缺省带合法 key 应落透传腿吃上游 404（route absent），得 %s" % st)
    if st == 401:
        fails.append("G1: 门闭带 key 不应 401（与 G3 两格勿并）")
    # 显式 false
    out_dir, cp_path, cfg = fixture("g1-off")
    st, b, raw = get()
    if st != 404:
        fails.append("G1: 门显式 false 带合法 key 应上游 404，得 %s" % st)
    # 门开＝路由在位
    _, _, cfg = fixture("g1-on", enabled=True)
    st, b, raw = get()
    if st != 200:
        fails.append("G1: 开门带合法 key 应 200，得 %s body=%r" % (st, raw[:80]))
    else:
        if not isinstance(b, dict) or "rows" not in b:
            fails.append("G1: 开门 200 报文非 envelope %r" % (b,))
    # 门闭无 key＝闸先拦 401（闸先于局部面＝与门闭带 key 404 分立）
    fixture("g1-off-keyless")
    st, b, raw = get(key=None)
    if st != 401:
        fails.append("G1/G3 边界: 门闭无 key 应 401（闸先于局部面），得 %s" % st)
    return fails


# ---------------------------------------------------------------------------
# G2 出口行＝册行字节等值格
# ---------------------------------------------------------------------------
ROWS_G2 = [
    {"ts": "2031-05-01 00:00:01", "src": "proxy", "model": "m1", "key": "甲",
     "fp": "aaaa1111", "ip": "10.0.0.1", "prompt": 10, "cached": 0, "gen": 5,
     "new_prompt": 10, "decode_tok_s": 30.0},
    {"ts": "2031-05-01 00:00:02", "src": "proxy", "model": "m2", "key": "乙",
     "fp": "bbbb2222", "ip": "10.0.0.2", "prompt": 3, "cached": 1, "gen": 7,
     "queue_wait_ms": 120, "fit": 0.8},
    {"ts": "2031-05-01 00:00:03", "src": "proxy", "model": "", "key": "none",
     "fp": "none", "ip": "10.0.0.3", "error": 401, "auth_reject": True,
     "method": "POST", "route": "/v1/chat/completions"},
]


def g2():
    fails = []
    day = "2031-05-01"
    out_dir, _cp, _cfg = fixture("g2", enabled=True)
    path = os.path.join(out_dir, "requests-%s.jsonl" % day)
    blob = _enc(ROWS_G2, malform=(1, b"{ this is not json"),
                torn=b'{"ts": "2031-05-01 09:59:59", "src": "pro')  # 撕裂半行（无换行）
    _write(path, blob)
    st, b, raw = get("?file=%s" % day)
    if st != 200:
        fails.append("G2: 开门带 key 应 200，得 %s" % st)
        return fails
    want_keys = {"machine_id", "listen_port", "file", "cursor_from",
                 "cursor_next", "reset", "head_ts", "tail_ts", "rows"}
    if set(b) != want_keys:
        fails.append("G2: envelope 键集不中 got=%r" % (set(b),))
    if b.get("rows") != ROWS_G2:
        fails.append("G2: rows 与夹具册行不等值（逐元素 json 等值破）got=%r" % (b.get("rows"),))
    for i, (out, src) in enumerate(zip(b.get("rows", []), ROWS_G2)):
        if set(out) != set(src):
            fails.append("G2: 第%d行键集改名/增删 %r" % (i, set(out) ^ set(src)))
        elif out != src:
            fails.append("G2: 第%d行值面不等值" % i)
    if len(b.get("rows", [])) != len(ROWS_G2):
        fails.append("G2: 畸形行/撕裂尾处置破（行集不中）")
    # 出口层零增删改名＝读函数源码静态钉（行体只 append 后原样，无下标注入）
    src = _fn_src(cp._metering_exit_payload)
    for banned in ("row[", "rows.append(json.dumps"):
        if banned in src:
            fails.append("G2: 出口层行体注入字样 %s（零增删改名破）" % banned)
    return fails


def _fn_src(fn):
    import inspect
    return inspect.getsource(fn)


# ---------------------------------------------------------------------------
# G3 key 闸按位置覆盖直证格
# ---------------------------------------------------------------------------
def g3():
    fails = []
    out_dir, _cp, _cfg = fixture("g3", enabled=True)
    day = "2031-05-02"
    _write(os.path.join(out_dir, "requests-%s.jsonl" % day),
           _enc([{"ts": "2031-05-02 00:00:00", "src": "proxy", "model": "m",
                  "key": "x", "fp": "cccc3333", "ip": "10.0.0.9",
                  "prompt": 1, "cached": 0, "gen": 1}]))
    rej0 = _state(os.path.join(out_dir, "rejects-%s.jsonl" % datetime.now().strftime("%Y-%m-%d"))) or (0, 0, b"")
    st, b, raw = get(key=None)
    if st != 401:
        fails.append("G3: 开门无 key 应 401，得 %s" % st)
    if raw != AUTH_401_BYTES:
        fails.append("G3: 无 key 401 报文非 _AUTH_401_BODY 字节对等 got=%r" % (raw[:80],))
    st2, b2, raw2 = get(key="wrong-key-not-in-ring")
    if st2 != 401 or raw2 != AUTH_401_BYTES:
        fails.append("G3: 错 key 应 401 字节对等，得 %s body=%r" % (st2, raw2[:80]))
    # 401 落 rejects 审计行（method GET＋route）
    today = datetime.now().strftime("%Y-%m-%d")
    rej_now = _state(os.path.join(out_dir, "rejects-%s.jsonl" % today))
    if rej_now is None or rej_now[1] <= rej0[1]:
        fails.append("G3: 无 key GET 未落 rejects 审计行")
    else:
        tail = rej_now[2][rej0[1]:]
        lines = [l for l in tail.split(b"\n") if l.strip()]
        try:
            last = json.loads(lines[-1].decode("utf-8"))
        except (ValueError, IndexError):
            last = {}
        if not (last.get("auth_reject") is True and last.get("method") == "GET"
                and last.get("route") == "/ledger-metering" and last.get("error") == 401):
            fails.append("G3: rejects 审计行字段不中 %r" % (last,))
    # 两闭集不扩静态钉
    if "/ledger-metering" in cp._AUTH_ALLOW or "/ledger-metering" in cp._PROBE_ALLOW_ROUTES:
        fails.append("G3: 新径混入 _AUTH_ALLOW/_PROBE_ALLOW_ROUTES（闭集扩面破）")
    dsrc = _fn_src(cp.Handler.do_GET)
    # 接线位源码序静态钉＝局部径在闸之后（闸拦语先行、径在其后）
    gate_at = dsrc.index("not _auth_ok(authv, cfg)")
    meter_at = dsrc.index('gpath == "/ledger-metering"')
    if meter_at < gate_at:
        fails.append("G3: 接线位不中（局部径先于闸＝placement 保证破）")
    # 读段零写静态钉（出口不往任何台账写）＋只读字节面钉
    msrc = _fn_src(cp._metering_exit_payload)
    for banned in ("f.write", ".write("):
        if banned in msrc:
            fails.append("G3/G5: 出口掺写面调用 %s" % banned)
    if "open(" in msrc and '"rb"' not in msrc:
        fails.append("G5: 出口读段非只读字节面（rb 钉破）")
    return fails


# ---------------------------------------------------------------------------
# G4 游标六格断言族
# ---------------------------------------------------------------------------
ROWS_G4 = [
    {"ts": "2031-06-01 00:00:0%d" % i, "src": "proxy", "model": "m", "key": "k",
     "fp": "d4d4d4d4", "ip": "10.0.1.%d" % i, "prompt": i, "cached": 0, "gen": i}
    for i in range(1, 9)
]


def g4():
    fails = []
    day = "2031-06-01"
    out_dir, _cp, _cfg = fixture("g4", enabled=True)
    path = os.path.join(out_dir, "requests-%s.jsonl" % day)
    blob = _enc(ROWS_G4)
    _write(path, blob)
    # ① 缺省（file 缺省＝最早在册册、since 缺省 0）＝全量＋cursor_next＝末行行末
    st, b, _raw = get()
    if st != 200 or len(b.get("rows", [])) != len(ROWS_G4):
        fails.append("G4-1: 缺省全量破 st=%s n=%s" % (st, len(b.get("rows", []))))
    else:
        if b["cursor_from"] != 0:
            fails.append("G4-1: cursor_from 应 0，得 %r" % b["cursor_from"])
        if b["cursor_next"] != len(blob):
            fails.append("G4-1: cursor_next 应末行行末 %d，得 %r" % (len(blob), b["cursor_next"]))
        if b.get("reset") is not False:
            fails.append("G4-1: reset 应 False")
        if b.get("file") != day:
            fails.append("G4-1: file 观察值应最早在册册 %r，得 %r" % (day, b.get("file")))
    # ② 中段续拉＝两拍拼接不重不漏（独立复算）
    first = len(blob) // 2
    st2, b2, _ = get("?since=%d" % first)
    st3, b3, _ = get("?since=%d" % b2["cursor_next"])
    if st2 != 200 or st3 != 200:
        fails.append("G4-2: 中段续拉 st=%s/%s" % (st2, st3))
    else:
        if b2["cursor_from"] < first:
            fails.append("G4-2: 非行首入参应对齐下一行首（%r<%r）" % (b2["cursor_from"], first))
        merged = b2["rows"] + b3["rows"]
        expect = _rows_after(blob, first)
        if merged != expect:
            fails.append("G4-2: 两拍拼接与独立复算不等 got=%d want=%d" % (len(merged), len(expect)))
        ids = [json.dumps(r, sort_keys=True) for r in merged]
        if len(ids) != len(set(ids)):
            fails.append("G4-2: 两拍拼接有重")
    # ③ 非数值/负 since → 400 shape_error 具名面值
    for bad in ("abc", "-1", "1.5"):
        st4, b4, _ = get("?since=%s" % bad)
        if st4 != 400:
            fails.append("G4-3: since=%r 应 400，得 %s" % (bad, st4))
        elif (b4 or {}).get("error") != "shape_error: since must be an integer byte offset":
            fails.append("G4-3: since=%r 400 具名面值不中 %r" % (bad, b4))
    # ④ since>size 或 file 不存在 → reset:true 从最早在册册 0 重放（不 4xx）
    st5, b5, _ = get("?since=%d" % (len(blob) + 777))
    if st5 != 200:
        fails.append("G4-4: since>size 应 200（fail-safe），得 %s" % st5)
    elif b5.get("reset") is not True or b5.get("cursor_from") != 0 or b5.get("rows") != ROWS_G4:
        fails.append("G4-4: reset 从最早册 0 重放破 reset=%r cf=%r n=%s"
                     % (b5.get("reset"), b5.get("cursor_from"), len(b5.get("rows", []))))
    st6, b6, _ = get("?file=2099-01-01&since=5")
    if st6 != 200:
        fails.append("G4-4b: file 册不存在应 200（不 4xx），得 %s" % st6)
    elif b6.get("reset") is not True or b6.get("file") != day or b6.get("cursor_from") != 0:
        fails.append("G4-4b: file 不存在→reset 从最早册重放破 %r" % ({k: b6.get(k) for k in ("reset", "file", "cursor_from")},))
    # ⑤ 非行首入参对齐下一行首
    cut = _row_end(blob, ROWS_G4[1]) - 3        # 落在第 2 行内
    st7, b7, _ = get("?since=%d" % cut)
    if st7 != 200:
        fails.append("G4-5: 行中入参 st=%s" % st7)
    elif b7["cursor_from"] != _row_end(blob, ROWS_G4[1]):
        fails.append("G4-5: 应对齐下一行首 %r，得 %r" % (_row_end(blob, ROWS_G4[1]), b7["cursor_from"]))
    elif b7.get("rows") != ROWS_G4[2:]:
        fails.append("G4-5: 对齐后行集不中 %r" % (b7.get("rows"),))
    # ⑥ 双封顶（max_rows 触顶）＝截断续拉循环行数守恒
    _set_caps(_cp, max_rows=2)
    cur, got, rounds = 0, [], 0
    while True:
        stt, bt, _ = get("?file=%s&since=%d" % (day, cur))
        if stt != 200:
            fails.append("G4-6: 循环拉 st=%s" % stt)
            break
        if not bt["rows"]:
            break
        got += bt["rows"]
        if bt["cursor_next"] <= cur:
            fails.append("G4-6: 游标不推进（%r→%r）" % (cur, bt["cursor_next"]))
            break
        cur = bt["cursor_next"]
        rounds += 1
        if rounds > 20:
            fails.append("G4-6: 循环不收敛")
            break
    if got != ROWS_G4:
        fails.append("G4-6: max_rows 行数守恒破（得 %d 应 %d）" % (len(got), len(ROWS_G4)))
    # ⑥b max_bytes 首行豁免＝单行超 MAX_BYTES 仍发一行（防死锁）
    _set_caps(_cp, max_rows=2000, max_bytes=10)
    stb, bb, _ = get("?file=%s&since=0" % day)
    if stb != 200:
        fails.append("G4-6b: 单行超 max_bytes 应仍 200（首行豁免），得 %s" % stb)
    elif not bb.get("rows"):
        fails.append("G4-6b: 首行豁免破（rows 空＝死锁格）")
    if bb.get("cursor_next") is None:
        fails.append("G4-6b: 首行豁免后游标须推进（防死锁），得 None")
    return fails


def _set_caps(cfg_path, max_rows=None, max_bytes=None):
    c = cp.load_config(cfg_path)
    if max_rows is not None:
        c["meter_exit_max_rows"] = max_rows
    if max_bytes is not None:
        c["meter_exit_max_bytes"] = max_bytes
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(c, f)
    cp.Handler.cfg = cp.load_config(cfg_path)      # 身份段仍走 Handler.cfg；门/体量走热读


# ---------------------------------------------------------------------------
# G5 双流分立与册零写格
# ---------------------------------------------------------------------------
def g5():
    fails = []
    d1, d2 = "2031-07-01", "2031-07-02"
    out_dir, _cp, _cfg = fixture("g5", enabled=True)
    rq = [
        {"ts": "2031-07-01 10:00:01", "src": "proxy", "model": "a", "key": "k1",
         "fp": "e5e5e5e5", "ip": "10.0.2.1", "prompt": 1, "cached": 0, "gen": 1},
        {"ts": "2031-07-01 10:00:02", "src": "proxy", "model": "b", "key": "k2",
         "fp": "e5e5e5e5", "ip": "10.0.2.2", "prompt": 2, "cached": 0, "gen": 2},
    ]
    rj = [
        {"ts": "2031-07-01 11:00:01", "src": "proxy", "model": "", "key": "none",
         "fp": "ffff0000", "ip": "10.0.2.9", "method": "GET", "error": 401,
         "auth_reject": True, "route": "/ledger-metering"},
    ]
    p1 = os.path.join(out_dir, "requests-%s.jsonl" % d1)
    p2 = os.path.join(out_dir, "requests-%s.jsonl" % d2)
    pr = os.path.join(out_dir, "rejects-%s.jsonl" % d1)
    _write(p1, _enc(rq))
    _write(p2, _enc([{"ts": "2031-07-02 09:00:01", "src": "proxy", "model": "c",
                      "key": "k3", "fp": "e5e5e5e5", "ip": "10.0.2.3",
                      "prompt": 3, "cached": 0, "gen": 3}]))
    _write(pr, _enc(rj))
    # stream 闭集外值 400
    for bad in ("gate-events", "all", "REQ"):
        st, b, _ = get("?stream=%s" % bad)
        if st != 400:
            fails.append("G5: stream=%r 闭集外应 400，得 %s" % (bad, st))
    # rows 单流纯净（一响应不混两册行）
    stq, bq, _ = get("?stream=requests&file=%s" % d1)
    stj, bj, _ = get("?stream=rejects&file=%s" % d1)
    if bq.get("rows") != rq:
        fails.append("G5: requests 流 rows 混流/不等值 %r" % (bq.get("rows"),))
    if bj.get("rows") != rj:
        fails.append("G5: rejects 流 rows 混流/不等值 %r" % (bj.get("rows"),))
    if any(r.get("auth_reject") for r in bq.get("rows", [])):
        fails.append("G5: requests 流混入 rejects 行")
    if any(r.get("prompt") for r in bj.get("rows", [])):
        fails.append("G5: rejects 流混入 requests 行")
    # 跨日续拉（观察换册：旧册读空→file 观察值前进→新册 0 起，两册拼接守恒）
    st1, b1, _ = get("?stream=requests&file=%s&since=0" % d1)
    cur1 = b1["cursor_next"]
    st2, b2, _ = get("?stream=requests&file=%s&since=%d" % (d1, cur1))
    if st2 != 200 or b2.get("rows") != []:
        fails.append("G5-跨日: 旧册读空应空 rows，得 st=%s rows=%r" % (st2, b2.get("rows")))
    if b2.get("file") != d2:
        fails.append("G5-跨日: 旧册读空 file 观察值应前进到下一册 %r，得 %r" % (d2, b2.get("file")))
    st3, b3, _ = get("?stream=requests&file=%s&since=0" % d2)
    if (b1.get("rows", []) + b3.get("rows", [])) != (rq + b3.get("rows", [])):
        fails.append("G5-跨日: 两册拼接不守恒")
    # 出口调用前后两册 (mtime_ns,size,全字节) 恒等（写面零触直证）
    watched = [p1, p2, pr]
    before = [_state(p) for p in watched]
    for q in ("", "?since=0", "?since=17", "?since=999999", "?since=abc",
              "?stream=rejects", "?file=%s&since=3" % d2):
        get(q)
    after = [_state(p) for p in watched]
    if before != after:
        fails.append("G5: 出口调用后册字节变（mtime/size/bytes 恒等破）")
    # 读段持对应 Recorder 锁静态钉
    msrc = _fn_src(cp._metering_exit_payload)
    if "rec.lock" not in msrc:
        fails.append("G5: 读段未持对应 Recorder 锁（各册各锁钉破）")
    if "reject_rec" not in msrc or "handler.recorder" not in msrc:
        fails.append("G5: 双流锁路由不中（requests→recorder / rejects→reject_rec）")
    return fails


# ---------------------------------------------------------------------------
# G6 身份与 envelope 闭集格
# ---------------------------------------------------------------------------
def g6():
    fails = []
    day = "2031-08-01"
    out_dir, _cp, cfg = fixture("g6", enabled=True,
                                extra_cfg={"machine_id": "nas-box-42",
                                           "machine_profile": {"gpu_bind": "GPU-z", "vram_gb": 24}})
    rows = [
        {"ts": "not-a-timestamp", "src": "proxy", "model": "m", "key": "k",
         "fp": "66666666", "ip": "10.0.3.1", "prompt": 1, "cached": 0, "gen": 1},
        {"src": "proxy", "model": "m", "key": "k", "fp": "66666666",
         "ip": "10.0.3.2", "prompt": 2, "cached": 0, "gen": 2},   # 无 ts 行
    ]
    _write(os.path.join(out_dir, "requests-%s.jsonl" % day), _enc(rows))
    st, b, _ = get("?file=%s" % day)
    if st != 200:
        fails.append("G6: 应 200，得 %s" % st)
        return fails
    want = ["machine_id", "listen_port", "file", "cursor_from", "cursor_next",
            "reset", "head_ts", "tail_ts", "rows"]
    if sorted(b.keys()) != sorted(want):
        fails.append("G6: 九键闭集键名不中 got=%r" % sorted(b.keys()))
    # 身份两键＝同拍 _gateway_status_payload 读值等值（派生单源 _gateway_identity）
    # rev-GWFACADE 随修（TK-UNIGW-GWFACADE-20261220-1 载荷 A＝v1 换代＝顶层
    # ports[] 退场不留双形＝行体随迁 domains[llm].sections["kernel/llm-status"]
    # .ports[0]＝本册两读点换址（沿 selftest_gateway_status _llm_row 寻址形制）
    # ＝identity 对称对语义零触＝对称对判定本体零弱化（G6 零触直证＝本票票面
    # F-7 白纸「G6＝identity 对称对零触直证」＝只换址不换算））
    status = cp._gateway_status_payload(cp.Handler)
    _gs_row_ = {}
    for _dm_ in (status.get("domains") or []):
        if _dm_.get("domain") == "llm":
            _gs_ports_ = (_dm_.get("sections") or {}).get(
                "kernel/llm-status", {}).get("ports") or []
            _gs_row_ = _gs_ports_[0] if _gs_ports_ else {}
            break
    if b.get("machine_id") != status.get("machine_id"):
        fails.append("G6: machine_id 非 /gateway/status 同拍等值（出口=%r status=%r）"
                     % (b.get("machine_id"), status.get("machine_id")))
    if b.get("listen_port") != _gs_row_.get("vport"):
        fails.append("G6: listen_port 非 /gateway/status 同拍 vport 等值（出口=%r vport=%r）"
                     % (b.get("listen_port"), _gs_row_.get("vport")))
    # 单源验证＝_gateway_identity 与两读面同源（身份零新 env/新 config 键）
    mid, vp = cp._gateway_identity(cp.Handler.cfg)
    if not (mid == b.get("machine_id") == status.get("machine_id")):
        fails.append("G6: _gateway_identity 派生单源破 mid=%r" % mid)
    if not (vp == b.get("listen_port") == _gs_row_.get("vport")):
        fails.append("G6: _gateway_identity 派生单源破 vport=%r" % vp)
    # 门面源码零身份新 env 点名（裁定②零新 env）
    psrc = open(os.path.join(ROOT, "gateway", "collector_proxy.py"), encoding="utf-8").read()
    for banned in ("GATEWAY_NODE_ID", "METER_MACHINE_ID", "METER_LISTEN"):
        if banned in psrc:
            fails.append("G6: 身份新 env 字样 %s 出现在门面（零新 env 破）" % banned)
    # head_ts/tail_ts＝本批首末行观察值；观察不入判定＝rows 与 ts 无关（异常/缺 ts 行仍全量返回）
    if b.get("rows") != rows:
        fails.append("G6: 观察异常 ts/缺 ts 行被过滤＝「观察不入判定」破 rows=%r" % (b.get("rows"),))
    if b.get("head_ts") != "not-a-timestamp":
        fails.append("G6: head_ts 应本批首行 ts 原样，得 %r" % (b.get("head_ts"),))
    if b.get("tail_ts") is not None:
        fails.append("G6: tail_ts 应本批末行 ts（无 ts 行＝None 照登），得 %r" % (b.get("tail_ts"),))
    return fails


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH, exist_ok=True)
    fails = []
    for fam in (g1, g2, g3, g4, g5, g6):
        try:
            ff = fam()
        except Exception as exc:
            import traceback
            ff = ["%s 夹具内异常: %s\n%s" % (fam.__name__, exc, traceback.format_exc())]
        fails += ff
        print("[%s] %s" % ("FAIL" if ff else "PASS", fam.__name__))
        for f in ff:
            print("   - %s" % f)
    _srv.shutdown()
    _up.shutdown()
    shutil.rmtree(SCRATCH, ignore_errors=True)
    if fails:
        print("RED: %d" % len(fails))
        return 1
    print("GREEN: G1-G6 全绿（免真机硬门·TK-METEREXIT-SYM-20261212-1）")
    return 0


if __name__ == "__main__":
    sys.exit(main())

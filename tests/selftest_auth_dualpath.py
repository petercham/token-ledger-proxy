#!/usr/bin/env python3
r"""TK-MAINT-AUTH-DUALPATH-20261225-1: plaintext direct leg beside the
fingerprint gate. Eleven acceptance cells (ticket section ③-1 / design
section 3.6, fixture shape along selftest_proxy.py: tmp key-book injection +
keyauth direct calls + live-child placement leg).

Cells:
  .1  direct hit on three header shapes (Authorization Bearer, x-api-key,
      Basic — the Basic cell MUST go through collector_proxy._basic_key_view,
      never a hand-built x-api-key view)
  .2  direct miss (key in no book) -> 401 byte-exact
  .3  fingerprint hit regression (direct_key_files absent)
  .4  both legs miss -> 401 byte-exact
  .5  storage absent fail-closed: missing key / unreadable path / top-level
      not a dict / non-list type / JSON syntax damage / no usable rows — the
      direct leg always rejects, the fingerprint leg is never disturbed
  .6  hot-read rotation: rewrite the tmp direct book (mtime change) — the new
      key hits, the old key goes 401, zero restart
  .7  constant-time static pins: every hmac.compare_digest call site in
      gateway/keyauth.py encodes to utf-8 bytes on the same/adjacent line;
      _direct_key_hit has zero break, its compare_digest call sits inside a
      for loop, and the loop carries zero return
  .8  no plaintext echo: fixture key full string is asserted NOT in the
      captured stdout / stderr / report text of a throwaway child run; plus
      git check-ignore hits .keys/direct-keys.json
  .9  fingerprint ring absent + direct hit -> allowed (the deleted
      `if not ring` early exit must not make the direct leg unreachable)
  .10 direct book absent + fingerprint hit -> allowed (legs independent)
  .11 gate placement: throwaway child, no-key POST /v1/chat/completions and
      POST /comfy/* both 401 byte-exact (gate before the routing split)

All fixture keys are test fakes of the test-direct-* shape; no real key
material ever enters this file, and no production book under data/ is read
or written. The live child boots on a throwaway port with a throwaway tmp
config — production 8080 / 8787 / hosts are never touched.

Run:  python tests/selftest_auth_dualpath.py
"""
import ast
import base64
import hashlib
import http.client
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> project root
sys.path.insert(0, os.path.join(HERE, "gateway"))
import keyauth as _kauth
import collector_proxy as _cp

PROXY_SCRIPT = os.path.join(HERE, "gateway", "collector_proxy.py")
KAUTH_SRC = os.path.join(HERE, "gateway", "keyauth.py")
PX_PORT = 18180
AUTH_401_BYTES = b'{"error": {"type": "authentication_error", "message": "missing or wrong API key"}}'

# Fixture-only fakes (test-direct-* shape, distinct from any real key shape).
DIRECT_KEY = "test-direct-1"
DIRECT_KEY_2 = "test-direct-2"
WRONG_KEY = "test-direct-wrong-9"
FP_KEY = "test-direct-fp-member"          # lives only in the fingerprint book
FP_OTHER = "test-direct-fp-other"         # fingerprint book, second member
FP_FP = hashlib.sha256(FP_KEY.encode()).hexdigest()[:8]

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


def fp_of_key(k):
    return hashlib.sha256(k.encode()).hexdigest()[:8]


def write_fpbook(path, entries):
    """Fingerprint book {"<fp8>": "<label>", "_usage": ...} for `entries`
    (label, key) pairs — the wire face always sees raw keys, the disk face
    never does (same fixture shape as selftest_proxy.py write_keybook)."""
    face = {"_usage": "fp key book: 8-hex sha256(key) -> label; raw keys never land on disk"}
    for lab, k in entries:
        face[fp_of_key(k)] = lab
    with open(path, "w", encoding="utf-8") as f:
        json.dump(face, f, ensure_ascii=False, indent=1)


def write_directbook(path, entries, raw_doc=None):
    """Direct book {"<raw key>": "<label>", "_usage": ...}; `raw_doc` writes
    a verbatim document (dirty rows / non-dict / damage cells)."""
    if raw_doc is not None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(raw_doc, f, ensure_ascii=False, indent=1)
        return
    face = {"_usage": "direct key book: raw key -> label (test fixture only)"}
    for raw, lab in entries:
        face[raw] = lab
    with open(path, "w", encoding="utf-8") as f:
        json.dump(face, f, ensure_ascii=False, indent=1)


def _fresh_state():
    """Reset both module caches: a stale (files, mtime) entry must never leak
    one cell's fixture into the next (selftest_proxy.py SNAP precedent)."""
    _kauth.KEYS_CACHE = None
    _kauth.KEYS_STATE = None
    _kauth.DIRECT_KEYS_CACHE = None
    _kauth.DIRECT_KEYS_STATE = None


def _wait_port(port, timeout=12):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        try:
            s = socket.create_connection(("127.0.0.1", port), timeout=0.4)
            s.close()
            return True
        except OSError:
            time.sleep(0.1)
    return False


def _port_free(port):
    try:
        s = socket.create_connection(("127.0.0.1", port), timeout=0.3)
        s.close()
        return False
    except OSError:
        return True


def _post_no_key(path):
    c = http.client.HTTPConnection("127.0.0.1", PX_PORT, timeout=15)
    body = json.dumps({"model": "m"}).encode()
    c.request("POST", path, body=body, headers={"Content-Type": "application/json"})
    r = c.getresponse()
    b = r.read()
    c.close()
    return r.status, b


def _fn_span(src, name):
    """Module-level def span (same judgement as selftest_proxy.py _fn_span:
    from the def line to the next module-level def or EOF)."""
    a = src.index("def %s(" % name)
    b = src.find("\ndef ", a + 1)
    return src[a:] if b < 0 else src[a:b]


def main():
    if not _port_free(PX_PORT):
        print("PORT PREFLIGHT FAIL: port %d already in use" % PX_PORT)
        return 2
    tmp = tempfile.mkdtemp(prefix="auth-dualpath-selftest-")
    try:
        ak = os.path.join(tmp, "auth-keys.json")          # fingerprint book (tmp)
        dk = os.path.join(tmp, "direct-keys.json")        # direct book (tmp)
        missing = os.path.join(tmp, "never-written.json")
        write_fpbook(ak, [("FP Member", FP_KEY), ("FP Other", FP_OTHER)])
        write_directbook(dk, [(DIRECT_KEY, "direct-one")])

        # ---- cell .1: direct hit, three header shapes ----
        cfg1 = {"auth_key_files": [ak], "direct_key_files": [dk]}
        _fresh_state()
        bearer_hit = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY}, cfg1)
        xkey_hit = _kauth.auth_ok_decide({"x-api-key": DIRECT_KEY}, cfg1)
        # Basic chain (B5b): base64 user:pass with the key in the PASSWORD
        # field (cp.py:1563 `key = pw if pw else user`), then the real
        # collector_proxy._basic_key_view rewrite, then auth_ok_decide.
        b64 = base64.b64encode(("selftest-user:" + DIRECT_KEY).encode()).decode()
        basic_view = _cp._basic_key_view({"Authorization": "Basic " + b64})
        basic_hit = _kauth.auth_ok_decide(basic_view, cfg1)
        rec(".1 direct hit: Bearer + x-api-key + Basic (via _basic_key_view)",
            bearer_hit is True and xkey_hit is True
            and basic_view.get("x-api-key") == DIRECT_KEY
            and "Authorization" not in basic_view
            and basic_hit is True,
            "bearer=%r x-api-key=%r basic_view=%r basic_hit=%r"
            % (bearer_hit, xkey_hit, basic_view, basic_hit))

        # ---- cell .2: direct miss -> 401 byte-exact (decision leg False) ----
        _fresh_state()
        miss_decide = _kauth.auth_ok_decide({"Authorization": "Bearer " + WRONG_KEY}, cfg1)
        rec(".2 direct miss: both legs miss -> decision False (401 face)",
            miss_decide is False,
            "decision=%r (live 401 byte-exactness pinned in cell .11)" % (miss_decide,))

        # ---- cell .3: fingerprint hit regression, direct book absent ----
        cfg3 = {"auth_key_files": [ak]}                   # no direct_key_files key at all
        _fresh_state()
        fp_hit = _kauth.auth_ok_decide({"Authorization": "Bearer " + FP_KEY}, cfg3)
        rec(".3 fingerprint hit regression (direct_key_files missing)",
            fp_hit is True, "decision=%r" % (fp_hit,))

        # ---- cell .4: both legs present, key in neither -> False ----
        _fresh_state()
        both_miss = _kauth.auth_ok_decide({"x-api-key": WRONG_KEY}, cfg1)
        rec(".4 both legs present, key in neither -> False",
            both_miss is False, "decision=%r" % (both_miss,))

        # ---- cell .5: storage absent fail-closed, six sub-faces ----
        _fresh_state()
        sub = {}
        sub["missing_key"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY}, {"auth_key_files": [ak]}) is False
        sub["unreadable_path"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY},
            {"auth_key_files": [ak], "direct_key_files": [missing]}) is False
        dk_nondict = os.path.join(tmp, "direct-nondict.json")
        write_directbook(dk_nondict, [], raw_doc=["not", "a", "mapping"])
        _fresh_state()
        sub["top_level_not_dict"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY},
            {"auth_key_files": [ak], "direct_key_files": [dk_nondict]}) is False
        _fresh_state()
        sub["non_list_type"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY},
            {"auth_key_files": [ak], "direct_key_files": dk}) is False  # string, not list
        dk_broken = os.path.join(tmp, "direct-broken.json")
        with open(dk_broken, "w", encoding="utf-8") as f:
            f.write('{"' + DIRECT_KEY + '": "label", broken json')
        _fresh_state()
        sub["json_syntax_damage"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY},
            {"auth_key_files": [ak], "direct_key_files": [dk_broken]}) is False
        dk_empty = os.path.join(tmp, "direct-empty.json")
        write_directbook(dk_empty, [], raw_doc={"_usage": "no usable rows",
                                                "": "empty key",
                                                "  ": "blank key",
                                                "test-direct-dirty": "  ",
                                                "test-direct-dirty2": 42,
                                                7: "non-string key"})
        _fresh_state()
        sub["no_usable_rows"] = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + DIRECT_KEY},
            {"auth_key_files": [ak], "direct_key_files": [dk_empty]}) is False
        # Fingerprint leg must be undisturbed by every direct-leg absence.
        _fresh_state()
        fp_still_ok = _kauth.auth_ok_decide(
            {"Authorization": "Bearer " + FP_KEY},
            {"auth_key_files": [ak], "direct_key_files": [missing]}) is True
        rec(".5 storage absent fail-closed (6 sub-faces) + fingerprint leg undisturbed",
            all(sub.values()) and fp_still_ok,
            "sub=%s fingerprint_still_ok=%r" % (sub, fp_still_ok))

        # ---- cell .6: hot-read rotation, zero restart ----
        _fresh_state()
        before_old = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY}, cfg1)
        before_new = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY_2}, cfg1)
        write_directbook(dk, [(DIRECT_KEY_2, "direct-two")])
        time.sleep(0.05)   # keep mtime visibly advanced on coarse clocks
        after_new = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY_2}, cfg1)
        after_old = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY}, cfg1)
        rec(".6 hot-read rotation: new key hits, old key 401s, zero restart",
            before_old is True and before_new is False
            and after_new is True and after_old is False,
            "before old=%r new=%r; after old=%r new=%r"
            % (before_old, before_new, after_old, after_new))

        # ---- cell .7: constant-time static pins (three, B2) ----
        with open(KAUTH_SRC, encoding="utf-8") as f:
            ksrc = f.read()
        k_lines = ksrc.splitlines()
        cmp_at = [i for i, L in enumerate(k_lines) if "hmac.compare_digest(" in L]
        enc_adj = all(any('encode("utf-8"' in k_lines[j]
                          for j in range(max(0, i - 1), min(len(k_lines), i + 2)))
                      for i in cmp_at)
        hit_span = _fn_span(ksrc, "_direct_key_hit")
        hit_tree = ast.parse(hit_span)
        break_count = sum(1 for n in ast.walk(hit_tree) if isinstance(n, ast.Break))
        for_inner_calls = 0
        for_inner_returns = 0
        for node in ast.walk(hit_tree):
            if isinstance(node, ast.For):
                for_inner_calls += sum(
                    1 for sub in ast.walk(node)
                    if isinstance(sub, ast.Call)
                    and isinstance(sub.func, ast.Attribute)
                    and sub.func.attr == "compare_digest")
                for_inner_returns += sum(
                    1 for sub in ast.walk(node) if isinstance(sub, ast.Return))
        rec(".7 constant-time static pins: utf-8 encode adjacency + for-body call + zero break + zero return-in-loop",
            len(cmp_at) >= 1 and enc_adj
            and for_inner_calls == 1
            and break_count == 0 and for_inner_returns == 0,
            "call_lines=%s enc_adj=%s for_inner_compare_digest=%d break=%d for_inner_returns=%d"
            % (cmp_at, enc_adj, for_inner_calls, break_count, for_inner_returns))

        # ---- cell .8: no plaintext echo (child stdout/stderr/report) + gitignore ----
        _src = ("import sys, json, os\n"
                "sys.path.insert(0, os.path.join(r'@@HERE@@', 'gateway'))\n"
                "import keyauth as ka\n"
                "cfg = json.loads(sys.argv[1])\n"
                "print('R', ka.auth_ok_decide({'Authorization': 'Bearer @@DK@@'}, cfg))\n"
                "print('R', ka.auth_ok_decide({'Authorization': 'Bearer @@WK@@'}, cfg))\n"
                ).replace("@@HERE@@", HERE).replace("@@DK@@", DIRECT_KEY).replace("@@WK@@", WRONG_KEY)
        _child = subprocess.run([sys.executable, "-c", _src,
                                 json.dumps({"auth_key_files": [ak],
                                             "direct_key_files": [dk]})],
                                capture_output=True, timeout=30, cwd=tmp)
        _out = _child.stdout.decode("utf-8", "replace")
        _err = _child.stderr.decode("utf-8", "replace")
        _git = subprocess.run(["git", "-C", HERE, "check-ignore", "-v",
                               ".keys/direct-keys.json"],
                              capture_output=True, timeout=30)
        rec(".8 no plaintext echo: fixture key full string absent from child stdout/stderr + git check-ignore hits",
            _child.returncode == 0
            and DIRECT_KEY not in _out and DIRECT_KEY not in _err
            and WRONG_KEY not in _out and WRONG_KEY not in _err
            and _git.returncode == 0 and b".keys/direct-keys.json" in _git.stdout,
            "rc=%s stdout_clean=%s stderr_clean=%s gitignore_rc=%s"
            % (_child.returncode, DIRECT_KEY not in _out and WRONG_KEY not in _out,
               DIRECT_KEY not in _err and WRONG_KEY not in _err, _git.returncode))

        # ---- cell .9: fingerprint ring absent + direct hit -> allowed ----
        write_directbook(dk, [(DIRECT_KEY, "direct-one")])   # .6 rotated dk to KEY_2; restore the .9 fixture
        _fresh_state()
        cfg9 = {"auth_key_files": [missing], "direct_key_files": [dk]}
        _fresh_state()
        ring_absent_hit = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY}, cfg9)
        write_fpbook(ak, [])          # present book, no usable fingerprint rows
        _fresh_state()
        ring_empty_hit = _kauth.auth_ok_decide({"Authorization": "Bearer " + DIRECT_KEY},
                                               {"auth_key_files": [ak],
                                                "direct_key_files": [dk]})
        write_fpbook(ak, [("FP Member", FP_KEY), ("FP Other", FP_OTHER)])
        rec(".9 fingerprint ring absent (missing + empty) + direct hit -> allowed",
            ring_absent_hit is True and ring_empty_hit is True,
            "missing_ring=%r empty_ring=%r" % (ring_absent_hit, ring_empty_hit))

        # ---- cell .10: direct book absent + fingerprint hit (decision leg) ----
        _fresh_state()
        cfg10 = {"auth_key_files": [ak]}                   # no direct_key_files key
        d10 = _kauth.auth_ok_decide({"Authorization": "Bearer " + FP_KEY}, cfg10)
        _fresh_state()
        d10b = _kauth.auth_ok_decide({"Authorization": "Bearer " + FP_KEY},
                                     {"auth_key_files": [ak], "direct_key_files": [missing]})
        rec(".10 direct book absent + fingerprint hit -> allowed (legs independent)",
            d10 is True and d10b is True, "missing_key=%r unreadable=%r" % (d10, d10b))

        # ---- cell .11: gate placement, throwaway live child ----
        cfg_live = {"name": "auth-dualpath-selftest", "mode": "proxy",
                    "out_dir": tmp, "lock_port": 43993,
                    "listen": "127.0.0.1:%d" % PX_PORT,
                    "upstream": "http://127.0.0.1:18787",
                    "web_root": os.path.join(tmp, "web"), "force_include_usage": True,
                    "report_hour": 0, "report_minute": 0,
                    "auth_key_files": [ak], "direct_key_files": [dk]}
        os.makedirs(os.path.join(tmp, "web"), exist_ok=True)
        cfg_path = os.path.join(tmp, "config.json")
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg_live, f)
        child_env = os.environ.copy()
        for k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
                  "http_proxy", "https_proxy", "all_proxy"):
            child_env.pop(k, None)
        child_env["NO_PROXY"] = "127.0.0.1,localhost"
        proc = subprocess.Popen([sys.executable, PROXY_SCRIPT, "--config", cfg_path],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, env=child_env)
        try:
            if not _wait_port(PX_PORT):
                rec(".11 gate placement: no-key POST /v1/chat/completions + /comfy/* -> 401 byte-exact",
                    False, "port %d never opened" % PX_PORT)
            else:
                st1, b1 = _post_no_key("/v1/chat/completions")
                st2, b2 = _post_no_key("/comfy/prompt")
                rec(".11 gate placement: no-key POST /v1/chat/completions + /comfy/* -> 401 byte-exact",
                    st1 == 401 and b1 == AUTH_401_BYTES
                    and st2 == 401 and b2 == AUTH_401_BYTES,
                    "chat=%r bytes_exact=%s comfy=%r bytes_exact=%s"
                    % (st1, b1 == AUTH_401_BYTES, st2, b2 == AUTH_401_BYTES))
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

        bad = [n for n, ok, _ in RESULTS if not ok]
        print("\n%d/%d PASS" % (len(RESULTS) - len(bad), len(RESULTS)))
        if bad:
            print("FAILED:", ", ".join(bad))
        return 1 if bad else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())

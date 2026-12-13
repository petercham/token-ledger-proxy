#!/usr/bin/env python3
r"""Subscribe-pull-leg guard (TK-UNIGW-SUBLEG-20261213-1 S-3).

In-process fixture http.server on a 127.0.0.1 ephemeral port only -- never
touches production 8080 / 43176 / 43177; temp config/landing fixtures live in
the system temp dir only (scratch discipline: no repo writes outside the write
set). The leg itself is driven as a SUBPROCESS via `--once` (exit-code face =
ops manual re-pull face). Checks (ticket SS-3 T1-T6 + the two-system pin):

  T1 success arm: fixture 200 valid fp book -> landing file created, row
     discipline parity (dirty rows skipped, "_usage" carrier kept verbatim =
     S-4; clean-row set == keyauth.load_keybook read of the landing file);
  T2 failure closed set, four arms: 404 / timeout / bad JSON / top level not
     a mapping -> old landing bytes byte-identical + exactly one attribution
     line + process exits normally (exit 1);
  T3 header pin: fixture side asserts the received X-Subscribe-Token value
     equals the config token; second leg (two-system separation, no-mixing
     register law): AST scan of gateway/keys_pull.py -- "X-Subscribe-Token"
     present, zero "Authorization"/"Bearer" string constants, import roots
     stdlib + {paths} only, zero keyauth/collector_proxy import (subscription
     face and bearer key-gate face are separate systems);
  T4 shadowed-path negative lock: landing path also listed in auth_key_files
     -> pull refused, one attribution line, landing file never created;
  T5 carrier law (Q5 甲, config-first): config five keys win over env
     (env points at a poison URL, config at the fixture -> success);
     second arm: config keys absent -> KEYS_PULL_* env fallback works;
  T6 --once exit-code face: success exit 0 / failure exit 1.

Token fixture value is kept below 8 chars on purpose = zero plaintext hits in
the G6 diff scan pattern (key NAMEs allowed, VALUES banned; no whitelist
exemption needed).

Run:  python tests/selftest_keys_pull.py
"""
import ast
import json
import os
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> repo root
LEG = os.path.join(ROOT, "gateway", "keys_pull.py")
KEYAUTH = os.path.join(ROOT, "gateway", "keyauth.py")
TOKEN = "sbtok"          # fixture placeholder, <8 chars = G6 pattern never matches

sys.path.insert(0, os.path.join(ROOT, "gateway"))
import keyauth                                # noqa: E402  (read parity referee, consumed not rewritten)

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (" :: " + detail) if detail else ""))


# ---- fixture supplier: mode-switching 200/404/slow/badjson/nonmap ----------
STATE = {"mode": "ok", "seen_headers": []}

VALID_BOOK = {
    "0a1b2c3d": "alice",
    "deadbeef": "bob",
    "_usage": "carrier note kept verbatim (S-4)",
    "ZZ": "dirty key row",                 # not an 8-hex fp -> skipped
    "00ff00ff": "   ",                     # blank label -> skipped
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        STATE["seen_headers"].append(dict(self.headers))
        mode = STATE["mode"]
        try:
            if mode == "404":
                self.send_response(404)
                self.end_headers()
                return
            if mode == "slow":
                import time
                time.sleep(1.5)
            body = b"not-json{{" if mode == "badjson" else b"[1, 2]" if mode == "nonmap" \
                else json.dumps(VALID_BOOK).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        except Exception:
            pass        # client-side timeout arm = broken pipe on our side = noise, not a failure

    def log_message(self, *a):           # silence
        pass


SRV = ThreadingHTTPServer(("127.0.0.1", 0), Handler)   # ephemeral port, never production ones
URL = "http://127.0.0.1:%d/snapshot" % SRV.server_address[1]
threading.Thread(target=SRV.serve_forever, daemon=True).start()


def run_leg(env_extra=None, config_path=None, expect_landing=None):
    """subprocess `--once` face; returns (exitcode, stdout, landing_bytes|None)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("KEYS_PULL_")}
    env.update(env_extra or {})
    argv = [sys.executable, LEG, "--once"]
    if config_path:
        argv += ["--config", config_path]
    p = subprocess.run(argv, capture_output=True, text=True, env=env, cwd=ROOT, timeout=30)
    land = None
    if expect_landing and os.path.exists(expect_landing):
        with open(expect_landing, "rb") as f:
            land = f.read()
    return p.returncode, p.stdout, land


CFG_SEQ = [0]


def write_cfg(tmpdir, cfg_extra):
    CFG_SEQ[0] += 1
    cfg = {"out_dir": "d", "auth_key_files": ["auth-keys.json"]}
    cfg.update(cfg_extra)
    path = os.path.join(tmpdir, "config-%d.json" % CFG_SEQ[0])   # unique: no overwrite
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    return path


def attribution_lines(out):
    return [l for l in out.splitlines() if l.startswith("[keys_pull]")]


def main():
    tmp = tempfile.mkdtemp(prefix="keys_pull_selftest_")

    # ---- T1 success: landing generated + row-discipline parity with load_keybook
    cfg1 = write_cfg(tmp, {
        "key_snapshot_url": URL,
        "key_snapshot_file": "snap-t1.json",
        "key_snapshot_token": TOKEN,
    })
    state = os.path.join(tmp, "auth-keys.json")   # shadow referee target for T4, see below
    with open(state, "w", encoding="utf-8") as f:
        f.write("{}")
    STATE["mode"], STATE["seen_headers"] = "ok", []
    rc, out, land = run_leg(config_path=cfg1, expect_landing=os.path.join(tmp, "snap-t1.json"))
    doc = json.loads(land.decode("utf-8")) if land else {}
    clean = {"0a1b2c3d": "alice", "deadbeef": "bob"}
    t1a = rc == 0 and land is not None
    t1b = all(doc.get(k) == v for k, v in clean.items())
    t1c = doc.get("_usage") == VALID_BOOK["_usage"]                     # carrier kept verbatim (S-4)
    t1d = "ZZ" not in doc and "00ff00ff" not in doc                     # dirty rows skipped
    ring = keyauth.load_keybook(os.path.join(tmp, "snap-t1.json"))      # same-judgment parity
    t1e = ring == clean                                                 # load_keybook skips _usage + dirty too
    rec("T1 success landing+filter parity", t1a and t1b and t1c and t1d and t1e,
        "rc=%s clean=%s usage=%s dirty=%s ring_parity=%s" % (t1a, t1b, t1c, t1d, t1e))

    # ---- T2 failure closed set, four arms: old bytes untouched + one line + no crash
    old = b'{"pre":"existing-snapshot"}'
    for mode in ("404", "slow", "badjson", "nonmap"):
        snap = os.path.join(tmp, "snap-t2.json")
        with open(snap, "wb") as f:
            f.write(old)
        cfg2 = write_cfg(tmp, {
            "key_snapshot_url": URL,
            "key_snapshot_file": "snap-t2.json",
            "key_snapshot_token": TOKEN,
        })
        STATE["mode"] = mode
        env_extra = {"KEYS_PULL_TIMEOUT_S": "1"} if mode == "slow" else {}
        rc, out, land = run_leg(env_extra=env_extra, config_path=cfg2, expect_landing=snap)
        al = attribution_lines(out)
        ok = (rc == 1 and land == old and len(al) == 1 and "fail" in al[0]
              and "old snapshot kept" in al[0])
        rec("T2 fail arm %s" % mode, ok, "rc=%s bytes=%s lines=%d" % (rc, land == old, len(al)))

    # ---- T3 header pin + two-system separation AST pin
    STATE["mode"], STATE["seen_headers"] = "ok", []
    run_leg(config_path=cfg1)
    got = [h.get("X-Subscribe-Token") for h in STATE["seen_headers"]]
    t3a = got and got[-1] == TOKEN
    tree = ast.parse(open(LEG, encoding="utf-8").read())
    # docstring/prose constants = documentation face; the pin targets CODE-face
    # string constants. Value-level exclusion (id() reuse across walks is unsafe).
    docvals = {n.value.value for n in ast.walk(tree)
               if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
               and isinstance(n.value.value, str)}
    strs = {n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)
            and n.value not in docvals}
    roots = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            if n.module:
                roots.add(n.module.split(".")[0])
    stdlib_roots = {"argparse", "json", "os", "socket", "sys", "time", "urllib"}
    t3b = ("X-Subscribe-Token" in strs and not any(
               "authorization" in s.lower() or "bearer" in s.lower() for s in strs)
           and roots <= (stdlib_roots | {"paths"})
           and not (roots & {"keyauth", "collector_proxy"}))
    rec("T3 X-Subscribe-Token header pin", t3a, "seen=%r" % (got[-1:] or []))
    rec("T3 two-system separation pin (no bearer face)", t3b, "roots=%s" % sorted(roots))

    # ---- T4 shadowed negative lock: landing path also in auth_key_files
    cfg4 = write_cfg(tmp, {
        "key_snapshot_url": URL,
        "key_snapshot_file": "auth-keys.json",     # == auth_key_files entry above
        "key_snapshot_token": TOKEN,
    })
    STATE["mode"], STATE["seen_headers"] = "ok", []
    rc, out, _ = run_leg(config_path=cfg4, expect_landing=state)
    with open(state, "rb") as f:
        cur = f.read()
    al = attribution_lines(out)
    rec("T4 shadowed path refused", (rc == 1 and cur == b"{}" and len(al) == 1
                                     and "refuse" in al[0] and not STATE["seen_headers"]),
        "rc=%s untouched=%s lines=%d fetched=%s" % (rc, cur == b"{}", len(al), bool(STATE["seen_headers"])))

    # ---- T5 carrier law: config-first arm (env poison) + env fallback arm
    cfg5 = write_cfg(tmp, {
        "key_snapshot_url": URL,
        "key_snapshot_file": "snap-t5a.json",
        "key_snapshot_token": TOKEN,
    })
    STATE["mode"] = "ok"
    rc, out, land = run_leg(env_extra={"KEYS_PULL_URL": "http://127.0.0.1:1/poison"},
                            config_path=cfg5, expect_landing=os.path.join(tmp, "snap-t5a.json"))
    rec("T5 config keys win over env", rc == 0 and land is not None, "rc=%s" % rc)

    snap5b = os.path.join(tmp, "snap-t5b.json")
    cfg5b = write_cfg(tmp, {"out_dir": "d", "auth_key_files": []})   # five keys absent
    STATE["mode"] = "ok"
    rc, out, land = run_leg(
        env_extra={"KEYS_PULL_URL": URL, "KEYS_PULL_TOKEN": TOKEN, "KEYS_PULL_DEST": snap5b},
        config_path=cfg5b, expect_landing=snap5b)
    rec("T5 env fallback when config keys absent", rc == 0 and land is not None, "rc=%s" % rc)

    # ---- T6 --once exit-code face: 0 success / 1 failure (explicit pin)
    STATE["mode"] = "ok"
    rc_ok, _, _ = run_leg(config_path=cfg1)
    STATE["mode"] = "404"
    rc_bad, _, _ = run_leg(config_path=cfg1)
    rec("T6 --once exit 0/1 face", rc_ok == 0 and rc_bad == 1, "ok=%s bad=%s" % (rc_ok, rc_bad))

    SRV.shutdown()
    print("---- selftest_keys_pull: %d passed, %d failed" % (len(PASS), len(FAIL)))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())

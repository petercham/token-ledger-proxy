#!/usr/bin/env python3
r"""Registry guard for the backend-plugin ground (TK-UNIGW-REG-20261213-1 S-4).

rev-CTKEYS 加格（TK-UNIGW-CTKEYS-20261214-1 S-4＝票 §③ X1-X6＝契约 §七 验收格
对照）＝business_gate 两可选键 gate_target/gate_serve 形状闸格＋伴随律格＋
J-1 甲四键闭集未知键拒斥格＝夹具 URL 只带 scheme 零端口字面（G5 口径）。

In-process, no real service windows: never touches production 8080 / 43176 /
43177, never launches anything, temp config fixtures live in the system temp
dir only (scratch discipline: no repo writes). Checks (ticket §S-4 + 随修注①):

  T1 shape positive/negative arms: one well-formed declaration passes the
     validator and enters the effective set; per-field broken shapes (missing
     plugin_id / domain outside the closed set / empty route_prefixes /
     guard_entries element without launch) drop that single declaration,
     the good neighbour survives, nothing ever raises;
  T2 K-6 main pin (contract §五 :75): engine != entry.model -> dropped;
     engine empty (model also empty) -> dropped; engine = "totally-unknown-
     engine" with model equal to it -> PASSES (negative arm against any
     engine-name allow-list: legality is never checked kernel-side);
  T3 hot-read + last-good (F-4 family): temp config edited -> reload picks the
     new declarations up; then corrupted JSON -> previous effective set is
     KEPT and one stdout attribution line appears, never raises;
  T4 zero-crossing import static pin via AST: every import root in
     gateway/plugin_registry.py sits in stdlib ∪ {paths}; zero hits on
     gateway module names (collector_proxy / keyauth / ledger_watchdog /
     monitor) — judged from AST module names ONLY (随修注 O2 precedent).
     Second leg (随修注①, = G7 reading): every string constant in the file
     (ast scan, docstrings included) must NOT contain any engine name from
     the family — the registry holds no engine vocabulary;
  T5 three-places-together presence pins: contract §五 mentions the kernel
     registry validator (needle count >= 1 in docs/backend-plugin-contract.md),
     data-defs/backend-plugins-note.md exists, and config.json.example parses
     with "backend_plugins" present and == [].

Run:  python tests/selftest_plugin_registry.py
"""
import ast
import contextlib
import importlib.util
import io
import json
import os
import re
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> repo root
REG_SCRIPT = os.path.join(ROOT, "gateway", "plugin_registry.py")
EXAMPLE = os.path.join(ROOT, "config.json.example")
NOTE = os.path.join(ROOT, "data-defs", "backend-plugins-note.md")
CONTRACT = os.path.join(ROOT, "docs", "backend-plugin-contract.md")
PASS, FAIL = [], []

# 随修注① engine-name family (G7 = this leg's violation set must be empty).
ENGINE_FAMILY_RE = re.compile(r"basalt|strata|vllm|sglang|llamacpp|comfyui|tela")


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-58s %s" % ("PASS" if ok else "FAIL", name, detail))


def load_registry():
    spec = importlib.util.spec_from_file_location("prg", REG_SCRIPT)
    prg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prg)
    return prg


def reset_state(prg):
    """Fresh module caches per scenario (in-process hygiene, not a state bypass)."""
    prg._DECL_CACHE = None
    prg._LAST_GOOD = None
    prg._LAST_BAD_MARK = None


def good_decl(pid="demo-llm-gate", engine="totally-unknown-engine",
              business_gate=None):
    return {
        "plugin_id": pid,
        "domain": "llm",
        "engine": engine,
        "business_gate": ({"route_prefixes": ["/v1/demo"], "method_scope": "透传"}
                          if business_gate is None else business_gate),
        "observability": [
            {"section_id": "queue-depth", "source": "内存实时读数",
             "render_hint": "sparkline"},
        ],
        "metering": {"row_schema_id": "llm-token/v0"},
        "guard_entries": [
            {"name": "demo-A", "port": 20999,
             "launch": {"cmd": ["<demo仓根>\\start_demo_A.bat"], "cwd": "<demo仓根>"},
             "model": engine},
        ],
        "env_profile_deps": [],
    }


def write_cfg(path, payload, stamp):
    """Write a temp config and force a distinct mtime so the hot-read guard reloads."""
    with open(path, "w", encoding="utf-8") as f:
        if isinstance(payload, str):
            f.write(payload)
        else:
            json.dump(payload, f)
    os.utime(path, (stamp, stamp))


def main():
    prg = load_registry()
    tmp = tempfile.mkdtemp(prefix="plugin-registry-selftest-")
    cfg = os.path.join(tmp, "config.json")

    print("=== T1 shape positive/negative arms ===")
    g = good_decl()
    rec("T1 well-formed declaration passes validator",
        prg.validate_plugin_declaration(g) is not None)
    bad_missing_id = dict(g)
    del bad_missing_id["plugin_id"]
    bad_domain = dict(g, domain="bogus-domain")
    bad_prefixes = dict(g, business_gate={"route_prefixes": [], "method_scope": "x"})
    bad_no_launch = dict(
        g, plugin_id="demo-no-launch",
        guard_entries=[{"name": "demo-B", "port": 20998, "model": g["engine"]}])
    negs = {
        "missing plugin_id": bad_missing_id,
        "domain outside closed set": bad_domain,
        "empty route_prefixes": bad_prefixes,
        "guard entry missing launch": bad_no_launch,
    }
    raised = None
    effective = {}
    try:
        write_cfg(cfg, {"backend_plugins": [g] + list(negs.values())}, 1700000001)
        reset_state(prg)
        effective = prg.load_declarations(cfg)
    except Exception as exc:                      # any raise = red (never-raise law)
        raised = exc
    rec("T1 broken shapes never raise", raised is None, repr(raised))
    rec("T1 good declaration in effective set",
        raised is None and set(effective) == {g["plugin_id"]},
        "keys=%s" % sorted(effective))
    for label, decl in negs.items():
        rec("T1 drop-single: %s" % label,
            raised is None and prg.validate_plugin_declaration(decl) is None)

    print("=== T2 K-6 main pin (string equality + non-empty, NO name legality) ===")
    mism = good_decl(pid="demo-mismatch")
    mism["guard_entries"][0]["model"] = "some-other-name"
    rec("T2 engine != entry.model -> dropped",
        prg.validate_plugin_declaration(mism) is None)
    both_empty = good_decl(pid="demo-both-empty", engine="")
    both_empty["guard_entries"][0]["model"] = ""
    rec("T2 engine and model both empty -> dropped",
        prg.validate_plugin_declaration(both_empty) is None)
    unknown_ok = good_decl(pid="demo-unknown-ok", engine="totally-unknown-engine")
    rec("T2 unknown engine name + equal model -> PASSES (no allow-list)",
        prg.validate_plugin_declaration(unknown_ok) is not None)
    empty_entries = good_decl(pid="demo-no-entries")
    empty_entries["guard_entries"] = []
    rec("T2 empty guard_entries -> only engine non-empty checked",
        prg.validate_plugin_declaration(empty_entries) is not None)

    print("=== T3 hot-read + last-good (temp config, F-4 family) ===")
    write_cfg(cfg, {"backend_plugins": [good_decl(pid="demo-stage-one")]}, 1700000011)
    reset_state(prg)
    first = prg.load_declarations(cfg)
    rec("T3 stage one effective set", set(first) == {"demo-stage-one"},
        "keys=%s" % sorted(first))
    write_cfg(cfg, {"backend_plugins": [
        good_decl(pid="demo-stage-one"),
        good_decl(pid="demo-stage-two")]}, 1700000012)
    second = prg.load_declarations(cfg)   # same module, no reset = hot read must pick up
    rec("T3 edit config -> reload effective (hot read)",
        set(second) == {"demo-stage-one", "demo-stage-two"},
        "keys=%s" % sorted(second))
    write_cfg(cfg, "{ this is not valid json", 1700000013)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        kept = prg.load_declarations(cfg)
    out = buf.getvalue()
    rec("T3 broken JSON -> last-good set kept",
        set(kept) == {"demo-stage-one", "demo-stage-two"},
        "keys=%s" % sorted(kept))
    rec("T3 broken JSON -> one attribution line on stdout",
        "keeping last-good" in out, out.strip().replace("\n", " | ")[:110])
    write_cfg(cfg, '{"backend_plugins": {"not": "a list"}}', 1700000014)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        kept2 = prg.load_declarations(cfg)
    rec("T3 key not a list -> last-good kept + attribution",
        set(kept2) == {"demo-stage-one", "demo-stage-two"}
        and "keeping last-good" in buf.getvalue())
    reset_state(prg)
    write_cfg(cfg, {"name": "no-plugins-key-at-all"}, 1700000015)
    empty = prg.load_declarations(cfg)
    rec("T3 key absent -> zero registrations (default empty)", empty == {})

    print("=== T4 zero-crossing import + no-vocabulary AST pins ===")
    tree = ast.parse(open(REG_SCRIPT, encoding="utf-8").read())
    nodes = [n for n in ast.walk(tree)
             if isinstance(n, (ast.Import, ast.ImportFrom))]
    roots = set()
    for n in nodes:
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif n.module:
            roots.add(n.module.split(".")[0])
    outside = sorted(r for r in roots
                     if r not in sys.stdlib_module_names and r != "paths")
    rec("T4 all import roots ⊆ stdlib ∪ {paths}", not outside,
        "outside=%s" % outside)
    BANNED = {"collector_proxy", "keyauth", "ledger_watchdog", "monitor"}
    hits = sorted(roots & BANNED)
    rec("T4 no gateway/monitor import (AST names only)", not hits,
        "hits=%s" % hits)
    # 随修注① G7 leg: every string constant (docstrings included) free of the
    # engine-name family — the registry kernel holds no engine vocabulary.
    str_consts = [n.value for n in ast.walk(tree)
                  if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    vocab_hits = sorted({m.group(0) for s in str_consts for m in
                         [ENGINE_FAMILY_RE.search(s)] if m})
    rec("G7/T4 string constants free of engine-name family (随修注①)",
        not vocab_hits, "hits=%s over %d constants" % (vocab_hits, len(str_consts)))

    print("=== T5 three-places-together presence pins ===")
    rec("T5 contract md present", os.path.isfile(CONTRACT))
    if os.path.isfile(CONTRACT):
        text = open(CONTRACT, encoding="utf-8").read()
        rec("T5 contract mentions kernel registry validator (needle>=1)",
            text.count("注册校验器") >= 1, "n=%d" % text.count("注册校验器"))
    rec("T5 data-defs note present", os.path.isfile(NOTE))
    with open(EXAMPLE, encoding="utf-8-sig") as f:
        example = json.load(f)
    rec("T5 example key present and == []",
        "backend_plugins" in example and example["backend_plugins"] == [],
        repr(example.get("backend_plugins", "<absent>")))

    # ---- rev-CTKEYS X1-X6（TK-UNIGW-CTKEYS-20261214-1 S-4＝票 §③＋契约 §七）----
    # 夹具 URL 面值只带 scheme 零端口字面（G5 口径＝守卫册夹具零写死端口）。
    print("=== X1-X6 business_gate two-optional-key shape arms ===")
    gt_face = "http://virtual-identity.invalid"
    sv_face = "http://loopback-serve.invalid"

    def bg_with(**extra):
        return dict(g["business_gate"], **extra)

    x1 = good_decl(pid="x1-both-keys",
                   business_gate=bg_with(gate_target=gt_face, gate_serve=sv_face))
    rec("X1 both gate_target+gate_serve present -> passes",
        prg.validate_plugin_declaration(x1) is not None)
    x2 = good_decl(pid="x2-target-only",
                   business_gate=bg_with(gate_target=gt_face))
    rec("X2 gate_target only (gate_serve absent) -> passes",
        prg.validate_plugin_declaration(x2) is not None)
    x3_arms = {
        "gate_target int": good_decl(
            pid="x3-target-int", business_gate=bg_with(gate_target=42)),
        "gate_target empty/blank": good_decl(
            pid="x3-target-blank", business_gate=bg_with(gate_target="   ")),
        "gate_serve broken shape": good_decl(
            pid="x3-serve-broken",
            business_gate=bg_with(gate_target=gt_face, gate_serve={"u": 1})),
    }
    for label, decl in x3_arms.items():
        rec("X3 drop-single: %s" % label,
            prg.validate_plugin_declaration(decl) is None)
    x4 = good_decl(pid="x4-orphan-serve",
                   business_gate=bg_with(gate_serve=sv_face))
    rec("X4 orphan gate_serve (no gate_target) -> drop (accompaniment law)",
        prg.validate_plugin_declaration(x4) is None)
    x5 = good_decl(pid="x5-v0-shape")   # 夹具缺省 business_gate＝零两键 v0 形制
    rec("X5 zero optional keys (v0 shape) -> passes (backward compatible)",
        prg.validate_plugin_declaration(x5) is not None)
    x6 = good_decl(pid="x6-unknown-key",
                   business_gate=bg_with(gate_addr=gt_face))
    rec("X6 unknown key outside four-key closed set -> drop (J-1 strict)",
        prg.validate_plugin_declaration(x6) is None)
    # 永不 raise 腿＝X 系坏形整批过装载面＝drop 单条＋邻居存活（K-6 主钉同面）
    raised_x = None
    try:
        write_cfg(cfg, {"backend_plugins": [x1, x2, x5, x4, x6]
                              + list(x3_arms.values())}, 1700000021)
        reset_state(prg)
        eff_x = prg.load_declarations(cfg)
    except Exception as exc:
        raised_x = exc
    rec("X arms never raise + survivors x1/x2/x5 in effective set",
        raised_x is None and set(eff_x) == {"x1-both-keys", "x2-target-only",
                                            "x5-v0-shape"},
        "keys=%s raised=%r" % (sorted(eff_x) if raised_x is None else "-",
                               raised_x))

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

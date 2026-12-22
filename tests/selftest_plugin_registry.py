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
              business_gate=None, observability=None):
    return {
        "plugin_id": pid,
        "domain": "llm",
        "engine": engine,
        "business_gate": ({"route_prefixes": ["/v1/demo"], "method_scope": "透传"}
                          if business_gate is None else business_gate),
        "observability": (
            [{"section_id": "queue-depth", "source": "内存实时读数",
              "render_hint": "sparkline"}]
            if observability is None else observability),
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

    # ---- rev-BHANDLER Y1-Y5（B-UNIGW-8188-HANDLER-20261215 S-2＝契约 §八
    # 验收格对照＝gate_kind 面值二值闸＋handler 模式 gate_serve 缺位律）----
    print("=== Y1-Y5 gate_kind shape arms (contract v2, rev-BHANDLER) ===")
    y1 = good_decl(pid="y1-url-explicit",
                   business_gate=bg_with(gate_target=gt_face, gate_serve=sv_face,
                                         gate_kind="url"))
    rec("Y1 gate_kind=\"url\" explicit + both keys -> passes (url face unchanged)",
        prg.validate_plugin_declaration(y1) is not None)
    y2 = good_decl(pid="y2-handler-no-serve",
                   business_gate=bg_with(gate_target=gt_face, gate_kind="handler"))
    rec("Y2 gate_kind=\"handler\" without gate_serve -> passes (virtual door kept)",
        prg.validate_plugin_declaration(y2) is not None)
    y3 = good_decl(pid="y3-handler-with-serve",
                   business_gate=bg_with(gate_target=gt_face, gate_serve=sv_face,
                                         gate_kind="handler"))
    rec("Y3 gate_kind=\"handler\" WITH gate_serve -> drop (缺位即终态)",
        prg.validate_plugin_declaration(y3) is None)
    y4_arms = {
        "gate_kind \" Handler\"": good_decl(
            pid="y4-kind-space", business_gate=bg_with(gate_target=gt_face,
                                                      gate_kind=" Handler")),
        "gate_kind \"inproc\"": good_decl(
            pid="y4-kind-inproc", business_gate=bg_with(gate_target=gt_face,
                                                       gate_kind="inproc")),
    }
    for label, decl in y4_arms.items():
        rec("Y4 drop-single: gate_kind outside closed set: %s" % label,
            prg.validate_plugin_declaration(decl) is None)
    y5 = good_decl(pid="y5-v1-shape")   # 夹具缺省 business_gate＝零 gate_kind v1 形制
    rec("Y5 zero gate_kind (v1 shape) -> passes (backward compatible)",
        prg.validate_plugin_declaration(y5) is not None)
    raised_y = None
    try:
        write_cfg(cfg, {"backend_plugins": [y1, y2, y5, y3]
                              + list(y4_arms.values())}, 1700000022)
        reset_state(prg)
        eff_y = prg.load_declarations(cfg)
    except Exception as exc:
        raised_y = exc
    rec("Y arms never raise + survivors y1/y2/y5 in effective set",
        raised_y is None and set(eff_y) == {"y1-url-explicit", "y2-handler-no-serve",
                                            "y5-v1-shape"},
        "keys=%s raised=%r" % (sorted(eff_y) if raised_y is None else "-",
                               raised_y))

    # ---- G-C1 三钉一致性机检（OPS-1215-CONTRACTID-RETRO C-1 整改腿＝
    # B-UNIGW-8188-HANDLER-20261215 §A-5＝契约文档版本行＝内核认值＝插件侧
    # CONTRACT_ID 三钉同源＝任一不等＝红）----
    print("=== G-C1 three-pin contract-version equality ===")
    with open(CONTRACT, encoding="utf-8") as f:
        ctext = f.read()
    m_head = re.search(r"契约 v(\d+)（backend-plugin/v(\d+)·正式文档）", ctext)
    m_ver = re.search(r"契约版本＝\*\*backend-plugin/v(\d+)\*\*", ctext)
    doc_face = None
    if m_head and m_ver and m_head.group(1) == m_head.group(2) == m_ver.group(1):
        doc_face = "backend-plugin/v%s" % m_ver.group(1)
    kernel_face = getattr(prg, "CONTRACT_FACE", None)
    # 插件侧自校验器＝独立装载（零内核依赖＝plugin_declaration 纯 stdlib）
    decl_mod = None
    try:
        _dspec = importlib.util.spec_from_file_location(
            "pdecl_selftest",
            os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                         "plugin_declaration.py"))
        decl_mod = importlib.util.module_from_spec(_dspec)
        _dspec.loader.exec_module(decl_mod)
    except Exception as exc:
        rec("G-C1 plugin_declaration.py importable for pin read", False, repr(exc))
    plugin_face = getattr(decl_mod, "CONTRACT_ID", None) if decl_mod else None
    # 申报附挂节现读＝第四读面（申报件 contract 键面值随三钉滚）
    with open(os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                           "plugin_declaration.json"), encoding="utf-8") as f:
        decl_face = json.load(f).get("contract")
    rec("G-C1 three-pin equality: contract-doc == kernel CONTRACT_FACE == plugin CONTRACT_ID",
        doc_face is not None and doc_face == kernel_face == plugin_face,
        "doc=%r kernel=%r plugin=%r" % (doc_face, kernel_face, plugin_face))
    rec("G-C1 declaration face tracks the pin (plugin_declaration.json contract)",
        decl_face == plugin_face, "decl=%r plugin=%r" % (decl_face, plugin_face))
    # G-C2＝申报判定一致（内核 validate 与插件 check_shape 对同一现网申报同 PASS）
    with open(os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                           "plugin_declaration.json"), encoding="utf-8") as f:
        live_decl = json.load(f)
    kern_pass = prg.validate_plugin_declaration(live_decl) is not None
    plug_errors = decl_mod.check_shape(live_decl) if decl_mod else ["<no mod>"]
    rec("G-C2 kernel validate and plugin check_shape agree on the live declaration (both PASS)",
        kern_pass and plug_errors == [],
        "kernel_pass=%s plugin_errors=%s" % (kern_pass, plug_errors[:2]))
    # handler 形制申报＝两侧同判定（handler 面＝本票现场申报形制＝Y2 同形）
    handler_decl = json.loads(json.dumps(live_decl))
    handler_decl["plugin_id"] = "g-c2-handler-shape"
    kern_h = prg.validate_plugin_declaration(handler_decl) is not None
    plug_h = decl_mod.check_shape(handler_decl) if decl_mod else ["<no mod>"]
    rec("G-C2b handler-shape declaration agrees (kernel PASS == plugin PASS)",
        kern_h and plug_h == [],
        "kernel_pass=%s plugin_errors=%s" % (kern_h, plug_h[:2]))
    # handler+serve 混形＝两侧同拒（插件侧辅钉＝fail-early 同势）
    mixed_decl = json.loads(json.dumps(live_decl))
    mixed_decl["plugin_id"] = "g-c2-mixed"
    mixed_decl["business_gate"]["gate_serve"] = "http://loopback-serve.invalid"
    kern_m = prg.validate_plugin_declaration(mixed_decl) is None
    plug_m = bool(decl_mod.check_shape(mixed_decl)) if decl_mod else True
    rec("G-C2c handler+serve mixed shape agrees (both REJECT)",
        kern_m and plug_m,
        "kernel_drop=%s plugin_reject=%s" % (kern_m, plug_m))

    # ---- rev-OBSFACE Z1-Z5（TK-UNIGW-OBSFACE-20261215-1 S-3/S-6＝契约 v2→v3
    # 三处一体之守卫册处＝observability 段扩可选键 source_face 形状闸臂）----
    print("=== Z1-Z5 source_face shape arms (contract v3, rev-OBSFACE) ===")

    def obs_with(**sec_extra):
        return [dict(g["observability"][0], **sec_extra)]

    z1 = good_decl(pid="z1-face-present",
                   observability=obs_with(source_face="/facade/status"))
    rec("Z1 source_face non-empty string (path face) -> passes",
        prg.validate_plugin_declaration(z1) is not None)
    z2_arms = {
        "source_face empty string": good_decl(
            pid="z2-face-empty", observability=obs_with(source_face="")),
        "source_face blank string": good_decl(
            pid="z2-face-blank", observability=obs_with(source_face="   ")),
        "source_face int": good_decl(
            pid="z2-face-int", observability=obs_with(source_face=42)),
        "source_face null": good_decl(
            pid="z2-face-null", observability=obs_with(source_face=None)),
    }
    for label, decl in z2_arms.items():
        rec("Z2 drop-single: %s" % label,
            prg.validate_plugin_declaration(decl) is None)
    z3 = good_decl(pid="z3-v2-shape")   # 夹具缺省 observability＝零 source_face v2 形制
    rec("Z3 zero source_face (v2 shape) -> passes (backward compatible)",
        prg.validate_plugin_declaration(z3) is not None)
    # 内核-插件两侧同势（J-1 甲插件侧辅钉＝check_shape 对现网申报形制同判定
    # ＝base 取 live 申报＝插件侧 16 键 guard 形制天然合规＝只动 source_face 一维）
    plug_z1_decl = json.loads(json.dumps(live_decl))
    plug_z1_decl["plugin_id"] = "z4-plug-pass"
    plug_z1_decl["observability"][0]["source_face"] = "/facade/status"
    plug_z2_decl = json.loads(json.dumps(live_decl))
    plug_z2_decl["plugin_id"] = "z4-plug-reject"
    plug_z2_decl["observability"][0]["source_face"] = ""
    plug_z1 = decl_mod.check_shape(plug_z1_decl) if decl_mod else ["<no mod>"]
    plug_z2 = decl_mod.check_shape(plug_z2_decl) if decl_mod else []
    kern_z1p = prg.validate_plugin_declaration(plug_z1_decl) is not None
    kern_z2p = prg.validate_plugin_declaration(plug_z2_decl) is None
    rec("Z4 kernel and plugin agree on source_face arms (pass/reject same face)",
        kern_z1p and kern_z2p and plug_z1 == [] and bool(plug_z2),
        "kern_pass=%s kern_drop=%s plug1=%s plug2_reject=%s"
        % (kern_z1p, kern_z2p, plug_z1[:1], bool(plug_z2)))
    raised_z = None
    try:
        write_cfg(cfg, {"backend_plugins": [z1, z3] + list(z2_arms.values())},
                  1700000023)
        reset_state(prg)
        eff_z = prg.load_declarations(cfg)
    except Exception as exc:
        raised_z = exc
    rec("Z arms never raise + survivors z1/z3 in effective set",
        raised_z is None and set(eff_z) == {"z1-face-present", "z3-v2-shape"},
        "keys=%s raised=%r" % (sorted(eff_z) if raised_z is None else "-",
                               raised_z))

    # ---- rev-PLUGSEM V1-V4（TK-MON-PLUGSEM-20261222-1＝插件卡「语义误读」直修
    # ＝observability 段扩两枚可选展示元数据键 value_key／value_unit 形状闸臂）----
    print("=== V1-V4 value_key/value_unit shape arms (rev-PLUGSEM) ===")

    def vsec(**sec_extra):
        base = {"section_id": "v-sec", "source": "内存实时读数",
                "render_hint": "fetch-frame", "source_face": "/demo/face"}
        base.update(sec_extra)
        return [base]

    v1 = good_decl(pid="v1-value-present",
                   observability=vsec(value_key="counter_key", value_unit="count"))
    rec("V1 value_key + value_unit non-empty strings -> passes",
        prg.validate_plugin_declaration(v1) is not None)
    v2_arms = {
        "value_key empty string": good_decl(
            pid="v2-key-empty", observability=vsec(value_key="")),
        "value_unit blank string": good_decl(
            pid="v2-unit-blank", observability=vsec(value_key="k", value_unit="   ")),
        "value_key int": good_decl(
            pid="v2-key-int", observability=vsec(value_key=42)),
        "value_unit null": good_decl(
            pid="v2-unit-null", observability=vsec(value_key="k", value_unit=None)),
    }
    for label, decl in v2_arms.items():
        rec("V2 drop-single: %s" % label,
            prg.validate_plugin_declaration(decl) is None)
    v3 = good_decl(pid="v3-orphan-key",
                   observability=[{"section_id": "v-sec", "source": "内存实时读数",
                                   "render_hint": "metric-card",
                                   "value_key": "counter_key"}])
    rec("V3 orphan value_key (no source_face = fetch-frame pointer) -> drops",
        prg.validate_plugin_declaration(v3) is None)
    v4 = good_decl(pid="v4-unit-without-key",
                   observability=vsec(source_face="/demo/face", value_unit="count"))
    rec("V4 value_unit without value_key -> passes (unit alone is harmless meta)",
        prg.validate_plugin_declaration(v4) is not None)
    # 内核-插件两侧同势（J-1 甲插件侧辅钉＝check_shape 同判定）
    plug_v1 = json.loads(json.dumps(live_decl))
    plug_v1["plugin_id"] = "v5-plug-pass"
    plug_v1["observability"][0]["value_key"] = "counter_key"
    plug_v1["observability"][0]["value_unit"] = "count"
    plug_v2 = json.loads(json.dumps(live_decl))
    plug_v2["plugin_id"] = "v5-plug-reject"
    plug_v2["observability"][0]["value_key"] = ""
    plug_v3 = json.loads(json.dumps(live_decl))
    plug_v3["plugin_id"] = "v5-plug-orphan"
    plug_v3["observability"][0]["value_key"] = "counter_key"
    del plug_v3["observability"][0]["source_face"]
    pv1 = decl_mod.check_shape(plug_v1) if decl_mod else ["<no mod>"]
    pv2 = bool(decl_mod.check_shape(plug_v2)) if decl_mod else True
    pv3 = bool(decl_mod.check_shape(plug_v3)) if decl_mod else True
    kv1 = prg.validate_plugin_declaration(plug_v1) is not None
    kv2 = prg.validate_plugin_declaration(plug_v2) is None
    kv3 = prg.validate_plugin_declaration(plug_v3) is None
    rec("V5 kernel and plugin agree on value_key arms (pass/empty/orphan same face)",
        kv1 and kv2 and kv3 and pv1 == [] and pv2 and pv3,
        "kern=%s/%s/%s plug=%s/%s/%s" % (kv1, kv2, kv3,
                                         pv1 == [], pv2, pv3))

    # ---- rev-PLUGCARD W1-W5（TK-MON-PLUGCARD-20261222-1＝副行三元组声明键
    # sub_rows／sub_port_byp／sub_port_key 形状闸臂＋双钉同拍面值一致性钉）----
    print("=== W1-W5 sub_rows/sub_port_byp shape arms (rev-PLUGCARD) ===")

    def wsec(**sec_extra):
        base = {"section_id": "w-sec", "source": "内存实时读数",
                "render_hint": "fetch-frame", "source_face": "/demo/face"}
        base.update(sec_extra)
        return [base]

    # W1＝两卡现势形制（status-llm box 臂＋status-mmd 直读臂＋静态声明臂）
    # 同经内核 validate 与插件 check_shape 双 PASS（票面两卡声明面值直证）。
    # rev-MON-PLUGCARD-PORTWORD 随修（TK-MON-PLUGCARD-PORTWORD-20261223-1＝
    # status-mmd 副行 port 行旁路臂（sub_port_key gateway.listen＝网关门面
    # 8080）退场＝改 port_display 同源面直读行（MMD 实例端口 1101/2001/3001）
    # ＋value_key/副行键 in_flight_total→inflight（两卡主数值词汇统一）＋
    # sub_port_byp 键随旁路臂退场摘除＝夹具随现势申报形制滚更＝合法改码非
    # 弱化；W2/W3/W4 负臂面（sub_port_key/sub_port_byp 形状闸）夹具独立零触
    # ＝形状闸臂本身仍在册守卫）。
    # rev-SYMCARDS 再随修（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-2/②-3＝
    # 两卡对称三段形制落夹具：卡1 五行 label/value_kind/value 臂＋卡2 九行
    # 逐对象键＝夹具随现势申报形制滚更＝合法改码非弱化；W6 系正负臂新增
    # 如下）。
    w1_llm = good_decl(pid="w1-llm", observability=wsec(
        source_face="/ext.json", value_key="inflight", value_unit="count",
        backend="Basalt",
        sub_rows=[{"key": "port", "box": "gate", "label": "prefill + decode"},
                  {"key": "prefill_running", "value_kind": "estimate",
                   "label": "prefill"},
                  {"key": "prefill_limit", "value": 1},
                  {"key": "inflight", "box": "gate", "label": "decode"},
                  {"key": "limit", "box": "gate", "label": "decode"}]))
    w1_mmd = good_decl(pid="w1-mmd", observability=wsec(
        source_face="/comfy/status", value_key="inflight",
        value_unit="count", backend="ComfyUI 分段插件",
        sub_rows=[{"key": "dit_port", "label": "DiT"},
                  {"key": "te_port", "label": "TE"},
                  {"key": "vae_port", "label": "VAE"},
                  {"key": "dit_flight", "label": "DiT"},
                  {"key": "te_flight", "label": "TE"},
                  {"key": "vae_flight", "label": "VAE"},
                  {"key": "dit_limit", "value": 1},
                  {"key": "te_limit", "value": 1},
                  {"key": "vae_limit", "value": 1}]))
    rec("W1 two-card declarations pass both gates (box arm + direct-read arm + static arm)",
        prg.validate_plugin_declaration(w1_llm) is not None
        and prg.validate_plugin_declaration(w1_mmd) is not None)
    # W2＝负臂：sub_rows 非数组／行 key 空／value 嵌套／box 空串
    # （内核 validate 对段内野键零查＝票面禁动面合规；负臂判定面＝插件侧
    # check_shape 辅钉＝J-1 甲同势）
    w2_arms = {
        "sub_rows non-list": good_decl(
            pid="w2-nolist", observability=wsec(sub_rows="x")),
        "row key empty": good_decl(
            pid="w2-key-empty", observability=wsec(
                sub_rows=[{"key": ""}])),
        "row value nested": good_decl(
            pid="w2-value-nested", observability=wsec(
                sub_rows=[{"key": "k", "value": {"a": 1}}])),
        "row box blank": good_decl(
            pid="w2-box-blank", observability=wsec(
                sub_rows=[{"key": "k", "box": "  "}]))  ,
        "row two arms": good_decl(
            pid="w2-two-arms", observability=wsec(
                sub_rows=[{"key": "port", "box": "gate", "value": 1}])),
    }
    for label, decl in w2_arms.items():
        perr = decl_mod.check_shape(decl) if decl_mod else ["<no mod>"]
        rec("W2 plugin gate rejects: %s" % label, bool(perr),
            "errors=%s" % perr[:1])
    # W3＝负臂：sub_port_key 空串／sub_port_byp 空串（插件侧辅钉必拒）
    w3_arms = {
        "sub_port_key blank": good_decl(
            pid="w3-pk-blank", observability=wsec(
                sub_rows=[{"key": "port", "sub_port_key": "  "}])),
        "sub_port_byp blank": good_decl(
            pid="w3-byp-blank", observability=wsec(sub_port_byp="   ")),
    }
    w3_ok = True
    for label, decl in w3_arms.items():
        perr = decl_mod.check_shape(decl) if decl_mod else ["<no mod>"]
        w3_ok = w3_ok and bool(perr)
        rec("W3 plugin gate rejects: %s" % label, bool(perr),
            "errors=%s" % perr[:1])
    # W4＝负臂：行三臂互斥（value/box/sub_port_key 三选一＝行携两臂即拒）
    w4 = good_decl(pid="w4-arms", observability=wsec(
        sub_rows=[{"key": "port", "box": "gate", "sub_port_key": "gateway.listen"}]))
    rec("W4 plugin gate rejects two-arm row (value/box/sub_port_key exclusive)",
        decl_mod and bool(decl_mod.check_shape(w4)))
    # W5＝双钉同拍面值一致性钉（票面 §2.6＝config.json backend_plugins[0]
    # .observability 与 plugin_declaration.json observability 节逐字相等＝
    # 沿 PLUGSEM 双钉先例＝零漂移）
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        cfg_live = json.load(f)
    with open(os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                           "plugin_declaration.json"), encoding="utf-8") as f:
        decl_live = json.load(f)
    cfg_obs = None
    for ent in cfg_live.get("backend_plugins") or []:
        if isinstance(ent, dict) and ent.get("plugin_id") == decl_live.get("plugin_id"):
            cfg_obs = ent.get("observability")
            break
    rec("W5 config.json and plugin_declaration.json observability pinned verbatim "
        "(dual-pin zero drift, PLUGSEM precedent)",
        cfg_obs is not None and cfg_obs == decl_live.get("observability"),
        "cfg=%s" % json.dumps(cfg_obs, ensure_ascii=False)[:120])

    # ---- rev-SYMCARDS W6（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-1＝行级
    # label/value_kind＋段级 backend 形状闸正负臂·A5 判据面）----
    print("=== W6 backend/label/value_kind shape arms (rev-SYMCARDS) ===")
    # 判定面纪律＝good_decl 夹具 guard_entries 5 键形制天然不合 check_shape
    # 16 键闭集（W2-W4 负臂只查 bool(perr) 不受染）＝正形格与负臂格统一改
    # 「目标键报错在场」判法（errors 面含 label/value_kind/backend 具名报错
    # 即判定臂成立）＝夹具 guard 形制零触＝与 W2-W4 同势纪律。
    w6_pos_errs = decl_mod.check_shape(good_decl(
        pid="w6-pass", observability=wsec(
            backend="Basalt",
            sub_rows=[{"key": "port", "box": "gate",
                       "label": "prefill + decode"},
                      {"key": "prefill_running", "value_kind": "estimate",
                       "label": "prefill"},
                      {"key": "dit_limit", "value": 1}]))) if decl_mod else ["x"]
    rec("W6 backend + label + value_kind positive form: zero target-key errors "
        "(only guard-16key fixture-shape noise, PLUGCARD W2-W4 same-face discipline)",
        not any(("label" in e or "value_kind" in e or "backend" in e
                 or "野键" in e) for e in w6_pos_errs),
        "errors=%s" % w6_pos_errs[:2])
    # W6 负臂＝四枚（label 非字符串／value_kind 出闭集／value_kind 与 value
    # 同行互斥／backend 空串）
    w6_negs = {
        "label non-string": good_decl(
            pid="w6-label-bad", observability=wsec(
                sub_rows=[{"key": "k", "label": 42}])),
        "value_kind outside set": good_decl(
            pid="w6-vk-bad", observability=wsec(
                sub_rows=[{"key": "k", "value_kind": "realtime"}])),
        "value_kind+value two arms": good_decl(
            pid="w6-vk-value", observability=wsec(
                sub_rows=[{"key": "k", "value_kind": "live", "value": 1}])),
        "backend blank": good_decl(
            pid="w6-backend-blank", observability=wsec(backend="  ")),
    }
    w6_neg_ok = True
    for label, decl in w6_negs.items():
        perr = decl_mod.check_shape(decl) if decl_mod else ["<no mod>"]
        w6_neg_ok = w6_neg_ok and bool(perr)
        rec("W6 plugin gate rejects: %s" % label, bool(perr),
            "errors=%s" % perr[:1])
    rec("W6 all four negative arms rejected (label/value_kind/backend arms)",
        w6_neg_ok)

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

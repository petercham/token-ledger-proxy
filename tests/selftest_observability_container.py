#!/usr/bin/env python3
r"""Observability container guard (TK-UNIGW-OBS-20261213-1 S-5).

In-process, no real service windows: never touches production 8080 / 43176 /
43177, never launches anything, temp config fixtures live in the system temp
dir only (scratch discipline: no repo writes outside the write set). Checks
(ticket §S-5):

  T1 assembly positive arm: two declarations (one section each) -> the
     assembled plugin_sections list equals the expected structure
     (plugin_id injected, meta keys carried, business fields passed through
     untouched);
  T2 cut-seam 4 container pin (G6): AST string constants of
     gateway/observability_container.py -- every key-shaped constant sits in
     the closed set {component names + opts flags + section meta keys +
     "observability" (contract §一 interface section name)}; the file must
     contain NO domain business field name from the named sample family
     (lane / token / inflight / queue / graph / seed). Second leg: COMPONENTS
     value set == 终裁甲 exactly (metric-card + opts sparkline/speed/
     split-value, multi-sparkline with no opts);
  T3 component enumeration drift pin: COMPONENTS <-> monitor.js literal
     anchors read side by side (metric-card class literal / st-metric__spark
     / o.speed / o.splitValue / drawMultiSpark), the S-3 render leg anchor
     `cardHtml(id, "plugin"` appears exactly once, and the S-4 note names
     both components (three-places-together presence);
  T4 cut-seam 1 pin (G7): AST scan of container AND monitor_ext string
     constants -- zero "jsonl" / "metering" / "ledger-metering" references;
     zero open(<ledger path>) calls; container itself: zero open() calls at
     all, every import root in stdlib + {plugin_registry}, zero banned roots
     (collector_proxy / keyauth / ledger_watchdog / monitor);
  T5 empty-array equivalence pin: with the S-2 leg disabled (module sim of
     the pre-ticket file) /ext.json keys = K0; with the leg live and ZERO
     declarations the keys = K0 + exactly one key "plugin_sections" == [] ;
     with one valid declaration the key set stays identical and the section
     arrives (fixture comparison, SAMPLER._sample() + answer());
  T6 collision dedup + fail-soft: same section_id across plugins -> the later
     one dropped with one attribution line; render_hint outside COMPONENTS ->
     section dropped with attribution; unreadable config -> [] with no raise
     (last-good family). Nothing ever raises.
  T7 attribution dedup (TK-UNIGW-OBSFIX-20261214-1 S-2.2, one cell / three
     beat-proofs): same bad config called twice -> first beat one attribution
     line, second beat zero (dedup); fix the section -> zero lines (vanished
     signatures auto-evicted); revert to the bad value -> the line comes back
     (transition re-arm). reset_state() also clears the container memory
     (attribute reach, plugin_registry._DECL_CACHE precedent).

Run:  python tests/selftest_observability_container.py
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
CONTAINER = os.path.join(ROOT, "gateway", "observability_container.py")
EXT = os.path.join(ROOT, "monitor", "monitor_ext.py")
JS = os.path.join(ROOT, "monitor", "monitor.js")
NOTE = os.path.join(ROOT, "data-defs", "render-hint-components.md")

sys.path.insert(0, os.path.join(ROOT, "gateway"))
import plugin_registry as prg                # noqa: E402  (REG product, consumed not rewritten)
import observability_container as oc         # noqa: E402

PASS, FAIL = [], []

# T2 closed set: component names + opts flags + section meta keys + the
# contract §一 interface section name (shape key the assembler must read =
# kernel vocabulary, NOT a domain field).
# rev-OBSFACE（TK-UNIGW-OBSFACE-20261215-1）＝闭集随滚两枚＝通用组件
# fetch-frame（opts 空子集）＋契约 v3 段元数据键 source_face＝内核词汇面
# 非域字段（七枚旧 hint 名不列＝域词汇零入＝K-6 镜像律）。
# rev-PLUGSEM（TK-MON-PLUGSEM-20261222-1）＝再随滚两枚段元数据键
# value_key／value_unit（fetch-frame 主数值位声明指针＝与前端 PLUGIN_META
# 同势＝内核只透传零解释）。
KEYISH_ALLOWED = {
    "metric-card", "multi-sparkline", "fetch-frame",
    "sparkline", "speed", "split-value",
    "plugin_id", "section_id", "render_hint", "source", "shape_policy_ref",
    "source_face", "value_key", "value_unit",
    "observability",
}
# 票面点名样例族（切缝④＝容器码面禁硬编码域业务字段名）
DOMAIN_FAMILY = ("lane", "token", "inflight", "queue", "graph", "seed")
KEYISH_RE = re.compile(r"[a-z0-9][a-z0-9_-]{1,31}\Z")


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-58s %s" % ("PASS" if ok else "FAIL", name, detail))


def reset_state():
    prg._DECL_CACHE = None
    prg._LAST_GOOD = None
    prg._LAST_BAD_MARK = None
    oc._ATTR_SEEN = set()      # OBSFIX S-2.1 随钉＝记忆面属性直触清集（O1 形制）


def str_constants(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    return [n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str)], tree


def good_decl(pid, sections, engine="totally-unknown-engine"):
    return {
        "plugin_id": pid,
        "domain": "llm",
        "engine": engine,
        "business_gate": {"route_prefixes": ["/v1/demo"], "method_scope": "透传"},
        "observability": sections,
        "metering": {"row_schema_id": "demo-row/v0"},
        "guard_entries": [
            {"name": pid + "-A", "port": 20997,
             "launch": {"cmd": ["<demo仓根>\\start_demo_A.bat"], "cwd": "<demo仓根>"},
             "model": engine},
        ],
        "env_profile_deps": [],
    }


def write_cfg(path, payload, stamp):
    with open(path, "w", encoding="utf-8") as f:
        if isinstance(payload, str):
            f.write(payload)
        else:
            json.dump(payload, f)
    os.utime(path, (stamp, stamp))


def load_monitor_ext():
    spec = importlib.util.spec_from_file_location("monitor_ext_self", EXT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sample_json(m):
    """Deterministic in-process /ext.json read (no GPU tick, no PDH subprocess).

    INTK-0082：disk 键＝_sample() 两拍状态机第二拍产物（首拍只种 prev 族不出键）。
    四连拍 k1−k0 / 回环断言若踩「首拍 vs 次拍」不对称＝psutil 在岗机必红。
    修向（QA E2 已验证）：被测拍前插一拍弃样暖机，并把 _prev_at 钉后退 1 秒＝
    被测拍 dt>0 确定性成立（在岗 disk 恒出／psutil 缺位该键恒不现＝两向机械不变）。
    """
    m.SAMPLER._gpu_at = 10 ** 12          # force the non-GPU branch: no nvidia-smi
    m.SAMPLER._clock = False              # no PDH subprocess (optional key absent both arms)
    m.SAMPLER._cpu_name = ""              # optional key absent (stable key set)
    with m._GATE_LOCK:
        m._GATE_STATE = None              # gate never pushed
    m.SAMPLER._sample()                   # 弃样暖机拍（种 prev 族·产物弃用）
    m.SAMPLER._prev_at = (m.SAMPLER._prev_at or 0.0) - 1.0  # dt>0 确定性钉
    m.SAMPLER._sample()
    body, _ctype = m.answer("/ext.json")
    return json.loads(body)


def main():
    tmp = tempfile.mkdtemp(prefix="obs-container-selftest-")
    cfg = os.path.join(tmp, "config.json")

    print("=== T1 assembly positive arm (two declarations, struct-equal) ===")
    sec_a = {"section_id": "s-alpha", "source": "内存实时读数",
             "render_hint": "metric-card", "shape_policy_ref": "demo-shape/v0",
             "depth": 3, "series": [1, 2, 3]}
    sec_b = {"section_id": "s-beta", "source": "内存实时读数",
             "render_hint": "multi-sparkline", "level": 7}
    write_cfg(cfg, {"backend_plugins": [
        good_decl("beta-obs", [sec_b]),       # written later, sorts later: order pin
        good_decl("alpha-obs", [sec_a]),
    ]}, 1700000101)
    reset_state()
    raised = None
    sections = []
    try:
        sections = oc.assemble_sections(cfg)
    except Exception as exc:
        raised = exc
    expected = [
        dict({"plugin_id": "alpha-obs"}, **sec_a),
        dict({"plugin_id": "beta-obs"}, **sec_b),
    ]
    rec("T1 assembly never raises", raised is None, repr(raised))
    rec("T1 plugin_sections struct-equal (meta + pass-through)",
        raised is None and sections == expected,
        "got=%s" % json.dumps(sections, ensure_ascii=False)[:150])

    # rev-OBSFACE 装配臂＝fetch-frame 组件在岗可装配＋source_face 随元数据族
    # 透传（入 out 不吞＝契约 v3 指针制＝容器零解释零解释性读取）
    print("=== T1b rev-OBSFACE fetch-frame assembly + source_face passthrough ===")
    sec_f = {"section_id": "f-frame", "source": "内存实时读数",
             "render_hint": "fetch-frame", "source_face": "/demo/face"}
    write_cfg(cfg, {"backend_plugins": [good_decl("gamma-obs", [sec_f])]},
              1700000111)
    reset_state()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        secs_f = oc.assemble_sections(cfg)
    rec("T1b fetch-frame section assembles (zero drop attribution)",
        len(secs_f) == 1 and secs_f[0]["section_id"] == "f-frame"
        and buf.getvalue() == "", "secs=%s lines=%r" % (len(secs_f), buf.getvalue()[:80]))
    rec("T1b source_face rides out as meta (passthrough, kernel zero interpretation)",
        len(secs_f) == 1 and secs_f[0].get("source_face") == "/demo/face",
        "out=%s" % json.dumps(secs_f[:1], ensure_ascii=False)[:120])
    rec("T1b SECTION_META_KEYS rolls source_face (parity with contract v3)",
        "source_face" in oc.SECTION_META_KEYS,
        "meta=%s" % list(oc.SECTION_META_KEYS))
    # rev-PLUGSEM＝两枚主数值位声明指针键随元数据族（与前端 PLUGIN_META 同势）
    sec_v = {"section_id": "f-value", "source": "内存实时读数",
             "render_hint": "fetch-frame", "source_face": "/demo/value",
             "value_key": "counter_key", "value_unit": "count"}
    write_cfg(cfg, {"backend_plugins": [good_decl("delta-obs", [sec_v])]},
              1700000112)
    reset_state()
    buf_v = io.StringIO()
    with contextlib.redirect_stdout(buf_v):
        secs_v = oc.assemble_sections(cfg)
    rec("T1c rev-PLUGSEM value_key/value_unit ride out as meta (zero interpretation)",
        len(secs_v) == 1 and secs_v[0].get("value_key") == "counter_key"
        and secs_v[0].get("value_unit") == "count" and buf_v.getvalue() == "",
        "out=%s lines=%r" % (json.dumps(secs_v[:1], ensure_ascii=False)[:140],
                             buf_v.getvalue()[:80]))
    rec("T1c SECTION_META_KEYS rolls value_key/value_unit (parity with monitor PLUGIN_META)",
        "value_key" in oc.SECTION_META_KEYS and "value_unit" in oc.SECTION_META_KEYS,
        "meta=%s" % list(oc.SECTION_META_KEYS))

    print("=== T2 cut-seam 4 container pin (G6, violation set must be empty) ===")
    c_consts, c_tree = str_constants(CONTAINER)
    keyish = {s for s in c_consts if KEYISH_RE.match(s)}
    outside = sorted(keyish - KEYISH_ALLOWED)
    rec("T2 key-shaped constants inside closed set (G6 empty)", not outside,
        "outside=%s over %d constants" % (outside, len(c_consts)))
    dom_hits = sorted({d for s in c_consts for d in DOMAIN_FAMILY if d in s.lower()})
    rec("T2 no domain business field names in container (named family)", not dom_hits,
        "hits=%s" % dom_hits)
    rec("T2 COMPONENTS == 终裁甲 name set + rev-OBSFACE fetch-frame",
        set(oc.COMPONENTS) == {"metric-card", "multi-sparkline", "fetch-frame"},
        "keys=%s" % sorted(oc.COMPONENTS))
    rec("T2 metric-card opts == {sparkline,speed,split-value} / multi+frame no opts",
        set(oc.COMPONENTS.get("metric-card", ())) == {"sparkline", "speed", "split-value"}
        and not oc.COMPONENTS.get("multi-sparkline")
        and "fetch-frame" in oc.COMPONENTS and not oc.COMPONENTS.get("fetch-frame"),
        "opts=%s" % {k: sorted(v) for k, v in oc.COMPONENTS.items()})
    # rev-OBSFACE 负锁＝七枚旧 hint 名零入枚举（域词汇零入内核词汇面＝K-6 镜像律）
    OLD_HINTS = ("ports_table", "capability_cards", "unified_ports_table",
                 "hosts_table", "lanes_panel", "report_rows", "event_stream")
    hint_hits = sorted(h for h in OLD_HINTS if h in oc.COMPONENTS)
    rec("T2 old seven domain hints stay OUT of COMPONENTS (rev-OBSFACE)",
        not hint_hits, "hits=%s" % hint_hits)

    print("=== T3 component enumeration drift pin (code vs monitor.js literals) ===")
    js = open(JS, encoding="utf-8").read()
    anchors = {
        "metric-card": 'class="st-card metric-card"' in js,
        "sparkline": "st-metric__spark" in js,
        "speed": "o.speed" in js,
        "split-value": "o.splitValue" in js,
        "multi-sparkline": "function drawMultiSpark" in js,
        # rev-OBSFACE＝fetch-frame 组件的前端字面锚＝渲染腿按组件词汇分支
        "fetch-frame": 'sec.render_hint === "fetch-frame"' in js,
    }
    drift = sorted(k for k, ok in anchors.items() if not ok)
    rec("T3 every COMPONENTS name/opts has its JS literal anchor", not drift,
        "missing=%s" % drift)
    rec("T3 S-3 render leg present exactly once (cardHtml plugin section)",
        js.count('cardHtml(id, "plugin"') == 1 and "renderPlugins(ext)" in js,
        "n=%d" % js.count('cardHtml(id, "plugin"'))
    rec("T3 S-4 note present and names both components (three places)",
        os.path.isfile(NOTE)
        and "metric-card" in open(NOTE, encoding="utf-8").read()
        and "multi-sparkline" in open(NOTE, encoding="utf-8").read())

    print("=== T4 cut-seam 1 pin (G7, zero ledger read-out references) ===")
    e_consts, e_tree = str_constants(EXT)
    seam_hits = {}
    for label, consts in (("container", c_consts), ("monitor_ext", e_consts)):
        hits = sorted({tok for s in consts for tok in ("jsonl", "metering")
                       if tok in s.lower()})
        seam_hits[label] = hits
    rec("T4 zero jsonl/metering string references in both files (G7 empty)",
        not seam_hits["container"] and not seam_hits["monitor_ext"],
        "hits=%s" % seam_hits)

    def open_calls(tree):
        out = []
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) \
                    and n.func.id == "open":
                for a in n.args:
                    if isinstance(a, ast.Constant) and isinstance(a.value, str):
                        out.append(a.value)
        return out

    led_open = [p for p in open_calls(c_tree) + open_calls(e_tree)
                if "ledger" in p.lower() or ".jsonl" in p.lower()]
    rec("T4 zero open(<ledger path>) in both files", not led_open, "paths=%s" % led_open)
    rec("T4 container has zero open() calls at all (read-out lives in REG only)",
        not open_calls(c_tree) and not any(
            isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and n.func.attr in ("read_bytes", "read_text") for n in ast.walk(c_tree)))
    roots = set()
    for n in ast.walk(c_tree):
        if isinstance(n, ast.Import):
            roots.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module:
            roots.add(n.module.split(".")[0])
    outside_imp = sorted(r for r in roots
                         if r not in sys.stdlib_module_names and r != "plugin_registry")
    rec("T4 container import roots subseteq stdlib + {plugin_registry}",
        not outside_imp, "outside=%s" % outside_imp)
    banned = {"collector_proxy", "keyauth", "ledger_watchdog", "monitor", "monitor_ext"}
    rec("T4 zero banned imports (AST names only)", not (roots & banned),
        "hits=%s" % sorted(roots & banned))

    print("=== T5 empty-array equivalence pin (fixture comparison on /ext.json) ===")
    m = load_monitor_ext()
    orig_default = prg.DEFAULT_CONFIG_PATH
    prg.DEFAULT_CONFIG_PATH = cfg
    raised = None
    try:
        write_cfg(cfg, {"name": "no-plugins-key-at-all"}, 1700000201)
        reset_state()
        real_leg = m._obs_container
        m._obs_container = None                  # module sim of the pre-ticket file
        snap0 = sample_json(m)
        m._obs_container = real_leg
        snap1 = sample_json(m)                   # leg live, ZERO declarations
        write_cfg(cfg, {"backend_plugins": [good_decl("alpha-obs", [sec_a])]}, 1700000202)
        snap2 = sample_json(m)                   # one valid declaration arrives
        m._obs_container = None
        snap3 = sample_json(m)
        m._obs_container = real_leg
    except Exception as exc:
        raised = exc
    prg.DEFAULT_CONFIG_PATH = orig_default
    rec("T5 /ext.json read path never raises", raised is None, repr(raised))
    if raised is None:
        k0, k1 = set(snap0), set(snap1)
        rec("T5 no declarations: keys = pre-ticket keys + exactly one plugin_sections: []",
            k1 - k0 == {"plugin_sections"} and snap1["plugin_sections"] == [],
            "extra=%s" % sorted(k1 - k0))
        rec("T5 one declaration: key set unchanged, section arrives",
            set(snap2) == k1 and len(snap2["plugin_sections"]) == 1
            and snap2["plugin_sections"][0]["section_id"] == "s-alpha",
            "keys_eq=%s n=%s" % (set(snap2) == k1, len(snap2.get("plugin_sections", []))))
        rec("T5 leg disabled restores byte-identical key set (fail-soft round trip)",
            set(snap3) == k0 and "plugin_sections" not in snap3)

    print("=== T6 collision dedup + fail-soft (never raises) ===")
    dup_a = good_decl("aaa-plug", [{"section_id": "dup-sec", "source": "内存实时读数",
                                    "render_hint": "metric-card"}])
    dup_b = good_decl("bbb-plug", [{"section_id": "dup-sec", "source": "内存实时读数",
                                    "render_hint": "multi-sparkline"}])
    write_cfg(cfg, {"backend_plugins": [dup_b, dup_a]}, 1700000301)
    reset_state()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        secs = oc.assemble_sections(cfg)
    out = buf.getvalue()
    rec("T6 section_id collision: earlier kept, later dropped + attribution line",
        [s["plugin_id"] for s in secs] == ["aaa-plug"] and "collides" in out,
        "secs=%s" % [s["plugin_id"] for s in secs])
    bad_hint = good_decl("ccc-plug", [{"section_id": "off-face", "source": "内存实时读数",
                                       "render_hint": "state-card"}])
    write_cfg(cfg, {"backend_plugins": [bad_hint]}, 1700000302)
    reset_state()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        secs = oc.assemble_sections(cfg)
    out = buf.getvalue()
    rec("T6 render_hint outside COMPONENTS: section dropped + attribution",
        secs == [] and "outside kernel" in out, out.strip()[:110])
    raised = None
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            secs = oc.assemble_sections(os.path.join(tmp, "missing-config.json"))
    except Exception as exc:
        raised = exc
    rec("T6 unreadable source: [] + attribution, never raises",
        raised is None and secs == []
        and ("keeping last-good" in buf.getvalue() or "zero sections" in buf.getvalue()),
        repr(raised) if raised else buf.getvalue().strip()[:110])

    print("=== T7 attribution dedup (OBSFIX S-2.2 three beat-proofs, one cell) ===")

    def assemble_lines(path):
        cap = io.StringIO()
        with contextlib.redirect_stdout(cap):
            got = oc.assemble_sections(path)
        return got, [l for l in cap.getvalue().splitlines()
                     if l.startswith("[obs-container]")]

    dd_bad = good_decl("ddd-plug", [{"section_id": "dd-sec", "source": "内存实时读数",
                                     "render_hint": "state-card"}])
    dd_fixed = good_decl("ddd-plug", [{"section_id": "dd-sec", "source": "内存实时读数",
                                       "render_hint": "metric-card"}])
    # O2 discipline: reset_state() only before beat 1 — never between beats.
    write_cfg(cfg, {"backend_plugins": [dd_bad]}, 1700000401)
    reset_state()
    _, lines1 = assemble_lines(cfg)         # beat 1: first sighting -> one line
    _, lines2 = assemble_lines(cfg)         # beat 2: same signature -> zero lines
    write_cfg(cfg, {"backend_plugins": [dd_fixed]}, 1700000402)
    secs3, lines3 = assemble_lines(cfg)     # beat 3: fixed -> zero (auto-evicted)
    write_cfg(cfg, {"backend_plugins": [dd_bad]}, 1700000403)
    _, lines4 = assemble_lines(cfg)         # beat 4: re-arm -> line comes back
    rec("T7 dedup transition: first 1 / repeat 0 / fixed 0 / re-arm 1",
        len(lines1) == 1 and lines2 == [] and lines3 == []
        and len(lines4) == 1 and lines4[0] == lines1[0]
        and len(secs3) == 1 and secs3[0]["section_id"] == "dd-sec",
        "n1=%d n2=%d n3=%d n4=%d" % (len(lines1), len(lines2),
                                     len(lines3), len(lines4)))

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

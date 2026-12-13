#!/usr/bin/env python3
r"""Environment fact-profile guard (TK-UNIGW-ENVFACT-20261213-1 S-4·免真机).

In-process fixture arms only: never calls real nvidia-smi / powershell /
psutil (every probe leg is replaced by a module-global fixture before any
profile call; scratch discipline: zero repo writes, temp fixtures only in
the system temp dir). Checks (ticket §S-4):

  T1 two registers live + zero merge: full_profile()/avail_profile() both
     callable, the two top-level key roots intersect in nothing (G7), and
     each register's keys read side by side against the S-3 key roster
     (data-defs/env-profile-keys.md) — drift = red (three-places-together:
     S-2 code + S-3 roster + S-4 guard);
  T2 zero-policy pin (G6): AST scan of S-1/S-2 string constants AND defined
     function names — the named policy-word set
     {suggest, recommend, advise, limit, tier, weight, highvram, headroom,
     surge, max_inflight} must not appear (substring, case-insensitive);
     the profile product carries no decision field;
  T3 fingerprint drift degrades, never blocks: fixture flips the RAM total
     reading -> `drifts` non-empty, all other profile keys still produced,
     zero raise (F-4 last-good family);
  T4 read failure never guesses: psutil-missing / probe-failure fixtures ->
     keys simply absent (no zero-fill, no default-fill);
  T5 key roster presence pin: S-3 file exists + the contract carries
     `env_profile_deps` >= 1 + the roster carries both section headings
     「全量」 and 「可用量」 >= 1 each;
  T6 随册建议腿（QA 票前复核在册＝ENVFACT 射程内落点）: monitor.js
     PLUGIN_META literal <-> observability_container.py SECTION_META_KEYS
     tuple — the dual mirror drift pin (one added drift nail).

Run:  python tests/selftest_env_profile.py
"""
import ast
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> repo root
PROBE = os.path.join(ROOT, "gateway", "env_probe.py")
PROFILE = os.path.join(ROOT, "gateway", "env_profile.py")
ROSTER = os.path.join(ROOT, "data-defs", "env-profile-keys.md")
CONTRACT = os.path.join(ROOT, "docs", "backend-plugin-contract.md")
OBS = os.path.join(ROOT, "gateway", "observability_container.py")
JS = os.path.join(ROOT, "monitor", "monitor.js")

sys.path.insert(0, os.path.join(ROOT, "gateway"))
import env_profile as ep        # noqa: E402  (S-2 product under guard)

PASS, FAIL = [], []

POLICY_WORDS = ("suggest", "recommend", "advise", "limit", "tier", "weight",
                "highvram", "headroom", "surge", "max_inflight")


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-58s %s" % ("PASS" if ok else "FAIL", name, detail))


def str_and_func_names(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    consts = [n.value for n in ast.walk(tree)
              if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    names = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            names.append(n.name)
        elif isinstance(n, ast.Name):
            names.append(n.id)
        elif isinstance(n, ast.Attribute):
            names.append(n.attr)
    return consts, names


def roster_section_keys(section_marker):
    """键名册一节＝「## 」标题含 marker 的节内，表格首列反引号键名的集合."""
    text = open(ROSTER, encoding="utf-8").read()
    lines, capture = [], False
    for ln in text.splitlines():
        if ln.startswith("## "):
            capture = section_marker in ln
            continue
        if capture:
            lines.append(ln)
    keys = []
    for ln in lines:
        if ln.strip().startswith("|"):
            first = ln.split("|")[1] if "|" in ln else ""
            m = re.match(r"\s*`([^`]+)`", first)
            if m:
                keys.append(m.group(1))
    return keys


GPU_FIX = [
    {"index": 0, "name": "Fix GPU A", "mode": "TCC", "mem_total_mib": 24576.0,
     "mem_used_mib": 4096.0, "uuid": "GPU-fixture-aaaa"},
    {"index": 3, "name": "Fix GPU B", "mode": "WDDM", "mem_total_mib": 8192.0,
     "mem_used_mib": 100.0, "uuid": "GPU-fixture-bbbb"},
]
DISK_FIX = ([
    {"number": 0, "label": "Disk 0 · NVMe SSD", "bus": "NVME", "media": "SSD",
     "model": "FixSSD", "size": 10 ** 12, "drives": "C:"},
    {"number": 1, "label": "Disk 1 · SATA HDD", "bus": "SATA", "media": "HDD",
     "model": "FixHDD", "size": 4 * 10 ** 12, "drives": "D:"},
], {"c:": 0, "d:": 1})


def legs_live(ram_total=32 * 1024 ** 3):
    ep.read_cpu_name = lambda: "Fixture CPU Model X"
    ep.read_ram = lambda: {"total": ram_total, "used": 8 * 1024 ** 3,
                           "available": 24 * 1024 ** 3}
    ep.read_gpus = lambda *a, **k: [dict(g) for g in GPU_FIX]
    ep.read_disks = lambda: ([dict(d) for d in DISK_FIX[0]], dict(DISK_FIX[1]))
    ep.read_disk_io = lambda *a, **k: {"read_mb_s": 120.0, "write_mb_s": 45.0}


def main():
    print("=== T1 two registers live + zero merge + roster side-by-side (G7) ===")
    legs_live()
    full = ep.full_profile()
    avail = ep.avail_profile()
    rec("T1 full_profile()/avail_profile() both callable and dict-shaped",
        isinstance(full, dict) and isinstance(avail, dict))
    inter = sorted(ep.FULL_KEYS & ep.AVAIL_KEYS)
    rec("T1 two top-level key roots: intersection empty (no-merge, G7 empty)",
        not inter, "inter=%s" % inter)
    rec("T1 register key sets == declared roots (no third key root)",
        set(full) <= ep.FULL_KEYS and set(avail) <= ep.AVAIL_KEYS,
        "full=%s avail=%s" % (sorted(full), sorted(avail)))
    roster_full = set(roster_section_keys("全量"))
    roster_avail = set(roster_section_keys("可用量"))
    rec("T1 full register keys == roster §全量 section keys (drift = red)",
        ep.FULL_KEYS == roster_full,
        "code-only=%s roster-only=%s" % (sorted(ep.FULL_KEYS - roster_full),
                                          sorted(roster_full - ep.FULL_KEYS)))
    rec("T1 avail register keys == roster §可用量 section keys (drift = red)",
        ep.AVAIL_KEYS == roster_avail,
        "code-only=%s roster-only=%s" % (sorted(ep.AVAIL_KEYS - roster_avail),
                                          sorted(roster_avail - ep.AVAIL_KEYS)))
    rec("T1 positive arm facts present (uuid identity / media / fingerprint)",
        [c["uuid"] for c in full.get("gpu_cards", [])] == ["GPU-fixture-aaaa", "GPU-fixture-bbbb"]
        and "index" not in (full.get("gpu_cards") or [{}])[0]
        and {d["media"] for d in full.get("disk_inventory", [])} == {"SSD", "HDD"}
        and full.get("machine_fingerprint", {}).get("ram_total_bytes") == 32 * 1024 ** 3
        and avail.get("ram_available_bytes") == 24 * 1024 ** 3
        and [r["mem_available_mib"] for r in avail.get("gpu_mem_available_mib", [])]
            == [20480.0, 8092.0])

    print("=== T2 zero-policy pin (G6, violation set must be empty) ===")
    violations = []
    for label, path in (("env_probe", PROBE), ("env_profile", PROFILE)):
        consts, names = str_and_func_names(path)
        for src, toks in (("str", consts), ("name", names)):
            for tok in toks:
                low = tok.lower()
                for w in POLICY_WORDS:
                    if w in low:
                        violations.append("%s/%s:%s~%s" % (label, src, w, tok[:40]))
    rec("T2 no policy word in S-1/S-2 constants or names (G6 empty)",
        not violations, "violations=%s" % violations[:6])
    rec("T2 profile product carries no decision field",
        all(k in ep.FULL_KEYS for k in full) and all(k in ep.AVAIL_KEYS for k in avail),
        "full=%s" % sorted(full))

    print("=== T3 fingerprint drift degrades, never blocks (F-4 family) ===")
    legs_live(ram_total=32 * 1024 ** 3)
    baseline = {"cpu_model": "Fixture CPU Model X",
                "gpu_uuids": ["GPU-fixture-aaaa", "GPU-fixture-bbbb"],
                "ram_total_bytes": 64 * 1024 ** 3}          # fixture flips RAM total
    raised = None
    try:
        drifted = ep.full_profile(baseline=baseline)
    except Exception as exc:
        raised = exc
    rec("T3 drift arm never raises", raised is None, repr(raised))
    rec("T3 drifts section non-empty on flipped RAM total",
        raised is None and len(drifted.get("drifts", [])) == 1
        and "ram_total_bytes" in drifted["drifts"][0],
        "drifts=%s" % drifted.get("drifts"))
    rec("T3 rest of the profile still produced next to the drift",
        raised is None and drifted.get("cpu_model") == "Fixture CPU Model X"
        and len(drifted.get("gpu_cards", [])) == 2
        and drifted.get("ram_total_bytes") == 32 * 1024 ** 3
        and "machine_fingerprint" in drifted)

    print("=== T4 read failure never guesses (keys absent, no zero/default) ===")
    ep.read_cpu_name = lambda: ""                 # probe failure -> "" (cpu_name law)
    ep.read_ram = lambda: None                    # psutil missing -> None (E1 law)
    ep.read_gpus = lambda *a, **k: []             # driver missing -> []
    ep.read_disks = lambda: ([], {})              # inventory failure -> empty
    ep.read_disk_io = lambda *a, **k: None        # io read failure -> None
    f0 = ep.full_profile()
    a0 = ep.avail_profile()
    rec("T4 full register: failed reads -> keys absent (no zero/default fill)",
        f0 == {}, "got=%s" % f0)
    rec("T4 avail register: failed reads -> keys absent (no zero fill)",
        a0 == {}, "got=%s" % a0)

    print("=== T5 key roster presence pin ===")
    roster_text = open(ROSTER, encoding="utf-8").read() if os.path.isfile(ROSTER) else ""
    contract_text = open(CONTRACT, encoding="utf-8").read() if os.path.isfile(CONTRACT) else ""
    rec("T5 S-3 roster file present", bool(roster_text))
    rec("T5 contract mentions env_profile_deps (>=1, zero contract change)",
        contract_text.count("env_profile_deps") >= 1,
        "n=%d" % contract_text.count("env_profile_deps"))
    heads = [ln for ln in roster_text.splitlines() if ln.startswith("## ")]
    rec("T5 roster carries both section headings (全量 / 可用量)",
        sum(1 for h in heads if "全量" in h) >= 1 and sum(1 for h in heads if "可用量" in h) >= 1,
        "heads=%s" % heads)

    print("=== T6 随册建议腿：PLUGIN_META <-> SECTION_META_KEYS drift pin ===")
    js_src = open(JS, encoding="utf-8").read() if os.path.isfile(JS) else ""
    m_js = re.search(r"const PLUGIN_META = \[([^\]]*)\]", js_src)
    js_keys = re.findall(r'"([^"]+)"', m_js.group(1)) if m_js else None
    tree = ast.parse(open(OBS, encoding="utf-8").read())
    smk = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "SECTION_META_KEYS" for t in node.targets):
            smk = [e.value for e in node.value.elts]
    rec("T6 monitor.js PLUGIN_META == SECTION_META_KEYS (dual mirror, order incl.)",
        js_keys is not None and smk is not None and js_keys == smk,
        "js=%s py=%s" % (js_keys, smk))

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

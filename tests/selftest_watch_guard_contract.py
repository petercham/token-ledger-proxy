#!/usr/bin/env python3
r"""Contract guard for the watch-guard/v0 contract (TK-UNIGW-WATCH-20261213-1 S-3).

In-process, no real service windows: never touches production 8080 / 43176 /
43177 and never launches anything. Five checks (ticket §S-3):

  T1 every config.json.example guard_services sample passes
     _validate_guard_item (importlib-loaded watchdog) -> not None + closed
     key set (drift in the code-side closed set = red);
  T2 three-condition static pins: named script element of launch.cmd is an
     absolute path shape (drive-letter or UNC head); missing launch ->
     entry dropped, never raises ("可拉" negative arm);
  T3 enabled hot-read semantics: temp config enabled=0 -> read_guard_services
     returns enabled False, flip to 1 -> True, other keys untouched;
  T4 zero-import-of-gateway static pin via AST: every import node in
     gateway/ledger_watchdog.py sits in stdlib ∪ {paths}. Second leg judges
     gateway-module names from AST module names ONLY — grepping the file for
     e.g. "collector_proxy" is forbidden (its comments contain that string
     nine times = guaranteed false red, 随修注 O2).
  T5 contract document presence pin: one of docs/watch-guard-contract.md
     (final location) or .collab/drafts/watch-guard-contract.md (draft
     position, host 转正代写 runs after this commit) exists, and the three
     key sections (负清单 / 锁律 / 变更纪律) each appear in it.

Run:  python tests/selftest_watch_guard_contract.py
"""
import ast
import importlib.util
import json
import os
import re
import sys

# Resolve from this file: works unchanged on Windows / Linux / macOS.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> repo root
WD_SCRIPT = os.path.join(ROOT, "gateway", "ledger_watchdog.py")
EXAMPLE = os.path.join(ROOT, "config.json.example")
# T5 dual-candidate pin: 转正时序＝主理后行（随修注① Y1）, so either location
# satisfies the presence pin; grep-style section counts run against whichever
# is present.
CONTRACT_CANDIDATES = [
    os.path.join(ROOT, "docs", "watch-guard-contract.md"),
    os.path.join(ROOT, ".collab", "drafts", "watch-guard-contract.md"),
]
PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-56s %s" % ("PASS" if ok else "FAIL", name, detail))


def load_watchdog():
    spec = importlib.util.spec_from_file_location("wd", WD_SCRIPT)
    wd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wd)
    return wd


# Closed key set as returned by _validate_guard_item on the ANCHOR face
# (cc342d7, 现读 :299-341). Code-side drift = this assertion goes red,
# which is exactly the ticket §S-3 T1 intent (三处一体 change discipline).
# 16->17 键注源滚更＝OPS-1215-WINLESS-RETRO §⑤ 裁决（甲案扩键进闭集＝
# windowless＝条目级载体形制事实＝缺省 0 现势零变＝三处一体之测试断言面；
# 文档照录行同票随滚＝docs/watch-guard-contract.md §2）.
# 17->19 键注源滚更＝TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1：mem_pressure_*
# ＝条目级内存巡检附挂面（缺省继承/缺省 alarm，破值只关内存腿不丢条目，
# 三处一体之测试断言面随扩目滚正）。
GUARD_ITEM_KEYS = {
    "name", "port", "cmd", "cwd", "grace_s", "cooldown_s", "wait_for",
    "stabilize_s", "wait_timeout_s", "dep_timeout_action", "family",
    "watch_url", "enabled", "use", "role", "model", "windowless",
    "mem_pressure_enabled", "mem_pressure_action",
}

ABS_SHAPE = re.compile(r"^(?:[A-Za-z]:[\\/]|\\\\)")


def main():
    import tempfile  # T3 temp config only; scratch discipline: no repo writes

    wd = load_watchdog()
    with open(EXAMPLE, encoding="utf-8-sig") as f:
        example = json.load(f)
    samples = example.get("guard_services") or []

    print("=== T1 example samples pass _validate_guard_item ===")
    rec("example has >=3 guard_services entries", len(samples) >= 3,
        "n=%d" % len(samples))
    for item in samples:
        ent = wd._validate_guard_item(item, ROOT)
        rec("T1 sample [%s] validates non-None" % item.get("name"),
            ent is not None)
        rec("T1 sample [%s] closed key set" % item.get("name"),
            ent is not None and set(ent.keys()) == GUARD_ITEM_KEYS,
            "" if ent is None else
            ("drift: +%s -%s" % (sorted(set(ent) - GUARD_ITEM_KEYS),
                                 sorted(GUARD_ITEM_KEYS - set(ent)))))
    names = {i.get("name") for i in samples}
    rec("T1 gate-comfy-split facade sample present",
        "gate-comfy-split" in names, str(sorted(names)))
    rec("T1 every sample explicitly enabled: 0 (随修注 O4)",
        all(i.get("enabled") == 0 for i in samples) and bool(samples))

    print("=== T2 three-condition static pins ===")
    # "可拉" positive arm: the carrier element (cmd[0]) must be absolute-shape
    # (drive letter / UNC head), and the named launch script must be ANCHORED:
    # either absolute-shape (production config face) or an explicit
    # placeholder-root form `<...>\<name>.bat` (example face per §S-2: the
    # distributed example must never carry a single-machine absolute path).
    # Bare relative paths fail either way.
    PH_SHAPE = re.compile(r"^<[^>]+>[\\/]")
    ok_all, bad = True, ""
    for item in samples:
        cmd = (item.get("launch") or {}).get("cmd") or []
        if not (cmd and ABS_SHAPE.match(cmd[0])):
            ok_all, bad = False, "carrier %r" % (cmd[:1],)
            break
        tgt = next((t for t in cmd[1:] if not ABS_SHAPE.match(t)
                    and t.strip("/").lower() != "c"), "")
        if not ((ABS_SHAPE.match(tgt) or PH_SHAPE.match(tgt))
                and tgt.lower().endswith(".bat")):
            ok_all, bad = False, "script element %r" % tgt
            break
    rec("T2 launch.cmd carrier+named script anchored-absolute shape", ok_all, bad)
    dropped = wd._validate_guard_item({"name": "no-launch", "port": 8188}, ROOT)
    rec("T2 missing launch -> entry dropped, no raise", dropped is None)
    dropped2 = wd._validate_guard_item(
        {"name": "empty-cmd", "port": 8188, "launch": {"cmd": []}}, ROOT)
    rec("T2 empty cmd -> entry dropped, no raise", dropped2 is None)

    print("=== T3 enabled hot-read semantics (temp config) ===")
    tmp = tempfile.mkdtemp(prefix="wg-contract-selftest-")
    cfg = os.path.join(tmp, "config.json")
    base_entry = dict(samples[0]) if samples else {
        "name": "probe", "port": 8188,
        "launch": {"cmd": ["C:\\Windows\\System32\\cmd.exe", "/c", "x.bat"]}}
    with open(cfg, "w", encoding="utf-8") as f:
        json.dump({"guard_services": [dict(base_entry, enabled=0)]}, f)
    got = wd.read_guard_services(cfg)
    off_ok = len(got) == 1 and got[0]["enabled"] is False
    rec("T3 enabled=0 -> read_guard_services enabled False", off_ok,
        str([g["enabled"] for g in got]))
    with open(cfg, "w", encoding="utf-8") as f:
        json.dump({"guard_services": [dict(base_entry, enabled=1)]}, f)
    got = wd.read_guard_services(cfg)
    on_ok = len(got) == 1 and got[0]["enabled"] is True
    rec("T3 enabled=1 -> read_guard_services enabled True", on_ok,
        str([g["enabled"] for g in got]))
    other_untouched = off_ok and on_ok and all(
        (g["name"], g["port"], tuple(g["cmd"])) ==
        (base_entry["name"], base_entry["port"], tuple(base_entry["launch"]["cmd"]))
        for g in got)
    rec("T3 other keys untouched across the flip", other_untouched)

    print("=== T4 zero-import-of-gateway AST pin ===")
    tree = ast.parse(open(WD_SCRIPT, encoding="utf-8").read())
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
    # O2 hard discipline: judge gateway module names from AST module names
    # only — never grep the file text (comments mention these names).
    GATEWAY_MODULES = {"collector_proxy", "keyauth", "switch_proxy"}
    hits = sorted(roots & GATEWAY_MODULES)
    rec("T4 no gateway-module import (AST names only)", not hits,
        "hits=%s" % hits)
    # 18->20 随修注 TK-MAINT-WATCHDOG-MEMPRESSURE-20261224-1：stdlib ctypes
    # 顶层导入 +1（原生内存探针），mem_pressure_action 内函数级 urllib 导入
    # +1（/free 广播，沿 fetch_watchlist 函数级导入先例）；std lib ∪ {paths}
    # 集合判据不动。
    rec("T4 import-node count == 20 (mem-pressure leg roll)",
        len(nodes) == 20, "count=%d" % len(nodes))

    print("=== T5 contract document presence pin (dual candidate) ===")
    path = next((p for p in CONTRACT_CANDIDATES if os.path.isfile(p)), None)
    rec("T5 contract md present (docs ∨ drafts)", path is not None,
        path or "neither location")
    if path is not None:
        text = open(path, encoding="utf-8").read()
        for needle in ("不 import", "锁律", "变更纪律"):
            rec("T5 section needle '%s' count>=1" % needle,
                text.count(needle) >= 1, "n=%d" % text.count(needle))

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

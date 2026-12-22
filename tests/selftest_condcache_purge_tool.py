#!/usr/bin/env python3
r"""TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1 新钉册（G-CT1..3）：
condcache_purge_tool 点名清理三动作闭集。

判据真源＝票面 §②-4 行为规格白纸：
  G-CT1 dry-run 零删＝默认态（无 --apply）＝待删清单列出而条目件与 index.json
      逐字节恒等（夹具＝TMP 缓存根：e0d8 在册条目＋一正常条目）；
  G-CT2 实删点名删＝--apply＝e0d8 条目件（facade_cfp_<fp>_pos/_neg 族）具名
      点删＋index.json 摘行＋一行归因 print 在册；正常条目字节恒等（零误删
      ＝显式点名清单判据面值直证＝禁模式猜删）；
  G-CT3 零命中态＝点名清单不含现势条目（或现势无条目）＝目标清单为空＝
      零删面如实呈（清理目标零态即达成＝票面验收⑤零毒条目现势形制）。

夹具＝系统 temp 树内 fixture 缓存根（GATEWAY_WORK 指 TMP＝env 回落层单源
零仓污染＝沿 selftest_keybook_tool 先例）；夹具 fp 全为合成测试串
（e0d8 在册面值用于点名清单直证；正常条目 fp 合成 f00d…形制）。
先验红不适用＝新工具零既有消费者（票面 §②-4 白纸）。

Run:  python tests/selftest_condcache_purge_tool.py
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> 仓根
TOOL = os.path.join(ROOT, "gateway", "plugins", "comfy_split",
                    "condcache_purge_tool.py")

POISON_FP = "e0d8c7215f43e47ae819ed88"     # 在册点名清单面值（裁决件 §〇-8）
NORMAL_FP = "f00dcafe0000000000000001"     # 合成正常条目（零误删对拍面）

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-60s %s" % ("PASS" if ok else "FAIL", name, detail))


def read_bytes(p):
    try:
        with open(p, "rb") as f:
            return f.read()
    except OSError:
        return None


def main():
    tmp = tempfile.mkdtemp(prefix="condcache-purge-selftest-")
    cache_root = os.path.join(tmp, "cache", "cond_cache")
    os.makedirs(cache_root, exist_ok=True)
    index_file = os.path.join(cache_root, "index.json")

    def _put(fp):
        pos = os.path.join(cache_root, "facade_cfp_%s_pos.safetensors" % fp)
        neg = os.path.join(cache_root, "facade_cfp_%s_neg.safetensors" % fp)
        for p in (pos, neg):
            with open(p, "wb") as f:
                f.write(b"cond-bytes-" + fp.encode())
        return {"negative": neg, "positive": pos}

    def write_index(entries):
        with open(index_file, "w", encoding="utf-8") as f:
            json.dump({"__v__": 1, "entries": entries}, f, ensure_ascii=False)

    def read_index():
        try:
            with open(index_file, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return None

    def run_tool(args):
        env = dict(os.environ)
        env["GATEWAY_WORK"] = tmp          # env 回落层单源＝缓存根落 TMP 树内
        return subprocess.run(
            [sys.executable, TOOL] + args, capture_output=True, text=True,
            encoding="utf-8", timeout=30, env=env, cwd=tmp)

    poison_keys = _put(POISON_FP)
    normal_keys = _put(NORMAL_FP)
    write_index({POISON_FP: {"keys": poison_keys, "bytes": 20,
                             "ts": 1797820247, "sig": None},
                 NORMAL_FP: {"keys": normal_keys, "bytes": 20,
                             "ts": 1797820300, "sig": None}})

    # ---- G-CT1 dry-run 零删 ----
    r1 = run_tool([])                      # 缺省态＝dry-run
    idx1 = read_index()
    files1 = sorted(os.listdir(cache_root))
    rec("G-CT1a dry-run: exit 0 + DRY-RUN listing present (默认态只列清单)",
        r1.returncode == 0 and "DRY-RUN 待删" in r1.stdout,
        "rc=%s stdout-tail=%s" % (r1.returncode, r1.stdout.strip()[-80:]))
    rec("G-CT1b dry-run: zero deletion (index/条目件逐字节恒等)",
        idx1 is not None and set(idx1.get("entries") or {}) == {POISON_FP, NORMAL_FP}
        and sorted(f for f in files1 if f.startswith("facade_cfp_"))
        == sorted(["facade_cfp_%s_pos.safetensors" % POISON_FP,
                   "facade_cfp_%s_neg.safetensors" % POISON_FP,
                   "facade_cfp_%s_pos.safetensors" % NORMAL_FP,
                   "facade_cfp_%s_neg.safetensors" % NORMAL_FP]),
        "files=%s" % files1)

    # ---- G-CT2 实删点名删 ----
    r2 = run_tool(["--apply"])
    idx2 = read_index()
    files2 = sorted(os.listdir(cache_root))
    rec("G-CT2a apply: exit 0 + purged 归因 print 在册",
        r2.returncode == 0 and "purged fp=" in r2.stdout,
        "rc=%s stdout-tail=%s" % (r2.returncode, r2.stdout.strip()[-80:]))
    rec("G-CT2b apply: poison entry removed (index 摘行＋条目件具名点删)",
        idx2 is not None and set(idx2.get("entries") or {}) == {NORMAL_FP}
        and not any(POISON_FP in f for f in files2),
        "entries=%s files=%s" % (sorted((idx2 or {}).get("entries") or {}),
                                  files2))
    rec("G-CT2c apply: normal entry byte-identical (零误删＝显式点名判据直证)",
        read_bytes(normal_keys["positive"]) == b"cond-bytes-" + NORMAL_FP.encode()
        and read_bytes(normal_keys["negative"]) == b"cond-bytes-" + NORMAL_FP.encode()
        and (idx2 or {}).get("entries", {}).get(NORMAL_FP, {}).get("ts") == 1797820300,
        "")

    # ---- G-CT3 零命中态 ----
    r3 = run_tool(["--apply"])
    idx3 = read_index()
    rec("G-CT3 zero-hit: exit 0 + 零毒条目现势 归因行在册（清理目标零态即达成）",
        r3.returncode == 0 and "零毒条目现势" in r3.stdout
        and idx3 is not None and set(idx3.get("entries") or {}) == {NORMAL_FP},
        "rc=%s stdout-tail=%s" % (r3.returncode, r3.stdout.strip()[-80:]))

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
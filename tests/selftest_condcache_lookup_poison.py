#!/usr/bin/env python3
r"""TK-MAINT-CONDCACHE-POISON-20261224-1 名单门夹具册（§②-3＋派单验收格）：
split_gateway.cond_cache_lookup 毒指纹名单门（方案甲·C-2 裁定）五格。

判据真源＝票面 §②-1/§②-3：
  P-1 毒 fp 在索引＋两件在盘 → lookup 返回 None、索引字节恒等（ts 未刷新·
      零写面）、归因 print 在册（锁外早退直证）；
  P-2 正常 fp 在索引＋两件在盘 → 照常命中返回 keys、ts 被刷新（零误伤直证）；
  P-3 毒 fp 不在索引 → 返回 None、索引字节恒等（名单门与缺位同出·无副作用）；
  P-4 CONDCACHE_POISON_FP 面值与 condcache_purge_tool.POISON_FP_LIST 集合全等
      （双真源对齐直证）；
  P-5 名单缺位零行为变化：CONDCACHE_POISON_FP 置空 frozenset → 毒 fp 在索引
      且两件在盘时照常命中（现状复原直证＝门由常量驱动、名单空即零行为变化）。

夹具＝import 前设 GATEWAY_WORK 等 env 指向 TMP 树（沿 termdom 先例）＋
monkeypatch cg._CONDCACHE_INDEX_FILE 落 TMP 树内 index.json；条目件落 TMP
树内具名点验。夹具 fp：毒 fp 为在册点名面值 e0d8…；正常 fp 合成 f00d…形制。

Run:  python tests/selftest_condcache_lookup_poison.py
"""
import contextlib
import io
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tests/ -> 仓根
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

TMP = tempfile.mkdtemp(prefix="condcache-poison-selftest-")
# import 前 env 装配（沿 selftest_termdom_rename 先例：GATEWAY_WORK 落 TMP 树）
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({}, f)
FIX_DECL = os.path.join(TMP, "gateway_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live.pop("status_exposure", None)
with open(FIX_DECL, "w", encoding="utf-8") as f:
    json.dump(_decl_live, f, ensure_ascii=False)
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 parity/termdom 口径）
import split_gateway as cg  # noqa: E402
import condcache_purge_tool as purge  # noqa: E402

POISON_FP = "e0d8c7215f43e47ae819ed88"     # 在册点名清单面值（裁决件 §〇-8）
NORMAL_FP = "f00dcafe0000000000000001"     # 合成正常条目（零误伤对拍面）
OLD_TS = 1797820247                          # 夹具旧 ts（命中刷新判据基准）

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-62s %s" % ("PASS" if ok else "FAIL", name, detail))


def read_bytes(p):
    try:
        with open(p, "rb") as f:
            return f.read()
    except OSError:
        return None


def read_index_entries():
    try:
        with open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8") as f:
            return json.load(f).get("entries") or {}
    except (OSError, ValueError):
        return None


def main():
    cache_root = os.path.join(TMP, "cond_cache")
    os.makedirs(cache_root, exist_ok=True)
    index_file = os.path.join(cache_root, "index.json")
    prev_index_file = cg._CONDCACHE_INDEX_FILE
    prev_poison = cg.CONDCACHE_POISON_FP
    cg._CONDCACHE_INDEX_FILE = index_file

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

    def lookup(fp):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            got = cg.cond_cache_lookup(fp)
        return got, buf.getvalue()

    try:
        poison_keys = _put(POISON_FP)
        normal_keys = _put(NORMAL_FP)
        write_index({POISON_FP: {"keys": poison_keys, "bytes": 20,
                                 "ts": OLD_TS, "sig": None},
                     NORMAL_FP: {"keys": normal_keys, "bytes": 20,
                                 "ts": OLD_TS, "sig": None}})

        # ---- P-1 毒 fp 在索引＋两件在盘 → 拒命中、零写面 ----
        before = read_bytes(index_file)
        got, out = lookup(POISON_FP)
        rec("P-1a poison fp in index: lookup returns None (名单门早退)",
            got is None, "got=%r" % (got,))
        rec("P-1b poison fp: index bytes identical (ts 未刷新·零写面)",
            read_bytes(index_file) == before,
            "ts=%s" % (read_index_entries() or {}).get(POISON_FP, {}).get("ts"))
        rec("P-1c poison fp: refusal print in stdout (归因在册)",
            "condcache lookup refused: poison fp=%s" % POISON_FP in out,
            "stdout=%r" % out.strip())

        # ---- P-2 正常 fp 在索引＋两件在盘 → 照常命中、ts 刷新 ----
        got, out = lookup(NORMAL_FP)
        rec("P-2a normal fp: lookup returns keys (零误伤命中照常)",
            got == normal_keys, "got=%r" % (got,))
        rec("P-2b normal fp: ts refreshed (命中 ts 刷新零触)",
            (read_index_entries() or {}).get(NORMAL_FP, {}).get("ts", 0) > OLD_TS,
            "ts=%s" % (read_index_entries() or {}).get(NORMAL_FP, {}).get("ts"))
        rec("P-2c normal fp: no refusal print",
            "condcache lookup refused" not in out, "stdout=%r" % out.strip())

        # ---- P-3 毒 fp 不在索引 → None、零写面 ----
        write_index({NORMAL_FP: {"keys": normal_keys, "bytes": 20,
                                 "ts": OLD_TS, "sig": None}})
        before = read_bytes(index_file)
        got, out = lookup(POISON_FP)
        rec("P-3 poison fp absent from index: returns None + zero write",
            got is None and read_bytes(index_file) == before,
            "got=%r" % (got,))

        # ---- P-4 双真源对齐 ----
        rec("P-4 CONDCACHE_POISON_FP == purge.POISON_FP_LIST set (双真源对齐)",
            set(cg.CONDCACHE_POISON_FP) == set(purge.POISON_FP_LIST)
            and isinstance(cg.CONDCACHE_POISON_FP, frozenset),
            "gw=%s tool=%s" % (sorted(cg.CONDCACHE_POISON_FP),
                               sorted(purge.POISON_FP_LIST)))

        # ---- P-5 名单缺位零行为变化 ----
        write_index({POISON_FP: {"keys": poison_keys, "bytes": 20,
                                 "ts": OLD_TS, "sig": None}})
        cg.CONDCACHE_POISON_FP = frozenset()
        got, out = lookup(POISON_FP)
        rec("P-5a empty poison list: poison fp hits as before (名单空=现状)",
            got == poison_keys
            and (read_index_entries() or {}).get(POISON_FP, {}).get("ts", 0) > OLD_TS,
            "got=%r" % (got,))
        cg.CONDCACHE_POISON_FP = prev_poison
        got, out = lookup(POISON_FP)
        rec("P-5b restored list: poison fp refused again (门由常量驱动)",
            got is None, "got=%r" % (got,))
    finally:
        cg.CONDCACHE_POISON_FP = prev_poison
        cg._CONDCACHE_INDEX_FILE = prev_index_file

    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

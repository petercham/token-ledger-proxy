# -*- coding: utf-8 -*-
"""keyauth.py — 插件 key 三件套 vendor 单文件（TK-KEYAUTH-20261211 §一-1）.

rev-TERMDOM 刀二（TK-UNIGW-TERMDOM-20261215-1 顺位二）＝台账族更名：
运行册名 facade_keys.json → gateway_keys.json（新术语口径沿 plugin_id
comfy-split-gateway 词族＝架构席现读申报面对齐）＝keys_path() 单点滚＝
迁移形制＝两册并存过渡（cp 字节拷贝＝旧名在册＝旧装载腿热读零断＝
code-roll 后新名在册单源归主理退役笔）＝票 §裁定五刀二白纸。

搬家真源＝facade_gateway.py（blob b6f3765d／4895 行）三件套段＝行为零变制：
函数体逐字节等值，差异白名单具名闭集＝改名四对（_keys_path→keys_path／
_keys_shape_ok→keys_shape_ok／_keys_load→keys_load／_key_fp_from_headers→
key_fp_from_headers，含体内调用随动）；装载器族可变状态 _KEYS_CACHE／
_KEYS_REJECT_STAMP 随族落本件（开窗读码定＝主理裁形三枝取「随迁 keyauth」
枝：三既有零触册 fg._KEYS_CACHE = None 直戳复位的冷面语义由 guard 元组
(path,mtime_ns,size) 独立保证＝门2 全册重放全绿直证在册）。

策略面不入本件（auth_key_middleware／_key_denial／_key_reject_row／
_KEY_ATTR 留门面＝票 §一-3 不 vendor 面点名闭集；单格制常数随
TK-KEYWL-20261213-1 退役整删＝本句随动减员＝主理裁①(a)＝只动注释行）。
keys_pull.py 零触＝候裁②本票不采（precheck 改读本件归登记候另案）。
零变哨＝tests/facade_keyauth_vendor_guard_selftest.py（§三-1）；
parity＝tests/facade_keyauth_parity_guard_selftest.py（§三-3/4）。
"""
# ----------------------------------------------------------------------------------------
# gateway self-held key ledger (TK-KEY-20261210-1 §一-1/§一-4): one ledger
# （rev-TERMDOM 刀二＝活注释词族滚 facade→gateway＝册名行随③更名腿）
# file .work/gateway_keys.json = {"<fp8>": "<label>", ...} — the reverse
# proxy collector_proxy key_labels ledger shape, transplanted verbatim.
# Raw keys never land on disk: only the 8-hex sha256 fingerprint of each
# key (fp 指纹制), and the .work/ gitignore domain keeps zero plaintext in
# git (token/gauges carrier precedent).
# Loader = the mtime-guarded cache precedent family verbatim (the
# :56-67 profile-face comment, _PROF_CACHE/_WEIGHTS_CACHE/_GAUGES_CACHE/
# _TIER_CACHE): every call pays one cheap os.stat; while (path, mtime_ns,
# size) is unchanged the cached face is reused with zero open and zero
# parse; a rejected reload keeps the previous good face plus one print-once
# attribution line (path + reason, never key material, never the ledger
# body). Hot-edit = rotation/revocation with zero code-window (改册即生效；
# 换码窗只护代码面挂点，不护册面).
# Fail-closed face switch (§一-3): absent / empty / parse-or-shape
# rejected without a previous good face -> face = None = the gate shuts
# (keys_unset refusals, 拒发不拒启动 — the ledger is runtime data, adding
# it back restores service with zero code-window; the retired env-admin-
# token startup-refusal precedent is superseded by TK-KEYWL-20261213-1
# 终裁⑤乙＝本注释随裁①(a)只随动改字面).
# ---------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------
import hashlib
import json
import os

import env


_KEYS_CACHE = None          # (path, (mtime_ns,size)|None, face|None, why|None)
_KEYS_REJECT_STAMP = None   # (path, guard, why) — print-once（缺位窗不刷屏）


def keys_path():
    # rev-TERMDOM 刀二＝台账族更名单点（facade_keys.json → gateway_keys.json）：
    # 运行册迁移＝两册并存过渡（新册字节对等 cp＝见刀二回执 key 台账迁移形制
    # 裁定＝旧名在册＝旧装载腿热读零断＝code-roll 后单源＝本函数）。
    return os.path.join(env.work_dir(), "gateway_keys.json")


def keys_shape_ok(doc):
    """Shape check for the key ledger; None = accepted. Closed shape =
    flat mapping fp8 (8 lowercase hex chars) -> non-empty label string,
    plus the "_usage" carrier field (the example template's note line —
    underscore-prefixed comment fields never enter the gate face).
    Attribution messages never echo ledger content (零册体纪律)."""
    if not isinstance(doc, dict):
        return "top level is not a mapping"
    for fp, label in doc.items():
        if fp == "_usage":
            if not isinstance(label, str):
                return "_usage carrier is not a string"
            continue
        if (not isinstance(fp, str) or len(fp) != 8
                or any(c not in "0123456789abcdef" for c in fp)):
            return "a ledger key is not an 8-hex fingerprint"
        if not isinstance(label, str) or not label:
            return "a ledger entry lacks a non-empty label"
    return None


def keys_load():
    """Guarded key-ledger read (the _weights_load/_gauges_load shape).
    Returns the cache tuple; slot 2 = usable face (dict fp -> label) or
    None (gate shut). Absent/empty drops the face (fail-closed); a
    parse/shape-rejected reload keeps the last good face (4-A/weights
    reload precedent) — a corrupted hot-rewrite never silently reopens
    the gate."""
    global _KEYS_CACHE, _KEYS_REJECT_STAMP
    path = keys_path()
    try:
        st = os.stat(path)
        guard = (st.st_mtime_ns, st.st_size)
    except Exception:
        guard = None                    # absent: its own state, not a hit
    cache = _KEYS_CACHE
    if cache is not None and cache[0] == path and cache[1] == guard:
        return cache                    # hit: zero open, zero parse
    doc, why = None, None
    if guard is None:
        why = "absent"
    else:
        try:
            with open(path, encoding="utf-8") as f:
                doc = json.load(f)
        except Exception as exc:
            doc, why = None, "read/parse failed: %s" % str(exc)[:200]
        if doc is not None:
            bad = keys_shape_ok(doc)
            if bad:
                doc, why = None, "shape rejected: %s" % bad
            else:
                doc = {k: v for k, v in doc.items()
                       if not k.startswith("_")}
                if not doc:
                    doc, why = None, "empty ledger"
    face = None
    if why is not None:
        if why not in ("absent", "empty ledger") \
                and cache is not None and cache[2] is not None:
            face = cache[2]             # rejected reload: keep last good face
        stamp = (path, guard, why)
        if _KEYS_REJECT_STAMP != stamp:
            print("[gateway] key ledger unusable %s: %s" % (path, why),
                  flush=True)
            _KEYS_REJECT_STAMP = stamp
    else:
        face = doc
        _KEYS_REJECT_STAMP = None
    _KEYS_CACHE = (path, guard, face, why)
    return _KEYS_CACHE


def key_fp_from_headers(headers):
    """Identity extraction (collector_proxy key_identity law verbatim):
    Authorization then x-api-key (取序同款); the bearer prefix is stripped
    case-insensitively (RFC 7235 auth-scheme law — "bearer"/"BEARER" must
    not turn one key into a second identity); fp = sha256(raw)[:8].
    No usable raw value -> None (the key_unset face)."""
    raw = headers.get("Authorization") or headers.get("x-api-key") or ""
    raw = raw.strip()
    if raw[:7].lower() == "bearer ":
        raw = raw[7:].strip()
    if not raw:
        return None
    # P0 字节面律（TK-KEYSYM-20261211-P0TWOLAW 枚①·沿 C1 OPS-1208 口径）＝
    # encode 补 surrogateescape＝非 ASCII header 值不再抛 UnicodeEncodeError＝
    # 同值输入→同 fp（归因可复现）；fp 律面值 sha256[:8] 零变＝ASCII 域逐字节等值。
    return hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]


def fp_of(raw_key):
    """8-hex 指纹律单源面值位（sha256(raw 字节) hexdigest[:8] 小写十六进制）
    ＝同款律 vendor 直取面（KEYAUTH 票 §一-1）：key_fp_from_headers 体内律
    保持搬家逐字节原样（§三-1 零变制），本函数供 --fp 工具腿与未来 NAS 出册
    工具同律直取；两式等价由 vendor 守卫册面值格钉（fp_of(x) ==
    key_fp_from_headers({"x-api-key": x})）。"""
    # P0 字节面律（TK-KEYSYM-20261211-P0TWOLAW 枚②）＝同款补 surrogateescape＝
    # 两式等价恒保持（ASCII 域两式逐字节等值＝既有面值钉零漂移）。
    return hashlib.sha256(raw_key.encode("utf-8", "surrogateescape")).hexdigest()[:8]


def fp_tool_leg(argv):
    """--fp 工具腿（facade main 段 :4786-4792 同款语义搬家＝§一-1）：打印
    key 的 8-hex 指纹以填运行册；raw key 只在进程参数面停留＝零日志零册写
    （the collector_proxy --fp precedent, verbatim）。未命中 --fp＝零动作。"""
    if "--fp" in argv:
        print(fp_of(argv[argv.index("--fp") + 1]))


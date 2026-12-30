# -*- coding: utf-8 -*-
r"""keyauth.py — 本仓 key 族独立模块（OPS-1211-KEYSYM · DEC-HOST-20261211-KEY-SYMMETRY）.

搬家真源＝gateway/collector_proxy.py（ANCHOR 0561495／blob 1de1db2e7160986805b92dd8177f0ac43c71da8a／
2011 行）key 族段（现读 :670-716／:737-808／:830-856）＋main 段 --fp 腿（:1933-1934）
＝搬家行为零变制：函数体逐字节等值，差异白名单＝具名闭集＝改名七对
（_raw_key→raw_key／_load_keybook→load_keybook／_key_ring→key_ring／_auth_ok→auth_ok／
_auth_ok_decide→auth_ok_decide／_KEY_RING_CACHE→KEYS_CACHE／_KEY_RING_STATE→KEYS_STATE；
key_identity／key_tag 同名＝表内同名对）＋体内调用随动；三律文本 verbatim 随迁＝
fp 律 sha256(raw 字节)[:8]（含 surrogateescape 字节面 encode）、鉴权路径总 catch
fail-closed（auth_ok 包装＋key_identity 降级腿）、default-deny 语义——任何「门面没有
所以本面可以不搬」的推理＝违例（票 ③ 硬约束：对称方向＝向上对齐，非向下拉平）。

册形制迁移（票 ② 枝甲＝一步切 fp 册，统一方向由裁定件裁死）：
load_keybook 读 fp8→label 平铺册 {"<fp8>": "<label>", ..., "_usage": "..."}＝裸 key
不落盘（锚＝NAS 快照 payload 形制，恰与门面册同形）；键环＝{fp: label}；
auth_ok_decide 改「一次 sha256(raw 字节)[:8] ＋ 查集」判同＝恒时逐枚比对退场
（④-3 反锁要求该符号在两件终态计数成对归零＝本 docstring 只以「恒时逐枚比对」指代）。
时序语义变更登记（票 ② 写死口径）：判定耗时不再与环内键数线性相关（现态＝O(n) 恒时
逐枚比对）；进入查集的输入是先经定长 sha256 摘要的字节面＝比对目标不再携带可变长
key 明文面，无「比对提前退出泄漏公共前缀」通道；登录尝试本身被 401 拒行面全量审计；
本面环规模 <10（OPS-1208-GWKEYAUTH ④③ 现册）＝时序面不劣于现态。

直通腿（TK-MAINT-AUTH-DUALPATH-20261225-1·与 KEYSYM 枝甲段并列，历史段零改写）：
明文 key 直通腿与指纹闸并存＝`auth_ok_decide` 双腿析取（指纹腿先、直通腿后）；
直通册 `.keys/direct-keys.json`（`{"<raw key>": "<label>", ..., "_usage": "..."}` 平铺，
经 config `direct_key_files` 挂载）由独立 loader `load_direct_keys` 读（不扩
`load_keybook`＝指纹册零明文律不动）；`direct_key_ring` mtime＋size 守卫热读，
形制同 `key_ring`；缺位/不可读/顶层非 dict/非 list 型/JSON 语法损坏 → `None`
→ 直通腿恒拒（fail-closed，不影响指纹腿）；直通命中仍只发 `sha256(raw)[:8]`
指纹，归因零改（`key_identity` 零动）。时序面登记：直通腿逐枚
`hmac.compare_digest` 全比不短路（循环内零 `return`、零 `break`），判定耗时与
册规模成正比、与命中位置无关；指纹腿 O(1) 查集零变；401 拒行面全量审计在册。

策略面不入本件（对位闭集＝门面 keyauth 件头口径）：401 报文字节常量、免 key 白名单、
探活 IP 助手、拒行读面助手与台账分页、do_GET/do_POST 两处闸口接线——具名点名闭集
见 OPS-1211-KEYSYM 票 ①，全部留 collector_proxy.py 本体。
（本 docstring 刻意不复写策略面符号名＝④-3 不在场反锁的 grep 面对象。）
零变哨＝tests/selftest_proxy.py rec "keyauth module: law-verbatim + policy-face-absent"
（票 ④-3）；行为锁＝同套 rec "keyauth four-state auth probe"（票 ④-4）。
机况面差异（票 ① 具名登记，不入零变白名单违例）：本面册路径来自 config
`auth_key_files`（key_ring(cfg) 参数化），与门面 keys_path() 自定位不同形制。
"""
import hashlib
import hmac
import json
import os
import sys


def raw_key(headers):
    """ONE raw-key extraction point, shared by the ledger fingerprint and the
    auth gate (OPS-1208-GWKEYAUTH A-2: two extraction paths = two identities
    waiting to diverge). Authorization or x-api-key, `bearer ` prefix stripped
    case-insensitively (RFC 7235 auth-scheme)."""
    raw = headers.get("Authorization") or headers.get("x-api-key") or ""
    raw = raw.strip()
    # RFC 7235 auth-scheme is case-insensitive: "bearer"/"BEARER" must not
    # turn one person's key into a second, unlabelled identity.
    if raw[:7].lower() == "bearer ":
        raw = raw[7:].strip()
    return raw


def key_identity(headers, cfg, ip=None):
    """Return (tag, fp): fp is the 8-hex SHA-256 prefix of the raw API key
    (or "none"); tag is the human label from key_labels, else fp itself.
    The ledger stores BOTH so a future label/fingerprint collision stays
    auditable and historical rows can still be split.

    P0 (rev17p): also exception-safe — this runs on the 401 reject path, so a
    raise here would drop the connection before the 401 body goes out (the same
    failure class as the compare_digest TypeError). Degrade to ("none","none").

    OPS-1211-KEYPULL v2 (access-face isolation, ruling PD-20261211): `ip` is
    the connection source address, an ATTRIBUTION input only — it feeds
    face_of, never a gate decision. Default None = face input absent = always
    direct = the present behaviour byte-for-byte. indirect (NAS-pool side)
    takes its label from the supplier snapshot book only, and falls back to
    the "NASGW" face label (never to the local key_labels or the fp, so the
    two name-books cannot bleed into each other). direct keeps the present
    chain verbatim below; the snapshot layer has zero presence there.
    """
    try:
        raw = raw_key(headers)
        if not raw:
            return ("none", "none")
        fp = hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]
        if face_of(headers.get("User-Agent"), ip, cfg) == "indirect":
            # indirect face (NASGateway-forwarded traffic): the supplier
            # snapshot is the ONLY label source; an undistributed pool key
            # takes the NASGW face label instead of falling back to the fp
            # (fallback-to-fp would mix one name-book into the other's face).
            snap = snapshot_labels(cfg)
            return ((snap or {}).get(fp) or "NASGW", fp)
        # Label priority (DEC-HOST-20261208-KEYS-AS-DATA): the key book's own
        # label travels with the key — a member's name is part of the credential
        # record, not a side table. The config `key_labels` fingerprint map stays
        # as a compatibility overlay; no label anywhere -> the fp itself.
        tag = None
        ring = key_ring(cfg)
        if ring:
            tag = ring.get(fp)
        if not tag:
            tag = (cfg.get("key_labels") or {}).get(fp, fp)
        return (tag, fp)
    except Exception:               # deliberate total catch (P0: reject path must not drop the socket)
        return ("none", "none")


def key_tag(headers, cfg):
    """Backward-compatible wrapper: just the display tag."""
    return key_identity(headers, cfg)[0]


def face_of(ua, ip, cfg):
    """OPS-1211-KEYPULL v2: which ACCESS FACE did this request arrive on?
    indirect = the User-Agent starts with "NASGateway/" AND the connection IP
    is on key_snapshot_source_ips (exact IPv4 list, precedent = the
    probe_allow_ips shape: no CIDR, no wildcards, code-pinned zero hardcoded
    addresses). The conjunction is the anti-spoof posture: the NAS box's own
    direct clients share its source IP, so IP alone would mislabel them as
    indirect = exactly the confusion the ruling forbids. Default list [] =
    the indirect face stays off = every request is direct = present
    behaviour. ATTRIBUTION ONLY — this never feeds a gate decision; the auth
    functions do not read it and it grants/revokes nothing (401 face lock
    covers the indirect probes). Any malformed input -> direct (safe side).
    """
    try:
        if not ip or not isinstance(ua, str) or not ua.startswith("NASGateway/"):
            return "direct"
        lst = cfg.get("key_snapshot_source_ips")
        if not isinstance(lst, list):
            return "direct"
        if not any(isinstance(x, str) and x.strip() == ip for x in lst):
            return "direct"
        return "indirect"
    except Exception:               # attribution must never raise into the request path
        return "direct"


SNAP_CACHE = None     # (path, mtime, size, {fp: label}|None) — mtime+size guarded, KEYS_CACHE precedent
SNAP_STATE = None     # last stdout-reported snapshot state (transitions only, no key material)


def snapshot_labels(cfg):
    """The NAS snapshot book, READ side only (zero network — the pull leg
    lives in collector_proxy.py = policy/network face symmetry, OPS-1211-
    KEYSYM). Same row discipline as load_keybook via the very same function:
    "_usage" carrier skipped, dirty rows skipped, unreadable / top-level not
    a mapping = None = the snapshot layer is simply absent.

    Path single-purpose negative lock (OPS-1211-KEYPULL S-3): if
    key_snapshot_file is ALSO listed in auth_key_files, refuse to read it
    (None) with a one-shot status line. The snapshot payload shape is
    identical to an fp gate book, so an operator mis-wiring one path into
    both keys would silently feed supplier fingerprints into the gate ring —
    this lock seals that wiring mechanically. The gate ring functions
    themselves are untouched (AST zero-diff lock). Path face: main()
    normalises key_snapshot_file against the config dir at startup, so the
    comparison here is expanded-vs-expanded (both absolute); the
    normcase/normpath pair only folds separators/case (Windows deployment),
    it does NOT re-resolve @here/relative forms."""
    global SNAP_CACHE, SNAP_STATE
    try:
        path = cfg.get("key_snapshot_file") or ""
        if not path:
            return None
        gated = set()
        for p in (cfg.get("auth_key_files") or ()):
            if isinstance(p, str) and p:
                gated.add(os.path.normcase(os.path.normpath(p)))
        if os.path.normcase(os.path.normpath(path)) in gated:
            if SNAP_STATE != "shadowed":
                print("[gateway] keydist: snapshot path also listed in auth_key_files "
                      "-> snapshot layer refused (one path, one purpose)", flush=True)
                SNAP_STATE = "shadowed"
            return None
        mt = (os.path.getmtime(path), os.path.getsize(path))
        if SNAP_CACHE is not None and SNAP_CACHE[0] == path and SNAP_CACHE[1] == mt:
            return SNAP_CACHE[2]
        labels = load_keybook(path)
        SNAP_CACHE = (path, mt, labels)
        state = "none" if labels is None else ("empty" if not labels else "ok")
        if state != SNAP_STATE:   # ops visibility: transitions only, no key material
            if state == "none":
                print("[gateway] keydist: snapshot book unreadable -> label overlay absent", flush=True)
            SNAP_STATE = state
        return labels
    except Exception:             # total catch: attribution degrades, request path never breaks
        return None


KEYS_CACHE = None       # (files_tuple, mtimes_tuple, {fp: label}|None) — per-request mtime-guarded, no threads (precedent: _gate_params)
KEYS_STATE = None       # last stdout-reported ring state (status-change lines only, no key material)


def load_keybook(path):
    """One structured key book in the fingerprint form (OPS-1211-KEYSYM ② 枝甲,
    direction裁自 DEC-HOST-20261211-KEY-SYMMETRY; carrier precedent = the facade
    keys_shape_ok semantics): JSON of the shape
    {"<fp8>": "<label>", ..., "_usage": "usage note"} — a flat mapping of the
    8-hex lowercase-sha256 fingerprint of each key to its label. Raw keys never
    land on disk; the book itself carries no credential, only its fingerprint.
    Shape face: top level must be a mapping; a book that is unreadable or not a
    mapping returns None = contributes nothing (per-book fail-closed, KEYS-AS-DATA).
    Row face (the KEYS-AS-DATA dirty-row discipline stays): an entry whose key is
    not an 8-char lowercase-hex fingerprint, or whose label is not a non-empty
    string, is a data error — skipped, never raised. A raw-key-shaped row is by
    construction never a fingerprint, so it can never enter the gate face.
    The "_usage" carrier row is a note line and never enters the gate face
    (underscore-prefixed carrier precedent, same as the facade ledger)."""
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(doc, dict):
        return None
    face = {}
    for fp, label in doc.items():
        if fp == "_usage":
            continue                      # carrier note: never enters the gate face
        if (not isinstance(fp, str) or len(fp) != 8
                or any(c not in "0123456789abcdef" for c in fp)):
            continue                      # dirty row (raw-key shape / malformed fp): skipped, never raised
        if not isinstance(label, str) or not label.strip():
            continue                      # a fingerprint without a non-empty label is not a credential record
        face[fp] = label.strip()
    return face


def key_ring(cfg):
    """Union of the configured key books, hot-read on mtime change (no restart).
    Each entry of auth_key_files is a fingerprint key book (see load_keybook).
    No readable book -> None; books present but holding no usable fingerprint
    stay empty — auth_ok treats both as reject (A-3 fail-closed: a key-side
    failure must never degrade back into open access). Returns {fp: label} or None."""
    global KEYS_CACHE, KEYS_STATE
    files = tuple(cfg.get("auth_key_files") or ())
    mtimes = []
    for p in files:
        try:
            mtimes.append((os.path.getmtime(p), os.path.getsize(p)))
        except OSError:
            mtimes.append(None)
    mt = tuple(mtimes)
    if KEYS_CACHE is not None and KEYS_CACHE[0] == files and KEYS_CACHE[1] == mt:
        ring = KEYS_CACHE[2]
    else:
        ring, alive = {}, False
        for p in files:
            book = load_keybook(p)
            if book is None:
                continue                  # unreadable / not a key book: contributes nothing
            alive = True
            ring.update(book)             # a later book wins on the same fingerprint (labels are free text)
        ring = ring if alive else None
        KEYS_CACHE = (files, mt, ring)
    state = "none" if ring is None else ("empty" if not ring else "ok")
    if state != KEYS_STATE:       # ops visibility: transitions only, no key material
        if state == "none":
            print("[gateway] auth: no key file readable -> all non-whitelist paths rejected", flush=True)
        elif state == "empty":
            print("[gateway] auth: key files present but hold no key -> rejecting", flush=True)
        KEYS_STATE = state
    return ring


DIRECT_KEYS_CACHE = None     # (files_tuple, mtimes_tuple, {raw: label}|None) — per-request mtime-guarded, no threads (key_ring precedent)
DIRECT_KEYS_STATE = None     # last stdout-reported direct-ring state (status-change lines only, no key material)


def load_direct_keys(path):
    """One plaintext direct-key book (TK-MAINT-AUTH-DUALPATH-20261225-1,
    independent loader — never load_keybook: the fingerprint book's zero-
    plaintext law must stay structurally intact). JSON of the shape
    {"<raw key>": "<label>", ..., "_usage": "usage note"} — a flat mapping of
    the FULL raw key to its label (the direct leg, restored as a compatible
    arm beside the fingerprint gate). No length/prefix law: the key shape is
    decided by the issuer, never guessed here. Shape face: top level must be
    a mapping; unreadable or not a mapping returns None = contributes nothing
    (per-book fail-closed). Row face (same dirty-row discipline as
    load_keybook): a key that is not a non-empty string (after strip), or a
    label that is not a non-empty string (after strip), is a data error —
    skipped, never raised. The "_usage" carrier row never enters the gate
    face. Duplicate JSON keys are silently last-write-wins by json.load
    (first write dropped) — assigned per row, no reject branch. The except
    face is named (OSError, ValueError): OSError covers unreadable/missing,
    ValueError covers JSON syntax damage (json.JSONDecodeError subclass)."""
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(doc, dict):
        return None
    face = {}
    for raw, label in doc.items():
        if raw == "_usage":
            continue                      # carrier note: never enters the gate face
        if not isinstance(raw, str) or not raw.strip():
            continue                      # dirty row: key not a non-empty string
        if not isinstance(label, str) or not label.strip():
            continue                      # dirty row: a key without a non-empty label is not a credential record
        face[raw] = label.strip()
    return face


def direct_key_ring(cfg):
    """Union of the configured direct-key books, hot-read on mtime change (no
    restart), same shape as key_ring. Each entry of direct_key_files is a
    plaintext direct-key book (see load_direct_keys). No readable book ->
    None; books present but holding no usable key stay empty — the direct leg
    treats both as reject (fail-closed, same as the fingerprint leg). Returns
    {raw: label} or None. Non-list guard (B3): a direct_key_files that is not
    a list (string / number / dict) is treated as absent -> None, never
    char-split (the key_ring tuple(... or ()) shape is NOT reused here)."""
    global DIRECT_KEYS_CACHE, DIRECT_KEYS_STATE
    raw_files = cfg.get("direct_key_files")
    if not isinstance(raw_files, list):
        files = ()
    else:
        files = tuple(raw_files)
    mtimes = []
    for p in files:
        try:
            mtimes.append((os.path.getmtime(p), os.path.getsize(p)))
        except OSError:
            mtimes.append(None)
    mt = tuple(mtimes)
    if DIRECT_KEYS_CACHE is not None and DIRECT_KEYS_CACHE[0] == files and DIRECT_KEYS_CACHE[1] == mt:
        ring = DIRECT_KEYS_CACHE[2]
    else:
        ring, alive = {}, False
        for p in files:
            book = load_direct_keys(p)
            if book is None:
                continue                  # unreadable / not a direct-key book: contributes nothing
            alive = True
            ring.update(book)             # a later book wins on the same key (labels are free text)
        ring = ring if alive else None
        DIRECT_KEYS_CACHE = (files, mt, ring)
    state = "none" if ring is None else ("empty" if not ring else "ok")
    if state != DIRECT_KEYS_STATE:       # ops visibility: transitions only, no key material
        if state == "none":
            print("[gateway] auth: no direct-key file readable -> direct leg rejects", flush=True)
        elif state == "empty":
            print("[gateway] auth: direct-key files present but hold no key -> direct leg rejects", flush=True)
        DIRECT_KEYS_STATE = state
    return ring


def _direct_key_hit(raw, cfg):
    """Direct leg: constant-time comparison of `raw` against every candidate
    in the direct ring. None / empty ring -> False. The loop compares EVERY
    candidate (no short-circuit): the match is OR-accumulated after each
    compare, never returned or broken early, so the loop timing depends on
    ring size only, never on the hit position. Exceptions propagate to the
    caller's try/except (direct leg = reject)."""
    ring = direct_key_ring(cfg)
    if not ring:
        return False
    hit = False
    for cand in ring:
        m = hmac.compare_digest(raw.encode("utf-8", "surrogateescape"), cand.encode("utf-8", "surrogateescape"))
        hit = hit or m
    return hit


def auth_ok(headers, cfg):
    """P0 (rev17p): fail-closed wrapper. An exception anywhere in the auth
    decision must NEVER escape to the connection layer — an unhandled raise in
    do_POST/do_GET drops the socket with no HTTP response, which reads as "the
    gateway is dead" to the client (RemoteDisconnected), strictly worse than a
    clean 401. Any error => reject."""
    try:
        return auth_ok_decide(headers, cfg)
    except Exception as exc:        # deliberate total catch (P0 contract: fail-closed)
        print("[gateway] auth: decision error (%s) -> rejecting (fail-closed)" % type(exc).__name__, flush=True)
        return False


def auth_ok_decide(headers, cfg):
    ring = key_ring(cfg)
    raw = raw_key(headers)
    if not raw:
        return False
    # fp 律 (verbatim, rev17p byte face): the credential is hashed through
    # utf-8/surrogateescape BEFORE anything is consulted — non-ASCII header
    # values must never raise their way into the connection layer, and the
    # digest stays lossless for lone surrogates. Decision face (OPS-1211-KEYSYM
    # ② 枝甲, registered semantic change): one sha256 + set membership replaces
    # the old O(n) constant-time compare_digest loop. The compared input is a
    # FIXED-LENGTH digest = no variable-length key plaintext on the comparison
    # face and no early-exit common-prefix channel; the timing no longer grows
    # with the ring size; every rejection is fully audited on the 401 row face.
    # TK-MAINT-AUTH-DUALPATH-20261225-1: dual-leg disjunction. The former
    # `if not ring: return False` early exit is DELETED — it ran before raw
    # extraction and made the direct leg unreachable whenever the fingerprint
    # ring was absent. Each leg now guards itself: `ring and fp in ring`
    # keeps the fingerprint leg verbatim (None / empty ring judges False and
    # the direct leg still runs); the direct leg runs after, on the same
    # raw_key view (Authorization / x-api-key / already-rewritten views —
    # zero new header branches here), and a direct-leg exception is a
    # direct-leg reject only.
    fp = hashlib.sha256(raw.encode("utf-8", "surrogateescape")).hexdigest()[:8]
    if ring and fp in ring:
        return True
    try:
        return _direct_key_hit(raw, cfg)
    except Exception:
        return False          # direct-leg error = direct-leg reject; fingerprint leg already judged


def fp_of(raw_key_str):
    """8-hex 指纹律单源面值位（sha256(raw 字节) hexdigest[:8] 小写十六进制）＝
    与门面 keyauth.fp_of 同款族名（票 ①：main 段 --fp 腿搬家＝fp_of＋fp_tool_leg）。
    工具腿 encode 面沿两侧同款现状＝裸 encode（票 ③：argv 面非 ASCII 触发
    UnicodeEncodeError＝工具腿非闸面，崩溃可见非静默＝不列为本票必修）；
    闸面律（surrogateescape 字节面）见 key_identity／auth_ok_decide。
    G-7 步骤 1（TK-STRUCT-G7-STEP1）：工具腿补 surrogateescape，与 B 叶
    plugins/comfy_split/keyauth.py:166 及闸面三处指纹律全对齐
    （算法/截断[:8]/无盐零动；ASCII 域逐字节等值）；G-7 步骤 2/3（同窗
    附加义务，TK-STRUCT-PLUGINS-HOIST-20261230-1）B 叶退役后本叶为唯一
    fp_of 真源。"""
    return hashlib.sha256(raw_key_str.encode("utf-8", "surrogateescape")).hexdigest()[:8]


def fp_tool_leg(argv):
    """--fp 工具腿（collector_proxy main 段 :1933-1934 语义搬家＝票 ①）：打印
    key 的 8-hex 指纹以填 fp 册；raw key 只在进程参数面停留＝零日志零册写
    （the facade fp_tool_leg precedent, 同名函数族）。未命中 --fp＝零动作。"""
    if "--fp" in argv:
        print(fp_of(argv[argv.index("--fp") + 1]))


if __name__ == "__main__":
    # 直接运行入口＝票 ② 迁移工序 ①（python gateway/keyauth.py --fp <裸key>）；
    # 本模块无其它副作用＝import 面零打印零落盘。
    fp_tool_leg(sys.argv)

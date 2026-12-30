#!/usr/bin/env python3
"""TK-FEAT-TE-SM-ADAPT-20261225-1 v3 自测册：产物携带 sm 声明＋DiT 消费
入口比对关。

判据真源＝票 .collab/tickets/TK-FEAT-TE-SM-ADAPT-20261225-1-te-sm-adapt-
v3.md §三.1 夹具 1-9；设计件 .collab/design/TE-SM-ADAPT-DESIGN-20261225-v3.md
§六.1；审计 .collab/audit/TE-SM-ADAPT-V2-AUDIT-20261225.md C-1~C-6
订正落位（C-1 索引行 sm 不分流、C-2 键值逐字保留、C-5 比对关只读头部）。

夹具口径：
  - 夹具 1-2 盖章/读声明：合成 safetensors 夹具（8 字节头长＋头部 JSON
    含 __metadata__ conditioning_options＋一枚张量 data_offsets）经
    _stamp_te_sm / _read_te_sm 直测，张量段逐位不变与头长重算实测。
  - 夹具 3-8 比对关：以桩化执行腿驱动真实 run_generic_tsplit
    （沿 selftest_scalar_return L-3 桩化口径：_submit / _wait /
    _aux_pick / _pre_submit_calibrate / _gauge_pre / _weight_gauge_register /
    _seg_register / _seg_release / _aux_gate_mark / _aux_gate_release /
    _ab_leg_b / run_generic_ab / run_passthrough / cond_cache_switch_face /
    _host_sm 垫点；_aux_pick 桩按 sm 参记调用与放行/炸穿行为；搬运段
    推定桥文件预置盖章夹具）。比对关与搬运/盖章为真实代码路径，
    桩只替换宿主 I/O 与段记号面。
  - 夹具 9 预防层：_aux_candidates / _aux_pick sm 过滤与 preferred 复用
    校验直测（_HOSTS / _PROF 注入合成档案、_profile_refresh / _lane_alive
    垫点）；cond_split_info ar_te 闭集命中与 cond_stale 自愈直测。

装载口径：宿主解释器 C:/Work/ComfyUI-cu130/py-base-cu130/python.exe（缺
aiohttp 时 split_gateway import 如实红不跳过）。临时工件落仓根
.scratch/TK-FEAT-TE-SM-ADAPT-20261225-1/，跑毕自清。exit≠0 即红。
"""
import hashlib
import json
import os
import shutil
import struct
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")
sys.path.insert(0, PKG)

SCRATCH = os.path.join(ROOT, ".scratch", "TK-FEAT-TE-SM-ADAPT-20261225-1")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


# --------------------------------------------------------------------------
# 合成 safetensors 夹具（设计 §1.2 载体形制：8 字节小端头长＋头部 JSON，
# __metadata__ 含 conditioning_options，conditioning 张量 data_offsets）
# --------------------------------------------------------------------------
def _make_safetensors(path, tensor_bytes=b"\x01\x02\x03\x04\x05\x06\x07\x08",
                      meta=None):
    if meta is None:
        meta = {"conditioning_options": "{}"}
    hdr = {"__metadata__": meta,
           "conditioning": {"dtype": "F16", "shape": [1, 2],
                            "data_offsets": [0, len(tensor_bytes)]}}
    raw = json.dumps(hdr, separators=(",", ":")).encode("utf-8")
    with open(path, "wb") as f:
        f.write(struct.pack("<Q", len(raw)))
        f.write(raw)
        f.write(tensor_bytes)
    return tensor_bytes


def _parse_safetensors(path):
    with open(path, "rb") as f:
        hlen = struct.unpack("<Q", f.read(8))[0]
        raw = f.read(hlen)
        tensor = f.read()
    return hlen, json.loads(raw.decode("utf-8")), tensor


# --------------------------------------------------------------------------
# 夹具 1：盖章实测可读（§3.1-1）
# --------------------------------------------------------------------------
def f1_stamp_readable(gw):
    d = os.path.join(SCRATCH, "f1")
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    p = os.path.join(d, "bridge_00001_.safetensors")
    _make_safetensors(p)
    gw._stamp_te_sm(p, "sm120")
    hlen, hdr, tensor = _parse_safetensors(p)
    rec("1a 盖章后 _read_te_sm 读回全等 sm120",
        gw._read_te_sm(p) == "sm120", "got=%r" % gw._read_te_sm(p))
    rec("1b 张量字节段逐位不变 + head_len 重算正确（8 字节小端）",
        tensor == b"\x01\x02\x03\x04\x05\x06\x07\x08"
        and hdr["conditioning"]["data_offsets"] == [0, 8]
        and hlen == len(json.dumps(hdr, separators=(",", ":"),
                                   ensure_ascii=False).encode("utf-8")),
        "tensor=%r offsets=%r hlen=%d" % (tensor,
                                          hdr["conditioning"].get("data_offsets"),
                                          hlen))
    rec("1c __metadata__ 其余键 conditioning_options 键值逐字保留",
        hdr["__metadata__"].get("conditioning_options") == "{}",
        "meta=%r" % hdr.get("__metadata__"))
    # 覆写：已有 te_sm → 覆写新值、其余键值保留
    gw._stamp_te_sm(p, "sm89")
    rec("1d 盖章覆写 te_sm 旧值 → sm89 且其余键值保留",
        gw._read_te_sm(p) == "sm89"
        and _parse_safetensors(p)[1]["__metadata__"]
        .get("conditioning_options") == "{}", "")


# --------------------------------------------------------------------------
# 夹具 2：读声明缺失（§3.1-2）
# --------------------------------------------------------------------------
def f2_read_missing(gw):
    d = os.path.join(SCRATCH, "f2")
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    p = os.path.join(d, "unstamped.safetensors")
    _make_safetensors(p)
    rec("2a 未盖章文件 → None", gw._read_te_sm(p) is None, "")
    p2 = os.path.join(d, "truncated.safetensors")
    with open(p2, "wb") as f:
        f.write(b"\x10\x00\x00")
    rec("2b 头部截断（头长读不足）→ None 不 raise",
        gw._read_te_sm(p2) is None, "")
    p3 = os.path.join(d, "badjson.safetensors")
    with open(p3, "wb") as f:
        f.write(struct.pack("<Q", 5) + b"not{j")
    rec("2c JSON 坏形 → None 不 raise", gw._read_te_sm(p3) is None, "")
    rec("2d 文件缺位 → None 不 raise",
        gw._read_te_sm(os.path.join(d, "nope.safetensors")) is None, "")


# --------------------------------------------------------------------------
# 合成三段图与配方（沿 selftest_scalar_return 合成图形制：MiniMaxMusic3
# TE 闭包 + KSampler，derive 出 cond 配方 ar_te=True；确定性 TE 换类名）
# --------------------------------------------------------------------------
def _synthetic_graph(te_class="MiniMaxMusic3TextEncode",
                     latent_class="EmptyMiniMaxMusic3LatentAudio",
                     sampler_id="9", te_id="13", latent_id="15"):
    return {
        "7": {"class_type": "CLIPLoader",
              "inputs": {"clip_name": "c.safetensors"}},
        te_id: {"class_type": te_class,
                "inputs": {"clip": ["7", 0], "caption": "t", "lyrics": "l"}},
        "14": {"class_type": "ConditioningCombine",
               "inputs": {"conditioning_1": [te_id, 0],
                          "conditioning_2": [te_id, 0]}},
        latent_id: {"class_type": latent_class,
                    "inputs": {"seconds": 120.0, "batch_size": 1}},
        sampler_id: {"class_type": "KSampler", "inputs": {
            "model": ["6", 0], "positive": ["14", 0], "negative": ["10", 0],
            "latent_image": [latent_id, 0], "seed": 0, "steps": 30,
            "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
            "denoise": 1.0}},
        "10": {"class_type": "ConditioningZeroOut",
               "inputs": {"conditioning": [te_id, 0]}},
        "6": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": ["7", 0]}},
        "20": {"class_type": "VAEDecodeAudio",
               "inputs": {"samples": [sampler_id, 0], "vae": ["6", 2]}},
        "21": {"class_type": "SaveImage",
               "inputs": {"images": ["20", 0], "filename_prefix": "x"}},
    }


def _job(g, pid="tesm-pid-1234567890"):
    return types.SimpleNamespace(graph=g, pid=pid, legs=[], phase="?",
                                 state="running")


def _prep_bridge_files(gw, job, stamp=None):
    """预置 T 腿搬运段推定桥文件（cfp None 现 tag 命名：
    facade_<tag>_ts_00001_.safetensors / _ts_neg_00001_）。"""
    tag = job.pid[:12]
    bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
    os.makedirs(bridge_dir, exist_ok=True)
    made = []
    for suffix in ("_ts", "_ts_neg"):
        p = os.path.join(bridge_dir, "facade_%s%s_00001_.safetensors"
                         % (tag, suffix))
        _make_safetensors(p)
        if stamp is not None:
            gw._stamp_te_sm(p, stamp)
        made.append(p)
    return made


def _install_stubs(gw, d_sm="sm89", host_sm_map=None, aux_sm="sm120",
                   fail_aux_pick=False, cache_on=False, force_hit_none=False,
                   submit_exc=False, bridge_missing=False):
    """桩化执行腿 I/O 面（去拦后形制）：_aux_pick 按 sm 参记调用，去拦
    目标＝全部调用 sm is None；fail_aux_pick → 恒 raise（真实无宿主语义
    模拟·J-23）；submit_exc → T 腿 _submit raise RuntimeError；bridge_missing
    → 不预置搬运桥文件（搬运缺位模拟）。_host_sm 按 host 名映射。
    _host_row_sm 桩按宿主行 name 映射 sm（aux_sm）。
    返回 (calls, restore)。"""
    calls = {"submit": [], "wait": 0, "ab": 0, "passthrough": 0,
             "aux_pick": [], "b_leg": 0}
    orig = {}
    names = ("_submit", "_wait", "_aux_pick", "_pre_submit_calibrate",
             "_gauge_pre", "_weight_gauge_register", "_seg_register",
             "_seg_release", "_aux_gate_mark", "_aux_gate_release",
             "_ab_leg_b", "run_generic_ab", "run_passthrough",
             "cond_cache_switch_face", "_host_sm", "_host_row_sm",
             "_ab_save_face")
    for n in names:
        orig[n] = getattr(gw, n)

    def _fake_submit(base, graph, cid, front=False):
        if submit_exc and base == "http://aux:8188":
            raise RuntimeError("aux submit refused")
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return {"outputs": {}}

    def _fake_aux_pick(seg, preferred=None, sm=None):
        calls["aux_pick"].append({"seg": seg, "preferred": preferred,
                                  "sm": sm})
        if fail_aux_pick:
            raise RuntimeError("no alive auxiliary host declaring %s "
                               "within 120s" % seg)
        return {"url": "http://aux:8188", "name": "aux1",
                "gpu_uuid": "uuid-aux"}

    gw._submit = _fake_submit
    gw._wait = _fake_wait
    gw._aux_pick = _fake_aux_pick
    gw._pre_submit_calibrate = lambda *a, **k: None
    gw._gauge_pre = lambda *a, **k: None
    gw._weight_gauge_register = lambda *a, **k: None
    gw._seg_register = lambda *a: None
    gw._seg_release = lambda *a: None
    gw._aux_gate_mark = lambda *a: None
    gw._aux_gate_release = lambda *a: None
    gw._ab_leg_b = lambda *a, **k: calls.__setitem__(
        "b_leg", calls["b_leg"] + 1)
    gw.run_generic_ab = lambda *a, **k: calls.__setitem__(
        "ab", calls["ab"] + 1) or "ab"
    gw.run_passthrough = lambda *a, **k: calls.__setitem__(
        "passthrough", calls["passthrough"] + 1) or "passthrough"
    gw.cond_cache_switch_face = lambda: cache_on
    if force_hit_none:
        orig["cond_cache_lookup"] = getattr(gw, "cond_cache_lookup")
        gw.cond_cache_lookup = lambda fp: None
    gw._ab_save_face = lambda *a, **k: {"filename": "x.png",
                                        "subfolder": ""}

    def _fake_host_sm(host):
        if host_sm_map is not None:
            return host_sm_map.get(host)
        return d_sm if host == "dit1" else None

    def _fake_host_row_sm(h):
        if not isinstance(h, dict):
            return None
        if h.get("name") == "aux1":
            return aux_sm
        return None

    gw._host_sm = _fake_host_sm
    gw._host_row_sm = _fake_host_row_sm

    def restore():
        for n, v in orig.items():
            setattr(gw, n, v)

    return calls, restore


def _drive(gw, sr, g, recipe, lane=None, stdout_capture=False,
           **stub_kw):
    """驱动真实 run_generic_tsplit（桩化 I/O），返 (job, calls, exc,
    out)。out＝stdout 捕获文本（stdout_capture=True 时）——观测归因行
    断言消费面（N2/N5）；默认不捕获（全等/不等支由观测函数 print 落
    stdout，捕获仅 N2/N5 显式启用，零干预断言口径）。"""
    job = _job(g)
    os.makedirs(gw.EMBEDS, exist_ok=True)
    made = [] if stub_kw.get("bridge_missing") else _prep_bridge_files(gw, job)
    calls, restore = _install_stubs(gw, **stub_kw)
    import contextlib
    import io
    buf = io.StringIO()
    exc = None
    try:
        with contextlib.redirect_stdout(buf) if stdout_capture \
                else contextlib.nullcontext():
            gw.run_generic_tsplit(job, recipe, lane or
                                  {"url": "http://dit:8188", "host": "dit1"})
    except Exception as e:  # noqa: BLE001 夹具捕一切断言 raise 形
        exc = e
    finally:
        restore()
        for p in made:
            try:
                os.remove(p)
            except OSError:
                pass
    return job, calls, exc, buf.getvalue() if stdout_capture else ""


# --------------------------------------------------------------------------
# 夹具 3：异 sm 亦直通（去拦，TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1）——
# aux_sm="sm120"（T 宿主 sm120）× d_sm="sm89"：T 腿提交 1 次、D 腿提交、
# _aux_pick 恰 1 次且 sm is None、零 run_generic_ab
# --------------------------------------------------------------------------
def f3_compare_passthrough(gw, sr):
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("3a 夹具预置：ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    job, calls, exc, _out = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120")
    aux_calls = [c for c in calls["aux_pick"] if c["seg"] == "T"]
    rec("3a 异 sm 亦直通：T sm120 ≠ D sm89 → T 腿 1 次、D 腿提交、"
        "_aux_pick 恰 1 次 sm is None、零 run_generic_ab",
        exc is None
        and len([s for s in calls["submit"]
                 if s[0] == "http://aux:8188"]) == 1
        and any(s[0] == "http://dit:8188" for s in calls["submit"])
        and len(aux_calls) == 1 and aux_calls[0]["sm"] is None
        and calls["ab"] == 0,
        "exc=%r submits=%s aux_pick=%s ab=%d"
        % (exc, [s[0] for s in calls["submit"]], aux_calls, calls["ab"]))


# --------------------------------------------------------------------------
# 夹具 6：确定性 TE 处置（§3.1-6，去拦补断言）——声明 ≠ D sm 直通
# 零重跑＋归因，补 _aux_pick sm 参零传
# --------------------------------------------------------------------------
def f6_deterministic(gw, sr):
    # 确定性 TE：TE 节点换 CLIPTextEncode（非 AR 闭集），入边只 clip/text
    g = _synthetic_graph(te_class="CLIPTextEncode")
    g["13"]["inputs"] = {"clip": ["7", 0], "text": "t"}
    r, why = sr.derive(g)
    if why != "ok" or (r or {}).get("cond", {}).get("ar_te"):
        rec("6a 夹具预置：非 ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    # T 宿主 sm120 ≠ D sm89，非 ar_te → 直通零重跑（T 腿恰 1 次）
    job, calls, exc, _out = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120")
    rec("6a 确定性 TE 声明 ≠ D sm → 直通零重跑（T 腿恰 1 次）＋D 腿提交",
        exc is None
        and len([s for s in calls["submit"]
                 if s[0] == "http://aux:8188"]) == 1
        and any(s[0] == "http://dit:8188" for s in calls["submit"])
        and calls["ab"] == 0,
        "exc=%r submits=%s ab=%d" % (exc, [s[0] for s in calls["submit"]],
                                     calls["ab"]))
    rec("6b 确定性 TE：_aux_pick 全部调用 sm 参零传",
        all(c["sm"] is None for c in calls["aux_pick"])
        and len(calls["aux_pick"]) == 1,
        "aux_pick=%s" % calls["aux_pick"])


# --------------------------------------------------------------------------
# 夹具 8：缓存命中并入比对关（§3.1-8）——store 写 sm 全配方＋命中
# 侧保温件异 sm → 比对关适配重跑；索引行 sm 覆写断言
# --------------------------------------------------------------------------
def _index_doc(gw):
    with open(gw._CONDCACHE_INDEX_FILE, encoding="utf-8") as f:
        return json.load(f)


def f8_cache_hit(gw, sr):
    root = os.path.join(SCRATCH, "f8")
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    prev = (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
            gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
            gw.CONDCACHE_MAX_TOTAL_B)
    gw._CONDCACHE_INDEX_FILE = os.path.join(root, "index.json")
    gw.cond_cache_disk_free = lambda: 1 << 40
    gw.CONDCACHE_SAFETY_PAD_B = 0
    gw.CONDCACHE_MAX_ENTRIES = 100
    gw.CONDCACHE_MAX_TOTAL_B = 1 << 40
    try:
        p_pos = os.path.join(root, "facade_cfp_fp8_pos.safetensors")
        p_neg = os.path.join(root, "facade_cfp_fp8_neg.safetensors")
        _make_safetensors(p_pos)
        _make_safetensors(p_neg)
        gw._stamp_te_sm(p_pos, "sm120")
        gw._stamp_te_sm(p_neg, "sm120")
        # C-1：全部配方一律写 sm（确定性 TE 配方亦写）——sm 在位断言
        ok = gw.cond_cache_store("fp8", {"positive": p_pos, "negative": p_neg},
                                 16, sm="sm120")
        ent = (_index_doc(gw).get("entries") or {}).get("fp8") or {}
        rec("8a 索引行 sm 全部配方一律写（不分流）",
            ok and ent.get("sm") == "sm120", "ent=%s" % ent)
        rec("8b sm 缺位不写 sm 键（存量形制零漂移）",
            gw.cond_cache_store("fp8b", {"positive": p_pos}, 8)
            and "sm" not in (_index_doc(gw).get("entries") or {})
            .get("fp8b", {}), "")
        # P2 守卫：sm=None 覆写保留既有 sm 键（不丢旧观测值）
        # 以 fp8d 旧值 sm120 条目重写一次 sm=None → 保留 sm120。
        # 预置 fp8d 条目 sm=sm120（sm=None 覆写前旧值）
        _w_pos = os.path.join(root, "warm_fp8d_pos.safetensors")
        _w_neg = os.path.join(root, "warm_fp8d_neg.safetensors")
        _make_safetensors(_w_pos)
        _make_safetensors(_w_neg)
        gw._stamp_te_sm(_w_pos, "sm120")
        gw._stamp_te_sm(_w_neg, "sm120")
        gw.cond_cache_store("fp8d", {"positive": _w_pos,
                            "negative": _w_neg}, 16, sm="sm120")
        rec("8e P2 守卫：sm=None 覆写保留既有条目 sm 键",
            gw.cond_cache_store("fp8d", {"positive": p_pos}, 8, sm=None)
            and (_index_doc(gw).get("entries") or {}).get("fp8d", {}).get("sm") == "sm120", "")
    finally:
        (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
         gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
         gw.CONDCACHE_MAX_TOTAL_B) = prev


# --------------------------------------------------------------------------
# 夹具 9：预防层回归（§3.1-9，去拦后）——闭集命中、cond_stale 自愈、
# _aux_pick 无 sm 实参注册序取首（9f/9h/9i/9k 钉定/炸穿断言已退役）
# --------------------------------------------------------------------------
def f9_prevention(gw, sr):
    # 闭集命中：AR_TE_CLASSES 六枚齐全
    rec("9a AR_TE_CLASSES 六枚闭集齐全",
        set(sr.AR_TE_CLASSES) == {
            "MiniMaxMusic3TextEncode", "TextEncodeAceStepAudio1.5",
            "YuE2GenerateABC", "YuE2GenerateMusic",
            "TextGenerateV2", "TextGenerate"}, "got=%s" % sorted(
                sr.AR_TE_CLASSES))
    g = _synthetic_graph()
    r, why = sr.derive(g)
    rec("9b cond_split_info ar_te=True（MiniMaxMusic3TextEncode 在 closure）",
        why == "ok" and (r or {}).get("cond", {}).get("ar_te") is True,
        "cond=%s" % (r or {}).get("cond"))
    g2 = _synthetic_graph(te_class="CLIPTextEncode")
    r2, why2 = sr.derive(g2)
    rec("9c 非 AR 类 TE → ar_te=False",
        why2 == "ok" and (r2 or {}).get("cond", {}).get("ar_te") is False,
        "cond=%s" % (r2 or {}).get("cond"))
    # cond_stale 自愈：现形 ar_te=True × 旧配方缺 ar_te → True；缺位按
    # False 恒等防抖动（非 AR 图现形 False × 旧配方缺位 → False）
    rec("9d cond_stale ar_te 对拍：现形 True × 存量缺位 → True（自愈）",
        sr.cond_stale(g, {"cut": r["cut"],
                          "cond": {k: v for k, v in r["cond"].items()
                                   if k != "ar_te"},
                          "_diag": r["_diag"]}) is True, "")
    rec("9e cond_stale 缺位按 False 防抖动：现形 False × 存量缺位 → False",
        sr.cond_stale(g2, {"cut": r2["cut"],
                           "cond": {k: v for k, v in r2["cond"].items()
                                    if k != "ar_te"},
                           "_diag": r2["_diag"]}) is False, "")
    # _aux_candidates / _aux_pick sm 过滤（_HOSTS / _PROF 注入合成档案）
    prev = (gw._HOSTS, gw._PROF, gw._profile_refresh, gw._lane_alive,
            gw._AUX_WAIT_TIMEOUT_S)
    gw._HOSTS = [
        {"name": "t120", "url": "http://t120:8188", "services": ["T"],
         "gpu_uuid": "uuid-120"},
        {"name": "t89", "url": "http://t89:8188", "services": ["T"],
         "gpu_uuid": "uuid-89"},
        {"name": "tnosm", "url": "http://tnosm:8188", "services": ["T"]},
    ]
    gw._PROF = {"gpus": [{"uuid": "uuid-120", "sm": "sm120"},
                         {"uuid": "uuid-89", "sm": "sm89"}]}
    gw._profile_refresh = lambda: None
    gw._lane_alive = lambda url: True
    gw._AUX_WAIT_TIMEOUT_S = 0.01
    try:
        # 去拦后唯一在用形制：T 安置统一 _aux_pick("T") 无 sm 参
        # （_aux_candidates / _aux_pick 的 sm 参本体保留零改、执行面零
        # 调用）。9f/9h/9i/9k（sm 过滤/炸穿行为断言）随钉定退役整格删。
        rec("9g _aux_candidates sm=None 零过滤（不钉死）——去拦后唯一在用形制",
            [h["name"] for h in gw._aux_candidates("T")] == ["t120", "t89",
                                                             "tnosm"], "")
        rec("9j _aux_pick sm=None → preferred 复用现行语义——去拦后唯一在用形制",
            gw._aux_pick("T", preferred=gw._HOSTS[0])["name"] == "t120", "")
        rec("9l _aux_pick 无 sm 实参 → 注册序取首个存活 T 宿主（t120）",
            gw._aux_pick("T")["name"] == "t120", "")
    finally:
        gw._HOSTS, gw._PROF, gw._profile_refresh, gw._lane_alive, \
            gw._AUX_WAIT_TIMEOUT_S = prev


# --------------------------------------------------------------------------
# 新增去拦夹具 N1-N5（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1 §三.1）
# --------------------------------------------------------------------------
def _cache_env(gw, root):
    """缓存垫点（f8 同形）：索引文件/盘读数/上限全垫，返 prev 还原元组。"""
    prev = (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
            gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
            gw.CONDCACHE_MAX_TOTAL_B)
    gw._CONDCACHE_INDEX_FILE = os.path.join(root, "index.json")
    gw.cond_cache_disk_free = lambda: 1 << 40
    gw.CONDCACHE_SAFETY_PAD_B = 0
    gw.CONDCACHE_MAX_ENTRIES = 100
    gw.CONDCACHE_MAX_TOTAL_B = 1 << 40
    return prev


def _cache_restore(gw, prev):
    (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
     gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
     gw.CONDCACHE_MAX_TOTAL_B) = prev


def _seed_warm_unstamped(gw, sr, g, r, root, fp, caption="t"):
    """预置无盖章保温件（2a89 等价）+ 索引行（sm 键留旧值 sm89）；
    返 (fp, [w_pos, w_neg])。"""
    w_pos = os.path.join(root, "warm_%s_pos.safetensors" % fp)
    w_neg = os.path.join(root, "warm_%s_neg.safetensors" % fp)
    _make_safetensors(w_pos)
    _make_safetensors(w_neg)
    gw.cond_cache_store(fp, {"positive": w_pos, "negative": w_neg}, 16,
                        sm="sm89")
    return fp, [w_pos, w_neg]


def f_n1_unhit_hetero(gw, sr):
    root = os.path.join(SCRATCH, "n1")
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    prev = _cache_env(gw, root)
    try:
        g = _synthetic_graph()
        r, why = sr.derive(g)
        if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
            rec("N1a 夹具预置：ar_te 配方派生", False,
                "why=%s cond=%s" % (why, (r or {}).get("cond")))
            return
        # 未命中路 T 腿实投（缓存面关＝cfp None tag 命名，与预置桥文件
        # 同形；命中侧直投已由 N2 覆盖）。
        # 预置 D 段 _ab_save_face 桩返回值 x.png 落盘件 → 走 _ab_leg_b。
        os.makedirs(gw.COMFY_OUT, exist_ok=True)
        os.makedirs(gw.COMFY_IN, exist_ok=True)
        with open(os.path.join(gw.COMFY_OUT, "x.png"), "wb") as _f:
            _f.write(b"png")
        job, calls, exc, _out = _drive(
            gw, sr, g, r, d_sm="sm89", aux_sm="sm120")
        order = [s[0] for s in calls["submit"]]
        aux_calls = [c for c in calls["aux_pick"] if c["seg"] == "T"]
        rec("N1a 未命中异 sm 直投：T→2001/D→1101/B→3001 顺序、零 raise、"
            "零 run_generic_ab",
            exc is None and order == ["http://aux:8188",
                                      "http://dit:8188"]
            and calls["b_leg"] == 1 and calls["ab"] == 0,
            "exc=%r order=%s b_leg=%d ab=%d"
            % (exc, order, calls["b_leg"], calls["ab"]))
        rec("N1b 未命中异 sm：_aux_pick 恰 1 次且 sm is None",
            len(aux_calls) == 1 and aux_calls[0]["sm"] is None,
            "aux_pick=%s" % aux_calls)
    finally:
        _cache_restore(gw, prev)


def f_n2_hit_unstamped(gw, sr):
    """N2 命中直投（无盖章条目，2a89 自测等价）：缓存命中、保温件无
    te_sm、ar_te 配方、D sm89 → T 腿零提交、D 腿提交、observe missing
    归因行。"""
    root = os.path.join(SCRATCH, "n2")
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    prev = _cache_env(gw, root)
    try:
        g = _synthetic_graph()
        r, why = sr.derive(g)
        if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
            rec("N2a 夹具预置：ar_te 配方派生", False,
                "why=%s cond=%s" % (why, (r or {}).get("cond")))
            return
        fp = sr.cond_fingerprint(g, r["cond"])
        if not fp:
            rec("N2a 夹具预置：cfp 非空", False, "cfp=None")
            return
        _seed_warm_unstamped(gw, sr, g, r, root, fp)
        # 预置 D 段 _ab_save_face 桩返回值 x.png 落盘件 → 走 _ab_leg_b。
        os.makedirs(gw.COMFY_OUT, exist_ok=True)
        os.makedirs(gw.COMFY_IN, exist_ok=True)
        with open(os.path.join(gw.COMFY_OUT, "x.png"), "wb") as _f:
            _f.write(b"png")
        job, calls, exc, out = _drive(
            gw, sr, g, r, d_sm="sm89", aux_sm="sm120", cache_on=True,
            stdout_capture=True)
        rec("N2a 命中直投无盖章条目：T 腿零提交、D 腿提交、零 raise、"
            "零 run_generic_ab",
            exc is None
            and not any(s[0] == "http://aux:8188" for s in calls["submit"])
            and any(s[0] == "http://dit:8188" for s in calls["submit"])
            and calls["b_leg"] == 1 and calls["ab"] == 0,
            "exc=%r submits=%s b_leg=%d ab=%d"
            % (exc, [s[0] for s in calls["submit"]], calls["b_leg"],
               calls["ab"]))
        rec("N2b 命中直投：_aux_pick 零调用",
            calls["aux_pick"] == [], "aux_pick=%s" % calls["aux_pick"])
        rec("N2c 命中直投：观测行 observe missing 落盘（甲形）",
            "te-sm-adapt observe missing" in out, "out=%r" % out[-300:])
    finally:
        _cache_restore(gw, prev)


def f_n3_fallback(gw, sr):
    """N3 搬运缺位 / T submit RuntimeError → run_generic_ab 恰 1 次，
    ar_te 与否同形。"""
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("N3a 夹具预置：ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    job, calls, exc, _out = _drive(gw, sr, g, r, d_sm="sm89",
                                   aux_sm="sm120", bridge_missing=True)
    rec("N3a 搬运缺位 → run_generic_ab 恰 1 次（零 raise、零 D 腿提交）",
        exc is None and calls["ab"] == 1
        and not any(s[0] == "http://dit:8188" for s in calls["submit"]),
        "exc=%r ab=%d submits=%s" % (exc, calls["ab"],
                                     [s[0] for s in calls["submit"]]))
    job, calls, exc, _out = _drive(gw, sr, g, r, d_sm="sm89",
                                   aux_sm="sm120", submit_exc=True)
    rec("N3b T submit RuntimeError → run_generic_ab 恰 1 次（零 raise）",
        exc is None and calls["ab"] == 1
        and not any(s[0] == "http://dit:8188" for s in calls["submit"]),
        "exc=%r ab=%d submits=%s" % (exc, calls["ab"],
                                     [s[0] for s in calls["submit"]]))
    g2 = _synthetic_graph(te_class="CLIPTextEncode")
    g2["13"]["inputs"] = {"clip": ["7", 0], "text": "t"}
    r2, why2 = sr.derive(g2)
    if why2 == "ok" and not (r2 or {}).get("cond", {}).get("ar_te"):
        job, calls, exc, _out = _drive(gw, sr, g2, r2, d_sm="sm89",
                                       aux_sm="sm120", bridge_missing=True)
        rec("N3c 非 ar_te 搬运缺位 → run_generic_ab 恰 1 次（同形）",
            exc is None and calls["ab"] == 1,
            "exc=%r ab=%d" % (exc, calls["ab"]))


def f_n4_sm_arg_zero(gw, sr):
    """N4 sm= 实参归零：覆盖 N1/N2 形制（未命中 / 命中）两路，全部
    _aux_pick 调用 sm is None（源级 grep 断言由 QA 复跑）。"""
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("N4a 夹具预置：ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    job, calls, exc, _out = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120")
    rec("N4a 未命中路：_aux_pick 全部调用 sm is None",
        exc is None and calls["aux_pick"]
        and all(c["sm"] is None for c in calls["aux_pick"]),
        "aux_pick=%s exc=%r" % (calls["aux_pick"], exc))
    # 命中路复用 N2 垫点（独立 root，避免污染 N2 索引行）
    root = os.path.join(SCRATCH, "n4")
    shutil.rmtree(root, ignore_errors=True)
    os.makedirs(root)
    prev = _cache_env(gw, root)
    try:
        fp = sr.cond_fingerprint(g, r["cond"])
        if not fp:
            rec("N4b 夹具预置：cfp 非空", False, "cfp=None")
            return
        _seed_warm_unstamped(gw, sr, g, r, root, fp)
        job, calls, exc, _out = _drive(
            gw, sr, g, r, d_sm="sm89", aux_sm="sm120", cache_on=True)
        rec("N4b 命中路：_aux_pick 零调用（sm= 实参归零）",
            exc is None and calls["aux_pick"] == [],
            "aux_pick=%s exc=%r" % (calls["aux_pick"], exc))
    finally:
        _cache_restore(gw, prev)


def f_n5_observe_side_effect_free(gw, sr):
    """N5 甲形观测零副作用：异 sm 直驱 _te_sm_observe → 返回 None、零
    递归（run_generic_tsplit 桩计数 0）、零删件（cond_dst 文件在位）；
    观测调用现位（rewrite_arch_suffix 与 _gauge_pre 之间）经源级 grep
    由 QA 席复跑。"""
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("N5a 夹具预置：ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    d = os.path.join(SCRATCH, "n5")
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    p_pos = os.path.join(d, "pos.safetensors")
    p_neg = os.path.join(d, "neg.safetensors")
    _make_safetensors(p_pos)
    _make_safetensors(p_neg)
    gw._stamp_te_sm(p_pos, "sm120")
    gw._stamp_te_sm(p_neg, "sm120")
    orig = (gw.run_generic_tsplit, gw._host_sm)
    gw.run_generic_tsplit = lambda *a, **k: calls.__setitem__(
        "recursive", calls["recursive"] + 1)
    calls = {"recursive": 0}
    gw._host_sm = lambda host: "sm89" if host == "dit1" else None
    try:
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ret = gw._te_sm_observe(
                _job(g), r, {"url": "http://dit:8188", "host": "dit1"},
                [p_pos, p_neg], True)
        out = buf.getvalue()
    finally:
        gw.run_generic_tsplit, gw._host_sm = orig
    rec("N5a 异 sm 直驱观测：返回 None、零递归、零删件",
        ret is None and calls["recursive"] == 0
        and os.path.isfile(p_pos) and os.path.isfile(p_neg),
        "ret=%r recursive=%d exists=%s/%s"
        % (ret, calls["recursive"], os.path.isfile(p_pos),
           os.path.isfile(p_neg)))
    rec("N5b 异 sm 直驱观测：drift 归因行落盘",
        "te-sm-adapt observe drift" in out, "out=%r" % out)
    # 缺失声明直驱：未盖章件 → observe missing，仍返 None
    _make_safetensors(p_pos)
    _make_safetensors(p_neg)
    gw._host_sm = lambda host: "sm89" if host == "dit1" else None
    try:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ret = gw._te_sm_observe(
                _job(g), r, {"url": "http://dit:8188", "host": "dit1"},
                [p_pos, p_neg], True)
        out = buf.getvalue()
    finally:
        gw._host_sm = orig[1]
    rec("N5c 缺失声明直驱观测：返回 None、missing 归因行落盘",
        ret is None and "te-sm-adapt observe missing" in out,
        "ret=%r out=%r" % (ret, out))


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH)
    os.environ.setdefault("COMFY_ROOT", os.path.join(SCRATCH, "comfy_root"))
    os.environ.setdefault("GATEWAY_WORK", os.path.join(SCRATCH, "work"))
    os.environ.setdefault("GATEWAY_PROFILE",
                          os.path.join(SCRATCH, "no_such_profile.json"))
    os.makedirs(os.path.join(SCRATCH, "comfy_root"), exist_ok=True)
    try:
        import split_gateway as gw
        import split_rules as sr
    except ImportError as exc:
        rec("装载 split_gateway（宿主解释器口径·缺 aiohttp/yaml 如实红）",
            False, "%s" % exc)
        return 1
    f1_stamp_readable(gw)
    f2_read_missing(gw)
    f3_compare_passthrough(gw, sr)
    f6_deterministic(gw, sr)
    f8_cache_hit(gw, sr)
    f9_prevention(gw, sr)
    f_n1_unhit_hetero(gw, sr)
    f_n2_hit_unstamped(gw, sr)
    f_n3_fallback(gw, sr)
    f_n4_sm_arg_zero(gw, sr)
    f_n5_observe_side_effect_free(gw, sr)
    # 尾段自清尽力而为：删除确认面拒绝（bulk-delete 守卫）不炸出口，
    # 计数与出口码只认断言面。
    try:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    except Exception:
        pass
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS),
                                             len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

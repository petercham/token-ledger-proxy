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

装载口径：宿主解释器 C:/Work/ComfyUI-cu130/python/python.exe（缺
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
                   rerun_aux_sm=None, fail_rerun=False, leak_first=False,
                   cache_on=False, force_hit_none=False):
    """桩化执行腿 I/O 面；_aux_pick 按 sm 参记调用：sm 在位且 != aux_sm
    时炸 RuntimeError（无同 sm 候选）；_te_sm_rerun 调用（sm==d_sm）
    时返 rerun_aux_sm 宿主（默认 d_sm）。_host_sm 按 host 名映射。
    _host_row_sm 桩按宿主行 name 映射 sm（aux_sm / rerun_aux_sm）。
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
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return {"outputs": {}}

    leak_state = {"first": True}

    def _fake_aux_pick(seg, preferred=None, sm=None):
        calls["aux_pick"].append({"seg": seg, "preferred": preferred,
                                  "sm": sm})
        if leak_first and leak_state["first"] and sm == d_sm:
            # 预防层漏网模拟：初次安置按 D sm 钉定却返异架构宿主
            leak_state["first"] = False
            return {"url": "http://leak:8188", "name": "leak1",
                    "gpu_uuid": "uuid-leak"}
        if fail_rerun and sm == d_sm:
            raise RuntimeError("no alive auxiliary host declaring %s "
                               "within 120s" % seg)
        if sm is not None and sm != aux_sm and sm != rerun_aux_sm:
            raise RuntimeError("no alive auxiliary host declaring %s "
                               "within 120s" % seg)
        if sm == d_sm and rerun_aux_sm is not None:
            return {"url": "http://rerun:8188", "name": "rerun1",
                    "gpu_uuid": "uuid-rerun"}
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
        if h.get("name") == "rerun1":
            return rerun_aux_sm or d_sm
        if h.get("name") == "leak1":
            return "sm120" if aux_sm is None else aux_sm
        if h.get("name") == "aux1":
            return aux_sm
        return None

    gw._host_sm = _fake_host_sm
    gw._host_row_sm = _fake_host_row_sm

    def restore():
        for n, v in orig.items():
            setattr(gw, n, v)

    return calls, restore


def _drive8d(gw, sr, g, recipe, job, d_sm="sm89", aux_sm="sm120",
             rerun_aux_sm="sm89", fail_rerun=False, made=None, cfp=None):
    """8d 专用驱动：开缓存面（cond_cache_switch_face=True）+ 强制
    hit=None（命中侧场景：保温件声明异于 D sm 触发比对关适配重跑）。
    递归腿真走 cond_fingerprint → cfp 非空 → 搬运盖章 → 分叉② 真
    cond_cache_store 写索引行（桩不替换 cond_cache_store / lookup
    真值面：hit=None 由桩覆写 cond_cache_lookup 恒 None，store /
    cond_cache_disk_free / 索引文件沿 f8 的真实垫点）。返
    (calls, gate_exc)。_submit 桩内按 cfp 重写推定桥文件（模拟宿主
    T 腿落盘，预清理腿已点删预置件）。"""
    calls, restore = _install_stubs(
        gw, d_sm=d_sm, aux_sm=aux_sm, rerun_aux_sm=rerun_aux_sm,
        fail_rerun=fail_rerun, cache_on=True, force_hit_none=True)
    if cfp:

        def _submit_rewrite(base, graph, cid, front=False):
            pid = "pid-%d" % (len(calls["submit"]) + 1)
            calls["submit"].append((base, graph))
            if base == "http://rerun:8188":
                bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
                os.makedirs(bridge_dir, exist_ok=True)
                for suffix in ("_ts", "_ts_neg"):
                    _make_safetensors(os.path.join(
                        bridge_dir, "facade_cfp_%s%s_00001_.safetensors"
                        % (cfp, suffix)))
            return pid

        gw._submit = _submit_rewrite
    gate_exc = None
    try:
        gw._te_sm_compare_gate(job, recipe,
                               {"url": "http://dit:8188", "host": "dit1"},
                               job.cond_dst, True)
    except Exception as exc:  # noqa: BLE001 夹具捕一切断言 raise 形
        gate_exc = exc
    finally:
        restore()
    return calls, gate_exc


def _drive(gw, sr, g, recipe, lane=None, **stub_kw):
    """驱动真实 run_generic_tsplit（桩化 I/O），返 (job, calls, exc)。"""
    job = _job(g)
    os.makedirs(gw.EMBEDS, exist_ok=True)
    made = _prep_bridge_files(gw, job)
    calls, restore = _install_stubs(gw, **stub_kw)
    exc = None
    try:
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
    return job, calls, exc


# --------------------------------------------------------------------------
# 夹具 3：比对关直通（§3.1-3）——声明全等 D sm → 零重跑、T 腿提交 1 次
# --------------------------------------------------------------------------
def f3_compare_passthrough(gw, sr):
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("3a 夹具预置：ar_te 配方派生", False,
            "why=%s cond=%s" % (why, (r or {}).get("cond")))
        return
    # T 宿主 sm 与 D sm 全等（aux_sm == d_sm）→ 预防层钉定 + 盖章全等
    job, calls, exc = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm89")
    t_submits = [s for s in calls["submit"] if s[0] == "http://aux:8188"]
    rec("3a 比对关直通：声明全等 D sm → 零重跑、T 腿提交 1 次、D 腿提交",
        exc is None and len(t_submits) == 1
        and any(s[0] == "http://dit:8188" for s in calls["submit"])
        and calls["ab"] == 0,
        "exc=%r n_submit=%d ab=%d" % (exc, len(calls["submit"]), calls["ab"]))


# --------------------------------------------------------------------------
# 夹具 4：比对不等触发适配重跑（§3.1-4）
# --------------------------------------------------------------------------
def f4_mismatch_adapt_rerun(gw, sr):
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("4a 夹具预置：ar_te 配方派生", False, "why=%s" % why)
        return
    # 预防层漏网模拟：初次 _aux_pick 按 D sm 钉定却返异架构宿主
    # （leak1，sm120），比对关触发适配重跑 → sm=D sm（sm89）调
    # _aux_pick → rerun1（sm89）→ 盖章全等 → D 腿提交在重跑之后。
    job, calls, exc = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120",
                             rerun_aux_sm="sm89", leak_first=True)
    aux_calls = [c for c in calls["aux_pick"] if c["seg"] == "T"]
    rec("4a 比对不等触发适配重跑：sm=D sm 的 _aux_pick 调用在位",
        exc is None
        and any(c["sm"] == "sm89" for c in aux_calls)
        and len(aux_calls) == 2,
        "exc=%r aux_pick=%s" % (exc, aux_calls))
    rec("4b D 腿提交在比对关/重跑之后（T 腿提交 2 次：漏网＋重跑；D 恰 1 次）",
        exc is None
        and len([s for s in calls["submit"]
                 if s[0] in ("http://leak:8188", "http://rerun:8188")]) == 2
        and len([s for s in calls["submit"]
                 if s[0] == "http://dit:8188"]) == 1
        and calls["ab"] == 0,
        "exc=%r submits=%s ab=%d" % (exc, [s[0] for s in calls["submit"]],
                                     calls["ab"]))


# --------------------------------------------------------------------------
# 夹具 5：炸穿（§3.1-5）——重跑后声明仍不等/无同 sm 候选 → raise
# --------------------------------------------------------------------------
def f5_bang(gw, sr):
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok":
        rec("5a 夹具预置", False, "why=%s" % why)
        return
    # 重跑无同 sm 候选：fail_rerun → _aux_pick(sm=d_sm) raise 炸穿
    job, calls, exc = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120",
                             fail_rerun=True)
    rec("5a 无同 sm 候选 → raise、零 D 腿提交、零 run_generic_ab",
        exc is not None and isinstance(exc, RuntimeError)
        and not any(s[0] == "http://dit:8188" for s in calls["submit"])
        and calls["ab"] == 0,
        "exc=%r submits=%s ab=%d" % (exc, [s[0] for s in calls["submit"]],
                                     calls["ab"]))


# --------------------------------------------------------------------------
# 夹具 6：确定性 TE 处置（§3.1-6）——声明 ≠ D sm 直通零重跑＋归因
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
    job, calls, exc = _drive(gw, sr, g, r, d_sm="sm89", aux_sm="sm120")
    rec("6a 确定性 TE 声明 ≠ D sm → 直通零重跑（T 腿恰 1 次）＋D 腿提交",
        exc is None
        and len([s for s in calls["submit"]
                 if s[0] == "http://aux:8188"]) == 1
        and any(s[0] == "http://dit:8188" for s in calls["submit"])
        and calls["ab"] == 0,
        "exc=%r submits=%s ab=%d" % (exc, [s[0] for s in calls["submit"]],
                                     calls["ab"]))


# --------------------------------------------------------------------------
# 夹具 7：AR_TE 声明缺失（§3.1-7）——先重跑 1 次；仍缺失 → 炸穿
# --------------------------------------------------------------------------
def f7_ar_missing(gw, sr):
    g = _synthetic_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond", {}).get("ar_te"):
        rec("7a 夹具预置：ar_te 配方派生", False, "why=%s" % why)
        return
    # 初次 T 宿主 sm 缺位（leak1，aux_sm=None → _host_row_sm None）→
    # 搬运不盖章 → 声明缺失 → 比对关适配重跑 → rerun1（sm89）盖章全等
    # → D 腿提交
    job, calls, exc = _drive(gw, sr, g, r, d_sm="sm89", aux_sm=None,
                             rerun_aux_sm="sm89", leak_first=True)
    rec("7a AR_TE 声明缺失 → 先重跑 1 次，盖章全等后 D 腿提交",
        exc is None
        and len([s for s in calls["submit"]
                 if s[0] in ("http://leak:8188", "http://rerun:8188")]) == 2
        and len([s for s in calls["submit"]
                 if s[0] == "http://dit:8188"]) == 1
        and calls["ab"] == 0,
        "exc=%r submits=%s ab=%d" % (exc, [s[0] for s in calls["submit"]],
                                     calls["ab"]))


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
        # 命中侧：保温件声明 sm120 ≠ D sm89（ar_te）→ 适配重跑路径。
        # 以 _te_sm_compare_gate 直驱：cond_dst 预置异 sm 盖章件，_host_sm
        # 桩返 D sm89，递归 run_generic_tsplit 桩化（T 腿 _aux_pick
        # sm=sm89 返 rerun1 sm89、搬运段预置桥文件、D 腿提交）。
        d = os.path.join(root, "hit")
        os.makedirs(d)
        dst_pos = os.path.join(d, "facade_cfp_fp8_pos.safetensors")
        dst_neg = os.path.join(d, "facade_cfp_fp8_neg.safetensors")
        shutil.copyfile(p_pos, dst_pos)
        shutil.copyfile(p_neg, dst_neg)
        # 递归腿需 EMBEDS 搬运目标与推定桥文件：预置以 cfp None 现 tag
        # 命名（cond_cache_switch_face 桩返 False → cfp None → tag 命名）。
        g8 = _synthetic_graph()
        r8, why8 = sr.derive(g8)
        if why8 != "ok" or not (r8 or {}).get("cond", {}).get("ar_te"):
            rec("8c 夹具预置：ar_te 配方派生", False, "why=%s" % why8)
            return
        job = _job(g8, pid="tesm-hit-1234567890")
        os.makedirs(gw.EMBEDS, exist_ok=True)
        made = _prep_bridge_files(gw, job)
        calls, restore = _install_stubs(gw, d_sm="sm89", aux_sm="sm120",
                                        rerun_aux_sm="sm89")
        try:
            gw._te_sm_compare_gate(job, r8,
                                   {"url": "http://dit:8188", "host": "dit1"},
                                   [dst_pos, dst_neg], True)
        except Exception as exc:  # noqa: BLE001
            gate_exc = exc
        else:
            gate_exc = None
        finally:
            restore()
            for p in made:
                try:
                    os.remove(p)
                except OSError:
                    pass
        rec("8c 命中侧保温件声明 ≠ D sm → 比对关适配重跑（T 腿重跑提交"
            " 在位、D 腿提交）",
            gate_exc is None
            and any(c["sm"] == "sm89" for c in calls["aux_pick"])
            and len([s for s in calls["submit"]
                     if s[0] == "http://rerun:8188"]) >= 1
            and any(s[0] == "http://dit:8188" for s in calls["submit"]),
            "gate_exc=%r aux_pick=%s submits=%s"
            % (gate_exc, calls["aux_pick"], [s[0] for s in calls["submit"]]))
        # ---- 8d：命中侧适配重跑后索引行 sm 覆写（票 §3.1-8 / C-4）----
        # 驱动方式（原文）：开缓存面（cond_cache_switch_face=True 桩）+
        # 强制 hit=None（cond_cache_lookup 桩恒 None），直驱
        # _te_sm_compare_gate 异 sm 盖章 cond_dst → 适配重跑递归腿真走
        # cond_fingerprint → cfp 非空 → 搬运盖章 → 分叉② 真
        # cond_cache_store 写索引行（store 未被桩化，_CONDCACHE_INDEX_FILE
        # / cond_cache_disk_free 沿本格真实垫点）→ 重跑后读回索引核对
        # sm 覆写为重跑实际宿主 sm（sm89）且保温件头部声明全等；
        # 炸穿分支（fail_rerun）断言索引行保持旧值（零覆写）。
        def _8d_index_sm(fp):
            return (_index_doc(gw).get("entries") or {}).get(fp, {}).get("sm")

        def _8d_warm(fp, sm):
            """预置同 fp 保温件（声明 sm 盖章）+ 索引行 sm=sm 旧值。"""
            w_pos = os.path.join(root, "warm_%s_pos.safetensors" % fp)
            w_neg = os.path.join(root, "warm_%s_neg.safetensors" % fp)
            _make_safetensors(w_pos)
            _make_safetensors(w_neg)
            gw._stamp_te_sm(w_pos, sm)
            gw._stamp_te_sm(w_neg, sm)
            gw.cond_cache_store(fp, {"positive": w_pos, "negative": w_neg},
                                16, sm=sm)
            return [w_pos, w_neg]

        def _8d_drive(fp, fail_rerun=False):
            # 异 sm 保温件声明（sm120）触发比对关适配重跑；重跑走真
            # 分叉② 写索引行（cfp 非空）。桥文件以现 tag 命名预置。
            g_d = _synthetic_graph()
            r_d, why_d = sr.derive(g_d)
            if why_d != "ok" or not (r_d or {}).get("cond", {}).get("ar_te"):
                rec("8d 夹具预置：ar_te 配方派生", False, "why=%s" % why_d)
                return None, None
            cfp = sr.cond_fingerprint(g_d, r_d["cond"])
            if not cfp:
                rec("8d 夹具预置：cfp 非空（缓存面可达）", False, "cfp=None")
                return None, None
            job_d = _job(g_d, pid="tesm-8d-%s" % fp)
            job_d.cond_dst = _8d_warm(fp, "sm120")
            # 搬运段推定桥文件：cfp 非空 → 缓存命名 facade_cfp_<fp>_ts
            os.makedirs(gw.EMBEDS, exist_ok=True)
            bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
            os.makedirs(bridge_dir, exist_ok=True)
            made_d = []
            for suffix in ("_ts", "_ts_neg"):
                p = os.path.join(
                    bridge_dir, "facade_cfp_%s%s_00001_.safetensors"
                    % (cfp, suffix))
                _make_safetensors(p)
                made_d.append(p)
            calls_d, gate_exc_d = _drive8d(
                gw, sr, g_d, r_d, job_d, fail_rerun=fail_rerun,
                made=made_d, cfp=cfp)
            for p in made_d:
                try:
                    os.remove(p)
                except OSError:
                    pass
            return cfp, (calls_d, gate_exc_d)

        # 成功分支：适配重跑后索引行 sm 覆写为重跑实际宿主 sm（sm89）
        # 且保温件头部声明全等
        cfp8d, res8d = _8d_drive("fp8d")
        if res8d is not None:
            calls_d, gate_exc_d = res8d
            ent_d = (_index_doc(gw).get("entries") or {}).get(cfp8d) or {}
            keep_d = ent_d.get("keys") or {}
            decl_ok = (gw._read_te_sm(keep_d["positive"]) == "sm89"
                       and gw._read_te_sm(keep_d["negative"]) == "sm89")
            rec("8d 命中侧适配重跑成功：索引行 sm 覆写为重跑实际宿主 sm"
                "（sm89）且保温件头部声明全等",
                gate_exc_d is None
                and _8d_index_sm(cfp8d) == "sm89"
                and decl_ok
                and len([s for s in calls_d["submit"]
                         if s[0] == "http://rerun:8188"]) >= 1
                and any(s[0] == "http://dit:8188" for s in calls_d["submit"]),
                "gate_exc=%r ent=%s decl_ok=%s submits=%s"
                % (gate_exc_d, ent_d, decl_ok,
                   [s[0] for s in calls_d["submit"]]))
        # 炸穿分支：重跑无同 sm 候选 → raise，索引行保持旧值（零覆写）
        # 同图 cfp 与成功分支相同（已写 sm89）——改一字 caption 生成
        # 独立 cfp（指纹含文本面），先以 sm120 预置该 cfp 旧索引行，
        # fail_rerun 时递归腿 T 段 raise 不进 store，断言该 cfp 索引行
        # sm 仍 sm120（零覆写）＋零 D 腿提交＋零 run_generic_ab。
        g_d2 = _synthetic_graph()
        g_d2["13"]["inputs"]["caption"] = "t-bang"
        r_d2, why_d2 = sr.derive(g_d2)
        cfp8d2 = sr.cond_fingerprint(g_d2, r_d2["cond"]) if r_d2 else None
        if why_d2 != "ok" or not cfp8d2 or cfp8d2 == cfp8d:
            rec("8d 炸穿分支夹具预置：独立 cfp", False,
                "why=%s cfp=%s cfp8d=%s" % (why_d2, cfp8d2, cfp8d))
        else:
            _8d_warm(cfp8d2, "sm120")
            job_d2 = _job(g_d2, pid="tesm-8dbang")
            job_d2.cond_dst = _8d_warm(cfp8d2, "sm120")
            os.makedirs(gw.EMBEDS, exist_ok=True)
            bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
            os.makedirs(bridge_dir, exist_ok=True)
            made_d2 = []
            for suffix in ("_ts", "_ts_neg"):
                p = os.path.join(
                    bridge_dir, "facade_cfp_%s%s_00001_.safetensors"
                    % (cfp8d2, suffix))
                _make_safetensors(p)
                made_d2.append(p)
            calls_d2, gate_exc_d2 = _drive8d(
                gw, sr, g_d2, r_d2, job_d2, fail_rerun=True,
                made=made_d2, cfp=cfp8d2)
            for p in made_d2:
                try:
                    os.remove(p)
                except OSError:
                    pass
            rec("8d 炸穿分支：索引行 sm 保持旧值（零覆写）",
                gate_exc_d2 is not None
                and _8d_index_sm(cfp8d2) == "sm120"
                and not any(s[0] == "http://dit:8188"
                            for s in calls_d2["submit"])
                and calls_d2["ab"] == 0,
                "gate_exc=%r index_sm=%r submits=%s ab=%d"
                % (gate_exc_d2, _8d_index_sm(cfp8d2),
                   [s[0] for s in calls_d2["submit"]], calls_d2["ab"]))
        # P2 守卫：sm=None 覆写保留既有 sm 键（不丢旧观测值）
        # 以 fp8d 旧值 sm120 条目重写一次 sm=None → 保留 sm120。
        _8d_warm("fp8d", "sm120")
        rec("8e P2 守卫：sm=None 覆写保留既有条目 sm 键",
            gw.cond_cache_store("fp8d", {"positive": p_pos}, 8, sm=None)
            and _8d_index_sm("fp8d") == "sm120", "")
    finally:
        (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
         gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
         gw.CONDCACHE_MAX_TOTAL_B) = prev


# --------------------------------------------------------------------------
# 夹具 9：预防层回归（§3.1-9）——闭集命中、cond_stale 自愈、sm 过滤、
# preferred 校验、缺位不钉死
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
        rec("9f _aux_candidates sm 过滤：只留 sm 全等行、缺位行排除",
            [h["name"] for h in gw._aux_candidates("T", sm="sm89")] == ["t89"]
            and [h["name"] for h in gw._aux_candidates("T", sm="sm120")]
            == ["t120"], "")
        rec("9g _aux_candidates sm=None 零过滤（不钉死）",
            [h["name"] for h in gw._aux_candidates("T")] == ["t120", "t89",
                                                             "tnosm"], "")
        rec("9h _aux_pick preferred sm 不等 → 不复用、落候选扫描取同 sm 行",
            gw._aux_pick("T", preferred=gw._HOSTS[0], sm="sm89")
            ["name"] == "t89", "")
        rec("9i _aux_pick preferred sm 全等 → 复用",
            gw._aux_pick("T", preferred=gw._HOSTS[1], sm="sm89")
            ["name"] == "t89", "")
        rec("9j _aux_pick sm=None → preferred 复用现行语义",
            gw._aux_pick("T", preferred=gw._HOSTS[0])["name"] == "t120", "")
        try:
            gw._aux_pick("T", sm="sm999")
            rec("9k _aux_pick 无同 sm 候选 → RuntimeError 炸穿", False,
                "未 raise")
        except RuntimeError:
            rec("9k _aux_pick 无同 sm 候选 → RuntimeError 炸穿", True, "")
    finally:
        gw._HOSTS, gw._PROF, gw._profile_refresh, gw._lane_alive, \
            gw._AUX_WAIT_TIMEOUT_S = prev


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
    f4_mismatch_adapt_rerun(gw, sr)
    f5_bang(gw, sr)
    f6_deterministic(gw, sr)
    f7_ar_missing(gw, sr)
    f8_cache_hit(gw, sr)
    f9_prevention(gw, sr)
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

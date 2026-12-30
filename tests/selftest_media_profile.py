#!/usr/bin/env python3
"""TK-FEAT-MEDIAPROFILE-20261224-1 自测册：介质剖面 / shape 一致性判据票.

判据真源＝票 .collab/tickets/TK-FEAT-MEDIAPROFILE-20261224-1-media-profile-
shape-consistency.md §③ 验收 1–7；设计件 §2.4 复核表 / §4 剖面表 / §5
处置判据 / §7.4 配方 shape 形制。

覆盖面：
  A1 剖面表逐项对 §2.4（23 类 medium + shape_params + 4 类自产自洽 +
     未登记类 None）；
  A2 profile_for_keys 键集四例（image/audio/None/av）；
  A3 shape 连线三处置：same_leg（boogu 模板）/ scalar_return（合成夹具）/
     batch_size 连线夹具 / hard_fail（源落 B/V 段）/ 硬拒发闸（tsplit 入口
     零提交 + job.state=error）/ cond=None 退化 + 源不可定位 hard_fail；
  A4 接线缺陷判据 C1–C4：music3 现读模板 C1 / ace 现读模板 C2 / 合成
     夹具 C4 / 数值不等 C3 / C1 与 C2 双报；判据不改图、不影响 derive；
  A5 配方兼容：旧配方无 shape 键 cond_stale 对拍不误判脏；shape 不进
     structure_signature；
  A6 边界零触静态钉：CACHE_CLASSES / detect_cut_payload / NESTED_AV_* /
     find_bridge / apply_cond_t / apply_cond_d / build_t / build_dv 零改
     （源文本钉 + 行为冒烟）；硬拒发闸具名字面在位；fallback 处置语境
     零命中（否定语境除外）。

装载口径：sys.path 指 gateway/plugins/comfy_split（split_rules 自含子集，
纯 stdlib + env + media_profile）；硬拒发闸夹具 import split_gateway 需
aiohttp/yaml 在岗＝宿主解释器 C:/Work/ComfyUI-cu130/py-base-cu130/python.exe
（仓内 parity 册 P3 同口径）；缺 aiohttp 时该格如实红不跳过。
模板现读：宿主 workflows.local（COMFY_ROOT env 可覆写，缺位时模板格
如实红）。临时工件落仓根 .scratch/<票号>/，跑毕自清。exit≠0 即红。
"""
import copy
import hashlib
import json
import os
import shutil
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")
sys.path.insert(0, PKG)

COMFY_ROOT = os.environ.get(
    "COMFY_ROOT", r"C:\Work\ComfyUI-cu130\ComfyUI")
WF_LOCAL = os.path.join(
    COMFY_ROOT, "custom_nodes", "ComfyUI-Roundabout", "workflows.local")
SCRATCH = os.path.join(ROOT, ".scratch",
                       "TK-FEAT-MEDIAPROFILE-20261224-1", "guard")
RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def fresh(tag):
    d = os.path.join(SCRATCH, tag)
    if os.path.isdir(d):
        shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    return d


def load_template(name):
    with open(os.path.join(WF_LOCAL, name), encoding="utf-8") as f:
        return json.load(f)


def _graph_hash(g):
    return hashlib.sha256(
        json.dumps(g, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


# --------------------------------------------------------------------------
# A1 剖面表逐项对 §2.4（设计件类闭集真源）
# --------------------------------------------------------------------------
# 类 → (medium, shape_params 元组, self_contained)
EXPECTED_PROFILE = {
    # image 8
    "EmptyLatentImage": ("image", ("width", "height"), False),
    "EmptyFlux2LatentImage": ("image", ("width", "height"), False),
    "EmptySD3LatentImage": ("image", ("width", "height"), False),
    "EmptyHunyuanImageLatent": ("image", ("width", "height"), False),
    "EmptyChromaRadianceLatentImage": ("image", ("width", "height"), False),
    "EmptyHiDreamO1LatentImage": ("image", ("width", "height"), False),
    "EmptyQwenImageLayeredLatentImage": ("image", ("width", "height"), False),
    "StableCascade_EmptyLatentImage": ("image", ("width", "height"), False),
    # video 6
    "EmptyLTXVLatentVideo": ("video", ("width", "height", "length"), False),
    "EmptyCosmosLatentVideo": ("video", ("width", "height", "length"), False),
    "EmptyHunyuanLatentVideo": ("video", ("width", "height", "length"), False),
    "EmptyHunyuanVideo15Latent": ("video", ("width", "height", "length"), False),
    "EmptyMochiLatentVideo": ("video", ("width", "height", "length"), False),
    "EmptyARVideoLatent": ("video", ("width", "height", "length"), False),
    # audio 6
    "EmptyMiniMaxMusic3LatentAudio": ("audio", ("seconds",), False),
    "EmptyLatentAudio": ("audio", ("seconds",), False),
    "EmptyAceStepLatentAudio": ("audio", ("seconds",), False),
    # 宿主现读 nodes_ace.py:87 类名带点（设计件 §2.4 表记无点·现读为准）
    "EmptyAceStep1.5LatentAudio": ("audio", ("seconds",), False),
    "EmptyYuE2LatentAudio": ("audio", ("seconds",), False),
    "LTXVEmptyLatentAudio": ("audio", ("frames_number", "frame_rate"), False),
    # av 1
    "EmptyMiniMaxH3LatentAV": ("av", ("width", "height", "length"), False),
    # 表外 2（medium None）
    "EmptyLatentHunyuan3Dv2": (None, (), False),
    "EmptyTrellis2LatentStructure": (None, (), False),
    # 自产自洽 4
    "MiniMaxH3ImageToVideo": ("av", ("width", "height", "length"), True),
    "MiniMaxH3ReferenceToVideo": ("av", ("width", "height", "length"), True),
    "MiniMaxH3UnifiedToVideo": ("av", ("width", "height", "length"), True),
    "LTXVImgToVideo": ("video", ("width", "height", "length"), True),
}


def a1_profile_table(mp):
    bad = []
    for ct, (medium, params, selfc) in EXPECTED_PROFILE.items():
        entry = mp.profile_entry(ct)
        if entry is None:
            bad.append("%s: 未登记" % ct)
            continue
        if entry.get("medium") != medium:
            bad.append("%s: medium %r != %r" % (ct, entry.get("medium"), medium))
        if tuple(entry.get("shape_params") or ()) != params:
            bad.append("%s: shape_params %r != %r"
                       % (ct, entry.get("shape_params"), params))
        if entry.get("self_contained") is not selfc:
            bad.append("%s: self_contained %r != %r"
                       % (ct, entry.get("self_contained"), selfc))
        if mp.profile_for_class(ct) != medium:
            bad.append("%s: profile_for_class %r != %r"
                       % (ct, mp.profile_for_class(ct), medium))
    if len(mp.PROFILE) != len(EXPECTED_PROFILE):
        bad.append("PROFILE 枚数 %d != 期望 %d"
                   % (len(mp.PROFILE), len(EXPECTED_PROFILE)))
    # 未登记类 → None（LTXVImgToVideoInplace 宿主在册未展开核·剖面不登记）
    if mp.profile_for_class("LTXVImgToVideoInplace") is not None:
        bad.append("LTXVImgToVideoInplace 应返回 None")
    if mp.profile_for_class("SomeFutureNewClass") is not None:
        bad.append("未登记类应返回 None")
    if mp.profile_entry("LTXVImgToVideoInplace") is not None:
        bad.append("未登记类 profile_entry 应为 None")
    # 时间轴单位钉：video=帧、audio 秒类=秒、LTXVEmptyLatentAudio=帧+帧率、
    # av=24fps 网格、image=无时间轴
    unit_bad = []
    for ct, want in (("EmptyLTXVLatentVideo", "帧"),
                     ("EmptyMiniMaxMusic3LatentAudio", "秒"),
                     ("EmptyYuE2LatentAudio", "秒"),
                     ("LTXVEmptyLatentAudio", "帧+帧率"),
                     ("EmptyLatentImage", None)):
        if mp.profile_entry(ct).get("time_unit") != want:
            unit_bad.append("%s: time_unit %r != %r"
                            % (ct, mp.profile_entry(ct).get("time_unit"), want))
    rec("A1 剖面表逐项对 §2.4（27 类 medium/shape_params/self_contained）",
        not bad, "; ".join(bad))
    rec("A1b 时间轴单位钉（帧/秒/帧+帧率/无）", not unit_bad,
        "; ".join(unit_bad))


# --------------------------------------------------------------------------
# A2 键集四例（P1：只看键集·不构造假类名）
# --------------------------------------------------------------------------
def a2_keys(mp):
    cases = [
        ({"width", "height", "batch_size"}, "image"),
        ({"seconds", "batch_size"}, "audio"),
        ({"batch_size"}, None),
        ({"width", "height", "length", "batch_size"}, "av"),
        # 前瞻字段保留（§6.4）：duration / frames_number 时间轴判 audio；
        # 单 length 判 audio；无轴仅 resolution → None
        ({"duration", "batch_size"}, "audio"),
        ({"frames_number", "frame_rate", "batch_size"}, "audio"),
        ({"length", "batch_size"}, "audio"),
        ({"resolution", "batch_size"}, None),
        (set(), None),
    ]
    bad = ["%r → %r != %r" % (ks, mp.profile_for_keys(ks), want)
           for ks, want in cases if mp.profile_for_keys(ks) != want]
    rec("A2 profile_for_keys 键集四例 + 前瞻字段（image/audio/None/av）",
        not bad, "; ".join(bad))


# --------------------------------------------------------------------------
# 合成夹具图：TE → KSampler（cond 闭包内）+ 空 latent → KSampler
# --------------------------------------------------------------------------
def _synthetic_audio_graph(seconds_value, te_class="MiniMaxMusic3TextEncode",
                           latent_class="EmptyMiniMaxMusic3LatentAudio",
                           sampler_id="9", te_id="13", latent_id="15",
                           link_seconds=None, batch_link=None,
                           max_duration=None, extra=None):
    """最小三段可拆图：CLIP → TE（cond 闭包内）→ KSampler；空 latent
    seconds/batch_size 可连线 / 字面量；下游 VAEDecodeAudio → SaveImage
    构成 B 段。link_seconds = [src, oi] 或 None（字面量）；batch_link 同。"""
    te_inputs = {"clip": ["7", 0], "caption": "t", "lyrics": "l"}
    if max_duration is not None:
        te_inputs["max_duration"] = max_duration
    latent_inputs = {"seconds": link_seconds if link_seconds is not None
                     else seconds_value,
                     "batch_size": batch_link if batch_link is not None else 1}
    # positive 经 ConditioningCombine 中转（combine conditioning ← TE
    # 输出 0）：cond_split_info 闭包含 TE 节点，但 ref 源（14）非共享——
    # cond 成形且 TE 标量连线可与 cond 闭包共存（直连 positive 时 ref 源
    # 即 TE 节点，被 shape 连线共享 → cond_split_info 返 None）
    g = {
        "7": {"class_type": "CLIPLoader", "inputs": {"clip_name": "c.safetensors"}},
        te_id: {"class_type": te_class, "inputs": te_inputs},
        "14": {"class_type": "ConditioningCombine",
               "inputs": {"conditioning_1": [te_id, 0],
                          "conditioning_2": [te_id, 0]}},
        latent_id: {"class_type": latent_class, "inputs": latent_inputs},
        sampler_id: {"class_type": "KSampler", "inputs": {
            "model": ["6", 0], "positive": ["14", 0], "negative": ["10", 0],
            "latent_image": [latent_id, 0], "seed": 0, "steps": 30,
            "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
            "denoise": 1.0}},
        "10": {"class_type": "ConditioningZeroOut",
               "inputs": {"conditioning": [te_id, 0]}},
        # 6（D 侧装载节点）吃 clip [7, 0]：7 / TE 节点 13 被 D 侧共享消费
        # → cond_split_info 共享装载双留成形（carve 不含 13·分叉判据不
        # 命中），cond 闭包仍含 TE 节点 13——shape 连线源 ∈ 闭包且 cond
        # 成形（scalar_return 前提：TE 子树共享装载双留语义）
        "6": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": ["7", 0]}},
        "20": {"class_type": "VAEDecodeAudio",
               "inputs": {"samples": [sampler_id, 0], "vae": ["6", 2]}},
        "21": {"class_type": "SaveImage",
               "inputs": {"images": ["20", 0], "filename_prefix": "x"}},
    }
    if extra:
        g.update(extra)
    return g


def a3_dispositions(sr):
    # --- same_leg：boogu 现读模板（width/height ← GetImageSize·源 ∉ cond 闭包）
    g = load_template("image_boogu_image_edit_base.json")
    rec_before = _graph_hash(g)
    r, why = sr.derive(g)
    ok = (why == "ok" and r is not None
          and (r.get("shape") or {}).get("disposition") == "same_leg"
          and (r.get("shape") or {}).get("medium") == "image"
          and (r.get("shape") or {}).get("edges") == []
          and _graph_hash(g) == rec_before)
    rec("A3a same_leg：boogu 模板 width/height←GetImageSize → same_leg 出配方",
        ok, "why=%s shape=%s" % (why, (r or {}).get("shape")))

    # --- scalar_return：seconds 连线源在 cond 闭包内（TE 节点）
    g2 = _synthetic_audio_graph(120.0, link_seconds=["13", 1])
    r2, why2 = sr.derive(g2)
    shp2 = (r2 or {}).get("shape") or {}
    edge = (shp2.get("edges") or [{}])[0]
    ok = (why2 == "ok" and r2 is not None
          and shp2.get("disposition") == "scalar_return"
          and shp2.get("medium") == "audio"
          and edge.get("node") == "15" and edge.get("input") == "seconds"
          and edge.get("src") == "13" and edge.get("src_index") == 1)
    rec("A3b scalar_return：seconds←TE 输出 1（cond 闭包内）→ edges 四键齐备",
        ok, "why=%s shape=%s" % (why2, shp2))

    # --- batch_size 连线夹具（P9）：batch_size 源在 cond 闭包内
    g3 = _synthetic_audio_graph(120.0, batch_link=["13", 1])
    r3, why3 = sr.derive(g3)
    shp3 = (r3 or {}).get("shape") or {}
    ok = (why3 == "ok" and r3 is not None
          and shp3.get("disposition") == "scalar_return"
          and any(e.get("input") == "batch_size" and e.get("src") == "13"
                  for e in shp3.get("edges") or []))
    rec("A3c batch_size 连线源在 cond 闭包内 → scalar_return + edges 含该边",
        ok, "why=%s shape=%s" % (why3, shp3))

    # --- hard_fail：跨腿边源落 B/V 段（∉ 任何可执行节点集）
    g4 = _synthetic_audio_graph(120.0, link_seconds=["999", 0])
    try:
        sr.derive(g4)
        rec("A3d hard_fail：shape 连线源 ∉ 图内 → ShapeHardFail(shape_unreachable)",
            False, "未 raise")
    except sr.ShapeHardFail as exc:
        ok = (exc.code == "shape_unreachable"
              and any(e.get("src") == "999" and e.get("input") == "seconds"
                      for e in exc.edges))
        rec("A3d hard_fail：shape 连线源 ∉ 图内 → ShapeHardFail(shape_unreachable)",
            ok, "code=%s edges=%s" % (exc.code, exc.edges))

    # --- cond=None 退化：TE 子树与 D 侧纠缠（cond_split_info 返 None）时
    # shape 连线源在原图祖先内 → derive 与本票前逐字一致（两腿现状），不判
    # 跨腿；源 id 不在图内 → hard_fail。
    # 纠缠构造：TE 节点 output 1 同时喂采样器 positive 与空 latent seconds
    # （ref 源被共享 → cond_split_info None）
    g5 = _synthetic_audio_graph(120.0, link_seconds=["13", 1])
    g5["9"]["inputs"]["positive"] = ["13", 1]   # ref 源 13 被空 latent 共享
    cond5 = sr.cond_split_info(g5, "9")
    r5, why5 = sr.derive(g5)
    ok = (cond5 is None and why5 == "ok" and r5 is not None
          and r5.get("cond") is None
          and (r5.get("shape") or {}).get("disposition") == "same_leg"
          and (r5.get("shape") or {}).get("edges") == [])
    rec("A3e cond=None 退化：shape 连线源在原图祖先内 → same_leg 两腿现状",
        ok, "cond=%s why=%s shape=%s" % (cond5, why5, (r5 or {}).get("shape")))
    g5b = _synthetic_audio_graph(120.0, link_seconds=["999", 0])
    g5b["9"]["inputs"]["positive"] = ["999", 1]  # 断裂连线 → cond 亦不可表达
    try:
        sr.derive(g5b)
        rec("A3f cond=None 且 shape 连线源 ∉ 图内 → ShapeHardFail",
            False, "未 raise")
    except sr.ShapeHardFail as exc:
        rec("A3f cond=None 且 shape 连线源 ∉ 图内 → ShapeHardFail",
            exc.code == "shape_unreachable", "code=%s" % exc.code)

    # --- 表外类连线键源在 cond 闭包 → shape_table_outside_cross_leg
    g6 = _synthetic_audio_graph(120.0, latent_class="EmptyLatentHunyuan3Dv2",
                                link_seconds=None)
    g6["15"]["inputs"] = {"resolution": ["13", 1], "batch_size": 1}
    # positive 经 combine 中转（基线夹具已含 14 中转）——cond 闭包含 13
    try:
        sr.derive(g6)
        rec("A3g 表外类连线键源在 cond 闭包 → ShapeHardFail(table_outside)",
            False, "未 raise")
    except sr.ShapeHardFail as exc:
        rec("A3g 表外类连线键源在 cond 闭包 → ShapeHardFail(table_outside)",
            exc.code == "shape_table_outside_cross_leg",
            "code=%s edges=%s" % (exc.code, exc.edges))
    # 表外类无连线 → 不标记（正当不判定·配方无 shape 键）
    g6b = _synthetic_audio_graph(120.0, latent_class="EmptyLatentHunyuan3Dv2")
    g6b["15"]["inputs"] = {"resolution": 256, "batch_size": 1}
    r6b, why6b = sr.derive(g6b)
    rec("A3h 表外类无连线 → 不标记（derive 照常·配方无 shape 键）",
        why6b == "ok" and r6b is not None and "shape" not in r6b,
        "why=%s shape=%s" % (why6b, (r6b or {}).get("shape")))


def _cond_exempt_graph():
    """夹具 1 命门形态（票 §三-1 三步钉死）：ref 源 13 直连采样器
    positive（输出 0）+ 空 latent seconds 连线喂 TE 标量输出 1；del g["14"]
    摘除 combine 中转（否则 13 → 14.conditioning_1 输出 0 不豁免先截断）。"""
    g = _synthetic_audio_graph(120.0, link_seconds=["13", 1])
    del g["14"]
    g["9"]["inputs"]["positive"] = ["13", 0]
    g["15"]["inputs"]["seconds"] = ["13", 1]
    return g


def a3_cond_exempt(sr):
    """TK-MAINT-MUSIC3-COND-SCALAR-EXEMPT-20261225-1 验收线 §3.1 夹具
    1–6：cond 共享扫描标量边豁免（第一 + 第二扫描同函数）。"""
    # 夹具 1（命门）：ref 源直连连线态正向 → cond 在位 + scalar_return。
    g1 = _cond_exempt_graph()
    cond1 = sr.cond_split_info(g1, "9")
    r1, why1 = sr.derive(g1)
    shp1 = (r1 or {}).get("shape") or {}
    rec("A3i 夹具1 ref 源直连标量边 → cond 非 None + scalar_return 边齐备",
        cond1 is not None and "13" in (cond1 or {}).get("closure", [])
        and why1 == "ok" and shp1.get("disposition") == "scalar_return"
        and any(e.get("node") == "15" and e.get("input") == "seconds"
                and e.get("src") == "13" and e.get("src_index") == 1
                for e in shp1.get("edges") or []),
        "cond=%s why=%s shape=%s" % (cond1, why1, shp1))
    # 夹具 4（第二扫描豁免）：同形态 carve 含 13 且 cond 非 None——
    # 仅第一扫描豁免时第二扫描 :1046 截断（施工实证 cond=None）。
    rec("A3j 夹具4 第二扫描豁免 → cond 非 None 且 carve 含 13",
        cond1 is not None and "13" in (cond1 or {}).get("carve", []),
        "cond=%s" % cond1)
    # 夹具 6：wiring_defect 零漂移（豁免后仍 ["C4"]）。
    codes1 = (r1 or {}).get("_diag", {}).get("wiring_defects") or []
    rec("A3k 夹具6 夹具1 图 wiring_defects 零漂移 == ['C4']",
        codes1 == ["C4"], "codes=%s" % codes1)
    # 夹具 2：字面量形态回归 → cond 非 None + same_leg + edges == []。
    g2 = _synthetic_audio_graph(120.0)
    r2, why2 = sr.derive(g2)
    shp2 = (r2 or {}).get("shape") or {}
    rec("A3l 夹具2 字面量 seconds → cond 非 None + same_leg + edges:[]",
        sr.cond_split_info(g2, "9") is not None and why2 == "ok"
        and shp2.get("disposition") == "same_leg" and shp2.get("edges") == [],
        "why=%s shape=%s" % (why2, shp2))
    # 夹具 3：CONDITIONING 负向——非标量输出（0）喂 shape 键 → cond=None；
    # 标量输出喂 ∉ 采样器祖先闭包节点 → cond=None（d_side 条件 3）。
    g3 = _cond_exempt_graph()
    g3["15"]["inputs"]["seconds"] = ["13", 0]
    g3b = _cond_exempt_graph()
    g3b["21"]["inputs"]["images"] = ["13", 1]   # 21 ∈ B 段 ∉ d_side
    rec("A3m 夹具3 负向：输出 0 喂 seconds / 标量边喂 B 段节点 → cond=None",
        sr.cond_split_info(g3, "9") is None
        and sr.cond_split_info(g3b, "9") is None,
        "oi0=%s bseg=%s" % (sr.cond_split_info(g3, "9"),
                            sr.cond_split_info(g3b, "9")))
    # 夹具 5：cond_stale 自愈——形制同在册 276c925f3487d03e.json 的旧配方
    # dict（cond:null、_diag.sampler="9"）对夹具 1 图 → True；resolve_recipe
    # 在 main() 的 GATEWAY_WORK setdefault 隔离（.scratch）下复跑 → store
    # 返回 True 且新配方 cond 非 None + scalar_return；读数取 store 返回值，
    # 禁读 data/ 在册件。
    old_rec = {"cond": None, "_diag": {"sampler": "9"}}
    stale_ok = sr.cond_stale(g1, old_rec) is True
    r5 = sr.resolve_recipe(g1)
    shp5 = (r5 or {}).get("shape") or {}
    rec("A3n 夹具5 cond_stale 旧配方 True + resolve_recipe 覆写 cond 在位 "
        "scalar_return",
        stale_ok and r5 is not None and r5.get("cond") is not None
        and shp5.get("disposition") == "scalar_return",
        "stale=%s cond=%s shape=%s" % (stale_ok, r5 and r5.get("cond"), shp5))


def a4_wiring_defects(sr):
    # --- music3 现读模板 → C1（TE seconds 输出零消费者 + 空 latent 字面量）
    g = load_template("audio_minimax_music_3.json")
    before = _graph_hash(g)
    r, why = sr.derive(g)
    codes = (r or {}).get("_diag", {}).get("wiring_defects") or []
    rec("A4a music3 现读模板 → C1 命中（+C2 双报不排斥）",
        why == "ok" and "C1" in codes and "C2" in codes and "C4" not in codes,
        "why=%s codes=%s" % (why, codes))
    rec("A4b 判据不改图（图哈希不变）+ 不影响 derive 返回值",
        _graph_hash(g) == before and r is not None, "哈希漂移或 derive 失败")

    # --- ace 现读模板 → C2（TE duration 240 = 空 latent seconds 240）
    g2 = load_template("audio_ace_step_ref2music.json")
    r2, why2 = sr.derive(g2)
    codes2 = (r2 or {}).get("_diag", {}).get("wiring_defects") or []
    rec("A4c ace 现读模板 → C2 命中（TE duration=空 latent seconds）",
        why2 == "ok" and codes2 == ["C2"], "why=%s codes=%s" % (why2, codes2))

    # --- 合成夹具 C4：TE 标量输出连线喂空 latent shape 参数
    g3 = _synthetic_audio_graph(120.0, link_seconds=["13", 1])
    r3, _ = sr.derive(g3)
    codes3 = (r3 or {}).get("_diag", {}).get("wiring_defects") or []
    rec("A4d 合成夹具 TE 标量连线喂空 latent → C4（与 C1 互斥）",
        "C4" in codes3 and "C1" not in codes3, "codes=%s" % codes3)

    # --- 合成夹具 C3：TE duration 与空 latent seconds 数值不等
    g4 = _synthetic_audio_graph(120.0, te_class="TextEncodeAceStepAudio1.5",
                                latent_class="EmptyAceStep1.5LatentAudio",
                                max_duration=None)
    g4["13"]["inputs"] = {"clip": ["7", 0], "tags": "t", "lyrics": "l",
                          "duration": 240,
                          # cond_unsavable_options 第四族：闸门缺位按默认真值
                          # 命中 → cond=None；显式 False 方成形（ace 模板实值）
                          "generate_audio_codes": False}
    # positive 保持 combine 中转（cond 闭包含 TE 节点 13）——C2/C3 限定
    # cond 闭包内 TE 族节点；直连 positive 会使 combine 居 closure 外
    # 触发 cond_split_info 分叉纠缠判据返 None
    r4, _ = sr.derive(g4)
    codes4 = (r4 or {}).get("_diag", {}).get("wiring_defects") or []
    rec("A4e 合成夹具 duration≠seconds 字面量 → C3（不含 C2）",
        "C3" in codes4 and "C2" not in codes4, "codes=%s" % codes4)


def a5_recipe_compat(sr):
    # 旧配方无 shape 键：cond_stale 对拍不误判脏
    g = load_template("audio_minimax_music_3.json")
    r, why = sr.derive(g)
    rec_old = copy.deepcopy(r)
    rec_old.pop("shape", None)               # 模拟本票前配方（无 shape 键）
    rec("A5a 旧配方无 shape 键 → cond_stale 不误判脏",
        why == "ok" and sr.cond_stale(g, rec_old) is False,
        "cond_stale=%s" % sr.cond_stale(g, rec_old))
    # shape 不进 structure_signature：改 shape 参数值（字面量）签名不变
    g2 = copy.deepcopy(g)
    g2["15"]["inputs"]["seconds"] = 999.0
    rec("A5b shape 参数值变化 → structure_signature 不变（零含参数值）",
        sr.structure_signature(g) == sr.structure_signature(g2),
        "%s vs %s" % (sr.structure_signature(g), sr.structure_signature(g2)))
    # 配方 shape 字段形制钉：disposition 闭集 + edges 四键
    shp = (r or {}).get("shape") or {}
    ok = (shp.get("disposition") in ("same_leg", "scalar_return")
          and shp.get("medium") in ("image", "video", "audio", "av")
          and isinstance(shp.get("edges"), list))
    rec("A5c 配方 shape 形制（medium/disposition/edges 闭集）", ok,
        "shape=%s" % shp)


def a6_boundary(sr):
    # 源文本钉：CACHE_CLASSES / detect_cut_payload / NESTED_AV_* / find_bridge
    # / apply_cond_t / apply_cond_d 字节面在册（git HEAD 对拍·工作面改动红）
    import subprocess
    try:
        head = subprocess.run(
            ["git", "show", "HEAD:gateway/plugins/comfy_split/split_rules.py"],
            cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
        work = open(os.path.join(PKG, "split_rules.py"),
                    encoding="utf-8").read()
    except Exception as exc:
        rec("A6a 边界零触：split_rules 边界函数体与 HEAD 逐字未动", False,
            "git 对拍失败：%s" % exc)
        return
    anchors = [
        ('CACHE_CLASSES = {', 'img": {"save": "SaveLatent"'),
        ("def detect_cut_payload", "return CUT_PAYLOAD"),
        ("NESTED_AV_LATENT_SOURCES = frozenset({", '"EmptyMiniMaxH3LatentAV"'),
        ("def find_bridge", "return None"),
        ("def apply_cond_t", 'prefix_neg if key == "negative"'),
        ("def apply_cond_d", 'emb_names.get(key, "")'),
    ]
    bad = []
    for start, tail in anchors:
        if start not in head or start not in work:
            bad.append("%s 缺位" % start)
            continue
        hseg = head[head.index(start):head.index(tail, head.index(start)) + len(tail)]
        wseg = work[work.index(start):work.index(tail, work.index(start)) + len(tail)]
        if hseg != wseg:
            bad.append("%s 段漂移" % start)
    rec("A6a 边界零触：CACHE_CLASSES/detect_cut_payload/NESTED_AV_*/"
        "find_bridge/apply_cond_t/apply_cond_d 与 HEAD 逐字未动",
        not bad, "; ".join(bad))
    # 删闸收口（TK-FEAT-SCALAR-RETURN-20261224-1）：硬拒发闸 raise 点已
    # 删，split_gateway.py 源文本 shape_scalar_return_unavailable 零命中；
    # split_rules.py:276 code 闭集注释引用保留（历史 code 保留在闭集定义
    # 面属预期·本钉只钉 split_gateway.py 零命中）。
    gw = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8").read()
    rec("A6b 删闸后零残留：split_gateway.py 无 shape_scalar_return_unavailable 字面",
        "shape_scalar_return_unavailable" not in gw,
        "字面残留")
    # fallback 处置语境零命中：只查本票新增代码段（media_profile.py 全文 +
    # split_rules ShapeHardFail/shape_cross_leg/wiring_defect/derive shape
    # 段 + split_gateway 硬拒发闸/捕获点段）——存量代码既有 fallback 词
    # （profile 档案回落面等）非本票处置语境，不计
    hits = []
    mp_src = open(os.path.join(PKG, "media_profile.py"),
                  encoding="utf-8").read()
    sr_src = open(os.path.join(PKG, "split_rules.py"),
                  encoding="utf-8").read()
    sr_new = sr_src[sr_src.index("class ShapeHardFail"):sr_src.index("def is_sampler")]
    sr_new += sr_src[sr_src.index("    # 介质剖面 / shape 一致性判定"):sr_src.index("    recipe = {")]
    gw_src = open(os.path.join(PKG, "split_gateway.py"),
                  encoding="utf-8").read()
    gw_new = gw_src[gw_src.index("    # TK-FEAT-MEDIAPROFILE-20261224-1 R3 捕获点钉死"):]
    gw_new = gw_new[:gw_new.index("    if recipe is None:")]
    # 删闸收口：原硬拒发闸段锚点已删，新锚点取两阶段标记注释段
    # （`# TK-FEAT-SCALAR-RETURN-20261224-1：两阶段执行腿口径——` 至
    # `_scalar_return =` 行）——删闸后 run_generic_tsplit 入口的 scalar_return
    # 标记定义段；fallback 词零命中判据语义不变（该段无 fallback 词）。
    gw_gate = gw_src[gw_src.index(
        "    # TK-FEAT-SCALAR-RETURN-20261224-1：两阶段执行腿口径——"):]
    gw_gate = gw_gate[:gw_gate.index("    _scalar_return =")]
    for name, src in (("media_profile.py", mp_src), ("split_rules.py 新增段", sr_new),
                      ("split_gateway.py 捕获点段", gw_new),
                      ("split_gateway.py 两阶段标记段", gw_gate)):
        for i, line in enumerate(src.splitlines(), 1):
            if "fallback" in line.lower():
                hits.append("%s:%d %s" % (name, i, line.strip()[:80]))
    rec("A6c fallback 词零命中（本票新增代码段·已废除语境除外）", not hits,
        "; ".join(hits[:3]))
    # build_t / build_dv 零触（cond_split.py 与 HEAD 逐字未动）
    try:
        head_cs = subprocess.run(
            ["git", "show", "HEAD:gateway/plugins/comfy_split/cond_split.py"],
            cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
        work_cs = open(os.path.join(PKG, "cond_split.py"),
                       encoding="utf-8").read()
        rec("A6d build_t/build_dv 零触：cond_split.py 与 HEAD 逐字未动",
            head_cs == work_cs, "cond_split.py 漂移")
    except Exception as exc:
        rec("A6d build_t/build_dv 零触：cond_split.py 与 HEAD 逐字未动",
            False, "git 对拍失败：%s" % exc)


def a3_gateface(sr):
    """删闸后执行腿到达夹具（TK-FEAT-SCALAR-RETURN-20261224-1 删闸收口·
    判据票 §③ 验收③ 删闸后对照）：scalar_return 配方经 run_generic_tsplit
    不再 raise shape_scalar_return_unavailable，进入两阶段执行腿——T 腿
    _submit 恰 1 次、T 图含探针 9121/9122 注入，_wait 伪造 history 探针
    scalar 命中读数，搬运预置通达后 D 图字面量改写等于伪造标量、legs 含
    ("T", ...) 行。桩化口径同 tests/selftest_scalar_return.py B5（模块级
    monkeypatch 执行腿 I/O 面与段释放记号面，try/finally 恢复原函数，不
    替换锚点 helper 与 run_generic_tsplit 主体）；断言边界写死：本格钉 T
    腿到达 + 注入 + 读标量命中 + D 图改写（B 腿 _ab_leg_b 收尾不作断言）。
    split_gateway 导入面需 COMFY_ROOT 隔离（cond_split 模块级 env.comfy_out
    求值）——指 .scratch 临时根，零真宿主面。"""
    os.environ.setdefault("COMFY_ROOT", os.path.join(SCRATCH, "comfy_root"))
    os.environ.setdefault("GATEWAY_PROFILE",
                          os.path.join(SCRATCH, "no_such_profile.json"))
    os.makedirs(os.path.join(SCRATCH, "comfy_root"), exist_ok=True)
    try:
        import split_gateway as gw
    except ImportError as exc:
        rec("A3g 删闸后执行腿到达：T 腿注入 + D 图改写", False,
            "split_gateway import 失败（缺 aiohttp/yaml·宿主解释器口径）：%s"
            % exc)
        return
    g = _synthetic_audio_graph(120.0, link_seconds=["13", 1],
                               batch_link=["13", 1])
    r, why = sr.derive(g)
    if why != "ok" or (r or {}).get("shape", {}).get("disposition") != "scalar_return":
        rec("A3g 删闸后执行腿到达夹具预置：derive 出 scalar_return 配方",
            False, "why=%s shape=%s" % (why, (r or {}).get("shape")))
        return
    job = types.SimpleNamespace(graph=g, pid="test-pid-1234567890",
                                legs=[], phase="?", state="running")
    # 搬运段推定名律：cfp None 时 prefix_pos = "conditioning/facade_" +
    # tag + "_ts"（tag = job.pid[:12]）；预置两桥文件使搬运段通达 D 腿。
    tag = job.pid[:12]
    os.makedirs(gw.EMBEDS, exist_ok=True)
    bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
    made = []
    for suffix in ("_ts", "_ts_neg"):
        p = os.path.join(bridge_dir, "facade_%s%s_00001_.safetensors"
                         % (tag, suffix))
        os.makedirs(bridge_dir, exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(b"stub")
        made.append(p)
    stub_names = ("_submit", "_wait", "_aux_pick", "_pre_submit_calibrate",
                  "_gauge_pre", "_weight_gauge_register", "_seg_register",
                  "_seg_release", "_aux_gate_mark", "_aux_gate_release",
                  "run_generic_ab", "cond_cache_switch_face")
    orig = {n: getattr(gw, n) for n in stub_names}
    calls = {"submit": [], "wait": 0, "ab": 0}

    def _fake_submit(base, graph, cid, front=False):
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return {"outputs": {"9121": {"scalar": [30.0]},
                            "9122": {"scalar": [2]}}}

    gw._submit, gw._wait = _fake_submit, _fake_wait
    gw._aux_pick = lambda seg, preferred=None: {
        "url": "http://aux:8188", "name": "aux1"}
    gw._pre_submit_calibrate = lambda *a, **k: None
    gw._gauge_pre = lambda *a, **k: None
    gw._weight_gauge_register = lambda *a, **k: None
    gw._seg_register = lambda *a: None
    gw._seg_release = lambda *a: None
    gw._aux_gate_mark = lambda *a: None
    gw._aux_gate_release = lambda *a: None
    gw.run_generic_ab = lambda *a, **k: calls.__setitem__("ab", calls["ab"] + 1) or "ab"
    gw.cond_cache_switch_face = lambda: False
    exc = None
    try:
        # lane 须带 host 名（D 腿 _submit_cid 缺位即 raise RuntimeError·
        # 缺位不猜 cid 律）；T 腿宿主名由 _aux_pick 桩供给。
        gw.run_generic_tsplit(job, r, {"url": "http://dit:8188", "host": "dit1"})
    except Exception as e:  # noqa: BLE001
        exc = e
    finally:
        for n, v in orig.items():
            setattr(gw, n, v)
        for p in made:
            try:
                os.remove(p)
            except OSError:
                pass
    tg = calls["submit"][0][1] if calls["submit"] else {}
    dg = calls["submit"][1][1] if len(calls["submit"]) > 1 else {}
    rec("A3g 删闸后执行腿到达：T 腿 _submit 恰 1 次 + 9121/9122 注入 + "
        "D 图字面量改写等于伪造标量 + legs 含 T 行",
        exc is None
        and len(calls["submit"]) >= 2
        and calls["wait"] >= 2
        and any(l[0] == "T" for l in job.legs)
        and tg.get("9121") == {"class_type": "SaveScalarProbe",
                               "inputs": {"value": ["13", 1]}}
        and tg.get("9122") == {"class_type": "SaveScalarProbe",
                               "inputs": {"value": ["13", 1]}}
        and dg.get("15", {}).get("inputs", {}).get("seconds") == 30.0
        and dg.get("15", {}).get("inputs", {}).get("batch_size") == 2,
        "exc=%r n_submit=%d wait=%d legs=%s tg9=%s dg15=%s"
        % (exc, len(calls["submit"]), calls["wait"], job.legs,
           {k: v for k, v in tg.items() if k.startswith("9")},
           dg.get("15")))


def main():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)
    os.makedirs(SCRATCH)
    # GATEWAY_WORK 隔离：配方 store 落 .scratch·零仓内 .work 污染
    os.environ.setdefault("GATEWAY_WORK", os.path.join(SCRATCH, "work"))
    import media_profile as mp
    import split_rules as sr
    a1_profile_table(mp)
    a2_keys(mp)
    if os.path.isfile(os.path.join(WF_LOCAL, "image_boogu_image_edit_base.json")):
        a3_dispositions(sr)
        a3_cond_exempt(sr)
        a4_wiring_defects(sr)
    else:
        rec("A3/A4 模板现读", False,
            "宿主 workflows.local 缺位：%s（COMFY_ROOT 可覆写）" % WF_LOCAL)
    a5_recipe_compat(sr)
    a6_boundary(sr)
    a3_gateface(sr)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red"
          % (len(RESULTS), len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

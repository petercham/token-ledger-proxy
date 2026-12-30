#!/usr/bin/env python3
"""TK-FEAT-SCALAR-RETURN-20261224-1 自测册：标量回传两阶段执行·插件侧。

判据真源＝票 .collab/tickets/TK-FEAT-SCALAR-RETURN-20261224-1-
scalar-return-two-phase.md §② 三锚点 + cond_cache 标量持久化 + §③ 验收
①–⑦；审计 .collab/audits/QA审计-TK-FEAT-SCALAR-RETURN-20261224-1-
20261224.md 硬门清单（M-1 / M-2 / L-1~L-3）。

桩化口径钉死（L-3·审计 §问题清单 L-3 闭合要求）：本册夹具以伪造
history 驱动读标量腿，_submit / _wait 计数断言依赖模块级 monkeypatch
垫点（gw._submit / gw._wait / gw._aux_pick / gw._pre_submit_calibrate /
gw._gauge_pre / gw._weight_gauge_register / gw._seg_register /
gw._seg_release / gw._aux_gate_mark / gw._aux_gate_release /
gw.run_generic_ab / gw.run_passthrough / gw.cond_cache_switch_face）——
垫点只替换执行腿 I/O 面与段释放记号面，不替换锚点 helper 与
run_generic_tsplit 主体；垫点在每格 try/finally 恢复原函数。沿判据票
tests/selftest_media_profile.py A3g 导入隔离先例（COMFY_ROOT /
GATEWAY_WORK / GATEWAY_PROFILE 指 .scratch 临时根，零真宿主面）。

闸在位口径（票 §④ + 任务书 C）：探针注册是宿主侧部署硬门、须用户确认，
本轮未注册，硬拒发闸 split_gateway.py:3316–3330 保留不动。验收⑤ 删闸
前后对照本轮只做「闸在位」半（scalar_return 配方仍 raise
shape_scalar_return_unavailable）；「闸删除后走两阶段」半显式记为待探针
注册验收回执后执行，不得以 mock 冒充真机——对应集成格写为 gated 区
（环境变量 SCALAR_RETURN_GATE_REMOVED=1 时启用，默认不执行、不计入
绿数，只打印 GATED 行）。锚点 ①②③ 本轮以 helper 级单测（真实
apply_cond_t / apply_a / apply_cond_d 产物驱动）+ 锚点落点源文本钉覆盖；
M-1 释放对称性的执行级计数断言在 gated 区写死，待删闸后执行。

覆盖面：
  B1 锚点① 探针注入：id 912<n> / 形制 / 零撞 910<n>/911<n> /
     same_leg 零注入 / 注入后 validate_quiet 零悬空 / 边源 ∉ T 图
     悬空（M-2 判据边界·helper 级断言 validate_quiet 非空）；
  B2 锚点② 读标量：命中读数 / 缺 outputs / 缺 probe_id / 缺 scalar 键 /
     空列表 / 非数值 五路 hard_fail（code + _diag 前缀 + edges 携带）；
  B3 锚点③ 改写：字面量等于 history 标量 / validate_quiet 零悬空 /
     dg 缺 node hard_fail / 改写后残留悬空 hard_fail；
  B4 cond_cache 持久化：store 写 scalars 子面 + edge_key 形制 /
     lookup 命中返 keys / scalars_lookup 往返 / 无 scalars 子面 None /
     旧索引条目（无 scalars 键）None / 缺子面 / 缺 edge_key hard_fail /
     非 scalar_return 发 scalars 缺省不写；
  B5 硬拒发闸在位：scalar_return 配方经 run_generic_tsplit →
     shape_scalar_return_unavailable、_submit 零调用、legs 零 T/D；
  B6 锚点落点源文本钉：① 注入点 / ② try-finally 落点 + 释放对称臂 +
     except ShapeHardFail 剥 T 行臂 / ③ 改写点 / cond_cache_store 传
     scalars= / 闸段与 run_split 捕获点与 _wait 轮询语义逐字在位；
  GATED 闸后集成：G1 注入图捕获 / G2（M-1）_wait 缺 scalar 四路 →
     shape_scalar_read_miss + legs 零 T/D + register/release 配对 / G3
     _wait 命中续行 / G4（M-2）注入后悬空 → shape_unreachable 炸穿、零
     ab/零 _submit。启用条件写死于 gated_integration 区段头：四格均驱动
     真实 run_generic_tsplit，入口硬拒发闸不可绕过——闸未删时启用态具名
     红（非静默绿），删闸后 34 checks 全绿预期；helper 级 B2 / B1c 已闸
     在位覆盖读标量 / 注入层。

装载口径：宿主解释器 C:/Work/ComfyUI-cu130/py-base-cu130/python.exe（缺
aiohttp 时 split_gateway import 如实红不跳过）。临时工件落仓根
.scratch/TK-FEAT-SCALAR-RETURN-20261224-1/，跑毕自清。exit≠0 即红。
"""
import copy
import json
import os
import shutil
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")
sys.path.insert(0, PKG)

SCRATCH = os.path.join(ROOT, ".scratch", "TK-FEAT-SCALAR-RETURN-20261224-1")
RESULTS = []
GATED = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def gated(name):
    GATED.append(name)
    print("GATED  " + name + "（闸在位未执行·待探针注册验收回执后删闸启用）")


# --------------------------------------------------------------------------
# 合成图（来源：判据票 tests/selftest_media_profile.py _synthetic_audio_graph
# 逐字镜像——最小三段可拆图，seconds/batch_size 可连线 / 字面量）
# --------------------------------------------------------------------------
def _synthetic_audio_graph(seconds_value, te_class="MiniMaxMusic3TextEncode",
                           latent_class="EmptyMiniMaxMusic3LatentAudio",
                           sampler_id="9", te_id="13", latent_id="15",
                           link_seconds=None, batch_link=None,
                           max_duration=None, extra=None):
    te_inputs = {"clip": ["7", 0], "caption": "t", "lyrics": "l"}
    if max_duration is not None:
        te_inputs["max_duration"] = max_duration
    latent_inputs = {"seconds": link_seconds if link_seconds is not None
                     else seconds_value,
                     "batch_size": batch_link if batch_link is not None else 1}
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


def _scalar_return_recipe(sr):
    """derive 出 scalar_return 配方（seconds + batch_size 双边连线源在
    cond 闭包内·验收① edges ≥ 2 边要求）。"""
    g = _synthetic_audio_graph(120.0, link_seconds=["13", 1],
                               batch_link=["13", 1])
    r, why = sr.derive(g)
    if why != "ok" or (r or {}).get("shape", {}).get("disposition") != "scalar_return":
        raise AssertionError("夹具预置失败：why=%s shape=%s"
                             % (why, (r or {}).get("shape")))
    return g, r


def _edges_two():
    return [{"node": "15", "input": "seconds", "src": "13", "src_index": 1},
            {"node": "15", "input": "batch_size", "src": "13", "src_index": 1}]


# --------------------------------------------------------------------------
# B1 锚点① 探针注入
# --------------------------------------------------------------------------
def b1_inject(gw, sr):
    g, r = _scalar_return_recipe(sr)
    tg = sr.apply_cond_t(g, r, "conditioning/p_pos", "conditioning/p_neg")
    out = gw._inject_scalar_probes(tg, _edges_two())
    ok = (out is tg
          and out["9121"] == {"class_type": "SaveScalarProbe",
                              "inputs": {"value": ["13", 1]}}
          and out["9122"] == {"class_type": "SaveScalarProbe",
                              "inputs": {"value": ["13", 1]}}
          and "9101" in out and "9102" in out
          and not any(k.startswith("912") and k not in ("9121", "9122")
                      for k in out)
          and sr.validate_quiet(out) == [])
    rec("B1a 锚点① 注入：9121/9122 形制 + 与 910<n> 零撞号 + validate_quiet 零悬空",
        ok, "tg=%s" % {k: v for k, v in out.items() if k.startswith("9")})
    # same_leg / 无 edges → 零注入
    tg2 = sr.apply_cond_t(g, r, "conditioning/p_pos", "conditioning/p_neg")
    out2 = gw._inject_scalar_probes(tg2, [])
    rec("B1b 锚点① same_leg（edges 空）零注入",
        not any(k.startswith("912") for k in out2)
        and out2 == sr.apply_cond_t(g, r, "conditioning/p_pos",
                                    "conditioning/p_neg"),
        "keys=%s" % sorted(out2))
    # 边源 ∉ T 图 → 注入后 validate_quiet 非空（M-2 判据边界：run_generic_tsplit
    # 侧映射 shape_unreachable 炸穿、非 run_generic_ab 兜底·源文本钉 B6 + gated 断言）
    tg3 = sr.apply_cond_t(g, r, "conditioning/p_pos", "conditioning/p_neg")
    out3 = gw._inject_scalar_probes(
        tg3, [{"node": "15", "input": "seconds", "src": "999",
               "src_index": 0}])
    rec("B1c 锚点① 边源 ∉ T 图 → 注入后 validate_quiet 非空（M-2 悬空判据面）",
        bool(sr.validate_quiet(out3))
        and "9121.seconds" not in sr.validate_quiet(out3)
        and any(b.startswith("9121.value->999")
                for b in sr.validate_quiet(out3)),
        "bad=%s" % sr.validate_quiet(out3))
    # 非 list edges → 零注入
    tg4 = sr.apply_cond_t(g, r, "conditioning/p_pos", "conditioning/p_neg")
    rec("B1d 锚点① edges 非 list → 零注入",
        gw._inject_scalar_probes(tg4, None) is tg4
        and not any(k.startswith("912") for k in tg4), "")


# --------------------------------------------------------------------------
# B2 锚点② 读标量
# --------------------------------------------------------------------------
def b2_read(gw, sr):
    edges = _edges_two()
    got = gw._read_probe_scalars(
        {"outputs": {"9121": {"scalar": [30.0]},
                     "9122": {"scalar": [2]}}}, edges)
    rec("B2a 锚点② 命中读数：rewrites = {15: {seconds: 30.0, batch_size: 2}}",
        got == {"15": {"seconds": 30.0, "batch_size": 2}}, "got=%r" % got)
    cases = [
        ("缺 outputs", {}),
        ("缺 probe_id", {"outputs": {"9122": {"scalar": [2]}}}),
        ("缺 scalar 键", {"outputs": {"9121": {}, "9122": {"scalar": [2]}}}),
        ("scalar 空列表", {"outputs": {"9121": {"scalar": []},
                                       "9122": {"scalar": [2]}}}),
        ("元素非数值", {"outputs": {"9121": {"scalar": ["30.0"]},
                                    "9122": {"scalar": [2]}}}),
    ]
    for name, th in cases:
        try:
            gw._read_probe_scalars(th, edges)
            rec("B2b 锚点② %s → hard_fail(shape_scalar_read_miss)" % name,
                False, "未 raise")
        except sr.ShapeHardFail as exc:
            rec("B2b 锚点② %s → hard_fail(shape_scalar_read_miss)" % name,
                exc.code == "shape_scalar_read_miss"
                and "shape scalar read miss @edge 15.seconds (probe 9121)"
                in str(exc) and exc.edges == edges,
                "code=%s msg=%s" % (exc.code, exc))


# --------------------------------------------------------------------------
# B3 锚点③ 改写（真实 apply_a / apply_cond_d 产物驱动）
# --------------------------------------------------------------------------
def b3_rewrite(gw, sr):
    g, r = _scalar_return_recipe(sr)
    dg = sr.apply_cond_d(sr.apply_a(g, r, "<probe>"), r,
                         {"positive": "p.safetensors",
                          "negative": "n.safetensors"})
    rewrites = {"15": {"seconds": 30.0, "batch_size": 2}}
    out = gw._rewrite_scalar_edges(dg, rewrites, _edges_two())
    ok = (out["15"]["inputs"]["seconds"] == 30.0
          and out["15"]["inputs"]["batch_size"] == 2
          and sr.validate_quiet(out) == [])
    rec("B3a 锚点③ 改写后字面量等于 history 标量 + validate_quiet 零悬空",
        ok, "inputs=%s bad=%s" % (out["15"]["inputs"], sr.validate_quiet(out)))
    # dg 缺 node → hard_fail
    dg2 = sr.apply_cond_d(sr.apply_a(g, r, "<probe>"), r,
                          {"positive": "p.safetensors",
                           "negative": "n.safetensors"})
    try:
        gw._rewrite_scalar_edges(dg2, {"999": {"seconds": 1.0}}, _edges_two())
        rec("B3b 锚点③ dg 缺 node → hard_fail(shape_scalar_read_miss)", False,
            "未 raise")
    except sr.ShapeHardFail as exc:
        rec("B3b 锚点③ dg 缺 node → hard_fail(shape_scalar_read_miss)",
            exc.code == "shape_scalar_read_miss"
            and "shape rewrite target missing @999" in str(exc),
            "code=%s msg=%s" % (exc.code, exc))
    # 改写后残留悬空（dg 另有悬空连线）→ hard_fail
    dg3 = sr.apply_cond_d(sr.apply_a(g, r, "<probe>"), r,
                          {"positive": "p.safetensors",
                           "negative": "n.safetensors"})
    dg3["9"]["inputs"]["model"] = ["999", 0]     # 人为残留悬空边（D 图在册节点）
    try:
        gw._rewrite_scalar_edges(dg3, rewrites, _edges_two())
        rec("B3c 锚点③ 改写后残留悬空 → hard_fail(shape_scalar_read_miss)",
            False, "未 raise")
    except sr.ShapeHardFail as exc:
        rec("B3c 锚点③ 改写后残留悬空 → hard_fail(shape_scalar_read_miss)",
            exc.code == "shape_scalar_read_miss"
            and "shape rewrite dangling @9.model" in str(exc),
            "code=%s msg=%s" % (exc.code, exc))


# --------------------------------------------------------------------------
# B4 cond_cache 标量持久化
# --------------------------------------------------------------------------
def _index_doc(gw):
    with open(gw._CONDCACHE_INDEX_FILE, encoding="utf-8") as f:
        return json.load(f)


def b4_condcache(gw):
    root = os.path.join(SCRATCH, "cond_cache_b4")
    if os.path.isdir(root):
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
        p_pos = os.path.join(root, "facade_cfp_fp1_pos.safetensors")
        p_neg = os.path.join(root, "facade_cfp_fp1_neg.safetensors")
        for p in (p_pos, p_neg):
            with open(p, "wb") as f:
                f.write(b"cond")
        # store 带 scalars → 条目含 scalars 子面 + edge_key 形制
        ok = gw.cond_cache_store("fp1", {"positive": p_pos, "negative": p_neg},
                                 8, scalars={"15.seconds": 30.0,
                                             "15.batch_size": 2})
        ent = (_index_doc(gw).get("entries") or {}).get("fp1") or {}
        rec("B4a cond_cache_store 写 scalars 子面（edge_key '<node>.<input>'）",
            ok and ent.get("scalars") == {"15.seconds": 30.0,
                                          "15.batch_size": 2},
            "ent=%s" % ent)
        rec("B4b lookup 命中返 keys（单值形制零触）",
            gw.cond_cache_lookup("fp1") == {"positive": p_pos,
                                            "negative": p_neg}, "")
        rec("B4c scalars_lookup 往返命中",
            gw.cond_cache_scalars_lookup("fp1") == {"15.seconds": 30.0,
                                                    "15.batch_size": 2}, "")
        # store 无 scalars → 条目无 scalars 键 + scalars_lookup None
        p2 = os.path.join(root, "facade_cfp_fp2_pos.safetensors")
        with open(p2, "wb") as f:
            f.write(b"cond")
        ok2 = gw.cond_cache_store("fp2", {"positive": p2}, 4)
        ent2 = (_index_doc(gw).get("entries") or {}).get("fp2") or {}
        rec("B4d 非 scalar_return 发 scalars 缺省不写（条目无 scalars 键）",
            ok2 and "scalars" not in ent2
            and gw.cond_cache_scalars_lookup("fp2") is None, "ent=%s" % ent2)
        # 旧索引条目手写无 scalars 键 → scalars_lookup None（存量兼容）
        doc = _index_doc(gw)
        doc["entries"]["fp_legacy"] = {"keys": {"positive": p2}, "bytes": 4,
                                       "ts": 1, "sig": None}
        with open(gw._CONDCACHE_INDEX_FILE, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)
        rec("B4e 存量无 scalars 子面条目 → scalars_lookup None",
            gw.cond_cache_scalars_lookup("fp_legacy") is None, "")
        # _scalars_to_rewrites：缺子面 / 缺 edge_key → hard_fail
        import split_rules as sr
        for name, scalars in [("缺 scalars 子面（None）", None),
                              ("缺 edge_key", {"15.seconds": 30.0})]:
            try:
                gw._scalars_to_rewrites(scalars, _edges_two())
                rec("B4f 命中侧 %s → hard_fail(shape_scalar_read_miss)" % name,
                    False, "未 raise")
            except sr.ShapeHardFail as exc:
                rec("B4f 命中侧 %s → hard_fail(shape_scalar_read_miss)" % name,
                    exc.code == "shape_scalar_read_miss"
                    and "shape cache scalar miss @" in str(exc),
                    "code=%s msg=%s" % (exc.code, exc))
        rec("B4g 命中侧 scalars 齐 → rewrites 归一",
            gw._scalars_to_rewrites({"15.seconds": 30.0, "15.batch_size": 2},
                                    _edges_two())
            == {"15": {"seconds": 30.0, "batch_size": 2}}, "")
        # 往返：rewrites → scalars → rewrites
        rec("B4h rewrites↔scalars 往返一致",
            gw._rewrites_to_scalars({"15": {"seconds": 30.0,
                                            "batch_size": 2}})
            == {"15.seconds": 30.0, "15.batch_size": 2}, "")
    finally:
        (gw._CONDCACHE_INDEX_FILE, gw.cond_cache_disk_free,
         gw.CONDCACHE_SAFETY_PAD_B, gw.CONDCACHE_MAX_ENTRIES,
         gw.CONDCACHE_MAX_TOTAL_B) = prev


# --------------------------------------------------------------------------
# B5 删闸后行为对照（票 §③-5 验收⑤ 删闸半·真实 run_generic_tsplit +
# _submit / _wait 桩化口径同册头部 L-3 / gated 执行体）：scalar_return
# 配方不再被入口硬拒发闸拦截，进入既有两阶段执行腿——T 腿恰 1 次 _submit
# 且 T 图含探针 9121/9122 注入，_wait 伪造 history 探针 scalar 命中读数，
# 搬运段推定桥文件预置后 D 图改写后字面量等于伪造标量、D 腿 _submit 恰
# 1 次。不 raise shape_scalar_return_unavailable。
# 断言边界写死：本格钉 T 腿到达 + 注入 + 读标量命中 + 搬运通达 + D 图
# 改写 + D 腿到达（搬运缺位时 run_generic_ab 兜底属既有语义·G1/G3 已
# 覆盖，不在本格断言）；B 图等后续段不在断言面。
# --------------------------------------------------------------------------
def b5_gate(gw, sr):
    _g, r = _scalar_return_recipe(sr)
    # 搬运段推定名律（split_gateway :3601-3606）：cfp None 时 prefix_pos =
    # "conditioning/facade_" + tag + "_ts"（tag = job.pid[:12]）；预置两桥
    # 文件使搬运段通达 D 腿。主仓 COMFY_OUT 经 env.comfy_out() 现读。
    job = _gated_job(_g)
    tag = job.pid[:12]
    os.makedirs(gw.EMBEDS, exist_ok=True)   # 搬运段 copyfile 目标目录
    bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
    made = []
    for suffix in ("_ts", "_ts_neg"):
        p = os.path.join(bridge_dir, "facade_%s%s_00001_.safetensors"
                         % (tag, suffix))
        os.makedirs(bridge_dir, exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(b"stub")
        made.append(p)
    calls, restore = _install_gated_stubs(
        gw, {"outputs": {"9121": {"scalar": [30.0]},
                         "9122": {"scalar": [2]}}})
    exc = None
    try:
        # lane 须带 host 名（D 腿 _submit_cid 缺位即 raise RuntimeError·
        # 缺位不猜 cid 律·:4548-4555）；T 腿宿主名由 _aux_pick 桩供给。
        gw.run_generic_tsplit(job, r, {"url": "http://dit:8188", "host": "dit1"})
    except sr.ShapeHardFail as e:
        exc = e
    finally:
        restore()
        for p in made:
            try:
                os.remove(p)
            except OSError:
                pass
    tg = calls["submit"][0][1] if calls["submit"] else {}
    dg = calls["submit"][1][1] if len(calls["submit"]) > 1 else {}
    rec("B5 删闸后行为对照：scalar_return 进入两阶段执行腿"
        "（T 腿 _submit 恰 1 次 + 9121/9122 注入 + D 图字面量改写等于伪造标量）",
        exc is None
        # T 腿恰 1 次（calls["submit"][0]）+ D 腿恰 1 次（[1]·dg15 已证改写）
        # + B 腿 _ab_leg_b 恰 1 次（[2]·既有三段收尾）；wait T/D/B 各 1 次。
        and len(calls["submit"]) == 3
        and calls["wait"] == 3
        and tg.get("9121") == {"class_type": "SaveScalarProbe",
                               "inputs": {"value": ["13", 1]}}
        and tg.get("9122") == {"class_type": "SaveScalarProbe",
                               "inputs": {"value": ["13", 1]}}
        and dg.get("15", {}).get("inputs", {}).get("seconds") == 30.0
        and dg.get("15", {}).get("inputs", {}).get("batch_size") == 2,
        "exc=%r n_submit=%d wait=%d tg9=%s dg15=%s"
        % (exc, len(calls["submit"]), calls["wait"],
           {k: v for k, v in tg.items() if k.startswith("9")},
           dg.get("15")))


# --------------------------------------------------------------------------
# B6 锚点落点源文本钉（M-1 / M-2 落点结构证据·不以 mock 冒充执行）
# --------------------------------------------------------------------------
def b6_layout():
    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8").read()
    checks = []
    # ① 注入点：apply_cond_t 调用 < _inject_scalar_probes < _submit(aux_url, tg
    i_t = src.index("tg = split_rules.apply_cond_t(g, recipe, prefix_pos,")
    i_inj = src.index("tg = _inject_scalar_probes(tg, _shape_edges)")
    i_sub_t = src.index("tpid = _submit(aux_url, tg,")
    checks.append(("B6a 锚点① 落点：apply_cond_t < 注入 < T 腿 _submit",
                   i_t < i_inj < i_sub_t))
    # ② 读标量落点（M-1）：th = _wait < _read_probe_scalars < finally:
    #     _seg_release / _aux_gate_release；外层 except ShapeHardFail 剥 T 行
    i_wait = src.index("th = _wait(aux_url, tpid)")
    i_read = src.index("scalar_rewrites = _read_probe_scalars(th, _shape_edges)")
    i_fin = src.index("finally:\n                _seg_release(tpid)", i_wait)
    i_ex = src.index("except split_rules.ShapeHardFail:", i_fin)
    i_fin_after = src.index("job.legs[:] = [l for l in job.legs if l[0] != \"T\"]\n            raise", i_ex)
    checks.append(("B6b 锚点② 落点（M-1）：读标量在内层 try 内、finally"
                   " 先行释放、except ShapeHardFail 剥 T 行后冒泡",
                   i_wait < i_read < i_fin < i_ex < i_fin_after
                   and "_aux_gate_release(job)" in src[i_fin:i_ex]))
    # ③ 改写点：apply_cond_d < _rewrite_scalar_edges < _submit(dit_url, dg
    i_cd = src.index("dg = split_rules.apply_cond_d(ag0, recipe, emb_names)")
    i_rw = src.index("dg = _rewrite_scalar_edges(dg, scalar_rewrites, _shape_edges)")
    i_sub_d = src.index("dpid = _submit(dit_url, dg,")
    checks.append(("B6c 锚点③ 落点：apply_cond_d < 改写 < D 腿 _submit",
                   i_cd < i_rw < i_sub_d))
    # cond_cache_store 调用点传 scalars=
    checks.append(("B6d 分叉② store 调用传 scalars=",
                   "cond_cache_store(\n                    cfp, keep_map, total_b,"
                   "\n                    scalars=" in src))
    # 删闸收口：raise 点零残留（split_gateway.py 源文本零命中）+ 捕获点 +
    # _wait 轮询语义逐字在位。split_rules.py:276 code 闭集注释保留不动
    # （历史 code 保留在闭集定义面属预期·本钉只钉 split_gateway.py 零命中）。
    checks.append(("B6e 删闸后零残留：split_gateway.py 无 shape_scalar_return_unavailable 字面",
                   "shape_scalar_return_unavailable" not in src))
    checks.append(("B6f run_split 捕获点逐字在位",
                   "    try:\n        recipe = split_rules.resolve_recipe(g)\n"
                   "    except split_rules.ShapeHardFail:\n        raise" in src))
    checks.append(("B6g _wait 轮询语义逐字在位（返 h[pid]）",
                   '            return h[pid]' in src
                   and "def _wait(base, pid, timeout=3600):" in src))
    for name, ok in checks:
        rec(name, ok, "")


# --------------------------------------------------------------------------
# GATED 闸后集成（SCALAR_RETURN_GATE_REMOVED=1 时启用·默认不执行不计绿）
#
# 启用条件（M-3 闭合·写死）：G1–G4 执行体均驱动真实 run_generic_tsplit，
# 硬拒发闸在入口即检（scalar_return 配方先于分叉① / T 腿 _submit raise），
# 故执行级断言**不可绕过闸**——闸未删时启用本区四格具名红（非静默绿），
# 删闸后（探针注册验收回执在位）启用态 34 checks 全绿预期。helper 级读标量
# / 注入层断言已由 B2 / B1c 闸在位覆盖；G2 / G4 的执行级 legs / 释放对称 /
# 零 ab 计数断言只在删闸后可执行，不得以结构复刻冒充 run_generic_tsplit
# 全链。桩化口径同册头部（L-3）：模块级 monkeypatch 执行腿 I/O 面与段释放
# 记号面，try/finally 恢复原函数，不替换锚点 helper 与 run_generic_tsplit
# 主体。
# --------------------------------------------------------------------------
_GATED_STUB_NAMES = (
    "_submit", "_wait", "_aux_pick", "_pre_submit_calibrate", "_gauge_pre",
    "_weight_gauge_register", "_seg_register", "_seg_release",
    "_aux_gate_mark", "_aux_gate_release", "run_generic_ab",
    "cond_cache_switch_face")


def _install_gated_stubs(gw, wait_history):
    """安装 G1–G4 共用桩：_submit 捕获图并返 pid、_wait 返 wait_history、
    段释放 / aux 门记号计数、run_generic_ab 计数。返 (calls, restore)。"""
    calls = {"submit": [], "wait": 0, "reg": 0, "rel": 0,
             "mark": 0, "gate_rel": 0, "ab": 0}
    orig = {n: getattr(gw, n) for n in _GATED_STUB_NAMES}

    def _fake_submit(base, graph, cid, front=False):
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return wait_history

    gw._submit = _fake_submit
    gw._wait = _fake_wait
    gw._aux_pick = lambda seg, preferred=None: {
        "url": "http://aux:8188", "name": "aux1"}
    gw._pre_submit_calibrate = lambda *a, **k: None
    gw._gauge_pre = lambda *a, **k: None
    gw._weight_gauge_register = lambda *a, **k: None
    gw._seg_register = lambda *a: calls.__setitem__("reg", calls["reg"] + 1)
    gw._seg_release = lambda *a: calls.__setitem__("rel", calls["rel"] + 1)
    gw._aux_gate_mark = lambda *a: calls.__setitem__("mark", calls["mark"] + 1)
    gw._aux_gate_release = lambda *a: calls.__setitem__(
        "gate_rel", calls["gate_rel"] + 1)
    gw.run_generic_ab = lambda *a, **k: calls.__setitem__(
        "ab", calls["ab"] + 1) or "ab"
    gw.cond_cache_switch_face = lambda: False

    def restore():
        for n, v in orig.items():
            setattr(gw, n, v)

    return calls, restore


def _gated_job(g):
    return types.SimpleNamespace(graph=g, pid="gated-pid-1234567890",
                                 legs=[], phase="?", state="running")


def _g2_g4_gate_red(exc):
    """闸未删时启用：run_generic_tsplit 入口 raise 闸 code，执行体未到达。"""
    return exc.code == "shape_scalar_return_unavailable"


def g1_g3(gw, sr):
    """G1 注入图捕获 + G3 _wait 命中续行（搬运缺位既有兜底）。"""
    g, r = _scalar_return_recipe(sr)
    calls, restore = _install_gated_stubs(
        gw, {"outputs": {"9121": {"scalar": [30.0]},
                         "9122": {"scalar": [2]}}})
    try:
        try:
            gw.run_generic_tsplit(_gated_job(g), r, {"url": "http://dit:8188"})
        except sr.ShapeHardFail as exc:
            if _g2_g4_gate_red(exc):
                rec("G1 集成：注入图捕获（9121/9122 入 T 腿 _submit 图）",
                    False, "闸未删：run_generic_tsplit raise %s" % exc.code)
                rec("G3 集成：_wait 命中 history → 流程续行（搬运缺位既有兜底）",
                    False, "闸未删：raise %s" % exc.code)
                return
            raise
        tg = calls["submit"][0][1] if calls["submit"] else {}
        rec("G1 集成：注入图捕获（9121/9122 入 T 腿 _submit 图）",
            tg.get("9121") == {"class_type": "SaveScalarProbe",
                               "inputs": {"value": ["13", 1]}}
            and tg.get("9122") == {"class_type": "SaveScalarProbe",
                                   "inputs": {"value": ["13", 1]}},
            "tg9=%s" % {k: v for k, v in tg.items() if k.startswith("9")})
        rec("G3 集成：_wait 命中 history → 流程续行（搬运缺位既有兜底）",
            calls["wait"] == 1 and calls["ab"] == 1, "calls=%s" % calls)
    finally:
        restore()


def g2_read_miss(gw, sr):
    """G2（M-1 执行级）：_wait 伪造缺 scalar history 四路参数化（缺 outputs
    / 缺 scalar 键 / 空列表 / 非数值）→ ShapeHardFail(shape_scalar_read_miss)
    冒泡；每路断言 job.legs 零 ("T", ...) / ("D", ...) 行、_seg_register 与
    _seg_release 配对计数各 1、_aux_gate_mark 与 _aux_gate_release 配对各 1、
    T 腿 _submit 恰 1 次、run_generic_ab 零调用（finally 先行释放后 raise
    冒泡，释放对称）。四路合并一格：任一路不合即红并列明细。"""
    cases = [
        ("缺 outputs", {}),
        ("缺 scalar 键", {"outputs": {"9121": {},
                                     "9122": {"scalar": [2]}}}),
        ("scalar 空列表", {"outputs": {"9121": {"scalar": []},
                                      "9122": {"scalar": [2]}}}),
        ("元素非数值", {"outputs": {"9121": {"scalar": ["30.0"]},
                                   "9122": {"scalar": [2]}}}),
    ]
    bad = []
    for name, history in cases:
        g, r = _scalar_return_recipe(sr)
        calls, restore = _install_gated_stubs(gw, history)
        job = _gated_job(g)
        try:
            try:
                gw.run_generic_tsplit(job, r, {"url": "http://dit:8188"})
                bad.append("%s 未 raise" % name)
                continue
            except sr.ShapeHardFail as exc:
                if _g2_g4_gate_red(exc):
                    bad.append("%s 闸未删：raise %s（执行级待删闸后启用）"
                               % (name, exc.code))
                    continue
                ok = (exc.code == "shape_scalar_read_miss"
                      and not any(l[0] in ("T", "D") for l in job.legs)
                      and calls["reg"] == 1 and calls["rel"] == 1
                      and calls["mark"] == 1 and calls["gate_rel"] == 1
                      and len(calls["submit"]) == 1 and calls["ab"] == 0)
                if not ok:
                    bad.append("%s code=%s legs=%s calls=%s"
                               % (name, exc.code, job.legs, calls))
        finally:
            restore()
    rec("G2 集成（M-1）：_wait 缺 scalar 四路 → shape_scalar_read_miss"
        " + legs 零 T/D + register/release 配对各 1 + aux 门配对各 1",
        not bad, "; ".join(bad))


def g4_inject_dangling(gw, sr):
    """G4（M-2 执行级）：shape.edges 边源 ∉ T 图（src="999"）→ 注入后
    validate_quiet(tg) 悬空 → ShapeHardFail(code="shape_unreachable") 炸穿，
    断言零 run_generic_ab 调用、零 _submit 调用、legs 零 T/D。
    判据边界写死：T 图注入后悬空 = 探针边源不在 apply_cond_t 产物（cond
    闭包子树）= shape 数据管线异常，炸穿不兜底；D 图 validate_quiet 悬空
    → run_generic_ab 兜底是既有基线行为（split_gateway :3681），两图处置
    分立——本格只断言 T 图侧炸穿，与 D 图兜底零混淆。"""
    g, r = _scalar_return_recipe(sr)
    r = copy.deepcopy(r)
    r["shape"]["edges"] = [
        {"node": "15", "input": "seconds", "src": "999", "src_index": 0},
        {"node": "15", "input": "batch_size", "src": "13", "src_index": 1}]
    calls, restore = _install_gated_stubs(
        gw, {"outputs": {"9121": {"scalar": [30.0]},
                         "9122": {"scalar": [2]}}})
    job = _gated_job(g)
    try:
        try:
            gw.run_generic_tsplit(job, r, {"url": "http://dit:8188"})
            rec("G4 集成（M-2）：注入后悬空 → shape_unreachable 炸穿、零 ab/零 _submit",
                False, "未 raise")
            return
        except sr.ShapeHardFail as exc:
            if _g2_g4_gate_red(exc):
                rec("G4 集成（M-2）：注入后悬空 → shape_unreachable 炸穿、零 ab/零 _submit",
                    False, "闸未删：run_generic_tsplit raise %s" % exc.code)
                return
            rec("G4 集成（M-2）：注入后悬空 → shape_unreachable 炸穿、零 ab/零 _submit",
                exc.code == "shape_unreachable" and calls["ab"] == 0
                and not calls["submit"]
                and not any(l[0] in ("T", "D") for l in job.legs),
                "code=%s calls=%s legs=%s" % (exc.code, calls, job.legs))
    finally:
        restore()


def gated_integration(gw, sr):
    """闸删除后执行的集成格：_submit / _wait 桩计数（L-3 桩化口径同册头部）。
    本轮闸在位：不执行；读数诚实记 GATED。"""
    if os.environ.get("SCALAR_RETURN_GATE_REMOVED") != "1":
        gated("G1 集成：注入图捕获（9121/9122 入 T 腿 _submit 图）")
        gated("G2 集成（M-1）：_wait 缺 scalar history → raise 时 legs 零 T/D"
              " + _seg_register/_seg_release 配对计数各 1")
        gated("G3 集成：_wait 命中 history → 流程续行搬运段、零炸穿")
        gated("G4 集成（M-2）：注入后悬空 → shape_unreachable 炸穿、零 ab/零 _submit")
        return
    g1_g3(gw, sr)
    g2_read_miss(gw, sr)
    g4_inject_dangling(gw, sr)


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
    b1_inject(gw, sr)
    b2_read(gw, sr)
    b3_rewrite(gw, sr)
    b4_condcache(gw)
    b5_gate(gw, sr)
    b6_layout()
    gated_integration(gw, sr)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red, %d gated"
          % (len(RESULTS), len(RESULTS) - len(red), len(red), len(GATED)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

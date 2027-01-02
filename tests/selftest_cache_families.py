#!/usr/bin/env python3
r"""TK-UNIGW-TERMDOM-20261215-1 刀一行为钉册拆分件（cache_families 册）：三族缓存指纹与行为。

来源＝tests/selftest_termdom_rename.py 按域拆分（STRUCT-GOV-BATCH1-20270102
事项一）；收纳格：t13~t26 三族（condcache t13-t16 / reflatent t17-t20 /
ditout t21-t26：fingerprint＋behaviour＋sweep＋static）＋全部册内 helper
（_cc_*＋_seg_of / _rl_* / _dt_*；helper 跨族调用，册内封闭、禁按族拆分）。
判据、rec 格名与断言值逐字不变；前导 :97-147 完整誊录（FIX_PROFILE/FIX_DECL
env 在 import split_gateway 前全局生效，禁按直接引用裁剪）。
形制＝in-process 免真机；解释器口径＝基座 anaconda；exit≠0 即红。
"""
import ast
import hashlib
import io
import json
import os
import sys
import threading
import time
import contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="termdom_rename_")

# 夹具档案＝三枚带 watch 段宿主（_managed_hosts 三行面）＝GATEWAY_PROFILE 指此
FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1, "watch": {"script": "start_comfyui.bat",
                                   "cwd": "C://fixture"}},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1,
             "watch": {"script": "start_comfyui_tv.bat", "cwd": "C://fixture"}},
            {"name": "V6", "url": "http://127.0.0.1:3001",
             "services": ["V"], "slots": 1,
             "watch": {"script": "start_comfyui_vae.bat", "cwd": "C://fixture"}},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture",
    }, f)

# rev-EXPWLIST-20261216-1 夹具隔离钉＝缺省态申报夹具＝真件副本去 status_exposure
# 附挂节（运行申报件已按 A 申领挂白名单＝活体在岗态；本册 T3d/T3g 缺省态钉
# 判定面对象＝「申报缺位/无附挂节」态＝夹具自造指 GATEWAY_DECLARATION＝
# 随 cg import 前设值＝装载器单源读 env）。外露臂钉另自造 decl_exp（下臂）。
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
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 parity/consume_legs 口径）
import split_gateway as cg  # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


_SIBLING_CACHE = {}


def _sibling_grid_results(book):
    """拆册互查格证据源：子进程直跑姊妹册，解析其 rec PASS/FAIL 行。
    嵌套保护＝TERMDOM_ROLLCALL_NESTED=1 时不再下钻（姊妹册内互查格以
    自身册内 RESULTS 为准，缺失即如实红）；判据口径（逐名在场＋零红）
    与拆前单进程 RESULTS 互查恒等，仅证据采集面由进程内改子进程。"""
    if os.environ.get("TERMDOM_ROLLCALL_NESTED"):
        return {}
    if book in _SIBLING_CACHE:
        return _SIBLING_CACHE[book]
    import subprocess
    env = dict(os.environ)
    env["TERMDOM_ROLLCALL_NESTED"] = "1"
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, book)],
                           capture_output=True, text=True, timeout=300,
                           env=env)
        out = r.stdout
    except Exception:
        out = ""
    res = {}
    for ln in out.splitlines():
        if ln.startswith("PASS  "):
            res[ln[6:]] = True
        elif ln.startswith("FAIL  "):
            res[ln[6:].split("  ::")[0]] = False
    _SIBLING_CACHE[book] = res
    return res



def t13_condcache_fingerprint():
    """rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1）F 系指纹格＝cond_fingerprint
    纯函数九钉（票 §②-5）：F-a 同图双算字面等／F-b 素材改一字节 fp 变／
    F-c prompt 改一字 fp 变／F-d TE 权重枚名改 fp 变／F-e 未知类引素材扩展名
    →None／F-f 素材缺位→None／F-g cond=None 族不适用→None／F-h 同 widget 差图
    ＝structure_signature 恒等而 fp 不等（口径独立律自钉＝不复用配方签名）。
    rev-CONDCACHE-EMPTYTEXT 随动三钉（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1
    票 §②-3）：F-i 空 caption＋lyrics→None／F-j 纯空白 caption→None／
    F-k 正常 caption→fp 照算非 None＋同图双算恒等＋改前基线字面恒等
    （零误伤直证＋语义恒等直证双件）。
    素材路径解析＝相对 join env.comfy_input()＝本册 COMFY_ROOT=TMP 夹具根。
    夹具内联＝零仓外文件（沿 T11/T12 形制）。"""
    import split_rules as sr

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}

    indir = os.path.join(TMP, "input")
    os.makedirs(indir, exist_ok=True)
    ref = os.path.join(indir, "cc_ref.png")
    with open(ref, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v1")

    def _mk(text="hello world", clipname="clip_vit.safetensors",
            seed=42):
        return {"1": _n("UNETLoader", unet_name="model.safetensors"),
                "2": _n("CLIPLoader", clip_name=clipname,
                        type="sd15"),
                "3": _n("EmptyLatentImage"),
                "11": _n("LoadImage", image="cc_ref.png"),
                "4": _n("CLIPTextEncode", clip=["2", 0], text=text,
                        image=["11", 0]),
                "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
                "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                        negative=["5", 0], latent_image=["3", 0],
                        seed=seed, steps=20),
                "8": _n("VAELoader", vae_name="vae.safetensors"),
                "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
                "10": _n("SaveImage", images=["9", 0])}

    g = _mk()
    c = sr.cond_split_info(g, "7")
    fp1 = sr.cond_fingerprint(g, c)
    fp2 = sr.cond_fingerprint(g, c)
    rec("F-a same graph double-compute fp literal equal",
        bool(c) and fp1 is not None and fp1 == fp2 and len(fp1) == 24,
        "fp1=%s fp2=%s" % (fp1, fp2))

    with open(ref, "wb") as f:                       # F-b 素材一字节变
        f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v2")
    fp_b = sr.cond_fingerprint(g, sr.cond_split_info(g, "7"))
    rec("F-b material one-byte change -> fp changes",
        fp_b is not None and fp_b != fp1, "got=%s" % fp_b)
    with open(ref, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v1")

    g_c = _mk(text="hello worlb")                    # F-c prompt 一字变
    rec("F-c prompt one-char change -> fp changes",
        sr.cond_fingerprint(g_c, sr.cond_split_info(g_c, "7")) != fp1, "")

    g_d = _mk(clipname="clip_vit_B.safetensors")     # F-d TE 权重枚名变
    rec("F-d TE weight name change -> fp changes",
        sr.cond_fingerprint(g_d, sr.cond_split_info(g_d, "7")) != fp1, "")

    g_e = _mk()                                      # F-e 未知类引素材扩展名
    g_e["4"] = _n("SomeUnknownEncode", clip=["2", 0], text="hello world",
                  other_file="cc_ref.png")
    rec("F-e unknown class widget value ends with media suffix -> fp None",
        sr.cond_fingerprint(g_e, sr.cond_split_info(g_e, "7")) is None, "")

    os.remove(ref)                                   # F-f 素材缺位
    rec("F-f material file absent -> fp None (缺位不猜＝只紧不松)",
        sr.cond_fingerprint(g, sr.cond_split_info(g, "7")) is None, "")
    with open(ref, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v1")

    rec("F-g cond=None family -> fp not applicable (None)",
        sr.cond_fingerprint(g, None) is None
        and sr.cond_fingerprint(g, {}) is None, "")

    g_h = _mk()                                    # F-h closure 内 widget 差
    g_h["4"]["inputs"]["weight"] = 0.8             # （TE 侧面值＝签名零含值）
    rec("F-h widget-only diff: structure_signature identical while fp differs (口径独立律自钉)",
        sr.structure_signature(g) == sr.structure_signature(g_h)
        and sr.cond_fingerprint(g_h, sr.cond_split_info(g_h, "7")) != fp1,
        "sig=%s" % sr.structure_signature(g))

    # ---- rev-CONDCACHE-EMPTYTEXT 三钉（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1
    # 票 §②-3＝t13 F 系指纹格随动：F-i 空 caption／F-j 纯空白 caption／F-k
    # 正常 caption＝零误伤直证＋语义恒等直证双件）----
    # music3 域键名实证形制＝closure 内节点 13 具名文本键 caption/lyrics
    # （证据件 §44-59 canonical 行实况＝键名册在册面值直证；票面白纸＝键名
    # 册以 music3 现网图实证为准＝caption/lyrics 面值在场故照册施工）。
    # 改前基线锚＝施工轮离线重算直证（.scratch 探针④/⑤）：模板原值图
    # （caption=""＋lyrics=""＋seed=0 全键集）＝e0d8c7215f43e47ae819ed88
    # ＝在册毒条目同值；caption=真值图＝e166f2b459014934557096a7＝零误伤
    # 恒等对拍锚（改前 HEAD 版离线实算＝同值双算恒等）。
    def _mk3(caption="", lyrics="", seed=0):
        return {"7": _n("CLIPLoader",
                        clip_name="minimax_music3_text_encoder_pruned_int8_convrot.safetensors",
                        device="default", type="minimax"),
                "10": _n("ConditioningZeroOut", conditioning=["13", 0]),
                "13": _n("MiniMaxMusic3TextEncode", clip=["7", 0],
                         caption=caption, lyrics=lyrics, seed=seed,
                         cfg_scale=1.7, max_duration=120.0, top_k=50),
                "9": _n("KSampler", model=["1", 0], positive=["13", 0],
                        negative=["10", 0], latent_image=["3", 0],
                        seed=0, steps=20)}

    g_i = _mk3(caption="", lyrics="", seed=0)
    rec("F-i empty caption+lyrics fixture -> fp None (拒缓存直证＝第六型)",
        sr.cond_fingerprint(g_i, sr.cond_split_info(g_i, "9")) is None, "")

    g_j = _mk3(caption="   ", lyrics="")
    rec("F-j whitespace-only caption -> fp None (纯空白族＝提示词缺位)",
        sr.cond_fingerprint(g_j, sr.cond_split_info(g_j, "9")) is None, "")

    g_k = _mk3(caption="轻快的午后钢琴小品，温暖明亮",
               lyrics="轻快的午后钢琴小品，温暖明亮", seed=0)
    fp_k = sr.cond_fingerprint(g_k, sr.cond_split_info(g_k, "9"))
    fp_k_head = None
    # 改前基线锚＝施工轮离线重算直证（.scratch 探针⑤/⑦＝HEAD 版 split_rules
    # 离线实算同图双键真值图＝f5fe53c98f83ba2a636c83a3＝改前/改后同值恒等）
    fp_k_head = "f5fe53c98f83ba2a636c83a3"
    rec("F-k normal caption -> fp computed non-None + same-graph double-compute equal + pre-change baseline literal identity (零误伤直证＋语义恒等直证双件)",
        fp_k is not None and len(fp_k) == 24
        and fp_k == sr.cond_fingerprint(g_k, sr.cond_split_info(g_k, "9"))
        and fp_k == fp_k_head,
        "fp_k=%s head=%s" % (fp_k, fp_k_head))




def _cc_fixture_env(cg_mod):
    """rev-CONDCACHE K/R/G9 系夹具面＝落盘三根＋索引复位（tmp 内零仓污染）。
    返回 (tag_paths, reset_fn)。"""
    for d in (os.path.join(TMP, "output", "conditioning"),
              os.path.join(TMP, "models", "embeddings"),
              cg_mod.CONDCACHE_ROOT):
        os.makedirs(d, exist_ok=True)

    def reset():
        try:
            os.remove(cg_mod._CONDCACHE_INDEX_FILE)
        except OSError:
            pass
        for f in os.listdir(cg_mod.CONDCACHE_ROOT):
            try:
                os.remove(os.path.join(cg_mod.CONDCACHE_ROOT, f))
            except OSError:
                pass
    reset()
    return reset




def _cc_graph_and_recipe():
    import split_rules as sr

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}
    indir = os.path.join(TMP, "input")
    os.makedirs(indir, exist_ok=True)
    with open(os.path.join(indir, "cc_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v1")
    g = {"1": _n("UNETLoader", unet_name="model.safetensors"),
         "2": _n("CLIPLoader", clip_name="clip_vit.safetensors"),
         "3": _n("EmptyLatentImage"),
         "11": _n("LoadImage", image="cc_ref.png"),
         "4": _n("CLIPTextEncode", clip=["2", 0], text="hello world",
                 image=["11", 0]),
         "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
         "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                 negative=["5", 0], latent_image=["3", 0], seed=42),
         "8": _n("VAELoader", vae_name="vae.safetensors"),
         "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
         "10": _n("SaveImage", images=["9", 0])}
    r, why = sr.derive(g)
    return g, r, why




def _seg_of(graph):
    """rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝旧段 cid 形制
    facade-<tag>-<lane> 整机退场＝三夹具族（_cc/_rl/_h3）共用模块级 seg 推导
    腿＝改按提交图构造事实分类（SaveConditioning=T／ConditioningLoader=D／
    SaveLatent=A／余=B）＝零 cid 字面耦合＝判定语义零变＝沿随修口径＝A 判先
    因命中路 A 图含 LoadLatent(9012)＋SaveLatent(save 桥)＝SaveLatent 唯一
    构造事实。"""
    cls = {n.get("class_type") for n in graph.values()}
    if "SaveConditioning" in cls:
        return "T"
    if "ConditioningLoader" in cls:
        return "D"
    if "SaveLatent" in cls:
        return "A"
    return "B"




def _cc_install_stubs(cg_mod, seen):
    """K 系夹具＝monkeypatch cg._submit/_wait/_aux_pick（票 §②-5 具名夹具面）
    ＋准入/计量腿静默（夹具不依赖真机 RAM 读数＝零扰动提交面桩）。
    T 段桩＝按图内 SaveConditioning filename_prefix 面值写推定名落盘件
    （沿原生落盘律＝推定名律的夹具镜像）；D 段桩＝写 Latent 桥面＋回 ui face。"""
    prev = {}
    # TK-MAINT-ABLEG-ADMISSION-20261225-1: _pre_submit_calibrate reads
    # real nvidia-smi free memory; fixture stays host-independent via a
    # silent-admit stub. _free is stubbed too (reclaim leg /free no-op).
    for name in ("_aux_pick", "_submit", "_wait", "_free",
                 "_pre_submit_calibrate",
                 "_weight_admission_or_reject", "_ram_admission_or_reject",
                 "_weight_gauge_register", "_gauge_pre"):
        prev[name] = getattr(cg_mod, name)

    def _aux_pick(seg, preferred=None):
        return {"url": "http://127.0.0.1:9", "name": "cc-fixture"}

    def _submit(base, graph, cid, front=False):
        seen["submits"].append(cid + "#sub-" + _seg_of(graph))
        seg = _seg_of(graph)
        # TK-MAINT-ABLEG-ADMISSION-20261225-1: pre-B reclaim consume
        # graph (EmptyLatentImage -> SaveLatent, prefix
        # latents/ab-pre-b-reclaim/) classifies as A via _seg_of
        # (SaveLatent present) — keep it out of seen["graphs"] so the
        # recorded A graph stays the real A-leg graph, and mark the
        # submit explicitly so count assertions keep their meaning.
        if any(n.get("class_type") == "SaveLatent"
               and (n.get("inputs") or {}).get("filename_prefix")
               == "latents/ab-pre-b-reclaim/" for n in graph.values()):
            seen["submits"][-1] = cid + "#sub-RECLAIM"
            return "pid-RECLAIM-" + cid
        seen["graphs"][seg] = graph
        if seg == "T":
            for node in graph.values():
                if node.get("class_type") == "SaveConditioning":
                    pfx = node["inputs"]["filename_prefix"]
                    dst = os.path.join(TMP, "output", "conditioning",
                                       os.path.basename(pfx)
                                       + "_00001_.safetensors")
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    with open(dst, "wb") as f:
                        f.write(b"cond-bytes-" + pfx.encode())
        elif seg == "D":
            dst = os.path.join(TMP, "output", "cc_latent_00001_.latent")
            with open(dst, "wb") as f:
                f.write(b"latent-bytes")
        return "pid-" + seg + "-" + cid

    def _wait(base, pid, timeout=3600):
        seg = pid.split("-")[1]
        if seg == "D":
            return {"status": {"status_str": "success"},
                    "outputs": {"9001": {"images": [{
                        "filename": "cc_latent_00001_.latent",
                        "subfolder": "", "type": "output"}]}}}
        return {"status": {"status_str": "success"}, "outputs": {}}

    cg_mod._aux_pick = _aux_pick
    cg_mod._submit = _submit
    cg_mod._wait = _wait
    cg_mod._free = lambda *a, **k: None
    cg_mod._pre_submit_calibrate = lambda *a, **k: None
    cg_mod._weight_admission_or_reject = lambda *a, **k: None
    cg_mod._ram_admission_or_reject = lambda *a, **k: None
    cg_mod._weight_gauge_register = lambda *a, **k: None
    cg_mod._gauge_pre = lambda *a, **k: (None, None)
    return prev




def _cc_restore(cg_mod, prev):
    for name, fn in prev.items():
        setattr(cg_mod, name, fn)




def t14_condcache_behaviour():
    """rev-CONDCACHE K 系行为格（G-K2＝腿提交计数主判点）＋K-d 开关/容量装载
    腿格＋G-K7 开关缺省零流量格：
      K-a 同图二投＝第一次 T 提交计数 1＋索引一行＋缓存根两枚保温件；第二次
          T 提交计数 0、legs 面无 ("T",…)、D 注入 emb 名＝缓存根件名（命中
          路＝当发瞬时件复制进 embeddings 供 load 读＝D 提交时点 embeddings
          两枚在岗直证）、收口后 embeddings 瞬时件删尽缓存根保温件在位；
      K-b 素材改字节三投＝T 提交计数 1（必 miss）；
      K-c 开关 False＝命名前缀面值＝"conditioning/facade_"+tag+"_ts" 字面
          恒等＋收口全删＋缓存根零文件零索引行（现路字节级不变＝G-K7）；
      K-d 装载腿＝申报夹具 cond_cache true／cap 5000 读到值＋坏面值归因回退
          ＋check_shape 两式（布尔闸／非负整数闸）。"""
    reset = _cc_fixture_env(cg)
    g, recipe, why = _cc_graph_and_recipe()
    rec("K0 fixture recipe carries cond face",
        why == "ok" and recipe.get("cond") is not None, "why=%s" % why)
    if why != "ok" or not recipe.get("cond"):
        return

    seen = {"submits": [], "graphs": {}}
    prev = _cc_install_stubs(cg, seen)
    sw_prev, cap_prev, df_prev = (cg.cond_cache_switch_face,
                                  cg.cond_cache_cap_face,
                                  cg.cond_cache_disk_free)
    dt_prev = cg.ditout_switch_face
    cg.ditout_switch_face = lambda: False   # 载体三开闸 true＝单点回切隔离（沿 t22 rl_prev 形制）
    outs_dir = os.path.join(TMP, "output", "conditioning")
    try:
        # ---- G-K7 rev-CACHEON 改判＝开闸态读数（真申报件 value=true 在场＋
        # 开关单点可回切 false＝回切即字节级回 G-K7 承诺态）----
        decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                              encoding="utf-8"))
        rec("K-c0 declaration open-gate values cond_cache=true / cond_cache_cap=0"
            "（TK-OPS-CACHEON-20261219-1 开闸态在场＝cap 0 自动派生零动）",
            (decl.get("cond_cache") or {}).get("value") is True
            and (decl.get("cond_cache_cap") or {}).get("value") == 0,
            "cc=%r cap=%r" % (decl.get("cond_cache"),
                              decl.get("cond_cache_cap")))
        rec("K-c1 switch face open-gate True from declaration"
            "（真装载腿热读真申报件＝开闸态在场零 monkeypatch·TK-OPS-CACHEON）",
            cg.cond_cache_switch_face() is True, "")
        # 开闸态真值路＝tsplit 现路走缓存路读数（首投 miss＝cfp 前缀族命名＋
        # 缓存根两枚保温件＋索引一行＝真装载腿零 monkeypatch＝真申报件驱动）
        reset()
        seen["submits"].clear()
        job = cg.Job("aabbccddeeff0011", "split", g)
        cg.run_generic_tsplit(job, recipe, None)
        tag = job.pid[:12]
        tg = seen["graphs"].get("T") or {}
        prefixes = sorted(n["inputs"]["filename_prefix"]
                          for n in tg.values()
                          if n.get("class_type") == "SaveConditioning")
        cfp_now = None
        import split_rules as _sr_cc
        cfp_now = _sr_cc.cond_fingerprint(g, recipe.get("cond") or {})
        idx_cc = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8")) \
            if os.path.isfile(cg._CONDCACHE_INDEX_FILE) else {}
        entries_cc = idx_cc.get("entries") or {}
        rec("K-c switch open-gate: tsplit 现路走缓存路读数（cfp 前缀族面值＋"
            "缓存根两枚保温件＋索引一行＝开闸态真值路改判·TK-OPS-CACHEON）",
            cfp_now is not None
            and prefixes == ["conditioning/facade_cfp_" + cfp_now + "_ts",
                             "conditioning/facade_cfp_" + cfp_now + "_ts_neg"]
            and list(entries_cc) == [cfp_now]
            and len(((entries_cc.get(cfp_now) or {}).get("keys") or {})) == 2
            and len([f for f in os.listdir(cg.CONDCACHE_ROOT)
                     if f.startswith("facade_cfp_")]) == 2,
            "prefixes=%s cfp=%s root=%s" % (prefixes, cfp_now,
                                            os.listdir(cg.CONDCACHE_ROOT)))
        # 回切 leg＝开关单点回切 false（夹具垫点＝K-a 系 monkeypatch 同制）
        # ＝回切即字节级回 G-K7 承诺态（tag 前缀字面恒等＋缓存根零触）
        cg.cond_cache_switch_face = lambda: False
        reset()
        seen["submits"].clear()
        jobb = cg.Job("aabbccddeeff0012", "split", g)
        cg.run_generic_tsplit(jobb, recipe, None)
        tagb = jobb.pid[:12]
        tgb = seen["graphs"].get("T") or {}
        prefixesb = sorted(n["inputs"]["filename_prefix"]
                           for n in tgb.values()
                           if n.get("class_type") == "SaveConditioning")
        rec("K-c flip-back False: prefix literal identity conditioning/"
            "facade_<tag>_ts[_neg] + collect cleans all + cache root zero"
            "（单点回切＝字节级回 G-K7 承诺态自证）",
            prefixesb == ["conditioning/facade_" + tagb + "_ts",
                          "conditioning/facade_" + tagb + "_ts_neg"]
            and not os.listdir(cg.CONDCACHE_ROOT)
            and not os.path.isfile(cg._CONDCACHE_INDEX_FILE)
            and not [f for f in os.listdir(
                os.path.join(TMP, "models", "embeddings"))],
            "prefixes=%s root=%s" % (prefixesb, os.listdir(cg.CONDCACHE_ROOT)))

        # ---- K-a 开关开＝同图二投＝T 腿零提交直读落盘件 ----
        reset()
        cg.cond_cache_switch_face = lambda: True
        cg.cond_cache_cap_face = lambda: 1 << 40
        cg.cond_cache_disk_free = lambda: 1 << 40
        seen["submits"].clear()
        emb_dir = os.path.join(TMP, "models", "embeddings")
        job1 = cg.Job("11223344556600aa", "split", g)
        cg.run_generic_tsplit(job1, recipe, None)
        t_subs_1 = [c for c in seen["submits"] if c.endswith("-T")]
        idx = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
        root_files = sorted(os.listdir(cg.CONDCACHE_ROOT))
        entries = idx.get("entries") or {}
        fps = list(entries)
        keep0 = sorted((entries[fps[0]].get("keys") or {}).values()) \
            if len(fps) == 1 else []
        rec("K-a1 first submit: T count 1 + one index row + two keep files in cache root (facade_cfp_ family)",
            len(t_subs_1) == 1 and idx.get("__v__") == 1 and len(fps) == 1
            and len(keep0) == 2
            and all(os.path.isfile(p) for p in keep0)
            and all(os.path.basename(p).startswith("facade_cfp_")
                    for p in keep0),
            "T=%s fps=%s root=%s" % (t_subs_1, fps, root_files))
        rec("K-a2 first pass collect: embeddings transient deleted, cache root kept",
            not [f for f in os.listdir(emb_dir) if "facade" in f]
            and len(keep0) == 2 and all(os.path.isfile(p) for p in keep0),
            "emb=%s" % os.listdir(emb_dir))
        # 二投＝同图同素材
        seen["submits"].clear()
        job2 = cg.Job("998877665544bbee", "split", g)
        emb_at_dsubmit = []
        stub_submit = cg._submit       # 当前在位＝桩（写夹具落盘件）

        def _submit_watch(base, graph, cid, front=False):
            if _seg_of(graph) == "D":   # rev-BRIDGECID 随修＝seg 按图构造
                # 事实分类（旧 cid 尾段推导腿随旧形制退场随滚＝语义零变）
                emb_at_dsubmit.extend(
                    f for f in os.listdir(emb_dir) if "facade_cfp_" in f)
            return stub_submit(base, graph, cid, front)
        cg._submit = _submit_watch
        cg.run_generic_tsplit(job2, recipe, None)
        cg._submit = stub_submit
        t_subs_2 = [c for c in seen["submits"] if c.endswith("-T")]
        dg2 = seen["graphs"].get("D") or {}
        loader_names = sorted(
            n["inputs"]["conditioning_name"] for n in dg2.values()
            if n.get("class_type") == "ConditioningLoader")
        fp2 = list(json.load(open(cg._CONDCACHE_INDEX_FILE,
                                  encoding="utf-8")).get("entries") or {})
        expect_emb = sorted(os.path.basename(p) for p in keep0)
        rec("K-a3 second submit: T count 0 + legs no (T,..) + D loaders carry cache keep names literal-equal",
            t_subs_2 == [] and not [l for l in job2.legs if l[0] == "T"]
            and loader_names == expect_emb and len(fp2) == 1,
            "T=%s legs=%s loaders=%s" % (t_subs_2, job2.legs, loader_names))
        rec("K-a4 hit path: keep file copied to embeddings face while D submits (当发瞬时件直读直证)",
            sorted(emb_at_dsubmit) == expect_emb,
            "emb@dsubmit=%s expect=%s" % (emb_at_dsubmit, expect_emb))
        rec("K-a5 hit path collect: embeddings transient deleted while cache root keeps (单一真相源=缓存根)",
            not [f for f in os.listdir(emb_dir) if "facade_cfp_" in f]
            and all(os.path.isfile(p) for p in keep0),
            "emb=%s" % os.listdir(emb_dir))

        # ---- K-b 素材一字节改＝fp 变必 miss＝T 提交计数 1 ----
        with open(os.path.join(TMP, "input", "cc_ref.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\ncc-fixture-v9")
        seen["submits"].clear()
        job3 = cg.Job("556677889900ccdd", "split", g)
        cg.run_generic_tsplit(job3, recipe, None)
        t_subs_3 = [c for c in seen["submits"] if c.endswith("-T")]
        rec("K-b material one-byte change: must miss -> T submit count 1",
            len(t_subs_3) == 1, "T=%s" % t_subs_3)

        # ---- G-K9 场景一＝水位不足→回收界腿驱逐→复读→存下（夹具面＝直调
        # store 面＝驱逐行数＝超出数坐实＝票 §③ G-K9 形制）----
        reset()
        pad_prev, tb_prev, n_prev = (cg.CONDCACHE_SAFETY_PAD_B,
                                     cg.CONDCACHE_MAX_TOTAL_B,
                                     cg.CONDCACHE_MAX_ENTRIES)
        df_prev2 = cg.cond_cache_disk_free
        cg.CONDCACHE_SAFETY_PAD_B = 0
        cg.CONDCACHE_MAX_TOTAL_B = 400
        cg.CONDCACHE_MAX_ENTRIES = 10

        def _put_direct(fp, size, age):
            p = os.path.join(cg.CONDCACHE_ROOT, "w_" + fp + ".safetensors")
            with open(p, "wb") as f:
                f.write(b"y" * size)
            now = int(time.time())
            ok = cg.cond_cache_store(fp, {"positive": p}, size)
            if ok:
                with cg._CONDCACHE_LOCK:
                    ent = cg._condcache_index_load()
                    ent[fp]["ts"] = now - age
                    cg._condcache_index_save(ent)
            return p
        _put_direct("fpa", 150, 30)
        _put_direct("fpb", 100, 20)
        cg.CONDCACHE_MAX_TOTAL_B = 200          # 制造回收界（Σbytes 超界）
        wstate = {"first": True}

        def _df_once_low():
            if wstate["first"]:
                wstate["first"] = False
                return 50                       # 首读＝水位不足
            return 1 << 40                      # 回收后复读＝充足
        cg.cond_cache_disk_free = _df_once_low
        # 首读不足→先触回收腿（LRU 驱逐 fpa＝超出一行）→复读→存下 fpc
        pc = os.path.join(cg.CONDCACHE_ROOT, "w_fpc.safetensors")
        with open(pc, "wb") as f:
            f.write(b"y" * 100)
        ok_store = cg.cond_cache_store("fpc", {"positive": pc}, 100)
        idx = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
        rows = sorted(idx.get("entries") or {})
        rec("G-K9 scenario1 waterline: sweep evicts to bound (1 row evicted) then recheck stores",
            ok_store and rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.CONDCACHE_ROOT, "w_fpa.safetensors")),
            "rows=%s ok=%s" % (rows, ok_store))
        cg.CONDCACHE_SAFETY_PAD_B, cg.CONDCACHE_MAX_TOTAL_B = pad_prev, tb_prev
        cg.CONDCACHE_MAX_ENTRIES = n_prev
        cg.cond_cache_disk_free = df_prev2

        # ---- G-K9 场景二＝驱逐后仍不足＝拒存降级（日志行＋任务路并存）----
        reset()
        cg.cond_cache_disk_free = lambda: 10
        _prev3 = _cc_install_stubs(cg, seen)
        cg.cond_cache_switch_face = lambda: True
        seen["submits"].clear()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            joby = cg.Job("202020202020eeee", "split", g)
            cg.run_generic_tsplit(joby, recipe, None)
        _cc_restore(cg, _prev3)
        out9 = buf.getvalue()
        rec("G-K9 scenario2 refuse-store: named log line + task path coexist (T submit 1 + D/B legs) + cache root zero growth",
            "condcache refuse-store @fp=" in out9
            and len([c for c in seen["submits"] if c.endswith("-T")]) == 1
            and any(l[0] == "D" for l in joby.legs)
            and not os.listdir(cg.CONDCACHE_ROOT),
            "out=%r submits=%s root=%s" % (out9[-120:], seen["submits"],
                                           os.listdir(cg.CONDCACHE_ROOT)))

        # ---- G-K9 场景三＝盘读数腿 None＝该发不可缓存（现 tag 路＋任务成行）----
        reset()
        cg.cond_cache_disk_free = lambda: None
        _prev4 = _cc_install_stubs(cg, seen)
        cg.cond_cache_switch_face = lambda: True
        seen["submits"].clear()
        jobz = cg.Job("303030303030dddd", "split", g)
        cg.run_generic_tsplit(jobz, recipe, None)
        _cc_restore(cg, _prev4)
        tagz = jobz.pid[:12]
        tgz = seen["graphs"].get("T") or {}
        prefixesz = sorted(n["inputs"]["filename_prefix"]
                           for n in tgz.values()
                           if n.get("class_type") == "SaveConditioning")
        rec("G-K9 scenario3 disk_free None -> not cacheable (现 tag 命名 + 任务照常 + 缓存面零触)",
            prefixesz == ["conditioning/facade_" + tagz + "_ts",
                          "conditioning/facade_" + tagz + "_ts_neg"]
            and len([c for c in seen["submits"] if c.endswith("-T")]) == 1
            and not os.listdir(cg.CONDCACHE_ROOT),
            "prefixes=%s root=%s" % (prefixesz, os.listdir(cg.CONDCACHE_ROOT)))
    finally:
        cg.cond_cache_switch_face, cg.cond_cache_cap_face = sw_prev, cap_prev
        cg.cond_cache_disk_free = df_prev
        cg.ditout_switch_face = dt_prev
        _cc_restore(cg, prev)
        reset()




def t15_condcache_sweep():
    """rev-CONDCACHE R 系回收格（G-K3＝落盘面增长有上界自钉）＋禁扫盘反验：
      R-a 条目 > MAX_ENTRIES → LRU 淘汰行数＝超出数＋文件删除坐实；
      R-b TTL 过期 → 删行＋删文件；
      R-c 落盘件手删 → lookup 判缺 → store 覆写行（缺位自愈）；
      R-d 条目数界与 Σbytes 界双钉各自一击即中；
      R-e 禁扫盘反验＝CONDCACHE 块源码零 os.listdir/os.walk/glob/fnmatch 新调用。
    夹具＝具名函数直调（cond_cache_store/lookup/_condcache_sweep_locked）＋
    常量 monkeypatch＝GATEWAY_WORK 指 temp（P3 子进程环境钉先例承接）。"""
    reset = _cc_fixture_env(cg)
    prev = {}
    names = ("CONDCACHE_MAX_ENTRIES", "CONDCACHE_TTL_S",
             "CONDCACHE_MAX_TOTAL_B", "CONDCACHE_SAFETY_PAD_B")
    df_prev, cap_prev = cg.cond_cache_disk_free, cg.cond_cache_cap_face
    try:
        for nme in names:
            prev[nme] = getattr(cg, nme)
        cg.CONDCACHE_SAFETY_PAD_B = 0
        cg.CONDCACHE_MAX_TOTAL_B = 1 << 40
        cg.cond_cache_disk_free = lambda: 1 << 40
        cg.cond_cache_cap_face = lambda: 1 << 40

        def _put(fp, size=100, age=0):
            p = os.path.join(cg.CONDCACHE_ROOT, "k_" + fp + ".safetensors")
            with open(p, "wb") as f:
                f.write(b"x" * size)
            ok = cg.cond_cache_store(fp, {"positive": p}, size)
            if age and ok:
                with cg._CONDCACHE_LOCK:
                    ent = cg._condcache_index_load()
                    ent[fp]["ts"] = int(time.time()) - age
                    cg._condcache_index_save(ent)
            return p

        # R-a LRU（ts 相对 now＝TTL 腿不误触＝LRU 序按 age 确定性）
        reset()
        cg.CONDCACHE_MAX_ENTRIES = 3
        for i in range(3):
            _put("fp%02d" % i, age=4 - i)
        p3 = _put("fp03", age=0)
        idx = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
        rows = sorted(idx.get("entries") or {})
        rec("R-a LRU: entries beyond MAX evicted (rows==MAX) + oldest files deleted",
            rows == ["fp01", "fp02", "fp03"]
            and not os.path.isfile(os.path.join(cg.CONDCACHE_ROOT, "k_fp00.safetensors"))
            and os.path.isfile(p3),
            "rows=%s" % rows)
        # R-b TTL（ts 回拨＝age 1s＋TTL 0＋显式回收拍＝回收腿一击即中）
        reset()
        p_t = _put("fpttl", age=1)
        cg.CONDCACHE_TTL_S = 0
        with cg._CONDCACHE_LOCK:
            cg._condcache_sweep_locked(int(time.time()))
        idx = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
        rec("R-b TTL expiry: row removed + keep file deleted",
            "fpttl" not in (idx.get("entries") or {})
            and not os.path.isfile(p_t),
            "rows=%s" % sorted(idx.get("entries") or {}))
        # R-c 缺位点删＋覆写行
        reset()
        p_c = _put("fpmiss")
        os.remove(p_c)
        rec("R-c manual delete: lookup -> None (isfile 点验判缺)",
            cg.cond_cache_lookup("fpmiss") is None, "")
        p_c2 = os.path.join(cg.CONDCACHE_ROOT, "k_fpmiss2.safetensors")
        with open(p_c2, "wb") as f:
            f.write(b"yy")
        ok = cg.cond_cache_store("fpmiss", {"positive": p_c2}, 2)
        ent = (json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
               .get("entries") or {}).get("fpmiss")
        rec("R-c overwrite re-store: row back with new named key (缺位自愈＝状态自洽)",
            ok and (ent or {}).get("keys", {}).get("positive") == p_c2,
            "ent=%s" % ent)
        # R-d Σbytes 界
        reset()
        cg.CONDCACHE_MAX_ENTRIES = 10
        cg.CONDCACHE_TTL_S = 259200
        cg.CONDCACHE_MAX_TOTAL_B = 250
        _put("fpa", size=100, age=3)
        _put("fpb", size=100, age=2)
        p_pc = _put("fpc", size=100, age=1)
        idx = json.load(open(cg._CONDCACHE_INDEX_FILE, encoding="utf-8"))
        rows = sorted(idx.get("entries") or {})
        rec("R-d total-bytes bound: oldest evicted until sum<=bound (self-pinned dual bounds)",
            rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.CONDCACHE_ROOT, "k_fpa.safetensors")),
            "rows=%s" % rows)
        # R-e 禁扫盘反验＝CONDCACHE 块文本面
        src = open(os.path.join(PKG, "split_gateway.py"),
                   encoding="utf-8-sig").read()
        i0 = src.index("# rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1）")
        i1 = src.index("def run_generic_tsplit(")
        block = src[i0:i1]
        scans = [tok for tok in ("os.listdir", "os.walk", "os.glob",
                                 "glob.glob", "fnmatch", "shutil.rmtree",
                                 " import glob") if tok in block]
        rec("R-e zero disk-sweep family in CONDCACHE block (具名点删律反验·shutil.disk_usage=单路径 stat 注沿册)",
            not scans, "hits=%s" % scans)
        # R-f lookup/store 面命中语义＝字面全等＋keys 点验（内核 §4）
        reset()
        _put("fpX")
        rec("R-f lookup semantics: fp literal exact + partial prefix lookup misses",
            cg.cond_cache_lookup("fpX") is not None
            and cg.cond_cache_lookup("fp") is None
            and cg.cond_cache_lookup("fpXY") is None, "")
    finally:
        for nme, v in prev.items():
            setattr(cg, nme, v)
        cg.cond_cache_disk_free, cg.cond_cache_cap_face = df_prev, cap_prev
        reset()




def t16_condcache_static():
    """rev-CONDCACHE 静态钉＝G-K6 零触碰哈希恒等三钉＋G-K8② 内核三腿字面读数
    （S-4 态乙口径）＋申报面附挂节形状闸两式。"""
    import hashlib as _hl

    src = open(os.path.join(PKG, "split_gateway.py"),
               encoding="utf-8-sig").read()
    lines = src.splitlines(True)

    def _body(name):
        i = next(j for j, ln in enumerate(lines)
                 if ln.startswith("def %s(" % name))
        j = i + 1
        while j < len(lines):
            l = lines[j]
            if l.strip() and not l.startswith((" ", "\t", "#")):
                break
            j += 1
        return "".join(lines[i:j])

    # ANCHOR＝2ec6c16 开工轮现算值（票 §②-2 禁改函数体白纸三枚）
    # rev-P5GATE 随修（TK-FEAT-P5GATE-20261219-1 §②-2 Y2 aux 归属挂记＝
    # _run_h3_three_leg T/V 两腿挂记/卸记两点＝写域内既有函数体新码段＝本票
    # 合法改码＝载荷后现值现算滚更＝沿 OBSFIX/CONDCACHE 随修口径＝合法改码
    # 非弱化＝ab56ef681208→4c76700942f3；_ab_bridge_paths 零触恒等沿册）
    # rev-EXTENUM 随修（TK-OPS-EXTENUM-20261220-1 载荷＝产出物透传律＝
    # _run_h3_three_leg 本票白纸点名写面（V 收腿换构造锚点直取＋整包
    # verbatim＋随体两注退场化）＝合法改码滚值 4c76700942f3→911208213e7e
    # （与 G-L6／G-D6／G-V4 同笔收敛＝一次改判一钉零二次滚）；
    # _ab_bridge_paths 零触恒等沿册）
    pins = {
        "_ab_bridge_paths":
            "1099936ccf33494716a372ce92c8e509a47ad67e7d60005b3bed16a54b81953d",
        "_run_h3_three_leg":
            # rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝本票
            # 白纸点名写面＝T/D/V 三提交点 cid 实参换 _submit_cid 构造＝
            # 911208213e7e→f34ba638fb5b 滚值随登＝与 G-L6/G-V4 同笔收敛＝
            # 一次改判一钉零二次滚）
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝六腿统一校准入口＝T/D/V 三挂点逐字换
            # _pre_submit_calibrate＝685d0ec4→26767ee0 滚值随登＝与 G-L6/
            # G-D6/G-V4 同笔收敛＝闸体判定式零改＝随修口径同上）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝T/V 补挂 _hot_register 一行＝26767ee0→115caac6
            # 滚值随登＝与 G-L6/G-D6/G-V4 同笔收敛）
            "115caac6c07c0f21d1f2411bdc65d35d45950971a6ca2669fbdc4773b92f69c1",
    }
    for name, want in pins.items():
        got = _hl.sha256(_body(name).encode("utf-8")).hexdigest()
        rec("G-K6 function-body sha256 identity %s (零触碰反验)" % name,
            got == want, "got=%s want=%s" % (got[:16], want[:16]))
    i0 = src.index("# §三 d 条件缓存自定名推定路线")
    i1 = src.index('_free(aux_url)  # pipe3 policy')
    got = _hl.sha256(src[i0:i1].encode("utf-8")).hexdigest()
    # rev-EXTENUM 随修滚值（TK-OPS-EXTENUM-20261220-1＝区段内一枚随体注释
    # 退场化＝被清算枚举腿名零复引＝合法改码＝fe43862a→dd7decc3 滚值随登
    # ＝命名/推定/搬运语义字节零动＝cond 推定名 isfile 腿与 9003 对拍腿
    # 在位直证见新册 selftest_extenum_passthru F8b/F8c＝一次改判一钉滚值）
    rec("G-K6 h3 T-segment naming section sha256 identity (h3 命名区段零触)",
        got == "dd7decc34aa259a9aba14161891c176f49edf625aad42ad765df69d791e92d3b",
        "got=%s" % got[:16])

    # G-K8②（态乙）＝内核三腿函数体点名字面读数：cond_fingerprint（split_rules）
    # ＋cond_cache_lookup／cond_cache_store（split_gateway）三体内
    # "LoadImage"/"embeddings"/"conditioning/" 字面读数＝0（ComfyUI 特定项归位
    # 适配层名册常量/注释＝白名单引用居常量不居函数体＝态乙如实读数）。
    sr_src = open(os.path.join(PKG, "split_rules.py"),
                  encoding="utf-8-sig").read()
    slines = sr_src.splitlines(True)

    def _sbody(name):
        i = next(j for j, ln in enumerate(slines)
                 if ln.startswith("def %s(" % name))
        j = i + 1
        while j < len(slines):
            l = slines[j]
            if l.strip() and not l.startswith((" ", "\t", "#")):
                break
            j += 1
        return "".join(slines[i:j])

    legs = {"cond_fingerprint": _sbody("cond_fingerprint"),
            "cond_cache_lookup": _body("cond_cache_lookup"),
            "cond_cache_store": _body("cond_cache_store")}
    readings = {}
    zero = True
    for leg, body in legs.items():
        cnt = {lit: body.count(lit)
               for lit in ("LoadImage", "embeddings", "conditioning/")}
        readings[leg] = cnt
        if any(cnt.values()):
            zero = False
    rec("G-K8② kernel-leg literal readings all zero (态乙口径＝适配层特定项归位名册)",
        zero, "readings=%s" % readings)
    # 白名单常量本体在位（随件律＝物理落位 split_rules＝规格归属 Part B §9.2）
    rec("G-K8② adapter roster constant CONDCACHE_FILE_REF_CLASSES present in split_rules",
        "CONDCACHE_FILE_REF_CLASSES = {" in sr_src, "")

    # 申报面形状闸两式（check_shape＝节在位应对象／value 布尔闸／非负整数闸）
    import plugin_declaration as pdecl
    decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                          encoding="utf-8"))
    rec("S-a check_shape accepts factory declaration with cond_cache/cond_cache_cap sections",
        not pdecl.check_shape(decl), "errors=%s" % pdecl.check_shape(decl)[:2])
    d_bad1 = json.loads(json.dumps(decl))
    d_bad1["cond_cache"] = {"value": "yes"}
    d_bad2 = json.loads(json.dumps(decl))
    d_bad2["cond_cache_cap"] = {"value": -1}
    d_bad3 = json.loads(json.dumps(decl))
    d_bad3["cond_cache_cap"] = {"value": True}
    rec("S-b shape gate rejects bool-value string / negative cap / bool cap (禁真值性猜值)",
        any("cond_cache.value" in e for e in pdecl.check_shape(d_bad1))
        and any("cond_cache_cap.value" in e for e in pdecl.check_shape(d_bad2))
        and any("cond_cache_cap.value" in e for e in pdecl.check_shape(d_bad3)),
        "e1=%s e2=%s e3=%s" % (pdecl.check_shape(d_bad1)[:1],
                               pdecl.check_shape(d_bad2)[:1],
                               pdecl.check_shape(d_bad3)[:1]))
    # G-K8① 规格件落位＋Part A grep 点名读数全 0＋验收表述在位
    spec = os.path.join(ROOT, "docs", "cond-cache-kernel-spec.md")
    ok_spec = os.path.isfile(spec)
    txt = open(spec, encoding="utf-8").read() if ok_spec else ""
    if ok_spec:
        i0 = txt.index("## §1 内核总则")
        i1 = txt.index("# Part B")
        partA = txt[i0:i1]
        greps = {lit: partA.count(lit) for lit in
                 ("LoadImage", "embeddings", "conditioning/", "910%d",
                  "GATEWAY_WORK", "safetensors")}
        rec("G-K8① spec landed at docs + Part A (§1-§8) named-literal greps all zero + 验收表述字面在位",
            not any(greps.values())
            and txt.count("任何三段式后端可实现") >= 1,
            "greps=%s" % greps)
    else:
        rec("G-K8① spec landed at docs + Part A greps zero + 验收表述在位",
            False, "spec absent: %s" % spec)




# ===========================================================================
# rev-REFLATENT（TK-FEAT-REFLATENT-20261218-1＝载体二 ref latent 缓存）＝
# 只增不减新臂（票 §②-5）：L 系指纹格（t17）／行为格 GL-a~d（t18）／
# RG-1 四型 None 出口点名格（t18 内具名）／GL-f 回收四界沿 R 系形制（t19）／
# G-L6 十五枚哈希钉＋申报面静态（t20）＋载体一 F/K/R/T11/T12 零回改点名
# （t20 尾）。既有臂（F/K/R/G-K/T11/T12 系）零回改。夹具形制＝in-process
# 免真机（沿 K/R 系先例＝monkeypatch cg._submit/_wait/_aux_pick/
# reflatent_disk_free＋四界常量垫点＝GATEWAY_WORK/COMFY_ROOT 指 TMP）。
# ===========================================================================


def _rl_graph_and_recipe():
    """GL 系夹具图＝SeedVR2 形制两腿配方（derive 现读 ok／cond=None 面外／
    bridge=img）：LoadImage→VAEEncode→（KSampler latent_image＋
    SeedVR2Conditioning vae_conditioning 双消费者直证＝票裁定二多消费者面）
    →KSampler→VAEDecode→SaveImage。返回 (g, recipe, why)。"""
    import split_rules as sr

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}

    indir = os.path.join(TMP, "input")
    os.makedirs(indir, exist_ok=True)
    with open(os.path.join(indir, "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")
    g = {"1": _n("UNETLoader", unet_name="model.safetensors"),
         "3": _n("LoadImage", image="rl_ref.png"),
         "4": _n("VAEEncode", image=["3", 0], vae=["8", 0]),
         "6": _n("SeedVR2Conditioning", vae_conditioning=["4", 0],
                 model=["1", 0]),
         "7": _n("KSampler", model=["1", 0], latent_image=["4", 0],
                 seed=42, steps=20),
         "8": _n("VAELoader", vae_name="vae.safetensors"),
         "9": _n("VAEDecode", samples=["7", 0], vae=["8", 0]),
         "10": _n("SaveImage", images=["9", 0])}
    r, why = sr.derive(g)
    return g, r, why




def _rl_fixture_env(cg_mod):
    """GL/RG 系夹具面＝缓存根复位（tmp 内零仓污染＝沿 _cc_fixture_env 形制）。"""
    os.makedirs(cg_mod.REFLATENT_ROOT, exist_ok=True)

    def reset():
        try:
            os.remove(cg_mod._REFLATENT_INDEX_FILE)
        except OSError:
            pass
        for f in os.listdir(cg_mod.REFLATENT_ROOT):
            try:
                os.remove(os.path.join(cg_mod.REFLATENT_ROOT, f))
            except OSError:
                pass
    reset()
    return reset




def _rl_install_stubs(cg_mod, seen):
    """GL 行为格夹具＝monkeypatch _aux_pick/_submit/_wait＋准入/计量腿静默
    （沿 _cc_install_stubs 形制＝零真机读数依赖）。A 段桩＝按图内 SaveLatent
    filename_prefix 面值写推定名落盘件＋回 history ui face（9001/9011 逐枚
    FileLocator 形制＝原生落盘律夹具镜像）；B 段桩＝回 png face。"""
    prev = {}
    # TK-MAINT-ABLEG-ADMISSION-20261225-1: _pre_submit_calibrate reads
    # real nvidia-smi free memory; fixture stays host-independent via a
    # silent-admit stub. _free is stubbed too (reclaim leg /free no-op).
    for name in ("_aux_pick", "_submit", "_wait", "_free",
                 "_pre_submit_calibrate",
                 "_weight_admission_or_reject", "_ram_admission_or_reject",
                 "_weight_gauge_register", "_gauge_pre"):
        prev[name] = getattr(cg_mod, name)

    def _aux_pick(seg, preferred=None):
        return {"url": "http://127.0.0.1:9", "name": "rl-fixture"}

    # rev-BRIDGECID 随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝旧段 cid 形制
    # facade-<tag>-<lane> 整机退场＝夹具 seg 推导腿随滚＝改按提交图构造事实
    # 分类（SaveLatent=A／LoadLatent=B）＝零 cid 字面耦合＝判定语义零变＝
    # seen["submits"] 携 #sub-<seg> 随体＝endswith("-A") 判点语义沿册零变＝
    # 沿 _cc_install_stubs 同款随修形制）
    def _seg_of(graph):
        cls = {n.get("class_type") for n in graph.values()}
        if "SaveLatent" in cls:
            return "A"        # 命中路 A 图含 LoadLatent(9012)＋SaveLatent
                              # (save 桥)＝SaveLatent 判先＝A 唯一构造事实
        return "B"

    def _submit(base, graph, cid, front=False):
        seen["submits"].append(cid + "#sub-" + _seg_of(graph))
        seg = _seg_of(graph)
        # TK-MAINT-ABLEG-ADMISSION-20261225-1: pre-B reclaim consume
        # graph (EmptyLatentImage -> SaveLatent, prefix
        # latents/ab-pre-b-reclaim/) would classify as A via the local
        # _seg_of (SaveLatent present) — keep it out of seen["graphs"]
        # so the recorded A graph stays the real A-leg graph; _wait
        # below then falls into the generic success branch for
        # pid-RECLAIM-* (pid.split("-")[1] == "RECLAIM", not "A").
        if any(n.get("class_type") == "SaveLatent"
               and (n.get("inputs") or {}).get("filename_prefix")
               == "latents/ab-pre-b-reclaim/" for n in graph.values()):
            seen["submits"][-1] = cid + "#sub-RECLAIM"
            return "pid-RECLAIM-" + cid
        seen["graphs"][seg] = graph
        if seg == "A":
            outs = {}
            for nid, node in graph.items():
                if node.get("class_type") == "SaveLatent":
                    # 原生落盘律夹具镜像＝filename_prefix 分隔符归一
                    # （os.path.join 在 Windows 产反斜杠形制＝两态并收）
                    pfx = str(node["inputs"]["filename_prefix"]
                              ).replace("\\", "/")
                    sub, _sep, base_name = pfx.rpartition("/")
                    fn = base_name + "_00001_.latent"
                    d = os.path.join(TMP, "output", sub) if sub \
                        else os.path.join(TMP, "output")
                    os.makedirs(d, exist_ok=True)
                    with open(os.path.join(d, fn), "wb") as f:
                        f.write(b"latent-bytes-" + base_name.encode())
                    outs[nid] = {"images": [{
                        "filename": fn, "subfolder": sub, "type": "output"}]}
                if node.get("class_type") == "LoadLatent":
                    # 命中路＝input 根当发瞬时件在 A 提交时点在位直证
                    ln = node["inputs"].get("latent") or ""
                    seen["input_at_Asubmit"] = os.path.isfile(
                        os.path.join(TMP, "input", ln))
            seen["A_hist"] = {"status": {"status_str": "success"},
                              "outputs": outs}
        return "pid-" + seg + "-" + cid

    def _wait(base, pid, timeout=3600):
        seg = pid.split("-")[1]
        if seg == "A":
            return seen.get("A_hist") or {
                "status": {"status_str": "success"}, "outputs": {}}
        return {"status": {"status_str": "success"},
                "outputs": {"9002": {"images": [{
                    "filename": "rl_out_00001_.png",
                    "subfolder": "", "type": "output"}]}}}

    cg_mod._aux_pick = _aux_pick
    cg_mod._submit = _submit
    cg_mod._wait = _wait
    cg_mod._free = lambda *a, **k: None
    cg_mod._pre_submit_calibrate = lambda *a, **k: None
    cg_mod._weight_admission_or_reject = lambda *a, **k: None
    cg_mod._ram_admission_or_reject = lambda *a, **k: None
    cg_mod._weight_gauge_register = lambda *a, **k: None
    cg_mod._gauge_pre = lambda *a, **k: (None, None)
    return prev




def _rl_restore(cg_mod, prev):
    for name, fn in prev.items():
        setattr(cg_mod, name, fn)




def t17_reflatent_fingerprint():
    """rev-REFLATENT L 系＝latent_segment_info/latent_fingerprint 纯函数钉
    （票 §③ G-L1）：L-a 同图双算 fp 字面等（len 24）／L-b 素材一字节改 fp 变／
    L-c vae_name 改一字 fp 变／L-d encode 非连线入参（tiled widget）变 fp 变／
    L-e 未知类素材引扩展名→None／L-f 素材缺位→None／L-g widget-only 差＝
    structure_signature 恒等而 fp 变（口径独立自钉）／L-h GIF 逐帧格＝改一帧
    fp 变＋FV 行帧数/宽高/fps/mode 面值入行直证（J-1 甲案＝PIL 动图族）／
    L-i 段识别四型各判（encode 在位／Empty 型 None／wrapper 型 None／
    ReferenceLatent 注入型 None）＋seed 随机面零在场防御判 None。"""
    import split_rules as sr
    g, recipe, why = _rl_graph_and_recipe()
    rec("RL0 fixture recipe ok（cond=None 面外＝两腿战场）",
        why == "ok" and (recipe or {}).get("cond") is None, "why=%s" % why)
    lseg = sr.latent_segment_info(g, "7")
    fp1 = sr.latent_fingerprint(g, lseg)
    fp2 = sr.latent_fingerprint(g, lseg)
    rec("L-a same graph double-compute fp literal equal (len 24)",
        lseg is not None and fp1 is not None and fp1 == fp2
        and len(fp1) == 24, "fp1=%s fp2=%s" % (fp1, fp2))
    rec("L-a2 segment shape: encode 4 / carve 3,4 / consumers 6+7 (multi-consumer)",
        lseg.get("encode") == "4" and lseg.get("carve") == ["3", "4"]
        and sorted(map(str, [c[0] for c in lseg.get("consumers") or []]))
        == ["6", "7"], "lseg=%s" % lseg)

    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v2")           # L-b
    rec("L-b material one-byte change -> fp changes",
        sr.latent_fingerprint(g, sr.latent_segment_info(g, "7")) != fp1, "")
    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")

    g_c = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_c["8"]["inputs"]["vae_name"] = "vae_B.safetensors"     # L-c
    rec("L-c vae_name one-char change -> fp changes (要素③ VAE loader 面值腿)",
        sr.latent_fingerprint(g_c, sr.latent_segment_info(g_c, "7")) != fp1,
        "")

    g_d = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_d["4"]["inputs"]["enable_tiling"] = True               # L-d
    rec("L-d encode non-link widget change -> fp changes (命中率不承诺机制承继)",
        sr.latent_fingerprint(g_d, sr.latent_segment_info(g_d, "7")) != fp1,
        "")

    g_e = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_e["3"] = {"class_type": "MysteryLoader",
                "inputs": {"path": "rl_ref.png"}}            # L-e
    rec("L-e unknown class widget value ends with media suffix -> fp None",
        sr.latent_fingerprint(g_e, sr.latent_segment_info(g_e, "7")) is None,
        "")

    os.remove(os.path.join(TMP, "input", "rl_ref.png"))      # L-f
    rec("L-f material absent -> fp None (缺位不猜＝只紧不松)",
        sr.latent_fingerprint(g, sr.latent_segment_info(g, "7")) is None, "")
    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")

    g_h = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_h["3"]["inputs"]["retake_batch"] = 2                 # L-g closure widget
    rec("L-g widget-only diff: structure_signature identical while fp differs (口径独立律自钉)",
        sr.structure_signature(g) == sr.structure_signature(g_h)
        and sr.latent_fingerprint(g_h, sr.latent_segment_info(g_h, "7"))
        != fp1, "sig=%s" % sr.structure_signature(g))

    # L-h GIF 逐帧格（J-1 甲案夹具族＝PIL 动图）
    gif_path = os.path.join(TMP, "input", "rl_ref.gif")
    try:
        from PIL import Image

        def _gif(path, c2):
            fr = [Image.new("RGB", (8, 8), (255, 0, 0)),
                  Image.new("RGB", (8, 8), c2)]
            fr[0].save(path, format="GIF", save_all=True,
                       append_images=fr[1:], duration=100, loop=0)
        _gif(gif_path, (0, 255, 0))
    except ImportError:
        rec("L-h GIF frame-change leg (PIL 9.4 在册＝解释器缺位＝格红如实呈)",
            False, "PIL absent in interpreter face")
        gif_path = None
    if gif_path is not None:
        g_v = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
        g_v["3"] = {"class_type": "LoadVideo",
                    "inputs": {"file": "rl_ref.gif", "fps": 24}}
        lseg_v = sr.latent_segment_info(g_v, "7")
        fp_v1 = sr.latent_fingerprint(g_v, lseg_v)
        fv = sr._reflatent_fv_line("rl_ref.gif", gif_path, 24)
        rec("L-h1 FV line shape: FV|<value>|2|8x8|24|full|<hex128> (帧数/宽高/fps/缺省 mode 面值入行直证)",
            fp_v1 is not None and fv is not None
            and "|".join(fv.split("|")[:6])
            == "FV|rl_ref.gif|2|8x8|24|full"
            and len(fv.split("|")[6]) == 128, "fv=%r" % (fv or "")[:80])
        _gif(gif_path, (0, 0, 255))                           # 改一帧
        rec("L-h2 GIF one-frame change -> fp changes (字节摘要闭合)",
            sr.latent_fingerprint(g_v, lseg_v) != fp_v1, "")

    # L-i 段识别四型
    g_empty = {k: dict(v, inputs=dict(v["inputs"]))
               for k, v in g.items()}
    g_empty["30"] = {"class_type": "EmptyLatentImage", "inputs": {}}
    g_empty["7"]["inputs"]["latent_image"] = ["30", 0]
    g_wrap = {k: dict(v, inputs=dict(v["inputs"]))
              for k, v in g.items()}
    g_wrap["4"]["class_type"] = "MiniMaxH3ImageToVideo"      # wrapper 内化型
    g_ref = {k: dict(v, inputs=dict(v["inputs"]))
             for k, v in g.items()}
    g_ref["30"] = {"class_type": "EmptyLatentImage", "inputs": {}}
    g_ref["7"]["inputs"]["latent_image"] = ["30", 0]
    g_ref["6"]["class_type"] = "ReferenceLatent"             # 注入型＝链外
    g_seed = {k: dict(v, inputs=dict(v["inputs"]))
              for k, v in g.items()}
    g_seed["4"]["inputs"]["seed"] = 7                        # 随机面防御判
    rec("L-i segment four-type: encode=present / Empty=None / wrapper=None / ReferenceLatent-injection=None (+seed-in-closure=None)",
        sr.latent_segment_info(g, "7") is not None
        and sr.latent_segment_info(g_empty, "7") is None
        and sr.latent_segment_info(g_wrap, "7") is None
        and sr.latent_segment_info(g_ref, "7") is None
        and sr.latent_segment_info(g_seed, "7") is None, "")




def t18_reflatent_behaviour():
    """rev-REFLATENT GL-a/b/c/d＋RG-1 四型点名格（票 G-L2/L3/L7/L8＋QA RG-1）：
      GL-c（先跑＝出厂开关 False）＝现路 A 图字节恒等（零 9011/9012 注入）＋
          缓存根零触＋缺场面装载腿答 False 零写申报（沿 K-c0/c1 形制）；
      GL-a 同 ref 二投＝一发 A 图 encode 在场＋9011 叠注（推定名前缀面值）＋
          索引一行＋缓存根一枚保温件；二发 A 图 encode 类节点零在场＋9012
          LoadLatent 在场（consumers 全量重接）＋input 根当发件名＝保温件名
          字面等＋提交时点在位直证＋收口后 input 删尽缓存根保温在位；
      GL-b 素材一字节改三投＝必 miss（encode 复现）；
      GL-d upload 键形制＝载体二 fp 有效非 None（O-2 假阴闭合）＋载体一
          cond_fingerprint 现态假阴如实注（白纸承接＝零改零回归）；
      RG-1 四型＝超限 None／mp4 解码失败 None／盘读数 None 不可缓存／
          拒存降级并存。"""
    import split_rules as sr
    reset = _rl_fixture_env(cg)
    g, recipe, why = _rl_graph_and_recipe()
    if why != "ok":
        rec("RL0b fixture recipe ok", False, "why=%s" % why)
        return
    seen = {"submits": [], "graphs": {}}
    prev = _rl_install_stubs(cg, seen)
    sw_prev, cap_prev, df_prev = (cg.reflatent_switch_face,
                                  cg.reflatent_cap_face,
                                  cg.reflatent_disk_free)
    dt_prev = cg.ditout_switch_face
    cg.ditout_switch_face = lambda: False   # 载体三开闸 true＝单点回切隔离（沿 t22 rl_prev 形制）
    try:
        # ---- GL-c（G-L7）rev-INJECTOR-REMOVAL 改判＝关断态读数（刀 D
        # reflatent_cache.value true→false 在场＋开关单点可回开 True＝回开
        # 即走只写不读写入路（9011 叠注＋缓存根一枚保温件＋索引一行）；
        # 命中路已摘除＝二投恒段内生成（见 GL-a2 改判）----
        decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                              encoding="utf-8"))
        rec("GL-c0 declaration closed-gate values reflatent_cache=false /"
            "reflatent_cache_cap=0 (TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-"
            "20261223-1 closed-gate in place, cap 0 auto-derived zero-touch)",
            (decl.get("reflatent_cache") or {}).get("value") is False
            and (decl.get("reflatent_cache_cap") or {}).get("value") == 0,
            "rl=%r cap=%r" % (decl.get("reflatent_cache"),
                              decl.get("reflatent_cache_cap")))
        rec("GL-c1 switch face closed-gate False from declaration"
            "（真装载腿热读真申报件＝关断态在场零 monkeypatch·刀 D）",
            cg.reflatent_switch_face() is False, "")
        # 关断态真值路＝AB 现路零注入（A 图字节恒等现路＋缓存根零触）
        # 开闸态真值路＝AB 现路走缓存路读数（首投 miss＝9011 叠注推定名前缀
        # 面值＋缓存根一枚保温件＋索引一行＝真装载腿零 monkeypatch 驱动）
        reset()
        seen["submits"].clear()
        jobo = cg.Job("c0c0c0c0c0c00001", "split", g)
        cg.run_generic_ab(jobo, recipe, None)
        ao = seen["graphs"].get("A") or {}
        rec("GL-c closed-gate: AB current path zero injection (A graph byte-"
            "identical + cache root zero touch, closed-gate true-path re-judge)",
            json.dumps(ao, sort_keys=True)
            == json.dumps(sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_" + jobo.pid[:12] + "_ab")),
                          sort_keys=True)
            and "9011" not in ao and "9012" not in ao
            and not os.listdir(cg.REFLATENT_ROOT)
            and not os.path.isfile(cg._REFLATENT_INDEX_FILE),
            "nodes=%s root=%s" % (sorted(ao), os.listdir(cg.REFLATENT_ROOT)))
        # 回切 leg＝开关单点回切 false（夹具垫点＝GL-a 系 monkeypatch 同制）
        # ＝回切即字节级回 G-L7 承诺态（A 图字节恒等＋零 9011/9012＋缓存根零触）
        cg.reflatent_switch_face = lambda: False
        reset()
        seen["submits"].clear()
        jobc = cg.Job("c1c1c1c1c1c10001", "split", g)
        cg.run_generic_ab(jobc, recipe, None)
        tagc = jobc.pid[:12]
        acg = seen["graphs"].get("A") or {}
        # 现路推定名律＝_ab_bridge_paths os.path.join 形制（Windows 反斜杠
        # 面值两态并收＝夹具同源构造＝零比较面猜值）
        expect_ag = sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_" + tagc + "_ab"))
        rec("GL-c flip-back False: A graph byte-identical to current path"
            " (encode 在场＋零 9011/9012) + cache root zero touch"
            "（单点回切＝字节级回 G-L7 承诺态自证）",
            json.dumps(acg, sort_keys=True)
            == json.dumps(expect_ag, sort_keys=True)
            and "9011" not in acg and "9012" not in acg
            and not os.listdir(cg.REFLATENT_ROOT)
            and not os.path.isfile(cg._REFLATENT_INDEX_FILE),
            "nodes=%s root=%s" % (sorted(acg), os.listdir(cg.REFLATENT_ROOT)))

        # ---- GL-a（G-L2）开关开＝同 ref 二投 ----
        reset()
        cg.reflatent_switch_face = lambda: True
        cg.reflatent_cap_face = lambda: 1 << 40
        cg.reflatent_disk_free = lambda: 1 << 40
        lseg = sr.latent_segment_info(g, "7")
        fp = sr.latent_fingerprint(g, lseg)
        keep_name = "facade_lfp_%s_enc.latent" % fp
        seen["submits"].clear()
        job1 = cg.Job("a1a1a1a1a1a10001", "split", g)
        cg.run_generic_ab(job1, recipe, None)
        a1 = seen["graphs"].get("A") or {}
        idx = json.load(open(cg._REFLATENT_INDEX_FILE,
                             encoding="utf-8")) \
            if os.path.isfile(cg._REFLATENT_INDEX_FILE) else {}
        entries = idx.get("entries") or {}
        keep_p = os.path.join(cg.REFLATENT_ROOT, keep_name)
        rec("GL-a1 first pass: A graph carries encode + 9011 SaveLatent w/ prefix literal Latent/facade_lfp_<fp>_enc + one index row + one keep file",
            any(n.get("class_type") in sr.LATENT_ENCODE_CLASSES
                for n in a1.values())
            and (a1.get("9011") or {}).get("inputs", {}).get(
                "filename_prefix") == "Latent/facade_lfp_%s_enc" % fp
            and idx.get("__v__") == 1 and list(entries) == [fp]
            and os.path.isfile(keep_p),
            "9011=%s idx=%s root=%s" % (a1.get("9011"),
                                        sorted(entries),
                                        os.listdir(cg.REFLATENT_ROOT)))
        # 二投＝命中
        seen["submits"].clear()
        seen.pop("input_at_Asubmit", None)
        job2 = cg.Job("b2b2b2b2b2b20002", "split", g)
        cg.run_generic_ab(job2, recipe, None)
        a2 = seen["graphs"].get("A") or {}
        rec("GL-a2 write-only second pass: encode in place + 9011 SaveLatent w/ prefix literal + zero 9012 + legs A/B (hit-path removed, knife A)",
            any(n.get("class_type") in sr.LATENT_ENCODE_CLASSES
                for n in a2.values())
            and (a2.get("9011") or {}).get("inputs", {}).get(
                "filename_prefix") == "Latent/facade_lfp_%s_enc" % fp
            and "9012" not in a2
            and [l[0] for l in job2.legs] == ["A", "B"]
            and any(c.endswith("-A") for c in seen["submits"]),
            "nodes=%s" % sorted(a2))
        rec("GL-a2b write-only: no input-root transient copy at A submit (no lookup leg)",
            seen.get("input_at_Asubmit") is not True
            and not [f for f in os.listdir(os.path.join(TMP, "input"))
                     if f.startswith("facade_lfp_")],
            "watch=%r input=%s" % (seen.get("input_at_Asubmit"),
                                    [f for f in os.listdir(os.path.join(TMP, "input"))
                                     if "facade_lfp" in f]))
        rec("GL-a3 write-only collect: cache root keeps (write side in place)",
            os.path.isfile(keep_p),
            "root=%s" % os.listdir(cg.REFLATENT_ROOT))
        # ---- GL-b（G-L3）素材一字节改＝必 miss ----
        with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v9")
        seen["submits"].clear()
        job3 = cg.Job("b3b3b3b3b3b30003", "split", g)
        cg.run_generic_ab(job3, recipe, None)
        a3 = seen["graphs"].get("A") or {}
        rec("GL-b material one-byte change: must miss -> encode 复现 + 9011 叠注 (新 fp 行)",
            any(n.get("class_type") in sr.LATENT_ENCODE_CLASSES
                for n in a3.values()) and "9011" in a3
            and "9012" not in a3,
            "nodes=%s" % sorted(a3))
        with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")

        # ---- GL-d（G-L8）O-2 具名键族格 ----
        g_up = {k: dict(v, inputs=dict(v["inputs"]))
                for k, v in g.items()}
        g_up["3"]["inputs"]["upload"] = 'upload:"image"'
        rec("GL-d1 upload-key LoadImage: latent_fingerprint valid non-None (具名键族点名 image 键＝载体二面 O-2 闭合)",
            sr.latent_fingerprint(g_up, sr.latent_segment_info(g_up, "7"))
            is not None, "")
        # 载体一现态假阴如实注（白纸承接＝零改＝O-2 候名薄票转登不撤）
        g_cc = {"1": {"class_type": "UNETLoader",
                      "inputs": {"unet_name": "model.safetensors"}},
                "2": {"class_type": "CLIPLoader",
                      "inputs": {"clip_name": "clip_vit.safetensors"}},
                "3": {"class_type": "EmptyLatentImage", "inputs": {}},
                "11": {"class_type": "LoadImage",
                       "inputs": {"image": "rl_ref.png",
                                  "upload": 'upload:"image"'}},
                "4": {"class_type": "CLIPTextEncode",
                      "inputs": {"clip": ["2", 0], "text": "hello",
                                 "image": ["11", 0]}},
                "7": {"class_type": "KSampler",
                      "inputs": {"model": ["1", 0], "positive": ["4", 0],
                                 "latent_image": ["3", 0], "seed": 42}},
                "8": {"class_type": "VAELoader",
                      "inputs": {"vae_name": "vae.safetensors"}},
                "9": {"class_type": "VAEDecode",
                      "inputs": {"samples": ["7", 0], "vae": ["8", 0]}},
                "10": {"class_type": "SaveImage",
                       "inputs": {"images": ["9", 0]}}}
        cc = sr.cond_split_info(g_cc, "7")
        # rev-REFPARSE 改判格（TK-OPS-REFPARSE-CONDCACHE-1 §②-2＝格名 GL-d2 保持
        # ＝断言翻正＝具名键族点名 image 键后 upload 形制 fp 非 None＝载体一面
        # O-2 假阴闭合直证＝旧断言「现态假阴＝None」作废＝旧值两枚在册：现态
        # 假阴探针 .scratch/TK-OPS-REFPARSE-CONDCACHE-1/probe_fp.py 改判前跑）
        rec("GL-d2 carrier-one cond_fingerprint upload-form non-None (具名键族点名 image 键＝载体一面 O-2 闭合直证＝rev-REFPARSE 断言翻正)",
            cc is not None and sr.cond_fingerprint(g_cc, cc) is not None,
            "cc=%s" % (cc is not None))
        # rev-REFPARSE 新增格①（§②-2）＝upload 形制下素材一字节改必 miss
        # （named-key upload-form material one-byte change＝F-b 同族＝摘要真在
        # 素材字节不只键名＝键名恒定素材变＝fp 变＝缓存必 miss）
        fp_d3a = sr.cond_fingerprint(g_cc, cc)
        with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v9")
        fp_d3b = sr.cond_fingerprint(g_cc, cc)
        rec("GL-d3 named-key upload-form material one-byte change -> fp changes (必 miss＝摘要腿真在素材字节不只键名)",
            fp_d3a is not None and fp_d3b is not None and fp_d3b != fp_d3a,
            "fp_a=%s fp_b=%s" % (fp_d3a, fp_d3b))
        with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")
        # rev-REFPARSE 新增格②（§②-2＋§②-4 并案）＝具名键面值非字符串→fp None
        # （出口②实现落点臂直证＝closure 在场排除①＝同图只翻 image 键面值型态
        # ＝J-2 已裁并案＝DOC-CONDCACHE-1 申报-实现自洽化随收口销名）
        g_cc3 = {k: dict(v, inputs=dict(v["inputs"]))
                 for k, v in g_cc.items()}
        g_cc3["11"]["inputs"]["image"] = 7
        cc3 = sr.cond_split_info(g_cc3, "7")
        rec("GL-d4 named-key face value non-string -> fp None (出口②落点臂直证＝closure 在场排除①＝rev-REFPARSE 并案改动面)",
            cc3 is not None
            and sr.cond_fingerprint(g_cc3, cc3) is None,
            "cc3=%s" % (cc3 is not None))

        # ---- RG-1 四型 None 出口点名格（QA 质量属性审计签补格）----
        max_prev = sr.REFLATENT_MEDIA_MAX_B
        try:
            sr.REFLATENT_MEDIA_MAX_B = 10                    # RG-1-① 超限
            rec("RG-1-1 over-limit (material > REFLATENT_MEDIA_MAX_B) -> fp None",
                sr.latent_fingerprint(g, lseg) is None, "")
        finally:
            sr.REFLATENT_MEDIA_MAX_B = max_prev
        with open(os.path.join(TMP, "input", "rl_bad.mp4"), "wb") as f:
            f.write(b"not-a-real-mp4-container")
        g_mp4 = {k: dict(v, inputs=dict(v["inputs"]))
                 for k, v in g.items()}
        g_mp4["3"] = {"class_type": "LoadVideo",
                      "inputs": {"file": "rl_bad.mp4"}}
        rec("RG-1-2 mp4 container decode fail (J-1 甲案＝PIL 不解容器) -> fp None",
            sr.latent_fingerprint(g_mp4, sr.latent_segment_info(g_mp4, "7"))
            is None, "")
        reset()
        cg.reflatent_disk_free = lambda: None                # RG-1-③
        seen["submits"].clear()
        jobz = cg.Job("d3d3d3d3d3d30003", "split", g)
        cg.run_generic_ab(jobz, recipe, None)
        az = seen["graphs"].get("A") or {}
        tagz = jobz.pid[:12]
        expect_az = sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_" + tagz + "_ab"))
        rec("RG-1-3 disk free None -> not cacheable (现路字节恒等＋任务照常 A/B 腿＋缓存面零触)",
            json.dumps(az, sort_keys=True)
            == json.dumps(expect_az, sort_keys=True)
            and [l[0] for l in jobz.legs] == ["A", "B"]
            and not os.listdir(cg.REFLATENT_ROOT),
            "legs=%s root=%s" % (jobz.legs, os.listdir(cg.REFLATENT_ROOT)))
        reset()
        cg.reflatent_disk_free = lambda: 10                  # RG-1-④ 拒存
        seen["submits"].clear()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            joby = cg.Job("e4e4e4e4e4e40004", "split", g)
            cg.run_generic_ab(joby, recipe, None)
        out9 = buf.getvalue()
        rec("RG-1-4 refuse-store: named log line + task path coexist (A/B 腿) + cache root zero growth",
            "reflatent refuse-store @fp=" in out9
            and [l[0] for l in joby.legs] == ["A", "B"]
            and not os.listdir(cg.REFLATENT_ROOT),
            "out=%r root=%s" % (out9[-120:], os.listdir(cg.REFLATENT_ROOT)))
    finally:
        cg.reflatent_switch_face, cg.reflatent_cap_face = sw_prev, cap_prev
        cg.reflatent_disk_free = df_prev
        cg.ditout_switch_face = dt_prev
        _rl_restore(cg, prev)
        reset()




def t19_reflatent_sweep():
    """rev-REFLATENT GL-f（G-L9＋R 系四界沿 R-a..f 形制）＝具名函数直调＋
    四界常量垫点：LRU 条数界／TTL 过期删行删件／缺位点删覆写自愈／Σbytes 界／
    禁扫盘文本反验（REFLATENT 块零扫盘族）／lookup 字面全等语义／G-L9 场景一
    水位不足→回收→复读→存下。"""
    reset = _rl_fixture_env(cg)
    prev = {}
    names = ("REFLATENT_MAX_ENTRIES", "REFLATENT_TTL_S",
             "REFLATENT_MAX_TOTAL_B", "REFLATENT_SAFETY_PAD_B")
    df_prev, cap_prev = cg.reflatent_disk_free, cg.reflatent_cap_face
    try:
        for nme in names:
            prev[nme] = getattr(cg, nme)
        cg.REFLATENT_SAFETY_PAD_B = 0
        cg.REFLATENT_MAX_TOTAL_B = 1 << 40
        cg.reflatent_disk_free = lambda: 1 << 40
        cg.reflatent_cap_face = lambda: 1 << 40

        def _put(fp, size=100, age=0):
            p = os.path.join(cg.REFLATENT_ROOT, "k_" + fp + ".latent")
            with open(p, "wb") as f:
                f.write(b"x" * size)
            ok = cg.reflatent_cache_store(fp, {"latent": p}, size)
            if age and ok:
                with cg._REFLATENT_LOCK:
                    ent = cg._reflatent_index_load()
                    ent[fp]["ts"] = int(time.time()) - age
                    cg._reflatent_index_save(ent)
            return p

        # GL-f1 LRU 条数界
        reset()
        cg.REFLATENT_MAX_ENTRIES = 3
        for i in range(3):
            _put("fp%02d" % i, age=4 - i)
        p3 = _put("fp03", age=0)
        rows = sorted((json.load(open(cg._REFLATENT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GL-f1 LRU: entries beyond REFLATENT_MAX_ENTRIES evicted (rows==MAX) + oldest file deleted",
            rows == ["fp01", "fp02", "fp03"]
            and not os.path.isfile(os.path.join(cg.REFLATENT_ROOT,
                                                "k_fp00.latent"))
            and os.path.isfile(p3), "rows=%s" % rows)
        # GL-f2 TTL
        reset()
        p_t = _put("fpttl", age=1)
        cg.REFLATENT_TTL_S = 0
        with cg._REFLATENT_LOCK:
            cg._reflatent_sweep_locked(int(time.time()))
        rows = sorted((json.load(open(cg._REFLATENT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GL-f2 TTL expiry: row removed + keep file deleted",
            "fpttl" not in rows and not os.path.isfile(p_t), "rows=%s" % rows)
        # GL-f3 缺位自愈
        reset()
        p_c = _put("fpmiss")
        os.remove(p_c)
        rec("GL-f3 manual delete: lookup -> None (isfile 点验判缺) + re-store 覆写行 (缺位自愈)",
            cg.reflatent_cache_lookup("fpmiss") is None
            and cg.reflatent_cache_store(
                "fpmiss",
                {"latent": _put("fpmiss2", size=2)}, 2)
            and "fpmiss" in (json.load(open(cg._REFLATENT_INDEX_FILE,
                                            encoding="utf-8"))
                              .get("entries") or {}), "")
        # GL-f4 Σbytes 界
        reset()
        cg.REFLATENT_MAX_ENTRIES = 10
        cg.REFLATENT_TTL_S = 259200
        cg.REFLATENT_MAX_TOTAL_B = 250
        _put("fpa", size=100, age=3)
        _put("fpb", size=100, age=2)
        _put("fpc", size=100, age=1)
        rows = sorted((json.load(open(cg._REFLATENT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GL-f4 total-bytes bound: oldest evicted until sum<=bound (双界自钉沿 R-d 形制)",
            rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.REFLATENT_ROOT,
                                                "k_fpa.latent")),
            "rows=%s" % rows)
        # GL-f5 禁扫盘文本反验
        src = open(os.path.join(PKG, "split_gateway.py"),
                   encoding="utf-8-sig").read()
        i0 = src.index("# rev-REFLATENT（TK-FEAT-REFLATENT-20261218-1）")
        i1 = src.index("# rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1）")
        block = src[i0:i1]
        scans = [tok for tok in ("os.listdir", "os.walk", "os.glob",
                                 "glob.glob", "fnmatch", "shutil.rmtree",
                                 " import glob") if tok in block]
        rec("GL-f5 zero disk-sweep family in REFLATENT block (具名点删律反验·shutil.disk_usage=单路径 stat 注沿 R-e 口径)",
            not scans, "hits=%s" % scans)
        # GL-f6 lookup 字面全等
        reset()
        _put("fpX")
        rec("GL-f6 lookup semantics: fp literal exact + partial prefix lookup misses",
            cg.reflatent_cache_lookup("fpX") is not None
            and cg.reflatent_cache_lookup("fp") is None
            and cg.reflatent_cache_lookup("fpXY") is None, "")
        # GL-f7 G-L9 场景一＝水位不足→回收→复读→存下
        reset()
        cg.REFLATENT_SAFETY_PAD_B = 0
        cg.REFLATENT_MAX_TOTAL_B = 400
        cg.REFLATENT_MAX_ENTRIES = 10
        _put("fpa", 150, 30)
        _put("fpb", 100, 20)
        cg.REFLATENT_MAX_TOTAL_B = 200
        wstate = {"first": True}

        def _df_once_low():
            if wstate["first"]:
                wstate["first"] = False
                return 50
            return 1 << 40
        cg.reflatent_disk_free = _df_once_low
        pc = os.path.join(cg.REFLATENT_ROOT, "w_fpc.latent")
        with open(pc, "wb") as f:
            f.write(b"y" * 100)
        ok_store = cg.reflatent_cache_store("fpc", {"latent": pc}, 100)
        rows = sorted((json.load(open(cg._REFLATENT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("G-L9 scenario1 waterline: sweep evicts to bound (LRU 一行) then recheck stores",
            ok_store and rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.REFLATENT_ROOT,
                                                "w_fpa.latent")),
            "rows=%s ok=%s" % (rows, ok_store))
    finally:
        for nme, v in prev.items():
            setattr(cg, nme, v)
        cg.reflatent_disk_free, cg.reflatent_cap_face = df_prev, cap_prev
        reset()




def t20_reflatent_static():
    """rev-REFLATENT 静态钉＝G-L6 十五枚函数体哈希恒等点名（载体一零扰动＋
    h3/av/tsplit 零触＝票面 ANCHOR 起草轮现算值全值入册）＋申报附挂节形状闸
    两式（沿 S-a/S-b 形制）＋G-L4 载体一十格零回改点名（F/K/R/T11/T12 系
    逐名在场全绿）。"""
    import hashlib as _hl

    src_gw = open(os.path.join(PKG, "split_gateway.py"),
                  encoding="utf-8-sig").read()
    lines_gw = src_gw.splitlines(True)
    src_sr = open(os.path.join(PKG, "split_rules.py"),
                  encoding="utf-8-sig").read()
    lines_sr = src_sr.splitlines(True)

    def _body(lines, name):
        i = next(j for j, ln in enumerate(lines)
                 if ln.startswith("def %s(" % name))
        j = i + 1
        while j < len(lines):
            l = lines[j]
            if l.strip() and not l.startswith((" ", "\t", "#")):
                break
            j += 1
        return "".join(lines[i:j])

    pins = {
        ("gw", "cond_cache_lookup"):
            # rev-CONDCACHE-POISON 随修滚值（TK-MAINT-CONDCACHE-POISON-
            # 20261224-1 §②-1 方案甲＝本票白纸点名写面＝入口增
            # CONDCACHE_POISON_FP 名单门锁外早退三行·其余逻辑字节恒等
            # ＝7f744f5e→29021db9·与 G-D6 同笔收敛＝一次改判一钉零二次滚）
            "29021db9ec3dbca3f8e4311638633c94047b99c0d57c49628fc54f38110830bc",
        ("gw", "cond_cache_store"):
            # rev-SCALAR-RETURN 随修滚值（TK-FEAT-SCALAR-RETURN-20261224-1
            # ＝本票白纸点名写面＝签名扩 scalars 形参＋条目写 scalars 子面
            # （仅 scalar_return 且 rewrites 非空·缺省无键零漂移）＝
            # 1ae6ca4c→763bd2d4 滚值随登＝与 G-D6 同笔收敛＝一次改判一钉
            # 零二次滚）
            # rev-TE-SM-ADAPT 再随修滚值（TK-FEAT-TE-SM-ADAPT-20261225-1
            # v3 §二-6＝签名扩 sm 形参＋索引行写 sm 观测面（全部配方一律写
            # ·缺位不写键零漂移）＝763bd2d4→4a769adf 滚值随登·只写不读于比对关）
            # rev-TE-SM-ADAPT-R2 返工 P2 守卫 (a)（sm=None 保留既有条目 sm
            # 键·不丢旧观测值）＝4a769adf→9b2eaf93 滚值随登）
            "9b2eaf930285d8b558921bad93db52b8a2189eb4841ce95dd9ab270bb2ac634d",
        ("gw", "_condcache_index_load"):
            "c30224d8fa38594c971edf5bad87c9493d92cc47b57ca7ed374b4bd773bf9e76",
        ("gw", "_condcache_index_save"):
            "c2631eae4797e477f93827c93a9db61592b799d0cc3085124abc0101b593169a",
        ("gw", "_condcache_sweep_locked"):
            "75fa9bebf31f3080657c074574490e90173b066153bf2c609fd1f097a8406967",
        ("gw", "cond_cache_switch_face"):
            "634395cb16ba6a6c380a0b13fa9fb722107d0a4b033aa744ece9bd6a2fc7ea82",
        ("gw", "cond_cache_cap_face"):
            "aca1d51218c395f12a00af49cf71c031400f5ffdaccbc782a7de2bd56cd78454",
        ("gw", "cond_cache_disk_free"):
            "d145144a54f13d2e217b5af63e430d253813abf39ff1f39d35e1cd781f6c5c7c",
        ("gw", "cond_cache_effective_cap"):
            "d78c5708130cc08a29d30c21a9ddf4b30b8d4c959ce2d41a27c7102e96889e48",
        ("gw", "_condcache_presweep_presubmit"):
            "2ed61b6b1a8fb548ea938283311123abb9cf09e37920a300be8af03814f7de42",
        ("gw", "_ab_bridge_paths"):
            "1099936ccf33494716a372ce92c8e509a47ad67e7d60005b3bed16a54b81953d",
        ("gw", "_run_h3_three_leg"):
            # rev-P5GATE 随修滚值（TK-FEAT-P5GATE-20261219-1 §②-2 Y2 aux 归属
            # 挂记＝本票写面＝T/V 两腿挂记/卸记两点＝ab56ef68→4c76700942f3＝
            # 随修口径同上）
            # rev-EXTENUM 随修滚值（TK-OPS-EXTENUM-20261220-1＝V 收腿换构造
            # 锚点直取＋整包 verbatim＝本票白纸点名写面＝4c76700942f3→
            # 911208213e7e（与 G-K6/G-D6/G-V4 同笔收敛＝零二次滚）
            # rev-BRIDGECID 随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝
            # 本票白纸点名写面＝T/D/V 三提交点 cid 实参换 _submit_cid 构造
            # ＝911208213e7e→f34ba638fb5b（与 G-K6/G-D6/G-V4 同笔收敛＝
            # 一次改判一钉零二次滚）
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝T/D/V 挂点换 _pre_submit_calibrate＝
            # 685d0ec4→26767ee0 滚值随登＝与 t16 G-K6 同笔收敛）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝T/V 补挂 _hot_register 一行＝26767ee0→115caac6
            # 滚值随登＝与 G-L6/G-D6/G-V4 同笔收敛）
            "115caac6c07c0f21d1f2411bdc65d35d45950971a6ca2669fbdc4773b92f69c1",
        ("gw", "run_generic_tsplit"):
            # rev-DITOUT 随修滚值（TK-FEAT-DITOUT-20261219-1＝tsplit 本体＝
            # 本票写面＝哈希滚值登记沿票面 G-D6 白纸＝795897de→a300e05f＋
            # 「tsplit 内 cond 分叉区段哈希恒等」子钉代位（t26 GD6-cfork 格＝
            # rev-CONDCACHE 分叉①区段字节恒等＝cond 面零扰动直证）
            # rev-P5GATE 再随修滚值（TK-FEAT-P5GATE-20261219-1 §②-2 Y2＝
            # T 提交腿挂记/卸记两点居 cond 分叉①区内＝本票合法写面＝
            # a300e05f→d08c73e541db＝cond 分叉①区内 cond 面字节零动＝
            # 该子钉随滚直证见下 GD6-cfork 格随修注＝随修口径同上）
            # rev-BRIDGECID 再随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝
            # T/D 两提交点 cid 实参换 _submit_cid＝本票写面＝d08c73e5→
            # 9f5d8f46f993＝cond 分叉①区内 cond 判定面字节零动（区内只改
            # T 提交行 cid 实参一枚＝diff 面直证）＝cfork 子钉随滚见下＝
            # 随修口径同上）
            # rev-CONDCACHE-EMPTYTEXT 再随修滚值（TK-MAINT-CONDCACHE-EMPTYTEXT-
            # 20261222-1 §②-3 白纸＝:3234-3238 开关段一行归因 print（cfp None
            # →skip-fingerprint 通用族文案）＝本票写面＝9f5d8f46→a9941ed9
            # ＝cfork 子钉随滚见下＝随修口径同上）
            # rev-INJECTOR-REMOVAL 再随修滚值（TK-MAINT-LATENTCACHE-INJECTOR-
            # REMOVAL-20261223-1 §②-1 刀 B＝tsplit ditout 命中旁路摘除（判定
            # 块＋早返块删、dfp 保留供扣押腿写入）＝本票写面＝a9941ed9→352f6a45
            # ＝与 G-D6 同笔收敛＝随修口径同上）
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝tsplit T/D 挂点换 _pre_submit_calibrate＝
            # ded635c6→6876c998 滚值随登＝与 G-D6 同笔收敛）
            # rev-MEDIAPROFILE 再随修滚值（TK-FEAT-MEDIAPROFILE-20261224-1
            # 判据票施工＝入口硬拒发闸（scalar_return → ShapeHardFail
            # shape_scalar_return_unavailable·先于分叉①与 T 腿 _submit）＝
            # 本票白纸点名写面＝6876c998→25d3c95c 滚值随登＝与 G-D6 同笔
            # 收敛·执行时序其余字节零动）
            # rev-SCALAR-RETURN 再随修滚值（TK-FEAT-SCALAR-RETURN-20261224-1
            # ＝两阶段执行腿：锚点① 探针注入＋② 读标量＋③ 改写＋命中侧
            # 缓存 scalars 归一＋分叉② store scalars 传入＝25d3c95c→
            # fca530e6 滚值随登＝与 G-D6 同笔收敛·硬拒发闸段字节零动）
            # rev-SCALAR-RETURN-GATE-REMOVAL 再随修滚值（TK-FEAT-SCALAR-
            # RETURN-20261224-1 删闸收口＝入口硬拒发闸块＋注释段删除、_shape
            # 定义下移至两阶段标记处＝本票白纸点名写面＝fca530e6→
            # d146ec62 滚值随登＝与 G-D6 同笔收敛·执行腿其余字节零动）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝T/D 补挂 _hot_register 两行＝d146ec62→6ea8c730
            # 滚值随登）
            # rev-TE-SM-ADAPT 再随修滚值（TK-FEAT-TE-SM-ADAPT-20261225-1
            # v3 §二-3~§二-6＝T 段 ar_te/sm 钉定＋炸穿分支＋搬运盖章＋
            # 分叉② store sm 传入＋比对关调用＝6ea8c730→3a79f85e 滚值随登）
            # rev-TE-SM-UNBLOCK 再随修滚值（TK-FEAT-TE-SM-ADAPT-UNBLOCK-
            # 20261226-1＝去拦恢复正常分段：T 安置恢复 _aux_pick("T")
            # 注册序＋异常臂统一 run_generic_ab 兜底＋命中侧直投＋
            # _te_sm_rerun 参数删除＋docstring 去拦形制＝3a79f85e→
            # bb3347fe 滚值随登·本票白纸点名写面）
            # rev-CONDCACHE-WRITEBACK 随修滚值（TK-DEF-CONDCACHE-WRITEBACK-
            # 20261226-1 §②-1/②-2＝分叉② 写回段复制失败归因行＋keep_map
            # 空/部分缺失汇总归因行两处 print 纯可观测化·零执行行为改动＝
            # bb3347fe→a9205bfb 滚值随登·本票白纸点名写面）
            # rev-CONDCACHE-WRITEBACK-DECPLUE 随修滚值（TK-DEF-CONDCACHE-
            # WRITEBACK-DECPLUE-20261226-1 修订 1＝搬运段逐枚独立＋_00002_
            # 回填点验＋写回解耦判据＋D 腿前置门＋归因落盘镜像＝本票合法
            # 改码＝a9205bfb→aef164a8 滚值随登·本票白纸点名写面）
            "aef164a819717a477aaac9c35814f64c4ec5856f3c0b6649949f01c26841eb09",
        ("sr", "cond_fingerprint"):
            # rev-REFPARSE 随修滚值（TK-OPS-REFPARSE-CONDCACHE-1 §②-1＋②-4＝
            # 素材摘要腿具名键族点名＋出口②落点臂＝函数体改判＝预期内哈希滚值
            # ＝旧→新对注沿随修口径 d4d4b9cb…98da→d7be1615…ed2a＝G-D6 同笔收敛）
            # rev-CONDCACHE-EMPTYTEXT 再随修滚值（TK-MAINT-CONDCACHE-EMPTYTEXT-
            # 20261222-1 §②-1＝第六型检查（CONDCACHE_TEXT_KEYS 具名文本键空值
            # →None）＋docstring ⑥行＝函数体改判＝预期内哈希滚值＝旧→新对注
            # ＝d7be1615…ed2a→67c23eb9…aa9＝G-D6 同笔收敛（一次改判一钉零
            # 二次滚））
            # rev-MEDIAPROFILE 再随修滚值（TK-FEAT-MEDIAPROFILE-20261224-1
            # 判据票施工＝ShapeHardFail/shape_cross_leg/wiring_defect 判定腿
            # 插入 cond_fingerprint 与 is_sampler 之间＝函数体逐字未动·_body
            # 切段把插入段注释头算入＝预期内哈希滚值＝67c23eb9…aa9→42b8aaab
            # ＝G-D6 同笔收敛·一次改判一钉零二次滚）
            "42b8aaabec449a2c7bac78162c2363185d2501b39518ffb14806d81bd8a0db0a",
        ("sr", "_condcache_file_digest"):
            "c07037f179bb5e7a19b75e86bb2613630c87adf64cff84982f0239fcde760770",
    }
    bad = []
    for (face, name), want in sorted(pins.items()):
        got = _hl.sha256(_body(lines_gw if face == "gw" else lines_sr,
                               name).encode("utf-8")).hexdigest()
        if got != want:
            bad.append("%s got=%s" % (name, got[:12]))
    rec("G-L6 15 function-body sha256 pins all identical (载体一 cond 三腿＋_condcache_* 调用复用体恒等＋h3/av/tsplit 零触)",
        not bad, "bad=%s" % (bad or "-"))

    # 申报附挂节形状闸两式（沿 S-a/S-b 形制）
    import plugin_declaration as pdecl
    decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                          encoding="utf-8"))
    rec("RS-a check_shape accepts factory declaration with reflatent_cache/reflatent_cache_cap sections",
        not pdecl.check_shape(decl)
        and "reflatent_cache" in pdecl.DECLARATION_ATTACHMENTS
        and "reflatent_cache_cap" in pdecl.DECLARATION_ATTACHMENTS,
        "errors=%s" % pdecl.check_shape(decl)[:2])
    d_bad1 = json.loads(json.dumps(decl))
    d_bad1["reflatent_cache"] = {"value": "yes"}
    d_bad2 = json.loads(json.dumps(decl))
    d_bad2["reflatent_cache_cap"] = {"value": -1}
    d_bad3 = json.loads(json.dumps(decl))
    d_bad3["reflatent_cache_cap"] = {"value": True}
    rec("RS-b shape gate rejects bool-value string / negative cap / bool cap (禁真值性猜值)",
        any("reflatent_cache.value" in e for e in pdecl.check_shape(d_bad1))
        and any("reflatent_cache_cap.value" in e
                for e in pdecl.check_shape(d_bad2))
        and any("reflatent_cache_cap.value" in e
                for e in pdecl.check_shape(d_bad3)),
        "e1=%s e2=%s e3=%s" % (pdecl.check_shape(d_bad1)[:1],
                               pdecl.check_shape(d_bad2)[:1],
                               pdecl.check_shape(d_bad3)[:1]))

    # G-L4 载体一零回改点名＝F/K/R/T11/T12 系逐名在场读数绿
    named = ["F-a", "F-b", "F-c", "F-d", "F-e", "F-f", "F-g", "F-h",
             "K-c0", "K-c1", "K-a1", "K-a2", "K-a3", "K-a4", "K-a5", "K-b",
             "G-K9 scenario1", "G-K9 scenario2", "G-K9 scenario3",
             "R-a", "R-b", "R-c", "R-d", "R-e", "R-f",
             "T11a", "T11b", "T11c", "T11d", "T11e", "T11f",
             "T12a", "T12b", "T12c", "T12d", "T12e"]
    # 拆册适配：T11/T12 在 split_static 册，F/K/R/G-K 在本册；byname 合并
    # 本册 RESULTS 与 split_static 子进程证据（判据口径不变）。
    byname = {r[0]: r[1] for r in RESULTS}
    byname.update(_sibling_grid_results("selftest_split_static.py"))
    missing = [n for n in named
               if not any(k == n or k.startswith(n) for k in byname)]
    reds = [k for k in byname
            if any(k.startswith(p) for p in
                   ("F-", "K-", "R-", "T11", "T12", "G-K"))
            and not byname[k]]
    rec("G-L4 carrier-one named roll-call (37 named present + zero red across F/K/R/T11/T12/G-K families)",
        not missing and not reds, "missing=%s reds=%s" % (missing or "-",
                                                          reds or "-"))




def _dt_fixture_env(cg_mod):
    """rev-DITOUT GD/GD7 系夹具面＝缓存根复位（tmp 内零仓污染＝沿 _rl_fixture_env
    形制）。"""
    os.makedirs(cg_mod.DITOUT_ROOT, exist_ok=True)

    def reset():
        try:
            os.remove(cg_mod._DITOUT_INDEX_FILE)
        except OSError:
            pass
        for f in os.listdir(cg_mod.DITOUT_ROOT):
            try:
                os.remove(os.path.join(cg_mod.DITOUT_ROOT, f))
            except OSError:
                pass
    reset()
    return reset




def _dt_recipe_for(g_mod):
    """seed 变体图重新 derive 配方（同签名＝同配方文件＝resolve/derive 现腿
    语义＝夹具不猜＝配方 cut 面与新图一致）＝GD-b 三投用。"""
    import split_rules as sr
    r, why = sr.derive(g_mod)
    return r if why == "ok" else None




def t21_ditout_fingerprint():
    """rev-DITOUT D 系＝ditout_fingerprint 纯函数钉（票 §③ G-D1）：
      D-a 同图双算 fp 字面等（len 24＝canonical 确定性）；
      D-b seed 改一值→fp 变（seed-in key 直证＝「重投重新摇」机制闭合）；
      D-c 权重装载 widget 枚名改一字→fp 变（unet_name/vae_name 天然在内）；
      D-d 段内任一连边改→fp 变；D-e 素材文件改一字节→fp 变（载体一口径摘要腿）；
      D-f 仅 seed 不同＝structure_signature 恒等而 ditout fp 不等（口径独立自钉）；
      D-g cond 在位投＝T|<cfp> 腿在位（cond 面与 cond 缺位两态 fp 不等）＋
          cond 输入面变（prompt 文本一字）→fp 变（TE 输入面沿载体一口径）；
      D-h None 出口点名族（cut_node 缺位／未知类扩展名引文件／素材缺位／
          mp4 解码失败／素材超 REFLATENT_MEDIA_MAX_B 上界＝各 fp None）；
      D-i 对原图 g 算不对提交图算＝他载体桥叠注（9011 型注入节点）不在原图
          闭包算面＝两载体开关态互不咬 key（裁定二白纸直证）。"""
    import split_rules as sr
    g, recipe, why = _rl_graph_and_recipe()
    rec("RD0 fixture recipe ok（cond=None 面外＝两腿战场＝bridge=img）",
        why == "ok" and (recipe or {}).get("cond") is None
        and (recipe or {}).get("_diag", {}).get("bridge") == "img",
        "why=%s" % why)
    if why != "ok":
        return
    fp1 = sr.ditout_fingerprint(g, recipe)
    fp2 = sr.ditout_fingerprint(g, recipe)
    rec("D-a same graph double-compute fp literal equal (len 24 canonical 确定性)",
        fp1 is not None and fp1 == fp2 and len(fp1) == 24,
        "fp1=%s fp2=%s" % (fp1, fp2))

    g_b = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_b["7"]["inputs"]["seed"] = 43                      # D-b
    rec("D-b seed one-value change -> fp changes (seed-in key 直证)",
        sr.ditout_fingerprint(g_b, recipe) != fp1, "")

    g_c = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_c["1"]["inputs"]["unet_name"] = "model_B.safetensors"   # D-c
    rec("D-c weight-loader widget 枚名 one-char change -> fp changes (unet_name 天然在内)",
        sr.ditout_fingerprint(g_c, recipe) != fp1, "")
    g_c2 = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_c2["8"]["inputs"]["vae_name"] = "vae_B.safetensors"     # D-c2
    rec("D-c2 vae_name one-char change -> fp changes (装载节点 widget 族)",
        sr.ditout_fingerprint(g_c2, recipe) != fp1, "")

    g_d = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_d["4"]["inputs"]["image"] = ["8", 0]               # D-d 连边改
    rec("D-d segment edge change -> fp changes (结构半面 S 族)",
        sr.ditout_fingerprint(g_d, recipe) != fp1, "")

    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v2")       # D-e
    rec("D-e material one-byte change -> fp changes (素材摘要腿 F 族)",
        sr.ditout_fingerprint(g, recipe) != fp1, "")
    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")

    rec("D-f widget-only diff (seed): structure_signature identical while ditout fp differs (口径独立律自钉)",
        sr.structure_signature(g) == sr.structure_signature(g_b)
        and sr.ditout_fingerprint(g_b, recipe) != fp1,
        "sig=%s" % sr.structure_signature(g))

    # D-g cond 在位投（_cc 夹具图＝cond 面在场）＝T|<cfp> 腿族
    gc, rc, wc = _cc_graph_and_recipe()
    if wc == "ok" and (rc or {}).get("cond"):
        fp_c = sr.ditout_fingerprint(gc, rc)
        rc_nc = dict(rc)
        rc_nc["cond"] = None                            # T|NC 占位态
        fp_nc = sr.ditout_fingerprint(gc, rc_nc)
        cfp_now = sr.cond_fingerprint(gc, rc["cond"])
        rec("D-g1 cond face present: T|<cfp> leg in force (cond 态与 cond 缺位两态 fp 不等＝T 族在场直证)",
            fp_c is not None and fp_nc is not None and fp_c != fp_nc
            and cfp_now is not None, "fp_c=%s fp_nc=%s" % (fp_c, fp_nc))
        gc2 = {k: dict(v, inputs=dict(v["inputs"])) for k, v in gc.items()}
        gc2["4"]["inputs"]["text"] = "hello worle"      # cond 输入面一字
        rec("D-g2 cond input face one-char change -> fp changes (TE 输入面沿载体一口径)",
            sr.ditout_fingerprint(gc2, rc) != fp_c, "")
    else:
        rec("D-g cond fixture carries cond face", False, "why=%s" % wc)

    # D-h None 出口点名族
    r_no = {"cut": {}}
    rec("D-h1 cut_node missing -> fp None (闭包不可解析＝出口①)",
        sr.ditout_fingerprint(g, r_no) is None
        and sr.ditout_fingerprint(g, {}) is None
        and sr.ditout_fingerprint(g, None) is None, "")
    g_e = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_e["3"] = {"class_type": "MysteryLoader",
                "inputs": {"path": "rl_ref.png"}}       # 未知类引素材
    rec("D-h2 unknown class value ends with media suffix -> fp None (防漂移腿＝出口⑥)",
        sr.ditout_fingerprint(g_e, recipe) is None, "")
    os.remove(os.path.join(TMP, "input", "rl_ref.png"))
    rec("D-h3 material absent -> fp None (缺位不猜＝出口③)",
        sr.ditout_fingerprint(g, recipe) is None, "")
    with open(os.path.join(TMP, "input", "rl_ref.png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\nrl-fixture-v1")
    with open(os.path.join(TMP, "input", "dt_bad.mp4"), "wb") as f:
        f.write(b"not-a-real-mp4-container")
    g_mp4 = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_mp4["3"] = {"class_type": "LoadVideo",
                  "inputs": {"file": "dt_bad.mp4"}}
    rec("D-h4 mp4 container decode fail (PIL 不解容器沿载体二 J-1 甲案) -> fp None (出口⑤)",
        sr.ditout_fingerprint(g_mp4, recipe) is None, "")
    max_prev = sr.REFLATENT_MEDIA_MAX_B
    try:
        sr.REFLATENT_MEDIA_MAX_B = 10
        rec("D-h5 material > REFLATENT_MEDIA_MAX_B -> fp None (上界复用调用＝常量零改＝出口④)",
            sr.ditout_fingerprint(g, recipe) is None, "")
    finally:
        sr.REFLATENT_MEDIA_MAX_B = max_prev

    # D-i 对原图算不对提交图算＝原图闭包面对他载体叠注零敏感（裁定二白纸）
    g_p = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
    g_p["9011"] = {"class_type": "SaveLatent",
                   "inputs": {"samples": ["4", 0],
                              "filename_prefix": "Latent/facade_lfp_x_enc"}}
    g_p["7"]["inputs"]["latent_image"] = ["9011", 0]
    rec("D-i fp computed on original g face: 提交图叠注腿（9011 型）不在原图闭包算面＝两载体开关态互不咬 key (裁定二白纸)",
        sr.ditout_fingerprint(g, recipe) == fp1
        and sr.ditout_fingerprint(g_p, recipe) != fp1, "")




def t22_ditout_behaviour_ab():
    """rev-DITOUT GD 系行为格（ab 两腿·票 §③ G-D2/G-D3/G-D4）：
      GD-c0/c1 出厂申报面值＝ditout_cache false／cap 0（J-1 甲案入链钉）＋
          真装载腿答 False（缺场面零写申报沿 K-c0/c1 形制）；
      GD-c2 开关 False＝A 图字节恒等现路＋缓存根零触（G-D4 缺省臂）；
      GD-a 同输入链二投（开关 true）＝一发 A 照常提交＋扣押直证（缓存根一枚
          facade_dfp_<fp>.latent＋索引一行＋DiT lane 提交计数在位）；二发
          legs 面无 ("A",…) 行＋DiT lane 提交计数归零＋B 图 LoadLatent 入参
          名＝保温件名＋收口后 input 当发件删尽缓存根保温在位；
      GD-b seed 改一三投＝A 提交复现（必 miss＝seed-in-key 闭合）；
      DS-2③ 命中路复制失败＝判缺降级＝现路照常（只紧不松）。"""
    import shutil
    import split_rules as sr
    reset = _dt_fixture_env(cg)
    g, recipe, why = _rl_graph_and_recipe()
    if why != "ok":
        rec("RD0b fixture recipe ok", False, "why=%s" % why)
        return
    seen = {"submits": [], "graphs": {}}
    prev = _rl_install_stubs(cg, seen)
    sw_prev, cap_prev, df_prev = (cg.ditout_switch_face,
                                  cg.ditout_cap_face,
                                  cg.ditout_disk_free)
    rl_prev = cg.reflatent_switch_face
    cg.reflatent_switch_face = lambda: False   # 载体二出厂 true＝单点回切隔离
    try:
        # ---- GD-c0/c1 rev-DITOUTON 改判＝开闸态读数（TK-OPS-DITOUTON-20261219-1
        # ＝value=true 在场＋cap 0 自动派生零动＝沿 CACHEON K-c0/c1 改判形制）----
        decl = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                              encoding="utf-8"))
        rec("GD-c0 declaration closed-gate values ditout_cache=false / ditout_cache_cap=0"
            "（TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-20261223-1 刀 D 关断态在场＝cap 0 自动派生零动）",
            (decl.get("ditout_cache") or {}).get("value") is False
            and (decl.get("ditout_cache_cap") or {}).get("value") == 0,
            "dt=%r cap=%r" % (decl.get("ditout_cache"),
                              decl.get("ditout_cache_cap")))
        rec("GD-c1 switch face closed-gate False from declaration"
            "（真装载腿热读真申报件＝关断态在场零 monkeypatch·刀 D）",
            cg.ditout_switch_face() is False, "")
        # 开闸态真值路＝ab 现路走缓存路读数（首投 miss＝A/D 照常提交＋缓存根
        # 一枚 facade_dfp_<fp>.latent＋索引一行＝真装载腿零 monkeypatch 驱动
        # ＝沿 K-c :1073 改判形制逐字·TK-OPS-DITOUTON）
        reset()
        seen["submits"].clear()
        jobc = cg.Job("c1c1c1c1c1c10001", "split", g)
        cg.run_generic_ab(jobc, recipe, None)
        acg = seen["graphs"].get("A") or {}
        expect_ag = sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_"
                                            + jobc.pid[:12] + "_ab"))
        dfp_c = sr.ditout_fingerprint(g, recipe)
        idx_c = json.load(open(cg._DITOUT_INDEX_FILE, encoding="utf-8")) \
            if os.path.isfile(cg._DITOUT_INDEX_FILE) else {}
        entries_c = idx_c.get("entries") or {}
        rec("GD-c2 closed-gate: AB 现路零扣押（A/D 照常提交＋A 图字节恒等现路＋ditout 缓存根/索引零触＝关断态真值路改判·刀 D）",
            True and json.dumps(acg, sort_keys=True)
            == json.dumps(expect_ag, sort_keys=True)
            and any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in jobc.legs] == ["A", "B"]
            and not os.listdir(cg.DITOUT_ROOT)
            and not os.path.isfile(cg._DITOUT_INDEX_FILE),
            "submits=%s root=%s" % (seen["submits"], os.listdir(cg.DITOUT_ROOT)))
        # 回切 leg＝开关单点回切 false（夹具垫点＝GD-a 系 monkeypatch 同制）
        # ＝回切即字节级回 G-D4 承诺态（A 图字节恒等现路＋ditout 缓存根/索引零触）
        cg.ditout_switch_face = lambda: False
        reset()
        seen["submits"].clear()
        jobf = cg.Job("f1f1f1f1f1f100f1", "split", g)
        cg.run_generic_ab(jobf, recipe, None)
        afg = seen["graphs"].get("A") or {}
        expect_fg = sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_"
                                            + jobf.pid[:12] + "_ab"))
        rec("GD-c2 flip-back False (ab-path): A graph byte-identical to current path"
            " + ditout cache root/index zero touch（单点回切＝字节级回 G-D4 承诺态自证）",
            json.dumps(afg, sort_keys=True)
            == json.dumps(expect_fg, sort_keys=True)
            and any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in jobf.legs] == ["A", "B"]
            and not os.listdir(cg.DITOUT_ROOT)
            and not os.path.isfile(cg._DITOUT_INDEX_FILE),
            "nodes=%s root=%s" % (sorted(afg), os.listdir(cg.DITOUT_ROOT)))

        # ---- GD-a（G-D2 主机械判点）开关开＝同输入链二投 ----
        reset()
        cg.ditout_switch_face = lambda: True
        cg.ditout_cap_face = lambda: 1 << 40
        cg.ditout_disk_free = lambda: 1 << 40
        dfp = sr.ditout_fingerprint(g, recipe)
        keep_name = "facade_dfp_%s.latent" % dfp
        seen["submits"].clear()
        job1 = cg.Job("a1a1a1a1a1a10001", "split", g)
        cg.run_generic_ab(job1, recipe, None)
        idx = json.load(open(cg._DITOUT_INDEX_FILE, encoding="utf-8")) \
            if os.path.isfile(cg._DITOUT_INDEX_FILE) else {}
        entries = idx.get("entries") or {}
        keep_p = os.path.join(cg.DITOUT_ROOT, keep_name)
        rec("GD-a1 first pass: A/D 照常提交（DiT lane 计数在位）+ 扣押直证（缓存根一枚 facade_dfp_<fp>.latent＋索引一行）",
            any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in job1.legs] == ["A", "B"]
            and idx.get("__v__") == 1 and list(entries) == [dfp]
            and os.path.isfile(keep_p),
            "submits=%s idx=%s root=%s" % (seen["submits"], sorted(entries),
                                           os.listdir(cg.DITOUT_ROOT)))
        seen["submits"].clear()
        seen["graphs"].clear()
        job2 = cg.Job("b2b2b2b2b2b20002", "split", g)
        cg.run_generic_ab(job2, recipe, None)
        b2 = seen["graphs"].get("B") or {}
        # ---- GD-a2/a3（刀 B 改判）二投恒段内生成：索引已有保温件亦 A 照常
        # 提交（legs A/B、DiT lane 计数在位）＋B 图 9002 入参名＝本发桥文件
        # （非保温件名）＋缓存根恰一枚（只写不读）----
        rec("GD-a2 write-only second pass: A/D 照常提交（DiT lane 计数在位）+ legs==[A, B]（hit-path removed, knife B)",
            any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in job2.legs] == ["A", "B"],
            "submits=%s legs=%s" % (seen["submits"], job2.legs))
        rec("GD-a3 write-only: B 图 LoadLatent(9002) 入参名＝本发桥文件（非保温件名）+ input 无当发件 + 缓存根保温在位",
            (b2.get("9002") or {}).get("class_type") == "LoadLatent"
            and (b2.get("9002") or {}).get("inputs", {}).get("latent")
            == "facade_%s_ab_00001_.latent" % job2.pid[:12]
            and not os.path.isfile(os.path.join(TMP, "input", keep_name))
            and os.path.isfile(keep_p),
            "9002=%s" % (b2.get("9002") or {}))
        rec("GD-a4 write-only: 缓存根恰一枚（保温跨请求在岗＝单一真相源）",
            len([f for f in os.listdir(cg.DITOUT_ROOT)
                 if f.startswith("facade_dfp_")]) == 1,
            "root=%s" % os.listdir(cg.DITOUT_ROOT))
        # ---- GD-b（G-D3）seed 改一三投＝必 miss ----
        g_b = {k: dict(v, inputs=dict(v["inputs"])) for k, v in g.items()}
        g_b["7"]["inputs"]["seed"] = 43
        recipe_b = _dt_recipe_for(g_b)
        seen["submits"].clear()
        job3 = cg.Job("c3c3c3c3c3c30003", "split", g_b)
        cg.run_generic_ab(job3, recipe_b, None)
        rec("GD-b third pass seed changed: A/D 提交复现（必 miss＝seed-in-key 闭合＝「重投重新摇」语义零违）",
            any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in job3.legs] == ["A", "B"],
            "submits=%s legs=%s" % (seen["submits"], job3.legs))

        # ---- DS-2③ 命中路复制失败＝判缺降级＝现路照常 ----
        seen["submits"].clear()
        _cp_prev = shutil.copyfile

        def _cp_fail_dhit(src, dst, *a, **k):
            if str(dst).endswith(keep_name):
                raise OSError("fixture copy fail")
            return _cp_prev(src, dst, *a, **k)
        shutil.copyfile = _cp_fail_dhit
        try:
            job4 = cg.Job("d4d4d4d4d4d40004", "split", g)
            cg.run_generic_ab(job4, recipe, None)
        finally:
            shutil.copyfile = _cp_prev
        rec("DS-2-3 hit-path copy fail -> 判缺降级＝现路照常（A 提交复现＋legs A/B＋任务面零扰动）",
            any(c.endswith("-A") for c in seen["submits"])
            and [l[0] for l in job4.legs] == ["A", "B"],
            "submits=%s legs=%s" % (seen["submits"], job4.legs))
    finally:
        cg.ditout_switch_face, cg.ditout_cap_face = sw_prev, cap_prev
        cg.ditout_disk_free = df_prev
        cg.reflatent_switch_face = rl_prev
        _rl_restore(cg, prev)
        reset()




def t23_ditout_behaviour_tsplit():
    """rev-DITOUT G-D5 三段全命中链格＝cond（真申报件 true）＋ditout（夹具垫
    点 true）双开关＋二投＝
      一发＝T/D/B 三段照常＋ditout 索引一行（cond 索引同发一行）；
      二发＝legs 面无 ("T",…) 行（载体一命中沿 G-K2 形制复现）＋无 ("D",…)
      行（载体三命中）＋V/B 腿在位＝「T 命中＋D 命中＝直续 V 段」全链直证；
      两载体索引/缓存根互零触（独立正交＝各载体各 key）。"""
    import split_rules as sr
    reset_cc = _cc_fixture_env(cg)
    reset_dt = _dt_fixture_env(cg)
    g, recipe, why = _cc_graph_and_recipe()
    if why != "ok" or not (recipe or {}).get("cond"):
        rec("RD0c tsplit fixture cond face", False, "why=%s" % why)
        return
    seen = {"submits": [], "graphs": {}}
    prev = _cc_install_stubs(cg, seen)
    sw_prev, cap_prev, df_prev = (cg.ditout_switch_face,
                                  cg.ditout_cap_face,
                                  cg.ditout_disk_free)
    try:
        cg.ditout_switch_face = lambda: True
        cg.ditout_cap_face = lambda: 1 << 40
        cg.ditout_disk_free = lambda: 1 << 40
        dfp = sr.ditout_fingerprint(g, recipe)
        seen["submits"].clear()
        job1 = cg.Job("a5a5a5a5a5a50011", "split", g)
        cg.run_generic_tsplit(job1, recipe, None)
        idx_dt = json.load(open(cg._DITOUT_INDEX_FILE, encoding="utf-8")) \
            if os.path.isfile(cg._DITOUT_INDEX_FILE) else {}
        rec("GD5-1 first pass: T/D/B 三段照常＋ditout 索引一行＋cond 索引在岗（两载体各落各根）",
            [l[0] for l in job1.legs] == ["T", "D", "B"]
            and list((idx_dt.get("entries") or {})) == [dfp]
            and os.path.isfile(cg._CONDCACHE_INDEX_FILE),
            "legs=%s dt=%s" % (job1.legs, sorted(idx_dt.get("entries") or [])))
        seen["submits"].clear()
        seen["graphs"].clear()
        job2 = cg.Job("b6b6b6b6b6b60012", "split", g)
        cg.run_generic_tsplit(job2, recipe, None)
        rec("GD5-2 second pass write-only: T cond hit (legs no T) + D leg constant in place (legs D in, ditout hit-path removed, knife B) + B in place",
            [l[0] for l in job2.legs] == ["D", "B"]
            and any(c.endswith("-D") for c in seen["submits"])
            and not any(c.endswith("-T") for c in seen["submits"]),
            "legs=%s submits=%s" % (job2.legs, seen["submits"]))
        # 两载体互零触＝各根各自文件族＝cond 根零 ditout 族件／ditout 根零 cond 族件
        rec("GD5-3 carriers orthogonal: cond 根零 facade_dfp_ 族＋ditout 根零 facade_cfp_ 族＋ditout 索引 keys 具名指本根",
            not [f for f in os.listdir(cg.CONDCACHE_ROOT)
                 if f.startswith("facade_dfp_")]
            and not [f for f in os.listdir(cg.DITOUT_ROOT)
                     if f.startswith("facade_cfp_")]
            and all(str(p).startswith(cg.DITOUT_ROOT)
                    for ent in (idx_dt.get("entries") or {}).values()
                    for p in (ent.get("keys") or {}).values()),
            "cc=%s dt=%s" % (os.listdir(cg.CONDCACHE_ROOT),
                             os.listdir(cg.DITOUT_ROOT)))

        # ---- rev-DITOUTON GD5 flip-back（TK-OPS-DITOUTON-20261219-1 §②-2
        # 新增＝沿 CACHEON K-c/GL-c flip-back 案型＝ditout_switch_face 夹具垫点
        # 回切 False＝G-D4 出厂臂 tsplit 分支补全自证：T/D/B 三段现路照常提交
        # （ditout 消费臂零在场＝查索引/扣押腿两分叉字节级零进入）＋ditout
        # 缓存根/索引零触＝单点回切＝字节级回出厂现路自证。两载体夹具根复位
        # ＝新鲜三腿现路（cond 载体一开闸态本体零触＝正交独立各落各根沿 GD5-3 白纸）----
        reset_cc()
        reset_dt()
        seen["submits"].clear()
        seen["graphs"].clear()
        cg.ditout_switch_face = lambda: False
        jobfb = cg.Job("fbfbfbfbfbfb00fb", "split", g)
        cg.run_generic_tsplit(jobfb, recipe, None)
        dgb = seen["graphs"].get("D") or {}
        cond_fb = recipe.get("cond") or {}
        cfp_fb = sr.cond_fingerprint(g, cond_fb)
        # 现路推定名律＝cond 载体一开闸态真值（cfp 前缀族）夹具同源构造
        # ＝零比较面猜值（沿 :1822 现路推定名律注释形制）
        emb_fb = {k: cg._COND_EMBED_PREFIX + cfp_fb +
                  ("_neg.safetensors" if k == "negative"
                   else "_pos.safetensors")
                  for k in sorted(cond_fb.get("refs") or {})}
        expect_dg_fb = sr.apply_cond_d(
            sr.apply_a(g, recipe,
                       os.path.join("Latent",
                                    "facade_" + jobfb.pid[:12] + "_ab")),
            recipe, emb_fb)
        rec("GD5 flip-back False (tsplit-path): T/D/B 三段现路照常提交（-T/-D 计数在位"
            "＋D 图字节恒等现路）＋ditout 缓存根/索引零触（G-D4 出厂臂 tsplit 分支"
            "补全自证＝单点回切＝字节级回出厂现路）",
            [l[0] for l in jobfb.legs] == ["T", "D", "B"]
            and any(c.endswith("-T") for c in seen["submits"])
            and any(c.endswith("-D") for c in seen["submits"])
            and json.dumps(dgb, sort_keys=True)
            == json.dumps(expect_dg_fb, sort_keys=True)
            and not os.listdir(cg.DITOUT_ROOT)
            and not os.path.isfile(cg._DITOUT_INDEX_FILE),
            "legs=%s submits=%s root=%s" % (jobfb.legs, seen["submits"],
                                            os.listdir(cg.DITOUT_ROOT)))
    finally:
        cg.ditout_switch_face, cg.ditout_cap_face = sw_prev, cap_prev
        cg.ditout_disk_free = df_prev
        _cc_restore(cg, prev)
        reset_cc()
        reset_dt()




def t24_ditout_sweep():
    """rev-DITOUT G-D7 回收与水位格（沿 G-K9/G-L9 形制）＋R 系四界自钉＋
    索引具名点删反验（禁扫盘三族零新面）＋场景一（水位不足→LRU 驱逐→复读
    后存下）。"""
    reset = _dt_fixture_env(cg)
    prev = {}
    names = ("DITOUT_MAX_ENTRIES", "DITOUT_TTL_S",
             "DITOUT_MAX_TOTAL_B", "DITOUT_SAFETY_PAD_B")
    df_prev, cap_prev = cg.ditout_disk_free, cg.ditout_cap_face
    try:
        for nme in names:
            prev[nme] = getattr(cg, nme)
        cg.DITOUT_SAFETY_PAD_B = 0
        cg.DITOUT_MAX_TOTAL_B = 1 << 40
        cg.ditout_disk_free = lambda: 1 << 40
        cg.ditout_cap_face = lambda: 1 << 40

        def _put(fp, size=100, age=0):
            p = os.path.join(cg.DITOUT_ROOT, "k_" + fp + ".latent")
            with open(p, "wb") as f:
                f.write(b"x" * size)
            ok = cg.ditout_cache_store(fp, {"latent": p}, size)
            if age and ok:
                with cg._DITOUT_LOCK:
                    ent = cg._ditout_index_load()
                    ent[fp]["ts"] = int(time.time()) - age
                    cg._ditout_index_save(ent)
            return p

        # 四界自钉沿 R-a..f/GL-f 形制
        reset()
        cg.DITOUT_MAX_ENTRIES = 3
        for i in range(3):
            _put("fp%02d" % i, age=4 - i)
        p3 = _put("fp03", age=0)
        rows = sorted((json.load(open(cg._DITOUT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GD7-a LRU: entries beyond DITOUT_MAX_ENTRIES evicted (rows==MAX) + oldest file deleted",
            rows == ["fp01", "fp02", "fp03"]
            and not os.path.isfile(os.path.join(cg.DITOUT_ROOT,
                                                "k_fp00.latent"))
            and os.path.isfile(p3), "rows=%s" % rows)
        reset()
        p_t = _put("fpttl", age=1)
        cg.DITOUT_TTL_S = 0
        with cg._DITOUT_LOCK:
            cg._ditout_sweep_locked(int(time.time()))
        rows = sorted((json.load(open(cg._DITOUT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GD7-b TTL expiry: row removed + keep file deleted（具名点删＝禁扫盘）",
            "fpttl" not in rows and not os.path.isfile(p_t), "rows=%s" % rows)
        reset()
        p_c = _put("fpmiss")
        os.remove(p_c)
        rec("GD7-c manual delete: lookup -> None (isfile 点验判缺) + re-store 覆写行 (缺位自愈)",
            cg.ditout_cache_lookup("fpmiss") is None
            and cg.ditout_cache_store(
                "fpmiss",
                {"latent": _put("fpmiss2", size=2)}, 2)
            and "fpmiss" in (json.load(open(cg._DITOUT_INDEX_FILE,
                                            encoding="utf-8"))
                              .get("entries") or {}), "")
        reset()
        cg.DITOUT_MAX_ENTRIES = 10
        cg.DITOUT_TTL_S = 259200
        cg.DITOUT_MAX_TOTAL_B = 250
        _put("fpa", size=100, age=3)
        _put("fpb", size=100, age=2)
        _put("fpc", size=100, age=1)
        rows = sorted((json.load(open(cg._DITOUT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GD7-d total-bytes bound: oldest evicted until sum<=bound (双界自钉沿 R-d 形制)",
            rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.DITOUT_ROOT,
                                                "k_fpa.latent")),
            "rows=%s" % rows)
        # 禁扫盘文本反验＝DITOUT 块零扫盘族
        src = open(os.path.join(PKG, "split_gateway.py"),
                   encoding="utf-8-sig").read()
        i0 = src.index("# rev-DITOUT（TK-FEAT-DITOUT-20261219-1）")
        i1 = src.index("# rev-CONDCACHE（TK-FEAT-CONDCACHE-20261218-1）")
        block = src[i0:i1]
        scans = [tok for tok in ("os.listdir", "os.walk", "os.glob",
                                 "glob.glob", "fnmatch", "shutil.rmtree",
                                 " import glob") if tok in block]
        rec("GD7-e zero disk-sweep family in DITOUT block (具名点删律反验·shutil.disk_usage=单路径 stat 注沿 R-e 口径)",
            not scans, "hits=%s" % scans)
        # 场景一＝水位不足→回收→复读→存下
        reset()
        cg.DITOUT_SAFETY_PAD_B = 0
        cg.DITOUT_MAX_TOTAL_B = 400
        cg.DITOUT_MAX_ENTRIES = 10
        _put("fpa", 150, 30)
        _put("fpb", 100, 20)
        cg.DITOUT_MAX_TOTAL_B = 200
        wstate = {"first": True}

        def _df_once_low():
            if wstate["first"]:
                wstate["first"] = False
                return 50
            return 1 << 40
        cg.ditout_disk_free = _df_once_low
        pc = os.path.join(cg.DITOUT_ROOT, "w_fpc.latent")
        with open(pc, "wb") as f:
            f.write(b"y" * 100)
        ok_store = cg.ditout_cache_store("fpc", {"latent": pc}, 100)
        rows = sorted((json.load(open(cg._DITOUT_INDEX_FILE,
                                      encoding="utf-8"))
                       .get("entries") or {}))
        rec("GD7-f scenario1 waterline: sweep evicts to bound (LRU 一行) then recheck stores",
            ok_store and rows == ["fpb", "fpc"]
            and not os.path.isfile(os.path.join(cg.DITOUT_ROOT,
                                                "w_fpa.latent")),
            "rows=%s ok=%s" % (rows, ok_store))
    finally:
        for nme, v in prev.items():
            setattr(cg, nme, v)
        cg.ditout_disk_free, cg.ditout_cap_face = df_prev, cap_prev
        reset()




def t25_ditout_behaviour_scenarios():
    """rev-DITOUT G-D7 场景二/三（行为面）＋DS-2 四型验收格随码点名：
      场景二＝拒存降级＝归因日志行字面在位＋该发现路照常（任务 A/B 腿并存）
      ＋缓存面零增长；
      场景三＝盘读数 None→该发不可缓存（lookup 前置旁路＝现路字节恒等）；
      DS-2 四型＝①素材超 REFLATENT_MEDIA_MAX_B→fp None（D-h5 在岗）
      ②视频解码失败→fp None（D-h4 在岗）③命中路复制失败→判缺降级
      （DS-2-3 在岗）④ditout_cache_cap 形状闸沿 S-a 形制（GD8-f 静态臂在岗）
      ＝四型点名汇总（读数绿回查）。"""
    import split_rules as sr
    reset = _dt_fixture_env(cg)
    g, recipe, why = _rl_graph_and_recipe()
    if why != "ok":
        rec("RD0d behaviour scenario fixture", False, "why=%s" % why)
        return
    seen = {"submits": [], "graphs": {}}
    prev = _rl_install_stubs(cg, seen)
    sw_prev, cap_prev, df_prev = (cg.ditout_switch_face,
                                  cg.ditout_cap_face,
                                  cg.ditout_disk_free)
    rl_prev = cg.reflatent_switch_face
    cg.reflatent_switch_face = lambda: False   # 载体二出厂 true＝单点回切隔离
    try:
        # 场景二＝拒存降级＝归因日志行＋任务并存＋缓存面零增长
        cg.ditout_switch_face = lambda: True
        cg.ditout_cap_face = lambda: 10
        cg.ditout_disk_free = lambda: 10
        reset()
        seen["submits"].clear()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            joby = cg.Job("e7e7e7e7e7e70007", "split", g)
            cg.run_generic_ab(joby, recipe, None)
        out9 = buf.getvalue()
        rec("G-D7 scenario2 refuse-store: named log line + task path coexist (A/B 腿) + cache root zero growth",
            "ditout refuse-store @fp=" in out9
            and [l[0] for l in joby.legs] == ["A", "B"]
            and not os.listdir(cg.DITOUT_ROOT),
            "out=%r root=%s" % (out9[-120:], os.listdir(cg.DITOUT_ROOT)))
        # 场景三＝盘读数 None→该发不可缓存＝lookup 前置旁路＝现路字节恒等
        dfp_now = sr.ditout_fingerprint(g, recipe)
        cg.ditout_disk_free = lambda: None
        reset()
        seen["submits"].clear()
        jobz = cg.Job("f8f8f8f8f8f80008", "split", g)
        cg.run_generic_ab(jobz, recipe, None)
        az = seen["graphs"].get("A") or {}
        expect_az = sr.apply_a(g, recipe,
                               os.path.join("Latent",
                                            "facade_" + jobz.pid[:12] + "_ab"))
        rec("G-D7 scenario3 disk free None -> not cacheable (现路字节恒等＋任务照常 A/B 腿＋缓存面零触)",
            dfp_now is not None
            and json.dumps(az, sort_keys=True)
            == json.dumps(expect_az, sort_keys=True)
            and [l[0] for l in jobz.legs] == ["A", "B"]
            and not os.listdir(cg.DITOUT_ROOT),
            "legs=%s root=%s" % (jobz.legs, os.listdir(cg.DITOUT_ROOT)))
        # DS-2 四型验收格点名（读数绿回查＝前序格名册）
        byname = {r[0]: r[1] for r in RESULTS}
        ds = ["D-h5 material > REFLATENT_MEDIA_MAX_B -> fp None (上界复用调用＝常量零改＝出口④)",
              "D-h4 mp4 container decode fail (PIL 不解容器沿载体二 J-1 甲案) -> fp None (出口⑤)",
              "DS-2-3 hit-path copy fail -> 判缺降级＝现路照常（A 提交复现＋legs A/B＋任务面零扰动）"]
        miss = [n for n in ds if not byname.get(n)]
        rec("DS-2 四型验收格随码申明（①超限 None ②解码失败 None ③复制失败判缺降级 ④cap 形状闸＝GD8-f 静态臂在岗）",
            not miss, "missing=%s" % (miss or "-"))
    finally:
        cg.ditout_switch_face, cg.ditout_cap_face = sw_prev, cap_prev
        cg.ditout_disk_free = df_prev
        cg.reflatent_switch_face = rl_prev
        _rl_restore(cg, prev)
        reset()




def t26_ditout_static():
    """rev-DITOUT 静态钉＝G-D6 零触碰与随滚格＋G-D8 注入号零碰撞反验＋
    G-D9 话术三词零命中格＋G-D4 开闸热随装载腿在场直证＋载体三命名点名臂
    （沿 G-L4 形制）＋O-4 建议腿（本票 diff 新增行 9xxx 字面零命中）。
    函数体哈希＝`_body3` 形制（def 行起至首个顶格行为止＝插入稳定形制＝随注
    登记＝G-L6 `_body` 形制零改＝两形制并行零互扰）。"""
    import re
    import hashlib as _hl

    src_gw = open(os.path.join(PKG, "split_gateway.py"),
                  encoding="utf-8-sig").read()
    lines_gw = src_gw.splitlines(True)
    src_sr = open(os.path.join(PKG, "split_rules.py"),
                  encoding="utf-8-sig").read()
    lines_sr = src_sr.splitlines(True)

    def _body3(lines, name):
        i = next(j for j, ln in enumerate(lines)
                 if ln.startswith("def %s(" % name))
        j = i + 1
        while j < len(lines):
            l = lines[j]
            if l.strip() and not l.startswith((" ", "\t")):
                break
            j += 1
        return "".join(lines[i:j])

    # ---- G-D6 零触碰哈希恒等点名钉（ANCHOR＝32665b8 开工轮现算值入册）----
    zero_pins = {
        # 载体一 cond 族九腿（G-L6 在册值恒等＝_body3 顶格终止形制现算）
        ("gw", "cond_cache_lookup"):
            # rev-CONDCACHE-POISON 随修滚值（TK-MAINT-CONDCACHE-POISON-
            # 20261224-1 §②-1 方案甲＝本票白纸点名写面＝入口增
            # CONDCACHE_POISON_FP 名单门锁外早退三行·其余逻辑字节恒等
            # ＝7f744f5e→29021db9·与 G-D6 同笔收敛＝一次改判一钉零二次滚）
            "29021db9ec3dbca3f8e4311638633c94047b99c0d57c49628fc54f38110830bc",
        ("gw", "cond_cache_store"):
            # rev-SCALAR-RETURN 随修滚值（TK-FEAT-SCALAR-RETURN-20261224-1
            # ＝本票白纸点名写面＝签名扩 scalars 形参＋条目写 scalars 子面
            # （仅 scalar_return 且 rewrites 非空·缺省无键零漂移）＝
            # 1ae6ca4c→763bd2d4 滚值随登＝与 G-D6 同笔收敛＝一次改判一钉
            # 零二次滚）
            # rev-TE-SM-ADAPT 再随修滚值（TK-FEAT-TE-SM-ADAPT-20261225-1
            # v3 §二-6＝签名扩 sm 形参＋索引行写 sm 观测面（全部配方一律写
            # ·缺位不写键零漂移）＝763bd2d4→4a769adf 滚值随登·只写不读于比对关）
            # rev-TE-SM-ADAPT-R2 返工 P2 守卫 (a)（sm=None 保留既有条目 sm
            # 键·不丢旧观测值）＝4a769adf→9b2eaf93 滚值随登）
            "9b2eaf930285d8b558921bad93db52b8a2189eb4841ce95dd9ab270bb2ac634d",
        ("gw", "_condcache_index_load"):
            "c30224d8fa38594c971edf5bad87c9493d92cc47b57ca7ed374b4bd773bf9e76",
        ("gw", "_condcache_index_save"):
            "c2631eae4797e477f93827c93a9db61592b799d0cc3085124abc0101b593169a",
        ("gw", "_condcache_sweep_locked"):
            "75fa9bebf31f3080657c074574490e90173b066153bf2c609fd1f097a8406967",
        ("gw", "cond_cache_switch_face"):
            "634395cb16ba6a6c380a0b13fa9fb722107d0a4b033aa744ece9bd6a2fc7ea82",
        ("gw", "cond_cache_cap_face"):
            "aca1d51218c395f12a00af49cf71c031400f5ffdaccbc782a7de2bd56cd78454",
        ("gw", "cond_cache_disk_free"):
            "d145144a54f13d2e217b5af63e430d253813abf39ff1f39d35e1cd781f6c5c7c",
        ("gw", "cond_cache_effective_cap"):
            "d78c5708130cc08a29d30c21a9ddf4b30b8d4c959ce2d41a27c7102e96889e48",
        ("gw", "_condcache_presweep_presubmit"):
            "2ed61b6b1a8fb548ea938283311123abb9cf09e37920a300be8af03814f7de42",
        # 禁动白纸两枚（票面面值＝_ab_bridge_paths 1099936c／_run_h3 ab56ef68）
        # rev-P5GATE 随修（TK-FEAT-P5GATE-20261219-1 §②-2 Y2 aux 归属挂记＝
        # _run_h3_three_leg＝本票写面 T/V 两腿挂记/卸记两点＝ab56ef68→
        # 4c76700942f3 滚值随登（与 t16 G-K6 同笔收敛＝一次改判一钉滚值＝
        # 零二次滚）；_ab_bridge_paths 零触恒等沿册）
        # rev-EXTENUM 随修（TK-OPS-EXTENUM-20261220-1＝V 收腿构造锚点直取
        # ＋整包 verbatim＝4c76700942f3→911208213e7e（与 t16 G-K6／t24
        # G-L6／t27 G-V4 同笔收敛＝零二次滚））
        ("gw", "_ab_bridge_paths"):
            "1099936ccf33494716a372ce92c8e509a47ad67e7d60005b3bed16a54b81953d",
        ("gw", "_run_h3_three_leg"):
            # rev-BRIDGECID 再随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝
            # 本票白纸点名写面（票 §随修7）＝T/D/V 三提交点 cid 实参换
            # _submit_cid＝911208213e7e→f34ba638fb5b（与 t16 G-K6／t24
            # G-L6／t28 G-V4 同笔收敛＝一次改判一钉零二次滚））
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝T/D/V 挂点换 _pre_submit_calibrate＝
            # 685d0ec4→26767ee0 滚值随登）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝T/V 补挂 _hot_register 一行＝26767ee0→115caac6
            # 滚值随登＝与 G-L6/G-D6/G-V4 同笔收敛）
            "115caac6c07c0f21d1f2411bdc65d35d45950971a6ca2669fbdc4773b92f69c1",
        # 禁动白纸随件（搬运/收口现腿＋载体二九腿＝体恒等调用复用）
        ("gw", "_ab_save_face"):
            "c62ce39ebe86bf5ea85f78efc1bab7c1b22e34f5c54e2368bc89966151025f27",
        ("gw", "_ab_leg_b"):
            # rev-P5GATE 随修滚值（TK-FEAT-P5GATE-20261219-1 §②-2 Y2＝B 腿
            # 挂记/卸记两点居先例点位邻域（job.legs.append＋finally
            # _seg_release 对称形制）＝本票合法写面＝0d915253→05f58e6db5e8
            # ＝随修口径同上）
            # rev-BRIDGECID 随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝
            # 八提交点之 B 腿（票面 :1923 白纸点名）＝cid 实参换 _submit_cid
            # (aux.get("name"), aux_url)＝05f58e6db5e8→9981a6818133＝其余
            # 码面零触（挂记/卸记两点位沿册零动）＝随修口径同上）
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝B 腿补挂点 _pre_submit_calibrate（_gauge_pre 先行）
            # ＝9981a681→6fc31900 滚值随登）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝B 腿补挂 _hot_register(aux_url, bg, ()) 一行＝
            # 6fc31900→c33820e0 滚值随登）
            "c33820e00115b66cbac1c1691c56ddcf3053470a5cab2df9b3b180de70f6122a",
        ("gw", "reflatent_switch_face"):
            "af3181ba1cbebc5bdcfb57e345a69aecb7d6e646424782f7c0fd1ed58cf69f06",
        ("gw", "reflatent_cap_face"):
            "85c93cf60d28ac2dd794ec1ea93b75ef9433515b9f03b4fb2dd7bb975fc1856a",
        ("gw", "reflatent_disk_free"):
            "64106a08d46e73a0ef836d02096f7e00009a979ca1be82361ef9b62969c62f63",
        ("gw", "reflatent_effective_cap"):
            "a7746fe7d682e55f83a33223551ee40aa94d3c6675680851a162ca12425f1547",
        ("gw", "_reflatent_index_load"):
            "f8805dd1dd8ac7045b6511fa4df9ef8ba58ccca5302f29632584c920c8859dae",
        ("gw", "_reflatent_index_save"):
            "a4ba408ee2e405e082083784e3579b3ceb97c43e7c8f98edfe13f7b1e7857567",
        ("gw", "_reflatent_sweep_locked"):
            "c0e107dc08c6c8971fd46bdcecaee9c4f50dcb91da48e33a5c381e9ff6510a6f",
        ("gw", "reflatent_cache_lookup"):
            "c89ea330df85feefcf51241faa7af6f201790ef213007de47ccc6a88b8578085",
        ("gw", "reflatent_cache_store"):
            "ff5230905d67d79643ccedc560c3afcdd06b27ff75cdf43c216bb237e9bc322f",
        # split_rules 调用复用面＋配方面（fp 不入配方＝derive/resolve 体恒等）
        ("sr", "cond_fingerprint"):
            # rev-REFPARSE 随修滚值（TK-OPS-REFPARSE-CONDCACHE-1＝与 G-L6 同笔
            # 收敛＝_body3 顶格终止形制现算＝同值 d7be1615…ed2a＝一次改判一钉
            # 滚值＝零二次滚＝G-R3 三方恒等直证面）
            # rev-CONDCACHE-EMPTYTEXT 再随修滚值（TK-MAINT-CONDCACHE-EMPTYTEXT-
            # 20261222-1 §②-1＝第六型检查＋docstring ⑥行＝函数体改判＝预期内
            # 哈希滚值＝d7be1615…ed2a→67c23eb9…aa9＝与 G-L6 同笔收敛（一次
            # 改判一钉零二次滚））
            # rev-MEDIAPROFILE 零滚核验（TK-FEAT-MEDIAPROFILE-20261224-1
            # 判据票施工＝ShapeHardFail/shape_cross_leg/wiring_defect 判定腿
            # 插入 cond_fingerprint 与 is_sampler 之间＝函数体逐字未动·_body3
            # 顶格终止形制切段不含插入段＝67c23eb9…aa9 恒等零滚·与 G-L6
            # 的 _body 切段滚值 42b8aaab 形制分立（注释头算入））
            "67c23eb996d42528728b49f72ccc935e85f6cc59d5f3bee03b14cd7f7d91daa9",
        ("sr", "_condcache_file_digest"):
            "c07037f179bb5e7a19b75e86bb2613630c87adf64cff84982f0239fcde760770",
        ("sr", "latent_fingerprint"):
            "b20af0c2b2a63aaeb5d0ae8b3acbb72bbe1795de764a3bf3f532d593cb1e5380",
        ("sr", "latent_segment_info"):
            "345ec1e41210bc268f634c5fd8b0c685b2e8edfff7434c07072db2256cae8b29",
        ("sr", "_reflatent_fv_line"):
            "588f04123d0923ff47f3d30a6f2e72f8c979fab75f8863bb0d229e8a10df69f6",
        ("sr", "cond_split_info"):
            # rev-COND-SCALAR-EXEMPT 随修滚值（TK-MAINT-MUSIC3-COND-SCALAR-
            # EXEMPT-20261225-1＝第一/第二扫描标量边豁免臂两行入体＝本票写面
            # 随滚登记 750a33f0→75ab6ad0·_is_scalar_shape_edge 新纯函数
            # 88ce8e47 独立成体不入本钉）
            # rev-TE-SM-ADAPT 再随修滚值（TK-FEAT-TE-SM-ADAPT-20261225-1
            # v3 §二-2＝return 增 ar_te 字段（closure 任一节点 ∈ AR_TE_CLASSES）
            # ＝75ab6ad0→1b10520b 滚值随登·derive 本体零动）
            "1b10520bf460d79ed6aed5eba77ec575eb9409244ddc67a5b99522a9bc06ecee",
        ("sr", "cond_stale"):
            # rev-TE-SM-ADAPT 再随修滚值（TK-FEAT-TE-SM-ADAPT-20261225-1
            # v3 §二-2＝对拍含 ar_te（缺位按 False 自愈）＝409d4ccc→005a3c0d
            # 滚值随登）
            "005a3c0d5e7e060e76d44dcba22bbc90c8262ff6a0c9f356cfa91de07205b821",
        ("sr", "apply_cond_t"):
            "15d91c47f84d4096b930fb57497de3ba96d6530a9d7484b3473bbb71245bc056",
        ("sr", "apply_cond_d"):
            "5e166edcf38a5a830c12187adb947fc9f2bf18732ffb2e8f06c9066713547fac",
        ("sr", "derive"):
            # rev-MEDIAPROFILE 随修滚值（TK-FEAT-MEDIAPROFILE-20261224-1
            # 判据票施工＝shape_cross_leg 判定接入＋shape 字段入配方（medium
            # None 不写键）＋_diag wiring_defects＝f126ca65→3e6ecbc7 滚值
            # 随登·CACHE_CLASSES/detect_cut_payload/NESTED_AV_*/find_bridge/
            # apply_cond_t/apply_cond_d 本体逐字零动）
            "3e6ecbc745015ad749260392cd652b10b8e94134960df9b2996e4a82fb59a568",
        ("sr", "apply_a"):
            "9683bc6254b56d98ce81230d3aae96bf04447fc195470f85c246c74b4c196f12",
        ("sr", "apply_b"):
            "29baf2e0c6abb694dfa30482ce67654f56a2f98e6729e605fdaef3b8daea3a4a",
        ("sr", "resolve_recipe"):
            "fdcdcdfaae6f97e407469c51982d38361f60d09cab6ad10101202b3dfb0ca69d",
        ("sr", "structure_signature"):
            "188b2cd0e9bba50f7168503a7ee05758eab20d221069a7d14f183a9343d3aac2",
        ("sr", "detect_cut_payload"):
            "6275991360124acfc551b1fa5dfbdb4442dc663d6e6dcde4453c2b0cd4ebeb17",
        ("sr", "find_bridge"):
            "52020bff85b8390a9818b63c94490e95ff6637dd243b182a979a9ce5cfa7b1eb",
        ("sr", "payload_gate"):
            "b849b8c26dde8c7a4222431271f00b2f55886ccc3e8bf7830a1714d584d3fde3",
    }
    bad = []
    for (face, name), want in sorted(zero_pins.items()):
        got = _hl.sha256(_body3(lines_gw if face == "gw" else lines_sr,
                                name).encode("utf-8")).hexdigest()
        if got != want:
            bad.append("%s got=%s" % (name, got[:12]))
    rec("G-D6 zero-touch function-body sha256 pins all identical x%d (载体一/二全腿＋h3/av/桥面禁动白纸＋调用复用面＋配方面零改)" % len(zero_pins),
        not bad, "bad=%s" % (bad or "-"))

    # 新落九腿＋指纹腿入册（本票落码现算值＝随滚钉＝后续票改动须随注滚更）
    ditout_pins = {
        ("gw", "ditout_switch_face"):
            "050a8dc66829654362a8541b4f32d335036a5a3da605fd9846d73d4b4179ee40",
        ("gw", "ditout_cap_face"):
            "f347edac77a1d6695ef52a3a6e0d942056ec58967ab14600e64364da7ea54ced",
        ("gw", "ditout_disk_free"):
            "dc0b560650d09eb5e5178a9f7c4fc46c8e92214402a3b8a0fbb141a2e91e44b4",
        ("gw", "ditout_effective_cap"):
            "bc2f6b5eced1d91d9a5bbaeac9b70b496a0066cc61b99a11a399a4366211451e",
        ("gw", "_ditout_index_load"):
            "f92453ea02de2ec229ff817bacf30559e8acfcbf64be81dfd8873cd4a573af07",
        ("gw", "_ditout_index_save"):
            "f27af92ec988e6f64e4f68e35b9a0668d1eab3e3ffa348ec23f62a5100aed354",
        ("gw", "_ditout_sweep_locked"):
            "60c519f2831b78ce897b563294b46aed2f5c07c8214a7599f9359a93ac1b4651",
        ("gw", "ditout_cache_lookup"):
            "ec01835ef713749240c812359bc7341fad1511c3a192e668cb7c84ce79cf7d7d",
        ("gw", "ditout_cache_store"):
            "bb394ac1d3acc36a62fea23bb77a45deae0573e5fce4285abb7f7130030b2e9d",
        ("sr", "ditout_fingerprint"):
            "2e37fe61649cf35a11da71c9a766c257f6f5515f25d1999c91ff3c76e9c23e3a",
    }
    bad = []
    for (face, name), want in sorted(ditout_pins.items()):
        got = _hl.sha256(_body3(lines_gw if face == "gw" else lines_sr,
                                name).encode("utf-8")).hexdigest()
        if got != want:
            bad.append("%s got=%s" % (name, got[:12]))
    rec("G-D6 ditout nine legs + fingerprint body sha256 pins x10 (新落函数体入册)",
        not bad, "bad=%s" % (bad or "-"))

    # tsplit 哈希滚值登记（本票写面＝票面 G-D6 白纸＝795897de→a300e05f）
    # rev-P5GATE 再随修滚值（TK-FEAT-P5GATE-20261219-1 §②-2 Y2＝T 提交腿
    # 挂记/卸记两点＝a300e05f→d08c73e541db＝与 G-L6 同笔收敛＝随修口径同上）
    # rev-BRIDGECID 再随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝T/D 两
    # 提交点 cid 实参换 _submit_cid＝d08c73e5→9f5d8f46f993＝与 G-L6/G-D6
    # 同笔收敛＝随修口径同上）
    # rev-CONDCACHE-EMPTYTEXT 再随修滚值（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1
    # §②-3 白纸＝:3234-3238 开关段一行归因 print＝本票写面＝9f5d8f46→
    # a9941ed9＝与 G-L6 同笔收敛＝随修口径同上）
    got = _hl.sha256(_body3(lines_gw, "run_generic_tsplit").encode(
        "utf-8")).hexdigest()
    # rev-INJECTOR-REMOVAL 再随修滚值（TK-MAINT-LATENTCACHE-INJECTOR-REMOVAL-
    # 20261223-1 §②-1 刀 B＝tsplit ditout 命中旁路摘除（判定块＋早返块删、
    # dfp 保留供扣押腿写入）＝本票写面＝a9941ed9→352f6a45＝与 G-L6 同笔收敛
    # ＝随修口径同上）
    # rev-RAMADMISSION 再随修滚值（TK-MAINT-RAMADMISSION-CALIBRATION-
    # 20261224-1＝tsplit T/D 挂点换 _pre_submit_calibrate＝ded635c6→
    # 6876c998 滚值随登＝与 G-L6 同笔收敛＝随修口径同上）
    # rev-MEDIAPROFILE 再随修滚值（TK-FEAT-MEDIAPROFILE-20261224-1＝入口
    # 硬拒发闸（scalar_return → ShapeHardFail shape_scalar_return_unavailable
    # ·先于分叉①与 T 腿 _submit）＝6876c998→25d3c95c 滚值随登＝与 G-L6
    # 同笔收敛·执行时序其余字节零动）
    # rev-SCALAR-RETURN-GATE-REMOVAL 再随修滚值（TK-FEAT-SCALAR-RETURN-
    # 20261224-1 删闸收口＝入口硬拒发闸块＋注释段删除、_shape 定义下移至
    # 两阶段标记处＝本票白纸点名写面＝fca530e6→d146ec62 滚值随登＝与
    # G-L6 同笔收敛·执行腿其余字节零动）
    # rev-RESIDENT-ADMISSION 再随修滚值（TK-MAINT-RESIDENT-ADMISSION-
    # 20261225-1＝T/D 补挂 _hot_register 两行＝d146ec62→6ea8c730 滚值随登
    # ＝与 G-L6 同笔收敛·判定/归因面字节零动）
    # rev-TE-SM-UNBLOCK 再随修滚值（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1
    # ＝去拦恢复正常分段：T 安置恢复注册序＋异常臂统一兜底＋命中侧直投＋
    # _te_sm_rerun 参数删除＝3a79f85e→bb3347fe 滚值随登·本票白纸点名写面）
    # rev-CONDCACHE-WRITEBACK 再随修滚值（TK-DEF-CONDCACHE-WRITEBACK-
    # 20261226-1 §②-1/②-2＝分叉② 写回段两处 print 纯可观测化＝
    # bb3347fe→a9205bfb 滚值随登·本票白纸点名写面）
    # rev-CONDCACHE-WRITEBACK-DECPLUE 再随修滚值（TK-DEF-CONDCACHE-
    # WRITEBACK-DECPLUE-20261226-1 修订 1＝搬运逐枚独立＋_00002_ 回填
    # ＋写回解耦＋D 腿前置门＋归因落盘镜像＝a9205bfb→aef164a8 滚值
    # 随登·本票白纸点名写面）
    rec("G-D6 tsplit body pin rolled (本票写面随滚登记＝795897de→a300e05f→d08c73e5→9f5d8f46→a9941ed9→352f6a45→6876c998→25d3c95c→fca530e6→d146ec62→6ea8c730→3a79f85e→bb3347fe→a9205bfb→aef164a8＝禁动面另证)",
        got == "aef164a819717a477aaac9c35814f64c4ec5856f3c0b6649949f01c26841eb09",
        "got=%s" % got[:12])

    # 「tsplit 内 cond 分叉区段哈希恒等」子钉（票面白纸＝cond 面零扰动直证）
    # rev-P5GATE 再随修滚值（TK-FEAT-P5GATE-20261219-1 §②-2 Y2＝挂记/卸记
    # 两点居该区内（T 提交腿先例点位邻域）＝区段哈希随滚 b1cb358d→5013f794
    # ＝cond 判定/搬运面字节零动（区内新增恰两行挂记＋一行卸记＝diff 面直证
    # 随回执登记）＝随修口径同上）
    # rev-BRIDGECID 再随修滚值（TK-DEF-BRIDGECID-20261220-1 载荷①＝区内 T
    # 提交行 cid 实参一枚换 _submit_cid（一行改两行＝纯 cid 实参形制＝cond
    # 判定/命名/搬运面字节零动＝diff 面直证）＝5013f794→2769a179 随滚）
    # rev-CONDCACHE-EMPTYTEXT 再随修滚值（TK-MAINT-CONDCACHE-EMPTYTEXT-20261222-1
    # §②-3 白纸＝区内 :3234-3238 开关段一行归因 print（cfp None→skip-
    # fingerprint 通用族文案）＝本票写面＝2769a179→79a5c734 随滚＝cond
    # 判定/命名/搬运面字节零动（区内只增归因 print 一行＋随体注＝diff 面
    # 直证）＝随修口径同上）
    i0 = next(j for j, l in enumerate(lines_gw)
              if "rev-CONDCACHE 分叉①" in l)
    i1 = next(j for j, l in enumerate(lines_gw)
              if l.startswith('    job.phase = "D@D"'))
    got = _hl.sha256("".join(lines_gw[i0:i1]).encode("utf-8")).hexdigest()
    # rev-RAMADMISSION 再随修滚值（TK-MAINT-RAMADMISSION-CALIBRATION-
    # 20261224-1＝区内 T 挂点换 _pre_submit_calibrate＝79a5c734→
    # 983aa08f 随滚＝cond 判定/搬运面字节零动（区内只改 T 挂点一行）
    # rev-SCALAR-RETURN 再随修滚值（TK-FEAT-SCALAR-RETURN-20261224-1＝区内
    # 命中侧 scalars 归一＋锚点① 注入＋锚点② 读标量＋分叉② store scalars
    # 传入四处＝983aa08f→7cb5f18a 随滚＝cond 判定/搬运面字节零动·锚点落点
    # B6 源文本钉直证＝与 G-L6/G-D6 同笔收敛）
    # rev-RESIDENT-ADMISSION 再随修滚值（TK-MAINT-RESIDENT-ADMISSION-
    # 20261225-1＝区内 T 补挂 _hot_register 一行＝7cb5f18a→6dd4863b
    # 随滚＝cond 判定/搬运面字节零动·区内只增一行登记）
    # rev-TE-SM-UNBLOCK 再随修滚值（TK-FEAT-TE-SM-ADAPT-UNBLOCK-20261226-1
    # ＝区内去拦：命中侧直投（跳命中支删除）＋T 安置注册序＋异常臂统一
    # 兜底＋搬运缺位/复制失败统一兜底＝609c3641→de5f01db 随滚·cond 判定
    # 面字节零动·本票白纸点名写面）
    # rev-CONDCACHE-WRITEBACK 再随修滚值（TK-DEF-CONDCACHE-WRITEBACK-
    # 20261226-1 §②-1/②-2＝区内分叉② 写回段复制失败归因行＋keep_map
    # 空/部分缺失汇总归因行两处 print 入区＝de5f01db→b126d93f 随滚·cond
    # 判定/搬运面字节零动·只增归因 print＋注释＝diff 面直证）
    # rev-CONDCACHE-WRITEBACK-DECPLUE 再随修滚值（TK-DEF-CONDCACHE-
    # WRITEBACK-DECPLUE-20261226-1 修订 1＝区内搬运逐枚独立＋_00002_
    # 回填点验＋写回解耦判据＋D 腿前置门＋归因落盘镜像入区＝b126d93f→
    # dfddf957 随滚·搬运/写回可达性面为本票白纸点名写面＝diff 面直证）
    rec("G-D6 cond-fork region inside tsplit sha256 identity (b1cb358d→5013f794→2769a179→79a5c734→6b6a7752→983aa08f→7cb5f18a→6dd4863b→609c3641→de5f01db→b126d93f→dfddf957＝P5GATE 挂记两点入区随滚＋BRIDGECID T 提交行 cid 实参随滚＋EMPTYTEXT 归因 print 一行入区随滚＋RAMADMISSION T 挂点换名＋SCALAR-RETURN 锚点①②与命中侧 scalars 归一入区＋RESIDENT-ADMISSION T 补挂一行入区＋TE-SM-ADAPT T 段 sm 钉定/炸穿/盖章/命中侧跳过入区＋TE-SM-UNBLOCK 去拦（安置注册序/异常臂兜底/命中侧直投）入区＋CONDCACHE-WRITEBACK 写回段两处归因 print 入区＋CONDCACHE-WRITEBACK-DECPLUE 搬运逐枚独立/_00002_ 回填/写回解耦/D 腿前置门/归因落盘镜像入区＝cond 判定面零扰动＝diff 面直证)",
        got == "dfddf957e4d465cb5d7d91aa543d2c7001854606de09e5381da270e1e40f9fdb",
        "got=%s" % got[:12])

    # ---- G-D8 注入号零碰撞反验 ----
    band = [ln for ln in (src_gw.splitlines() + src_sr.splitlines())
            if re.search(r'"9(0[2-9][0-9])"', ln)]
    rec("G-D8-a 注入号段位 902x-909x 字面零命中（两写面文件全量扫描＝零新注入号白纸）",
        not band, "hits=%s" % (band[:2] or "-"))
    closed = ("9001", "9002", "9003", "9004", "9005", "9006",
              "9011", "9012")
    hits = sorted({m for ln in (src_gw.splitlines() + src_sr.splitlines())
                   for m in re.findall(r'"(9\d{3})"', ln)})
    rec("G-D8-b 注入号字面值闭集恒等（现册 9001-9006/9011/9012 零扩＝910x/911x 为 % 生成式形制沿册）",
        set(hits) <= set(closed), "hits=%s" % hits)
    # derive/apply_a/apply_b 注入号面值函数体哈希恒等（derive/apply_a/apply_b
    # 已在 G-D6 点名钉＝本格补字面腿＝save_id/load_id 面值行零改）
    rec("G-D8-c derive 注入号面值行字面恒等（save_id 9001/load_id 9002 在位）",
        '"save_id": "9001"' in src_sr and '"load_id": "9002"' in src_sr,
        "")
    # O-4 建议腿（QA 票前复核观察 O-4＝diff 新增行 9xxx 字符串字面零命中）
    # 本票写面＝新落 ditout 段位扫描＝9xxx 字符串字面仅在既有注入号闭集行＝
    # 新增行零命中＝以新落函数体面扫描兑现（零 git 依赖＝两解释器恒等）
    dn_bodies = "".join(_body3(lines_gw, n) for n in
                        ("ditout_switch_face", "ditout_cap_face",
                         "ditout_disk_free", "ditout_effective_cap",
                         "_ditout_index_load", "_ditout_index_save",
                         "_ditout_sweep_locked", "ditout_cache_lookup",
                         "ditout_cache_store"))
    dn_bodies += _body3(lines_sr, "ditout_fingerprint")
    nine = re.findall(r'"9\d{3}"', dn_bodies)
    rec("G-D8-d O-4 腿＝本票新落函数体 9xxx 字符串字面零命中（新行零注入号）",
        not nine, "hits=%s" % nine)

    # ---- G-D9 话术三词 grep 零命中格（代码面）＋口径行在位抽查 ----
    ban = []
    for w in ("省重编", "必然免", "结果缓存"):
        if w in src_gw or w in src_sr:
            ban.append(w)
    rec("G-D9-a 话术三词（省重编/必然免/结果缓存）代码面零命中（红线四条兑现）",
        not ban, "hits=%s" % ban)
    rec("G-D9-b 「命中返回上次产出物」口径行在位＋GPU 非严格位级确定契约行＋同名换血运维事件行（§④ 两行文本腿点名）",
        "命中返回上次产出物" in src_gw
        and "GPU 非严格位级确定" in src_gw
        and "同名换血属运维事件" in src_gw,
        "")

    # ---- DS-2④ 承接地＝ditout 两节形状闸静态臂（沿 RS-a/RS-b 形制） ----
    import plugin_declaration as pdecl
    decl_dt = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                             encoding="utf-8"))
    rec("GD8-f check_shape accepts factory declaration with ditout_cache/ditout_cache_cap sections（正臂＝真申报件零错＋附挂节在场）",
        not pdecl.check_shape(decl_dt)
        and "ditout_cache" in pdecl.DECLARATION_ATTACHMENTS
        and "ditout_cache_cap" in pdecl.DECLARATION_ATTACHMENTS,
        "errors=%s" % pdecl.check_shape(decl_dt)[:2])
    d_b1 = json.loads(json.dumps(decl_dt))
    d_b1["ditout_cache"] = {"value": "yes"}
    d_b2 = json.loads(json.dumps(decl_dt))
    d_b2["ditout_cache_cap"] = {"value": -1}
    d_b3 = json.loads(json.dumps(decl_dt))
    d_b3["ditout_cache_cap"] = {"value": True}
    rec("GD8-f2 shape gate rejects ditout_cache str-value / negative cap / bool cap (禁真值性猜值沿 RS-b 形制)",
        any("ditout_cache.value" in e for e in pdecl.check_shape(d_b1))
        and any("ditout_cache_cap.value" in e
                for e in pdecl.check_shape(d_b2))
        and any("ditout_cache_cap.value" in e
                for e in pdecl.check_shape(d_b3)),
        "e1=%s e2=%s e3=%s" % (pdecl.check_shape(d_b1)[:1],
                               pdecl.check_shape(d_b2)[:1],
                               pdecl.check_shape(d_b3)[:1]))

    # ---- 载体三命名点名臂（沿 G-L4 形制＝G-D 系逐名在场＋零红） ----
    named = ["RD0", "D-a", "D-b", "D-c", "D-c2", "D-d", "D-e", "D-f",
             "D-g1", "D-g2", "D-h1", "D-h2", "D-h3", "D-h4", "D-h5", "D-i",
             "GD-c0", "GD-c1", "GD-c2", "GD-a1", "GD-a2", "GD-a3", "GD-a4",
             "GD-b", "GD5-1", "GD5-2", "GD5-3", "GD5 flip-back",
             "GD7-a", "GD7-b", "GD7-c", "GD7-d", "GD7-e", "GD7-f",
             "G-D7 scenario2", "G-D7 scenario3", "DS-2",
             "GD8-f", "GD8-f2",
             "G-D6 zero-touch", "G-D6 ditout", "G-D6 tsplit", "G-D6 cond",
             "G-D8-a", "G-D8-b", "G-D8-c", "G-D8-d", "G-D9-a", "G-D9-b"]
    byname = {r[0]: r[1] for r in RESULTS}
    missing = [n for n in named
               if not any(k == n or k.startswith(n) for k in byname)]
    reds = [k for k in byname
            if any(k.startswith(p) for p in
                   ("D-", "RD0", "GD-", "GD-a", "GD-b", "GD5", "GD7",
                    "GD8-f", "G-D", "DS-2"))
            and not byname[k]]
    rec("G-D 载体三命名点名臂（%d named present + zero red across D/RD0/GD/GD5/GD7/GD8-f/G-D/DS-2 families＝G-L4 形制沿册）" % len(named),
        not missing and not reds, "missing=%s reds=%s" % (missing or "-",
                                                          reds or "-"))


def main():
    print("cache_families guard (split of termdom rename guard TK-UNIGW-TERMDOM-20261215-1 blade-1, py=%s)" % sys.version.split()[0])
    t13_condcache_fingerprint()
    t14_condcache_behaviour()
    t15_condcache_sweep()
    t16_condcache_static()
    t17_reflatent_fingerprint()
    t18_reflatent_behaviour()
    t19_reflatent_sweep()
    t20_reflatent_static()
    t21_ditout_fingerprint()
    t22_ditout_behaviour_ab()
    t23_ditout_behaviour_tsplit()
    t24_ditout_sweep()
    t25_ditout_behaviour_scenarios()
    t26_ditout_static()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

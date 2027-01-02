#!/usr/bin/env python3
r"""TK-UNIGW-TERMDOM-20261215-1 刀一行为钉册拆分件（split_static 册）：分段静态＋visquery 面。

来源＝tests/selftest_termdom_rename.py 按域拆分（STRUCT-GOV-BATCH1-20270102
事项一）；收纳格：t11_tsplit_static、t12_condseg_unsavable、t27_visquery_face
（V-a~V-f/G-V5 查询面终态可见性）、t28_visquery_static（G-V4 钉族/VA-1/
G-V3/G-V8）＋helper _vq_abody（async-aware 选段形制）。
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



def t11_tsplit_static():
    """rev-TSPLIT（TK-UNIGW-TSPLIT-20261216-1）静态钉＝cond 侧桥面三族几何：
    拆得动（music3 全裁）／共享装载双留（yue2 checkpoint 喂 vae＝carve 剔 1）／
    不可表达兜底（qwen 族 encode 第二出边喂 A 侧＝cond None＝两腿现状）＋
    T/D 两图零悬空门＋无 cond 面恒真（两腿语义零扰动）。夹具内联＝零仓外文件。"""
    import split_rules as sr
    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}
    # 族甲＝TE 子树可拆（CLIPLoader→TE→cond，零共享）
    ga = {"1": _n("UNETLoader"), "2": _n("CLIPLoader"),
          "3": _n("EmptyLatentImage"),
          "4": _n("CLIPTextEncode", clip=["2", 0]),
          "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
          "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                  negative=["5", 0], latent_image=["3", 0]),
          "8": _n("VAELoader"), "9": _n("VAEDecode", samples=["7", 0],
                                        vae=["8", 0]),
          "10": _n("SaveImage", images=["9", 0])}
    ra, wa = sr.derive(ga)
    ca = (ra or {}).get("cond") or {}
    tg = sr.apply_cond_t(ga, ra, "conditioning/f_x", "conditioning/f_x_neg")
    dg = sr.apply_cond_d(sr.apply_a(ga, ra, "Latent/f_x_ab"), ra,
                         {"positive": "p.safetensors",
                          "negative": "n.safetensors"})
    rec("T11a split family three-leg: closure full-carve, T/D zero-dangling",
        wa == "ok" and ca.get("carve") == ca.get("closure")
        and ca.get("closure") == ["2", "4", "5"]
        and tg is not None and dg is not None
        and not sr.validate_quiet(tg) and not sr.validate_quiet(dg)
        and sr.cond_replayable(ga, ra),
        "why=%s cond=%r" % (wa, ca))
    rec("T11b D-leg rewire: sampler cond inputs point at loaders",
        dg["7"]["inputs"]["positive"][0].startswith("911")
        and dg["7"]["inputs"]["negative"][0].startswith("911")
        and "2" not in dg and "4" not in dg and "5" not in dg,
        "7.pos=%r 7.neg=%r" % (dg["7"]["inputs"].get("positive"),
                               dg["7"]["inputs"].get("negative")))
    # 族乙＝共享装载双留（checkpoint 喂 clip 也喂 vae＝closure 含 1、carve 剔 1）
    gb = dict(ga)
    gb["1"] = _n("CheckpointLoaderSimple")
    gb.pop("2", None)
    gb.pop("8", None)
    gb["4"] = _n("CLIPTextEncode", clip=["1", 1])
    gb["5"] = _n("ConditioningZeroOut", conditioning=["4", 0])
    gb["7"] = _n("KSampler", model=["1", 0], positive=["4", 0],
                 negative=["5", 0], latent_image=["3", 0])
    gb["9"] = _n("VAEDecode", samples=["7", 0], vae=["1", 2])
    gb.pop("8", None)
    rb, wb = sr.derive(gb)
    cb = (rb or {}).get("cond") or {}
    rec("T11b2 shared loader double-keep: carve excludes shared checkpoint, D keeps it",
        wb == "ok" and cb.get("closure") == ["1", "4", "5"]
        and cb.get("carve") == ["4", "5"],
        "cond=%r" % cb)
    dbg = sr.apply_cond_d(sr.apply_a(gb, rb, "Latent/f_x_ab"), rb,
                          {"positive": "p.safetensors",
                           "negative": "n.safetensors"})
    rec("T11b3 double-keep D zero-dangling with checkpoint retained",
        dbg is not None and "1" in dbg and not sr.validate_quiet(dbg),
        "dangling=%r" % (sr.validate_quiet(dbg) if dbg else None))
    # 族丙＝TE 输出被 A 侧第二消费＝不可表达＝cond None＝两腿现状
    gc = dict(ga)
    gc["11"] = _n("SomeSwitch", on_true=["7", 0], cond_pass=["4", 0])
    gc["12"] = _n("SaveImage", images=["11", 0])
    rc, wc = sr.derive(gc)
    rec("T11c entangled TE extra consumer -> cond=None two-leg fallback (现语义)",
        wc == "ok" and rc.get("cond") is None
        and sr.cond_replayable(gc, rc) is True,
        "cond=%r" % (rc or {}).get("cond"))
    rec("T11d no-cond recipes: replayable gate恒真＝两腿零扰动",
        sr.cond_replayable(ga, {"cut": ra["cut"]}) is True,
        "-")
    # 族丁＝分叉纠缠（seedvr2 实弹形态：预处理链＝cond 与 latent 共同祖先，
    # carve 断供 closure 内 D 保留节点＝不可表达）
    gd = dict(ga)
    gd["13"] = _n("Preprocess", image=["3", 0])          # 共同祖先（latent 侧）
    gd["4"] = _n("CLIPTextEncode", clip=["2", 0], pixels=["13", 0])
    gd["6"] = _n("VAEEncodeTiled", pixels=["13", 0])     # closure 内吃 carve 出边
    gd["7"] = _n("KSampler", model=["1", 0], positive=["4", 0],
                 negative=["5", 0], latent_image=["6", 0])
    rd, wd_ = sr.derive(gd)
    rec("T11e fork-entanglement (shared preprocess feeds both cond and latent) -> cond=None two-leg",
        wd_ == "ok" and rd.get("cond") is None,
        "cond=%r" % (rd or {}).get("cond"))
    # cond_stale 自愈钉＝旧册 cond 缺位/面值集不等＝不回放落 derive 覆写
    rec("T11f cond_stale: cached recipe w/o cond vs cond current = stale; equal = fresh",
        sr.cond_stale(ga, {"cut": ra["cut"],
                           "_diag": ra["_diag"]}) is True
        and sr.cond_stale(ga, ra) is False
        and sr.cond_stale(gd, {"cut": rd["cut"], "cond": ra["cond"],
                               "_diag": rd["_diag"]}) is True,
        "-")




def t12_condseg_unsavable():
    """rev-CONDENSEG（TK-DEF-CONDENSEG-20261218-1）＝cond 桥第四族判定钉：
    conditioning 带不可存盘选项（ACE1.5 audio_codes 型）＝cond 面不落＝两腿
    现状路（用户 L0 裁「不可拆的就不拆，跟着主生成段即可」）。语义格五枚
    （票 §②-2 钉死·格名实施定名）：T12a 脏格（widget True／缺位两式）／
    T12b widget False 拆能力零损失／T12c ZeroOut 洗涤屏障截断＝cond 面在位／
    T12d unknown TE＝白名单保守面＝cond 面在位／T12e cond_stale 对拍自洽
    （脏旧配方 stale True＝自愈替换；clean 配方 stale False＝防永久抖动钉）。
    夹具内联＝零仓外文件（沿 T11 形制）。"""
    import split_rules as sr

    def _n(ct, **ins):
        return {"class_type": ct, "inputs": ins}

    def _ace(gate=...):
        ins = {"clip": ["2", 0], "text": "x"}
        if gate is not ...:
            ins["generate_audio_codes"] = gate
        return _n("TextEncodeAceStepAudio1.5", **ins)

    # 族基＝ACE1.5 positive 直达（脏源在 positive＝与 463c/227cd55f 案型同构：
    # negative 经 ConditioningZeroOut 洗干净、positive 脏＝错误恰落 9102 段位自洽）
    def _mk(gate=...):
        g = {"1": _n("UNETLoader"), "2": _n("CLIPLoader"),
             "3": _n("EmptyLatentImage"),
             "4": _ace(gate),
             "5": _n("ConditioningZeroOut", conditioning=["4", 0]),
             "7": _n("KSampler", model=["1", 0], positive=["4", 0],
                     negative=["5", 0], latent_image=["3", 0]),
             "8": _n("VAELoader"), "9": _n("VAEDecode", samples=["7", 0],
                                           vae=["8", 0]),
             "10": _n("SaveImage", images=["9", 0])}
        return g

    # T12a 脏格两式＝widget True／widget 缺位（缺位按上游默认真值位＝只紧不松）
    for tag, gate in (("widget-True", True), ("widget-absent", ...)):
        g = _mk(gate)
        r, why = sr.derive(g)
        tg = sr.apply_cond_t(g, r, "conditioning/f_x", "conditioning/f_x_neg")
        rec("T12a %s: dirty conditioning -> cond None -> two-leg (apply_cond_t None, replayable 恒真)"
            % tag,
            why == "ok" and r.get("cond") is None
            and tg is None and sr.cond_replayable(g, r) is True
            and sr.cond_unsavable_options(
                g, {"positive": ["4", 0], "negative": ["5", 0]}) is True,
            "why=%s cond=%r" % (why, (r or {}).get("cond")))

    # T12b widget False＝自然干净格（88931d14 案型）＝cond 面在位＝拆能力零损失
    g = _mk(False)
    r, why = sr.derive(g)
    c = (r or {}).get("cond") or {}
    rec("T12b widget False: clean conditioning -> cond face present (拆能力零损失)",
        why == "ok" and r.get("cond") is not None
        and c.get("closure") == ["2", "4", "5"]
        and sr.cond_unsavable_options(
            g, {"positive": ["4", 0], "negative": ["5", 0]}) is False,
        "cond=%r" % c)

    # T12c 洗涤屏障＝脏 producer 与 ref 源之间有 ConditioningZeroOut（positive
    # 也经 ZeroOut）＝扫描截断不再上溯＝cond 面在位（在册干净两型之洗臂）
    g = _mk(True)
    g["6"] = _n("ConditioningZeroOut", conditioning=["4", 0])
    g["7"] = _n("KSampler", model=["1", 0], positive=["6", 0],
                negative=["5", 0], latent_image=["3", 0])
    r, why = sr.derive(g)
    rec("T12c wash barrier: ZeroOut between dirty producer and ref source -> cond face present",
        why == "ok" and r.get("cond") is not None
        and sr.cond_unsavable_options(
            g, {"positive": ["6", 0], "negative": ["5", 0]}) is False,
        "cond=%r" % (r or {}).get("cond"))

    # T12d unknown TE＝类名不在 producer 闭集＝推定干净＝白名单保守面自钉
    # （票 §④＝未知不拆判据不扩系有意选择非疏漏＝残留风险登记在册）
    g = _mk(True)
    g["4"] = _n("SomeUnknownTextEncode", clip=["2", 0], text="x")
    r, why = sr.derive(g)
    rec("T12d unknown TE (not in producer closed-set) -> cond face present (白名单保守面自钉)",
        why == "ok" and r.get("cond") is not None
        and sr.cond_unsavable_options(
            g, {"positive": ["4", 0], "negative": ["5", 0]}) is False,
        "cond=%r" % (r or {}).get("cond"))

    # T12e cond_stale 对拍自洽＝判定入 cond_split_info＝derive 腿与对拍腿同一
    # 函数同一语义：脏图旧配方（cond 非 None）×新判定现形（None）＝stale True
    # （毒配方经既有失效腿自动替换＝零版本换代零清盘）；clean 图新配方＝stale
    # False（防「stale→覆写→又见 cond 在位」永久抖动钉）
    gd = _mk(True)
    rd_clean, _ = sr.derive(_mk(False))       # 同构干净图配方＝脏图旧册载体（cond 非 None）
    g = _mk(False)
    r, why = sr.derive(g)
    rec("T12e cond_stale self-consistent: dirty graph x old cond recipe = stale True (自愈); clean graph x fresh recipe = stale False (防抖动钉)",
        sr.cond_stale(gd, {"cut": rd_clean["cut"], "cond": rd_clean["cond"],
                           "_diag": rd_clean["_diag"]}) is True
        and sr.cond_stale(g, r) is False,
        "-")




# ===========================================================================
# rev-VISQUERY（TK-DEF-VISQUERY-20261219-1＝查询面终态可见性缺口＝缺陷票
# 两窗制·乙案＋甲案＋rev-2 两修裁）＝V 系只增不减新臂（票 §②-2）：
#   V-a/V-b/V-c 三臂夹具格（t27）＝已 close 败臂任务经 h_history 出包腿点
#     名具名终态行（臂名闭集两枚＝修票② c 案裁死＝submit_rejected（legs
#     空派生）／execution_error（legs 非空派生＝超时臂并入同型一枚）；
#     三格夹具＝① _submit 无 prompt_id 臂路（job 级＝legs 空）② _wait 非
#     success 臂路（legs 非空＝_lane_worker 零触＝只造 Job 终态夹具＝本体
#     哈希钉 19ffb017 保住）③ _wait 总预算耗尽臂路（legs 非空→execution_
#     error 同型直证）；
#   V-d 未知 id 格（t27 runtime 直证）＝甲案具名空态键 unknown_prompt_id
#     在位＋三态可辨（已 close＝entry／已受理未 close＝裸空 dict 既有形制
#     零变／不在 JOBS＝具名空态）＋HTTP 仍 200（零契约扩面零 v6）；
#   V-e 超集律格（t27＋t28）＝history entry 既有三键（prompt/outputs/
#     status）＋h_queue 两键＋h_gateway_status 既有键集逐字段零变＝只加键
#     直证（h_queue/h_gateway_status 函数体哈希恒等＝ANCHOR 现算值入册）；
#   V-f 零 vport 身份格（t27）＝具名 stub 出包文本宿主 url/端口数字字面
#     零命中（error 摘要走记号剔除＋截断＝V-f 判据面对象）；
#   G-V4 钉族（t28）＝禁动本体哈希恒等（_lane_worker 整函数钉 19ffb017
#     升格在册＝修票① b 案＋_submit/_wait/计量两腿/H3/桥面＋三载体腿族
#     t26 在册零回改点名）＋新函数 _named_close_stub 新钉（ANCHOR 处不存
#     在＝施工轮现算自钉诚实申报沿 O-4 句式）＋VA-1 四枚 async-aware 钉
#     （架构席登记＝termdom _body 选段形制对 async def 零匹配＝四枚改
#     async-aware 选段形制随登：h_prompt/h_generate（实码具名＝
#     _registry_h_generate＝H3 命名漂移同款如实对钉）/h_interrupt/_deliver）；
#   G-V5 在册三组实证账簿面重放格（t27）＝metering 在册三行 close 面
#     （tts 24c60a56 legs[[full,1101]]／ace_step 8314fd89 legs[[T,2001]]／
#     minimax_h3 cc543a35 legs[]）为输入构造等价 Job 夹具→查询面读数点
#     名三枚具名终态在场（两枚 legs 非空→execution_error／一枚 legs 空→
#     submit_rejected）＝账簿/夹具面重放零活体重采；
#   G-V3 零 GPU 零活体格（t28）＝V 系新臂代码面 grep urllib/OPENER/
#     ClientSession 调用形零命中＋全程零 key 明文；
#   G-V7 超集律与零身份外露（V-e＋V-f 绿＝G-V7 随 V 系兑现不另开格）；
#   G-V8 话术红线格（t28）＝链上工件 grep「A 侧已修」「A 侧必然」
#     「SILENT900 已解」零命中＋「不承诺 A 侧行为」口径行在位直证。
# 既有臂（T/F/K/R/G-K/G-L/G-D 系全格）零回改；termdom 基线只增不减。
# ===========================================================================


def _vq_abody(lines, name):
    """async-aware 选段形制（VA-1 随登＝架构席登记白纸＝termdom `_body`
    `def name(` 前缀选段对 `async def name(` 零匹配＝四枚 handler/腿为
    async def 或 def 混形＝本形制两前缀并配＝首行匹配起至首个顶格非空行
    止＝与 `_body` 同终止律）＝随登注记在册。"""
    i = None
    for j, ln in enumerate(lines):
        if (ln.startswith("async def %s(" % name)
                or ln.startswith("def %s(" % name)):
            i = j
            break
    if i is None:
        raise LookupError(name)
    j = i + 1
    while j < len(lines):
        l = lines[j]
        if l.strip() and not l.startswith((" ", "\t", "#")):
            break
        j += 1
    return "".join(lines[i:j])




def t27_visquery_face():
    """rev-VISQUERY V 系行为格＝in-process 免真机（沿 t1_t5_runtime_face
    形制＝start_runtime 装载面拉起＝零端口零实例进程零 key 明文＝夹具
    自建 key 台账沿 T1 先例）。"""
    key_raw = "visquery-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "gateway_keys.json"), "w",
              encoding="utf-8") as f:
        json.dump({fp: "visquery-fixture"}, f)

    handle = cg.start_runtime(cfg={})
    try:
        def call(method, path, headers=None, body=b""):
            return cg.handle_request({
                "method": method, "path": path,
                "headers": headers if headers is not None
                else {"x-api-key": key_raw},
                "body": body})

        jobs_prev = dict(cg.JOBS)   # 夹具只增只清自造 pid＝在册面零扰动

        # ---- V-a 提交前败臂格＝legs 空→submit_rejected 点名 ----
        ja = cg.Job("vq-va-submit-rej", "passthrough", {"n": {}})
        ja.state = "error"
        ja.error = ('submit rejected @http://127.0.0.1:1101/prompt: '
                    '{"error": "prompt rejected", "node_errors": {}}')[:500]
        cg.JOBS[ja.pid] = ja
        ra = call("GET", "/comfy/history/" + ja.pid)
        ja_read = json.loads((ra.get("body") or b"").decode())
        stub_a = ja_read.get("close") or {}
        rec("V-a submit-rejected arm: h_history close stub arm==submit_rejected (legs 空派生)",
            ra.get("status") == 200 and ja_read.get("prompt", [None])[0]
            == ja.pid
            and stub_a.get("outcome") == "error"
            and stub_a.get("arm") == "submit_rejected",
            "read=%s" % json.dumps(ja_read)[:220])
        # 具名终态行在位＝prompt_id 键＋outcome 终态词汇＋臂名字面值
        rec("V-a2 named terminal row fields present (outcome/arm/error 三具名键在位)",
            set(stub_a.keys()) == {"outcome", "arm", "error"}
            and isinstance(stub_a.get("error"), str)
            and len(stub_a.get("error", "")) <= 200,
            "stub=%s" % json.dumps(stub_a)[:200])

        # ---- V-b 执行错臂格＝legs 非空→execution_error 点名 ----
        jb = cg.Job("vq-vb-exec-err", "split", {"n": {}})
        jb.state = "error"
        jb.error = ('http://127.0.0.1:2001 8314fd89 failed: '
                    '["prompt execution failed"]')[:500]
        jb.legs.append(("T", "http://127.0.0.1:2001"))
        cg.JOBS[jb.pid] = jb
        rb = call("GET", "/comfy/history/" + jb.pid)
        jb_read = json.loads((rb.get("body") or b"").decode())
        stub_b = jb_read.get("close") or {}
        rec("V-b execution-error arm: h_history close stub arm==execution_error (legs 非空派生)",
            rb.get("status") == 200
            and stub_b.get("outcome") == "error"
            and stub_b.get("arm") == "execution_error",
            "read=%s" % json.dumps(jb_read)[:220])

        # ---- V-c 等待超时臂格＝legs 非空→execution_error 同型一枚 ----
        # （rev-2 修票② c 案＝wait_timeout 并入 execution_error＝本格保留
        # 编号不重排＝断言改钉同型直证＝闭集两枚「两枚面值×三格夹具」）
        jc = cg.Job("vq-vc-wait-timeout", "split", {"n": {}})
        jc.state = "error"
        jc.error = "timeout waiting http://127.0.0.1:1101 cc543a35"[:500]
        jc.legs.append(("full", "http://127.0.0.1:1101"))
        cg.JOBS[jc.pid] = jc
        rc = call("GET", "/comfy/history/" + jc.pid)
        jc_read = json.loads((rc.get("body") or b"").decode())
        stub_c = jc_read.get("close") or {}
        rec("V-c wait-timeout fixture rolls to execution_error same-shape (修票② c 案＝超时臂并入执行错族直证)",
            rc.get("status") == 200
            and stub_c.get("outcome") == "error"
            and stub_c.get("arm") == "execution_error",
            "read=%s" % json.dumps(jc_read)[:220])

        # ---- V-d 未知 id 具名空态格（甲案）＝三态可辨 ----
        rd1 = call("GET", "/comfy/history/vq-unknown-pid-9f3c")
        un = json.loads((rd1.get("body") or b"").decode())
        # 已受理未入执行窗（queued/running 在途＝未 close）＝裸空 dict 既有形制
        jd = cg.Job("vq-vd-inflight", "split", {"n": {}})
        jd.state = "queued"
        cg.JOBS[jd.pid] = jd
        rd2 = call("GET", "/comfy/history/" + jd.pid)
        infl = json.loads((rd2.get("body") or b"").decode())
        rec("V-d unknown id 具名空态 (200+unknown_prompt_id 键) ≠ 执行窗内空面 (200+裸空 dict) 三态可辨",
            rd1.get("status") == 200
            and list(un.keys()) == ["unknown_prompt_id"]
            and un["unknown_prompt_id"] == "vq-unknown-pid-9f3c"
            and rd2.get("status") == 200 and infl == {},
            "unknown=%s infl=%s" % (json.dumps(un), json.dumps(infl)))

        # ---- V-e 超集律格（runtime 直证部分）＝三腿既有键零变 ----
        entry_keys = set(ja_read.keys())
        rec("V-e1 history entry 既有三键零变＋只加 close 一键 (超集律＝prompt/outputs/status 在位)",
            entry_keys == {"prompt", "outputs", "status", "close"},
            "keys=%s" % sorted(entry_keys))
        rec("V-e2 entry.status 内层两键零变 (status_str/completed 恰此二键)",
            set((ja_read.get("status") or {}).keys())
            == {"status_str", "completed"}
            and ja_read["status"]["status_str"] == "error"
            and ja_read["status"]["completed"] is True,
            "status=%s" % json.dumps(ja_read.get("status")))
        rec("V-e3 queued entry 零加键 (未 close＝close 键不出现＝缺位不猜＝三键既有形制直证)",
            set(cg.Job("vq-e3", "split", {}).history_entry().keys())
            == {"prompt", "outputs", "status"}
            and "close" not in cg.Job("vq-e3", "split", {}).history_entry(),
            "inflight_read=%s queued_entry_keys=%s" % (
                sorted(infl.keys()),
                sorted(cg.Job("vq-e3", "split", {}).history_entry())))
        rq = call("GET", "/comfy/queue")
        jq = json.loads((rq.get("body") or b"").decode())
        rec("V-e4 h_queue 两键零变 (queue_running/queue_pending 恰此二键)",
            rq.get("status") == 200
            and set(jq.keys()) == {"queue_running", "queue_pending"},
            "keys=%s" % sorted(jq.keys()))
        rs = call("GET", "/comfy/status")
        js = json.loads((rs.get("body") or b"").decode())
        # rev-MON-PLUGCARD-PORTWORD 随修（TK-MON-PLUGCARD-PORTWORD-20261223-1
        # ＝h_gateway_status payload 增两枚顶层键＝超集律只加键既有键零触：
        # inflight 别名键（卡2 主数值词汇统一与卡1 同词汇）＋port_display
        # 字符串键（卡2 port 键改显 MMD 实例端口 1101/2001/3001＝本夹具三枚
        # 带 watch 段宿主全在册＝恰 "1101/2001/3001" 面值直证）＝键集恰等钉
        # 随滚两枚新键＝合法改码非弱化＝既有六键面值断言逐字保留）。
        # rev-SYMCARDS 再随修（TK-MON-PLUGCARD-SYMCARDS-20261223-1 §②-4＝
        # payload 再增逐对象六键 dit/te/vae_port＋dit/te/vae_flight＝键集
        # 恰等钉随滚六枚新键＋逐对象面值断言（三端口 1101/2001/3001
        # ＋三 flight 全零＝夹具无在岗 job）＝合法改码非弱化）。
        rec("V-e5 h_gateway_status 键集滚八新键 (PORTWORD 两枚＋SYMCARDS 逐对象六键＝既有六键零触)",
            rs.get("status") == 200
            and set(js.keys()) == {"in_flight_total", "instances_total",
                                   "instances_up", "last_good", "registry",
                                   "segments", "inflight", "port_display",
                                   "dit_port", "te_port", "vae_port",
                                   "dit_flight", "te_flight", "vae_flight"}
            and js.get("inflight") == js.get("in_flight_total")
            and js.get("port_display") == "1101/2001/3001"
            and js.get("dit_port") == "1101"
            and js.get("te_port") == "2001"
            and js.get("vae_port") == "3001"
            and js.get("dit_flight") == 0
            and js.get("te_flight") == 0
            and js.get("vae_flight") == 0,
            "keys=%s" % sorted(js.keys()))

        # ---- V-f 零 vport 身份格＝stub 出包文本宿主 url/端口零命中 ----
        bodies = (ra.get("body") or b"") + (rb.get("body") or b"") \
            + (rc.get("body") or b"") + (rd1.get("body") or b"")
        vport_hits = [t for t in (b"1101", b"2001", b"3001", b"127.0.0.1",
                                  b"http") if t in bodies]
        rec("V-f 具名 stub 出包文本零宿主身份 (1101/2001/3001/127.0.0.1/http 字面全零命中＝记号剔除＋截断兑现)",
            not vport_hits, "hits=%s" % vport_hits)

        # ---- G-V5 在册三组实证账簿面重放格（metering 三行→等价 Job 夹具）----
        # 输入＝facade_task_metering.jsonl 在册三枚 close 行面值（只读引用
        # 沿票 §禁动面＝夹具化重放零活体重采）：
        #   24c60a56… error@2.0s legs[[full,1101]]（tts 提交后执行窗内败）
        #   8314fd89… error@6.7s legs[[T,2001]]（ace_step T 段败）
        #   cc543a35… error@0.3s legs[]（minimax_h3 提交前败）
        ledger_rows = [
            ("24c60a566f03425bafcd895731ebc481", "error", [("full", "h")],
             "execution_error"),
            ("8314fd8918c8494fb405c03a3d07dff4", "error", [("T", "h")],
             "execution_error"),
            ("cc543a3569a042a88fc53e48cde4ddab", "error", [],
             "submit_rejected"),
        ]
        r5ok = []
        for pid, outcome, legs, want_arm in ledger_rows:
            jr = cg.Job(pid, "split", {"n": {}})
            jr.state = outcome
            jr.legs.extend(legs)
            stub = cg._named_close_stub(jr)
            r5ok.append(stub is not None and stub.get("outcome") == outcome
                        and stub.get("arm") == want_arm)
        rec("G-V5 在册三组实证账簿面重放 (两枚 legs 非空→execution_error＋一枚 legs[] 空态具名 submit_rejected 在场)",
            all(r5ok), "per_row=%s" % r5ok)
        # 账簿面值在位直证（metering 册只读在册三枚 prompt_id 点名）
        meter = os.path.join(ROOT, ".work", "comfy-split-leg",
                             "facade_task_metering.jsonl")
        three = ("24c60a566f03425bafcd895731ebc481",
                 "8314fd8918c8494fb405c03a3d07dff4",
                 "cc543a3569a042a88fc53e48cde4ddab")
        present = []
        if os.path.isfile(meter):
            with open(meter, "rb") as f:
                raw = f.read()
            present = [p.encode() in raw for p in three]
        rec("G-V5-b metering 在册三行 prompt_id 只读点名在场 (账簿真源在位＝重放输入有据)",
            len(present) == 3 and all(present), "present=%s" % present)

        # ---- done 全量面随 V-a 夹具在场（查询面点名可得直证）----
        rall = call("GET", "/comfy/history")
        jall = json.loads((rall.get("body") or b"").decode())
        rec("V-a3 done 全量面含败臂 pid 具名终态行 (G-V1 主判点＝经 h_history 点名可得)",
            rall.get("status") == 200 and ja.pid in jall
            and (jall[ja.pid].get("close") or {}).get("arm")
            == "submit_rejected",
            "pids=%s" % sorted(jall.keys())[:8])
    finally:
        for pid in ("vq-va-submit-rej", "vq-vb-exec-err", "vq-vc-wait-timeout",
                    "vq-vd-inflight"):
            cg.JOBS.pop(pid, None)
        cg.JOBS.update({k: v for k, v in jobs_prev.items()})
        cg.stop_runtime(handle)




def t28_visquery_static():
    """rev-VISQUERY 静态钉＝G-V4 禁动哈希恒等族＋新函数新钉（诚实申报）＋
    VA-1 四枚 async-aware 钉＋G-V3 零活体 grep＋G-V8 话术红线格。"""
    import hashlib as _hl

    src_gw = open(os.path.join(PKG, "split_gateway.py"),
                  encoding="utf-8-sig").read()
    lines_gw = src_gw.splitlines(True)

    # ---- G-V4 禁动本体哈希恒等（ANCHOR＝bafd29a 开工轮现算值入册）----
    # _lane_worker 整函数钉升格在册（修票① b 案＝全体函数体不入写域一行
    # 不触＝19ffb017 跨窗恒等兑现）；_submit/_wait/计量两腿＝票面面值点名；
    # H3/桥面两枚沿册；h_queue/h_gateway_status＝V-e 两腿既有形制哈希直证。
    # rev-P5GATE 随修（TK-FEAT-P5GATE-20261219-1 §②-2 J-2 甲落点＝本票写面
    # ＝_lane_worker popleft 前置判定段＝票面白纸点名落点＝J-2 裁死甲案＝
    # 19ffb017→7476f929b5c2 滚值随登（QLOCK 卫生随笔＝判定/归因面居锁外
    # ＝同票内一次改判一钉零二次滚）；_run_h3_three_leg＝Y2 挂记两点＝
    # ab56ef68→4c76700942f3（与 t16 G-K6／t24 G-L6 同笔收敛＝零二次滚）；
    # rev-EXTENUM 再随修（TK-OPS-EXTENUM-20261220-1＝V 收腿构造锚点直取
    # ＋整包 verbatim 出包＝4c76700942f3→911208213e7e＝与 t16 G-K6／
    # t24 G-L6／t26 G-D6 同笔收敛＝一次改判一钉零二次滚）；
    # 其余七枚零触恒等＝随修口径同上）
    pins = {
        "_lane_worker":
            "ff79ad8926b0f891ef214ca320d853d7fd3dcf9cc13866ac890b97616592cc77",  # rev-TASKERR 随修＝臂A 落点票面白纸点名＝7476f929→e9e54acd 滚值随登；rev-WSEQUIV 再随修（TK-OPS-WSEQUIV-20261220-1 载荷④＝本票白纸点名写面＝合成 error 帧补 exception_type 一键＝其余码面零动）＝e9e54acd→f2293d57 滚值随登；rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-20261225-1＝死 lane 清键改按 lane url＝f2293d57→ff79ad89 滚值随登）＝一次改判一钉零二次滚
        "_submit":
            "1745c1478a84b503833d42cc7d401cb3448d5460ae79fcec538345c5b352d8ed",
        "_wait":
            "7370702499e16722ffd20f625bff3cf6ce5698d0ff3d9607cf571cb48febc9aa",
        "_metering_submit_row":
            "4144bf139e7aba910e686b2a2ca23090b6788e5177e6a6957131d75fe8e6cdcd",
        "_metering_close_row":
            # rev-DATA-SEMANTIC-SPLIT 随修（TK-MAINT-DATA-SEMANTIC-SPLIT-
            # 20261225-1＝:1509 gauges 落点注释订正入尾随 `#` 注释段＝函数
            # 体零改＝b840c89b→6e474336 滚值随登；随修口径同上）
            # rev-DATA-DISSOLVE 再随修（TK-STRUCT-DATA-DISSOLVE-20261230-1＝
            # :1586-1588 同一段头注释「data/ 本机专属支持数据」表述滚仓根
            # 落点（尾随 `#` 注释段随 _vq_abody 选段入本枚＝函数体零改＝
            # _gauges_path() 落点字面只删 data/ 一级）＝载荷后现值现算滚更
            # ＝6e474336→6609d6c1 滚值随登＝随修口径同上）
            "6609d6c1577dfc2725bf667fd9e2ae5fe2725540735bad4c11eb59d48e9ed09b",
        "_run_h3_three_leg":
            # rev-BRIDGECID 再随修（TK-DEF-BRIDGECID-20261220-1 载荷①＝本票
            # 白纸点名写面（票 §随修7＝G-V4 钉）＝T/D/V 三提交点 cid 实参
            # 换 _submit_cid＝911208213e7e→f34ba638fb5b（与 t16 G-K6／
            # t24 G-L6／t26 G-D6 同笔收敛＝一次改判一钉零二次滚）；
            # 其余七枚零触恒等＝随修口径同上）
            # rev-RAMADMISSION 随修（TK-MAINT-RAMADMISSION-CALIBRATION-
            # 20261224-1＝T/D/V 挂点换 _pre_submit_calibrate＝
            # 685d0ec4→26767ee0 滚值随登＝与 t16/t24/t26 同笔收敛）
            # rev-RESIDENT-ADMISSION 随修（TK-MAINT-RESIDENT-ADMISSION-
            # 20261225-1＝T/V 补挂 _hot_register 一行＝26767ee0→115caac6
            # 滚值随登＝与 G-L6/G-D6/G-V4 同笔收敛）
            "115caac6c07c0f21d1f2411bdc65d35d45950971a6ca2669fbdc4773b92f69c1",
        "_ab_bridge_paths":
            "1099936ccf33494716a372ce92c8e509a47ad67e7d60005b3bed16a54b81953d",
        "h_queue":
            "541c1e9f29a695bda41989a55d0524e66fb0cb6d59816765aaec36aa594727d6",
        "h_gateway_status":
            # rev-EXPWIDE 随修（TK-OPS-EXPWIDE-20261220-1 载荷②＝本票白纸点名
            # 写面＝外露臂行加 engine 一键（guard_entries[].model 对表直读＋
            # name_model 并行字典＝零端口字面）＝其余八枚零触恒等＝随修口径
            # 同上＝本册 _vq_abody 载荷后现算滚更＝3b8b7a481d53→b7fd4099aa65
            # rev-GWFACADE 再随修（TK-UNIGW-GWFACADE-20261220-1 增补射程口径二
            # ＝ADR §十-3″ 白纸点名写面＝外露臂 prows 构造后挂 gpu 对象腿
            # （url_by_port 对表＝_managed_hosts 现读零端口字面＋_sysstat_gpu_
            # snapshot 逐宿主 TTL 窗调用位＝其余码面零动）＝本册 _vq_abody
            # 载荷后现算滚更＝b7fd4099aa65→a560343cda2c（施工窗现算值）＝
            # 其余八枚零触恒等＝随修口径同上）
            # rev-MON-PLUGCARD-PORTWORD 再随修（TK-MON-PLUGCARD-PORTWORD-
            # 20261223-1＝本票白纸点名写面＝payload 段增两枚顶层键 inflight
            # 别名键＋port_display 实例端口字符串键（per_host vport 升序直出
            # ＝零端口字面入码）＝其余七枚零触恒等＝随修口径同上＝本册
            # _vq_abody 载荷后现算滚更＝a560343cda2c→238f756b765b）
            # rev-SYMCARDS 再随修（TK-MON-PLUGCARD-SYMCARDS-20261223-1
            # §②-4＝本票白纸点名写面＝payload 段邻域增逐对象六键
            # dit/te/vae_port＋dit/te/vae_flight（角色对表映射入插件码面
            # ＝主理人裁 C-3）＝其余七枚零触恒等＝随修口径同上＝本册
            # _vq_abody 载荷后现算滚更＝238f756b765b→360993d25f1f）
            "360993d25f1f12026cd84994c1c65fa34e915f62b4009f007a5761349384ec97",
    }
    bad = []
    for name, want in sorted(pins.items()):
        got = _hl.sha256(_vq_abody(lines_gw, name).encode("utf-8")).hexdigest()
        if got != want:
            bad.append("%s got=%s" % (name, got[:12]))
    rec("G-V4 本体禁动哈希恒等 x%d (_lane_worker 整函数钉 19ffb017 升格＋_submit/_wait/计量两腿/H3/桥面＋h_queue/h_gateway_status 零变)" % len(pins),
        not bad, "bad=%s" % (bad or "-"))

    # 新函数 _named_close_stub 新钉＝ANCHOR bafd29a 处不存在＝施工轮现算
    # 自钉入册（诚实申报沿 O-4「开工轮现值现算先落者为准」句式＝防后续漂）
    got = _hl.sha256(_vq_abody(lines_gw, "_named_close_stub")
                     .encode("utf-8")).hexdigest()
    rec("G-V4 new-pin _named_close_stub body sha256 施工轮现算自钉入册 (诚实申报＝ANCHOR 不存在＝防后续票漂沿 O-4 句式)",
        got == "b5f7f80049834d060e3f2c44ca8a2c302129592ba086ede8eca7768acf6b8390",
        "got=%s" % got[:12])

    # VA-1 四枚 async-aware 钉（QA 票前复核观察 VA-1＝h_prompt/h_generate/
    # h_interrupt/_deliver＝_body 形制对 async def 零匹配＝本四枚改
    # _vq_abody async-aware 选段形制随登＝架构席 O 系登记对位；h_generate
    # 实码具名＝_registry_h_generate（REGCONSUME 落码具名＝架构席「H3 命名
    # 漂移」同款＝如实对钉在册注记）＝ANCHOR 现算值入册＝本票写面零触直证）
    va1 = {
        "h_prompt":
            # rev-SPLITSWITCH-REVERSAL 随修（TK-MAINT-SPLITSWITCH-SEMANTIC-
            # REVERSAL-20261224-1＝消费腿 `if _split_switch_face():`→`if not
            # _split_switch_face():`＋双模注释滚正＝本选段含条件行与注释块＝
            # 合法改码随登；其余三枚零动＝4672c143→d4776da0 滚值随登）
            # rev-REGISTRY-HASH-CONTENT-SYNC 随修（TK-FEAT-REGISTRY-HASH-
            # CONTENT-SYNC-20261229-1 S-7＝intake refused 打印补 detail 摘要
            # 唯一 diff 行＝合法改码随登；d4776da0→dd25ee4e 滚值施工轮现算）
            "dd25ee4e0645d80c1b34721d023673b4a89f8b96d22266bdc9a9d01e55092e9b",
        "_registry_h_generate":
            # rev-REGISTRY-HASH-CONTENT-SYNC 随修（TK-FEAT-REGISTRY-HASH-
            # CONTENT-SYNC-20261229-1 S-7＝hit is None 分支复用 _registry_
            # 403_body 同一完整码表映射（禁两路分叉）＝合法改码随登；
            # 0c3f59fe→b9351a3e 滚值施工轮现算）
            "b9351a3e39999dc8f1ab85fe568f9ad7d44a8212f7df8e48cf370386e2dbb7b3",
        "h_interrupt":
            # rev-HFREE-VURL 随修（TK-MAINT-HFREE-VURL-20261224-1 §②-1/2-2
            # ＝h_interrupt 广播循环 `(D_URL, T_URL)`→`(D_URL, T_URL, V_URL)`
            # V_URL 末尾追加·其余字节恒等＝本选段唯一 diff 行＝合法改码
            # 随登；h_free 同改但 VA-1 四枚不含 h_free 钉＝本钉只滚
            # h_interrupt 一枚；1968875b→856b3a10 滚值施工轮现算）
            "856b3a10d5c1edb4bebab83596d5e77a91816b492110a27ca5e649e2e4714acb",
        "_deliver":
            # rev-WSEQUIV 随修（TK-OPS-WSEQUIV-20261220-1 载荷⑤ E5＝ADR
            # §一-2 白纸点名注释面＝k_table 零消费者注记滚正＝本选段形制
            # 含 def 后至下一顶格非注释行＝紧随 _deliver 的 lane pool 节头
            # 注释块在选段内＝该注释块随 E5 滚正＝合法改码随登；_deliver
            # 本体行制 diff 面零改直证（git diff 无本函数 hunk）＝
            # 9f0526e7→45c9de58 滚值随登＝一次改判一钉零二次滚）
            "45c9de588477e81920ae461fe282896ed088eab20019b8c7514411cf3a628752",
    }
    bad = []
    for name, want in sorted(va1.items()):
        got = _hl.sha256(_vq_abody(lines_gw, name).encode("utf-8")).hexdigest()
        if got != want:
            bad.append("%s got=%s" % (name, got[:12]))
    rec("VA-1 四枚本体零改 async-aware 钉 x4 (h_prompt/_registry_h_generate(h_generate 实码具名随登)/h_interrupt/_deliver＝选段形制 async-aware 随登注记)",
        not bad, "bad=%s" % (bad or "-"))

    # 三载体在册钉族零回改点名（t20 G-L6 十五枚＋t26 G-D6 全族＝本格不
    # 重跑＝以两格在场读数绿直证＝tsplit 在册钉族零回改）
    # 拆册适配：G-L6/G-D6 在 cache_families 册；byname 合并本册 RESULTS
    # 与 cache_families 子进程证据（判据口径不变）。
    byname = {r[0]: r[1] for r in RESULTS}
    byname.update(_sibling_grid_results("selftest_cache_families.py"))
    fam_ok = all(byname.get(k) for k in byname
                 if k.startswith(("G-L6", "G-D6")))
    rec("G-V4-b 三载体在册钉族零回改 (G-L6/G-D6 在场读数全绿＝tsplit/cond/reflatent/ditout 腿族恒等沿册)",
        fam_ok and any(k.startswith("G-L6") for k in byname)
        and any(k.startswith("G-D6") for k in byname),
        "fam=%s" % [k for k in byname if k.startswith(("G-L6", "G-D6"))])

    # ---- G-V3 零 GPU 零活体格＝V 系新臂代码面 grep ----
    vsrc = open(os.path.abspath(__file__), encoding="utf-8-sig").read()
    i0 = vsrc.index("def t27_visquery_face():")
    i1 = vsrc.index("def main():")
    seg = vsrc[i0:i1] + vsrc[vsrc.index("def _vq_abody("):i0]
    greps = {tok: seg.count(tok) for tok in
             ("urllib", "OPENER", "ClientSession")}
    rec("G-V3 V 系新臂代码面 grep urllib/OPENER/ClientSession 零命中 (进程内 import 直调＋内存夹具＝零端口零线程零实例进程)",
        not any(greps.values()), "greps=%s" % greps)
    keylits = [t for t in ("api_key", "apikey", "Bearer", "x-api-key: ")
               if t in seg]
    import re as _re_vq
    m_kr = _re_vq.search(r'key_raw = "([^"]+)"', seg)
    rec("G-V3-b 夹具全程零 key 明文 (夹具 key＝具名 fixture 字面走 _keyauth.fp_of 台账形制沿 T1 先例＝真 key 形态/secret 字面零命中)",
        not keylits and bool(m_kr) and "fixture" in m_kr.group(1),
        "hits=%s key_raw=%r" % (keylits, m_kr.group(1) if m_kr else None))

    # ---- G-V8 话术红线格（代码面＋票面链上工件）----
    ban = [w for w in ("A 侧已修", "A 侧必然", "SILENT900 已解")
           if w in src_gw]
    rec("G-V8-a 话术三禁语代码面零命中 (A 侧已修/A 侧必然/SILENT900 已解)",
        not ban, "hits=%s" % ban)
    rec("G-V8-b 「不承诺 A 侧行为」口径行在位直证 (_named_close_stub 具名 docstring 文本腿点名)",
        "不承诺 A 侧行为" in _vq_abody(lines_gw, "_named_close_stub"),
        "")
    # V 系闭集两枚面值在位＋第三枚作废不回归
    rec("G-V8-c 臂名闭集两枚面值在位＋wait_timeout 字面零回归 (代码面具名闭集自钉)",
        '"submit_rejected"' in src_gw and '"execution_error"' in src_gw
        and '"wait_timeout"' not in src_gw,
        "sr=%s ee=%s wt=%s" % ('"submit_rejected"' in src_gw,
                               '"execution_error"' in src_gw,
                               '"wait_timeout"' in src_gw))


def main():
    print("split_static guard (split of termdom rename guard TK-UNIGW-TERMDOM-20261215-1 blade-1, py=%s)" % sys.version.split()[0])
    t11_tsplit_static()
    t12_condseg_unsavable()
    t27_visquery_face()
    t28_visquery_static()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

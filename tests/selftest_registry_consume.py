#!/usr/bin/env python3
r"""TK-UNIGW-REGCONSUME-20261217-1 新套守卫册：注册表直消费（R1–R6＋静态钉）.

判据真源＝票 §②-4 格子白纸（R1 守卫读热改／R2 渲染腿语义绑定／R3 aliases
原样解析＋词汇逐字节透传／R4 册外名拒放具名／R5 registry_path_unset 具名拒／
R6 合并语义钉＝W-1 对表值随码锁）＋§③ 验收（AC-4 零翻译 grep 臂随册）。

形制＝in-process 免真机（沿 switchctrl/termdom 先例＝start_runtime＋
handle_request＝middlewares 全在岗；GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT/
申报件全指系统 temp＝零仓内落盘；注册表夹具＝temp 内自造 models.yaml∪
models.local.yaml∪workflows/∪device_weights.yaml＝对 RoundAbout 真仓零触
＝上游只读零写白纸）。申报夹具＝真件副本改 registry_paths 指向 temp 夹具
（沿 EXPWLIST 夹具自造先例）＝码面零路径字面律不破（路径值全在夹具申报面）。

执行腿桩计（run_split/run_passthrough＝switchctrl S4 先例）＝零真宿主提交。
解释器口径＝基座 anaconda（aiohttp/yaml 在岗）＝邻面同口径。exit≠0 即红。
"""
import copy
import io
import json
import os
import sys
import contextlib
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="registry_consume_")

# 夹具注册表目录＝temp 内自造（＝base_dir 对表＝models.yaml 同目录语义）
REG = os.path.join(TMP, "roundabout_fixture")
os.makedirs(os.path.join(REG, "workflows"))

FIX_PROFILE = os.path.join(TMP, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101", "services": ["D"],
             "slots": 1, "watch": {"script": "start_comfyui.bat",
                                   "cwd": "C://fixture"}},
        ],
        "gpus": [], "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "fixture",
    }, f)

# ---- 注册表夹具（R2/R6 语义面） ------------------------------------------------
TPL_IMG = {
    "1": {"class_type": "CheckpointLoaderSimple",
          "inputs": {"ckpt_name": "FIXT_base.safetensors"}},
    "2": {"class_type": "CLIPTextEncode",
          "inputs": {"text": "template default", "clip": ["1", 1]}},
    "3": {"class_type": "EmptyLatentImage",
          "inputs": {"width": 512, "height": 512, "batch_size": 1}},
    "4": {"class_type": "KSampler",
          "inputs": {"seed": 0, "steps": 2, "cfg": 1.0,
                     "sampler_name": "euler", "scheduler": "normal",
                     "denoise": 1.0, "model": ["1", 0], "positive": ["2", 0],
                     "negative": ["2", 0], "latent_image": ["3", 0]}},
    "5": {"class_type": "SaveImage",
          "inputs": {"images": ["4", 0], "filename_prefix": "fxt"}},
}
TPL_VID = {
    "1": {"class_type": "UNETLoader",
          "inputs": {"unet_name": "FIXT_vid.safetensors"}},
    "9": {"class_type": "SaveImage", "inputs": {"images": ["1", 0]}},
}
with open(os.path.join(REG, "workflows", "fxt_img.json"), "w",
          encoding="utf-8") as f:
    json.dump(TPL_IMG, f)
with open(os.path.join(REG, "workflows", "fxt_vid.json"), "w",
          encoding="utf-8") as f:
    json.dump(TPL_VID, f)
# device_weights 覆盖夹具（W-1 `_load_device_overrides` 形制＝按工作流名换枚）
with open(os.path.join(REG, "device_weights.yaml"), "w", encoding="utf-8") as f:
    f.write("overrides:\n"
            "  - workflow: fxt_img.json\n"
            "    node: \"1\"\n"
            "    set: {ckpt_name: \"FIXT_overridden.safetensors\"}\n")

MODELS_YAML = """\
defaults:
  params:
    steps: 8
  vram_tiers:
    - {min_gb: 20, steps: 12}
    - {min_gb: 70, steps: 20}
models:
  fxt-img:
    workflow: fxt_img.json
    mode: image
    capabilities: ["text-to-image"]
    aliases: ["FXT Image", "\\u30D5\\u30A3\\u30AF\\u30B9", "fxt%IMG%"]
    bindings:
      prompt: "2.inputs.text"
      seed: "4.inputs.seed"
      width: "3.inputs.width"
    params:
      prompt: {bind: "2.inputs.text", default: "hello"}
      steps: {bind: "4.inputs.steps"}
    defaults:
      width: 256
  fxt-vid:
    workflow: fxt_vid.json
    mode: video
    capabilities: ["text-to-video"]
  fxt-adapt:
    workflow: fxt_img.json
    mode: image
    vram_adaptive: true
    params:
      steps: {bind: "4.inputs.steps"}
  fxt-ref:
    workflow: fxt_img.json
    mode: image
    references:
      images: ["L1"]
      slots: {"L1": "images.image_1"}
  fxt-ref-agg:
    workflow: fxt_img.json
    mode: image
    references:
      aggregator: "474"
      images: ["L1", "L2"]
      image_keys: ["images.image_1", "images.image_2"]
  fxt-ref-empty:
    workflow: fxt_img.json
    mode: image
    references: {}
  fxt-ref-vac:
    workflow: fxt_vid.json
    mode: video
    references:
      videos: ["V1"]
      audios: []
"""

FIX_DECL = os.path.join(TMP, "gateway_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))


def _write_decl_registry(present=True):
    """申报夹具＝真件副本＋registry_paths 指 temp（present=False＝整节缺位＝R5）."""
    d = json.loads(json.dumps(_decl_live))
    if present:
        d["registry_paths"] = {"instances": [
            {"name": "fxt-A",
             "models": os.path.join(REG, "models.yaml"),
             "vram_gb": 24.0},
        ]}
    else:
        d.pop("registry_paths", None)
    with open(FIX_DECL, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    time.sleep(0.01)


def _write_models(base=MODELS_YAML, local=None):
    with open(os.path.join(REG, "models.yaml"), "w", encoding="utf-8") as f:
        f.write(base)
    lp = os.path.join(REG, "models.local.yaml")
    if local is None:
        if os.path.isfile(lp):
            os.remove(lp)
    else:
        with open(lp, "w", encoding="utf-8") as f:
            f.write(local)
    time.sleep(0.01)   # mtime_ns 分辨窗（守卫一拍语义＝改后必新读）


def _restore_std_fixture():
    """臂内坏面/改面夹具随臂清面＝恢复标准注册表＋invalidate 换绑（邻臂零染）."""
    _write_models()
    rf.invalidate()


os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP
_write_decl_registry(True)
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
_write_models()

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import split_gateway as cg               # noqa: E402
import registry_face as rf               # noqa: E402
import plugin_declaration as pdecl       # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _error_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None


# ------------------------------------------------ R1 守卫读热改＋last-good 坏形
def r1_guard_hot_reload():
    rf.invalidate()
    g0, st0, w0 = rf.registry_load()
    names0 = set(st0["instances"]["fxt-A"]["entries"]) if st0 else set()
    rec("R1a baseline load green (entries from fixture registry)",
        st0 is not None and w0 is None and {"fxt-img", "fxt-vid"} <= names0,
        "why=%r names=%s" % (w0, sorted(names0)[:6]))

    # 增名＝local 追加 → 下一守卫拍回显（零重启零 invalidate＝AC-2 机制面）
    _write_models(local="models:\n  fxt-new:\n    workflow: fxt_img.json\n")
    t0 = time.time()
    _g1, st1, _w1 = rf.registry_load()
    dt = time.time() - t0
    names1 = set(st1["instances"]["fxt-A"]["entries"]) if st1 else set()
    rec("R1b hot add name -> next guard read shows it (<5s zero restart)",
        "fxt-new" in names1 and dt < 5.0, "dt=%.3fs names=%s" % (dt, len(names1)))

    # 摘名/改名＝local 换名 → 旧名拒放（resolve 缺位）新名在场
    _write_models(local="models:\n  fxt-new2:\n    workflow: fxt_img.json\n")
    hit_old = rf.resolve_entry("fxt-new")
    hit_new = rf.resolve_entry("fxt-new2")
    rec("R1c hot rename -> old name absent, new name resolvable (same guard tick)",
        hit_old is not None and len(hit_old) == 2 and len(hit_new) == 6,
        "old=%r new=%r" % (hit_old[:1], hit_new[:3] if hit_new else None))

    # 坏形（aliases 非数组）＝具名拒＋last-good 保上一份合法面
    _write_models(local="models:\n  fxt-bad:\n    workflow: fxt_img.json\n"
                        "    aliases: not-a-list\n")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        _g2, st2, w2 = rf.registry_load()
    hit_after = rf.resolve_entry("fxt-img")
    rec("R1d bad-shape entry -> named reject + last-good kept (good face not lost)",
        st2 is not None and w2 is not None and "last-good" in w2
        and "aliases" in w2 and len(hit_after) == 6,
        "why=%r" % (w2 or "")[:160])
    _restore_std_fixture()   # 坏面夹具只在本臂在场＝随臂清面（邻面零染）

    # 申报缺位＝具名 registry_path_unset（禁猜路径＝零兜底）
    prev_path = pdecl.DECLARATION_PATH
    try:
        _write_decl_registry(present=False)
        rf.invalidate()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            _g3, st3, w3 = rf.registry_load()
        rec("R1e registry_paths absent -> registry_path_unset named (no guessed path)",
            st3 is None and w3 == "registry_path_unset",
            "st=%r why=%r" % (st3, w3))
    finally:
        _write_decl_registry(True)
        pdecl.DECLARATION_PATH = prev_path
        rf.invalidate()


# ------------------------------------------------------ R2 渲染腿语义绑定
def r2_render_leg():
    rf.invalidate()
    hit = rf.resolve_entry("fxt-img")
    if len(hit) != 6:
        rec("R2a resolve fxt-img", False, "hit=%r" % (hit,))
        return
    inst, base, reg_name, entry, shared, vram_gb = hit
    tpl = rf.template_for(base, entry["workflow"])
    rec("R2a device_weights override applied (node 1 ckpt rolled)",
        tpl["1"]["inputs"]["ckpt_name"] == "FIXT_overridden.safetensors",
        "got=%r" % tpl["1"]["inputs"].get("ckpt_name"))
    bindings = rf.normalize_bindings(entry)
    defaults = rf.effective_defaults(entry, shared, vram_gb)
    wf = rf.build_graph(tpl, bindings, defaults,
                        {"prompt": "hello world", "seed": 123, "width": 320})
    rec("R2b bindings inject values at node paths (prompt/seed/width)",
        wf["2"]["inputs"]["text"] == "hello world"
        and wf["4"]["inputs"]["seed"] == 123
        and wf["3"]["inputs"]["width"] == 320,
        "2.text=%r 4.seed=%r 3.w=%r" % (wf["2"]["inputs"].get("text"),
                                        wf["4"]["inputs"].get("seed"),
                                        wf["3"]["inputs"].get("width")))
    rec("R2c defaults four-layer fill (shared steps=8 via params bind; "
        "entry defaults width=256 when value absent)",
        wf["4"]["inputs"]["steps"] == 8,
        "4.steps=%r defaults=%r" % (wf["4"]["inputs"].get("steps"), defaults))
    wf2 = rf.build_graph(rf.template_for(base, entry["workflow"]),
                         bindings, defaults, {"prompt": "only prompt"})
    rec("R2d absent value -> entry defaults wins at bound path",
        wf2["3"]["inputs"]["width"] == 256,
        "3.w=%r" % wf2["3"]["inputs"].get("width"))
    rec("R2e template cache zero-pollution (override runs idempotent)",
        rf.template_for(base, entry["workflow"])["1"]["inputs"]["ckpt_name"]
        == "FIXT_overridden.safetensors"
        and TPL_IMG["1"]["inputs"]["ckpt_name"] == "FIXT_base.safetensors",
        "source template untouched")
    # vram 档位臂（select_tier 0.6 容差对表值＋申报面 vram_gb 取数）
    tiers = shared.get("vram_tiers")
    rec("R2f tier select parity (24.0GB->min20 row / 71.7GB->min70 row / tol 0.6)",
        rf.select_tier(24.0, tiers) == {"steps": 12}
        and rf.select_tier(71.7, tiers) == {"steps": 20}
        and rf.select_tier(19.0, tiers) == {}
        and rf._TIER_TOLERANCE_GB == 0.6,
        "24=%r 71=%r 19=%r" % (rf.select_tier(24.0, tiers),
                               rf.select_tier(71.7, tiers),
                               rf.select_tier(19.0, tiers)))
    hitA = rf.resolve_entry("fxt-adapt")
    if len(hitA) == 6:
        _i, b2, _n, e2, sh2, vg2 = hitA
        d2 = rf.effective_defaults(e2, sh2, vg2)
        rec("R2g vram_adaptive entry picks tier via declared vram_gb (24.0->12)",
            vg2 == 24.0 and d2.get("steps") == 12, "vram=%r steps=%r"
            % (vg2, d2.get("steps")))
    else:
        rec("R2g vram_adaptive entry resolves", False, "hit=%r" % (hitA,))


# ------ R2h 注入失败消费侧具名归因腿（TK-OPS-SETPATH-DEF-20261219-1 §②-4）
# G-1 缺键夹具直证（两型＝末跳缺键／中间段非容器）＋G-2 现路成功注入字节对等
# 改前＋G-5 同坏面 stamp ≤1 行；现格 R2a-g 零回改＝只增不减律。
# 参照实现＝本地内联 pre-change 语义循环（逐键调 rf.set_path·返回值零读）＝
# 与改前 build_graph 本体逐语句等形＝零复制码面（判据＝注入结果面字节级零变）。
def r2h_inject_attribution():
    rf.invalidate()
    hit = rf.resolve_entry("fxt-img")
    if len(hit) != 6:
        rec("R2h0 resolve fxt-img (attribution face fixture)", False,
            "hit=%r" % (hit,))
        return
    _inst, base, _reg, entry, shared, vg = hit
    tpl = rf.template_for(base, entry["workflow"])
    good = rf.normalize_bindings(entry)
    defaults = rf.effective_defaults(entry, shared, vg)
    vals = {"prompt": "attribution face", "seed": 7, "width": 64}

    def _pre_change_render(t, b, d, v):
        wf = copy.deepcopy(t)
        eff = {k: x for k, x in (d or {}).items() if k in (b or {})}
        eff.update(v or {})
        for k, x in eff.items():
            if x is None:
                continue
            for p in (b or {}).get(k, []):
                rf.set_path(wf, p, x)        # 改前形制＝返回值零读
        return wf

    def _bytes(g):
        return json.dumps(g, sort_keys=True, ensure_ascii=False).encode("utf-8")

    # G-2 现路成功注入＝输出逐字节对等改前＋归因行零出（无误报归因）
    rf._INJECT_REJECT_STAMP.clear()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        new_ok = rf.build_graph(tpl, good, defaults, vals)
    ref_ok = _pre_change_render(tpl, good, defaults, vals)
    rec("R2h1 success path rendered graph byte-identical to pre-change "
        "semantics (G-2 injection result face zero-change)",
        _bytes(new_ok) == _bytes(ref_ok),
        "new=%d ref=%d bytes" % (len(_bytes(new_ok)), len(_bytes(ref_ok))))
    rec("R2h2 success path emits zero attribution line (no false attribution)",
        "failed to inject" not in buf.getvalue(),
        "stdout=%r" % buf.getvalue()[:160])

    # G-1 缺键夹具两型：末跳缺键（2.inputs.text_typo）／中间段非容器
    # （3.inputs.width 值＝int 非 dict/list）；defaults 传空＝effective 只含
    # 坏面键＝图应逐字节等未注入模板（缺注入＝零改写图）
    bindings_bad = {
        "prompt": ["2.inputs.text_typo"],
        "steps": ["3.inputs.width.batch_size"],
    }
    vals_bad = {"prompt": "bad face", "steps": 5}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        wf_bad = rf.build_graph(tpl, bindings_bad, {}, vals_bad)
    out1 = buf.getvalue()
    lines1 = [l for l in out1.splitlines() if "failed to inject" in l]
    rec("R2h3 bad bindings (last-hop absent key + non-container mid-hop) -> "
        "named attribution line(s) capturable, face carries key+path (G-1)",
        len(lines1) == 2
        and any("'prompt'" in l and "2.inputs.text_typo" in l for l in lines1)
        and any("'steps'" in l and "3.inputs.width.batch_size" in l
                for l in lines1),
        "lines=%r" % lines1)
    rec("R2h4 injection-fail face leaves graph byte-identical to untouched "
        "template copy (never raise/never fallback/never rewrite)",
        _bytes(wf_bad) == _bytes(copy.deepcopy(tpl))
        and wf_bad["3"]["inputs"]["width"] == 512,
        "graph=%r" % json.dumps(wf_bad)[:160])

    # G-5 stamp dedupe＝同坏面重复渲染 ≤1 行；换坏面（新路径）另归因一枚
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for _ in range(3):
            rf.build_graph(tpl, bindings_bad, {}, vals_bad)
    lines2 = [l for l in buf.getvalue().splitlines() if "failed to inject" in l]
    rec("R2h5 same bad face x3 -> attribution zero extra lines (stamp "
        "print-once <=1 per (path,key), G-5)", not lines2,
        "extra=%r" % lines2)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rf.build_graph(tpl, {"prompt": ["4.inputs.seed_typo"]}, {},
                       {"prompt": "other bad face"})
    lines3 = [l for l in buf.getvalue().splitlines() if "failed to inject" in l]
    rec("R2h6 distinct bad face (new path) -> attribution still fires once "
        "(stamp keyed by (path,key) not global mute)",
        len(lines3) == 1 and "4.inputs.seed_typo" in lines3[0],
        "lines=%r" % lines3)
    rf._INJECT_REJECT_STAMP.clear()   # 臂内坏面夹具随臂清面（邻臂零染）


# ------------------------------------------------ R3 aliases 原样＋逐字节透传
def r3_vocab_passthrough():
    rf.invalidate()
    alias_tricky = "fxt%IMG%"
    hit = rf.resolve_entry(alias_tricky)
    rec("R3a alias resolves to registered name verbatim (no mapping layer)",
        len(hit) == 6 and hit[2] == "fxt-img",
        "hit=%r" % (hit[2:3] if len(hit) == 6 else hit,))
    rows = rf and cg._registry_rows()
    row = next((r for r in (rows or []) if r["name"] == "fxt-img"), None)
    raw_aliases_bytes = json.dumps(
        ["FXT Image", "\u30D5\u30A3\u30AF\u30B9", "fxt%IMG%"],
        ensure_ascii=False).encode("utf-8")
    got_bytes = json.dumps((row or {}).get("aliases"),
                           ensure_ascii=False).encode("utf-8")
    rec("R3b query-face rows echo aliases byte-identical (AC-4 zero-translation)",
        got_bytes == raw_aliases_bytes,
        "want=%r got=%r" % (raw_aliases_bytes, got_bytes))
    rec("R3c capabilities echo verbatim + row key shape (name/instance/mode/"
        "capabilities/aliases)",
        row is not None and row["capabilities"] == ["text-to-image"]
        and set(row) == {"name", "instance", "mode", "capabilities", "aliases"},
        "row=%r" % row)


# --------------------------------------- R4/R5 提交面具名拒＋正路（runtime 面）
def r4_r5_runtime():
    key_raw = "regconsume-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "gateway_keys.json"), "w", encoding="utf-8") as f:
        json.dump({fp: "regconsume-fixture"}, f)

    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    stubbed = {"split": 0, "pass": 0}

    def stub_split(job, lane=None):
        stubbed["split"] += 1

    def stub_pass(job):
        stubbed["pass"] += 1

    cg.run_split = stub_split
    cg.run_passthrough = stub_pass
    handle = cg.start_runtime(cfg={})
    try:
        def call(method, path, headers=None, body=b""):
            return cg.handle_request({
                "method": method, "path": path,
                "headers": headers if headers is not None
                else {"x-api-key": key_raw},
                "body": body})

        # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1 滚新）＝插件闸退役后进程内
        # 零闸语义：无 key POST /comfy/generate 不再 401＝直通 handler＝注册
        # 名在册但申报 registry_paths 夹具面在场（R4 窗＝_write_decl_registry
        # (True)）＝准入链具名判定＝200 受理（无 key 与带 key 同径＝鉴权归
        # 内核闸统一承载）。
        r_nokey = call("POST", "/comfy/generate", headers={},
                       body=json.dumps({"model": "fxt-img",
                                        "params": {"prompt": "nokey",
                                                   "seed": 11}}).encode("utf-8"))
        rec("R4a no-key POST /comfy/generate direct-through (rev-KEYGATE): "
            "200 accepted via admission chain, zero 401",
            r_nokey.get("status") == 200
            and r_nokey.get("status") != 401
            and bool((_error_of(r_nokey) or {}).get("prompt_id")),
            "status=%s" % r_nokey.get("status"))

        # 体闭集臂＝400 bad_generate_body（shape_error 族）
        bads = (("empty", b""), ("notjson", b"{"),
                ("no-model", b'{"params": {}}'),
                ("params-not-map", b'{"model": "fxt-img", "params": [1]}'))
        allok, seen = True, []
        for tag, bb in bads:
            rb = call("POST", "/comfy/generate", body=bb)
            eb = (_error_of(rb) or {}).get("error") or {}
            ok = (rb.get("status") == 400
                  and eb.get("code") == "bad_generate_body"
                  and eb.get("type") == "shape_error")
            allok = allok and ok
            seen.append("%s=%s" % (tag, rb.get("status")))
        rec("R4b bad bodies x4 -> 400 named bad_generate_body (shape_error family)",
            allok, "seen=%s" % seen)

        # 册外名＝403 not_in_registry（AC-8 面值具名码）
        rn = call("POST", "/comfy/generate",
                  body=b'{"model": "definitely-not-registered"}')
        en = (_error_of(rn) or {}).get("error") or {}
        rec("R4c off-registry name -> 403 named not_in_registry (AC-8 face value)",
            rn.get("status") == 403 and en.get("code") == "not_in_registry",
            "status=%s body=%r" % (rn.get("status"), en))

        # 正路＝别名提交 → 200 prompt_id＋job 注册名维度＋计量行 reg_name 键
        rf.invalidate()
        rq = call("POST", "/comfy/generate",
                  body=json.dumps({"model": "FXT Image",
                                   "params": {"prompt": "unit", "seed": 7}})
                  .encode("utf-8"))
        jq = _error_of(rq) or {}
        pid = jq.get("prompt_id")
        job = cg.JOBS.get(pid) if pid else None
        rec("R4d alias submit -> 200 prompt_id + job.reg_name dimension",
            rq.get("status") == 200 and bool(pid) and job is not None
            and getattr(job, "reg_name", None) == "fxt-img",
            "status=%s body=%r reg=%r" % (rq.get("status"), jq,
                                          getattr(job, "reg_name", None)))
        meter = os.path.join(TMP, "facade_task_metering.jsonl")
        mrows = []
        if os.path.isfile(meter):
            with open(meter, encoding="utf-8") as f:
                mrows = [json.loads(x) for x in f if x.strip()]
        sub = [r for r in mrows if r.get("prompt_id") == pid
               and r.get("leg") == "submit"]
        rec("R4e metering submit row carries reg_name key (family vocab zero-change)",
            len(sub) == 1 and sub[0].get("reg_name") == "fxt-img",
            "sub=%r" % sub)

        # 在册模下＝族册观察臂账行与注册面拒行分立（观察拍不入拒）
        pe = os.path.join(TMP, "facade_profile_events.jsonl")
        events = []
        if os.path.isfile(pe):
            with open(pe, encoding="utf-8") as f:
                events = [json.loads(x) for x in f if x.strip()]
        obs = [e for e in events
               if str(e.get("event", "")).startswith("observe_family_book")]
        rec("R4f family book demoted to observation face (observe rows, not refusals)",
            any(e.get("event") == "observe_family_book" for e in obs)
            and not any(e.get("event") == "submit_reject_weights" for e in events),
            "obs=%d reject-rows=%d" % (
                len(obs), sum(1 for e in events
                              if e.get("event") == "submit_reject_weights")))

        # R5 运行面＝申报缺位 → 403 registry_path_unset＋查询面整键缺位
        prev_path = pdecl.DECLARATION_PATH
        try:
            _write_decl_registry(present=False)
            pdecl.DECLARATION_PATH = FIX_DECL  # 同一夹具路径（内容已去节）
            rf.invalidate()
            pdecl._LAST_GOOD = None
            pdecl._DRIFT_STAMP = None
            cg._REG_FACE = None
            rp = call("POST", "/comfy/generate", body=b'{"model": "fxt-img"}')
            ep = (_error_of(rp) or {}).get("error") or {}
            rec("R5a unset registry_paths -> submit 403 registry_path_unset",
                rp.get("status") == 403
                and ep.get("code") == "registry_path_unset",
                "status=%s body=%r" % (rp.get("status"), ep))
            rpo = call("GET", "/comfy/ports")
            jpo = _error_of(rpo) or {}
            rec("R5b unset -> query face drops whole registry key (缺位不猜)",
                rpo.get("status") == 200 and "registry" not in jpo,
                "keys=%s" % sorted(jpo.keys()))
            # 回装＝申报回指夹具 → 下一守卫拍恢复（热改零重启＝AC-2 查询面臂）
            _write_decl_registry(True)
            rf.invalidate()
            pdecl._LAST_GOOD = None
            cg._REG_FACE = None
            t0 = time.time()
            rpo2 = call("GET", "/comfy/ports")
            jpo2 = _error_of(rpo2) or {}
            rrg = jpo2.get("registry") or []
            names_back = {r["name"] for r in rrg}
            rec("R5c re-declare -> query face restored next guard read (<5s)",
                time.time() - t0 < 5.0 and "fxt-img" in names_back
                and all(set(r) == {"name", "instance", "mode", "capabilities",
                                   "aliases"} for r in rrg),
                "names=%s" % sorted(names_back)[:6])
            rst = call("GET", "/comfy/status")
            jst = _error_of(rst) or {}
            rec("R5d /comfy/status carries same registry rows (single row source)",
                rst.get("status") == 200 and jst.get("registry") == rrg,
                "status=%s same=%s" % (rst.get("status"),
                                       jst.get("registry") == rrg))
        finally:
            pdecl.DECLARATION_PATH = prev_path
            rf.invalidate()
            pdecl._LAST_GOOD = None
            cg._REG_FACE = None
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ------------------------------------------------------ R6 合并语义钉（W-1）
def r6_merge_semantics():
    base = ("defaults:\n  params:\n    steps: 8\nmodels:\n"
            "  fxt-img:\n    workflow: fxt_img.json\n    mode: image\n"
            "    bindings: {prompt: \"2.inputs.text\"}\n"
            "  keep-base:\n    workflow: fxt_vid.json\n")
    local = ("defaults:\n  params:\n    steps: 40\n  extra_local: kept\nmodels:\n"
             "  fxt-img:\n    mode: video\n  fxt-new:\n"
             "    workflow: fxt_img.json\n")
    _write_models(base=base, local=local)
    rf.invalidate()
    _g, st, w = rf.registry_load()
    ents = st["instances"]["fxt-A"]["entries"] if st else {}
    merged = ents.get("fxt-img") or {}
    rec("R6a local new name appends + base-only name kept (models 按名合并)",
        {"fxt-img", "fxt-new", "keep-base"} <= set(ents),
        "names=%s why=%r" % (sorted(ents), w))
    rec("R6b same-name entry shallow merge {**base, **local} "
        "(local 只覆所写键＝bindings/workflow 随基面保留)",
        merged.get("mode") == "video"
        and merged.get("workflow") == "fxt_img.json"
        and merged.get("bindings") == {"prompt": "2.inputs.text"},
        "merged=%r" % merged)
    _g, st2, _w2 = rf.registry_load()
    shared = st2["instances"]["fxt-A"]["shared"] if st2 else {}
    rec("R6c top-level keys shallow override by local (defaults.params local wins)",
        (shared.get("params") or {}).get("steps") == 40
        and shared.get("extra_local") == "kept",
        "shared=%r" % shared)
    # 恢复标准夹具面（本函数居末＝恢复只为邻面零染）
    _restore_std_fixture()


# ------------------------- R8 references 形状闸臂（rev-REFWIRE §②-3·R7 撞名顺延）
def r8_refs_shape_gate():
    """装载面＝references 第十一入闸字段（顶层 dict 闸＝族内不筛）：
    非 dict 坏形＝具名拒＋last-good 保旧；七变体（现读真表细粒度枚举＝
    架构签注记「五型粗粒度标签按现值补齐」）装载放行。"""
    # 七变体＝真表现读（models.yaml∪local 合并面键组合枚举＝2026-12-17 现算）：
    # images+slots／aggregator+image_keys／aggregator+frame_params(image_keys)／
    # aggregator+images+videos+audios／bare images／bare videos／bare audios
    variants = (
        ("rv-slots", "references: {images: [L1], slots: {L1: images.image_1}}"),
        ("rv-agg-ik", "references: {aggregator: \"474\", images: [L1], "
                      "image_keys: [images.image_1]}"),
        ("rv-agg-fp", "references: {aggregator: \"474\", images: [L1], "
                      "image_keys: [images.image_1], frame_params: {count: 2}}"),
        ("rv-multimedia", "references: {aggregator: \"9\", images: [L1], "
                          "videos: [V1], audios: [A1]}"),
        ("rv-bare-images", "references: {images: [L1]}"),
        ("rv-bare-videos", "references: {videos: [V1]}"),
        ("rv-bare-audios", "references: {audios: [A1]}"),
    )
    body = "models:\n" + "".join(
        "  %s:\n    workflow: fxt_img.json\n    %s\n" % (n, ref)
        for n, ref in variants)
    _write_models(local=body)
    rf.invalidate()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        _g, st, w = rf.registry_load()
    names = set(st["instances"]["fxt-A"]["entries"]) if st else set()
    rec("R8a references dict seven fine-grained variants load green "
        "(top-level dict gate = 族内不筛)",
        st is not None and w is None and all(n in names for n, _ in variants),
        "why=%r names=%s" % (w, sorted(names)[:12]))
    _restore_std_fixture()

    # 非 dict 坏形（list/字符串）＝具名拒＋last-good 保旧（十字段闸同款臂照走）
    # 形制沿 R1d＝改面直读不 invalidate（last-good 对象＝上一份合法缓存面）
    rf.registry_load()   # seed good face（坏拍前必有一份合法面＝last-good 对象）
    for tag, bad in (("list", "references: [a, b]"), ("str", "references: nope"),
                     ("int", "references: 7")):
        _write_models(local="models:\n  rv-bad-%s:\n    workflow: fxt_img.json\n"
                            "    %s\n" % (tag, bad))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            _g2, st2, w2 = rf.registry_load()
        hit_after = rf.resolve_entry("fxt-img")
        rec("R8b references non-dict (%s) -> named shape reject + last-good kept"
            % tag,
            st2 is not None and w2 is not None and "last-good" in w2
            and "references" in w2 and len(hit_after) == 6,
            "why=%r" % (w2 or "")[:160])
    _restore_std_fixture()


# --------------------------- R9 拒放臂（rev-REFWIRE §②-3·references_unsupplied）
def r9_refs_reject_face():
    """带参考槽无供给面＝403 references_unsupplied（403 准入族＝受理前拒＝
    零计量提交行）；空段/空族＝零误拒；非参考族条目照常入受理链（误拒＝红）。"""
    key_raw = "refwire-fixture-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "gateway_keys.json"), "w", encoding="utf-8") as f:
        json.dump({fp: "refwire-fixture"}, f)

    orig_sp, orig_pp = cg.run_split, cg.run_passthrough

    def stub_split(job, lane=None):
        pass

    def stub_pass(job):
        pass

    cg.run_split = stub_split
    cg.run_passthrough = stub_pass
    handle = cg.start_runtime(cfg={})
    meter = os.path.join(TMP, "facade_task_metering.jsonl")

    def _submit_rows():
        if not os.path.isfile(meter):
            return []
        with open(meter, encoding="utf-8") as f:
            return [json.loads(x) for x in f if x.strip()
                    and json.loads(x).get("leg") == "submit"]

    try:
        def call(method, path, body=b""):
            return cg.handle_request({
                "method": method, "path": path,
                "headers": {"x-api-key": key_raw}, "body": body})

        rf.invalidate()
        rows_before = len(_submit_rows())

        # 带 references 条目＝具名拒（images+slots 型／qwen 型 aggregator+image_keys／
        # videos 非空＋audios 空＝任一媒体族在场非空规则）
        for name, bb in (
                ("fxt-ref", b'{"model": "fxt-ref"}'),
                ("fxt-ref-agg", b'{"model": "fxt-ref-agg"}'),
                ("fxt-ref-vac", b'{"model": "fxt-ref-vac"}')):
            rr = call("POST", "/comfy/generate", body=bb)
            er = (_error_of(rr) or {}).get("error") or {}
            rec("R9a ref-slot entry %s -> 403 references_unsupplied "
                "(admission_error family)" % name,
                rr.get("status") == 403
                and er.get("code") == "references_unsupplied"
                and er.get("type") == "admission_error",
                "status=%s body=%r" % (rr.get("status"), er))

        # 空段/空族＝无参考载荷＝该臂零误拒（入受理链＝200）
        rp = call("POST", "/comfy/generate", body=b'{"model": "fxt-ref-empty"}')
        rec("R9b references:{} entry -> not refused by refs arm (zero mis-refusal)",
            rp.get("status") == 200,
            "status=%s body=%r" % (rp.get("status"), _error_of(rp)))

        # 非参考族条目照常入受理链（G-W1 零误拒格＝h3c-t2i 案型＝夹具对位）
        rn = call("POST", "/comfy/generate",
                  body=b'{"model": "fxt-img", "params": {"prompt": "unit"}}')
        rec("R9c non-reference entry unaffected -> 200 (zero mis-refusal)",
            rn.get("status") == 200,
            "status=%s body=%r" % (rn.get("status"), _error_of(rn)))

        # 拒行不落计量提交行（403 族形制＝not_in_registry 同款零行）
        rows_after = len(_submit_rows())
        rec("R9d refusals leave zero metering submit rows (403 family shape)",
            rows_after == rows_before + 2,   # 只增 R9b/R9c 两放行＝三拒零行
            "before=%d after=%d" % (rows_before, rows_after))
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ------------- R10 守卫两臂（rev-REFWIRE 裁定三：进程内五形＋静态 grep 零占位）
def r10_guard_legs():
    # 进程内臂＝五形夹具（只检字符串值前缀＝键名含 __REF 不算命中）
    g_bad = {"1": {"class_type": "LoadImage", "inputs": {"image": "__REF_1__.png"}}}
    g_list = {"1": {"class_type": "X", "inputs": {"paths": ["ok.png", "__REF_2__.png"]}}}
    g_key = {"1": {"class_type": "X", "inputs": {"__REF_key": "ok.png"}}}
    g_mid = {"1": {"class_type": "X", "inputs": {"image": "pre__REF_1__post"}}}
    g_clean = {"1": {"class_type": "LoadImage", "inputs": {"image": "real.png"}}}
    try:
        rf.assert_no_ref_placeholder(g_bad)
        ok1 = False
    except ValueError:
        ok1 = True
    try:
        rf.assert_no_ref_placeholder(g_list)
        ok2 = False
    except ValueError:
        ok2 = True
    try:
        rf.assert_no_ref_placeholder(g_key)
        rf.assert_no_ref_placeholder(g_mid)
        rf.assert_no_ref_placeholder(g_clean)
        ok3 = True
    except ValueError:
        ok3 = False
    rec("R10a in-process guard: value-prefixed __REF hits -> ValueError "
        "(direct + list-nested)", ok1 and ok2, "hit-arms=%r/%r" % (ok1, ok2))
    rec("R10b in-process guard: key-name __REF / mid-string / clean -> no hit "
        "(only string VALUES checked)", ok3, "")

    # 进程内臂落点＝渲染后进受理链前（split_gateway 现读对位＝调用名在场）
    gw = open(os.path.join(PKG, "split_gateway.py"), encoding="utf-8").read()
    rec("R10c guard call-site present in generate leg before intake "
        "(assert_no_ref_placeholder wired)",
        "_registry_face.assert_no_ref_placeholder(graph)" in gw
        and gw.index("_references_unsupplied(entry)")
        < gw.index("_registry_face.assert_no_ref_placeholder(graph)"),
        "refusal-arm-before-guard = ordering pin")

    # 静态臂＝非参考族条目渲染整图序列化面 grep __REF 0 命中
    rf.invalidate()
    hit = rf.resolve_entry("fxt-img")
    if len(hit) != 6:
        rec("R10d static arm render source resolves", False, "hit=%r" % (hit,))
    else:
        _i, base, _n, entry, shared, vg = hit
        tpl = rf.template_for(base, entry["workflow"])
        wf = rf.build_graph(tpl, rf.normalize_bindings(entry),
                            rf.effective_defaults(entry, shared, vg),
                            {"prompt": "static arm"})
        blob = json.dumps(wf, ensure_ascii=False)
        rec("R10d static arm: non-ref entry rendered graph grep __REF = 0 hits",
            "__REF" not in blob, "graph-bytes=%d" % len(blob))


# ------------------- R11 探针同构离线复算格（G-W3·真表只读 sha 恒等自证）
def r11_probe_iso_readonly():
    """qa5 探针同构＝真申报件 temp 逐字节副本＋真表只读（读前后 sha256 恒等
    自证）→ 新码下 qwen-image-2.1 经受理腿＝拒放读数（不再产出占位整图进
    受理链）。架构签注记③＝改判必经受理腿复算＝build_graph 零改＝直渲路仍
    产出占位图非违例＝本格判受理腿读数。真表缺位＝格红如实呈（环境白纸
    在册＝沿 parity P3 同款口径不降级）。"""
    import hashlib
    real_decl = os.path.join(PKG, "plugin_declaration.json")
    decl = json.load(open(real_decl, encoding="utf-8-sig"))
    insts = ((decl.get("registry_paths") or {}).get("instances") or [])
    if not insts:
        rec("R11a real declaration registry_paths present (probe iso face)",
            False, "real declaration lacks registry_paths")
        return
    models = insts[0]["models"]
    if not os.path.isfile(models):
        rec("R11a real models.yaml present (probe iso face)", False,
            "absent: %s（环境白纸在册＝不降级）" % models)
        return
    sha_before = hashlib.sha256(open(models, "rb").read()).hexdigest()

    # 真申报件 temp 逐字节副本（副本内路径零改＝仍指真表＝只读律不破）
    iso_decl = os.path.join(TMP, "refwire_iso_declaration.json")
    with open(iso_decl, "wb") as f:
        f.write(open(real_decl, "rb").read())

    key_raw = "refwire-iso-key"
    fp = cg._keyauth.fp_of(key_raw)
    with open(os.path.join(TMP, "gateway_keys.json"), "w", encoding="utf-8") as f:
        json.dump({fp: "refwire-iso"}, f)

    prev_path = pdecl.DECLARATION_PATH
    prev_key = os.environ.get("GATEWAY_DECLARATION")
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    try:
        with open(iso_decl, encoding="utf-8") as f:
            dj = json.load(f)
        dj["registry_paths"]["instances"] = [dj["registry_paths"]["instances"][0]]
        with open(iso_decl, "w", encoding="utf-8") as f:
            json.dump(dj, f, ensure_ascii=False)
        os.environ["GATEWAY_DECLARATION"] = iso_decl
        pdecl.DECLARATION_PATH = iso_decl
        rf.invalidate()
        cg._REG_FACE = None
        handle = cg.start_runtime(cfg={})
        try:
            rr = cg.handle_request({
                "method": "POST", "path": "/comfy/generate",
                "headers": {"x-api-key": key_raw},
                "body": json.dumps({"model": "qwen-image-2.1",
                                    "params": {"prompt": "probe iso"}})
                .encode("utf-8")})
            er = (_error_of(rr) or {}).get("error") or {}
            rec("R11b real-table qwen-image-2.1 via intake leg -> "
                "403 references_unsupplied (probe reclass = refusal reading)",
                rr.get("status") == 403
                and er.get("code") == "references_unsupplied",
                "status=%s body=%r" % (rr.get("status"), er))
        finally:
            cg.stop_runtime(handle)
        sha_after = hashlib.sha256(open(models, "rb").read()).hexdigest()
        rec("R11c real table read-only self-proof (sha256 before == after)",
            sha_before == sha_after,
            "before=%s after=%s" % (sha_before[:8], sha_after[:8]))
    finally:
        pdecl.DECLARATION_PATH = prev_path
        if prev_key is None:
            os.environ.pop("GATEWAY_DECLARATION", None)
        else:
            os.environ["GATEWAY_DECLARATION"] = prev_key
        rf.invalidate()
        cg._REG_FACE = None
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ---- R12b 随滚钉（TK-FEAT-REGISTRY-HASH-CONTENT-SYNC-20261229-1 S-7）：
# 删 _MODE_CLOSED 后 music 三枚无词表过闸正例（现网 ace-step-1.5-turbo /
# ace-step-1.5-turbo-ref / yue2-3b 案型夹具对位）＋逐条模板 skip → status
# degraded 与 _registry_gate 403 registry_degraded 格。既有 R1~R12 臂零回改。
def r12b_music_and_degraded():
    key_raw = "registry-hash-music-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    handle = cg.start_runtime(cfg={})
    try:
        _write_decl_registry(True)
        _write_models(base="""\
defaults:
  params:
    steps: 8
models:
  ace-step-1.5-turbo:
    workflow: fxt_img.json
    mode: music
    capabilities: ["text-to-music"]
  ace-step-1.5-turbo-ref:
    workflow: fxt_img.json
    mode: music
    capabilities: ["text-to-music"]
  yue2-3b:
    workflow: fxt_img.json
    mode: music
    capabilities: ["text-to-music"]
  hcs-img:
    workflow: fxt_img.json
    mode: image
    capabilities: ["text-to-image"]
""")
        rf.invalidate()
        cg._REG_FACE = None
        _g, st, w = rf.registry_load()
        rec("R12b-1 music three entries pass load without mode closed set "
            "(ace-step-1.5-turbo/-ref + yue2-3b)",
            st is not None and w is None
            and {"ace-step-1.5-turbo", "ace-step-1.5-turbo-ref", "yue2-3b"}
            <= set(st["instances"]["fxt-A"]["entries"]),
            "why=%r" % (w or ""))
        rec("R12b-2 _entry_shape_bad no longer refuses mode: music "
            "(closed set deleted, not widened)",
            rf._entry_shape_bad("m", {"workflow": "x.json", "mode": "music"})
            is None
            and not hasattr(rf, "_MODE_CLOSED"),
            "")
        # 逐条模板 skip → degraded：条目指向缺位模板文件
        _write_models(local="models:\n  hcs-notmpl:\n    workflow: missing.json\n")
        cg._REG_FACE = None
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rr = cg.handle_request({
                "method": "GET", "path": "/comfy/admin/registry-status",
                "headers": {"x-api-key": key_raw,
                            "User-Agent": "NASGateway/1.0"},
                "client_ip": "192.168.31.230"})
        jb = _error_of(rr) or {}
        rec("R12b-3 template-missing entry -> registry-status degraded "
            "+ entry_rejections names it",
            rr.get("status") == 200 and jb.get("load_state") == "degraded"
            and any(r.get("name") == "hcs-notmpl"
                    and r.get("layer") == "template"
                    for r in jb.get("entry_rejections") or []),
            "status=%r state=%r rej=%r" % (rr.get("status"),
                                           jb.get("load_state"),
                                           jb.get("entry_rejections")))
        _restore_std_fixture()
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


# ---- R12 随滚钉（TK-FEAT-REGISTRY-SYNC-20261225-1 §②-6）：同步受理后读腿
# 守卫换代直证一格。同步臂守卫换代重读（不调 invalidate()，保 last-good
# 保旧入口；夹具外手动作废禁止·本格只观测 guard 换代读数·不手动作废
# 缓存）；既有 R1~R10 臂零回改。
def r12_sync_guard_roll():
    key_raw = "registry-sync-roll-fixture-key"
    orig_sp, orig_pp = cg.run_split, cg.run_passthrough
    cg.run_split = lambda job, lane=None: None
    cg.run_passthrough = lambda job: None
    _reset_sync_roll()
    handle = cg.start_runtime(cfg={})
    try:
        g0, st0, w0 = rf.registry_load()
        _write_models(local="models:\n  fxt-sync-roll:\n    workflow: fxt_img.json\n")
        # 夹具纪律：只改文件，零手动 invalidate —— 守卫热读未触发时旧 guard
        # 仍在场；同步受理臂守卫换代重读（不调 invalidate()）后 guard 换代
        r = cg.handle_request({
            "method": "POST", "path": "/comfy/admin/registry-sync",
            "headers": {"x-api-key": key_raw, "User-Agent": "NASGateway/1.0"},
            "body": json.dumps({"registry_version": "v-r12-1",
                                "instances": ["fxt-A"]}).encode("utf-8"),
            "client_ip": "192.168.31.230"})
        jb = _error_of(r) or {}
        g1, st1, w1 = rf.registry_load()
        rec("R12 sync accept -> registry_load guard rolls to new face "
            "(sync arm guard-swap reload, no invalidate, zero restart)",
            r.get("status") == 200 and jb.get("applied") is True
            and g1 != g0 and st1 is not None and w1 is None
            and "fxt-sync-roll" in (st1["instances"]["fxt-A"]["entries"] or {}),
            "status=%s body=%r guard_rolled=%s" % (r.get("status"), jb, g1 != g0))
    finally:
        cg.stop_runtime(handle)
        cg.run_split = orig_sp
        cg.run_passthrough = orig_pp


def _reset_sync_roll():
    cg._SYNC_HIGHEST_VERSION = None
    cg._SYNC_CALLER_IPS_CACHE = None
    cg._SYNC_CALLER_IPS_STAMP = None
    rf.invalidate()
    _write_decl_registry(True)
    d = json.load(open(FIX_DECL, encoding="utf-8"))
    d["sync_caller_ips"] = ["192.168.31.230"]
    with open(FIX_DECL, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    time.sleep(0.01)
    _write_models()


# ------------------------------------------------- 静态钉（码面零路径字面/零翻译词汇）
def r7_static_pins():
    src = open(os.path.join(PKG, "registry_face.py"), encoding="utf-8").read()
    rec("R7a registry_face zero drive-path literal (zero-hardcode hard law)",
        "C:/" not in src and "C:\\\\" not in src,
        "")
    gw_hits = []
    for root, _dirs, files in os.walk(os.path.join(ROOT, "gateway")):
        for fn in files:
            if fn.endswith((".py", ".yaml", ".json")):
                txt = open(os.path.join(root, fn), encoding="utf-8-sig").read()
                for tok in ("alias_map", "capability_map", "synonym"):
                    if tok in txt:
                        gw_hits.append("%s:%s" % (fn, tok))
    rec("R7b gateway face zero translation vocab (alias_map/capability_map/synonym = AC-4 grep)",
        not gw_hits, "hits=%s" % gw_hits[:4])


def main():
    print("registry consume guard (TK-UNIGW-REGCONSUME-20261217-1, py=%s)"
          % sys.version.split()[0])
    r1_guard_hot_reload()
    r2_render_leg()
    r2h_inject_attribution()
    r3_vocab_passthrough()
    r4_r5_runtime()
    r6_merge_semantics()
    r8_refs_shape_gate()
    r9_refs_reject_face()
    r10_guard_legs()
    r11_probe_iso_readonly()
    r12_sync_guard_roll()
    r12b_music_and_degraded()
    r7_static_pins()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1（修订 1）自测册：
cond_cache 写回与搬运缺位解耦——_00001_ 缺位同 base _00002_ 恰一点验
回填后照常写回（D1）；两枚均缺整发兜底（D2）；搬运正常零漂移（D3）；
命中侧零影响回归（D4）。

判据真源＝票 .collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-DECPLUE-20261226-1-
writeback-decouple-修订1.md §②-5 + 设计修订 1 §5.1。

夹具口径同 tests/selftest_condcache_writeback.py：GATEWAY_WORK / COMFY_ROOT
指系统 temp（tempfile.mkdtemp），模块级 monkeypatch 执行腿 I/O 面与缓存
门面（gw._submit / gw._wait / gw._aux_pick / gw._pre_submit_calibrate /
gw._gauge_pre / gw._weight_gauge_register / gw._seg_register /
gw._seg_release / gw._aux_gate_mark / gw._aux_gate_release /
gw.run_generic_ab / gw.cond_cache_switch_face / gw.cond_cache_disk_free /
gw.cond_cache_lookup / gw.cond_cache_store 计数桩 /
gw.ditout_switch_face / gw._ab_leg_b / gw._ab_face /
gw._condcache_presweep_presubmit / split_rules.cond_fingerprint 固定 cfp），
垫点只替换 I/O 面与门面，不替换搬运段 / 写回段 / run_generic_tsplit 主体；
每格 try/finally 恢复原函数。零仓内落盘、零活体提交。

四格（票 §②-5）：
  D1 回填后写回：预置 _00002_ 两枚（_00001_ 缺位）、lookup 桩返 None
      （未命中路）→ store 恰 1 次、键集含 positive/negative、回填归因行
      两枚在位、任务面续行（T+D 各 1 次 _submit、零 run_generic_ab）；
      scalar_return 变体（修订 1 B1 钉死）：配方镜像
      tests/selftest_scalar_return.py _scalar_return_recipe（双边连线源在
      cond 闭包内）、_wait 伪造 history 逐字镜像该册 B2a/B5/G1-G3
      {"outputs": {"9121": {"scalar": [30.0]}, "9122": {"scalar": [2]}}}，
      断言 store 恰 1 次且 scalars 逐字等于 {"15.seconds": 30.0,
      "15.batch_size": 2}（禁沿用既有四格空 outputs 形制——空 outputs 会
      使 _read_probe_scalars raise shape_scalar_read_miss）；
  D2 无既存件兜底：_00001_ 与 _00002_ 均缺位 → run_generic_ab 恰 1 次、
      零 store、零 D 腿 _submit；落盘断言读夹具内 monkeypatch 的
      gw.CONDCACHE_ROOT 下 writeback-attribution.log（不得读真实索引目录、
      不得以 stdout 捕获冒充），期望 transport missing @positive 与
      @negative 两行；写失败静默分支：令 log 路径为目录 → 流程仍照常
      续行至 run_generic_ab 兜底、零 raise、零 store；
  D3 搬运正常零漂移：_00001_ 两枚在位 → store 恰 1 次、回填归因行零
      出现、任务面续行；
  D4 命中侧零影响回归：lookup 桩返命中键集 + 缓存根件在位 → cache_hit
      （T 腿零 _submit、store 零调用、D 腿续行）。配方钉死非
      scalar_return 合成图（_synthetic_audio_graph 逐字镜像：字面量
      seconds、shape same_leg），桩名单不含 cond_cache_scalars_lookup
      （_scalar_return 为假时命中侧 :3819-3826 调用不触发）。

装载口径：宿主解释器 C:/Work/ComfyUI-cu130/py-base-cu130/python.exe（缺 aiohttp
时 split_gateway import 如实红不跳过）。exit≠0 即红。
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")
sys.path.insert(0, PKG)

RESULTS = []
CFP = "decouple0000000001"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


# --------------------------------------------------------------------------
# 合成图（来源：tests/selftest_scalar_return.py _synthetic_audio_graph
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
    """derive 出 scalar_return 配方（双边连线源在 cond 闭包内），逐字镜像
    tests/selftest_scalar_return.py:127-136。"""
    g = _synthetic_audio_graph(120.0, link_seconds=["13", 1],
                               batch_link=["13", 1])
    r, why = sr.derive(g)
    if why != "ok" or (r or {}).get("shape", {}).get("disposition") != "scalar_return":
        raise AssertionError("夹具预置失败：why=%s shape=%s"
                             % (why, (r or {}).get("shape")))
    return g, r


# --------------------------------------------------------------------------
# 桩安装（每格独立·try/finally 恢复）
# --------------------------------------------------------------------------
_STUB_NAMES = (
    "_submit", "_wait", "_aux_pick", "_pre_submit_calibrate", "_gauge_pre",
    "_weight_gauge_register", "_seg_register", "_seg_release",
    "_aux_gate_mark", "_aux_gate_release", "run_generic_ab",
    "cond_cache_switch_face", "cond_cache_disk_free", "cond_cache_lookup",
    "cond_cache_store", "ditout_switch_face", "_ab_leg_b", "_ab_face",
    "_condcache_presweep_presubmit")


def _install_stubs(gw, sr, wait_history=None, lookup_hit=None):
    """安装执行腿 + 缓存门面桩。

    wait_history：_wait 伪造 history（缺省空 outputs；scalar_return 变体
    须传探针形制，见 D1）。lookup_hit：cond_cache_lookup 桩返回值
    （缺省 None＝未命中路）。返 (calls, restore)。"""
    calls = {"submit": [], "wait": 0, "ab": 0, "store": [], "leg_b": 0}
    orig_gw = {n: getattr(gw, n) for n in _STUB_NAMES}
    orig_fp = sr.cond_fingerprint

    def _fake_submit(base, graph, cid, front=False):
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return wait_history if wait_history is not None else {"outputs": {}}

    def _fake_store(fp, keys, nbytes, scalars=None, sm=None):
        calls["store"].append((fp, dict(keys), nbytes, scalars, sm))
        return True

    gw._submit = _fake_submit
    gw._wait = _fake_wait
    gw._aux_pick = lambda seg, preferred=None, sm=None: {
        "url": "http://aux:8188", "name": "aux1"}
    gw._pre_submit_calibrate = lambda *a, **k: None
    gw._gauge_pre = lambda *a, **k: None
    gw._weight_gauge_register = lambda *a, **k: None
    gw._seg_register = lambda *a: None
    gw._seg_release = lambda *a: None
    gw._aux_gate_mark = lambda *a: None
    gw._aux_gate_release = lambda *a: None
    gw.run_generic_ab = lambda *a, **k: calls.__setitem__(
        "ab", calls["ab"] + 1) or "ab"
    gw.cond_cache_switch_face = lambda: True
    gw.cond_cache_disk_free = lambda: 1 << 40
    gw.cond_cache_lookup = lambda fp: lookup_hit
    gw.cond_cache_store = _fake_store
    gw.ditout_switch_face = lambda: False
    gw._ab_leg_b = lambda *a, **k: calls.__setitem__(
        "leg_b", calls["leg_b"] + 1)
    gw._ab_face = lambda job: None
    # 预清理腿（:3897）会删夹具预置推定桥文件——桩为 no-op 使搬运段通达。
    gw._condcache_presweep_presubmit = lambda *a, **k: None
    sr.cond_fingerprint = lambda g, cond: CFP

    def restore():
        for n, v in orig_gw.items():
            setattr(gw, n, v)
        sr.cond_fingerprint = orig_fp

    return calls, restore


def _make_bridge(gw, suffix, counter):
    """预置 COMFY_OUT/conditioning 下 facade_cfp_<cfp>_<suffix>_<counter>_
    .safetensors 桥文件（counter 形制 "00001" / "00002"），返路径。"""
    p = os.path.join(gw.COMFY_OUT, "conditioning",
                     "facade_cfp_%s%s_%s_.safetensors" % (CFP, suffix, counter))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as fh:
        fh.write(b"stub")
    return p


def _drive_miss(gw, sr, g, r, counters, wait_history=None):
    """驱动一格未命中路：预置 counters 指定的桥文件（_00001_/_00002_）。

    counters：{"_00001_" / "_00002_"} 集合（两枚 pos/neg 各一）。返
    (calls, out, exc, job, made)。"""
    job = types.SimpleNamespace(graph=g, pid="dec-pid-1234567890",
                                legs=[], phase="?", state="running")
    made = []
    for counter in counters:
        for suffix in ("_ts", "_ts_neg"):
            made.append(_make_bridge(gw, suffix, counter))
    os.makedirs(gw.EMBEDS, exist_ok=True)
    calls, restore = _install_stubs(gw, sr, wait_history=wait_history)
    buf = io.StringIO()
    exc = None
    try:
        with contextlib.redirect_stdout(buf):
            gw.run_generic_tsplit(
                job, r, {"url": "http://dit:8188", "host": "dit1"})
    except Exception as e:                     # noqa: BLE001 夹具捕获
        exc = e
    finally:
        restore()
        for p in made:
            try:
                os.remove(p)
            except OSError:
                pass
    return calls, buf.getvalue(), exc, job, made


def _is_task_continued(calls, job):
    """任务面续行：T 腿 + D 腿各 _submit 恰 1 次、零两腿兜底、legs 含 T/D。"""
    bases = [b for b, _g in calls["submit"]]
    return (bases.count("http://aux:8188") == 1
            and bases.count("http://dit:8188") == 1
            and calls["ab"] == 0
            and any(l[0] == "T" for l in job.legs)
            and any(l[0] == "D" for l in job.legs))


def _attribution_log_path(gw):
    """落盘断言读法（修订 1 B2）：夹具内 monkeypatch 的 gw.CONDCACHE_ROOT
    下 writeback-attribution.log，与 helper 派生源同口径。"""
    return os.path.join(gw.CONDCACHE_ROOT, "writeback-attribution.log")


def _read_attribution_lines(gw):
    p = _attribution_log_path(gw)
    if not os.path.isfile(p):
        return []
    with open(p, encoding="utf-8") as fh:
        return fh.read().splitlines()


def _clear_attribution_log(gw):
    p = _attribution_log_path(gw)
    try:
        os.remove(p)
    except OSError:
        pass


def _d1_backfill(gw, sr):
    g = _synthetic_audio_graph(120.0)
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond"):
        raise AssertionError("夹具预置失败：why=%s recipe=%s" % (why, r))
    _clear_attribution_log(gw)
    calls, out, exc, job, _made = _drive_miss(gw, sr, g, r, {"00002"})
    rec("D1 回填后写回：_00002_ 两枚回填归因行在位（@positive/@negative）",
        "condcache writeback transport backfilled @positive "
        "facade_cfp_%s_ts_00002_" % CFP in out
        and "condcache writeback transport backfilled @negative "
        "facade_cfp_%s_ts_neg_00002_" % CFP in out,
        "out=%r" % out)
    rec("D1 回填后写回：store 恰 1 次·键集含 positive/negative 两枚",
        exc is None and len(calls["store"]) == 1
        and set(calls["store"][0][1]) == {"positive", "negative"}
        and calls["store"][0][0] == CFP,
        "exc=%r store=%s" % (exc, calls["store"]))
    rec("D1 回填后写回：任务面续行（T+D 各 1 次 _submit·零 ab）",
        _is_task_continued(calls, job),
        "calls=%s legs=%s" % (calls, job.legs))
    rec("D1 回填归因行落盘镜像在位（读夹具 CONDCACHE_ROOT 下 log）",
        any("transport backfilled @positive" in ln
            for ln in _read_attribution_lines(gw))
        and any("transport backfilled @negative" in ln
                for ln in _read_attribution_lines(gw)),
        "log=%r" % _read_attribution_lines(gw))
    # scalar_return 变体（修订 1 B1）：探针 history 伪造 + scalars 逐字断言
    g2, r2 = _scalar_return_recipe(sr)
    _clear_attribution_log(gw)
    calls2, out2, exc2, job2, _m2 = _drive_miss(
        gw, sr, g2, r2, {"00002"},
        wait_history={"outputs": {"9121": {"scalar": [30.0]},
                                  "9122": {"scalar": [2]}}})
    rec("D1 scalar_return 变体：store 恰 1 次且 scalars 逐字等于探针读数"
        " {15.seconds: 30.0, 15.batch_size: 2}",
        exc2 is None and len(calls2["store"]) == 1
        and calls2["store"][0][3] == {"15.seconds": 30.0,
                                      "15.batch_size": 2},
        "exc=%r store=%s" % (exc2, calls2["store"]))
    rec("D1 scalar_return 变体：回填路任务面续行（T+D 各 1 次·零 ab）",
        _is_task_continued(calls2, job2),
        "calls=%s legs=%s" % (calls2, job2.legs))


def _d2_both_absent(gw, sr):
    g = _synthetic_audio_graph(120.0)
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond"):
        raise AssertionError("夹具预置失败：why=%s recipe=%s" % (why, r))
    _clear_attribution_log(gw)
    calls, out, exc, job, _made = _drive_miss(gw, sr, g, r, set())
    rec("D2 无既存件兜底：run_generic_ab 恰 1 次·零 store·零 D 腿 _submit",
        exc is None and calls["ab"] == 1 and len(calls["store"]) == 0
        and all(b != "http://dit:8188" for b, _g in calls["submit"]),
        "exc=%r calls=%s" % (exc, calls))
    lines = _read_attribution_lines(gw)
    rec("D2 落盘归因行（读夹具 CONDCACHE_ROOT 下 log）：transport missing "
        "@positive 与 @negative 两行在位",
        any("transport missing @positive" in ln for ln in lines)
        and any("transport missing @negative" in ln for ln in lines),
        "log=%r out=%r" % (lines, out))
    # 写失败静默：令 log 路径为目录 → helper open 抛 IsADirectoryError
    # （OSError 家族）→ 流程仍照常续行至 run_generic_ab 兜底。
    _clear_attribution_log(gw)
    os.makedirs(_attribution_log_path(gw), exist_ok=True)
    try:
        calls2, _out2, exc2, _job2, _m2 = _drive_miss(gw, sr, g, r, set())
    finally:
        os.rmdir(_attribution_log_path(gw))
    rec("D2 写失败静默（log 路径为目录）：零 raise·仍 run_generic_ab 恰 1 "
        "次·零 store",
        exc2 is None and calls2["ab"] == 1 and len(calls2["store"]) == 0,
        "exc=%r calls=%s" % (exc2, calls2))


def _d3_normal(gw, sr):
    g = _synthetic_audio_graph(120.0)
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond"):
        raise AssertionError("夹具预置失败：why=%s recipe=%s" % (why, r))
    _clear_attribution_log(gw)
    calls, out, exc, job, _made = _drive_miss(gw, sr, g, r, {"00001"})
    rec("D3 搬运正常零漂移：回填归因行零出现",
        "transport backfilled" not in out
        and "transport missing" not in out, "out=%r" % out)
    rec("D3 搬运正常零漂移：store 恰 1 次·两枚齐全",
        exc is None and len(calls["store"]) == 1
        and set(calls["store"][0][1]) == {"positive", "negative"}
        and calls["store"][0][0] == CFP,
        "exc=%r store=%s" % (exc, calls["store"]))
    rec("D3 搬运正常零漂移：任务面续行", _is_task_continued(calls, job),
        "calls=%s legs=%s" % (calls, job.legs))


def _d4_hit_side(gw, sr):
    # 配方钉死非 scalar_return 合成图（字面量 seconds、shape same_leg）：
    # _scalar_return 为假时命中侧 cond_cache_scalars_lookup 调用不触发，
    # 桩名单不含该函数（修订 1 B1）。
    g = _synthetic_audio_graph(120.0)
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond"):
        raise AssertionError("夹具预置失败：why=%s recipe=%s" % (why, r))
    cache_dir = gw.CONDCACHE_ROOT
    os.makedirs(cache_dir, exist_ok=True)
    hit = {}
    made = []
    for key, emb in (("positive", "facade_cfp_%s_pos.safetensors" % CFP),
                     ("negative", "facade_cfp_%s_neg.safetensors" % CFP)):
        p = os.path.join(cache_dir, emb)
        with open(p, "wb") as fh:
            fh.write(b"cache-stub")
        hit[key] = p
        made.append(p)
    os.makedirs(gw.EMBEDS, exist_ok=True)
    job = types.SimpleNamespace(graph=g, pid="dec-pid-1234567890",
                                legs=[], phase="?", state="running")
    calls, restore = _install_stubs(gw, sr, lookup_hit=hit)
    buf = io.StringIO()
    exc = None
    try:
        with contextlib.redirect_stdout(buf):
            gw.run_generic_tsplit(
                job, r, {"url": "http://dit:8188", "host": "dit1"})
    except Exception as e:                     # noqa: BLE001 夹具捕获
        exc = e
    finally:
        restore()
        for p in made:
            try:
                os.remove(p)
            except OSError:
                pass
        for p in (os.path.join(gw.EMBEDS, os.path.basename(m))
                  for m in made):
            try:
                os.remove(p)
            except OSError:
                pass
    rec("D4 命中侧零影响回归：T 腿零 _submit、store 零调用、D 腿续行",
        exc is None and calls["ab"] == 0 and len(calls["store"]) == 0
        and all(b != "http://aux:8188" for b, _g in calls["submit"])
        and any(b == "http://dit:8188" for b, _g in calls["submit"])
        and any(l[0] == "D" for l in job.legs)
        and not any(l[0] == "T" for l in job.legs),
        "exc=%r calls=%s legs=%s" % (exc, calls, job.legs))


def main():
    work = tempfile.mkdtemp(prefix="condcache-decouple-")
    os.environ["GATEWAY_WORK"] = os.path.join(work, "work")
    os.environ["COMFY_ROOT"] = os.path.join(work, "comfy_root")
    os.environ["GATEWAY_PROFILE"] = os.path.join(work, "no_such_profile.json")
    try:
        import split_gateway as gw
        import split_rules as sr
    except ImportError as exc:
        rec("装载 split_gateway（宿主解释器口径·缺 aiohttp/yaml 如实红）",
            False, "%s" % exc)
        shutil.rmtree(work, ignore_errors=True)
        return 1
    try:
        # 夹具须指系统 temp 自证：COMFY_OUT / CONDCACHE_ROOT 均落系统 temp
        rec("夹具隔离：COMFY_OUT / CONDCACHE_ROOT 落系统 temp（零仓内落盘）",
            gw.COMFY_OUT.startswith(tempfile.gettempdir())
            and gw.CONDCACHE_ROOT.startswith(tempfile.gettempdir())
            and not gw.CONDCACHE_ROOT.startswith(ROOT),
            "COMFY_OUT=%s CONDCACHE_ROOT=%s" % (gw.COMFY_OUT,
                                               gw.CONDCACHE_ROOT))
        _d1_backfill(gw, sr)
        _d2_both_absent(gw, sr)
        _d3_normal(gw, sr)
        _d4_hit_side(gw, sr)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS),
                                             len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

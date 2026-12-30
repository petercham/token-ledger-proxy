#!/usr/bin/env python3
"""TK-DEF-CONDCACHE-WRITEBACK-20261226-1 自测册：cond_cache 未命中路写回
静默缺位可观测化（纯可观测化·零执行行为改动）。

判据真源＝票 .collab/tickets/TK-DEF-CONDCACHE-WRITEBACK-20261226-1-
condcache-writeback-missing.md §②-1/②-2/②-4 + 调查报告
.collab/evidence/CONDCACHE-WRITEBACK-MISSING-INVEST-20261226.md。

桩化口径（同 tests/selftest_scalar_return.py L-3 / gated 执行体先例）：
四格均驱动真实 run_generic_tsplit 未命中路，模块级 monkeypatch 执行腿
I/O 面与缓存门面（gw._submit / gw._wait / gw._aux_pick /
gw._pre_submit_calibrate / gw._gauge_pre / gw._weight_gauge_register /
gw._seg_register / gw._seg_release / gw._aux_gate_mark /
gw._aux_gate_release / gw.run_generic_ab / gw.cond_cache_switch_face /
gw.cond_cache_disk_free / split_rules.cond_fingerprint / gw.cond_cache_lookup
/ gw.cond_cache_store / gw.ditout_switch_face / gw._ab_leg_b /
gw._ab_face），垫点只替换 I/O 面与门面，不替换写回段与
run_generic_tsplit 主体；每格 try/finally 恢复原函数。shutil.copyfile
以 monkeypatch 包装：目标在 gw.CONDCACHE_ROOT 内时按格面抛 OSError，
其余（搬运段 src→EMBEDS 等）透传真实实现——覆盖面钉死写回复制点。

驱动图＝tests/selftest_scalar_return.py _synthetic_audio_graph 逐字镜像
（非 scalar_return 配方·字面量 seconds·shape same_leg），derive 出
cond 两 ref（positive/negative）；夹具预置 COMFY_OUT/conditioning 下
facade_cfp_<cfp>_ts / _ts_neg 推定桥文件，搬运段真实 copyfile 通达写回段；
指纹桩返固定 cfp（真实 cond_fingerprint 需素材文件摘要·夹具零素材面），
cond_cache_lookup 桩返 None（未命中路）、cond_cache_store 计数桩。

四格（票 §②-4）：
  W1 复制全失败（两枚 keep 目标均抛 OSError）：逐枚归因行含 @<key> 与异常
      摘要出现 + keep_map 空汇总行 + cond_cache_store 零调用 + 任务面续行
      （_submit 恰 2 次＝T 腿 + D 腿·run_generic_ab 零调用·_ab_leg_b 1 次）；
  W2 部分缺失（仅 negative 目标抛 OSError）：失败归因行（@negative）+
      partial 行 keep_map=1/2 + store 恰 1 次（部分缺失仍按现行调 store）；
  W3 复制全成功（对照）：无任何归因行 + store 恰 1 次（既有行为零漂移）；
  W4 keep_map 空再证（正向镜像 W1·与 W1 同格面但异常类型换 PermissionError
      子类·断言 skipped 行 + store 零调用）——票 §②-4 ③ 格「keep_map 空
      汇总行」以独立格钉死，W1 覆盖全失败两枚逐行、W4 覆盖空汇总行独立
      断言面（异常子类差异不改行为·仍 OSError 家族）。
      注：W1 与 W4 断言面重叠部分互补（W1 钉逐枚行 + D 腿续行·W4 钉空
      汇总行独立 + store 零调用 + 零归因误报面）。

装载口径：宿主解释器 C:/Work/ComfyUI-cu130/py-base-cu130/python.exe（缺 aiohttp
时 split_gateway import 如实红不跳过）。GATEWAY_WORK / COMFY_ROOT 指
系统 temp（tempfile.mkdtemp·票 §②-4 夹具须指系统 temp），跑毕自清；
零仓内落盘、零活体提交。exit≠0 即红。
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
CFP = "writebacktest00000001"


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


# --------------------------------------------------------------------------
# 合成图（来源：tests/selftest_scalar_return.py _synthetic_audio_graph
# 逐字镜像——最小三段可拆图，字面量 seconds·shape same_leg 非 scalar_return）
# --------------------------------------------------------------------------
def _synthetic_audio_graph():
    return {
        "7": {"class_type": "CLIPLoader",
              "inputs": {"clip_name": "c.safetensors"}},
        "13": {"class_type": "MiniMaxMusic3TextEncode",
               "inputs": {"clip": ["7", 0], "caption": "t", "lyrics": "l"}},
        "14": {"class_type": "ConditioningCombine",
               "inputs": {"conditioning_1": ["13", 0],
                          "conditioning_2": ["13", 0]}},
        "15": {"class_type": "EmptyMiniMaxMusic3LatentAudio",
               "inputs": {"seconds": 120.0, "batch_size": 1}},
        "9": {"class_type": "KSampler", "inputs": {
            "model": ["6", 0], "positive": ["14", 0], "negative": ["10", 0],
            "latent_image": ["15", 0], "seed": 0, "steps": 30,
            "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple",
            "denoise": 1.0}},
        "10": {"class_type": "ConditioningZeroOut",
               "inputs": {"conditioning": ["13", 0]}},
        "6": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": ["7", 0]}},
        "20": {"class_type": "VAEDecodeAudio",
               "inputs": {"samples": ["9", 0], "vae": ["6", 2]}},
        "21": {"class_type": "SaveImage",
               "inputs": {"images": ["20", 0], "filename_prefix": "x"}},
    }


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


def _install_stubs(gw, sr, fail_keys, exc_factory):
    """安装执行腿 + 缓存门面桩。

    fail_keys：抛 OSError 的写回目标 key 集（按目标文件名后缀
    _pos.safetensors → positive / _neg.safetensors → negative 判别）。
    exc_factory(key) → 异常实例（默认 OSError 家族）。
    返 (calls, restore)。"""
    calls = {"submit": [], "wait": 0, "ab": 0, "store": [], "leg_b": 0}
    orig_gw = {n: getattr(gw, n) for n in _STUB_NAMES}
    orig_fp = sr.cond_fingerprint
    orig_copyfile = shutil.copyfile

    def _fake_submit(base, graph, cid, front=False):
        calls["submit"].append((base, graph))
        return "pid-%d" % len(calls["submit"])

    def _fake_wait(base, pid, timeout=3600):
        calls["wait"] += 1
        return {"outputs": {}}

    def _fake_store(fp, keys, nbytes, scalars=None, sm=None):
        calls["store"].append((fp, dict(keys), nbytes, scalars, sm))
        return True

    def _key_of(dst):
        base = os.path.basename(str(dst))
        if base.endswith("_neg.safetensors"):
            return "negative"
        if base.endswith("_pos.safetensors"):
            return "positive"
        return None

    def _fake_copyfile(src, dst, **kw):
        # 只对 CONDCACHE_ROOT 内目标按格面抛错；其余（搬运段 / D 段）
        # 透传真实实现——覆盖面钉死写回复制点，源侧保持成功。
        if str(dst).startswith(gw.CONDCACHE_ROOT + os.sep):
            k = _key_of(dst)
            if k in fail_keys:
                raise exc_factory(k)
        return orig_copyfile(src, dst, **kw)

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
    gw.cond_cache_lookup = lambda fp: None       # 未命中路
    gw.cond_cache_store = _fake_store
    gw.ditout_switch_face = lambda: False
    gw._ab_leg_b = lambda *a, **k: calls.__setitem__(
        "leg_b", calls["leg_b"] + 1)
    gw._ab_face = lambda job: None
    # 预清理腿（:3897）会删夹具预置推定桥文件（宿主 counter 自增失准
    # 防御·与写回段无关）——桩为 no-op 使搬运段通达写回段。
    gw._condcache_presweep_presubmit = lambda *a, **k: None
    sr.cond_fingerprint = lambda g, cond: CFP
    shutil.copyfile = _fake_copyfile

    def restore():
        for n, v in orig_gw.items():
            setattr(gw, n, v)
        sr.cond_fingerprint = orig_fp
        shutil.copyfile = orig_copyfile

    return calls, restore


def _drive(gw, sr, fail_keys, exc_factory):
    """驱动一格真实 run_generic_tsplit 未命中路，stdout 捕获。"""
    g = _synthetic_audio_graph()
    r, why = sr.derive(g)
    if why != "ok" or not (r or {}).get("cond"):
        raise AssertionError("夹具预置失败：why=%s recipe=%s" % (why, r))
    job = types.SimpleNamespace(graph=g, pid="wb-pid-1234567890",
                                legs=[], phase="?", state="running")
    tag = job.pid[:12]
    # 搬运段推定名律（cfp 在位）：prefix_pos / prefix_neg 构名 +
    # _00001_.safetensors，预置两桥文件使搬运段通达写回段。
    bridge_dir = os.path.join(gw.COMFY_OUT, "conditioning")
    made = []
    for suffix in ("_ts", "_ts_neg"):
        p = os.path.join(bridge_dir,
                         "facade_cfp_%s%s_00001_.safetensors" % (CFP, suffix))
        os.makedirs(bridge_dir, exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(b"stub")
        made.append(p)
    os.makedirs(gw.EMBEDS, exist_ok=True)
    calls, restore = _install_stubs(gw, sr, fail_keys, exc_factory)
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
    return calls, buf.getvalue(), exc, job


def _is_task_continued(calls, job):
    """任务面续行（票 §②-4 ③ 格判据）：T 腿 + D 腿各 _submit 恰 1 次、
    零两腿兜底、legs 含 T 与 D。D 腿 _wait 空 outputs 时既有语义落
    run_passthrough（_ab_save_face 判缺·同 scalar_return B5），B 腿不在
    本票断言面，不以 _ab_leg_b 计续行。"""
    bases = [b for b, _g in calls["submit"]]
    return (bases.count("http://aux:8188") == 1
            and bases.count("http://dit:8188") == 1
            and calls["ab"] == 0
            and any(l[0] == "T" for l in job.legs)
            and any(l[0] == "D" for l in job.legs))


def w1_all_copy_fail(gw, sr):
    calls, out, exc, job = _drive(
        gw, sr, {"positive", "negative"},
        lambda k: OSError(13, "Permission denied (w1)"))
    rec("W1 复制全失败：两枚逐枚归因行含 @<key> 与异常摘要",
        "condcache writeback copy failed @negative " in out
        and "condcache writeback copy failed @positive " in out
        and "Permission denied (w1)" in out,
        "out=%r" % out)
    rec("W1 复制全失败：keep_map 空汇总行出现",
        "condcache writeback skipped: keep_map empty (cfp=%s)" % CFP in out,
        "out=%r" % out)
    rec("W1 复制全失败：cond_cache_store 零调用",
        len(calls["store"]) == 0, "store=%s" % calls["store"])
    rec("W1 复制全失败：任务面续行（T+D 各 1 次 _submit·零 ab·_ab_leg_b 1 次）",
        exc is None and _is_task_continued(calls, job),
        "exc=%r calls=%s legs=%s" % (exc, calls, job.legs))


def w2_partial(gw, sr):
    calls, out, exc, job = _drive(
        gw, sr, {"negative"},
        lambda k: OSError(5, "Input/output error (w2)"))
    rec("W2 部分缺失：仅失败枚归因行（@negative·正向枚零误报）",
        "condcache writeback copy failed @negative " in out
        and "condcache writeback copy failed @positive " not in out
        and "Input/output error (w2)" in out,
        "out=%r" % out)
    rec("W2 部分缺失：partial 行 keep_map=1/2 + cfp 在位",
        "condcache writeback partial: keep_map=1/2 (cfp=%s)" % CFP in out
        and "condcache writeback skipped" not in out,
        "out=%r" % out)
    rec("W2 部分缺失：store 恰 1 次且仅含存活枚（keep_map 条件零改）",
        exc is None and len(calls["store"]) == 1
        and set(calls["store"][0][1]) == {"positive"},
        "exc=%r store=%s" % (exc, calls["store"]))
    rec("W2 部分缺失：任务面续行", _is_task_continued(calls, job),
        "calls=%s legs=%s" % (calls, job.legs))


def w3_all_ok(gw, sr):
    calls, out, exc, job = _drive(gw, sr, set(), None)
    rec("W3 复制全成功对照：无任何写回归因行",
        "condcache writeback" not in out, "out=%r" % out)
    rec("W3 复制全成功对照：store 恰 1 次·两枚齐全",
        exc is None and len(calls["store"]) == 1
        and set(calls["store"][0][1]) == {"positive", "negative"}
        and calls["store"][0][0] == CFP,
        "exc=%r store=%s" % (exc, calls["store"]))
    rec("W3 复制全成功对照：任务面续行", _is_task_continued(calls, job),
        "calls=%s legs=%s" % (calls, job.legs))


def w4_empty_perm(gw, sr):
    calls, out, exc, job = _drive(
        gw, sr, {"positive", "negative"},
        lambda k: PermissionError(13, "denied (w4)"))
    rec("W4 keep_map 空（PermissionError 子类）：skipped 行独立在位",
        "condcache writeback skipped: keep_map empty (cfp=%s)" % CFP in out
        and "condcache writeback partial" not in out,
        "out=%r" % out)
    rec("W4 keep_map 空：cond_cache_store 零调用 + 任务面续行",
        exc is None and len(calls["store"]) == 0
        and _is_task_continued(calls, job),
        "exc=%r store=%s calls=%s legs=%s" % (exc, calls["store"], calls, job.legs))


def main():
    work = tempfile.mkdtemp(prefix="condcache-writeback-")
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
        w1_all_copy_fail(gw, sr)
        w2_partial(gw, sr)
        w3_all_ok(gw, sr)
        w4_empty_perm(gw, sr)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    red = [n for n, ok, _ in RESULTS if not ok]
    print("\n%d checks, %d green, %d red" % (len(RESULTS),
                                             len(RESULTS) - len(red), len(red)))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
r"""TK-OPS-TASKERR-20261220-1 守卫册（F 系）：task-errors 日分片败因簿.

判据真源＝票 §F 测项 F-1..F-10（QA 席 T-1..T-10 直誊·F-4/F-6＝QA 不签红线
＝实体 fixture 不得空转）＋裁定段①-⑧面值。被检面＝gateway/plugins/
comfy_split/comfy_gateway.py（写手＋两臂插桩）＋消费面零引用 grep 面。

形制＝in-process 免真机（沿 selftest_p5gate_samecard/selftest_switchctrl
先例＝GATEWAY_WORK/GATEWAY_PROFILE/GATEWAY_DECLARATION/COMFY_ROOT 指本票
.scratch 夹具面＝零仓内业务册落盘沿 scratch 纪律；零端口零实例进程＝
_lane_alive 桩＝TCP 探活零发）。臂A 活体直证＝线程驱动 _lane_worker 真实
except 收口位（run_split 桩抛真异常＝收口语义真码路＋_metering_close_row
真写手＝F-4 两册同源）；臂B 活体直证＝_bridge_event 喂真 execution_error
帧（SEG_JOBS 在册 job＝顺带入行真码路）。

格子（票 §F 直誊）：
  F-1（T-1 写点唯一）task-errors 文件写手全仓恰一处；文件名常量＋写手
      函数名具名钉；两臂调用点各恰一处。
  F-2（T-2 append-only）写手打开模式只 "a"；行数单调不减＋历史行逐字节
      不变（前字节＝后字节前缀）。
  F-3（T-3 字段闭集）行键闭集 {ts,prompt_id,arm,error_class,error_head,
      fp,leg}；野键行判红；arm 闭集两枚不自造名目；leg＝[seg,port] 沿
      close 行 legs 面值。
  F-4（T-4 红线·配对判据）fixture 构造 error close 行集↔task-errors 行集
      按 pid 对齐相等；close error 无 task-errors 行＝红；孤行只准显式
      arm 孤类（消费面按 pid 取首行对账语义入钉＝一 pid 多行合理）。
  F-5（T-5 截断）error_head ≤512＋超长显式截断尾标；禁裸换行（一行一
      JSON 硬门；多行异常 fixture 验折叠转义）。
  F-6（T-6 红线·消毒）fixture 塞含明文 key／Authorization 头值／宿主 url
      的异常文本→入册行必脱敏（[host]＋[redacted] 记号＋fp-only）；
      含明文即红。
  F-7（T-7 纪元）文件名日分片 task-errors-<day>.jsonl＋行内 ts 字符串
      日时制（%Y-%m-%d %H:%M:%S）与 requests 册同制。
  F-8（T-8 fail-open）写失败＝stdout 归因＋不 raise＋返回 rec（主路零
      阻塞＝G4 先例形制）。
  F-9（T-9 消费面闭集）日报/账单/`/ledger-*`/WebUI（gateway/ 生产消费面）
      对 task-errors 零引用＝守卫钉。
  F-10（T-10 覆盖＋互斥）臂A（lane except）与臂B（WS execution_error 帧）
      各活体直证行；submit_reject_not_in_registry 类拒因已在 profile_events
      在岗＝不入本册（互斥＝双写红）。

exit≠0 即红。
"""
import contextlib
import inspect
import io
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

# 夹具工作面＝本票 .scratch（scratch 纪律＝临时工作物只落仓根
# .scratch/<票号>/；账本夹具面与真 data/ 业务册零接触）
SCRATCH = os.path.join(ROOT, ".scratch", "TK-OPS-TASKERR-20261220-1", "guard")
shutil.rmtree(SCRATCH, ignore_errors=True)
WORK = os.path.join(SCRATCH, "work")
os.makedirs(WORK, exist_ok=True)

_UUID_A = "GPU-taskerr-fixture-a"
_UUID_B = "GPU-taskerr-fixture-b"
FIX_PROFILE = os.path.join(SCRATCH, "gateway_profile.json")
with open(FIX_PROFILE, "w", encoding="utf-8") as _f:
    json.dump({
        "hosts": [
            {"name": "A", "url": "http://127.0.0.1:1101",
             "services": ["D"], "slots": 1, "gpu_uuid": _UUID_A},
            {"name": "B", "url": "http://127.0.0.1:2001",
             "services": ["T", "V"], "slots": 1, "gpu_uuid": _UUID_B},
        ],
        "gpus": [
            {"uuid": _UUID_A, "name": "fixture-A", "sm": "8.9"},
            {"uuid": _UUID_B, "name": "fixture-B", "sm": "12.0"},
        ],
        "ram_total_gb": 1, "comfyui_version": None,
        "built_at": "fixture", "machine_id": "taskerr-guard-box",
    }, _f)

# 夹具申报件＝真件副本改 samecard_gate 节 value=false（派发侧薄闸判定腿
# 零挂＝臂A 驱动面纯净沿 p5gate 形制；其余节真件原样零触）
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live["samecard_gate"] = {"value": False}
FIX_DECL = os.path.join(SCRATCH, "taskerr_declaration.json")
with open(FIX_DECL, "w", encoding="utf-8") as _f:
    json.dump(_decl_live, _f, ensure_ascii=False)

os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = WORK
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_ROOT"] = SCRATCH

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)
import comfy_gateway as cg          # noqa: E402

PASS, FAIL = [], []


def rec(name, ok, detail=""):
    (PASS if ok else FAIL).append(name)
    print("  %-4s %-64s %s" % ("PASS" if ok else "FAIL", name, detail))


CLOSED_KEYS = {"ts", "prompt_id", "arm", "error_class", "error_head",
               "fp", "leg"}
ARM_CLOSED = {"submit_rejected", "execution_error"}
DAY_RE = re.compile(r"^task-errors-(\d{4}-\d{2}-\d{2})\.jsonl$")
TS_FMT = "%Y-%m-%d %H:%M:%S"


def te_files():
    return sorted(n for n in os.listdir(WORK) if DAY_RE.match(n)) \
        if os.path.isdir(WORK) else []


def te_rows():
    """全部 task-errors 日册行（文件序＋行序＝append 序）＝(name, lineno,
    raw_line, parsed)。撕裂行＝parsed None（F-5 一行一 JSON 硬门判面对象）。"""
    out = []
    for name in te_files():
        with open(os.path.join(WORK, name), encoding="utf-8") as f:
            for i, line in enumerate(f):
                line = line.rstrip("\n")
                try:
                    out.append((name, i, line, json.loads(line)))
                except Exception:
                    out.append((name, i, line, None))
    return out


def meter_rows():
    path = os.path.join(WORK, "facade_task_metering.jsonl")
    if not os.path.isfile(path):
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


# ---------------------------------------------------------------------------
# 臂A 活体夹具＝线程驱动 _lane_worker 真实 except 收口位（run_split 桩抛真
# 异常＝收口语义真码路；_metering_close_row 真写手＝F-4 对账两册同源）
# ---------------------------------------------------------------------------
def lane_of(name):
    h = next(x for x in cg._HOSTS if x.get("name") == name)
    return {"host": name, "url": h["url"], "up": True, "busy": None,
            "thread": None, "retired": False}


def drive_lane(pid, exc, legs=None, key=None, fp=None, timeout=3.0):
    job = cg.Job(pid, "split", {"n": {}}, key=key, fp=fp)
    if legs:
        job.legs = list(legs)

    def _boom(j, ln=None):
        raise exc

    saves = {}
    stubs = {"_lane_alive": lambda url: True,
             "_profile_refresh": lambda: None,
             "_deliver": lambda *a, **k: None,
             "run_split": _boom,
             "run_passthrough": _boom,
             "_gap_shrink_reclaim": lambda j: None,
             "_post_failure_unload": lambda j: None}
    for k, v in stubs.items():
        saves[k] = getattr(cg, k)
        setattr(cg, k, v)
    try:
        with cg.QLOCK:
            cg.QUEUE.append(job)
        lane = lane_of("A")
        th = threading.Thread(target=cg._lane_worker, args=(lane,),
                              daemon=True)
        th.start()
        deadline = time.time() + timeout
        while time.time() < deadline and job.state not in ("done", "error"):
            time.sleep(0.05)
        lane["retired"] = True
        th.join(timeout=3.0)
    finally:
        for k, v in saves.items():
            setattr(cg, k, v)
    return job


# ---------------------------------------------------------------------------
# 活体夹具批（F-4/F-5/F-6/F-10 共判对象＝先驱动后静态判读）
# 驱动批＝f4a（legs 空＝submit_rejected 类）／f4b（legs 非空＝execution_
# error 类）／f5（多行异常短文本＝折叠转义靶）／f6（明文 key＋Authorization
# ＋宿主 url 消毒靶·随体 key/fp 身份对）
# ---------------------------------------------------------------------------
DRIVEN = ["te-f4a-submit-rej", "te-f4b-exec-err", "te-f5-multiline",
          "te-f6-disinfect"]


def run_live_fixtures():
    try:
        drive_lane("te-f4a-submit-rej",
                   RuntimeError("graph build blew up pre-submit"))
        drive_lane("te-f4b-exec-err",
                   ValueError("wait budget exhausted mid D"),
                   legs=[("D", "http://127.0.0.1:1101")])
        drive_lane("te-f5-multiline",
                   RuntimeError("first line of failure\n"
                                "second line traceback-ish\n"
                                "third line with http://127.0.0.1:2001/ws"))
        drive_lane("te-f6-disinfect",
                   RuntimeError("connect to http://127.0.0.1:1101/prompt "
                                "refused with Authorization: Bearer "
                                "sk-FAKEY-taskerr-guardbox-not-a-real-key"),
                   legs=[("D", "http://127.0.0.1:1101")],
                   key="guard-caller-label-zulu", fp="9f8e7d6c")
    except Exception as exc:
        rec("live-fixture 臂A 驱动完成", False, "raised=%r" % exc)


def run_live_fixtures_armb():
    # 臂B 活体直证＝_bridge_event 真码路喂真 execution_error 帧（孤类靶＝
    # job 不经收口＝孤行只准显式 arm 孤类）＋超长靶（截断尾标）＋消毒靶
    job = cg.Job("te-f10b-bridge-err", "split", {"n": {}})
    long_msg = "upstream node failure " + "y" * 1200
    seg_pid = "seg-uuid-te-f10b"
    cg.SEG_JOBS[seg_pid] = (job, "D")
    try:
        cg._bridge_event(
            {"type": "execution_error",
             "data": {"prompt_id": seg_pid,
                      "exception_type": "ExecutionError",
                      "exception_message": long_msg}},
            "A", "http://127.0.0.1:1101")
        cg._bridge_event(
            {"type": "execution_error",
             "data": {"prompt_id": seg_pid,
                      "exception_type": "ExecutionError",
                      "exception_message": "seg D died at "
                                           "http://192.168.7.9:8188 "
                                           "Authorization: Bearer "
                                           "sk-FAKEY-armb-guardbox"}},
            "A", "http://127.0.0.1:1101")
    except Exception:
        pass                        # 先验红窗＝签名/写手未落地＝静默＝判读
    finally:
        cg.SEG_JOBS.pop(seg_pid, None)


# ---------------------------------------------------------------------------
# F-1 写点唯一＋具名钉
# ---------------------------------------------------------------------------
def f1_write_point_unique():
    src = open(os.path.join(PKG, "comfy_gateway.py"),
               encoding="utf-8-sig").read()
    writer = getattr(cg, "_task_errors_write", None)
    rec("F-1a 写手函数具名在册 _task_errors_write（唯一写手＝全仓打开点）",
        callable(writer))
    defn = src.count('_TASK_ERRORS_PREFIX = "task-errors-"')
    lit = src.count('"task-errors-')
    if callable(writer):
        body = inspect.getsource(writer)
        opens_ok = (len(re.findall(r"\bopen\(", body)) == 1
                    and '"a", encoding="utf-8"' in body
                    and '"w' not in body)
        rec("F-1b 文件名常量具名钉恰一枚＋task-errors 字面全仓恰一处＋写手体内 open 恰一枚（只 \"a\"）",
            defn == 1 and lit == 1 and opens_ok,
            "defn=%d lit=%d opens_ok=%s" % (defn, lit, opens_ok))
    else:
        rec("F-1b 文件名常量具名钉恰一枚＋task-errors 字面全仓恰一处＋写手体内 open 恰一枚（只 \"a\"）",
            False, "写手缺位 defn=%d lit=%d" % (defn, lit))
    defs = src.count("def _task_error_close_row(") \
        + src.count("def _task_error_frame_row(")
    calls = src.count("_task_error_close_row(") \
        + src.count("_task_error_frame_row(")
    rec("F-1c 两臂调用点各恰一处（臂A lane except＋臂B WS 帧＝def×2＋调用×2）",
        defs == 2 and calls - defs == 2,
        "defs=%d calls=%d" % (defs, calls))


# ---------------------------------------------------------------------------
# F-2 append-only（模式钉见 F-1b＋行为钉＝行数单调＋历史字节前缀不变）
# ---------------------------------------------------------------------------
def f2_append_only():
    writer = getattr(cg, "_task_errors_write", None)
    if not callable(writer):
        rec("F-2 append 行为＝行数单调不减＋历史行逐字节不变＋返回 rec",
            False, "写手缺位")
        return
    day = time.strftime("%Y-%m-%d")
    path = os.path.join(WORK, "task-errors-%s.jsonl" % day)
    before = open(path, "rb").read() if os.path.isfile(path) else b""
    base_ts = time.strftime(TS_FMT)
    r1 = writer({"ts": base_ts, "prompt_id": "te-f2-direct-1",
                 "arm": "execution_error", "error_head": "direct probe 1"})
    mid = open(path, "rb").read() if os.path.isfile(path) else b""
    writer({"ts": base_ts, "prompt_id": "te-f2-direct-2",
            "arm": "execution_error", "error_head": "direct probe 2"})
    after = open(path, "rb").read() if os.path.isfile(path) else b""
    n0, n1, n2 = (before.count(b"\n"), mid.count(b"\n"), after.count(b"\n"))
    rec("F-2 append 行为＝行数单调不减＋历史行逐字节不变（前字节＝后字节前缀）＋返回 rec",
        n0 <= n1 <= n2 and after.startswith(mid) and mid.startswith(before)
        and isinstance(r1, dict) and r1.get("prompt_id") == "te-f2-direct-1",
        "lines=%d→%d→%d" % (n0, n1, n2))


# ---------------------------------------------------------------------------
# F-3 字段闭集
# ---------------------------------------------------------------------------
def f3_closed_keys():
    rows = [r for r in te_rows() if r[3] is not None]
    if not rows:
        rec("F-3 行键闭集＝票 裁定① 面值（野键行判红）", False, "册面零行")
        return
    bad_keys, bad_arm, bad_leg = [], [], []
    for _, _, _, r in rows:
        if set(r) - CLOSED_KEYS:
            bad_keys.append(sorted(set(r) - CLOSED_KEYS))
        if r.get("arm") not in ARM_CLOSED:
            bad_arm.append(r.get("arm"))
        if "leg" in r and not (isinstance(r["leg"], list)
                               and len(r["leg"]) == 2
                               and isinstance(r["leg"][0], str)
                               and isinstance(r["leg"][1], int)):
            bad_leg.append(r["leg"])
    rec("F-3 行键闭集 {ts,prompt_id,arm,error_class,error_head,fp,leg}＋arm 闭集两枚＋leg=[seg,port] 沿 close 面值（x%d 行）" % len(rows),
        not bad_keys and not bad_arm and not bad_leg,
        "bad_keys=%s bad_arm=%s bad_leg=%s" % (bad_keys[:2], bad_arm[:2],
                                               bad_leg[:2]))


# ---------------------------------------------------------------------------
# F-4 红线·配对判据（pid 自然键对齐＋首行消费语义＋孤行显式 arm 孤类）
# ---------------------------------------------------------------------------
def f4_pid_pairing():
    rows = te_rows()
    close_err = [r for r in meter_rows()
                 if r.get("leg") == "close" and r.get("outcome") == "error"
                 and str(r.get("prompt_id", "")).startswith("te-")]
    te_map = {}
    for name, i, raw, r in rows:
        if r is None:
            continue
        te_map.setdefault(r["prompt_id"], []).append(r)
    missing = [r["prompt_id"] for r in close_err
               if r["prompt_id"] not in te_map]
    driven_no_row = [p for p in DRIVEN if p not in te_map]
    rec("F-4a 当日 error close 行按 pid 对齐 task-errors 行＝零缺行（close error 无行＝红）",
        bool(close_err) and not missing and not driven_no_row,
        "close_err=%d missing=%s driven_no_row=%s"
        % (len(close_err), missing, driven_no_row))
    # 一 pid 多行合理（两臂对同一 job 双记＝归因粒度）＝f10b 桥靶两行
    multi = te_map.get("te-f10b-bridge-err", [])
    rec("F-4b 事件册语义白纸＝一 pid 可多行（臂B 双帧直证两行在册）",
        len(multi) == 2 and all(r.get("arm") == "execution_error"
                                for r in multi),
        "rows=%d" % len(multi))
    # 消费面按 pid 取首行对账 close 行（append 序首行＝arm 派生律面值）
    first = {p: v[0] for p, v in te_map.items()}
    ok_first = (first.get("te-f4a-submit-rej", {}).get("arm")
                == "submit_rejected"
                and first.get("te-f4b-exec-err", {}).get("arm")
                == "execution_error")
    rec("F-4c 消费面按 pid 取首行对账＝arm 派生律（legs 空⇔submit_rejected／非空⇔execution_error＝沿 _named_close_stub 闭集）",
        ok_first,
        "a=%s b=%s" % (first.get("te-f4a-submit-rej", {}).get("arm"),
                       first.get("te-f4b-exec-err", {}).get("arm")))
    # 孤行只准显式 arm 孤类（f10b/f2-direct 无 close 行＝孤类＝arm 键必在场）
    close_pids = {c["prompt_id"] for c in close_err}
    orphan = [r for p, v in te_map.items() if p not in close_pids for r in v]
    rec("F-4d 孤行只准显式 arm 孤类（无 close 行孤行＝arm 键必在场且闭集内）",
        orphan and all(r.get("arm") in ARM_CLOSED for r in orphan),
        "orphans=%d" % len(orphan))


# ---------------------------------------------------------------------------
# F-5 截断＋禁裸换行
# ---------------------------------------------------------------------------
def f5_truncation():
    rows = te_rows()
    parsed = [r[3] for r in rows if r[3] is not None]
    torn = [r[2][:40] for r in rows if r[3] is None]
    over = [r["prompt_id"] for r in parsed
            if len(r.get("error_head", "")) > 512]
    nl = [r["prompt_id"] for r in parsed if "\n" in r.get("error_head", "")]
    head_ml = next((r for r in parsed
                    if r["prompt_id"] == "te-f5-multiline"), None)
    head_long = next((r for r in parsed
                      if r["prompt_id"] == "te-f10b-bridge-err"), None)
    ok_ml = (head_ml is not None
             and "\n" not in head_ml.get("error_head", "")
             and "[host]" in head_ml.get("error_head", ""))
    ok_trunc = (head_long is not None
                and len(head_long.get("error_head", "")) <= 512
                and "[truncated]" in head_long.get("error_head", ""))
    rec("F-5 一行一 JSON 硬门＋error_head ≤512＋超长显式截断尾标＋多行异常折叠禁裸换行",
        parsed and not torn and not over and not nl and ok_ml and ok_trunc,
        "torn=%d over=%s nl=%s multiline=%s trunc=%s"
        % (len(torn), over, nl, ok_ml, ok_trunc))


# ---------------------------------------------------------------------------
# F-6 红线·消毒
# ---------------------------------------------------------------------------
def f6_disinfect():
    parsed = [r[3] for r in te_rows() if r[3] is not None]
    target = next((r for r in parsed if r["prompt_id"] == "te-f6-disinfect"),
                  None)
    if target is None:
        rec("F-6a 消毒红线（明文 key/Authorization 值/宿主 url→脱敏＋fp-only）",
            False, "f6 靶行缺位")
        return
    line = json.dumps(target, ensure_ascii=False)
    head = target.get("error_head", "")
    has_host = "[host]" in head
    no_url = "127.0.0.1" not in line and "://" not in line
    no_key = "sk-" not in line and "[redacted]" in head
    no_label = "guard-caller-label-zulu" not in line
    fp_only = target.get("fp") == "9f8e7d6c"
    rec("F-6a 消毒红线＝宿主 url→[host]＋sk- 明文 key→[redacted]＋禁明文 key 标签入册（只准 fp）",
        has_host and no_url and no_key and no_label and fp_only,
        "host=%s no_url=%s no_key=%s no_label=%s fp=%r"
        % (has_host, no_url, no_key, no_label, target.get("fp")))
    # 臂B 帧面同款消毒（双臂同一卫生律＝含明文/含宿主 ip 即红）
    leak = [r["prompt_id"] for r in parsed
            if r["prompt_id"] == "te-f10b-bridge-err"
            and ("sk-" in json.dumps(r, ensure_ascii=False)
                 or "192.168" in json.dumps(r, ensure_ascii=False))]
    rec("F-6b 臂B 帧面同款消毒（含明文 key/含宿主 ip 即红）",
        not leak, "leak=%d" % len(leak))


# ---------------------------------------------------------------------------
# F-7 纪元制（文件名日分片＋ts 字符串日时制沿 requests 册）
# ---------------------------------------------------------------------------
def f7_epoch():
    files = te_files()
    today = time.strftime("%Y-%m-%d")
    rec("F-7a 文件名日分片 task-errors-<day>.jsonl（今日册在场）",
        any(DAY_RE.match(n) for n in files)
        and ("task-errors-%s.jsonl" % today) in files,
        "files=%s" % files)
    parsed = [r[3] for r in te_rows() if r[3] is not None]
    bad = []
    for r in parsed:
        ts = r.get("ts")
        if not isinstance(ts, str):
            bad.append((r["prompt_id"], type(ts).__name__))
            continue
        try:
            datetime.strptime(ts, TS_FMT)
        except ValueError:
            bad.append((r["prompt_id"], ts))
    rec("F-7b 行内 ts＝字符串日时制 %Y-%m-%d %H:%M:%S（requests 册同制＝跨账对读零换算）",
        parsed and not bad, "bad=%s" % bad[:2])


# ---------------------------------------------------------------------------
# F-8 fail-open（写失败＝归因＋不 raise＋返回 rec＋主路零阻塞）
# ---------------------------------------------------------------------------
def f8_fail_open():
    writer = getattr(cg, "_task_errors_write", None)
    if not callable(writer):
        rec("F-8 写失败 fail-open＝stdout 归因一行＋不 raise＋返回 rec（主路零阻塞）",
            False, "写手缺位")
        return
    # 阻断面＝GATEWAY_WORK 指到一枚普通文件之下（makedirs 必炸＝写手 try
    # 壳真靶＝G4 先例形制＝夹具面零真 IO 风险）
    blocker = os.path.join(SCRATCH, "blocked-by-file")
    with open(blocker, "w", encoding="utf-8") as f:
        f.write("x")
    old = os.environ.get("GATEWAY_WORK")
    buf = io.StringIO()
    raised = None
    ret = None
    os.environ["GATEWAY_WORK"] = os.path.join(blocker, "nested")
    try:
        with contextlib.redirect_stdout(buf):
            try:
                ret = writer({"ts": time.strftime(TS_FMT),
                              "prompt_id": "te-f8-blocked",
                              "arm": "execution_error",
                              "error_head": "fail-open probe"})
            except Exception as exc:
                raised = exc
    finally:
        os.environ["GATEWAY_WORK"] = old
    out = buf.getvalue()
    rec("F-8 写失败 fail-open＝stdout 归因一行＋不 raise＋返回 rec（主路零阻塞）",
        raised is None and isinstance(ret, dict)
        and "task errors ledger write failed" in out,
        "raised=%r out=%r" % (raised, out.strip()[:80]))


# ---------------------------------------------------------------------------
# F-9 消费面闭集（日报/账单//ledger-*/WebUI 对 task-errors 零引用）
# ---------------------------------------------------------------------------
def f9_consumer_zero():
    hits = []
    gw_self = os.path.normpath(os.path.join(PKG, "comfy_gateway.py"))
    bases = [os.path.join(ROOT, d) for d in ("gateway", "reporting",
                                             "monitor")]
    for base in bases:
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for fn in filenames:
                if not fn.endswith((".py", ".js", ".html", ".css", ".json",
                                    ".yaml")):
                    continue
                p = os.path.join(dirpath, fn)
                if os.path.normpath(p) == gw_self:
                    continue        # 写侧本体＝被检对象＝消费面判面排除
                try:
                    txt = open(p, encoding="utf-8-sig").read()
                except Exception:
                    continue
                if "task-errors" in txt or "task_errors" in txt:
                    hits.append(os.path.relpath(p, ROOT))
    rec("F-9 消费面闭集＝日报/账单//ledger-*/WebUI 对 task-errors 零引用（gateway+reporting+monitor 生产面全 grep）",
        not hits, "hits=%s" % hits[:4])


# ---------------------------------------------------------------------------
# F-10 两臂覆盖＋互斥
# ---------------------------------------------------------------------------
def f10_arms_and_mutex():
    parsed = [r[3] for r in te_rows() if r[3] is not None]
    a_rows = [r for r in parsed
              if r["prompt_id"] in DRIVEN and r.get("error_class")]
    b_rows = [r for r in parsed if r["prompt_id"] == "te-f10b-bridge-err"]
    ok_a = any(r["prompt_id"] == "te-f4a-submit-rej"
               and r.get("error_class") == "RuntimeError"
               and r.get("arm") == "submit_rejected" and "leg" not in r
               for r in a_rows)
    ok_b = any(r.get("arm") == "execution_error"
               and r.get("error_class") == "ExecutionError"
               and r.get("leg") == ["D", 1101] for r in b_rows)
    rec("F-10a 两臂各活体直证行（臂A lane except＝error_class/arm 派生＋legs 空不带 leg 键；臂B WS 帧＝leg=[D,1101] 沿 close 面值）",
        ok_a and ok_b, "ok_a=%s ok_b=%s rowsA=%d rowsB=%d"
        % (ok_a, ok_b, len(a_rows), len(b_rows)))
    # 互斥闭集＝submit_reject_not_in_registry 类拒因已在 profile_events
    # 在岗＝不入本册（同败因恰落一册＝双写红）
    src = open(os.path.join(PKG, "comfy_gateway.py"),
               encoding="utf-8-sig").read()
    body = src[src.index("def _registry_gate("):
               src.index("def _registry_entry_or_none(")]
    static_ok = ("submit_reject_not_in_registry" in body
                 and "_task_error" not in body)
    # 行为面＝拒因路跑一发＝本册零行增量（双写＝红）
    before = len(te_rows())
    cg._registry_gate({"9": {"class_type": "CheckpointLoaderSimple",
                             "inputs": {"ckpt_name":
                                        "no_such_weights.safetensors"}}},
                      "te-mutex-reject-1")
    after = len(te_rows())
    te_hit = any(r[3] and r[3]["prompt_id"] == "te-mutex-reject-1"
                 for r in te_rows())
    rec("F-10b 互斥闭集＝submit_reject_not_in_registry 拒因在 profile_events 在岗不入本册（拒路一发＝本册零行＝双写红）",
        static_ok and after == before and not te_hit,
        "static=%s delta=%d hit=%s" % (static_ok, after - before, te_hit))


def main():
    print("task-errors guard (TK-OPS-TASKERR-20261220-1 F-1..F-10)")
    run_live_fixtures()
    run_live_fixtures_armb()
    f1_write_point_unique()
    f2_append_only()
    f3_closed_keys()
    f4_pid_pairing()
    f5_truncation()
    f6_disinfect()
    f7_epoch()
    f8_fail_open()
    f9_consumer_zero()
    f10_arms_and_mutex()
    print("\nRESULT: %d passed, %d failed" % (len(PASS), len(FAIL)))
    if FAIL:
        for name in FAIL:
            print("  FAILED: %s" % name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

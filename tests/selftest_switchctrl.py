#!/usr/bin/env python3
r"""TK-UNIGW-SWITCHCTRL-20261217-1 行为钉册（S 系）：控制面基建＝申报面热开关
＋首个受闸写面＋审计行＋管控页骨架（split-switch 首挂载）.

判据真源＝票 §二-1（_split_switch_face mtime 守卫装载腿/写面三态闭集/审计行
四键/提交面消费腿/在途按提交时模式）＋§三 AC-10~13 机械臂＋PRDDOC v0.2 增补段
7.5/九节（AC 编号真源）。被检面＝gateway/plugins/comfy_split/split_gateway.py
（装载态权威面）＋admin/ 页资产＋申报件附挂节形状（plugin_declaration.py）。

形制＝in-process 免真机（沿 selftest_termdom_rename/selftest_facade_route_arm
先例＝start_runtime 装载面拉起＝middlewares 全在岗＝生产形制同源；
GATEWAY_WORK/GATEWAY_PROFILE/COMFY_ROOT 指系统 temp＝零仓内落盘沿 scratch 纪律）。
夹具申报件＝真件副本改 split_switch 节（写面真源＝夹具面＝真件零触）；
key 册＝temp work 面 fixture（auth middleware mtime-guarded 读）。

格子（票 §二-6 声明闭集逐枚）：
  S1 开关缺省 False＋申报缺位归因臂（节缺位→False＋一行归因；文件缺位→False
     ＋absent 归因；无 good＝False＝缺省 False 白纸呈拍五）；
  S2 热翻布尔 ≤ 守卫一拍生效（夹具＝临时申报件＝改后即读新值＝mtime 守卫
     未变零读＝守卫一拍语义）＋坏 JSON 申报 last-good 不误翻（票 §二-6 末钉）；
  S3 写面三态＝无 key 直通（rev-KEYGATE＝TK-MAINT-KEYGATE-20261222-1 滚新＝
     插件闸退役后进程内零闸语义＝无 key 不再 401＝受理链具名判定）／
     错体四式 400 具名 bad_switch_body／200 {ok,value,effective_by_s:5}
     ＋申报夹具文件落值＋审计行一行形制四键 {ts,key_fp,object,old,new}
     （AC-12；key_fp＝None 挂值缺位不猜＝过渡期）＋管控页 GET 200 text/html
     ＋BOOT 注入＋样式只读引用钉；
  S4 直投基线模提交面＝编排判定腿零触读数（桩计＝split_rules.classify 计数零，
     value=False 触发）＋kind 面值 passthrough＋计量提交行 kind_task 随体；
     分段模臂（value=True）＝classify 计数 1＋kind 命中分段判定；
  S5 在途按提交时模式（语义钉）＝提交定判后翻开关，job.kind 零变；
  S6 两面分治静态钉（AC-13 机械臂）＝monitor.js/ext.js 零 POST 写面字样
     （fetch POST/method POST 双串）＋admin 页资产零写 /monitor 面字样。

exit≠0 即红。
"""
import io
import json
import os
import sys
import time
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PKG = os.path.join(ROOT, "gateway", "plugins", "comfy_split")

for _pk in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY",
            "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(_pk, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import tempfile  # noqa: E402

TMP = tempfile.mkdtemp(prefix="switchctrl_")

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

# 夹具申报件＝真件副本（split_switch 节按各格现写＝写面真源＝夹具面＝真件零触）
FIX_DECL = os.path.join(TMP, "switchctrl_declaration.json")
_decl_live = json.load(open(os.path.join(PKG, "plugin_declaration.json"),
                            encoding="utf-8"))
_decl_live["split_switch"] = {"value": True}
with open(FIX_DECL, "w", encoding="utf-8") as f:
    json.dump(_decl_live, f, ensure_ascii=False)

os.environ["GATEWAY_DECLARATION"] = FIX_DECL
os.environ["COMFY_SPLIT_GUARD"] = "1"
os.environ["GATEWAY_WORK"] = TMP
os.environ["GATEWAY_PROFILE"] = FIX_PROFILE
os.environ["COMFY_ROOT"] = TMP

sys.path.insert(0, os.path.join(ROOT, "gateway"))
sys.path.insert(0, PKG)   # PKG 居首＝插件自持 keyauth 单源（沿 termdom/parity 口径）
import split_gateway as cg        # noqa: E402
import plugin_declaration as pdecl  # noqa: E402
import split_rules as srules      # noqa: E402

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "  :: " + detail))


def _error_of(resp):
    try:
        return json.loads(resp["body"].decode("utf-8"))
    except Exception:
        return None


def _write_decl(value_or_marker):
    """夹具申报件现写（value_or_marker：True/False 写布尔值；"absent" 删节；
    "bad" 写坏 JSON；"notbool" 写非布尔值）。"""
    d = json.loads(json.dumps(_decl_live))
    if value_or_marker == "absent":
        d.pop("split_switch", None)
    elif value_or_marker == "notbool":
        d["split_switch"] = {"value": "yes"}
    elif value_or_marker == "bad":
        with open(FIX_DECL, "w", encoding="utf-8") as f:
            f.write("{ this is not json")
        return
    else:
        d["split_switch"] = {"value": bool(value_or_marker)}
    with open(FIX_DECL, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    time.sleep(0.01)   # mtime_ns 分辨窗（守卫一拍语义＝改后必新读）


# ------------------------------------------------------------- S1 缺省/归因臂
def s1_default_and_attribution():
    cg._SPLIT_SWITCH_CACHE = None
    cg._SPLIT_SWITCH_STAMP = None
    _write_decl(False)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v = cg._split_switch_face()
    rec("S1a declared false -> face False (直投安全缺省·呈拍五)", v is False,
        "got=%r" % v)
    _write_decl("absent")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v = cg._split_switch_face()
    out = buf.getvalue()
    rec("S1b section absent -> default False + one attribution line (禁静默猜值)",
        v is False and "split_switch section absent" in out
        and out.count("[gateway] split-switch face degraded") == 1,
        "v=%r out=%r" % (v, out[:200]))
    # 文件缺位臂＝守卫 stat 败＝own state＝无 good 时 False
    prev_path = pdecl.DECLARATION_PATH
    try:
        pdecl.DECLARATION_PATH = os.path.join(TMP, "no_such_decl.json")
        cg._SPLIT_SWITCH_CACHE = None
        cg._SPLIT_SWITCH_STAMP = None
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            v = cg._split_switch_face()
        rec("S1c declaration file absent -> False + absent attribution (last-good 无 good)",
            v is False and "declaration face absent" in buf.getvalue(),
            "v=%r out=%r" % (v, buf.getvalue()[:160]))
    finally:
        pdecl.DECLARATION_PATH = prev_path


# ------------------------------------------------------- S2 热翻一拍＋坏 JSON
def s2_hot_flip_and_last_good():
    _write_decl(True)
    t0 = time.time()
    v = cg._split_switch_face()          # 守卫拍＝改后首读＝新值
    dt = time.time() - t0
    rec("S2a hot flip -> next guard read True (<= 一拍生效零重启)",
        v is True and dt < 5.0, "v=%r dt=%.3fs" % (v, dt))
    _write_decl(False)
    v2 = cg._split_switch_face()
    rec("S2b flip back -> next guard read False (守卫一拍往返)", v2 is False,
        "got=%r" % v2)
    # 坏 JSON 申报 last-good 不误翻（票 §二-6 末钉）
    _write_decl(True)
    assert cg._split_switch_face() is True
    _write_decl("bad")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v3 = cg._split_switch_face()
    rec("S2c bad-JSON declaration -> last-good kept (True 不误翻 False) + attribution",
        v3 is True and "read/parse failed" in buf.getvalue(),
        "v=%r out=%r" % (v3, buf.getvalue()[:200]))
    # 非布尔值＝形状拒面语义＝last-good 不误翻＋归因
    _write_decl("notbool")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        v4 = cg._split_switch_face()
    rec("S2d value not bool -> last-good kept + named attribution (禁真值性猜值)",
        v4 is True and "not bool" in buf.getvalue(),
        "v=%r out=%r" % (v4, buf.getvalue()[:200]))
    # 申报件形状闸随滚＝附挂节白名单两枚＋布尔形状（申报面对象面）
    d_ok = json.loads(json.dumps(_decl_live))
    d_ok["split_switch"] = {"value": False}
    d_bad = json.loads(json.dumps(_decl_live))
    d_bad["split_switch"] = {"value": "yes"}
    rec("S2e check_shape accepts split_switch attachment / rejects non-bool value",
        not pdecl.check_shape(d_ok)
        and any("split_switch.value" in e for e in pdecl.check_shape(d_bad)),
        "ok=%r bad=%r" % (pdecl.check_shape(d_ok)[:1],
                          pdecl.check_shape(d_bad)[:1]))


# ------------------------------------- S3 写面三态＋审计行＋页骨架（runtime 面）
def s3_write_face_runtime():
    # rev-KEYGATE（TK-MAINT-KEYGATE-20261222-1）＝插件闸退役后进程内零闸语义：
    # key 册夹具零写（写面受理不再经插件查集）；审计行 key_fp 源＝内核闸承载
    # 前过渡期挂值缺位＝None＝行键缺位不猜沿制（_KEY_ATTR 消费点恒等零触）。
    handle = cg.start_runtime(cfg={})
    try:
        def call(method, path, headers=None, body=b""):
            return cg.handle_request({
                "method": method, "path": path,
                "headers": headers if headers is not None else {},
                "body": body})

        # S3-无key 直通行（rev-KEYGATE＝TK-MAINT-KEYGATE-20261222-1 滚新）＝
        # 插件闸退役后进程内 handle_request 零闸语义：无 key 调用不再 401
        # 而是直通 handler（受理链具名判定）＝鉴权归内核闸统一承载。
        r_nokey_admin = call("POST", "/comfy/admin/split-switch",
                             headers={}, body=b'{"value": true}')
        r_nokey_prompt = call("POST", "/comfy/prompt",
                              headers={}, body=b'{"prompt": {}}')
        rec("S3a no-key direct-through after plugin key-gate retirement (rev-KEYGATE): "
            "admin write face 200 (受理链自判) / prompt empty-graph 400 named, zero 401",
            r_nokey_admin.get("status") == 200
            and r_nokey_prompt.get("status") == 400
            and r_nokey_admin.get("status") != 401
            and r_nokey_prompt.get("status") != 401,
            "admin=%r prompt=%r" % (r_nokey_admin.get("status"),
                                    r_nokey_prompt.get("status")))

        # S3-400 错体四式（闭集 {"value": true|false}＝其余具名拒发）
        bads = (("empty", b""), ("notjson", b"{"),
                ("truthy-string", b'{"value": "yes"}'),
                ("extra-key", b'{"value": true, "x": 1}'))
        allok, seen = True, []
        for tag, body_b in bads:
            rb = call("POST", "/comfy/admin/split-switch",
                      body=body_b)
            eb = _error_of(rb) or {}
            ok = (rb.get("status") == 400
                  and (eb.get("error") or {}).get("code") == "bad_switch_body"
                  and (eb.get("error") or {}).get("type") == "shape_error")
            allok = allok and ok
            seen.append("%s=%s" % (tag, rb.get("status")))
        rec("S3b bad bodies x4 -> 400 named bad_switch_body (shape_error 族)",
            allok, "seen=%s" % seen)

        # S3-200 带 key＝申报文件落值＋回包三键＋审计行一行四键（AC-12）
        _write_decl(False)
        cg._SPLIT_SWITCH_CACHE = None
        rs = call("POST", "/comfy/admin/split-switch",
                  body=b'{"value": true}')
        js = _error_of(rs) or {}
        rec("S3c keyed POST true -> 200 {ok,value,effective_by_s:5}",
            rs.get("status") == 200 and js.get("ok") is True
            and js.get("value") is True and js.get("effective_by_s") == 5,
            "status=%s body=%r" % (rs.get("status"), js))
        decl_after = json.load(open(FIX_DECL, encoding="utf-8"))
        rec("S3d declaration file face holds written value (真源＝申报面)",
            (decl_after.get("split_switch") or {}).get("value") is True,
            "got=%r" % decl_after.get("split_switch"))
        audit = os.path.join(TMP, "comfy-admin-audit.jsonl")
        rows = []
        if os.path.isfile(audit):
            with open(audit, encoding="utf-8") as f:
                rows = [json.loads(x) for x in f if x.strip()]
        tail = rows[-1] if rows else {}
        rec("S3e audit row appended: keys ts/key_fp/object/old/new (AC-12) "
            "+ key_fp=None 挂值缺位不猜 (rev-KEYGATE 过渡期; rows=2＝S3a 直通面已落一行)",
            len(rows) == 2
            and set(tail) == {"ts", "key_fp", "object", "old", "new"}
            and tail.get("object") == "split_switch"
            and tail.get("old") is False and tail.get("new") is True
            and tail.get("key_fp") is None,
            "rows=%d tail=%r" % (len(rows), tail))
        # 切回 False＝审计第二行（old/new 随体）
        call("POST", "/comfy/admin/split-switch", body=b'{"value": false}')
        with open(audit, encoding="utf-8") as f:
            rows2 = [json.loads(x) for x in f if x.strip()]
        t2 = rows2[-1] if len(rows2) > 1 else {}
        rec("S3f second flip audits old=true new=false (row count +1 = rev-KEYGATE 无 key 直通面)",
            len(rows2) == 3 and t2.get("old") is True and t2.get("new") is False,
            "rows=%d tail=%r" % (len(rows2), t2))

        # 管控页骨架＝GET 200＋页资产在场＋BOOT 注入＋monitor.css 只读引用
        rp = call("GET", "/comfy/admin")
        bodyp = rp.get("body") or b""
        rec("S3g GET /comfy/admin -> 200 html + card + BOOT injected + readonly css link",
            rp.get("status") == 200
            and b"split-switch" in bodyp and b"text/html" in str(
                rp.get("headers") or {}).encode()
            and b'const BOOT = {"split_switch"' in bodyp
            and b'href="/monitor.css"' in bodyp,
            "status=%s head=%r" % (rp.get("status"), bodyp[:80]))
        rec("S3h page GET no key -> 200 direct-through (rev-KEYGATE 插件闸退役零 401)",
            call("GET", "/comfy/admin", headers={}).get("status") == 200, "")

        # ------------------------------------------------------- S4 直投基线模零编排
        _write_decl(False)
        cg._SPLIT_SWITCH_CACHE = None
        orig_cls = srules.classify
        counts = {"classify": 0}

        def counting_cls(graph):
            counts["classify"] += 1
            return orig_cls(graph)

        # 直投腿桩计（编排/执行腿零触＝桩读数）；job.kind 仍提交时定判
        stubbed = {"split": 0, "pass": 0}
        orig_sp, orig_pp = cg.run_split, cg.run_passthrough

        def stub_split(job, lane=None):
            stubbed["split"] += 1

        def stub_pass(job):
            stubbed["pass"] += 1

        srules.classify = counting_cls
        cg.run_split = stub_split
        cg.run_passthrough = stub_pass
        try:
            graph = json.dumps({"prompt": {
                "1": {"class_type": "EmptyLatentImage",
                      "inputs": {"width": 8, "height": 8, "batch_size": 1}},
                "2": {"class_type": "SaveImage",
                      "inputs": {"images": ["1", 0],
                                 "filename_prefix": "switchctrl"}}}}).encode()
            rq = call("POST", "/comfy/prompt", body=graph)
            jq = _error_of(rq) or {}
            pid = jq.get("prompt_id")
            rec("S4a passthrough mode submit -> 200 prompt_id (准入闸零触沿票)",
                rq.get("status") == 200 and bool(pid),
                "status=%s body=%r" % (rq.get("status"),
                                       json.dumps(jq, ensure_ascii=False)[:160]))
            job = cg.JOBS.get(pid)
            rec("S4b classify leg zero-touched + kind=passthrough (直投基线模 value=False 编排判定腿桩计零触)",
                counts["classify"] == 0 and job is not None
                and job.kind == "passthrough",
                "classify=%s kind=%s" % (counts["classify"],
                                         getattr(job, "kind", None)))
            # 分段模臂（value=True）＝classify 被触＋kind 命中分段判定
            # （kind != passthrough 或 classify 判定结果逐值；夹具图出界族
            # classify 仍返 passthrough 亦合法＝本格只钉 classify 被触计数）
            _write_decl(True)
            cg._SPLIT_SWITCH_CACHE = None
            counts["classify"] = 0
            rq2 = call("POST", "/comfy/prompt", body=graph)
            jq2 = _error_of(rq2) or {}
            pid2 = jq2.get("prompt_id")
            job2 = cg.JOBS.get(pid2)
            rec("S4d 分段模 value=True -> classify 被触 (计数 1) + 提交 200",
                rq2.get("status") == 200 and bool(pid2)
                and counts["classify"] == 1 and job2 is not None,
                "status=%s classify=%s kind=%s"
                % (rq2.get("status"), counts["classify"],
                   getattr(job2, "kind", None)))
            # 计量提交行 kind_task 随体（提交面消费腿读数面直证）
            meter = os.path.join(TMP, "facade_task_metering.jsonl")
            mrows = []
            if os.path.isfile(meter):
                with open(meter, encoding="utf-8") as f:
                    mrows = [json.loads(x) for x in f if x.strip()]
            sub = [r for r in mrows if r.get("prompt_id") == pid
                   and r.get("leg") == "submit"]
            rec("S4c metering submit row kind_task=passthrough (legs 面自然成形)",
                len(sub) == 1 and sub[0].get("kind_task") == "passthrough",
                "sub=%r" % sub)
            time.sleep(1.2)   # 桩执行窗（收口行落账允许窗＝legs 断言不采＝S4 桩计白纸）

            # ------------------------------------------- S5 在途按提交时模式
            _write_decl(False)
            cg._SPLIT_SWITCH_CACHE = None
            before = job.kind
            # 提交后翻开关（False→True 与在途窗交叠＝kind 零变语义钉）
            _write_decl(True)
            time.sleep(0.05)
            kind_after = cg.JOBS.get(pid, job).kind
            rec("S5 in-flight job kind frozen at submit time (switch flip zero retro)",
                before == "passthrough" and kind_after == before,
                "before=%s after=%s" % (before, kind_after))
        finally:
            srules.classify = orig_cls
            cg.run_split = orig_sp
            cg.run_passthrough = orig_pp
    finally:
        cg.stop_runtime(handle)


# ------------------------------------------------- S6 两面分治静态钉（AC-13 臂）
def s6_two_face_split():
    import re
    # 行为面钉＝零写请求调用位（fetch 选项内 method POST 字样零在位）；
    # 票面 AC-13 grep 串（fetch.*POST|method.*POST）对 monitor.js 现读＝
    # 一行 prose 注释命中（ledger-rejects 端点说明行＝monitor/ 禁动面零触＝
    # grep 绝对读数如实入回执＝行为面零 POST 调用位直证在案）
    call_pat = re.compile(r"method\s*[:=]\s*[\"']POST")
    grep_pat = re.compile(r"fetch.*POST|method.*POST")
    for mf in ("monitor.js", "ext.js"):
        txt = open(os.path.join(ROOT, "monitor", mf), encoding="utf-8-sig").read()
        calls = [ln.strip()[:90] for ln in txt.splitlines() if call_pat.search(ln)]
        prose = [ln.strip()[:90] for ln in txt.splitlines()
                 if grep_pat.search(ln) and not call_pat.search(ln)]
        rec("S6a monitor face %s zero POST call site (两面分治白纸·行为面直证)" % mf,
            not calls, "calls=%r prose-grep-hits=%r" % (calls, prose[:2]))
    admin_js = open(os.path.join(PKG, "admin", "admin.js"),
                    encoding="utf-8-sig").read()
    fetch_lines = [ln.strip() for ln in admin_js.splitlines() if "fetch(" in ln]
    # 调用位闭集钉（面值滚新＝校验腿 /comfy/ports GET 入册）：逐 fetch 行静态
    # 提取 path 字面＋全件 method:POST 字样位互证（method:POST 字样行须紧邻
    # split-switch 调用位下一行＝method POST 只许挂在 split-switch 调用位上
    # ＝/comfy/ports 只读零 POST 字样）。
    path_re = re.compile(r'fetch\(\s*["\']([^"\']+)["\']')
    targets = []
    for ln in fetch_lines:
        m = path_re.match(ln)
        targets.append(m.group(1) if m else "<dynamic>")
    admin_lines = admin_js.splitlines()
    post_lines = [i for i, ln in enumerate(admin_lines)
                  if "method" in ln and "POST" in ln]
    split_line = next((i for i, ln in enumerate(admin_lines)
                       if 'fetch("/comfy/admin/split-switch"' in ln), None)
    rec("S6b admin page: fetch call-site closed set = "
        "{/comfy/admin/split-switch (POST), /comfy/ports (GET)} "
        "(zero write aimed at monitor face)",
        len(fetch_lines) == 2
        and set(targets) == {"/comfy/admin/split-switch", "/comfy/ports"}
        and "<dynamic>" not in targets
        and split_line is not None and post_lines == [split_line + 1]
        and 'fetch("/monitor' not in admin_js
        and 'fetch("/ext' not in admin_js,
        "targets=%r post_lines=%r split_line=%r" % (targets, post_lines,
                                                    split_line))


def main():
    print("switchctrl guard (TK-UNIGW-SWITCHCTRL-20261217-1, py=%s)"
          % sys.version.split()[0])
    s1_default_and_attribution()
    s2_hot_flip_and_last_good()
    s3_write_face_runtime()
    s6_two_face_split()
    fails = [r for r in RESULTS if not r[1]]
    print("\nRESULT: %d passed, %d failed" % (len(RESULTS) - len(fails),
                                              len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
